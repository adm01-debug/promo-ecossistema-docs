# MUDANÇAS — Editor E3 (Parte 5 e Parte 10 + Glossário), versão 1.1

Arquivos editados:
- `~/projetos/_tmp/claude/manual/capitulos/05-COLABORADORES.md`
- `~/projetos/_tmp/claude/manual/capitulos/10-DECISOES-E-GLOSSARIO.md`

Fontes conferidas por mim (somente leitura):
- Bitrix ao vivo: `validacao/bx/users_0.json`, `users_50.json`, `users_100.json` e `dept.json`. São 58 contas ativas; li só o nome, o cargo e o departamento.
- Regras do dono: `claude-planos-00-README.md`, linhas 74–113 (§4 e §4.2) e 224–333 (§7, §7.1 e §7.3).
- Servidor: `validacao/srv/txt/002_00 - Prazos de Tarefas.xlsx.txt` e `024_Pipeline - Expedição - Saída.xlsx.txt`.
- Código:
  - `Promo_Design_V2/src/features/service-orders/pages/ServiceOrder.tsx:760-778` e `docs/pendencias/PND-10-webhooks-erp.md`;
  - grep em `Promo_Supply_V2/src` e `supabase`: nenhum campo de "vendidas × a comprar" nem de percentual.
- Acervo:
  - `conversas/claude/Joaquim995/2026-10/2026-10-26_vendedora-com-vendas-forjadas_8c9694d7.md:1589`;
  - `conversas/claude/Ti01/2025-12/2025-12-02_automacoes-e-processos-para-bitrix24-na-promo-brindes_4ac7e703.md:1910` e linha 2015.

## Parte 5 — 05-COLABORADORES.md

| # | Trecho antes → depois | Origem |
|---|---|---|
| 1 | Abertura: só "Zapp Web V2 (regra do dono)" → acrescenta que o Zapp se ajusta ao departamento e que o perfil vem do cargo no DP V3 (RN-30) | V5 (RN-30) |
| 2 | Fontes e nota "retratos nov/2026, mar/2026, set/2024, NÃO VERIFICADO" → fonte = Bitrix ao vivo de 06/12/2026 (só nome e cargo) + README do dono. A regra passa a ser "cargo previsto, sem titular hoje" | V3 L-03, L-04, L-05 |
| 3 | 5.1 Diretor: "Painel de diretoria não existe" → "[A CONSTRUIR] (DD-08)". Acrescentados o aval da homologação provisória (RN-22) e os alertas da régua | regra 1 do brief; V5-23 |
| 4 | 5.1 Diretora Financeira: "Danila / aprovação de pagamentos (quórum)" → "Danila Silva (Diretora - Financeiro)". A aprovação passa a ser feita por 1 pessoa que não seja quem lançou, nas 3 faixas; a diretora aprova o prazo fora do padrão (RN-10) | V3 I-10; V2-OP-07; V5-05 |
| 5 | 5.2: nova nota "HOJE: SDR e Inteligência sem ninguém ativo; a prospecção é feita por Gabriel (Tecnologia e Gestão)" | V3 L-04 |
| 6 | 5.2 LDR: "Emy (2023)… envio ao Singu" → "cargo previsto, sem titular hoje". O envio ao Singu fica [A CONSTRUIR] (a saída do Lux hoje é o Bitrix). Acrescentada a RN-27 | V3 L-04; V1 A-17; V5 (RN-27) |
| 7 | 5.2 SDR: "Róger, Guilherme (2024)" → "cargo previsto, sem titular hoje". O SDR só prospecta inativos e ICP e recebe comissão 1 vez, na 1ª compra | V3 L-04; V5 (RN-03) |
| 8 | 5.2 Closer: lista de 2024 (com Letícia) → os 8 Executivos de Vendas ativos. Acrescentadas as regras RN-03, RN-04, RN-12, RN-18, RN-24 e RN-02, o número próprio (plano-D7) e o pedido de NF e boleto no pós-venda | V3 L-03; V5-02, V5-07, V5-19; V6 A-01 |
| 9 | 5.2 "Coordenador de Vendas — Vanessa (2024)" → "Coordenador(a) Comercial (gestor comercial)", sem titular no Bitrix, com DD-33. A linha passa a ter as regras RN-06, RN-20, RN-19, RN-04, RN-10, RN-24, plano-D39, RN-26, RN-28 e RN-27. Desconto no Gifts: só os papéis supervisor, gerente ou admin aprovam | V5 (V5-19, V5-18, V5-21); V1 D-06 |
| 10 | 5.2: nova nota "Metas e rotina do Closer (desenho do dono)", com o aviso de que a meta diverge entre as fontes (R$ 400 mil × R$ 300 mil) | V6 A-05; V5-34 |
| 11 | 5.3: nomes padronizados — Heloisa Santos, Camile Araújo e Matheus Santos. O Arte-finalista fica "cargo previsto, sem titular hoje". Acrescentados o SLA de 8 h (RN-16) e as rodadas sem limite (RN-23) | V3 I-10, L-05; V5-22 |
| 12 | 5.3 Fechamento: "tiragem +2%" → regra do dono de 06/12/2026. Lisa: qtd vendida + qtd liberada pela triagem. Fabricada: +2% na O.S. Marca [PARCIAL] (campos digitados à mão em `ServiceOrder.tsx:760-778`). A ordem dos fechamentos é de Compras. O destino da O.S. aponta para o conflito DD-11 | regra nova do dono 06/12; V5-26; V2-OP-03 |
| 13 | 5.4 Coord. Compras: "Vanessa e Thaina (mar/2026); Amanda Lima" → "Amanda Lima (Coordenação - Compras)". A peça piloto passa a ser "só quando o cliente pede". Ela decide troca, devolução ou conserto (conversa de 02/12/2025) e prioriza as filas. Acrescentados a OCF (RN-34) e a plano-D53 (proposta) | V3 L-05; V5-03, V5-10, V5-26 |
| 14 | 5.4 Comprador: "Engel; Ana Júlia (2024)" → Engel Oliveira. O Supply mostra vendidas × a comprar (+2% e +3% em vidro e porcelana), [A CONSTRUIR]. Acrescentados cotação em 8 h, "pede, não paga" (plano-D1) e sinal ≤ 50% com saldo após a triagem (RN-21; DD-29) | regra nova do dono 06/12; V5-04, V5-22; V6 A-15 |
| 15 | 5.4 Logística: Andressa Galvão + Marcus Vinicius. Acrescentados a data-limite de despacho e "o Loggi decide, o Lalamove executa" (plano-D2) | V3 L-05; V6 A-12; V5-01 |
| 16 | 5.4 "Assistente de Compras-Logística — Danyelle" → "Analista de Logística — Tiago". Danyelle Paiva hoje é Executiva de Vendas | V3 L-05 |
| 17 | 5.5: todos os nomes trocados pelos do Bitrix ao vivo. Entrada: Gabriel Souza. Ajudante: Joabe Soares. Triagem: Thais Oliveira. Estoque: Sandra Costa. Gravação: Deive Silva e técnicos. Manuseio: Ana Maria e os 10 embaladores. Saída: Wesley. Especialista de CQ: "cargo previsto, sem titular hoje" | V3 L-05, 4.4 |
| 18 | 5.5: a Entrada conta volumes sem abrir e bipa (RN-33); a Triagem reprovada abre OCF e a decisão é de Compras; aceite e foto nas transferências (RN-35); perdas acima de 2% → o gravador repõe (RN-13); peça piloto só se o cliente pediu (RN-12) | V5-30, V5-10, V5-20, V5-03 |
| 19 | 5.5 Saída: "NF autorizada" → "documento fiscal de saída conforme o modo fiscal". Acrescentados o presente do comprador, a Mini DANFE e a foto da coleta | README:102; V6 A-10 |
| 20 | 5.6 Crédito: Larissa Silva (Analista Financeiro). Acrescentadas a regra RN-07..RN-09 e o SLA de 2 h. Situação **[PARCIAL]**: 160 análises de teste, nenhuma decisão devolvida | V5-06; V2-OP-01 |
| 21 | 5.6 Faturamento: "Clarkson Gabriel; Andriele (2024)" → "Clarkson Gabriel (Assistente Administrativo) e Larissa Silva". Acrescentados o modo fiscal (plano-D16 × RN-18, DD-27), RN-10, plano-D17 e o pedido de NF de venda feito pelo Closer depois da entrega | V3 L-05; V5-05, V5-14, V5-16; V6 A-01 |
| 22 | 5.6 Cobrança: "—" → Larissa Silva. Acrescentados RN-09 e "o atraso não mexe na comissão" (RN-02) | V5-06, V5-02 |
| 23 | 5.6 Contas a Pagar: "Larissa Silva; Náudia (2023)" → Larissa Silva, com chefe Danila Silva. Acrescentados a visão separada de Compras, a alçada com 1 aprovador diferente e o saldo só após a triagem e sem OCF | V6 A-15; V2-OP-07; V5-04 |
| 24 | 5.6 Controladoria: "Danila" → "Danila Silva". Acrescentado o patrimônio (RN-32) | V3 I-10; V5 (RN-32) |
| 25 | 5.7: DP, RH, Manutenção e Limpeza ficam "cargo previsto, sem titular hoje". TI → Abner Pereira (+ Murilo). Nova linha "Prospecção de Empresas — Gabriel". Gestão de Processos fica "sem cargo com esse nome". Acrescentados RN-15, plano-D26, RN-31, RN-29 e RN-28 | V3 L-04, L-05; V5-31, V5-43 |
| 26 | 5.8 dia-exemplo, reescrito pelas regras do dono: "D+n" → "Dia n"; lead e número próprio (RN-06, plano-D7); desconto de 15% (RN-04); SLAs (RN-16); validade de 7 dias e follow-up (RN-05, plano-D3); crédito de cliente novo com 50% + 50% e sem "3 parcelas" (RN-07, RN-10); formalização só pelo e-mail corporativo (RN-24) | V5-02, V5-04, V5-05, V5-06, V5-07, V5-18, V5-22; V3 E-01 |
| 27 | 5.8, continuação: provisão da comissão na formalização (RN-02, RN-25); sinal pago antes da produção; data-limite da Logística; quantidades pela regra de 06/12 (510 canetas e O.S. do boné com +2%); Compras pede e o Finance paga em visão separada | V5-02; V6 A-12, A-15; regra nova do dono |
| 28 | 5.8, final: peça piloto só no boné (RN-12); saldo da confecção após a triagem (RN-21, DD-29); OCF; comissão firme no Dia 18; NF de simples remessa na saída; NF de venda e boleto depois da entrega, pedidos pelo Closer (plano-D16, V6 A-01); comissão na folha do DP e percentuais pendentes (DD-32). O passo 20 antigo ("comissão liberada quando a venda está paga") foi removido | V5-02, V5-03, V5-04, V5-10; V6 A-01, A-10 |
| 29 | Nota final: "funcionam de ponta a ponta só os passos 6–7 e a ida ao Supply" → crédito [PARCIAL] (exercitado em teste) e envio ao Supply [PARCIAL] (pausa do plano-D12: NÃO VERIFICADO se já foi feita) | regra 1 do brief; V2-OP-01 |
| 30 | Nova 5.9 "Equipe ativa no Bitrix (resumo)": 58 contas, 8 robôs/genéricas, **2 contas de Ex-Colaboradores ainda ativas** (Leandro, Vitoria), terceirizado e departamentos vazios | V3 4.3/4.4, L-05 |
| 31 | Nova 5.10 "Regras que valem para todos os cargos": RN-28, RN-29, RN-30, RN-31, RN-33 e RN-35 | V5 (pedido do coordenador) |
| 32 | Nova 5.11 "Régua de prazos": RN-16, plano-D3/BizProc 4852, RN-05, RN-20, RN-19, plano-D39, plano-D53 (proposta), RN-35, a régua de tarefas "prestes a vencer → risco iminente" e RN-17 | V6 A-13, B-03; V5-22 |
| 33 | Nova 5.12 "Presente do comprador": quem escolhe e os 5 passos da Expedição; [A CONSTRUIR] | V6 A-10; V5-32 |
| 34 | Nova 5.13 "Compras pede, Financeiro paga": plano-D1, as duas visões separadas (SPA 1436 × 1424), a alçada, a solicitação de alteração de valor e o aceite só pelo e-mail corporativo | V6 A-15; V2-OP-07; V5-12; V5-07 |

## Parte 10 — 10-DECISOES-E-GLOSSARIO.md

| # | Trecho antes → depois | Origem |
|---|---|---|
| 1 | "D-01…D-24" → "DD-01…DD-24", **com o mesmo número** (pedido do coordenador). As novas começam em DD-25. Nova nota "Como ler os códigos" (DD / plano-D / RN, com as datas) | V3 E-01; brief, regra 2 |
| 2 | 10.1 ganhou a coluna "Fonte e data", com README:linha para cada decisão | V5-01 |
| 3 | DD-02: "plano D13" → plano-D9 + doc 13 + exceção plano-D31 (os títulos em aberto migram) | V3 E-01; V5-44 |
| 4 | DD-03: acrescentado que ela substitui o plano-D34 (transportadoras) e o plano-D8/FU-01 (e-mail). O Loggi fica só com os dados de API | V3 C-04; V5-45 |
| 5 | DD-05 → plano-D21; DD-06 → plano-D6 ("até haver filial operando"); DD-01 → README:74–90 | V3 E-01 |
| 6 | D-10 (pendente) → **DD-10 decidida** (plano-D1, 25/11), com remissão à 5.13 | V5-01 |
| 7 | D-12 (pendente) → **DD-12 decidida** (plano-D2): o Loggi decide e o Lalamove executa. O critério "Grande SP" é marcado como recomendação da engenharia; o limite segue pendente (DD-13) | V5-01 |
| 8 | D-16 (pendente) → **DD-16 decidida** (plano-D25, plano-D26, RN-31), incluindo o My Place | V5-01, V5-43 |
| 9 | D-17 (pendente) → **DD-17 decidida** (plano-D18): 3 empresas no Finance. Os nomes "Brasil Marcas, João Batista, Joaquim Ataides" foram trocados por "razão social conforme o cadastro do Finance (NÃO VERIFICADO)" | V5-01, V5-42 |
| 10 | D-18 (pendente) → **DD-18 decidida** (plano-D8): Hello = telefonia, Zapp = WhatsApp; no e-mail vale a DD-03 | V5-01, V5-45 |
| 11 | D-20 (pendente, "volta?") → **DD-20 decidida** (RN-24 + modelo de out/2026). Inclui a pendência da cláusula da proposta | V5-01, V5-07 |
| 12 | D-21 (pendente, "liberada quando o título é pago") → **DD-21 decidida** (RN-02 = plano-D10, RN-01, RN-25). Registrado que a recomendação da versão 1.0 estava errada, com o **alerta** da lição da fraude (conversa de 26/10, linha 1589) | V5-01, V5-02 |
| 13 | D-22 (pendente) → **DD-22 decidida** (RN-08 e a tabela §4.2) | V5-01 |
| 14 | Nova **DD-25 decidida**: o Zapp V2 é o definitivo (plano-D20). Responde à pendência "D-26" sugerida na V3 L-08 | V3 L-08 |
| 15 | Nova **DD-34 decidida**: quantidades de compra e da O.S. (regra do dono, 06/12/2026). Supply [A CONSTRUIR]; Design [PARCIAL] | regra nova do dono (brief) |
| 16 | Pendentes que ficaram: DD-08, DD-09, DD-13, DD-14 (agora cita o plano-D35: nada é apagado), DD-15 (refinada com DD-03 e plano-D21), DD-19, DD-23 e DD-24 (cita o plano-D9). Novas: **DD-32** (percentuais de comissão, plano-D41) e **DD-33** (gestor = coordenador comercial? quem ocupa?) | V5-01, V5-17 |
| 17 | D-11 (pendente) → **DD-11 na 10.3** (conflito): arquitetura de 25/11 × PND-10 do Design (só o Fast). Recomendação: ambos, conforme o destino | V2-OP-03 |
| 18 | Nova seção **10.3 Conflitos nas decisões do dono**: DD-11 (destino da O.S.), DD-26 (venda à ordem × plano-D19), DD-27 (plano-D16 × RN-18), DD-28 (50% × 30% de entrada) | V2-OP-03; V5-14; V6 A-02; V5-06 |
| 19 | 10.3, continuação: DD-29 (saldo do fabricado: RN-21 × Bitrix 2.0 × 2024), DD-30 ("NF de transporte 1/4": validar com o contador), DD-31 (comissão RN-02 × lição da fraude, com 3 travas), DD-35 (e-mail: plano-D8 × DD-03, resolvido a favor da DD-03 com aviso) e DD-36 (transportadoras: plano-D34 × DD-03, idem). Cada uma tem recomendação | V2-OP-08; V5-04; V6 A-11; V5-02; V3 C-04; coordenador |
| 20 | Nova **10.4 Propostas herdadas** (plano-D42 a plano-D60, com recomendação, e Q1–Q82) | V5-17 |
| 21 | Glossário, verbete "[REAL]/[PARCIAL]/[PLANEJADO]/[QUEBRADA]" → legenda das 5 marcas, com o critério "nenhum sistema em produção" | V3 M-01; brief, regra 1 |
| 22 | Glossário, verbetes corrigidos: Tiragem (+2%/+3%, DD-34), Peça piloto (RN-12), Carteira/rodízio (RN-03 + RN-06), SDR/Closer (RN-03) e "NF de remessa/faturamento", que virou "NF de simples remessa" (NF de venda) | regra nova do dono; V5-03, V5-19, V5-14 |
| 23 | Glossário, verbetes novos: Modo fiscal, Provisão de comissão, Homologação provisória, OCF, OCI, VOL-, Custodiante, DD/plano-D/RN e "Dia 1, Dia 2" | pedido do coordenador; V3 E-01 |
| 24 | Glossário, termos novos de V3 L-09: Lead/LDR, Webhook, Ponte, n8n, Evolution, Bling, DANFE/Mini DANFE, CIF/FOB, AQL, TPM, RFM, CBO, RLS e Dossiê | V3 L-09 |

## Mapa de numeração (para os outros editores)

- **DD-01 a DD-24:** mesmo número das D-01 a D-24 da versão 1.0.
- **Novas decisões:**

| Número | Assunto | Situação |
|---|---|---|
| DD-25 | Zapp V2 definitivo | decidida |
| DD-26 | venda à ordem | conflito |
| DD-27 | modo fiscal | conflito |
| DD-28 | sinal 50% × 30% | conflito |
| DD-29 | saldo do fabricado | conflito |
| DD-30 | NF de transporte 1/4 | conflito |
| DD-31 | comissão × fraude | conflito/alerta |
| DD-32 | % de comissão | pendente |
| DD-33 | gestor/coordenador comercial | pendente |
| DD-34 | quantidades +2%/+3% | decidida, 06/12 |
| DD-35 | e-mail Fuxico | resolvido a favor da DD-03 |
| DD-36 | transportadoras no Singu | resolvido a favor da DD-03 |

- **A V3 sugeria "D-25 transportadoras" e "D-26 Zapp V3".** Não usei essas duas sugestões: as transportadoras viraram DD-36 e o Zapp virou DD-25. Quem citar "DD-25" querendo dizer transportadoras precisa trocar para DD-36.

## Achados NÃO aplicados (e por quê)

- **Pertencem à Parte 4 (`04-DEPARTAMENTOS.md`):**
  - V3 4.3, a tabela Bitrix × taxonomia;
  - V3 L-04, na 4.1/4.2;
  - V3 S-02, a diretriz "5 times";
  - V5-25, o ritual diário de alinhamento;
  - V5-41, que fala de 24 grupos;
  - V5-24, os critérios de homologação;
  - V5-46, as regras do Lalamove;
  - V6 A-11, a logística multimodal;
  - V6 B-10, os funis de coleta.
- **Pertencem à Parte 3 (`03-JORNADA-DO-PEDIDO.md`):**
  - V5-09, o modelo de compra;
  - V5-11, a política de frete (precisa da confirmação do dono antes de virar DD);
  - V5-13, a margem mínima de 2×;
  - V5-16, o pedido incompleto;
  - V5-21, cancelamento, reentrega e defeito;
  - V5-27 e V5-28, as regras de Artes e o preço de gravação;
  - V5-29, o romaneio da gravadora;
  - V5-33, os tipos de pedido;
  - V5-35, a amostra;
  - V5-36, a aprovação de frete;
  - V5-37, as regras de atendimento do Zapp;
  - V5-38, o dado sensível (religião);
  - V5-39 e V5-40;
  - V6 A-04, a distribuição do lead.
- **V3 G-05** (levar o Glossário para logo depois da Legenda) e **V3 E-07** (o "Como ler"): é decisão de montagem do manual, para o coordenador e a Parte 0.
- **V5-08** (os painéis legados da VPS como fonte de regras): pertence às Partes 2, 4 e 6.
- **V6 A-16** (segurança do Bitrix): pertence à Parte 9 (9.6).
- **V6 A-20** (cronologia do projeto Bitrix): pertence à Parte 8.
- **V3 L-08** (Visão × Sentinela e o destino do Singu V1): não achei decisão nem fonte do dono. Não criei pendência sem prova; fica para a Parte 6 ou para o coordenador.
- **V5-17** (as Q de maior peso, uma a uma): incluí só o ponteiro para Q1–Q82 na 10.4, para não copiar 82 perguntas.
- **V5-34** (valores de remuneração e prêmios): eles vieram da equipe, não do dono. Na Parte 5 entrou só o aviso de que as metas divergem.
