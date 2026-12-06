# Robôs e gatilhos — Expedição | Entradas (entityTypeId 1502)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 3 funis · 1 com robô ou gatilho · 14 robôs/ações · 0 gatilhos.


## Funil 474 · ✅ Recebimento

Tela: https://promobrindes.bitrix24.com.br/crm/type/1502/automation/474/

7 etapas · 14 robôs/ações · 0 gatilhos.

### Etapa «⚠ Remessa Recebida | Conferência» (`DT1502_474:PREPARATION`)

Modelo **1530** «MATERIAL - RECEBIDO - CONFERÊNCIA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- **SE** «VOLUMES RECEBIDOS»
  - ramo «TEM VOLUME RECEBIDO?» quando «QTD. VOLUMES | RECEBIDOS» !empty (vazio)
    - Altera campos: «DATA/HORA | RECEBIMENTO | EXPEDIÇÃO»={=System:Now}
  - ramo «SEM VOLUME» quando sempre (senão)
    - Move para a etapa «⚡ Material Trânsito | Diário»

### Etapa «⚡ Enviado | Estoque / Triagem» (`DT1502_474:UC_58B5J5`)

Modelo **1534** «MATERIAL - ENVIADO - ESTOQUE E TRIAGEM» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 11 ações, 0 desligadas. Variáveis: Responsável pela Tarefa, Atrasa Fluxo.
- bloco «Tarefa de Fluxo»
  - «Responsável pela Tarefa» — Define variáveis: responsavel_pela_tarefa={«RESPONSÁVEL ¦ RECEBIMENTO ¦ ESTOQUE»}
  - em paralelo «Execução Paralela»
    - «Ler elemento» — ReviewActivity: ApproveType=all; Name=Confirmar o Recebimento - {Título}; Description=Confirmar o Recebimento - {Título} ⏎ ; StatusMessage=Concluído #PERCENT#% (#REVIEWED# of #TOTAL#); SetStatusMessage=Y; TaskButtonMessage=Conferido; CommentLabelMessage=Anotações; S…
    - «Confirmação de Recebimento = Sim» — Altera campos: «CONFIRMAÇÃO DE RECEBIMENTO»=Y
    - bloco «Atrasa Fluxo»
      - «Atrasa Fluxo» — Define variáveis: atrasa_fluxo=00000000000
      - «Atrasa Fluxo» — Define variáveis: atrasa_fluxo=00000000000
      - «Atrasa Fluxo» — Define variáveis: atrasa_fluxo=00000000000
      - «Atrasa Fluxo» — Define variáveis: atrasa_fluxo=00000000000
    - Mensagem no chat de Gabriel Junão Souza (Coordenação - Expedição - Entrada) para {=Variable:responsavel_pela_tarefa}: «✅ Chegou uma nova tarefa para você confirmar o recebimento! ⏎  ⏎ {Título} ⏎ 📦 Volumes: {«QTD. VOLUMES ¦ TRANSFERIDOS ¦ ESTOQUE»} ⏎ 📸 Foto do Material no box: [URL={=Document:UF_CRM_194_1764871933 > shortlink}/]Clique aqui para Ver a Foto![/URL] ⏎  ⏎ …»
- Mensagem no chat de Gabriel Junão Souza (Coordenação - Expedição - Entrada) para {=Variable:responsavel_pela_tarefa}: «Uhul! 🎉 Confirmação realizada com sucesso! ✅ ⏎  ⏎ {Título}  ⏎ 📦 Localização (Box): {«BOX ENTRADA ¦ ESTOQUE ¦ TRIAGEM»}  ⏎ 🔢 Quantidade de Volumes: {«QTD. VOLUMES ¦ TRANSFERIDOS ¦ ESTOQUE»} ⏎  ⏎ Tudo pronto por aqui! 🚀»
- Altera campos: «DATA/HORA | TRANSFERÊNCIA | ESTOQUE»={=System:Now}
- «Fase = Enviado para Estoque» — Move para a etapa «✅ Material Entregue | Estoque / Triagem»

### Etapa «✅ Material Entregue | Estoque / Triagem» (`DT1502_474:SUCCESS`, sucesso)

Modelo **1538** «ENVIADO PARA ESTOQUE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- «RECEBIMENTO ¦ ESTOQUE ⏎ » — Cria item em «Recebimento | Estoque» (2178); campos: Título={«FORNECEDOR»} ¦ {«ORDEM ¦ COMPRA»}; Responsável={«RESPONSÁVEL ¦ RECEBIMENTO ¦ ESTOQUE»}; «Disponível para todos»=Y; Funil=1516; Etapa=«✅ Remessa ¦ Entrada»; «DATA/HORA | RECEBIMENTO»={«DATA/HORA ¦ TRANSFERÊNCIA ¦ ESTOQUE»}; «TIPO | RECEBIMENTO»=«COMPRA ¦ FORNECEDOR»; «FORNECEDOR»={«FORNECEDO…


## Funil 1474 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/1502/automation/1474/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1702 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/1502/automation/1702/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
