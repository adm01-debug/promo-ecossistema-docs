# Robôs e gatilhos — Solicitação | Revenda (entityTypeId 2212)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 8 funis · 2 com robô ou gatilho · 52 robôs/ações · 0 gatilhos.


## Funil 1580 · ✅ Cot | Pronta Entrega | Liso

Tela: https://promobrindes.bitrix24.com.br/crm/type/2212/automation/1580/

10 etapas · 29 robôs/ações · 0 gatilhos.

### Etapa «▶ Solicitações | Compras» (`DT2212_1580:NEW`)

Modelo **2458** «SOLICITAÇÕES | COMPRAS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- Lê dados do usuário {«VENDEDOR»}
- Mensagem no chat de Alê (Chatbot) para {Responsável}: «Olá, {=Document:ASSIGNED_BY.UF_USR_1756060107270}! 🤝 ⏎  ⏎ Temos um novo pedido em andamento e precisamos da sua expertise para a aquisição dos materiais. Seguem os detalhes: ⏎  ⏎ 📦 Pedido: {«ÍTEM ¦ NEGOCIO»} ⏎ 🎉Material de Evento: {«MATERIAL ¦ EVENTO…»

### Etapa «⚡ Levantamento | Fornecedores» (`DT2212_1580:UC_0I8PKA`)

Modelo **3010** «LEVANTAMENTO | FORNECEDORES» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «PRODUTOS JA ADICIONADOS?»
  - ramo «SEM PRODUTOS» quando «#AUTOMAÇÃO | ADICIONA PRODUTOS RODOU?» = N
    - Lê linha de produto {«Produtos»}
    - Chama webhook https://webhook.atomicabr.com.br/webhook/***?ID_SPA=***&IDS_PRODUTOS=***&ID_PRODUTO_SPA=***&QUANTIDADE_PRODUTO=***&VALOR_PRODUTO=***
    - Altera campos: «#AUTOMAÇÃO | ADICIONA PRODUTOS RODOU?»=Y
  - ramo «COM PRODUTOS» quando sempre (senão)

### Etapa «✳ Lista | Transmissão | Fornecedores» (`DT2212_1580:UC_5Q0VA8`)

Modelo **3012** «LISTA | TRANSMISSÃO | FORNECEDORES» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «AUTOMAÇÃO JA RODOU»
  - ramo «NÃO» quando «#AUTOMAÇÃO | ADICIONA PRODUTOS RODOU?» = N
    - Adicionar item de produto: ProductId={«#AUTOMAÇÃO ¦ ID+PRODUTO»}; RowPriceAccount={«#AUTOMAÇÃO VALOR»}; RowQuantity={«#AUTOMAÇÃO ¦ QUANTIDADE»}
    - Inicia o BizProc 2942 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {ID}; parâmetros: 
    - Altera campos: «#AUTOMAÇÃO | ADICIONA PRODUTOS RODOU?»=Y; «#AUTOMAÇÃO | COTAÇÃO»=«DESMEMBRADA»
  - ramo «A ramificação de condições é complexa» quando (sem condição)

### Etapa «⚡ Cotação | Semi-automática» (`DT2212_1580:PREPARATION`)

Modelo **2462** «COTAÇÃO | SEMI-AUTOMÁTICA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 12 ações, 0 desligadas. Variáveis: Nome Produto, Cor do Produto.
- **SE** «ENVIAR COTAÇÃO»
  - ramo «WHATSAPP» quando «ENVIAR | PEDIDO | FORNECEDOR» = «WHATSAPP»
    - «CONTATO WHATS» — Lê item em «Contato» (3) onde ID = {«CONTATOS ¦ FORNECEDOR»}; campos: «Primeiro nome», «Telefone»
    - «PRODUTO WHATSAPP» — Lê linha de produto {«Produtos»}
    - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Mensagem-COT-Fornecedor-Compras?ID-SPA=***&Nome=***&Telefone=***&Produto=***&Quantidade=***&Cor=***&Texto=***
  - ramo «EMAIL» quando «ENVIAR | PEDIDO | FORNECEDOR» = «E-MAIL»
    - «PRODUTO EMAIL» — Lê linha de produto {«Produtos»}
    - «EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Olá, {«CONTATOS ¦ FORNECEDOR»}, Tudo bem com você? 👋😃 ⏎  ⏎ Estou precisando verificar a disponibilidade do item: ⏎ 🏷️ *{=A38769_76163_74002_48704:RowProductName}* ⏎  ⏎ Você teria em estoque n…
    - Comentário na linha do tempo: «🔔 Bot Alerta: Cotação enviada automaticamente! ⏎  ⏎ O orçamento para {=A2329_87669_88833_62292:NAME} foi disparado via E-mail. 🚀»
  - ramo «WHATSAPP&EMAIL» quando «ENVIAR | PEDIDO | FORNECEDOR» = «WHATSAPP», «E-MAIL»
    - «CONTATO WHATS&EMAIL» — Lê item em «Contato» (3) onde ID = {«CONTATOS ¦ FORNECEDOR»}; campos: «Primeiro nome», «Telefone»
    - «PRODUTO EMAIL&WHATSAPP» — Lê linha de produto {«Produtos»}
    - «EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Olá, {«CONTATOS ¦ FORNECEDOR»}, Tudo bem com você? 👋😃 ⏎  ⏎ Estou precisando verificar a disponibilidade do item: ⏎ 🏷️ *{=A2512_52677_35321_59690:RowProductName}* ⏎  ⏎ Você teria em estoque na…
    - Chama webhook https://n8n.atomicabr.com.br/webhook-test/Enviar-Mensagem-COT-Fornecedor-Compras?ID-SPA=***&Nome=***&Telefone=***&Produto=***&Quantidade=***&Cor=***&Texto=***
  - ramo «SEM SELECIONAR FORMA DE ENVIO» quando sempre (senão)
    - Comentário na linha do tempo: «✋ Ops! Quase lá... ⏎  ⏎ Precisamos saber onde enviar sua proposta. Por favor, selecione WhatsApp, E-mail ou ambos, antes de continuar.»
    - Move para a etapa «✳ Lista | Transmissão | Fornecedores»

### Etapa «✅ Fornecedor | Selecionado» (`DT2212_1580:SUCCESS`, sucesso)

Modelo **2468** «FORNECEDOR | SELECIONADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 9 ações, 0 desligadas. Variáveis: IDS.
- bloco «CARD CÓPIA ENVIADO PARA PIPELINE HISTÓRICO»
  - «Obter informação do item da SPA» — Lê item em «Solicitação | Revenda» (2212) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: «#AUTOMAÇÃO ¦ IDS COTAÇÃO»
  - «IDS» — Define variáveis: ids={=A62823_31377_59099_52865:UF_CRM_486_1766084269}
  - Para cada item de Variable ids «Iterador»
    - **SE** «Condição»
      - ramo «Igual» quando A69786_18371_5301_6201.Value = {ID}
      - ramo «Diferente» quando sempre (senão)
        - Atualiza item em «Solicitação | Revenda» (2212) onde ID = {=A69786_18371_5301_6201:Value}; campos: Funil=1588
  - bloco «CARD ORIGINAL ENVIADO PARA PIPELINE HISTÓRICO»
    - Atualiza item em «Solicitação | Revenda» (2212) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ORIGINAL»}; campos: Funil=1588
- «CRIAR ORDEM COMPRAS» — Cria item em «Ordem | Compra» (2216); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; «Observadores»=Danila Silva (Diretora - Financeiro); Funil=1596; Etapa=«✅ Ordem ¦ Compra»; «NEGÓCIO»={«NEGÓCIO»}; «CLIENTE | EMPRESA»={«CLIENTE ¦ EMPRESA»}; «VALOR | TOTAL»={«VALOR ¦ TOTAL»}; «DATA ENTREGA | PEDIDO»={«DATA ENTREGA…
- Para cada item de Document PRODUCT_IDS «ORDEM  COMPRA»
  - «PRODUTO ORDEM DE COMPRAS» — Lê linha de produto {=A18525_4517_66838_41492:Value}
  - Inicia o BizProc 3008 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A87523_27291_641_78942:ItemId}; parâmetros: IDProduto={=A90905_74888_17100_57153:RowProductId}; QuantitadeProduto={=A90905_74888_17100_57153:RowQuantity}; ValorProduto={=A90905_74888_17100_57153:RowPriceAccount}


## Funil 1588 · ⏱ Histórico | Produto

Tela: https://promobrindes.bitrix24.com.br/crm/type/2212/automation/1588/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1590 · Cot | Fabricado | Personalizado

Tela: https://promobrindes.bitrix24.com.br/crm/type/2212/automation/1590/

Sem robô e sem gatilho (11 etapas: Solicitações | Compras → Cotação | Fabricado | Personalizado → Levantamento | Fornecedores → Lista | Transmissão | Fornecedores → Cotação | Automática → Cotação | Semi-automática → Ranking + Barato → Ranking + Rápido → Pendências → Fornecedor | Selecionado → Mal sucedido).


## Funil 1592 · Cot | Fabricado | Liso

Tela: https://promobrindes.bitrix24.com.br/crm/type/2212/automation/1592/

Sem robô e sem gatilho (10 etapas: Solicitações | Compras → Cotação | Fabricado | Liso → Levantamento | Fornecedores → Lista | Transmissão | Fornecedores → Cotação | Semi-automática → Ranking + Barato → Ranking + Rápido → Pendências → Fornecedor | Selecionado → Mal sucedido).


## Funil 1594 · Cot | Gravação

Tela: https://promobrindes.bitrix24.com.br/crm/type/2212/automation/1594/

9 etapas · 23 robôs/ações · 0 gatilhos.

### Etapa «Levantamento | Fornecedores» (`DT2212_1594:PREPARATION`)

Modelo **3242** «LEVANTAMENTO | FORNECEDORES» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «SPAs CRIADAS?»
  - ramo «NÃO FORAM CRIADAS» quando «#AUTOMAÇÃO | ADICIONA PRODUTOS RODOU?» = N
    - Lê linha de produto {«Produtos»}
    - Chama webhook https://n8n.atomicabr.com.br/webhook/cot-compras-gravacao?ID_SPA=***&ID_PRODUTO_SPA=***&QUANTIDADE_PRODUTO=***&VALOR_PRODUTO=***
    - Altera campos: «#AUTOMAÇÃO | ADICIONA PRODUTOS RODOU?»=Y
  - ramo «JA FORAM CRIADAS» quando sempre (senão)

### Etapa «Lista | Transmissão | Fornecedores» (`DT2212_1594:CLIENT`)

Modelo **3244** «LISTA | TRANSMISSÃO | FORNECEDORES» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «JA CRIOU AS SPAs?»
  - ramo «NÃO FORAM CRIADAS» quando «#AUTOMAÇÃO | ADICIONA PRODUTOS RODOU?» = N
    - Adicionar item de produto: ProductId={«#AUTOMAÇÃO ¦ ID+PRODUTO»}; RowPriceAccount={«#AUTOMAÇÃO VALOR»}; RowQuantity={«#AUTOMAÇÃO ¦ QUANTIDADE»}
    - Lê item em «Empresa» (4) onde ID = {«FORNECEDOR»}; campos: Contato
    - Altera campos: Título=COT ¦ {«FORNECEDOR»} ¦ {«ÍTEM ¦ NEGOCIO»}; «#AUTOMAÇÃO | ADICIONA PRODUTOS RODOU?»=Y; «CONTATOS | FORNECEDOR»={=A94145_49451_88878_63055:CONTACT_ID}; «#AUTOMAÇÃO | BUSCAR GRAVAÇÃO JA RODOU?»=Y
  - ramo «SPAs CRIADAS» quando sempre (senão)

### Etapa «Cotação | Semi-automática» (`DT2212_1594:UC_NM1P4K`)

Modelo **3246** «COTAÇÃO | SEMI-AUTOMÁTICA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 12 ações, 0 desligadas.
- **SE** «ENVIAR COTAÇÃO»
  - ramo «WHATSAPP» quando «ENVIAR | PEDIDO | FORNECEDOR» = «WHATSAPP»
    - «OBTER PRODUTOS WHATSAPP» — Lê linha de produto {«Produtos»}
    - «OBTER CONTATO WHATS» — Lê item em «Contato» (3) onde ID = {«CONTATOS ¦ FORNECEDOR»}; campos: «Primeiro nome», «Telefone»
    - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Mensagem-Gravacao?ID-SPA=***&Nome=***&Telefone=***&Tecnica=***&Local=***&QTDCores=***&Tamanho=***&Produto=***&Texto=***&Quantidade=***
  - ramo «EMAIL» quando «ENVIAR | PEDIDO | FORNECEDOR» = «E-MAIL»
    - «OBTER PRODUTOS EMAIL» — Lê linha de produto {«Produtos»}
    - «EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Oi, {«CONTATOS ¦ FORNECEDOR»} Tudo joia por aí? ✨ ⏎  ⏎ Tô com um pedido aqui e precisava da sua ajuda para fechar o valor da personalização. Segue o que a gente precisa: ⏎  ⏎ 🔸 Item: {=A99473…
    - Comentário na linha do tempo: «🔔 Bot Alerta: Cotação enviada automaticamente! ⏎  ⏎ O orçamento para {«CONTATOS ¦ FORNECEDOR»} foi disparado via E-Mail. 🚀»
  - ramo «WHATSAPP & EMAIL» quando «ENVIAR | PEDIDO | FORNECEDOR» = «WHATSAPP», «E-MAIL»
    - «OBTER PRODUTOS WHATSAPP&EMAIL» — Lê linha de produto {«Produtos»}
    - «OBTER CONTATO WHATS&EMAIL» — Lê item em «Contato» (3) onde ID = {«CONTATOS ¦ FORNECEDOR»}; campos: «Primeiro nome», «Telefone»
    - «EMAIL» — Inicia o BizProc 3214 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«CONTATOS ¦ FORNECEDOR»}; parâmetros: mensagem=Oi, {«CONTATOS ¦ FORNECEDOR»} Tudo joia por aí? ✨ ⏎  ⏎ Tô com um pedido aqui e precisava da sua ajuda para fechar o valor da personalização. Segue o que a gente precisa: ⏎  ⏎ 🔸 Item: {=A28137…
    - Chama webhook https://n8n.atomicabr.com.br/webhook/Enviar-Mensagem-Gravacao?ID-SPA=***&Nome=***&Telefone=***&Tecnica=***&Local=***&QTDCores=***&Tamanho=***&Produto=***&Texto=***&Quantidade=***
  - ramo «SELECIONAR UMA OPÇAO» quando sempre (senão)
    - Comentário na linha do tempo: «✋ Ops! Quase lá... ⏎  ⏎ Precisamos saber onde enviar sua cotação. Por favor, selecione o Campo  ⏎ ENVIAR ¦ COTAÇÃO ¦ FORNECEDOR 👇  ⏎ WhatsApp, E-mail ou ambos, antes de continuar.»
    - Move para a etapa «Levantamento | Fornecedores»

### Etapa «✅ Fornecedor | Selecionado» (`DT2212_1594:SUCCESS`, sucesso)

Modelo **3256** «Modelo de automação (DT2212_1594:SUCCESS)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas. Variáveis: IDS.
- bloco «CARD CÓPIA ENVIADO PARA PIPELINE HISTÓRICO»
  - «Obter informação do item da SPA» — Lê item em «Solicitação | Revenda» (2212) onde ID = {UF_CRM_486_1765993892}; campos: «#AUTOMAÇÃO ¦ IDS COTAÇÃO»
  - «IDS» — Define variáveis: ids={=A44399_88761_69183_78576:UF_CRM_486_1766084269}
  - Para cada item de Variable ids «Iterador»
    - **SE** «Condição»
      - ramo «Igual» quando A93786_31346_2533_17603.Value = {ID}
      - ramo «Diferente» quando sempre (senão)
        - Atualiza item em «Solicitação | Revenda» (2212) onde ID = {=A93786_31346_2533_17603:Value}; campos: Funil=1730
- bloco «CARD ORIGINAL ENVIADO PARA PIPELINE HISTÓRICO»
  - Atualiza item em «Solicitação | Revenda» (2212) onde ID = {UF_CRM_486_1765993892}; campos: Funil=1730


## Funil 1632 · Homologação | Fornecedor

Tela: https://promobrindes.bitrix24.com.br/crm/type/2212/automation/1632/

Sem robô e sem gatilho (10 etapas: Validar | Fornecedor → Validação | Dados | Receita → Consulta | Escavador → Consulta | Financeira → Imagens | Google Street View → Comentários | Google → Info | Reclame Aqui → Validação | Presencial | Motoboy → Fornecedor | Validado → Risco de Fraude | Pendências).


## Funil 1666 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/2212/automation/1666/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1730 · ⏱ Histórico | Gravação

Tela: https://promobrindes.bitrix24.com.br/crm/type/2212/automation/1730/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
