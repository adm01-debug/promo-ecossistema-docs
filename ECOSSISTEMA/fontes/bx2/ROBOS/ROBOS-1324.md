# Robôs e gatilhos — Transportadoras (entityTypeId 1324)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 3 funis · 1 com robô ou gatilho · 1 robôs/ações · 0 gatilhos.


## Funil 282 · Cadastro | Transportadoras | CNPJá

Tela: https://promobrindes.bitrix24.com.br/crm/type/1324/automation/282/

8 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Filtro | Seleção» (`DT1324_282:NEW`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | [API & Webhooks] Request to API(Webhook) (rest_ec315e1140f463def43f0cfa6113a138) | ao entrar na etapa (imediato) | — | Robô de aplicativo que NÃO está mais instalado (sem nome na lista de robôs disponíveis): UseSubscription=Y; Url=https://webhook.atomicabr.com.br/webhook/Transportadora; MethodType=POST; ContentType=JSON; RequestData={ ⏎   "trigger": "filtro_aplicado", ⏎   "item_id": "{ID}", ⏎   "titulo": "{Título}", ⏎   "stage_id": "{Etapa}", ⏎   "filtros": { ⏎     "porte": "{«Porte»}", ⏎     "tipo": "{… [credenciais do robô omitidas] | — | sim |


## Funil 850 · Cadastro | Transportadoras | Guias

Tela: https://promobrindes.bitrix24.com.br/crm/type/1324/automation/850/

Sem robô e sem gatilho (9 etapas: Site | Raspagem → Automação | Raspagem | Site → Validação | Dados → Verificar | Duplicidade → Cadastrando → Cadastro | Realizado → Pendências | Já Cadastrada → Bem sucedido → Mal sucedido).


## Funil 854 · Cadastro | Transportadoras | Agente IA

Tela: https://promobrindes.bitrix24.com.br/crm/type/1324/automation/854/

Sem robô e sem gatilho (11 etapas: Requisição | Cadastro | Empresa → Busca | Google → Busca | Instagram → Busca | Google Maps → Busca | CNPJá → Verificar | Duplicidade → Cadastrando → Cadastro | Realizado → Pendências | Já Cadastrada → Bem sucedido → Mal sucedido).
