# Robôs e gatilhos — Artes | Criação (entityTypeId 1114)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 4 funis · 2 com robô ou gatilho · 40 robôs/ações · 0 gatilhos.


## Funil 52 · ✅ Artes | Criação | Coordenação

Tela: https://promobrindes.bitrix24.com.br/crm/type/1114/automation/52/

10 etapas · 35 robôs/ações · 0 gatilhos.

### Etapa «▶ Fila | Criação | Layouts» (`DT1114_52:NEW`)

Modelo **754** «FILA - CRIAÇÃO - LAYOUTS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 14 ações, 0 desligadas.
- **SE** «CARD JA CRIADO»
  - ramo «SIM» quando «#AUTOMAÇÃO  | CRIAÇÃO RODOU?» = Y
  - ramo «CARD NÃO CRIADO» quando sempre (senão)
    - Lê dados do usuário {«DESIGN ¦ RESPONSÁVEL»}
    - **SE** «DEPARTAMENTO DE ARTES?»
      - ramo «Departamento de Artes» quando A56491_37911_16709_70603.UF_DEPARTMENT contain Arte - Criação (Design)
        - **SE** «PRIORIDADE»
          - ramo «ALTA» quando «PRIORIDADE | ARTES | CRIAÇÃO» = «ALTA ¦ PRIORIDADE»
            - «Criar SPA» — Cria item em «Artes | Criação» (1114); campos: Título={Título}; Criado por={«COORDENADOR ¦ ARTES»}; Responsável={«DESIGN ¦ RESPONSÁVEL»}; «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=56; Etapa=«⚠ Prioridades ¦ Criação ¦ Layout»; «Orçamento»={«Orçamento»}; «DESIGN | RESPONSÁVEL»={«DESIGN ¦ RESPONSÁVEL»}; «COORDENADOR | A…
            - Para cada item de Document PRODUCT_IDS «PRODUTOS ALTA»
              - Lê linha de produto {=A57029_20829_8453_77780:Value}
              - Inicia o BizProc 2026 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A18854_47937_60143_27383:ItemId}; parâmetros: IDProduto={=A40088_91346_59213_52309:RowProductId}; QtaProduto={=A40088_91346_59213_52309:RowQuantity}; PrecoProduto={=A40088_91346_59213_52309:RowPriceAccount}
            - Altera campos: «#AUTOMAÇÃO  | CRIAÇÃO RODOU?»=Y; Etapa=«⚠ Prioridades ¦ Criação ¦ Layout»; «DATA/HORA | DELEGAÇÃO | DESIGN»={=System:Now}
          - ramo «OUTRAS» quando sempre (senão)
            - «Criar SPA» — Cria item em «Artes | Criação» (1114); campos: Título={Título}; Criado por={«COORDENADOR ¦ ARTES»}; Responsável={«DESIGN ¦ RESPONSÁVEL»}; «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=56; Etapa=«▶ Fila ¦ Criação ¦ Layouts»; «Orçamento»={«Orçamento»}; «DESIGN | RESPONSÁVEL»={«DESIGN ¦ RESPONSÁVEL»}; «COORDENADOR | ARTES»=…
            - Para cada item de Document PRODUCT_IDS «PRODUTOS OUTRAS»
              - Lê linha de produto {=A93204_36539_53997_62878:Value}
              - Inicia o BizProc 2026 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A78846_59357_66404_70818:ItemId}; parâmetros: IDProduto={=A83766_68769_85151_22743:RowProductId}; QtaProduto={=A83766_68769_85151_22743:RowQuantity}; PrecoProduto={=A83766_68769_85151_22743:RowPriceAccount}
            - Altera campos: «#AUTOMAÇÃO  | CRIAÇÃO RODOU?»=Y; Etapa=«▶ Fila ¦ Criação ¦ Layouts»; «DATA/HORA | DELEGAÇÃO | DESIGN»={=System:Now}
      - ramo «Não é do depa artes » quando sempre (senão)
        - «Atenção » — Comentário na linha do tempo: «Atenção  ⏎  ⏎ O Colaborador não faz parte do Time de Artes»
        - Mensagem no chat de Alê (Chatbot) para {Responsável}: «Atenção  ⏎  ⏎ O Colaborador não faz parte do Time de Artes»
        - Move para a etapa «⏱ Aguardando | Fila | Criação»

### Etapa «⚠ Prioridades | Criação | Layout» (`DT1114_52:UC_6VHAP7`)

Modelo **764** «PRIORIDADES | CRIAÇÃO | LAYOUT» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 14 ações, 0 desligadas.
- **SE** «CARD JA CRIADO»
  - ramo «SIM» quando «#AUTOMAÇÃO  | CRIAÇÃO RODOU?» = Y
  - ramo «CARD NÃO CRIADO» quando sempre (senão)
    - Lê dados do usuário {«DESIGN ¦ RESPONSÁVEL»}
    - **SE** «DEPARTAMENTO DE ARTES?»
      - ramo «Departamento de Artes» quando A56491_37911_16709_70603.UF_DEPARTMENT contain Arte - Criação (Design)
        - **SE** «PRIORIDADE»
          - ramo «ALTA» quando «PRIORIDADE | ARTES | CRIAÇÃO» = «ALTA ¦ PRIORIDADE»
            - «Criar SPA» — Cria item em «Artes | Criação» (1114); campos: Título={Título}; Criado por={«COORDENADOR ¦ ARTES»}; Responsável={«DESIGN ¦ RESPONSÁVEL»}; «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=56; Etapa=«⚠ Prioridades ¦ Criação ¦ Layout»; «Orçamento»={«Orçamento»}; «DESIGN | RESPONSÁVEL»={«DESIGN ¦ RESPONSÁVEL»}; «COORDENADOR | A…
            - Para cada item de Document PRODUCT_IDS «PRODUTOS ALTA»
              - Lê linha de produto {=A57029_20829_8453_77780:Value}
              - Inicia o BizProc 2026 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A18854_47937_60143_27383:ItemId}; parâmetros: IDProduto={=A40088_91346_59213_52309:RowProductId}; QtaProduto={=A40088_91346_59213_52309:RowQuantity}; PrecoProduto={=A40088_91346_59213_52309:RowPriceAccount}
            - Altera campos: «#AUTOMAÇÃO  | CRIAÇÃO RODOU?»=Y; Etapa=«⚠ Prioridades ¦ Criação ¦ Layout»; «DATA/HORA | DELEGAÇÃO | DESIGN»={=System:Now}
          - ramo «OUTRAS» quando sempre (senão)
            - «Criar SPA» — Cria item em «Artes | Criação» (1114); campos: Título={Título}; Criado por={«COORDENADOR ¦ ARTES»}; Responsável={«DESIGN ¦ RESPONSÁVEL»}; «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=56; Etapa=«▶ Fila ¦ Criação ¦ Layouts»; «Orçamento»={«Orçamento»}; «DESIGN | RESPONSÁVEL»={«DESIGN ¦ RESPONSÁVEL»}; «COORDENADOR | ARTES»=…
            - Para cada item de Document PRODUCT_IDS «PRODUTOS OUTRAS»
              - Lê linha de produto {=A93204_36539_53997_62878:Value}
              - Inicia o BizProc 2026 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A78846_59357_66404_70818:ItemId}; parâmetros: IDProduto={=A83766_68769_85151_22743:RowProductId}; QtaProduto={=A83766_68769_85151_22743:RowQuantity}; PrecoProduto={=A83766_68769_85151_22743:RowPriceAccount}
            - Altera campos: «#AUTOMAÇÃO  | CRIAÇÃO RODOU?»=Y; Etapa=«▶ Fila ¦ Criação ¦ Layouts»; «DATA/HORA | DELEGAÇÃO | DESIGN»={=System:Now}
      - ramo «Não é do depa artes » quando sempre (senão)
        - «Atenção » — Comentário na linha do tempo: «Atenção  ⏎  ⏎ O Colaborador não faz parte do Time de Artes»
        - Mensagem no chat de Alê (Chatbot) para {Responsável}: «Atenção  ⏎  ⏎ O Colaborador não faz parte do Time de Artes»
        - Move para a etapa «⏱ Aguardando | Fila | Criação»

### Etapa «⚠ Correção | Layout» (`DT1114_52:PREPARATION`)

Modelo **756** «CORREÇÃO - LAYOUT» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 4 ações, 0 desligadas.
- **SE** «COOREÇÃO ENVIADA?»
  - ramo «CORREÇÃO ENVIADA» quando «#AUTOMAÇÃO | CORREÇÃO LAYOUT JA RODOU?» = Y
    - «CORREÇÃO ENVIADA » — Comentário na linha do tempo: «Motivo da Correção ja enviada para o Designer Responsavel😆»
    - Move para a etapa «⚠ Correção | Layout»
  - ramo «ENVIAR CORREÇÃO» quando sempre (senão)
    - Atualiza item em «Artes | Criação» (1114) onde ID = {«#AUTOMAÇÃO ¦ ID CARD ¦ DESIGN»}; campos: Etapa=«⚠ Correção ¦ Layout»; «MOTIVO | CORREÇÃO LAYOUT»={«MOTIVO ¦ CORREÇÃO LAYOUT»}; «#AUTOMAÇÃO | APROV COORD RODOU?»=N
    - Altera campos: «#AUTOMAÇÃO | CORREÇÃO LAYOUT JA RODOU?»=Y

### Etapa «✅ Aprovado | Coordenador» (`DT1114_52:UC_ZHPHOT`)

Modelo **1786** «APROVADO - COORDENADOR» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- Inicia o BizProc 2406 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«Orçamento»}; parâmetros: id_spa={ID}
- Atualiza item em «Artes | Criação» (1114) onde ID = {«#AUTOMAÇÃO ¦ ID CARD ¦ DESIGN»}; campos: Etapa=«✅ Aprovado ¦ Coordenador»
- Altera campos: Etapa=«✳ Layout ¦ Enviado ¦ Vendedor»


## Funil 56 · ✳ Artes | Criação | Designer

Tela: https://promobrindes.bitrix24.com.br/crm/type/1114/automation/56/

8 etapas · 5 robôs/ações · 0 gatilhos.

### Etapa «⚡ Aprovação | Coordenador» (`DT1114_56:UC_27DDV8`)

Modelo **1734** «APROVAÇÃO - COORDENADOR» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas. Variáveis: IDCordenador.
- **SE** «ENVIO PARA APROVAÇÃO COORDENADOR?»
  - ramo «JA ENVIADO» quando «#AUTOMAÇÃO | APROV COORD RODOU?» = Y
    - «JA ENVIADO» — Comentário na linha do tempo: «Mokup ja enviados aguardando Coordenador aprovar😉»
    - Move para a etapa «⚡ Aprovação | Coordenador»
  - ramo «ENVIAR PARA COORDENADOR» quando sempre (senão)
    - «DATA E HORA ENVIO PARA APROVAÇÃO» — Altera campos: «DATA/HORA | ENVIO ARTE | APROVAÇÃO | COORDENADOR»={=System:Now}
    - Atualiza item em «Artes | Criação» (1114) onde ID = {«#AUTOMAÇÃO ¦ ID CARD ¦ COORDENAÇÃO»}; campos: Etapa=«⚡ Aprovação ¦ Coordenador»; «#AUTOMAÇÃO | ID CARD | DESIGN»={ID}; «ARTES | MOCK UP»={«ARTES ¦ MOCK UP»}; «#AUTOMAÇÃO | CORREÇÃO LAYOUT JA RODOU?»=N
    - «FLUXO EXECUTADO» — Altera campos: «#AUTOMAÇÃO | APROV COORD RODOU?»=Y


## Funil 1376 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/1114/automation/1376/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1698 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/1114/automation/1698/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
