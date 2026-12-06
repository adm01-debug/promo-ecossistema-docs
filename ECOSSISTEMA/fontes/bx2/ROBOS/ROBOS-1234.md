# Robôs e gatilhos — Entregas | Log (entityTypeId 1234)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 6 funis · 3 com robô ou gatilho · 3 robôs/ações · 0 gatilhos.


## Funil 212 · ✅ Seleção | Entrega

Tela: https://promobrindes.bitrix24.com.br/crm/type/1234/automation/212/

7 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Entrega | Transportadora» (`DT1234_212:CLIENT`)

Modelo **1030** «Modelo de automação (DT1234_212:CLIENT)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- Muda de funil para 214 / etapa «▶ Entrega | Transportadora»


## Funil 214 · Entrega | Transportadora

Tela: https://promobrindes.bitrix24.com.br/crm/type/1234/automation/214/

Sem robô e sem gatilho (6 etapas: ▶ Entrega | Transportadora → ✅ Em Rota de Entrega → ⚠ Entrega | Risco de Atraso → ⛔ Entrega | Atrasada → ✨ Material Entregue → ⚠ Pendências).


## Funil 216 · Entrega | Motorista Terceirizado

Tela: https://promobrindes.bitrix24.com.br/crm/type/1234/automation/216/

15 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Validar | Motorista» (`DT1234_216:UC_9EPKSR`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | Copy SPA (Clonar SPA) | ao entrar na etapa (imediato) | — | Copia o item para funil 218 / etapa «Validação | Motorista» com título «{Título}» | — | sim |


## Funil 218 · Validação | Motorista Terceirizado

Tela: https://promobrindes.bitrix24.com.br/crm/type/1234/automation/218/

9 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Motorista | Aprovado» (`DT1234_218:UC_85AQ46`)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | Copy SPA (Clonar SPA) | ao entrar na etapa (imediato) | — | Copia o item para funil 216 / etapa «Criar | Autorização | Retira» com título «{Título}» | — | sim |


## Funil 1694 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/1234/automation/1694/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1696 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/1234/automation/1696/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
