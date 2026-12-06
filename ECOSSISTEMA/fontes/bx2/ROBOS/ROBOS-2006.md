# Robôs e gatilhos — Análise | Cadastro (entityTypeId 2006)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 3 funis · 1 com robô ou gatilho · 4 robôs/ações · 0 gatilhos.


## Funil 1270 · ✅ Análise | Cadastro | Clientes

Tela: https://promobrindes.bitrix24.com.br/crm/type/2006/automation/1270/

6 etapas · 4 robôs/ações · 0 gatilhos.

### Etapa «✅ Crédito Aprovado» (`DT2006_1270:SUCCESS`, sucesso)

Modelo **2204** «CRÉDITO APROVADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- Inicia o BizProc 3188 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«#AUTOMAÇÃO ¦ IDCARD NEGOCIO»}; parâmetros: id_spa={ID}
- Altera campos: «DATA/HORA | RESULTADO | ANÁLISE»={=System:Now}

### Etapa «⛔ Crédito Reprovado» (`DT2006_1270:FAIL`, fracasso)

Modelo **2206** «CRÉDITO REPROVADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 2 ações, 0 desligadas.
- Inicia o BizProc 3190 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {«#AUTOMAÇÃO ¦ IDCARD NEGOCIO»}; parâmetros: id_spa={ID}
- Altera campos: «DATA/HORA | RESULTADO | ANÁLISE»={=System:Now}


## Funil 1718 · ✅ Análise | Cadastro | Fornecedores

Tela: https://promobrindes.bitrix24.com.br/crm/type/2006/automation/1718/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1720 · ✅ Análise | Cadastro | Transportadoras

Tela: https://promobrindes.bitrix24.com.br/crm/type/2006/automation/1720/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
