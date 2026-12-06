# Robôs e gatilhos — Negócio (entityTypeId 2)

Leitura das telas "Regras de automação" em 06/12/2026, só leitura (o JSON que o próprio painel carrega; modelos editados no Criador de Fluxo de Trabalho lidos na página do designer, sem salvar). Legenda: *imediato* = roda ao entrar na etapa; **[DESLIGADO]** = robô/ação com Activated=N; webhooks com token mascarado (`***`).


**Totais:** 3 funis · 1 com robô ou gatilho · 28 robôs/ações · 0 gatilhos.


## Funil 0 · ✨ Pós Venda

Tela: https://promobrindes.bitrix24.com.br/crm/deal/automation/0/

Sem robô e sem gatilho (5 etapas: Solicitação | Pós Venda → Pós Venda | Realizado | Sucesso! → Pendências → Negócio Fechado → Cliente Declinou).


## Funil 30 · ✅ Emissão | Pedido

Tela: https://promobrindes.bitrix24.com.br/crm/deal/automation/30/

5 etapas · 28 robôs/ações · 0 gatilhos.

### Etapa «⚠ Análise Cadastral | 1ª Venda» (`C30:UC_ITIYOG`)

Modelo **1688** «ANÁLISE CADASTRAL | 1ª VENDA» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 5 ações, 0 desligadas.
- **SE** «ANALISE JA SOLICITADA?»
  - ramo «1º VEZ» quando «#AUTOMAÇÃO | ANALISE CADASTRAL» = N
    - «ANÁLISE ¦ CADASTRO» — Cria item em «Análise | Cadastro» (2006); campos: Título={Título}; Responsável=Larissa Silva (Analista Financeiro); «Disponível para todos»=Y; Empresa={Empresa}; Funil=1270; Etapa=«⚠ Solicitação ¦ Análise ¦ Cadastro ¦ Clientes»; «VENDEDOR | SOLICITANTE»={Responsável}; «DATA/HORA | SOLICITAÇÃO | ANÁLISE»={=System:Now}; «#AUTOMAÇÃO | IDCARD NEGOCIO»=…
    - Para cada item de Document PRODUCT_IDS «PRODUTOS»
      - Lê linha de produto {=A83767_88625_31854_767:Value}
      - Inicia o BizProc 3186 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A68895_23274_14780_76597:ItemId}; parâmetros: IDProduto={=A72095_88904_20467_65807:RowProductId}; QtaProduto={=A72095_88904_20467_65807:RowQuantity}; PrecoProduto={=A72095_88904_20467_65807:RowPriceAccount}
    - Altera campos: «#AUTOMAÇÃO | ANALISE CADASTRAL»=Y
  - ramo «JA SOLICITADA» quando sempre (senão)

### Etapa «⚠ Desagrupar | Ítens» (`C30:WON`, sucesso)

Modelo **736** «DESAGRUPAR | ÍTENS» — editado no Criador de Fluxo de Trabalho (a tela de robôs mostra só "configurável apenas no Criador"). Roda ao entrar na etapa (modelo de automação, autostart=8). 23 ações, 2 desligadas. Variáveis: swirlImagem, Sempre1Valor, ChaveIterador, FormatarNomePedido.
- «Criar SPA» — Cria item em «NF | Faturamento» (1474); campos: Título={Título}; Criado por=Departamento - Tecnologia; Responsável=Clarkson Gabriel (Assistente Administrativo); «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=452; Etapa=«Solicitações ¦ NF ¦ Faturamento»; «BLING | PARA EMITIR NOTA»=«JOAO BATISTA»; «ENDEREÇO DE ENTREGA É O ME…
- Para cada item de Document PRODUCT_IDS «Iterador»
  - Lê linha de produto {=A5376_85068_23566_55784:Value}
  - Inicia o BizProc 4388 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A43298_55388_92724_59397:ItemId}; parâmetros: IDProduto={=A90295_28529_98536_75628:RowProductId}; QtaProduto={=A90295_28529_98536_75628:RowQuantity}; PrecoProduto={=A90295_28529_98536_75628:RowPriceAccount}
- **SE** «TIPO DE ENTREGA» **[DESLIGADO]**
  - ramo «ENTREGE FILIAL» quando «NEGÓCIO DISTRIBUIDO | FILIAIS / PAS» = «SIM»
    - «CRIAR SPA SEPARAR FILIAL» — Cria item em «Negócio Distribuído | Filiais / PAS» (2274); campos: Título={Título}; Criado por={Responsável}; Responsável={Responsável}; «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=1744; Etapa=«Pedidos»; «FRETE»={«FRETE»}; «MATERIAL | EVENTO»={«MATERIAL ¦ EVENTO»}; «PROPOSTA | COMERCIAL»={«PROPOSTA ¦ COMERCIAL»}; «ARTE IGUAL | PEDIDO ANTE…
    - Para cada item de Document PRODUCT_IDS «PRODUTO FILIAL»
      - «OBTER PRODUTOS FILIAL» — Lê linha de produto {=A13838_895_94026_75527:Value}
      - Inicia o BizProc 4352 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A13801_49480_2150_36201:ItemId}; parâmetros: IDProduto={=A32289_15896_64496_85567:RowProductId}; QtaProduto={=A32289_15896_64496_85567:RowQuantity}; PrecoProduto={=A32289_15896_64496_85567:RowPriceAccount}
  - ramo «ENTREGA NORMAL» quando sempre (senão)
    - «FEED VENDEDOR» — Criar postagem no feed: PostTitle=🚀 SEGURA O FOGUETE! 🚀; PostMessage={=Document:ASSIGNED_BY.UF_USR_1756060107270} está arrasando e acabou de fechar mais uma venda! 💎✨ É assim que se faz: foco, persistência e muito talento. ⏎  ⏎ Obrigado por elevar o nível do nosso time! Vam… **[DESLIGADO]**
    - «FEED DIRETOR» — Criar postagem no feed: PostTitle=✨ 🔁 🤝 ➔ 📦 ➔ 🚚 ➔ 🎁 🧡 ⏎ ; PostMessage=Como sempre, vamos cuidar dessa venda e entregar aos nossos queridos clientes o melhor em todas as etapas. Excelência em cada detalhe! 🎯 💎 ⭐⭐⭐⭐⭐; OwnerId=Joaquim - Diretor (Diretor); UsersTo=Abner Pereira… **[DESLIGADO]**
    - «Preparando variavel para Swirl» — Define variáveis: swirlImagem={«ARTES ¦ MOCKUP ¦ APROVADO»}
    - Para cada item de Document PRODUCT_IDS «Iterador»
      - «002» — Define variáveis: Sempre1Valor={{=firstvalue({=Variable:swirlImagem})}}; swirlImagem={{=swirl({=Variable:swirlImagem})}}
      - **SE** «Condição»
        - ramo «Chave = 0» quando A61292_51395_24866_89181.Key = 0
          - «Chave = 1» — Define variáveis: ChaveIterador=1
        - ramo «A ramificação de condições é complexa» quando (sem condição)
          - «Chave iterador padrao» — Define variáveis: ChaveIterador==({=A61292_51395_24866_89181:Key}+1)
      - Lê linha de produto {=A61292_51395_24866_89181:Value}
      - bloco «Bloco de atividade»
        - «CRIAR SPA ÍTEM ¦ NEGOCIO» — Cria item em «Item | Negócio» (2054); campos: Título=ITEM {ID}-{=Variable:ChaveIterador}; Criado por={Responsável}; Responsável={Responsável}; «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=1372; Etapa=«Detalhamento ¦ Ítens ¦ Negócio»; Negócio pai={ID}; «PROPOSTA | COMERCIAL»={«PROPOSTA ¦ COMERCIAL»}; «NEGÓCIO»={ID}; «QU…
        - «Inserir produtos na SPA» — Inicia o BizProc 1814 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A51670_76611_33513_91284:ItemId}; parâmetros: IDProduto={=A74290_36094_76965_310:RowProductId}; QuantitadeProduto={=A74290_36094_76965_310:RowQuantity}; ValorProduto={=A74290_36094_76965_310:RowPriceAccount}
        - Inicia o BizProc 2936 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A51670_76611_33513_91284:ItemId}; parâmetros: 
    - «CRIAR SPA PLANEJAMENTO ¦ LOG» — Cria item em «Planejamentos | Log» (1452); campos: Título=PPLOG ¦ {Título}; Criado por=Andressa Galvão (Coordenação - Logísitica); Responsável=Andressa Galvão (Coordenação - Logísitica); «Disponível para todos»=Y; Empresa={Empresa}; Contato={Contato}; Funil=424; Etapa=«Solicitações ¦ Planejamento»; «VENDEDOR»={Responsável}; «NEGOCIO»={ID}; «DATA/HOR…
    - Para cada item de Document PRODUCT_IDS «TODOS PRODUTOS»
      - «Obter informações do item todos produto» — Lê linha de produto {=A5809_18229_46807_9883:Value}
      - «Executar fluxo de trabalho  LOGISTICA» — Inicia o BizProc 2266 **— MODELO APAGADO** (não está entre os 170 da API e o editor abre vazio em 06/12) no documento {=A51135_42130_94498_8974:ItemId}; parâmetros: IDProduto={=A94110_83328_82299_65813:RowProductId}; QuantitadeProduto={=A94110_83328_82299_65813:RowQuantity}; ValorProduto={=A94110_83328_82299_65813:RowPriceAccount}


## Funil 42 · ⚡ Visão 360º | Pedidos

Tela: https://promobrindes.bitrix24.com.br/crm/deal/automation/42/

Sem robô e sem gatilho (16 etapas: Planejamento | Compras → Cotação | Compras → Pedido | Compro → Em Separação | Fornecedor → Em Produção | Fornecedor → Em Transporte | Externo → Armazenado | Aguardando Manuseio → Em Triagem → Pendência | Troca → Armazenado | Aguardando Gravação → Em Gravação | Interna → Em Gravação | Terceirizado → Em Manuseio → Expedição | Saída → Pedido | Entregue → Em Transporte | Cliente).
