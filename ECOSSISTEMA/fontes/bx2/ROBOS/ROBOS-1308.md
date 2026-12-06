# Robôs e gatilhos — Tampografia (entityTypeId 1308)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 5 funis · 5 com robô ou gatilho · 80 robôs/ações · 0 gatilhos.


## Funil 274 · Studio | TP01

Tela: https://promobrindes.bitrix24.com.br/crm/type/1308/automation/274/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1308_274:NEW`)

Modelo **3974** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1308_274:UC_XVCE7W`)

Modelo **3982** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Tampografia» (1308) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1120 · Studio | TP02

Tela: https://promobrindes.bitrix24.com.br/crm/type/1308/automation/1120/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1308_1120:NEW`)

Modelo **3992** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1308_1120:UC_LMJNBJ`)

Modelo **4000** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Tampografia» (1308) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1122 · Studio | TP03

Tela: https://promobrindes.bitrix24.com.br/crm/type/1308/automation/1122/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1308_1122:NEW`)

Modelo **4008** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1308_1122:UC_GCNTT8`)

Modelo **4016** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Tampografia» (1308) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1124 · Studio | TP04

Tela: https://promobrindes.bitrix24.com.br/crm/type/1308/automation/1124/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1308_1124:NEW`)

Modelo **4024** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1308_1124:UC_F7J3R6`)

Modelo **4032** «Modelo de automação (DT1308_1124:UC_F7J3R6)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Tampografia» (1308) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1126 · ✅ Planejamento | Tampografia

Tela: https://promobrindes.bitrix24.com.br/crm/type/1308/automation/1126/

9 etapas · 40 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1308_1126:CLIENT`)

Modelo **3952** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 20 ações, 0 desligadas. Variáveis: Hora.
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «STUDIO»
      - ramo «TP-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA TP-01» — Cria item em «Tampografia» (1308); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=274; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA}; «ARTE IGUAL | PEDIDO ANTERIOR»={«…
        - Para cada item de Document PRODUCT_IDS «PRODUTO TP-01»
          - «OBTER ´PRODUTOS TP-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 3968 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «TP-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA TP-02» — Cria item em «Tampografia» (1308); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1120; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA}; «ARTE IGUAL | PEDIDO ANTERIOR»={…
        - Para cada item de Document PRODUCT_IDS «PRODUTO TP-02»
          - «OBTER ´PRODUTOS TP-02» — Lê linha de produto {=A19255_26343_44242_86054:Value}
          - Inicia o BizProc 3968 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A83546_68027_59208_42409:ItemId}; parâmetros: IDProduto={=A76652_56054_64192_74886:RowProductId}; QtaProduto={=A76652_56054_64192_74886:RowQuantity}; PrecoProduto={=A76652_56054_64192_74886:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A83546_68027_59208_42409:ItemId}
      - ramo «TP-03» quando «STUDIO | SILK | TÊXTIL» = «PRT-03»
        - «CRIAR SPA TP-03» — Cria item em «Tampografia» (1308); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1122; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA}; «ARTE IGUAL | PEDIDO ANTERIOR»={…
        - Para cada item de Document PRODUCT_IDS «PRODUTO TP-03»
          - «OBTER ´PRODUTOS TP-03» — Lê linha de produto {=A23433_76482_30091_70155:Value}
          - Inicia o BizProc 3968 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A64012_57190_75520_35346:ItemId}; parâmetros: IDProduto={=A50124_85787_64923_69869:RowProductId}; QtaProduto={=A50124_85787_64923_69869:RowQuantity}; PrecoProduto={=A50124_85787_64923_69869:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A64012_57190_75520_35346:ItemId}
      - ramo «TP-04» quando «STUDIO | SILK | TÊXTIL» = «PRT-04»
        - «CRIAR SPA TP-04» — Cria item em «Tampografia» (1308); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1124; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA}; «ARTE IGUAL | PEDIDO ANTERIOR»={…
        - Para cada item de Document PRODUCT_IDS «PRODUTO TP-04»
          - «OBTER ´PRODUTOS TP-04» — Lê linha de produto {=A61307_95479_67597_96057:Value}
          - Inicia o BizProc 3968 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A35755_67781_89062_66485:ItemId}; parâmetros: IDProduto={=A86889_61373_60221_72703:RowProductId}; QtaProduto={=A86889_61373_60221_72703:RowQuantity}; PrecoProduto={=A86889_61373_60221_72703:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A35755_67781_89062_66485:ItemId}
  - ramo «AGENDADO» quando sempre (senão)

### Etapa «⚡ Gravação Urgente» (`DT1308_1126:UC_SOO79T`)

Modelo **3954** «⚡ GRAVAÇÃO URGENTE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 20 ações, 0 desligadas. Variáveis: Hora.
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «STUDIO»
      - ramo «TP-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA TP-01» — Cria item em «Tampografia» (1308); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=274; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA}; «ARTE IGUAL | PEDIDO ANTERIOR»={«ART…
        - Para cada item de Document PRODUCT_IDS «PRODUTO TP-01»
          - «OBTER ´PRODUTOS TP-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 3968 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «TP-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA TP-02» — Cria item em «Tampografia» (1308); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1120; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA}; «ARTE IGUAL | PEDIDO ANTERIOR»={«AR…
        - Para cada item de Document PRODUCT_IDS «PRODUTO TP-02»
          - «OBTER ´PRODUTOS TP-02» — Lê linha de produto {=A19255_26343_44242_86054:Value}
          - Inicia o BizProc 3968 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A83546_68027_59208_42409:ItemId}; parâmetros: IDProduto={=A76652_56054_64192_74886:RowProductId}; QtaProduto={=A76652_56054_64192_74886:RowQuantity}; PrecoProduto={=A76652_56054_64192_74886:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A83546_68027_59208_42409:ItemId}
      - ramo «TP-03» quando «STUDIO | SILK | TÊXTIL» = «PRT-03»
        - «CRIAR SPA TP-03» — Cria item em «Tampografia» (1308); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1122; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA}; «ARTE IGUAL | PEDIDO ANTERIOR»={«AR…
        - Para cada item de Document PRODUCT_IDS «PRODUTO TP-03»
          - «OBTER ´PRODUTOS TP-03» — Lê linha de produto {=A23433_76482_30091_70155:Value}
          - Inicia o BizProc 3968 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A64012_57190_75520_35346:ItemId}; parâmetros: IDProduto={=A50124_85787_64923_69869:RowProductId}; QtaProduto={=A50124_85787_64923_69869:RowQuantity}; PrecoProduto={=A50124_85787_64923_69869:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A64012_57190_75520_35346:ItemId}
      - ramo «TP-04» quando «STUDIO | SILK | TÊXTIL» = «PRT-04»
        - «CRIAR SPA TP-04» — Cria item em «Tampografia» (1308); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1124; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA}; «ARTE IGUAL | PEDIDO ANTERIOR»={«AR…
        - Para cada item de Document PRODUCT_IDS «PRODUTO TP-04»
          - «OBTER ´PRODUTOS TP-04» — Lê linha de produto {=A61307_95479_67597_96057:Value}
          - Inicia o BizProc 3968 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A35755_67781_89062_66485:ItemId}; parâmetros: IDProduto={=A86889_61373_60221_72703:RowProductId}; QtaProduto={=A86889_61373_60221_72703:RowQuantity}; PrecoProduto={=A86889_61373_60221_72703:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A35755_67781_89062_66485:ItemId}
  - ramo «AGENDADO» quando sempre (senão)
