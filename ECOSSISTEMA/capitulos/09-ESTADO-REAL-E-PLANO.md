# PARTE 9 — ESTADO REAL HOJE, O QUE FALTA CONECTAR E O PLANO EM ONDAS

> Critério do dono (06/12/2026): **nenhum sistema está em produção; todos estão em implantação.** Tabela vazia ou "nenhum uso
> ainda" não é falha. Esta Parte mede **o que está construído**, com as 5 marcas da Parte 6: **[CONSTRUÍDO]** (existe e já foi
> exercitado, mesmo em teste) · **[CONSTRUÍDO, SEM TESTE]** · **[PARCIAL]** (o texto diz o que falta) · **[A CONSTRUIR]** (só no
> plano) · **[DEFEITO]** (o código faz a coisa errada; o texto diz o quê e onde).

## 9.1 O retrato em uma frase

**Os sistemas existem e têm muitas telas, mas quase nenhum entrega ao seguinte.** O pedido de hoje anda pelo Bitrix24 (como
especificação), por WhatsApp no celular, por planilhas e pelo Painel Financeiro da VPS.

Nenhuma integração foi exercitada de ponta a ponta, na ida e na volta. A mais adiantada é o crédito Champions ⇄ Finance
[PARCIAL]: a ida está construída e foi exercitada em teste (160 análises de teste, de 01 a 06/12); a volta da decisão ao
Champions está construída e nunca foi testada. Outras três estão construídas pela metade [PARCIAL]: o item do pedido vai do
Champions ao Supply, mas sem valor nem prazo e sem volta; a O.S. pronta do Design cria ordem no Fast, mas sem o arquivo; o Gifts
lê clientes do Singu, e o vínculo do Zapp com o Singu está construído, mas parado à espera de 2 segredos (DD-23). O envio
Design → Supply foi construído e desligado de propósito em 03/12.

Em números (contagens de 06/12):
- **Jornada (Parte 3), 46 passos** (P01 a P45, mais o P32b): 37 [PARCIAL], 7 [A CONSTRUIR], 2 [DEFEITO], nenhum [CONSTRUÍDO]
  de ponta a ponta. Recontado em 06/12 (v1.2) depois das DD-41 a DD-47 e dos achados COB-C1..C6: nenhuma marca de passo
  mudou; as regras novas entraram como partes [A CONSTRUIR] dentro dos passos. Além dos 2 passos [DEFEITO], 7 passos
  [PARCIAL] têm uma parte [DEFEITO] anotada na Parte 3 (P07, P11, P12, P13, P18, P20, P23).
- **Mapa-alvo (Parte 1): 38 setas** entre sistemas.
- **Malha de eventos (Parte 7 §3), 47 eventos (v1.3):** 1 [CONSTRUÍDO], 1 [CONSTRUÍDO, SEM TESTE], 15 [PARCIAL], 2 [DEFEITO],
  28 [A CONSTRUIR].
- **Em andamento:** venda aprovada do Champions → contas a receber do Finance: Champions #1079 aberta; do lado do Finance a
  #770 foi **fechada** em 06/12 e incorporada à #750 (aberta); a #776 (aberta) recebe a venda aprovada (conferido com
  `gh pr view` em 06/12/2026, à noite). **Expurgo de 730 dias do Zapp: desligado e aplicado** (Zapp #3714 mergeada em
  06/12/2026 22:09 UTC; prova na 9.7).
- **Executado em 06/12/2026 pelo plano de replicação** (detalhe, links e estado na 9.7): repositório `promo-tarefas` criado
  e com as PRs #1 a #4 mergeadas (RB-001; RB-003 migration-modelo + edges `tarefas-inbox`/`tarefas-api`; RB-004 kit de eventos;
  `vendor-sync --pastas`); vale do DP de 40% para 30% (RN-15, mergeado); limpeza do Zapp desligada (DD-45, mergeado e aplicado);
  regras de carteira DD-41 no Singu (#557, mergeado); Gifts #4523 **fechada** (substituída pela #4529; conteúdo nas tags
  `arquivo/2026-12-06/claude-fix-champions-url-261206-1830` e `arquivo/2026-12-06/pr4523-head-final`); abertas para o dono:
  orçamento com itens Gifts → Champions (#4529), trava do PIX e alçada no Finance (#772), pedido de pagamento do Supply vira conta
  a pagar no Finance (RB-009, #777), Supply pede pagamento (RB-008, #865), feriados no DP (RB-005, #1045), teto por closer no
  rodízio (#561) e carteira — pesquisa de existência, fila da IC, 20 protegidas, selos e alertas (#562, empilhada na #557, DDL).
- **Plano novo (v1.3):** o plano de conexão passa a ser o **plano de replicação do Bitrix** — 228 cartões RB-001..RB-228 (224 da v1.2 + RB-225..RB-228 da v1.3) em
  **ondas 0 a 8**, com **48 lotes de migration** (um por sistema por onda) e as decisões **DEC-01..DEC-05 aprovadas** pelo dono
  em 06/12/2026 (9.4). As falhas de arquitetura mais graves (FA) estão na 9.8.
- **Legado lido por inteiro em 06/12/2026:** 305 fluxos n8n (137 ativos, 117 desligados, 51 arquivados; `fontes/n8n/N8N-N5.md:141`)
  e 457 funis do Bitrix pelas telas (246 etapas com automação, 54 BizProc chamados por robô já apagados, 0 gatilhos;
  `fontes/bx2/ROBOS/ROBOS-RESUMO.md` §1–§2). Quem executa cada passo hoje está na Parte 3, seção 3.11.
- **Decisões novas do dono (06/12, DD-41 a DD-47):** carteira, avisos, pagamento a fornecedor, sobra de compra, linha do
  tempo de interações, Lux → Singu e Zapp com contexto. O que cada uma manda construir e o estado no código estão na 9.4.1.

(Fontes: V3-C-01, I-01, I-06, M-03; V1-D-01, D-04; V2-OP-01; Parte 3 tabela-resumo; Parte 7 §3.)

## 9.2 Placar da jornada (HOJE)

| Fase | Passos | [CONSTRUÍDO] | [CONSTRUÍDO, SEM TESTE] | [PARCIAL] | [A CONSTRUIR] | [DEFEITO] |
|---|---|---|---|---|---|---|
| 0 Captação | P01–P05 | — | — | P01, P02, P03, P04, P05 | — | — |
| 1 Orçamento | P06–P13 | — | — | P06, P07, P08, P11, P12, P13 | P09 | **P10** (o Gifts manda o orçamento ao banco antigo do Champions, só o cabeçalho: `quote-sync-promo-champions/index.ts:16`) |
| 2 Pedido | P14–P19 | — | — | P14, P16, P18 | P15, P17, P19 (em andamento: Champions #1079 + Finance #750/#776) | — |
| 3 O.S. e compra | P20–P25 | — | — | P20, P21, P22, P23, P24 | P25 | — |
| 4 Logística de entrada | P26–P27 | — | — | P26, P27 | — | — |
| 5 Operação SP | P28–P34 | — | — | P28, P29, P30, P31, P32, P33, P34 | P32b | — |
| 6 Faturar e expedir | P35–P39 | — | — | P35–P39 (NF real fora do Finance V2; a tela de NF do Finance está desligada de propósito) | — | — |
| 7 Depois da entrega | P40–P45 | — | — | P40, P42, P43, P45 | P41 | **P44** (a comissão nasce na venda `won`/`completed`, não na formalização: `20261013130000_comissao_regras_e_split_sdr.sql:32-36`) |
| **Total (46)** | | **0** | **0** | **37** | **7** | **2** |

Leitura para o dono: quase tudo está pela metade, e não por falta de tela. Falta a passagem de um sistema para o seguinte.
Os detalhes de cada passo estão na Parte 3.

**Recontagem v1.2 (06/12):** o placar acima não mudou com as decisões DD-41 a DD-47. Elas acrescentam trabalho dentro de
passos já [PARCIAL] ou [A CONSTRUIR]: P01 (Lux → Singu, DD-46), P02/P03/P45 (carteira, DD-41), P03–P05, P11, P12, P42 e P43
(linha do tempo de interações, DD-45; contexto no Zapp, DD-47), P22 e P32b (sobra de compra, DD-44), P23, P24 e P29
(pagamento a fornecedor, DD-43), P19, P23, P36/P39 e P40 (avisos automáticos, DD-42). O que cada uma manda construir está na 9.4.1.

**Recontagem v1.3 (06/12/2026, noite):** nenhuma marca de passo mudou. P10 segue [DEFEITO] até a Gifts #4529 (aberta; CI às 23:32 UTC
de 06/12: 9 ok, 3 pendentes, 0 falha) ser mergeada e aplicada; P23 segue [PARCIAL] (Finance #772 e Supply #865 abertas, com migration); P02/P45 seguem
[PARCIAL] (Singu #557 mergeada com as regras da DD-41 — aplicação em produção NÃO VERIFICADO; avisos 90/60/30/15 dias e SDR
cadastrado continuam [A CONSTRUIR]). Mudaram três **partes** de passo, corrigidas pela leitura do código (`origin/main` de
06/12/2026; DIV-B08, DIV-B09, DIV-B11 do `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md`): P31 fila por máquina e calendário por
máquina → [CONSTRUÍDO]; P32 ficha técnica do Fast (`technical_sheets`) → [CONSTRUÍDO]; P33 tarefa de embalagem com checklist →
[CONSTRUÍDO] (tinha testes). Partes [DEFEITO] dentro de passos [PARCIAL]: as 7 da v1.2 (P07, P11, P12, P13, P18, P20, P23).

**Placar de herança do Bitrix** (E11, `fontes/MUDANCAS-E11.md` §5 Parte 9; mapa no `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md` §7):
254 linhas do mapa — 31 [CONSTRUÍDO] · 7 [CONSTRUÍDO, SEM TESTE] · 118 [PARCIAL] · 65 [A CONSTRUIR] · 33 [DEFEITO]; 38 regras de
BizProc — 9 · 4 · 10 · 13 · 0 (+2 não verificadas). Cada linha não construída tem cartão RB (anexo de replicação §9).

**Placar das 12 conexões da 9.3:** 0 [CONSTRUÍDO] · 0 [CONSTRUÍDO, SEM TESTE] · 6 [PARCIAL] (C2, C3, C5, C9, C11, C12) ·
4 [A CONSTRUIR] (C4, C6, C7, C8) · 1 [DEFEITO] (C1) · 1 [A CONSTRUIR] com modelo pronto para copiar (C10).

## 9.3 As 12 conexões que faltam, em ordem de impacto

| # | Conexão | Estado hoje | Por que trava a empresa | Evidência |
|---|---|---|---|---|
| C1 | **Gifts → Champions: orçamento completo** (cabeçalho + itens + gravação + grupo de produção + mockups), apontando para o banco certo | [DEFEITO]: aponta para o banco antigo do Champions e manda só o cabeçalho. **Correção pronta e aberta:** Gifts #4529 (06/12/2026; manda cliente + itens + gravação à porta `receive-quote-webhook`, que cria cliente, orçamento, itens e venda numa transação; 31 testes; CI às 23:32 UTC de 06/12: 9 ok, 3 pendentes, 0 falha; cartão RB-033) — ver 9.7 | Sem isso o vendedor não vê o orçamento no Champions e nada da jornada começa | `Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16` aponta para o banco antigo `rapjswienfhkobhlamxb` (o atual é `usyxfpqlsspldubptrdl`) |
| C2 | **Champions lê cliente do Singu** (`singu_empresa_id`) em vez de casar por e-mail e telefone | [PARCIAL]: o Champions casa por e-mail e, se não achar, por telefone; se não achar, cria cliente novo; o id do Singu chega e é descartado | Cadastro duplicado e dados de faturamento errados | `Promo_Champions_V2.1/supabase/migrations/20261001190000_dedupe_unique_constraints.sql:140-165`; `receive-quote-webhook/index.ts:28,218-220` (V4-06) |
| C3 | **Champions → Zapp: envio** (proposta, formalização, avisos) pela API do Zapp | [PARCIAL]: o Zapp só aceita pedido de uma pessoa logada; o gateway para outros sistemas está [A CONSTRUIR] (plano de 102 etapas) | Regra "toda comunicação pelo Zapp". Pelo menos 9 sistemas têm código para mandar WhatsApp sem o Zapp: Singu, Champions, Fator X, DP, Sentinela, Visão, Loggi e Match, mais o Lalamove como reserva; o site Promo Brindes V1 tem envio pela API oficial da Meta pronto e desligado; 4 automações n8n de alerta mandam direto pela Evolution | `public-api` do Zapp responde 410; Champions `send-multichannel-message:128,151` (V4-09; V1-D-11, C-03) |
| C4 | **Champions → Design: item do pedido vira O.S.** (com pedido, item, especificação) | [A CONSTRUIR] | A O.S. é digitada à mão, sem número de pedido | `Promo_Design_V2` `integration_os_payload` sem pedido/item (V2-OP-19) |
| C5 | **Design → Fast e Design → Supply com o arquivo, a especificação e as quantidades** | [PARCIAL]: Design → Fast exercitado (24/11), mas sem arte (que já fica na O.S., `art_asset_id`), cores e pedido; prioridade sempre "high". Design → Supply desligado de propósito em 03/12 (PND-10); a DEC-05 (aprovada em 06/12/2026) decidiu só que a O.S. fechada fica guardada no Design; o destino é a DD-11, **ainda pendente**: o Design guarda a O.S. fechada e a envia ao Fast ou ao Supply (leitura a confirmar no RB-068, 9.4) — religar no RB-068 | O Fast recebe ordem sem arquivo. **Regra do dono, 06/12/2026:** a O.S. de peça lisa traz a qtd vendida e a qtd liberada pela triagem (Estoki); a de peça fabricada já sai com +2% para o fabricante. Hoje a O.S. tem `qtd_compra` e `qtd_liberada` em texto livre, digitados à mão, e o envio ao Fast leva só `quantity` [PARCIAL] | `Promo_Design_V2/supabase/migrations/20261203160000_os_integracao_so_fast_gravacoes.sql:14-50`; `adapters/fast_gravacoes.ts:44`; `20260317181517_9712c083-…sql:25,31-32` (V2-OP-02, V2-OP-12) |
| C6 | **Supply → Finance: pedido de pagamento** e volta do comprovante | [A CONSTRUIR]; **em PR:** Supply #865 (RB-008, lote Supply onda 1, aberta para o dono) troca o "pago" por pedido de pagamento ao Finance — ver 9.7. Hoje o Supply registra o pagamento sozinho (gatilho `trg_auto_create_pagamento_on_delivery` quando o pedido vira entregue), contra o plano-D1 (o Finance paga, o Supply só pede; decidido pelo dono em 25/11) | Regra "Compras só paga com autorização do Financeiro"; Supply e Finance têm pagamentos próprios duplicados | Supply `pedidos` → `trg_auto_create_pagamento_on_delivery`; Finance `pedidos_compra` (V2-OP-19; V2 §Supply; V5-01) |
| C7 | **Supply → Loggi: coleta autorizada** e **Loggi → Estoki: recebimento esperado** | [A CONSTRUIR] | A coleta não avisa ninguém; o Estoki recebe "no escuro" | Loggi e Estoki sem nenhuma referência um ao outro (`grep`, V2-OP-19) |
| C8 | **Estoki → Fast: triagem aprovada libera a gravação** (e a qtd liberada na O.S.); Fast → Estoki: gravado/embalado | [A CONSTRUIR] | O Fast não sabe se o material chegou; aprovar a triagem não move nada. Regra do dono RN-21: o saldo do fornecedor só é pago depois da triagem | Estoki `eventos_triagem` só com gatilhos de XP e `updated_at` (migrations 20251220111527, 20260516141406) (V2-OP-19; V5-04) |
| C9 | **Estoki → Finance + Loggi: pedido completo** → NF (Finance) → despacho (Loggi) | [PARCIAL]: a NF real sai do Painel Financeiro da VPS (n8n + Bling); no Finance V2 a tela de NF está desligada de propósito | O despacho exige NF digitada | `Promo_Finance_V2` `NovaNFeForm.tsx:219,477` (V2-OP-05, V2-OP-19) |
| C10 | **Todos → Champions: status por item** (tabela de 17 status da Parte 3) | [A CONSTRUIR]; nenhuma tela nem função grava além de `confirmed`. **Modelo pronto:** o Champions já tem filas de saída que funcionam (crédito, Supply, webhooks genéricos); o retorno pode usar o mesmo padrão | O vendedor não tem como informar o cliente | `useOrderTracking.ts:80,104`; fila `20261208530000_webhook_outbox_generico.sql:1-30` (V1-D-14) |
| C11 | **Champions → Singu: compra registrada** (ativa cliente, carteira, RFM) | [PARCIAL]: a porta no Singu (`registrar_pedido_erp`) está pronta [CONSTRUÍDO, SEM TESTE]; o Champions não a chama. O rodízio de carteira depende dela | Carteira e rodízio sem base real | `Singu_V2/supabase/migrations/20260924153509_rodizio_bloco1_erp_contract.sql:1-77` (V1-A-01, A-05) |
| C12 | **DP V3 → todos: colaborador, cargo, departamento** | [PARCIAL]: desde 06/12 o Sentinela copia colaboradores do DP (PR #546) com a chave de administrador do DP, sem agendamento; o DP não tem fila de eventos nem API de leitura | Cada sistema tem seu cadastro de pessoas | `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41,232` (V4-03, V4-14) |

## 9.4 Plano de conexão em ondas (v1.3: plano de replicação do Bitrix, ondas 0–8)

Princípio: **uma onda só começa quando a anterior estiver funcionando com pedido real** (e conferida por consulta no banco), e
cada ponte com o Bitrix é desligada quando o passo correspondente estiver no sistema próprio. As ondas de dados (Parte 2.6)
correm em paralelo: a chave do dono entra antes da conexão que precisa dela.

**Roteiro de entrada em uso de cada sistema (igual para todos; planos E01–E17, ex.: `E05.md:2981-3016`, `E10.md:3191`; C5-E2-16,
C5-E3-19):** (1) cópia de segurança diária conferida e uma restauração de teste feita; (2) o fluxo antigo (Bitrix, n8n ou painel)
só é desligado quando o novo foi conferido em uso real, com o dono avisado antes e o jeito de voltar atrás escrito em 3 linhas;
(3) cada tela nova ganha um roteiro de 1 página para o responsável do setor; (4) os usuários assinam o termo de ciência (RN-36);
(5) 7 dias de acompanhamento diário de erros, falhas de envio, prazos estourados e consumo de IA; (6) indicadores do sistema
ligados; (7) relatório ao dono com o que está em uso e o que ficou pendente. **Cartão que copia ou migra banco** só fica pronto com a contagem por tabela conferida antes, logo depois e de novo depois de um tempo, e sem delta-sync por `max(created_at)` do destino (lição do Loggi Flow V2, Parte 2.6; C7, v1.5, C7-B-04).

**Linha de base para medir a Fase 0 (Bitrix, 09/03/2026; C6-A-11):** 93,6% dos 12.061 leads estavam sem dono e 6,3% viraram
negócio; 1,2% das 51.846 empresas estava ativa. Medidas a acompanhar no Singu/Champions: % de leads distribuídos em até 1 dia
útil (RN-06), % das 20 empresas protegidas de cada vendedor que viraram cliente em 6 meses (DD-41) e conversão
lead → orçamento → pedido por origem (Lux, site, WhatsApp, indicação). Fonte: `Acervo-IA/projetos-claude/Adm01/ASAAS - N8N -
BITRIX24/docs/CAMADA6-DADOS-INTELIGENCIA-BITRIX24.md:36-230`.

**Uso do Bitrix por ferramenta (painel "Tarefas e projetos", visão empresa, set/2024–set/2025; print de 13/09/2025; C10-2-01):**
Chat e vídeo 91% de uso, aplicativo móvel 53%, CRM 35%, curtidas 19%, Tarefas e projetos 14%, rede social 13%, arquivos 5%.
Taxa de atividade em tarefas no ano: 901, com picos em out/2024 e jan–fev/2025 e quase zero de mar a set/2025. Leitura: a equipe
usava o Bitrix como chat e CRM, não como gestor de tarefas. Serve de linha de base para medir a adoção do mini módulo de Tarefas
de cada sistema (DD-88) e do Zapp como chat interno. Retrato de 2025: conferir de novo antes do corte. (fonte: servidor
`…\Departamento Pessoal\01 - Ideias e Requisitos\My Place\00 - Portal do Colaborador\WhatsApp Image 2025-09-13 at 11.38.08.jpeg`) (C10, v1.7)

**Espinha de eventos:** o padrão "cada dono publica seus eventos numa fila (outbox) e os outros assinam" já existe no
Champions, Design, Gifts, Supply e Zapp. **Singu e DP ainda não têm fila nem API de leitura** (V4-14). Por isso o primeiro
trabalho no Singu (Onda 1, RB-014) e no DP (Onda 0, RB-006 — v1.3; era a Onda 5 na v1.2) é criar essa saída; até lá, os outros sistemas leem o banco deles direto.

**v1.3 (06/12/2026): o plano de conexão é o plano de replicação do Bitrix.** O dono aprovou em 06/12/2026 o
`anexos/PLANO-REPLICACAO-BITRIX.md` ("todos aprovados!") e as decisões DEC-01..DEC-05 (`fontes/BRIEF-EXECUCAO.md`).
O plano tem **228 cartões RB-001..RB-228** (224 da v1.2 + RB-225..RB-228 da v1.3), cada um do tamanho de uma PR de um só repositório, em **ondas 0 a 8**. Ele cobre
tudo o que o Bitrix faz ou planejou e o herdeiro ainda não tem: as linhas [PARCIAL], [A CONSTRUIR] e [DEFEITO] dos três mapas de
herança, as 31 regras gatilho → tarefa, os eventos da Parte 7 que faltam e os fluxos ativos do n8n (anexo §0 itens 1–2).
Princípios do dono: reaproveitar o melhor código que já existe (nada construído duas vezes); **não consertar o legado**
(Bitrix, n8n, painéis da VPS) — o defeito de lá vira critério de pronto do cartão; automação máxima com travas que nunca são
puladas (dinheiro, NF, cancelamento, dados de cliente) (`fontes/BRIEF-EXECUCAO.md`). As ondas 0–5 da v1.2 continuam
valendo como **ordem de negócio**; a tabela abaixo diz em que onda nova cada uma entrou. Extração completa por onda, por
lote e por decisão: `fontes/e13/plano-rb.md`.

**Ondas 0–8** (contagens da v1.3, iguais ao anexo §5 — tabela "Estimativa relativa por onda"):

| Onda | Nome (anexo) | Cartões (com migration) | Sistemas | O que destrava | Conexões da 9.3 | Onda da v1.2 | Estimativa |
|---|---|---|---|---|---|---|---|
| **0** | Fundação: componente de tarefas, kit de eventos, feriados, colaborador, motor de robôs | 9 (2) | DP, `promo-tarefas`, Zapp | As peças que todas as ondas usam, feitas uma vez: `promo-tarefas` (RB-001..004, DEC-01), kit de eventos assinado (RB-004), feriados e horas úteis no DP (RB-005, DEC-02), saída de colaborador do DP (RB-006), Zapp usando a cópia (RB-007), motor de robôs (RB-218, RB-222) | C12 (RB-006) | 0 e 5 (parte) | 6,5 un. (5%) |
| **1** | Dinheiro seguro: Supply pede, Finance paga; PIX; NF por empresa; crédito | 20 (18) | Champions, Finance, Singu, Supply, Zapp | Nenhum real sai sem o Financeiro, para a chave certa, com a alçada do dono (RB-008..RB-016, RB-024; telas da trava PIX no RB-228); NF pela empresa certa (RB-018, DEC-03); crédito pela regra (RB-023); "Minhas tarefas" no Zapp (RB-026); fila de saída do Singu (RB-014) | C6 (RB-008, RB-009, RB-013); C2 (RB-014, base) | 2 (parte de dinheiro) | 12 un. (10%) |
| **2** | A venda sem Bitrix: lead → orçamento → pedido formalizado | 28 (21) | Champions, Gifts, Hello, Singu, sites, Supply, Zapp | Lead num lugar só com triagem (RB-027, RB-029, RB-031); orçamento com itens e fila com prazo (RB-033..RB-041, RB-223); proposta e formalização pelo Zapp com o gateway (RB-047, RB-048); cadência na régua do dono; pedido formalizado com crédito | C1 (RB-033), C2, C3 (RB-047, RB-048) | 1 | 15,75 un. (13%) |
| **3** | O pedido vira O.S. e compra (Champions → Design / Supply → Fast) | 30 (26) | Champions, Design, Fast, Gifts, Supply | Item completo do pedido ao Supply e ao Design (RB-053, RB-056); status por item no Champions (RB-054); quantidades da regra do dono (RB-058, DEC-08); O.S. completa ao Fast (RB-060, RB-061); 1ª peça em toda O.S. (RB-062, DEC-09); destino da O.S. fechada (RB-068, DEC-05); gravação externa (RB-076) | C4, C5, C10 (início) | 2 | 17,5 un. (14%) |
| **4** | O material chega a SP e é produzido (Supply → Loggi/Lalamove → Estoki → Fast) | 43 (41) | Estoki, Fast, Finance, Lalamove, Loggi, Supply | Coleta avisa quem recebe (RB-088, RB-097); robô 2440 → Loggi (RB-225); Loggi pede corrida ao Lalamove (RB-089, RB-090); triagem libera gravação e o 2º pagamento (RB-101); 1ª peça e perdas pela regra do dono; Fast emite gravado/embalado (RB-116) | C7, C8, C10 (operação) | 3 | 25,5 un. (21%) |
| **5** | Faturar, expedir, entregar, cobrar e pós-venda | 28 (23) | Champions, Estoki, Finance, Lalamove, Loggi, Zapp | Sem NF não despacha (RB-130, DEC-03/DEC-04); expedição (RB-125); entrega avisa vendedor e Financeiro (RB-138); contas a receber nascem do pedido (RB-141, depende da Champions #1079); boleto e cobrança pelo Zapp (RB-143); pós-venda abre sozinho; painel da diretoria (RB-152, DEC-16) | C9, C10 (final), C11 (NÃO VERIFICADO o cartão exato da chamada `registrar_pedido_erp`) | 4 | 15,75 un. (13%) |
| **6** | Cadastros e inteligência comercial (Lux → Singu) | 6 (4) | Lux, Singu | O que o Lux capta entra no Singu, dono (DD-46); fornecedores, transportadoras e concorrentes completos | — | 1 (Lux → Singu) | 3,75 un. (3%) |
| **7** | Pessoas, TI e limpeza (DP V3, Finance, Task Gifts, Fator X) | 36 (32) | 15 repositórios | O DP abastece todos; vale do DP depois da #1042 (RB-226, RB-227); acesso nasce e morre com o colaborador; listas de aprovação do Bitrix viram tarefa e pedido de pagamento (DEC-14, DEC-15) | C12 (completa) | 5 | 15,75 un. (13%) |
| **8** | Corte: desligar as pontes que os sistemas novos ainda têm com o Bitrix (sem apagar código) + cartões de prova + atividade real | 28 (4) | 19 repositórios | Desliga, por área, o código novo que fala com o Bitrix (RB-193..RB-209); prova o que está [CONSTRUÍDO, SEM TESTE] (RB-210..RB-217); traz só a atividade real (RB-219 leads de ligação de entrada, RB-220 tarefas abertas, RB-221 gravações da telefonia; DEC-18) | — | "Pode desligar no Bitrix" de cada onda | 8,75 un. (7%) |
| **Total** | | **228 (171)** | | | | | **≈ 121 unidades** (121,25; 1 unidade = montar o `promo-tarefas`; P = 0,25 · M = 0,5 · G = 1) |

Fonte: `anexos/PLANO-REPLICACAO-BITRIX.md` §2 (linhas 30–346), §5 (linhas 452–471); extração `fontes/e13/plano-rb.md` "Resumo das
ondas 0–8". As Ondas 3 e 4 são as maiores e andam com 5 a 6 sistemas em paralelo. **O gargalo não é código, é aprovação de
migration** (anexo §0 item 5). As ondas de segurança da 9.8 (FA, horizonte "hoje e esta semana") correm antes e em paralelo.

**Lotes de migration (um por sistema por onda) — 48 lotes para os 171 cartões com migration** (regra: PR com migration fica
**aberta** com "lote <sistema> onda <n>" no título para o dono aprovar por lote; `fontes/BRIEF-EXECUCAO.md` passo 4).
Contagem exata pela coluna "Dono" do anexo (o anexo diz "cerca de 48"); lista RB por lote em `fontes/e13/plano-rb.md`
"Lote de migrations por sistema e onda" (feita sobre os 168 da v1.2; os 3 cartões com DDL da v1.3 — RB-225 no lote Loggi onda 4,
RB-226 e RB-227 no lote DP onda 7 — caem em lotes que já existiam, por isso seguem 48; o RB-228 não tem DDL).

| Sistema | Lotes (onda: nº de cartões com migration) | PRs que vão antes ou já estão no lote |
|---|---|---|
| Departamento_Pessoal_V3 | onda 0: 2 (RB-005, RB-006) · onda 7: 16 (com RB-226, RB-227) | DP #1038 (42 migrations, aguarda o dono) antes do RB-005; **DP #1045 = RB-005, lote DP onda 0, aberta** |
| Promo_Champions_V2.1 | 1: 1 · 2: 6 · 3: 3 · 5: 3 · 7: 1 · 8: 1 (só rotina) | Champions #1079 (venda aprovada → Finance) antes do RB-141 |
| Promo_Finance_V2 | 1: 8 · 4: 1 · 5: 11 · 7: 4 | Finance #768 (7 migrations só de produção) antes do RB-009; **Finance #772 (PIX + alçada) aberta**; **Finance #777 = RB-009, lote Finance onda 1, aberta** |
| Singu_V2 | 1: 2 · 2: 5 · 6: 4 · 7: 1 | Singu #554/#552 (alinhar com RB-014); **Singu #557 mergeada** antes do RB-224; **#561 e #562 abertas** |
| Promo_Supply_V2 | 1: 6 · 2: 1 · 3: 10 · 4: 1 · 7: 1 | **Supply #865 = RB-008, lote Supply onda 1, aberta**; Supply #860 (types) no RB-069 |
| Zapp_Web_V2 | 1: 1 · 2: 1 · 5: 1 · 7: 1 | Zapp #3663 (desliga o `crm.lead.add`) — não duplicar no RB-031 |
| Promo_Gifts_V4 | 2: 7 · 3: 2 · 7: 1 | Gifts #4492 e #4519 (validade) antes do RB-034; Gifts #4529 = RB-033 (sem migration) |
| Hello_V3 | 2: 1 · 7: 1 · 8: 1 (só rotina) | Hello #636 (RB-029, RB-165) |
| Promo_Design_V2 | 3: 9 · 7: 1 | — |
| Fast_Gravacoes_V2 | 3: 2 · 4: 10 · 7: 1 | Fast #572, #562, #539 (ficha) antes do RB-081 |
| Estoki_V2 | 4: 15 · 5: 3 · 7: 1 | Estoki #687 e #694 antes do RB-104; #698 antes do RB-125 |
| Loggi_Flow_V2 | 4: 10 (com RB-225) · 5: 4 · 7: 1 | — |
| Lalamove_V2 | 4: 4 · 5: 1 · 7: 1 · 8: 1 (só rotina) | — |
| Task_Gifts_V2 | 7: 1 | — |
| Fuxico_V2 | 8: 1 | — |

Mais 9 cartões sem a marca de migration cujo texto sugere dado novo (RB-003, RB-004, RB-218, RB-222 no `promo-tarefas`, testados
em Postgres descartável; RB-039, RB-073, RB-080, RB-177, RB-186 — NÃO VERIFICADO); ficam fora da conta de 48.

**Decisões do dono que travam cartões.** Aprovadas em 06/12/2026 (texto do dono, `fontes/BRIEF-EXECUCAO.md`):

| Código | Decisão aprovada | Cartões que destrava |
|---|---|---|
| **DEC-01** | Repositório privado `promo-tarefas`, com cópia versionada em `src/vendor/promo-tarefas/` de cada sistema e checagem de hash (sem pacote npm) | RB-001 e, por ele, toda a DD-88 (tarefas, kanban, calendário, robôs) |
| **DEC-02** | O DP V3 é a fonte única de feriados e horas úteis | RB-005 e todo prazo em horas úteis (RN-16) |
| **DEC-03** | Bling com as 3 contas / empresas emissoras | RB-018, RB-021, RB-130 |
| **DEC-04** | Modo fiscal escolhido **sempre pelo vendedor** (campo obrigatório, sem padrão) | RB-132, RB-133 |
| **DEC-05** | A O.S. fechada fica guardada no Promo Design | RB-068, RB-076 |

**Divergência registrada (vale o dono):** o anexo de replicação (§4, linha 436) recomendava para a DEC-05 "gravação interna → Fast;
externa e fabricado → Supply"; o dono aprovou "O.S. fechada guardada no Design". Os dois cabem juntos se o Design guarda a O.S. e
**envia** ao Fast ou ao Supply conforme o destino; confirmar ao executar o RB-068 (NÃO VERIFICADO). A DD-11 (destino) **continua pendente** — a DEC-05 tratou só da guarda (Parte 10.2). Ainda pendentes, com a
recomendação do anexo (detalhe em `fontes/e13/plano-rb.md` "Decisões e travas"): DEC-06 prazo para montar o orçamento
(recomendação 4/24/48 h — RB-035); DEC-07 conversa no WhatsApp do vendedor e quem é o coordenador comercial (RB-027); DEC-08
arredondamento do +2%/+3% (para cima, peça inteira — RB-058, RB-070); DEC-09 quando o cliente também aprova a 1ª peça (DD-40 —
RB-062, RB-114); DEC-10 dono do box de saída e formato do endereço (RB-109, RB-124, RB-127, RB-128); DEC-11 Lalamove: corridas
mínimas e teto de R$ 150 (RB-084, RB-094, RB-095); DEC-12 RN-13 para gravadora externa e RD Bonés por fatura (DD-49/DD-50 — RB-076,
RB-115, RB-158); DEC-13 triagem opcional e tempos de permanência (RB-100, RB-108); DEC-14 pessoas (RB-157, 177, 179, 180,
184–187, 191); DEC-15 Task Gifts só pontuação (RB-190); DEC-16 comercial: comissão, expedição parcial, painel, temperatura (RB-043,
148, 149, 152); DEC-17 segredos que só o dono cadastra (RB-030, RB-150); DEC-18 arquivo e corte do Bitrix (RB-219, RB-221); DEC-19
robôs: 2ª aprovação, teto da escolha automática, quem faz a videochamada da troca de chave PIX (RB-015, RB-084, RB-222). As
decisões sem número DEC: metas DD-84 (RB-065), patrimônio DD-64 (RB-188), passos de remoção do Sicoob (RB-209). Conferência: o
anexo diz "19 decisões travam 45 cartões"; somando os cartões citados um a um dão 46 (a DEC-19 parece ter entrado depois).

**Corte do Bitrix por área** (anexo §3, linhas 401–426): uma área só desliga o Bitrix quando (1) todos os cartões dela estão
[CONSTRUÍDO] e testados; (2) rodou **2 semanas em paralelo** com pedido real conferido no banco; (3) o dono foi avisado antes, com o
jeito de voltar atrás em 3 linhas; (4) os cartões da Onda 8 da área desligaram as pontes dos sistemas novos. **Nenhum dado das
SPAs migra** (os cartões do Bitrix são de teste, orientação do dono de 06/12/2026); migra só a atividade real (RB-219..RB-221).
Ordem sugerida: Financeiro (pagar) → Compras → Comercial → Orçamento e arte → Logística → Triagem e estoque → Gravação →
Manuseio → Financeiro (receber e faturar) → Telefonia → RH/DP → TI → Limpeza → Cadastros (por último, porque todos leem). Onde
há SPA antiga e 2.0 (Compras; Estoque e triagem) as duas **somam** numa herança só (anexo §2.1). **Antes de desligar o Bitrix**
(E11, `fontes/MUDANCAS-E11.md` §5 Parte 9): (1) telefonia → Hello (as 5 linhas, plano-D29), com o filtro "só ligação de
entrada de número desconhecido vira lead"; (2) tarefas avulsas → mini módulo de tarefas de cada sistema (DD-88; RB-001..RB-007,
RB-220); (3) desligar o Zapp e o Hello criando lead no Bitrix (Zapp #3663; RB-031, RB-196). **Cartões de prova** do que está
[CONSTRUÍDO, SEM TESTE] antes do corte da área: RB-210 (SDR no Champions), RB-211 (Finance: parcial, contas por empresa,
receptor do Asaas com assinatura), RB-212 (movimentos do Estoki), RB-213 (agendamento Lalamove), RB-214 (rodízio do Singu,
depois da #557), RB-215 (cotação e pedido automático SPOT/XBZ no Supply), RB-216 (nota de ligação por IA no Hello), RB-217
(boas-vindas e filas do Zapp).

**O que o legado ensinou e fica como está até o corte** (anexo §7; nenhum vira cartão no Bitrix, n8n ou VPS — vira requisito do
herdeiro): `PIX - Validacao` valida todas as chaves → RB-015; webhooks sem credencial → RB-004 (assinatura obrigatória) e RB-009;
comprovante enviado duas vezes → RB-013; NF cancelada apagada → RB-131; `NFe Bling` não emite → RB-130; meses fixos no código →
RB-009, RB-023, RB-141, RB-151; gravação em SPA errada → RB-072, RB-022, RB-084; Lalamove em sandbox e taxa sem teto → RB-090,
RB-094; SPOT acima do limite diário → RB-075; proposta de 15 dias e rodízio anual → RB-034, RB-214; IA fora do Fator X → RB-039;
empresa criada no Bitrix só com o nome falado → RB-031. **O que não se constrói** (anexo §8): Negócio Distribuído Filiais/PAS
(DD-06/plano-D6), Modelagem de Concorrentes, Jurídico (sem desenho), "Automações | Execuções", modelos "Nome do Card", pedido
do saldo antes de "Liberado Coleta" (vale RN-21/DD-48), motores de catálogo do n8n que já gravam no Gifts.

O **roteiro de entrada em uso** de cada sistema (parágrafo no início desta 9.4) continua valendo e passa a ser aplicado a cada
área no corte.

Onde entram as decisões de 06/12 (detalhe na 9.4.1), na numeração nova: **já feito**, parar o expurgo de 730 dias do Zapp
(DD-45, Zapp #3714, aplicado); **Onda 1**, trava do PIX e alçada no Finance (DD-43; RB-010, RB-015, RB-016; Finance #772 aberta),
Supply pede pagamento (RB-008; Supply #865 aberta) e o pedido vira conta a pagar (RB-009; Finance #777 aberta); **Onda 2**, carteira DD-41 no Singu (RB-224; Singu #557 mergeada, #561 e #562
abertas), linha do tempo de interações no Singu (DD-45) e Zapp lendo Singu e Champions (DD-47) (a onda exata desses dois: NÃO VERIFICADO
no anexo); **Onda 3**, compra com +2%/+3%
também para gravação externa (DD-44; RB-058, RB-070, RB-076) e 1ª peça em toda O.S. (DD-39; RB-062); **Onda 4**, saldo do
fabricado depois da triagem (RN-21, DD-48; RB-101); **Onda 5**, avisos automáticos do Finance pelo Zapp (DD-42; boleto e cobrança no RB-143; o cartão dos avisos de segunda 07h e do
"entregue sem faturamento": NÃO VERIFICADO);
**Onda 6**, Lux → Singu (DD-46).

**Plano da v1.2 (ondas 0–5), guardado para rastreio** — a coluna "Onda da v1.2" acima diz onde cada uma entrou. **Valores e
PRs como estavam na v1.2** (por exemplo, a Finance #770, depois fechada, e o expurgo do Zapp, já desligado); o estado atual está na 9.7:

| Onda | Objetivo de negócio | Conexões | Pré-requisitos de dados | Pode desligar no Bitrix |
|---|---|---|---|---|
| **0 — Arrumar a casa dos dados** | Cada cadastro tem um dono antes de ligar os sistemas | — | No Singu, arquivar só a tabela `clients` (vazia). **Não retirar `customers`:** é o papel "cliente" da empresa, com carteira (V4-04). Tirar do DataHub do Fator X a edição direta de Singu e Gifts (V4-01) | — |
| **0.5 — Credenciais** | Nenhum sistema guarda chave de administrador de outro | Trocar as chaves de administrador do Singu no Gifts (`crm-db-bridge`), do Singu/DP/Gifts no Sentinela e a escrita do portal Sicoob no Singu por credencial só de leitura ou pela API do dono; rotacionar os segredos da 9.6 | Casamento por CNPJ completo; com filiais, CNPJ-base + endereço; empresa fundida no Singu segue o id que sobreviveu (V4-18) | — |
| **1 — O vendedor vende no sistema próprio** | O orçamento do Gifts chega ao Champions, sai pelo Zapp, volta aprovado e vira pedido com crédito | C1, C2, C3 (envio da proposta e formalização) + P13 motivo de perda (**já existe**, opcional: falta tornar obrigatório) + aprovação do cliente por link (**reaproveitar** a base `quote_approval_tokens` do Gifts ou a aprovação assinada do portal Sicoob) + P17 formalização + **uma regra só** para decidir o vendedor (hoje: carteira do Singu, regras do Zapp e roteamento de leads do Champions) + saída de eventos do Singu | `singu_empresa_id`, `gifts_produto_id`, `gifts_orcamento_id`; os 2 segredos do Zapp↔Singu (só o dono cadastra; liberam as 474 conversas antigas) | Orçamento, robô 1714, Negócio funil 30, SPA 2006 |
| **2 — O pedido vira O.S. e compra** | Cada item vai ao Design e ao Supply com o pedido; o Supply paga pelo Finance | C4, C5, C6 + **alçada real no Supply** (hoje há uma regra provisória de 06/12: qualquer valor com aprovação da conta "TI 02" em 24 h, 294 pendentes vencendo em 07/12; V2-OP-04) + o Champions passa a mandar **valor, prazo e vendedor** ao Supply (o Supply já aceita valor) + **quantidades pela regra do dono de 06/12/2026** (Supply mostra vendidas × a comprar, +2% padrão e +3% para vidro e porcelana, hoje [A CONSTRUIR]) + decidir PND-10 × DD-11 (religar Design → Supply) | `champions_pedido_id` no Design/Supply/Finance; `gifts_tecnica_id` único; fornecedores no Singu | Artes 1114/1118, Compras 2.0, Contas a Pagar 1136 |
| **3 — O material anda até SP e é produzido** | Coleta → recebimento → triagem → gravação → manuseio, com status no Champions | C7, C8, C10 (parte operacional) + saldo do fornecedor só depois da triagem (RN-21) + ficha técnica Produto × Técnica (FTPT) no Gifts, editada só pelos líderes técnicos do Fast e herdada pela O.S. do Design; aceite/devolução da O.S., receita aprovada e proposta de ajuste da ficha no Fast, todos [A CONSTRUIR] (regra do dono, 06/12/2026; anexo FICHA-TECNICA-DESIGN-FAST §2, §5, §8) | `supply_pedido_compra_id`, `design_os_id`, `loggi_coleta_id`; transportadoras no Singu | Logística, Lalamove 1690, Expedição Entradas, Recebimento 2178, Gravação, Manuseio |
| **4 — Faturar, entregar e receber** | NF e boleto no Finance V2 (fim do Painel da VPS), despacho e rastreio no Loggi, cobrança pelo Zapp | C9, C10 (final), C11 + venda aprovada → contas a receber (PRs #1079/#770) + configurar a conta do Asaas (o código já aponta para a API de produção, atrás da chave geral: [CONSTRUÍDO, SEM TESTE]) + levar as regras do Painel Financeiro da VPS (plano-D23, plano-D30, plano-D31) antes de desligá-lo (V5-08) | `finance_titulo_id` ligado ao `champions_pedido_id` (fim do `bitrix_deal_id`) | NF, Boleto, Saídas, Entregas, Contas a Receber |
| **5 — Pessoas, IA e gestão** | O DP abastece todos; a IA de cada sistema passa pelo Fator X; painel de diretoria | C12 (com saída de eventos do DP); migração da IA para o Fator X (**atalho:** em Champions, Gifts, Sicoob, Supply, Design, DP e Visão a IA já passa por um único módulo; trocar esse módulo migra 105 funções de uma vez; V4-08); Visão/Sentinela/Task lendo o DP | `dp_colaborador_id` em todos os logins; `fatorx_agente_id`. **Antes de renomear tabelas antigas, remover do código quem as lê, ou deixar uma view de compatibilidade** (V4-18) | DP, RH, Produtividade, Metas; aposentadoria final |

Onde entram as decisões de 06/12 (detalhe na 9.4.1): **antes da Onda 1**, parar o expurgo de 730 dias do Zapp (DD-45);
**Onda 1**, carteira DD-41 no Singu, Lux → Singu (DD-46), linha do tempo de interações no Singu (DD-45) e o Zapp lendo
Singu e Champions (DD-47, passos 2 a 6 do anexo Zapp contexto §6.3); **Onda 2**, trava do PIX e alçada de pagamento no Finance
(DD-43) e compra com +2%/+3% também para gravação externa (DD-44); **Onda 3**, saldo do fabricado depois da triagem e
primeira peça de toda O.S. registrada no Fast (DD-39); **Onda 4**, avisos automáticos do Finance entregues pelo Zapp (DD-42).

### 9.4.1 O que as decisões do dono de 06/12 (DD-41 a DD-47) mandam construir

Conferido no código em 06/12/2026, só leitura. "Onda" = onde o trabalho entra no plano acima.

| Decisão | O que construir | Sistemas | Estado hoje (evidência) | Onda |
|---|---|---|---|---|
| **Expurgo do Zapp (DD-45)** | Desligar as 3 rotinas de 730 dias (mensagens, anonimização de contatos, registros) sem apagar o código; o que fica permitido limpar está na 9.6 | Zapp | **[CONSTRUÍDO] — desligado e aplicado em 06/12/2026.** Zapp #3714 mergeada em 06/12/2026 22:09 UTC (migration `20261204190000_lgpd1_desliga_expurgo_730.sql`: tira os 3 jobs `lgpd-purge-mensagens`, `lgpd-anonimiza-contatos`, `lgpd-purge-logs-90d`; prazos 730 → 36500; função e colunas preservadas; teste em Postgres descartável `pass 1 / fail 0`). Aplicada em produção: ledger `20261204190000`, 0 jobs `lgpd-*` em `cron.job`, prazos 36500 (comentário do agente na Zapp #3709, 06/12/2026). Antes do desligamento: 0 mensagens e 0 contatos atingidos (corpo da #3714). **Alerta:** a Zapp #3709 (aberta) traz `20261205150000_058_agendar_jobs_lgpd_purge.sql`, que agendaria de novo rotinas de apagar histórico de campanha (`lgpd-purge-talkx-dados`) **e comandos de voz** (`lgpd-purge-voice-logs`, 30 dias) — o dono decidiu guardar a voz para sempre (DD-101). A Zapp **#3713** (aberta, `claude/feat-resgate-completo-3632`, resgata a pilha inteira da #3632) traz a mesma `20261205150000_058_agendar_jobs_lgpd_purge.sql` (agenda `lgpd-purge-talkx-dados`, `lgpd-purge-ai-rate-limit` e `lgpd-purge-voice-logs`); a `20261206235500_lgpd1_desliga_expurgo_730.sql` que ela também traz só tira os 3 jobs do LGPD-1. **Não mesclar a 058 com esses jobs** (DD-45; DD-101) — alerta deixado nas duas PRs; só `lgpd-purge-ai-rate-limit` (controle técnico) não conflita | Já feito |
| **Carteira (DD-41)** | Status do cliente ativo / ex-cliente / prospect (fim de "inativo"); 20 empresas protegidas por vendedor por 6 meses; avisos ao vendedor a 90, 60, 30 e 15 dias do fim da proteção (entregues pelo Zapp); teto de 100 por semana; SDR cadastrado; regulamento de carteira de 2025 onde não contradiz (férias, falta, troca de vendedor, comprador que muda de empresa) | Singu (dono), Zapp (avisos), Champions (mostra) | **[PARCIAL]** — **atualização 06/12/2026, noite:** Singu #557 mergeada (22:25 UTC) com 6 migrations: trava do rodízio sem compras registradas e com interruptor `RODIZIO_LIBERADO`, "gira pra sempre", teto 100 por closer por onda, **20 protegidas** por vendedor (uma vez por ciclo de compra), papel `inteligencia_comercial` e validação da IC para empresa cadastrada pelo vendedor (aplicação em produção: NÃO VERIFICADO); Singu #561 (aberta) faz o teto valer de fato por execução. Continuam [A CONSTRUIR]: avisos 90/60/30/15 dias e SDR cadastrado. Texto da v1.2, antes das PRs: o rodízio do Singu existe, testado em transação desfeita, com os interruptores desligados (`RODIZIO_CLOSER_ATIVO`/`RODIZIO_SDR_ATIVO` = false, `20260924181919_rodizio_bloco2_motor.sql:5-6`), mas segue outra regra: ciclos de 180 dias e teto de 250 por vendedor por onda (`20260924153441_rodizio_bloco1_fundacao.sql:137-142`); sem limite de 20 protegidas, sem avisos 90/60/30/15 (nenhum aviso nas migrations do rodízio) e sem SDR cadastrado | 1 |
| **Lux → Singu (DD-46)** | O Lux capta redes sociais e fontes públicas e **entrega ao Singu** empresa e contatos (só dado profissional público); o Singu confere duplicidade antes de gravar e é o dono; desligar o envio ao Bitrix | Lux, Singu | **[A CONSTRUIR]** — a única saída do Lux é para o Bitrix (`Promo_Lux_V2/supabase/functions/oracle-push-bitrix/index.ts:80`); em 06/12 surgiu só o sentido contrário, espelho Singu → Lux de fornecedores e transportadoras (PR #459) (COB-C4 L01–L06, COB-C6 C6-LUX) | 1 |
| **Linha do tempo de interações (DD-45)** | Toda interação com o contato guardada para sempre no Singu: WhatsApp e ligação de WhatsApp (Zapp), SMS enviado e recebido (Zapp — recomendação), e-mail (Gmail/Fuxico), ligação de voz (Hello); cada uma com canal, direção, colaborador e pedido/orçamento | Singu (dono), Zapp, Fuxico, Hello | **[PARCIAL]** — o Singu tem `interactions` e a porta `sync_interaction_from_zapp`, mas o Zapp só manda um resumo por conversa encerrada, por uma fila parada à espera de 2 segredos (DD-23); ligação de WhatsApp, e-mail, voz e SMS ainda não chegam (anexo Zapp contexto §4.1). LGPD × guarda para sempre = DD-51 (pendente) | 1 |
| **Zapp com contexto do Champions e do Singu (DD-47)** | O atendente vê na conversa: carteira e vendedor dono, status do cliente, orçamento, pedido e etapa, crédito e cobrança, pós-venda; conversa nova de cliente da carteira cai no vendedor dono | Zapp, Singu, Champions, Finance (via Champions) | **[PARCIAL]** — exibição do vendedor dono e de parte do cadastro já lida do Singu; orçamento, pedido, etapa, cobrança e roteamento pela carteira [A CONSTRUIR] (anexo Zapp contexto §2, decisões Z-D1..Z-D10; ordem de construção §6.3) | 1 (passos 2–6), 4 (cobrança) |
| **Pagamento a fornecedor (DD-43)** | No Finance: pagar só na chave PIX cadastrada e validada, titular = CNPJ do fornecedor; troca de chave com 24 h de espera + videochamada gravada guardada para sempre na ficha do fornecedor no Singu e ligada ao pagamento; alçada sem teto de valor — até R$ 5.000 o analista financeiro, acima só a coordenadora financeira; "pago" bloqueado sem aprovação e recusa com motivo; fabricado 50/50 com saldo retido enquanto houver OCF; fornecedor novo homologado pelo coordenador de compras ou pelo diretor comercial. O Finance paga, anexa o comprovante e avisa "pago"; o **Compras (Supply)** envia o comprovante ao fornecedor pelo Zapp | Finance, Singu, Supply | **[A CONSTRUIR]**, com correção em PR: **Finance #772** (aberta, migration — aguarda o dono) faz o PIX só na chave cadastrada e validada há ≥ 24 h, titular = CNPJ, alçada por papel (até R$ 5.000 analista; acima só coordenadora; sem teto), "pago" bloqueado sem aprovação e recusa com motivo (pgTAP 32/32, Deno 764/0); **Supply #865** (aberta, RB-008) troca o "pago" do Supply por pedido de pagamento. **Divergência resolvida pela DD-120 (06/12/2026):** a chave e a validação têm dono = Singu (RB-015); o Finance guarda só uma cópia de leitura (`fornecedor_chaves_pix`, da #772) e paga só na cópia validada; até o RB-015 existir, a validação fica no Finance e migra depois. Texto da v1.2: `Promo_Finance_V2/supabase/functions/asaas-proxy/index.ts:732-800` aceita qualquer chave digitada (só trava de duplicidade); o Supply tem alçada de **solicitação de compra**, não de pagamento (`approval_rules`, [PARCIAL]); o Singu não tem tabela de chave PIX nem histórico de troca. O 2º 50% do fabricado é pago **depois da triagem aprovada no Estoki** (DD-48, decidida pelo dono em 06/12/2026). Pendente: DD-49 (RD Bonés por fatura mensal) | 2 |
| **Compra com sobra (DD-44)** | O Supply mostra vendidas × a comprar com +2% (vidro e porcelana +3%), também quando a gravação é externa | Supply | **[A CONSTRUIR]** (regra do dono de 06/12; a Onda 2 já registra o vendidas × a comprar como [A CONSTRUIR]); o pedido da gravadora LTP de 15–20% de sobra foi recusado. Pendente: DD-50 (perda acima de 2% na gravadora externa) | 2 |
| **Avisos automáticos (DD-42)** | O Finance gera e o Zapp entrega: contas a pagar e a receber da semana toda segunda às 07h; boleto 1 dia antes, no dia e em atraso, ao cliente e ao vendedor da carteira; relatório semanal "entregue sem faturamento" | Finance, Zapp, Loggi (entrega) | **[PARCIAL]** — o Finance tem régua de cobrança configurável por dias (`regua_cobranca`, `executar-regua-cobranca`, agendada todo dia às 09h: `20260825120000_fixes_pos_validacao.sql:29`), mas o WhatsApp só gera um link `wa.me` para alguém clicar (`whatsapp-ia-proativo/index.ts:498`), não passa pelo Zapp e não avisa o vendedor; aviso de segunda às 07h e relatório "entregue sem faturamento" não encontrados (busca no código) [A CONSTRUIR] | 4 |

## 9.5 O que cada sistema precisa fazer (lista de trabalho por sistema)

| Sistema | Precisa **receber** | Precisa **enviar** | Precisa **deixar de fazer** (duplicação) |
|---|---|---|---|
| Promo Gifts V4 | status do orçamento (Champions); mockup (Design) | orçamento completo ao Champions, no banco certo; layout ao Design; catálogo/técnicas por API | `sync-quote-bitrix`; `suppliers` próprio (passa a ler Singu); duas tabelas de técnica; guardar a chave de administrador do Singu (`crm-db-bridge`) |
| Promo Champions V2.1 | orçamento (Gifts); crédito (Finance); status de todos | pedido/itens a Finance (Champions #1079 + Finance #750/#776), Design, Supply (com valor e prazo), Loggi, Singu (`registrar_pedido_erp`); mensagens ao Zapp | `clients`, `products`, `suppliers` próprios; WhatsApp direto; sincronia Bitrix; roteamento de leads paralelo à carteira do Singu |
| SINGU V2 | empresas e contatos do Lux (DD-46); leads dos sites; compras do Champions; **toda interação com o contato** — Zapp (WhatsApp, ligação de WhatsApp, SMS), Gmail/Fuxico (e-mail), Hello (voz) — guardada para sempre (DD-45); videochamada gravada da troca de chave PIX na ficha do fornecedor (DD-43) | empresa/contato/fornecedor/transportadora por API e fila de eventos (hoje não tem nenhuma das duas); carteira e vendedor dono ao Zapp (DD-47); avisos de proteção da carteira a 90/60/30/15 dias, pelo Zapp (DD-41) | tabela `clients` interna (vazia; `customers` fica, é o papel cliente); WhatsApp próprio; webhook do Bitrix; regra de rodízio de 180 dias/250 por onda, que não segue a DD-41; status "inativo" (vira ex-cliente) |
| Zapp Web V2 | pedidos de envio de todos os sistemas (inclusive os avisos do Finance, DD-42, e os da carteira, DD-41); contexto do cliente lido do Singu e do Champions (DD-47) | cada interação — não só a conversa encerrada — ao Singu, com ligação de WhatsApp e SMS (DD-45); conversa ligada ao orçamento/pedido | `contacts` próprio como cadastro (vira vínculo ao Singu); `products` próprio; **expurgo de 730 dias** (desligado e aplicado em 06/12/2026, Zapp #3714); CSAT/NPS próprio que duplica o do Champions |
| Promo Finance V2 | pedido, pedido de pagamento, pedido completo; chave PIX validada e videochamada da troca (Singu) | crédito (a volta ainda nunca foi testada), pagamento efetuado com comprovante anexado (o Supply envia ao fornecedor), NF, título pago; avisos da DD-42 ao Zapp (segunda 07h; boleto D-1, no dia e em atraso, ao cliente e ao vendedor; "entregue sem faturamento") | `clientes`, `fornecedores`, `pedidos_compra` próprios; código do simulador de NF (a tela já está desligada); pontes Bitrix; **PIX em chave digitada** (`asaas-proxy/index.ts:732-800`: passa a pagar só em chave validada, com alçada até R$ 5.000 analista / acima coordenadora, DD-43); link `wa.me` da régua de cobrança (passa a entregar pelo Zapp) |
| Promo Design V2 | item do pedido; layout do Gifts; aprovação de Compras; qtd liberada pela triagem (Estoki) | O.S. fechada (Fast com arte e pedido; Supply para externa e fabricado — recomendação da DD-11, pendente; a DEC-05 aprovou só a guarda no Design); mockup (Gifts); O.S. de fabricado com +2% | `clients`, `catalog_products` próprios; quantidades digitadas à mão em texto livre |
| Promo Supply V2 | itens (Champions), O.S. (Design), pagamento efetuado com comprovante (Finance), recebimento (Estoki) | compra emitida, pagamento solicitado, coleta autorizada, status; vendidas × a comprar (+2%/+3%, também com gravação externa, DD-44); comprovante ao fornecedor pelo Zapp, uma vez só (DD-43); foto da primeira peça ao registro do Fast (DD-39) | `pagamentos` próprio (o gatilho que paga sozinho), `/recebimento`, `/estoque` próprios; `fornecedores` próprio; aprovação provisória pela conta "TI 02" |
| Loggi Flow V2 | coleta autorizada, romaneio pronto, NF | coleta realizada, frete selecionado, despachado, entregue | `clientes`, `fornecedores`, `transportadoras` próprios (dados de API ficam); WhatsApp direto; integração Lalamove própria (`lalamove-api`, `lalamove-tracking`, `lalamove-webhook`) — passa a pedir ao Lalamove V2 (plano-D2) |
| Lalamove V2 | corrida pedida pelo Loggi | status da corrida ao Loggi | envio direto de reserva pela Evolution; ponte Bitrix; chamar no Zapp uma rota que não existe (`_shared/channels/zapp.ts:9-11`, [DEFEITO]) |
| Estoki V2 | recebimento esperado, O.S., NF autorizada | conferido, triado (libera a gravação e o saldo do fornecedor), completo, despachado | `orders` (venda), `purchase_orders`, `clientes`, `suppliers` próprios; 22 funções de frete |
| Fast Gravações V2 | O.S. + material liberado; foto da primeira peça do fornecedor/gravadora (Supply) | gravado, perdas, embalado; registro e aprovação da primeira peça de toda O.S. (DD-39) | `techniques` próprias; ponte Bitrix; remessas próprias `/logistics` (tabela `shipments`) |
| DP V3 | — | colaborador/cargo/departamento a todos (precisa de fila de eventos ou API de leitura); comunicados pelo Zapp | sincronia com Bitrix; WhatsApp direto |
| Fator X V2 | pedidos de execução de agentes; conversas do banco atual do Zapp (hoje lê o banco antigo, [DEFEITO]) | respostas | escrita direta no Singu/Gifts (DataHub) |
| Promo Lux V2 | fornecedores e transportadoras do Singu (espelho de leitura, PR #459) | empresa e contatos (só dado profissional público) ao Singu, que confere duplicidade antes de gravar (DD-46) | `oracle-push-bitrix`; busca paga repetida sem teto de custo (9.6) |
| Hello V3 | telefones do Singu | cada ligação de voz à linha do tempo do contato no Singu (DD-45); ligações ao Champions | contatos vindos do Bitrix; gravação de lead e ligação no Bitrix |
| Fuxico V2 | e-mails do Gmail dos vendedores | e-mail enviado/recebido e rastreio (abriu, clicou) à linha do tempo do contato no Singu (DD-45) | sincronia com o Bitrix |
| Visão, Sentinela, Task Gifts | colaboradores do DP | alertas pelo Zapp; indicadores | cadastros próprios de pessoas; WhatsApp direto; no Sentinela, a cópia com chave de administrador de Singu, DP e Gifts (a do Singu tem [DEFEITO]: `sync-fonte-externa/index.ts:142-146`) |
| Brindes Sicoob V2 (portal) | catálogo do Gifts; empresas do Singu (leitura) | lead/pedido ao Singu + Champions | gravar direto no banco do Singu (admin/dev, `crm-db-bridge/index.ts:267-270,1280`) |
| Sites (Promo Brindes V1, Premium) | catálogo do Gifts | lead/pedido ao Singu + Champions | e-mail para o adm01 como "entrega"; WhatsApp direto (no V1, pronto e desligado) |
| Painel Financeiro da VPS, Zapp Web V3, Singu V1, Evolution API Stack, promo-site-porto | — | — | Ver o papel e o destino de cada um nas fichas curtas da Parte 6, §9 |

**Regras-alvo novas que a Parte 3 (v1.2) registra dentro dos passos, todas [A CONSTRUIR]** (vindas dos COB-C1..C6; detalhe e
evidência em cada passo):
- **Singu:** checagem de duplicidade em 4 formas e CNPJ único (P01); migrar para o Singu as bases paralelas de prospecção (base
  `prospeccao` da AtomicaBR, planilhas do CNPJá) e aposentá-las (P01); consulta "livre / com dono / em orçamento" antes do primeiro
  contato (P02, decisão pendente); ficha do fornecedor com homologação, condições (mínimo, horário de corte, prazo) e chave PIX (P21–P23);
  cadastro de transportadora com cidades atendidas (P35).
- **Zapp:** gateway de envio para os outros sistemas, com tipo de mensagem e linha do setor (P11); modelos de mensagem de Compras e
  Logística (P21–P27); roteamento pela carteira e distribuição manual no número geral (P05); linhas de setor, aquecimento e troca de
  número (P05).
- **Champions:** formalização P17 com travas e "pode fechar" como intenção de aceite; pedido de mudança com nova versão (P18, §3.9);
  três finais do orçamento (P13); comissão fechada todo dia 1 e premiações ao DP (P44).
- **Finance:** crédito com três consultas e substituto depois de 2 h (P16); um pedido de pagamento por compra com as parcelas (P23);
  dois saldos por pedido, "a remeter" e "a faturar" (P36); crédito do cliente e acordo de parcelamento (P40); conciliação das carteiras
  pré-pagas de frete (P41).
- **Supply:** uma solicitação por item; aprovação humana antes do pedido automático ao fornecedor; prazo contado do aceite;
  tradução dos status SPOT/XBZ; cadastro da gravadora e acompanhamento da gravação externa por quantidade (P21–P24, P32b).
- **Loggi/Lalamove:** validação de transportadora e motorista antes da 1ª contratação; 3 melhores por valor e por prazo com motivo;
  peso conferido contra a fatura; prazo de reclamação de sinistro (P26–P27, P35–P39, P41).
- **Estoki:** custódia de volume (contagem cega diária, volume não encontrado com prazo de 24 h, quarentena com etiqueta,
  crachá no coletor); conserto com no máximo 2 rodadas e volta à triagem; coleta só fecha com todas as caixas bipadas e pesadas
  (P28–P30, P34, P37).
- **Fast:** cronograma do manuseio e pendência "quantidade insuficiente" (P33); registro da primeira peça de toda O.S. (DD-39).

## 9.6 Riscos e alertas encontrados durante a auditoria

**Segurança.** Aqui só aparecem caminho e nome. Nenhum valor de segredo foi copiado. "Onda 0" e "Onda 0.5" nas tabelas desta 9.6 são as ondas de arrumação e credenciais da v1.2; na v1.3 elas correspondem ao horizonte "hoje e esta semana" das falhas FA (9.8), que corre antes e em paralelo à Onda 0 do plano de replicação.

| Alerta | Onde | O que fazer |
|---|---|---|
| Código do webhook do Bitrix escrito em texto aberto nos **8 de 8** fluxos n8n lidos (4 códigos diferentes); vários fluxos também guardam senhas e tokens de transportadoras e da XBZ (por exemplo, "Cotação Automatica LOG" e "Cancelar Pedido XBZ") | n8n da VPS (V6-C-01) | Trocar todos os códigos e senhas (dia de rotação, 9.8); não consertar o fluxo do legado (DD-90): nos herdeiros, segredo em cofre e webhook assinado (RB-004) |
| Os fluxos n8n recebem chamadas por endereço público, sem checar quem chama | webhooks em `webhook.atomicabr.com.br` (V6-C-02) | Não consertar o legado (DD-90): o herdeiro de cada fluxo exige assinatura `x-webhook-signature` + `x-timestamp` (RB-004, critério de pronto); o risco no legado até o corte é decisão do dono (DEC-18) |
| Servidor MCP do Bitrix "full" aberto sem credencial (acesso total ao REST, inclusive gravar e apagar) | `bitrix24-full-mcp-server.adm01.workers.dev` | Exigir `MCP_SECRET` ou desligar |
| O mesmo MCP do Bitrix entrega, pelo método `voximplant.sip.get`, as **senhas SIP das 5 linhas** de telefone (Fale Fácil) | `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md` §11; `fontes/MUDANCAS-E11.md` §2 (8.5 alerta); FA-03 | Fechar o MCP e **trocar as senhas SIP na Fale Fácil** (só o dono; 9.8) |
| Fluxo n8n `PIX - Validacao` (ativo): os três comandos que atualizam a tabela de chaves **não têm filtro** — validar uma chave PIX valida todas, inclusive as bloqueadas | `fontes/n8n/N8N-N3.md:10`, `:74` | Não consertar o legado (orientação do dono): o defeito é critério de pronto do RB-015; a exposição até o corte é decisão do dono (DEC-18; FA-09) |
| Bitrix → n8n: 21 chamadas em 20 BizProc **mais 118 dentro dos robôs de etapa** (17 no endereço de teste do n8n, 12 ainda ativas, entre elas a NF de venda), todas sem assinatura; 85–89 webhooks do n8n disparam NF, PIX e baixa sem autenticação | `fontes/bx2/ROBOS/ROBOS-RESUMO.md` §2 item 3; `fontes/e13/bitrix-robos.md` Correções nº 8; FA-27 | Padrão do dono nos herdeiros: assinatura `x-webhook-signature` + `x-timestamp` (RB-004, RB-143); no legado, decisão do dono até o corte |
| A mesma chave de **produção** da Lalamove escrita em 9 fluxos n8n (6 ativos; as cópias arquivadas continuam legíveis); `webhook - asaas` e `teste sicoob` respondem "aprovado" a qualquer chamada | `fontes/n8n/N8N-N3.md:18`, `:219`; `N8N-N4.md:18` | Rotacionar na ordem da 9.8; herdeiros com segredo em cofre (RB-090) e receptor assinado (RB-143) |
| O Gifts guarda a chave de administrador do Singu e pode gravar, alterar e apagar em 9 tabelas dele (com cargo + MFA; nenhuma tela usa a escrita hoje) | `Promo_Gifts_V4/supabase/functions/crm-db-bridge/index.ts:40,109,936` (V4-02, V1-D-07) | Onda 0.5: credencial só de leitura ou API do Singu |
| O portal Sicoob grava, altera e apaga direto no banco do Singu (papéis admin e dev) | `Brindes_Sicoob_V2/supabase/functions/crm-db-bridge/index.ts:267-270,1280` (V1-C-01) | Onda 0.5 |
| O Sentinela copia Singu, DP e Gifts com as chaves de administrador deles (PR #546, 06/12) | `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41` (V4-03) | Onda 0.5 |
| O DataHub do Fator X tem telas para editar, criar e apagar em Singu e Gifts (e em bancos antigos), conferindo só o login, sem papel e sem registro de quem alterou; a rota `/datahub` não é protegida como a `/admin`. Se a gravação passa de fato com a chave pública do destino: NÃO VERIFICADO | `datahub-query/index.ts:254-280,704,781,844,877`; `App.tsx:673` × `:684` (V4-01) | Onda 0: tirar a edição direta; usar a API do dono |
| Segredo (token do GitHub) dentro de conversa arquivada | `~/Acervo-IA` conversa `2025-12-26_sicoob-premium_2834102b.md` | Rotacionar o token |
| Segredos dentro do Acervo-IA | `~/Acervo-IA/projetos-claude/Adm01/LALAMOVE - N8N - BITRIX24/PROJETO.md:71`; `~/Acervo-IA/projetos-claude/Ti01/Solicitar Pedidos Importadoras/PROJETO.md:36` (chaves do fornecedor SPOT); `~/Acervo-IA/projetos-claude/Adm01/ASAAS - N8N - BITRIX24/docs/` (arquivos de credenciais) (V5). Também na conta Ti01: `GIFT STORE/` (chaves SPOT, XBZ, Supabase inclusive a de serviço, Cloudflare — 13 arquivos); `XBZ - MCP - V1/PROJETO.md`; `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/` (login do portal SPOT, Cloudflare); `API - ASIA IMPORT/docs/`, `API - SÓ MARCAS/docs/`, `API - SPOT V2/docs/`, `IMAGENS - SPOT - FASE 02/docs/`, `XBZ - SCRAPING - IMAGENS/docs/`; os 15 projetos "MCP - SUPABASE - LOVABLE CLOUD - …" (chave da função `migrate-helper`); `N8N - API/PROJETO.md` (Portainer e banco do n8n); `ZAPP WEB - DEPLOY - CORREÇÕES/PROJETO.md` (Evolution — dada como comprometida em jul/2026); `MCP - CLAUDE`; `PORTAINER` (API do Portainer, banco do GlitchTip); `MCP - SUPABASE - SELF HOSTED`; `VS CODE - MCP - VPS`; `API - LALAMOVE/docs/`; `FRENET/`; `MCP - SUDOESTE TRANSPORTES/`; `CREDENCIAIS - API` (listas completas no COB-C5: C5-GS-14, C5-CT-12, C5-LG-18, C5-IF-09) | Rotacionar e tirar do Acervo; depois da troca, marcar no Acervo que os valores estão vencidos; conferir em cada banco se a função `migrate-helper` ainda está publicada e se a chave da Evolution já foi trocada (NÃO VERIFICADO) |
| Credencial em arquivo do servidor | `\\192.168.1.200\Gestão\40 - SISTEMAS\…\PROMPT_CONTINUACAO_SENTINELA.md:11`; credenciais das APIs de fornecedores em `Bitrix24\Vision360\APIs\API Fornecedores\` (Asia, Spot, XBZ — 3 arquivos de texto; C2-31) | Rotacionar e mover para o cofre; a pasta fica só com a documentação |
| Histórico do repositório público do Sentinela com segredo | dossiê Sentinela | Rotacionar |
| Credenciais expostas do Lalamove | dossiê Lalamove | Rotacionar |
| Incidentes de segredo no Task Gifts e no `migrate-helper` do Match | dossiês Task Gifts / Match | Conferir rotação |
| Requisitos de segurança já pedidos pelo dono para o Bitrix, que os sistemas novos precisam herdar: login com 2 fatores, login restrito por IP, sem download, carteira restrita ao dono | `Bitrix24\Projeto Bitrix 2026\000 - Etapas - Segurança - Bitrix24 - Abner.xlsx` (V6-A-16) | Conferir em cada sistema antes de desligar o Bitrix |

**Operação.**

| Alerta | Onde | O que fazer |
|---|---|---|
| Alçada provisória no Supply: desde 06/12 03:16 UTC, qualquer valor precisa da aprovação da conta "TI 02" em 24 h; 294 aprovações pendentes vencem em 07/12 | Supply, `approval_rules` / `approval_workflows` (V2-OP-04) | Definir a alçada real (valores, aprovadores de Compras e Financeiro, escalonamento) |
| A sincronia de pedidos da XBZ no Supply parou em 04/12 15:57 UTC; a rotina segue registrando "sucesso", mas o vigia `xbz_sync_watchdog` abriu o alerta "Sincronização XBZ parada" em 04/12 18:15 UTC, ainda aberto em 06/12. Antes disso foi exercitada com 217 pedidos (05/10 a 04/12, 198 pagos) | Supply, cron da XBZ e `system_alerts` (V2; reconferido em 06/12, só leitura) | Corrigir a sincronia; conferir se o alerta chega a alguém (NÃO VERIFICADO) |
| A Lalamove chama no Zapp uma rota que não existe [DEFEITO] | `Lalamove_V2/supabase/functions/_shared/channels/zapp.ts:9-11` | Corrigir junto com o gateway de mensagens do Zapp |
| A cópia do Singu no Sentinela pede colunas que não existem e não pagina [DEFEITO]; a PR #547 (06/12) corrigiu só DP e Gifts | `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:142-146` no commit `dc0f25a79` (V4-03) | Corrigir antes de agendar |
| Expurgo de 730 dias no Zapp: 3 rotinas agendadas (mensagens, anonimização de contatos, registros) que falhavam por erro de permissão e foram consertadas na PR #3702 (06/12); a partir daí passam a apagar texto e mídia com mais de 730 dias. Contraria a DD-14 e a DD-45 (interações guardadas para sempre) | `Zapp_Web_V2/supabase/migrations/20261204160000_lgpd1_guarda_aceita_cron.sql:72-90,111-160` (anexo Zapp contexto §4.4) | **Resolvido em 06/12/2026:** desligado e aplicado (Zapp #3714, mergeada 22:09 UTC; ledger `20261204190000`, 0 jobs `lgpd-*`, prazos 36500 — 9.7). Vigiar as Zapp #3709 e #3713 (abertas), que trazem a `20261205150000_058_agendar_jobs_lgpd_purge.sql` e reagendariam `lgpd-purge-talkx-dados` (histórico de campanha) e `lgpd-purge-voice-logs` (voz, que o dono mandou guardar para sempre — DD-101): não mesclar a 058 com esses jobs. O que vale (C5-LG-13): mensagens, mídia e contatos não são apagados; contato excluído fica só marcado; registros técnicos do servidor (fila de webhook, eventos de conexão) podem ser limpos por prazo; registro de auditoria fica sem prazo; duplicadas por erro e pedido de eliminação (LGPD) só com autorização do dono, caso a caso — LGPD × guarda para sempre = DD-51 (pendente, jurídico) |
| Fotos, áudios e documentos que clientes mandam pelo WhatsApp ficavam em pastas abertas a quem tivesse o link, sem login (plano do Zapp V2, set/2026) | Zapp Web V2, armazenamento de mídia (`PLANO_ZAPP_WEB_V2_100_ETAPAS.md:22`, item E43); estado atual NÃO VERIFICADO (C5-LG-14) | Conferir e, se ainda abertas, fechar com link temporário assinado, numa janela combinada com o dono |
| A VPS AtomicaBR é **um único servidor**: Ubuntu 20.04 sem atualização de segurança desde mai/2025, sem backup externo automático; um reboot derruba n8n, WhatsApp antigo e os painéis Financeiro, Compras e Cotações. Regra 17 do dono: SSH desligado desde 16/08; toda operação pelo Portainer MCP; nunca `apt upgrade`, reboot nem autolock do Swarm. A infraestrutura muda só pelo repositório `atomica-swarm-infra` (mudança no Portainer vira registro em até 10 min) | `Acervo-IA/projetos-claude/Ti01/PORTAINER/docs/AUDITORIA-PORTAINER-2026-07-16.md:210-219`; plano 00-README:63; `REPOSITÓRIO - ATOMICABR - GITHUB/PROJETO.md` (C5-IF-02, C5-M-04) | Não mexer na VPS fora do Portainer; a saída é tirar dela o que é do pedido (Ondas 4 e 5). Volumes órfãos (MinIO 13,9 GB, MySQL) ficam guardados até decisão do dono |
| **Saída do Lovable Cloud:** alguns bancos (Estoki V2, Sales Machine V1 e outros) pertencem à conta do Lovable; cancelar a assinatura antes de transferir a posse faz perder o acesso. As "memórias" (Knowledge Base) dos projetos no Lovable — cerca de 1.834 em 13/04/2026, com regras de negócio — não têm cópia achada no Acervo-IA | `MCP - SUPABASE - LOVABLE CLOUD - ESTOKI_V2/overview.md:8-11,23`; `LOVABLE - MCP/docs/lovable_executive_report.md:20,114` (C5-ME-25, C5-IF-05) | Transferir a posse de todos os bancos antes de cancelar; exportar as memórias de cada projeto para o `docs/` do repositório (se já foi feito: NÃO VERIFICADO) |
| **Bancos antigos que conectores e documentos ainda citam** (Design, Estoki, Singu, Lux, DP, Multiplixe, Supply — versões antigas do Lovable; o do Supply está vazio) e endereços `*.lovable.app` | memórias dos conectores MCP da Ti01, `PROJETO.md:257-274` (C5-IF-06; lista completa no COB-C5) | Regra para agentes de IA: antes de ler ou gravar, conferir qual projeto respondeu contra o banco oficial do `AGENTS.md` do repositório; corrigir ou remover o conector errado |
| **Entrada de fornecedores sem alarme (reincidente):** a Spot parou de sincronizar em fev/2026 e de novo em jun/2026 sem ninguém perceber; a XBZ parou em 04/12 (linha acima). Frequência esperada pelos planos: Spot e Asia a cada 4 h, XBZ 1 vez por dia às 03:00 (até 36 chamadas por dia) | `GS/docs/DOC_ESTOQUE_REPOSICAO_SISTEMA.md:578`; `PLANO_IMPLEMENTACAO_XBZ_10_FASES.md:207-208,1449-1450` (C5-GS-05) | Gifts avisa o responsável pelo catálogo quando um fornecedor fica 2 ciclos sem atualizar, a sincronia não termina em 4 h ou mais de 5% dos itens dão erro; o estoque mostrado ao vendedor traz a hora da última atualização [A CONSTRUIR] |
| **Integração parada sem alarme** (vale para todas as filas, não só a XBZ) | plano CH-71 (`E01.md:3654`) e CH-11 (`E01.md:797`) (C5-E1-26, C5-E3-15) | Painel de saúde das integrações no Champions (módulo da DD-08): mensagem com erro por mais de 30 min gera alerta à TI pelo Zapp; reprocessar pelo painel. O plano de 26/11 pensava no Visão V2 (VI-01, VI-03), mas o Visão é videomonitoramento [A CONSTRUIR] |
| **Custo das ferramentas pagas de captação** (Apify, Lusha, LinkedIn, PhantomBuster): a conta da Apify foi bloqueada em 06/03/2026 por estourar o teto do mês em poucos dias, com buscas repetidas | `Acervo-IA/projetos-claude/Ti01/Apify - API/PROJETO.md` (C5-M-02) | No Lux: teto de custo por execução; não repetir busca de empresa/contato já no Singu; aviso à TI com 80% do plano gasto ou login expirado [A CONSTRUIR] |
| **E-mail com o domínio da empresa:** o DNS é cuidado por fornecedor terceirizado; DKIM do Google ativo, DMARC só monitorando, SPF cobre só o Google | `Acervo-IA/memorias-claude/Adm01/projects/EMAIL - ANTI SPAM/email-authentication.md` (C6-D-17) | Antes de qualquer sistema (Zapp, Champions, Finance, Lux) mandar e-mail com o domínio — inclusive os avisos da DD-42 —, incluir o serviço no SPF e assinar com DKIM, pedindo ao fornecedor do DNS |
| 474 conversas antigas Zapp → Singu aguardam 2 segredos | cofre do Zapp (V1-B-01, B-03) | Só o dono cadastra (DD-23). Os segredos liberam só essas antigas; item novo nasce quando a conversa é encerrada na tela do Zapp |
| CI vermelha na `main` | DP V3 (5 issues), Zapp (6), Loggi (1) em 06/12 | Investigar antes da onda que usar o sistema |

**Governança (só registro; nada foi mexido).** Em 06/12, às 16:59, um `git status` só de leitura mostrou trabalho fora do
lugar em clones que deveriam ser espelho da `main`:
- `~/projetos/Promo_Champions_V2.1` (na `main`): arquivos não versionados `supabase/functions/sales-dispatch/`,
  `supabase/migrations/20261207120000_sales_outbox_para_finance.sql` e uma pasta `_worktrees/` dentro do próprio clone.
- `~/projetos/Promo_Finance_V2` (na `main`): arquivos não versionados `supabase/functions/_shared/venda/`,
  `supabase/functions/receber-venda/` e `supabase/migrations/20261207100000_sales_outbox_recebimento.sql`.
- `~/projetos/Fast_Gravacoes_V2`: HEAD destacado (fora de qualquer branch) no commit da PR #420 (05/12), com a pasta não
  versionada `copilot-recupera-261203-1300-webhook/`.

Esses arquivos parecem ser rascunhos das PRs #1079 e #770 (a #770 foi fechada sem merge em 06/12 20:10 UTC; a `receber-venda` seguiu na Finance #776). Se isso é verdade: NÃO VERIFICADO. Quem cuida dos clones deve
conferir com o dono antes de qualquer limpeza.

## 9.7 O que já foi executado em 06/12/2026 (plano de replicação e decisões do dono)

> **Atualização da 1.4 (07/12/2026):** desde este retrato foram mescladas Zapp #3717 (RB-007), Champions #1081 (RB-042) e Loggi #708 (RB-092, migration ainda não aplicada) e abertas Finance #777, Champions #1083, Fast #577/#578, Design #261, Loggi #708 e Estoki #703. Estado atual, ordem de aplicação e descobertas: [anexos/ANDAMENTO-EXECUCAO.md](../anexos/ANDAMENTO-EXECUCAO.md).

Conferido com `gh pr view` / `gh pr list` em 06/12/2026, à noite (estado e data de merge); coluna CI = retrato de `statusCheckRollup`
às 23:32 UTC de 06/12/2026 (muda a cada execução). "Merge" de PR com
migration não prova aplicação em produção: só onde a tabela diz "aplicado" há prova.

| Sistema · PR | O que faz | Cartão / decisão | Estado em 06/12/2026 | CI (checks) | Evidência e o que falta |
|---|---|---|---|---|---|
| Zapp Web V2 · [#3714](https://github.com/adm01-debug/Zapp_Web_V2/pull/3714) | Desliga a limpeza de 730 dias: histórico de interações guardado para sempre | DD-45; FA-45 | **MERGEADA** 22:09 UTC e **aplicada** | 19 ok, 1 falha, 1 cancelado | Aplicação: ledger `20261204190000`, 0 jobs `lgpd-*` em `cron.job`, prazos 36500 (comentário na [#3709](https://github.com/adm01-debug/Zapp_Web_V2/pull/3709)); teste em Postgres descartável `pass 1 / fail 0` |
| Zapp Web V2 · [#3709](https://github.com/adm01-debug/Zapp_Web_V2/pull/3709) | Resgata 34 migrations da #3632 | — | ABERTA | 18 ok, 2 falhas, 1 cancelado | **Alerta já deixado na PR:** traz `20261205150000_058_agendar_jobs_lgpd_purge.sql`, que reagenda `lgpd-purge-talkx-dados` (campanhas) e `lgpd-purge-voice-logs` (voz, 30 dias); conflita com a DD-45 e com a DD-101 (voz guardada para sempre). **NÃO mesclar a 058 com esses jobs** |
| Zapp Web V2 · [#3713](https://github.com/adm01-debug/Zapp_Web_V2/pull/3713) | Resgata a pilha completa da #3632 (318 arquivos) e liga a trava de manutenção no compositor | — | ABERTA | 4 ok, 3 falhas, 11 em andamento | **Mesmo alerta deixado na PR:** traz a mesma 058 (agenda `lgpd-purge-talkx-dados`, `lgpd-purge-ai-rate-limit`, `lgpd-purge-voice-logs`); a `20261206235500_lgpd1_desliga_expurgo_730.sql` dela só tira os 3 jobs do LGPD-1. **NÃO mesclar a 058 com esses jobs** (só `lgpd-purge-ai-rate-limit` não conflita) |
| `promo-tarefas` · [#1](https://github.com/adm01-debug/promo-tarefas/pull/1) | Extrai o módulo Tarefas do Zapp para o repositório novo, com o banco atrás de um adaptador | RB-001; DEC-01 | **MERGEADA** 22:39 UTC | 1 ok | Repositório privado criado |
| `promo-tarefas` · [#2](https://github.com/adm01-debug/promo-tarefas/pull/2) | Migration-modelo das tarefas e as edges `tarefas-inbox` e `tarefas-api`, com as 3 travas contra duplicata | RB-003 | **MERGEADA** 22:49 UTC | 1 ok | Migration-**modelo**: cada sistema aplica a sua cópia na PR de adoção (lote do sistema) |
| `promo-tarefas` · [#3](https://github.com/adm01-debug/promo-tarefas/pull/3) | Kit de eventos: outbox, despachante assinado com retentativa e recebedor sem duplicar | RB-004 | **MERGEADA** 22:55 UTC | 1 ok | Modelo; cada sistema adota na sua PR |
| `promo-tarefas` · [#4](https://github.com/adm01-debug/promo-tarefas/pull/4) | `vendor-sync` escolhe as pastas que cada sistema recebe (`--pastas`) | apoio ao DEC-01 | **MERGEADA** 22:58 UTC | 1 ok | Seguem RB-002, RB-005..RB-007, RB-218 e RB-222 |
| Departamento Pessoal V3 · [#1042](https://github.com/adm01-debug/Departamento_Pessoal_V3/pull/1042) | Limite do vale (adiantamento) de 40% para 30% do salário e fim do parâmetro que aceitava até 100% | RN-15 (achado do E11: `adiantamento-salarial/index.ts:94`) | **MERGEADA** 22:28 UTC | 21 ok, 1 falha, 1 cancelado | Deploy da função: NÃO VERIFICADO |
| Departamento Pessoal V3 · [#1045](https://github.com/adm01-debug/Departamento_Pessoal_V3/pull/1045) | DP vira a fonte única de feriados e horas úteis por leitura assinada | RB-005; DEC-02; lote DP onda 0 | ABERTA — **aguarda o dono** (migration) | 20 ok, 1 falha, 4 em andamento | Vai depois da DP [#1038](https://github.com/adm01-debug/Departamento_Pessoal_V3/pull/1038) (42 migrations, aberta; CI 23 ok, 2 falhas) |
| Promo Supply V2 · [#865](https://github.com/adm01-debug/Promo_Supply_V2/pull/865) | Supply pede o pagamento ao Finance e deixa de pagar | RB-008 (cita RB-004, RB-009, DD-48); lote Supply onda 1 | ABERTA — aguarda o dono (migration) | 15 ok, 0 falha | Depende do RB-009 no Finance (Finance #777, abaixo) para o pedido virar conta a pagar |
| Promo Finance V2 · [#777](https://github.com/adm01-debug/Promo_Finance_V2/pull/777) | Pedido de pagamento do Supply vira conta a pagar por parcela, com gatilho e crédito | RB-009; lote Finance onda 1 | ABERTA — aguarda o dono (migration) | 4 ok, 8 em andamento, 1 cancelado | Par da Supply #865 |
| Promo Finance V2 · [#772](https://github.com/adm01-debug/Promo_Finance_V2/pull/772) | PIX a fornecedor só na chave validada, espera de 24 h, alçada por papel (até R$ 5.000 analista; acima só coordenadora; sem teto); recusa com motivo | DD-43; RB-010/RB-016; FA-09 | ABERTA — aguarda o dono (migration) | 13 ok, 2 falhas, 1 cancelado | pgTAP 32/32, Deno 764/0. Falta: aplicar; cadastrar quem ocupa cada papel da alçada (analista financeiro = Clarkson Gabriel; coordenadora financeira = Danila Silva — pendência na Parte 10.2); telas de cadastro/validação da chave; a tela `TransferenciaPixDialog` passa a ser recusada até ser ligada. Chave guardada no Finance × RB-015/DD-43 (ficha no Singu): **resolvido pela DD-120** — dono Singu, cópia de leitura no Finance; até o RB-015, a validação fica no Finance |
| Promo Gifts V4 · [#4529](https://github.com/adm01-debug/Promo_Gifts_V4/pull/4529) | Orçamento chega ao Promo Champions com itens e vira pedido (banco certo, porta `receive-quote-webhook`, rateio do total nos itens, 422 se incompleto) | RB-033; conexão C1; corrige o [DEFEITO] do P10; FA-19 | ABERTA (sem migration) | 9 ok, 3 pendentes, 0 falha | 31 testes Deno; contrato validado contra o zod do Champions. Falta: CI verde; envio real (NÃO VERIFICADO); conferir que o `QUOTE_SYNC_API_KEY` do Gifts é o mesmo do Champions e preencher o `external_seller_map` (vendedor do Gifts → vendedor do Champions), sem isso a venda entra sem vendedor (pendência do dono na Parte 10.2); o Champions ainda ignora `singu_empresa_id` (C2) |
| Promo Gifts V4 · [#4523](https://github.com/adm01-debug/Promo_Gifts_V4/pull/4523) | Só trocava a URL do Champions | substituída pela #4529 | **FECHADA** 23:23 UTC (fechamento aprovado pelo dono em 06/12) | — | Conteúdo preservado nas tags `arquivo/2026-12-06/claude-fix-champions-url-261206-1830` e `arquivo/2026-12-06/pr4523-head-final` |
| Singu V2 · [#557](https://github.com/adm01-debug/Singu_V2/pull/557) | Rodízio: trava sem compras, gira pra sempre, teto 100, 20 protegidas, validação da IC | DD-41; RB-224 (prova RB-214) | **MERGEADA** 22:25 UTC | — | 6 migrations; aplicação em produção: NÃO VERIFICADO |
| Singu V2 · [#561](https://github.com/adm01-debug/Singu_V2/pull/561) | Teto real de clientes novos por closer por execução e por onda | DD-41 | ABERTA (empilhada na #557; migration) | 6 ok, 1 falha, 3 em andamento, 1 cancelado | Replay de 1.149 migrations em Postgres descartável. O dono aprovou "100 por semana"; a #561 faz 100 por closer — recomendação: 100 por semana por closer; confirmar com o dono (Parte 10.3) |
| Singu V2 · [#562](https://github.com/adm01-debug/Singu_V2/pull/562) | Carteira: pesquisa de existência, fila da IC, 20 protegidas, selos e alertas | DD-41 | ABERTA (empilhada na #557; DDL — aguarda o dono) | 4 ok, 1 falha | — |
| Promo Champions V2.1 · [#1079](https://github.com/adm01-debug/Promo_Champions_V2.1/pull/1079) + Finance [#776](https://github.com/adm01-debug/Promo_Finance_V2/pull/776) / [#750](https://github.com/adm01-debug/Promo_Finance_V2/pull/750) | Venda aprovada → contas a receber | RB-141 (depende); P19 | ABERTAS (a Finance #770 foi fechada sem merge em 06/12 20:10 UTC e incorporada à #750) | #1079: 25 ok, 1 falha · #776: 10 ok, 4 falhas · #750: 3 ok | Dependem de migration no Finance. **A #750 (`receber-venda-aprovada`) e a #776 (`receber-venda`) criam duas funções diferentes para o mesmo evento: escolher uma antes de mesclar** |
| Zapp Web V2 · [#3663](https://github.com/adm01-debug/Zapp_Web_V2/pull/3663) | Desliga a integração do Zapp com o Bitrix (sem apagar código) | RB-031 (não duplicar); onda 8 do Zapp | ABERTA | 17 ok, 3 falhas, 1 cancelado | — |

**Leitura para o dono:** em 06/12/2026 saíram do papel 4 itens (limpeza do Zapp desligada, `promo-tarefas` com RB-001, RB-003 e
RB-004, vale 30%, regras de carteira); a Gifts #4523 foi fechada. Pelo menos 9 PRs com migration esperam a sua aprovação por lote
(DP #1038 e #1045; Supply #865; Finance #772, #777 e #768; Singu #561 e #562; e as Finance #750/#776 da venda aprovada) — pendência
do dono na Parte 10.2. Antes de mesclar as Zapp #3709 e #3713, tirar a 058 que religa rotinas de apagar.

## 9.8 Riscos mais graves da arquitetura (FA) e o que só o dono pode fazer

Fonte: `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-01..FA-57: FA-01..56 das conversas com agentes de IA; FA-57 da revisão de 06/12 — dado pessoal/financeiro em URL nos robôs do Bitrix), extraído em
`fontes/e13/falhas-fa.md` (todos os 56 cobertos; 36 ligados a passos da Parte 3 — seção 3.11 — e 20 só transversais).
Horizonte = seção 5 do anexo (5.1 hoje/esta semana · 5.2 próximas 2–4 semanas · 5.3 depois); "só o dono" = seção 6.

| # | FA | Gravidade | Por que é grave | Horizonte | O que só o dono pode fazer | Estado em 06/12/2026, noite |
|---|---|---|---|---|---|---|
| 1 | FA-45 | crítica | Limpeza de 730 dias apagaria histórico de clientes às 04:17 UTC de 07/12 | 5.1 | Aprovar o desligamento | **Resolvido:** Zapp #3714 mergeada e aplicada (9.7); vigiar as #3709 e #3713 (não mesclar a 058) |
| 2 | FA-53 | crítica | WhatsApp parado desde 05/12/2026 17:36 (nenhuma mensagem gravada depois disso; 0 mensagens em 06/12, segundo o anexo); a empresa depende de 1 número, 1 servidor, 1 chave e 1 pessoa | 5.1 e 5.3 | Pedir à TI a conferência da Evolution GO e do webhook; número reserva e número oficial da Meta | NÃO VERIFICADO nesta edição |
| 3 | FA-01 | crítica | Chave do Asaas que faz PIX de saída e chaves de administrador de 9+ bancos em texto, sem troca comprovada | 5.1 (onda O0.5 do anexo) | Dia de rotação, na ordem: Asaas → Supabase → Evolution GO → GitHub → Portainer/Cloudflare/Vercel → n8n → Bitrix → Fale Fácil → demais | Aberto |
| 4 | FA-09 | crítica | Nenhum caminho de pagamento tem alçada, chave validada e trava de duplicidade | 5.2 (o anexo põe em 2–4 semanas, apesar de crítica) | Aceitar ou não o risco dos fluxos n8n que pagam por webhook aberto até o corte | Em PR: Finance #772, Supply #865 (aguardam o dono) |
| 5 | FA-26 | crítica | Compras, gravação externa, frete e financeiro reais estão nos painéis da VPS, num banco sem backup e sem trilha | 5.1 e 5.2 | Autorizar cópia externa do banco da VPS e cópia só-leitura do código dos painéis | Aberto |
| 6 | FA-03 | alta | Endereços que leem ou apagam qualquer banco, pedem coleta, geram PIX e entregam senhas de telefone (MCP do Bitrix "full" com as senhas SIP) | 5.1 | Segredos dos Workers MCP; desligar o Bitrix "full"; trocar as senhas SIP | Aberto (9.6) |
| 7 | FA-02 | alta | 26 repositórios públicos com chaves no histórico e dados de folha, finanças e clientes | 5.1 | Decidir custo de Actions/runner; tornar privados; pedir purga; arquivar o Zapp V3. Já há decisão de 26/11 (plano-D15: continuar público, por verba); tornar privado = **rever a D15** (C7, v1.5; C7-A-06) | Aberto |
| 8 | FA-27 | alta | 85–89 webhooks sem autenticação disparam NF, PIX e baixa; segredos no Drive de um freelancer | 5.2 | Credenciais de freelancers e do backup; aceitar o risco até o corte | Aberto |
| 9 | FA-04 | alta | Receita para extrair chave de serviço espalhada; a função `migrate-helper` voltou no Fast | 5.1 | Os bancos que tiveram `migrate-helper` entram na rotação | Aberto |
| 10 | FA-06 | alta | Ex-colaborador com acesso ao Finance; CPF, salário e banco copiados com chave de administrador | 5.1 | Rotação; aprovar a DDL das PRs de acesso | Aberto |
| 11 | FA-05 | alta | ~57 mil empresas e ~48 mil clientes legíveis com a chave pública do Singu; qualquer logado apaga empresa | 5.1 | Aprovar o fechamento do Singu | Aberto |
| 12 | FA-10 | alta | Folha sai do DP com teto de R$ 50 milhões por lote, sem alçada do Finance; risco de pagamento em dobro | 5.2 | Confirmar o Finance como dono do vale (DEC-14) | Parcial: vale 30% mergeado (DP #1042) |
| 13 | FA-11 | alta | NF de remessa com 1/4 do valor já emitida sem aval do contador | 5.1 | Levar ao contador NF de remessa 1/4, modelo RR/SP e DIFAL (DEC-04) | Aberto |
| 14 | FA-33 | alta | Agentes já apagaram tabela de 202 mil linhas, backup de 626 MB e cotações sem cópia | 5.1 | Trocar os conectores MCP de produção usados em chat para só leitura | Aberto |
| 15 | FA-34 | alta | Backup roda no PC do dono; 7 bancos sem backup; cópias de teste podem chamar a produção | 5.1 e 5.2 | Passar numa lista só os acessos dos 7 bancos sem backup | Aberto |

Os 41 FA restantes (por passo, na Parte 3 §3.11; transversais e cobertura em `fontes/e13/falhas-fa.md`) incluem: identificador
universal de cliente e colaborador inexistente (FA-13, FA-14); centro do pedido sem contrato único no Champions e pontes no banco
antigo (FA-18 a FA-20); sistemas novos ainda criando integração com o Bitrix depois de 25/11 (FA-21); bancos que não podem ser
recriados pelo GitHub (FA-32); 3.271 apontamentos graves de revisores em PRs mescladas, só 21% resolvidos (FA-35); "pronto" sem
prova (FA-36); decisões do dono perdidas ou desfeitas por agente (FA-40, FA-46 a FA-52). Sem horizonte nem dono no anexo:
FA-36, FA-37 e FA-41 (fora das seções 5 e 6); FA-12, FA-50 e FA-52 só aparecem como decisão do dono. **O que deu certo e deve ser
mantido** (anexo §4): contrato v2 de 26/11 com envelope, HMAC e dedupe; filas duráveis do Zapp, Supply e Champions; gate de
migrations do DP; replay em Postgres descartável; a PR #3714 como modelo de trabalho de agente; regras de 30/11.
