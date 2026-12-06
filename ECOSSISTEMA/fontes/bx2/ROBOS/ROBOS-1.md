# Robôs e gatilhos — Lead (entityTypeId 1)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 1 funis · 1 com robô ou gatilho · 7 robôs/ações · 0 gatilhos.


## Funil None · (sem funil)

Tela: https://promobrindes.bitrix24.com.br/crm/lead/automation/0/

10 etapas · 7 robôs/ações · 0 gatilhos.

### Etapa «Não designado» (`NEW`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | Notification (Mensagem da Rede Social) | ao entrar na etapa (imediato) | — | Notificação para {Responsável}: «New lead created: {ID} {Título} ⏎  ⏎ Process the new lead. Fill in the form and plan your activities. ⏎  ⏎ Move the lead to the next status, or convert it to a deal.» | {Responsável} | sim |
| 2 | Notification (Mensagem da Rede Social) | 1 dia(s) depois (agora); após o robô anterior | — | Notificação para {Responsável}: «Congratulations! You're now working on the deal {ID} {Título} ⏎  ⏎ Remember: your goal is to convert the lead. Advance the lead forward across the funnel by completing planned activities.» | {Responsável} | sim |
| 3 | Control (Notificar supervisor) | 3 dia(s) depois (agora) | — | Aviso de controle para chefe do responsável: «Attention! The lead {ID} {Título} has already been three days into status {Etapa}  ⏎  ⏎ Responsible person has been notified accordingly, however no action was taken. ⏎  ⏎ Responsible person: {ASSIGNED_BY}» | Para supervisor | sim |

### Etapa «Clientes | Catalogar» (`IN_PROCESS`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | Notification (Mensagem da Rede Social) | ao entrar na etapa (imediato) | — | Notificação para {Responsável}: «Congratulations! You're now working on the deal {ID} {Título} ⏎  ⏎ Remember: your goal is to convert the lead. Advance the lead forward across the funnel by completing planned activities.» | {Responsável} | sim |
| 2 | Control (Notificar supervisor) | 3 dia(s) depois (agora) | — | Aviso de controle para chefe do responsável: «Attention! The lead {ID} {Título} has already been three days into status {Etapa}  ⏎  ⏎ Responsible person has been notified accordingly, however no action was taken. ⏎  ⏎ Responsible person: {ASSIGNED_BY}» | Para supervisor | sim |

### Etapa «Processada» (`PROCESSED`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | Notification (Mensagem da Rede Social) | ao entrar na etapa (imediato) | — | Notificação para {Responsável}: «Congratulations! You're now working on the deal {ID} {Título} ⏎  ⏎ Remember: your goal is to convert the lead. Advance the lead forward across the funnel by completing planned activities.» | {Responsável} | sim |
| 2 | Control (Notificar supervisor) | 3 dia(s) depois (agora) | — | Aviso de controle para chefe do responsável: «Attention! The lead {ID} {Título} has already been three days into status {Etapa}  ⏎  ⏎ Responsible person has been notified accordingly, however no action was taken. ⏎  ⏎ Responsible person: {ASSIGNED_BY}» | Para supervisor | sim |
