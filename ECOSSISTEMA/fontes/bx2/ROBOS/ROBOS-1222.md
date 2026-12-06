# Robôs e gatilhos — Coletas | Log (entityTypeId 1222)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 5 funis · 2 com robô ou gatilho · 15 robôs/ações · 0 gatilhos.


## Funil 190 · ✅ Coleta | Transportadoras

Tela: https://promobrindes.bitrix24.com.br/crm/type/1222/automation/190/

8 etapas · 11 robôs/ações · 0 gatilhos.

### Etapa «Solicitação Coleta» (`DT1222_190:UC_9ANX72`)

Modelo **3120** «SOLICITAÇÃO COLETA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- «ORIGEM» — Lê item em «Empresa» (4) onde ID = {«REMETENTE»}; campos: UF_CRM_1755645317212, UF_CRM_1755645337311, UF_CRM_1755645349558, UF_CRM_1755645677446
- Inicia o BizProc 3106 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATO ¦ TRANSPORTADORA»}; parâmetros: mensagem=Olá! Tudo bem? 👋 ⏎  ⏎ Gostaria de fechar o frete referente à Cotação nº {«Nº COTAÇÃO»}. 🚀 ⏎  ⏎ Conseguem me informar a data prevista para a coleta e se existe a possibilidade de coletarem ain…
- Inicia o BizProc 3106 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATO ¦ TRANSPORTADORA»}; parâmetros: arquivo={«NOTA FISCAL»}

### Etapa «Material Recebido | Transportadora / Cliente» (`DT1222_190:SUCCESS`, sucesso)

Modelo **1018** «MATERIAL RECEBIDO | TRANSPORTADORA / CLIENTE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 8 ações, 0 desligadas.
- em paralelo «Execução Paralela»
  - «ACOMPANHAMENTOS » — Cria item em «Acompanhamentos | Log» (1230); campos: Título={Título}; Criado por=Andressa Galvão (Coordenação - Logísitica); Responsável=Andressa Galvão (Coordenação - Logísitica); «Disponível para todos»=Y; Funil=194; Etapa=«Material ¦ Recebido/Coletado ¦ Transportadora»; «PREVISÃO | ENTREGA»={«PREVISÃO DE ENTREGA»}; «#TIPOLOG»={«#TIPOLOG»}; «#AUTOMA…
  - Para cada item de Document PRODUCT_IDS «PRODUTOS ACOMPANHAR »
    - «BUSCAR PRODUTOS ACOMPANHAMENTO» — Lê linha de produto {=A55373_15360_12440_9683:Value}
    - Inicia o BizProc 3144 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A61114_38789_90525_35830:ItemId}; parâmetros: IDProduto={=A77090_79027_75066_77015:RowProductId}; QtaProduto={=A77090_79027_75066_77015:RowQuantity}; PrecoProduto={=A77090_79027_75066_77015:RowPriceAccount}
  - «ENTRADAS ¦ EXPEDIÇÃO» — Cria item em «Expedição | Entradas» (1502); campos: Título={Título}; Criado por=Andressa Galvão (Coordenação - Logísitica); Responsável=Gabriel Junão Souza (Coordenação - Expedição - Entrada); «Disponível para todos»=Y; Funil=474; Etapa=«▶ Material Trânsito ¦ Expedição»; «QDE. VOLUMES | CAMINHO»={«VOLUMES TOTAL»}; «NOTA FISCAL | FORNECEDOR»={«NOTA FI…
  - Para cada item de Document PRODUCT_IDS «PRODUTO ENTRADAS ¦ EXPEDIÇÃO»
    - «OBTER PRODUTOS ENTRADAS ¦ EXPEDIÇÃO» — Lê linha de produto {=A614_45773_32844_80576:Value}
    - Inicia o BizProc 3148 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A5875_13420_56903_52482:ItemId}; parâmetros: IDProduto={=A12043_49331_71151_17983:RowProductId}; QtaProduto={=A12043_49331_71151_17983:RowQuantity}; PrecoProduto={=A12043_49331_71151_17983:RowPriceAccount}


## Funil 202 · ⚡ Programar | Coletas

Tela: https://promobrindes.bitrix24.com.br/crm/type/1222/automation/202/

11 etapas · 4 robôs/ações · 0 gatilhos.

### Etapa «Solicitar | Emissão | Nota Fiscal» (`DT1222_202:PREPARATION`)

Modelo **1040** «Modelo de automação (DT1222_202:PREPARATION)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 4 ações, 0 desligadas.
- **SE** «Condição»
  - ramo «Brasil Marcas» quando UF_CRM_60_1757432405 = 5f91addd92668b17239e573d51fba3de
    - «Obter Dados de CRM» — Lê dados de COMPANY {Empresa}
    - Chama webhook https://n8n.atomicabr.com.br/webhook-test/***?idEmpresa=***&naturezaOperação=***&contaFaturar=***&idBling=***
  - ramo «Promo Brindes» quando UF_CRM_60_1757432405 = f286ce204f9223adf181678c1ea144d7
    - «Obter Dados de CRM» — Lê dados de COMPANY {Empresa}
    - Chama webhook https://n8n.atomicabr.com.br/webhook-test/***?idEmpresa=***&naturezaOperação=***&contaFaturar=***&idBling=***


## Funil 1654 · ▶ Coleta | Motorista Terceirizado

Tela: https://promobrindes.bitrix24.com.br/crm/type/1222/automation/1654/

Sem robô e sem gatilho (9 etapas: Localizar | Motorista Terceirizado → Motorista Contratado → Validar Motorista → Aguardando Coleta | Motorista / Terceirizado → Coleta Realizada → Material Recebido | Transportadora / Cliente → Solicitação | Pagamento → Material Recebido | Transportadora / Cliente → Pendências).


## Funil 1658 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/1222/automation/1658/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1674 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/1222/automation/1674/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
