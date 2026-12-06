# Robôs e gatilhos — Prospecção | Fornecedores (entityTypeId 1806)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 2 funis · 1 com robô ou gatilho · 1 robôs/ações · 0 gatilhos.


## Funil 826 · Validação | Fornecedores

Tela: https://promobrindes.bitrix24.com.br/crm/type/1806/automation/826/

12 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Consulta | Escavador» (`DT1806_826:PREPARATION`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | [API & Webhooks] Request to API(Webhook) (rest_ec315e1140f463def43f0cfa6113a138) | ao entrar na etapa (imediato) | — | Robô de aplicativo que NÃO está mais instalado (sem nome na lista de robôs disponíveis): UseSubscription=Y; Url=https://webhook.atomicabr.com.br/webhook/Escavador-Fornecedor; MethodType=POST; ContentType=JSON; RequestData={ ⏎ "Nome_da_Fornecedor":"{«EMPRESA - FORNECEDOR»}", ⏎ "Id_Kanban":"{ID}" ⏎ }; Title=[API & Webhooks] Request to API(Webhook) [credenciais do robô omitidas] | — | sim |


## Funil 1252 · Prospecção | Fornecedores

Tela: https://promobrindes.bitrix24.com.br/crm/type/1806/automation/1252/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
