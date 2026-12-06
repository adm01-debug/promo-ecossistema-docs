# Robôs e gatilhos — Cotações | Log (entityTypeId 1218)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 3 funis · 1 com robô ou gatilho · 75 robôs/ações · 0 gatilhos.


## Funil 188 · ✅ Cotações | Log

Tela: https://promobrindes.bitrix24.com.br/crm/type/1218/automation/188/

8 etapas · 75 robôs/ações · 0 gatilhos.

### Etapa «Material Liberado | Transporte/Cotação» (`DT1218_188:NEW`)

Modelo **1094** «MATERIAL LIBERADO | TRANSPORTE/COTAÇÃO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 11 ações, 0 desligadas. Variáveis: VALOR COTAÇÃO.
- **SE** «TIPO LOG»
  - ramo «CLIENTE» quando «#AUTOMAÇÃO | TIPOLOG» = «LOG ¦ CLIENTES»
    - **SE** «BUSCAR TRANSPORTADORAS»
      - ramo «CONSULTAR TRANSPORTADORAS» quando «#AUTOMAÇÃO | BUSCAR TRANSPORTADORAS» = N
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Transportadora-PreSelecionada?IDCard=***&Negocio=***
        - «OBTER REMETENTE» — Lê item em «Empresa» (4) onde ID = {«REMETENTE»}; campos: UF_CRM_1755645337311, UF_CRM_1755645349558
        - «OBTER DADOS NEGOCIO» — Lê item em «Negócio» (2) onde ID = {«NEGOCIO»}; campos: «FRETE», «VALOR ¦ FRETE ¦ PRÉ-NEGOCIADO», «DATA ENTREGA ¦ PEDIDO», «ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?», «ENDEREÇO», «CIDADE», «CEP», «ESTADO», «CNPJ», «RAZÃO SOCIAL», «INSCRIÇÃO ESTADUAL», «TIPO DE NOTA DE TRANSPORTE»
        - **SE** «LOCAL DE ENTREGA»
          - ramo «MESMO DE FATURAMENTO» quando A55247_8760_1271_76461.«ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?» = «SIM»
            - «OBTER DESTINATARIO» — Lê item em «Empresa» (4) onde ID = {«DESTINATÁRIO»}; campos: UF_CRM_1755645337311, UF_CRM_1755645349558
            - «WEBHOOK CLIENTE» — Chama webhook https://webhook.atomicabr.com.br/webhook/Levantamento-Transportadora-CotLOG?remetente=*** {=A96849_33387_49497_77035:UF_CRM_1755645337311}&destinatario={=A21454_81618_68639_56976:UF_CRM_1755645349558} {=A21454_81618_68639_56976:UF_CRM_1755645337311}&IDCard={ID}
            - Altera campos: «FRETE POR CONTA»={=A55247_8760_1271_76461:UF_CRM_1757342491870_PRINTABLE}; «VALOR | FRETE | PRÉ-NEGOCIADO»={=A55247_8760_1271_76461:UF_CRM_1761224155283}; «ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?»=«SIM»; «#AUTOMAÇÃO | BUSCAR TRANSPORTADORAS»=Y; «TIPO DE NOTA FISCAL»={=A55247_8760_1271_76461:U…
          - ramo «DIFERENTE» quando sempre (senão)
            - «WEBHOOK CLIENTE» — Chama webhook https://webhook.atomicabr.com.br/webhook/Levantamento-Transportadora-CotLOG?remetente=*** {=A96849_33387_49497_77035:UF_CRM_1755645337311}&destinatario={=A55247_8760_1271_76461:UF_CRM_1765209641788} {=A55247_8760_1271_76461:UF_CRM_1765209683612}&IDCard={ID}
            - Altera campos: «FRETE POR CONTA»={=A55247_8760_1271_76461:UF_CRM_1757342491870_PRINTABLE}; «VALOR | FRETE | PRÉ-NEGOCIADO»={=A55247_8760_1271_76461:UF_CRM_1761224155283}; «ENDEREÇO»={=A55247_8760_1271_76461:UF_CRM_1765209619613}; «ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?»=«NÃO»; «CIDADE»={=A55247_8760_1271_76…
        - **SE** «TIPO DE TRANSPORTE»
          - ramo «SIMPLES REMESSA» quando A55247_8760_1271_76461.«TIPO DE NOTA DE TRANSPORTE» = SIMPLES REMESSA
            - «Configurar Variáveis» — Define variáveis: valor_cot=={Valor}/4
            - Altera campos: «VALOR DA NOTA FISCAL»={=Variable:valor_cot}
          - ramo «FATURAMENTO» quando sempre (senão)
            - Altera campos: «VALOR DA NOTA FISCAL»={Valor}
      - ramo «TRANSPORTADORAS ADICIONADAS» quando sempre (senão)
  - ramo «FORNECEDORES» quando sempre (senão)

### Etapa «Levantamento | Transportadoras» (`DT1218_188:UC_8XWRWU`)

Modelo **1788** «LEVANTAMENTO | TRANSPORTADORAS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 15 ações, 0 desligadas. Variáveis: swirlTransportadoras, Sempre1Valor, ChaveIterador.
- **SE** «CARDs CRIADOS TRANSPORTADORAS»
  - ramo «NÃO CRIADOS» quando «#AUTOMAÇÃO | CRIAR CARD TRANSPORTADORAS» = N
    - «TRANSPORTADORAS» — Define variáveis: swirlTransportadoras={«TRANSPORTADORAS»}
    - Para cada item de Variable swirlTransportadoras «TRANSPORTADORAS»
      - **SE** «LISTAR TRANSPORTADORAS»
        - ramo «VALOR = 0» quando A40884_30356_88830_15712.Key = 0
          - «Configurar Variáveis» — Define variáveis: ChaveIterador=1
        - ramo «A ramificação de condições é complexa» quando (sem condição)
          - «Configurar Variáveis» — Define variáveis: ChaveIterador==({=A40884_30356_88830_15712:Key}+1)
      - bloco «CRIAR CARDS»
        - **SE** «TIPO DE ENTREGA»
          - ramo «UNICA » quando «#AUTOMAÇÃO | NOMECARD» = «PRINCIPAL»
            - «CRIAR CARDS TRANSPORTADORAS UNICO» — Cria item em «Cotações | Log» (1218); campos: Criado por=Departamento - Tecnologia; Responsável=Andressa Galvão (Coordenação - Logísitica); «Disponível para todos»=Y; Funil=188; Etapa=«Lista / Transmissão ¦ Transportadoras»; «FRETE POR CONTA»={«FRETE POR CONTA»}; «REMETENTE»={«REMETENTE»}; «DESTINATÁRIO»={«DESTINATÁRIO»}; «PESO TOTAL»={«PESO TO…
            - Altera campos: «#AUTOMAÇÃO | IDsTRANSPORTADORAS»={=A19144_57193_13250_55388:ItemId}
            - Para cada item de Document PRODUCT_IDS «PRODUTOS UNICO»
              - Lê linha de produto {=A40545_19610_60059_57492:Value}
              - Inicia o BizProc 3104 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A19144_57193_13250_55388:ItemId}; parâmetros: IDProduto={=A78639_81522_39741_8024:RowProductId}; QtaProduto={=A78639_81522_39741_8024:RowQuantity}; PrecoProduto={=A78639_81522_39741_8024:RowPriceAccount}
          - ramo «FILIAL» quando «#AUTOMAÇÃO | NOMECARD» = «PRINCIPAL ¦ FILIAL»
            - «CRIAR CARDS TRANSPORTADORAS FILIAL» — Cria item em «Cotações | Log» (1218); campos: Criado por=Departamento - Tecnologia; Responsável=Andressa Galvão (Coordenação - Logísitica); «Disponível para todos»=Y; Funil=188; Etapa=«Lista / Transmissão ¦ Transportadoras»; «FRETE POR CONTA»={«FRETE POR CONTA»}; «REMETENTE»={«REMETENTE»}; «DESTINATÁRIO»={«DESTINATÁRIO»}; «PESO TOTAL»={«PESO TO…
            - Altera campos: «#AUTOMAÇÃO | IDsTRANSPORTADORAS»={=A19144_57193_13250_55388:ItemId}
            - Para cada item de Document PRODUCT_IDS «PRODUTOS FILIAL»
              - Lê linha de produto {=A40545_19610_60059_57492:Value}
              - Inicia o BizProc 3104 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A19144_57193_13250_55388:ItemId}; parâmetros: IDProduto={=A78639_81522_39741_8024:RowProductId}; QtaProduto={=A78639_81522_39741_8024:RowQuantity}; PrecoProduto={=A78639_81522_39741_8024:RowPriceAccount}
    - Altera campos: «#AUTOMAÇÃO | CRIAR CARD TRANSPORTADORAS»=Y
  - ramo «JA CRIADO» quando sempre (senão)

### Etapa «Lista / Transmissão | Transportadoras» (`DT1218_188:UC_UWAYZI`)

Modelo **1098** «LISTA / TRANSMISSÃO | TRANSPORTADORAS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 11 ações, 0 desligadas.
- **SE** «TIPO LOG»
  - ramo «FORNECEDOR» quando «#AUTOMAÇÃO | TIPOLOG» = «LOG ¦ FORNECEDORES»
    - **SE** «CARD CRIADO»
      - ramo «NAO CRIADO» quando «#AUTOMAÇÃO | CRIAR CARD TRANSPORTADORAS» = N
        - «CONTATO ¦ FORNECEDOR» — Lê item em «Empresa» (4) onde ID = {«TRANSPORTADORAS»}; campos: Contato
        - Altera campos: «CONTATO | TRANSPORTADORA»={=A34871_59918_11579_26473:CONTACT_ID}; Título=COT ¦ {«ORDEM ¦ COMPRA»}  ¦ {«TRANSPORTADORAS»}; «#AUTOMAÇÃO | CRIAR CARD TRANSPORTADORAS»=Y; «#AUTOMAÇÃO | NOMECARD»=«TRANSPORTADORAS»
      - ramo «JA CRIADO» quando sempre (senão)
  - ramo «CLIENTE» quando sempre (senão)
    - **SE** «CARD CRIADO»
      - ramo «NAO CRIADO» quando «#AUTOMAÇÃO | CRIAR CARD TRANSPORTADORAS» = N
        - «CONTATO ¦ CLIENTE» — Lê item em «Empresa» (4) onde ID = {«TRANSPORTADORAS»}; campos: Contato
        - **SE** «TIPO DE ENTREGA»
          - ramo «UNICA» quando «#AUTOMAÇÃO | NOMECARD» = «TRANSPORTADORAS»
            - Altera campos: «CONTATO | TRANSPORTADORA»={=A77245_16384_41713_99222:CONTACT_ID}; Título=COT ¦ {«NEGOCIO»} ¦ {«TRANSPORTADORAS»}; «#AUTOMAÇÃO | CRIAR CARD TRANSPORTADORAS»=Y
          - ramo «FILIAL» quando «#AUTOMAÇÃO | NOMECARD» = «TRANSPORTADORAS ¦ FILIAL»
            - Altera campos: «CONTATO | TRANSPORTADORA»={=A77245_16384_41713_99222:CONTACT_ID}; Título=COT ¦ {«TRANSPORTADORAS»} ¦ NEGOCIO ¦ {«DESTINATÁRIO»}-F{«#AUTOMAÇÃO ¦ SEQUENCIAFILIAL»}; «#AUTOMAÇÃO | CRIAR CARD TRANSPORTADORAS»=Y
        - **SE** «COT AUTOMATICO»
          - ramo «BRASPRESS» quando «TRANSPORTADORAS» = 126306
            - Move para a etapa «Cotação | Automática»
          - ramo «RODONAVES» quando «TRANSPORTADORAS» = 107168
            - Move para a etapa «Cotação | Automática»
          - ramo «FEDEX» quando «TRANSPORTADORAS» = 126310
            - Move para a etapa «Cotação | Automática»
          - ramo «TOTAL» quando «TRANSPORTADORAS» = 126308
            - Move para a etapa «Cotação | Automática»
          - ramo «JAMEF» quando «TRANSPORTADORAS» = 126304
            - Move para a etapa «Cotação | Automática»
          - ramo «MELHOR» quando «TRANSPORTADORAS» = 126312
            - Move para a etapa «Cotação | Automática»
          - ramo «OUTRAS» quando sempre (senão)
      - ramo «JA CRIADO» quando sempre (senão)

### Etapa «Cotação | Automática» (`DT1218_188:UC_ZGFJDM`)

Modelo **1100** «COTAÇÃO | AUTOMÁTICA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 4 ações, 0 desligadas.
- **SE** «COTAÇÃO REALIZADA?»
  - ramo «REALIZAR COTAÇÃO» quando «#AUTOMAÇÃO | COTREALIZADA» = N
    - «OBTER DADOS REMETENTE» — Lê item em «Empresa» (4) onde ID = {«REMETENTE»}; campos: UF_CRM_1755645262242, UF_CRM_1755645317212
    - «OBTER DADOS DESTINATARIO» — Lê item em «Empresa» (4) onde ID = {«DESTINATÁRIO»}; campos: UF_CRM_1755645262242, UF_CRM_1755645317212
    - **SE** «ENDEREÇO ENTREGA»
      - ramo «FATURAMENTO» quando «ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?» = «SIM»
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Cotacao-automatica-LOG?IDCard=***&Transportadora=***&ValorNF=***&TipoFrete=***&Remetente=***&CNPJRemetente=***&Destinatario=***&CNPJDestinatario=***&CAIXA=*** PP ¦ A10 x L31 x C31={«CAIXA PP ¦ A10 x L31 x C31»}&CAIXA P ¦ A27 x L33 x C33={«CAIXA P ¦ A27 x L33 x C33»}&CAIXA M ¦ A33 x L33 x C47={«CAIXA M ¦ A33 x L33 x C47»}&CAIXA G ¦ A36 x L36 x C54={«CAIXA G ¦ A36 x L36 x C54»}&CAIXA GG ¦ A40 x L50 x C60={«CAIXA GG ¦ A40 x L50 x C60»}&CAIXA EG A45 x L66 x C6={«CAIXA EG ¦ A45 x L66 x C62»}&CAIXA CH ¦ A48 x L28 x C26={«CAIXA CHURRASQUEIRA ¦ A480 x L280 x C260»}&CAIXA PLM ¦ A125 x L100 x C120={«PALLET MEDIO ¦ A1,25 x L1,00 x C1,20»}&&CAIXA PLM ¦ A196 x L100 x C120={«PALLET ¦ A1,96 x L1,00 x C1,20»}&VolumesTotal={«VOLUMES TOTAL»}&PesoTotal={«PESO TOTAL»}
      - ramo «DIFERENTE» quando sempre (senão)
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Cotacao-automatica-LOG?IDCard=***&Transportadora=***&ValorNF=***&TipoFrete=***&Remetente=***&CNPJRemetente=***&Destinatario=***&CNPJDestinatario=***&CAIXA=*** PP ¦ A10 x L31 x C31={«CAIXA PP ¦ A10 x L31 x C31»}&CAIXA P ¦ A27 x L33 x C33={«CAIXA P ¦ A27 x L33 x C33»}&CAIXA M ¦ A33 x L33 x C47={«CAIXA M ¦ A33 x L33 x C47»}&CAIXA G ¦ A36 x L36 x C54={«CAIXA G ¦ A36 x L36 x C54»}&CAIXA GG ¦ A40 x L50 x C60={«CAIXA GG ¦ A40 x L50 x C60»}&CAIXA EG A45 x L66 x C6={«CAIXA EG ¦ A45 x L66 x C62»}&VolumesTotal={«VOLUMES TOTAL»}&PesoTotal={«PESO TOTAL»}
  - ramo «REALIZADA» quando sempre (senão)

### Etapa «Cotação | Semi-Automática» (`DT1218_188:UC_1XARDB`)

Modelo **1102** «COTAÇÃO | SEMI-AUTOMÁTICA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 9 ações, 0 desligadas.
- bloco «Mensagem de Whatsapp» **[DESLIGADO]**
  - **SE** «TIPO LOG»
    - ramo «CLIENTE» quando «#AUTOMAÇÃO | TIPOLOG» = «LOG ¦ CLIENTES»
      - «CONTATO TRANSPORTADORA» — Lê item em «Cotações | Log» (1218) onde ID = {«CONTATO ¦ TRANSPORTADORA»}; campos: «CONTATO ¦ TRANSPORTADORA»
      - «REMETENTE» — Lê item em «Empresa» (4) onde ID = {«REMETENTE»}; campos: UF_CRM_1755645262242, UF_CRM_1755645317212, UF_CRM_1755645337311, UF_CRM_1755645349558, UF_CRM_1759106140647
      - «DESTINO» — Lê item em «Empresa» (4) onde ID = {«DESTINATÁRIO»}; campos: UF_CRM_1755645262242, UF_CRM_1755645317212, UF_CRM_1755645337311, UF_CRM_1755645349558
      - **SE** «TEM CONTATO TRANSPORTADORA»
        - ramo «TEM CONTATO» quando A34669_59530_64391_21660.«CONTATO | TRANSPORTADORA» !empty 
          - «CONTATO» — Lê item em «Contato» (3) onde ID = {«CONTATO ¦ TRANSPORTADORA»}; campos: «Primeiro nome», «Celular»
          - **SE** «LOCAL DE ENTREGA ¦ CONTATO»
            - ramo «FATURAMENTO» quando «ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?» = «SIM»
              - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Mensagem-Cotacao-LOG?ID-SPA=***&Nome=***&Telefone=***&Remetente=*** Cep: {=A54839_41243_65991_2833:UF_CRM_1755645317212}&CNPJRemetente={=A54839_41243_65991_2833:UF_CRM_1755645262242}&Destino={=A86976_22427_6899_71818:UF_CRM_1755645349558}/{=A86976_22427_6899_71818:UF_CRM_1755645337311} Cep: {=A86976_22427_6899_71818:UF_CRM_1755645317212}&CNPJDestino={=A86976_22427_6899_71818:UF_CRM_1755645262242}&Produto=Brindes&Peso={«PESO TOTAL»}&Volumes={«VOLUMES TOTAL»}&ValorNF={«VALOR DA NOTA FISCAL»}&Caixa PP(A10 x L31 x C31)={«CAIXA PP ¦ A10 x L31 x C31»}&Caixa P(A27 x L33 x C33)={«CAIXA P ¦ A27 x L33 x C33»}&Caixa M(A27 x L33 x C33)={«CAIXA M ¦ A33 x L33 x C47»}&Caixa G(A36 x L36 x C54)={«CAIXA G ¦ A36 x L36 x C54»}&Caixa GG(A33 x L33 x C47)={«CAIXA GG ¦ A40 x L50 x C60»}
            - ramo «DIFERENTE» quando sempre (senão)
              - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Mensagem-Cotacao-LOG?ID-SPA=***&Nome=***&Telefone=***&Remetente=*** Cep: {=A54839_41243_65991_2833:UF_CRM_1755645317212}&CNPJRemetente={=A54839_41243_65991_2833:UF_CRM_1755645262242}&Destino={«CIDADE»}/{«ESTADO»} Cep: {«CEP»}&CNPJDestino={«CNPJ»}&Produto=Brindes&Peso={«PESO TOTAL»}&Volumes={«VOLUMES TOTAL»}&ValorNF={«VALOR DA NOTA FISCAL»}&Caixa PP(A10 x L31 x C31)={«CAIXA PP ¦ A10 x L31 x C31»}&Caixa P(A27 x L33 x C33)={«CAIXA P ¦ A27 x L33 x C33»}&Caixa M(A27 x L33 x C33)={«CAIXA M ¦ A33 x L33 x C47»}&Caixa G(A36 x L36 x C54)={«CAIXA G ¦ A36 x L36 x C54»}&Caixa GG(A33 x L33 x C47)={«CAIXA GG ¦ A40 x L50 x C60»}
        - ramo «ENVIAR WHATS EMPRESA» quando sempre (senão)
          - «TRANSPORTADORA CONTATO WHATS» — Lê item em «Empresa» (4) onde ID = {«TRANSPORTADORAS»}; campos: Título, UF_CRM_1760621917940
          - **SE** «LOCAL DE ENTREGA ¦ EMPRESA»
            - ramo «FATURAMENTO» quando «ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?» = «SIM»
              - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Mensagem-Cotacao-LOG?ID-SPA=***&Nome=***&Telefone=***&Remetente=*** Cep: {=A54839_41243_65991_2833:UF_CRM_1755645317212}&CNPJRemetente={=A54839_41243_65991_2833:UF_CRM_1755645262242}&Destino={=A86976_22427_6899_71818:UF_CRM_1755645349558}/{=A86976_22427_6899_71818:UF_CRM_1755645337311} Cep: {=A86976_22427_6899_71818:UF_CRM_1755645317212}&CNPJDestino={=A86976_22427_6899_71818:UF_CRM_1755645262242}&Produto=Brindes&Peso={«PESO TOTAL»}&Volumes={«VOLUMES TOTAL»}&ValorNF={«VALOR DA NOTA FISCAL»}&Caixa PP(A10 x L31 x C31)={«CAIXA PP ¦ A10 x L31 x C31»}&Caixa P(A27 x L33 x C33)={«CAIXA P ¦ A27 x L33 x C33»}&Caixa M(A27 x L33 x C33)={«CAIXA M ¦ A33 x L33 x C47»}&Caixa G(A36 x L36 x C54)={«CAIXA G ¦ A36 x L36 x C54»}&Caixa GG(A33 x L33 x C47)={«CAIXA GG ¦ A40 x L50 x C60»}
            - ramo «DIFERENTE» quando sempre (senão)
              - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Mensagem-Cotacao-LOG?ID-SPA=***&Nome=***&Telefone=***&Remetente=*** Cep: {=A54839_41243_65991_2833:UF_CRM_1755645317212}&CNPJRemetente={=A54839_41243_65991_2833:UF_CRM_1755645262242}&Destino={«CIDADE»}/{«ESTADO»} Cep: {«CEP»}&CNPJDestino={«CNPJ»}&Produto=Brindes&Peso={«PESO TOTAL»}&Volumes={«VOLUMES TOTAL»}&ValorNF={«VALOR DA NOTA FISCAL»}&Caixa PP(A10 x L31 x C31)={«CAIXA PP ¦ A10 x L31 x C31»}&Caixa P(A27 x L33 x C33)={«CAIXA P ¦ A27 x L33 x C33»}&Caixa M(A27 x L33 x C33)={«CAIXA M ¦ A33 x L33 x C47»}&Caixa G(A36 x L36 x C54)={«CAIXA G ¦ A36 x L36 x C54»}&Caixa GG(A33 x L33 x C47)={«CAIXA GG ¦ A40 x L50 x C60»}
    - ramo «FORNECEDOR» quando sempre (senão)

### Etapa «Transporte Selecionado» (`DT1218_188:SUCCESS`, sucesso)

Modelo **1110** «TRANSPORTE SELECIONADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 25 ações, 0 desligadas. Variáveis: IDS, VALOR COTAÇÃO.
- bloco «Card cópia enviado para pipeline Histórico»
  - «Obter informação do item da SPA» — Lê item em «Cotações | Log» (1218) onde ID = {«#AUTOMAÇÃO ¦ IDCOTAÇÃO»}; campos: «#AUTOMAÇÃO ¦ IDsTRANSPORTADORAS»
  - «IDS» — Define variáveis: ids={=A5723_60584_92002_44525:UF_CRM_58_1766753184}
  - Para cada item de Variable ids «Iterador»
    - **SE** «Condição»
      - ramo «IGUAL» quando A13904_20710_30920_95975.Value = {ID}
      - ramo «DIFERENTE» quando sempre (senão)
        - Atualiza item em «Cotações | Log» (1218) onde ID = {=A13904_20710_30920_95975:Value}; campos: Funil=1652
  - bloco «CARD PRINCIPAL»
    - Atualiza item em «Cotações | Log» (1218) onde ID = {«#AUTOMAÇÃO ¦ IDCOTAÇÃO»}; campos: Funil=1652
- **SE** «TIPO LOG»
  - ramo «CLIENTE» quando «#AUTOMAÇÃO | TIPOLOG» = «LOG ¦ CLIENTES»
    - bloco «ACOMPANHAMENTO LOG»
      - «ACOMPANHAMENTO ¦ LOG» — Cria item em «Acompanhamentos | Log» (1230); campos: Título={Título}; Responsável={Responsável}; «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=194; Etapa=«Material ¦ Recebido/Coletado ¦ Transportadora»; «PREVISÃO | ENTREGA»={«PREVISÃO ¦ ENTREGA»}; «#TIPOLOG»=«LOG ¦ CLIENTES»; «DATA ENTREGA | PEDIDO»={«DATA ENTREGA ¦ PEDIDO»}; …
      - Para cada item de Document PRODUCT_IDS «PRODUTOS ¦ ACOMPANHAMENTO LOG»
        - «OBTER PRODUTOS ¦ ACOMPANHAMENTO LOG» — Lê linha de produto {=A68369_75052_17029_27938:Value}
        - Inicia o BizProc 3144 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A28998_13779_96588_48953:ItemId}; parâmetros: IDProduto={=A36742_58241_74921_62274:RowProductId}; QtaProduto={=A36742_58241_74921_62274:RowQuantity}; PrecoProduto={=A36742_58241_74921_62274:RowPriceAccount}
    - **SE** «TIPO DE NOTA»
      - ramo «SIMPLES REMESSA» quando «TIPO DE NOTA FISCAL» = «SIMPLES REMESSA»
        - «OBTER DADOS NEGOCIO» — Lê item em «Negócio» (2) onde ID = {«NEGOCIO»}; campos: Contato, Empresa
        - «CRIAR SPA ¦ NF SIMPLES REMESSA» — Cria item em «NF | Simples Remessa» (1470); campos: Título={«NEGOCIO»}; Responsável=Clarkson Gabriel (Assistente Administrativo); «Disponível para todos»=Y; Empresa={«DESTINATÁRIO»}; Contato={=A90310_22781_32335_82801:CONTACT_ID}; Funil=450; Etapa=«Solicitações ¦ NF ¦ Simples Remessa»; «NEGOCIO»={«NEGOCIO»}; «ENDEREÇO DE ENTREGA É O MESMO DE FATURAME…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ¦ SIMPLES REMESSA»
          - «OBTER PRODUTOS ¦ SIMPLES REMESSA» — Lê linha de produto {=A25910_70196_42598_47720:Value}
          - «Configurar Variáveis» — Define variáveis: valor_cot=={=A34209_86039_52475_23321:RowPriceAccount}/4
          - Inicia o BizProc 4384 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A76977_89155_50596_73916:ItemId}; parâmetros: IDProduto={=A34209_86039_52475_23321:RowProductId}; QtaProduto={=A34209_86039_52475_23321:RowQuantity}; PrecoProduto={=Variable:valor_cot}
      - ramo «FATURAMENTO» quando sempre (senão)
        - «OBTER DADOS NEGOCIO ¦ NF FATURAMENTO» — Lê item em «Negócio» (2) onde ID = {«NEGOCIO»}; campos: Contato, Empresa
        - «CRIAR SPA ¦ NFE FATURAMENTO» — Cria item em «NF | Faturamento» (1474); campos: Título={«NEGOCIO»}; Responsável=Larissa Silva (Analista Financeiro); «Disponível para todos»=Y; Empresa={=A2539_72491_62251_93373:COMPANY_ID}; Contato={=A2539_72491_62251_93373:CONTACT_ID}; Funil=452; Etapa=«Solicitações ¦ NF ¦ Faturamento»; «#AUTOMAÇÃO | IDCARD EXPSAIDA»={«#AUTOMAÇÃO ¦ IDCARD EXPSA…
        - Para cada item de Document PRODUCT_IDS «PRODUTOS ¦ NF FATURAMENTO»
          - «OBTER PRODUTOS ¦ NF FATUTRAMENTO» — Lê linha de produto {=A63832_39695_87221_10860:Value}
          - Inicia o BizProc 4388 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A2676_59745_30761_78696:ItemId}; parâmetros: IDProduto={=A75911_68110_89551_52065:RowProductId}; QtaProduto={=A75911_68110_89551_52065:RowQuantity}; PrecoProduto={=A75911_68110_89551_52065:RowPriceAccount}
    - **SE** «TIPO DE COLETA»
      - ramo «LALAMOVE» quando «TIPO | COLETA» = «LALAMOVE»
        - «LALAMOVE» — Cria item em «Lalamove» (1690); campos: Título=LALAMOVE ¦ {«REMETENTE»} ¦ {«TRANSPORTADORAS»}; Criado por=Andressa Galvão (Coordenação - Logísitica); Responsável=Andressa Galvão (Coordenação - Logísitica); «Disponível para todos»=Y; Funil=730; Etapa=«Solicitações ¦ Lalamove»; «LOCAL | ENTREGA»={«TRANSPORTADORAS»}; «LOCAL | COLETA»={«REMET…
      - ramo «A ramificação de condições é complexa» quando (sem condição)
  - ramo «FORNECEDOR» quando sempre (senão)
    - «CRIAR SPA ¦ COLETAS ¦ LOG» — Cria item em «Coletas | Log» (1222); campos: Título=LOG ¦ {«ORDEM ¦ COMPRA»} ¦ {«TRANSPORTADORAS»}; Criado por=Andressa Galvão (Coordenação - Logísitica); Responsável=Andressa Galvão (Coordenação - Logísitica); «Disponível para todos»=Y; Funil=190; Etapa=«Agendamento Coleta ¦ Transportadoras»; «ORDEM | COMPRA»={«ORDEM ¦ COMPRA»}; «NOTA FISCAL»…
    - Para cada item de Document PRODUCT_IDS «PRODUTOS»
      - Lê linha de produto {=A80182_28989_78954_37173:Value}
      - Inicia o BizProc 3118 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A71556_63773_97726_22592:ItemId}; parâmetros: IDProduto={=A48772_98188_44617_5712:RowProductId}; QtaProduto={=A48772_98188_44617_5712:RowQuantity}; PrecoProduto={=A48772_98188_44617_5712:RowPriceAccount}


## Funil 1652 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/1218/automation/1652/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1672 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/1218/automation/1672/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
