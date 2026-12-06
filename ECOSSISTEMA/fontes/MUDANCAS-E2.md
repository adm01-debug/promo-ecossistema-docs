# MUDANÇAS-E2 — Parte 3 (Jornada do pedido) e Parte 4 (Departamentos)

Editor: E2 · Data: 06/12/2026 · Arquivos: `capitulos/03-JORNADA-DO-PEDIDO.md`, `capitulos/04-DEPARTAMENTOS.md` (original intacto em `capitulos-v1.0-original/`).
Critério: 5 marcas de construção; regras do dono (RN-xx, plano-Dxx) vencem o manual 1.0; conflitos entre regras do dono marcados "CONFLITO — ver Parte 10".

## A. Mudanças na Parte 3

| # | Trecho | Antes → Depois (1 linha) | Origem |
|---|---|---|---|
| 1 | Abertura | sem modelo de compra → "compra sob demanda depois da aprovação; tudo passa por SP; sem entrega direta nem material do cliente (plano-D19)" | V5-09 |
| 2 | Abertura | só fontes do manual → + README do dono (RN-01..36, plano-D1..D60) e validações V1/V2/V5/V6 | Brief |
| 3 | Coluna HOJE | [REAL]/[PARCIAL]/[PLANEJADO]/[QUEBRADA] → 5 marcas, com legenda | Brief, V3 M-03 |
| 4 | §3.0 | "8 fases e 45 passos" → "8 fases e 46 passos (P01–P45 + P32b)"; diagrama mermaid e índice de passos com marca por passo | V3 I-01, G-02 |
| 5 | Caminhos | "Regra dos três caminhos" → "quatro caminhos" (+ gravação terceirizada; fabricado liso com nota) | V3 I-03, V2-OP-09 |
| 6 | Caminhos | peça piloto sempre → só se o cliente pediu (RN-12); saldo do fabricado → depois da triagem (RN-21) | RN-12, RN-21 |
| 7 | Status | 17 status → 19, com Em separação no fornecedor, Armazenado aguardando, Transporte interno, Gravação terceirizada, Pendência/Troca; aviso do funil 42 | V6 B-06, B-07 |
| 8 | Status | + `os.aceita`/`os.devolvida` (linha 4) e `gravacao.setup_aprovado` (linha 11) | Coordenação (anexo ficha técnica) |
| 9 | Nota HOJE | "ninguém grava" → [A CONSTRUIR] + filas de saída já construídas (`webhook_outbox`) | V1-D14 |
| 10 | P01 | + RN-27 (vendedor não usa o Lux), LGPD religião, trava de CNPJ (221 repetidos) | RN-27, V5-38, V1 A-06 |
| 11 | P02 | regra única → carteira/rodízio (RN-03) × lead novo à mão (RN-06), RN-19, RN-20, plano-D39; risco do rodízio sem histórico (plano-D42); três motores de distribuição (Singu, Zapp, `/lead-routing` do Champions) | V5-19, V1 A-05, A-14, D05, B-06 |
| 12 | P03 | + regras de prospecção 2024; cadência [CONSTRUÍDO, SEM TESTE]; porta do Zapp desligada | V5-39, V1 A-15 |
| 13 | P04 | Sicoob → [CONSTRUÍDO] como sistema próprio; entrega ao Champions [A CONSTRUIR] (DD-19) | V1, DD-19 |
| 14 | P05 | + conferência "já foi cliente/indicação"; SLA 1 h (RN-16); regras de atendimento do Zapp; RN-17; Fuxico não avisa o Champions; fila Zapp→Singu [PARCIAL] | V6 A-04, V5-37, V1 B-01, B-11 |
| 15 | Fase 1 | + régua 4/24/48 h de retorno (BizProc 4852), follow-up plano-D3, validade 7 dias (RN-05), parado 15 dias (RN-20) | V6 B-03, RN-05, RN-20 |
| 16 | P06 | + casamento de cliente por e-mail/telefone, descarta id do Singu | V1-D09 |
| 17 | P07 | + desconto 15%/gestor (RN-04, Q11), preço de gravação ×2,15, margem 2× (confirmar), política de frete (confirmar); desconto [DEFEITO] (`query-policy.ts:524-526`) | RN-04, V5-28, V5-13, V5-11, V1-D06 |
| 18 | P08 | + prioridade = pedido fechado; SLA 8 h (RN-16); IA → NÃO VERIFICADO | V6 A-08, RN-16 |
| 19 | P09 | + rodadas sem limite (RN-23) | RN-23 |
| 20 | P10 | [QUEBRADA] → [DEFEITO] com `quote-sync-promo-champions/index.ts:16` (banco antigo) e `quotes_inbound` sem tela; PDF n8n "15 dias" × RN-05 | V1-D08, V6 |
| 21 | P11 | WhatsApp pelo Zapp → [CONSTRUÍDO, SEM TESTE] direto do provedor, link do PDF 30 dias | V1-D11 |
| 22 | P12 | + SPA 1954 (análise do comprador); Fuxico [DEFEITO] (envio falso) | V6 B-11, V1 B-10 |
| 23 | P13 | motivo de perda "a construir" → [PARCIAL] (existe desde 02/12, opcional; lista Valor/Prazo/Atendimento/Desistiu); aprovação por link → portal Sicoob [CONSTRUÍDO] reaproveitável; volta ao Gifts [DEFEITO] | V1-D02, V1-D03, C-02, V6 A-03 |
| 24 | P14 | + tipo de pedido e número C<vendedor>; conversão perde gravação [PARCIAL] | V5-33, V1-D10 |
| 25 | P15 | + modo fiscal **CONFLITO** plano-D16 × RN-18; qualidade do cadastro do Singu | RN-18, V1 A-11 |
| 26 | P16 | regra antiga → RN-07..10 completa (50% sinal, 90 dias, 14 dias, 3x > R$ 5.000, bloqueio 15 dias), Serasa (plano-D33), 2 h (RN-16); **CONFLITO** 30% × 50%; [REAL] → ida [CONSTRUÍDO] / volta [CONSTRUÍDO, SEM TESTE] | RN-07..10, V6 A-02, V1-D01, V2-OP-01 |
| 27 | P17 | formalização genérica → só e-mail corporativo (RN-24), modelo de e-mail em uso; comissão e meta nascem aqui (RN-02, RN-25) | RN-24, V5-07 |
| 28 | P18 | + peça piloto e "faturar parcial" no item; envio ao Supply [DEFEITO] (sem valor/prazo, `20261128130000_…sql:196-206`) | RN-12, plano-D17, V2-OP-11 |
| 29 | P19 | + boleto 14 dias pelo modo fiscal; **data-limite de despacho** definida pela Logística; PRs #1079/#770 | V6 A-12, V1-D04, V2-OP-16 |
| 30 | Fase 3 | + nota de paralelismo (liso: O.S. ∥ compra) e Compras define a ordem do dia | V2-OP-18, V5-26 |
| 31 | P20 | + regras de Artes; prioridade [DEFEITO] (`fast_gravacoes.ts:61`); envio ao Supply desligado [DEFEITO] (`20261203160000_…sql:14-50`); arte guardada mas não enviada | V5-27, V2-OP-02, 03, 12 |
| 32 | P20 | "tiragem +2%" → **quantidades da O.S.** (lisa: vendida + liberada pela triagem; fabricada: +2%); [PARCIAL] com `…20260317181517_…sql:25,31-32` e `ServiceOrder.tsx:760,772` | Regra do dono 06/12/2026 |
| 33 | P21 | + 3–5 secundários, troca de produto, homologação provisória (RN-22), SLA 8 h; alçada provisória "TI 02"; **quantidade vendida × a comprar (+2% / +3% vidros e porcelanas)** [A CONSTRUIR] | V5-23, V6 A-17, V2-OP-04, regra do dono 06/12 |
| 34 | P22 | + quantidade a comprar; alteração de valor; RN-11; XBZ espelho [CONSTRUÍDO] parado desde 04/12 | V5-12, V2-OP-14, regra do dono 06/12 |
| 35 | P23 | saldo "no despacho/triagem" → sinal até 50%, saldo após triagem (RN-21), OCF retém (RN-34), visões antifraude; pagamento próprio do Supply [DEFEITO] (`20261113122251_…sql:228,260`) | RN-21, RN-34, V6 A-15, plano-D1, V2-OP-07 |
| 36 | P24 | peça piloto sempre → só se pedida, com foto; **CONFLITO** do saldo do fabricado (3 momentos); fabricado com +2% | RN-12, V5-03, V2-OP-08, V6 A-17, V6 C-05, regra do dono 06/12 |
| 37 | P25 | + levantar NF, valor, volumes e peso antes de cotar | V6 A-19 |
| 38 | P26–P27 | + plano-D2, plano-D14, regras Lalamove, confirmação de quem recebeu; Lalamove [CONSTRUÍDO] | V5-46, V6 A-18 |
| 39 | Fase 5 | + bloco de rastreabilidade e custódia (RN-33/35), plano-D50/51/55 | RN-33, RN-35 |
| 40 | P28 | conferência completa → Entrada só conta volumes; Triagem abre | V5-30 |
| 41 | P29 | + OCF/quarentena (RN-34), plano-D53/D60, crédito XBZ, saldo liberado; **quantidade liberada para personalização** vai à O.S. | V5-10, RN-34, regra do dono 06/12 |
| 42 | P31 | + ordem do funil de Gravação ao vivo (B-08) e funil curto das técnicas de apoio; O.S. com quantidade vendida e liberada | V6 B-08, regra do dono 06/12 |
| 43 | P32 | peça piloto sempre → só se pedida (RN-12); perdas RN-13; Q23 tiragem → sobra vem da compra (+2%/+3%) | RN-12, RN-13, regra do dono 06/12 |
| 44 | P31, P32, P32b, P20 | + "Ficha técnica de gravação — ver `capitulos/anexo-FICHA-TECNICA-DESIGN-FAST.md`" com `os.aceita`, `os.devolvida`, `gravacao.setup_aprovado`, `receita.aprovada` | Coordenação |
| 45 | P32b | + duas rotas, romaneio ida/volta, 1ª peça, auditoria antes de pagar | V2-OP-10, V5-29, V6 A-07 |
| 46 | P33 | + START/STOP, pendências padrão, cronograma de Compras | V6 A-09, V5-26 |
| 47 | P34 | + presente do comprador, pedido incompleto | V5-32, V6 A-10, V5-16 |
| 48 | Fase 6 | + quadro "faturamento × modo fiscal": remessa + venda após a entrega (Closer confirma data e meio de pagamento e pede NF de venda e boleto) × venda na saída; **CONFLITO** plano-D16 × RN-18; **CONFLITO** venda à ordem × plano-D19 | V6 A-01, V5-14 |
| 49 | P35 | + aprovação da cotação (2024), aéreo/ônibus, modais e nota 1–10; **Jamef/Braspress/Total Express/FedEx já cotam no n8n** ("Cotação Automatica LOG") | V5-36, V6 A-11, C-04 |
| 50 | P36 | NF "simulador" → [A CONSTRUIR] "Emissão indisponível" (`NovaNFeForm.tsx:219,477`); Asaas sandbox → [CONSTRUÍDO, SEM TESTE] apontando para produção (`asaas-proxy/index.ts:44,166-171`) | V2-OP-05, V2-OP-06 |
| 51 | P37–P39 | + via assinada, foto da coleta, funil 1476; SEFAZ; reentrega (RN-14) | V6 A-10, B-10, V5-36, RN-14 |
| 52 | P42 | movido para antes de P40; pipeline Pós-Venda (A-01); defeito pós-entrega (RN-26) | V6 A-01, V5-40, RN-26 |
| 53 | P40 | + NF de venda a pedido do pós-venda, aviso ao vendedor antes de cobrar, RN-09 | V5-15, RN-09 |
| 54 | P41 | + fatura quinzenal da Rodonaves, Q55 | V5-36 |
| 55 | P43 | + listas padrão de pendência e transporte interno | V6 A-14 |
| 56 | P44 | comissão "REAL" → [DEFEITO] (nasce em `won`/`completed`, `20261013130000_…sql:32-36`) frente a RN-02; regra completa RN-01/02/03/25, plano-D41; nota da lição de out/2026 | RN-02, V5-02 |
| 57 | P45 | + `registrar_pedido_erp` [CONSTRUÍDO, SEM TESTE], ninguém chama; plano-D42 | V1 A-01 |
| 58 | §3.9 | + cliente novo (CONFLITO 30×50), inadimplente, cancelamento (RN-11), tipos de pedido, amostra (limite é da SPOT), venda à ordem (CONFLITO), pedido incompleto, valor máximo por nota, reentrega, defeito pós-entrega, perda acima de 2% (RN-13); "Regra antiga D6" → "plano-D6" | V5-20, 21, 33, 35, 16, RN-11/13/14/26 |
| 59 | §3.10 | D0, D0–D1… → Dia 0, Dia 1…; + RN-16, plano-D51, data-limite, Entrega + 3 dias (NF de venda), Entrega completa + 14 dias (boleto); **CONFLITO** 21–30 × 15 dias (Q24); régua de prazos de tarefas (2 dias antes → hoje → +1 → +2 → +3) | V6 A-13, RN-16 |
| 60 | Toda a Parte | IDs de achados do V1 escritos "V1-Dnn" (nunca "D-xx" solto) | Brief regra 2 |

## B. Mudanças na Parte 4

| # | Trecho | Antes → Depois (1 linha) | Origem |
|---|---|---|---|
| 1 | Abertura | "23 departamentos oficiais" → 27 no Bitrix ao vivo + taxonomia de 23 (24 com Contabilidade futuro) | V3 C-05, V5-41 |
| 2 | Nota de pessoas | "não existe organograma nominal de 2026" → chefes e equipes do Bitrix ao vivo em 06/12 (58 ativos); anos anteriores como histórico | V3 C-05, L-04 |
| 3 | Nova §4.0 | tabela Bitrix (27) × taxonomia, com chefe e ativos; 3 pontos para o dono | V3 C-05 |
| 4 | Mapa | SDR P02–P03 → P03; Closer + P02 (coordenação); Logística + P19; Contas a Pagar + P32b; DP + P44; linhas Contabilidade e Diretoria (DD-08); "decisão pendente" → DD-09 | V3 I-04, I-08 |
| 5 | 4.1 | + RN-27, LGPD, rotina diária 08:20/08:30/09:20 da empresa; ninguém ativo (Gabriel prospecta pela TI) | V5-25, V5-38, V3 C-05 |
| 6 | 4.2 | "Diretriz 5 times" → NÃO VERIFICADO; 0 SDR ativo; regras de prospecção; RN-20; "0 cadências / 19.102 leads" → marcas de construção | V3 S-02, V5-39, Brief |
| 7 | 4.3 | vendedores 2024 → 8 ativos de 06/12; prazos 4/24/48 h; pipeline Pós-Venda; motivo de perda; regras RN-01..06, 11, 19, 24..26; metas R$ 400 mil e 30 pedidos; prêmios (confirmar com o dono); "comissão [REAL]" → [DEFEITO] | V6 A-01, A-03, A-05, B-03, B-11, V5-34, V5-35 |
| 8 | 4.4 | + prioridade = pedido fechado; RN-16, RN-23; [PLANEJADO] → [PARCIAL] (editor existe) | V6 A-08 |
| 9 | 4.5 | "tiragem adicional automática +2%" → **quantidades da O.S. (regra do dono 06/12)**; regras de Artes; [DEFEITO] prioridade e envio ao Supply; ficha técnica (anexo) | Regra do dono 06/12, V5-27, V2-OP-02/03, coordenação |
| 10 | 4.6 | equipe ao vivo; **quantidade vendida × a comprar (+2%/+3%)** [A CONSTRUIR]; RN-21/22/34, plano-D37/53/60, 3–5 secundários, homologação por nota, alteração de valor, Compras define a ordem do dia; **CONFLITO** saldo do fabricado | Regra do dono 06/12, V5-12, 23, 24, 26, V6 A-17, V2-OP-08 |
| 11 | 4.7 | + data-limite de despacho; SPA/robô 1810; funis 1476 e 202; regras Lalamove; modais e nota 1–10; transportadoras no n8n; homologação por nota; **CONFLITO** plano-D34 × DD-03 | V6 A-11, A-12, A-18, A-19, B-09, B-10, C-04, V5-24, V5-36, V5-46 |
| 12 | 4.8 | + Entrada só conta volumes; bip/custódia (RN-33/35), plano-D50/51 | V5-30 |
| 13 | 4.9 | + "Estoque e Tiragem" no Bitrix; OCF, quarentena, saldo liberado; quantidade liberada vai à O.S.; plano-D51/55 | RN-34, regra do dono 06/12 |
| 14 | 4.10 | ordem do funil Planejamento → ordem ao vivo (B-08) + funil curto das técnicas de apoio; peça piloto só se pedida; RN-13; sobra +2%/+3%; ficha técnica (anexo) | V6 B-08, RN-12, RN-13, coordenação |
| 15 | 4.11 | + START/STOP, pendências padrão, cronograma de Compras; "0 uso" → [CONSTRUÍDO, SEM TESTE] | V6 A-09, V5-26 |
| 16 | 4.12 | + presente do comprador, via assinada, foto, pedido incompleto | V6 A-10, V5-32, V5-16 |
| 17 | 4.13 | + regras de crédito e de faturamento; gatilho do pós-venda; **CONFLITO** 30×50, plano-D16 × RN-18, venda à ordem; "crédito [REAL]" → ida construída / volta sem teste; NF "Emissão indisponível"; Asaas produção sem configuração; aviso ao vendedor antes de cobrar | RN-07..10, V6 A-01, A-02, V5-14, 15, V2-OP-05/06 |
| 18 | 4.14 | + bloqueio de duplicidade, auditorias antes de pagar, visões antifraude, alteração de valor, RN-32/36; [DEFEITO] pagamento do Supply | V6 A-06, A-07, A-15, V5-12 |
| 19 | 4.15 | + fechamento do mês do DP (RN-15); Terceirizados/Ex-Colaboradores como situação; Auditoria/Patrimônio; Contabilidade futuro; Tecnologia faz prospecção; DD-08/DD-09 | V5-31, V5-41, V3 C-05 |

## C. Regra nova do dono (06/12/2026) — quantidades: conferência no código (só leitura)

- **Design:** a O.S. tem `quantity` ("Quantidade (peças)"), `qtd_compra` ("Qtd. Compra") e `qtd_liberada` ("Qtd. Liberada para Personalização") — `Promo_Design_V2/supabase/migrations/20260317181517_9712c083-b95c-4691-918d-642b758df950.sql:25,31-32`; tela `src/features/service-orders/pages/ServiceOrder.tsx:760,772`. São texto digitado à mão (padrão "igual à quantidade"); sem +2% do fabricado; sem ligação com a triagem do Estoki; o envio leva só `quantity` (`20261125120000_integration_multi_destino.sql:215`). Marca: **[PARCIAL]**.
- **Supply:** a solicitação tem um único campo `quantidade`; nenhuma busca achou cálculo de acréscimo (+2%/+3%), campo de quantidade vendida × a comprar nem regra para vidro/porcelana. Marca: **[A CONSTRUIR]**.
- Aplicada em P20, P21, P22, P24, P29, P31, P32, §3.9 e nos departamentos Artes – Fechamento (4.5), Compras (4.6), Triagem (4.9) e Gravação (4.10). A perda aceita de 2% (RN-13) foi mantida: é outra regra (quem paga a perda).

## D. Ficha técnica Design → Fast (pedido da coordenação)

- Remissões acrescentadas em P20, P31, P32, P32b (Parte 3) e em 4.5 e 4.10 (Parte 4), com eventos `os.aceita`, `os.devolvida`, `gravacao.setup_aprovado`, `receita.aprovada` e marcas [PARCIAL]/[A CONSTRUIR] tiradas do §6 do anexo.
- **Divergências:** (1) o anexo não está em `anexos/FICHA-TECNICA-DESIGN-FAST.md`, e sim em `capitulos/anexo-FICHA-TECNICA-DESIGN-FAST.md` — citei o caminho real; se o arquivo mudar de lugar, ajustar as 6 remissões. (2) O anexo numera suas decisões como **DD-37..DD-39**, não DD-25..27 como informado — não citei número de DD nas remissões; a Parte 10 precisa alinhar.

## D2. Atualização do dono (06/12/2026): ficha por Produto × Técnica (FTPT)

- P07: "o vendedor só vê técnica com FTPT validada ou em teste" — **[PARCIAL]** (o Gifts já tem produto × local × técnica com nº máximo de cores, `20251214204856_…sql`; sem parâmetros nem situação da ficha). Também em 4.3.
- P20 e 4.5: a O.S. herda a FTPT (Gifts, editada pelos líderes técnicos do Fast) e só acrescenta o que é do pedido.
- P31, P32 e 4.10: eventos `ftpt.validada`, `ftpt.versionada`, `ftpt.ajuste_proposto` — **[A CONSTRUIR]**.
- Fonte: `capitulos/anexo-FICHA-TECNICA-DESIGN-FAST.md` §2, §3, §6 e §8 (decisão DD-37: FTPT no Gifts).

## E. Achados que NÃO apliquei (e por quê)

| Achado | Motivo |
|---|---|
| V1-D07, V1-D09 (parte de cadastro), V1 A-01..A-04, A-07..A-10, A-12, A-13, A-15..A-17 (exceto o que entrou nos passos), B-02..B-05, B-07, B-08, B-10, B-12, C-01, C-03..C-06 | Tratam do estado de sistemas, integrações e dossiês: pertencem às Partes 2, 6, 7 e 9 e aos dossiês `sistemas/*.md`; na Parte 3 entrou só o que muda a marca de um passo |
| V2-OP-15, 19, 20 | Inventário de filas, painéis legados e plano de construção: Partes 7 e 9 |
| V3 C-01, C-03, C-04, C-06..C-09, C-11..C-13, E-02..E-07, I-02, I-05..I-07, I-09, I-11, L-01, L-02, L-07..L-09, M-01, M-02, S-01, S-03..S-05, G-01, G-04..G-07 | Consistência de outras Partes (capa, fontes da verdade, colaboradores, Bitrix de-para, n8n, estado real, glossário) |
| V3 L-05 | Cadastro de colaboradores e cargos no DP: Parte 5 (citei só a necessidade em 4.15) |
| V5-01, V5-17, V5-42..V5-45 | Fontes da verdade, cobertura de fontes e glossário: Partes 2, 10 e anexo de cobertura |
| V6 B-01, B-02, B-04, B-05, C-01..C-03, C-06 (parte), C-08 | Mapa Bitrix e n8n: Partes 8 e 8b (em P04 citei só o efeito do modo teste do n8n) |
| V6 A-16 | Segurança do Bitrix: Parte 9.6 |
| V6 A-20 | Histórico do projeto Bitrix: Parte 8 |
| V6 A-11 "NF de transporte com valor 1/4" | Não publicado, por ordem do brief |
| Escolha entre regras em conflito (30%×50%; saldo do fabricado em 3 momentos; plano-D16 × RN-18; venda à ordem × plano-D19; plano-D34 × DD-03; prazo 21–30 × 15 dias) | Não escolhi: marcados "CONFLITO — ver Parte 10" |
| Valores de prêmios, margem 2× e política de frete | Entraram como "confirmar com o dono" (vieram da equipe, não do dono) |
| Pessoas além de nome e cargo | Regra 6 do brief |
