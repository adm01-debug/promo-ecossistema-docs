# Robôs e gatilhos — Boleto Bancário (entityTypeId 1238)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 4 funis · 1 com robô ou gatilho · 1 robôs/ações · 0 gatilhos.


## Funil 236 · ✅ Emissão Boleto

Tela: https://promobrindes.bitrix24.com.br/crm/type/1238/automation/236/

10 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «Emissão | Automática» (`DT1238_236:CLIENT`)

Modelo **1196** «Modelo de automação (DT1238_236:CLIENT)» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- Chama webhook https://webhook.atomicabr.com.br/webhook/***?empresa=***&valor=*** > printable}&razao_social={«RAZÃO SOCIAL»}&banco={«BANCO ¦ CONTA ¦ FATURAMENTO»}&qtd_parcelas={«QUANTIDADE PARCELAS»}&prazo_parcela={«PRAZO ¦ ENTRE ¦ PARCELAS»}&vencimento={«DATA ¦ VENCIMENTO ¦ 1ª PARCELA»}&empresa={Empresa}


## Funil 1452 · ⚡ Status | Pagamento | Boleto

Tela: https://promobrindes.bitrix24.com.br/crm/type/1238/automation/1452/

Sem robô e sem gatilho (10 etapas: Aguardando | Pagamento → Vence | Essa Semana → Vence | Hoje → Boletos | Pagos → Vencido | 01 Dia → Vencido | 03 Dias → Vencido | 07 Dias → Inadimplente → Bem sucedido → Mal sucedido).


## Funil 1454 · ⚠ Fluxo de Cadência | Cobrança

Tela: https://promobrindes.bitrix24.com.br/crm/type/1238/automation/1454/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1456 · ⏱ Histórico | Boletos

Tela: https://promobrindes.bitrix24.com.br/crm/type/1238/automation/1456/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
