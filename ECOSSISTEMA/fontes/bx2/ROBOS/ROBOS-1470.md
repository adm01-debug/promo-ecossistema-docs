# Robôs e gatilhos — NF | Simples Remessa (entityTypeId 1470)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 2 funis · 1 com robô ou gatilho · 13 robôs/ações · 0 gatilhos.


## Funil 450 · Nota Fiscal | Simples Remessa

Tela: https://promobrindes.bitrix24.com.br/crm/type/1470/automation/450/

8 etapas · 13 robôs/ações · 0 gatilhos.

### Etapa «Solicitações | NF | Simples Remessa» (`DT1470_450:NEW`)

Modelo **1238** «SOLICITAÇÕES | NF | SIMPLES REMESSA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- **SE** «TEM TRANSPORTADORA»
  - ramo «SEM TRANSPORTADORA» quando «TRANSPORTADORA» empty (vazio)
    - Altera campos: «TIPO DE FRETE»=«PROPRIO»
  - ramo «A ramificação de condições é complexa» quando (sem condição)

### Etapa «Emissão | Automática» (`DT1470_450:CLIENT`)

Modelo **1242** «EMISSÃO - AUTOMÁTICA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas.
- **SE** «EMISSÃO DE NOTA»
  - ramo «EMITIR NOTA» quando «#AUTOMAÇÃO | NOTA EMITIDA?» = N
    - **SE** «LOCAL DE ENTREGA»
      - ramo «FATURADO» quando «ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?» = «SIM»
        - «OBTER DADOS DA EMPRESA» — Lê dados de COMPANY {Empresa}
        - «OBTER DADOS TRANSPORTADORA» — Lê item em «Empresa» (4) onde ID = {«TRANSPORTADORA»}; campos: ID
        - Chama webhook https://webhook.atomicabr.com.br/webhook/nfe-bling?entityTypeId=***&idCard=***&contaFaturar=***&naturezaOperacao=***&tipoNota=***&cnpjCliente=***&TipoFrete=***&IDTransportadora=***&qtdVolumes=***&pesoBruto=***&pesoLiquido=***&IDCliente=***
      - ramo «DIFERENTE» quando sempre (senão)
        - «OBTER DADOS TRANSPORTADORA ¦ DIFERENTE» — Lê item em «Empresa» (4) onde ID = {«TRANSPORTADORA»}; campos: ID
        - Chama webhook https://n8n.atomicabr.com.br/webhook/nfe-bling-endereco-diferente?entityTypeId=***&idCard=***&contaFaturar=***&naturezaOperacao=***&tipoNota=***&TipoFrete=***&IDTransportadora=***&qtdVolumes=***&pesoBruto=***&pesoLiquido=***&cnpjCliente=***&RazaoSocial=***&IE=***&Endereço=***&Cep=***&Cidade=***&Estado=***
    - **SE** «TIPO DE NOTA?» **[DESLIGADO]**
      - ramo «TRANSPORTE FATURADA» quando «#AUTOMAÇÃO | IDCARD EXPSAIDA» !empty (vazio)
      - ramo «FATURAMENTO» quando sempre (senão)
  - ramo «NOTA EMITIDA» quando sempre (senão)

### Etapa «NF | Simples Remessa | Emitida» (`DT1470_450:UC_ZP4G9H`)

Modelo **1246** «NF - SIMPLES REMESSA - EMITIDA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- «OBTER DADOS EMPRESA» — Lê dados de COMPANY {Empresa}
- «OBTER DADOS COT LOG » — Lê item em «Cotações | Log» (1218) onde ID = {«#AUTOMAÇÃO ¦ IDCARD COTLOG»}; campos: «TIPO ¦ COLETA», «DATA ¦ COLETA»
- **SE** «TIPO COLETA»
  - ramo «TRANSPORTADORA» quando A27207_69640_66790_83794.«TIPO | COLETA» = «TRANSPORTADORA»
    - «SPA ¦ EXP SAIDA» — Atualiza item em «Expedição | Saídas» (1506) onde ID = {«#AUTOMAÇÃO ¦ IDCARD EXPSAIDA»}; campos: Etapa=«Impressão ¦ Nota Fiscal ¦ Etiquetas»; «TRANSPORTADORA»={«TRANSPORTADORA»}; «NOTA FISCAL»={«NOTA FISCAL»}; «ETIQUETA | TRANSPORTE»={«ETIQUETA ¦ TRANSPORTE»}; «DATA | COLETA»={=A27207_69640_66790_83794:UF_CRM_58_1775409860}
  - ramo «OUTRAS» quando sempre (senão)
    - «SPA ¦ EXP SAIDA» — Atualiza item em «Expedição | Saídas» (1506) onde ID = {«#AUTOMAÇÃO ¦ IDCARD EXPSAIDA»}; campos: Etapa=«Impressão ¦ Nota Fiscal ¦ Etiquetas»; «TRANSPORTADORA»={«TRANSPORTADORA»}; «NOTA FISCAL»={«NOTA FISCAL»}; «ETIQUETA | TRANSPORTE»={«ETIQUETA ¦ TRANSPORTE»}
- «SPA ¦ ACOMPANHAMENTO» — Atualiza item em «Acompanhamentos | Log» (1230) onde ID = {«#AUTOMAÇÃO ¦ IDCARD ACOMLOG»}; campos: «NOTA FISCAL»={«NOTA FISCAL»}; «Nº NOTA FISCAL»={«#AUTOMAÇÃO ¦ NOTAFISCAL»}
- bloco «PAUSA DE 24 HORAS »
  - «PAUSA 24 HORAS» — Espera 24 h
  - «MOVER PARA PIPELINE DE HISTORICO» — Muda de funil para 1750 / etapa «Iniciar»


## Funil 1750 · Histórico | NF | Emitidas

Tela: https://promobrindes.bitrix24.com.br/crm/type/1470/automation/1750/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
