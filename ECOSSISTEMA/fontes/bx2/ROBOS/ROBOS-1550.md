# Robôs e gatilhos — Recrutamento (entityTypeId 1550)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 6 funis · 1 com robô ou gatilho · 1 robôs/ações · 0 gatilhos.


## Funil 528 · Recrutamento

Tela: https://promobrindes.bitrix24.com.br/crm/type/1550/automation/528/

Sem robô e sem gatilho (10 etapas: Solicitação | Vaga → Planejamento | Vaga → Divulgação | Vaga → Inscritos → Triagem → Pré-Selecionados → Finalistas → Candidatos | Eliminados → Bem sucedido → Mal sucedido).


## Funil 532 · Processo | Seletivo | Fase 4

Tela: https://promobrindes.bitrix24.com.br/crm/type/1550/automation/532/

Sem robô e sem gatilho (8 etapas: Entrevistas Finais → Oferta | Emprego → Oferta | Emprego | Aceita → Fechamento | Vaga → Solicitação | Contratação | Candidato → Pendências → Bem sucedido → Mal sucedido).


## Funil 534 · Testes | Seleção

Tela: https://promobrindes.bitrix24.com.br/crm/type/1550/automation/534/

Sem robô e sem gatilho (13 etapas: Teste | Raciocínio | Lógico → Teste | Fit Cultural → Teste | Conhecimento | Técnico → Teste | Tecnologia | Teórico → Teste | Tecnologia | Prático → Teste | Inteligência | Emocional → Teste | Conhecimento | Métodos Ágeis → Teste | Argumentação | Telefone → Teste | Comunicação | Escrita → Teste | Comunicação | Oral → Teste | Comunicação | Oral → Bem sucedido → Mal sucedido).


## Funil 544 · Processo | Seletivo | Fase 1

Tela: https://promobrindes.bitrix24.com.br/crm/type/1550/automation/544/

16 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Consulta | Escavador» (`DT1550_544:UC_LUKMSE`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | [API & Webhooks] Request to API(Webhook) (rest_ec315e1140f463def43f0cfa6113a138) | ao entrar na etapa (imediato) | — | Robô de aplicativo que NÃO está mais instalado (sem nome na lista de robôs disponíveis): UseSubscription=Y; Url=https://webhook.atomicabr.com.br/webhook/RH-Escavador; MethodType=POST; ContentType=JSON; RequestData={ ⏎ "Dados": "{«CANDIDATO (A)»}", ⏎ "ID_Kanban": "{ID}" ⏎ }; Title=[API & Webhooks] Request to API(Webhook) [credenciais do robô omitidas] | — | sim |


## Funil 578 · Processo | Seletivo | Fase 2

Tela: https://promobrindes.bitrix24.com.br/crm/type/1550/automation/578/

Sem robô e sem gatilho (6 etapas: Aprovados | Processo | Seletivo | Fase 2 → Vídeo | Entrevista | Virtual → Aprovados | Fase 3 → Candidatos | Eliminados → Bem sucedido → Mal sucedido).


## Funil 580 · Processo | Seletivo | Fase 3

Tela: https://promobrindes.bitrix24.com.br/crm/type/1550/automation/580/

Sem robô e sem gatilho (8 etapas: Processo | Seletivo | Fase 3 → Enviar | Informações | Candidato → Entrevista | Pessoal → Bateria | Testes → Aprovados → Candidatos | Eliminados → Bem sucedido → Mal sucedido).
