# Robôs e gatilhos — Recebimento | Estoque (entityTypeId 2178)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 7 funis · 4 com robô ou gatilho · 44 robôs/ações · 0 gatilhos.


## Funil 1516 · ✔ Recebimento

Tela: https://promobrindes.bitrix24.com.br/crm/type/2178/automation/1516/

9 etapas · 22 robôs/ações · 0 gatilhos.

### Etapa «❎ Separação | Pedidos» (`DT2178_1516:UC_BS6YN0`)

Modelo **3056** «SEPARAÇÃO | PEDIDOS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 7 ações, 0 desligadas.
- Para cada item de Document UF_CRM_470_1764849656 «Iterador»
  - «OBTER DADOS ITEM ¦ NEGOCIO» — Lê item em «Ordem | Compra» (2216) onde ID = {=A32724_52404_39846_62710:Value}; campos: «ID do item CRM», «Link do item», «Link do item (BBcode)», «Horário de criação», ID, Título, «ID externo», «Criado em», «Atualizado em», Criado por, «Atualizado por», Responsável, «Disponível para todos», «Último contato», Empresa, Contato, «Contatos», «Observadores», Funil, «Data da mudança de etap…
  - «CRIAR CARDS » — Cria item em «Recebimento | Estoque» (2178); campos: Título={=A22983_4802_61478_66414:TITLE}; Responsável={Responsável}; «Disponível para todos»=Y; Funil=1516; Etapa=«⚠ Pedidos ¦ Desagrupados»; «DATA/HORA | RECEBIMENTO»={«DATA/HORA ¦ RECEBIMENTO»}; «TIPO | RECEBIMENTO»=«COMPRA ¦ FORNECEDOR»; «FORNECEDOR»={«FORNECEDOR»}; «NOTA FISCAL | FORNECEDOR»={«NO…
  - Para cada item de A22983_4802_61478_66414 PRODUCT_IDS «Iterador»
    - Lê linha de produto {=A85343_17142_76727_35604:Value}
    - Inicia o BizProc 3178 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A1194_19677_61752_58942:ItemId}; parâmetros: IDProduto={=A3818_82188_66926_13006:RowProductId}; QtaProduto={=A3818_82188_66926_13006:RowQuantity}; PrecoProduto={{=floatval({=A3818_82188_66926_13006:RowPriceAccount})}}
- «DESMEMBRADO COM SUCESSO» — Muda de funil para 1706 / etapa «Iniciar»

### Etapa «☑ Enviado | Triagem» (`DT2178_1516:UC_JY0W1F`)

Modelo **2376** «ENVIADO | TRIAGEM» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 15 ações, 0 desligadas.
- **SE** «TIPO TRIAGEM»
  - ramo «URGENTE » quando «TRIAGEM» = «TRIAGEM ¦ URGENTE»
    - «TRIAGEM ¦ ITEM URGENTE» — Cria item em «Recebimento | Estoque» (2178); campos: Título={Título}; Responsável={«RESPONSÁVEL ¦ TRIAGEM»}; «Disponível para todos»=Y; Funil=1568; Etapa=«⚡ Triagem ¦ Urgente»; «DATA/HORA | RECEBIMENTO»={«DATA/HORA ¦ RECEBIMENTO»}; «TIPO | RECEBIMENTO»={«TIPO ¦ RECEBIMENTO»}; «FORNECEDOR»={«FORNECEDOR»}; «QTD. VOLUMES»={«QTD. VOLUMES»}; «TIPO | EMBALA…
    - Para cada item de Document PRODUCT_IDS «URGENTE»
      - «OBTER PRODUTOS URGENTE» — Lê linha de produto {=A37181_85905_24651_88592:Value}
      - Inicia o BizProc 3178 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A98359_33803_71715_26376:ItemId}; parâmetros: IDProduto={=A14019_63291_74243_15216:RowProductId}; QtaProduto={=A14019_63291_74243_15216:RowQuantity}; PrecoProduto={=A14019_63291_74243_15216:RowPriceAccount}
  - ramo «DIARIO» quando «TRIAGEM» = «TRIAGEM ¦ DIÁRIO»
    - «TRIAGEM ¦ ITEM DIARIO» — Cria item em «Recebimento | Estoque» (2178); campos: Título={Título}; Responsável={«RESPONSÁVEL ¦ TRIAGEM»}; «Disponível para todos»=Y; Funil=1568; Etapa=«⚡ Triagem ¦ Diária»; «DATA/HORA | RECEBIMENTO»={«DATA/HORA ¦ RECEBIMENTO»}; «TIPO | RECEBIMENTO»={«TIPO ¦ RECEBIMENTO»}; «FORNECEDOR»={«FORNECEDOR»}; «QTD. VOLUMES»={«QTD. VOLUMES»}; «TIPO | EMBALAG…
    - Para cada item de Document PRODUCT_IDS «DIARIO»
      - «OBTER PRODUTOS DIARIO» — Lê linha de produto {=A38514_81834_6411_53796:Value}
      - Inicia o BizProc 3178 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A49552_92649_51755_91499:ItemId}; parâmetros: IDProduto={=A57997_37007_98030_3045:RowProductId}; QtaProduto={=A57997_37007_98030_3045:RowQuantity}; PrecoProduto={=A57997_37007_98030_3045:RowPriceAccount}
  - ramo «AGENDADA» quando «TRIAGEM» = «TRIAGEM ¦ AGENDADA»
    - «TRIAGEM ¦ ITEM AGENDADA» — Cria item em «Recebimento | Estoque» (2178); campos: Título={Título}; Responsável={«RESPONSÁVEL ¦ TRIAGEM»}; «Disponível para todos»=Y; Funil=1566; Etapa=«⌚ Triagem ¦ Programada»; «DATA/HORA | RECEBIMENTO»={«DATA/HORA ¦ RECEBIMENTO»}; «TIPO | RECEBIMENTO»={«TIPO ¦ RECEBIMENTO»}; «FORNECEDOR»={«FORNECEDOR»}; «QTD. VOLUMES»={«QTD. VOLUMES»}; «TIPO | EMB…
    - Para cada item de Document PRODUCT_IDS «AGENDADA»
      - «OBTER PRODUTOS AGENDADA» — Lê linha de produto {=A12246_46145_42303_82606:Value}
      - Inicia o BizProc 3178 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A42843_98533_87052_86720:ItemId}; parâmetros: IDProduto={=A73845_48237_87558_37205:RowProductId}; QtaProduto={=A73845_48237_87558_37205:RowQuantity}; PrecoProduto={=A73845_48237_87558_37205:RowPriceAccount}
  - ramo «A ramificação de condições é complexa» quando (sem condição)
    - Comentário na linha do tempo: «Ação Necessária: Triagem Pendente 🛑 ⏎  ⏎ Olá! 👋 Identificamos que este item ainda está como "não selecionada". ⏎  ⏎ Para que o fluxo continue, por favor, classifique a prioridade agora:  ⏎  ⏎ 🔴 Urgent…»
    - Mensagem no chat de Alê (Chatbot) para {«RESPONSÁVEL ¦ RECEBIMENTO»}: «Ação Necessária: Triagem Pendente 🛑 ⏎  ⏎ Olá! 👋 Identificamos que este item ainda está como "não selecionada". ⏎  ⏎ Para que o fluxo continue, por favor, classifique a prioridade agora:  ⏎  ⏎ 🔴 Urgente  ⏎ 🔵 Diário  ⏎ 🟡 Agendada ⏎  ⏎ Favor atualizar o…»
    - Move para a etapa «⚡ Conferência | Pedido»


## Funil 1566 · ⚠ Trocas | Itens

Tela: https://promobrindes.bitrix24.com.br/crm/type/2178/automation/1566/

Sem robô e sem gatilho (5 etapas: Solicitações | Troca → Validar | Trocas → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1568 · ⚡ Triagem | Itens

Tela: https://promobrindes.bitrix24.com.br/crm/type/2178/automation/1568/

10 etapas · 16 robôs/ações · 0 gatilhos.

### Etapa «⚠ Desagrupar | Ítens» (`DT2178_1568:UC_CMX8DS`)

Modelo **3278** «⚠ DESAGRUPAR | ÍTENS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 16 ações, 0 desligadas.
- em paralelo «DESAGRUPAR»
  - **SE** «APROVADAS»
    - ramo «QUANTIDADE APROVADA» quando «QDE. ÍTENS | APROVADOS» > 0
      - «CRIAR SPA AMARZENAR MATERIAL APROVADO» — Cria item em «Armazenagem | Estoque» (2186); campos: Título={Título}; Criado por=Departamento - Tecnologia; Responsável=Thais Oliveira (Coordenação - Triagem); «Disponível para todos»=Y; Funil=1530; Etapa=«Solicitação ¦ Armazenagem»; «ORDEM | COMPRA»={«ORDEM ¦ COMPRA»}; «FORNECEDOR»={«FORNECEDOR»}; «MATERIAL | EVENTO»={«MATERIAL ¦ EVENTO»}; «DATA ENTR…
      - Para cada item de Document PRODUCT_IDS «PRODUTO»
        - Lê linha de produto {=A27893_26000_41008_26657:Value}
        - Inicia o BizProc 4322 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A65348_14691_97176_6370:ItemId}; parâmetros: IDProduto={=A71560_75586_13724_41965:RowProductId}; QtaProduto={«QDE. ÍTENS ¦ APROVADOS»}
    - ramo «SEM APROVADOS» quando sempre (senão)
  - **SE** «TROCAS»
    - ramo «MATERIAL TROCA» quando «TROCA OU DEVOLUÇÃO?» = «TROCA»
      - «CRIAR SPA TROCA» — Cria item em «Recebimento | Estoque» (2178); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1566; Etapa=«Solicitações ¦ Troca»; «FORNECEDOR»={«FORNECEDOR»}; «ORDEM | COMPRA»={«ORDEM ¦ COMPRA»}; «QDE. ÍTENS | PEDIDO»={«QDE. ÍTENS ¦ PEDIDO»}; «QDE. ÍTENS | COMPRO»={«QDE. ÍTENS ¦ COMPRO»}; «RESPONSÁVEL | TRIAGEM»={«RE…
      - Para cada item de Document PRODUCT_IDS «PRODUTO»
        - Lê linha de produto {=A41122_13605_47529_35603:Value}
        - Inicia o BizProc 3178 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A72611_31452_28874_43790:ItemId}; parâmetros: IDProduto={=A15415_26378_21758_32742:RowProductId}; QtaProduto={«QDE. ÍTENS ¦ REPROVADOS»}
    - ramo «A ramificação de condições é complexa» quando (sem condição)
  - **SE** «DEVOLUÇÃO»
    - ramo «MATERIAL DEVOLUÇÃO» quando «TROCA OU DEVOLUÇÃO?» = «DEVOLUÇÃO»
      - «CRIAR SPA DEVOLUÇÃO» — Cria item em «Recebimento | Estoque» (2178); campos: Título={Título}; Criado por={Responsável}; «Disponível para todos»=Y; Funil=1572; Etapa=«Solicitações ¦ Devolução»; «FORNECEDOR»={«FORNECEDOR»}; «ORDEM | COMPRA»={«ORDEM ¦ COMPRA»}; «QDE. ÍTENS | PEDIDO»={«QDE. ÍTENS ¦ PEDIDO»}; «QDE. ÍTENS | COMPRO»={«QDE. ÍTENS ¦ COMPRO»}; «RESPONSÁVEL | TRIAGEM»=…
      - Para cada item de Document PRODUCT_IDS «PRODUTO»
        - Lê linha de produto {=A95391_91884_22392_31637:Value}
        - Inicia o BizProc 3178 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A18313_35186_18137_1543:ItemId}; parâmetros: IDProduto={=A15415_26378_21758_32742:RowProductId}; QtaProduto={«QDE. ÍTENS ¦ REPROVADOS»}
    - ramo «A ramificação de condições é complexa» quando (sem condição)
  - **SE** «CONCERTO»
    - ramo «MATERIAL PARA CONCERTO» quando «QDE. ÍTENS | CONSERTO» !empty (vazio)
      - em paralelo «TIPO DE CONSERTO»
        - **SE** «CONSERTO01»
          - ramo «CONSERTO01» quando «MOTIVO | REPROVAÇÃO 01» !empty (vazio) E «STATUS DE RECUPERAÇÃO | REPROVAÇÃO 01» = «CONSERTO (REPARO MANUAL)»
            - **SE** «CONSERTO01»
              - ramo «CONSERTO01» quando «MOTIVO | REPROVAÇÃO 01» = «MANCHA ¦ SUJEIRA» OU «MOTIVO | REPROVAÇÃO 01» = «AMASSADO» OU «MOTIVO | REPROVAÇÃO 01» = «ARRANHADO» OU «MOTIVO | REPROVAÇÃO 01» = «RACHADURAS» OU «MOTIVO | REPROVAÇÃO 01» = «RASGADO ¦ PERFURADO» OU «MOTIVO | REPROVAÇÃO 01» = «ZÍPER C/ DEFEITO» OU «MOTIVO | REPROVAÇÃO 01» = «EMBALAGEM C/ DEFEITO»
                - «CONSERTO 01» — Cria item em «Recebimento | Estoque» (2178); campos: Título={Título} ¦ {«MOTIVO ¦ REPROVAÇÃO 01»}; «Disponível para todos»=Y; Funil=1570; Etapa=«⌚ Conserto ¦ Programado»; «DATA ENTREGA | NEGÓCIO»={«DATA ENTREGA ¦ NEGÓCIO»}; «MATERIAL | EVENTO»={«MATERIAL ¦ EVENTO»}; «QDE. ÍTENS | CONSERTO»={«QDE. ÍTENS ¦ REPROVAÇÃO 01»}; «TIPO | CONSERTO»={«MOTIVO ¦ R…
              - ramo «A ramificação de condições é complexa» quando (sem condição)
          - ramo «A ramificação de condições é complexa» quando (sem condição)
        - **SE** «CONSERTO02»
          - ramo «CONSERTO02» quando «MOTIVO | REPROVAÇÃO 02» !empty (vazio) E «STATUS DE RECUPERAÇÃO | REPROVAÇÃO 02» = «CONSERTO (REPARO MANUAL)»
            - **SE** «CONSERTO02»
              - ramo «CONSERTO02» quando «MOTIVO | REPROVAÇÃO 02» = «MANCHA ¦ SUJEIRA» OU «MOTIVO | REPROVAÇÃO 02» = «AMASSADO» OU «MOTIVO | REPROVAÇÃO 02» = «ARRANHADO» OU «MOTIVO | REPROVAÇÃO 02» = «RACHADURAS» OU «MOTIVO | REPROVAÇÃO 02» = «RASGADO ¦ PERFURADO» OU «MOTIVO | REPROVAÇÃO 02» = «ZÍPER C/ DEFEITO» OU «MOTIVO | REPROVAÇÃO 02» = «EMBALAGEM C/ DEFEITO»
                - «CONSERTO COSTURA RAGASDO02» — Cria item em «Recebimento | Estoque» (2178); campos: Título={Título} ¦ {«MOTIVO ¦ REPROVAÇÃO 02»}; «Disponível para todos»=Y; Funil=1570; Etapa=«⌚ Conserto ¦ Programado»; «DATA ENTREGA | NEGÓCIO»={«DATA ENTREGA ¦ NEGÓCIO»}; «MATERIAL | EVENTO»={«MATERIAL ¦ EVENTO»}; UF_CRM_470_1764933783=85912dac3a8ce7f15c3417dece1098a0; «QDE. ÍTENS | CONSERTO»={«QDE.…
              - ramo «A ramificação de condições é complexa» quando (sem condição)
          - ramo «A ramificação de condições é complexa» quando (sem condição)
        - **SE** «CONSERTO03»
          - ramo «CONSERTO03» quando «MOTIVO | REPROVAÇÃO 03» !empty (vazio) E «STATUS DE RECUPERAÇÃO | REPROVAÇÃO 03» = «CONSERTO (REPARO MANUAL)»
            - **SE** «CONSERTO03»
              - ramo «CONSERTO03» quando «MOTIVO | REPROVAÇÃO 03» = «MANCHA ¦ SUJEIRA» OU «MOTIVO | REPROVAÇÃO 03» = «AMASSADO» OU «MOTIVO | REPROVAÇÃO 03» = «ARRANHADO» OU «MOTIVO | REPROVAÇÃO 03» = «RACHADURAS» OU «MOTIVO | REPROVAÇÃO 03» = «RASGADO ¦ PERFURADO» OU «MOTIVO | REPROVAÇÃO 03» = «ZÍPER C/ DEFEITO» OU «MOTIVO | REPROVAÇÃO 03» = «EMBALAGEM C/ DEFEITO»
                - «CONSERTO COSTURA RAGASDO03» — Cria item em «Recebimento | Estoque» (2178); campos: Título={Título} ¦ {«MOTIVO ¦ REPROVAÇÃO 03»}; «Disponível para todos»=Y; Funil=1570; Etapa=«⌚ Conserto ¦ Programado»; «DATA ENTREGA | NEGÓCIO»={«DATA ENTREGA ¦ NEGÓCIO»}; «MATERIAL | EVENTO»={«MATERIAL ¦ EVENTO»}; UF_CRM_470_1764933783=85912dac3a8ce7f15c3417dece1098a0; «QDE. ÍTENS | CONSERTO»={«QDE.…
              - ramo «A ramificação de condições é complexa» quando (sem condição)
          - ramo «A ramificação de condições é complexa» quando (sem condição)
        - **SE** «CONSERTO04»
          - ramo «CONSERTO04» quando «MOTIVO | REPROVAÇÃO 04» !empty (vazio) E «STATUS DE RECUPERAÇÃO | REPROVAÇÃO 04» = «CONSERTO (REPARO MANUAL)»
            - **SE** «CONSERTO04»
              - ramo «CONSERTO04» quando «MOTIVO | REPROVAÇÃO 04» = «MANCHA ¦ SUJEIRA» OU «MOTIVO | REPROVAÇÃO 04» = «AMASSADO» OU «MOTIVO | REPROVAÇÃO 04» = «ARRANHADO» OU «MOTIVO | REPROVAÇÃO 04» = «RACHADURAS» OU «MOTIVO | REPROVAÇÃO 04» = «RASGADO ¦ PERFURADO» OU «MOTIVO | REPROVAÇÃO 04» = «ZÍPER C/ DEFEITO» OU «MOTIVO | REPROVAÇÃO 04» = «EMBALAGEM C/ DEFEITO»
                - «CONSERTO04» — Cria item em «Recebimento | Estoque» (2178); campos: Título={Título} ¦ {«MOTIVO ¦ REPROVAÇÃO 04»}; «Disponível para todos»=Y; Funil=1570; Etapa=«⌚ Conserto ¦ Programado»; «DATA ENTREGA | NEGÓCIO»={«DATA ENTREGA ¦ NEGÓCIO»}; «MATERIAL | EVENTO»={«MATERIAL ¦ EVENTO»}; «QDE. ÍTENS | CONSERTO»={«QDE. ÍTENS ¦ REPROVAÇÃO 04»}; «TIPO | CONSERTO»={«MOTIVO ¦ R…
              - ramo «A ramificação de condições é complexa» quando (sem condição)
          - ramo «A ramificação de condições é complexa» quando (sem condição)
    - ramo «A ramificação de condições é complexa» quando (sem condição)


## Funil 1570 · ♻ Conserto | Interno

Tela: https://promobrindes.bitrix24.com.br/crm/type/2178/automation/1570/

6 etapas · 1 robôs/ações · 0 gatilhos.

### Etapa «❌ Peças | Sem Conserto» (`DT2178_1570:FAIL`, fracasso)

| # | Robô | Quando | Condição | O que faz | Responsável/autor | Ligado |
|---|---|---|---|---|---|---|
| 1 | Copy SPA (Clonar SPA) | ao entrar na etapa (imediato) | — | Copia o item para funil 1566 / etapa «Solicitações | Troca» com título «{Título}» | — | sim |


## Funil 1572 · ❌ Devolução | Itens

Tela: https://promobrindes.bitrix24.com.br/crm/type/2178/automation/1572/

5 etapas · 5 robôs/ações · 0 gatilhos.

### Etapa «Solicitações | Devolução» (`DT2178_1572:NEW`)

Modelo **4312** «SOLICITAÇÕES | DEVOLUÇÃO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas.
- «OBTER VALOR UNITARIO» — Lê item em «Ordem | Compra» (2216) onde ID = {«ORDEM ¦ COMPRA»}; campos: «VALOR ¦ UNITÁRIO»
- «CRIAR SPA CREDITO FORNECEDORES» — Cria item em «Créditos | Fornecedores» (1752); campos: Título={Título}; Responsável=Larissa Silva (Analista Financeiro); «Disponível para todos»=Y; «Observadores»=Danila Silva (Diretora - Financeiro); Funil=784; Etapa=«Crédito Disponível»; «ORDEM | COMPRA»={«ORDEM ¦ COMPRA»}; «FORNECEDOR»={«FORNECEDOR»}; «QDE. ÍTENS | PEDIDO»={«QDE. ÍTENS ¦ PEDIDO»}; «Q…
- Para cada item de Document PRODUCT_IDS «PRODUTO»
  - Lê linha de produto {=A64463_93761_51203_97957:Value}
  - Inicia o BizProc 4310 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A39908_28295_42753_40671:ItemId}; parâmetros: IDProduto={=A30382_69264_56157_72269:RowProductId}; QtaProduto={«QDE. ÍTENS ¦ TROCA»}; PrecoProduto={=A96376_76674_85708_13616:UF_CRM_488_1765199358928}


## Funil 1706 · ⏱ Histórico

Tela: https://promobrindes.bitrix24.com.br/crm/type/2178/automation/1706/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).


## Funil 1708 · ⛔ Pendências

Tela: https://promobrindes.bitrix24.com.br/crm/type/2178/automation/1708/

Sem robô e sem gatilho (5 etapas: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido).
