# Robôs e gatilhos — Cotação | Compras (entityTypeId 1998)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 7 funis · 2 com robô ou gatilho · 14 robôs/ações · 0 gatilhos.


## Funil 1254 · Planejamento | Compras

Tela: https://promobrindes.bitrix24.com.br/crm/type/1998/automation/1254/

9 etapas · 12 robôs/ações · 0 gatilhos.

### Etapa «Compras | Tiragem | Adicionada» (`DT1998_1254:UC_AMTWUV`)

Modelo **1844** «Modelo de automação (DT1998_1254:UC_AMTWUV)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 6 ações, 0 desligadas. Variáveis: QTDAjustada, SomaAjustada.
- bloco «Calculo de 2% sobre a quantidade do produto»
  - «Configurar Variáveis» — Define variáveis: QTDAjustada==({«QUANTIDADE - PEDIDO»}*0.02)
  - «Configurar Variáveis» — Define variáveis: SomaAjustada==({«QUANTIDADE - PEDIDO»}+{=Variable:QTDAjustada})
  - «Configurar Variáveis» — Define variáveis: SomaAjustada={{=ceil({=Variable:SomaAjustada})}}
  - Altera campos: «QUANTIDADE - AJUSTADA (+)»={=Variable:SomaAjustada}
- Lê linha de produto {«Produtos»}
- Chama webhook https://webhook.atomicabr.com.br/webhook/***?idproduto=***&idnegocio=***

### Etapa «Automação | Separação | Tipo | Produto» (`DT1998_1254:UC_2F50M2`)

Modelo **1846** «Modelo de automação (DT1998_1254:UC_2F50M2)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 6 ações, 0 desligadas.
- **SE** «Condição»
  - ramo «PRONTA ENTREGA-LISO» quando «GRUPO - PRODUÇÃO» = «PRONTA ENTREGA ¦ LISO»
    - Cria item em «Cotação | Compras» (1998); campos: Título=Teste Leo - Cotação; Criado por=Leonardo TI - FREE; Responsável=Leonardo TI - FREE; «Disponível para todos»=Y; Funil=1256; Etapa=«Automação ¦ Separação ¦ Tipo ¦ Produto»
    - Move para a etapa «Pronta Entrega | Liso»
  - ramo «FABRICADO LISO» quando «GRUPO - PRODUÇÃO» = «FABRICADO ¦ LISO»
    - Cria item em «Cotação | Compras» (1998); campos: Título=Teste Leo - Cotação; Criado por=Leonardo TI - FREE; Responsável=Leonardo TI - FREE; «Disponível para todos»=Y; Funil=1260; Etapa=«Automação ¦ Separação ¦ Tipo ¦ Produto»
    - Move para a etapa «Fabricado | Liso»
  - ramo «FABRICADO-PERSONALIZADO» quando «GRUPO - PRODUÇÃO» = «FABRICADO ¦ PERSONALIZADO»
    - Cria item em «Cotação | Compras» (1998); campos: Título=Teste Leo - Cotação; Criado por=Leonardo TI - FREE; Responsável=Leonardo TI - FREE; «Disponível para todos»=Y; Funil=1258; Etapa=«Automação ¦ Separação ¦ Tipo ¦ Produto»
    - Move para a etapa «Fabricado | Personalizado»


## Funil 1256 · Cotação | Pronta Entrega | Liso

Tela: https://promobrindes.bitrix24.com.br/crm/type/1998/automation/1256/

6 etapas · 2 robôs/ações · 0 gatilhos.

### Etapa «Fluxo | Cotação | Fornecedores» (`DT1998_1256:UC_U652DN`)

Modelo **2016** «Modelo de automação (DT1998_1256:UC_U652DN)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- «Obter Dados de CRM» — Lê dados de COMPANY {Empresa}
- «COTAÇÃO - FORNECEDORES» — IMNotifyActivity: MessageSite=Nova solicitação recebida. Orçamento - {=A28555_73451_56307_3009:TITLE} - {ID} Vamos arrasar nesses layouts!; MessageType=2; MessageUserFrom=Alê (Chatbot); MessageUserTo=Abner Pereira (Coordenação - Tecnologia e Processos)


## Funil 1258 · Cotação | Fabricado | Personalizado

Tela: https://promobrindes.bitrix24.com.br/crm/type/1998/automation/1258/

Sem robô e sem gatilho (6 etapas: Cotação | Fabricado | Personalizado → Fluxo | Cotação | Fornecedores → Fornecedor | Selecionado → Pendências → Bem sucedido → Mal sucedido).


## Funil 1260 · Cotação | Fabricado | Liso

Tela: https://promobrindes.bitrix24.com.br/crm/type/1998/automation/1260/

Sem robô e sem gatilho (6 etapas: Cotação | Fabricado | Liso → Fluxo | Cotação | Fornecedores → Fornecedor | Selecionado → Pendências → Bem sucedido → Mal sucedido).


## Funil 1450 · Visão 360º | Cotação

Tela: https://promobrindes.bitrix24.com.br/crm/type/1998/automation/1450/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1458 · Cotação | Gravação

Tela: https://promobrindes.bitrix24.com.br/crm/type/1998/automation/1458/

Sem robô e sem gatilho (6 etapas: Cotação | Gravação → Fluxo | Cotação | Gravação → Fornecedor | Gravação | Selecionado → Pendências → Bem sucedido → Mal sucedido).


## Funil 1460 · Planejamento | Fechamento | O.S

Tela: https://promobrindes.bitrix24.com.br/crm/type/1998/automation/1460/

Sem robô e sem gatilho (12 etapas: Fila | Fechamento | Pedidos | Aprovados → Fila | Fechamento | Diário → Fila | Fechamento | Urgente → Realizando | Fechamento → Correção | Fechamento → Fechamento | Em Aprovação | Compras → Fechamento | Aprovado | Compras → Fechamento | O.S. Finalizado → Arquivo | Enviado | Fornecedor | Grav → Pendências → Bem sucedido → Mal sucedido).
