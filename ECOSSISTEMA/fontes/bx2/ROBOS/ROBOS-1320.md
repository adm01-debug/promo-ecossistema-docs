# Robôs e gatilhos — Fornecedores (entityTypeId 1320)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 7 funis · 2 com robô ou gatilho · 2 robôs/ações · 0 gatilhos.


## Funil 280 · Cadastro | Fornecedores | CNPJá

Tela: https://promobrindes.bitrix24.com.br/crm/type/1320/automation/280/

9 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Filtro | Seleção» (`DT1320_280:NEW`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | [API & Webhooks] Request to API(Webhook) (rest_ec315e1140f463def43f0cfa6113a138) | ao entrar na etapa (imediato) | — | Robô de aplicativo que NÃO está mais instalado (sem nome na lista de robôs disponíveis): UseSubscription=Y; Url=https://webhook.atomicabr.com.br/webhook/Fornecedores; MethodType=POST; ContentType=JSON; RequestData={ ⏎   "trigger": "filtro_aplicado", ⏎   "item_id": "{ID}", ⏎   "titulo": "{Título}", ⏎   "stage_id": "{Etapa}", ⏎   "filtros": { ⏎     "porte": "{«PORTE»}", ⏎     "tipo": "{«T… [credenciais do robô omitidas] | — | sim |


## Funil 844 · Cadastro | Fornecedores | Raspagem | Instagram

Tela: https://promobrindes.bitrix24.com.br/crm/type/1320/automation/844/

Sem robô e sem gatilho (9 etapas: Seleção | Link | Instagram → Automação | Raspagem → Cadastro | Realizado → Verificar | Duplicidade → Validação | Dados → Cadastrando → Pendências | Já Cadastradas → Bem sucedido → Mal sucedido).


## Funil 846 · Cadastro | Fornecedores | Agente IA

Tela: https://promobrindes.bitrix24.com.br/crm/type/1320/automation/846/

14 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Adicionar | Link | Info | Fornecedor» (`DT1320_846:NEW`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | [API & Webhooks] Request to API(Webhook) (rest_ec315e1140f463def43f0cfa6113a138) | ao entrar na etapa (imediato) | — | Robô de aplicativo que NÃO está mais instalado (sem nome na lista de robôs disponíveis): UseSubscription=Y; Url=https://n8n.atomicabr.com.br/webhook/***; MethodType=POST; ContentType=JSON; RequestData={ ⏎   "ID":"{ID}", ⏎   "LINK_PLANILHA":"{=Document:UF_CRM_108_1762340206 > printable}", ⏎   "RAMO":"{«RAMO DE ATIVIDADE - FORNECEDORES»}", ⏎   "tipo_fornecedor": "{«TIPO - FORNECEDOR»}", ⏎… [credenciais do robô omitidas] | — | sim |


## Funil 848 · Cadastro | Fornecedores | Google Maps

Tela: https://promobrindes.bitrix24.com.br/crm/type/1320/automation/848/

Sem robô e sem gatilho (10 etapas: Seleção | Cidade | Google Maps → Seleção | Ramo de Atividade → Automação | Raspagem → Validação | Dados → Verificar | Duplicidade → Cadastrando → Cadastro | Realizado → Pendências | Já Cadastradas → Bem sucedido → Mal sucedido).


## Funil 858 · Cadastro | Fornecedores | Raspagem | Amigos | Facebook

Tela: https://promobrindes.bitrix24.com.br/crm/type/1320/automation/858/

Sem robô e sem gatilho (9 etapas: Seleção | Facebook → Automação | Raspagem → Validação | Dados → Verificar | Duplicidade → Cadastrando → Cadastro | Realizado → Pendências | Já Cadastradas → Bem sucedido → Mal sucedido).


## Funil 860 · Cadastro | Fornecedores | Raspagem | Amigos | Facebook

Tela: https://promobrindes.bitrix24.com.br/crm/type/1320/automation/860/

Sem robô e sem gatilho (9 etapas: Seleção | Facebook → Automação | Raspagem → Validação | Dados → Verificar | Duplicidade → Cadastrando → Cadastro | Realizado → Pendências | Já Cadastradas → Bem sucedido → Mal sucedido).


## Funil 872 · Cadastro | Fornecedores | Planilhas

Tela: https://promobrindes.bitrix24.com.br/crm/type/1320/automation/872/

Sem robô e sem gatilho (5 etapas: Adicionar | Planilha → Preparar → Aprovação → Bem sucedido → Mal sucedido).
