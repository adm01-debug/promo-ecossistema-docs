# Robôs e gatilhos — Cotações | Comercial (entityTypeId 2018)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 8 funis · 2 com robô ou gatilho · 57 robôs/ações · 0 gatilhos.


## Funil 1306 · ✅ Cot | Pronta Entrega | Liso

Tela: https://promobrindes.bitrix24.com.br/crm/type/2018/automation/1306/

9 etapas · 27 robôs/ações · 0 gatilhos.

### Etapa «▶ Realizar Cotação» (`DT2018_1306:NEW`)

Modelo **3194** «REALIZAR COTAÇÃO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- Inicia o BizProc 3192 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {ID}; parâmetros: 
- Altera campos: «#AUTOMAÇÃO | IDCARDORIGINAL»={ID}

### Etapa «⚡ Levantamento | Fornecedores» (`DT2018_1306:UC_QK356J`)

Modelo **3196** «LEVANTAMENTO | FORNECEDORES» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «jA CRIOU AS SPAs?»
  - ramo «NAO CRIOU SPAs» quando «#AUTOMAÇÃO | CRIAR SPA RODOU?» = N
    - Lê linha de produto {«Produtos»}
    - Chama webhook https://n8n.atomicabr.com.br/webhook/***?ID_SPA=***&ID_PRODUTO_SPA=***&QUANTIDADE_PRODUTO=***&VALOR_PRODUTO=***
    - Altera campos: «#AUTOMAÇÃO | CRIAR SPA RODOU?»=Y
  - ramo «SPAs CRIADAS» quando sempre (senão)

### Etapa «✳ Lista | Transmissão | Fornecedores» (`DT2018_1306:PREPARATION`)

Modelo **3198** «LISTA | TRANSMISSÃO | FORNECEDORES» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «JA RODOU?»
  - ramo «NAO CRIOU SPA» quando «#AUTOMAÇÃO | CRIAR SPA RODOU?» = N
    - Lê item em «Empresa» (4) onde ID = {«FORNECEDOR»}; campos: Contato
    - Altera campos: Título=COT ¦ {«FORNECEDOR»} ¦ {«#AUTOMAÇÃO ¦ IDCARDORIGINAL»}; «CONTATOS | FORNECEDOR»={=A75047_95936_25639_7512:CONTACT_ID}; «#AUTOMAÇÃO | CRIAR SPA RODOU?»=Y
    - Adicionar item de produto: ProductId={«#AUTOMAÇÃO ¦ IDPRODUTO»}; RowPriceAccount={«#AUTOMAÇÃO ¦ VALOR»}; RowQuantity={«#AUTOMAÇÃO ¦ QUANTIDADE»}
  - ramo «SPAs CRIADAS» quando sempre (senão)

### Etapa «⚡ Cotação | Semi-Automática» (`DT2018_1306:UC_APD0ZP`)

Modelo **3202** «COTAÇÃO | SEMI-AUTOMÁTICA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 14 ações, 0 desligadas.
- **SE** «ENVIAR COTAÇÃO»
  - ramo «WHATSAPP» quando «ENVIAR | COTAÇÃO | FORNECEDOR» = «WHATSAPP»
    - «OBTER PRODUTO WHATSAPP» — Lê linha de produto {«Produtos»}
    - «ENVIAR WHATSAPP » — Inicia o BizProc 3092 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Olá, {«CONTATOS ¦ FORNECEDOR»}, Tudo bem com você? 👋😃 ⏎  ⏎ Estou precisando verificar a disponibilidade do item: ⏎ 🏷️ *{=A47525_44834_63320_2076:RowProductName}* ⏎  ⏎ Você teria em estoque na…
    - «ENVIAR WHATSAPP ARQUIVO» — Inicia o BizProc 3092 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: arquivo={«FOTO ¦ MOCKUP ¦ COTAÇÃO»}
    - Comentário na linha do tempo: «🔔 Bot Alerta: Cotação enviada automaticamente! ⏎  ⏎ O orçamento para {«CONTATOS ¦ FORNECEDOR»} foi disparado via WhatsApp. 🚀»
  - ramo «EMAIL» quando «ENVIAR | COTAÇÃO | FORNECEDOR» = «E-MAIL»
    - «OBTER PRODUTO EMAIL» — Lê linha de produto {«Produtos»}
    - «ENVIAR EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Olá, {«CONTATOS ¦ FORNECEDOR»}, Tudo bem com você? 👋😃 ⏎  ⏎ Estou precisando verificar a disponibilidade do item: ⏎ 🏷️ *{=A75592_49205_66396_26355:RowProductName}* ⏎  ⏎ Você teria em estoque n…
    - Comentário na linha do tempo: «🔔 Bot Alerta: Cotação enviada automaticamente! ⏎  ⏎ O orçamento para {«CONTATOS ¦ FORNECEDOR»} foi disparado via E-mail. 🚀»
  - ramo «WHATSAPP&EMAIL» quando «ENVIAR | COTAÇÃO | FORNECEDOR» = «WHATSAPP», «E-MAIL»
    - «OBTER PRODUTO EMAIL&WHATSAPP» — Lê linha de produto {«Produtos»}
    - «ENVIAR EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Olá, {«CONTATOS ¦ FORNECEDOR»}, Tudo bem com você? 👋😃 ⏎  ⏎ Estou precisando verificar a disponibilidade do item: ⏎ 🏷️ *{=A48677_58811_13105_25642:RowProductName}* ⏎  ⏎ Você teria em estoque n…
    - «ENVIAR WHATSAPP» — Inicia o BizProc 3092 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Olá, {«CONTATOS ¦ FORNECEDOR»}, Tudo bem com você? 👋😃 ⏎  ⏎ Estou precisando verificar a disponibilidade do item: ⏎ 🏷️ *{=A48677_58811_13105_25642:RowProductName}* ⏎  ⏎ Você teria em estoque n…
    - «ENVIAR WHATSAPP ARQUIVO» — Inicia o BizProc 3092 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: arquivo={«FOTO ¦ MOCKUP ¦ COTAÇÃO»}
    - Comentário na linha do tempo: «🔔 Bot Alerta: Cotação enviada automaticamente! ⏎  ⏎ O orçamento para {«CONTATOS ¦ FORNECEDOR»} foi disparado via WhatsApp e E-mail. 🚀»
  - ramo «SEM SELECIONAR FORMA DE ENVIO» quando sempre (senão)
    - Comentário na linha do tempo: «✋ Ops! Quase lá... ⏎  ⏎ Precisamos saber onde enviar sua cotação. Por favor, selecione o Campo  ⏎ ENVIAR ¦ COTAÇÃO ¦ FORNECEDOR 👇  ⏎ WhatsApp, E-mail ou ambos, antes de continuar.»
    - Move para a etapa «✳ Lista | Transmissão | Fornecedores»

### Etapa «✅ Fornecedor | Selecionado» (`DT2018_1306:SUCCESS`, sucesso)

Modelo **3210** «FORNECEDOR | SELECIONADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas. Variáveis: IDS.
- bloco «CARD CÓPIA ENVIADO PARA PIPELINE HISTÓRICO»
  - «Obter informação do item da SPA» — Lê item em «Cotações | Comercial» (2018) onde ID = {«#AUTOMAÇÃO ¦ IDCARDORIGINAL»}; campos: «#AUTOMAÇÃO ¦ IDsFORNECEDORES»
  - «Configurar Variáveis» — Define variáveis: ids={=A89105_87913_57009_85956:UF_CRM_404_1767094041}
  - Para cada item de Variable ids «Iterador»
    - **SE** «Condição»
      - ramo «IGUAL» quando A97265_78242_44121_96218.Value = {ID}
      - ramo «DIFERENTE» quando sempre (senão)
        - Atualiza item em «Cotações | Comercial» (2018) onde ID = {=A97265_78242_44121_96218:Value}; campos: Funil=1726
  - bloco «CARD ORIGINAL ENVIADO PARA PIPELINE HISTÓRICO»
    - Atualiza item em «Cotações | Comercial» (2018) onde ID = {«#AUTOMAÇÃO ¦ IDCARDORIGINAL»}; campos: Funil=1726


## Funil 1314 · Cotação | Bonés

Tela: https://promobrindes.bitrix24.com.br/crm/type/2018/automation/1314/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1316 · Cotação | Camisetas

Tela: https://promobrindes.bitrix24.com.br/crm/type/2018/automation/1316/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1318 · Cotação | Eletrônicos

Tela: https://promobrindes.bitrix24.com.br/crm/type/2018/automation/1318/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1320 · Cotação | Importados

Tela: https://promobrindes.bitrix24.com.br/crm/type/2018/automation/1320/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1322 · ▶ Cot | Gravação

Tela: https://promobrindes.bitrix24.com.br/crm/type/2018/automation/1322/

9 etapas · 30 robôs/ações · 0 gatilhos.

### Etapa «▶ Realizar Cotação» (`DT2018_1322:NEW`)

Modelo **3216** «REALIZAR COTAÇÃO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas.
- **SE** «CARD CRIADO?»
  - ramo «NAO» quando «#AUTOMAÇÃO | CARD CRIADO?» = N
    - Lê linha de produto {«Produtos»}
    - Chama webhook https://n8n.atomicabr.com.br/webhook/busca-fornecedores-gravacao?ID-SPA=***&TECNICAGRAVA=***
    - Altera campos: «#AUTOMAÇÃO | QUANTIDADE»={=A4811_73091_39859_86020:RowQuantity}; «VENDEDOR | CLOSER»={Criado por}; Título=COT ¦ GRAVA ¦ COMERCIAL ¦ {ID}; «#AUTOMAÇÃO | IDCARDORIGINAL»={ID}; «#AUTOMAÇÃO | CARD CRIADO?»=Y
    - Inicia o BizProc 3234 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {ID}; parâmetros: 
    - Chama webhook https://n8n.atomicabr.com.br/webhook/busca-fornecedores-gravacao-totoSKU?ID_SPA=***&ID_PRODUTO_SPA=***
  - ramo «JA CRIADO» quando sempre (senão)

### Etapa «⚡ Levantamento | Fornecedores» (`DT2018_1322:PREPARATION`)

Modelo **3218** «LEVANTAMENTO | FORNECEDORES» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «SPA CRIADAS?»
  - ramo «NÃO» quando «#AUTOMAÇÃO | CRIAR SPA RODOU?» = N
    - Lê linha de produto {«Produtos»}
    - Chama webhook https://n8n.atomicabr.com.br/webhook/***?ID_SPA=***&ID_PRODUTO_SPA=***&QUANTIDADE_PRODUTO=***&VALOR_PRODUTO=***
    - Altera campos: «#AUTOMAÇÃO | CRIAR SPA RODOU?»=Y
  - ramo «JA CRIADAS» quando sempre (senão)

### Etapa «✳ Lista | Transmissão | Fornecedores» (`DT2018_1322:UC_E6H3X3`)

Modelo **3220** «LISTA | TRANSMISSÃO | FORNECEDORES» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «SPA CRIADAS?»
  - ramo «NÃO» quando «#AUTOMAÇÃO | CRIAR SPA RODOU?» = N
    - Adicionar item de produto: ProductId={«#AUTOMAÇÃO ¦ IDPRODUTO»}; RowPriceAccount={«#AUTOMAÇÃO ¦ VALOR»}; RowQuantity={«#AUTOMAÇÃO ¦ QUANTIDADE»}
    - Lê item em «Empresa» (4) onde ID = {«FORNECEDOR»}; campos: Contato
    - Altera campos: Título=COT ¦ {«FORNECEDOR»} ¦ {«#AUTOMAÇÃO ¦ IDCARDORIGINAL»}; «CONTATOS | FORNECEDOR»={=A70877_96600_1380_92153:CONTACT_ID}; «#AUTOMAÇÃO | CRIAR SPA RODOU?»=Y
  - ramo «JA CRIADAS» quando sempre (senão)

### Etapa «⚡ Cotação | Semi-Automática» (`DT2018_1322:UC_2UKQX2`)

Modelo **3224** «COTAÇÃO | SEMI-AUTOMÁTICA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 14 ações, 0 desligadas.
- **SE** «ENVIAR COTAÇÃO»
  - ramo «WHATSAPP» quando «ENVIAR | COTAÇÃO | FORNECEDOR» = «WHATSAPP»
    - «OBTER PRODUTOS WHATSAPP» — Lê linha de produto {«Produtos»}
    - «WHATSAPP» — Inicia o BizProc 3106 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Oi, {«CONTATOS ¦ FORNECEDOR»} Tudo joia por aí? ✨ ⏎  ⏎ Tô com um pedido aqui e precisava da sua ajuda para fechar o valor da personalização. Segue o que a gente precisa: ⏎  ⏎ 🔸 Item: {=A58810…
    - «WHATSAPP ARQUIVO» — Inicia o BizProc 3106 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: arquivo={«FOTO ¦ MOCKUP ¦ COTAÇÃO»}
    - Comentário na linha do tempo: «🔔 Bot Alerta: Cotação enviada automaticamente! ⏎  ⏎ O orçamento para {«CONTATOS ¦ FORNECEDOR»} foi disparado via WhatsApp. 🚀»
  - ramo «EMAIL» quando «ENVIAR | COTAÇÃO | FORNECEDOR» = «E-MAIL»
    - «OBTER PRODUTOS EMAIL» — Lê linha de produto {«Produtos»}
    - «EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Oi, {«CONTATOS ¦ FORNECEDOR»} Tudo joia por aí? ✨ ⏎  ⏎ Tô com um pedido aqui e precisava da sua ajuda para fechar o valor da personalização. Segue o que a gente precisa: ⏎  ⏎ 🔸 Item: {=A8019_…
    - Comentário na linha do tempo: «🔔 Bot Alerta: Cotação enviada automaticamente! ⏎  ⏎ O orçamento para {«CONTATOS ¦ FORNECEDOR»} foi disparado via E-Mail. 🚀»
  - ramo «WHATSAPP & EMAIL» quando sempre (senão)
    - «OBTER PRODUTOS WHATSAPP&EMAIL» — Lê linha de produto {«Produtos»}
    - «EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Oi, {«CONTATOS ¦ FORNECEDOR»} Tudo joia por aí? ✨ ⏎  ⏎ Tô com um pedido aqui e precisava da sua ajuda para fechar o valor da personalização. Segue o que a gente precisa: ⏎  ⏎ 🔸 Item: {=A33511…
    - «WHATSAPP» — Inicia o BizProc 3106 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Oi, {«CONTATOS ¦ FORNECEDOR»} Tudo joia por aí? ✨ ⏎  ⏎ Tô com um pedido aqui e precisava da sua ajuda para fechar o valor da personalização. Segue o que a gente precisa: ⏎  ⏎ 🔸 Item: {=A33511…
    - «WHATSAPP ARQUIVO» — Inicia o BizProc 3106 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: arquivo={«FOTO ¦ MOCKUP ¦ COTAÇÃO»}
    - Comentário na linha do tempo: «🔔 Bot Alerta: Cotação enviada automaticamente! ⏎  ⏎ O orçamento para {«CONTATOS ¦ FORNECEDOR»} foi disparado via WhatsApp & E-Mail. 🚀»
  - ramo «SELECIONAR UMA OPÇAO» quando sempre (senão)
    - Comentário na linha do tempo: «✋ Ops! Quase lá... ⏎  ⏎ Precisamos saber onde enviar sua cotação. Por favor, selecione o Campo  ⏎ ENVIAR ¦ COTAÇÃO ¦ FORNECEDOR 👇  ⏎ WhatsApp, E-mail ou ambos, antes de continuar.»
    - Move para a etapa «✳ Lista | Transmissão | Fornecedores»

### Etapa «✅ Fornecedor | Selecionado» (`DT2018_1322:SUCCESS`, sucesso)

Modelo **3230** «FORNECEDOR | SELECIONADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas. Variáveis: IDS.
- bloco «CARD CÓPIA ENVIADO PARA PIPELINE HISTÓRICO»
  - «Obter informação do item da SPA» — Lê item em «Cotações | Comercial» (2018) onde ID = {«#AUTOMAÇÃO ¦ IDCARDORIGINAL»}; campos: «#AUTOMAÇÃO ¦ IDsFORNECEDORES»
  - «Configurar Variáveis» — Define variáveis: ids={=A77755_27698_52885_22790:UF_CRM_404_1767094041}
  - Para cada item de Variable ids «Iterador»
    - **SE** «Condição»
      - ramo «IGUAL» quando A48919_14055_60027_30236.Value = {ID}
      - ramo «DIFERENTE» quando sempre (senão)
        - Atualiza item em «Cotações | Comercial» (2018) onde ID = {=A48919_14055_60027_30236:Value}; campos: Funil=1728
  - bloco «CARD ORIGINAL ENVIADO PARA PIPELINE HISTÓRICO»
    - Atualiza item em «Cotações | Comercial» (2018) onde ID = {«#AUTOMAÇÃO ¦ IDCARDORIGINAL»}; campos: Funil=1728


## Funil 1726 · ⏱ Histórico | Cot | Produto

Tela: https://promobrindes.bitrix24.com.br/crm/type/2018/automation/1726/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1728 · ⏱ Histórico | Cot | Gravação

Tela: https://promobrindes.bitrix24.com.br/crm/type/2018/automation/1728/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
