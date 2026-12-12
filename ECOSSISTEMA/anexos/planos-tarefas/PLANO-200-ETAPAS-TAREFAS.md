# Plano de 200 etapas — Tarefas: trazer os processos do Bitrix24 para dentro de cada sistema

Data: 12/12/2026 · Motor de referência: promo-tarefas 0.15.1 · Base: relatório Bitrix24 por sistema, 33 fichas de sistema, 348 rotinas, 31 regras evento→tarefa.

Cada etapa traz: o que muda, quadro e colunas (com o status do motor), regras (gatilho → tarefa, responsável por cargo, prazo em horas úteis, como conclui), rotina/departamento, o que substitui no Bitrix, dependências, critério de pronto e evidência (arquivo:linhas).

Estado: 114 a construir · 74 parciais (já há peça no código) · 12 dependem de decisão do dono.

## Índice dos blocos

| Bloco | Etapas | Nº | Tema |
|---|---|---|---|
| A | 38 | 1–38 | Fundacao do motor promo-tarefas (o que todo sistema vai precisar antes de receber os processos do Bitrix) |
| B1 | 23 | 39–61 | Comercial e cadastro: Singu V2, Promo Champions V2.1, Sales Machine V1 e Promo Lux V2 |
| B2 | 15 | 62–76 | Orcamento e arte: Promo Gifts V4 e Promo Design V2 |
| B3 | 23 | 77–99 | Compras e producao: Promo Supply V2 e Fast Gravacoes V2 |
| B4 | 21 | 100–120 | Armazem e transporte: Estoki V2, Loggi Flow V2 e Lalamove V2 |
| B5 | 15 | 121–135 | Dinheiro e fiscal: Promo Finance V2 e Tributus |
| B6 | 12 | 136–147 | Pessoas: Departamento Pessoal V3, Match, People Hub V2 e My Place V2 |
| B7 | 7 | 148–154 | Canais e assistentes: Zapp Web V2, Hello V3, Fator X V2, Fuxico V2 e Multiplixe V2 |
| B8 | 9 | 155–163 | Sites, portais, apoio e rotina da diretoria: Brindes Sicoob V2, Promo Brindes V1/Premium, Brindes Web V1, Sentinela V2, Visao V2, Promo Hub, Cerebro, hermes-promo, Ideias e Diretoria |
| C | 12 | 164–175 | Task Gifts: pontuacao das tarefas |
| D | 16 | 176–191 | n8n e desligamento do Bitrix por departamento |
| E | 9 | 192–200 | Governanca e observabilidade das tarefas |

## Decisões pendentes do dono

- **41. Montar o quadro de homologação de fornecedor, transportadora e motorista depois da decisão do dono** (Singu V2 ou Promo Supply V2 / Loggi Flow V2 (destino pendente)) — Fornecedor ou transportadora nova só recebe cotação, ordem e pagamento depois de homologado, regra que o Bitrix nunca exigiu; o checklist obrigatório do motor já cobre a checagem. Porém a documentação se contradiz sobre onde isso mora: 2212/1632 e 1806/826 (Singu x Supply) e Validação | Transporte 1810 (Singu x Loggi). Esta etapa não inventa o destino: fica parada até o dono decidir; a recomendaçã
- **63. Criar a tarefa 'Montar orcamento' com prazo por prioridade, disparada na abertura do orcamento no Gifts** (Promo Gifts V4) — Todo pedido de orcamento aberto no Gifts vira a tarefa 'Montar orcamento {n}' na fila do time Comercial, com prazo para sair da fila: 4 h uteis se ALTA, 24 h se MEDIA ou sem prioridade, 48 h se BAIXA. Isso substitui o BizProc 4852 do Bitrix, que tinha o prazo escrito mas nunca era disparado. A tarefa nasce quando o orcamento e aberto (rascunho). Ela nao pode nascer do orcamento.criado do registro,
- **88. Decidir com o dono a homologação e cuidar de documentos, nota e mostruário do fornecedor** (Promo Supply V2) — A doc se contradiz sobre onde fica a homologação de fornecedor (2212/1632): no Singu ou no Supply. Até o dono decidir (ver bloco B1), a tarefa fica no Supply e o resultado é gravado no Singu. O checklist é Receita, Escavador, consulta financeira, Street View, Google, Reclame Aqui e visita. O fornecedor provisório pode fazer 1 compra de até R$ 5.000, com aval do diretor e pagamento só na entrega, e
- **90. Cadastrar estúdios e máquinas como recursos e espelhar a etapa do estúdio no planejamento** (Fast Gravacoes V2) — Cada estúdio do Bitrix vira um recurso com agenda: ST01–09, SVP01–05, SVR01–05, FB01–04, LC01–02, LUV01, TP01–04, HS01, PRT-01–11, SD01, e também CM01–03, SC01–02, AP01–03 e FN01–04, que a doc chama de 'sem uso' mas que existem como funis. A base é a agenda Booking de 50 máquinas, mas a doc se contradiz (50 estações em 15 tipos × cerca de 45 postos), então o número precisa ser conferido no chão de
- **125. Levar ao dono as decisoes que travam o desenho financeiro** (Promo Finance V2) — Algumas pecas nao podem ser montadas sem uma palavra do dono, porque a doc se contradiz ou nao decide. Esta etapa entrega uma ficha de decisao por ponto e so libera a montagem quando respondida: (1) Creditos | Fornecedores 1752: o cap. 08 manda ao Finance (credito com fornecedor abatido na proxima ordem), o anexo diz 'Supply hoje / Finance (RN-34)'; a secao 4.2 recomenda Finance, falta confirmar; 
- **140. Montar o quadro 'DP / Ferias e ausencias' com aprovacao em cadeia e substituto que devolve tudo no fim** (Departamento Pessoal V3) — O pedido de ferias, licenca ou afastamento vira cartao com aprovacao em cadeia e, ao aprovar, um substituto recebe clientes, tarefas, ramal e WhatsApp com prazo que vence sozinho e devolve tudo na volta (aviso 3 dias antes). A ordem da cadeia esta em conflito: o Bitrix 1258 faz RH -> Coordenador -> Diretor, a ficha do DP cita antigo gestor -> RH -> contabilidade, e o DP V3 hoje aprova gestor -> RH
- **144. Definir o dono do recrutamento e criar o quadro 'Vagas' com pedido (lista 62), aprovacao chefe -> Diretor e captacao com consentimento** (Match (ou DP V3 /recrutamento, conforme DD-09)) — Existem dois sistemas de recrutamento (Match e o /recrutamento do DP V3) e a doc deixa a escolha com o dono (DD-09); este quadro so e ligado no escolhido. A lista 62 'Solicitacao de Contratacao' vira o pedido de vaga do coordenador, aprovado em cadeia chefe imediato -> Diretor; vaga aprovada gera a publicacao e a busca no Banco de Talentos (1332). Na captacao, candidato cacado so recebe mensagem d
- **154. Dar prazo às trilhas e mentorias do Multiplixe e criar a integração do vendedor novo e os ritos do SDR como tarefas** (Multiplixe V2) — O Multiplixe já tem cursos, trilhas, certificados, playbooks e pedidos de mentoria, mas nada tem prazo nem dono: o vendedor novo aprende quando puder e o pedido de mentoria fica parado. Esta etapa faz a admissão de um vendedor no DP V3 abrir a trilha de integração com tarefas para a TI, o coordenador comercial, a direção e o próprio aluno, com prazo e cobrança de atraso ao gestor. Pedido de mentor
- **160. Dar ao BrindesHub os quadros Moderacao do portal e Leads e perguntas do anunciante** (Brindes Web V1 (BrindesHub)) — O BrindesHub tem moderacao de empresas, produtos e avaliacoes, e o anunciante recebe leads e perguntas so como aviso dentro do painel, sem prazo. A doc o trata ao mesmo tempo como 'em implantacao' e como 'descontinuado ou fora do fluxo', e o dono ainda nao decidiu se entra no ecossistema. Se entrar, esta etapa cria dois quadros: um para o admin moderar e outro para cada anunciante tratar leads, pe
- **162. Registrar a decisao sobre sistemas sem rotina e levar as pendencias do Cerebro para o promo-tarefas** (Promo Hub, Cerebro, hermes-promo, Ideias de Novos Sistemas, pasta Gestao do Visao V2 (destino: promo-tarefas / Zapp)) — Quatro sistemas não têm fila de trabalho de pessoas e não ganham quadro: o Promo Hub (kanban 360 com dados falsos e módulo de tarefas abandonado; não reaproveitar), o hermes-promo (ordem do dono de não trabalhar nele), as Ideias (só o Graphify, que roda à noite) e o Cérebro, com uma exceção. O fluxo n8n cerebro-pend-bx01 leva todo dia às 7h as pendências do Cérebro para tarefas do Bitrix e hoje es
- **173. Separar campanhas de vendas e campeonato do Comercial dos pontos de tarefa** (Promo Champions V2.1 (apura) + DP V3 (paga) + Task Gifts V2 (campanhas congeladas)) — O Task Gifts tem campanhas de vendas próprias (sales_campaigns, importação de planilha) que se sobrepõem ao Champions. A doc diz que o Champions apura desafios e temporadas e o DP V3 paga junto com a comissão (plano-D24, DD-55) e tira o Task Gifts da gamificação de vendas (DIV-E05), mas valores, critérios e forma legal (PLR ou prêmio) seguem pendentes com o dono. Até a decisão: o Task Gifts não cr
- **186. Levar ao dono os 6 destinos contraditórios antes do corte das áreas afetadas** (Singu V2, Promo Supply V2, Loggi Flow V2, Promo Gifts V4, Promo Finance V2, Estoki V2 (conforme a decisão)) — A própria doc dá dois destinos para 6 processos, e o plano não escolhe por conta própria. São eles: Homologação de fornecedor 1632 (Singu ou Supply), Validação | Transporte 1810 (Singu ou Loggi), Cotações | Comercial 2018 (Supply, Gifts ou 'nada lá'), Créditos | Fornecedores 1752 (Finance pelo cap. 08 ou 'Supply hoje'; a doc recomenda o Finance), Box 1510 (Estoki pelo plano-D5 ou o código atual no

## Cobertura por sistema

| Sistema | Etapas | Processos Bitrix cobertos | Fica de fora |
|---|---|---|---|
| promo-tarefas (motor, quadro, robôs; todos os sistemas) | 46 | Robôs de etapa (246 etapas, 230 modelos, 1.620 ações) por A-19/A-20; mover por evento (4596/4598, 4530, 1714, 2154) A-22; espera e agenda (4810, 4852, Lead 1/3 dias, Rodonaves 2 h) A-23; 81 BizProc manuais A-24; travas de coluna (peça piloto, 2028, 4578, 4618) A-25 e E-03; aprovações 1270/1272, 1534, 4764/4766, listas 19-27 A-26..A-28; escalonamento 4810/4852/Lead A-30; mãe/filha 4558→4508 e 'Atualizar Etapas' A-31; responsável por departamento/rodízio/dono (754/764, 4488, 4738) A-08..A-10; colunas e perda [F] A-02..A-04; 107 tarefas avulsas A-07; notificações A-29; registro de execução, SLA, adoção e saúde E-01..E-08; módulos paralelos E-07 | Trava-K5 (valor e dados de fornecedor de tarefa do Financeiro escondidos de quem não é do Financeiro) sem etapa própria, só implícita na A-34/A-37; janela de mensagem RN-17 e 'aviso fora do expediente vai para a próxima hora útil' só implícitos na A-29; 'exportar desligado para todos' conflita com a exportação da A-38 (decisão do dono); cerca de 15 das 31 regras dependem de eventos ainda fora do registro (A-14..A-16). |
| Singu V2 | 8 | SPA 1316 Cadastro de Empresas (funil 278 CNPJá, duplicidade), 1328 Stakeholders, 1320/1324 e 1806/826 (homologação), BizProc 4482-4486, 4488/4490/4738 (carteira), 4764/4766 (troca de PIX), 1954 cat. 1430 (perfil do comprador), n8n 7, 44-46, 68, 190, 242, 294; rotinas de Inteligência de Dados (B1-21) | Nota do fornecedor (DD-137: abaixo de 50 bloqueia compra) sem tarefa; destino de 1632 e 1810 pendente (D-11); o quadro de Inteligência de Dados não está na DD-88; três lugares decidem o vendedor (Singu, Zapp, Champions), decisão do dono. |
| Promo Champions V2.1 | 14 | Lead (Não designado → Processada; robôs de aviso; BizProc 590), Orçamento 'Negociação'/'Follow Up'/'Perdemos', BizProc 4852, Negócio funil 30 (4536, 4534/4836/4842, robô 490, 1688, 4596/4598), 2054/1372 e robô 736, Visão 360º 42/1722, funil 0 Pós-venda, SPA 1738 Pedidos Cancelados, SPA 2010 SDR, SPA 1954 Follow Up, n8n Campeonato/Bolão/#217; cancelamento propagado (B1-13) e reclamação pós-entrega (B1-22) | Sales Machine sem etapa (porte D21); alertas programados de vendas do dia e pedidos com pendência de produção sem etapa; coordenação comercial sem titular (DD-33) trava distribuição de lead, cancelamento e reclamação; venda conjunta na comissão (FA-50) sem decisão; reserva do presente do comprador fica só na escolha (B1-17) e na coluna da B4-09. |
| Promo Lux V2 | 1 | SPA 1316 funis 828/862/832 e 1328 funis 284/856/870; n8n CNPJá Empresas/Fornecedores/Transportadora, LinkedIn, Lusha, Lookalikes; lista de expositores (via B1-21) | Lusha por cookie sem regra do dono; ponte Lux → Singu (LX-01) não começou; deal_tasks fora do papel só saem pela E-07. |
| Sales Machine V1 | 0 | nenhum (SPA 2010 funis 1290/1310 ficam na B1-10) | Aprovação da mensagem de IA e entrega do lead quente sem etapa própria; quando o porte D21 vier, usam a A-26 e as regras 3 e 4 (B1-08, B1-09). |
| Promo Gifts V4 | 6 | Orçamento 7 (11 etapas, 13 BizProc): 486/4526/4528, 4504, 522+4776, 4558→4508, 4530, 1716→756, 1714, 490, 1506; n8n de catálogo 11, 29, 134, 176, 228, 255-265, 298/300; SPAs 1958 e 2034 | SPA 2018 Cotações / Comercial com destino pendente (D-11); formato do número do orçamento (§7.2 x §7.7) e prazo de montar orçamento (DEC-06) pendentes; a B2-03 precisa levar a margem abaixo de 2x ao diretor (antes na B1-13). |
| Promo Design V2 | 8 | SPA 1114 funis 52/56, 2284 mockup por item, 1118 funil 54, 2042 Ficha Técnica; robôs 754/764, 4810, 1734/1786/756, 1810, 3078, 4518, 1458; n8n 25/26; grupo TIME / ARTES (D-07) | Marketing sem quadro (B2-15 só registra pendente); prazos de fechar O.S. (C2-10) e de revisão de layout (DD-84) a confirmar; destino da O.S. fechada (DD-11). |
| Promo Supply V2 | 13 | SPAs 2212 (1580, 1594, 1632), 2216/1596, 2226/1606/1612, 1440, 1186, 1444, 1998, 2074, 1366, compras internas 1566/1388/1362; robôs 2458, 1844, 2468, 3060-3076, 3066, 3096/3074, 2448/2454/2440, 2400, 4312; BizProc de tiragem e cotação; n8n de cotação, OC, SPOT/XBZ; 'Pendências' de 2212/2226 como falta, mudança e exceções (B3-22); reposição de insumo (B2-14) | Homologação com destino pendente (D-11); até que valor a escolha automática de fornecedor dispensa pessoa (decisão); crédito com fornecedor abatido na próxima OC depende do dono da 1752 (D-11). |
| Fast Gravações V2 | 10 | 20 SPAs de gravação (Planejamento + Studios por máquina), agenda Booking (50 estações), 1518 Manuseio, 1702 Telas/Clichês, 1756 REQ, 1958 Ficha; robôs Agendado/Urgente, Peça Piloto (43 modelos), 'Aviso de Perdas' 4706-4724, 'Adicionar Tiragem', 'Atualizar Etapas' 4628; n8n #23, #50, #129; tarefa de cancelamento da ordem (B1-13) | Passagem de turno e rastreabilidade de lotes sem etapa (saiu B3-22; as telas do Fast continuam); a Remessa do Fast duplica a expedição do Estoki/Loggi; prazo da 1ª peça (DD-100); tiragem +2% com arredondamento divergente; parque 50 x 45 máquinas a conferir. |
| Estoki V2 | 10 | SPAs 1502, 2178 (1516/1568/1570/1566/1572), 1478/2154, 1482, 2186, 2194, 1744, 1494, 1404, 1686, 1506 (476), 1510; robôs 1534, 1530, 1538, 1018, 3278, 2376, 3282/3284, 1202/1242/1206/1246; BizProc 4578, 4618, 4762, 4614/4616/4622/4752; n8n 16; retirada FOB e expedição parcial (B4-01); bloqueio da expedição no cancelamento (B1-13) | Alertas diários de estoque (mínimo, vencimento, gargalo) sem tarefa; reserva e etiqueta do estoque de presentes; prazos do plano-D51 pendentes; quem aprova expedição parcial (dono); destino do Box 1510 (D-11). |
| Loggi Flow V2 | 8 | SPAs 1452 (424), 1218 (188), 1222 (190/202), 1230 (194), 1234 (212/214), 1226, 1050; robôs 2284, 2268/4376/2272/2274, 1094/1788/1098-1102, 1110, 1018/3120/1040, 1172/4410, 1488-1492, 4436, 1500, 1030; n8n de cotação, tracking, risco de atraso; retirada em terminal (B4-01, B2-14) | Fretes internos (transporte próprio) sem tarefa; alerta em tempo real 'o volume do motorista de aplicativo chegou?' sem etapa; alçada de pagamento de frete NÃO VERIFICADA; limites de aviso de frete são proposta; SPA 1810 com destino pendente (D-11). |
| Lalamove V2 | 3 | SPA 1690 funis 730, 876, 1406, 878; etapas 'Coleta Lalamove' (202), 'Entrega Lalamove' (212), funil 478; BizProc 4492/4494/4496; 16 robôs; robôs 1034/1036/1030 | Limite sem aprovação e corridas mínimas (DD-12/DD-13) pendentes; prazos do quadro Corridas não definidos; agrupar por região e janela é proposta. |
| Promo Finance V2 (inclui Tributus) | 17 | SPAs 1136/104, 1946, 1878 (1374/918/920), 1752 (decisão), 1782, 2006/1270, 1238 (1452), 1242, 1674, Fatura 31, régua Asaas 2268, 1474/1470/1790, 1432, 1140, controladoria 1246/1786/1338/1794/2002/1428, 1226, 1280, 2068, 1798, 1370 (B2-14); robôs 3066, 1270/1272, 1274, 1276, 1280, 1746, 2028, 1688/2204/2206, 1196, 1256, 1202/1242, 4760, 4750; BizProc 4596/4598, 4764/4766; n8n #1, #3, #8, #22, #49, #84, #111, #137, #198-#203, #219, #235, #268-#270, #291/#292; reconsulta de crédito (B5-15), calendário e auditoria (E-09), cancelamento de NF e nota de crédito (B1-13) | Tributus fica só com a B5-14 (SPED, PER/DCOMP e alertas viram itens dessa agenda); tolerância de conciliação R$ 1,00 x R$ 0,50 (dono); modo fiscal ainda com conflito RN-18 x plano-D16 apesar da DEC-04; se o DP pode pedir pagamento ao Finance (pendente); avisos semanais no código NÃO VERIFICADO. |
| Departamento Pessoal V3 | 9 | SPAs 1556 (Copy SPA 536→568→570→572), 1560, 1258, 1530, 1534, 1538, 1604, 1798, 2068; listas 19-27 e 64; Timeman; 1262/1266/1270 como eventos; modelos do 'Bate Papo Interno'; Limpeza 1514 (se aprovado); n8n VALE RH 285-288, #206; pedido de papel e quebrar o vidro (C-11); transferência por troca de cargo e férias (A-36) | Ordem de aprovação de férias pendente; dono do registro de vale (DD-67); medidas disciplinares sem quadro próprio (só dentro da B6-03 e a prova na B8-07); alerta semanal de banco de horas sem etapa; Limpeza depende do dono. |
| Match | 2 | SPA 1550 Recrutamento, 1332 Banco de Talentos, lista 62 'Solicitação de Contratação' | Dono do recrutamento (DD-09: Match x DP V3); consulta Escavador sem parecer jurídico. |
| People Hub V2 | 1 | SPAs 1570 Desenvolvimento, 1612 Onboarding (11 trilhas), 1616 Treinamento; Metas | Absorção pelo DP V3 só com 100% de paridade (plano-D26); 12 itens sem equivalente no DP V3. |
| My Place V2 | 1 | Intranet/Feed, Helpdesk, calendário de recursos, lista 66 'Serviço – Gravação – Serigrafia' | Reserva de salas e banco de ideias sem tarefa. |
| Zapp Web V2 | 2 | Canal Aberto WhatsApp (Linha 44, Whatcrm), BizProc 4556/4566/4602, CRM Marketing, lead criado a partir da conversa, n8n #2, #4-#9, #243-245, #294-296 | Gateway de mensagens sem API para os outros sistemas (pré-requisito de todos os avisos); mensagens agendadas e campanhas Talk X/Multiplix não viram tarefa (não precisam). |
| Hello V3 | 2 | Telefonia (5 linhas Fale Fácil), lead por ligação (10.293 leads), gravação e avaliação de ligações | CRM paralelo e inbox omnichannel sobrepostos ao Champions e ao Zapp (decisão do dono); retornos agendados só saem do módulo antigo pela E-07. |
| Fator X V2 | 1 | Robôs/BizProc e CoPilot, bitrix24-webhook, n8n 106 e #66/#83-85 (Lia) | Orçamento de IA estourado sem tarefa; nenhum dos 32 agentes em produção. |
| Fuxico V2 | 1 | Rastreio de e-mail do CRM e atividade 'e-mail aberto' (crm.activity.add) | Ligação do Gmail ao Champions e ao Supply (DD-03) inexistente. |
| Multiplixe V2 | 1 | Aulas de integração do vendedor; SPA 1616 Treinamento | Dono do treinamento (Multiplixe x People Hub x DP V3) pendente. |
| Brindes Sicoob V2 | 3 | Negócios da carteira Sicoob via sync-quote-bitrix (n8n); listas 19-27 e 1270/1272 como referência da cadeia de aprovação | DD-19 (pedido Sicoob → Champions) não entregue; venda à ordem (3º modo fiscal) em conflito. |
| Promo Brindes V1 e Premium V1 | 2 | Formulários e botão do site que criavam Lead/Negócio (NÃO VERIFICADO); funil-modelo 2272; n8n Gifts Store → Bitrix | Ponte lead → Singu/Champions inexistente; fundir ou manter a linha premium (decisão do dono). |
| Brindes Web V1 (BrindesHub) | 1 | nenhum (não herda do Bitrix) | Decisão do dono se entra no ecossistema. |
| Sentinela V2 e Visão V2 | 1 | Bot do Bitrix24 no relatório diário (n8n 246/247), modelos do 'Bate Papo Interno' L41-44, SPA 1276 'Rotina / Backup' | Ponto duplicado com o DP V3 (decidir dono); /projects do Sentinela só sai pela E-07. |
| Promo Hub, Cérebro, hermes-promo, Ideias | 1 | Módulo Tarefas alimentado pelo n8n cerebro-pend-bx01 (#103); 'Bitrix24 Action' do Promo Hub (não herdar) | Se o Cérebro continua ou é trocado pelo Acervo-IA (decisão do dono); hermes-promo sem dono nem uso levantados. |
| Diretoria (sistema a definir pela DD-08) | 1 | Calendário do Bitrix (agenda diária), escaladas 4810/4852, Administrador do CRM, 107 tarefas avulsas, n8n 240, SPAs 1824 e 2264 (destino pendente) | Painel da diretoria (DD-08) sem local; alertas programados de vendas do dia e banco de horas sem dono. |
| Task Gifts V2 | 11 | Webhook ONTASK* do módulo Tarefas (nunca ligado, removido no PR #54), planilhas de prazos do dono, 3 modelos recorrentes 'Comprovantes' (C-08), n8n Campeonato (C-10) | Resgate da loja continua no fluxo próprio (saiu C-11); continuidade só como pontuação (TG-01) é decisão do dono. |
| Bitrix24 e n8n (corte, bloco D) | 16 | Usuários e grupos (Onda 0), 118 chamadas n8n (17 em URL de teste) e 21 em BizProc, 54 BizProc apagados, BizProc 4740-4746 de Filiais, grupos TIME / ARTES e TIME / COMPRAS, 107 avulsas e 3 modelos 'Comprovantes', 6 destinos contraditórios, telefonia e criação de lead, envio tributário e espelho do Fator X | Cerca de 380 funis não conferidos no Bitrix real (NÃO VERIFICADO); SPAs 1886, 1816 e 1820 sem detalhe; 6 robôs em URL de teste e 16 caminhos mascarados sem fluxo identificado; possível lacuna de ~15 fluxos n8n não lidos (posições 85-86). |

---

## Bloco A — Fundacao do motor promo-tarefas (o que todo sistema vai precisar antes de receber os processos do Bitrix)

_Transformar o promo-tarefas 0.15.1 num gerenciador de tarefas no nivel do Bitrix24, para que cada sistema possa montar seus quadros e robos sem codigo novo. Cobre: quadro principal usando as colunas do time, varios quadros por time (por cargo, departamento e rotina), coluna de perda visivel, tela de configuracao com modo ensaio, robos por coluna (RB-218/RB-222), mover por evento e por tempo, travas de coluna, tarefa de aprovacao com alcada e cadeia, responsavel por papel/rodizio/carteira/chefe imediato, escalonamento pela regua de prazos, notificacoes, eventos que faltam no registro, checklist/comentarios/anexos na tela, subtarefa e sincronia mae/filha, recorrencia real, modelos, observadores, visao do time e do chefe, raia por maquina, expediente por turno, tarefas de desligado e a tela 'Minhas tarefas' do Zapp. Nao inclui os quadros de cada sistema (blocos B), pontos (C), corte do Bitrix (D) nem paineis (E). Cada etapa: efeito no negocio primeiro, depois o que muda no codigo (arquivo:linha do catalogo)._

### 1. Ligar a tela de tarefas a tabela tarefas de cada sistema  `A-01`

**Sistema:** promo-tarefas (front: adaptador e hook) · **Tipo:** motor · **Estado:** a construir

Hoje a tela so enxerga as tarefas que a propria pessoa criou no Zapp: nenhuma tarefa de regra, de time ou de quadro aparece, entao nada do que vem do Bitrix teria onde ser visto. Esta etapa cria a fonte de dados da tabela tarefas (RB-003) ao lado da fonte conversation_tasks (que continua servindo a tarefa pessoal). No codigo: o contrato de src/adapter.ts:26-67 ganha sistema, time, quadro, coluna, responsavel, checklist, SLA, origem e campos_travados; nasce src/adapters/supabaseTarefas.ts que le pela RLS do banco (responsavel, criador, chefe imediato, fila do departamento; sql:84-99) em vez do filtro created_by de supabaseConversationTasks.ts:47. Toda tela que usar a fonte respeita tarefas_pode_mudar_prazo e mostra o aviso prazo_travado; tarefa propria segue sem ponto nem penalidade.

- **Rotina/departamento:** Todos os departamentos: ver e executar as tarefas do time no sistema do dia a dia (modulo unico + copia no Zapp)
- **Substitui no Bitrix:** Lista de tarefas do Bitrix e tarefas criadas por robo (so 1 robo cria tarefa hoje: robo 2154 'Executar Triagem', na SPA 1478 Estoque | Entrada)
- **Pronto quando:** Em Postgres descartavel, uma tarefa criada pela regra de teste R-01 (pagar fornecedor) aparece na tela do responsavel e do chefe imediato, nao aparece para colaborador de outro departamento, e a tarefa pessoal do Zapp continua aparecendo na mesma lista.
- **Evidência:** promo-tarefas/src/adapters/supabaseConversationTasks.ts:1-11,47,79,128; promo-tarefas/src/adapter.ts:26-67; promo-tarefas/sql/promo_tarefas_modelo.sql:84-99,1150-1166; tarefas200/motor-promo-tarefas.md:169-173; promo-tarefas/edge/testes/modelo.test.ts:67-79

### 2. Desenhar o quadro principal com as colunas do time  `A-02`

**Sistema:** promo-tarefas (front: modo Quadro) · **Tipo:** kanban · **Estado:** parcial

Cada time passa a ver o proprio quadro com as colunas que desenhou (ex.: 'Em gravacao', 'Conferencia'), e nao as 5 colunas fixas iguais para todos; sem isso nenhum quadro dos blocos B aparece como foi desenhado. TasksBoardMode.tsx:7,34-40, BoardColumn.tsx:39 e boardInteracao.ts:14 deixam de ler KANBAN_COLUMNS/BOARD_ORDER (workItem.types.ts:48-61) e passam a receber as colunas de colunasDoQuadro (colunasPorTime.ts:43-48), agrupando com agruparPorColuna (:74-88) e movendo com validarMovimento/moverParaColuna (:102-119); hoje essas pecas so rodam na vitrine TarefasExemplo. Arrastar, menu Mover, abas da tela estreita e teclado percorrem as colunas do time; time sem configuracao cai em colunasPadrao (:50-61). No banco, um gatilho garante coerencia coluna x quadro x status ao mover (hoje qualquer combinacao passa).

- **Quadro:** Quadro padrao do time (colunasPadrao, usado ate o time configurar o seu) — Caixa de entrada (backlog) → A fazer (todo) → Fazendo (doing) → Aguardando (waiting) → Concluido (done)
- **Rotina/departamento:** Todos os times donos de quadro: trabalhar o kanban do time
- **Substitui no Bitrix:** Kanban de etapas das SPAs/funis (124 SPAs, ~457 funis, 3.227 etapas) como especificacao de colunas (DD-91: nenhum dado migra)
- **Depende de:** 1 (A-01)
- **Pronto quando:** Um time com 7 colunas configuradas (2 delas com status doing) ve as 7 na ordem de posicao; arrastar entre as duas colunas doing grava a coluna_id nova sem mudar o status; time sem configuracao ve as 5 colunas padrao; o banco recusa coluna de outro quadro ou status diferente do da coluna.
- **Evidência:** promo-tarefas/src/components/tasks/board/TasksBoardMode.tsx:7,34-40; promo-tarefas/src/components/tasks/board/BoardColumn.tsx:39; promo-tarefas/src/components/tasks/board/MoveToMenu.tsx:8,46; promo-tarefas/src/components/tasks/board/boardInteracao.ts:14-21; promo-tarefas/src/components/tasks/TasksModule.tsx:202; promo-tarefas/src/components/tasks/shared/WorkItemSheet.tsx:527; promo-tarefas/src/hooks/tasks/colunasPorTime.ts:43-61,74-88,102-119; promo-tarefas/src/hooks/tasks/workItem.types.ts:48-61; promo-tarefas/src/components/tasks/exemplo/TarefasExemplo.tsx:12,69,136; PROCESSOS-BITRIX24-POR-SISTEMA.md:627; tarefas200/motor-promo-tarefas.md:81,234

### 3. Permitir varios quadros por time e quadros por cargo, departamento e rotina  `A-03`

**Sistema:** promo-tarefas (SQL tarefa_quadros + front) · **Tipo:** kanban · **Estado:** parcial

O Finance precisa de Contas a Pagar, Contas a Receber e Faturamento no mesmo time; o Estoki de Entrada, Triagem e Saida; e cargos e rotinas precisam do proprio quadro. Hoje quadroDoTime (colunasPorTime.ts:34-41) devolve so o primeiro quadro ativo por nome e tarefa_quadros (sql:294-301) so tem sistema, time e nome. A etapa acrescenta em tarefa_quadros o tipo (time, cargo, departamento, rotina), cargo_id e departamento_id opcionais, slug unico por sistema e posicao; troca quadroDoTime por uma lista de quadros visiveis e poe um seletor de quadro no topo do modo Quadro (guardado na URL). Cada coluna continua apontando para 1 dos 6 status do motor, entao SLA, robos e pontos valem igual em qualquer quadro; regras com quadro_id/coluna_id (sql:328-330) ja levam a tarefa ao quadro certo.

- **Quadro:** Modelo de quadro por rotina (exemplo de teste) — Para fazer hoje (todo) → Fazendo (doing) → Aguardando terceiro (waiting) → Feito (done)
- **Rotina/departamento:** Todos os departamentos com mais de um fluxo (ex.: Financeiro com Contas a Pagar, a Receber e Faturamento; Estoque com Entrada, Triagem e Saida)
- **Substitui no Bitrix:** Varios funis por SPA e varias SPAs por departamento (~457 funis em 124 SPAs)
- **Depende de:** 2 (A-02)
- **Pronto quando:** Num time com 3 quadros ativos o seletor lista os 3 e trocar de quadro troca colunas e cartoes; um quadro do tipo cargo so aparece para quem tem o cargo; uma regra com quadro_id leva a tarefa nova ao quadro indicado.
- **Evidência:** promo-tarefas/src/hooks/tasks/colunasPorTime.ts:34-41; promo-tarefas/sql/promo_tarefas_modelo.sql:294-311,328-330; PROCESSOS-BITRIX24-POR-SISTEMA.md:634; tarefas200/motor-promo-tarefas.md:27-28

### 4. Mostrar a coluna de perda e exigir motivo de cancelamento de lista fechada  `A-04`

**Sistema:** promo-tarefas (SQL + front) · **Tipo:** regra · **Estado:** parcial

O gestor passa a ver o que foi perdido e por que (Valor, Prazo, Atendimento, Desistiu), em vez de a tarefa cancelada sumir do quadro; isso alimenta o relatorio de perdas por quadro. Hoje cancelled nao tem coluna (colunasPorTime.ts:72,83 joga em 'semColuna'), motivo_cancelamento (sql:396) aceita vazio e o front cancela sem perguntar (useMyWorkItems.ts:463-468). A etapa cria a tabela tarefa_motivos_cancelamento (quadro_id, motivo, posicao, ativo) com o padrao Valor, Prazo, Atendimento, Desistiu; o gatilho tarefas_antes_de_gravar (sql:484-528) passa a exigir motivo da lista do quadro ao ir para cancelled, vindo da tela, da API, de regra ou de robo; o quadro ganha a coluna 'Perdido / Cancelado' recolhivel (ultimos 30 dias, motivo no cartao) e o botao Cancelar abre a lista fechada.

- **Quadro:** Quadro padrao do time (com coluna de perda) — Caixa de entrada (backlog) → A fazer (todo) → Fazendo (doing) → Aguardando (waiting) → Concluido (done) → Perdido / Cancelado (cancelled)
- **Rotina/departamento:** Todos; uso principal no Comercial (negocio perdido) e Compras (cotacao perdida)
- **Substitui no Bitrix:** Etapas de fracasso [F] dos funis (ex.: 'Pendencias [F]' do 1452) e motivo de perda dos negocios
- **Depende de:** 2 (A-02)
- **Pronto quando:** Cancelar sem motivo e recusado pelo banco tambem pela API; o dialogo so oferece os motivos do quadro; a coluna Perdido mostra os cancelados dos ultimos 30 dias com o motivo no cartao.
- **Evidência:** promo-tarefas/src/hooks/tasks/colunasPorTime.ts:63-88; promo-tarefas/sql/promo_tarefas_modelo.sql:396,484-528; promo-tarefas/src/hooks/tasks/useMyWorkItems.ts:463-468; PROCESSOS-BITRIX24-POR-SISTEMA.md:386,632; tarefas200/motor-promo-tarefas.md:245

### 5. Levar o limite por coluna para o banco e separar WIP pessoal do limite do quadro  `A-05`

**Sistema:** promo-tarefas (SQL + front) · **Tipo:** regra · **Estado:** parcial

A coluna do time nao enche alem do combinado nem quando a tarefa entra por robo ou API. E acaba a confusao entre o limite pessoal de 3 em 'Fazendo' e as colunas doing dos quadros de producao (gravacao, criacao, compras). Hoje limite_cartoes e so DDL (sql:309), e validarMovimento (colunasPorTime.ts:102-108) usa a mesma contagem de WIP_LIMITS.doing.hard = 3 (workItem.types.ts:63-70). A etapa cria um gatilho no banco que recusa criar ou mover para coluna cheia com o erro coluna_cheia. Esse erro entra em travaDoErro (banco.ts:37-43, que hoje so traduz conclusao_por_evento e checklist_obrigatorio), para a API responder com recusa e nao com falha 500. A etapa tambem separa as contas: o limite pessoal de 3 vale no quadro pessoal e em 'Minhas tarefas' (conta as doing do responsavel em todos os quadros); o do quadro conta os cartoes da coluna, e cada quadro decide se liga um limite por pessoa.

- **Regra:** Regra ou robo tenta colocar cartao em coluna cheia → Liberar espaco na coluna {coluna} do quadro {quadro} · resp.: papel: coordenador do time dono do quadro · prazo: 4 h uteis (proposta) · conclui: por_evento: o cartao retido entra na coluna
- **Rotina/departamento:** Coordenadores de times de producao (Gravacao, Criacao, Compras) e todo colaborador (limite pessoal)
- **Substitui no Bitrix:** nenhuma (melhoria propria; o Bitrix nao limita cartoes por etapa)
- **Depende de:** 2 (A-02)
- **Pronto quando:** Coluna com limite 5 recusa o 6o cartao vindo da tela, da API e de regra; num quadro com 3 colunas doing um gravador com 3 cartoes ainda recebe outro se o quadro nao ligou limite por pessoa; o quadro pessoal continua travando em 3.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:309; promo-tarefas/src/hooks/tasks/colunasPorTime.ts:102-108; promo-tarefas/src/hooks/tasks/workItem.types.ts:63-70; promo-tarefas/edge/_shared/promo-tarefas/banco.ts:26-43; PROCESSOS-BITRIX24-POR-SISTEMA.md:638; tarefas200/motor-promo-tarefas.md:244

### 6. Abrir checklist, comentarios, anexos e historico no painel e exigir resultado ao concluir  `A-06`

**Sistema:** promo-tarefas (front WorkItemSheet + SQL) · **Tipo:** tela · **Estado:** parcial

Quem executa marca o checklist, conversa, anexa o comprovante e ve o historico dentro da propria tarefa. Quem fecha diz o resultado (ex.: 'pago, comprovante anexo'), e acaba a tarefa concluida sem prova. As tabelas tarefa_checklist, tarefa_comentarios, tarefa_anexos e tarefa_eventos e suas RLS ja existem (sql:425-467, :1169-1220), mas o painel (WorkItemSheet.tsx:503-672) nao mostra nenhuma delas. As pecas checklistObrigatorio.ts:1-72 e colaboracao.ts:48-109 (comentario com mencoes; anexo ate 25 MB com hash SHA-256) estao prontas, mas ninguem as usa. A etapa liga ao painel as secoes Checklist, Comentarios com @mencao, Anexos (no Storage do sistema dono) e Historico. Cria tarefas.resultado, que o banco exige ao ir para done quando o quadro marcar (padrao: exigir em tarefa de regra, opcional na tarefa propria). E cria estimativa e tempo gasto opcionais, com cronometro iniciar/pausar gravado no historico, sem efeito em pontos.

- **Rotina/departamento:** Todos: executar e comprovar a tarefa (ex.: Contas a Pagar anexa comprovante; Compras anexa foto da peca)
- **Substitui no Bitrix:** Tarefa do Bitrix (checklist, comentarios, arquivos, historico, resultado da tarefa e controle de tempo)
- **Depende de:** 1 (A-01)
- **Pronto quando:** No painel: item obrigatorio pendente trava o Concluir e marcado libera; @nome grava mencao; foto anexada grava hash; historico lista criada/movida/concluida com autor; concluir tarefa de regra sem resultado e recusado pelo banco; o cronometro soma tempo gasto e nao muda pontos.
- **Evidência:** promo-tarefas/src/components/tasks/shared/WorkItemSheet.tsx:503-672; promo-tarefas/sql/promo_tarefas_modelo.sql:425-467,1169-1220; promo-tarefas/src/hooks/tasks/checklistObrigatorio.ts:1-72; promo-tarefas/src/hooks/tasks/colaboracao.ts:48-109; tarefas200/motor-promo-tarefas.md:232,239,252

### 7. Escolher responsavel, observadores e coexecutores na tela e gravar a delegacao  `A-07`

**Sistema:** promo-tarefas (front NewTaskDialog/painel + SQL + API) · **Tipo:** tela · **Estado:** parcial

Diretor e coordenadores passam a criar tarefa para outra pessoa, cargo ou fila, com observadores (acompanham sem executar) e coexecutores (ajudam). Hoje o Zapp grava como responsavel quem criou, e as 107 tarefas avulsas abertas desde 01/10 no Bitrix (quem mais delega e o diretor e a coordenacao de Gravacao) nao teriam como nascer aqui. NewTaskDialog.tsx:282,345 e DestinationBlock.tsx:23 ganham Responsavel (pessoa, cargo ou fila), Quadro/Coluna e Observadores. Nasce tarefa_participantes (tarefa_id, colaborador_id, papel observador|coexecutor), e tarefas_pode (sql:84-99) da 'ler' e 'comentar' ao participante. A delegacao usa a peca delegar de colaboracao.ts:17-46, que recusa sem destino, mesmo responsavel, tarefa fechada e campo travado. Ela grava o evento 'tarefa.delegada' com de/para/motivo e entra em tarefas_api_atualizar (sql:1023-1073, que hoje nao aceita responsavel). Quem recebe nao muda o prazo (prazo_travado). Tarefa para outra pessoa tem origem 'atribuida' e pontua; a criada para si e 'propria' e nao pontua.

- **Regra:** Manual: diretor ou coordenador cria tarefa avulsa para outra pessoa ou cargo → Tarefa avulsa delegada (titulo livre) · resp.: cargo, fila ou pessoa escolhida na tela (cargo resolvido pelo papel) · prazo: prazo dado por quem cria; avisos pela regua 5.11 · conclui: manual
- **Rotina/departamento:** Diretoria e coordenacoes: delegar e acompanhar tarefa avulsa; Coord. Gravacao pede informacao a vendas, arte-final e compras
- **Substitui no Bitrix:** Tarefas avulsas do Bitrix (107 desde 01/10, delegadas sobretudo pelo diretor e pela coordenacao de Gravacao), observadores e coexecutores da tarefa Bitrix
- **Depende de:** 1 (A-01), 6 (A-06)
- **Pronto quando:** Criar tarefa para um cargo grava o ocupante e origem 'atribuida'; observador ve e comenta mas nao edita; delegar grava 'delegada' no historico e aparece no 'listar' da API; o novo responsavel tenta mudar o prazo e recebe prazo_travado.
- **Evidência:** promo-tarefas/src/components/tasks/shared/NewTaskDialog.tsx:282,345; promo-tarefas/src/components/tasks/shared/new-task/DestinationBlock.tsx:18-26; promo-tarefas/src/hooks/tasks/colaboracao.ts:17-46; promo-tarefas/sql/promo_tarefas_modelo.sql:84-99,103-127,1023-1073; PROCESSOS-BITRIX24-POR-SISTEMA.md:545; tarefas200/rotinas-kanban-automacao.json:305-315; tarefas200/motor-promo-tarefas.md:226-227,241

### 8. Atribuir responsavel por papel e por chefe imediato via promo-acessos  `A-08`

**Sistema:** promo-tarefas (SQL resolvedor) + promo-acessos (papeis) + Departamento Pessoal V3 (cargo e chefe) · **Tipo:** regra · **Estado:** parcial

Regras e robos passam a apontar para o PAPEL ('analista financeiro', 'coordenador do time', 'chefe imediato do responsavel'), nunca para uma pessoa: quando alguem sai de ferias ou muda de cargo, a tarefa vai para quem ocupa o papel (DIV-AU03). Hoje regras_tarefa.responsavel aceita so fixo, campo ou fila (sql:331-333, :947-951) e acesso_usuario tem chefe_id (sql:24-33) mas nao e alimentado pelos eventos colaborador.* e acesso.* (sql:20-23). A etapa acrescenta {tipo:'papel'} e {tipo:'chefe_imediato'} ao resolvedor, lendo papeis do promo-acessos e cargo/chefe do DP V3, e liga colaborador.criado/atualizado e acesso.provisionar/revogar a acesso_usuario dentro de tarefas_processar_evento. Papel sem ocupante cai na fila do time e abre tarefa ao coordenador.

- **Regra:** Regra ou robo resolve responsavel por papel e o papel esta vago → Papel {papel} sem ocupante: definir responsavel · resp.: papel: coordenador do time dono do quadro · prazo: 4 h uteis (proposta) · conclui: por_evento: acesso.provisionar do papel
- **Rotina/departamento:** Todos; DP/TI mantem cargos e papeis
- **Substitui no Bitrix:** Robos 754/764 (atribuir por departamento) e 'chefe imediato' das listas 19-27
- **Depende de:** 1 (A-01)
- **Pronto quando:** Regra com responsavel {tipo:'papel', papel:'analista_financeiro'} cria a tarefa para o ocupante ativo; trocar o ocupante via colaborador.atualizado faz a proxima tarefa ir para o novo; papel vago cai na fila; chefe_imediato resolve pelo chefe_id do DP.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:20-33,331-333,947-951; promo-tarefas/contratos/registro.json:5-24,55-74; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:63; PROCESSOS-BITRIX24-POR-SISTEMA.md:571,631

### 9. Distribuir tarefas de fila em rodizio entre os membros do time  `A-09`

**Sistema:** promo-tarefas (SQL resolvedor) · **Tipo:** regra · **Estado:** a construir

Tarefas de fila (montar orcamento, criar mockup, planejar coleta) passam a ser distribuidas sozinhas entre os membros ativos do time, sem esperar alguem distribuir, e quem esta afastado ou desligado e pulado. A etapa acrescenta {tipo:'rodizio', time_id, criterio:'vez'|'menor_carga'} ao resolvedor (sql:947-951), com a tabela tarefa_rodizio_posicao (time_id, ultimo_colaborador_id) lida com trava de linha para dois eventos simultaneos nao cairem na mesma pessoa; 'menor_carga' conta tarefas abertas do membro no quadro. Membro inativo ou vencido (tarefas_meu_colaborador_id nulo, sql:46-58) fica fora da vez; o coordenador escolhe por quadro se usa rodizio ou fila.

- **Regra:** layout.solicitado (regra 5, exemplo) → Criar mockup — orc {n}, item {k} · resp.: rodizio no time Criacao (ou fila, conforme o quadro) · prazo: 8 h uteis (RN-16) · conclui: por_evento mockup.aprovado
- **Rotina/departamento:** Criacao, Comercial (montar orcamento), Logistica (planejar coleta)
- **Substitui no Bitrix:** Robo 4488 (rodizio)
- **Depende de:** 8 (A-08)
- **Pronto quando:** Tres eventos seguidos para um time de 3 pessoas dao 1 tarefa a cada; membro desligado e pulado; dois eventos simultaneos nunca caem na mesma pessoa na mesma vez.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:46-58,947-951; PROCESSOS-BITRIX24-POR-SISTEMA.md:210,571,631; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:63

### 10. Atribuir ao vendedor dono da carteira lido do Singu  `A-10`

**Sistema:** promo-tarefas (SQL resolvedor) + Singu V2 (carteira) · **Tipo:** integracao · **Estado:** a construir

Tarefas do cliente (follow-up, cobranca de boleto, pos-venda) vao direto para o vendedor dono da carteira, mesmo quando o evento nao traz o vendedor, e o robo nunca troca o vendedor (trava-K2). A etapa acrescenta {tipo:'carteira', campo_empresa:'singu_empresa_id'} ao resolvedor (sql:947-951), lendo o dono por leitura assinada do Singu V2 (ou espelho local atualizado por singu.carteira.transferida), com fila do time quando a empresa nao tem dono. Hoje tres lugares decidem o vendedor (Singu, client_wallet_rules do Zapp, /lead-routing do Champions): essa escolha e do dono; esta etapa le so o Singu.

- **Regra:** aviso.financeiro.boleto (regra 31) → Cobrar boleto {n} — {cliente} · resp.: fila Contas a Receber + vendedor da carteira (Singu) · prazo: 1 dia antes, no dia e a cada dia de atraso (DD-42) · conclui: por_evento titulo.pago
- **Rotina/departamento:** Comercial (closer/vendedor) e Financeiro (Contas a Receber)
- **Substitui no Bitrix:** Robo 4738 (atribui ao dono da empresa)
- **Depende de:** 8 (A-08)
- **Pronto quando:** Evento com singu_empresa_id de empresa com dono cria a tarefa para o vendedor dono; empresa sem dono cai na fila; transferir a carteira no Singu faz a proxima tarefa ir ao novo dono; nenhuma regra consegue trocar o vendedor.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:331-333,947-951; PROCESSOS-BITRIX24-POR-SISTEMA.md:475,571; tarefas200/regras.json:29,42; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:63

### 11. Contar prazo pelo expediente de cada time e turno e pelo feriado regional  `A-11`

**Sistema:** promo-tarefas (SQL horas uteis + front) + Departamento Pessoal V3 (feriados e expediente) · **Tipo:** regra · **Estado:** parcial

O prazo da gravacao em turno da noite e da filial com feriado municipal passa a contar no expediente real do time, e nao no 08-18 seg-sex fixo; sem isso o prazo vence de madrugada e os avisos saem errados. Hoje tarefas_prazo_horas_uteis e tarefas_horas_uteis_entre usam constantes 08:00-18:00 (sql:190-192, :255-257) e tarefa_feriados guarda a origem so como texto (sql:143-148). A etapa cria tarefa_expedientes (time ou quadro, dia da semana, inicio, fim, turno) e acrescenta abrangencia (nacional, estadual, municipal, filial) ao feriado, ambos vindos do DP V3, fonte unica (DD-89; PR DP #1045 aberta); as duas funcoes recebem o time e somam as janelas. Sem expediente cadastrado vale o padrao atual; o front (horasUteis.ts:1-16, prazoUtil.ts:43-61) usa a mesma regua.

- **Rotina/departamento:** Gravacao (turnos), filiais (feriado municipal), DP (cadastro de expediente e feriados)
- **Substitui no Bitrix:** Calendario do Bitrix 8h-18h seg-sex so com feriados de fabrica (01/01, 04/07, 01/11, 25/12)
- **Pronto quando:** Em Postgres descartavel, SLA de 4 h uteis num time com turno 18h-02h iniciado as 17h vence a 01h; feriado municipal so pula para o time daquela filial; o teste de ida e volta (ponte.test.ts:85) continua verde.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:143-148,179-234,190-192,244-282; promo-tarefas/src/hooks/tasks/horasUteis.ts:1-16; promo-tarefas/src/hooks/tasks/prazoUtil.ts:43-61; tarefas200/rotinas-decisoes.json:61-75; tarefas200/rotinas-kanban-automacao.json:329-339; tarefas200/motor-promo-tarefas.md:87,247

### 12. Abrir ao coordenador a configuracao de quadros, colunas, limites e regras com ensaio e 2a aprovacao  `A-12`

**Sistema:** promo-tarefas (tela + SQL) + promo-acessos (acao 'Robos/Configurar') · **Tipo:** governanca · **Estado:** a construir

O coordenador monta e ajusta o proprio quadro (colunas, limites, motivos de perda) e as regras evento->tarefa sem pedir a TI; regra nova roda primeiro em ensaio (mostra o que faria, sem criar nada), e regra que mexe com dinheiro, NF, cancelamento ou mensagem ao cliente so liga com 2a aprovacao. Hoje gravar em tarefa_quadros, tarefa_colunas e regras_tarefa e so service_role (sql:1126-1137) e nao ha tela. A etapa cria a acao 'Robos/Configurar' no promo-acessos (papel coordenador do time), policies de escrita por time, versao e estado (rascunho, ensaio, aguardando 2a, valendo, desligada) nas regras e a tabela regras_tarefa_ensaio, onde tarefas_processar_evento grava a tarefa que criaria; a tela 'Configurar quadro' usa so listas fechadas (formato do AutomationBuilder do Champions). Registro so de inclusao de quem mudou o que (RN-36) e desfazer em ate 24 h. Aprovadores (coordenadora financeira para dinheiro, diretor para o resto) e ensaio de 5 dias uteis sao proposta DEC-19, a confirmar pelo dono.

- **Regra:** Coordenador envia regra sensivel (dinheiro, NF, cancelamento, mensagem ao cliente) para valer → Aprovar regra {nome} do quadro {quadro} (2a aprovacao) · resp.: coordenadora financeira (dinheiro) ou diretor (resto) — proposta DEC-19 · prazo: 8 h uteis (proposta) · conclui: manual com decisao (aprovar ou recusar com motivo)
- **Regra:** Fim do ensaio da regra (5 dias uteis, proposta) → Revisar ensaio da regra {nome}: ligar, ajustar ou descartar · resp.: papel: coordenador do time dono do quadro · prazo: 1 dia util (proposta) · conclui: manual
- **Rotina/departamento:** Coordenadores de todos os times donos de quadro; TI; 2a aprovacao: coordenacao financeira e diretoria
- **Substitui no Bitrix:** Designer de robos e BizProc do Bitrix (230 modelos em 107 funis; robos de etapa escondidos da API; 17 chamadas para URL de teste)
- **Depende de:** 3 (A-03), 4 (A-04), 5 (A-05), 8 (A-08)
- **Pronto quando:** Coordenador cria coluna e regra pela tela e colaborador comum recebe recusa do banco; regra em ensaio recebe evento de teste e grava em regras_tarefa_ensaio sem criar tarefa; regra de pagamento nao passa a 'valendo' sem a 2a aprovacao; desfazer em ate 24 h volta a versao anterior.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:1126-1137; ECOSSISTEMA/anexos/PLANO-REPLICACAO-BITRIX.md:377; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:15,84-97,141-146; tarefas200/rotinas-kanban-automacao.json:281-291; tarefas200/rotinas-decisoes.json:21-42; PROCESSOS-BITRIX24-POR-SISTEMA.md:636

### 13. Criar o pacote de semente de quadros, colunas e regras por sistema  `A-13`

**Sistema:** promo-tarefas (seed versionado + vendor-sync + CI) · **Tipo:** governanca · **Estado:** a construir

Cada sistema nasce com seus quadros, colunas, motivos de perda e regras ja montados (em ensaio), e nao com a tela vazia ate alguem configurar; a mesma semente reinstala o padrao num ambiente novo. Hoje nao ha nenhum INSERT de configuracao no repo (so exemplo em teste, modelo.test.ts:67-79). A etapa cria supabase/promo-tarefas/seed/<sistema>.json (quadros, colunas com status, limites, motivos, regras com responsavel por papel) e a funcao tarefas_aplicar_semente(sistema, json), idempotente por slug: so cria o que falta e nao desfaz o que o coordenador mudou; o vendor-sync copia (README.md:97) e o CI confere o esquema. Regras entram em 'ensaio' (A-12). O conteudo de cada sistema e dos blocos B; os 6 processos com destino contraditorio ficam fora da semente ate a decisao do dono.

- **Rotina/departamento:** TI e coordenadores (instalacao do padrao de cada sistema)
- **Substitui no Bitrix:** SPAs, funis e etapas do Bitrix como especificacao (DD-91: nenhum dado de SPA migra)
- **Depende de:** 3 (A-03), 4 (A-04), 12 (A-12)
- **Pronto quando:** Aplicar a semente de exemplo duas vezes cria uma vez so; mudar uma coluna na tela e reaplicar nao desfaz a mudanca; semente com status fora dos 6 ou papel inexistente reprova o CI.
- **Evidência:** promo-tarefas/edge/testes/modelo.test.ts:67-79; promo-tarefas/README.md:97,104; tarefas200/motor-promo-tarefas.md:63,253; PROCESSOS-BITRIX24-POR-SISTEMA.md:602-616

### 14. Registrar os 7 eventos da jornada comercial e de design  `A-14`

**Sistema:** contratos/registro.json (promo-tarefas); donos: Singu V2, Promo Gifts V4, Promo Design V2 · **Tipo:** evento · **Estado:** a construir

Libera as regras do comercial e do design que estao paradas por falta de evento: distribuir lead, primeiro contato, follow-up de orcamento, aprovar desconto, criar mockup e revisar layout. Cria em contratos/registro.json (hoje 39 contratos) e em contratos/eventos/<tipo>/v1.json: lead.criado (dono Singu V2, por ser o unico lugar de cadastro (trava-K1); so ligacao de entrada de numero desconhecido, RN-06; chave lead:{lead_id}), lead.atribuido (Singu V2; lead:{lead_id}:closer:{closer_id}), orcamento.enviado (Promo Gifts V4; orcamento:{id}:v{versao}), orcamento.pendente_aprovacao (Gifts V4; orcamento:{id}:desconto:v{versao}), layout.solicitado (Gifts V4 para o Design; {orcamento}:{item}), layout.entregue (Promo Design V2; {orcamento}:{item}:r{rodada}) e mockup.aprovado (Gifts V4, link publico; {orcamento}:{item}:r{rodada}). Cada contrato leva os ids universais (singu_empresa_id, closer_id) usados pelos resolvedores de campo e carteira.

- **Regra:** lead.criado → Distribuir lead · resp.: fila do gestor comercial · prazo: 1 h util (proposta) · conclui: manual
- **Regra:** lead.atribuido → Primeiro contato com {empresa} · resp.: campo closer_id · prazo: 1 h util (RN-16) · conclui: manual
- **Regra:** orcamento.enviado → Follow-up do orcamento {n} · resp.: campo closer · prazo: 4/24/48 h por prioridade (plano-D3) · conclui: manual (cadencia em A-32)
- **Regra:** orcamento.pendente_aprovacao → Aprovar desconto — orcamento {n} · resp.: papel: gestor comercial (RN-04) · prazo: 2 h uteis · conclui: decisao registrada (A-26)
- **Regra:** layout.solicitado → Criar mockup — orc {n}, item {k} · resp.: fila do time Criacao · prazo: 8 h uteis (RN-16) · conclui: por_evento mockup.aprovado
- **Regra:** layout.entregue → Revisar layout e enviar ao cliente · resp.: campo closer · prazo: 2 h / 4 h (DD-84 pendente) · conclui: manual
- **Rotina/departamento:** Comercial (gestor, closer), Criacao/Design
- **Substitui no Bitrix:** Robos do Lead (1 dia / 3 dias), BizProc 590 'Processar Lead', 522+4776 (cria Artes e um mockup por produto), 4558->4508
- **Pronto quando:** Os 7 tipos existem no registro com dono, destinos, chave de negocio e schema v1; o checador do registro passa; um envelope de teste de cada tipo valida contra o schema.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:121-123,166-167,174,210,635; tarefas200/rotinas-jornada-1.json:247,1585-1586; tarefas200/regras.json:12,30; promo-tarefas/contratos/registro.json (39 contratos)

### 15. Registrar os 5 eventos da jornada de operacao  `A-15`

**Sistema:** contratos/registro.json (promo-tarefas); donos: Promo Champions V2.1, Estoki V2, Promo Supply V2 · **Tipo:** evento · **Estado:** a construir

Libera as regras que ligam venda, compra, estoque, expedicao e logistica: despacho, coleta, primeira peca, triagem, comunicar OCF e faturar. Cria o contrato e o schema v1 de cinco eventos. pedido.formalizado, dono Champions, chave pedido:{id}:formalizado. pedido.completo, dono Estoki V2 (Expedicao Saida, quando todos os itens estao gravados e embalados), emitido junto com romaneio.pronto, chave pedido:{id}:completo. recebimento.conferido, dono Estoki V2, com resultado conferido ou divergencia, chave recebimento:{id}. compra.coleta_autorizada, dono Supply V2, chave compra:{id}:coleta. compra.primeira_peca_pronta, dono Supply V2, chave os:{id}:primeira_peca:v{ciclo}. Quem emite cada evento e o sistema dono do fato, nunca o robo de tarefa.

- **Regra:** pedido.formalizado → Definir data-limite de despacho · resp.: fila Logistica · prazo: 1 dia (proposta) · conclui: manual
- **Regra:** pedido.completo → Faturar e emitir NF — pedido {n} · resp.: fila Faturamento · prazo: mesmo dia (proposta) · conclui: por_evento nf.autorizada
- **Regra:** recebimento.conferido com divergencia → Comunicar OCF ao fornecedor · resp.: campo comprador · prazo: 4 h uteis (C5-E1-11) · conclui: manual
- **Regra:** compra.coleta_autorizada → Planejar coleta (modal) · resp.: fila Logistica · prazo: 4 h (proposta) · conclui: por_evento coleta.realizada
- **Regra:** compra.primeira_peca_pronta → Aprovar primeira peca — O.S. {n} · resp.: closer e coordenador de criacao (+ cliente quando marcado, DD-40) · prazo: 4 h (proposta) · conclui: decisao registrada com foto (A-25/A-26)
- **Rotina/departamento:** Comercial, Compras, Estoque, Gravacao/Manuseio, Logistica, Faturamento
- **Substitui no Bitrix:** Robo 2376 (Recebimento | Estoque 2178 'Enviado | Triagem'), 1478/2154 (Executar Triagem), peca piloto, Log 1452
- **Pronto quando:** Os 5 tipos existem no registro com dono, destinos, chave e schema v1; o checador passa; envelope de teste de cada tipo valida.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:268-269,404-410,473,635; ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:670,675-676,681,807; tarefas200/rotinas-jornada-1.json:710,876; tarefas200/rotinas-jornada-2.json:106,203,218; tarefas200/regras.json:21

### 16. Registrar os 5 eventos da jornada financeira e de cadastro de fornecedor  `A-16`

**Sistema:** contratos/registro.json (promo-tarefas); donos: Promo Finance V2, Promo Champions V2.1, Promo Supply V2 (provisorio para fornecedor.criado) · **Tipo:** evento · **Estado:** a construir

Libera as regras de credito, cobranca do sinal, cobranca de boleto e homologacao de fornecedor. Cria contrato e schema v1 de: credito.solicitado (Champions pede ao Finance; a doc diz que o evento ja existe no Finance, conferir antes de duplicar; credito:{cliente}:{solicitacao}), credito.decidido (Finance, com decisao aprovado/reprovado; mesma chave), titulo.pago (Finance; titulo:{id}:pago), aviso.financeiro.boleto (Finance, faixas D-1, D0 e atraso; boleto:{id}:{faixa}:{AAAA-MM-DD}) e fornecedor.criado (fornecedor:{id}). O dono de fornecedor.criado depende da decisao pendente sobre homologacao (Singu x Supply, secao 4.2): ate la registra Supply como dono provisorio, com o resultado gravado no Singu.

- **Regra:** credito.solicitado → Analisar credito — {cliente} · resp.: papel: analista de credito · prazo: 2 h uteis (RN-16) · conclui: decisao registrada; emite credito.decidido
- **Regra:** credito.decidido (reprovado) → Credito reprovado: negociar antecipado · resp.: campo closer · prazo: 4 h (proposta) · conclui: manual
- **Regra:** credito.decidido (aprovado) → Formalizar pedido por e-mail corporativo · resp.: campo closer · prazo: mesmo dia (proposta) · conclui: por_evento pedido.formalizado
- **Regra:** pedido.formalizado com credito aprovado → Emitir boleto e cobrar o sinal · resp.: fila Contas a Receber · prazo: 1 dia (proposta) · conclui: por_evento titulo.pago
- **Regra:** fornecedor.criado → Homologar fornecedor {nome} (checklist) · resp.: fila do time Compras · prazo: NAO VERIFICADO · conclui: manual (checklist obrigatorio trava o fim)
- **Rotina/departamento:** Financeiro (credito, Contas a Receber), Comercial (closer), Compras (homologacao)
- **Substitui no Bitrix:** Robo 1688 (abre Analise de Cadastro 2006), 4596/4598 (gravam credito), homologacao 2212/1632
- **Pronto quando:** Os 5 tipos existem no registro com dono, destinos, chave e schema v1; fornecedor.criado marcado como dono provisorio ate a decisao; envelope de teste de cada tipo valida.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:70,124-125,134-135,471-475,606,635; tarefas200/rotinas-jornada-2.json:525; tarefas200/regras.json:6,14

### 17. Validar o contrato do evento no recebedor de tarefas  `A-17`

**Sistema:** promo-tarefas (edge tarefas-inbox) · **Tipo:** integracao · **Estado:** parcial

Evento malformado (campo faltando, tipo desconhecido, versao errada) deixa de criar tarefa errada ou sumir em silencio: o recebedor de tarefas passa a conferir o contrato como o recebedor generico ja faz. Hoje inbox.ts:28-41 so le o envelope e chama tarefas_processar_evento; validarContrato existe so no eventos-inbox (modos off, avisar, exigir). A etapa reaproveita validarContrato no tarefas-inbox com o mesmo seletor: comeca em 'avisar' (cria a tarefa e grava o aviso em tarefa_inbox.resultado) e vai para 'exigir' quando os donos dos 17 eventos novos publicarem; contrato invalido em 'exigir' devolve 422 sem reenvio.

- **Rotina/departamento:** TI (saude da malha de eventos)
- **Substitui no Bitrix:** Chamadas n8n dos robos sem validacao (118, 17 para URL de teste)
- **Depende de:** 14 (A-14), 15 (A-15), 16 (A-16)
- **Pronto quando:** Envelope de tipo registrado sem campo obrigatorio: em 'avisar' cria a tarefa e grava o aviso; em 'exigir' devolve 422 e nao cria nada; tipo nao registrado e recusado em 'exigir'; testes de edge/testes cobrem os 3 modos.
- **Evidência:** promo-tarefas/edge/_shared/promo-tarefas/inbox.ts:28-41; promo-tarefas/edge/eventos-inbox/index.ts:1-33; promo-tarefas/README.md:66; tarefas200/motor-promo-tarefas.md:132,249

### 18. Publicar tarefa criada e alterada pela outbox e sincronizar dono e Zapp  `A-18`

**Sistema:** promo-tarefas (SQL ponte) + Zapp Web V2 (conversation_tasks) + contratos/registro.json · **Tipo:** integracao · **Estado:** parcial

A tarefa criada ou alterada em qualquer sistema aparece na hora em 'Minhas tarefas' do Zapp, e o que a pessoa muda no Zapp volta ao sistema dono (em conflito, vence o dono). Hoje a ponte so publica quando o status entra ou sai de done/cancelled (sql:581-584) e tarefa.criada/tarefa.atualizada v1 estao registrados sem produtor (registro.json:352-361, :406-415). A etapa faz tarefas_publicar_ponte (sql:550-629) publicar tarefa.criada e tarefa.atualizada v2 (tarefa_dono_id, versao_dono, campos_travados, conclusao, link_dono, origem; chave tarefa:{id}:v{versao}), inclusive para comentario, checklist e mudanca de coluna. No Zapp, conversation_tasks ganha sistema_dono, tarefa_dono_id, versao_dono, campos_travados, conclusao, link_dono e sincronia, e so aplica se versao > versao_dono; comandos do Zapp vao a tarefas-api com versao_esperada e comando_id (409 desfaz o otimista e oferece 'reaplicar').

- **Rotina/departamento:** Todos: sincronia de tarefa dono <-> Zapp
- **Substitui no Bitrix:** nenhuma (no Bitrix as tarefas ficavam num lugar so; aqui ha um dono por sistema e uma copia no Zapp)
- **Depende de:** 1 (A-01)
- **Pronto quando:** Regra cria tarefa no Finance: sai 1 tarefa.criada na outbox e a copia aparece no Zapp do responsavel; mudar prioridade no Zapp atualiza o dono e volta com versao nova; editar com versao velha recebe 409 e o Zapp oferece reaplicar; campo travado nao e editavel no Zapp.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:563-632,581-584,636-660; promo-tarefas/contratos/registro.json:352-361,406-415; tarefas200/rotinas-kanban-automacao.json:257-267; ECOSSISTEMA/anexos/TAREFAS-KANBAN-CALENDARIO.md:208-274; tarefas200/motor-promo-tarefas.md:103,248

### 19. Construir o motor de robos por coluna com gatilhos ao entrar e ao sair  `A-19`

**Sistema:** promo-tarefas (SQL + funcao robos-run) · **Tipo:** motor · **Estado:** a construir

Mover o cartao para uma coluna (ou tira-lo dela) passa a executar sozinho o que o Bitrix fazia nas 246 etapas com robo; e a base de todos os quadros dos blocos B. Hoje robo so dispara por evento externo (regras_tarefa.evento, sql:317-349, :944) e a coluna nao tem acao. A etapa cria robos, robos_versoes, robo_execucoes e robo_execucao_passos (RB-218); gatilhos G1 (entrar na coluna) e G2 (sair) e os internos de L02 (cartao criado, comentario, campo mudou, prazo vencido), disparados por gatilho do banco na mesma transacao e executados por fila com SKIP LOCKED, uma execucao por gatilho e profundidade maxima 3. regras_tarefa vira caso particular (gatilho 'evento recebido' + acao 'criar tarefa') sem quebrar as regras atuais. Tentativas em 30 s, 1, 2, 4 e 8 min; na 5a falha a execucao fica 'morta' no painel de excecoes do quadro.

- **Regra:** Execucao de robo morta (5a tentativa) → Tratar robo parado {robo} no cartao {cartao} · resp.: papel: coordenador do time dono do quadro · prazo: 4 h uteis (proposta) · conclui: por_evento: reprocessamento com sucesso (mesma chave)
- **Rotina/departamento:** Todos os times donos de quadro; coordenador olha o painel de excecoes todo dia
- **Substitui no Bitrix:** Robos de etapa: 246 etapas com automacao em 107 funis, 230 modelos com 1.620 acoes + 20 robos simples (ex.: 3066 OC -> Contas a Pagar, 2468 cria a OC, 1810, 522)
- **Depende de:** 3 (A-03), 12 (A-12)
- **Pronto quando:** Em Postgres descartavel, mover um cartao de teste para a coluna X dispara o robo uma vez e registra cada passo; sair e voltar dispara nova execucao; cascata de robos para no 3o nivel; a regra R-01 continua criando 'Pagar fornecedor'.
- **Evidência:** ECOSSISTEMA/anexos/PLANO-REPLICACAO-BITRIX.md:370-377; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:13-14,40-41,98-116; promo-tarefas/sql/promo_tarefas_modelo.sql:317-349,944; PROCESSOS-BITRIX24-POR-SISTEMA.md:562,628; tarefas200/rotinas-kanban-automacao.json:281-291; tarefas200/motor-promo-tarefas.md:220-221

### 20. Dar ao robo as acoes mover, avisar, atribuir, comentar, cancelar e criar tarefa em outro quadro  `A-20`

**Sistema:** promo-tarefas (motor) + Zapp Web V2 (gateway de mensagens) · **Tipo:** robo · **Estado:** a construir

O robo passa a fazer o trabalho de rotina que hoje depende de alguem lembrar: andar o cartao, avisar com texto proprio, trocar o responsavel, comentar, cancelar com motivo e abrir tarefa em outro quadro. Hoje so existem criar e concluir por evento (sql:943-1009). A etapa implementa A2 mover (respeita a maquina de estados e o limite da coluna), A5 avisar (modelo aprovado com marcadores, entregue pelo gateway do Zapp), A9 atribuir/reatribuir (fixo, papel, chefe imediato, rodizio, carteira), comentar (autor 'robo'), cancelar (motivo da lista do quadro) e A3 criar tarefa em outro quadro do mesmo sistema ou, em outro sistema, emitindo o evento para a regra do destino. Calculo, numero, NF, PIX e integracao externa nao sao acao de robo de tarefa: o robo so chama a funcao de negocio do sistema dono (A6), que faz as travas e responde feito, bloqueado ou erro (AUTOMACAO-POR-ETAPA §0 item 4).

- **Regra:** OC entra na coluna 'Emitida' (G1, exemplo do anexo) → Acao A3: Supply emite pagamento.solicitado e a regra do Finance cria 'Pagar fornecedor {f} — OC {n}' · resp.: alcada do Finance (A-27) · prazo: aprovacao 2 h uteis (RN-16) · conclui: por_evento pagamento.efetuado
- **Rotina/departamento:** Todos os times donos de quadro
- **Substitui no Bitrix:** Acoes dos robos de etapa: avisos dos robos do Lead, 3078 (coordenador de fechamento), 4578/4618 (alerta), 'cria cartao na SPA x' (736, 1810, 2454, 1110, 1018, 1500, 1538, 3278), 181 chamadas 'iniciar BizProc'
- **Depende de:** 19 (A-19), 4 (A-04), 5 (A-05), 8 (A-08), 9 (A-09), 10 (A-10)
- **Pronto quando:** Robo de teste com as 6 acoes executa cada uma uma vez e registra o passo; cancelar sem motivo falha o passo; mover para coluna cheia poe o cartao em 'Bloqueado: coluna cheia'; mensagem so sai com modelo aprovado; criar tarefa em outro sistema gera o evento na outbox e a regra do destino cria a tarefa.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:943-1009; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:16,40,55-67; PROCESSOS-BITRIX24-POR-SISTEMA.md:568,571,574-575; tarefas200/motor-promo-tarefas.md:223

### 21. Aceitar condicoes OU e aninhadas e comparar datas e textos  `A-21`

**Sistema:** promo-tarefas (SQL avaliador de condicao + tela) · **Tipo:** regra · **Estado:** parcial

As regras deixam de exigir varias copias para casos parecidos e decidem por data, texto e combinacoes (ex.: 'vidro OU porcelana', 'entrega antes de sexta', 'cliente novo E valor > 5.000'). Hoje a condicao e uma lista E de eq, neq, gt, gte, lt, lte, in e existe, e gt.. so compara numero (sql:849-890). A etapa troca o avaliador por arvore {todos:[...]}/{algum:[...]} com ate 3 niveis e operadores contem, vazio, comeca_com, antes_de, depois_de e entre (datas, com 'hoje + N horas uteis'), sempre sem formula livre; vale para regras_tarefa e robos, e a tela de A-12 monta com listas. A condicao antiga continua valida (lista = 'todos').

- **Rotina/departamento:** Coordenadores que montam regras e robos
- **Substitui no Bitrix:** Condicoes 'se/senao' dos robos de etapa e BizProc
- **Depende de:** 19 (A-19)
- **Pronto quando:** Testes do avaliador cobrem OU dentro de E, data antes_de 'hoje + 16 h uteis' e texto contem; as regras do modelo.test.ts continuam passando; condicao com 4 niveis e recusada ao gravar.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:322-324,849-890; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:62; tarefas200/motor-promo-tarefas.md:55,222

### 22. Mover a tarefa existente para qualquer coluna quando chega o evento  `A-22`

**Sistema:** promo-tarefas (SQL tarefas_processar_evento + motor) · **Tipo:** robo · **Estado:** parcial

Quando a decisao chega de outro sistema, o cartao anda sozinho para a coluna certa (credito aprovado para 'Credito aprovado', reprovado para 'Credito reprovado'; pagamento feito leva a OC para 'Em producao'), sem ninguem arrastar. Hoje o 2o evento so consegue concluir a tarefa (done) com conclusao por_evento (sql:993-1009), e regras_tarefa.coluna_id so vale para tarefa nova (sql:330). A etapa acrescenta a acao 'mover tarefa existente' ao gatilho G6 (evento recebido): acha a tarefa aberta pela chave de negocio (mesma trava 3), move para a coluna destino (todo, doing ou waiting) respeitando maquina de estados, limite e travas da coluna, e registra no historico; sem tarefa achada, grava 'nada a mover' na inbox.

- **Quadro:** Exemplo de teste: Negociacao (comercial) — Aguardando credito (waiting) → Credito aprovado (todo) → Credito reprovado (todo) → Formalizado (done) → Perdido (cancelled)
- **Regra:** credito.decidido (aprovado) → Mover o cartao do cliente para 'Credito aprovado' (e a regra 11 cria 'Formalizar pedido') · resp.: motor (cartao segue com o closer) · prazo: imediato · conclui: robo
- **Regra:** credito.decidido (reprovado) → Mover para 'Credito reprovado' (e a regra 10 cria 'Negociar antecipado') · resp.: motor (cartao segue com o closer) · prazo: imediato · conclui: robo
- **Regra:** pagamento.efetuado → Mover a OC para 'Em producao' · resp.: motor (cartao segue com o comprador) · prazo: imediato · conclui: robo
- **Rotina/departamento:** Comercial, Compras, Financeiro
- **Substitui no Bitrix:** 4596/4598 (gravam credito e movem para Aprovado/Reprovado), 4530 (Revisao Layout), 1714 (Negociacao), 2154 (Pecas Aprovadas), 1530, 2028
- **Depende de:** 20 (A-20), 16 (A-16)
- **Pronto quando:** credito.decidido aprovado move a tarefa do cliente para 'Credito aprovado' uma unica vez mesmo com reenvio; reprovado vai para 'Credito reprovado'; pagamento.efetuado move a OC para 'Em producao'; sem tarefa achada nada muda e a inbox registra.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:330,993-1009; PROCESSOS-BITRIX24-POR-SISTEMA.md:124-125,135,563,629; tarefas200/motor-promo-tarefas.md:71

### 23. Disparar robos por tempo, por espera ate a data e por agenda fixa  `A-23`

**Sistema:** promo-tarefas (vigia pg_cron do motor) · **Tipo:** robo · **Estado:** a construir

Esperas passam a disparar acao sem ninguem olhar: cartao parado N horas uteis numa coluna avisa ou escala, cartao com data agendada anda na data (Material agendado -> Gravacao diaria) e tarefas de calendario nascem em dia e hora fixos (contas da semana, segunda 07h). Hoje so existe o prazo da tarefa e a varredura diaria de atraso para pontos (sql:717-811). A etapa cria o vigia do motor (pg_cron a cada minuto) para G5 (prazo do cartao, tempo parado na coluna ou data de um campo +/- N horas uteis, no expediente do time de A-11), a acao A7 esperar (N horas uteis, ate uma data ou ate um evento, sempre com tempo-limite e acao no vencimento) e G7 agenda (dia e hora fixos por quadro, chave robo:{id}:{AAAA-MM-DD-HH} contra duplicata).

- **Quadro:** Exemplo de teste: Estudio de gravacao — Material agendado (todo) → Gravacao diaria (doing) → Gravado (done)
- **Regra:** G5: data agendada do cartao chegou (08h do dia) → Mover de 'Material agendado' para 'Gravacao diaria' · resp.: motor (cartao segue com o operador) · prazo: na data agendada · conclui: robo
- **Regra:** G7: toda segunda 07h → Conferir contas da semana (a pagar e a receber) · resp.: fila Contas a Pagar e fila Contas a Receber · prazo: mesmo dia · conclui: manual
- **Regra:** G5: layout 4 h uteis sem designer → Aviso a coordenacao de Criacao; com 24 h, aviso tambem a diretoria · resp.: papel: coordenador de Criacao; diretor · prazo: 4 h e 24 h uteis · conclui: robo
- **Rotina/departamento:** Gravacao (agenda), Financeiro (contas da semana, DD-42), Criacao (layout parado)
- **Substitui no Bitrix:** Esperas no 4810, 4852, robos do Lead (1 dia / 3 dias), estudios (data agendada), Rodonaves (2 h); agenda fixa: nenhuma no Bitrix (a doc pede segunda 07h)
- **Depende de:** 19 (A-19), 11 (A-11)
- **Pronto quando:** Cartao com data agendada hoje anda de 'Material agendado' para 'Gravacao diaria' as 08h uma vez; cartao parado 4 h uteis gera o aviso a coordenacao; a agenda de segunda 07h cria 'Contas da semana' uma unica vez mesmo com o vigia rodando 60 vezes.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:717-811; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:44,46,61; PROCESSOS-BITRIX24-POR-SISTEMA.md:564,567,614,640; tarefas200/regras.json:6; tarefas200/motor-promo-tarefas.md:224

### 24. Criar o botao 'rodar robo' no cartao  `A-24`

**Sistema:** promo-tarefas (motor + front) · **Tipo:** robo · **Estado:** a construir

Acoes que hoje dependem de alguem lembrar ganham um botao no cartao ('Reenviar comprovante ao fornecedor', 'Recalcular prazo da fila'), com registro de quem apertou; no Bitrix 81 dos 170 BizProc so rodavam se alguem apertasse e o 4852 nunca rodou. A etapa cria o gatilho G8: robos marcados como 'botao' aparecem no menu do cartao e no painel so para quem pode editar a tarefa (tarefas_pode) ou tem o papel definido no robo; a execucao passa pela mesma fila, com chave botao:{robo}:{tarefa}:{clique_id} contra duplo clique, e o resultado (feito, bloqueado, erro) aparece em aviso e no historico.

- **Regra:** Botao 'Reenviar comprovante ao fornecedor' no cartao da OC → Pedir ao Zapp o reenvio do comprovante (modelo aprovado) · resp.: campo comprador da OC (quem pode apertar) · prazo: imediato · conclui: robo
- **Rotina/departamento:** Compras, Financeiro, Logistica (acoes manuais recorrentes)
- **Substitui no Bitrix:** 81 BizProc manuais (73 no CRM): 4852 (prazo da fila, nunca rodou), 4758 (ranking), 4492/4494/4496 (Lalamove)
- **Depende de:** 19 (A-19), 20 (A-20)
- **Pronto quando:** O botao aparece so para quem pode; duplo clique gera 1 execucao; o historico mostra quem apertou e o resultado; robo de botao com acao sensivel so liga com a 2a aprovacao de A-12.
- **Evidência:** ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:47; ECOSSISTEMA/anexos/PLANO-REPLICACAO-BITRIX.md:376; PROCESSOS-BITRIX24-POR-SISTEMA.md:566; tarefas200/rotinas-kanban-automacao.json:289; promo-tarefas/sql/promo_tarefas_modelo.sql:84-99

### 25. Travar a coluna por anexo obrigatorio e campo preenchido  `A-25`

**Sistema:** promo-tarefas (SQL tarefa_colunas + gatilho + painel) · **Tipo:** regra · **Estado:** parcial

O cartao so entra ou sai da coluna com a prova exigida: a foto da peca piloto para sair de 'Primeira peca', o print da chave PIX para ir a 'Pagar', um campo preenchido (numero da NF, volumes) para seguir; hoje so o checklist trava, e so a ida para done (sql:673-697). A etapa acrescenta em tarefa_colunas as listas fechadas exigencias_entrada e exigencias_saida (anexo de tipo X, campo Y preenchido, checklist completo), conferidas por gatilho no banco em toda mudanca de coluna (tela, API, robo); falha devolve 'trava_coluna: motivo', o robo poe o cartao em 'Bloqueado: motivo' e cria a tarefa de desbloqueio (A11). A trava de dinheiro e PIX de verdade (chave validada, titular = CNPJ, alcada) continua na funcao do sistema dono, nao aqui.

- **Regra:** Robo tenta mover e a trava da coluna falha (A11) → Desbloquear: {motivo} — {cartao} · resp.: responsavel do cartao (ou papel definido na coluna) · prazo: 4 h uteis (proposta) · conclui: por_evento: cartao sai de 'Bloqueado'
- **Rotina/departamento:** Compras/Gravacao (peca piloto), Financeiro (PIX), Estoque e Logistica (volumes, conferencia)
- **Substitui no Bitrix:** Peca piloto com foto (grupo de 6 papeis), PIX so depois da aprovacao (2028), volumes batendo (4578), conferencia (4618)
- **Depende de:** 6 (A-06), 19 (A-19)
- **Pronto quando:** Mover para fora de 'Primeira peca' sem anexo do tipo foto e recusado pela tela, pela API e pelo robo; com a foto passa; campo obrigatorio vazio bloqueia; o motivo aparece no cartao.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:673-697; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:16,65; PROCESSOS-BITRIX24-POR-SISTEMA.md:572,637; tarefas200/regras.json:21; tarefas200/motor-promo-tarefas.md:80

### 26. Criar a tarefa de aprovacao com decisao registrada, pausa e retomada do robo  `A-26`

**Sistema:** promo-tarefas (SQL + motor + painel) · **Tipo:** aprovacao · **Estado:** a construir

Pagamentos, descontos, ferias e emprestimos passam a ter decisao registrada (quem aprovou ou recusou, quando e por que), e o processo para e retoma sozinho conforme a decisao, em vez de mensagem solta. Hoje nao ha status nem papel de aprovador (sql:368-369) e a conclusao 'no_dono' nao tem logica (sql:391-393). A etapa cria o tipo 'aprovacao' com a tabela tarefa_decisoes (decisor, decisao aprovado|recusado|pedir_info, motivo obrigatorio na recusa, data), botoes Aprovar, Recusar e Pedir informacao no painel, e a acao A10 do motor: cria a tarefa, pausa a execucao em 'aguardando decisao' e retoma no ramo aprovado ou recusado. O sistema dono recebe a decisao e e ele quem executa o pagamento ou a liberacao.

- **Quadro:** Aprovacoes (um por sistema) — Para decidir (todo) → Pedido de informacao (waiting) → Decidido (done) → Cancelado (cancelled)
- **Regra:** Robo chega na acao A10 (pedir aprovacao) → Aprovar {objeto} — {valor} · resp.: aprovador definido no robo (papel ou alcada) · prazo: 2 h uteis (RN-16, aprovacao do Finance) · conclui: manual com decisao registrada (aprovar ou recusar com motivo)
- **Regra:** orcamento.pendente_aprovacao → Aprovar desconto — orcamento {n} · resp.: papel: gestor comercial (acima de 15%; margem < 2x exige diretor comercial, RN-04) · prazo: 2 h uteis · conclui: decisao registrada; Gifts recebe e segue
- **Rotina/departamento:** Financeiro (pagamento), Comercial (desconto), DP/RH (ferias, emprestimo)
- **Substitui no Bitrix:** 2 aprovacoes vivas (1270/1272, pagamento > R$ 3.000), revisao 1534, pedido de informacao 4764/4766
- **Depende de:** 19 (A-19), 6 (A-06), 8 (A-08)
- **Pronto quando:** Robo de teste com A10 cria a tarefa e fica pausado; aprovar retoma no ramo aprovado; recusar sem motivo e recusado pelo banco; com motivo retoma no ramo recusado; a decisao aparece no historico e na API.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:368-369,391-393; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:64; PROCESSOS-BITRIX24-POR-SISTEMA.md:166,570,630; tarefas200/regras.json:11; tarefas200/motor-promo-tarefas.md:225

### 27. Aplicar alcada por valor com soma do dia por fornecedor e sem autoaprovacao  `A-27`

**Sistema:** promo-tarefas (resolvedor de alcada) usado pelo Promo Finance V2 · **Tipo:** aprovacao · **Estado:** parcial

O pagamento ao fornecedor vai para quem pode aprovar aquele valor: ate R$ 5.000 o analista financeiro, acima so a coordenadora financeira, somando o que o mesmo fornecedor ja teve aprovado no dia (evita fatiar para fugir da alcada), e quem pediu nao aprova (DD-43). Hoje so da para separar pelo valor do proprio evento com duas regras gt/lte (regras 1a/1b) e responsavel fixo. A etapa cria o resolvedor {tipo:'alcada'} com faixas por papel (tarefa_alcadas: quadro, faixa_min, faixa_max, papel) e soma do dia por chave (fornecedor), mais a segregacao no banco: o decisor nao pode ser o criador nem o solicitante. Pagar (PIX ou boleto, chave validada) continua funcao do Finance, nao do robo.

- **Regra:** pagamento.solicitado (regras 1a/1b) → Pagar fornecedor {f} — OC {n}, parcela {k} · resp.: alcada: analista financeiro ate R$ 5.000; coordenadora financeira acima (soma do dia por fornecedor) · prazo: aprovacao 2 h uteis (RN-16); pagamento no vencimento (prazo_campo) · conclui: por_evento pagamento.efetuado
- **Regra:** triagem.ok do fabricado (regra 24) → Pagar saldo do fabricado — OC {n} (DD-48) · resp.: mesma alcada · prazo: vencimento · conclui: por_evento pagamento.efetuado
- **Rotina/departamento:** Financeiro (Contas a Pagar); Compras como solicitante
- **Substitui no Bitrix:** Aprovacoes 1270/1272 (pagamento acima de R$ 3.000; a regra nova e R$ 5.000, DD-43)
- **Depende de:** 26 (A-26), 8 (A-08)
- **Pronto quando:** Dois pagamentos de R$ 3.000 do mesmo fornecedor no mesmo dia: o segundo vai a coordenadora (soma R$ 6.000); um de R$ 4.000 sozinho vai ao analista; quem solicitou nao consegue aprovar (recusa do banco).
- **Evidência:** tarefas200/regras.json:19; PROCESSOS-BITRIX24-POR-SISTEMA.md:466-468,570; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:16-17,63; promo-tarefas/sql/promo_tarefas_modelo.sql:331-333; tarefas200/motor-promo-tarefas.md:57

### 28. Encadear aprovacoes em sequencia de papeis  `A-28`

**Sistema:** promo-tarefas (motor), usado pelo sistema dono de cada pedido · **Tipo:** aprovacao · **Estado:** a construir

Ferias, emprestimos e as listas 19-27 passam pelo caminho completo (RH -> coordenador -> diretor; coordenador -> RH -> gestor) sem alguem repassar a mao, e uma recusa em qualquer passo encerra a cadeia com o motivo. A etapa acrescenta a acao A10 em modo 'cadeia' (lista ordenada de papeis): a tarefa do passo seguinte so nasce depois da decisao do anterior, os passos ficam ligados por tarefa_mae_id e o historico de decisoes e unico; recusa encerra e avisa o solicitante; o prazo de cada passo segue a regua.

- **Regra:** Pedido de ferias registrado no sistema dono → Aprovar ferias de {colaborador} — passo {k} de 3 · resp.: papeis em sequencia: RH -> coordenador (chefe imediato) -> diretor · prazo: 8 h uteis por passo (proposta) · conclui: decisao registrada; recusa encerra a cadeia
- **Regra:** Pedido de emprestimo registrado no sistema dono → Aprovar emprestimo de {colaborador} — passo {k} de 3 · resp.: papeis em sequencia: coordenador -> RH -> gestor · prazo: 8 h uteis por passo (proposta) · conclui: decisao registrada; recusa encerra a cadeia
- **Rotina/departamento:** DP/RH, coordenacoes e diretoria (listas 19-27)
- **Substitui no Bitrix:** Listas 19-27 e cadeias de ferias e emprestimo do Bitrix
- **Depende de:** 26 (A-26), 8 (A-08)
- **Pronto quando:** Cadeia de 3 passos cria so o 1o; aprovar cria o 2o; recusar no 2o encerra, avisa o solicitante e nao cria o 3o; o historico mostra as decisoes em ordem.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:570,630; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:64; promo-tarefas/sql/promo_tarefas_modelo.sql:389-390

### 29. Avisar o responsavel quando recebe tarefa, e mencionado, recebe comentario ou o prazo chega  `A-29`

**Sistema:** promo-tarefas (SQL notificacoes) + Zapp Web V2 (entrega) · **Tipo:** rotina · **Estado:** parcial

A pessoa fica sabendo na hora quando recebe uma tarefa, e mencionada, recebe comentario ou o prazo chega, no sino do sistema e no Zapp, sem precisar abrir a tela. Hoje so ha o alarme reminder_due do Zapp (useWorkItemNotifications.ts:5-27, depende do notify_due_tasks do hospedeiro) e as mencoes sao gravadas sem aviso (sql:442). A etapa cria tarefa_notificacoes (destinatario, tipo atribuida|mencionado|comentario|prazo|decisao, tarefa, lida_em) alimentada por gatilho, entregue pelo gateway de mensagens do Zapp (A5), com preferencias por tipo; aviso interno fora do expediente fica para a proxima hora util, exceto urgente.

- **Regra:** Tarefa atribuida ou delegada → Aviso 'atribuida a voce' · resp.: novo responsavel · prazo: imediato (dentro do expediente) · conclui: robo
- **Regra:** Comentario com @mencao ou comentario em tarefa → Aviso 'mencionado' / 'novo comentario' · resp.: mencionado; responsavel e observadores (menos quem comentou) · prazo: imediato · conclui: robo
- **Regra:** Lembrete ou prazo da tarefa → Aviso de prazo · resp.: responsavel · prazo: no lembrar_em / no prazo · conclui: robo
- **Rotina/departamento:** Todos
- **Substitui no Bitrix:** Notificacoes de tarefa do Bitrix (atribuida, mencao, comentario, prazo)
- **Depende de:** 6 (A-06), 7 (A-07), 11 (A-11)
- **Pronto quando:** Atribuir tarefa a B gera 1 aviso a B; @B em comentario gera 'mencionado'; comentario avisa responsavel e observadores, nao quem comentou; aviso de tarefa normal gerado as 22h sai as 08h do proximo dia util.
- **Evidência:** promo-tarefas/src/hooks/tasks/useWorkItemNotifications.ts:5-27; promo-tarefas/sql/promo_tarefas_modelo.sql:437-444; tarefas200/rotinas-kanban-automacao.json:269-279; tarefas200/motor-promo-tarefas.md:192,239

### 30. Escalar o atraso pela regua de prazos do responsavel ate a direcao  `A-30`

**Sistema:** promo-tarefas (vigia SQL) + Zapp Web V2 (avisos) · **Tipo:** rotina · **Estado:** parcial

Tarefa que vai vencer avisa o responsavel 2 dias antes; no dia e no dia seguinte avisa tambem o coordenador; com 2 dias de atraso entra a direcao e com 3 vira 'risco iminente' — sozinho, para o atraso nao ser descoberto so na pontuacao. Hoje reguaDoPrazo (prazoUtil.ts:110-129) ja calcula a faixa e quem alertar, mas nada envia; a varredura diaria so publica tarefa.atrasada para pontos (sql:717-796). A etapa cria o vigia de regua no banco (junto do G5 de A-23) que grava a faixa atual na tarefa e, ao mudar de faixa, gera os avisos de A-29 a responsavel, coordenador (papel do time) e direcao, 1 vez por faixa, e marca a etiqueta 'Atrasado'. Fica para o dono decidir se o '+1 dia' pula fim de semana (prazoUtil.ts:105-108 marca NAO VERIFICADO).

- **Regra:** Faixa D-2 (prestes a vencer) → Aviso de prazo · resp.: responsavel · prazo: 2 dias antes do prazo · conclui: robo
- **Regra:** Faixa hoje e vencido (+1) → Aviso de prazo e de atraso · resp.: responsavel + papel coordenador do time · prazo: no dia e no dia seguinte · conclui: robo
- **Regra:** Faixa atrasado (+2), risco iminente (+3), +10, +15, +30 → Aviso de atraso e etiqueta 'Atrasado' · resp.: responsavel + coordenador + direcao · prazo: na entrada de cada faixa · conclui: robo
- **Rotina/departamento:** Todos: regua de prazos de toda tarefa com prazo (responsavel, coordenador, direcao)
- **Substitui no Bitrix:** Robos do Lead (+1 dia -> chefe, +3 dias), 4810 (4 h -> coordenacao; 24 h -> + diretoria), 4852 (responsavel + diretoria)
- **Depende de:** 29 (A-29), 8 (A-08), 23 (A-23)
- **Pronto quando:** Tarefa com prazo hoje gera aviso ao responsavel e ao coordenador uma vez; no +2 a direcao recebe; o vigia rodando 60 vezes na mesma faixa nao duplica; tarefa concluida para de escalar.
- **Evidência:** promo-tarefas/src/hooks/tasks/prazoUtil.ts:105-129; promo-tarefas/sql/promo_tarefas_modelo.sql:717-796; PROCESSOS-BITRIX24-POR-SISTEMA.md:569,633; tarefas200/rotinas-departamentos.json:6; tarefas200/rotinas-kanban-automacao.json:269-279; tarefas200/regras.json:4; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:66

### 31. Ligar subtarefas com progresso, espelho de etapa mae/filha e dependencias  `A-31`

**Sistema:** promo-tarefas (SQL + motor + painel) · **Tipo:** motor · **Estado:** parcial

A tarefa grande (pedido) mostra o andamento das partes (itens, O.S.) e a etapa da mae acompanha a das filhas, como a arte que andava no orcamento (4558->4508) e as 10 'Atualizar Etapas' da gravacao; e uma tarefa pode ficar 'bloqueada por' outra. Hoje tarefa_mae_sistema e tarefa_mae_id existem sem logica (sql:389-390) e nao ha dependencia. A etapa liga tarefa_mae_id (mesmo sistema ou outro, via tarefa.atualizada): o painel mostra as filhas com barra de progresso (concluidas/total); o quadro configura o espelho ('todas as filhas em done -> mae vai para X'; 'filha entra em Y -> mae vai para Z'); e nasce tarefa_dependencias (tarefa, bloqueada_por) com trava: nao vai para doing enquanto a bloqueadora estiver aberta, e a dependente e avisada quando ela fecha.

- **Regra:** Ultima tarefa filha vai para done → Mover a tarefa mae para a coluna configurada no espelho · resp.: motor · prazo: imediato · conclui: robo
- **Regra:** Tarefa bloqueadora concluida → Aviso 'liberada para comecar' · resp.: responsavel da tarefa dependente · prazo: imediato · conclui: robo
- **Rotina/departamento:** Comercial (pedido x itens), Criacao (arte x orcamento), Gravacao (estudio x planejamento)
- **Substitui no Bitrix:** 4558->4508 (arte -> orcamento), 10 'Atualizar Etapas' da gravacao (estudio -> planejamento), Visao 360o
- **Depende de:** 19 (A-19), 18 (A-18)
- **Pronto quando:** Concluir a ultima filha move a mae para a coluna configurada uma vez; filha em outro sistema atualiza a mae; tarefa bloqueada nao vai para Fazendo (recusa citando a bloqueadora) e libera quando ela fecha.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:377-379,389-390; PROCESSOS-BITRIX24-POR-SISTEMA.md:175,319,573,639; tarefas200/rotinas-kanban-automacao.json:257-267; tarefas200/motor-promo-tarefas.md:228-229

### 32. Gerar tarefas recorrentes no banco e cadencias que param por evento  `A-32`

**Sistema:** promo-tarefas (SQL gerador no vigia) · **Tipo:** rotina · **Estado:** parcial

Rotinas fixas por cargo (conferencias diarias, fechamentos semanais, relatorios mensais) nascem sozinhas. O follow-up de orcamento segue a cadencia combinada: 4 h, 24 h e 48 h; aviso no 5o dia; para no 7o ou quando o pedido e formalizado. Hoje a recorrencia e so a peca recorrencia.ts:1-92 (regra diaria/semanal/mensal, proximo prazo e chave da ocorrencia). Ela usa recurrence_rule e parent_recurrence_id, colunas que a tabela tarefas nao tem (workItemExtra.types.ts:25-28), e nao ha gerador. A etapa cria tarefa_recorrencias (serie, regra restrita diaria/semanal/mensal, proxima_em, responsavel por papel, quadro/coluna, ativa) e o gerador no vigia. A chave recorrencia:{serie}:{dia} e gravada pela funcao, porque a policy do app exige chave nula (sql:1153-1156). Cria tambem o tipo 'cadencia' (passos em horas uteis, aviso e evento de parada). E converte os position_task_templates do Task Gifts em series no sistema dono do cargo.

- **Regra:** orcamento.enviado (regra 8, cadencia) → Follow-up do orcamento {n} — toque {k} · resp.: campo closer · prazo: 4 h, 24 h e 48 h uteis; aviso no 5o dia (RN-05) · conclui: para no 7o dia ou por_evento pedido.formalizado
- **Regra:** Serie recorrente do cargo (diaria, semanal ou mensal) → Rotina do cargo {nome} — {data} · resp.: papel do cargo · prazo: conforme o modelo da serie · conclui: manual
- **Rotina/departamento:** Todos (recorrentes por cargo); Comercial (follow-up de proposta)
- **Substitui no Bitrix:** Robos do Lead (1 dia / 3 dias); recorrentes hoje no Task Gifts (position_task_templates, parado) e no Champions (task_assignments.recurrence_rule)
- **Depende de:** 23 (A-23), 8 (A-08)
- **Pronto quando:** Serie semanal de segunda gera 1 tarefa por segunda, pula feriado para o proximo dia util e nao duplica; a cadencia de orcamento.enviado gera os toques em 4/24/48 h, avisa no 5o dia e encerra no 7o ou ao chegar pedido.formalizado.
- **Evidência:** promo-tarefas/src/hooks/tasks/recorrencia.ts:4-92; promo-tarefas/src/hooks/tasks/workItemExtra.types.ts:25-28; promo-tarefas/sql/promo_tarefas_modelo.sql:356-404,1153-1156; PROCESSOS-BITRIX24-POR-SISTEMA.md:139; tarefas200/rotinas-kanban-automacao.json:293-303; tarefas200/rotinas-jornada-1.json:1538; tarefas200/regras.json:12

### 33. Oferecer modelos de tarefa ao criar a mao  `A-33`

**Sistema:** promo-tarefas (SQL + NewTaskDialog/QuickAdd + tela de configuracao) · **Tipo:** tela · **Estado:** parcial

Quem cria tarefa a mao escolhe um modelo ('Homologar fornecedor', 'Pedir informacao a vendas') e a tarefa nasce com titulo, checklist, quadro, prazo em horas uteis e responsavel por papel, sem digitar tudo. Hoje modelo so existe dentro de regra (titulo_modelo, checklist_modelo; sql:325-336) e o NewTaskDialog nao oferece modelo. A etapa cria tarefa_modelos (sistema, quadro, nome, titulo, descricao, checklist, SLA, responsavel, etiquetas, ativo), editavel na tela de A-12, e um seletor 'Usar modelo' no NewTaskDialog e no QuickAdd; o prazo nasce travado pela regra 0.15.1 e a tarefa criada para si continua sem ponto.

- **Rotina/departamento:** Todos; coordenacoes mantem os modelos do time
- **Substitui no Bitrix:** Modelos de tarefa do Bitrix; pedidos de informacao recorrentes da Coord. Gravacao (vendas 28, arte-final 9, compras 8)
- **Depende de:** 7 (A-07), 12 (A-12)
- **Pronto quando:** Criar a partir do modelo preenche titulo, checklist obrigatorio e prazo em horas uteis; o usuario edita antes de salvar; modelo inativo nao aparece.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:325-336; promo-tarefas/src/components/tasks/shared/NewTaskDialog.tsx:21-40,282,345; tarefas200/rotinas-kanban-automacao.json:305-315; tarefas200/motor-promo-tarefas.md:230

### 34. Mostrar a visao do time, a fila sem dono e a visao do chefe  `A-34`

**Sistema:** promo-tarefas (front) + promo-acessos (acesso_pode) · **Tipo:** tela · **Estado:** parcial

O coordenador ve o que o time tem aberto, o que esta sem dono e o que esta atrasado por pessoa; o diretor ve os departamentos; hoje a tela so mostra o que a propria pessoa criou (supabaseConversationTasks.ts:47). A etapa acrescenta os escopos 'Minhas', 'Do meu time', 'Fila sem dono' e 'Da minha equipe' nos 3 modos, pela fonte de A-01 com tarefas_pode (sql:84-99) e, para departamento inteiro e diretoria, o acesso_pode do promo-acessos (sql:60-64); 'Pegar para mim' na fila; raias por responsavel (quadroAvancado.ts:23-214) e resumo por pessoa (paradas, em execucao, concluidas, pendencias). Prazo travado continua: o chefe muda o prazo, o colega nao.

- **Regra:** Tarefa entra na fila do time sem dono → 'Pegar para mim' na fila (a tarefa ja existe) · resp.: membro do time que pega; coordenador distribui quando ninguem pega · prazo: SLA da propria tarefa · conclui: manual
- **Rotina/departamento:** Coordenacoes e diretoria (acompanhar), todos (fila do time)
- **Substitui no Bitrix:** Visao de tarefas do departamento e dos subordinados no Bitrix; resumo por pessoa e departamento das planilhas do dono ('Pipelines - Tarefas')
- **Depende de:** 1 (A-01), 8 (A-08)
- **Pronto quando:** Coordenador ve as tarefas do time e a fila sem dono; colaborador comum nao ve tarefa de colega fora da fila; 'Pegar para mim' grava o responsavel e tira da fila; diretor com acesso de departamento ve todos os times dele.
- **Evidência:** promo-tarefas/src/adapters/supabaseConversationTasks.ts:47; promo-tarefas/sql/promo_tarefas_modelo.sql:60-64,84-99,408-411; promo-tarefas/src/hooks/tasks/quadroAvancado.ts:23-214; tarefas200/rotinas-departamentos.json:6; tarefas200/motor-promo-tarefas.md:242

### 35. Criar raia e agenda por maquina ou recurso  `A-35`

**Sistema:** promo-tarefas (front + SQL tarefa_recursos), conflito de horario no sistema dono (Fast) · **Tipo:** kanban · **Estado:** parcial

A gravacao enxerga o quadro por maquina (quem esta em qual laser hoje) e a agenda mostra a ocupacao de cada recurso, evitando dois trabalhos na mesma maquina no mesmo horario. Hoje recurso_id, inicio_previsto e fim_previsto existem sem UI nem logica (sql:377-379) e as raias so tem responsavel, prioridade e time (quadroAvancado.ts:23). A etapa acrescenta o modo de raia 'recurso', a tabela tarefa_recursos (sistema, nome, tipo maquina|sala|veiculo, ativo) espelhando o cadastro do dono, e a Agenda por recurso; o conflito de horario e checado pela funcao do sistema dono (Fast: agendar_maquina com check_job_overlap), nao pelo modulo.

- **Quadro:** Exemplo de teste: Gravacao com raias por maquina — Agendado (todo) → Gravando (doing) → Aguardando material (waiting) → Gravado (done)
- **Regra:** Agendar gravacao (regra 25) → Reservar maquina e horario na agenda do recurso · resp.: papel: planejador da gravacao · prazo: NAO VERIFICADO · conclui: por_evento: funcao agendar_maquina do Fast confirma
- **Rotina/departamento:** Gravacao (maquinas e estacoes), Logistica (veiculos)
- **Substitui no Bitrix:** Agenda dos estudios/maquinas da gravacao (data agendada); 50 estacoes do Booking a cadastrar em machines
- **Depende de:** 3 (A-03), 1 (A-01)
- **Pronto quando:** Quadro com raia por recurso mostra uma faixa por maquina com os cartoes do dia; a agenda por recurso mostra blocos inicio-fim; agendar sobreposto devolve o bloqueio da funcao do dono.
- **Evidência:** promo-tarefas/sql/promo_tarefas_modelo.sql:377-379,403; promo-tarefas/src/hooks/tasks/quadroAvancado.ts:23; PROCESSOS-BITRIX24-POR-SISTEMA.md:634; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:79; tarefas200/rotinas-kanban-automacao.json:329-339; tarefas200/motor-promo-tarefas.md:251

### 36. Transferir as tarefas abertas quando a pessoa sai, muda de cargo ou sai de férias com substituto  `A-36`

**Sistema:** promo-tarefas (SQL tarefas_processar_evento) + Departamento Pessoal V3 (colaborador.desligado, colaborador.atualizado, ausência aprovada) · **Tipo:** motor · **Estado:** parcial

Um só mecanismo trata três casos: desligamento (as tarefas vão para o chefe imediato ou a fila do time), troca de cargo ou departamento (as tarefas do papel antigo voltam à fila do time antigo e a carteira segue a regra do Singu) e férias ou licença (o substituto recebe as tarefas com prazo e elas voltam sozinhas ao titular). No Bitrix, quem mudava de departamento obrigava a salvar os cartões de novo. Efeito: nenhuma tarefa fica parada com quem não está mais no posto.

- **Regra:** colaborador.desligado → Redistribuir as tarefas abertas de {pessoa} · resp.: chefe imediato (papel, A-08); sem chefe, fila do time · prazo: 1 dia útil (proposta) · conclui: robo (reatribui; o que exige decisão fica com o chefe)
- **Regra:** colaborador.atualizado com cargo ou departamento novo → Devolver à fila do time antigo as tarefas do papel anterior · resp.: fila do time antigo (coordenador confirma) · prazo: minutos (automático) · conclui: robo
- **Regra:** ausência aprovada com substituto (B6-05) → Atribuir ao substituto as tarefas de {titular} até {data_fim} · resp.: substituto indicado na ausência · prazo: no início da ausência · conclui: robo (devolve ao titular no fim)
- **Rotina/departamento:** Departamento Pessoal / TI: Acessos – troca de cargo/departamento e férias com substituto; Desligamento
- **Substitui no Bitrix:** nenhuma (no Bitrix a mudança de departamento exige salvar os cartões de novo, L4, e o acesso não tem prazo, L7)
- **Depende de:** 8 (A-08), 34 (A-34), 138 (B6-03), 140 (B6-05)
- **Pronto quando:** Ensaio com 3 pessoas (desligar, trocar de departamento, férias com substituto): nenhuma tarefa aberta fica com quem saiu; o substituto deixa de ver as tarefas no dia seguinte ao fim da ausência; cada transferência aparece no histórico da tarefa.
- **Evidência:** rotinas-kanban-automacao.json:365-374 (GESTAO-DE-ACESSOS.md:395-396,148,151); rotinas-departamentos.json:83 (Férias: redistribuição [PARCIAL]) e :85 (Desligamento); contratos/registro.json (colaborador.desligado, colaborador.atualizado)

### 37. Montar 'Minhas tarefas' no Zapp com todas as origens e 'Abrir no sistema'  `A-37`

**Sistema:** Zapp Web V2 (com promo-tarefas vendor) · **Tipo:** tela · **Estado:** parcial

Cada colaborador ve num lugar so todas as suas tarefas de todos os sistemas (Finance, Supply, Champions...), com seletor de origem, e edita o que e livre; o que e travado (aprovar pagamento, credito, desconto, recebimento, primeira peca, NF, prazo da regra) aparece com cadeado e o botao 'Abrir no sistema'. A etapa usa no Zapp o mesmo componente, lendo conversation_tasks com as colunas da sincronia (A-18): seletor 'Todos / Finance / Supply / ...', selo do sistema, link_dono, 'Duplicar para mim' (copia pessoal com sistema_dono = zapp) e 'Replicar' para outro time (cria filha com tarefa_mae_*). Aprovacoes pendentes ficam num grupo proprio no topo; a tarefa pessoal continua como hoje (origem propria, sem ponto).

- **Quadro:** Minhas tarefas (pessoal, todas as origens) — Caixa de entrada (backlog) → A fazer (todo) → Fazendo (doing) → Aguardando (waiting) → Concluido (done)
- **Regra:** Manual: 'Replicar' a partir da conversa ou de uma tarefa → Tarefa filha no time de destino (chave = conversa, mensagem, destino, texto) · resp.: fila ou papel do time de destino · prazo: SLA da regra do destino · conclui: conforme a regra do destino
- **Rotina/departamento:** Todos os colaboradores (Minhas tarefas); atendente (conversa -> tarefa)
- **Substitui no Bitrix:** 'Minhas tarefas' unica do Bitrix; robos 4556, 4566, 4602 (Whatcrm/e-mail)
- **Depende de:** 18 (A-18), 26 (A-26), 31 (A-31)
- **Pronto quando:** Usuario com tarefas em 3 sistemas ve as 3 com o seletor; editar titulo de tarefa livre sincroniza com o dono; tarefa de aprovacao mostra cadeado e 'Abrir no sistema' leva ao cartao certo; tarefa pessoal nao pontua.
- **Evidência:** tarefas200/rotinas-kanban-automacao.json:245-267; tarefas200/rotinas-departamentos.json:4; tarefas200/rotinas-decisoes.json:4-21; ECOSSISTEMA/anexos/TAREFAS-KANBAN-CALENDARIO.md:208-274; tarefas200/motor-promo-tarefas.md:248

### 38. Ampliar a API de tarefas e dar etiquetas, busca, exportacao e campos proprios por quadro  `A-38`

**Sistema:** promo-tarefas (edge tarefas-api + SQL + front) · **Tipo:** integracao · **Estado:** parcial

Outros sistemas e o Zapp passam a criar tarefa, comentar, marcar checklist, delegar e mover pela API assinada (hoje so listar e atualizar), e o time ganha etiquetas, busca global, exportacao CSV/Excel e ate 10 campos proprios por quadro (ex.: 'numero da OC', 'cliente'). Muda api.ts:5-7,35-55 com as acoes criar (chave de idempotencia obrigatoria), comentar, checklist.marcar, delegar, mover, listar_fila e listar_quadro; tarefas_api_atualizar (sql:1023-1073) passa a aceitar etiquetas; a tela usa etiquetas text[] (sql:372) com filtro; exportar respeita filtros e RLS; nascem tarefa_campos (quadro, chave, rotulo, tipo texto|numero|data|lista, obrigatorio, editavel_por_robo) e tarefas.campos. Calculo e numeracao continuam do sistema dono: campo proprio e so registro.

- **Rotina/departamento:** TI/integracoes; todos (etiquetas Urgente/Alta/Atrasado/Evento, busca e exportacao)
- **Substitui no Bitrix:** API de tarefas do Bitrix, tags e exportacao; campos personalizados das SPAs como especificacao (DD-91)
- **Depende de:** 6 (A-06), 7 (A-07), 12 (A-12), 18 (A-18)
- **Pronto quando:** 'criar' duas vezes com a mesma chave cria 1 tarefa; 'comentar' e 'delegar' gravam historico; etiqueta filtra na tela; exportar CSV traz so o que o usuario ve; campo proprio obrigatorio vazio bloqueia a coluna que o exige.
- **Evidência:** promo-tarefas/edge/_shared/promo-tarefas/api.ts:5-7,35-55; promo-tarefas/sql/promo_tarefas_modelo.sql:359,372,1023-1073,1077-1102; tarefas200/rotinas-departamentos.json:6; tarefas200/motor-promo-tarefas.md:133,236,243,250


---

## Bloco B1 — Comercial e cadastro: Singu V2, Promo Champions V2.1, Sales Machine V1 e Promo Lux V2

_Trazer para as tarefas do Singu e do Champions tudo o que hoje vive no Lead, no Negocio (funis 30, 0, 42), nas SPAs de cadastro e nos BizProcs de carteira do Bitrix, mais as rotinas comerciais documentadas. Quadros: Singu 'Cadastro e homologacao' e 'Carteira'; Champions 'Leads', 'Funil de vendas' e 'Pedido' (espelho ate a producao), com regras gatilho->tarefa, SLA RN-16 e cadencias. Sales Machine e Lux entram so onde geram trabalho para pessoa (aprovacao de mensagem de IA, handoff, revisao de fila de enriquecimento). Peso maior no Champions (~13), Singu (~7), Sales Machine (~2), Lux (~1)._

### 39. Semear o quadro 'Cadastro' do Singu e a regra de entrada de empresa nova  `B1-01`

**Sistema:** Singu V2 · **Tipo:** kanban · **Estado:** a construir

Toda empresa nova (vinda do Lux, do site ou digitada) vira um cartão no quadro 'Cadastro' do time Inteligência/Cadastro, no lugar do item da SPA 1316. A consulta à Receita/CNPJá é uma função do Singu (consultar_cnpj, a construir), não uma coluna de trabalho manual: a pessoa só confere o resultado e completa a ficha mínima. Os decisores que hoje vivem na SPA Stakeholders 1328 chegam pelo Lux (DD-46) e entram como item do checklist do mesmo cartão. Efeito: nenhuma empresa se perde na entrada e o rodízio só recebe empresa com ficha completa.

- **Quadro:** Cadastro — A cadastrar (backlog) → Validar dados (CNPJá/Receita) (doing) → Duplicidade / pendência (waiting) → Cadastrado (done) → Já existia (cancelled)
- **Regra:** empresa.icp_captada (evento #2 do Lux, A CONSTRUIR) ou cadastro manual / pelo site → Cadastrar empresa {nome}, com checklist obrigatório da ficha mínima para o rodízio (CNPJ, razão social, fantasia, endereço IBGE, telefone, e-mail, site, CNAE, grupo econômico, logo e cores, ao menos 1 decisor de Compras/Marketing/RH; fonte e data de cada dado) · resp.: fila do time Inteligência de Dados, em rodízio entre os analistas · prazo: não definido pelo dono (a doc só tem o indicador diário cadastros / empresas analisadas) · conclui: manual; o checklist obrigatório trava o fim; ao concluir o Singu emite empresa.criada / cliente.atualizado (#3)
- **Regra:** robô ao entrar em 'Validar dados': consultar_cnpj falha ou não confirma o CNPJ → Confirmar CNPJ na Receita por nome+cidade ou nome+telefone (sem sobrescrever nome e 'Sobre'; só a matriz, salvo pedido de filial) · resp.: analista de Inteligência de Dados dono do cartão · prazo: não definido · conclui: manual
- **Regra:** decisores do Oráculo chegam do Lux para a empresa (antiga SPA 1328) → Item 'Conferir decisores (só dado profissional, trava K4)' no checklist do cartão · resp.: analista de Inteligência de Dados · prazo: dentro do prazo do cartão · conclui: manual (item do checklist)
- **Rotina/departamento:** Comercial - Inteligência de Dados: captação e qualificação de empresas ICP e cadastro manual em 7 passos (P01)
- **Substitui no Bitrix:** SPA 1316 Cadastro de Empresas, funil 278 'Cadastro | Empresas | CNPJá' (Filtro | Seleção -> Automação | CNPJá -> Validação | Dados -> Verificar | Duplicidade -> Cadastrado | Realizado -> Empresa | Já Constava no CRM); BizProc 4482/4484/4486 'Automação | CNPJá'; SPA 1328 Stakeholders funil 284; n8n 44/45/46 e 68
- **Depende de:** 1 (A-01), 2 (A-02), 3 (A-03), 6 (A-06), 9 (A-09), 13 (A-13), 17 (A-17), 19 (A-19)
- **Pronto quando:** No Singu existe o quadro 'Cadastro' com as 5 colunas; criar uma empresa de teste à mão e outra por empresa.icp_captada simulado gera um cartão em 'A cadastrar' na fila do time, e o cartão não passa para 'Cadastrado' enquanto houver item obrigatório da ficha pendente.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:44-62; sistemas-lote-2.json:398-418,433-448; rotinas-kanban-automacao.json:209-219; rotinas-jornada-1.json:4-29,1473-1493; rotinas-departamentos.json:12-13; rotinas-n8n.json:427-446; /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:673-697

### 40. Transformar duplicidade, divergência, cooperativas e pedido de titular em tarefas do cadastro  `B1-02`

**Sistema:** Singu V2 · **Tipo:** regra · **Estado:** a construir

Quando o Singu acha uma empresa parecida (CNPJ com ou sem pontuação, nome no CRM ou razão social), o cartão vai para 'Duplicidade / pendência' com tarefa de decisão, em vez de gravar em silêncio (hoje há 221 CNPJs repetidos). Divergência de CNPJ já gravado e conflito entre fontes viram revisão humana (trava K1: CNPJ nunca é sobrescrito). Mudança em massa na hierarquia de cooperativas só anda com simulação e aprovação. O pedido de titular de dados (LGPD) entra pelo Singu como tarefa com prazo, mas só é ligado depois da decisão do dono DD-108/DD-51.

- **Quadro:** Cadastro — Duplicidade / pendência (waiting) → Cadastrado (done) → Já existia (cancelled)
- **Regra:** ao gravar, a busca por CNPJ (com e sem máscara), nome no CRM ou razão social acha registro existente → Verificar duplicidade de {empresa}: mesclar (merge_records_atomically) ou marcar 'Já existia'; achou cliente existente só completa, sem trocar vendedor · resp.: fila do time Inteligência de Dados · prazo: não definido · conclui: manual; 'Já existia' exige motivo 'duplicado' de lista fechada
- **Regra:** CNPJ já gravado diverge da Receita ou fontes se contradizem → Revisar divergência de CNPJ / conflito de fontes de {empresa} · resp.: analista de Inteligência de Dados · prazo: não definido · conclui: manual com resultado registrado
- **Regra:** empresa cadastrada com papel cliente/fornecedor/transportadora → Confirmar papel da empresa {empresa} · resp.: coordenador da área do papel (comercial, compras ou logística), por papel · prazo: não definido · conclui: manual
- **Regra:** pedido de alteração em massa na hierarquia de cooperativas (Confederação -> Central -> Singular -> PAC) → Aprovar alteração em massa de cooperativas após simulação · resp.: coordenador comercial · prazo: não definido · conclui: aprovação registrada (aprovar/recusar com motivo)
- **Regra:** pedido de titular de dados (LGPD) recebido no Singu (só depois da decisão DD-108/DD-51) → Responder pedido do titular {pessoa}: juntar respostas de Champions, Zapp, Finance e Loggi, bloquear/mascarar o que a lei exigir (mantendo CNPJ e NF) e responder com registro · resp.: encarregado de dados (DPO), cargo ainda a nomear (DD-108) · prazo: 15 dias corridos · conclui: manual com checklist obrigatório
- **Rotina/departamento:** Comercial - Inteligência de Dados: deduplicação e qualidade cadastral, hierarquia de cooperativas e grupos econômicos; LGPD (TI/encarregado)
- **Substitui no Bitrix:** SPA 1316 etapas 'Verificar | Duplicidade' e 'Empresa | Já Constava no CRM'; robô/n8n 'Worker - Acha empresa com mesmo nome' (n8n 7 e 294); relatório hierárquico de cooperativas (robôs/n8n)
- **Depende de:** 39 (B1-01), 4 (A-04), 8 (A-08), 26 (A-26)
- **Pronto quando:** Cadastrar uma empresa com CNPJ já existente (com e sem pontuação) gera tarefa 'Verificar duplicidade' com o cartão em 'Duplicidade / pendência' e nada é gravado por cima; a mudança em massa de cooperativas não executa sem a aprovação registrada; a regra de pedido de titular existe desligada e marcada como dependente da DD-108.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:52-62; sistemas-lote-2.json:398-432,561-574; rotinas-jornada-1.json:4-29; rotinas-departamentos.json:13; rotinas-n8n.json:427-446; regras.json:29; /home/user/adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/capitulos/10-DECISOES-E-GLOSSARIO.md:202; /home/user/adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:478

### 41. Montar o quadro de homologação de fornecedor, transportadora e motorista depois da decisão do dono  `B1-03`

**Sistema:** Singu V2 ou Promo Supply V2 / Loggi Flow V2 (destino pendente) · **Tipo:** kanban · **Estado:** decisão pendente do dono

Fornecedor ou transportadora nova só recebe cotação, ordem e pagamento depois de homologado, regra que o Bitrix nunca exigiu; o checklist obrigatório do motor já cobre a checagem. Porém a documentação se contradiz sobre onde isso mora: 2212/1632 e 1806/826 (Singu x Supply) e Validação | Transporte 1810 (Singu x Loggi). Esta etapa não inventa o destino: fica parada até o dono decidir; a recomendação da seção 4.2 é tarefa no Supply e resultado gravado no Singu.

- **Quadro:** Homologação de fornecedor / transportadora / motorista — Validar (todo) → Em checagem (doing) → Risco de fraude (waiting) → Homologado (done) → Não homologado (cancelled)
- **Regra:** fornecedor.criado (evento A CONSTRUIR) → Homologar fornecedor {nome}, com checklist obrigatório: Receita, Escavador, consulta financeira, Street View, Google, Reclame Aqui, visita presencial · resp.: fila do time Compras (decide o coordenador de compras ou o diretor comercial, DD-43) · prazo: NÃO VERIFICADO (a doc não define) · conclui: manual; o checklist obrigatório trava o fim
- **Regra:** transportadora ou motorista novo antes da 1a contratação → Homologar transportadora/motorista {nome}: documentos, videochamada, restrições jurídicas e financeiras, placa; resultado 'Validada' ou 'Risco de fraude' · resp.: fila do time do sistema escolhido pelo dono (Logística ou Cadastro) · prazo: NÃO VERIFICADO · conclui: manual com checklist obrigatório
- **Regra:** robô por tempo: homologação provisória (até R$ 5.000, 1 compra, aval do diretor) completa 15 dias → Concluir homologação de {fornecedor} ou bloquear · resp.: coordenador de compras · prazo: no 15o dia · conclui: manual; sem conclusão o fornecedor fica bloqueado
- **Rotina/departamento:** Compras (homologação) e Logística (transportadora/motorista); ficha de fornecedor e transportadora
- **Substitui no Bitrix:** SPAs Fornecedores 1320 e Transportadoras 1324; funil 1632 da SPA 2212; funil 826 da SPA 1806 'Prospecção | Fornecedores' (10 etapas de validação); Validação | Transporte 1810; n8n N2-139 Escavador fornecedor, 160 e 223 (transportadoras)
- **Depende de:** 4 (A-04), 6 (A-06), 16 (A-16), 23 (A-23), 25 (A-25)
- **Pronto quando:** Existe a decisão do dono registrada sobre o sistema de 2212/1632, 1806/826 e 1810; depois dela, cadastrar um fornecedor de teste cria a tarefa 'Homologar fornecedor' no quadro do sistema escolhido e o cartão não chega a 'Homologado' com item do checklist pendente.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:50,64-71,606-607; sistemas-lote-2.json:514-530; rotinas-departamentos.json:39,48; rotinas-kanban-automacao.json:209-219; rotinas-jornada-1.json:1473-1493 (linha 1490: n8n N2-139 Escavador fornecedor); rotinas-n8n.json:520-535 (n8n 160 e 223); /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:673-697

### 42. Validar a troca de chave PIX do fornecedor por videochamada no Singu  `B1-04`

**Sistema:** Singu V2 · **Tipo:** regra · **Estado:** parcial

A chave PIX do fornecedor é do Singu (DD-120): quando o fornecedor pede troca, a chave fica bloqueada 24 h e nasce uma tarefa de videochamada gravada, com titular = CNPJ, e a gravação fica para sempre na ficha (DD-43). Só depois o Singu publica a chave validada (ou bloqueada) para o Finance pagar. Já existem a tabela de contas PIX no Singu (parcial) e os eventos fornecedor.chave_pix.validada/bloqueada no registro; quem faz a videochamada (Compras ou Financeiro) ainda é decisão pendente DEC-19. Efeito: acaba o defeito do Bitrix que validava todas as chaves de uma vez.

- **Quadro:** Cadastro — Duplicidade / pendência (waiting) → Cadastrado (done)
- **Regra:** fornecedor pede troca de chave PIX (campo muda; evento fornecedor.chave_pix.trocada #44, A CONSTRUIR); robô espera 24 h → Validar chave PIX de {fornecedor} por videochamada, com checklist obrigatório: 24 h cumpridas, titular = CNPJ, gravação anexada, quem e quando · resp.: Compras (recomendação da DEC-19, pendente), com conferência do Financeiro · prazo: abre ao fim das 24 h de bloqueio; prazo da videochamada não definido · conclui: manual com anexo obrigatório; aprovada emite fornecedor.chave_pix.validada, recusada emite fornecedor.chave_pix.bloqueada
- **Rotina/departamento:** Compras / Financeiro: validação e troca da chave PIX do fornecedor (DD-43, DD-120)
- **Substitui no Bitrix:** BizProc 4764/4766 chamando o n8n 'PIX - Validação' (com defeito: valida todas as chaves); chave validada pela TI no Bitrix
- **Depende de:** 39 (B1-01), 16 (A-16), 23 (A-23), 25 (A-25), 26 (A-26)
- **Pronto quando:** Trocar a chave de um fornecedor de teste deixa a chave bloqueada por 24 h, cria a tarefa de videochamada, não deixa concluir sem a gravação anexada e, ao concluir, publica fornecedor.chave_pix.validada uma única vez.
- **Evidência:** sistemas-lote-2.json:531-546; rotinas-kanban-automacao.json:209-219,341-350; rotinas-decisoes.json:121-141; PROCESSOS-BITRIX24-POR-SISTEMA.md:66-71; /home/user/promo-tarefas/contratos/registro.json:127-146

### 43. Semear o quadro 'Carteira' com rodízio, proteção de 20 empresas e avisos 90/60/30/15 dias  `B1-05`

**Sistema:** Singu V2 · **Tipo:** kanban · **Estado:** parcial

Cada empresa da carteira vira um cartão que anda sozinho entre Prospect, Em rodízio, Protegida, Proteção vencendo e Ex-cliente, seguindo a DD-41/RN-03: teto de 100 por semana, 6 meses para ativar, 20 protegidas por 6 meses. A 90, 60, 30 e 15 dias do fim da proteção nasce a tarefa 'Proteger cliente' para o closer dono. O rodízio, o histórico e 'o contato herda o dono' (BizProc 4488, 4490, 4738) são regra de dado do Singu, não tarefa; a função de rodízio já existe no Singu mas sem teste e fora da DD-41. Efeito: o vendedor é avisado antes de perder o cliente e nenhum robô troca vendedor (trava K2).

- **Quadro:** Carteira — Prospect (backlog) → Em rodízio (todo) → Na carteira, protegida (doing) → Proteção vencendo (waiting) → Ex-cliente / volta ao rodízio (done)
- **Regra:** robô por data: faltam 90, 60, 30 e 15 dias para a proteção vencer (avisos do evento #40, A CONSTRUIR) → Proteger cliente {empresa} (regra 'Proteger cliente' da fila 32-41, P45) · resp.: closer dono da carteira lido do Singu · prazo: até a data de vencimento da proteção · conclui: por_evento: compra registrada (registrar_pedido_erp) zera o relógio; ou manual com resultado
- **Regra:** singu.carteira.transferida (rodada semanal do rodízio) → Primeiro contato com {empresa} recebida no rodízio · resp.: novo closer dono da carteira · prazo: 7 dias (prazo atual do Singu) · conclui: por_evento interacao.registrada da empresa
- **Regra:** primeira rodada do rodízio e renovação semestral → Escolher as 20 empresas protegidas (closer) e 'Aprovar a primeira distribuição do rodízio' (coordenador comercial) · resp.: closer; coordenador comercial na aprovação · prazo: não definido · conclui: manual; aprovação registrada
- **Rotina/departamento:** Comercial - Closer e coordenação comercial: rodízio de carteira, proteção e avisos de saída, recompra (P02, P45)
- **Substitui no Bitrix:** BizProc 4488 rodízio (n8n 242 'Rodízio de Cliente'), 4490 histórico, 4738 contato herda o dono (regras de dado, não tarefa); robô 'Mensagem Rodízio de Clientes Anual' (n8n 190/N2-159, contra a DD-41); campo 'Responsável atual / Histórico carteira comercial' da Empresa
- **Depende de:** 2 (A-02), 10 (A-10), 13 (A-13), 23 (A-23), 26 (A-26), 32 (A-32)
- **Pronto quando:** Uma empresa de teste com proteção vencendo em 90 dias gera a tarefa 'Proteger cliente' ao closer dono; os avisos de 60, 30 e 15 dias aparecem sem duplicar; a simulação de rodízio respeita o teto de 100 por semana e nenhum robô troca o vendedor fora do rodízio.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:49,73-75; sistemas-lote-2.json:466-486; rotinas-kanban-automacao.json:221-231,341-350; rotinas-jornada-1.json:30-59,1257-1278,1494-1509; rotinas-jornada-2.json:679-700; rotinas-decisoes.json:460-480; rotinas-n8n.json:502-519; regras.json:10,29

### 44. Responder 'esta empresa já tem dono?', decidir disputas e redistribuir carteira por tarefa  `B1-06`

**Sistema:** Singu V2 · **Tipo:** regra · **Estado:** a construir

Antes do primeiro contato o vendedor consulta o Singu, que responde livre / com dono / em orçamento e reserva a empresa livre (função, não tarefa); só listas grandes viram tarefa do coordenador. Disputa de carteira, carteira de quem saiu ou entrou de férias e empresa cadastrada por vendedor que ficou 6 meses sem venda viram tarefas com prazo. A lista de prospecção em lotes de 50, feita à mão hoje, vira rotina enquanto o rodízio não distribui sozinho. Efeito: acaba a checagem manual no coordenador e a briga por cliente tem prazo e registro.

- **Quadro:** Carteira — Prospect (backlog) → Em rodízio (todo) → Na carteira, protegida (doing)
- **Regra:** consulta de disponibilidade por lista grande (feira, indicação) → Checar lista de {n} empresas antes do contato · resp.: coordenador comercial · prazo: antes do primeiro contato · conclui: manual
- **Regra:** dois vendedores reclamam a mesma empresa → Decidir disputa de carteira de {empresa} (vale o 1o contato registrado; comissão não se divide, plano-D39) · resp.: coordenador comercial · prazo: 24 h · conclui: aprovação registrada com motivo
- **Regra:** colaborador.desligado (já no registro) ou férias/licença do vendedor → Redistribuir carteira, tarefas, ramal e WhatsApp de {vendedor} (ou escolher substituto e devolver na volta) · resp.: coordenador comercial · prazo: 48 h (RN-19) · conclui: manual
- **Regra:** empresa cadastrada por vendedor completa 6 meses sem venda → Dizer se {empresa} é ICP (reprovada sai do rodízio com motivo; aprovada vai ao rodízio) · resp.: analista de Inteligência de Dados · prazo: 7 dias · conclui: manual com resultado
- **Regra:** agenda semanal enquanto o rodízio não distribui sozinho → Montar e distribuir lotes de 50 empresas por vendedor (maior capital social repartido por igual; matriz e filiais no mesmo lote; empresa nunca em dois lotes) · resp.: analista de Inteligência de Dados · prazo: não definido · conclui: manual
- **Rotina/departamento:** Comercial - coordenação comercial, SDR/Closer e Inteligência de Dados: checagem de dono, disputa, redistribuição, revisão de empresa sem venda, lotes de prospecção
- **Substitui no Bitrix:** nenhuma etapa no Bitrix (consulta e disputa eram feitas à mão pelo coordenador); listas CNPJá repartidas à mão em lotes de 50; robô 'Atribuir Contatos ao Responsável'
- **Depende de:** 43 (B1-05), 8 (A-08), 23 (A-23), 26 (A-26), 32 (A-32), 36 (A-36)
- **Pronto quando:** Abrir uma disputa de teste cria a tarefa de decisão ao coordenador com prazo de 24 h; desligar um vendedor de teste (colaborador.desligado) cria 'Redistribuir carteira' com prazo de 48 h; uma empresa de vendedor com 6 meses sem venda gera 'Dizer se é ICP' com prazo de 7 dias.
- **Evidência:** sistemas-lote-2.json:449-465,499-513; rotinas-departamentos.json:14-15,19,29; rotinas-jornada-1.json:30-59; rotinas-decisoes.json:460-480; /home/user/promo-tarefas/contratos/registro.json:76-85

### 45. Levar para o motor a aprovação de follow-up, o registro de interação e o perfil do comprador do Singu  `B1-07`

**Sistema:** Singu V2 · **Tipo:** aprovacao · **Estado:** parcial

O Singu já tem /tarefas próprio (com a chamada complete_task ambígua), /calendario e a tela /aprovacoes-follow-up, onde o gestor aprova follow-ups; tudo passa a usar a tabela única de tarefas do motor. A aprovação de follow-up vira tarefa de aprovação com decisão registrada, e 'Registrar interação / próxima ação' fecha sozinha quando a interação chega do Zapp, Hello ou Fuxico (DD-45). O perfil do comprador (SPA 1954, categoria 1430) fica na ficha do contato no Singu e alimenta o checklist 'Preparar abordagem' do Champions.

- **Regra:** vendedor propõe um follow-up que exige aval → Aprovar follow-up de {empresa} · resp.: gestor comercial · prazo: não definido · conclui: aprovação registrada (aprovar/recusar com motivo)
- **Regra:** atendimento ou proposta pede próxima ação na ficha 360 → Registrar interação e próxima ação com {contato} · resp.: vendedor dono do contato · prazo: no mesmo dia (regra 2024) · conclui: por_evento interacao.registrada (Zapp #35, Hello #36, Fuxico #37)
- **Rotina/departamento:** Comercial - gestor e vendedores: aprovação de follow-up, histórico de interações (DD-45), perfil do comprador
- **Substitui no Bitrix:** SPA 1954 categoria 1430 'Perfil do comprador'; fim de ligação do Bitrix -> contato e interação (bitrix24-webhook, sem chamador)
- **Depende de:** 1 (A-01), 26 (A-26), 37 (A-37), 43 (B1-05)
- **Pronto quando:** As telas /tarefas e /aprovacoes-follow-up do Singu leem e gravam na tabela tarefas do motor; um follow-up de teste vira tarefa de aprovação do gestor; uma interação simulada do Zapp conclui a tarefa 'Registrar interação' por evento.
- **Evidência:** sistemas-lote-2.json:395,487-498,547-560,575-586

### 46. Semear o quadro 'Leads' do Champions com a regra 3 'Distribuir lead'  `B1-08`

**Sistema:** Promo Champions V2.1 · **Tipo:** kanban · **Estado:** a construir

O Lead do Bitrix (cerca de 20 mil, quase todos 'Não designado') vira o quadro 'Leads' do time Comercial. Só ligação de entrada de número que o Singu não conhece cria lead; ligação de saída para fornecedor ou transportadora nunca vira lead (RN-06). Cada lead novo gera a tarefa 'Distribuir lead' na fila do coordenador comercial, cargo hoje vago (DD-33: até nomear, o diretor). As 4 etapas 'Nome' do Bitrix são lixo de configuração e não migram; o BizProc 590 tem destino contraditório na doc (NÃO VERIFICADO), o que não muda esta regra.

- **Quadro:** Leads — Leads a distribuir (backlog) → Primeiro contato (todo) → Em atendimento (doing) → Convertido (done) → Perdido / sem qualidade (cancelled)
- **Regra:** lead.criado (regra 3; só ligação de entrada de número desconhecido, Singu deduplica) → Distribuir lead {origem} - {telefone/empresa} · resp.: fila do coordenador comercial (até nomear, o diretor) · prazo: 1 h útil (proposta) · conclui: manual, ao escolher o closer, o que emite lead.atribuido
- **Regra:** robô ao entrar em 'Perdido / sem qualidade' → Informar motivo do descarte (lista fechada) · resp.: quem moveu o cartão · prazo: no movimento · conclui: trava: o cartão não entra na coluna sem motivo
- **Rotina/departamento:** Comercial - coordenação comercial: distribuição de lead da fila única (P04, P05)
- **Substitui no Bitrix:** Lead: Não designado -> FORNECEDORES | CATALOGAR -> Clientes | Catalogar -> (4 etapas 'Nome', descartadas) -> Processada -> Convertido / Cliente Potencial Sem Qualidade; BizProc 590 'Processar Lead' (NÃO VERIFICADO se cria tarefa); robô de aviso imediato do Lead
- **Depende de:** 2 (A-02), 3 (A-03), 4 (A-04), 8 (A-08), 13 (A-13), 14 (A-14), 17 (A-17)
- **Pronto quando:** No Champions existe o quadro 'Leads' com as 5 colunas; um lead.criado de teste (ligação de entrada) cria cartão em 'Leads a distribuir' e tarefa 'Distribuir lead' na fila do coordenador com prazo de 1 h útil; uma ligação de saída de teste não cria nada.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:91,97-111,121,131,612; rotinas-kanban-automacao.json:5-16,428; rotinas-jornada-1.json:85-105,1510-1530; rotinas-decisoes.json:359-377; rotinas-departamentos.json:29

### 47. Criar a regra 4 'Primeiro contato' com 1 h útil e a régua de lead parado de 10 e 15 dias  `B1-09`

**Sistema:** Promo Champions V2.1 · **Tipo:** regra · **Estado:** parcial

Assim que o lead é atribuído, o closer recebe 'Primeiro contato com {empresa}' com prazo de 1 h útil (RN-16 do dono; vence os 15 min, 8 h e 24 h que hoje convivem no Champions). Os avisos do Bitrix (na hora, +1 dia e ao chefe em +3 dias) viram a régua de atraso até o coordenador. Lead sem ação recebe alerta no 10o dia e no 15o volta sozinho para 'Leads a distribuir' (RN-20). O Champions já tem check-lead-sla e LeadSLAMonitor (parcial), que serão substituídos por esta regra.

- **Quadro:** Leads — Leads a distribuir (backlog) → Primeiro contato (todo) → Em atendimento (doing)
- **Regra:** lead.atribuido (regra 4; também vem do handoff do Sales Machine) → Primeiro contato com {empresa} · resp.: closer do campo closer_id (cliente da carteira cai direto no dono, DD-47) · prazo: 1 h útil (RN-16) · conclui: manual com resultado; a interação vai para a linha do tempo do Singu (DD-45)
- **Regra:** tarefa 'Primeiro contato' vencida → Escalar atraso do primeiro contato · resp.: coordenador comercial pela régua de prazos · prazo: régua: vencido +1 coordenador, +2 coordenador e diretor · conclui: automática pela régua
- **Regra:** robô por tempo: lead sem ação há 10 dias / 15 dias → 10o dia: aviso ao closer e ao coordenador; 15o dia: mover o cartão para 'Leads a distribuir' e reabrir 'Distribuir lead' · resp.: closer (aviso) e coordenador comercial (redistribuição) · prazo: 10 e 15 dias corridos (RN-20) · conclui: automática (robô)
- **Regra:** agenda diária → Ronda de conversas paradas há mais de 3 dias · resp.: coordenador comercial · prazo: diária · conclui: manual
- **Rotina/departamento:** Comercial - Closer e coordenação comercial: atendimento, 1o contato e conversa (P05)
- **Substitui no Bitrix:** robôs de aviso do Lead em 'Não designado' (na hora, 2o aviso +1 dia, chefe após 3 dias), 'Clientes | Catalogar' e 'Processada' (aviso + chefe após 3 dias)
- **Depende de:** 46 (B1-08), 10 (A-10), 11 (A-11), 14 (A-14), 22 (A-22), 23 (A-23), 30 (A-30), 32 (A-32)
- **Pronto quando:** Um lead.atribuido de teste cria 'Primeiro contato' com prazo de 1 h útil no expediente do time; vencida, a régua avisa o coordenador; um lead de teste parado recebe alerta no 10o dia e no 15o volta para 'Leads a distribuir' com nova tarefa de distribuição.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:122,130,139,613; rotinas-kanban-automacao.json:5-16,429; rotinas-jornada-1.json:106-133,1510-1530; regras.json:4-5,9; rotinas-departamentos.json:18; sistemas-lote-2.json:614-631

### 48. Transformar a prospecção do SDR em tarefas com o checklist 'Preparar abordagem' e cadência que para sozinha  `B1-10`

**Sistema:** Promo Champions V2.1 · **Tipo:** rotina · **Estado:** a construir

O SDR recebe ex-clientes e prospects já qualificados, vindos do rodízio do Singu ou do coordenador. Cada um vira uma tarefa com o checklist obrigatório 'Preparar abordagem' (RB1-A03), que guarda os 7 passos de estudo do comprador da SPA 1954 em vez de 7 colunas. Empresa com orçamento em andamento ou da carteira de outro vendedor não vira tarefa de prospecção. A cadência 01/02/03 (e-mail com promoção, ligação, WhatsApp, na ordem Sicoob, Sicredi, outros cooperativos) nasce como passos que param sozinhos quando o cliente responde, ganha ou perde. O intervalo entre os passos não está na documentação: o coordenador comercial define ao cadastrar a cadência. Só o lead aquecido vai para o closer. Hoje o motor de cadência do Champions existe sem teste e sem nenhuma cadência cadastrada.

- **Quadro:** Leads — Primeiro contato (todo) → Em atendimento (doing) → Convertido (done) → Perdido / sem qualidade (cancelled)
- **Regra:** singu.carteira.transferida para SDR (rodízio de segunda) ou lista do coordenador; só se a consulta 'já tem dono?' responder livre e não houver orçamento em andamento → Prospectar {empresa}, com checklist obrigatório 'Preparar abordagem': perfil do comprador, redes sociais, pontos de conexão/empatia, perfil comportamental, objeções, dores do cargo, dores do ramo · resp.: SDR dono da carteira · prazo: não definido na doc · conclui: manual com resultado; o checklist obrigatório trava o fim
- **Regra:** checklist 'Preparar abordagem' concluído → Passos da cadência 01 / 02 / 03 com {empresa} (e-mail com promoção -> ligação -> WhatsApp), na ordem Sicoob, Sicredi, outros cooperativos · resp.: SDR · prazo: intervalo entre passos não definido na doc (a SPA 1954 não tinha prazo); o coordenador comercial define ao cadastrar a cadência · conclui: por_evento: passos pendentes cancelados com resposta do cliente, ganho ou perda
- **Regra:** agenda diária às 8h e às 17h (ligações a partir das 08:20) → Registrar no Singu todas as ligações, mensagens, e-mails e SMS do dia · resp.: SDR · prazo: mesmo dia (regra 2024, DD-45) · conclui: manual
- **Regra:** lead aquecido (decisor de Marketing, Compras ou RH achado e interesse confirmado) → Entregar lead de {empresa} ao closer · resp.: SDR · prazo: não definido na doc · conclui: emite lead.atribuido ao closer (dispara a regra 4 'Primeiro contato')
- **Rotina/departamento:** Comercial - SDR (Assistente de Vendas, sem titular): prospecção ativa (P03)
- **Substitui no Bitrix:** SPA 2010 'Comercial | SDR' (funis 1290 Vendas Mensal SDR, 1310 Follow Up SDR, 1312 Listagem Empresas Prospecção; só modelo, vazios); SPA Follow Up 1954 (vazia): Análise Perfil Comprador -> Rastreio Redes Sociais -> Pontos Conexão/Empatia -> Perfil Comportamental -> Levantamento Objeções -> Dores do Cargo -> Dores do Ramo -> Cadência 01/02/03
- **Depende de:** 44 (B1-06), 45 (B1-07), 46 (B1-08), 6 (A-06), 10 (A-10), 32 (A-32)
- **Pronto quando:** Uma empresa de teste entregue ao SDR pelo rodízio gera 'Prospectar {empresa}' com o checklist de 7 itens obrigatórios, e a tarefa não conclui com item pendente. Uma empresa de teste com orçamento em andamento não gera a tarefa. Concluído o checklist, nasce o passo 01 da cadência, e uma resposta simulada do cliente cancela os passos pendentes. 'Entregar lead' concluída emite lead.atribuido uma única vez.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:86-87,95,113; rotinas-jornada-1.json:60-84; rotinas-departamentos.json:18-20; sistemas-lote-2.json:614-631,757-773

### 49. Semear o quadro 'Funil de vendas' com oportunidade automática, negócio parado e motivo de perda  `B1-11`

**Sistema:** Promo Champions V2.1 · **Tipo:** kanban · **Estado:** parcial

Lead convertido vira sozinho uma oportunidade no quadro 'Funil de vendas', já ligada à empresa e ao dono da carteira do Singu. As tarefas automáticas que o Champions cria hoje por fora (negócio parado, cliente urgente, inatividade) passam a ser regras do motor: cartão parado 3 dias úteis em negociação gera tarefa ao closer. Perder exige motivo de lista fechada e devolve a empresa à carteira do Singu. O prazo de montagem do orçamento (ALTA 4 h, MÉDIA 24 h, BAIXA 48 h) só liga depois da decisão do dono (D-07/DEC-06).

- **Quadro:** Funil de vendas — Oportunidade (todo) → Orçamento em montagem (Gifts) (waiting) → Follow-up de orçamento (proposta enviada / negociação) (waiting) → Aprovado pelo cliente (done) → Perdido (cancelled)
- **Regra:** robô ao entrar em 'Convertido' no quadro 'Leads' → Abrir oportunidade de {empresa} (criada no 'Funil de vendas' com singu_empresa_id) · resp.: closer dono da carteira · prazo: não definido · conclui: por_evento orcamento.criado (já no registro), que move o cartão para 'Orçamento em montagem'
- **Regra:** cartão parado 3 dias úteis em 'Follow-up de orçamento' → Retomar negociação com {empresa} · resp.: closer · prazo: 1 dia útil (proposta) · conclui: manual com resultado
- **Regra:** robô ao entrar em 'Perdido' → Registrar motivo de perda (Valor, Prazo, Atendimento, Desistiu da compra) e concorrente · resp.: closer · prazo: no movimento · conclui: trava de coluna; emite aviso ao Singu para a empresa voltar à carteira
- **Regra:** orçamento em montagem passa do prazo da prioridade (só após decisão D-07) → Aviso de orçamento atrasado · resp.: responsável pelo orçamento e direção · prazo: ALTA 4 h, MÉDIA 24 h, BAIXA 48 h (pendente) · conclui: automática (robô)
- **Rotina/departamento:** Comercial - Closer: abrir oportunidade, pipeline e tarefas automáticas por inatividade (P06, P13)
- **Substitui no Bitrix:** Orçamento (7): '⚠ Solicitações | Orçamento' (entrada da oportunidade; o robô 486 só dá o título 'ORÇ-0n/26', que vira função do Gifts), '✳ Negociação' e '⏱ Acompanhar | Follow Up' sem prazo nem tarefa, 'Perdemos' sem motivo obrigatório; BizProc 4852 'Prazo e Cobrança' (prazo de montagem escrito, desligado, nunca rodou)
- **Depende de:** 46 (B1-08), 2 (A-02), 3 (A-03), 4 (A-04), 20 (A-20), 22 (A-22), 23 (A-23)
- **Pronto quando:** Converter um lead de teste cria a oportunidade no 'Funil de vendas' com a empresa do Singu; um orcamento.criado simulado move o cartão; um cartão parado 3 dias úteis gera 'Retomar negociação'; mover para 'Perdido' sem motivo é recusado.
- **Evidência:** rotinas-kanban-automacao.json:17-28; rotinas-jornada-1.json:134-168,302-319,1531-1552 (linha 1549: robô 486); PROCESSOS-BITRIX24-POR-SISTEMA.md:165,172; rotinas-departamentos.json:22; sistemas-lote-2.json:632-650,774-786; /home/user/promo-tarefas/contratos/registro.json:193-202

### 50. Criar as regras 6 'Revisar layout e enviar' e 8 'Follow-up do orçamento' com validade de 7 dias  `B1-12`

**Sistema:** Promo Champions V2.1 · **Tipo:** regra · **Estado:** parcial

Quando o Design entrega o layout, o closer recebe a tarefa de revisar e enviar a proposta ao cliente; o prazo (2 h ou 4 h) depende da DD-84, ainda pendente. Enviada a proposta, nasce uma cadência de follow-up de 4 h, 24 h e 48 h, com aviso no 5o dia, que para sozinha no 7o dia (validade RN-05) ou quando o cliente aprova ou perde. Proposta vencida gera tarefa de reemissão com preço recalculado. Hoje o Bitrix não tinha prazo nenhum em Negociação/Follow Up e a cadência do Champions é parcial.

- **Quadro:** Funil de vendas — Orçamento em montagem (Gifts) (waiting) → Follow-up de orçamento (proposta enviada / negociação) (waiting) → Aprovado pelo cliente (done) → Perdido (cancelled)
- **Regra:** layout.entregue (regra 6) → Revisar layout do orçamento {n} e enviar ao cliente (pelo Zapp, canal do cadastro do Singu) · resp.: closer · prazo: 2 h / 4 h úteis, pendente DD-84 · conclui: por_evento orcamento.enviado; após 3 reprovações, aviso à coordenação de Criação (RN-23)
- **Regra:** orcamento.enviado (regra 8) → Follow-up do orçamento {n} (cadência 4 h, 24 h, 48 h; aviso no 5o dia) · resp.: closer · prazo: 4 h / 24 h / 48 h úteis por prioridade (plano-D3); validade 7 dias (RN-05) · conclui: por_evento: para com orcamento.aprovado, orcamento.perdido ou no 7o dia
- **Regra:** robô por tempo: proposta passa da validade de 7 dias → Reemitir proposta vencida do orçamento {n} com preço recalculado · resp.: closer · prazo: 1 dia útil (proposta) · conclui: manual; sem resposta até a validade o cartão vai a 'Perdido' com motivo 'sem resposta'
- **Regra:** proposta sem canal de envio no cadastro → Completar canal do contato no Singu · resp.: closer · prazo: antes do envio · conclui: manual
- **Rotina/departamento:** Comercial - Closer: revisão do layout, envio da proposta, negociação e follow-up, decisão do cliente (P09, P11, P12, P13)
- **Substitui no Bitrix:** Orçamento 'Revisão | Layout' / 'Correção | Layout' (robôs 1716 -> 756); robô 1506 (lembrete da revisão do PDF); robô 1714 (envio por Whatcrm linha 44 / e-mail); '✳ Negociação' e '⏱ Acompanhar | Follow Up' sem prazo
- **Depende de:** 49 (B1-11), 14 (A-14), 22 (A-22), 30 (A-30), 32 (A-32)
- **Pronto quando:** Um layout.entregue de teste cria 'Revisar layout' ao closer; um orcamento.enviado cria a cadência com toques em 4 h, 24 h e 48 h úteis e aviso no 5o dia; um orcamento.aprovado simulado cancela os toques pendentes; no 7o dia sem resposta nasce 'Reemitir proposta'.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:123,139; rotinas-kanban-automacao.json:17-28,431,433; rotinas-jornada-1.json:148-168,222-238,258-319,1549; rotinas-decisoes.json:401-419; rotinas-departamentos.json:21-22; regras.json:12-13,39

### 51. Levar o cancelamento do pedido a cada setor com o custo já gasto e o sinal virando nota de crédito  `B1-13`

**Sistema:** Promo Champions V2.1 (emite pedido.cancelado e fecha o cancelamento) + regras no Fast Gravações V2, Estoki V2 e Promo Finance V2 · **Tipo:** regra · **Estado:** parcial

Quando o coordenador comercial aprova um cancelamento (B1-20), cada setor que já trabalhou no pedido recebe uma tarefa para parar e informar o que já gastou: a Gravação cancela a ordem não iniciada ou registra o consumo, o Estoque bloqueia a expedição e decide o destino do material, e o Financeiro cancela NF e boleto e lança o sinal como nota de crédito (pagamento já enviado vira estorno com a coordenação financeira). Um cartão no Champions só fecha quando todos os setores terminam. Efeito: pedido cancelado não segue vivo em nenhum setor e o custo de cada cancelamento fica conhecido.

- **Quadro:** Pedido (Champions) — Cancelamento aprovado (todo) → Aguardando os setores (waiting) → Cancelado com custo apurado (done)
- **Regra:** pedido.cancelado com fast_ordem_id → Parar a ordem de gravação {fast_ordem_id} e registrar o consumo · resp.: Coordenador de Gravação · prazo: 4 h úteis (proposta, NÃO VERIFICADO) · conclui: manual
- **Regra:** pedido.cancelado (destino Estoki) → Bloquear a expedição do pedido {n} e decidir o destino do material · resp.: fila Expedição Saída · prazo: 4 h úteis (proposta, NÃO VERIFICADO) · conclui: manual
- **Regra:** pedido.cancelado (incluir Promo_Finance_V2 nos destinos do contrato) → Cancelar NF e boleto do pedido {n} e lançar o sinal como nota de crédito · resp.: fila Faturamento e Contas a Receber; estorno de pagamento já enviado pela coordenadora financeira (DD-43, trava-C6) · prazo: 1 dia útil (proposta) · conclui: manual
- **Regra:** todas as tarefas-filhas do cancelamento concluídas → Fechar o cancelamento do pedido {n} com o custo total · resp.: coordenador comercial · prazo: 1 dia útil (proposta) · conclui: por_evento (tarefa.concluida de todas as filhas, A-31)
- **Rotina/departamento:** Variação: cancelamento pelo cliente e pedido cancelado após formalizado (Comercial, Artes, Compras, Logística, Estoque, Gravação, Financeiro); P43 Cancelamento de pedido
- **Substitui no Bitrix:** SPA 1738 Pedidos Cancelados (decisão já na B1-20) e 2216/1596 'Solicitar | Cancelamento' [F] (Compras, já na B3-06); no Bitrix nenhum robô avisava Gravação, Estoque ou Financeiro
- **Depende de:** 58 (B1-20), 31 (A-31), 89 (B3-13), 108 (B4-09), 130 (B5-10)
- **Pronto quando:** Num ensaio, cancelar um pedido com O.S., compra, ordem de gravação e sinal pago cria uma tarefa em cada setor com o custo informado; o cartão no Champions só fecha quando todas terminam; o Financeiro aparece nos destinos de pedido.cancelado no registro; nenhuma linha é apagada (trava-C2).
- **Evidência:** rotinas-jornada-1.json:1279-1295 (03-JORNADA-DO-PEDIDO.md:342-343); rotinas-jornada-2.json:640-658 (03-JORNADA:2529-2538, travas C1-C6); contratos/registro.json (pedido.cancelado sem Promo_Finance_V2); contratos/eventos/pedido.cancelado/v1.json (fase_em_que_cancelou, custo_incorrido, destino_do_sinal)

### 52. Semear o quadro 'Pedido' e a regra 12 'Completar dados de faturamento e entrega'  `B1-14`

**Sistema:** Promo Champions V2.1 · **Tipo:** kanban · **Estado:** a construir

Orçamento aprovado vira cartão no quadro 'Pedido', que acompanha o pedido até a produção e o pós-venda (espelho). Se o cadastro estiver incompleto (CNPJ, IE, endereço de faturamento e entrega, modo fiscal), o closer recebe a tarefa de completar no Singu em 4 h úteis, e o pedido não vai à formalização sem isso. Nome 'NEG-{ID}/26' (4534/4836/4842), cópia dos dados da empresa (4536) e o robô 736 de negócio ganho viram funções do Champions, não tarefas. Atenção: o pedido.criado que já está no registro se descreve como 'pedido formalizado, por item' e não traz IE, endereços nem modo fiscal. Para a regra 12 rodar ANTES da formalização falta, no contrato, um evento de pedido aberto (ou um campo 'cadastro completo'). Essa decisão tem de ser registrada antes de configurar a regra.

- **Quadro:** Pedido — Completar cadastro / validar dados (doing) → Aguardando crédito (waiting) → Reprovado financeiro (todo) → Formalizar pedido (todo) → Em produção (espelho) (waiting) → Pós-venda (todo) → Pendências (waiting) → Concluído (done) → Cancelado (cancelled)
- **Regra:** robô ao entrar em 'Aprovado pelo cliente' no 'Funil de vendas' → Converter orçamento {n} em pedido: tipo (padrão, evento, urgente, amostra, reposição), número C<carteira>-<seq>-<item>, quem acompanha a entrega · resp.: closer · prazo: não definido · conclui: emite pedido.criado
- **Regra:** pedido.criado com cadastro incompleto (regra 12) → Completar dados de faturamento e entrega do pedido {n} no Singu (CNPJ, razão social, IE, endereços, pedido de compra do cliente, empresa emissora, modo fiscal) · resp.: closer · prazo: 4 h úteis (proposta) · conclui: manual; trava de coluna: sem CNPJ, endereços e modo fiscal o cartão não passa a 'Formalizar pedido'; correção só no Singu (trava K1)
- **Regra:** endereço de entrega diferente do faturamento ou CNPJ de entrega inválido → Conferência dobrada / corrigir CNPJ de entrega · resp.: closer · prazo: antes da formalização · conclui: manual
- **Rotina/departamento:** Comercial - Closer: converter em pedido e validar dados cadastrais e de faturamento (P14, P15)
- **Substitui no Bitrix:** Negócio funil 30 'Validar Dados | Emitir Pedido' (robô 490 cria o negócio); BizProc 4536 -> n8n 'Adicionar Dados da Empresa' (12) e 'Endereço Entrega Diferente' (74); BizProc 4534/4836/4842 (nome NEG) e robô 736 (negócio ganho) viram função e evento
- **Depende de:** 49 (B1-11), 2 (A-02), 3 (A-03), 13 (A-13), 20 (A-20), 25 (A-25)
- **Pronto quando:** No Champions existe o quadro 'Pedido' com as 9 colunas. Um evento de teste de pedido aberto sem IE (pedido.criado ou o evento que o contrato definir) gera 'Completar dados de faturamento e entrega' ao closer com prazo de 4 h úteis. O cartão não entra em 'Formalizar pedido' enquanto o cadastro não estiver completo no Singu.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:92,104-105,126,132-133,136; rotinas-kanban-automacao.json:29-40,437; rotinas-jornada-1.json:320-360,1599-1623; rotinas-n8n.json:361-378; /home/user/promo-tarefas/contratos/registro.json:278-294; /home/user/promo-tarefas/contratos/eventos/pedido.criado/v1.json

### 53. Ligar a análise de crédito ao quadro 'Pedido' e criar a regra 10 'Crédito reprovado'  `B1-15`

**Sistema:** Promo Champions V2.1 · **Tipo:** regra · **Estado:** parcial

Primeira venda ou cliente com restrição: ao entrar em 'Aguardando crédito' o Champions pede a análise ao Finance (a tarefa do analista fica no Finance, regra 9). Quando a decisão volta, o cartão anda sozinho para 'Formalizar pedido' ou 'Reprovado financeiro', como faziam os BizProcs 4596/4598. Reprovado gera tarefa ao closer para negociar pagamento antecipado, caso que hoje não tem fluxo nenhum. A ida do pedido de crédito já existe e a volta existe sem teste.

- **Quadro:** Pedido — Aguardando crédito (waiting) → Reprovado financeiro (todo) → Formalizar pedido (todo) → Cancelado (cancelled)
- **Regra:** robô ao entrar em 'Aguardando crédito' (1a venda ou restrição) → (sem tarefa no Champions) emitir credito.solicitado ao Finance · resp.: robô · prazo: na hora · conclui: robô
- **Regra:** credito.decidido → (sem tarefa) mover o cartão para 'Formalizar pedido' se aprovado ou 'Reprovado financeiro' se reprovado · resp.: robô · prazo: na hora · conclui: robô (mover por evento)
- **Regra:** credito.decidido = reprovado (regra 10) → Crédito reprovado: negociar pagamento antecipado com {cliente} · resp.: closer · prazo: 4 h úteis (proposta) · conclui: manual com resultado: aceitou antecipado volta a 'Formalizar pedido'; desistiu vai a 'Cancelado' com motivo
- **Rotina/departamento:** Comercial - Closer, com o Financeiro decidindo no Finance: análise de crédito da 1a venda (P16)
- **Substitui no Bitrix:** funil 30 'Análise Cadastral | 1ª Venda' -> SPA 2006 Análise de crédito (robô 1688); BizProc 4596/4598 (gravam o crédito e movem para Aprovado | Financeiro / Reprovado | Financeiro [F])
- **Depende de:** 52 (B1-14), 14 (A-14), 20 (A-20), 22 (A-22)
- **Pronto quando:** Um pedido de 1a venda de teste emite credito.solicitado ao entrar em 'Aguardando crédito'; um credito.decidido reprovado simulado move o cartão para 'Reprovado financeiro' e cria a tarefa de negociação com 4 h úteis; aprovado move para 'Formalizar pedido' sem tarefa extra.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:92,105-106,124,134-135; rotinas-kanban-automacao.json:29-40,435; rotinas-jornada-1.json:361-385,1599-1623; sistemas-lote-2.json:693-710

### 54. Criar a regra 11 'Formalizar pedido por e-mail corporativo' com a trava K7  `B1-16`

**Sistema:** Promo Champions V2.1 · **Tipo:** regra · **Estado:** a construir

Crédito aprovado gera ao closer a tarefa de formalizar o pedido por e-mail no mesmo dia útil. A tarefa só fecha quando o cliente responde 'APROVADO' de um e-mail corporativo de contato ativo no Singu (RN-24). 'Pode fechar' no WhatsApp não formaliza: só gera a tarefa de reenviar o e-mail (trava K7). E-mail pessoal exige liberação do coordenador comercial. A formalização é o marco da provisão da comissão (RN-02) e da meta; hoje ela acontece por fora (financeiro@ + n8n + Painel Financeiro da VPS). O evento pedido.formalizado não existe no registro, e o pedido.criado de lá já se descreve como 'pedido formalizado'. É preciso fixar um nome só antes de ligar a conclusão por evento.

- **Quadro:** Pedido — Formalizar pedido (todo) → Em produção (espelho) (waiting)
- **Regra:** credito.decidido = aprovado (regra 11) → Formalizar pedido {n} por e-mail corporativo, com checklist do e-mail: prazo, arte, quantidade, CNPJ, endereço, forma de pagamento, cópia do pedido, aviso de custo de mudança · resp.: closer · prazo: mesmo dia útil (proposta) · conclui: por_evento pedido.formalizado
- **Regra:** Zapp detecta 'pode fechar' do cliente no WhatsApp → Reenviar e-mail de formalização do pedido {n} · resp.: closer · prazo: mesmo dia útil · conclui: manual; não formaliza (K7)
- **Regra:** cliente só tem e-mail pessoal → Liberar e-mail pessoal para formalizar o pedido {n} · resp.: coordenador comercial · prazo: não definido · conclui: aprovação registrada
- **Rotina/departamento:** Comercial - Closer, com o Financeiro registrando a aprovação: formalizar o pedido por e-mail (P17)
- **Substitui no Bitrix:** funil 30 versão 2025 (Gerar PDF -> Enviar -> Aguardar aprovação), removido em 2026
- **Depende de:** 53 (B1-15), 14 (A-14), 25 (A-25), 26 (A-26)
- **Pronto quando:** Um credito.decidido aprovado de teste cria a tarefa de formalização; ela não pode ser concluída à mão e só fecha com pedido.formalizado; um 'pode fechar' simulado no WhatsApp cria a tarefa de reenvio e não formaliza; pedido sem CNPJ ou com orçamento vencido não formaliza.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:106,125; rotinas-kanban-automacao.json:29-40,251,436; rotinas-jornada-1.json:386-408; rotinas-decisoes.json:420-440; regras.json:14,29; /home/user/promo-tarefas/contratos/eventos/pedido.criado/v1.json

### 55. Desagrupar o pedido e tratar mudança, urgente, evento, amostra e presente como tarefas  `B1-17`

**Sistema:** Promo Champions V2.1 · **Tipo:** regra · **Estado:** a construir

Pedido formalizado gera ao closer a tarefa de desagrupar em itens, com checklist por item (grupo de produção, gravação copiada do Gifts, 'cliente também aprova a 1a peça', faturar parcial, sobra +2%/+3%), no lugar do Item | Negócio 2054/1372. Mudança depois da formalização vira pedido de mudança aprovado pelo coordenador de Compras; urgente precisa da direção e amostra do diretor. Presente do comprador e expedição parcial também viram tarefa. O grupo do produto (BizProc 4544/4542) vem do cadastro do produto no Gifts, não é tarefa.

- **Quadro:** Pedido — Em produção (espelho) (waiting) → Pendências (waiting)
- **Regra:** pedido.formalizado → Desagrupar pedido {n} em itens (checklist por item: grupo de produção, especificação de gravação, aprovação da 1a peça pelo cliente RN-12/DD-40, faturar parcial, +2% / +3% vidro e porcelana) · resp.: closer · prazo: não definido · conclui: manual; item sem grupo vai a 'Pendências' com aviso ao comprador
- **Regra:** cliente pede mudança de quantidade, cor, prazo ou endereço após a formalização → Aprovar pedido de mudança {n} · resp.: coordenador de Compras · prazo: não definido · conclui: decisão registrada; aprovado emite pedido.alterado (já no registro)
- **Regra:** pedido marcado urgente / amostra / evento abaixo do prazo mínimo → Autorizar urgente (direção) / aprovar amostra (diretor) / confirmar prazo com Compras (evento) · resp.: direção; diretor; fila de Compras · prazo: não definido · conclui: decisão registrada
- **Regra:** venda com presente ao comprador → Reservar presente no estoque e escolher os nomes · resp.: closer · prazo: antes do despacho · conclui: manual (baixa no Estoki pendente)
- **Regra:** pedido marcado 'faturar parcial' → Aprovar expedição/faturamento parcial do pedido {n} · resp.: Gestão Administrativa · prazo: não definido · conclui: decisão registrada
- **Rotina/departamento:** Comercial - Closer, com Compras e direção aprovando: desagrupar e pedido de mudança (P18), variações urgente/evento/amostra, mudança após formalização, presente do comprador
- **Substitui no Bitrix:** funil 30 'Desagrupar | Ítens' [S]; SPA Item | Negócio 2054 funil 1372 (Detalhamento | Ítens | Negócio -> Enviar Pedido | Compras / Mal sucedido); robô 736; BizProc 4544/4542 e n8n N2-89 'Classificar Grupo Produto' (função, não tarefa)
- **Depende de:** 54 (B1-16), 6 (A-06), 20 (A-20), 26 (A-26), 28 (A-28)
- **Pronto quando:** Um pedido.formalizado de teste cria 'Desagrupar pedido' com checklist por item; um pedido de mudança de teste cria aprovação ao coordenador de Compras e, aprovado, emite pedido.alterado; marcar 'urgente' cria a autorização da direção.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:92,94,136-137; rotinas-jornada-1.json:320-341,409-431,1298-1315,1332-1349; rotinas-departamentos.json:23; rotinas-decisoes.json:342-358; /home/user/promo-tarefas/contratos/registro.json:248-262

### 56. Criar a regra 19 'Aprovar primeira peça' e o espelho 'Em produção' do pedido  `B1-18`

**Sistema:** Promo Champions V2.1 · **Tipo:** aprovacao · **Estado:** a construir

Toda O.S. tem a primeira peça aprovada com foto pelo vendedor e pelo coordenador de Criação, e pelo cliente quando marcado (DD-39/DD-40), antes de liberar o lote. Enquanto a produção anda, os eventos de compra, coleta, triagem, gravação, manuseio, despacho e entrega movem o cartão do pedido (Normal / Risco / Atrasado) sem criar tarefa. A Visão 360º (funil 42 e 2054/1722) vira tela de consulta, não quadro, e o defeito do Bitrix que marca 'Em Transporte | Cliente' como fracasso não é copiado. Dois cuidados: no registro, coleta.realizada só vai ao Estoki, e o Champions precisa entrar como destino. Além disso, o motor ainda não move cartão por evento para uma coluna que não seja a de concluída (lacuna do promo-tarefas).

- **Quadro:** Pedido — Em produção (espelho) (waiting) → Pós-venda (todo)
- **Regra:** compra.primeira_peca_pronta ou gravacao.primeira_peca_pronta (evento #23, A CONSTRUIR; regra 19) → Aprovar primeira peça - {item}, com foto obrigatória · resp.: closer, depois coordenador de Criação, depois o cliente quando marcado (aprovação em sequência) · prazo: 4 h úteis (proposta) · conclui: decisão registrada; emite primeira_peca.aprovada ou primeira_peca.reprovada
- **Regra:** compra.emitida, coleta.realizada, triagem.ok, gravacao.concluida, manuseio.concluido, pedido.despachado, pedido.entregue (já no registro) → (sem tarefa) atualizar a faixa do pedido no espelho e mover para 'Pós-venda' na entrega · resp.: robô · prazo: na hora · conclui: robô (mover por evento)
- **Rotina/departamento:** Comercial - Closer, com a coordenação de Criação: aprovação da 1a peça e acompanhamento do pedido
- **Substitui no Bitrix:** n8n 'Aprovação Peça Piloto Grupo Bitrix' (foto em grupo, sem registrar quem aprovou); Visão 360º funil 42 e SPA 2054 categoria 1722 (vazios; viram tela de consulta); 10 BizProcs 'Atualizar Etapas' (4628...)
- **Depende de:** 55 (B1-17), 15 (A-15), 22 (A-22), 25 (A-25), 26 (A-26), 28 (A-28), 31 (A-31)
- **Pronto quando:** Um compra.primeira_peca_pronta de teste cria a aprovação em sequência (closer, coordenador de Criação, cliente marcado) e não fecha sem foto; os eventos de produção simulados movem o cartão do pedido sem criar tarefa; não existe quadro 'Visão 360º'.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:115,629; rotinas-kanban-automacao.json:29-40,444; rotinas-jornada-1.json:1599-1623; rotinas-departamentos.json:24; sistemas-lote-2.json:711-726; regras.json:21; /home/user/promo-tarefas/contratos/registro.json:86-180,295-318,428-439

### 57. Criar a regra 30 'Pós-venda e NPS' e a recompra a partir do funil 0  `B1-19`

**Sistema:** Promo Champions V2.1 · **Tipo:** regra · **Estado:** parcial

Pedido entregue gera ao closer a tarefa de pós-venda no dia útil seguinte, com checklist: confirmar a entrega, validar data e meio de pagamento, pedir ao Financeiro a NF de venda e o boleto, NPS pelo Zapp e oportunidade de recompra. Nota baixa e defeito depois da entrega viram tarefas do coordenador. 'Pós Venda | Realizado | Sucesso!' do funil 0 é etapa em andamento, não sucesso. O evento pedido.entregue já existe e o Champions já tem telas de NPS e CS; falta abrir a tarefa sozinho (no Bitrix nada criava o cartão).

- **Quadro:** Pedido — Pós-venda (todo) → Pendências (waiting) → Concluído (done)
- **Regra:** pedido.entregue (regra 30) → Pós-venda: confirmar entrega e pedir NPS - pedido {n} · resp.: closer (CS) · prazo: 1 dia útil (proposta) · conclui: manual com resultado obrigatório: 'negócio fechado' (recompra) ou 'cliente declinou'
- **Regra:** NPS baixo (champions.posvenda.nps, #43, A CONSTRUIR) → Tratar NPS baixo do pedido {n} · resp.: closer e coordenador comercial · prazo: não definido · conclui: manual
- **Regra:** cliente aponta defeito depois da entrega → Decidir defeito pós-entrega do pedido {n} com fotos (repor, abater, recusar, quem paga) · resp.: gestor comercial (RN-26) · prazo: não definido · conclui: decisão registrada; vira pedido.alterado ou nota de crédito
- **Regra:** pós-venda concluído com 'oportunidade de recompra' → Abrir oportunidade de recompra de {empresa} no 'Funil de vendas' · resp.: closer dono da carteira · prazo: não definido · conclui: por_evento orcamento.criado
- **Rotina/departamento:** Comercial - Closer/CS e gestor comercial: pós-venda, NPS e recompra (P42, P45)
- **Substitui no Bitrix:** Negócio funil 0 Pós-venda: Solicitação | Pós Venda -> Pós Venda | Realizado | Sucesso! (em andamento) -> Pendências -> Negócio Fechado [S] / Cliente Declinou [F]; n8n 'Enviar Dados de Entrega - Pós Vendas'
- **Depende de:** 52 (B1-14), 56 (B1-18), 6 (A-06), 20 (A-20), 26 (A-26)
- **Pronto quando:** Um pedido.entregue de teste cria 'Pós-venda' com prazo de 1 dia útil e o checklist; a tarefa não fecha sem resultado; concluída com recompra, nasce a oportunidade no 'Funil de vendas'.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:93,108-109,127; rotinas-kanban-automacao.json:29-40,455; rotinas-jornada-1.json:1136-1157,1257-1278; rotinas-jornada-2.json:597-616; rotinas-departamentos.json:25; sistemas-lote-2.json:787-803; /home/user/promo-tarefas/contratos/registro.json:307-318

### 58. Tratar cancelamento, comissão, metas e premiação do Comercial como tarefas com alçada  `B1-20`

**Sistema:** Promo Champions V2.1 · **Tipo:** aprovacao · **Estado:** a construir

Depois da compra ao fornecedor o cliente não cancela: só o coordenador comercial decide, com motivo, sem apagar nada, e o sinal vira nota de crédito (RN-11; robô nunca cancela). A comissão nasce provisionada na formalização, fica firme 15 dias depois e é estornada se o pedido cair depois disso (RN-02); todo dia 1 o coordenador aprova a apuração, que segue ao Finance e ao DP. Premiações (diária, semanal, bolão, campeonato 100+100), metas e ranking saem dos fluxos n8n desligados e do bot do Bitrix; parabenizar vendedor vira aviso pelo Zapp, não tarefa.

- **Quadro:** Pedido — Cancelado (cancelled) → Concluído (done)
- **Regra:** cliente pede cancelamento depois de compra.emitida → Decidir cancelamento do pedido {n} (motivo obrigatório; sinal vira nota de crédito) · resp.: coordenador comercial · prazo: não definido · conclui: decisão registrada; aprovado emite pedido.cancelado (já no registro) e cancela a provisão (antes de 15 dias) ou estorna a comissão (depois)
- **Regra:** robô por tempo: 15 dias após o pedido sem compra nem NF → Conferir pedido {n} antes de consolidar a comissão · resp.: Financeiro - Contas a Receber · prazo: no 15o dia · conclui: manual
- **Regra:** agenda fixa: dia 1 de cada mês → Aprovar apuração de comissões de {mês} por vendedor (consolidadas menos estornos) · resp.: coordenador comercial · prazo: não definido · conclui: decisão registrada; emite comissao.apurada (#32) ao Finance e ao DP V3
- **Regra:** agenda diária 17:50 (semanal sexta 18h; fim de mês dias 28-30) → Aprovar pedidos do dia para a premiação (resultado às 18:00) · resp.: Financeiro · prazo: até 17:50 · conclui: manual
- **Regra:** pedido de aprovação de meta, regra de pontuação ou comissão → Decidir pedido de aprovação comercial {tipo} · resp.: gestor comercial · prazo: não definido · conclui: decisão registrada
- **Rotina/departamento:** Comercial - coordenação comercial, com Financeiro e DP: cancelamento (P43), comissão (P44), metas, ranking, premiação e bolão
- **Substitui no Bitrix:** SPA Pedidos Cancelados 1738; campos de comissão no Negócio; n8n Campeonato/Bolão/Enquete (#61-64, #86-95, #138-144 e outros) e 'Parabenizar Vendedor' #217, todos desligados, avisados pelo bot do Bitrix
- **Depende de:** 54 (B1-16), 57 (B1-19), 4 (A-04), 23 (A-23), 26 (A-26)
- **Pronto quando:** Pedir o cancelamento de um pedido de teste já comprado cria a decisão do coordenador e nenhum robô cancela; um pedido de teste formalizado aparece com comissão provisionada e, no dia 1 simulado, nasce a aprovação da apuração; cancelar depois de 15 dias gera estorno no mês.
- **Evidência:** rotinas-jornada-1.json:1233-1256,1279-1297; rotinas-jornada-2.json:640-678; rotinas-decisoes.json:441-459,481-515; rotinas-n8n.json:394-426; sistemas-lote-2.json:727-756; regras.json:16-17; /home/user/promo-tarefas/contratos/registro.json:263-277

### 59. Dar tarefa e prazo às rotinas de Inteligência de Dados: empresa sem venda em 6 meses, feiras e concorrentes  `B1-21`

**Sistema:** SINGU V2 (revisão da empresa e carteira) + Promo Lux V2 (lista de expositores) · **Tipo:** rotina · **Estado:** a construir

Quando uma empresa cadastrada por um vendedor completa 6 meses sem venda, o analista de Inteligência de Dados recebe 'Dizer se é do perfil ideal (ICP)' com 7 dias: reprovada sai do rodízio com motivo, aprovada entra no rodízio. O calendário de feiras vira tarefas (atualizar o calendário, passar os expositores pelo Lux e conferir 'já tem dono?' meses antes da feira), e a inteligência competitiva vira modelo de tarefa com periodicidade a definir pelo dono. Efeito: a carteira não fica presa com empresas que ninguém trabalha.

- **Quadro:** Cadastro (Singu) – time Inteligência de Dados (quadro ainda fora da DD-88, decisão do dono) — Revisar ICP (todo) → Em análise (doing) → Aguardando coordenador comercial (waiting) → Volta ao rodízio (done) → Fora do rodízio (motivo) (cancelled)
- **Regra:** vigia diário: empresa cadastrada por vendedor completa 6 meses sem venda → Dizer se {empresa} é do perfil ideal (ICP) · resp.: cargo Analista de Inteligência de Dados (sem titular: fila do time) · prazo: 7 dias (rotina documentada; converter para horas úteis) · conclui: manual com decisão aprova/reprova e motivo
- **Regra:** feira cadastrada no calendário (antecedência a definir pelo dono) → Atualizar o calendário e processar a lista de expositores da feira {f} pelo Lux · resp.: cargo Analista de Inteligência de Dados · prazo: meses antes da feira (data calculada) · conclui: manual
- **Regra:** lista de expositores processada → Conferir 'já tem dono?' na lista da feira {f} · resp.: coordenador comercial (listas grandes) · prazo: NÃO VERIFICADO · conclui: manual
- **Regra:** agenda com periodicidade a definir pelo dono → Levantar inteligência competitiva (mesmo produto e tiragem nos concorrentes; políticas de arte, amostra, frete e prazo) · resp.: cargo Analista de Inteligência de Dados · prazo: a definir · conclui: manual
- **Rotina/departamento:** Comercial – Inteligência de Dados: Revisão de empresa sem venda em 6 meses; Calendário de feiras e expositores; Inteligência competitiva
- **Substitui no Bitrix:** nenhuma etapa no Bitrix (rotinas manuais); o destino da SPA 1824 Modelagem de Concorrentes segue pendente na B8-09
- **Depende de:** 39 (B1-01), 43 (B1-05), 23 (A-23), 33 (A-33)
- **Pronto quando:** Uma empresa de teste com 6 meses sem venda gera a tarefa sozinha; reprovada fica fora do rodízio com motivo visível no Singu; aprovada aparece na próxima rodada do rodízio; feira cadastrada cria a tarefa da lista com a data calculada.
- **Evidência:** rotinas-departamentos.json:14, 16, 17 (04-DEPARTAMENTOS.md:164,168,191,216; 05-COLABORADORES.md:65); rotinas-departamentos.json:123 (Inteligência de Dados fora da DD-88) e :135 (periodicidade não definida)

### 60. Abrir a reclamação do cliente depois da entrega e levar a decisão ao gestor comercial com fotos  `B1-22`

**Sistema:** Promo Champions V2.1 (abre e decide) → Estoki V2 (troca/devolução, B4-05), Promo Supply V2 (fornecedor) e Loggi Flow V2 (sinistro) · **Tipo:** aprovacao · **Estado:** a construir

O closer registra no Champions a reclamação do cliente (defeito, falta ou troca) com fotos e motivo de uma lista fechada; o gestor comercial decide caso a caso se é troca, conserto, reposição, crédito ou recusa. A decisão abre a tarefa no setor que executa: devolução e triagem no Estoki, reclamação ao fornecedor dentro do prazo dele (SPOT: 7 dias úteis) no Supply, ou sinistro com a transportadora no Loggi. Efeito: reclamação deixa de correr solta no WhatsApp e o prazo de reclamar ao fornecedor não se perde.

- **Quadro:** Pedido (Champions) — Reclamação recebida (todo) → Aguardando decisão do gestor (waiting) → Em troca, conserto ou reposição (waiting) → Resolvida (done) → Recusada (cancelled)
- **Regra:** closer registra reclamação em pedido entregue (evento novo ocorrencia.cliente.aberta, a registrar no contrato) → Decidir a reclamação do pedido {n} (fotos obrigatórias) · resp.: papel coordenador/gestor comercial (sem titular, DD-33: fila da coordenação comercial) · prazo: a definir pelo dono (NÃO VERIFICADO) · conclui: manual com decisão registrada (tarefa de aprovação, A-26)
- **Regra:** decisão = troca ou devolução → Receber a devolução e triar o material do pedido {n} · resp.: fila Trocas e devoluções (Estoki) · prazo: NÃO VERIFICADO · conclui: manual
- **Regra:** decisão envolve o fornecedor (antes da gravação) → Reclamar ao fornecedor com fotos e número do ticket · resp.: comprador da OC (campo do evento) · prazo: dentro do prazo do fornecedor (SPOT: 7 dias úteis) · conclui: manual
- **Regra:** decisão envolve avaria no transporte → Abrir a reclamação formal com a transportadora · resp.: fila Logística · prazo: antes do prazo da transportadora (ex.: 15 dias corridos) · conclui: manual
- **Rotina/departamento:** P43 Ocorrências, trocas e devoluções (Comercial / Estoque e Triagem / Compras / Logística); RN-26
- **Substitui no Bitrix:** Negócio funil 0 Pós-venda etapa 'Pendências' e SPA 2178 funis 1566 Trocas e 1572 Devolução (lado do estoque já na B4-05); planilha '00 - Tipos de Pendências - Tarefas.xlsx'
- **Depende de:** 26 (A-26), 4 (A-04), 57 (B1-19), 104 (B4-05), 116 (B4-17)
- **Pronto quando:** Uma reclamação sem foto não sai de 'Reclamação recebida'; a decisão do gestor fica gravada com motivo; cada tipo de decisão cria a tarefa no setor certo; o Zapp mostra o chamado aberto na conversa do cliente.
- **Evidência:** rotinas-jornada-1.json:1209-1230 (03-JORNADA-DO-PEDIDO.md, P43); regras.json:27 (RN-26, 03-JORNADA:326); PROCESSOS-BITRIX24-POR-SISTEMA.md:93 (funil 0 Pendências), :329 (2178 funis 1566/1572)

### 61. Criar no Lux só as tarefas de pessoa: revisão da fila de erro, validação de decisores e envio ao Singu  `B1-23`

**Sistema:** Promo Lux V2 · **Tipo:** regra · **Estado:** a construir

O Lux não ganha quadro próprio: o Pipeline (Deals) dele fica fora do papel e não vira quadro; as tarefas caem na fila do time Inteligência comercial e aparecem em 'Minhas tarefas' do Zapp. Item que morre na fila de enriquecimento (DLQ do CNPJá, site, Instagram) vira tarefa de revisão humana em vez de replay esquecido. Empresa pontuada no ICP gera tarefa de validar decisores e enviar ao Singu, que abre o cartão do quadro 'Cadastro'. Os critérios e pesos do ICP ainda dependem do dono e são pré-condição.

- **Regra:** item do enriquecimento vai para 'dead' (DLQ) → Revisar item da fila de erro do enriquecimento - {empresa}: reprocessar ou descartar com motivo · resp.: fila do time Inteligência comercial · prazo: não definido · conclui: manual com resultado
- **Regra:** empresa qualificada no IPC Score (nota maior ou igual a 60) → Validar empresa e decisores (só dado profissional, K4) e enviar ao Singu · resp.: analista de Inteligência comercial · prazo: não definido · conclui: por_evento empresa.icp_captada (abre 'Cadastrar empresa' no Singu)
- **Regra:** cookie de fonte paga expira (Lusha, LinkedIn, LeadContact) ou gasto chega a 80% do plano → Atualizar acesso da fonte {fonte} / revisar teto de gasto · resp.: TI, com aviso à Inteligência comercial · prazo: não definido · conclui: manual
- **Rotina/departamento:** Comercial - Inteligência comercial e coordenador comercial: ICP e pesos, captação, enriquecimento com filas e DLQ, Oráculo de decisores
- **Substitui no Bitrix:** n8n 'Automatização CNPJá - EMPRESAS(CLIENTES) / FORNECEDORES / TRANSPORTADORA', 'Captação de lead - Linkedin', 'Refesh Cookie Lusha', 'Lusha Company Lookalikes'; SPA 1316 funis 828/862/832 e SPA 1328 funis 284/856/870
- **Depende de:** 39 (B1-01), 9 (A-09), 34 (A-34), 37 (A-37)
- **Pronto quando:** Um item de teste que cai na DLQ cria a tarefa de revisão na fila do time Inteligência, visível no Zapp; uma empresa com nota 60 ou mais gera 'Validar empresa e decisores', que fecha quando o Singu recebe empresa.icp_captada; não existe quadro do Pipeline do Lux no motor.
- **Evidência:** sistemas-lote-4.json:692-703,704-717,718-744,757-788; rotinas-n8n.json:447-501; rotinas-departamentos.json:12


---

## Bloco B2 — Orcamento e arte: Promo Gifts V4 e Promo Design V2

_Levar o Orcamento 7 do Bitrix para o quadro 'Orcamentos' do Gifts (ate 'Enviar ao cliente'; follow-up vai ao Champions) e as SPAs de Artes (1114 funis 52/56, 2284 mockup por item, 1118 Fechamento de O.S., 2042 ficha tecnica) para os quadros 'Criacao' e 'Fechamento de O.S.' do Design, com as regras de layout, O.S. e primeira peca. Gifts ~6 etapas, Design ~9._

### 62. Montar no Gifts o quadro 'Orcamentos' com 9 colunas, motivo na correcao e motivo de perda  `B2-01`

**Sistema:** Promo Gifts V4 · **Tipo:** kanban · **Estado:** a construir

O vendedor passa a acompanhar cada orcamento num quadro do promo-tarefas dentro do Gifts, com as mesmas fases do Orcamento 7 do Bitrix ate 'Enviar ao cliente'. Negociacao, follow-up, Aprovado e Perdemos depois do envio ficam no Champions, nao aqui. O Kanban proprio do Gifts (QuoteKanbanBoard) deixa de ser o quadro de trabalho. Mandar um cartao para 'Correcao de layout' exige motivo da lista RB1-A05, e para 'Perdido' exige um motivo de lista fechada (Valor, Prazo, Atendimento, Desistiu), para que a empresa saiba por que perde orcamentos.

- **Quadro:** Orcamentos — Fila de orcamentos (backlog) → Montando orcamento (doing) → Aguardando layout (motivo: Design) (waiting) → Revisar layout (doing) → Correcao de layout (motivo obrigatorio RB1-A05) (waiting) → Revisar PDF (doing) → Enviar ao cliente (todo) → Enviado (passa ao Champions) (done) → Perdido (motivo: Valor, Prazo, Atendimento, Desistiu) (cancelled)
- **Regra:** Cartao movido para 'Correcao de layout' → Escolher o motivo da correcao (lista RB1-A05) antes de soltar o cartao · resp.: closer dono do orcamento · prazo: no ato (bloqueia o movimento) · conclui: manual
- **Regra:** Cartao movido para 'Perdido' → Escolher o motivo da perda (Valor, Prazo, Atendimento, Desistiu) · resp.: closer dono do orcamento · prazo: no ato (bloqueia o movimento) · conclui: manual
- **Rotina/departamento:** Comercial (Closer): montar e enviar orcamento
- **Substitui no Bitrix:** Orcamento 7 (CRM QUOTE, 11 etapas): Solicitacoes -> Fazendo -> Solicitacao Layout -> Revisao Layout -> Correcao Layout -> Revisao PDF -> Enviar; as etapas Negociacao, Acompanhar/Follow Up, Orcamento Aprovado [S] e Perdemos [F] vao ao Champions
- **Depende de:** 1 (A-01), 2 (A-02), 4 (A-04), 5 (A-05), 13 (A-13)
- **Pronto quando:** No Gifts, a tela de tarefas mostra o quadro 'Orcamentos' com as 9 colunas nesta ordem. Soltar um cartao em 'Correcao de layout' ou em 'Perdido' sem motivo e recusado. A lista de perda so oferece os 4 motivos. O limite pessoal de 'Montando orcamento' vale (por pessoa, a confirmar).
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:141-159,180; sistemas-lote-4.json:519,522-545; rotinas-kanban-automacao.json:41-51; rotinas-departamentos.json:21

### 63. Criar a tarefa 'Montar orcamento' com prazo por prioridade, disparada na abertura do orcamento no Gifts  `B2-02`

**Sistema:** Promo Gifts V4 · **Tipo:** regra · **Estado:** decisão pendente do dono

Todo pedido de orcamento aberto no Gifts vira a tarefa 'Montar orcamento {n}' na fila do time Comercial, com prazo para sair da fila: 4 h uteis se ALTA, 24 h se MEDIA ou sem prioridade, 48 h se BAIXA. Isso substitui o BizProc 4852 do Bitrix, que tinha o prazo escrito mas nunca era disparado. A tarefa nasce quando o orcamento e aberto (rascunho). Ela nao pode nascer do orcamento.criado do registro, porque esse evento so sai depois do orcamento montado, vai ao Champions e nao traz a prioridade. Os prazos dependem da DEC-06, pendente com o dono. Numero do orcamento (robos 486/4526/4528) e vinculo de contatos (4504) sao funcoes do Gifts, e o formato do numero e decisao do Gifts. O destino de Cotacoes | Comercial 2018 (Supply, Gifts ou nada) e decisao do dono, e nenhuma regra e criada para ela ate la.

- **Quadro:** Orcamentos — Fila de orcamentos (backlog) → Montando orcamento (doing)
- **Regra:** Gifts abre um orcamento em rascunho com prioridade ALTA (disparo local do Gifts, com nome a definir, ex.: orcamento.solicitado; nao e o orcamento.criado) → Montar orcamento {n} · resp.: fila do time Comercial (o closer que pegar) · prazo: 4 h uteis (DEC-06 pendente) · conclui: manual (o cartao sai de 'Montando orcamento')
- **Regra:** Mesmo disparo com prioridade MEDIA ou vazia → Montar orcamento {n} · resp.: fila do time Comercial (o closer que pegar) · prazo: 24 h uteis (DEC-06 pendente) · conclui: manual
- **Regra:** Mesmo disparo com prioridade BAIXA → Montar orcamento {n} · resp.: fila do time Comercial (o closer que pegar) · prazo: 48 h uteis (DEC-06 pendente) · conclui: manual
- **Regra:** Prazo de 'Montar orcamento' vencido → Avisar o responsavel e a diretoria (regua do 4852) · resp.: chefe imediato do closer, depois a diretoria · prazo: no vencimento · conclui: robo (depende do escalonamento em niveis, que o motor ainda nao tem)
- **Rotina/departamento:** Comercial (Closer): atendimento e montagem do orcamento
- **Substitui no Bitrix:** BizProc 4852 'Fila | Prazo e Cobranca' (manual, nunca disparado); robos 486/4526/4528 (numero ORC-0n/26; o 4528 deixa o numero vazio) e 4504 (contatos) viram funcao do Gifts; SPA Cotacoes | Comercial 2018: destino pendente do dono
- **Depende de:** 62 (B2-01), 11 (A-11), 13 (A-13), 21 (A-21), 30 (A-30)
- **Pronto quando:** Com a DEC-06 aprovada, abrir no Gifts um orcamento ALTA gera 'Montar orcamento {n}' com prazo de 4 h uteis. Um orcamento sem prioridade gera 24 h e um BAIXA gera 48 h. Repetir o mesmo disparo nao duplica a tarefa (a chave e o id do orcamento). O disparo traz o campo prioridade, que o orcamento.criado v1 nao tem. Nenhuma regra aponta para Cotacoes 2018, e o plano registra a pergunta 'Supply, Gifts ou nada'.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:165,169,172-173,608,616; contratos/eventos/orcamento.criado/v1.json:4,36-41; contratos/registro.json:192-201; rotinas-decisoes.json:378-400; rotinas-jornada-1.json:148-167; sql/promo_tarefas_modelo.sql:324,849-861,944-946

### 64. Criar a aprovacao 'Aprovar desconto' com alcada para o coordenador comercial em 2 h uteis  `B2-03`

**Sistema:** Promo Gifts V4 · **Tipo:** aprovacao · **Estado:** parcial

Quando o vendedor da um desconto acima da propria alcada, o orcamento fica travado em 'Montando orcamento' e nasce uma tarefa de aprovacao para o coordenador comercial, com prazo de 2 h uteis. A decisao (aprovar ou recusar, com motivo e com o registro de quem liberou) e tomada no Gifts e fecha a tarefa. Margem abaixo de 2x segue em seguida ao diretor comercial. Hoje o Gifts ja grava o pedido de aprovacao (discount_approval_requests), mas nao emite o evento nem cria a tarefa, e o papel 'coordenador' ainda nao consegue aprovar.

- **Quadro:** Orcamentos — Montando orcamento (doing)
- **Regra:** orcamento.pendente_aprovacao (desconto acima da alcada, regra 7) → Aprovar desconto - orcamento {n} · resp.: coordenador comercial (papel supervisor no Gifts) · prazo: 2 h uteis (CH-81) · conclui: no_dono: decisao registrada no Gifts (approved/rejected)
- **Regra:** Margem do orcamento abaixo de 2x, depois do desconto aprovado → Aprovar margem - orcamento {n} · resp.: diretor comercial · prazo: 2 h uteis (proposta) · conclui: no_dono: decisao registrada
- **Regra:** Aprovacao sem decisao no prazo → Escalar a aprovacao ao chefe do coordenador · resp.: chefe imediato do aprovador · prazo: no vencimento · conclui: robo
- **Rotina/departamento:** Comercial: aprovacao de desconto acima da alcada
- **Substitui no Bitrix:** nenhuma (melhoria propria): no Bitrix os unicos robos de aprovacao eram os 2 de pagamento acima de R$ 3.000; nao havia aprovacao de desconto
- **Depende de:** 62 (B2-01), 8 (A-08), 14 (A-14), 26 (A-26), 27 (A-27), 28 (A-28), 30 (A-30)
- **Pronto quando:** Um desconto acima da alcada (o limite vem do Gifts: approval_required_above, 5%/10%; a jornada fala em 15%, e a A-27 confirma qual vale) gera a tarefa para quem tem o papel de coordenador comercial. O cartao nao passa para 'Enviar ao cliente' antes da decisao. Quem pediu o desconto nao consegue aprova-lo. A decisao fica gravada com autor e motivo. Como o cargo de coordenacao comercial esta vago (DD-33), a tarefa cai no chefe definido em promo-acessos.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:166; sistemas-lote-4.json:547-562; rotinas-kanban-automacao.json:41-51,432,496; rotinas-jornada-1.json:169-197; rotinas-decisoes.json:378-400

### 65. Pedir o layout por produto e devolver o orcamento ao closer quando todos os layouts forem entregues  `B2-04`

**Sistema:** Promo Gifts V4 · **Tipo:** evento · **Estado:** a construir

Ao pedir o layout, o Gifts envia ao Design um pedido por produto (layout.solicitado), e o cartao fica em 'Aguardando layout'. Isso substitui os robos 522+4776. O cartao do orcamento mostra quantos layouts ja voltaram aprovados pela coordenacao do Design (layout.entregue, regra 6), no lugar do espelho 4558->4508. Quando chega o ultimo, o cartao vai sozinho para 'Revisar layout' (no lugar do 4530), e o closer recebe a tarefa de revisar. Se ele pedir correcao, escolhe o motivo e so o item afetado volta ao mesmo designer. A aprovacao do cliente (mockup.aprovado) vem depois, junto com a proposta, e nao dispara esta etapa.

- **Quadro:** Orcamentos — Aguardando layout (motivo: Design) (waiting) → Revisar layout (doing) → Correcao de layout (motivo obrigatorio RB1-A05) (waiting)
- **Regra:** Cartao entra em 'Aguardando layout' → Robo emite layout.solicitado, um por produto (chave {orcamento}:{item}), com briefing e logo · resp.: robo do quadro · prazo: imediato · conclui: robo
- **Regra:** layout.entregue de todos os itens do orcamento (regra 6) → Mover para 'Revisar layout' e criar 'Revisar layout - orcamento {n}' · resp.: closer dono do orcamento · prazo: 2 h / 4 h uteis (DD-84 pendente) · conclui: manual (o cartao vai a 'Revisar PDF' ou a 'Correcao de layout')
- **Regra:** Cartao movido para 'Correcao de layout' com motivo → Robo emite layout.correcao do item, que volta ao mesmo designer · resp.: robo do quadro · prazo: imediato · conclui: robo
- **Rotina/departamento:** Comercial / Artes: pedido de layout ao Design e revisao pelo vendedor
- **Substitui no Bitrix:** Orcamento 7, etapas 'Solicitacao | Layout', 'Revisao | Layout' e 'Correcao | Layout': robo 522 + BizProc 4776 (um mockup por produto na SPA 2284), 4558->4508 (espelho do status da arte), 4530 (traz o mockup e move), 1716 -> 756 (revisao e correcao)
- **Depende de:** 62 (B2-01), 71 (B2-10), 14 (A-14), 19 (A-19), 20 (A-20), 22 (A-22), 31 (A-31)
- **Pronto quando:** Um orcamento com 3 produtos levado a 'Aguardando layout' emite 3 eventos layout.solicitado diferentes, e emitir de novo nao duplica. Enquanto falta um, o cartao mostra '2 de 3 entregues'. Com o 3o layout.entregue, o cartao vai sozinho para 'Revisar layout' e a tarefa do closer aparece. Uma correcao sem motivo e recusada, e so o item corrigido volta ao Design.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:167,174-177,180; rotinas-kanban-automacao.json:430-431; rotinas-jornada-1.json:199-237; sistemas-lote-4.json:564-580

### 66. Conferir o PDF, entregar o orcamento ao Champions e tratar expiracao e retornos falhos  `B2-05`

**Sistema:** Promo Gifts V4 · **Tipo:** integracao · **Estado:** parcial

Na coluna 'Revisar PDF', o closer recebe a tarefa de conferir a proposta (uma pagina por produto, validade de 7 dias). Em 'Enviar ao cliente', o Gifts entrega ao Champions o orcamento completo (cabecalho, itens, gravacao e mockups), e o Champions manda a proposta pelo Zapp respeitando a trava K3: modelo aprovado, janela de horario e opt-out. Isso substitui o robo 1714. O cartao fecha em 'Enviado' e o follow-up passa a ser do Champions. A aprovacao (robo 490) vira pedido no Champions. Orcamento que expira antes do envio sai do quadro como perdido. Retorno do Champions que falha vira tarefa para o admin reprocessar.

- **Quadro:** Orcamentos — Revisar PDF (doing) → Enviar ao cliente (todo) → Enviado (passa ao Champions) (done) → Perdido (cancelled)
- **Regra:** Cartao entra em 'Revisar PDF' → Conferir o PDF da proposta - orcamento {n} · resp.: closer dono do orcamento · prazo: sem prazo definido nas fontes (pergunta ao dono) · conclui: manual (o cartao vai a 'Enviar ao cliente')
- **Regra:** orcamento.enviado aceito pelo Champions → Mover o cartao para 'Enviado' e encerrar o lembrete de follow-up proprio do Gifts · resp.: robo do quadro · prazo: imediato · conclui: por_evento orcamento.enviado
- **Regra:** Rotina diaria daily-expire-quotes marca o orcamento como expirado antes do envio → Cancelar a tarefa aberta e mover o cartao para 'Perdido' · resp.: robo do quadro · prazo: diario (03:30) · conclui: robo (o motivo 'expirado' nao esta na lista fechada: o dono decide se entra)
- **Regra:** Falha no retorno do Champions (crm-callback-alerts) → Reprocessar retorno do Champions - orcamento {n} (/admin/v4-callbacks) · resp.: admin do Gifts · prazo: sem prazo definido nas fontes · conclui: manual
- **Rotina/departamento:** Comercial (Closer): proposta pronta e envio; Admin: reprocessar retornos
- **Substitui no Bitrix:** Orcamento 7 etapas 'Revisao PDF' e 'Enviar': n8n 'Proposta Comercial PDF', robo 1714 (WhatsApp e move para Negociacao), robo 490 (aprovado -> negocio no funil 30)
- **Depende de:** 62 (B2-01), 65 (B2-04), 4 (A-04), 18 (A-18), 20 (A-20), 22 (A-22), 23 (A-23)
- **Pronto quando:** O botao de envio entrega ao Champions o orcamento com os itens, e nao so o cabecalho. O cartao fecha em 'Enviado' quando o Champions confirma. Para isso o evento orcamento.enviado precisa entrar no registro de contratos: hoje ele nao existe (relatorio, secao 5, item 9). Nenhuma mensagem ao cliente sai do Gifts. Um orcamento que expira ainda em montagem sai do quadro como 'Perdido'. Um retorno do Champions que falha aparece como tarefa na fila do admin.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:156-159,177-178,635; sistemas-lote-4.json:522-545,582-605,661-672; rotinas-jornada-1.json:239-252; rotinas-n8n.json:342-360

### 67. Abrir no Gifts o quadro 'Catalogo' para excecoes de carga, imagem, NCM, gravacao e alertas a Compras  `B2-06`

**Sistema:** Promo Gifts V4 · **Tipo:** rotina · **Estado:** a construir

As cargas automaticas dos fornecedores continuam rodando no n8n. Quando algo foge do normal, nasce uma tarefa para quem cuida do catalogo: fornecedor parado, SKU que sumiu, foto ruim, NCM sugerido por IA, produto sem modelo de gravacao. Modelos de gravacao por categoria passam pela aprovacao do dono, e ajustes da ficha FTPT pela aprovacao do lider tecnico do Fast. Os alertas de estoque e preco para Compras viram rotinas com agenda. Como a doc nao define quadro para Importacao/Catalogo (DD-88), o nome e o responsavel sao uma proposta que o dono precisa confirmar.

- **Quadro:** Catalogo (proposta; sem quadro definido na DD-88) — A tratar (todo) → Em tratamento (doing) → Aguardando fornecedor ou aprovacao (waiting) → Resolvido (done) → Descartado (cancelled)
- **Regra:** Fornecedor fica 2 ciclos sem atualizar, a sincronia passa de 4 h ou mais de 5% dos itens dao erro → Tratar fornecedor parado - {fornecedor} · resp.: responsavel pelo catalogo (time de Produtos; cargo a nomear) · prazo: sem prazo definido nas fontes · conclui: manual
- **Regra:** SKU some da carga do fornecedor (R4) → Autorizar desativacao de SKU {sku} · resp.: time de Produtos/Compras · prazo: sem prazo definido · conclui: no_dono: product_deactivation_requests decidido
- **Regra:** QA de imagem (n8n 228) ou NCM sugerido por IA (n8n 134) → Corrigir imagem / Validar NCM - {produto} · resp.: responsavel pelo catalogo · prazo: sem prazo definido · conclui: manual
- **Regra:** Produto sem modelo de gravacao (R9); modelo por categoria em RASCUNHO; ftpt.ajuste_proposto do Fast → Configurar gravacao / Aprovar modelo de gravacao da categoria / Aprovar ajuste da FTPT · resp.: time de Produtos; dono (modelos e tabelas); lider tecnico do Fast (FTPT) · prazo: sem prazo definido · conclui: no_dono: aprovacao registrada
- **Regra:** Agenda: diaria (itens 'hot'), urgente (ruptura em menos de 3 dias), semanal (ABC), mensal (negociacao); 3 ocorrencias com o fornecedor em 90 dias (GI-33) → Alerta de estoque e preco para Compras / Marcar fornecedor com reincidencia · resp.: Compras (analista de compras) · prazo: conforme a agenda · conclui: manual
- **Rotina/departamento:** Produtos/Compras e Catalogo: manutencao do catalogo e entrada de fornecedores, cargas (n8n como motor), qualidade de imagem e NCM, governanca de gravacao, alertas de estoque e preco
- **Substitui no Bitrix:** n8n de catalogo 11, 29, 134, 176, 228, 255/256, 258/263/265, 298/300 e 'Classificar Grupo Produto - SPA ITEM NEGOCIO'; SPAs 1958 (ficha das tecnicas) e 2034 (cotacao de gravacao); SPA 1466 Produtos nao migra
- **Depende de:** 3 (A-03), 12 (A-12), 13 (A-13), 23 (A-23), 26 (A-26), 32 (A-32)
- **Pronto quando:** O dono confirma o quadro e o cargo responsavel. Um fornecedor sem carga por 2 ciclos gera uma unica tarefa em 'A tratar'. Desativar um SKU so acontece depois da aprovacao registrada. Os 4 alertas de Compras saem na agenda sem ninguem iniciar. As cargas normais nao geram tarefa.
- **Evidência:** sistemas-lote-4.json:606-660; rotinas-departamentos.json:98,124; rotinas-n8n.json:680-718

### 68. Montar no Design o quadro 'Criacao' (um cartao por produto) e o quadro do grupo TIME | ARTES  `B2-07`

**Sistema:** Promo Design V2 · **Tipo:** kanban · **Estado:** a construir

Hoje o Design nao tem quadro nenhum, e a distribuicao aos designers e feita no Trello. Passa a existir o quadro 'Criacao', com um cartao por produto e 8 colunas que juntam os funis 52 (Coordenacao) e 56 (Designer) da SPA 1114 e os estados de mockup da SPA 2284. A visao do designer deixa de ser um funil separado e vira o filtro 'meus cartoes'. 'Prioridades' vira o campo de prioridade, nao uma coluna. As tarefas avulsas do grupo TIME | ARTES ganham um quadro proprio com as colunas que o time ja usa no Bitrix.

- **Quadro:** Criacao — Aguardando distribuicao (backlog) → Fila do designer (todo) → Em criacao (doing) → Correcao (doing) → Aprovacao da coordenacao (motivo: coordenacao) (waiting) → Enviado ao vendedor/cliente (motivo: cliente) (waiting) → Aprovado pelo cliente (done) → Reprovado (cancelled) → TIME | ARTES: Aguardando (todo) → TIME | ARTES: Em andamento (doing) → TIME | ARTES: Revisao Pendente (waiting) → TIME | ARTES: Concluida (done)
- **Regra:** Designer arrasta para 'Em criacao' acima do limite pessoal → Recusar o movimento (limite pessoal de 3 do modulo) · resp.: designer · prazo: no ato · conclui: robo
- **Regra:** Tarefa avulsa criada no grupo TIME | ARTES → Tarefa avulsa do time de Artes (modelo de tarefa) · resp.: quem o coordenador de Artes escolher · prazo: definido por quem cria · conclui: manual
- **Rotina/departamento:** Arte - Criacao: layout e mockup; grupo TIME | ARTES: tarefas avulsas
- **Substitui no Bitrix:** SPA 1114 Artes | Criacao funil 52 (Aguardando Fila -> Prioridades -> Em Criacao -> Correcao -> Aprovacao Coordenador -> Enviado Vendedor -> Aprovado Cliente [S] / Pendencias [F]) e funil 56 Designer; SPA 2284 Item | Orcamento (MOCKUP PENDENTE -> EM CRIACAO -> AGUARDANDO -> APROVADO / REPROVADO); colunas do grupo TIME | ARTES; Trello
- **Depende de:** 2 (A-02), 3 (A-03), 4 (A-04), 5 (A-05), 13 (A-13), 34 (A-34)
- **Pronto quando:** No Design aparecem dois quadros separados, 'Criacao' (8 colunas) e 'TIME | ARTES' (4 colunas), lidos de tarefa_quadros/tarefa_colunas e nao das colunas fixas. Hoje o modulo so mostra o primeiro quadro ativo de cada time (colunasPorTime.ts:34-41). Por isso, ou os dois quadros ficam em times diferentes (Criacao e Artes em geral), ou esta etapa espera a entrega de varios quadros por time. O designer ve so os proprios cartoes e a coordenacao ve todos. Um cartao reprovado aparece na coluna 'Reprovado'.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:182-201,543-551; rotinas-kanban-automacao.json:52-62; rotinas-jornada-1.json:1576-1600; rotinas-departamentos.json:30; sistemas-lote-1.json:1120,1123-1146; src/hooks/tasks/colunasPorTime.ts

### 69. Criar a regra 5: um mockup por item com prazo de 8 h uteis, atribuido so a designer de Arte-Criacao  `B2-08`

**Sistema:** Promo Design V2 · **Tipo:** regra · **Estado:** a construir

Cada pedido de layout que chega do Gifts vira um cartao 'Criar mockup' por produto, com prazo de 8 h uteis (RN-16). O prazo reinicia a cada rodada de correcao. A coordenacao distribui (ou o rodizio entre designers livres), e so quem e do departamento Arte-Criacao pode ser escolhido, como faziam os robos 754/764. A prioridade alta coloca o cartao no topo da fila. A tarefa so fecha quando o mockup daquele item e aprovado. Pedido sem briefing volta ao vendedor com tarefa.

- **Quadro:** Criacao — Aguardando distribuicao (backlog) → Fila do designer (todo) → Em criacao (doing)
- **Regra:** layout.solicitado (chave {orcamento}:{item}) → Criar mockup orc {n} item {k} · resp.: fila do time Criacao; a coordenacao de Criacao distribui ou o rodizio escolhe, so entre designers do departamento Arte-Criacao · prazo: 8 h uteis (RN-16) · conclui: por_evento mockup.aprovado (mesma chave)
- **Regra:** layout.solicitado com prioridade alta → Mesma tarefa, com prioridade high e no topo da 'Fila do designer' · resp.: designer de Arte-Criacao · prazo: 8 h uteis · conclui: por_evento mockup.aprovado
- **Regra:** Coordenacao marca 'sem briefing' em 'Aguardando distribuicao' → Completar briefing e logo - orcamento {n} · resp.: closer dono do orcamento · prazo: sem prazo definido nas fontes · conclui: manual
- **Rotina/departamento:** Arte - Criacao (coordenador de Criacao e designer): criacao de layout/mockup
- **Substitui no Bitrix:** Robo 522 + BizProc 4776 (cartao em Artes e um mockup por item na 2284); robos 754/764 do funil 52 ('Fila' e 'Prioridades', cartao do designer no funil 56 so se o Design Responsavel e de Arte-Criacao)
- **Depende de:** 68 (B2-07), 8 (A-08), 9 (A-09), 11 (A-11), 14 (A-14), 17 (A-17)
- **Pronto quando:** Um orcamento com 3 produtos gera 3 cartoes em 'Aguardando distribuicao', cada um com prazo de 8 h uteis contado no expediente do time. Reenviar o mesmo evento nao duplica. A tela nao deixa atribuir a um designer de fora de Arte-Criacao. Arrastar para 'Aprovado' sem o evento e recusado (conclusao_por_evento). A tarefa fecha sozinha quando chega o mockup.aprovado do item.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:210,216; rotinas-kanban-automacao.json:430; sistemas-lote-1.json:1123-1146; rotinas-jornada-1.json:199-220,1576-1600; rotinas-decisoes.json:672-692; rotinas-departamentos.json:30-31; sql/promo_tarefas_modelo.sql:321-348,490-496,944-946,994

### 70. Ligar o robo de avisos do layout: 4 h a coordenacao, 24 h coordenacao e diretoria, 2 h antes ao designer  `B2-09`

**Sistema:** Promo Design V2 · **Tipo:** robo · **Estado:** a construir

O prazo do mockup e de 8 h uteis (decisao do dono, secao 4.2). Os tempos do robo 4810 do Bitrix passam a ser faixas de aviso. Com 4 h sem designer, a coordenacao e avisada. Com 24 h, sobe para coordenacao e diretoria. Faltando 2 h para vencer, o designer e lembrado, e no vencimento a coordenacao recebe o atraso. Assim nenhum pedido de layout fica esquecido na fila, e a diretoria so entra quando o atraso e grande.

- **Quadro:** Criacao — Aguardando distribuicao (backlog) → Em criacao (doing)
- **Regra:** Cartao 4 h uteis em 'Aguardando distribuicao' sem designer → Aviso: mockup sem designer - orcamento {n} item {k} · resp.: coordenador de Criacao · prazo: 4 h uteis apos a entrada · conclui: robo (aviso pelo Zapp)
- **Regra:** Cartao 24 h sem designer → Aviso escalado: mockup parado - orcamento {n} item {k} · resp.: coordenador de Criacao e diretoria · prazo: 24 h apos a entrada · conclui: robo
- **Regra:** Faltam 2 h para vencer o prazo de 8 h → Lembrete: mockup vence em 2 h · resp.: designer atribuido · prazo: 6 h uteis apos a entrada · conclui: robo
- **Regra:** Prazo de 8 h vencido → Aviso de atraso do mockup · resp.: coordenador de Criacao · prazo: no vencimento · conclui: robo
- **Rotina/departamento:** Arte - Criacao: controle de prazo do layout
- **Substitui no Bitrix:** BizProc 4810 (4 h corridas sem designer avisa a coordenacao; 24 h avisa coordenacao e diretoria)
- **Depende de:** 69 (B2-08), 23 (A-23), 29 (A-29), 30 (A-30)
- **Pronto quando:** Num ensaio, um cartao deixado sem designer recebe o aviso a coordenacao com 4 h uteis e o aviso a coordenacao e a diretoria com 24 h, cada aviso uma unica vez. O designer recebe o lembrete 2 h antes do fim. O prazo exibido no cartao continua 8 h uteis.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:217,569,614; rotinas-kanban-automacao.json:52-62; rotinas-jornada-1.json:1580-1582; rotinas-departamentos.json:30

### 71. Criar a 'Revisao de Layout' da coordenacao, com aprovar enviando ao vendedor e reprovar voltando ao designer  `B2-10`

**Sistema:** Promo Design V2 · **Tipo:** aprovacao · **Estado:** a construir

Quando o designer termina e manda o cartao para 'Aprovacao da coordenacao', a coordenadora de Criacao recebe a tarefa 'Revisao de Layout', com o checklist tecnico (300 dpi, CMYK, versoes numeradas). Se aprova, o cartao vai a 'Enviado ao vendedor/cliente' e o Gifts/Champions e avisado (layout.entregue). Se reprova, escolhe o motivo numa lista fixa e o cartao volta a 'Correcao' com o mesmo designer. Isso substitui os robos 1734 e 1786 do Bitrix, que so moviam o cartao e nunca criavam tarefa de revisao.

- **Quadro:** Criacao — Aprovacao da coordenacao (motivo: coordenacao) (waiting) → Correcao (doing) → Enviado ao vendedor/cliente (motivo: cliente) (waiting)
- **Regra:** Cartao entra em 'Aprovacao da coordenacao' → Revisao de Layout - orcamento {n} item {k} (checklist tecnico obrigatorio) · resp.: coordenador de Criacao · prazo: 2 h uteis (DD-84 pendente) · conclui: decisao registrada: aprovar ou reprovar com motivo
- **Regra:** Revisao aprovada → Mover para 'Enviado ao vendedor/cliente' e emitir layout.entregue · resp.: robo do quadro · prazo: imediato · conclui: robo
- **Regra:** Revisao reprovada com motivo → Mover para 'Correcao' com o mesmo designer e reiniciar as 8 h uteis · resp.: designer original · prazo: 8 h uteis · conclui: robo
- **Rotina/departamento:** Arte - Criacao: revisao de layout pela coordenacao
- **Substitui no Bitrix:** Robo 1734 (funil 56 'Aprovacao | Coordenador'), robo 1786 ('Aprovado | Coordenador' devolve ao vendedor; o 2406, apagado, nao devolvia ao orcamento), robo 756 ('Correcao | Layout'); 'Revisao de Layout' da fila 32-41 (sem regra numerada, NAO VERIFICADO)
- **Depende de:** 68 (B2-07), 6 (A-06), 14 (A-14), 19 (A-19), 20 (A-20), 26 (A-26)
- **Pronto quando:** Mandar um cartao para 'Aprovacao da coordenacao' cria a tarefa para a coordenadora de Criacao. Aprovar sem marcar o checklist e recusado. Aprovar move o cartao e emite layout.entregue. Reprovar exige motivo da lista e devolve o cartao ao mesmo designer com novo prazo.
- **Evidência:** rotinas-kanban-automacao.json:52-62,347,431; rotinas-jornada-1.json:1583-1585,1590-1591; PROCESSOS-BITRIX24-POR-SISTEMA.md:218; rotinas-decisoes.json:672-692; sistemas-lote-1.json:1123-1146

### 72. Fechar o mockup pela aprovacao do cliente por link publico e acionar a coordenacao na 3a reprovacao  `B2-11`

**Sistema:** Promo Design V2 · **Tipo:** evento · **Estado:** parcial

Hoje o link publico de aprovacao ja grava a decisao do cliente no Design, mas nao avisa ninguem. Passa a emitir mockup.aprovado, que fecha a tarefa do mockup e move o cartao para 'Aprovado pelo cliente'. Uma reprovacao do cliente, ou uma correcao pedida pelo vendedor no Gifts, volta o cartao a 'Correcao' com o mesmo designer. As rodadas nao tem limite e o contador e so informativo (RN-23). Na 3a reprovacao do mesmo item, a coordenacao recebe a tarefa de rever o briefing ou orientar o designer.

- **Quadro:** Criacao — Enviado ao vendedor/cliente (motivo: cliente) (waiting) → Correcao (doing) → Aprovado pelo cliente (done) → Reprovado (cancelled)
- **Regra:** Cliente aprova pelo link publico (approval_tokens aprovado) → Emitir mockup.aprovado e mover o cartao para 'Aprovado pelo cliente' · resp.: robo do quadro · prazo: imediato · conclui: por_evento mockup.aprovado (fecha a regra 5)
- **Regra:** Cliente reprova pelo link ou chega layout.correcao do Gifts → Corrigir mockup orc {n} item {k} (rodada {r}) · resp.: designer original · prazo: 8 h uteis por rodada · conclui: manual (volta a 'Aprovacao da coordenacao')
- **Regra:** Contador de reprovacoes do item chega a 3 (RN-23) → Rever briefing ou orientar o designer - orcamento {n} item {k} · resp.: coordenador de Criacao · prazo: sem prazo definido nas fontes · conclui: manual
- **Regra:** Link de aprovacao expira (7 dias) → Reenviar link de aprovacao ao cliente · resp.: closer dono do orcamento · prazo: sem prazo definido · conclui: manual
- **Rotina/departamento:** Arte - Criacao: aprovacao do mockup pelo cliente e correcao de layout
- **Substitui no Bitrix:** SPA 2284 etapas AGUARDANDO APROVACAO -> APROVADO / REPROVADO; no Bitrix a aprovacao ia pelo vendedor com a proposta via n8n (servidor 'Enviar para Clientes - Aprovacao'); 'Correcao | Layout' 1716 -> 756
- **Depende de:** 69 (B2-08), 71 (B2-10), 14 (A-14), 21 (A-21), 22 (A-22)
- **Pronto quando:** Aprovar pelo link emite mockup.aprovado, a tarefa do mockup fecha e o Gifts conta o item como aprovado. A 3a reprovacao do mesmo item cria uma unica tarefa para a coordenacao. A 4a nao bloqueia o item: a regra so informa.
- **Evidência:** sistemas-lote-1.json:1148-1162; rotinas-jornada-1.json:222-237,1585; rotinas-departamentos.json:31; rotinas-kanban-automacao.json:52-62

### 73. Montar o quadro 'Fechamento de O.S.' e ligar a regra 15 'Fechar O.S.', que fecha pelo evento os.fechada  `B2-12`

**Sistema:** Promo Design V2 · **Tipo:** regra · **Estado:** a construir

Cada item de pedido liberado vira um cartao de fechamento de O.S. A tarefa e da arte-final, com prazo no mesmo dia util, e so fecha quando a O.S. e de fato fechada no Design (evento os.fechada). Assim ninguem marca como feito sem ter feito. 'Urgente' deixa de ser coluna e vira prioridade urgente. O coordenador de fechamento e avisado quando entra uma solicitacao, no lugar do robo 3078. Os dois eventos ja estao no registro, mas a chave 'os:{id}:v{ciclo}' nao serve para a regra: o os.aberta nao traz o id da O.S. nem o ciclo, e com ela todas as O.S. cairiam numa unica tarefa. A regra usa a chave pedido + item, que vem nos dois eventos.

- **Quadro:** Fechamento de O.S. — Solicitacoes (backlog) → Programado (todo) → Diario (todo) → Realizando (doing) → Correcao (doing) → Aprovacao de Compras (motivo: Compras) (waiting) → Finalizado (done) → Cancelada (motivo obrigatorio) (cancelled)
- **Regra:** os.aberta (item do pedido liberado) → Fechar O.S. do item {champions_item_id} · resp.: fila Arte-Final (o coordenador de Arte-Final distribui) · prazo: fim do mesmo dia util (DD-65 / C2-10, a confirmar), pelo campo prazo do os.aberta · conclui: por_evento os.fechada, chave {champions_pedido_id}:{champions_item_id}
- **Regra:** os.aberta de pedido urgente (o campo de urgencia precisa entrar no os.aberta; hoje nao existe) → Mesma tarefa, com prioridade urgent · resp.: fila Arte-Final · prazo: fim do mesmo dia util · conclui: por_evento os.fechada (mesma chave)
- **Regra:** Cartao entra em 'Solicitacoes' → Aviso ao coordenador de fechamento · resp.: coordenador de Arte-Final · prazo: imediato · conclui: robo (aviso pelo Zapp; o motor ainda nao tem aviso com texto proprio)
- **Regra:** Cartao parado por inconsistencia na venda ou por pausa pedida por Compras, gestor ou vendedor → Registrar o motivo de espera obrigatorio (substitui 'Pendencias') · resp.: arte-finalista · prazo: no ato · conclui: manual
- **Rotina/departamento:** Arte - Fechamento de O.S. (coordenador de fechamento e arte-finalista)
- **Substitui no Bitrix:** SPA 1118 Fechamento | O.S funil 54: Solicitacoes -> Programado / Urgente / Diario -> Realizando -> Correcao -> Aprovacao | Compras -> Aprovado -> Finalizado [S] / Pendencias [F]; robo 1810 (cria a O.S.), robo 3078 (avisa o coordenador), n8n 25 e 26 (Artes - Fechamento Concluido / Novo Pedido)
- **Depende de:** 2 (A-02), 11 (A-11), 13 (A-13), 20 (A-20), 29 (A-29)
- **Pronto quando:** Dois os.aberta de itens diferentes geram duas tarefas 'Fechar O.S.' em 'Solicitacoes', cada uma com prazo ate o fim do dia util. Reenviar o mesmo os.aberta nao duplica. Arrastar para 'Finalizado' a mao e recusado (trava conclusao_por_evento). Um os.fechada do mesmo pedido e item conclui a tarefa certa e nenhuma outra. Um pedido urgente aparece com prioridade urgente, sem coluna propria.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:189,204,211,213,219; contratos/registro.json:202-223; contratos/eventos/os.aberta/v1.json:15-18 (ids obrigatorios: so pedido e item); contratos/eventos/os.fechada/v1.json; edge/_shared/promo-tarefas/inbox.ts:39; sql/promo_tarefas_modelo.sql:338-348,490-496,836-842,944-946,990-996; rotinas-kanban-automacao.json:64-74,440; rotinas-jornada-1.json:1660-1682; rotinas-departamentos.json:32

### 74. Exigir a ficha tecnica e a aprovacao de Compras antes de finalizar a O.S. e levar o layout no os.fechada  `B2-13`

**Sistema:** Promo Design V2 · **Tipo:** aprovacao · **Estado:** a construir

O cartao so sai de 'Realizando' com a ficha tecnica completa: tecnica, local, tamanho, cores/Pantone, nuance, quem aprova a primeira peca e quantidades, herdando a FTPT. Isso substitui a SPA 2042. No item fabricado, o cartao espera em 'Aprovacao de Compras' e so avanca quando o Supply aprova (os.aprovada_compras). A tiragem (vendida x 1,02 arredondada para cima, robo 4518) e calculada pelo Design/Supply e nao vira tarefa. O arredondamento e o +3% de vidro e porcelana o dono confirma. O arquivo final (robo 1458) segue dentro do os.fechada, para Supply e Fast receberem arte, mockup, cores e numero do pedido.

- **Quadro:** Fechamento de O.S. — Realizando (doing) → Aprovacao de Compras (motivo: Compras) (waiting) → Finalizado (done)
- **Regra:** Cartao tenta sair de 'Realizando' → Preencher a ficha tecnica (checklist obrigatorio herdado da FTPT) · resp.: arte-finalista · prazo: dentro do prazo da regra 15 · conclui: manual (trava de coluna por campo preenchido)
- **Regra:** Item fabricado entra em 'Aprovacao de Compras' → Aguardar os.aprovada_compras e voltar o cartao para finalizar · resp.: robo do quadro (quem aprova e o analista de Compras, no Supply) · prazo: mesmo dia util (a confirmar) · conclui: por_evento os.aprovada_compras
- **Regra:** Cartao movido para 'Finalizado' → Emitir os.fechada com arquivo final (URL assinada + sha256), mockup, cores e numero do pedido · resp.: robo do quadro · prazo: imediato · conclui: robo
- **Rotina/departamento:** Arte - Fechamento de O.S.; Compras aprova a ficha
- **Substitui no Bitrix:** SPA 2042 Ficha Tecnica Artes/Fechamento; SPA 1118 etapas 'Aprovacao | Compras' e 'Aprovado'; BizProc 4518 (tiragem x1,02); robo 1458 (copia o layout para a Ordem de Compra 2216)
- **Depende de:** 73 (B2-12), 6 (A-06), 15 (A-15), 22 (A-22), 25 (A-25)
- **Pronto quando:** Sair de 'Realizando' com campo da ficha vazio e recusado. Um item fabricado fica parado em 'Aprovacao de Compras' ate chegar os.aprovada_compras. O payload de os.fechada leva o arquivo e o numero do pedido, e a quantidade ajustada e calculada pela funcao, nunca digitada na tarefa.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:184,189,220-221,615; sistemas-lote-1.json:1164-1188; rotinas-jornada-1.json:471-497,1663-1668; rotinas-departamentos.json:32

### 75. Controlar suprimentos internos por mínimo e máximo no Finance e pedir a reposição ao Compras por tarefa  `B2-14`

**Sistema:** Promo Finance V2 (insumos internos e patrimônio, RN-32) → Promo Supply V2 (solicitação interna) + Loggi Flow V2 (retirada de carga aérea) · **Tipo:** regra · **Estado:** a construir

Os insumos internos (escritório, limpeza, embalagem de uso interno) ficam no Finance com mínimo, máximo e consumo por setor; quando um item cai abaixo do mínimo, nasce no Compras a solicitação interna 'Repor {insumo}' no quadro Time Compras (B3-02). Carga aérea com 'retira' vira tarefa da Logística para buscar no terminal com a minuta. Efeito: a SPA 1370 Suprimentos ganha dono e o setor para de ficar sem insumo, enquanto o Estoki fica só com produto de venda.

- **Quadro:** Time Compras (Supply) — Reposição pedida (backlog) → Cotando (doing) → Aguardando entrega (waiting) → Entregue ao setor (done)
- **Regra:** insumo interno abaixo do mínimo no Finance (evento novo, a registrar no contrato) → Repor {insumo} para {setor} · resp.: fila Compras (time Compras) · prazo: a definir pelo dono (NÃO VERIFICADO) · conclui: por_evento da entrega registrada no Finance
- **Regra:** carga aérea com 'retira' registrada → Retirar a carga no terminal com a minuta · resp.: fila Logística · prazo: NÃO VERIFICADO · conclui: manual
- **Rotina/departamento:** Controladoria: Suprimentos internos; Variação: insumos internos e entrada por aéreo/importação
- **Substitui no Bitrix:** SPA 1370 Suprimentos (sem par no alvo); compras internas DP 1566, Limpeza 1388 e TI 1362 já estão na B3-02
- **Depende de:** 78 (B3-02), 133 (B5-13), 16 (A-16)
- **Pronto quando:** Baixar um insumo de teste abaixo do mínimo no Finance faz aparecer 'Repor' no quadro Time Compras com setor e quantidade; a entrega registrada fecha a tarefa; nenhum insumo interno aparece no estoque do Estoki.
- **Evidência:** rotinas-departamentos.json:79 (04-DEPARTAMENTOS.md:517; 05-COLABORADORES.md:135); rotinas-jornada-1.json:1457-1470 (03-JORNADA-DO-PEDIDO.md:359,362); PROCESSOS-BITRIX24-POR-SISTEMA.md:232 (Suprimentos 1370)

### 76. Cancelar as O.S. do pedido cancelado, reprocessar a fila de integracao e registrar Marketing como pendente  `B2-15`

**Sistema:** Promo Design V2 · **Tipo:** rotina · **Estado:** a construir

Quando o Champions cancela um pedido ja formalizado, o Design cancela sozinho os cartoes de criacao e de fechamento daquele pedido, com o motivo 'Pedido cancelado'. A coordenacao de Artes recebe a tarefa de registrar as horas e os arquivos ja feitos, para o custo voltar ao Champions. Evento de integracao que morre apos 8 tentativas, ou e pulado (por exemplo, tecnica sem mapa), vira tarefa para o admin reprocessar. A rotina de marketing de 2023-24 nao tem quadro definido (DD-88) e fica registrada como pendente do dono, sem regra criada.

- **Quadro:** Criacao e Fechamento de O.S. — Reprovado (Criacao) (cancelled) → Cancelada (Fechamento de O.S.) (cancelled)
- **Regra:** pedido.cancelado (Champions) → Cancelar os cartoes abertos do pedido {n} com motivo 'Pedido cancelado' · resp.: robo dos quadros · prazo: imediato · conclui: robo
- **Regra:** pedido.cancelado com trabalho ja feito → Registrar horas e arquivos do pedido {n} cancelado · resp.: coordenador de Artes · prazo: sem prazo definido nas fontes · conclui: manual
- **Regra:** integration_queue em 'dead' (8 tentativas) ou 'skipped' → Reprocessar evento {tipo} / mapear tecnica {tecnica} · resp.: admin do Design · prazo: sem prazo definido nas fontes · conclui: manual (botao 'Reprocessar' em /integrations)
- **Rotina/departamento:** Artes: cancelamento de O.S. por pedido cancelado; Admin: reprocessar fila de integracao; Marketing: rotina 2023-24 (pendente)
- **Substitui no Bitrix:** nenhuma (melhoria propria) para o cancelamento e a fila; rotina de marketing 2023-24 (calendario, stories, video semanal, datas comemorativas) sem quadro no Bitrix nem no alvo
- **Depende de:** 68 (B2-07), 73 (B2-12), 4 (A-04), 15 (A-15), 17 (A-17), 20 (A-20)
- **Pronto quando:** Um pedido.cancelado cancela todos os cartoes abertos daquele pedido nos dois quadros, com motivo, e cria uma unica tarefa de registro de horas quando ja havia trabalho. Um evento 'dead' aparece como tarefa para o admin. O plano lista 'quadro do Marketing' como decisao pendente do dono.
- **Evidência:** rotinas-departamentos.json:34,97,124; sistemas-lote-1.json:1183,1204-1216,1225; contratos/registro.json:262-272


---

## Bloco B3 — Compras e producao: Promo Supply V2 e Fast Gravacoes V2

_Unificar as SPAs de compras do Bitrix (2212, 2216, 2226, 1440, 1186, 1370, 1444, 1998, 2074, compras internas) no quadro 'Compras' do Supply, e as 20 SPAs de gravacao com estudios por maquina, telas/cliches, manuseio e requisicao de materiais nos quadros 'Gravacao' (maquina como recurso, nao quadro) e 'Manuseio' do Fast, com as regras de cotacao, pagamento, comprovante, OCF, primeira peca, agendamento e manuseio, alem das rotinas de turno, TPM e cronograma. Supply ~12, Fast ~11._

### 77. Montar o quadro 'Compras' único do Supply com as 11 colunas  `B3-01`

**Sistema:** Promo Supply V2 · **Tipo:** kanban · **Estado:** parcial

Junta num quadro só as SPAs de compras do Bitrix: 2212/1580, 2216/1596, 2226/1606, 1440, 1186 (a antiga, somada à 2.0 pela DD-44), 1370, 1444, 1998, 2074 (destino NÃO VERIFICADO na doc) e 1366 Compras|Gravação, que faltava na doc. Cada item do pedido vira uma tarefa que anda da solicitação até 'Liberado para coleta'. Os rankings 'mais barato' e 'mais rápido' passam a aparecer na tela, e 'risco de atraso' e 'atrasada' viram cor pelo prazo, sem colunas próprias. Efeito: o comprador vê toda a fila de compras num lugar só, e não mais espalhada em 10 SPAs, WhatsApp e planilha.

- **Quadro:** Compras — Solicitações de compra (backlog) → Alinhar com o comercial (todo) → Cotando (doing) → Escolher fornecedor (doing) → Emitir OC (todo) → Aguardando pagamento (Finance) (waiting) → Em produção no fornecedor (doing) → Aprovar peça piloto (waiting) → Liberado para coleta (done) → Pendências (waiting) → Cancelado (cancelled)
- **Regra:** cartão movido para 'Aguardando pagamento (Finance)' → Gravar motivo de espera fixo 'Finance' · resp.: robô do quadro (identidade própria) · prazo: na hora · conclui: robo
- **Regra:** cartão movido para 'Pendências' → Informar motivo da pendência (lista fechada: fornecedor, comercial, triagem, Finance, outro) · resp.: Comprador da OC · prazo: na hora (o movimento é recusado sem motivo) · conclui: manual
- **Regra:** cartão movido para 'Cancelado' → Informar motivo de cancelamento de lista fechada; nada é excluído (travas C1-C3) · resp.: Comprador da OC; decisão do coordenador comercial depois de compra.criada · prazo: na hora · conclui: manual
- **Rotina/departamento:** Compras (Analista/Comprador e Coordenador de Compras): fila única de compras do pedido
- **Substitui no Bitrix:** SPAs 2212 Solicitação|Revenda (funil 1580), 2216 Ordem|Compra (1596), 2226 Acompanhamento|Pedidos (1606), 1440 Acompanhamentos|Compras, 1186 Gestão|Compras, 1370 Suprimentos, 1444 Ordem|Serviço, 1998 Cotação|Compras, 2074 Cotações|Fornecedores, 1366 Compras|Gravação; kanbans próprios /solicitacoes, /kanban e /acompanhamento do Supply
- **Depende de:** 2 (A-02), 3 (A-03), 4 (A-04), 5 (A-05), 13 (A-13)
- **Pronto quando:** No Supply, a tela de tarefas abre o quadro 'Compras' com as 11 colunas nesta ordem, e cada coluna grava o status do motor indicado. Mover para 'Pendências' ou 'Cancelado' sem motivo é recusado. 'Aguardando pagamento' grava o motivo 'Finance' sozinho. Em 'Em produção no fornecedor', os cartões aparecem verdes, amarelos ou vermelhos conforme o prazo.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:225-259,280,593; tarefas200/rotinas-kanban-automacao.json:77-86; tarefas200/rotinas-jornada-1.json:1682-1700; tarefas200/sistemas-lote-1.json:347-361; promo-tarefas/sql/promo_tarefas_modelo.sql:370,402; tarefas200/motor-promo-tarefas.md:63

### 78. Criar o quadro 'Time Compras' para tarefas avulsas e compras internas  `B3-02`

**Sistema:** Promo Supply V2 · **Tipo:** kanban · **Estado:** a construir

As colunas que o grupo TIME|COMPRAS usa hoje no Bitrix viram um segundo quadro do time, para as tarefas avulsas e delegadas da coordenação. As compras internas de DP (1566), limpeza (1388) e TI (1362), que pelo SU-41 vêm para o Supply, entram aqui como compra do tipo 'interna': sem tiragem +2% e sem cliente. Efeito: compra da casa não se mistura mais com compra de pedido de cliente, e as tarefas soltas do time deixam de viver no grupo do Bitrix.

- **Quadro:** Time Compras — Compra pendente (todo) → Materiais comprados (doing) → Gravação pendente (waiting) → Aprovar fechamento (waiting) → Concluída (done) → Pendências (waiting) → Cancelada (cancelled)
- **Regra:** pedido de compra interna aberto por DP, Limpeza ou TI pelo modelo 'Compra interna' no Supply → Comprar {item} para {departamento} (compra interna) · resp.: fila Compras (Comprador) · prazo: 1 dia útil (proposta, sem regra do dono) · conclui: manual
- **Regra:** Coordenador de Compras cria e delega uma tarefa avulsa → Tarefa avulsa (tipo = 'avulsa') com checklist · resp.: Comprador escolhido pelo Coordenador de Compras · prazo: prazo dado por quem criou; só quem criou ou o chefe muda · conclui: manual
- **Rotina/departamento:** Compras: tarefas do grupo do time e compras internas de DP, Limpeza e TI
- **Substitui no Bitrix:** Colunas próprias do grupo TIME|COMPRAS (Compra pendente → Materiais comprados → Gravação pendente → Aprovar Fechamento → Concluída → Pendências); SPAs de compras internas DP 1566, Limpeza 1388 e TI 1362 (SU-41)
- **Depende de:** 3 (A-03), 4 (A-04), 7 (A-07), 13 (A-13), 33 (A-33)
- **Pronto quando:** O Supply mostra o quadro 'Time Compras' com as 7 colunas. Um pedido de compra interna de TI vira tarefa na fila de Compras, sem quantidade +2%. Uma tarefa avulsa criada pelo coordenador aparece para o comprador e só o criador ou o chefe consegue mudar o prazo.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:237,539-540,545-551

### 79. Gerar 'Cotar e comprar' e 'Liberar compra do fabricado' com a tiragem já calculada  `B3-03`

**Sistema:** Promo Supply V2 · **Tipo:** regra · **Estado:** parcial

Cada item liberado do pedido (evento pedido.criado) cria uma tarefa em 'Solicitações de compra' já com a quantidade vendida e a quantidade a comprar. Item fabricado espera a O.S. fechada (os.fechada) e vira 'Liberar compra do fabricado'. A tiragem (+2%, +3% em vidro e porcelana, mínimo 1 peça a mais com gravação) sai dos BizProcs 4548/4604/4518, do robô 1844 e de 4552/4606 (total ↔ unitário) e passa a ser função do Supply. Se arredonda para cima ou não é decisão do dono (a doc se contradiz, seção 4.2). Entram também a triagem do que chega sem valor ou data (hoje 284 solicitações paradas) e a trava contra entrada duplicada Champions × Design.

- **Quadro:** Compras — Solicitações de compra (backlog)
- **Regra:** pedido.criado (item liberado) → Cotar e comprar {item} (+2%, ou +3% em vidro e porcelana) · resp.: fila Compras — Analista de Compras (rodízio) · prazo: 8 h úteis (RN-16) · conclui: por_evento compra.emitida (mesma chave do item)
- **Regra:** os.fechada (item fabricado) → Liberar compra do fabricado — O.S. {n} · resp.: fila Compras — Analista de Compras · prazo: mesmo dia útil (C2-10, a confirmar) · conclui: manual
- **Regra:** pedido.criado sem valor, data ou solicitante (triagem_motivo = pedido_externo_sem_valor) → Triar solicitação: informar valor e data (o banco recalcula a alçada) · resp.: Comprador (fila Compras) · prazo: 4 h úteis (proposta) · conclui: manual
- **Regra:** item sem grupo de material no Gifts → Conferir o grupo de material (define +2% ou +3%) antes da OC · resp.: Comprador · prazo: antes da emissão da OC · conclui: manual
- **Rotina/departamento:** Compras: entrada e triagem da necessidade de compra
- **Substitui no Bitrix:** 2212/1580 'Solicitações | Compras' (robô 2458, sem ação); 1998 Cotação|Compras (robô 1844, +2% arredondado para cima); BizProcs 4548/4604/4518 (tiragem) e 4552/4606 (total ↔ unitário); 1186 antiga; robô 1810 do Item|Negócio 2054 (cria a O.S. 1118 e até 4 cartões na 2212, compra e O.S. ao mesmo tempo no pronta-entrega liso)
- **Depende de:** 9 (A-09), 13 (A-13), 14 (A-14), 17 (A-17)
- **Pronto quando:** Um pedido.criado de teste com 100 canecas de porcelana cria uma tarefa 'Cotar e comprar' com 103 peças a comprar (ou o arredondamento que o dono decidir), prazo de 8 h úteis, na coluna 'Solicitações de compra'. A tarefa fecha sozinha quando chega compra.emitida. Reenviar o mesmo evento não duplica a tarefa, e a os.fechada do mesmo item não abre uma segunda solicitação.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:240,265-266,278,615; tarefas200/rotinas-kanban-automacao.json:441-442; tarefas200/sistemas-lote-1.json:363-382; tarefas200/rotinas-decisoes.json:565-582; tarefas200/rotinas-jornada-1.json:453-469,1682-1700; promo-tarefas/contratos/registro.json:213-224,278-292; tarefas200/motor-promo-tarefas.md:63,68

### 80. Aprovar a solicitação de compra pela alçada de valor do Supply  `B3-04`

**Sistema:** Promo Supply V2 · **Tipo:** aprovacao · **Estado:** parcial

Acaba com a regra provisória em que uma conta de TI aprova qualquer valor em 24 h (294 aprovações pendentes) e liga a alçada DD-135. Até R$ 2.500 aprova sozinha. De R$ 2.500 a 10.000 aprova o Coordenador de Compras, e sobe ao diretor depois de 4 h. De R$ 10.000 a 50.000 aprovam coordenador e diretor, e sobe ao sócio depois de 12 h. Acima de R$ 50.000, coordenador e diretor com 3 cotações. Pedido de evento até R$ 10.000 e pedido repetido com variação abaixo de 5% passam sozinhos, com aviso. Ninguém aprova a própria solicitação. Esta alçada não é a de pagamento (DD-43, do Finance).

- **Quadro:** Compras — Solicitações de compra (backlog) → Alinhar com o comercial (todo)
- **Regra:** solicitação acima de R$ 2.500 em 'Solicitações de compra' → Aprovar solicitação de compra {n} — R$ {valor} · resp.: Coordenador de Compras (papel no promo-acessos) · prazo: 4 h úteis; depois escala ao Diretor · conclui: decisão registrada (aprovar ou recusar com motivo); o robô retoma o cartão
- **Regra:** solicitação de R$ 10.000 a R$ 50.000 → Aprovar solicitação em sequência: Coordenador de Compras → Diretor · resp.: Coordenador de Compras, depois Diretor · prazo: 12 h úteis; depois sobe ao Sócio · conclui: decisão registrada pelos dois
- **Regra:** solicitação acima de R$ 50.000 → Anexar 3 cotações e aprovar (coordenador + diretor) · resp.: Comprador anexa; Coordenador de Compras e Diretor aprovam · prazo: 12 h úteis · conclui: trava por anexo + decisão registrada
- **Rotina/departamento:** Compras: alçada e aprovação da solicitação
- **Substitui no Bitrix:** nenhuma no Bitrix para a solicitação (a aprovação > R$ 3.000 dos robôs 1270/1272 é de pagamento e foi revogada); substitui a regra provisória de 06/12 da conta 'TI 02' e o approval_rules vazio do Supply
- **Depende de:** 8 (A-08), 26 (A-26), 27 (A-27), 28 (A-28), 30 (A-30)
- **Pronto quando:** Uma solicitação de R$ 1.800 passa para 'Alinhar com o comercial' sem tarefa. Uma de R$ 6.000 gera 'Aprovar solicitação' para o Coordenador de Compras e, sem decisão em 4 h úteis, vai ao Diretor. Uma de R$ 30.000 só passa com as duas aprovações. Quem abriu a solicitação não consegue aprovar.
- **Evidência:** tarefas200/rotinas-decisoes.json:546-563; tarefas200/sistemas-lote-1.json:383-400; plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:619

### 81. Cotar produto e gravação com 3 a 5 secundários e registrar a escolha do Coordenador de Compras  `B3-05`

**Sistema:** Promo Supply V2 · **Tipo:** rotina · **Estado:** parcial

Na coluna 'Cotando', o Supply cota o fornecedor principal por API (XBZ, SPOT, Asia) e manda a cotação pelo Zapp a 3 a 5 secundários escolhidos à mão. A gravação externa é cotada pela técnica. Isso substitui 'Levantamento', 'Lista de Transmissão' e 'Cotação Automática/Semi' da 2212/1580, além da 1998, da 2074 e dos fluxos n8n de cotação. Em 'Escolher fornecedor', a tela mostra o ranking mais barato e mais rápido, e quem escolhe o vencedor é o Coordenador de Compras (DD-128), com critério e justificativa gravados. Fornecedor não homologado não recebe cotação. Quando não há cotação viável, a tarefa chama vendedor e gestor para replanejar.

- **Quadro:** Compras — Alinhar com o comercial (todo) → Cotando (doing) → Escolher fornecedor (doing)
- **Regra:** item fabricado ou com gravação entra em 'Alinhar com o comercial' → Alinhar o item com o vendedor (reunião de planejamento) · resp.: Comprador; vendedor da carteira como observador · prazo: dentro das 8 h úteis da cotação (RN-16) · conclui: manual
- **Regra:** cartão entra em 'Cotando' → Cotar com {fornecedor} (um cartão por fornecedor secundário) · resp.: Comprador (fila Compras) · prazo: dentro das 8 h úteis da cotação (RN-16) · conclui: manual (valor lançado)
- **Regra:** fornecedor sem resposta (robô por tempo) → Cobrar pelo Zapp o fornecedor que não respondeu à cotação · resp.: Comprador · prazo: 4 h úteis sem resposta (proposta) · conclui: manual
- **Regra:** cotações lançadas; cartão em 'Escolher fornecedor' → Escolher o vencedor e gravar critério e justificativa — {item} · resp.: Coordenador de Compras (papel) · prazo: dentro das 8 h úteis (RN-16) · conclui: manual com campo 'critério' obrigatório
- **Regra:** produto indisponível ou sem cotação viável (falta, prazo ou preço fora do orçado) → Replanejar com vendedor e gestor (similar, novo prazo, renegociar) · resp.: Coordenador de Compras + vendedor da carteira · prazo: na hora · conclui: manual
- **Rotina/departamento:** Compras: cotação de produto e de gravação; compra sem cotação viável
- **Substitui no Bitrix:** 2212/1580 'Reunião | Alinhamento | Comercial', 'Levantamento | Fornecedores' (3010), 'Lista | Transmissão' (3012), 'Cotação | Automática/Semi' (2462), 'Ranking + Barato/+ Rápido', 'Fornecedor | Selecionado'; BizProcs 4546, 4550, 4582, 4600, 4608, 4612; 1998 e 2074 (2034); n8n #11, #125, #154, #76, #77, #122, #123, #155
- **Depende de:** 77 (B3-01), 79 (B3-03), 8 (A-08), 10 (A-10), 19 (A-19), 20 (A-20), 25 (A-25)
- **Pronto quando:** Um item em 'Cotando' gera um cartão de cotação para cada secundário escolhido (3 a 5) e a cotação do principal por API. O cartão só sai de 'Escolher fornecedor' com o vencedor e o critério gravados pelo Coordenador de Compras. Fornecedor não homologado não aparece na lista. Item sem cotação viável gera 'Replanejar' para coordenador e vendedor.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:240,251-252; tarefas200/rotinas-jornada-1.json:497-524,1682-1700; tarefas200/rotinas-decisoes.json:584-600; tarefas200/rotinas-n8n.json:537-570; tarefas200/sistemas-lote-1.json:401-418; tarefas200/rotinas-departamentos.json:35,42

### 82. Emitir a OC ao entrar em 'Emitir OC' e pedir ou cancelar na XBZ e SPOT com conferência humana  `B3-06`

**Sistema:** Promo Supply V2 · **Tipo:** robo · **Estado:** parcial

O robô 2468 (fornecedor selecionado cria a OC) vira robô da coluna 'Emitir OC': chama a função emitir_oc do Supply e emite compra.emitida. Os robôs 3062 e 3076 (pedido e cancelamento automáticos na XBZ e na SPOT pelo n8n; o 3076 roda em URL de teste e dá falso sucesso) viram funções do Supply que só disparam depois que o comprador confere item, quantidade, preço e endereço. A sincronização com XBZ e SPOT (a cada 30 min) traduz o status do fornecedor em cor e posição do cartão. Cancelar exige motivo e nunca exclui.

- **Quadro:** Compras — Emitir OC (todo) → Cancelado (cancelled)
- **Regra:** cartão entra em 'Emitir OC' → Conferir item, quantidade, preço e endereço e confirmar o pedido (XBZ/SPOT por API; demais pelo Zapp no canal do cadastro) · resp.: Comprador da OC · prazo: mesmo dia útil da escolha (DD-65, recomendação) · conclui: por_evento compra.emitida
- **Regra:** erro da API da XBZ ou SPOT ao pedir → Conferir no portal se o pedido já foi criado (risco de pedir em dobro) · resp.: Comprador da OC · prazo: na hora · conclui: manual
- **Regra:** custo maior que o cotado → Aprovar a alteração de valor da OC (valor antes, valor depois, motivo); pagamento retido enquanto pendente · resp.: Financeiro (papel) · prazo: 2 h úteis (RN-16, aprovação do Finance) · conclui: decisão registrada
- **Regra:** cartão movido para 'Cancelado' com pedido no fornecedor → Cancelar o pedido no fornecedor com motivo (pela API antes da separação; depois, por telefone) · resp.: Comprador; decisão do coordenador comercial depois de compra.criada · prazo: na hora · conclui: manual; só fecha com status 'cancelado' do fornecedor
- **Rotina/departamento:** Compras: emissão da OC, envio ao fornecedor e sincronização de pedidos com XBZ/SPOT
- **Substitui no Bitrix:** robô 2468 (2212 'Fornecedor | Selecionado' → OC 2216), 3060 (copia PIX), 3062 (pedido XBZ/SPOT), 3064 (semiautomático), 3076 (cancelamento, URL de teste); 2216/1596 'Pedido | Automático/Semi-automático' e 'Solicitar | Cancelamento'; n8n #156, #252, #253, #98, #99, #37
- **Depende de:** 81 (B3-05), 4 (A-04), 19 (A-19), 20 (A-20), 24 (A-24)
- **Pronto quando:** Com o cartão em 'Emitir OC', o pedido na XBZ ou na SPOT só sai depois do clique de conferência do comprador. A OC fica gravada com o número do fornecedor e compra.emitida aparece na outbox. Um cancelamento sem motivo é recusado. Um status 'expedido' da SPOT muda a cor do cartão em até 30 min.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:241,272,276; tarefas200/rotinas-jornada-2.json:4-27; tarefas200/rotinas-jornada-1.json:526-548; tarefas200/rotinas-n8n.json:571-622; tarefas200/sistemas-lote-1.json:419-437,580-592; tarefas200/rotinas-jornada-2.json:640-659

### 83. Pedir pagamento ao Finance e enviar o comprovante ao fornecedor uma vez  `B3-07`

**Sistema:** Promo Supply V2 · **Tipo:** regra · **Estado:** parcial

Emitida a OC, o Supply manda ao Finance um único pedido de pagamento (pagamento.solicitado) com todas as parcelas e o gatilho de cada uma: integral, 50% de entrada e 50% depois, ou, no fabricado, sinal de até 50% e saldo só depois da triagem aprovada (RN-21/DD-48). Importadoras pagam integral antes. A tarefa de pagar nasce no Finance e substitui o robô 3066, que criava 2 cartões em Contas a Pagar. Quando chega pagamento.efetuado, nasce uma única tarefa 'Enviar comprovante pelo Zapp' (substitui 3096 e 1746, que mandavam duas vezes; DD-43) e o cartão vai para 'Em produção no fornecedor' (substitui o 3074). Acaba também o defeito do Supply criar pagamento próprio na entrega.

- **Quadro:** Compras — Aguardando pagamento (Finance) (waiting) → Em produção no fornecedor (doing)
- **Regra:** OC emitida (compra.emitida) → Pedir pagamento ao Finance — OC {n} (parcelas, empresa e banco pagadores, centro de custo, prioridade Urgente/Diário) · resp.: Comprador da OC · prazo: mesmo dia útil da OC (proposta) · conclui: por_evento pagamento.solicitado emitido pelo Supply
- **Regra:** pagamento.efetuado (Finance, com comprovante) → Enviar comprovante ao fornecedor pelo Zapp (uma vez) · resp.: campo comprador da OC · prazo: 4 h úteis (proposta) · conclui: manual
- **Regra:** pagamento.efetuado da parcela que libera a produção → Mover a compra para 'Em produção no fornecedor' (o prazo de produção conta do aceite do fornecedor) · resp.: robô do quadro · prazo: na hora · conclui: robo
- **Rotina/departamento:** Compras: pedido de pagamento ao Finance e envio do comprovante
- **Substitui no Bitrix:** 2216/1596 'Pedido Realizado | Ag. Pagamento' (robô 3066 → SPA 1136), 'Enviar Pagamento | Fornecedor' (3096), 'Pagamento Validado | Fornecedor' (3074); SPA 1136 'Enviar | Comprovante | Pag' (1746); n8n #148/#149 (N2-125/N2-126)
- **Depende de:** 82 (B3-06), 16 (A-16), 17 (A-17), 22 (A-22), 29 (A-29)
- **Pronto quando:** Uma OC de fabricado gera um único pagamento.solicitado com 2 parcelas: a do saldo leva o gatilho 'triagem.ok'. O cartão fica em 'Aguardando pagamento' com motivo 'Finance'. Um pagamento.efetuado cria exatamente uma tarefa de comprovante para o comprador da OC (reenviar o evento não duplica) e move o cartão para 'Em produção no fornecedor'.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:241,267,273-274,277,280; tarefas200/rotinas-jornada-2.json:28-56,78-95; tarefas200/rotinas-jornada-1.json:550-579; tarefas200/rotinas-kanban-automacao.json:426-427,449; tarefas200/sistemas-lote-1.json:438-458,608; promo-tarefas/contratos/registro.json:226-245

### 84. Acompanhar a produção no fornecedor pela cor do prazo e emitir 'primeira peça pronta'  `B3-08`

**Sistema:** Promo Supply V2 · **Tipo:** evento · **Estado:** parcial

O caminho da SPA 1440 (Acompanhar produção → Peça piloto → Produção normal/Risco de atraso/Atrasada → Finalizado → Pagamento do restante → Material liberado) vira a coluna 'Em produção no fornecedor', com cor pelo prazo contado do aceite do fornecedor. Em risco, o fornecedor é cobrado pelo Zapp; atrasado, o comprador recebe uma tarefa. Quando o fornecedor manda a foto da 1ª peça, o comprador a sobe no Supply, o cartão vai para 'Aprovar peça piloto' e o Supply emite compra.primeira_peca_pronta. Pela regra 19, a tarefa de aprovar nasce no Champions e no Design, não no Supply. Fabricado sob medida passa por 3 aprovações antes do lote: tecido, prova de gravação e 1ª peça.

- **Quadro:** Compras — Em produção no fornecedor (doing) → Aprovar peça piloto (waiting) → Liberado para coleta (done)
- **Regra:** cartão passa para a faixa 'risco de atraso' (robô por data) → Cobrar o fornecedor em risco pelo Zapp · resp.: Comprador da OC · prazo: no dia em que entra em risco · conclui: manual
- **Regra:** prazo do fornecedor vencido → Tratar pedido atrasado — OC {n} (novo prazo e aviso ao vendedor) · resp.: Comprador da OC · prazo: 4 h úteis (proposta) · conclui: manual
- **Regra:** foto da 1ª peça anexada no cartão → Emitir compra.primeira_peca_pronta e mover para 'Aprovar peça piloto'; Champions e Design criam 'Aprovar primeira peça — {item}' (regra 19) · resp.: robô do quadro; aprovação: Closer + Coord. de Criação (cliente quando marcado) · prazo: 4 h úteis (proposta da regra 19) · conclui: robo; a aprovação conclui por_evento primeira_peca.aprovada
- **Regra:** primeira_peca.reprovada → Devolver ao fornecedor com motivo e pedir nova peça · resp.: Comprador da OC · prazo: 4 h úteis (proposta) · conclui: manual
- **Rotina/departamento:** Compras: acompanhamento da produção e primeira peça (P24)
- **Substitui no Bitrix:** SPA 1440 Acompanhamentos|Compras; 2226/1606 'Status Pedido | Fornecedor' → 'Em Separação' → 'Em Transporte'; funis 1608/1610 (fabricado, só desenho); n8n #23 'Aprovação Peça Piloto Grupo Bitrix'
- **Depende de:** 83 (B3-07), 15 (A-15), 23 (A-23), 25 (A-25), 29 (A-29)
- **Pronto quando:** Um cartão com prazo para amanhã aparece amarelo e gera a cobrança. Vencido, fica vermelho e cria 'Tratar pedido atrasado'. Anexar a foto da 1ª peça move o cartão para 'Aprovar peça piloto' e põe compra.primeira_peca_pronta na outbox, com o evento registrado em contratos/registro.json.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:242-243,255-256,269; tarefas200/sistemas-lote-1.json:459-482; tarefas200/rotinas-jornada-1.json:580-603; tarefas200/rotinas-jornada-2.json:96-119; tarefas200/rotinas-kanban-automacao.json:444; tarefas200/rotinas-decisoes.json:693-711; adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:1354

### 85. Levar a gravação terceirizada (P32b) ao quadro Compras com a O.S. à gravadora  `B3-09`

**Sistema:** Promo Supply V2 · **Tipo:** regra · **Estado:** a construir

Hoje não há regra de tarefa para a gravação externa (P32b), nem nada no Supply sobre gravadora. O item com técnica que a Fast não faz vira solicitação filha no quadro Compras. O comprador cota a gravadora pela técnica e emite a O.S./ordem com +2%/+3% (DD-44) e condições padrão. Depois aprova a 1ª peça da gravadora, cobra o prazo e avisa Triagem e Logística; o pagamento só sai depois de liberada a coleta. Fornecedor entregando direto na gravadora é proibido; a exceção exige aval do Coordenador de Compras e fotos registradas no Estoki (DD-62).

- **Quadro:** Compras — Cotando (doing) → Emitir OC (todo) → Em produção no fornecedor (doing) → Aprovar peça piloto (waiting)
- **Regra:** os.fechada com destino gravadora externa (regra nova proposta) → Cotar gravadora pela técnica — {item} · resp.: fila Compras (Comprador) · prazo: 8 h úteis (mesma régua da cotação, RN-16) · conclui: por_evento compra.emitida
- **Regra:** OC à gravadora emitida → Enviar a O.S. à gravadora e confirmar o recebimento · resp.: Comprador da OC · prazo: mesmo dia útil (proposta) · conclui: manual
- **Regra:** pedido de entrega direta do fornecedor na gravadora → Autorizar a exceção de entrega direta (fotos da gravadora no Estoki) · resp.: Coordenador de Compras · prazo: antes da coleta · conclui: aprovação registrada
- **Regra:** retorno da gravadora com contagem diferente → Abrir ocorrência contra quem estava com o material · resp.: Comprador da OC · prazo: 4 h úteis (mesma régua da OCF) · conclui: manual
- **Rotina/departamento:** Compras + Logística + Estoque: gravação terceirizada e fornecedor entregando direto na gravadora
- **Substitui no Bitrix:** 2212/1594 Cot|Gravação (robôs 3242, 3244, 3246, 3256); 2226/1612 Gravação Externa; Ordem de Serviço Gravação 406 / Ordem|Serviço 1444; SPA 1366 Compras|Gravação; n8n N1-76, N1-77, N2-102, N2-130
- **Depende de:** 81 (B3-05), 82 (B3-06), 84 (B3-08), 26 (A-26), 31 (A-31)
- **Pronto quando:** Uma os.fechada marcada 'gravadora externa' cria uma solicitação filha 'Cotar gravadora' ligada ao item, no quadro Compras. A OC à gravadora sai com +2%. Um pedido de entrega direta fica parado até o Coordenador de Compras aprovar, com as fotos anexadas.
- **Evidência:** tarefas200/rotinas-jornada-1.json:814-839; tarefas200/rotinas-jornada-2.json:327-348; tarefas200/sistemas-lote-1.json:483-501; tarefas200/rotinas-decisoes.json:653-669; tarefas200/rotinas-n8n.json:555-570; plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:234,593; adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:276,299,1355

### 86. Liberar a coleta, comunicar a OCF e repor peças pelo quadro Compras  `B3-10`

**Sistema:** Promo Supply V2 · **Tipo:** regra · **Estado:** parcial

Quando o fornecedor libera a coleta, o comprador move o cartão para 'Liberado para coleta' e o Supply emite compra.coleta_autorizada; pela regra 20, 'Planejar coleta' nasce no Loggi. O robô 2440, que escolhe o transporte XBZ/SPOT, vira critério do Loggi (RB-225). Divergência no recebimento ou ocorrencia.aberta cria 'Comunicar OCF' (4 h úteis) e, pela fila de regras 32-41, 'Tratar ocorrência' e 'Repor peças' (perda da gravação acima da sobra). A parte boa de um lote com OCF só é liberada se fecha o pedido ou se o prazo aperta (DD-129). Devolução na XBZ termina em crédito; nos outros fornecedores, em nota de devolução.

- **Quadro:** Compras — Liberado para coleta (done) → Pendências (waiting)
- **Regra:** fornecedor libera a coleta → Liberar coleta: NF, valor, volumes, peso e tipo (interna SP/externa); na XBZ, cadastrar motorista como portador · resp.: Comprador da OC · prazo: 4 h úteis (proposta) · conclui: por_evento compra.coleta_autorizada (Supply emite)
- **Regra:** recebimento.conferido com divergência / ocorrencia.aberta → Comunicar OCF ao fornecedor (modelo, fotos, conversa) · resp.: campo comprador da OC · prazo: 4 h úteis (C5-E1-11); sem resposta em 24 h úteis vai ao coordenador e em 48 h ao diretor · conclui: manual
- **Regra:** ocorrencia.aberta → Tratar ocorrência: decidir troca, devolução ou conserto e registrar crédito com o fornecedor · resp.: Coordenador de Compras · prazo: 24/48 h (RB-102) · conclui: manual
- **Regra:** OCF aberta com peças aptas no lote → Decidir a liberação da parte boa do lote (DD-129) · resp.: Coordenador de Compras · prazo: no dia (quando fecha o pedido ou o prazo aperta) · conclui: manual
- **Regra:** gravacao.perdas (quantidade ajustada menos perdas abaixo do pedido) → Repor peças — {item}, {quantidade} · resp.: fila Compras · prazo: mesmo dia útil (proposta) · conclui: manual (compra extra cobrada de quem errou)
- **Rotina/departamento:** Compras: coleta, recebimento, devolução e reposição; OCF
- **Substitui no Bitrix:** 2226/1606 'Liberado para Coleta' (2448), 'Solicitação | Transporte' (2454), robô 2440 (transporte XBZ/SPOT → Loggi, RB-225); da Recebimento|Estoque 2178 (Estoki): robô simples 2400 (funil 1570 'Peças sem conserto' → copia para o 1566) e robô 4312 (devolução → cartão em Créditos de Fornecedores 1752)
- **Depende de:** 84 (B3-08), 15 (A-15), 16 (A-16), 17 (A-17), 30 (A-30)
- **Pronto quando:** Mover para 'Liberado para coleta' põe compra.coleta_autorizada na outbox. Uma ocorrencia.aberta de teste cria 'Comunicar OCF' (4 h úteis) para o comprador da OC e 'Tratar ocorrência' para o coordenador. Uma gravacao.perdas com falta de peças cria 'Repor peças' na fila de Compras.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:242,268,275; tarefas200/rotinas-jornada-2.json:120-139,617-639; tarefas200/sistemas-lote-1.json:502-538; tarefas200/rotinas-kanban-automacao.json:341-352,445,447; tarefas200/rotinas-decisoes.json:635-651; tarefas200/rotinas-departamentos.json:40; tarefas200/rotinas-jornada-1.json:1367-1381; promo-tarefas/contratos/registro.json:182-190; adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:301,1088

### 87. Criar as rotinas diárias da coordenação de Compras: pendências, ordem das filas e cronograma  `B3-11`

**Sistema:** Promo Supply V2 · **Tipo:** rotina · **Estado:** a construir

A rotina diária de Compras de 2024 vira tarefas recorrentes da coordenação: conferir pedidos de evento, revisar prazos com cada vendedor, avisar Logística e Financeiro do que sai no dia, levantar o material a coletar nas gravadoras e comprar antes da ruptura. No fim do dia, a coordenação define a ordem das filas de Artes, Triagem e Manuseio e fecha o cronograma do Manuseio SP do dia seguinte (processo 5), o que substitui a planilha impressa em 5 cópias. A coluna 'Pendências' ganha um banco de motivos, e duas situações viram tarefa: pedido de mudança do cliente (o Coordenador de Compras aprova ou recusa) e produto em falta depois da compra (a ordem fica 'aguardando decisão' do vendedor).

- **Quadro:** Compras — Pendências (waiting)
- **Regra:** recorrente, todo dia útil na abertura do expediente → Conferir pedidos de evento, revisar prazos com vendedores e avisar Logística e Financeiro do que sai hoje · resp.: Coordenador de Compras · prazo: 1 h útil depois de abrir o expediente (proposta) · conclui: manual
- **Regra:** recorrente, todo dia útil às 16 h → Fechar o cronograma do dia seguinte e a ordem das filas de Artes, Triagem e Manuseio (evento URGENTE primeiro, depois data, destino, quantidade e problemas) · resp.: Coordenador de Compras · prazo: até 17h30 (janela 16h–17h30) · conclui: manual (publica o cronograma ao Fast)
- **Regra:** vendedor abre pedido de mudança depois da formalização → Aprovar ou recusar o pedido de mudança — pedido {n} · resp.: Coordenador de Compras · prazo: na hora · conclui: decisão registrada
- **Regra:** importadora sem estoque ou produto descontinuado depois da compra → Avisar o vendedor com alternativas e prazo e deixar a ordem 'aguardando decisão' · resp.: Comprador da OC · prazo: 4 h úteis (proposta) · conclui: manual
- **Regra:** estoque com ruptura prevista em menos de 7 dias (urgente: menos de 3) → Comprar antes da ruptura — {item} · resp.: fila Compras · prazo: 1 dia útil; urgente no mesmo dia (proposta) · conclui: manual
- **Rotina/departamento:** Compras: rotina diária de 2024, priorização das filas, pendências, cronograma diário do Manuseio SP (processo 5), pedido de mudança e produto em falta
- **Substitui no Bitrix:** nenhuma SPA; substitui a planilha impressa em 5 cópias, o n8n 'notificacao-material-aguardando-compra' (#207/#210, inativos) e o 11 Pendências do pipeline da coordenação (servidor)
- **Depende de:** 77 (B3-01), 11 (A-11), 23 (A-23), 32 (A-32)
- **Pronto quando:** Todo dia útil o Coordenador de Compras recebe as duas tarefas recorrentes. A das 16 h vence às 17h30, e ao concluí-la o cronograma fica disponível ao Fast. Pedido de mudança e produto em falta abrem tarefas próprias, e 'Pendências' só aceita motivo da lista.
- **Evidência:** tarefas200/rotinas-departamentos.json:38,41-42,62; tarefas200/rotinas-jornada-1.json:453-469,1298-1331; tarefas200/sistemas-lote-1.json:539-564; tarefas200/rotinas-n8n.json:628-644,752-767

### 88. Decidir com o dono a homologação e cuidar de documentos, nota e mostruário do fornecedor  `B3-12`

**Sistema:** Promo Supply V2 · **Tipo:** governanca · **Estado:** decisão pendente do dono

A doc se contradiz sobre onde fica a homologação de fornecedor (2212/1632): no Singu ou no Supply. Até o dono decidir (ver bloco B1), a tarefa fica no Supply e o resultado é gravado no Singu. O checklist é Receita, Escavador, consulta financeira, Street View, Google, Reclame Aqui e visita. O fornecedor provisório pode fazer 1 compra de até R$ 5.000, com aval do diretor e pagamento só na entrega, e tem 15 dias para ser homologado. Também entram aqui o alerta de vencimento de documentos e contratos, a nota do fornecedor (abaixo de 50 bloqueia novas compras; já existe no Singu, é só ligar) e a compra de amostras para o mostruário próprio, que ainda não tem gatilho definido.

- **Regra:** fornecedor novo indicado para cotação → Homologar o fornecedor {nome} (checklist; resultado 'Validado' ou 'Risco de Fraude') · resp.: Coordenador de Compras ou Diretor Comercial · prazo: antes da 1ª cotação; provisório 15 dias · conclui: manual; resultado gravado no Singu
- **Regra:** faltam 2 dias para vencer o prazo de 15 dias do provisório → Concluir a homologação ou bloquear o fornecedor provisório · resp.: Coordenador de Compras · prazo: até o 15º dia · conclui: manual
- **Regra:** documento ou contrato do fornecedor perto de vencer (robô por data) → Renovar documento ou contrato do fornecedor · resp.: Comprador (fila Compras) · prazo: 30 dias antes do vencimento (proposta) · conclui: manual
- **Regra:** nota do fornecedor no Singu abaixo de 50 → Revisar o fornecedor bloqueado por nota · resp.: Coordenador de Compras · prazo: 5 dias úteis (proposta) · conclui: manual
- **Regra:** sem gatilho definido (decisão do dono) → Comprar amostra para o mostruário próprio (código, produto, quantidade, preço) · resp.: Comprador · prazo: sem SLA · conclui: manual
- **Rotina/departamento:** Compras: homologação, vencimento de documentos e contratos, nota do fornecedor e mostruário próprio
- **Substitui no Bitrix:** 2212/1632 Homologação; SPA 1806; n8n #165 'Fluxo - Escavador - Fornecedor'; cron check-expiry-alerts do Supply
- **Depende de:** 8 (A-08), 23 (A-23), 32 (A-32)
- **Pronto quando:** O dono registra onde fica a homologação. Até lá, um fornecedor novo gera 'Homologar fornecedor' no Supply e só recebe cotação depois de 'Validado', com o resultado visível na ficha do Singu. Um contrato que vence em 30 dias gera tarefa de renovação.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:606; tarefas200/sistemas-lote-1.json:565-579,593-605; tarefas200/rotinas-decisoes.json:602-633; tarefas200/rotinas-departamentos.json:39,43; tarefas200/rotinas-n8n.json:645-661; tarefas200/rotinas-kanban-automacao.json:470-478

### 89. Montar o quadro 'Gravação' do Fast com uma raia por máquina  `B3-13`

**Sistema:** Fast Gravacoes V2 · **Tipo:** kanban · **Estado:** parcial

As 20 SPAs de gravação (cada uma com um funil de Planejamento e um funil Studio por máquina) viram um quadro só. A máquina passa a ser o recurso da tarefa e aparece como raia, em vez de um quadro por estúdio. 'Gravação Urgente' e 'Gravação Diária' viram prioridade e data. As tarefas avulsas que a Coordenação de Gravação delega (uma das que mais delegam entre as 107 avulsas desde 01/10) entram no mesmo quadro como tipo 'avulsa'. Efeito: o coordenador vê a carga de cada máquina numa tela, sem abrir 20 SPAs.

- **Quadro:** Gravação — Agendar (backlog) → Agendado (todo) → Em gravação (doing) → Aprovar peça piloto (waiting) → Finalizado (aguarda coleta) (todo) → Coletado (done) → Pendências (waiting)
- **Regra:** alguém que não é coordenador tenta mover para 'Agendado' → Bloquear: só o Coord. de Gravação agenda (RB1-B07) · resp.: Coord. de Gravação (papel) · prazo: na hora · conclui: trava de permissão da coluna
- **Regra:** cartão movido para 'Pendências' → Registrar motivo da pendência (material não liberado pela triagem; falta de insumo; outro) · resp.: Técnico da máquina · prazo: na hora · conclui: manual
- **Regra:** coordenação cria tarefa avulsa → Tarefa avulsa da Coordenação de Gravação (tipo = 'avulsa') · resp.: técnico ou líder escolhido pelo Coord. de Gravação · prazo: prazo de quem criou · conclui: manual
- **Rotina/departamento:** Gravação (SP): fila do chão de fábrica por máquina
- **Substitui no Bitrix:** 20 SPAs de gravação (1284, 1288, 1292, 1296, 1300, 1304, 1308, 1312, 1970, 2050, 1988, 1992, 1974, 1978, 1698/1778 e demais): funil Planejamento (Criar | Agendamento → Material | Agendado → Gravação Urgente → Gravação Diária → Em Gravação → Aprovação | Peça Piloto → Material Finalizado → Material Coletado / Pendências) e funis Studio por máquina; 107 avulsas (2.13)
- **Depende de:** 2 (A-02), 3 (A-03), 4 (A-04), 5 (A-05), 13 (A-13), 35 (A-35)
- **Pronto quando:** O Fast mostra o quadro 'Gravação' com as 7 colunas e uma raia por máquina, lida do recurso da tarefa. Um técnico não consegue mover para 'Agendado'. Uma O.S. urgente aparece com prioridade alta na coluna 'Agendado', e não numa coluna separada.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:282-304,323,545; promo-tarefas/sql/promo_tarefas_modelo.sql:379; promo-tarefas/src/hooks/tasks/quadroAvancado.ts:23; tarefas200/rotinas-kanban-automacao.json:89-98; tarefas200/sistemas-lote-1.json:893-916

### 90. Cadastrar estúdios e máquinas como recursos e espelhar a etapa do estúdio no planejamento  `B3-14`

**Sistema:** Fast Gravacoes V2 · **Tipo:** integracao · **Estado:** decisão pendente do dono

Cada estúdio do Bitrix vira um recurso com agenda: ST01–09, SVP01–05, SVR01–05, FB01–04, LC01–02, LUV01, TP01–04, HS01, PRT-01–11, SD01, e também CM01–03, SC01–02, AP01–03 e FN01–04, que a doc chama de 'sem uso' mas que existem como funis. A base é a agenda Booking de 50 máquinas, mas a doc se contradiz (50 estações em 15 tipos × cerca de 45 postos), então o número precisa ser conferido no chão de fábrica, junto com a tabela de equivalência de códigos (Laser F01–F05, Silk C01–C05, Tampo 01–04). O robô 'Atualizar Etapas' (4628) vira sincronia mãe/filha: a tarefa do estúdio é filha do cartão de planejamento e repete a coluna dele.

- **Quadro:** Gravação — Agendado (todo) → Em gravação (doing)
- **Regra:** antes de ligar o quadro (uma vez) → Conferir no chão de fábrica a lista de máquinas e estúdios e a tabela de equivalência de códigos · resp.: Coord. de Gravação · prazo: antes da virada · conclui: manual (lista assinada)
- **Regra:** tarefa filha do estúdio muda de coluna → Espelhar a coluna no cartão-mãe de planejamento · resp.: robô do quadro · prazo: na hora · conclui: robo
- **Rotina/departamento:** Gravação (SP): parque de máquinas e agenda por estúdio
- **Substitui no Bitrix:** funis Studio das 20 SPAs; agenda Booking (50 estações, 15 tipos); estúdios CM01–03 (1974), SC01–02 (1978), AP01–03 (1992), SD01/AP01–02/FN01–04 (1988); robô/processo 'Atualizar Etapas' 4628
- **Depende de:** 89 (B3-13), 31 (A-31), 35 (A-35)
- **Pronto quando:** O dono ou a coordenação confirma a lista do parque e o Fast mostra uma raia por máquina conferida. Mover a tarefa do estúdio ST03 para 'Em gravação' faz o cartão de planejamento aparecer em 'Em gravação' na hora.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:285,290,319,597,617; tarefas200/rotinas-jornada-1.json:768-789; tarefas200/rotinas-jornada-2.json:282-303; tarefas200/rotinas-kanban-automacao.json:97; promo-tarefas/sql/promo_tarefas_modelo.sql:389-390; adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:488

### 91. Gerar 'Aceitar ou devolver O.S.' para o Coordenador de Gravação  `B3-15`

**Sistema:** Fast Gravacoes V2 · **Tipo:** regra · **Estado:** parcial

Toda O.S. com gravação interna fechada no Design (evento os.fechada) cria a tarefa de aceite para o coordenador. Ele lê a O.S. e a ficha técnica (FTPT) e aceita ou devolve com motivo. A tarefa só fecha quando o Fast registra o aceite (conclusão no sistema dono), e no Zapp o aceite fica travado com 'Abrir no sistema'. Efeito: nenhuma O.S. entra na fila de gravação sem alguém ter conferido que dá para gravar.

- **Quadro:** Gravação — Agendar (backlog)
- **Regra:** os.fechada (destino Fast, gravação interna) → Aceitar ou devolver O.S. {n} · resp.: Coord. de Gravação (fixo, por papel) · prazo: 4 h úteis (proposta) · conclui: no_dono (aceite registrado no Fast)
- **Regra:** O.S. devolvida pelo Fast com motivo → Corrigir e reenviar a O.S. (a tarefa nasce no Design) · resp.: Coord. de Arte-Final · prazo: mesmo dia útil (C2-10, a confirmar) · conclui: por_evento os.fechada da nova versão (chave os:{id}:v{ciclo})
- **Rotina/departamento:** Gravação (SP): aceite da O.S.
- **Substitui no Bitrix:** etapa 'Criar | Agendamento' do funil Planejamento das 20 SPAs; robôs 'Criar Agendamento'
- **Depende de:** 89 (B3-13), 8 (A-08), 14 (A-14), 17 (A-17)
- **Pronto quando:** Uma os.fechada de teste cria uma tarefa para o Coord. de Gravação com prazo de 4 h úteis na coluna 'Agendar'. Concluir a tarefa à mão é recusado: ela só fecha quando o aceite é gravado no Fast. Reenviar o mesmo evento não duplica a tarefa.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:292,312; tarefas200/rotinas-kanban-automacao.json:443; tarefas200/rotinas-jornada-2.json:282-303; promo-tarefas/contratos/registro.json:213-224; promo-tarefas/sql/promo_tarefas_modelo.sql:339,391

### 92. Agendar a gravação depois da triagem e levar o cartão à fila do dia por robô de tempo  `B3-16`

**Sistema:** Fast Gravacoes V2 · **Tipo:** regra · **Estado:** parcial

Quando a triagem libera o item (evento triagem.ok), nasce 'Agendar gravação' para o coordenador. O Fast sugere máquina e horário livres em blocos de 30 min, sem conflito, e o coordenador confirma em 1 clique. Só entra na fila material liberado, na ordem que Compras definiu. Na data e hora agendadas, um robô de tempo leva o cartão de 'Agendado' para 'Em gravação' (fila do dia) e avisa o técnico. Esse robô substitui o 'Material Agendado espera a data e move para Gravação Diária' e o agendamento de mudança de etapa do silk. Na execução, o técnico marca o START e o STOP da O.S. com hora e informa o motivo de atraso, retrabalho ou cancelamento.

- **Quadro:** Gravação — Agendar (backlog) → Agendado (todo) → Em gravação (doing)
- **Regra:** triagem.ok (item com gravação interna) → Agendar gravação (máquina e horário) · resp.: Coord. de Gravação · prazo: 1 dia útil (proposta; DD-100 recomenda o mesmo dia útil) · conclui: manual (confirmar a sugestão de agenda)
- **Regra:** agendamento confirmado → Requisitar o material ao estoque com prioridade (RB-111/RB-112) · resp.: Coord. de Gravação · prazo: ao agendar · conclui: manual
- **Regra:** chegou a data e hora do agendamento (robô de tempo) → Mover para 'Em gravação' (fila do dia) e avisar o técnico da máquina · resp.: robô do quadro · prazo: na hora agendada · conclui: robo
- **Regra:** cartão em 'Em gravação' → Marcar START e STOP da O.S.; informar motivo de atraso, retrabalho ou cancelamento; ligar ao coordenador em caso de dúvida · resp.: Técnico da máquina (recurso) · prazo: dentro do horário agendado · conclui: manual
- **Rotina/departamento:** Gravação (SP): fila e execução do job, entrada na fila e agendamento por máquina
- **Substitui no Bitrix:** etapas 'Material | Agendado', 'Gravação Urgente' e 'Gravação Diária' das 20 SPAs; robôs Agendado/Urgente por técnica (3300/3302, 3468/3470, 3614/3616, 3752/3756, 3838/3840, 3910/3912, 3952/3954, 4042/4044, 4086/4088, 3706/3708); agendamento de mudança de etapa do silk (funis 1296, 1304, 1970, 2050; n8n #50 arquivado, URL de teste)
- **Depende de:** 89 (B3-13), 90 (B3-14), 91 (B3-15), 20 (A-20), 23 (A-23), 35 (A-35)
- **Pronto quando:** Uma triagem.ok de teste cria 'Agendar gravação' com uma sugestão de máquina livre, e uma reserva sobreposta é recusada. Na hora agendada, o cartão aparece sozinho em 'Em gravação' na raia da máquina e o técnico recebe o aviso no Zapp.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:292,299,313,317; tarefas200/rotinas-jornada-2.json:282-303; tarefas200/rotinas-n8n.json:768-782; tarefas200/rotinas-jornada-1.json:453-469; tarefas200/rotinas-decisoes.json:713-728; tarefas200/sistemas-lote-1.json:893-916; promo-tarefas/contratos/registro.json:429-439

### 93. Travar 'Aprovar peça piloto' pela foto e avisar os aprovadores  `B3-17`

**Sistema:** Fast Gravacoes V2 · **Tipo:** robo · **Estado:** a construir

Em toda O.S., a 1ª peça é gravada, fotografada e aprovada pelo vendedor e pelo coordenador de design, e também pelo cliente quando o pedido marca (DD-39/DD-40). O lote só começa depois da aprovação. O robô do Bitrix 'peça piloto sem foto volta para Em Gravação; com foto avisa um grupo de 6 papéis' vira trava da coluna por anexo mais aviso ao grupo de papéis, agora registrando quem aprovou e quando. Hoje são 43 robôs e o fluxo n8n #23, que manda a foto ao grupo sem esse registro. Peça reprovada volta com motivo e o técnico grava outra.

- **Quadro:** Gravação — Em gravação (doing) → Aprovar peça piloto (waiting)
- **Regra:** cartão entra em 'Aprovar peça piloto' sem foto anexada → Devolver para 'Em gravação' pedindo a foto · resp.: robô do quadro · prazo: na hora · conclui: robo
- **Regra:** cartão entra em 'Aprovar peça piloto' com foto → Avisar o grupo de aprovação (6 papéis) pelo Zapp e emitir gravacao.primeira_peca_pronta; Champions e Design criam 'Aprovar primeira peça — {item}' · resp.: robô; aprovam Closer + Coord. de Criação (cliente quando marcado) · prazo: 8 h úteis depois de pronta (DD-100, recomendação); estourou, avisa Coord. de Gravação e vendedor · conclui: por_evento primeira_peca.aprovada / primeira_peca.reprovada
- **Regra:** primeira_peca.reprovada → Ajustar e gravar nova 1ª peça com o motivo registrado · resp.: Técnico da máquina (recurso) · prazo: 4 h úteis (proposta) · conclui: manual
- **Rotina/departamento:** Gravação (SP) + Comercial + Design: primeira peça (DD-39/DD-40)
- **Substitui no Bitrix:** etapa 'Aprovação | Peça Piloto' dos funis de estúdio dos 10 kanbans de técnica (1970, 1296, 1300, 1304, 1284, 1308, 1288, 1292, 1312, 2050): 43 modelos de robô, ex.: 3336/3344, 3490/3500, 4064/4074; n8n #23 'Aprovação Peça Piloto Grupo Bitrix'
- **Depende de:** 92 (B3-16), 15 (A-15), 20 (A-20), 25 (A-25), 26 (A-26), 29 (A-29)
- **Pronto quando:** Mover para 'Aprovar peça piloto' sem foto devolve o cartão para 'Em gravação'. Com foto, os aprovadores recebem o aviso no Zapp. O cartão só segue para 'Em gravação' do lote depois de primeira_peca.aprovada, com nome e hora do aprovador gravados.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:301,318; tarefas200/sistemas-lote-1.json:917-934; tarefas200/rotinas-decisoes.json:693-711; tarefas200/rotinas-n8n.json:736-751; tarefas200/rotinas-jornada-2.json:305-326; tarefas200/rotinas-jornada-1.json:790-812

### 94. Registrar as perdas da gravação e pedir reposição quando passam da sobra  `B3-18`

**Sistema:** Fast Gravacoes V2 · **Tipo:** regra · **Estado:** parcial

Ao finalizar, o técnico registra a quantidade gravada e as perdas, com categoria e foto. O 'Aviso de Perdas' 4706–4724 (se quantidade ajustada menos perdas cobre o pedido, segue; senão, para e avisa) e o 'Adicionar Tiragem' (+2% sem arredondar) viram funções do Fast que usam a mesma tiragem do Supply (B3-03). Se faltar peça, o cartão vai para 'Pendências' e o Fast emite gravacao.perdas, que cria 'Repor peças' no Compras. Perda até 2% é aceita; acima disso, o gravador responsável repõe ou abate (RN-13). O código do Fast hoje usa 5% e precisa cair para 2%.

- **Quadro:** Gravação — Em gravação (doing) → Pendências (waiting) → Finalizado (aguarda coleta) (todo)
- **Regra:** técnico tenta sair de 'Em gravação' → Registrar quantidade gravada e perdas com categoria e foto · resp.: Técnico da máquina · prazo: antes do STOP da O.S. · conclui: manual (campo obrigatório para sair da coluna)
- **Regra:** quantidade ajustada menos perdas abaixo do pedido → Mover para 'Pendências' (motivo 'falta peça') e emitir gravacao.perdas; Compras recebe 'Repor peças' · resp.: robô do quadro · prazo: na hora · conclui: robo
- **Regra:** perda acima de 2% → Repor ou abater as perdas acima de 2% — O.S. {n} (avisar Compras e vendedor) · resp.: Coord. de Gravação (gravador responsável) · prazo: mesmo dia útil (proposta) · conclui: manual
- **Regra:** peça fora do padrão → Pausar a O.S. com motivo e chamar o líder (postura DQP) · resp.: Técnico da máquina · prazo: na hora · conclui: manual; volta só com liberação registrada
- **Rotina/departamento:** Gravação (SP): registro e aviso de perdas; perda acima da sobra
- **Substitui no Bitrix:** BizProc 'Aviso de Perdas' 4706–4724 e processo 'Adicionar Tiragem' em cada SPA de gravação; etapa 'Registro de Perdas'
- **Depende de:** 79 (B3-03), 86 (B3-10), 92 (B3-16), 15 (A-15), 21 (A-21), 25 (A-25)
- **Pronto quando:** Finalizar uma O.S. de 1.000 peças com tiragem de 1.020 e 30 perdas leva o cartão para 'Pendências' e cria 'Repor peças' no Supply. Com 10 perdas, segue para 'Finalizado'. O limite configurado no Fast é 2%, e não 5%.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:320-321,615; tarefas200/sistemas-lote-1.json:935-951; tarefas200/rotinas-decisoes.json:713-728; tarefas200/rotinas-jornada-1.json:790-812,1367-1381; tarefas200/rotinas-jornada-2.json:305-326; tarefas200/rotinas-kanban-automacao.json:95

### 95. Montar o quadro 'Manuseio' com checklist de embalagem e emitir 'manuseio concluído'  `B3-19`

**Sistema:** Fast Gravacoes V2 · **Tipo:** kanban · **Estado:** parcial

O Manuseio é time próprio, separado da Gravação (DD-88 b). A SPA 1518 (Planejamento Times + Manu 01–10, que nunca recebeu cartão) vira o quadro 'Manuseio', com cada time/bancada como raia. gravacao.concluida, ou triagem.ok de item liso, cria 'Manusear, embalar e montar kit' com checklist obrigatório. Ao concluir, o Fast emite manuseio.concluido, que abre 'Programar expedição' no Loggi e 'Conferir pedido completo' no Estoki (regra 27). Como gravacao.concluida é do próprio Fast, ela precisa sair pela outbox e voltar pela inbox (NÃO VERIFICADO). A remessa interna do Fast (shipments) se sobrepõe ao Estoki/Loggi e não vira tarefa aqui.

- **Quadro:** Manuseio — Fila (backlog) → Em manuseio (doing) → Aprovar peça piloto (waiting) → Contagem (doing) → Liberado para coleta (done)
- **Regra:** gravacao.concluida (ou triagem.ok de item liso) → Manusear, embalar e montar kit — {pedido}, com checklist (envelopes de 5 tamanhos, sacos PP, caixas P/M/G/GG, presente/brinde) · resp.: fila Manuseio e Embalagem (rodízio) · prazo: 8 h (plano-D51, pendente) · conclui: manual com checklist obrigatório; emite manuseio.concluido
- **Regra:** 1º kit montado (cartão em 'Aprovar peça piloto') → Aprovar o primeiro kit montado · resp.: Closer + Coord. de Criação (cliente quando marcado) · prazo: 8 h úteis (DD-100, recomendação) · conclui: por_evento primeira_peca.aprovada
- **Regra:** cartão entra em 'Contagem' → Contar (itens pequenos por peso) e registrar perdas com motivo e fotos · resp.: Embalador · prazo: antes de liberar para coleta · conclui: manual
- **Regra:** quantidade insuficiente depois da repescagem → Abrir pendência de pedido incompleto (regra P34) · resp.: Coord. de Manuseio · prazo: na hora · conclui: manual
- **Rotina/departamento:** Manuseio e Embalagem (SP): manuseio, embalagem, kits e remessa
- **Substitui no Bitrix:** SPA 1518 Gestão|Manuseio: funil 492 Planejamento Times (Fila → Agendado → Urgente → Diário → Em Manuseio) e Manu 01–10 (Fila → Diário → Em Manuseio → Aprovação da Peça Piloto → Finalizado → Registro de Perdas → Liberado Coleta → Contagem → Coletado)
- **Depende de:** 89 (B3-13), 3 (A-03), 6 (A-06), 9 (A-09), 13 (A-13), 18 (A-18)
- **Pronto quando:** Uma gravacao.concluida de teste cria uma única tarefa de manuseio na 'Fila', com o checklist. Ela não vai para 'Liberado para coleta' com item obrigatório pendente. Ao concluir, manuseio.concluido sai na outbox para o Estoki e o Champions.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:287,292,306,314; tarefas200/rotinas-kanban-automacao.json:101-112,451-452; tarefas200/sistemas-lote-1.json:952-988; tarefas200/rotinas-jornada-1.json:840-866; tarefas200/rotinas-jornada-2.json:349-366; tarefas200/rotinas-decisoes.json:730-744; promo-tarefas/contratos/registro.json:148-167; tarefas200/motor-promo-tarefas.md:80

### 96. Transformar telas e clichês, requisição de insumos e fichas técnicas em tarefas do Fast  `B3-20`

**Sistema:** Fast Gravacoes V2 · **Tipo:** rotina · **Estado:** a construir

Telas/Clichês 1702 (Planejamento + gravação de telas e clichês, 11 etapas com peça piloto e perdas, 0 itens) vira tarefa filha da O.S., que precisa estar pronta antes do horário agendado da máquina de silk ou tampografia. REQ|Materiais|Gravação 1756 (Urgente/Diária/Programada → Material a caminho → Entregue) vira requisição que o Fast abre e o Estoki/Finance atende (FA-07, RN-32). Ficha Técnica 1958 e a FTPT do Gifts viram tarefas de aprovar documento técnico, aprovar acerto de máquina e propor ajuste ao Gifts (ftpt.ajuste_proposto).

- **Quadro:** Gravação — Agendar (backlog) → Agendado (todo) → Pendências (waiting)
- **Regra:** O.S. aceita que usa tela ou clichê → Gravar tela/clichê da O.S. {n} (subtarefa) · resp.: Técnico de telas (papel) · prazo: antes do horário agendado da máquina · conclui: manual; trava o início da gravação enquanto aberta
- **Regra:** falta de insumo ou consumo programado → Requisitar insumo de gravação {item} (Urgente/Diária/Programada) · resp.: Coord. de Gravação abre; Estoki/Finance atendem · prazo: Urgente no dia; Diária 1 dia útil; Programada na data (proposta) · conclui: manual (entregue)
- **Regra:** ficha técnica em 'review_needed' ou técnica nova → Aprovar documento técnico / versão da FTPT e propor ajuste ao Gifts · resp.: Líderes técnicos · prazo: sem SLA do dono · conclui: manual
- **Rotina/departamento:** Gravação (SP): telas e clichês, requisição de insumos, fichas técnicas e FTPT
- **Substitui no Bitrix:** SPA 1702 Gravação Telas/Clichês; SPA 1756 REQ|Materiais|Gravação; SPA 1958 Ficha Técnica
- **Depende de:** 89 (B3-13), 31 (A-31), 33 (A-33)
- **Pronto quando:** Uma O.S. de silk aceita gera a subtarefa 'Gravar tela'. Enquanto ela estiver aberta, o cartão-mãe não entra em 'Em gravação'. Uma requisição Urgente aparece para o Estoki com prazo no mesmo dia.
- **Evidência:** plano/PROCESSOS-BITRIX24-POR-SISTEMA.md:286,288-289; tarefas200/sistemas-lote-1.json:989-1014,1050-1067; tarefas200/rotinas-departamentos.json:59

### 97. Programar a manutenção das máquinas (TPM) e tratar máquina parada ou fila estourada  `B3-21`

**Sistema:** Fast Gravacoes V2 · **Tipo:** rotina · **Estado:** parcial

Os planos de manutenção viram tarefas recorrentes por máquina (por exemplo, a revisão bimestral e o ar-condicionado anual): o técnico executa o checklist e o coordenador aprova ou pede correção. Cadastro, ordem e custo ficam no patrimônio do Finance (RN-32 a confirmar, DD-64). Máquina em manutenção sai da agenda. Máquina parada ou fila acima da capacidade gera tarefa ao supervisor: marcar as peças que faltam e mandar o saldo à gravadora externa (Supply compra o serviço com +2%, Loggi coleta, Champions avisa o novo prazo).

- **Quadro:** Gravação — Pendências (waiting)
- **Regra:** recorrência do plano de manutenção (ex.: bimestral por máquina) → Executar o checklist de manutenção da máquina {código} · resp.: Especialista de Manutenção (hoje sem titular) · prazo: na data do plano · conclui: manual
- **Regra:** execução da manutenção concluída → Aprovar a execução ou pedir correção · resp.: Coord. de Gravação · prazo: 1 dia útil (proposta) · conclui: decisão registrada
- **Regra:** máquina parada (chamado aberto) → Registrar a parada e o horímetro e tirar a máquina da agenda · resp.: Coord. de Gravação · prazo: na hora · conclui: manual
- **Regra:** máquina parada com O.S. agendada ou fila acima da capacidade → Decidir o saldo para a gravadora externa — O.S. {n} (abre 'Cotar gravadora' no Supply) · resp.: Supervisor/Coord. de Gravação · prazo: no mesmo turno (proposta) · conclui: manual
- **Rotina/departamento:** Gravação e Manutenção (SP): TPM, máquina parada e fila estourada
- **Substitui no Bitrix:** nenhuma ativa (a seção de 4 SPAs de manutenção foi apagada; chamado modelo Aberto → Em execução → Executado → Vistoriado); melhoria própria sobre maintenance_schedules/tpm_executions do Fast
- **Depende de:** 85 (B3-09), 90 (B3-14), 20 (A-20), 32 (A-32), 35 (A-35)
- **Pronto quando:** Cada máquina cadastrada tem a próxima manutenção como tarefa recorrente. Registrar uma parada bloqueia a raia da máquina na agenda. Uma O.S. agendada numa máquina parada gera a decisão de saldo, e a escolha 'gravadora externa' abre a cotação no Supply.
- **Evidência:** tarefas200/sistemas-lote-1.json:1015-1032; tarefas200/rotinas-departamentos.json:58,95; tarefas200/rotinas-decisoes.json:746-761; tarefas200/rotinas-jornada-1.json:1367-1381

### 98. Transformar produto em falta, mudança depois da compra e exceções de fornecedor em tarefas de decisão no Compras  `B3-22`

**Sistema:** Promo Supply V2 (abre) + Promo Champions V2.1 (vendedor decide com o cliente) · **Tipo:** regra · **Estado:** a construir

Quando a importadora fica sem estoque ou descontinua um item já comprado, o comprador registra alternativas e prazo e o vendedor recebe 'Decidir com o cliente' (trocar produto ou cor, esperar ou cancelar o item), com a compra parada em 'aguardando decisão'. O pedido de mudança que chega do Champions vira aprovação do Coordenador de Compras, que recota, complementa ou reduz. Duas exceções passam a exigir decisão registrada: fornecedor entregar direto na gravadora externa (proibido por padrão, DD-62) e comprar de fornecedor ainda não homologado (homologação provisória: até R$ 5.000, 1 compra, aval do diretor). Efeito: a falta é tratada no mesmo dia e toda exceção tem quem autorizou.

- **Quadro:** Compras (Supply) — Falta ou mudança registrada (todo) → Aguardando decisão do vendedor (waiting) → Aguardando aprovação do Coordenador de Compras (waiting) → Recotar ou complementar (doing) → Resolvido (done) → Item cancelado (cancelled)
- **Regra:** produto.variante.indisponivel (Gifts) ou importadora sem estoque para compra já emitida → Registrar alternativas e prazo para {item} e avisar o vendedor · resp.: comprador da OC (campo do evento) · prazo: 4 h úteis (proposta, NÃO VERIFICADO) · conclui: manual
- **Regra:** alternativas registradas pelo comprador → Decidir com o cliente: trocar, esperar ou cancelar o item {item} · resp.: closer do pedido (campo closer_id) · prazo: 1 dia útil (proposta) · conclui: por_evento pedido.alterado ou pedido.cancelado do item
- **Regra:** pedido.alterado depois de compra.emitida (quantidade, cor, prazo ou endereço) → Aprovar ou recusar a mudança do pedido {n} · resp.: Coordenador de Compras · prazo: na hora (rotina documentada; valor em horas úteis a definir pelo dono) · conclui: manual com decisão registrada (A-26)
- **Regra:** pedido de entrega direta do fornecedor na gravadora externa → Autorizar a exceção de entrega direta (fotos da gravadora registradas no Estoki) · resp.: Coordenador de Compras · prazo: NÃO VERIFICADO · conclui: manual com decisão registrada
- **Regra:** OC para fornecedor sem homologação → Dar o aval à homologação provisória (até R$ 5.000, 1 compra, 15 dias para homologar) · resp.: Diretor comercial · prazo: NÃO VERIFICADO · conclui: manual com decisão registrada
- **Rotina/departamento:** Compras: Pedido de mudança do cliente e compra sem cotação viável; Variação: produto em falta depois da compra; Fornecedor entregando direto na gravadora externa (DD-62); Homologação provisória (DD-43/DD-139)
- **Substitui no Bitrix:** 2212/1580 'Pendências' [F] e 2226/1606 'Pendências' [F], usadas como espera sem regra; nenhum robô do Bitrix tratava falta, mudança ou exceção
- **Depende de:** 77 (B3-01), 26 (A-26), 22 (A-22), 55 (B1-17)
- **Pronto quando:** Num ensaio, marcar um item comprado como indisponível cria a tarefa do comprador e depois a do vendedor; a compra fica em 'Aguardando decisão do vendedor' com motivo; um pedido.alterado cria a aprovação do Coordenador de Compras; uma OC para fornecedor não homologado não sai sem o aval registrado.
- **Evidência:** rotinas-jornada-1.json:1298-1313 e 1316-1329 (03-JORNADA-DO-PEDIDO.md:344-345); rotinas-departamentos.json:42 (04-DEPARTAMENTOS.md:310); rotinas-decisoes.json:610 (homologação provisória, DD-43/DD-139) e 655-669 (DD-62); contratos/registro.json (produto.variante.indisponivel e pedido.alterado com destino Promo_Supply_V2)

### 99. Receber o cronograma de Compras e ordenar as filas do dia seguinte na Gravação e no Manuseio  `B3-23`

**Sistema:** Fast Gravacoes V2 · **Tipo:** integracao · **Estado:** a construir

Quando o Coordenador de Compras conclui no Supply a tarefa de fechar o cronograma (B3-11, até 17h30), o Fast recebe a lista e ordena as filas do dia seguinte: evento URGENTE primeiro, depois data, destino, quantidade e problemas do pedido. A ordem vira posição e prioridade nas colunas 'Agendado' (Gravação) e 'Fila' (Manuseio), e o Fast mostra três listas: a despachar, a revisar e prontos aguardando despacho, com previsão. Para isso é preciso registrar um evento do Supply para o Fast no registro de contratos, que hoje não existe. Efeito: acabam a planilha impressa em 5 cópias e a planilha diária do Manuseio, e a fábrica começa o dia sabendo a ordem.

- **Quadro:** Gravação — Agendado (todo) → Fila (quadro Manuseio) (backlog)
- **Regra:** cronograma do dia seguinte fechado no Supply (evento Supply → Fast a registrar; nome a definir) → Revisar a ordem do dia seguinte na Gravação e no Manuseio · resp.: Coord. de Gravação e Coord. de Manuseio · prazo: até o início do 1º turno · conclui: manual
- **Regra:** item do cronograma sem triagem.ok (material não liberado pela triagem) → Tratar pendência: material não liberado pela triagem — {item} · resp.: Coord. de Gravação · prazo: antes do horário agendado · conclui: por_evento triagem.ok do item, ou manual com motivo
- **Regra:** 17h30 sem cronograma recebido (robô de tempo) → Montar a fila do dia seguinte pela data-limite dos pedidos e avisar o Coordenador de Compras (proposta) · resp.: Coord. de Gravação · prazo: até o início do 1º turno · conclui: manual
- **Rotina/departamento:** Gravação e Manuseio (SP) com Compras: cronograma do dia seguinte
- **Substitui no Bitrix:** nenhuma SPA; substitui o n8n 'Cronograma Manuseio' (#129/N2-106, desligado), a planilha diária 'Manuseio - dd-mm-aaaa.xlsx' e a planilha impressa em 5 cópias
- **Depende de:** 87 (B3-11), 92 (B3-16), 95 (B3-19), 15 (A-15), 20 (A-20), 23 (A-23)
- **Pronto quando:** O evento Supply → Fast do cronograma está em contratos/registro.json. Concluir no Supply a tarefa 'Fechar o cronograma' faz as colunas 'Agendado' (Gravação) e 'Fila' (Manuseio) aparecerem na ordem dela, com os itens de evento no topo, e o Fast mostra as três listas. Um item sem triagem.ok no cronograma gera a pendência para o Coord. de Gravação. Sem cronograma às 17h30, o Coord. de Gravação recebe a tarefa de montar a fila.
- **Evidência:** tarefas200/sistemas-lote-1.json:551-564,1080-1095; tarefas200/rotinas-jornada-1.json:453-469,840-866; tarefas200/rotinas-departamentos.json:62; tarefas200/rotinas-n8n.json:752-767; adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/sistemas/Fast_Gravacoes_V2.md:415; promo-tarefas/contratos/registro.json (evento ausente)


---

## Bloco B4 — Armazem e transporte: Estoki V2, Loggi Flow V2 e Lalamove V2

_Trazer recebimento, triagem, conserto, armazenagem, inventario, requisicao e expedicao do Bitrix (1502, 2178 e funis, 2186, 2194, 1744, 1494, 1404, 1686, 1506, 1510) para os quadros do Estoki, e planejamento, cotacao, coleta, acompanhamento e entrega (1452, 1218, 1222, 1230, 1234) para o quadro 'Logistica' do Loggi, com o Lalamove (1690) como tipo de transporte e quadro 'Corridas'. Inclui as unicas automacoes do Bitrix que hoje geram trabalho para pessoa nesta area (1534 'Confirmar o Recebimento' e 2154 'Executar Triagem'). Estoki ~10, Loggi ~8, Lalamove ~3._

### 100. Agendar a retirada pelo cliente (FOB) e decidir a expedição parcial do pedido incompleto  `B4-01`

**Sistema:** Estoki V2 (Expedição Saída) + Loggi Flow V2 (retirada em terminal) + Promo Champions V2.1 (pedido de faturar parcial) · **Tipo:** regra · **Estado:** a construir

Quando o cliente retira, a programação do frete vira 'Agendar retirada': a NF e a liberação do box continuam valendo, retirada em transportadora exige carta de autorização e o Estoki registra quem retirou (nome, documento, assinatura ou foto). A retirada vale como entrega e dispara o pós-venda e a NF de venda no modo remessa. Quando falta item, o pedido vai para a prateleira de pendências e, se o vendedor pediu 'faturar parcial', nasce a aprovação de expedição parcial (quem aprova, vendedor ou Gestão Administrativa, é decisão pendente do dono). Efeito: pedido incompleto não sai sem autorização e retirada não fica sem comprovante.

- **Quadro:** Expedição Saída (Estoki) — Prateleira de pendências (waiting) → Aguardando aprovação de parcial (waiting) → Aguardando retirada agendada (waiting) → Retirado com comprovante (done)
- **Regra:** manuseio.concluido em pedido com modo de entrega = retirada (FOB) → Agendar a retirada do pedido {n} com o cliente · resp.: fila Expedição Saída · prazo: 24 h (prazo de expedição do plano-D51, pendente) · conclui: por_evento pedido.entregue (retirada registrada; NÃO VERIFICADO se o contrato cobre retirada)
- **Regra:** retirada em transportadora ou carga aérea com 'retira' → Conferir a carta de autorização e agendar a retirada no terminal com a minuta · resp.: fila Logística · prazo: NÃO VERIFICADO · conclui: manual
- **Regra:** contagem menor que o pedido (trava-O3) e pedido marcado 'faturar parcial' → Aprovar a expedição parcial do pedido {n} · resp.: papel a definir pelo dono: vendedor ou Gestão Administrativa (DD-63/DEC-16) · prazo: NÃO VERIFICADO · conclui: manual com decisão registrada (A-26)
- **Regra:** contagem menor que o pedido sem 'faturar parcial' → Guardar na prateleira de pendências e avisar o vendedor · resp.: fila Expedição Saída · prazo: mesmo dia útil (proposta) · conclui: por_evento triagem.ok do item que faltava
- **Rotina/departamento:** Expedição – Saída: Variação retirada pelo cliente (FOB); Pedido incompleto; Expedição/faturamento parcial
- **Substitui no Bitrix:** SPA 1506 Expedição | Saídas funil 476 etapas 'Armazenado em Box', 'Coletado' e 'Pendências' [F]; Box 1510 (dono decidido na D-11); nenhum robô de retirada ou de parcial
- **Depende de:** 108 (B4-09), 109 (B4-10), 26 (A-26), 186 (D-11)
- **Pronto quando:** Um pedido FOB de teste só chega a 'Retirado com comprovante' com nome, documento e foto ou assinatura gravados e dispara o pós-venda; um pedido com item faltando não passa de 'Aguardando aprovação de parcial' sem decisão registrada.
- **Evidência:** rotinas-jornada-1.json:1350-1364 (03-JORNADA-DO-PEDIDO.md:351) e 1457-1470 (aéreo com retira); rotinas-departamentos.json:65 (04-DEPARTAMENTOS.md:443,461) e :133 (quem autoriza parcial, pendente); rotinas-decisoes.json:342-356 (DD-63, DEC-16)

### 101. Semear o quadro 'Expedicao Entrada' e a regra 21 'Receber e conferir volumes'  `B4-02`

**Sistema:** Estoki V2 · **Tipo:** kanban · **Estado:** a construir

Quando o Loggi avisa que a coleta foi feita, nasce sozinho no Estoki o cartao 'Receber e conferir volumes da OC {n}', substituindo o robo 1534 'Confirmar o Recebimento' (uma das poucas automacoes do Bitrix que gera trabalho para pessoa). A Expedicao ve o que esta a caminho, aceita a remessa em ate 15 minutos (RN-35) e confere sem abrir: volumes, peso, avaria por volume com foto, e importa o XML da NF do fornecedor. Efeito: nenhuma chegada fica sem dono e o atraso de aceite avisa o coordenador.

- **Quadro:** Expedicao Entrada — A caminho (backlog) → Aceitar remessa (todo) → Conferindo volumes (doing) → Divergencia (waiting) → Enviado a triagem (done) → Recusada / cancelada (cancelled)
- **Regra:** coleta.realizada (Loggi; ja no registro) → Receber e conferir volumes da OC {n} (cartao nasce em 'A caminho') · resp.: fila Expedicao Entrada, em rodizio entre os auxiliares · prazo: aceite 0,25 h util contado ao entrar em 'Aceitar remessa'; conferencia 4 h uteis (plano-D51, pendente) · conclui: manual, com checklist obrigatorio: NF XML importada, volumes bipados (RN-33), foto de avaria, recebimento parcial ou total
- **Regra:** cartao parado 15 min em 'Aceitar remessa' (robo por tempo) → Aviso ao Coordenador de Expedicao Entrada: remessa sem aceite · resp.: Coordenador de Expedicao Entrada · prazo: imediato; 1 h vira pendencia · conclui: robo
- **Rotina/departamento:** Expedicao - Entrada: recebimento fisico da chegada do material com importacao de NF XML e os 5 tipos de recebimento
- **Substitui no Bitrix:** SPA 1502 Expedicao|Entradas funil 474 (Material Transito -> Transito Diario -> Remessa Recebida|Conferencia -> Conferida|Liberado -> Enviado Estoque/Triagem -> Entregue/Pendencias); SPA 2178 funil 1516; robo 1534 'Confirmar o Recebimento'; robo 1530 (volta para transito sem volumes vira o menu Mover); robo 1018 vira o evento coleta.realizada
- **Depende de:** 100 (B4-01), 2 (A-02), 3 (A-03), 4 (A-04), 9 (A-09), 13 (A-13), 23 (A-23), 29 (A-29)
- **Pronto quando:** Um coleta.realizada de teste cria 1 cartao em 'A caminho' com o numero da OC; reenviar o mesmo evento nao duplica; parado 15 min em 'Aceitar remessa' gera aviso ao coordenador; concluir sem o checklist e recusado.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:328,340,347,356,362,364; rotinas-kanban-automacao.json:113-123; rotinas-jornada-2.json:191-214; rotinas-jornada-1.json:700-722; sistemas-lote-1.json:636-655; rotinas-departamentos.json:52; /home/user/promo-tarefas/contratos/registro.json:86-93; motor-promo-tarefas.md:63,220,224

### 102. Publicar o recebimento conferido com divergencia e travar a conferencia na funcao do Estoki  `B4-03`

**Sistema:** Estoki V2 · **Tipo:** evento · **Estado:** a construir

Ao fechar a conferencia, o Estoki publica recebimento.conferido (com falta, sobra ou avaria), que abre a triagem (substitui o robo 1538, que criava o cartao no Recebimento) e, havendo divergencia, abre no Supply a tarefa de OCF ao fornecedor (regra 22). As regras do robo 4578 viram trava da funcao de conferencia, nao tarefa: faltou volume segura o motorista e alerta, sobrou nao finaliza, bateu marca '100% auditado'. Se a trava barra, o cartao vai para 'Divergencia' com motivo e o coordenador recebe a tarefa de destravar.

- **Quadro:** Expedicao Entrada — Divergencia (waiting) → Enviado a triagem (done)
- **Regra:** cartao entra em 'Divergencia' (robo de coluna) → Tratar divergencia da OC {n}: falta, sobra ou avaria (recusar ou receber com ressalva e foto) · resp.: Coordenador de Expedicao Entrada · prazo: 4 h uteis (desenho Bitrix V3) · conclui: manual, com resultado obrigatorio
- **Regra:** recebimento.conferido com divergencia → Comunicar OCF ao fornecedor (regra 22, mora no Supply) · resp.: Comprador da OC · prazo: 4 h uteis; reclamacao SPOT em 7 dias uteis · conclui: manual
- **Rotina/departamento:** Expedicao - Entrada: conferencia de quantidade e avaria e tratamento de divergencia
- **Substitui no Bitrix:** SPA 1502 etapas Conferencia/Pendencias; SPA 2178 funil 1516 'Divergencia'; robo 1538 (cria cartao no Recebimento) vira encadeamento por evento; BizProc 4578 (volumes recebidos x a caminho); n8n 'notificacao-quantidade-faltante' (inativo)
- **Depende de:** 101 (B4-02), 15 (A-15), 17 (A-17), 19 (A-19), 20 (A-20)
- **Pronto quando:** Conferir com falta publica recebimento.conferido aceito pelo contrato com divergencia marcada; o Supply cria a tarefa de OCF; a funcao recusa finalizar com sobra; o cartao em 'Divergencia' gera a tarefa ao coordenador.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:357,364-365,572; rotinas-kanban-automacao.json:118-121,446; rotinas-jornada-2.json:196-208; sistemas-lote-1.json:656-674; motor-promo-tarefas.md:164

### 103. Semear o quadro 'Triagem' e a regra 23 'Triar e fazer o CQ', emitindo triagem.ok na aprovacao  `B4-04`

**Sistema:** Estoki V2 · **Tipo:** kanban · **Estado:** a construir

O recebimento conferido cria 'Triar e fazer o CQ do lote {n}', herdando a unica tarefa criada por robo no CRM do Bitrix (2154 'Executar Triagem'); da SPA 1478 so se herda a regra (B4-01). A fila ordena eventos primeiro, prazo curto depois; o triador compara o fisico com a O.S. por amostragem AQL, com fotos e ate 4 repescagens. O calculo do CQ do BizProc 4762 vira funcao do Estoki, sem copiar o defeito que testa a repescagem 1 no lugar da 2. Aprovar publica triagem.ok, que dispara o saldo do fabricado no Finance (regra 24), a agenda no Fast (regra 25) e avisa Supply e Champions.

- **Quadro:** Triagem — Fila (Programada / Urgente / Diaria como prioridade) (backlog) → Em triagem (doing) → Repescagem (doing) → Relatorio final (doing) → Conserto interno (waiting) → Aprovado (done) → Reprovado (troca ou conserto) (cancelled)
- **Regra:** recebimento.conferido → Triar e fazer o CQ do lote {n} · resp.: fila Triagem (triadores em rodizio); Coordenador de Estoque e Triagem ve a fila · prazo: 8 h uteis (plano-D51, pendente) · conclui: manual, com checklist obrigatorio (AQL, foto geral e da etiqueta, 7 itens) e resultado aprovado/reprovado
- **Regra:** cartao entra em 'Reprovado' (robo de coluna) → Decidir troca, devolucao ou conserto das pecas reprovadas do lote {n} (motivo da lista de 9 da OCF) · resp.: Coordenador de Compras · prazo: dentro das 4 h uteis da OCF (proposta) · conclui: manual
- **Regra:** cartao entra em 'Aprovado' → Publicar triagem.ok (sem tarefa nova; abre a guarda em B4-06) · resp.: robo · prazo: imediato · conclui: robo
- **Rotina/departamento:** Estoque e Triagem: triagem e controle de qualidade, emissao de triagem.ok
- **Substitui no Bitrix:** SPA 2178 funil 1568 (Programada/Urgente/Diaria -> Em Triagem -> Repescagem -> Relatorio Final -> Desagrupar -> Conserto Interno -> Pecas Aprovadas/Reprovadas); robo 2154 'Executar Triagem' (SPA 1478); robos 2376 e 3278; BizProc 4762 (calculo do CQ)
- **Depende de:** 100 (B4-01), 102 (B4-03), 2 (A-02), 3 (A-03), 4 (A-04), 6 (A-06), 9 (A-09), 13 (A-13), 19 (A-19)
- **Pronto quando:** Um recebimento.conferido de teste cria 1 tarefa por lote; 'Urgente' aparece no topo; aprovar sem checklist e recusado; aprovar publica triagem.ok aceito pelo contrato triagem.ok/v1; teste do CQ calcula a repescagem 2 corretamente.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:342,348,357,363,367,611; rotinas-kanban-automacao.json:125-135,447-449; rotinas-jornada-2.json:215-240; rotinas-jornada-1.json:723-749; sistemas-lote-1.json:675-696; rotinas-departamentos.json:53; /home/user/promo-tarefas/contratos/registro.json:429-439

### 104. Criar os quadros 'Conserto' e 'Trocas e devolucoes' com a peca reprovada encadeada  `B4-05`

**Sistema:** Estoki V2 · **Tipo:** kanban · **Estado:** a construir

A peca reprovada com decisao 'conserto' vira tarefa no quadro Conserto: no maximo 2 rodadas com teste; a peca consertada volta para a triagem e a sem conserto vira troca/OCF. A troca ou devolucao ao fornecedor tem quadro proprio, com local separado para devolucao XBZ, etiqueta com empresa, material, quantidade, pedido e ticket; a devolucao do fornecedor entra como novo recebimento e o credito vira saldo no Supply e no Finance. Efeito: o conserto deixa de ser copia manual de cartao e fica rastreado ate cobrar o fornecedor.

- **Quadro:** Conserto; Trocas e devolucoes — Conserto: Fila de conserto (backlog) → Conserto: Em conserto (rodada 1 ou 2) (doing) → Conserto: Teste (doing) → Conserto: Recuperado, volta a triagem (done) → Conserto: Sem conserto (vira troca) (cancelled) → Trocas: Aberto (backlog) → Trocas: Em analise (doing) → Trocas: Em transito ao fornecedor (waiting) → Trocas: Recebido / finalizado (done) → Trocas: Recusado (cancelled)
- **Regra:** cartao da Triagem entra em 'Conserto interno' (robo cria tarefa em outro quadro) → Consertar pecas do lote {n} (tipo de defeito, quantidade) · resp.: Responsavel do conserto (papel) · prazo: a definir pelo dono (nao ha prazo na fonte) · conclui: manual; recuperado cria nova tarefa de triagem filha
- **Regra:** conserto em 'Sem conserto' ou decisao de troca/devolucao em B4-04 → Abrir troca ou devolucao ao fornecedor do lote {n} · resp.: fila Estoque e Triagem; fornecedor acionado pelo Comprador da OC · prazo: antes do prazo de reclamacao do fornecedor (SPOT 7 dias uteis) · conclui: manual, com etiqueta e numero do ticket
- **Rotina/departamento:** Estoque e Triagem: conserto interno, trocas e devolucoes (P29/P43)
- **Substitui no Bitrix:** SPA 1744 Conserto|Interno; SPA 2178 funis 1570 Conserto, 1566 Trocas, 1572 Devolucao; SPA 1494 Trocas|Devolucoes XBZ; SPA 1404 'Compras|Estoque/Triagem' (equivalencia NAO VERIFICADA); robo simples 2400 da SPA 2178 (funil 1570, 'Pecas sem conserto' copia o cartao para o 1566)
- **Depende de:** 103 (B4-04), 3 (A-03), 4 (A-04), 20 (A-20), 31 (A-31)
- **Pronto quando:** Reprovar com 'conserto' cria tarefa no quadro Conserto ligada ao lote; recuperar cria nova triagem; marcar 'sem conserto' cria a troca; a terceira rodada de conserto e recusada.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:331-333,341; rotinas-jornada-2.json:241-259; rotinas-jornada-1.json:1209-1232; sistemas-lote-1.json:697-710,820-834; rotinas-decisoes.json:801-814; rotinas-departamentos.json:54; rotinas-n8n.json:892-909

### 105. Semear o quadro 'Armazenagem e reserva' com guarda, saida para gravacao e requisicao interna  `B4-06`

**Sistema:** Estoki V2 · **Tipo:** kanban · **Estado:** a construir

A triagem aprovada cria a tarefa de guardar: etiqueta QR VOL-AAMM-NNNNNN por volume ('volume 1/3'), endereco (Rua, Modulo, Andar), foto do armazenado e reserva para o pedido. Hoje a tarefa de armazenagem do Estoki so nasce a mao. No mesmo quadro ficam a saida para gravacao interna (desembalar e deixar contado) ou externa (etiqueta para a gravadora, saida pela expedicao) e o retorno, e o atendimento da requisicao interna de insumos do almoxarifado, com entrega assinada, baixa e aviso a quem pediu.

- **Quadro:** Armazenagem e reserva — A guardar (backlog) → Etiquetando e enderecando (doing) → Reservado, aguardando saida (waiting) → Separando para saida (doing) → Entregue ao setor / guardado (done) → Cancelado (cancelled)
- **Regra:** triagem.ok (evento do proprio Estoki) → Etiquetar, enderecar e guardar o lote {n} reservado ao pedido {p} · resp.: fila Estoquistas (so o estoquista guarda e retira nos porta-paletes) · prazo: a definir; estoque sem pedido alerta em 30 dias (B4-07) · conclui: manual, com foto obrigatoria do armazenado
- **Regra:** agenda da gravacao marcada no Fast (evento a registrar) ou gravacao.concluida / manuseio.concluido (retorno) → Separar e entregar o lote {n} a gravacao interna/externa; receber e conferir o retorno · resp.: fila Estoquistas · prazo: antes do horario agendado da maquina · conclui: manual, com aceite e foto do setor que recebe
- **Regra:** pedido interno feito pela tela (modelo de tarefa) → Atender requisicao de insumos {item} para {departamento} · resp.: fila Almoxarifado (Estoque) · prazo: a definir pelo dono · conclui: manual, com assinatura de entrega e baixa
- **Rotina/departamento:** Estoque: armazenagem e reserva (P30), saida e retorno de gravacao, requisicao interna de insumos (almoxarifado)
- **Substitui no Bitrix:** SPA 2186 Armazenagem|Estoque (funis 1530 entrada e 1562 saida); SPA 1686 REQ|Materiais; SPA 1518 Manuseio (sai para o Fast); planilhas 'Entrada - Insumos' e 'Pedido Interno - Insumos'
- **Depende de:** 103 (B4-04), 3 (A-03), 20 (A-20), 25 (A-25), 33 (A-33)
- **Pronto quando:** Um triagem.ok de teste cria a tarefa de guarda; concluir sem foto e recusado; o pedido interno criado pelo modelo aparece na fila do almoxarifado e so fecha com assinatura.
- **Evidência:** sistemas-lote-1.json:711-727,745-763,835-846; rotinas-jornada-1.json:750-767; rotinas-jornada-2.json:260-281; rotinas-departamentos.json:55; PROCESSOS-BITRIX24-POR-SISTEMA.md:330,334

### 106. Gerar tarefas de custodia entre zonas, volume sumido (OCI 24 h) e tempo de permanencia estourado  `B4-07`

**Sistema:** Estoki V2 · **Tipo:** robo · **Estado:** a construir

Todo volume passa por bip em cada setor (RN-33): quem entrega registra, quem recebe aceita com foto. Sem aceite em 15 minutos o setor de destino recebe tarefa; em 1 hora vira pendencia do supervisor. Volume nao encontrado abre a OCI contra o ultimo responsavel, com 24 h para achar; se nao achar, segue para baixa por perda aprovada em B4-08. Cada quadro ganha alerta por tempo de permanencia: recebimento 4 h, triagem 8 h, expedicao 24 h, estoque sem pedido 30 dias. Efeito: nada some sem dono e o volume parado aparece antes de atrasar o pedido.

- **Quadro:** Ocorrencias de volume — Aberta (todo) → Procurando (doing) → Aguardando decisao de baixa (waiting) → Encontrado (done) → Baixado por perda (cancelled)
- **Regra:** transferencia entre zonas sem aceite em 15 min (robo por tempo) → Confirmar a custodia do volume {VOL} vindo de {zona} · resp.: responsavel da zona de destino (papel); escala ao supervisor de estoque em 1 h · prazo: 0,25 h util · conclui: por_evento do bip de aceite na funcao de custodia
- **Regra:** volume nao encontrado ou diferenca na contagem → Localizar o volume {VOL} (OCI) · resp.: ultimo responsavel registrado no bip (campo do evento) · prazo: 24 h · conclui: manual; nao achado abre a aprovacao de baixa (B4-08)
- **Regra:** cartao alem do tempo do setor (robo por tempo em cada quadro) → Aviso de volume parado ao responsavel e ao coordenador · resp.: responsavel do cartao e coordenador do setor · prazo: recebimento 4 h, triagem 8 h, expedicao 24 h, estoque sem pedido 30 dias (DEC-13/plano-D51, pendente) · conclui: robo
- **Rotina/departamento:** Operacao SP (todos os setores): custodia e bip por setor (RN-33, QR VOL-), ocorrencias de perda, OCI 24 h, tempos de permanencia
- **Substitui no Bitrix:** nenhuma (melhoria propria); substitui o uso manual das etapas 'Pendencias' das SPAs 1502 e 1506
- **Depende de:** 101 (B4-02), 105 (B4-06), 3 (A-03), 20 (A-20), 23 (A-23), 30 (A-30)
- **Pronto quando:** Transferencia de teste sem aceite gera a tarefa em 15 min e a pendencia em 1 h; o bip de aceite fecha a tarefa sozinho; OCI aberta mostra prazo de 24 h; cartao parado alem do tempo do setor dispara o aviso.
- **Evidência:** rotinas-jornada-1.json:674-699; sistemas-lote-1.json:728-744; rotinas-decisoes.json:764-784; rotinas-n8n.json:892-909; rotinas-departamentos.json:56; rotinas-jornada-2.json:260-281

### 107. Semear o quadro 'Inventario' com contagens recorrentes, ajuste aprovado pelo supervisor e baixa por alcada  `B4-08`

**Sistema:** Estoki V2 · **Tipo:** aprovacao · **Estado:** a construir

O supervisor abre o ciclo e as contagens viram tarefas por endereco, com 1a, 2a e 3a contagem. Divergencia que sobra apos a 3a contagem vira tarefa de aprovacao do ajuste pelo supervisor, com decisao registrada (hoje o Estoki aprova sem alterar o estoque). A baixa por perda tem alcada: ate R$ 500 o Coordenador de Logistica, acima o diretor (plano-D55). Entram como tarefas recorrentes a contagem cega diaria (10 volumes sorteados por setor), a contagem semanal por endereco e o inventario geral mensal, e os alertas diarios (estoque minimo 06:30, alerta de estoque 06:45, vencimento 07:00) viram tarefa para o supervisor.

- **Quadro:** Inventario — Planejado (backlog) → 1a contagem (doing) → 2a contagem (doing) → 3a contagem (doing) → Divergencia (waiting) → Ajuste aguardando supervisor (waiting) → Concluido (done) → Cancelado (cancelled)
- **Regra:** ciclo de inventario iniciado ou agenda recorrente (diaria, semanal, mensal) → Contar os itens do endereco {end} ({n}a contagem / contagem cega) · resp.: Operadores de estoque em rodizio · prazo: no dia da contagem · conclui: manual, com a quantidade contada
- **Regra:** divergencia apos a 3a contagem → Aprovar ajuste de estoque de {item} (motivo: perda, quebra, correcao, inventario, vencimento) · resp.: Supervisor de estoque, sem autoaprovacao · prazo: a definir pelo dono · conclui: robo apos a decisao registrada
- **Regra:** baixa por perda (inventario ou OCI de B4-07) → Aprovar baixa por perda de {VOL} (R$ {valor}) · resp.: Coordenador de Logistica ate R$ 500; Diretor acima · prazo: a definir pelo dono · conclui: robo apos a decisao; custo ao pedido no Finance
- **Regra:** alerta diario de estoque (cron 06:30, 06:45, 07:00) → Tratar alerta de estoque minimo, vencimento ou gargalo · resp.: Supervisor de estoque · prazo: mesmo dia util (proposta) · conclui: por_evento do alerta marcado como resolvido
- **Rotina/departamento:** Estoque: inventario ciclico e ajustes, contagem cega, alertas diarios de estoque
- **Substitui no Bitrix:** SPA 2194 Inventario (Planejado -> 1a/2a/3a contagem -> Divergencia -> Ajustado -> Concluido; hoje vazia)
- **Depende de:** 106 (B4-07), 3 (A-03), 26 (A-26), 27 (A-27), 32 (A-32)
- **Pronto quando:** Um ciclo de teste gera as tarefas de contagem; divergencia apos a 3a contagem cria a aprovacao do supervisor e o estoque so muda depois de aprovado; baixa de R$ 600 vai ao diretor; as contagens recorrentes nascem sozinhas.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:332,343,350,371; sistemas-lote-1.json:802-819,847-860; rotinas-decisoes.json:785-800; rotinas-jornada-1.json:674-699; rotinas-departamentos.json:56; rotinas-jornada-2.json:260-281

### 108. Semear o quadro 'Expedicao Saida' e a regra 27 'Conferir pedido completo e separar volumes'  `B4-09`

**Sistema:** Estoki V2 · **Tipo:** kanban · **Estado:** a construir

Quando o Fast termina o manuseio, nasce 'Conferir pedido completo e separar volumes': separar e agrupar os itens (picking e ondas nascem da regra, nao a mao), contar, pesar e medir cada volume, separar o presente do comprador (estoque de presentes, etiqueta verde 'PRESENTE', lacrado, por cima, com foto) e gerar o romaneio. Ao concluir, o Estoki publica pedido.completo (vai ao Faturamento, regra 28) e romaneio.pronto (Loggi recota com peso real). As travas dos BizProcs viram funcao: 4618 'nao lacre a caixa' quando a contagem e menor que o pedido, 4622/4752 soma dos volumes PP...GG, e o agrupamento 3282 do n8n passa a ter trava contra repeticao. Pedido incompleto vira aprovacao de expedicao parcial ou espera na prateleira de pendencias.

- **Quadro:** Expedicao Saida — Liberado (backlog) → Contagem (doing) → Agrupar pedido (doing) → Aguardando NF (waiting) → Etiquetas e conferencia final (doing) → No box (todo) → Coletado (done) → Pendencias (cancelled)
- **Regra:** manuseio.concluido (Fast; ja no registro) → Conferir pedido completo e separar volumes do pedido {n} · resp.: fila Expedicao Saida · prazo: 24 h uteis (plano-D51, pendente) · conclui: manual, com checklist (contagem = pedido, peso e medida por volume, presente separado com foto, romaneio); ao concluir publica pedido.completo e romaneio.pronto
- **Regra:** contagem menor que o pedido (trava da funcao) → Recontar o pedido {n} (nao lacre a caixa) e avisar o vendedor do que falta ou sobra · resp.: fila Expedicao Saida · prazo: dentro das 24 h da regra · conclui: manual, com motivo
- **Regra:** pedido sem todos os itens → Aprovar expedicao e faturamento parcial do pedido {n} · resp.: Gestao Administrativa (vendedor pede; pendente em B4-01) · prazo: a definir pelo dono · conclui: robo apos a decisao; sem aprovacao o material espera em 'Aguardando NF' com motivo
- **Rotina/departamento:** Expedicao - Saida: picking e ondas, romaneio, P34 pedido completo, pedido incompleto, presente do comprador
- **Substitui no Bitrix:** SPA 1506 Expedicao|Saidas funil 476 (Material Liberado -> Contagem -> Agrupar Itens -> Reagrupado -> Selecao de Presente -> Relatorio Final -> Impressao NF/Etiquetas -> Conferencia Final -> Armazenado em Box -> Coletado/Pendencias); robos 3282 e 3284; BizProcs 4614, 4616, 4618, 4622/4752; n8n 16 'Agrupar Pedidos Expedicao Saida'
- **Depende de:** 100 (B4-01), 2 (A-02), 3 (A-03), 6 (A-06), 13 (A-13), 15 (A-15), 26 (A-26)
- **Pronto quando:** O contrato pedido.completo (dono Estoki, destino Finance) esta no registro (hoje nao existe em contratos/registro.json). Um manuseio.concluido de teste cria a tarefa. Concluir com contagem menor e recusado e cria a recontagem. Concluir certo publica pedido.completo e romaneio.pronto validos. Pedido incompleto gera a aprovacao para a Gestao Administrativa.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:335,343,349,358,366,368-369; rotinas-kanban-automacao.json:137-147,452-453; rotinas-jornada-2.json:368-391; rotinas-jornada-1.json:867-888; rotinas-departamentos.json:63-65; sistemas-lote-1.json:764-801; rotinas-n8n.json:874-891; /home/user/promo-tarefas/contratos/registro.json:159-167,331-338

### 109. Travar o portao 'Aguardando NF' e criar a regra 29 'Despachar pedido' ate a coleta no box  `B4-10`

**Sistema:** Estoki V2 · **Tipo:** regra · **Estado:** a construir

Sem nota autorizada nada sai: o cartao fica em 'Aguardando NF' e so passa para etiquetas quando chega nf.autorizada, que tambem cria 'Despachar pedido {n}' com prazo igual a data-limite de despacho. A tarefa fecha sozinha quando o Loggi publica pedido.despachado. No despacho: bip de todas as caixas na doca com peso real, foto da coleta e do documento do motorista, NF de transporte em 2 vias, romaneio assinado com documento e placa, cartao de alerta. Coletas separadas em futura, diaria e atrasada, com alerta de prazo de coleta. A retirada FOB vira 'agendar retirada' com registro de quem retirou. O endereco de box segue a decisao do Box 1510 (B4-01).

- **Quadro:** Expedicao Saida — Aguardando NF (waiting) → Etiquetas e conferencia final (doing) → No box (todo) → Coletado (done)
- **Regra:** nf.autorizada (Finance; ja no registro) → Despachar pedido {n} · resp.: fila Expedicao Saida · prazo: data-limite de despacho (campo do evento, regra 14) · conclui: por_evento pedido.despachado (Loggi)
- **Regra:** coleta agendada passou do prazo maximo sem coleta (robo por tempo) → Aviso de coleta atrasada ao Coordenador de Logistica · resp.: Coordenador de Logistica · prazo: imediato · conclui: robo
- **Regra:** pedido com retirada pelo cliente (FOB) → Agendar retirada do pedido {n} e registrar quem retirou · resp.: fila Expedicao Saida · prazo: data-limite de despacho · conclui: manual, com nome, documento e foto ou assinatura; carta de autorizacao quando em transportadora
- **Rotina/departamento:** Expedicao - Saida: P37 despachar, box de saida, variacao retirada FOB
- **Substitui no Bitrix:** SPA 1506 etapas Impressao NF/Etiquetas -> Conferencia Final -> Armazenado em Box -> Coletado; Box 1510 (destino pendente); funil 1476 (futura/diaria/atrasada); robos 1202/1242 pedem NF ao n8n (1202 em URL de teste) e 1206/1246 avisam 1506 e 1230
- **Depende de:** 100 (B4-01), 108 (B4-09), 22 (A-22), 23 (A-23), 25 (A-25)
- **Pronto quando:** O registro lista Estoki_V2 entre os destinos de pedido.despachado (hoje so Champions e Zapp, registro.json:295-304). Sem nf.autorizada, mover de 'Aguardando NF' e recusado. Com o evento, o cartao anda e nasce 'Despachar pedido' com prazo = data-limite. Concluir a mao e recusado. Um pedido.despachado de teste conclui a tarefa.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:336,349,359,610; rotinas-kanban-automacao.json:137-147,454; rotinas-jornada-2.json:439-459; rotinas-jornada-1.json:956-979,1074-1095,1350-1366; /home/user/promo-tarefas/contratos/registro.json:170-179,295-304; /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:335,339,493

### 110. Semear o quadro 'Logistica' no Loggi e a regra 14 'Definir data-limite de despacho'  `B4-11`

**Sistema:** Loggi Flow V2 · **Tipo:** kanban · **Estado:** a construir

O Loggi troca seus dois quadros proprios ('Cotacao e Despacho' e 'Kanban de Entregas') por um unico quadro 'Logistica', com o Lalamove como tipo de transporte. 'Normal', 'Risco de atraso' e 'Atrasado' viram cor pelo prazo em 'Em transito', nao colunas. O primeiro cartao de cada pedido e 'Definir data-limite de despacho', a data contra a qual todos os times trabalham; ela substitui o robo 2284 e o n8n que copiava a data para 5 cartoes, e precisa seguir num campo de evento para virar o prazo das regras 29.

- **Quadro:** Logistica — Planejar transporte (backlog) → Cotando frete (doing) → Agendar coleta (todo) → Aguardando coleta (waiting) → Em transito (cor: normal / risco / atrasado) (doing) → Entregue (done) → Pendencias (waiting) → Cancelado (cancelled)
- **Regra:** pedido.criado hoje (no registro); pedido.formalizado quando registrado → Definir data-limite de despacho do pedido {n} · resp.: fila Logistica (Coordenador de Logistica) · prazo: 1 dia util = 8 h uteis (proposta) · conclui: manual, com o campo data-limite obrigatorio
- **Rotina/departamento:** Logistica: planejamento de frete e data-limite de despacho (P19)
- **Substitui no Bitrix:** SPA 1452 Planejamentos|Log funil 424 (Solicitacoes -> Levantamento -> Lista/Transmissao -> Cotacao Automatica -> Semi-automatica -> Ranking + Barato -> Ranking + Rapido -> Pre-Selecionada/Pendencias); robo 2284; n8n 248 'Sincronizar Data Limite de Despacho'; etapas de 1218, 1222, 1230 e 1234 viram colunas
- **Depende de:** 2 (A-02), 4 (A-04), 13 (A-13), 15 (A-15), 17 (A-17), 25 (A-25)
- **Pronto quando:** O quadro 'Logistica' aparece no Loggi com as 8 colunas e o cartao Lalamove marcado como tipo; um pedido.criado de teste cria a tarefa de data-limite; concluir sem a data e recusado.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:376,386,390-402,409,416; rotinas-jornada-1.json:1644-1659; rotinas-departamentos.json:44; sistemas-lote-4.json:201-231; rotinas-kanban-automacao.json:149-159,439; /home/user/promo-tarefas/contratos/registro.json:278-292

### 111. Criar a regra 20 'Planejar coleta (modal)' com cotacao automatica e validacao da transportadora  `B4-12`

**Sistema:** Loggi Flow V2 · **Tipo:** regra · **Estado:** a construir

Quando o Supply autoriza a coleta, nasce 'Planejar coleta (modal)', que fecha sozinha quando a coleta acontece. O criterio do robo 2440 vem do Supply como condicao (XBZ vai de Lalamove; SPOT com local de coleta vai de Lalamove; SPOT sem local vai de transportadora; SPOT abaixo de R$ 499,99 coleta pela Promo). A cotacao e o ranking dos robos 2268/4376/2272/2274 viram a funcao cotar_frete (o 2272 rodava em URL de teste), com validade conferida (Lalamove 5 min, Braspress 23h59, Rodonaves pela data). Pessoa so entra na excecao: nenhuma transportadora atende, ou transportadora/motorista novo que precisa ser validado antes da 1a contratacao.

- **Quadro:** Logistica — Planejar transporte (backlog) → Cotando frete (doing) → Agendar coleta (todo)
- **Regra:** compra.coleta_autorizada (Supply; a registrar) → Planejar coleta (modal) da OC {n} · resp.: fila Logistica · prazo: 4 h uteis (proposta) · conclui: por_evento coleta.realizada
- **Regra:** cotar_frete sem transportadora que atenda → Escolher transporte da OC/pedido {n}: nenhuma cotacao atende · resp.: Coordenador de Logistica · prazo: dentro do prazo da regra 20 · conclui: manual, com motivo obrigatorio
- **Regra:** transportadora ou motorista terceirizado sem validacao → Validar transportadora antes da 1a contratacao (Receita, Escavador, consulta financeira, Street View, Reclame Aqui, visita) ou motorista (documentos, videochamada, restricoes, placa) · resp.: Coordenador de Logistica; transportadora nova com autorizacao da direcao · prazo: antes da contratacao · conclui: manual, resultado Validada / Risco de fraude
- **Rotina/departamento:** Logistica: P26 modal e frete de entrada; homologacao de transportadora e motorista
- **Substitui no Bitrix:** SPA 1218 Cotacoes|Log funil 188; SPA 1452; robos 1094, 1788, 1098, 1100, 1102 (semiautomatica; so a acao de WhatsApp esta desligada), 2268/4376/2272/2274, 2440 (SPA 2226), 2448/2454; SPA 1810 Validacao|Transporte (destino pendente, B4-01); n8n 'Cotacao Automatica LOG', 'Ranking de Transportadoras'
- **Depende de:** 100 (B4-01), 110 (B4-11), 15 (A-15), 21 (A-21), 26 (A-26)
- **Pronto quando:** O contrato compra.coleta_autorizada (dono Supply, destino Loggi) esta no registro (hoje nao existe). Um compra.coleta_autorizada de teste cria a tarefa com o modal sugerido pelo criterio do Supply. Um coleta.realizada da mesma OC a fecha. Cotacao sem resultado cria a excecao. Transportadora nao validada nao aparece para escolha enquanto a tarefa de validacao nao for concluida.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:275,410,415; rotinas-jornada-1.json:625-648; rotinas-jornada-2.json:120-164; rotinas-departamentos.json:48; rotinas-n8n.json:785-804; sistemas-lote-4.json:232-258,380-411; rotinas-kanban-automacao.json:445

### 112. Agendar e acompanhar a coleta ate publicar coleta.realizada ao Estoki  `B4-13`

**Sistema:** Loggi Flow V2 · **Tipo:** robo · **Estado:** a construir

Com o transporte escolhido, o cartao vai para 'Agendar coleta': com API a coleta e pedida sozinha; sem API (ex.: Braspress pelo portal) nasce tarefa para a Logistica pedir e anexar o comprovante. Passou do prazo sem coleta, o coordenador e avisado. Na transportadora, o comprador confirma com o fornecedor que a coleta aconteceu. Ao conferir os volumes coletados, o Loggi publica coleta.realizada, que fecha a regra 20 e abre a regra 21 no Estoki (substitui o robo 1018). O robo 1110 'transporte selecionado' vira eventos, nao tarefa. Entram aqui a entrada aerea com 'retira' no terminal, insumos e importacao, e os fretes internos (transporte proprio).

- **Quadro:** Logistica — Agendar coleta (todo) → Aguardando coleta (waiting) → Em transito (doing)
- **Regra:** cartao entra em 'Agendar coleta' com transportadora sem API (robo de coluna) → Pedir coleta a {transportadora} e anexar o comprovante (OC {n}) · resp.: Analista de Logistica · prazo: coleta no dia util seguinte (proposta) · conclui: manual, com anexo obrigatorio
- **Regra:** coleta agendada vencida sem coleta (robo por tempo) → Cobrar a transportadora ou levar a filial (coleta {n}) · resp.: Coordenador de Logistica · prazo: mesmo dia util · conclui: manual
- **Regra:** entrada aerea com 'retira' ou importacao → Agendar retirada no terminal com a minuta (OC {n}) · resp.: Analista de Logistica · prazo: a definir pelo dono · conclui: manual; frete a pagar segue para B4-18
- **Rotina/departamento:** Logistica: P27 coleta e transporte ate SP, fretes internos, insumos e entrada aerea/importacao
- **Substitui no Bitrix:** SPA 1222 Coletas|Log funil 190 (Agendamento -> Solicitacao -> Coleta Agendada -> Aguardando -> Realizada -> Solicitacao de Pagamento -> Material Recebido/Pendencias) e funil 202 'Programar Coletas'; robos 1018 e 3120 (SPA 1222) e 1040 (funil 202, pede NF pela URL de teste); robo 1110 da SPA 1218 (transporte selecionado cria a coleta)
- **Depende de:** 111 (B4-12), 20 (A-20), 22 (A-22), 23 (A-23), 25 (A-25)
- **Pronto quando:** Transportadora sem API gera a tarefa com anexo obrigatorio; coleta vencida avisa o coordenador; conferir os volumes publica coleta.realizada valido, fecha a regra 20 e cria o cartao no Estoki (B4-02).
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:388,417-418; rotinas-jornada-1.json:649-673,1074-1095; rotinas-jornada-2.json:165-190; sistemas-lote-4.json:232-258,356-367; /home/user/promo-tarefas/contratos/registro.json:86-93

### 113. Criar a regra 27 'Programar a expedicao' com frete final, aprovacao da cotacao e ligacao das 08h  `B4-14`

**Sistema:** Loggi Flow V2 · **Tipo:** regra · **Estado:** a construir

Quando o manuseio termina, a Logistica recebe 'Programar a expedicao (frete, coleta e romaneio)'. Ao chegar o romaneio.pronto do Estoki, o cartao volta para 'Cotando frete' e a cotacao e refeita com peso real, seguindo as regras de 2024: peso unitario x quantidade + 3 kg, cobertura por CEP, restricoes, 3 melhores por valor e prazo, motivo obrigatorio, conferencia da pre-nota e teto do frete pago pela Promo. Ate existir alcada (DD-13), a Gestao Administrativa aprova a cotacao de saida. A ligacao diaria das 08h para as transportadoras com carga em transito vira tarefa recorrente.

- **Quadro:** Logistica — Planejar transporte (backlog) → Cotando frete (doing) → Agendar coleta (todo)
- **Regra:** manuseio.concluido (Fast; ja no registro) → Programar a expedicao do pedido {n} (frete, coleta e romaneio) · resp.: fila Logistica · prazo: 24 h uteis (plano-D51, pendente) · conclui: manual, com checklist das regras da Fase 6
- **Regra:** frete de saida escolhido → Aprovar cotacao de frete do pedido {n} · resp.: Gestao Administrativa (ate haver alcada) · prazo: a definir pelo dono · conclui: robo apos a decisao registrada
- **Regra:** agenda fixa: todo dia util as 08h → Ligar para as transportadoras com carga em transito e anotar quem atendeu · resp.: Coordenador de Logistica · prazo: mesmo dia, ate 09h (proposta) · conclui: manual
- **Rotina/departamento:** Logistica: P35 frete final, cotacao de frete (rotina 2024) e ligacao das 08h
- **Substitui no Bitrix:** SPA 1506 'Selecao Presente|Comprador' robos 1172/4410 criam Cotacoes|Log 1218; n8n 'Cotacao Automatica LOG', 'Painel Cotacao Sync' (13 transportadoras), N1-79, N2-94, N2-105, N2-128; planilha 'Cotacao de Fretes' (tarefa diaria de 2024)
- **Depende de:** 110 (B4-11), 111 (B4-12), 108 (B4-09), 22 (A-22), 26 (A-26), 32 (A-32)
- **Pronto quando:** Um manuseio.concluido de teste cria a tarefa; um romaneio.pronto do mesmo pedido move o cartao para 'Cotando frete'; a escolha so vale depois da aprovacao registrada; a tarefa das 08h nasce sozinha nos dias uteis.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:411; rotinas-jornada-1.json:909-931,1022-1051; rotinas-jornada-2.json:392-413; rotinas-departamentos.json:45-46; rotinas-n8n.json:805-822; sistemas-lote-4.json:259-278; /home/user/promo-tarefas/contratos/registro.json:331-338

### 114. Criar a regra 29 'Contratar e acompanhar transporte' com rastreio pelo prazo e entregas da semana  `B4-15`

**Sistema:** Loggi Flow V2 · **Tipo:** regra · **Estado:** a construir

A nota autorizada cria 'Contratar e acompanhar transporte', com prazo na data-limite, que fecha sozinha quando o pedido e entregue. O Loggi le o box do Estoki e publica pedido.despachado, que leva o cartao para 'Em transito'. Ali a cor mostra normal, risco (2 dias antes da data prometida) ou atrasado (dias uteis desde o CT-e acima do prazo cotado; parado = mais de 48 h sem evento). O laco de rastreio Rodonaves a cada 2 h (robos 1488/1490/1492) vira vigia por agenda: atrasado gera tarefa a Logistica; risco avisa cliente e vendedor pelo Zapp, sem tarefa. Toda segunda as 07h sai a lista de entregas da semana.

- **Quadro:** Logistica — Aguardando coleta (waiting) → Em transito (cor: normal / risco / atrasado) (doing) → Entregue (done)
- **Regra:** nf.autorizada (Finance; ja no registro) → Contratar e acompanhar transporte do pedido {n} · resp.: fila Logistica · prazo: data-limite de despacho · conclui: por_evento pedido.entregue
- **Regra:** vigia de rastreio (agenda a cada 2 h) marca atrasado ou parado → Tratar entrega atrasada do pedido {n} · resp.: Analista de Logistica; parada de 3 dias ou mais na filial vai ao Coordenador de Logistica · prazo: a definir pelo dono · conclui: manual, com resultado
- **Regra:** agenda fixa: segunda-feira 07h → Enviar a lista de entregas da semana (segunda a sabado) pelo Zapp · resp.: robo; Coordenador de Logistica recebe · prazo: segunda 07h · conclui: robo
- **Rotina/departamento:** Logistica: P37 registro do despacho, P38 rastrear (normal/risco/atrasado), entregas da semana
- **Substitui no Bitrix:** SPA 1230 Acompanhamentos|Log funil 194 (Recebido/Coletado -> Transito -> Normal -> Risco de Atraso -> Atrasado -> Entregue -> Finalizada); SPA 1234 funil 214; robos 1488/1490/1492; n8n 'Tracking Painel 30 min', 'Risco de Atraso', 'Alertas - Entregas Paradas' (8h), #205 entregas da semana (desligado)
- **Depende de:** 109 (B4-10), 110 (B4-11), 22 (A-22), 23 (A-23), 29 (A-29)
- **Pronto quando:** Um nf.autorizada de teste cria a tarefa com prazo na data-limite; um pedido.despachado move o cartao para 'Em transito'; a cor muda sozinha para risco e atrasado pela data; o vigia de 2 h cria a tarefa de atraso; um pedido.entregue conclui a tarefa principal.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:389,399,412,419,423; rotinas-jornada-1.json:980-1001,1096-1119; rotinas-jornada-2.json:460-480; rotinas-decisoes.json:851-864; rotinas-n8n.json:823-841,859-873; sistemas-lote-4.json:279-306; /home/user/promo-tarefas/src/hooks/tasks/prazoUtil.ts:43; /home/user/promo-tarefas/contratos/registro.json:295-316

### 115. Exigir o comprovante para fechar a entrega e publicar pedido.entregue com ativacao do cliente  `B4-16`

**Sistema:** Loggi Flow V2 · **Tipo:** regra · **Estado:** a construir

Quando a transportadora informa a entrega, a Logistica recebe a tarefa de anexar o comprovante (foto ou assinatura), quantos volumes e quem recebeu, parcial ou total. So com o anexo o Loggi publica pedido.entregue, que fecha a regra 29, abre o pos-venda no Champions e a NF de venda e o boleto no Finance (regra 30) e ativa o cliente no Singu. O envio do comprovante ao vendedor pelo robo 4436 (que rodava em URL de teste) vira funcao. Efeito: o boleto passa a seguir a entrega total comprovada, salvo 'faturar parcial'.

- **Quadro:** Logistica — Em transito (doing) → Entregue (done)
- **Regra:** rastreio ou motorista informa 'entregue' → Anexar comprovante de entrega do pedido {n} (quem recebeu, volumes, parcial ou total) · resp.: Analista de Logistica · prazo: a definir pelo dono (regra 30 propoe 1 dia util para o pos-venda) · conclui: manual, com anexo obrigatorio; ao concluir publica pedido.entregue
- **Rotina/departamento:** Logistica: P39 entregar, comprovar e ativar cliente
- **Substitui no Bitrix:** SPA 1230 'Material Entregue' robo 4436 (URL de teste) e 'Entrega Finalizada' robo 1500 -> SPA 1234 funil 212; robo 1030 (motorista terceirizado); n8n N2-123 e N2-127
- **Depende de:** 114 (B4-15), 25 (A-25)
- **Pronto quando:** Concluir a tarefa sem anexo e recusado; com anexo, o Loggi publica pedido.entregue valido, a tarefa da regra 29 fecha e o Champions e o Finance recebem o evento.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:420; rotinas-jornada-1.json:1002-1021,1120-1135; rotinas-jornada-2.json:481-503; rotinas-n8n.json:842-858; sistemas-lote-4.json:279-306; /home/user/promo-tarefas/contratos/registro.json:307-316

### 116. Tratar ocorrencias, sinistro, reentrega, logistica reversa e cancelamento na coluna 'Pendencias'  `B4-17`

**Sistema:** Loggi Flow V2 · **Tipo:** regra · **Estado:** a construir

Toda ocorrencia de transporte vira tarefa com tipo de lista fechada (avaria, extravio, retida na SEFAZ, atraso, local errado, onibus nao descarregou, outra filial, cliente errado) e o cartao vai para 'Pendencias' com motivo. Sinistro ganha data-limite de reclamacao com aviso antes de vencer (Total Express 15 dias corridos, extravio 90); o ressarcimento vira credito no Finance, nunca abatido da fatura. Reentrega registra motivo e quem paga (RN-14). Devolucao e estorno ganham aprovacao (hoje qualquer usuario aprova). Pedido cancelado cancela planejamento, cotacao e coleta; a corrida so conta cancelada apos confirmacao da Lalamove.

- **Quadro:** Logistica — Pendencias (waiting) → Cancelado (cancelled)
- **Regra:** ocorrencia recebida da transportadora ou registrada → Tratar ocorrencia {tipo} do pedido {n} · resp.: Analista de Logistica · prazo: a definir pelo dono · conclui: manual, com resultado e fotos
- **Regra:** ocorrencia de avaria, extravio ou roubo → Abrir reclamacao de sinistro na transportadora (pedido {n}) · resp.: Coordenador de Logistica · prazo: data-limite do contrato da transportadora, com aviso antes · conclui: manual, com protocolo
- **Regra:** entrega frustrada → Registrar motivo e responsavel da reentrega e agendar nova entrega · resp.: Analista de Logistica · prazo: a definir pelo dono · conclui: manual; custo lancado contra quem errou
- **Regra:** pedido de devolucao ou estorno → Aprovar logistica reversa do pedido {n} · resp.: Coordenador de Logistica · prazo: a definir pelo dono · conclui: robo apos a decisao
- **Regra:** pedido.cancelado (Champions; ja no registro) → Cancelar planejamento, cotacao e coleta do pedido {n} · resp.: fila Logistica · prazo: mesmo dia util (proposta) · conclui: manual; tarefas abertas do pedido canceladas com motivo
- **Rotina/departamento:** Logistica: ocorrencias, sinistro, reentrega paga por quem errou (RN-14), logistica reversa, cancelamento na logistica
- **Substitui no Bitrix:** SPA 1050 Ocorrencias; etapa 'Pendencias' do funil 194 e das SPAs 1452 e 1222; planilha 'Motivos de Transporte - Interno'
- **Depende de:** 110 (B4-11), 4 (A-04), 23 (A-23), 26 (A-26)
- **Pronto quando:** Ocorrencia de teste cria a tarefa e leva o cartao a 'Pendencias'; o sinistro mostra a data-limite e avisa antes; a reversa so anda com aprovacao registrada; um pedido.cancelado cria a tarefa de cancelamento.
- **Evidência:** rotinas-jornada-1.json:1096-1119,1209-1232,1383-1398; rotinas-departamentos.json:49,51; sistemas-lote-4.json:307-323,342-355; /home/user/promo-tarefas/contratos/registro.json:263

### 117. Conferir CT-e contra a cotacao e pedir ao Finance o pagamento do frete e a recarga das carteiras  `B4-18`

**Sistema:** Loggi Flow V2 · **Tipo:** regra · **Estado:** a construir

A fatura da transportadora (Rodonaves e Total Express quinzenais) vira tarefa de conferencia em tres: cotacao escolhida x DACTE x boleto, peso cotado x cobrado. Bateu: o Loggi pede o pagamento ao Finance, que paga com a alcada DD-43; o pagamento sai da SPA 1226, que estava fora da alcada do Contas a Pagar. Diferente: tarefa de contestacao, e diferenca acima de R$ 500 avisa o Financeiro. Saldo baixo nas carteiras pre-pagas (Lalamove, Melhor Envio) vira pedido de recarga ao Finance, que concilia o extrato contra corridas e etiquetas.

- **Quadro:** Frete a pagar — Fatura recebida (backlog) → Conferindo (doing) → Divergencia (waiting) → Pagamento pedido ao Finance (done)
- **Regra:** CT-e ou fatura de transportadora recebida → Conferir fatura {n}: cotacao x DACTE x boleto · resp.: Analista de Logistica · prazo: a definir pelo dono (fatura quinzenal) · conclui: manual; igual publica pagamento.solicitado de frete ao Finance
- **Regra:** conferencia com diferenca → Contestar diferenca de frete da fatura {n} · resp.: Coordenador de Logistica (acima de R$ 500 avisa o Financeiro) · prazo: a definir pelo dono; tolerancia de 10% pendente (Q55) · conclui: manual
- **Regra:** saldo baixo na carteira pre-paga → Pedir recarga da carteira {Lalamove/Melhor Envio} · resp.: Coordenador de Logistica · prazo: mesmo dia util (proposta) · conclui: por_evento pagamento.efetuado
- **Rotina/departamento:** Logistica e Financeiro - Contas a Pagar: P41 conferir CT-e e pedir pagamento, recarga de carteiras pre-pagas
- **Substitui no Bitrix:** SPA 1226 Pagamentos|Log; etapa 'Solicitacao de Pagamento' do funil 190 (1222); etapa 'Solicitacoes|Pagamento' do funil 730 (1690)
- **Depende de:** 100 (B4-01), 110 (B4-11), 17 (A-17), 27 (A-27)
- **Pronto quando:** O registro passa a ter o pedido de pagamento de frete com o Loggi como dono (hoje pagamento.solicitado tem dono Promo_Supply_V2) e lista o Loggi entre os destinos de pagamento.efetuado (hoje so Supply e Champions). Fatura de teste igual a cotacao publica o pedido de pagamento de frete, aceito pelo Finance. Fatura diferente cria a contestacao. A tarefa de recarga fecha quando chega pagamento.efetuado.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:379; rotinas-jornada-1.json:1186-1208; rotinas-jornada-2.json:577-596; rotinas-departamentos.json:49-50; sistemas-lote-4.json:165-200,324-341; /home/user/promo-tarefas/contratos/registro.json:226,238

### 118. Semear o quadro 'Corridas' e registrar os eventos corrida.solicitada e corrida.status  `B4-19`

**Sistema:** Lalamove V2 · **Tipo:** kanban · **Estado:** a construir

O Lalamove so executa a corrida que o Loggi pedir. As 18 etapas da SPA 1690 (com 'Pedido|Entregue' e 'Pedidos|Declinados' repetidas) viram um quadro de 8 colunas em que o cartao anda pelos estados da corrida, sem gerar tarefa a cada passo. Cobre a coleta em fornecedor da Grande SP (uso principal, cerca de 20 por dia util), a entrega rapida ao cliente, a corrida agendada (de 30 min a 30 dias, com lembrete 30 min antes) e a corrida pedida no app e registrada depois (importada por ID ou CSV, sem tarefa nova). 'Agrupar pedidos da mesma origem' vira funcao por regiao e janela. A cotacao travada desde 11/03/2026 nao se herda. Os eventos corrida.solicitada e corrida.status nao estao entre os 17 do Bloco A e precisam de contrato aqui.

- **Quadro:** Corridas — Solicitacoes (backlog) → Agrupar pedidos (todo) → Cotacao e pedido (doing) → Encontrando motorista (waiting) → A caminho (doing) → Coletado (doing) → Entregue (concluida, com foto) (done) → Declinados (cancelada, rejeitada, expirada) (cancelled)
- **Regra:** corrida.solicitada (Loggi; contrato a registrar) → Executar corrida {coleta Grande SP / entrega rapida / agendada} - OC ou pedido {n} · resp.: fila Logistica (Analista de Logistica) · prazo: sem prazo definido na fonte; agendada avisa 30 min antes · conclui: por_evento corrida.status concluida com comprovante; estados da corrida movem o cartao
- **Rotina/departamento:** Logistica: coleta na Grande SP, entrega rapida, agendamento, corrida pedida no app e registrada depois, agrupar pedidos da mesma origem
- **Substitui no Bitrix:** SPA 1690 Lalamove funil 730 'Automatico' (18 etapas), funil 876 'Agendamentos' (11), funil 1406 'Manual' (8), funil 878 'Historico'; funil 202 etapa 'Coleta Lalamove'; funil 212 'Entrega Lalamove'; funil 478 'Material Coletado Transportadora Lalamove'; processo 1306 de cotacao travado (nao herdar); n8n 'Agrupar Pedidos Lalamove'
- **Depende de:** 111 (B4-12), 112 (B4-13), 2 (A-02), 13 (A-13), 17 (A-17), 22 (A-22), 23 (A-23)
- **Pronto quando:** Os contratos corrida.solicitada e corrida.status estao no registro; um corrida.solicitada de teste cria o cartao em 'Solicitacoes'; cada corrida.status move o cartao sem criar tarefa; COMPLETED com foto conclui; corrida importada por ID aparece na coluna do seu estado.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:381,387,403,421; sistemas-lote-4.json:5-19,20-94,152-164; rotinas-kanban-automacao.json:161-171; rotinas-departamentos.json:47; rotinas-n8n.json:910-935; /home/user/promo-tarefas/contratos/registro.json (sem corrida.*)

### 119. Ligar as excecoes da corrida a tarefas: aprovar motorista e corrida, trocar motorista, cancelar com motivo  `B4-20`

**Sistema:** Lalamove V2 · **Tipo:** aprovacao · **Estado:** a construir

Os BizProcs 4492 (trocar motorista), 4494 (cancelar) e 4496 (taxa de urgencia) e os 16 robos viram funcoes do Lalamove V2 (ja construidas; trocar motorista sem teste; cancelar aceita sem motivo). Pessoa so entra na excecao: aprovar motorista novo ou de risco alto na fila (hoje tela /approvals), aprovar corrida ou taxa de urgencia acima de R$ 150 (recomendacao DD-13), trocar motorista com um dos motivos padrao (so 15 min apos o aceite e antes da coleta) e cancelar com motivo e taxa avisada. Na coleta XBZ, os dados do motorista vao ao comprador para cadastrar o portador antes da chegada, senao a coleta volta vazia.

- **Quadro:** Corridas — Encontrando motorista (waiting) → A caminho (doing) → Declinados (cancelled)
- **Regra:** motorista na fila de aprovacao (1a corrida, risco alto ou abaixo do minimo de corridas) → Aprovar motorista para a corrida {n} · resp.: Coordenador de Logistica · prazo: urgencia pela espera: menos de 5, 5-15, 15-30, mais de 30 min · conclui: robo apos a decisao registrada
- **Regra:** corrida ou taxa de urgencia acima de R$ 150 → Aprovar corrida {n} acima do teto · resp.: Coordenador de Logistica · prazo: antes de pedir a corrida · conclui: robo apos a decisao
- **Regra:** motorista bloqueado (CRITICAL), sem confirmacao ou que nao sai no tempo → Trocar motorista da corrida {n} (motivo padrao) · resp.: Coordenador de Logistica (gerente) · prazo: so a partir de 15 min do aceite e antes da coleta · conclui: manual pelo botao que chama a funcao trocar_motorista
- **Regra:** pedido.cancelado ou pedido de cancelamento → Cancelar corrida {n} com motivo e taxa avisada · resp.: Analista de Logistica · prazo: ate 5 min apos o pedido (a conferir) · conclui: por_evento corrida.status cancelada
- **Regra:** motorista aceito em coleta XBZ → Cadastrar o motorista como portador no portal da XBZ · resp.: Comprador da OC (Supply) · prazo: antes da chegada do motorista · conclui: manual
- **Rotina/departamento:** Logistica: risco e validacao de motorista, trocar motorista, taxa de urgencia, cancelamento de corrida
- **Substitui no Bitrix:** BizProcs 4492 Trocar Motorista, 4494 Cancelar Pedido, 4496 Taxa de Urgencia; 16 etapas com robo dos funis 730 e 876 (1304, 1306, 1308, 1636, 1322, 1426, 1328, 1654, 1656, 1590, 1660, 1662); robos 1034/1036/1030 (motorista terceirizado)
- **Depende de:** 100 (B4-01), 118 (B4-19), 24 (A-24), 26 (A-26), 27 (A-27)
- **Pronto quando:** Motorista de 1a corrida gera a aprovacao com a urgencia pela espera; corrida de R$ 200 espera aprovacao; trocar motorista antes de 15 min e recusado; cancelar sem motivo e recusado; coleta XBZ cria a tarefa do portador para o comprador.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:421; sistemas-lote-4.json:20-47,95-115; rotinas-jornada-2.json:165-190; rotinas-jornada-1.json:604-648; rotinas-decisoes.json:815-832; rotinas-n8n.json:910-935

### 120. Transformar os alertas do vigia da corrida, o comprovante faltante e o saldo baixo em tarefas  `B4-21`

**Sistema:** Lalamove V2 · **Tipo:** robo · **Estado:** a construir

O vigia do Lalamove V2 (verificacao a cada 2 min e escala a cada 5 min) ja gera alertas, mas ninguem recebe tarefa. Passa a gerar: motorista sem confirmacao, parado, fora de rota, atraso, reclamacao ou avaria viram tarefa a Logistica, com escala ao coordenador se ninguem reconhecer; corrida ativa sem status ha muito tempo (a Lalamove desliga o aviso apos 10 falhas em 24 h) tambem. Entrega sem comprovante (POD faltante ou com falha) impede fechar a corrida. Saldo abaixo do minimo abre o pedido de recarga de B4-18. A antiga etapa 'Pendencias (Fora Rota, Parado, Risco Atraso)' vira cor no cartao, nao coluna.

- **Quadro:** Corridas — A caminho (doing) → Coletado (doing) → Entregue (concluida, com foto) (done)
- **Regra:** alerta da corrida (sem confirmacao, parado, desvio, atraso, incidente) nao reconhecido → Tratar alerta da corrida {n}: {tipo} · resp.: fila Logistica (Analista); escala ao Coordenador de Logistica · prazo: reconhecer em 5 min · conclui: por_evento do alerta resolvido, ou manual com resultado
- **Regra:** corrida com POD obrigatorio sem comprovante ou com falha → Obter comprovante de entrega da corrida {n} · resp.: Analista de Logistica · prazo: antes de fechar a corrida · conclui: manual, com anexo obrigatorio
- **Regra:** saldo da carteira abaixo do minimo (aviso da Lalamove) → Pedir recarga da conta Lalamove (abre a tarefa de B4-18) · resp.: Coordenador de Logistica · prazo: mesmo dia util (proposta) · conclui: por_evento pagamento.efetuado
- **Rotina/departamento:** Logistica: monitoramento da corrida (motorista parado, desvio, atraso, incidentes), POP/POD, saldo da conta pre-paga
- **Substitui no Bitrix:** etapa 'Pendencias (Fora Rota, Parado, Risco Atraso)', etapa 'Pedido Entregue' e etapa 'Solicitacoes|Pagamento' do funil 730 (SPA 1690)
- **Depende de:** 117 (B4-18), 118 (B4-19), 20 (A-20), 25 (A-25), 30 (A-30)
- **Pronto quando:** Um alerta de motorista parado de teste cria a tarefa e escala ao coordenador apos 5 min sem reconhecimento; fechar corrida sem POD e recusado; saldo abaixo do minimo cria o pedido de recarga.
- **Evidência:** sistemas-lote-4.json:116-151,165-200; rotinas-kanban-automacao.json:161-171; rotinas-jornada-1.json:1096-1119,1186-1208; PROCESSOS-BITRIX24-POR-SISTEMA.md:421


---

## Bloco B5 — Dinheiro e fiscal: Promo Finance V2 e Tributus

_Trazer contas a pagar (com a aprovacao acima da alcada, hoje 1270/1272), credito, faturamento/NF, boleto/PIX, contas a receber e cobranca, conciliacao e controladoria do Bitrix para os quadros 'Contas a Pagar', 'Contas a Receber', 'Faturamento' (e conciliacao/controladoria) do Finance, com as regras de pagamento por alcada, credito, sinal, NF como portao, cobranca D-1/D0/atraso e os avisos fixos da semana. Tributus entra com as rotinas fiscais recorrentes. Finance ~13, Tributus ~2._

### 121. Montar o quadro Contas a Pagar do Finance com uma coluna por passo  `B5-01`

**Sistema:** Promo Finance V2 · **Tipo:** kanban · **Estado:** a construir

Cria no Finance o quadro 'Contas a Pagar', que substitui as SPAs Contas a Pagar | Diario 1136/104 e Gestao Contas a Pagar 1946. No Bitrix o funil 104 repete etapas (uma de andamento e outra final, ex.: 'Arquivar Comprovante' aparece duas vezes); aqui cada passo vira uma coluna so, e o 'final' vira o status concluida. Toda conta a pagar que o Finance abre (conta_pagar.criada / conta_pagar.liberada, cartao RB-024) aparece como cartao. Efeito: o Financeiro ve numa tela so o que tem a pagar, o que espera aprovacao e o que esta travado, sem abrir o Bitrix.

- **Quadro:** Contas a Pagar — Futuras / aguardando gatilho (backlog) → Pedidos de pagamento (backlog) → Aguardando aprovacao (aguardando) → Pagar (em_andamento) → Bloqueado: motivo (aguardando) → Pago (concluida) → Cancelado (motivo de lista fechada) (cancelada)
- **Regra:** conta_pagar.criada (Finance) → Cartao 'Conta a pagar {fornecedor} - vencimento {data}' em 'Pedidos de pagamento' (ou em 'Futuras' quando a parcela ainda espera o gatilho) · resp.: fila Contas a Pagar · prazo: vencimento da parcela (prazo_campo do evento) · conclui: por_evento pagamento.efetuado
- **Regra:** conta_pagar.liberada (Finance) → Levar o cartao de 'Futuras' para 'Pedidos de pagamento' · resp.: robo do quadro · prazo: imediato · conclui: robo (mover tarefa existente)
- **Rotina/departamento:** Financeiro - Contas a Pagar: fila diaria de pagamentos (urgente / diario)
- **Substitui no Bitrix:** SPA Contas a Pagar | Diario 1136 funil 104 (Solicitacao Urgente/Diario -> Validar PIX -> Autorizados -> Automatico/Manual -> Nao Realizado -> Realizado -> Enviar Comprovante -> Arquivar Comprovante [2x] / Pendencias); SPA Gestao Contas a Pagar 1946; robo 3066 (OC 2216 cria a solicitacao)
- **Depende de:** 2 (A-02), 3 (A-03), 4 (A-04), 5 (A-05), 13 (A-13), 22 (A-22)
- **Pronto quando:** No Finance o time Financeiro abre o quadro 'Contas a Pagar' com as 7 colunas acima, sem coluna repetida; um conta_pagar.criada de teste cria o cartao em 'Pedidos de pagamento' (ou 'Futuras') e o conta_pagar.liberada o leva para 'Pedidos de pagamento'; cancelar pede motivo de lista.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:429,442,448-456,470,599; anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:687,1083; contratos/registro.json:106-124; motor-promo-tarefas.md:157-158; rotinas-kanban-automacao.json:173-183; rotinas-jornada-2.json:28-55; rotinas-departamentos.json:71

### 122. Ligar as regras 1a, 1b e 24 de pagamento com alcada por valor e fechamento pelo comprovante  `B5-02`

**Sistema:** Promo Finance V2 · **Tipo:** aprovacao · **Estado:** parcial

Quando o Supply pede um pagamento (pagamento.solicitado), nasce 'Pagar fornecedor {f} - OC {n}, parcela {k}': ate R$ 5.000 para o analista financeiro, acima so para a coordenacao financeira (DD-43, que revoga o teto de R$ 3.000 dos robos 1270/1272). Quem tem alcada aprova e paga num movimento ao levar o cartao para 'Pagar'; quem nao tem so leva ate 'Aguardando aprovacao'; quem pediu nunca aprova; a alcada olha a soma do dia do mesmo fornecedor. O saldo do fabricado so vira tarefa depois da triagem aprovada (triagem.ok, DD-48) e fica retido com ocorrencia aberta (RN-34). A tarefa fecha sozinha com pagamento.efetuado + comprovante, que tambem atualiza a OC no Supply (no lugar do robo 1280).

- **Quadro:** Contas a Pagar — Pedidos de pagamento (backlog) → Aguardando aprovacao (aguardando) → Pagar (em_andamento) → Bloqueado: motivo (aguardando) → Pago (concluida)
- **Regra:** pagamento.solicitado com valor <= 5000 (regra 1a) → Pagar fornecedor {fornecedor} - OC {n}, parcela {k} · resp.: papel analista financeiro · prazo: aprovacao 2 h uteis (RN-16); pagamento no vencimento (prazo_campo) · conclui: por_evento pagamento.efetuado com comprovante (chave de negocio {oc}:{k} NAO VERIFICADA: os dois eventos precisam trazer oc e parcela)
- **Regra:** pagamento.solicitado com valor > 5000 (regra 1b) → Pagar fornecedor {fornecedor} - OC {n}, parcela {k} · resp.: papel coordenacao financeira · prazo: aprovacao 2 h uteis (RN-16); pagamento no vencimento · conclui: por_evento pagamento.efetuado
- **Regra:** triagem.ok de item fabricado (regra 24, duas regras pela mesma alcada) → Pagar saldo do fabricado - OC {n} (DD-48); com OCF aberta o cartao nasce em 'Bloqueado: motivo' (RN-34) · resp.: analista financeiro ate R$ 5.000 / coordenacao financeira acima · prazo: vencimento do saldo · conclui: por_evento pagamento.efetuado
- **Regra:** cartao entra em 'Aguardando aprovacao' ou soma do dia do fornecedor passa de R$ 5.000 → Aprovar pagamento pela alcada (aprovar / recusar com motivo; recusa avisa quem pediu) · resp.: papel coordenacao financeira (nunca quem pediu) · prazo: 2 h uteis (RN-16) · conclui: robo: decisao registrada retoma o robo e move para 'Pagar' ou 'Bloqueado: motivo'
- **Rotina/departamento:** Financeiro - Contas a Pagar: autorizar e pagar fornecedor pedido pelo Supply (sinal, parcelas, saldo do fabricado)
- **Substitui no Bitrix:** robos do funil 104 da SPA 1136: 1270/1272 (aprovacao 'Pagamento Autorizado/Recusado' acima de R$ 3.000 pelo coordenador de Tecnologia e Processos; teto e aprovador revogados pela DD-43); 1274 (sem acao na tela de 06/12); 1276 (PIX automatico pela URL de teste -> funcao pagar_pix do Finance); 1280 (pagamento realizado atualiza a OC 2216 -> pagamento.efetuado ao Supply); 1746 (envia o comprovante ao fornecedor; junto com o 3096 da 2216 o comprovante saia duas vezes -> um envio so); n8n #3 '[1] Financeiro - recebe ordem', #1 conferencia do pedido, #8 gerador de comprovante
- **Depende de:** 121 (B5-01), 8 (A-08), 17 (A-17), 19 (A-19), 26 (A-26), 27 (A-27)
- **Pronto quando:** Em ensaio: pagamento.solicitado de R$ 4.000 cria a tarefa para o analista financeiro e um de R$ 6.000 para a coordenacao financeira, os dois com aprovacao em 2 h uteis; duas OCs do mesmo fornecedor no mesmo dia que somam mais de R$ 5.000 vao a coordenacao; quem pediu nao consegue aprovar; triagem.ok de fabricado com OCF aberta cria o cartao em 'Bloqueado: motivo'; pagamento.efetuado conclui a tarefa certa e a OC muda no Supply.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:466-472,477,480-484,620; sql/promo_tarefas_modelo.sql:324-348,849-890; edge/testes/modelo.test.ts:67-79; contratos/registro.json:226-245,429-439; rotinas-kanban-automacao.json:426,449; rotinas-decisoes.json:76-121; rotinas-jornada-1.json:550-580; rotinas-n8n.json:9-32

### 123. Travar o PIX na chave validada e criar a tarefa de troca de chave com anexo obrigatorio  `B5-03`

**Sistema:** Promo Finance V2 · **Tipo:** robo · **Estado:** a construir

Liga ao quadro as travas que no Bitrix eram o robo 2028 e o BizProc 4764/4766. Levar o cartao para 'Pagar' so dispara o PIX se ha aprovacao e a chave e a cadastrada e validada com titular = CNPJ; senao o cartao volta para 'Bloqueado: motivo' e nasce a tarefa de desbloqueio (a trava fica na funcao pagar_pix do Finance, nao na regra). Quando o Singu bloqueia uma chave trocada, nasce 'Validar troca de chave PIX', com 24 h de espera e videochamada gravada; a pergunta 'a chave PIX e a mesma?' so fecha com o print anexado. Pagamento que falha fica 'nao realizado' com motivo de lista e so se tenta de novo depois de checar duplicidade. Efeito: acaba o defeito do n8n 'PIX - Validacao', que validava todas as chaves de uma vez.

- **Quadro:** Contas a Pagar — Pagar (em_andamento) → Bloqueado: motivo (aguardando)
- **Regra:** fornecedor.chave_pix.bloqueada (Singu) → Validar troca de chave PIX - {fornecedor} (inclui 'Validar chave por videochamada' da fila de regras 32-41) · resp.: fila Contas a Pagar (quem faz a videochamada, Financeiro ou Compras, depende da DEC-19, ver B5-05) · prazo: nao antes de 24 h da troca; prazo em horas uteis NAO VERIFICADO · conclui: por_evento fornecedor.chave_pix.validada
- **Regra:** cartao entra em 'Pagar' sem aprovacao, com chave nao validada ou titular diferente do CNPJ → Desbloquear pagamento - {motivo} (o robo devolve o cartao para 'Bloqueado: motivo') · resp.: papel analista financeiro · prazo: NAO DEFINIDO na doc · conclui: robo: fecha quando a trava libera
- **Regra:** chave diferente da ultima paga → Confirmar se a chave PIX e a mesma (print obrigatorio) · resp.: papel analista financeiro · prazo: antes do pagamento · conclui: manual, so com anexo
- **Regra:** funcao pagar_pix devolve falha → Tratar pagamento nao realizado - OC {n}, parcela {k} (motivo de lista; checar duplicidade antes de nova tentativa) · resp.: papel analista financeiro · prazo: NAO DEFINIDO na doc · conclui: manual com motivo
- **Rotina/departamento:** Financeiro - Contas a Pagar: validacao e troca de chave PIX do fornecedor (com Compras)
- **Substitui no Bitrix:** robo 2028 (manda ao n8n 'pix-validar' so depois da aprovacao, senao volta a etapa anterior) -> trava de pagar_pix; BizProc 4764/4766 ('a chave PIX e a mesma?' com print obrigatorio) -> anexo obrigatorio; etapas '⚠ Automacao | Validar | PIX' e 'Nao Realizado' da 1136/104; n8n #219 'PIX - Validacao'
- **Depende de:** 122 (B5-02), 6 (A-06), 19 (A-19), 20 (A-20), 22 (A-22), 25 (A-25)
- **Pronto quando:** Cartao sem aprovacao arrastado para 'Pagar' volta para 'Bloqueado: motivo' e o PIX nao sai; fornecedor.chave_pix.bloqueada cria a tarefa na fila Contas a Pagar, que nao conclui sem a gravacao/print anexado e so fecha com fornecedor.chave_pix.validada; validar uma chave nao muda as outras.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:454,469,481-482,488; anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:731; contratos/registro.json:127-145; rotinas-jornada-2.json:57-77; rotinas-decisoes.json:122-142; rotinas-departamentos.json:73; rotinas-kanban-automacao.json:347; rotinas-n8n.json:33-54

### 124. Trazer comissao, frete, TI, folha, vale e pequenas despesas para o quadro Contas a Pagar  `B5-04`

**Sistema:** Promo Finance V2 · **Tipo:** regra · **Estado:** a construir

Todo pagamento que hoje vive em SPA separada passa a entrar como cartao em 'Contas a Pagar', com as mesmas travas e a mesma alcada do fornecedor: comissao apurada pelo Champions (P44), frete conferido pela Logistica (P41), compras de TI, folha e acerto com gravadoras, vale do dia 15 e pequenas despesas/perda interna. A auditoria antes de pagar vira checklist do cartao. Efeito: uma fila unica de saidas de dinheiro, auditavel, no lugar de Pagamentos | Log 1226, Pagamentos de TI 1280 e do pedido de pagamento do DP 2068.

- **Quadro:** Contas a Pagar — Pedidos de pagamento (backlog) → Aguardando aprovacao (aguardando) → Pagar (em_andamento) → Pago (concluida)
- **Regra:** comissao.apurada (Champions; evento ainda fora do registro) → Pagar comissao - {periodo} (P44) · resp.: alcada: analista financeiro / coordenacao financeira · prazo: data de pagamento da comissao (NAO DEFINIDA na doc) · conclui: por_evento pagamento.efetuado
- **Regra:** pagamento.solicitado tipo frete (Loggi, CT-e igual a cotacao) → Pagar frete - CT-e {n} (P41; frete, corrida, bonus ou reembolso) · resp.: alcada: analista financeiro / coordenacao financeira (alcada para frete NAO VERIFICADA) · prazo: vencimento do CT-e · conclui: por_evento pagamento.efetuado
- **Regra:** pedido de pagamento do DP (folha, remessa CNAB) → Liberar folha / remessa de {mes} (conferir holerites e guias do contador; acerto mensal com cada gravadora antes de pagar) · resp.: papel coordenacao financeira · prazo: data da folha · conclui: por_evento pagamento.efetuado
- **Regra:** agenda dia 15 com vales validados no DP (pedido dia 14 08:00) → Pagar vales de {mes} · resp.: papel coordenacao financeira · prazo: dia 15 · conclui: por_evento pagamento.efetuado
- **Regra:** pedido de pagamento de TI → Pagar fornecedor de TI - {pedido} · resp.: alcada: analista financeiro / coordenacao financeira · prazo: vencimento · conclui: por_evento pagamento.efetuado
- **Regra:** despesa pequena ou perda interna registrada → Aprovar despesa/perda {n} (ate o teto sem aprovacao so registra; acima o diretor aprova; perda ate R$ 500 o coordenador de logistica) · resp.: papel diretor / coordenador de logistica · prazo: NAO DEFINIDO na doc · conclui: robo: decisao registrada
- **Regra:** todo cartao que entra em 'Pagar' → Checklist 'Auditorias antes de pagar' (frete; gravacao terceirizada feita, paga, valor combinado; folha; despesas fixas; vales; duplicidade; urgentes) · resp.: fila Contas a Pagar · prazo: antes do pagamento · conclui: manual: checklist completo libera a coluna
- **Rotina/departamento:** Financeiro - Contas a Pagar: comissao, frete a pagar (P41), folha e acerto com gravadoras, vale, despesas pequenas e perda interna, auditorias antes de pagar
- **Substitui no Bitrix:** SPA Pagamentos | Log 1226; SPA Pagamentos de TI 1280; pedido de pagamento do DP 2068 (DIV-E04) e Folha e Vales 1798 (cartao em Contas a Pagar dia 15 08:00); campanhas de comissao sem robo
- **Depende de:** 122 (B5-02), 6 (A-06), 16 (A-16), 25 (A-25), 28 (A-28), 32 (A-32)
- **Pronto quando:** Um frete, uma comissao, uma folha e um vale de teste aparecem no quadro Contas a Pagar com o tipo certo, passam pela mesma alcada e so vao a 'Pago' com comprovante; o checklist de auditoria aparece no cartao e impede a ida a 'Pagar' enquanto aberto.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:381,439,500,540; rotinas-jornada-2.json:577-597,661-679; rotinas-departamentos.json:72,75,76; rotinas-decisoes.json:161-202,833-850; rotinas-kanban-automacao.json:173-174,347; sistemas-lote-1.json:193-206

### 125. Levar ao dono as decisoes que travam o desenho financeiro  `B5-05`

**Sistema:** Promo Finance V2 · **Tipo:** governanca · **Estado:** decisão pendente do dono

Algumas pecas nao podem ser montadas sem uma palavra do dono, porque a doc se contradiz ou nao decide. Esta etapa entrega uma ficha de decisao por ponto e so libera a montagem quando respondida: (1) Creditos | Fornecedores 1752: o cap. 08 manda ao Finance (credito com fornecedor abatido na proxima ordem), o anexo diz 'Supply hoje / Finance (RN-34)'; a secao 4.2 recomenda Finance, falta confirmar; (2) fatura mensal da RD Bones (DD-49 pendente); (3) quem faz a videochamada da troca de chave PIX (DEC-19 recomenda Compras); (4) tolerancia de conciliacao R$ 1,00 (n8n) x R$ 0,50 (Finance); (5) Juridico 1782 nao tem sistema destino: registrar como 'sem destino'.

- **Regra:** abertura do bloco B5 → Decidir destino e regra de {ponto} (1752, RD Bones, videochamada, tolerancia, 1782) · resp.: direcao (dono), com a coordenacao financeira · prazo: NAO DEFINIDO · conclui: manual com decisao registrada
- **Regra:** se 1752 confirmado no Finance: credito com fornecedor registrado → Abater credito do fornecedor na proxima conta a pagar · resp.: fila Contas a Pagar · prazo: no proximo pagamento ao fornecedor · conclui: por_evento pagamento.efetuado
- **Regra:** se DD-49 aprovada: fornecedor marcado 'faturamento mensal' no Singu → Conferir fatura mensal x pedidos x triagem e pagar · resp.: fila Contas a Pagar · prazo: mensal · conclui: por_evento pagamento.efetuado
- **Rotina/departamento:** Direcao + Financeiro: decisoes pendentes de credito com fornecedor, fatura mensal, videochamada e tolerancia de conciliacao
- **Substitui no Bitrix:** SPA Creditos | Fornecedores 1752 (dono divergente); SPA Juridico 1782 (sem destino); fatura RD Bones (sem SPA)
- **Pronto quando:** Os 5 pontos tem decisao escrita do dono, com data, anexada ao plano; 1752 tem quadro e regra definidos no sistema escolhido; 1782 aparece na lista oficial de SPAs sem destino.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:430,438,541,609; rotinas-decisoes.json:143-160; rotinas-jornada-2.json:57-60,542-559; rotinas-kanban-automacao.json:497

### 126. Gerar contas recorrentes, impostos a vencer e o aviso de segunda 07h  `B5-06`

**Sistema:** Promo Finance V2 · **Tipo:** rotina · **Estado:** a construir

Traz Contas a Pagar | Futuro 1878 (debito criado -> boleto emitido -> aguardando pagamento -> aguardando vencimento -> paga parcial -> quitada; padrao normal, recorrente ou aleatorio) e o funil 1878/920 Impostos a Vencer para tarefas recorrentes no quadro 'Contas a Pagar'. A conta recorrente nasce em 'Futuras' antes do vencimento; toda segunda as 07h sai a lista de contas a pagar e a receber da semana (DD-42), entregue pelo Zapp; nos dias 01, 10 e 20 o levantamento de contas a pagar. Efeito: nenhum vencimento, inclusive de imposto, fica sem dono.

- **Quadro:** Contas a Pagar — Futuras / aguardando gatilho (backlog) → Pedidos de pagamento (backlog) → Pago (concluida)
- **Regra:** agenda toda segunda 07h (#45) → Contas a pagar da semana (lista a pagar e a receber; aviso.financeiro.contas_da_semana pelo Zapp) · resp.: papel coordenacao financeira · prazo: segunda ate o fim do expediente · conclui: manual
- **Regra:** robo gerar-contas-recorrentes (cron) → Pagar {conta recorrente} - vencimento {data} (cartao em 'Futuras') · resp.: fila Contas a Pagar · prazo: vencimento · conclui: por_evento pagamento.efetuado
- **Regra:** robo marcar-contas-vencidas / vencimento proximo → Boleto a pagar vencendo - {conta} · resp.: fila Contas a Pagar · prazo: no dia do vencimento · conclui: por_evento pagamento.efetuado
- **Regra:** guia de imposto lancada (inclui DARF do Tributus, B5-14) → Pagar imposto {guia} - vencimento {data} · resp.: fila Contas a Pagar · prazo: vencimento da guia · conclui: por_evento pagamento.efetuado
- **Regra:** agenda dias 01, 10 e 20 → Levantar contas a pagar do periodo · resp.: papel analista financeiro · prazo: no dia · conclui: manual
- **Rotina/departamento:** Financeiro - Contas a Pagar: contas recorrentes e vencimentos; calendario do Financeiro (segunda, dias 01/10/20)
- **Substitui no Bitrix:** SPA Contas a Pagar | Futuro 1878 (3 funis, 3 cartoes): funil 1374 Contas a Pagar Futuras (Futuras -> Agendadas -> Pag. Parcial -> Quitadas -> Pendencias), funil 918 Boletos a Vencer (Caixa de Entrada | Analise -> Pagamento | Validade -> Pagamento | Nao Validado -> Pendencias) e funil 920 Impostos a Vencer (so etapas-modelo, vazio); n8n #270 'Sync Contas a Pagar' (planilha com meses fixos) e #211 recebimentos semanais (desligado)
- **Depende de:** 121 (B5-01), 23 (A-23), 29 (A-29), 32 (A-32)
- **Pronto quando:** Na segunda as 07h a coordenacao financeira tem a tarefa 'Contas a pagar da semana' e a lista chega pelo Zapp; uma conta recorrente de teste gera o cartao do mes seguinte em 'Futuras' sem duplicar; um imposto a vencer aparece com prazo na data da guia.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:429,594; sistemas-lote-1.json:132-161; rotinas-departamentos.json:69,74; rotinas-decisoes.json:203-217; rotinas-n8n.json:95-115,237-252; rotinas-jornada-2.json:28-55

### 127. Montar o quadro Contas a Receber e a tarefa Analisar credito de 2 h uteis  `B5-07`

**Sistema:** Promo Finance V2 · **Tipo:** kanban · **Estado:** parcial

Cria o quadro 'Contas a Receber' e liga a regra 9: quando o Champions pede credito (credito.solicitado), nasce 'Analisar credito - {cliente}' para o analista de credito com 2 h uteis (RN-16). As etapas da SPA Analise | Cadastro 2006/1270 (Solicitacao -> Receita -> Escavador -> Consulta Financeira -> Aprovado/Reprovado) viram checklist da tarefa, e a decisao (credito.decidido) move o cartao. Regras RN-07..RN-10: cliente novo paga 50% de sinal; cliente ativo dentro do limite e com consulta de ate 90 dias libera sozinho; acima do limite ou consulta com mais de 90 dias reconsulta; boleto vencido ha 15 dias ou restricao so antecipado. Passou das 2 h: avisa Financeiro e vendedor e vai ao substituto.

- **Quadro:** Contas a Receber — Analisar credito (a_fazer) → Cobrar sinal (a_fazer) → Aguardando pagamento (aguardando) → Inadimplente (aguardando) → Recebido (concluida) → Cancelado (motivo de lista fechada) (cancelada)
- **Regra:** credito.solicitado (Champions; evento fora do registro do motor) → Analisar credito - {cliente} (checklist: Receita, Escavador, consulta financeira; sistema sugere, analista confirma limite e parcelas) · resp.: papel analista de credito · prazo: 2 h uteis (RN-16) · conclui: no_dono (decisao na tela /clientes/analise-credito publica credito.decidido)
- **Regra:** cliente ativo acima do limite ou consulta com mais de 90 dias → Reconsultar credito e redefinir limite - {cliente} · resp.: papel analista de credito · prazo: 2 h uteis · conclui: no_dono
- **Regra:** pedido de prazo fora da regra → Aprovar prazo fora da regra - {cliente} · resp.: papel coordenacao financeira (ou coordenador comercial) · prazo: 2 h uteis · conclui: robo: decisao registrada
- **Regra:** tarefa 'Analisar credito' passou de 2 h uteis → Escalar: avisar Financeiro e vendedor da carteira e passar ao substituto · resp.: robo de escalonamento · prazo: no estouro · conclui: robo
- **Rotina/departamento:** Financeiro - Contas a Receber (credito): analise de credito da 1a venda e reconsulta a cada 90 dias
- **Substitui no Bitrix:** SPA Analise | Cadastro 2006 funil 1270 (Solicitacao -> Validacao Dados Receita -> Consulta Escavador -> Consulta Financeira -> Credito Aprovado [S] / Credito Reprovado [F]; SPA vazia). O cartao e aberto pelo robo 1688 'Analise Cadastral | 1a Venda' do Negocio funil 30. Os robos 2204/2206 so iniciam os BizProc 3188/3190, que ja foram apagados; a decisao hoje fica nos BizProc manuais 4596/4598. n8n #163 Escavador (so grava os processos no cartao) e #22 Aprovacao de Pedidos - Sync
- **Depende de:** 2 (A-02), 3 (A-03), 6 (A-06), 13 (A-13), 16 (A-16), 17 (A-17), 22 (A-22), 30 (A-30)
- **Pronto quando:** credito.solicitado de teste cria 'Analisar credito - {cliente}' na coluna 'Analisar credito' com prazo de 2 h uteis para o analista de credito; a decisao na tela de analise conclui a tarefa e move o cartao; cliente com consulta de 95 dias gera a reconsulta; o estouro das 2 h avisa o vendedor e passa ao substituto.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:428,443,458,471; anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:701,730,1102; sistemas-lote-1.json:21-41; rotinas-kanban-automacao.json:185-195,434; rotinas-jornada-1.json:361-385,1624-1644; rotinas-decisoes.json:218-237; rotinas-departamentos.json:66; rotinas-n8n.json:253-275

### 128. Cobrar o sinal e registrar a aprovacao do pedido pelo Financeiro  `B5-08`

**Sistema:** Promo Finance V2 · **Tipo:** regra · **Estado:** a construir

Quando o pedido e formalizado com credito aprovado (pedido.formalizado), nasce 'Emitir boleto e cobrar o sinal' na fila Contas a Receber: emitir boleto (Asaas) ou PIX, lancar os titulos a receber conforme o modo fiscal (boleto 14 dias da entrega completa ou da saida; ate 3x so acima de R$ 5.000) e enviar pelo Zapp; a producao so comeca com o sinal pago. Junto nasce 'Aprovar pedido', que registra a aprovacao do Financeiro depois do 'APROVADO' do cliente, no lugar do Painel Financeiro e das planilhas. Substitui Boleto 1238, PIX 1242, Contas a Receber 1674 e Fatura 31.

- **Quadro:** Contas a Receber — Cobrar sinal (a_fazer) → Aguardando pagamento (aguardando) → Recebido (concluida)
- **Regra:** pedido.formalizado com credito aprovado (regra 13; evento fora do registro) → Emitir boleto e cobrar o sinal - pedido {n} (50% para cliente novo) e lancar os titulos a receber · resp.: fila Contas a Receber · prazo: 1 dia util (proposta) · conclui: por_evento titulo.pago
- **Regra:** pedido.formalizado → Aprovar pedido {n} (conferir e-mail 'APROVADO' do contato corporativo; recusa pede nova autorizacao do cliente) · resp.: papel financeiro · prazo: NAO DEFINIDO na doc · conclui: robo: decisao registrada (aprovado/recusado com motivo)
- **Regra:** titulo.pago do sinal → Mover o cartao para 'Recebido' e liberar a producao · resp.: robo do quadro · prazo: imediato · conclui: robo
- **Rotina/departamento:** Financeiro - Faturamento e Contas a Receber: aprovacao do pedido apos formalizacao, sinal e titulos a receber
- **Substitui no Bitrix:** SPA Boleto 1238 (Solicitacoes -> Validados -> Emissao -> Emitidos -> Enviar -> Validar; robo 1196 emite boleto via webhook); SPA PIX 1242; SPA Contas a Receber 1674 etapa 'Preparar' robo 1256 (URL de teste); Fatura 31; n8n #22 e #269 aprovacao de pedidos
- **Depende de:** 127 (B5-07), 14 (A-14), 16 (A-16), 22 (A-22), 26 (A-26)
- **Pronto quando:** pedido.formalizado de teste cria 'Emitir boleto e cobrar o sinal' em 'Cobrar sinal' e a tarefa 'Aprovar pedido'; titulo.pago do sinal fecha a tarefa sozinho, move o cartao para 'Recebido' e a liberacao chega a producao; sem sinal o cartao fica em 'Aguardando pagamento'.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:432-437,458,472,483; anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:689,694,697,732; sistemas-lote-1.json:42-66; rotinas-kanban-automacao.json:438; rotinas-jornada-1.json:432-445; rotinas-decisoes.json:238-254; rotinas-departamentos.json:68; rotinas-n8n.json:253-275

### 129. Cobrar boletos pela regua D-1, D0 e a cada dia de atraso  `B5-09`

**Sistema:** Promo Finance V2 · **Tipo:** robo · **Estado:** parcial

Cada boleto gera aviso ao cliente e ao vendedor da carteira 1 dia antes, no dia e a cada dia de atraso (DD-42), e a tarefa 'Cobrar boleto {n} - {cliente}' na fila Contas a Receber, que fecha sozinha quando o titulo e pago. O cartao anda pelas faixas de vencimento (vence na semana -> hoje -> vencido 1/3/7/30/60) e vai a 'Inadimplente' com cobranca humana e bloqueio de novo credito (vencido ha 15 dias, RN-09). Os avisos do Asaas e do Banco Inter passam a baixar o titulo com trava de duplicidade. Substitui a regua Asaas 2268 e o funil Status Pagamento da 1238, onde nenhum robo movia por data.

- **Quadro:** Contas a Receber — Aguardando pagamento (aguardando) → Inadimplente (aguardando) → Recebido (concluida)
- **Regra:** aviso.financeiro.boleto (regra 31; evento fora do registro) → Cobrar boleto {n} - {cliente} (aviso ao cliente e ao vendedor pelo Zapp) · resp.: fila Contas a Receber + vendedor da carteira (Singu) · prazo: 1 dia antes, no dia e a cada dia de atraso (DD-42) · conclui: por_evento titulo.pago
- **Regra:** boleto vencido ha 15 dias → Cobranca humana do inadimplente - {cliente} (bloqueia nova venda a prazo; acordo suspende) · resp.: fila Contas a Receber (alerta a coordenacao financeira) · prazo: faixas 1/3/7/30/60 dias · conclui: por_evento titulo.pago ou manual com acordo registrado
- **Regra:** cobranca esgotada → Decidir negativacao/protesto - {cliente} · resp.: direcao (dono) · prazo: NAO DEFINIDO · conclui: manual com decisao registrada
- **Regra:** aviso do Asaas ou Banco Inter que nao casa com o banco → Conferir aviso do banco - {titulo} · resp.: fila Contas a Receber · prazo: NAO DEFINIDO · conclui: manual
- **Rotina/departamento:** Financeiro - Contas a Receber (cobranca): regua de atrasados, inadimplencia, avisos Asaas e Banco Inter
- **Substitui no Bitrix:** regua Asaas 2268; SPA Boleto 1238 funil 1452 Status Pagamento (Aguardando -> Vence na semana -> Vence hoje -> Pago -> Vencido 1/3/7 -> Inadimplente); n8n #84, #268 (planilha ReceberBD), #209 (desligado), #291 webhook Asaas (responde APPROVED a tudo), #292 Inter
- **Depende de:** 127 (B5-07), 10 (A-10), 16 (A-16), 22 (A-22), 23 (A-23), 30 (A-30)
- **Pronto quando:** Boleto de teste vencendo amanha gera aviso ao cliente e ao vendedor e a tarefa 'Cobrar boleto', repetidos no dia e a cada dia de atraso sem duplicar a tarefa; titulo.pago fecha a tarefa e move o cartao para 'Recebido'; com 15 dias de atraso o cartao vai a 'Inadimplente' e o Champions recebe o bloqueio de credito.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:431,475; sistemas-lote-1.json:86-105; rotinas-kanban-automacao.json:456; rotinas-jornada-2.json:522-541; rotinas-jornada-1.json:1158-1186; rotinas-decisoes.json:255-271; rotinas-n8n.json:216-236,276-291

### 130. Montar o quadro Faturamento com a NF como portao de saida  `B5-10`

**Sistema:** Promo Finance V2 · **Tipo:** kanban · **Estado:** a construir

Cria o quadro 'Faturamento' e liga a regra 28: quando o Estoki avisa que o pedido esta completo (pedido.completo), nasce 'Faturar e emitir NF - pedido {n}', que so fecha quando a SEFAZ autoriza (nf.autorizada); sem ela Estoki e Loggi nao despacham. A validacao (pedido conferido; natureza/CFOP por empresa x UF x modo fiscal; emissora e token certos; valor do pedido formalizado; cadastro do Singu; uma NF por pedido:remessa) que falha manda o cartao para 'Pendencia de validacao' com tarefa. O modo fiscal segue a DEC-04: o vendedor escolhe em todo pedido, obrigatorio, e depois de formalizado so o Financeiro muda; emissao em 1 clique ate a homologacao. Faturamento parcial so com aprovacao (DD-63).

- **Quadro:** Faturamento — Faturar (a_fazer) → Pendencia de validacao (aguardando) → Emitindo NF (em_andamento) → NF emitida (concluida) → Cancelada (motivo de lista fechada) (cancelada)
- **Regra:** pedido.completo (Estoki; regra 28; evento fora do registro) → Faturar e emitir NF - pedido {n} (venda ou simples remessa, conta Bling da empresa emissora) · resp.: fila Faturamento · prazo: mesmo dia util (proposta); alerta as 20 h · conclui: por_evento nf.autorizada
- **Regra:** trava de validacao falha → Corrigir pendencia de validacao - pedido {n} (NCM, cadastro, natureza, emissora) · resp.: fila Faturamento · prazo: mesmo dia util (proposta) · conclui: robo: fecha quando a validacao passa
- **Regra:** pedido marcado 'faturar parcial' → Aprovar faturamento/expedicao parcial - pedido {n} · resp.: papel Gestao Administrativa · prazo: NAO DEFINIDO na doc · conclui: robo: decisao registrada
- **Regra:** pedido sem modo fiscal → (trava) pedido nao chega ao Faturamento sem modo fiscal escolhido pelo vendedor · resp.: funcao do Champions/Finance · prazo: na formalizacao · conclui: robo
- **Rotina/departamento:** Financeiro - Faturamento: emissao de NF, modo fiscal (DEC-04) e faturamento parcial
- **Substitui no Bitrix:** NF | Faturamento 1474 (Solicitacoes -> Validacao -> Emissao Automatica/Manual -> Emitida -> ...); Simples Remessa 1470; 1790 (6 funis de NF por empresa); robos 1202 (NF de venda em URL de teste), 1242 (simples remessa); 4760 natureza da operacao (vale DEC-04, nao copiar o conflito RN-18 x plano-D16); 4750 frete = valor / 4 (NF de transporte), vira funcao; n8n #198, #199, #203, #137
- **Depende de:** 2 (A-02), 3 (A-03), 13 (A-13), 15 (A-15), 22 (A-22), 25 (A-25), 26 (A-26)
- **Pronto quando:** pedido.completo de teste cria a tarefa em 'Faturar'; uma NF sem NCM vai a 'Pendencia de validacao' com tarefa; a tarefa so conclui com nf.autorizada e Estoki/Loggi recusam despachar antes disso; pedido sem modo fiscal nao chega ao quadro.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:434,444,460,473,483,485-486,595,619; anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:717,732,1098; contratos/registro.json:170-179; sistemas-lote-1.json:67-85; rotinas-kanban-automacao.json:197-207,453; rotinas-jornada-2.json:414-439; rotinas-jornada-1.json:889-909,1052-1073; rotinas-decisoes.json:304-323,342-357; rotinas-n8n.json:116-159

### 131. Enviar NF de venda e boleto, reemitir, cancelar e cobrar o entregue sem faturamento  `B5-11`

**Sistema:** Promo Finance V2 · **Tipo:** regra · **Estado:** a construir

Depois da entrega (pedido.entregue), nasce 'Enviar NF de venda e boleto' na fila Faturamento (no modo remessa + venda: NF de venda ate 3 dias depois da entrega; boleto de 14 dias contado da entrega completa). Reemissao e cancelamento viram tarefas com motivo, sem apagar a NF cancelada, com alerta as 20 h enquanto a NF ainda pode ser cancelada (janela de 24 h). Toda semana sai o relatorio 'entregue sem faturamento' (DD-42) com uma tarefa por pendencia, e a falha ao renovar os tokens das 3 contas Bling vira tarefa em vez de so log. Efeito: acaba a venda entregue e nao faturada por meses.

- **Quadro:** Faturamento — Faturar (a_fazer) → Emitindo NF (em_andamento) → NF emitida (concluida)
- **Regra:** pedido.entregue (regra 30, parte Finance) → Enviar NF de venda e boleto - pedido {n} (Zapp e e-mail) · resp.: fila Faturamento · prazo: 1 dia util (proposta); NF de venda ate 3 dias da entrega · conclui: manual
- **Regra:** pedido de reemissao ou cancelamento → Cancelar / reemitir NF {n} - {motivo} (estorno so depois da confirmacao da SEFAZ; nada e apagado) · resp.: fila Faturamento · prazo: dentro da janela de 24 h; alerta as 20 h · conclui: manual com motivo
- **Regra:** agenda semanal (DD-42) e lista diaria de remessas sem NF de venda → Faturar entregues sem faturamento - {pedido} · resp.: fila Faturamento (copia a Controladoria e coordenacao financeira) · prazo: semanal · conclui: por_evento nf.autorizada
- **Regra:** renovacao de token Bling (agenda a cada 3 h) falha → Reautorizar conta Bling {empresa} (codigo vale 1 vez, menos de 1 min) · resp.: papel admin do Finance (dono autoriza) · prazo: mesmo dia util · conclui: manual
- **Rotina/departamento:** Financeiro - Faturamento: envio de NF e boleto, reemissao e cancelamento, relatorio semanal 'entregue sem faturamento', renovacao de tokens Bling
- **Substitui no Bitrix:** etapas 'Enviar ao Cliente', 'Validar Recebimento' e 'Cancelar' da NF | Faturamento 1474; robos 1206/1246 (aviso); n8n #201 reemissao (apaga dados), #200 cancelamento (apagava NF), #235 e #60 tokens Bling, N2-165 'NF pendente ha 3 dias'
- **Depende de:** 130 (B5-10), 23 (A-23), 29 (A-29), 32 (A-32)
- **Pronto quando:** pedido.entregue de teste cria 'Enviar NF de venda e boleto'; um cancelamento so conclui com motivo e a NF cancelada continua visivel; na data semanal aparece uma tarefa por pedido entregue sem NF; um token Bling invalido gera a tarefa de reautorizar.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:444,474; anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:732; sistemas-lote-1.json:147-161; rotinas-kanban-automacao.json:197-207,455; rotinas-jornada-2.json:504-521,560-576; rotinas-decisoes.json:272-288,324-341; rotinas-departamentos.json:70; rotinas-n8n.json:160-197

### 132. Montar o quadro Conciliacao com baixa por comprovante e auditoria de saidas  `B5-12`

**Sistema:** Promo Finance V2 · **Tipo:** kanban · **Estado:** a construir

Cria o quadro 'Conciliacao e Controladoria' no time Controladoria. Ele substitui a Conciliacao Bancaria 1432 (2 funis, de contas a pagar e a receber, com 1 cartao; as etapas ja separam auditada automatica/manual, discrepancia de valor ou de data e transacao ausente no sistema ou no extrato) e a Auditoria | Saidas 1140 (11 funis so com etapas-modelo e nenhum cartao: folha, fretes, acerto de gravacoes, fornecedores, remuneracao variavel, VT, Lalamove, Melhor Envio, INSS, FGTS e Simples). Cada extrato importado (OFX, Asaas, Sicoob) gera tarefa para as linhas sem par, ja com o motivo dessa lista de discrepancias. A baixa so acontece com comprovante e pelo id da cobranca, nunca por texto. Efeito: uma conciliacao unica no Finance, com filtro por conta bancaria e trilha de auditoria.

- **Quadro:** Conciliacao e Controladoria — A conciliar (a_fazer) → Em analise (em_andamento) → Pendencia (aguardando) → Conciliado e auditado (concluida)
- **Regra:** extrato importado com linhas sem par ou aproximadas → Conciliar extrato {conta} - {data} (classificar custo x despesa, grupo, categoria) · resp.: papel Controladoria · prazo: NAO DEFINIDO (periodicidade em aberto na doc) · conclui: manual
- **Regra:** titulo.pago / pagamento.efetuado sem par no extrato → Tratar divergencia de conciliacao - {lancamento} · resp.: papel Controladoria · prazo: NAO DEFINIDO · conclui: manual
- **Regra:** baixa manual pedida → Baixar pagamento com comprovante - {titulo} · resp.: fila Contas a Receber / Contas a Pagar · prazo: no dia · conclui: manual, so com comprovante anexado
- **Regra:** agenda recorrente por tipo de saida → Auditar saidas - {tipo} (1 a 1 contra extrato) · resp.: papel Controladoria · prazo: NAO DEFINIDO · conclui: manual com resultado
- **Rotina/departamento:** Financeiro - Controladoria: conciliacao bancaria, baixa com comprovante e auditoria de saidas
- **Substitui no Bitrix:** SPA Conciliacao Bancaria 1432 (funis 338 Contas a Pagar e 1370 Contas a Receber: Conciliacao -> Auditada Automacao -> Auditada Manual -> Discrepancia Valor -> Discrepancia Data -> Transacao Ausente Sistema -> Transacao Ausente Extratos -> Pendencias; 1 cartao, abandonada); SPA Auditoria | Saidas 1140 (11 funis so com etapas-modelo, vazia); n8n #111 / N2-92 Conciliacao Bancaria (nao grava), #49 Baixa Pagamento (sem autenticacao)
- **Depende de:** 2 (A-02), 3 (A-03), 6 (A-06), 25 (A-25), 32 (A-32), 122 (B5-02), 129 (B5-09)
- **Pronto quando:** O time Controladoria abre o quadro com as 4 colunas; um OFX de teste com 2 linhas sem par cria 2 tarefas em 'A conciliar'; a baixa manual nao conclui sem comprovante; a auditoria de saidas aparece como tarefa recorrente por tipo.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:436,438; sistemas-lote-1.json:162-177; rotinas-departamentos.json:77; rotinas-decisoes.json:289-303; rotinas-jornada-2.json:542-559; rotinas-n8n.json:77-94,198-215

### 133. Criar as rotinas de controladoria: fechamento, custo, NF de entrada, anomalias e patrimonio  `B5-13`

**Sistema:** Promo Finance V2 · **Tipo:** rotina · **Estado:** a construir

Transforma em rotinas recorrentes do quadro 'Conciliacao e Controladoria' as SPAs de controladoria do Bitrix. Todas estao vazias e so com etapas-modelo, entao nao ha processo para copiar, so o nome de cada uma. Mapeamento: Centro de Custos 1246 (9 funis: negocio, item, logistica, transportadoras, revenda, embalagens, gravacao, tecnologias, insumos) e Contabilidade 1786 viram o fechamento mensal de DRE e centro de custo; Plano de Contas 1338 vira a lista fechada de contas usada no fechamento; os funis de NF de entrada da Gestao de Notas Fiscais 1790 (matriz e filial) viram a manifestacao das NF-e de entrada (DF-e); Controle de Patrimonio 1794 vira patrimonio e suprimentos internos (RN-32); Contas Bancarias 2002 e Auditoria | Entradas 1428 (boletos, PIX e transferencias) vao para a conciliacao da B5-12. Entram tambem a investigacao de anomalias e, sem tarefa, o resumo diario de KPIs e o assistente de relatorios (Lia). Efeito: o fechamento do mes deixa de depender de planilha e o Bitrix deixa de receber anomalias.

- **Quadro:** Conciliacao e Controladoria — A conciliar (a_fazer) → Em analise (em_andamento) → Pendencia (aguardando) → Conciliado e auditado (concluida)
- **Regra:** agenda mensal (fechamento) → Fechar o mes: DRE e centro de custo por polo e departamento (lista fechada) · resp.: papel Controladoria (papel contador em leitura) · prazo: mensal · conclui: manual com resultado
- **Regra:** NF-e recebida pelo sefaz-dfe-dispatcher (a cada 15 min) → Manifestar NF de entrada {n} e vincular ao titulo · resp.: papel financeiro / fiscal · prazo: prazo legal NAO VERIFICADO · conclui: manual
- **Regra:** robo detectar-anomalias-financeiras → Investigar anomalia {tipo} (confirmada ou falso positivo) · resp.: papel Controladoria · prazo: NAO DEFINIDO · conclui: manual com resultado
- **Regra:** bem recebido (conta a pagar marcada 'e bem' + NF) → Ativar bem recebido (etiqueta QR, local, responsavel) e assinar termo de responsabilidade · resp.: quem recebe o bem; coordenador do setor assina · prazo: NAO DEFINIDO · conclui: manual
- **Regra:** agenda 30 e 7 dias antes de garantia, seguro ou assinatura; inventario anual e rotativo mensal → Renovar/conferir {item} / Fazer inventario {local} · resp.: papel Controladoria · prazo: antes do vencimento · conclui: manual
- **Regra:** suprimento interno abaixo do minimo → Pedir reposicao de {suprimento} ao Supply · resp.: papel Controladoria · prazo: NAO DEFINIDO · conclui: manual
- **Rotina/departamento:** Financeiro - Controladoria: fechamento contabil DRE/centro de custo, NF-e de entrada, anomalias, patrimonio e suprimentos internos (RN-32)
- **Substitui no Bitrix:** SPAs de controladoria, todas vazias e so com etapas-modelo: Centro de Custos 1246 (9 funis de custo), Contabilidade 1786, Plano de Contas 1338 (1 cartao, abandonada), Gestao de Notas Fiscais 1790 (funis de NF de entrada 808/810), Controle de Patrimonio 1794, Contas Bancarias 2002 e Auditoria | Entradas 1428 (as duas ultimas vao para a B5-12); edge sincronizar-anomalia-bitrix24 (a desligar); n8n #240 resumo diario, #66/#83/#84/#85 Lia
- **Depende de:** 132 (B5-12), 6 (A-06), 23 (A-23), 32 (A-32)
- **Pronto quando:** Cada SPA de controladoria listada tem rotina definida ou marca 'nao migra' conferida com a Controladoria; no 1o dia do mes nasce a tarefa de fechamento; uma NF-e de entrada de teste gera a tarefa de manifestar; uma anomalia de teste gera tarefa que so conclui com resultado.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:438,595; anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:666-677,695,707,711-712,716-718; sistemas-lote-1.json:178-192,207-251,262; rotinas-departamentos.json:78-79; rotinas-n8n.json:292-320

### 134. Agendar no Tributus a apuracao e o fechamento tributario mensal  `B5-14`

**Sistema:** Tributus (modulo do Promo Finance V2) · **Tipo:** rotina · **Estado:** a construir

Hoje o Tributus calcula os tributos mas nao gera tarefa para ninguem. Esta etapa cria o quadro 'Fiscal' e a rotina do mes: abrir a apuracao (ICMS-ST/DIFAL, PIS/COFINS, IRPJ/CSLL), revisar com o contador e fechar. Cada DARF e cada retencao gerados viram uma conta a pagar no Finance e caem na regra 'Pagar imposto' do quadro 'Contas a Pagar' (B5-06). O Fiscal nao tem regra de pagamento propria, para nao nascer cartao em dobro. A simulacao de regime fica sob demanda, sem tarefa. Efeito: o imposto do mes tem dono e prazo, cada guia vira um unico pagamento, e reabrir um mes ja fechado fica registrado com motivo.

- **Quadro:** Fiscal — Aberto (a_fazer) → Em revisao (em_andamento) → Aguardando contador (aguardando) → Fechado (concluida)
- **Regra:** agenda mensal, 1o dia util (executar-fechamento-tributario) → Apurar e fechar tributos de {mes/ano} · resp.: papel financeiro / fiscal · prazo: antes do vencimento das guias do mes (data NAO VERIFICADA) · conclui: manual com resultado: so fecha quando o fechamento do mes esta 'fechado' no Tributus
- **Regra:** fechamento enviado a revisao (status em_revisao) → Revisao do contador - {mes/ano} (cartao em 'Aguardando contador'; o contador ve o fechamento pelo link de leitura e responde ao fiscal) · resp.: papel financeiro / fiscal (o contador externo tem so acesso de leitura por link e nao opera o quadro) · prazo: NAO DEFINIDO na doc · conclui: manual: o fiscal registra o aceite do contador
- **Regra:** DARF ou retencao na fonte gerado no Tributus → Lancar guia {n} como conta a pagar (quem paga e a regra 'Pagar imposto' da B5-06) · resp.: papel financeiro / fiscal · prazo: no dia em que a guia e gerada · conclui: por_evento conta_pagar.criada da guia (a chave da guia nos dois lados NAO VERIFICADA; enquanto isso, manual)
- **Regra:** mes fechado reaberto (status reaberto) → Justificar reabertura de {mes/ano} · resp.: papel financeiro / fiscal · prazo: NAO DEFINIDO na doc · conclui: manual com motivo
- **Rotina/departamento:** Financeiro / Fiscal e contador: apuracao e fechamento mensal (DARF, retencoes)
- **Substitui no Bitrix:** nenhuma (melhoria propria); o pagamento das guias cai no funil 1878/920 Impostos a Vencer, substituido na B5-06
- **Depende de:** 3 (A-03), 6 (A-06), 13 (A-13), 32 (A-32), 126 (B5-06)
- **Pronto quando:** No 1o dia util do mes aparece 'Apurar e fechar tributos' no quadro 'Fiscal'. O cartao so vai a 'Fechado' depois de registrado o aceite do contador. Um DARF de teste gera uma unica conta a pagar e um unico cartao 'Pagar imposto' no quadro 'Contas a Pagar', e nenhum cartao de pagamento no quadro 'Fiscal'. Reabrir um mes fechado pede motivo.
- **Evidência:** sistemas-lote-1.json:14,269-302; PROCESSOS-BITRIX24-POR-SISTEMA.md:594; contratos/registro.json:106-114

### 135. Reconsultar o crédito do cliente a cada 90 dias e quando o pedido passa do limite  `B5-15`

**Sistema:** Promo Finance V2 (quadro Contas a Receber), status ao Promo Champions V2.1 · **Tipo:** regra · **Estado:** a construir

O crédito liberado vale por 90 dias e até o limite. Quando a consulta vence, ou um pedido novo passa do limite, o Financeiro recebe 'Reconsultar crédito' (Serasa e nota interna) para redefinir o limite, e o pedido espera em 'Aguardando crédito' no Champions. Cliente com restrição ou com título vencido há 15 dias ou mais só compra antecipado, e o inadimplente fica bloqueado para crédito novo. Efeito: o cliente ativo dentro do limite passa sozinho e só os casos de risco chegam a uma pessoa.

- **Quadro:** Contas a Receber (Finance) — Reconsultar crédito (todo) → Consultando (doing) → Aguardando documento do cliente (waiting) → Limite redefinido (done) → Só antecipado (cancelled)
- **Regra:** vigia diário: consulta de crédito com mais de 90 dias em cliente com pedido aberto → Reconsultar o crédito de {cliente} e redefinir o limite · resp.: cargo Analista de crédito (fila Contas a Receber) · prazo: 2 h úteis (RN-16, aprovação do Financeiro) · conclui: no_dono (gravar o novo limite fecha a tarefa)
- **Regra:** credito.solicitado com valor acima do limite ou consulta vencida → Reconsultar o crédito de {cliente} antes de liberar o pedido {n} · resp.: cargo Analista de crédito · prazo: 2 h úteis (RN-16) · conclui: por_evento credito.decidido
- **Regra:** título vencido há 15 dias ou mais, ou cliente inadimplente → Marcar {cliente} como 'só antecipado' e avisar o closer · resp.: fila Contas a Receber · prazo: 1 dia útil (proposta) · conclui: manual
- **Rotina/departamento:** Financeiro – Contas a Receber: Liberação e reconsulta de crédito do cliente
- **Substitui no Bitrix:** SPA 2006 Análise | Cadastro funil 1270 (Validação Receita → Consulta Escavador → Consulta Financeira → Aprovado/Reprovado), usada só na 1ª venda pelo robô 1688; BizProc manuais 4596/4598
- **Depende de:** 127 (B5-07), 16 (A-16), 23 (A-23), 129 (B5-09)
- **Pronto quando:** Um cliente de teste com consulta de 91 dias gera a tarefa no vigia do dia; pedido dentro do limite e da validade passa sem tarefa; cliente com título vencido há 15 dias aparece como 'só antecipado' no Champions.
- **Evidência:** rotinas-decisoes.json:218-235 (10-DECISOES-E-GLOSSARIO.md:25 DD-22, :269 DD-28; FALHAS-E-LACUNAS:101 FA-12); regras.json:15 (RN-07..RN-10); rotinas-jornada-2.json:725 (inadimplente bloqueia novo crédito, DD-42); PROCESSOS-BITRIX24-POR-SISTEMA.md:443, 471


---

## Bloco B6 — Pessoas: Departamento Pessoal V3, Match, People Hub V2 e My Place V2

_Trazer as SPAs e listas de RH do Bitrix (Contratacao 1556 em 5 fases, Desligamento 1560, Ferias 1258, Jornada 1530, EPIs 1534, Vale Transporte 1538, Emprestimos 1604, Folha 1798, Recrutamento 1550, Banco de Talentos 1332, Desenvolvimento/Onboarding/Treinamento, listas 19-27 e 62/64/66) para os quadros do DP V3, com aprovacao em cadeia, acessos por evento e as rotinas mensais. Match cobre vaga e selecao, People Hub os ciclos de pessoas, My Place as solicitacoes e chamados. DP ~8, Match ~2, People Hub ~1, My Place ~1._

### 136. Montar o quadro 'DP / Admissao' com as 5 fases da Contratacao 1556 e checklist obrigatorio por fase  `B6-01`

**Sistema:** Departamento Pessoal V3 (promo-tarefas vendorizado) · **Tipo:** kanban · **Estado:** parcial

Cada contratacao vira um cartao unico que anda pelas 5 fases do Bitrix (cadastro/documentos/Drive, exame/contabilidade, assinatura, TI/ponto/uniforme/EPI/kit, estacao/entrega/inicio), e so passa de fase com o checklist daquela fase completo. Isso substitui os 3 robos 'Copy SPA' que copiavam o cartao de SPA em SPA (536 -> 568 -> 570 -> 572, com a Fase 5 fora da cadeia) e o kanban proprio de 10 colunas do DP (fluxo HEFLO/BPT). Ao entrar na Fase 4 o robo da coluna abre as tarefas de TI, ponto, uniforme/EPI e kit em outros quadros; na Fase 5 entra a validacao da mesa com prazo de 2 dias uteis e montagem que segue sozinha se o RH nao responder. O efeito: o RH ve num so lugar onde cada admissao travou e nada de TI ou de mesa fica esquecido.

- **Quadro:** DP / Admissao — Solicitacao aprovada (todo) → Fase 1 - Cadastro, documentos e pasta no Drive (doing) → Fase 2 - Exame (ASO) e contabilidade (doing) → Fase 3 - Assinatura (doing) → Fase 4 - TI, ponto, uniformes, EPIs e kit (doing) → Fase 5 - Estacao, entrega e inicio (doing) → Pendencias (waiting) → Admitido (done) → Cancelada (cancelled)
- **Regra:** candidato contratado no Match (evento novo da B6-10) ou abertura manual pelo DP → Admitir {nome} - {cargo} (cartao na coluna Fase 1, checklist: cadastro, pedir documentos ao candidato, criar pasta no Drive) · resp.: Analista de DP (fila DP) · prazo: Fase 1: espera de documentos de 5 dias NAO VERIFICADO (confirmar com o RH) · conclui: manual, cartao vai a Admitido so com checklist da Fase 5 completo
- **Regra:** cartao entra na Fase 2 (robo por coluna) → Agendar e pedir pagamento do exame admissional (ASO) e enviar termo de admissao a contabilidade · resp.: Assistente de DP · prazo: a definir pelo dono (sem fonte) · conclui: manual, itens obrigatorios do checklist da fase
- **Regra:** cartao entra na Fase 3 → Colher assinatura do contrato de {nome} · resp.: Analista de DP · prazo: a definir pelo dono (sem fonte) · conclui: manual (contrato assinado no DP)
- **Regra:** cartao entra na Fase 4 (robo cria tarefas em outros quadros) → Cadastrar no ponto; separar uniformes e EPIs com ficha de EPI (antiga SPA 1534); separar kit de brindes do onboarding; RH decide se ha mobiliario e ativos de TI a preparar antes de acionar Infraestrutura, Telecom e Suporte TI (regra perdida na conversao HEFLO) · resp.: Assistente de DP (ponto, uniforme, EPI, kit); Infraestrutura; Telecomunicacoes so se houver telefone; Suporte TI via B6-02 · prazo: ate a vespera do inicio · conclui: manual em cada tarefa filha; progresso aparece no cartao mae
- **Regra:** cartao entra na Fase 5 → Propor layout da mesa (Infraestrutura) e Validar mesa (RH) · resp.: Infraestrutura propoe; Analista de RH valida · prazo: 16 h uteis (2 dias uteis, DD-130); sem resposta, robo por tempo segue a montagem; se o RH recusar, volta para Infraestrutura · conclui: manual ou robo por tempo
- **Regra:** vespera da data de inicio (robo por data) → Conferir entrega de estacao, equipamento e acessos e priorizar o que falta; agendar data de inicio e avisar o colaborador · resp.: Coordenador de TI (conferencia); Administracao de RH (data de inicio) · prazo: ate o fim do dia anterior ao inicio · conclui: manual
- **Rotina/departamento:** Admissao de colaborador - Departamento Pessoal e RH (Analista/Assistente de DP), com Infraestrutura, Telecomunicacoes, Suporte TI e Coordenador de TI
- **Substitui no Bitrix:** SPA Contratacao 1556 (Fases 1 a 5) e robos 'Copy SPA' 536 -> 568 -> 570 -> 572; BPT 'Registro e Integracao de Novo Empregado' (HEFLO convertido); SPA EPIs 1534 entra como item da Fase 4
- **Depende de:** 2 (A-02), 3 (A-03), 6 (A-06), 13 (A-13), 19 (A-19), 20 (A-20), 23 (A-23), 25 (A-25), 31 (A-31)
- **Pronto quando:** No DP V3 existe o quadro 'DP / Admissao' com as 9 colunas acima; arrastar um cartao da Fase 2 para a Fase 3 com item obrigatorio pendente e bloqueado com aviso; ao entrar na Fase 4 nascem sozinhas as tarefas de ponto, uniforme/EPI, kit e TI ligadas ao cartao; na Fase 5 a validacao da mesa sem resposta em 16 h uteis segue para montagem; o kanban proprio de 10 colunas sai de uso.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:493,506-514,523-524; tarefas200/sistemas-lote-3.json:42-71; tarefas200/rotinas-departamentos.json:80; tarefas200/rotinas-decisoes.json:865-879; tarefas200/rotinas-kanban-automacao.json:233-244; /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:425-434,673-697 (checklist obrigatorio hoje so trava a ida a done); /home/user/promo-tarefas/src/hooks/tasks/checklistObrigatorio.ts:1-72

### 137. Ligar 'Criar acessos' e 'Revogar acessos' por evento e as rotinas de revisao de acessos  `B6-02`

**Sistema:** Departamento Pessoal V3 (Central de Acessos) + fila TI no promo-tarefas · **Tipo:** regra · **Estado:** parcial

Quando o DP grava o colaborador (Fase 4), sai colaborador.criado e a fila TI recebe 'Criar acessos de {nome}' com checklist por sistema (Gmail, Champions, Zapp...) que fica verde sozinho quando cada sistema responde; quando sai colaborador.desligado, a TI recebe 'Revogar acessos' no mesmo dia. Entram tambem as rotinas de governanca: troca de cargo recalcula papeis, ferias com substituto da acesso temporario que vence sozinho, conta parada ha mais de 90 dias e suspensa com aviso ao chefe, conferencia diaria de sobra/falta, revisao mensal pelo chefe (7 dias para responder), pedido de papel com segunda aprovacao e 'quebrar o vidro' com aviso ao dono. O efeito: ninguem entra sem acesso nem sai com acesso aberto, e hoje isso e manual em cerca de 15 sistemas.

- **Quadro:** TI / Acessos — A fazer (todo) → Em execucao (doing) → Aguardando sistema responder (waiting) → Aplicado (done) → Cancelado (cancelled)
- **Regra:** colaborador.criado (registrado) + acesso.provisionar (registrado) → Criar acessos de {nome} (checklist: um item por sistema, perfil do Zapp pelo cargo RN-30) · resp.: fila TI (Suporte TI) · prazo: 8 h uteis (mesmo dia) · conclui: por_evento acesso.aplicado de cada sistema (evento de volta NAO existe no registro: registrar)
- **Regra:** colaborador.desligado (registrado) + acesso.revogar (registrado) → Revogar acessos de {nome} (suspender conta Google; cada sistema marca inativo e derruba sessoes) · resp.: fila TI (Suporte TI) · prazo: mesmo dia; automatico deve ocorrer em menos de 5 min (RB-161) · conclui: manual (como na doc) ou por_evento acesso.aplicado quando registrado
- **Regra:** colaborador.atualizado com troca de cargo ou departamento → Conferir troca de acessos de {nome} (so se algum sistema nao responder) · resp.: fila TI · prazo: minutos (automatico); tarefa so na falha · conclui: por_evento acesso.aplicado
- **Regra:** rotina diaria (robo por agenda): conta sem uso ha mais de 90 dias → Reativar ou manter suspensa a conta de {nome} · resp.: chefe imediato (papel via promo-acessos) · prazo: a definir pelo dono · conclui: manual (1 clique reativa)
- **Regra:** rotina diaria: sistemas mandam a lista de ativos e o DP aponta sobra ou falta → Corrigir divergencia de acesso de {nome} em {sistema} · resp.: fila TI · prazo: 8 h uteis · conclui: manual
- **Regra:** rotina mensal (robo por agenda) → Confirmar acessos do time {departamento} · resp.: chefe de cada departamento · prazo: 7 dias; sem resposta caem os acessos fora do padrao (robo por tempo) · conclui: manual
- **Regra:** coordenador pede papel na Central de Acessos (admin, pagamento/alcada, tirar NEG, exportacao) → Aprovar pedido de papel {papel} para {nome} (segunda pessoa) · resp.: DP/RH atribui; Coordenacao Financeira aprova papeis com dinheiro; nunca quem pediu · prazo: a definir pelo dono · conclui: aprovacao registrada (tarefa de aprovacao)
- **Regra:** uso do 'quebrar o vidro' (acesso total temporario, ex.: 2 h) → Revisar uso emergencial de acesso por {nome} · resp.: Diretor (aviso no Zapp na hora) · prazo: acesso vence sozinho em 2 h · conclui: manual
- **Rotina/departamento:** Criar e revogar acessos por evento; revisao de acessos - Departamento Pessoal / Tecnologia e Sistemas / chefes de departamento
- **Substitui no Bitrix:** SPAs Criacao | Acessos 1262, Gestao | Acessos 1266 e Auditoria | Acessos 1270 (vazias, fora do escopo: viram evento); 'Criar acessos / Revogar acessos (TI)' das proximas regras da fila (32-41)
- **Depende de:** 8 (A-08), 17 (A-17), 18 (A-18), 23 (A-23), 26 (A-26), 28 (A-28), 29 (A-29), 32 (A-32), 136 (B6-01)
- **Pronto quando:** Gravar um colaborador de teste no DP gera em minutos a tarefa 'Criar acessos' na fila TI com um item por sistema; cada sistema que responde marca o seu item; desligar o colaborador gera 'Revogar acessos'; a revisao mensal cria uma tarefa por chefe e, sem resposta em 7 dias, os acessos fora do padrao caem; um pedido de papel com dinheiro nao pode ser aprovado por quem pediu.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:504,518-521,540; tarefas200/rotinas-kanban-automacao.json:341-412; tarefas200/rotinas-departamentos.json:92; tarefas200/rotinas-decisoes.json:880-912; /home/user/promo-tarefas/contratos/registro.json:5-24,55-84; /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:944-1009

### 138. Montar o quadro 'DP / Desligamento' com 10 etapas, travas de devolucao e redistribuicao das tarefas do desligado  `B6-03`

**Sistema:** Departamento Pessoal V3 · **Tipo:** kanban · **Estado:** parcial

Cada desligamento vira um cartao que passa pelas 10 etapas que o DP V3 ja tem no banco (iniciado ate concluido); os 13 status internos do DP continuam no DP e so a etapa aparece no quadro. A rescisao so fecha quando o Financeiro confere bens devolvidos, vales e emprestimos em aberto, e a homologacao segue a cadeia RH -> Financeiro -> Juridico -> colaborador. Ao sair colaborador.desligado, as tarefas abertas do desligado sao fechadas ou passadas ao coordenador em todos os sistemas e a carteira vai ao substituto em 48 h (RN-19). No mesmo bloco entram as medidas disciplinares gradativas (verbal -> escrita -> suspensao), com prova vinda do Sentinela/Visao e ciencia por link.

- **Quadro:** DP / Desligamento — Iniciado (triagem do tipo) (todo) → Comunicacao (doing) → Documentacao (doing) → Calculo da rescisao (doing) → Pagamento (doing) → Homologacao (doing) → eSocial (doing) → Devolucao de equipamentos (doing) → Revogacao de acessos (doing) → Aguardando aprovacao ou devolucao (waiting) → Concluido (done) → Cancelado (cancelled)
- **Regra:** DP abre desligamento (pedido do colaborador, iniciativa da empresa ou acordo) → Conduzir desligamento de {nome} - {tipo} · resp.: Analista de DP · prazo: a definir pelo dono (sem fonte) · conclui: manual, so com devolucao conferida (trava de coluna)
- **Regra:** colaborador.desligado (registrado) → Fechar ou reatribuir ao coordenador as tarefas abertas de {nome} em cada sistema · resp.: robo (redistribuicao do motor); sobras vao ao coordenador do time · prazo: mesmo dia · conclui: robo
- **Regra:** colaborador.desligado → Redistribuir carteira, conversas e numero de WhatsApp de {nome}; encerrar agente de IA da pessoa · resp.: Coordenador Comercial (carteira); fila TI (numero e agente) · prazo: 48 h (RN-19) para carteira; acessos e assentos no mesmo dia · conclui: manual
- **Regra:** cartao entra em Calculo da rescisao → Listar bens sob guarda e vales/emprestimos em aberto de {nome} · resp.: papel Financeiro · prazo: a definir pelo dono · conclui: manual
- **Regra:** cartao entra em Homologacao → Conferir acerto demissional e guias antes de pagar (cadeia RH -> Financeiro -> Juridico -> colaborador) · resp.: Analista de DP -> papel Financeiro -> Juridico -> colaborador · prazo: a definir pelo dono · conclui: aprovacao em cadeia registrada
- **Regra:** ocorrencia de conduta registrada no DP → Aplicar medida disciplinar {nivel} a {nome} (anexar prova do Visao V2 ou print do Sentinela V2; termo de ciencia de monitoramento previo; juridico valida uso de audio) · resp.: Analista de DP com o coordenador do colaborador · prazo: a definir pelo dono · conclui: por_evento ciencia dada pelo link /ciencia-medida (evento novo a registrar); copia ao DP, coordenador e direcao
- **Rotina/departamento:** Desligamento e Medidas disciplinares - Departamento Pessoal / TI / Finance / Comercial
- **Substitui no Bitrix:** SPA Desligamento 1560; modelos do 'Bate Papo Interno - Bitrix' para medidas disciplinares
- **Depende de:** 3 (A-03), 4 (A-04), 19 (A-19), 25 (A-25), 28 (A-28), 36 (A-36), 137 (B6-02)
- **Pronto quando:** Um desligamento de teste aparece no quadro com as 10 etapas; tentar mover para Concluido sem a devolucao conferida e bloqueado; ao publicar colaborador.desligado as tarefas abertas da pessoa somem da fila dela e aparecem com o coordenador e nasce 'Revogar acessos'; uma medida disciplinar so fecha quando o colaborador da ciencia pelo link.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:494; tarefas200/sistemas-lote-3.json:152-190; tarefas200/rotinas-departamentos.json:85,88; tarefas200/rotinas-decisoes.json:880-895; /home/user/promo-tarefas/contratos/registro.json:75-84; tarefas200/motor-promo-tarefas.md:160,246

### 139. Criar o quadro 'DP / Pedidos e aprovacoes' com aprovacao em cadeia para emprestimo, listas 19-27, lista 64 e pedidos do colaborador  `B6-04`

**Sistema:** Departamento Pessoal V3 · **Tipo:** aprovacao · **Estado:** a construir

Todo pedido do colaborador ganha dono, prazo e resposta registrada: emprestimo da empresa segue Coordenador -> RH -> Gestor/Diretoria (qualquer um nega, com motivo), e as listas 19-27 (despesas, compra, solicitacoes gerais, viagem, licenca) seguem chefe imediato -> Diretor. A lista 64 'Atualizar dados' vira tarefa do DP que fecha sozinha quando o cadastro e atualizado. Folga, reembolso, adiantamento e pedido de desligamento entram pelo portal do colaborador e caem no mesmo quadro (pedido de desligamento abre o cartao da B6-03). Hoje nada disso tem aprovacao em cadeia no motor.

- **Quadro:** DP / Pedidos e aprovacoes — Pedido recebido (todo) → Com o chefe imediato / coordenador (doing) → Com o RH (doing) → Com o Diretor / gestor (doing) → Aguardando informacao do colaborador (waiting) → Aprovado / atendido (done) → Negado (cancelled)
- **Regra:** pedido de emprestimo gravado no portal do DP (evento interno a registrar) → Aprovar emprestimo de R$ {valor} para {nome} · resp.: cadeia: Coordenador do colaborador -> Analista de RH -> Gestor/Diretoria · prazo: por elo, a definir pelo dono (sem fonte) · conclui: aprovacao registrada em cada elo; uma negativa encerra como Negado com motivo
- **Regra:** pedido das listas 19-27 (despesas, compra, solicitacoes gerais, viagem, licenca) → Aprovar {tipo} de {nome} · resp.: cadeia: chefe imediato (papel) -> Diretor · prazo: a definir pelo dono · conclui: aprovacao registrada; compra aprovada segue ao Supply, despesa aprovada vai a folha ou ao Finance
- **Regra:** pedido da lista 64 'Atualizar dados' → Atualizar dados cadastrais de {nome} · resp.: Assistente de DP · prazo: a definir pelo dono · conclui: por_evento colaborador.atualizado (registrado)
- **Regra:** pedido de folga, reembolso ou adiantamento no portal → Responder pedido de {tipo} de {nome} · resp.: folga: chefe imediato -> DP; reembolso: chefe imediato -> papel Financeiro; adiantamento: papel Financeiro · prazo: a definir pelo dono · conclui: aprovacao registrada; reembolso aprovado segue status integrado_folha -> pago
- **Regra:** pedido de desligamento do colaborador → Abrir desligamento de {nome} (cria cartao na B6-03) · resp.: Analista de DP · prazo: a definir pelo dono · conclui: robo cria o cartao em 'DP / Desligamento'
- **Rotina/departamento:** Emprestimo da empresa e pedidos do colaborador - Departamento Pessoal (coordenador do colaborador, RH, gestor/diretoria, Financeiro)
- **Substitui no Bitrix:** SPA Emprestimos 1604 (Solicitacao -> Autorizacao Coordenador -> RH -> Gestor -> Autorizado/Negado); listas com aprovacao 19-27; lista 64 'Atualizar dados' (faltava na doc); modelos de tarefas do Projeto Bitrix 2026
- **Depende de:** 4 (A-04), 8 (A-08), 26 (A-26), 28 (A-28), 29 (A-29), 138 (B6-03)
- **Pronto quando:** Um emprestimo de teste passa por tres tarefas de aprovacao em sequencia (coordenador, RH, gestor) e cada decisao fica gravada com quem e quando; uma negativa em qualquer elo encerra o pedido como Negado com motivo de lista; um pedido de viagem vai ao chefe imediato e depois ao Diretor; a lista 64 fecha sozinha ao atualizar o cadastro.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:499,503,509,525,528,570-571,593; tarefas200/sistemas-lote-3.json:191-206; tarefas200/rotinas-departamentos.json:87; /home/user/promo-tarefas/contratos/registro.json:55-64

### 140. Montar o quadro 'DP / Ferias e ausencias' com aprovacao em cadeia e substituto que devolve tudo no fim  `B6-05`

**Sistema:** Departamento Pessoal V3 · **Tipo:** aprovacao · **Estado:** decisão pendente do dono

O pedido de ferias, licenca ou afastamento vira cartao com aprovacao em cadeia e, ao aprovar, um substituto recebe clientes, tarefas, ramal e WhatsApp com prazo que vence sozinho e devolve tudo na volta (aviso 3 dias antes). A ordem da cadeia esta em conflito: o Bitrix 1258 faz RH -> Coordenador -> Diretor, a ficha do DP cita antigo gestor -> RH -> contabilidade, e o DP V3 hoje aprova gestor -> RH sem diretor (marcado como defeito); o dono precisa escolher antes de ligar. Entram tambem a programacao anual (gestor sugere, RH aprova e converte) e o alerta de periodo aquisitivo vencendo.

- **Quadro:** DP / Ferias e ausencias — Solicitada (todo) → Em aprovacao (cadeia) (doing) → Aprovada - aguardando inicio (waiting) → Em gozo / afastado (doing) → Concluida (done) → Reprovada / cancelada (cancelled)
- **Regra:** pedido de ferias ou licenca no portal → Aprovar ferias de {nome} de {inicio} a {fim} · resp.: cadeia de papeis conforme decisao do dono (opcao Bitrix: Analista de RH -> Coordenador -> Diretor) · prazo: a definir pelo dono · conclui: aprovacao registrada em cada elo
- **Regra:** ferias aprovadas → Indicar substituto de {nome} (carteira, tarefas, ramal, WhatsApp) · resp.: chefe imediato · prazo: antes do inicio das ferias · conclui: por_evento funcionario.ausencia (RB-174, NAO existe no registro: registrar)
- **Regra:** 3 dias antes do fim da ausencia (robo por data) → Preparar a volta de {nome}: devolver carteira e tarefas, reativar acessos · resp.: robo; sobra vai ao Analista de DP · prazo: ate o dia da volta · conclui: robo
- **Regra:** afastamento registrado (12 tipos) → Registrar afastamento de {nome} e ajustar folha e ponto · resp.: Analista de DP · prazo: a definir pelo dono · conclui: manual
- **Regra:** rotina anual de programacao e periodo aquisitivo perto de vencer → Programar ferias do time {departamento} / Programar ferias vencendo de {nome} · resp.: chefe imediato sugere; Analista de RH aprova e converte · prazo: antes do vencimento do periodo · conclui: manual
- **Rotina/departamento:** Ferias, ausencias e afastamentos - Departamento Pessoal (DP, gestor, diretor)
- **Substitui no Bitrix:** SPA Ferias 1258 (Solicitacao -> Analise RH -> Analise Coordenador -> Analise Diretor -> Aprovado/Reprovado); Grafico de Ausencias; lista de licenca (19-27)
- **Depende de:** 8 (A-08), 23 (A-23), 26 (A-26), 28 (A-28), 32 (A-32), 137 (B6-02)
- **Pronto quando:** O dono registrou a ordem da cadeia; um pedido de ferias de teste percorre os elos escolhidos, e ao aprovar o substituto passa a ver a carteira e as tarefas do titular; no dia da volta tudo retorna ao titular sem acao manual.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:495,508,513,528; tarefas200/sistemas-lote-3.json:130-151; tarefas200/rotinas-departamentos.json:83; tarefas200/rotinas-kanban-automacao.json:365-376; DOCS-3-DECISOES-ESTADO-MAPA.md:348 (decisao 32 aberta: o DP V3 aprova gestor -> RH sem diretor [DEFEITO])

### 141. Criar o quadro 'DP / Atestado' e as rotinas de ponto diario, espelho e calendario do DP  `B6-06`

**Sistema:** Departamento Pessoal V3 · **Tipo:** rotina · **Estado:** parcial

Atestado vira cartao com as 5 colunas propostas (Notificacao -> Digitalizacao -> Validacao manual -> Inconsistencia -> Validado) e gera o ajuste manual do ponto. O ponto diario (Controle | Jornada 1530) passa a gerar tarefa para cada divergencia AFDT x sistema, para cada pedido de ajuste e para o upload manual quando o relogio nao envia. O calendario do DP vira tarefas recorrentes: toda segunda o relatorio de horas com saldo do banco e, no mes, o espelho assinado em papel junto com holerite e extrato do FGTS.

- **Quadro:** DP / Atestado — Notificacao (todo) → Digitalizacao (doing) → Validacao manual (doing) → Inconsistencia (waiting) → Validado (done)
- **Regra:** colaborador avisa atestado pelo portal ou My Place → Validar atestado de {nome} ({datas}) e ajustar o ponto · resp.: Assistente de DP · prazo: a definir pelo dono (sem fonte) · conclui: manual; inconsistencia fica em espera com motivo
- **Regra:** rotina diaria: divergencia entre batidas do relogio (AFDT) e o sistema → Tratar divergencia de ponto de {nome} em {data} · resp.: Analista de DP · prazo: 8 h uteis · conclui: manual
- **Regra:** colaborador solicita ajuste ou justificativa de ponto → Aprovar ajuste de ponto de {nome} · resp.: chefe imediato -> RH · prazo: a definir pelo dono · conclui: aprovacao registrada (ajustes_ponto aprovado/rejeitado)
- **Regra:** rotina diaria: lote do coletor nao chegou → Subir AFDT/ACJEF/AEJ manualmente · resp.: Analista de DP · prazo: mesmo dia · conclui: manual
- **Regra:** toda segunda (agenda fixa) → Enviar relatorio de horas com saldo do banco · resp.: Analista de DP · prazo: ate o fim da segunda · conclui: manual
- **Regra:** fechamento do periodo de ponto (mensal) → Colher assinatura do espelho de ponto (papel) com holerite e extrato do FGTS · resp.: Assistente de DP · prazo: a definir pelo dono · conclui: manual
- **Rotina/departamento:** Ponto diario, Atestado e Calendario do DP (horas e espelho) - Departamento Pessoal
- **Substitui no Bitrix:** SPA Controle | Jornada 1530; Controle de Tempo / Timeman (sync_ponto.py e publish-ponto-bitrix a desligar); atestado sem SPA no Bitrix (quadro proposto na doc)
- **Depende de:** 2 (A-02), 3 (A-03), 11 (A-11), 23 (A-23), 26 (A-26), 32 (A-32)
- **Pronto quando:** No DP V3 o quadro 'DP / Atestado' existe com as 5 colunas; uma divergencia de ponto de teste gera tarefa ao Analista de DP; toda segunda nasce sozinha a tarefa do relatorio de horas; ao fechar o periodo nasce a tarefa do espelho assinado.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:496,514; tarefas200/sistemas-lote-3.json:88-108; tarefas200/rotinas-departamentos.json:82,84

### 142. Gerar o fechamento mensal (folha, holerites, guias, contabilidade, vale RH, vale transporte, comissao) como tarefa recorrente com checklist  `B6-07`

**Sistema:** Departamento Pessoal V3 (com Promo Finance V2, Zapp e Champions) · **Tipo:** rotina · **Estado:** parcial

Todo mes nasce sozinha a tarefa 'Fechar a folha de {mes}' com o checklist do processo: conferir espelho e horas, aplicar vales e emprestimos, salario base, horas extras (sobre salario + comissoes), comissao e premiacoes vindas do Champions, planilha para a contabilidade, holerites, guias e eSocial, e entrega ao Finance. A liberacao da remessa no Finance vira tarefa da Coordenacao Financeira. Ela so fecha sozinha quando o Finance avisar o pagamento depois de duas coisas: o dono decidir se o DP pode pedir pagamento (DIV-E04) e o registro de eventos passar a incluir o DP (hoje o pedido de pagamento pertence so ao Supply). Ate la, fecha a mao. O vale RH do dia 14 (disparo 08h pelo bot no Zapp, lembretes 13h e 17h, aprovacao so do papel Financeiro, pagamento dia 15, desconto na folha seguinte) e o Vale Transporte tambem viram tarefas com dono. Cada pergunta aberta da contabilidade externa vira uma tarefa.

- **Quadro:** DP / Fechamento do mes — A fazer (todo) → Conferindo (doing) → Com a contabilidade (waiting) → Aguardando Finance pagar (waiting) → Fechado / pago (done)
- **Regra:** agenda mensal (robo por agenda fixa) → Fechar a folha de {mes} (checklist obrigatorio do processo de 2024: espelho -> horas -> vales e emprestimos -> salario base -> horas extras -> planilha a contabilidade -> holerites -> guias INSS/FGTS/IRRF e eSocial -> total ao Finance) · resp.: Analista de DP (folha) · prazo: data de pagamento da folha (definir com o dono) · conclui: manual com checklist completo
- **Regra:** folha fechada no DP e remessa CNAB/PIX gerada (hoje o lote e aprovado so pelo papel RH, FA-10) → Liberar remessa da folha de {mes} · resp.: Coordenacao Financeira (no Finance) · prazo: ate a data de pagamento · conclui: manual. Passa a ser por_evento pagamento.efetuado so depois que o dono decidir a DIV-E04 e o registro listar o DP V3 como produtor de pagamento.solicitado (hoje o dono e o Supply) e como destino de pagamento.efetuado (hoje so Supply e Champions)
- **Regra:** comissao.apurada do Champions no dia 1 (NAO existe no registro: registrar) e premiacoes de incentivo → Lancar comissoes e premiacoes de {mes} na folha · resp.: Analista de DP · prazo: antes do fechamento da folha · conclui: manual
- **Regra:** dia 14 08h (agenda fixa): bot pergunta a todos os ativos pelo Zapp → Aprovar vale de {nome} (teto 30%, 1 por competencia, ativo e sem aviso previo) · resp.: papel Financeiro (RB-226) · prazo: ate o fim do dia 14; pagamento dia 15 · conclui: aprovacao registrada; o desconto vira item do checklist da folha seguinte
- **Regra:** agenda mensal → Calcular e comprar Vale Transporte de {mes} · resp.: Assistente de DP · prazo: antes do inicio do mes · conclui: manual
- **Regra:** nova mensagem da contabilidade externa (contabilidade_threads aberto) → Responder contabilidade: {assunto} · resp.: Analista de DP · prazo: 8 h uteis · conclui: por_evento thread resolvida (evento interno do DP)
- **Rotina/departamento:** Fechamento mensal (folha, holerites, guias), canal com a contabilidade, vale RH mensal, comissao e premiacoes pagas na folha - Departamento Pessoal / Financeiro
- **Substitui no Bitrix:** SPA Folha e Vales 1798; SPA 2068 'Solicit | Pag | Departamento Pessoal' (vazia, so etapas-modelo; DIV-E04); SPA Vale Transporte 1538; n8n 'VALE RH' 285 (desligado), 286, 287, 288; card em Contas a Pagar no dia 15 08h; campos de comissao no Negocio e fluxo n8n de premiacoes
- **Depende de:** 16 (A-16), 17 (A-17), 26 (A-26), 32 (A-32), 37 (A-37), 139 (B6-04)
- **Pronto quando:** No dia de agenda nasce sozinha a tarefa de fechamento com o checklist, e ela nao fecha com item pendente. A decisao do dono sobre a DIV-E04 esta registrada. A liberacao no Finance fecha sozinha com pagamento.efetuado so depois que o registro listar o DP como produtor e destino desses eventos; antes disso, fecha a mao. No dia 14, cada pedido de vale vira uma tarefa de aprovacao que so o papel Financeiro consegue decidir. Os fluxos n8n do vale (286, 287, 288) saem de uso.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:498,500; tarefas200/sistemas-lote-3.json:109-129,207-220,253-264; tarefas200/rotinas-departamentos.json:75-76,81; tarefas200/rotinas-decisoes.json:161-202; tarefas200/rotinas-n8n.json:936-955; tarefas200/rotinas-jornada-1.json:1234-1257; /home/user/promo-tarefas/contratos/registro.json:226-247 (pagamento.solicitado tem dono Supply; pagamento.efetuado vai para Supply e Champions); /home/user/adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:751,785,1522,1988 (2068 vazia; DIV-E04)

### 143. Criar as rotinas recorrentes do DP: SST (ASO e EPIs), lanche da equipe, rotina diaria do Comercial e, se o dono aprovar, Limpeza 1514  `B6-08`

**Sistema:** Departamento Pessoal V3 · **Tipo:** rotina · **Estado:** a construir

Exames periodicos (ASO) e a troca/ficha de EPI passam a gerar tarefa no prazo, em vez de depender de lembranca. O lanche da equipe (segunda a quinta 14h, duas opcoes ate 15h, hoje um n8n desligado) e a rotina diaria do Comercial definida na planilha do DP (07:45 video com coordenadores, 08:00 analise de vendas, 08:30 alinhamento com Compras, Logistica e Gravacao e 1:1, 09:00 follow-up e 1h30 de prospeccao) viram tarefas recorrentes com dono. O checklist diario da Limpeza (um funil por dia de segunda a sabado no Bitrix) fica fora ate o dono decidir (DIV-E08).

- **Quadro:** DP / Rotinas recorrentes — Hoje (todo) → Em execucao (doing) → Aguardando (waiting) → Feito (done) → Pulado (com motivo) (cancelled)
- **Regra:** vencimento do ASO periodico (robo por data) → Agendar exame periodico de {nome} e receber/validar o ASO · resp.: Assistente de DP (admin SST) · prazo: antes do vencimento do ASO · conclui: manual (asos.status validado)
- **Regra:** vencimento ou troca de EPI e ficha pendente de assinatura → Entregar EPI e colher assinatura da ficha de {nome} · resp.: Assistente de DP · prazo: antes do vencimento do EPI · conclui: manual (epis_fichas assinada)
- **Regra:** segunda a quinta 14h (agenda fixa) → Pedir o lanche da equipe (2 opcoes) · resp.: Assistente de DP · prazo: ate 15h do mesmo dia · conclui: manual (o dono confirma se a rotina continua)
- **Regra:** dias uteis 07:45, 08:00, 08:30 e 09:00 (agenda fixa) → Video motivacional; analise de vendas; alinhamento com Compras/Logistica/Gravacao e 1:1; follow-up e prospeccao · resp.: Coordenadores comerciais (tarefas no quadro do time Comercial; o DP so mantem o modelo) · prazo: no horario do bloco · conclui: manual
- **Regra:** segunda a sabado (agenda fixa), somente se o dono aprovar DIV-E08 → Checklist de limpeza de {dia da semana} (refeitorio, lavanderia, despensa, banheiros) · resp.: Auxiliar de Limpeza · prazo: fim do expediente · conclui: manual com checklist e registro assinado
- **Rotina/departamento:** SST (ASO, exames, EPI), lanche da equipe, rotina diaria do Comercial (processo de gestao) e Limpeza e conservacao - Departamento Pessoal
- **Substitui no Bitrix:** SPA EPIs 1534 (parte periodica); n8n #206 lanche da equipe (desligado); Limpeza 1514 (funis de segunda a sabado, nao configurados; fora do escopo ate decisao)
- **Depende de:** 3 (A-03), 23 (A-23), 32 (A-32), 11 (A-11)
- **Pronto quando:** Um ASO de teste com vencimento proximo gera a tarefa ao Assistente de DP; as tarefas do lanche e da rotina do Comercial nascem sozinhas nos horarios; a decisao do dono sobre a Limpeza esta registrada e, se aprovada, o checklist do dia aparece de segunda a sabado.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:497,539; tarefas200/sistemas-lote-3.json:239-252,265-280; tarefas200/rotinas-departamentos.json:96; tarefas200/rotinas-n8n.json:970-984

### 144. Definir o dono do recrutamento e criar o quadro 'Vagas' com pedido (lista 62), aprovacao chefe -> Diretor e captacao com consentimento  `B6-09`

**Sistema:** Match (ou DP V3 /recrutamento, conforme DD-09) · **Tipo:** aprovacao · **Estado:** decisão pendente do dono

Existem dois sistemas de recrutamento (Match e o /recrutamento do DP V3) e a doc deixa a escolha com o dono (DD-09); este quadro so e ligado no escolhido. A lista 62 'Solicitacao de Contratacao' vira o pedido de vaga do coordenador, aprovado em cadeia chefe imediato -> Diretor; vaga aprovada gera a publicacao e a busca no Banco de Talentos (1332). Na captacao, candidato cacado so recebe mensagem depois de consentir (LGPD), e o robo 'Consulta | Escavador' do Bitrix nao e herdado sem parecer juridico.

- **Quadro:** Recrutamento / Vagas — Pedido de vaga (todo) → Aguardando aprovacao (doing) → Publicada / captando (doing) → Em selecao (doing) → Pausada (waiting) → Preenchida (done) → Cancelada / encerrada (cancelled)
- **Regra:** coordenador abre pedido de vaga (antiga lista 62) → Aprovar vaga de {cargo} para {departamento} · resp.: cadeia: chefe imediato -> Diretor · prazo: a definir pelo dono · conclui: aprovacao registrada (vaga aguardando_aprovacao -> aprovada)
- **Regra:** vaga aprovada → Publicar e divulgar a vaga {cargo}; buscar candidatos no banco de talentos · resp.: Analista de RH · prazo: a definir pelo dono · conclui: manual (vaga publicada)
- **Regra:** candidato cacado pela extensao sem consentimento → Pedir consentimento LGPD a {candidato} antes de qualquer mensagem · resp.: Analista de RH · prazo: a definir pelo dono · conclui: por_evento consentimento registrado (estado consentido/expirado/pediu exclusao)
- **Regra:** vaga pausada ha muito tempo (robo por tempo) → Decidir se a vaga {cargo} volta, encerra ou cancela · resp.: Coordenador de RH · prazo: a definir pelo dono · conclui: manual
- **Rotina/departamento:** Abertura e aprovacao de vaga, captacao de candidatos, Recrutamento e Banco de Talentos - RH Gestao de Talentos
- **Substitui no Bitrix:** lista 62 'Solicitacao de Contratacao' (faltava na doc); SPA Recrutamento 1550 (vaga -> divulgacao -> inscritos -> triagem); SPA Banco de Talentos 1332; robo 'Consulta | Escavador' / n8n #166 'Fluxo RH - Escavador' (nao herdar sem parecer juridico)
- **Depende de:** 8 (A-08), 23 (A-23), 26 (A-26), 28 (A-28)
- **Pronto quando:** O dono registrou qual sistema fica com o recrutamento (DD-09). No sistema escolhido existe o quadro de vagas. Um pedido de vaga de teste passa pelo chefe e pelo Diretor, e cada decisao fica gravada. A vaga aprovada gera a tarefa de publicacao. Nenhuma mensagem sai para candidato cacado sem consentimento. A consulta ao Escavador nao e recriada no sistema novo sem parecer juridico registrado. O robo do funil 544 e o fluxo n8n #166 'Fluxo RH - Escavador', que hoje estao ativos, sao desligados quando o Bitrix sair.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:501,526,593; tarefas200/sistemas-lote-2.json:961-990,1079-1089; tarefas200/sistemas-lote-3.json:23-41; tarefas200/rotinas-departamentos.json:89; tarefas200/rotinas-n8n.json:956-969

### 145. Levar o processo seletivo de 12 etapas para o quadro e publicar o evento que abre a admissao no DP  `B6-10`

**Sistema:** Match, se o dono escolher o Match em DD-09; se escolher o DP V3 /recrutamento, o quadro vai para la (hoje com 5 etapas, pipelineEtapas.ts) · **Tipo:** evento · **Estado:** a construir

Cada candidato anda pelas 12 etapas do Match (novo ate contratado, com saidas reprovado e banco de talentos) e cada etapa gera a tarefa de quem age: triar, entrevistar com scorecard, aplicar prova e avaliacoes, montar proposta com link de assinatura e dar retorno ao reprovado. Quando o candidato assina, o Match publica um evento novo de contratacao e o DP abre sozinho o cartao de admissao (B6-01), acabando com o recadastro a mao. Os lembretes de entrevista e o aviso de SLA vencido, que hoje vivem num editor de automacoes que salvava no navegador, passam a ser robos do motor.

- **Quadro:** Recrutamento / Processo seletivo — Novo (todo) → Em triagem (doing) → Pre-selecao (doing) → Entrevista RH (doing) → Teste tecnico (doing) → Entrevista gestor (doing) → Entrevista final (doing) → Aprovado (doing) → Proposta enviada (waiting) → Contratado (done) → Reprovado (cancelled) → Banco de talentos (cancelled)
- **Regra:** candidatura nova (public-apply ou hunter-sync) com nota da IA → Triar curriculo de {candidato} para {vaga} · resp.: Analista de RH (rodizio da fila de recrutamento) · prazo: a definir pelo dono · conclui: manual (move para pre-selecao, reprovado ou banco)
- **Regra:** entrevista agendada (RH, gestor ou final) → Entrevistar {candidato} e preencher o scorecard · resp.: Analista de RH ou gestor da vaga · prazo: ate o fim do dia da entrevista; lembrete antes ao candidato e ao entrevistador · conclui: manual com scorecard preenchido (resultado obrigatorio)
- **Regra:** cartao entra em Teste tecnico → Aplicar prova e avaliacoes comportamentais a {candidato} · resp.: Analista de RH · prazo: a definir pelo dono · conclui: por_evento teste concluido (evento interno do Match)
- **Regra:** cartao entra em Aprovado → Montar proposta e gerar link de assinatura para {candidato} · resp.: Analista de RH · prazo: a definir pelo dono · conclui: por_evento proposta assinada ou recusada
- **Regra:** proposta assinada → Abrir admissao de {candidato} no DP (cartao Fase 1 da B6-01) · resp.: robo; no DP vai para Analista de DP · prazo: minutos (automatico) · conclui: por_evento candidato contratado (evento NAO existe no registro: registrar com dono Match e destino DP V3)
- **Regra:** cartao entra em Reprovado ou SLA da etapa vencido (robo por tempo) → Dar retorno a {candidato} / Destravar {candidato} parado em {etapa} · resp.: Analista de RH · prazo: a definir pelo dono · conclui: manual
- **Rotina/departamento:** Triagem e processo seletivo, entrevistas, provas, proposta e assinatura, passagem ao DP e comunicacao com candidatos - RH Gestao de Talentos
- **Substitui no Bitrix:** SPA Recrutamento 1550 (Fase 1 checagens, Fase 2 video-entrevista, Fase 3 entrevista + 11 testes, Fase 4 entrevistas finais -> oferta -> aceita -> pedido de contratacao); possivel SPA alimentada por bot de WhatsApp + n8n (NAO VERIFICADA)
- **Depende de:** 9 (A-09), 17 (A-17), 19 (A-19), 22 (A-22), 23 (A-23), 29 (A-29), 136 (B6-01), 144 (B6-09)
- **Pronto quando:** No sistema escolhido em B6-09 o quadro tem as 12 colunas; uma candidatura de teste gera a tarefa de triagem; ao assinar a proposta o evento de contratacao aparece no contrato do registro e o DP cria sozinho o cartao de admissao com os dados do candidato, sem digitacao.
- **Evidência:** tarefas200/sistemas-lote-2.json:991-1078; tarefas200/rotinas-departamentos.json:89; PROCESSOS-BITRIX24-POR-SISTEMA.md:501; /home/user/promo-tarefas/contratos/registro.json:1-442 (o registro inteiro nao tem nenhum tipo candidato.* nem vaga.*)

### 146. Transformar os ciclos de pessoas (avaliacao, OKR, 1:1, treinamento, onboarding e experiencia) em tarefas recorrentes e por prazo  `B6-11`

**Sistema:** People Hub V2 (absorvido pelo DP V3 so com 100% de paridade, plano-D26) · **Tipo:** rotina · **Estado:** a construir

O People Hub nao tem tarefas e seus lembretes (1:1, prazos de treinamento) apontam para outro projeto e nao funcionam; aqui eles viram tarefas do motor no quadro de pessoas do DP V3. O ciclo de avaliacao gera autoavaliacao, avaliacao pelo chefe, calibragem/9-box e PDI; OKR gera check-in recorrente; a 1:1 vira reuniao recorrente cujas acoes viram tarefas; treinamento tem prazo com escalada. Ao admitir (B6-01) nascem as 11 trilhas de onboarding e as avaliacoes de experiencia de 15, 30, 60 e 90 dias; ausencias e licencas do People Hub usam o mesmo fluxo da B6-05.

- **Quadro:** Pessoas / Ciclos e desenvolvimento — Agendado (todo) → Em andamento (doing) → Aguardando colaborador ou gestor (waiting) → Concluido (done) → Cancelado (cancelled)
- **Regra:** abertura do ciclo de avaliacao → Autoavaliacao de {nome}; Avaliar {nome}; Calibrar e montar 9-box de {departamento}; Registrar PDI de {nome} · resp.: colaborador; chefe imediato; Coordenador de RH; chefe imediato · prazo: datas do ciclo · conclui: manual com resultado; subtarefas ligadas ao ciclo
- **Regra:** cadencia de check-in do OKR (agenda fixa) → Atualizar o KR {kr} · resp.: dono do KR · prazo: data do check-in · conclui: manual
- **Regra:** cadencia da 1:1 (recorrente) e cada acao registrada na 1:1 → Reuniao 1:1 com {nome}; {acao combinada} · resp.: chefe imediato; quem ficou com a acao · prazo: data da reuniao; prazo da acao · conclui: manual
- **Regra:** inscricao em treinamento com data limite → Concluir treinamento {curso} · resp.: colaborador (escala ao chefe imediato no atraso) · prazo: data limite do treinamento · conclui: por_evento treinamento concluido (evento interno do DP)
- **Regra:** cartao de admissao vai a Admitido (B6-01) → 11 trilhas de onboarding: Quem somos, Departamentos, Fluxograma, Tour, PC e rede, CRM, Telefonia, WhatsApp de atendimento, Gmail, Tarefas e rotinas da vaga, Tarefas e rotinas do departamento · resp.: Analista de RH (conduz) e o novo colaborador · prazo: primeira semana (confirmar com o dono) · conclui: manual por trilha
- **Regra:** 15, 30, 60 e 90 dias da admissao (robo por data) → Avaliar experiencia de {nome} ({n} dias) · resp.: chefe imediato, com o DP · prazo: data do marco · conclui: manual com resultado
- **Rotina/departamento:** Ciclo de avaliacao, OKR, reuniao 1:1, ausencias e licencas, prazos de treinamento, onboarding e avaliacao de experiencia - Departamento Pessoal e RH
- **Substitui no Bitrix:** SPAs Desenvolvimento 1570, Onboarding 1612 (11 trilhas) e Treinamento 1616; Metas (Objetivos) em Tarefas e Projetos; Grafico de Ausencias
- **Depende de:** 8 (A-08), 23 (A-23), 30 (A-30), 31 (A-31), 32 (A-32), 136 (B6-01), 140 (B6-05)
- **Pronto quando:** Abrir um ciclo de teste cria as tarefas de autoavaliacao e avaliacao para cada colaborador do time; uma 1:1 recorrente aparece na agenda do chefe e as acoes viram tarefas; admitir um colaborador de teste cria as 11 trilhas e as 4 avaliacoes de experiencia com as datas certas; os lembretes antigos do People Hub saem de uso.
- **Evidência:** tarefas200/sistemas-lote-3.json:297-365,72-87,221-238; tarefas200/rotinas-departamentos.json:86,90; PROCESSOS-BITRIX24-POR-SISTEMA.md:502

### 147. Ligar as solicitacoes e os chamados do My Place ao motor e criar o quadro 'Atendimento interno'  `B6-12`

**Sistema:** My Place V2 (absorvido pelo DP V3 /portal) · **Tipo:** kanban · **Estado:** a construir

Hoje toda solicitacao do My Place cai numa fila unica de aprovacao; aqui cada pedido vira tarefa de aprovacao no quadro certo (ferias na B6-05, ponto e atestado na B6-06, reembolso e emprestimo na B6-04). Os chamados internos (helpdesk) ganham quadro proprio com fila por area e rodizio, e o banco de ideias vira um fluxo de avaliacao em que ideia aprovada gera tarefa de implantacao. A reserva de salas so entra como agenda de recurso se o dono quiser (DD-138), porque o tipo 'sala' do Bitrix esta vazio e os 50 recursos do Booking sao maquinas que vao para o Fast.

- **Quadro:** Atendimento interno — Aberto (todo) → Em atendimento (doing) → Aguardando solicitante (waiting) → Resolvido (done) → Cancelado (cancelled)
- **Regra:** colaborador abre chamado interno (TI, manutencao, DP, compras) → Atender chamado: {assunto} · resp.: fila da area escolhida, em rodizio · prazo: por tipo de chamado, a definir pelo dono · conclui: manual com resultado obrigatorio; volta a Em atendimento se o solicitante reabrir
- **Regra:** solicitacao do colaborador com aprovacao (ferias, ajuste de ponto, reembolso, emprestimo, atestado, reserva) → Aprovar {tipo} de {nome} · resp.: chefe imediato (cadeias das B6-04, B6-05 e B6-06) · prazo: conforme o quadro de destino · conclui: aprovacao registrada
- **Regra:** ideia enviada ao banco de ideias → Avaliar ideia: {titulo} · resp.: Coordenador da area da ideia · prazo: a definir pelo dono · conclui: manual (aprovada gera tarefa 'Implantar ideia' ao mesmo coordenador; recusada exige motivo)
- **Regra:** pedido de reserva de sala (so se o dono aprovar DD-138) → Reserva de {sala} em {data} · resp.: agenda do recurso (sem pessoa) · prazo: na hora (conflito bloqueia) · conclui: robo
- **Regra:** pedido da lista 66 'Servico - Gravacao - Serigrafia' → Atender pedido de servico de gravacao/serigrafia · resp.: destino nao definido na doc: o dono decide (chamado interno ou quadro do Fast/Gravacao) · prazo: a definir pelo dono · conclui: manual
- **Rotina/departamento:** Solicitacoes do colaborador com aprovacao, chamados internos (helpdesk), reserva de salas e banco de ideias - Departamento Pessoal e RH (autoatendimento)
- **Substitui no Bitrix:** Intranet / Feed (portal do colaborador); Tarefas / Helpdesk (SPA); Calendario + recursos (tipo sala vazio); lista 66 'Servico - Gravacao - Serigrafia' (faltava na doc)
- **Depende de:** 6 (A-06), 9 (A-09), 26 (A-26), 35 (A-35), 139 (B6-04), 140 (B6-05), 141 (B6-06)
- **Pronto quando:** Um chamado de teste aberto no portal aparece no quadro 'Atendimento interno' com o atendente da vez; um pedido de reembolso aparece como tarefa de aprovacao no quadro do DP e nao mais na fila unica; uma ideia aprovada gera a tarefa de implantacao; a decisao do dono sobre salas e sobre a lista 66 esta registrada.
- **Evidência:** tarefas200/sistemas-lote-3.json:366-424; PROCESSOS-BITRIX24-POR-SISTEMA.md:593


---

## Bloco B7 — Canais e assistentes: Zapp Web V2, Hello V3, Fator X V2, Fuxico V2 e Multiplixe V2

_Ligar os canais ao motor de tarefas: o Zapp como entrega de todo aviso e origem de tarefas da conversa (convergindo conversation_tasks para tarefas), o Hello como origem do lead por telefone e dos retornos agendados, o Fator X como fila de aprovacao humana e assistente por etapa, o Fuxico como gerador de follow-up do contato quente e o Multiplixe como trilhas e mentorias com prazo. A tela 'Minhas tarefas' em si fica no bloco A; aqui entram as rotinas de cada canal. Zapp ~2, Hello ~2, Fator X ~1, Fuxico ~1, Multiplixe ~1._

### 148. Ligar o atendimento do Zapp ao motor: SLA de primeira resposta, filas e carteira, linhas de WhatsApp e lead.criado  `B7-01`

**Sistema:** Zapp Web V2 · **Tipo:** regra · **Estado:** a construir

Hoje o Zapp mede o tempo de primeira resposta e vigia a conexão, mas o aviso morre na tela: quando o prazo estoura ou a linha cai, ninguém recebe uma tarefa com dono e prazo, e a conversa de número novo ainda vira lead no Bitrix. Esta etapa transforma cada estouro (SLA vermelho, linha caída, celular perdido, número banido, carteira transferida) em tarefa para o supervisor, o admin ou a TI, num quadro que o supervisor acompanha no War Room. Também troca a ponte que cria lead no Bitrix pelo evento lead.criado e coloca a captação interna pela conversa (P01-b, hoje no n8n) sob a regra 'o Singu vence'. Campanhas Talk X e Multiplix continuam fora do motor: não geram tarefa, só a confirmação do 1º disparo (etapa B7-02).

- **Quadro:** Atendimento Zapp — Alertas do canal e linhas de WhatsApp — Novo alerta (todo) → Em tratamento (doing) → Aguardando cliente ou TI (com motivo) (waiting) → Número em aquecimento (waiting) → Resolvido (done) → Descartado (cancelled)
- **Regra:** Conversa sem 1a resposta chega ao vermelho (30 min em horário comercial seg-sex 8h-18h); evento novo zapp.sla.estourado a registrar → Responder a conversa de {contato} parada há 30 min (ou redistribuir) · resp.: Supervisor da fila da conversa; atendente dono como coexecutor · prazo: 1 h útil; com 1 h sem resposta o motor manda e-mail ao supervisor (régua A-30) · conclui: por_evento (primeira mensagem enviada pelo atendente na conversa)
- **Regra:** 3 ou mais conversas no vermelho na mesma fila → Reforçar a fila {fila}: 3+ conversas fora do SLA · resp.: Admin do Zapp · prazo: 1 h útil · conclui: por_evento (fila volta a ter menos de 3 vermelhos)
- **Regra:** Conversa nova no número geral (fila única, RN-06) → Distribuir conversa nova do número geral · resp.: Coordenador comercial (papel); rodízio automático só nas filas internas Compras, Logística e Financeiro · prazo: 1 h útil (RN-16, prazo do lead) · conclui: por_evento (conversa atribuída a um atendente)
- **Regra:** singu.carteira.transferida (evento 40) → Robô reatribui as conversas abertas ao novo vendedor e cria 'Assumir conversas da carteira de {cliente}' · resp.: Vendedor dono da carteira lido do Singu (A-10) · prazo: 8 h úteis · conclui: manual
- **Regra:** Sonda de conexão chega ao Nível 1 (reconexão esgotada ou celular desvinculado) → Escanear de novo o QR da linha {linha} · resp.: TI (papel); admin do Zapp como coexecutor (só ele escaneia QR hoje) · prazo: 1 h útil; Nível 2 (> 1 h) avisa de hora em hora · conclui: por_evento (conexão restabelecida)
- **Regra:** Aparelho da linha desconectado há 10 min → Verificar aparelho da linha {linha} · resp.: TI (papel) · prazo: 1 h útil · conclui: por_evento (conexão restabelecida)
- **Regra:** Aparelho perdido ou roubado (informado pelo colaborador) → Derrubar a sessão e gerar QR novo da linha {linha} · resp.: TI (papel) · prazo: 1 h útil, prioridade urgente · conclui: manual com resultado
- **Regra:** Número banido → Parar as cadências e mover as conversas para a linha do setor · resp.: TI (papel); coordenador comercial como observador · prazo: 2 h úteis · conclui: manual
- **Regra:** Número novo cadastrado → Aquecer o número {linha} por 2 a 3 semanas antes de usar em campanha · resp.: TI (papel) · prazo: 15 dias úteis (fica na coluna 'Número em aquecimento') · conclui: manual
- **Regra:** Conversa de número que o Singu não conhece → Nenhuma tarefa no Zapp: publica lead.criado (origem=whatsapp) no lugar de crm.lead.add; a tarefa do 1o retorno nasce no dono do lead · resp.: Gestor comercial no sistema dono do lead (RN-06) · prazo: 1 h útil (RN-16) · conclui: por_evento no dono do lead
- **Regra:** Captação interna pela conversa (P01-b): IA lê a conversa e não acha empresa/contato com certeza nos 5 formatos de telefone → Conferir no Singu o cadastro sugerido pela IA para {contato} · resp.: Fila do Cadastro · prazo: 8 h úteis · conclui: por_evento (contato vinculado ao Singu)
- **Rotina/departamento:** Atendimento (Zapp): atendimento na caixa de entrada, distribuição por filas e carteira com rebalanceamento a cada 5 min, supervisão e War Room; Tecnologia e Sistemas: saúde da conexão e gestão das linhas de WhatsApp; Cadastro: captação interna pela conversa
- **Substitui no Bitrix:** Contact Center / Canal Aberto WhatsApp (Linha 44, Whatcrm) e o lead criado a partir da conversa (bitrix-api create_lead_from_conversation, ponte a desligar); n8n #2, #4-#7, #9, #243-245, #294-296 da captação interna
- **Depende de:** 8 (A-08), 9 (A-09), 10 (A-10), 11 (A-11), 14 (A-14), 17 (A-17), 23 (A-23), 30 (A-30), 34 (A-34)
- **Pronto quando:** Em ensaio: uma conversa sem resposta por 30 min em horário comercial cria a tarefa ao supervisor, que fecha sozinha quando o atendente responde; derrubar a linha de teste cria 'Escanear de novo o QR' para a TI; transferir a carteira no Singu move as conversas e cria a tarefa ao novo vendedor; uma conversa de número desconhecido publica lead.criado na outbox e nenhuma chamada crm.lead.add sai para o Bitrix.
- **Evidência:** tarefas200/sistemas-lote-2.json:18-62, 124-139, 204-229; tarefas200/rotinas-decisoes.json:913-931; tarefas200/rotinas-departamentos.json:93; tarefas200/rotinas-n8n.json:468-483; PROCESSOS-BITRIX24-POR-SISTEMA.md:530-534, 613; promo-tarefas sql/promo_tarefas_modelo.sql:317-349 (responsavel hoje só fixo/campo/fila)

### 149. Migrar as tarefas da conversa do Zapp para a tabela tarefas e ligar o Zapp como entregador de todos os avisos  `B7-02`

**Sistema:** Zapp Web V2 · **Tipo:** integracao · **Estado:** parcial

O Zapp já tem tarefas ligadas à conversa com lembrete (conversation_tasks), mas elas vivem numa tabela própria com status livre e não conversam com as tarefas dos outros sistemas. Esta etapa passa essas tarefas para a tabela tarefas do motor, faz 'Minhas tarefas' ler tudo de um lugar só, e cria as rotinas do canal: conversa vira tarefa, 'pode fechar' vira pedido de formalização, follow-up de pós-venda e mensagem agendada que falhou viram tarefa. O Zapp passa também a ser o único entregador dos avisos dos outros sistemas: consome os eventos tarefa.* e as faixas da régua de prazo e manda a mensagem pelo modelo do departamento. Talk X e Multiplix seguem como campanhas: não geram tarefa, exceto a aprovação do primeiro disparo.

- **Quadro:** Minhas tarefas (cópia editável no Zapp; tarefas pessoais com sistema_dono = zapp) — A fazer (todo) → Fazendo (doing) → Aguardando (com motivo) (waiting) → Concluída (done) → Cancelada (cancelled)
- **Regra:** Migração única: cada linha de conversation_tasks → Recriar como tarefa (sistema_dono = zapp, ref_tipo = conversa, ref_id, lembrar_em = remind_at, chave = client_task_id); status livre convertido para todo/doing/done · resp.: O mesmo assigned_to (ou o criador quando vazio) · prazo: Mantém o due_date original · conclui: manual
- **Regra:** Atendente usa 'Criar tarefa' numa mensagem da conversa (promessa ao cliente) ou 'Criar tarefa para... outro time' → {texto da promessa} para {contato}, com link para a conversa · resp.: O próprio atendente ou a fila do time de destino (replicar; chave = conversa + mensagem + destino + texto) · prazo: Prazo escolhido na hora; sem prazo vai para a fila do time · conclui: manual
- **Regra:** Cliente escreve 'pode fechar' no WhatsApp (zapp.aceite.intencao; WhatsApp só gera intenção, RN-24) → Pedir ao cliente o e-mail corporativo de formalização · resp.: Closer dono da conversa (carteira, A-10) · prazo: A definir pelo dono (a doc não fixa; sugestão 2 h úteis) · conclui: por_evento (formalização por e-mail registrada no dono do orçamento)
- **Regra:** Conversa encerrada com resultado 'Requer follow-up' (pós-venda) → Fazer follow-up com {contato} · resp.: Atendente/CS que encerrou · prazo: Data escolhida no encerramento (a doc não fixa padrão) · conclui: manual
- **Regra:** Resposta de CSAT/NPS capturada com nota de detrator (melhoria própria) → Tratar a insatisfação de {contato} · resp.: Atendente/CS da conversa; supervisor como observador · prazo: A definir pelo dono · conclui: manual com resultado
- **Regra:** Mensagem agendada ou enviada fica em failed ou awaiting_manual (sem recibo) → Conferir a mensagem para {contato} que não confirmou envio · resp.: Quem agendou ou enviou · prazo: 4 h úteis · conclui: manual
- **Regra:** tarefa.criada/atualizada/concluida/cancelada/reaberta/atrasada (evento 46) e faixas da régua (D-2, hoje, vencido, +2, +3, +10/15/30) → Nenhuma tarefa nova: o gateway atualiza 'Minhas tarefas' e envia o aviso pelo modelo do departamento (Compras, Logística, Financeiro, Comercial); aviso interno fora do expediente vai para a próxima hora útil · resp.: Responsável da tarefa; coordenador e direção conforme a faixa · prazo: Aviso a cada minuto (notify_due_tasks) · conclui: robo
- **Regra:** Supply pede 'Enviar comprovante ao fornecedor pelo Zapp' (regra 2 do anexo de tarefas) → Enviar o comprovante ao fornecedor (uma vez) pelo modelo de Compras · resp.: Comprador (papel) no Supply · prazo: Conforme a regra do Supply · conclui: por_evento (mensagem.status = entregue)
- **Regra:** Rascunho de campanha Talk X ou disparo Multiplix pronto para o 1o envio → Aprovar o primeiro disparo da campanha {nome} · resp.: Admin ou supervisor do Zapp (nunca quem montou) · prazo: A definir pelo dono · conclui: manual (decisão registrada, A-26)
- **Rotina/departamento:** Todos (Minhas tarefas); Atendimento: conversa -> tarefa, 'pode fechar', mensagens agendadas, pós-venda CSAT/NPS; Compras, Logística, Financeiro e Comercial: modelos de aviso; contexto Singu + Champions ao lado da conversa (DD-47) só leitura com 'Abrir no sistema'
- **Substitui no Bitrix:** Processos manuais (BizProc) 4556 e 4566 (WhatsApp ao contato e ao contato do fornecedor pelo app Whatcrm, linha 44) e 4602 (e-mail do CRM ao contato, com anexo); planilha de modelos de WhatsApp do projeto Bitrix 2026; Canal Aberto; Bitrix CRM Marketing (disparos) para Talk X e Multiplix
- **Depende de:** 1 (A-01), 10 (A-10), 18 (A-18), 26 (A-26), 29 (A-29), 30 (A-30), 37 (A-37), 148 (B7-01)
- **Pronto quando:** Depois da migração a contagem de conversation_tasks abertas é igual à de tarefas com sistema_dono = zapp e o adaptador de conversation_tasks sai de uso; criar tarefa numa mensagem aparece em 'Minhas tarefas' com link para a conversa; 'pode fechar' cria a tarefa ao closer; uma tarefa atrasada no Supply chega como aviso de WhatsApp pelo modelo de Compras; o 1o disparo de uma campanha fica parado até a aprovação de um supervisor.
- **Evidência:** tarefas200/sistemas-lote-2.json:63-123, 159-203; tarefas200/rotinas-kanban-automacao.json:245-280; tarefas200/motor-promo-tarefas.md:15, 103, 140-150, 170-172, 192; promo-tarefas src/adapters/supabaseConversationTasks.ts:1-11; PROCESSOS-BITRIX24-POR-SISTEMA.md:534

### 150. Fazer o Hello publicar lead.criado só para número desconhecido e redirecionar o ramal do ausente  `B7-03`

**Sistema:** Hello V3 · **Tipo:** evento · **Estado:** a construir

A telefonia é o que mais funciona no Bitrix hoje (1.768 ligações desde 01/11 e um lead para cada número desconhecido), por isso é a exceção no corte: as 5 linhas ficam no Bitrix até a portabilidade (D29). Esta etapa prepara a troca: o Hello deixa de chamar crm.lead.add e passa a publicar lead.criado (origem=telefone) só quando o Singu não conhece o número; número conhecido vira só registro de interação de voz, sem tarefa. A ligação perdida de cliente da carteira vira tarefa de retorno, o ramal de quem está ausente vai para o substituto, e o discador de campanha e o SAC por voz não criam tarefa sozinhos. O Hello não tem quadro próprio (DD-88): as tarefas nascem no dono do lead ou no 'Minhas tarefas'.

- **Regra:** Ligação recebida de número que o Singu não conhece (RN-06) → Nenhuma tarefa no Hello: publica lead.criado (origem=telefone); o dono do lead cria 'Distribuir lead novo' e o 1o retorno · resp.: Gestor comercial (papel) no dono do lead · prazo: 1 h útil (RN-16; vale 1 h contra os 8 h/24 h do Champions) · conclui: por_evento no dono do lead (lead atribuído e retornado)
- **Regra:** Ligação recebida de número conhecido (completed) → Nenhuma tarefa: publica ligacao.finalizada = interacao.registrada canal voz ao Singu e ao Champions (DD-45) · resp.: — · prazo: — · conclui: robo
- **Regra:** Ligação de cliente da carteira termina em missed ou abandoned (melhoria própria) → Retornar a ligação perdida de {contato} · resp.: Vendedor dono da carteira lido do Singu (A-10); sem dono, fila do time comercial · prazo: 1 h útil · conclui: por_evento (ligação de saída completada para o mesmo número)
- **Regra:** funcionario.ausencia / colaborador.* do DP V3 (evento 39) → Nenhuma tarefa: robô redireciona o ramal ao substituto durante a ausência · resp.: Substituto registrado no DP V3 · prazo: — · conclui: robo
- **Regra:** Atendente de pós-venda/SAC usa 'Criar tarefa' durante a ligação → {assunto do cliente} — pedido {pedido_id} · resp.: Fila do time dono do assunto (pós-venda/CS) · prazo: Prazo do time de destino · conclui: manual
- **Regra:** Contato do discador de campanha atendido com pedido de retorno → Gera um retorno agendado (regra de B7-04); o resto da fila do discador não vira tarefa · resp.: Atendente que fez a ligação · prazo: Data combinada · conclui: por_evento (ver B7-04)
- **Rotina/departamento:** Comercial (vendedores, SDR) e Recepção: atender ligação recebida e captação por telefone; discador de campanha (supervisor configura); pós-venda/SAC por voz; ramal de colaborador ausente (DP V3)
- **Substitui no Bitrix:** Telefonia do Bitrix24 (5 linhas Fale Fácil; conector SIP com roteamento, ramal, caixa postal, encaminhar ao responsável do CRM) e o lead criado por ligação (10.293 dos 19.872 leads); register_call com CRM_CREATE=1 a desligar só depois da portabilidade
- **Depende de:** 8 (A-08), 10 (A-10), 14 (A-14), 17 (A-17), 148 (B7-01)
- **Pronto quando:** Em ambiente de teste: ligação de número novo publica um lead.criado na outbox e nenhuma chamada crm.lead.add; ligação de número conhecido publica só interacao.registrada e não cria tarefa; ligação perdida de cliente da carteira cria a tarefa ao vendedor, que fecha sozinha quando ele liga de volta; registrar ausência no DP V3 desvia o ramal para o substituto.
- **Evidência:** tarefas200/sistemas-lote-2.json:246-275, 293-345, 375-384; PROCESSOS-BITRIX24-POR-SISTEMA.md:16, 530-534, 613

### 151. Transformar os retornos agendados do Hello em tarefas com data e criar a rotina de qualidade e coaching  `B7-04`

**Sistema:** Hello V3 · **Tipo:** rotina · **Estado:** a construir

O Hello já guarda retornos agendados ('ligar de volta' com atendente, data e prioridade), mas eles ficam numa lista própria que ninguém vê fora dele. Esta etapa faz cada retorno virar tarefa com data no 'Minhas tarefas', que fecha sozinha quando a ligação acontece. A gestão da equipe (escuta, scorecard de qualidade, coaching semanal, escalas e trocas de turno) vira tarefa recorrente ou de aprovação do supervisor. As partes que repetem outros sistemas (caixa de entrada omnichannel, que é do Zapp, e CRM paralelo com cadências, que são do Champions) não geram tarefa, para não ter a mesma tarefa duas vezes; desligar essas telas é decisão do dono.

- **Quadro:** Atendimento por voz — Retornos e qualidade — Agendado (todo) → Ligando (doing) → Sem resposta — nova tentativa (waiting) → Retornado (done) → Cancelado (cancelled)
- **Regra:** Retorno agendado criado (scheduled_callbacks, status pending) → Ligar de volta para {contato} às {scheduled_at} · resp.: Atendente designado (campo assigned_agent) · prazo: Prazo = scheduled_at (prazo_campo); prioridade copiada · conclui: por_evento (ligação de saída completada para o mesmo número; chave = telefone + data do retorno)
- **Regra:** IA resume a ligação e sugere próximos passos → Atendente confirma cada sugestão antes de virar tarefa (nada é criado sozinho) · resp.: Atendente da ligação · prazo: Prazo escolhido na confirmação · conclui: manual
- **Regra:** Recorrência semanal (plano de coaching gerado pela IA) → Sessão de coaching com {atendente} · resp.: Supervisor do atendente (chefe imediato, A-08) · prazo: Até o fim da semana · conclui: manual com resultado
- **Regra:** Scorecard de qualidade abaixo da meta (manual ou automático por IA) → Ouvir a ligação {id} e dar retorno ao atendente · resp.: Supervisor do atendente · prazo: A definir pelo dono · conclui: manual
- **Regra:** Pedido de folga ou troca de turno → Aprovar a troca de turno/folga de {atendente} · resp.: Supervisor (sem autoaprovação) · prazo: A definir pelo dono · conclui: manual (decisão registrada, A-26)
- **Regra:** Alerta de fila, espera ou chamada (queue-metrics-check) → Só aviso ao supervisor, sem tarefa, salvo alerta que persiste por 1 h · resp.: Supervisor · prazo: 1 h útil quando vira tarefa · conclui: por_evento (métrica volta ao normal)
- **Regra:** Conversa na caixa de entrada omnichannel do Hello ou passo de cadência/negócio no CRM paralelo → Nenhuma tarefa (conversa escrita é do Zapp; cadência e negócio são do Champions) · resp.: — · prazo: — · conclui: robo
- **Rotina/departamento:** Comercial: negociação e follow-up por voz com retornos agendados; Supervisão de atendimento: filas, escuta, qualidade, coaching, escalas e ranking
- **Substitui no Bitrix:** Gravação e avaliação de ligações da telefonia do Bitrix24; nenhuma SPA ou robô (melhoria própria nos retornos e no coaching)
- **Depende de:** 1 (A-01), 8 (A-08), 23 (A-23), 26 (A-26), 32 (A-32), 34 (A-34), 150 (B7-03)
- **Pronto quando:** Agendar um retorno no Hello cria a tarefa com a mesma data no 'Minhas tarefas' do atendente, e completar a ligação para esse número leva a tarefa a 'Retornado' sem clique; toda segunda o supervisor vê uma tarefa de coaching por atendente; conversas da caixa omnichannel e passos de cadência do Hello não criam nenhuma tarefa.
- **Evidência:** tarefas200/sistemas-lote-2.json:254, 276-292, 319-333, 346-384

### 152. Trazer a fila de aprovação do Fator X para tarefas de aprovação e ligar os agentes como assistentes da tarefa  `B7-05`

**Sistema:** Fator X V2 · **Tipo:** aprovacao · **Estado:** a construir

O Fator X já tem fila de aprovação humana (/approvals), mas ela só existe dentro dele e não tem dono nem prazo. Esta etapa faz cada pedido de aprovação de um agente virar tarefa de aprovação no motor, para a pessoa que executa aquela etapa, e o agente só segue depois da decisão. Os agentes planejados por etapa (Closer, Cotador, Comprador, Fretes, QA, CS, Recrutador) passam a ser disparados pela tarefa do motor, não pelo Bitrix, e ajudam quem executa sem concluir sozinhos tarefa com trava de dinheiro, NF ou cliente. O espelho do CRM do Bitrix e as cadências do Fator X são desligados, e o orçamento de IA estourado vira tarefa para a TI.

- **Quadro:** Fator X — Publicação de agentes e aprovações de IA — Rascunho (backlog) → Configurado (todo) → Em teste / staging (doing) → Em revisão (aguarda aprovação) (waiting) → Em produção / monitorando (done) → Aposentado (cancelled)
- **Regra:** Agente entra em 'review' no ciclo de publicação → Revisar e aprovar o agente {nome} para produção · resp.: workspace_admin (TI/Diretoria), nunca o agent_editor que montou · prazo: A definir pelo dono · conclui: manual (decisão registrada; aprovado move para produção, reprovado volta a configurado)
- **Regra:** Agente pede aprovação humana (/approvals) → Aprovar ação do agente {nome}: {resumo} · resp.: Papel de quem executa a etapa (ex.: gestor comercial no desconto acima de 15%) · prazo: SLA da regra da etapa (ex.: 2 h úteis no desconto, RN-04) · conclui: manual (decisão registrada; robô do agente retoma ou para, A-26)
- **Regra:** Tarefa de um tipo com agente configurado é criada (ex.: cotação, cotação de frete, inspeção antes de expedir) → Nenhuma tarefa nova: o agente da etapa prepara um rascunho no cartão; botão 'Pedir ao assistente' · resp.: Quem executa a tarefa · prazo: — · conclui: manual (o agente nunca conclui tarefa com trava; trava-K7)
- **Regra:** Bot de sistema (Lia, vale, atendimento inicial, respostas de cadência) não sabe responder ou o telefone não confere no DP V3/Singu → Assumir a pergunta de {colaborador ou cliente} que o bot não respondeu · resp.: Fila do departamento do assunto (Lia: Financeiro) · prazo: 30 min em horário comercial (mesmo SLA de primeira resposta do Zapp) · conclui: por_evento (resposta humana enviada)
- **Regra:** Consumo de IA chega a 80% do orçamento → Revisar consumo de IA e prioridades de corte · resp.: TI (papel) · prazo: 8 h úteis · conclui: manual
- **Regra:** Consumo chega a 100% → Corte aplicado na ordem: 4º relatórios, 3º cadência e marketing, 2º classificação, 1º atendimento transacional; decidir reforço · resp.: TI (papel); usuário avisado · prazo: 1 h útil, prioridade urgente · conclui: manual
- **Regra:** Evento do Bitrix (bitrix24-webhook) ou passo de cadência com canal 'task' → Nenhuma: espelho do CRM do Bitrix, crm_activities 'task' e o conector que cria tarefa no Bitrix são desligados · resp.: — · prazo: — · conclui: robo
- **Rotina/departamento:** TI/Diretoria: ciclo de publicação de agentes e orçamento de IA; todos os departamentos: fila de aprovação humana e assistentes por etapa; Financeiro: Lia; RH: vale e recrutamento
- **Substitui no Bitrix:** Robôs/BizProc e CoPilot do Bitrix; agentes disparados por evento do Bitrix (bitrix24-webhook + agent_routing_config); CRM espelhado do Bitrix; n8n 106 (chatbot comercial com IA ligado ao Bitrix24, principal antecessor dos bots) e n8n #66, #83-85 da Lia
- **Depende de:** 8 (A-08), 19 (A-19), 20 (A-20), 26 (A-26), 28 (A-28), 149 (B7-02)
- **Pronto quando:** Um pedido em /approvals aparece como tarefa de aprovação para o papel certo, com prazo, e o agente só continua depois da decisão gravada; quem montou o agente não consegue aprovar a própria publicação; desligar o espelho deixa zero chamadas ao bitrix24-webhook; simular 80% do orçamento cria a tarefa para a TI.
- **Evidência:** tarefas200/sistemas-lote-3.json:582-684; tarefas200/rotinas-n8n.json:292-305; tarefas200/regras.json:11, 29

### 153. Fazer os sinais do Fuxico (abertura, clique, e-mail que voltou, assinatura) acelerarem a tarefa de follow-up do closer, sem criar tarefa em dobro  `B7-06`

**Sistema:** Fuxico V2 (publica os sinais) e Champions (dono da regra de follow-up da proposta) · **Tipo:** evento · **Estado:** a construir

Hoje o Fuxico avisa o vendedor na hora em que o cliente abre a proposta ou clica no link, mas o aviso some se ele não estiver olhando, e o contato fica parado na ponte com o Bitrix. Com esta etapa, o Fuxico passa a publicar abertura, clique, e-mail que voltou e assinatura recusada como eventos. O Champions, que já é dono do follow-up da proposta (4 h/24 h/48 h, RN-05), usa esses eventos para subir para urgente a tarefa de follow-up que já existe e trazer o prazo para 4 h úteis. Ele só cria tarefa nova quando não há nenhuma aberta para aquele orçamento. Assim o closer liga para o cliente quente na hora certa, sem ganhar duas tarefas iguais. O pedido de titular LGPD continua entrando pelo Singu, e o Fuxico só cumpre a parte dele.

- **Regra:** email.aberto / email.clicado deixam o contato 'quente' pelo lead scoring (limite a definir pelo dono, ex.: 3 aberturas ou clique na proposta em 24 h) → Se já existe a tarefa 'Fazer follow-up do orçamento {orcamento}' aberta: ela vira prioridade urgente, o prazo cai para 4 h úteis e entra a nota 'abriu {n} vezes'. Se não existe: cria 'Ligar para {contato}: abriu a proposta {n} vezes' (chave = orçamento, então nunca nasce duas vezes) · resp.: Closer dono do orçamento (carteira lida do Singu, A-10) · prazo: 4 h úteis (1ª faixa do follow-up de proposta, RN-05) · conclui: por_evento (interacao.registrada do mesmo contato: ligação no Hello ou resposta por e-mail)
- **Regra:** E-mail da proposta volta (report-bounce no Fuxico; evento email.devolvido a registrar) → Corrigir no Singu o e-mail de {contato}: a proposta {orcamento} não chegou · resp.: Closer dono do orçamento · prazo: 8 h úteis · conclui: por_evento (contato.atualizado do Singu com e-mail novo; cadastro só no Singu, trava-K1)
- **Regra:** Pedido de assinatura vira declined ou expired → Retomar a assinatura do documento {doc} com {contato} · resp.: Closer que enviou o documento · prazo: 8 h úteis · conclui: por_evento (pedido de assinatura completed)
- **Regra:** Pedido de titular LGPD aberto no Singu chega ao Fuxico. Se o titular pedir direto pelo Fuxico, um robô registra o pedido no Singu primeiro e não cria tarefa no Fuxico → Cumprir no Fuxico o pedido de titular de {contato} (exportar ou apagar rastreios e consentimentos) e devolver o registro ao Singu · resp.: TI (papel) · prazo: Dentro dos 15 dias contados da abertura do pedido no Singu · conclui: por_evento (pedido LGPD do Fuxico em completed; chave = id do pedido no Singu)
- **Regra:** Descadastro pelo cliente → Nenhuma tarefa: robô grava o consentimento revogado no Singu · resp.: — · prazo: — · conclui: robo
- **Regra:** orcamento.enviado com rastreio, ou abertura/clique registrados → Nenhuma tarefa: publica interacao.registrada canal e-mail ao Singu e ao Champions (DD-45); a ponte bitrix24-sync (crm.activity.add) é desligada · resp.: — · prazo: — · conclui: robo
- **Rotina/departamento:** Comercial (closers): envio rastreado de proposta, alertas de abertura e clique, follow-up do contato quente dentro da tarefa de follow-up do Champions, lead scoring (define a prioridade), assinatura de documento. Tecnologia e Sistemas: pedido de titular LGPD (entra pelo Singu). Sequências, massa, lote e A/B ficam escondidas e não geram tarefa até existir envio real. Quem envia o e-mail 1-a-1 (Zapp ou Fuxico/Gmail) é decisão pendente do dono.
- **Substitui no Bitrix:** Rastreio de e-mail do CRM do Bitrix24 e atividade 'e-mail aberto' na linha do tempo do contato (crm.activity.add via bitrix24-sync, ponte a remover)
- **Depende de:** 10 (A-10), 14 (A-14), 17 (A-17), 29 (A-29), 149 (B7-02), 150 (B7-03)
- **Pronto quando:** Em ensaio: com uma tarefa de follow-up do orçamento de teste já aberta no Champions, abrir a proposta 3 vezes deixa essa mesma tarefa urgente, com prazo de 4 h úteis, e não cria outra. Sem tarefa aberta, nasce uma só 'Ligar para...', que vai a concluída quando o closer liga pelo Hello. Um e-mail devolvido cria a tarefa de corrigir o cadastro no Singu. Um pedido LGPD aberto no Singu cria uma única tarefa para a TI no Fuxico. Nenhuma chamada do bitrix24-sync sai do Fuxico.
- **Evidência:** tarefas200/sistemas-lote-4.json:815-934 (rotinas e lacunas do Fuxico; 924: lembretes não viram tarefa no Champions/Zapp; 928: ponte bitrix24-sync a remover); tarefas200/regras.json:7 (DD-45), 12 (RN-05), 29 (trava-K1); tarefas200/rotinas-decisoes.json:400-417 (follow-up do orçamento é do Champions, 4 h/24 h/48 h); tarefas200/rotinas-departamentos.json:94 (LGPD entra pelo Singu, TI, 15 dias); promo-tarefas contratos/registro.json (não há evento email.* nem do Fuxico)

### 154. Dar prazo às trilhas e mentorias do Multiplixe e criar a integração do vendedor novo e os ritos do SDR como tarefas  `B7-07`

**Sistema:** Multiplixe V2 · **Tipo:** rotina · **Estado:** decisão pendente do dono

O Multiplixe já tem cursos, trilhas, certificados, playbooks e pedidos de mentoria, mas nada tem prazo nem dono: o vendedor novo aprende quando puder e o pedido de mentoria fica parado. Esta etapa faz a admissão de um vendedor no DP V3 abrir a trilha de integração com tarefas para a TI, o coordenador comercial, a direção e o próprio aluno, com prazo e cobrança de atraso ao gestor. Pedido de mentoria vira tarefa para o mentor, e os ritos do SDR (1:1 semanal, treino mensal, escuta de ligações) viram tarefas recorrentes. Antes de construir, o dono precisa decidir quem é dono do treinamento: a doc aponta Multiplixe, People Hub V2 e DP V3, e põe a SPA 1616 'Treinamento' no DP V3.

- **Quadro:** Treinamento — Trilhas, integração e mentorias — Atribuída (todo) → Em andamento (doing) → Aguardando mentor ou avaliação (waiting) → Concluída com certificado (done) → Dispensada (cancelled)
- **Regra:** colaborador.criado do DP V3 com cargo de vendedor/closer/SDR → Preparar CRM e agenda, Gmail, telefonia, ramal, rede e acessos de {colaborador} · resp.: TI (papel) · prazo: 8 h úteis antes do primeiro dia (a confirmar pelo dono) · conclui: manual com checklist
- **Regra:** Mesmo evento → Treinar {colaborador} em atendimento por chat e telefone · resp.: Coordenador comercial (papel) · prazo: A definir pelo dono · conclui: manual
- **Regra:** Mesmo evento → Apresentar quem somos, público-alvo, fornecedores, nicho e colaboradores a {colaborador} · resp.: Direção (papel) · prazo: A definir pelo dono · conclui: manual
- **Regra:** Trilha ou curso atribuído com prazo (inclui a trilha de integração) → Concluir a trilha {trilha} · resp.: O aluno; atraso sobe ao chefe imediato pela régua (A-30) · prazo: Prazo da trilha (prazo_campo) · conclui: por_evento (certificado.emitido, quiz final >= 90%)
- **Regra:** Playbook de vendas publicado ou atualizado → Estudar o playbook {nome} · resp.: Vendedores do time (fila) · prazo: A definir pelo dono · conclui: por_evento (curso.concluido do playbook)
- **Regra:** Avaliação de habilidade com nota abaixo da meta → Montar plano de reforço para {colaborador} em {habilidade} · resp.: Chefe imediato (A-08) · prazo: A definir pelo dono · conclui: manual
- **Regra:** Pedido de mentoria criado (mentorship_requests) → Atender o pedido de mentoria de {colaborador}: {tema} · resp.: Mentor indicado; sem indicação, chefe imediato do aluno · prazo: A doc não diz; a definir pelo dono · conclui: manual com resultado
- **Regra:** Recorrência semanal → 1:1 semanal com o SDR {nome} · resp.: Direção (papel) · prazo: Até o fim da semana · conclui: manual
- **Regra:** Recorrência mensal (sábado de manhã) → Treinamento mensal do time de SDR · resp.: Direção (papel); coordenador comercial como coexecutor · prazo: Data fixa do mês · conclui: manual
- **Regra:** Recorrência semanal → Ouvir ligações do SDR {nome} para corrigir e treinar (gravações do Hello) · resp.: Supervisor de atendimento (papel) · prazo: Até o fim da semana · conclui: manual
- **Regra:** weekly-admin-digest (semanal) → Nenhuma tarefa: resumo aos admins com trilhas atrasadas e mentorias abertas, entregue pelo Zapp · resp.: Admin do Multiplixe · prazo: — · conclui: robo
- **Rotina/departamento:** RH/Gestão: onboarding e integração do vendedor novo, cursos e trilhas com certificado, playbooks, avaliações, pedidos de mentoria, resumo semanal aos admins; Comercial - SDR: treinamento e ritos (1:1 semanal, treino mensal no sábado, escuta de ligações)
- **Substitui no Bitrix:** Aulas de integração do vendedor hoje no Bitrix; SPA 1616 'Treinamento' (RH | Gestão de Talentos), vazia e não configurada
- **Depende de:** 8 (A-08), 17 (A-17), 29 (A-29), 30 (A-30), 32 (A-32), 34 (A-34), 151 (B7-04)
- **Pronto quando:** Com o dono do treinamento decidido: admitir um vendedor de teste no DP V3 cria as 3 tarefas de integração e a trilha com prazo para o aluno; emitir o certificado conclui a tarefa da trilha sozinha; um pedido de mentoria aparece para o mentor; toda segunda existem as tarefas de 1:1 e de escuta para cada SDR.
- **Evidência:** tarefas200/sistemas-lote-4.json:412-506; tarefas200/rotinas-departamentos.json:20, 28


---

## Bloco B8 — Sites, portais, apoio e rotina da diretoria: Brindes Sicoob V2, Promo Brindes V1/Premium, Brindes Web V1, Sentinela V2, Visao V2, Promo Hub, Cerebro, hermes-promo, Ideias e Diretoria

_Dar casa no motor de tarefas aos sistemas fora da jornada principal que tem fila de trabalho humano (portal Sicoob com aprovacao interna e kanban de pedidos; back-office dos sites; moderacao do BrindesHub; alertas do Sentinela e do Visao) e as rotinas transversais da diretoria (agenda diaria, rotina do Diretor, aprovacoes e excecoes, alertas programados). Sistemas sem rotina de tarefas (Promo Hub prototipo, Cerebro, hermes-promo, Ideias) ficam agrupados em 1 etapa de decisao. Sicoob ~3, sites ~2, BrindesHub ~1, Sentinela+Visao ~1, sem rotina ~1, Diretoria ~1._

### 155. Levar a entrada de usuarios e o orcamento do portal Sicoob para o quadro Orcamentos Sicoob  `B8-01`

**Sistema:** Brindes Sicoob V2 (promo-tarefas copiado no portal) · **Tipo:** kanban · **Estado:** a construir

Hoje o portal mostra o orcamento num kanban de status copiado do Gifts e lembra o follow-up por um cron proprio, sem dono nem prazo visivel. Com esta etapa, cada orcamento ganha uma tarefa com responsavel no quadro Orcamentos Sicoob: convite de usuario, aprovacao de desconto, follow-up, aprovacao com assinatura pelo cliente, conversao em pedido e recompra. O vendedor da carteira Sicoob passa a ver a lista do que tem para fazer, e o supervisor ve o que esta parado. Os eventos do portal (orcamento enviado, aprovado, recusado, expirado, pedido criado) precisam ser registrados no contrato, porque hoje nao existem.

- **Quadro:** Orcamentos Sicoob — Rascunho / Revisao (backlog) → Desconto em aprovacao (waiting) → Enviado ao cliente (waiting) → Em follow-up (visualizado) (doing) → Aprovado pelo cliente - converter (doing) → Convertido em pedido (done) → Recusado / Expirado (motivo obrigatorio) (cancelled)
- **Regra:** Gestor do lado Sicoob pede acesso para novo usuario do PA ou da Singular → Convidar usuario (/gestor/convites) · resp.: Gestor Singular do escopo; admin Promo como reserva · prazo: a definir pelo dono (fonte nao informa) · conclui: por_evento: convite aceito em /convite/:token
- **Regra:** Orcamento salvo com desconto acima da alcada do vendedor (discount_approval_requests) → Aprovar ou recusar o desconto com motivo · resp.: Supervisor comercial (gestao comercial Sicoob), por alcada de valor (A-27), sem autoaprovacao · prazo: a definir pelo dono · conclui: por_evento: decisao registrada na tarefa de aprovacao (A-26)
- **Regra:** orcamento_portal.enviado (status sent, e-mail quote_sent) → Fazer follow-up do orcamento enviado · resp.: Vendedor dono da carteira Sicoob (A-10) · prazo: a definir pelo dono (cron quote-followup-reminders nao tem prazo documentado) · conclui: por_evento: cadencia para quando chega orcamento_portal.aprovado, recusado ou expirado (A-32)
- **Regra:** orcamento_portal.aprovado (cliente assinou no link publico: nome, documento, desenho, IP) → Converter o orcamento aprovado em pedido Sicoob · resp.: Vendedor dono do orcamento; supervisor como reserva · prazo: a definir pelo dono · conclui: por_evento: pedido_portal.criado (sicoob_orders em pending)
- **Regra:** orcamento_portal.recusado ou orcamento_portal.expirado (validade 00:00) → Registrar o motivo da recusa ou da expiracao · resp.: Vendedor dono do orcamento · prazo: a definir pelo dono · conclui: manual, com motivo de lista fechada (A-04)
- **Regra:** Manual: vendedor ou gestor abre pedido antigo → Oferecer recompra a partir de pedido antigo (sicoob-reorder) - modelo de tarefa · resp.: Vendedor dono da carteira Sicoob · prazo: a definir pelo dono · conclui: por_evento: novo orcamento_portal criado a partir do pedido antigo
- **Rotina/departamento:** Comercial - carteira Sicoob (vendedor, supervisor) e gestores do lado Sicoob (Gestor Singular, Gestor de Compras)
- **Substitui no Bitrix:** Funil de Negocios (deals) da carteira Sicoob na fase orcamento/pedido, alimentado pelo sync-quote-bitrix via n8n (desligado em 28/11/2026); funil/SPA especifico NAO VERIFICADO; cartao RB-209 (desligar ponte Bitrix)
- **Depende de:** 1 (A-01), 2 (A-02), 4 (A-04), 10 (A-10), 13 (A-13), 17 (A-17), 26 (A-26), 27 (A-27), 32 (A-32), 33 (A-33)
- **Pronto quando:** No portal de teste: enviar um orcamento cria a tarefa de follow-up para o vendedor da carteira na coluna Enviado ao cliente; o cliente assinar move a tarefa para Aprovado e cria 'Converter em pedido'; criar o pedido conclui a tarefa sozinho; recusa sem motivo e bloqueada; desconto acima da alcada abre tarefa de aprovacao para o supervisor; o cron quote-followup-reminders esta desligado.
- **Evidência:** sistemas-lote-5.json:309-312,315-327,341-370,371-387,388-405,549-560; sistemas-lote-5.json:567-571 (alcada desligada, desconto em R$ fura alcada); rotinas-jornada-1.json:84-104 (P04, entrega do portal Sicoob, saida ao Bitrix desligada 28/11); motor-promo-tarefas.md:57,164; promo-tarefas sql/promo_tarefas_modelo.sql:303-311,944-1009

### 156. Trocar o aviso de aprovacao do pedido Sicoob pela cadeia de aprovacao com verba, alcada e delegacao  `B8-02`

**Sistema:** Brindes Sicoob V2 (promo-tarefas copiado no portal) · **Tipo:** aprovacao · **Estado:** a construir

Hoje o pedido Sicoob já tem estados de aprovação no portal (pedir, aguardando, confirmado, rejeitado, escalado) e um quadro de aprovação copiado do Gifts. Mas o aprovador só fica sabendo por e-mail ou Slack, enviados por um robô que roda a cada minuto (quase 43 mil envios), e não existe tarefa com dono e prazo. Com esta etapa, cada pedido vira uma tarefa de aprovação que segue a cadeia: quem pediu; depois o Gestor Singular ou o Gestor de Compras, conforme a verba do PA e a alçada; e, acima da alçada, a alçada superior (Diretoria). As delegações são respeitadas. A verba mensal do PA e os centros de custo ganham uma tarefa repetida todo mês para o planejamento. Efeito: decisão registrada, prazo visível e nenhum pedido esquecido.

- **Quadro:** Aprovacao de pedidos Sicoob — Pedir aprovacao (todo) → Em aprovacao na Singular / Compras (waiting) → Escalado a alcada superior (Diretoria) (waiting) → Confirmado (done) → Rejeitado (volta a rascunho) (cancelled)
- **Regra:** pedido_portal.criado (sicoob_orders em pending) → Pedir aprovacao do pedido (request_sicoob_order_approval) · resp.: Gerente de PA ou Comprador PAC que criou o pedido · prazo: a definir pelo dono · conclui: por_evento: pedido_portal.aprovacao_solicitada
- **Regra:** pedido_portal.aprovacao_solicitada (waiting_approval) → Aprovar ou rejeitar o pedido conforme saldo livre da verba do PA e alcada · resp.: Gestor Singular (comprador_singular) ou Gestor de Compras do escopo; delegado ativo de /gestor/delegacoes quando houver (A-07); alcada por valor sem autoaprovacao (A-27) · prazo: a definir pelo dono · conclui: por_evento: decisao registrada (A-26); confirmado ou rejeitado com motivo
- **Regra:** Valor acima da alcada do aprovador (escalated_to_board) → Decidir pedido escalado · resp.: Papel 'alcada superior (Diretoria)' do portal, como 2o passo da cadeia (A-28); se e a diretoria da cooperativa ou da Promo: NAO VERIFICADO · prazo: a definir pelo dono · conclui: por_evento: decisao registrada; retoma a cadeia
- **Regra:** Agenda fixa mensal: ultimo dia util antes da competencia → Planejar e ajustar verba do PA e centros de custo (/gestor/verbas, /admin/verbas) · resp.: Gestor do lado Sicoob (verbas); admin Promo para cadastros · prazo: ate o 1o dia util da competencia · conclui: manual, com resultado obrigatorio (A-06)
- **Regra:** Aviso de aprovacao com falha de entrega na fila → Reconciliar aviso de aprovacao falho (/admin/sicoob/notificacoes) · resp.: Supervisor comercial (Promo) · prazo: a definir pelo dono · conclui: por_evento: reenvio entregue; some quando os avisos passarem pelo Zapp (A-29)
- **Rotina/departamento:** Compras das cooperativas Sicoob (Gerente PA, Comprador PAC, Gestor Singular, Gestor de Compras) com apoio do Comercial Promo (supervisor)
- **Substitui no Bitrix:** nenhuma (melhoria própria); substitui o robô de avisos de aprovação de 1 em 1 minuto do próprio portal. A cadeia usa a aprovação em sequência do Bloco A. No Bitrix, aprovação só aparecia nas listas 19-27, nas cadeias de férias e de empréstimo e nos 2 robôs de pagamento acima de R$ 3.000 (1270/1272; teto e aprovador revogados pela DD-43).
- **Depende de:** 155 (B8-01), 7 (A-07), 8 (A-08), 26 (A-26), 27 (A-27), 28 (A-28), 29 (A-29), 32 (A-32)
- **Pronto quando:** Num pedido de teste: pedir aprovação cria a tarefa para o Gestor Singular do PA (ou para o delegado ativo); um pedido acima da alçada só abre o 2º passo, para a alçada superior, depois que o 1º termina; ninguém aprova o próprio pedido; rejeitar exige motivo e devolve o pedido a rascunho; no último dia útil antes do mês da verba, cada gestor tem a tarefa de planejar a verba; o robô de avisos de 1 em 1 minuto está desligado.
- **Evidência:** sistemas-lote-5.json:306-312 (papeis e 'alcada superior (Diretoria)'),406-430,535-548,570-575; PROCESSOS-BITRIX24-POR-SISTEMA.md:524-528 (aprovacao em cadeia nao cabe hoje); motor-promo-tarefas.md:225 (L06 sem aprovacao)

### 157. Montar o quadro Execucao de pedidos Sicoob com consolidacao, arte, financeiro, NF e recebimento por PA  `B8-03`

**Sistema:** Brindes Sicoob V2 (provisorio) -> Champions, Design, Finance quando a DD-19 for entregue · **Tipo:** kanban · **Estado:** a construir

Depois de confirmado, o pedido Sicoob passa por consolidação de vários PAs, arte, produção, separação, trânsito, entrega, parcelas lançadas à mão, NF anexada e recebimento por PA. Tudo acontece dentro do portal, sem dono claro na Promo. O dono já decidiu (DD-19) que o pedido do portal entra no Champions como pedido do vendedor da carteira e segue a jornada normal a partir do P14 (arte no Design, parcela no Finance), mas essa ligação ainda não existe e não está em nenhum plano. Esta etapa cria um quadro provisório no portal, com tarefas e prazos em horas úteis, e deixa registrado que, quando a ligação existir, as tarefas passam para os quadros do Champions, do Design e do Finance. A venda à ordem (duas notas de duas empresas do grupo) foi decidida pela DEC-04, mas ainda espera o aval do contador: nenhuma tarefa fiscal nova até esse aval.

- **Quadro:** Execucao de pedidos Sicoob — Consolidacao por PA (todo) → Arte em aprovacao (waiting) → Em producao (doing) → Em separacao (doing) → Em transito (NF anexada) (waiting) → Entregue - aguardando recebimento por PA (waiting) → Concluido (done) → Cancelado (cancelled)
- **Regra:** pedido_portal.confirmado (varios PAs da mesma Singular) → Agrupar pedidos e distribuir destinos por PA (/gestor/agregados) · resp.: Gestor Singular (comprador_singular) · prazo: a definir pelo dono · conclui: por_evento: consolidacao em pending_seller
- **Regra:** Consolidacao enviada ao vendedor (pending_seller) → Receber o lote consolidado e despachar · resp.: Vendedor da consolidacao (vendedor_id), por carteira (A-10) · prazo: a definir pelo dono · conclui: por_evento: consolidacao em dispatch
- **Regra:** Pedido confirmado com requires_artwork → Registrar versao de arte (sicoob-artwork-register); depois de DD-19, tarefa nasce no quadro do Design · resp.: Fila da Coordenacao de Artes (Design), em rodizio (A-09) · prazo: 8 h uteis (RN-16, layout), sujeito a confirmacao para o portal · conclui: por_evento: versao registrada; cria tarefa de aprovacao para o aprovador Sicoob
- **Regra:** Versao de arte registrada → Aprovar arte ou pedir revisao (feedback de 10+ caracteres) · resp.: Aprovador Sicoob do pedido · prazo: a definir pelo dono · conclui: por_evento: decide_sicoob_order_artwork (aprovado / revisao)
- **Regra:** Mudanca de status do pedido (transition_sicoob_order_status) → Avancar o pedido para a proxima etapa (producao, separacao, transito, entrega) · resp.: Operacao Promo responsavel pelo pedido: quem opera NAO VERIFICADO; provisoriamente supervisor comercial Sicoob · prazo: 48 h corridas de hoje recalculadas em horas uteis com feriados (A-11); valor em horas uteis a confirmar · conclui: por_evento: proximo status; robo da coluna move a tarefa (A-19, A-22)
- **Regra:** Entrada na coluna Em transito → Anexar NF (PDF/XML), registrar transportadora e rastreio · resp.: Supervisor comercial ou Gestor de Compras do escopo · prazo: a definir pelo dono · conclui: trava da coluna por anexo obrigatorio (A-25)
- **Regra:** Envio marcado como entregue → Anexar foto do comprovante e registrar recebimento por PA · resp.: Gestor Singular / Comprador PAC de cada PA destino · prazo: a definir pelo dono · conclui: por_evento: recebimento de todos os destinos registrado
- **Regra:** Cron horario marca parcela como overdue → Cobrar parcela em atraso; depois de DD-19, tarefa nasce no Finance · resp.: Supervisor comercial (hoje); Contas a Receber do Finance quando houver ponte · prazo: a definir pelo dono · conclui: por_evento: record_sicoob_order_payment (paid) ou estorno com motivo
- **Regra:** Pedido entregue sem NF de venda → Faturar pedido entregue (registrado como pendente: modo fiscal da venda a ordem em aberto) · resp.: Financeiro - Faturamento · prazo: semanal (relatorio entregue sem faturamento) · conclui: decisao_pendente: so liga apos aval do contador sobre a venda a ordem (DD-26/DEC-04)
- **Rotina/departamento:** Operacao do pedido Sicoob: Comercial (supervisor/vendedor), Design (arte), Financeiro (parcelas, NF), compras das cooperativas (recebimento por PA)
- **Substitui no Bitrix:** nenhuma direta (o portal nao herda SPA); quando a DD-19 for entregue, o pedido segue os funis do pedido do Champions a partir do P14, cobertos nos blocos de jornada. Historico real: venda Sicoob entregue e nao faturada por ~7 meses
- **Depende de:** 156 (B8-02), 9 (A-09), 10 (A-10), 11 (A-11), 19 (A-19), 22 (A-22), 25 (A-25), 26 (A-26), 31 (A-31)
- **Pronto quando:** No portal de teste: confirmar pedidos de dois PAs gera a tarefa de consolidacao; pedido com arte abre tarefa na fila de Artes e depois a de aprovacao do Sicoob; mover para Em transito sem NF e bloqueado; o prazo de cada etapa aparece em horas uteis, sem contar feriado; parcela vencida cria tarefa de cobranca; existe registro no plano de que a venda a ordem e a ponte DD-19 sao decisao do dono.
- **Evidência:** sistemas-lote-5.json:431-448,449-466,467-491,492-513,514-534,563-575; rotinas-decisoes.json:272-287 (entregue sem faturamento, Sicoob ~7 meses); ECOSSISTEMA/capitulos/03-JORNADA-DO-PEDIDO.md:266,349 (CONFLITO venda à ordem e DD-19); ECOSSISTEMA/capitulos/10-DECISOES-E-GLOSSARIO.md:68 (DD-19 decidida),267 (DD-26, falta aval do contador); PROCESSOS-BITRIX24-POR-SISTEMA.md:614 (SLA do layout 8 h úteis)

### 158. Transformar a fila /admin/orcamentos e /admin/contatos dos sites em tarefas com dono e prazo de 1 hora  `B8-04`

**Sistema:** Promo Brindes V1 e Promo Brindes Premium V1 (promo-tarefas copiado no back-office) · **Tipo:** kanban · **Estado:** a construir

Hoje o pedido de orcamento do visitante (P04) fica no banco do site e gera so um e-mail a cada 5 minutos para uma caixa unica; o vendedor redigita o orcamento no sistema interno e o status 'fechado' nao diz se ganhou ou perdeu. Com esta etapa, cada pedido de orcamento e cada mensagem de contato vira tarefa no quadro Fila comercial do site, com triagem em 1 hora, proposta, resposta a ajuste e motivo de perda. Quando a ponte existir, o site emite lead.criado e a triagem conclui sozinha quando o Champions/Gifts cria o orcamento. O briefing do Premium entra no mesmo quadro so depois que o dono decidir fundir, encerrar ou manter a linha premium.

- **Quadro:** Fila comercial do site — Novo (enviado pelo site) (todo) → Triado (todo) → Em atendimento (doing) → Proposta enviada / ajuste pedido (waiting) → Ganho (done) → Perdido / Spam (motivo obrigatorio) (cancelled)
- **Regra:** Visitante envia pedido de orcamento (POST /api/quote-requests, protocolo) -> evento lead.criado (a registrar) → Triar pedido de orcamento do site e abrir oportunidade no Champions/Gifts · resp.: Vendedor dono da carteira se a empresa ja tem dono no Singu (A-10); senao fila do Comercial distribuida em rodizio (A-09) · prazo: 1 h util (RN-16, SLA do lead) · conclui: por_evento: orcamento.criado com ref do protocolo do site (fim da redigitacao)
- **Regra:** Orcamento feito no Gifts e pronto para o cliente → Publicar proposta em PDF na Area do Cliente (publish_site_quote_proposal) · resp.: Responsavel da tarefa de triagem · prazo: a definir pelo dono · conclui: por_evento: proposta publicada (quoted)
- **Regra:** Cliente pede ajuste na Area do Cliente (request_my_quote_adjustment) → Responder ajuste pedido pelo cliente · resp.: Responsavel da tarefa de triagem do mesmo protocolo · prazo: a definir pelo dono · conclui: por_evento: reply_site_quote_adjustment
- **Regra:** Visitante envia mensagem de contato (POST /api/contact-requests) → Tratar mensagem de contato · resp.: Fila do Comercial em rodizio (A-09) · prazo: 1 h util (mesmo SLA do lead, a confirmar pelo dono) · conclui: manual, com resultado; spam exige motivo (A-04)
- **Regra:** Briefing premium recebido (premium_briefings received), so depois da decisao do dono → Qualificar briefing premium (qualificado / falta informacao / desqualificado) · resp.: Vendedores Premium em rodizio; Coordenacao Comercial Premium supervisiona · prazo: 1 dia util (planejado no Premium) · conclui: por_evento: briefing qualified ou closed; oportunidade criada no Gifts
- **Rotina/departamento:** Comercial (operador comercial, vendedor, gestor comercial; Coordenacao Comercial Premium prevista) e Marketing como dono da vitrine
- **Substitui no Bitrix:** Formularios do CRM e botao do site que criavam Lead/Negocio no funil Comercial (NAO VERIFICADO) e o funil-modelo Gravacao (2272), alimentado pelo n8n Gifts Store -> Bitrix (cria cartao e apaga anteriores; em teste cai no usuario 1)
- **Depende de:** 1 (A-01), 2 (A-02), 4 (A-04), 9 (A-09), 10 (A-10), 14 (A-14), 17 (A-17), 29 (A-29)
- **Pronto quando:** No site de teste: enviar um pedido de orcamento cria uma tarefa com prazo de 1 h util para o vendedor da carteira ou para o proximo da fila; o e-mail de 5 em 5 minutos para a caixa unica esta desligado; criar o orcamento no Gifts com o numero do protocolo conclui a triagem; um ajuste pedido pelo cliente cria tarefa para o mesmo vendedor; fechar como perdido exige motivo; o Premium so recebe tarefas com a decisao do dono registrada.
- **Evidência:** sistemas-lote-5.json:15-33,34-58,59-77,78-95,115-125 (lacunas: sem ponte, closed sem ganho/perdido); sistemas-lote-5.json:156-173,182-190 (Premium: SLA 1 dia útil, decisão fundir/encerrar); rotinas-jornada-1.json:84-104 (P04); PROCESSOS-BITRIX24-POR-SISTEMA.md:613 (SLA do lead 1 h vale); anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:1208,1628 (2272 e formulários do CRM); motor-promo-tarefas.md:164 (orcamento.criado existe no registro)

### 159. Criar o quadro Operacao do site para notificacoes falhas, crons atrasados e o console /operacoes  `B8-05`

**Sistema:** Promo Brindes V1 e Promo Brindes Premium V1 · **Tipo:** rotina · **Estado:** a construir

Hoje uma notificacao de e-mail ou WhatsApp que falha 5 vezes fica esquecida no painel da fila, e o vigia de crons acusa atraso sem responsavel definido. Com esta etapa, cada entrega esgotada e cada cron atrasado vira tarefa no quadro Operacao do site, e as rotinas do console /operacoes do Premium (sincronizar catalogo, publicar ficha tecnica, conferir limites) viram modelos de tarefa. Efeito: o cliente nao fica sem resposta porque um aviso caiu, e alguem responde por isso.

- **Quadro:** Operacao do site — Aberto (todo) → Em tratamento (doing) → Aguardando provedor (Resend / Meta) (waiting) → Resolvido (done) → Descartado (motivo) (cancelled)
- **Regra:** Notificacao em failed com 5 tentativas (esgotada) ou backlog acima do limite → Reprocessar ou cortar backlog da fila de notificacoes · resp.: Operador comercial do back-office (dono do painel da fila) · prazo: a definir pelo dono · conclui: por_evento: entrega sent apos reprocessar, ou corte registrado com motivo
- **Regra:** cron-watchdog (a cada 30 min) acusa cron atrasado ou falho → Tratar alerta do cron-watchdog · resp.: Fila da Coordenacao de Tecnologia e Processos (responsavel nao informado na ficha: confirmar) · prazo: a definir pelo dono · conclui: por_evento: proxima execucao do cron com sucesso
- **Regra:** Manual / sob demanda no console /operacoes → Sincronizar catalogo do Gifts e publicar ficha tecnica (modelo de tarefa) · resp.: Operador do console Premium (papel a definir; hoje token compartilhado) · prazo: a definir pelo dono · conclui: manual, com resultado obrigatorio
- **Rotina/departamento:** Comercial (operador do back-office) e Tecnologia e Sistemas (vigilancia de crons)
- **Substitui no Bitrix:** nenhuma (melhoria propria)
- **Depende de:** 158 (B8-04), 1 (A-01), 6 (A-06), 9 (A-09), 33 (A-33)
- **Pronto quando:** Forcar uma falha de entrega 5 vezes no ambiente de teste cria uma tarefa para o operador comercial; parar um cron cria tarefa na fila de TI e ela conclui sozinha quando o cron volta a rodar; os modelos 'Sincronizar catalogo' e 'Publicar ficha' aparecem ao criar tarefa a mao.
- **Evidência:** sistemas-lote-5.json:96-114 (fila de notificacoes, cron-watchdog, responsavel nao informado); sistemas-lote-5.json:174-181 (console /operacoes); sistemas-lote-5.json:183-190

### 160. Dar ao BrindesHub os quadros Moderacao do portal e Leads e perguntas do anunciante  `B8-06`

**Sistema:** Brindes Web V1 (BrindesHub) · **Tipo:** kanban · **Estado:** decisão pendente do dono

O BrindesHub tem moderacao de empresas, produtos e avaliacoes, e o anunciante recebe leads e perguntas so como aviso dentro do painel, sem prazo. A doc o trata ao mesmo tempo como 'em implantacao' e como 'descontinuado ou fora do fluxo', e o dono ainda nao decidiu se entra no ecossistema. Se entrar, esta etapa cria dois quadros: um para o admin moderar e outro para cada anunciante tratar leads, perguntas e conversas. Os eventos sao locais do portal (gatilho do banco chamando o recebedor do motor), sem passar pelo barramento da Promo. Antes de ligar: rotacionar a chave de servico e a senha do banco expostas e moderar os 12 produtos pendentes.

- **Quadro:** Moderacao do portal (admin) e Leads e perguntas (anunciante) — Pendente (todo) → Em analise / contatado (doing) → Aguardando anunciante ou comprador (remoderacao) (waiting) → Aprovado / Ganho / Respondido (done) → Rejeitado / Suspenso / Perdido (cancelled)
- **Regra:** Cadastro de empresa anunciante ou request_company_remoderation → Aprovar, rejeitar ou suspender empresa; definir plano e destaque · resp.: Admin do portal (cargo NAO VERIFICADO) · prazo: a definir pelo dono · conclui: por_evento: empresa approved / rejected / suspended
- **Regra:** Anunciante cadastra ou edita produto, ou request_product_remoderation → Moderar produto · resp.: Admin do portal · prazo: a definir pelo dono · conclui: por_evento: produto approved / rejected
- **Regra:** Nova company_review → Moderar avaliacao de empresa · resp.: Admin do portal · prazo: a definir pelo dono · conclui: manual
- **Regra:** Contato de plano (/contato?plano=...) → Alterar plano do anunciante (free / pro / premium) · resp.: Admin do portal · prazo: a definir pelo dono · conclui: manual
- **Regra:** submit_quote_cart ou formulario de lead/amostra (lead new) → Contatar lead de orcamento ou amostra · resp.: Empresa anunciante dona do lead (company_owner) · prazo: a definir pelo dono · conclui: por_evento: lead contacted; won/lost com motivo
- **Regra:** product_questions em pending ou start_conversation → Responder pergunta de produto ou mensagem do comprador · resp.: Empresa anunciante · prazo: a definir pelo dono · conclui: por_evento: pergunta answered / rejected; mensagem respondida
- **Rotina/departamento:** Admin do portal BrindesHub (departamento dono NAO VERIFICADO) e empresas anunciantes
- **Substitui no Bitrix:** nenhuma (melhoria propria); o BrindesHub nao herda nada do Bitrix
- **Depende de:** 1 (A-01), 2 (A-02), 4 (A-04), 13 (A-13), 29 (A-29)
- **Pronto quando:** Existe registro da decisao do dono (entra ou nao no ecossistema). Se entra: cadastrar uma empresa de teste cria tarefa de moderacao para o admin; um lead de orcamento cria tarefa para o anunciante dono e ela conclui ao marcar contatado; a chave de servico foi rotacionada. Se nao entra: o plano registra o BrindesHub como fora do modulo de tarefas.
- **Evidência:** sistemas-lote-5.json:195-204,205-224,225-242,243-264,265-279,280-294,295-301 (lacunas: decisao de negocio, rotacionar service_role); ECOSSISTEMA/capitulos/A-CATALOGO-DE-SISTEMAS.md:69 (listado como descontinuado ou fora do fluxo)

### 161. Fazer o alerta do Sentinela e do Visao virar tarefa com prazo e levar a prova de advertencia ao DP  `B8-07`

**Sistema:** Sentinela V2 e Visao V2 (promo-tarefas copiado em cada um); DP V3 recebe a prova · **Tipo:** regra · **Estado:** a construir

Hoje violacao do Sentinela e alerta de camera do Visao seguem fluxos proprios (contestacao, reconhecimento, resolucao) sem tarefa com dono, e a prova para advertencia vai ao DP por fora. Com esta etapa, a contestacao vira tarefa com prazo para o gestor, o alerta de evento vira tarefa do operador, a revisao de deteccao incerta vira tarefa e a prova de advertencia nasce como tarefa no DP V3. O modulo proprio /projects do Sentinela (4 projetos, 10 tarefas) migra para o promo-tarefas, salvo decisao contraria do dono. A rotina de TI (diaria a semestral) e a sincronizacao de fontes viram tarefas recorrentes no Sentinela, e o relatorio diario a diretoria sai pelo Zapp, nao mais pelo bot do Bitrix.

- **Quadro:** Alertas e ocorrencias (Sentinela e Visao) + Rotina de TI — Aberto (todo) → Reconhecido / em analise (doing) → Aguardando colaborador ou DP (waiting) → Resolvido / decidido (done) → Descartado (codigo de resolucao: falso positivo, duplicado, teste) (cancelled)
- **Regra:** Colaborador contesta violacao (dispute_status pending) → Analisar e decidir a contestacao · resp.: Chefe imediato do colaborador (A-08) · prazo: a definir pelo dono (escalate-dispute-sla existe, valor nao documentado) · conclui: por_evento: contestacao approved / rejected / withdrawn; atraso escala pela regua (A-30) e substitui o escalate-dispute-sla
- **Regra:** Relatorio diario do Sentinela (19h seg-sex) com nota abaixo de 60 (urgente) → Tratar colaborador com nota urgente · resp.: Chefe imediato do colaborador; diretoria como observadora · prazo: a definir pelo dono · conclui: manual, com resultado obrigatorio
- **Regra:** Gestor decide aplicar medida disciplinar (Sentinela ou Visao) → Enviar prova (print do PC/celular ou trecho de video/audio) ao DP para advertencia · resp.: Fila do DP no DP V3, criada como tarefa em outro sistema (A-20) · prazo: a definir pelo dono · conclui: por_evento: advertencia registrada no DP V3
- **Regra:** Alerta de evento do Visao (event_alert open; alert.created) → Reconhecer e resolver ou descartar o alerta · resp.: Fila de operadores de portaria/seguranca (operator), manager como reserva · prazo: a definir pelo dono (operacao 24 h) · conclui: por_evento: acknowledged move para em analise; resolved / dismissed conclui com codigo de resolucao
- **Regra:** Deteccao com veredito uncertain ou sem revisao → Revisar deteccao (verdadeiro / falso positivo / falso negativo) · resp.: Operator / manager do Visao · prazo: a definir pelo dono · conclui: por_evento: event_review_verdict registrado
- **Regra:** Agenda fixa diaria, semanal, mensal, trimestral e semestral → Rotina de TI: reiniciar links e servidores RV/SP, testar internet, cameras, telefonia e Zapp, conferir backup do WhatsApp (diario); backup do servidor e revisao de seguranca (semanal); limpeza (mensal); troca de senhas (trimestral); cabos e preventiva (semestral); monitoramento diario das sedes no Visao · resp.: Coordenacao de Tecnologia e Processos; operador de portaria para a conferencia das cameras · prazo: no dia da agenda · conclui: manual, com checklist e resultado (A-06)
- **Regra:** fonte_sync_runs em erro ou sem execucao no dia → Corrigir sincronizacao de fontes externas do Sentinela · resp.: Fila da Coordenacao de Tecnologia e Processos · prazo: a definir pelo dono · conclui: por_evento: proxima execucao concluida
- **Rotina/departamento:** Diretoria/gestores (decisao), Seguranca patrimonial/portaria (Visao), Tecnologia e Sistemas (rotina de TI), DP (medida disciplinar)
- **Substitui no Bitrix:** Bot do Bitrix24 como canal do relatório diário do Sentinela (n8n 246 SENTINELA ativo 19h seg-sex; 247 desligado); modelos do 'Bate Papo Interno - Bitrix' L41-44 (prova para o DP); rotina de TI: SPA 1276 Manutenção | Infra | Tecnologia (funil 'Rotina | Backup', vazio, marcado 'TI interno, fora do escopo', com sugestão de checklist; anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:817,830,1545) e n8n de infra (Infra Health Guard, QR Alert, Backup - Workflows)
- **Depende de:** 1 (A-01), 4 (A-04), 8 (A-08), 20 (A-20), 23 (A-23), 29 (A-29), 30 (A-30), 32 (A-32), 33 (A-33)
- **Pronto quando:** Em teste: uma contestação cria tarefa para o chefe imediato, com prazo, e sobe para o nível de cima quando o prazo vence; um alerta de câmera cria tarefa na fila de operadores, e descartar exige código de resolução; 'aplicar advertência' cria tarefa no DP V3 com a prova anexada; as 10 tarefas dos 4 projetos do Sentinela aparecem no promo-tarefas (ou há registro do dono deixando o /projects de fora); a rotina de TI gera sozinha as tarefas do dia; o relatório diário chega pelo Zapp.
- **Evidência:** sistemas-lote-3.json:690-696,697-713,736-745,746-755,756-765,766-775,776-786 (lacunas, /projects fora do promo-tarefas); sistemas-lote-3.json:799-812,813-824,825-834,845-854; rotinas-departamentos.json:91 (rotina de TI pelo Sentinela); rotinas-n8n.json:985-999 (n8n 246/247)

### 162. Registrar a decisao sobre sistemas sem rotina e levar as pendencias do Cerebro para o promo-tarefas  `B8-08`

**Sistema:** Promo Hub, Cerebro, hermes-promo, Ideias de Novos Sistemas, pasta Gestao do Visao V2 (destino: promo-tarefas / Zapp) · **Tipo:** governanca · **Estado:** decisão pendente do dono

Quatro sistemas não têm fila de trabalho de pessoas e não ganham quadro: o Promo Hub (kanban 360 com dados falsos e módulo de tarefas abandonado; não reaproveitar), o hermes-promo (ordem do dono de não trabalhar nele), as Ideias (só o Graphify, que roda à noite) e o Cérebro, com uma exceção. O fluxo n8n cerebro-pend-bx01 leva todo dia às 7h as pendências do Cérebro para tarefas do Bitrix e hoje está com erro. Ele passa a criar a tarefa no promo-tarefas, que aparece em 'Minhas tarefas' do Zapp. Para isso, o promo-tarefas precisa de uma forma de criar tarefa de fora: a API hoje só lista e atualiza. A tarefa precisa nascer com o próprio dono como criador e responsável. Assim o motor a marca como tarefa própria e ela não gera ponto nem penalidade no Task Gifts. Se nascer sem criador, o motor a trata como tarefa de regra e ela pontua. A pasta Gestão guardada dentro do Visão não vira funcionalidade dele: serve de especificação para o Bloco A e para os blocos de jornada.

- **Regra:** Agenda diaria 07h (fuso Sao Paulo): pendencia do Cerebro vencida ou sem data (MCP cerebro_tasks) → 'Cerebro: <pendencia>' com prioridade alta e prazo igual a data da pendencia · resp.: Diretor Geral (dono das pendencias), origem propria · prazo: prazo = data da pendencia · conclui: manual; chave 'cerebro:<id da pendencia>' atualiza descricao e prazo sem duplicar
- **Regra:** Decisao do dono sobre a pasta Gestao do Visao → Encaminhar a pasta Gestao como especificacao: nomenclatura e listas de tarefas padrao -> modelos (A-33); pipeline de prazos e etiquetas -> regua (A-30) e etiquetas (A-38); BPMN 2023 de Triagem/Expedicao/Financeiro e Status da OS -> blocos de operacao; Orcamento Comercial Bitrix v1.4 -> Champions/Design; Tarefas Bitrix - Automacao 2026 -> backlog de TI · resp.: Coordenacao de Tecnologia e Processos · prazo: nao se aplica (decisao) · conclui: manual, com registro da decisao
- **Rotina/departamento:** Diretoria (pendencias pessoais do dono) e Tecnologia e Sistemas
- **Substitui no Bitrix:** Modulo Tarefas do Bitrix alimentado pelo n8n cerebro-pend-bx01 (#103, erro em 05 e 06/12, MCP do Bitrix sem autenticacao); modulo 'Bitrix24 Action' e sync OAuth do Promo Hub (abandonados, nao herdar); planilhas da pasta Gestao (Nomenclatura de Tarefas, Pipelines - Tarefas, Tarefas Bitrix - Automacao)
- **Depende de:** 30 (A-30), 33 (A-33), 37 (A-37), 38 (A-38)
- **Pronto quando:** O plano registra Promo Hub, hermes-promo e Ideias como 'sem tarefas', com a fonte. Rodar o fluxo do Cerebro cria ou atualiza a tarefa no promo-tarefas sem duplicar, ela aparece em 'Minhas tarefas' do Zapp, nao gera ponto, e o fluxo deixa de escrever no Bitrix. A pasta Gestao tem cada arquivo apontado para a etapa que o usa; o dono decidiu se o Cerebro continua ou se o Acervo-IA o substitui.
- **Evidência:** sistemas-lote-5.json:577-628 (Promo Hub),629-679 (Cerebro: cerebro-pend-bx01, lacunas); sistemas-lote-6.json:4-17 (hermes-promo),18-42 (Ideias, Graphify noturno); sistemas-lote-3.json:855-952 (pasta Gestao),941-952 (decisao do dono sobre a pasta Gestao); rotinas-n8n.json:1001-1016; motor-promo-tarefas.md:101 (origem regra|propria|atribuida)

### 163. Montar o quadro Diretoria com agenda diaria, rotina do Diretor, decisoes, alertas programados e destinos pendentes  `B8-09`

**Sistema:** promo-tarefas (sistema da Diretoria a definir pela DD-08) + Zapp; datas comemorativas no sistema do Marketing a definir · **Tipo:** rotina · **Estado:** a construir

A Diretoria nao tem painel (DD-08 pendente) e suas rotinas estao espalhadas: agenda diaria de alinhamento no calendario do Bitrix, lista semanal no Task Gifts, escaladas por robos do Bitrix e resumo executivo por um n8n com erro. Com esta etapa, o Diretor ganha um quadro com as decisoes que esperam por ele (prazo curto, amostra, fornecedor provisorio, escaladas da regua, 2a aprovacao de robo sensivel, OCF sem resposta), as tarefas recorrentes da propria rotina e a agenda diaria gerada todo mes. Alertas e relatorios programados continuam saindo dos sistemas donos pelo Zapp, e so viram tarefa quando pedem acao. Ficam registrados como pendentes do dono o sistema do calendario de datas comemorativas e o destino das SPAs Modelagem de Concorrentes 1824 e Box | Manuseio 2264.

- **Quadro:** Diretoria — A decidir (todo) → Em analise (doing) → Aguardando informacao ou lider (waiting) → Aprovado / feito (done) → Recusado (motivo) (cancelled)
- **Regra:** Agenda fixa: ultimo dia util do mes → Gerar a agenda diaria do mes seguinte: 08:20 reuniao da diretoria; 08:30-09:12 conversas de 5 min vendedor x cada coordenador (Compras, Gravacao, Manuseio, Triagem, Logistica, Artes/Fechamento, Expedicao) em rodizio; 09:20 Compras x Gravacao · resp.: Diretor Geral (ou quem ele delegar) · prazo: ate o ultimo dia util do mes · conclui: manual; os eventos do mes aparecem no calendario do modulo (sistema dono [A CONSTRUIR])
- **Regra:** Agenda fixa semanal e mensal (confirmar para 2026) → Rotina do Diretor: domingo lista de tarefas da semana de cada colaborador; sabado alinhamento com lideres; 1:1 semanal com cada lider; 1:1 mensal com cada colaborador (feedback registrado no DP V3) · resp.: Diretor Geral · prazo: no dia da agenda · conclui: manual, com resultado; tarefas criadas pelo Diretor para si nao geram ponto nem penalidade
- **Regra:** Pedido de prazo curto ou de envio de amostra (Champions); homologacao provisoria de fornecedor ate R$ 5.000 (1 compra, pagamento na entrega) → Autorizar excecao · resp.: Diretor Geral, como passo de aprovacao (A-26) · prazo: nao definido na doc (a definir pelo dono) · conclui: por_evento: decisao registrada; retoma o robo que pausou
- **Regra:** Escalada da regua: atrasado +2 dias, risco iminente +3, +10, +15, +30 dias; OCF sem resposta em 48 h → Receber escalada e decidir acao · resp.: Diretor Geral (observador e aprovador da escalada) · prazo: a definir pelo dono · conclui: manual ou por_evento: tarefa de origem concluida
- **Regra:** Robo sensivel que nao envolve dinheiro pede 2a aprovacao (proposta DEC-19) → Dar 2a aprovacao ao robo · resp.: Diretor Geral · prazo: a definir pelo dono · conclui: por_evento: decisao registrada (A-12)
- **Regra:** Alerta programado que pede acao (ex.: semanal pedidos entregues sem faturamento; semanal pedidos com pendencia de producao) → Tarefa criada no sistema dono do alerta (Finance, Champions/Supply), nao no quadro da Diretoria · resp.: Papel dono do alerta (Faturamento, coord. Compras etc.) · prazo: conforme o 'Quando' de cada alerta · conclui: por_evento do sistema dono; alertas so informativos (contas a pagar/receber de segunda 07h, vendas do dia, banco de horas, resumo diario executivo) seguem so pelo Zapp
- **Regra:** 60 dias antes de cada data comemorativa (quando houver sistema do Marketing) → Preparar campanha da data e avisar os vendedores pelo Zapp · resp.: Marketing · prazo: 60 dias antes da data · conclui: manual; sistema dono pendente (DD-85)
- **Regra:** Registro unico no plano → Decidir o destino de Modelagem de Concorrentes 1824 e Box | Manuseio 2264 · resp.: Diretor Geral (dono) · prazo: nao se aplica · conclui: manual, decisao registrada
- **Rotina/departamento:** Diretoria (Diretor Geral), com coordenacoes, Marketing e Financeiro como receptores
- **Substitui no Bitrix:** Calendário do Bitrix (agenda abr-mai/2026); escaladas dos robôs 4810 (4 h coordenação; 24 h + diretoria) e 4852 (responsável + diretoria); Administrador do CRM; 107 tarefas avulsas delegadas pela diretoria e coordenações; n8n 240 'Resumo Diário Executivo' (erro em 05 e 06/12); 'Modelos - Bate Papo Interno - Bitrix.xlsx' (alertas). SPAs vazias com destino a confirmar pelo dono: Modelagem de Concorrentes 1824 (anexo: 'nada a herdar'; linha do tempo: apagar, BX-18/19) e Box | Manuseio 2264 (anexo: destino não definido; linha do tempo: Fast Gravações V2).
- **Depende de:** 12 (A-12), 23 (A-23), 26 (A-26), 28 (A-28), 30 (A-30), 32 (A-32), 34 (A-34), 37 (A-37)
- **Pronto quando:** No ultimo dia util do mes o Diretor recebe a tarefa de gerar a agenda e, feita, os horarios aparecem no calendario; as tarefas de domingo, sabado e 1:1 nascem sozinhas; um pedido de amostra pausa o robo do Champions e cria a decisao no quadro Diretoria; uma tarefa com +2 dias de atraso aparece para o Diretor; o quadro e visto pelo Zapp; o plano tem registradas como pendentes do dono a DD-08, o sistema do calendario de datas comemorativas e o destino das SPAs 1824 e 2264.
- **Evidência:** rotinas-departamentos.json:5 (107 tarefas avulsas),7-11 (agenda diaria, alertas programados, rotina do Diretor, aprovacoes da Diretoria, resumo executivo); rotinas-decisoes.json:516-545 (DD-08 resumo executivo, DD-85 datas comemorativas); PROCESSOS-BITRIX24-POR-SISTEMA.md:217,541,569 (robos 4810/4852, SPAs 1824 e 2264 sem destino)


---

## Bloco C — Task Gifts: pontuacao das tarefas

_Fazer o Task Gifts pontuar corretamente as tarefas de todos os sistemas usando o que o promo-tarefas ja publica (tarefa.concluida/cancelada/reaberta/atrasada com dados.origem regra|propria|atribuida), aplicar as duas regras aprovadas pelo dono, a penalidade de atraso, o teto diario e a troca dos modelos por cargo do Task Gifts por tarefas recorrentes no sistema dono._

### 164. Receber no Task Gifts os eventos de tarefa de todos os sistemas  `C-01`

**Sistema:** Task Gifts V2 + promo-tarefas (tabela evento_destinos de cada sistema dono) · **Tipo:** integracao · **Estado:** parcial

Hoje o Task Gifts não recebe nada: o motor de pontos (task_scores) tem 0 linhas e as portas de entrada do Bitrix foram apagadas. Esta etapa instala no Task Gifts o recebedor de eventos do kit promo-tarefas (caixa de entrada evento_inbox com validação de contrato em modo 'exigir') e cadastra, no evento_destinos de cada sistema dono, o destino Task_Gifts_V2 assinando tarefa.concluida v2, tarefa.cancelada v2, tarefa.reaberta v1 e tarefa.atrasada v1. A tarefa passa a ser identificada por sistema_dono + tarefa_dono_id (saem bitrix_task_id, bitrix_metadata e createBitrixTaskScore, pendência TG-02) e o colaborador é achado pelo dp_colaborador_id, não pelo e-mail. Pressupõe a DEC-15 confirmada (Task Gifts só pontua).

- **Regra:** Chega evento tarefa.* assinado de qualquer sistema dono → Gravar na caixa de entrada do Task Gifts pela chave tarefa:{id}:v{versao} (ou tarefa:{id}:atraso:{dia}) e descartar duplicata · resp.: Robô do Task Gifts (sem pessoa) · prazo: No minuto seguinte ao despacho da outbox · conclui: robo
- **Regra:** Evento sem dp_colaborador_id ou com colaborador ainda não ligado a um perfil do Task Gifts → Guardar como 'sem dono' e listar para ligar o colaborador ao perfil · resp.: Admin do Task Gifts (Gestão/RH) · prazo: 8 h úteis · conclui: manual
- **Regra:** Evento com contrato inválido → Recusar (resposta de erro, remetente reenvia) e registrar falha · resp.: Robô do Task Gifts; TI acompanha a fila · prazo: Imediato · conclui: robo
- **Rotina/departamento:** Todos os departamentos (pontuados); Gestão/RH como dono natural do Task Gifts
- **Substitui no Bitrix:** Módulo Tarefas do Bitrix24: o webhook ONTASKADD/UPDATE/COMPLETE/DELETE (edge bitrix24-webhook) que daria XP no Task Gifts foi escrito, mas nunca teve quem o chamasse nem foi publicado, e foi removido no PR #54. Na prática o Task Gifts nunca recebeu tarefa do Bitrix.
- **Depende de:** 1 (A-01), 17 (A-17)
- **Pronto quando:** Concluir uma tarefa de teste no Finance e outra no Supply gera 1 linha cada na caixa de entrada do Task Gifts com o sistema_dono certo; reenviar o mesmo evento não cria segunda linha; evento com contrato inválido é recusado; task_scores não tem mais bitrix_task_id.
- **Evidência:** sistemas-lote-3.json:429,437-457; /home/user/promo-tarefas/contratos/registro.json:340-427; /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:581-629,738-746; /home/user/promo-tarefas/sql/promo_eventos_modelo.sql:27-47,118-128; motor-promo-tarefas.md secoes 1.9, 1.12 e 3.1; task_gifts_v2/supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:50-58

### 165. Pontuar a conclusão por origem, estornar na reabertura e não pontuar a cancelada  `C-02`

**Sistema:** Task Gifts V2 · **Tipo:** pontuacao · **Estado:** a construir

Tarefa concluída com origem 'regra' ou 'atribuida' credita XP e moedas ao responsável; origem 'propria' (ou ausente, de produtor antigo) entra no extrato com valor zero, conforme a regra aprovada 1. tarefa.reaberta estorna exatamente o que a conclusão daquela tarefa creditou; tarefa.cancelada não credita e, na troca direta de concluída para cancelada, substitui a conclusão (vale o maior versao_dono, mesmo com eventos fora de ordem). Efeito: só rende ponto o trabalho que o processo gerou ou que outra pessoa pediu, e um vai-e-volta não deixa saldo. Os ganchos de jogo (guerra de departamentos, figurinhas, chefão) passam a disparar a partir do crédito aceito, não da conclusão bruta.

- **Regra:** tarefa.concluida v2 com origem regra ou atribuida e responsável preenchido → Lançar crédito no extrato (valor calculado em C-05/C-06) · resp.: Responsável da tarefa (dp_colaborador_id) · prazo: Imediato · conclui: robo
- **Regra:** tarefa.concluida v2 com origem propria ou sem origem → Lançar linha de valor zero com motivo 'tarefa própria não pontua' · resp.: Responsável da tarefa · prazo: Imediato · conclui: robo
- **Regra:** tarefa.reaberta v1 → Estornar o crédito daquela tarefa_dono_id · resp.: Responsável da tarefa · prazo: Imediato · conclui: robo
- **Regra:** tarefa.cancelada v2 → Não creditar; se havia crédito de versão menor da mesma tarefa, estornar · resp.: Responsável da tarefa · prazo: Imediato · conclui: robo
- **Regra:** Evento sem responsável → Ninguém pontua; registrar só para auditoria · resp.: Robô do Task Gifts · prazo: Imediato · conclui: robo
- **Rotina/departamento:** Pontuação de tarefas — todos os departamentos
- **Substitui no Bitrix:** Módulo Tarefas do Bitrix24: o webhook ONTASK* que daria XP por tarefa concluída foi escrito, mas nunca foi ligado nem publicado, e foi removido no PR #54. Na prática a regra de pontos por origem é nova.
- **Depende de:** 164 (C-01)
- **Pronto quando:** Teste com 4 tarefas (regra, atribuída, própria, sem origem): só as duas primeiras creditam; reabrir a atribuída zera o saldo dela; concluir de novo credita uma vez; trocar concluída por cancelada deixa saldo zero mesmo recebendo os eventos fora de ordem.
- **Evidência:** /home/user/promo-tarefas/contratos/eventos/tarefa.concluida/v2.json (campo origem: 'propria NAO da ponto nem penalidade; ausente trata como propria'); /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:550-561,589-629; /home/user/promo-tarefas/contratos/registro.json:372-427; rotinas-kanban-automacao.json:317-327; adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/sistemas/Task_Gifts_V2.md:208

### 166. Descontar pontos por dia útil de atraso, nunca em tarefa própria  `C-03`

**Sistema:** Task Gifts V2 + promo-tarefas (varredura diária) · **Tipo:** pontuacao · **Estado:** parcial

A varredura diária do promo-tarefas (08:15 de Brasília, dias úteis) já publica tarefa.atrasada para cada tarefa aberta e vencida, uma vez por dia. O Task Gifts passa a descontar a penalidade daquele dia ('tarefas atrasadas consomem pontos diariamente'), só para origem regra ou atribuída; tarefa própria e tarefa sem responsável são ignoradas. Fim de semana e feriado não descontam porque nem são publicados, e a penalidade já lançada não volta quando a tarefa é concluída depois. Cada sistema dono precisa ter o destino ativo, senão a varredura não publica nada.

- **Regra:** tarefa.atrasada v1 com origem regra ou atribuida → Lançar débito do dia conforme dias_uteis_atraso (valor da faixa em C-05) · resp.: Responsável da tarefa · prazo: No dia da varredura (08:15) · conclui: robo
- **Regra:** tarefa.atrasada v1 com origem propria ou sem origem → Lançar linha de valor zero 'tarefa própria não penaliza' · resp.: Responsável da tarefa · prazo: No dia da varredura · conclui: robo
- **Regra:** Sistema dono sem pg_cron → Agendar tarefas_varrer_atrasos() por outro agendador · resp.: TI (papel de administrador do sistema) · prazo: Na implantação do sistema · conclui: manual
- **Rotina/departamento:** Pontuação de tarefas — todos os departamentos
- **Substitui no Bitrix:** nenhuma (melhoria própria). A ideia vem da planilha do dono '00 - Task Gifts - Ideias.xlsx' ('Tarefas atrasadas consomem pontos diariamente').
- **Depende de:** 164 (C-01), 165 (C-02), 11 (A-11)
- **Pronto quando:** Tarefa atribuída vencida há 3 dias úteis gera 3 débitos em 3 dias; tarefa própria vencida gera zero; rodar a varredura 2 vezes no mesmo dia não duplica; sábado e feriado não geram débito.
- **Evidência:** /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:704-798 (varredura) e :800-811 (agenda pg_cron 08:15); /home/user/promo-tarefas/contratos/registro.json:340-351; motor-promo-tarefas.md secao 1.10; adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/sistemas/Task_Gifts_V2.md:39-41 (planilha de ideias: 'Tarefas atrasadas consomem pontos diariamente'); sistemas-lote-3.json:459-475; rotinas-kanban-automacao.json:317-327

### 167. Aplicar a trava de prazo no cálculo de atraso e nos pontos  `C-04`

**Sistema:** promo-tarefas (todos os sistemas) + Task Gifts V2 · **Tipo:** regra · **Estado:** parcial

O banco já impede que o responsável empurre o próprio prazo (aviso prazo_travado). Só quem criou a tarefa ou o chefe imediato do responsável muda o prazo; em tarefa de regra, só o chefe (regra aprovada 2). Esta etapa leva a regra aos pontos. O atraso é medido contra o prazo de antes do clique que fecha a tarefa (o evento já faz assim). Prorrogação feita depois do vencimento não devolve os débitos já lançados. E toda mudança de prazo aparece no extrato com o papel de quem mudou. Para isso o promo-tarefas precisa passar a publicar a mudança de prazo para o Task Gifts, o que hoje não acontece: tarefa.atualizada v1 não tem produtor (só vai para o histórico local), não traz prazo anterior nem autor e só tem o Zapp como destino. É preciso um evento novo (ex.: tarefa.prazo_alterado v1, ou tarefa.atualizada v2) com prazo anterior, prazo novo e papel do autor, assinado pelo Task_Gifts_V2. A etapa também cria o caminho formal de pedir prorrogação, que hoje não existe: o responsável pede no cartão e o pedido vira uma tarefa de aprovação para quem criou a tarefa ou para o chefe.

- **Regra:** Responsável clica 'Pedir novo prazo' no cartão (com justificativa) → Aprovar novo prazo de {tarefa} · resp.: Quem criou a tarefa; se a tarefa é de regra, chefe imediato do responsável · prazo: 4 h úteis (proposta) · conclui: por_evento: decisão registrada; aprovado, o novo prazo é gravado em nome do aprovador
- **Regra:** Prazo alterado por quem criou ou pelo chefe (tarefa.atualizada publicada com prazo anterior, novo e autor) → Registrar no extrato 'prazo alterado por {papel}' sem devolver débitos anteriores · resp.: Robô do Task Gifts · prazo: Imediato · conclui: robo
- **Regra:** Conclusão no mesmo clique que muda o prazo → Medir o atraso contra o prazo anterior · resp.: Robô do promo-tarefas (já no evento) · prazo: Imediato · conclui: robo
- **Rotina/departamento:** Todos os departamentos; chefes imediatos aprovam prorrogação
- **Substitui no Bitrix:** nenhuma (melhoria própria); no Bitrix o responsável mudava o prazo livremente
- **Depende de:** 166 (C-03), 8 (A-08), 18 (A-18), 26 (A-26)
- **Pronto quando:** Responsável que tenta mudar o prazo vê 'So quem criou a tarefa ou o chefe do responsavel muda o prazo'; pedido de prorrogação aparece como tarefa para o chefe; prorrogação aprovada tira a tarefa das próximas varreduras mas os débitos dos dias anteriores continuam no extrato; concluir mudando o prazo no mesmo clique ainda conta atraso.
- **Evidência:** /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:103-134,498-505; /home/user/promo-tarefas/src/hooks/tasks/useMyWorkItems.ts:335; /home/user/promo-tarefas/edge/testes/ponte.test.ts:485,501; motor-promo-tarefas.md secao 1.8 ('NAO ha fluxo de pedir prorrogacao') e 1.9 (tarefa.atualizada nao vai para a outbox); /home/user/promo-tarefas/contratos/eventos/tarefa.concluida/v2.json (campo prazo)

### 168. Transformar o pipeline de prazos do dono na tabela de bônus e penalidade  `C-05`

**Sistema:** Task Gifts V2 + promo-tarefas (campo novo no evento) · **Tipo:** pontuacao · **Estado:** a construir

As faixas que o dono desenhou nas planilhas viram uma tabela única no Task Gifts, com o valor de cada faixa: sem prazo, este mês, em 2 semanas, próxima semana, esta semana, prestes a vencer (D-2), amanhã (D-1), hoje (D0), vencido (+1), atrasado (+2), risco iminente (+3), +10, +15 e +30. Concluir antes de D-2 dá bônus; concluir em D-1 ou D0 dá o valor cheio; a partir de +1 o débito cresce. As faixas de atraso valem por intervalo de dias úteis, para que nenhum dia fique sem débito: 1, 2, 3 a 9 (risco iminente), 10 a 14, 15 a 29 e 30 ou mais. Os alertas ao coordenador e à direção ficam na régua do A-30; aqui entram só os pontos. Para separar 'no prazo' de 'antes do prazo', o promo-tarefas acrescenta ao tarefa.concluida v2 o campo opcional antecedencia_horas_uteis (compatível, porque o contrato aceita campos extras). O dono preenche os valores numa tela que exige segunda aprovação.

- **Regra:** tarefa.concluida com antecedencia de 2 dias úteis ou mais → Aplicar bônus de antecipação da faixa · resp.: Responsável da tarefa · prazo: Imediato · conclui: robo
- **Regra:** tarefa.concluida com atraso_horas_uteis = 0 (D-1 ou D0) → Aplicar valor cheio · resp.: Responsável da tarefa · prazo: Imediato · conclui: robo
- **Regra:** tarefa.atrasada com dias_uteis_atraso 1, 2, 3, 10, 15 ou 30 → Aplicar débito da faixa correspondente (vencido, atrasado, risco iminente, +10, +15, +30) · resp.: Responsável da tarefa · prazo: No dia da varredura · conclui: robo
- **Regra:** Alteração de valor na tabela de faixas → Aprovar nova tabela de pontos por faixa de prazo · resp.: Direção (2º aprovador diferente de quem editou) · prazo: 8 h úteis (proposta) · conclui: por_evento: decisão registrada
- **Rotina/departamento:** Régua de prazos de toda tarefa com prazo — todos os departamentos
- **Substitui no Bitrix:** Visões e filtros de Tarefas do Bitrix por departamento (planilhas 'Pipelines - Tarefas - *.xlsx' e '00 - Prazos de Tarefas.xlsx')
- **Depende de:** 166 (C-03), 30 (A-30)
- **Pronto quando:** Tabela com as 14 faixas gravada e aprovada; concluir 3 dias úteis antes credita bônus; concluir no D0 credita valor cheio; atrasar 3 dias aplica o débito de 'risco iminente'; mudar um valor exige segundo aprovador.
- **Evidência:** sistemas-lote-3.json:459-475; rotinas-departamentos.json:6; adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/capitulos/05-COLABORADORES.md:219; rotinas-kanban-automacao.json:317-327 ('antes do prazo da bonus'); Task_Gifts_V2.md:458-459; /home/user/promo-tarefas/contratos/eventos/tarefa.concluida/v2.json (atraso_horas_uteis 0 = no prazo; dados additionalProperties true)

### 169. Pesar os pontos por tipo de tarefa, cargo e prazo do processo (RN-16)  `C-06`

**Sistema:** Task Gifts V2 · **Tipo:** pontuacao · **Estado:** a construir

Cada tipo de tarefa (campo tipo do evento, ex.: pagar_fornecedor, cotar_item, criar_layout, primeiro_contato) ganha um peso, e cada cargo (vindo do DP V3) um multiplicador, numa tabela única do Task Gifts. Tarefa de processo com prazo da RN-16 (lead 1 h, cotação 8 h, layout 8 h, aprovação do Financeiro 2 h) ganha bônus quando cumprida dentro do prazo, porque é o gargalo que trava o pedido. Tipo sem peso usa o padrão 'avulsa' e entra numa lista para o dono classificar. Substitui os valores fixos por modelo (xp_reward, xp_penalty_late) de position_task_templates.

- **Regra:** Crédito ou débito aceito (C-02/C-03) → Calcular valor = faixa (C-05) × peso do tipo × multiplicador do cargo · resp.: Robô do Task Gifts · prazo: Imediato · conclui: robo
- **Regra:** tarefa.concluida de regra com SLA RN-16 cumprido → Somar bônus de prazo do processo · resp.: Responsável da tarefa · prazo: Imediato · conclui: robo
- **Regra:** Chega tipo de tarefa sem peso cadastrado → Classificar peso do tipo {tipo} · resp.: Coordenador de RH (Gestão de pessoas); dono aprova · prazo: 40 h úteis (proposta) · conclui: manual
- **Rotina/departamento:** Pontuação de tarefas — todos os departamentos; pesos por cargo de cada departamento
- **Substitui no Bitrix:** Prazos dos robôs e BizProcs que a RN-16 substitui (SLA de layout 4 h/24 h do BizProc 4810, avisos do Lead em 1 dia)
- **Depende de:** 168 (C-05), 8 (A-08), 13 (A-13)
- **Pronto quando:** A tabela tem todos os tipos das regras do pacote de semente (A-13), cada um com seu peso. Concluir 'cotar_item' em até 8 h úteis (prazo de cotação da RN-16) credita faixa × peso do tipo × multiplicador do cargo mais o bônus de prazo do processo. Concluir a mesma tarefa com 9 h úteis não leva o bônus. Um tipo desconhecido aparece na lista para classificar.
- **Evidência:** DOCS-1-TAREFAS-GATILHOS-PRAZOS.md:48,90,319-334,578-579; /home/user/promo-tarefas/contratos/eventos/tarefa.concluida/v2.json (campo tipo: 'Quem pontua decide a regra por este campo'); task_gifts_v2/supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:18-30; Task_Gifts_V2.md:204

### 170. Limitar pontos por dia e bloquear farm de pontos  `C-07`

**Sistema:** Task Gifts V2 + promo-tarefas (campos novos no evento) · **Tipo:** regra · **Estado:** a construir

Um teto diário de pontos de tarefa por pessoa (configurável por cargo) impede acumular pontos fechando dezenas de tarefas pequenas; o excedente fica no extrato como 'acima do teto', sem crédito. Concluir e reabrir em laço não rende: cada tarefa credita no máximo uma vez, e a partir da 3ª reabertura vai para revisão do chefe. Contra conluio (uma pessoa cria tarefas triviais para outra concluir), não pontua tarefa atribuída concluída poucos minutos depois de criada, há limite de créditos por par criador→responsável por dia e o gestor recebe os pares recíprocos fora da curva. Para isso o promo-tarefas acrescenta ao evento criada_em e criado_por_colaborador_id (campos opcionais).

- **Regra:** Crédito do dia ultrapassa o teto do cargo → Lançar linha de valor zero 'acima do teto diário' · resp.: Robô do Task Gifts · prazo: Imediato · conclui: robo
- **Regra:** Mesma tarefa reaberta pela 3ª vez → Conferir reaberturas de {tarefa} · resp.: Chefe imediato do responsável · prazo: 8 h úteis (proposta) · conclui: por_evento: decisão registrada (manter ou anular créditos)
- **Regra:** Tarefa atribuída concluída em menos de 10 min após criada (proposta) ou par criador→responsável acima do limite do dia → Lançar zero com motivo 'possível conluio' e marcar para análise · resp.: Coordenador de RH (Gestão de pessoas) · prazo: Imediato (marcação); análise na rotina semanal · conclui: robo
- **Regra:** Segunda-feira 08:00 → Relatório semanal de pares recíprocos, reaberturas e prorrogações repetidas (C-04) · resp.: Coordenador de RH e direção · prazo: Até o fim do dia · conclui: manual
- **Rotina/departamento:** Gestão de pessoas (RH) e direção; todos os departamentos pontuados
- **Substitui no Bitrix:** nenhuma (melhoria própria)
- **Depende de:** 165 (C-02), 169 (C-06), 26 (A-26)
- **Pronto quando:** Simulação com 50 tarefas atribuídas de 1 minuto entre 2 pessoas: o crédito para no teto e no limite do par e o alerta aparece; laço de 5 reaberturas credita só uma vez e abre revisão para o chefe.
- **Evidência:** /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:589-597 (payload atual sem criada_em/criador); /home/user/promo-tarefas/contratos/eventos/tarefa.concluida/v2.json (chave por versao: reabrir e concluir de novo e fato novo); task_gifts_v2/supabase/migrations/20261256000000_fecha_forjas_criticas_da_economia.sql:173-227 (precedente de limite diario na economia); task_gifts_v2/supabase/migrations/20261238060000_duelos_encerrados_no_servidor.sql:24-148

### 171. Converter os modelos de tarefa por cargo em tarefas recorrentes no sistema dono  `C-08`

**Sistema:** Sistema dono do cargo via promo-tarefas (Champions, Finance, Supply, Design, Fast, DP V3); Task Gifts V2 só lê · **Tipo:** rotina · **Estado:** a construir

O modelo de tarefas por cargo do Task Gifts (positions → position_task_templates, 0 linhas e sem gerador) sai de lá. As 16 fichas de cargo de 2024 do dono (tarefas da semana com prioridade, tarefas gerais, rotina diária) viram tarefas recorrentes no promo-tarefas do sistema de cada time: Comercial no Champions, Financeiro no Finance, Compras no Supply, Artes no Design, Gravação no Fast e RH/DP no DP V3. Os checklists previstos (cotação de frete, fechamento de arquivo, boleto, NF, prospecção, reinício de TI, contratação, desligamento, documentos mensais) viram checklist do modelo. Atenção: o promo-tarefas ainda não gera recorrência. Hoje há só a peça de cálculo recorrencia.ts, sem coluna no banco e sem gerador, e as regras_tarefa disparam por evento, não por calendário. Por isso esta etapa depende de construir antes o gerador de recorrência (agenda, coluna e varredura que cria a tarefa do dia, da semana ou do mês). A tarefa gerada tem origem 'regra' e pontua pelo C-02, e a tela de modelos do Task Gifts é desligada. A lista da semana que o Diretor Geral monta no domingo (rotina de 2024-2025, a confirmar para 2026) passa a ser essas recorrências mais as tarefas avulsas delegadas (origem atribuída).

- **Quadro:** Rotina do cargo (um por time) — A fazer (todo) → Fazendo (doing) → Aguardando (waiting) → Concluída (done) → Cancelada (cancelled)
- **Regra:** Recorrência diária, 08:00 de dia útil → Rotina diária — {cargo} (com checklist da ficha) · resp.: Titular do cargo (por papel, A-08) · prazo: Até o fim do expediente do dia · conclui: manual (checklist obrigatório completo)
- **Regra:** Recorrência semanal, segunda 08:00 → Tarefas da semana — {cargo} (prioridade da ficha) · resp.: Titular do cargo · prazo: 40 h úteis (até sexta 18:00) · conclui: manual
- **Regra:** Recorrência mensal, 1º dia útil → Documentos mensais — {cargo} · resp.: Titular do cargo · prazo: Conforme a ficha do cargo · conclui: manual
- **Regra:** Domingo/segunda → Revisar a lista da semana de cada colaborador e delegar avulsas · resp.: Diretor Geral e chefes imediatos (visão do chefe, A-34) · prazo: Até segunda 10:00 · conclui: manual
- **Rotina/departamento:** Tarefas recorrentes por cargo (diárias, semanais, mensais) e tarefa avulsa de delegação do diretor — todos os departamentos
- **Substitui no Bitrix:** Tarefas do Bitrix24 (relatório Bitrix, seção 2.13): os 3 modelos recorrentes 'Comprovantes' (parados desde 10/2024, 158 pendentes) e as 107 tarefas avulsas da diretoria e das coordenações desde 01/10. As 16 fichas de cargo de 2024 são planilha do dono ('00 - Tarefas - Padrão.xlsx'), e não Bitrix. Hoje, recorrência só existe no Champions (task_assignments.recurrence_rule).
- **Depende de:** 3 (A-03), 8 (A-08), 13 (A-13), 32 (A-32), 33 (A-33), 165 (C-02)
- **Pronto quando:** Cada uma das 16 fichas tem regra recorrente no sistema dono do cargo; numa segunda-feira de teste as tarefas da semana aparecem no quadro 'Rotina do cargo' do time e em Minhas tarefas do Zapp; concluir uma gera tarefa.concluida com origem regra; a tela de modelos do Task Gifts não aparece mais. O mapeamento de prioridade low/medium/high/critical → low/medium/high/urgent fica provisório até o dono escolher a lista (decisão pendente).
- **Evidência:** rotinas-kanban-automacao.json:293-315; sistemas-lote-3.json:437-457,477-489; adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/capitulos/05-COLABORADORES.md:56,190; Task_Gifts_V2.md:204; task_gifts_v2/supabase/migrations/20251223002456_a5001762-a7bf-4e65-a1be-b366060925b7.sql:18-30; /home/user/promo-tarefas/sql/promo_tarefas_modelo.sql:368-371

### 172. Ligar missões customizadas e de departamento a conjuntos de tarefas  `C-09`

**Sistema:** Task Gifts V2 · **Tipo:** pontuacao · **Estado:** parcial

Hoje o passo de uma missão (custom_quests, quest_steps) avança à mão. O gestor passa a definir no Quest Builder que um passo se cumpre com 'N tarefas concluídas do tipo X (ou do sistema Y) até a data Z', e a missão de departamento (diária, semanal, mensal) conta as tarefas concluídas pelo time. O avanço usa só os créditos aceitos em C-02 e C-07 (tarefa própria não conta, reabertura volta o passo), e a recompensa da missão é separada do ponto da tarefa, sem pagar duas vezes. Ações de PDI e itens de plano de ação de clima (gestão de pessoas) continuam como itens do Task Gifts e não viram tarefa de outro sistema, para não contar em dobro.

- **Regra:** Crédito aceito de tarefa do tipo exigido pelo passo → Avançar quest_assignments.current_step · resp.: Robô do Task Gifts (colaborador da missão) · prazo: Imediato · conclui: robo
- **Regra:** tarefa.reaberta de tarefa que contou para o passo → Recuar o passo · resp.: Robô do Task Gifts · prazo: Imediato · conclui: robo
- **Regra:** Fim do período da missão de departamento → Contar concluídas do time contra a meta e liberar a recompensa uma vez · resp.: Robô do Task Gifts; gestor da área acompanha · prazo: No fechamento do período · conclui: robo
- **Regra:** Gestor cria ou edita missão → Montar missão (rascunho → ativa → arquivada) com o conjunto de tarefas · resp.: Gestor da área (is_manager) · prazo: Sem prazo · conclui: manual
- **Rotina/departamento:** Missões customizadas e missões de departamento; gestão de pessoas (PDI e clima) segue no Task Gifts
- **Substitui no Bitrix:** nenhuma (melhoria própria)
- **Depende de:** 165 (C-02), 170 (C-07), 171 (C-08)
- **Pronto quando:** Missão 'Fechar 10 cotações na semana' avança sozinha ao concluir tarefas cotar_item no Supply, recua ao reabrir uma e paga a recompensa da missão uma única vez.
- **Evidência:** sistemas-lote-3.json:491-500,532-547; Task_Gifts_V2.md:162,294-295,324,390; task_gifts_v2/supabase/migrations/20261238060000_duelos_encerrados_no_servidor.sql:24-60 (recompensa de quest/mission resolvida no servidor)

### 173. Separar campanhas de vendas e campeonato do Comercial dos pontos de tarefa  `C-10`

**Sistema:** Promo Champions V2.1 (apura) + DP V3 (paga) + Task Gifts V2 (campanhas congeladas) · **Tipo:** governanca · **Estado:** decisão pendente do dono

O Task Gifts tem campanhas de vendas próprias (sales_campaigns, importação de planilha) que se sobrepõem ao Champions. A doc diz que o Champions apura desafios e temporadas e o DP V3 paga junto com a comissão (plano-D24, DD-55) e tira o Task Gifts da gamificação de vendas (DIV-E05), mas valores, critérios e forma legal (PLR ou prêmio) seguem pendentes com o dono. Até a decisão: o Task Gifts não credita ponto por venda nem importa resultado de venda, e tarefa comercial (ex.: primeiro contato com lead) pontua só como tarefa. Decidido, a premiação diária, semanal, de ativação e de fim de mês vira apuração no Champions com tarefa de aprovação dentro do sistema (não por e-mail) e aviso pelo Zapp.

- **Quadro:** Premiação do Comercial (Champions) — Apurado (todo) → Aguardando aprovação (waiting) → Enviado ao DP (done) → Recusado (cancelled)
- **Regra:** 18:00 de dia útil: Champions apura o campeão do dia (só pedidos do dia aprovados pelo Financeiro até 17:50) → Aprovar premiação diária de {data} · resp.: Coordenador comercial; em seguida coordenador financeiro (sequência A-28) · prazo: 2 h úteis (RN-16, aprovação do Financeiro) · conclui: por_evento: decisão registrada; aprovada, envia a premiação ao DP V3 uma única vez
- **Regra:** Fechamento semanal, de ativação/resgate de cliente e de fim de mês → Aprovar premiação {tipo} do período · resp.: Coordenador comercial; depois coordenador financeiro · prazo: 2 h úteis · conclui: por_evento: decisão registrada
- **Regra:** Campanha de vendas ativa no Task Gifts → Pausar, arquivar e desligar a importação de resultados · resp.: Admin do Task Gifts (Gestão/RH) · prazo: Na virada para a pontuação por tarefa · conclui: manual
- **Rotina/departamento:** Comercial — campanhas de incentivo e campeonato; DP V3 — pagamento; Gestão/RH — Task Gifts
- **Substitui no Bitrix:** 9 fluxos n8n 'Campeonato' (jul–out/2026, desligados) com aviso pelo bot do Bitrix e aprovação por e-mail; planilha de vendas exportada do Bitrix/Champions para /campanhas/:id do Task Gifts
- **Depende de:** 165 (C-02), 26 (A-26), 28 (A-28)
- **Pronto quando:** Dono decide a DD-55 (valores e forma legal); no Task Gifts nenhuma rota credita pontos por venda; no Champions a premiação do dia sai como tarefa de aprovação e, aprovada, chega ao DP V3 uma única vez.
- **Evidência:** sistemas-lote-3.json:516-530; adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/capitulos/10-DECISOES-E-GLOSSARIO.md:87,316; capitulos/05-COLABORADORES.md:49,76; capitulos/03-JORNADA-DO-PEDIDO.md:330,2560-2580 (9 fluxos 'Campeonato' desligados); capitulos/04-DEPARTAMENTOS.md:1145 (só conta pedido do dia aprovado pelo Financeiro e lançado até 17:50; prêmio às 18:00); capitulos/08-BITRIX24-DE-PARA.md:50

### 174. Pedir papel de acesso com segunda aprovação e liberar 'quebrar o vidro' por tarefa com prazo  `C-11`

**Sistema:** Departamento Pessoal V3 (Central de Acessos) + promo-tarefas (tarefa de aprovação) + Zapp Web V2 (aviso ao dono) · **Tipo:** aprovacao · **Estado:** a construir

O coordenador pede um papel para alguém do time e o pedido vira tarefa no DP. Papéis sensíveis (administrador, pagamento ou aprovação com alçada, tirar um bloqueio, ligar exportação) só valem com uma segunda pessoa aprovando, e quem pediu não aprova. 'Quebrar o vidro' dá acesso total por pouco tempo (ex.: 2 h), avisa o dono pelo Zapp e abre a revisão depois. Efeito: no Bitrix havia administrador parcial por seção sem segunda aprovação; aqui todo acesso perigoso tem dois nomes e prazo.

- **Quadro:** DP / Acessos (DP V3) — Pedido de papel (todo) → Aguardando 2ª aprovação (waiting) → Concedido com prazo (done) → Negado (cancelled)
- **Regra:** coordenador pede papel na Central de Acessos → Atribuir o papel {papel} a {pessoa} · resp.: fila DP/RH · prazo: NÃO VERIFICADO · conclui: no_dono (acesso.provisionar)
- **Regra:** papel sensível (administrador, pagamento/alçada, tirar bloqueio, exportar) → Aprovar o pedido de papel (segunda pessoa) · resp.: coordenadora financeira para papéis com dinheiro; diretoria para administrador; nunca quem pediu · prazo: NÃO VERIFICADO · conclui: manual com decisão registrada (A-26)
- **Regra:** 'quebrar o vidro' acionado → Revisar o uso do acesso de emergência de {pessoa} · resp.: dono / diretoria · prazo: ao vencer o acesso (ex.: 2 h) · conclui: manual
- **Rotina/departamento:** Coordenações, DP/RH, TI, Diretoria: Acessos – pedir papel, aprovação dupla, quebrar o vidro, ver como
- **Substitui no Bitrix:** Permissões do portal Bitrix24: administrador parcial por seção, sem segunda aprovação (L8); SPA Gestão | Acessos 1266 (fora do escopo, vira evento)
- **Depende de:** 26 (A-26), 137 (B6-02), 8 (A-08)
- **Pronto quando:** Pedido de papel de pagamento feito por um coordenador só é concedido depois da aprovação da coordenadora financeira; quem pediu não consegue aprovar o próprio pedido; o acesso de emergência some sozinho no prazo, gera a tarefa de revisão e o dono recebe o aviso no Zapp.
- **Evidência:** rotinas-kanban-automacao.json:401-410 (GESTAO-DE-ACESSOS.md:402-413,383); rotinas-kanban-automacao.json, regras de acesso (matriz papel x ação com NEG; 'mover' por papel)

### 175. Mostrar o extrato de pontos por tarefa e abrir a contestação  `C-12`

**Sistema:** Task Gifts V2 (extrato) + Zapp (Minhas tarefas) + promo-tarefas (tarefa de revisão) · **Tipo:** tela · **Estado:** a construir

Cada pessoa vê, no Task Gifts e no Zapp, um extrato linha a linha: data, sistema, título da tarefa, origem (regra, atribuída, própria), motivo (no prazo, bônus de antecipação, atraso de N dias, estorno por reabertura, própria não pontua, acima do teto, possível conluio, prazo alterado por {papel}) e valor, com botão 'Abrir no sistema'. Se discordar, contesta a linha; isso abre uma tarefa de revisão para o chefe imediato, e a decisão vira um lançamento de ajuste auditado, nunca edição da linha original. Efeito: confiança no ranking e fim da reclamação informal.

- **Quadro:** Contestações de pontos — Aberta (todo) → Em análise (doing) → Aguardando informação (waiting) → Decidida (done) → Retirada (cancelled)
- **Regra:** Colaborador contesta um lançamento do extrato (com motivo) → Revisar contestação de pontos — {tarefa} · resp.: Chefe imediato; se o chefe criou ou prorrogou a tarefa, coordenador de RH · prazo: 16 h úteis (proposta) · conclui: por_evento: decisão registrada gera lançamento de ajuste
- **Regra:** Contestação sem decisão no prazo → Escalar pela régua de prazos · resp.: Coordenador de RH e direção (A-30) · prazo: Conforme régua · conclui: robo
- **Regra:** 1º dia útil do mês → Relatório de contestações e ajustes por departamento · resp.: Coordenador de RH · prazo: 8 h úteis · conclui: manual
- **Rotina/departamento:** Transparência da pontuação — todos os departamentos; Gestão/RH
- **Substitui no Bitrix:** nenhuma (melhoria própria)
- **Depende de:** 165 (C-02), 166 (C-03), 167 (C-04), 170 (C-07), 26 (A-26), 30 (A-30), 37 (A-37)
- **Pronto quando:** Toda linha do extrato mostra sistema, origem, motivo e link que abre a tarefa no sistema dono; contestar uma linha cria tarefa para o chefe; a decisão aparece como nova linha de ajuste e a linha original não muda.
- **Evidência:** Task_Gifts_V2.md:205-207 (task_scores e penalidades sem extrato nem tela); sistemas-lote-3.json:437-457,567-578; rotinas-kanban-automacao.json:317-327; /home/user/promo-tarefas/contratos/eventos/tarefa.concluida/v2.json (campos sistema_dono, titulo, origem, atraso)


---

## Bloco D — n8n e desligamento do Bitrix por departamento

_Substituir as 118 chamadas n8n ligadas a etapas do Bitrix (17 em URL de teste) por funcoes dos sistemas donos ou regras de tarefa, migrar o que de fato migra (tarefas avulsas abertas, modelos recorrentes), e desligar funis e robos do Bitrix departamento a departamento com criterio de pronto e volta atras. Telefonia e leads do Bitrix sao a excecao (ultimos a sair). As SPAs nao migram dados (DD-91): sao especificacao._

### 176. Limpar os acessos do Bitrix antes de mexer em qualquer funil (Onda 0)  `D-01`

**Sistema:** Bitrix24 (legado) · **Tipo:** governanca · **Estado:** a construir

Antes de desligar qualquer robô, a TI faz a higiene dos acessos do Bitrix, sem programar nada. Desativa as 2 contas ativas no departamento Ex-Colaboradores (se o dono confirmar), o convite antigo 'Claude Robô' e as contas paradas há mais de 90 dias que não voltam. Marca como chefe as coordenações de Compras, Estoque/Triagem e TI, passa os 2 terceiros para convidado (extranet) e cria um usuário técnico para as integrações no lugar da conta do Diretor. Efeito: quem saiu da empresa deixa de ver dado de cliente e de pagamento, e as chamadas que rodam até o corte deixam de depender da conta de uma pessoa.

- **Regra:** Dono confirma a lista de contas a desativar (decisão da seção 6 da gestão de acessos) → Executar a higiene de acessos do Bitrix (checklist de 5 itens: Ex-Colaboradores, convite antigo e paradas > 90 dias, chefes de Compras/Estoque/TI, 2 terceiros como convidado, usuário técnico) · resp.: TI (administrador do Bitrix) · prazo: 8 h úteis (a doc estima 'horas') · conclui: manual, com checklist obrigatório
- **Regra:** Usuário técnico de integração criado → Trocar as integrações que usam a credencial do Diretor para o usuário técnico e conferir 1 dia sem erro · resp.: TI · prazo: 8 h úteis · conclui: manual
- **Rotina/departamento:** TI / Diretoria: rotina única da Onda 0, junto com RB-001..RB-007
- **Substitui no Bitrix:** Usuários e grupos do portal: departamento Ex-Colaboradores, usuários-robô ('Claude Robô', contas genéricas 'Compras01', 'Financeiro - Pagamentos', 'Suporte Fale Fácil') e a credencial de entrada em nome do Diretor
- **Pronto quando:** A lista de usuários ativos do Bitrix não tem ninguém de Ex-Colaboradores nem o convite antigo; as 3 coordenações aparecem como chefe; os 2 terceiros estão como convidado; as integrações rodam com o usuário técnico há 1 dia sem erro.
- **Evidência:** tarefas200/rotinas-kanban-automacao.json:413-424; ECOSSISTEMA/anexos/GESTAO-DE-ACESSOS.md:501,518,525-527; ECOSSISTEMA/capitulos/08-BITRIX24-DE-PARA.md:74

### 177. Classificar as 118 chamadas ao n8n (e as 21 dos BizProc) por departamento, com destino e dono  `D-02`

**Sistema:** n8n + Bitrix24 (inventário no repositório de docs) · **Tipo:** governanca · **Estado:** parcial

O capítulo 8B já liga cada caminho chamado pelo Bitrix a um fluxo do n8n e a um herdeiro. Falta transformar isso numa tabela de decisão, com uma linha por chamada (SPA, etapa, robô, fluxo) e o destino em uma de três opções: (a) função do sistema dono com trava (NF, pagamento, cancelamento, cadastro); (b) regra de tarefa no promo-tarefas (evento cria tarefa); (c) descartar (fluxo arquivado, robô desligado, área descartada). As linhas ficam agrupadas por departamento na ordem de corte: Financeiro 1136/1238/1474/1470/1674; Compras 2212/2216/2018/1998/2074; Logística 1218/1222/1230/1452/1690; Estoque/Expedição 1506/1478; Gravação (43 chamadas da peça piloto em 10 funis e 5 de agendamento do silk); Cadastro 1328; TI 1266; Filiais 2274 = descartar. Cada linha ganha um cargo dono da integração. Efeito: nenhum robô é desligado sem saber o que fazia e quem passa a fazer.

- **Regra:** Inventário por departamento publicado → Confirmar o destino (função do sistema dono / regra de tarefa / descartar) das chamadas do seu departamento · resp.: Coordenador de cada departamento · prazo: sem prazo na doc (proposta: 16 h úteis) · conclui: manual
- **Regra:** Linha com caminho mascarado (25 no total: 6 em URL de teste, 3 em n8n/webhook de Lalamove 1690 e Cotações Comercial 2018, 16 em webhook.atomicabr) → Identificar o fluxo do n8n que atende o caminho mascarado · resp.: TI (administrador do n8n) · prazo: sem prazo na doc (proposta: 8 h úteis por caminho) · conclui: manual
- **Rotina/departamento:** TI com cada coordenação; transversal
- **Substitui no Bitrix:** 118 chamadas ao n8n em 61 modelos de robô de etapa (80 n8n/webhook, 21 webhook.atomicabr, 17 webhook-test) e 21 chamadas dentro de 20 BizProc
- **Pronto quando:** A tabela tem 118 + 21 linhas, cada uma com destino a/b/c, sistema dono, função ou regra que substitui e cargo dono; a soma por departamento dá 118; os 25 caminhos mascarados e toda linha 'NÃO VERIFICADO' têm tarefa de investigação aberta.
- **Evidência:** ECOSSISTEMA/capitulos/08b-N8N-AUTOMACOES.md:470-540 (mascarados: 482, 489, 510); PROCESSOS-BITRIX24-POR-SISTEMA.md:14,575; tarefas200/rotinas-n8n.json:9-1052

### 178. Abrir tarefa de reprocessar para o dono da integração quando uma chamada falhar  `D-03`

**Sistema:** promo-tarefas (kit de eventos e regras_tarefa) em cada sistema dono; aviso pelo Zapp Web V2 · **Tipo:** regra · **Estado:** a construir

Hoje nenhum fluxo avisa quando falha, e a regra é não criar fluxo de erro no n8n (DD-90). Durante a transição, cada sistema dono abre a tarefa 'Reprocessar integração' quando uma entrega da outbox esgota as 7 tentativas, um evento fica com erro por mais de 30 minutos ou um job agendado falha (token do Bling, rastreio, catálogo). A tarefa vai para o cargo dono definido na D-02, com aviso no Zapp. Efeito: falha de NF, pagamento ou frete passa a ser descoberta pela equipe em 30 minutos, e não pelo cliente.

- **Quadro:** Integrações | Falhas (time de TI) — Nova falha (todo) → Reprocessando (doing) → Aguardando sistema externo (waiting) → Resolvida (done) → Descartada (cancelled)
- **Regra:** Entrega da outbox esgotou as tentativas (evento integracao.falhou, a criar; base: evento_publicacao_falha / outbox_entregas) → Reprocessar {tipo do evento} para {destino} · resp.: Dono da integração por papel (tabela da D-02), cópia à TI · prazo: 0,5 h útil (30 min) · conclui: por_evento: entrega confirmada do mesmo evento_id
- **Regra:** Job agendado falhou (token Bling, rastreio, carga de catálogo) → Rodar de novo o job {nome} e conferir o resultado · resp.: Dono da integração por papel · prazo: 0,5 h útil (30 min) · conclui: por_evento: próxima execução bem-sucedida do job
- **Regra:** tarefa.atrasada de uma tarefa deste quadro → Escalar a falha ao coordenador de TI · resp.: Coordenador de TI · prazo: régua de prazos (A-30) · conclui: robo
- **Rotina/departamento:** TI, durante toda a transição (do primeiro corte até o fim da telefonia)
- **Substitui no Bitrix:** nenhuma (melhoria própria): o Bitrix e o n8n não avisam falha
- **Depende de:** 177 (D-02), 8 (A-08), 17 (A-17), 29 (A-29), 30 (A-30)
- **Pronto quando:** Derrubar de propósito o destino de teste gera, em até 30 minutos, uma tarefa no quadro 'Integrações | Falhas' para o cargo dono, com aviso no Zapp; religar e reprocessar conclui a tarefa sozinha.
- **Evidência:** tarefas200/rotinas-n8n.json:1018-1034; ECOSSISTEMA/capitulos/08b-N8N-AUTOMACOES.md:1111; tarefas200/motor-promo-tarefas.md:115

### 179. Trocar as chamadas em URL de teste do Financeiro (NF de venda 1202, pagamento automático 1276, contas a receber 1256, NF da coleta 1040) por funções do Finance com trava  `D-04`

**Sistema:** Promo Finance V2 (com o promo-tarefas do Finance) · **Tipo:** integracao · **Estado:** a construir

Essas etapas chamam o endereço de teste do n8n, que só responde com o editor aberto. Na prática, a NF de venda pelo card (1474, modelo 1202, fluxos 198/199) não sai, o 'pagamento automático' do PIX (1136, modelo 1276) não paga, e o envio do título (1674, modelo 1256) e o pedido de NF da coleta (1222, modelo 1040) não chegam. Cada uma vira função do Finance com assinatura e trava (RN-36). A NF de venda segue o modo fiscal do pedido: em 'remessa + venda após a entrega' (padrão herdado do Bitrix), sai até 3 dias depois da entrega, quando o vendedor confirma com o cliente a data e o meio de pagamento; em 'venda na saída', sai na expedição. Nos dois casos, só com NCM de 8 dígitos em todos os itens e pela empresa emissora. O pagamento automático não é herdado: todo pagamento passa pela alçada (D-06). O título a receber nasce no Finance pela regra de crédito. A venda à ordem (3º modo fiscal) é decisão pendente do dono e fica fora desta etapa.

- **Quadro:** Faturamento (Finance) — Aguardando entrega (backlog) → NF a emitir (todo) → Pendência de NCM (waiting) → Emitida (done) → Cancelada (cancelled)
- **Regra:** pedido.entregue (já registrado) de pedido no modo 'remessa + venda após a entrega' → Emitir NF de venda do pedido {n} na empresa emissora · resp.: Fila do Faturamento (analista financeiro) · prazo: até 3 dias úteis após a entrega (prazo da doc) · conclui: por_evento: nf.autorizada (já registrado) do mesmo pedido
- **Regra:** romaneio.pronto (já registrado) de pedido no modo 'venda na saída' (gatilho proposto; a doc diz só 'na expedição') → Emitir NF de venda e boleto do pedido {n} antes do despacho · resp.: Fila do Faturamento (analista financeiro) · prazo: sem prazo na doc (precisa estar pronta antes do despacho) · conclui: por_evento: nf.autorizada (já registrado) do mesmo pedido
- **Regra:** Finance bloqueia a NF por item sem NCM de 8 dígitos (evento a criar) → Resolver o NCM do item {sku} · resp.: Responsável pelo catálogo (Gifts) · prazo: sem prazo na doc · conclui: manual, conferida pelo Faturamento
- **Regra:** Coleta que pede NF (antiga etapa 'Solicitar | Emissão | Nota Fiscal' do funil 202; evento a criar) → Emitir a NF pedida para a coleta {n} pela empresa emissora (tipo da NF: NÃO VERIFICADO na doc) · resp.: Fila do Faturamento (analista financeiro) · prazo: sem prazo na doc · conclui: por_evento: nf.autorizada (já registrado)
- **Rotina/departamento:** Financeiro / Faturamento: emissão de NF de venda conforme o modo fiscal, NF pedida na coleta, contas a receber
- **Substitui no Bitrix:** SPA 1474 funil 452 «Emissão | Automática» modelo 1202 (2 chamadas: nfe-bling e nfe-bling-endereco-diferente); SPA 1136 funil 104 «⚡ Pagamento | Automático» modelo 1276; SPA 1674 funil 718 «Preparar» modelo 1256 (2 chamadas); SPA 1222 funil 202 «Solicitar | Emissão | Nota Fiscal» modelo 1040 (2 chamadas)
- **Depende de:** 177 (D-02), 178 (D-03), 4 (A-04), 15 (A-15), 16 (A-16)
- **Pronto quando:** Em modo sombra por 5 dias úteis, o Finance registra a NF de cada pedido conforme o modo fiscal (na entrega, no modo remessa; antes do despacho, no modo venda na saída) e o relatório bate 100% com o que o time emitiu à mão. Nenhum pedido em 'venda na saída' recebe tarefa de NF na entrega. Um item sem NCM de 8 dígitos bloqueia a NF e abre a tarefa. As 7 chamadas webhook-test dos funis 1474, 1136, 1674 e 1222 estão marcadas no inventário da D-02 como 'substituída por função do Finance' ou, no caso do 1276, 'descartada'.
- **Evidência:** ECOSSISTEMA/capitulos/08b-N8N-AUTOMACOES.md:482,487-488; ECOSSISTEMA/capitulos/03-JORNADA-DO-PEDIDO.md:262-266,1210,1456,2201,2206; ECOSSISTEMA/anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:1099-1101,1124; tarefas200/rotinas-n8n.json:116-159,216-236; tarefas200/regras.json:30

### 180. Trocar as demais chamadas em URL de teste: frete 2272, cancelamento XBZ/SPOT 3076, comprovante de entrega 4436, cotação ao fornecedor, acessos 1266 e agendamentos do silk  `D-05`

**Sistema:** Loggi Flow V2, Promo Supply V2, Promo Champions V2.1 (avisos pelo Zapp), Fast Gravações V2 · **Tipo:** integracao · **Estado:** a construir

As outras 10 chamadas de teste também não chegam ao fluxo de produção. A cotação automática do Planejamento (1452, modelo 2272, fluxo 114 desligado) vira função de cotação do Loggi. O cancelamento SPOT pelo card (2216, modelo 3076, fluxo 98) vira função do Supply que só fecha com o status 'cancelado' devolvido pelo fornecedor. O comprovante de entrega (1230, modelo 4436, fluxo 150) vira o evento pedido.entregue com o comprovante, que abre o pós-venda no Champions. A cotação ao fornecedor (2212, fluxo 154) sai pelo Zapp, uma por fornecedor marcado. A chamada mascarada da Gestão de Acessos 1266 e os 5 agendamentos de silk (1296, 1304, 1970 ×2, 2050, robôs já desligados) são descartados; a agenda da gravação fica no Fast.

- **Quadro:** Pós-venda (Champions) — Entregue (todo) → Contato de pós-venda (doing) → Aguardando cliente (waiting) → Concluído (done) → Cancelado (cancelled)
- **Regra:** pedido.entregue (já registrado) com comprovante → Iniciar o pós-venda do pedido {n} · resp.: Vendedor dono da carteira (lido do Singu) · prazo: sem prazo na doc · conclui: manual
- **Regra:** Fornecedor recusou o cancelamento pela API (evento compra.cancelamento_recusado, a criar) → Ligar ao fornecedor e confirmar o cancelamento da OC {oc} · resp.: Comprador da OC (campo do evento) · prazo: sem prazo na doc · conclui: por_evento: compra.cancelada (a criar), só com status 'cancelado' do fornecedor
- **Regra:** Cotação de frete do Loggi devolveu as cotações (evento frete.cotado, a criar) → Escolher a transportadora do pedido {n} · resp.: Fila da Logística (Coordenador de Logística) · prazo: sem prazo na doc · conclui: por_evento: frete contratado (a criar)
- **Rotina/departamento:** Logística (cotação de frete, entrega), Compras (cancelamento, cotação), Comercial (pós-venda), Gravação (agenda)
- **Substitui no Bitrix:** SPA 1452 funil 424 «Cotação | Automática» modelo 2272; SPA 2216 funil 1596 «⛔ Solicitar | Cancelamento | Pedido» modelo 3076; SPA 1230 funil 194 «Material | Entregue» modelo 4436; SPA 2212 (Enviar-Mensagem-COT-Fornecedor-Compras em teste); SPA 1266 Gestão de Acessos (mascarado); funis 1296, 1304, 1970, 2050 (Buscar-DataeHora-Agendamento-Silk, desligados)
- **Depende de:** 177 (D-02), 178 (D-03), 10 (A-10), 14 (A-14), 15 (A-15), 23 (A-23), 35 (A-35)
- **Pronto quando:** Uma OC de teste da SPOT só fecha como cancelada com o 'cancelado' do fornecedor; um pedido entregue de teste cria a tarefa de pós-venda para o vendedor da carteira; as 10 chamadas estão no inventário como 'substituída' ou 'descartada', somando as 17 com a D-04.
- **Evidência:** ECOSSISTEMA/capitulos/08b-N8N-AUTOMACOES.md:481-486; ECOSSISTEMA/capitulos/03-JORNADA-DO-PEDIDO.md:1207,1387,2352; tarefas200/rotinas-n8n.json:537-555,611-628,770-822,842-858

### 181. Trocar os fluxos de dinheiro (#1, #3, #8, #219, #148/#149, #49, #291) por funções do Finance e do Supply com trava  `D-06`

**Sistema:** Promo Finance V2 (paga) + Promo Supply V2 (pede e envia o comprovante) + Singu V2 (dono da chave PIX) · **Tipo:** aprovacao · **Estado:** parcial

Os fluxos que mexem em dinheiro não têm trava: o #3 paga sem consultar a marca de 'já pago', o #219 valida todas as chaves PIX com 3 UPDATE sem filtro, o #148 e o #149 mandam o mesmo comprovante duas vezes, o #49 marca 'pago' por um endereço aberto sem senha e o #291 responde 'APROVADO' a qualquer aviso do Asaas. No lugar: o Supply pede o pagamento (integral, 50% de entrada ou 50% restante, este só depois da triagem). O Finance confere os dados (#1), aprova na alçada (até R$ 5.000 o analista financeiro, acima só a coordenadora financeira, somando o dia por fornecedor, sem autoaprovação) e paga só na chave validada, uma chave por vez, com titular igual ao CNPJ e troca com 24 h de espera e videochamada. Depois gera o comprovante (#8) e avisa 'pago'; o Supply envia o comprovante uma vez pelo Zapp, e aviso do Asaas ou do Inter só dá baixa depois de conferido. É o primeiro corte (RB-008..016): dinheiro nunca pula trava (RN-36).

- **Quadro:** Contas a Pagar (Finance) — Pedido recebido (backlog) → Dados incompletos (waiting) → Aguardando aprovação (waiting) → Aprovado - a pagar (todo) → Pagando (doing) → Pago com comprovante (done) → Recusado / cancelado (cancelled)
- **Regra:** pagamento.solicitado (já registrado) sem valor, chave PIX, favorecido ou banco → Completar os dados do pagamento a {fornecedor} · resp.: Comprador que pediu (campo do evento) · prazo: sem prazo na doc · conclui: por_evento: conta_pagar.criada (já registrado) com dados completos
- **Regra:** conta_pagar.criada (já registrado) → Aprovar ou recusar, com motivo, o pagamento de R$ {valor} a {fornecedor} · resp.: Alçada pela soma do dia por fornecedor: até R$ 5.000 analista financeiro; acima, coordenadora financeira; quem pediu não aprova · prazo: 2 h úteis (prazo de aprovação do Finance, RN-16) · conclui: por decisão registrada (A-26), que publica conta_pagar.liberada
- **Regra:** fornecedor.chave_pix.bloqueada (já registrado) → Confirmar a chave PIX com o fornecedor e anexar a videochamada da troca · resp.: Comprador do fornecedor · prazo: 24 h de espera da troca · conclui: por_evento: fornecedor.chave_pix.validada (já registrado)
- **Regra:** pagamento.efetuado (já registrado) → Enviar o comprovante ao fornecedor (uma vez, pelo Zapp) e liberar a coleta · resp.: Comprador da OC · prazo: sem prazo na doc · conclui: manual; a coluna 'Pago com comprovante' exige o anexo (A-25)
- **Rotina/departamento:** Financeiro Contas a Pagar + Compras: pagar fornecedor, validar chave PIX, enviar comprovante, baixa e retorno bancário
- **Substitui no Bitrix:** SPA 1136 Contas a Pagar (funil 104; robôs pix-validar e Enviar-Comprovante-fornecedor); BizProc 4764/4766; SPA 2216 (Enviar-Comprovante-Pagamento ×2); aprovações vivas 1270/1272 (acima de R$ 3.000, substituídas pela alçada da DD-43); webhooks /baixa-pagamento e asaas
- **Depende de:** 177 (D-02), 178 (D-03), 179 (D-04), 16 (A-16), 25 (A-25), 26 (A-26), 27 (A-27)
- **Pronto quando:** Testes passam: validar 1 chave não altera as outras; o mesmo pagamento enviado 2 vezes paga 1; um aviso falso do Asaas não dá baixa; 'pago' sem aprovação ou sem comprovante é recusado; o comprovante sai 1 vez pelo Zapp; 5 dias úteis em modo sombra batendo com o pagamento manual.
- **Evidência:** tarefas200/rotinas-n8n.json:9-115,276-291; ECOSSISTEMA/capitulos/08b-N8N-AUTOMACOES.md:496-497,514,766-776; PROCESSOS-BITRIX24-POR-SISTEMA.md:570,620

### 182. Recriar as colunas dos grupos 'TIME | ARTES' e 'TIME | COMPRAS' como quadros  `D-07`

**Sistema:** Promo Design V2 (TIME | ARTES) e Promo Supply V2 (TIME | COMPRAS) · **Tipo:** kanban · **Estado:** parcial

Os grupos do Bitrix têm colunas próprias no kanban de tarefas. Cada grupo vira um quadro no sistema do time, com as mesmas colunas e a mesma ordem, cada coluna ligada a um status do motor, mais a coluna de cancelada com motivo. O banco já aceita colunas por time (tarefa_colunas), mas o quadro principal ainda desenha 5 colunas fixas: depende da A-02. Efeito: Artes e Compras abrem o sistema novo e encontram o quadro que já usam.

- **Quadro:** TIME | ARTES (Design) e TIME | COMPRAS (Supply) — ARTES: Aguardando (todo) → ARTES: Em andamento (doing) → ARTES: Revisão Pendente (waiting) → ARTES: Concluída (done) → ARTES: Cancelada (cancelled) → COMPRAS: Compra pendente (todo) → COMPRAS: Materiais comprados (doing) → COMPRAS: Gravação pendente (waiting) → COMPRAS: Aprovar Fechamento (waiting) → COMPRAS: Concluída (done) → COMPRAS: Pendências (waiting) → COMPRAS: Cancelada (cancelled)
- **Regra:** Tarefa entra na coluna 'Revisão Pendente' (robô de coluna) → Revisar a arte {titulo} · resp.: Coordenador de design · prazo: 8 h úteis (prazo de layout, RN-16) · conclui: manual (move para Concluída ou devolve para Em andamento)
- **Regra:** Tarefa entra na coluna 'Aprovar Fechamento' (robô de coluna) → Aprovar o fechamento do pedido {n} · resp.: Coordenador de compras · prazo: sem prazo na doc · conclui: por decisão registrada (A-26)
- **Rotina/departamento:** Artes (fila de criação e revisão) e Compras (compra, gravação e fechamento por pedido)
- **Substitui no Bitrix:** Kanbans dos grupos de trabalho 'TIME | ARTES' e 'TIME | COMPRAS' (tarefas dos grupos, não SPAs)
- **Depende de:** 2 (A-02), 3 (A-03), 4 (A-04), 13 (A-13), 19 (A-19), 26 (A-26)
- **Pronto quando:** O quadro do time no Design e no Supply mostra exatamente essas colunas, na ordem. Arrastar entre elas grava o status certo. 'Revisão Pendente', 'Gravação pendente', 'Aprovar Fechamento' e 'Pendências' pedem motivo. A cancelada exige motivo da lista fechada.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:547-550,627

### 183. Fazer o fluxo 'tarefa a partir de OC + fechamento' e o cerebro-pend-bx01 criarem tarefa no promo-tarefas  `D-08`

**Sistema:** Promo Supply V2 e Promo Design V2 (regras_tarefa) + promo-tarefas (entrada do Cérebro pela API de tarefas) · **Tipo:** regra · **Estado:** parcial

O fluxo legado (#57 desligado, #117 arquivado) lia as planilhas de OC e de fechamento a cada 1 a 3 minutos e criava no Bitrix uma tarefa por pedido para um usuário fixo. O #103 (cerebro-pendencias-bitrix) cria às 07h uma tarefa no Bitrix por pendência vencida e está com erro. Agora o Supply cria a tarefa do pedido a partir dos eventos os.fechada e compra.emitida, que já existem, com responsável por papel e não por usuário fixo. As pendências do Cérebro entram pela API de tarefas e aparecem em 'Minhas tarefas' do Zapp, e as planilhas deixam de ser fonte.

- **Quadro:** TIME | COMPRAS (Supply) — Compra pendente (todo) → Materiais comprados (doing) → Gravação pendente (waiting) → Aprovar Fechamento (waiting) → Concluída (done) → Pendências (waiting)
- **Regra:** os.fechada (já registrado) → Comprar o material do pedido {n} (coluna Compra pendente) · resp.: Fila do time de Compras · prazo: sem prazo na doc (alerta de compra pendente > 24 h, 08b:627) · conclui: por_evento: compra.emitida (já registrado) do mesmo pedido
- **Regra:** compra.emitida (já registrado) → Acompanhar a OC {oc} do pedido {n} até a entrada (coluna Materiais comprados) · resp.: Comprador da OC (campo do evento) · prazo: sem prazo na doc · conclui: por_evento: triagem.ok (já registrado)
- **Regra:** Agenda diária 07h: pendência do Cérebro vencida ou sem data → Pendência: {titulo} · resp.: Responsável da pendência (campo) ou fila de TI · prazo: prazo da pendência · conclui: manual
- **Rotina/departamento:** Compras / Artes (tarefa por pedido) e TI (pendências do Cérebro)
- **Substitui no Bitrix:** Tarefas criadas no Bitrix pelos fluxos n8n #57/#117 (planilhas de OC e de Fechamento, responsável fixo) e #103 cerebro-pendencias-bitrix
- **Depende de:** 182 (D-07), 8 (A-08), 23 (A-23), 37 (A-37), 38 (A-38)
- **Pronto quando:** Uma O.S. fechada de teste cria 1 tarefa (e não 2, se o evento se repetir) em 'Compra pendente' para a fila de Compras; a OC emitida a conclui. Uma pendência do Cérebro aparece às 07h em 'Minhas tarefas' do Zapp. Os fluxos #57, #117 e #103 estão desligados, e nenhuma tarefa nova chega ao Bitrix pelo n8n.
- **Evidência:** tarefas200/rotinas-n8n.json:663-679,1001-1017; ECOSSISTEMA/capitulos/08b-N8N-AUTOMACOES.md:255,332,428,1252; tarefas200/motor-promo-tarefas.md:133

### 184. Escrever a regra que substitui cada um dos 54 BizProc apagados e desligar os BizProc 4740-4746 de Filiais  `D-09`

**Sistema:** Bitrix24 (legado) + documento de regras substitutas · **Tipo:** governanca · **Estado:** a construir

Há 181 robôs que mandam iniciar 54 BizProc já apagados, então a cadeia 'robô cria o cartão, BizProc preenche' para no 2º passo. Nenhum é recriado. Para cada um se escreve, em uma linha, a regra que o substitui: função do sistema dono, regra evento cria tarefa em outro quadro (A-20) ou 'sem herdeiro'. Ao mesmo tempo, os BizProc 4740-4746 do Negócio Distribuído | Filiais 2274, área descartada (DD-06) que segue ativa, são desligados junto com os fluxos n8n 135, 136 e 147 que eles chamam.

- **Regra:** Lista dos 54 BizProc apagados, com os 181 robôs que os chamam, distribuída por departamento → Escrever a regra substituta (função do dono / regra de tarefa / sem herdeiro) de cada BizProc do seu departamento · resp.: Coordenador de cada departamento, com a TI · prazo: sem prazo na doc · conclui: manual
- **Regra:** Decisão DD-06 (filiais descartadas) em vigor → Desligar os BizProc 4740, 4742, 4744 e 4746 e os fluxos n8n 135, 136 e 147 · resp.: TI (administrador do Bitrix e do n8n) · prazo: 8 h úteis · conclui: manual, conferida com 7 dias sem execução
- **Rotina/departamento:** TI com as coordenações; transversal
- **Substitui no Bitrix:** 181 chamadas 'iniciar BizProc' para 54 modelos apagados (ex.: robôs 736, 1810, 2454, 1110, 1018, 1500, 1538, 3278); BizProc 4740-4746 da SPA 2274 Negócio Distribuído | Filiais e robô Pedidos-Separados-Filial
- **Depende de:** 177 (D-02)
- **Pronto quando:** Uma tabela com 54 linhas, citando os 181 robôs, cada uma com a regra substituta ou 'sem herdeiro', sem nenhum BizProc recriado; 4740-4746 desligados, sem execução em 7 dias; a SPA 2274 sem robô ativo.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:14,538,574; ECOSSISTEMA/capitulos/08b-N8N-AUTOMACOES.md:503,535-536; ECOSSISTEMA/anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:97,1611,2005

### 185. Migrar as 107 tarefas avulsas abertas e os 3 modelos recorrentes 'Comprovantes'  `D-10`

**Sistema:** promo-tarefas no sistema do time de cada responsável (aparece em 'Minhas tarefas' do Zapp) · **Tipo:** rotina · **Estado:** parcial

No corte de cada área, as tarefas avulsas abertas do Bitrix (107 desde 01/10, da diretoria e das coordenações, todas com responsável e prazo, muitas com checklist) entram como tarefa 'avulsa' no sistema do time do responsável. Levam criador, responsável, prazo, checklist e o link do original (RB-219 a RB-221). Os 3 modelos recorrentes 'Comprovantes' (parados desde 10/2024, com 158 pendentes) viram recorrência do módulo. O dono decide se as 158 pendentes antigas migram ou são encerradas; a proposta é não migrar. Tarefa fechada não migra, nenhum dado de SPA migra (DD-91), e o prazo migrado só muda por quem criou ou pelo chefe do responsável (já no banco).

- **Quadro:** Quadro padrão do time do responsável — A fazer (todo) → Fazendo (doing) → Aguardando (waiting) → Concluída (done) → Cancelada (cancelled)
- **Regra:** Corte do Bitrix da área (cartão da D-12 entra em 'Cortado') → Conferir as tarefas migradas do Bitrix (quantidade, responsável, prazo, checklist) · resp.: Coordenador da área · prazo: 8 h úteis (proposta; a doc não fixa) · conclui: manual
- **Regra:** Recorrência 'Comprovantes' (periodicidade original do modelo) → Anexar os comprovantes do período · resp.: Papel do responsável original · prazo: prazo do modelo original · conclui: manual, com anexo obrigatório (A-25)
- **Rotina/departamento:** Diretoria e coordenações (todas as áreas), no dia do corte de cada uma
- **Substitui no Bitrix:** Tarefas avulsas do módulo Tarefas e projetos (107 desde 01/10) e os 3 modelos recorrentes 'Comprovantes'
- **Depende de:** 1 (A-01), 6 (A-06), 7 (A-07), 25 (A-25), 32 (A-32), 37 (A-37)
- **Pronto quando:** O número de tarefas abertas no Bitrix no dia do corte é igual ao de migradas, por área, conferido antes, logo depois e 7 dias depois; cada tarefa tem responsável, prazo e checklist iguais aos do original; os 3 modelos geram a próxima ocorrência no banco sem ação manual.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:16,545-546; tarefas200/rotinas-decisoes.json:44-60; ECOSSISTEMA/capitulos/08-BITRIX24-DE-PARA.md:75; ECOSSISTEMA/capitulos/09-ESTADO-REAL-E-PLANO.md:111-116; tarefas200/motor-promo-tarefas.md:208-211

### 186. Levar ao dono os 6 destinos contraditórios antes do corte das áreas afetadas  `D-11`

**Sistema:** Singu V2, Promo Supply V2, Loggi Flow V2, Promo Gifts V4, Promo Finance V2, Estoki V2 (conforme a decisão) · **Tipo:** governanca · **Estado:** decisão pendente do dono

A própria doc dá dois destinos para 6 processos, e o plano não escolhe por conta própria. São eles: Homologação de fornecedor 1632 (Singu ou Supply), Validação | Transporte 1810 (Singu ou Loggi), Cotações | Comercial 2018 (Supply, Gifts ou 'nada lá'), Créditos | Fornecedores 1752 (Finance pelo cap. 08 ou 'Supply hoje'; a doc recomenda o Finance), Box 1510 (Estoki pelo plano-D5 ou o código atual no Loggi) e Estoque | Entrada 1478 (não herdar ou herdeiro Estoki; a doc sugere herdar só a regra 'Executar Triagem'). Cada um vai ao dono com as duas fontes e a recomendação da doc. O 1752 é o primeiro a pedir, porque trava já o primeiro corte (Financeiro Contas a Pagar, onde a D-14 o põe) e também o de Compras. Sem as outras decisões, não cortam Compras (1632, 2018), Comercial (2018, se for para o Gifts), Logística (1810, 1510), Estoque/Expedição (1510, 1478) nem Cadastros (1632 e 1810, se forem para o Singu).

- **Regra:** Data de corte marcada para uma área com destino pendente → Decidir o destino de {processo} (fonte A x fonte B, recomendação da doc) · resp.: Dono (diretoria) · prazo: sem prazo na doc; precisa estar decidido antes de o cartão da área ir para 'Pronto para corte' · conclui: por decisão registrada (A-26), anotada como nova DD
- **Rotina/departamento:** Diretoria; afeta Compras, Logística, Estoque/Expedição e Financeiro
- **Substitui no Bitrix:** Funil 1632 da SPA 2212; SPA 1810 Validação | Transporte; SPA 2018 Cotações | Comercial; SPA 1752 Créditos | Fornecedores; SPA 1510 Box; SPA 1478 Estoque | Entrada (robô 2154)
- **Depende de:** 26 (A-26)
- **Pronto quando:** As 6 decisões registradas com data. O quadro e as regras do destino escolhido estão configurados no sistema decidido. Nenhuma das áreas afetadas passa para 'Pronto para corte' com destino em aberto.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:602-611

### 187. Definir o 'pronto para corte' e a volta atrás de cada departamento, na ordem da jornada  `D-12`

**Sistema:** promo-tarefas (quadro de TI/Diretoria) + Bitrix24 · **Tipo:** corte · **Estado:** a construir

Cada departamento ganha um cartão num quadro de corte. Ordem proposta: Financeiro Contas a Pagar (RB-008..016), Compras, Artes, Estoque/Expedição, Gravação/Manuseio, Logística, Financeiro (receber e faturar), DP, Comercial, Cadastros e, por último, telefonia e leads (D-16). O cap. 09 sugere outra ordem: pagar, Compras, Comercial, Orçamento e arte, Logística, Triagem e estoque, Gravação, Manuseio, receber e faturar, Telefonia, RH/DP, TI, Limpeza e Cadastros por último. O dono escolhe, e a telefonia espera a D-16 em qualquer ordem. 'Pronto para corte' quer dizer: todos os cartões da área construídos e testados; quadro configurado; regras ligadas com os eventos existindo no registro; 5 dias úteis em modo sombra nos fluxos que movem dinheiro, NF ou rastreio; 2 semanas em paralelo com pedido real conferido no banco; 2 semanas sem ninguém mover cartão no funil do Bitrix; pontes dos sistemas novos da área que escrevem no Bitrix prontas para desligar (Onda 8); cartões de prova da área (RB-210 em diante) aprovados; dono avisado. A volta atrás fica escrita em 3 linhas: religar robôs e funis pela configuração exportada, religar o fluxo n8n da área e manter as tarefas abertas no sistema novo.

- **Quadro:** Corte do Bitrix (TI / Diretoria) — Preparando (backlog) → Em modo sombra (doing) → Em paralelo (2 semanas) (doing) → Pronto para corte - aguardando dono (waiting) → Cortado - acompanhamento 7 dias (doing) → Voltou atrás - em correção (waiting) → Concluído (done)
- **Regra:** Cartão do departamento entra em 'Pronto para corte' → Autorizar o corte do Bitrix em {departamento} (checklist de pronto e plano de volta atrás anexados) · resp.: Dono (diretoria) · prazo: sem prazo na doc · conclui: por decisão registrada (A-26)
- **Regra:** Agenda diária enquanto o cartão está em 'Em paralelo' → Conferir o uso do funil do Bitrix em {departamento} (cartões movidos por pessoa no dia) · resp.: TI · prazo: 8 h úteis · conclui: manual, com a contagem anexada
- **Regra:** Cartão entra em 'Cortado - acompanhamento 7 dias' → Acompanhar erros, envios falhos e prazos estourados do dia em {departamento} · resp.: Responsável do setor (coordenador) · prazo: 8 h úteis, por 7 dias (cadência) · conclui: manual; falha em dinheiro, NF ou cancelamento sem solução no dia leva o cartão para 'Voltou atrás'
- **Rotina/departamento:** Transversal: Diretoria decide, TI executa, coordenador de cada área acompanha
- **Substitui no Bitrix:** Todos os funis e robôs de cada departamento (SPAs da seção 8.2 do DE-PARA)
- **Depende de:** 177 (D-02), 178 (D-03), 186 (D-11), 12 (A-12), 13 (A-13), 23 (A-23), 26 (A-26), 32 (A-32)
- **Pronto quando:** Existe um cartão por departamento no quadro 'Corte do Bitrix', com o checklist de pronto (cartões da área testados, quadro, regras/eventos, sombra, paralelo, 2 semanas sem uso, pontes da Onda 8, cartões de prova, dono avisado) e a volta atrás em 3 linhas; a ordem dos cortes foi confirmada pelo dono. O cartão do Financeiro Contas a Pagar chega a 'Pronto para corte' com todos os itens marcados.
- **Evidência:** tarefas200/rotinas-n8n.json:1035-1052; ECOSSISTEMA/capitulos/09-ESTADO-REAL-E-PLANO.md:111-116,217-230; ECOSSISTEMA/capitulos/08b-N8N-AUTOMACOES.md:94-100

### 188. Comunicar e treinar cada departamento no dia do corte  `D-13`

**Sistema:** promo-tarefas + Zapp Web V2 (comunicado) · **Tipo:** rotina · **Estado:** a construir

Quando o dono autoriza o corte de uma área, o motor abre o pacote de entrada em uso. Ele inclui um roteiro de 1 página por tela para o responsável do setor, um comunicado no Zapp com o que muda, a data e quem chamar, o treino curto do time no dia e o termo de ciência RN-36 assinado por cada usuário. Depois vêm 7 dias de acompanhamento. O Bitrix era usado como chat e CRM (tarefas: 14% de uso), por isso o treino foca em onde a tarefa aparece agora (quadro do time e 'Minhas tarefas' do Zapp). Efeito: ninguém chega no dia seguinte sem saber onde está o próprio trabalho.

- **Quadro:** Corte do Bitrix (TI / Diretoria) — Pronto para corte - aguardando dono (waiting) → Cortado - acompanhamento 7 dias (doing)
- **Regra:** Corte autorizado pelo dono (decisão da D-12) → Preparar o roteiro de 1 página de cada tela nova de {departamento} · resp.: Responsável do setor (coordenador) · prazo: 16 h úteis antes do corte (proposta) · conclui: manual, com anexo obrigatório
- **Regra:** Corte autorizado pelo dono → Publicar no Zapp o comunicado do corte de {departamento} · resp.: TI / Diretoria · prazo: 8 h úteis antes do corte (proposta) · conclui: manual
- **Regra:** Dia do corte → Treinar o time de {departamento} no sistema novo · resp.: Coordenador do departamento · prazo: no dia do corte · conclui: manual, com lista de presença
- **Regra:** Dia do corte → Assinar o termo de ciência (RN-36) · resp.: Cada usuário do departamento (fila do time) · prazo: 8 h úteis · conclui: manual
- **Rotina/departamento:** Cada departamento, no dia do seu corte
- **Substitui no Bitrix:** nenhuma (melhoria própria)
- **Depende de:** 187 (D-12), 29 (A-29), 37 (A-37)
- **Pronto quando:** Antes de desligar os funis da área, todos os usuários do departamento têm o termo assinado e a tarefa de treino concluída, os roteiros estão anexados e o comunicado foi enviado no Zapp.
- **Evidência:** ECOSSISTEMA/capitulos/09-ESTADO-REAL-E-PLANO.md:111-116,124-129; tarefas200/rotinas-n8n.json:1035-1052

### 189. Desligar funis e robôs do Bitrix por departamento e deixar as SPAs só para leitura  `D-14`

**Sistema:** Bitrix24 (legado) + n8n · **Tipo:** corte · **Estado:** a construir

Na ordem da D-12, com o corte autorizado e o time treinado, a TI faz cinco coisas. (1) Exporta a configuração do funil para a volta atrás. (2) Desliga os robôs das etapas do departamento e os fluxos do n8n que gravam no Bitrix (8B.4 item 3), depois do modo sombra. (3) Desliga as pontes dos sistemas novos da área que ainda escrevem no Bitrix (DE-PARA 8.4, Onda 8): por exemplo, as funções do Finance no corte do Financeiro, o bitrix24-sync do Fast na Gravação, o bitrix24-integration do Loggi e o bitrix24-sync do Lalamove na Logística. (4) Tira a escrita das SPAs, que ficam somente leitura como especificação. (5) Migra as tarefas abertas (D-10). Grupos por área: Financeiro CP (1136, 1140, 1238, 1242, 1752 conforme D-11); Compras (2212, 2216, 2226, 1370, 1632 e 2018 conforme D-11); Artes (1114, 1118, 2042); Estoque/Expedição (1502, 1506, 2178, 2186, 2194, 1744, 1510 e 1478 conforme D-11); Gravação/Manuseio (as 20 SPAs de gravação, 1702, 1518); Logística (1452, 1218, 1222, 1226, 1230, 1234, 1690, 1810 conforme D-11); Financeiro receber/faturar (1474, 1470, 1674, 1432, 2006); DP (cerca de 25 SPAs); Comercial (Negócio funis 30/0/42, 2054, 1954, 2010, Orçamento, 2284). Lead e telefonia ficam para a D-16.

- **Quadro:** Corte do Bitrix (TI / Diretoria) — Cortado - acompanhamento 7 dias (doing) → Voltou atrás - em correção (waiting) → Concluído (done)
- **Regra:** Corte de {departamento} autorizado e treino concluído (D-13) → Desligar robôs e funis de {departamento} (checklist: exportar configuração, desligar robôs, desligar fluxos n8n da área, SPAs só leitura, conferir 0 execuções em 24 h) · resp.: TI (administrador do Bitrix e do n8n) · prazo: 8 h úteis · conclui: manual, com checklist obrigatório
- **Regra:** Cartão vai para 'Voltou atrás - em correção' → Religar os funis e fluxos de {departamento} pelo plano de volta atrás · resp.: TI · prazo: no mesmo dia útil · conclui: manual
- **Rotina/departamento:** TI, departamento a departamento
- **Substitui no Bitrix:** Funis, etapas e robôs das SPAs de cada departamento (246 etapas com robô em 107 funis) e os fluxos n8n ligados a elas
- **Depende de:** 179 (D-04), 180 (D-05), 181 (D-06), 184 (D-09), 185 (D-10), 186 (D-11), 187 (D-12), 188 (D-13)
- **Pronto quando:** No departamento cortado: 0 robôs ativos, 0 chamadas ao n8n em 7 dias, 0 escritas no Bitrix vindas dos sistemas novos da área em 7 dias (log de entrada do Bitrix), SPAs sem edição para usuários comuns, tarefas abertas migradas e conferidas, e toda chamada do inventário da área com função ou regra substituta funcionando.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:13-16; ECOSSISTEMA/capitulos/08-BITRIX24-DE-PARA.md:40-78,99-118; ECOSSISTEMA/capitulos/08b-N8N-AUTOMACOES.md:88-101; ECOSSISTEMA/capitulos/09-ESTADO-REAL-E-PLANO.md:217-226

### 190. Desligar o envio tributário do Tributus ao Bitrix e o espelho do CRM no Fator X  `D-15`

**Sistema:** Promo Finance V2 (Tributus) e Fator X V2 · **Tipo:** integracao · **Estado:** a construir

Entre as pontes que ainda escrevem no Bitrix (DE-PARA 8.4), duas pedem cuidado próprio. A primeira é a função 'enviar-bitrix24-tributario' do Tributus (dentro do Finance): ela manda dado tributário, mas não se sabe qual (NÃO VERIFICADO). Antes de desligar, confere-se o que ela envia e se alguém lê. Ela sai no corte do Financeiro (receber e faturar), junto com as outras 5 funções do Finance que escrevem no Bitrix (bitrix24-sync, bitrix24-webhook, log-sped-bitrix24, sincronizar-anomalia-bitrix24, sync-profile-to-bitrix; RB-205), e o dado fica só no Finance. A segunda é o Fator X, que espelha o CRM do Bitrix e cria negócio, contato e tarefa lá; o acesso falha 4 vezes e está 'morto na prática'. O espelho sai no corte do Comercial: o bot passa a ler o Singu e o Champions (espelho por external_ref, ainda a construir), e o que ele criava como tarefa vira regra no promo-tarefas.

- **Regra:** Cartão do Financeiro (receber e faturar) entra em 'Em paralelo' → Conferir o que o 'enviar-bitrix24-tributario' envia e quem lê esse dado no Bitrix · resp.: Analista financeiro, com a TI · prazo: sem prazo na doc · conclui: manual
- **Regra:** Corte do Financeiro (receber e faturar) autorizado → Desligar a função tributária do Bitrix e remover o segredo do Bitrix do Finance · resp.: TI · prazo: 8 h úteis · conclui: manual
- **Regra:** Corte do Comercial autorizado → Desligar o espelho do CRM e a criação de negócio, contato e tarefa do Fator X no Bitrix, e revogar o acesso OAuth · resp.: TI · prazo: 8 h úteis · conclui: manual
- **Rotina/departamento:** Financeiro (fiscal) e Comercial (bots), com a TI
- **Substitui no Bitrix:** Entradas de dados no Bitrix: função enviar-bitrix24-tributario (Tributus) e o espelho do CRM do Fator X (webhook, REST, OAuth)
- **Depende de:** 187 (D-12), 189 (D-14)
- **Pronto quando:** Nenhuma escrita no Bitrix em 7 dias vinda das 6 funções do Finance (RB-205) nem do Fator X (log de entrada do Bitrix); segredo e OAuth do Bitrix removidos dos dois sistemas; o dado tributário consultado no Finance.
- **Evidência:** ECOSSISTEMA/capitulos/B-MATRIZ-DE-INTEGRACOES.md:124,382,756,761-764; ECOSSISTEMA/capitulos/08-BITRIX24-DE-PARA.md:110; ECOSSISTEMA/anexos/PLANO-REPLICACAO-BITRIX.md:351; ECOSSISTEMA/anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:1959; ECOSSISTEMA/anexos/REGISTRO-DE-MUDANCAS-1.1.md:789

### 191. Deixar telefonia e criação de lead por último e desligar só quando Hello e Zapp emitirem lead.criado  `D-16`

**Sistema:** Hello V3 (telefonia), Zapp Web V2 (WhatsApp), Promo Champions V2.1 (distribuição), Singu V2 (lead), Bitrix24 (legado) · **Tipo:** corte · **Estado:** a construir

A telefonia e o lead são o uso real do Bitrix hoje: 1.768 ligações desde 01/11, e 473 dos 474 leads desde 01/11 nasceram de ligação de número desconhecido (20.122 leads no total). O Zapp e o Hello ainda criam lead no Bitrix [DEFEITO], e o evento lead.criado não existe. O desligamento só acontece quando: (1) as 5 linhas da Fale Fácil estão no tronco do Hello (plano-D29, com operadora e custo pendentes); (2) Hello e Zapp publicam lead.criado e param de criar lead no Bitrix (Zapp #3663; RB-031, RB-196), sendo lead só a ligação de entrada de número que o Singu não conhece; (3) o Champions distribui pela fila do gestor comercial (RN-06). Então migram os leads de ligação de entrada e as gravações (RB-219..221; a janela de 90 dias é recomendação, DEC-18 pendente), e a telefonia e os robôs do Lead são desligados.

- **Quadro:** Leads | Distribuição (Champions) — Novo lead (backlog) → Distribuído (todo) → Em atendimento (doing) → Aguardando cliente (waiting) → Virou orçamento (done) → Perdido (cancelled)
- **Regra:** lead.criado (a criar), publicado pelo Hello ou pelo Zapp → Distribuir o lead {nome} · resp.: Gestor comercial (fila única, RN-06) · prazo: 1 h útil (RN-16) · conclui: por_evento: lead.atribuido (a criar)
- **Regra:** lead.atribuido (a criar) → Fazer o 1º contato com {lead} · resp.: Vendedor atribuído (campo do evento) · prazo: 1 h útil (RN-16); parado 10 dias = alerta, 15 dias volta ao gestor (RN-20) · conclui: por_evento: orcamento.criado (já registrado), ou manual com motivo de perda
- **Regra:** Hello e Zapp com lead.criado há 2 semanas e 0 leads novos no Bitrix → Desligar a telefonia e os robôs do Lead no Bitrix, depois de migrar os leads de entrada e as gravações · resp.: TI, com autorização do dono · prazo: 8 h úteis · conclui: manual
- **Rotina/departamento:** Comercial (gestor comercial e vendedores), Financeiro e Logística (os que mais ligam), TI
- **Substitui no Bitrix:** Telefonia do Bitrix (5 linhas Fale Fácil), lead criado a cada ligação de número desconhecido, Canal Aberto/Whatcrm e os robôs do Lead (avisos de 1 e 3 dias)
- **Depende de:** 10 (A-10), 14 (A-14), 30 (A-30), 187 (D-12), 188 (D-13), 189 (D-14)
- **Pronto quando:** Por 2 semanas, 100% das ligações de entrada de número desconhecido viram lead no Singu/Champions com lead.criado, nenhum lead novo nasce no Bitrix, a distribuição sai em até 1 h útil e as 5 linhas tocam no Hello. Só então a telefonia e os robôs do Lead do Bitrix são desligados.
- **Evidência:** PROCESSOS-BITRIX24-POR-SISTEMA.md:16,532-533; ECOSSISTEMA/capitulos/08-BITRIX24-DE-PARA.md:44,80-97; ECOSSISTEMA/capitulos/09-ESTADO-REAL-E-PLANO.md:217-226; tarefas200/rotinas-decisoes.json:44-60


---

## Bloco E — Governanca e observabilidade das tarefas

_Dar ao dono e aos coordenadores a visao de que o novo modelo funciona: paineis de SLA e atrasos por sistema e time, relatorios de carga e eficiencia, auditoria do que cada robo fez, adocao por sistema (e o que ainda roda no Bitrix), controle da versao do promo-tarefas copiada em cada sistema e saude da malha de eventos._

### 192. Montar o painel de SLA por sistema, quadro e time com os 4 prazos da RN-16  `E-01`

**Sistema:** promo-tarefas (todos os sistemas); Zapp Web V2 entrega o aviso · **Tipo:** tela · **Estado:** parcial

Cada coordenador ganha no próprio sistema um painel que conta as tarefas abertas por quadro e por time, nas faixas da régua: no prazo, vencendo (D-2, amanhã, hoje) e vencida (+1, +2, +3, +10/+15/+30). A conta é feita em horas úteis, com os feriados do DP V3. Uma faixa à parte acompanha os 4 prazos máximos do dono (RN-16): lead 1 h, cotação 8 h, layout 8 h e aprovação do Finance 2 h, com % no prazo e a lista dos que estouraram. Efeito: o dono vê numa tela só se o modelo novo cumpre prazo. Hoje o motor só calcula o prazo e mostra os KPIs pessoais 'Atrasadas' e 'Para hoje'.

- **Regra:** Tarefa de lead no quadro Leads do Champions passa de 1 h útil sem sair de 'Novo'/'Atribuído' → Marcar 'RN-16 lead' em vermelho no painel, avisar o gestor pelo Zapp e pôr 'Atrasado' na linha do tempo do pedido · resp.: Coordenador comercial (gestor da área) · prazo: 1 h útil (RN-16) · conclui: por_evento (tarefa de lead movida para 'Em contato' ou concluída)
- **Regra:** Tarefa de cotação no quadro de Compras do Supply passa de 8 h úteis sem resposta → Linha 'RN-16 cotação' estourada no painel + aviso ao gestor · resp.: Coordenador de Compras · prazo: 8 h úteis (RN-16) · conclui: por_evento (cotação respondida; evento a registrar em A-14)
- **Regra:** Tarefa de layout no quadro Criação do Design passa de 8 h úteis (alertas em 4 h e 8 h) → Linha 'RN-16 layout' estourada no painel + aviso ao gestor · resp.: Coordenador de Artes · prazo: 8 h úteis (RN-16) · conclui: por_evento (layout.entregue, a registrar em A-14)
- **Regra:** Tarefa de aprovação de crédito/financeira no Finance passa de 2 h úteis → Linha 'RN-16 Finance' estourada no painel + aviso ao gestor · resp.: Coordenadora financeira · prazo: 2 h úteis (RN-16) · conclui: por_evento (credito.decidido, a registrar em A-16)
- **Regra:** Todo dia útil, no começo do expediente → Olhar o painel de SLA do time e agir nas faixas 'hoje' e '+1' · resp.: Coordenador de cada time dono de quadro · prazo: 1ª hora útil do dia (proposta; a doc não define) · conclui: manual
- **Rotina/departamento:** Todos os times: régua de prazos de toda tarefa com prazo (responsável, depois coordenador, depois direção). Comercial, Compras, Artes e Financeiro: 'Prazos máximos RN-16' com alerta ao gestor da área.
- **Substitui no Bitrix:** Régua desenhada pelo dono na planilha '00 - Prazos de Tarefas.xlsx', nunca automatizada. No Bitrix só existem as escaladas dos robôs 4810 e 4852 (o 4852 'Prazo e Cobrança' nunca rodou) e não há relatório de SLA.
- **Depende de:** 1 (A-01), 2 (A-02), 11 (A-11), 14 (A-14), 15 (A-15), 16 (A-16), 30 (A-30)
- **Pronto quando:** No sistema piloto, o painel mostra por quadro e por time as contagens em cada faixa (no prazo, D-2, amanhã, hoje, +1, +2, +3, +10/+15/+30), e elas batem com uma consulta direta na tabela tarefas. A faixa RN-16 mostra o % no prazo dos 4 prazos. Uma tarefa de lead criada e não tocada fica vermelha depois de 1 h útil, pulando o feriado do espelho, e o gestor recebe o aviso no Zapp uma única vez.
- **Evidência:** tarefas200/motor-promo-tarefas.md:83-88,105-108,237-238 (L18/L19); src/hooks/tasks/prazoUtil.ts:43-61,105-129; sql/promo_tarefas_modelo.sql:179-282; src/components/tasks/shared/TasksKpiStrip.tsx:334-369; tarefas200/rotinas-kanban-automacao.json:269-278; tarefas200/rotinas-departamentos.json:6,10; tarefas200/rotinas-jornada-1.json:216,380,520,1417-1431; tarefas200/regras.json:5; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:49,66; ECOSSISTEMA/capitulos/03-JORNADA-DO-PEDIDO.md:384-388

### 193. Entregar o relatório de atrasos e de tarefas paradas em 'aguardando' por motivo  `E-02`

**Sistema:** promo-tarefas (todos os sistemas); Zapp Web V2 entrega o relatório semanal · **Tipo:** tela · **Estado:** parcial

Um relatório por sistema, quadro e time lista: as tarefas vencidas (dias úteis de atraso, cargo do responsável, origem); as tarefas em 'aguardando', agrupadas por motivo (cliente, fornecedor, aprovação, outro time, documento) e por tempo parado; e as tarefas sem movimento. Para dar para somar, o motivo de espera passa a vir de uma lista fechada por quadro; hoje ele é obrigatório, mas em texto livre. O coordenador recebe o resumo toda segunda às 07h pelo Zapp. Efeito: a fila 'aguardando o dono' e os bloqueios esquecidos aparecem; hoje o atraso diário só vira evento de pontos.

- **Regra:** Tarefa em coluna 'aguardando' (status waiting) além do limite do motivo → Destravar a tarefa parada em aguardando · resp.: Coordenador do time dono do quadro · prazo: Limite por motivo e prazo para destravar não definidos na doc (proposta: 2 dias úteis parada, 8 h úteis para destravar) · conclui: por_evento (tarefa sai do status waiting)
- **Regra:** Tarefa aberta sem nenhum movimento há mais de 3 dias úteis → Atualizar o andamento ou registrar o motivo de espera · resp.: Responsável da tarefa, com cópia ao coordenador · prazo: 1 dia útil (proposta) · conclui: por_evento (novo movimento ou comentário na tarefa)
- **Regra:** Toda segunda-feira, 07h → Enviar pelo Zapp o relatório semanal de atrasos e esperas do time (paradas, em execução, concluídas, pendências) · resp.: Coordenador de cada time; a direção recebe cópia das faixas +2/+3 · prazo: Segunda 07h · conclui: robo (envio registrado)
- **Rotina/departamento:** Todos: régua de prazos, item 'Resumo por pessoa e departamento: paradas, em execução, concluídas, pendências'. Coordenação de cada time: painel de exceções do quadro.
- **Substitui no Bitrix:** Etapas 'Pendências' [F] dos funis (na prática são espera, não perda) e etapas de aguardar das SPAs. O Bitrix não tem relatório de parados por motivo.
- **Depende de:** 2 (A-02), 30 (A-30), 34 (A-34), 192 (E-01)
- **Pronto quando:** Cada quadro do piloto tem a lista fechada de motivos de espera. O relatório mostra quantidade e idade por motivo e bate com a tabela. Na segunda às 07h o coordenador recebe o resumo do time no Zapp. Uma tarefa em aguardando acima do limite gera a tarefa 'Destravar' uma única vez (chave por tarefa e dia).
- **Evidência:** sql/promo_tarefas_modelo.sql:368-370,402,521,717-811; tarefas200/motor-promo-tarefas.md:105-108,233 (L14); tarefas200/rotinas-departamentos.json:6; tarefas200/rotinas-decisoes.json:995; tarefas200/rotinas-jornada-1.json:1417-1431; ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:133,617; PROCESSOS-BITRIX24-POR-SISTEMA.md:33,109

### 194. Criar a tarefa de desbloqueio sempre que uma trava do sistema dono barrar um cartão  `E-03`

**Sistema:** promo-tarefas (todos os sistemas): coluna 'Bloqueado: motivo' + regra evento de bloqueio → tarefa · **Tipo:** regra · **Estado:** a construir

As travas ficam na função de cada sistema (PIX só na chave validada, NF autorizada antes de despachar, triagem antes do saldo do fabricado, contagem que bate, alçada). Quando uma trava barra o movimento, o cartão vai para 'Bloqueado: motivo' e nasce uma tarefa para quem pode resolver, com motivo e prazo; resolvida a causa, o cartão volta sozinho para onde ia. Efeito: nada fica parado em silêncio por causa de uma trava.

- **Quadro:** Todo quadro com trava (Contas a Pagar, Expedição Saída, Compras, Gravação) — Bloqueado: motivo (waiting)
- **Regra:** a função do sistema dono recusa o movimento e publica um evento de bloqueio com motivo (ex.: fornecedor.chave_pix.bloqueada, que já existe) → Desbloquear {cartão}: {motivo} · resp.: dono da trava por tipo (PIX → fila Contas a Pagar; NF → fila Faturamento; contagem → fila Expedição Saída) · prazo: 4 h úteis (proposta, NÃO VERIFICADO) · conclui: por_evento do desbloqueio (ex.: fornecedor.chave_pix.validada)
- **Regra:** evento de desbloqueio recebido → Devolver o cartão à coluna de destino · resp.: robô do quadro · prazo: imediato · conclui: robo
- **Rotina/departamento:** Todos: travas na função que executa, 'Bloqueado: motivo' e tarefa de desbloqueio
- **Substitui no Bitrix:** Robô 2028 (Contas a Pagar 1136: sem aprovação volta à etapa anterior); BizProc 4578 (volumes que não batem seguram o motorista) e 4618 ('não lacre a caixa')
- **Depende de:** 19 (A-19), 20 (A-20), 22 (A-22), 25 (A-25)
- **Pronto quando:** Em ensaio, tentar pagar numa chave não validada, despachar sem NF e lacrar com contagem menor leva os 3 cartões a 'Bloqueado: motivo' com uma tarefa cada para o dono certo; ao chegar o desbloqueio, a tarefa fecha e o cartão volta sozinho.
- **Evidência:** rotinas-departamentos.json:103 (04-DEPARTAMENTOS.md:111); rotinas-kanban-automacao.json:470 (AUTOMACAO-POR-ETAPA.md:16,176-183); rotinas-decisoes.json:31; PROCESSOS-BITRIX24-POR-SISTEMA.md:481 (robô 2028), :365-366 (4578, 4618)

### 195. Registrar cada execução de robô e regra, com painel de exceções, reprocessamento e desfazer  `E-04`

**Sistema:** promo-tarefas (todos os sistemas) · **Tipo:** governanca · **Estado:** parcial

Toda execução de regra (evento que vira tarefa) e de robô de coluna grava uma linha que ninguém altera nem apaga. A linha fica guardada por 5 anos e é copiada para a trilha de auditoria (desenho do anexo de automação; nada é apagado, RN-11/RN-36). Ela traz: robô e versão, gatilho, quem causou, o que criou, moveu ou aprovou, valores antes e depois, trava que deixou passar ou barrou, e o resultado. Toda mudança de configuração também fica registrada: quem configurou, quando ligou ou desligou, se foi ensaio ou valendo, e a 2ª aprovação. O painel de exceções de cada quadro mostra robôs mortos, cartões bloqueados e esperas vencidas, com os botões 'Reprocessar' (mesma chave, nada roda duas vezes) e 'Desfazer' (até 24 h). As 3 travas que já existem continuam valendo: evento repetido, mesmo fato e conclusão por evento. Efeito: o dono sabe o que cada robô fez. No Bitrix, a API escondia os robôs de etapa e 54 BizProc sumiram sem deixar rastro.

- **Quadro:** Exceções de robôs e regras (um por quadro) — Morto / bloqueado (todo) → Em tratamento (doing) → Aguardando TI ou dono da trava (waiting) → Reprocessado / resolvido (done) → Descartado com motivo (cancelled)
- **Regra:** Execução de robô falha na 5ª tentativa (30 s, 1, 2, 4, 8 min) e fica 'morta' → Reprocessar a execução morta · resp.: Coordenador do quadro e TI · prazo: Alerta imediato; prazo para tratar não definido na doc · conclui: por_evento (reprocessamento termina com sucesso)
- **Regra:** Trava da função de negócio barra o robô (cartão em 'Bloqueado: motivo') → Tratar a tarefa de desbloqueio · resp.: Papel indicado pela trava (ex.: Financeiro para chave PIX não validada) · prazo: Não definido na doc · conclui: por_evento (trava passa e o robô retoma)
- **Regra:** Todo dia útil → Olhar o painel de exceções do quadro (robôs mortos, cartões bloqueados, esperas vencidas) · resp.: Coordenador do time dono do quadro · prazo: Diário · conclui: manual
- **Regra:** Robô ou regra novo ou alterado em modo ensaio → Comparar o que o robô faria e ligar (robô sensível precisa da 2ª aprovação) · resp.: Coordenador do quadro; 2ª aprovação pela coordenadora financeira (dinheiro) ou pelo Diretor (resto), proposta da DEC-19 · prazo: Ensaio de 5 dias úteis (proposta); desfazer até 24 h · conclui: aprovacao
- **Regra:** Evento repetido chega ao tarefas-inbox ou ao robos-inbox → Nenhuma tarefa nova; grava 'duplicado' no resultado da execução · resp.: Robô (trava 1: evento repetido; trava 2: chave do fato) · prazo: Imediato · conclui: robo
- **Rotina/departamento:** Todos os times donos de quadro e TI: 'Configurar, ensaiar, ligar, desligar e desfazer robôs de cada quadro' e 'Olhar o painel de exceções do quadro todo dia'.
- **Substitui no Bitrix:** Robôs de etapa (246 etapas, 1.620 ações) e 170 BizProc (81 manuais; os 54 chamados pelos robôs foram apagados; 118 chamadas ao n8n, 17 em URL de teste), sem registro de execução visível.
- **Depende de:** 12 (A-12), 19 (A-19), 20 (A-20), 23 (A-23), 24 (A-24), 26 (A-26)
- **Pronto quando:** As tabelas de execução e de passos recusam UPDATE e DELETE para qualquer papel. Reenviar o mesmo evento não cria uma 2ª tarefa (teste de idempotência verde). Uma execução forçada a falhar 5 vezes aparece no painel de exceções e abre a tarefa 'Reprocessar'; reprocessar não repete passo já feito. A tela de cada regra mostra quem a configurou, quando foi ligada ou desligada e a versão que rodou.
- **Evidência:** ECOSSISTEMA/anexos/AUTOMACAO-POR-ETAPA.md:16,34,88-150; tarefas200/rotinas-kanban-automacao.json:281-292; tarefas200/rotinas-decisoes.json:956; README.md:57,96,102; sql/promo_tarefas_modelo.sql:317-349,406-407,471-480,981,1014; tarefas200/motor-promo-tarefas.md:235 (L16),256-259; PROCESSOS-BITRIX24-POR-SISTEMA.md:13-15

### 196. Auditar aprovações, mudanças de prazo e cancelamentos com motivo  `E-05`

**Sistema:** promo-tarefas (todos os sistemas) · **Tipo:** governanca · **Estado:** parcial

Cada sistema passa a ter uma trilha única com três partes. (a) Toda decisão de aprovação: quem pediu, quem aprovou ou recusou, valor, alçada usada, motivo e tempo de resposta; autoaprovação é recusada. (b) Toda mudança de prazo: prazo anterior, prazo novo, quem mudou e justificativa. Só quem criou ou o chefe do responsável muda o prazo (regra aprovada 2), e o responsável ganha um 'pedido de prorrogação'. (c) Todo cancelamento, com motivo de lista fechada. O Diretor recebe um relatório mensal. Efeito: ninguém empurra prazo sem rastro e a alçada de pagamento fica auditável. Hoje a trava de prazo existe, mas o histórico guarda só o prazo novo (sem o anterior e sem o porquê) e o cancelamento aceita motivo vazio.

- **Regra:** Responsável pede novo prazo (sozinho ele não pode mudar) → Aprovar a prorrogação de prazo · resp.: Quem criou a tarefa ou chefe imediato do responsável (em tarefa de regra, só o chefe) · prazo: Não definido na doc (proposta: 4 h úteis) · conclui: aprovacao (aprovada: muda o prazo e grava anterior, novo, quem e motivo; recusada: mantém o prazo)
- **Regra:** Aprovação de pagamento decidida → Gravar na trilha valor, alçada (até R$ 5.000 o analista financeiro; acima, só a coordenadora financeira) e conferir que quem pediu não aprovou · resp.: Robô de registro · prazo: Imediato · conclui: robo
- **Regra:** Todo mês → Revisar o relatório de cancelamentos por motivo, de prazos alterados e de aprovações fora do tempo · resp.: Coordenador de cada time; o Diretor Geral recebe o consolidado · prazo: Mensal · conclui: manual
- **Rotina/departamento:** Diretoria: aprovações e exceções. Financeiro: alçada de pagamento. Todos: cancelamento com motivo.
- **Substitui no Bitrix:** As 2 aprovações de pagamento acima de R$ 3.000 e a revisão 'Confirmar o Recebimento' dos robôs; etapas de perda [F] sem motivo de lista fechada.
- **Depende de:** 4 (A-04), 6 (A-06), 26 (A-26), 27 (A-27), 28 (A-28), 195 (E-04)
- **Pronto quando:** Teste: quem não é o criador nem o chefe tenta mudar o prazo e recebe 'prazo_travado'. O pedido de prorrogação gera tarefa ao chefe, e a aprovação grava prazo anterior, novo, quem e motivo. A aprovação feita por quem pediu é recusada. O relatório mensal lista cancelamentos por motivo sem nenhum 'sem motivo'.
- **Evidência:** sql/promo_tarefas_modelo.sql:100-127,396,500-505,654-655; src/hooks/tasks/useMyWorkItems.ts:335,463-468; tarefas200/motor-promo-tarefas.md:96-98,225 (L06),245 (L26); tarefas200/rotinas-decisoes.json:964; tarefas200/rotinas-departamentos.json:10; PROCESSOS-BITRIX24-POR-SISTEMA.md:15

### 197. Medir a adoção por sistema e o uso que ainda resta em cada funil do Bitrix até o corte  `E-06`

**Sistema:** promo-tarefas (todos os sistemas); leitura só de consulta do Bitrix24 · **Tipo:** corte · **Estado:** parcial

Um painel de adoção com uma linha por sistema mostra: tarefas criadas por semana e por origem (regra, atribuída, própria, avulsa); regras ativas contra previstas (as 31 numeradas mais a fila 32-41, destacando as cerca de 15 travadas por evento que ainda não existe); quadros e colunas configurados contra os desenhados na Tabela T; robôs ligados contra o catálogo de 122. Toda semana, em modo só leitura, ele mostra também o uso que ainda resta em cada funil do Bitrix: cartões novos, tarefas avulsas e leads da telefonia. A área recebe sinal verde para o corte quando o uso no Bitrix zera, depois de 5 dias úteis em modo sombra e 2 semanas em paralelo. Efeito: o dono desliga cada funil olhando número, não impressão.

- **Quadro:** Corte do Bitrix por área — Área mapeada (backlog) → Modo sombra (5 dias úteis) (doing) → Paralelo (2 semanas) (doing) → Aguardando OK do dono (waiting) → Bitrix desligado na área (done) → Adiado com motivo (cancelled)
- **Regra:** Toda segunda-feira → Conferir o uso que resta em cada funil da área no Bitrix (só leitura) e registrar no painel · resp.: TI (dono da integração) e responsável do setor · prazo: Semanal · conclui: manual
- **Regra:** Regra prevista sem evento no registro de contratos → Marcar a regra como travada e abrir a pendência do evento · resp.: TI · prazo: Não definido na doc · conclui: por_evento (contrato registrado e regra ativada; ver A-14 a A-16)
- **Regra:** Funil com uso zero durante as 2 semanas em paralelo → Pedir o OK do dono para desligar as pontes e o funil · resp.: Responsável do setor · prazo: Ao fim das 2 semanas · conclui: aprovacao (decisão do dono registrada)
- **Regra:** Área cortada → Acompanhar 7 dias com o roteiro de 1 página e o termo RN-36; tarefas avulsas abertas vão para o mini módulo · resp.: Responsável do setor · prazo: 7 dias · conclui: manual
- **Rotina/departamento:** Transversal (dono e responsável de cada setor): 'Corte do Bitrix por área e entrada em uso'. Adoção do promo-tarefas por sistema (RB-024, RB-025, RB-049, RB-065, RB-120 a RB-122, RB-187, RB-223, RB-224, RB-026).
- **Substitui no Bitrix:** Todos os funis: 124 SPAs, cerca de 457 funis, 3.227 etapas. Uso real hoje: telefonia, cerca de 20 mil leads e 107 tarefas avulsas desde 01/10. Os cartões das SPAs são de teste e nenhum dado migra (DD-91).
- **Depende de:** 13 (A-13), 14 (A-14), 15 (A-15), 16 (A-16)
- **Pronto quando:** O painel lista cada sistema com as tarefas por origem (regra, atribuída, própria, que somam o total) e com o recorte 'avulsa' (tipo da tarefa manual), conferidos com a tabela tarefas. Mostra também as regras ativas contra as 31 mais a fila 32-41, com as travadas por falta de evento marcadas, e os quadros configurados contra a Tabela T. A leitura semanal do Bitrix roda sem nenhuma escrita. Nenhuma área vai para 'Bitrix desligado' sem o OK do dono registrado.
- **Evidência:** sql/promo_tarefas_modelo.sql:359,550-561; tarefas200/motor-promo-tarefas.md:253 (L34); ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:1005,3312-3314; tarefas200/rotinas-n8n.json:1035-1050; tarefas200/rotinas-departamentos.json:5; PROCESSOS-BITRIX24-POR-SISTEMA.md:13-21

### 198. Migrar e desligar os módulos de tarefa próprios de cada sistema para ficar um só  `E-07`

**Sistema:** promo-tarefas em Promo Champions V2.1, Singu V2, Estoki V2, Fast Gravações V2, Promo Supply V2, Promo Gifts V4, Loggi Flow V2, Promo Lux V2, Sentinela V2, Hello V3, Fuxico V2 e Departamento Pessoal V3 · **Tipo:** corte · **Estado:** a construir

Hoje vários sistemas criam tarefa por conta própria, fora do promo-tarefas (o Champions sozinho tem 1.554 tarefas e rotinas que criam tarefa por negócio parado, cliente urgente e inatividade). Para cada módulo: converter cada gatilho em linha de regras_tarefa, rodar 5 dias úteis em paralelo, migrar o que está aberto, esconder a tela antiga e desligar a rotina antiga. Efeito: a pessoa vê tudo em 'Minhas tarefas' e nenhuma tarefa nasce duas vezes.

- **Quadro:** Corte (TI / Diretoria) — Módulo mapeado (backlog) → Gatilhos convertidos em regra (doing) → Em paralelo (modo sombra) (waiting) → Tela antiga desligada (done)
- **Regra:** módulo antigo com rotina que cria tarefa (ex.: create-stagnant-tasks e auto-reassign-inactive do Champions) → Converter o gatilho em regras_tarefa e ligar em ensaio · resp.: TI do sistema dono · prazo: sem SLA (projeto) · conclui: manual
- **Regra:** regra nova 5 dias úteis em modo sombra sem divergência → Desligar a rotina antiga e esconder a tela · resp.: TI + coordenador do time dono · prazo: 5 dias úteis de sombra (regra do modo sombra) · conclui: manual
- **Rotina/departamento:** Todos: Módulo único de tarefas/kanban/calendário em cada sistema; Champions: Tarefas automáticas por inatividade
- **Substitui no Bitrix:** nenhuma (melhoria própria): os módulos paralelos nasceram nos sistemas novos; no Bitrix havia uma 'Minhas tarefas' só
- **Depende de:** 1 (A-01), 13 (A-13), 18 (A-18), 171 (C-08), 187 (D-12)
- **Pronto quando:** Cada sistema da lista tem o registro 'módulo antigo → regras novas'; o registro de execução (E-04) mostra que nenhuma rotina antiga criou tarefa depois do corte; /tarefas do Champions e do Singu ficam só leitura ou levam ao promo-tarefas.
- **Evidência:** sistemas-lote-1..6.json, campo uso_atual_de_tarefas (sistemas/Promo_Champions_V2.1.md:102-103,186,226-228; Singu_V2.md:120-121; Promo_Gifts_V4.md:202,213; Loggi_Flow_V2.md:84,98,133; Promo_Lux_V2.md:85,155; Sentinela_V2.md:98; Hello_V3.md:103; Fuxico_V2.md:103-104; Departamento_Pessoal_V3.md:292-294); rotinas-decisoes.json:993 (FALHAS-E-LACUNAS:135); sistemas-lote-2.json:774

### 199. Vigiar a saúde da malha de eventos com alerta pelo Zapp e dono nomeado  `E-08`

**Sistema:** promo-tarefas (kit de eventos: outbox, inbox e tarefas-inbox em cada sistema); Zapp Web V2 entrega o alerta · **Tipo:** integracao · **Estado:** parcial

Cada sistema ganha um painel de saúde com: fila da outbox por destino (pendentes, com erro, mortas, idade da mais antiga); eventos publicados sem consumidor; contratos registrados sem produtor (hoje tarefa.criada e tarefa.atualizada); eventos recusados ou não processados no tarefas-inbox; e o alarme '0 mensagens em N horas de dia útil'. Se uma mensagem fica com erro por mais de 30 min ou uma entrega morre, a TI e o dono nomeado da integração recebem alerta pelo Zapp, com o botão 'Reprocessar'. Incidente repetido por 7 dias vira tarefa. Efeito: tarefa que deveria nascer de um evento não se perde em silêncio. Hoje a view de saúde existe, mas ninguém a lê, nenhum fluxo avisa falha e 52 health checks repetem incidentes sem dono.

- **Quadro:** Incidentes de integração (TI) — Alerta aberto (todo) → Em tratamento (doing) → Aguardando dono da integração ou sistema de origem (waiting) → Resolvido (fila normal) (done) → Encerrado sem ação, com motivo (cancelled)
- **Regra:** Mensagem com erro por mais de 30 min ou job falhou (com_erro / idade_minutos na saúde da fila) → Reprocessar pelo painel · resp.: TI e dono nomeado da integração · prazo: 30 min · conclui: por_evento (entrega confirmada e fila sem erro)
- **Regra:** Entrega morta na outbox (7ª falha) ou evento recusado no tarefas-inbox → Reenfileirar ou reprocessar com a mesma chave (sem duplicar tarefa) · resp.: TI · prazo: 30 min · conclui: por_evento (evento entregue e processado)
- **Regra:** Mesmo incidente repetido por 7 dias → Tratar o incidente (causa raiz) · resp.: Dono nomeado por integração · prazo: 7 dias · conclui: manual, com resultado registrado
- **Regra:** 0 mensagens em N horas de dia útil num destino ativo → Verificar se o sistema produtor parou de publicar · resp.: Dono nomeado da integração · prazo: N não definido na doc · conclui: por_evento (mensagens voltam a fluir)
- **Regra:** Publicação sem destino ativo (sem_destino > 0) ou contrato sem produtor → Ligar o destino ou corrigir o registro de contratos · resp.: TI · prazo: Semanal (proposta) · conclui: por_evento (contador zera)
- **Rotina/departamento:** TI: 'Monitoramento de integrações com dono nomeado' e 'Alerta de falha de integração'.
- **Substitui no Bitrix:** 118 chamadas ao n8n nos robôs (17 em URL de teste) e 54 BizProc apagados, que quebraram cadeias sem aviso; 52 health checks sem dono.
- **Depende de:** 17 (A-17), 18 (A-18), 195 (E-04)
- **Pronto quando:** O painel lê a saúde da fila e o tarefas-inbox de cada sistema. No teste, um destino é derrubado e o alerta chega pelo Zapp em até 30 min, com o dono nomeado. Reprocessar não cria tarefa duplicada. Um incidente simulado por 7 dias gera uma única tarefa. O despachante da outbox fica agendado a cada minuto.
- **Evidência:** sql/promo_eventos_modelo.sql:115-146,188-194,339-381,420-440; sql/promo_tarefas_modelo.sql:470-480,920,1014; tarefas200/motor-promo-tarefas.md:114-118,248-249 (L29/L30); tarefas200/rotinas-n8n.json:1018-1033; tarefas200/rotinas-decisoes.json:933-951; PROCESSOS-BITRIX24-POR-SISTEMA.md:14

### 200. Gerar o calendário de rotinas do Financeiro e o checklist de auditoria antes de pagar por tipo de conta  `E-09`

**Sistema:** Promo Finance V2 (quadros Contas a Pagar e Contas a Receber) · **Tipo:** rotina · **Estado:** a construir

As rotinas fixas do Financeiro viram tarefas recorrentes: levantar as contas a pagar nos dias 01, 10 e 20, pagar a semana a partir da lista de segunda (B5-06), relatório semanal de inadimplência e relatório mensal de comissão. Cada pedido de pagamento entra com o checklist de auditoria do seu tipo (frete, gravação terceirizada, folha, despesa fixa, vale) e com bloqueio de duplicidade, e o acerto mensal com cada gravadora vem antes de pagá-la. Efeito: sai a planilha e o pagamento só acontece com a conferência feita.

- **Quadro:** Contas a Pagar (Finance) — Pedidos de pagamento (backlog) → Auditar (checklist do tipo) (doing) → Aguardando aprovação (waiting) → Pagar (doing) → Pago (done)
- **Regra:** agenda: dias 01, 10 e 20 (horário a confirmar) → Levantar as contas a pagar do período · resp.: fila Contas a Pagar · prazo: mesmo dia útil · conclui: manual
- **Regra:** agenda: segunda, depois do aviso de contas da semana (B5-06) → Conferir boletos de transporte e pagar as contas da semana · resp.: fila Contas a Pagar · prazo: mesmo dia útil · conclui: manual
- **Regra:** agenda semanal → Fazer o relatório de inadimplência · resp.: fila Contas a Receber · prazo: mesmo dia útil · conclui: manual
- **Regra:** agenda mensal → Fazer o relatório de comissão do mês · resp.: fila Financeiro · prazo: NÃO VERIFICADO · conclui: manual
- **Regra:** pagamento.solicitado de tipo frete, gravação externa, folha, despesa fixa ou vale → Auditar o pagamento {n} pelo checklist do tipo · resp.: cargo Analista financeiro (alçada DD-43) · prazo: dentro das 2 h úteis da aprovação (RN-16) · conclui: manual (checklist obrigatório trava a ida para 'Pagar')
- **Regra:** agenda mensal, antes de pagar a gravadora → Fazer o acerto mensal com a gravadora {g} · resp.: fila Contas a Pagar · prazo: antes do vencimento · conclui: manual
- **Rotina/departamento:** Financeiro: Rotina diária e calendário do Financeiro; Auditorias antes de pagar; Folha: conferência e acerto com gravadoras
- **Substitui no Bitrix:** SPA Contas a Pagar | Diário 1136 funil 104 etapas 'Solicitação' → 'Autorizados' (auditoria manual, sem checklist); o calendário vive hoje em planilhas e nos pipelines do servidor
- **Depende de:** 121 (B5-01), 122 (B5-02), 124 (B5-04), 126 (B5-06), 23 (A-23), 32 (A-32)
- **Pronto quando:** No dia 10 a tarefa 'Levantar contas a pagar' aparece sozinha; um pagamento de frete não chega a 'Pagar' sem o checklist de frete marcado; dois pedidos iguais do mesmo fornecedor no mesmo dia são barrados como duplicidade.
- **Evidência:** rotinas-departamentos.json:69, 72, 76 (04-DEPARTAMENTOS.md:486-487,504,513,531; ORGANOGRAMA.md:130)


---

## Trocas feitas pela revisão de completude

- 51 (B1-13): entrou "Variação 'cancelamento pelo cliente e pedido cancelado após formalizado' e 'P43 Cancelamento de pedido': o evento pedido.cancelado existe no registro (destinos Design, Supply, Fast, Estoki, Loggi, Lalamove), mas o Financeiro não está entre os destinos e Fast, Estoki e Finance não têm regra que crie tarefa. Só Design (B2-15), Compras (B3-06) e Logística (B4-17) reagem. Fonte: rotinas-jornada-1.json:1279-1295; rotinas-jornada-2.json:640-658; contratos/registro.json." no lugar de etapa redundante (Duplica a B2-03: a regra 7 'Aprovar desconto' nasce no orçamento do Gifts (a própria B1-13 diz 'decisão no orçamento do Promo Gifts V4'). A B2-03 passa a levar também a margem abaixo de 2x para o diretor comercial (RN-04).)
- 60 (B1-22): entrou "P43 Ocorrências, trocas e devoluções do lado do cliente e a regra RN-26 (defeito pós-entrega decidido caso a caso pelo gestor comercial, com fotos): o closer abre a ocorrência no Champions, mas não há etapa que crie a decisão nem ligue a decisão ao Estoki, Supply e Loggi. Fonte: rotinas-jornada-1.json:1209-1230; regras.json:27." no lugar de etapa redundante (Sales Machine V1 está descontinuado e o porte ao Champions (D21) não começou; entregar o lead quente é melhoria própria e, quando o porte vier, usa as regras 3 e 4 já previstas (B1-08, B1-09).)
- 98 (B3-22): entrou "Variação 'produto em falta depois da compra', 'Pedido de mudança do cliente e compra sem cotação viável' (lado do Coordenador de Compras), exceção de entrega direta na gravadora externa (DD-62) e homologação provisória com aval do diretor. Os eventos produto.variante.indisponivel e pedido.alterado já têm o Supply como destino, mas nenhuma regra cria tarefa. Fonte: rotinas-jornada-1.json:1298-1329; rotinas-departamentos.json:42; rotinas-decisoes.json:610, 655-669." no lugar de etapa redundante (Melhoria própria sem processo no Bitrix: passagem de turno e rastreabilidade de lotes já existem como telas do Fast; a custódia de volumes entre setores já está na B4-07.)
- 100 (B4-01): entrou "Variação 'retirada pelo cliente (FOB)', rotina 'Pedido incompleto' e a decisão 'Expedição / faturamento parcial' (DD-63, DEC-16; quem aprova é pendente). Nenhuma etapa trata retirada nem a aprovação de expedição parcial. Fonte: rotinas-jornada-1.json:1350-1364; rotinas-departamentos.json:65, 133; rotinas-decisoes.json:342-356." no lugar de etapa redundante (Repete a D-11: Box 1510, Estoque | Entrada 1478 e Validação | Transporte 1810 já estão entre os 6 destinos contraditórios levados ao dono; os prazos do plano-D51 continuam marcados como pendentes nas regras B4-02, B4-04 e B4-09.)
- 135 (B5-15): entrou "'Liberação e reconsulta de crédito do cliente' (DD-22, DD-28, FA-12): a consulta vale 90 dias e o limite, mas a reconsulta não existe em lugar nenhum; regras RN-07..RN-10 e 'inadimplente bloqueia novo crédito' (DD-42) sem tarefa. A B5-07 cobre só a 1ª venda. Fonte: rotinas-decisoes.json:218-235; regras.json:15." no lugar de etapa redundante (Sobrepõe a D-15 (desligar o envio tributário do Tributus ao Bitrix) e a B5-14 (agenda do Tributus, melhoria própria); SPED, PER/DCOMP e alertas fiscais passam a ser itens da agenda da B5-14.)
- 194 (E-03): entrou "Regra repetida em três inventários: a trava fica na função do sistema dono e, quando barra, põe o cartão em 'Bloqueado: motivo' e cria tarefa de desbloqueio. Só o caso PIX tem etapa (B5-03). No Bitrix, o robô 2028 só devolvia o cartão à etapa anterior. Fonte: rotinas-departamentos.json:103; rotinas-kanban-automacao.json:470; rotinas-decisoes.json:31." no lugar de etapa redundante (A A-34 já mostra a visão do time e do chefe com resumo por pessoa e departamento, e a E-01 o painel de SLA; carga por pessoa e tempo de ciclo cabem nesses dois painéis.)
- 198 (E-07): entrou "Os módulos de tarefa próprios de cada sistema ('hoje há 6 mecanismos de tarefas'): /tarefas do Champions (1.554 tarefas e as rotinas create-stagnant-tasks, generate-urgent-client-tasks, auto-reassign-inactive), /tarefas do Singu, tarefas do Estoki, packaging_tasks e shift_pending_tasks do Fast, kanbans e crons do Supply, lembretes do Gifts e do Fuxico, regras do Loggi no navegador, deal_tasks do Lux, /projects do Sentinela, retornos do Hello, kanbans do DP. Nenhuma etapa converte e desliga esses módulos. Fonte: sistemas-lote-1..6.json (uso_atual_de_tarefas); rotinas-decisoes.json:993; sistemas-lote-2.json:774." no lugar de etapa redundante (A A-13 já leva a cópia por versão com vendor-sync e CI (checagem de hash); o alerta de defasagem cabe como mais um passo desse CI.)
- 36 (A-36): entrou "'Acessos: troca de cargo/departamento e férias com substituto': as tarefas do papel antigo e a carteira devem seguir regras de transferência e o substituto recebe atribuição com prazo que vence sozinha. Nenhuma etapa trata a troca de cargo (colaborador.atualizado já existe no registro). Fonte: rotinas-kanban-automacao.json:365-374." no lugar de etapa redundante (A redistribuição das tarefas do desligado também está na B6-03 (quadro DP / Desligamento); sozinha, a A-36 cobria 1 de 3 casos. A nova A-36 mantém o desligado e soma troca de cargo e substituto de férias.)
- 59 (B1-21): entrou "Rotinas de Comercial – Inteligência de Dados sem etapa: 'Revisão de empresa cadastrada por vendedor sem venda em 6 meses' (tarefa 'Dizer se é ICP', 7 dias), 'Calendário de feiras e expositores' e 'Inteligência competitiva'. Fonte: rotinas-departamentos.json:14, 16, 17, 123, 135." no lugar de etapa redundante (Sales Machine V1 está descontinuado; a cadência portada ao Champions já está na B1-10 (cadência que para sozinha) e a aprovação da mensagem de IA usa a tarefa de aprovação da A-26 sem etapa própria.)
- 200 (E-09): entrou "'Rotina diária e calendário do Financeiro' (dias 01/10/20, pagar a semana, inadimplência semanal, comissão mensal), 'Auditorias antes de pagar' (frete, gravação terceirizada, folha, fixas, vales, duplicidade) e 'Folha: conferência e acerto com gravadoras'. Nenhuma etapa transforma isso em tarefa; a B5-06 cobre só contas recorrentes e o aviso de segunda 07h. Fonte: rotinas-departamentos.json:69, 72, 76." no lugar de etapa redundante (A B8-09 já monta o quadro Diretoria com o n8n 240 'Resumo Diário Executivo' e a decisão da DD-08; a entrega pelo Zapp é a A-29.)
- 75 (B2-14): entrou "'Suprimentos internos' (mínimo/máximo e consumo por setor no Finance, reposição pedida ao Supply, RN-32) e a variação 'insumos internos e entrada por aéreo' (carga aérea com 'retira'). A SPA 1370 Suprimentos não tem par no alvo. Fonte: rotinas-departamentos.json:79; rotinas-jornada-1.json:1457-1470." no lugar de etapa redundante (A regra 19 'Aprovar primeira peça' é uma aprovação só com dois aprovadores (closer e coordenador de criação): já está na B1-18 (Champions) e a foto obrigatória na B3-17 (Fast). A B2-14 repetia a mesma regra do lado do Design.)
- 174 (C-11): entrou "'Acessos: pedir papel, aprovação dupla, quebrar o vidro, ver como': a tarefa 'Aprovar pedido de papel (segunda pessoa)' e o acesso de emergência com prazo e aviso ao dono não têm etapa (a B6-02 cobre criar/revogar acessos e revisões). Fonte: rotinas-kanban-automacao.json:401-410." no lugar de etapa redundante (O resgate da loja do Task Gifts já tem aprovação dupla própria e não é processo do Bitrix (melhoria própria); a troca para o motor pode esperar.)
