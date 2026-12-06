# Robôs e gatilhos — NF | Faturamento (entityTypeId 1474)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 3 funis · 1 com robô ou gatilho · 20 robôs/ações · 0 gatilhos.


## Funil 452 · Emissão | NF | Faturamento

Tela: https://promobrindes.bitrix24.com.br/crm/type/1474/automation/452/

12 etapas · 20 robôs/ações · 0 gatilhos.

### Etapa «Solicitações | NF | Faturamento» (`DT1474_452:NEW`)

Modelo **1148** «SOLICITAÇÕES | NF | FATURAMENTO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 6 ações, 0 desligadas.
- **SE** «TEM TRANSPORTADORA»
  - ramo « ⏎ SEM TRANSPORTADORA» quando «TRANSPORTADORA» empty (vazio)
    - Altera campos: «TIPO DE FRETE»=«PROPRIO»
  - ramo «A ramificação de condições é complexa» quando (sem condição)
- «OBTER ESTADO » — Lê dados de COMPANY {Empresa}
- **SE** «EMITIR POR»
  - ramo «BRASIL MARCAS» quando «BLING | PARA EMITIR NOTA» = «BRASIL MARCAS»
    - **SE** «NATUREZA DA OPERAÇÃO»
      - ramo «VENDA DENTRO DO ESTADO» quando A16524_90210_44547_11911.UF_CRM_1755645337311 = SP
        - Altera campos: «NATUREZA DA OPERAÇÃO»=«VENDAS DE MERCADORIAS DENTRO DO ESTADO»
      - ramo «VENDA FORA DO ESTADO» quando sempre (senão)
        - Altera campos: «NATUREZA DA OPERAÇÃO»=«VENDAS DE MERCADORIAS FORA DO ESTADO»
  - ramo «JOAO» quando «BLING | PARA EMITIR NOTA» = «JOAO BATISTA»
    - **SE** «NATUREZA DA OPERAÇÃO»
      - ramo «VENDA DENTRO DO ESTADO» quando A16524_90210_44547_11911.UF_CRM_1755645337311 = RR
        - Altera campos: «NATUREZA DA OPERAÇÃO»=«VENDAS DE MERCADORIAS DENTRO DO ESTADO»
      - ramo «VENDA FORA DO ESTADO» quando sempre (senão)
        - Altera campos: «NATUREZA DA OPERAÇÃO»=«VENDAS DE MERCADORIAS FORA DO ESTADO»

### Etapa «Emissão | Automática» (`DT1474_452:UC_IDFI2M`)

Modelo **1202** «EMISSÃO - AUTOMÁTICA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas.
- **SE** «EMISSÃO DE NOTA»
  - ramo «EMITIR NOTA» quando «#AUTOMAÇÃO | NOTA EMITIDA?» = N
    - **SE** «LOCAL DE ENTREGA»
      - ramo «FATURADO» quando «ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?» = «SIM»
        - «OBTER DADOS DA EMPRESA» — Lê dados de COMPANY {Empresa}
        - «OBTER DADOS TRANSPORTADORA» — Lê item em «Empresa» (4) onde ID = {«TRANSPORTADORA»}; campos: ID
        - Chama webhook https://n8n.atomicabr.com.br/webhook-test/nfe-bling?entityTypeId=***&idCard=***&contaFaturar=***&naturezaOperacao=***&tipoNota=***&cnpjCliente=***&TipoFrete=***&IDTransportadora=***&qtdVolumes=***&pesoBruto=***&pesoLiquido=***&IDCliente=***&ValorFrete=***
      - ramo «DIFERENTE» quando sempre (senão)
        - «OBTER DADOS TRANSPORTADORA ¦ DIFERENTE» — Lê item em «Empresa» (4) onde ID = {«TRANSPORTADORA»}; campos: ID
        - Chama webhook https://n8n.atomicabr.com.br/webhook-test/nfe-bling-endereco-diferente?entityTypeId=***&idCard=***&contaFaturar=***&naturezaOperacao=***&tipoNota=***&TipoFrete=***&IDTransportadora=***&qtdVolumes=***&pesoBruto=***&pesoLiquido=***&cnpjCliente=***&RazaoSocial=***&IE=***&Endereço=***&Cep=***&Cidade=***&Estado=***&ValorFrete=***
  - ramo «NOTA EMITIDA» quando sempre (senão)

### Etapa «NF | Faturamento | Emitida» (`DT1474_452:UC_SAAZCT`)

Modelo **1206** «NF - FATURAMENTO - EMITIDA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 9 ações, 0 desligadas.
- «OBTER DADOS EMPRESA» — Lê dados de COMPANY {Empresa}
- «OBTER DADOS COT LOG » — Lê item em «Cotações | Log» (1218) onde ID = {«#AUTOMAÇÃO ¦ IDCARD COTLOG»}; campos: «TIPO ¦ COLETA», «DATA ¦ COLETA»
- **SE** «Tipo de Nota»
  - ramo «FATURADA TRANSPORTE» quando «#AUTOMAÇÃO | IDCARD EXPSAIDA» !empty (vazio)
    - **SE** «TIPO COLETA»
      - ramo «TRANSPORTADORA» quando A27207_69640_66790_83794.«TIPO | COLETA» = «TRANSPORTADORA»
        - «SPA ¦ EXP SAIDA» — Atualiza item em «Expedição | Saídas» (1506) onde ID = {«#AUTOMAÇÃO ¦ IDCARD EXPSAIDA»}; campos: Etapa=«Impressão ¦ Nota Fiscal ¦ Etiquetas»; «TRANSPORTADORA»={«TRANSPORTADORA»}; «NOTA FISCAL»={«NOTA FISCAL»}; «ETIQUETA | TRANSPORTE»={«ETIQUETA ¦ TRANSPORTE»}; «DATA | COLETA»={=A9173_17941_11151_87007:UF_CRM_58_1775409860}
      - ramo «OUTRAS» quando sempre (senão)
        - «SPA ¦ EXP SAIDA» — Atualiza item em «Expedição | Saídas» (1506) onde ID = {«#AUTOMAÇÃO ¦ IDCARD EXPSAIDA»}; campos: Etapa=«Impressão ¦ Nota Fiscal ¦ Etiquetas»; «TRANSPORTADORA»={«TRANSPORTADORA»}; «NOTA FISCAL»={«NOTA FISCAL»}; «ETIQUETA | TRANSPORTE»={«ETIQUETA ¦ TRANSPORTE»}
    - «SPA ¦ ACOMPANHAMENTO» — Atualiza item em «Acompanhamentos | Log» (1230) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ACOMLOG»}; campos: «NOTA FISCAL»={«NOTA FISCAL»}
  - ramo «FATURADA SEM TRANSPORTE» quando sempre (senão)
- bloco «Mensagem de Cancelamento de Nota ¦ Alterar Pipeline  para Historico»
  - «PAUSA DE 20 HORAS » — Espera 20 h
  - Mensagem no chat de Alê (Chatbot) para Joaquim - Diretor (Diretor): «🚨 ALERTA DE PRAZO CRÍTICO: CANCELAMENTO DE NF 🚨 ⏎ 📢 Atenção Times Financeiro e Comercial: ⏎  ⏎ A nota fiscal do cliente  ⏎ {=A79327_21716_81923_8690:TITLE} (Referente ao Negócio: {«NEGOCIO»} já foi emitida há 20 horas! ⏰💨 ⏎  ⏎ ⏳ PRAZO RESTANTE: Temos…»
  - «PAUSA 24 HORAS» — Espera 4 h
  - Muda de funil para 1736 / etapa «Histórico | NF | Emitidas»


## Funil 698 · Tipos | Pagamento

Tela: https://promobrindes.bitrix24.com.br/crm/type/1474/automation/698/

Sem robô e sem gatilho (5 etapas: Pagamento | Boleto → Pagamento | PIX e Transferência → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1736 · Histórico | NF | Emitidas

Tela: https://promobrindes.bitrix24.com.br/crm/type/1474/automation/1736/

Sem robô e sem gatilho (3 etapas: Histórico | NF | Emitidas → Bem sucedido → Mal sucedido).
