# Robôs e gatilhos — Cotações | Fornecedores (entityTypeId 2074)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 4 funis · 1 com robô ou gatilho · 3 robôs/ações · 0 gatilhos.


## Funil 1432 · Cotação | Fornecedores

Tela: https://promobrindes.bitrix24.com.br/crm/type/2074/automation/1432/

10 etapas · 3 robôs/ações · 0 gatilhos.

### Etapa «Levantamento | Fornecedores | Secundários» (`DT2074_1432:PREPARATION`)

Modelo **2034** «Modelo de automação (DT2074_1432:PREPARATION)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 1 desligadas.
- Lê linha de produto {«Produtos»}
- Chama webhook https://webhook.atomicabr.com.br/webhook/*** ⏎ ?idnegocio={ID}&idproduto={=A12365_78507_94503_90162:PRODUCT_PARENT_ID} ⏎  ⏎ 
- «Log de produtos» — IMNotifyActivity: MessageSite=ID do item do produto: {=A12365_78507_94503_90162:ID} ⏎ Owner ID: {=A12365_78507_94503_90162:OWNER_ID} ⏎ Ownere Type: {=A12365_78507_94503_90162:OWNER_TYPE} ⏎ ID do Produto: {=A12365_78507_94503_90162:RowProductId} ⏎ ID do Produto Princip… **[DESLIGADO]**


## Funil 1442 · Histórico | Cotações | Fornecedores

Tela: https://promobrindes.bitrix24.com.br/crm/type/2074/automation/1442/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1466 · Cotação | Gravação

Tela: https://promobrindes.bitrix24.com.br/crm/type/2074/automation/1466/

Sem robô e sem gatilho (10 etapas: Cotação | Gravação → Levantamento | Fornecedores | Gravação → Lista | Transmissão | Gravação → Cotação | Semiautomática | Gravação → Cotação | Automática | Gravação → Ranking | Mais Barato → Ranking | Mais Rápido → Gravação | Selecionada → Bem sucedido → Mal sucedido).


## Funil 1468 · Visão 360º | Cotações

Tela: https://promobrindes.bitrix24.com.br/crm/type/2074/automation/1468/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
