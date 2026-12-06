# Robôs e gatilhos — Laser | CO2 (entityTypeId 1288)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 3 funis · 3 com robô ou gatilho · 40 robôs/ações · 0 gatilhos.


## Funil 264 · Studio | LC01

Tela: https://promobrindes.bitrix24.com.br/crm/type/1288/automation/264/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1288_264:NEW`)

Modelo **3860** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1288_264:UC_0Q8VWB`)

Modelo **3870** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Laser | CO2» (1288) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1086 · Studio | LC02

Tela: https://promobrindes.bitrix24.com.br/crm/type/1288/automation/1086/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1288_1086:NEW`)

Modelo **3880** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1288_1086:UC_0GEGW1`)

Modelo **3890** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Laser | CO2» (1288) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1344 · Planejamento | Laser CO2

Tela: https://promobrindes.bitrix24.com.br/crm/type/1288/automation/1344/

9 etapas · 20 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1288_1344:CLIENT`)

Modelo **3838** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 10 ações, 0 desligadas. Variáveis: Hora.
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «STUDIO»
      - ramo «LC-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA LC-01» — Cria item em «Laser | CO2» (1288); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=264; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»=…
        - Para cada item de Document PRODUCT_IDS «PRODUTO LC-01»
          - «OBTER ´PRODUTOS LC-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 3854 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «LC-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA LC-02» — Cria item em «Laser | CO2» (1288); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1086; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»…
        - Para cada item de Document PRODUCT_IDS «PRODUTO LC-02»
          - «OBTER ´PRODUTOS LC-02» — Lê linha de produto {=A19255_26343_44242_86054:Value}
          - Inicia o BizProc 3854 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A89983_47466_22413_27447:ItemId}; parâmetros: IDProduto={=A76652_56054_64192_74886:RowProductId}; QtaProduto={=A76652_56054_64192_74886:RowQuantity}; PrecoProduto={=A76652_56054_64192_74886:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A89983_47466_22413_27447:ItemId}
  - ramo «AGENDADO» quando sempre (senão)

### Etapa «⚡ Gravação Urgente» (`DT1288_1344:UC_RE4MK0`)

Modelo **3840** «⚡ GRAVAÇÃO URGENTE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 10 ações, 0 desligadas. Variáveis: Hora.
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «STUDIO»
      - ramo «LC-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA LC-01» — Cria item em «Laser | CO2» (1288); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=264; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«A…
        - Para cada item de Document PRODUCT_IDS «PRODUTO LC-01»
          - «OBTER ´PRODUTOS LC-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 3854 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «LC-02» quando «STUDIO | SILK | TÊXTIL» = «PRT-02»
        - «CRIAR SPA LC-02» — Cria item em «Laser | CO2» (1288); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1086; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«…
        - Para cada item de Document PRODUCT_IDS «PRODUTO LC-02»
          - «OBTER ´PRODUTOS LC-02» — Lê linha de produto {=A19255_26343_44242_86054:Value}
          - Inicia o BizProc 3854 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A89983_47466_22413_27447:ItemId}; parâmetros: IDProduto={=A76652_56054_64192_74886:RowProductId}; QtaProduto={=A76652_56054_64192_74886:RowQuantity}; PrecoProduto={=A76652_56054_64192_74886:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A89983_47466_22413_27447:ItemId}
  - ramo «AGENDADO» quando sempre (senão)
