# Robôs e gatilhos — Expedição | Saídas (entityTypeId 1506)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 5 funis · 2 com robô ou gatilho · 34 robôs/ações · 0 gatilhos.


## Funil 476 · Despachar | Material

Tela: https://promobrindes.bitrix24.com.br/crm/type/1506/automation/476/

12 etapas · 30 robôs/ações · 0 gatilhos.

### Etapa «Agrupar | Ítens | Pedido» (`DT1506_476:UC_WMFLFJ`)

Modelo **3282** «AGRUPAR | ÍTENS | PEDIDO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 10 ações, 0 desligadas.
- **SE** «AGRUPAR PRODUTOS»
  - ramo «AGRUPAR» quando «AGRUPAR PRODUTOS?» = «AGRUPAR»
    - **SE** «PRODUTO JA AGRUPADO?»
      - ramo «NÃO» quando «#AUTOMAÇÃO | AGRUPADOS» = N
        - «PRODUTO PARCIAL» — Lê linha de produto {«Produtos»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Agrupar-pedidos-exp-saida?ID-SPA=***&ID-NEGOCIO=***&IDPRODUTO=***&QUANTIDADE=***&VALOR=***
        - Altera campos: «#AUTOMAÇÃO | AGRUPADOS»=Y
      - ramo «JA AGRUPADOS» quando «#AUTOMAÇÃO | AGRUPADOS» = Y
        - Comentário na linha do tempo: «🚫 AÇÃO BLOQUEADA: Card já Agrupado! ⏎  ⏎ ⚠️ Atenção: Você tentou mover um ITEM que já está consolidado e pronto para envio.  ⏎ 🔙 O sistema retornou o card para a fase de AGRUPAR ¦ ÍTENS ¦ PEDIDO autom…»
        - Move para a etapa «Agrupar | Ítens | Pedido»
  - ramo «ENVIO UNICO» quando «AGRUPAR PRODUTOS?» = «ENVIO UNICO»
    - **SE** «PRODUTO JA AGRUPADO?»
      - ramo «NÃO» quando «#AUTOMAÇÃO | AGRUPADOS» = N
        - «PRODUTO TOTAL» — Lê linha de produto {«Produtos»}
        - Chama webhook https://n8n.atomicabr.com.br/webhook/Agrupar-pedidos-exp-saida?ID-SPA=***&ID-NEGOCIO=***&IDPRODUTO=***&QUANTIDADE=***&VALOR=***
        - Altera campos: «#AUTOMAÇÃO | AGRUPADOS»=Y
      - ramo «JA AGRUPADOS» quando «#AUTOMAÇÃO | AGRUPADOS» = Y
        - Comentário na linha do tempo: «🚫 AÇÃO BLOQUEADA: Card já Agrupado! ⏎  ⏎ ⚠️ Atenção: Você tentou mover um ITEM que já está consolidado e pronto para envio.  ⏎ 🔙 O sistema retornou o card para a fase de AGRUPAR ¦ ÍTENS ¦ PEDIDO autom…»
        - Move para a etapa «Agrupar | Ítens | Pedido»
  - ramo «SELECIONAR UMAS DAS OPÇÕES» quando sempre (senão)

### Etapa «Pedido | Reagrupado» (`DT1506_476:UC_5S4KJ8`)

Modelo **3284** «PEDIDO | REAGRUPADO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 8 ações, 0 desligadas. Variáveis: IDS.
- **SE** «AGRUPADOS»
  - ramo «NÃO AGRUPADOS» quando «#AUTOMAÇÃO | AGRUPADOS» = N
    - Adicionar item de produto: ProductId={«#AUTOMAÇÃO ¦ IDPRODUTO»}; RowPriceAccount={«#AUTOMAÇÃO ¦ VALOR»}; RowQuantity={«#AUTOMAÇÃO ¦ QUANTIDADE»}
    - Altera campos: «#AUTOMAÇÃO | ADICIONOU ´PRODUTO?»=Y; «#AUTOMAÇÃO | AGRUPADOS»=Y; Título={«NEGOCIO»}; «#AUTOMAÇÃO | TIPOCARD»=«AGRUPADO»
    - **SE** «FALTA PRODUTOS PARA AGREGAR»
      - ramo «SIM» quando «#AUTOMAÇÃO | IDsPRODUTOS» !empty (vazio)
        - «´PRODUTO ADICIONADO» — Lê linha de produto {«Produtos»}
        - Lê item em «Negócio» (2) onde ID = {«#AUTOMAÇÃO ¦ ID ÍTEM ¦ NEGOCIO»}; campos: «Produtos»
        - Para cada item de A56089_14174_37408_78805 PRODUCT_IDS «PRODUTOS»
          - Lê linha de produto {=A63915_66969_28424_68391:Value}
          - **SE** «Condição»
            - ramo «IGUAL» quando A24222_32875_80691_62868.RowProductId = {=A28927_49494_65339_89683:RowProductId}
            - ramo «DIFERENTE» quando sempre (senão)
              - Altera campos: «#AUTOMAÇÃO | NOMEPRODUTO»={=A28927_49494_65339_89683:RowProductName}
      - ramo «A ramificação de condições é complexa» quando (sem condição)
    - Comentário na linha do tempo: «⚠️ Atenção: O pedido ainda está incompleto. Faltam produtos para serem agregados antes da finalização. Por favor, verifique.  ⏎ 📋📦{«#AUTOMAÇÃO ¦ NOMEPRODUTO»}»
  - ramo «JA AGRUPADOS» quando sempre (senão)

### Etapa «Seleção Presente | Comprador» (`DT1506_476:CLIENT`)

Modelo **1172** «SELEÇÃO - PRESENTE - COMPRADOR» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 12 ações, 0 desligadas. Variáveis: IDS.
- **SE** «FALTA PRODUTOS NO NEGOCIO»
  - ramo «FALTA PRODUTO» quando «#AUTOMAÇÃO | IDsPRODUTOS» !empty (vazio)
    - **SE** «O ENVIO VAI SER PARCIAL»
      - ramo «ENVIO PARCIAL» quando «TIPO DE ENVIO» = «ENVIO PARCIAL»
      - ramo «SEM ENVIO PARCIAL» quando sempre (senão)
        - Altera campos: 
        - Lê item em «Negócio» (2) onde ID = {«#AUTOMAÇÃO ¦ ID ÍTEM ¦ NEGOCIO»}; campos: «Produtos»
        - Para cada item de A62141_58809_63578_55613 PRODUCT_IDS «Iterador»
          - Lê linha de produto {=A44454_28772_61157_46536:Value}
          - «Configurar Variáveis» — Define variáveis: ids={=A99399_67800_37597_5565:RowProductName}
          - Altera campos: «#AUTOMAÇÃO | NOMEPRODUTO»={=A99399_67800_37597_5565:RowProductName}
        - Comentário na linha do tempo: «[b]⚠️ ALERTA DE SEPARAÇÃO: MIX DE PRODUTOS INCOMPLETO[/b] ⏎  ⏎ Este pedido possui múltiplos itens, mas nem todos estão na expedição (possível item em gravação/manuseio). ⏎  ⏎ 📦 [b]ITENS VENDIDOS NO PE…»
        - Move para a etapa «Pedido | Reagrupado»
  - ramo «NEGOCIO COMPLETO» quando sempre (senão)
    - «CRIAR SPA  COTAÇÕES ¦ LOG» — Cria item em «Cotações | Log» (1218); campos: Título=COT ¦ {Título}; Criado por=Departamento - Tecnologia; Responsável=Andressa Galvão (Coordenação - Logísitica); «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=188; Etapa=«Material Liberado ¦ Transporte/Cotação»; Valor={Valor}; «REMETENTE»=107114; «DESTINATÁRIO»={Empresa}…
    - Para cada item de Document PRODUCT_IDS «PRODUTOS»
      - Lê linha de produto {=A37040_51913_77886_45446:Value}
      - Inicia o BizProc 3104 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A77545_52206_1520_74613:ItemId}; parâmetros: IDProduto={=A62502_82465_46531_78507:RowProductId}; QtaProduto={=A62502_82465_46531_78507:RowQuantity}; PrecoProduto={=A62502_82465_46531_78507:RowPriceAccount}


## Funil 1046 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/1506/automation/1046/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1476 · Coletas | Expedição

Tela: https://promobrindes.bitrix24.com.br/crm/type/1506/automation/1476/

Sem robô e sem gatilho (7 etapas: Expedição | Futura → Expedição | Diária → Expedição | Atrasada → Pedido | Coletado → Pendências → Bem sucedido → Mal sucedido).


## Funil 1704 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/1506/automation/1704/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1752 · Despachar | Material | Filial

Tela: https://promobrindes.bitrix24.com.br/crm/type/1506/automation/1752/

10 etapas · 4 robôs/ações · 0 gatilhos.

### Etapa «Seleção Presente | Comprador» (`DT1506_1752:CLIENT`)

Modelo **4410** «SELEÇÃO PRESENTE | COMPRADOR» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 4 ações, 0 desligadas.
- «CRIAR SPA  COTAÇÕES ¦ LOG» — Cria item em «Cotações | Log» (1218); campos: Título=COT ¦ {Título}; Criado por=Departamento - Tecnologia; Responsável=Andressa Galvão (Coordenação - Logísitica); «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=188; Etapa=«Material Liberado ¦ Transporte/Cotação»; Valor={Valor}; «REMETENTE»=107114; «DESTINATÁRIO»={Empresa}…
- Para cada item de Document PRODUCT_IDS «PRODUTOS»
  - Lê linha de produto {=A37040_51913_77886_45446:Value}
  - Inicia o BizProc 3104 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A77545_52206_1520_74613:ItemId}; parâmetros: IDProduto={=A62502_82465_46531_78507:RowProductId}; QtaProduto={=A62502_82465_46531_78507:RowQuantity}; PrecoProduto={=A62502_82465_46531_78507:RowPriceAccount}
