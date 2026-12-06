# Robôs e gatilhos — Empresas (Clientes) (entityTypeId 1316)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 5 funis · 1 com robô ou gatilho · 1 robôs/ações · 0 gatilhos.


## Funil 278 · Cadastro | Empresas | CNPJá

Tela: https://promobrindes.bitrix24.com.br/crm/type/1316/automation/278/

8 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Filtro | Seleção» (`DT1316_278:NEW`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | [API & Webhooks] Request to API(Webhook) (rest_ec315e1140f463def43f0cfa6113a138) | ao entrar na etapa (imediato) | — | Robô de aplicativo que NÃO está mais instalado (sem nome na lista de robôs disponíveis): UseSubscription=Y; Url=https://webhook.atomicabr.com.br/webhook/Empresas_Clientes; MethodType=POST; ContentType=JSON; RequestData={ ⏎   "trigger": "filtro_aplicado", ⏎   "item_id": "{ID}", ⏎   "titulo": "{Título}", ⏎   "stage_id": "{Etapa}", ⏎   "filtros": { ⏎     "porte": "{«PORTE»}", ⏎     "tipo":… [credenciais do robô omitidas] | — | sim |


## Funil 828 · Cadastro | Empresas | Raspagem | Instagram

Tela: https://promobrindes.bitrix24.com.br/crm/type/1316/automation/828/

Sem robô e sem gatilho (9 etapas: Seleção | Instagram | Concorrente → Automação | Raspagem → Validação | Dados → Verificar | Duplicidade → Cadastrando → Cadastrado | Realizado → Pendências | Já Cadastrado → Bem sucedido → Mal sucedido).


## Funil 832 · Cadastro | Empresas | Agente IA

Tela: https://promobrindes.bitrix24.com.br/crm/type/1316/automation/832/

Sem robô e sem gatilho (14 etapas: Adicionar | Link | Info | Empresa (Cliente) → Raspagem | Site → Raspagem | Instagram → Raspagem | LinkedIn → Raspagem | Facebook → Raspagem | Google Maps → Automação | CNPJá → Validação | Dados → Verificar | Duplicidade → Cadastrando → Cadastro | Realizado → Pendências | Já Cadastrado → Bem sucedido → Mal sucedido).


## Funil 862 · Cadastro | Empresas | Raspagem | LinkedIn

Tela: https://promobrindes.bitrix24.com.br/crm/type/1316/automation/862/

Sem robô e sem gatilho (9 etapas: Seleção | LinkedIn | Concorrente → Automação | Raspagem → Validação | Dados → Verificar | Duplicidade → Cadastrando → Cadastro | Realizado → Pendências | Já Cadastrado → Bem sucedido → Mal sucedido).


## Funil 884 · Atualização | Empresa | Dados | CNPJá

Tela: https://promobrindes.bitrix24.com.br/crm/type/1316/automation/884/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
