# Robôs e gatilhos — Silk | Vinílico/UV | Plano (entityTypeId 1300)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 6 funis · 6 com robô ou gatilho · 100 robôs/ações · 0 gatilhos.


## Funil 270 · Planejamento | Silk | Vinílico/UV | Plano

Tela: https://promobrindes.bitrix24.com.br/crm/type/1300/automation/270/

9 etapas · 50 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1300_270:PREPARATION`)

Modelo **3468** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 25 ações, 0 desligadas. Variáveis: Hora.
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «STUDIO»
      - ramo «SVP-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA SVP-01» — Cria item em «Silk | Vinílico/UV | Plano» (1300); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1114; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVP-01»
          - «OBTER ´PRODUTOS SVP-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 3484 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «SVP-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA SVP-02» — Cria item em «Silk | Vinílico/UV | Plano» (1300); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1116; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVP-02»
          - «OBTER ´PRODUTOS SVP-02» — Lê linha de produto {=A19255_26343_44242_86054:Value}
          - Inicia o BizProc 3484 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A76863_18560_19903_95076:ItemId}; parâmetros: IDProduto={=A76652_56054_64192_74886:RowProductId}; QtaProduto={=A76652_56054_64192_74886:RowQuantity}; PrecoProduto={=A76652_56054_64192_74886:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A76863_18560_19903_95076:ItemId}
      - ramo «SVP-03» quando «STUDIO | SILK | TÊXTIL» = «PRT-03»
        - «CRIAR SPA SVP-03» — Cria item em «Silk | Vinílico/UV | Plano» (1300); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1118; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVP-03»
          - «OBTER ´PRODUTOS SVP-03» — Lê linha de produto {=A23433_76482_30091_70155:Value}
          - Inicia o BizProc 3484 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A44866_83557_25807_93955:ItemId}; parâmetros: IDProduto={=A50124_85787_64923_69869:RowProductId}; QtaProduto={=A50124_85787_64923_69869:RowQuantity}; PrecoProduto={=A50124_85787_64923_69869:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A44866_83557_25807_93955:ItemId}
      - ramo «SVP-04» quando «STUDIO | SILK | TÊXTIL» = «PRT-04»
        - «CRIAR SPA SVP-04» — Cria item em «Silk | Vinílico/UV | Plano» (1300); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1340; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVP-04»
          - «OBTER ´PRODUTOS SVP-04» — Lê linha de produto {=A61307_95479_67597_96057:Value}
          - Inicia o BizProc 3484 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A23941_68349_48033_36669:ItemId}; parâmetros: IDProduto={=A86889_61373_60221_72703:RowProductId}; QtaProduto={=A86889_61373_60221_72703:RowQuantity}; PrecoProduto={=A86889_61373_60221_72703:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A23941_68349_48033_36669:ItemId}
      - ramo «SVP-05» quando «STUDIO | SILK | TÊXTIL» = «PRT-05»
        - «CRIAR SPA SVP-05» — Cria item em «Silk | Vinílico/UV | Plano» (1300); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1342; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVP-05»
          - «OBTER ´PRODUTOS SVP-05» — Lê linha de produto {=A77049_9227_12684_83591:Value}
          - Inicia o BizProc 3484 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A65313_37804_8323_16807:ItemId}; parâmetros: IDProduto={=A16337_61143_83007_24465:RowProductId}; QtaProduto={=A16337_61143_83007_24465:RowQuantity}; PrecoProduto={=A16337_61143_83007_24465:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A65313_37804_8323_16807:ItemId}
  - ramo «AGENDADO» quando sempre (senão)

### Etapa «⚡ Gravação Urgente» (`DT1300_270:CLIENT`)

Modelo **3470** «⚡ GRAVAÇÃO URGENTE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 25 ações, 0 desligadas.
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «STUDIO»
      - ramo «SVP-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA SVP-01» — Cria item em «Silk | Vinílico/UV | Plano» (1300); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1114; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVP-01»
          - «OBTER ´PRODUTOS SVP-01» — Lê linha de produto {=A6163_19602_95127_74041:Value}
          - Inicia o BizProc 3484 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A47213_20569_46416_892:ItemId}; parâmetros: IDProduto={=A81626_15314_60957_31089:RowProductId}; QtaProduto={=A81626_15314_60957_31089:RowQuantity}; PrecoProduto={=A81626_15314_60957_31089:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A47213_20569_46416_892:ItemId}
      - ramo «SVP-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA SVP-02» — Cria item em «Silk | Vinílico/UV | Plano» (1300); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1116; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVP-02»
          - «OBTER ´PRODUTOS SVP-02» — Lê linha de produto {=A75942_80209_50712_8108:Value}
          - Inicia o BizProc 3484 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A64004_75652_54752_96031:ItemId}; parâmetros: IDProduto={=A31999_13595_14677_51768:RowProductId}; QtaProduto={=A31999_13595_14677_51768:RowQuantity}; PrecoProduto={=A31999_13595_14677_51768:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»=	 ⏎ {=A64004_75652_54752_96031:ItemId}
      - ramo «SVP-03» quando «STUDIO | SILK | TÊXTIL» = «PRT-03»
        - «CRIAR SPA SVP-03» — Cria item em «Silk | Vinílico/UV | Plano» (1300); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1118; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVP-03»
          - «OBTER ´PRODUTOS SVP-03» — Lê linha de produto {=A461_7425_14406_70457:Value}
          - Inicia o BizProc 3484 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A41036_46521_86143_94943:ItemId}; parâmetros: IDProduto={=A54227_21309_53204_6851:RowProductId}; QtaProduto={=A54227_21309_53204_6851:RowQuantity}; PrecoProduto={=A54227_21309_53204_6851:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A41036_46521_86143_94943:ItemId}
      - ramo «SVP-04» quando «STUDIO | SILK | TÊXTIL» = «PRT-04»
        - «CRIAR SPA SVP-04» — Cria item em «Silk | Vinílico/UV | Plano» (1300); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1340; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVP-04»
          - «OBTER ´PRODUTOS SVP-04» — Lê linha de produto {=A53483_71507_36165_59689:Value}
          - Inicia o BizProc 3484 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A10093_7239_8754_72391:ItemId}; parâmetros: IDProduto={=A59844_79744_43872_17821:RowProductId}; QtaProduto={=A59844_79744_43872_17821:RowQuantity}; PrecoProduto={=A59844_79744_43872_17821:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A10093_7239_8754_72391:ItemId}
      - ramo «SVP-05» quando «STUDIO | SILK | TÊXTIL» = «PRT-05»
        - «CRIAR SPA SVP-05» — Cria item em «Silk | Vinílico/UV | Plano» (1300); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1342; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVP-05»
          - «OBTER ´PRODUTOS SVP-05» — Lê linha de produto {=A17552_43787_51041_98903:Value}
          - Inicia o BizProc 3484 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A61217_44672_97836_54454:ItemId}; parâmetros: IDProduto={=A10831_17325_36785_55645:RowProductId}; QtaProduto={=A10831_17325_36785_55645:RowQuantity}; PrecoProduto={=A10831_17325_36785_55645:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A61217_44672_97836_54454:ItemId}
  - ramo «AGENDADO» quando sempre (senão)


## Funil 1114 · Studio | SVP01

Tela: https://promobrindes.bitrix24.com.br/crm/type/1300/automation/1114/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1300_1114:NEW`)

Modelo **3490** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1300_1114:UC_ESZZNU`)

Modelo **3500** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Vinílico/UV | Plano» (1300) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1116 · Studio | SVP02

Tela: https://promobrindes.bitrix24.com.br/crm/type/1300/automation/1116/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1300_1116:NEW`)

Modelo **3510** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1300_1116:UC_JD3EWD`)

Modelo **3520** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Vinílico/UV | Plano» (1300) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1118 · Studio | SVP03

Tela: https://promobrindes.bitrix24.com.br/crm/type/1300/automation/1118/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1300_1118:NEW`)

Modelo **3528** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1300_1118:UC_11690C`)

Modelo **3538** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Vinílico/UV | Plano» (1300) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1340 · Studio | SVP04

Tela: https://promobrindes.bitrix24.com.br/crm/type/1300/automation/1340/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1300_1340:NEW`)

Modelo **3546** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1300_1340:UC_4N8P0T`)

Modelo **3556** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Vinílico/UV | Plano» (1300) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1342 · Studio | SVP05

Tela: https://promobrindes.bitrix24.com.br/crm/type/1300/automation/1342/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1300_1342:NEW`)

Modelo **3564** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1300_1342:UC_8RVYFN`)

Modelo **3574** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Vinílico/UV | Plano» (1300) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)
