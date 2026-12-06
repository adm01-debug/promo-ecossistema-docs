# Robôs e gatilhos — Laser | UV (entityTypeId 1292)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 2 funis · 2 com robô ou gatilho · 20 robôs/ações · 0 gatilhos.


## Funil 266 · Studio | LUV01

Tela: https://promobrindes.bitrix24.com.br/crm/type/1292/automation/266/

8 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1292_266:NEW`)

Modelo **3926** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- bloco «AGENDAMENTO STUDIO»
  - «Configurar Nome de Status» — Texto de status: «Pausado ate {«AGENDAMENTO ¦ STUDIO»}»
  - «Pausar Execução» — Espera até {«AGENDAMENTO ¦ STUDIO»}
  - Move para a etapa «✳ Gravação Diária»

### Etapa «⚠ Aprovação | Peça Piloto» (`DT1292_266:UC_RU64UX`)

Modelo **3934** «⚠ APROVAÇÃO | PEÇA PILOTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «FOTO PILOTO ENVIADA»
  - ramo «NÃO ENVIADA» quando «#AUTOMAÇÃO | FOTO PILOTO ENVIADA» = N
    - **SE** «APROVAÇÃO ¦ PEÇA PILOTO»
      - ramo «TEM PEÇA PILOTO» quando «APROVAÇÃO | PEÇA PILOTO» !empty (vazio)
        - Atualiza item em «Laser | UV» (1292) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Etapa=«⚠ Aprovação ¦ Peça Piloto»
        - «APROVACAO » — Cria chat em grupo «{Título}» com Departamento - Tecnologia, {«VENDEDOR»}, Compras01, Deive Silva (Coordenação - Gravação), Matheus Santos (Coordenação - Arte - Final), {«RESPONSÁVEL ¦ GRAVAÇÃO»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Aprovacao-Peca-Piloto?ID-SPA=***&TypeId=***&IDGRUPO=***
        - Altera campos: «#AUTOMAÇÃO | FOTO PILOTO ENVIADA»=Y
      - ramo «A ramificação de condições é complexa» quando (sem condição)
        - Comentário na linha do tempo: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a e…»
        - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ GRAVAÇÃO»}: «Ops! Faltou um detalhe... 🛑✋ ⏎  ⏎ Vi que o processo avançou, mas não encontrei a foto da peça piloto gravada. Sem ela, não conseguimos validar a qualidade. ⏎  ⏎ Por conta disso, voltei o card para a etapa anterior. 🔙 ⏎  ⏎ Pode anexar a foto lá rapidi…»
        - Move para a etapa «✅ Em Gravação»
  - ramo «JA ENVIADA» quando sempre (senão)


## Funil 1346 · Planejamento | Laser UV

Tela: https://promobrindes.bitrix24.com.br/crm/type/1292/automation/1346/

9 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «⏱ Material | Agendado» (`DT1292_1346:CLIENT`)

Modelo **3910** «⏱ MATERIAL | AGENDADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas. Variáveis: Hora.
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «STUDIO»
      - ramo «LUV-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA LUV-01» — Cria item em «Laser | UV» (1292); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=266; Etapa=«⏱ Material ¦ Agendado»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»=…
        - Para cada item de Document PRODUCT_IDS «PRODUTO LUV-01»
          - «OBTER ´PRODUTOS LUV-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 3942 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «SEM STUDIO» quando sempre (senão)
  - ramo «AGENDADO» quando sempre (senão)

### Etapa «⚡ Gravação Urgente» (`DT1292_1346:UC_7KFSCT`)

Modelo **3912** «⚡ GRAVAÇÃO URGENTE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas. Variáveis: Hora.
- **SE** «MATERIAL AGENDADO»
  - ramo «SEM AGENDAMENTO» quando «#AUTOMAÇÃO | MATERIAL AGENDADO» = N
    - **SE** «STUDIO»
      - ramo «LUV-01» quando «STUDIO | SILK | TÊXTIL» = «PRT-01»
        - «CRIAR SPA LUV-01» — Cria item em «Laser | UV» (1292); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=266; Etapa=«⚡ Gravação Urgente»; «#AUTOMAÇÃO | IDCARD ORIGINAL»={ID}; «AGENDAMENTO | STUDIO»={«AGENDAMENTO ¦ STUDIO»}; «ARQUIVO | FOTOLITO | SERIGRAFIA»={«ARQUIVO ¦ FOTOLITO ¦ SERIGRAFIA»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«A…
        - Para cada item de Document PRODUCT_IDS «PRODUTO LUV-01»
          - «OBTER ´PRODUTOS LUV-01» — Lê linha de produto {=A9194_84222_5654_71822:Value}
          - Inicia o BizProc 3942 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A59547_75510_40805_5965:ItemId}; parâmetros: IDProduto={=A53677_81783_77532_18529:RowProductId}; QtaProduto={=A53677_81783_77532_18529:RowQuantity}; PrecoProduto={=A53677_81783_77532_18529:RowPriceAccount}
        - Altera campos: «#AUTOMAÇÃO | MATERIAL AGENDADO»=Y; «#AUTOMAÇÃO | IDCARD STUDIOSILK»={=A59547_75510_40805_5965:ItemId}
      - ramo «SEM STUDIO» quando sempre (senão)
  - ramo «AGENDADO» quando sempre (senão)
