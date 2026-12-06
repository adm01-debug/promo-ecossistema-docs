# BX-B2 — Automações do Bitrix24 (modelos BizProc + robôs de etapa)

Validação B2 · 06/12/2026 · só leitura (Bitrix via `bx-leitura.sh`/`bx/call.py`, repositórios via `git grep origin/main`).
Respostas cruas: `~/projetos/_tmp/claude/manual/validacao/bx2/B2/` (`tpl/<ID>.json` = 170 modelos com o campo TEMPLATE; `dec/<ID>.md` = cada um decodificado; `reduced.md` = os 124 distintos; `instances.json`, `tasks*.json`, `status-all.json`, `fields/`, `grep/`).

## 1. Resumo em 10 linhas

1. O Bitrix devolveu **170 modelos BizProc**, todos lidos com o campo TEMPLATE e decodificados: 5 listas antigas (2019), 7 do Drive (6 padrão + 3296), 1 de lead, 1 de IA de ligações e **156 "(Claude)"** (04 a 06/11/2026, 1 deles de teste).
2. Gatilhos: 81 manuais (chamados por robô ou n8n), 13 ao criar, 70 ao alterar e 6 ao criar e alterar. Nenhum por agenda: prazo e espera só existem dentro do modelo (4810, 4852, 3296).
3. **Os robôs de etapa não saem pela API**: o REST esconde os modelos de automação e o designer v3 responde 403. Provei que existem pelas execuções vivas (27 robôs de lead e 1 processo Lalamove travado desde 11/03/2026) e por tarefas abertas dos modelos 1272 e 1534. A lista dos robôs vem da leitura de tela do dossiê (27/11).
4. Achado novo: **a Expedição|Entradas (1502) tem robô de etapa** (modelo 1534, "Confirmar o Recebimento", tarefa para o Abner). O manual e o dossiê dizem que não tem.
5. Achado novo: o **4852 "Prazo e Cobrança" (4 h/24 h/48 h) é manual e nada o dispara**. O manual (cap. 08) diz que ele "dá prazo e avisa". Não dá.
6. Regras escondidas que valem dinheiro: tiragem +2% com arredondamento diferente em cada lugar, frete SPOT abaixo de R$ 499,99 vira coleta na Barilog, natureza da operação fixa por empresa × UF (SP/RR), divergência de volumes que segura o motorista, "não lacre a caixa" na expedição e validação de chave PIX.
7. **Responsáveis fixos**: Heloisa Santos (Coord. Arte-Criação) recebe mockups e o SLA de layout. Abner Pereira (Coord. TI/Processos) recebe a validação de PIX e os alertas de recebimento e expedição, que estão escritos para "Andressinha". O Joaquim (Diretor) é quem escala e quem aprova por último.
8. Herança das 38 regras com herdeiro: **13 construídas** (9 com teste e 4 sem), **10 parciais**, **13 a construir** e 2 não verificadas. Falta construir: +2%, mockup por item, SLA de layout, SPOT, natureza por UF, validação de PIX, "não lacre", soma de caixas, valor de nota ÷ 4, contato herda o dono, endereço de entrega, grupo de produção e busca de gravadora.
9. **8 divergências com as regras do dono** (vale o dono, §5): SLA de layout 4 h/24 h × RN-16 (8 h úteis); lead com chefe em 3 dias × RN-16/RN-20; PIX validado pela TI × D1; SPOT entregando direto na gravadora × D19/RN-33; natureza fixa por UF × D16; filiais vivas × D6; prazo de montagem do orçamento sem regra do dono; frete decidido na compra × D2. Achei também um conflito do próprio dono: RN-18 × D16.
10. **Itens mortos**: 5 "ZZ Sonda", 2 testes, 2 avisos de depuração para o usuário #26176, o 4624 com URL de exemplo, 3296, 6 modelos do Drive, 4 robôs com "URL de teste" e o processo 1306 travado há 9 meses.

## 2. Inventário completo

### 2.1 O que foi lido e o que não pôde ser lido

| Fonte | Lido | Não lido / por quê |
|---|---|---|
| `bizproc.workflow.template.list` com TEMPLATE, PARAMETERS, VARIABLES, CONSTANTS | 170/170 (paginação completa) | — |
| Modelos de robô de etapa (AUTO_EXECUTE=4 / DOCUMENT_STATUS) | 0 | O REST não devolve. O filtro AUTO_EXECUTE=4 retorna `[]`, DOCUMENT_STATUS não entra no `select` e `bizprocdesigner.template.list` (v3) dá `BIZPROCDESIGNER_FEATURE_UNAVAILABLE 403`. Fonte usada: dossiê `dossies/BITRIX24-LINHA-DO-TEMPO.md` §3 (linhas 199–638, leitura de tela de 27/11) — **não reconfirmável por API** |
| `bizproc.workflow.instance.list` (processos rodando) | 28 | template 1 × 27 em LEAD (robô de lembrete, começa todo dia e dura cerca de 24 h); template 1306 em DYNAMIC_1690_382 (Lalamove), **parado desde 11/03/2026** |
| `bizproc.task.list` | tarefas do usuário do webhook (#14) | Só aparecem as tarefas do dono do webhook: modelo 1272 "⚡ SOLICITAÇÃO \| PAG \| DIÁRIO" (aprovação de pagamento em 1136, 10/05/2026) e modelo 1534 "MATERIAL - ENVIADO - ESTOQUE E TRIAGEM" (7 tarefas "Confirmar o Recebimento", botão "Conferido", 14/04/2026) |
| `crm.automation.trigger.list` | `[]` | Nenhum gatilho de automação devolvido |
| Etapas (`crm.status.list`) | 3.356 etapas em 481 funis | — |

### 2.2 Os 170 modelos, um por linha

Clones idênticos (mesma lógica, só muda a SPA) aparecem cada um na sua linha. Gatilho "manual / chamado" = só roda se alguém inicia ou se outro BizProc, robô ou o n8n o chama.

| ID | Onde roda | Nome no Bitrix | Dispara | O que faz | Herdeiro (passo) |
|---|---|---|---|---|---|
| 19 | iblock_15 | Relatório de Despesas | ao criar | Lista "Relatório de Despesas": cadeia de aprovação do chefe e do Diretor; usuário #2 processa o pagamento | DP V3 |
| 21 | iblock_17 | Pedido de Compra | ao criar | Lista "Pedido de Compra" interno: aprovação do chefe e do Diretor | Supply (compra interna, SU-41) |
| 23 | iblock_19 | Solicitações Gerais | ao criar | Lista "Solicitações Gerais": aprovação do chefe e do Diretor | DP V3 |
| 25 | iblock_21 | Viagem de Negócios | ao criar | Lista "Viagem de Negócios": aprovação e registro | DP V3 |
| 27 | iblock_23 | Deixar Aprovação | ao criar | Lista "Deixar Aprovação" (licença/ausência): aprovação e lançamento no calendário de ausências | DP V3 |
| 510 | STORAGE_9718 | Aprovação em 2 estágios | manual / chamado | Modelo padrão do Bitrix para documentos do Drive (2 estágios) | nenhum (padrão) |
| 512 | STORAGE_9718 | Aprovação/Voto Simplificados | manual / chamado | Modelo padrão do Drive (voto simplificado) | nenhum (padrão) |
| 514 | STORAGE_9718 | Opinião de Especialista | manual / chamado | Modelo padrão do Drive (opinião de especialista) | nenhum (padrão) |
| 516 | STORAGE_9718 | Read workflow element | manual / chamado | Modelo padrão do Drive (leitura) | nenhum (padrão) |
| 518 | STORAGE_9718 | Primeira Aprovação | manual / chamado | Modelo padrão do Drive (primeira aprovação) | nenhum (padrão) |
| 520 | STORAGE_9718 | Aprovar elemento com status | manual / chamado | Modelo padrão do Drive (aprovar com status) | nenhum (padrão) |
| 590 | Lead (1) | Processar Lead | ao criar | Lead novo: cria a tarefa "Processar Lead" para o responsável do lead | Champions (P04/P05) |
| 3296 | STORAGE_11 | Apagar Arquivos Temporários | manual / chamado | Espera 1 dia e apaga o arquivo temporário do Drive (usado só pelo 4624) | nenhum |
| 4480 | Fatura (31) | Pedido de Vendas - Teste Joaquim (Claude) | ao criar | Máquina de estados vazia de teste ("Teste Joaquim") | nenhum (teste) |
| 4482 | Empresa (4) | Buscar Dados Cadastrais - Cliente (Claude) | manual / chamado | Manda o CNPJ do cliente ao n8n "dados-bitrix-cliente" para preencher o cadastro | Singu (P15) |
| 4484 | Empresa (4) | Buscar Dados Cadastrais - Fornecedor/Transportadora (Claude) | manual / chamado | Igual ao 4482 para fornecedor/transportadora (n8n "dados-bitrix-fornecedor") | Singu (mestre de fornecedor, D34) |
| 4486 | Empresa (4) | Buscar Última Atualização (Claude) | manual / chamado | Manda a empresa ao n8n "ultima-atualizacao" (data da última atualização do cadastro) | Singu |
| 4488 | Empresa (4) | Atribuir Contatos ao Responsável (Claude) | manual / chamado | Rodízio: manda id da empresa e novo responsável ao n8n "rodizio-clientes" (passa os contatos ao novo dono) | Singu (P02/P45, RN-03) |
| 4490 | Empresa (4) | Atualização Histórico Carteira Comercial (Claude) | manual / chamado | Histórico da carteira: acrescenta o responsável anterior no histórico e grava o atual | Singu (P02) |
| 4492 | Lalamove (1690) | Trocar Motorista - LOG (Claude) | manual / chamado | Lalamove: trocar motorista (exige motivo, id do pedido e do motorista; n8n; move etapa) | Lalamove V2 (P27) |
| 4494 | Lalamove (1690) | Cancelar Pedido - LOG (Claude) | manual / chamado | Lalamove: cancelar pedido (exige motivo; n8n; move etapa) | Lalamove V2 (P27) |
| 4496 | Lalamove (1690) | Taxa de Urgência - LOG (Claude) | manual / chamado | Lalamove: taxa de urgência (grava o acréscimo e manda ao n8n) | Lalamove V2 (P27) |
| 4498 | Item | Negócio (2054) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto (id, qtd, preço) ao item do negócio e manda aviso de depuração "Dentro do flxuo" ao usuário #26176 | Champions (P18) |
| 4500 | Cotação | Compras (1998) | Enviar Produtos para SPA Compras (Claude) | manual / chamado | Adiciona 1 produto ao cartão de Cotação de Compras | Supply (P21) |
| 4502 | Cotação | Compras (1998) | Teste (Claude) | ao criar | "Teste": manda "Criou" ao usuário #26176 quando nasce uma cotação de compras | nenhum (teste) |
| 4504 | Orçamento (7) | Vincula Contato a Empresa (Claude) | ao criar | Orçamento novo: vincula ao orçamento os contatos da empresa | Gifts (P07) |
| 4506 | Artes | Criação (1114) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto ao cartão de Artes | Design (P08) |
| 4508 | Orçamento (7) | Alterar Status Orçamento (Claude) | manual / chamado | Espelha a etapa do cartão de Artes no campo STATUS|CRIAÇÃO|ARTE do orçamento (18 ramos, funis 52/56) | Design→Gifts (P08/P09) |
| 4510 | Lalamove (1690) | Nome do Card (Claude) | ao alterar | Monta o nome do cartão Lalamove (SPOT x outras origens) | Lalamove V2 (nome = artefato do Bitrix) |
| 4512 | Estoque | Entrada (1478) | Automações que Rodam na Criação (Claude) | ao criar | Monta o nome "ID - ESTOQUE - ..." ao criar (funil 734) | Estoki (artefato) |
| 4514 | Estoque | Entrada (1478) | Automações que Rodam na Atualização (Claude) | ao alterar | Igual ao 4512 ao alterar | Estoki (artefato) |
| 4516 | Estoque | Entrada (1478) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à Entrada de Estoque | Estoki (P28) |
| 4518 | Fechamento | O.S (1118) | Tiragem Adicionada (Claude) | ao alterar | O.S.: QUANTIDADE AJUSTADA = pedido × 1,02 arredondado para cima | Design/Supply (P20/P21, DD-34) |
| 4520 | Fechamento | O.S (1118) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à O.S. | Design (P20) |
| 4522 | Planejamentos | Log (1452) | Adicionar Produtos LOG (Claude) | manual / chamado | Adiciona 1 produto ao Planejamento de Logística | Loggi (P26) |
| 4524 | Expedição | Saídas (1506) | Adicionar Produtos EXP (Claude) | manual / chamado | Adiciona 1 produto à Expedição|Saídas | Estoki (P34) |
| 4526 | Orçamento (7) | Nome do Card - Cria (Claude) | ao criar | Nome do orçamento "ORÇ-0{nº}/26 | ORÇAMENTO | empresa" ao criar (ano 26 fixo no texto) | Gifts (P07) |
| 4528 | Orçamento (7) | Nome do Card - Atualiza (Claude) | ao alterar | Igual ao 4526 ao alterar | Gifts (P07) |
| 4530 | Orçamento (7) | Arte Atualiza Orçamento (Claude) | manual / chamado | Copia o mockup do cartão de Artes para o orçamento, grava o ID do cartão de coordenação, move o orçamento para "Revisão | Layout" e limpa o motivo de correção | Design→Gifts (P09) |
| 4532 | Negócio (2) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto ao negócio | Champions (P14) |
| 4534 | Negócio (2) | Nome do Card (Claude) | ao criar e ao alterar | Nome do negócio "NEGOCIO | empresa | ID" | Champions (artefato) |
| 4536 | Negócio (2) | Adiciona Dados da Empresa (Claude) | ao criar e ao alterar | Endereço de entrega: se "igual ao faturamento" copia CNPJ, razão, IE, endereço, CEP, cidade, UF da empresa (ou chama 4538 + n8n); se outro local chama n8n "CNPJ-Endereço-diferente"; marca #AUTOMAÇÃO|DADOS EMPRESA | Champions+Singu (P15) |
| 4538 | Empresa (4) | Atualiza CNPJ (Claude) | manual / chamado | Copia o CNPJ do negócio para a empresa e dispara 4482 | Singu (P15) |
| 4540 | Fechamento | O.S (1118) | Nome do Card - Atualiza (Claude) | ao alterar | Nome do cartão da O.S. | Design (artefato) |
| 4542 | Negócio (2) | Grupo de Produtos (Claude) | ao alterar | Negócio alterado: chama n8n para classificar o grupo de produtos (URL malformada com "&" no lugar de "?") | Champions (P18) |
| 4544 | Item | Negócio (2054) | Grupo de Produtos (Claude) | manual / chamado | Item do negócio: se GRUPO|PRODUÇÃO vazio, chama n8n para classificar | Champions (P18) |
| 4546 | Solicitação | Revenda (2212) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à Solicitação de Compra (revenda) | Supply (P21) |
| 4548 | Solicitação | Revenda (2212) | Adicionar Tiragem (Claude) | manual / chamado | Solicitação de compra: tiragem = pedido × 1,02 arredondado para cima (manual) | Supply (P21, DD-34) |
| 4550 | Solicitação | Revenda (2212) | Vincula Contato a Empresa (Claude) | manual / chamado | Vincula à solicitação de compra os contatos da empresa fornecedora | Supply (P21) |
| 4552 | Solicitação | Revenda (2212) | Adicionar Valor Total/Unitário / Produto (Claude) | ao alterar | Valor total ↔ unitário do produto (× ou ÷ quantidade ajustada) e grava data/hora da cotação | Supply (P21) |
| 4554 | Ordem | Compra (2216) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à Ordem de Compra | Supply (P22) |
| 4556 | Contato (3) | Mensagem de WhatsApp (Claude) | manual / chamado | Manda WhatsApp ao contato pelo app Whatcrm (linha aberta 44) | Zapp (P05/P11) |
| 4558 | Artes | Criação (1114) | Modelo de Processos de Negócios (Claude) | ao alterar | Artes alterado: dispara 4508 no orçamento | Design→Gifts (P08) |
| 4560 | Acompanhamento | Pedidos (2226) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto ao Acompanhamento de Pedido | Supply (P24) |
| 4562 | Cotações | Log (1218) | Nome do Card (Claude) | manual / chamado | Nome da cotação de frete por tipo (cliente/fornecedor, principal/filial "-F seq") | Loggi (artefato) |
| 4564 | Cotações | Log (1218) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à cotação de frete | Loggi (P26) |
| 4566 | Contato (3) | Mensagem Whats Contato Fornecedor (Claude) | manual / chamado | WhatsApp ao contato do fornecedor (Whatcrm) | Zapp (P22/P24, RN-30) |
| 4568 | Coletas | Log (1222) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à Coleta | Loggi (P27) |
| 4570 | Validação | Transporte (1810) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à Validação de Transporte | Loggi (P26) |
| 4572 | Acompanhamentos | Log (1230) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto ao Acompanhamento logístico | Loggi (P38) |
| 4574 | Entregas | Log (1234) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à Entrega | Loggi (P39) |
| 4576 | Expedição | Entradas (1502) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à Expedição|Entradas | Estoki (P28) |
| 4578 | Expedição | Entradas (1502) | Nome Card (Claude) | ao alterar | Recebimento: compara volumes recebidos × a caminho; falta → alerta + chat ao responsável e ao Abner ("motorista retido aguardando autorização"); sobra → "não finalize, não libere o motorista"; igual → grava data/hora "100% auditado"; também monta o nome LOG/LALA | Estoki (P28) |
| 4580 | Lalamove (1690) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto ao cartão Lalamove | Lalamove V2 |
| 4582 | Solicitação | Revenda (2212) | Adicionar Fornecedor (Claude) | manual / chamado | Chama n8n "atualizar-fornecedores-spa" para a solicitação de compra | Supply (P21) |
| 4584 | Solicitação | Revenda (2212) | Nome do Card - Atualiza (Claude) | ao alterar | Nome da solicitação de compra | Supply (artefato) |
| 4586 | Ordem | Compra (2216) | Nome do Card - Atualiza (Claude) | ao alterar | Nome "PEDIDO | x | y" da Ordem de Compra | Supply (artefato) |
| 4588 | Acompanhamento | Pedidos (2226) | Nome do Card - Atualiza (Claude) | ao alterar | Nome do Acompanhamento de Pedido | Supply (artefato) |
| 4590 | Recebimento | Estoque (2178) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto ao Recebimento|Estoque | Estoki (P28) |
| 4592 | Recebimento | Estoque (2178) | Nome do Card - Atualiza (Claude) | ao alterar | Nome do Recebimento | Estoki (artefato) |
| 4594 | Análise | Cadastro (2006) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à Análise de Cadastro | Finance (P16) |
| 4596 | Negócio (2) | Crédito Aprovado (Claude) | manual / chamado | Crédito aprovado (manual, recebe o id do cartão 2006): grava status da análise e move o negócio para "Aprovado | Financeiro" | Finance+Champions (P16) |
| 4598 | Negócio (2) | Crédito Reprovado (Claude) | manual / chamado | Crédito reprovado: idem, move para "Reprovado | Financeiro" | Finance+Champions (P16) |
| 4600 | Cotações | Comercial (2018) | Adiciona Fornecedores (Claude) | manual / chamado | Cotação comercial: nome "COT | COMERCIAL | ID", vendedor closer = quem criou, chama n8n de fornecedores | Supply (P07/P21) |
| 4602 | Contato (3) | Enviar Email (Claude) | manual / chamado | Manda e-mail do CRM ao contato, com anexo | Zapp (Gmail do vendedor) |
| 4604 | Cotações | Comercial (2018) | Adicionar Tiragem (Claude) | manual / chamado | Cotação comercial: tiragem = pedido × 1,02 (sem arredondar) | Supply (DD-34) |
| 4606 | Cotações | Comercial (2018) | Adicionar Valor Total/Unitário (Claude) | ao alterar | Cotação comercial: valor total ↔ unitário | Supply (P21) |
| 4608 | Solicitação | Revenda (2212) | Adicionar Foto SKU Gravação (Claude) | manual / chamado | Chama n8n para buscar fornecedores de gravação pelo SKU (foto) | Supply (P32b) |
| 4610 | Solicitação | Revenda (2212) | Adicionar Valor Total/Unitário / Gravação (Claude) | ao alterar | Valor da gravação total ↔ unitário | Supply (P32b) |
| 4612 | Solicitação | Revenda (2212) | Buscar Gravações (Claude) | ao alterar | Ao alterar, uma vez: chama n8n "busca-fornecedores-compras-gravacao" pela técnica | Supply (P32b) |
| 4614 | Expedição | Saídas (1506) | Adicionar Produtos N8N (Claude) | ao alterar | Expedição: chama n8n uma vez para trazer os produtos e dispara 4616 | Estoki (P34) |
| 4616 | Expedição | Saídas (1506) | Atualiza Status Produtos (Claude) | manual / chamado | Confere se todos os produtos do negócio já estão na expedição: "pedido incompleto" ou "completo" ("inserir presente na caixa"); grava TIPO DE ENVIO | Estoki (P34) |
| 4618 | Expedição | Saídas (1506) | Conferência de Produtos (Claude) | ao alterar | Conferência: enviada < pedido → alerta crítico "não lacre a caixa, recontagem" + Abner; ≥ pedido → "liberado para faturamento", AGRUPAR PRODUTOS | Estoki (P34) |
| 4620 | Expedição | Saídas (1506) | Nome do Card - Atualiza (Claude) | ao alterar | Nome do cartão de expedição (ramo ITEM desativado) | Estoki (artefato) |
| 4622 | Expedição | Saídas (1506) | Somar Volumes (Claude) | ao alterar | Soma os volumes das caixas | Estoki (P34) |
| 4624 | Contato (3) | WhatsApp Novo - N8N - EvoAPI (Claude) | manual / chamado | WhatsApp novo: sobe arquivo no Drive, dispara 3296 e chama "seu n8n" (URL de exemplo, não funciona) | nenhum (morto) |
| 4626 | Silk | Têxtil (1296) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto (id, qtd, preço) ao cartão; chamado de fora | Fast (P31/P32) |
| 4628 | Silk | Têxtil (1296) | Atualizar Etapas (Claude) | ao alterar | Espelha a etapa do estúdio no cartão-mãe do Planejamento (campo UF_CRM_96_1768660239) | Fast→Champions (P32) |
| 4630 | Silk | Têxtil (1296) | Adicionar Tiragem (Claude) | ao alterar | Preenche a quantidade do produto; quantidade ajustada = pedido × 1,02 SEM arredondar | Fast (P31, DD-34) |
| 4632 | Silk | Têxtil (1296) | Nome do Card - Atualiza (Claude) | ao alterar | Nome "GRAVAÇÃO | nº do pedido" lendo a Ordem de Compra 2216 — DEFEITO: filtro "≠" lê a Ordem errada | Fast (artefato) |
| 4634 | Silk | Vinílico/UV | Plano (1300) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto (id, qtd, preço) ao cartão; chamado de fora | Fast (P31/P32) |
| 4636 | Silk | Vinílico/UV | Plano (1300) | Adicionar Tiragem (Claude) | ao alterar | Preenche a quantidade do produto; quantidade ajustada = pedido × 1,02 SEM arredondar | Fast (P31, DD-34) |
| 4638 | Silk | Vinílico/UV | Plano (1300) | Nome do Card - Atualiza (Claude) | ao alterar | Nome "GRAVAÇÃO | nº do pedido" lendo a Ordem de Compra 2216 | Fast (artefato) |
| 4640 | Silk | Vinílico/UV | Plano (1300) | Atualizar Etapas (Claude) | ao alterar | Espelha a etapa do estúdio no cartão-mãe do Planejamento (campo UF_CRM_96_1768660239) — DEFEITO: ramo "Coletado" inclui "Finalizado" | Fast→Champions (P32) |
| 4642 | Silk | Vinílico/UV | Rotativo (1304) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto (id, qtd, preço) ao cartão; chamado de fora | Fast (P31/P32) |
| 4644 | Silk | Vinílico/UV | Rotativo (1304) | Adicionar Tiragem (Claude) | ao alterar | Preenche a quantidade do produto; quantidade ajustada = pedido × 1,02 SEM arredondar | Fast (P31, DD-34) |
| 4646 | Silk | Vinílico/UV | Rotativo (1304) | Nome do Card - Atualiza (Claude) | ao alterar | Nome "GRAVAÇÃO | nº do pedido" lendo a Ordem de Compra 2216 | Fast (artefato) |
| 4648 | Silk | Vinílico/UV | Rotativo (1304) | Atualizar Etapas (Claude) | ao alterar | Espelha a etapa do estúdio no cartão-mãe do Planejamento (campo UF_CRM_96_1768660239) | Fast→Champions (P32) |
| 4650 | Silk | Decalque (2050) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto (id, qtd, preço) ao cartão; chamado de fora | Fast (P31/P32) |
| 4652 | Silk | Decalque (2050) | Nome do Card - Atualiza (Claude) | ao alterar | Nome "GRAVAÇÃO | nº do pedido" lendo a Ordem de Compra 2216 | Fast (artefato) |
| 4654 | Silk | Decalque (2050) | Adicionar Tiragem (Claude) | ao alterar | Preenche a quantidade do produto; quantidade ajustada = pedido × 1,02 SEM arredondar | Fast (P31, DD-34) |
| 4656 | Silk | Decalque (2050) | Atualizar Etapas (Claude) | ao alterar | Espelha a etapa do estúdio no cartão-mãe do Planejamento (campo UF_CRM_96_1768660239) | Fast→Champions (P32) |
| 4658 | Fiber | Laser (1284) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto (id, qtd, preço) ao cartão; chamado de fora | Fast (P31/P32) |
| 4660 | Fiber | Laser (1284) | Nome do Card - Atualiza (Claude) | ao alterar | Nome "GRAVAÇÃO | nº do pedido" lendo a Ordem de Compra 2216 | Fast (artefato) |
| 4662 | Fiber | Laser (1284) | Adicionar Tiragem (Claude) | ao alterar | Preenche a quantidade do produto; quantidade ajustada = pedido × 1,02 SEM arredondar | Fast (P31, DD-34) |
| 4664 | Fiber | Laser (1284) | Atualizar Etapas (Claude) | ao alterar | Espelha a etapa do estúdio no cartão-mãe do Planejamento (campo UF_CRM_96_1768660239) — sem ramo "Material Coletado" | Fast→Champions (P32) |
| 4666 | Laser | CO2 (1288) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto (id, qtd, preço) ao cartão; chamado de fora | Fast (P31/P32) |
| 4668 | Laser | CO2 (1288) | Nome do Card - Atualiza (Claude) | ao alterar | Nome "GRAVAÇÃO | nº do pedido" lendo a Ordem de Compra 2216 — DEFEITO: ramo sempre roda | Fast (artefato) |
| 4670 | Laser | CO2 (1288) | Adicionar Tiragem (Claude) | ao alterar | Preenche a quantidade do produto; quantidade ajustada = pedido × 1,02 SEM arredondar | Fast (P31, DD-34) |
| 4672 | Laser | CO2 (1288) | Atualizar Etapas (Claude) | ao alterar | Espelha a etapa do estúdio no cartão-mãe do Planejamento (campo UF_CRM_96_1768660239) — sem ramo "Material Coletado" | Fast→Champions (P32) |
| 4674 | Laser | UV (1292) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto (id, qtd, preço) ao cartão; chamado de fora | Fast (P31/P32) |
| 4676 | Laser | UV (1292) | Nome do Card - Atualiza (Claude) | ao alterar | Nome "GRAVAÇÃO | nº do pedido" lendo a Ordem de Compra 2216 | Fast (artefato) |
| 4678 | Laser | UV (1292) | Adicionar Tiragem (Claude) | ao alterar | Preenche a quantidade do produto; quantidade ajustada = pedido × 1,02 SEM arredondar | Fast (P31, DD-34) |
| 4680 | Laser | UV (1292) | Atualizar Etapas (Claude) | ao alterar | Espelha a etapa do estúdio no cartão-mãe do Planejamento (campo UF_CRM_96_1768660239) — sem ramo "Material Coletado" | Fast→Champions (P32) |
| 4682 | Tampografia (1308) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto (id, qtd, preço) ao cartão; chamado de fora | Fast (P31/P32) |
| 4684 | Tampografia (1308) | Nome do Card - Atualiza (Claude) | ao alterar | Nome "GRAVAÇÃO | nº do pedido" lendo a Ordem de Compra 2216 | Fast (artefato) |
| 4686 | Tampografia (1308) | Adicionar Tiragem (Claude) | ao alterar | Preenche a quantidade do produto; quantidade ajustada = pedido × 1,02 SEM arredondar | Fast (P31, DD-34) |
| 4688 | Tampografia (1308) | Atualizar Etapas (Claude) | ao alterar | Espelha a etapa do estúdio no cartão-mãe do Planejamento (campo UF_CRM_96_1768660239) — DEFEITO: "Coletado" move a mãe para "Finalizado" | Fast→Champions (P32) |
| 4690 | Hot Stamping (1312) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto (id, qtd, preço) ao cartão; chamado de fora | Fast (P31/P32) |
| 4692 | Hot Stamping (1312) | Nome do Card - Atualiza (Claude) | ao alterar | Nome "GRAVAÇÃO | nº do pedido" lendo a Ordem de Compra 2216 | Fast (artefato) |
| 4694 | Hot Stamping (1312) | Adicionar Tiragem (Claude) | ao alterar | Preenche a quantidade do produto; quantidade ajustada = pedido × 1,02 SEM arredondar | Fast (P31, DD-34) |
| 4696 | Hot Stamping (1312) | Atualizar Etapas (Claude) | ao alterar | Espelha a etapa do estúdio no cartão-mãe do Planejamento (campo UF_CRM_96_1768660239) | Fast→Champions (P32) |
| 4698 | Prensa Térmica (1970) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto (id, qtd, preço) ao cartão; chamado de fora | Fast (P31/P32) |
| 4700 | Prensa Térmica (1970) | Nome do Card - Atualiza (Claude) | ao alterar | Nome "GRAVAÇÃO | nº do pedido" lendo a Ordem de Compra 2216 | Fast (artefato) |
| 4702 | Prensa Térmica (1970) | Adicionar Tiragem (Claude) | ao alterar | Preenche a quantidade do produto; quantidade ajustada = pedido × 1,02 SEM arredondar | Fast (P31, DD-34) |
| 4704 | Prensa Térmica (1970) | Atualizar Etapas (Claude) | ao alterar | Espelha a etapa do estúdio no cartão-mãe do Planejamento (campo UF_CRM_96_1768660239) | Fast→Champions (P32) |
| 4706 | Silk | Têxtil (1296) | Aviso de Perdas (Claude) | ao alterar | Se perdas > 0: ajustada − perdas ≥ pedido → "pode seguir para coleta"; senão "processo parado" + chat ao responsável | Fast (P32, RN-13) |
| 4708 | Fiber | Laser (1284) | Aviso de Perdas (Claude) | ao alterar | Se perdas > 0: ajustada − perdas ≥ pedido → "pode seguir para coleta"; senão "processo parado" + chat ao responsável | Fast (P32, RN-13) |
| 4710 | Laser | CO2 (1288) | Aviso de Perdas (Claude) | ao alterar | Se perdas > 0: ajustada − perdas ≥ pedido → "pode seguir para coleta"; senão "processo parado" + chat ao responsável | Fast (P32, RN-13) |
| 4712 | Laser | UV (1292) | Aviso de Perdas (Claude) | ao alterar | Se perdas > 0: ajustada − perdas ≥ pedido → "pode seguir para coleta"; senão "processo parado" + chat ao responsável | Fast (P32, RN-13) |
| 4714 | Silk | Vinílico/UV | Plano (1300) | Aviso de Perdas (Claude) | ao alterar | Se perdas > 0: ajustada − perdas ≥ pedido → "pode seguir para coleta"; senão "processo parado" + chat ao responsável | Fast (P32, RN-13) |
| 4716 | Silk | Vinílico/UV | Rotativo (1304) | Aviso de Perdas (Claude) | ao alterar | Se perdas > 0: ajustada − perdas ≥ pedido → "pode seguir para coleta"; senão "processo parado" + chat ao responsável | Fast (P32, RN-13) |
| 4718 | Tampografia (1308) | Aviso de Perdas (Claude) | ao alterar | Se perdas > 0: ajustada − perdas ≥ pedido → "pode seguir para coleta"; senão "processo parado" + chat ao responsável | Fast (P32, RN-13) |
| 4720 | Hot Stamping (1312) | Aviso de Perdas (Claude) | ao alterar | Se perdas > 0: ajustada − perdas ≥ pedido → "pode seguir para coleta"; senão "processo parado" + chat ao responsável | Fast (P32, RN-13) |
| 4722 | Silk | Decalque (2050) | Aviso de Perdas (Claude) | ao alterar | Se perdas > 0: ajustada − perdas ≥ pedido → "pode seguir para coleta"; senão "processo parado" + chat ao responsável | Fast (P32, RN-13) |
| 4724 | Prensa Térmica (1970) | Aviso de Perdas (Claude) | ao alterar | Se perdas > 0: ajustada − perdas ≥ pedido → "pode seguir para coleta"; senão "processo parado" + chat ao responsável | Fast (P32, RN-13) |
| 4726 | Créditos | Fornecedores (1752) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto a Créditos de Fornecedores | Finance (RN-34) |
| 4728 | Armazenagem | Estoque (2186) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à Armazenagem | Estoki (P30) |
| 4730 | Ordem | Compra (2216) | Valor Total Produtos (Claude) | ao alterar | Ordem de compra: valor total = quantidade ajustada × unitário, se vazio | Supply (P22) |
| 4732 | Ordem | Compra (2216) | Tipo de Frete SPOT (Claude) | ao alterar | SPOT (fornecedor 123068) sem local de entrega: valor < R$ 499,99 → frete COLETA no endereço Barilog; senão ENTREGA pela transportadora 125894 | Supply/Loggi (P22/P26) |
| 4734 | Ordem | Compra (2216) | Entrega SPOT (Claude) | ao alterar | SPOT: preenche o endereço de entrega conforme o local escolhido (Promo Brindes, Artstilo, Polo Gravações, Barilog) | Supply/Loggi (P22/P26) |
| 4736 | Acompanhamentos | Log (1230) | Nome Card (Claude) | ao alterar | Nome do Acompanhamento logístico (lê a Ordem de Compra) | Loggi (artefato) |
| 4738 | Contato (3) | Atribuir Contatos ao Responsável (Claude) | ao criar | Contato novo herda o responsável da empresa | Singu (P02) |
| 4740 | Negócio Distribuído | Filiais / PAS (2274) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto ao Negócio Distribuído (filiais) | descartado (D6) |
| 4742 | Negócio Distribuído | Filiais / PAS (2274) | Nome Card (Claude) | ao alterar | Nome do cartão de filial | descartado (D6) |
| 4744 | Negócio Distribuído | Filiais / PAS (2274) | Quantidade Produto (Claude) | ao alterar | n8n: quantidade do produto na filial | descartado (D6) |
| 4746 | Negócio Distribuído | Filiais / PAS (2274) | Editar Quantidade (Claude) | ao alterar | n8n: editar quantidade na filial | descartado (D6) |
| 4748 | Planejamentos | Log (1452) | Nome Card (Claude) | ao alterar | Nome "PPLOG | ..." do Planejamento | Loggi (artefato) |
| 4750 | Planejamentos | Log (1452) | Valor Cotação (Claude) | manual / chamado | VALOR NOTA|FRETE = valor ÷ 4 (manual) | Finance/Loggi (DD-30) |
| 4752 | Planejamentos | Log (1452) | Quantidade Volumes (Claude) | ao criar e ao alterar | Soma caixas PP/P/M/G/GG → QTD VOLUMES | Loggi/Estoki (P26/P34) |
| 4754 | NF | Simples Remessa (1470) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à NF de Simples Remessa | Finance (P40) |
| 4756 | NF | Faturamento (1474) | Adicionar Produtos (Claude) | manual / chamado | Adiciona 1 produto à NF de Faturamento | Finance (P40) |
| 4758 | Cotações | Log (1218) | Ranking Transportadoras (Claude) | manual / chamado | Chama n8n "Ranking-Transportadoras" | Loggi (P26/P35) |
| 4760 | NF | Faturamento (1474) | Tipo de Faturamento (Claude) | ao alterar | Natureza da operação: empresa emissora no Bling × UF do cliente — Brasil Marcas "dentro" se UF=SP; João Batista e Joaquim Ataides "dentro" se UF=RR; senão "fora do estado" | Finance (P40, D16/D18) |
| 4762 | Recebimento | Estoque (2178) | Controle de Qualidade Produtos (Claude) | ao alterar | Controle de qualidade: defeitos = soma das 4 reprovações; aprovados = comprado − defeitos; completar gravação = comprado − aprovados; cada repescagem vira troca ou conserto (defeito: a 2ª testa o status da 1ª) | Estoki (P29, RN-34) |
| 4764 | Contas a Pagar | Diário (1136) | Validar Chave PIX (Claude) | manual / chamado | Pedido de informação ao Abner (Coord. TI/Processos): "a chave PIX é a mesma?" + print obrigatório; se SIM chama n8n "pix-validar"; chat do Alê-Chatbot | Finance (P23) |
| 4766 | Contas a Pagar | Diário (1136) | Validar Chave PIX Bloqueada (Claude) | manual / chamado | Idêntico ao 4764 (versão "Bloqueada") | Finance (P23) |
| 4776 | Orçamento (7) | Orçamento / Mockup por item (Claude) | ao criar e ao alterar | Orçamento em "Solicitação | Layout" e campo vazio: cria um cartão por produto na SPA 2284 "MOCKUP | ORÇ id | ITEM n" (etapa MOCKUP|PENDENTE, responsável fixo Heloisa Santos) e avisa Heloisa + vendedor: só ir para ENVIAR quando todos estiverem MOCKUP|APROVADO | Design (P08, D4) |
| 4810 | Artes | Criação (1114) | Artes / SLA layout parado sem designer (Claude) | ao criar | Artes que nasce em "Aguardando | Fila | Criação": espera 4 h; sem designer responsável avisa Heloisa; +20 h (24 h) avisa Heloisa + Joaquim | Design (P08, RN-16) |
| 4836 | Negócio (2) | Numeracao Negocio - Gera (Claude) | ao criar e ao alterar | Número do negócio "NEG-{ID}/26" | Champions (P14) |
| 4838 | Negócio (2) | Recebe Numero Orcamento (Claude) | manual / chamado | Recebe no negócio o número do orçamento | Champions (P14) |
| 4840 | Orçamento (7) | Repassa Numero pro Negocio (Claude) | manual / chamado | Repassa o número do orçamento para o negócio (dispara 4838) | Champions (P14) |
| 4842 | Negócio (2) | Busca Numero Orcamento (Claude) | ao criar e ao alterar | Negócio com orçamento vinculado e sem número: dispara 4840 | Champions (P14) |
| 4844 | Orçamento (7) | ZZ Sonda V1 (Claude) | manual / chamado | ZZ Sonda (teste) | nenhum (teste) |
| 4846 | Orçamento (7) | ZZ Sonda Cond B (Claude) | manual / chamado | ZZ Sonda (teste) | nenhum (teste) |
| 4848 | Orçamento (7) | ZZ Sonda Data (Claude) | manual / chamado | ZZ Sonda (teste) | nenhum (teste) |
| 4850 | Orçamento (7) | ZZ Sonda G (Claude) | manual / chamado | ZZ Sonda (teste) | nenhum (teste) |
| 4852 | Orçamento (7) | Orçamento / Fila / Prazo e Cobrança (Claude) | manual / chamado | Prazo da fila de orçamento: criação +4 h (ALTA) / +24 h (MÉDIA ou vazio, força MÉDIA) / +48 h (BAIXA); espera; se ainda em "Solicitações" ou "Fazendo" avisa responsável + Joaquim. MANUAL e nada o dispara | Gifts/Champions (P07) |
| 4854 | Orçamento (7) | ZZ Sonda I (Claude) | manual / chamado | ZZ Sonda (teste) | nenhum (teste) |
| 5558 | WORKFLOW | Agente de IA de pontuação de chamadas | manual / chamado | Agente de IA (CoPilot) que pontua ligações: ruim ≤ 30, boa ≥ 80 | Hello V3 (P05) |

### 2.3 Robôs de etapa por funil (leitura de tela do dossiê, 27/11 — a API não devolve)

Fonte: `~/projetos/_tmp/claude/manual/dossies/BITRIX24-LINHA-DO-TEMPO.md` §3 (linhas 199–638). Os números são os IDs dos robôs na tela. A coluna "Confirmado ao vivo" mostra o que achei hoje pela API.

| SPA / funil | Robôs (IDs) | O que fazem | Confirmado ao vivo |
|---|---|---|---|
| Lead | 7 robôs de aviso | Avisam o responsável na hora e em 1 dia; avisam o chefe em 3 dias | Sim: 27 processos do template 1 em LEAD, começam todo dia e duram cerca de 24 h (`instances.json`) |
| Orçamento (7) | 486, 522, 498, 1716, 1506, 1714, **490** | Avisos e mudanças de etapa; o 490 cria o negócio no funil 30 | Não |
| Artes (1114) | 754/764, 1734, 1786, 756 | Fila, devolução para "Aguardando" sem designer ou briefing | Não |
| Negócio (2) | **1688** (→ Análise 2006), **736** (ganho → NF 1474 + Itens 2054 + Planejamento 1452) | Abrem crédito e desdobram o pedido | Não |
| Análise de Cadastro (2006) | 2204/2206 | Chamavam os BP 3188/3190, **que não existem mais** (hoje são 4596/4598) | Os modelos 3188/3190 não estão entre os 170 |
| Item do Negócio (2054) | **1810** | Cria O.S. 1118 + Solicitação de compra 2212 + cotação de gravação | Não |
| O.S. (1118) | 3078, 1458 | Avisos e etapa | Não |
| Solicitação de Compra (2212) | 2458, 3010, 3012, 2462 (URL de teste), **2468** (→ Ordem 2216) | Cotação e geração da ordem | Não |
| Ordem de Compra (2216) | 3060, 3062, 3064, **3066** (→ Contas a Pagar 1136), 1280, 3096, **3074** (→ Acompanhamento 2226), 3076 | Pagamento e acompanhamento | Não |
| Acompanhamento de Pedido (2226) | 2440, 2448, **2454** (→ Lalamove 1690 / Acomp. Log 1230 / Cotação Log 1218) | Liberar para coleta | Não |
| Contas a Pagar (1136) | 1270/**1272** (aprovação acima de R$ 3.000), **2028** (PIX), 1274, 1276 (URL de teste), 1280, 1746 | Aprovação e pagamento | Sim: tarefa de aprovação do modelo 1272 "⚡ SOLICITAÇÃO \| PAG \| DIÁRIO" (10/05/2026) |
| Planejamento Log (1452) | 2268, 4376/2270, 2272 (URL de teste), 2274, 2284 | Planejamento de frete | Não |
| Cotação Log (1218) | 1094, 1788, 1098, 1100, 1102, **1110** (→ 1230 + NF 1470/1474 + Lalamove 1690 ou Coleta 1222) | Escolha do modal | Não |
| Coletas (1222) | **1018** (→ 1230 + Expedição Entradas 1502) | Coleta feita | Não |
| Acomp. Log (1230) | 1488/1490/1492 (Rodonaves a cada 2 h), 4436 (URL de teste), **1500** (→ Entregas 1234) | Rastreio | Não |
| Entregas (1234) | 1034/1036/1030 | Copiam a SPA | Não |
| Lalamove (1690) | 11 robôs | Corrida | Sim: processo 1306 em DYNAMIC_1690_382 **parado desde 11/03/2026** |
| NF (1474/1470) | 1148/1238 | NF → 1238 | Não |
| 1238 | 1196 | — | Não |
| Expedição Entradas (1502) | **1534 (novo)** | "MATERIAL - ENVIADO - ESTOQUE E TRIAGEM": tarefa "Confirmar o Recebimento", botão "Conferido" | **Sim**: 7 tarefas em 14/04/2026 (`tasks.json`). O dossiê e o manual dizem "1502 sem robô" — **errado** |
| Recebimento (2178) | cópia de SPA (f.1570 FAIL → 1566) | — | Não |
| DP (1556) / RH (1550) | cópias 536→568→570→572; 1550 → n8n RH-Escavador | — | Não |
| Inteligência (1316/1320/1324) | robôs → n8n | — | Não |

### 2.4 Cadeias ponta a ponta

**A. Venda (P04→P14)**
Lead: robôs de aviso (na hora / 1 dia / chefe em 3 dias) + 590 cria a tarefa "Processar Lead" → Orçamento (7): 4504 vincula os contatos e 4526 dá o nome "ORÇ-0n/26" → na etapa "✨ Solicitação | Layout", o **4776** cria um cartão de mockup por produto na SPA 2284 (responsável Heloisa) e os robôs de Artes criam o cartão em 1114 → **4810**: 4 h sem designer avisa a Heloisa, 24 h avisa a Heloisa e o Joaquim → cada mudança em Artes roda 4558 → 4508, que espelha o status no orçamento → 4530 traz o mockup e move o orçamento para "⚡ Revisão | Layout" → orçamento aprovado → robô 490 cria o negócio (funil 30) → 4836 dá "NEG-{ID}/26" e 4842 → 4840 → 4838 copiam o nº do orçamento → 4534 dá o nome e 4536 traz os dados da empresa (4538 → 4482 → n8n por CNPJ).
*4852 (prazo 4/24/48 h) deveria estar nesta cadeia, mas nada o dispara.*

**B. Crédito (P16)**
Negócio, robô 1688 → cartão na Análise de Cadastro (2006) → análise por fora (n8n/pessoa) → 4596 ou 4598, que grava o status e move o negócio para "✅ Aprovado | Financeiro" ou "⛔ Reprovado | Financeiro". Os robôs 2204/2206 ainda apontam para os BP 3188/3190, que não existem mais.

**C. Pedido → compra → pagamento (P14→P24)**
Negócio ganho, robô 736 → NF 1474 + Itens 2054 + Planejamento 1452 → Item: 4544 classifica o grupo de produção (n8n) e o robô 1810 cria a O.S. 1118 (4518: +2% arredondado para cima) e a Solicitação de compra 2212 (4548 +2%, 4550 contatos do fornecedor, 4552 valor total ↔ unitário, 4612 busca a gravadora pela técnica) → robô 2468 → Ordem de Compra 2216 (4730 valor total; SPOT: 4732 coleta se < R$ 499,99, 4734 endereço) → robô 3066 → Contas a Pagar 1136 (1272: aprovação acima de R$ 3.000; 2028 → 4764: a TI valida a chave PIX) → robô 3074 → Acompanhamento 2226 → robô 2454 libera a coleta (Lalamove 1690, Acomp. Log 1230 ou Cotação Log 1218).

**D. Logística e expedição (P26→P39)**
Cotação Log 1218 (4758 ranking das transportadoras; robô 1110) → Coleta 1222 → robô 1018 → Expedição Entradas 1502: **4578** confere os volumes recebidos contra os volumes a caminho; se faltar, segura o motorista; se bater, grava "100% auditado" + robô **1534** "Confirmar o Recebimento" → Recebimento 2178: **4762** controle de qualidade (defeitos, aprovados, repescagem troca × conserto) → gravação (10 estúdios: tiragem +2% sem arredondar, aviso de perdas → "pode seguir para coleta", espelho da etapa no Planejamento) → Expedição Saídas 1506: 4614 → 4616 (pedido completo?), **4618** (enviada < pedido = "não lacre a caixa") e 4622 (soma os volumes) → NF 1474: **4760** natureza da operação por empresa × UF → Acomp. Log 1230 (Rodonaves a cada 2 h) → robô 1500 → Entregas 1234.

**E. Cadastro e carteira (P02/P15/P45)**
Empresa: 4488 rodízio (n8n passa os contatos ao novo dono) e 4490 histórico da carteira → Contato novo: 4738 herda o responsável da empresa → 4482/4484/4486 atualizam o cadastro pelo CNPJ (n8n).

**F. Pessoas (fora do pedido)**
Listas de 2019 (despesas, pedido de compra, solicitações, viagem, licença): chefe → Diretor, e o usuário #2 processa. DP 1556: robôs copiam a SPA 536 → 568 → 570 → 572. RH 1550: robô → n8n RH-Escavador.

## 3. Mapa de herança (regra do Bitrix → sistema herdeiro → passo → estado → evidência)

Evidência = `git grep` em `origin/main` de `~/projetos/<Repo>` em 06/12/2026 (commits: Champions d509ab05fd, Gifts 801aba11a, Design 37dbbb3f, Supply 15b38c60, Finance 08c3375a0, Estoki 02b49735, Fast 36cbbec30, Loggi 371dc216, Lalamove 034fab4d, Singu 92538d331, Zapp 5c03edc4292, DP 6f4c8ba28f, Hello 11e760f2). "Sem resultado" quer dizer que a busca nomeada não achou nada em `src/` e `supabase/`; outro nome pode existir (NÃO VERIFICADO).

| # | Regra do Bitrix (modelos) | Herdeiro | Passo / regra | Estado | Evidência |
|---|---|---|---|---|---|
| 1 | Lalamove: trocar motorista, cancelar, taxa de urgência (4492–4496) | Lalamove V2 | P27, D2 | [CONSTRUÍDO] | `Lalamove_V2/src/components/orders/OrderDetailModal.tsx:60-106`; testes `src/lib/__tests__/lalamoveOrderEdit.test.ts`, `lalamoveReasons.test.ts` |
| 2 | Crédito aprovado / reprovado (4596/4598, robô 1688) | Finance + Champions | P16, RN-07..10 | [CONSTRUÍDO] | `Promo_Finance_V2/src/hooks/useAnalisesCredito.ts:35`; `supabase/functions/_shared/testing/contracts.registry.ts:91`; `Promo_Champions_V2.1/src/hooks/admin/useCreditAnalysis.ts:5` |
| 3 | Ranking de transportadoras (4758) | Loggi Flow | P26/P35 | [CONSTRUÍDO] | `Loggi_Flow_V2/src/hooks/logistics/useCarrierRankings.test.ts:7` (tabela `carrier_rankings`) |
| 4 | Aprovação de pagamento acima de uma faixa (robôs 1270/1272, R$ 3.000) | Finance | P23, D1 | [CONSTRUÍDO] (valor da faixa NÃO VERIFICADO) | `Promo_Finance_V2/src/components/contas-pagar/RegistrarPagamentoDialog.helpers.ts:21`; teste `__tests__/RegistrarPagamentoDialog.alcada.test.tsx` |
| 5 | Número do orçamento (4526/4528) | Gifts | P07 | [CONSTRUÍDO] | `Promo_Gifts_V4/supabase/migrations/20251214194907_a5a0f44d-0504-411d-842a-cb07597b6ed5.sql:123` (`ORC-AAAAMMDD-NNNN`); `.github/workflows/quote-number-hardening-verify.yml` |
| 6 | Número do pedido e nº do orçamento no pedido (4836–4842) | Champions | P14 | [CONSTRUÍDO] | `Promo_Champions_V2.1/supabase/migrations/20260706160203_849fd5c0-44df-47ae-8fe5-96a9dddd27e7.sql:225`; `scripts/verify-quote-to-sale-invariants.ts:46` |
| 7 | WhatsApp ao contato e ao fornecedor (4556/4566) | Zapp | P05/P11, RN-30 | [CONSTRUÍDO] | `Zapp_Web_V2/src/hooks/__tests__/useEvolutionApi.test.ts:339` (envio de mídia) |
| 8 | Contato do orçamento (4504 vincula todos os contatos da empresa) | Gifts | P07 | [CONSTRUÍDO] (um contato por orçamento) | `Promo_Gifts_V4/supabase/migrations/20260619100000_fix_quotes_contact_id_and_index.sql`; testes `src/hooks/__tests__/useQuoteBuilderState.overwrite.test.tsx:25` |
| 9 | Volumes conferidos na coleta | Loggi Flow | P27 | [CONSTRUÍDO] | `Loggi_Flow_V2/src/components/coletas/PickupConference.tsx:60`; teste `PickupConferenceResponsavel.test.tsx` |
| 10 | Valor total ↔ unitário (4552/4606/4610/4730) | Supply | P21/P22 | [CONSTRUÍDO, SEM TESTE] | `Promo_Supply_V2/src/features/cotacoes/hooks/useCotacoes.ts:108`; `src/pages/gerar-ordem/GerarOrdem.tsx:241` (teste não encontrado na busca) |
| 11 | Score de ligação por IA (5558) | Hello V3 | P05 | [CONSTRUÍDO, SEM TESTE] | `Hello_V3/supabase/functions/score-call/index.ts`, `supabase/functions/auto-scorecard/index.ts` (faixas ≤ 30 / ≥ 80 NÃO VERIFICADAS) |
| 12 | Histórico da carteira (4490) | Singu | P02 | [CONSTRUÍDO, SEM TESTE] | `Singu_V2/src/hooks/useCarteira.ts:140` (`vw_historico_carteira`) |
| 13 | Rodízio de carteira (4488) | Singu | P02, RN-03 | [CONSTRUÍDO, SEM TESTE] | `Singu_V2/src/hooks/useRodizioEquipe.ts` (README do dono §7.3 RN-03: "já está construído") |
| 14 | E-mail ao contato com anexo (4602) | Zapp (Gmail) | P11 | [PARCIAL] | `Zapp_Web_V2/.env.example:82` `VITE_ENABLE_GMAIL_INTEGRATION=false` (Gmail existe, desligado por padrão) |
| 15 | Dados cadastrais pelo CNPJ (4482/4484/4486/4538) | Singu | P15, D34 | [PARCIAL] | Módulo de enriquecimento existe (`Singu_V2/e2e/gap-modules-smoke.spec.ts:66`); consulta CNPJ (brasilapi/receitaws/cnpja) sem resultado |
| 16 | Divergência de volumes no recebimento (4578) | Estoki | P28 | [PARCIAL] | `Estoki_V2/supabase/functions/alerta-divergencia-fornecedor/index.ts:70` (quantidade ≠ pedida); "segurar o motorista" e "sobra" sem resultado |
| 17 | Pedido completo na expedição (4614/4616) | Estoki | P34 | [PARCIAL] | `Estoki_V2/supabase/functions/picking-confirm/index.ts:181` (`pedido_completo`) + `contract.test.ts` |
| 18 | Controle de qualidade com repescagem troca × conserto (4762) | Estoki | P29, RN-34 | [PARCIAL] | Amostragem AQL: `Estoki_V2/src/features/quality/components/__tests__/amostragemUtils.test.ts`; troca × conserto sem resultado |
| 19 | Aviso de perdas → libera a coleta (4706–4724) | Fast | P32, RN-13 | [PARCIAL] | Registro de perdas: `Fast_Gravacoes_V2/supabase/migrations/20260512175348_b2547eed-9616-4252-b364-fac550a1d72b.sql:2`, `20261129210000_production_losses_contador_atomico.sql`; regra "ajustada − perdas ≥ pedido" sem resultado |
| 20 | Status da arte no orçamento e aprovação do mockup (4508/4530/4558) | Design → Gifts | P08/P09 | [PARCIAL] | `Promo_Design_V2/src/features/mockup/pages/ClientApprovalPage.tsx:6` (edge `mockup-approval`); espelho no orçamento NÃO VERIFICADO |
| 21 | Prazo do orçamento 4/24/48 h (4852) e follow-up | Champions | P12, D3 | [PARCIAL] | Cadência `quote_followup`: `Promo_Champions_V2.1/src/components/cadences/quote/EnrollQuoteCadenceDialog.tsx:30`; 4/24/48 não está no código (depende da cadência cadastrada, NÃO VERIFICADO no banco). Gifts ainda publica `quote-followup-reminders` (`Promo_Gifts_V4/supabase/EDGE_FUNCTIONS_DEPLOY_LOG.md:468`, 07/11), contra a D3 |
| 22 | Lead: tarefa "Processar Lead" + robôs de lembrete (590) | Champions | P04/P05, RN-16, RN-20 | [PARCIAL] | `Promo_Champions_V2.1/src/components/analytics/LeadSLAMonitor.tsx:40` (SLA padrão 24 h, configurável) — a RN-16 pede 1 h |
| 23 | Listas de aprovação: despesas, licença, viagem, solicitações (19–27) | DP V3 | RN-31 | [PARCIAL] | `Departamento_Pessoal_V3/src/hooks/useTabelasReferencia.ts:202` (`ferias_aprovacoes`); tabela `despesas_aprovacoes_log` (`inventario/estado/banco.json:1947`); viagem e solicitações gerais não procurados |
| 24 | Tiragem +2% (4518, 4548, 4604, 10 "Adicionar Tiragem") | Supply (compra) e Design (O.S.) | P20/P21, DD-34 | [A CONSTRUIR] | `1\.02\|quantidade_ajustada` sem resultado em Supply, Design, Fast e Estoki |
| 25 | Mockup por item com responsável fixo (4776) | Design | P08, D4 | [A CONSTRUIR] | `quote_item\|item_id.*mockup` sem resultado |
| 26 | SLA de layout parado sem designer (4810) | Design | P08, RN-16, DE-13 | [A CONSTRUIR] | Nenhum `sla` em `src/` e `supabase/functions` do Design (só classes CSS) |
| 27 | Contato herda o responsável da empresa (4738) | Singu | P02 | [A CONSTRUIR] | `herda\|inherit\|contact.*owner` sem resultado |
| 28 | Endereço de entrega igual ao de faturamento (4536) | Champions + Singu | P15 | [A CONSTRUIR] | `shipping_address\|delivery_address\|endereco_entrega` sem resultado em Champions |
| 29 | Grupo de produção do item (4542/4544) | Champions | P18 | [A CONSTRUIR] | `grupo_produ\|production_group\|pronta.?entrega` sem resultado |
| 30 | Fornecedor e gravadora por SKU/técnica (4582/4600/4608/4612) | Supply | P21/P32b | [A CONSTRUIR] | Busca por gravadora/técnica sem regra equivalente |
| 31 | SPOT: coleta abaixo de R$ 499,99 e endereço por local (4732/4734) | Supply / Loggi | P22/P26 | [A CONSTRUIR] | `499\|barilog\|artstilo` sem resultado |
| 32 | Natureza da operação por emissora × UF (4760) | Finance | P40, D16/D18, FI-34 | [A CONSTRUIR] | `Promo_Finance_V2/src/components/nfe/NovaNFeForm.tsx:64` CFOP fixo `'5102'` |
| 33 | Valor da nota de transporte = valor ÷ 4 (4750) | Finance / Loggi | DD-30 | [A CONSTRUIR] | Sem resultado; Loggi só tem peso declarado (`src/lib/rodonaves/taxableWeight.ts:24`) |
| 34 | Validação da chave PIX com print (4764/4766, robô 2028) | Finance | P23 | [A CONSTRUIR] | Só a confirmação da transferência: `Promo_Finance_V2/src/components/asaas/TransferenciaPixDialog.tsx:191` |
| 35 | Conferência "não lacre a caixa / recontagem" (4618) | Estoki | P34 | [A CONSTRUIR] | Sem resultado |
| 36 | Soma de caixas PP…GG → volumes (4622/4752) | Estoki / Loggi | P34/P26 | [A CONSTRUIR] | `caixa_?(pp\|gg)\|box_size` sem resultado; Loggi só tem `qtd_volumes` digitado |
| 37 | Etapa da gravação espelhada no pedido (10 "Atualizar Etapas") | Fast → Champions (`order_status_events`) | P32 | NÃO VERIFICADO | Não busquei o contrato de eventos do Fast |
| 38 | Pedido de compra interno (lista 21) | Supply (SU-41) | RN-32 | NÃO VERIFICADO | Não buscado |

Não herdar: os ~25 modelos "Nome do Card" (o nome é coisa do Bitrix), as filiais 4740–4746 (D6 descartou) e os mortos da §6.

**Placar**: 13 construídos (9 com teste, 4 sem), 10 parciais, 13 a construir, 2 não verificados. Nenhum [DEFEITO] achado nos herdeiros. Os defeitos estão no próprio Bitrix (§4, R-12).

## 4. Regras de negócio escondidas que o manual não tem (texto pronto para colar)

| # | Texto pronto | Onde entra | Fonte |
|---|---|---|---|
| R-01 | **Arredondamento da tiragem:** a quantidade a comprar e a da O.S. é *quantidade vendida × 1,02, sempre arredondada para cima, em peça inteira*. O Bitrix fazia isso de três jeitos diferentes: O.S. e compra com arredondamento (4518/4548), cotação comercial e gravações sem arredondamento (4604 e os 10 "Adicionar Tiragem"). No sistema novo vale uma regra só. | Cap. 10, DD-34 (completar); P20/P21 | 4518, 4548, 4604, 4630… |
| R-02 | **Valor total × unitário:** se o comprador digitar o total, o sistema calcula o unitário (total ÷ quantidade ajustada); se digitar o unitário, calcula o total. Data e hora da cotação ficam gravadas. | P21 (Supply) | 4552, 4606, 4610, 4730 |
| R-03 | **Compra SPOT sem local de entrega:** abaixo de R$ 499,99 o frete é COLETA (vai buscar e leva para a Barilog); a partir disso, ENTREGA pela transportadora contratada. Endereços de entrega possíveis: Promo Brindes, Artstilo, Polo Gravações, Barilog. *(Ver divergência D-04.)* | P22/P26 | 4732, 4734 |
| R-04 | **Mockup por item:** o pedido de layout gera um mockup **por produto** do orçamento. O orçamento só volta ao vendedor quando **todos** os mockups estiverem aprovados. | P08/P09 | 4776 |
| R-05 | **Fila de criação parada:** cartão de arte sem designer — aviso à coordenação de Arte; se continuar, escala para a diretoria. *(Prazo: ver divergência D-01.)* | P08, DE-13 | 4810 |
| R-06 | **Prazo da fila de orçamento por prioridade:** ALTA 4 h, MÉDIA 24 h, BAIXA 48 h; prioridade vazia vira MÉDIA; venceu e o orçamento não saiu → avisa o responsável e a diretoria. *(Estava escrita no Bitrix, mas desligada.)* | P07 | 4852 |
| R-07 | **Divergência de volumes no recebimento:** chegou menos do que saiu → alerta e o motorista fica retido até a liberação; chegou mais → não finaliza nem libera o motorista; bateu → grava data e hora "100% auditado". | P28 | 4578 |
| R-08 | **Conferência antes de lacrar:** quantidade separada menor que a do pedido → alerta crítico "não lacre a caixa, recontagem"; igual ou maior → "liberado para faturamento". | P34 | 4618 |
| R-09 | **Pedido completo:** a expedição só fecha a caixa quando todos os itens do pedido chegaram; se o pedido tem presente/brinde extra, avisa "inserir presente na caixa". | P34 | 4616 |
| R-10 | **Perdas na gravação liberam ou travam a coleta:** quantidade ajustada − perdas ≥ quantidade vendida → pode seguir; abaixo → processo parado e aviso ao responsável. | P32/P33, RN-13 | 4706–4724 |
| R-11 | **Controle de qualidade:** defeitos = soma das reprovações; aprovados = comprado − defeitos; o que falta gravar = comprado − aprovados; cada reprovação é marcada **troca** (volta ao fornecedor) ou **conserto** (interno). | P29, RN-34, D60 | 4762 |
| R-12 | **Defeitos do Bitrix que não podem ser copiados:** 4632 lê a ordem de compra errada; 4668 roda sempre; 4640/4688 tratam "Coletado" como "Finalizado"; 4664/4672/4680 não têm "Material Coletado"; o 4762 testa a repescagem 1 no lugar da 2; o 4542 tem a URL do n8n quebrada. | Cap. 08 (nota) | dec/<ID>.md |
| R-13 | **Validação de chave PIX:** antes de pagar, alguém confirma que a chave PIX é do fornecedor certo, com print obrigatório. *(Ver divergência D-03 sobre quem faz.)* | P23 | 4764/4766 |
| R-14 | **Contato herda o dono da empresa** e, no rodízio, os contatos passam junto com a empresa ao novo dono; o histórico guarda o dono anterior. | P02/P45 | 4488, 4490, 4738 |
| R-15 | **Endereço de entrega:** se for igual ao de faturamento, o pedido copia CNPJ, razão social, IE, endereço, CEP, cidade e UF do cadastro da empresa; se for outro local, busca o CNPJ do local de entrega. | P15 | 4536 |
| R-16 | **Volumes:** a quantidade de volumes é a soma das caixas PP, P, M, G e GG. | P26/P34 | 4622, 4752 |
| R-17 | **Pagamento acima de R$ 3.000** passa por aprovação antes de pagar. | P23 | robô 1272 (tela + tarefa viva) |

O manual já tem: grupo de produção (P18), NF de transporte com valor ¼ (DD-30), +2%/+3% (DD-34), natureza da operação no Finance (cap. 02) e follow-up 4/24/48 h (P12). Por isso não repeti essas regras aqui.

## 5. Automações que contradizem regras do dono (vale o dono)

| # | O Bitrix faz | Regra do dono | O que fazer |
|---|---|---|---|
| D-01 | 4810: avisa em 4 h e escala em 24 h corridas | RN-16: layout em **8 h úteis**, estourou → gestor da área | Design usa 8 h úteis |
| D-02 | Robôs de lead: avisam o chefe em 3 dias; o Champions tem SLA padrão de 24 h | RN-16: lead em **1 h**; RN-20: alerta no 10º dia e volta à fila em 15 dias | Champions: SLA 1 h + regra 10/15 dias |
| D-03 | 4764/4766: a validação de PIX vai para a Coordenação de TI/Processos (Abner), e os alertas de recebimento e expedição chegam a ele com o nome "Andressinha" | D1/§4: o **Finance** paga e libera; o Estoki é dono do recebimento | PIX no Finance; alertas para os papéis do Estoki/Logística (via `acesso.provisionar`, não para nomes fixos) |
| D-04 | 4734: a SPOT pode entregar direto na Artstilo ou na Polo Gravações (gravadoras de fora) | D19 + RN-33: **tudo passa pelo estoque**, material não anda sem bipar | Só endereço de estoque; a gravação externa sai do estoque (P32b) |
| D-05 | 4760: natureza fixa por emissora × UF (Brasil Marcas = SP; outras = RR) | D16/D18: modo fiscal por cliente/pedido; natureza por modo × emissora × UF na tabela `empresas` do Finance, homologada com o contador | Não copiar o 4760; usar como ponto de partida para o contador. **Atenção:** o próprio dono tem conflito entre RN-18 ("o vendedor escolhe, não há padrão") e D16 ("vazio = remessa + venda após a entrega"). Precisa de uma decisão |
| D-06 | 4740–4746 (filiais) seguem ativos | D6: descartar filiais | Não herdar |
| D-07 | 4852: prazo pela prioridade (4/24/48 h) para *fazer* o orçamento | D3 usa 4/24/48 h para o *follow-up* com o cliente, não para montar o orçamento | Decisão do dono: existe SLA para montar o orçamento? (sugestão: R-06) |
| D-08 | 4732: a regra do frete olha o valor (R$ 499,99) | D2/§4: o Loggi Flow decide modal e cotação | A regra vai para o Loggi Flow como critério, não para o Supply |

## 6. Itens mortos (listar, não apagar)

| Item | Por que está morto | Evidência |
|---|---|---|
| 4844, 4846, 4848, 4850, 4854 "ZZ Sonda" | Testes de 06/11, manuais, ninguém chama | `tpl/48xx.json` |
| 4852 "Prazo e Cobrança" | Manual e nada o inicia (regra boa, desligada — R-06) | `dec/4852.md` |
| 4480 "Pedido de Vendas - Teste Joaquim" | Máquina de estados vazia | `dec/4480.md` |
| 4502 "Teste" | Manda "Criou" para o usuário #26176 | `dec/4502.md` |
| Aviso de depuração no 4498 | "Dentro do flxuo" para o #26176 | `dec/4498.md` |
| 4624 "WhatsApp Novo - N8N - EvoAPI" | Chama "seu n8n" (URL de exemplo) | `dec/4624.md` |
| 3296 | Só existe para o 4624 | `dec/3296.md` |
| 510–520 (Drive) | Modelos padrão, nenhum uso achado | `tpl/510..520.json` |
| Listas 19–27 (2019) | Aprovações antigas; uso atual NÃO VERIFICADO | `tpl/19..27.json` |
| Ramo ITEM do 4620 | Desativado dentro do modelo | `dec/4620.md` |
| Robôs 2462, 1276, 2272, 4436 | Apontam para "URL de teste" (dossiê) | dossiê §3 |
| Robôs 2204/2206 | Chamam os BP 3188/3190, que não existem mais | dossiê §3 × `index.json` |
| Processo 1306 em Lalamove | Travado desde 11/03/2026 | `instances.json` |
| 4740–4746 (filiais) | D6 descartou | `dec/474x.md` |

## 7. Limites desta validação

- Os robôs de etapa não saem pela API (§2.1). A lista deles vem da leitura de tela de 27/11 e **não foi reconfirmada**, a não ser 1272 e 1534 (tarefas vivas) e os robôs de lead (processos vivos).
- As tarefas de BizProc só aparecem para o dono do webhook (#14). Robôs que geram tarefa para outras pessoas ficam invisíveis.
- Nenhuma URL de webhook dos modelos tem token. As URLs do n8n usam caminhos com UUID e, segundo o V6 C-02, não têm autenticação. Nada foi copiado além do nome do caminho.
- A herança foi checada por busca de texto (`git grep`). "Sem resultado" pode ser outro nome; nada foi rodado.
- Campos das 43 entidades usadas nos modelos: `bx2/B2/fields/<entidade>.json` (só nomes e tipos, nenhum dado de cliente).
