# Robôs e gatilhos — Contas a Receber (entityTypeId 1674)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 4 funis · 1 com robô ou gatilho · 5 robôs/ações · 0 gatilhos.


## Funil 718 · Realizar Programação

Tela: https://promobrindes.bitrix24.com.br/crm/type/1674/automation/718/

5 etapas · 5 robôs/ações · 0 gatilhos.

### Etapa «Preparar» (`DT1674_718:PREPARATION`)

Modelo **1256** «Modelo de automação (DT1674_718:PREPARATION)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas.
- «Obter Dados de CRM» — Lê dados de COMPANY {UF_CRM_268_1758138428820}
- **SE** «Condição»
  - ramo «Brasil Marcas» quando UF_CRM_268_1758138428820 = 444033e95db5f92777ead4061df87c16
    - Chama webhook https://n8n.atomicabr.com.br/webhook-test/***?TITLE=***&OPPORTUNITY=***&COMPANY_ID=***&CONTACT_ID=***&STAGE_ID=***&PRODUCTS=***&DEAL_ID=***
    - Move para a etapa «Aprovação»
  - ramo «Promo Brindes» quando UF_CRM_268_1758138428820 = 732b09d681b0de3956485f7306a10781
    - Chama webhook https://n8n.atomicabr.com.br/webhook-test/***?TITLE=***&OPPORTUNITY=***&COMPANY_ID=***&CONTACT_ID=***&STAGE_ID=***&PRODUCTS=***&DEAL_ID=***
    - Move para a etapa «Aprovação»


## Funil 1244 · Boletos | Vencidos | Aberto

Tela: https://promobrindes.bitrix24.com.br/crm/type/1674/automation/1244/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1418 · ✅ Contas a Receber | Negócios

Tela: https://promobrindes.bitrix24.com.br/crm/type/1674/automation/1418/

Sem robô e sem gatilho (7 etapas: ▶ Negócio | Emitido → ⚠ Negócio | Entregue | Parcial → ✅ Negócio | Entregue | Total → ⚠ Negócio | Faturado | Parcial → ✅ Negócio | Faturado | Total → Bem sucedido → Mal sucedido).


## Funil 1420 · ▶ Contas a Receber | Pedido | Item

Tela: https://promobrindes.bitrix24.com.br/crm/type/1674/automation/1420/

Sem robô e sem gatilho (6 etapas: Pedido | Produção → Pedido | Produção → Pedido | Entregue | Parcial → Pedido | Entregue | Total → Bem sucedido → Mal sucedido).
