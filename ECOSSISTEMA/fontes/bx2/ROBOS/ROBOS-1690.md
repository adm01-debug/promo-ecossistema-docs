# Robôs e gatilhos — Lalamove (entityTypeId 1690)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 4 funis · 2 com robô ou gatilho · 55 robôs/ações · 0 gatilhos.


## Funil 730 · ✅ Lalamove | Automático

Tela: https://promobrindes.bitrix24.com.br/crm/type/1690/automation/730/

18 etapas · 40 robôs/ações · 0 gatilhos.

### Etapa «Agrupar | Pedidos» (`DT1690_730:UC_3P1NZT`)

Modelo **4336** «AGRUPAR | PEDIDOS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- Chama webhook https://n8n.atomicabr.com.br/webhook/Agrupar-Pedidos-Lalamove?type=***&IDCard=***&QuantidadeVolumes=***&Coleta=***&IDEMPRESACOLETA=***&Entrega=***&IDEMPRESAENTREGA=***&OrdemCompra=***&NumeroPedido=***

### Etapa «Pedido | Lalamove» (`DT1690_730:NEW`)

Modelo **1304** «PEDIDO | LALAMOVE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 11 ações, 0 desligadas.
- em paralelo «CPLETA ¦ ENTREGA»
  - bloco «LOCAL DE COLETA»
    - «1 - EMPRESA ENDEREÇO COLETA» — Lê dados de COMPANY {«LOCAL ¦ COLETA»}
    - «1 - Obter Dados Local Coleta» — Lê item em «Empresa» (4) onde ID = {«LOCAL ¦ COLETA»}; campos: Contato
    - Para cada item de A31633_68588_73217_48859 CONTACT_ID «1 - Iterador»
      - «1 - OBTER DADOS DO CONTATO» — Lê dados de CONTACT {=A95941_68110_62382_91605:Value}
      - **SE** «Condição»
        - ramo «0» quando A95941_68110_62382_91605.Key = 0
          - **SE** «CLIENTE OU FORNECEDOR»
            - ramo «CLIENTE» quando A26768_72928_56046_57471.UF_CRM_1755645317212 !empty 
              - Altera campos: «ENDEREÇO | COLETA | REVISADO»={=A26768_72928_56046_57471:UF_CRM_1755645677446}, {=A26768_72928_56046_57471:UF_CRM_1755645349558} - {=A26768_72928_56046_57471:UF_CRM_1755645337311}, {=A26768_72928_56046_57471:UF_CRM_1755645317212}; «CONTATO | COLETA | REVISADO»={=A84009_15508_58383_14436:NAME}; «TEL…
            - ramo «FORNECEDOR» quando sempre (senão)
              - Altera campos: «ENDEREÇO | COLETA | REVISADO»={=A26768_72928_56046_57471:UF_CRM_1759106485891}, ⏎ {=A26768_72928_56046_57471:UF_CRM_1759106280178} -  ⏎ {=A26768_72928_56046_57471:UF_CRM_1759106226042}, ⏎ {=A26768_72928_56046_57471:UF_CRM_1759106140647}; «CONTATO | COLETA | REVISADO»={=A84009_15508_58383_14436:NAME…
        - ramo «OUTROS» quando sempre (senão)
  - bloco «LOCAL DE ENTREGA»
    - «2 - EMPRESA ENDEREÇO ENTREGA» — Lê dados de COMPANY {«LOCAL ¦ ENTREGA»}
    - «2 - Obter dados Local Entrega» — Lê item em «Empresa» (4) onde ID = {«LOCAL ¦ ENTREGA»}; campos: Contato
    - Para cada item de A8753_75334_55879_53303 CONTACT_ID «2 - Iterador»
      - «2 - OBTER DADOS DO CONTATO» — Lê dados de CONTACT {=A46906_44960_25268_25971:Value}
      - **SE** «Condição»
        - ramo «0» quando A46906_44960_25268_25971.Key = 0
          - Altera campos: «CONTATO | ENTREGA | REVISADO»={=A70664_64837_63279_91546:NAME}; «TELEFONE | CONTATO | ENTREGA | REVISADO»={=A70664_64837_63279_91546:PHONE}; «ENDEREÇO | ENTREGA | REVISADO»={=A78683_78833_40265_21220:UF_CRM_1755645677446}, {=A78683_78833_40265_21220:UF_CRM_1755645349558} - {=A78683_78833_40265_2122…
        - ramo «OUTROS» quando sempre (senão)

### Etapa «Cotação» (`DT1690_730:PREPARATION`)

Modelo **1306** «Modelo de automação (DT1690_730:PREPARATION)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 6 ações, 0 desligadas.
- «Obter dados Coleta» — Lê dados de COMPANY {UF_CRM_276_1758817733}
- «Obter Dados Entrega» — Lê dados de COMPANY {«LOCAL ¦ ENTREGA»}
- Chama webhook https://n8n.atomicabr.com.br/webhook/***?endereçoColeta=***&endereçoEntrega=***&categories=***&handlingInstructions=***&serviceType=***&weight=***&productName=***&quantity=***&idSPA=***&DataDaColeta=***&tempoDeEspera=***&valorTaxaEspera=***&instruçõesEntrega=***&instruçõesColeta=***&TaxaCarga=***
- «Pausar Execução» — Espera 5 m
- Comentário na linha do tempo: «ID Da cotação expirado, gere uma nova cotação  ⏎  ⏎ O tempo maximo do ID da cotação é de 5 minutos»
- Move para a etapa «Pedido | Lalamove»

### Etapa «Fazer Pedido» (`DT1690_730:CLIENT`)

Modelo **1308** «Modelo de automação (DT1690_730:CLIENT)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 4 ações, 0 desligadas.
- «Obter Dados de Coleta» — Lê dados de COMPANY {«LOCAL ¦ COLETA»}
- «Obter Dados de Entrega» — Lê dados de COMPANY {«LOCAL ¦ ENTREGA»}
- Altera campos: «Fluxo ja rodou | Criar Pedido»=Y
- Chama webhook https://webhook.atomicabr.com.br/webhook/***?idQuotation=***&nomeRemetente=***&celularRemetente=***&celularRecebedor=***&nomeRecebedor=***&nomeParceiro=***&stopIDRemetente=***&stopIDDestinatario=***&idSPA=***&DataColeta=***&nomeContatoResponsavelColeta=***&celulaResponsavelColeta=***&priorityFee=***&instrucoesColeta=***&instrucoesEntrega=***

### Etapa «Acrescentar | Taxa Urgência» (`DT1690_730:UC_2DKJTC`)

Modelo **1636** «ACRESCENTAR | TAXA URGÊNCIA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- Altera campos: «Fluxo ja rodou | Taxa de Urgencia»=Y
- Chama webhook https://webhook.atomicabr.com.br/webhook/***?idCard=***&orderID=***&priorityFee=***

### Etapa «Motorista a Caminho | Coleta» (`DT1690_730:UC_JLLPP9`)

Modelo **1322** «MOTORISTA A CAMINHO | COLETA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- **SE** «TIPO LOG»
  - ramo «CLIENTE» quando «#TIPOLOG» = «LOG ¦ CLIENTES»
    - «SPA EXP SAIDA» — Atualiza item em «Expedição | Saídas» (1506) onde ID = {«#AUTOMAÇÃO ¦ IDCARD EXPSAIDA»}; campos: «NOME | MOTORISTA»={«NOME ¦ MOTORISTA»}; «CELULAR | MOTORISTA»={«CELULAR ¦ MOTORISTA»}; «NÚMERO PLACA | MOTORISTA»={«NÚMERO PLACA ¦ MOTORISTA»}; «FOTO | MOTORISTA»={«FOTO ¦ MOTORISTA»}; «TIPO | VEÍCULO»={«TIPO ¦ VEÍCULO»}
  - ramo «FORNECEDOR» quando «#TIPOLOG» = «LOG ¦ FORNECEDOR»
  - ramo «A ramificação de condições é complexa» quando sempre (senão)

### Etapa «Trocar Motorista» (`DT1690_730:UC_LI5HM7`)

Modelo **1426** «TROCAR MOTORISTA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- Altera campos: «Fluxo ja rodou | Trocar Motorista»=Y
- Chama webhook https://webhook.atomicabr.com.br/webhook/***?idCard=***&OrderID=***&DriverID=***&reason=***

### Etapa «Cancelar Pedido» (`DT1690_730:UC_9DTNB1`)

Modelo **1328** «CANCELAR PEDIDO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- Altera campos: «Fluxo ja rodou | Cancelar Pedido»=Y
- Chama webhook https://webhook.atomicabr.com.br/webhook/***?idCard=***&orderID=***

### Etapa «Pedido Coletado» (`DT1690_730:UC_ZD81JM`)

Modelo **1324** «PEDIDO COLETADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «Local Entrega e Coleta = Promo Brindes Oficial»
  - ramo «Sim» quando «LOCAL | ENTREGA» = 107114
    - «EXPEDIÇÃO ENTRADA» — Cria item em «Expedição | Entradas» (1502); campos: Criado por={Responsável}; Responsável=Gabriel Junão Souza (Coordenação - Expedição - Entrada); «Disponível para todos»=Y; Funil=474; Etapa=«⚡ Material Trânsito ¦ Diário»; «QDE. VOLUMES | CAMINHO»={UF_CRM_276_1759404646070}; «MOTORISTA | LALAMOVE»={«NOME ¦ MOTORISTA»}; «NÚMERO PLACA | MOTORISTA | LAL…
    - Para cada item de Document PRODUCT_IDS «PRODUTOS EXPEDIÇÃO ENTRADA»
      - «OBTER PRODUTOS EXPEDIÇÃO ENTRADA» — Lê linha de produto {=A89014_56476_58849_25439:Value}
      - Inicia o BizProc 3148 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A85920_96186_67325_82895:ItemId}; parâmetros: IDProduto={=A82677_25706_61077_20515:RowProductId}; QtaProduto={=A82677_25706_61077_20515:RowQuantity}; PrecoProduto={=A82677_25706_61077_20515:RowPriceAccount}
    - Inicia o BizProc 3150 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A85920_96186_67325_82895:ItemId}; parâmetros: 
    - Mensagem no chat de Alê (Chatbot) para {Responsável}: «🚚 MOTORISTA A CAMINHO! – Pedidos: {«ORDEM ¦ COMPRA»} ⏎  ⏎ Atenção time da Expedição! O material já foi coletado e o motorista está em rota para a base. 💨 ⏎  ⏎ 📍 Origem (Coleta): {«LOCAL ¦ COLETA»} ⏎ ⏳ Data e Hora da Coleta: {=System:NowLocal} ⏎ 📦 Car…»
  - ramo «LOCAL DA COLETA» quando «LOCAL | COLETA» = CO_107114
    - «CRIAR SPA EXPEDICAO» — Cria item em «Expedição | Saídas» (1506); campos: Título={ID} - LALAMOVE COLETA  - {«LOCAL ¦ ENTREGA»}; Criado por={Responsável}; Responsável={Responsável}; «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=1476; Etapa=«Expedição ¦ Diária»; UF_CRM_196_1758054400={UF_CRM_276_1759404646070}; «TRANSPORTADORA»={«LOCAL ¦ ENTREGA»}; …
  - ramo «Não» quando sempre (senão)

### Etapa «Pedido | Entregue» (`DT1690_730:UC_RBHODK`)

Modelo **1326** «Modelo de automação (DT1690_730:UC_RBHODK)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- «Pausar Execução» — Espera 24 h
- Move para a etapa «Concluídos»

### Etapa «Pedidos | Declinados» (`DT1690_730:UC_33EC5W`)

Modelo **1330** «Modelo de automação (DT1690_730:UC_33EC5W)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- «Pausar Execução» — Espera 24 h
- Move para a etapa «Cancelados»


## Funil 876 · ⚡ Agendamentos | Lalamove

Tela: https://promobrindes.bitrix24.com.br/crm/type/1690/automation/876/

11 etapas · 15 robôs/ações · 0 gatilhos.

### Etapa «Validação | Dados» (`DT1690_876:UC_M9UA30`)

Modelo **1654** «Modelo de automação (DT1690_876:UC_M9UA30)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- Chama webhook https://webhook.atomicabr.com.br/webhook/***?idEmpresaColeta=***&idEmpresaEntrega=***&idCard=***

### Etapa «Cotação» (`DT1690_876:UC_ZYDUJG`)

Modelo **1656** «Modelo de automação (DT1690_876:UC_ZYDUJG)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 6 ações, 0 desligadas.
- «Obter dados Coleta» — Lê dados de COMPANY {UF_CRM_276_1758817733}
- «Obter Dados Entrega» — Lê dados de COMPANY {«LOCAL ¦ ENTREGA»}
- Chama webhook https://webhook.atomicabr.com.br/webhook/***?endereçoColeta=***&endereçoEntrega=***&categories=***&handlingInstructions=***&serviceType=***&weight=***&productName=***&quantity=***&idSPA=***&DataDaColeta=***&tempoDeEspera=***&valorTaxaEspera=***&instruçõesEntrega=***&instruçõesColeta=***&TaxaCarga=***&DataDaColeta=***
- «Pausar Execução» — Espera 5 m
- Comentário na linha do tempo: «ID Da cotação expirado, gere uma nova cotação  ⏎  ⏎ O tempo maximo do ID da cotação é de 5 minutos»
- Move para a etapa «Pedido | Lalamove»

### Etapa «Solicitar | Agendamento da Corrida» (`DT1690_876:PREPARATION`)

Modelo **1590** «Modelo de automação (DT1690_876:PREPARATION)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 4 ações, 0 desligadas.
- «Obter Dados de Coleta» — Lê dados de COMPANY {UF_CRM_276_1758817733}
- «Obter Dados de Entrega» — Lê dados de COMPANY {«LOCAL ¦ ENTREGA»}
- Altera campos: «Fluxo ja rodou | Criar Pedido»=Y
- Chama webhook https://webhook.atomicabr.com.br/webhook/***?idQuotation=***&nomeRemetente=***&celularRemetente=***&celularRecebedor=***&nomeRecebedor=***&nomeParceiro=***&stopIDRemetente=***&stopIDDestinatario=***&idSPA=***&DataColeta=***&nomeContatoResponsavelColeta=***&celulaResponsavelColeta=***&priorityFee=***&instrucoesColeta=***&instrucoesEntrega=***&DataDaColeta=***

### Etapa «Trocar | Motorista» (`DT1690_876:UC_GBYA6Y`)

Modelo **1660** «Modelo de automação (DT1690_876:UC_GBYA6Y)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- Altera campos: «Fluxo ja rodou | Trocar Motorista»=Y
- Chama webhook https://webhook.atomicabr.com.br/webhook/***?idCard=***&OrderID=***&DriverID=***&reason=***

### Etapa «Cancelar | Pedido» (`DT1690_876:UC_RJF8IA`)

Modelo **1662** «Modelo de automação (DT1690_876:UC_RJF8IA)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- Altera campos: «Fluxo ja rodou | Cancelar Pedido»=Y
- Chama webhook https://webhook.atomicabr.com.br/webhook/***?idCard=***&orderID=***


## Funil 878 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/1690/automation/878/

Sem robô e sem gatilho (4 etapas: Concluídos → Cancelados → Bem sucedido → Mal sucedido).


## Funil 1406 · ▶ Lalamove | Manual

Tela: https://promobrindes.bitrix24.com.br/crm/type/1690/automation/1406/

Sem robô e sem gatilho (8 etapas: Solicitação | Lalamove | Manual → Coleta | Solicitada | Aplicativo → Motorista | Aceitou | Corrida → Coleta | Realizada → Material | Entregue | Destinatário → Pendências → Bem sucedido → Mal sucedido).
