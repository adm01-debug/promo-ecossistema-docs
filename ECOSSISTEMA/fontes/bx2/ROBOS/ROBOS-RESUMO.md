# ROBÔS E GATILHOS DO BITRIX24 — RESUMO DA LEITURA DE TELA (06/12/2026)

Fonte: as próprias telas "Regras de automação" de cada funil, lidas pelo navegador logado do dono, **só leitura**. Em vez de raspar texto, foi lido o JSON que o painel carrega (`BX.Bizproc.Automation.Component.init`: etapas, `TRIGGERS`, `TEMPLATES` com `ROBOTS`). Quando o modelo da etapa foi editado no Criador de Fluxo de Trabalho (`IS_EXTERNAL_MODIFIED`), a tela de robôs só mostra "configurável apenas no Criador"; nesses casos foi lida a página do Criador (`/crm/configs/bp/<tipo>/edit/<ID>/`, variável `arWorkflowTemplate`) — sem salvar nada. Nenhum clique em Salvar/Excluir/Criar; nenhum diálogo aceito (`dialogs.log` vazio). Webhooks com caminho aleatório mascarado (`***`).

Cru (fora do manual): `~/projetos/_tmp/claude/bx-ui/raw/<entityTypeId>_<funil>.json` (457 funis), `bx-ui/tpl/<tipo>_<ID>.json` (230 modelos do Criador), `bx-ui/indice.json` (cada modelo de etapa → funil/etapa/ações-chave). Detalhe por entidade: `ROBOS-<entityTypeId>.md` nesta pasta.

## 1. Totais

| Item | Número |
|---|---|
| Funis na lista (Lead, 3 funis de Negócio, Orçamento, Fatura e 124 SPAs) | 458 |
| Funis lidos | 457 |
| Funis que não abriram | 1 (ver §5) |
| Etapas lidas | 3227 |
| **Etapas com automação** | **246** |
| Funis com robô ou gatilho | 107 |
| Funis sem robô e sem gatilho | 350 |
| Robôs "simples" (visíveis na tela de robôs) | 20 em 16 etapas: Lead 7 (avisos, 3 etapas), DP 1556 3 (copiar para a fase seguinte), Entregas 1234 2 (copiar), Recebimento 2178 1 (copiar), Contas a Pagar boleto 1136/912 1 (webhook), aplicativo removido 6 (Inteligência 1316/1320×2/1324, RH 1550 e 1806) |
| Modelos de etapa editados no Criador | 230 |
| Ações dentro desses modelos (sem contar blocos/condições) | 1620 (13 desligadas) |
| **Gatilhos** | **0** em todos os funis |

Ações mais usadas nos modelos de etapa: SetFieldActivity 211, StartWorkflowActivity 181, CrmGetProductRowActivity 163, ForEachActivity 147, CrmCreateDynamicActivity 146, CrmChangeStatusActivity 126, WebHookActivity 118, CrmTimelineCommentAdd 77, ImMessageActivity 71, CrmUpdateDynamicActivity 68, CrmGetDynamicInfoActivity 61, DelayActivity 55, ImCreateGroupChatActivity 44, SetVariableActivity 43, SetStateTitleActivity 43, CrmGetDataEntityActivity 33, ParallelActivity 8, rest_42f915caef25bbf8c1a78f858783e4ca 6, CrmCopyDynamicActivity 6, rest_ec315e1140f463def43f0cfa6113a138 6, WhileActivity 5, CrmAddProductRow 5, SocNetMessageActivity 4, CrmChangeDynamicCategoryActivity 4, CrmControlNotifyActivity 3, GetUserInfoActivity 3, SocnetBlogPostActivity 2, CrmSendEmailActivity 2, ApproveActivity 2, IMNotifyActivity 2, ImAddMessageToGroupChatActivity 1, Task2Activity 1, ReviewActivity 1.

Legenda: SetField = altera campo; StartWorkflow = inicia outro BizProc; CrmCreateDynamic = cria cartão em outra SPA; CrmChangeStatus = move de etapa; WebHook = chama o n8n; ImMessage/ImCreateGroupChat = chat; Delay = espera; Approve/Review/Task2 = tarefa para pessoa.

## 2. Achados que mudam a leitura do Bitrix

1. **Todos os 54 BizProc que os robôs de etapa mandam iniciar estão APAGADOS.** São 181 chamadas "Iniciar fluxo de trabalho" em 61 modelos de etapa. Nenhum dos alvos está entre os 170 modelos da API, e a página do Criador abre o editor **vazio** (`BCPEmptyWorkflow = true`) para cada um (controle: o 4852 abre normal). Os robôs ainda **criam** o cartão na SPA seguinte, mas o BizProc que preenchia o cartão novo (copiar campos, produtos, vínculos) não existe mais. Alvos: 1814, 2026, 2126, 2210, 2242, 2244, 2266, 2406, 2496, 2510, 2720, 2936, 2938, 2940, 2942, 3008, 3092, 3098, 3102, 3104, 3106, 3118, 3144, 3146, 3148, 3150, 3158, 3162, 3178, 3186, 3188, 3190, 3192, 3214, 3234, 3260, 3310, 3484, 3606, 3722, 3766, 3854, 3942, 3968, 4058, 4102, 4310, 4322, 4340, 4346, 4352, 4380, 4384, 4388.
2. **Nenhum robô de etapa chama um dos 156 BizProc "(Claude)"** de 04–06/11. Os "(Claude)" só rodam por "ao criar/ao alterar" ou manualmente/n8n. Portanto o 4852 (prazo 4/24/48 h) **não é chamado por nenhum robô de etapa** — confirmado.
3. **Webhooks de etapa: 118 chamadas ao n8n** dentro dos robôs de etapa (n8n.atomicabr.com.br/webhook 80, webhook.atomicabr.com.br 21, **n8n…/webhook-test 17** = URL de teste, que só funciona com o editor do n8n aberto). O anexo só contava as 21 dos 170 BizProc da API.
4. **Gatilhos: 0** — o bloco TRIGGERS vem vazio nos 457 funis lidos (confirma a auditoria de 27/11 com dado de hoje).
5. **Robô de aplicativo órfão:** 6 robôs (Inteligência 1316/1320/1324 "Filtro | Seleção" e "Adicionar Link", RH 1550 e 1806 "Consulta | Escavador") usam o aplicativo `rest_ec315e…`, que **não está mais na lista de robôs disponíveis** (aplicativo removido): eles não rodam. Os 6 do Whatcrm (orçamento 1714) usam um aplicativo instalado.
6. **Só 1 robô cria tarefa** (1478 Triagem: "Executar Triagem – {Título}" para o responsável da triagem). Os outros que geram pendência para pessoa são aprovações: 1270/1272 (pagamento > R$ 3.000 → Abner Pereira, Coord. Tecnologia e Processos) e 1534 ("Confirmar o Recebimento" → responsável em variável). Nenhum robô de Artes 1114 cria a tarefa "Revisão de Layout".
7. **Automação desligada na SPA 2280 "Automações | Execuções"**: a tela responde "O componente não suporta esta entidade CRM".
8. **17 itens desligados** (13 ações + condições/blocos) dentro dos modelos: 1272 «Enquanto houver Loop»; 1102 «Mensagem de Whatsapp»; 3706 «Webhook de saída»; 3060 «Enviar uma mensagem direta ao colaborador»; 2208 «Webhook de saída»; 3300 «Webhook de saída»; 1716 «Notificação 16»; 4362 «TIPO DE EMPRESA»; 2034 «Log de produtos»; 3614 «Webhook de saída»; 4088 «Webhook de saída»; 4086 «Webhook de saída»; 1270 «Enquanto houver Loop»; 1242 «TIPO DE NOTA?»; 736 «TIPO DE ENTREGA»; 736 «FEED VENDEDOR»; 736 «FEED DIRETOR».

## 3. Por entidade

| entityTypeId | Entidade | Funis | Funis com robô | Robôs/ações | Gatilhos | Arquivo |
|---|---|---|---|---|---|---|
| 1970 | Prensa Térmica | 12 | 12 | 222 | 0 | `ROBOS-1970.md` |
| 1296 | Silk | Têxtil | 12 | 10 | 181 | 0 | `ROBOS-1296.md` |
| 1304 | Silk | Vinílico/UV | Rotativo | 6 | 6 | 101 | 0 | `ROBOS-1304.md` |
| 1300 | Silk | Vinílico/UV | Plano | 6 | 6 | 100 | 0 | `ROBOS-1300.md` |
| 1284 | Fiber | Laser | 7 | 5 | 80 | 0 | `ROBOS-1284.md` |
| 1308 | Tampografia | 5 | 5 | 80 | 0 | `ROBOS-1308.md` |
| 1218 | Cotações | Log | 3 | 1 | 75 | 0 | `ROBOS-1218.md` |
| 2018 | Cotações | Comercial | 8 | 2 | 57 | 0 | `ROBOS-2018.md` |
| 1690 | Lalamove | 4 | 2 | 55 | 0 | `ROBOS-1690.md` |
| 2212 | Solicitação | Revenda | 8 | 2 | 52 | 0 | `ROBOS-2212.md` |
| 2216 | Ordem | Compra | 6 | 1 | 51 | 0 | `ROBOS-2216.md` |
| 7 | Orçamento | 1 | 1 | 45 | 0 | `ROBOS-7.md` |
| 2178 | Recebimento | Estoque | 7 | 4 | 44 | 0 | `ROBOS-2178.md` |
| 1136 | Contas a Pagar | Diário | 5 | 2 | 43 | 0 | `ROBOS-1136.md` |
| 1114 | Artes | Criação | 4 | 2 | 40 | 0 | `ROBOS-1114.md` |
| 1288 | Laser | CO2 | 3 | 3 | 40 | 0 | `ROBOS-1288.md` |
| 1506 | Expedição | Saídas | 5 | 2 | 34 | 0 | `ROBOS-1506.md` |
| 1452 | Planejamentos | Log | 4 | 1 | 32 | 0 | `ROBOS-1452.md` |
| 2274 | Negócio Distribuído | Filiais / PAS | 1 | 1 | 31 | 0 | `ROBOS-2274.md` |
| 2054 | Item | Negócio | 2 | 1 | 30 | 0 | `ROBOS-2054.md` |
| 2 | Negócio | 3 | 1 | 28 | 0 | `ROBOS-2.md` |
| 2050 | Silk | Decalque | 2 | 2 | 21 | 0 | `ROBOS-2050.md` |
| 1292 | Laser | UV | 2 | 2 | 20 | 0 | `ROBOS-1292.md` |
| 1312 | Hot Stamping | 2 | 2 | 20 | 0 | `ROBOS-1312.md` |
| 1474 | NF | Faturamento | 3 | 1 | 20 | 0 | `ROBOS-1474.md` |
| 2226 | Acompanhamento | Pedidos | 7 | 1 | 20 | 0 | `ROBOS-2226.md` |
| 1222 | Coletas | Log | 5 | 2 | 15 | 0 | `ROBOS-1222.md` |
| 1230 | Acompanhamentos | Log | 5 | 1 | 14 | 0 | `ROBOS-1230.md` |
| 1502 | Expedição | Entradas | 3 | 1 | 14 | 0 | `ROBOS-1502.md` |
| 1998 | Cotação | Compras | 7 | 2 | 14 | 0 | `ROBOS-1998.md` |
| 1470 | NF | Simples Remessa | 2 | 1 | 13 | 0 | `ROBOS-1470.md` |
| 1478 | Estoque | Entrada | 6 | 2 | 12 | 0 | `ROBOS-1478.md` |
| 1 | Lead | 1 | 1 | 7 | 0 | `ROBOS-1.md` |
| 1674 | Contas a Receber | 4 | 1 | 5 | 0 | `ROBOS-1674.md` |
| 2006 | Análise | Cadastro | 3 | 1 | 4 | 0 | `ROBOS-2006.md` |
| 1234 | Entregas | Log | 6 | 3 | 3 | 0 | `ROBOS-1234.md` |
| 1556 | Contratação | 5 | 3 | 3 | 0 | `ROBOS-1556.md` |
| 2074 | Cotações | Fornecedores | 4 | 1 | 3 | 0 | `ROBOS-2074.md` |
| 1118 | Fechamento | O.S | 3 | 1 | 2 | 0 | `ROBOS-1118.md` |
| 1320 | Fornecedores | 7 | 2 | 2 | 0 | `ROBOS-1320.md` |
| 1238 | Boleto Bancário | 4 | 1 | 1 | 0 | `ROBOS-1238.md` |
| 1266 | Gestão | Acessos | 1 | 1 | 1 | 0 | `ROBOS-1266.md` |
| 1316 | Empresas (Clientes) | 5 | 1 | 1 | 0 | `ROBOS-1316.md` |
| 1324 | Transportadoras | 3 | 1 | 1 | 0 | `ROBOS-1324.md` |
| 1328 | Stakeholders (Empresas) | 3 | 1 | 1 | 0 | `ROBOS-1328.md` |
| 1550 | Recrutamento | 6 | 1 | 1 | 0 | `ROBOS-1550.md` |
| 1806 | Prospecção | Fornecedores | 2 | 1 | 1 | 0 | `ROBOS-1806.md` |
| 31 | Fatura | 1 | 0 | 0 | 0 | `ROBOS-31.md` |
| 1140 | Auditoria | Saídas | 11 | 0 | 0 | 0 | `ROBOS-1140.md` |
| 1186 | Gestão | Compras | 5 | 0 | 0 | 0 | `ROBOS-1186.md` |
| 1226 | Pagamentos | Log | 2 | 0 | 0 | 0 | `ROBOS-1226.md` |
| 1242 | PIX e Transferências | 3 | 0 | 0 | 0 | `ROBOS-1242.md` |
| 1246 | Centro | Custos | 9 | 0 | 0 | 0 | `ROBOS-1246.md` |
| 1258 | Férias | 2 | 0 | 0 | 0 | `ROBOS-1258.md` |
| 1262 | Criação | Acessos | 5 | 0 | 0 | 0 | `ROBOS-1262.md` |
| 1270 | Auditoria | Acessos | 3 | 0 | 0 | 0 | `ROBOS-1270.md` |
| 1276 | Manutenção | Infra | Tecnologia | 1 | 0 | 0 | 0 | `ROBOS-1276.md` |
| 1280 | Pagamentos | Tecnologia e Processos | 1 | 0 | 0 | 0 | `ROBOS-1280.md` |
| 1332 | Banco | Talentos | 1 | 0 | 0 | 0 | `ROBOS-1332.md` |
| 1338 | Plano de Contas | 1 | 0 | 0 | 0 | `ROBOS-1338.md` |
| 1350 | Task Score | Pontuação | 1 | 0 | 0 | 0 | `ROBOS-1350.md` |
| 1362 | Compras | Tecnologia e Processos | 1 | 0 | 0 | 0 | `ROBOS-1362.md` |
| 1366 | Compras | Gravação | 1 | 0 | 0 | 0 | `ROBOS-1366.md` |
| 1370 | Suprimentos | Compras | 5 | 0 | 0 | 0 | `ROBOS-1370.md` |
| 1388 | Compras | 1 | 0 | 0 | 0 | `ROBOS-1388.md` |
| 1404 | Compras | Estoque/Triagem | 4 | 0 | 0 | 0 | `ROBOS-1404.md` |
| 1412 | Remuneração | Variável | 1 | 0 | 0 | 0 | `ROBOS-1412.md` |
| 1428 | Auditoria | Entradas | 2 | 0 | 0 | 0 | `ROBOS-1428.md` |
| 1432 | Conciliação | Bancária | 2 | 0 | 0 | 0 | `ROBOS-1432.md` |
| 1440 | Acompanhamentos | Compras | 7 | 0 | 0 | 0 | `ROBOS-1440.md` |
| 1444 | Ordem | Serviço | 3 | 0 | 0 | 0 | `ROBOS-1444.md` |
| 1466 | Produtos | 1 | 0 | 0 | 0 | `ROBOS-1466.md` |
| 1482 | Triagem | 4 | 0 | 0 | 0 | `ROBOS-1482.md` |
| 1486 | Estoque | Saída | 1 | 0 | 0 | 0 | `ROBOS-1486.md` |
| 1494 | Trocas | Devoluções | 4 | 0 | 0 | 0 | `ROBOS-1494.md` |
| 1510 | Box | Expedição | Saídas | 6 | 0 | 0 | 0 | `ROBOS-1510.md` |
| 1514 | Limpeza | 6 | 0 | 0 | 0 | `ROBOS-1514.md` |
| 1518 | Gestão | Manuseio | 11 | 0 | 0 | 0 | `ROBOS-1518.md` |
| 1530 | Controle | Jornada | 4 | 0 | 0 | 0 | `ROBOS-1530.md` |
| 1534 | EPIs | 3 | 0 | 0 | 0 | `ROBOS-1534.md` |
| 1538 | Vale | Transporte | 1 | 0 | 0 | 0 | `ROBOS-1538.md` |
| 1560 | Desligamento | 4 | 0 | 0 | 0 | `ROBOS-1560.md` |
| 1566 | Compras | 1 | 0 | 0 | 0 | `ROBOS-1566.md` |
| 1570 | Gestão | Desenvolvimento | 7 | 0 | 0 | 0 | `ROBOS-1570.md` |
| 1604 | Gestão | Empréstimos | 1 | 0 | 0 | 0 | `ROBOS-1604.md` |
| 1612 | Onboarding | 11 | 0 | 0 | 0 | `ROBOS-1612.md` |
| 1616 | Treinamento | 1 | 0 | 0 | 0 | `ROBOS-1616.md` |
| 1686 | REQ | Materiais | Estoque/Triagem | 4 | 0 | 0 | 0 | `ROBOS-1686.md` |
| 1698 | DTF | Têxtil | 1 | 0 | 0 | 0 | `ROBOS-1698.md` |
| 1702 | Gravação | Telas | Clichês | 4 | 0 | 0 | 0 | `ROBOS-1702.md` |
| 1744 | Conserto | Interno | 1 | 0 | 0 | 0 | `ROBOS-1744.md` |
| 1752 | Créditos | Fornecedores | 1 | 0 | 0 | 0 | `ROBOS-1752.md` |
| 1756 | REQ | Materiais | Gravação | 1 | 0 | 0 | 0 | `ROBOS-1756.md` |
| 1778 | DTF | UV | 1 | 0 | 0 | 0 | `ROBOS-1778.md` |
| 1782 | Jurídico | 1 | 0 | 0 | 0 | `ROBOS-1782.md` |
| 1786 | Contabilidade | 1 | 0 | 0 | 0 | `ROBOS-1786.md` |
| 1790 | Gestão | Notas Fiscais | 6 | 0 | 0 | 0 | `ROBOS-1790.md` |
| 1794 | Controle | Patrimônio | 1 | 0 | 0 | 0 | `ROBOS-1794.md` |
| 1798 | Folha | Pagamento | 3 | 0 | 0 | 0 | `ROBOS-1798.md` |
| 1802 | Endomarketing | 1 | 0 | 0 | 0 | `ROBOS-1802.md` |
| 1810 | Validação | Transporte | 2 | 0 | 0 | 0 | `ROBOS-1810.md` |
| 1816 | Colaboradores | Concorrentes | Fornecedores | 1 | 0 | 0 | 0 | `ROBOS-1816.md` |
| 1820 | Concorrentes | Inteligência Dados | 2 | 0 | 0 | 0 | `ROBOS-1820.md` |
| 1824 | Modelagem | Concorrentes | 1 | 0 | 0 | 0 | `ROBOS-1824.md` |
| 1878 | Contas a Pagar | Futuro | 3 | 0 | 0 | 0 | `ROBOS-1878.md` |
| 1886 | Gestão | Resultados | 4 | 0 | 0 | 0 | `ROBOS-1886.md` |
| 1946 | Gestão | Contas | Pagar | 1 | 0 | 0 | 0 | `ROBOS-1946.md` |
| 1954 | Follow Up | Orçamentos | 4 | 0 | 0 | 0 | `ROBOS-1954.md` |
| 1958 | Ficha | Técnica | Gravação | 18 | 0 | 0 | 0 | `ROBOS-1958.md` |
| 1974 | Corte | Mídia | 4 | 0 | 0 | 0 | `ROBOS-1974.md` |
| 1978 | Sublimação | Caneca | 3 | 0 | 0 | 0 | `ROBOS-1978.md` |
| 1988 | Decalque | Forno | 8 | 0 | 0 | 0 | `ROBOS-1988.md` |
| 1992 | Aplicação | Mídia | 4 | 0 | 0 | 0 | `ROBOS-1992.md` |
| 2002 | Contas | Bancárias | 1 | 0 | 0 | 0 | `ROBOS-2002.md` |
| 2010 | Comercial | SDR | 3 | 0 | 0 | 0 | `ROBOS-2010.md` |
| 2034 | Cotação | Gravação | Comercial | 1 | 0 | 0 | 0 | `ROBOS-2034.md` |
| 2038 | Portal | Colaborador | 1 | 0 | 0 | 0 | `ROBOS-2038.md` |
| 2042 | Ficha | Técnica | Artes | Fechamento | 1 | 0 | 0 | 0 | `ROBOS-2042.md` |
| 2046 | Ficha | Técnica | Triagem | 1 | 0 | 0 | 0 | `ROBOS-2046.md` |
| 2060 | Gestão | Disciplinar | 1 | 0 | 0 | 0 | `ROBOS-2060.md` |
| 2068 | Solicit | Pag | Departamento Pessoal | 1 | 0 | 0 | 0 | `ROBOS-2068.md` |
| 2186 | Armazenagem | Estoque | 8 | 0 | 0 | 0 | `ROBOS-2186.md` |
| 2194 | Inventário | Estoque | 1 | 0 | 0 | 0 | `ROBOS-2194.md` |
| 2264 | Box | Manuseio | 2 | 0 | 0 | 0 | `ROBOS-2264.md` |
| 2268 | Contas a Pagar Exemplo | 1 | 0 | 0 | 0 | `ROBOS-2268.md` |
| 2272 | Gravação | 1 | 0 | 0 | 0 | `ROBOS-2272.md` |
| 2280 | Automações | Execuções | 1 | 0 | 0 | 0 | `ROBOS-2280.md` |
| 2284 | Item | Orçamento | 1 | 0 | 0 | 0 | `ROBOS-2284.md` |

SPAs com versão antiga e 2.0: as duas versões estão na tabela (ex.: Gestão | Compras 1186 × Solicitação/Ordem/Acompanhamento 2212/2216/2226 da seção Compras | 2.0). As automações vivas da cadeia de compra estão **na 2.0** (2212: 9 etapas com modelo; 2216: 7; 2226: 3); a 1186 antiga não tem robô.

## 4. BizProc apagados chamados por robô (modelo de etapa que chama → alvo)

| Alvo (apagado) | Chamado por (funil:modelo de etapa) |
|---|---|
| 1814 | 2274_1744:4362, 2_30:736 |
| 2026 | 1114_52:754, 1114_52:764, 7_None:522 |
| 2126 | 2226_1606:2454 |
| 2210 | 1478_734:2208 |
| 2242 | 2054_1372:1810 |
| 2244 | 2054_1372:1810 |
| 2266 | 1452_424:4376, 2274_1744:4362, 2_30:736 |
| 2406 | 1114_52:1786 |
| 2496 | 7_None:490 |
| 2510 | 7_None:490 |
| 2720 | 7_None:490 |
| 2936 | 2274_1744:4362, 2_30:736 |
| 2938 | 2054_1372:1810 |
| 2940 | 2054_1372:1810 |
| 2942 | 2212_1580:3012 |
| 3008 | 2212_1580:2468 |
| 3092 | 2018_1306:3202 |
| 3098 | 2216_1596:3074 |
| 3102 | 2226_1606:2454 |
| 3104 | 1218_188:1788, 1506_1752:4410, 1506_476:1172, 2226_1606:2454, 2274_1744:4362 |
| 3106 | 1222_190:3120, 2018_1322:3224 |
| 3118 | 1218_188:1110 |
| 3144 | 1218_188:1110, 1222_190:1018, 2226_1606:2454 |
| 3146 | 1230_194:1500 |
| 3148 | 1222_190:1018, 1690_730:1324 |
| 3150 | 1690_730:1324 |
| 3158 | 2054_1372:1810 |
| 3162 | 2216_1596:3060 |
| 3178 | 2178_1516:2376, 2178_1516:3056, 2178_1568:3278 |
| 3186 | 2_30:1688 |
| 3188 | 2006_1270:2204 |
| 3190 | 2006_1270:2206 |
| 3192 | 2018_1306:3194 |
| 3214 | 1136_104:1746, 2018_1306:3202, 2018_1322:3224, 2212_1580:2462, 2212_1594:3246, 2216_1596:3064, 2216_1596:3096 |
| 3234 | 2018_1322:3216 |
| 3260 | 2054_1372:1810 |
| 3310 | 1296_268:3300, 1296_268:3302 |
| 3484 | 1300_270:3468, 1300_270:3470 |
| 3606 | 1304_1110:3614, 1304_1110:3616 |
| 3722 | 2050_1356:3706, 2050_1356:3708 |
| 3766 | 1284_1112:3752, 1284_1112:3756 |
| 3854 | 1288_1344:3838, 1288_1344:3840 |
| 3942 | 1292_1346:3910, 1292_1346:3912 |
| 3968 | 1308_1126:3952, 1308_1126:3954 |
| 4058 | 1312_276:4042, 1312_276:4044 |
| 4102 | 1970_1132:4086, 1970_1132:4088 |
| 4310 | 2178_1572:4312 |
| 4322 | 2178_1568:3278 |
| 4340 | 2216_1596:3060 |
| 4346 | 2226_1606:2454 |
| 4352 | 2274_1744:4356, 2_30:736 |
| 4380 | 1452_424:2268 |
| 4384 | 1218_188:1110 |
| 4388 | 1218_188:1110, 2_30:736 |

## 5. O que não abriu e por quê

- **SPA 2280 "Automações | Execuções" (funil 1754)**: a tela de automação responde "O componente não suporta esta entidade CRM" (automação não habilitada na SPA). Não há o que ler.
- **Fatura antiga (INVOICE)**: não está na lista de 458 e a tela `/crm/configs/automation/INVOICE/0/` falhou ao carregar (redirecionamento). A fatura em uso é a nova (31), lida: sem robô.
- **Empresa e Contato** não têm etapas: os modelos estão na lista de Processos de negócio (ver `../ACESSOS-TELAS.md` §5.5 — Empresa 6 modelos, Contato 5; "Atribuir Contatos ao Responsável (Claude)" do Contato roda **ao criar**).
- Quatro funis falharam na 1ª passada por erro de rede e foram relidos com sucesso (1284/1742, 1288/1344, 1970/1132, 2226/1670); o Orçamento precisou do endereço `/crm/configs/automation/QUOTE/0/`.
- Valores de lista mostrados por código (hash) quando o campo é de outra entidade sem lista carregada; nomes de etapa de funis de outras SPAs resolvidos pela lista de etapas da API (B1).