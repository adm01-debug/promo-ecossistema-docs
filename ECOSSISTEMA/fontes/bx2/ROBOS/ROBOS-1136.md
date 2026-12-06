# Robôs e gatilhos — Contas a Pagar | Diário (entityTypeId 1136)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 5 funis · 2 com robô ou gatilho · 43 robôs/ações · 0 gatilhos.


## Funil 104 · ✅ Contas | Pagar | PIX

Tela: https://promobrindes.bitrix24.com.br/crm/type/1136/automation/104/

12 etapas · 42 robôs/ações · 0 gatilhos.

### Etapa «⚠ Solicitação | Pag | Urgente» (`DT1136_104:NEW`)

Modelo **1270** «⚠ SOLICITAÇÃO | PAG | URGENTE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 13 ações, 1 desligadas.
- bloco «SOLICITAÇÃO PAGAMENTO»
  - **SE** «TIPO DE PAGAMENTO»
    - ramo «FORNECEDOR» quando «#AUTOMAÇÃO | TIPO PAGAMENTO» = «FORNECEDOR»
      - **SE** «APROVAÇÃO DE PAGAMENTO»
        - ramo «MAIOR QUE 3 MIL» quando Valor > 3000
          - «OBTER DADOS ORDEM COMPRAS» — Lê item em «Ordem | Compra» (2216) onde ID = {«ORDEM ¦ COMPRA»}; campos: «Produtos», «VALOR ¦ TOTAL», «VALOR ¦ UNITÁRIO»
          - Lê linha de produto {=A12896_2596_93822_21778:PRODUCT_IDS}
          - em paralelo «Execução Paralela»
            - «APROVAÇÃO DE PAGAMENTO» — Aprovação «Aprovação de Pagamento ¦ {Título}» por Abner Pereira (Coordenação - Tecnologia e Processos) (tipo any); botões Pagamento Autorizado/Pagamento Recusado
              - Altera campos: «#AUTOMAÇÃO | APROVAÇÃOPAGAMENTO»=Y
            - bloco «Atrasa Fluxo»
              - «Atrasa Fluxo» — Define variáveis: atrasa_fluxo=00000000000
              - «Atrasa Fluxo» — Define variáveis: atrasa_fluxo=00000000000
              - «Atrasa Fluxo» — Define variáveis: atrasa_fluxo=00000000000
              - «Atrasa Fluxo» — Define variáveis: atrasa_fluxo=00000000000
            - Mensagem no chat de Alê (Chatbot) para Abner Pereira (Coordenação - Tecnologia e Processos): «🚨Liberação de Pagamento: Pagamento Superior ao Limite Permitido🚨 ⏎  ⏎ {Título} ⏎  ⏎ 🏚Fornecedor: {«FORNECEDOR ¦ CREDOR»} ⏎ 📦Produto: {=A62152_85381_47304_17240:RowProductName} ⏎ 💵Valor Unitario: {=A12896_2596_93822_21778:UF_CRM_488_1765199358928} ⏎ 💰…»
        - ramo «VALOR MENOR» quando sempre (senão)
          - Altera campos: «#AUTOMAÇÃO | APROVAÇÃOPAGAMENTO»=Y
    - ramo «VALE» quando «#AUTOMAÇÃO | TIPO PAGAMENTO» = «VALE»
    - ramo «A ramificação de condições é complexa» quando (sem condição)
  - Enquanto 1 «Enquanto houver Loop» **[DESLIGADO]**
    - «Pausar 10 minutos» — Espera 10 m
    - Mensagem no chat de Alê (Chatbot) para Abner Pereira (Coordenação - Tecnologia e Processos): «⏳ Tic-tac! Já se passaram 10 minutos... ⏎  ⏎ O pagamento do {Título} continua pendente. 😐 Precisamos desse comprovante na mão! 📎⚡ ⏎  ⏎ Aguardando... 👀»

### Etapa «⚡ Solicitação | Pag | Diário» (`DT1136_104:UC_ZKQBG6`)

Modelo **1272** «⚡ SOLICITAÇÃO | PAG | DIÁRIO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 13 ações, 1 desligadas.
- bloco «SOLICITAÇÃO PAGAMENTO»
  - **SE** «TIPO DE PAGAMENTO»
    - ramo «FORNECEDOR» quando «#AUTOMAÇÃO | TIPO PAGAMENTO» = «FORNECEDOR»
      - **SE** «APROVAÇÃO DE PAGAMENTO»
        - ramo «MAIOR QUE 3 MIL» quando Valor > 3000
          - «OBTER DADOS ORDEM COMPRAS» — Lê item em «Ordem | Compra» (2216) onde ID = {«ORDEM ¦ COMPRA»}; campos: «Produtos», «VALOR ¦ TOTAL», «VALOR ¦ UNITÁRIO»
          - Lê linha de produto {=A42156_44072_75390_80854:PRODUCT_IDS}
          - em paralelo «Execução Paralela»
            - «APROVAÇÃO DE PAGAMENTO» — Aprovação «Aprovação de Pagamento ¦ {Título}» por Abner Pereira (Coordenação - Tecnologia e Processos) (tipo any); botões Pagamento Autorizado/Pagamento Recusado
              - Altera campos: «#AUTOMAÇÃO | APROVAÇÃOPAGAMENTO»=Y
            - bloco «Atrasa Fluxo»
              - «Atrasa Fluxo» — Define variáveis: atrasa_fluxo=00000000000
              - «Atrasa Fluxo» — Define variáveis: atrasa_fluxo=00000000000
              - «Atrasa Fluxo» — Define variáveis: atrasa_fluxo=00000000000
              - «Atrasa Fluxo» — Define variáveis: atrasa_fluxo=00000000000
            - Mensagem no chat de Alê (Chatbot) para Abner Pereira (Coordenação - Tecnologia e Processos): «🚨Liberação de Pagamento: Pagamento Superior ao Limite Permitido🚨 ⏎  ⏎ {Título} ⏎  ⏎ 🏚Fornecedor: {«FORNECEDOR ¦ CREDOR»} ⏎ 📦Produto: {=A98819_53045_30571_64316:RowProductName} ⏎ 💵Valor Unitario: {=A42156_44072_75390_80854:UF_CRM_488_1765199358928} ⏎ …»
        - ramo «VALOR MENOR» quando sempre (senão)
          - Altera campos: «#AUTOMAÇÃO | APROVAÇÃOPAGAMENTO»=Y
    - ramo «VALE» quando «#AUTOMAÇÃO | TIPO PAGAMENTO» = «VALE»
    - ramo «A ramificação de condições é complexa» quando (sem condição)
  - Enquanto 1 «Enquanto houver Loop» **[DESLIGADO]**
    - «Pausar 10 minutos» — Espera 10 m
    - Mensagem no chat de Alê (Chatbot) para Abner Pereira (Coordenação - Tecnologia e Processos): «⏳ Tic-tac! Já se passaram 10 minutos... ⏎  ⏎ O pagamento do {Título} continua pendente. 😐 Precisamos desse comprovante na mão! 📎⚡ ⏎  ⏎ Aguardando... 👀»

### Etapa «⚠ Automação | Validar | PIX» (`DT1136_104:UC_353IH6`)

Modelo **2028** «⚠ AUTOMAÇÃO | VALIDAR | PIX» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «TIPO DE PAGAMENTO»
  - ramo «FORNECEDOR» quando «#AUTOMAÇÃO | TIPO PAGAMENTO» = «FORNECEDOR»
    - **SE** «PAGAMENTO AUTORIZADO»
      - ramo «AUTORIZADO» quando «#AUTOMAÇÃO | APROVAÇÃOPAGAMENTO» = Y
        - Chama webhook https://webhook.atomicabr.com.br/webhook/pix-validar?IDCard=***&Fornecedor=***&Valor=***&Favorecido=***&Chave=***&IDFornecedor=***
      - ramo «NÃO AUTORIZADO» quando sempre (senão)
        - Move para a etapa «{=Document:PREVIOUS_STAGE_ID}»
        - Comentário na linha do tempo: «📢 Aprovação de Pagamento Pendente ⏎  ⏎ Identificamos que o valor solicitado é superior ao limite estabelecido. ⏎  ⏎ Status: Aguardando Aprovação da Diretoria.»
  - ramo «A ramificação de condições é complexa» quando (sem condição)

### Etapa «✅ Pagamento | Autorizados» (`DT1136_104:PREPARATION`)

Modelo **1274** «✅ PAGAMENTO | AUTORIZADOS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- Comentário na linha do tempo: «Pagamento Liberado! ✅ ⏎  ⏎ Pessoal do financeiro, bora rodar esse pagamento para o fornecedor? 🚀 Precisamos que o material seja liberado o quanto antes para garantir a entrega no prazo e a satisfação …»
- Mensagem no chat de Alê (Chatbot) para Abner Pereira (Coordenação - Tecnologia e Processos): «Pagamento Liberado! ✅ ⏎  ⏎ Pessoal do financeiro, bora rodar esse pagamento para o fornecedor? 🚀 Precisamos que o material seja liberado o quanto antes para garantir a entrega no prazo e a satisfação do nosso cliente! 📦💨 ⏎  ⏎ [URL=https://promobrinde…»

### Etapa «⚡ Pagamento | Automático» (`DT1136_104:UC_SYAW1B`)

Modelo **1276** «⚡ PAGAMENTO | AUTOMÁTICO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas. Variáveis: status.
- Chama webhook https://n8n.atomicabr.com.br/webhook-test/***?valor=***&chave_pix=***&favorecido=***&descricao=***&banco=***&IDCard=***&type=***&tipo=***&tipo_chave=***

### Etapa «✅ Pagamento | Realizado» (`DT1136_104:UC_2VLEBY`)

Modelo **1280** «✅ PAGAMENTO | REALIZADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «TIPO DE PAGAMENTO»
  - ramo «TOTAL» quando «#AUTOMAÇÃO | TIPO PAGAMENTO» = «FORNECEDOR»
    - **SE** «PAGAMENTO REALIZADO»
      - ramo «NAO REALIZADO» quando «#AUTOMAÇÃO | PAGREALIZADO» = N
        - «ORDEM DE COMPRAS» — Atualiza item em «Ordem | Compra» (2216) onde ID = {«#AUTOMAÇÃO ¦ IDORDEMCOMPRAS»}; campos: Etapa=«✅ Pagamento Realizado»; «COMPROVANTE | PAGAMENTO»={«COMPROVANTE ¦ PAGAMENTO»}
        - Altera campos: «#AUTOMAÇÃO | PAGREALIZADO»=Y
        - Mensagem no chat de Alê (Chatbot) para {«SOLICITANTE ¦ PAGAMENTO»}: «✅ TUDO CERTO! PAGAMENTO REALIZADO! 💸 ⏎  ⏎ O Financeiro já fez a o pagamento do {Título} 🚀 ⏎  ⏎ 🧐O comprovante, já está salvo e anexado no campo "Comprovante de Pagamento". ⏎  ⏎ É só baixar e enviar para o fornecedor! 📩📄 ⏎  ⏎ Processo finalizado com s…»
      - ramo «PAGAMENTO REALIZADO» quando sempre (senão)
  - ramo «A ramificação de condições é complexa» quando (sem condição)

### Etapa «▶ Enviar | Comprovante | Pag» (`DT1136_104:UC_HWF6A9`)

Modelo **1746** «▶ ENVIAR | COMPROVANTE | PAG» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «TIPO DE PAGAMENTO»
  - ramo «TOTAL» quando «#AUTOMAÇÃO | TIPO PAGAMENTO» = «FORNECEDOR»
    - **SE** «TIPO DE ENVIO»
      - ramo «WHATSAPP» quando «ENVIAR | PEDIDO | FORNECEDOR» = «WHATSAPP»
        - «OBTER INFORMACAO DE CONTATO» — Lê item em «Contato» (3) onde ID = {«CONTATOS ¦ FORNECEDOR»}; campos: «Primeiro nome», «Celular»
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Comprovante-fornecedor?ID-SPA=***&Nome=***&Telefone=***
      - ramo «EMAIL» quando «ENVIAR | PEDIDO | FORNECEDOR» = «E-MAIL»
        - «EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Prontinho! 🚀 PIX realizado com sucesso! ⏎  ⏎ 👇 Segue o comprovante em anexo. ⏎  ⏎ Assim que confirmar por aí, me avisa para eu pedir para o pessoal ir coletar? 🚚💨 ⏎  ⏎ Valeu!; arquivo={«COMPR…
      - ramo «WHATSAPP» quando «ENVIAR | PEDIDO | FORNECEDOR» = «WHATSAPP», «E-MAIL»
        - «EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Prontinho! 🚀 PIX realizado com sucesso! ⏎  ⏎ 👇 Segue o comprovante em anexo. ⏎  ⏎ Assim que confirmar por aí, me avisa para eu pedir para o pessoal ir coletar? 🚚💨 ⏎  ⏎ Valeu!; arquivo={«COMPR…
        - «OBTER INFORMACAO DE CONTATO WHATSEMAIL» — Lê item em «Contato» (3) onde ID = {«CONTATOS ¦ FORNECEDOR»}; campos: «Primeiro nome», «Celular»
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Comprovante-fornecedor?ID-SPA=***&Nome=***&Telefone=***
  - ramo «VALE» quando «#AUTOMAÇÃO | TIPO PAGAMENTO» = «VALE»
    - Mensagem no chat de {Responsável} para {«#AUTOMACAO ¦ COLABORADOR»}: «🔔 VOCÊ RECEBEU UMA TRANSFERÊNCIA! ⏎  ⏎ 🤑 Origem: Promo Brindes ⏎ 📉 Status: Confirmadíssimo ⏎  ⏎ Pode abrir o app do banco para confirmar a alegria! 🏦💃🕺 ⏎ Valeu pelo empenho de sempre!»


## Funil 912 · ✅ Contas | Pagar | Boletos

Tela: https://promobrindes.bitrix24.com.br/crm/type/1136/automation/912/

10 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Pagamento | Automático» (`DT1136_912:UC_YG2NJU`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | Webhook de saída (Webhook de saída) | ao entrar na etapa (imediato) | — | Chama webhook https://webhook.atomicabr.com.br/webhook/***?valor=***&cod_boleto=***&arquivo_boleto=***&favorecido=***&CNPJ=***&comprovante=***&etapa=***&banco=***&id_crm=***&pipeline=***&id_externo=***&forma_pagamento=***&data_vencimento=*** | — | sim |


## Funil 1220 · ⏱ Histórico | Pagamentos

Tela: https://promobrindes.bitrix24.com.br/crm/type/1136/automation/1220/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1366 · ⚡ Solicitações | Pagamento | PIX

Tela: https://promobrindes.bitrix24.com.br/crm/type/1136/automation/1366/

Sem robô e sem gatilho (7 etapas: ▶ Solicitação | Pagamento → ⚠ Solicitação | Pag | Urgente → ⚡ Solicitação | Pag | Diário → ✅ Pagamento | Realizado → ⛔ Pagamento | Não Autorizado → ▶ Enviar Comprovante | Favorecido → ⛔ Pendências).


## Funil 1700 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/1136/automation/1700/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
