# Robôs e gatilhos — Estoque | Entrada (entityTypeId 1478)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 6 funis · 2 com robô ou gatilho · 12 robôs/ações · 0 gatilhos.


## Funil 456 · Entrada | Suprimentos

Tela: https://promobrindes.bitrix24.com.br/crm/type/1478/automation/456/

Sem robô e sem gatilho (10 etapas: Entrada | Suprimentos → Triagem | Suprimentos → Peças | Aprovadas → Separação | Embalagem | Armazenamento → Entrada | Estoque | Sistema → Impressão | Etiquetas | Código Barra → Armazenamento → Pendências → Bem sucedido → Mal sucedido).


## Funil 460 · Entrada | Estoque | Liso

Tela: https://promobrindes.bitrix24.com.br/crm/type/1478/automation/460/

Sem robô e sem gatilho (10 etapas: Entrada | Estoque | Liso → Triagem → Peças | Aprovadas → Separação | Embalagem | Armazenamento → Entrada | Estoque | Sistema → Armazenamento → Impressão | Etiquetas | Código Barra → Pendências → Bem sucedido → Mal sucedido).


## Funil 462 · Entrada | Revenda | Liso

Tela: https://promobrindes.bitrix24.com.br/crm/type/1478/automation/462/

10 etapas · 2 robôs/ações · 0 gatilhos.

### Etapa «Triagem» (`DT1478_462:PREPARATION`)

Modelo **2154** «TRIAGEM» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- «*Criar tarefa» — Criar tarefa: Fields=Título=Executar Triagem - {Título}; Criado por={Responsável}; RESPONSIBLE_ID={«RESPONSÁVEL ¦ TRIAGEM»}; DESCRIPTION=Cliente: {«FORNECEDOR»} ⏎ Material: {«Produtos»} ⏎ Quantidade: {«QUANTIDADE ¦ ÍTENS ¦ PEDIDO»}; DEADLINE={{=dateadd({=System:No…
- «Fase = Peças Aprovadas» — Move para a etapa «Peças | Aprovadas | Triagem»


## Funil 464 · Entrada | Revenda | Personalizado

Tela: https://promobrindes.bitrix24.com.br/crm/type/1478/automation/464/

Sem robô e sem gatilho (8 etapas: Entrada | Revenda | Personalizado → Separação | Embalagem | Armazenamento → Entrada | Estoque | Sistema → Armazenamento → Impressão | Etiquetas | Código Barra → Pendências → Bem sucedido → Mal sucedido).


## Funil 734 · Entrada | Classificação

Tela: https://promobrindes.bitrix24.com.br/crm/type/1478/automation/734/

10 etapas · 10 robôs/ações · 0 gatilhos.

### Etapa «Recebimento | Mercadoria» (`DT1478_734:NEW`)

Modelo **2132** «Modelo de automação (DT1478_734:NEW)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- «Desmembrado = Não» — Altera campos: «CARD DESMEMBRADO?»=«Não»

### Etapa «Desmembrar | Pedidos» (`DT1478_734:UC_4Z823S`)

Modelo **2208** «DESMEMBRAR - PEDIDOS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 8 ações, 1 desligadas.
- Para cada item de Document UF_CRM_182_1764348113 «Iterador»
  - «Obter informação do item da SPA» — Lê item em «Gestão | Compras» (1186) onde ID = {=A12112_72107_33727_74654:Value}; campos: «ID do item CRM», «Link do item», «Link do item (BBcode)», «Horário de criação», ID, Título, «ID externo», «Criado em», «Atualizado em», Criado por, «Atualizado por», Responsável, «Disponível para todos», «Último contato», «Iniciado em», «Concluído em», Empresa, Contato, «Contatos», «Observadores», …
  - «Criar SPA» — Cria item em «Estoque | Entrada» (1478); campos: Título={=A27183_16793_49449_73022:TITLE}; Responsável={=A27183_16793_49449_73022:ASSIGNED_BY_ID}; «Disponível para todos»=Y; Empresa={=A27183_16793_49449_73022:COMPANY_ID}; Contato={=A27183_16793_49449_73022:CONTACT_ID}; «Contatos»={=A27183_16793_49449_73022:CONTACT_IDS}; Funil=734; Etapa=«Conferênc…
  - Para cada item de A27183_16793_49449_73022 PRODUCT_IDS «Iterador»
    - Lê linha de produto {=A89373_32524_63300_69251:Value}
    - Chama webhook https://webhook.atomicabr.com.br/webhook/*** ⏎ ?id_spa={=A84833_90673_95735_95955:ItemId}&id_produto={=A99731_53306_81015_32935:RowProductId} **[DESLIGADO]**
    - «Executar fluxo de trabalho » — Inicia o BizProc 2210 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A84833_90673_95735_95955:ItemId}; parâmetros: id_produro={=A99731_53306_81015_32935:RowProductId}; quantidade={=A99731_53306_81015_32935:RowQuantity}; valor={{=floatval({=A99731_53306_81015_32935:RowPriceAccount})}}
- «Fase = Bem Sucedido» — Move para a etapa «Bem sucedido»

### Etapa «Conferência | Produtos | Recebidos» (`DT1478_734:UC_2DATI6`)

Modelo **2134** «CONFERÊNCIA - PRODUTOS - RECEBIDOS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- «Desmembrado = Sim» — Altera campos: «CARD DESMEMBRADO?»=«Sim»


## Funil 1192 · Visão 360º | Estoque

Tela: https://promobrindes.bitrix24.com.br/crm/type/1478/automation/1192/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
