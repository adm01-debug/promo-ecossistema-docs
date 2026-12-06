# MUDANÇAS — E7 (v1.2: Parte 3 Jornada do Pedido e Parte 9 Estado real e plano)

Arquivos editados: `capitulos/03-JORNADA-DO-PEDIDO.md` e `capitulos/09-ESTADO-REAL-E-PLANO.md`.
Cópias de antes (v1.1): `validacao/e7/03-original-v1.1.md` e `validacao/e7/09-original-v1.1.md`.
Método: os achados dos COB-C1..C6 com "Onde entra" em Parte 3 / P-nn / §3.x / Parte 9 foram extraídos (263 blocos;
`validacao/e7/achados.md`) e separados por fase (`e7/achados-p*.md`). A Parte 3 foi editada por fase em trechos
(`e7/p*.md`) e remontada; a Parte 9 foi editada direto. COB-C6.md já inclui as partes A–D (os arquivos `COB-C6-parte*.md` não foram relidos em separado).

## Resultado

- **Marcas HOJE da Parte 3:** nenhuma mudou. Placar segue 37 [PARCIAL] · 7 [A CONSTRUIR] · 2 [DEFEITO] (P10, P44). Recontagem registrada na 9.1 e na 9.2.
- **Correção do dono aplicada (06/12, comprovante):** quem envia o comprovante ao fornecedor/gravadora é o **Compras (Supply)**, uma vez, pelo Zapp; o Finance paga, anexa e avisa "pago". **Não aplicados:** C5-E1-03, C5-PL-10 e a B2 de REGRAS-PAGAMENTO (Finance envia).
- **DD-43:** teto de R$ 3.000 (C5-E1-02, C5-PL-09) não aplicado — revogado; aplicado o resto (motivo de recusa, "pago" bloqueado sem aprovação, alçada R$ 5.000 analista / acima coordenadora).
- **DD-44:** C3-F01 (LTP pede 15–20%) e C3-C09 ("comprar 3% a mais" da SPOT) viraram divergência histórica de 1 linha.
- **Consistência de marca (decisão do E7):** a fila Zapp → Singu parada à espera de 2 segredos ficou **[PARCIAL]** em P05, P12 e P42 (um fork tinha marcado [DEFEITO]); o anexo Zapp contexto §4.1 marca essa parte [DEFEITO] — divergência para o editor do anexo decidir (código parado por configuração não é "faz a coisa errada").
- **Convenção da marca do passo:** a 9.1 dizia "status do passo = o pior entre as partes"; na prática a v1.1 já mantinha [PARCIAL] em passos com parte [DEFEITO]. Texto da 9.1 corrigido: 7 passos [PARCIAL] têm parte [DEFEITO] (P07, P11, P12, P13, P18, P20, P23).

## Parte 9 (09-ESTADO-REAL-E-PLANO.md)

- 9.1: "Em andamento" + desligar expurgo 730 do Zapp (PR não localizada nas PRs abertas em 06/12 → NÃO VERIFICADO); nova linha das DD-41..47 → 9.4.1; recontagem v1.2 e correção da convenção "pior parte".
- 9.2: parágrafo "Recontagem v1.2" (placar inalterado; onde cada DD entra nos passos).
- 9.4: roteiro de entrada em uso de cada sistema (C5-E2-16 + C5-E3-19, um texto só); linha de base da Fase 0 (C6-A-11, com a meta trocada para as 20 protegidas da DD-41); parágrafo "onde entram as decisões de 06/12" por onda (inclui primeira peça DD-39, pedido do MUDANCAS-E6).
- **Nova 9.4.1** "O que as DD-41 a DD-47 mandam construir" — 8 linhas com estado no código (só leitura, 06/12):
  - expurgo 730: `Zapp_Web_V2/supabase/migrations/20261204160000_lgpd1_guarda_aceita_cron.sql:69-70` (ligado, consertado pela #3702);
  - DD-41 [PARCIAL]: `Singu_V2/supabase/migrations/20260924153441_rodizio_bloco1_fundacao.sql:137-142` (180 dias, 250 por onda), `20260924181919_rodizio_bloco2_motor.sql:5-6` (interruptores desligados); sem 20 protegidas, sem avisos, sem SDR;
  - DD-46 [A CONSTRUIR]: `Promo_Lux_V2/supabase/functions/oracle-push-bitrix/index.ts:80`;
  - DD-45 [PARCIAL] e DD-47 [PARCIAL]: anexo Zapp contexto §2, §4, §6.3;
  - DD-43 [A CONSTRUIR]: `Promo_Finance_V2/supabase/functions/asaas-proxy/index.ts:732-800`;
  - DD-44 [A CONSTRUIR];
  - DD-42 [PARCIAL]: régua `regua_cobranca`/`executar-regua-cobranca` agendada às 09h (`20260825120000_fixes_pos_validacao.sql:29`), WhatsApp só como link `wa.me` (`whatsapp-ia-proativo/index.ts:498`), sem Zapp, sem vendedor, sem aviso de segunda 07h e sem "entregue sem faturamento".
- 9.5: linhas de Singu, Zapp, Finance, Lux, Hello, Supply e Fast ampliadas com o que as DDs exigem; nova linha Fuxico V2; bloco "Regras-alvo novas que a Parte 3 registra" (resumo por sistema dos itens [A CONSTRUIR] que os forks acharam).
- 9.6 Segurança: linha "Segredos dentro do Acervo-IA" ampliada (C5-GS-14, C5-CT-12, C5-LG-18, C5-IF-09, um texto só); "Credencial em arquivo do servidor" + 3 arquivos de API de fornecedores (C2-31).
- 9.6 Operação: linha do expurgo reescrita (DD-45 + C5-LG-13; LGPD = DD-51); novas linhas: mídia do WhatsApp em pastas abertas (C5-LG-14), VPS servidor único + regra 17 + infra pelo repositório (C5-IF-02, C5-M-04), saída do Lovable Cloud + Knowledge Base (C5-ME-25, C5-IF-05), bancos antigos "não usar" (C5-IF-06, sem copiar a tabela de refs), entrada de fornecedores sem alarme (C5-GS-05), integração parada sem alarme / painel de saúde no Champions (C5-E1-26, C5-E3-15), custo das ferramentas de captação (C5-M-02), e-mail com o domínio — SPF/DKIM (C6-D-17).

## Achados da Parte 9 não aplicados
- Nenhum ficou de fora. C5-E3-15 tem também parte para a DD-08 (Parte 10) e C5-E1-26 para a Parte 7 — anotados para os editores dessas Partes.

## Itens do lote que não eram da Parte 3/9 (`e7/achados-nop.md`)
- C3-F13 (sem achado); C3-E-04 e C3-E-08 → dossiê do Gifts §3.4; C5-E2-03 → entrou no bloco de custódia da Fase 5; C4 L01, S02 e C6 (tabela LinkedIn) → Parte 6 (Lux/Singu); C5-CL-05 e C5-ME-11 (jornada de trabalho/ponto) → Parte 5/DP.

---

## Parte 3 — registro por fase (feito pelos editores de cada trecho)

### Log do fork E7 — Fase 0 (P01–P05), arquivo `e7/p1a-fase0.md`

Marcas HOJE: nenhuma mudou (P01–P05 seguem [PARCIAL]).

## Aplicado

| Origem | Passo | Antes → depois (1 linha) |
|---|---|---|
| DD-46 | P01 | "O Lux varre fontes… cadastra no Singu" → regra do dono no topo: Lux alimenta, Singu é dono |
| C6-LUX, COB-C4 L04, C6-D-LUX | P01 | lista curta de fontes → fontes grátis primeiro/pagas por último, decisores 2–3 nos 4 departamentos, sinais de compra, fonte e data de cada dado |
| C6-B-06, C6-C-16, C5-ME-24, C1-A-17 | P01 | sem ICP escrito → ICP a confirmar (médio/grande porte, CNAE, capital; cooperativas 1º Sicoob) + critérios de qualificação; pendência → Parte 10.2 |
| C6-B-05 | P01 | sem feiras → feiras como fonte (abordar meses antes) |
| COB-C4 F01 | P01 | sem captação interna → parágrafo "Captação interna [A CONSTRUIR]" (não virou passo novo, para não mudar a contagem de 46 passos) |
| C6-D-02, C6-B-07, C5-CL-08, COB-C4 C09, F02 | P01 | "O Singu deduplica por CNPJ" → checagem em 4 formas, regras de CNPJ, matriz, baixada, papel, dado deduzido, nome/"Sobre" não sobrescritos |
| C6-A-01, C6-D-03, C5-CL-07 | P01 | cooperativas: 4 níveis via BCB, padrão de nome, PAC do Sicredi/Cresol não pela raiz |
| C6-A-02 | P01 | ficha mínima "empresa pronta para o rodízio" |
| COB-C4 L02, C6-B-08, C6-LUX §7 | P01 | "não coletar religião" → regra LGPD completa (só dado profissional; proibidos: sensível, foto, OSINT, cookie pessoal, CAPTCHA, planilha) |
| C6-A-08 | P01 | compras públicas/portais como canal → decisão pendente — ver Parte 10.2 |
| — | P01 Entra→Sai | "Singu cria" → "com fonte e data; Singu confere duplicidade e cria ou completa" |
| C6-B-01, C6-LUX §5 | P01 HOJE | + 4 caminhos paralelos (Bitrix, `prospeccao` na AtomicaBR, planilhas, gravação direta) a migrar |
| COB-C4 L05 | P01 HOJE | + espelho Singu → Lux (PR #459, `useEspelhoEntidades.ts:10`); Lux → Singu segue [A CONSTRUIR] |
| COB-C4 L01, C6-D-LUX | P01 HOJE | + divergência histórica de 1 linha (mar/2026: Bitrix/banco do Gifts) |
| DD-41, COB-C4 S01 | P02 | "ICPs e inativos" → ativo / ex-cliente / prospect (IPC); 20 protegidas por 6 meses; avisos 90/60/30/15; teto 100 por semana |
| C6-C-03 | P02 | + anel passa por todos antes de voltar, diretoria fora, crédito ao anterior só sem contato do novo, SDR troca a cada 6 meses |
| C6-C-06 (C6-LUX texto 2) | P02 (2) | + Freeshop e Google como entrada de lead novo |
| C6-D-08 | P02 | + quem vê o quê (carteira própria; fornecedores/transportadoras liberados; por departamento) |
| C6-C-02, C6-B-04 | P02 | + consulta de disponibilidade livre/com dono/em orçamento [A CONSTRUIR]; decisão pendente — ver Parte 10.2 |
| COB-C4 C11 | P02 | + regulamento 2025 no que não contradiz (férias ≥2,2×, falta 50/50, troca a pedido, comprador que muda, rede social, atender cliente de outro, troca voluntária); 50/50 × plano-D39 → decisão pendente — ver Parte 10.2 |
| C5-E1-17, C5-E3-06 | P02 | + ausência temporária (substituto, carteira não muda) e saída (tudo junto, comissão pendente no Finance) |
| C6-C-01, C6-A-05 | P02 | + divergências históricas de 1 linha (prazos de 12 meses/ativo "no ano"; pool livre) |
| C5-E3-07, COB-C4 S01 | P02 HOJE | + motor ligado não segue DD-41 (180 d, 60 d, 250/onda, pool frio, 30 d), 0 SDR, SDR sem ex-cliente, sem critério de IPC, ordem para ajustar; `INATIVO`=ex-cliente, `NAO_ATIVADO`=prospect |
| C6-B-02, C6-B-03 | P02 HOJE | + prática fora do Singu (Bitrix 18/11 com observador; lotes de 50 do CNPJá como regra provisória) |
| DD-41 | P03 Quem | "inativos e ICP" → "ex-clientes e prospects (IPC)" |
| C2-29 | P03 | + passos do SDR (decisor Marketing/Compras/RH, catálogo do nicho, só lead aquecido) |
| COB-C4 C15, C5-ME-24 | P03 | + ordem de prospecção 1º Sicoob, 2º Sicredi; ouvir ligações |
| DD-45 | P03 | + toda ligação/mensagem/e-mail/SMS registrada no Singu para sempre |
| C6-A-07 | P03 | + regras de disparo em massa (aceite NÃO VERIFICADO) |
| C1-A-18, C6-C-05 | P03 | + divergência histórica: roteiro 2024 ("frete cortesia", "fabricante", 1.000 ligações/dia) não reaproveitar |
| DD-45 | P03 HOJE | + registro de ligação/e-mail/SMS no Singu [A CONSTRUIR]; tabela de interações [CONSTRUÍDO, SEM TESTE] |
| DD-41 | P05 | "(carteira inativa)" → "(ex-cliente)" |
| COB-C4 C03 | P05 | + closer se apresenta com roteiro e levanta necessidade/prazo |
| C5-LG-10, DD-47 | P05 | + número geral → fila do gestor (RN-06); número do vendedor fica com ele; cliente da carteira cai no dono lido do Singu |
| C6-A-06 | P05 | + contato novo pelo WhatsApp (dono até ligar à empresa; quem vence em cada dado); conflito com carteira de outro → decisão pendente — ver Parte 10.2 |
| C5-E1-16, C5-E3-03, C5-PL-12 | P05 | + linhas de setor, aquecimento (2–3 semanas; CH-52 14 dias), banimento, desconexão, roubo, desligado, proposta sem canal, portar linha 44 antes de desligar |
| C5-PL-12 | P05 | + tipos de mensagem, opt-out só de marketing, Fator X fora do ar |
| C5-LG-12 | P05 | + regra do LID |
| C6-B-15 | P05 | + domínio de e-mail diferente → conferir por telefone (RN-24) |
| DD-47 | P05 | + contexto Singu/Champions ao lado da conversa (anexo) |
| DD-45, DD-51 | P05 | "Ao encerrar, a interação vai para o histórico" → toda interação de todos os canais no Singu para sempre; expurgo 730 desligado (PR em andamento); LGPD = DD-51 |
| DD-45, DD-47 | P05 Entra→Sai | + `interacao.registrada` por interação e contexto Singu+Champions → Zapp |
| C5-LG-10, anexo Z-05/V-02, DD-45, DD-47 | P05 HOJE | + só resumo por conversa (V-02), demais canais [A CONSTRUIR], Zapp distribui sozinho × RN-06, roteamento por carteira [A CONSTRUIR], ficha 360° [CONSTRUÍDO], pedido/orçamento [A CONSTRUIR], expurgo desligado |
| C6-A-11 | após a tabela | + linha de base da captação (Bitrix 09/03/2026) e metas da Fase 0 |

Observação para o coordenador: o anexo ZAPP-CONTEXTO marca a volta Zapp → Singu (V-02) como [DEFEITO]; mantive [PARCIAL] na parte e no P05 (o que falta são 2 segredos e o escopo "cada interação"), citando o anexo. Se a Parte 9 seguir o anexo, o P05 vira [DEFEITO] pela regra "pior parte".

## Não aplicado

| Origem | Motivo / destino |
|---|---|
| C6-A-LUX, C6-B-LUX, C6-C-LUX | Já consolidados no C6-LUX (aplicado) |
| C6-LUX textos (3), (4), (5); C6-D-LUX blocos 4.1/5/6/2.1 | Ficha do Lux (Parte 6), Parte 2.1, Parte 4.1 e cargo LDR (Parte 5) |
| COB-C4 L02 (parte Apify "conta usada em mar/2026") | Ficha do Lux (Parte 6) |
| COB-C4 L04 (linha "Quem alimenta") | Parte 2.1 (já dita pelo E da Parte 2) |
| COB-C4 C11 (DD novo, glossário) | Parte 10 / glossário (E10) |
| COB-C4 S01 (glossário) | Glossário (E10); parte P02 aplicada |
| COB-C4 S01 "pendentes: pool frio, 100 por onda, aviso com 7 dias, volta ao gestor com 15" | Resolvidos pela DD-41 (100/semana, avisos 90/60/30/15); pool frio ficou como regra do motor a ajustar |
| C5-E3-07 (10.2 DD nova parâmetros do rodízio) | Parte 10.2 (E10) |
| C5-E1-17, C5-E3-06 (linha 5.10, DP, Hello) | Parte 5.10 / DP / ficha Hello |
| C5-E3-03 (linha 5.7 TI), C5-PL-12 (ficha Zapp, bots internos Lia/vale) | Parte 5.7 e ficha do Zapp |
| C5-LG-12 (Parte 7) | Parte 7 |
| C5-CL-07 (Onda 1 da 2.6) | Parte 2.6 |
| C6-A-01 divergência "apagar de vez" × exclusão auditada | Parte 10 / ficha Singu |
| C6-A-06 (Parte 2.1) | Parte 2.1 |
| C6-B-09 | Parte 4.15 Marketing (canais Freeshop/Google/e-mail marketing) |
| C6-B-11 | Parte 5.10 (já coberto em P05 por "ninguém vê a conversa do outro") |
| C6-C-05 (4.2 SDR, script e objeções) | Parte 4.2; só a divergência histórica entrou em P03 |
| C6-C-06 (4.15) | Parte 4.15 |
| C6-D-08 (Gifts: só os próprios orçamentos) | Ficha do Gifts / Parte 2.1 / P07 |
| C1-B-14 | P07 / Gifts (preço) — fora da Fase 0 |
| C6-C-02 (nome do usuário "estacionamento") | Omitido o nome; descrito como "usuário de Tecnologia e Processos" |

### Log do fork E7 — Fases 1 e 2 (P06–P19), arquivo `e7/p1b-fases1-2.md`

Marcas HOJE dos passos: **nenhuma mudou** (P06–P19 seguem como na v1.1). Marcas novas só em partes dos passos (abaixo).
Caminhos de código conferidos só leitura em `origin/main` em 06/12 (Gifts `801aba11a`; Zapp, Finance e Champions: arquivo existe).

## Aplicado
- C1-A-11 → intro da Fase 1: novas "metas do processo de orçamento v1.4" (referência, não regra) + tempo de criação de arte.
- C5-E1-19 → intro da Fase 1 (desconto >15% em até 2 h úteis; aviso no 5º dia da validade) e P07 ("acima, o gestor aprova" → "+ em até 2 h úteis"); P12 (cadência para quando ganho/perdido, pausa por férias, descadastro por canal e assunto).
- C5-GS-01, C3-E-05, C3-C14 → P07 "Complementos": markup 115%/×2,50; Só Marcas 50% × margem 2× (decisão pendente); SPOT exige 100%.
- C3-E-01 + C5-GS-02 (texto único) → P07 "Complementos": piso R$ 1,50; desconto por cor por tabela; setup por cor com ×2,15; silk 360°; fotolito.
- C3-E-02 → P07 "Complementos": uma técnica por local; soma; sublimação exclusiva.
- C5-GS-07 + C3-E-10 (parte do mínimo) + C4-C12 (estoque no fornecedor) → P07 "Complementos": quantidade mínima = maior dos três.
- C3-E-11 → P07 "Complementos" + HOJE do P07: trava de preço defasado **[CONSTRUÍDO, SEM TESTE]** (`stale-price-guard.ts:20-43`, chamado em `useQuoteBuilderState.ts:22`; sem teste).
- C3-C10 → P07 "Complementos": Só Marcas "preço a confirmar".
- C5-GS-15 + C3-E-03 + C3-C02 + C3-C11 → P07 "Complementos" (prazo prometido ao cliente).
- C5-GS-10 → P07 "Complementos" (embalagem "não informado").
- C5-GS-04 → P07 "Complementos" (divergência histórica: fornecedor automático × R2b).
- C5-CT-11 + C5-ME-04 + C3-C15 → P07 "Complementos" (88 Brindes e União/Pontual; decisão pendente).
- C1-A-14 → P07 "Complementos" (taxa de urgência; decisão pendente).
- C4-C12 + C1-B-05 (divergência do autorizador do prazo curto) → P07 "Complementos" (decisão pendente).
- C5-E1-25, C1-B-14, C1-C-09 → P07 "Complementos" (divergências históricas de preço).
- C1-A-15 → P08 (checklist 300 dpi/CMYK, versões, motivo de lista) e P09 (após 3 reprovações rever briefing); P13 (três finais).
- C6-C-07 → P08 (redesenho de logo em 3 casos) e P10 (numeração antiga = divergência histórica).
- C5-ME-16 → P08 (vendedor vê a etapa do layout; orçamento só sai com layout; cartão por orçamento × por item = decisão pendente).
- C1-A-12 → P09: divergência histórica (3 rodadas pagas → RN-23).
- C1-A-16 → P10: conteúdo do PDF; código antigo da proposta como divergência histórica.
- C4-C08 → P10: textos do modelo de nov/2025 mantidos; "15 dias" e "pagamento após a entrega" = divergência histórica (RN-05, RN-07).
- C5-E1-16 → P11: proposta sem canal não sai; linha do setor de Vendas.
- C5-E3-02 → P11 (proposta pedida = transacional) e P12 (follow-up = marketing, janela e cota).
- DD-47 → P11 (contexto no Zapp: contato, empresa, vendedor da carteira, orçamento; HOJE: API do Zapp 410 `public-api/index.ts:7` [A CONSTRUIR]; aba de propostas lê tabela própria `SalesViewTab.tsx:18-40` **[DEFEITO]**), P13 (status do orçamento no Zapp), P17 ("pode fechar" = intenção de aceite → reenvio do e-mail; anexo V-05/V-06).
- DD-45 → P11 (remete a P12) e P12: toda interação nos 5 canais registrada no Singu para sempre; fontes; 730 dias desligado por decisão do dono (PR em andamento); LGPD = DD-51. HOJE: volta Zapp → Singu **[DEFEITO]** (474 parados; migration `20260908180000…sql:60-90`), linha do tempo dos 5 canais [A CONSTRUIR]; pausa da cadência no Champions [CONSTRUÍDO, SEM TESTE] lendo a Evolution direto (`whatsapp-inbound-webhook/index.ts:484-485`).
- C4-C17 → P13 (aprovado / declinado com motivo / recusado sem resposta) e P15 (cadastro velho atualizado no Singu antes do pedido).
- C6-D-16 → P13: divergência histórica do Gifts ("não existe orçamento aprovado") superada pela DD-20.
- C1-B-05 + C2-10 (parte do Closer) → P14: só converte com modelo/quantidade/cor fechados; contato de entrega; endereço diferente = conferência dobrada.
- C1-A-22 → P14: reserva de presente ao cliente [A CONSTRUIR].
- C5-E1-14 → P15 (travas de cadastro) e P17 (não formaliza / item não segue).
- DD-41 → P16: "cliente novo ou inativo reativado" → "cliente novo ou ex-cliente que volta a comprar (status ativo / ex-cliente / prospect)".
- C5-E1-22 + C5-PL-13 (parte P16) + C4-F07 (parte P16) → P16: três consultas obrigatórias, sugestão + confirmação, substituto após 2 h, consulta restritiva única no Finance, compra do cliente novo só com sinal pago, fontes extras (protestos, cartórios, processos).
- C6-B-12 → P17: encaminhar a conversa inteira ao Financeiro.
- C4-C06 → P17: cópia do pedido + arte aprovada no e-mail (WhatsApp só como cópia, RN-24).
- C5-ME-14 → P17: motivo da regra (contato ativo cadastrado no Singu).
- C5-E1-15 → P18: uma solicitação por item no Supply; sobra +2%/+3% arredondada, mínimo 1 peça; "pronta-entrega liso a confirmar" + data de corte (decisão pendente); HOJE: item enviado 2 vezes (SU-01).
- C5-E1-12 → P18: pedido de mudança com nova versão [A CONSTRUIR].
- DD-42 → P19: avisos de boleto 1 dia antes, no dia e em atraso, Finance gera e Zapp entrega (remete a P40); HOJE [A CONSTRUIR], régua do Finance manda WhatsApp sem o Zapp (`executar-regua-cobranca/index.ts:253-259`).
- C2-10 → P19: O.S. e compra no mesmo dia útil + evento conferido todo dia (decisão pendente).

## Não aplicado
- C1-A-25 (requisitos do portal 2023) → Parte 6, ficha do Gifts.
- C5-GS-05 (frescor da carga de fornecedores) → Parte 9.6 e 9.5 (Gifts), com a Parte 9.
- C5-GS-11 (foto principal) → Parte 6, ficha do Gifts / Parte 10.2.
- C5-GS-13 (paleta por cliente) → Parte 6, ficha do Gifts e Brindes Sicoob.
- C5-ME-02 (padrões de cadastro: origem China, IPI) → Parte 6, ficha do Gifts.
- C3-E-07 (técnica × material, setup por material) → anexo FICHAS-POR-TECNICA (L01, S/T).
- C3-E-10 (lançamento 30 dias, promoção, motivo de inativo, 5 fornecedores, datas por cor, CNPJ de compra) → Parte 6, ficha do Gifts (só o pedido mínimo entrou no P07).
- C5-PL-13 (crédito com fornecedor, SPA 1752) → P23/P41 (outro fork) e Parte 4.14.
- C4-F07 (LGPD da consulta de antecedentes no recrutamento) → Parte 4.13/DP (fora da jornada).
- C2-10 (linhas da régua 5.11) → Parte 5.11; C5-E1-19 (linhas da 5.11) → Parte 5.11; C5-E3-02 (subseção 5.11-A) → Parte 5.11 e Parte 6 Zapp.
- C5-E1-16 (aquecimento de 14 dias e número banido) → P05 (fork da Fase 0) e Parte 5.10.
- C3-C02, C3-E-03, C5-GS-15 (texto da linha do tempo) → §3.10 (fork da Fase 7/§3.10); aqui só a parte do P07.
- C3-C11 (coleta e ICMS da Asia em SC) → P25/P26 e P36 (outros forks).
- C3-C10 / C3-E-11 / C5-GS-04 (parte do Comprador) → P21 (fork das Fases 3–4).
- C5-E1-12 (linha nova da §3.9) → §3.9 (fork da Fase 7/§3.9); aqui só a regra no P18.
- C1-A-22 (§5.12 presentes) → Parte 5.12; aqui só a reserva no P14.
- C6-C-07 (cargo Designer, Parte 4.4) → Partes 4.4/5.

### Log do fork E7 — Fases 3 e 4 (P20–P27), arquivo `e7/p2-fases3-4.md`

## Decisões do dono aplicadas
- **DD-43** (P21, P23, P24): Supply pede/Finance paga; pedido único com parcelas e gatilhos; fabricado 50/50 (sinal até 50%, saldo após triagem — RN-21); DD-48 (2º pagamento) e DD-49 (RD Bonés) citadas como pendentes; saldo retido com OCF; importadoras pela condição delas; sem teto de valor (R$ 3.000 do FI-07 revogado); quem autoriza: Clarkson (analista financeiro) até R$ 5.000, Danila (coordenadora financeira) acima; trava PIX (chave cadastrada e validada, titular = CNPJ, troca = 24 h + videochamada gravada guardada no Singu e ligada ao pagamento no Finance); homologação de fornecedor novo pelo coordenador de compras ou diretor comercial (P21). Coluna "Quem" de P23 trocada de "Diretora Financeira / Gestão" para Clarkson/Danila.
- **Correção do dono 06/12 (comprovante):** Finance paga, anexa o comprovante e avisa "pago"; o **Compras (Supply) envia o comprovante ao fornecedor pelo Zapp, uma vez só**. Mantido o sentido do texto de P23.
- **DD-44** (P22): +2% (vidro/porcelana +3%) também com gravação externa; LTP 15–20% como divergência histórica de 1 linha.
- **DD-42** (P23): aviso de contas a pagar da semana toda segunda 07h (Finance gera, Zapp entrega).
- **Estado no código (P23 HOJE):** conferido em `Promo_Finance_V2` `origin/main` `08c3375a0`: `asaas-proxy/index.ts:732` = `case 'transferir_pix'`, chave vem na requisição, só trava de idempotência → trava PIX [A CONSTRUIR]; Supply `approval_rules` = solicitação de compra [PARCIAL]; Singu sem chave PIX (da REGRAS-PAGAMENTO §D).
- DD-47: não coube (nenhum passo de P20–P27 trata de mensagem com contexto Champions/Singu).

## Aplicado (código → onde)
- C1-A-01 → P21 (exemplos SPOT/Asia; lista completa remetida à Parte 4.6)
- C1-A-02 → P21 (escalada XBZ)
- C1-A-03, C3-F15 → P23 (DD-49 pendente)
- C1-A-19 → P20 (Triagem mede)
- C1-B-03, C2-10 → nota de abertura da Fase 3 ("no mesmo dia", pedido fechado com o cliente, evento conferido diariamente; decisão pendente — ver Parte 10.2)
- C1-B-15, C2-22 → P20 (rodapé/termo da O.S.) e P22 (condições padrão na ordem)
- C1-C-20 → P20 (impresso gráfico)
- C2-01 → nota de abertura da Fase 3 (mensagens-modelo no Zapp)
- C2-11 → P27 (cadeia de custódia)
- C2-14 → P27 (créditos pré-pagos e motorista de aplicativo)
- C2-23, C3-C02 → P21 (condições no cadastro) e P24 (prazos SPOT na data prevista)
- C3-F01 → P22 (divergência histórica, regra do dono DD-44)
- C3-F14 → P27; C6-D-18 → P27
- C3-F18 → P21 (prioridade e canal no cadastro do fornecedor)
- C3-C03 → P23 (empresa compradora) e P25 (frete grátis SPOT)
- C3-C04 → P24; C3-C05 → P22 (cancelamento), P23 (XBZ urgente), P24 (status)
- C3-C06 → P25 (portador XBZ)
- C3-C08 → P22 (canal de pedido por fornecedor)
- C3-C09 → P24 (SPOT grava: 3%, Pantone, prova paga; quantidade segue DD-44)
- C3-C10 → P21 (preço Só Marcas não firme)
- C3-C11 → P25 (Asia SC)
- C3-C12 → P24 (decisão pendente — ver Parte 10.2)
- C3-D03, C3-D12 → P26; C3-D05, C3-D07 → P26; C3-D10 → P26 (divergência histórica)
- C3-D15 → P27 (aéreo com retirada)
- C4-F05 → P23 (quem pede e o que o pedido traz)
- C5-M-01, C5-ME-19 → P22 (trava do pedido automático)
- C5-E1-01, C5-PL-09 → P23 (adaptado à DD-43: videochamada gravada; sem "canal diferente" genérico)
- C5-E1-02 → P23 (motivo de recusa, "pago" bloqueado, soma do dia) **sem o R$ 3.000** (revogado)
- C5-E1-04, C5-ME-05 → P23 (pedido único com parcelas, tipos de pagamento) e P25 (coleta externa só produto, destino Promo)
- C5-E1-06 → P22 e P24 (prazo conta do aceite)
- C5-E1-07, C5-E1-08 → P21
- C5-E1-09 → P24 (adaptado à DD-39: primeira peça em toda O.S.)
- C5-E1-10 → P22 (cancelamento/reenvio)
- C5-E1-15 → P21 (uma solicitação por item; arredondamento)
- C5-E2-02, C5-E2-15 → P26
- C5-PL-13 (parte fornecedor) → P23 (crédito com fornecedor)
- C5-CT-09 → P22 (coluna Bitrix, divergência histórica)
- C5-CT-10 → P21 (decisão pendente — ver Parte 10.2)
- C5-ME-18 → P21

## Não aplicado
- **C5-E1-03, C5-PL-10** (Finance envia o comprovante) → revogados pela correção do dono de 06/12 (o Compras envia).
- **C5-E1-02 / C5-PL-09, faixa de R$ 3.000** → revogada pela DD-43 (sem teto; Clarkson/Danila).
- C1-A-01 (lista completa de condições por fornecedor), C3-F18 (lista de secundárias) → Parte 4.6 / ficha Supply.
- C3-F01 (cadastro da gravadora: prazo de reclamação, tolerância de cor, urgência, foto paga, retirada) → P32b (Fase 5) e ficha Supply; pergunta RN-13 × gravadora externa = DD-50 (Parte 10.2).
- C2-01 (texto completo) → Parte 7 §5 e ficha do Zapp; C2-10 (linhas da régua) → Parte 5.11.
- C2-11 (DACTE, quem recebeu, aviso ao vendedor), C2-12 (cidades atendidas, transportadora preferida) → P35–P39/P41, Parte 2.1, ficha Loggi.
- C2-14 (texto completo) → Parte 4.14.
- C3-C02 (§3.10), C3-C05 (§3.10), C3-C06 (§3.10), C5-E1-10 (§3.9 nova linha), C3-C12 (§3.9), C3-D15 (§3.9 importação marítima) → fork da Fase 7/3.9/3.10.
- C3-C10, C3-C11, C3-E-10, C3-E-11, C5-GS-04 (partes de orçamento) → P07 (fork Fases 1–2) e ficha do Gifts.
- C3-D03, C3-D12, C5-E2-15, C5-ME-20, C2-12 (partes de saída) → P35 (fork Fase 6).
- C3-C11 (ICMS da entrada) → P36/fiscal.
- C5-ME-20 (regras de frete por peso/região) → P35 (frete de saída).
- C5-PL-06 (rastreabilidade, OCF em 8 passos, contagem cega) → P28–P33 (fork Fase 5) e Parte 5.11.
- C5-PL-13 (parte crédito do cliente) → P16 (fork Fases 1–2).
- C5-LG-16 (avisos do n8n) → Parte 8-B.
- C5-E1-15 (parte "data de corte" do grupo de produção) → P18 (fork Fases 1–2) e Parte 10.
- C6-D-18 (texto da ficha) → ficha do Lalamove V2 (aplicado só o efeito em P27).

## Marcas HOJE
Nenhuma mudança de marca de passo (P20–P24, P26, P27 seguem [PARCIAL]; P25 segue [A CONSTRUIR]). Só foram acrescentadas marcas de partes dentro das células.

### Log do fork Fase 5 (P28–P34, P32b) — E7, v1.2

Arquivo editado: `validacao/e7/p3-fase5.md` (linhas 209–225 do capítulo 03). Marcas HOJE dos passos: **nenhuma mudou** (P28–P34 seguem [PARCIAL]; P32b segue [A CONSTRUIR]). Primeira peça do E6 (DD-39) preservada.

Conferências no código (só leitura, `origin/main` de 06/12/2026):
- Estoki_V2 `02b49735`: setor de conserto com trava de quantidades (`supabase/migrations/20261130130000_UI_setor_conserto.sql:1-40`; teste `src/features/quality/services/__tests__/consertoService.test.ts`) → conserto [PARCIAL]; endereço tipo "quarantine" (`src/lib/schemas/locationSchema.ts:12`); "contagem cega" e "PIL-": 0 resultados.
- Fast_Gravacoes_V2 `36cbbec30`: status `paused` (`supabase/migrations/20260723125433_314d8f93-…sql:21`); motivo obrigatório NÃO VERIFICADO.
- Promo_Supply_V2 `15b38c60`: "gravadora" em migrations: 0 → cadastro da gravadora [A CONSTRUIR].

## Aplicado
| Onde | Mudança | Origem |
|---|---|---|
| Bloco custódia (Fase 5) | Novo bloco "Mais regras da custódia": fracionamento, reimpressão com motivo, etiqueta da transportadora ao lado do QR, contagem cega, OCI 24 h com baixa/custo/reposição/DP, coletor com crachá, etiqueta vermelha, portões de bip, alertas Champions + Zapp, meta 10 s, fotos 5 anos; HOJE com prova | C5-E2-03, C5-PL-06, C5-E2-05, DD-47 |
| P28 | Recebimento parcial/total com aviso ao Supply e "recebido parcial" no Champions; avaria recusada/ressalva com foto; prazo de reclamação por fornecedor (SPOT 7 dias úteis); HOJE [A CONSTRUIR] dessas partes | C5-E2-09, C3-D14 (parte P28), C3-C01 |
| P29 | OCF em 4 h úteis com ticket do fornecedor; devolução = novo recebimento; crédito do fornecedor como saldo (Supply/Finance); nota do fornecedor e 3 OCF/90 dias marcam no Gifts; conserto interno no Estoki (2 rodadas, teste, volta à triagem, plano-D60); SPOT triada antes do prazo; saldo: triagem aprovada é o gatilho da parcela "aguardando", Finance paga pela DD-43, retido com OCF aberta (RN-34), DD-48 pendente; HOJE com prova (conserto [PARCIAL], Finance sem alçada `asaas-proxy/index.ts:732-800`) | DD-43, C5-E1-11, C5-E2-06, C5-PL-03, C3-F16, C3-C01, C5-E1-04 |
| P30 | Formato do endereço em SP (Rua · Módulo · Andar) | C3-F04 |
| P31 | Código único por máquina no Fast + tabela de equivalência; DTF com sobra junta logos; prazo de gravação cresce com a quantidade (tabela do Gifts), 24 h do laser é meta de fila | C3-F08, C1-A-20 (parte DTF), C3-E-03 (parte P31) |
| P32 | Critério de peça conforme; pausa no Fast com motivo; DQP; HOJE status `paused` existe | C3-F02 |
| P32b | DD-44 (+2%/+3% também na externa; LTP 15–20% recusado); DD-50 pendente; cadastro da gravadora (prazos, cor, urgência, foto, retirada, condições comerciais); condições padrão da ordem (sem marca do fornecedor, sem divulgar, conferir antes de personalizar); campos de acompanhamento de 2025; volta da gravação (contagem × vendida/comprada, endereço, tarefa de manuseio com instrução da O.S.); fornecedor direto na gravadora → decisão pendente; pagamento na solicitação única com gatilho "coleta liberada", regras DD-43, Compras envia o comprovante; 2 divergências históricas de 1 linha (amostra 2024; LTP); HOJE com prova Supply | DD-43, DD-44, DD-50, C3-F01, C3-F10, C2-22, C1-D-04, C1-A-28, C3-F19, C3-C12, C5-E1-04, C1-D-03, C3-F16 (retrabalho) |
| P33 | Cronograma do dia (fim do expediente, ordem, 3 listas, todos veem no sistema); juntar itens no manuseio (kits); contagem por peso e insumos padrão; "quantidade insuficiente" → regra de pedido incompleto, reprovadas = perda; pergunta "Gestão de Goiás" → Parte 10.2; HOJE [A CONSTRUIR] | C3-F17, C4-P01p, C3-F05, C3-F03, C6-C-11 |
| P34 | Quem pede o parcial: ES-13 × V5-16, recomendação, decisão pendente → Parte 10.2; separou diferente do pedido → motivo e aviso ao vendedor; HOJE [A CONSTRUIR] | C5-E2-12, C5-E2-09 |

Correção do dono (06/12) respeitada: o comprovante à gravadora é enviado pelo Compras (Supply); C5-E1-03 não aplicado.

## Não aplicado
| Achado | Motivo |
|---|---|
| C1-A-20 (silk vazado, entretela de boné) | Dica de técnica → anexo FICHAS-POR-TECNICA / Parte 4.10 |
| C1-B-15 | Rodapé do arquivo fechado e termo da O.S. de fabricação → P20/P22 (fork Fases 3–4) e Parte 4.5; o "START do operador" já está no texto |
| C2-22 (rodapé da O.S., contrato de fabricação, bloquear status do WhatsApp das gravadoras) | Parte aplicada em P32b; O.S./contrato → P20/P22/P24 (fork Fases 3–4) e Parte 4.5/4.6 |
| C3-F01 (texto pronto "vale o % da gravadora") | Contradiz a DD-44 (regra do dono vence): virou divergência histórica de 1 linha; cadastro da gravadora aplicado sem o % |
| C3-F10 (valores de 2021, Oficina Criação fora da matriz) | Matriz de gravadoras → Parte 4.6; só o tipo de condição entrou no cadastro em P32b |
| C3-F16 (parte P43) | P43 → fork Fase 7 |
| C3-C01 (parte P43) | P43 → fork Fase 7 |
| C3-C12 (nova linha na §3.9) | §3.9 → fork Fase 7/3.9; aqui só a menção em P32b |
| C3-D14 (parte P37) | P37 → fork Fase 6 |
| C3-E-03 (3.10, P07) | 3.10 → fork Fase 7/3.10; P07 → fork Fases 1–2 |
| C5-E2-09 (parte P39) | P39 → fork Fase 6 |
| C5-E2-12 (linha da §3.9) | §3.9 → fork Fase 7/3.9 |
| C5-PL-03 (Parte 8 "Conserto 1744 → Estoki") | Parte 8 (08-BITRIX24-DE-PARA) |
| C5-PL-06 (equipamentos plano-D49) | Parte 4.9/5.11; demais itens aplicados |
| C5-GS-10 | Embalagem "não informado" → P07 e dossiê Gifts |
| C5-LG-16 | Tabela de avisos do n8n → Parte 8-B (o aviso de estoque mínimo não tem lugar na jornada: a Promo não trabalha com estoque próprio) |
| C5-E1-04 (texto §4.14) | Parte 4.14; em P29/P32b entrou o gatilho da parcela |
| C1-D-03 (texto "RN-12 limitou a peça piloto") | Superado pela DD-39; entrou só como divergência histórica de 1 linha em P32b |
| C3-E-04, C3-E-08 (achados-nop) | Preço/medida do Squeeze e regra anti-inversão → dossiê Gifts §3.4; nada na Fase 5 |
| C5-E2-03 (linha da 5.10) | Parte 5.10; bloco da Fase 5 aplicado |

Itens novos "a construir" para a Parte 9: custódia completa no Estoki (fracionamento, contagem cega, OCI 24 h, crachá, etiqueta vermelha, portões de bip, alertas via Zapp); gatilho do saldo pela triagem no Finance; nota do fornecedor + marca de reincidência no Gifts; conserto com 2 rodadas e re-triagem; cadastro da gravadora no Supply com acompanhamento por quantidade; cronograma do manuseio em 3 listas no Fast; aviso de recebimento/separação parcial ao Champions.

### Log E7 — Fase 6 (P35–P39), arquivo p4a-fase6.md

Forma: as 5 linhas de passo receberam frases curtas (célula "O que acontece" e "HOJE"); o detalhe foi para um bloco novo **"Regras da Fase 6"** logo abaixo da tabela (subtítulos P35, P36, P37, P38, P39), para não inchar as células. Marcas HOJE dos passos: nenhuma mudou (P35–P39 seguem [PARCIAL]); só foram acrescentadas partes [A CONSTRUIR].

## Aplicado (33)
- P35: C1-A-05 (cotação: +3 kg, desconto, cotação reversa, cobertura, pré-nota; ligação às 08h foi para P38); C5-E2-02 (validação de transportadora/motorista antes da 1ª contratação, só a parte P35); C5-E2-15 (ranking 3×3, motivo obrigatório, valor da carga); C3-F12 (cotação escolhida guarda nº/quem/valor/prazo); C3-F22 (duas notas; pesos = decisão pendente — Parte 10.2; código NÃO VERIFICADO); C3-D03 (restrições por transportadora, RNTRC, franquias Rodonaves); C6-D-15 (Total Express só Expresso até 10 kg — Standard = decisão pendente; peso cubado; divergência de peso Melhor Envio); C3-D02 (seguro = valor da nota; teto R$ 10.000; reforça DD-30); C3-D12 (validade da cotação; horário de corte NÃO VERIFICADO); C5-ME-20 e C5-LG-05 (regras práticas como proposta da engenharia; variável "frete grátis R$ 299" não herdada); C3-F11 (BlaBlaCar/ônibus; gratificação e limite = decisão pendente); C2-12 (cobertura por cidade e transportadora preferida no Singu); divergências históricas C1-A-07, C2-08 (vale a política de frete de 05/11/2026, P07) e C3-D10.
- P36: C5-E1-21 (aviso das 20 h, FI-38, na célula); C1-A-09 (rascunho da NF); C5-CL-10 (Bling: autorização e webhooks só pelo dono, NF-e + NFS-e); C5-ME-08 (NFS-e, NÃO VERIFICADO); C6-D-10 (dois saldos); C5-ME-13 + **DD-42** (relatório semanal "entregue sem faturamento", Finance gera, Zapp entrega); C5-LG-16 (avisos n8n de NF, só a parte P36); C4 P02p (confirmação, sem mudança).
- P37: C3-F12 (prazo máximo de coleta); C5-LG-07 (coleta D+1 útil, como proposta); C3-D11/C6-D-15 (Braspress coleta manual); C5-E2-05 (portões de bip, parte P37); C3-D14 + C2-11 (prova para a transportadora, contagem de volumes); C3-D13 (Mini DANFE, a confirmar com o contador); C2-09 (cartão de alerta ao motorista).
- P38: C3-D11 (critérios atrasado/parado; extravio escondido na Rodonaves); C5-LG-07 (avisos de frete, como proposta); C1-B-07 + C2-11 (custódia, só a parte de Logística); C3-D01 (sinistro: prazos, data-limite no Loggi, nunca abater da fatura); C1-A-06 (SEFAZ e troca de transporte; teto/aprovador = decisão pendente); **DD-47** (etapa e prazo no contexto da conversa do Zapp, Z-15/`champions.pedido.status`); **DD-45** (aviso ao cliente fica na linha do tempo do contato no Singu).
- P39: C5-E2-09 (entrega parcial × total, parte P39); C2-11 (data, quem recebeu, aviso imediato ao vendedor); **DD-42** (remessa entregue sem NF de venda entra no relatório); C3-D05 (comprovante por foto e dados do motorista na Lalamove, só a parte P39); C3-D04 (tentativas 3 × 2, só a parte P39); C5-CL-10 (NF de saída do Bling ativa o cliente no Singu até o Champions emitir pedidos).

## Não aplicado (e para onde vai)
- C1-B-07 — rotinas do Financeiro (dias 01/10/20, inadimplência, comissão, holerite) e do DP → Parte 4 §4.13/§4.14/§4.15.
- C2-08 — pergunta "frete grátis × cobrado" como DD nova → não aberta: a política de frete de 05/11/2026 (P07) já decide; ficou como divergência histórica. Se o coordenador quiser a pergunta, é com o E10 (Parte 10.2).
- C2-09 — cartão de agradecimento com QR Code dentro da caixa e caixas-padrão P/M/G/GG → P33 / Parte 4.11 (Manuseio).
- C2-11 — itens de P27, P41, P42 e cadastro de endereços nos aplicativos → outros passos / Parte 4.7.
- C2-12 — linha de transportadoras da Parte 2.1 e ficha do Loggi → E da Parte 2 / Parte 6.
- C3-C11 — Asia Import (reposição e faturamento SP/SC) → P07 e P25/P26 (outro fork).
- C3-D04 — tabela de preço (GRIS, seguro 0,40%), faturamento quinzenal, contrato 12 meses → ficha do Loggi / Parte 7.
- C3-D05 — demais regras da corrida Lalamove (paradas, rejeitada/expirada, troca de motorista em 15 min) → ficha do Lalamove (Parte 6) e P26–P27.
- C3-D14 — recebimento com ressalva → P28 (Fase 5).
- C5-E2-02 — texto da 4.7 e fichas Loggi/Lalamove → Parte 4.7 / Parte 6.
- C5-E2-05 — portões de bip da gravação e do manuseio → P31–P33 (Fase 5).
- C5-E2-09 — partes P28 e P34 → Fase 5.
- C5-LG-07 — diferença de fatura (P41) e tabela da 8-B → P41 / Parte 8-B.
- C5-LG-16 — avisos de parcelas, recebimentos, aguardando compra, estoque mínimo → Parte 8-B, P21/P23/P30/P40.
- C5-ME-13 — plano de contas e centros de custo; tom da cobrança → Parte 4 (Controladoria) / P40.
- C5-CL-10 — itens só do dono → Parte 10 (DD-23).
- C3-D13 — glossário "Mini DANFE" → Parte 10.

### Registro do fork E7 — Fase 7 (P40–P45), §3.9 e §3.10

Arquivo editado: `validacao/e7/p4b-fase7-39-310.md` (linhas 244–298 do capítulo 03).
Marcas HOJE dos passos: **nenhuma mudou** (P40–P43 e P45 seguem [PARCIAL]/[A CONSTRUIR] como antes; P44 segue [DEFEITO]).

## Evidência nova no código (só leitura, `origin/main` de 06/12)
- Finance (`08c3375a0`): régua com etapas antes/depois do vencimento — `supabase/migrations/20251224131124_ba505513-65a5-41ab-a825-33ced2883024.sql:2-8`; o WhatsApp da régua vira link `wa.me` montado no Finance — `supabase/functions/whatsapp-ia-proativo/index.ts:678`, chamado por `executar-regua-cobranca/index.ts:253-259`; nenhum aviso ao vendedor; nenhuma lista semanal de contas nem relatório "entregue sem faturamento" achados.
- Singu (`92538d331`): rodízio agendado — `supabase/migrations/20260924213115_t213_rodizio_pg_cron_jobs.sql:39-42`; nenhuma regra de "20 protegidas"/avisos 90-60-30-15/teto de 100 (`git grep protegid`).

## Aplicado
| Onde | Mudança | Origem |
|---|---|---|
| P42 | Interações do pós-venda na linha do tempo do Singu, para sempre; contexto do Champions na conversa do Zapp; relatório semanal "entregue sem faturamento" + ligação NF de remessa × NF de venda; Entra→Sai com `interacao.registrada`; HOJE com estado da linha do tempo ([CONSTRUÍDO, SEM TESTE] tabela; [DEFEITO] fila do Zapp; [A CONSTRUIR] voz/e-mail/SMS, contexto, relatório) e NPS duplicado no Zapp | DD-45, DD-47, DD-42, COB-C5 ME-13, anexo ZAPP §4/Z-18 |
| P40 | Avisos DD-42 (boleto D-1, D0, atraso ao cliente e ao vendedor; segunda 07h); confirmar antes de cobrar; parcela = título; acordo suspende inadimplência; pagamento parcial e a maior (crédito do cliente); nota de crédito; contexto de cobrança no Zapp; registro no Singu; tom da cobrança e prova por autorização de funcionário (sem mudar RN-24); divergência histórica 30/45 dias (sem nomes de clientes); HOJE com prova da régua e do `wa.me` | DD-42, DD-45, DD-47, COB-C4 F08/F12, COB-C5 E1-20, COB-C6 B-13, C1-A-08, C6-C-09 |
| P41 | Alçada DD-43 (até R$ 5.000 analista; acima coordenadora; sem teto); conferência cotação × DACTE × boleto e aviso > R$ 500; carteiras pré-pagas e pagamento a motorista; custo real Lalamove e corrida clonada; Total Express (faturamento, sinistro não se abate); lista de contas a pagar de segunda 07h | DD-43, DD-42, COB-C2 C2-11/C2-14, COB-C3 F12/D01/D04/D06/D09, COB-C5 LG-07 |
| P43 | Prazo de reclamação SPOT; reposição XBZ (ticket, etiqueta) e crédito com fornecedor como saldo; retrabalho da gravadora; sinistro com transportadora e data-limite no Loggi; mensagens no Singu; chamado visível no Zapp | C1-A-04, COB-C3 F16/C01/D01, COB-C5 PL-13, DD-45, DD-47 |
| P44 | Apuração do dia 1 (CH-77), crédito do closer anterior (CH-80), venda cancelada sai da meta (CH-64); hora extra sobre comissão (Súmula 340); premiações de incentivo + prêmios extras (alvo Champions → DP V3, [A CONSTRUIR]); 2,5% NÃO VERIFICADO; vínculo CLT→PJ como pendência | COB-C5 E1-18/ME-12, COB-C6 B-13/C-04/C-15, COB-C4 C02 |
| P45 | Carteira DD-41 (ativo/ex-cliente/prospect; 20 protegidas por 6 meses; avisos 90/60/30/15; teto 100/semana); anel do rodízio e crédito do anterior; regulamento 2025 complementa (→ 4.2); divergência histórica 12 meses; redistribuição em 48 h no desligamento; presentes como pendência; "relógio de inativação" → "relógio da carteira"; HOJE com o rodízio agendado que não segue a DD-41 e sem SDR | DD-41, COB-C6 C-01/C-03/B-14, COB-C4 C11, COB-C5 PL-05 |
| §3.9 Cancelamento (RN-11) | Exceção só com o coordenador comercial; sinal vira nota de crédito; devolver sinal exige o Financeiro; divergência histórica CH-68 | COB-C5 E1-13, PL-11 |
| §3.9 linhas novas | Pedido cancelado depois de formalizado (efeito por setor); Cliente quer mudar depois da formalização (pedido de mudança); Produto em falta depois da compra; Produto sem grupo de produção; Máquina parada/fila estourada; Peça chega com defeito (conserto no Estoki, aponta P29); Entrada por aéreo ou importação direta; Fornecedor com condição de pagamento própria (DD-43, DD-48, DD-49 pendentes; comprovante pelo Compras) | COB-C5 E2-01/E1-12/E1-10/PL-11/E2-08/PL-03, COB-C3 D15, DD-43 |
| §3.9 Amostra | SPOT: 1 por referência/cor, uma compra por ano, com desconto | COB-C3 C13 |
| §3.9 Retirada FOB | Registro de quem retirou; retirada = entrega; comissão não depende (divergência ES-20) | COB-C5 E2-11 |
| §3.9 Pedido incompleto | Quem autoriza o parcial: plano ES-13 × regra 2024 → decisão pendente (Parte 10.2) | COB-C5 E2-12 |
| §3.9 Gravação perdeu peças | +2%/+3% também com gravação externa; LTP 15–20% recusado; DD-50 pendente; FA-06; tolerância de 3% da SPOT sem mudar a compra | DD-44, DD-50, COB-C3 C09, COB-C5 E2-08 |
| §3.9 Reentrega | Motivo e responsável no Loggi; destinos no Estoki; Finance acerta nota e custo | COB-C5 E2-10 |
| §3.10 | Valores antigos do n8n não valem; pagamento ao fornecedor por tipo (importadora integral, fabricado sinal); XBZ só separa após pagamento; portador XBZ cadastrado; prazos e cortes da SPOT; saldo após triagem só no fabricado (corrige o exemplo de pronta-entrega liso) e DD-48; prazo de gravação por técnica × meta de fila; nova linha "Entrega + 13 dias" (aviso D-1) e aviso D0/atraso; parágrafo "Avisos fixos da semana" | COB-C5 E1-25/GS-15, COB-C3 C02/C05/C06/E-03, DD-42, DD-43, DD-48 |

Total: **44 achados aplicados** (contando cada código uma vez) + DD-41, DD-42, DD-43, DD-44, DD-45, DD-47 e as pendências DD-48, DD-49, DD-50.

## Não aplicado (e por quê)
| Achado | Motivo |
|---|---|
| COB-C2 C2-01 (mensagens-modelo) | Pertence à Parte 7 §5 e ficha do Zapp |
| COB-C2 C2-11 (cadeia de custódia, ônibus, redespacho) | Pertence à Parte 4.7 e a P27/P37/P38 (só a conferência em três entrou em P41) |
| COB-C3 F12 (prazo de coleta, levar à transportadora) | Pertence a P35/P37 (só a guarda da cotação entrou em P41) |
| COB-C3 C09 (Pantone sem garantia, prova física paga, logo em vetor) | Pertence a P20/P24/P32b; o "comprar 3%" da SPOT **não** aplicado: vale a DD-44 (+2%) |
| COB-C3 C05 (14 status da XBZ no kanban) | Pertence a P22–P25 e Parte 4.6 (só o caminho crítico entrou na §3.10) |
| COB-C3 C01, D01 (partes de recebimento P28/P38) | Pertencem a P28/P38 (fork Fase 5/6) |
| COB-C1 C1-A-09 (rascunho da NF no Bling) e a parte de faturamento de COB-C4 F08 | Pertencem a P36 |
| COB-C1 C1-A-10 (folha 2024) | Pertence à Parte 4.15 / 5.7 (DP) |
| COB-C4 F04 (vale do dia 15), F06 (holerite pelo Zapp) | Pertencem à Parte 4.14 / 5.7 (DP), não à comissão |
| COB-C5 E3-04 (bots do Fator X) | Pertence à Parte 6, ficha do Fator X |
| COB-C5 E3-05 (vale passo a passo) | Pertence à Parte 5.7 |
| COB-C5 LG-16 (avisos n8n de mar/2026) | Pertence à Parte 8-B (os avisos novos da DD-42 entraram em P40/P41/P42) |
| COB-C5 PL-05 (checklist de desligamento) | Pertence à Parte 5.10 / ficha do DP (só a redistribuição em 48 h entrou em P45) |
| COB-C5 PL-06 (fracionar volumes, contagem cega, OCI, OCF em 4 h) | Pertence a P28–P30 e Parte 5.11 (fork Fase 5) |
| COB-C5 PL-03 (detalhe do conserto e troca "Conserto 1744 → Estoki" na Parte 8) | Detalhe pertence a P29 e Parte 8; na §3.9 só uma linha que aponta para P29 |
| COB-C5 ME-13 (plano de contas, 11 centros de custo) | Pertence à Parte 4 Controladoria (só a ligação remessa × venda entrou em P42) |
| COB-C6 C-15, C-01, B-14 (texto da Parte 10) | O texto de decisão/divergência pertence à Parte 10 (E10); aqui só a citação de uma linha |
| COB-C4 C11 (regras de férias, falta, troca etc.) | Detalhe pertence à Parte 4.2/P02; P45 só aponta |
