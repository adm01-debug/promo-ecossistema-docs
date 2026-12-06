# Robôs e gatilhos — Fechamento | O.S (entityTypeId 1118)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 3 funis · 1 com robô ou gatilho · 2 robôs/ações · 0 gatilhos.


## Funil 54 · ✅ Fechamento | O.S

Tela: https://promobrindes.bitrix24.com.br/crm/type/1118/automation/54/

10 etapas · 2 robôs/ações · 0 gatilhos.

### Etapa «▶ Solicitações | Fechamento» (`DT1118_54:UC_0VDIAR`)

Modelo **3078** «SOLICITAÇÕES | FECHAMENTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- Mensagem no chat de Alê (Chatbot) para {«COORDENADOR ¦ FECHAMENTO»}: «Atenção: {Título} Liberado! 🚀 ⏎  ⏎ Fala, {=Document:ASSIGNED_BY.UF_USR_1756060107270}! Tudo certo? 👊 ⏎  ⏎ O Pedido {UF_CRM_26_1765312086} acaba de avançar no fluxo! Já pode seguir com o fechamento do arquivo e da OS. 🎨✨ ⏎  ⏎ O setor de compras já foi…»

### Etapa «✅ Fechamento | Finalizado» (`DT1118_54:SUCCESS`, sucesso)

Modelo **1458** «FECHAMENTO | FINALIZADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- Atualiza item em «Ordem | Compra» (2216) onde «#AUTOMAÇÃO | IDTEM | NEGOCIO» = {«Item ¦ Negócio»}; campos: «LAYOUT | ARQUIVO | JPG»={«LAYOUT ¦ ARQUIVO ¦ JPG»}


## Funil 1268 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/1118/automation/1268/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1462 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/1118/automation/1462/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
