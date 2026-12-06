# Robôs e gatilhos — Silk | Vinílico/UV | Rotativo (entityTypeId 1304)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 6 funis · 6 com robô ou gatilho · 101 robôs/ações · 0 gatilhos.


## Funil 272 · Studio | SVR01

Tela: https://promobrindes.bitrix24.com.br/crm/type/1304/automation/272/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1304_272:NEW`)

Modelo **3582** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1304_272:UC_2Q7BCZ`)

Modelo **3588** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Vinílico/UV | Rotativo» (1304) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1088 · Studio | SVR02

Tela: https://promobrindes.bitrix24.com.br/crm/type/1304/automation/1088/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1304_1088:NEW`)

Modelo **3632** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1304_1088:UC_M0CZ3A`)

Modelo **3642** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Vinílico/UV | Rotativo» (1304) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1090 · Studio | SVR03

Tela: https://promobrindes.bitrix24.com.br/crm/type/1304/automation/1090/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1304_1090:NEW`)

Modelo **3650** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1304_1090:UC_2A10OY`)

Modelo **3660** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Vinílico/UV | Rotativo» (1304) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1092 · Studio | SVR04

Tela: https://promobrindes.bitrix24.com.br/crm/type/1304/automation/1092/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1304_1092:NEW`)

Modelo **3668** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1304_1092:UC_UG4LX2`)

Modelo **3678** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Vinílico/UV | Rotativo» (1304) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1094 · Studio | SVR05

Tela: https://promobrindes.bitrix24.com.br/crm/type/1304/automation/1094/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1304_1094:NEW`)

Modelo **3686** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1304_1094:UC_QWGQ8U`)

Modelo **3696** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Silk | Vinílico/UV | Rotativo» (1304) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1110 · Planejamento | Silk | Vinílico/UV | Rotativo

Tela: https://promobrindes.bitrix24.com.br/crm/type/1304/automation/1110/

9 etapas · 51 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1304_1110:PREPARATION`)

Modelo **3614** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 26 ações, 1 desligadas. Variáveis: Hora.
- Chama webhook https://n8n.atomicabr.com.br/webhook-test/Buscar-DataeHora-Agendamento-Silk?ID-SPA=***&DATA-HORAAGENDAMENTO=*** **[DESLIGADO]**
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «STUDIO»
      - ramo «SVR-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA SVR-01» — Cria item em «Silk | Vinílico/UV | Rotativo» (1304); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=272; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«ARTE IGUAL ¦ PEDIDO ANTERIOR»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVP-01»
          - «OBTER ´PRODUTOS SVR-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 3606 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «SVR-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA SVR-02» — Cria item em «Silk | Vinílico/UV | Rotativo» (1304); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1088; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«ARTE IGUAL ¦ PEDIDO ANTERIOR»}; «ARTES | MOCKUP | APROVADO»={«ARTES …
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVR-02»
          - «OBTER ´PRODUTOS SVR-02» — Lê linha de produto {=A19255_26343_44242_86054:Value}
          - Inicia o BizProc 3606 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A62203_20406_42174_65154:ItemId}; parâmetros: IDProduto={=A76652_56054_64192_74886:RowProductId}; QtaProduto={=A76652_56054_64192_74886:RowQuantity}; PrecoProduto={=A76652_56054_64192_74886:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A62203_20406_42174_65154:ItemId}
      - ramo «SVR-03» quando «STUDIO | SILK | TÊXTIL» = «PRT-03»
        - «CRIAR SPA SVR-03» — Cria item em «Silk | Vinílico/UV | Rotativo» (1304); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1090; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«ARTE IGUAL ¦ PEDIDO ANTERIOR»}; «ARTES | MOCKUP | APROVADO»={«ARTES …
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVR-03»
          - «OBTER ´PRODUTOS SVR-03» — Lê linha de produto {=A23433_76482_30091_70155:Value}
          - Inicia o BizProc 3606 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A18142_38279_24836_26527:ItemId}; parâmetros: IDProduto={=A50124_85787_64923_69869:RowProductId}; QtaProduto={=A50124_85787_64923_69869:RowQuantity}; PrecoProduto={=A50124_85787_64923_69869:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A18142_38279_24836_26527:ItemId}
      - ramo «SVR-04» quando «STUDIO | SILK | TÊXTIL» = «PRT-04»
        - «CRIAR SPA SVR-04» — Cria item em «Silk | Vinílico/UV | Rotativo» (1304); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1092; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«ARTE IGUAL ¦ PEDIDO ANTERIOR»}; «ARTES | MOCKUP | APROVADO»={«ARTES …
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVR-04»
          - «OBTER ´PRODUTOS SVR-04» — Lê linha de produto {=A61307_95479_67597_96057:Value}
          - Inicia o BizProc 3606 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A3304_34520_690_37810:ItemId}; parâmetros: IDProduto={=A86889_61373_60221_72703:RowProductId}; QtaProduto={=A86889_61373_60221_72703:RowQuantity}; PrecoProduto={=A86889_61373_60221_72703:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A3304_34520_690_37810:ItemId}
      - ramo «SVR-05» quando «STUDIO | SILK | TÊXTIL» = «PRT-05»
        - «CRIAR SPA SVR-05» — Cria item em «Silk | Vinílico/UV | Rotativo» (1304); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1094; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«ARTE IGUAL ¦ PEDIDO ANTERIOR»}; «ARTES | MOCKUP | APROVADO»={«ARTES …
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVR-05»
          - «OBTER ´PRODUTOS SVR-05» — Lê linha de produto {=A77049_9227_12684_83591:Value}
          - Inicia o BizProc 3606 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A27568_39789_76768_50874:ItemId}; parâmetros: IDProduto={=A16337_61143_83007_24465:RowProductId}; QtaProduto={=A16337_61143_83007_24465:RowQuantity}; PrecoProduto={=A16337_61143_83007_24465:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A27568_39789_76768_50874:ItemId}
  - ramo «AGENDADO» quando sempre (senão)

### Etapa «⚡ Gravação Urgente» (`DT1304_1110:UC_NM6BVU`)

Modelo **3616** «⚡ GRAVAÇÃO URGENTE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 25 ações, 0 desligadas. Variáveis: Hora.
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «STUDIO»
      - ramo «SVR-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA SVR-01» — Cria item em «Silk | Vinílico/UV | Rotativo» (1304); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=272; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«ARTE IGUAL ¦ PEDIDO ANTERIOR»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MO…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVP-01»
          - «OBTER ´PRODUTOS SVR-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 3606 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «SVR-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA SVR-02» — Cria item em «Silk | Vinílico/UV | Rotativo» (1304); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1088; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«ARTE IGUAL ¦ PEDIDO ANTERIOR»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ M…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVR-02»
          - «OBTER ´PRODUTOS SVR-02» — Lê linha de produto {=A19255_26343_44242_86054:Value}
          - Inicia o BizProc 3606 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A62203_20406_42174_65154:ItemId}; parâmetros: IDProduto={=A76652_56054_64192_74886:RowProductId}; QtaProduto={=A76652_56054_64192_74886:RowQuantity}; PrecoProduto={=A76652_56054_64192_74886:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A62203_20406_42174_65154:ItemId}
      - ramo «SVR-03» quando «STUDIO | SILK | TÊXTIL» = «PRT-03»
        - «CRIAR SPA SVR-03» — Cria item em «Silk | Vinílico/UV | Rotativo» (1304); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1090; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«ARTE IGUAL ¦ PEDIDO ANTERIOR»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ M…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVR-03»
          - «OBTER ´PRODUTOS SVR-03» — Lê linha de produto {=A23433_76482_30091_70155:Value}
          - Inicia o BizProc 3606 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A18142_38279_24836_26527:ItemId}; parâmetros: IDProduto={=A50124_85787_64923_69869:RowProductId}; QtaProduto={=A50124_85787_64923_69869:RowQuantity}; PrecoProduto={=A50124_85787_64923_69869:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A18142_38279_24836_26527:ItemId}
      - ramo «SVR-04» quando «STUDIO | SILK | TÊXTIL» = «PRT-04»
        - «CRIAR SPA SVR-04» — Cria item em «Silk | Vinílico/UV | Rotativo» (1304); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1092; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«ARTE IGUAL ¦ PEDIDO ANTERIOR»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ M…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVR-04»
          - «OBTER ´PRODUTOS SVR-04» — Lê linha de produto {=A61307_95479_67597_96057:Value}
          - Inicia o BizProc 3606 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A3304_34520_690_37810:ItemId}; parâmetros: IDProduto={=A86889_61373_60221_72703:RowProductId}; QtaProduto={=A86889_61373_60221_72703:RowQuantity}; PrecoProduto={=A86889_61373_60221_72703:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A3304_34520_690_37810:ItemId}
      - ramo «SVR-05» quando «STUDIO | SILK | TÊXTIL» = «PRT-05»
        - «CRIAR SPA SVR-05» — Cria item em «Silk | Vinílico/UV | Rotativo» (1304); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1094; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«ARTE IGUAL ¦ PEDIDO ANTERIOR»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ M…
        - Para cada item de Document PRODUCT_IDS «PRODUTO SVR-05»
          - «OBTER ´PRODUTOS SVR-05» — Lê linha de produto {=A77049_9227_12684_83591:Value}
          - Inicia o BizProc 3606 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A27568_39789_76768_50874:ItemId}; parâmetros: IDProduto={=A16337_61143_83007_24465:RowProductId}; QtaProduto={=A16337_61143_83007_24465:RowQuantity}; PrecoProduto={=A16337_61143_83007_24465:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A27568_39789_76768_50874:ItemId}
  - ramo «AGENDADO» quando sempre (senão)
