# Robôs e gatilhos — Prensa Térmica (entityTypeId 1970)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 12 funis · 12 com robô ou gatilho · 222 robôs/ações · 0 gatilhos.


## Funil 1132 · Planejamento | Prensa Térmica

Tela: https://promobrindes.bitrix24.com.br/crm/type/1970/automation/1132/

9 etapas · 112 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1970_1132:PREPARATION`)

Modelo **4086** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 56 ações, 1 desligadas. Variáveis: Hora.
- Chama webhook https://n8n.atomicabr.com.br/webhook-test/Buscar-DataeHora-Agendamento-Silk?ID-SPA=***&DATA-HORAAGENDAMENTO=*** **[DESLIGADO]**
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «Condição»
      - ramo «PRT-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA PRT-01» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1134; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | P…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-01»
          - «OBTER ´PRODUTOS PRT-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «PRT-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA PRT-02» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1136; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | P…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-02»
          - «OBTER ´PRODUTOS PRT-02» — Lê linha de produto {=A40094_9105_13672_71471:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A30181_29925_95671_9405:ItemId}; parâmetros: IDProduto={=A34803_46536_1550_86959:RowProductId}; QtaProduto={=A34803_46536_1550_86959:RowQuantity}; PrecoProduto={=A34803_46536_1550_86959:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A30181_29925_95671_9405:ItemId}
      - ramo «PRT-03» quando «STUDIO | SILK | TÊXTIL» = «PRT-03»
        - «CRIAR SPA PRT-03» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1138; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | P…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-03»
          - «OBTER ´PRODUTOS PRT-03» — Lê linha de produto {=A57560_39996_42681_21204:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A19211_25422_90422_72954:ItemId}; parâmetros: IDProduto={=A2209_33645_43018_31638:RowProductId}; QtaProduto={=A2209_33645_43018_31638:RowQuantity}; PrecoProduto={=A2209_33645_43018_31638:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A19211_25422_90422_72954:ItemId}
      - ramo «PRT-04» quando «STUDIO | SILK | TÊXTIL» = «PRT-04»
        - «CRIAR SPA PRT-04» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1140; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | P…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-04»
          - «OBTER ´PRODUTOS PRT-04» — Lê linha de produto {=A70313_64443_3497_26336:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A98334_50196_2355_26092:ItemId}; parâmetros: IDProduto={=A27118_23219_42989_66062:RowProductId}; QtaProduto={=A27118_23219_42989_66062:RowQuantity}; PrecoProduto={=A27118_23219_42989_66062:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A98334_50196_2355_26092:ItemId}
      - ramo «PRT-05» quando «STUDIO | SILK | TÊXTIL» = «PRT-05»
        - «CRIAR SPA PRT-05» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1142; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | P…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-05»
          - «OBTER ´PRODUTOS PRT-05» — Lê linha de produto {=A1103_6446_59922_46178:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A70260_38871_49624_29363:ItemId}; parâmetros: IDProduto={=A68722_21954_85697_76672:RowProductId}; QtaProduto={=A68722_21954_85697_76672:RowQuantity}; PrecoProduto={=A68722_21954_85697_76672:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A70260_38871_49624_29363:ItemId}
      - ramo «PRT-06» quando «STUDIO | SILK | TÊXTIL» = «PRT-06»
        - «CRIAR SPA PRT-06» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1144; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | P…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-06»
          - «OBTER ´PRODUTOS PRT-06» — Lê linha de produto {=A53752_83713_20191_94473:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A12551_31123_41878_68457:ItemId}; parâmetros: IDProduto={=A73973_76392_42757_38644:RowProductId}; QtaProduto={=A73973_76392_42757_38644:RowQuantity}; PrecoProduto={=A73973_76392_42757_38644:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A12551_31123_41878_68457:ItemId}
      - ramo «PRT-07» quando «STUDIO | SILK | TÊXTIL» = «PRT-07»
        - «CRIAR SPA PRT-07» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1146; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | P…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-07»
          - «OBTER ´PRODUTOS PRT-07» — Lê linha de produto {=A88480_57114_27911_22157:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A82790_74031_20069_16297:ItemId}; parâmetros: IDProduto={=A82515_92163_8981_59360:RowProductId}; QtaProduto={=A82515_92163_8981_59360:RowQuantity}; PrecoProduto={=A82515_92163_8981_59360:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A82790_74031_20069_16297:ItemId}
      - ramo «PRT-08» quando «STUDIO | SILK | TÊXTIL» = «PRT-08»
        - «CRIAR SPA PRT-08» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1148; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | P…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-08»
          - «OBTER ´PRODUTOS PRT-08» — Lê linha de produto {=A86189_54249_71740_79330:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A62728_13931_92656_33559:ItemId}; parâmetros: IDProduto={=A74071_87127_58695_61120:RowProductId}; QtaProduto={=A74071_87127_58695_61120:RowQuantity}; PrecoProduto={=A74071_87127_58695_61120:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A62728_13931_92656_33559:ItemId}
      - ramo «PRT-09» quando «STUDIO | SILK | TÊXTIL» = «PRT-09»
        - «CRIAR SPA PRT-09» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1150; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | P…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-09»
          - «OBTER ´PRODUTOS PRT-09» — Lê linha de produto {=A35027_49574_99566_15454:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A61830_45566_70651_35763:ItemId}; parâmetros: IDProduto={=A46365_6975_78876_64716:RowProductId}; QtaProduto={=A46365_6975_78876_64716:RowQuantity}; PrecoProduto={=A46365_6975_78876_64716:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A61830_45566_70651_35763:ItemId}
      - ramo «PRT-10» quando «STUDIO | SILK | TÊXTIL» = «PRT-10»
        - «CRIAR SPA PRT-10» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1152; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | P…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-10»
          - «OBTER ´PRODUTOS PRT-10» — Lê linha de produto {=A77984_97791_96659_88928:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A95424_64154_95985_76782:ItemId}; parâmetros: IDProduto={=A79211_96264_16460_14240:RowProductId}; QtaProduto={=A79211_96264_16460_14240:RowQuantity}; PrecoProduto={=A79211_96264_16460_14240:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A95424_64154_95985_76782:ItemId}
      - ramo «PRT-11» quando «STUDIO | SILK | TÊXTIL» = «PRT-11»
        - «CRIAR SPA PRT-11» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1154; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | P…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-11»
          - «OBTER ´PRODUTOS PRT-11» — Lê linha de produto {=A88920_6550_31279_30718:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A785_11039_48373_84466:ItemId}; parâmetros: IDProduto={=A66773_38650_68227_6028:RowProductId}; QtaProduto={=A66773_38650_68227_6028:RowQuantity}; PrecoProduto={=A66773_38650_68227_6028:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A785_11039_48373_84466:ItemId}
      - ramo «SEM STUDIO» quando sempre (senão)
  - ramo «AGENDADO» quando sempre (senão)

### Etapa «⚡ Gravação Urgente» (`DT1970_1132:UC_CR2AV0`)

Modelo **4088** «⚡ GRAVAÇÃO URGENTE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 56 ações, 1 desligadas. Variáveis: Hora.
- Chama webhook https://n8n.atomicabr.com.br/webhook-test/Buscar-DataeHora-Agendamento-Silk?ID-SPA=***&DATA-HORAAGENDAMENTO=*** **[DESLIGADO]**
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «Condição»
      - ramo «PRT-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA PRT-01» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1134; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | PEDI…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-01»
          - «OBTER ´PRODUTOS PRT-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «PRT-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA PRT-02» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1136; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | PEDI…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-02»
          - «OBTER ´PRODUTOS PRT-02» — Lê linha de produto {=A40094_9105_13672_71471:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A30181_29925_95671_9405:ItemId}; parâmetros: IDProduto={=A34803_46536_1550_86959:RowProductId}; QtaProduto={=A34803_46536_1550_86959:RowQuantity}; PrecoProduto={=A34803_46536_1550_86959:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A30181_29925_95671_9405:ItemId}
      - ramo «PRT-03» quando «STUDIO | SILK | TÊXTIL» = «PRT-03»
        - «CRIAR SPA PRT-03» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1138; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | PEDI…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-03»
          - «OBTER ´PRODUTOS PRT-03» — Lê linha de produto {=A57560_39996_42681_21204:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A19211_25422_90422_72954:ItemId}; parâmetros: IDProduto={=A2209_33645_43018_31638:RowProductId}; QtaProduto={=A2209_33645_43018_31638:RowQuantity}; PrecoProduto={=A2209_33645_43018_31638:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A19211_25422_90422_72954:ItemId}
      - ramo «PRT-04» quando «STUDIO | SILK | TÊXTIL» = «PRT-04»
        - «CRIAR SPA PRT-04» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1140; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | PEDI…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-04»
          - «OBTER ´PRODUTOS PRT-04» — Lê linha de produto {=A70313_64443_3497_26336:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A98334_50196_2355_26092:ItemId}; parâmetros: IDProduto={=A27118_23219_42989_66062:RowProductId}; QtaProduto={=A27118_23219_42989_66062:RowQuantity}; PrecoProduto={=A27118_23219_42989_66062:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A98334_50196_2355_26092:ItemId}
      - ramo «PRT-05» quando «STUDIO | SILK | TÊXTIL» = «PRT-05»
        - «CRIAR SPA PRT-05» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1142; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | PEDI…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-05»
          - «OBTER ´PRODUTOS PRT-05» — Lê linha de produto {=A1103_6446_59922_46178:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A85899_46305_69658_2455:ItemId}; parâmetros: IDProduto={=A68722_21954_85697_76672:RowProductId}; QtaProduto={=A68722_21954_85697_76672:RowQuantity}; PrecoProduto={=A68722_21954_85697_76672:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A85899_46305_69658_2455:ItemId}
      - ramo «PRT-06» quando «STUDIO | SILK | TÊXTIL» = «PRT-06»
        - «CRIAR SPA PRT-06» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1144; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | PEDI…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-06»
          - «OBTER ´PRODUTOS PRT-06» — Lê linha de produto {=A53752_83713_20191_94473:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A12551_31123_41878_68457:ItemId}; parâmetros: IDProduto={=A73973_76392_42757_38644:RowProductId}; QtaProduto={=A73973_76392_42757_38644:RowQuantity}; PrecoProduto={=A73973_76392_42757_38644:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A12551_31123_41878_68457:ItemId}
      - ramo «PRT-07» quando «STUDIO | SILK | TÊXTIL» = «PRT-07»
        - «CRIAR SPA PRT-07» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1146; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | PEDI…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-07»
          - «OBTER ´PRODUTOS PRT-07» — Lê linha de produto {=A88480_57114_27911_22157:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A82790_74031_20069_16297:ItemId}; parâmetros: IDProduto={=A82515_92163_8981_59360:RowProductId}; QtaProduto={=A82515_92163_8981_59360:RowQuantity}; PrecoProduto={=A82515_92163_8981_59360:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A82790_74031_20069_16297:ItemId}
      - ramo «PRT-08» quando «STUDIO | SILK | TÊXTIL» = «PRT-08»
        - «CRIAR SPA PRT-08» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1148; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | PEDI…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-08»
          - «OBTER ´PRODUTOS PRT-08» — Lê linha de produto {=A86189_54249_71740_79330:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A62728_13931_92656_33559:ItemId}; parâmetros: IDProduto={=A74071_87127_58695_61120:RowProductId}; QtaProduto={=A74071_87127_58695_61120:RowQuantity}; PrecoProduto={=A74071_87127_58695_61120:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A62728_13931_92656_33559:ItemId}
      - ramo «PRT-09» quando «STUDIO | SILK | TÊXTIL» = «PRT-09»
        - «CRIAR SPA PRT-09» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1150; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | PEDI…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-09»
          - «OBTER ´PRODUTOS PRT-09» — Lê linha de produto {=A35027_49574_99566_15454:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A61830_45566_70651_35763:ItemId}; parâmetros: IDProduto={=A46365_6975_78876_64716:RowProductId}; QtaProduto={=A46365_6975_78876_64716:RowQuantity}; PrecoProduto={=A46365_6975_78876_64716:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A61830_45566_70651_35763:ItemId}
      - ramo «PRT-10» quando «STUDIO | SILK | TÊXTIL» = «PRT-10»
        - «CRIAR SPA PRT-10» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1152; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | PEDI…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-10»
          - «OBTER ´PRODUTOS PRT-10» — Lê linha de produto {=A77984_97791_96659_88928:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A95424_64154_95985_76782:ItemId}; parâmetros: IDProduto={=A79211_96264_16460_14240:RowProductId}; QtaProduto={=A79211_96264_16460_14240:RowQuantity}; PrecoProduto={=A79211_96264_16460_14240:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A95424_64154_95985_76782:ItemId}
      - ramo «PRT-11» quando «STUDIO | SILK | TÊXTIL» = «PRT-11»
        - «CRIAR SPA PRT-11» — Cria item em «Prensa Térmica» (1970); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1154; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP ¦ APROVADO»}; «ATENÇÃO!»={«ATENÇÃO!»}; «DATA ENTREGA | PEDI…
        - Para cada item de Document PRODUCT_IDS «PRODUTO PRT-11»
          - «OBTER ´PRODUTOS PRT-11» — Lê linha de produto {=A88920_6550_31279_30718:Value}
          - Inicia o BizProc 4102 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A785_11039_48373_84466:ItemId}; parâmetros: IDProduto={=A66773_38650_68227_6028:RowProductId}; QtaProduto={=A66773_38650_68227_6028:RowQuantity}; PrecoProduto={=A66773_38650_68227_6028:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A785_11039_48373_84466:ItemId}
      - ramo «SEM STUDIO» quando sempre (senão)
  - ramo «AGENDADO» quando sempre (senão)


## Funil 1134 · Studio | PRT-01

Tela: https://promobrindes.bitrix24.com.br/crm/type/1970/automation/1134/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1970_1134:NEW`)

Modelo **4108** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1970_1134:UC_9KJOTG`)

Modelo **4116** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Prensa Térmica» (1970) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1136 · Studio | PRT-02

Tela: https://promobrindes.bitrix24.com.br/crm/type/1970/automation/1136/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1970_1136:NEW`)

Modelo **4126** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1970_1136:UC_5OMT9L`)

Modelo **4134** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Prensa Térmica» (1970) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1138 · Studio | PRT-03

Tela: https://promobrindes.bitrix24.com.br/crm/type/1970/automation/1138/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1970_1138:NEW`)

Modelo **4142** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1970_1138:UC_IP35YX`)

Modelo **4150** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Prensa Térmica» (1970) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1140 · Studio | PRT-04

Tela: https://promobrindes.bitrix24.com.br/crm/type/1970/automation/1140/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1970_1140:NEW`)

Modelo **4158** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1970_1140:UC_EZ5EC9`)

Modelo **4166** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Prensa Térmica» (1970) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1142 · Studio | PRT-05

Tela: https://promobrindes.bitrix24.com.br/crm/type/1970/automation/1142/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1970_1142:NEW`)

Modelo **4174** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1970_1142:UC_QIKCHS`)

Modelo **4182** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Prensa Térmica» (1970) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1144 · Studio | PRT-06

Tela: https://promobrindes.bitrix24.com.br/crm/type/1970/automation/1144/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1970_1144:NEW`)

Modelo **4190** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1970_1144:UC_34Z086`)

Modelo **4198** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Prensa Térmica» (1970) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1146 · Studio | PRT-07

Tela: https://promobrindes.bitrix24.com.br/crm/type/1970/automation/1146/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1970_1146:NEW`)

Modelo **4206** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1970_1146:UC_DPZ90O`)

Modelo **4214** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Prensa Térmica» (1970) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1148 · Studio | PRT-08

Tela: https://promobrindes.bitrix24.com.br/crm/type/1970/automation/1148/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1970_1148:NEW`)

Modelo **4222** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1970_1148:UC_Z19YKP`)

Modelo **4230** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Prensa Térmica» (1970) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1150 · Studio | PRT-09

Tela: https://promobrindes.bitrix24.com.br/crm/type/1970/automation/1150/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1970_1150:NEW`)

Modelo **4238** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1970_1150:UC_JZJP4W`)

Modelo **4246** «Modelo de automação (DT1970_1150:UC_JZJP4W)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Prensa Térmica» (1970) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1152 · Studio | PRT-10

Tela: https://promobrindes.bitrix24.com.br/crm/type/1970/automation/1152/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1970_1152:NEW`)

Modelo **4254** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1970_1152:UC_EIWTZ7`)

Modelo **4262** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Prensa Térmica» (1970) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1154 · Studio | PRT-11

Tela: https://promobrindes.bitrix24.com.br/crm/type/1970/automation/1154/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1970_1154:NEW`)

Modelo **4270** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1970_1154:UC_FMWF2F`)

Modelo **4278** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Prensa Térmica» (1970) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)
