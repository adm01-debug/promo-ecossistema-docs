# REGISTRO DE MUDANÇAS — VERSÃO 1.2 (06/12/2026)

Versão 1.1 preservada em `versoes/MANUAL-v1.1.md` (e a 1.0 em `versoes/MANUAL-v1.0.md`). Origem: decisões do dono de 06/12 (DD-39 revista, DD-41 a DD-48), leitura das fontes que faltavam (COB-C1 a C6: Visão/Gestão, DP 5X1/Vision360/Bitrix 2026, operação e comercial/financeiro no servidor, Acervo Ti01 e Adm01) e o desenho Zapp × Champions × Singu.


---

## MUDANÇAS — E6 (primeira peça em toda O.S.)

Origem de todas as mudanças: **regra do dono, mensagem direta de 06/12/2026** ("TODA O.S. precisa aprovar a primeira peça; alguns
casos apenas com o vendedor e o coordenador de design, outros casos com o cliente também"), somada à DD-39 (registro no Fast) e à
nova leitura da RN-12 (a primeira peça existe sempre; o pedido do cliente é um dos casos em que o cliente entra na aprovação).

## Evidência no código (só leitura, `main` de 06/12/2026)

| Sistema (commit) | Achado | Marca usada |
|---|---|---|
| Promo Design V2 (`fa80943e`) | `service_orders.aprovar_primeira_peca BOOLEAN DEFAULT FALSE` (`supabase/migrations/20260317181517_9712c083-b95c-4691-918d-642b758df950.sql:30`); caixa na tela `src/features/service-orders/pages/ServiceOrder.tsx:795` | [PARCIAL] — caixa sim/não opcional; falta virar "cliente também aprova", vir do pedido e ter tela de aprovação do coordenador |
| Promo Supply V2 (`da92d3c8`) | enum `status_producao_enum` com `primeira_peca` (`supabase/migrations/20260517123005_23dd31d1-6cda-4234-9f92-7307db517b26.sql:16`); tela "AGUARDANDO APROVAÇÃO 1ª PEÇA" (`src/pages/pedidos/PedidoDetailsDialog.tsx:431,476`) | [PARCIAL] — situação existe; sem foto, sem quem aprovou, sem ligação com o Fast, sem evento |
| Fast Gravações V2 (`36cbbec30`) | `git grep` de "piloto", "primeira_peca", "primeira pe", "first_piece": nenhum resultado. Existe `lot_quality_inspections` (fotos, aprovado/rejeitado/condicional) em `supabase/migrations/20251220142015_2e9cca54-f820-43ff-b527-c074f79eebb4.sql:52` | Primeira peça [A CONSTRUIR]; a inspeção de lote citada só como base possível (se foi exercitada: NÃO VERIFICADO) |
| Promo Champions V2.1 (`358f1da28b`) | `git grep` de primeira peça: só "piloto" da gamificação (corrida), nada de primeira peça | [A CONSTRUIR] |

## Mudanças por capítulo

**10-DECISOES-E-GLOSSARIO.md (Parte 10)**
- DD-39: "primeira peça de acerto interna só em fichas *em teste* e lotes grandes; falta definir lote grande" → "Toda O.S. tem aprovação da primeira peça, feita e registrada no Fast; aprovam sempre o vendedor e o coordenador de design; o cliente também nos casos definidos (DD-40)", com reprovação → ajuste/nova peça/motivo e a nova leitura da RN-12. Pendência do "lote grande" removida.
- 10.2: nova **DD-40 PENDENTE** "Em quais casos o cliente também aprova a primeira peça?" com a recomendação (cliente pediu — RN-12; primeira compra; Pantone crítico; fabricado sob medida; ficha *em teste*; valor acima de um limite) e "o vendedor marca no pedido; o Design herda na O.S.".
- Glossário: "Peça piloto / 1ª peça — só existe quando o cliente pede" → dois verbetes: **Primeira peça** (toda O.S., quem faz, onde registra, quem aprova) e **Peça piloto** (nome antigo para a primeira peça quando o cliente também aprova).

**03-JORNADA-DO-PEDIDO.md (Parte 3)**
- Grupo fabricado personalizado: "peça piloto só se o cliente pediu" → "primeira peça do fornecedor aprovada antes do lote, em toda O.S. — DD-39".
- Status do Champions 7 e 11: "Peça piloto em aprovação (só quando o cliente pediu)" → "Primeira peça em aprovação / aprovada / reprovada — nova peça", com os eventos novos.
- P18: marca "cliente quer peça piloto" → "cliente também aprova a primeira peça" (RN-12 + DD-40; Design herda).
- P20: ficha "peça piloto só se o cliente pediu" → "quem aprova a primeira peça"; estado da caixa `aprovar_primeira_peca` marcado [PARCIAL] com arquivo:linha.
- P24 (fabricado): reescrito o trecho da peça piloto → quem faz (fornecedor), quem aprova (vendedor + coordenador de design; + cliente quando marcado), onde (foto pelo Supply → registro no Fast; aviso pelo Zapp; cliente pelo Champions/Zapp com foto), reprovada (ajuste, nova peça, motivo), status no Champions; eventos `compra.primeira_peca_pronta`, `primeira_peca.aprovada/reprovada`; estado [PARCIAL] com a prova do Supply.
- P32 (interna): "peça piloto só quando o cliente pediu; sem pedido segue direto" → primeira peça em toda O.S. (técnico grava, líder registra no Fast, aprovações, lote só depois, reprovação, status); evento `gravacao.primeira_peca_pronta`; estado [A CONSTRUIR] com a busca vazia no Fast e a base `lot_quality_inspections`.
- P32b (externa): "na 1ª peça Compras compara a foto e libera" → mesma regra, foto da gravadora pelo Supply ao registro do Fast; eventos.
- P33: "peça piloto do kit (só se o cliente pediu)" → "primeiro kit aprovado antes do lote (kit é campo da O.S. → DD-39)".

**04-DEPARTAMENTOS.md (Parte 4)**
- 4.3 Closer: novo item "Primeira peça" (aprova sempre; marca quando o cliente aprova; manda foto ao cliente) [A CONSTRUIR].
- 4.5 Arte Final: campo "aprovação de peça piloto (só se o cliente pediu)" → "o cliente também aprova a primeira peça (herdado do pedido)"; novo item "Aprovação da primeira peça" pelo coordenador de design, com estado [PARCIAL] e arquivo:linha; FTPT "peça piloto" → "quem aprova a primeira peça".
- 4.6 Compras: 1ª peça da gravadora e do fabricante vai ao registro no Fast e só libera depois das aprovações; Kanban alvo "Peça piloto em aprovação (só se o cliente pediu)" → "Primeira peça em aprovação (toda O.S.)".
- 4.10 Gravação: processo, Kanban alvo e "Hoje" — peça piloto condicional → primeira peça de toda O.S. [A CONSTRUIR].
- 4.11 Manuseio: Kanban alvo "Peça piloto do kit (só se o cliente pediu)" → "Primeiro kit aprovado".

**05-COLABORADORES.md (Parte 5)**
- Closer: "escolhe a peça piloto quando o cliente pede" → marca quando o cliente também aprova + nova tarefa de aprovar a primeira peça de toda O.S.
- Coordenador(a) de Fechamento de Arquivos: entra também em P24/P32/P32b; recebe a foto; **nova tarefa: aprovar a primeira peça**; estado [A CONSTRUIR].
- Coordenador(a) de Compras: "peça piloto só quando o cliente pede" → primeira peça do fornecedor/gravadora em toda O.S.
- Coordenador(a) de Gravação: nova responsabilidade (garantir que o líder de cada técnica registre a primeira peça) e evento `gravacao.primeira_peca_pronta`.
- Técnicos de gravação: "peça piloto só quando o cliente pediu" → primeira peça em toda O.S. (técnico grava, líder registra, espera aprovação).
- Dia-exemplo (5.8): passo 8 (marca do cliente só no boné; nota sobre a DD-40 "primeira compra"), passo 14 (caneta: primeira peça aprovada pelo Closer e pelo coordenador de design antes do lote), passo 16 (boné: foto pelo Supply → Fast; três aprovações; o que acontece se reprovar); "Situação da construção" ganhou a linha da primeira peça.

**A-CATALOGO-DE-SISTEMAS.md (Parte 6)**
- Champions: novo módulo "Primeira peça" [A CONSTRUIR].
- Design: nova linha "Primeira peça na O.S." [PARCIAL] com arquivo:linha.
- Supply: "Peça piloto, ficha técnica, prova de gravação [A CONSTRUIR]" → primeira peça [PARCIAL] com prova; resto [A CONSTRUIR]; nota "gravação terceirizada e sua peça piloto" ajustada.
- Fast: linha "Peça piloto… só quando o cliente pede (RN-12)" → Fast é o registro de toda primeira peça [A CONSTRUIR]; saída ao Champions com os eventos novos; nova saída ao Design; lacuna 3 reescrita.

**B-MATRIZ-DE-INTEGRACOES.md (Parte 7)**
- Fast → Champions: "peça piloto" → eventos da primeira peça; novas linhas Fast → Design, Champions → Fast (aprovação do vendedor/cliente) e Supply → Fast (`compra.primeira_peca_pronta`).
- Evento 23: `gravacao.piloto` → família da primeira peça (`gravacao.primeira_peca_pronta`, `compra.primeira_peca_pronta`, `primeira_peca.aprovada`/`reprovada`), produtor, consumidores e o que falta.

**08-BITRIX24-DE-PARA.md (Parte 8)** — funil de gravação: anotado que a etapa "Aprovação da peça piloto" é herdada pela primeira peça de toda O.S. no Fast.
**08b-N8N-AUTOMACOES.md (Parte 8-B)** — fluxo `Aprovação Peça Piloto Grupo Bitrix`: herdeiro passa a ser o registro do Fast (com Supply, Zapp e Champions), nas duas tabelas.
**00-CAPA-E-VISAO-GERAL.md (Parte 1)** — Fast: "peça piloto só quando o cliente pede — RN-12" → "registro e aprovação da primeira peça de toda O.S. — DD-39".
**anexo-FICHA-TECNICA-DESIGN-FAST.md** — camada 2 "peça piloto" → "quem aprova a primeira peça"; situação *em teste* sem "1ª peça obrigatória" (agora é de toda O.S.); §5 passo 5 reescrito (primeira peça de toda O.S., registro, aprovações, reprovação, fabricado/externa, eventos); lista de eventos do §5; §7 linha do Design corrigida (`aprovar_primeira_peca` é caixa sim/não, não texto) e nova linha do registro no Fast [A CONSTRUIR]; §9 DD-39 reescrita e DD-40 acrescentada.
**anexo-FICHAS-POR-TECNICA.md** — só a nota de abertura: novo item dizendo que "primeira peça" é a de toda O.S. e que nenhuma ficha a dispensa. Nenhuma ficha dizia que a primeira peça era opcional (busca por "opcional", "só se o cliente", "piloto" perto de "primeira peça": nada a corrigir).

## Escolhas da engenharia (não são texto do dono — conferir)
1. **"Coordenador de design"** foi lido como a **Coordenação de Fechamento de O.S. (Arte Final — hoje Matheus Santos)**, dona da O.S. Se o dono quis dizer a Coordenação de Criação, troca-se só o nome (avisado na 4.5).
2. **Caminho da foto do fornecedor/gravadora:** o Compras sobe no Supply e o Supply leva ao registro do Fast (para cumprir "registrada no Fast" também em P24/P32b).
3. **Onde cada um aprova:** vendedor e cliente pelo Champions/Zapp, coordenador de design pela foto do registro (aviso pelo Zapp). A tela exata é decisão de construção.
4. **Nomes de evento** `gravacao.primeira_peca_pronta`, `compra.primeira_peca_pronta`, `primeira_peca.aprovada`, `primeira_peca.reprovada` substituem `gravacao.piloto` e `compra.piloto` do plano de 26/11 (README:169,175).
5. **Manuseio:** o primeiro kit entra na regra porque kit e caixa são campos da O.S. (Parte 4, 4.5).

## Não aplicado (e por quê)
- **Contagem de eventos da Parte 7 (39 eventos; 22 [A CONSTRUIR])** não mudou: a primeira peça foi incluída na linha 23, que segue [A CONSTRUIR]; o Supply só tem a situação interna, sem evento.
- **Nomes de etapas do Bitrix** ("Aprovação da peça piloto", funil Studio "Aprovação | Peça Piloto", Manu 01–10 "Peça Piloto", funis 1608/1610) mantidos: são nomes reais do Bitrix; só foi anotado o herdeiro.
- **anexo-COBERTURA-DAS-FONTES.md:** a única menção é o nome do fluxo n8n — nada a corrigir.
- **09-ESTADO-REAL-E-PLANO.md (Parte 9):** sem menção; incluir a primeira peça no plano em ondas (Fast registro + Design caixa + Supply foto + Champions aprovação do cliente) fica para quem edita a Parte 9.
- **02-FONTES-DA-VERDADE.md:** sem menção; se a Parte 2 listar "dono de cada dado", o registro da primeira peça é do Fast (DD-39) — para o editor da Parte 2.

---

## MUDANÇAS — E7 (v1.2: Parte 3 Jornada do Pedido e Parte 9 Estado real e plano)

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

---

## MUDANÇAS — Editor E8 (Partes 4 e 5) — v1.2, 06/12/2026

Arquivos editados (no lugar, só acréscimos e trocas pontuais; nada apagado sem substituto):
- `capitulos/04-DEPARTAMENTOS.md` (262 → ~355 linhas)
- `capitulos/05-COLABORADORES.md` (168 → ~215 linhas)

Base: `BRIEF-V1.2.md` (DD-41..DD-47), `BRIEF-V1.1.md`, `REGRAS-PAGAMENTO-FORNECEDOR.md`, achados COB-C1..C6 com "Onde entra" em Parte 4/§4.x ou Parte 5/§5.x (230 blocos extraídos; todos lidos). **Correção do dono aplicada:** quem envia o comprovante ao fornecedor é o **Compras**, uma vez só, pelo Zapp; o Finance paga, anexa e avisa "pago". C5-E1-03 **não** aplicado.

## 1. Decisões do dono aplicadas

| DD | Onde entrou |
|---|---|
| DD-41 (carteira: ativo / ex-cliente / prospect + IPC; 20 protegidas por 6 meses; avisos 90/60/30/15; teto 100/semana; rodízio [PARCIAL] sem SDR) | 4.2 Missão e Hoje; 4.3 Regras do dono, Metas, regulamento 2025; 5.2 linhas SDR, Closer, Coordenador Comercial e nota de metas. "Carteira inativa"/"inativos" trocados em 4.2, 4.3, 5.2 (sobram só como citação do termo aposentado ou divergência histórica) |
| DD-42 (avisos Finance → Zapp) | 4.13 bloco "Avisos automáticos"; 5.11 tabela "Alertas e relatórios automáticos" |
| DD-43 (pagamento a fornecedor) | 4.6 (pagamento e comprovante, homologação, DD-48/DD-49); 4.14 (cargos com Clarkson/Danila, regras, chave PIX + videochamada, um pedido por compra, comprovante pelo Compras, Kanban ALVO, Hoje com `asaas-proxy/index.ts:732-800`); 5.1 (Diretor homologa como diretor comercial; Danila acima de R$ 5.000); 5.4 (Coordenador de Compras homologa; Analista envia comprovante); 5.6 (nova tarefa do Clarkson; Contas a Pagar); 5.8 passo 11; 5.13 reescrita das alçadas |
| DD-44 (+2%/+3% também com gravadora externa; LTP recusada) | 4.6 Quantidade a comprar e cadastro da gravadora |
| DD-45 (toda interação no Singu, para sempre) | 5.10 nova linha |
| DD-46 (Lux alimenta, Singu é dono) | 4.1 (bloco novo + Hoje); 5.2 Analista de Inteligência |
| DD-47 | Sem trecho próprio nas Partes 4/5 (o desenho está no anexo do Zapp); não repetido |
| DD-48, DD-49, DD-50, DD-51 | Citados como pendentes com a recomendação do brief: 4.6, 4.14, 5.4, 5.8 (DD-48); 4.6, 4.14 (DD-49); 4.6 (DD-50); 4.15 TI, 5.7, 5.10 (DD-51) |

## 2. Achados aplicados (por seção)

- **4.1 Inteligência de Dados:** C6-LUX, C6-A-LUX, C6-B-LUX, C6-C-LUX, C6-D-LUX, C4 C13, C6-B-06, C6-C-16, C1-A-17, C1-C-11, C5-ME-24, C6-A-01, C5-CL-08, C6-A-03, C6-D-02, C6-B-05, C6-B-08, C6-B-02, C1-C-10, C6-A-08, C6-A-11, C6-B-01.
- **4.2 SDR:** C4 C01 (tira o NÃO VERIFICADO dos 5 times), C5-CL-03, C2-29, C1-B-05, C4 C04, C4 C15, C1-C-14, C5-CL-01, C6-B-04, C6-C-02, C1-A-18, C6-C-05, C6-C-06, C5-E3-07.
- **4.3 Closer:** C5-CL-01, C4 S01, C4 C11 + C6-C-01 (regulamento 2025 e divergências), C4 C12, C1-B-05, C1-A-11, C1-C-09, C4 C02, C6-C-04, C2-20, C4 C14, C4 X01, C6-B-03.
- **4.4/4.5 Artes:** C5-E2-13, C3-E-02, C1-C-20, C6-C-07, C6-B-10, C6-C-08, C1-B-03, C2-10, C2-22, C5-CT-04, C5-E2-01.
- **4.6 Compras:** C1-A-01, C1-A-02, C1-A-04, C3-F16, C1-A-23, C3-F18, C1-C-12, C1-D-04, C2-01, C3-F01 (só as condições da gravadora), C3-F10, C3-C01, C3-C03, C3-C04, C3-C05, C3-C12, C5-M-01, C5-E1-06, C5-E1-07, C5-E1-08, C5-E1-09, C5-E1-11, C5-E1-12, C5-CT-02, C5-CT-10, C5-ME-03, C5-ME-15, C5-ME-18, C6-C-13, C3-E-06, C1-B-03, C4 F05.
- **4.7 Logística:** C1-A-05, C1-B-07, C2-11, C2-14, C3-D09, C3-F11, C3-F12, C3-F14, C3-F22, C3-D01, C3-D03, C3-D05, C3-D06, C3-D07, C3-D12, C3-D15, C5-E2-02, C5-LG-01 (corrige "Lalamove V2 [CONSTRUÍDO] exercitado com 50 pedidos de teste" → [CONSTRUÍDO, SEM TESTE]: são dados de demonstração), C5-LG-02, C5-LG-03, C5-LG-04, C5-LG-06, C5-ME-20, C6-D-15, C5-E2-01.
- **Bloco novo "SP: prédio, uniformes, câmeras e segurança" (antes da 4.8):** C1-C-01, C3-F04, C2-30, C1-B-11, C1-C-19 (sem a câmera de banheiro), C1-C-08, C5-E2-05, C5-E2-03, C5-PL-06, C1-C-05.
- **4.8/4.9:** C3-D14, C3-C01, C5-E2-03, C5-PL-06, C5-E2-06, C5-PL-03.
- **4.10 Gravação:** C1-C-02 (com a divergência 5 fiber × FB01–04 do Bitrix), C3-F07, C3-F02, C5-E2-08, C1-A-20.
- **4.11/4.12:** C5-ME-12, C1-C-03, C1-C-13, C3-F05, C2-09, C1-B-12, C3-F03, C5-E2-12, C3-D14, C3-D13.
- **4.13:** DD-42, C2-02, C6-D-10, C5-ME-13, C5-E1-20, C5-ME-08, C5-E1-22, C4 F07, C6-B-13, C5-E1-23, C1-B-07, C2-13.
- **4.14:** DD-43, C5-E1-01 e C5-PL-09 (adaptados: videochamada gravada da DD-43), C5-E1-02 (sem o teto de R$ 3.000), C5-E1-04, C5-E1-05, C4 F05, C3-F16, C2-14, C3-D09, C4 F03, C4 F04 (vale do dia 15), C1-B-07, C2-13, C5-ME-13, C2-24, C5-E1-24, C5-PL-04, C1-C-07, C5-PL-01, C5-PL-02, C1-A-03.
- **4.15:** DP — C5-CL-05, C5-ME-11, C6-D-11, C2-13, C1-A-10, C4 F04, C2-15, C5-PL-05, C1-A-27, C2-05, C5-E3-17; RH — C5-M-03, C1-D-05, C4 F07; TI — C1-B-06, C2-03, C6-A-13, C6-B-11, C5-E3-08, C5-M-05, C5-IF-10; Manutenção — C1-C-06, C1-B-16, C1-C-05, C5-PL-01; Limpeza — C1-C-15, C1-B-16, C5-E3-17, C5-PL-02; Marketing — C6-C-14, C6-B-09, C6-C-06, C1-B-08, C2-18, C1-D-02, C6-A-07, C5-GS-06; Importação — C1-B-13, C3-D15; Catálogo e Produtos (linha nova) — C5-GS-08; Diretoria — C1-B-02, C2-19; Notas — C1-B-11, C1-C-16, C6-C-11, C1-C-17, C1-A-24, C1-D-02.
- **5.1:** DD-43, C1-B-02, C2-19, C4 F04.
- **5.2:** DD-41, DD-46, C5-CL-01, C6-D-02, C6-A-03, C4 C04, C4 C15, C6-B-04, C5-E3-07, C5-E1-19, C4 C01, C5-CL-03, C4 C14, C2-19, C4 C02, C6-C-04, C2-20, C6-C-15, C2-06.
- **5.4/5.5:** DD-43, C5-E1-07, C5-E1-12, C5-ME-15, C5-M-01, C5-E1-11, C5-E2-02, C3-D09, C5-ME-20, C5-LG-04, C1-A-05, C3-D14.
- **5.6:** DD-43 (nova tarefa do Clarkson), C5-E1-05, C4 F04, C5-ME-13.
- **5.7:** C4 F04, C5-E3-05, C5-E3-17, C2-13, C1-B-06, C2-03, C5-E3-03, C5-PL-12, C6-B-11, C6-A-13, C5-E3-08, C4 F03, C5-M-05, C5-PL-05, C5-PL-01, C1-C-06, C1-B-16, C1-C-05, C1-C-15, C5-PL-02.
- **5.8:** passo 11 (DD-43 + comprovante pelo Compras); passo 17 (DD-48).
- **5.10:** C5-E2-04, C5-E3-09, C5-PL-08, DD-45, C5-E2-14, C5-E1-17, C5-E3-06, C5-PL-05, C5-E3-02, C5-PL-12, C5-E1-16, C5-E1-19, C6-B-11, C5-E3-04, C5-E1-23, C6-B-15, C2-27, C1-B-04, C1-B-10, C2-04, C1-A-21, C1-C-04.
- **5.11:** C5-E3-16, C5-E1-19, C2-10, C1-B-03, C1-A-13, C5-E2-13, C5-PL-07, C5-E1-11, C1-B-01, C2-16, C2-02 + DD-42 (tabela nova).
- **5.12:** C1-B-12, C1-A-22, C2-21.
- **5.13:** DD-43, C5-E1-02, C5-PL-09, C4 F05, C5-E1-04.

## 3. Não aplicados (e por quê)

| Achado | Motivo |
|---|---|
| C5-E1-03 (o Finance envia o comprovante ao fornecedor) | **Revogado pelo dono** (correção recebida nesta tarefa; DD-43 / REGRAS B2). Nas tarefas de Compras ficou "envia o comprovante ao fornecedor". |
| Teto de R$ 3.000 de C5-E1-02 / C5-PL-09 / FI-07 | Revogado (DD-43, REGRAS A8). O resto do achado (total da ordem, soma do dia, recusa com motivo) foi aplicado. |
| C3-F01: "na gravação externa vale o % da gravadora, se maior (LTP 15–20%)" | Contradiz a DD-44 (pedido da LTP recusado). Ficou só o resto do cadastro da gravadora. |
| C5-E3-07: parâmetros do motor (180 dias, pool frio, bloqueio 60 d, crédito 30 d, 250 por onda) | Contradizem a DD-41 (rodízio sem pool frio, teto 100/semana). Ficou só a ordem para ligar o rodízio; os parâmetros que restarem são pendência da Parte 10 (E10). |
| C4 C11: "DD novo (DD-40)" | O número DD-40 já existe com outro assunto. O 50/50 em férias/falta × plano-D39 virou "decisão pendente — ver Parte 10.2" sem número. |
| C1-C-19: câmera no acesso aos banheiros | Regra do brief: só como pendência jurídica na Parte 10 (outro editor). Na Parte 4 ficou só a frase "não entra como regra — pendência jurídica". |
| C1-C-10: perfis pessoais de funcionários de concorrentes | Proibido copiar (brief). Ficou a regra "não entram em sistema nenhum". |
| C6-B-09 / C6-C-06 / C6-C-LUX: testes de falha de segurança e leitura de pedidos de outros anunciantes no Freeshop; OSINT de pessoa | Risco jurídico; brief proíbe. Usado só o fato "a Promo anuncia no Freeshop". |
| C6-A-01: "duplicata confirmada é apagada de vez" | Contradiz a regra atual (nada se apaga); entrou só como divergência histórica. |
| C6-C-05 / C1-A-18: meta de 1.000 ligações/dia, "frete cortesia" | Só como divergência histórica (política de frete de 05/11/2026 prevalece). |
| C5-GS-12 (conteúdo do produto) | Destino real: dossiê/ficha do Gifts (R3), não Parte 4/5. |
| C5-CL-04 (ponte do ponto para o Bitrix, `gestao_time_promo`) | Destino: Parte 8.4 (outro editor). |
| C5-LG-11 (queda do WhatsApp sem ninguém notar) | Destino: ficha do Zapp e Parte 9.6 (outro editor). |
| C5-IF-02 (VPS de 1 nó, regra 17) | Destino: Parte 9.6 (outro editor). |
| C5-CL-01 (parte das cooperativas fora da hierarquia: Unimed, agro, bancos; Uniprime) | Destino: Parte 2.1 / ficha do Singu. Nas Partes 4/5 entrou só a parte de carteira. |

## 4. Para outros capítulos (anotar; não mexi)

- **Parte 3 (passos):** os textos aplicados aqui também têm destino em P-nn — C3-C12 e C5-E1-12, C5-E2-01, C5-E2-12, C5-E2-08 (§3.9); C6-D-10, C5-ME-08 (P36); C6-B-13, C5-ME-12, C6-C-04 (P44); C3-D13, C3-D14 (P37); C3-F11, C3-D03, C3-D12, C6-D-15 (P35); C5-M-01, C5-E1-06 (P22); C6-C-LUX e C6-D-LUX textos de P01/P02; C6-C-02 (P02).
- **Parte 3 / 6 — atenção:** o manual dizia "Lalamove V2 [CONSTRUÍDO] (exercitado com 50 pedidos de teste)". Pelo C5-LG-01, os 50 pedidos são dados de demonstração e nunca houve corrida real → corrigi para [CONSTRUÍDO, SEM TESTE] na 4.7; conferir a mesma frase em P26/P27 e na ficha do Lalamove.
- **Parte 6 (fichas):** C6-LUX texto 2 e C6-D-LUX (ficha do Lux); C6-D-11 (ficha do DP V3: espelho em papel × `ponto_espelhos_assinados`); C2-27 (ficha do Zapp); C2-16 (ficha do Task Gifts); C5-E3-04 (ficha do Fator X); C3-D05/C3-D06 (ficha do Lalamove).
- **Parte 2.1:** C6-LUX texto 3; C5-GS-06; C5-CT-02; C6-B-01 (base `prospeccao` da AtomicaBR como cópia fora do dono).
- **Parte 8:** C5-CL-04; C5-PL-03 (trocar "Conserto 1744 → Fast" por Estoki); C6-C-12.
- **Parte 9.6:** C5-LG-11; C5-IF-02.
- **Parte 10 (câmera de banheiro, C1-C-19):** pendência jurídica.

## 5. Pendentes novos escritos como "decisão pendente — ver Parte 10.2" (sem número; para o E10 numerar a partir de DD-52)

1. Meta do SDR e cota mensal das fontes pagas do Lux (4.1, 4.2).
2. Cotar concorrentes com nome e e-mail fictícios (4.1, C1-C-10).
3. Compras públicas/portais de compras como canal (4.1, C6-A-08).
4. Quem cuida do calendário de datas comemorativas e com que antecedência (4.2, C1-C-14).
5. 50/50 em férias e falta (regulamento 2025) × "a comissão não se divide" (plano-D39) (4.3, C4 C11/C6-C-01).
6. Premiação variável, PLR e enquadramento legal (4.3, 5.2, C2-20).
7. Gravado pelo próprio fornecedor como quinto caminho de produção (4.5, C5-CT-04).
8. Peso de cada medida na nota única do fornecedor (4.6, C5-CT-10).
9. Fornecedor entrega direto na gravadora: proibir ou permitir com fotos (4.6, C3-C12).
10. Total Express acima de 10 kg: cotar por volume ou contratar o Standard (4.7, C6-D-15).
11. Pesos da escolha de frete por envio (4.7, C3-F22).
12. Gratificação e limite de carga em ônibus/BlaBlaCar (4.7, C3-F11).
13. Saldo mínimo e gatilho de recarga das carteiras pré-pagas (4.7, C5-LG-03).
14. Quem autoriza o envio parcial: vendedor (ES-13) × Gestão Administrativa (4.12, C5-E2-12).
15. Videochamada antes das 24 h libera o pagamento? (recomendação: não) (4.14, REGRAS C3).
16. Ordens de manutenção no Finance (RN-32) × TPM do Fast (4.14, C5-PL-01).
17. Ordem de aprovação das férias (4.15, C5-CL-05).
18. Quem faz o Marketing hoje (4.15, C1-B-08/C2-18).
19. Criar a área de Importação própria (4.15, C1-B-13).
20. Estruturas previstas (Sucesso do Cliente, Feiras e Eventos, Licitações, Qualidade, plano de cargos; áreas comerciais em SP) (4.15, C1-B-11/C1-C-16).
21. Regime dos vendedores CLT → PJ (5.2, C6-C-15).
22. Valor de X por nível e tempo mínimo de casa na promoção (5.2, C2-06).
23. Prazos da v1.4 fora da régua (4 h do Executivo, 2 h da revisão do layout) (5.11, C1-A-13).

## 6. Pontos NÃO VERIFICADOS ou a conferir pelo dono

- Cargo do Clarkson: no Bitrix é "Assistente Administrativo"; a DD-43 o chama de analista financeiro. Mantive o nome e escrevi "analista financeiro na regra do dono".
- A DD-43 chama a Danila de "coordenadora financeira"; no Bitrix ela é "Diretora - Financeiro". Mantive os dois.
- Quem é o "diretor comercial" que homologa fornecedor novo: NÃO VERIFICADO (escrevi no Diretor Geral, com a ressalva).
- Se o Finance já restringe a aprovação acima de R$ 5.000 à Danila e até R$ 5.000 ao Clarkson: NÃO VERIFICADO (código não relido); marcado [PARCIAL] com base no que a 4.14 já dizia.
- Situações herdadas dos achados com NÃO VERIFICADO mantido: turnos de SP (C3-F07), horários de corte das transportadoras (C3-D12), DMARC/SPF hoje (C6-A-13), situação da empresa de SP (C1-C-17), Gestão de Goiás (C6-C-11), 2,5% de comissão hoje (C6-C-04), regras de disparo em massa (C6-A-07).

---

## MUDANCAS-E9 — Partes 2, 6 (fichas) e 7 (v1.2)

Editor: E9. Capítulos editados: `capitulos/02-FONTES-DA-VERDADE.md`, `capitulos/A-CATALOGO-DE-SISTEMAS.md`, `capitulos/B-MATRIZ-DE-INTEGRACOES.md`.
Nenhum outro capítulo foi tocado. Acesso a repositórios e bancos: só leitura.

## 1. Resumo

- Decisões DD-41..DD-47 aplicadas nas três partes, com a correção do dono de 06/12: o comprovante de pagamento ao fornecedor sai do **Compras (Supply) pelo Zapp**. O Finance paga e emite `pagamento.pago` com o comprovante ao Supply. C5-E1-03, C5-PL-10 e FI-15 ficam revogados.
- Achados COB-C1..C6 com destino Parte 2, 6 ou 7:
  - cerca de 207 inserções automáticas nas fichas;
  - mais 10 grupos de correções manuais nas fichas;
  - 21 grupos de complementos na Parte 2;
  - 22 grupos de complementos na Parte 7.
- Placar da malha de eventos recalculado: **45 eventos** = 1 [CONSTRUÍDO], 1 [CONSTRUÍDO, SEM TESTE], 14 [PARCIAL], 2 [DEFEITO] e 27 [A CONSTRUIR].
- Tabelas conferidas por script: todas as linhas têm o mesmo número de colunas do cabeçalho.
- Busca por segredos (padrões de chave e token) e pela marca [PLANEJADO]: nada encontrado.

## 2. Decisões DD-41..47 aplicadas

### Parte 2 (02-FONTES-DA-VERDADE.md)

**Tabela 2.1:**
- **Clientes:** status ativo / ex-cliente / prospect (DD-41); "Lux → Singu" (DD-46) [A CONSTRUIR].
- **Fornecedores:**
  - homologação pelo coordenador de compras ou pelo diretor comercial (DD-43);
  - chave PIX validada, histórico de trocas e gravação da videochamada no Singu, para sempre [A CONSTRUIR].
- **Comunicação:** avisos financeiros (DD-42); Zapp sem cópia editável (DD-47); SMS como decisão pendente.
- **Voz:** o registro vai ao Singu (DD-45).
- **Linha nova "Histórico de interações com o contato":**
  - dono: Singu, para sempre (DD-45);
  - `interactions` [PARCIAL];
  - fila do Zapp [DEFEITO].
- **E-mail:** recomendação Z-D7.

**Tabela 2.3:**
- **Lux:** a única saída é o Bitrix (`oracle-push-bitrix/index.ts:80`).
- **Zapp:** edita o Singu (`crm-integration-contract.ts:23-37`), contra a DD-47.
- **Finance:** a régua de cobrança não usa o Zapp; o SMS sai por 3 caminhos.
- Linha nova "Interações com o contato" (DD-45).

**2.4:**
- item 10: contexto na tela de quem atende (DD-47);
- item 11: interação não é cadastro, mas fica no Singu (DD-45).

**2.5:** identificador da interação (`source_system` + `external_id`) e da chave PIX validada.

**2.6, Onda 0:** ficha do fornecedor com chave PIX; `interactions` ampliada.

### Parte 6 (A-CATALOGO-DE-SISTEMAS.md)

**Zapp:**
- Papel (DD-47, DD-45, avisos da DD-42 e comprovante da DD-43).
- Fronteiras: `contacts` só como índice.
- Funcionalidades novas:
  - "Contexto do cliente": Singu [PARCIAL]; Champions [A CONSTRUIR]; aba `SalesViewTab.tsx:18-40` [DEFEITO];
  - "SMS" [A CONSTRUIR].
- Entradas e saídas:
  - Sai Singu [DEFEITO];
  - a edição contraria a DD-47;
  - Entra Champions;
  - Entra Finance/Supply.
- Top lacunas: 7 (expurgo desligado; DD-51), 8 e 9.

**Singu:**
- Papel (DD-41, 43, 45, 46, 47).
- Rodízio [PARCIAL] em relação à DD-41.
- Interações [PARCIAL].
- "Chave PIX" [A CONSTRUIR].
- Entradas e saídas:
  - Entra Lux;
  - Entra Hello/Fuxico;
  - Sai Finance (PIX);
  - Sai Zapp/Champions (carteira, consentimento).
- Top lacunas 10–12.

**Lux:**
- Papel reescrito (DD-46).
- Sai Singu [A CONSTRUIR], com a lista de campos (L04).
- Entra Singu, espelho #459 [CONSTRUÍDO, SEM TESTE] (L05).
- Divergência: `oracle-push-bitrix:80`.

**Hello:** Sai Singu com `interacao.registrada`, canal voz (`contact_interactions`).

**Fuxico:** Sai `interacao.registrada`, canal e-mail (Z-D7 pendente).

**Champions:**
- Sai Zapp, contexto (DD-47).
- SMS por Twilio (`send-multichannel-message/index.ts:14,74-102`).
- Lacuna 10.

**Finance:**
- Papel DD-43: paga e emite `pagamento.pago` com o comprovante ao Supply.
- Papel DD-42: gera os avisos e o Zapp entrega.
- PIX [A CONSTRUIR]: `asaas-proxy/index.ts:732-800` aceita qualquer chave.
- Alçada da DD-43 [PARCIAL]:
  - anti-autoaprovação em `20261130150000_fecha_autoaprovacao_solicitacoes_aprovacao.sql:201-278`;
  - amarração à coordenadora: NÃO VERIFICADO.
- "Avisos financeiros" [PARCIAL]: régua agendada em `20260822115000_agendar_regua_cobranca.sql`.
- **Correção de conteúdo:** "Sai Cliente, cobrança" passou a [CONSTRUÍDO, SEM TESTE]. A régua chama `whatsapp-ia-proativo` (`executar-regua-cobranca/index.ts:253-262`); a ficha antiga dizia que o envio não aparecia no código.

**Supply:**
- Papel DD-43: pede o pagamento; envia o comprovante pelo Zapp; homologação.
- Papel DD-44: +2%, vidro e porcelana +3%, também com gravação externa.
- "Comprovante de pagamento" [A CONSTRUIR].
- "Homologação" [PARCIAL].
- Entradas e saídas: Entra `pagamento.pago`; Sai Zapp, comprovante.

**Estoki:** `triagem.ok` liberando o saldo ao Finance agora cita a DD-43 e a DD-48 (pendente).

**Fast:** fronteira da gravação terceirizada com a DD-43, a DD-44 e a DD-50 (pendente).

**Gifts:** Entra Lux, produto raspado do site de fornecedor (DD-46; COB-C4 L03).

### Parte 7 (B-MATRIZ-DE-INTEGRACOES.md)

**§3, eventos alterados:**
- **2** `empresa.icp_captada` (DD-46);
- **3** `singu.contato.atualizado`/`singu.empresa.atualizada`;
- **16** `pagamento.solicitado`, com alçada e regras da DD-43;
- **17** `pagamento.pago`, com comprovante; o Supply envia pelo Zapp;
- **31**: entra o Zapp;
- **34** `zapp.mensagem.*`/`zapp.aceite.intencao`;
- **35** `interacao.registrada`: de [PARCIAL] para **[DEFEITO]**;
- **36**: Hello, canal voz;
- **37**: Fuxico, canal e-mail.

**§3, eventos novos:**
- **40** `singu.carteira.transferida` + avisos da DD-41;
- **41** `singu.consentimento.alterado`;
- **42** `champions.pedido.status`;
- **43** `champions.orcamento.status`/`cadencia.passo`/`credito.status`/`posvenda.nps`;
- **44** `fornecedor.chave_pix.trocada`/`validada`;
- **45** `aviso.financeiro.*` [PARCIAL].

**§1:**
- Finance → Supply, `pagamento.pago` com comprovante.
- Linhas novas:
  - Supply → Zapp, comprovante;
  - Singu → Finance, chave PIX;
  - Singu → Lux, espelho;
  - Champions → Zapp, contexto.
- Linhas atualizadas:
  - Finance → Zapp (DD-42);
  - Lux → Singu (DD-46);
  - Singu → Zapp: chave de serviço, sem filtro por carteira;
  - Zapp → Singu, interação [DEFEITO];
  - edição contra a DD-47.

**§5:** alvo DD-42 para o WhatsApp do Finance; DD-45 para o SMS do Singu.

**Placar:**
- atualizado em 3 lugares: Resumo item 8, "Em uma frase" de §3 e "Contagem" de §3;
- mudou em relação à v1.1: entraram os eventos 40–45, e o 35 passou a [DEFEITO].

## 3. Achados COB aplicados

### Parte 2

| ID | Onde entrou |
|---|---|
| C2-07 | 2.1, linha nova "Arquivos de trabalho" (Google Drive, sem dado mestre; Vault NÃO VERIFICADO) |
| C5-GS-06 | 2.1, linha nova "Datas comemorativas" (dono Gifts) + 2.3, linha nova (3 cópias) |
| C5-ME-06 | 2.1, linha nova "Vales e empréstimos a colaboradores" (dono: decisão pendente) |
| L04, F01 | 2.1 "Complementos": quem alimenta Clientes (Lux + captação interna P01-b) |
| C6-LUX, C6-A-LUX, C6-A-01 | 2.1 "Complementos": o Lux não é dono; o legado a levar ao Singu |
| C6-A-06 | 2.1 "Complementos": contato que chega pelo WhatsApp |
| C5-E1-08 | 2.1 "Complementos": tipo, canal e frete padrão do fornecedor |
| L03 | 2.1 "Complementos": fornecedor achado pelo Lux → Singu; produto → Gifts |
| C5-CT-10 | 2.1 "Complementos": nota do fornecedor medida em 3 lugares |
| C2-12, C10 | 2.1 "Complementos": cobertura e preferência de transportadora |
| C3-E-09, C5-CT-03 | 2.1 "Complementos": regra de compra do fornecedor no produto [PARCIAL] |
| C5-CT-02 | 2.1 "Complementos": unidade que fatura |
| C6-A-07, C6-LUX | 2.1 "Complementos": "PARE" vale para todos os sistemas |
| C1-C-17, C6-A-14 | 2.1 "Complementos": empresas do grupo (NÃO VERIFICADO) |
| C5-E3-08 | 2.3, linha nova "Pedido do titular" + 2.4 item 3 (15 dias, [A CONSTRUIR]) |
| C5-ME-05 | 2.3, complemento à linha "Regras de negócio dos painéis da VPS" |
| C6-A-04, C6-D-08 | 2.4, item 12 novo: quem vê o quê no Singu, com nota da diferença entre os dois achados |
| C5-ME-01 | 2.6, "Nada se apaga de vez" |
| C5-ME-17, C5-CL-08, C5-CL-07 | 2.6, regras de casamento da Onda 1, com a exceção de cooperativas |
| C5-CL-06 | 2.6, bancos antigos fora dos repositórios |
| C5-IF-03, C5-ME-07 | 2.6, banco "BrasilMarcas" só para relatórios |

### Parte 7

| ID | Onde entrou |
|---|---|
| C5-E1-26, C5-PL-08, C5-LG-08 | Como ler: regras gerais (fila e alarme de 30 min, trilha de auditoria, transportadora só por canal oficial) |
| C2-05 | §1: Visão → DP e Sentinela → DP (prova de advertência) [A CONSTRUIR] |
| C5-E1-23 | §1: Fator X (Lia) → Finance, consulta só leitura [A CONSTRUIR] |
| C5-LG-12 | §1: Zapp → Singu, LID [A CONSTRUIR] |
| C5-ME-07, C5-IF-03 | §1: sistemas donos → BrasilMarcas/Metabase [A CONSTRUIR] |
| L05 | §1: Singu → Lux, espelho (já aplicado com as DDs) |
| C3-C07 | §2.1, linhas XBZ, SPOT e Asia Import: limites diários |
| C3-D10 | §2.1, Melhor Envio e Rodonaves: histórico |
| C3-D08 | §2.1, Lalamove: desativação do aviso de status |
| C6-D-17 | §2.1, Resend: SPF/DKIM + nota no §5 |
| C6-D-09, C6-A-12 | §2.1, linha nova "SMS" + parágrafo de SMS (Comtele) no §5 |
| C2-25, C3-C15 | §2.1, linhas novas: Sintegra, IBGE, ERA Import / União-Pontual, Power BI, Elephant Drive |
| C5-LG-01 | §2.1 e §2.2, Lalamove: os 50 pedidos são demonstração → [CONSTRUÍDO, SEM TESTE] com corrida real |
| L02, L06 | §2.2, Lux: Apify fora do Lux; PhantomBuster e o risco do cookie |
| C3-C08 | §2.2, Supply: Asia Import e Só Marcas só catálogo; webservice SPOT |
| C5-LG-09 | §2.2, Loggi: Sudoeste (SSW) e Frenet [PARCIAL] fora do Loggi |
| C3-D04, C3-D11 | §2.2: nota "Observações sobre transportadoras" |
| C5-CL-11 | §4, `oracle-push-bitrix` → [CONSTRUÍDO], testado 19/19 e parado por decisão do dono |
| C5-CL-04 | §4, linha nova: ponto do banco antigo `gestao_time_promo` → Bitrix |
| L01 | §4, nota: pontes Lux → Bitrix a não construir (DD-46) |
| C5-E3-02 | §5, regra do dono completada (tipo da mensagem, devolução do motivo, Multiplix) |
| C2-01 | §5, mensagens-modelo por departamento (o comprovante sai do Compras) |

### Parte 6: correções e inserções feitas à mão

| ID | Onde entrou |
|---|---|
| C5-E3-01 | Mapa rápido, linha Zapp Web V3 ("linha paralela, a aposentar", DD-25); Situação real do Zapp; Top lacuna 6 substituída |
| C5-CL-11 | Lux, Entradas e saídas "Sai Bitrix24": [CONSTRUÍDO], testado 19/19 e parado por decisão do dono; destino Singu [A CONSTRUIR] |
| C5-LG-01 | Mapa rápido, linha Lalamove + Entradas e saídas do Lalamove: demonstração, não corrida real |
| L04 | Lux, "Sai Singu V2": lista de campos |
| C2-26 | Bitrix24: divergência histórica ("plataforma central" 2024–25) |
| C5-E3-13 | Bitrix24, "O que ainda não tem substituto" item 3: tarefas de robô viram etapas do Finance e do Lalamove |
| C5-E3-10 | Bitrix24, tabela de destinos: "desativar e arquivar, nada é apagado" |
| C5-IF-01, C5-M-04 | Como ler: onde roda cada coisa (GitHub/Vercel/Supabase; VPS só infraestrutura e legado; repositório `atomica-swarm-infra`) |
| C5-IF-06 | Como ler: bancos antigos que não devem ser usados |
| C2-07, C2-28 | Seção nova "Ferramentas antigas e de escritório" antes da §9: Google Workspace e quem herda cada ferramenta antiga |

### Parte 6: inserções automáticas por ficha

Feitas pelo script, a partir dos mapas. Cada linha traz "(fonte: … COB-Cx ID)".

Regras de colocação:
- **Ficha completa:** a linha entra na seção indicada pelo achado.
- **Ficha curta:** entra como "Complemento (v1.2, ID)".

| Ficha | Nº | Onde entrou (IDs) |
|---|---|---|
| Promo Gifts V4 | 34 | Top lacunas: C1-A-25, C3-E-08, C3-C07, C5-GS-05 · Funcionalidades: C1-C-11, C3-E-06, C3-E-11, C3-E-01, C3-E-02, C3-E-09, C3-E-10, C6-D-08 (só a parte do Gifts), C5-E1-11, C5-GS-02, C5-GS-07, C5-GS-06, C5-GS-10, C5-GS-12, C5-GS-13, C5-CT-06, C5-ME-02, C5-ME-01, C5-CT-07, C5-ME-03, C5-CT-11, C5-ME-04 · Divergências: C1-B-14, C3-E-09, C3-E-04, C6-D-16, C5-GS-03, C5-GS-04, C5-GS-11, C5-CT-01, C5-CT-08, C5-CT-09 |
| Singu V2 | 22 | Funcionalidades: C09 + F02, C6-A-01, C6-A-04, C3-F18, C6-C-03, C6-D-02, C6-B-07, C5-CL-07, C5-CL-08, C5-ME-17 · Top lacunas: C10, C2-12, S02, C6-LUX (item 5), C6-A-LUX (item 3), C6-A-02, C6-A-09, C6-C-02, C6-B-04, C5-M-02 · Fronteiras: C1-A-26 (parte LGPD) · Divergências: C6-A-01, C6-LUX (item 5), C6-C-01, C5-CL-02 · Situação real: C6-D-LUX (só a parte do Singu) |
| Promo Lux V2 | 22 | Divergências: L01, C6-A-10, C6-LUX (item 8) · Top lacunas: L01, L06, C6-LUX (item 7), C6-A-LUX (item 5), C6-A-08, C6-A-13, C5-M-02 · Situação real: L02, C6-LUX (item 5), C6-LUX (3), C6-A-LUX (b), C6-C-LUX (só a cronologia) · Fronteiras: L02, L03, C6-LUX (3), C6-A-LUX (c) · Funcionalidades: C6-LUX (3), C6-A-LUX (b), C6-LUX (3), C6-A-LUX (item 2), C6-A-09, C6-LUX (item 4), C6-B-06, C6-C-16, C6-D-LUX (só o painel Gmaps) · Entradas e saídas: C6-LUX (3) · Quem usa: C6-LUX (item 6) |
| Zapp Web V2 | 21 | Top lacunas: C2-01, Z02, C6-A-06, C6-A-12, C5-E3-03, C5-PL-12, C5-LG-11, C5-LG-14, C5-IF-04 · Divergências: C2-27, C3-F21, C5-E3-02, C5-E3-03, C5-PL-12, C5-LG-10, C5-IF-08 · Situação real: Z01, Z03 · Funcionalidades: C6-A-07, C6-B-11 (parte do Zapp), C5-E3-02, C5-PL-12, C5-E3-03, C5-PL-12, C5-E1-16, C5-E3-04, C5-PL-12 |
| Promo Supply V2 | 14 | Funcionalidades: C2-23, C3-F16, C3-F17, C5-M-01 · Top lacunas: C1-D-04, C3-F01, C3-C02, C3-C04, C3-C05, C3-C07, C6-C-13, C5-ME-15 · Divergências: C3-C08 · Entradas e saídas: C3-E-06 |
| Loggi Flow V2 | 16 | Top lacunas: C2-12, C6-D-15, C5-LG-05, C5-ME-20, C5-LG-06, C5-ME-15 · Funcionalidades: C3-F11, C3-D01, C3-D03, C3-D09, C5-E2-02 · Divergências: C3-F22, C6-A-14 · Situação real: C6-D-15, C5-LG-01 · Entradas e saídas: C5-E2-02 · Fronteiras: C5-LG-08 |
| Promo Finance V2 | 9 | Top lacunas: C2-24 + F10, F03, C6-D-10, C5-CL-10, C5-CL-06 · Funcionalidades: F11, C5-PL-04, C5-E1-24 · Divergências: C6-C-09 · Entradas e saídas: C5-E1-23 |
| Departamento Pessoal V3 | 16 | Funcionalidades: C2-05, C2-15, C6-D-12, C6-B-13, C6-B-11 (parte de identidade e acesso), C5-PL-05, C5-E3-06, C5-CL-05, C5-ME-11 · Top lacunas: C2-06, C2-04, C5-CL-04 · Divergências: C6-D-11 · Fronteiras: C6-D-11 · Entradas e saídas: C6-D-11, C5-PL-05, C5-E1-17, C5-E1-17, C5-E3-06 · Situação real: C6-C-15 |
| Visão V2 | 5 | Top lacunas: C1-C-19, C5-PL-08, C5-LG-17 · Entradas e saídas: C2-05 · Funcionalidades: C2-30 |
| Sentinela V2 | 2 | Entradas e saídas: C2-05 · Top lacunas: C5-PL-08 |
| Task Gifts V2 | 4 | Funcionalidades: C1-B-01, C1-B-10 · Divergências: C2-16 · Top lacunas: C1-B-09 + C2-20 |
| Multiplixe V2 | 2 | Divergências: M01 · Funcionalidades: C14 |
| Fator X V2 | 7 | Top lacunas: X01, X02, F11 · Funcionalidades: C5-E3-04, C5-E1-23, C5-PL-12, C5-E3-04 · Fronteiras: C5-E3-04, C5-E1-23, C5-PL-12 · Divergências: C5-IF-07 |
| Fuxico V2 | 1 | Top lacunas: C6-A-13 |
| Fast Gravações V2 | 7 | Top lacunas: C3-F06, C3-F05 · Funcionalidades: C3-F08, C3-F17 · Divergências: C5-PL-01 · Entradas e saídas: C5-PL-01, C5-E1-24, C5-PL-01 |
| Estoki V2 | 2 | Funcionalidades: C3-F04 · Top lacunas: C3-F05 |
| Lalamove V2 | 11 | Funcionalidades: C3-D05, C3-F14, C3-D09, C6-D-18, C5-E2-02, C5-LG-02 · Top lacunas: C3-C06, C3-D08, C3-D07, C5-LG-03 · Divergências: C3-D06 |
| Promo Champions V2.1 | 2 | Funcionalidades: C6-C-04 · Entradas e saídas: C6-C-04 |
| Promo Design V2 | 2 | Top lacunas: C6-C-08, C6-B-10 · Situação real: C6-C-07 |
| Painel Financeiro da VPS | 3 | Complemento (ficha curta): C6-D-10, C5-LG-15, C5-IF-03, C5-CL-06 |
| Hello V3 | 1 | Funcionalidades: C5-E3-06 |
| Brindes Sicoob V2 | 1 | Entradas e saídas: C5-GS-13 |
| Match | 1 | Funcionalidades: C5-ME-23 |
| outro (Zapp Web V3) | 1 | Complemento (ficha curta): C5-LG-15, C5-IF-03 |
| Evolution API Stack | 1 | Complemento (ficha curta): C5-LG-15 |

## 4. Não aplicados

**Decididos por E9:**

| ID | Motivo |
|---|---|
| C5-E1-03, C5-PL-10 (FI-15: "Finance envia o comprovante") | Revogados pela correção do dono de 06/12: o Compras envia pelo Zapp. Só divergência histórica |
| C5-E1-02, C5-PL-09 (teto ou faixa de R$ 3.000) | Contradizem a DD-43 (sem teto; alçada de R$ 5.000). Só divergência histórica |
| C3-F01 (parte "15–20% na gravação externa") | Contradiz a DD-44 (pedido da LTP recusado); RN-13 na gravadora externa = DD-50 |
| C1-C-19 (câmera no acesso aos banheiros) | Por regra do brief, vai para a Parte 10, com outro editor |
| C1-C-10 (perfis de funcionários de concorrentes) | Dado pessoal; não migrar |

**Fila dos mapas** (cada achado foi lido e classificado; o motivo vem do mapa):

| ID | Motivo |
|---|---|
| C1-A-01 a C1-A-24, C1-A-27 a C1-A-29 | Vão só para Partes 1, 3, 4 e 5 (rotinas, passos P, §4.x, §5.x) |
| C1-A-26 (parte das APIs XBZ, Spot, Asia, Só Marcas) | Já está na Parte 7 §2.1 (linhas XBZ, Stricker/SPOT, Asia Import, Só Marcas); a parte de LGPD foi para a ficha do Singu |
| C1-B-02 a C1-B-08, C1-B-11 a C1-B-13, C1-B-15, C1-B-16 | Vão só para Partes 4 e 5 (rotinas, conduta, organograma, importação, manutenção) |
| C1-C-01 a C1-C-10, C1-C-12 a C1-C-16, C1-C-18, C1-C-20 | Vão só para Partes 1, 4 e 5 (mapa físico, máquinas, postos, conduta, embalagem, marketing) |
| C1-C-19 (câmera no acesso aos banheiros) | Ignorado por regra: vai para a Parte 10 por outro editor |
| C1-C-10 (perfis de funcionários de concorrentes, nº 007 e 011) | Dado pessoal; não migrar |
| C1-D-01 | Vai só para o anexo de cobertura (áudio não transcrito) |
| C1-D-02, C1-D-03 | Vão só para §4.15/LGPD e P32 |
| C1-D-05 | Sugestão de mercado (material de terceiros), não regra do dono; vai só para §4.15 |
| C2-02 | Vai para a Parte 5.11; o desenho "Finance gera, Zapp entrega" já está na DD-42 |
| C2-03, C2-08 a C2-11, C2-13, C2-14, C2-17 a C2-19, C2-21, C2-22, C2-29, C2-31, C2-32 | Vão só para Partes 1, 3, 4, 5, 9, 10 ou glossário |
| C2-04 (parte das linhas da 5.10) | Vai para a Parte 5.10; só o "regulamento interno no DP V3" entrou na ficha |
| C2-28 (voz pelo Zapp/WaVoip) | Ajustado à DD-03/DD-45: VoIP vai ao Hello V3; só a ligação de WhatsApp fica no Zapp |
| C01–C06, C08, C12, C13, C15, C17 (COB-C4) | Vão só para Partes 3, 4, 5 e glossário |
| C11 (COB-C4) | Vai para Partes 3, 4 e 10; o vocabulário ativo / ex-cliente / prospect e as 20 protegidas já estão na DD-41; a proposta "DD-40" do achado não é a numeração vigente |
| S01 (COB-C4) | Vai para 4.2, 4.3, P02, P03 e glossário; já coberto pela DD-41 (a ficha do Singu já tem as decisões) |
| F04–F08, F12 (COB-C4) | Vão só para P16, P23, P40, P44, 4.13, 4.14 e 5.13 (F07: a ficha do Finance já lista as fontes) |
| P01p, P02p, T01 (COB-C4) | Vão para P31–P36 ou são só referência/confirmação, sem texto novo |
| L02 (texto da regra LGPD no P01) | A parte do P01 vai para a Parte 3; na ficha do Lux entrou como fronteira |
| C3-F01 (parte "na gravação externa vale o % da gravadora, 15–20%") | Contradiz DD-44 (compra +2%/+3% também com gravação externa; pedido da LTP recusado) — só divergência histórica; RN-13 na gravadora externa = DD-50 (pendente) |
| C3-F02, C3-F03, C3-F07, C3-F12, C3-F19 | Vão só para Parte 3/4/5 (P32–P34, P35–P41, turnos, FICHA-TECNICA-DESIGN-FAST/FICHAS-POR-TECNICA) |
| C3-F09, C3-F13 | Sem achado (registro) |
| C3-F10 | Vai para Parte 4.6/P32b (matriz de gravadoras); não cita ficha |
| C3-F15 | RN-21/P23 e Parte 10; exceção RD Bonés = DD-49 (pendente) |
| C3-F20 | Só Parte 10 (aviso de regras do monorepo abandonado) |
| C3-C01, C3-C03, C3-C09, C3-C10, C3-C11, C3-C13, C3-C14 | Vão só para Parte 3/4 (P07, P21–P29, P43, §3.9, §3.10) |
| C3-C12 | Decisão do dono em §3.9/Parte 3 (fornecedor direto na gravadora externa) — não cita Parte 2/6/7 |
| C3 "Observações sem achado" (validade da tabela SPOT, Direct Data, Produtos-Bitrix24, segredos) | Sem destino no manual; segredos não se copiam |
| C3-D02, C3-D12, C3-D13, C3-D14, C3-D15 | Vão só para Parte 3/4/10 (P35–P37, DD-30, 3.9, 4.12, 4.15) |
| C3-E-03 | Vai para Parte 3 (3.10, P07, P31–P33) |
| C3-E-05 | P07/V5-13 e decisão do dono (Só Marcas × margem 2×) — Parte 3/10 |
| C3-E-07 | Vai para o anexo FICHAS-POR-TECNICA (L01) |
| C3-E-12 | Segurança/TI (segredos em arquivos do servidor); não é Parte 2/6/7 |
| C6-LUX blocos (1), (2), (5) | Vão para Parte 3 (P01, P02) e Parte 4.1/5.2 |
| C6-A-03 | Vai para P01/P02, 4.1 e P21; as 4 chaves de duplicidade já entraram na linha Singu (C6-LUX) |
| C6-A-05 | P02 e Parte 10 (pool livre substituído pela RN-03) |
| C6-A-11 | Fase 0 (indicadores) e Parte 9 |
| C6-A-15 | Nada a colar (divergência histórica já no dossiê Singu) |
| Índice C6: B-01, B-02, B-03, B-04, B-05, B-06, B-07, B-09, B-10, B-11, B-12, B-13, B-14, B-15 | Texto completo no Anexo B — fora desta fatia (temas A-xx relacionados já mapeados acima) |
| Índice C6: C-01, C-02, C-03, C-04, C-05, C-06, C-07, C-08, C-09, C-10, C-11, C-12, C-13, C-14, C-15, C-16 | Texto completo no Anexo C — fora desta fatia |
| Índice C6: D-02, D-03, D-08, D-09, D-10, D-11, D-12, D-15, D-16, D-17, D-18 | Texto completo no Anexo D — fora desta fatia (D-11 ponto do DP V3 e D-09 SMS com três provedores vão para Parte 6/7 por quem cobre o Anexo D) |
| C6-B-LUX | Coberto pelo C6-LUX consolidado (fontes, dados, saída única no Singu, LGPD, texto para Parte 2.1 e ficha do Lux); nada específico de B que não esteja lá |
| C6-C-LUX (fora a cronologia) | Terceira base `prospeccao`, feiras, Freeshop, riscos (cookie, LeadContact fora da Chrome Web Store) e "fonte de captação" já no C6-LUX consolidado; o resto vai para Parte 3/9/10 |
| C6-D-LUX (fora o 46% do Singu e o painel Gmaps) | Cascata grátis→pago, departamentos-alvo, limites do LinkedIn/LeadContact, linha Gupy/PNCP/CAGED da ficha do Lux, divergência Omkar × `gosom` e "Lux Intelligence"/"CNPJ Cache": já no C6-LUX consolidado |
| C6-B-01 | Vai para P01/P02 e 4.1; a base `prospeccao` (AtomicaBR) já está no texto da Parte 2.1 do C6-LUX |
| C6-B-02 | Só P02 e 4.1 (regra provisória de divisão das listas) |
| C6-B-03 | Só P02 e 4.3 (carteira no Bitrix em 18/11/2026) |
| C6-B-05 | Só P01/P03 e 4.1; feiras já no C6-LUX |
| C6-B-08 | Teto de gasto e LGPD da captação já no C6-LUX consolidado (ficha do Lux) |
| C6-B-09 | Só Parte 4.15 (Marketing) e P04/P05 |
| C6-B-12 | Só P17 |
| C6-B-14 | P45; decisão pendente do dono (presentes a clientes), sem estado de sistema |
| C6-B-15 | Só P05 e 5.10 |
| C6-B-11 (parte 5.10 e auditoria de e-mail pelo Financeiro) | Regra de cargo (Parte 5.10), sem sistema dono |
| C6-C-01 (texto para Parte 10) | O texto vai para a Parte 10; na ficha do Singu entra só a divergência histórica de uma linha |
| C6-C-02 ("usuário estacionamento") | Regra de P02/RN-03, sem texto novo para a ficha |
| C6-C-05 | Só P03 e 4.2 (roteiro e meta do SDR de 2024) |
| C6-C-06 | Só P02, 4.2 e 4.15 (Freeshop/Google como canal); já no C6-LUX |
| C6-C-10 | Só Parte 9/10 (planos de 2023 e mai/2025) |
| C6-C-11 | P31/P33 e organograma; pergunta ao dono |
| C6-C-12 | Só Parte 8 (fluxos e RPA do Bitrix) |
| C6-C-14 | Parte 4.15; "o Fuxico não envia campanha" já está nas fronteiras da ficha do Fuxico ("Não envia e-mail") |
| C6-D-03 | Duplicado de C6-A-01/C6-A-02 (cooperativas: hierarquia, fonte única, padrão de nome, campos de enriquecimento), coberto pelo mapa do anexo A |
| C6-D-08 (parte Parte 2.1) | Duplicado de C6-A-04 (matriz de quem vê o quê, Parte 2.4). Diferença a registrar por quem aplicar o A-04: D-08 diz "fornecedores e transportadoras liberados" (para todos); A-04 diz "só os liberados por Compras/Logística" |
| C6-D-09 (texto para Parte 10) e cuidado da Comtele | A decisão vai para a Parte 10.2; o cuidado "rotas 'listar' que criam registros" é do C6-A-12 |
| C6-D-15 ("Levai Logística") | Duplicado de C6-A-14 (NÃO VERIFICADO; Parte 2.1 "Empresas do grupo" / ficha do Loggi) |
| C6-D-19 | Confirmação sem texto novo (Talk X, Multiplix, catálogo do Supply, taxonomia, rodízio, preferências do dono) |
| C5-E1-02 | Contradiz DD-43 (teto R$ 3.000 do FI-07 revogado; sem teto; alçada R$ 5.000 analista / acima coordenadora financeira). Só divergência histórica, já registrada na DD-43. |
| C5-E1-03, C5-PL-10 | Contradizem DD-43 (correção 06/12: Compras envia o comprovante pelo Zapp; Finance paga e emite `pagamento.pago` ao Supply; FI-15 revogado). Só divergência histórica. |
| C5-PL-09 | Parte PIX já está na DD-43 e na 2.1 Fornecedores; a parte da alçada ("valor da faixa a decidir, R$ 3.000 × R$ 5.000") contradiz DD-43. Destino era só 5.13/P23. |
| C5-E1-01 | Vai só para Parte 3/4/5; antifraude PIX já coberto pela DD-43 e pela 2.1 Fornecedores. |
| C5-E1-04, -05, -06, -07, -09, -10, -12, -13, -14, -15, -18, -19, -20, -21, -22 | Vão só para Parte 3/4/5/10. |
| C5-E1-16 | Parte da ficha Zapp juntada com C5-E3-03/PL-12; o resto vai para Parte 3/5. |
| C5-E1-24 | Duplicado de C5-PL-04 (aplicado junto na ficha do Finance e na entrada do Fast). |
| C5-E1-25 | Vai para Parte 3/8-B/10. |
| C5-M-03 | Vai para Parte 4.15/10.2 (DD-09). |
| C5-M-05 | Vai para Parte 5.7/organograma (nome e cargo pelo Bitrix ao vivo). |
| C5-M-06 | Vai para Parte 8-B (herança n8n → Gifts). |
| C5-E2-01 | Vai para Parte 3.9/4; os eventos `pedido.cancelado`/`pedido.alterado` já estão na Parte 7 §3 (linha 33). |
| C5-E2-03, -04, -05, -06, -08, -09, -10, -11, -12, -13, -14, -15, -16 | Vão só para Parte 3/4/5/9. |
| C5-E2-07 | Vai para Parte 8.2 (conserto 1744 → Estoki); o achado não cita a Parte 6 (afeta as fichas Fast/Estoki — decisão pendente, ver C5-PL-03). |
| C5-E3-05, -09, -16, -17, -19 | Vão só para Parte 4/5/9. |
| C5-E3-07 | Vai para P02/4.2/10.2; carteira e rodízio já definidos na DD-41 (rodízio do Singu [PARCIAL]). |
| C5-E3-11, C5-E3-12 | Vão para Parte 8-B (variáveis e credenciais do n8n). |
| C5-E3-14 | Vai para Parte 8.4. |
| C5-E3-15 | Vai para DD-08/Parte 9; o painel de saúde das integrações entrou pela C5-E1-26 na Parte 7. |
| C5-E3-18 | Vai para Parte 10.2 (nova pendência). |
| C5-PL-02 | Vai para Parte 5.7/8 (insumos internos no Finance; Estoki só produto de cliente). Patrimônio já está na 2.1. |
| C5-PL-03 | Vai para Parte 3/8 (conserto no Estoki); não cita a Parte 6. |
| C5-PL-06, C5-PL-07, C5-PL-11, C5-PL-13 | Vão só para Parte 3/5. |
| C5-PL-14 | Nota para a Parte 10.3. |
| C5-GS-01 | Vai para P07/10.2 (markup: decisão pendente). |
| C5-GS-08 | Vai para Parte 4/5/10. |
| C5-GS-09 | Vai para Parte 8.2. |
| C5-GS-14 | Vai para 9.6 (segredos; nenhum valor copiado). |
| C5-GS-15 | Vai para Parte 3.10/P07. |
| (Parte H5) | Fora da faixa pedida: H5 está nas linhas 1039-1233 do COB-C5.md; a fatia 1234-2469 começa em H6. |
| C5-CT-04 | Vai só para Parte 3 (P20/P22/P24), 4.5/4.6 e 10.2 (quinto caminho, maquete do fornecedor). |
| C5-CT-05 | Vai só para Parte 3 (P07, P19, P21, P24). |
| C5-CT-12 | Vai só para Parte 9.6 (segredos no Acervo). |
| C5-CL-01 | Vai para Parte 3/4/5/glossário/10; DD-41 já cobre (status, 20 protegidas, 90/60/30/15, teto 100, [PARCIAL]). |
| C5-CL-03 | Vai só para Parte 4.2/5.2 (SDR × Closer, primeiro ativador). |
| C5-CL-09 | Vai só para o glossário. |
| C5-LG-04 | Vai só para Parte 3 (P34/P35/P41) e 9.6. |
| C5-LG-07 | Vai só para Parte 3 (P37/P38/P41) e 8-B. |
| C5-LG-13 | Vai só para DD-14/9.6; além disso a limpeza de 730 dias já está desligada (DD-45). |
| C5-LG-16 | Vai só para Parte 8-B (n8n). |
| C5-LG-18 | Vai só para Parte 9.6 (segredos). |
| C5-IF-02 | Vai só para Parte 9.6 (risco da VPS, regra 17). |
| C5-IF-05 | Vai só para Parte 9.6 / anexo de cobertura (KB do Lovable). |
| C5-IF-09 | Vai só para Parte 9.6 (segredos). |
| C5-IF-10 | Parte 4.15/5.7; nome de pessoa; prevalece o Bitrix ao vivo. |
| C5-ME-02 | Duplicado de C5-CT-06 (juntado na ficha do Gifts). |
| C5-ME-04 | Duplicado de C5-CT-11 (juntado na ficha do Gifts). |
| C5-ME-08 | Vai para P36/Parte 4/Parte 1; NFS-e já entra pela C5-CL-10 na ficha do Finance. |
| C5-ME-09 | Vai só para Parte 1.1. |
| C5-ME-10 | Vai só para o anexo de cobertura (cautela com a cidade da sede). |
| C5-ME-12 | Vai só para P44 e Parte 4 (hora extra sobre comissão, diaristas). |
| C5-ME-13 | Vai só para Parte 4 (Controladoria), P36, P41. |
| C5-ME-14 | Vai só para P17 (reforça RN-24). |
| C5-ME-16 | Vai só para P08. |
| C5-ME-18 | Vai só para P21–P22 e Parte 4 Compras. |
| C5-ME-19 | Vai só para P22. |
| C5-ME-20 | Duplicado de C5-LG-05 (juntado na ficha do Loggi). |
| C5-ME-21 | Vai só para Parte 10 (pendências). |
| C5-ME-22 | Vai só para o glossário. |
| C5-ME-24 | Vai só para P01–P03 e Parte 4. |
| C5-ME-25 | Vai só para Parte 9 (risco da assinatura do Lovable). |


## 5. Para outros editores (não editei: fora dos meus arquivos)

1. **`capitulos/09-ESTADO-REAL-E-PLANO.md:26`** ainda diz "Malha de eventos (Parte 7 §3), 39 eventos: … 1 [DEFEITO] …". Trocar por: 45 eventos = 1 [CONSTRUÍDO], 1 [CONSTRUÍDO, SEM TESTE], 14 [PARCIAL], 2 [DEFEITO] (4 e 35) e 27 [A CONSTRUIR].
2. **Parte 10.2:** pendências novas escritas como "decisão pendente — ver Parte 10.2", que precisam de linha lá. Agora há 37 menções nos meus capítulos (6 na Parte 2, 28 na Parte 6, 3 na Parte 7).

   Parte 2 e Parte 7:
   - provedor único de SMS (C6-D-09, C6-A-12);
   - contato da carteira de outro vendedor (C6-A-06);
   - subtipo do papel "fornecedor" (L03);
   - peso de cada medida na nota do fornecedor (C5-CT-10);
   - dono do registro de vales e empréstimos, Finance × DP (C5-ME-06);
   - quem libera fornecedor e transportadora para o vendedor (C6-A-04 × C6-D-08).

   Fichas:
   - se o admin vê as buscas do Lux de todos (C5-CL-11);
   - canal de compras públicas (C6-A-08);
   - consulta "esta empresa já tem dono?" (C6-C-02, C6-B-04);
   - critérios do ICP (C6-B-06, C6-C-16);
   - os demais itens marcados nas fichas: C1-B-09, C2-06, C2-16, C2-20, C2-27, C3-F06, C3-F11, C5-CL-05, C5-CT-01, C5-CT-11, C5-E3-03, C5-GS-11, C5-LG-03, C5-LG-11, C5-LG-15, C5-LG-17, C5-ME-04, C5-ME-11, C5-PL-01, C5-PL-12, C6-C-09, C6-C-15.

   Também ficam para a Parte 10: as do anexo do Zapp (Z-D1..Z-D10, com destaque para Z-D5, guarda das interações, e Z-D7, e-mail Zapp × Fuxico) e as já numeradas DD-48 a DD-51.
3. **Parte 10 (jurídico):** câmera no acesso aos banheiros (C1-C-19), com outro editor.
4. Os achados com destino Parte 3/4/5/8/9/glossário ficaram na fila dos mapas (seção 4) para os editores dessas partes.

## 6. Como foi feito

- Backups dos três capítulos antes da edição, no scratchpad da sessão.
- Os achados COB foram distribuídos em 5 mapas por subagentes de leitura (só leitura dos COB). Mapas: `/tmp/claude-1000/s/781601068797/scratchpad/map-1.md` a `map-5.md`.
- Inserção nas fichas por script, com log em `/tmp/claude-1000/s/781601068797/scratchpad/log-auto.txt`. As substituições manuais exigiram ocorrência única (`assert count==1`).
- A lista de "Não aplicados" dos mapas é saída de subagente: os motivos não foram reconferidos um a um no COB.
- Validação final:
  - todas as tabelas dos três capítulos com o mesmo número de colunas por linha;
  - marcas fora das 5 válidas: nenhuma;
  - padrões de segredo: nenhum.

---

## MUDANÇAS — E10 (v1.2, 06/12/2026)

Arquivos editados (só estes): `capitulos/10-DECISOES-E-GLOSSARIO.md`, `capitulos/00-CAPA-E-VISAO-GERAL.md`, `capitulos/08-BITRIX24-DE-PARA.md`, `capitulos/08b-N8N-AUTOMACOES.md`, `capitulos/anexo-COBERTURA-DAS-FONTES.md`.

## 1. Aplicado

### Parte 10
- **10.1:** DD-41 a DD-47 como decididas (mensagem do dono, 06/12/2026).
  - DD-41 com [PARCIAL] (rodízio do Singu sem as regras e sem SDR; C5-E3-07, C5-CL-01) e o regulamento de 2025 como complemento (C4-C11).
  - DD-43 escrita com a **correção do dono**: o Compras (Supply) envia o comprovante, uma vez, pelo Zapp; o Finance paga e avisa "pago". FI-15/SU-28 e C5-E1-03 entram como **revogados**. Estado no código: `asaas-proxy/index.ts:732-800` → [A CONSTRUIR]; `approval_rules` do Supply → [PARCIAL]; Singu sem tabela de chave PIX → [A CONSTRUIR].
  - DD-45 supera a DD-14; DD-47 aponta Z-D1 (resolvida), Z-D2 (= DD-51) e Z-D3..Z-D10 (= DD-70..DD-77).
- **10.2:** DD-48 a DD-51 (texto do brief) e DD-52 a DD-87, agrupadas em 5 temas, todas com recomendação:
  - Carteira, vendas e preço: DD-52 (C5-E3-07, C5-CL-01, C6-C-03, C4-S01), DD-53 (C4-C11), DD-54 (C6-C-15), DD-55 (C6-C-04, C4-C02, C2-20, C1-B-09), DD-56 (C5-GS-01, C3-E-05), DD-57 (C5-E1-25, C5-E3-11, C2-08, C1-A-18), DD-58 (C5-ME-21), DD-59 (C1-A-14), DD-60 (C5-CT-11), DD-61 (C5-E1-15).
  - Operação, compras e finanças: DD-62 (C3-C12), DD-63 (C5-E2-12), DD-64 (C5-PL-01), DD-65 (C2-10, C1-A-01), DD-66 (C1-A-06), DD-67 (C5-ME-06), DD-68 (C5-E3-18), DD-69 (C3-F06).
  - Zapp: DD-70 a DD-77 (Z-D3 a Z-D10; DD-75 junta C6-D-09; DD-71 junta C5-ME-21), DD-78 (C5-LG-15, C5-E3-03), DD-79 (C5-ME-21), DD-80 (C4-M01).
  - Pessoas e jurídico: DD-81 (C1-A-21, C1-B-04, C1-C-04), DD-82 (C5-LG-17), DD-83 (C1-C-19, câmera nos banheiros, só como pendência jurídica, sem detalhe).
  - Prazos, fiscal e estrutura: DD-84 (C1-A-11, C1-A-13), DD-85 (C1-C-14), DD-86 (C3-D13), DD-87 (C1-B-11, C2-32).
  - Complementos em linhas existentes: DD-09 (C5-M-03, agente de pré-entrevista), DD-23 (C5-CL-10, Bling só pelo dono; troca de segredos → anexo §9.3), DD-32 (→ DD-55), DD-13 (→ DD-66). DD-14 saiu da 10.2.
- **10.3:** DD-29 aponta a DD-48.
  - Nova **10.3.1 Resolvidos**: LTP × 2% (DD-44; C3-F01), alçada R$ 3.000 (DD-43; C5-E1-02), comprovante (FI-15/SU-28/C5-E1-03 revogados), "carteira inativa" (DD-41), DD-14 → DD-45 com Z-D1 decidida, C5-LG-13, C5-IF-04 e C5-E3-10.
  - Nova **10.3.2 Divergências históricas**: C6-C-01/C6-A-05/C4-C11/C5-CL-02, C4-C08, C5-E1-13, C6-C-09, C3-F15, C5-PL-14, C5-E2-07/C5-PL-03, C5-PL-02, C5-PL-01, C6-C-10/C6-LUX, C1-A-18, C5-GS-03, C3-F20, C2-26.
- **10.4:** plano-D59 (Google Vault, 5 anos, todos os usuários; C2-07) detalhado dentro do bloco de auditoria.
- **Glossário:** linhas revistas "Carteira / rodízio", "ICP", "SDR / Closer" e "Lead / LDR", com o vocabulário da DD-41.
  - Linhas novas: IPC; Ativo / Ex-cliente / Prospect (com S01: `INATIVO` = ex-cliente, `NAO_ATIVADO` = prospect); Empresa protegida; Inteligência Comercial; BDR; Gatekeeper; Confederação / Central / Singular / PAC; Grupo econômico; Situação na Receita (C4-C05, C5-CL-09).
  - Também novas: Videochamada de validação; Faturamento mensal; os termos de operação da C2-17, com "a confirmar" onde a fonte não dá o significado; Banco de horas, DQP e Controlar; Pink e Cérebro, AtomicaBR e Zap Webb (C5-ME-22).
  - OCF já existia; conferida e mantida.

### Capa (00)
- A versão passa a 1.2. Entram as 6 linhas de "o que mudou" e os 2 anexos novos na lista: `anexos/ZAPP-CONTEXTO-CHAMPIONS-SINGU.md` e `anexos/REGRAS-PAGAMENTO-FORNECEDOR.md`.
- Três avisos de "CONFLITO NAS DECISÕES DO DONO" já resolvidos (e-mail, DD-35; transportadoras, DD-36) foram trocados pelo texto resolvido, citando DD-45 e DD-46.

### Parte 08
- **8.2:**
  - Linha de e-mail: Fuxico (DD-03/DD-35) no lugar de "Zapp e-mail".
  - Prêmios (C6-C-04): Champions apura, DP paga, DD-55.
  - Contas a Pagar: Finance paga e avisa "pago".
  - Linha nova dos **robôs 1746 e 3096** (comprovante enviado 2 vezes) → **Supply envia uma vez, pelo Zapp** (correção do dono).
  - Linhas novas: SPA 1752 → Finance (C5-PL-13; REGRAS B7); **Conserto 1744 → Estoki** (C5-E2-07, C5-PL-03); catálogo do CRM → Gifts (C5-GS-09); ferramentas antigas (C2-28; a voz foi para o Hello pela DD-18, e não para o Zapp/WaVoip como dizia o achado).
- **8.3:** nota de histórico (C2-26, C6-C-12).
- **8.4:**
  - Fuxico → registro no Singu e Champions (o plano-D8 foi superado).
  - Linha nova da ponte do ponto, `gestao_time_promo` (C5-CL-04, NÃO VERIFICADO se ainda roda).
  - Ordem segura de desligamento com os passos 5–6 (C5-E3-14) e "apagar = desativar/arquivar" (C5-E3-10).
- **Fim do capítulo:** regra do dono para integração bancária, em que só o Abner (TI) tem acesso à produção e às senhas (C4-F03).

### Parte 08-B
- **Linha P23:** o Finance paga e avisa "pago"; o comprovante sai pelo Supply, uma vez, pelo Zapp.
- **Fluxo `[1] Financeiro - recebe ordem`:** o texto foi corrigido para ficar coerente.
- **`Proposta Comercial PDF`:** vai para o Gifts, com a figura de reserva (C5-M-06); os textos fixos viraram divergência histórica.
- **Linhas novas:**
  - avisos de gestão (C5-LG-16, ligados à DD-42, NÃO VERIFICADO se ainda ativos);
  - premiações (C6-C-04).
- **Regra para a migração, itens 6 a 9:**
  - 6: variáveis do n8n (C5-E3-11, DD-57);
  - 7: a carga não copia a desativação automática de SKU (C5-CT-08);
  - 8: limites diários das APIs SPOT/XBZ (C3-C07);
  - 9: avisos de frete (C5-LG-07).
- **Alertas de segurança, itens 4 a 7:** C5-E3-12, mais a referência à regra bancária (C4-F03).

### Anexo de cobertura
- **§1:** linha nova com o resumo das coberturas da v1.2.
- **§4.3, §5.2, §5.6 e §8:** as lacunas aparecem como lidas na v1.2.
- **§5.3:**
  - Aquarella corrigida: é conta auxiliar da Promo, não outra empresa (C6 parte A);
  - Ti02: 13 projetos, todos vazios.
- **§9 novo:**
  - 9.1: números por fatia, de C1 a C6 (a)–(e);
  - 9.2: o que ainda ficou de fora (.wav, mídia/zips, ~20 projetos Ti01, planos 01/03/04 e itens cortados de E01–E17, base de conhecimento do Lovable C5-IF-05), com a cautela C5-ME-10 sobre a cidade da sede;
  - 9.3: segredos, só por caminho (C2-31, C3 partes C/D e C3-E-12, C4 §1.3, C5 inclusive C5-LG-18, C6 partes A/B/C/D), como pendência de troca para o dono.

## 2. Não aplicado e por quê

- **C2-07 (plano-D59) não entrou na 10.1 como "decidida".** O README dos planos (`claude-planos-00-README.md:256`) diz "D42–D60 propostas, com recomendação". Por isso ficou na 10.4, como proposta.
- **Totais do servidor no §4.2 (2.018 / 518 / 26%) não foram recalculados.** Cada COB contou com critério próprio: C1 e C2 incluem material de terceiros e duplicatas, e há sobreposição com o que já tinha sido citado. O §9.1 diz que os totais não se somam.
- **Achados com "Onde entra" em capítulos de outros editores** ficam só registrados aqui, sem edição:
  - P02/P03 (rodízio e carteira);
  - P07 (frete, markup);
  - P16 (3 consultas de crédito, C5-PL-13);
  - P23/P41 (texto de pagamento);
  - P29/P33;
  - P36 (Bling);
  - P38 (avisos de frete, C5-LG-07);
  - P40 (C6-C-09);
  - Parte 4/5 (rotinas, organograma, régua de prazos de C1-B-01);
  - fichas da Parte 6 (Singu, Gifts R4, Zapp, Fuxico, Multiplixe, DP).

  A Parte 10 numera as decisões para que eles citem.
- **C3-F11 (valores para BlaBlaCar e ônibus), C3-E-05 (Só Marcas) e demais "decisões do dono" dos COB que já estão em P/fichas de outros editores:** C3-E-05 entrou na DD-56. C3-F11 não foi numerada: os protocolos de transporte são da Parte 3/5 (outro editor). Se o coordenador quiser, ela vira a DD-88.
- **Cópias de trabalho com segredos em pastas de validação** não foram citadas no anexo do manual, porque são pastas de rascunho e não fontes. Ficam aqui como pendência do coordenador:
  - `validacao/srv/C4/quarentena-segredos/`;
  - `validacao/srv/H7/BANCO DE DADOS - SUPABASE - EMPRESAS__CREDENCIAIS_ESTADO_CRM.md.txt`;
  - `validacao/srv/H2`, `H5` e `H7`;
  - `validacao/c5-partes/h3work` e `h10work`.

  A regra do dono proíbe apagar. Mover para fora da pasta que será publicada.

## 3. Para o coordenador

1. **Copiar `validacao/REGRAS-PAGAMENTO-FORNECEDOR.md` para `anexos/REGRAS-PAGAMENTO-FORNECEDOR.md`**, porque a capa, a DD-43 e a 8.2 já apontam para lá. Fazer o mesmo com `capitulos/anexo-ZAPP-CONTEXTO-CHAMPIONS-SINGU.md` → `anexos/ZAPP-CONTEXTO-CHAMPIONS-SINGU.md`.
2. **Corrigir a seção B2 de `REGRAS-PAGAMENTO-FORNECEDOR.md`.** Hoje ela diz que o Finance envia o comprovante. Pela correção do dono, quem envia é o **Supply, uma vez, pelo Zapp**, e o Finance paga e avisa "pago". O E10 não editou esse arquivo, porque não é dele.
3. **Ligações entre capítulos:**
   - a linha 8.2 do Conserto agora aponta o Estoki (P29), e a 10.3.2 registra a troca; quem cuida de P29/P31–P33 deve conferir;
   - a DD-41 cita "10.3.2", e a DD-23 cita "anexo Cobertura das Fontes, §9.3".
4. **Conflitos que ficam abertos e dependem do dono:**
   - a DD-74 (Z-D7, e-mail no Zapp × Fuxico) choca com DD-03/DD-35/DD-45; a recomendação segue a DD-03;
   - a DD-75 (SMS) tem custo de provedor e precisa do OK.
