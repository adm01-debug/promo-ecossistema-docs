# Robôs e gatilhos — Negócio Distribuído | Filiais / PAS (entityTypeId 2274)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 1 funis · 1 com robô ou gatilho · 31 robôs/ações · 0 gatilhos.


## Funil 1744 · Separação | Filial

Tela: https://promobrindes.bitrix24.com.br/crm/type/2274/automation/1744/

5 etapas · 31 robôs/ações · 0 gatilhos.

### Etapa «Separar | Filial | PA» (`DT2274_1744:SEPARADO`)

Modelo **4356** «SEPARAR | PA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 11 ações, 0 desligadas. Variáveis: swirlImagem, Sempre1Valor, ChaveIterador.
- **SE** «FILIAL JA SEPARADAS»
  - ramo «NAO SEPARADAS» quando «#AUTOMAÇÃO | NOMECARD» = «MATRIZ»
    - «Configurar Variáveis» — Define variáveis: swirlImagem={«FILIAIS ¦ EMPRESA»}
    - Para cada item de Variable swirlImagem «Iterador»
      - «002» — Define variáveis: Sempre1Valor={{=firstvalue({=Variable:swirlImagem})}}; swirlImagem={{=swirl({=Variable:swirlImagem})}}
      - **SE** «Condição»
        - ramo «Chave = 0» quando A53616_91794_98683_43901.Key = 0
          - «Configurar Variáveis» — Define variáveis: ChaveIterador=1
        - ramo «A ramificação de condições é complexa» quando (sem condição)
          - «Configurar Variáveis» — Define variáveis: ChaveIterador==({=A53616_91794_98683_43901:Key}+1)
      - bloco «Bloco de atividade»
        - «Criar SPA» — Cria item em «Negócio Distribuído | Filiais / PAS» (2274); campos: Responsável={Responsável}; «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=1744; Etapa=«Filial ¦ PA»; «MATERIAL | EVENTO»={«MATERIAL ¦ EVENTO»}; «PROPOSTA | COMERCIAL»={«PROPOSTA ¦ COMERCIAL»}; «ARTE IGUAL | PEDIDO ANTERIOR»={«ARTE IGUAL ¦ PEDIDO ANTERIOR»}; «REPETIÇÃO | PEDID…
        - Altera campos: «#AUTOMAÇÃO | IDCARDFILIAL»={=A86836_86581_15317_30847:ItemId}; «#AUTOMAÇÃO | IDCARDLOG»={=A86836_86581_15317_30847:ItemId}
      - Para cada item de Document PRODUCT_IDS «PRODUTO»
        - Lê linha de produto {=A53983_62336_5724_47960:Value}
        - Inicia o BizProc 4352 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A86836_86581_15317_30847:ItemId}; parâmetros: IDProduto={=A50420_41175_8751_3925:RowProductId}; PrecoProduto={=A50420_41175_8751_3925:RowPriceAccount}
      - Altera campos: «#AUTOMAÇÃO | FILIAL»=Y
  - ramo «JA SEPARADAS» quando sempre (senão)

### Etapa «Filial | PA» (`DT2274_1744:EXPEDIDO`)

Modelo **4358** «SEPARAÇÃO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 1 ações, 0 desligadas.
- Altera campos: Título=NEGOCIO ¦ {«FILIAIS ¦ EMPRESA»} ¦ {«NEGOCIO»}-F{«#AUTOMAÇÃO ¦ SEQUENCIAFILIAL»}

### Etapa «Pedido | Separado | Filial | PA» (`DT2274_1744:SUCCESS`, sucesso)

Modelo **4362** «ENVIAR PARA ITEM | NEGOCIO» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 19 ações, 0 desligadas. Variáveis: swirlImagem, Sempre1Valor, ChaveIterador.
- «CRIAR CARD COTAÇÃO LOG» — Cria item em «Cotações | Log» (1218); campos: Título={Título}; Criado por=Departamento - Tecnologia; Responsável=Gabryelly Eduarda (Executivo de Vendas); «Disponível para todos»=Y; Funil=188; Etapa=«Material Liberado ¦ Transporte/Cotação»; Valor={Valor}; «FRETE POR CONTA»=«CIF ¦ FRETE GRÁTIS»; «REMETENTE»=107114; «DESTINATÁRIO»={«FILIAIS ¦ EMPR…
- Para cada item de Document PRODUCT_IDS «PRODUTO»
  - Lê linha de produto {=A58014_76613_93182_40533:Value}
  - Inicia o BizProc 3104 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A95759_86221_45221_79913:ItemId}; parâmetros: IDProduto={=A33195_61772_68519_12412:RowProductId}; QtaProduto={=A33195_61772_68519_12412:RowQuantity}; PrecoProduto={=A33195_61772_68519_12412:RowPriceAccount}
- **SE** «TIPO DE EMPRESA» **[DESLIGADO]**
  - ramo «MATRIZ» quando «#AUTOMAÇÃO | NOMECARD» = «MATRIZ»
    - «OBTER PRODUTO NEGOCIO» — Lê item em «Negócio» (2) onde ID = {«NEGOCIO»}; campos: «Produtos»
    - «PREPARANDO VARIAVEL PARA SWIRL» — Define variáveis: swirlImagem={«ARTES ¦ MOCKUP ¦ APROVADO»}
    - Para cada item de A45082_78759_86056_5793 PRODUCT_IDS «PRODUTOS»
      - «002» — Define variáveis: Sempre1Valor={{=firstvalue({=Variable:swirlImagem})}}; swirlImagem={{=swirl({=Variable:swirlImagem})}}
      - **SE** «Condição»
        - ramo «Chave = 0» quando A10001_50102_35719_55831.Key = 0
          - «Chave = 1» — Define variáveis: ChaveIterador=1
        - ramo «A ramificação de condições é complexa» quando (sem condição)
          - «Chave iterador padrao» — Define variáveis: ChaveIterador==({=A10001_50102_35719_55831:Key}+1)
      - bloco «Bloco de atividade»
        - «CRIAR SPA ITEM ¦ NEGOCIO» — Cria item em «Item | Negócio» (2054); campos: Título=ITEM {«NEGOCIO»}-{=Variable:ChaveIterador}; Criado por={Responsável}; Responsável={Responsável}; «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=1372; Etapa=«Detalhamento ¦ Ítens ¦ Negócio»; «NEGÓCIO»={«NEGOCIO»}; «MATERIAL | EVENTO»={«MATERIAL ¦ EVENTO»}; «DATA ENTREGA…
        - Lê linha de produto {=A10001_50102_35719_55831:Value}
        - Inicia o BizProc 1814 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A62079_53744_35931_83762:ItemId}; parâmetros: IDProduto={=A97546_45594_83687_31784:RowProductId}; QuantitadeProduto={=A97546_45594_83687_31784:RowQuantity}; ValorProduto={=A97546_45594_83687_31784:RowPriceAccount}
        - Inicia o BizProc 2936 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A62079_53744_35931_83762:ItemId}; parâmetros: 
  - ramo «FILIAL» quando sempre (senão)
    - Chama webhook https://n8n.atomicabr.com.br/webhook/Pedidos-Separados-Filial?IDCardFilial=***&IDCardMatriz=***
    - «CRIAR SPA PLANEJAMENTO LOG» — Cria item em «Planejamentos | Log» (1452); campos: Título=PPLOG ¦ {Título}; Responsável=Andressa Galvão (Coordenação - Logísitica); «Disponível para todos»=Y; Empresa={«FILIAIS ¦ EMPRESA»}; Contato={Contato}; Funil=424; Etapa=«Solicitações ¦ Planejamento»; «VENDEDOR»={Responsável}; «NEGOCIO»={«NEGOCIO»}; «ARTES | MOCKUP | APROVADO»={«ARTES ¦ MOCKUP …
    - Para cada item de Document PRODUCT_IDS «PRODUTOS LOG»
      - Lê linha de produto {=A55899_22350_47154_89765:Value}
      - Inicia o BizProc 2266 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A77023_95946_90025_8188:ItemId}; parâmetros: IDProduto={=A11199_49332_10453_33598:RowProductId}; QuantitadeProduto={=A11199_49332_10453_33598:RowQuantity}; ValorProduto={=A11199_49332_10453_33598:RowPriceAccount}
