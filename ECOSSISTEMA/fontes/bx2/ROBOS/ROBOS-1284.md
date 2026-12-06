# Robôs e gatilhos — Fiber | Laser (entityTypeId 1284)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 7 funis · 5 com robô ou gatilho · 80 robôs/ações · 0 gatilhos.


## Funil 262 · Studio | FB01

Tela: https://promobrindes.bitrix24.com.br/crm/type/1284/automation/262/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1284_262:NEW`)

Modelo **1664** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1284_262:UC_L5LP1Z`)

Modelo **3778** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Fiber | Laser» (1284) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1078 · Studio | FB02

Tela: https://promobrindes.bitrix24.com.br/crm/type/1284/automation/1078/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1284_1078:NEW`)

Modelo **3782** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1284_1078:UC_P9W3F9`)

Modelo **3792** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Fiber | Laser» (1284) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1080 · Studio | FB03

Tela: https://promobrindes.bitrix24.com.br/crm/type/1284/automation/1080/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1284_1080:NEW`)

Modelo **3800** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1284_1080:UC_WY3NNV`)

Modelo **3810** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Fiber | Laser» (1284) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1082 · Studio | FB04

Tela: https://promobrindes.bitrix24.com.br/crm/type/1284/automation/1082/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1284_1082:NEW`)

Modelo **3818** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1284_1082:UC_8R88GT`)

Modelo **3828** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Fiber | Laser» (1284) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1112 · ✅ Planejamento | Fiber | Laser

Tela: https://promobrindes.bitrix24.com.br/crm/type/1284/automation/1112/

9 etapas · 40 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1284_1112:CLIENT`)

Modelo **3752** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 20 ações, 0 desligadas. Variáveis: Hora.
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «STUDIO»
      - ramo «FB-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA FB-01» — Cria item em «Fiber | Laser» (1284); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=262; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»=…
        - Para cada item de Document PRODUCT_IDS «PRODUTO FB-01»
          - «OBTER ´PRODUTOS FB-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 3766 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «FB-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA FB-02» — Cria item em «Fiber | Laser» (1284); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1078; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»…
        - Para cada item de Document PRODUCT_IDS «PRODUTO FB-02»
          - «OBTER ´PRODUTOS FB-02» — Lê linha de produto {=A19255_26343_44242_86054:Value}
          - Inicia o BizProc 3766 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A62515_59776_18591_91020:ItemId}; parâmetros: IDProduto={=A76652_56054_64192_74886:RowProductId}; QtaProduto={=A76652_56054_64192_74886:RowQuantity}; PrecoProduto={=A76652_56054_64192_74886:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A62515_59776_18591_91020:ItemId}
      - ramo «FB-03» quando «STUDIO | SILK | TÊXTIL» = «PRT-03»
        - «CRIAR SPA FB-03» — Cria item em «Fiber | Laser» (1284); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1080; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»…
        - Para cada item de Document PRODUCT_IDS «PRODUTO FB-03»
          - «OBTER ´PRODUTOS FB-03» — Lê linha de produto {=A23433_76482_30091_70155:Value}
          - Inicia o BizProc 3766 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A96383_22334_4465_68383:ItemId}; parâmetros: IDProduto={=A50124_85787_64923_69869:RowProductId}; QtaProduto={=A50124_85787_64923_69869:RowQuantity}; PrecoProduto={=A50124_85787_64923_69869:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A96383_22334_4465_68383:ItemId}
      - ramo «FB-04» quando «STUDIO | SILK | TÊXTIL» = «PRT-04»
        - «CRIAR SPA SVR-04» — Cria item em «Fiber | Laser» (1284); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1082; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»…
        - Para cada item de Document PRODUCT_IDS «PRODUTO FB-04»
          - «OBTER ´PRODUTOS FB-04» — Lê linha de produto {=A61307_95479_67597_96057:Value}
          - Inicia o BizProc 3766 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A39540_41163_59990_92810:ItemId}; parâmetros: IDProduto={=A86889_61373_60221_72703:RowProductId}; QtaProduto={=A86889_61373_60221_72703:RowQuantity}; PrecoProduto={=A86889_61373_60221_72703:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A39540_41163_59990_92810:ItemId}
  - ramo «AGENDADO» quando sempre (senão)

### Etapa «⚡ Gravação Urgente» (`DT1284_1112:UC_T2DJIP`)

Modelo **3756** «⚡ GRAVAÇÃO URGENTE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 20 ações, 0 desligadas. Variáveis: Hora.
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «STUDIO»
      - ramo «FB-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA SVR-01» — Cria item em «Fiber | Laser» (1284); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=262; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«A…
        - Para cada item de Document PRODUCT_IDS «PRODUTO FB-01»
          - «OBTER ´PRODUTOS FB-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 3766 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «FB-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA SVR-02» — Cria item em «Fiber | Laser» (1284); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1078; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«…
        - Para cada item de Document PRODUCT_IDS «PRODUTO FB-02»
          - «OBTER ´PRODUTOS FB-02» — Lê linha de produto {=A19255_26343_44242_86054:Value}
          - Inicia o BizProc 3766 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A62515_59776_18591_91020:ItemId}; parâmetros: IDProduto={=A76652_56054_64192_74886:RowProductId}; QtaProduto={=A76652_56054_64192_74886:RowQuantity}; PrecoProduto={=A76652_56054_64192_74886:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A62515_59776_18591_91020:ItemId}
      - ramo «FB-03» quando «STUDIO | SILK | TÊXTIL» = «PRT-03»
        - «CRIAR SPA SVR-03» — Cria item em «Fiber | Laser» (1284); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1080; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«…
        - Para cada item de Document PRODUCT_IDS «PRODUTO FB-03»
          - «OBTER ´PRODUTOS FB-03» — Lê linha de produto {=A23433_76482_30091_70155:Value}
          - Inicia o BizProc 3766 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A96383_22334_4465_68383:ItemId}; parâmetros: IDProduto={=A50124_85787_64923_69869:RowProductId}; QtaProduto={=A50124_85787_64923_69869:RowQuantity}; PrecoProduto={=A50124_85787_64923_69869:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A96383_22334_4465_68383:ItemId}
      - ramo «FB-04» quando «STUDIO | SILK | TÊXTIL» = «PRT-04»
        - «CRIAR SPA SVR-04» — Cria item em «Fiber | Laser» (1284); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1082; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«…
        - Para cada item de Document PRODUCT_IDS «PRODUTO FB-04»
          - «OBTER ´PRODUTOS FB-04» — Lê linha de produto {=A61307_95479_67597_96057:Value}
          - Inicia o BizProc 3766 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A39540_41163_59990_92810:ItemId}; parâmetros: IDProduto={=A86889_61373_60221_72703:RowProductId}; QtaProduto={=A86889_61373_60221_72703:RowQuantity}; PrecoProduto={=A86889_61373_60221_72703:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A39540_41163_59990_92810:ItemId}
  - ramo «AGENDADO» quando sempre (senão)


## Funil 1740 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/1284/automation/1740/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1742 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/1284/automation/1742/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
