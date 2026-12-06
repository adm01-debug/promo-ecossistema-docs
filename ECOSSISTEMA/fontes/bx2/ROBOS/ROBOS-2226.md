# Robôs e gatilhos — Acompanhamento | Pedidos (entityTypeId 2226)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 7 funis · 1 com robô ou gatilho · 20 robôs/ações · 0 gatilhos.


## Funil 1606 · ✅ Pronta Entrega | Liso

Tela: https://promobrindes.bitrix24.com.br/crm/type/2226/automation/1606/

7 etapas · 20 robôs/ações · 0 gatilhos.

### Etapa «⚡ Status Pedido | Fornecedor» (`DT2226_1606:NEW`)

Modelo **2440** «STATUS PEDIDO | FORNECEDOR» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 4 ações, 0 desligadas.
- Mensagem no chat de Alê (Chatbot) para {Responsável}: «🛰️ RASTREIO INICIADO: Pedido {UF_CRM_492_1765199569616} ⏎  ⏎ Olá! A compra do material já foi realizada e agora o bastão está com você para o acompanhamento! 🤝 ⏎  ⏎ Suas missões:  ⏎  ⏳ Prazos: Monitorar se a separação está dentro do cronograma.  ⏎ 🚛 …»
- **SE** «TIPO DE COLETA»
  - ramo «XBZ» quando «FORNECEDOR» = 123062
    - Altera campos: «TIPO | TRANSPORTE»=«INTERNO ¦ SÃO PAULO/SP (LALAMOVE)»; «LOCAL | ENTREGA»=107114
  - ramo «SPOT» quando «FORNECEDOR» = 123068
    - **SE** «Condição»
      - ramo «COLETAR » quando «LOCAL | COLETA | FORNECEDOR» = 125894
        - Altera campos: «TIPO | TRANSPORTE»=«INTERNO ¦ SÃO PAULO/SP (LALAMOVE)»
      - ramo «ENTREGA» quando sempre (senão)
        - Altera campos: «TIPO | TRANSPORTE»=«EXTERNO»; «TRANSPORTADORA - ENTREGA»=125894
  - ramo «OUTROS» quando sempre (senão)

### Etapa «✅ Liberado para Coleta» (`DT2226_1606:UC_2CH7NF`)

Modelo **2448** «✅ LIBERADO PARA COLETA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- **SE** «FORNECEDOR»
  - ramo «XBZ» quando «FORNECEDOR» = 123062
    - Move para a etapa «✅ Solicitação | Transporte»
  - ramo «A ramificação de condições é complexa» quando (sem condição)

### Etapa «✅ Solicitação | Transporte» (`DT2226_1606:SUCCESS`, sucesso)

Modelo **2454** «SOLICITAÇÃO | TRANSPORTE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 15 ações, 0 desligadas.
- **SE** «TIPO DE TRANSPORTE»
  - ramo «INTERNO» quando «TIPO | TRANSPORTE» = «INTERNO ¦ SÃO PAULO/SP (LALAMOVE)»
    - **SE** «FORNECEDOR»
      - ramo «SPOT» quando «FORNECEDOR» = 123068
        - «CRIAR SPA LALAMOVE SPOT» — Cria item em «Lalamove» (1690); campos: Criado por=Amanda Lima (Coordenação - Compras); Responsável=Amanda Lima (Coordenação - Compras); «Disponível para todos»=Y; Empresa=={«CLIENTE ¦ EMPRESA»}; Funil=730; Etapa=«Solicitações ¦ Lalamove»; «LOCAL | ENTREGA»={«LOCAL ¦ ENTREGA»}; «ORDEM | COMPRA»={«ORDEM ¦ COMPRA»}; «LOCAL | COLETA»={«LOCAL…
        - Inicia o BizProc 2126 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A77229_76681_53336_25666:ItemId}; parâmetros: 
      - ramo «OUTROS» quando sempre (senão)
        - «CRIAR SPA LALAMOVE IMPORTADORAS» — Cria item em «Lalamove» (1690); campos: Criado por=Amanda Lima (Coordenação - Compras); Responsável=Amanda Lima (Coordenação - Compras); «Disponível para todos»=Y; Empresa=={«CLIENTE ¦ EMPRESA»}; Funil=730; Etapa=«Solicitações ¦ Lalamove»; «LOCAL | ENTREGA»={«LOCAL ¦ ENTREGA»}; «ORDEM | COMPRA»={«ORDEM ¦ COMPRA»}; «LOCAL | COLETA»={«FORNE…
        - Inicia o BizProc 2126 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A94631_97635_34849_24822:ItemId}; parâmetros: 
    - Mensagem no chat de Alê (Chatbot) para {Responsável}: «📦 COLETA AUTORIZADA:  ⏎ {Título} ⏎  ⏎ Fala, time! Material pronto para ser retirado! 🚀 ⏎  ⏎ Onde coletar: [Local da Coleta] Onde entregar: [Local da Entrega] ⏎  ⏎ Atenção: Olho vivo na quantidade de volumes! 🧐📦 Verifique se tudo o que foi comprado es…»
  - ramo «EXTERNO» quando «TIPO | TRANSPORTE» = «EXTERNO»
    - **SE** «FORNECEDOR»
      - ramo «SPOT» quando «FORNECEDOR» = 123068
        - «CRIAR SPA ACOMPANHAMENTO LOG» — Cria item em «Acompanhamentos | Log» (1230); campos: Responsável=Andressa Galvão (Coordenação - Logísitica); «Disponível para todos»=Y; Funil=194; Etapa=«Material ¦ Recebido/Coletado ¦ Transportadora»; «#TIPOLOG»=«LOG ¦ COMPRAS»; «GRUPO | PRODUÇÃO»={«GRUPO ¦ PRODUÇÃO»}; «NOTA FISCAL»={«NOTA FISCAL ¦ ARQUIVO»}; «DESTINATÁRIO»={«LOCAL ¦ ENTREGA»}; «ORDE…
        - Para cada item de Document PRODUCT_IDS «PRODUTOS»
          - Lê linha de produto {=A71448_16313_32773_97951:Value}
          - Inicia o BizProc 3144 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A76272_84890_59680_75429:ItemId}; parâmetros: IDProduto={=A52897_54293_80726_44265:RowProductId}; QtaProduto={=A52897_54293_80726_44265:RowQuantity}; PrecoProduto={=A52897_54293_80726_44265:RowPriceAccount}
        - Inicia o BizProc 4346 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A76272_84890_59680_75429:ItemId}; parâmetros: 
      - ramo «OUTROS» quando sempre (senão)
        - «CRIAR SPA COTAÇÕES LOG» — Cria item em «Cotações | Log» (1218); campos: Criado por=Amanda Lima (Coordenação - Compras); Responsável=Andressa Galvão (Coordenação - Logísitica); «Disponível para todos»=Y; Funil=188; Etapa=«Material Liberado ¦ Transporte/Cotação»; «REMETENTE»={«FORNECEDOR»}; «DESTINATÁRIO»={«LOCAL ¦ ENTREGA»}; «ORDEM | COMPRA»={UF_CRM_492_1766061820}; «NOT…
        - Para cada item de Document PRODUCT_IDS «Iterador»
          - Lê linha de produto {=A43699_80913_84497_61461:Value}
          - Inicia o BizProc 3104 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A86318_83355_59065_80996:ItemId}; parâmetros: IDProduto={=A42099_75386_89634_86765:RowProductId}; QtaProduto={=A42099_75386_89634_86765:RowQuantity}; PrecoProduto={=A42099_75386_89634_86765:RowPriceAccount}
        - Inicia o BizProc 3102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A86318_83355_59065_80996:ItemId}; parâmetros: 


## Funil 1608 · Fabricado | Personalizado

Tela: https://promobrindes.bitrix24.com.br/crm/type/2226/automation/1608/

Sem robô e sem gatilho (12 etapas: Pedido | Enviado | Fornecedor → Produção | Prazo | Normal → Produção | Risco | Atraso → Produção | Atrasada → Aprovação | Peça Piloto → Pedido | Finalizado | Parcial → Pedido | Finalizado | Total → Solicitação | Pag | Restante → Pedido | Liberado | Coleta | Entrega → Pendências → Solicitação | Transporte | Log | Compras → Mal sucedido).


## Funil 1610 · Fabricado | Liso

Tela: https://promobrindes.bitrix24.com.br/crm/type/2226/automation/1610/

Sem robô e sem gatilho (12 etapas: Pedido | Enviado | Fornecedor → Produção | Prazo | Normal → Produção | Risco | Atraso → Produção | Atrasada → Aprovação | Peça Piloto → Pedido | Finalizado | Total → Pedido | Finalizado | Parcial → Solicitação | Pag | Restante → Pedido | Liberado | Coleta | Entrega → Pendências → Solicitação | Transporte | Log | Compras → Mal sucedido).


## Funil 1612 · Gravação | Externa

Tela: https://promobrindes.bitrix24.com.br/crm/type/2226/automation/1612/

Sem robô e sem gatilho (12 etapas: O.S. | Enviada | Gravação → Produção | Prazo | Normal → Produção | Risco | Atraso → Produção | Atrasada → Aprovação | Peça Piloto → Pedido | Finalizado | Parcial → Gravação | Finalizada | Total → Pedido | Liberado | Coleta | Entrega → Solicitação | Pagamento → Pendências → Solicitação | Transporte | Log | Compras → Mal sucedido).


## Funil 1614 · Gravação | Interna

Tela: https://promobrindes.bitrix24.com.br/crm/type/2226/automation/1614/

Sem robô e sem gatilho (11 etapas: O.S. | Enviada | Gravação → Produção | Prazo | Normal → Produção | Risco | Atraso → Produção | Atrasada → Aprovação | Peça Piloto → Pedido | Finalizado | Total → Pedido | Finalizado | Parcial → Pedido | Liberado | Coleta | Entrega → Pendências → Solicitação | Transporte | Log | Compras → Mal sucedido).


## Funil 1670 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/2226/automation/1670/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1692 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/2226/automation/1692/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
