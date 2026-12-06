# Robôs e gatilhos — Acompanhamentos | Log (entityTypeId 1230)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 5 funis · 1 com robô ou gatilho · 14 robôs/ações · 0 gatilhos.


## Funil 194 · ✅ Acompanhamento | Transportadoras

Tela: https://promobrindes.bitrix24.com.br/crm/type/1230/automation/194/

8 etapas · 14 robôs/ações · 0 gatilhos.

### Etapa «Material | Recebido/Coletado | Transportadora» (`DT1230_194:NEW`)

Modelo **1488** «MATERIAL | RECEBIDO/COLETADO | TRANSPORTADORA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «TRANSPORTADPRA»
  - ramo «RODONAVES» quando «TRANSPORTADORAS» = 107168
    - Enquanto 1 «Enquanto houver Loop»
      - Chama webhook https://n8n.atomicabr.com.br/webhook/Acompanhar-Entrega-Rodonaves?IDCard=***&Protocolo=***&Evento=***
      - «PAUSA 2 HORAS» — Espera 2 h
  - ramo «A ramificação de condições é complexa» quando (sem condição)

### Etapa «Material Trânsito | Transportadora» (`DT1230_194:PREPARATION`)

Modelo **1490** «MATERIAL TRÂNSITO | TRANSPORTADORA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «TRANSPORTADPRA»
  - ramo «RODONAVES» quando «TRANSPORTADORAS» = 107168
    - Enquanto 1 «Enquanto houver Loop»
      - Chama webhook https://n8n.atomicabr.com.br/webhook/Acompanhar-Entrega-Rodonaves?IDCard=***&Protocolo=***&Evento=***
      - «PAUSA 2 HORAS» — Espera 2 h
  - ramo «A ramificação de condições é complexa» quando (sem condição)

### Etapa «Em Trânsito | Normal» (`DT1230_194:CLIENT`)

Modelo **1492** «EM TRÂNSITO | NORMAL» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 3 ações, 0 desligadas.
- **SE** «TRANSPORTADPRA»
  - ramo «RODONAVES» quando «TRANSPORTADORAS» = 107168
    - Enquanto 1 «Enquanto houver Loop»
      - Chama webhook https://n8n.atomicabr.com.br/webhook/Acompanhar-Entrega-Rodonaves?IDCard=***&Protocolo=***&Evento=***&NotaFiscal=***
      - «PAUSA 2 HORAS» — Espera 2 h
  - ramo «A ramificação de condições é complexa» quando (sem condição)

### Etapa «Material | Entregue» (`DT1230_194:UC_G4OBY2`)

Modelo **4436** «MATERIAL | ENTREGUE» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- Chama webhook https://n8n.atomicabr.com.br/webhook-test/Comprovante-Entrega-LOG?IDCard=***&IDGrupo=***&Evento=***&Cliente=***&Negocio=***

### Etapa «Entrega | Finalizada» (`DT1230_194:SUCCESS`, sucesso)

Modelo **1500** «CHEGADA | FILIAL DESTINO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 4 ações, 0 desligadas.
- «ENTREGAS ¦ LOG» — Cria item em «Entregas | Log» (1234); campos: Título={Título}; Criado por={Responsável}; Responsável={Responsável}; «Disponível para todos»=Y; Funil=212; Etapa=«Chegou ¦ Filial Destino»; «PREVISÃO DE ENTREGA»={«PREVISÃO ¦ ENTREGA»}; «#TIPOLOG»={«#TIPOLOG»}; «CAIXA G | A36 x L36 x C54»={«CAIXA G ¦ A36 x L36 x C54»}; «CAIXA GG | A40 x L50 x C060»…
- Para cada item de Document PRODUCT_IDS «Iterador»
  - Lê linha de produto {=A33490_62641_64494_24022:Value}
  - Inicia o BizProc 3146 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A13699_91852_98260_3182:ItemId}; parâmetros: IDProduto={=A58202_62132_60594_11198:RowProductId}; QtaProduto={=A58202_62132_60594_11198:RowQuantity}; PrecoProduto={=A58202_62132_60594_11198:RowPriceAccount}


## Funil 880 · Acompanhamento | Automático | API | Transportadoras

Tela: https://promobrindes.bitrix24.com.br/crm/type/1230/automation/880/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 882 · Acompanhamento | Manual | Transportadoras

Tela: https://promobrindes.bitrix24.com.br/crm/type/1230/automation/882/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1656 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/1230/automation/1656/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1676 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/1230/automation/1676/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
