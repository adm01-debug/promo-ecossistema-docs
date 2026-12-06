# Robôs e gatilhos — Ordem | Compra (entityTypeId 2216)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 6 funis · 1 com robô ou gatilho · 51 robôs/ações · 0 gatilhos.


## Funil 1596 · ✅ Compras | Pronta Entrega | Liso

Tela: https://promobrindes.bitrix24.com.br/crm/type/2216/automation/1596/

8 etapas · 51 robôs/ações · 0 gatilhos.

### Etapa «✅ Ordem | Compra» (`DT2216_1596:NEW`)

Modelo **3060** «ORDEM | COMPRA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 1 desligadas.
- Mensagem no chat de Alê (Chatbot) para {Responsável}: «🛒 ORDEM DE COMPRA LIBERADA! ⏎  ⏎ Olá! O Coordenador já definiu o fornecedor para o {Título}. Agora é com você! 👊 ⏎  ⏎ ✅ Ação: Realizar a compra do material conforme a escolha técnica.  ⏎ 🏢 Fornecedor Definido: {«FORNECEDOR»} ⏎ 📅 Prazo de Entrega: {«D…» **[DESLIGADO]**
- Lê item em «Empresa» (4) onde ID = {«FORNECEDOR»}; campos: UF_CRM_1755640503738, UF_CRM_1755640532631, UF_CRM_1755640564758, UF_CRM_1760293041440, UF_CRM_1770490855228
- Altera campos: «TIPO | CHAVE PIX»={=A28605_86084_66698_58857:UF_CRM_1755640503738_PRINTABLE}; «CHAVE PIX | FAVORECIDO»={=A28605_86084_66698_58857:UF_CRM_1755640532631}; «FAVORECIDO | PIX»={=A28605_86084_66698_58857:UF_CRM_1755640564758}; «PIX VALIDADO»={=A28605_86084_66698_58857:UF_CRM_1770490855228}
- Inicia o BizProc 3162 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {ID}; parâmetros: 
- Inicia o BizProc 4340 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {ID}; parâmetros: 

### Etapa «⚡ Pedido | Automático» (`DT2216_1596:UC_7KRJH2`)

Modelo **3062** «⚡ PEDIDO | AUTOMÁTICO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 8 ações, 0 desligadas.
- **SE** «IMPORTADORA»
  - ramo «XBZ» quando «FORNECEDOR» = 123062
    - Lê linha de produto {«Produtos»}
    - Chama webhook https://n8n.atomicabr.com.br/webhook/Solicitar-Pedido-XBZ?type=***&IDCard=***&Quantidade=***&IDProduto=***&Ordem=*** ¦ {«ÍTEM ¦ NEGOCIO»} ¦ {«CLIENTE ¦ EMPRESA»}
    - Altera campos: «FORMA PAGAMENTO | FORNECEDOR»=«100% ANTECIPADO ¦ Á VISTA»; «DATA/HORA | EMISSÃO PEDIDO | FORNECEDOR»={=System:NowLocal}
  - ramo «SPOT» quando «FORNECEDOR» = 123068
    - «OBTER PRODUTO SPOT» — Lê linha de produto {«Produtos»}
    - «OBTER EMPRESA» — Lê item em «Empresa» (4) onde ID = {«LOCAL ¦ ENTREGA ¦ FORNECEDOR»}; campos: UF_CRM_1755645317212, UF_CRM_1755645337311, UF_CRM_1755645349558, UF_CRM_1755645677446, UF_CRM_1759106140647, UF_CRM_1759106226042, UF_CRM_1759106280178, UF_CRM_1759106485891
    - **SE** «TIPO DE EMPRESA»
      - ramo «CLIENTE» quando A26821_21706_34760_75934.UF_CRM_1755645677446 !empty 
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Solicitar-Pedido-SPOT?Type=***&IDCard=***&IDProduto=***&Quantidade=***&AddressLine1=***&Postalcode=***&City=***&State=***&Country=***&InternalReference=*** ¦ {«ÍTEM ¦ NEGOCIO»} ¦ {«CLIENTE ¦ EMPRESA»}&Obs={«OBSERVAÇÕES:»}
      - ramo «FORNECEDOR» quando sempre (senão)
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Solicitar-Pedido-SPOT?Type=***&IDCard=***&IDProduto=***&Quantidade=***&AddressLine1=***&Postalcode=***&City=***&State=***&Country=***&InternalReference=*** ¦ {«ÍTEM ¦ NEGOCIO»} ¦ {«CLIENTE ¦ EMPRESA»}&Obs={«OBSERVAÇÕES:»}
    - Altera campos: «FORMA PAGAMENTO | FORNECEDOR»=«100% ANTECIPADO ¦ Á VISTA»; «DATA/HORA | EMISSÃO PEDIDO | FORNECEDOR»={=System:NowLocal}
  - ramo «A ramificação de condições é complexa» quando (sem condição)

### Etapa «⚡ Pedido | Semi-automático» (`DT2216_1596:UC_NEWTE6`)

Modelo **3064** «PEDIDO | SEMI-AUTOMÁTICO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 17 ações, 0 desligadas. Variáveis: Nome Produto, Cor do Produto.
- **SE** «ENVIO»
  - ramo «WHATSAPP» quando «ENVIAR | PEDIDO | FORNECEDOR» = «WHATSAPP»
    - «PAGAMENTO FORNECEDOR» — Lê item em «Empresa» (4) onde ID = {«FORNECEDOR»}; campos: UF_CRM_1755640503738, UF_CRM_1755640532631, UF_CRM_1755640564758
    - «CONTATO WHATS» — Lê item em «Contato» (3) onde ID = {«CONTATOS ¦ FORNECEDOR»}; campos: «Primeiro nome», «Celular»
    - «PRODUTOS WHATS» — Lê linha de produto {«Produtos»}
    - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Mensagem-Ordem-Compras-Fornecedor?ID-SPA=***&Nome=***&Telefone=***&Produto=***&Quantidade=***&Valor=***&Chave=***&Pix=***&Favorecido=***&Texto=***&Unitario=***
  - ramo «E-MAIL» quando «ENVIAR | PEDIDO | FORNECEDOR» = «E-MAIL»
    - «PAGAMENTO FORNECEDOR EMAIL» — Lê item em «Empresa» (4) onde ID = {«FORNECEDOR»}; campos: UF_CRM_1755640503738, UF_CRM_1755640532631, UF_CRM_1755640564758
    - «PRODUTO EMAIL» — Lê linha de produto {«Produtos»}
    - «CONTATO EMAIL» — Lê item em «Contato» (3) onde ID = {«CONTATOS ¦ FORNECEDOR»}; campos: «Primeiro nome», «Celular»
    - «EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Olá, {=A70840_60334_97000_42181:NAME}👋 ⏎  ⏎ Vamos fechar o pedido conforme negociamos. Seguem os dados: ⏎  ⏎ 📦 Produto: {=A91474_93856_66025_48046:RowProductName} ⏎ 🔢 Quantidade: {«QUANTIDADE…
    - Comentário na linha do tempo: « Bot Alerta: Pedido enviado automaticamente! ⏎  ⏎ O pedido para {=A89711_88689_54635_60696:NAME} foi disparado via E-mail. 🚀»
  - ramo «WHATSAPP&EMAIL» quando «ENVIAR | PEDIDO | FORNECEDOR» = «WHATSAPP», «E-MAIL»
    - «PAGAMENTO FORNECEDOR WHATS&EMAIL» — Lê item em «Empresa» (4) onde ID = {«FORNECEDOR»}; campos: UF_CRM_1755640503738, UF_CRM_1755640532631, UF_CRM_1755640564758
    - «CONTATO WHATS&EMAIL» — Lê item em «Contato» (3) onde ID = {«CONTATOS ¦ FORNECEDOR»}; campos: «Primeiro nome», «Celular»
    - «PRODUTO WHATSAPP&EMAIL» — Lê linha de produto {«Produtos»}
    - «EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Olá, {=A86134_1883_40541_19324:NAME}👋 ⏎  ⏎ Vamos fechar o pedido conforme negociamos. Seguem os dados: ⏎  ⏎ 📦 Produto: {=A91474_93856_66025_48046:RowProductName} ⏎ 🔢 Quantidade: {«QUANTIDADE …
    - Comentário na linha do tempo: « Bot Alerta: Pedido enviado automaticamente! ⏎  ⏎ O pedido para {=A89711_88689_54635_60696:NAME} foi disparado via E-mail. 🚀»
    - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Mensagem-Ordem-Compras-Fornecedor?ID-SPA=***&Nome=***&Telefone=***&Produto=***&Quantidade=***&Valor=***&Chave=***&Pix=***&Favorecido=***&Texto=***&Unitario=***
  - ramo «METODO DE ENVIO NAO SELECIONADO» quando sempre (senão)
    - Comentário na linha do tempo: «✋ Ops! Quase lá... ⏎  ⏎ Precisamos saber onde enviar seu pedido. Por favor, selecione WhatsApp, E-mail ou ambos, antes de continuar.»
    - Move para a etapa «✅ Ordem | Compra»

### Etapa «⏱ Pedido Realizado | Ag. Pagamento» (`DT2216_1596:PREPARATION`)

Modelo **3066** «⏱ PEDIDO REALIZADO | AG. PAGAMENTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- **SE** «SOLICITAR PAGAMENTO»
  - ramo «NAO SOLICITADO» quando «#AUTOMAÇÃO | PAGSOLICITADO» = N
    - **SE** «PRIORIDADE PAGAMENTO»
      - ramo «ALTA» quando «PRIORIDADE | PAGAMENTO» = «ALTA»
        - «CRIAR SPA SOLICITACAO DE PAGAMENTO» — Cria item em «Contas a Pagar | Diário» (1136); campos: Título={Título}; Responsável=Larissa Silva (Analista Financeiro); «Disponível para todos»=Y; «Observadores»=Danila Silva (Diretora - Financeiro); Funil=104; Etapa=«⚠ Solicitação ¦ Pag ¦ Urgente»; Valor={«VALOR ¦ TOTAL»}; «PRAZO | PAGAMENTO»=«URGENTE»; «FORMA | PAGAMENTO»=«PIX ¦ TRANSFERÊNCIA»; «PADR…
        - Mensagem no chat de Alê (Chatbot) para Clarkson Gabriel (Assistente Administrativo), Larissa Silva (Analista Financeiro): «🚨 ALERTA DE PIX NA ÁREA! 💸 ⏎  ⏎ 🏎️ Contagem Regressiva: Pagamento pra ontem! 3, 2, 1... JÁ! 🚀🔥 ⏎  ⏎ 🏆 O sortudo da vez é: {«FORNECEDOR»} ⏎  🔪 A facada é de: R$ {«VALOR ¦ TOTAL»} ⏎  ⏎ ⚠️ ATENÇÃO, EQUIPE! ⚠️  ⏎ 🧐 Precisamos conferir bem os dados para n…»
      - ramo «OUTRAS » quando sempre (senão)
        - «CRIAR SPA SOLICITACAO DE PAGAMENTO» — Cria item em «Contas a Pagar | Diário» (1136); campos: Título={Título}; Responsável=Larissa Silva (Analista Financeiro); «Disponível para todos»=Y; «Observadores»=Danila Silva (Diretora - Financeiro); Funil=104; Etapa=«⚡ Solicitação ¦ Pag ¦ Diário»; Valor={«VALOR ¦ TOTAL»}; «PRAZO | PAGAMENTO»=«NORMAL»; «FORMA | PAGAMENTO»=«PIX ¦ TRANSFERÊNCIA»; «PADRÃO…
        - Mensagem no chat de Alê (Chatbot) para Clarkson Gabriel (Assistente Administrativo), Larissa Silva (Analista Financeiro): «🚨 ALERTA DE PIX NA ÁREA! 💸 ⏎  ⏎ 🏎️ Contagem Regressiva: Pagamento pra ontem! 3, 2, 1... JÁ! 🚀🔥 ⏎  ⏎ 🏆 O sortudo da vez é: {«FORNECEDOR»} ⏎  🔪 A facada é de: R$ {«VALOR ¦ TOTAL»} ⏎  ⏎ ⚠️ ATENÇÃO, EQUIPE! ⚠️  ⏎ 🧐 Precisamos conferir bem os dados para n…»
    - Altera campos: «#AUTOMAÇÃO | PAGSOLICITADO»=Y
  - ramo «JA SOLICITADO» quando sempre (senão)
    - Comentário na linha do tempo: « ⏎ 🛑 OPA! PAGAMENTO JÁ SOLICITADO! ✋⚠️ ⏎  ⏎ O pagamento para {«FORNECEDOR»} já entrou na fila! 🔄 Para evitar duplicidade e confusão, siga este guia rápido: 👇 ⏎  ⏎ 👀 Dê uma olhada no campo "Comprovante…»
    - Mensagem no chat de Alê (Chatbot) para {Responsável}: «🛑 OPA! PAGAMENTO JÁ SOLICITADO! ✋⚠️ ⏎  ⏎ O pagamento para {«FORNECEDOR»} já entrou na fila! 🔄 Para evitar duplicidade e confusão, siga este guia rápido: 👇 ⏎  ⏎ 👀 Dê uma olhada no campo "Comprovante de Pagamento": ⏎  ⏎ 1️⃣ Tem arquivo lá? 📂 Show! O Pa…»

### Etapa «⚡ Enviar Pagamento | Fornecedor» (`DT2216_1596:UC_WM9NB5`)

Modelo **3096** «ENVIAR PAGAMENTO | FORNECEDOR» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 6 ações, 0 desligadas. Variáveis: Nome Produto, Cor do Produto.
- **SE** «ENVIO»
  - ramo «WHATSAPP» quando «ENVIAR | PEDIDO | FORNECEDOR» = «WHATSAPP»
    - «CONTATO WHATS» — Lê item em «Contato» (3) onde ID = {«CONTATOS ¦ FORNECEDOR»}; campos: «Primeiro nome», «Celular»
    - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Comprovante-Pagamento?ID-SPA=***&Nome=***&Telefone=***
  - ramo «EMAIL» quando «ENVIAR | PEDIDO | FORNECEDOR» = «E-MAIL»
    - «EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Prontinho! 🚀 PIX realizado com sucesso! ⏎  ⏎ 👇 Segue o comprovante em anexo. ⏎  ⏎ Assim que confirmar por aí, me avisa para eu pedir para o pessoal ir coletar? 🚚💨 ⏎  ⏎ Valeu!; arquivo={«COMPR…
  - ramo «WHATSAPP&EMAIL» quando «ENVIAR | PEDIDO | FORNECEDOR» = «WHATSAPP», «E-MAIL»
    - «CONTATO WHATS&EMAIL» — Lê item em «Contato» (3) onde ID = {«CONTATOS ¦ FORNECEDOR»}; campos: «Primeiro nome», «Celular»
    - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Comprovante-Pagamento?ID-SPA=***&Nome=***&Telefone=***
    - «EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Prontinho! 🚀 PIX realizado com sucesso! ⏎  ⏎ 👇 Segue o comprovante em anexo. ⏎  ⏎ Assim que confirmar por aí, me avisa para eu pedir para o pessoal ir coletar? 🚚💨 ⏎  ⏎ Valeu!; arquivo={«COMPR…

### Etapa «✨ Pagamento Validado | Fornecedor» (`DT2216_1596:SUCCESS`, sucesso)

Modelo **3074** «PAGAMENTO | VALIDADO | FORNECEDOR» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 4 ações, 0 desligadas.
- «ACOMPANHAMENTO ¦ PEDIDOS» — Cria item em «Acompanhamento | Pedidos» (2226); campos: Título={Título}; Criado por=Engel Oliveira (Analista de Compras); Responsável=Amanda Lima (Coordenação - Compras); «Disponível para todos»=Y; «Observadores»={«Observadores»}; Funil=1606; Etapa=«⚡ Status Pedido ¦ Fornecedor»; «LOCAL | ENTREGA»={«LOCAL ¦ ENTREGA ¦ FORNECEDOR»}; «ORDEM | COMPRA»={ID}; …
- Para cada item de Document PRODUCT_IDS «PRODUTOS»
  - Lê linha de produto {=A91815_17374_95782_56086:Value}
  - Inicia o BizProc 3098 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A44050_55314_39058_26382:ItemId}; parâmetros: IDProduto={=A20522_25774_75659_76031:RowProductId}; QtaProduto={=A20522_25774_75659_76031:RowQuantity}; PrecoProduto={=A20522_25774_75659_76031:RowPriceAccount}

### Etapa «⛔ Solicitar | Cancelamento | Pedido» (`DT2216_1596:FAIL`, fracasso)

Modelo **3076** «⛔ SOLICITAR | CANCELAMENTO | PEDIDO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 4 ações, 0 desligadas.
- **SE** «IMPORTADORA»
  - ramo «XBZ» quando «FORNECEDOR» = 123062
    - Chama webhook https://n8n.atomicabr.com.br/webhook/Cancelar-Pedido-XBZ?IDCard=***&NumeroPedido=***
    - Move para a etapa «✅ Ordem | Compra»
  - ramo «SPOT» quando «FORNECEDOR» = 123068
    - Chama webhook https://n8n.atomicabr.com.br/webhook-test/Cancelar-Pedido-SPOT?IDCard=***&NumeroPedido=***
    - Move para a etapa «✅ Ordem | Compra»
  - ramo «A ramificação de condições é complexa» quando (sem condição)


## Funil 1598 · Compras | Fabricado | Personalizado

Tela: https://promobrindes.bitrix24.com.br/crm/type/2216/automation/1598/

Sem robô e sem gatilho (8 etapas: Ordem | Compra → Solicitação | Pag | Entrada → Enviar | Pedido | Fornecedor → Pedido | Enviado → Pedido | Produção → Pendências → Bem sucedido → Mal sucedido).


## Funil 1600 · Compras | Fabricado | Liso

Tela: https://promobrindes.bitrix24.com.br/crm/type/2216/automation/1600/

Sem robô e sem gatilho (8 etapas: Ordem | Compra → Solicitação | Pag | Entrada → Enviar | Pedido | Fornecedor → Pedido | Enviado → Pedido | Produção → Pendências → Bem sucedido → Mal sucedido).


## Funil 1604 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/2216/automation/1604/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1668 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/2216/automation/1668/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1738 · Pedidos Cancelados

Tela: https://promobrindes.bitrix24.com.br/crm/type/2216/automation/1738/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
