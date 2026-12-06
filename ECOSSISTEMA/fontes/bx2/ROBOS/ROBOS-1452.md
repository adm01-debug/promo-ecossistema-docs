# Robôs e gatilhos — Planejamentos | Log (entityTypeId 1452)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 4 funis · 1 com robô ou gatilho · 32 robôs/ações · 0 gatilhos.


## Funil 424 · ✅ Planejamento | Transporte

Tela: https://promobrindes.bitrix24.com.br/crm/type/1452/automation/424/

9 etapas · 32 robôs/ações · 0 gatilhos.

### Etapa «Solicitações | Planejamento» (`DT1452_424:NEW`)

Modelo **2268** «SOLICITAÇÕES - PLANEJAMENTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas.
- «REMETENTE » — Lê item em «Empresa» (4) onde ID = {«REMETENTE»}; campos: UF_CRM_1755645337311, UF_CRM_1755645349558
- «DESTINATARIO» — Lê dados de COMPANY {Empresa}
- Chama webhook https://n8n.atomicabr.com.br/webhook/Buscar-Transportadoras-Planej-LOG?IDCard=***&destinatario=*** {=A67891_10618_31255_49503:UF_CRM_1755645337311}&remetente={=A91274_30894_84963_85770:UF_CRM_1755645349558} {=A91274_30894_84963_85770:UF_CRM_1755645337311}
- Altera campos: «#AUTOMAÇÃO | NOMECARD»=«PRINCIPAL»
- Inicia o BizProc 4380 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {ID}; parâmetros: 

### Etapa «Levantamento | Transportadoras» (`DT1452_424:UC_W700PX`)

Modelo **4376** «LEVANTAMENTO | TRANSPORTADORAS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 10 ações, 0 desligadas. Variáveis: swirlTransportadoras, Sempre1Valor, ChaveIterador.
- **SE** «CARDS JA CRIADOS TRANSPORTE?»
  - ramo «NÃO CRIADOS» quando «#AUTOMAÇÃO | CARDSTRANS» = N
    - «TRANSPORTADORAS» — Define variáveis: swirlTransportadoras={«TRANSPORTADORAS»}
    - Para cada item de Variable swirlTransportadoras «TRANSPORTADORAS»
      - **SE** «LISTAR TRANSPORTADORAS»
        - ramo «VALOR = 0» quando A29625_89729_84829_84899.Key = 0
          - «Configurar Variáveis» — Define variáveis: ChaveIterador=1
        - ramo «A ramificação de condições é complexa» quando (sem condição)
          - «Configurar Variáveis» — Define variáveis: ChaveIterador==({=A29625_89729_84829_84899:Key}+1)
      - bloco «Bloco de atividade»
        - «CRIAR CARDS TRANSPORTADORAS » — Cria item em «Planejamentos | Log» (1452); campos: Criado por={Responsável}; Responsável={Responsável}; «Disponível para todos»=Y; Empresa={Empresa}; Funil=424; Etapa=«Lista ¦ Transmissão ¦ Transportadoras»; «VENDEDOR»={«VENDEDOR»}; «NEGOCIO»={«NEGOCIO»}; «DATA/HORA | PEDIDO»={«DATA/HORA ¦ PEDIDO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APR…
        - Altera campos: «#AUTOMAÇÃO | IDTRANSPORTADORAS»={=A41938_1030_62505_819:ItemId}
      - Para cada item de Document PRODUCT_IDS «PRODUTOS»
        - Lê linha de produto {=A21014_59770_21436_59807:Value}
        - Inicia o BizProc 2266 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A41938_1030_62505_819:ItemId}; parâmetros: IDProduto={=A30309_77208_58806_70516:RowProductId}; QuantitadeProduto={=A30309_77208_58806_70516:RowQuantity}; ValorProduto={=A30309_77208_58806_70516:RowPriceAccount}
    - Altera campos: «#AUTOMAÇÃO | CARDSTRANS»=Y
  - ramo «JA CRIADOS» quando sempre (senão)

### Etapa «Lista | Transmissão | Transportadoras» (`DT1452_424:UC_K96HNO`)

Modelo **2270** «LISTA - TRANSMISSÃO - TRANSPORTADORAS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- **SE** «CARDS TRANSP CRIADOS »
  - ramo «NÃO CRIADOS» quando «#AUTOMAÇÃO | CARDSTRANS» = N
    - «OBTER DADOS CONTATO» — Lê item em «Empresa» (4) onde ID = {«TRANSPORTADORAS»}; campos: Contato
    - Altera campos: Título=PPLOG ¦ {«NEGOCIO»} ¦ {«TRANSPORTADORAS»}; «CONTATO | TRANSPORTADORA»={=A85839_92027_6759_74587:CONTACT_ID}; «#AUTOMAÇÃO | CARDSTRANS»=Y
  - ramo «JA CRIADOS» quando sempre (senão)

### Etapa «Cotação | Automática» (`DT1452_424:PREPARATION`)

Modelo **2272** «COTAÇÃO - AUTOMÁTICA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- «OBTER DADOS REMETENTE» — Lê item em «Empresa» (4) onde ID = {«REMETENTE»}; campos: UF_CRM_1755645262242, UF_CRM_1755645317212
- «OBTER DADOS DESTINATARIO» — Lê dados de COMPANY {Empresa}
- Chama webhook https://n8n.atomicabr.com.br/webhook-test/Cotacao-Automatica-Plane-LOG?IDCard=***&Transportadora=***&ValorNF=***&TipoFrete=***&Remetente=***&CNPJRemetente=***&Destinatario=***&CNPJDestinatario=***&CAIXA=*** PP ¦ A10 x L31 x C31={«CAIXA PP ¦ A10 x L31 x C31»}&CAIXA P ¦ A27 x L33 x C33={«CAIXA P ¦ A27 x L33 x C33»}&CAIXA M ¦ A33 x L33 x C47={«CAIXA M ¦ A33 x L33 x C47»}&CAIXA G ¦ A36 x L36 x C54={«CAIXA G ¦ A36 x L36 x C54»}&CAIXA GG ¦ A40 x L50 x C60={«CAIXA GG ¦ A40 x L50 x C60»}&VolumesTotal={«QTD VOLUMES TOTAL»}&PesoTotal={«PESO TOTAL»}

### Etapa «Cotação | Semi-Automática» (`DT1452_424:CLIENT`)

Modelo **2274** «COTAÇÃO | SEMI-AUTOMÁTICA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas.
- bloco «MENSAGEM WHATSAPP»
  - «REMETENTE» — Lê item em «Empresa» (4) onde ID = {«REMETENTE»}; campos: UF_CRM_1755645262242, UF_CRM_1755645317212, UF_CRM_1755645337311, UF_CRM_1755645349558
  - «DESTINATARIO» — Lê dados de COMPANY {Empresa}
  - «CONTATO» — Lê item em «Contato» (3) onde ID = {«CONTATO ¦ TRANSPORTADORA»}; campos: «Primeiro nome», «Celular»
  - **SE** «ENDEREÇO DE ENTREGA»
    - ramo «FATURAMENTO» quando «ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?» = «SIM»
      - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Mensagem-PlanejamentoLOG?ID-SPA=***&Nome=***&Telefone=***&CNPJRemetente=***&Remetente=*** Cep: {=A22206_13862_93263_46869:UF_CRM_1755645317212}&CNPJDestino={=A25493_53382_59952_95230:UF_CRM_1755645262242}&Destino={=A25493_53382_59952_95230:UF_CRM_1755645349558}/{=A25493_53382_59952_95230:UF_CRM_1755645337311} Cep: {=A25493_53382_59952_95230:UF_CRM_1755645317212}&Peso={«PESO TOTAL»}&Volumes={«QTD VOLUMES TOTAL»}&ValorNF={«VALOR NOTA ¦ FRETE»}&Caixa PP(A10 x L31 x C31)={«CAIXA PP ¦ A10 x L31 x C31»}&Caixa P(A27 x L33 x C33)={«CAIXA P ¦ A27 x L33 x C33»}&Caixa M(A27 x L33 x C33)={«CAIXA M ¦ A33 x L33 x C47»}&Caixa G(A36 x L36 x C54)={«CAIXA G ¦ A36 x L36 x C54»}&Caixa GG(A33 x L33 x C47)={«CAIXA GG ¦ A40 x L50 x C60»}
    - ramo «DIFERENTE» quando sempre (senão)
      - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Mensagem-PlanejamentoLOG?ID-SPA=***&Nome=***&Telefone=***&CNPJRemetente=***&Remetente=*** Cep: {=A22206_13862_93263_46869:UF_CRM_1755645317212}&CNPJDestino={=A25493_53382_59952_95230:UF_CRM_1755645262242}&Destino={«CIDADE»}/{«ESTADO»} Cep: {«CEP»}&Peso={«PESO TOTAL»}&Volumes={«QTD VOLUMES TOTAL»}&ValorNF={«VALOR NOTA ¦ FRETE»}&Caixa PP(A10 x L31 x C31)={«CAIXA PP ¦ A10 x L31 x C31»}&Caixa P(A27 x L33 x C33)={«CAIXA P ¦ A27 x L33 x C33»}&Caixa M(A27 x L33 x C33)={«CAIXA M ¦ A33 x L33 x C47»}&Caixa G(A36 x L36 x C54)={«CAIXA G ¦ A36 x L36 x C54»}&Caixa GG(A33 x L33 x C47)={«CAIXA GG ¦ A40 x L50 x C60»}

### Etapa «Pré-Selecionada» (`DT1452_424:SUCCESS`, sucesso)

Modelo **2284** «PRE-SELECIONADA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas. Variáveis: IDS.
- Chama webhook https://webhook.atomicabr.com.br/webhook/Sincronizar-DataLimite-Despacho?Negocio=***&Data=***
- bloco «CARD CÓPIA ENVIADO PARA PIPELINE HISTÓRICO»
  - «OBTER IDS AUTOMAÇÃO» — Lê item em «Planejamentos | Log» (1452) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: «#AUTOMAÇÃO ¦ IDTRANSPORTADORAS»
  - «IDS» — Define variáveis: ids={=A9545_64828_25284_9196:UF_CRM_170_1774620277}
  - Para cada item de Variable ids «Iterador»
    - **SE** «Condição»
      - ramo «IGUAL» quando A72857_9013_53455_72279.Value = {ID}
      - ramo «DIFERENTE» quando sempre (senão)
        - Atualiza item em «Planejamentos | Log» (1452) onde ID = {=A72857_9013_53455_72279:Value}; campos: Funil=1746
  - bloco «CARD ORIGINAL ENVIADO PARA PIPELINE HISTÓRICO»
    - Atualiza item em «Planejamentos | Log» (1452) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Funil=1746
  - Altera campos: «#AUTOMAÇÃO | TRANSPORTADORA | PRE-SELECIONADA»=«PRE-SELECIONADA»; Etapa=«Iniciar»


## Funil 1208 · Visão 360º | Logística

Tela: https://promobrindes.bitrix24.com.br/crm/type/1452/automation/1208/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1746 · ⏱ Histórico | Cotação

Tela: https://promobrindes.bitrix24.com.br/crm/type/1452/automation/1746/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1748 · Transportadora | Pre-Selecionada

Tela: https://promobrindes.bitrix24.com.br/crm/type/1452/automation/1748/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
