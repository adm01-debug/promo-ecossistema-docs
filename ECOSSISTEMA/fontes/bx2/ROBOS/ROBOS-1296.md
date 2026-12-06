# Robôs e gatilhos — Silk | Têxtil (entityTypeId 1296)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 12 funis · 10 com robô ou gatilho · 181 robôs/ações · 0 gatilhos.


## Funil 268 · ✅ Planejamento | Silk | Têxtil

Tela: https://promobrindes.bitrix24.com.br/crm/type/1296/automation/268/

9 etapas · 91 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1296_268:UC_A8YP8J`)

Modelo **3300** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 46 ações, 1 desligadas. Variáveis: Hora.
- Chama webhook https://n8n.atomicabr.com.br/webhook-test/Buscar-DataeHora-Agendamento-Silk?ID-SPA=***&DATA-HORAAGENDAMENTO=*** **[DESLIGADO]**
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «Condição»
      - ramo «ST-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA ST-01» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=1660; Etapa=«⏱ Material ¦ Agendado»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STU…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-01»
          - «OBTER ´PRODUTOS ST-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «ST-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA ST-02» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=760; Etapa=«⏱ Material ¦ Agendado»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STUD…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-02»
          - «OBTER ´PRODUTOS ST-02» — Lê linha de produto {=A78424_99354_27890_95144:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A20668_79618_16904_15810:ItemId}; parâmetros: IDProduto={=A81764_84065_68218_68434:RowProductId}; QtaProduto={=A81764_84065_68218_68434:RowQuantity}; PrecoProduto={=A81764_84065_68218_68434:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A20668_79618_16904_15810:ItemId}
      - ramo «ST-03» quando «STUDIO | SILK | TÊXTIL» = «PRT-03»
        - «CRIAR SPA ST-03» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=762; Etapa=«⏱ Material ¦ Agendado»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STUD…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-03»
          - «OBTER ´PRODUTOS ST-03» — Lê linha de produto {=A17405_27800_88386_56738:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A96769_1626_80917_375:ItemId}; parâmetros: IDProduto={=A32233_82916_25685_18472:RowProductId}; QtaProduto={=A32233_82916_25685_18472:RowQuantity}; PrecoProduto={=A32233_82916_25685_18472:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A96769_1626_80917_375:ItemId}
      - ramo «ST-04» quando «STUDIO | SILK | TÊXTIL» = «PRT-04»
        - «CRIAR SPA ST-04» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=764; Etapa=«⏱ Material ¦ Agendado»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STUD…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-04»
          - «OBTER ´PRODUTOS ST-04» — Lê linha de produto {=A17405_27800_88386_56738:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A89636_14469_16998_67007:ItemId}; parâmetros: IDProduto={=A88928_21225_44199_75841:RowProductId}; QtaProduto={=A88928_21225_44199_75841:RowQuantity}; PrecoProduto={=A88928_21225_44199_75841:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A89636_14469_16998_67007:ItemId}
      - ramo «ST-05» quando «STUDIO | SILK | TÊXTIL» = «PRT-05»
        - «CRIAR SPA ST-05» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=1100; Etapa=«⏱ Material ¦ Agendado»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STU…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-05»
          - «OBTER ´PRODUTOS ST-05» — Lê linha de produto {=A17405_27800_88386_56738:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A28033_75124_95315_6492:ItemId}; parâmetros: IDProduto={=A32233_82916_25685_18472:RowProductId}; QtaProduto={=A32233_82916_25685_18472:RowQuantity}; PrecoProduto={=A32233_82916_25685_18472:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A28033_75124_95315_6492:ItemId}
      - ramo «ST-06» quando «STUDIO | SILK | TÊXTIL» = «PRT-06»
        - «CRIAR SPA ST-06» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=1102; Etapa=«⏱ Material ¦ Agendado»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STU…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-06»
          - «OBTER ´PRODUTOS ST-06» — Lê linha de produto {=A17405_27800_88386_56738:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A96769_1626_80917_375:ItemId}; parâmetros: IDProduto={=A32233_82916_25685_18472:RowProductId}; QtaProduto={=A32233_82916_25685_18472:RowQuantity}; PrecoProduto={=A32233_82916_25685_18472:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A96769_1626_80917_375:ItemId}
      - ramo «ST-07» quando «STUDIO | SILK | TÊXTIL» = «PRT-07»
        - «CRIAR SPA ST-07» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=1104; Etapa=«⏱ Material ¦ Agendado»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STU…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-07»
          - «OBTER ´PRODUTOS ST-07» — Lê linha de produto {=A17405_27800_88386_56738:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A19664_82854_83159_29514:ItemId}; parâmetros: IDProduto={=A32233_82916_25685_18472:RowProductId}; QtaProduto={=A32233_82916_25685_18472:RowQuantity}; PrecoProduto={=A32233_82916_25685_18472:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A19664_82854_83159_29514:ItemId}
      - ramo «ST-08» quando «STUDIO | SILK | TÊXTIL» = «PRT-08»
        - «CRIAR SPA ST-08» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=1106; Etapa=«⏱ Material ¦ Agendado»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STU…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-08»
          - «OBTER ´PRODUTOS ST-08» — Lê linha de produto {=A17405_27800_88386_56738:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A96769_1626_80917_375:ItemId}; parâmetros: IDProduto={=A32233_82916_25685_18472:RowProductId}; QtaProduto={=A32233_82916_25685_18472:RowQuantity}; PrecoProduto={=A32233_82916_25685_18472:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A96769_1626_80917_375:ItemId}
      - ramo «ST-09» quando «STUDIO | SILK | TÊXTIL» = «PRT-09»
        - «CRIAR SPA ST-09» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=1108; Etapa=«⏱ Material ¦ Agendado»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STU…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-09»
          - «OBTER ´PRODUTOS ST-09» — Lê linha de produto {=A17405_27800_88386_56738:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A96769_1626_80917_375:ItemId}; parâmetros: IDProduto={=A32233_82916_25685_18472:RowProductId}; QtaProduto={=A32233_82916_25685_18472:RowQuantity}; PrecoProduto={=A32233_82916_25685_18472:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A96769_1626_80917_375:ItemId}
  - ramo «AGENDADO» quando sempre (senão)

### Etapa «⚡ Gravação Urgente» (`DT1296_268:UC_60X2M4`)

Modelo **3302** «⚡ GRAVAÇÃO URGENTE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 45 ações, 0 desligadas.
- **SE** «MATERIAL URGENTE»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «Condição»
      - ramo «ST-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA ST-01» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=1660; Etapa=«⚡ Gravação Urgente»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STUDIO…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-01»
          - «OBTER ´PRODUTOS ST-01» — Lê linha de produto {=A9546_27770_87570_30378:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A35368_57693_73041_63892:ItemId}; parâmetros: IDProduto={=A19380_18426_86663_35847:RowProductId}; QtaProduto={=A19380_18426_86663_35847:RowQuantity}; PrecoProduto={=A19380_18426_86663_35847:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A35368_57693_73041_63892:ItemId}
      - ramo «ST-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA ST-02» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=760; Etapa=«⚡ Gravação Urgente»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STUDIO»…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-02»
          - «OBTER ´PRODUTOS ST-02» — Lê linha de produto {=A40061_1370_47458_92031:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A22707_20797_75801_75169:ItemId}; parâmetros: IDProduto={=A86479_26542_70436_99896:RowProductId}; QtaProduto={=A86479_26542_70436_99896:RowQuantity}; PrecoProduto={=A86479_26542_70436_99896:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A22707_20797_75801_75169:ItemId}
      - ramo «ST-03» quando «STUDIO | SILK | TÊXTIL» = «PRT-03»
        - «CRIAR SPA ST-03» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=762; Etapa=«⚡ Gravação Urgente»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STUDIO»…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-03»
          - «OBTER ´PRODUTOS ST-03» — Lê linha de produto {=A85464_99700_35232_43921:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A43308_57561_16564_52248:ItemId}; parâmetros: IDProduto={=A1071_6853_42249_79007:RowProductId}; QtaProduto={=A1071_6853_42249_79007:RowQuantity}; PrecoProduto={=A1071_6853_42249_79007:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A39226_45441_90295_35331:ItemId}
      - ramo «ST-04» quando «STUDIO | SILK | TÊXTIL» = «PRT-04»
        - «CRIAR SPA ST-04» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=764; Etapa=«⚡ Gravação Urgente»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STUDIO»…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-04»
          - «OBTER ´PRODUTOS ST-04» — Lê linha de produto {=A52374_56686_17055_89604:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A39226_45441_90295_35331:ItemId}; parâmetros: IDProduto={=A38534_12389_73769_82703:RowProductId}; QtaProduto={=A38534_12389_73769_82703:RowQuantity}; PrecoProduto={=A38534_12389_73769_82703:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A89636_14469_16998_67007:ItemId}
      - ramo «ST-05» quando «STUDIO | SILK | TÊXTIL» = «PRT-05»
        - «CRIAR SPA ST-05» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=1100; Etapa=«⚡ Gravação Urgente»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STUDIO…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-05»
          - «OBTER ´PRODUTOS ST-05» — Lê linha de produto {=A90159_49422_84016_63599:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A8115_5551_83480_46108:ItemId}; parâmetros: IDProduto={=A56112_94871_98640_13446:RowProductId}; QtaProduto={=A56112_94871_98640_13446:RowQuantity}; PrecoProduto={=A56112_94871_98640_13446:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A8115_5551_83480_46108:ItemId}
      - ramo «ST-06» quando «STUDIO | SILK | TÊXTIL» = «PRT-06»
        - «CRIAR SPA ST-06» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=1102; Etapa=«⚡ Gravação Urgente»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STUDIO…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-06»
          - «OBTER ´PRODUTOS ST-06» — Lê linha de produto {=A93753_818_73478_89647:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A34363_94921_64599_42912:ItemId}; parâmetros: IDProduto={=A24509_73046_37854_79538:RowProductId}; QtaProduto={=A24509_73046_37854_79538:RowQuantity}; PrecoProduto={=A24509_73046_37854_79538:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A34363_94921_64599_42912:ItemId}
      - ramo «ST-07» quando «STUDIO | SILK | TÊXTIL» = «PRT-07»
        - «CRIAR SPA ST-07» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=1104; Etapa=«⚡ Gravação Urgente»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STUDIO…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-07»
          - «OBTER ´PRODUTOS ST-07» — Lê linha de produto {=A80891_22862_86488_54183:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A5163_33999_24955_92370:ItemId}; parâmetros: IDProduto={=A89358_87468_22508_96326:RowProductId}; QtaProduto={=A89358_87468_22508_96326:RowQuantity}; PrecoProduto={=A89358_87468_22508_96326:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A5163_33999_24955_92370:ItemId}
      - ramo «ST-08» quando «STUDIO | SILK | TÊXTIL» = «PRT-08»
        - «CRIAR SPA ST-08» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=1106; Etapa=«⚡ Gravação Urgente»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STUDIO…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-08»
          - «OBTER ´PRODUTOS ST-08» — Lê linha de produto {=A49461_70016_53413_85617:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A69226_34157_3687_42422:ItemId}; parâmetros: IDProduto={=A24818_82748_36558_48251:RowProductId}; QtaProduto={=A24818_82748_36558_48251:RowQuantity}; PrecoProduto={=A24818_82748_36558_48251:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A69226_34157_3687_42422:ItemId}
      - ramo «ST-09» quando «STUDIO | SILK | TÊXTIL» = «PRT-09»
        - «CRIAR SPA ST-09» — Cria item em «Silk | Têxtil» (1296); campos: Título={Título}; Criado por=Deive Silva (Coordenação - Gravação); Responsável={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «Disponível para todos»=Y; Funil=1108; Etapa=«⚡ Gravação Urgente»; «STUDIO | SILK | TÊXTIL»={«STUDIO ¦ SILK ¦ TÊXTIL»}; «RESPONSÁVEL | GRAVAÇÃO»={«RESPONSÁVEL ¦ GRAVAÇÃO»}; «AGENDAMENTO | STUDIO…
        - Para cada item de Document PRODUCT_IDS «PRODUTO ST-09»
          - «OBTER ´PRODUTOS ST-09» — Lê linha de produto {=A94510_43231_45384_96626:Value}
          - Inicia o BizProc 3310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A31921_70870_82770_31160:ItemId}; parâmetros: IDProduto={=A80294_76180_78930_95210:RowProductId}; QtaProduto={=A80294_76180_78930_95210:RowQuantity}; PrecoProduto={=A80294_76180_78930_95210:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A31921_70870_82770_31160:ItemId}
  - ramo «AGENDADO» quando sempre (senão)


## Funil 760 · Studio | ST02

Tela: https://promobrindes.bitrix24.com.br/crm/type/1296/automation/760/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1296_760:NEW`)

Modelo **3336** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1296_760:UC_ETHM02`)

Modelo **3344** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Têxtil» (1296) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 762 · Studio | ST03

Tela: https://promobrindes.bitrix24.com.br/crm/type/1296/automation/762/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1296_762:NEW`)

Modelo **3352** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1296_762:UC_8PTZ2L`)

Modelo **3360** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Têxtil» (1296) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 764 · Studio | ST04

Tela: https://promobrindes.bitrix24.com.br/crm/type/1296/automation/764/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1296_764:NEW`)

Modelo **3370** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1296_764:UC_PTOZ4F`)

Modelo **3378** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Têxtil» (1296) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1100 · Studio | ST05

Tela: https://promobrindes.bitrix24.com.br/crm/type/1296/automation/1100/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1296_1100:NEW`)

Modelo **3386** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1296_1100:UC_D00P23`)

Modelo **3394** «Modelo de automação (DT1296_1100:UC_D00P23)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Têxtil» (1296) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1102 · Studio | ST06

Tela: https://promobrindes.bitrix24.com.br/crm/type/1296/automation/1102/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1296_1102:NEW`)

Modelo **3402** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1296_1102:UC_GGQ07M`)

Modelo **3410** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Têxtil» (1296) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1104 · Studio | ST07

Tela: https://promobrindes.bitrix24.com.br/crm/type/1296/automation/1104/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1296_1104:NEW`)

Modelo **3418** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1296_1104:UC_4ZYYI7`)

Modelo **3426** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Têxtil» (1296) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1106 · Studio | ST08

Tela: https://promobrindes.bitrix24.com.br/crm/type/1296/automation/1106/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1296_1106:NEW`)

Modelo **3434** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1296_1106:UC_UZ3G30`)

Modelo **3442** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Têxtil» (1296) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1108 · Studio | ST09

Tela: https://promobrindes.bitrix24.com.br/crm/type/1296/automation/1108/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1296_1108:NEW`)

Modelo **3450** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1296_1108:UC_ITAV5T`)

Modelo **3458** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Têxtil» (1296) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1660 · Studio | ST01

Tela: https://promobrindes.bitrix24.com.br/crm/type/1296/automation/1660/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1296_1660:NEW`)

Modelo **3312** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1296_1660:UC_CL0FBH`)

Modelo **3320** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Têxtil» (1296) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1664 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/1296/automation/1664/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → ⛔ Pendências).


## Funil 1690 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/1296/automation/1690/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → ⛔ Pendências).
