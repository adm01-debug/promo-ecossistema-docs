# Robôs e gatilhos — Orçamento (entityTypeId 7)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 1 funis · 1 com robô ou gatilho · 45 robôs/ações · 0 gatilhos.


## Funil None · (sem funil)

Tela: https://promobrindes.bitrix24.com.br/crm/configs/automation/QUOTE/0/

11 etapas · 45 robôs/ações · 0 gatilhos.

### Etapa «⚠ Solicitações | Orçamento» (`DRAFT`)

Modelo **486** «Modelo de automação (DRAFT)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- «Obter Dados de CRM» — Lê dados de COMPANY {Empresa}
- Altera campos: Título=ORÇAMENTO - {=A4643_35204_11104_12759:TITLE} - {ID}

### Etapa «✨ Solicitação | Layout» (`UC_1AS4M3`)

Modelo **522** «SOLICITAÇÃO - LAYOUT» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 9 ações, 0 desligadas.
- **SE** «Condição»
  - ramo «Ja rodou» quando «#AUTOMAÇÃO | SOLICITAÇÃO DE LAYOUT RODOU?» = Y
  - ramo «Primeira Vez» quando sempre (senão)
    - «Obter Dados EMPRESA » — Lê dados de COMPANY {Empresa}
    - Mensagem no chat de Alê (Chatbot) para Heloisa Santos (Coordenação - Arte - Criação): «🎨 Solicitação de Artes – ORÇAMENTO - {=A45638_59462_44737_99521:TITLE} - {ID}. ⏎  ⏎ Oi, Helô 🌟 ⏎ {=Document:ASSIGNED_BY.UF_USR_1756060107270} acabou de enviar uma nova solicitação de artes ⏎ Vamos continuar arrasando nos layouts mais incríveis do mul…»
    - «CRIAR SPA ARTES CRIAÇÃO» — Cria item em «Artes | Criação» (1114); campos: Título={Título}; Criado por={Responsável}; Responsável={Responsável}; «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=52; Etapa=«⏱ Aguardando ¦ Fila ¦ Criação»; «Orçamento»={ID}; «COORDENADOR | ARTES»=Heloisa Santos (Coordenação - Arte - Criação); «BRIEFING | LAYOUT | CRIAÇÃO»…
    - Para cada item de Document PRODUCT_IDS «Iterador»
      - Lê linha de produto {=A90422_19046_10666_19607:Value}
      - Inicia o BizProc 2026 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A48336_91427_88484_17059:ItemId}; parâmetros: IDProduto={=A6111_91757_74526_6441:RowProductId}; QtaProduto={=A6111_91757_74526_6441:RowQuantity}; PrecoProduto={=A6111_91757_74526_6441:RowPriceAccount}
    - «Bate Papo Orçamento» — Cria chat em grupo «{Título}» com group_hr4, {Responsável}, Alê (Chatbot)
    - Altera campos: «DATA/HORA | SOLICITAÇÃO | ARTE»={=System:NowLocal}
    - Enviar mensagem para bate-papo em grupo: ChatId={=A51711_5192_25551_59638:ChatId}; FromMember=Alê (Chatbot); MessageTemplate=plain; MessageFields=MessageText=Olá, pessoal! 👋 Tudo bem? ⏎  ⏎ Este grupo foi criado especialmente para cuidarmos dos Layouts deste Orçamento com todo carinho e orga…

### Etapa «⚡ Revisão | Layout» (`UC_E19GJC`)

Modelo **498** «REVISÃO - LAYOUT» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- «Empresa» — Lê dados de COMPANY {Empresa}
- «Notificação 15» — Mensagem no chat de Alê (Chatbot) para {Responsável}: «{=Document:ASSIGNED_BY.UF_USR_1756060107270}, o Time de Artes acabou de enviar ORÇAMENTO - {Título} ⏎ Vamos revisar rapidão e encaminhar para nosso Cliente mega especial?🚀 ⏎ »

### Etapa «⚠ Correção | Layout» (`UC_JYOJ5L`)

Modelo **1716** «CORREÇÃO - LAYOUT» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 1 desligadas. Variáveis: IDCordenador.
- **SE** «Condição»
  - ramo «JA RODOU» quando «#AUTOMAÇÃO | CORREÇÃO DE LAYOUT JÁ RODOU?» = Y
  - ramo «A ramificação de condições é complexa» quando (sem condição)
    - Atualiza item em «Artes | Criação» (1114) onde ID = {«#AUTOMAÇÃO ¦ ID CARD ¦ COORDENAÇÃO»}; campos: Etapa=«⚠ Correção ¦ Layout»; «MOTIVO | CORREÇÃO LAYOUT»={«MOTIVO ¦ CORREÇÃO ¦ LAYOUT»}
    - «Obter Dados Empresa» — Lê dados de COMPANY {Empresa}
    - «Notificação 16» — Mensagem no chat de Alê (Chatbot) para {Responsável}: «{=Document:ASSIGNED_BY.UF_USR_1756060107270}, a correção do {Título}, acabou de ser enviada ao Time de Artes. ⏎ Se o ajuste for desafiante, vamos detalhar melhor no Grupo de Bate Papo, ou mesmo dar uma ligadinha para informar todos os detalhes. 😎 ⏎ » **[DESLIGADO]**

### Etapa «⚡ Revisão PDF | Orçamento» (`UC_SB5402`)

Modelo **1506** «Modelo de automação (UC_SB5402)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- «Notificação 17» — Mensagem no chat de Alê (Chatbot) para {Responsável}: «{=Document:ASSIGNED_BY.UF_USR_1756060107270}, vamos analisar com bastante atenção cada detalhe do Orçamento!🧐 ⏎ Se algo errado for enviado ao Cliente, 🥵Vai dar muito trabalho para nós consertarmos depois. ⏎ »

### Etapa «✅ Enviar | Orçamento | Arte | Cliente» (`UC_C8RG8S`)

Modelo **1714** «ENVIAR | ORÇAMENTO | ARTE | CLIENTE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 19 ações, 0 desligadas.
- **SE** «Condição»
  - ramo «WHATSAPP» quando «ENVIAR | PROPOSTA | ORÇAMENTO» = «WHATSAPP»
    - «CONTATOS WHATS» — Lê dados de CONTACT {Contato}
    - Robô de aplicativo «[WhatsApp por Whatcrm] [whatcrm] WhatsApp»: SetStatusMessage=Y; StatusMessage=Waiting for application response; UseSubscription=Y; TimeoutDurationType=s; line=line.44; message=Ola {=A51439_4230_40794_24929:NAME}, Tudo bem? 👋 ⏎  ⏎ 🌟 Preparei a proposta comercial que conversamos com muito carinho. Pensei em cada detalhe para que o resultado fin… [credenciais do robô omitidas]
    - Robô de aplicativo «[WhatsApp por Whatcrm] [whatcrm] WhatsApp»: SetStatusMessage=Y; StatusMessage=Waiting for application response; UseSubscription=Y; TimeoutDurationType=s; line=line.44; file={=Document:UF_CRM_QUOTE_1765016616 > shortlink}; option=MOBILE; send_to_open_line=Y; Title=[WhatsApp por Whatcrm] [whatcrm] WhatsApp [credenciais do robô omitidas]
    - Robô de aplicativo «[WhatsApp por Whatcrm] [whatcrm] WhatsApp»: SetStatusMessage=Y; StatusMessage=Waiting for application response; UseSubscription=Y; TimeoutDurationType=s; line=line.44; message=Olha que top que ficou com a sua marca aplicada! 😍👇 ⏎ Podemos manter assim? Se der o OK, já mando para a produção! 🚀; file={=Document:UF_CRM_QUOTE_1763967934850 > short… [credenciais do robô omitidas]
    - «ENVIO DE MENSAGEM» — Comentário na linha do tempo: «📤 WhatsApp Enviado com Sucesso! ⏎  ⏎ A proposta comercial e Layout foi disparada para o cliente. 💸 ⏎  ⏎ 📱 Canal: WhatsApp ⏎  ⏎ O robô já fez a parte dele. Agora é aguardar o retorno! ⏳»
    - Move para a etapa «✳ Negociação | Valores | Prazos»
  - ramo «EMAIL» quando «ENVIAR | PROPOSTA | ORÇAMENTO» = «E-MAIL»
    - «EMAIL» — Lê dados de CONTACT {Contato}
    - «Orçamento» — Enviar e-mail: Subject=Orçamento ; MessageText=Ola {=A98659_35817_46313_25094:NAME}! Tudo joia? 👋 ⏎  ⏎ Lembra que falamos sobre os seus brindes personalizados? A nossa equipe de criação se empolgou aqui e o resultado ficou incrível! ⏎  ⏎ Juntei tudo neste e-mail pa…
    - Comentário na linha do tempo: «📧 E-mail Enviado com Sucesso! ⏎  ⏎ A automatização acabou de enviar a Proposta e o Layout para o cliente {Nome do Contacto}. 🚀 ⏎  ⏎ 📦 Conteúdo: Orçamento + Maqueta Virtual. ⏳ Próximo passo: Aguardar a…»
    - Move para a etapa «✳ Negociação | Valores | Prazos»
  - ramo «WHATSAPP & EMAIL» quando «ENVIAR | PROPOSTA | ORÇAMENTO» = «WHATSAPP + EMAIL»
    - «CONTATO WHATS E EMAIL» — Lê dados de CONTACT {Contato}
    - Robô de aplicativo «[WhatsApp por Whatcrm] [whatcrm] WhatsApp»: SetStatusMessage=Y; StatusMessage=Waiting for application response; UseSubscription=Y; TimeoutDurationType=s; line=line.44; message=Ola {=A51439_4230_40794_24929:NAME}, Tudo bem? 👋 ⏎  ⏎ 🌟 Preparei a proposta comercial que conversamos com muito carinho. Pensei em cada detalhe para que o resultado fin… [credenciais do robô omitidas]
    - Robô de aplicativo «[WhatsApp por Whatcrm] [whatcrm] WhatsApp»: SetStatusMessage=Y; StatusMessage=Waiting for application response; UseSubscription=Y; TimeoutDurationType=s; line=line.44; file={=Document:UF_CRM_QUOTE_1765016616 > shortlink}; option=MOBILE; send_to_open_line=Y; Title=[WhatsApp por Whatcrm] [whatcrm] WhatsApp [credenciais do robô omitidas]
    - Robô de aplicativo «[WhatsApp por Whatcrm] [whatcrm] WhatsApp»: SetStatusMessage=Y; StatusMessage=Waiting for application response; UseSubscription=Y; TimeoutDurationType=s; line=line.44; message=Olha que top que ficou com a sua marca aplicada! 😍👇 ⏎ Podemos manter assim? Se der o OK, já mando para a produção! 🚀; file={=Document:UF_CRM_QUOTE_1763967934850 > short… [credenciais do robô omitidas]
    - «Orçamento» — Enviar e-mail: Subject=Orçamento ; MessageText=Ola {=A98659_35817_46313_25094:NAME}! Tudo joia? 👋 ⏎  ⏎ Lembra que falamos sobre os seus brindes personalizados? A nossa equipe de criação se empolgou aqui e o resultado ficou incrível! ⏎  ⏎ Juntei tudo neste e-mail pa…
    - Comentário na linha do tempo: «📧 Combo Enviado! (Proposta + Layout) ⏎  ⏎ O e-mail completo foi disparado para {Nome do Contato}. 🚀 ⏎  ⏎ 📦 Conteúdo: Orçamento + Prévia da Arte. 🎯 Objetivo: Aprovação total imediata. ⏎  ⏎ Aguarde o re…»
    - Move para a etapa «✳ Negociação | Valores | Prazos»
  - ramo «NÃO SELECIONADO» quando sempre (senão)
    - «Atenção» — Comentário na linha do tempo: «🛑 Ops! Não sei por onde enviar. 🤷‍♂️ ⏎  ⏎ A automação de envio foi iniciada, mas o campo "Enviar Proposta" (WhatsApp ou E-mail) não foi selecionado. ⏎  ⏎ ⚠️ Ação Necessária: ⏎  ⏎ Marque se devemos env…»
    - Move para a etapa «⚡ Revisão PDF | Orçamento»

### Etapa «✅ Orçamento Aprovado | Sucesso!!!» (`APPROVED`, sucesso)

Modelo **490** «Modelo de automação (APPROVED)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 9 ações, 0 desligadas.
- «Obter Dados Contato» — Lê dados de CONTACT {Contato}
- «Notificação 29» — Mensagem no chat de Alê (Chatbot) para {Responsável}: «UAU conseguimos {=Document:ASSIGNED_BY.UF_USR_1756060107270}! 🎉🥳 Sabia que você ia Brilhar em mais essa! ✨ Agora precisamos ser bem didáticos e metódicos ✍️ para não decepcionar o {=A94563_86998_10538_70132:NAME}, ele confiou em você para a realizaçã…»
- «EMPRESA» — Lê dados de COMPANY {Empresa}
- Cria item em «Negócio» (2); campos: Responsável={Responsável}; Funil=30; Etapa=«⚡ Validar Dados ¦ Emitir Pedido»; Contato={Contato}; Empresa={Empresa}; «FRETE»={«FRETE»}; «PRAZO | ENTREGA»={«PRAZO ¦ ENTREGA»}; «PROPOSTA | COMERCIAL»={«PROPOSTA ¦ COMERCIAL»}; «ARTE IGUAL | PEDIDO ANTERIOR?»={«ARTE IGUAL ¦ PEDIDO ANTERIOR»}; «REPETIÇÃO …
- Para cada item de Document PRODUCT_IDS «PRODUTOS»
  - Lê linha de produto {=A12513_70690_17162_90924:Value}
  - Inicia o BizProc 2496 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A54798_90782_30882_99334:ItemId}; parâmetros: IDProduto={=A1909_27463_71111_47765:RowProductId}; QuantitadeProduto={=A1909_27463_71111_47765:RowQuantity}; ValorProduto={=A1909_27463_71111_47765:RowPriceAccount}
  - Inicia o BizProc 2510 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A54798_90782_30882_99334:ItemId}; parâmetros: 
  - Inicia o BizProc 2720 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A54798_90782_30882_99334:ItemId}; parâmetros: 
