# Robôs e gatilhos — Contratação (entityTypeId 1556)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 5 funis · 3 com robô ou gatilho · 3 robôs/ações · 0 gatilhos.


## Funil 536 · Contratação | Fase 1

Tela: https://promobrindes.bitrix24.com.br/crm/type/1556/automation/536/

9 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Exame | Admissional» (`DT1556_536:UC_J5I2N9`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | Copy SPA (Clonar SPA) | ao entrar na etapa (imediato) | — | Copia o item para funil 568 / etapa «Exame | Admissional» com título «{Título}» | — | sim |


## Funil 568 · Contratação | Fase 2

Tela: https://promobrindes.bitrix24.com.br/crm/type/1556/automation/568/

13 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Validar | Docs | Contabilidade» (`DT1556_568:UC_RQ1H7P`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | Copy SPA (Clonar SPA) | ao entrar na etapa (imediato) | — | Copia o item para funil 570 / etapa «Preenchimento | Docs | Internos | Contratação» com título «{Título}» | — | sim |


## Funil 570 · Contratação | Fase 3

Tela: https://promobrindes.bitrix24.com.br/crm/type/1556/automation/570/

8 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Digitalizar | Arquivar | Documentos | Assinados» (`DT1556_570:UC_J23EZ0`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | Copy SPA (Clonar SPA) | ao entrar na etapa (imediato) | — | Copia o item para funil 572 / etapa «Solicitação | TI | Usuário | Acessos» com título «{Título}» | — | sim |


## Funil 572 · Contratação | Fase 4

Tela: https://promobrindes.bitrix24.com.br/crm/type/1556/automation/572/

Sem robô e sem gatilho (8 etapas: Solicitação | TI | Usuário | Acessos → Cadastro | Ponto | Eletrônico → Solicitações | Estoque | Uniformes → Solicitações | Estoque | EPIs → Solicitações | Estoque | Kit On Boarding → Pendências → Bem sucedido → Mal sucedido).


## Funil 574 · Contratação | Fase 5

Tela: https://promobrindes.bitrix24.com.br/crm/type/1556/automation/574/

Sem robô e sem gatilho (8 etapas: Organizar | Estação | Trabalho → Entregar | Unifomes → Entregar | EPIs → Entregar | Kit | Onboarding → Início | On Boarding → Pendências → Bem sucedido → Mal sucedido).
