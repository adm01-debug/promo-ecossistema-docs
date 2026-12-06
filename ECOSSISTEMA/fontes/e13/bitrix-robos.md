# Bitrix24 — robôs de etapa por passo da jornada (insumo para a v1.3 do manual)

Extração somente leitura de 06/12/2026. Fontes: `validacao/bx2/VALIDACAO-TELAS.md`, `validacao/bx2/ROBOS/ROBOS-RESUMO.md` e os `validacao/bx2/ROBOS/ROBOS-<entityTypeId>.md` da cadeia do pedido. Nas colunas "Fonte", `ROBOS-xxxx.md:N` = arquivo da pasta `validacao/bx2/ROBOS/`, linha N; `VAL:N` = `VALIDACAO-TELAS.md`, linha N; `RES:N` = `ROBOS-RESUMO.md`, linha N.

Como ler:
- **Robô** aqui é o "modelo de etapa" (conjunto de ações que roda quando o cartão entra na etapa) ou o robô simples visível na tela. Cada modelo foi contado num só passo (o "passo-casa"); quando ele também mexe em outro passo, o outro passo só aponta para ele ("ver Pxx").
- **BizProc apagado** = o robô manda iniciar um processo de negócio que não existe mais (o editor abre vazio). O robô ainda cria o cartão seguinte, mas o preenchimento que esse processo fazia (copiar produtos, campos, vínculos) não acontece.
- Webhooks: endereço e caminho trocados por `<mascarado>`. "n8n prod" = servidor n8n de produção; "webhook 2" = o segundo endereço de webhook de produção; "**URL de teste**" = endereço de teste do n8n, que só responde com o editor do n8n aberto.
- Nenhum robô tem gatilho: o bloco de gatilhos está vazio nos 457 funis lidos (RES:21).

## Robôs do Bitrix por passo (leitura de tela de 06/12/2026)

### P01

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Empresas (Clientes) (1316) · 278 Cadastro \| Empresas \| CNPJá · «Filtro \| Seleção» | Robô simples de aplicativo "Request to API (Webhook)": mandaria a empresa para cadastro automático | webhook 2 `<mascarado>`; **não roda**: o aplicativo foi removido | O robô inteiro está órfão (não roda) | Antes: "Inteligência 1316 → n8n". Agora: aplicativo removido, robô não executa | ROBOS-1316.md:19; VAL:50; RES:33 |
| Stakeholders (Empresas) (1328) · 284 Stakeholders \| LinkedIn · «✨ Abra Cadabra» | Modelo 2290 «BUSCAR INFORMAÇÕES»: envia empresa, cargo e departamento para busca de decisores | webhook 2 prod `<mascarado>`; sem BizProc | não | É o único robô de inteligência comercial que **não** é do aplicativo removido | ROBOS-1328.md:17-18 |

Os outros funis de cadastro de empresa (raspagem Instagram/LinkedIn, Agente IA, atualização CNPJá) não têm robô (ROBOS-1316.md:22-47).

### P02

Sem robô na tela. Não há SPA de carteira com automação entre as entidades lidas.

### P03

Sem robô na tela. Comercial \| SDR (2010): 3 funis (Vendas Mensal SDR, Follow Up SDR, Listagem Empresas Prospecção), nenhum robô (ROBOS-2010.md:6). Follow Up (1954) funil 1430 «Análise \| Perfil \| Comprador» (cadência 01/02/03): sem robô (ROBOS-1954.md:6).

### P04

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Lead (1) · funil único · «Não designado» | 3 robôs simples: aviso imediato ao responsável; 2º aviso 1 dia depois; aviso de controle ao chefe do responsável após 3 dias parado. Texto padrão do Bitrix em inglês | não / não | não | CONFIRMADA ("7 robôs de aviso"); o modelo desta etapa tem ID 1 (o "modelo 1" dos 27 processos) | ROBOS-1.md:15-21; VAL:27-28 |

Nota (não é robô): a telefonia cria lead automaticamente em **todas** as chamadas (entrada e saída) das 5 linhas, com origem "Marketing \| Whatsapp" (VAL:19, VAL:79).

### P05

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Lead (1) · «Clientes \| Catalogar» | 2 robôs simples: aviso imediato ao responsável + aviso ao chefe após 3 dias | não / não | não | CONFIRMADA | ROBOS-1.md:23-28 |
| Lead (1) · «Processada» | 2 robôs simples: aviso imediato + aviso ao chefe após 3 dias | não / não | não | CONFIRMADA | ROBOS-1.md:30-35 |

### P06

Sem robô na tela. Negócio funis 0 (✨ Pós Venda) e 42 (⚡ Visão 360º \| Pedidos) sem robô (ROBOS-2.md:44-48, 104-108; VAL:83).

### P07

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Orçamento (7) · único · «⚠ Solicitações \| Orçamento» | 486: lê a empresa e põe o título "ORÇAMENTO – empresa – ID" | não / não | não | CONFIRMADA | ROBOS-7.md:17-19; VAL:29 |
| Cotações \| Comercial (2018) · 1306 Cot \| Pronta Entrega \| Liso · «▶ Realizar Cotação» | 3194: guarda o ID do cartão original | **3192 apagado** | não | — | ROBOS-2018.md:17-19 |
| 2018 · 1306 · «⚡ Levantamento \| Fornecedores» | 3196: manda o produto ao n8n para criar um cartão por fornecedor | n8n prod `<mascarado>` | não | — | ROBOS-2018.md:23-28 |
| 2018 · 1306 · «✳ Lista \| Transmissão \| Fornecedores» | 3198: título "COT \| fornecedor \| original", contato do fornecedor, adiciona o produto | não / não | não | — | ROBOS-2018.md:33-38 |
| 2018 · 1306 · «⚡ Cotação \| Semi-Automática» | 3202: envia a cotação ao fornecedor por WhatsApp, e-mail ou ambos; sem escolha, volta para «Lista» | **3092 (WhatsApp) e 3214 (e-mail) apagados** — o envio não acontece | não | — | ROBOS-2018.md:43-62 |
| 2018 · 1306 · «✅ Fornecedor \| Selecionado» | 3210: move o original e as cópias dos outros fornecedores para o funil Histórico 1726 | não / não | não | — | ROBOS-2018.md:66-76 |
| 2018 · 1322 ▶ Cot \| Gravação · «▶ Realizar Cotação» | 3216: busca fornecedores de gravação pela técnica e por SKU, título "COT \| GRAVA \| COMERCIAL" | **3234 apagado**; 2 chamadas n8n prod `<mascarado>` | não | — | ROBOS-2018.md:115-122 |
| 2018 · 1322 · «⚡ Levantamento \| Fornecedores» | 3218: cria um cartão por fornecedor via n8n | n8n prod `<mascarado>` | não | — | ROBOS-2018.md:127-132 |
| 2018 · 1322 · «✳ Lista \| Transmissão» | 3220: produto, título e contato do fornecedor | não / não | não | — | ROBOS-2018.md:137-142 |
| 2018 · 1322 · «⚡ Cotação \| Semi-Automática» | 3224: envia pedido de preço de personalização por WhatsApp/e-mail | **3106 (WhatsApp) e 3214 (e-mail) apagados** | não | — | ROBOS-2018.md:147-166 |
| 2018 · 1322 · «✅ Fornecedor \| Selecionado» | 3230: move original e cópias para o Histórico 1728 | não / não | não | — | ROBOS-2018.md:170-180 |

Sem robô: Item \| Orçamento (2284, mockup pendente → aprovado/reprovado) (ROBOS-2284.md:6); Cotação \| Gravação \| Comercial (2034) (ROBOS-2034.md:6); 2018 funis Bonés, Camisetas, Eletrônicos, Importados e Históricos (ROBOS-2018.md:79-104, 183-194).

### P08

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Orçamento (7) · «✨ Solicitação \| Layout» | 522 (só na 1ª vez): avisa Heloisa Santos (Coord. Arte-Criação) pelo chat, cria o cartão em Artes \| Criação (1114) funil 52 «⏱ Aguardando \| Fila \| Criação», cria grupo de chat do orçamento, grava data/hora da solicitação | **2026 apagado** (por produto) | não | CONFIRMADA | ROBOS-7.md:23-35; VAL:29 |
| Artes \| Criação (1114) · 52 Coordenação · «▶ Fila \| Criação \| Layouts» | 754: se o "Design Responsável" é do departamento Arte-Criação, cria o cartão do designer no funil 56 (prioridade ALTA → «⚠ Prioridades»; senão → «▶ Fila»); se não é do departamento, comenta, avisa e devolve para «⏱ Aguardando» | **2026 apagado** | não | CONFIRMADA com nuance: só devolve por falta de designer de Artes; briefing não é checado | ROBOS-1114.md:17-40; VAL:30 |
| 1114 · 52 · «⚠ Prioridades \| Criação \| Layout» | 764: mesma lógica do 754 | **2026 apagado** | não | CONFIRMADA | ROBOS-1114.md:44-67 |

### P09

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Artes \| Criação (1114) · 56 Designer · «⚡ Aprovação \| Coordenador» | 1734: grava data/hora do envio, atualiza o cartão da coordenação para «Aprovação \| Coordenador» e copia o mockup | não / não | não | CONFIRMADA | ROBOS-1114.md:96-104 |
| 1114 · 52 Coordenação · «⚠ Correção \| Layout» | 756: manda o motivo da correção ao cartão do designer (1ª vez); depois só comenta | não / não | não | CONFIRMADA | ROBOS-1114.md:71-78 |
| 1114 · 52 · «✅ Aprovado \| Coordenador» | 1786: atualiza o cartão do designer e move a coordenação para «✳ Layout \| Enviado \| Vendedor» | **2406 apagado** (devolveria o layout ao Orçamento) | não | CONFIRMADA; o retorno ao orçamento depende do 2406, que não existe | ROBOS-1114.md:82-85; VAL:30 |
| Orçamento (7) · «⚡ Revisão \| Layout» | 498: avisa o vendedor que Artes enviou o layout | não / não | não | — | ROBOS-7.md:39-41 |
| Orçamento (7) · «⚠ Correção \| Layout» | 1716: devolve o cartão de Artes para «Correção \| Layout» com o motivo | não / não | **Sim**: «Notificação 16» (aviso ao vendedor) | — | ROBOS-7.md:45-51; RES:36 |

**Nenhum robô de Artes cria a tarefa "Revisão de Layout"** (VAL:31). Sem robô: 1114 funis 1376 Histórico e 1698 Pendências (ROBOS-1114.md:107-118).

### P10

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Orçamento (7) · «⚡ Revisão PDF \| Orçamento» | 1506: lembra o vendedor de revisar o orçamento antes de mandar | não / não | não | — | ROBOS-7.md:55-56 |

### P11

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Orçamento (7) · «✅ Enviar \| Orçamento \| Arte \| Cliente» | 1714: conforme o campo "Enviar Proposta", manda proposta + layout por WhatsApp (aplicativo Whatcrm, linha 44, aplicativo instalado), e-mail ou ambos, comenta e move para «✳ Negociação \| Valores \| Prazos»; sem escolha, volta para «Revisão PDF» | não / não | não | CONFIRMADA | ROBOS-7.md:60-84; VAL:29; RES:33 |

### P12

Sem robô na tela. Follow Up \| Orçamentos (1954): 4 funis, nenhum robô (ROBOS-1954.md:6). O BizProc 4852 "Prazo e Cobrança" (prazos 4/24/48 h) é **manual** ("Executar automaticamente = Não") e **nenhum robô nem outro BizProc o chama** (VAL:14, VAL:61; RES:30). Correção: o follow-up não tem nenhuma automação disparada no Bitrix hoje.

### P13

Sem robô próprio. A aprovação é a etapa «✅ Orçamento Aprovado \| Sucesso!!!» do Orçamento, cujo robô 490 está em P14.

### P14

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Orçamento (7) · «✅ Orçamento Aprovado \| Sucesso!!!» | 490: comemora com o vendedor no chat e **cria o Negócio no funil 30, etapa «⚡ Validar Dados \| Emitir Pedido»** com frete, prazo, proposta e repetição | **2496, 2510 e 2720 apagados** (copiariam os produtos para o Negócio) | não | CONFIRMADA quanto à criação; os produtos não são copiados pelo robô | ROBOS-7.md:88-97; VAL:29 |

### P15

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Negócio (2) · 30 ✅ Emissão \| Pedido · «⚠ Análise Cadastral \| 1ª Venda» | 1688 (só 1ª vez): cria cartão em Análise \| Cadastro (2006) funil 1270 «⚠ Solicitação», responsável Larissa Silva (Analista Financeiro), com vendedor e data/hora | **3186 apagado** (por produto) | não | CONFIRMADA | ROBOS-2.md:57-67; VAL:32 |

### P16

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Análise \| Cadastro (2006) · 1270 Clientes · «✅ Crédito Aprovado» | 2204: grava data/hora do resultado e mandaria o resultado ao Negócio | **3188 apagado** — o Negócio não recebe o resultado | não | CONFIRMADA (3188 não existe) | ROBOS-2006.md:17-19; VAL:33 |
| 2006 · 1270 · «⛔ Crédito Reprovado» | 2206: idem para reprovação | **3190 apagado** | não | CONFIRMADA | ROBOS-2006.md:23-25; VAL:33 |

Sem robô: 2006 funis 1718 (Fornecedores) e 1720 (Transportadoras). Os BizProc de crédito "(Claude)" 4596/4598 são manuais e nenhum robô os chama (VAL:13).

### P17

Sem robô na tela. Das 5 etapas do Negócio funil 30, só «Análise Cadastral \| 1ª Venda» e «Desagrupar \| Ítens» têm robô (ROBOS-2.md:55-101); «Validar Dados \| Emitir Pedido» não tem.

### P18

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Negócio (2) · 30 · «⚠ Desagrupar \| Ítens» (ganho) | 736: cria NF \| Faturamento (1474) funil 452 (responsável Clarkson Gabriel, Assistente Administrativo; emissor Bling "JOAO BATISTA"). Dentro do bloco «TIPO DE ENTREGA»: filial → cria Negócio Distribuído (2274); normal → cria um Item \| Negócio (2054) por produto e o Planejamento \| Log (1452, responsável Andressa Galvão, Coord. Logística) | **4388, 4352, 1814, 2936 e 2266 apagados** | **Sim**: o bloco «TIPO DE ENTREGA» inteiro (que contém a criação de 2274, 2054 e 1452) e os posts «FEED VENDEDOR»/«FEED DIRETOR» | V-06 dizia "736 cria NF 1474, 2274, 2054 e 1452". **Achado desta extração**: a criação de 2274/2054/1452 está dentro de um bloco marcado como desligado; se o Bitrix pula o bloco inteiro, hoje só a NF 1474 é criada — NÃO VERIFICADO em execução real | ROBOS-2.md:69-101; VAL:32; RES:36 |
| Negócio Distribuído (2274) · 1744 Separação \| Filial · «Separar \| Filial \| PA» | 4356 (só matriz): cria um cartão por filial no funil 1744 «Filial \| PA» | **4352 apagado** | não | — | ROBOS-2274.md:17-35 |
| 2274 · 1744 · «Filial \| PA» | 4358: título "NEGOCIO \| filial \| negócio-Fn" | não / não | não | — | ROBOS-2274.md:39-40 |
| 2274 · 1744 · «Pedido \| Separado \| Filial \| PA» | 4362: cria Cotações \| Log (1218) «Material Liberado» (responsável Gabryelly Eduarda, Executivo de Vendas; frete CIF). Dentro do bloco «TIPO DE EMPRESA»: matriz → cria Itens 2054; filial → avisa o n8n e cria Planejamento 1452 | **3104, 1814, 2936, 2266 apagados**; n8n prod `<mascarado>` (pedidos separados por filial) | **Sim**: o bloco «TIPO DE EMPRESA» inteiro | V-50 diz "3 etapas com robô na 2274" — confirmado; a parte de itens/planejamento está no bloco desligado (mesma ressalva do 736) | ROBOS-2274.md:44-70; VAL:86; RES:36 |

Sem robô: Item \| Negócio (2054) funil 1722 Visão 360º (ROBOS-2054.md:53-57).

### P19

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Planejamentos \| Log (1452) · 424 Planejamento \| Transporte · «Solicitações \| Planejamento» | 2268: busca transportadoras para remetente/destinatário e marca o cartão como "PRINCIPAL" | **4380 apagado**; n8n prod `<mascarado>` | não | CONFIRMADA | ROBOS-1452.md:17-22; VAL:40 |
| 1452 · 424 · «Levantamento \| Transportadoras» | 4376: cria um cartão por transportadora | **2266 apagado** | não | CONFIRMADA | ROBOS-1452.md:26-43 |
| 1452 · 424 · «Lista \| Transmissão \| Transportadoras» | 2270: título "PPLOG \| negócio \| transportadora" e contato | não / não | não | V-14 diz "2270 sem ação": tem 2 ações internas (título e contato), nenhuma externa | ROBOS-1452.md:47-52; VAL:40 |
| 1452 · 424 · «Cotação \| Automática» | 2272: pede cotação automática de frete | n8n **URL de teste** `<mascarado>` | não | CONFIRMADA (só URL de teste) | ROBOS-1452.md:56-59; VAL:40 |
| 1452 · 424 · «Cotação \| Semi-Automática» | 2274: manda pedido de cotação à transportadora por WhatsApp | n8n prod `<mascarado>` | não | — | ROBOS-1452.md:63-72 |
| 1452 · 424 · «Pré-Selecionada» (sucesso) | 2284: **sincroniza a data-limite de despacho do negócio**; move cópias e original para o Histórico 1746 | webhook 2 prod `<mascarado>` | não | Único robô que trata a data-limite de despacho | ROBOS-1452.md:76-88 |
| Contas a Receber (1674) · 718 Realizar Programação · «Preparar» | 1256: envia título, valor, empresa, contato, produtos e negócio ao n8n conforme a empresa emissora (Brasil Marcas ou Promo Brindes) e move para «Aprovação» | 2 chamadas n8n **URL de teste** `<mascarado>` | não | Estava na lista das 17 URLs de teste | ROBOS-1674.md:17-25; VAL:51 |

Atenção: o modelo **2284** (Pré-Selecionada) não tem relação com a SPA 2284 (Item \| Orçamento). Sem robô: 1452 funis 1208, 1746, 1748; 1674 funis 1244, 1418, 1420.

### P20

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Item \| Negócio (2054) · 1372 · «Enviar Pedido \| Compras» (sucesso) | 1810 (só 1ª vez), em paralelo: cria a O.S. em Fechamento \| O.S (1118) funil 54 (responsável Matheus Santos, Coord. Arte-Final) **e** os cartões de compra em Solicitação \| Revenda (2212) conforme o "Grupo de Produção": pronta-entrega liso → funil 1580 (produto) + funil 1594 (cotação de gravação); fabricado liso → 1592; fabricado personalizado → 1590. Responsável "Compras01"; observadora Danila Silva (Diretora Financeiro). Avisa o vendedor | **2244, 2242, 2938, 2940, 3158, 3260 apagados** | não | CONFIRMADA com nuance: até 4 cartões na 2212 (um por grupo). Fabricado liso/personalizado também abre O.S. e compra **ao mesmo tempo** (o robô não espera a O.S. fechar) | ROBOS-2054.md:17-54; VAL:34 |
| Fechamento \| O.S (1118) · 54 · «▶ Solicitações \| Fechamento» | 3078: avisa o coordenador de fechamento que o pedido avançou | não / não | não | CONFIRMADA | ROBOS-1118.md:15-18; VAL:35 |
| 1118 · 54 · «✅ Fechamento \| Finalizado» | 1458: copia o layout (JPG) para a Ordem de Compra (2216) do item | não / não | não | CONFIRMADA | ROBOS-1118.md:20-23; VAL:35 |

Sem robô: Ordem \| Serviço (1444), 3 funis (Fabricação, Fluxo O.S., Gravação) (ROBOS-1444.md:6); 1118 funis 1268, 1462; Cotação \| Compras (1998) funil 1460 Planejamento \| Fechamento \| O.S (ROBOS-1998.md:82-86).

### P21

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Solicitação \| Revenda (2212) · 1580 Cot \| Pronta Entrega \| Liso · «▶ Solicitações \| Compras» | 2458: chama o comprador no chat com os dados do pedido | não / não | não | CONFIRMADA | ROBOS-2212.md:15-19; VAL:36 |
| 2212 · 1580 · «⚡ Levantamento \| Fornecedores» | 3010: manda produtos ao webhook para criar cartões por fornecedor | webhook 2 prod `<mascarado>` | não | CONFIRMADA | ROBOS-2212.md:21-28 |
| 2212 · 1580 · «✳ Lista \| Transmissão» | 3012: adiciona o produto e marca a cotação como "DESMEMBRADA" | **2942 apagado** | não | CONFIRMADA | ROBOS-2212.md:31-38 |
| 2212 · 1580 · «⚡ Cotação \| Semi-automática» | 2462: envia a cotação ao fornecedor (WhatsApp pelo n8n; e-mail pelo BizProc); sem escolha, volta para «Lista» | **3214 apagado** (e-mail); n8n prod no ramo só-WhatsApp; **URL de teste** no ramo WhatsApp+e-mail | não | CONFIRMADA ("prod e teste") | ROBOS-2212.md:41-60; VAL:36 |
| Cotações \| Fornecedores (2074) · 1432 · «Levantamento \| Fornecedores \| Secundários» | 2034: manda negócio e produto ao webhook | webhook 2 prod `<mascarado>` | **Sim**: «Log de produtos» | — | ROBOS-2074.md:15-20; RES:36 |
| Cotação \| Compras (1998) · 1254 Planejamento \| Compras · «Compras \| Tiragem \| Adicionada» | 1844: **calcula a tiragem +2% arredondada para cima** e grava em "Quantidade Ajustada (+)"; avisa o webhook | webhook 2 prod `<mascarado>` | não | **Achado**: existe um robô de etapa com a regra +2% (na SPA de compras antiga 1998); V-40 só citava os BizProc 4518/4548/4604/4630 | ROBOS-1998.md:15-24; VAL:71 |
| 1998 · 1254 · «Automação \| Separação \| Tipo \| Produto» | 1846: separa por grupo de produção e cria cartões **"Teste Leo – Cotação"** com responsável Leonardo (TI, terceirizado) | não / não | não | **Achado**: robô de teste ainda ligado, cria cartões de teste | ROBOS-1998.md:26-38 |
| 1998 · 1256 Cotação \| Pronta Entrega \| Liso · «Fluxo \| Cotação \| Fornecedores» | 2016: notifica Abner Pereira (Coord. Tecnologia e Processos) com texto copiado de Artes ("Vamos arrasar nesses layouts!") | não / não | não | — | ROBOS-1998.md:47-51 |

Ver também P20 (1810 cria os cartões da 2212). Sem robô: 2212 funis 1590 (Fabricado Personalizado), 1592 (Fabricado Liso), 1632 Homologação \| Fornecedor, 1588/1666/1730 (ROBOS-2212.md:81-182); 2074 funis 1442, 1466, 1468; 1998 funis 1258, 1260, 1450, 1458. **Os caminhos fabricado liso e fabricado personalizado não têm nenhum robô depois da solicitação.**

### P22

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Solicitação \| Revenda (2212) · 1580 · «✅ Fornecedor \| Selecionado» | 2468: move cópias e original para o Histórico 1588 e **cria a Ordem de Compra (2216)** funil 1596 «✅ Ordem \| Compra» (observadora Danila Silva, Diretora Financeiro) | **3008 apagado** (copiaria os produtos) | não | CONFIRMADA | ROBOS-2212.md:62-78; VAL:36 |
| Ordem \| Compra (2216) · 1596 Compras \| Pronta Entrega \| Liso · «✅ Ordem \| Compra» | 3060: copia do cadastro do fornecedor tipo/chave PIX, favorecido e "PIX validado" | **3162 e 4340 apagados** | **Sim**: mensagem direta ao comprador | — | ROBOS-2216.md:15-22; RES:36 |
| 2216 · 1596 · «⚡ Pedido \| Automático» | 3062: faz o pedido automático na XBZ ou na SPOT pelo n8n (SPOT com endereço do cliente ou do fornecedor) e marca pagamento "100% antecipado à vista" | 3 chamadas n8n prod `<mascarado>` | não | CONFIRMADA | ROBOS-2216.md:24-41; VAL:37 |
| 2216 · 1596 · «⚡ Pedido \| Semi-automático» | 3064: manda o pedido ao fornecedor (WhatsApp pelo n8n com valor e chave PIX; e-mail pelo BizProc); sem escolha, volta | **3214 apagado** (e-mail); n8n prod `<mascarado>` | não | — | ROBOS-2216.md:43-67 |
| 2216 · 1596 · «⛔ Solicitar \| Cancelamento \| Pedido» | 3076: cancela o pedido XBZ (produção) ou SPOT (**URL de teste**) e volta para «Ordem \| Compra» | n8n prod (XBZ) e **URL de teste** (SPOT) `<mascarado>` | não | CONFIRMADA | ROBOS-2216.md:108-118; VAL:37 |

Sem robô: 2216 funis 1598 (Fabricado Personalizado), 1600 (Fabricado Liso), 1604, 1668, 1738 (ROBOS-2216.md:121-153); compras antigas Gestão \| Compras (1186) e Acompanhamentos \| Compras (1440) (ROBOS-1186.md:6; ROBOS-1440.md:6; RES:171).

### P23

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Ordem \| Compra (2216) · 1596 · «⏱ Pedido Realizado \| Ag. Pagamento» | 3066 (só 1ª vez): cria a solicitação de pagamento em Contas a Pagar \| Diário (1136) funil 104 — prioridade ALTA → «⚠ Solicitação \| Pag \| Urgente», senão «⚡ Solicitação \| Pag \| Diário»; responsável Larissa Silva (Analista Financeiro), forma PIX; avisa Clarkson Gabriel (Assistente Administrativo) e Larissa; se já pedido, comenta e avisa | não / não | não | CONFIRMADA | ROBOS-2216.md:69-84; VAL:37 |
| Contas a Pagar \| Diário (1136) · 104 Contas \| Pagar \| PIX · «⚠ Solicitação \| Pag \| Urgente» | 1270: pagamento a fornecedor **acima de R$ 3.000** → aprovação de **Abner Pereira (Coord. Tecnologia e Processos)**, botões "Pagamento Autorizado/Recusado", aviso no chat; até 3.000 marca aprovado direto | não / não | **Sim**: laço de lembrete a cada 10 min | CONFIRMADA na tela, mas **desatualizada**: o teto de R$ 3.000 foi revogado pela **DD-43**; a alçada vigente é até R$ 5.000 analista financeiro e acima disso coordenadora financeira, sem teto. O Bitrix ainda usa 3.000 e aprovador de TI | ROBOS-1136.md:15-40; VAL:39, VAL:67; RES:34 |
| 1136 · 104 · «⚡ Solicitação \| Pag \| Diário» | 1272: igual ao 1270 | não / não | **Sim**: laço de lembrete | igual ao 1270 (DD-43) | ROBOS-1136.md:42-67 |
| 1136 · 104 · «⚠ Automação \| Validar \| PIX» | 2028: se aprovado, manda validar a chave PIX; se não, volta à etapa anterior com o comentário "Aguardando Aprovação da Diretoria" | webhook 2 prod `<mascarado>` (validar PIX); **não chama o 4764** | não | CORRIGIDA: o anexo dizia "2028 → BizProc 4764"; o 4764/4766 é manual e nenhum robô o chama | ROBOS-1136.md:69-80; VAL:39, VAL:68 |
| 1136 · 104 · «✅ Pagamento \| Autorizados» | 1274: comenta e avisa Abner Pereira "Pagamento Liberado" | não / não | não | — | ROBOS-1136.md:82-86 |
| 1136 · 104 · «⚡ Pagamento \| Automático» | 1276: mandaria pagar o PIX automaticamente | n8n **URL de teste** `<mascarado>` | não | CONFIRMADA (URL de teste) | ROBOS-1136.md:88-91; VAL:39 |
| 1136 · 104 · «✅ Pagamento \| Realizado» | 1280: move a Ordem de Compra (2216) para «✅ Pagamento Realizado» com o comprovante e avisa o solicitante | não / não | não | CORRIGIDA: o 1280 é da 1136, **não** da 2216 | ROBOS-1136.md:93-104; VAL:11, VAL:37 |
| 1136 · 104 · «▶ Enviar \| Comprovante \| Pag» | 1746: envia o comprovante ao fornecedor (WhatsApp pelo n8n / e-mail pelo BizProc); vale de colaborador → avisa o colaborador | **3214 apagado**; n8n prod `<mascarado>` (2 chamadas) | não | CONFIRMADA: duplica o envio feito pelo 3096 | ROBOS-1136.md:106-122; VAL:52 |
| 1136 · 912 Contas \| Pagar \| Boletos · «Pagamento \| Automático» | Robô simples "Webhook de saída": manda boleto (valor, código, arquivo, favorecido, CNPJ, banco, vencimento) para pagamento | webhook 2 prod `<mascarado>` | não | — | ROBOS-1136.md:125-135; VAL:39 |
| Ordem \| Compra (2216) · 1596 · «⚡ Enviar Pagamento \| Fornecedor» | 3096: envia o comprovante ao fornecedor (WhatsApp/e-mail) | **3214 apagado**; n8n prod `<mascarado>` (2 chamadas) | não | CONFIRMADA (envio duplicado com o 1746) | ROBOS-2216.md:86-98; VAL:52 |

Sem robô: 1136 funis 1220, 1366, 1700; Contas a Pagar \| Futuro (1878); Gestão \| Contas \| Pagar (1946); PIX e Transferências (1242); Auditoria \| Entradas (1428 — funis Auditoria \| Boletos e Auditoria \| Pix e Transferências, que são auditoria financeira, não expedição) (ROBOS-1878.md:6; ROBOS-1946.md:6; ROBOS-1242.md:6; ROBOS-1428.md:6-20).

### P24

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Ordem \| Compra (2216) · 1596 · «✨ Pagamento Validado \| Fornecedor» | 3074: cria Acompanhamento \| Pedidos (2226) funil 1606 «⚡ Status Pedido \| Fornecedor» (criado por Engel Oliveira, Analista de Compras; responsável Amanda Lima, Coord. Compras) | **3098 apagado** | não | CONFIRMADA | ROBOS-2216.md:100-106; VAL:37 |
| Acompanhamento \| Pedidos (2226) · 1606 Pronta Entrega \| Liso · «⚡ Status Pedido \| Fornecedor» | 2440: avisa o responsável "rastreio iniciado" e define o transporte: XBZ → "Interno São Paulo (Lalamove)" e entrega na Promo; SPOT com local de coleta → Lalamove, senão "Externo" | não / não | não | CONFIRMADA; a regra SPOT → Lalamove não estava na auditoria | ROBOS-2226.md:15-28; VAL:38 |

Sem robô: 2226 funis 1608 (Fabricado Personalizado) e 1610 (Fabricado Liso), que têm a etapa «Aprovação \| Peça Piloto» **sem robô** (a regra da primeira peça aprovada antes do lote, DD-39, não tem automação no Bitrix); Acompanhamentos \| Compras (1440) (ROBOS-2226.md:67-78; ROBOS-1440.md:6).

### P25

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Acompanhamento \| Pedidos (2226) · 1606 · «✅ Liberado para Coleta» | 2448: se XBZ, pula direto para «✅ Solicitação \| Transporte» | não / não | não | CONFIRMADA | ROBOS-2226.md:30-36 |
| 2226 · 1606 · «✅ Solicitação \| Transporte» | 2454: interno → cria Lalamove (1690) funil 730 (responsável Amanda Lima) e avisa "coleta autorizada"; externo SPOT → cria Acompanhamentos \| Log (1230) funil 194 (responsável Andressa Galvão); externo outros → cria Cotações \| Log (1218) funil 188 | **2126, 3144, 4346, 3104, 3102 apagados** | não | CONFIRMADA | ROBOS-2226.md:38-64; VAL:38 |

### P26

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Cotações \| Log (1218) · 188 · «Material Liberado \| Transporte/Cotação» | 1094: só no ramo "LOG \| CLIENTES" (o ramo fornecedores está vazio): pré-seleciona transportadora, busca transportadoras para o endereço, copia frete e endereço do Negócio; simples remessa → valor da NF = valor ÷ 4 | 3 chamadas (n8n prod e webhook 2 prod) `<mascarado>` | não | — | ROBOS-1218.md:15-40 |
| 1218 · 188 · «Levantamento \| Transportadoras» | 1788: cria um cartão por transportadora (único ou filial) | **3104 apagado** | não | CONFIRMADA | ROBOS-1218.md:42-69; VAL:41 |
| 1218 · 188 · «Lista / Transmissão \| Transportadoras» | 1098: título e contato da transportadora; Braspress, Rodonaves, FedEx, Total, Jamef e Melhor Envio vão direto para «Cotação \| Automática» | não / não | não | CONFIRMADA | ROBOS-1218.md:71-104 |
| 1218 · 188 · «Cotação \| Automática» | 1100: pede a cotação automática à transportadora | n8n prod `<mascarado>` | não | CONFIRMADA | ROBOS-1218.md:106-118 |
| 1218 · 188 · «Cotação \| Semi-Automática» | 1102: mandaria a cotação por WhatsApp à transportadora | n8n prod `<mascarado>` (4 chamadas) — **não rodam** | **Sim**: o bloco «Mensagem de Whatsapp» inteiro | CONFIRMADA (desligado) | ROBOS-1218.md:120-144; VAL:41; RES:36 |
| 1218 · 188 · «Transporte Selecionado» (sucesso) | 1110: move cópias para o Histórico 1652. **Cliente**: cria Acompanhamentos \| Log (1230), a NF (simples remessa → 1470 com valor ÷ 4; faturamento → 1474, responsável Larissa Silva) e, se a coleta é Lalamove, cria Lalamove (1690). **Fornecedor**: cria Coletas \| Log (1222) funil 190 | **3144, 4384, 4388, 3118 apagados** | não | CONFIRMADA | ROBOS-1218.md:146-188; VAL:41 |

A mesma SPA 1218 serve o frete de saída (P35, ramo "LOG \| CLIENTES"). Ver também P24 (2440 define o modal interno/externo). Sem robô: 1218 funis 1652 e 1672.

### P27

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Coletas \| Log (1222) · 190 Coleta \| Transportadoras · «Solicitação Coleta» | 3120: mandaria à transportadora o fechamento do frete com a NF | **3106 apagado** (2 chamadas) — a mensagem não sai | não | CONFIRMADA (ampliada) | ROBOS-1222.md:15-20; VAL:42 |
| 1222 · 190 · «Material Recebido \| Transportadora / Cliente» (sucesso) | 1018: cria Acompanhamentos \| Log (1230) e Expedição \| Entradas (1502) funil 474 (responsável Gabriel Junão Souza, Coord. Expedição-Entrada) | **3144 e 3148 apagados** | não | CONFIRMADA | ROBOS-1222.md:22-33; VAL:42 |
| Lalamove (1690) · 730 Automático · «Agrupar \| Pedidos» | 4336: agrupa pedidos da mesma coleta | n8n prod `<mascarado>` | não | — | ROBOS-1690.md:15-18 |
| 1690 · 730 · «Pedido \| Lalamove» | 1304: revisa endereço e contato de coleta e de entrega | não / não | não | — | ROBOS-1690.md:20-45 |
| 1690 · 730 · «Cotação» | 1306: pede a cotação; espera 5 min; avisa que a cotação expirou e volta para «Pedido» | n8n prod `<mascarado>` | não | "Processo travado desde 11/03" (V-19) | ROBOS-1690.md:47-55; VAL:45 |
| 1690 · 730 · «Fazer Pedido» | 1308: faz o pedido da corrida | webhook 2 prod `<mascarado>` | não | — | ROBOS-1690.md:57-63 |
| 1690 · 730 · «Acrescentar \| Taxa Urgência» | 1636: acrescenta taxa de prioridade | webhook 2 prod `<mascarado>` | não | — | ROBOS-1690.md:65-69 |
| 1690 · 730 · «Motorista a Caminho \| Coleta» | 1322: se for entrega a cliente, grava motorista, celular e placa na Expedição \| Saídas (1506) | não / não | não | — | ROBOS-1690.md:71-78 |
| 1690 · 730 · «Trocar Motorista» | 1426: pede troca de motorista | webhook 2 prod `<mascarado>` | não | — | ROBOS-1690.md:80-84 |
| 1690 · 730 · «Cancelar Pedido» | 1328: cancela a corrida | webhook 2 prod `<mascarado>` | não | — | ROBOS-1690.md:86-90 |
| 1690 · 730 · «Pedido Coletado» | 1324: entrega na Promo → cria Expedição \| Entradas (1502) e avisa a expedição; coleta na Promo → cria Expedição \| Saídas (1506) | **3148 e 3150 apagados** | não | — | ROBOS-1690.md:92-105 |
| 1690 · 730 · «Pedido \| Entregue» | 1326: espera 24 h e move para «Concluídos» | não / não | não | — | ROBOS-1690.md:107-111 |
| 1690 · 730 · «Pedidos \| Declinados» | 1330: espera 24 h e move para «Cancelados» | não / não | não | — | ROBOS-1690.md:113-117 |
| 1690 · 876 Agendamentos · «Validação \| Dados» | 1654: valida empresas de coleta e entrega | webhook 2 prod `<mascarado>` | não | — | ROBOS-1690.md:126-129 |
| 1690 · 876 · «Cotação» | 1656: cotação com expiração de 5 min (igual ao 1306) | webhook 2 prod `<mascarado>` | não | — | ROBOS-1690.md:131-139 |
| 1690 · 876 · «Solicitar \| Agendamento da Corrida» | 1590: agenda a corrida | webhook 2 prod `<mascarado>` | não | — | ROBOS-1690.md:141-147 |
| 1690 · 876 · «Trocar \| Motorista» | 1660: troca de motorista | webhook 2 prod `<mascarado>` | não | — | ROBOS-1690.md:149-153 |
| 1690 · 876 · «Cancelar \| Pedido» | 1662: cancela | webhook 2 prod `<mascarado>` | não | — | ROBOS-1690.md:155-159 |

Lalamove: **16 etapas com robô** (11 no funil 730 + 5 no 876), não 11 (VAL:45). Sem robô: 1690 funis 878 Histórico e 1406 Lalamove \| Manual; 1222 funis 1654 (Motorista Terceirizado), 1658, 1674; Validação \| Transporte (1810), 2 funis (ROBOS-1810.md:6).

### P28

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Expedição \| Entradas (1502) · 474 Recebimento · «⚠ Remessa Recebida \| Conferência» | 1530: com volumes recebidos grava data/hora; sem volumes, volta para «Material Trânsito \| Diário» | não / não | não | CONFIRMADA (ampliada) | ROBOS-1502.md:15-22; VAL:46 |
| 1502 · 474 · «⚡ Enviado \| Estoque / Triagem» | 1534: abre a **revisão "Confirmar o Recebimento"** para o responsável do estoque, marca a confirmação, avisa pelo chat (remetente Gabriel Junão Souza) e move para sucesso | não / não | não | CONFIRMADA | ROBOS-1502.md:24-40; VAL:46 |
| 1502 · 474 · «✅ Material Entregue \| Estoque / Triagem» | 1538: cria o cartão em Recebimento \| Estoque (2178) funil 1516 «✅ Remessa \| Entrada» | não / não | não | CONFIRMADA (ampliada) | ROBOS-1502.md:42-45; VAL:46 |
| Recebimento \| Estoque (2178) · 1516 · «❎ Separação \| Pedidos» | 3056: cria um cartão por Ordem de Compra (lida na 2216) em «⚠ Pedidos \| Desagrupados» e manda o original para o Histórico 1706 | **3178 apagado** | não | CONFIRMADA (ampliada) | ROBOS-2178.md:15-24; VAL:48 |
| Estoque \| Entrada (1478) · 734 Entrada \| Classificação · «Recebimento \| Mercadoria» | 2132: marca "desmembrado = Não" | não / não | não | — | ROBOS-1478.md:49-52 |
| 1478 · 734 · «Desmembrar \| Pedidos» | 2208: lê os pedidos na **Gestão \| Compras antiga (1186)** e cria um cartão por pedido | **2210 apagado** | **Sim**: o webhook de saída | Esta parte ainda aponta para a compra antiga (1186) | ROBOS-1478.md:54-64; RES:36 |
| 1478 · 734 · «Conferência \| Produtos \| Recebidos» | 2134: marca "desmembrado = Sim" | não / não | não | — | ROBOS-1478.md:66-69 |

Sem robô: 1502 funis 1474, 1702; 2178 funis 1706, 1708.

### P29

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Recebimento \| Estoque (2178) · 1516 · «☑ Enviado \| Triagem» | 2376: cria o cartão de triagem (urgente/diária → funil 1568; agendada → funil 1566) para o responsável da triagem; sem classificação, comenta, avisa e volta para «⚡ Conferência \| Pedido» | **3178 apagado** | não | CONFIRMADA (ampliada) | ROBOS-2178.md:26-48; VAL:48 |
| 2178 · 1568 ⚡ Triagem \| Itens · «⚠ Desagrupar \| Ítens» | 3278: aprovadas → cria Armazenagem \| Estoque (2186) funil 1530 (responsável Thais Oliveira, Coord. Triagem); troca → funil 1566; devolução → funil 1572; conserto (mancha, amassado, arranhado, rachadura, rasgado) → funil 1570 «⌚ Conserto \| Programado», até 4 motivos | **4322 e 3178 apagados** | não | CONFIRMADA (ampliada) | ROBOS-2178.md:64-120; VAL:48 |
| Estoque \| Entrada (1478) · 462 Entrada \| Revenda \| Liso · «Triagem» | 2154: **cria a tarefa "Executar Triagem – {título}"** para o responsável da triagem e move para «Peças \| Aprovadas» | não / não | não | É o **único robô de todo o CRM que cria tarefa** | ROBOS-1478.md:29-33; VAL:31, VAL:66; RES:34 |

Sem robô: Triagem (1482), 4 funis; Conserto \| Interno (1744); 1478 funis 456, 460, 464, 1192 (ROBOS-1482.md:6; ROBOS-1744.md:6).

### P30

Sem robô próprio. Armazenagem \| Estoque (2186), 8 funis, sem robô; REQ \| Materiais \| Estoque/Triagem (1686), 4 funis, sem robô (ROBOS-2186.md:6; ROBOS-1686.md:6). O cartão da armazenagem é criado pelo 3278 (P29).

### P31

Modelos dos funis "Planejamento" de cada técnica: nas etapas «⏱ Material \| Agendado» e «⚡ Gravação Urgente», se o material ainda não foi agendado, criam o cartão no funil do Studio/máquina escolhido no campo "STUDIO" (o mesmo campo «STUDIO \| SILK \| TÊXTIL», com valores PRT-xx, é reaproveitado em todas as técnicas), copiam os produtos por BizProc e gravam o ID do cartão do Studio. 2 modelos por técnica = 20.

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Silk \| Têxtil (1296) · 268 Planejamento · Agendado / Urgente | 3300 / 3302: distribui para 9 Studios (criado por Deive Silva, Coord. Gravação) | **3310 apagado** (por Studio e produto) | **Sim** (3300): busca de data/hora de agendamento na **URL de teste** | V-25 contava esta URL de teste entre as 17: está **desligada**, não roda | ROBOS-1296.md:15-80; RES:36; VAL:51 |
| Silk \| Vinílico/UV \| Plano (1300) · 270 · Agendado / Urgente | 3468 / 3470: distribui para 5 Studios | **3484 apagado** | não | — | ROBOS-1300.md:15-55 |
| Silk \| Vinílico/UV \| Rotativo (1304) · 1110 · Agendado / Urgente | 3614 / 3616: distribui para 5 Studios | **3606 apagado** | **Sim** (3614): URL de teste de agendamento | URL de teste desligada | ROBOS-1304.md:175-216; RES:36 |
| Fiber \| Laser (1284) · 1112 · Agendado / Urgente | 3752 / 3756: distribui para 4 Studios | **3766 apagado** | não | — | ROBOS-1284.md:143-177 |
| Laser \| CO2 (1288) · 1344 · Agendado / Urgente | 3838 / 3840: distribui para 2 Studios | **3854 apagado** | não | — | ROBOS-1288.md:79-101 |
| Laser \| UV (1292) · 1346 · Agendado / Urgente | 3910 / 3912: 1 Studio | **3942 apagado** | não | — | ROBOS-1292.md:47-64 |
| Tampografia (1308) · 1126 · Agendado / Urgente | 3952 / 3954: distribui para 4 Studios | **3968 apagado** | não | — | ROBOS-1308.md:143-177 |
| Hot Stamping (1312) · 276 · Agendado / Urgente | 4042 / 4044: 1 Studio | **4058 apagado** | não | — | ROBOS-1312.md:15-45 |
| Prensa Térmica (1970) · 1132 · Agendado / Urgente | 4086 / 4088: distribui para 11 Studios | **4102 apagado** | **Sim** (os dois): URL de teste de agendamento | URL de teste desligada | ROBOS-1970.md:15-94; RES:36 |
| Silk \| Decalque (2050) · 1356 · Agendado / Urgente | 3706 / 3708: 1 Studio | **3722 apagado** | **Sim** (3706): URL de teste de agendamento | URL de teste desligada | ROBOS-2050.md:15-33; RES:36 |

Sem robô: Ficha Técnica \| Gravação (1958), 18 funis; Gravação \| Telas \| Clichês (1702); planejamentos de Corte de Mídia (1974), Sublimação Caneca (1978), Decalque Forno (1988), Aplicação de Mídia (1992) (ROBOS-1958.md:6; ROBOS-1702.md:6; ROBOS-1974.md:6; ROBOS-1978.md:6; ROBOS-1988.md:6; ROBOS-1992.md:6).

### P32

Modelos dos funis "Studio" (máquina/operador) de cada técnica. Em cada Studio: «⏱ Material \| Agendado» = mostra "Pausado até {agendamento}", espera até a data do agendamento e move para «✳ Gravação Diária»; «⚠ Aprovação \| Peça Piloto» = se há foto da peça piloto, move o cartão de planejamento para «Aprovação \| Peça Piloto», cria grupo de chat (vendedor, Compras01, Deive Silva — Coord. Gravação, Matheus Santos — Coord. Arte-Final, responsável da gravação) e avisa o n8n; sem foto, comenta, avisa e volta para «✅ Em Gravação». Nenhum chama BizProc. 86 modelos.

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Silk \| Têxtil (1296) · Studios ST01–ST09 (9 funis) | 18 modelos (agendado + peça piloto), ex. 3336/3344 | não / n8n prod `<mascarado>` (aprovação de peça piloto) | não | — | ROBOS-1296.md:141-427 |
| Silk \| Vinílico/UV \| Plano (1300) · SVP01–SVP05 | 10 modelos, ex. 3490/3500 | não / n8n prod `<mascarado>` | não | — | ROBOS-1300.md:92-249 |
| Silk \| Vinílico/UV \| Rotativo (1304) · SVR01–SVR05 | 10 modelos, ex. 3582/3588 | não / n8n prod `<mascarado>` | não | — | ROBOS-1304.md:9-168 |
| Fiber \| Laser (1284) · FB01–FB04 | 8 modelos, ex. 1664/3778 | não / n8n prod `<mascarado>` | não | — | ROBOS-1284.md:9-136 |
| Laser \| CO2 (1288) · LC01–LC02 | 4 modelos, ex. 3860/3870 | não / n8n prod `<mascarado>` | não | — | ROBOS-1288.md:9-72 |
| Laser \| UV (1292) · LUV01 | 2 modelos (3926/3934) | não / n8n prod `<mascarado>` | não | — | ROBOS-1292.md:9-40 |
| Tampografia (1308) · TP01–TP04 | 8 modelos, ex. 3974/3982 | não / n8n prod `<mascarado>` | não | — | ROBOS-1308.md:9-136 |
| Hot Stamping (1312) · HS01 · «⏱ Material \| Agendado» e «✨ Material Finalizado» | 4064 (agendado) e 4074 (peça piloto) | não / n8n prod `<mascarado>` | não | **Achado (defeito)**: o 4074 move o cartão de **Tampografia (1308)**, não o de Hot Stamping — cópia de modelo sem ajuste | ROBOS-1312.md:52-75 |
| Prensa Térmica (1970) · PRT-01–PRT-11 | 22 modelos, ex. 4108/4116 | não / n8n prod `<mascarado>` | não | — | ROBOS-1970.md:168-517 |
| Silk \| Decalque (2050) · SD01 | 2 modelos (3730/3740) | não / n8n prod `<mascarado>` | não | — | ROBOS-2050.md:47-76 |

Sem robô: DTF \| Têxtil (1698), DTF \| UV (1778), REQ \| Materiais \| Gravação (1756), Gravação (2272) (ROBOS-1698.md:6; ROBOS-1778.md:6; ROBOS-1756.md:6; ROBOS-2272.md:6).

### P32b

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Solicitação \| Revenda (2212) · 1594 Cot \| Gravação · «Levantamento \| Fornecedores» | 3242: manda o produto ao n8n para criar cartões por gravadora | n8n prod `<mascarado>` | não | — | ROBOS-2212.md:108-116 |
| 2212 · 1594 · «Lista \| Transmissão \| Fornecedores» | 3244: produto, título "COT \| fornecedor \| item" e contato | não / não | não | — | ROBOS-2212.md:118-126 |
| 2212 · 1594 · «Cotação \| Semi-automática» | 3246: envia à gravadora técnica, local, nº de cores, tamanho e quantidade (WhatsApp pelo n8n / e-mail pelo BizProc); sem escolha, volta | **3214 apagado**; n8n prod `<mascarado>` (2 chamadas) | não | — | ROBOS-2212.md:128-147 |
| 2212 · 1594 · «✅ Fornecedor \| Selecionado» | 3256: move cópias e original para o Histórico 1730. **Não cria Ordem de Compra** (o 2468 só existe no funil 1580) | não / não | não | — | ROBOS-2212.md:149-161 |

Sem robô: Acompanhamento \| Pedidos (2226) funil 1612 **Gravação \| Externa** e 1614 Gravação \| Interna (ROBOS-2226.md:81-92); Cotação \| Compras (1998) funil 1458 e Cotações \| Fornecedores (2074) funil 1466 "Cotação \| Gravação"; Gestão \| Compras (1186) funil 1464 O.S \| Gravação; Ordem \| Serviço (1444) funil 406. O acompanhamento da gravação externa não tem nenhuma automação.

### P33

Sem robô na tela. Gestão \| Manuseio (1518), 11 funis; Box \| Manuseio (2264), 2 funis (ROBOS-1518.md:6; ROBOS-2264.md:6).

### P34

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Expedição \| Saídas (1506) · 476 Despachar \| Material · «Agrupar \| Ítens \| Pedido» | 3282: "Agrupar" ou "Envio Único" → manda o item ao n8n para consolidar o pedido; se já agrupado, bloqueia e volta | n8n prod `<mascarado>` (2 chamadas) | não | — | ROBOS-1506.md:15-37 |
| 1506 · 476 · «Pedido \| Reagrupado» | 3284: junta os produtos no cartão do negócio e avisa quais produtos ainda faltam | não / não | não | — | ROBOS-1506.md:39-58 |

Sem robô: Box \| Expedição \| Saídas (1510), 6 funis (ROBOS-1510.md:6).

### P35

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Expedição \| Saídas (1506) · 476 · «Seleção Presente \| Comprador» | 1172: se faltam produtos do negócio e não é envio parcial, avisa "mix incompleto" e volta para «Pedido \| Reagrupado»; negócio completo → cria Cotações \| Log (1218) funil 188 (responsável Andressa Galvão) | **3104 apagado** | não | — | ROBOS-1506.md:60-80 |
| 1506 · 1752 Despachar \| Material \| Filial · «Seleção Presente \| Comprador» | 4410: cria Cotações \| Log (1218) para a filial | **3104 apagado** | não | — | ROBOS-1506.md:104-116 |

A cotação do frete de saída roda nos robôs da 1218 (ramo "LOG \| CLIENTES"): ver P26 (1094, 1788, 1098, 1100, 1102, 1110).

### P36

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| NF \| Faturamento (1474) · 452 · «Solicitações \| NF \| Faturamento» | 1148: sem transportadora grava frete "PRÓPRIO"; escolhe a natureza da operação (dentro/fora do estado) pelo emitente (Brasil Marcas = SP; "JOAO BATISTA" = RR) | não / não | não | CORRIGIDA: **não cria boleto** | ROBOS-1474.md:15-35; VAL:47 |
| 1474 · 452 · «Emissão \| Automática» | 1202: emite a NF de venda no Bling (endereço igual ou diferente do faturamento) | n8n **URL de teste** `<mascarado>` nos **dois** ramos | não | CONFIRMADA: a emissão da NF de venda depende de URL de teste | ROBOS-1474.md:37-50; VAL:16, VAL:47 |
| 1474 · 452 · «NF \| Faturamento \| Emitida» | 1206: com transporte, move a Expedição \| Saídas (1506) para «Impressão \| Nota Fiscal \| Etiquetas» com NF e etiqueta e grava a NF no Acompanhamento (1230); depois de 20 h alerta o Diretor do prazo de cancelamento da NF e, após mais uma espera (rotulada "24 HORAS", configurada em 4 h), manda para o Histórico 1736 | não / não | não | Rótulo "PAUSA 24 HORAS" espera 4 h | ROBOS-1474.md:52-70; VAL:47 |
| NF \| Simples Remessa (1470) · 450 · «Solicitações \| NF \| Simples Remessa» | 1238: sem transportadora grava frete "PRÓPRIO" | não / não | não | CORRIGIDA: não cria boleto | ROBOS-1470.md:15-21; VAL:47 |
| 1470 · 450 · «Emissão \| Automática» | 1242: emite a NF de simples remessa no Bling | webhook 2 prod e n8n prod `<mascarado>` (**não** é URL de teste) | **Sim**: bloco «TIPO DE NOTA?» (vazio) | Só a NF de venda (1202) usa URL de teste; a simples remessa usa produção | ROBOS-1470.md:23-39; RES:36 |
| 1470 · 450 · «NF \| Simples Remessa \| Emitida» | 1246: move a 1506 para «Impressão \| Nota Fiscal \| Etiquetas», grava a NF na 1230; espera 24 h e manda para o Histórico 1750 | não / não | não | — | ROBOS-1470.md:41-54 |
| Coletas \| Log (1222) · 202 Programar \| Coletas · «Solicitar \| Emissão \| Nota Fiscal» | 1040: pede a emissão da NF (Brasil Marcas ou Promo Brindes) | n8n **URL de teste** `<mascarado>` (2 chamadas) | não | CONFIRMADA ("1040 NF pela URL de teste") | ROBOS-1222.md:36-51; VAL:42 |

O valor da NF de simples remessa é o valor ÷ 4 (regra no 1094 e no 1110, P26). Sem robô: Gestão \| Notas Fiscais (1790), 6 funis (ROBOS-1790.md:6); 1474 funis 698, 1736; 1470 funil 1750.

### P37

Sem robô próprio. Estoque \| Saída (1486) e Box \| Expedição \| Saídas (1510) sem robô; Expedição \| Saídas (1506) funil 1476 "Coletas \| Expedição" sem robô (ROBOS-1486.md:6; ROBOS-1510.md:6; ROBOS-1506.md:90-94). A 1506 é movida para «Impressão \| Nota Fiscal \| Etiquetas» pelos robôs de NF 1206/1246 (P36) e recebe o motorista Lalamove pelo 1322 (P27).

### P38

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Acompanhamentos \| Log (1230) · 194 · «Material \| Recebido/Coletado \| Transportadora» | 1488: só Rodonaves — laço: consulta o rastreio e espera 2 h | n8n prod `<mascarado>` | não | CONFIRMADA | ROBOS-1230.md:15-23; VAL:43 |
| 1230 · 194 · «Material Trânsito \| Transportadora» | 1490: igual ao 1488 | n8n prod `<mascarado>` | não | CONFIRMADA | ROBOS-1230.md:25-33 |
| 1230 · 194 · «Em Trânsito \| Normal» | 1492: igual, com a NF | n8n prod `<mascarado>` | não | CONFIRMADA | ROBOS-1230.md:35-43 |

Outras transportadoras não têm rastreio automático. Sem robô: 1230 funis 880, 882, 1656, 1676.

### P39

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Acompanhamentos \| Log (1230) · 194 · «Material \| Entregue» | 4436: manda o comprovante de entrega (cliente, negócio, grupo) | n8n **URL de teste** `<mascarado>` | não | CONFIRMADA (URL de teste) | ROBOS-1230.md:45-48; VAL:43, VAL:51 |
| 1230 · 194 · «Entrega \| Finalizada» | 1500: cria Entregas \| Log (1234) funil 212 «Chegou \| Filial Destino» | **3146 apagado** | não | CONFIRMADA | ROBOS-1230.md:50-56; VAL:43 |
| Entregas \| Log (1234) · 212 Seleção \| Entrega · «Entrega \| Transportadora» | 1030: só muda o cartão para o funil 214 | não / não | não | CORRIGIDA: **muda de funil, não copia** | ROBOS-1234.md:15-18; VAL:44 |
| 1234 · 216 Motorista Terceirizado · «Validar \| Motorista» | Robô simples: copia o cartão para o funil 218 «Validação \| Motorista» | não / não | não | CONFIRMADA | ROBOS-1234.md:34-38; VAL:44 |
| 1234 · 218 Validação \| Motorista · «Motorista \| Aprovado» | Robô simples: copia o cartão de volta para o 216 «Criar \| Autorização \| Retira» | não / não | não | CONFIRMADA | ROBOS-1234.md:47-51 |

Sem robô: 1234 funil 214 Entrega \| Transportadora e 1694, 1696.

### P40

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Boleto Bancário (1238) · 236 Emissão Boleto · «Emissão \| Automática» | 1196: emite o boleto (empresa, valor, razão social, banco, nº de parcelas, prazo, 1º vencimento) | webhook 2 prod `<mascarado>` | não | CONFIRMADA ("1196 chama o n8n"); nenhum robô de NF cria o boleto | ROBOS-1238.md:15-18; VAL:47 |

Sem robô: 1238 funis 1452 Status \| Pagamento \| Boleto, 1454 Cadência \| Cobrança, 1456; Contas a Receber (1674) funis 1244, 1418, 1420; Conciliação \| Bancária (1432) (ROBOS-1238.md:21-39; ROBOS-1432.md:6). A NF de venda está em P36 e a programação de recebíveis (1256) em P19. **A cobrança de boleto vencido não tem automação.**

### P41

Sem robô na tela. Pagamentos \| Log (1226), 2 funis; Auditoria \| Saídas (1140), 11 funis, inclui Auditoria \| Fretes, Lalamove e Melhor Envio (ROBOS-1226.md:6; ROBOS-1140.md:6-20).

### P42

Sem robô na tela. Negócio funil 0 "✨ Pós Venda", 5 etapas, sem robô (ROBOS-2.md:44-48).

### P43

| Entidade/SPA (id) · funil · etapa | Robô / modelo de etapa (o que faz) | Chama BizProc apagado? / webhook n8n (URL de teste?) | Item desligado? | Correção sobre o que se dizia antes | Fonte |
|---|---|---|---|---|---|
| Recebimento \| Estoque (2178) · 1570 ♻ Conserto \| Interno · «❌ Peças \| Sem Conserto» | Robô simples: copia o cartão para o funil 1566 «Solicitações \| Troca» | não / não | não | CONFIRMADA ("cópia 1570 → 1566") | ROBOS-2178.md:123-133; VAL:48 |
| 2178 · 1572 ❌ Devolução \| Itens · «Solicitações \| Devolução» | 4312: lê o valor unitário na Ordem de Compra e cria **Créditos \| Fornecedores (1752)** «Crédito Disponível» (responsável Larissa Silva; observadora Danila Silva) | **4310 apagado** | não | CONFIRMADA (ampliada) | ROBOS-2178.md:136-149; VAL:48 |

Os cartões de troca, devolução e conserto nascem no 3278 (P29). Sem robô: Compras \| Estoque/Triagem (1404) e Trocas \| Devoluções (1494), funis XBZ e Geral; 2178 funil 1566 Trocas (ROBOS-1404.md:6; ROBOS-1494.md:6; ROBOS-2178.md:51-55).

### P44

Sem robô na tela. Remuneração \| Variável (1412), 1 funil; Auditoria \| Saídas (1140) funil 232 Auditoria \| Remuneração Variável (ROBOS-1412.md:6; ROBOS-1140.md:6).

### P45

Sem robô na tela. Nenhuma entidade lida tem automação de recompra ou rodízio.

## Correções gerais

| # | O que se dizia antes | O que a tela de 06/12 mostra | Fonte |
|---|---|---|---|
| 1 | "Os robôs de etapa não saem pela API" (a API devolvia vazio); só 1272, 1534, Lead e 1306 confirmados ao vivo | Todos os robôs lidos ao vivo pela tela (JSON do painel e página do Criador, sem salvar): 458 funis na lista, 457 lidos, 3227 etapas, **246 etapas com automação** (230 modelos + 16 etapas com robô simples) em 107 funis; 350 funis sem nada | VAL:10, VAL:53, VAL:82; RES:3, RES:9-21 |
| 2 | "459 telas de automação vazias" | São 458 funis; o vazio é só o bloco de gatilhos | VAL:60 |
| 3 | "0 gatilhos" | CONFIRMADA: gatilhos vazios em todos os 457 funis | VAL:59; RES:21, RES:32 |
| 4 | Cadeias A–F "robô cria cartão → BizProc preenche" ligadas; só o 3188/3190 do crédito quebrado | **54 BizProc chamados por robô estão apagados** (181 chamadas em 61 modelos). O cartão seguinte nasce, mas sem produtos/campos copiados. Toda a cadeia do pedido está quebrada no 2º passo | VAL:12, VAL:64; RES:29, RES:173-230 |
| 5 | 81 BizProc manuais "chamados por robô ou n8n" | **Nenhum robô chama um BizProc "(Claude)"**. Dos 73 manuais, só 6 são chamados por outro BizProc. 4548 (+2%), 4544, 4550, 4596/4598 (crédito), 4530 (mockup), 4758 (ranking), 4764/4766 (PIX) e 4852 só rodam por pessoa ou n8n (n8n: NÃO VERIFICADO) | VAL:13, VAL:62, VAL:64; RES:30 |
| 6 | 4852 "Prazo e Cobrança" (follow-up 4/24/48 h) | Manual, desligado do disparo automático e **nenhum robô o chama** | VAL:14, VAL:61; RES:30 |
| 7 | "Webhooks de saída: 21 chamadas em 20 BizProc" | Mais **118 chamadas dentro dos robôs**: 80 n8n prod, 21 webhook 2, **17 URL de teste** | VAL:16, VAL:65; RES:31 |
| 8 | 17 URLs de teste | **Achado desta extração**: 5 das 17 já estão desligadas (busca de agendamento Silk em 3300, 3614, 4086, 4088, 3706). **Ativas: 12 chamadas em 9 modelos** — 2462 (cotação fornecedor, ramo WhatsApp+e-mail), 3076 (cancelar SPOT), 1276 (PIX automático), 1040 (NF da coleta, 2×), 4436 (comprovante de entrega), 2272 (cotação planejamento log), 1202 (NF de venda Bling, 2×), 1256 (contas a receber, 2×), 1476 (Gestão \| Acessos, fora da jornada) | RES:36; ROBOS-1296.md:18; ROBOS-1304.md:178; ROBOS-1970.md:18, 94; ROBOS-2050.md:18; ROBOS-2212.md:57; ROBOS-2216.md:116; ROBOS-1136.md:91; ROBOS-1222.md:48, 51; ROBOS-1230.md:48; ROBOS-1452.md:59; ROBOS-1474.md:46, 49; ROBOS-1674.md:21, 24; ROBOS-1266.md:18 |
| 9 | RH 1550 e Inteligência 1316/1320/1324 → n8n | 6 robôs de **aplicativo removido** (1316, 1320 ×2, 1324, 1550, 1806): não rodam. Os 6 robôs Whatcrm do 1714 usam aplicativo instalado | VAL:17, VAL:50; RES:33 |
| 10 | "Os robôs de Artes criam a tarefa Revisão de Layout" | **Só 1 robô cria tarefa no CRM**: 2154 na Estoque \| Entrada (1478), "Executar Triagem". Pendências para pessoa: aprovações 1270/1272 e revisão 1534. As 19 tarefas abertas de 11/2025 vieram de um robô que não existe mais | VAL:31, VAL:66; RES:34 |
| 11 | Pagamento acima de R$ 3.000 passa por aprovação (R-17) | A tela confirma o robô (1270/1272: valor > 3.000 → Abner Pereira, Coord. Tecnologia e Processos). **Mas a regra vigente é a DD-43**: o teto de R$ 3.000 foi revogado; até R$ 5.000 aprova a analista financeira e acima disso a coordenadora financeira, sem teto. O Bitrix está desatualizado (limite e aprovador) e o 2028 ainda fala em "Aprovação da Diretoria" | VAL:39, VAL:67; ROBOS-1136.md:22-26, 79 |
| 12 | "2028 → BizProc 4764" (validação PIX) | O 2028 chama o webhook de validar PIX só depois da aprovação; 4764/4766 é manual e nenhum robô o chama | VAL:39, VAL:68 |
| 13 | Robô 1280 da Ordem de Compra 2216 | O 1280 é da Contas a Pagar 1136 (etapa «Pagamento Realizado», atualiza a 2216) | VAL:11, VAL:37 |
| 14 | "1148/1238 (NF) criam o boleto" | Não criam: gravam frete "PRÓPRIO"; o boleto é o 1196, na SPA 1238 | VAL:47 |
| 15 | "1030 copia a SPA" | Só muda o cartão para o funil 214 | VAL:44 |
| 16 | Lalamove com 11 robôs | 16 etapas com robô (11 no funil 730 + 5 no 876) | VAL:45 |
| 17 | Robôs de compra "encadeiam o pedido" nos quatro caminhos | **Achado desta extração**: na compra 2.0 só o caminho **pronta-entrega liso** tem robô (2212 funil 1580/1594, 2216 funil 1596, 2226 funil 1606). Fabricado liso, fabricado personalizado e gravação externa/interna não têm nenhum robô depois da solicitação | ROBOS-2212.md:88-99; ROBOS-2216.md:121-132; ROBOS-2226.md:67-92; RES:171 |
| 18 | 17 itens desligados (lista) | **Achado desta extração**: dois deles são blocos condicionais que contêm criações de cartão — «TIPO DE ENTREGA» no 736 (Itens 2054, Planejamento 1452, Negócio Distribuído 2274) e «TIPO DE EMPRESA» no 4362. Se o Bitrix pula o bloco inteiro, o ganho do negócio hoje só cria a NF 1474 — NÃO VERIFICADO em execução (conferir num negócio ganho recente se nasceram Itens 2054) | ROBOS-2.md:76-101; ROBOS-2274.md:49-70; RES:36 |
| 19 | Tiragem +2% só nos BizProc 4518/4548/4604/4630 | **Achado**: o robô 1844 da Cotação \| Compras (1998, SPA de compra antiga) também calcula +2% com arredondamento para cima | ROBOS-1998.md:15-22; VAL:71 |
| 20 | — | **Achados de defeito**: Hot Stamping 4074 move cartão da Tampografia (1308); robô de teste 1846 cria cartões "Teste Leo – Cotação"; o 2208 (Desmembrar Pedidos) lê a compra antiga 1186; o 2016 manda texto de Artes na cotação | ROBOS-1312.md:62-67; ROBOS-1998.md:26-38; ROBOS-1478.md:54-58; ROBOS-1998.md:49-51 |
| 21 | Automação de todas as SPAs habilitada | SPA 2280 "Automações \| Execuções": automação desligada ("O componente não suporta esta entidade CRM") | RES:35, RES:234 |
| 22 | Responsáveis fixos: Heloisa Santos, Abner Pereira, Diretor | Também: Deive Silva (Coord. Gravação), Andressa Galvão (Coord. Logística), Matheus Santos (Coord. Arte-Final), Gabriel Junão Souza (Coord. Expedição-Entrada), Thais Oliveira (Coord. Triagem), Amanda Lima (Coord. Compras), Engel Oliveira (Analista de Compras), Danila Silva (Diretora Financeiro, observadora), Larissa Silva (Analista Financeiro) e o chatbot "Alê" | VAL:88 |

## Validação das telas

Itens de `VALIDACAO-TELAS.md` que tocam a jornada. "Resultado" é o da validação; "Passo" é onde entra no manual.

| V | Passo | Afirmação anterior (onde) | Resultado | O que a tela mostra / o que muda no manual | Fonte |
|---|---|---|---|---|---|
| V-01 | P04–P05 | Lead: 7 robôs de aviso | CONFIRMADA | 7 robôs simples em 3 etapas, textos padrão em inglês | VAL:27 |
| V-02 | P04 | "27 processos do modelo 1 = robôs do Lead" | CONFIRMADA | O modelo da etapa «Não designado» é o ID 1 | VAL:28 |
| V-03 | P07–P14 | Orçamento 486, 522, 498, 1716, 1506, 1714, 490; 490 cria negócio no funil 30 | CONFIRMADA | 490 cria o Negócio em «Validar Dados», mas os BizProc 2496/2510/2720 estão apagados | VAL:29 |
| V-04 | P08–P09 | Artes: fila, devolve sem designer ou briefing | CONFIRMADA com nuance | Só devolve se o designer não é de Arte-Criação; 2026 e 2406 apagados | VAL:30 |
| V-05 | P09 | Robôs de Artes criam "Revisão de Layout" | CORRIGIDA | Nenhum robô de Artes cria tarefa; só o 1478 (triagem) | VAL:31 |
| V-06 | P15, P18 | 1688 → 2006; 736 → NF + Itens + Planejamento | CORRIGIDA (ampliada) | 736 também cria 2274; chama 5 BizProc apagados. Ver ressalva do bloco desligado (Correções gerais nº 18) | VAL:32 |
| V-07 | P16 | 2204/2206 chamam 3188/3190, inexistentes | CONFIRMADA | Os dois abrem vazios | VAL:33 |
| V-08 | P20–P21 | 1810 cria O.S. + 2212 + cotação de gravação | CONFIRMADA com nuance | Até 4 cartões na 2212; 6 BizProc apagados | VAL:34 |
| V-09 | P20 | O.S. 3078, 1458 | CONFIRMADA | Aviso ao coordenador; layout JPG para a 2216 | VAL:35 |
| V-10 | P21–P22 | 2212: 2458, 3010, 3012, 2462 (teste), 2468 (→ 2216) | CONFIRMADA | 2462 usa produção e teste; 3008 apagado | VAL:36 |
| V-11 | P22–P23 | 2216 inclui o 1280 | CORRIGIDA | 1280 é da 1136; 3062 = pedido automático XBZ/SPOT; 3076 cancela (SPOT em teste) | VAL:37 |
| V-12 | P24–P25 | 2226: 2440, 2448, 2454 | CONFIRMADA | Regra escondida SPOT com local de coleta → Lalamove | VAL:38 |
| V-13 | P23 | 1136: aprovação > R$ 3.000; 2028 → 4764; 1276 teste | CONFIRMADA / CORRIGIDA | Aprovação existe (Abner Pereira); 2028 não chama 4764. Manual: alçada vigente pela DD-43 (até R$ 5.000 analista financeira, acima coordenadora financeira, sem teto) | VAL:39 |
| V-14 | P19 | 1452: 2268, 4376/2270, 2272 (teste), 2274, 2284 | CONFIRMADA | "2270 sem ação" — na leitura do modelo há 2 ações internas (título/contato) | VAL:40; ROBOS-1452.md:47-52 |
| V-15 | P26, P35 | 1218: 1094…1110; 1110 cria 1230 + NF + Lalamove ou Coleta | CONFIRMADA | 3144, 4384, 4388, 3118 apagados; 1102 desligado | VAL:41 |
| V-16 | P27, P36 | 1222: 1018 (→ 1230 + 1502) | CONFIRMADA (ampliada) | Mais 1040 (NF em URL de teste) e 3120 (3106 apagado) | VAL:42 |
| V-17 | P38–P39 | 1230: rastreio Rodonaves 2 h; 4436 teste; 1500 → 1234 | CONFIRMADA | Laço só para Rodonaves | VAL:43 |
| V-18 | P39 | 1234: 1034/1036/1030 copiam | CORRIGIDA (parcial) | 1030 só muda de funil | VAL:44 |
| V-19 | P27 | Lalamove 11 robôs | CORRIGIDA | 16 etapas; 1306 é o processo travado desde 11/03 | VAL:45 |
| V-20 | P28 | 1502 tem robô 1534 | CONFIRMADA (ampliada) | Também 1530 e 1538 (cria 2178) | VAL:46 |
| V-21 | P36, P40 | NF 1148/1238 → boleto; boleto 1196 | CORRIGIDA | NF não cria boleto; emissão 1202/1242; 1202 em URL de teste | VAL:47 |
| V-22 | P28–P29, P43 | Recebimento 2178: cópia 1570 → 1566 | CONFIRMADA (ampliada) | Mais 3056, 2376, 3278, 4312 com BizProc apagados (3178, 4322, 4310) | VAL:48 |
| V-24 | P01 | Inteligência 1316/1320/1324 → n8n | CORRIGIDA | Aplicativo removido; robôs não rodam | VAL:50 |
| V-25 | várias | 4 robôs em URL de teste | CONFIRMADA (ampliada) | 17 chamadas em 13 modelos (5 delas desligadas — Correções gerais nº 8) | VAL:51 |
| V-26 | P23 | 1746 + 3096 mandam o comprovante duas vezes | CONFIRMADA | Cada um chama o envio 2 vezes no próprio modelo | VAL:52 |
| V-27 | todos | Robôs só na tela de 27/11 | CORRIGIDA | Todos lidos ao vivo em 06/12 | VAL:53 |
| V-28 | todos | 0 gatilhos | CONFIRMADA | Gatilhos vazios em 457 telas | VAL:59 |
| V-30 | P12 | 4852 manual, nada o dispara | CONFIRMADA | "Executar automaticamente = Não"; nenhum robô o chama | VAL:61 |
| V-31 | todos | 81 manuais chamados por robô ou n8n | CORRIGIDA | Nenhum robô chama "(Claude)"; 6 chamados por outro BizProc (4838, 4840, 4616, 4508, 4482, 4538) | VAL:62 |
| V-32 | todos | Disparo dos 170 modelos | CONFIRMADA | 157/157 iguais à API | VAL:63 |
| V-33 | P08, P09, P15, P20 | "Todos os robôs-chave encadeiam o pedido" | CORRIGIDA | Só rodam sozinhos os "(Claude)" de criar/alterar: 4518 (+2% na O.S., P20), 4776 (mockup por item, P09), 4810 (SLA de layout, P08), 4536 (dados da empresa, P15) | VAL:64 |
| V-34 | várias | 21 webhooks | CORRIGIDA (ampliada) | +118 nos robôs | VAL:65 |
| V-35 | P23, P28, P29 | Nenhum modelo cria tarefa | CONFIRMADA (com acréscimo) | 1 tarefa (1478), 2 aprovações (1270/1272), 1 revisão (1534) | VAL:66 |
| V-36 | P23 | R-17 > R$ 3.000 | CONFIRMADA na tela | Aprovador Abner Pereira. Manual: regra vigente DD-43 | VAL:67 |
| V-37 | P23 | R-13 validação PIX | CONFIRMADA com nuance | 2028 → webhook de validação após aprovação; 4764/4766 manual | VAL:68 |
| V-38 | P09 | R-04 mockup por item (4776) | CONFIRMADA | Roda ao criar e ao alterar | VAL:69 |
| V-39 | P08 | R-05 fila de criação parada (4810) | CONFIRMADA (disparo) | Roda ao criar na 1114; prazo NÃO CONFERÍVEL pela tela | VAL:70 |
| V-40 | P20–P21 | R-01 tiragem +2% | CORRIGIDA (disparo) | 4518 e 4630 ao alterar; 4548 e 4604 manuais e nenhum robô chama. Ver também o robô 1844 (Correções gerais nº 19) | VAL:71 |
| V-41 | várias | R-02…R-16 (conteúdo dos BizProc) | NÃO CONFERÍVEL (conteúdo) / CONFIRMADA (disparo) | 4578 (associado a R-07, divergência de volumes, P28) aparece com nome "Nome Card (Claude)": conferir conteúdo | VAL:72 |
| V-42 | — | R-12: 4542 com URL do n8n quebrada | NÃO CONFERÍVEL | Conteúdo de BizProc, não de tela | VAL:73 |
| V-43 | P04 | Leads novos vêm da ligação | CONFIRMADA | Telefonia cria lead em todas as chamadas, entrada e saída | VAL:79 |
| V-44 | P04 | "97% dos leads vêm do WhatsApp do vendedor" | CORRIGIDA | É a telefonia | VAL:80 |
| V-45 | P04 | Canal Whatcrm (linha 44) cria lead | NÃO CONFERÍVEL | Página do canal não aberta | VAL:81 |
| V-47 | P06, P42 | Fatura (31) e Negócio funis 0 e 42 sem automação | CONFIRMADA | Sem robô e sem gatilho | VAL:83 |
| V-48 | P14 | Só 3 funis de Negócio | CONFIRMADA | Funis 0, 30 e 42 | VAL:84 |
| V-49 | P01, P15 | Empresa 4482–4490 manuais; Contato 4738 ao criar | CONFIRMADA | Empresa 6 modelos manuais (inclui 4538 Atualiza CNPJ); Contato: só "Atribuir Contatos ao Responsável" roda ao criar | VAL:85 |
| V-50 | P18 | Negócio Distribuído 2274 vivo | CONFIRMADA (com acréscimo) | 3 etapas com robô; 736 cria cartão nela | VAL:86 |
| V-51 | todos | Gestão de acesso | NOVO | Só 3 papéis no CRM; 20 de 23 seções sem papel; papéis de rascunho | VAL:87 |
| V-52 | vários | Responsáveis fixos de robô | CONFIRMADA (ampliada) | Ver Correções gerais nº 22 | VAL:88 |

Não deu para conferir pela tela (VAL:92-96): se o n8n inicia algum dos 67 BizProc manuais; o conteúdo das regras R-01…R-16 dentro dos BizProc; contagens de uso (cartões, leads, ligações); a SPA 2280 (automação desligada); Drive, grupos e lista de administradores.

## Sem passo

- Contratação (1556): 3 robôs simples que copiam o cartão da fase 1 → 2 → 3 → 4 do RH (ROBOS-1556.md:15-45; VAL:49).
- Recrutamento (1550): 1 robô de aplicativo removido ("Consulta Escavador"), não roda (ROBOS-1550.md:36-40; VAL:50).
- Gestão \| Acessos (1266): modelo 1476 chama o n8n por **URL de teste** (ROBOS-1266.md:15-18; VAL:51).
- Fornecedores (1320): 2 robôs de aplicativo removido (cadastro CNPJá e Agente IA), não rodam (ROBOS-1320.md:19, 39; RES:33).
- Transportadoras (1324): 1 robô de aplicativo removido (cadastro CNPJá), não roda (ROBOS-1324.md:19; RES:33).
- Prospecção \| Fornecedores (1806): 1 robô de aplicativo removido ("Consulta Escavador" de fornecedor), não roda (ROBOS-1806.md:19; RES:33).
- Automações \| Execuções (2280): automação desligada na SPA (RES:35, RES:234).
