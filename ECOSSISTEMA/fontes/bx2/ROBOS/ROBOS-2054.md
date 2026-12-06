# Robôs e gatilhos — Item | Negócio (entityTypeId 2054)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 2 funis · 1 com robô ou gatilho · 30 robôs/ações · 0 gatilhos.


## Funil 1372 · ✅ Item | Negócio

Tela: https://promobrindes.bitrix24.com.br/crm/type/2054/automation/1372/

3 etapas · 30 robôs/ações · 0 gatilhos.

### Etapa «Enviar Pedido | Compras» (`DT2054_1372:SUCCESS`, sucesso)

Modelo **1810** «ENVIAR PEDIDO | COMPRAS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 30 ações, 0 desligadas.
- **SE** «AUTOMAÇÃO EXECUTOU?»
  - ramo «NAO EXECUTOU» quando «#AUTOMAÇÃO RODOU?» = N
    - em paralelo «Execução Paralela»
      - «CRIAR SPA ¦ FECHAMENTO OS» — Cria item em «Fechamento | O.S» (1118); campos: Título=FECHAMENTO ¦ {Título}; Criado por={Responsável}; Responsável=Matheus Santos (Coordenação - Arte - Final); «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=54; Etapa=«▶ Solicitações ¦ Fechamento»; «Item | Negócio»={ID}; «COORDENADOR | FECHAMENTO»=Matheus Santos (Coordenaç…
      - Para cada item de Document PRODUCT_IDS «Iterador»
        - Lê linha de produto {=A54353_76968_5750_23078:Value}
        - «Executar fluxo de trabalho  FECHAMENTO» — Inicia o BizProc 2244 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A26775_7625_69881_28550:ItemId}; parâmetros: IDProduto={=A41547_80373_39351_46960:RowProductId}; QuantitadeProduto={=A41547_80373_39351_46960:RowQuantity}; ValorProduto={=A41547_80373_39351_46960:RowPriceAccount}
        - Inicia o BizProc 2242 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A26775_7625_69881_28550:ItemId}; parâmetros: 
      - **SE** «GRUPO PRODUÇÃO»
        - ramo «PRONTA ENTREGA LISO» quando «GRUPO | PRODUÇÃO» = «PRONTA ENTREGA - LISO»
          - Para cada item de Document PRODUCT_IDS «COMPRAS-LISO»
            - «PRODUTOS - LISO» — Lê linha de produto {=A70308_17486_91966_45922:Value}
            - «CRIAR SPA ¦ COTAÇÃO COMPRAS - LISO» — Cria item em «Solicitação | Revenda» (2212); campos: Título={Título}; Criado por={Responsável}; Responsável=Compras01; «Disponível para todos»=Y; «Observadores»=Danila Silva (Diretora - Financeiro); Funil=1580; Etapa=«▶ Solicitações ¦ Compras»; «DATA/HORA | NEGÓCIO»={=System:Now}; «DATA ENTREGA | PEDIDO»={«DATA ENTREGA ¦ PEDIDO»}; «NEGÓCIO»={«NEGÓCIO»…
            - «ADICIONAR PRODUTOS LISOS» — Inicia o BizProc 2938 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A44353_93700_25641_13393:ItemId}; parâmetros: IDProduto={=A4536_67333_66858_81801:RowProductId}; QuantitadeProduto={=A4536_67333_66858_81801:RowQuantity}; ValorProduto={=A4536_67333_66858_81801:RowPriceAccount}
            - «ADICIONAR TIRAGEM» — Inicia o BizProc 2940 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A44353_93700_25641_13393:ItemId}; parâmetros: 
          - Inicia o BizProc 3158 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A44353_93700_25641_13393:ItemId}; parâmetros: 
          - Para cada item de Document PRODUCT_IDS «COMPRAS-GRAVAÇÃO»
            - «PRODUTOS - GRAVAÇÃO» — Lê linha de produto {=A29458_59366_65425_75956:Value}
            - «CRIAR SPA ¦ COTAÇÃO GRAVAÇÃO» — Cria item em «Solicitação | Revenda» (2212); campos: Título={Título}; Criado por={Responsável}; Responsável=Compras01; «Disponível para todos»=Y; «Observadores»=Danila Silva (Diretora - Financeiro); Funil=1594; Etapa=«✅ Solicitações ¦ Gravação»; «DATA/HORA | NEGÓCIO»={=System:Now}; «DATA ENTREGA | PEDIDO»={«DATA ENTREGA ¦ PEDIDO»}; «NEGÓCIO»={«NEGÓCIO…
            - «ADICIONAR PRODUTOS GRAVAÇÃO» — Inicia o BizProc 2938 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A61990_39280_76688_34703:ItemId}; parâmetros: IDProduto={=A33837_87945_51917_12697:RowProductId}; QuantitadeProduto={=A33837_87945_51917_12697:RowQuantity}; ValorProduto={=A33837_87945_51917_12697:RowPriceAccount}
            - «ADICIONAR TIRAGEM» — Inicia o BizProc 2940 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A61990_39280_76688_34703:ItemId}; parâmetros: 
          - Inicia o BizProc 3260 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A61990_39280_76688_34703:ItemId}; parâmetros: 
        - ramo «FABRICADO LISO» quando «GRUPO | PRODUÇÃO» = «FABRICADO - LISO»
          - Para cada item de Document PRODUCT_IDS «COMPRAS FABRICADO LISO»
            - «PRODUTOS - FABRICADO LISO» — Lê linha de produto {=A6305_28712_45742_17591:Value}
            - «Criar COTAÇÃO COMPRAS - FABRICADO LISO» — Cria item em «Solicitação | Revenda» (2212); campos: Título={Título}; Criado por={Responsável}; Responsável=Compras01; «Disponível para todos»=Y; «Observadores»=Danila Silva (Diretora - Financeiro); Funil=1592; Etapa=«Solicitações ¦ Compras»; «FORNECEDOR | PRINCIPAL»={«FORNECEDOR ¦ PROD ¦ SUGESTÃO ¦ COMERCIAL»}; «DATA/HORA | NEGÓCIO»={=System:Now}; «D…
            - «ADICIONAR PRODUTOS FABRICADO LISO» — Inicia o BizProc 2938 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A48122_96937_8511_11744:ItemId}; parâmetros: IDProduto={=A64258_53938_29264_1104:RowProductId}; QuantitadeProduto={=A64258_53938_29264_1104:RowQuantity}; ValorProduto={=A64258_53938_29264_1104:RowPriceAccount}
            - «ADICIONAR TIRAGEM» — Inicia o BizProc 2940 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A48122_96937_8511_11744:ItemId}; parâmetros: 
        - ramo «FABRICADO PERSONALISADO» quando «GRUPO | PRODUÇÃO» = «FABRICADO - PERSONALIZADO»
          - Para cada item de Document PRODUCT_IDS «COMPRAS - FABRICADO PERSONALIZADO»
            - «PRODUTOS - FABRICADO PERSONALIZADO» — Lê linha de produto {=A86547_31568_78252_19439:Value}
            - «Criar COTAÇÃO COMPRAS - FABRICADO PERSONALIZADO» — Cria item em «Solicitação | Revenda» (2212); campos: Título={Título}; Criado por={Responsável}; Responsável=Compras01; «Disponível para todos»=Y; «Observadores»=Danila Silva (Diretora - Financeiro); Funil=1590; Etapa=«Solicitações ¦ Compras»; «FORNECEDOR | PRINCIPAL»={«FORNECEDOR ¦ PROD ¦ SUGESTÃO ¦ COMERCIAL»}; «DATA/HORA | NEGÓCIO»={=System:Now}; «D…
            - «ADICIONAR PRODUTOS FABRICADO PERSONALIZADO » — Inicia o BizProc 2938 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A36906_5764_45181_85043:ItemId}; parâmetros: IDProduto={=A29587_4361_54590_57445:RowProductId}; QuantitadeProduto={=A29587_4361_54590_57445:RowQuantity}; ValorProduto={=A29587_4361_54590_57445:RowPriceAccount}
            - «ADICIONAR TIRAGEM» — Inicia o BizProc 2940 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A36906_5764_45181_85043:ItemId}; parâmetros: 
    - Comentário na linha do tempo: «Boas notícias! 🚀 O item já foi encaminhado para o setor de Artes (fechamento da OS) 🎨 e para o setor de Compras 🛒. Faremos a aquisição levando em conta a sua sugestão de fornecedor principal! 😉✨ ⏎  ⏎ …»
    - Mensagem no chat de Alê (Chatbot) para {Responsável}: «Boas notícias! 🚀 O item já foi encaminhado para o setor de Artes (fechamento da OS) 🎨 e para o setor de Compras 🛒. Faremos a aquisição levando em conta a sua sugestão de fornecedor principal! 😉✨ ⏎  ⏎ ⚠️ Importante: A partir de agora, qualquer alteraç…»
    - Altera campos: «#AUTOMAÇÃO RODOU?»=Y
  - ramo «JA EXECUTOU» quando sempre (senão)


## Funil 1722 · ⚡ Visão 360º | Item

Tela: https://promobrindes.bitrix24.com.br/crm/type/2054/automation/1722/

Sem robô e sem gatilho (17 etapas: Pedido | Emitido → Cotação | Compras → Compro | Pronta Entrega → Transporte | Externo → Transporte | Interno → Triagem → Fabricação | Fornecedor → Armazenado → Gravação | Interna → Gravação | Externa → Manuseio → Expedição → Transporte | Cliente → Entregue → Pendência → Bem sucedido → Mal sucedido).
