# BX-B1 — Anexo: todos os campos personalizados das entidades do CRM do Bitrix24 (lido em 06/12/2026)

Fonte: `crm.item.fields` com `useOriginalUfNames=Y`, uma chamada por entidade; resposta crua em `validacao/bx2/B1/fields/<entityTypeId>.json`. Só nomes, tipos, obrigatoriedade e listas de valores — nenhum dado de cliente. Campos de sistema (id, título, etapa, responsável, datas, cliente) não aparecem aqui. "Vínculo" = para quais entidades o campo do tipo CRM aponta. Valores de lista separados por " · ".

Total: 2.366 campos personalizados em 128 entidades; 8.484 valores de lista.


## 1. Comercial (lead, negócio, follow-up, SDR)


### Lead (1) — 8 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| WHATSAPP GROUP ID (`UF_CRM_A_W_GROUP_ID`) | texto |  |  |  |
| CALENDÁRIO / GRAVAÇÃO (`UF_CRM_1758659484517`) | reserva de recurso |  | sim |  |
| NOVO CAMPO (`UF_CRM_1758752298`) | reserva de recurso |  | sim |  |
| 25/09/2025 (`UF_CRM_1758836579`) | reserva de recurso |  | sim |  |
| TESTE / MANUS LEAD (`UF_CRM_TESTE_MANUS_LEAD`) | texto |  |  |  |
| LAYOUT TESTE (`UF_CRM_1765038259053`) | arquivo |  | sim |  |
| UF / CRM / TEST (`UF_CRM_TEST`) | texto |  |  |  |
| TESTE MEGA (`UF_CRM_TEST_MEGA`) | texto |  |  |  |

### Negócio (2) — 67 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| FRETE (`UF_CRM_1757342491870`) | lista |  |  | CIF / FRETE GRÁTIS · FOB / FRETE REPASSADO AO CLIENTE · FOB / FRETE REPASSADO AO CLIENTE / VALOR PRÉ NEGOCIADO |
| MATERIAL / EVENTO (`UF_CRM_1757342973300`) | lista |  |  | SIM |
| STATUS / COMPRA (`UF_CRM_1760185810400`) | lista |  |  | SOLICITAÇÕES / REVENDA · COTAÇÃO / PRONTA ENTREGA / LISO |
| STATUS / ARTES / FECHAMENTO (`UF_CRM_1760185843064`) | lista |  |  | SOLICITAÇÕES / FECHAMENTO · FECHAMENTO / PROGRAMADO · FECHAMENTO / URGENTE |
| STATUS / LOGÍSTICA (`UF_CRM_1760185922151`) | lista |  |  | SOLICITAÇÕES / PLANEJAMENTO · PLANEJAMENTO - TRANSPORTE - REALIZADO · MATERIAL EM TRANSPORTE |
| STATUS / GRAVAÇÃO (`UF_CRM_1760186091600`) | lista |  |  | AG - PLANEJAMENTO - GRAVAÇÃO · EM GRAVAÇÃO · GRAVADO - FINALIZADO |
| STATUS / MANUSEIO / EMBALAGEM (`UF_CRM_1760186186544`) | lista |  |  | AG - MANUSEIO · EM MANUSEIO · MANUSEADO - FINALIZADO |
| STATUS / EXPEDIÇÃO / SAÍDA (`UF_CRM_1760186257152`) | lista |  |  | AG - EXPEDIÇÃO · EM EXPEDIÇÃO · MATERIAL - LIBERADO - COLETA - BOX · MATERIAL - COLETADO - FINALIZADO |
| STATUS / TRIAGEM (`UF_CRM_1760186308025`) | lista |  |  | TRIAGEM / PROGRAMADA · TRIAGEM / URGENTE · TRIAGEM / DIÁRIA · EM TRIAGEM |
| STATUS / ESTOQUE (`UF_CRM_1760186377320`) | lista |  |  | AG - ESTOQUE · MATERIAL - ARMAZENADO - AG - GRAVAÇÃO · MATERIAL - ARMAZENADO - AG - MANUSEIO |
| STATUS / PAGAMENTO (`UF_CRM_1760188093962`) | lista |  |  | PAGANDO EM DIAS · ATRASADO · PAGO - QUITADO |
| STATUS / FATURAMENTO (`UF_CRM_1760188129938`) | lista |  | sim | NF - TRANSPORTE - EMITIDA · NF - FATURAMENTO - EMITIDA · PAG - PROGRAMADO - PIX/TED · BOLETO - EMITIDO |
| PRAZO / ENTREGA (`UF_CRM_68EE3A2CC12D0`) | lista |  |  | 14 DIAS / APÓS APROVAÇÃO DO PEDIDO E LAYOUT · 21 DIAS / APÓS APROVAÇÃO DO PEDIDO E LAYOUT · 28 DIAS / APÓS APROVAÇÃO DO PEDIDO E LAYOUT · 35 DIAS / APÓS APROVAÇÃO DO PEDIDO E LAYOUT |
| STATUS / CRIAÇÃO / ARTE (`UF_CRM_68EE3A2D035EC`) | lista |  |  | AGUARDANDO / FILA / CRIAÇÃO · FILA / CRIAÇÃO / LAYOUTS · PRIORIDADES / CRIAÇÃO / LAYOUT · EM CRIAÇÃO / LAYOUT · CORREÇÃO / LAYOUT · APROVAÇÃO / COORDENADOR · APROVADO / COORDENADOR · LAYOUT / ENVIADO / VENDEDOR · LAYOUT / APROVADO / CLIENTE · PENDÊNCIAS / ARTES |
| PROPOSTA / COMERCIAL (`UF_CRM_68EE3A2D29EC9`) | arquivo |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_68EE3A2D3DC7B`) | lista |  |  | SIM |
| PRINT / COTAÇÃO FORNECEDOR / COMERCIAL (`UF_CRM_1760445714867`) | arquivo |  |  |  |
| APROVAR / 1ª PEÇA FÍSICA (`UF_CRM_1760446476716`) | lista |  |  | SIM · NÃO |
| PRINT / COTAÇÃO GRAVAÇÃO / COMERCIAL (`UF_CRM_1760447124645`) | arquivo |  |  |  |
| PRAZO NEGOCIADO / FORNECEDOR (`UF_CRM_1760447605902`) | data e hora |  |  |  |
| PRAZO NEGOCIADO / GRAVAÇÃO (`UF_CRM_1760447674998`) | data e hora |  |  |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_1760448905`) | vínculo CRM |  |  | DEAL, DYNAMIC_2054 |
| PRAZO / PAGAMENTO (`UF_CRM_1760450717659`) | lista |  |  | 21 DIAS / APARTIR DA ENTREGA DO PEDIDO · 28 DIAS / APARTIR DA ENTREGA DO PEDIDO · 50% ENTRADA / 50% APÓS A ENTREGA DO PEDIDO |
| FORMA / PAGAMENTO (`UF_CRM_1760452058699`) | lista |  |  | PIX - TRANSFERÊNCIA BANCÁRIA · BOLETO BANCÁRIO |
| ARTES / MOCKUP / APROVADO (`UF_CRM_68F28A127E3B7`) | arquivo |  | sim |  |
| ENDEREÇO / ENTREGA (`UF_CRM_1761222675461`) | endereço |  |  |  |
| VALOR / FRETE / PRÉ-NEGOCIADO (`UF_CRM_1761224155283`) | dinheiro |  |  |  |
| VALOR UNITÁRIO / NEGOCIADO / FORNECEDOR (`UF_CRM_1761314641220`) | dinheiro |  |  |  |
| VALOR UNITÁRIO / NEGOCIADO / GRAVAÇÃO (`UF_CRM_1761314697331`) | dinheiro |  |  |  |
| RAZÃO SOCIAL / VALIDADA? (`UF_CRM_1761330902574`) | lista |  |  | SIM · NÃO |
| Nº PEDIDO COMPRA / CLIENTE (`UF_CRM_1761494049`) | texto |  |  |  |
| PEDIDO COMPRA / CLIENTE (`UF_CRM_1761494077`) | arquivo |  |  |  |
| FORNECEDOR / PROD / SUGESTÃO / COMERCIAL (`UF_CRM_1761499100`) | vínculo CRM |  |  | COMPANY |
| FORNECEDOR / GRAV / SUGESTÃO / COMERCIAL (`UF_CRM_1761499367`) | vínculo CRM |  |  | COMPANY |
| CNPJ / VALIDADO? (`UF_CRM_1761584137145`) | lista |  |  | SIM · NÃO |
| ENDEREÇO / ENTREGA / VALIDADO? (`UF_CRM_1761584345826`) | lista |  |  | SIM · NÃO |
| INSCRIÇÃO ESTADUAL / VALIDADA? (`UF_CRM_1761761470360`) | lista |  |  | SIM · NÃO |
| COTAÇÃO / FORNECEDOR / COMERCIAL (`UF_CRM_1762111402`) | vínculo CRM |  |  | DYNAMIC_2018 |
| VALOR TOTAL / NEGOCIADO / GRAVAÇÃO (`UF_CRM_1762111886`) | dinheiro |  |  |  |
| COTAÇÃO / GRAVAÇÃO / COMERCIAL (`UF_CRM_1762111981`) | vínculo CRM |  |  | DYNAMIC_2034 |
| EXIGÊNCIA / FATURAMENTO (`UF_CRM_1762167313`) | lista |  |  | BRASIL MARCAS · JOAO BATISTA · JOAQUIM ATAIDES |
| DATA ENTREGA / PEDIDO (`UF_CRM_1762210282`) | data e hora |  |  |  |
| ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO? (`UF_CRM_1762211376`) | lista |  |  | SIM · NÃO |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_1765114569`) | data e hora |  |  |  |
| ORÇAMENTO (`UF_CRM_1765203480`) | vínculo CRM |  |  | QUOTE |
| ENDEREÇO (`UF_CRM_1765209619613`) | texto |  |  |  |
| CIDADE (`UF_CRM_1765209641788`) | texto |  |  |  |
| CEP (`UF_CRM_1765209660060`) | texto |  |  |  |
| ESTADO (`UF_CRM_1765209683612`) | texto |  |  |  |
| CNPJ (`UF_CRM_1765213073872`) | texto |  |  |  |
| RAZÃO SOCIAL (`UF_CRM_1765213091614`) | texto |  |  |  |
| INSCRIÇÃO ESTADUAL (`UF_CRM_1765213115575`) | texto |  |  |  |
| ANÁLISE / CADASTRO (`UF_CRM_1767006434`) | vínculo CRM |  |  | DYNAMIC_2006 |
| STATUS / ANÁLISE / CADASTRO (`UF_CRM_1767006674`) | lista |  |  | ✅ CRÉDITO APROVADO · ⛔ CRÉDITO REPROVADO |
| #AUTOMAÇÃO / DADOS EMPRESA (`UF_CRM_1767011439`) | sim/não |  |  |  |
| #AUTOMAÇÃO / ANALISE CADASTRAL (`UF_CRM_1767025545640`) | sim/não |  |  |  |
| #AUTOMAÇÃO / GIF (`UF_CRM_1767880623198`) | arquivo |  | sim |  |
| NEGÓCIO DISTRIBUIDO / FILIAIS / PAS (`UF_CRM_1773404554`) | lista |  |  | SIM · NÃO |
| TIPO DE NOTA DE TRANSPORTE (`UF_CRM_1775232447`) | lista |  |  | SIMPLES REMESSA · FATURAMENTO |
| UF_CRM_NUM_NEGOCIO (`UF_CRM_NUM_NEGOCIO`) | texto |  |  |  |
| UF_CRM_NUM_ORCAMENTO_ORIGEM (`UF_CRM_NUM_ORCAMENTO_ORIGEM`) | texto |  |  |  |
| GRUPO / PRODUÇÃO (`UF_CRM_1761792432`) | lista |  |  | PRONTA ENTREGA - LISO · FABRICADO - LISO · FABRICADO - PERSONALIZADO |
| CALCULAR O VALOR MANUALMENTE (`UF_CRM_IS_MANUAL_OPPORTUNITY`) | sim/não |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_170_1764621828`) | data |  |  |  |
| PEDIDO (`UF_CRM_PARENT_ID_14`) | vínculo CRM |  |  | LEAD |
| VENDEDOR / CLOSER (`UF_CRM_170_1764621667`) | colaborador |  |  |  |
| VALOR (`UF_CRM_OPPORTUNITY`) | número decimal |  |  |  |

### Item | Negócio (2054) — 62 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| PROPOSTA / COMERCIAL (`UF_CRM_422_1765304687650`) | arquivo |  | sim |  |
| NEGÓCIO (`UF_CRM_422_1765304700`) | vínculo CRM |  |  | DEAL |
| VALOR TOTAL / NEGOCIADO / FORNECEDOR (`UF_CRM_422_1765470313700`) | dinheiro |  |  |  |
| #AUTOMAÇÃO RODOU? (`UF_CRM_422_1765475354`) | sim/não |  |  |  |
| GRUPO / COR / ÍTEM (`UF_CRM_422_1767025049`) | lista |  | sim | C20 / AMARELO · C10 / AZUL · C30 / VERMELHO |
| NUANCE / COR / ÍTEM (`UF_CRM_422_1767025136`) | lista |  | sim | LEITOSO · TRANSLÚCIDO · ESCURO · CLARO |
| OBSERVAÇÕES / ÍTEM (`UF_CRM_422_1767025221`) | texto |  |  |  |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_422_1767025280`) | lista |  | sim | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| QUANTIDADE / PEDIDO (`UF_CRM_422_1767027513`) | texto |  |  |  |
| COT / PRODUTO / COMERCIAL (`UF_CRM_422_1767096052`) | vínculo CRM |  |  | DYNAMIC_2018 |
| COT / GRAVAÇÃO / COMERCIAL (`UF_CRM_422_1767096099`) | vínculo CRM |  |  | DYNAMIC_2018 |
| PRAZO / FORNECEDOR / COMERCIAL (`UF_CRM_422_1767096490`) | texto |  |  |  |
| PRAZO / GRAVAÇÃO / COMERCIAL (`UF_CRM_422_1767096537`) | texto |  |  |  |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_422_1774018245`) | lista |  |  | SILK / TÊXTIL · FIBER / LASER · DECALQUE / APLICAÇÃO E QUEIMA · DECALQUE / IMPRESSÃO · IMPRESÃO / DIGITAL UV · TAMPOGRAFIA · SILK / VINÍLICO/UV / PLANO · SILK / VINÍLICO/UV / ROTATIVO · LASER / CO2 · LASER / UV · HOT STAMPING · DTF / TÊXTIL / IMPRESSÃO + APLICAÇÃO · DECALQUE / SILK · DTF / TÊXTIL / IMPRESSÃO · DTF / UV / IMPRESSÃO + APLICAÇÃO · DTF / UV / IMPRESSÃO · SUBLIMAÇÃO / TECIDO / IMPRESSÃO + APLICAÇÃO · SUBLIMAÇÃO / TECIDO / IMPRESSÃO · DECALQUE / QUEIMA · DECALQUE / SILK + QUEIMA · HEAT TRANSFER / IMPRESSÃO · HEAT TRANSFER / IMPRESSÃO + APLICAÇÃO · HEAT TRANSFER / APLICAÇÃO · DIGITAL / UV / PLANO · DIGITAL / UV / ROTATIVO · ADESIVO / GRAFICO 4/0 |
| MATERIAL / EVENTO (`UF_CRM_422_1761069127`) | lista |  |  | SIM |
| DATA/HORA / PEDIDO (`UF_CRM_422_1761069396`) | data e hora |  |  |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_422_1761069453`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_422_1761069471`) | data e hora |  |  |  |
| APROVAR / 1ª PEÇA FÍSICA (`UF_CRM_422_1761069578`) | lista |  |  | SIM |
| ARTES / MOCKUP / APROVADO (`UF_CRM_422_1761069624`) | arquivo |  | sim |  |
| PRINT / COT / GRAVAÇÃO / COMERCIAL (`UF_CRM_422_1761070064`) | arquivo |  | sim |  |
| STATUS - COMPRA (`UF_CRM_422_1761255081`) | lista |  |  | PLANEJAMENTO - COMPRAS · MATERIAL COMPRO |
| STATUS - FECHAMENTO - O.S (`UF_CRM_422_1761255494`) | lista |  |  | FILA - FECHAMENTO · FILA - FECHAMENTO - URGENTE · FILA - FECHAMENTO - DIÁRIO · REALIZANDO - FECHAMENTO · CORREÇÃO - FECHAMENTO · APROVAÇÃO - FECHAMENTO - COMPRAS · APROVADO - COMPRAS · FECHAMENTO - FINALIZADO · PENDÊNCIAS |
| STATUS - LOGÍSTICA (`UF_CRM_422_1761255744`) | lista |  |  | AGUARDANDO - PLANEJAMENTO - TRANSPORTE · PLANEJAMENTO - TRANSPORTE - REALIZADO · MATERIAL EM TRANSPORTE |
| STATUS - GRAVAÇÃO (`UF_CRM_422_1761255847`) | lista |  |  | AG - PLANEJAMENTO - GRAVAÇÃO · EM GRAVAÇÃO · GRAVADO - FINALIZADO |
| STATUS - MANUSEIO - EMBALAGEM (`UF_CRM_422_1761255955`) | lista |  |  | AG - MANUSEIO · EM MANUSEIO · MANUSEADO - FINALIZADO |
| STATUS - EXPEDIÇÃO - SAÍDA (`UF_CRM_422_1761256059`) | lista |  |  | AG - EXPEDIÇÃO · EM EXPEDIÇÃO · MATERIAL - LIBERADO - COLETA - BOX · MATERIAL - COLETADO - FINALIZADO |
| STATUS - TRIAGEM (`UF_CRM_422_1761256163`) | lista |  |  | AG - TRIAGEM · EM TRIAGEM · TRIAGEM - REALIZADA |
| STATUS - ESTOQUE (`UF_CRM_422_1761256300`) | lista |  |  | AG - ESTOQUE · MATERIAL - ARMAZENADO - AG - GRAVAÇÃO · MATERIAL - ARMAZENADO - AG - MANUSEIO |
| STATUS - PAGAMENTO (`UF_CRM_422_1761256391`) | lista |  |  | PAGANDO EM DIAS · ATRASADO · PAGO - QUITADO |
| STATUS - FATURAMENTO (`UF_CRM_422_1761256574`) | lista |  |  | NF - TRANSPORTE - EMITIDA · NF - FATURAMENTO - EMITIDA · PAG - PROGRAMADO - PIX/TED · BOLETO - EMITIDO |
| ARTE IGUAL / PEDIDO ANTERIOR? (`UF_CRM_68EE3A2D3DC7B`) | lista |  |  | SIM · NÃO |
| FORNECEDOR / SUGESTÃO / COMERCIAL (`UF_CRM_1762111402`) | vínculo CRM |  |  | COMPANY |
| ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO? (`UF_CRM_1762211376`) | lista |  |  | SIM · NÃO |
| FORNECEDOR / GRAV / SUGESTÃO / COMERCIAL (`UF_CRM_1761499367`) | vínculo CRM |  |  | COMPANY |
| GRUPO / PRODUÇÃO (`UF_CRM_1761792432`) | lista |  |  | PRONTA ENTREGA / LISO · FABRICADO / LISO · FABRICADO / PERSONALIZADO |
| INSCRIÇÃO ESTADUAL (`UF_CRM_1765213115575`) | texto |  |  |  |
| INSCRIÇÃO ESTADUAL / VALIDADA? (`UF_CRM_1761761470360`) | lista |  |  | SIM · NÃO |
| Nº PEDIDO COMPRA / CLIENTE (`UF_CRM_1761494049`) | texto |  |  |  |
| PRAZO / ENTREGA (`UF_CRM_68EE3A2CC12D0`) | lista |  |  | 14 DIAS - APÓS APROVAÇÃO DO PEDIDO E LAYOUT · 21 DIAS - APÓS APROVAÇÃO DO PEDIDO E LAYOUT · 28 DIAS - APÓS APROVAÇÃO DO PEDIDO E LAYOUT · 35 DIAS - APÓS APROVAÇÃO DO PEDIDO E LAYOUT |
| PRAZO / PAGAMENTO (`UF_CRM_1760450717659`) | lista |  |  | 21 DIAS - APARTIR DA ENTREGA DO PEDIDO · 28 DIAS - APARTIR DA ENTREGA DO PEDIDO · 50% ENTRADA / 50% APÓS A ENTREGA DO PEDIDO |
| PRINT / COT / FORNECEDOR / COMERCIAL (`UF_CRM_1760445714867`) | arquivo |  |  |  |
| RAZÃO SOCIAL / VALIDADA? (`UF_CRM_1761330902574`) | lista |  |  | SIM · NÃO |
| REPETIÇÃO / PEDIDO (`UF_CRM_1760448905`) | vínculo CRM |  |  | DYNAMIC_2054 |
| STATUS - GERAL - PEDIDO (`UF_CRM_1760454701557`) | lista |  |  | VALIDAR - DADOS · SOLICITAÇÃO - ANÁLISE - CADASTRAL · REPROVADO - FINANCEIRO · APROVADO - FINANCEIRO · GERAR - PDF - PEDIDO · REVISAR - PEDIDO · PEDIDO - ENVIADO - CLIENTE · AGUARDANDO - APROVAÇÃO - CLIENTE · PEDIDO - APROVADO - SUCESSO! · DESAGRUPAR - ÍTENS - PEDIDO · PEDIDO - DESAGRUPADO · NEGÓCIO - DECLINOU |
| STATUS - ORÇAMENTO (`UF_CRM_68F28A1295CBD`) | lista |  |  | SOLICITAÇÕES - ORÇAMENTO · FAZENDO - ORÇAMENTO · SOLICITAÇÃO - LAYOUT · REVISÃO - LAYOUT · CORREÇÃO - LAYOUT · GERAR - PDF - ORÇAMENTO · REVISÃO - PDF - ORÇAMENTO · ENVIAR - ORÇAMENTO + ARTE - CLIENTE · ORÇAMENTO - ENVIADO - CLIENTE · NEGOCIAÇÃO - VALORES · ACOMPANHAR - FOLLOW UP · ORÇAMENTO - APROVADO - SUCESSO!!! |
| STATUS / ARTES / FECHAMENTO (`UF_CRM_1760185843064`) | lista |  |  | SOLICITAÇÕES / FECHAMENTO · FECHAMENTO / PROGRAMADO · FECHAMENTO / URGENTE |
| STATUS / COMPRA (`UF_CRM_1760185810400`) | lista |  |  | SOLICITAÇÕES / REVENDA · COTAÇÃO / PRONTA ENTREGA / LISO |
| STATUS / CRIAÇÃO / ARTE (`UF_CRM_68EE3A2D035EC`) | lista |  |  | AGUARDANDO / FILA / CRIAÇÃO · FILA / CRIAÇÃO / LAYOUTS · PRIORIDADES / CRIAÇÃO / LAYOUT · EM CRIAÇÃO / LAYOUT · CORREÇÃO / LAYOUT · APROVAÇÃO / COORDENADOR · APROVADO / COORDENADOR · LAYOUT / ENVIADO / VENDEDOR |
| STATUS / ESTOQUE (`UF_CRM_1760186377320`) | lista |  |  | AG - ESTOQUE · MATERIAL - ARMAZENADO - AG - GRAVAÇÃO · MATERIAL - ARMAZENADO - AG - MANUSEIO |
| STATUS / EXPEDIÇÃO / SAÍDA (`UF_CRM_1760186257152`) | lista |  |  | AG - EXPEDIÇÃO · EM EXPEDIÇÃO · MATERIAL - LIBERADO - COLETA - BOX · MATERIAL - COLETADO - FINALIZADO |
| STATUS / FATURAMENTO (`UF_CRM_1760188129938`) | lista |  | sim | NF - TRANSPORTE - EMITIDA · NF - FATURAMENTO - EMITIDA · PAG - PROGRAMADO - PIX/TED · BOLETO - EMITIDO |
| STATUS / GRAVAÇÃO (`UF_CRM_1760186091600`) | lista |  |  | AG - PLANEJAMENTO - GRAVAÇÃO · EM GRAVAÇÃO · GRAVADO - FINALIZADO |
| STATUS / LOGÍSTICA (`UF_CRM_1760185922151`) | lista |  |  | SOLICITAÇÕES / PLANEJAMENTO · PLANEJAMENTO - TRANSPORTE - REALIZADO · MATERIAL EM TRANSPORTE |
| STATUS / MANUSEIO / EMBALAGEM (`UF_CRM_1760186186544`) | lista |  |  | AG - MANUSEIO · EM MANUSEIO · MANUSEADO - FINALIZADO |
| STATUS / PAGAMENTO (`UF_CRM_1760188093962`) | lista |  |  | PAGANDO EM DIAS · ATRASADO · PAGO - QUITADO |
| STATUS / TRIAGEM (`UF_CRM_1760186308025`) | lista |  |  | TRIAGEM / PROGRAMADA · TRIAGEM / URGENTE · TRIAGEM / DIÁRIA · EM TRIAGEM |
| STUDIO / GRAVAÇÃO (`UF_CRM_1758655488`) | reserva de recurso |  | sim | SILK TÊXTIL · TAMPOGRAFIA |
| VALOR TOTAL / NEGOCIADO / GRAVAÇÃO (`UF_CRM_1762111886`) | dinheiro |  |  |  |
| VALOR / FRETE / PRÉ-NEGOCIADO (`UF_CRM_1761224155283`) | dinheiro |  |  |  |
| VALOR UNITÁRIO / NEGOCIADO / FORNECEDOR (`UF_CRM_1761314641220`) | dinheiro |  |  |  |
| VALOR UNITÁRIO / NEGOCIADO / GRAVAÇÃO (`UF_CRM_1761314697331`) | dinheiro |  |  |  |

### Follow Up | Orçamentos (1954) — 8 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| TEMPERATURA - NEGOCIAÇÃO (`UF_CRM_376_1762434014`) | lista |  |  | QUENTE · FRIO · MORNO |
| CONTATO (`UF_CRM_376_1762467703`) | vínculo CRM |  |  | CONTACT |
| CONECTADO? (`UF_CRM_376_1762468052`) | lista |  |  | SIM · NÃO |
| DATA - PREVISTA - FECHAMENTO (`UF_CRM_376_1762468135`) | data |  |  |  |
| FONTE - CLIENTE (`UF_CRM_376_1762468209`) | lista do CRM |  |  | SOURCE |
| PRIMEIRA - NEGOCIAÇÃO (`UF_CRM_376_1762468399`) | lista |  |  | SIM · NÃO |
| RISCO - PERDA - NEGÓCIO (`UF_CRM_376_1762468492`) | lista |  |  | PREÇO + BAIXO - CONCORRENTE · FALTA DE CONEXÃO - COMPRADOR |
| 01. teste (`UF_CRM_376_1762967118`) | texto |  |  |  |

### Comercial | SDR (2010) — 0 campos

_Sem campos personalizados._

### Negócio Distribuído | Filiais / PAS (2274) — 32 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| FRETE (`UF_CRM_504_1773405956`) | lista |  |  | CIF / FRETE GRÁTIS · FOB / FRETE REPASSADO AO CLIENTE · FOB / FRETE REPASSADO AO CLIENTE / VALOR PRÉ NEGOCIADO |
| MATERIAL / EVENTO (`UF_CRM_504_1773406576`) | lista |  |  | SIM |
| PROPOSTA / COMERCIAL (`UF_CRM_504_1773409513`) | arquivo |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_504_1773409645`) | lista |  |  | SIM |
| REPETIÇÃO / PEDIDO (`UF_CRM_504_1773411586`) | vínculo CRM |  |  | DEAL, DYNAMIC_2054 |
| VALOR / FRETE / PRÉ-NEGOCIADO (`UF_CRM_504_1773418025`) | dinheiro |  |  |  |
| RAZÃO SOCIAL / VALIDADA? (`UF_CRM_504_1773418433`) | lista |  |  | SIM · NÃO |
| FILIAIS / EMPRESA (`UF_CRM_504_1773418582`) | vínculo CRM |  | sim | COMPANY |
| ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO? (`UF_CRM_504_1773418924`) | lista |  |  | SIM · NÃO |
| ENDEREÇO (`UF_CRM_504_1773419080`) | texto |  |  |  |
| CEP (`UF_CRM_504_1773419255`) | texto |  |  |  |
| CIDADE (`UF_CRM_504_1773419283`) | texto |  |  |  |
| ESTADO (`UF_CRM_504_1773419299`) | texto |  |  |  |
| CNPJ / VALIDADO? (`UF_CRM_504_1773419328`) | lista |  |  | SIM · NÃO |
| NEGOCIO (`UF_CRM_504_1773419622`) | vínculo CRM |  |  | DEAL |
| ARTES / MOCKUP / APROVADO (`UF_CRM_504_1773420646`) | arquivo |  | sim |  |
| EXIGÊNCIA / FATURAMENTO (`UF_CRM_504_1773420688`) | lista |  |  | BRASIL MARCAS · JOAQUIM ROSA · JOÃO ROSA |
| DATA ENTREGA / PEDIDO (`UF_CRM_504_1773421287`) | data e hora |  |  |  |
| CNPJ (`UF_CRM_504_1773422833`) | texto |  |  |  |
| RAZÃO SOCIAL (`UF_CRM_504_1773423024`) | texto |  |  |  |
| INSCRIÇÃO ESTADUAL (`UF_CRM_504_1773423435`) | texto |  |  |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_504_1773486733`) | lista |  |  | MATRIZ · FILIAL |
| #AUTOMAÇÃO / QUANTIDADE (`UF_CRM_504_1773486822`) | sim/não |  |  |  |
| #AUTOMAÇÃO / SEQUENCIAFILIAL (`UF_CRM_504_1773489627`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARDMATRIZ (`UF_CRM_504_1773493138`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARDFILIAL (`UF_CRM_504_1773493228`) | texto |  | sim |  |
| EDITAR QUANTIDADE PRODUTOS (`UF_CRM_504_1773582079`) | sim/não |  |  |  |
| #AUTOMAÇÃO / FILIAL (`UF_CRM_504_1773663978`) | sim/não |  |  |  |
| #AUTOMAÇÃO / IDSCARDFILIAL, (`UF_CRM_504_1773669382`) | texto |  | sim |  |
| #AUTOMAÇÃO / IDCARDLOG (`UF_CRM_504_1774464651`) | texto |  | sim |  |
| GRUPO / PRODUÇÃO (`UF_CRM_504_1773424969`) | lista |  |  | PRONTA ENTREGA - LISO · FABRICADO - LISO · FABRICADO - PERSONALIZADO |
| INFORMAÇÕES DA SUA EMPRESA (`UF_CRM_504_1773426570`) | vínculo CRM |  |  | LEAD |

## 2. Comercial — cadastros e inteligência de dados


### Empresas (Clientes) (1316) — 38 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| TIPO (`UF_CRM_106_1758984703030`) | lista |  | sim | true - MATRIZ · false - FILIAL |
| DATA - ABERTURA (`UF_CRM_106_1758984836813`) | data |  | sim |  |
| SITUAÇÃO CADASTRAL (`UF_CRM_106_1758984913382`) | lista |  | sim | 2 - ATIVA · 8 - BAIXADA · 4 - INAPTA · 3 - SUSPENSA · 1 - NULA |
| ENDEREÇO (`UF_CRM_106_1758984996693`) | endereço |  |  |  |
| ESTADOS (`UF_CRM_106_1758985082062`) | lista |  | sim | SÃO PAULO - SP · MINAS GERAIS - MG · GOIÁS - GO |
| CIDADES (`UF_CRM_106_1758985244310`) | lista |  | sim | SÃO PAULO, SP (3550308) · VOTUPORANGA, SP (3557105) |
| CNAES (`UF_CRM_106_1758985381989`) | lista |  | sim |  |
| Capital Social (`UF_CRM_106_1758998865606`) | texto |  |  |  |
| PORTE (`UF_CRM_106_1758999591749`) | lista |  |  | MICROEMPRESA - 1 · EMPRESA DE PEQUENO PORTE - 3 · DEMAIS - 5 |
| CAPITAL SOCIAL  (`UF_CRM_106_1758999657440`) | número decimal |  |  |  |
| 0 (`UF_CRM_106_1758999976595`) | número decimal |  |  |  |
| NATUREZA JURÍDICA (`UF_CRM_106_1759034006986`) | lista |  |  | 101-5 - Órgão publico do poder executivo federal · 102-3 - Órgão publico do poder executivo estadual ou do Distrito Federal · 103-1 - Órgão publico do poder executivo municipal · 104-0 - Órgão publico do poder legislativo Federal · 105-8 - Órgão publico do poder legislativo estadual ou do distrito Federal · 106-6 - Órgão publico do poder legislativo Municipal · 107-4 - Órgão publico do poder judiciario Federal · 108-2 - Órgão publico do poder judiciario Estadual · 110-4 - Autarquia Federal · 111-2 - Autarquia Estadual ou do distrito Federal · 112-0 - Autarquia Municipal · 113-9 - Fundação publica de direito publico Federal · 114-7 - Fundação publica de direito publico estadual ou do distrito federal · 115-5 - Fundação publica de direito publico Municipal · 116-3 - Órgão publico autonomo federal · 117-1 - Órgão Publico autonomo estadual ou do distrito Federal · 118-0 - Órgão Publico autonomo municipal · 119-8 - Comissão polinacional · 120-1 - Fundo publico · 121-0 - Consorcio publico de direito publico(Associação publica) · 122-8 - Consorcio publico de direito privado · 123-6 - Estado ou Distrito federal · 124-4 - Municipio · 125-2 - Fundação Publica de direito Privado Federal · 126-0 - Fundação publica de direito privado estadual ou do distrito federal · 127-9 - Fundação publica de direito privado municipal · 128-7 - Fundo publico da administração indireta federal · 129-5 - fundo publico da administração indireta estadual ou do distrito Federal · 130-9 - Fundo publico da administração indireta Municipal · 131-7 -fundo publico da administração direta federal · 132-5 - fundo publico da administração direta estadual ou do distrito federal · 133-3 - Fundo publico da administração direta municipal · 134-1 - união · 135-0 - Entidade publica sob regime Especial · 201-1 - Empresa Publica · 203-8 - Sociedade de economia mista · 204-6 - Sociedade Anonima Aberta · 205-4 - Sociedade Anonima Fechada · 206-2 - Sociedade Empresaria Limitada · 207-0 - Sociedade empresaria em Nome Coletivo · 208-9 - Sociedade Empresária em Comandita Simples · 209-7 - Sociedade empresaria em comandita por Ações · 210-0 - Sociedade Mercantil de Capital e Industria · 212-7 - Sociedade em Conta de Participação · 213-5 - Empresario(individual) · 214-3 - Cooperativa · 215-1 - Consorcio de Sociedades · 216-0 - Grupo de Sociedades · 217-8 - Estabelecimento, no Brasil, de Sociedade Estrangeiras · 219-4 - Estabelecimento, no Brasil, de Empresa Binacional Argentino-Brasileira · 221-6 - Empresa Domiciliada no exterior · 222-4 - Clube/Fundo de investimento · 223-2 - Sociedade Simples Pura · 224-0 - Sociedade Simples Limitada · 225-9 - Sociedade Simples em Nome Coletivo · 226-7 - Sociedade Simples em Comandita Simples · 227-5 - Empresa Binacional · 228-3 - Consorcio de Empregadores · 229-1 - Consorcio Simples · 230-5 - Empresa Individual de responsabilidade limitada (de Natureza Empresaria) · 231-3 - Empresa individual de Responsabilidade Limitada (de Natureza Simples) · 232-1 - Sociedade Unipessoal de Advocacia · 233-0 - Cooperativas de Consumo · 234-8 - Empresa Simples de Inovação · 303-4 - Serviço Notarial e Registral (cartorio) · 306-9 - Fundação Privada · 307-7 - Serviço Social Autonomo · 308-5 - Condominio Edilicio · 310-7 - Comissão de Conciliação Previa · 311-5 - Entidade de Mediação e Arbitragem · 313-1 - Entidade Sindical · 320-4 - Estabelecimento, no Brasil, de Fundação ou Associação Estrangeiras · 321-2 - Fundação ou Associação Domiciliada no Exterior · 322-0 - Organização Religiosa · 323-9 - Comunidade Indigena · 324-7 - Fundo Privado · 325-5 - Órgão de Direção Nacional de Partido politico · 326-3 - Órgão de Direção Regional de Partido Politico · 327-1 - Órgão de direção Local de Partido Politico · 328-0 - Comite Financeiro de Partido politico · 329-8 - Frente Plebiscitaria ou Referendaria · 330-1 - Organizacão Social (OS) · 332-8 - Plano de Beneficios de Previdencia Complementar Fechada · 399-9 - Associação Privada · 401-4 - Empresa Individual Imobiliaria · 408-1 - Contribuinte Individual · 409-0 - Candidato a Cargo politico Eletivo · 412-0 - Produtor Rural(Pessoa Fisica) · 501-0 - Organização Internacional · 502-9 - Representação Diplomatica Estrangeira · 503-7 - Outras Instituições · 888-5 - Natureza Juridica Não informada |
| Nome da Empresa (`UF_CRM_106_1759037755099`) | texto |  |  |  |
| CNPJ da Empresa (`UF_CRM_106_1759037777650`) | texto |  |  |  |
| Data Inicial da Empresa (`UF_CRM_106_1759037804258`) | texto |  |  |  |
| Natureza Juridica (`UF_CRM_106_1759037827794`) | texto |  |  |  |
| Ramo  (`UF_CRM_106_1759037839458`) | texto |  |  |  |
| Telefone Principal (`UF_CRM_106_1759037851954`) | texto |  |  |  |
| Telefone Secundário (`UF_CRM_106_1759037863906`) | texto |  |  |  |
| Email (`UF_CRM_106_1759037875082`) | texto |  |  |  |
| Endereço (`UF_CRM_106_1759261710443`) | texto |  |  |  |
| CEP (`UF_CRM_106_1759261748610`) | texto |  |  |  |
| Codigo IBGE (`UF_CRM_106_1759261833202`) | texto |  |  |  |
| CNAES Secundário (`UF_CRM_106_1759261856898`) | texto |  |  |  |
| CNAES Principal (`UF_CRM_106_1759261905714`) | texto |  |  |  |
| Capital Social (`UF_CRM_106_1759261930386`) | texto |  |  |  |
| Nome fantasia (`UF_CRM_106_1759263276103`) | texto |  |  |  |
| Novo campo (`UF_CRM_106_1759344071`) | texto |  | sim |  |
| Novo campo (`UF_CRM_106_1234567890`) | texto |  |  |  |
| Cidade (`UF_CRM_106_CIDADE`) | texto |  |  |  |
| Cidade (`UF_CRM_106_1759502954662`) | texto |  |  |  |
| Estado (`UF_CRM_106_1759502968662`) | texto |  |  |  |
| Atividade Economica (`UF_CRM_106_1759628691904`) | lista |  |  | Teste · teste1 |
| Atividade Economica (`UF_CRM_106_1759634235802`) | lista |  |  | 111301 - Cultivo de arroz · 111302 - Cultivo de milho · 111303 - Cultivo de trigo · 111399 - Cultivo de outros cereais não especificados anteriormente · 112101 - Cultivo de algodão herbáceo · 112102 - Cultivo de juta · 112199 - Cultivo de outras fibras de lavoura temporária não especificadas anteriormente · 113000 - Cultivo de cana-de-açúcar · 114800 - Cultivo de fumo · 115600 - Cultivo de soja · 116401 - Cultivo de amendoim · 116402 - Cultivo de girassol · 116403 - Cultivo de mamona · 116499 - Cultivo de outras oleaginosas de lavoura temporária não especificadas anteriormente · 119901 - Cultivo de abacaxi · 119902 - Cultivo de alho · 119903 - Cultivo de batata-inglesa · 119904 - Cultivo de cebola · 119905 - Cultivo de feijão · 119906 - Cultivo de mandioca · 119907 - Cultivo de melão · 119908 - Cultivo de melancia · 119909 - Cultivo de tomate rasteiro · 119999 - Cultivo de outras plantas de lavoura temporária não especificadas anteriormente · 121101 - Horticultura · 121102 - Cultivo de morango · 122900 - Cultivo de flores e plantas ornamentais · 122900 - - Cultivo de flores e plantas ornamentais · 131800 - Cultivo de laranja · 132600 - Cultivo de uva · 133401 - Cultivo de açaí · 133402 - Cultivo de banana · 133403 - Cultivo de caju · 133404 - Cultivo de cítricos · 133405 - Cultivo de coco-da-baía · 133406 - Cultivo de guaraná · 133407 - Cultivo de maçã · 133408 - Cultivo de mamão · 133409 - Cultivo de maracujá · 133410 - Cultivo de manga · 133411 - Cultivo de pêssego · 133499 - Cultivo de frutas de lavoura permanente não especificadas anteriormente · 134200 - Cultivo de café · 135100 - Cultivo de cacau · 139301 - Cultivo de chá-da-índia · 139302 - Cultivo de erva-mate · 139303 - Cultivo de pimenta-do-reino · 139304 - Cultivo de plantas para condimento · 139305 - Cultivo de dendê · 139306 - Cultivo de seringueira · 139399 - Cultivo de outras plantas de lavoura permanente não especificadas anteriormente · 141501 - Produção de sementes certificadas · 141502 - Produção de sementes certificadas de forrageiras para formação de pasto · 142300 - Produção de mudas e outras formas de propagação vegetal · 151201 - Criação de bovinos para corte · 151202 - Criação de bovinos para leite · 151203 - Criação de bovinos · 152101 - Criação de bufalinos · 152102 - Criação de equinos · 152103 - Criação de asininos e muares · 153901 - Criação de caprinos · 153902 - Criação de ovinos · 154700 - Criação de suínos · 155501 - Criação de frangos para corte · 155502 - Produção de pintos de um dia · 155503 - Criação de outros galináceos · 155504 - Criação de aves · 155505 - Produção de ovos · 159801 - Apicultura · 159802 - Criação de animais de estimação · 159803 - Criação de escargô · 159804 - Criação de bicho-da-seda · 159899 - Criação de outros animais não especificados anteriormente · 161001 - Serviço de pulverização e controle de pragas agrícolas · 161002 - Serviço de poda de árvores para lavouras · 161003 - Serviço de preparação de terreno · 161099 - Atividades de apoio à agricultura não especificadas anteriormente · 162801 - Serviço de inseminação artificial em animais · 162802 - Serviço de tosquiamento de ovinos · 162803 - Serviço de manejo de animais · 162899 - Atividades de apoio à pecuária não especificadas anteriormente · 163600 - Atividades de pós-colheita · 170900 - Caça e serviços relacionados · 111302 - Cultivo de milho - errado · 210101 - Cultivo de eucalipto · 210102 - Cultivo de acácia-negra · 210103 - Cultivo de pinus · 210104 - Cultivo de teca · 210105 - Cultivo de espécies madeireiras · 210106 - Cultivo de mudas em viveiros florestais · 210107 - Extração de madeira em florestas plantadas · 210108 - Produção de carvão vegetal - florestas plantadas · 210109 - Produção de casca de acácia-negra - florestas plantadas · 210199 - Produção de produtos não madeireiros não especificados anteriormente em florestas plantadas · 220901 - Extração de madeira em florestas nativas · 220902 - Produção de carvão vegetal - florestas nativas · 220903 - Coleta de castanha-do-pará em florestas nativas · 220904 - Coleta de látex em florestas nativas · 220905 - Coleta de palmito em florestas nativas · 220906 - Conservação de florestas nativas · 220999 - Coleta de produtos não madeireiros não especificados anteriormente em florestas nativas · 230600 - Atividades de apoio à produção florestal · 311601 - Pesca de peixes em água salgada · 311602 - Pesca de crustáceos e moluscos em água salgada · 311603 - Coleta de outros produtos marinhos · 311604 - Atividades de apoio à pesca em água salgada · 312401 - Pesca de peixes em água doce · 312402 - Pesca de crustáceos e moluscos em água doce · 312403 - Coleta de outros produtos aquáticos de água doce · 312404 - Atividades de apoio à pesca em água doce · 321301 - Criação de peixes em água salgada e salobra · 321302 - Criação de camarões em água salgada e salobra · 321303 - Criação de ostras e mexilhões em água salgada e salobra · 321304 - Criação de peixes ornamentais em água salgada e salobra · 321305 - Atividades de apoio à aquicultura em água salgada e salobra · 321399 - Cultivos e semicultivos da aquicultura em água salgada e salobra não especificados anteriormente · 322101 - Criação de peixes em água doce · 322102 - Criação de camarões em água doce · 322103 - Criação de ostras e mexilhões em água doce · 322104 - Criação de peixes ornamentais em água doce · 322105 - Ranicultura · 322106 - Criação de jacaré · 322107 - Atividades de apoio à aquicultura em água doce · 322199 - Cultivos e semicultivos da aquicultura em água doce não especificados anteriormente · 500301 - Extração de carvão mineral · 500302 - Beneficiamento de carvão mineral · 600001 - Extração de petróleo e gás natural · 600002 - Extração e beneficiamento de xisto · 600003 - Extração e beneficiamento de areias betuminosas · 710301 - Extração de minério de ferro · 710302 - Pelotização · 721901 - Extração de minério de alumínio · 721902 - Beneficiamento de minério de alumínio · 722701 - Extração de minério de estanho · 722702 - Beneficiamento de minério de estanho · 723501 - Extração de minério de manganês · 723502 - Beneficiamento de minério de manganês · 724301 - Extração de minério de metais preciosos · 724302 - Beneficiamento de minério de metais preciosos · 725100 - Extração de minerais radioativos · 729401 - Extração de minérios de nióbio e titânio · 729402 - Extração de minério de tungstênio · 729403 - Extração de minério de níquel · 729404 - Extração de minérios de cobre · 729405 - Beneficiamento de minérios de cobre · 810001 - Extração de ardósia e beneficiamento associado · 810002 - Extração de granito e beneficiamento associado · 810003 - Extração de mármore e beneficiamento associado · 810004 - Extração de calcário e dolomita e beneficiamento associado · 810005 - Extração de gesso e caulim · 810006 - Extração de areia · 810007 - Extração de argila e beneficiamento associado · 810008 - Extração de saibro e beneficiamento associado · 810009 - Extração de basalto e beneficiamento associado · 810010 - Beneficiamento de gesso e caulim associado à extração · 810099 - Extração e britamento de pedras e outros materiais para construção e beneficiamento associado · 891600 - Extração de minerais para fabricação de adubos · 892401 - Extração de sal marinho · 892402 - Extração de sal-gema · 892403 - Refino e outros tratamentos do sal · 893200 - Extração de gemas (pedras preciosas e semipreciosas) · 899101 - Extração de grafita · 899102 - Extração de quartzo · 899103 - Extração de amianto · 899199 - Extração de outros minerais não metálicos não especificados anteriormente · 910600 - Atividades de apoio à extração de petróleo e gás natural · 990401 - Atividades de apoio à extração de minério de ferro · 990402 - Atividades de apoio à extração de minerais metálicos não ferrosos · 990403 - Atividades de apoio à extração de minerais não metálicos · 1011201 - Frigorífico - abate de bovinos · 1011202 - Frigorífico - abate de equinos · 1011203 - Frigorífico - abate de ovinos e caprinos · 1011204 - Frigorífico - abate de bufalinos · 1011205 - Matadouro - abate de reses sob contrato · 1012101 - Abate de aves · 1012102 - Abate de pequenos animais · 1012103 - Frigorífico - abate de suínos · 1012104 - Matadouro - abate de suínos sob contrato · 1013901 - Fabricação de produtos de carne · 1013902 - Preparação de subprodutos do abate · 1020101 - Preservação de peixes · 1020102 - Fabricação de conservas de peixes · 1031700 - Fabricação de conservas de frutas · 1032501 - Fabricação de conservas de palmito · 1032599 - Fabricação de conservas de legumes e outros vegetais · 1033301 - Fabricação de sucos concentrados de frutas · 1033302 - Fabricação de sucos de frutas · 1041400 - Fabricação de óleos vegetais em bruto · 1042200 - Fabricação de óleos vegetais refinados · 1043100 - Fabricação de margarina e outras gorduras vegetais e de óleos não comestíveis de animais · 1051100 - Preparação do leite · 1052000 - Fabricação de laticínios · 1053800 - Fabricação de sorvetes e outros gelados comestíveis · 1061901 - Beneficiamento de arroz · 1061902 - Fabricação de produtos do arroz · 1062700 - Moagem de trigo e fabricação de derivados · 1063500 - Fabricação de farinha de mandioca e derivados · 1064300 - Fabricação de farinha de milho e derivados · 1065101 - Fabricação de amidos e féculas de vegetais · 1065102 - Fabricação de óleo de milho em bruto · 1065103 - Fabricação de óleo de milho refinado · 1066000 - Fabricação de alimentos para animais · 1069400 - Moagem e fabricação de produtos de origem vegetal não especificados anteriormente · 1071600 - Fabricação de açúcar em bruto · 1072401 - Fabricação de açúcar de cana refinado · 1072402 - Fabricação de açúcar de cereais (dextrose) e de beterraba · 1081301 - Beneficiamento de café · 1081302 - Torrefação e moagem de café · 1082100 - Fabricação de produtos à base de café · 1091101 - Fabricação de produtos de panificação industrial · 1091102 - Fabricação de produtos de padaria e confeitaria com predominância de produção própria · 1092900 - Fabricação de biscoitos e bolachas · 1093701 - Fabricação de produtos derivados do cacau e de chocolates · 1093702 - Fabricação de frutas cristalizadas · 1094500 - Fabricação de massas alimentícias · 1095300 - Fabricação de especiarias · 1096100 - Fabricação de alimentos e pratos prontos · 1096100 - - Fabricação de alimentos e pratos prontos · 1099601 - Fabricação de vinagres · 1099602 - - Fabricação de pós alimentícios · 1099602 - Fabricação de pós-alimentícios · 1099603 - Fabricação de fermentos e leveduras · 1099604 - Fabricação de gelo comum · 1099605 - Fabricação de produtos para infusão (chá · 1099606 - Fabricação de adoçantes naturais e artificiais · 1099607 - Fabricação de alimentos dietéticos e complementos alimentares · 1099699 - Fabricação de outros produtos alimentícios não especificados anteriormente · 1111901 - Fabricação de aguardente de cana-de-açúcar · 1111902 - Fabricação de outras aguardentes e bebidas destiladas · 1112700 - Fabricação de vinho · 1113501 - Fabricação de malte · 1113502 - Fabricação de cervejas e chopes · 1121600 - Fabricação de águas envasadas · 1122401 - Fabricação de refrigerantes · 1122402 - Fabricação de chá mate e outros chás prontos para consumo · 1122403 - Fabricação de refrescos · 1122404 - Fabricação de bebidas isotônicas · 1122499 - Fabricação de outras bebidas não alcoólicas não especificadas anteriormente · 1210700 - Processamento industrial do fumo · 1220401 - Fabricação de cigarros · 1220402 - Fabricação de cigarrilhas e charutos · 1220403 - Fabricação de filtros para cigarros · 1220499 - Fabricação de outros produtos do fumo · 1311100 - Preparação e fiação de fibras de algodão · 1312000 - Preparação e fiação de fibras têxteis naturais · 1313800 - Fiação de fibras artificiais e sintéticas · 1314600 - Fabricação de linhas para costurar e bordar · 1321900 - Tecelagem de fios de algodão · 1322700 - Tecelagem de fios de fibras têxteis naturais · 1323500 - Tecelagem de fios de fibras artificiais e sintéticas · 1330800 - Fabricação de tecidos de malha · 1340501 - Estamparia e texturização em fios · 1340502 - Alvejamento · 1340599 - Outros serviços de acabamento em fios · 1351100 - Fabricação de artefatos têxteis para uso doméstico · 1352900 - Fabricação de artefatos de tapeçaria · 1353700 - Fabricação de artefatos de cordoaria · 1354500 - Fabricação de tecidos especiais · 1359600 - Fabricação de outros produtos têxteis não especificados anteriormente · 1411801 - Confecção de roupas íntimas · 1411802 - Facção de roupas íntimas · 1411802 - - Facção de roupas íntimas · 1412601 - - Confecção de peças de vestuário · 1412601 - Confecção de peças do vestuário · 1412602 - Confecção · 1412603 - Facção de peças do vestuário · 1413401 - Confecção de roupas profissionais · 1413402 - Confecção · 1413403 - Facção de roupas profissionais · 1414200 - Fabricação de acessórios do vestuário · 1421500 - Fabricação de meias · 1422300 - Fabricação de artigos do vestuário · 1510600 - Curtimento e outras preparações de couro · 1510600 - - Curtimento e outras preparações de couro · 1521100 - Fabricação de artigos para viagem · 1529700 - Fabricação de artefatos de couro não especificados anteriormente · 1531901 - Fabricação de calçados de couro · 1531902 - Acabamento de calçados de couro sob contrato · 1532700 - Fabricação de tênis de qualquer material · 1533500 - Fabricação de calçados de material sintético · 1539400 - - Fabricação de calçados de materiais não especificados anteriormente · 1539400 - Fabricação de calçados de materiais não especificados · anteriormente" - 15 · 1540800 - Fabricação de partes para calçados · 155501 - - Criação de frangos para corte · 1610201 - Serrarias com desdobramento de madeira · 1610202 - - Serrarias sem desdobramento de madeira · 1610203 - Serrarias com desdobramento de madeira em bruto · 1610204 - Serrarias sem desdobramento de madeira em bruto - Resseragem · 1610205 - Serviço de tratamento de madeira realizado sob contrato · 1621800 - Fabricação de madeira laminada e de chapas de madeira compensada · 1622601 - Fabricação de casas de madeira pré-fabricadas · 1622602 - Fabricação de esquadrias de madeira e de peças de madeira para instalações industriais e comerciais · 1622699 - Fabricação de outros artigos de carpintaria para construção · 1623400 - Fabricação de artefatos de tanoaria e de embalagens de madeira · 1629301 - Fabricação de artefatos diversos de madeira · 1629302 - Fabricação de artefatos diversos de cortiça · 1710900 - Fabricação de celulose e outras pastas para a fabricação de papel · 1721400 - Fabricação de papel · 1722200 - Fabricação de cartolina e papel-cartão · 1731100 - Fabricação de embalagens de papel · 1732000 - Fabricação de embalagens de cartolina e papel-cartão · 1733800 - Fabricação de chapas e de embalagens de papelão ondulado · 1741901 - Fabricação de formulários contínuos · 1741902 - - Fabricação de produtos de papel · 1741902 - Fabricação de produtos de papel · 1742701 - Fabricação de fraldas descartáveis · 1742702 - Fabricação de absorventes higiênicos · 1742799 - Fabricação de produtos de papel para uso doméstico e higiênico-sanitário não especificados anteriormente · 1749400 - Fabricação de produtos de pastas celulósicas · 1811301 - Impressão de jornais · 1811302 - Impressão de livros · 1812100 - Impressão de material de segurança · 1813001 - Impressão de material para uso publicitário · 1813001 - - Impressão de material para uso publicitário · 1813099 - Impressão de material para outros usos · 1821100 - Serviços de pré-impressão · 1822901 - Serviços de encadernação e plastificação · 1822999 - Serviços de acabamentos gráficos · 1830001 - Reprodução de som em qualquer suporte · 1830002 - Reprodução de vídeo em qualquer suporte · 1830003 - Reprodução de software em qualquer suporte · 1910100 - Coquerias · 1921700 - Fabricação de produtos do refino de petróleo · 1922501 - Formulação de combustíveis · 1922502 - Rerrefino de óleos lubrificantes · 1922599 - Fabricação de outros produtos derivados do petróleo · 1931400 - Fabricação de álcool · 1932200 - Fabricação de biocombustíveis · 2011800 - Fabricação de cloro e álcalis · 2012600 - Fabricação de intermediários para fertilizantes · 2013401 - Fabricação de adubos e fertilizantes organo-minerais · 2013402 - Fabricação de adubos e fertilizantes · 2014200 - Fabricação de gases industriais · 2019301 - Elaboração de combustíveis nucleares · 2019399 - Fabricação de outros produtos químicos inorgânicos não especificados anteriormente · 2021500 - Fabricação de produtos petroquímicos básicos · 2022300 - Fabricação de intermediários para plastificantes · 2029100 - Fabricação de produtos químicos orgânicos não especificados anteriormente · 2031200 - Fabricação de resinas termoplásticas · 2031200 - - Fabricação de resinas termoplásticas · 2032100 - Fabricação de resinas termofixas · 2033900 - Fabricação de elastômeros · 2040100 - Fabricação de fibras artificiais e sintéticas · 2051700 - Fabricação de defensivos agrícolas · 2052500 - Fabricação de desinfestantes domissanitários · 2061400 - Fabricação de sabões e detergentes sintéticos · 2062200 - Fabricação de produtos de limpeza e polimento · 2062200 - - Fabricação de produtos de limpeza e polimento · 2063100 - Fabricação de cosméticos · 2071100 - Fabricação de tintas · 2072000 - Fabricação de tintas de impressão · 2073800 - Fabricação de impermeabilizantes · 2091600 - Fabricação de adesivos e selantes · 2092401 - Fabricação de pólvoras · 2092402 - Fabricação de artigos pirotécnicos · 2092403 - Fabricação de fósforos de segurança · 2093200 - Fabricação de aditivos de uso industrial · 2094100 - Fabricação de catalisadores · 2099101 - Fabricação de chapas · 2099199 - Fabricação de outros produtos químicos não especificados anteriormente · 210107 - - Extração de madeira em florestas plantadas · 2110600 - Fabricação de produtos farmoquímicos · 2121101 - Fabricação de medicamentos alopáticos para uso humano · 2121102 - Fabricação de medicamentos homeopáticos para uso humano · 2121103 - Fabricação de medicamentos fitoterápicos para uso humano · 2122000 - Fabricação de medicamentos para uso veterinário · 2123800 - Fabricação de preparações farmacêuticas · 2211100 - Fabricação de pneumáticos e de câmaras-de-ar · 2212900 - Reforma de pneumáticos usados · 2219600 - - Fabricação de artefatos de borracha não especificados anteriormente · 2219600 - Fabricação de artefatos de borracha não especificados · anteriormente" - 22 · 2221800 - Fabricação de laminados planos e tubulares de material plástico · 2222600 - Fabricação de embalagens de material plástico · 2223400 - Fabricação de tubos e acessórios de material plástico para uso na construção · 2229301 - Fabricação de artefatos de material plástico para uso pessoal e doméstico · 2229302 - Fabricação de artefatos de material plástico para usos industriais · 2229303 - Fabricação de artefatos de material plástico para uso na construção · 2229399 - Fabricação de artefatos de material plástico para outros usos não especificados anteriormente · 2311700 - Fabricação de vidro plano e de segurança · 2312500 - Fabricação de embalagens de vidro · 2319200 - Fabricação de artigos de vidro · 2320600 - Fabricação de cimento · 2330301 - Fabricação de estruturas pré-moldadas de concreto armado · 2330302 - Fabricação de artefatos de cimento para uso na construção · 2330303 - Fabricação de artefatos de fibrocimento para uso na construção · 2330304 - Fabricação de casas pré-moldadas de concreto · 2330305 - Preparação de massa de concreto e argamassa para construção · 2330399 - Fabricação de outros artefatos e produtos de concreto · 2341900 - Fabricação de produtos cerâmicos refratários · 2342701 - Fabricação de azulejos e pisos · 2342702 - Fabricação de artefatos de cerâmica e barro cozido para uso na construção · 2349401 - Fabricação de material sanitário de cerâmica · 2349499 - Fabricação de produtos cerâmicos não-refratários não especificados anteriormente · 2349499 - Fabricação de produtos cerâmicos não refratários não especificados anteriormente · 2391501 - Britamento de pedras · 2391502 - Aparelhamento de pedras para construção · 2391503 - Aparelhamento de placas e execução de trabalhos em mármore · 2392300 - Fabricação de cal e gesso · 2399101 - Decoração · 2399102 - Fabricação de abrasivos · 2399199 - - Fabricação de outros produtos de minerais não-metálicos não especificados anteriormente · 2399199 - Fabricação de outros produtos de minerais não metálicos não especificados anteriormente · 2411300 - Produção de ferro-gusa · 2412100 - Produção de ferroligas · 2421100 - Produção de semiacabados de aço · 2422901 - Produção de laminados planos de aço ao carbono · 2422902 - Produção de laminados planos de aços especiais · 2423701 - Produção de tubos de aço sem costura · 2423702 - Produção de laminados longos de aço · 2424501 - Produção de arames de aço · 2424502 - Produção de relaminados · 2431800 - Produção de tubos de aço com costura · 2439300 - Produção de outros tubos de ferro e aço · 2441501 - Produção de alumínio e suas ligas em formas primárias · 2441502 - Produção de laminados de alumínio · 2442300 - Metalurgia dos metais preciosos · 2443100 - Metalurgia do cobre · 2449101 - Produção de zinco em formas primárias · 2449102 - Produção de laminados de zinco · 2449103 - Fabricação de ânodos para galvanoplastia · 2449199 - - Metalurgia de outros metais não-ferrosos e suas ligas não especificados anteriormente · 2449199 - Metalurgia de outros metais não ferrosos e suas ligas não especificados anteriormente · 2451200 - Fundição de ferro e aço · 2452100 - - Fundição de metais não-ferrosos e suas ligas · 2452100 - Fundição de metais não ferrosos e suas ligas · 2511000 - Fabricação de estruturas metálicas · 2512800 - Fabricação de esquadrias de metal · 2513600 - Fabricação de obras de caldeiraria pesada · 2513600 - - Fabricação de obras de caldeiraria pesada · 2521700 - Fabricação de tanques · 2522500 - Fabricação de caldeiras geradoras de vapor · 2531401 - Produção de forjados de aço · 2531402 - Produção de forjados de metais não-ferrosos e suas ligas · 2531402 - Produção de forjados de metais não ferrosos e suas ligas · 2532201 - Produção de artefatos estampados de metal · 2532202 - Metalurgia do pó · 2539001 - - Serviços de usinagem · 2539001 - Serviços de usinagem · 2539002 - Serviços de tratamento e revestimento em metais · 2541100 - Fabricação de artigos de cutelaria · 2542000 - Fabricação de artigos de serralheria · 2543800 - Fabricação de ferramentas · 2550101 - Fabricação de equipamento bélico pesado · 2550102 - Fabricação de armas de fogo · 2591800 - Fabricação de embalagens metálicas · 2592601 - Fabricação de produtos de trefilados de metal padronizados · 2592602 - Fabricação de produtos de trefilados de metal · 2593400 - Fabricação de artigos de metal para uso doméstico e pessoal · 2599301 - Serviços de confecção de armações metálicas para a construção · 2599302 - Serviço de corte e dobra de metais · 2599399 - Fabricação de outros produtos de metal não especificados anteriormente · 2610800 - Fabricação de componentes eletrônicos · 2621300 - Fabricação de equipamentos de informática · 2622100 - Fabricação de periféricos para equipamentos de informática · 2631100 - Fabricação de equipamentos transmissores de comunicação · 2632900 - Fabricação de aparelhos telefônicos e de outros equipamentos de comunicação · 2640000 - Fabricação de aparelhos de recepção · 2651500 - Fabricação de aparelhos e equipamentos de medida · 2652300 - Fabricação de cronômetros e relógios · 2660400 - Fabricação de aparelhos eletromédicos e eletroterapêuticos e equipamentos de irradiação · 2670101 - Fabricação de equipamentos e instrumentos ópticos · 2670102 - Fabricação de aparelhos fotográficos e cinematográficos · 2680900 - Fabricação de mídias virgens · 2710401 - Fabricação de geradores de corrente contínua e alternada · 2710402 - Fabricação de transformadores · 2710403 - Fabricação de motores elétricos · 2721000 - Fabricação de pilhas · 2722801 - Fabricação de baterias e acumuladores para veículos automotores · 2722802 - Recondicionamento de baterias e acumuladores para veículos automotores · 2731700 - Fabricação de aparelhos e equipamentos para distribuição e controle de energia elétrica · 2732500 - Fabricação de material elétrico para instalações em circuito de consumo · 2732500 - - Fabricação de material elétrico para instalações em circuito de consumo · 2733300 - Fabricação de fios · 2740601 - Fabricação de lâmpadas · 2740602 - Fabricação de luminárias e outros equipamentos de iluminação · 2740602 - - Fabricação de luminárias e outros equipamentos de iluminação · 2751100 - Fabricação de fogões · 2759701 - Fabricação de aparelhos elétricos de uso pessoal · 2759799 - Fabricação de outros aparelhos eletrodomésticos não especificados anteriormente · 2790201 - Fabricação de eletrodos · 2790202 - Fabricação de equipamentos para sinalização e alarme · 2790299 - Fabricação de outros equipamentos e aparelhos elétricos não especificados anteriormente · 2811900 - Fabricação de motores e turbinas · 2812700 - Fabricação de equipamentos hidráulicos e pneumáticos · 2813500 - Fabricação de válvulas · 2814301 - Fabricação de compressores para uso industrial · 2814302 - Fabricação de compressores para uso não industrial · 2815101 - Fabricação de rolamentos para fins industriais · 2815102 - Fabricação de equipamentos de transmissão para fins industriais · 2821601 - - Fabricação de fornos industriais · 2821601 - Fabricação de fornos industriais · 2821602 - Fabricação de estufas e fornos elétricos para fins industriais · 2822401 - Fabricação de máquinas · 2822402 - Fabricação de máquinas · 2823200 - Fabricação de máquinas e aparelhos de refrigeração e ventilação para uso industrial e comercial · 2824101 - Fabricação de aparelhos e equipamentos de ar condicionado para uso industrial · 2824102 - Fabricação de aparelhos e equipamentos de ar condicionado para uso não industrial · 2825900 - Fabricação de máquinas e equipamentos para saneamento básico e ambiental · 2829101 - Fabricação de máquinas de escrever · 2829199 - Fabricação de outras máquinas e equipamentos de uso geral não especificados anteriormente · 2831300 - Fabricação de tratores agrícolas · 2832100 - Fabricação de equipamentos para irrigação agrícola · 2833000 - Fabricação de máquinas e equipamentos para a agricultura e pecuária · 2840200 - Fabricação de máquinas-ferramenta · 2851800 - Fabricação de máquinas e equipamentos para a prospecção e extração de petróleo · 2852600 - Fabricação de outras máquinas e equipamentos para uso na extração mineral · 2853400 - Fabricação de tratores · 2854200 - Fabricação de máquinas e equipamentos para terraplenagem · 2861500 - Fabricação de máquinas para a indústria metalúrgica · 2862300 - Fabricação de máquinas e equipamentos para as indústrias de alimentos · 2863100 - Fabricação de máquinas e equipamentos para a indústria têxtil · 2864000 - Fabricação de máquinas e equipamentos para as indústrias do vestuário · 2865800 - Fabricação de máquinas e equipamentos para as indústrias de celulose · 2866600 - Fabricação de máquinas e equipamentos para a indústria do plástico · 2869100 - Fabricação de máquinas e equipamentos para uso industrial específico não especificados anteriormente · 2910701 - Fabricação de automóveis · 2910702 - Fabricação de chassis com motor para automóveis · 2910703 - Fabricação de motores para automóveis · 2920401 - Fabricação de caminhões e ônibus · 2920402 - Fabricação de motores para caminhões e ônibus · 2930101 - Fabricação de cabines · 2930102 - Fabricação de carrocerias para ônibus · 2930103 - Fabricação de cabines · 2941700 - Fabricação de peças e acessórios para o sistema motor de veículos automotores · 2942500 - Fabricação de peças e acessórios para os sistemas de marcha e transmissão de veículos automotores · 2943300 - Fabricação de peças e acessórios para o sistema de freios de veículos automotores · 2944100 - Fabricação de peças e acessórios para o sistema de direção e suspensão de veículos automotores · 2945000 - Fabricação de material elétrico e eletrônico para veículos automotores · 2949201 - Fabricação de bancos e estofados para veículos automotores · 2949299 - Fabricação de outras peças e acessórios para veículos automotores não especificadas anteriormente · 2950600 - Recondicionamento e recuperação de motores para veículos automotores · 3011301 - Construção de embarcações de grande porte · 3011302 - Construção de embarcações para uso comercial e para usos especiais · 3012100 - Construção de embarcações para esporte e lazer · 3031800 - Fabricação de locomotivas · 3032600 - Fabricação de peças e acessórios para veículos ferroviários · 3032600 - - Fabricação de peças e acessórios para veículos ferroviários · 3041500 - Fabricação de aeronaves · 3042300 - Fabricação de turbinas · 3050400 - Fabricação de veículos militares de combate · 3091101 - Fabricação de motocicletas · 3091102 - Fabricação de peças e acessórios para motocicletas · 3092000 - - Fabricação de bicicletas e triciclos não-motorizados · 3092000 - Fabricação de bicicletas e triciclos não motorizados · 3099700 - Fabricação de equipamentos de transporte não especificados anteriormente · 3101200 - Fabricação de móveis com predominância de madeira · 3102100 - Fabricação de móveis com predominância de metal · 3103900 - Fabricação de móveis de outros materiais · 3104700 - Fabricação de colchões · 3211601 - Lapidação de gemas · 3211602 - Fabricação de artefatos de joalheria e ourivesaria · 3211603 - Cunhagem de moedas e medalhas · 3212400 - Fabricação de bijuterias e artefatos semelhantes · 3220500 - Fabricação de instrumentos musicais · 3230200 - Fabricação de artefatos para pesca e esporte · 3240001 - Fabricação de jogos eletrônicos · 3240002 - Fabricação de mesas de bilhar · 3240003 - Fabricação de mesas de bilhar · 3240099 - Fabricação de outros brinquedos e jogos recreativos não especificados anteriormente · 3250701 - - Fabricação de instrumentos não-eletrônicos e utensílios para uso médico · 3250701 - Fabricação de instrumentos não eletrônicos e utensílios para uso médico · 3250702 - Fabricação de mobiliário para uso médico · 3250703 - Fabricação de aparelhos e utensílios para correção de defeitos físicos e aparelhos ortopédicos em geral sob encomenda · 3250704 - Fabricação de aparelhos e utensílios para correção de defeitos físicos e aparelhos ortopédicos em geral · 3250705 - Fabricação de materiais para medicina e odontologia · 3250706 - Serviços de prótese dentária · 3250707 - Fabricação de artigos ópticos · 3250709 - Serviço de laboratório óptico · 3291400 - Fabricação de escovas · 3292201 - Fabricação de roupas de proteção e segurança e resistentes a fogo · 3292202 - Fabricação de equipamentos e acessórios para segurança pessoal e profissional · 3299001 - Fabricação de guarda-chuvas e similares · 3299002 - Fabricação de canetas · 3299003 - Fabricação de letras · 3299004 - Fabricação de painéis e letreiros luminosos · 3299005 - Fabricação de aviamentos para costura · 3299006 - Fabricação de velas · 3299099 - Fabricação de produtos diversos não especificados anteriormente · 3299099 - - Fabricação de produtos diversos não especificados anteriormente · 3311200 - Manutenção e reparação de tanques · 3312102 - Manutenção e reparação de aparelhos e instrumentos de medida · 3312103 - Manutenção e reparação de aparelhos eletromédicos e eletroterapêuticos e equipamentos de irradiação · 3312104 - Manutenção e reparação de equipamentos e instrumentos ópticos · 3313901 - Manutenção e reparação de geradores · 3313902 - Manutenção e reparação de baterias e acumuladores elétricos · 3313999 - Manutenção e reparação de máquinas · 3314701 - Manutenção e reparação de máquinas motrizes não elétricas · 3314702 - Manutenção e reparação de equipamentos hidráulicos e pneumáticos · 3314703 - Manutenção e reparação de válvulas industriais · 3314704 - Manutenção e reparação de compressores · 3314705 - Manutenção e reparação de equipamentos de transmissão para fins industriais · 3314706 - Manutenção e reparação de máquinas · 3314707 - Manutenção e reparação de máquinas e aparelhos de refrigeração e ventilação para uso industrial e comercial · 3314708 - Manutenção e reparação de máquinas · 3314709 - Manutenção e reparação de máquinas de escrever · 3314710 - Manutenção e reparação de máquinas e equipamentos para uso geral não especificados anteriormente · 3314711 - Manutenção e reparação de máquinas e equipamentos para agricultura e pecuária · 3314712 - Manutenção e reparação de tratores agrícolas · 3314713 - Manutenção e reparação de máquinas-ferramenta · 3314714 - Manutenção e reparação de máquinas e equipamentos para a prospecção e extração de petróleo · 3314715 - Manutenção e reparação de máquinas e equipamentos para uso na extração mineral · 3314716 - Manutenção e reparação de tratores · 3314717 - Manutenção e reparação de máquinas e equipamentos de terraplenagem · 3314718 - Manutenção e reparação de máquinas para a indústria metalúrgica · 3314719 - Manutenção e reparação de máquinas e equipamentos para as indústrias de alimentos · 3314720 - Manutenção e reparação de máquinas e equipamentos para a indústria têxtil · 3314721 - Manutenção e reparação de máquinas e aparelhos para a indústria de celulose · 3314722 - Manutenção e reparação de máquinas e aparelhos para a indústria do plástico · 3314799 - Manutenção e reparação de outras máquinas e equipamentos para usos industriais não especificados anteriormente · 3315500 - Manutenção e reparação de veículos ferroviários · 3316301 - Manutenção e reparação de aeronaves · 3316302 - Manutenção de aeronaves na pista · 3317101 - - Manutenção e reparação de embarcações e estruturas flutuantes · 3319800 - Manutenção e reparação de equipamentos e produtos não especificados anteriormente · 3321000 - Instalação de máquinas e equipamentos industriais · 3321000 - - Instalação de máquinas e equipamentos industriais · 3329501 - Serviços de montagem de móveis de qualquer material · 3329599 - Instalação de outros equipamentos não especificados anteriormente · 3511501 - Geração de energia elétrica · 3511502 - Atividades de coordenação e controle da operação da geração e transmissão de energia elétrica · 3512300 - Transmissão de energia elétrica · 3513100 - Comércio atacadista de energia elétrica · 3514000 - Distribuição de energia elétrica · 3514000 - - Distribuição de energia elétrica · 3520401 - Produção de gás; processamento de gás natural · 3520402 - Distribuição de combustíveis gasosos por redes urbanas · 3530100 - Produção e distribuição de vapor · 3600601 - Captação · 3600602 - Distribuição de água por caminhões · 3600602 - - Distribuição de água por caminhões · 3701100 - Gestão de redes de esgoto · 3701100 - - Gestão de redes de esgoto · 3702900 - Atividades relacionadas a esgoto · 3811400 - - Coleta de resíduos não-perigosos · 3811400 - Coleta de resíduos não perigosos · 3812200 - Coleta de resíduos perigosos · 3821100 - - Tratamento e disposição de resíduos não-perigosos · 3821100 - Tratamento e disposição de resíduos não perigosos · 3822000 - Tratamento e disposição de resíduos perigosos · 3831901 - Recuperação de sucatas de alumínio · 3831999 - Recuperação de materiais metálicos · 3832700 - Recuperação de materiais plásticos · 3832700 - - Recuperação de materiais plásticos · 3839401 - Usinas de compostagem · 3839499 - Recuperação de materiais não especificados anteriormente · 3900500 - Descontaminação e outros serviços de gestão de resíduos · 4110700 - Incorporação de empreendimentos imobiliários · 4120400 - Construção de edifícios · 4211101 - Construção de rodovias e ferrovias · 4211102 - Pintura para sinalização em pistas rodoviárias e aeroportos · 4212000 - Construção de obras de arte especiais · 4213800 - Obras de urbanização - ruas · 4221901 - - Construção de barragens e represas para geração de energia elétrica · 4221901 - Construção de barragens e represas para geração de energia · elétrica" - 42 · 4221902 - Construção de estações e redes de distribuição de energia elétrica · 4221903 - Manutenção de redes de distribuição de energia elétrica · 4221904 - Construção de estações e redes de telecomunicações · 4221905 - Manutenção de estações e redes de telecomunicações · 4222701 - Construção de redes de abastecimento de água · 4222702 - Obras de irrigação · 4223500 - Construção de redes de transportes por dutos · 4291000 - Obras portuárias · 4292801 - Montagem de estruturas metálicas · 4292802 - Obras de montagem industrial · 4299501 - Construção de instalações esportivas e recreativas · 4299501 - - Construção de instalações esportivas e recreativas · 4299599 - Outras obras de engenharia civil não especificadas anteriormente · 4311801 - Demolição de edifícios e outras estruturas · 4311801 - - Demolição de edifícios e outras estruturas · 4311802 - Preparação de canteiro e limpeza de terreno · 4312600 - Perfurações e sondagens · 4313400 - Obras de terraplenagem · 4319300 - Serviços de preparação do terreno não especificados anteriormente · 4319300 - - Serviços de preparação do terreno não especificados anteriormente · 4321500 - Instalação e manutenção elétrica · 4322301 - Instalações hidráulicas · 4322302 - Instalação e manutenção de sistemas centrais de ar condicionado · 4322303 - Instalações de sistema de prevenção contra incêndio · 4329101 - Instalação de painéis publicitários · 4329102 - Instalação de equipamentos para orientação à navegação marítima · 4329103 - Instalação · 4329104 - Montagem e instalação de sistemas e equipamentos de iluminação e sinalização em vias públicas · 4329105 - Tratamentos térmicos · 4329199 - Outras obras de instalações em construções não especificadas anteriormente · 4330401 - Impermeabilização em obras de engenharia civil · 4330402 - Instalação de portas · 4330403 - Obras de acabamento em gesso e estuque · 4330403 - - Obras de acabamento em gesso e estuque · 4330404 - Serviços de pintura de edifícios em geral · 4330405 - Aplicação de revestimentos e de resinas em interiores e exteriores · 4330499 - Outras obras de acabamento da construção · 4391600 - Obras de fundações · 4399101 - Administração de obras · 4399102 - Montagem e desmontagem de andaimes e outras estruturas temporárias · 4399103 - Obras de alvenaria · 4399104 - Serviços de operação e fornecimento de equipamentos para transporte e elevação de cargas e pessoas para uso em obras · 4399105 - Perfuração e construção de poços de água · 4399199 - Serviços especializados para construção não especificados anteriormente · 4511101 - Comércio a varejo de automóveis · 4511102 - Comércio a varejo de automóveis · 4511103 - Comércio por atacado de automóveis · 4511104 - Comércio por atacado de caminhões novos e usados · 4511105 - Comércio por atacado de reboques e semireboques novos e usados · 4511106 - Comércio por atacado de ônibus e micro-ônibus novos e usados · 4512901 - Representantes comerciais e agentes do comércio de veículos automotores · 4512902 - Comércio sob consignação de veículos automotores · 4520001 - Serviços de manutenção e reparação mecânica de veículos automotores · 4520002 - Serviços de lanternagem ou funilaria e pintura de veículos automotores · 4520003 - Serviços de manutenção e reparação elétrica de veículos automotores · 4520004 - Serviços de alinhamento e balanceamento de veículos automotores · 4520005 - Serviços de lavagem · 4520006 - Serviços de borracharia para veículos automotores · 4520007 - Serviços de instalação · 4520008 - Serviços de capotaria · 4530701 - Comércio por atacado de peças e acessórios novos para veículos automotores · 4530702 - Comércio por atacado de pneumáticos e câmaras-de-ar · 4530703 - Comércio a varejo de peças e acessórios novos para veículos automotores · 4530704 - Comércio a varejo de peças e acessórios usados para veículos automotores · 4530705 - Comércio a varejo de pneumáticos e câmaras-de-ar · 4530706 - Representantes comerciais e agentes do comércio de peças e acessórios novos e usados para veículos automotores · 4541201 - Comércio por atacado de motocicletas e motonetas · 4541202 - Comércio por atacado de peças e acessórios para motocicletas e motonetas · 4541203 - Comércio a varejo de motocicletas e motonetas novas · 4541204 - Comércio a varejo de motocicletas e motonetas usadas · 4541205 - - Comércio a varejo de peças e acessórios para motocicletas e motonetas · 4541206 - Comércio a varejo de peças e acessórios novos para motocicletas e motonetas · 4541207 - Comércio a varejo de peças e acessórios usados para motocicletas e motonetas · 4542101 - Representantes comerciais e agentes do comércio de motocicletas e motonetas · 4542102 - Comércio sob consignação de motocicletas e motonetas · 4543900 - Manutenção e reparação de motocicletas e motonetas · 4543900 - - Manutenção e reparação de motocicletas e motonetas · 4611700 - Representantes comerciais e agentes do comércio de matérias-primas agrícolas e animais vivos · 4612500 - Representantes comerciais e agentes do comércio de combustíveis · 4613300 - Representantes comerciais e agentes do comércio de madeira · 4614100 - Representantes comerciais e agentes do comércio de máquinas · 4615000 - Representantes comerciais e agentes do comércio de eletrodomésticos · 4616800 - Representantes comerciais e agentes do comércio de têxteis · 4617600 - Representantes comerciais e agentes do comércio de produtos alimentícios · 4618401 - Representantes comerciais e agentes do comércio de medicamentos · 4618402 - Representantes comerciais e agentes do comércio de instrumentos e materiais odonto-médico-hospitalares · 4618403 - Representantes comerciais e agentes do comércio de jornais · 4618499 - Outros representantes comerciais e agentes do comércio especializado em produtos não especificados anteriormente · 4618499 - - Outros representantes comerciais e agentes do comércio especializado em produtos não especificados anteriormente · 4619200 - Representantes comerciais e agentes do comércio de mercadorias em geral não especializado · 4619200 - - Representantes comerciais e agentes do comércio de mercadorias em geral não especializado · 4621400 - Comércio atacadista de café em grão · 4622200 - Comércio atacadista de soja · 4623101 - Comércio atacadista de animais vivos · 4623102 - Comércio atacadista de couros · 4623103 - Comércio atacadista de algodão · 4623104 - Comércio atacadista de fumo em folha não beneficiado · 4623105 - Comércio atacadista de cacau · 4623106 - Comércio atacadista de sementes · 4623107 - Comércio atacadista de sisal · 4623108 - Comércio atacadista de matérias-primas agrícolas com atividade de fracionamento e acondicionamento associada · 4623109 - Comércio atacadista de alimentos para animais · 4623109 - - Comércio atacadista de alimentos para animais · 4623199 - Comércio atacadista de matérias-primas agrícolas não especificadas anteriormente · 4631100 - Comércio atacadista de leite e laticínios · 4632001 - Comércio atacadista de cereais e leguminosas beneficiados · 4632002 - Comércio atacadista de farinhas · 4632003 - Comércio atacadista de cereais e leguminosas beneficiados · 4633801 - Comércio atacadista de frutas · 4633802 - Comércio atacadista de aves vivas e ovos · 4633803 - Comércio atacadista de coelhos e outros pequenos animais vivos para alimentação · 4634601 - Comércio atacadista de carnes bovinas e suínas e derivados · 4634602 - Comércio atacadista de aves abatidas e derivados · 4634603 - Comércio atacadista de pescados e frutos do mar · 4634699 - Comércio atacadista de carnes e derivados de outros animais · 4635401 - Comércio atacadista de água mineral · 4635402 - Comércio atacadista de cerveja · 4635403 - Comércio atacadista de bebidas com atividade de fracionamento e acondicionamento associada · 4635499 - Comércio atacadista de bebidas não especificadas anteriormente · 4636201 - Comércio atacadista de fumo beneficiado · 4636202 - Comércio atacadista de cigarros · 4637101 - Comércio atacadista de café torrado · 4637102 - Comércio atacadista de açúcar · 4637103 - Comércio atacadista de óleos e gorduras · 4637104 - Comércio atacadista de pães · 4637105 - Comércio atacadista de massas alimentícias · 4637106 - Comércio atacadista de sorvetes · 4637107 - Comércio atacadista de chocolates · 4637199 - Comércio atacadista especializado em outros produtos alimentícios não especificados anteriormente · 4639701 - Comércio atacadista de produtos alimentícios em geral · 4639701 - - Comércio atacadista de produtos alimentícios em geral · 4639702 - Comércio atacadista de produtos alimentícios em geral · 4641901 - Comércio atacadista de tecidos · 4641902 - Comércio atacadista de artigos de cama · 4641903 - Comércio atacadista de artigos de armarinho · 4642701 - Comércio atacadista de artigos do vestuário e acessórios · 4642702 - Comércio atacadista de roupas e acessórios para uso profissional e de segurança do trabalho · 4642702 - - Comércio atacadista de roupas e acessórios para uso profissional e de segurança do trabalho · 4643501 - Comércio atacadista de calçados · 4643502 - Comércio atacadista de bolsas · 4644301 - Comércio atacadista de medicamentos e drogas de uso humano · 4644302 - Comércio atacadista de medicamentos e drogas de uso veterinário · 4645101 - Comércio atacadista de instrumentos e materiais para uso médico · 4645102 - Comércio atacadista de próteses e artigos de ortopedia · 4645103 - Comércio atacadista de produtos odontológicos · 4646001 - Comércio atacadista de cosméticos e produtos de perfumaria · 4646002 - Comércio atacadista de produtos de higiene pessoal · 4647801 - Comércio atacadista de artigos de escritório e de papelaria · 4647802 - Comércio atacadista de livros · 4649401 - Comércio atacadista de equipamentos elétricos de uso pessoal e doméstico · 4649402 - Comércio atacadista de aparelhos eletrônicos de uso pessoal e doméstico · 4649403 - Comércio atacadista de bicicletas · 4649404 - Comércio atacadista de móveis e artigos de colchoaria · 4649405 - Comércio atacadista de artigos de tapeçaria; persianas e cortinas · 4649406 - Comércio atacadista de lustres · 4649407 - Comércio atacadista de filmes · 4649408 - Comércio atacadista de produtos de higiene · 4649409 - Comércio atacadista de produtos de higiene · 4649410 - Comércio atacadista de jóias · 4649499 - Comércio atacadista de outros equipamentos e artigos de uso pessoal e doméstico não especificados anteriormente · 4649499 - - Comércio atacadista de outros equipamentos e artigos de uso pessoal e doméstico não especificados anteriormente · 4651601 - Comércio atacadista de equipamentos de informática · 4651602 - Comércio atacadista de suprimentos para informática · 4651602 - - Comércio atacadista de suprimentos para informática · 4652400 - Comércio atacadista de componentes eletrônicos e equipamentos de telefonia e comunicação · 4661300 - Comércio atacadista de máquinas · 4662100 - Comércio atacadista de máquinas · 4663000 - Comércio atacadista de máquinas e equipamentos para uso industrial; partes e peças · 4664800 - Comércio atacadista de máquinas · 4665600 - Comércio atacadista de máquinas e equipamentos para uso comercial; partes e peças · 4669901 - Comércio atacadista de bombas e compressores; partes e peças · 4669999 - Comércio atacadista de outras máquinas e equipamentos não especificados anteriormente; partes e peças · 4671100 - Comércio atacadista de madeira e produtos derivados · 4672900 - Comércio atacadista de ferragens e ferramentas · 4672900 - - Comércio atacadista de ferragens e ferramentas · 4673700 - Comércio atacadista de material elétrico · 4674500 - Comércio atacadista de cimento · 4679601 - Comércio atacadista de tintas · 4679602 - Comércio atacadista de mármores e granitos · 4679603 - Comércio atacadista de vidros · 4679604 - Comércio atacadista especializado de materiais de construção não especificados anteriormente · 4679699 - Comércio atacadista de materiais de construção em geral · 4679699 - - Comércio atacadista de materiais de construção em geral · 4681801 - Comércio atacadista de álcool carburante · 4681802 - Comércio atacadista de combustíveis realizado por transportador retalhista (TRR) · 4681803 - Comércio atacadista de combustíveis de origem vegetal · 4681804 - Comércio atacadista de combustíveis de origem mineral em bruto · 4681805 - Comércio atacadista de lubrificantes · 4682600 - Comércio atacadista de gás liquefeito de petróleo (GLP) · 4683400 - Comércio atacadista de defensivos agrícolas · 4684201 - Comércio atacadista de resinas e elastômeros · 4684202 - Comércio atacadista de solventes · 4684299 - Comércio atacadista de outros produtos químicos e petroquímicos não especificados anteriormente · 4685100 - Comércio atacadista de produtos siderúrgicos e metalúrgicos · 4686901 - Comércio atacadista de papel e papelão em bruto · 4686902 - Comércio atacadista de embalagens · 4687701 - Comércio atacadista de resíduos de papel e papelão · 4687702 - - Comércio atacadista de resíduos e sucatas não-metálicos · 4687702 - Comércio atacadista de resíduos e sucatas não metálicos · 4687703 - Comércio atacadista de resíduos e sucatas metálicos · 4689301 - Comércio atacadista de produtos da extração mineral · 4689302 - Comércio atacadista de fios e fibras beneficiados · 4689399 - Comércio atacadista especializado em outros produtos intermediários não especificados anteriormente · 4691500 - Comércio atacadista de mercadorias em geral · 4692300 - Comércio atacadista de mercadorias em geral · 4693100 - Comércio atacadista de mercadorias em geral · 4711301 - Comércio varejista de mercadorias em geral · 4711302 - Comércio varejista de mercadorias em geral · 4712100 - Comércio varejista de mercadorias em geral · 4713001 - Lojas de departamentos ou magazines · 4713002 - Lojas de variedades · 4713004 - Lojas de departamentos ou magazines · 4713005 - Lojas francas (Duty Free) de aeroportos · 4721102 - Padaria e confeitaria com predominância de revenda · 4721103 - Comércio varejista de laticínios e frios · 4721104 - Comércio varejista de doces · 4722901 - Comércio varejista de carnes - açougues · 4722902 - Peixaria · 4723700 - Comércio varejista de bebidas · 4724500 - Comércio varejista de hortifrutigranjeiros · 4729601 - Tabacaria · 4729602 - Comércio varejista de mercadorias em lojas de conveniência · 4729699 - Comércio varejista de produtos alimentícios em geral ou especializado em produtos alimentícios não especificados anteriormente · 4731800 - Comércio varejista de combustíveis para veículos automotores · 4732600 - Comércio varejista de lubrificantes · 4732600 - - Comércio varejista de lubrificantes · 4741500 - Comércio varejista de tintas e materiais para pintura · 4742300 - Comércio varejista de material elétrico · 4743100 - Comércio varejista de vidros · 4744001 - Comércio varejista de ferragens e ferramentas · 4744002 - Comércio varejista de madeira e artefatos · 4744003 - Comércio varejista de materiais hidráulicos · 4744004 - Comércio varejista de cal · 4744005 - Comércio varejista de materiais de construção não especificados anteriormente · 4744006 - Comércio varejista de pedras para revestimento · 4744099 - Comércio varejista de materiais de construção em geral · 4744099 - - Comércio varejista de materiais de construção em geral · 4751201 - Comércio varejista especializado de equipamentos e suprimentos de informática · 4751202 - Recarga de cartuchos para equipamentos de informática · 4752100 - Comércio varejista especializado de equipamentos de telefonia e comunicação · 4752100 - - Comércio varejista especializado de equipamentos de telefonia e comunicação · 4753900 - Comércio varejista especializado de eletrodomésticos e equipamentos de áudio e vídeo · 4754701 - Comércio varejista de móveis · 4754702 - Comércio varejista de artigos de colchoaria · 4754703 - Comércio varejista de artigos de iluminação · 4754703 - - Comércio varejista de artigos de iluminação · 4755501 - Comércio varejista de tecidos · 4755502 - Comercio varejista de artigos de armarinho · 4755503 - Comercio varejista de artigos de cama · 4756300 - Comércio varejista especializado de instrumentos musicais e acessórios · 4757100 - Comércio varejista especializado de peças e acessórios para aparelhos eletroeletrônicos para uso doméstico · 4759801 - Comércio varejista de artigos de tapeçaria · 4759899 - - Comércio varejista de outros artigos de uso pessoal e doméstico não especificados anteriormente · 4759899 - Comércio varejista de outros artigos de uso doméstico não especificados anteriormente · 4761001 - Comércio varejista de livros · 4761002 - Comércio varejista de jornais e revistas · 4761003 - Comércio varejista de artigos de papelaria · 4762800 - Comércio varejista de discos · 4763601 - Comércio varejista de brinquedos e artigos recreativos · 4763601 - - Comércio varejista de brinquedos e artigos recreativos · 4763602 - Comércio varejista de artigos esportivos · 4763603 - Comércio varejista de bicicletas e triciclos; peças e acessórios · 4763604 - Comércio varejista de artigos de caça · 4763605 - Comércio varejista de embarcações e outros veículos recreativos; peças e acessórios · 4771701 - Comércio varejista de produtos farmacêuticos · 4771702 - Comércio varejista de produtos farmacêuticos · 4771703 - Comércio varejista de produtos farmacêuticos homeopáticos · 4771704 - Comércio varejista de medicamentos veterinários · 4771704 - - Comércio varejista de medicamentos veterinários · 4772500 - Comércio varejista de cosméticos · 4773300 - Comércio varejista de artigos médicos e ortopédicos · 4774100 - Comércio varejista de artigos de óptica · 4781400 - Comércio varejista de artigos do vestuário e acessórios · 4782201 - Comércio varejista de calçados · 4782202 - Comércio varejista de artigos de viagem · 4783101 - Comércio varejista de artigos de joalheria · 4783102 - Comércio varejista de artigos de relojoaria · 4784900 - Comércio varejista de gás liqüefeito de petróleo (GLP) · 4785701 - Comércio varejista de antiguidades · 4785799 - Comércio varejista de outros artigos usados · 4789001 - Comércio varejista de suvenires · 4789002 - Comércio varejista de plantas e flores naturais · 4789003 - Comércio varejista de objetos de arte · 4789004 - Comércio varejista de animais vivos e de artigos e alimentos para animais de estimação · 4789005 - Comércio varejista de produtos saneantes domissanitários · 4789006 - Comércio varejista de fogos de artifício e artigos pirotécnicos · 4789007 - Comércio varejista de equipamentos para escritório · 4789008 - Comércio varejista de artigos fotográficos e para filmagem · 4789009 - Comércio varejista de armas e munições · 4789099 - Comércio varejista de outros produtos não especificados anteriormente · 4789099 - - Comércio varejista de outros produtos não especificados anteriormente · 4911600 - Transporte ferroviário de carga · 4912401 - Transporte ferroviário de passageiros intermunicipal e interestadual · 4912402 - Transporte ferroviário de passageiros municipal e em região metropolitana · 4912403 - Transporte metroviário · 4921301 - Transporte rodoviário coletivo de passageiros · 4921302 - Transporte rodoviário coletivo de passageiros · 4922101 - Transporte rodoviário coletivo de passageiros · 4922102 - Transporte rodoviário coletivo de passageiros · 4922103 - Transporte rodoviário coletivo de passageiros · 4923001 - Serviço de táxi · 4923002 - Serviço de transporte de passageiros - locação de automóveis com motorista · 4924800 - Transporte escolar · 4929901 - Transporte rodoviário coletivo de passageiros · 4929902 - Transporte rodoviário coletivo de passageiros · 4929903 - Organização de excursões em veículos rodoviários próprios · 4929904 - Organização de excursões em veículos rodoviários próprios · 4929999 - Outros transportes rodoviários de passageiros não especificados anteriormente · 4930201 - Transporte rodoviário de carga · 4930202 - Transporte rodoviário de carga · 4930203 - Transporte rodoviário de produtos perigosos · 4930204 - Transporte rodoviário de mudanças · 4940000 - Transporte dutoviário · 4950700 - Trens turísticos · 5011401 - Transporte marítimo de cabotagem - Carga · 5011402 - Transporte marítimo de cabotagem - Passageiros · 5012201 - Transporte marítimo de longo curso - Carga · 5012202 - Transporte marítimo de longo curso - Passageiros · 5021101 - Transporte por navegação interior de carga · 5021102 - Transporte por navegação interior de carga · 5022001 - Transporte por navegação interior de passageiros em linhas regulares · 5022002 - Transporte por navegação interior de passageiros em linhas regulares · 5030101 - Navegação de apoio marítimo · 5030102 - Navegação de apoio portuário · 5030103 - Serviço de rebocadores e empurradores · 5091201 - Transporte por navegação de travessia · 5091202 - Transporte por navegação de travessia · 5099801 - Transporte aquaviário para passeios turísticos · 5099899 - Outros transportes aquaviários não especificados anteriormente · 5111100 - Transporte aéreo de passageiros regular · 5112901 - Serviço de táxi aéreo e locação de aeronaves com tripulação · 5112999 - Outros serviços de transporte aéreo de passageiros não regular · 5120000 - Transporte aéreo de carga · 5130700 - Transporte espacial · 5211701 - Armazéns gerais - emissão de warrant · 5211702 - Guarda-móveis · 5211702 - - Guarda-móveis · 5211799 - Depósitos de mercadorias para terceiros · 5212500 - Carga e descarga · 5221400 - Concessionárias de rodovias · 5222200 - Terminais rodoviários e ferroviários · 5223100 - Estacionamento de veículos · 5229001 - Serviços de apoio ao transporte por táxi · 5229002 - Serviços de reboque de veículos · 5229099 - Outras atividades auxiliares dos transportes terrestres não especificadas anteriormente · 5231101 - - Administração da infra-estrutura portuária · 5231101 - Administração da infraestrutura portuária · 5231102 - Operações de terminais · 5231102 - Atividades do Operador Portuário · 5231103 - Gestão de terminais aquaviários · 5232000 - Atividades de agenciamento marítimo · 5239701 - Serviços de praticagem · 5239799 - Atividades auxiliares dos transportes aquaviários não especificadas anteriormente · 5240101 - Operação dos aeroportos e campos de aterrissagem · 5240199 - Atividades auxiliares dos transportes aéreos · 5250801 - Comissaria de despachos · 5250802 - Atividades de despachantes aduaneiros · 5250803 - Agenciamento de cargas · 5250804 - Organização logística do transporte de carga · 5250804 - - Organização logística do transporte de carga · 5250805 - Operador de transporte multimodal - OTM · 5310501 - Atividades do Correio Nacional · 5310502 - - Atividades de franqueadas do Correio Nacional · 5310502 - Atividades de franqueadas e permissionárias do Correio Nacional · 5320201 - Serviços de malote não realizados pelo Correio Nacional · 5320202 - Serviços de entrega rápida · 5510801 - Hotéis · 5510802 - Apart-hotéis · 5510803 - Motéis · 5590601 - Albergues · 5590602 - Campings · 5590603 - Pensões (alojamento) · 5590699 - Outros alojamentos não especificados anteriormente · 5611201 - Restaurantes e similares · 5611202 - Bares e outros estabelecimentos especializados em servir bebidas · 5611203 - Lanchonetes · 5611204 - Bares e outros estabelecimentos especializados em servir bebidas · 5611205 - Bares e outros estabelecimentos especializados em servir bebidas · 5612100 - Serviços ambulantes de alimentação · 5620101 - Fornecimento de alimentos preparados preponderantemente para empresas · 5620102 - Serviços de alimentação para eventos e recepções - bufê · 5620103 - Cantinas - serviços de alimentação privativos · 5620104 - Fornecimento de alimentos preparados preponderantemente para consumo domiciliar · 5811500 - Edição de livros · 5812301 - Edição de jornais diários · 5812302 - Edição de jornais não diários · 5813100 - Edição de revistas · 5813100 - - Edição de revistas · 5819100 - Edição de cadastros · 5821200 - Edição integrada à impressão de livros · 5822101 - Edição integrada à impressão de jornais diários · 5822102 - Edição integrada à impressão de jornais não diários · 5823900 - Edição integrada à impressão de revistas · 5829800 - Edição integrada à impressão de cadastros · 5911101 - Estúdios cinematográficos · 5911102 - Produção de filmes para publicidade · 5911102 - - Produção de filmes para publicidade · 5911199 - Atividades de produção cinematográfica · 5912001 - Serviços de dublagem · 5912002 - Serviços de mixagem sonora em produção audiovisual · 5912099 - Atividades de pós-produção cinematográfica · 5913800 - Distribuição cinematográfica · 5914600 - Atividades de exibição cinematográfica · 5920100 - Atividades de gravação de som e de edição de música · 600001 - - Extração de petróleo e gás natural · 6010100 - Atividades de rádio · 6021700 - Atividades de televisão aberta · 6022501 - Programadoras · 6022502 - Atividades relacionadas à televisão por assinatura · 6110801 - Serviços de telefonia fixa comutada - STFC · 6110802 - Serviços de redes de transporte de telecomunicações - SRTT · 6110803 - Serviços de comunicação multimídia - SCM · 6110899 - Serviços de telecomunicações por fio não especificados anteriormente · 6120501 - Telefonia móvel celular · 6120502 - Serviço móvel especializado - SME · 6120599 - Serviços de telecomunicações sem fio não especificados anteriormente · 6130200 - Telecomunicações por satélite · 6141800 - Operadoras de televisão por assinatura por cabo · 6142600 - Operadoras de televisão por assinatura por micro-ondas · 6143400 - Operadoras de televisão por assinatura por satélite · 6190601 - Provedores de acesso às redes de comunicações · 6190602 - Provedores de voz sobre protocolo Internet - VOIP · 6190699 - Outras atividades de telecomunicações não especificadas anteriormente · 6201501 - Desenvolvimento de programas de computador sob encomenda · 6201502 - Web desing · 6202300 - Desenvolvimento e licenciamento de programas de computador customizáveis · 6203100 - Desenvolvimento e licenciamento de programas de computador não-customizáveis · 6203100 - Desenvolvimento e licenciamento de programas de computador não customizáveis · 6204000 - Consultoria em tecnologia da informação · 6209100 - Suporte técnico · 6311900 - Tratamento de dados · 6319400 - Portais · 6391700 - Agências de notícias · 6399200 - Outras atividades de prestação de serviços de informação não especificadas anteriormente · 6410700 - Banco Central · 6421200 - Bancos comerciais · 6422100 - Bancos múltiplos · 6423900 - Caixas econômicas · 6424701 - Bancos cooperativos · 6424702 - Cooperativas centrais de crédito · 6424703 - Cooperativas de crédito mútuo · 6424704 - Cooperativas de crédito rural · 6431000 - Bancos múltiplos · 6432800 - Bancos de investimento · 6433600 - Bancos de desenvolvimento · 6434400 - Agências de fomento · 6435201 - Sociedades de crédito imobiliário · 6435202 - Associações de poupança e empréstimo · 6435203 - Companhias hipotecárias · 6436100 - Sociedades de crédito · 6437900 - Sociedades de crédito ao microempreendedor · 6438701 - Bancos de câmbio · 6438799 - Outras instituições de intermediação não monetária não especificadas anteriormente · 6440900 - Arrendamento mercantil · 6450600 - Sociedades de capitalização · 6461100 - Holdings de instituições financeiras · 6462000 - Holdings de instituições não-financeiras · 6462000 - Holdings de instituições não financeiras · 6463800 - Outras sociedades de participação · 6470101 - Fundos de investimento · 6470102 - Fundos de investimento previdenciários · 6470103 - Fundos de investimento imobiliários · 6491300 - Sociedades de fomento mercantil - factoring · 6492100 - Securitização de créditos · 6493000 - Administração de consórcios para aquisição de bens e direitos · 6499901 - Clubes de investimento · 6499902 - Sociedades de investimento · 6499903 - Fundo garantidor de crédito · 6499904 - Caixas de financiamento de corporações · 6499905 - Concessão de crédito pelas OSCIP · 6499999 - Outras atividades de serviços financeiros não especificadas anteriormente · 6511101 - Sociedade seguradora de seguros vida · 6511102 - Planos de auxílio-funeral · 6512000 - Seguros não-vida · 6512000 - Sociedade seguradora de seguros não vida · 6520100 - Sociedade seguradora de seguros-saúde · 6530800 - Resseguros · 6541300 - Previdência complementar fechada · 6542100 - Previdência complementar aberta · 6550200 - Planos de saúde · 6611801 - Bolsa de valores · 6611802 - Bolsa de mercadorias · 6611803 - Bolsa de mercadorias e futuros · 6611804 - Administração de mercados de balcão organizados · 6612601 - Corretoras de títulos e valores mobiliários · 6612602 - Distribuidoras de títulos e valores mobiliários · 6612603 - Corretoras de câmbio · 6612604 - Corretoras de contratos de mercadorias · 6612605 - Agentes de investimentos em aplicações financeiras · 6613400 - Administração de cartões de crédito · 6619301 - Serviços de liquidação e custódia · 6619302 - Correspondentes de instituições financeiras · 6619303 - Representações de bancos estrangeiros · 6619304 - Caixas eletrônicos · 6619305 - Operadoras de cartões de débito · 6619399 - Outras atividades auxiliares dos serviços financeiros não especificadas anteriormente · 6621501 - Peritos e avaliadores de seguros · 6621502 - Auditoria e consultoria atuarial · 6622300 - Corretores e agentes de seguros · 6629100 - Atividades auxiliares dos seguros · 6630400 - Atividades de administração de fundos por contrato ou comissão · 6810201 - Compra e venda de imóveis próprios · 6810202 - Aluguel de imóveis próprios · 6810203 - Loteamento de imóveis próprios · 6821801 - Corretagem na compra e venda e avaliação de imóveis · 6821802 - Corretagem no aluguel de imóveis · 6822600 - Gestão e administração da propriedade imobiliária · 6911701 - Serviços advocatícios · 6911702 - Atividades auxiliares da justiça · 6911703 - Agente de propriedade industrial · 6912500 - Cartórios · 6920601 - Atividades de contabilidade · 6920602 - Atividades de consultoria e auditoria contábil e tributária · 7020400 - Atividades de consultoria em gestão empresarial · 7111100 - Serviços de arquitetura · 7112000 - Serviços de engenharia · 7119701 - Serviços de cartografia · 7119702 - Atividades de estudos geológicos · 7119703 - Serviços de desenho técnico relacionados à arquitetura e engenharia · 7119704 - Serviços de perícia técnica relacionados à segurança do trabalho · 7119799 - Atividades técnicas relacionadas à engenharia e arquitetura não especificadas anteriormente · 7119799 - - Atividades técnicas relacionadas à engenharia e arquitetura não especificadas anteriormente · 7120100 - Testes e análises técnicas · 7210000 - Pesquisa e desenvolvimento experimental em ciências físicas e naturais · 7220700 - Pesquisa e desenvolvimento experimental em ciências sociais e humanas · 729404 - - Extração de minérios de cobre · 7311400 - Agências de publicidade · 7312200 - Agenciamento de espaços para publicidade · 7319001 - Criação de estandes para feiras e exposições · 7319002 - Promoção de vendas · 7319003 - Marketing direto · 7319004 - Consultoria em publicidade · 7319099 - Outras atividades de publicidade não especificadas anteriormente · 7319099 - - Outras atividades de publicidade não especificadas anteriormente · 7320300 - Pesquisas de mercado e de opinião pública · 7320300 - - Pesquisas de mercado e de opinião pública · 7410202 - Design de interiores · 7410203 - - Design de produto · 7410203 - Desing de produto · 7410299 - Atividades de desing não especificadas anteriormente · 7420001 - Atividades de produção de fotografias · 7420002 - Atividades de produção de fotografias aéreas e submarinas · 7420003 - Laboratórios fotográficos · 7420004 - Filmagem de festas e eventos · 7420005 - Serviços de microfilmagem · 7490101 - Serviços de tradução · 7490102 - Escafandria e mergulho · 7490103 - Serviços de agronomia e de consultoria às atividades agrícolas e pecuárias · 7490104 - Atividades de intermediação e agenciamento de serviços e negócios em geral · 7490105 - Agenciamento de profissionais para atividades esportivas · 7490199 - Outras atividades profissionais · 7500100 - Atividades veterinárias · 7711000 - Locação de automóveis sem condutor · 7719501 - Locação de embarcações sem tripulação · recreativos" - 77 · 7719502 - Locação de aeronaves sem tripulação · 7719599 - Locação de outros meios de transporte não especificados anteriormente · 7721700 - Aluguel de equipamentos recreativos e esportivos · 7722500 - Aluguel de fitas de vídeo · 7723300 - Aluguel de objetos do vestuário · 7729201 - Aluguel de aparelhos de jogos eletrônicos · 7729202 - Aluguel de móveis · 7729203 - Aluguel de material médico · 7729299 - Aluguel de outros objetos pessoais e domésticos não especificados anteriormente · 7731400 - Aluguel de máquinas e equipamentos agrícolas sem operador · 7732201 - Aluguel de máquinas e equipamentos para construção sem operador · 7732202 - Aluguel de andaimes · 7733100 - Aluguel de máquinas e equipamentos para escritório · 7733100 - - Aluguel de máquinas e equipamentos para escritórios · 7739001 - Aluguel de máquinas e equipamentos para extração de minérios e petróleo · 7739002 - Aluguel de equipamentos científicos · 7739003 - Aluguel de palcos · 7739099 - Aluguel de outras máquinas e equipamentos comerciais e industriais não especificados anteriormente · 7740300 - - Gestão de ativos intangíveis não-financeiros · 7740300 - Gestão de ativos intangíveis não financeiros · 7810800 - Seleção e agenciamento de mão-de-obra · 7810800 - Seleção e agenciamento de mão de obra · 7820500 - - Locação de mão-de-obra temporária · 7820500 - Locação de mão de obra temporária · 7830200 - Fornecimento e gestão de recursos humanos para terceiros · 7911200 - Agências de viagens · 7912100 - Operadores turísticos · 7990200 - Serviços de reservas e outros serviços de turismo não especificados anteriormente · 8011101 - Atividades de vigilância e segurança privada · 8011102 - Serviços de adestramento de cães de guarda · 8012900 - Atividades de transporte de valores · 8020001 - Atividades de monitoramento de sistemas de segurança eletrônico · 8020001 - - Atividades de monitoramento de sistemas de segurança eletrônico · 8020002 - Outras atividades de serviços de segurança · 8030700 - Atividades de investigação particular · 8111700 - Serviços combinados para apoio a edifícios · 8112500 - Condomínios prediais · 8121400 - Limpeza em prédios e em domicílios · 8122200 - Imunização e controle de pragas urbanas · 8129000 - Atividades de limpeza não especificadas anteriormente · 8130300 - Atividades paisagísticas · 8211300 - Serviços combinados de escritório e apoio administrativo · 8219901 - Fotocópias · 8219999 - Preparação de documentos e serviços especializados de apoio administrativo não especificados anteriormente · 8220200 - Atividades de teleatendimento · 8230001 - Serviços de organização de feiras · 8230002 - Casas de festas e eventos · 8291100 - - Atividades de cobranças e informações cadastrais · 8291100 - Atividades de cobrança e informações cadastrais · 8292000 - Envasamento e empacotamento sob contrato · 8299701 - Medição de consumo de energia elétrica · 8299702 - Emissão de vales-alimentação · 8299703 - Serviços de gravação de carimbos · 8299704 - Leiloeiros independentes · 8299705 - Serviços de levantamento de fundos sob contrato · 8299706 - Casas lotéricas · 8299707 - Salas de acesso à Internet · 8299799 - Outras atividades de serviços prestados principalmente às empresas não especificadas anteriormente · 8299799 - - Outras atividades de serviços prestados principalmente às empresas não especificadas anteriormente · 8411600 - Administração pública em geral · 8412400 - Regulação das atividades de saúde · 8413200 - Regulação das atividades econômicas · 8421300 - Relações exteriores · 8422100 - Defesa · 8422100 - - Defesa · 8423000 - Justiça · 8424800 - Segurança e ordem pública · 8425600 - Defesa Civil · 8430200 - Seguridade social obrigatória · 8511200 - Educação infantil - creche · 8512100 - Educação infantil - pré-escola · 8513900 - Ensino fundamental · 8520100 - Ensino médio · 8531700 - Educação superior - graduação · 8532500 - Educação superior - graduação e pós-graduação · 8533300 - Educação superior - pós-graduação e extensão · 8541400 - Educação profissional de nível técnico · 8541400 - - Educação profissional de nível técnico · 8542200 - Educação profissional de nível tecnológico · 8550301 - Administração de caixas escolares · 8550302 - Atividades de apoio à educação · 8591100 - Ensino de esportes · 8592901 - Ensino de dança · 8592902 - Ensino de artes cênicas · 8592903 - Ensino de música · 8592999 - Ensino de arte e cultura não especificado anteriormente · 8593700 - Ensino de idiomas · 8599601 - Formação de condutores · 8599602 - Cursos de pilotagem · 8599603 - Treinamento em informática · 8599604 - Treinamento em desenvolvimento profissional e gerencial · 8599605 - Cursos preparatórios para concursos · 8599699 - Outras atividades de ensino não especificadas anteriormente · 8610101 - Atividades de atendimento hospitalar · 8610102 - Atividades de atendimento em pronto-socorro e unidades hospitalares para atendimento a urgências · 8621601 - UTI móvel · 8621602 - Serviços móveis de atendimento a urgências · 8622400 - Serviços de remoção de pacientes · 8630501 - Atividade médica ambulatorial com recursos para realização de procedimentos cirúrgicos · 8630502 - Atividade médica ambulatorial com recursos para realização de exames complementares · 8630503 - Atividade médica ambulatorial restrita a consultas · 8630504 - Atividade odontológica · 8630506 - Serviços de vacinação e imunização humana · 8630507 - Atividades de reprodução humana assistida · 8630599 - Atividades de atenção ambulatorial não especificadas anteriormente · 8640201 - Laboratórios de anatomia patológica e citológica · 8640202 - Laboratórios clínicos · 8640203 - Serviços de diálise e nefrologia · 8640204 - Serviços de tomografia · 8640205 - Serviços de diagnóstico por imagem com uso de radiação ionizante · 8640206 - Serviços de ressonância magnética · 8640207 - Serviços de diagnóstico por imagem sem uso de radiação ionizante · 8640208 - Serviços de diagnóstico por registro gráfico - ECG · 8640209 - Serviços de diagnóstico por métodos ópticos - endoscopia e outros exames análogos · 8640210 - Serviços de quimioterapia · 8640211 - Serviços de radioterapia · 8640212 - Serviços de hemoterapia · 8640213 - Serviços de litotripsia · 8640214 - Serviços de bancos de células e tecidos humanos · 8640299 - Atividades de serviços de complementação diagnóstica e terapêutica não especificadas anteriormente · 8650001 - Atividades de enfermagem · 8650002 - Atividades de profissionais da nutrição · 8650003 - Atividades de psicologia e psicanálise · 8650004 - Atividades de fisioterapia · 8650005 - Atividades de terapia ocupacional · 8650006 - Atividades de fonoaudiologia · 8650007 - Atividades de terapia de nutrição enteral e parenteral · 8650099 - Atividades de profissionais da área de saúde não especificadas anteriormente · 8660700 - Atividades de apoio à gestão de saúde · 8690901 - Atividades de práticas integrativas e complementares em saúde humana · 8690902 - Atividades de bancos de leite humano · 8690903 - Atividades de acupuntura · 8690904 - Atividades de podologia · 8690999 - Outras atividades de atenção à saúde humana não especificadas anteriormente · 8711501 - Clínicas e residências geriátricas · 8711502 - Instituições de longa permanência para idosos · 8711503 - Atividades de assistência a deficientes físicos · 8711504 - Centros de apoio a pacientes com câncer e com AIDS · 8711505 - Condomínios residenciais para idosos · 8712300 - Atividades de fornecimento de infra-estrutura de apoio e assistência a paciente no domicílio · 8712300 - Atividades de fornecimento de infraestrutura de apoio e assistência a paciente no domicílio · 8720401 - Atividades de centros de assistência psicossocial · 8720499 - Atividades de assistência psicossocial e à saúde a portadores de distúrbios psíquicos · 8730101 - Orfanatos · 8730102 - Albergues assistenciais · 8730199 - Atividades de assistência social prestadas em residências coletivas e particulares não especificadas anteriormente · 8730199 - - Atividades de assistência social prestadas em residências coletivas e particulares não especificadas anteriormente · 8800600 - Serviços de assistência social sem alojamento · 8800600 - - Serviços de assistência social sem alojamento · 9001901 - Produção teatral · 9001902 - Produção musical · 9001903 - Produção de espetáculos de dança · 9001904 - Produção de espetáculos circenses · 9001905 - Produção de espetáculos de rodeios · 9001906 - Atividades de sonorização e de iluminação · 9001999 - - Artes cênicas · 9001999 - Artes cênicas · 9002701 - - Atividades de artistas plásticos · 9002701 - Atividades de artistas plásticos · escritores" - 90 · 9002702 - Restauração de obras de arte · 9003500 - Gestão de espaços para artes cênicas · 9101500 - Atividades de bibliotecas e arquivos · 9102301 - Atividades de museus e de exploração de lugares e prédios históricos e atrações similares · 9102302 - Restauração e conservação de lugares e prédios históricos · 9103100 - Atividades de jardins botânicos · 9200301 - Casas de bingo · 9200302 - Exploração de apostas em corridas de cavalos · 9200399 - Exploração de jogos de azar e apostas não especificados anteriormente · 9311500 - Gestão de instalações de esportes · 9312300 - Clubes sociais · 9313100 - Atividades de condicionamento físico · 9319101 - Produção e promoção de eventos esportivos · 9319199 - Outras atividades esportivas não especificadas anteriormente · 9321200 - Parques de diversão e parques temáticos · 9329801 - Discotecas · 9329802 - Exploração de boliches · 9329803 - Exploração de jogos de sinuca · 9329804 - Exploração de jogos eletrônicos recreativos · 9329899 - Outras atividades de recreação e lazer não especificadas anteriormente · 9411100 - Atividades de organizações associativas patronais e empresariais · 9412001 - Atividades de fiscalização profissional · 9412099 - Outras atividades associativas profissionais · 9420100 - Atividades de organizações sindicais · 9430800 - Atividades de associações de defesa de direitos sociais · 9491000 - Atividades de organizações religiosas ou filosóficas · 9492800 - Atividades de organizações políticas · 9493600 - Atividades de organizações associativas ligadas à cultura e à arte · 9493600 - - Atividades de organizações associativas ligadas à cultura e à arte · 9499500 - Atividades associativas não especificadas anteriormente · 9499500 - - Atividades associativas não especificadas anteriormente · 9511800 - Reparação e manutenção de computadores e de equipamentos periféricos · 9512600 - Reparação e manutenção de equipamentos de comunicação · 9521500 - Reparação e manutenção de equipamentos eletroeletrônicos de uso pessoal e doméstico · 9521500 - - Reparação e manutenção de equipamentos eletroeletrônicos de uso pessoal e doméstico · 9529101 - Reparação de calçados · 9529102 - Chaveiros · 9529103 - Reparação de relógios · 9529104 - - Reparação de bicicletas · 9529104 - Reparação de bicicletas · 9529105 - Reparação de artigos do mobiliário · 9529105 - - Reparação de artigos do mobiliário · 9529106 - Reparação de jóias · 9529199 - Reparação e manutenção de outros objetos e equipamentos pessoais e domésticos não especificados anteriormente · 9601701 - Lavanderias · 9601702 - Tinturarias · 9601702 - - Tinturarias · 9601703 - Toalheiros · 9602501 - Cabeleireiros · 9602502 - Atividades de estética e outros serviços de cuidados com a beleza · 9603301 - Gestão e manutenção de cemitérios · 9603302 - Serviços de cremação · 9603303 - Serviços de sepultamento · 9603304 - Serviços de funerárias · 9603305 - Serviços de somatoconservação · 9603399 - Atividades funerárias e serviços relacionados não especificados anteriormente · 9609202 - Agências matrimoniais · 9609204 - Exploração de máquinas de serviços pessoais acionadas por moeda · 9609205 - Atividades de sauna e banhos · 9609206 - Serviços de tatuagem e colocação de piercing · 9609207 - Alojamento de animais domésticos · 9609208 - Higiene e embelezamento de animais domésticos · 9609299 - Outras atividades de serviços pessoais não especificadas anteriormente · 9609299 - - Outras atividades de serviços pessoais não especificadas anteriormente · 9700500 - Serviços domésticos · 9900800 - - Organismos internacionais e outras instituições extraterritoriais · 990403 - - Atividades de apoio à extração de minerais não-metálicos |
| CNAE FILTRO (`UF_CRM_106_1759806844879`) | lista |  |  | 111301 - Cultivo de arroz · 111302 - Cultivo de milho · 111303 - Cultivo de trigo · 111399 - Cultivo de outros cereais não especificados anteriormente · 112101 - Cultivo de algodão herbáceo · 112102 - Cultivo de juta · 112199 - Cultivo de outras fibras de lavoura temporária não especificadas anteriormente · 113000 - Cultivo de cana-de-açúcar · 114800 - Cultivo de fumo · 115600 - Cultivo de soja · 116401 - Cultivo de amendoim · 116402 - Cultivo de girassol · 116403 - Cultivo de mamona · 116499 - Cultivo de outras oleaginosas de lavoura temporária não especificadas anteriormente · 119901 - Cultivo de abacaxi · 119902 - Cultivo de alho · 119903 - Cultivo de batata-inglesa · 119904 - Cultivo de cebola · 119905 - Cultivo de feijão · 119906 - Cultivo de mandioca · 119907 - Cultivo de melão · 119908 - Cultivo de melancia · 119909 - Cultivo de tomate rasteiro · 119999 - Cultivo de outras plantas de lavoura temporária não especificadas anteriormente · 121101 - Horticultura · 121102 - Cultivo de morango · 122900 - Cultivo de flores e plantas ornamentais · 122900 - - Cultivo de flores e plantas ornamentais · 131800 - Cultivo de laranja · 132600 - Cultivo de uva · 133401 - Cultivo de açaí · 133402 - Cultivo de banana · 133403 - Cultivo de caju · 133404 - Cultivo de cítricos · 133405 - Cultivo de coco-da-baía · 133406 - Cultivo de guaraná · 133407 - Cultivo de maçã · 133408 - Cultivo de mamão · 133409 - Cultivo de maracujá · 133410 - Cultivo de manga · 133411 - Cultivo de pêssego · 133499 - Cultivo de frutas de lavoura permanente não especificadas anteriormente · 134200 - Cultivo de café · 135100 - Cultivo de cacau · 139301 - Cultivo de chá-da-índia · 139302 - Cultivo de erva-mate · 139303 - Cultivo de pimenta-do-reino · 139304 - Cultivo de plantas para condimento · 139305 - Cultivo de dendê · 139306 - Cultivo de seringueira · 139399 - Cultivo de outras plantas de lavoura permanente não especificadas anteriormente · 141501 - Produção de sementes certificadas · 141502 - Produção de sementes certificadas de forrageiras para formação de pasto · 142300 - Produção de mudas e outras formas de propagação vegetal · 151201 - Criação de bovinos para corte · 151202 - Criação de bovinos para leite · 151203 - Criação de bovinos · 152101 - Criação de bufalinos · 152102 - Criação de equinos · 152103 - Criação de asininos e muares · 153901 - Criação de caprinos · 153902 - Criação de ovinos · 154700 - Criação de suínos · 155501 - Criação de frangos para corte · 155502 - Produção de pintos de um dia · 155503 - Criação de outros galináceos · 155504 - Criação de aves · 155505 - Produção de ovos · 159801 - Apicultura · 159802 - Criação de animais de estimação · 159803 - Criação de escargô · 159804 - Criação de bicho-da-seda · 159899 - Criação de outros animais não especificados anteriormente · 161001 - Serviço de pulverização e controle de pragas agrícolas · 161002 - Serviço de poda de árvores para lavouras · 161003 - Serviço de preparação de terreno · 161099 - Atividades de apoio à agricultura não especificadas anteriormente · 162801 - Serviço de inseminação artificial em animais · 162802 - Serviço de tosquiamento de ovinos · 162803 - Serviço de manejo de animais · 162899 - Atividades de apoio à pecuária não especificadas anteriormente · 163600 - Atividades de pós-colheita · 170900 - Caça e serviços relacionados · 111302 - Cultivo de milho - errado · 210101 - Cultivo de eucalipto · 210102 - Cultivo de acácia-negra · 210103 - Cultivo de pinus · 210104 - Cultivo de teca · 210105 - Cultivo de espécies madeireiras · 210106 - Cultivo de mudas em viveiros florestais · 210107 - Extração de madeira em florestas plantadas · 210108 - Produção de carvão vegetal - florestas plantadas · 210109 - Produção de casca de acácia-negra - florestas plantadas · 210199 - Produção de produtos não madeireiros não especificados anteriormente em florestas plantadas · 220901 - Extração de madeira em florestas nativas · 220902 - Produção de carvão vegetal - florestas nativas · 220903 - Coleta de castanha-do-pará em florestas nativas · 220904 - Coleta de látex em florestas nativas · 220905 - Coleta de palmito em florestas nativas · 220906 - Conservação de florestas nativas · 220999 - Coleta de produtos não madeireiros não especificados anteriormente em florestas nativas · 230600 - Atividades de apoio à produção florestal · 311601 - Pesca de peixes em água salgada · 311602 - Pesca de crustáceos e moluscos em água salgada · 311603 - Coleta de outros produtos marinhos · 311604 - Atividades de apoio à pesca em água salgada · 312401 - Pesca de peixes em água doce · 312402 - Pesca de crustáceos e moluscos em água doce · 312403 - Coleta de outros produtos aquáticos de água doce · 312404 - Atividades de apoio à pesca em água doce · 321301 - Criação de peixes em água salgada e salobra · 321302 - Criação de camarões em água salgada e salobra · 321303 - Criação de ostras e mexilhões em água salgada e salobra · 321304 - Criação de peixes ornamentais em água salgada e salobra · 321305 - Atividades de apoio à aquicultura em água salgada e salobra · 321399 - Cultivos e semicultivos da aquicultura em água salgada e salobra não especificados anteriormente · 322101 - Criação de peixes em água doce · 322102 - Criação de camarões em água doce · 322103 - Criação de ostras e mexilhões em água doce · 322104 - Criação de peixes ornamentais em água doce · 322105 - Ranicultura · 322106 - Criação de jacaré · 322107 - Atividades de apoio à aquicultura em água doce · 322199 - Cultivos e semicultivos da aquicultura em água doce não especificados anteriormente · 500301 - Extração de carvão mineral · 500302 - Beneficiamento de carvão mineral · 600001 - Extração de petróleo e gás natural · 600002 - Extração e beneficiamento de xisto · 600003 - Extração e beneficiamento de areias betuminosas · 710301 - Extração de minério de ferro · 710302 - Pelotização · 721901 - Extração de minério de alumínio · 721902 - Beneficiamento de minério de alumínio · 722701 - Extração de minério de estanho · 722702 - Beneficiamento de minério de estanho · 723501 - Extração de minério de manganês · 723502 - Beneficiamento de minério de manganês · 724301 - Extração de minério de metais preciosos · 724302 - Beneficiamento de minério de metais preciosos · 725100 - Extração de minerais radioativos · 729401 - Extração de minérios de nióbio e titânio · 729402 - Extração de minério de tungstênio · 729403 - Extração de minério de níquel · 729404 - Extração de minérios de cobre · 729405 - Beneficiamento de minérios de cobre · 810001 - Extração de ardósia e beneficiamento associado · 810002 - Extração de granito e beneficiamento associado · 810003 - Extração de mármore e beneficiamento associado · 810004 - Extração de calcário e dolomita e beneficiamento associado · 810005 - Extração de gesso e caulim · 810006 - Extração de areia · 810007 - Extração de argila e beneficiamento associado · 810008 - Extração de saibro e beneficiamento associado · 810009 - Extração de basalto e beneficiamento associado · 810010 - Beneficiamento de gesso e caulim associado à extração · 810099 - Extração e britamento de pedras e outros materiais para construção e beneficiamento associado · 891600 - Extração de minerais para fabricação de adubos · 892401 - Extração de sal marinho · 892402 - Extração de sal-gema · 892403 - Refino e outros tratamentos do sal · 893200 - Extração de gemas (pedras preciosas e semipreciosas) · 899101 - Extração de grafita · 899102 - Extração de quartzo · 899103 - Extração de amianto · 899199 - Extração de outros minerais não metálicos não especificados anteriormente · 910600 - Atividades de apoio à extração de petróleo e gás natural · 990401 - Atividades de apoio à extração de minério de ferro · 990402 - Atividades de apoio à extração de minerais metálicos não ferrosos · 990403 - Atividades de apoio à extração de minerais não metálicos · 1011201 - Frigorífico - abate de bovinos · 1011202 - Frigorífico - abate de equinos · 1011203 - Frigorífico - abate de ovinos e caprinos · 1011204 - Frigorífico - abate de bufalinos · 1011205 - Matadouro - abate de reses sob contrato · 1012101 - Abate de aves · 1012102 - Abate de pequenos animais · 1012103 - Frigorífico - abate de suínos · 1012104 - Matadouro - abate de suínos sob contrato · 1013901 - Fabricação de produtos de carne · 1013902 - Preparação de subprodutos do abate · 1020101 - Preservação de peixes · 1020102 - Fabricação de conservas de peixes · 1031700 - Fabricação de conservas de frutas · 1032501 - Fabricação de conservas de palmito · 1032599 - Fabricação de conservas de legumes e outros vegetais · 1033301 - Fabricação de sucos concentrados de frutas · 1033302 - Fabricação de sucos de frutas · 1041400 - Fabricação de óleos vegetais em bruto · 1042200 - Fabricação de óleos vegetais refinados · 1043100 - Fabricação de margarina e outras gorduras vegetais e de óleos não comestíveis de animais · 1051100 - Preparação do leite · 1052000 - Fabricação de laticínios · 1053800 - Fabricação de sorvetes e outros gelados comestíveis · 1061901 - Beneficiamento de arroz · 1061902 - Fabricação de produtos do arroz · 1062700 - Moagem de trigo e fabricação de derivados · 1063500 - Fabricação de farinha de mandioca e derivados · 1064300 - Fabricação de farinha de milho e derivados · 1065101 - Fabricação de amidos e féculas de vegetais · 1065102 - Fabricação de óleo de milho em bruto · 1065103 - Fabricação de óleo de milho refinado · 1066000 - Fabricação de alimentos para animais · 1069400 - Moagem e fabricação de produtos de origem vegetal não especificados anteriormente · 1071600 - Fabricação de açúcar em bruto · 1072401 - Fabricação de açúcar de cana refinado · 1072402 - Fabricação de açúcar de cereais (dextrose) e de beterraba · 1081301 - Beneficiamento de café · 1081302 - Torrefação e moagem de café · 1082100 - Fabricação de produtos à base de café · 1091101 - Fabricação de produtos de panificação industrial · 1091102 - Fabricação de produtos de padaria e confeitaria com predominância de produção própria · 1092900 - Fabricação de biscoitos e bolachas · 1093701 - Fabricação de produtos derivados do cacau e de chocolates · 1093702 - Fabricação de frutas cristalizadas · 1094500 - Fabricação de massas alimentícias · 1095300 - Fabricação de especiarias · 1096100 - Fabricação de alimentos e pratos prontos · 1096100 - - Fabricação de alimentos e pratos prontos · 1099601 - Fabricação de vinagres · 1099602 - - Fabricação de pós alimentícios · 1099602 - Fabricação de pós-alimentícios · 1099603 - Fabricação de fermentos e leveduras · 1099604 - Fabricação de gelo comum · 1099605 - Fabricação de produtos para infusão (chá · 1099606 - Fabricação de adoçantes naturais e artificiais · 1099607 - Fabricação de alimentos dietéticos e complementos alimentares · 1099699 - Fabricação de outros produtos alimentícios não especificados anteriormente · 1111901 - Fabricação de aguardente de cana-de-açúcar · 1111902 - Fabricação de outras aguardentes e bebidas destiladas · 1112700 - Fabricação de vinho · 1113501 - Fabricação de malte · 1113502 - Fabricação de cervejas e chopes · 1121600 - Fabricação de águas envasadas · 1122401 - Fabricação de refrigerantes · 1122402 - Fabricação de chá mate e outros chás prontos para consumo · 1122403 - Fabricação de refrescos · 1122404 - Fabricação de bebidas isotônicas · 1122499 - Fabricação de outras bebidas não alcoólicas não especificadas anteriormente · 1210700 - Processamento industrial do fumo · 1220401 - Fabricação de cigarros · 1220402 - Fabricação de cigarrilhas e charutos · 1220403 - Fabricação de filtros para cigarros · 1220499 - Fabricação de outros produtos do fumo · 1311100 - Preparação e fiação de fibras de algodão · 1312000 - Preparação e fiação de fibras têxteis naturais · 1313800 - Fiação de fibras artificiais e sintéticas · 1314600 - Fabricação de linhas para costurar e bordar · 1321900 - Tecelagem de fios de algodão · 1322700 - Tecelagem de fios de fibras têxteis naturais · 1323500 - Tecelagem de fios de fibras artificiais e sintéticas · 1330800 - Fabricação de tecidos de malha · 1340501 - Estamparia e texturização em fios · 1340502 - Alvejamento · 1340599 - Outros serviços de acabamento em fios · 1351100 - Fabricação de artefatos têxteis para uso doméstico · 1352900 - Fabricação de artefatos de tapeçaria · 1353700 - Fabricação de artefatos de cordoaria · 1354500 - Fabricação de tecidos especiais · 1359600 - Fabricação de outros produtos têxteis não especificados anteriormente · 1411801 - Confecção de roupas íntimas · 1411802 - Facção de roupas íntimas · 1411802 - - Facção de roupas íntimas · 1412601 - - Confecção de peças de vestuário · 1412601 - Confecção de peças do vestuário · 1412602 - Confecção · 1412603 - Facção de peças do vestuário · 1413401 - Confecção de roupas profissionais · 1413402 - Confecção · 1413403 - Facção de roupas profissionais · 1414200 - Fabricação de acessórios do vestuário · 1421500 - Fabricação de meias · 1422300 - Fabricação de artigos do vestuário · 1510600 - Curtimento e outras preparações de couro · 1510600 - - Curtimento e outras preparações de couro · 1521100 - Fabricação de artigos para viagem · 1529700 - Fabricação de artefatos de couro não especificados anteriormente · 1531901 - Fabricação de calçados de couro · 1531902 - Acabamento de calçados de couro sob contrato · 1532700 - Fabricação de tênis de qualquer material · 1533500 - Fabricação de calçados de material sintético · 1539400 - - Fabricação de calçados de materiais não especificados anteriormente · 1539400 - Fabricação de calçados de materiais não especificados · 1540800 - Fabricação de partes para calçados · 155501 - - Criação de frangos para corte · 1610201 - Serrarias com desdobramento de madeira · 1610202 - - Serrarias sem desdobramento de madeira · 1610203 - Serrarias com desdobramento de madeira em bruto · 1610204 - Serrarias sem desdobramento de madeira em bruto - Resseragem · 1610205 - Serviço de tratamento de madeira realizado sob contrato · 1621800 - Fabricação de madeira laminada e de chapas de madeira compensada · 1622601 - Fabricação de casas de madeira pré-fabricadas · 1622602 - Fabricação de esquadrias de madeira e de peças de madeira para instalações industriais e comerciais · 1622699 - Fabricação de outros artigos de carpintaria para construção · 1623400 - Fabricação de artefatos de tanoaria e de embalagens de madeira · 1629301 - Fabricação de artefatos diversos de madeira · 1629302 - Fabricação de artefatos diversos de cortiça · 1710900 - Fabricação de celulose e outras pastas para a fabricação de papel · 1721400 - Fabricação de papel · 1722200 - Fabricação de cartolina e papel-cartão · 1731100 - Fabricação de embalagens de papel · 1732000 - Fabricação de embalagens de cartolina e papel-cartão · 1733800 - Fabricação de chapas e de embalagens de papelão ondulado · 1741901 - Fabricação de formulários contínuos · 1741902 - - Fabricação de produtos de papel · 1741902 - Fabricação de produtos de papel · 1742701 - Fabricação de fraldas descartáveis · 1742702 - Fabricação de absorventes higiênicos · 1742799 - Fabricação de produtos de papel para uso doméstico e higiênico-sanitário não especificados anteriormente · 1749400 - Fabricação de produtos de pastas celulósicas · 1811301 - Impressão de jornais · 1811302 - Impressão de livros · 1812100 - Impressão de material de segurança · 1813001 - Impressão de material para uso publicitário · 1813001 - - Impressão de material para uso publicitário · 1813099 - Impressão de material para outros usos · 1821100 - Serviços de pré-impressão · 1822901 - Serviços de encadernação e plastificação · 1822999 - Serviços de acabamentos gráficos · 1830001 - Reprodução de som em qualquer suporte · 1830002 - Reprodução de vídeo em qualquer suporte · 1830003 - Reprodução de software em qualquer suporte · 1910100 - Coquerias · 1921700 - Fabricação de produtos do refino de petróleo · 1922501 - Formulação de combustíveis · 1922502 - Rerrefino de óleos lubrificantes · 1922599 - Fabricação de outros produtos derivados do petróleo · 1931400 - Fabricação de álcool · 1932200 - Fabricação de biocombustíveis · 2011800 - Fabricação de cloro e álcalis · 2012600 - Fabricação de intermediários para fertilizantes · 2013401 - Fabricação de adubos e fertilizantes organo-minerais · 2013402 - Fabricação de adubos e fertilizantes · 2014200 - Fabricação de gases industriais · 2019301 - Elaboração de combustíveis nucleares · 2019399 - Fabricação de outros produtos químicos inorgânicos não especificados anteriormente · 2021500 - Fabricação de produtos petroquímicos básicos · 2022300 - Fabricação de intermediários para plastificantes · 2029100 - Fabricação de produtos químicos orgânicos não especificados anteriormente · 2031200 - Fabricação de resinas termoplásticas · 2031200 - - Fabricação de resinas termoplásticas · 2032100 - Fabricação de resinas termofixas · 2033900 - Fabricação de elastômeros · 2040100 - Fabricação de fibras artificiais e sintéticas · 2051700 - Fabricação de defensivos agrícolas · 2052500 - Fabricação de desinfestantes domissanitários · 2061400 - Fabricação de sabões e detergentes sintéticos · 2062200 - Fabricação de produtos de limpeza e polimento · 2062200 - - Fabricação de produtos de limpeza e polimento · 2063100 - Fabricação de cosméticos · 2071100 - Fabricação de tintas · 2072000 - Fabricação de tintas de impressão · 2073800 - Fabricação de impermeabilizantes · 2091600 - Fabricação de adesivos e selantes · 2092401 - Fabricação de pólvoras · 2092402 - Fabricação de artigos pirotécnicos · 2092403 - Fabricação de fósforos de segurança · 2093200 - Fabricação de aditivos de uso industrial · 2094100 - Fabricação de catalisadores · 2099101 - Fabricação de chapas · 2099199 - Fabricação de outros produtos químicos não especificados anteriormente · 210107 - - Extração de madeira em florestas plantadas · 2110600 - Fabricação de produtos farmoquímicos · 2121101 - Fabricação de medicamentos alopáticos para uso humano · 2121102 - Fabricação de medicamentos homeopáticos para uso humano · 2121103 - Fabricação de medicamentos fitoterápicos para uso humano · 2122000 - Fabricação de medicamentos para uso veterinário · 2123800 - Fabricação de preparações farmacêuticas · 2211100 - Fabricação de pneumáticos e de câmaras-de-ar · 2212900 - Reforma de pneumáticos usados · 2219600 - - Fabricação de artefatos de borracha não especificados anteriormente · 2219600 - Fabricação de artefatos de borracha não especificados · 2221800 - Fabricação de laminados planos e tubulares de material plástico · 2222600 - Fabricação de embalagens de material plástico · 2223400 - Fabricação de tubos e acessórios de material plástico para uso na construção · 2229301 - Fabricação de artefatos de material plástico para uso pessoal e doméstico · 2229302 - Fabricação de artefatos de material plástico para usos industriais · 2229303 - Fabricação de artefatos de material plástico para uso na construção · 2229399 - Fabricação de artefatos de material plástico para outros usos não especificados anteriormente · 2311700 - Fabricação de vidro plano e de segurança · 2312500 - Fabricação de embalagens de vidro · 2319200 - Fabricação de artigos de vidro · 2320600 - Fabricação de cimento · 2330301 - Fabricação de estruturas pré-moldadas de concreto armado · 2330302 - Fabricação de artefatos de cimento para uso na construção · 2330303 - Fabricação de artefatos de fibrocimento para uso na construção · 2330304 - Fabricação de casas pré-moldadas de concreto · 2330305 - Preparação de massa de concreto e argamassa para construção · 2330399 - Fabricação de outros artefatos e produtos de concreto · 2341900 - Fabricação de produtos cerâmicos refratários · 2342701 - Fabricação de azulejos e pisos · 2342702 - Fabricação de artefatos de cerâmica e barro cozido para uso na construção · 2349401 - Fabricação de material sanitário de cerâmica · 2349499 - Fabricação de produtos cerâmicos não-refratários não especificados anteriormente · 2349499 - Fabricação de produtos cerâmicos não refratários não especificados anteriormente · 2391501 - Britamento de pedras · 2391502 - Aparelhamento de pedras para construção · 2391503 - Aparelhamento de placas e execução de trabalhos em mármore · 2392300 - Fabricação de cal e gesso · 2399101 - Decoração · 2399102 - Fabricação de abrasivos · 2399199 - - Fabricação de outros produtos de minerais não-metálicos não especificados anteriormente · 2399199 - Fabricação de outros produtos de minerais não metálicos não especificados anteriormente · 2411300 - Produção de ferro-gusa · 2412100 - Produção de ferroligas · 2421100 - Produção de semiacabados de aço · 2422901 - Produção de laminados planos de aço ao carbono · 2422902 - Produção de laminados planos de aços especiais · 2423701 - Produção de tubos de aço sem costura · 2423702 - Produção de laminados longos de aço · 2424501 - Produção de arames de aço · 2424502 - Produção de relaminados · 2431800 - Produção de tubos de aço com costura · 2439300 - Produção de outros tubos de ferro e aço · 2441501 - Produção de alumínio e suas ligas em formas primárias · 2441502 - Produção de laminados de alumínio · 2442300 - Metalurgia dos metais preciosos · 2443100 - Metalurgia do cobre · 2449101 - Produção de zinco em formas primárias · 2449102 - Produção de laminados de zinco · 2449103 - Fabricação de ânodos para galvanoplastia · 2449199 - - Metalurgia de outros metais não-ferrosos e suas ligas não especificados anteriormente · 2449199 - Metalurgia de outros metais não ferrosos e suas ligas não especificados anteriormente · 2451200 - Fundição de ferro e aço · 2452100 - - Fundição de metais não-ferrosos e suas ligas · 2452100 - Fundição de metais não ferrosos e suas ligas · 2511000 - Fabricação de estruturas metálicas · 2512800 - Fabricação de esquadrias de metal · 2513600 - Fabricação de obras de caldeiraria pesada · 2513600 - - Fabricação de obras de caldeiraria pesada · 2521700 - Fabricação de tanques · 2522500 - Fabricação de caldeiras geradoras de vapor · 2531401 - Produção de forjados de aço · 2531402 - Produção de forjados de metais não-ferrosos e suas ligas · 2531402 - Produção de forjados de metais não ferrosos e suas ligas · 2532201 - Produção de artefatos estampados de metal · 2532202 - Metalurgia do pó · 2539001 - - Serviços de usinagem · 2539001 - Serviços de usinagem · 2539002 - Serviços de tratamento e revestimento em metais · 2541100 - Fabricação de artigos de cutelaria · 2542000 - Fabricação de artigos de serralheria · 2543800 - Fabricação de ferramentas · 2550101 - Fabricação de equipamento bélico pesado · 2550102 - Fabricação de armas de fogo · 2591800 - Fabricação de embalagens metálicas · 2592601 - Fabricação de produtos de trefilados de metal padronizados · 2592602 - Fabricação de produtos de trefilados de metal · 2593400 - Fabricação de artigos de metal para uso doméstico e pessoal · 2599301 - Serviços de confecção de armações metálicas para a construção · 2599302 - Serviço de corte e dobra de metais · 2599399 - Fabricação de outros produtos de metal não especificados anteriormente · 2610800 - Fabricação de componentes eletrônicos · 2621300 - Fabricação de equipamentos de informática · 2622100 - Fabricação de periféricos para equipamentos de informática · 2631100 - Fabricação de equipamentos transmissores de comunicação · 2632900 - Fabricação de aparelhos telefônicos e de outros equipamentos de comunicação · 2640000 - Fabricação de aparelhos de recepção · 2651500 - Fabricação de aparelhos e equipamentos de medida · 2652300 - Fabricação de cronômetros e relógios · 2660400 - Fabricação de aparelhos eletromédicos e eletroterapêuticos e equipamentos de irradiação · 2670101 - Fabricação de equipamentos e instrumentos ópticos · 2670102 - Fabricação de aparelhos fotográficos e cinematográficos · 2680900 - Fabricação de mídias virgens · 2710401 - Fabricação de geradores de corrente contínua e alternada · 2710402 - Fabricação de transformadores · 2710403 - Fabricação de motores elétricos · 2721000 - Fabricação de pilhas · 2722801 - Fabricação de baterias e acumuladores para veículos automotores · 2722802 - Recondicionamento de baterias e acumuladores para veículos automotores · 2731700 - Fabricação de aparelhos e equipamentos para distribuição e controle de energia elétrica · 2732500 - Fabricação de material elétrico para instalações em circuito de consumo · 2732500 - - Fabricação de material elétrico para instalações em circuito de consumo · 2733300 - Fabricação de fios · 2740601 - Fabricação de lâmpadas · 2740602 - Fabricação de luminárias e outros equipamentos de iluminação · 2740602 - - Fabricação de luminárias e outros equipamentos de iluminação · 2751100 - Fabricação de fogões · 2759701 - Fabricação de aparelhos elétricos de uso pessoal · 2759799 - Fabricação de outros aparelhos eletrodomésticos não especificados anteriormente · 2790201 - Fabricação de eletrodos · 2790202 - Fabricação de equipamentos para sinalização e alarme · 2790299 - Fabricação de outros equipamentos e aparelhos elétricos não especificados anteriormente · 2811900 - Fabricação de motores e turbinas · 2812700 - Fabricação de equipamentos hidráulicos e pneumáticos · 2813500 - Fabricação de válvulas · 2814301 - Fabricação de compressores para uso industrial · 2814302 - Fabricação de compressores para uso não industrial · 2815101 - Fabricação de rolamentos para fins industriais · 2815102 - Fabricação de equipamentos de transmissão para fins industriais · 2821601 - - Fabricação de fornos industriais · 2821601 - Fabricação de fornos industriais · 2821602 - Fabricação de estufas e fornos elétricos para fins industriais · 2822401 - Fabricação de máquinas · 2822402 - Fabricação de máquinas · 2823200 - Fabricação de máquinas e aparelhos de refrigeração e ventilação para uso industrial e comercial · 2824101 - Fabricação de aparelhos e equipamentos de ar condicionado para uso industrial · 2824102 - Fabricação de aparelhos e equipamentos de ar condicionado para uso não industrial · 2825900 - Fabricação de máquinas e equipamentos para saneamento básico e ambiental · 2829101 - Fabricação de máquinas de escrever · 2829199 - Fabricação de outras máquinas e equipamentos de uso geral não especificados anteriormente · 2831300 - Fabricação de tratores agrícolas · 2832100 - Fabricação de equipamentos para irrigação agrícola · 2833000 - Fabricação de máquinas e equipamentos para a agricultura e pecuária · 2840200 - Fabricação de máquinas-ferramenta · 2851800 - Fabricação de máquinas e equipamentos para a prospecção e extração de petróleo · 2852600 - Fabricação de outras máquinas e equipamentos para uso na extração mineral · 2853400 - Fabricação de tratores · 2854200 - Fabricação de máquinas e equipamentos para terraplenagem · 2861500 - Fabricação de máquinas para a indústria metalúrgica · 2862300 - Fabricação de máquinas e equipamentos para as indústrias de alimentos · 2863100 - Fabricação de máquinas e equipamentos para a indústria têxtil · 2864000 - Fabricação de máquinas e equipamentos para as indústrias do vestuário · 2865800 - Fabricação de máquinas e equipamentos para as indústrias de celulose · 2866600 - Fabricação de máquinas e equipamentos para a indústria do plástico · 2869100 - Fabricação de máquinas e equipamentos para uso industrial específico não especificados anteriormente · 2910701 - Fabricação de automóveis · 2910702 - Fabricação de chassis com motor para automóveis · 2910703 - Fabricação de motores para automóveis · 2920401 - Fabricação de caminhões e ônibus · 2920402 - Fabricação de motores para caminhões e ônibus · 2930101 - Fabricação de cabines · 2930102 - Fabricação de carrocerias para ônibus · 2930103 - Fabricação de cabines · 2941700 - Fabricação de peças e acessórios para o sistema motor de veículos automotores · 2942500 - Fabricação de peças e acessórios para os sistemas de marcha e transmissão de veículos automotores · 2943300 - Fabricação de peças e acessórios para o sistema de freios de veículos automotores · 2944100 - Fabricação de peças e acessórios para o sistema de direção e suspensão de veículos automotores · 2945000 - Fabricação de material elétrico e eletrônico para veículos automotores · 2949201 - Fabricação de bancos e estofados para veículos automotores · 2949299 - Fabricação de outras peças e acessórios para veículos automotores não especificadas anteriormente · 2950600 - Recondicionamento e recuperação de motores para veículos automotores · 3011301 - Construção de embarcações de grande porte · 3011302 - Construção de embarcações para uso comercial e para usos especiais · 3012100 - Construção de embarcações para esporte e lazer · 3031800 - Fabricação de locomotivas · 3032600 - Fabricação de peças e acessórios para veículos ferroviários · 3032600 - - Fabricação de peças e acessórios para veículos ferroviários · 3041500 - Fabricação de aeronaves · 3042300 - Fabricação de turbinas · 3050400 - Fabricação de veículos militares de combate · 3091101 - Fabricação de motocicletas · 3091102 - Fabricação de peças e acessórios para motocicletas · 3092000 - - Fabricação de bicicletas e triciclos não-motorizados · 3092000 - Fabricação de bicicletas e triciclos não motorizados · 3099700 - Fabricação de equipamentos de transporte não especificados anteriormente · 3101200 - Fabricação de móveis com predominância de madeira · 3102100 - Fabricação de móveis com predominância de metal · 3103900 - Fabricação de móveis de outros materiais · 3104700 - Fabricação de colchões · 3211601 - Lapidação de gemas · 3211602 - Fabricação de artefatos de joalheria e ourivesaria · 3211603 - Cunhagem de moedas e medalhas · 3212400 - Fabricação de bijuterias e artefatos semelhantes · 3220500 - Fabricação de instrumentos musicais · 3230200 - Fabricação de artefatos para pesca e esporte · 3240001 - Fabricação de jogos eletrônicos · 3240002 - Fabricação de mesas de bilhar · 3240003 - Fabricação de mesas de bilhar · 3240099 - Fabricação de outros brinquedos e jogos recreativos não especificados anteriormente · 3250701 - - Fabricação de instrumentos não-eletrônicos e utensílios para uso médico · 3250701 - Fabricação de instrumentos não eletrônicos e utensílios para uso médico · 3250702 - Fabricação de mobiliário para uso médico · 3250703 - Fabricação de aparelhos e utensílios para correção de defeitos físicos e aparelhos ortopédicos em geral sob encomenda · 3250704 - Fabricação de aparelhos e utensílios para correção de defeitos físicos e aparelhos ortopédicos em geral · 3250705 - Fabricação de materiais para medicina e odontologia · 3250706 - Serviços de prótese dentária · 3250707 - Fabricação de artigos ópticos · 3250709 - Serviço de laboratório óptico · 3291400 - Fabricação de escovas · 3292201 - Fabricação de roupas de proteção e segurança e resistentes a fogo · 3292202 - Fabricação de equipamentos e acessórios para segurança pessoal e profissional · 3299001 - Fabricação de guarda-chuvas e similares · 3299002 - Fabricação de canetas · 3299003 - Fabricação de letras · 3299004 - Fabricação de painéis e letreiros luminosos · 3299005 - Fabricação de aviamentos para costura · 3299006 - Fabricação de velas · 3299099 - Fabricação de produtos diversos não especificados anteriormente · 3299099 - - Fabricação de produtos diversos não especificados anteriormente · 3311200 - Manutenção e reparação de tanques · 3312102 - Manutenção e reparação de aparelhos e instrumentos de medida · 3312103 - Manutenção e reparação de aparelhos eletromédicos e eletroterapêuticos e equipamentos de irradiação · 3312104 - Manutenção e reparação de equipamentos e instrumentos ópticos · 3313901 - Manutenção e reparação de geradores · 3313902 - Manutenção e reparação de baterias e acumuladores elétricos · 3313999 - Manutenção e reparação de máquinas · 3314701 - Manutenção e reparação de máquinas motrizes não elétricas · 3314702 - Manutenção e reparação de equipamentos hidráulicos e pneumáticos · 3314703 - Manutenção e reparação de válvulas industriais · 3314704 - Manutenção e reparação de compressores · 3314705 - Manutenção e reparação de equipamentos de transmissão para fins industriais · 3314706 - Manutenção e reparação de máquinas · 3314707 - Manutenção e reparação de máquinas e aparelhos de refrigeração e ventilação para uso industrial e comercial · 3314708 - Manutenção e reparação de máquinas · 3314709 - Manutenção e reparação de máquinas de escrever · 3314710 - Manutenção e reparação de máquinas e equipamentos para uso geral não especificados anteriormente · 3314711 - Manutenção e reparação de máquinas e equipamentos para agricultura e pecuária · 3314712 - Manutenção e reparação de tratores agrícolas · 3314713 - Manutenção e reparação de máquinas-ferramenta · 3314714 - Manutenção e reparação de máquinas e equipamentos para a prospecção e extração de petróleo · 3314715 - Manutenção e reparação de máquinas e equipamentos para uso na extração mineral · 3314716 - Manutenção e reparação de tratores · 3314717 - Manutenção e reparação de máquinas e equipamentos de terraplenagem · 3314718 - Manutenção e reparação de máquinas para a indústria metalúrgica · 3314719 - Manutenção e reparação de máquinas e equipamentos para as indústrias de alimentos · 3314720 - Manutenção e reparação de máquinas e equipamentos para a indústria têxtil · 3314721 - Manutenção e reparação de máquinas e aparelhos para a indústria de celulose · 3314722 - Manutenção e reparação de máquinas e aparelhos para a indústria do plástico · 3314799 - Manutenção e reparação de outras máquinas e equipamentos para usos industriais não especificados anteriormente · 3315500 - Manutenção e reparação de veículos ferroviários · 3316301 - Manutenção e reparação de aeronaves · 3316302 - Manutenção de aeronaves na pista · 3317101 - - Manutenção e reparação de embarcações e estruturas flutuantes · 3319800 - Manutenção e reparação de equipamentos e produtos não especificados anteriormente · 3321000 - Instalação de máquinas e equipamentos industriais · 3321000 - - Instalação de máquinas e equipamentos industriais · 3329501 - Serviços de montagem de móveis de qualquer material · 3329599 - Instalação de outros equipamentos não especificados anteriormente · 3511501 - Geração de energia elétrica · 3511502 - Atividades de coordenação e controle da operação da geração e transmissão de energia elétrica · 3512300 - Transmissão de energia elétrica · 3513100 - Comércio atacadista de energia elétrica · 3514000 - Distribuição de energia elétrica · 3514000 - - Distribuição de energia elétrica · 3520401 - Produção de gás; processamento de gás natural · 3520402 - Distribuição de combustíveis gasosos por redes urbanas · 3530100 - Produção e distribuição de vapor · 3600601 - Captação · 3600602 - Distribuição de água por caminhões · 3600602 - - Distribuição de água por caminhões · 3701100 - Gestão de redes de esgoto · 3701100 - - Gestão de redes de esgoto · 3702900 - Atividades relacionadas a esgoto · 3811400 - - Coleta de resíduos não-perigosos · 3811400 - Coleta de resíduos não perigosos · 3812200 - Coleta de resíduos perigosos · 3821100 - - Tratamento e disposição de resíduos não-perigosos · 3821100 - Tratamento e disposição de resíduos não perigosos · 3822000 - Tratamento e disposição de resíduos perigosos · 3831901 - Recuperação de sucatas de alumínio · 3831999 - Recuperação de materiais metálicos · 3832700 - Recuperação de materiais plásticos · 3832700 - - Recuperação de materiais plásticos · 3839401 - Usinas de compostagem · 3839499 - Recuperação de materiais não especificados anteriormente · 3900500 - Descontaminação e outros serviços de gestão de resíduos · 4110700 - Incorporação de empreendimentos imobiliários · 4120400 - Construção de edifícios · 4211101 - Construção de rodovias e ferrovias · 4211102 - Pintura para sinalização em pistas rodoviárias e aeroportos · 4212000 - Construção de obras de arte especiais · 4213800 - Obras de urbanização - ruas · 4221901 - - Construção de barragens e represas para geração de energia elétrica · 4221901 - Construção de barragens e represas para geração de energia · 4221902 - Construção de estações e redes de distribuição de energia elétrica · 4221903 - Manutenção de redes de distribuição de energia elétrica · 4221904 - Construção de estações e redes de telecomunicações · 4221905 - Manutenção de estações e redes de telecomunicações · 4222701 - Construção de redes de abastecimento de água · 4222702 - Obras de irrigação · 4223500 - Construção de redes de transportes por dutos · 4291000 - Obras portuárias · 4292801 - Montagem de estruturas metálicas · 4292802 - Obras de montagem industrial · 4299501 - Construção de instalações esportivas e recreativas · 4299501 - - Construção de instalações esportivas e recreativas · 4299599 - Outras obras de engenharia civil não especificadas anteriormente · 4311801 - Demolição de edifícios e outras estruturas · 4311801 - - Demolição de edifícios e outras estruturas · 4311802 - Preparação de canteiro e limpeza de terreno · 4312600 - Perfurações e sondagens · 4313400 - Obras de terraplenagem · 4319300 - Serviços de preparação do terreno não especificados anteriormente · 4319300 - - Serviços de preparação do terreno não especificados anteriormente · 4321500 - Instalação e manutenção elétrica · 4322301 - Instalações hidráulicas · 4322302 - Instalação e manutenção de sistemas centrais de ar condicionado · 4322303 - Instalações de sistema de prevenção contra incêndio · 4329101 - Instalação de painéis publicitários · 4329102 - Instalação de equipamentos para orientação à navegação marítima · 4329103 - Instalação · 4329104 - Montagem e instalação de sistemas e equipamentos de iluminação e sinalização em vias públicas · 4329105 - Tratamentos térmicos · 4329199 - Outras obras de instalações em construções não especificadas anteriormente · 4330401 - Impermeabilização em obras de engenharia civil · 4330402 - Instalação de portas · 4330403 - Obras de acabamento em gesso e estuque · 4330403 - - Obras de acabamento em gesso e estuque · 4330404 - Serviços de pintura de edifícios em geral · 4330405 - Aplicação de revestimentos e de resinas em interiores e exteriores · 4330499 - Outras obras de acabamento da construção · 4391600 - Obras de fundações · 4399101 - Administração de obras · 4399102 - Montagem e desmontagem de andaimes e outras estruturas temporárias · 4399103 - Obras de alvenaria · 4399104 - Serviços de operação e fornecimento de equipamentos para transporte e elevação de cargas e pessoas para uso em obras · 4399105 - Perfuração e construção de poços de água · 4399199 - Serviços especializados para construção não especificados anteriormente · 4511101 - Comércio a varejo de automóveis · 4511102 - Comércio a varejo de automóveis · 4511103 - Comércio por atacado de automóveis · 4511104 - Comércio por atacado de caminhões novos e usados · 4511105 - Comércio por atacado de reboques e semireboques novos e usados · 4511106 - Comércio por atacado de ônibus e micro-ônibus novos e usados · 4512901 - Representantes comerciais e agentes do comércio de veículos automotores · 4512902 - Comércio sob consignação de veículos automotores · 4520001 - Serviços de manutenção e reparação mecânica de veículos automotores · 4520002 - Serviços de lanternagem ou funilaria e pintura de veículos automotores · 4520003 - Serviços de manutenção e reparação elétrica de veículos automotores · 4520004 - Serviços de alinhamento e balanceamento de veículos automotores · 4520005 - Serviços de lavagem · 4520006 - Serviços de borracharia para veículos automotores · 4520007 - Serviços de instalação · 4520008 - Serviços de capotaria · 4530701 - Comércio por atacado de peças e acessórios novos para veículos automotores · 4530702 - Comércio por atacado de pneumáticos e câmaras-de-ar · 4530703 - Comércio a varejo de peças e acessórios novos para veículos automotores · 4530704 - Comércio a varejo de peças e acessórios usados para veículos automotores · 4530705 - Comércio a varejo de pneumáticos e câmaras-de-ar · 4530706 - Representantes comerciais e agentes do comércio de peças e acessórios novos e usados para veículos automotores · 4541201 - Comércio por atacado de motocicletas e motonetas · 4541202 - Comércio por atacado de peças e acessórios para motocicletas e motonetas · 4541203 - Comércio a varejo de motocicletas e motonetas novas · 4541204 - Comércio a varejo de motocicletas e motonetas usadas · 4541205 - - Comércio a varejo de peças e acessórios para motocicletas e motonetas · 4541206 - Comércio a varejo de peças e acessórios novos para motocicletas e motonetas · 4541207 - Comércio a varejo de peças e acessórios usados para motocicletas e motonetas · 4542101 - Representantes comerciais e agentes do comércio de motocicletas e motonetas · 4542102 - Comércio sob consignação de motocicletas e motonetas · 4543900 - Manutenção e reparação de motocicletas e motonetas · 4543900 - - Manutenção e reparação de motocicletas e motonetas · 4611700 - Representantes comerciais e agentes do comércio de matérias-primas agrícolas e animais vivos · 4612500 - Representantes comerciais e agentes do comércio de combustíveis · 4613300 - Representantes comerciais e agentes do comércio de madeira · 4614100 - Representantes comerciais e agentes do comércio de máquinas · 4615000 - Representantes comerciais e agentes do comércio de eletrodomésticos · 4616800 - Representantes comerciais e agentes do comércio de têxteis · 4617600 - Representantes comerciais e agentes do comércio de produtos alimentícios · 4618401 - Representantes comerciais e agentes do comércio de medicamentos · 4618402 - Representantes comerciais e agentes do comércio de instrumentos e materiais odonto-médico-hospitalares · 4618403 - Representantes comerciais e agentes do comércio de jornais · 4618499 - Outros representantes comerciais e agentes do comércio especializado em produtos não especificados anteriormente · 4618499 - - Outros representantes comerciais e agentes do comércio especializado em produtos não especificados anteriormente · 4619200 - Representantes comerciais e agentes do comércio de mercadorias em geral não especializado · 4619200 - - Representantes comerciais e agentes do comércio de mercadorias em geral não especializado · 4621400 - Comércio atacadista de café em grão · 4622200 - Comércio atacadista de soja · 4623101 - Comércio atacadista de animais vivos · 4623102 - Comércio atacadista de couros · 4623103 - Comércio atacadista de algodão · 4623104 - Comércio atacadista de fumo em folha não beneficiado · 4623105 - Comércio atacadista de cacau · 4623106 - Comércio atacadista de sementes · 4623107 - Comércio atacadista de sisal · 4623108 - Comércio atacadista de matérias-primas agrícolas com atividade de fracionamento e acondicionamento associada · 4623109 - Comércio atacadista de alimentos para animais · 4623109 - - Comércio atacadista de alimentos para animais · 4623199 - Comércio atacadista de matérias-primas agrícolas não especificadas anteriormente · 4631100 - Comércio atacadista de leite e laticínios · 4632001 - Comércio atacadista de cereais e leguminosas beneficiados · 4632002 - Comércio atacadista de farinhas · 4632003 - Comércio atacadista de cereais e leguminosas beneficiados · 4633801 - Comércio atacadista de frutas · 4633802 - Comércio atacadista de aves vivas e ovos · 4633803 - Comércio atacadista de coelhos e outros pequenos animais vivos para alimentação · 4634601 - Comércio atacadista de carnes bovinas e suínas e derivados · 4634602 - Comércio atacadista de aves abatidas e derivados · 4634603 - Comércio atacadista de pescados e frutos do mar · 4634699 - Comércio atacadista de carnes e derivados de outros animais · 4635401 - Comércio atacadista de água mineral · 4635402 - Comércio atacadista de cerveja · 4635403 - Comércio atacadista de bebidas com atividade de fracionamento e acondicionamento associada · 4635499 - Comércio atacadista de bebidas não especificadas anteriormente · 4636201 - Comércio atacadista de fumo beneficiado · 4636202 - Comércio atacadista de cigarros · 4637101 - Comércio atacadista de café torrado · 4637102 - Comércio atacadista de açúcar · 4637103 - Comércio atacadista de óleos e gorduras · 4637104 - Comércio atacadista de pães · 4637105 - Comércio atacadista de massas alimentícias · 4637106 - Comércio atacadista de sorvetes · 4637107 - Comércio atacadista de chocolates · 4637199 - Comércio atacadista especializado em outros produtos alimentícios não especificados anteriormente · 4639701 - Comércio atacadista de produtos alimentícios em geral · 4639701 - - Comércio atacadista de produtos alimentícios em geral · 4639702 - Comércio atacadista de produtos alimentícios em geral · 4641901 - Comércio atacadista de tecidos · 4641902 - Comércio atacadista de artigos de cama · 4641903 - Comércio atacadista de artigos de armarinho · 4642701 - Comércio atacadista de artigos do vestuário e acessórios · 4642702 - Comércio atacadista de roupas e acessórios para uso profissional e de segurança do trabalho · 4642702 - - Comércio atacadista de roupas e acessórios para uso profissional e de segurança do trabalho · 4643501 - Comércio atacadista de calçados · 4643502 - Comércio atacadista de bolsas · 4644301 - Comércio atacadista de medicamentos e drogas de uso humano · 4644302 - Comércio atacadista de medicamentos e drogas de uso veterinário · 4645101 - Comércio atacadista de instrumentos e materiais para uso médico · 4645102 - Comércio atacadista de próteses e artigos de ortopedia · 4645103 - Comércio atacadista de produtos odontológicos · 4646001 - Comércio atacadista de cosméticos e produtos de perfumaria · 4646002 - Comércio atacadista de produtos de higiene pessoal · 4647801 - Comércio atacadista de artigos de escritório e de papelaria · 4647802 - Comércio atacadista de livros · 4649401 - Comércio atacadista de equipamentos elétricos de uso pessoal e doméstico · 4649402 - Comércio atacadista de aparelhos eletrônicos de uso pessoal e doméstico · 4649403 - Comércio atacadista de bicicletas · 4649404 - Comércio atacadista de móveis e artigos de colchoaria · 4649405 - Comércio atacadista de artigos de tapeçaria; persianas e cortinas · 4649406 - Comércio atacadista de lustres · 4649407 - Comércio atacadista de filmes · 4649408 - Comércio atacadista de produtos de higiene · 4649409 - Comércio atacadista de produtos de higiene · 4649410 - Comércio atacadista de jóias · 4649499 - Comércio atacadista de outros equipamentos e artigos de uso pessoal e doméstico não especificados anteriormente · 4649499 - - Comércio atacadista de outros equipamentos e artigos de uso pessoal e doméstico não especificados anteriormente · 4651601 - Comércio atacadista de equipamentos de informática · 4651602 - Comércio atacadista de suprimentos para informática · 4651602 - - Comércio atacadista de suprimentos para informática · 4652400 - Comércio atacadista de componentes eletrônicos e equipamentos de telefonia e comunicação · 4661300 - Comércio atacadista de máquinas · 4662100 - Comércio atacadista de máquinas · 4663000 - Comércio atacadista de máquinas e equipamentos para uso industrial; partes e peças · 4664800 - Comércio atacadista de máquinas · 4665600 - Comércio atacadista de máquinas e equipamentos para uso comercial; partes e peças · 4669901 - Comércio atacadista de bombas e compressores; partes e peças · 4669999 - Comércio atacadista de outras máquinas e equipamentos não especificados anteriormente; partes e peças · 4671100 - Comércio atacadista de madeira e produtos derivados · 4672900 - Comércio atacadista de ferragens e ferramentas · 4672900 - - Comércio atacadista de ferragens e ferramentas · 4673700 - Comércio atacadista de material elétrico · 4674500 - Comércio atacadista de cimento · 4679601 - Comércio atacadista de tintas · 4679602 - Comércio atacadista de mármores e granitos · 4679603 - Comércio atacadista de vidros · 4679604 - Comércio atacadista especializado de materiais de construção não especificados anteriormente · 4679699 - Comércio atacadista de materiais de construção em geral · 4679699 - - Comércio atacadista de materiais de construção em geral · 4681801 - Comércio atacadista de álcool carburante · 4681802 - Comércio atacadista de combustíveis realizado por transportador retalhista (TRR) · 4681803 - Comércio atacadista de combustíveis de origem vegetal · 4681804 - Comércio atacadista de combustíveis de origem mineral em bruto · 4681805 - Comércio atacadista de lubrificantes · 4682600 - Comércio atacadista de gás liquefeito de petróleo (GLP) · 4683400 - Comércio atacadista de defensivos agrícolas · 4684201 - Comércio atacadista de resinas e elastômeros · 4684202 - Comércio atacadista de solventes · 4684299 - Comércio atacadista de outros produtos químicos e petroquímicos não especificados anteriormente · 4685100 - Comércio atacadista de produtos siderúrgicos e metalúrgicos · 4686901 - Comércio atacadista de papel e papelão em bruto · 4686902 - Comércio atacadista de embalagens · 4687701 - Comércio atacadista de resíduos de papel e papelão · 4687702 - - Comércio atacadista de resíduos e sucatas não-metálicos · 4687702 - Comércio atacadista de resíduos e sucatas não metálicos · 4687703 - Comércio atacadista de resíduos e sucatas metálicos · 4689301 - Comércio atacadista de produtos da extração mineral · 4689302 - Comércio atacadista de fios e fibras beneficiados · 4689399 - Comércio atacadista especializado em outros produtos intermediários não especificados anteriormente · 4691500 - Comércio atacadista de mercadorias em geral · 4692300 - Comércio atacadista de mercadorias em geral · 4693100 - Comércio atacadista de mercadorias em geral · 4711301 - Comércio varejista de mercadorias em geral · 4711302 - Comércio varejista de mercadorias em geral · 4712100 - Comércio varejista de mercadorias em geral · 4713001 - Lojas de departamentos ou magazines · 4713002 - Lojas de variedades · 4713004 - Lojas de departamentos ou magazines · 4713005 - Lojas francas (Duty Free) de aeroportos · 4721102 - Padaria e confeitaria com predominância de revenda · 4721103 - Comércio varejista de laticínios e frios · 4721104 - Comércio varejista de doces · 4722901 - Comércio varejista de carnes - açougues · 4722902 - Peixaria · 4723700 - Comércio varejista de bebidas · 4724500 - Comércio varejista de hortifrutigranjeiros · 4729601 - Tabacaria · 4729602 - Comércio varejista de mercadorias em lojas de conveniência · 4729699 - Comércio varejista de produtos alimentícios em geral ou especializado em produtos alimentícios não especificados anteriormente · 4731800 - Comércio varejista de combustíveis para veículos automotores · 4732600 - Comércio varejista de lubrificantes · 4732600 - - Comércio varejista de lubrificantes · 4741500 - Comércio varejista de tintas e materiais para pintura · 4742300 - Comércio varejista de material elétrico · 4743100 - Comércio varejista de vidros · 4744001 - Comércio varejista de ferragens e ferramentas · 4744002 - Comércio varejista de madeira e artefatos · 4744003 - Comércio varejista de materiais hidráulicos · 4744004 - Comércio varejista de cal · 4744005 - Comércio varejista de materiais de construção não especificados anteriormente · 4744006 - Comércio varejista de pedras para revestimento · 4744099 - Comércio varejista de materiais de construção em geral · 4744099 - - Comércio varejista de materiais de construção em geral · 4751201 - Comércio varejista especializado de equipamentos e suprimentos de informática · 4751202 - Recarga de cartuchos para equipamentos de informática · 4752100 - Comércio varejista especializado de equipamentos de telefonia e comunicação · 4752100 - - Comércio varejista especializado de equipamentos de telefonia e comunicação · 4753900 - Comércio varejista especializado de eletrodomésticos e equipamentos de áudio e vídeo · 4754701 - Comércio varejista de móveis · 4754702 - Comércio varejista de artigos de colchoaria · 4754703 - Comércio varejista de artigos de iluminação · 4754703 - - Comércio varejista de artigos de iluminação · 4755501 - Comércio varejista de tecidos · 4755502 - Comercio varejista de artigos de armarinho · 4755503 - Comercio varejista de artigos de cama · 4756300 - Comércio varejista especializado de instrumentos musicais e acessórios · 4757100 - Comércio varejista especializado de peças e acessórios para aparelhos eletroeletrônicos para uso doméstico · 4759801 - Comércio varejista de artigos de tapeçaria · 4759899 - - Comércio varejista de outros artigos de uso pessoal e doméstico não especificados anteriormente · 4759899 - Comércio varejista de outros artigos de uso doméstico não especificados anteriormente · 4761001 - Comércio varejista de livros · 4761002 - Comércio varejista de jornais e revistas · 4761003 - Comércio varejista de artigos de papelaria · 4762800 - Comércio varejista de discos · 4763601 - Comércio varejista de brinquedos e artigos recreativos · 4763601 - - Comércio varejista de brinquedos e artigos recreativos · 4763602 - Comércio varejista de artigos esportivos · 4763603 - Comércio varejista de bicicletas e triciclos; peças e acessórios · 4763604 - Comércio varejista de artigos de caça · 4763605 - Comércio varejista de embarcações e outros veículos recreativos; peças e acessórios · 4771701 - Comércio varejista de produtos farmacêuticos · 4771702 - Comércio varejista de produtos farmacêuticos · 4771703 - Comércio varejista de produtos farmacêuticos homeopáticos · 4771704 - Comércio varejista de medicamentos veterinários · 4771704 - - Comércio varejista de medicamentos veterinários · 4772500 - Comércio varejista de cosméticos · 4773300 - Comércio varejista de artigos médicos e ortopédicos · 4774100 - Comércio varejista de artigos de óptica · 4781400 - Comércio varejista de artigos do vestuário e acessórios · 4782201 - Comércio varejista de calçados · 4782202 - Comércio varejista de artigos de viagem · 4783101 - Comércio varejista de artigos de joalheria · 4783102 - Comércio varejista de artigos de relojoaria · 4784900 - Comércio varejista de gás liqüefeito de petróleo (GLP) · 4785701 - Comércio varejista de antiguidades · 4785799 - Comércio varejista de outros artigos usados · 4789001 - Comércio varejista de suvenires · 4789002 - Comércio varejista de plantas e flores naturais · 4789003 - Comércio varejista de objetos de arte · 4789004 - Comércio varejista de animais vivos e de artigos e alimentos para animais de estimação · 4789005 - Comércio varejista de produtos saneantes domissanitários · 4789006 - Comércio varejista de fogos de artifício e artigos pirotécnicos · 4789007 - Comércio varejista de equipamentos para escritório · 4789008 - Comércio varejista de artigos fotográficos e para filmagem · 4789009 - Comércio varejista de armas e munições · 4789099 - Comércio varejista de outros produtos não especificados anteriormente · 4789099 - - Comércio varejista de outros produtos não especificados anteriormente · 4911600 - Transporte ferroviário de carga · 4912401 - Transporte ferroviário de passageiros intermunicipal e interestadual · 4912402 - Transporte ferroviário de passageiros municipal e em região metropolitana · 4912403 - Transporte metroviário · 4921301 - Transporte rodoviário coletivo de passageiros · 4921302 - Transporte rodoviário coletivo de passageiros · 4922101 - Transporte rodoviário coletivo de passageiros · 4922102 - Transporte rodoviário coletivo de passageiros · 4922103 - Transporte rodoviário coletivo de passageiros · 4923001 - Serviço de táxi · 4923002 - Serviço de transporte de passageiros - locação de automóveis com motorista · 4924800 - Transporte escolar · 4929901 - Transporte rodoviário coletivo de passageiros · 4929902 - Transporte rodoviário coletivo de passageiros · 4929903 - Organização de excursões em veículos rodoviários próprios · 4929904 - Organização de excursões em veículos rodoviários próprios · 4929999 - Outros transportes rodoviários de passageiros não especificados anteriormente · 4930201 - Transporte rodoviário de carga · 4930202 - Transporte rodoviário de carga · 4930203 - Transporte rodoviário de produtos perigosos · 4930204 - Transporte rodoviário de mudanças · 4940000 - Transporte dutoviário · 4950700 - Trens turísticos · 5011401 - Transporte marítimo de cabotagem - Carga · 5011402 - Transporte marítimo de cabotagem - Passageiros · 5012201 - Transporte marítimo de longo curso - Carga · 5012202 - Transporte marítimo de longo curso - Passageiros · 5021101 - Transporte por navegação interior de carga · 5021102 - Transporte por navegação interior de carga · 5022001 - Transporte por navegação interior de passageiros em linhas regulares · 5022002 - Transporte por navegação interior de passageiros em linhas regulares · 5030101 - Navegação de apoio marítimo · 5030102 - Navegação de apoio portuário · 5030103 - Serviço de rebocadores e empurradores · 5091201 - Transporte por navegação de travessia · 5091202 - Transporte por navegação de travessia · 5099801 - Transporte aquaviário para passeios turísticos · 5099899 - Outros transportes aquaviários não especificados anteriormente · 5111100 - Transporte aéreo de passageiros regular · 5112901 - Serviço de táxi aéreo e locação de aeronaves com tripulação · 5112999 - Outros serviços de transporte aéreo de passageiros não regular · 5120000 - Transporte aéreo de carga · 5130700 - Transporte espacial · 5211701 - Armazéns gerais - emissão de warrant · 5211702 - Guarda-móveis · 5211702 - - Guarda-móveis · 5211799 - Depósitos de mercadorias para terceiros · 5212500 - Carga e descarga · 5221400 - Concessionárias de rodovias · 5222200 - Terminais rodoviários e ferroviários · 5223100 - Estacionamento de veículos · 5229001 - Serviços de apoio ao transporte por táxi · 5229002 - Serviços de reboque de veículos · 5229099 - Outras atividades auxiliares dos transportes terrestres não especificadas anteriormente · 5231101 - - Administração da infra-estrutura portuária · 5231101 - Administração da infraestrutura portuária · 5231102 - Operações de terminais · 5231102 - Atividades do Operador Portuário · 5231103 - Gestão de terminais aquaviários · 5232000 - Atividades de agenciamento marítimo · 5239701 - Serviços de praticagem · 5239799 - Atividades auxiliares dos transportes aquaviários não especificadas anteriormente · 5240101 - Operação dos aeroportos e campos de aterrissagem · 5240199 - Atividades auxiliares dos transportes aéreos · 5250801 - Comissaria de despachos · 5250802 - Atividades de despachantes aduaneiros · 5250803 - Agenciamento de cargas · 5250804 - Organização logística do transporte de carga · 5250804 - - Organização logística do transporte de carga · 5250805 - Operador de transporte multimodal - OTM · 5310501 - Atividades do Correio Nacional · 5310502 - - Atividades de franqueadas do Correio Nacional · 5310502 - Atividades de franqueadas e permissionárias do Correio Nacional · 5320201 - Serviços de malote não realizados pelo Correio Nacional · 5320202 - Serviços de entrega rápida · 5510801 - Hotéis · 5510802 - Apart-hotéis · 5510803 - Motéis · 5590601 - Albergues · 5590602 - Campings · 5590603 - Pensões (alojamento) · 5590699 - Outros alojamentos não especificados anteriormente · 5611201 - Restaurantes e similares · 5611202 - Bares e outros estabelecimentos especializados em servir bebidas · 5611203 - Lanchonetes · 5611204 - Bares e outros estabelecimentos especializados em servir bebidas · 5611205 - Bares e outros estabelecimentos especializados em servir bebidas · 5612100 - Serviços ambulantes de alimentação · 5620101 - Fornecimento de alimentos preparados preponderantemente para empresas · 5620102 - Serviços de alimentação para eventos e recepções - bufê · 5620103 - Cantinas - serviços de alimentação privativos · 5620104 - Fornecimento de alimentos preparados preponderantemente para consumo domiciliar · 5811500 - Edição de livros · 5812301 - Edição de jornais diários · 5812302 - Edição de jornais não diários · 5813100 - Edição de revistas · 5813100 - - Edição de revistas · 5819100 - Edição de cadastros · 5821200 - Edição integrada à impressão de livros · 5822101 - Edição integrada à impressão de jornais diários · 5822102 - Edição integrada à impressão de jornais não diários · 5823900 - Edição integrada à impressão de revistas · 5829800 - Edição integrada à impressão de cadastros · 5911101 - Estúdios cinematográficos · 5911102 - Produção de filmes para publicidade · 5911102 - - Produção de filmes para publicidade · 5911199 - Atividades de produção cinematográfica · 5912001 - Serviços de dublagem · 5912002 - Serviços de mixagem sonora em produção audiovisual · 5912099 - Atividades de pós-produção cinematográfica · 5913800 - Distribuição cinematográfica · 5914600 - Atividades de exibição cinematográfica · 5920100 - Atividades de gravação de som e de edição de música · 600001 - - Extração de petróleo e gás natural · 6010100 - Atividades de rádio · 6021700 - Atividades de televisão aberta · 6022501 - Programadoras · 6022502 - Atividades relacionadas à televisão por assinatura · 6110801 - Serviços de telefonia fixa comutada - STFC · 6110802 - Serviços de redes de transporte de telecomunicações - SRTT · 6110803 - Serviços de comunicação multimídia - SCM · 6110899 - Serviços de telecomunicações por fio não especificados anteriormente · 6120501 - Telefonia móvel celular · 6120502 - Serviço móvel especializado - SME · 6120599 - Serviços de telecomunicações sem fio não especificados anteriormente · 6130200 - Telecomunicações por satélite · 6141800 - Operadoras de televisão por assinatura por cabo · 6142600 - Operadoras de televisão por assinatura por micro-ondas · 6143400 - Operadoras de televisão por assinatura por satélite · 6190601 - Provedores de acesso às redes de comunicações · 6190602 - Provedores de voz sobre protocolo Internet - VOIP · 6190699 - Outras atividades de telecomunicações não especificadas anteriormente · 6201501 - Desenvolvimento de programas de computador sob encomenda · 6201502 - Web desing · 6202300 - Desenvolvimento e licenciamento de programas de computador customizáveis · 6203100 - Desenvolvimento e licenciamento de programas de computador não-customizáveis · 6203100 - Desenvolvimento e licenciamento de programas de computador não customizáveis · 6204000 - Consultoria em tecnologia da informação · 6209100 - Suporte técnico · 6311900 - Tratamento de dados · 6319400 - Portais · 6391700 - Agências de notícias · 6399200 - Outras atividades de prestação de serviços de informação não especificadas anteriormente · 6410700 - Banco Central · 6421200 - Bancos comerciais · 6422100 - Bancos múltiplos · 6423900 - Caixas econômicas · 6424701 - Bancos cooperativos · 6424702 - Cooperativas centrais de crédito · 6424703 - Cooperativas de crédito mútuo · 6424704 - Cooperativas de crédito rural · 6431000 - Bancos múltiplos · 6432800 - Bancos de investimento · 6433600 - Bancos de desenvolvimento · 6434400 - Agências de fomento · 6435201 - Sociedades de crédito imobiliário · 6435202 - Associações de poupança e empréstimo · 6435203 - Companhias hipotecárias · 6436100 - Sociedades de crédito · 6437900 - Sociedades de crédito ao microempreendedor · 6438701 - Bancos de câmbio · 6438799 - Outras instituições de intermediação não monetária não especificadas anteriormente · 6440900 - Arrendamento mercantil · 6450600 - Sociedades de capitalização · 6461100 - Holdings de instituições financeiras · 6462000 - Holdings de instituições não-financeiras · 6462000 - Holdings de instituições não financeiras · 6463800 - Outras sociedades de participação · 6470101 - Fundos de investimento · 6470102 - Fundos de investimento previdenciários · 6470103 - Fundos de investimento imobiliários · 6491300 - Sociedades de fomento mercantil - factoring · 6492100 - Securitização de créditos · 6493000 - Administração de consórcios para aquisição de bens e direitos · 6499901 - Clubes de investimento · 6499902 - Sociedades de investimento · 6499903 - Fundo garantidor de crédito · 6499904 - Caixas de financiamento de corporações · 6499905 - Concessão de crédito pelas OSCIP · 6499999 - Outras atividades de serviços financeiros não especificadas anteriormente · 6511101 - Sociedade seguradora de seguros vida · 6511102 - Planos de auxílio-funeral · 6512000 - Seguros não-vida · 6512000 - Sociedade seguradora de seguros não vida · 6520100 - Sociedade seguradora de seguros-saúde · 6530800 - Resseguros · 6541300 - Previdência complementar fechada · 6542100 - Previdência complementar aberta · 6550200 - Planos de saúde · 6611801 - Bolsa de valores · 6611802 - Bolsa de mercadorias · 6611803 - Bolsa de mercadorias e futuros · 6611804 - Administração de mercados de balcão organizados · 6612601 - Corretoras de títulos e valores mobiliários · 6612602 - Distribuidoras de títulos e valores mobiliários · 6612603 - Corretoras de câmbio · 6612604 - Corretoras de contratos de mercadorias · 6612605 - Agentes de investimentos em aplicações financeiras · 6613400 - Administração de cartões de crédito · 6619301 - Serviços de liquidação e custódia · 6619302 - Correspondentes de instituições financeiras · 6619303 - Representações de bancos estrangeiros · 6619304 - Caixas eletrônicos · 6619305 - Operadoras de cartões de débito · 6619399 - Outras atividades auxiliares dos serviços financeiros não especificadas anteriormente · 6621501 - Peritos e avaliadores de seguros · 6621502 - Auditoria e consultoria atuarial · 6622300 - Corretores e agentes de seguros · 6629100 - Atividades auxiliares dos seguros · 6630400 - Atividades de administração de fundos por contrato ou comissão · 6810201 - Compra e venda de imóveis próprios · 6810202 - Aluguel de imóveis próprios · 6810203 - Loteamento de imóveis próprios · 6821801 - Corretagem na compra e venda e avaliação de imóveis · 6821802 - Corretagem no aluguel de imóveis · 6822600 - Gestão e administração da propriedade imobiliária · 6911701 - Serviços advocatícios · 6911702 - Atividades auxiliares da justiça · 6911703 - Agente de propriedade industrial · 6912500 - Cartórios · 6920601 - Atividades de contabilidade · 6920602 - Atividades de consultoria e auditoria contábil e tributária · 7020400 - Atividades de consultoria em gestão empresarial · 7111100 - Serviços de arquitetura · 7112000 - Serviços de engenharia · 7119701 - Serviços de cartografia · 7119702 - Atividades de estudos geológicos · 7119703 - Serviços de desenho técnico relacionados à arquitetura e engenharia · 7119704 - Serviços de perícia técnica relacionados à segurança do trabalho · 7119799 - Atividades técnicas relacionadas à engenharia e arquitetura não especificadas anteriormente · 7119799 - - Atividades técnicas relacionadas à engenharia e arquitetura não especificadas anteriormente · 7120100 - Testes e análises técnicas · 7210000 - Pesquisa e desenvolvimento experimental em ciências físicas e naturais · 7220700 - Pesquisa e desenvolvimento experimental em ciências sociais e humanas · 729404 - - Extração de minérios de cobre · 7311400 - Agências de publicidade · 7312200 - Agenciamento de espaços para publicidade · 7319001 - Criação de estandes para feiras e exposições · 7319002 - Promoção de vendas · 7319003 - Marketing direto · 7319004 - Consultoria em publicidade · 7319099 - Outras atividades de publicidade não especificadas anteriormente · 7319099 - - Outras atividades de publicidade não especificadas anteriormente · 7320300 - Pesquisas de mercado e de opinião pública · 7320300 - - Pesquisas de mercado e de opinião pública · 7410202 - Design de interiores · 7410203 - - Design de produto · 7410203 - Desing de produto · 7410299 - Atividades de desing não especificadas anteriormente · 7420001 - Atividades de produção de fotografias · 7420002 - Atividades de produção de fotografias aéreas e submarinas · 7420003 - Laboratórios fotográficos · 7420004 - Filmagem de festas e eventos · 7420005 - Serviços de microfilmagem · 7490101 - Serviços de tradução · 7490102 - Escafandria e mergulho · 7490103 - Serviços de agronomia e de consultoria às atividades agrícolas e pecuárias · 7490104 - Atividades de intermediação e agenciamento de serviços e negócios em geral · 7490105 - Agenciamento de profissionais para atividades esportivas · 7490199 - Outras atividades profissionais · 7500100 - Atividades veterinárias · 7711000 - Locação de automóveis sem condutor · 7719501 - Locação de embarcações sem tripulação · 7719502 - Locação de aeronaves sem tripulação · 7719599 - Locação de outros meios de transporte não especificados anteriormente · 7721700 - Aluguel de equipamentos recreativos e esportivos · 7722500 - Aluguel de fitas de vídeo · 7723300 - Aluguel de objetos do vestuário · 7729201 - Aluguel de aparelhos de jogos eletrônicos · 7729202 - Aluguel de móveis · 7729203 - Aluguel de material médico · 7729299 - Aluguel de outros objetos pessoais e domésticos não especificados anteriormente · 7731400 - Aluguel de máquinas e equipamentos agrícolas sem operador · 7732201 - Aluguel de máquinas e equipamentos para construção sem operador · 7732202 - Aluguel de andaimes · 7733100 - Aluguel de máquinas e equipamentos para escritório · 7733100 - - Aluguel de máquinas e equipamentos para escritórios · 7739001 - Aluguel de máquinas e equipamentos para extração de minérios e petróleo · 7739002 - Aluguel de equipamentos científicos · 7739003 - Aluguel de palcos · 7739099 - Aluguel de outras máquinas e equipamentos comerciais e industriais não especificados anteriormente · 7740300 - - Gestão de ativos intangíveis não-financeiros · 7740300 - Gestão de ativos intangíveis não financeiros · 7810800 - Seleção e agenciamento de mão-de-obra · 7810800 - Seleção e agenciamento de mão de obra · 7820500 - - Locação de mão-de-obra temporária · 7820500 - Locação de mão de obra temporária · 7830200 - Fornecimento e gestão de recursos humanos para terceiros · 7911200 - Agências de viagens · 7912100 - Operadores turísticos · 7990200 - Serviços de reservas e outros serviços de turismo não especificados anteriormente · 8011101 - Atividades de vigilância e segurança privada · 8011102 - Serviços de adestramento de cães de guarda · 8012900 - Atividades de transporte de valores · 8020001 - Atividades de monitoramento de sistemas de segurança eletrônico · 8020001 - - Atividades de monitoramento de sistemas de segurança eletrônico · 8020002 - Outras atividades de serviços de segurança · 8030700 - Atividades de investigação particular · 8111700 - Serviços combinados para apoio a edifícios · 8112500 - Condomínios prediais · 8121400 - Limpeza em prédios e em domicílios · 8122200 - Imunização e controle de pragas urbanas · 8129000 - Atividades de limpeza não especificadas anteriormente · 8130300 - Atividades paisagísticas · 8211300 - Serviços combinados de escritório e apoio administrativo · 8219901 - Fotocópias · 8219999 - Preparação de documentos e serviços especializados de apoio administrativo não especificados anteriormente · 8220200 - Atividades de teleatendimento · 8230001 - Serviços de organização de feiras · 8230002 - Casas de festas e eventos · 8291100 - - Atividades de cobranças e informações cadastrais · 8291100 - Atividades de cobrança e informações cadastrais · 8292000 - Envasamento e empacotamento sob contrato · 8299701 - Medição de consumo de energia elétrica · 8299702 - Emissão de vales-alimentação · 8299703 - Serviços de gravação de carimbos · 8299704 - Leiloeiros independentes · 8299705 - Serviços de levantamento de fundos sob contrato · 8299706 - Casas lotéricas · 8299707 - Salas de acesso à Internet · 8299799 - Outras atividades de serviços prestados principalmente às empresas não especificadas anteriormente · 8299799 - - Outras atividades de serviços prestados principalmente às empresas não especificadas anteriormente · 8411600 - Administração pública em geral · 8412400 - Regulação das atividades de saúde · 8413200 - Regulação das atividades econômicas · 8421300 - Relações exteriores · 8422100 - Defesa · 8422100 - - Defesa · 8423000 - Justiça · 8424800 - Segurança e ordem pública · 8425600 - Defesa Civil · 8430200 - Seguridade social obrigatória · 8511200 - Educação infantil - creche · 8512100 - Educação infantil - pré-escola · 8513900 - Ensino fundamental · 8520100 - Ensino médio · 8531700 - Educação superior - graduação · 8532500 - Educação superior - graduação e pós-graduação · 8533300 - Educação superior - pós-graduação e extensão · 8541400 - Educação profissional de nível técnico · 8541400 - - Educação profissional de nível técnico · 8542200 - Educação profissional de nível tecnológico · 8550301 - Administração de caixas escolares · 8550302 - Atividades de apoio à educação · 8591100 - Ensino de esportes · 8592901 - Ensino de dança · 8592902 - Ensino de artes cênicas · 8592903 - Ensino de música · 8592999 - Ensino de arte e cultura não especificado anteriormente · 8593700 - Ensino de idiomas · 8599601 - Formação de condutores · 8599602 - Cursos de pilotagem · 8599603 - Treinamento em informática · 8599604 - Treinamento em desenvolvimento profissional e gerencial · 8599605 - Cursos preparatórios para concursos · 8599699 - Outras atividades de ensino não especificadas anteriormente · 8610101 - Atividades de atendimento hospitalar · 8610102 - Atividades de atendimento em pronto-socorro e unidades hospitalares para atendimento a urgências · 8621601 - UTI móvel · 8621602 - Serviços móveis de atendimento a urgências · 8622400 - Serviços de remoção de pacientes · 8630501 - Atividade médica ambulatorial com recursos para realização de procedimentos cirúrgicos · 8630502 - Atividade médica ambulatorial com recursos para realização de exames complementares · 8630503 - Atividade médica ambulatorial restrita a consultas · 8630504 - Atividade odontológica · 8630506 - Serviços de vacinação e imunização humana · 8630507 - Atividades de reprodução humana assistida · 8630599 - Atividades de atenção ambulatorial não especificadas anteriormente · 8640201 - Laboratórios de anatomia patológica e citológica · 8640202 - Laboratórios clínicos · 8640203 - Serviços de diálise e nefrologia · 8640204 - Serviços de tomografia · 8640205 - Serviços de diagnóstico por imagem com uso de radiação ionizante · 8640206 - Serviços de ressonância magnética · 8640207 - Serviços de diagnóstico por imagem sem uso de radiação ionizante · 8640208 - Serviços de diagnóstico por registro gráfico - ECG · 8640209 - Serviços de diagnóstico por métodos ópticos - endoscopia e outros exames análogos · 8640210 - Serviços de quimioterapia · 8640211 - Serviços de radioterapia · 8640212 - Serviços de hemoterapia · 8640213 - Serviços de litotripsia · 8640214 - Serviços de bancos de células e tecidos humanos · 8640299 - Atividades de serviços de complementação diagnóstica e terapêutica não especificadas anteriormente · 8650001 - Atividades de enfermagem · 8650002 - Atividades de profissionais da nutrição · 8650003 - Atividades de psicologia e psicanálise · 8650004 - Atividades de fisioterapia · 8650005 - Atividades de terapia ocupacional · 8650006 - Atividades de fonoaudiologia · 8650007 - Atividades de terapia de nutrição enteral e parenteral · 8650099 - Atividades de profissionais da área de saúde não especificadas anteriormente · 8660700 - Atividades de apoio à gestão de saúde · 8690901 - Atividades de práticas integrativas e complementares em saúde humana · 8690902 - Atividades de bancos de leite humano · 8690903 - Atividades de acupuntura · 8690904 - Atividades de podologia · 8690999 - Outras atividades de atenção à saúde humana não especificadas anteriormente · 8711501 - Clínicas e residências geriátricas · 8711502 - Instituições de longa permanência para idosos · 8711503 - Atividades de assistência a deficientes físicos · 8711504 - Centros de apoio a pacientes com câncer e com AIDS · 8711505 - Condomínios residenciais para idosos · 8712300 - Atividades de fornecimento de infra-estrutura de apoio e assistência a paciente no domicílio · 8712300 - Atividades de fornecimento de infraestrutura de apoio e assistência a paciente no domicílio · 8720401 - Atividades de centros de assistência psicossocial · 8720499 - Atividades de assistência psicossocial e à saúde a portadores de distúrbios psíquicos · 8730101 - Orfanatos · 8730102 - Albergues assistenciais · 8730199 - Atividades de assistência social prestadas em residências coletivas e particulares não especificadas anteriormente · 8730199 - - Atividades de assistência social prestadas em residências coletivas e particulares não especificadas anteriormente · 8800600 - Serviços de assistência social sem alojamento · 8800600 - - Serviços de assistência social sem alojamento · 9001901 - Produção teatral · 9001902 - Produção musical · 9001903 - Produção de espetáculos de dança · 9001904 - Produção de espetáculos circenses · 9001905 - Produção de espetáculos de rodeios · 9001906 - Atividades de sonorização e de iluminação · 9001999 - - Artes cênicas · 9001999 - Artes cênicas · 9002701 - - Atividades de artistas plásticos · 9002701 - Atividades de artistas plásticos · 9002702 - Restauração de obras de arte · 9003500 - Gestão de espaços para artes cênicas · 9101500 - Atividades de bibliotecas e arquivos · 9102301 - Atividades de museus e de exploração de lugares e prédios históricos e atrações similares · 9102302 - Restauração e conservação de lugares e prédios históricos · 9103100 - Atividades de jardins botânicos · 9200301 - Casas de bingo · 9200302 - Exploração de apostas em corridas de cavalos · 9200399 - Exploração de jogos de azar e apostas não especificados anteriormente · 9311500 - Gestão de instalações de esportes · 9312300 - Clubes sociais · 9313100 - Atividades de condicionamento físico · 9319101 - Produção e promoção de eventos esportivos · 9319199 - Outras atividades esportivas não especificadas anteriormente · 9321200 - Parques de diversão e parques temáticos · 9329801 - Discotecas · 9329802 - Exploração de boliches · 9329803 - Exploração de jogos de sinuca · 9329804 - Exploração de jogos eletrônicos recreativos · 9329899 - Outras atividades de recreação e lazer não especificadas anteriormente · 9411100 - Atividades de organizações associativas patronais e empresariais · 9412001 - Atividades de fiscalização profissional · 9412099 - Outras atividades associativas profissionais · 9420100 - Atividades de organizações sindicais · 9430800 - Atividades de associações de defesa de direitos sociais · 9491000 - Atividades de organizações religiosas ou filosóficas · 9492800 - Atividades de organizações políticas · 9493600 - Atividades de organizações associativas ligadas à cultura e à arte · 9493600 - - Atividades de organizações associativas ligadas à cultura e à arte · 9499500 - Atividades associativas não especificadas anteriormente · 9499500 - - Atividades associativas não especificadas anteriormente · 9511800 - Reparação e manutenção de computadores e de equipamentos periféricos · 9512600 - Reparação e manutenção de equipamentos de comunicação · 9521500 - Reparação e manutenção de equipamentos eletroeletrônicos de uso pessoal e doméstico · 9521500 - - Reparação e manutenção de equipamentos eletroeletrônicos de uso pessoal e doméstico · 9529101 - Reparação de calçados · 9529102 - Chaveiros · 9529103 - Reparação de relógios · 9529104 - - Reparação de bicicletas · 9529104 - Reparação de bicicletas · 9529105 - Reparação de artigos do mobiliário · 9529105 - - Reparação de artigos do mobiliário · 9529106 - Reparação de jóias · 9529199 - Reparação e manutenção de outros objetos e equipamentos pessoais e domésticos não especificados anteriormente · 9601701 - Lavanderias · 9601702 - Tinturarias · 9601702 - - Tinturarias · 9601703 - Toalheiros · 9602501 - Cabeleireiros · 9602502 - Atividades de estética e outros serviços de cuidados com a beleza · 9603301 - Gestão e manutenção de cemitérios · 9603302 - Serviços de cremação · 9603303 - Serviços de sepultamento · 9603304 - Serviços de funerárias · 9603305 - Serviços de somatoconservação · 9603399 - Atividades funerárias e serviços relacionados não especificados anteriormente · 9609202 - Agências matrimoniais · 9609204 - Exploração de máquinas de serviços pessoais acionadas por moeda · 9609205 - Atividades de sauna e banhos · 9609206 - Serviços de tatuagem e colocação de piercing · 9609207 - Alojamento de animais domésticos · 9609208 - Higiene e embelezamento de animais domésticos · 9609299 - Outras atividades de serviços pessoais não especificadas anteriormente · 9609299 - - Outras atividades de serviços pessoais não especificadas anteriormente · 9700500 - Serviços domésticos · 9900800 - - Organismos internacionais e outras instituições extraterritoriais · 990403 - - Atividades de apoio à extração de minerais não-metálicos |
| Quadro Societário (`UF_CRM_106_1759958632420`) | texto |  |  |  |
| CNAEs Secundarios (`UF_CRM_106_1760277222939`) | lista |  |  |  |
| teste CNAE (`UF_CRM_106_1760278381`) | lista |  |  |  |

### Fornecedores (1320) — 31 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| Novo campo (`UF_CRM_108_1759229142`) | vínculo CRM |  |  | COMPANY |
| PORTE (`UF_CRM_108_1759769025670`) | lista |  |  | MICROEMPRESA - 1 · EMPRESA DE PEQUENO PORTE - 3 · DEMAIS - 5 |
| TIPO (`UF_CRM_108_1759769058237`) | lista |  |  | True - MATRIZ · False - FILIAL |
| Capital Social (`UF_CRM_108_1759769735638`) | texto |  |  |  |
| Situação Cadastral (`UF_CRM_108_1759769978031`) | lista |  |  | 1- NULA · 2 - ATIVA · 3 - SUSPENSA · 4 - INAPTA · 8 - BAIXADA |
| Natureza Juridica (`UF_CRM_108_1759771595442`) | lista |  |  | 101-5 - Órgão público do poder executivo federal · 102-3 - Órgão público do poder executivo estadual ou do Distrito Federal · 103-1 - Órgão público do poder executivo municipal · 104-0 - Órgão público do poder legislativo federal · 105-8 - Órgão público do poder legislativo estadual ou do Distrito Federal · 106-6 - Órgão público do poder legislativo municipal · 107-4 - Órgão público do poder judiciário federal · 108-2 - Órgão público do poder judiciário estadual · 110-4 - Autarquia federal · 111-2 - Autarquia estadual ou do Distrito Federal · 112-0 - Autarquia municipal · 113-9 - Fundação pública de direito público federal · 114-7 - Fundação pública de direito público estadual ou do Distrito Federal · 115-5 - Fundação pública de direito público municipal · 116-3 - Órgão público autônomo federal · 117-1 - Órgão público autônomo estadual ou do Distrito Federal · 118-0 - Órgão público autônomo municipal · 119-8 - Comissão polinacional · 120-1 - Fundo público · 121-0 - Consórcio público de direito público (associação pública) · 122-8 - Consórcio público de direito privado · 123-6 - Estado ou Distrito Federal · 124-4 - Município · 125-2 - Fundação pública de direito privado federal · 126-0 - Fundação pública de direito privado estadual ou do Distrito Federal · 127-9 - Fundação pública de direito privado municipal · 128-7 - Fundo público da administração indireta federal · 129-5 - Fundo público da administração indireta estadual ou do Distrito Federal · 130-9 - Fundo público da administração indireta municipal · 131-7 - Fundo público da administração direta federal · 132-5 - Fundo público da administração direta estadual ou do Distrito Federal · 133-3 - Fundo público da administração direta municipal · 134-1 - União · 135-0 - Entidade pública sob regime especial · 201-1 - Empresa pública · 203-8 - Sociedade de economia mista · 204-6 - Sociedade anônima aberta · 205-4 - Sociedade anônima fechada · 206-2 - Sociedade empresária limitada · 207-0 - Sociedade empresária em nome coletivo · 208-9 - Sociedade empresária em comandita simples · 209-7 - Sociedade empresária em comandita por ações · 210-0 - Sociedade mercantil de capital e indústria · 212-7 - Sociedade em conta de participação · 213-5 - Empresário (individual) · 214-3 - Cooperativa · 215-1 - Consórcio de sociedades · 216-0 - Grupo de sociedades · 217-8 - Estabelecimento, no Brasil, de sociedade estrangeira · 219-4 - Estabelecimento, no Brasil, de empresa binacional argentino-brasileira · 221-6 - Empresa domiciliada no exterior · 222-4 - Clube/fundo de investimento · 223-2 - Sociedade simples pura · 224-0 - Sociedade simples limitada · 225-9 - Sociedade simples em nome coletivo · 226-7 - Sociedade simples em comandita simples · 227-5 - Empresa binacional · 228-3 - Consórcio de empregadores · 229-1 - Consórcio simples · 230-5 - Empresa individual de responsabilidade limitada (de natureza empresária) · 231-3 - Empresa individual de responsabilidade limitada (de natureza simples) · 232-1 - Sociedade unipessoal de advocacia · 233-0 - Cooperativas de consumo · 234-8 - Empresa simples de inovação · 303-4 - Serviço notarial e registral (cartório) · 306-9 - Fundação privada · 307-7 - Serviço social autônomo · 308-5 - Condomínio edilício · 310-7 - Comissão de conciliação prévia · 311-5 - Entidade de mediação e arbitragem · 313-1 - Entidade sindical · 320-4 - Estabelecimento, no Brasil, de fundação ou associação estrangeiras · 321-2 - Fundação ou associação domiciliada no exterior · 322-0 - Organização religiosa · 323-9 - Comunidade indígena · 324-7 - Fundo privado · 325-5 - Órgão de direção nacional de partido político · 326-3 - Órgão de direção regional de partido político · 327-1 - Órgão de direção local de partido político · 328-0 - Comitê financeiro de partido político · 329-8 - Frente plebiscitária ou referendária · 330-1 - Organização social (OS) · 332-8 - Plano de benefícios de previdência complementar fechada · 399-9 - Associação privada · 401-4 - Empresa individual imobiliária · 408-1 - Contribuinte individual · 409-0 - Candidato a cargo político eletivo · 412-0 - Produtor rural (pessoa física) · 501-0 - Organização internacional · 502-9 - Representação diplomática estrangeira · 503-7 - Outras instituições extraterritoriais · 888-5 - Natureza jurídica não informada |
| Nome da Empresa (`UF_CRM_108_1759776128052`) | texto |  |  |  |
| Nome Fantasia (`UF_CRM_108_1759776146167`) | texto |  |  |  |
| CNPJ (`UF_CRM_108_1759776187375`) | texto |  |  |  |
| Data Inicial  (`UF_CRM_108_1759776216809`) | data |  |  |  |
| Data Inicial (`UF_CRM_108_1759776269360`) | texto |  |  |  |
| Natureza Juridica (`UF_CRM_108_1759776292106`) | texto |  |  |  |
| Email (`UF_CRM_108_1759776308350`) | texto |  |  |  |
| Capital Social (`UF_CRM_108_1759776321552`) | texto |  |  |  |
| CNAE Principal (`UF_CRM_108_1759776739454`) | texto |  |  |  |
| CNAE Segundário  (`UF_CRM_108_1759776761359`) | texto |  |  |  |
| Endereço (`UF_CRM_108_1759776841433`) | texto |  |  |  |
| Estado (`UF_CRM_108_1759776851802`) | texto |  |  |  |
| Cidade (`UF_CRM_108_1759776984842`) | texto |  |  |  |
| Codigo do IBGE (`UF_CRM_108_1759777003498`) | texto |  |  |  |
| CEP (`UF_CRM_108_1759777012639`) | texto |  |  |  |
| Atividade Economica (`UF_CRM_108_1759779338289`) | lista |  |  | 111301 - Cultivo de arroz · 111302 - Cultivo de milho · 111303 - Cultivo de trigo · 111399 - Cultivo de outros cereais não especificados anteriormente · 112101 - Cultivo de algodão herbáceo · 112102 - Cultivo de juta · 112199 - Cultivo de outras fibras de lavoura temporária não especificadas anteriormente · 113000 - Cultivo de cana-de-açúcar · 114800 - Cultivo de fumo · 115600 - Cultivo de soja · 116401 - Cultivo de amendoim · 116402 - Cultivo de girassol · 116403 - Cultivo de mamona · 116499 - Cultivo de outras oleaginosas de lavoura temporária não especificadas anteriormente · 119901 - Cultivo de abacaxi · 119902 - Cultivo de alho · 119903 - Cultivo de batata-inglesa · 119904 - Cultivo de cebola · 119905 - Cultivo de feijão · 119906 - Cultivo de mandioca · 119907 - Cultivo de melão · 119908 - Cultivo de melancia · 119909 - Cultivo de tomate rasteiro · 119999 - Cultivo de outras plantas de lavoura temporária não especificadas anteriormente · 121101 - Horticultura · 121102 - Cultivo de morango · 122900 - Cultivo de flores e plantas ornamentais · 122900 - - Cultivo de flores e plantas ornamentais · 131800 - Cultivo de laranja · 132600 - Cultivo de uva · 133401 - Cultivo de açaí · 133402 - Cultivo de banana · 133403 - Cultivo de caju · 133404 - Cultivo de cítricos · 133405 - Cultivo de coco-da-baía · 133406 - Cultivo de guaraná · 133407 - Cultivo de maçã · 133408 - Cultivo de mamão · 133409 - Cultivo de maracujá · 133410 - Cultivo de manga · 133411 - Cultivo de pêssego · 133499 - Cultivo de frutas de lavoura permanente não especificadas anteriormente · 134200 - Cultivo de café · 135100 - Cultivo de cacau · 139301 - Cultivo de chá-da-índia · 139302 - Cultivo de erva-mate · 139303 - Cultivo de pimenta-do-reino · 139304 - Cultivo de plantas para condimento · 139305 - Cultivo de dendê · 139306 - Cultivo de seringueira · 139399 - Cultivo de outras plantas de lavoura permanente não especificadas anteriormente · 141501 - Produção de sementes certificadas · 141502 - Produção de sementes certificadas de forrageiras para formação de pasto · 142300 - Produção de mudas e outras formas de propagação vegetal · 151201 - Criação de bovinos para corte · 151202 - Criação de bovinos para leite · 151203 - Criação de bovinos · 152101 - Criação de bufalinos · 152102 - Criação de equinos · 152103 - Criação de asininos e muares · 153901 - Criação de caprinos · 153902 - Criação de ovinos · 154700 - Criação de suínos · 155501 - Criação de frangos para corte · 155502 - Produção de pintos de um dia · 155503 - Criação de outros galináceos · 155504 - Criação de aves · 155505 - Produção de ovos · 159801 - Apicultura · 159802 - Criação de animais de estimação · 159803 - Criação de escargô · 159804 - Criação de bicho-da-seda · 159899 - Criação de outros animais não especificados anteriormente · 161001 - Serviço de pulverização e controle de pragas agrícolas · 161002 - Serviço de poda de árvores para lavouras · 161003 - Serviço de preparação de terreno · 161099 - Atividades de apoio à agricultura não especificadas anteriormente · 162801 - Serviço de inseminação artificial em animais · 162802 - Serviço de tosquiamento de ovinos · 162803 - Serviço de manejo de animais · 162899 - Atividades de apoio à pecuária não especificadas anteriormente · 163600 - Atividades de pós-colheita · 170900 - Caça e serviços relacionados · 111302 - Cultivo de milho - errado · 210101 - Cultivo de eucalipto · 210102 - Cultivo de acácia-negra · 210103 - Cultivo de pinus · 210104 - Cultivo de teca · 210105 - Cultivo de espécies madeireiras · 210106 - Cultivo de mudas em viveiros florestais · 210107 - Extração de madeira em florestas plantadas · 210108 - Produção de carvão vegetal - florestas plantadas · 210109 - Produção de casca de acácia-negra - florestas plantadas · 210199 - Produção de produtos não madeireiros não especificados anteriormente em florestas plantadas · 220901 - Extração de madeira em florestas nativas · 220902 - Produção de carvão vegetal - florestas nativas · 220903 - Coleta de castanha-do-pará em florestas nativas · 220904 - Coleta de látex em florestas nativas · 220905 - Coleta de palmito em florestas nativas · 220906 - Conservação de florestas nativas · 220999 - Coleta de produtos não madeireiros não especificados anteriormente em florestas nativas · 230600 - Atividades de apoio à produção florestal · 311601 - Pesca de peixes em água salgada · 311602 - Pesca de crustáceos e moluscos em água salgada · 311603 - Coleta de outros produtos marinhos · 311604 - Atividades de apoio à pesca em água salgada · 312401 - Pesca de peixes em água doce · 312402 - Pesca de crustáceos e moluscos em água doce · 312403 - Coleta de outros produtos aquáticos de água doce · 312404 - Atividades de apoio à pesca em água doce · 321301 - Criação de peixes em água salgada e salobra · 321302 - Criação de camarões em água salgada e salobra · 321303 - Criação de ostras e mexilhões em água salgada e salobra · 321304 - Criação de peixes ornamentais em água salgada e salobra · 321305 - Atividades de apoio à aquicultura em água salgada e salobra · 321399 - Cultivos e semicultivos da aquicultura em água salgada e salobra não especificados anteriormente · 322101 - Criação de peixes em água doce · 322102 - Criação de camarões em água doce · 322103 - Criação de ostras e mexilhões em água doce · 322104 - Criação de peixes ornamentais em água doce · 322105 - Ranicultura · 322106 - Criação de jacaré · 322107 - Atividades de apoio à aquicultura em água doce · 322199 - Cultivos e semicultivos da aquicultura em água doce não especificados anteriormente · 500301 - Extração de carvão mineral · 500302 - Beneficiamento de carvão mineral · 600001 - Extração de petróleo e gás natural · 600002 - Extração e beneficiamento de xisto · 600003 - Extração e beneficiamento de areias betuminosas · 710301 - Extração de minério de ferro · 710302 - Pelotização · 721901 - Extração de minério de alumínio · 721902 - Beneficiamento de minério de alumínio · 722701 - Extração de minério de estanho · 722702 - Beneficiamento de minério de estanho · 723501 - Extração de minério de manganês · 723502 - Beneficiamento de minério de manganês · 724301 - Extração de minério de metais preciosos · 724302 - Beneficiamento de minério de metais preciosos · 725100 - Extração de minerais radioativos · 729401 - Extração de minérios de nióbio e titânio · 729402 - Extração de minério de tungstênio · 729403 - Extração de minério de níquel · 729404 - Extração de minérios de cobre · 729405 - Beneficiamento de minérios de cobre · 810001 - Extração de ardósia e beneficiamento associado · 810002 - Extração de granito e beneficiamento associado · 810003 - Extração de mármore e beneficiamento associado · 810004 - Extração de calcário e dolomita e beneficiamento associado · 810005 - Extração de gesso e caulim · 810006 - Extração de areia · 810007 - Extração de argila e beneficiamento associado · 810008 - Extração de saibro e beneficiamento associado · 810009 - Extração de basalto e beneficiamento associado · 810010 - Beneficiamento de gesso e caulim associado à extração · 810099 - Extração e britamento de pedras e outros materiais para construção e beneficiamento associado · 891600 - Extração de minerais para fabricação de adubos · 892401 - Extração de sal marinho · 892402 - Extração de sal-gema · 892403 - Refino e outros tratamentos do sal · 893200 - Extração de gemas (pedras preciosas e semipreciosas) · 899101 - Extração de grafita · 899102 - Extração de quartzo · 899103 - Extração de amianto · 899199 - Extração de outros minerais não metálicos não especificados anteriormente · 910600 - Atividades de apoio à extração de petróleo e gás natural · 990401 - Atividades de apoio à extração de minério de ferro · 990402 - Atividades de apoio à extração de minerais metálicos não ferrosos · 990403 - Atividades de apoio à extração de minerais não metálicos · 1011201 - Frigorífico - abate de bovinos · 1011202 - Frigorífico - abate de equinos · 1011203 - Frigorífico - abate de ovinos e caprinos · 1011204 - Frigorífico - abate de bufalinos · 1011205 - Matadouro - abate de reses sob contrato · 1012101 - Abate de aves · 1012102 - Abate de pequenos animais · 1012103 - Frigorífico - abate de suínos · 1012104 - Matadouro - abate de suínos sob contrato · 1013901 - Fabricação de produtos de carne · 1013902 - Preparação de subprodutos do abate · 1020101 - Preservação de peixes · 1020102 - Fabricação de conservas de peixes · 1031700 - Fabricação de conservas de frutas · 1032501 - Fabricação de conservas de palmito · 1032599 - Fabricação de conservas de legumes e outros vegetais · 1033301 - Fabricação de sucos concentrados de frutas · 1033302 - Fabricação de sucos de frutas · 1041400 - Fabricação de óleos vegetais em bruto · 1042200 - Fabricação de óleos vegetais refinados · 1043100 - Fabricação de margarina e outras gorduras vegetais e de óleos não comestíveis de animais · 1051100 - Preparação do leite · 1052000 - Fabricação de laticínios · 1053800 - Fabricação de sorvetes e outros gelados comestíveis · 1061901 - Beneficiamento de arroz · 1061902 - Fabricação de produtos do arroz · 1062700 - Moagem de trigo e fabricação de derivados · 1063500 - Fabricação de farinha de mandioca e derivados · 1064300 - Fabricação de farinha de milho e derivados · 1065101 - Fabricação de amidos e féculas de vegetais · 1065102 - Fabricação de óleo de milho em bruto · 1065103 - Fabricação de óleo de milho refinado · 1066000 - Fabricação de alimentos para animais · 1069400 - Moagem e fabricação de produtos de origem vegetal não especificados anteriormente · 1071600 - Fabricação de açúcar em bruto · 1072401 - Fabricação de açúcar de cana refinado · 1072402 - Fabricação de açúcar de cereais (dextrose) e de beterraba · 1081301 - Beneficiamento de café · 1081302 - Torrefação e moagem de café · 1082100 - Fabricação de produtos à base de café · 1091101 - Fabricação de produtos de panificação industrial · 1091102 - Fabricação de produtos de padaria e confeitaria com predominância de produção própria · 1092900 - Fabricação de biscoitos e bolachas · 1093701 - Fabricação de produtos derivados do cacau e de chocolates · 1093702 - Fabricação de frutas cristalizadas · 1094500 - Fabricação de massas alimentícias · 1095300 - Fabricação de especiarias · 1096100 - Fabricação de alimentos e pratos prontos · 1096100 - - Fabricação de alimentos e pratos prontos · 1099601 - Fabricação de vinagres · 1099602 - - Fabricação de pós alimentícios · 1099602 - Fabricação de pós-alimentícios · 1099603 - Fabricação de fermentos e leveduras · 1099604 - Fabricação de gelo comum · 1099605 - Fabricação de produtos para infusão (chá · 1099606 - Fabricação de adoçantes naturais e artificiais · 1099607 - Fabricação de alimentos dietéticos e complementos alimentares · 1099699 - Fabricação de outros produtos alimentícios não especificados anteriormente · 1111901 - Fabricação de aguardente de cana-de-açúcar · 1111902 - Fabricação de outras aguardentes e bebidas destiladas · 1112700 - Fabricação de vinho · 1113501 - Fabricação de malte · 1113502 - Fabricação de cervejas e chopes · 1121600 - Fabricação de águas envasadas · 1122401 - Fabricação de refrigerantes · 1122402 - Fabricação de chá mate e outros chás prontos para consumo · 1122403 - Fabricação de refrescos · 1122404 - Fabricação de bebidas isotônicas · 1122499 - Fabricação de outras bebidas não alcoólicas não especificadas anteriormente · 1210700 - Processamento industrial do fumo · 1220401 - Fabricação de cigarros · 1220402 - Fabricação de cigarrilhas e charutos · 1220403 - Fabricação de filtros para cigarros · 1220499 - Fabricação de outros produtos do fumo · 1311100 - Preparação e fiação de fibras de algodão · 1312000 - Preparação e fiação de fibras têxteis naturais · 1313800 - Fiação de fibras artificiais e sintéticas · 1314600 - Fabricação de linhas para costurar e bordar · 1321900 - Tecelagem de fios de algodão · 1322700 - Tecelagem de fios de fibras têxteis naturais · 1323500 - Tecelagem de fios de fibras artificiais e sintéticas · 1330800 - Fabricação de tecidos de malha · 1340501 - Estamparia e texturização em fios · 1340502 - Alvejamento · 1340599 - Outros serviços de acabamento em fios · 1351100 - Fabricação de artefatos têxteis para uso doméstico · 1352900 - Fabricação de artefatos de tapeçaria · 1353700 - Fabricação de artefatos de cordoaria · 1354500 - Fabricação de tecidos especiais · 1359600 - Fabricação de outros produtos têxteis não especificados anteriormente · 1411801 - Confecção de roupas íntimas · 1411802 - Facção de roupas íntimas · 1411802 - - Facção de roupas íntimas · 1412601 - - Confecção de peças de vestuário · 1412601 - Confecção de peças do vestuário · 1412602 - Confecção · 1412603 - Facção de peças do vestuário · 1413401 - Confecção de roupas profissionais · 1413402 - Confecção · 1413403 - Facção de roupas profissionais · 1414200 - Fabricação de acessórios do vestuário · 1421500 - Fabricação de meias · 1422300 - Fabricação de artigos do vestuário · 1510600 - Curtimento e outras preparações de couro · 1510600 - - Curtimento e outras preparações de couro · 1521100 - Fabricação de artigos para viagem · 1529700 - Fabricação de artefatos de couro não especificados anteriormente · 1531901 - Fabricação de calçados de couro · 1531902 - Acabamento de calçados de couro sob contrato · 1532700 - Fabricação de tênis de qualquer material · 1533500 - Fabricação de calçados de material sintético · 1539400 - - Fabricação de calçados de materiais não especificados anteriormente · 1539400 - Fabricação de calçados de materiais não especificados · 1540800 - Fabricação de partes para calçados · 155501 - - Criação de frangos para corte · 1610201 - Serrarias com desdobramento de madeira · 1610202 - - Serrarias sem desdobramento de madeira · 1610203 - Serrarias com desdobramento de madeira em bruto · 1610204 - Serrarias sem desdobramento de madeira em bruto - Resseragem · 1610205 - Serviço de tratamento de madeira realizado sob contrato · 1621800 - Fabricação de madeira laminada e de chapas de madeira compensada · 1622601 - Fabricação de casas de madeira pré-fabricadas · 1622602 - Fabricação de esquadrias de madeira e de peças de madeira para instalações industriais e comerciais · 1622699 - Fabricação de outros artigos de carpintaria para construção · 1623400 - Fabricação de artefatos de tanoaria e de embalagens de madeira · 1629301 - Fabricação de artefatos diversos de madeira · 1629302 - Fabricação de artefatos diversos de cortiça · 1710900 - Fabricação de celulose e outras pastas para a fabricação de papel · 1721400 - Fabricação de papel · 1722200 - Fabricação de cartolina e papel-cartão · 1731100 - Fabricação de embalagens de papel · 1732000 - Fabricação de embalagens de cartolina e papel-cartão · 1733800 - Fabricação de chapas e de embalagens de papelão ondulado · 1741901 - Fabricação de formulários contínuos · 1741902 - - Fabricação de produtos de papel · 1741902 - Fabricação de produtos de papel · 1742701 - Fabricação de fraldas descartáveis · 1742702 - Fabricação de absorventes higiênicos · 1742799 - Fabricação de produtos de papel para uso doméstico e higiênico-sanitário não especificados anteriormente · 1749400 - Fabricação de produtos de pastas celulósicas · 1811301 - Impressão de jornais · 1811302 - Impressão de livros · 1812100 - Impressão de material de segurança · 1813001 - Impressão de material para uso publicitário · 1813001 - - Impressão de material para uso publicitário · 1813099 - Impressão de material para outros usos · 1821100 - Serviços de pré-impressão · 1822901 - Serviços de encadernação e plastificação · 1822999 - Serviços de acabamentos gráficos · 1830001 - Reprodução de som em qualquer suporte · 1830002 - Reprodução de vídeo em qualquer suporte · 1830003 - Reprodução de software em qualquer suporte · 1910100 - Coquerias · 1921700 - Fabricação de produtos do refino de petróleo · 1922501 - Formulação de combustíveis · 1922502 - Rerrefino de óleos lubrificantes · 1922599 - Fabricação de outros produtos derivados do petróleo · 1931400 - Fabricação de álcool · 1932200 - Fabricação de biocombustíveis · 2011800 - Fabricação de cloro e álcalis · 2012600 - Fabricação de intermediários para fertilizantes · 2013401 - Fabricação de adubos e fertilizantes organo-minerais · 2013402 - Fabricação de adubos e fertilizantes · 2014200 - Fabricação de gases industriais · 2019301 - Elaboração de combustíveis nucleares · 2019399 - Fabricação de outros produtos químicos inorgânicos não especificados anteriormente · 2021500 - Fabricação de produtos petroquímicos básicos · 2022300 - Fabricação de intermediários para plastificantes · 2029100 - Fabricação de produtos químicos orgânicos não especificados anteriormente · 2031200 - Fabricação de resinas termoplásticas · 2031200 - - Fabricação de resinas termoplásticas · 2032100 - Fabricação de resinas termofixas · 2033900 - Fabricação de elastômeros · 2040100 - Fabricação de fibras artificiais e sintéticas · 2051700 - Fabricação de defensivos agrícolas · 2052500 - Fabricação de desinfestantes domissanitários · 2061400 - Fabricação de sabões e detergentes sintéticos · 2062200 - Fabricação de produtos de limpeza e polimento · 2062200 - - Fabricação de produtos de limpeza e polimento · 2063100 - Fabricação de cosméticos · 2071100 - Fabricação de tintas · 2072000 - Fabricação de tintas de impressão · 2073800 - Fabricação de impermeabilizantes · 2091600 - Fabricação de adesivos e selantes · 2092401 - Fabricação de pólvoras · 2092402 - Fabricação de artigos pirotécnicos · 2092403 - Fabricação de fósforos de segurança · 2093200 - Fabricação de aditivos de uso industrial · 2094100 - Fabricação de catalisadores · 2099101 - Fabricação de chapas · 2099199 - Fabricação de outros produtos químicos não especificados anteriormente · 210107 - - Extração de madeira em florestas plantadas · 2110600 - Fabricação de produtos farmoquímicos · 2121101 - Fabricação de medicamentos alopáticos para uso humano · 2121102 - Fabricação de medicamentos homeopáticos para uso humano · 2121103 - Fabricação de medicamentos fitoterápicos para uso humano · 2122000 - Fabricação de medicamentos para uso veterinário · 2123800 - Fabricação de preparações farmacêuticas · 2211100 - Fabricação de pneumáticos e de câmaras-de-ar · 2212900 - Reforma de pneumáticos usados · 2219600 - - Fabricação de artefatos de borracha não especificados anteriormente · 2219600 - Fabricação de artefatos de borracha não especificados · 2221800 - Fabricação de laminados planos e tubulares de material plástico · 2222600 - Fabricação de embalagens de material plástico · 2223400 - Fabricação de tubos e acessórios de material plástico para uso na construção · 2229301 - Fabricação de artefatos de material plástico para uso pessoal e doméstico · 2229302 - Fabricação de artefatos de material plástico para usos industriais · 2229303 - Fabricação de artefatos de material plástico para uso na construção · 2229399 - Fabricação de artefatos de material plástico para outros usos não especificados anteriormente · 2311700 - Fabricação de vidro plano e de segurança · 2312500 - Fabricação de embalagens de vidro · 2319200 - Fabricação de artigos de vidro · 2320600 - Fabricação de cimento · 2330301 - Fabricação de estruturas pré-moldadas de concreto armado · 2330302 - Fabricação de artefatos de cimento para uso na construção · 2330303 - Fabricação de artefatos de fibrocimento para uso na construção · 2330304 - Fabricação de casas pré-moldadas de concreto · 2330305 - Preparação de massa de concreto e argamassa para construção · 2330399 - Fabricação de outros artefatos e produtos de concreto · 2341900 - Fabricação de produtos cerâmicos refratários · 2342701 - Fabricação de azulejos e pisos · 2342702 - Fabricação de artefatos de cerâmica e barro cozido para uso na construção · 2349401 - Fabricação de material sanitário de cerâmica · 2349499 - Fabricação de produtos cerâmicos não-refratários não especificados anteriormente · 2349499 - Fabricação de produtos cerâmicos não refratários não especificados anteriormente · 2391501 - Britamento de pedras · 2391502 - Aparelhamento de pedras para construção · 2391503 - Aparelhamento de placas e execução de trabalhos em mármore · 2392300 - Fabricação de cal e gesso · 2399101 - Decoração · 2399102 - Fabricação de abrasivos · 2399199 - - Fabricação de outros produtos de minerais não-metálicos não especificados anteriormente · 2399199 - Fabricação de outros produtos de minerais não metálicos não especificados anteriormente · 2411300 - Produção de ferro-gusa · 2412100 - Produção de ferroligas · 2421100 - Produção de semiacabados de aço · 2422901 - Produção de laminados planos de aço ao carbono · 2422902 - Produção de laminados planos de aços especiais · 2423701 - Produção de tubos de aço sem costura · 2423702 - Produção de laminados longos de aço · 2424501 - Produção de arames de aço · 2424502 - Produção de relaminados · 2431800 - Produção de tubos de aço com costura · 2439300 - Produção de outros tubos de ferro e aço · 2441501 - Produção de alumínio e suas ligas em formas primárias · 2441502 - Produção de laminados de alumínio · 2442300 - Metalurgia dos metais preciosos · 2443100 - Metalurgia do cobre · 2449101 - Produção de zinco em formas primárias · 2449102 - Produção de laminados de zinco · 2449103 - Fabricação de ânodos para galvanoplastia · 2449199 - - Metalurgia de outros metais não-ferrosos e suas ligas não especificados anteriormente · 2449199 - Metalurgia de outros metais não ferrosos e suas ligas não especificados anteriormente · 2451200 - Fundição de ferro e aço · 2452100 - - Fundição de metais não-ferrosos e suas ligas · 2452100 - Fundição de metais não ferrosos e suas ligas · 2511000 - Fabricação de estruturas metálicas · 2512800 - Fabricação de esquadrias de metal · 2513600 - Fabricação de obras de caldeiraria pesada · 2513600 - - Fabricação de obras de caldeiraria pesada · 2521700 - Fabricação de tanques · 2522500 - Fabricação de caldeiras geradoras de vapor · 2531401 - Produção de forjados de aço · 2531402 - Produção de forjados de metais não-ferrosos e suas ligas · 2531402 - Produção de forjados de metais não ferrosos e suas ligas · 2532201 - Produção de artefatos estampados de metal · 2532202 - Metalurgia do pó · 2539001 - - Serviços de usinagem · 2539001 - Serviços de usinagem · 2539002 - Serviços de tratamento e revestimento em metais · 2541100 - Fabricação de artigos de cutelaria · 2542000 - Fabricação de artigos de serralheria · 2543800 - Fabricação de ferramentas · 2550101 - Fabricação de equipamento bélico pesado · 2550102 - Fabricação de armas de fogo · 2591800 - Fabricação de embalagens metálicas · 2592601 - Fabricação de produtos de trefilados de metal padronizados · 2592602 - Fabricação de produtos de trefilados de metal · 2593400 - Fabricação de artigos de metal para uso doméstico e pessoal · 2599301 - Serviços de confecção de armações metálicas para a construção · 2599302 - Serviço de corte e dobra de metais · 2599399 - Fabricação de outros produtos de metal não especificados anteriormente · 2610800 - Fabricação de componentes eletrônicos · 2621300 - Fabricação de equipamentos de informática · 2622100 - Fabricação de periféricos para equipamentos de informática · 2631100 - Fabricação de equipamentos transmissores de comunicação · 2632900 - Fabricação de aparelhos telefônicos e de outros equipamentos de comunicação · 2640000 - Fabricação de aparelhos de recepção · 2651500 - Fabricação de aparelhos e equipamentos de medida · 2652300 - Fabricação de cronômetros e relógios · 2660400 - Fabricação de aparelhos eletromédicos e eletroterapêuticos e equipamentos de irradiação · 2670101 - Fabricação de equipamentos e instrumentos ópticos · 2670102 - Fabricação de aparelhos fotográficos e cinematográficos · 2680900 - Fabricação de mídias virgens · 2710401 - Fabricação de geradores de corrente contínua e alternada · 2710402 - Fabricação de transformadores · 2710403 - Fabricação de motores elétricos · 2721000 - Fabricação de pilhas · 2722801 - Fabricação de baterias e acumuladores para veículos automotores · 2722802 - Recondicionamento de baterias e acumuladores para veículos automotores · 2731700 - Fabricação de aparelhos e equipamentos para distribuição e controle de energia elétrica · 2732500 - Fabricação de material elétrico para instalações em circuito de consumo · 2732500 - - Fabricação de material elétrico para instalações em circuito de consumo · 2733300 - Fabricação de fios · 2740601 - Fabricação de lâmpadas · 2740602 - Fabricação de luminárias e outros equipamentos de iluminação · 2740602 - - Fabricação de luminárias e outros equipamentos de iluminação · 2751100 - Fabricação de fogões · 2759701 - Fabricação de aparelhos elétricos de uso pessoal · 2759799 - Fabricação de outros aparelhos eletrodomésticos não especificados anteriormente · 2790201 - Fabricação de eletrodos · 2790202 - Fabricação de equipamentos para sinalização e alarme · 2790299 - Fabricação de outros equipamentos e aparelhos elétricos não especificados anteriormente · 2811900 - Fabricação de motores e turbinas · 2812700 - Fabricação de equipamentos hidráulicos e pneumáticos · 2813500 - Fabricação de válvulas · 2814301 - Fabricação de compressores para uso industrial · 2814302 - Fabricação de compressores para uso não industrial · 2815101 - Fabricação de rolamentos para fins industriais · 2815102 - Fabricação de equipamentos de transmissão para fins industriais · 2821601 - - Fabricação de fornos industriais · 2821601 - Fabricação de fornos industriais · 2821602 - Fabricação de estufas e fornos elétricos para fins industriais · 2822401 - Fabricação de máquinas · 2822402 - Fabricação de máquinas · 2823200 - Fabricação de máquinas e aparelhos de refrigeração e ventilação para uso industrial e comercial · 2824101 - Fabricação de aparelhos e equipamentos de ar condicionado para uso industrial · 2824102 - Fabricação de aparelhos e equipamentos de ar condicionado para uso não industrial · 2825900 - Fabricação de máquinas e equipamentos para saneamento básico e ambiental · 2829101 - Fabricação de máquinas de escrever · 2829199 - Fabricação de outras máquinas e equipamentos de uso geral não especificados anteriormente · 2831300 - Fabricação de tratores agrícolas · 2832100 - Fabricação de equipamentos para irrigação agrícola · 2833000 - Fabricação de máquinas e equipamentos para a agricultura e pecuária · 2840200 - Fabricação de máquinas-ferramenta · 2851800 - Fabricação de máquinas e equipamentos para a prospecção e extração de petróleo · 2852600 - Fabricação de outras máquinas e equipamentos para uso na extração mineral · 2853400 - Fabricação de tratores · 2854200 - Fabricação de máquinas e equipamentos para terraplenagem · 2861500 - Fabricação de máquinas para a indústria metalúrgica · 2862300 - Fabricação de máquinas e equipamentos para as indústrias de alimentos · 2863100 - Fabricação de máquinas e equipamentos para a indústria têxtil · 2864000 - Fabricação de máquinas e equipamentos para as indústrias do vestuário · 2865800 - Fabricação de máquinas e equipamentos para as indústrias de celulose · 2866600 - Fabricação de máquinas e equipamentos para a indústria do plástico · 2869100 - Fabricação de máquinas e equipamentos para uso industrial específico não especificados anteriormente · 2910701 - Fabricação de automóveis · 2910702 - Fabricação de chassis com motor para automóveis · 2910703 - Fabricação de motores para automóveis · 2920401 - Fabricação de caminhões e ônibus · 2920402 - Fabricação de motores para caminhões e ônibus · 2930101 - Fabricação de cabines · 2930102 - Fabricação de carrocerias para ônibus · 2930103 - Fabricação de cabines · 2941700 - Fabricação de peças e acessórios para o sistema motor de veículos automotores · 2942500 - Fabricação de peças e acessórios para os sistemas de marcha e transmissão de veículos automotores · 2943300 - Fabricação de peças e acessórios para o sistema de freios de veículos automotores · 2944100 - Fabricação de peças e acessórios para o sistema de direção e suspensão de veículos automotores · 2945000 - Fabricação de material elétrico e eletrônico para veículos automotores · 2949201 - Fabricação de bancos e estofados para veículos automotores · 2949299 - Fabricação de outras peças e acessórios para veículos automotores não especificadas anteriormente · 2950600 - Recondicionamento e recuperação de motores para veículos automotores · 3011301 - Construção de embarcações de grande porte · 3011302 - Construção de embarcações para uso comercial e para usos especiais · 3012100 - Construção de embarcações para esporte e lazer · 3031800 - Fabricação de locomotivas · 3032600 - Fabricação de peças e acessórios para veículos ferroviários · 3032600 - - Fabricação de peças e acessórios para veículos ferroviários · 3041500 - Fabricação de aeronaves · 3042300 - Fabricação de turbinas · 3050400 - Fabricação de veículos militares de combate · 3091101 - Fabricação de motocicletas · 3091102 - Fabricação de peças e acessórios para motocicletas · 3092000 - - Fabricação de bicicletas e triciclos não-motorizados · 3092000 - Fabricação de bicicletas e triciclos não motorizados · 3099700 - Fabricação de equipamentos de transporte não especificados anteriormente · 3101200 - Fabricação de móveis com predominância de madeira · 3102100 - Fabricação de móveis com predominância de metal · 3103900 - Fabricação de móveis de outros materiais · 3104700 - Fabricação de colchões · 3211601 - Lapidação de gemas · 3211602 - Fabricação de artefatos de joalheria e ourivesaria · 3211603 - Cunhagem de moedas e medalhas · 3212400 - Fabricação de bijuterias e artefatos semelhantes · 3220500 - Fabricação de instrumentos musicais · 3230200 - Fabricação de artefatos para pesca e esporte · 3240001 - Fabricação de jogos eletrônicos · 3240002 - Fabricação de mesas de bilhar · 3240003 - Fabricação de mesas de bilhar · 3240099 - Fabricação de outros brinquedos e jogos recreativos não especificados anteriormente · 3250701 - - Fabricação de instrumentos não-eletrônicos e utensílios para uso médico · 3250701 - Fabricação de instrumentos não eletrônicos e utensílios para uso médico · 3250702 - Fabricação de mobiliário para uso médico · 3250703 - Fabricação de aparelhos e utensílios para correção de defeitos físicos e aparelhos ortopédicos em geral sob encomenda · 3250704 - Fabricação de aparelhos e utensílios para correção de defeitos físicos e aparelhos ortopédicos em geral · 3250705 - Fabricação de materiais para medicina e odontologia · 3250706 - Serviços de prótese dentária · 3250707 - Fabricação de artigos ópticos · 3250709 - Serviço de laboratório óptico · 3291400 - Fabricação de escovas · 3292201 - Fabricação de roupas de proteção e segurança e resistentes a fogo · 3292202 - Fabricação de equipamentos e acessórios para segurança pessoal e profissional · 3299001 - Fabricação de guarda-chuvas e similares · 3299002 - Fabricação de canetas · 3299003 - Fabricação de letras · 3299004 - Fabricação de painéis e letreiros luminosos · 3299005 - Fabricação de aviamentos para costura · 3299006 - Fabricação de velas · 3299099 - Fabricação de produtos diversos não especificados anteriormente · 3299099 - - Fabricação de produtos diversos não especificados anteriormente · 3311200 - Manutenção e reparação de tanques · 3312102 - Manutenção e reparação de aparelhos e instrumentos de medida · 3312103 - Manutenção e reparação de aparelhos eletromédicos e eletroterapêuticos e equipamentos de irradiação · 3312104 - Manutenção e reparação de equipamentos e instrumentos ópticos · 3313901 - Manutenção e reparação de geradores · 3313902 - Manutenção e reparação de baterias e acumuladores elétricos · 3313999 - Manutenção e reparação de máquinas · 3314701 - Manutenção e reparação de máquinas motrizes não elétricas · 3314702 - Manutenção e reparação de equipamentos hidráulicos e pneumáticos · 3314703 - Manutenção e reparação de válvulas industriais · 3314704 - Manutenção e reparação de compressores · 3314705 - Manutenção e reparação de equipamentos de transmissão para fins industriais · 3314706 - Manutenção e reparação de máquinas · 3314707 - Manutenção e reparação de máquinas e aparelhos de refrigeração e ventilação para uso industrial e comercial · 3314708 - Manutenção e reparação de máquinas · 3314709 - Manutenção e reparação de máquinas de escrever · 3314710 - Manutenção e reparação de máquinas e equipamentos para uso geral não especificados anteriormente · 3314711 - Manutenção e reparação de máquinas e equipamentos para agricultura e pecuária · 3314712 - Manutenção e reparação de tratores agrícolas · 3314713 - Manutenção e reparação de máquinas-ferramenta · 3314714 - Manutenção e reparação de máquinas e equipamentos para a prospecção e extração de petróleo · 3314715 - Manutenção e reparação de máquinas e equipamentos para uso na extração mineral · 3314716 - Manutenção e reparação de tratores · 3314717 - Manutenção e reparação de máquinas e equipamentos de terraplenagem · 3314718 - Manutenção e reparação de máquinas para a indústria metalúrgica · 3314719 - Manutenção e reparação de máquinas e equipamentos para as indústrias de alimentos · 3314720 - Manutenção e reparação de máquinas e equipamentos para a indústria têxtil · 3314721 - Manutenção e reparação de máquinas e aparelhos para a indústria de celulose · 3314722 - Manutenção e reparação de máquinas e aparelhos para a indústria do plástico · 3314799 - Manutenção e reparação de outras máquinas e equipamentos para usos industriais não especificados anteriormente · 3315500 - Manutenção e reparação de veículos ferroviários · 3316301 - Manutenção e reparação de aeronaves · 3316302 - Manutenção de aeronaves na pista · 3317101 - - Manutenção e reparação de embarcações e estruturas flutuantes · 3319800 - Manutenção e reparação de equipamentos e produtos não especificados anteriormente · 3321000 - Instalação de máquinas e equipamentos industriais · 3321000 - - Instalação de máquinas e equipamentos industriais · 3329501 - Serviços de montagem de móveis de qualquer material · 3329599 - Instalação de outros equipamentos não especificados anteriormente · 3511501 - Geração de energia elétrica · 3511502 - Atividades de coordenação e controle da operação da geração e transmissão de energia elétrica · 3512300 - Transmissão de energia elétrica · 3513100 - Comércio atacadista de energia elétrica · 3514000 - Distribuição de energia elétrica · 3514000 - - Distribuição de energia elétrica · 3520401 - Produção de gás; processamento de gás natural · 3520402 - Distribuição de combustíveis gasosos por redes urbanas · 3530100 - Produção e distribuição de vapor · 3600601 - Captação · 3600602 - Distribuição de água por caminhões · 3600602 - - Distribuição de água por caminhões · 3701100 - Gestão de redes de esgoto · 3701100 - - Gestão de redes de esgoto · 3702900 - Atividades relacionadas a esgoto · 3811400 - - Coleta de resíduos não-perigosos · 3811400 - Coleta de resíduos não perigosos · 3812200 - Coleta de resíduos perigosos · 3821100 - - Tratamento e disposição de resíduos não-perigosos · 3821100 - Tratamento e disposição de resíduos não perigosos · 3822000 - Tratamento e disposição de resíduos perigosos · 3831901 - Recuperação de sucatas de alumínio · 3831999 - Recuperação de materiais metálicos · 3832700 - Recuperação de materiais plásticos · 3832700 - - Recuperação de materiais plásticos · 3839401 - Usinas de compostagem · 3839499 - Recuperação de materiais não especificados anteriormente · 3900500 - Descontaminação e outros serviços de gestão de resíduos · 4110700 - Incorporação de empreendimentos imobiliários · 4120400 - Construção de edifícios · 4211101 - Construção de rodovias e ferrovias · 4211102 - Pintura para sinalização em pistas rodoviárias e aeroportos · 4212000 - Construção de obras de arte especiais · 4213800 - Obras de urbanização - ruas · 4221901 - - Construção de barragens e represas para geração de energia elétrica · 4221901 - Construção de barragens e represas para geração de energia · 4221902 - Construção de estações e redes de distribuição de energia elétrica · 4221903 - Manutenção de redes de distribuição de energia elétrica · 4221904 - Construção de estações e redes de telecomunicações · 4221905 - Manutenção de estações e redes de telecomunicações · 4222701 - Construção de redes de abastecimento de água · 4222702 - Obras de irrigação · 4223500 - Construção de redes de transportes por dutos · 4291000 - Obras portuárias · 4292801 - Montagem de estruturas metálicas · 4292802 - Obras de montagem industrial · 4299501 - Construção de instalações esportivas e recreativas · 4299501 - - Construção de instalações esportivas e recreativas · 4299599 - Outras obras de engenharia civil não especificadas anteriormente · 4311801 - Demolição de edifícios e outras estruturas · 4311801 - - Demolição de edifícios e outras estruturas · 4311802 - Preparação de canteiro e limpeza de terreno · 4312600 - Perfurações e sondagens · 4313400 - Obras de terraplenagem · 4319300 - Serviços de preparação do terreno não especificados anteriormente · 4319300 - - Serviços de preparação do terreno não especificados anteriormente · 4321500 - Instalação e manutenção elétrica · 4322301 - Instalações hidráulicas · 4322302 - Instalação e manutenção de sistemas centrais de ar condicionado · 4322303 - Instalações de sistema de prevenção contra incêndio · 4329101 - Instalação de painéis publicitários · 4329102 - Instalação de equipamentos para orientação à navegação marítima · 4329103 - Instalação · 4329104 - Montagem e instalação de sistemas e equipamentos de iluminação e sinalização em vias públicas · 4329105 - Tratamentos térmicos · 4329199 - Outras obras de instalações em construções não especificadas anteriormente · 4330401 - Impermeabilização em obras de engenharia civil · 4330402 - Instalação de portas · 4330403 - Obras de acabamento em gesso e estuque · 4330403 - - Obras de acabamento em gesso e estuque · 4330404 - Serviços de pintura de edifícios em geral · 4330405 - Aplicação de revestimentos e de resinas em interiores e exteriores · 4330499 - Outras obras de acabamento da construção · 4391600 - Obras de fundações · 4399101 - Administração de obras · 4399102 - Montagem e desmontagem de andaimes e outras estruturas temporárias · 4399103 - Obras de alvenaria · 4399104 - Serviços de operação e fornecimento de equipamentos para transporte e elevação de cargas e pessoas para uso em obras · 4399105 - Perfuração e construção de poços de água · 4399199 - Serviços especializados para construção não especificados anteriormente · 4511101 - Comércio a varejo de automóveis · 4511102 - Comércio a varejo de automóveis · 4511103 - Comércio por atacado de automóveis · 4511104 - Comércio por atacado de caminhões novos e usados · 4511105 - Comércio por atacado de reboques e semireboques novos e usados · 4511106 - Comércio por atacado de ônibus e micro-ônibus novos e usados · 4512901 - Representantes comerciais e agentes do comércio de veículos automotores · 4512902 - Comércio sob consignação de veículos automotores · 4520001 - Serviços de manutenção e reparação mecânica de veículos automotores · 4520002 - Serviços de lanternagem ou funilaria e pintura de veículos automotores · 4520003 - Serviços de manutenção e reparação elétrica de veículos automotores · 4520004 - Serviços de alinhamento e balanceamento de veículos automotores · 4520005 - Serviços de lavagem · 4520006 - Serviços de borracharia para veículos automotores · 4520007 - Serviços de instalação · 4520008 - Serviços de capotaria · 4530701 - Comércio por atacado de peças e acessórios novos para veículos automotores · 4530702 - Comércio por atacado de pneumáticos e câmaras-de-ar · 4530703 - Comércio a varejo de peças e acessórios novos para veículos automotores · 4530704 - Comércio a varejo de peças e acessórios usados para veículos automotores · 4530705 - Comércio a varejo de pneumáticos e câmaras-de-ar · 4530706 - Representantes comerciais e agentes do comércio de peças e acessórios novos e usados para veículos automotores · 4541201 - Comércio por atacado de motocicletas e motonetas · 4541202 - Comércio por atacado de peças e acessórios para motocicletas e motonetas · 4541203 - Comércio a varejo de motocicletas e motonetas novas · 4541204 - Comércio a varejo de motocicletas e motonetas usadas · 4541205 - - Comércio a varejo de peças e acessórios para motocicletas e motonetas · 4541206 - Comércio a varejo de peças e acessórios novos para motocicletas e motonetas · 4541207 - Comércio a varejo de peças e acessórios usados para motocicletas e motonetas · 4542101 - Representantes comerciais e agentes do comércio de motocicletas e motonetas · 4542102 - Comércio sob consignação de motocicletas e motonetas · 4543900 - Manutenção e reparação de motocicletas e motonetas · 4543900 - - Manutenção e reparação de motocicletas e motonetas · 4611700 - Representantes comerciais e agentes do comércio de matérias-primas agrícolas e animais vivos · 4612500 - Representantes comerciais e agentes do comércio de combustíveis · 4613300 - Representantes comerciais e agentes do comércio de madeira · 4614100 - Representantes comerciais e agentes do comércio de máquinas · 4615000 - Representantes comerciais e agentes do comércio de eletrodomésticos · 4616800 - Representantes comerciais e agentes do comércio de têxteis · 4617600 - Representantes comerciais e agentes do comércio de produtos alimentícios · 4618401 - Representantes comerciais e agentes do comércio de medicamentos · 4618402 - Representantes comerciais e agentes do comércio de instrumentos e materiais odonto-médico-hospitalares · 4618403 - Representantes comerciais e agentes do comércio de jornais · 4618499 - Outros representantes comerciais e agentes do comércio especializado em produtos não especificados anteriormente · 4618499 - - Outros representantes comerciais e agentes do comércio especializado em produtos não especificados anteriormente · 4619200 - Representantes comerciais e agentes do comércio de mercadorias em geral não especializado · 4619200 - - Representantes comerciais e agentes do comércio de mercadorias em geral não especializado · 4621400 - Comércio atacadista de café em grão · 4622200 - Comércio atacadista de soja · 4623101 - Comércio atacadista de animais vivos · 4623102 - Comércio atacadista de couros · 4623103 - Comércio atacadista de algodão · 4623104 - Comércio atacadista de fumo em folha não beneficiado · 4623105 - Comércio atacadista de cacau · 4623106 - Comércio atacadista de sementes · 4623107 - Comércio atacadista de sisal · 4623108 - Comércio atacadista de matérias-primas agrícolas com atividade de fracionamento e acondicionamento associada · 4623109 - Comércio atacadista de alimentos para animais · 4623109 - - Comércio atacadista de alimentos para animais · 4623199 - Comércio atacadista de matérias-primas agrícolas não especificadas anteriormente · 4631100 - Comércio atacadista de leite e laticínios · 4632001 - Comércio atacadista de cereais e leguminosas beneficiados · 4632002 - Comércio atacadista de farinhas · 4632003 - Comércio atacadista de cereais e leguminosas beneficiados · 4633801 - Comércio atacadista de frutas · 4633802 - Comércio atacadista de aves vivas e ovos · 4633803 - Comércio atacadista de coelhos e outros pequenos animais vivos para alimentação · 4634601 - Comércio atacadista de carnes bovinas e suínas e derivados · 4634602 - Comércio atacadista de aves abatidas e derivados · 4634603 - Comércio atacadista de pescados e frutos do mar · 4634699 - Comércio atacadista de carnes e derivados de outros animais · 4635401 - Comércio atacadista de água mineral · 4635402 - Comércio atacadista de cerveja · 4635403 - Comércio atacadista de bebidas com atividade de fracionamento e acondicionamento associada · 4635499 - Comércio atacadista de bebidas não especificadas anteriormente · 4636201 - Comércio atacadista de fumo beneficiado · 4636202 - Comércio atacadista de cigarros · 4637101 - Comércio atacadista de café torrado · 4637102 - Comércio atacadista de açúcar · 4637103 - Comércio atacadista de óleos e gorduras · 4637104 - Comércio atacadista de pães · 4637105 - Comércio atacadista de massas alimentícias · 4637106 - Comércio atacadista de sorvetes · 4637107 - Comércio atacadista de chocolates · 4637199 - Comércio atacadista especializado em outros produtos alimentícios não especificados anteriormente · 4639701 - Comércio atacadista de produtos alimentícios em geral · 4639701 - - Comércio atacadista de produtos alimentícios em geral · 4639702 - Comércio atacadista de produtos alimentícios em geral · 4641901 - Comércio atacadista de tecidos · 4641902 - Comércio atacadista de artigos de cama · 4641903 - Comércio atacadista de artigos de armarinho · 4642701 - Comércio atacadista de artigos do vestuário e acessórios · 4642702 - Comércio atacadista de roupas e acessórios para uso profissional e de segurança do trabalho · 4642702 - - Comércio atacadista de roupas e acessórios para uso profissional e de segurança do trabalho · 4643501 - Comércio atacadista de calçados · 4643502 - Comércio atacadista de bolsas · 4644301 - Comércio atacadista de medicamentos e drogas de uso humano · 4644302 - Comércio atacadista de medicamentos e drogas de uso veterinário · 4645101 - Comércio atacadista de instrumentos e materiais para uso médico · 4645102 - Comércio atacadista de próteses e artigos de ortopedia · 4645103 - Comércio atacadista de produtos odontológicos · 4646001 - Comércio atacadista de cosméticos e produtos de perfumaria · 4646002 - Comércio atacadista de produtos de higiene pessoal · 4647801 - Comércio atacadista de artigos de escritório e de papelaria · 4647802 - Comércio atacadista de livros · 4649401 - Comércio atacadista de equipamentos elétricos de uso pessoal e doméstico · 4649402 - Comércio atacadista de aparelhos eletrônicos de uso pessoal e doméstico · 4649403 - Comércio atacadista de bicicletas · 4649404 - Comércio atacadista de móveis e artigos de colchoaria · 4649405 - Comércio atacadista de artigos de tapeçaria; persianas e cortinas · 4649406 - Comércio atacadista de lustres · 4649407 - Comércio atacadista de filmes · 4649408 - Comércio atacadista de produtos de higiene · 4649409 - Comércio atacadista de produtos de higiene · 4649410 - Comércio atacadista de jóias · 4649499 - Comércio atacadista de outros equipamentos e artigos de uso pessoal e doméstico não especificados anteriormente · 4649499 - - Comércio atacadista de outros equipamentos e artigos de uso pessoal e doméstico não especificados anteriormente · 4651601 - Comércio atacadista de equipamentos de informática · 4651602 - Comércio atacadista de suprimentos para informática · 4651602 - - Comércio atacadista de suprimentos para informática · 4652400 - Comércio atacadista de componentes eletrônicos e equipamentos de telefonia e comunicação · 4661300 - Comércio atacadista de máquinas · 4662100 - Comércio atacadista de máquinas · 4663000 - Comércio atacadista de máquinas e equipamentos para uso industrial; partes e peças · 4664800 - Comércio atacadista de máquinas · 4665600 - Comércio atacadista de máquinas e equipamentos para uso comercial; partes e peças · 4669901 - Comércio atacadista de bombas e compressores; partes e peças · 4669999 - Comércio atacadista de outras máquinas e equipamentos não especificados anteriormente; partes e peças · 4671100 - Comércio atacadista de madeira e produtos derivados · 4672900 - Comércio atacadista de ferragens e ferramentas · 4672900 - - Comércio atacadista de ferragens e ferramentas · 4673700 - Comércio atacadista de material elétrico · 4674500 - Comércio atacadista de cimento · 4679601 - Comércio atacadista de tintas · 4679602 - Comércio atacadista de mármores e granitos · 4679603 - Comércio atacadista de vidros · 4679604 - Comércio atacadista especializado de materiais de construção não especificados anteriormente · 4679699 - Comércio atacadista de materiais de construção em geral · 4679699 - - Comércio atacadista de materiais de construção em geral · 4681801 - Comércio atacadista de álcool carburante · 4681802 - Comércio atacadista de combustíveis realizado por transportador retalhista (TRR) · 4681803 - Comércio atacadista de combustíveis de origem vegetal · 4681804 - Comércio atacadista de combustíveis de origem mineral em bruto · 4681805 - Comércio atacadista de lubrificantes · 4682600 - Comércio atacadista de gás liquefeito de petróleo (GLP) · 4683400 - Comércio atacadista de defensivos agrícolas · 4684201 - Comércio atacadista de resinas e elastômeros · 4684202 - Comércio atacadista de solventes · 4684299 - Comércio atacadista de outros produtos químicos e petroquímicos não especificados anteriormente · 4685100 - Comércio atacadista de produtos siderúrgicos e metalúrgicos · 4686901 - Comércio atacadista de papel e papelão em bruto · 4686902 - Comércio atacadista de embalagens · 4687701 - Comércio atacadista de resíduos de papel e papelão · 4687702 - - Comércio atacadista de resíduos e sucatas não-metálicos · 4687702 - Comércio atacadista de resíduos e sucatas não metálicos · 4687703 - Comércio atacadista de resíduos e sucatas metálicos · 4689301 - Comércio atacadista de produtos da extração mineral · 4689302 - Comércio atacadista de fios e fibras beneficiados · 4689399 - Comércio atacadista especializado em outros produtos intermediários não especificados anteriormente · 4691500 - Comércio atacadista de mercadorias em geral · 4692300 - Comércio atacadista de mercadorias em geral · 4693100 - Comércio atacadista de mercadorias em geral · 4711301 - Comércio varejista de mercadorias em geral · 4711302 - Comércio varejista de mercadorias em geral · 4712100 - Comércio varejista de mercadorias em geral · 4713001 - Lojas de departamentos ou magazines · 4713002 - Lojas de variedades · 4713004 - Lojas de departamentos ou magazines · 4713005 - Lojas francas (Duty Free) de aeroportos · 4721102 - Padaria e confeitaria com predominância de revenda · 4721103 - Comércio varejista de laticínios e frios · 4721104 - Comércio varejista de doces · 4722901 - Comércio varejista de carnes - açougues · 4722902 - Peixaria · 4723700 - Comércio varejista de bebidas · 4724500 - Comércio varejista de hortifrutigranjeiros · 4729601 - Tabacaria · 4729602 - Comércio varejista de mercadorias em lojas de conveniência · 4729699 - Comércio varejista de produtos alimentícios em geral ou especializado em produtos alimentícios não especificados anteriormente · 4731800 - Comércio varejista de combustíveis para veículos automotores · 4732600 - Comércio varejista de lubrificantes · 4732600 - - Comércio varejista de lubrificantes · 4741500 - Comércio varejista de tintas e materiais para pintura · 4742300 - Comércio varejista de material elétrico · 4743100 - Comércio varejista de vidros · 4744001 - Comércio varejista de ferragens e ferramentas · 4744002 - Comércio varejista de madeira e artefatos · 4744003 - Comércio varejista de materiais hidráulicos · 4744004 - Comércio varejista de cal · 4744005 - Comércio varejista de materiais de construção não especificados anteriormente · 4744006 - Comércio varejista de pedras para revestimento · 4744099 - Comércio varejista de materiais de construção em geral · 4744099 - - Comércio varejista de materiais de construção em geral · 4751201 - Comércio varejista especializado de equipamentos e suprimentos de informática · 4751202 - Recarga de cartuchos para equipamentos de informática · 4752100 - Comércio varejista especializado de equipamentos de telefonia e comunicação · 4752100 - - Comércio varejista especializado de equipamentos de telefonia e comunicação · 4753900 - Comércio varejista especializado de eletrodomésticos e equipamentos de áudio e vídeo · 4754701 - Comércio varejista de móveis · 4754702 - Comércio varejista de artigos de colchoaria · 4754703 - Comércio varejista de artigos de iluminação · 4754703 - - Comércio varejista de artigos de iluminação · 4755501 - Comércio varejista de tecidos · 4755502 - Comercio varejista de artigos de armarinho · 4755503 - Comercio varejista de artigos de cama · 4756300 - Comércio varejista especializado de instrumentos musicais e acessórios · 4757100 - Comércio varejista especializado de peças e acessórios para aparelhos eletroeletrônicos para uso doméstico · 4759801 - Comércio varejista de artigos de tapeçaria · 4759899 - - Comércio varejista de outros artigos de uso pessoal e doméstico não especificados anteriormente · 4759899 - Comércio varejista de outros artigos de uso doméstico não especificados anteriormente · 4761001 - Comércio varejista de livros · 4761002 - Comércio varejista de jornais e revistas · 4761003 - Comércio varejista de artigos de papelaria · 4762800 - Comércio varejista de discos · 4763601 - Comércio varejista de brinquedos e artigos recreativos · 4763601 - - Comércio varejista de brinquedos e artigos recreativos · 4763602 - Comércio varejista de artigos esportivos · 4763603 - Comércio varejista de bicicletas e triciclos; peças e acessórios · 4763604 - Comércio varejista de artigos de caça · 4763605 - Comércio varejista de embarcações e outros veículos recreativos; peças e acessórios · 4771701 - Comércio varejista de produtos farmacêuticos · 4771702 - Comércio varejista de produtos farmacêuticos · 4771703 - Comércio varejista de produtos farmacêuticos homeopáticos · 4771704 - Comércio varejista de medicamentos veterinários · 4771704 - - Comércio varejista de medicamentos veterinários · 4772500 - Comércio varejista de cosméticos · 4773300 - Comércio varejista de artigos médicos e ortopédicos · 4774100 - Comércio varejista de artigos de óptica · 4781400 - Comércio varejista de artigos do vestuário e acessórios · 4782201 - Comércio varejista de calçados · 4782202 - Comércio varejista de artigos de viagem · 4783101 - Comércio varejista de artigos de joalheria · 4783102 - Comércio varejista de artigos de relojoaria · 4784900 - Comércio varejista de gás liqüefeito de petróleo (GLP) · 4785701 - Comércio varejista de antiguidades · 4785799 - Comércio varejista de outros artigos usados · 4789001 - Comércio varejista de suvenires · 4789002 - Comércio varejista de plantas e flores naturais · 4789003 - Comércio varejista de objetos de arte · 4789004 - Comércio varejista de animais vivos e de artigos e alimentos para animais de estimação · 4789005 - Comércio varejista de produtos saneantes domissanitários · 4789006 - Comércio varejista de fogos de artifício e artigos pirotécnicos · 4789007 - Comércio varejista de equipamentos para escritório · 4789008 - Comércio varejista de artigos fotográficos e para filmagem · 4789009 - Comércio varejista de armas e munições · 4789099 - Comércio varejista de outros produtos não especificados anteriormente · 4789099 - - Comércio varejista de outros produtos não especificados anteriormente · 4911600 - Transporte ferroviário de carga · 4912401 - Transporte ferroviário de passageiros intermunicipal e interestadual · 4912402 - Transporte ferroviário de passageiros municipal e em região metropolitana · 4912403 - Transporte metroviário · 4921301 - Transporte rodoviário coletivo de passageiros · 4921302 - Transporte rodoviário coletivo de passageiros · 4922101 - Transporte rodoviário coletivo de passageiros · 4922102 - Transporte rodoviário coletivo de passageiros · 4922103 - Transporte rodoviário coletivo de passageiros · 4923001 - Serviço de táxi · 4923002 - Serviço de transporte de passageiros - locação de automóveis com motorista · 4924800 - Transporte escolar · 4929901 - Transporte rodoviário coletivo de passageiros · 4929902 - Transporte rodoviário coletivo de passageiros · 4929903 - Organização de excursões em veículos rodoviários próprios · 4929904 - Organização de excursões em veículos rodoviários próprios · 4929999 - Outros transportes rodoviários de passageiros não especificados anteriormente · 4930201 - Transporte rodoviário de carga · 4930202 - Transporte rodoviário de carga · 4930203 - Transporte rodoviário de produtos perigosos · 4930204 - Transporte rodoviário de mudanças · 4940000 - Transporte dutoviário · 4950700 - Trens turísticos · 5011401 - Transporte marítimo de cabotagem - Carga · 5011402 - Transporte marítimo de cabotagem - Passageiros · 5012201 - Transporte marítimo de longo curso - Carga · 5012202 - Transporte marítimo de longo curso - Passageiros · 5021101 - Transporte por navegação interior de carga · 5021102 - Transporte por navegação interior de carga · 5022001 - Transporte por navegação interior de passageiros em linhas regulares · 5022002 - Transporte por navegação interior de passageiros em linhas regulares · 5030101 - Navegação de apoio marítimo · 5030102 - Navegação de apoio portuário · 5030103 - Serviço de rebocadores e empurradores · 5091201 - Transporte por navegação de travessia · 5091202 - Transporte por navegação de travessia · 5099801 - Transporte aquaviário para passeios turísticos · 5099899 - Outros transportes aquaviários não especificados anteriormente · 5111100 - Transporte aéreo de passageiros regular · 5112901 - Serviço de táxi aéreo e locação de aeronaves com tripulação · 5112999 - Outros serviços de transporte aéreo de passageiros não regular · 5120000 - Transporte aéreo de carga · 5130700 - Transporte espacial · 5211701 - Armazéns gerais - emissão de warrant · 5211702 - Guarda-móveis · 5211702 - - Guarda-móveis · 5211799 - Depósitos de mercadorias para terceiros · 5212500 - Carga e descarga · 5221400 - Concessionárias de rodovias · 5222200 - Terminais rodoviários e ferroviários · 5223100 - Estacionamento de veículos · 5229001 - Serviços de apoio ao transporte por táxi · 5229002 - Serviços de reboque de veículos · 5229099 - Outras atividades auxiliares dos transportes terrestres não especificadas anteriormente · 5231101 - - Administração da infra-estrutura portuária · 5231101 - Administração da infraestrutura portuária · 5231102 - Operações de terminais · 5231102 - Atividades do Operador Portuário · 5231103 - Gestão de terminais aquaviários · 5232000 - Atividades de agenciamento marítimo · 5239701 - Serviços de praticagem · 5239799 - Atividades auxiliares dos transportes aquaviários não especificadas anteriormente · 5240101 - Operação dos aeroportos e campos de aterrissagem · 5240199 - Atividades auxiliares dos transportes aéreos · 5250801 - Comissaria de despachos · 5250802 - Atividades de despachantes aduaneiros · 5250803 - Agenciamento de cargas · 5250804 - Organização logística do transporte de carga · 5250804 - - Organização logística do transporte de carga · 5250805 - Operador de transporte multimodal - OTM · 5310501 - Atividades do Correio Nacional · 5310502 - - Atividades de franqueadas do Correio Nacional · 5310502 - Atividades de franqueadas e permissionárias do Correio Nacional · 5320201 - Serviços de malote não realizados pelo Correio Nacional · 5320202 - Serviços de entrega rápida · 5510801 - Hotéis · 5510802 - Apart-hotéis · 5510803 - Motéis · 5590601 - Albergues · 5590602 - Campings · 5590603 - Pensões (alojamento) · 5590699 - Outros alojamentos não especificados anteriormente · 5611201 - Restaurantes e similares · 5611202 - Bares e outros estabelecimentos especializados em servir bebidas · 5611203 - Lanchonetes · 5611204 - Bares e outros estabelecimentos especializados em servir bebidas · 5611205 - Bares e outros estabelecimentos especializados em servir bebidas · 5612100 - Serviços ambulantes de alimentação · 5620101 - Fornecimento de alimentos preparados preponderantemente para empresas · 5620102 - Serviços de alimentação para eventos e recepções - bufê · 5620103 - Cantinas - serviços de alimentação privativos · 5620104 - Fornecimento de alimentos preparados preponderantemente para consumo domiciliar · 5811500 - Edição de livros · 5812301 - Edição de jornais diários · 5812302 - Edição de jornais não diários · 5813100 - Edição de revistas · 5813100 - - Edição de revistas · 5819100 - Edição de cadastros · 5821200 - Edição integrada à impressão de livros · 5822101 - Edição integrada à impressão de jornais diários · 5822102 - Edição integrada à impressão de jornais não diários · 5823900 - Edição integrada à impressão de revistas · 5829800 - Edição integrada à impressão de cadastros · 5911101 - Estúdios cinematográficos · 5911102 - Produção de filmes para publicidade · 5911102 - - Produção de filmes para publicidade · 5911199 - Atividades de produção cinematográfica · 5912001 - Serviços de dublagem · 5912002 - Serviços de mixagem sonora em produção audiovisual · 5912099 - Atividades de pós-produção cinematográfica · 5913800 - Distribuição cinematográfica · 5914600 - Atividades de exibição cinematográfica · 5920100 - Atividades de gravação de som e de edição de música · 600001 - - Extração de petróleo e gás natural · 6010100 - Atividades de rádio · 6021700 - Atividades de televisão aberta · 6022501 - Programadoras · 6022502 - Atividades relacionadas à televisão por assinatura · 6110801 - Serviços de telefonia fixa comutada - STFC · 6110802 - Serviços de redes de transporte de telecomunicações - SRTT · 6110803 - Serviços de comunicação multimídia - SCM · 6110899 - Serviços de telecomunicações por fio não especificados anteriormente · 6120501 - Telefonia móvel celular · 6120502 - Serviço móvel especializado - SME · 6120599 - Serviços de telecomunicações sem fio não especificados anteriormente · 6130200 - Telecomunicações por satélite · 6141800 - Operadoras de televisão por assinatura por cabo · 6142600 - Operadoras de televisão por assinatura por micro-ondas · 6143400 - Operadoras de televisão por assinatura por satélite · 6190601 - Provedores de acesso às redes de comunicações · 6190602 - Provedores de voz sobre protocolo Internet - VOIP · 6190699 - Outras atividades de telecomunicações não especificadas anteriormente · 6201501 - Desenvolvimento de programas de computador sob encomenda · 6201502 - Web desing · 6202300 - Desenvolvimento e licenciamento de programas de computador customizáveis · 6203100 - Desenvolvimento e licenciamento de programas de computador não-customizáveis · 6203100 - Desenvolvimento e licenciamento de programas de computador não customizáveis · 6204000 - Consultoria em tecnologia da informação · 6209100 - Suporte técnico · 6311900 - Tratamento de dados · 6319400 - Portais · 6391700 - Agências de notícias · 6399200 - Outras atividades de prestação de serviços de informação não especificadas anteriormente · 6410700 - Banco Central · 6421200 - Bancos comerciais · 6422100 - Bancos múltiplos · 6423900 - Caixas econômicas · 6424701 - Bancos cooperativos · 6424702 - Cooperativas centrais de crédito · 6424703 - Cooperativas de crédito mútuo · 6424704 - Cooperativas de crédito rural · 6431000 - Bancos múltiplos · 6432800 - Bancos de investimento · 6433600 - Bancos de desenvolvimento · 6434400 - Agências de fomento · 6435201 - Sociedades de crédito imobiliário · 6435202 - Associações de poupança e empréstimo · 6435203 - Companhias hipotecárias · 6436100 - Sociedades de crédito · 6437900 - Sociedades de crédito ao microempreendedor · 6438701 - Bancos de câmbio · 6438799 - Outras instituições de intermediação não monetária não especificadas anteriormente · 6440900 - Arrendamento mercantil · 6450600 - Sociedades de capitalização · 6461100 - Holdings de instituições financeiras · 6462000 - Holdings de instituições não-financeiras · 6462000 - Holdings de instituições não financeiras · 6463800 - Outras sociedades de participação · 6470101 - Fundos de investimento · 6470102 - Fundos de investimento previdenciários · 6470103 - Fundos de investimento imobiliários · 6491300 - Sociedades de fomento mercantil - factoring · 6492100 - Securitização de créditos · 6493000 - Administração de consórcios para aquisição de bens e direitos · 6499901 - Clubes de investimento · 6499902 - Sociedades de investimento · 6499903 - Fundo garantidor de crédito · 6499904 - Caixas de financiamento de corporações · 6499905 - Concessão de crédito pelas OSCIP · 6499999 - Outras atividades de serviços financeiros não especificadas anteriormente · 6511101 - Sociedade seguradora de seguros vida · 6511102 - Planos de auxílio-funeral · 6512000 - Seguros não-vida · 6512000 - Sociedade seguradora de seguros não vida · 6520100 - Sociedade seguradora de seguros-saúde · 6530800 - Resseguros · 6541300 - Previdência complementar fechada · 6542100 - Previdência complementar aberta · 6550200 - Planos de saúde · 6611801 - Bolsa de valores · 6611802 - Bolsa de mercadorias · 6611803 - Bolsa de mercadorias e futuros · 6611804 - Administração de mercados de balcão organizados · 6612601 - Corretoras de títulos e valores mobiliários · 6612602 - Distribuidoras de títulos e valores mobiliários · 6612603 - Corretoras de câmbio · 6612604 - Corretoras de contratos de mercadorias · 6612605 - Agentes de investimentos em aplicações financeiras · 6613400 - Administração de cartões de crédito · 6619301 - Serviços de liquidação e custódia · 6619302 - Correspondentes de instituições financeiras · 6619303 - Representações de bancos estrangeiros · 6619304 - Caixas eletrônicos · 6619305 - Operadoras de cartões de débito · 6619399 - Outras atividades auxiliares dos serviços financeiros não especificadas anteriormente · 6621501 - Peritos e avaliadores de seguros · 6621502 - Auditoria e consultoria atuarial · 6622300 - Corretores e agentes de seguros · 6629100 - Atividades auxiliares dos seguros · 6630400 - Atividades de administração de fundos por contrato ou comissão · 6810201 - Compra e venda de imóveis próprios · 6810202 - Aluguel de imóveis próprios · 6810203 - Loteamento de imóveis próprios · 6821801 - Corretagem na compra e venda e avaliação de imóveis · 6821802 - Corretagem no aluguel de imóveis · 6822600 - Gestão e administração da propriedade imobiliária · 6911701 - Serviços advocatícios · 6911702 - Atividades auxiliares da justiça · 6911703 - Agente de propriedade industrial · 6912500 - Cartórios · 6920601 - Atividades de contabilidade · 6920602 - Atividades de consultoria e auditoria contábil e tributária · 7020400 - Atividades de consultoria em gestão empresarial · 7111100 - Serviços de arquitetura · 7112000 - Serviços de engenharia · 7119701 - Serviços de cartografia · 7119702 - Atividades de estudos geológicos · 7119703 - Serviços de desenho técnico relacionados à arquitetura e engenharia · 7119704 - Serviços de perícia técnica relacionados à segurança do trabalho · 7119799 - Atividades técnicas relacionadas à engenharia e arquitetura não especificadas anteriormente · 7119799 - - Atividades técnicas relacionadas à engenharia e arquitetura não especificadas anteriormente · 7120100 - Testes e análises técnicas · 7210000 - Pesquisa e desenvolvimento experimental em ciências físicas e naturais · 7220700 - Pesquisa e desenvolvimento experimental em ciências sociais e humanas · 729404 - - Extração de minérios de cobre · 7311400 - Agências de publicidade · 7312200 - Agenciamento de espaços para publicidade · 7319001 - Criação de estandes para feiras e exposições · 7319002 - Promoção de vendas · 7319003 - Marketing direto · 7319004 - Consultoria em publicidade · 7319099 - Outras atividades de publicidade não especificadas anteriormente · 7319099 - - Outras atividades de publicidade não especificadas anteriormente · 7320300 - Pesquisas de mercado e de opinião pública · 7320300 - - Pesquisas de mercado e de opinião pública · 7410202 - Design de interiores · 7410203 - - Design de produto · 7410203 - Desing de produto · 7410299 - Atividades de desing não especificadas anteriormente · 7420001 - Atividades de produção de fotografias · 7420002 - Atividades de produção de fotografias aéreas e submarinas · 7420003 - Laboratórios fotográficos · 7420004 - Filmagem de festas e eventos · 7420005 - Serviços de microfilmagem · 7490101 - Serviços de tradução · 7490102 - Escafandria e mergulho · 7490103 - Serviços de agronomia e de consultoria às atividades agrícolas e pecuárias · 7490104 - Atividades de intermediação e agenciamento de serviços e negócios em geral · 7490105 - Agenciamento de profissionais para atividades esportivas · 7490199 - Outras atividades profissionais · 7500100 - Atividades veterinárias · 7711000 - Locação de automóveis sem condutor · 7719501 - Locação de embarcações sem tripulação · 7719502 - Locação de aeronaves sem tripulação · 7719599 - Locação de outros meios de transporte não especificados anteriormente · 7721700 - Aluguel de equipamentos recreativos e esportivos · 7722500 - Aluguel de fitas de vídeo · 7723300 - Aluguel de objetos do vestuário · 7729201 - Aluguel de aparelhos de jogos eletrônicos · 7729202 - Aluguel de móveis · 7729203 - Aluguel de material médico · 7729299 - Aluguel de outros objetos pessoais e domésticos não especificados anteriormente · 7731400 - Aluguel de máquinas e equipamentos agrícolas sem operador · 7732201 - Aluguel de máquinas e equipamentos para construção sem operador · 7732202 - Aluguel de andaimes · 7733100 - Aluguel de máquinas e equipamentos para escritório · 7733100 - - Aluguel de máquinas e equipamentos para escritórios · 7739001 - Aluguel de máquinas e equipamentos para extração de minérios e petróleo · 7739002 - Aluguel de equipamentos científicos · 7739003 - Aluguel de palcos · 7739099 - Aluguel de outras máquinas e equipamentos comerciais e industriais não especificados anteriormente · 7740300 - - Gestão de ativos intangíveis não-financeiros · 7740300 - Gestão de ativos intangíveis não financeiros · 7810800 - Seleção e agenciamento de mão-de-obra · 7810800 - Seleção e agenciamento de mão de obra · 7820500 - - Locação de mão-de-obra temporária · 7820500 - Locação de mão de obra temporária · 7830200 - Fornecimento e gestão de recursos humanos para terceiros · 7911200 - Agências de viagens · 7912100 - Operadores turísticos · 7990200 - Serviços de reservas e outros serviços de turismo não especificados anteriormente · 8011101 - Atividades de vigilância e segurança privada · 8011102 - Serviços de adestramento de cães de guarda · 8012900 - Atividades de transporte de valores · 8020001 - Atividades de monitoramento de sistemas de segurança eletrônico · 8020001 - - Atividades de monitoramento de sistemas de segurança eletrônico · 8020002 - Outras atividades de serviços de segurança · 8030700 - Atividades de investigação particular · 8111700 - Serviços combinados para apoio a edifícios · 8112500 - Condomínios prediais · 8121400 - Limpeza em prédios e em domicílios · 8122200 - Imunização e controle de pragas urbanas · 8129000 - Atividades de limpeza não especificadas anteriormente · 8130300 - Atividades paisagísticas · 8211300 - Serviços combinados de escritório e apoio administrativo · 8219901 - Fotocópias · 8219999 - Preparação de documentos e serviços especializados de apoio administrativo não especificados anteriormente · 8220200 - Atividades de teleatendimento · 8230001 - Serviços de organização de feiras · 8230002 - Casas de festas e eventos · 8291100 - - Atividades de cobranças e informações cadastrais · 8291100 - Atividades de cobrança e informações cadastrais · 8292000 - Envasamento e empacotamento sob contrato · 8299701 - Medição de consumo de energia elétrica · 8299702 - Emissão de vales-alimentação · 8299703 - Serviços de gravação de carimbos · 8299704 - Leiloeiros independentes · 8299705 - Serviços de levantamento de fundos sob contrato · 8299706 - Casas lotéricas · 8299707 - Salas de acesso à Internet · 8299799 - Outras atividades de serviços prestados principalmente às empresas não especificadas anteriormente · 8299799 - - Outras atividades de serviços prestados principalmente às empresas não especificadas anteriormente · 8411600 - Administração pública em geral · 8412400 - Regulação das atividades de saúde · 8413200 - Regulação das atividades econômicas · 8421300 - Relações exteriores · 8422100 - Defesa · 8422100 - - Defesa · 8423000 - Justiça · 8424800 - Segurança e ordem pública · 8425600 - Defesa Civil · 8430200 - Seguridade social obrigatória · 8511200 - Educação infantil - creche · 8512100 - Educação infantil - pré-escola · 8513900 - Ensino fundamental · 8520100 - Ensino médio · 8531700 - Educação superior - graduação · 8532500 - Educação superior - graduação e pós-graduação · 8533300 - Educação superior - pós-graduação e extensão · 8541400 - Educação profissional de nível técnico · 8541400 - - Educação profissional de nível técnico · 8542200 - Educação profissional de nível tecnológico · 8550301 - Administração de caixas escolares · 8550302 - Atividades de apoio à educação · 8591100 - Ensino de esportes · 8592901 - Ensino de dança · 8592902 - Ensino de artes cênicas · 8592903 - Ensino de música · 8592999 - Ensino de arte e cultura não especificado anteriormente · 8593700 - Ensino de idiomas · 8599601 - Formação de condutores · 8599602 - Cursos de pilotagem · 8599603 - Treinamento em informática · 8599604 - Treinamento em desenvolvimento profissional e gerencial · 8599605 - Cursos preparatórios para concursos · 8599699 - Outras atividades de ensino não especificadas anteriormente · 8610101 - Atividades de atendimento hospitalar · 8610102 - Atividades de atendimento em pronto-socorro e unidades hospitalares para atendimento a urgências · 8621601 - UTI móvel · 8621602 - Serviços móveis de atendimento a urgências · 8622400 - Serviços de remoção de pacientes · 8630501 - Atividade médica ambulatorial com recursos para realização de procedimentos cirúrgicos · 8630502 - Atividade médica ambulatorial com recursos para realização de exames complementares · 8630503 - Atividade médica ambulatorial restrita a consultas · 8630504 - Atividade odontológica · 8630506 - Serviços de vacinação e imunização humana · 8630507 - Atividades de reprodução humana assistida · 8630599 - Atividades de atenção ambulatorial não especificadas anteriormente · 8640201 - Laboratórios de anatomia patológica e citológica · 8640202 - Laboratórios clínicos · 8640203 - Serviços de diálise e nefrologia · 8640204 - Serviços de tomografia · 8640205 - Serviços de diagnóstico por imagem com uso de radiação ionizante · 8640206 - Serviços de ressonância magnética · 8640207 - Serviços de diagnóstico por imagem sem uso de radiação ionizante · 8640208 - Serviços de diagnóstico por registro gráfico - ECG · 8640209 - Serviços de diagnóstico por métodos ópticos - endoscopia e outros exames análogos · 8640210 - Serviços de quimioterapia · 8640211 - Serviços de radioterapia · 8640212 - Serviços de hemoterapia · 8640213 - Serviços de litotripsia · 8640214 - Serviços de bancos de células e tecidos humanos · 8640299 - Atividades de serviços de complementação diagnóstica e terapêutica não especificadas anteriormente · 8650001 - Atividades de enfermagem · 8650002 - Atividades de profissionais da nutrição · 8650003 - Atividades de psicologia e psicanálise · 8650004 - Atividades de fisioterapia · 8650005 - Atividades de terapia ocupacional · 8650006 - Atividades de fonoaudiologia · 8650007 - Atividades de terapia de nutrição enteral e parenteral · 8650099 - Atividades de profissionais da área de saúde não especificadas anteriormente · 8660700 - Atividades de apoio à gestão de saúde · 8690901 - Atividades de práticas integrativas e complementares em saúde humana · 8690902 - Atividades de bancos de leite humano · 8690903 - Atividades de acupuntura · 8690904 - Atividades de podologia · 8690999 - Outras atividades de atenção à saúde humana não especificadas anteriormente · 8711501 - Clínicas e residências geriátricas · 8711502 - Instituições de longa permanência para idosos · 8711503 - Atividades de assistência a deficientes físicos · 8711504 - Centros de apoio a pacientes com câncer e com AIDS · 8711505 - Condomínios residenciais para idosos · 8712300 - Atividades de fornecimento de infra-estrutura de apoio e assistência a paciente no domicílio · 8712300 - Atividades de fornecimento de infraestrutura de apoio e assistência a paciente no domicílio · 8720401 - Atividades de centros de assistência psicossocial · 8720499 - Atividades de assistência psicossocial e à saúde a portadores de distúrbios psíquicos · 8730101 - Orfanatos · 8730102 - Albergues assistenciais · 8730199 - Atividades de assistência social prestadas em residências coletivas e particulares não especificadas anteriormente · 8730199 - - Atividades de assistência social prestadas em residências coletivas e particulares não especificadas anteriormente · 8800600 - Serviços de assistência social sem alojamento · 8800600 - - Serviços de assistência social sem alojamento · 9001901 - Produção teatral · 9001902 - Produção musical · 9001903 - Produção de espetáculos de dança · 9001904 - Produção de espetáculos circenses · 9001905 - Produção de espetáculos de rodeios · 9001906 - Atividades de sonorização e de iluminação · 9001999 - - Artes cênicas · 9001999 - Artes cênicas · 9002701 - - Atividades de artistas plásticos · 9002701 - Atividades de artistas plásticos · 9002702 - Restauração de obras de arte · 9003500 - Gestão de espaços para artes cênicas · 9101500 - Atividades de bibliotecas e arquivos · 9102301 - Atividades de museus e de exploração de lugares e prédios históricos e atrações similares · 9102302 - Restauração e conservação de lugares e prédios históricos · 9103100 - Atividades de jardins botânicos · 9200301 - Casas de bingo · 9200302 - Exploração de apostas em corridas de cavalos · 9200399 - Exploração de jogos de azar e apostas não especificados anteriormente · 9311500 - Gestão de instalações de esportes · 9312300 - Clubes sociais · 9313100 - Atividades de condicionamento físico · 9319101 - Produção e promoção de eventos esportivos · 9319199 - Outras atividades esportivas não especificadas anteriormente · 9321200 - Parques de diversão e parques temáticos · 9329801 - Discotecas · 9329802 - Exploração de boliches · 9329803 - Exploração de jogos de sinuca · 9329804 - Exploração de jogos eletrônicos recreativos · 9329899 - Outras atividades de recreação e lazer não especificadas anteriormente · 9411100 - Atividades de organizações associativas patronais e empresariais · 9412001 - Atividades de fiscalização profissional · 9412099 - Outras atividades associativas profissionais · 9420100 - Atividades de organizações sindicais · 9430800 - Atividades de associações de defesa de direitos sociais · 9491000 - Atividades de organizações religiosas ou filosóficas · 9492800 - Atividades de organizações políticas · 9493600 - Atividades de organizações associativas ligadas à cultura e à arte · 9493600 - - Atividades de organizações associativas ligadas à cultura e à arte · 9499500 - Atividades associativas não especificadas anteriormente · 9499500 - - Atividades associativas não especificadas anteriormente · 9511800 - Reparação e manutenção de computadores e de equipamentos periféricos · 9512600 - Reparação e manutenção de equipamentos de comunicação · 9521500 - Reparação e manutenção de equipamentos eletroeletrônicos de uso pessoal e doméstico · 9521500 - - Reparação e manutenção de equipamentos eletroeletrônicos de uso pessoal e doméstico · 9529101 - Reparação de calçados · 9529102 - Chaveiros · 9529103 - Reparação de relógios · 9529104 - - Reparação de bicicletas · 9529104 - Reparação de bicicletas · 9529105 - Reparação de artigos do mobiliário · 9529105 - - Reparação de artigos do mobiliário · 9529106 - Reparação de jóias · 9529199 - Reparação e manutenção de outros objetos e equipamentos pessoais e domésticos não especificados anteriormente · 9601701 - Lavanderias · 9601702 - Tinturarias · 9601702 - - Tinturarias · 9601703 - Toalheiros · 9602501 - Cabeleireiros · 9602502 - Atividades de estética e outros serviços de cuidados com a beleza · 9603301 - Gestão e manutenção de cemitérios · 9603302 - Serviços de cremação · 9603303 - Serviços de sepultamento · 9603304 - Serviços de funerárias · 9603305 - Serviços de somatoconservação · 9603399 - Atividades funerárias e serviços relacionados não especificados anteriormente · 9609202 - Agências matrimoniais · 9609204 - Exploração de máquinas de serviços pessoais acionadas por moeda · 9609205 - Atividades de sauna e banhos · 9609206 - Serviços de tatuagem e colocação de piercing · 9609207 - Alojamento de animais domésticos · 9609208 - Higiene e embelezamento de animais domésticos · 9609299 - Outras atividades de serviços pessoais não especificadas anteriormente · 9609299 - - Outras atividades de serviços pessoais não especificadas anteriormente · 9700500 - Serviços domésticos · 9900800 - - Organismos internacionais e outras instituições extraterritoriais · 990403 - - Atividades de apoio à extração de minerais não-metálicos |
| Teste N  (`UF_CRM_108_1759851835`) | número decimal |  |  |  |
| Quadro Societário (`UF_CRM_108_1759960063654`) | texto |  |  |  |
| Telefone Principal (`UF_CRM_108_1760283529582`) | texto |  |  |  |
| Telefone Secundario (`UF_CRM_108_1760283541197`) | texto |  |  |  |
| CATEGORIA - FORNECEDOR (`UF_CRM_108_1760457443226`) | lista |  |  | 38438 - TRANSPORTADORA · 38440 - FORNECEDOR - REVENDA · 39682 - FORNECEDOR - SUPRIMENTO · 39900 - FORNECEDOR - GRAVAÇÃO · 39902 - FORNECEDOR - FACÇÃO - CORTE - COSTURA · 40506 - CONCORRENTE |
| TIPO - FORNECEDOR (`UF_CRM_108_1762280886`) | lista |  |  | FABRICANTE · DISTRIBUIDOR · REVENDA · IMPORTADORA · REPRESENTANTE |
| RAMO DE ATIVIDADE - FORNECEDORES (`UF_CRM_108_1762280964`) | lista |  |  | Agendas e Cadernos - Indústria Gráfica · Cobre - Utensílios - Fabricante · Alumínio - Utensílios - Fabricante · Amenities - Fabricante · Anti Stress - Poliuretano - Fabricante · Anti Stress - Vinil - Fabricante · Bainhas - Canivete - Fabricante · Bainhas - Faca - Fabricante · Balas e Doces - Fabricante · Balões - Fabricante · Bola - Esportiva - Fabricante · Bola - Eva - Fabricante · Bola - Vinil - Fabricante · Bolsas e Mochilas - Importadora · Bolsas e Mochilas - Confecção · Bolsas Térmica - Confecção · Bomba - Chimarrão - Fabricante · Bomba - Tereré - Fabricante · Bonés - Confecção - Fabricante · Botton Americano - Fabricante · Brindes - Importadora · Brindes - Plástico Injetado - Fabricante · Brinquedos - Fabricante · Brinquedos - Importadora · Cartonagem - Papelão · Cartonagem - Premium - Artesanal · Cartonagem - Premium - Indústria Gráfica · Chapéu - Fibra Bambu - Importadora · Chapéu - Juta - Fabricante · Chapeú - Palha - Fabricante · Chaveiros - Distribuidora · Chaveiros - Metal - Fabricante · Chaveiros - Plástico - Fabricante · Chinelos - Fabricante · Clichê - Hot Stamping - Fabricante · Coolers - Plástico - Fabricante · Cordão e Fitas - Personalizados - Fabricante · Cosméticos - Fabricante · Carteira - Couro - Fabricante · Chaveiros - Couro - Fabricante · Cuia Chimarrão - Porongo - Fabricante · Cuia Chimarrão - Madeira - Fabricante · Cutelaria - Facas - Fabricante · Cutelaria - Canivetes - Fabricante · Cutelaria - Canivetes - Importadora · Eletrônicos - Distribuidora · Eletrônicos - Importadora · Embalagens - Baú - Cestas - Fabricante · Esmaltados - Chaveiros - Fabricante · Esmaltados - Utensílios - Fabricante · Eva - Artigos - Fabricante · Fita de Cetim - Personalizada - Fabricante · Folhinhas e Calendários - Indústria Gráfica · Inox - Utensílios - Fabricante · Isotérmicos - Fabricante · Isotérmicos - Importadora · Madeira - Utensílios - Fabricante · Mateiras - Fabricante · MDF - Caixas e Artigos - Fabricante · Malas - Fabricante · Malas - Importadora · Mochilas - Fabricante · Mochilas - Importadora · Neoprene - Artigos - Fabricante · Pelúcias - Fabricante · Pelúcias - Importadora · Pet (Animais) - Artigos - Importadora · Pin - Metal - Fabricante · Plástico - Impressão - Flexografia · Plástico - Utensílios - Fabricante · Plástico - Pvc Laminado - Fabricante · Plástico Ecológico (Fibra Côco, Arrroz, Madeira, etc) - Utensílios · Porcelana e Cerâmica - Utensílios - Fabricante · Porcelana e Cerâmica - Utensílios - Distribuidor · Presentes, Bazar e Utilidades - Importadora · Relógio de Parede - Fabricante · Relógio de Pulso - Importadora · Relógio de Pulso - Fabricante · Sacolas - Papel - Indústria Gráfica · Sacolas - Papel - Kraft - Fabricante · Silicone - Utensílios - Importadora · Térmicos - Utensílios - Fabricante · Termomoldados Eva - Fabricante · Tnt - Artigos - Fabricante · Uniformes - Confecção · Vidro - Utensílios - Distribuidora · Vidro - Utensílios - Fabricante · Vidro - Utensílios - Importadora · Vira Mate - Plástico - Fabricante |
| LINK PARA RASPAGEM (`UF_CRM_108_1762283285`) | link |  |  |  |
| PLANILHA - GOOGLE  (`UF_CRM_108_1762340206`) | link |  |  |  |

### Transportadoras (1324) — 23 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| Porte (`UF_CRM_110_1759771881538`) | lista |  |  | MICROEMPRESA - 1 · EMPRESA DE PEQUENO PORTE - 3 · DEMAIS - 5 |
| TIPO (`UF_CRM_110_1759771939058`) | lista |  |  | true - MATRIZ · false - FILIAL |
| Capital Social (`UF_CRM_110_1759771951057`) | texto |  |  |  |
| Situação Cadastral (`UF_CRM_110_1759772000146`) | lista |  |  | 1 - NULA · 2 - ATIVA · 3 - SUSPENSA · 4 - INAPTA · 8 - BAIXADA |
| Natureza Juridica (`UF_CRM_110_1759772507300`) | lista |  |  | 101-5 - Órgão público do poder executivo federal · 102-3 - Órgão público do poder executivo estadual ou do Distrito Federal · 103-1 - Órgão público do poder executivo municipal · 104-0 - Órgão público do poder legislativo federal · 105-8 - Órgão público do poder legislativo estadual ou do Distrito Federal · 106-6 - Órgão público do poder legislativo municipal · 107-4 - Órgão público do poder judiciário federal · 108-2 - Órgão público do poder judiciário estadual · 110-4 - Autarquia federal · 111-2 - Autarquia estadual ou do Distrito Federal · 112-0 - Autarquia municipal · 113-9 - Fundação pública de direito público federal · 114-7 - Fundação pública de direito público estadual ou do Distrito Federal · 115-5 - Fundação pública de direito público municipal · 116-3 - Órgão público autônomo federal · 117-1 - Órgão público autônomo estadual ou do Distrito Federal · 118-0 - Órgão público autônomo municipal · 119-8 - Comissão polinacional · 120-1 - Fundo público · 121-0 - Consórcio público de direito público (associação pública) · 122-8 - Consórcio público de direito privado · 123-6 - Estado ou Distrito Federal · 124-4 - Município · 125-2 - Fundação pública de direito privado federal · 126-0 - Fundação pública de direito privado estadual ou do Distrito Federal · 127-9 - Fundação pública de direito privado municipal · 128-7 - Fundo público da administração indireta federal · 129-5 - Fundo público da administração indireta estadual ou do Distrito Federal · 130-9 - Fundo público da administração indireta municipal · 131-7 - Fundo público da administração direta federal · 132-5 - Fundo público da administração direta estadual ou do Distrito Federal · 133-3 - Fundo público da administração direta municipal · 134-1 - União · 135-0 - Entidade pública sob regime especial · 201-1 - Empresa pública · 203-8 - Sociedade de economia mista · 204-6 - Sociedade anônima aberta · 205-4 - Sociedade anônima fechada · 206-2 - Sociedade empresária limitada · 207-0 - Sociedade empresária em nome coletivo · 208-9 - Sociedade empresária em comandita simples · 209-7 - Sociedade empresária em comandita por ações · 210-0 - Sociedade mercantil de capital e indústria · 212-7 - Sociedade em conta de participação · 213-5 - Empresário (individual) · 214-3 - Cooperativa · 215-1 - Consórcio de sociedades · 216-0 - Grupo de sociedades · 217-8 - Estabelecimento, no Brasil, de sociedade estrangeira · 219-4 - Estabelecimento, no Brasil, de empresa binacional argentino-brasileira · 221-6 - Empresa domiciliada no exterior · 222-4 - Clube/fundo de investimento · 223-2 - Sociedade simples pura · 224-0 - Sociedade simples limitada · 225-9 - Sociedade simples em nome coletivo · 226-7 - Sociedade simples em comandita simples · 227-5 - Empresa binacional · 228-3 - Consórcio de empregadores · 229-1 - Consórcio simples · 230-5 - Empresa individual de responsabilidade limitada (de natureza empresária) · 231-3 - Empresa individual de responsabilidade limitada (de natureza simples) · 232-1 - Sociedade unipessoal de advocacia · 233-0 - Cooperativas de consumo · 234-8 - Empresa simples de inovação · 303-4 - Serviço notarial e registral (cartório) · 306-9 - Fundação privada · 307-7 - Serviço social autônomo · 308-5 - Condomínio edilício · 310-7 - Comissão de conciliação prévia · 311-5 - Entidade de mediação e arbitragem · 313-1 - Entidade sindical · 320-4 - Estabelecimento, no Brasil, de fundação ou associação estrangeiras · 321-2 - Fundação ou associação domiciliada no exterior · 322-0 - Organização religiosa · 323-9 - Comunidade indígena · 324-7 - Fundo privado · 325-5 - Órgão de direção nacional de partido político · 326-3 - Órgão de direção regional de partido político · 327-1 - Órgão de direção local de partido político · 328-0 - Comitê financeiro de partido político · 329-8 - Frente plebiscitária ou referendária · 330-1 - Organização social (OS) · 332-8 - Plano de benefícios de previdência complementar fechada · 399-9 - Associação privada · 401-4 - Empresa individual imobiliária · 408-1 - Contribuinte individual · 409-0 - Candidato a cargo político eletivo · 412-0 - Produtor rural (pessoa física) · 501-0 - Organização internacional · 502-9 - Representação diplomática estrangeira · 503-7 - Outras instituições extraterritoriais · 888-5 - Natureza jurídica não informada |
| Nome da Empresa (`UF_CRM_110_1759777276790`) | texto |  |  |  |
| Nome Fantasia (`UF_CRM_110_1759777294760`) | texto |  |  |  |
| CNPJ (`UF_CRM_110_1759777308248`) | texto |  |  |  |
| Data Inicial  (`UF_CRM_110_1759777331079`) | texto |  |  |  |
| Natureza Juridica (`UF_CRM_110_1759777347154`) | texto |  |  |  |
| Email (`UF_CRM_110_1759777362502`) | texto |  |  |  |
| Capital Social (`UF_CRM_110_1759777377748`) | texto |  |  |  |
| CNAE Principal (`UF_CRM_110_1759777416198`) | texto |  |  |  |
| CNAE Secundario  (`UF_CRM_110_1759777463094`) | texto |  |  |  |
| Endereço (`UF_CRM_110_1759777511446`) | texto |  |  |  |
| CEP (`UF_CRM_110_1759777524814`) | texto |  |  |  |
| Codigo IBGE (`UF_CRM_110_1759777540650`) | texto |  |  |  |
| Cidade (`UF_CRM_110_1759777554892`) | texto |  |  |  |
| Estado (`UF_CRM_110_1759777570766`) | texto |  |  |  |
| Atividade Economica (`UF_CRM_110_1759797496013`) | lista |  |  | 111301 - Cultivo de arroz · 111302 - Cultivo de milho · 111303 - Cultivo de trigo · 111399 - Cultivo de outros cereais não especificados anteriormente · 112101 - Cultivo de algodão herbáceo · 112102 - Cultivo de juta · 112199 - Cultivo de outras fibras de lavoura temporária não especificadas anteriormente · 113000 - Cultivo de cana-de-açúcar · 114800 - Cultivo de fumo · 115600 - Cultivo de soja · 116401 - Cultivo de amendoim · 116402 - Cultivo de girassol · 116403 - Cultivo de mamona · 116499 - Cultivo de outras oleaginosas de lavoura temporária não especificadas anteriormente · 119901 - Cultivo de abacaxi · 119902 - Cultivo de alho · 119903 - Cultivo de batata-inglesa · 119904 - Cultivo de cebola · 119905 - Cultivo de feijão · 119906 - Cultivo de mandioca · 119907 - Cultivo de melão · 119908 - Cultivo de melancia · 119909 - Cultivo de tomate rasteiro · 119999 - Cultivo de outras plantas de lavoura temporária não especificadas anteriormente · 121101 - Horticultura · 121102 - Cultivo de morango · 122900 - Cultivo de flores e plantas ornamentais · 122900 - - Cultivo de flores e plantas ornamentais · 131800 - Cultivo de laranja · 132600 - Cultivo de uva · 133401 - Cultivo de açaí · 133402 - Cultivo de banana · 133403 - Cultivo de caju · 133404 - Cultivo de cítricos · 133405 - Cultivo de coco-da-baía · 133406 - Cultivo de guaraná · 133407 - Cultivo de maçã · 133408 - Cultivo de mamão · 133409 - Cultivo de maracujá · 133410 - Cultivo de manga · 133411 - Cultivo de pêssego · 133499 - Cultivo de frutas de lavoura permanente não especificadas anteriormente · 134200 - Cultivo de café · 135100 - Cultivo de cacau · 139301 - Cultivo de chá-da-índia · 139302 - Cultivo de erva-mate · 139303 - Cultivo de pimenta-do-reino · 139304 - Cultivo de plantas para condimento · 139305 - Cultivo de dendê · 139306 - Cultivo de seringueira · 139399 - Cultivo de outras plantas de lavoura permanente não especificadas anteriormente · 141501 - Produção de sementes certificadas · 141502 - Produção de sementes certificadas de forrageiras para formação de pasto · 142300 - Produção de mudas e outras formas de propagação vegetal · 151201 - Criação de bovinos para corte · 151202 - Criação de bovinos para leite · 151203 - Criação de bovinos · 152101 - Criação de bufalinos · 152102 - Criação de equinos · 152103 - Criação de asininos e muares · 153901 - Criação de caprinos · 153902 - Criação de ovinos · 154700 - Criação de suínos · 155501 - Criação de frangos para corte · 155502 - Produção de pintos de um dia · 155503 - Criação de outros galináceos · 155504 - Criação de aves · 155505 - Produção de ovos · 159801 - Apicultura · 159802 - Criação de animais de estimação · 159803 - Criação de escargô · 159804 - Criação de bicho-da-seda · 159899 - Criação de outros animais não especificados anteriormente · 161001 - Serviço de pulverização e controle de pragas agrícolas · 161002 - Serviço de poda de árvores para lavouras · 161003 - Serviço de preparação de terreno · 161099 - Atividades de apoio à agricultura não especificadas anteriormente · 162801 - Serviço de inseminação artificial em animais · 162802 - Serviço de tosquiamento de ovinos · 162803 - Serviço de manejo de animais · 162899 - Atividades de apoio à pecuária não especificadas anteriormente · 163600 - Atividades de pós-colheita · 170900 - Caça e serviços relacionados · 111302 - Cultivo de milho - errado · 210101 - Cultivo de eucalipto · 210102 - Cultivo de acácia-negra · 210103 - Cultivo de pinus · 210104 - Cultivo de teca · 210105 - Cultivo de espécies madeireiras · 210106 - Cultivo de mudas em viveiros florestais · 210107 - Extração de madeira em florestas plantadas · 210108 - Produção de carvão vegetal - florestas plantadas · 210109 - Produção de casca de acácia-negra - florestas plantadas · 210199 - Produção de produtos não madeireiros não especificados anteriormente em florestas plantadas · 220901 - Extração de madeira em florestas nativas · 220902 - Produção de carvão vegetal - florestas nativas · 220903 - Coleta de castanha-do-pará em florestas nativas · 220904 - Coleta de látex em florestas nativas · 220905 - Coleta de palmito em florestas nativas · 220906 - Conservação de florestas nativas · 220999 - Coleta de produtos não madeireiros não especificados anteriormente em florestas nativas · 230600 - Atividades de apoio à produção florestal · 311601 - Pesca de peixes em água salgada · 311602 - Pesca de crustáceos e moluscos em água salgada · 311603 - Coleta de outros produtos marinhos · 311604 - Atividades de apoio à pesca em água salgada · 312401 - Pesca de peixes em água doce · 312402 - Pesca de crustáceos e moluscos em água doce · 312403 - Coleta de outros produtos aquáticos de água doce · 312404 - Atividades de apoio à pesca em água doce · 321301 - Criação de peixes em água salgada e salobra · 321302 - Criação de camarões em água salgada e salobra · 321303 - Criação de ostras e mexilhões em água salgada e salobra · 321304 - Criação de peixes ornamentais em água salgada e salobra · 321305 - Atividades de apoio à aquicultura em água salgada e salobra · 321399 - Cultivos e semicultivos da aquicultura em água salgada e salobra não especificados anteriormente · 322101 - Criação de peixes em água doce · 322102 - Criação de camarões em água doce · 322103 - Criação de ostras e mexilhões em água doce · 322104 - Criação de peixes ornamentais em água doce · 322105 - Ranicultura · 322106 - Criação de jacaré · 322107 - Atividades de apoio à aquicultura em água doce · 322199 - Cultivos e semicultivos da aquicultura em água doce não especificados anteriormente · 500301 - Extração de carvão mineral · 500302 - Beneficiamento de carvão mineral · 600001 - Extração de petróleo e gás natural · 600002 - Extração e beneficiamento de xisto · 600003 - Extração e beneficiamento de areias betuminosas · 710301 - Extração de minério de ferro · 710302 - Pelotização · 721901 - Extração de minério de alumínio · 721902 - Beneficiamento de minério de alumínio · 722701 - Extração de minério de estanho · 722702 - Beneficiamento de minério de estanho · 723501 - Extração de minério de manganês · 723502 - Beneficiamento de minério de manganês · 724301 - Extração de minério de metais preciosos · 724302 - Beneficiamento de minério de metais preciosos · 725100 - Extração de minerais radioativos · 729401 - Extração de minérios de nióbio e titânio · 729402 - Extração de minério de tungstênio · 729403 - Extração de minério de níquel · 729404 - Extração de minérios de cobre · 729405 - Beneficiamento de minérios de cobre · 810001 - Extração de ardósia e beneficiamento associado · 810002 - Extração de granito e beneficiamento associado · 810003 - Extração de mármore e beneficiamento associado · 810004 - Extração de calcário e dolomita e beneficiamento associado · 810005 - Extração de gesso e caulim · 810006 - Extração de areia · 810007 - Extração de argila e beneficiamento associado · 810008 - Extração de saibro e beneficiamento associado · 810009 - Extração de basalto e beneficiamento associado · 810010 - Beneficiamento de gesso e caulim associado à extração · 810099 - Extração e britamento de pedras e outros materiais para construção e beneficiamento associado · 891600 - Extração de minerais para fabricação de adubos · 892401 - Extração de sal marinho · 892402 - Extração de sal-gema · 892403 - Refino e outros tratamentos do sal · 893200 - Extração de gemas (pedras preciosas e semipreciosas) · 899101 - Extração de grafita · 899102 - Extração de quartzo · 899103 - Extração de amianto · 899199 - Extração de outros minerais não metálicos não especificados anteriormente · 910600 - Atividades de apoio à extração de petróleo e gás natural · 990401 - Atividades de apoio à extração de minério de ferro · 990402 - Atividades de apoio à extração de minerais metálicos não ferrosos · 990403 - Atividades de apoio à extração de minerais não metálicos · 1011201 - Frigorífico - abate de bovinos · 1011202 - Frigorífico - abate de equinos · 1011203 - Frigorífico - abate de ovinos e caprinos · 1011204 - Frigorífico - abate de bufalinos · 1011205 - Matadouro - abate de reses sob contrato · 1012101 - Abate de aves · 1012102 - Abate de pequenos animais · 1012103 - Frigorífico - abate de suínos · 1012104 - Matadouro - abate de suínos sob contrato · 1013901 - Fabricação de produtos de carne · 1013902 - Preparação de subprodutos do abate · 1020101 - Preservação de peixes · 1020102 - Fabricação de conservas de peixes · 1031700 - Fabricação de conservas de frutas · 1032501 - Fabricação de conservas de palmito · 1032599 - Fabricação de conservas de legumes e outros vegetais · 1033301 - Fabricação de sucos concentrados de frutas · 1033302 - Fabricação de sucos de frutas · 1041400 - Fabricação de óleos vegetais em bruto · 1042200 - Fabricação de óleos vegetais refinados · 1043100 - Fabricação de margarina e outras gorduras vegetais e de óleos não comestíveis de animais · 1051100 - Preparação do leite · 1052000 - Fabricação de laticínios · 1053800 - Fabricação de sorvetes e outros gelados comestíveis · 1061901 - Beneficiamento de arroz · 1061902 - Fabricação de produtos do arroz · 1062700 - Moagem de trigo e fabricação de derivados · 1063500 - Fabricação de farinha de mandioca e derivados · 1064300 - Fabricação de farinha de milho e derivados · 1065101 - Fabricação de amidos e féculas de vegetais · 1065102 - Fabricação de óleo de milho em bruto · 1065103 - Fabricação de óleo de milho refinado · 1066000 - Fabricação de alimentos para animais · 1069400 - Moagem e fabricação de produtos de origem vegetal não especificados anteriormente · 1071600 - Fabricação de açúcar em bruto · 1072401 - Fabricação de açúcar de cana refinado · 1072402 - Fabricação de açúcar de cereais (dextrose) e de beterraba · 1081301 - Beneficiamento de café · 1081302 - Torrefação e moagem de café · 1082100 - Fabricação de produtos à base de café · 1091101 - Fabricação de produtos de panificação industrial · 1091102 - Fabricação de produtos de padaria e confeitaria com predominância de produção própria · 1092900 - Fabricação de biscoitos e bolachas · 1093701 - Fabricação de produtos derivados do cacau e de chocolates · 1093702 - Fabricação de frutas cristalizadas · 1094500 - Fabricação de massas alimentícias · 1095300 - Fabricação de especiarias · 1096100 - Fabricação de alimentos e pratos prontos · 1096100 - - Fabricação de alimentos e pratos prontos · 1099601 - Fabricação de vinagres · 1099602 - - Fabricação de pós alimentícios · 1099602 - Fabricação de pós-alimentícios · 1099603 - Fabricação de fermentos e leveduras · 1099604 - Fabricação de gelo comum · 1099605 - Fabricação de produtos para infusão (chá · 1099606 - Fabricação de adoçantes naturais e artificiais · 1099607 - Fabricação de alimentos dietéticos e complementos alimentares · 1099699 - Fabricação de outros produtos alimentícios não especificados anteriormente · 1111901 - Fabricação de aguardente de cana-de-açúcar · 1111902 - Fabricação de outras aguardentes e bebidas destiladas · 1112700 - Fabricação de vinho · 1113501 - Fabricação de malte · 1113502 - Fabricação de cervejas e chopes · 1121600 - Fabricação de águas envasadas · 1122401 - Fabricação de refrigerantes · 1122402 - Fabricação de chá mate e outros chás prontos para consumo · 1122403 - Fabricação de refrescos · 1122404 - Fabricação de bebidas isotônicas · 1122499 - Fabricação de outras bebidas não alcoólicas não especificadas anteriormente · 1210700 - Processamento industrial do fumo · 1220401 - Fabricação de cigarros · 1220402 - Fabricação de cigarrilhas e charutos · 1220403 - Fabricação de filtros para cigarros · 1220499 - Fabricação de outros produtos do fumo · 1311100 - Preparação e fiação de fibras de algodão · 1312000 - Preparação e fiação de fibras têxteis naturais · 1313800 - Fiação de fibras artificiais e sintéticas · 1314600 - Fabricação de linhas para costurar e bordar · 1321900 - Tecelagem de fios de algodão · 1322700 - Tecelagem de fios de fibras têxteis naturais · 1323500 - Tecelagem de fios de fibras artificiais e sintéticas · 1330800 - Fabricação de tecidos de malha · 1340501 - Estamparia e texturização em fios · 1340502 - Alvejamento · 1340599 - Outros serviços de acabamento em fios · 1351100 - Fabricação de artefatos têxteis para uso doméstico · 1352900 - Fabricação de artefatos de tapeçaria · 1353700 - Fabricação de artefatos de cordoaria · 1354500 - Fabricação de tecidos especiais · 1359600 - Fabricação de outros produtos têxteis não especificados anteriormente · 1411801 - Confecção de roupas íntimas · 1411802 - Facção de roupas íntimas · 1411802 - - Facção de roupas íntimas · 1412601 - - Confecção de peças de vestuário · 1412601 - Confecção de peças do vestuário · 1412602 - Confecção · 1412603 - Facção de peças do vestuário · 1413401 - Confecção de roupas profissionais · 1413402 - Confecção · 1413403 - Facção de roupas profissionais · 1414200 - Fabricação de acessórios do vestuário · 1421500 - Fabricação de meias · 1422300 - Fabricação de artigos do vestuário · 1510600 - Curtimento e outras preparações de couro · 1510600 - - Curtimento e outras preparações de couro · 1521100 - Fabricação de artigos para viagem · 1529700 - Fabricação de artefatos de couro não especificados anteriormente · 1531901 - Fabricação de calçados de couro · 1531902 - Acabamento de calçados de couro sob contrato · 1532700 - Fabricação de tênis de qualquer material · 1533500 - Fabricação de calçados de material sintético · 1539400 - - Fabricação de calçados de materiais não especificados anteriormente · 1539400 - Fabricação de calçados de materiais não especificados · 1540800 - Fabricação de partes para calçados · 155501 - - Criação de frangos para corte · 1610201 - Serrarias com desdobramento de madeira · 1610202 - - Serrarias sem desdobramento de madeira · 1610203 - Serrarias com desdobramento de madeira em bruto · 1610204 - Serrarias sem desdobramento de madeira em bruto - Resseragem · 1610205 - Serviço de tratamento de madeira realizado sob contrato · 1621800 - Fabricação de madeira laminada e de chapas de madeira compensada · 1622601 - Fabricação de casas de madeira pré-fabricadas · 1622602 - Fabricação de esquadrias de madeira e de peças de madeira para instalações industriais e comerciais · 1622699 - Fabricação de outros artigos de carpintaria para construção · 1623400 - Fabricação de artefatos de tanoaria e de embalagens de madeira · 1629301 - Fabricação de artefatos diversos de madeira · 1629302 - Fabricação de artefatos diversos de cortiça · 1710900 - Fabricação de celulose e outras pastas para a fabricação de papel · 1721400 - Fabricação de papel · 1722200 - Fabricação de cartolina e papel-cartão · 1731100 - Fabricação de embalagens de papel · 1732000 - Fabricação de embalagens de cartolina e papel-cartão · 1733800 - Fabricação de chapas e de embalagens de papelão ondulado · 1741901 - Fabricação de formulários contínuos · 1741902 - - Fabricação de produtos de papel · 1741902 - Fabricação de produtos de papel · 1742701 - Fabricação de fraldas descartáveis · 1742702 - Fabricação de absorventes higiênicos · 1742799 - Fabricação de produtos de papel para uso doméstico e higiênico-sanitário não especificados anteriormente · 1749400 - Fabricação de produtos de pastas celulósicas · 1811301 - Impressão de jornais · 1811302 - Impressão de livros · 1812100 - Impressão de material de segurança · 1813001 - Impressão de material para uso publicitário · 1813001 - - Impressão de material para uso publicitário · 1813099 - Impressão de material para outros usos · 1821100 - Serviços de pré-impressão · 1822901 - Serviços de encadernação e plastificação · 1822999 - Serviços de acabamentos gráficos · 1830001 - Reprodução de som em qualquer suporte · 1830002 - Reprodução de vídeo em qualquer suporte · 1830003 - Reprodução de software em qualquer suporte · 1910100 - Coquerias · 1921700 - Fabricação de produtos do refino de petróleo · 1922501 - Formulação de combustíveis · 1922502 - Rerrefino de óleos lubrificantes · 1922599 - Fabricação de outros produtos derivados do petróleo · 1931400 - Fabricação de álcool · 1932200 - Fabricação de biocombustíveis · 2011800 - Fabricação de cloro e álcalis · 2012600 - Fabricação de intermediários para fertilizantes · 2013401 - Fabricação de adubos e fertilizantes organo-minerais · 2013402 - Fabricação de adubos e fertilizantes · 2014200 - Fabricação de gases industriais · 2019301 - Elaboração de combustíveis nucleares · 2019399 - Fabricação de outros produtos químicos inorgânicos não especificados anteriormente · 2021500 - Fabricação de produtos petroquímicos básicos · 2022300 - Fabricação de intermediários para plastificantes · 2029100 - Fabricação de produtos químicos orgânicos não especificados anteriormente · 2031200 - Fabricação de resinas termoplásticas · 2031200 - - Fabricação de resinas termoplásticas · 2032100 - Fabricação de resinas termofixas · 2033900 - Fabricação de elastômeros · 2040100 - Fabricação de fibras artificiais e sintéticas · 2051700 - Fabricação de defensivos agrícolas · 2052500 - Fabricação de desinfestantes domissanitários · 2061400 - Fabricação de sabões e detergentes sintéticos · 2062200 - Fabricação de produtos de limpeza e polimento · 2062200 - - Fabricação de produtos de limpeza e polimento · 2063100 - Fabricação de cosméticos · 2071100 - Fabricação de tintas · 2072000 - Fabricação de tintas de impressão · 2073800 - Fabricação de impermeabilizantes · 2091600 - Fabricação de adesivos e selantes · 2092401 - Fabricação de pólvoras · 2092402 - Fabricação de artigos pirotécnicos · 2092403 - Fabricação de fósforos de segurança · 2093200 - Fabricação de aditivos de uso industrial · 2094100 - Fabricação de catalisadores · 2099101 - Fabricação de chapas · 2099199 - Fabricação de outros produtos químicos não especificados anteriormente · 210107 - - Extração de madeira em florestas plantadas · 2110600 - Fabricação de produtos farmoquímicos · 2121101 - Fabricação de medicamentos alopáticos para uso humano · 2121102 - Fabricação de medicamentos homeopáticos para uso humano · 2121103 - Fabricação de medicamentos fitoterápicos para uso humano · 2122000 - Fabricação de medicamentos para uso veterinário · 2123800 - Fabricação de preparações farmacêuticas · 2211100 - Fabricação de pneumáticos e de câmaras-de-ar · 2212900 - Reforma de pneumáticos usados · 2219600 - - Fabricação de artefatos de borracha não especificados anteriormente · 2219600 - Fabricação de artefatos de borracha não especificados · 2221800 - Fabricação de laminados planos e tubulares de material plástico · 2222600 - Fabricação de embalagens de material plástico · 2223400 - Fabricação de tubos e acessórios de material plástico para uso na construção · 2229301 - Fabricação de artefatos de material plástico para uso pessoal e doméstico · 2229302 - Fabricação de artefatos de material plástico para usos industriais · 2229303 - Fabricação de artefatos de material plástico para uso na construção · 2229399 - Fabricação de artefatos de material plástico para outros usos não especificados anteriormente · 2311700 - Fabricação de vidro plano e de segurança · 2312500 - Fabricação de embalagens de vidro · 2319200 - Fabricação de artigos de vidro · 2320600 - Fabricação de cimento · 2330301 - Fabricação de estruturas pré-moldadas de concreto armado · 2330302 - Fabricação de artefatos de cimento para uso na construção · 2330303 - Fabricação de artefatos de fibrocimento para uso na construção · 2330304 - Fabricação de casas pré-moldadas de concreto · 2330305 - Preparação de massa de concreto e argamassa para construção · 2330399 - Fabricação de outros artefatos e produtos de concreto · 2341900 - Fabricação de produtos cerâmicos refratários · 2342701 - Fabricação de azulejos e pisos · 2342702 - Fabricação de artefatos de cerâmica e barro cozido para uso na construção · 2349401 - Fabricação de material sanitário de cerâmica · 2349499 - Fabricação de produtos cerâmicos não-refratários não especificados anteriormente · 2349499 - Fabricação de produtos cerâmicos não refratários não especificados anteriormente · 2391501 - Britamento de pedras · 2391502 - Aparelhamento de pedras para construção · 2391503 - Aparelhamento de placas e execução de trabalhos em mármore · 2392300 - Fabricação de cal e gesso · 2399101 - Decoração · 2399102 - Fabricação de abrasivos · 2399199 - - Fabricação de outros produtos de minerais não-metálicos não especificados anteriormente · 2399199 - Fabricação de outros produtos de minerais não metálicos não especificados anteriormente · 2411300 - Produção de ferro-gusa · 2412100 - Produção de ferroligas · 2421100 - Produção de semiacabados de aço · 2422901 - Produção de laminados planos de aço ao carbono · 2422902 - Produção de laminados planos de aços especiais · 2423701 - Produção de tubos de aço sem costura · 2423702 - Produção de laminados longos de aço · 2424501 - Produção de arames de aço · 2424502 - Produção de relaminados · 2431800 - Produção de tubos de aço com costura · 2439300 - Produção de outros tubos de ferro e aço · 2441501 - Produção de alumínio e suas ligas em formas primárias · 2441502 - Produção de laminados de alumínio · 2442300 - Metalurgia dos metais preciosos · 2443100 - Metalurgia do cobre · 2449101 - Produção de zinco em formas primárias · 2449102 - Produção de laminados de zinco · 2449103 - Fabricação de ânodos para galvanoplastia · 2449199 - - Metalurgia de outros metais não-ferrosos e suas ligas não especificados anteriormente · 2449199 - Metalurgia de outros metais não ferrosos e suas ligas não especificados anteriormente · 2451200 - Fundição de ferro e aço · 2452100 - - Fundição de metais não-ferrosos e suas ligas · 2452100 - Fundição de metais não ferrosos e suas ligas · 2511000 - Fabricação de estruturas metálicas · 2512800 - Fabricação de esquadrias de metal · 2513600 - Fabricação de obras de caldeiraria pesada · 2513600 - - Fabricação de obras de caldeiraria pesada · 2521700 - Fabricação de tanques · 2522500 - Fabricação de caldeiras geradoras de vapor · 2531401 - Produção de forjados de aço · 2531402 - Produção de forjados de metais não-ferrosos e suas ligas · 2531402 - Produção de forjados de metais não ferrosos e suas ligas · 2532201 - Produção de artefatos estampados de metal · 2532202 - Metalurgia do pó · 2539001 - - Serviços de usinagem · 2539001 - Serviços de usinagem · 2539002 - Serviços de tratamento e revestimento em metais · 2541100 - Fabricação de artigos de cutelaria · 2542000 - Fabricação de artigos de serralheria · 2543800 - Fabricação de ferramentas · 2550101 - Fabricação de equipamento bélico pesado · 2550102 - Fabricação de armas de fogo · 2591800 - Fabricação de embalagens metálicas · 2592601 - Fabricação de produtos de trefilados de metal padronizados · 2592602 - Fabricação de produtos de trefilados de metal · 2593400 - Fabricação de artigos de metal para uso doméstico e pessoal · 2599301 - Serviços de confecção de armações metálicas para a construção · 2599302 - Serviço de corte e dobra de metais · 2599399 - Fabricação de outros produtos de metal não especificados anteriormente · 2610800 - Fabricação de componentes eletrônicos · 2621300 - Fabricação de equipamentos de informática · 2622100 - Fabricação de periféricos para equipamentos de informática · 2631100 - Fabricação de equipamentos transmissores de comunicação · 2632900 - Fabricação de aparelhos telefônicos e de outros equipamentos de comunicação · 2640000 - Fabricação de aparelhos de recepção · 2651500 - Fabricação de aparelhos e equipamentos de medida · 2652300 - Fabricação de cronômetros e relógios · 2660400 - Fabricação de aparelhos eletromédicos e eletroterapêuticos e equipamentos de irradiação · 2670101 - Fabricação de equipamentos e instrumentos ópticos · 2670102 - Fabricação de aparelhos fotográficos e cinematográficos · 2680900 - Fabricação de mídias virgens · 2710401 - Fabricação de geradores de corrente contínua e alternada · 2710402 - Fabricação de transformadores · 2710403 - Fabricação de motores elétricos · 2721000 - Fabricação de pilhas · 2722801 - Fabricação de baterias e acumuladores para veículos automotores · 2722802 - Recondicionamento de baterias e acumuladores para veículos automotores · 2731700 - Fabricação de aparelhos e equipamentos para distribuição e controle de energia elétrica · 2732500 - Fabricação de material elétrico para instalações em circuito de consumo · 2732500 - - Fabricação de material elétrico para instalações em circuito de consumo · 2733300 - Fabricação de fios · 2740601 - Fabricação de lâmpadas · 2740602 - Fabricação de luminárias e outros equipamentos de iluminação · 2740602 - - Fabricação de luminárias e outros equipamentos de iluminação · 2751100 - Fabricação de fogões · 2759701 - Fabricação de aparelhos elétricos de uso pessoal · 2759799 - Fabricação de outros aparelhos eletrodomésticos não especificados anteriormente · 2790201 - Fabricação de eletrodos · 2790202 - Fabricação de equipamentos para sinalização e alarme · 2790299 - Fabricação de outros equipamentos e aparelhos elétricos não especificados anteriormente · 2811900 - Fabricação de motores e turbinas · 2812700 - Fabricação de equipamentos hidráulicos e pneumáticos · 2813500 - Fabricação de válvulas · 2814301 - Fabricação de compressores para uso industrial · 2814302 - Fabricação de compressores para uso não industrial · 2815101 - Fabricação de rolamentos para fins industriais · 2815102 - Fabricação de equipamentos de transmissão para fins industriais · 2821601 - - Fabricação de fornos industriais · 2821601 - Fabricação de fornos industriais · 2821602 - Fabricação de estufas e fornos elétricos para fins industriais · 2822401 - Fabricação de máquinas · 2822402 - Fabricação de máquinas · 2823200 - Fabricação de máquinas e aparelhos de refrigeração e ventilação para uso industrial e comercial · 2824101 - Fabricação de aparelhos e equipamentos de ar condicionado para uso industrial · 2824102 - Fabricação de aparelhos e equipamentos de ar condicionado para uso não industrial · 2825900 - Fabricação de máquinas e equipamentos para saneamento básico e ambiental · 2829101 - Fabricação de máquinas de escrever · 2829199 - Fabricação de outras máquinas e equipamentos de uso geral não especificados anteriormente · 2831300 - Fabricação de tratores agrícolas · 2832100 - Fabricação de equipamentos para irrigação agrícola · 2833000 - Fabricação de máquinas e equipamentos para a agricultura e pecuária · 2840200 - Fabricação de máquinas-ferramenta · 2851800 - Fabricação de máquinas e equipamentos para a prospecção e extração de petróleo · 2852600 - Fabricação de outras máquinas e equipamentos para uso na extração mineral · 2853400 - Fabricação de tratores · 2854200 - Fabricação de máquinas e equipamentos para terraplenagem · 2861500 - Fabricação de máquinas para a indústria metalúrgica · 2862300 - Fabricação de máquinas e equipamentos para as indústrias de alimentos · 2863100 - Fabricação de máquinas e equipamentos para a indústria têxtil · 2864000 - Fabricação de máquinas e equipamentos para as indústrias do vestuário · 2865800 - Fabricação de máquinas e equipamentos para as indústrias de celulose · 2866600 - Fabricação de máquinas e equipamentos para a indústria do plástico · 2869100 - Fabricação de máquinas e equipamentos para uso industrial específico não especificados anteriormente · 2910701 - Fabricação de automóveis · 2910702 - Fabricação de chassis com motor para automóveis · 2910703 - Fabricação de motores para automóveis · 2920401 - Fabricação de caminhões e ônibus · 2920402 - Fabricação de motores para caminhões e ônibus · 2930101 - Fabricação de cabines · 2930102 - Fabricação de carrocerias para ônibus · 2930103 - Fabricação de cabines · 2941700 - Fabricação de peças e acessórios para o sistema motor de veículos automotores · 2942500 - Fabricação de peças e acessórios para os sistemas de marcha e transmissão de veículos automotores · 2943300 - Fabricação de peças e acessórios para o sistema de freios de veículos automotores · 2944100 - Fabricação de peças e acessórios para o sistema de direção e suspensão de veículos automotores · 2945000 - Fabricação de material elétrico e eletrônico para veículos automotores · 2949201 - Fabricação de bancos e estofados para veículos automotores · 2949299 - Fabricação de outras peças e acessórios para veículos automotores não especificadas anteriormente · 2950600 - Recondicionamento e recuperação de motores para veículos automotores · 3011301 - Construção de embarcações de grande porte · 3011302 - Construção de embarcações para uso comercial e para usos especiais · 3012100 - Construção de embarcações para esporte e lazer · 3031800 - Fabricação de locomotivas · 3032600 - Fabricação de peças e acessórios para veículos ferroviários · 3032600 - - Fabricação de peças e acessórios para veículos ferroviários · 3041500 - Fabricação de aeronaves · 3042300 - Fabricação de turbinas · 3050400 - Fabricação de veículos militares de combate · 3091101 - Fabricação de motocicletas · 3091102 - Fabricação de peças e acessórios para motocicletas · 3092000 - - Fabricação de bicicletas e triciclos não-motorizados · 3092000 - Fabricação de bicicletas e triciclos não motorizados · 3099700 - Fabricação de equipamentos de transporte não especificados anteriormente · 3101200 - Fabricação de móveis com predominância de madeira · 3102100 - Fabricação de móveis com predominância de metal · 3103900 - Fabricação de móveis de outros materiais · 3104700 - Fabricação de colchões · 3211601 - Lapidação de gemas · 3211602 - Fabricação de artefatos de joalheria e ourivesaria · 3211603 - Cunhagem de moedas e medalhas · 3212400 - Fabricação de bijuterias e artefatos semelhantes · 3220500 - Fabricação de instrumentos musicais · 3230200 - Fabricação de artefatos para pesca e esporte · 3240001 - Fabricação de jogos eletrônicos · 3240002 - Fabricação de mesas de bilhar · 3240003 - Fabricação de mesas de bilhar · 3240099 - Fabricação de outros brinquedos e jogos recreativos não especificados anteriormente · 3250701 - - Fabricação de instrumentos não-eletrônicos e utensílios para uso médico · 3250701 - Fabricação de instrumentos não eletrônicos e utensílios para uso médico · 3250702 - Fabricação de mobiliário para uso médico · 3250703 - Fabricação de aparelhos e utensílios para correção de defeitos físicos e aparelhos ortopédicos em geral sob encomenda · 3250704 - Fabricação de aparelhos e utensílios para correção de defeitos físicos e aparelhos ortopédicos em geral · 3250705 - Fabricação de materiais para medicina e odontologia · 3250706 - Serviços de prótese dentária · 3250707 - Fabricação de artigos ópticos · 3250709 - Serviço de laboratório óptico · 3291400 - Fabricação de escovas · 3292201 - Fabricação de roupas de proteção e segurança e resistentes a fogo · 3292202 - Fabricação de equipamentos e acessórios para segurança pessoal e profissional · 3299001 - Fabricação de guarda-chuvas e similares · 3299002 - Fabricação de canetas · 3299003 - Fabricação de letras · 3299004 - Fabricação de painéis e letreiros luminosos · 3299005 - Fabricação de aviamentos para costura · 3299006 - Fabricação de velas · 3299099 - Fabricação de produtos diversos não especificados anteriormente · 3299099 - - Fabricação de produtos diversos não especificados anteriormente · 3311200 - Manutenção e reparação de tanques · 3312102 - Manutenção e reparação de aparelhos e instrumentos de medida · 3312103 - Manutenção e reparação de aparelhos eletromédicos e eletroterapêuticos e equipamentos de irradiação · 3312104 - Manutenção e reparação de equipamentos e instrumentos ópticos · 3313901 - Manutenção e reparação de geradores · 3313902 - Manutenção e reparação de baterias e acumuladores elétricos · 3313999 - Manutenção e reparação de máquinas · 3314701 - Manutenção e reparação de máquinas motrizes não elétricas · 3314702 - Manutenção e reparação de equipamentos hidráulicos e pneumáticos · 3314703 - Manutenção e reparação de válvulas industriais · 3314704 - Manutenção e reparação de compressores · 3314705 - Manutenção e reparação de equipamentos de transmissão para fins industriais · 3314706 - Manutenção e reparação de máquinas · 3314707 - Manutenção e reparação de máquinas e aparelhos de refrigeração e ventilação para uso industrial e comercial · 3314708 - Manutenção e reparação de máquinas · 3314709 - Manutenção e reparação de máquinas de escrever · 3314710 - Manutenção e reparação de máquinas e equipamentos para uso geral não especificados anteriormente · 3314711 - Manutenção e reparação de máquinas e equipamentos para agricultura e pecuária · 3314712 - Manutenção e reparação de tratores agrícolas · 3314713 - Manutenção e reparação de máquinas-ferramenta · 3314714 - Manutenção e reparação de máquinas e equipamentos para a prospecção e extração de petróleo · 3314715 - Manutenção e reparação de máquinas e equipamentos para uso na extração mineral · 3314716 - Manutenção e reparação de tratores · 3314717 - Manutenção e reparação de máquinas e equipamentos de terraplenagem · 3314718 - Manutenção e reparação de máquinas para a indústria metalúrgica · 3314719 - Manutenção e reparação de máquinas e equipamentos para as indústrias de alimentos · 3314720 - Manutenção e reparação de máquinas e equipamentos para a indústria têxtil · 3314721 - Manutenção e reparação de máquinas e aparelhos para a indústria de celulose · 3314722 - Manutenção e reparação de máquinas e aparelhos para a indústria do plástico · 3314799 - Manutenção e reparação de outras máquinas e equipamentos para usos industriais não especificados anteriormente · 3315500 - Manutenção e reparação de veículos ferroviários · 3316301 - Manutenção e reparação de aeronaves · 3316302 - Manutenção de aeronaves na pista · 3317101 - - Manutenção e reparação de embarcações e estruturas flutuantes · 3319800 - Manutenção e reparação de equipamentos e produtos não especificados anteriormente · 3321000 - Instalação de máquinas e equipamentos industriais · 3321000 - - Instalação de máquinas e equipamentos industriais · 3329501 - Serviços de montagem de móveis de qualquer material · 3329599 - Instalação de outros equipamentos não especificados anteriormente · 3511501 - Geração de energia elétrica · 3511502 - Atividades de coordenação e controle da operação da geração e transmissão de energia elétrica · 3512300 - Transmissão de energia elétrica · 3513100 - Comércio atacadista de energia elétrica · 3514000 - Distribuição de energia elétrica · 3514000 - - Distribuição de energia elétrica · 3520401 - Produção de gás; processamento de gás natural · 3520402 - Distribuição de combustíveis gasosos por redes urbanas · 3530100 - Produção e distribuição de vapor · 3600601 - Captação · 3600602 - Distribuição de água por caminhões · 3600602 - - Distribuição de água por caminhões · 3701100 - Gestão de redes de esgoto · 3701100 - - Gestão de redes de esgoto · 3702900 - Atividades relacionadas a esgoto · 3811400 - - Coleta de resíduos não-perigosos · 3811400 - Coleta de resíduos não perigosos · 3812200 - Coleta de resíduos perigosos · 3821100 - - Tratamento e disposição de resíduos não-perigosos · 3821100 - Tratamento e disposição de resíduos não perigosos · 3822000 - Tratamento e disposição de resíduos perigosos · 3831901 - Recuperação de sucatas de alumínio · 3831999 - Recuperação de materiais metálicos · 3832700 - Recuperação de materiais plásticos · 3832700 - - Recuperação de materiais plásticos · 3839401 - Usinas de compostagem · 3839499 - Recuperação de materiais não especificados anteriormente · 3900500 - Descontaminação e outros serviços de gestão de resíduos · 4110700 - Incorporação de empreendimentos imobiliários · 4120400 - Construção de edifícios · 4211101 - Construção de rodovias e ferrovias · 4211102 - Pintura para sinalização em pistas rodoviárias e aeroportos · 4212000 - Construção de obras de arte especiais · 4213800 - Obras de urbanização - ruas · 4221901 - - Construção de barragens e represas para geração de energia elétrica · 4221901 - Construção de barragens e represas para geração de energia · 4221902 - Construção de estações e redes de distribuição de energia elétrica · 4221903 - Manutenção de redes de distribuição de energia elétrica · 4221904 - Construção de estações e redes de telecomunicações · 4221905 - Manutenção de estações e redes de telecomunicações · 4222701 - Construção de redes de abastecimento de água · 4222702 - Obras de irrigação · 4223500 - Construção de redes de transportes por dutos · 4291000 - Obras portuárias · 4292801 - Montagem de estruturas metálicas · 4292802 - Obras de montagem industrial · 4299501 - Construção de instalações esportivas e recreativas · 4299501 - - Construção de instalações esportivas e recreativas · 4299599 - Outras obras de engenharia civil não especificadas anteriormente · 4311801 - Demolição de edifícios e outras estruturas · 4311801 - - Demolição de edifícios e outras estruturas · 4311802 - Preparação de canteiro e limpeza de terreno · 4312600 - Perfurações e sondagens · 4313400 - Obras de terraplenagem · 4319300 - Serviços de preparação do terreno não especificados anteriormente · 4319300 - - Serviços de preparação do terreno não especificados anteriormente · 4321500 - Instalação e manutenção elétrica · 4322301 - Instalações hidráulicas · 4322302 - Instalação e manutenção de sistemas centrais de ar condicionado · 4322303 - Instalações de sistema de prevenção contra incêndio · 4329101 - Instalação de painéis publicitários · 4329102 - Instalação de equipamentos para orientação à navegação marítima · 4329103 - Instalação · 4329104 - Montagem e instalação de sistemas e equipamentos de iluminação e sinalização em vias públicas · 4329105 - Tratamentos térmicos · 4329199 - Outras obras de instalações em construções não especificadas anteriormente · 4330401 - Impermeabilização em obras de engenharia civil · 4330402 - Instalação de portas · 4330403 - Obras de acabamento em gesso e estuque · 4330403 - - Obras de acabamento em gesso e estuque · 4330404 - Serviços de pintura de edifícios em geral · 4330405 - Aplicação de revestimentos e de resinas em interiores e exteriores · 4330499 - Outras obras de acabamento da construção · 4391600 - Obras de fundações · 4399101 - Administração de obras · 4399102 - Montagem e desmontagem de andaimes e outras estruturas temporárias · 4399103 - Obras de alvenaria · 4399104 - Serviços de operação e fornecimento de equipamentos para transporte e elevação de cargas e pessoas para uso em obras · 4399105 - Perfuração e construção de poços de água · 4399199 - Serviços especializados para construção não especificados anteriormente · 4511101 - Comércio a varejo de automóveis · 4511102 - Comércio a varejo de automóveis · 4511103 - Comércio por atacado de automóveis · 4511104 - Comércio por atacado de caminhões novos e usados · 4511105 - Comércio por atacado de reboques e semireboques novos e usados · 4511106 - Comércio por atacado de ônibus e micro-ônibus novos e usados · 4512901 - Representantes comerciais e agentes do comércio de veículos automotores · 4512902 - Comércio sob consignação de veículos automotores · 4520001 - Serviços de manutenção e reparação mecânica de veículos automotores · 4520002 - Serviços de lanternagem ou funilaria e pintura de veículos automotores · 4520003 - Serviços de manutenção e reparação elétrica de veículos automotores · 4520004 - Serviços de alinhamento e balanceamento de veículos automotores · 4520005 - Serviços de lavagem · 4520006 - Serviços de borracharia para veículos automotores · 4520007 - Serviços de instalação · 4520008 - Serviços de capotaria · 4530701 - Comércio por atacado de peças e acessórios novos para veículos automotores · 4530702 - Comércio por atacado de pneumáticos e câmaras-de-ar · 4530703 - Comércio a varejo de peças e acessórios novos para veículos automotores · 4530704 - Comércio a varejo de peças e acessórios usados para veículos automotores · 4530705 - Comércio a varejo de pneumáticos e câmaras-de-ar · 4530706 - Representantes comerciais e agentes do comércio de peças e acessórios novos e usados para veículos automotores · 4541201 - Comércio por atacado de motocicletas e motonetas · 4541202 - Comércio por atacado de peças e acessórios para motocicletas e motonetas · 4541203 - Comércio a varejo de motocicletas e motonetas novas · 4541204 - Comércio a varejo de motocicletas e motonetas usadas · 4541205 - - Comércio a varejo de peças e acessórios para motocicletas e motonetas · 4541206 - Comércio a varejo de peças e acessórios novos para motocicletas e motonetas · 4541207 - Comércio a varejo de peças e acessórios usados para motocicletas e motonetas · 4542101 - Representantes comerciais e agentes do comércio de motocicletas e motonetas · 4542102 - Comércio sob consignação de motocicletas e motonetas · 4543900 - Manutenção e reparação de motocicletas e motonetas · 4543900 - - Manutenção e reparação de motocicletas e motonetas · 4611700 - Representantes comerciais e agentes do comércio de matérias-primas agrícolas e animais vivos · 4612500 - Representantes comerciais e agentes do comércio de combustíveis · 4613300 - Representantes comerciais e agentes do comércio de madeira · 4614100 - Representantes comerciais e agentes do comércio de máquinas · 4615000 - Representantes comerciais e agentes do comércio de eletrodomésticos · 4616800 - Representantes comerciais e agentes do comércio de têxteis · 4617600 - Representantes comerciais e agentes do comércio de produtos alimentícios · 4618401 - Representantes comerciais e agentes do comércio de medicamentos · 4618402 - Representantes comerciais e agentes do comércio de instrumentos e materiais odonto-médico-hospitalares · 4618403 - Representantes comerciais e agentes do comércio de jornais · 4618499 - Outros representantes comerciais e agentes do comércio especializado em produtos não especificados anteriormente · 4618499 - - Outros representantes comerciais e agentes do comércio especializado em produtos não especificados anteriormente · 4619200 - Representantes comerciais e agentes do comércio de mercadorias em geral não especializado · 4619200 - - Representantes comerciais e agentes do comércio de mercadorias em geral não especializado · 4621400 - Comércio atacadista de café em grão · 4622200 - Comércio atacadista de soja · 4623101 - Comércio atacadista de animais vivos · 4623102 - Comércio atacadista de couros · 4623103 - Comércio atacadista de algodão · 4623104 - Comércio atacadista de fumo em folha não beneficiado · 4623105 - Comércio atacadista de cacau · 4623106 - Comércio atacadista de sementes · 4623107 - Comércio atacadista de sisal · 4623108 - Comércio atacadista de matérias-primas agrícolas com atividade de fracionamento e acondicionamento associada · 4623109 - Comércio atacadista de alimentos para animais · 4623109 - - Comércio atacadista de alimentos para animais · 4623199 - Comércio atacadista de matérias-primas agrícolas não especificadas anteriormente · 4631100 - Comércio atacadista de leite e laticínios · 4632001 - Comércio atacadista de cereais e leguminosas beneficiados · 4632002 - Comércio atacadista de farinhas · 4632003 - Comércio atacadista de cereais e leguminosas beneficiados · 4633801 - Comércio atacadista de frutas · 4633802 - Comércio atacadista de aves vivas e ovos · 4633803 - Comércio atacadista de coelhos e outros pequenos animais vivos para alimentação · 4634601 - Comércio atacadista de carnes bovinas e suínas e derivados · 4634602 - Comércio atacadista de aves abatidas e derivados · 4634603 - Comércio atacadista de pescados e frutos do mar · 4634699 - Comércio atacadista de carnes e derivados de outros animais · 4635401 - Comércio atacadista de água mineral · 4635402 - Comércio atacadista de cerveja · 4635403 - Comércio atacadista de bebidas com atividade de fracionamento e acondicionamento associada · 4635499 - Comércio atacadista de bebidas não especificadas anteriormente · 4636201 - Comércio atacadista de fumo beneficiado · 4636202 - Comércio atacadista de cigarros · 4637101 - Comércio atacadista de café torrado · 4637102 - Comércio atacadista de açúcar · 4637103 - Comércio atacadista de óleos e gorduras · 4637104 - Comércio atacadista de pães · 4637105 - Comércio atacadista de massas alimentícias · 4637106 - Comércio atacadista de sorvetes · 4637107 - Comércio atacadista de chocolates · 4637199 - Comércio atacadista especializado em outros produtos alimentícios não especificados anteriormente · 4639701 - Comércio atacadista de produtos alimentícios em geral · 4639701 - - Comércio atacadista de produtos alimentícios em geral · 4639702 - Comércio atacadista de produtos alimentícios em geral · 4641901 - Comércio atacadista de tecidos · 4641902 - Comércio atacadista de artigos de cama · 4641903 - Comércio atacadista de artigos de armarinho · 4642701 - Comércio atacadista de artigos do vestuário e acessórios · 4642702 - Comércio atacadista de roupas e acessórios para uso profissional e de segurança do trabalho · 4642702 - - Comércio atacadista de roupas e acessórios para uso profissional e de segurança do trabalho · 4643501 - Comércio atacadista de calçados · 4643502 - Comércio atacadista de bolsas · 4644301 - Comércio atacadista de medicamentos e drogas de uso humano · 4644302 - Comércio atacadista de medicamentos e drogas de uso veterinário · 4645101 - Comércio atacadista de instrumentos e materiais para uso médico · 4645102 - Comércio atacadista de próteses e artigos de ortopedia · 4645103 - Comércio atacadista de produtos odontológicos · 4646001 - Comércio atacadista de cosméticos e produtos de perfumaria · 4646002 - Comércio atacadista de produtos de higiene pessoal · 4647801 - Comércio atacadista de artigos de escritório e de papelaria · 4647802 - Comércio atacadista de livros · 4649401 - Comércio atacadista de equipamentos elétricos de uso pessoal e doméstico · 4649402 - Comércio atacadista de aparelhos eletrônicos de uso pessoal e doméstico · 4649403 - Comércio atacadista de bicicletas · 4649404 - Comércio atacadista de móveis e artigos de colchoaria · 4649405 - Comércio atacadista de artigos de tapeçaria; persianas e cortinas · 4649406 - Comércio atacadista de lustres · 4649407 - Comércio atacadista de filmes · 4649408 - Comércio atacadista de produtos de higiene · 4649409 - Comércio atacadista de produtos de higiene · 4649410 - Comércio atacadista de jóias · 4649499 - Comércio atacadista de outros equipamentos e artigos de uso pessoal e doméstico não especificados anteriormente · 4649499 - - Comércio atacadista de outros equipamentos e artigos de uso pessoal e doméstico não especificados anteriormente · 4651601 - Comércio atacadista de equipamentos de informática · 4651602 - Comércio atacadista de suprimentos para informática · 4651602 - - Comércio atacadista de suprimentos para informática · 4652400 - Comércio atacadista de componentes eletrônicos e equipamentos de telefonia e comunicação · 4661300 - Comércio atacadista de máquinas · 4662100 - Comércio atacadista de máquinas · 4663000 - Comércio atacadista de máquinas e equipamentos para uso industrial; partes e peças · 4664800 - Comércio atacadista de máquinas · 4665600 - Comércio atacadista de máquinas e equipamentos para uso comercial; partes e peças · 4669901 - Comércio atacadista de bombas e compressores; partes e peças · 4669999 - Comércio atacadista de outras máquinas e equipamentos não especificados anteriormente; partes e peças · 4671100 - Comércio atacadista de madeira e produtos derivados · 4672900 - Comércio atacadista de ferragens e ferramentas · 4672900 - - Comércio atacadista de ferragens e ferramentas · 4673700 - Comércio atacadista de material elétrico · 4674500 - Comércio atacadista de cimento · 4679601 - Comércio atacadista de tintas · 4679602 - Comércio atacadista de mármores e granitos · 4679603 - Comércio atacadista de vidros · 4679604 - Comércio atacadista especializado de materiais de construção não especificados anteriormente · 4679699 - Comércio atacadista de materiais de construção em geral · 4679699 - - Comércio atacadista de materiais de construção em geral · 4681801 - Comércio atacadista de álcool carburante · 4681802 - Comércio atacadista de combustíveis realizado por transportador retalhista (TRR) · 4681803 - Comércio atacadista de combustíveis de origem vegetal · 4681804 - Comércio atacadista de combustíveis de origem mineral em bruto · 4681805 - Comércio atacadista de lubrificantes · 4682600 - Comércio atacadista de gás liquefeito de petróleo (GLP) · 4683400 - Comércio atacadista de defensivos agrícolas · 4684201 - Comércio atacadista de resinas e elastômeros · 4684202 - Comércio atacadista de solventes · 4684299 - Comércio atacadista de outros produtos químicos e petroquímicos não especificados anteriormente · 4685100 - Comércio atacadista de produtos siderúrgicos e metalúrgicos · 4686901 - Comércio atacadista de papel e papelão em bruto · 4686902 - Comércio atacadista de embalagens · 4687701 - Comércio atacadista de resíduos de papel e papelão · 4687702 - - Comércio atacadista de resíduos e sucatas não-metálicos · 4687702 - Comércio atacadista de resíduos e sucatas não metálicos · 4687703 - Comércio atacadista de resíduos e sucatas metálicos · 4689301 - Comércio atacadista de produtos da extração mineral · 4689302 - Comércio atacadista de fios e fibras beneficiados · 4689399 - Comércio atacadista especializado em outros produtos intermediários não especificados anteriormente · 4691500 - Comércio atacadista de mercadorias em geral · 4692300 - Comércio atacadista de mercadorias em geral · 4693100 - Comércio atacadista de mercadorias em geral · 4711301 - Comércio varejista de mercadorias em geral · 4711302 - Comércio varejista de mercadorias em geral · 4712100 - Comércio varejista de mercadorias em geral · 4713001 - Lojas de departamentos ou magazines · 4713002 - Lojas de variedades · 4713004 - Lojas de departamentos ou magazines · 4713005 - Lojas francas (Duty Free) de aeroportos · 4721102 - Padaria e confeitaria com predominância de revenda · 4721103 - Comércio varejista de laticínios e frios · 4721104 - Comércio varejista de doces · 4722901 - Comércio varejista de carnes - açougues · 4722902 - Peixaria · 4723700 - Comércio varejista de bebidas · 4724500 - Comércio varejista de hortifrutigranjeiros · 4729601 - Tabacaria · 4729602 - Comércio varejista de mercadorias em lojas de conveniência · 4729699 - Comércio varejista de produtos alimentícios em geral ou especializado em produtos alimentícios não especificados anteriormente · 4731800 - Comércio varejista de combustíveis para veículos automotores · 4732600 - Comércio varejista de lubrificantes · 4732600 - - Comércio varejista de lubrificantes · 4741500 - Comércio varejista de tintas e materiais para pintura · 4742300 - Comércio varejista de material elétrico · 4743100 - Comércio varejista de vidros · 4744001 - Comércio varejista de ferragens e ferramentas · 4744002 - Comércio varejista de madeira e artefatos · 4744003 - Comércio varejista de materiais hidráulicos · 4744004 - Comércio varejista de cal · 4744005 - Comércio varejista de materiais de construção não especificados anteriormente · 4744006 - Comércio varejista de pedras para revestimento · 4744099 - Comércio varejista de materiais de construção em geral · 4744099 - - Comércio varejista de materiais de construção em geral · 4751201 - Comércio varejista especializado de equipamentos e suprimentos de informática · 4751202 - Recarga de cartuchos para equipamentos de informática · 4752100 - Comércio varejista especializado de equipamentos de telefonia e comunicação · 4752100 - - Comércio varejista especializado de equipamentos de telefonia e comunicação · 4753900 - Comércio varejista especializado de eletrodomésticos e equipamentos de áudio e vídeo · 4754701 - Comércio varejista de móveis · 4754702 - Comércio varejista de artigos de colchoaria · 4754703 - Comércio varejista de artigos de iluminação · 4754703 - - Comércio varejista de artigos de iluminação · 4755501 - Comércio varejista de tecidos · 4755502 - Comercio varejista de artigos de armarinho · 4755503 - Comercio varejista de artigos de cama · 4756300 - Comércio varejista especializado de instrumentos musicais e acessórios · 4757100 - Comércio varejista especializado de peças e acessórios para aparelhos eletroeletrônicos para uso doméstico · 4759801 - Comércio varejista de artigos de tapeçaria · 4759899 - - Comércio varejista de outros artigos de uso pessoal e doméstico não especificados anteriormente · 4759899 - Comércio varejista de outros artigos de uso doméstico não especificados anteriormente · 4761001 - Comércio varejista de livros · 4761002 - Comércio varejista de jornais e revistas · 4761003 - Comércio varejista de artigos de papelaria · 4762800 - Comércio varejista de discos · 4763601 - Comércio varejista de brinquedos e artigos recreativos · 4763601 - - Comércio varejista de brinquedos e artigos recreativos · 4763602 - Comércio varejista de artigos esportivos · 4763603 - Comércio varejista de bicicletas e triciclos; peças e acessórios · 4763604 - Comércio varejista de artigos de caça · 4763605 - Comércio varejista de embarcações e outros veículos recreativos; peças e acessórios · 4771701 - Comércio varejista de produtos farmacêuticos · 4771702 - Comércio varejista de produtos farmacêuticos · 4771703 - Comércio varejista de produtos farmacêuticos homeopáticos · 4771704 - Comércio varejista de medicamentos veterinários · 4771704 - - Comércio varejista de medicamentos veterinários · 4772500 - Comércio varejista de cosméticos · 4773300 - Comércio varejista de artigos médicos e ortopédicos · 4774100 - Comércio varejista de artigos de óptica · 4781400 - Comércio varejista de artigos do vestuário e acessórios · 4782201 - Comércio varejista de calçados · 4782202 - Comércio varejista de artigos de viagem · 4783101 - Comércio varejista de artigos de joalheria · 4783102 - Comércio varejista de artigos de relojoaria · 4784900 - Comércio varejista de gás liqüefeito de petróleo (GLP) · 4785701 - Comércio varejista de antiguidades · 4785799 - Comércio varejista de outros artigos usados · 4789001 - Comércio varejista de suvenires · 4789002 - Comércio varejista de plantas e flores naturais · 4789003 - Comércio varejista de objetos de arte · 4789004 - Comércio varejista de animais vivos e de artigos e alimentos para animais de estimação · 4789005 - Comércio varejista de produtos saneantes domissanitários · 4789006 - Comércio varejista de fogos de artifício e artigos pirotécnicos · 4789007 - Comércio varejista de equipamentos para escritório · 4789008 - Comércio varejista de artigos fotográficos e para filmagem · 4789009 - Comércio varejista de armas e munições · 4789099 - Comércio varejista de outros produtos não especificados anteriormente · 4789099 - - Comércio varejista de outros produtos não especificados anteriormente · 4911600 - Transporte ferroviário de carga · 4912401 - Transporte ferroviário de passageiros intermunicipal e interestadual · 4912402 - Transporte ferroviário de passageiros municipal e em região metropolitana · 4912403 - Transporte metroviário · 4921301 - Transporte rodoviário coletivo de passageiros · 4921302 - Transporte rodoviário coletivo de passageiros · 4922101 - Transporte rodoviário coletivo de passageiros · 4922102 - Transporte rodoviário coletivo de passageiros · 4922103 - Transporte rodoviário coletivo de passageiros · 4923001 - Serviço de táxi · 4923002 - Serviço de transporte de passageiros - locação de automóveis com motorista · 4924800 - Transporte escolar · 4929901 - Transporte rodoviário coletivo de passageiros · 4929902 - Transporte rodoviário coletivo de passageiros · 4929903 - Organização de excursões em veículos rodoviários próprios · 4929904 - Organização de excursões em veículos rodoviários próprios · 4929999 - Outros transportes rodoviários de passageiros não especificados anteriormente · 4930201 - Transporte rodoviário de carga · 4930202 - Transporte rodoviário de carga · 4930203 - Transporte rodoviário de produtos perigosos · 4930204 - Transporte rodoviário de mudanças · 4940000 - Transporte dutoviário · 4950700 - Trens turísticos · 5011401 - Transporte marítimo de cabotagem - Carga · 5011402 - Transporte marítimo de cabotagem - Passageiros · 5012201 - Transporte marítimo de longo curso - Carga · 5012202 - Transporte marítimo de longo curso - Passageiros · 5021101 - Transporte por navegação interior de carga · 5021102 - Transporte por navegação interior de carga · 5022001 - Transporte por navegação interior de passageiros em linhas regulares · 5022002 - Transporte por navegação interior de passageiros em linhas regulares · 5030101 - Navegação de apoio marítimo · 5030102 - Navegação de apoio portuário · 5030103 - Serviço de rebocadores e empurradores · 5091201 - Transporte por navegação de travessia · 5091202 - Transporte por navegação de travessia · 5099801 - Transporte aquaviário para passeios turísticos · 5099899 - Outros transportes aquaviários não especificados anteriormente · 5111100 - Transporte aéreo de passageiros regular · 5112901 - Serviço de táxi aéreo e locação de aeronaves com tripulação · 5112999 - Outros serviços de transporte aéreo de passageiros não regular · 5120000 - Transporte aéreo de carga · 5130700 - Transporte espacial · 5211701 - Armazéns gerais - emissão de warrant · 5211702 - Guarda-móveis · 5211702 - - Guarda-móveis · 5211799 - Depósitos de mercadorias para terceiros · 5212500 - Carga e descarga · 5221400 - Concessionárias de rodovias · 5222200 - Terminais rodoviários e ferroviários · 5223100 - Estacionamento de veículos · 5229001 - Serviços de apoio ao transporte por táxi · 5229002 - Serviços de reboque de veículos · 5229099 - Outras atividades auxiliares dos transportes terrestres não especificadas anteriormente · 5231101 - - Administração da infra-estrutura portuária · 5231101 - Administração da infraestrutura portuária · 5231102 - Operações de terminais · 5231102 - Atividades do Operador Portuário · 5231103 - Gestão de terminais aquaviários · 5232000 - Atividades de agenciamento marítimo · 5239701 - Serviços de praticagem · 5239799 - Atividades auxiliares dos transportes aquaviários não especificadas anteriormente · 5240101 - Operação dos aeroportos e campos de aterrissagem · 5240199 - Atividades auxiliares dos transportes aéreos · 5250801 - Comissaria de despachos · 5250802 - Atividades de despachantes aduaneiros · 5250803 - Agenciamento de cargas · 5250804 - Organização logística do transporte de carga · 5250804 - - Organização logística do transporte de carga · 5250805 - Operador de transporte multimodal - OTM · 5310501 - Atividades do Correio Nacional · 5310502 - - Atividades de franqueadas do Correio Nacional · 5310502 - Atividades de franqueadas e permissionárias do Correio Nacional · 5320201 - Serviços de malote não realizados pelo Correio Nacional · 5320202 - Serviços de entrega rápida · 5510801 - Hotéis · 5510802 - Apart-hotéis · 5510803 - Motéis · 5590601 - Albergues · 5590602 - Campings · 5590603 - Pensões (alojamento) · 5590699 - Outros alojamentos não especificados anteriormente · 5611201 - Restaurantes e similares · 5611202 - Bares e outros estabelecimentos especializados em servir bebidas · 5611203 - Lanchonetes · 5611204 - Bares e outros estabelecimentos especializados em servir bebidas · 5611205 - Bares e outros estabelecimentos especializados em servir bebidas · 5612100 - Serviços ambulantes de alimentação · 5620101 - Fornecimento de alimentos preparados preponderantemente para empresas · 5620102 - Serviços de alimentação para eventos e recepções - bufê · 5620103 - Cantinas - serviços de alimentação privativos · 5620104 - Fornecimento de alimentos preparados preponderantemente para consumo domiciliar · 5811500 - Edição de livros · 5812301 - Edição de jornais diários · 5812302 - Edição de jornais não diários · 5813100 - Edição de revistas · 5813100 - - Edição de revistas · 5819100 - Edição de cadastros · 5821200 - Edição integrada à impressão de livros · 5822101 - Edição integrada à impressão de jornais diários · 5822102 - Edição integrada à impressão de jornais não diários · 5823900 - Edição integrada à impressão de revistas · 5829800 - Edição integrada à impressão de cadastros · 5911101 - Estúdios cinematográficos · 5911102 - Produção de filmes para publicidade · 5911102 - - Produção de filmes para publicidade · 5911199 - Atividades de produção cinematográfica · 5912001 - Serviços de dublagem · 5912002 - Serviços de mixagem sonora em produção audiovisual · 5912099 - Atividades de pós-produção cinematográfica · 5913800 - Distribuição cinematográfica · 5914600 - Atividades de exibição cinematográfica · 5920100 - Atividades de gravação de som e de edição de música · 600001 - - Extração de petróleo e gás natural · 6010100 - Atividades de rádio · 6021700 - Atividades de televisão aberta · 6022501 - Programadoras · 6022502 - Atividades relacionadas à televisão por assinatura · 6110801 - Serviços de telefonia fixa comutada - STFC · 6110802 - Serviços de redes de transporte de telecomunicações - SRTT · 6110803 - Serviços de comunicação multimídia - SCM · 6110899 - Serviços de telecomunicações por fio não especificados anteriormente · 6120501 - Telefonia móvel celular · 6120502 - Serviço móvel especializado - SME · 6120599 - Serviços de telecomunicações sem fio não especificados anteriormente · 6130200 - Telecomunicações por satélite · 6141800 - Operadoras de televisão por assinatura por cabo · 6142600 - Operadoras de televisão por assinatura por micro-ondas · 6143400 - Operadoras de televisão por assinatura por satélite · 6190601 - Provedores de acesso às redes de comunicações · 6190602 - Provedores de voz sobre protocolo Internet - VOIP · 6190699 - Outras atividades de telecomunicações não especificadas anteriormente · 6201501 - Desenvolvimento de programas de computador sob encomenda · 6201502 - Web desing · 6202300 - Desenvolvimento e licenciamento de programas de computador customizáveis · 6203100 - Desenvolvimento e licenciamento de programas de computador não-customizáveis · 6203100 - Desenvolvimento e licenciamento de programas de computador não customizáveis · 6204000 - Consultoria em tecnologia da informação · 6209100 - Suporte técnico · 6311900 - Tratamento de dados · 6319400 - Portais · 6391700 - Agências de notícias · 6399200 - Outras atividades de prestação de serviços de informação não especificadas anteriormente · 6410700 - Banco Central · 6421200 - Bancos comerciais · 6422100 - Bancos múltiplos · 6423900 - Caixas econômicas · 6424701 - Bancos cooperativos · 6424702 - Cooperativas centrais de crédito · 6424703 - Cooperativas de crédito mútuo · 6424704 - Cooperativas de crédito rural · 6431000 - Bancos múltiplos · 6432800 - Bancos de investimento · 6433600 - Bancos de desenvolvimento · 6434400 - Agências de fomento · 6435201 - Sociedades de crédito imobiliário · 6435202 - Associações de poupança e empréstimo · 6435203 - Companhias hipotecárias · 6436100 - Sociedades de crédito · 6437900 - Sociedades de crédito ao microempreendedor · 6438701 - Bancos de câmbio · 6438799 - Outras instituições de intermediação não monetária não especificadas anteriormente · 6440900 - Arrendamento mercantil · 6450600 - Sociedades de capitalização · 6461100 - Holdings de instituições financeiras · 6462000 - Holdings de instituições não-financeiras · 6462000 - Holdings de instituições não financeiras · 6463800 - Outras sociedades de participação · 6470101 - Fundos de investimento · 6470102 - Fundos de investimento previdenciários · 6470103 - Fundos de investimento imobiliários · 6491300 - Sociedades de fomento mercantil - factoring · 6492100 - Securitização de créditos · 6493000 - Administração de consórcios para aquisição de bens e direitos · 6499901 - Clubes de investimento · 6499902 - Sociedades de investimento · 6499903 - Fundo garantidor de crédito · 6499904 - Caixas de financiamento de corporações · 6499905 - Concessão de crédito pelas OSCIP · 6499999 - Outras atividades de serviços financeiros não especificadas anteriormente · 6511101 - Sociedade seguradora de seguros vida · 6511102 - Planos de auxílio-funeral · 6512000 - Seguros não-vida · 6512000 - Sociedade seguradora de seguros não vida · 6520100 - Sociedade seguradora de seguros-saúde · 6530800 - Resseguros · 6541300 - Previdência complementar fechada · 6542100 - Previdência complementar aberta · 6550200 - Planos de saúde · 6611801 - Bolsa de valores · 6611802 - Bolsa de mercadorias · 6611803 - Bolsa de mercadorias e futuros · 6611804 - Administração de mercados de balcão organizados · 6612601 - Corretoras de títulos e valores mobiliários · 6612602 - Distribuidoras de títulos e valores mobiliários · 6612603 - Corretoras de câmbio · 6612604 - Corretoras de contratos de mercadorias · 6612605 - Agentes de investimentos em aplicações financeiras · 6613400 - Administração de cartões de crédito · 6619301 - Serviços de liquidação e custódia · 6619302 - Correspondentes de instituições financeiras · 6619303 - Representações de bancos estrangeiros · 6619304 - Caixas eletrônicos · 6619305 - Operadoras de cartões de débito · 6619399 - Outras atividades auxiliares dos serviços financeiros não especificadas anteriormente · 6621501 - Peritos e avaliadores de seguros · 6621502 - Auditoria e consultoria atuarial · 6622300 - Corretores e agentes de seguros · 6629100 - Atividades auxiliares dos seguros · 6630400 - Atividades de administração de fundos por contrato ou comissão · 6810201 - Compra e venda de imóveis próprios · 6810202 - Aluguel de imóveis próprios · 6810203 - Loteamento de imóveis próprios · 6821801 - Corretagem na compra e venda e avaliação de imóveis · 6821802 - Corretagem no aluguel de imóveis · 6822600 - Gestão e administração da propriedade imobiliária · 6911701 - Serviços advocatícios · 6911702 - Atividades auxiliares da justiça · 6911703 - Agente de propriedade industrial · 6912500 - Cartórios · 6920601 - Atividades de contabilidade · 6920602 - Atividades de consultoria e auditoria contábil e tributária · 7020400 - Atividades de consultoria em gestão empresarial · 7111100 - Serviços de arquitetura · 7112000 - Serviços de engenharia · 7119701 - Serviços de cartografia · 7119702 - Atividades de estudos geológicos · 7119703 - Serviços de desenho técnico relacionados à arquitetura e engenharia · 7119704 - Serviços de perícia técnica relacionados à segurança do trabalho · 7119799 - Atividades técnicas relacionadas à engenharia e arquitetura não especificadas anteriormente · 7119799 - - Atividades técnicas relacionadas à engenharia e arquitetura não especificadas anteriormente · 7120100 - Testes e análises técnicas · 7210000 - Pesquisa e desenvolvimento experimental em ciências físicas e naturais · 7220700 - Pesquisa e desenvolvimento experimental em ciências sociais e humanas · 729404 - - Extração de minérios de cobre · 7311400 - Agências de publicidade · 7312200 - Agenciamento de espaços para publicidade · 7319001 - Criação de estandes para feiras e exposições · 7319002 - Promoção de vendas · 7319003 - Marketing direto · 7319004 - Consultoria em publicidade · 7319099 - Outras atividades de publicidade não especificadas anteriormente · 7319099 - - Outras atividades de publicidade não especificadas anteriormente · 7320300 - Pesquisas de mercado e de opinião pública · 7320300 - - Pesquisas de mercado e de opinião pública · 7410202 - Design de interiores · 7410203 - - Design de produto · 7410203 - Desing de produto · 7410299 - Atividades de desing não especificadas anteriormente · 7420001 - Atividades de produção de fotografias · 7420002 - Atividades de produção de fotografias aéreas e submarinas · 7420003 - Laboratórios fotográficos · 7420004 - Filmagem de festas e eventos · 7420005 - Serviços de microfilmagem · 7490101 - Serviços de tradução · 7490102 - Escafandria e mergulho · 7490103 - Serviços de agronomia e de consultoria às atividades agrícolas e pecuárias · 7490104 - Atividades de intermediação e agenciamento de serviços e negócios em geral · 7490105 - Agenciamento de profissionais para atividades esportivas · 7490199 - Outras atividades profissionais · 7500100 - Atividades veterinárias · 7711000 - Locação de automóveis sem condutor · 7719501 - Locação de embarcações sem tripulação · 7719502 - Locação de aeronaves sem tripulação · 7719599 - Locação de outros meios de transporte não especificados anteriormente · 7721700 - Aluguel de equipamentos recreativos e esportivos · 7722500 - Aluguel de fitas de vídeo · 7723300 - Aluguel de objetos do vestuário · 7729201 - Aluguel de aparelhos de jogos eletrônicos · 7729202 - Aluguel de móveis · 7729203 - Aluguel de material médico · 7729299 - Aluguel de outros objetos pessoais e domésticos não especificados anteriormente · 7731400 - Aluguel de máquinas e equipamentos agrícolas sem operador · 7732201 - Aluguel de máquinas e equipamentos para construção sem operador · 7732202 - Aluguel de andaimes · 7733100 - Aluguel de máquinas e equipamentos para escritório · 7733100 - - Aluguel de máquinas e equipamentos para escritórios · 7739001 - Aluguel de máquinas e equipamentos para extração de minérios e petróleo · 7739002 - Aluguel de equipamentos científicos · 7739003 - Aluguel de palcos · 7739099 - Aluguel de outras máquinas e equipamentos comerciais e industriais não especificados anteriormente · 7740300 - - Gestão de ativos intangíveis não-financeiros · 7740300 - Gestão de ativos intangíveis não financeiros · 7810800 - Seleção e agenciamento de mão-de-obra · 7810800 - Seleção e agenciamento de mão de obra · 7820500 - - Locação de mão-de-obra temporária · 7820500 - Locação de mão de obra temporária · 7830200 - Fornecimento e gestão de recursos humanos para terceiros · 7911200 - Agências de viagens · 7912100 - Operadores turísticos · 7990200 - Serviços de reservas e outros serviços de turismo não especificados anteriormente · 8011101 - Atividades de vigilância e segurança privada · 8011102 - Serviços de adestramento de cães de guarda · 8012900 - Atividades de transporte de valores · 8020001 - Atividades de monitoramento de sistemas de segurança eletrônico · 8020001 - - Atividades de monitoramento de sistemas de segurança eletrônico · 8020002 - Outras atividades de serviços de segurança · 8030700 - Atividades de investigação particular · 8111700 - Serviços combinados para apoio a edifícios · 8112500 - Condomínios prediais · 8121400 - Limpeza em prédios e em domicílios · 8122200 - Imunização e controle de pragas urbanas · 8129000 - Atividades de limpeza não especificadas anteriormente · 8130300 - Atividades paisagísticas · 8211300 - Serviços combinados de escritório e apoio administrativo · 8219901 - Fotocópias · 8219999 - Preparação de documentos e serviços especializados de apoio administrativo não especificados anteriormente · 8220200 - Atividades de teleatendimento · 8230001 - Serviços de organização de feiras · 8230002 - Casas de festas e eventos · 8291100 - - Atividades de cobranças e informações cadastrais · 8291100 - Atividades de cobrança e informações cadastrais · 8292000 - Envasamento e empacotamento sob contrato · 8299701 - Medição de consumo de energia elétrica · 8299702 - Emissão de vales-alimentação · 8299703 - Serviços de gravação de carimbos · 8299704 - Leiloeiros independentes · 8299705 - Serviços de levantamento de fundos sob contrato · 8299706 - Casas lotéricas · 8299707 - Salas de acesso à Internet · 8299799 - Outras atividades de serviços prestados principalmente às empresas não especificadas anteriormente · 8299799 - - Outras atividades de serviços prestados principalmente às empresas não especificadas anteriormente · 8411600 - Administração pública em geral · 8412400 - Regulação das atividades de saúde · 8413200 - Regulação das atividades econômicas · 8421300 - Relações exteriores · 8422100 - Defesa · 8422100 - - Defesa · 8423000 - Justiça · 8424800 - Segurança e ordem pública · 8425600 - Defesa Civil · 8430200 - Seguridade social obrigatória · 8511200 - Educação infantil - creche · 8512100 - Educação infantil - pré-escola · 8513900 - Ensino fundamental · 8520100 - Ensino médio · 8531700 - Educação superior - graduação · 8532500 - Educação superior - graduação e pós-graduação · 8533300 - Educação superior - pós-graduação e extensão · 8541400 - Educação profissional de nível técnico · 8541400 - - Educação profissional de nível técnico · 8542200 - Educação profissional de nível tecnológico · 8550301 - Administração de caixas escolares · 8550302 - Atividades de apoio à educação · 8591100 - Ensino de esportes · 8592901 - Ensino de dança · 8592902 - Ensino de artes cênicas · 8592903 - Ensino de música · 8592999 - Ensino de arte e cultura não especificado anteriormente · 8593700 - Ensino de idiomas · 8599601 - Formação de condutores · 8599602 - Cursos de pilotagem · 8599603 - Treinamento em informática · 8599604 - Treinamento em desenvolvimento profissional e gerencial · 8599605 - Cursos preparatórios para concursos · 8599699 - Outras atividades de ensino não especificadas anteriormente · 8610101 - Atividades de atendimento hospitalar · 8610102 - Atividades de atendimento em pronto-socorro e unidades hospitalares para atendimento a urgências · 8621601 - UTI móvel · 8621602 - Serviços móveis de atendimento a urgências · 8622400 - Serviços de remoção de pacientes · 8630501 - Atividade médica ambulatorial com recursos para realização de procedimentos cirúrgicos · 8630502 - Atividade médica ambulatorial com recursos para realização de exames complementares · 8630503 - Atividade médica ambulatorial restrita a consultas · 8630504 - Atividade odontológica · 8630506 - Serviços de vacinação e imunização humana · 8630507 - Atividades de reprodução humana assistida · 8630599 - Atividades de atenção ambulatorial não especificadas anteriormente · 8640201 - Laboratórios de anatomia patológica e citológica · 8640202 - Laboratórios clínicos · 8640203 - Serviços de diálise e nefrologia · 8640204 - Serviços de tomografia · 8640205 - Serviços de diagnóstico por imagem com uso de radiação ionizante · 8640206 - Serviços de ressonância magnética · 8640207 - Serviços de diagnóstico por imagem sem uso de radiação ionizante · 8640208 - Serviços de diagnóstico por registro gráfico - ECG · 8640209 - Serviços de diagnóstico por métodos ópticos - endoscopia e outros exames análogos · 8640210 - Serviços de quimioterapia · 8640211 - Serviços de radioterapia · 8640212 - Serviços de hemoterapia · 8640213 - Serviços de litotripsia · 8640214 - Serviços de bancos de células e tecidos humanos · 8640299 - Atividades de serviços de complementação diagnóstica e terapêutica não especificadas anteriormente · 8650001 - Atividades de enfermagem · 8650002 - Atividades de profissionais da nutrição · 8650003 - Atividades de psicologia e psicanálise · 8650004 - Atividades de fisioterapia · 8650005 - Atividades de terapia ocupacional · 8650006 - Atividades de fonoaudiologia · 8650007 - Atividades de terapia de nutrição enteral e parenteral · 8650099 - Atividades de profissionais da área de saúde não especificadas anteriormente · 8660700 - Atividades de apoio à gestão de saúde · 8690901 - Atividades de práticas integrativas e complementares em saúde humana · 8690902 - Atividades de bancos de leite humano · 8690903 - Atividades de acupuntura · 8690904 - Atividades de podologia · 8690999 - Outras atividades de atenção à saúde humana não especificadas anteriormente · 8711501 - Clínicas e residências geriátricas · 8711502 - Instituições de longa permanência para idosos · 8711503 - Atividades de assistência a deficientes físicos · 8711504 - Centros de apoio a pacientes com câncer e com AIDS · 8711505 - Condomínios residenciais para idosos · 8712300 - Atividades de fornecimento de infra-estrutura de apoio e assistência a paciente no domicílio · 8712300 - Atividades de fornecimento de infraestrutura de apoio e assistência a paciente no domicílio · 8720401 - Atividades de centros de assistência psicossocial · 8720499 - Atividades de assistência psicossocial e à saúde a portadores de distúrbios psíquicos · 8730101 - Orfanatos · 8730102 - Albergues assistenciais · 8730199 - Atividades de assistência social prestadas em residências coletivas e particulares não especificadas anteriormente · 8730199 - - Atividades de assistência social prestadas em residências coletivas e particulares não especificadas anteriormente · 8800600 - Serviços de assistência social sem alojamento · 8800600 - - Serviços de assistência social sem alojamento · 9001901 - Produção teatral · 9001902 - Produção musical · 9001903 - Produção de espetáculos de dança · 9001904 - Produção de espetáculos circenses · 9001905 - Produção de espetáculos de rodeios · 9001906 - Atividades de sonorização e de iluminação · 9001999 - - Artes cênicas · 9001999 - Artes cênicas · 9002701 - - Atividades de artistas plásticos · 9002701 - Atividades de artistas plásticos · 9002702 - Restauração de obras de arte · 9003500 - Gestão de espaços para artes cênicas · 9101500 - Atividades de bibliotecas e arquivos · 9102301 - Atividades de museus e de exploração de lugares e prédios históricos e atrações similares · 9102302 - Restauração e conservação de lugares e prédios históricos · 9103100 - Atividades de jardins botânicos · 9200301 - Casas de bingo · 9200302 - Exploração de apostas em corridas de cavalos · 9200399 - Exploração de jogos de azar e apostas não especificados anteriormente · 9311500 - Gestão de instalações de esportes · 9312300 - Clubes sociais · 9313100 - Atividades de condicionamento físico · 9319101 - Produção e promoção de eventos esportivos · 9319199 - Outras atividades esportivas não especificadas anteriormente · 9321200 - Parques de diversão e parques temáticos · 9329801 - Discotecas · 9329802 - Exploração de boliches · 9329803 - Exploração de jogos de sinuca · 9329804 - Exploração de jogos eletrônicos recreativos · 9329899 - Outras atividades de recreação e lazer não especificadas anteriormente · 9411100 - Atividades de organizações associativas patronais e empresariais · 9412001 - Atividades de fiscalização profissional · 9412099 - Outras atividades associativas profissionais · 9420100 - Atividades de organizações sindicais · 9430800 - Atividades de associações de defesa de direitos sociais · 9491000 - Atividades de organizações religiosas ou filosóficas · 9492800 - Atividades de organizações políticas · 9493600 - Atividades de organizações associativas ligadas à cultura e à arte · 9493600 - - Atividades de organizações associativas ligadas à cultura e à arte · 9499500 - Atividades associativas não especificadas anteriormente · 9499500 - - Atividades associativas não especificadas anteriormente · 9511800 - Reparação e manutenção de computadores e de equipamentos periféricos · 9512600 - Reparação e manutenção de equipamentos de comunicação · 9521500 - Reparação e manutenção de equipamentos eletroeletrônicos de uso pessoal e doméstico · 9521500 - - Reparação e manutenção de equipamentos eletroeletrônicos de uso pessoal e doméstico · 9529101 - Reparação de calçados · 9529102 - Chaveiros · 9529103 - Reparação de relógios · 9529104 - - Reparação de bicicletas · 9529104 - Reparação de bicicletas · 9529105 - Reparação de artigos do mobiliário · 9529105 - - Reparação de artigos do mobiliário · 9529106 - Reparação de jóias · 9529199 - Reparação e manutenção de outros objetos e equipamentos pessoais e domésticos não especificados anteriormente · 9601701 - Lavanderias · 9601702 - Tinturarias · 9601702 - - Tinturarias · 9601703 - Toalheiros · 9602501 - Cabeleireiros · 9602502 - Atividades de estética e outros serviços de cuidados com a beleza · 9603301 - Gestão e manutenção de cemitérios · 9603302 - Serviços de cremação · 9603303 - Serviços de sepultamento · 9603304 - Serviços de funerárias · 9603305 - Serviços de somatoconservação · 9603399 - Atividades funerárias e serviços relacionados não especificados anteriormente · 9609202 - Agências matrimoniais · 9609204 - Exploração de máquinas de serviços pessoais acionadas por moeda · 9609205 - Atividades de sauna e banhos · 9609206 - Serviços de tatuagem e colocação de piercing · 9609207 - Alojamento de animais domésticos · 9609208 - Higiene e embelezamento de animais domésticos · 9609299 - Outras atividades de serviços pessoais não especificadas anteriormente · 9609299 - - Outras atividades de serviços pessoais não especificadas anteriormente · 9700500 - Serviços domésticos · 9900800 - - Organismos internacionais e outras instituições extraterritoriais · 990403 - - Atividades de apoio à extração de minerais não-metálicos |
| Quadro Societário (`UF_CRM_110_1759960460511`) | texto |  |  |  |
| Telefone Principal (`UF_CRM_110_1760283156957`) | texto |  |  |  |
| Telefone Secundario (`UF_CRM_110_1760283166828`) | texto |  |  |  |

### Stakeholders (Empresas) (1328) — 4 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| DEPARTAMENTO / PROSPECÇÃO (`UF_CRM_112_1763817628`) | lista |  | sim | COMPRAS · MARKETING · RECURSOS HUMANOS |
| CARGO / PROSPECÇÃO (`UF_CRM_112_1763817906`) | lista |  | sim | DIRETOR (A) · GERENTE · COORDENADOR (A) · SUPERVISOR (A) · HEAD |
| EMPRESA / CAPTAÇÃO / STAKEHOLDERS (`UF_CRM_112_1763818479`) | vínculo CRM |  |  | COMPANY |
| CONTATO  (`UF_CRM_112_1773346497`) | vínculo CRM |  |  | CONTACT |

### Produtos (1466) — 0 campos

_Sem campos personalizados._

### Colaboradores | Concorrentes | Fornecedores (1816) — 0 campos

_Sem campos personalizados._

### Concorrentes | Inteligência Dados (1820) — 0 campos

_Sem campos personalizados._

### Modelagem | Concorrentes (1824) — 0 campos

_Sem campos personalizados._

## 3. Orçamento / Arte


### Orçamento (7) — 28 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| STATUS / CRIAÇÃO / ARTE (`UF_CRM_QUOTE_1760358410084`) | lista |  |  | AGUARDANDO / FILA / CRIAÇÃO · FILA / CRIAÇÃO / LAYOUTS · PRIORIDADES / CRIAÇÃO / LAYOUT · EM CRIAÇÃO / LAYOUT · CORREÇÃO / LAYOUT · APROVAÇÃO / COORDENADOR · APROVADO / COORDENADOR · LAYOUT / ENVIADO / VENDEDOR · LAYOUT / APROVADO / CLIENTE · PENDÊNCIAS / ARTES |
| DATA/HORA / SOLICITAÇÃO / ARTE (`UF_CRM_QUOTE_1760358556291`) | data e hora |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_QUOTE_1760383344678`) | lista |  |  | SIM |
| PREVISÃO / FECHAMENTO / NEGÓCIO (`UF_CRM_QUOTE_1760384640780`) | data |  |  |  |
| TEMPERATURA / NEGOCIAÇÃO (`UF_CRM_QUOTE_1760384910652`) | lista |  |  | FRIO ⛄ · MORNO  · QUENTE  |
| FORMA / PAGAMENTO (`UF_CRM_QUOTE_1760451031673`) | lista |  |  | PIX - TRANSFERÊNCIA BANCÁRIA · BOLETO BANCÁRIO |
| PRAZO / PAGAMENTO (`UF_CRM_QUOTE_1760451860459`) | lista |  |  | 21 DIAS / APARTIR DA ENTREGA DO PEDIDO · 28 DIAS / APARTIR DA ENTREGA DO PEDIDO · 50% ENTRADA / 50% APÓS A ENTREGA DO PEDIDO |
| FRETE (`UF_CRM_QUOTE_1760453458739`) | lista |  |  | CIF / FRETE GRÁTIS · FOB / FRETE REPASSADO AO CLIENTE · FOB / FRETE REPASSADO AO CLIENTE / VALOR PRÉ NEGOCIADO |
| MOTIVO / CORREÇÃO / LAYOUT (`UF_CRM_QUOTE_1760996289`) | lista |  |  | LOGO / DESPROPORCIONAL · LOGO / FORA DO LOCAL · COR / ERRADA · TÉCNICA GRAVAÇÃO / ERRADA |
| VALOR / FRETE FOB / PRÉ NEGOCIADO (`UF_CRM_QUOTE_1761224176011`) | dinheiro |  |  |  |
| ENVIAR / PROPOSTA / ORÇAMENTO (`UF_CRM_1761568669`) | lista |  |  | WHATSAPP · WHATSAPP + EMAIL · E-MAIL |
| PRIMEIRA / NEGOCIAÇÃO (`UF_CRM_QUOTE_1762461320425`) | lista |  |  | SIM |
| COMPRADOR / CONECTADO (`UF_CRM_1762466850`) | lista |  |  | SIM |
| PRAZO / ENVIAR ORÇAMENTO (`UF_CRM_1762780737`) | data e hora |  |  |  |
| PRIORIDADE / ORÇAMENTO (`UF_CRM_1762862756`) | lista |  |  | ALTA / PRIORIDADE · MÉDIA / PRIORIDADE · BAIXA / PRIORIDADE |
| DATA/HORA / ENVIO ARTE / APROVAÇÃO VENDEDOR (`UF_CRM_QUOTE_1762864310`) | data e hora |  |  |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_QUOTE_1763032699`) | vínculo CRM |  | sim | DYNAMIC_2054 |
| ARTES / MOCK UP (`UF_CRM_QUOTE_1763967934850`) | arquivo |  | sim |  |
| BRIEFING / LAYOUT / CRIAÇÃO (`UF_CRM_QUOTE_1764180092252`) | texto |  |  |  |
| ARQUIVO / LOGO (`UF_CRM_QUOTE_1764359128`) | link |  | sim |  |
| PROPOSTA / COMERCIAL (`UF_CRM_QUOTE_1765016616`) | arquivo |  | sim |  |
| #AUTOMAÇÃO / SOLICITAÇÃO DE LAYOUT RODOU? (`UF_CRM_QUOTE_1765885359`) | sim/não |  |  |  |
| #AUTOMAÇÃO / CORREÇÃO DE LAYOUT JÁ RODOU? (`UF_CRM_QUOTE_1765885472`) | sim/não |  |  |  |
| PRAZO / ENTREGA (`UF_CRM_QUOTE_1765886120`) | lista |  |  | 14 DIAS / APÓS APROVAÇÃO PROPOSTA E LAYOUT · 21 DIAS / APÓS APROVAÇÃO PROPOSTA E LAYOUT · 28 DIAS / APÓS APROVAÇÃO PROPOSTA E LAYOUT · 45 DIAS / APÓS APROVAÇÃO PROPOSTA E LAYOUT |
| #AUTOMAÇÃO / GIFTSSTORE (`UF_CRM_QUOTE_1771506036`) | texto |  |  |  |
| ID Card Artes (Layout) (`UF_CRM_CARD_ARTES_ID`) | texto |  |  |  |
| ORIGEM / CLIENTE (`UF_CRM_SOURCE_ID`) | lista |  |  | PROSPECÇÃO / COMERCIAL / SDR · PROSPECÇÃO / COMERCIAL / CLOSER · PROSPECÇÃO / AGENTE IA · MARKETING / WHATSAPP · MARKETING / E-MAIL · MARKETING / SMS · PUBLICIDADE / GOOGLE · PUBLICIDADE / GUIAS E PORTAIS · PUBLICIDADE / LINKEDIN · PUBLICIDADE / INSTAGRAM · INDICAÇÃO / OUTRO CLIENTE · EXPOSIÇÃO / FEIRAS E EVENTOS · ORGÂNICO / GOOGLE · ORGÂNICO / SITE |
| #AUTOMAÇÃO / ID CARD / COORDENAÇÃO (`UF_CRM_24_1761157736`) | texto |  |  |  |

### Item | Orçamento (2284) — 0 campos

_Sem campos personalizados._

### Cotações | Comercial (2018) — 32 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| FORNECEDOR / PRINCIPAL (`UF_CRM_404_1767034417`) | vínculo CRM |  |  | COMPANY |
| DATA/HORA / COTAÇÃO (`UF_CRM_404_1767035011`) | data e hora |  |  |  |
| VENDEDOR / CLOSER (`UF_CRM_404_1767035082`) | colaborador |  |  |  |
| VALOR / UNITÁRIO (`UF_CRM_404_1767035186`) | dinheiro |  |  |  |
| VALOR / TOTAL (`UF_CRM_404_1767035209`) | dinheiro |  |  |  |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_404_1767035247`) | lista |  | sim | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| QDE. / ÍTENS / COTAÇÃO (`UF_CRM_404_1767035322`) | texto |  |  |  |
| GRUPO / COR / ÍTEM (`UF_CRM_404_1767035448`) | lista |  | sim | C20 / AMARELO · C10 / AZUL · C30 / VERMELHO |
| RAMO DE ATIVIDADE / FORNECEDOR / PRODUTO (`UF_CRM_404_1767036497`) | lista |  | sim | AGENDA E CADERNO / INDÚSTRIA GRÁFICA · COBRE / UTENSÍLIOS / FABRICANTE · SQUEEZE / PLÁSTICO / FABRICANTE |
| GRUPO / PRODUÇÃO (`UF_CRM_404_1767036626`) | lista |  |  | PRONTA ENTREGA / LISO · FABRICADO / LISO · FABRICADO / PERSONALIZADO |
| NUANCE / COR / ÍTEM (`UF_CRM_404_1767036684`) | lista |  | sim | LEITOSO · TRANSLÚCIDO · ESCURO · CLARO |
| FOTO / MOCKUP / COTAÇÃO (`UF_CRM_404_1767036783`) | arquivo |  | sim |  |
| PRAZO / ENTREGA / COTAÇÃO (`UF_CRM_404_1767042724`) | texto |  |  |  |
| TEXTO / COTAÇÃO (`UF_CRM_404_1767092570`) | lista |  |  | TEXTO 01 / Oi {contato}, tudo joia??? Aqui é o {responsável}, tô precisando de {qde ajustada} unidades exatamente desse modelo e cor, você trabalha com esse {DADOS PRODUTO + FOTO}.......... · TEXTO 02 / Oi meu querido ou minha querida (automação), estou com uma demanda de ...... · TEXTO 03 / |
| ENVIAR / COTAÇÃO / FORNECEDOR (`UF_CRM_404_1767092656`) | lista |  | sim | WHATSAPP · E-MAIL |
| OBSERVAÇÕES / COTAÇÃO (`UF_CRM_404_1767093288`) | texto |  |  |  |
| #AUTOMAÇÃO / CARD (`UF_CRM_404_1767093894`) | lista |  |  | ORIGINAL · FORNECEDORES |
| #AUTOMAÇÃO / IDCARDORIGINAL (`UF_CRM_404_1767093994`) | texto |  |  |  |
| #AUTOMAÇÃO / IDsFORNECEDORES (`UF_CRM_404_1767094041`) | texto |  | sim |  |
| FORNECEDOR (`UF_CRM_404_1767095542`) | vínculo CRM |  |  | COMPANY |
| CONTATOS / FORNECEDOR (`UF_CRM_404_1767095563`) | vínculo CRM |  | sim | CONTACT |
| FORNECEDORES / SECUNDÁRIOS (`UF_CRM_404_1767095669`) | vínculo CRM |  | sim | COMPANY |
| LOCAL / GRAVAÇÃO (`UF_CRM_404_1767367172`) | lista |  |  | LADO "A" · LADO "B" · FRENTE · COSTAS |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_404_1767367613`) | lista |  |  | SILK / TÊXTIL · FIBER / LASER · DECALQUE / APLICAÇÃO E QUEIMA · DECALQUE / IMPRESSÃO · IMPRESÃO / DIGITAL UV · TAMPOGRAFIA · SILK / VINÍLICO/UV / PLANO · SILK / VINÍLICO/UV / ROTATIVO · LASER / CO2 · LASER / UV · HOT STAMPING · DTF / TÊXTIL / IMPRESSÃO + APLICAÇÃO · DECALQUE / SILK · DTF / TÊXTIL / IMPRESSÃO · DTF / UV / IMPRESSÃO + APLICAÇÃO · DTF / UV / IMPRESSÃO · SUBLIMAÇÃO / TECIDO / IMPRESSÃO + APLICAÇÃO · SUBLIMAÇÃO / TECIDO / IMPRESSÃO · DECALQUE / QUEIMA · DECALQUE / SILK + QUEIMA · HEAT TRANSFER / IMPRESSÃO · HEAT TRANSFER / IMPRESSÃO + APLICAÇÃO · HEAT TRANSFER / APLICAÇÃO · DIGITAL / UV / PLANO · DIGITAL / UV / ROTATIVO |
| QDE. CORES / GRAVAÇÃO (`UF_CRM_404_1767367790`) | lista |  |  | 01 / COR · 02 / CORES · 03 / CORES · 04 / CORES · POLICROMIA / FULL COLOR |
| TAMANHO / GRAV / CM / LARGURA X ALTURA (`UF_CRM_404_1767369363`) | texto |  |  |  |
| #AUTOMAÇÃO / IDPRODUTO (`UF_CRM_404_1767530417`) | texto |  |  |  |
| #AUTOMAÇÃO / QUANTIDADE (`UF_CRM_404_1767530440`) | texto |  |  |  |
| #AUTOMAÇÃO / VALOR (`UF_CRM_404_1767530457`) | texto |  |  |  |
| #AUTOMAÇÃO / CRIAR SPA RODOU? (`UF_CRM_404_1767533937`) | sim/não |  |  |  |
| FORNECEDORES / GRAVAÇÃO (`UF_CRM_404_1767543567`) | vínculo CRM |  | sim | COMPANY |
| #AUTOMAÇÃO / CARD CRIADO? (`UF_CRM_404_1767710679`) | sim/não |  |  |  |

### Cotação | Gravação | Comercial (2034) — 0 campos

_Sem campos personalizados._

### Gravação (2272) — 6 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| VALOR UNITARIO GRAVAÇÃO (`UF_CRM_502_1771606183`) | texto |  | sim |  |
| VALOR TOTAL GRAVAÇÃO (`UF_CRM_502_1771606228`) | texto |  | sim |  |
| TIPO DE GRAVAÇÃO (`UF_CRM_502_1771606260`) | texto |  | sim |  |
| TAMANHO DA GRAVAÇÃO (`UF_CRM_502_1771606300`) | texto |  | sim |  |
| NOME DO PRODUTO (`UF_CRM_502_1771606350`) | texto |  | sim |  |
| CÓDIGO / PRODUTO (`UF_CRM_502_1771606376`) | texto |  | sim |  |

### Artes | Criação (1114) — 17 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| DESIGN / RESPONSÁVEL (`UF_CRM_24_1759318789`) | colaborador |  |  |  |
| COORDENADOR / ARTES (`UF_CRM_24_1760639158`) | colaborador |  |  |  |
| DATA/HORA / ENVIO / ARTE / APROVAÇÃO / VENDEDOR (`UF_CRM_24_1760643729616`) | data e hora |  |  |  |
| DATA/HORA / ENVIO ARTE / APROVAÇÃO / COORDENADOR (`UF_CRM_24_1760644476783`) | data e hora |  |  |  |
| MOTIVO / CORREÇÃO LAYOUT (`UF_CRM_24_1760711495352`) | lista |  |  | LOGO / DESPROPORCIONAL · LOGO / FORA DO LOCAL · LOGO / COR / ERRADA · PRODUTO / COR / ERRADA · PRODUTO / MODELO / ERRADO · TÉCNICA / GRAVAÇÃO / ERRADA |
| #AUTOMAÇÃO / ID CARD / DESIGN (`UF_CRM_24_1761157047`) | texto |  |  |  |
| #AUTOMAÇÃO / ID CARD / COORDENAÇÃO (`UF_CRM_24_1761157736`) | texto |  |  |  |
| BRIEFING / LAYOUT / CRIAÇÃO (`UF_CRM_24_1761270198`) | texto |  |  |  |
| PRIORIDADE / ARTES / CRIAÇÃO (`UF_CRM_24_1762863247`) | lista |  |  | ALTA / PRIORIDADE · MÉDIA / PRIORIDADE · BAIXA / PRIORIDADE |
| DATA/HORA / SOLICITAÇÃO / ARTE / VENDEDOR (`UF_CRM_24_1762864042`) | data e hora |  |  |  |
| DATA/HORA / DELEGAÇÃO / DESIGN (`UF_CRM_24_1762864111`) | data e hora |  |  |  |
| ARTE / IGUAL PEDIDO ANTERIOR (`UF_CRM_24_1763031827`) | lista |  |  | SIM · NÃO |
| REPETIÇÃO / PEDIDO (`UF_CRM_24_1763032286`) | vínculo CRM |  | sim | DYNAMIC_2054 |
| ARTES / MOCK UP (`UF_CRM_24_1764797838`) | arquivo |  | sim |  |
| #AUTOMAÇÃO  / CRIAÇÃO RODOU? (`UF_CRM_24_1764938594`) | sim/não |  |  |  |
| #AUTOMAÇÃO / APROV COORD RODOU? (`UF_CRM_24_1765192735`) | sim/não |  |  |  |
| #AUTOMAÇÃO / CORREÇÃO LAYOUT JA RODOU? (`UF_CRM_24_1765193808`) | sim/não |  |  |  |

### Fechamento | O.S (1118) — 32 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| COORDENADOR / FECHAMENTO (`UF_CRM_26_1759318995`) | colaborador | SIM |  |  |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_26_1759320993386`) | lista |  |  | SERIGRAFIA - TÊXTIL · SERIGRAFIA - VINÍLICA - PLANA · SERIGRAFIA - VINÍLICA - ROTATIVA · FIBER - LASER |
| LOCAL / GRAVAÇÃO 01 (`UF_CRM_26_1759321122346`) | lista |  |  | FRENTE · VERSO · 360º · PARTE SUPERIOR |
| TAMANHO / GRAVAÇÃO 01 (`UF_CRM_26_1759321206738`) | texto |  |  |  |
| ATENÇÃO! (`UF_CRM_26_1759493467177`) | lista |  | sim | USAR TINTA ESPECÍFICA QUE NÃO SOLTE · TINTA BRANCA COM BOA ACOBERTURA · VERIFICAR SE AS FONTES PEQUENAS ESTÃO LEGÍVEIS NA PEÇA PILOTO |
| ARTES / MOCKUP / APROVADO (`UF_CRM_26_1760467516203`) | arquivo |  |  |  |
| APROVAÇÃO / PEÇA PILOTO (`UF_CRM_26_1764593316`) | lista |  |  | SIM |
| DATA ENTREGA / PEDIDO (`UF_CRM_26_1764593383`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_26_1764593439`) | data e hora |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_26_1764593461`) | data e hora |  |  |  |
| GRUPO / COR / ÍTEM (`UF_CRM_26_1764593620`) | lista |  |  | C20 - AMARELO · C10 - AZUL · C30 - VERMELHO |
| GRUPO / PRODUÇÃO (`UF_CRM_26_1764593665`) | lista |  |  | PRONTA ENTREGA / LISO · FABRICADO / LISO · FABRICADO / PERSONALIZADO |
| MATERIAL / EVENTO (`UF_CRM_26_1764593699`) | lista |  |  | SIM |
| NUANCE / COR / ÍTEM (`UF_CRM_26_1764593725`) | lista |  |  | CLARO · ESCURO |
| QUANTIDADE / PEDIDO (`UF_CRM_26_1764593765`) | texto |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_26_1764593782`) | texto |  |  |  |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_26_1764593810`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| VENDEDOR (`UF_CRM_26_1764593896`) | colaborador |  |  |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_26_1764595189`) | vínculo CRM |  |  | DEAL, DYNAMIC_2054 |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_26_1764595226`) | lista |  |  | SIM |
| NEGÓCIO (`UF_CRM_26_1765363867`) | vínculo CRM |  |  | DEAL |
| AGENDA / FECHAMENTO / O.S (`UF_CRM_26_1765365731`) | data e hora |  |  |  |
| OBSERVAÇÕES / FECHAMENTO (`UF_CRM_26_1765370975`) | texto |  |  |  |
| ARQUIVO / FOTOLITO / SERIGRAFIA (`UF_CRM_26_1765371566`) | arquivo |  | sim |  |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_26_1765372097`) | arquivo |  | sim |  |
| LAYOUT / ARQUIVO / CDR (`UF_CRM_26_1765372129`) | arquivo |  | sim |  |
| ARTES / CRIAÇÃO (`UF_CRM_26_1765372467`) | vínculo CRM |  |  | DYNAMIC_1114 |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_26_1765373915`) | texto |  |  |  |
| GRAVAÇÃO / CORES (`UF_CRM_26_1765374493`) | lista |  |  | 01 / COR · 02 / CORES · 03 / CORES · 04 / CORES · FULL COLOR / COLORIDO |
| COORDENADOR / COMPRAS (`UF_CRM_26_1765466392`) | colaborador |  |  |  |
| CÓDIGO / PANTONE (`UF_CRM_26_1766418508`) | lista |  | sim |  |
| ÍTEM / NEGOCIO (`UF_CRM_26_1774542951`) | vínculo CRM |  |  | DYNAMIC_2054 |

### Ficha | Técnica | Artes | Fechamento (2042) — 0 campos

_Sem campos personalizados._

## 4. Compras


### Gestão | Compras (1186) — 91 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| FORNECEDOR - SELECIONADO (`UF_CRM_46_1759579919`) | vínculo CRM | SIM |  | COMPANY |
| DATA / HORA - PAGAMENTO (`UF_CRM_46_1759580063102`) | data e hora |  |  |  |
| ESTOQUE - EXTERNO - PREVISÃO (`UF_CRM_46_1759581624487`) | data |  |  |  |
| COLETA - RETIRADA (`UF_CRM_46_1759582817592`) | lista |  |  | DEPÓSITO - CAMBUCI · SHOWROOM - LUZ |
| BANCO - CONTA - PAGAMENTO (`UF_CRM_46_1759583372440`) | lista |  |  | INTER - BRASIL MARCAS · INTER - JOAQUIM ROSA · INTER - JOÃO ROSA · SICOOB - BRASIL MARCAS · SICOOB - JOÃO ROSA · SICOOB - JOAQUIM ROSA · ASAAS - · INFINITY PAY · CELCOIN · TRANSFEERA · BINANCE |
| VALOR - PEDIDO R$ (`UF_CRM_46_1759583441152`) | dinheiro |  |  |  |
| COMPROVANTE - PAGAMENTO (`UF_CRM_46_1759583689673`) | arquivo |  |  |  |
| TIPO - CONTA (`UF_CRM_46_1759583919889`) | lista |  |  | CUSTO · DESPESA |
| DATA - RETIRADO - ENVIADO - FINALIZADO (`UF_CRM_46_1759584177417`) | data e hora |  |  |  |
| VALOR UNITÁRIO (`UF_CRM_46_1759585711905`) | dinheiro |  |  |  |
| VALOR TOTAL (`UF_CRM_46_1759585727649`) | dinheiro |  |  |  |
| FORMA - PAGAMENTO (`UF_CRM_46_1759585834649`) | lista |  |  | PIX - TRANSFERÊNCIA - DEPÓSITO · CARTÃO DE DÉBITO · CARTÃO DE CRÉDITO · BOLETO - FATURADO · 50% ENVIO - ORDEM DE SERVIÇO / 50% DESPACHO DO PEDIDO · 50% ENVIO - ORDEM DE SERVIÇO / 50% QUANDO O PEDIDO PASSAR PELA TRIAGEM EM SÃO PAULO |
| ORDEM DE COMPRA (`UF_CRM_46_1759585944569`) | texto |  |  |  |
| OBSERVAÇÕES - PEDIDO (`UF_CRM_46_1759585994905`) | texto |  |  |  |
| EMITIR PEDIDO - GRUPO - EMPRESA (`UF_CRM_46_1759586056105`) | lista |  |  | BRASIL MARCAS - SP · JOAQUIM ROSA - RR · JOÃO ROSA - MG |
| TIPO - ENTREGA - RETIRADA (`UF_CRM_46_1759586183913`) | lista |  |  | TERCEIRIZADO - APLICATIVO - MOTOBOY · GRAVAÇÃO · TRANSPORTADORA · PRÓPRIO |
| FATURA (`UF_CRM_46_1759589319619`) | texto |  |  |  |
| Nº PEDIDO CLIENTE - SPOT (`UF_CRM_46_1759589782020`) | texto |  |  |  |
| FORMA - PAGAMENTO - SPOT (`UF_CRM_46_1759590549004`) | lista |  |  | PIX · CARTÃO · LIMITE · MULTÍPLOS |
| ORDEM DE COMPRA - SPOT (`UF_CRM_46_1759590784756`) | texto |  |  |  |
| LISTA - ENDEREÇO ENTREGA - SPOT (`UF_CRM_46_1759590964156`) | lista |  |  | PROMO BRINDES - SP · ARTSTILO GRAVAÇÕES · POLO GRAVAÇÕES · BARILOG TRANSPORTES - BRÁS - SP |
| OBERVAÇÕES - PEDIDO - SPOT (`UF_CRM_46_1759591235500`) | lista |  | sim | POR GENTILEZA ENTREGAR NA BARILOG/SP - RUA CEL EMIDIO PIEDADE, Nº 876 - BRÁS · POR GENTILEZA ENTREGAR NA PROMO BRINDES/SP - AV. RENATA, Nº 249 - VILA RENATA/CHÁCARA BELENZINHO - SÃO PAULO/SP - CEP 03377-000 |
| OBSERVAÇÕES - PAGAMENTO - SPOT (`UF_CRM_46_1759591411630`) | lista |  |  | PAGAMENTO REALIZADO VIA PIX - COMPROVANTE ENVIADO NO E-MAIL · PAGAMENTO REALIZADO VIA CARTÃO DE DÉBITO |
| OBSERVAÇÕES - PEDIDO AMOSTRA - SPOT (`UF_CRM_46_1759591505956`) | lista |  |  | PEDIDO DE AMOSTRAS |
| OBSERVAÇÕES - PRAZO - SPOT (`UF_CRM_46_1759591763524`) | lista |  |  | MATERIAL DE EVENTO - POR GENTILEZA DAR ATENÇÃO ESPECIAL NOS PRAZOS! |
| OBSERVAÇÕES - GERAIS - PEDIDO - SPOT (`UF_CRM_46_1759592030510`) | texto |  |  |  |
| STATUS - GERAL - PEDIDO - SPOT (`UF_CRM_46_1759594548255`) | lista |  |  | SUBMETIDA · EM PROCESSAMENTO · PROCESSADA · AGUARDANDO PAGAMENTO · PAGO · PENDÊNCIA LAYOUT · EM SEPARAÇÃO · EM PRODUÇÃO · EXPEDIDA - ENVIADA · ANULADA |
| DATA/HORA - EXPEDIÇÃO - RECEBIMENTO - PROMO BRINDES (`UF_CRM_46_1759595178975`) | data e hora |  |  |  |
| STATUS 01 - PEDIDO - SPOT (`UF_CRM_46_1759596333864`) | data e hora |  |  |  |
| LOCAL - COLETA - RETIRADA - SPOT (`UF_CRM_46_1759596916640`) | lista |  |  | BARILOG/SP - BRÁS · BTL CARGO/SP - GUARULHOS |
| TRANSPORTADORA - RESPONSÁVEL - ENTREGA (`UF_CRM_46_1759597417872`) | lista |  |  | BARILOG · BTL CARGO |
| TRANSPORTADORA - ENTREGA (`UF_CRM_46_1759597450`) | vínculo CRM |  |  | COMPANY |
| DATA/HORA - EMISSÃO PEDIDO - FORNECEDOR (`UF_CRM_46_1759751655879`) | data e hora |  |  |  |
| STATUS - GERAL - PEDIDO - ASIA IMPORT (`UF_CRM_46_1759752137592`) | lista |  |  | PEDIDO - ENVIADO - EMAIL · PEDIDO - EMITIDO - AGUARDANDO PAGAMENTO · PAGAMENTO - ENVIADO · PAGAMENTO - CONFIRMADO · AGUARDANDO - LIBERAÇÃO - COLETA · AGUARDANDO - ENTREGA - FORNECEDOR |
| LOCAL - COLETA - RETIRADA - ASIA IMPORT (`UF_CRM_46_1759752396976`) | lista |  |  | TRANSLIGUE - SÃO PAULO S/P · ASIA IMPORT - BRÁS - SÃO PAULO S/P |
| Nº NOTA FISCAL/FATURA (`UF_CRM_46_1759753089952`) | texto |  |  |  |
| NOTA FISCAL - ARQUIVO (`UF_CRM_46_1759753157312`) | arquivo |  |  |  |
| CÓDIGO - ÍTEM - FORNECEDOR (`UF_CRM_46_1759754768777`) | texto |  |  |  |
| LISTA - ENDEREÇO ENTREGA - ASIA IMPORT (`UF_CRM_46_1759755987186`) | lista |  |  | PROMO BRINDES - SP · TRANSLIGUE - SÃO PAULO S/P · ASIA IMPORT - SÃO PAULO S/P · ARTSTILO GRAVAÇÕES · POLO GRAVAÇÕES |
| PREVISÃO - ENTREGA - TRANSPORTADORA (`UF_CRM_46_1759756712626`) | data e hora |  |  |  |
| SOLICITAÇÃO - CANCELAMENTO - PEDIDO - XBZ (`UF_CRM_46_1759779360498`) | lista |  |  | MOTIVO DE CANCELAMENTO |
| VALOR UNITÁRIO COM DESCONTO - NEGOCIADO C/ VENDEDOR (`UF_CRM_46_1759780839490`) | dinheiro |  |  |  |
| PRINT - VALOR UNITÁRIO COM DESCONTO - NEGOCIADO C/ VENDEDOR (`UF_CRM_46_1759780869826`) | arquivo |  |  |  |
| COTAÇÃO - FABRICADO - PERSONALIZADO (`UF_CRM_46_1759787800087`) | lista |  |  | BONÉS · CAMISETAS · BOTINAS · MOUSE PAD |
| MODELOS - BONÉ (`UF_CRM_46_1759788433990`) | lista |  |  | TRUCKER C/ TELA · AMERICANO · 06 GOMOS · TRUCKER C/ TECIDO · CICLISTA · JAPONÊS |
| TECIDO - BONÉS (`UF_CRM_46_1759788494822`) | lista |  |  | BRIM - SANTALENENSE · BRIM - LEVE · TACTEL - MICROFIBRA · OXFORD |
| FECHO - BONÉ (`UF_CRM_46_1759788562693`) | lista |  |  | FECHO - FIVELA DE METAL · FECHO - PLÁSTICO · FECHO - VELCRO |
| GRAVAÇÃO - FRENTE (`UF_CRM_46_1759788778109`) | lista |  |  | BORDADO - COMUM · BORDADO - EVA - ALTO RELEVO · SERIGRAFIA - COMUM - 01 COR · SERIGRAFIA - 02 CORES · SERIGRAFIA - 03 CORES · SERIGRAFIA - 04 CORES · APLIQUE - COURO SINTÉTICO - LASER · APLIQUE - COURO SINTÉTICO - SILK ALTO RELEBO · SERIGRAFIA - ALTO RELEVO - 01 COR |
| GRAVAÇÃO - LATERAL DIREITA (`UF_CRM_46_1759788862836`) | lista |  |  | SILK ALTO RELEVO |
| GRAVAÇÃO - LATERAL ESQUERDA (`UF_CRM_46_1759788953260`) | lista |  |  | SILK ALTO RELEVO |
| TECIDO - ABA (`UF_CRM_46_1759789088519`) | lista |  |  | BRIM - IGUAL RESTANTE · COURO SINTÉTICO |
| ACESSÓRIOS - ACABAMENTO - BONÉ (`UF_CRM_46_1759789171692`) | lista |  |  | ABA SANDUÍCHE |
| QUANTIDADE - COTAÇÃO (`UF_CRM_46_1759789239884`) | número decimal |  | sim |  |
| PRAZO - ENTREGA - ENVIO PEDIDO (`UF_CRM_46_1759789271188`) | data |  |  |  |
| APROVAR TECIDO - BONÉ (`UF_CRM_46_1759789478596`) | sim/não |  |  |  |
| APROVAR GRAVAÇÃO (BORDADO OU SILK) - BONÉ (`UF_CRM_46_1759789510428`) | sim/não |  |  |  |
| APROVAR - 1ª PEÇA (PILOTO) - QUALIDADE DE COSTURA E ACABAMENTO - BONÉ (`UF_CRM_46_1759789658292`) | sim/não |  |  |  |
| FRETE - PEDIDO (`UF_CRM_46_1759789754388`) | lista |  |  | CIF · FOB |
| MATERIAL DE EVENTO (`UF_CRM_46_1759789805956`) | sim/não |  |  |  |
| ARQUIVO - FRENTE - BONÉ (`UF_CRM_46_1759790012893`) | arquivo |  |  |  |
| ARQUIVO - GERAL (`UF_CRM_46_1759790061380`) | arquivo |  |  |  |
| QUANTIDADE - COMPRA (`UF_CRM_46_1760187049882`) | texto |  |  |  |
| STATUS - COTAÇÃO - PRONTA ENTREGA - LISO (`UF_CRM_46_1761496565`) | lista |  |  | COTAÇÃO - PRONTA ENTREGA - LISO · COTAÇÃO - AUTOMÁTICA - FORNECEDORES · LISTA - TRANSMISSÃO - FORNECEDORES · COTAÇÃO - MANUAL · RESULTADO - COTAÇÕES · FORNECEDOR - SELECIONADO · PENDÊNCIAS |
| TECIDO - BONÉ (`UF_CRM_46_1761501038`) | lista |  |  | SUPERCAP · MICROFIBRA - TACTEL · OXFORD · BRIM LEVE · BRIM PESADO - SANTALENENSE |
| ENTERTELA - BONÉ (`UF_CRM_46_1761501182`) | lista |  |  | ENTERTELA DE MEMÓRIA |
| TELA - BONÉ (`UF_CRM_46_1761501247`) | lista |  |  | TELA - PREMIUM |
| SUADOR - BONÉ (`UF_CRM_46_1761501279`) | lista |  |  | SUADOR 1 |
| STATUS - FECHAMENTO - O.S (`UF_CRM_46_1761563817`) | lista |  |  | FILA - FECHAMENTO · FILA - FECHAMENTO - URGENTE · FILA - FECHAMENTO - DIÁRIO · REALIZANDO - FECHAMENTO · CORREÇÃO - FECHAMENTO · FECHAMENTO - EM APROVAÇÃO - COMPRAS · APROVADO - COMPRAS · FECHAMENTO - FINALIZADO · PENDÊNCIAS |
| PAGAMENTO - PEDIDO - PERCENTUAL % (`UF_CRM_46_1761687067`) | lista |  |  | PAGAMENTO - TOTAL - QUITAÇÃO · PAGAMENTO - PARCIAL - ENTRADA 50% · PAGAMENTO - PARCIAL - RESTANTE 50% · PAGAMENTO - PARCIAL - FRACIONADO |
| CATEGORIA - TRANSPORTE (`UF_CRM_46_1761916140`) | lista |  |  | INTERNO - SÃO PAULO/SP · EXTERNO |
| PEDIDO - ÍTEM (`UF_CRM_46_1761997526`) | vínculo CRM |  |  | DYNAMIC_2054 |
| STATUS - COTAÇÃO - FABRICADO - PERSONALIZADO (`UF_CRM_46_1761998292`) | lista |  |  | COTAÇÃO - FABRICADO - PERSONALIZADO · LISTA - TRANSMISSÃO - FORNECEDORES · COTAÇÃO - AUTOMÁTICA - FORNECEDORES · COTAÇÃO - MANUAL - FORNECEDORES · RESULTADO - COTAÇÕES · FORNECEDOR - SELECIONADO · PENDÊNCIAS |
| TIPO - FRETE - FORNECEDOR (`UF_CRM_46_1761998866`) | lista |  |  | CIF - FORNECEDOR - ENTREGA · FOB - COLETAMOS |
| QUANTIDADE - VOLUMES (`UF_CRM_46_1761999354`) | lista |  |  | 01 · 02 · 03 · 04 · 05 · 06 · 07 · 08 · 09 · 10 · 11 · 12 · 13 · 14 · 15 |
| CENTRO - CUSTO - ÍTEM (`UF_CRM_46_1762004562`) | vínculo CRM |  |  | DYNAMIC_2054 |
| ENTRADA - EXPEDIÇÃO - PROMO BRINDES (`UF_CRM_46_1762012954`) | vínculo CRM |  |  | DYNAMIC_1502 |
| PREVISÃO - LIBERAÇÃO - COLETA (`UF_CRM_46_1762013626`) | data e hora |  |  |  |
| LOCAL - ENTREGA - FORNECEDOR (`UF_CRM_46_1762015098`) | vínculo CRM |  |  | COMPANY |
| LOCAL - COLETA - FORNECEDOR (`UF_CRM_46_1762015781`) | vínculo CRM |  |  | COMPANY |
| LALAMOVE - LOG - COLETOU (`UF_CRM_46_1762015984`) | vínculo CRM |  |  | DYNAMIC_1690 |
| LISTA - ENDEREÇO ENTREGA - XBZ (`UF_CRM_46_1762016579`) | lista |  |  | PROMO BRINDES · POLO GRAVAÇÕES |
| GRUPO - COR - ÍTEM (`UF_CRM_46_1762092189`) | lista |  |  | C20 - AMARELO · C10 - AZUL · C30 - VERMELHO |
| VARIAÇÃO - COR - ÍTEM (`UF_CRM_46_1762092778`) | lista |  |  | C12 - AZUL - MARINHO · C13 - AZUL - CELESTE · C14 - AZUL - ROYAL |
| NUANCE - COR - ÍTEM (`UF_CRM_46_1762093037`) | lista |  |  | CLARO · ESCURO |
| Nº PEDIDO - FORNECEDOR (`UF_CRM_46_1762096808`) | texto |  |  |  |
| DATA/HORA - ÍTEM - COLETADO (`UF_CRM_46_1762098607`) | data e hora |  |  |  |
| STATUS - PEDIDO - FORNECEDOR - SECUNDÁRIO (`UF_CRM_46_1762099061`) | lista |  |  | PEDIDO - ENVIADO - EMAIL + WHATSAPP · PEDIDO - RECEBIDO - FORNECEDOR · PEDIDO - EMITIDO - AGUARDANDO - PAGAMENTO · PAGAMENTO - ENVIADO - FORNECEDOR · PAGAMENTO - CONFIRMADO - FORNECEDOR · AGUARDANDO - LIBERAÇÃO - COLETA · COLETA - AUTORIZADA - FORNECEDOR · AGUARDANDO - ENTREGA - FORNECEDOR |
| PREVISÃO - ENTREGA - FORNECEDOR (`UF_CRM_46_1762102677`) | data e hora |  |  |  |
| STATUS - PEDIDO - SÓ MARCAS (`UF_CRM_46_1762104245`) | lista |  |  | PEDIDO - ENVIADO - EMAIL + WHATSAPP · PEDIDO - RECEBIDO - FORNECEDOR · PEDIDO - EMITIDO - AGUARDANDO - PAGAMENTO · PAGAMENTO - ENVIADO - FORNECEDOR · PAGAMENTO - CONFIRMADO - FORNECEDOR · AGUARDANDO - LIBERAÇÃO - COLETA · COLETA - AUTORIZADA - FORNECEDOR · AGUARDANDO - ENTREGA - FORNECEDOR · EM ROTA - ENTREGA - FORNECEDOR |
| DATA/HORA - STATUS - PEDIDO - FORNECEDOR (`UF_CRM_46_1762104371`) | data e hora |  |  |  |
| FORNECEDOR - GRAVAÇÃO - SELECIONADO (`UF_CRM_46_1763221826`) | vínculo CRM |  |  | COMPANY |

### Suprimentos | Compras (1370) — 1 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| SOLICITANTE (`UF_CRM_132_1759325309`) | colaborador |  |  |  |

### Acompanhamentos | Compras (1440) — 0 campos

_Sem campos personalizados._

### Ordem | Serviço (1444) — 7 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| PRAZO - NEGOCIADO - GRAVAÇÃO (`UF_CRM_168_1761839295`) | data e hora |  |  |  |
| PRINT - COTAÇÃO - GRAVAÇÃO - COMERCIAL (`UF_CRM_168_1761839332`) | arquivo |  |  |  |
| STATUS - FECHAMENTO - O.S (`UF_CRM_168_1761839406`) | lista |  |  | FILA - FECHAMENTO · FILA - FECHAMENTO - URGENTE · FILA - FECHAMENTO - DIÁRIO · REALIZANDO - FECHAMENTO · CORREÇÃO - FECHAMENTO · APROVAÇÃO - FECHAMENTO - COMPRAS · APROVADO - COMPRAS · FECHAMENTO - FINALIZADO · PENDÊNCIAS |
| VALOR - UNITÁRIO - NEGOCIADO - GRAVAÇÃO (`UF_CRM_168_1761839499`) | dinheiro |  |  |  |
| VALOR - TOTAL - NEGOCIADO - GRAVAÇÃO (`UF_CRM_168_1761839572`) | dinheiro |  |  |  |
| TÉCNICA - GRAVAÇÃO (`UF_CRM_168_1761843000607`) | lista |  |  | SILK TÊXTIL · SILK VINÍLICO - PLANO · SILK VINÍLICO - ROTATIVO · FIBER LASER · FIBER LASER - ROTATIVO · LASER CO2 · LASER CO2 - ROTATIVO · LASER UV · LASER UV - ROTATIVO · TAMPOGRAFIA · HOT STAMPING · IMPRESSÃO - DTF TÊXTIL · IMPRESSÃO - DTF UV · IMPRESSÃO + APLICAÇÃO - DTF TÊXTIL · IMPRESSÃO + APLICAÇÃO - DTF UV · SILK + QUEIMA - DECALQUE · GRAVAÇÃO DIGITAL UV |
| QUANTIDADE - CORES (`UF_CRM_168_1761843049806`) | lista |  |  | 01 · 02 · 03 · FULL COLOR |

### Cotação | Compras (1998) — 46 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| DATA LIMITE - DESPACHO - ENVIO (`UF_CRM_394_1761313210`) | data |  |  |  |
| DATA/HORA - PEDIDO (`UF_CRM_394_1761313229`) | data e hora |  |  |  |
| MATERIAL - EVENTO (`UF_CRM_394_1761313254`) | lista |  |  | SIM · NÃO |
| PRAZO - NEGOCIADO - FORNECEDOR - COMERCIAL (`UF_CRM_394_1761313297`) | data e hora |  |  |  |
| STATUS - FECHAMENTO - O.S (`UF_CRM_394_1761313352`) | lista |  |  | FILA - FECHAMENTO · FILA - FECHAMENTO - URGENTE · FILA - FECHAMENTO - DIÁRIO · REALIZANDO - FECHAMENTO · CORREÇÃO - FECHAMENTO · APROVAÇÃO - FECHAMENTO - COMPRAS · APROVADO - COMPRAS · FECHAMENTO - FINALIZADO · PENDÊNCIAS |
| VALOR - UNITÁRIO - NEGOCIADO - FORNECEDOR (`UF_CRM_394_1761314472`) | dinheiro |  |  |  |
| VENDEDOR (`UF_CRM_394_1761315066`) | colaborador |  |  |  |
| PRINT - COTAÇÃO - FORNECEDOR - COMERCIAL (`UF_CRM_394_1761315201`) | arquivo |  |  |  |
| COTAÇÃO - FORNECEDORES - COMERCIAL (`UF_CRM_394_1761315593`) | vínculo CRM |  |  | DYNAMIC_2018 |
| QUANTIDADE - PEDIDO (`UF_CRM_394_1761326406`) | texto |  |  |  |
| QUANTIDADE - AJUSTADA (+) (`UF_CRM_394_1761326431`) | texto |  |  |  |
| FORNECEDOR - PRINCIPAL (`UF_CRM_394_1761328633`) | vínculo CRM |  |  | COMPANY |
| FORNECEDORES - SECUNDÁRIOS (`UF_CRM_394_1761328894`) | vínculo CRM |  | sim | COMPANY |
| FORNECEDOR - PROD - SUGESTÃO - COMERCIAL (`UF_CRM_394_1761499588`) | vínculo CRM |  |  | COMPANY |
| ACESSÓRIOS - ACABAMENTO (`UF_CRM_394_1761500483`) | lista |  |  | ABA SANDUÍCHE |
| APROVAR - 1ª PEÇA (PILOTO) - QUALIDADE DE COSTURA E ACABAMENTO (`UF_CRM_394_1761500545`) | lista |  |  | SIM · NÃO |
| APROVAR GRAVAÇÃO (BORDADO OU SILK) (`UF_CRM_394_1761500702`) | lista |  |  | SIM · NÃO |
| APROVAR TECIDO (`UF_CRM_394_1761500744`) | lista |  |  | SIM · NÃO |
| ARQUIVO - FRENTE - BONÉ (`UF_CRM_394_1761500796`) | arquivo |  |  |  |
| COTAÇÃO - FABRICADO - PERSONALIZADO (`UF_CRM_394_1761500862`) | lista |  |  | BONÉS · CAMISETAS · BOTINAS · MOUSE PAD |
| MODELOS - BONÉ (`UF_CRM_394_1761500952`) | lista |  |  | TRUCKER C/ TELA · AMERICANO · 06 GOMOS · TRUCKER C/ TECIDO · CICLISTA · JAPONÊS |
| TECIDO - BONÉ (`UF_CRM_394_1761501105`) | lista |  |  | SUPERCAP · MICROFIBRA - TACTEL · OXFORD · BRIM LEVE · BRIM PESADO - SANTALENENSE |
| ENTERTELA - BONÉ (`UF_CRM_394_1761501153`) | lista |  |  | ENTERTELA DE MEMÓRIA |
| TELA - BONÉ (`UF_CRM_394_1761501205`) | lista |  |  | TELA - PREMIUM |
| SUADOR - BONÉ (`UF_CRM_394_1761501266`) | lista |  |  | SUADOR 1 |
| GRAVAÇÃO - FRENTE - BONÉ (`UF_CRM_394_1761501510`) | lista |  |  | BORDADO - EVA - ALTO RELEVO · BORDADOR - SIMPLES · SILK - SIMPLES · SILK - ALTO RELEVO · SUBLIMAÇÃO · APLIQUE - 1 · APLIQUE - 2 · APLIQUE - 3 |
| GRAVAÇÃO - LATERAL - DIREITA - BONÉ (`UF_CRM_394_1761501621`) | lista |  |  | APLIQUE - SILK · APLIQUE - BORDADO |
| GRAVAÇÃO - LATERAL - ESQUERDA - BONÉ (`UF_CRM_394_1761501672`) | lista |  |  | APLIQUE - SILK · APLIQUE - BORDADO |
| GRAVAÇÃO - TRASEIRA - BONÉ (`UF_CRM_394_1761501710`) | lista |  |  | BORDADO - COMUM · APLIQUE 1 |
| FORNECEDOR - GRAV - SUGESTÃO - COMERCIAL (`UF_CRM_394_1761834515`) | vínculo CRM |  |  | COMPANY |
| PRAZO - NEGOCIADO - GRAVAÇÃO (`UF_CRM_394_1761834556`) | data e hora |  |  |  |
| VALOR - UNITÁRIO - NEGOCIADO - GRAVAÇÃO (`UF_CRM_394_1761834588`) | dinheiro |  |  |  |
| PRINT - COTAÇÃO - GRAVAÇÃO - COMERCIAL (`UF_CRM_394_1761834611`) | arquivo |  |  |  |
| VALOR - TOTAL - NEGOCIADO - GRAVAÇÃO (`UF_CRM_394_1761839541`) | dinheiro |  |  |  |
| FORNECEDOR - SELECIONADO (`UF_CRM_394_1761860780`) | vínculo CRM |  |  | COMPANY |
| CÓDIGO - ÍTEM - FORNECEDOR (`UF_CRM_394_1762114040`) | texto |  |  |  |
| GRUPO - COR - ÍTEM (`UF_CRM_394_1762114125`) | lista |  |  | C20 - AMARELO · C10 - AZUL · C30 - VERMELHO |
| NUANCE - COR - ÍTEM (`UF_CRM_394_1762114206`) | lista |  |  | CLARO · ESCURO |
| VARIAÇÃO - COR - ÍTEM (`UF_CRM_394_1762114286`) | lista |  |  | C12 - AZUL - MARINHO · C13 - AZUL - CELESTE · C14 - AZUL - ROYAL |
| COTAÇÃO - FORNECEDOR - PRINCIPAL (`UF_CRM_394_1762292405`) | vínculo CRM |  |  | COMPANY |
| COTAÇÃO - FORNECEDOR - PRINCIPAL - VALOR - INDIVIDUAL (`UF_CRM_394_1762292556`) | dinheiro |  |  |  |
| COTAÇÃO - FORNECEDOR - PRINCIPAL - VALOR - TOTAL (`UF_CRM_394_1762292670`) | dinheiro |  |  |  |
| RAMO DE ATIVIDADE - FORNECEDOR - PRODUTO (`UF_CRM_394_1762457867`) | lista |  |  | Agendas e Cadernos - Indústria Gráfica · Cobre - Utensílios - Fabricante · Alumínio - Utensílios - Fabricante |
| LISTA - TRANSMISSÃO - FORNECEDORES (`UF_CRM_394_1762458021`) | vínculo CRM |  |  | COMPANY |
| COTAÇÕES - FORNECEDORES (`UF_CRM_394_1763055034`) | vínculo CRM |  |  | DYNAMIC_2074 |
| GRUPO - PRODUÇÃO (`UF_CRM_394_1761774711`) | lista |  |  | PRONTA ENTREGA / LISO · FABRICADO / LISO · FABRICADO / PERSONALIZADO |

### Cotações | Fornecedores (2074) — 34 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| FORNECEDOR - PRINCIPAL (`UF_CRM_430_1762514823`) | vínculo CRM |  |  | COMPANY |
| VALOR - UNITÁRIO (`UF_CRM_430_1762514958362`) | dinheiro |  |  |  |
| DATA/HORA - COTAÇÃO (`UF_CRM_430_1762515090833`) | data |  |  |  |
| MATERIAL - EVENTO (`UF_CRM_430_1763058872`) | lista |  |  | SIM · NÃO |
| DATA/HORA - PEDIDO (`UF_CRM_430_1763058935`) | data e hora |  |  |  |
| DATA ENTREGA - PEDIDO (`UF_CRM_430_1763058966`) | data e hora |  |  |  |
| DATA LIMITE - DESPACHO - ENVIO (`UF_CRM_430_1763058997`) | data e hora |  |  |  |
| FORNECEDOR (`UF_CRM_430_1763059027`) | vínculo CRM |  |  | COMPANY |
| GRUPO - COR - ÍTEM (`UF_CRM_430_1763059119`) | lista |  |  | C20 - AMARELO · C10 - AZUL |
| VARIAÇÃO - COR - ÍTEM (`UF_CRM_430_1763059262`) | lista |  |  | C12 - AZUL - MARINHO · C13 - AZUL - CELESTE · C14 - AZUL - ROYAL |
| NUANCE - COR - ÍTEM (`UF_CRM_430_1763059366`) | lista |  |  | CLARO · ESCURO |
| QUANTIDADE - PEDIDO (`UF_CRM_430_1763059438`) | texto |  |  |  |
| QUANTIDADE - AJUSTADA (+) (`UF_CRM_430_1763059460`) | texto |  |  |  |
| GRUPO - PRODUÇÃO (`UF_CRM_430_1763059475`) | lista |  |  | PRONTA ENTREGA - LISO · FABRICADO - LISO · FABRICADO - PERSONALIZADO |
| ARTES - MOCKUP - APROVADO (`UF_CRM_430_1763059526`) | arquivo |  |  |  |
| RAMO DE ATIVIDADE - FORNECEDOR - PRODUTO (`UF_CRM_430_1763060071`) | lista |  |  | Agendas e Cadernos - Indústria Gráfica · Cobre - Utensílios - Fabricante · Alumínio - Utensílios - Fabricante |
| FORNECEDORES - SECUNDÁRIOS (`UF_CRM_430_1763060673`) | vínculo CRM |  | sim | COMPANY |
| COTAÇÃO - FORNECEDOR - COMERCIAL (`UF_CRM_430_1763061222`) | vínculo CRM |  |  | DYNAMIC_2018 |
| FORNECEDOR - PROD - SUGESTÃO - COMERCIAL (`UF_CRM_430_1763061269`) | vínculo CRM |  |  | COMPANY |
| PRAZO - NEGOCIADO - FORNECEDOR - COMERCIAL (`UF_CRM_430_1763061294`) | data e hora |  |  |  |
| PRINT - COTAÇÃO - FORNECEDOR - COMERCIAL (`UF_CRM_430_1763061318`) | arquivo |  |  |  |
| DATA - ENTREGA/LIBERAÇÃO - PEDIDO (`UF_CRM_430_1763068322`) | data e hora |  |  |  |
| FILTRO - FORNECEDORES - COTAÇÃO (`UF_CRM_430_1763119265`) | lista |  |  | FORNECEDORES SECUNDÁRIOS + RAMO DE ATIVIDADE · SOMENTE - FORNECEDORES SECUNDÁRIOS · SOMENTE - RAMO DE ATIVIDADE |
| TEXTO - COTAÇÃO (`UF_CRM_430_1763128132`) | lista |  |  | TEXTO 01 - Oi {contato}, tudo joia??? Aqui é o {responsável}, tô precisando de {qde ajustada} unidades exatamente desse modelo e cor, você trabalha com esse {DADOS PRODUTO + FOTO}.......... · TEXTO 02 - Oi meu querido ou minha querida (automação), estou com uma demanda de ...... |
| ENVIAR - COTAÇÃO - FORNECEDOR (`UF_CRM_430_1763135638`) | lista |  |  | WHATSAPP · WHATSAPP + EMAIL · E-MAIL |
| APROVAR - 1ª PEÇA FÍSICA (`UF_CRM_430_1763221508`) | lista |  |  | SIM · NÃO |
| FORNECEDOR - GRAV - SUGESTÃO - COMERCIAL (`UF_CRM_430_1763221635`) | vínculo CRM |  |  | COMPANY |
| PRAZO - NEGOCIADO - FORNECEDOR (`UF_CRM_430_1763222155`) | texto |  |  |  |
| PRAZO - NEGOCIADO - GRAVAÇÃO (`UF_CRM_430_1763222211`) | texto |  |  |  |
| TÉCNICA - GRAVAÇÃO (`UF_CRM_430_1763222815`) | lista |  |  | SILK TÊXTIL · SILK VINÍLICO - PLANO · SILK VINÍLICO - ROTATIVO · FIBER LASER · FIBER LASER - ROTATIVO · LASER CO2 · LASER CO2 - ROTATIVO · LASER UV · LASER UV - ROTATIVO · TAMPOGRAFIA · HOT STAMPING · IMPRESSÃO - DTF TÊXTIL · IMPRESSÃO - DTF UV · IMPRESSÃO + APLICAÇÃO - DTF TÊXTIL · IMPRESSÃO + APLICAÇÃO - DTF UV · SILK + QUEIMA - DECALQUE · GRAVAÇÃO DIGITAL UV · SILK - DECALQUE · QUEIMA - DECALQUE |
| QUANTIDADE - CORES (`UF_CRM_430_1763222970`) | lista |  |  | 01 - COR · 02 - CORES · 03 - CORES · 04 - CORES · FULL COLOR |
| VALOR - TOTAL - NEGOCIADO - GRAVAÇÃO (`UF_CRM_430_1763223225`) | dinheiro |  |  |  |
| VALOR - UNITÁRIO - NEGOCIADO - GRAVAÇÃO (`UF_CRM_430_1763223266`) | dinheiro |  |  |  |
| STATUS - FECHAMENTO - O.S (`UF_CRM_430_1763223400`) | lista |  |  | FILA - FECHAMENTO · FILA - FECHAMENTO - DIÁRIO · FILA - FECHAMENTO - URGENTE · REALIZANDO - FECHAMENTO · CORREÇÃO - FECHAMENTO · APROVAÇÃO - FECHAMENTO - COMPRAS · APROVADO - COMPRAS · FECHAMENTO - FINALIZADO · PENDÊNCIAS |

### Solicitação | Revenda (2212) — 105 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| FORNECEDOR / PRINCIPAL (`UF_CRM_486_1765035942`) | vínculo CRM |  |  | COMPANY |
| DATA/HORA / NEGÓCIO (`UF_CRM_486_1765036018`) | data e hora |  |  |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_486_1765036047`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_486_1765036072`) | data e hora |  |  |  |
| NEGÓCIO (`UF_CRM_486_DEAL_LINK`) | vínculo CRM |  |  | DEAL |
| CLIENTE / EMPRESA (`UF_CRM_486_CLIENTE`) | vínculo CRM |  |  | COMPANY |
| NÚMERO / PEDIDO (`UF_CRM_486_NUMERO_PEDIDO`) | texto |  |  |  |
| VALOR / TOTAL (`UF_CRM_486_VALOR_TOTAL`) | dinheiro |  |  |  |
| VALOR / PRODUTOS (`UF_CRM_486_VALOR_PRODUTOS`) | dinheiro |  |  |  |
| VALOR UNITÁRIO / NEGOCIADO / GRAVAÇÃO (`UF_CRM_486_VALOR_GRAVACAO`) | dinheiro |  |  |  |
| VALOR / FRETE (`UF_CRM_486_VALOR_FRETE`) | dinheiro |  |  |  |
| FORNECEDOR / NOME (`UF_CRM_486_FORNECEDOR`) | texto |  |  |  |
| FORNECEDOR / CÓDIGO (`UF_CRM_486_FORNECEDOR_CODIGO`) | texto |  |  |  |
| FORNECEDOR / PREÇO UN (`UF_CRM_486_FORNECEDOR_PRECO`) | dinheiro |  |  |  |
| OBSERVAÇÕES / GERAIS (`UF_CRM_486_OBSERVACOES`) | texto |  |  |  |
| ARTES / MOCKUP / APROVADO (`UF_CRM_486_1765199159438`) | arquivo |  |  |  |
| COMPROVANTE / PAGAMENTO (`UF_CRM_486_1765199177295`) | arquivo |  |  |  |
| DATA/HORA / COTAÇÃO (`UF_CRM_486_1765199188683`) | data |  |  |  |
| DATA/HORA / EMISSÃO PEDIDO / FORNECEDOR (`UF_CRM_486_1765199190198`) | data e hora |  |  |  |
| DATA/HORA / STATUS / PEDIDO / FORNECEDOR (`UF_CRM_486_1765199191198`) | data e hora |  |  |  |
| EMITIR PEDIDO / GRUPO / EMPRESA (`UF_CRM_486_1765199192142`) | lista |  |  |  |
| EMPRESA / FORNECEDOR (`UF_CRM_486_1765199192583`) | vínculo CRM |  |  | COMPANY, DEAL |
| FORMA / PAGAMENTO (`UF_CRM_486_1765199198301`) | lista |  |  |  |
| LOCAL / COLETA / FORNECEDOR (`UF_CRM_486_1765199204523`) | vínculo CRM |  |  | COMPANY, DEAL |
| LOCAL / COLETA / RETIRADA / ASIA IMPORT (`UF_CRM_486_1765199205475`) | lista |  |  |  |
| LOCAL / COLETA / RETIRADA / SPOT (`UF_CRM_486_1765199205917`) | lista |  |  |  |
| LOCAL / COLETA / RETIRADA / XBZ BRINDES (`UF_CRM_486_1765199206864`) | lista |  |  |  |
| LOCAL / ENTREGA / FORNECEDOR (`UF_CRM_486_1765199207315`) | vínculo CRM |  |  | COMPANY, DEAL |
| MATERIAL / EVENTO (`UF_CRM_486_1765199208255`) | lista |  |  | SIM |
| Nº NOTA FISCAL/FATURA (`UF_CRM_486_1765199208737`) | texto |  |  |  |
| Nº PEDIDO / FORNECEDOR (`UF_CRM_486_1765199209683`) | texto |  |  |  |
| Nº PEDIDO CLIENTE / SPOT (`UF_CRM_486_1765199210154`) | texto |  |  |  |
| NOTA FISCAL / ARQUIVO (`UF_CRM_486_1765199211113`) | arquivo |  |  |  |
| OBSERVAÇÕES / PEDIDO / SPOT (`UF_CRM_486_1765199212524`) | lista |  |  |  |
| OBSERVAÇÕES / GERAIS / PEDIDO / SPOT (`UF_CRM_486_1765199213127`) | texto |  |  |  |
| OBSERVAÇÕES / PAGAMENTO / SPOT (`UF_CRM_486_1765199214166`) | lista |  |  |  |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_486_1765199214651`) | texto |  |  |  |
| OBSERVAÇÕES / PEDIDO AMOSTRA / SPOT (`UF_CRM_486_1765199215635`) | lista |  |  |  |
| OBSERVAÇÕES / PRAZO / SPOT (`UF_CRM_486_1765199216138`) | lista |  |  |  |
| OBSERVAÇÕES / SOLICITAÇÃO / PAGAMENTO (`UF_CRM_486_1765199217137`) | texto |  |  |  |
| ORDEM DE COMPRA (`UF_CRM_486_1765199217597`) | texto |  |  |  |
| ORDEM DE COMPRA / SPOT (`UF_CRM_486_1765199218542`) | texto |  |  |  |
| PAGAMENTO / PEDIDO / PERCENTUAL % (`UF_CRM_486_1765199219002`) | lista |  |  |  |
| PIX VALIDADO (`UF_CRM_486_1765199221398`) | data e hora |  |  |  |
| PRAZO / ENTREGA / ENVIO PEDIDO (`UF_CRM_486_1765199221908`) | data |  |  |  |
| PRAZO / FORNECEDOR / COMERCIAL (`UF_CRM_486_1765199223176`) | texto |  |  |  |
| PRAZO / GRAVAÇÃO / COMERCIAL (`UF_CRM_486_1765199224569`) | texto |  |  |  |
| PREVISÃO / ENTREGA / FORNECEDOR (`UF_CRM_486_1765199225963`) | data e hora |  |  |  |
| PREVISÃO / ENTREGA / TRANSPORTADORA (`UF_CRM_486_1765199226437`) | data e hora |  |  |  |
| PREVISÃO / LIBERAÇÃO / COLETA (`UF_CRM_486_1765199227422`) | data e hora |  |  |  |
| PRINT / COT / FORNECEDOR / COMERCIAL (`UF_CRM_486_1765199229283`) | arquivo |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_486_1765199232222`) | texto |  |  |  |
| RAMO DE ATIVIDADE / FORNECEDOR / PRODUTO (`UF_CRM_486_1765199234585`) | lista |  |  | AGENDA E CADERNO / INDÚSTRIA GRÁFICA · COBRE / UTENSÍLIOS / FABRICANTE · SQUEEZE / PLÁSTICO / FABRICANTE |
| SOLICITAÇÃO / CANCELAMENTO / PEDIDO / XBZ (`UF_CRM_486_1765199237663`) | lista |  |  |  |
| STATUS / FINANCEIRO / PEDIDO / #XBZ (`UF_CRM_486_1765199238616`) | lista |  |  |  |
| STATUS / GERAL / PEDIDO / ASIA IMPORT (`UF_CRM_486_1765199239576`) | lista |  |  |  |
| STATUS / GERAL / PEDIDO / SPOT (`UF_CRM_486_1765199240044`) | lista |  |  |  |
| STATUS / LOGÍSTICO / LIBERAÇÃO / PEDIDO / #XBZ (`UF_CRM_486_1765199240999`) | lista |  |  |  |
| STATUS / PEDIDO / #XBZ (`UF_CRM_486_1765199241450`) | lista |  |  |  |
| STATUS / PEDIDO / FORNECEDOR / SECUNDÁRIO (`UF_CRM_486_1765199242425`) | lista |  |  |  |
| STATUS / PEDIDO / SÓ MARCAS (`UF_CRM_486_1765199242889`) | lista |  |  |  |
| STATUS 01 / PEDIDO / SPOT (`UF_CRM_486_1765199245729`) | data e hora |  |  |  |
| TEXTO / COTAÇÃO (`UF_CRM_486_1765199247357`) | lista |  |  | TEXTO 01 · TEXTO 02 · TEXTO 03 · TEXTO 04 · TEXTO 05 · TEXTO 06 |
| TIPO / CHAVE / PIX (`UF_CRM_486_1765199248342`) | lista |  |  |  |
| TIPO / CONTA (`UF_CRM_486_1765199248805`) | lista |  |  |  |
| TIPO / ENTREGA / RETIRADA (`UF_CRM_486_1765199249762`) | lista |  |  |  |
| TIPO / FRETE / FORNECEDOR (`UF_CRM_486_1765199250257`) | lista |  |  |  |
| TRANSPORTADORA / ENTREGA (`UF_CRM_486_1765199251233`) | vínculo CRM |  |  | COMPANY, DEAL |
| TRANSPORTADORA / RESPONSÁVEL / ENTREGA (`UF_CRM_486_1765199251845`) | lista |  |  |  |
| VALOR TOTAL / NEGOCIADO / GRAVAÇÃO (`UF_CRM_486_1765199254861`) | dinheiro |  |  |  |
| VALOR UNITÁRIO / NEGOCIADO / FORNECEDOR (`UF_CRM_486_1765199255823`) | dinheiro |  |  |  |
| GRUPO / COR / ÍTEM (`UF_CRM_486_1765381149`) | lista |  | sim | C20 / AMARELO · C10 / AZUL · C30 / VERMELHO |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_486_1765381199`) | lista |  | sim | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| NUANCE / COR / ÍTEM (`UF_CRM_486_1765381287`) | lista |  | sim | LEITOSO · TRANSLÚCIDO · ESCURO · CLARO |
| ENVIAR / COTAÇÃO / FORNECEDOR (`UF_CRM_486_1765382615`) | lista |  | sim | WHATSAPP · E-MAIL |
| VENDEDOR (`UF_CRM_486_1765392495`) | colaborador |  |  |  |
| ÍTEM / NEGOCIO (`UF_CRM_486_1765395156`) | vínculo CRM |  |  | DYNAMIC_2054 |
| VALOR TOTAL / NEGOCIADO / FORNECEDOR (`UF_CRM_486_1765396271`) | dinheiro |  |  |  |
| GRUPO / PRODUÇÃO (`UF_CRM_486_1765460790`) | lista |  |  | PRONTA ENTREGA / LISO · FABRICADO / LISO · FABRICADO / PERSONALIZADO |
| QUANTIDADE / PEDIDO (`UF_CRM_486_1765462572`) | texto |  |  |  |
| #AUTOMAÇÃO / IDPRODUTO (`UF_CRM_486_1765555731`) | texto |  |  |  |
| #AUTOMAÇÃO / QUANTIDADE (`UF_CRM_486_1765555763`) | texto |  |  |  |
| #AUTOMAÇÃO / VALOR (`UF_CRM_486_1765555777`) | texto |  |  |  |
| DATA/HORA / ENTREGA / FORNECEDOR (`UF_CRM_486_1765635281`) | data e hora |  |  |  |
| #AUTOMAÇÃO / ADICIONA PRODUTOS RODOU? (`UF_CRM_486_1765651819`) | sim/não |  |  |  |
| FORNECEDORES / SECUNDÁRIOS (`UF_CRM_486_1765716816`) | vínculo CRM |  | sim | COMPANY |
| FOTO / MOCKUP / COTAÇÃO (`UF_CRM_486_1765723935`) | arquivo |  | sim |  |
| #AUTOMAÇÃO / IDS COTAÇÃO (`UF_CRM_486_1766084269`) | texto |  | sim |  |
| #AUTOMAÇÃO / COTAÇÃO (`UF_CRM_486_1766522194`) | lista |  |  | ORIGINAL · DESMEMBRADA |
| OBSERVAÇÕES / COTAÇÃO (`UF_CRM_486_1767093338`) | texto |  |  |  |
| FORNECEDOR / SUGESTÃO / COMERCIAL (`UF_CRM_486_1767098965`) | vínculo CRM |  |  | COMPANY |
| FORNECEDOR / GRAV / SUGESTÃO / COMERCIAL (`UF_CRM_486_1767098982`) | vínculo CRM |  |  | LEAD |
| COT / PRODUTO / COMERCIAL (`UF_CRM_486_1767099037`) | vínculo CRM |  |  | DYNAMIC_2018 |
| COT / GRAVAÇÃO / COMERCIAL (`UF_CRM_486_1767099124`) | vínculo CRM |  |  | DYNAMIC_2018 |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_486_1767730808699`) | lista |  |  | SILK / TÊXTIL · FIBER / LASER · DECALQUE / APLICAÇÃO E QUEIMA · DECALQUE / IMPRESSÃO · IMPRESÃO / DIGITAL UV · TAMPOGRAFIA · SILK / VINÍLICO/UV / PLANO · SILK / VINÍLICO/UV / ROTATIVO · LASER / CO2 · LASER / UV · HOT STAMPING · DTF / TÊXTIL / IMPRESSÃO + APLICAÇÃO · DECALQUE / SILK · DTF / TÊXTIL / IMPRESSÃO · DTF / UV / IMPRESSÃO + APLICAÇÃO · DTF / UV / IMPRESSÃO · SUBLIMAÇÃO / TECIDO / IMPRESSÃO + APLICAÇÃO · SUBLIMAÇÃO / TECIDO / IMPRESSÃO · DECALQUE / QUEIMA · DECALQUE / SILK + QUEIMA · HEAT TRANSFER / IMPRESSÃO · HEAT TRANSFER / IMPRESSÃO + APLICAÇÃO · HEAT TRANSFER / APLICAÇÃO · DIGITAL / UV / PLANO · DIGITAL / UV / ROTATIVO · ADESIVO / GRAFICO 4/0 |
| LOCAL / GRAVAÇÃO (`UF_CRM_486_1767730877009`) | lista |  |  | LADO "A" · LADO "B" · FRENTE · COSTAS |
| QDE. CORES / GRAVAÇÃO (`UF_CRM_486_1767730935545`) | lista |  |  | 01 / COR · 02 / CORES · 03 / CORES · 04 / CORES · POLICROMIA / FULL COLOR |
| TAMANHO / GRAV / CM / LARGURA X ALTURA (`UF_CRM_486_1767730975097`) | texto |  |  |  |
| FORNECEDORES / GRAVAÇÃO (`UF_CRM_486_1767731165`) | vínculo CRM |  | sim | COMPANY |
| DATA/HORA / ENTREGA / GRAVAÇÃO (`UF_CRM_486_1767731622187`) | data |  |  |  |
| FORNECEDOR (`UF_CRM_486_1767731867`) | vínculo CRM |  |  | COMPANY |
| CONTATOS / FORNECEDOR (`UF_CRM_486_1767731943`) | vínculo CRM |  | sim | CONTACT |
| #AUTOMAÇÃO / BUSCAR GRAVAÇÃO JA RODOU? (`UF_CRM_486_1767789566`) | sim/não |  |  |  |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_486_1774616822`) | texto |  |  |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_26_1764595189`) | vínculo CRM |  |  | LEAD |

### Ordem | Compra (2216) — 116 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| NEGÓCIO (`UF_CRM_488_DEAL_LINK`) | vínculo CRM |  |  | DEAL |
| CLIENTE / EMPRESA (`UF_CRM_488_CLIENTE`) | vínculo CRM |  |  | COMPANY |
| VALOR / TOTAL (`UF_CRM_488_VALOR_TOTAL`) | dinheiro |  |  |  |
| VALOR / FRETE (`UF_CRM_488_VALOR_FRETE`) | dinheiro |  |  |  |
| COR / ÍTEM / FORNECEDOR (`UF_CRM_488_PRODUTO_COR`) | texto |  |  |  |
| FORNECEDOR / CÓDIGO (`UF_CRM_488_FORNECEDOR_CODIGO`) | texto |  |  |  |
| FORNECEDOR / PREÇO UN (`UF_CRM_488_FORNECEDOR_PRECO`) | dinheiro |  |  |  |
| ENTREGA / ENDEREÇO (`UF_CRM_488_ENDERECO_ENTREGA`) | texto |  |  |  |
| ENTREGA / UF (`UF_CRM_488_UF_ENTREGA`) | texto |  |  |  |
| #ERRO / PEDIDO / XBZ (`UF_CRM_488_1765199263081`) | lista |  |  | ERRO INTERNO / GERAÇÃO PEDIDO · IP BLOQUEADO / LIME DE ACESSOS EXCEDIDO OU CADASTRO BLOQUEADO |
| CENTRO / CUSTO / NEGÓCIO (`UF_CRM_488_1765199272018`) | lista |  |  |  |
| CENTRO / CUSTO / ÍTEM (`UF_CRM_488_1765199273029`) | vínculo CRM |  |  | COMPANY, DEAL |
| CÓDIGO / ÍTEM / FORNECEDOR (`UF_CRM_488_1765199276357`) | texto |  |  |  |
| COLETA / RETIRADA (`UF_CRM_488_1765199277327`) | lista |  |  |  |
| COMPROVANTE / PAGAMENTO (`UF_CRM_488_1765199277780`) | arquivo |  |  |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_488_1765199285155`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_488_1765199288158`) | data e hora |  |  |  |
| DATA/HORA / EMISSÃO PEDIDO / FORNECEDOR (`UF_CRM_488_1765199290639`) | data e hora |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_488_1765199291129`) | data e hora |  |  |  |
| DATA/HORA / STATUS / PEDIDO / FORNECEDOR (`UF_CRM_488_1765199292074`) | data e hora |  |  |  |
| EMITIR PEDIDO / GRUPO / EMPRESA (`UF_CRM_488_1765199292609`) | lista |  |  | BRASIL MARCAS - SP · JOAQUIM ATAIDES - RR · JOÃO ROSA - RR |
| EMPRESA / FORNECEDOR (`UF_CRM_488_1765199293559`) | vínculo CRM |  |  | COMPANY, DEAL |
| ESTOQUE / EXTERNO / PREVISÃO (`UF_CRM_488_1765199294926`) | data |  |  |  |
| FAVORECIDO / CREDOR (`UF_CRM_488_1765199296774`) | vínculo CRM |  |  | COMPANY, DEAL |
| FORMA / PAGAMENTO / SPOT (`UF_CRM_488_1765199299205`) | lista |  |  |  |
| FORNECEDOR / PRINCIPAL (`UF_CRM_488_1765199301130`) | vínculo CRM |  |  | COMPANY |
| FRETE / PEDIDO (`UF_CRM_488_1765199303939`) | lista |  |  |  |
| GRUPO / COR / ÍTEM (`UF_CRM_488_1765199304889`) | lista |  |  | C20 / AMARELO · C10 / AZUL · C30 / VERMELHO |
| LOCAL / COLETA / FORNECEDOR (`UF_CRM_488_1765199306284`) | vínculo CRM |  |  | COMPANY, DEAL |
| LOCAL / COLETA / RETIRADA / ASIA IMPORT (`UF_CRM_488_1765199306741`) | lista |  |  |  |
| LOCAL / COLETA / RETIRADA / SPOT (`UF_CRM_488_1765199307698`) | lista |  |  |  |
| LOCAL / COLETA / RETIRADA / XBZ BRINDES (`UF_CRM_488_1765199308165`) | lista |  |  | ✅ DEPÓSITO / CD / RUA DA INDEPENDÊNCIA Nº 705 / CAMBUCI - SP · ⚠ SHOWROOM / RUA ANTÔNIO PAIS Nº 90 / LUZ - SP |
| LOCAL / ENTREGA / FORNECEDOR (`UF_CRM_488_1765199309115`) | vínculo CRM |  |  | COMPANY |
| MATERIAL / EVENTO (`UF_CRM_488_1765199309558`) | lista |  |  | SIM |
| Nº PEDIDO / FORNECEDOR (`UF_CRM_488_1765199310974`) | texto |  |  |  |
| Nº PEDIDO CLIENTE / SPOT (`UF_CRM_488_1765199311904`) | texto |  |  |  |
| NOTA FISCAL / ARQUIVO (`UF_CRM_488_1765199312381`) | arquivo |  |  |  |
| NUANCE / COR / ÍTEM (`UF_CRM_488_1765199313357`) | lista |  |  | LEITOSO · TRANSLÚCIDO · ESCURO · CLARO |
| OBERVAÇÕES / PEDIDO / SPOT (`UF_CRM_488_1765199313811`) | lista |  |  |  |
| OBSERVAÇÕES / GERAIS / PEDIDO / SPOT (`UF_CRM_488_1765199314777`) | texto |  |  |  |
| OBSERVAÇÕES / PAGAMENTO / SPOT (`UF_CRM_488_1765199315279`) | lista |  |  |  |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_488_1765199316224`) | texto |  |  |  |
| OBSERVAÇÕES / PEDIDO AMOSTRA / SPOT (`UF_CRM_488_1765199316722`) | lista |  |  |  |
| OBSERVAÇÕES / PRAZO / SPOT (`UF_CRM_488_1765199317709`) | lista |  |  |  |
| OBSERVAÇÕES / SOLICITAÇÃO / PAGAMENTO (`UF_CRM_488_1765199318253`) | texto |  |  |  |
| ORDEM DE COMPRA / XBZ (`UF_CRM_488_1765199319199`) | texto |  |  |  |
| ORDEM DE COMPRA / SPOT (`UF_CRM_488_1765199319648`) | texto |  |  |  |
| PAGAMENTO / PEDIDO / PERCENTUAL % (`UF_CRM_488_1765199320594`) | lista |  |  | PAGAMENTO / TOTAL · PAGAMENTO / PARCIAL / ENTRADA 50% · PAGAMENTO / PARCIAL / RESTANTE 50% · PAGAMENTO / PARCIAL / FRACIONADO |
| PRAZO / ENTREGA / ENVIO PEDIDO (`UF_CRM_488_1765199323492`) | data |  |  |  |
| PRAZO / PAGAMENTO (`UF_CRM_488_1765199326396`) | lista |  |  |  |
| PREVISÃO / ENTREGA / FORNECEDOR (`UF_CRM_488_1765199326872`) | data e hora |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_488_1765199333949`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_488_1765199334424`) | texto |  |  |  |
| STATUS / FINANCEIRO / CP (`UF_CRM_488_1765199340312`) | lista |  |  |  |
| STATUS / FINANCEIRO / PEDIDO / #XBZ (`UF_CRM_488_1765199341310`) | lista |  |  | ⚠ PAGAMENTO PENDENTE · ✅ PAGO |
| STATUS / GERAL / PEDIDO / ASIA IMPORT (`UF_CRM_488_1765199341861`) | lista |  |  |  |
| STATUS LOGÍSTICO / LIBERAÇÃO PEDIDO / #XBZ (`UF_CRM_488_1765199343515`) | lista |  |  |  ✨ PEDIDO / EMITIDO · ⚠ PEDIDO / PROCESSO DE SEPARAÇÃO · ⚡ PEDIDO / LIBERADO RETIRADA / ENVIO · ✅ PEDIDO / RETIRADO / ENVIADO · ⛔ PEDIDO / CANCELADO |
| STATUS / PEDIDO / #XBZ (`UF_CRM_488_1765199344478`) | lista |  |  | ⚠ AGUARDANDO / APROVAÇÃO VENDEDOR / XBZ · ✨ PEDIDO / EMITIDO · ⏱ PEDIDO / AGUARDANDO PAGAMENTO · ▶ PEDIDO / SEPARAÇÃO · ▶ PEDIDO / PRONTO RETIRADA · ⚠ AGUARDANDO CHEGADA / ENCOMENDA FORNECEDOR PARCEIRO · ⛔ PEDIDO / CANCELADO APÓS CONFERÊNCIA · ⛔ PEDIDO/WEB / CANCELADO |
| STATUS / PEDIDO / FORNECEDOR / SELECIONADO (`UF_CRM_488_1765199345380`) | lista |  |  |  |
| STATUS / PEDIDO / SÓ MARCAS (`UF_CRM_488_1765199346358`) | lista |  |  |  |
| TIPO / CHAVE PIX (`UF_CRM_488_1765199351390`) | lista |  |  | CNPJ · CPF · CELULAR · E-MAIL · ALEATÓRIA · QR CODE |
| TIPO / CONTA (`UF_CRM_488_1765199352364`) | lista |  |  |  |
| VALOR / UNITÁRIO (`UF_CRM_488_1765199358928`) | dinheiro |  |  |  |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_488_1765199364723`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| VENDEDOR (`UF_CRM_488_1765631248`) | colaborador |  |  |  |
| ÍTEM / NEGOCIO (`UF_CRM_488_1765631349`) | vínculo CRM |  |  | DYNAMIC_2054 |
| COTAÇÃO / PRONTA ENTREGA / LISO (`UF_CRM_488_1765631831`) | vínculo CRM |  |  | DYNAMIC_2212 |
| FORMA PAGAMENTO / FORNECEDOR (`UF_CRM_488_1765636813`) | lista |  | sim | 100% ANTECIPADO / Á VISTA · 50% ENVIO ORDEM DE SERVIÇO / 50% DESPACHO DO PEDIDO · PIX / TRANSFERÊNCIA / DEPÓSITO · CARTÃO DE DÉBITO · CARTÃO DE CRÉDITO · BOLETO / FATURADO |
| CENTRO / CUSTO / GERAL (`UF_CRM_488_1765637039`) | lista |  |  | AQUISIÇÃO MERCADORIAS / REVENDA |
| OBSERVAÇÕES / ÍTEM: (`UF_CRM_488_1765645160`) | texto |  |  |  |
| GRUPO / PRODUÇÃO (`UF_CRM_488_1765650380`) | lista |  |  | PRONTA ENTREGA / LISO · FABRICADO / LISO · FABRICADO / PERSONALIZADO |
| FAVORECIDO / PIX (`UF_CRM_488_1766334648`) | texto |  |  |  |
| CHAVE PIX / FAVORECIDO (`UF_CRM_488_1766334849`) | texto |  |  |  |
| #AUTOMAÇÃO / IDTEM / NEGOCIO (`UF_CRM_488_1766747295`) | texto |  |  |  |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_488_1766842452`) | arquivo |  | sim |  |
| FORNECEDOR (`UF_CRM_488_1768506999`) | vínculo CRM |  |  | COMPANY |
| CONTATOS / FORNECEDOR (`UF_CRM_488_1768507016`) | vínculo CRM |  |  | CONTACT |
| VALOR TOTAL (`UF_CRM_488_1770486473919`) | dinheiro |  |  |  |
| VALOR ENTRADA (`UF_CRM_488_1770486515790`) | dinheiro |  |  |  |
| VALOR RESTANTE (`UF_CRM_488_1770486534014`) | dinheiro |  |  |  |
| PIX VALIDADO (`UF_CRM_488_1770490125`) | data e hora |  |  |  |
| #AUTOMAÇÃO / PAGSOLICITADO (`UF_CRM_488_1770554266`) | sim/não |  |  |  |
| PRIORIDADE / PAGAMENTO (`UF_CRM_488_1770893057279`) | lista |  |  | ALTA · MEDIA · BAIXA |
| TIPO / FRETE / FORNECEDOR (`UF_CRM_488_1772294009`) | lista |  |  | FORNECEDOR / ENTREGA · PROMO BRINDES / PRECISA COLETAR |
| TRANSPORTADORA / RESPONSÁVEL / ENTREGA (`UF_CRM_488_1772294094`) | lista |  |  | BARILOG · BTL CARGO |
| TRANSPORTADORA - ENTREGA (`UF_CRM_488_1772294142`) | vínculo CRM |  |  | COMPANY |
| LISTA / ENDEREÇO ENTREGA / SPOT (`UF_CRM_488_1772294170`) | lista |  |  | PROMO BRINDES  · ARTSTILO GRAVAÇÕES · POLO GRAVAÇÕES · BARILOG TRANSPORTES - BRÁS - SP |
| PREVISÃO / ENTREGA / TRANSPORTADORA (`UF_CRM_488_1772294292`) | data e hora |  |  |  |
| VOLUMES (`UF_CRM_488_1772804922`) | texto |  |  |  |
| STATUS / GERAL / PEDIDO / #SPOT (`UF_CRM_488_1772811615`) | lista |  |  | SUBMETIDA · EM PROCESSAMENTO · PROCESSADA · AGUARDANDO PAGAMENTO · PAGO · PENDÊNCIA LAYOUT · EM SEPARAÇÃO · EM PRODUÇÃO · EXPEDIDA - ENVIADA · ANULADA |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_488_1774114094`) | lista |  |  | SILK / TÊXTIL · FIBER / LASER · DECALQUE / APLICAÇÃO E QUEIMA · DECALQUE / IMPRESSÃO · IMPRESÃO / DIGITAL UV · TAMPOGRAFIA · SILK / VINÍLICO/UV / PLANO · SILK / VINÍLICO/UV / ROTATIVO · LASER / CO2 · LASER / UV · HOT STAMPING · DTF / TÊXTIL / IMPRESSÃO + APLICAÇÃO · DECALQUE / SILK · DTF / TÊXTIL / IMPRESSÃO · DTF / UV / IMPRESSÃO + APLICAÇÃO · DTF / UV / IMPRESSÃO · SUBLIMAÇÃO / TECIDO / IMPRESSÃO + APLICAÇÃO · SUBLIMAÇÃO / TECIDO / IMPRESSÃO · DECALQUE / QUEIMA · DECALQUE / SILK + QUEIMA · HEAT TRANSFER / IMPRESSÃO · HEAT TRANSFER / IMPRESSÃO + APLICAÇÃO · HEAT TRANSFER / APLICAÇÃO · DIGITAL / UV / PLANO · DIGITAL / UV / ROTATIVO · ADESIVO / GRAFICO 4/0 |
| ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO? (`UF_CRM_170_1764677329`) | texto |  |  |  |
| OBSERVAÇÕES: (`UF_CRM_26_1759321746186`) | texto |  |  |  |
| #AUTOMAÇÃO VALOR (`UF_CRM_486_1765555777`) | texto |  |  |  |
| #AUTOMAÇÃO / ADICIONA PRODUTOS RODOU? (`UF_CRM_486_1765651819`) | sim/não |  |  |  |
| #AUTOMAÇÃO / ID+PRODUTO (`UF_CRM_486_1765555731`) | texto |  |  |  |
| #AUTOMAÇÃO / QUANTIDADE (`UF_CRM_486_1765555763`) | texto |  |  |  |
| ARTES / MOCKUP / APROVADO (`UF_CRM_486_1765199159438`) | arquivo |  |  |  |
| DATA/HORA / COTAÇÃO (`UF_CRM_486_1765199188683`) | data |  |  |  |
| DATA/HORA / ENTREGA / FORNECEDOR (`UF_CRM_486_1765635281`) | data e hora |  |  |  |
| ENVIAR / PEDIDO / FORNECEDOR (`UF_CRM_486_1765382615`) | lista |  | sim | WHATSAPP · E-MAIL · AUTOMAÇÃO / SISTEMA |
| FORNECEDOR / NOME (`UF_CRM_486_FORNECEDOR`) | texto |  |  |  |
| FORNECEDORES / SECUNDÁRIOS (`UF_CRM_486_1765716816`) | vínculo CRM |  | sim | COMPANY |
| Nº NOTA FISCAL/FATURA (`UF_CRM_486_1765199208737`) | texto |  |  |  |
| NÚMERO / PEDIDO (`UF_CRM_486_NUMERO_PEDIDO`) | texto |  |  |  |
| PRAZO / NEGOCIADO / FORNECEDOR (`UF_CRM_486_1765199223176`) | texto |  |  |  |
| PRAZO / NEGOCIADO / GRAVAÇÃO (`UF_CRM_486_1765199224569`) | texto |  |  |  |
| PRINT / VALOR UNITÁRIO COM DESCONTO / NEGOCIADO C/ VENDEDOR (`UF_CRM_486_1765199229283`) | arquivo |  |  |  |
| RAMO DE ATIVIDADE / FORNECEDOR / PRODUTO (`UF_CRM_486_1765199234585`) | lista |  |  | Agendas e Cadernos / Indústria Gráfica · Cobre / Utensílios / Fabricante · Alumínio / Utensílios / Fabricante |
| REPETIÇÃO / PEDIDO (`UF_CRM_26_1764595189`) | vínculo CRM |  |  | LEAD |
| STATUS / PEDIDO / FORNECEDOR / SECUNDÁRIO (`UF_CRM_486_1765199242425`) | lista |  |  |  |
| TEXTO / COTAÇÃO (`UF_CRM_486_1765199247357`) | lista |  |  | TEXTO 01 · TEXTO 02 · TEXTO 03 · TEXTO 04 · TEXTO 05 |
| TIPO / ENTREGA / RETIRADA (`UF_CRM_486_1765199249762`) | lista |  |  |  |
| VALOR / GRAVAÇÃO (`UF_CRM_486_VALOR_GRAVACAO`) | dinheiro |  |  |  |
| VALOR / PRODUTOS (`UF_CRM_486_VALOR_PRODUTOS`) | dinheiro |  |  |  |
| VALOR / TOTAL / NEGOCIADO / GRAVAÇÃO (`UF_CRM_486_1765199254861`) | dinheiro |  |  |  |

### Acompanhamento | Pedidos (2226) — 56 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| LOCAL / ENTREGA (`UF_CRM_492_1766140861`) | vínculo CRM |  |  | COMPANY |
| TIPO / TRANSPORTE (`UF_CRM_492_1766140908`) | lista |  |  | INTERNO / SÃO PAULO/SP (LALAMOVE) · EXTERNO |
| ORDEM / COMPRA (`UF_CRM_492_1772975988`) | vínculo CRM |  |  | DYNAMIC_2216 |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_492_1774182359`) | lista |  |  | SILK / TÊXTIL · FIBER / LASER · DECALQUE / APLICAÇÃO E QUEIMA · DECALQUE / IMPRESSÃO · IMPRESÃO / DIGITAL UV · TAMPOGRAFIA · SILK / VINÍLICO/UV / PLANO · SILK / VINÍLICO/UV / ROTATIVO · LASER / CO2 · LASER / UV · HOT STAMPING · DTF / TÊXTIL / IMPRESSÃO + APLICAÇÃO · DECALQUE / SILK · DTF / TÊXTIL / IMPRESSÃO · DTF / UV / IMPRESSÃO + APLICAÇÃO · DTF / UV / IMPRESSÃO · SUBLIMAÇÃO / TECIDO / IMPRESSÃO + APLICAÇÃO · SUBLIMAÇÃO / TECIDO / IMPRESSÃO · DECALQUE / QUEIMA · DECALQUE / SILK + QUEIMA · HEAT TRANSFER / IMPRESSÃO · HEAT TRANSFER / IMPRESSÃO + APLICAÇÃO · HEAT TRANSFER / APLICAÇÃO · DIGITAL / UV / PLANO · DIGITAL / UV / ROTATIVO · ADESIVO / GRAFICO 4/0 |
| ARTES / MOCKUP / APROVADO (`UF_CRM_486_1765199159438`) | arquivo |  |  |  |
| CLIENTE / EMPRESA (`UF_CRM_488_CLIENTE`) | vínculo CRM |  |  | COMPANY |
| COMPROVANTE / PAGAMENTO (`UF_CRM_488_1765199277780`) | arquivo |  |  |  |
| CONTATOS / FORNECEDOR (`UF_CRM_488_1768507016`) | vínculo CRM |  |  | CONTACT |
| DATA ENTREGA / PEDIDO (`UF_CRM_488_1765199285155`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_488_1765199288158`) | data e hora |  |  |  |
| DATA/HORA / EMISSÃO PEDIDO / FORNECEDOR (`UF_CRM_488_1765199290639`) | data e hora |  |  |  |
| DATA/HORA / ENTREGA / FORNECEDOR (`UF_CRM_486_1765635281`) | data e hora |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_488_1765199291129`) | data e hora |  |  |  |
| FORNECEDOR (`UF_CRM_488_1768506999`) | vínculo CRM |  |  | COMPANY |
| GRUPO / COR / ÍTEM (`UF_CRM_488_1765199304889`) | lista |  |  | C20 / AMARELO · C10 / AZUL · C30 / VERMELHO |
| GRUPO / PRODUÇÃO (`UF_CRM_488_1765650380`) | lista |  |  | PRONTA ENTREGA / LISO · FABRICADO / LISO · FABRICADO / PERSONALIZADO |
| ÍTEM / NEGOCIO (`UF_CRM_488_1765631349`) | vínculo CRM |  |  | DYNAMIC_2054 |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_488_1766842452`) | arquivo |  | sim |  |
| LISTA / ENDEREÇO ENTREGA / SPOT (`UF_CRM_488_1772294170`) | lista |  |  | PROMO BRINDES · ARTSTILO GRAVAÇÕES · POLO GRAVAÇÕES · BARILOG TRANSPORTES - BRÁS - SP |
| LOCAL / COLETA / RETIRADA / ASIA IMPORT (`UF_CRM_488_1765199306741`) | lista |  |  |  |
| LOCAL / COLETA / RETIRADA / SPOT (`UF_CRM_488_1765199307698`) | lista |  |  |  |
| MATERIAL / EVENTO (`UF_CRM_488_1765199309558`) | lista |  |  | SIM |
| NEGÓCIO (`UF_CRM_488_DEAL_LINK`) | vínculo CRM |  |  | DEAL |
| NOTA FISCAL / ARQUIVO (`UF_CRM_488_1765199312381`) | arquivo |  |  |  |
| NUANCE / COR / ÍTEM (`UF_CRM_488_1765199313357`) | lista |  |  | LEITOSO · TRANSLÚCIDO · ESCURO · CLARO |
| Nº NOTA FISCAL/FATURA (`UF_CRM_486_1765199208737`) | texto |  |  |  |
| Nº PEDIDO / FORNECEDOR (`UF_CRM_488_1765199310974`) | texto |  |  |  |
| OBSERVAÇÕES / ÍTEM: (`UF_CRM_488_1765645160`) | texto |  |  |  |
| OBSERVAÇÕES: (`UF_CRM_26_1759321746186`) | texto |  |  |  |
| PREVISÃO / ENTREGA / FORNECEDOR (`UF_CRM_488_1765199326872`) | data e hora |  |  |  |
| PREVISÃO / ENTREGA / TRANSPORTADORA (`UF_CRM_488_1772294292`) | data e hora |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_488_1765199333949`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_488_1765199334424`) | texto |  |  |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_26_1764595189`) | vínculo CRM |  |  | LEAD |
| STATUS LOGÍSTICO / LIBERAÇÃO PEDIDO / #XBZ (`UF_CRM_488_1765199343515`) | lista |  |  | ✨ PEDIDO / EMITIDO · ⚠ PEDIDO / PROCESSO DE SEPARAÇÃO · ⚡ PEDIDO / LIBERADO RETIRADA / ENVIO · ✅ PEDIDO / RETIRADO / ENVIADO · ⛔ PEDIDO / CANCELADO |
| STATUS / GERAL / PEDIDO / #SPOT (`UF_CRM_488_1772811615`) | lista |  |  | SUBMETIDA · EM PROCESSAMENTO · PROCESSADA · AGUARDANDO PAGAMENTO · PAGO · PENDÊNCIA LAYOUT · EM SEPARAÇÃO · EM PRODUÇÃO · EXPEDIDA - ENVIADA · ANULADA · AGUARDANDO ARTE · APROVAÇÃO DE LAYOUT · AGUARDANDO ESTOQUE · FATURADA |
| STATUS / GERAL / PEDIDO / ASIA IMPORT (`UF_CRM_488_1765199341861`) | lista |  |  |  |
| STATUS / PEDIDO / #XBZ (`UF_CRM_488_1765199344478`) | lista |  |  | ⚠ AGUARDANDO / APROVAÇÃO VENDEDOR / XBZ · ✨ PEDIDO / EMITIDO · ⏱ PEDIDO / AGUARDANDO PAGAMENTO · ▶ PEDIDO / SEPARAÇÃO · ▶ PEDIDO / PRONTO RETIRADA · ⚠ AGUARDANDO CHEGADA / ENCOMENDA FORNECEDOR PARCEIRO · ⛔ PEDIDO / CANCELADO APÓS CONFERÊNCIA · ⛔ PEDIDO/WEB / CANCELADO |
| STATUS / PEDIDO / FORNECEDOR / SECUNDÁRIO (`UF_CRM_486_1765199242425`) | lista |  |  |  |
| STATUS / PEDIDO / FORNECEDOR / SELECIONADO (`UF_CRM_488_1765199345380`) | lista |  |  |  |
| STATUS / PEDIDO / SÓ MARCAS (`UF_CRM_488_1765199346358`) | lista |  |  |  |
| TIPO / FRETE / FORNECEDOR (`UF_CRM_488_1772294009`) | lista |  |  | FORNECEDOR / ENTREGA · PROMO BRINDES / PRECISA COLETAR |
| TRANSPORTADORA / ENTREGA (`UF_CRM_488_1772294142`) | vínculo CRM |  |  | COMPANY |
| TRANSPORTADORA / RESPONSÁVEL / ENTREGA (`UF_CRM_488_1772294094`) | lista |  |  | BARILOG · BTL CARGO |
| VALOR TOTAL (`UF_CRM_488_1770486473919`) | dinheiro |  |  |  |
| VALOR / FRETE (`UF_CRM_488_VALOR_FRETE`) | dinheiro |  |  |  |
| VALOR / TOTAL (`UF_CRM_488_VALOR_TOTAL`) | dinheiro |  |  |  |
| VALOR / UNITÁRIO (`UF_CRM_488_1765199358928`) | dinheiro |  |  |  |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_488_1765199364723`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| VENDEDOR (`UF_CRM_488_1765631248`) | colaborador |  |  |  |
| VOLUMES (`UF_CRM_488_1772804922`) | texto |  |  |  |
| LOCAL / COLETA  (`UF_CRM_488_1765199306284`) | vínculo CRM |  |  | COMPANY |
| LOCAL / COLETA / RETIRADA / XBZ BRINDES (`UF_CRM_488_1765199308165`) | lista |  |  | ✅ DEPÓSITO / CD / RUA DA INDEPENDÊNCIA Nº 705 / CAMBUCI - SP · ⚠ SHOWROOM / RUA ANTÔNIO PAIS Nº 90 / LUZ - SP |
| LOCAL / ENTREGA / FORNECEDOR (`UF_CRM_488_1765199309115`) | vínculo CRM |  |  | COMPANY |
| PRIORIDADE / PAGAMENTO (`UF_CRM_488_1770893057279`) | lista |  |  | ALTA · MEDIA · BAIXA |
| STATUS / FINANCEIRO / PEDIDO / #XBZ (`UF_CRM_488_1765199341310`) | lista |  |  | ⚠ PAGAMENTO PENDENTE · ✅ PAGO |

### Compras | Gravação (1366) — 0 campos

_Sem campos personalizados._

## 5. Homologação (fornecedor, transportadora, motorista)


### Prospecção | Fornecedores (1806) — 31 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| ASSUNTO - PROCESSO 01 (`UF_CRM_310_1764277839`) | texto |  |  |  |
| ASSUNTO - PROCESSO 02 (`UF_CRM_310_1764277872`) | texto |  |  |  |
| ASSUNTO - PROCESSO 03 (`UF_CRM_310_1764277889`) | texto |  |  |  |
| AUTOR - PROCESSO 01 (`UF_CRM_310_1764277906`) | texto |  |  |  |
| AUTOR - PROCESSO 02 (`UF_CRM_310_1764277930`) | texto |  |  |  |
| AUTOR - PROCESSO 03 (`UF_CRM_310_1764277943`) | texto |  |  |  |
| CLASSE - PROCESSO 01 (`UF_CRM_310_1764277958`) | texto |  |  |  |
| CLASSE - PROCESSO 02 (`UF_CRM_310_1764277965`) | texto |  |  |  |
| CLASSE - PROCESSO 03 (`UF_CRM_310_1764277975`) | texto |  |  |  |
| DATA INICIAL - PROCESSO 01 (`UF_CRM_310_1764277989`) | data |  |  |  |
| DATA INICIAL - PROCESSO 02 (`UF_CRM_310_1764278001`) | data |  |  |  |
| DATA INICIAL - PROCESSO 03 (`UF_CRM_310_1764278018`) | data |  |  |  |
| LINK - PROCESSOS (`UF_CRM_310_1764278076`) | link |  |  |  |
| PROCESSO - 01 (`UF_CRM_310_1764278091`) | texto |  |  |  |
| PROCESSO - 02 (`UF_CRM_310_1764278107`) | texto |  |  |  |
| PROCESSO - 03 (`UF_CRM_310_1764278119`) | texto |  |  |  |
| QUANTIDADE - PROCESSOS (`UF_CRM_310_1764278138`) | texto |  |  |  |
| RÉU - PROCESSO 01 (`UF_CRM_310_1764278157`) | texto |  |  |  |
| RÉU - PROCESSO 02 (`UF_CRM_310_1764278163`) | texto |  |  |  |
| RÉU - PROCESSO 03 (`UF_CRM_310_1764278170`) | texto |  |  |  |
| STATUS - PROCESSO 01 (`UF_CRM_310_1764278185`) | texto |  |  |  |
| STATUS - PROCESSO 02 (`UF_CRM_310_1764278196`) | texto |  |  |  |
| STATUS - PROCESSO 03 (`UF_CRM_310_1764278202`) | texto |  |  |  |
| STATUS DA AUTOMATIZAÇÃO - N8N (`UF_CRM_310_1764278215`) | texto |  |  |  |
| TRIBUNAL - PROCESSO 02 (`UF_CRM_310_1764278250`) | texto |  |  |  |
| TRIBUNAL - PROCESSO 01 (`UF_CRM_310_1764278280`) | texto |  |  |  |
| TRIBUNAL - PROCESSO 03 (`UF_CRM_310_1764278306`) | texto |  |  |  |
| VALOR CAUSA - PROCESSO 01 (`UF_CRM_310_1764278333`) | dinheiro |  |  |  |
| VALOR CAUSA - PROCESSO 02 (`UF_CRM_310_1764278361`) | dinheiro |  |  |  |
| VALOR CAUSA - PROCESSO 03 (`UF_CRM_310_1764278379`) | texto |  |  |  |
| EMPRESA - FORNECEDOR (`UF_CRM_310_1764278702`) | vínculo CRM |  |  | COMPANY |

### Validação | Transporte (1810) — 0 campos

_Sem campos personalizados._

## 6. Triagem / Estoque


### Recebimento | Estoque (2178) — 72 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| DATA/HORA / RECEBIMENTO (`UF_CRM_470_1764689660`) | data e hora |  |  |  |
| TIPO / RECEBIMENTO (`UF_CRM_470_1764690849`) | lista |  | sim | COMPRA / FORNECEDOR · TROCA / FORNECEDOR · DEVOLUÇÃO / CLIENTE · AMOSTRA / FORNECEDOR · MATERIAL / TERCEIROS / CLIENTE |
| FORNECEDOR (`UF_CRM_470_1764691105`) | vínculo CRM |  |  | COMPANY |
| NOTA FISCAL / FORNECEDOR (`UF_CRM_470_1764694818`) | arquivo |  |  |  |
| QTD. VOLUMES (`UF_CRM_470_1764695930`) | número decimal |  |  |  |
| TIPO / EMBALAGEM (`UF_CRM_470_1764696032`) | lista |  |  | CAIXA · PALLET · PACOTE · ENVELOPE · SACO · SACOLA |
| CONFERENTE (`UF_CRM_470_1764696104`) | colaborador |  |  |  |
| MOTORISTA / TRANSPORTADORA (`UF_CRM_470_1764696141`) | texto |  |  |  |
| TRANSPORTADORA (`UF_CRM_470_1764696185`) | vínculo CRM |  |  | COMPANY |
| DIVERGÊNCIAS / OBSERVAÇÕES: (`UF_CRM_470_1764696280`) | texto |  | sim |  |
| REMESSA / TRANSPORTE (`UF_CRM_470_1764847624`) | vínculo CRM |  |  | DYNAMIC_1230, DYNAMIC_1690 |
| FOTO ÍTEM / RECEBIDO ESTOQUE (`UF_CRM_470_1764848488`) | arquivo |  | sim |  |
| BOX ENTRADA - ESTOQUE / TRIAGEM (`UF_CRM_470_1764848897`) | lista |  | sim | BOX - 01 · BOX - 02 · BOX - 03 · BOX - 04 · BOX - 05 · BOX - 06 |
| FOTO REMESSA -  ESTOQUE / TRIAGEM (`UF_CRM_470_1764848987`) | arquivo |  | sim |  |
| ORDEM / COMPRA (`UF_CRM_470_1764849656`) | vínculo CRM |  | sim | DYNAMIC_2216 |
| MOTIVO / DIVERGÊNCIA PEDIDO (`UF_CRM_470_1764850753`) | lista |  | sim | MODELO / ERRADO · COR / ERRADA |
| FOTO ÍTEM / FORNECEDOR (`UF_CRM_470_1764850893`) | arquivo |  |  |  |
| ORDEM SERVIÇO (`UF_CRM_470_1764852462`) | arquivo |  | sim |  |
| QDE. ÍTENS / PEDIDO (`UF_CRM_470_1764852687`) | número inteiro |  |  |  |
| QDE. ÍTENS / COMPRO (`UF_CRM_470_1764852741`) | número inteiro |  |  |  |
| QDE. ÍTENS / NECESSÁRIOS / GRAVAÇÃO (`UF_CRM_470_1764852777`) | número inteiro |  |  |  |
| COR / VARIAÇÕES (`UF_CRM_470_1764856214`) | texto |  |  |  |
| COR / NUANCE (`UF_CRM_470_1764856245`) | texto |  |  |  |
| RESPONSÁVEL / TRIAGEM (`UF_CRM_470_1764857990`) | colaborador |  | sim |  |
| RESPONSÁVEL / MOVIMENTAÇÃO - ESTOQUE (`UF_CRM_470_1764858018`) | colaborador |  | sim |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_470_1764858535`) | data e hora |  |  |  |
| DATA ENTREGA / NEGÓCIO (`UF_CRM_470_1764858584`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_470_1764858679`) | data e hora |  |  |  |
| MATERIAL / EVENTO (`UF_CRM_470_1764858715`) | lista |  |  | SIM · NÃO |
| TRIAGEM (`UF_CRM_470_1764932010`) | lista |  |  | SEM / TRIAGEM · TRIAGEM / URGENTE · TRIAGEM / DIÁRIO · TRIAGEM / AGENDADA |
| AGENDA / TRIAGEM (`UF_CRM_470_1764932292`) | data e hora |  |  |  |
| CONSERTO / INTERNO (`UF_CRM_470_1764932818`) | lista |  | sim | COSTURA · PINTURA · COLAGEM · POLIMENTO · SUBSTITUIÇÃO PEÇAS |
| FOTOS ÍTEM / REPROVAÇÃO 01 (`UF_CRM_470_1764933056`) | arquivo |  | sim |  |
| FOTOS ÍTEM / REPROVAÇÃO 02 (`UF_CRM_470_1764933078`) | arquivo |  | sim |  |
| FOTOS ÍTEM / REPROVAÇÃO 03 (`UF_CRM_470_1764933089`) | arquivo |  | sim |  |
| FOTOS ÍTEM / REPROVAÇÃO 04 (`UF_CRM_470_1764933107`) | arquivo |  | sim |  |
| MOTIVO / REPROVAÇÃO 01 (`UF_CRM_470_1764933148`) | lista |  |  | MANCHA / SUJEIRA · AMASSADO · ARRANHADO · RACHADURAS · RASGADO / PERFURADO · MODELO / DIFERENTE / PEDIDO · COR / DIFERENTE / PEDIDO · ZÍPER C/ DEFEITO · EMBALAGEM C/ DEFEITO |
| MOTIVO / REPROVAÇÃO 02 (`UF_CRM_470_1764933225`) | lista |  |  | MANCHA / SUJEIRA · AMASSADO · ARRANHADO · RACHADURAS · RASGADO / PERFURADO · MODELO / DIFERENTE / PEDIDO · COR / DIFERENTE / PEDIDO · ZÍPER C/ DEFEITO · EMBALAGEM C/ DEFEITO |
| MOTIVO / REPROVAÇÃO 03 (`UF_CRM_470_1764933250`) | lista |  |  | MANCHA / SUJEIRA · AMASSADO · ARRANHADO · RACHADURAS · RASGADO / PERFURADO · MODELO / DIFERENTE / PEDIDO · COR / DIFERENTE / PEDIDO · ZÍPER C/ DEFEITO · EMBALAGEM C/ DEFEITO |
| MOTIVO / REPROVAÇÃO 04 (`UF_CRM_470_1764933276`) | lista |  |  | MANCHA / SUJEIRA · AMASSADO · ARRANHADO · RACHADURAS · RASGADO / PERFURADO · MODELO / DIFERENTE / PEDIDO · COR / DIFERENTE / PEDIDO · ZÍPER C/ DEFEITO · EMBALAGEM C/ DEFEITO |
| QDE. ÍTENS / APROVADOS (`UF_CRM_470_1764933347`) | número inteiro |  |  |  |
| QDE. ÍTENS / COMPLETAR / GRAVAÇÃO (`UF_CRM_470_1764933366`) | número inteiro |  |  |  |
| QDE. ÍTENS / REPROVAÇÃO 01 (`UF_CRM_470_1764933541`) | número inteiro |  |  |  |
| QDE. ÍTENS / REPROVAÇÃO 02 (`UF_CRM_470_1764933556`) | número inteiro |  |  |  |
| QDE. ÍTENS / REPROVAÇÃO 03 (`UF_CRM_470_1764933568`) | texto |  |  |  |
| QDE. ÍTENS / REPROVAÇÃO 04 (`UF_CRM_470_1764933575`) | texto |  |  |  |
| RESPONSÁVEL / CONSERTO 01 (`UF_CRM_470_1764933704`) | colaborador |  |  |  |
| TESTE FUNCIONAL (`UF_CRM_470_1764933752`) | lista |  | sim | TESTAR - LIGA/DESLIGA / CARGA ELÉTRICA · TESTAR - ZÍPER |
| AGENDA / CONSERTO INTERNO 01 (`UF_CRM_470_1766747727`) | data e hora |  |  |  |
| RESPONSÁVEL / CONSERTO 02 (`UF_CRM_470_1766748234`) | colaborador |  |  |  |
| QDE. ÍTENS / CONSERTO 02 (`UF_CRM_470_1766749652`) | número inteiro |  |  |  |
| AGENDA / CONSERTO INTERNO 02 (`UF_CRM_470_1766749715`) | data e hora |  |  |  |
| QDE. VOLUMES / CONSERTO 01 (`UF_CRM_470_1766750009`) | texto |  |  |  |
| QDE. VOLUMES / CONSERTO 02 (`UF_CRM_470_1766750041`) | texto |  |  |  |
| QDE. VOLUMES / ARMAZENAGEM (`UF_CRM_470_1766750970`) | texto |  |  |  |
| QDE. ÍTENS / ARMAZENAGEM (`UF_CRM_470_1766751064`) | texto |  |  |  |
| QDE. ÍTENS / TROCA (`UF_CRM_470_1766751183`) | texto |  |  |  |
| QDE. VOLUMES / TROCA (`UF_CRM_470_1766751213`) | texto |  |  |  |
| GRUPO / PRODUTO (`UF_CRM_470_1766773137`) | lista |  |  | PRONTA ENTREGA / LISO · FABRICADO / LISO · FABRICADO / PERSONALIZADO · ESTOQUE / LISO · SUPRIMENTO |
| RESPONSÁVEL / RECEBIMENTO (`UF_CRM_470_1766773306`) | colaborador |  |  |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_470_1766838120`) | lista |  |  | ORIGINAL · DESMEMBRADO |
| QDE. ÍTENS / CONSERTO (`UF_CRM_470_1766924547`) | texto |  |  |  |
| QDE. ÍTENS / REPROVADOS (`UF_CRM_470_1766924611`) | texto |  |  |  |
| TROCA OU DEVOLUÇÃO? (`UF_CRM_470_1770989409159`) | lista |  |  | TROCA · DEVOLUÇÃO · SEM TROCA/DEVOLUÇÃO |
| QTD ITENS / DEVOLUÇÃO (`UF_CRM_470_1770992670`) | número inteiro |  |  |  |
| STATUS DE RECUPERAÇÃO / REPROVAÇÃO 01 (`UF_CRM_470_1776190066`) | lista |  |  | DEFEITO (TROCA/DEVOLUÇÃO) · CONSERTO (REPARO MANUAL) |
| STATUS DE RECUPERAÇÃO / REPROVAÇÃO 02 (`UF_CRM_470_1776190101`) | lista |  |  | DEFEITO (TROCA/DEVOLUÇÃO) · CONSERTO (REPARO MANUAL) |
| STATUS DE RECUPERAÇÃO / REPROVAÇÃO 03 (`UF_CRM_470_1776190125`) | lista |  |  | DEFEITO (TROCA/DEVOLUÇÃO) · CONSERTO (REPARO MANUAL) |
| STATUS DE RECUPERAÇÃO / REPROVAÇÃO 04 (`UF_CRM_470_1776190169`) | lista |  |  | DEFEITO (TROCA/DEVOLUÇÃO) · CONSERTO (REPARO MANUAL) |
| TIPO / CONSERTO (`UF_CRM_470_1776513359`) | lista |  |  | MANCHA / SUJEIRA · AMASSADO · ARRANHADO · RACHADURAS · RASGADO / PERFURADO · MODELO / DIFERENTE / PEDIDO · COR / DIFERENTE / PEDIDO · ZÍPER C/ DEFEITO · EMBALAGEM C/ DEFEITO |
| FOTOS / ITEM DEFEITOS (`UF_CRM_470_1776513494`) | arquivo |  | sim |  |
| Informações da sua empresa (`UF_CRM_MYCOMPANY_ID`) | vínculo CRM |  |  | LEAD |

### Armazenagem | Estoque (2186) — 31 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| PORTA PALLET / PP (`UF_CRM_474_1764701719`) | lista |  | sim | PP-01 · PP-02 · PP-03 |
| ANDAR / NÍVEL (`UF_CRM_474_1764701862`) | lista |  | sim | 1º - ANDAR (BAIXO) · 2º - ANDAR · 3º - ANDAR · 4º - ANDAR (ALTO) |
| SEÇÃO (`UF_CRM_474_1764702223`) | lista |  | sim | S-01 · S-02 · S-03 · S-04 · S-05 · S-06 · S-07 · S-08 · S-09 · S-10 |
| DATA/HORA / ARMAZENAMENTO (`UF_CRM_474_1764702645`) | data e hora |  |  |  |
| FOTO / ARMAZENAMENTO (`UF_CRM_474_1764702712`) | arquivo |  | sim |  |
| QDE. VOLUMES (`UF_CRM_474_1764702896`) | número inteiro |  |  |  |
| RESPONSÁVEL / ARMAZENAMENTO (`UF_CRM_474_1764703169`) | colaborador |  |  |  |
| FOTO ÍTEM / RECEBIDO ESTOQUE (`UF_CRM_474_1764868264`) | arquivo |  | sim |  |
| SOLICITANTE / MATERIAL (`UF_CRM_474_1764869041`) | colaborador |  |  |  |
| RESPONSÁVEL / MOVIMENTAÇÃO (`UF_CRM_474_1764869087`) | colaborador |  |  |  |
| QDE. ÍTENS / ARMAZENADOS (`UF_CRM_474_1764869954`) | número inteiro |  |  |  |
| PRAZO / ENTREGA (`UF_CRM_474_1764876222`) | lista |  |  | URGENTE · DIÁRIO · PROGRAMADO |
| SETOR / ENTREGA (`UF_CRM_474_1764876294`) | lista |  |  | MANUSEIO · SILK TÊXTIL · EXPEDIÇÃO / SAÍDA · LASER · TAMPOGRAFIA |
| AGENDAMENTO / ENTREGA (`UF_CRM_474_1764876654`) | data e hora |  |  |  |
| STUDIO / GRAVAÇÃO / ENTREGA (`UF_CRM_474_1764876936`) | lista |  |  | STÚDIO - ST01 · STÚDIO - ST02 · STÚDIO - ST03 |
| RESPONSÁVEL / RECEBIMENTO (`UF_CRM_474_1764877120`) | colaborador |  |  |  |
| FOTO / ENTREGA / ÍTEM (`UF_CRM_474_1764877190`) | arquivo |  | sim |  |
| TAMANHO / VOLUMES (`UF_CRM_474_1764944581`) | lista |  | sim | VOLUME / PEQUENO · VOLUME / MÉDIO · VOLUME / GRANDE |
| PESO / VOLUMES (`UF_CRM_474_1764944648`) | lista |  |  | PESO / LEVE · PESO /  MÉDIO · PESO / PESADO |
| FRAGILIDADE / VOLUMES (`UF_CRM_474_1764944838`) | lista |  |  | NORMAL · FRÁGIL · MUITO / FRÁGIL / RISCO DE QUEBRAR |
| SOLICITAÇÃO / MOVIMENTAÇÃO (`UF_CRM_474_1764946265`) | lista |  |  | MOVIMENTAÇÃO / NORMAL · MOVIMENTAÇÃO / AGENDADA · MOVIMENTAÇÃO / URGENTE! |
| DATA/HORA / ENTREGA / STUDIO (`UF_CRM_474_1766753706`) | data e hora |  |  |  |
| ORDEM / COMPRA (`UF_CRM_474_1771004014`) | vínculo CRM |  |  | DYNAMIC_2216 |
| FORNECEDOR (`UF_CRM_474_1771004279`) | vínculo CRM |  |  | COMPANY |
| MATERIAL / EVENTO (`UF_CRM_474_1771004572866`) | lista |  |  | SIM · NÃO |
| DATA ENTREGA / NEGÓCIO (`UF_CRM_474_1771004715568`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_474_1771004745785`) | data e hora |  |  |  |
| QDE. ÍTENS / PEDIDO (`UF_CRM_474_1771004811672`) | número decimal |  |  |  |
| QDE. ÍTENS / COMPRO (`UF_CRM_474_1771004831776`) | número decimal |  |  |  |
| QDE. ÍTENS / APROVADOS (`UF_CRM_474_1771004857088`) | número decimal |  |  |  |
| Informações da sua empresa (`UF_CRM_MYCOMPANY_ID`) | vínculo CRM |  |  | LEAD |

### Inventário | Estoque (2194) — 0 campos

_Sem campos personalizados._

### Compras | Estoque/Triagem (1404) — 0 campos

_Sem campos personalizados._

### Estoque | Entrada (1478) — 21 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| RESPONSÁVEL / RECEBIMENTO / ESTOQUE (`UF_CRM_182_1760530171`) | colaborador |  |  |  |
| QUANTIDADE / VOLUMES / RECEBIDOS (`UF_CRM_182_1760530265080`) | texto |  |  |  |
| FOTO / MATERIAL / ENTREGUE / ESTOQUE (`UF_CRM_182_1760530299352`) | arquivo |  |  |  |
| DATA/HORA / RECEBIMENTO / ESTOQUE (`UF_CRM_182_1760530393880`) | data e hora |  |  |  |
| TIPO / MERCADORIA (`UF_CRM_182_1760530664730`) | lista |  |  | REVENDA - LISO · REVENDA - PERSONALIZADO · ESTOQUE - LISO · SUPRIMENTO |
| TRIAGEM (`UF_CRM_182_1760530905905`) | lista |  |  | SIM · NÃO |
| RESPONSÁVEL / TRIAGEM (`UF_CRM_182_1760531603`) | colaborador |  |  |  |
| RESPONSÁVEL / RECEBIMENTO / ESTOQUE (`UF_CRM_182_1760531711`) | colaborador |  |  |  |
| FOTO / PRODUTO (`UF_CRM_182_1760533757724`) | arquivo |  |  |  |
| QUANTIDADE / ÍTENS / COMPROS (`UF_CRM_182_1760536912217`) | texto |  |  |  |
| FORNECEDOR (`UF_CRM_182_1760537000`) | vínculo CRM |  |  | COMPANY |
| Nº PEDIDO (`UF_CRM_182_1760537147841`) | texto |  |  |  |
| Nº NOTA / FISCAL (`UF_CRM_182_1760537173111`) | texto |  |  |  |
| NOTA / FISCAL / MERCADORIA (`UF_CRM_182_1760537422103`) | arquivo |  |  |  |
| DATA/HORA / INÍCIO / TRIAGEM (`UF_CRM_182_1760537573071`) | data e hora |  |  |  |
| QUANTIDADE / ÍTENS / PEDIDO (`UF_CRM_182_1760539587722`) | texto |  |  |  |
| ETIQUETA / ARMAZENAMENTO (`UF_CRM_182_1761482432180`) | arquivo |  |  |  |
| ORIGEM DA MERCADORIA (`UF_CRM_182_1764251094`) | vínculo CRM |  |  | COMPANY |
| BOX / ENTRADA / ESTOQUE/TRIAGEM (`UF_CRM_182_1764342035`) | lista |  | sim | BOX - 01 · BOX - 02 · BOX - 03 · BOX - 04 · BOX - 05 · BOX - 06 |
| GESTÃO / COMPRAS (`UF_CRM_182_1764348113`) | vínculo CRM |  | sim | DYNAMIC_1186 |
| CARD DESMEMBRADO? (`UF_CRM_182_1764349371`) | lista |  |  | Sim · Não |

### Triagem (1482) — 5 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| DATA/HORA / INÍCIO / TRIAGEM (`UF_CRM_184_1760539046298`) | data e hora |  |  |  |
| DATA/HORA / FIM / TRIAGEM (`UF_CRM_184_1760539097033`) | data e hora |  |  |  |
| FOTO / PRODUTO / RECEBIDO / ESTOQUE (`UF_CRM_184_1760539195481`) | arquivo |  |  |  |
| QUANTIDADE / ÍTENS / COMPROS (`UF_CRM_184_1760539279361`) | texto |  |  |  |
| QUANTIDADE / ÍTENS / PEDIDO (`UF_CRM_184_1760539559291`) | texto |  |  |  |

### Estoque | Saída (1486) — 0 campos

_Sem campos personalizados._

### Trocas | Devoluções (1494) — 0 campos

_Sem campos personalizados._

### REQ | Materiais | Estoque/Triagem (1686) — 8 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| LOCAL / SILK / TÊXTIL (`UF_CRM_274_1759600732170`) | lista |  |  | STUDIO - ST01 · STUDIO - ST02 · STUDIO - ST03 · STUDIO - ST04 · STUDIO - ST05 |
| PRODUTO (`UF_CRM_274_1759600925`) | vínculo CRM |  |  | LEAD |
| PRODUTO (`UF_CRM_274_1759600982266`) | texto |  |  |  |
| QUANTIDADE (`UF_CRM_274_1759601008202`) | texto |  |  |  |
| COR (`UF_CRM_274_1759601016609`) | texto |  |  |  |
| QUANTIDADE VOLUMES (`UF_CRM_274_1759601076985`) | texto |  |  |  |
| ESTOQUE (`UF_CRM_274_1759601124330`) | texto |  |  |  |
| SEÇÃO (`UF_CRM_274_1759601162586`) | texto |  |  |  |

### Ficha | Técnica | Triagem (2046) — 0 campos

_Sem campos personalizados._

## 7. Gravação / Produção


### Fiber | Laser (1284) — 63 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| #AUTOMAÇÃO / FOTO PILOTO ENVIADA (`UF_CRM_90_1769187664`) | sim/não |  |  |  |
| LOCAL / GRAVAÇÃO (`UF_CRM_90_1773325044689`) | lista |  |  | FRENTE · VERSO |
| GESTÃO / TEMPO / PRODUÇÃO  (`UF_CRM_90_1773325206119`) | data |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_90_1773325750418`) | arquivo |  |  |  |
| PREVISÃO / INÍCIO (`UF_CRM_90_1773325781187`) | data |  |  |  |
| ENTREGA MATERIAL / STÚDIO  (`UF_CRM_90_1773325887770`) | data |  |  |  |
| ENTREGA MATERIAL / STÚDIO  (`UF_CRM_90_1773325938625`) | arquivo |  |  |  |
| PREVISÃO / INÍCIO  (`UF_CRM_90_1773325964250`) | data |  |  |  |
| PREVISÃO / FIM (`UF_CRM_90_1773325987714`) | data |  |  |  |
| DATA/HORA / FINALIZAÇÃO PEDIDO (`UF_CRM_90_1773326031777`) | data |  |  |  |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_90_1773326594700`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| NUANCE / COR / ÍTEM (`UF_CRM_90_1773326638965`) | lista |  |  | LEITOSO |
| GRUPO / COR / ÍTEM (`UF_CRM_90_1773334672570`) | lista |  |  | C20 - AMARELO · C10 - AZUL · C30 - VERMELHO |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_90_1773334957207`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| NUANCE / COR / ÍTEM (`UF_CRM_90_1773335047918`) | lista |  |  | LEITOSO |
| CÓDIGO / PANTONE (`UF_CRM_90_1773335424172`) | lista |  |  |  |
| ENTREGA MATERIAL / STÚDIO  (`UF_CRM_90_1773336722339`) | data |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_90_1773336772833`) | data |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_90_1773336798569`) | arquivo |  |  |  |
| ENTREGA MATERIAL / STÚDIO  (`UF_CRM_90_1773336862985`) | data |  |  |  |
| ENTREGA MATERIAL / STÚDIO  (`UF_CRM_90_1773336888449`) | arquivo |  |  |  |
| PREVISÃO / INÍCIO  (`UF_CRM_90_1773336912976`) | data |  |  |  |
| PREVISÃO / FIM (`UF_CRM_90_1773336935927`) | data |  |  |  |
| DATA/HORA / FINALIZAÇÃO PEDIDO (`UF_CRM_90_1773336968687`) | data |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_90_1773342022856`) | data |  |  |  |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_96_1768660239`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD STUDIOSILK (`UF_CRM_96_1768660262`) | texto |  |  |  |
| #AUTOMAÇÃO / MATERIAL AGENDADO (`UF_CRM_96_1768660142`) | sim/não |  |  |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_96_1768756172`) | texto |  |  |  |
| AGENDAMENTO / STUDIO (`UF_CRM_96_1759506795078`) | data e hora |  |  |  |
| APROVAÇÃO / PEÇA PILOTO (`UF_CRM_96_1768672955`) | arquivo |  | sim |  |
| ARQUIVO / EZECAD / EZD (`UF_CRM_96_1766404187`) | arquivo |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_96_1766404213`) | lista |  |  | SIM |
| ARTES / MOCKUP / APROVADO (`UF_CRM_96_1766414698`) | arquivo |  |  |  |
| ATENÇÃO! (`UF_CRM_96_1766414186`) | lista |  |  |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_96_1766414264`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_96_1766404605`) | data e hora |  |  |  |
| DATA/HORA / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602905843`) | data e hora |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_96_1766404582`) | data e hora |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1766434237`) | arquivo |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1759602106683`) | data e hora |  |  |  |
| FOTO / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602881964`) | arquivo |  |  |  |
| GRAVAÇÃO / CORES (`UF_CRM_96_1766414334`) | lista |  |  | LASER  CLARO · LASER - ESCURO |
| LAYOUT / ARQUIVO / EZD (`UF_CRM_96_1766414513`) | arquivo |  |  |  |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_96_1766414595`) | arquivo |  |  |  |
| LOCAL / GRAVAÇÃO (`UF_CRM_96_1759604093204`) | lista |  |  | FRENTE · VERSO |
| MATERIAL / EVENTO (`UF_CRM_96_1766414771`) | lista |  |  | SIM |
| NEGÓCIO (`UF_CRM_96_1766414806`) | vínculo CRM |  |  | DEAL |
| OBSERVAÇÕES / FECHAMENTO (`UF_CRM_96_1766414893`) | texto |  |  |  |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_96_1759604334236`) | texto |  |  |  |
| ORDEM / COMPRA (`UF_CRM_96_1766404540`) | vínculo CRM |  |  | DYNAMIC_2216 |
| PREVISÃO / FIM (`UF_CRM_96_1759603156987`) | data e hora |  |  |  |
| PREVISÃO / INÍCIO (`UF_CRM_96_1759603118275`) | data e hora |  |  |  |
| QUANTIDADE DE PERCAS (`UF_CRM_96_1759602694258`) | número decimal |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_96_1766414936`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_96_1766414923`) | texto |  |  |  |
| REGISTRO DE PERCAS (`UF_CRM_96_1759602583803`) | arquivo |  | sim |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_96_1766414967`) | vínculo CRM |  |  | DYNAMIC_2216 |
| RESPONSÁVEL / GRAVAÇÃO (`UF_CRM_96_1759505723`) | colaborador |  |  |  |
| STUDIO / FIBER / LASER (`UF_CRM_96_1759505642085`) | lista |  |  | FB-01 · FB-02 · FB-03 · FB-04 |
| TAMANHO / GRAVAÇÃO (`UF_CRM_96_1759604112876`) | texto |  |  |  |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_96_1766415037`) | lista |  |  | FIBER / LASER |
| VENDEDOR (`UF_CRM_96_1766415164`) | colaborador |  |  |  |

### Laser | CO2 (1288) — 47 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| #AUTOMAÇÃO / FOTO PILOTO ENVIADA (`UF_CRM_92_1769188382`) | sim/não |  |  |  |
| UF_CRM_92_AUDIT_ORDER_ID (`UF_CRM_92_AUDIT_ORDER_ID`) | texto |  |  |  |
| UF_CRM_92_AUDIT_SPA_ID (`UF_CRM_92_AUDIT_SPA_ID`) | texto |  |  |  |
| UF_CRM_92_AUDIT_VALOR (`UF_CRM_92_AUDIT_VALOR`) | texto |  |  |  |
| UF_CRM_92_AUDIT_POD (`UF_CRM_92_AUDIT_POD`) | texto |  |  |  |
| UF_CRM_92_AUDIT_DATA (`UF_CRM_92_AUDIT_DATA`) | texto |  |  |  |
| GRUPO / COR / ÍTEM  (`UF_CRM_92_1773343186072`) | lista |  |  | C20 - AMARELO · C10 - AZUL · C30 - VERMELHO |
| VARIAÇÃO / COR / ÍTEM  (`UF_CRM_92_1773343279376`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| NUANCE / COR / ÍTEM (`UF_CRM_92_1773343316479`) | lista |  |  | LEITOSO |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_96_1768660239`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD STUDIOSILK (`UF_CRM_96_1768660262`) | texto |  |  |  |
| #AUTOMAÇÃO / MATERIAL AGENDADO (`UF_CRM_96_1768660142`) | sim/não |  |  |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_96_1768756172`) | texto |  |  |  |
| AGENDAMENTO / STUDIO (`UF_CRM_96_1759506795078`) | data e hora |  |  |  |
| APROVAÇÃO / PEÇA PILOTO (`UF_CRM_96_1768672955`) | arquivo |  | sim |  |
| ARQUIVO / EZECAD / EZD (`UF_CRM_96_1766404187`) | arquivo |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_96_1766404213`) | lista |  |  | SIM |
| ARTES / MOCKUP / APROVADO (`UF_CRM_96_1766414698`) | arquivo |  |  |  |
| ATENÇÃO! (`UF_CRM_96_1766414186`) | lista |  |  |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_96_1766414264`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_96_1766404605`) | data e hora |  |  |  |
| DATA/HORA / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602905843`) | data e hora |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_96_1766404582`) | data e hora |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1766434237`) | arquivo |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1759602106683`) | data e hora |  |  |  |
| FOTO / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602881964`) | arquivo |  |  |  |
| GRAVAÇÃO / CORES (`UF_CRM_96_1766414334`) | lista |  |  | LASER  CLARO · LASER - ESCURO |
| LAYOUT / ARQUIVO / EZD (`UF_CRM_96_1766414513`) | arquivo |  |  |  |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_96_1766414595`) | arquivo |  |  |  |
| LOCAL / GRAVAÇÃO (`UF_CRM_96_1759604093204`) | lista |  |  | FRENTE · VERSO |
| MATERIAL / EVENTO (`UF_CRM_96_1766414771`) | lista |  |  | SIM |
| NEGÓCIO (`UF_CRM_96_1766414806`) | vínculo CRM |  |  | DEAL |
| OBSERVAÇÕES / FECHAMENTO (`UF_CRM_96_1766414893`) | texto |  |  |  |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_96_1759604334236`) | texto |  |  |  |
| ORDEM / COMPRA (`UF_CRM_96_1766404540`) | vínculo CRM |  |  | DYNAMIC_2216 |
| PREVISÃO / FIM (`UF_CRM_96_1759603156987`) | data e hora |  |  |  |
| PREVISÃO / INÍCIO (`UF_CRM_96_1759603118275`) | data e hora |  |  |  |
| QUANTIDADE DE PERCAS (`UF_CRM_96_1759602694258`) | número decimal |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_96_1766414936`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_96_1766414923`) | texto |  |  |  |
| REGISTRO DE PERCAS (`UF_CRM_96_1759602583803`) | arquivo |  | sim |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_96_1766414967`) | vínculo CRM |  |  | DYNAMIC_2216 |
| RESPONSÁVEL / GRAVAÇÃO (`UF_CRM_96_1759505723`) | colaborador |  |  |  |
| STUDIO / LASER / CO2 (`UF_CRM_96_1759505642085`) | lista |  |  | LC-01 · LC-02 |
| TAMANHO / GRAVAÇÃO (`UF_CRM_96_1759604112876`) | texto |  |  |  |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_96_1766415037`) | lista |  |  | LASER / CO2 |
| VENDEDOR (`UF_CRM_96_1766415164`) | colaborador |  |  |  |

### Laser | UV (1292) — 42 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| #AUTOMAÇÃO / FOTO PILOTO ENVIADA (`UF_CRM_94_1769188776`) | sim/não |  |  |  |
| GRUPO / COR / ÍTEM  (`UF_CRM_94_1773344674230`) | lista |  |  | C20 - AMARELO · C10 - AZUL · C30 - VERMELHO |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_94_1773344776125`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| NUANCE / COR / ÍTEM  (`UF_CRM_94_1773344845323`) | lista |  |  | LEITOSO |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_96_1768660239`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD STUDIOSILK (`UF_CRM_96_1768660262`) | texto |  |  |  |
| #AUTOMAÇÃO / MATERIAL AGENDADO (`UF_CRM_96_1768660142`) | sim/não |  |  |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_96_1768756172`) | texto |  |  |  |
| AGENDAMENTO / STUDIO (`UF_CRM_96_1759506795078`) | data e hora |  |  |  |
| APROVAÇÃO / PEÇA PILOTO (`UF_CRM_96_1768672955`) | arquivo |  | sim |  |
| ARQUIVO / EZECAD / EZD (`UF_CRM_96_1766404187`) | arquivo |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_96_1766404213`) | lista |  |  | SIM |
| ARTES / MOCKUP / APROVADO (`UF_CRM_96_1766414698`) | arquivo |  |  |  |
| ATENÇÃO! (`UF_CRM_96_1766414186`) | lista |  |  |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_96_1766414264`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_96_1766404605`) | data e hora |  |  |  |
| DATA/HORA / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602905843`) | data e hora |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_96_1766404582`) | data e hora |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1766434237`) | arquivo |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1759602106683`) | data e hora |  |  |  |
| FOTO / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602881964`) | arquivo |  |  |  |
| GRAVAÇÃO / CORES (`UF_CRM_96_1766414334`) | lista |  |  | LASER  CLARO · LASER - ESCURO |
| LAYOUT / ARQUIVO / EZD (`UF_CRM_96_1766414513`) | arquivo |  |  |  |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_96_1766414595`) | arquivo |  |  |  |
| LOCAL / GRAVAÇÃO (`UF_CRM_96_1759604093204`) | lista |  |  | FRENTE · VERSO |
| MATERIAL / EVENTO (`UF_CRM_96_1766414771`) | lista |  |  | SIM |
| NEGÓCIO (`UF_CRM_96_1766414806`) | vínculo CRM |  |  | DEAL |
| OBSERVAÇÕES / FECHAMENTO (`UF_CRM_96_1766414893`) | texto |  |  |  |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_96_1759604334236`) | texto |  |  |  |
| ORDEM / COMPRA (`UF_CRM_96_1766404540`) | vínculo CRM |  |  | DYNAMIC_2216 |
| PREVISÃO / FIM (`UF_CRM_96_1759603156987`) | data e hora |  |  |  |
| PREVISÃO / INÍCIO (`UF_CRM_96_1759603118275`) | data e hora |  |  |  |
| QUANTIDADE DE PERCAS (`UF_CRM_96_1759602694258`) | número decimal |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_96_1766414936`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_96_1766414923`) | texto |  |  |  |
| REGISTRO DE PERCAS (`UF_CRM_96_1759602583803`) | arquivo |  | sim |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_96_1766414967`) | vínculo CRM |  |  | DYNAMIC_2216 |
| RESPONSÁVEL / GRAVAÇÃO (`UF_CRM_96_1759505723`) | colaborador |  |  |  |
| STUDIO / LASER / UV (`UF_CRM_96_1759505642085`) | lista |  |  | LC-01 |
| TAMANHO / GRAVAÇÃO (`UF_CRM_96_1759604112876`) | texto |  |  |  |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_96_1766415037`) | lista |  |  | LASER / UV |
| VENDEDOR (`UF_CRM_96_1766415164`) | colaborador |  |  |  |

### Silk | Têxtil (1296) — 43 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| STUDIO / SILK / TÊXTIL (`UF_CRM_96_1759505642085`) | lista |  |  | ST / 01 · ST / 02 · ST / 03 · ST / 04 · ST / 05 · ST / 06 · ST / 07 · ST / 08 · ST / 09 |
| RESPONSÁVEL / GRAVAÇÃO (`UF_CRM_96_1759505723`) | colaborador |  |  |  |
| AGENDAMENTO / STUDIO (`UF_CRM_96_1759506795078`) | data e hora |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1759602106683`) | data e hora |  |  |  |
| REGISTRO DE PERCAS (`UF_CRM_96_1759602583803`) | arquivo |  | sim |  |
| QUANTIDADE DE PERCAS (`UF_CRM_96_1759602694258`) | número decimal |  |  |  |
| FOTO / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602881964`) | arquivo |  |  |  |
| DATA/HORA / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602905843`) | data e hora |  |  |  |
| PREVISÃO / INÍCIO (`UF_CRM_96_1759603118275`) | data e hora |  |  |  |
| PREVISÃO / FIM (`UF_CRM_96_1759603156987`) | data e hora |  |  |  |
| LOCAL / GRAVAÇÃO (`UF_CRM_96_1759604093204`) | lista |  |  | FRENTE · VERSO |
| TAMANHO / GRAVAÇÃO (`UF_CRM_96_1759604112876`) | texto |  |  |  |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_96_1759604334236`) | texto |  |  |  |
| ARQUIVO / FOTOLITO / SERIGRAFIA (`UF_CRM_96_1766404187`) | arquivo |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_96_1766404213`) | lista |  |  | SIM |
| ORDEM / COMPRA (`UF_CRM_96_1766404540`) | vínculo CRM |  |  | DYNAMIC_2216 |
| DATA/HORA / NEGÓCIO (`UF_CRM_96_1766404582`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_96_1766404605`) | data e hora |  |  |  |
| ATENÇÃO! (`UF_CRM_96_1766414186`) | lista |  |  |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_96_1766414264`) | data e hora |  |  |  |
| GRAVAÇÃO / CORES (`UF_CRM_96_1766414334`) | lista |  |  | 01 / COR · 02 / CORES · 03 / CORES · 04 / CORES · FULL COLOR / COLORIDO |
| GRUPO / COR / ÍTEM (`UF_CRM_96_1766414436`) | lista |  |  | C20 - AMARELO · C10 - AZUL · C30 - VERMELHO |
| LAYOUT / ARQUIVO / CDR (`UF_CRM_96_1766414513`) | arquivo |  |  |  |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_96_1766414595`) | arquivo |  |  |  |
| ARTES / MOCKUP / APROVADO (`UF_CRM_96_1766414698`) | arquivo |  |  |  |
| MATERIAL / EVENTO (`UF_CRM_96_1766414771`) | lista |  |  | SIM |
| NEGÓCIO (`UF_CRM_96_1766414806`) | vínculo CRM |  |  | DEAL |
| NUANCE / COR / ÍTEM (`UF_CRM_96_1766414834`) | lista |  |  | LEITOSO |
| OBSERVAÇÕES / FECHAMENTO (`UF_CRM_96_1766414893`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_96_1766414923`) | texto |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_96_1766414936`) | texto |  |  |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_96_1766414967`) | vínculo CRM |  |  | DYNAMIC_2054 |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_96_1766415037`) | lista |  |  | SERIGRAFIA / TÊXTIL |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_96_1766415075`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| VENDEDOR (`UF_CRM_96_1766415164`) | colaborador |  |  |  |
| CÓDIGO / PANTONE (`UF_CRM_96_1766418538`) | lista |  | sim |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1766434237`) | arquivo |  |  |  |
| #AUTOMAÇÃO / MATERIAL AGENDADO (`UF_CRM_96_1768660142`) | sim/não |  |  |  |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_96_1768660239`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD STUDIOSILK (`UF_CRM_96_1768660262`) | texto |  |  |  |
| APROVAÇÃO / PEÇA PILOTO (`UF_CRM_96_1768672955`) | arquivo |  | sim |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_96_1768756172`) | texto |  |  |  |
| #AUTOMAÇÃO / FOTO PILOTO ENVIADA (`UF_CRM_96_1769183147`) | sim/não |  |  |  |

### Silk | Vinílico/UV | Plano (1300) — 46 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| #AUTOMAÇÃO / FOTO PILOTO ENVIADA (`UF_CRM_98_1769188937`) | sim/não |  |  |  |
| CÓDIGO / PANTONE (`UF_CRM_98_1773347209730`) | lista |  |  |  |
| CÓDIGO / PANTONE (`UF_CRM_98_1773347389081`) | lista |  |  |  |
| CÓDIGO / PANTONE (`UF_CRM_98_1773348124739`) | lista |  |  |  |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_96_1768660239`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD STUDIOSILK (`UF_CRM_96_1768660262`) | texto |  |  |  |
| #AUTOMAÇÃO / MATERIAL AGENDADO (`UF_CRM_96_1768660142`) | sim/não |  |  |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_96_1768756172`) | texto |  |  |  |
| AGENDAMENTO / STUDIO (`UF_CRM_96_1759506795078`) | data e hora |  |  |  |
| APROVAÇÃO / PEÇA PILOTO (`UF_CRM_96_1768672955`) | arquivo |  | sim |  |
| ARQUIVO / FOTOLITO / SERIGRAFIA (`UF_CRM_96_1766404187`) | arquivo |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_96_1766404213`) | lista |  |  | SIM |
| ARTES / MOCKUP / APROVADO (`UF_CRM_96_1766414698`) | arquivo |  |  |  |
| ATENÇÃO! (`UF_CRM_96_1766414186`) | lista |  |  |  |
| CÓDIGO / PANTONE (`UF_CRM_96_1766418538`) | lista |  | sim |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_96_1766414264`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_96_1766404605`) | data e hora |  |  |  |
| DATA/HORA / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602905843`) | data e hora |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_96_1766404582`) | data e hora |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1766434237`) | arquivo |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1759602106683`) | data e hora |  |  |  |
| FOTO / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602881964`) | arquivo |  |  |  |
| GRAVAÇÃO / CORES (`UF_CRM_96_1766414334`) | lista |  |  | 01 / COR · 02 / CORES · 03 / CORES · 04 / CORES · FULL COLOR / COLORIDO |
| GRUPO / COR / ÍTEM (`UF_CRM_96_1766414436`) | lista |  |  | C20 - AMARELO · C10 - AZUL · C30 - VERMELHO |
| LAYOUT / ARQUIVO / CDR (`UF_CRM_96_1766414513`) | arquivo |  |  |  |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_96_1766414595`) | arquivo |  |  |  |
| LOCAL / GRAVAÇÃO (`UF_CRM_96_1759604093204`) | lista |  |  | FRENTE · VERSO |
| MATERIAL / EVENTO (`UF_CRM_96_1766414771`) | lista |  |  | SIM |
| NEGÓCIO (`UF_CRM_96_1766414806`) | vínculo CRM |  |  | DEAL |
| NUANCE / COR / ÍTEM (`UF_CRM_96_1766414834`) | lista |  |  | LEITOSO |
| OBSERVAÇÕES / FECHAMENTO (`UF_CRM_96_1766414893`) | texto |  |  |  |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_96_1759604334236`) | texto |  |  |  |
| ORDEM / COMPRA (`UF_CRM_96_1766404540`) | vínculo CRM |  |  | DYNAMIC_2216 |
| PREVISÃO / FIM (`UF_CRM_96_1759603156987`) | data e hora |  |  |  |
| PREVISÃO / INÍCIO (`UF_CRM_96_1759603118275`) | data e hora |  |  |  |
| QUANTIDADE DE PERCAS (`UF_CRM_96_1759602694258`) | número decimal |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_96_1766414936`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_96_1766414923`) | texto |  |  |  |
| REGISTRO DE PERCAS (`UF_CRM_96_1759602583803`) | arquivo |  | sim |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_96_1766414967`) | vínculo CRM |  |  | DYNAMIC_2216 |
| RESPONSÁVEL / GRAVAÇÃO (`UF_CRM_96_1759505723`) | colaborador |  |  |  |
| STUDIO / SILK / VINILICO UV / PLANO (`UF_CRM_96_1759505642085`) | lista |  |  | SVP-01 · SVP-02 · SVP-03 · SVP-04 · SVP-05 |
| TAMANHO / GRAVAÇÃO (`UF_CRM_96_1759604112876`) | texto |  |  |  |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_96_1766415037`) | lista |  |  | SILK / VINÍLICO/UV / PLANO |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_96_1766415075`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| VENDEDOR (`UF_CRM_96_1766415164`) | colaborador |  |  |  |

### Silk | Vinílico/UV | Rotativo (1304) — 43 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| #AUTOMAÇÃO / FOTO PILOTO ENVIADA (`UF_CRM_100_1769189456`) | sim/não |  |  |  |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_96_1768660239`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD STUDIOSILK (`UF_CRM_96_1768660262`) | texto |  |  |  |
| #AUTOMAÇÃO / MATERIAL AGENDADO (`UF_CRM_96_1768660142`) | sim/não |  |  |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_96_1768756172`) | texto |  |  |  |
| AGENDAMENTO / STUDIO (`UF_CRM_96_1759506795078`) | data e hora |  |  |  |
| APROVAÇÃO / PEÇA PILOTO (`UF_CRM_96_1768672955`) | arquivo |  | sim |  |
| ARQUIVO / FOTOLITO / SERIGRAFIA (`UF_CRM_96_1766404187`) | arquivo |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_96_1766404213`) | lista |  |  | SIM |
| ARTES / MOCKUP / APROVADO (`UF_CRM_96_1766414698`) | arquivo |  |  |  |
| ATENÇÃO! (`UF_CRM_96_1766414186`) | lista |  |  |  |
| CÓDIGO / PANTONE (`UF_CRM_96_1766418538`) | lista |  | sim |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_96_1766414264`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_96_1766404605`) | data e hora |  |  |  |
| DATA/HORA / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602905843`) | data e hora |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_96_1766404582`) | data e hora |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1766434237`) | arquivo |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1759602106683`) | data e hora |  |  |  |
| FOTO / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602881964`) | arquivo |  |  |  |
| GRAVAÇÃO / CORES (`UF_CRM_96_1766414334`) | lista |  |  | 01 / COR · 02 / CORES · 03 / CORES · 04 / CORES · FULL COLOR / COLORIDO |
| GRUPO / COR / ÍTEM (`UF_CRM_96_1766414436`) | lista |  |  | C20 - AMARELO · C10 - AZUL · C30 - VERMELHO |
| LAYOUT / ARQUIVO / CDR (`UF_CRM_96_1766414513`) | arquivo |  |  |  |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_96_1766414595`) | arquivo |  |  |  |
| LOCAL / GRAVAÇÃO (`UF_CRM_96_1759604093204`) | lista |  |  | FRENTE · VERSO |
| MATERIAL / EVENTO (`UF_CRM_96_1766414771`) | lista |  |  | SIM |
| NEGÓCIO (`UF_CRM_96_1766414806`) | vínculo CRM |  |  | DEAL |
| NUANCE / COR / ÍTEM (`UF_CRM_96_1766414834`) | lista |  |  | LEITOSO |
| OBSERVAÇÕES / FECHAMENTO (`UF_CRM_96_1766414893`) | texto |  |  |  |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_96_1759604334236`) | texto |  |  |  |
| ORDEM / COMPRA (`UF_CRM_96_1766404540`) | vínculo CRM |  |  | DYNAMIC_2216 |
| PREVISÃO / FIM (`UF_CRM_96_1759603156987`) | data e hora |  |  |  |
| PREVISÃO / INÍCIO (`UF_CRM_96_1759603118275`) | data e hora |  |  |  |
| QUANTIDADE DE PERCAS (`UF_CRM_96_1759602694258`) | número decimal |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_96_1766414936`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_96_1766414923`) | texto |  |  |  |
| REGISTRO DE PERCAS (`UF_CRM_96_1759602583803`) | arquivo |  | sim |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_96_1766414967`) | vínculo CRM |  |  | DYNAMIC_2216 |
| RESPONSÁVEL / GRAVAÇÃO (`UF_CRM_96_1759505723`) | colaborador |  |  |  |
| STUDIO / SILK / VINILICO UV / ROTATIVO (`UF_CRM_96_1759505642085`) | lista |  |  | SVR-01 · SVR-02 · SVR-03 · SVR-04 · SVR-05 |
| TAMANHO / GRAVAÇÃO (`UF_CRM_96_1759604112876`) | texto |  |  |  |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_96_1766415037`) | lista |  |  | SILK / VINÍLICO/UV / ROTATIVO |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_96_1766415075`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| VENDEDOR (`UF_CRM_96_1766415164`) | colaborador |  |  |  |

### Tampografia (1308) — 43 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| #AUTOMAÇÃO / FOTO PILOTO ENVIADA (`UF_CRM_102_1769189947`) | sim/não |  |  |  |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_96_1768660239`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD STUDIOSILK (`UF_CRM_96_1768660262`) | texto |  |  |  |
| #AUTOMAÇÃO / MATERIAL AGENDADO (`UF_CRM_96_1768660142`) | sim/não |  |  |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_96_1768756172`) | texto |  |  |  |
| AGENDAMENTO / STUDIO (`UF_CRM_96_1759506795078`) | data e hora |  |  |  |
| APROVAÇÃO / PEÇA PILOTO (`UF_CRM_96_1768672955`) | arquivo |  | sim |  |
| ARQUIVO / FOTOLITO / TAMPOGRAFIA (`UF_CRM_96_1766404187`) | arquivo |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_96_1766404213`) | lista |  |  | SIM |
| ARTES / MOCKUP / APROVADO (`UF_CRM_96_1766414698`) | arquivo |  |  |  |
| ATENÇÃO! (`UF_CRM_96_1766414186`) | lista |  |  |  |
| CÓDIGO / PANTONE (`UF_CRM_96_1766418538`) | lista |  | sim |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_96_1766414264`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_96_1766404605`) | data e hora |  |  |  |
| DATA/HORA / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602905843`) | data e hora |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_96_1766404582`) | data e hora |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1766434237`) | arquivo |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1759602106683`) | data e hora |  |  |  |
| FOTO / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602881964`) | arquivo |  |  |  |
| GRAVAÇÃO / CORES (`UF_CRM_96_1766414334`) | lista |  |  | 01 / COR · 02 / CORES · 03 / CORES · 04 / CORES · FULL COLOR / COLORIDO |
| GRUPO / COR / ÍTEM (`UF_CRM_96_1766414436`) | lista |  |  | C20 - AMARELO · C10 - AZUL · C30 - VERMELHO |
| LAYOUT / ARQUIVO / CDR (`UF_CRM_96_1766414513`) | arquivo |  |  |  |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_96_1766414595`) | arquivo |  |  |  |
| LOCAL / GRAVAÇÃO (`UF_CRM_96_1759604093204`) | lista |  |  | FRENTE · VERSO |
| MATERIAL / EVENTO (`UF_CRM_96_1766414771`) | lista |  |  | SIM |
| NEGÓCIO (`UF_CRM_96_1766414806`) | vínculo CRM |  |  | DEAL |
| NUANCE / COR / ÍTEM (`UF_CRM_96_1766414834`) | lista |  |  | LEITOSO |
| OBSERVAÇÕES / FECHAMENTO (`UF_CRM_96_1766414893`) | texto |  |  |  |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_96_1759604334236`) | texto |  |  |  |
| ORDEM / COMPRA (`UF_CRM_96_1766404540`) | vínculo CRM |  |  | DYNAMIC_2216 |
| PREVISÃO / FIM (`UF_CRM_96_1759603156987`) | data e hora |  |  |  |
| PREVISÃO / INÍCIO (`UF_CRM_96_1759603118275`) | data e hora |  |  |  |
| QUANTIDADE DE PERCAS (`UF_CRM_96_1759602694258`) | número decimal |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_96_1766414936`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_96_1766414923`) | texto |  |  |  |
| REGISTRO DE PERCAS (`UF_CRM_96_1759602583803`) | arquivo |  | sim |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_96_1766414967`) | vínculo CRM |  |  | DYNAMIC_2216 |
| RESPONSÁVEL / GRAVAÇÃO (`UF_CRM_96_1759505723`) | colaborador |  |  |  |
| STUDIO / TAMPOGRAFIA (`UF_CRM_96_1759505642085`) | lista |  |  | TP-01 · TP-02 · TP-03 · TP-04 |
| TAMANHO / GRAVAÇÃO (`UF_CRM_96_1759604112876`) | texto |  |  |  |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_96_1766415037`) | lista |  |  | SILK / TAMPOGRAFIA |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_96_1766415075`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| VENDEDOR (`UF_CRM_96_1766415164`) | colaborador |  |  |  |

### Hot Stamping (1312) — 43 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| #AUTOMAÇÃO / FOTO PILOTO ENVIADA (`UF_CRM_104_1769190256`) | sim/não |  |  |  |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_96_1768660239`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD STUDIOSILK (`UF_CRM_96_1768660262`) | texto |  |  |  |
| #AUTOMAÇÃO / MATERIAL AGENDADO (`UF_CRM_96_1768660142`) | sim/não |  |  |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_96_1768756172`) | texto |  |  |  |
| AGENDAMENTO / STUDIO (`UF_CRM_96_1759506795078`) | data e hora |  |  |  |
| APROVAÇÃO / PEÇA PILOTO (`UF_CRM_96_1768672955`) | arquivo |  | sim |  |
| ARQUIVO / HOT STAMPING (`UF_CRM_96_1766404187`) | arquivo |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_96_1766404213`) | lista |  |  | SIM |
| ARTES / MOCKUP / APROVADO (`UF_CRM_96_1766414698`) | arquivo |  |  |  |
| ATENÇÃO! (`UF_CRM_96_1766414186`) | lista |  |  |  |
| CÓDIGO / PANTONE (`UF_CRM_96_1766418538`) | lista |  | sim |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_96_1766414264`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_96_1766404605`) | data e hora |  |  |  |
| DATA/HORA / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602905843`) | data e hora |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_96_1766404582`) | data e hora |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1766434237`) | arquivo |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1759602106683`) | data e hora |  |  |  |
| FOTO / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602881964`) | arquivo |  |  |  |
| GRAVAÇÃO / CORES (`UF_CRM_96_1766414334`) | lista |  |  | 01 / COR · 02 / CORES · 03 / CORES · 04 / CORES · FULL COLOR / COLORIDO |
| GRUPO / COR / ÍTEM (`UF_CRM_96_1766414436`) | lista |  |  | C20 - AMARELO · C10 - AZUL · C30 - VERMELHO |
| LAYOUT / ARQUIVO / CDR (`UF_CRM_96_1766414513`) | arquivo |  |  |  |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_96_1766414595`) | arquivo |  |  |  |
| LOCAL / GRAVAÇÃO (`UF_CRM_96_1759604093204`) | lista |  |  | FRENTE · VERSO |
| MATERIAL / EVENTO (`UF_CRM_96_1766414771`) | lista |  |  | SIM |
| NEGÓCIO (`UF_CRM_96_1766414806`) | vínculo CRM |  |  | DEAL |
| NUANCE / COR / ÍTEM (`UF_CRM_96_1766414834`) | lista |  |  | LEITOSO |
| OBSERVAÇÕES / FECHAMENTO (`UF_CRM_96_1766414893`) | texto |  |  |  |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_96_1759604334236`) | texto |  |  |  |
| ORDEM / COMPRA (`UF_CRM_96_1766404540`) | vínculo CRM |  |  | DYNAMIC_2216 |
| PREVISÃO / FIM (`UF_CRM_96_1759603156987`) | data e hora |  |  |  |
| PREVISÃO / INÍCIO (`UF_CRM_96_1759603118275`) | data e hora |  |  |  |
| QUANTIDADE DE PERCAS (`UF_CRM_96_1759602694258`) | número decimal |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_96_1766414936`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_96_1766414923`) | texto |  |  |  |
| REGISTRO DE PERCAS (`UF_CRM_96_1759602583803`) | arquivo |  | sim |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_96_1766414967`) | vínculo CRM |  |  | DYNAMIC_2216 |
| RESPONSÁVEL / GRAVAÇÃO (`UF_CRM_96_1759505723`) | colaborador |  |  |  |
| STUDIO / HOT STAMPING (`UF_CRM_96_1759505642085`) | lista |  |  | HS-01 |
| TAMANHO / GRAVAÇÃO (`UF_CRM_96_1759604112876`) | texto |  |  |  |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_96_1766415037`) | lista |  |  | HOT STAMPING |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_96_1766415075`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| VENDEDOR (`UF_CRM_96_1766415164`) | colaborador |  |  |  |

### Prensa Térmica (1970) — 39 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| #AUTOMAÇÃO / FOTO PILOTO ENVIADA (`UF_CRM_384_1769190640`) | sim/não |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR  (`UF_CRM_384_1773659298309`) | lista |  |  | SIM |
| REPETIÇÃO / PEDIDO (`UF_CRM_384_1773659424105`) | texto |  |  |  |
| Nova lista (`UF_CRM_384_1773659468768`) | lista |  |  | REPETIÇÃO / PEDIDO |
| LAYOUT / ARQUIVO / CDR (`UF_CRM_384_1773659613463`) | arquivo |  |  |  |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_96_1768660239`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD STUDIOSILK (`UF_CRM_96_1768660262`) | texto |  |  |  |
| #AUTOMAÇÃO / MATERIAL AGENDADO (`UF_CRM_96_1768660142`) | sim/não |  |  |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_96_1768756172`) | texto |  |  |  |
| AGENDAMENTO / STUDIO (`UF_CRM_96_1759506795078`) | data e hora |  |  |  |
| APROVAÇÃO / PEÇA PILOTO (`UF_CRM_96_1768672955`) | arquivo |  | sim |  |
| ARTES / MOCKUP / APROVADO (`UF_CRM_96_1766414698`) | arquivo |  |  |  |
| ATENÇÃO! (`UF_CRM_96_1766414186`) | lista |  |  |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_96_1766414264`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_96_1766404605`) | data e hora |  |  |  |
| DATA/HORA / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602905843`) | data e hora |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_96_1766404582`) | data e hora |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1766434237`) | arquivo |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1759602106683`) | data e hora |  |  |  |
| FOTO / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602881964`) | arquivo |  |  |  |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_96_1766414595`) | arquivo |  |  |  |
| LOCAL / GRAVAÇÃO (`UF_CRM_96_1759604093204`) | lista |  |  | FRENTE · VERSO |
| MATERIAL / EVENTO (`UF_CRM_96_1766414771`) | lista |  |  | SIM |
| NEGÓCIO (`UF_CRM_96_1766414806`) | vínculo CRM |  |  | DEAL |
| OBSERVAÇÕES / FECHAMENTO (`UF_CRM_96_1766414893`) | texto |  |  |  |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_96_1759604334236`) | texto |  |  |  |
| ORDEM / COMPRA (`UF_CRM_96_1766404540`) | vínculo CRM |  |  | DYNAMIC_2216 |
| PREVISÃO / FIM (`UF_CRM_96_1759603156987`) | data e hora |  |  |  |
| PREVISÃO / INÍCIO (`UF_CRM_96_1759603118275`) | data e hora |  |  |  |
| QUANTIDADE DE PERCAS (`UF_CRM_96_1759602694258`) | número decimal |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_96_1766414936`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_96_1766414923`) | texto |  |  |  |
| REGISTRO DE PERCAS (`UF_CRM_96_1759602583803`) | arquivo |  | sim |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_96_1766414967`) | vínculo CRM |  |  | DYNAMIC_2216 |
| RESPONSÁVEL / GRAVAÇÃO (`UF_CRM_96_1759505723`) | colaborador |  |  |  |
| STUDIO / PRENSA TERMICA (`UF_CRM_96_1759505642085`) | lista |  |  | PRT-01 · PRT-02 · PRT-03 · PRT-04 · PRT-05 · PRT-06 · PRT-07 · PRT-08 · PRT-09 · PRT-10 · PRT-11 |
| TAMANHO / GRAVAÇÃO (`UF_CRM_96_1759604112876`) | texto |  |  |  |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_96_1766415037`) | lista |  |  | PRENSA TERMICA |
| VENDEDOR (`UF_CRM_96_1766415164`) | colaborador |  |  |  |

### Silk | Decalque (2050) — 43 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| #AUTOMAÇÃO / FOTO PILOTO ENVIADA (`UF_CRM_420_1769190429`) | sim/não |  |  |  |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_96_1768660239`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD STUDIOSILK (`UF_CRM_96_1768660262`) | texto |  |  |  |
| #AUTOMAÇÃO / MATERIAL AGENDADO (`UF_CRM_96_1768660142`) | sim/não |  |  |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_96_1768756172`) | texto |  |  |  |
| AGENDAMENTO / STUDIO (`UF_CRM_96_1759506795078`) | data e hora |  |  |  |
| APROVAÇÃO / PEÇA PILOTO (`UF_CRM_96_1768672955`) | arquivo |  | sim |  |
| ARQUIVO / FOTOLITO / SERIGRAFIA (`UF_CRM_96_1766404187`) | arquivo |  |  |  |
| ARTE IGUAL / PEDIDO ANTERIOR (`UF_CRM_96_1766404213`) | lista |  |  | SIM |
| ARTES / MOCKUP / APROVADO (`UF_CRM_96_1766414698`) | arquivo |  |  |  |
| ATENÇÃO! (`UF_CRM_96_1766414186`) | lista |  |  |  |
| CÓDIGO / PANTONE (`UF_CRM_96_1766418538`) | lista |  | sim |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_96_1766414264`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_96_1766404605`) | data e hora |  |  |  |
| DATA/HORA / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602905843`) | data e hora |  |  |  |
| DATA/HORA / NEGÓCIO (`UF_CRM_96_1766404582`) | data e hora |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1766434237`) | arquivo |  |  |  |
| ENTREGA MATERIAL / STÚDIO (`UF_CRM_96_1759602106683`) | data e hora |  |  |  |
| FOTO / FINALIZAÇÃO PEDIDO (`UF_CRM_96_1759602881964`) | arquivo |  |  |  |
| GRAVAÇÃO / CORES (`UF_CRM_96_1766414334`) | lista |  |  | 01 / COR · 02 / CORES · 03 / CORES · 04 / CORES · FULL COLOR / COLORIDO |
| GRUPO / COR / ÍTEM (`UF_CRM_96_1766414436`) | lista |  |  | C20 - AMARELO · C10 - AZUL · C30 - VERMELHO |
| LAYOUT / ARQUIVO / CDR (`UF_CRM_96_1766414513`) | arquivo |  |  |  |
| LAYOUT / ARQUIVO / JPG (`UF_CRM_96_1766414595`) | arquivo |  |  |  |
| LOCAL / GRAVAÇÃO (`UF_CRM_96_1759604093204`) | lista |  |  | FRENTE · VERSO |
| MATERIAL / EVENTO (`UF_CRM_96_1766414771`) | lista |  |  | SIM |
| NEGÓCIO (`UF_CRM_96_1766414806`) | vínculo CRM |  |  | DEAL |
| NUANCE / COR / ÍTEM (`UF_CRM_96_1766414834`) | lista |  |  | LEITOSO |
| OBSERVAÇÕES / FECHAMENTO (`UF_CRM_96_1766414893`) | texto |  |  |  |
| OBSERVAÇÕES / PEDIDO (`UF_CRM_96_1759604334236`) | texto |  |  |  |
| ORDEM / COMPRA (`UF_CRM_96_1766404540`) | vínculo CRM |  |  | DYNAMIC_2216 |
| PREVISÃO / FIM (`UF_CRM_96_1759603156987`) | data e hora |  |  |  |
| PREVISÃO / INÍCIO (`UF_CRM_96_1759603118275`) | data e hora |  |  |  |
| QUANTIDADE DE PERCAS (`UF_CRM_96_1759602694258`) | número decimal |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_96_1766414936`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_96_1766414923`) | texto |  |  |  |
| REGISTRO DE PERCAS (`UF_CRM_96_1759602583803`) | arquivo |  | sim |  |
| REPETIÇÃO / PEDIDO (`UF_CRM_96_1766414967`) | vínculo CRM |  |  | DYNAMIC_2216 |
| RESPONSÁVEL / GRAVAÇÃO (`UF_CRM_96_1759505723`) | colaborador |  |  |  |
| STUDIO / SILK / DECALQUE (`UF_CRM_96_1759505642085`) | lista |  |  | SD-01 |
| TAMANHO / GRAVAÇÃO (`UF_CRM_96_1759604112876`) | texto |  |  |  |
| TÉCNICA / GRAVAÇÃO / PERSONALIZAÇÃO (`UF_CRM_96_1766415037`) | lista |  |  | SILK / DECALQUE |
| VARIAÇÃO / COR / ÍTEM (`UF_CRM_96_1766415075`) | lista |  |  | C12 / AZUL / MARINHO · C13 / AZUL / CELESTE · C14 / AZUL / ROYAL |
| VENDEDOR (`UF_CRM_96_1766415164`) | colaborador |  |  |  |

### DTF | Têxtil (1698) — 0 campos

_Sem campos personalizados._

### DTF | UV (1778) — 0 campos

_Sem campos personalizados._

### Gravação | Telas | Clichês (1702) — 0 campos

_Sem campos personalizados._

### Corte | Mídia (1974) — 0 campos

_Sem campos personalizados._

### Sublimação | Caneca (1978) — 0 campos

_Sem campos personalizados._

### Decalque | Forno (1988) — 0 campos

_Sem campos personalizados._

### Aplicação | Mídia (1992) — 0 campos

_Sem campos personalizados._

### REQ | Materiais | Gravação (1756) — 0 campos

_Sem campos personalizados._

### Ficha | Técnica | Gravação (1958) — 17 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| GRAVAÇÃO / SERIGRAFIA / TINTA (`UF_CRM_378_1759843441403`) | lista |  |  | TINTA - VINÍLICA - BRILHANTE · TINTA - VINÍLICA - FOSCA · TINTA - VINÍLICA - METÁLICA · TINTA - EPÓXI · TINTA - UV · TINTA - HIDROCOLOR · TINTA - PLASTISOL · TINTA - PLASICOLOR · TINTA - COLORPAPER |
|  GRAVAÇÃO / SERIGRA / TELA (`UF_CRM_378_1759843477522`) | lista |  |  | TAMANHO 20X30 - 55 FIOS · TAMANHO 30X40 - 55 FIOS |
| TAMANHO / TELA / SERIGRAFIA (`UF_CRM_378_1759843785011`) | lista |  |  | 20X30 · 30X40 |
| FIOS / TELA / SERIGRAFIA (`UF_CRM_378_1759843851210`) | lista |  |  | 55 FIOS · 75 FIOS |
| VELOCIDADE / ESTEIRA UV (`UF_CRM_378_1759843919074`) | lista |  |  | VELOCIDADE 01 · VELOCIDADE 02 · VELOCIDADE 03 |
| TEMPERATURA / ESTEIRA UV (`UF_CRM_378_1759843955498`) | lista |  |  | 50º · 60º · 70º |
| TEMPERATURA / FLASH CURE (`UF_CRM_378_1759844004042`) | lista |  |  | 50º · 60º |
| MARCA / TINTA (`UF_CRM_378_1759844431331`) | lista |  |  | GÊNESIS · SATURNO · XYSSS |
| MARCA / TINTA / FOTO (`UF_CRM_378_1759844500906`) | arquivo |  |  |  |
| GRUPO / PRODUTOS (`UF_CRM_378_1759844548674`) | lista |  |  | SACOCHILA - NYLON · CANETA - PLÁSTICA |
| STUDIO / ST01 (`UF_CRM_378_1759844608714`) | lista |  |  |  |
| QUANTIDADE / DEMÃOS (`UF_CRM_378_1759845411482`) | lista |  |  | 01 · 02 · 03 · 04 |
| TIPO RODO / SERIGRAFIA (`UF_CRM_378_1759847524425`) | lista |  |  | MADEIRA · ALUMÍNIO |
| TAMANHO / RODO / SERIGRAFIA (`UF_CRM_378_1759847558104`) | lista |  |  | 15CM · 20CM |
| DUREZA / SHORE / RODO / SERIGRAFIA (`UF_CRM_378_1759847672288`) | lista |  |  | 70SH - AMARELO · 60SH - LARANJA · 80SH - AZUL |
| RODO / ACABAMENTO (`UF_CRM_378_1759847883688`) | texto |  |  |  |
| RODO / ACABAMENTO (`UF_CRM_378_1759847917216`) | lista |  |  | RETO · CHANFRADO |

## 8. Manuseio


### Gestão | Manuseio (1518) — 0 campos

_Sem campos personalizados._

### Conserto | Interno (1744) — 0 campos

_Sem campos personalizados._

### Box | Manuseio (2264) — 0 campos

_Sem campos personalizados._

## 9. Logística / Expedição


### Planejamentos | Log (1452) — 35 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| VENDEDOR (`UF_CRM_170_1764621667`) | colaborador |  |  |  |
| NEGOCIO (`UF_CRM_170_1764621756`) | vínculo CRM |  |  | DEAL |
| DATA/HORA / PEDIDO (`UF_CRM_170_1764621828`) | data |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_170_1764621856`) | data e hora |  |  |  |
| ARTES / MOCKUP / APROVADO (`UF_CRM_170_1764621979`) | arquivo |  | sim |  |
| MATERIAL / EVENTO (`UF_CRM_170_1764622218`) | texto |  |  |  |
| REMETENTE (`UF_CRM_170_1774553410`) | vínculo CRM |  |  | COMPANY |
| TRANSPORTADORAS (`UF_CRM_170_1774556260`) | vínculo CRM |  | sim | COMPANY |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_170_1774616358`) | lista |  |  | PRINCIPAL · TRANSPORTADORAS |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_170_1774616578`) | texto |  |  |  |
| #AUTOMAÇÃO / IDTRANSPORTADORAS (`UF_CRM_170_1774620277`) | texto |  | sim |  |
| CONTATO / TRANSPORTADORA (`UF_CRM_170_1774620755`) | vínculo CRM |  |  | CONTACT |
| VALOR NOTA / FRETE (`UF_CRM_170_1774631358`) | dinheiro |  |  |  |
| CAIXA PP / A10 x L31 x C31 (`UF_CRM_170_1774633733`) | texto |  |  |  |
| CAIXA P / A27 x L33 x C33 (`UF_CRM_170_1774633746`) | texto |  |  |  |
| CAIXA M / A33 x L33 x C47 (`UF_CRM_170_1774633756`) | texto |  |  |  |
| CAIXA GG / A40 x L50 x C60 (`UF_CRM_170_1774633768`) | texto |  |  |  |
| CAIXA G / A36 x L36 x C54 (`UF_CRM_170_1774633785`) | texto |  |  |  |
| PESO TOTAL (`UF_CRM_170_1774633864`) | texto |  |  |  |
| QTD VOLUMES TOTAL (`UF_CRM_170_1774633881`) | texto |  |  |  |
| #AUTOMAÇÃO / TRANSPORTADORA / PRE-SELECIONADA (`UF_CRM_170_1774699049`) | lista |  |  | PRE-SELECIONADA |
| VALOR / COTAÇÃO (`UF_CRM_170_1774699540`) | dinheiro |  |  |  |
| #AUTOMAÇÃO / CARDSTRANS (`UF_CRM_170_1774708466`) | sim/não |  |  |  |
| VALOR / FRETE / PRÉ-NEGOCIADO (`UF_CRM_170_1774976052`) | dinheiro |  |  |  |
| CNPJ (`UF_CRM_170_1775154764`) | texto |  |  |  |
| ENDEREÇO (`UF_CRM_170_1775154778`) | texto |  |  |  |
| CEP (`UF_CRM_170_1775154785`) | texto |  |  |  |
| CIDADE (`UF_CRM_170_1775154793`) | texto |  |  |  |
| ESTADO (`UF_CRM_170_1775154802`) | texto |  |  |  |
| ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO? (`UF_CRM_170_1775157763`) | lista |  |  | SIM · NÃO |
| Nº COTAÇÃO (`UF_CRM_170_1776270070`) | texto |  |  |  |
| PRAZO / ENTREGA (`UF_CRM_170_1776270113`) | texto |  |  |  |
| FRETE (`UF_CRM_170_1776276617`) | lista |  |  | CIF / FRETE GRÁTIS · FOB / FRETE REPASSADO AO CLIENTE |
| DATA ENTREGA / PEDIDO (`UF_CRM_26_1764593383`) | data e hora |  |  |  |
| OBSERVAÇÕES: (`UF_CRM_26_1759321746186`) | texto |  |  |  |

### Cotações | Log (1218) — 54 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| FRETE (`UF_CRM_58_1757955090`) | lista |  |  | CIF / FRETE GRÁTIS · FOB / FRETE REPASSADO AO CLIENTE |
| VALOR / COTAÇÃO R$ (`UF_CRM_58_1757956607`) | dinheiro |  |  |  |
| Nº COTAÇÃO (`UF_CRM_58_1758577013332`) | número decimal |  |  |  |
| REMETENTE (`UF_CRM_58_1760703165`) | vínculo CRM |  |  | COMPANY |
| DESTINATÁRIO (`UF_CRM_58_1760703218`) | vínculo CRM |  |  | COMPANY |
| PESO TOTAL (`UF_CRM_58_1760703279641`) | texto |  |  |  |
| VALOR DA NOTA FISCAL (`UF_CRM_58_1760703322336`) | dinheiro |  |  |  |
| QTD VOLUMES TOTAL (`UF_CRM_58_1760704198608`) | texto |  |  |  |
| TRANSPORTADORAS (`UF_CRM_58_1766232653`) | vínculo CRM |  | sim | COMPANY |
| CONTATO / TRANSPORTADORA (`UF_CRM_58_1766319958`) | vínculo CRM |  |  | CONTACT |
| TIPO / COLETA (`UF_CRM_58_1766339055`) | lista |  |  | TRANSPORTADORA · LALAMOVE · MOTORISTA TERCEIRIZADO |
| ORDEM / COMPRA (`UF_CRM_58_1766339876`) | vínculo CRM |  |  | DYNAMIC_2216 |
| NOTA FISCAL (`UF_CRM_58_1766411993833`) | arquivo |  |  |  |
| #AUTOMAÇÃO / TIPOLOG (`UF_CRM_58_1766422925`) | lista |  |  | LOG / FORNECEDORES · LOG / CLIENTES |
| PREVISÃO / ENTREGA (`UF_CRM_58_1766431402`) | data e hora |  |  |  |
| #AUTOMAÇÃO / ID ÍTEM / NEGOCIO (`UF_CRM_58_1766752738`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCOTAÇÃO (`UF_CRM_58_1766753142`) | texto |  |  |  |
| #AUTOMAÇÃO / IDsTRANSPORTADORAS (`UF_CRM_58_1766753184`) | texto |  | sim |  |
| GRUPO / PRODUÇÃO (`UF_CRM_58_1766767177`) | lista |  |  | PRONTA ENTREGA / LISO · FABRICADO / LISO · FABRICADO / PERSONALIZADO |
| #AUTOMAÇÃO / BUSCAR TRANSPORTADORAS (`UF_CRM_58_1768587405`) | sim/não |  |  |  |
| #AUTOMAÇÃO / CRIAR CARD TRANSPORTADORAS (`UF_CRM_58_1768587436`) | sim/não |  |  |  |
| NEGOCIO (`UF_CRM_58_1774895745`) | vínculo CRM |  |  | DEAL |
| TRANSPORTADORA / PRE-SELECIONADA (`UF_CRM_58_1774898489`) | vínculo CRM |  |  | DYNAMIC_1452 |
| TRANSPORTADORA / SELECIONADA (`UF_CRM_58_1774961315`) | vínculo CRM |  |  | COMPANY |
| CONTATO / TRANSPORTADORA PRE-SELECIONADA (`UF_CRM_58_1774961717`) | vínculo CRM |  |  | CONTACT |
| VALOR / FRETE PRE-SELECIONADA (`UF_CRM_58_1774961749`) | dinheiro |  |  |  |
| VALOR / FRETE / PRÉ-NEGOCIADO (`UF_CRM_58_1774982402`) | dinheiro |  |  |  |
| ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO? (`UF_CRM_58_1774987267206`) | lista |  |  | SIM · NÃO |
| CNPJ (`UF_CRM_58_1774987294413`) | texto |  |  |  |
| RAZÃO SOCIAL (`UF_CRM_58_1774987308525`) | texto |  |  |  |
| ENDEREÇO (`UF_CRM_58_1774987408`) | texto |  |  |  |
| CEP (`UF_CRM_58_1774987424`) | texto |  |  |  |
| CIDADE (`UF_CRM_58_1774987432`) | texto |  |  |  |
| ESTADO (`UF_CRM_58_1774987443`) | texto |  |  |  |
| CAIXA PP / A10 x L31 x C31 (`UF_CRM_58_1775049160`) | texto |  |  |  |
| CAIXA P / A27 x L33 x C33 (`UF_CRM_58_1775049202`) | texto |  |  |  |
| CAIXA M / A33 x L33 x C47 (`UF_CRM_58_1775049213`) | texto |  |  |  |
| CAIXA GG / A40 x L50 x C60 (`UF_CRM_58_1775049224`) | texto |  |  |  |
| CAIXA G / A36 x L36 x C54 (`UF_CRM_58_1775049236`) | texto |  |  |  |
| #AUTOMAÇÃO / NOMECARD (`UF_CRM_58_1775051302`) | lista |  |  | PRINCIPAL · TRANSPORTADORAS · TRANSPORTADORAS / FILIAL · MELHOR ENVIO · PRINCIPAL / FILIAL |
| TIPO DE NOTA FISCAL (`UF_CRM_58_1775219488`) | lista |  |  | SIMPLES REMESSA · FATURAMENTO |
| INSCRIÇÃO ESTADUAL (`UF_CRM_58_1775237046`) | texto |  |  |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_58_1775397900`) | data e hora |  |  |  |
| #AUTOMAÇÃO / IDCARD EXPSAIDA (`UF_CRM_58_1775402330`) | texto |  |  |  |
| DATA / COLETA (`UF_CRM_58_1775409860`) | data e hora |  |  |  |
| PRAZO / ENTREGA (`UF_CRM_58_1775486752`) | texto |  |  |  |
| #AUTOMAÇÃO / COTREALIZADA (`UF_CRM_58_1775592836`) | sim/não |  |  |  |
| RANKING PREÇO (`UF_CRM_58_1775735546`) | texto |  |  |  |
| RANKING PRAZO (`UF_CRM_58_1775735575`) | texto |  |  |  |
| CAIXA EG / A45 x L66 x C62 (`UF_CRM_58_1775766900`) | texto |  |  |  |
| #AUTOMAÇÃO / SEQUENCIAFILIAL (`UF_CRM_58_1776343440`) | texto |  |  |  |
| CAIXA CHURRASQUEIRA / A480 x L280 x C260 (`UF_CRM_58_1776347174`) | texto |  |  |  |
| PALLET MEDIO / A1,25 x L1,00 x C1,20 (`UF_CRM_58_1776361905082`) | texto |  |  |  |
| PALLET / A1,96 x L1,00 x C1,20 (`UF_CRM_58_1776364296156`) | texto |  |  |  |

### Coletas | Log (1222) — 23 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| ORDEM / COMPRA (`UF_CRM_60_1766340952`) | vínculo CRM |  |  | DYNAMIC_2216 |
| PREVISÃO DE COLETA (`UF_CRM_60_1766399971`) | data e hora |  |  |  |
| RESPONSÁVEL / COLETA / TRANSPORTADORA (`UF_CRM_60_1766400012`) | texto |  |  |  |
| NOTA FISCAL  (`UF_CRM_60_1766426106`) | arquivo |  |  |  |
| #TIPOLOG (`UF_CRM_60_1766428930`) | lista |  |  | LOG / COMPRAS · LOG / CLIENTES |
| PREVISÃO DE ENTREGA (`UF_CRM_60_1766431484`) | data e hora |  |  |  |
| #AUTOMAÇÃO / ID ÍTEM / NEGOCIO (`UF_CRM_60_1766764060`) | texto |  |  |  |
| GRUPO / PRODUÇÃO (`UF_CRM_60_1766767245`) | lista |  |  | PRONTA ENTREGA / LISO · FABRICADO / LISO · FABRICADO / PERSONALIZADO |
| CAIXA G / A36 x L36 x C54 (`UF_CRM_58_1760704047785`) | lista |  |  | 01 · 02 · 03 · 04 |
| CAIXA GG / A40 x L50 x C060 (`UF_CRM_58_1760704150576`) | lista |  |  | 01 · 02 · 03 · 04 |
| CAIXA M / A33 x L33 x C47 (`UF_CRM_58_1760703957280`) | lista |  |  | 01 · 02 · 03 |
| CAIXA P / A27 x L33 x C33 (`UF_CRM_58_1760703858456`) | lista |  |  | 01 · 02 · 03 · 04 · 05 |
| CAIXA PP / A10 x L31 x C31 (`UF_CRM_58_1760703753545`) | lista |  |  | 01 · 02 · 03 · 04 |
| CONTATO / TRANSPORTADORA (`UF_CRM_58_1766319958`) | vínculo CRM |  |  | CONTACT |
| DESTINATÁRIO (`UF_CRM_58_1760703218`) | vínculo CRM |  |  | COMPANY |
| FRETE POR CONTA (`UF_CRM_58_1757955090`) | lista |  |  | 0 - Contratação do Frete por conta do Remetente (CIF) · 1 - Contratação do Frete por conta do Destinatário (FOB) |
| Nº COTAÇÃO (`UF_CRM_58_1758577013332`) | número decimal |  |  |  |
| PESO TOTAL (`UF_CRM_58_1760703279641`) | texto |  |  |  |
| REMETENTE (`UF_CRM_58_1760703165`) | vínculo CRM |  |  | COMPANY |
| TRANSPORTADORAS (`UF_CRM_58_1766232653`) | vínculo CRM |  | sim | COMPANY |
| VALOR - COTAÇÃO R$ (`UF_CRM_58_1757956607`) | dinheiro |  |  |  |
| VALOR DA NOTA FISCAL (`UF_CRM_58_1760703322336`) | dinheiro |  |  |  |
| VOLUMES TOTAL (`UF_CRM_58_1760704198608`) | texto |  |  |  |

### Pagamentos | Log (1226) — 9 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| NEGÓCIO (`UF_CRM_62_1760291068`) | vínculo CRM |  |  | DEAL |
| PRAZO / PAGAMENTO (`UF_CRM_62_1760290749511`) | lista | SIM |  | URGENTE · NORMAL |
| FAVORECIDO (`UF_CRM_62_1760291240567`) | texto |  |  |  |
| CHAVE / PIX / FAVORECIDO (`UF_CRM_62_1760291256910`) | texto |  |  |  |
| TIPO / CHAVE / PIX (`UF_CRM_62_1760292590296`) | lista | SIM |  | CNPJ · CPF · CELULAR · CHAVE - ALEATÓRIA |
| PIX VALIDADO (`UF_CRM_62_1760293190632`) | data e hora |  |  |  |
| OBSERVAÇÕES / SOLICITAÇÃO / PAGAMENTO (`UF_CRM_62_1760293519449`) | texto |  |  |  |
| FAVORECIDO / CREDOR (`UF_CRM_62_1760293801`) | vínculo CRM |  |  | COMPANY |
| TIPO PAGAMENTO / LOG (`UF_CRM_62_1760294105130`) | lista | SIM |  | BÔNUS - MOTORISTA - APLICATIVO · FRETE/CORRIDA - MOTORISTA - TERCEIRIZADO · FRETE - TRANSPORTADORA · BÔNUS - FUNCIONÁRIO - TRANSPORTADORA |

### Acompanhamentos | Log (1230) — 36 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| PREVISÃO / ENTREGA (`UF_CRM_64_1766431571`) | data e hora |  |  |  |
| #TIPOLOG (`UF_CRM_64_1766435346`) | lista |  |  | LOG / COMPRAS · LOG / CLIENTES |
| #AUTOMAÇÃO / ID ÍTEM / NEGOCIO (`UF_CRM_64_1766764493`) | texto |  |  |  |
| GRUPO / PRODUÇÃO (`UF_CRM_64_1766767299`) | lista |  |  | PRONTA ENTREGA / LISO · FABRICADO / LISO · FABRICADO / PERSONALIZADO |
| NOTA FISCAL  (`UF_CRM_64_1773339070`) | arquivo |  |  |  |
| RESPONSÁVEL / RECEBIMENTO (`UF_CRM_64_1773409085`) | texto |  |  |  |
| CÓDIGO / RASTREIO  (`UF_CRM_64_1773409120`) | texto |  |  |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_64_1773409212`) | data |  |  |  |
| COMPROVANTE / ENTREGA (`UF_CRM_64_1773409239`) | arquivo |  |  |  |
| OBSERVAÇÕES / ENTREGA (`UF_CRM_64_1773409276`) | texto |  |  |  |
| CEP (`UF_CRM_64_1775397502`) | texto |  |  |  |
| CIDADE (`UF_CRM_64_1775397513`) | texto |  |  |  |
| CNPJ (`UF_CRM_64_1775397533`) | texto |  |  |  |
| ENDEREÇO (`UF_CRM_64_1775397551`) | texto |  |  |  |
| ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO? (`UF_CRM_64_1775397571`) | lista |  |  | SIM · NÃO |
| ESTADO (`UF_CRM_64_1775397613`) | texto |  |  |  |
| NEGOCIO (`UF_CRM_64_1775397629`) | vínculo CRM |  |  | DEAL |
| INSCRIÇÃO ESTADUAL (`UF_CRM_64_1775397659`) | texto |  |  |  |
| RAZÃO SOCIAL (`UF_CRM_64_1775397710`) | texto |  |  |  |
| DATA / COLETA (`UF_CRM_64_1775411878`) | data e hora |  |  |  |
| #AUTOMAÇÃO / EVENTO (`UF_CRM_64_1776876221`) | texto |  |  |  |
| Nº NOTA FISCAL (`UF_CRM_64_1777316523`) | texto |  |  |  |
| CONTATO / TRANSPORTADORA (`UF_CRM_58_1766319958`) | vínculo CRM |  |  | CONTACT |
| DESTINATÁRIO (`UF_CRM_58_1760703218`) | vínculo CRM |  |  | COMPANY |
| FRETE (`UF_CRM_58_1757955090`) | lista |  |  | CIF / FRETE GRÁTIS · FOB / FRETE REPASSADO AO CLIENTE |
| ORDEM / COMPRA (`UF_CRM_60_1766340952`) | vínculo CRM |  |  | DYNAMIC_2216 |
| Nº COTAÇÃO (`UF_CRM_58_1758577013332`) | número decimal |  |  |  |
| PESO TOTAL (`UF_CRM_58_1760703279641`) | texto |  |  |  |
| PREVISÃO DE COLETA (`UF_CRM_60_1766399971`) | data e hora |  |  |  |
| REMETENTE (`UF_CRM_58_1760703165`) | vínculo CRM |  |  | COMPANY |
| RESPONSÁVEL / COLETA / TRANSPORTADORA (`UF_CRM_60_1766400012`) | texto |  |  |  |
| SAÍDAS / EXPEDIÇÃO (`UF_CRM_PARENT_ID_1506`) | vínculo CRM |  |  | LEAD |
| TRANSPORTADORAS (`UF_CRM_58_1766232653`) | vínculo CRM |  | sim | COMPANY |
| VALOR / COTAÇÃO R$ (`UF_CRM_58_1757956607`) | dinheiro |  |  |  |
| VALOR DA NOTA FISCAL (`UF_CRM_58_1760703322336`) | dinheiro |  |  |  |
| QDT VOLUMES TOTAL (`UF_CRM_58_1760704198608`) | texto |  |  |  |

### Entregas | Log (1234) — 42 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| PREVISÃO DE ENTREGA (`UF_CRM_66_1766431692`) | data e hora |  |  |  |
| #TIPOLOG (`UF_CRM_66_1766436169`) | lista |  |  | LOG / COMPRAS · LOG / CLIENTES |
| CAIXA G / A36 x L36 x C54 (`UF_CRM_58_1760704047785`) | lista |  |  | 01 · 02 · 03 · 04 |
| CAIXA GG / A40 x L50 x C060 (`UF_CRM_58_1760704150576`) | lista |  |  | 01 · 02 · 03 · 04 |
| CAIXA M / A33 x L33 x C47 (`UF_CRM_58_1760703957280`) | lista |  |  | 01 · 02 · 03 |
| CAIXA P / A27 x L33 x C33 (`UF_CRM_58_1760703858456`) | lista |  |  | 01 · 02 · 03 · 04 · 05 |
| CAIXA PP / A10 x L31 x C31 (`UF_CRM_58_1760703753545`) | lista |  |  | 01 · 02 · 03 · 04 |
| CEP_ENTREGA (`UF_CRM_58_1758729323249`) | texto |  |  |  |
| COMPRAS / COLETA (`UF_CRM_58_1766177583`) | vínculo CRM |  |  | DYNAMIC_2216 |
| CONTATO / TRANSPORTADORA (`UF_CRM_58_1766319958`) | vínculo CRM |  |  | CONTACT |
| CPF_CNPJ_CLIENTE (`UF_CRM_58_1758724389`) | texto |  |  |  |
| Calcular o valor manualmente (`UF_CRM_IS_MANUAL_OPPORTUNITY`) | sim/não |  |  |  |
| DESTINATÁRIO (`UF_CRM_58_1760703218`) | vínculo CRM |  |  | COMPANY |
| FRETE POR CONTA (`UF_CRM_58_1757955090`) | lista |  |  | 0 - Contratação do Frete por conta do Remetente (CIF) · 1 - Contratação do Frete por conta do Destinatário (FOB) |
| ITEM (`UF_CRM_60_1766340952`) | vínculo CRM |  |  | DYNAMIC_2054 |
| Id / Cliente (`UF_CRM_58_1758034451`) | texto |  |  |  |
| Id's / Produto (`UF_CRM_58_1758034427`) | texto |  |  |  |
| Item recorrente (`UF_CRM_IS_RECURRING`) | sim/não |  |  |  |
| Lead (`UF_CRM_PARENT_ID_1`) | vínculo CRM |  |  | LEAD |
| Moeda (`UF_CRM_CURRENCY_ID`) | lista |  |  | Real Brasileiro |
| Moeda contábil (`UF_CRM_ACCOUNT_CURRENCY_ID`) | lista |  |  | Real Brasileiro |
| Negócio (`UF_CRM_PARENT_ID_2`) | vínculo CRM |  |  | LEAD |
| Nº COTAÇÃO (`UF_CRM_58_1758577013332`) | número decimal |  |  |  |
| Orçamento (`UF_CRM_PARENT_ID_7`) | vínculo CRM |  |  | LEAD |
| PESO TOTAL (`UF_CRM_58_1760703279641`) | texto |  |  |  |
| PREVISÃO DE COLETA (`UF_CRM_60_1766399971`) | data e hora |  |  |  |
| Pedido (`UF_CRM_PARENT_ID_14`) | vínculo CRM |  |  | LEAD |
| Peso Bruto / Produto (`UF_CRM_58_1758067737`) | número decimal |  |  |  |
| Peso Liquido / Produto (`UF_CRM_58_1758067747`) | número decimal |  |  |  |
| Quantidade / Produto (`UF_CRM_58_1758067714`) | número inteiro |  |  |  |
| REMETENTE (`UF_CRM_58_1760703165`) | vínculo CRM |  |  | COMPANY |
| RESPONSÁVEL / COLETA / TRANSPORTADORA (`UF_CRM_60_1766400012`) | texto |  |  |  |
| SAÍDAS / EXPEDIÇÃO (`UF_CRM_PARENT_ID_1506`) | vínculo CRM |  |  | LEAD |
| TIPO DE NOTA (`UF_CRM_58_1758120790`) | lista |  |  | Simples Remessa · Faturamento |
| TRANSPORTADORAS (`UF_CRM_58_1766232653`) | vínculo CRM |  | sim | COMPANY |
| Total de impostos (`UF_CRM_TAX_VALUE`) | número decimal |  |  |  |
| VALOR / COTAÇÃO R$ (`UF_CRM_58_1757956607`) | dinheiro |  |  |  |
| VALOR DA NOTA FISCAL (`UF_CRM_58_1760703322336`) | dinheiro |  |  |  |
| VOLUMES TOTAL (`UF_CRM_58_1760704198608`) | texto |  |  |  |
| Valor (`UF_CRM_OPPORTUNITY`) | número decimal |  |  |  |
| Valor (na moeda contábil) (`UF_CRM_OPPORTUNITY_ACCOUNT`) | número decimal |  |  |  |
| Valor do imposto na moeda contábil (`UF_CRM_TAX_VALUE_ACCOUNT`) | número decimal |  |  |  |

### Lalamove (1690) — 96 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| VALOR TOTAL COTAÇÃO / PEDIDO (`UF_CRM_276_1758654032`) | dinheiro |  |  |  |
| DATA/HORA / COLETA / PEDIDO (`UF_CRM_276_1758654134`) | data e hora |  |  |  |
| EMPRESA / SOLICITANTE / LALAMOVE (`UF_CRM_276_1758654371`) | texto |  |  |  |
| NÚMERO PLACA / MOTORISTA (`UF_CRM_276_1758654409`) | texto |  |  |  |
| CELULAR / MOTORISTA (`UF_CRM_276_1758654484`) | texto |  |  |  |
| ACOMPANHAMENTO / MAPA / LALAMOVE (`UF_CRM_276_1758654509`) | link |  |  |  |
| STATUS GERAL / LALAMOVE (`UF_CRM_276_1758654589`) | lista |  |  | ⏱ PEDIDO / AGENDADO C/ SUCESSO |
| STOP ID / DESTINATÁRIO (`UF_CRM_276_1758654830`) | texto |  |  |  |
| STOP ID / REMETENTE (`UF_CRM_276_1758654848`) | texto |  |  |  |
| DATA/HORA / ENTREGA / MOTORISTA (`UF_CRM_276_1758655370`) | data e hora |  |  |  |
| CÓDIGO LALAMOVE / MOTORISTA (`UF_CRM_276_1758655382`) | texto |  |  |  |
| FOTO / ENTREGA / MOTORISTA (`UF_CRM_276_1758655508`) | link |  |  |  |
| ID COTAÇÃO / PEDIDO (`UF_CRM_276_1758655595`) | texto |  |  |  |
| ORDER ID / LALAMOVE (`UF_CRM_276_1758655673`) | texto |  |  |  |
| NOME / MOTORISTA (`UF_CRM_276_1758741015`) | texto |  |  |  |
| LOCAL / ENTREGA (`UF_CRM_276_1758817942`) | vínculo CRM | SIM |  | COMPANY |
| CATEGORIA / ÍTENS / PEDIDO (`UF_CRM_276_1758822405`) | lista |  |  | BRINDES · EMBALAGENS · MATERIAL CONSTRUÇÃO - ELÉTRICO · ARTIGOS DE PAPELARIA |
| TIPO / VEÍCULO (`UF_CRM_276_1758822699`) | lista |  |  | MOTO - LALAGO - BAG DE LANCHE · MOTO - LALAPRO - BAÚ GRANDE · CARRO - HATCH · CARRO - SEDAN · UTILITÁRIO E PICKUP - FIORINO · VAN · CARRETO - CAMINHÃO PEQUENO · CAMINHÃO - GRANDE · MOTO - LALAGO - BAG DE ENTREGA - SERVIÇO POR 4Hrs · CARRO - HATCH - SERVIÇO POR 4Hrs · CARRO - SEDAN - SERVIÇO POR 4Hrs · UTILITÁRIO E PICKUP - FIORINO - SERVIÇO POR 4Hrs · VAN - SERVIÇO POR 4Hrs · CARRETO - CAMINHÃO PEQUENO - SERVIÇO POR 6Hrs |
| INSTRUÇÕES / MANUSEIO / PEDIDO (`UF_CRM_276_1758822863`) | lista |  |  | Taxa de Espera Adicionada · Ajuda do Motorista Adicionada · Frágil · Urgente · Manusear com Cuidado |
| TELEFONE / CONTATO / COLETA / REVISADO (`UF_CRM_276_1758913684`) | texto |  |  |  |
| TELEFONE / CONTATO / ENTREGA / REVISADO (`UF_CRM_276_1758913712`) | texto |  |  |  |
| ENDEREÇO / COLETA / REVISADO (`UF_CRM_276_1758913724`) | texto |  |  |  |
| ENDEREÇO / ENTREGA / REVISADO (`UF_CRM_276_1758913732`) | texto |  |  |  |
| CONTATO / COLETA / REVISADO (`UF_CRM_276_1758913742`) | texto |  |  |  |
| CONTATO / ENTREGA / REVISADO (`UF_CRM_276_1758913748`) | texto |  |  |  |
| PESO APROXIMADO / PEDIDO (`UF_CRM_276_1758980482`) | lista |  |  | MENOS QUE 3KG · 3KG A 5KG · 5KG A 10KG · 10KG A 15KG · 15KG A 20KG · 20KG A 25KG · 25KG A 30KG · 30KG A 40KG · 40KG A 50KG · 50KG A 60KG · 60KG+ |
| MOTORISTA / QUANTIDADE CORRIDAS (`UF_CRM_276_1759091212649`) | lista |  |  | 50 a 100 · 101 a 200 · 200 ACIMA |
| BÔNUS / MOTORISTA (`UF_CRM_276_1759091530600`) | dinheiro |  |  |  |
| INSTRUÇÕES / COLETA (`UF_CRM_276_1759092062225`) | texto |  |  |  |
| INSTRUÇÕES / ENTREGA (`UF_CRM_276_1759092094608`) | texto |  |  |  |
| ACRÉSCIMO (`UF_CRM_276_1759093556009`) | dinheiro |  |  |  |
| LOCALIZAÇÃO / MOTORISTA (`UF_CRM_276_1759094715410`) | link |  |  |  |
| DATA/HORA / CRIAÇÃO PEDIDO (`UF_CRM_276_1759097311700`) | data e hora |  |  |  |
| TEMPO ESTIMADO / CONCLUSÃO (`UF_CRM_276_1759098064876`) | texto |  |  |  |
| DISTÂNCIA TOTAL / ROTA (`UF_CRM_276_1759098131243`) | texto |  |  |  |
| STATUS / DETALHADO (`UF_CRM_276_1759098735380`) | lista |  |  | PEDIDO REALIZADO - AGUARDANDO MOTORISTA ACEITAR · ENCONTRANDO MOTORISTA · MOTORISTA ACEITOU · MOTORISTA A CAMINHO - LOCAL - COLETA · MOTORISTA CHEGOU - LOCAL - COLETA · AGUARDANDO CONFIRMAÇÃO - COLETA · PEDIDO COLETADO · MOTORISTA A CAMINHO - LOCAL - ENTREGA · MOTORISTA CHEGOU - LOCAL - ENTREGA · PEDIDO - ENTREGUE · MOTORISTA CANCELOU - PEDIDO · PEDIDO CANCELADO PELO LALAMOVE · MOTORISTA NÃO CONSEGUIU ENTREGAR - DESTINATÁRIO AUSENTE |
| FOTOS / COLETA / MOTORISTA (`UF_CRM_276_1759099349166`) | texto |  |  |  |
| TROCA / MOTORISTA / MOTIVO: (`UF_CRM_276_1759100894887`) | lista |  |  | MOTORISTA ATRASADO - PARADO - FORA DA ROTA · MOTORISTA NÃO RESPONDE · MOTORISTA SEM EDUCAÇÃO · MOTORISTA PEDIU PARA CANCELAR O PEDIDO |
| MOTORISTAS / FAVORITADOS / PRIMEIRO (`UF_CRM_276_1759103813727`) | sim/não |  |  |  |
| CORRIDA DE RETORNO (`UF_CRM_276_1759105877696`) | sim/não |  |  |  |
| AVALIAÇÃO / MOTORISTA (`UF_CRM_276_1759147061715`) | número decimal |  |  |  |
| NÚMERO PEDIDOS (`UF_CRM_276_1759147135858`) | número decimal |  |  |  |
| ACRÉSCIMO / TAXA DE ESPERA (`UF_CRM_276_1759149123687`) | dinheiro |  |  |  |
| PEDIDO DECLINADO / MOTIVO: (`UF_CRM_276_1759150626261`) | lista |  |  | ⛔ CANCELADO · ⚠ REJEITADO · ⏱ EXPIRADO |
| TEMPO ESTIMADO / ENTREGA (`UF_CRM_276_1759156524303`) | texto |  |  |  |
| FOTO / MOTORISTA (`UF_CRM_276_1759162098`) | link |  |  |  |
| #ERRO / PEDIDO (`UF_CRM_276_1759352114385`) | lista |  |  |  · ⚠ ERRO AUTENTICAÇÃO ·  · ⚠ NÃO ENCONTRADO · ⚠ NÚMERO PARADAS / INSUFICIENTE ·  · ⛔ ERRO / DADOS SOLICITAÇÃO · ⚠ FALTA DADOS / SOLICITAÇÃO · ⚠ EXCESSO / PARADAS · ⚠ COTAÇÃO EXPIRADA · ⚠ EXCESSO SOLICITAÇÕES · ⛔ ERRO / SERVIDOR LALAMOVE |
| AJUDA / MOTORISTA / CARGA E DESCARGA (`UF_CRM_276_1759401923004`) | dinheiro |  |  |  |
| TAXA / TEMPO DE ESPERA (`UF_CRM_276_1759402004059`) | dinheiro |  |  |  |
| PRODUTOS / INFO / LALAMOVE (`UF_CRM_276_1759409842425`) | lista |  |  | BRINDES · EMBALAGENS · SUPRIMENTOS |
| AGENDAMENTO / PEDIDO / FUTURO (`UF_CRM_276_1759416072724`) | data e hora |  |  |  |
| TEMPO ESTIMADO / ENTREGA (`UF_CRM_276_1759421954167`) | texto |  |  |  |
| TEMPO ESTIMADO / ENTREGA (`UF_CRM_276_1759426187466`) | texto |  |  |  |
| SOLICITAÇÃO / TAXA ESPERA (`UF_CRM_276_1759499497027`) | lista |  |  | 30 MINUTOS · 01 HORA · 01 HORA E 30 MINUTOS |
| SOLICITAÇÃO TAXA CARGA (`UF_CRM_276_1759863941275`) | lista |  |  | 30 MINUTOS · 1 HORA · 1 HORA E 30 MINUTOS · 2 HORAS · 3 HORAS · 1 HORA COM AJUDANTE · 2 HORAS COM AJUDANTE · 3 HORAS COM AJUDANTE |
| Fluxo ja rodou / Cotação (`UF_CRM_276_1760014914`) | sim/não |  |  |  |
| Fluxo ja rodou / Validação de Dados (`UF_CRM_276_1760015259`) | sim/não |  |  |  |
| Fluxo ja rodou / Criar Pedido (`UF_CRM_276_1760015510`) | sim/não |  |  |  |
| Fluxo ja rodou / Taxa de Urgencia (`UF_CRM_276_1760015702`) | sim/não |  |  |  |
| Fluxo ja rodou / Trocar Motorista (`UF_CRM_276_1760015980`) | sim/não |  |  |  |
| Fluxo ja rodou / Cancelar Pedido (`UF_CRM_276_1760016102`) | sim/não |  |  |  |
| DATA/HORA / PROGRAMAÇÃO / AGENDAMENTO (`UF_CRM_276_1760100848974`) | data e hora |  |  |  |
| CANCELAR / AGENDAMENTO / MOTIVO: (`UF_CRM_276_1760102643408`) | lista |  |  | ASD\FAS · afsAF · afsdsdgSGD |
| Multiplos Transportadoras (`UF_CRM_276_1760708867`) | vínculo CRM |  | sim | COMPANY |
| ORDEM / COMPRA (`UF_CRM_276_1764346660`) | vínculo CRM |  | sim | DYNAMIC_2216 |
| LOCAL / COLETA (`UF_CRM_276_1764346890`) | vínculo CRM |  |  | COMPANY |
| NOTA FISCAL  (`UF_CRM_276_1766486916`) | arquivo |  |  |  |
| #TIPOLOG (`UF_CRM_276_1766487840`) | lista |  |  | LOG / FORNECEDOR · LOG / CLIENTES · LOG / LALAMOVE |
| #AUTOMAÇÃO / ID ÍTEM / NEGOCIO (`UF_CRM_276_1766767490`) | texto |  |  |  |
| 	 GRUPO / PRODUÇÃO (`UF_CRM_276_1766767510`) | lista |  |  | PRONTA ENTREGA - LISO · FABRICADO - LISO · FABRICADO - PERSONALIZADO |
| SOLICITANTE (`UF_CRM_276_1767963923`) | colaborador |  |  |  |
| VALOR BASE / LALAMOVE (`UF_CRM_276_1767974038`) | dinheiro |  |  |  |
| #AUTOMAÇÃO / COLETAENTREGA (`UF_CRM_276_1773063891`) | texto |  |  |  |
| Nº PEDIDO / FORNECEDOR (`UF_CRM_276_1773063951`) | texto |  | sim |  |
| QUANTIDADE / VOLUMES (`UF_CRM_276_1773067176`) | texto |  |  |  |
| MOTORISTA + 100 (`UF_CRM_276_1773247220`) | lista |  |  | SIM · NÃO |
| TAXA / PRIORIDADE (`UF_CRM_276_PRIORITY_FEE`) | lista |  |  | SEM PRIORIDADE · R$ 5,00 · R$ 10,00 · R$ 15,00 · R$ 20,00 · R$ 30,00 · R$ 40,00 · R$ 50,00 · R$ 60,00 · R$ 70,00 · R$ 80,00 · R$ 90,00 · R$ 100,00 |
| Nº NOTA FISCAL/FATURA (`UF_CRM_276_1773325610657`) | texto |  |  |  |
| FORNECEDOR (`UF_CRM_276_1773326370`) | vínculo CRM |  |  | COMPANY |
| #AUTOMAÇÃO / IDCARD EXPSAIDA (`UF_CRM_276_1775414607`) | texto |  |  |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_26_1764593383`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_170_1764621856`) | data e hora |  |  |  |
| DATA/HORA / PEDIDO (`UF_CRM_170_1764621828`) | data |  |  |  |
| ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO? (`UF_CRM_170_1764677329`) | texto |  |  |  |
| FRETE (`UF_CRM_170_1764622012`) | texto |  |  |  |
| Fonte (`UF_CRM_SOURCE_ID`) | lista |  |  | PROSPECÇÃO - COMERCIAL - SDR · PROSPECÇÃO - COMERCIAL - CLOSER · PROSPECÇÃO - AGENTE IA · MARKETING - WHATSAPP · MARKETING - E-MAIL · MARKETING - SMS · PUBLICIDADE - GOOGLE · PUBLICIDADE - GUIAS E PORTAIS · PUBLICIDADE - LINKEDIN · PUBLICIDADE - INSTAGRAM · INDICAÇÃO - OUTRO CLIENTE · WHATSAPP · EXPOSIÇÃO - FEIRAS E EVENTOS · ORGÂNICO - GOOGLE · ORGÂNICO - SITE |
| MATERIAL / EVENTO (`UF_CRM_170_1764622218`) | texto |  |  |  |
| Moeda (`UF_CRM_CURRENCY_ID`) | lista |  |  | Real Brasileiro |
| Moeda contábil (`UF_CRM_ACCOUNT_CURRENCY_ID`) | lista |  |  | Real Brasileiro |
| OBSERVAÇÕES: (`UF_CRM_26_1759321746186`) | texto |  |  |  |
| Pedido (`UF_CRM_PARENT_ID_14`) | vínculo CRM |  |  | LEAD |
| Total de impostos (`UF_CRM_TAX_VALUE`) | número decimal |  |  |  |
| VENDEDOR (`UF_CRM_170_1764621667`) | colaborador |  |  |  |
| Valor (`UF_CRM_OPPORTUNITY`) | número decimal |  |  |  |
| Valor (na moeda contábil) (`UF_CRM_OPPORTUNITY_ACCOUNT`) | número decimal |  |  |  |
| Valor do imposto na moeda contábil (`UF_CRM_TAX_VALUE_ACCOUNT`) | número decimal |  |  |  |

### Expedição | Entradas (1502) — 30 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| QTD. VOLUMES / RECEBIDOS (`UF_CRM_194_1759497983385`) | texto |  |  |  |
| QDE. VOLUMES / CAMINHO (`UF_CRM_194_1760526805933`) | texto |  |  |  |
| MOTORISTA / LALAMOVE (`UF_CRM_194_1760527413038`) | texto |  |  |  |
| NÚMERO PLACA / MOTORISTA / LALAMOVE (`UF_CRM_194_1760527462300`) | texto |  |  |  |
| NOTA FISCAL / FORNECEDOR (`UF_CRM_194_1760527691797`) | arquivo |  |  |  |
| DATA/HORA / RECEBIMENTO / EXPEDIÇÃO (`UF_CRM_194_1760527744797`) | data e hora |  |  |  |
| QTD. VOLUMES / TRANSFERIDOS / ESTOQUE (`UF_CRM_194_1760527917358`) | texto |  |  |  |
| DATA/HORA / TRANSFERÊNCIA / ESTOQUE  (`UF_CRM_194_1760529017623`) | data e hora |  |  |  |
| RESPONSÁVEL / RECEBIMENTO / ESTOQUE (`UF_CRM_194_1760529045`) | colaborador |  |  |  |
| ACOMPANHAMENTO / MAPA / LALAMOVE (`UF_CRM_194_1760529651279`) | link |  |  |  |
| TIPO / VEÍCULO (`UF_CRM_194_1763929295`) | lista |  |  | MOTO - LALAGO - BAG DE LANCHE · MOTO - LALAPRO - BAÚ GRANDE · CARRO - HATCH · CARRO - SEDAN · UTILITÁRIO E PICKUP - FIORINO · VAN · CARRETO - CAMINHÃO PEQUENO · CAMINHÃO - GRANDE · MOTO - LALAGO - BAG DE ENTREGA - SERVIÇO POR 4Hrs · CARRO - HATCH - SERVIÇO POR 4Hrs · CARRO - SEDAN - SERVIÇO POR 4Hrs · UTILITÁRIO E PICKUP - FIORINO - SERVIÇO POR 4Hrs · VAN - SERVIÇO POR 4Hrs · CARRETO - CAMINHÃO PEQUENO - SERVIÇO POR 6Hrs |
| FOTOS COLETA / MOTORISTA / LALAMOVE (`UF_CRM_194_1763929449`) | texto |  |  |  |
| CONTATO ENTREGA REVISADO / LALAMOVE (`UF_CRM_194_1763929481`) | texto |  |  |  |
| LOCAL COLETA / LALAMOVE (`UF_CRM_194_1763929514`) | vínculo CRM |  |  | COMPANY |
| DATA/HORA / COLETA / PEDIDO (`UF_CRM_194_1764244484`) | data e hora |  |  |  |
| CELULAR MOTORISTA / LALAMOVE (`UF_CRM_194_1764244602`) | texto |  |  |  |
| FOTO MOTORISTA / LALAMOVE (`UF_CRM_194_1764247183`) | link |  |  |  |
| TEMPO ESTIMADO / CONCLUSÃO (`UF_CRM_194_1764249405`) | texto |  |  |  |
| CONFIRMAÇÃO DE RECEBIMENTO (`UF_CRM_194_1764253520`) | sim/não |  |  |  |
| BOX ENTRADA / ESTOQUE / TRIAGEM (`UF_CRM_194_1764342082`) | lista |  | sim | BOX - 01 · BOX - 02 · BOX - 03 · BOX - 04 · BOX - 05 · BOX - 06 |
| TIPO / EMBALAGEM (`UF_CRM_194_1764871683`) | lista |  | sim | CAIXA · PALLET · PACOTE · ENVELOPE · SACO · SACOLA |
| FOTO REMESSA / ESTOQUE / TRIAGEM (`UF_CRM_194_1764871933`) | arquivo |  | sim |  |
| DIVERGÊNCIAS / OBSERVAÇÕES: (`UF_CRM_194_1764873040`) | texto |  | sim |  |
| TRANSPORTADORA (`UF_CRM_194_1766428087`) | vínculo CRM |  |  | COMPANY |
| FORNECEDOR (`UF_CRM_194_1766428332`) | vínculo CRM |  |  | COMPANY |
| #TIPOLOG (`UF_CRM_194_1766429841`) | lista |  |  | LOG / COMPRAS · LOG / CLIENTES · LOG / LALAMOVE |
| PREVISÃO DE ENTREGA (`UF_CRM_194_1766431328`) | data e hora |  |  |  |
| ORDEM / COMPRA (`UF_CRM_194_1766434674`) | vínculo CRM |  | sim | DYNAMIC_2216 |
| #AUTOMAÇÃO / ID ÍTEM / NEGOCIO (`UF_CRM_194_1766765123`) | texto |  |  |  |
| GRUPO / PRODUTO (`UF_CRM_194_1766766742`) | lista |  |  | PRONTA ENTREGA / LISO · FABRICADO / LISO · FABRICADO / PERSONALIZADO · ESTOQUE / LISO · SUPRIMENTO |

### Expedição | Saídas (1506) — 43 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| PESO BRUTO / VOLUMES (`UF_CRM_196_1758054539`) | número decimal |  |  |  |
| PESO LIQUIDO / VOLUMES (`UF_CRM_196_1758054555`) | número decimal |  |  |  |
| TRANSPORTADORA (`UF_CRM_196_1759500579`) | vínculo CRM |  |  | COMPANY |
| NOTA FISCAL (`UF_CRM_196_1759501853379`) | arquivo |  |  |  |
| ETIQUETA / TRANSPORTE (`UF_CRM_196_1759501993331`) | arquivo |  |  |  |
| RESPONSÁVEL / COTAÇÃO (`UF_CRM_196_1759502144898`) | texto |  |  |  |
| QUANTIDADE / ENVIADA (`UF_CRM_196_1759503189516`) | número decimal |  |  |  |
| QUANTIDADE / COMPRA (`UF_CRM_196_1759503335516`) | texto |  |  |  |
| QUANTIDADE / PEDIDO (`UF_CRM_196_1759503375115`) | texto |  |  |  |
| DATA/HORA / ARMAZENAMENTO (`UF_CRM_196_1759791479268`) | data e hora |  |  |  |
| NOME / MOTORISTA (`UF_CRM_196_1764680309939`) | texto |  |  |  |
| CELULAR / MOTORISTA (`UF_CRM_196_1764680333968`) | texto |  |  |  |
| NÚMERO PLACA / MOTORISTA (`UF_CRM_196_1764680354112`) | texto |  |  |  |
| FOTO / MOTORISTA (`UF_CRM_196_1764680381160`) | link |  |  |  |
| TEMPO ESTIMADO / CONCLUSÃO (`UF_CRM_196_1764680422144`) | texto |  |  |  |
| TIPO / VEÍCULO (`UF_CRM_196_1764691198254`) | texto |  |  |  |
| NEGOCIO (`UF_CRM_196_1764693668`) | vínculo CRM |  |  | DEAL |
| QUANTIDADE / VOLUMES (`UF_CRM_196_1767987542`) | texto |  |  |  |
| #AUTOMAÇÃO / IDsPRODUTOS (`UF_CRM_196_1768216083`) | texto |  | sim |  |
| #AUTOMAÇÃO / IDPRODUTO (`UF_CRM_196_1768216142`) | texto |  |  |  |
| #AUTOMAÇÃO / QUANTIDADE (`UF_CRM_196_1768216163`) | texto |  |  |  |
| #AUTOMAÇÃO / VALOR (`UF_CRM_196_1768216185`) | texto |  |  |  |
| #AUTOMAÇÃO / ID ÍTEM / NEGOCIO (`UF_CRM_196_1768221134`) | texto |  |  |  |
| #AUTOMAÇÃO / ADICIONOU ´PRODUTO? (`UF_CRM_196_1768232681`) | sim/não |  |  |  |
| #AUTOMAÇÃO / AGRUPADOS (`UF_CRM_196_1768233985`) | sim/não |  |  |  |
| AGRUPAR PRODUTOS? (`UF_CRM_196_1768321121280`) | lista |  |  | AGRUPAR · ENVIO UNICO |
| #AUTOMAÇÃO / QUANTIDADEENVIADA (`UF_CRM_196_1768329948`) | texto |  |  |  |
| #AUTOMAÇÃO / TIPOCARD (`UF_CRM_196_1768387512`) | lista |  |  | ITEM · AGRUPADO |
| CAIXA PP / A10 x L31 x C31 (`UF_CRM_196_1768388234`) | texto |  |  |  |
| CAIXA P / A27 x L33 x C33 (`UF_CRM_196_1768388244`) | texto |  |  |  |
| CAIXA M / A33 x L33 x C47 (`UF_CRM_196_1768388253`) | texto |  |  |  |
| CAIXA G / A36 x L36 x C54 (`UF_CRM_196_1768388260`) | texto |  |  |  |
| CAIXA GG / A40 x L50 x C60 (`UF_CRM_196_1768388271`) | texto |  |  |  |
| TIPO DE ENVIO (`UF_CRM_196_1768396634`) | lista |  |  | ENVIO TOTAL · ENVIO PARCIAL |
| #AUTOMAÇÃO / NOMEPRODUTO (`UF_CRM_196_1768401501`) | texto |  | sim |  |
| ITEM (`UF_CRM_196_1768420950`) | vínculo CRM |  |  | DYNAMIC_2054 |
| DATA / COLETA (`UF_CRM_196_1775410197`) | data e hora |  |  |  |
| ARTES / MOCKUP / APROVADO (`UF_CRM_170_1764621979`) | arquivo |  | sim |  |
| DATA ENTREGA / PEDIDO (`UF_CRM_26_1764593383`) | data e hora |  |  |  |
| DATA LIMITE / DESPACHO / ENVIO (`UF_CRM_170_1764621856`) | data e hora |  |  |  |
| DATA/HORA / PEDIDO (`UF_CRM_170_1764621828`) | data |  |  |  |
| ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO? (`UF_CRM_170_1764677329`) | texto |  |  |  |
| MATERIAL / EVENTO (`UF_CRM_170_1764622218`) | texto |  |  |  |

### Box | Expedição | Saídas (1510) — 8 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| BOX / SAÍDA / EXPEDIÇÃO (`UF_CRM_198_1759790420172`) | lista |  | sim | BOX-01 · BOX-02 · BOX-03 · BOX-04 · BOX-05 · BOX-06 · BOX-07 · BOX-08 · BOX-09 · BOX-10 · BOX-11 · BOX-12 · BOX-13 · BOX-14 · BOX-15 |
| FOTO / MATERIAL (`UF_CRM_198_1759791258308`) | arquivo |  |  |  |
| DATA/HORA / ARMAZENAMENTO (`UF_CRM_198_1759791388323`) | data e hora |  |  |  |
| RESPONSÁVEL / ENTREGA / TRANSPORTADORA / LALAMOVE (`UF_CRM_198_1760037527`) | colaborador |  |  |  |
| FOTO / SAÍDA / MATERIAL (`UF_CRM_198_1760037665276`) | arquivo |  |  |  |
| DOC / ASSINADO / SAÍDA (`UF_CRM_198_1760037773388`) | arquivo |  |  |  |
| DATA/HORA / SAÍDA / MATERIAL (`UF_CRM_198_1760037891421`) | data e hora |  |  |  |
| DOC / MOTORISTA (`UF_CRM_198_1760038053436`) | arquivo |  |  |  |

## 10. Financeiro (contas a pagar, a receber, controladoria)


### Análise | Cadastro (2006) — 35 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| LINK / PROCESSOS (`UF_CRM_398_1764270995`) | link |  |  |  |
| QUANTIDADE / PROCESSOS (`UF_CRM_398_1764271074`) | texto |  |  |  |
| STATUS DA AUTOMATIZAÇÃO / N8N (`UF_CRM_398_1764271139`) | texto |  |  |  |
| VENDEDOR / SOLICITANTE (`UF_CRM_398_1764271563`) | colaborador |  |  |  |
| ORIGEM / PROCESSO (`UF_CRM_398_1764273066`) | texto |  |  |  |
| DATA / PROCESSO 01 (`UF_CRM_398_1764273149`) | data |  |  |  |
| DATA / PROCESSO 02 (`UF_CRM_398_1764273185`) | data |  |  |  |
| DATA / PROCESSO 03 (`UF_CRM_398_1764273196`) | data |  |  |  |
| TRIBUNAL / PROCESSO 01 (`UF_CRM_398_1764273257`) | texto |  |  |  |
| TRIBUNAL / PROCESSO 02 (`UF_CRM_398_1764273277`) | texto |  |  |  |
| TRIBUNAL / PROCESSO 03 (`UF_CRM_398_1764273286`) | texto |  |  |  |
| STATUS / PROCESSO 01 (`UF_CRM_398_1764273310`) | texto |  |  |  |
| STATUS / PROCESSO 02 (`UF_CRM_398_1764273381`) | texto |  |  |  |
| STATUS / PROCESSO 03 (`UF_CRM_398_1764273389`) | texto |  |  |  |
| RÉU / PROCESSO 01 (`UF_CRM_398_1764273414`) | texto |  |  |  |
| RÉU / PROCESSO 02 (`UF_CRM_398_1764273429`) | texto |  |  |  |
| RÉU / PROCESSO 03 (`UF_CRM_398_1764273441`) | texto |  |  |  |
| CLASSE / PROCESSO 01 (`UF_CRM_398_1764273679`) | texto |  |  |  |
| AUTOR / PROCESSO 01 (`UF_CRM_398_1764273957`) | texto |  |  |  |
| AUTOR / PROCESSO 02 (`UF_CRM_398_1764273968`) | texto |  |  |  |
| AUTOR / PROCESSO 03 (`UF_CRM_398_1764273977`) | texto |  |  |  |
| VALOR CAUSA / PROCESSO 01 (`UF_CRM_398_1764274027`) | dinheiro |  |  |  |
| VALOR CAUSA / PROCESSO 02 (`UF_CRM_398_1764274052`) | dinheiro |  |  |  |
| VALOR CAUSA / PROCESSO 03 (`UF_CRM_398_1764274063`) | dinheiro |  |  |  |
| CLASSE / PROCESSO 02 (`UF_CRM_398_1764274465`) | texto |  |  |  |
| CLASSE / PROCESSO 03 (`UF_CRM_398_1764274474`) | texto |  |  |  |
| ASSUNTO / PROCESSO 01 (`UF_CRM_398_1764274625`) | texto |  |  |  |
| ASSUNTO / PROCESSO 02 (`UF_CRM_398_1764274642`) | texto |  |  |  |
| ASSUNTO / PROCESSO 03 (`UF_CRM_398_1764274649`) | texto |  |  |  |
| PROCESSO 01 (`UF_CRM_398_1764275518`) | texto |  |  |  |
| PROCESSO 02 (`UF_CRM_398_1764275537`) | texto |  |  |  |
| PROCESSO 03 (`UF_CRM_398_1764275545`) | texto |  |  |  |
| DATA/HORA / SOLICITAÇÃO / ANÁLISE (`UF_CRM_398_1767005979`) | data e hora |  |  |  |
| #AUTOMAÇÃO / IDCARD NEGOCIO (`UF_CRM_398_1767022303`) | texto |  |  |  |
| DATA/HORA / RESULTADO / ANÁLISE (`UF_CRM_398_1767023091`) | data e hora |  |  |  |

### Contas a Pagar | Diário (1136) — 74 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| PRAZO / PAGAMENTO (`UF_CRM_32_1760884041257`) | lista |  |  | URGENTE · NORMAL |
| FORMA / PAGAMENTO (`UF_CRM_32_1760611619452`) | lista |  |  | PIX / TRANSFERÊNCIA · BOLETO BANCÁRIO |
| PADRÃO / PAGAMENTO (`UF_CRM_32_1760292327801`) | lista |  |  | NORMAL · RECORRENTE · ALEATÓRIO |
| PAGAMENTO BOLETO / NÃO REALIZADO / ERRO# (`UF_CRM_32_1760554240178`) | lista |  |  | BOLETO NÃO REGISTRADO · SALDO INSUFICIENTE · CÓDIGO DE BARRAS INVÁLIDOINSUFICIENTE · BOLETO JÁ PAGO |
| DATA/HORA / AUTORIZAÇÃO / PAGAMENTO (`UF_CRM_32_1760880946728`) | data e hora |  |  |  |
| SOLICITANTE / PAGAMENTO (`UF_CRM_32_1759325826`) | colaborador |  |  |  |
| DATA/HORA / SOLICITAÇÃO PAG. (`UF_CRM_32_1760611960933`) | data e hora |  |  |  |
| CTE / TRANSPORTADORA (`UF_CRM_32_1760619719212`) | texto |  | sim |  |
| COTAÇÕES / FRETE (`UF_CRM_32_1760790429`) | vínculo CRM |  | sim | DYNAMIC_1218 |
| FORNECEDOR / CREDOR (`UF_CRM_32_1759330721`) | vínculo CRM |  |  | COMPANY |
| FAVORECIDO / PIX (`UF_CRM_32_1758308613786`) | texto |  |  |  |
| TIPO / CHAVE PIX (`UF_CRM_32_1760292412976`) | lista |  |  | CNPJ · CPF · CELULAR · E-MAIL · ALEATÓRIA · QR CODE |
| CHAVE PIX / FAVORECIDO (`UF_CRM_32_1758302417532`) | texto |  |  |  |
| TIPO DE CONTA (`UF_CRM_32_1760612139702`) | lista |  |  | CUSTO · DESPESA |
| CENTRO DE CUSTO (`UF_CRM_32_1760612167422`) | lista |  |  | AQUISIÇÃO / PRODUTOS / MERCADORIAS · GASTOS / PESSOAL / COLABORADORES · TRANSPORTE / LOGÍSTICA · DESPESAS / OPERACIONAIS · DESPESAS / ADMINISTRATIVAS · MANUTENÇÃO PREDIAL E LIMPEZA · SERVIÇOS / GRAVAÇÃO · TECNOLOGIA |
| CUSTO / TRANSPORTE / LOGÍSTICA (`UF_CRM_32_1760882954320`) | lista |  |  | TRANSPORTADORAS · MOTORISTAS - APLICATIVO · MOTORISTAS - TERCEIRIZADOS |
| BANCO / CONTA / PAGAMENTO (`UF_CRM_32_1759511653826`) | lista |  |  | INTER / BRASIL MARCAS · INTER - JOÃO ROSA · INTER - JOAQUIM ROSA · SICOOB - BRASIL MARCAS · SICOOB - JOÃO ROSA · SICOOB - JOAQUIM ROSA · ASAAS - BRASIL MARCAS · ASAAS - JOÃO ROSA · ASAAS - JOAQUIM ROSA · CELCOIN - BRASIL MARCAS · CELCOIN - JOÃO ROSA · CELCOIN - JOAQUIM ROSA · TRANSFEERA - BRASIL MARCAS · TRANSFEERA - JOÃO ROSA · TRANSFEERA - JOAQUIM ROSA |
| COMPROVANTE / PAGAMENTO (`UF_CRM_32_1759326375013`) | arquivo |  |  |  |
| Nº PEDIDO / FORNECEDOR (`UF_CRM_32_1759331027448`) | texto |  |  |  |
| Nº NOTA FISCAL / FORNECEDOR (`UF_CRM_32_1759438672008`) | texto |  |  |  |
| PAGAMENTO / PEDIDO / PERCENTUAL % (`UF_CRM_32_1759586604499`) | lista |  |  | PAGAMENTO / TOTAL · PAGAMENTO / PARCIAL / ENTRADA 50% · PAGAMENTO / PARCIAL / RESTANTE 50% · PAGAMENTO / PARCIAL / FRACIONADO |
| ORIGEM / CONTA / PAGAMENTO (`UF_CRM_32_1760611515829`) | lista |  |  | FOLHA PAGAMENTO / COLABORADORES · VALES / COLABORADORES · REMUNERAÇÃO VARIÁVEL / COLABORADORES · VALE TRANSPORTE / COLABORADORES · VALE ALIMENTAÇÃO / COLABORADORES · IMPOSTOS / TRIBUTOS · PREMIAÇÃO / BÔNUS / COLABORADORES · FORNECEDORES / GRAVAÇÃO · FORNECEDORES / MOTORISTAS / APLICATIVO · FORNECEDORES / REVENDA · FORNECEDORES / SUPRIMENTOS · FORNECEDORES / TRANSPORTADORAS · ÁGUA E ESGOTO · TELEFONIA · ENERGIA ELÉTRICA · HONORÁRIO / CONTABILIDADE · HONORÁRIO / ADVOCACIA · CAFÉ E LANCHE / COLABORADORES · BÔNUS / MOTORISTA / APLICATIVO · MATERIAL / LIMPEZA E CONSERVAÇÃO · MATERIAL / ESCRITÓRIO · FORNECEDORES / EMBALAGEM · DESPESAS / VIAGEM / HOSPEDAGEM · ALUGUEL / IMÓVEIS · INTERNET · MENSALIDADE / SOFWARES · INTELIGÊNCIA ARTIFICIAL · ANÚNCIO / GOOGLE · DOMÍNIOS / REGISTRO BR · REGISTRO DE MARCAS · SERVIÇOS TERCEIRIZADO / TECNOLOGIA · IMPOSTO / ICMS · ANÚNCIO / GUIA FREESHOP · MANUTENÇÃO / SITE · MENSALIDADE / HOSPEDAGEM / VPS |
| MATRIZ x FILIAL (`UF_CRM_32_1760613704448`) | lista |  |  | MATRIZ · FILIAL |
| DATA / VENCIMENTO / BOLETO (`UF_CRM_32_1760618200052`) | data |  |  |  |
| ARQUIVO / BOLETO (`UF_CRM_32_1760618361716`) | arquivo |  |  |  |
| CNPJ / CPF / BENEFICIÁRIO (`UF_CRM_32_1760619005628`) | texto |  |  |  |
| NOSSO NÚMERO / BOLETO (`UF_CRM_32_1760619171612`) | texto |  |  |  |
| AGÊNCIA / CÓDIGO / BENEFICIÁRIO (`UF_CRM_32_1760619238860`) | texto |  |  |  |
| NÚMERO / DOCUMENTO / BOLETO (`UF_CRM_32_1760619350702`) | texto |  |  |  |
| LINHA / DIGITÁVEL / BOLETO (`UF_CRM_32_1760787257`) | texto |  |  |  |
| NOME / BENEFICIÁRIO (`UF_CRM_32_1760787353`) | texto |  |  |  |
| DATA / EMISSÃO / CTE (`UF_CRM_32_1760789020`) | data e hora |  |  |  |
| Nº NF / PROMO BRINDES (`UF_CRM_32_1760789278`) | texto |  |  |  |
| REEMBOLSO (`UF_CRM_32_1760827915185`) | lista |  |  | SIM · NÃO |
| ARQUIVO / REEMBOLSO (`UF_CRM_32_1760827945240`) | arquivo |  |  |  |
| SOLICITANTE / REEMBOLSO (`UF_CRM_32_1760828665`) | colaborador |  |  |  |
| GASTOS / PESSOAL (`UF_CRM_32_1760879297288`) | lista |  |  | SALÁRIO - COLABORADOR · VALE - COLABORADOR · PREMIAÇÃO - ESFORÇO - EXTRAORDINÁRIO - COLABORADOR · EMPRÉSTIMO - COLABORADOR · VALE - TRANSPORTE - COLABORADOR · VALE - REFEIÇÃO - COLABORADOR · FÉRIAS - COLABORADOR · 13º SALÁRIO - COLABORADOR - 1ª PARCELA · 13º SALÁRIO - COLABORADOR - 2ª PARCELA · RESCISÃO - ACERTO - COLABORADOR |
| OBSERVAÇÕES / SOLICITAÇÃO / PAG (`UF_CRM_32_1760882595215`) | texto |  |  |  |
| AQUISIÇÃO / PRODUTOS / MERCADORIA (`UF_CRM_32_1760890025342`) | lista |  |  | AQUISIÇÃO - MERCADORIAS - REVENDA · AQUISIÇÃO - EMBALAGENS · AQUISIÇÃO - INSUMOS - PRODUÇÃO |
| SALÁRIO / MÊS (`UF_CRM_32_1761571638441`) | lista |  |  | JANEIRO - 2026 · FEVEREIRO - 2026 · MARÇO - 2026 · ABRIL - 2026 · MAIO - 2026 · JUNHO - 2026 · JULHO - 2026 · AGOSTO - 2026 · SETEMBRO - 2026 · OUTUBRO - 2026 · NOVEMBRO - 2026 · DEZEMBRO - 2026 |
| DATA/HORA / REALIZAÇÃO / PAGAMENTO (`UF_CRM_32_1761571759465`) | data e hora |  |  |  |
| MOTIVO / PAG / NÃO AUTORIZADO (`UF_CRM_32_1762895469`) | lista |  |  | RISCO - DUPLICIDADE - PAGAMENTO · INCONSISTÊNCIA - INFORMAÇÕES · PAGAMENTO - JÁ REALIZADO |
| PAGAMENTO / PIX / ERRO (`UF_CRM_32_1764174288177`) | lista |  |  | CHAVE PIX INCORRETA · SALDO INSUFICIENTE · VALOR ACIMA DO LIMITE DO PIX · PIX FORA DO AR · ENTRAR EM CONTATO COM O SUPORTE DO BANCO |
| TIPO PAGAMENTO / LOG (`UF_CRM_32_1766340253`) | lista |  |  | BÔNUS / MOTORISTA DE APLICATIVO · FRETE / TRANSPORTADORA · FRETE/CORRIDA / MOTORISTA TERCEIRIZADO · BÔNUS / FUNCIONÁRIO DA TRANSPORTADORA |
| LALAMOVE (`UF_CRM_32_1766340756`) | vínculo CRM |  |  | DYNAMIC_1690 |
| COLETAS / LOG (`UF_CRM_32_1766340787`) | vínculo CRM |  |  | DYNAMIC_1222 |
| ENTREGAS / LOG (`UF_CRM_32_1766340822`) | vínculo CRM |  |  | DYNAMIC_1234 |
| ORDEM / COMPRA (`UF_CRM_32_1766836110`) | vínculo CRM |  |  | DYNAMIC_2216 |
| PIX VALIDADO (`UF_CRM_32_1766836895`) | lista |  |  | SIM |
| QUANTIDADE / PEDIDO (`UF_CRM_32_1766837493`) | texto |  |  |  |
| QUANTIDADE / AJUSTADA (+) (`UF_CRM_32_1766837538`) | texto |  |  |  |
| VALOR / UNITÁRIO (`UF_CRM_32_1766837623`) | dinheiro |  |  |  |
| VALOR / TOTAL (`UF_CRM_32_1766837655`) | dinheiro |  |  |  |
| NEGÓCIO (`UF_CRM_32_1769194122`) | vínculo CRM |  |  | DEAL |
| #AUTOMAÇÃO / IDCARD ORIGINAL (`UF_CRM_32_1769194392`) | texto |  |  |  |
| #AUTOMAÇÃO / IDORDEMCOMPRAS (`UF_CRM_32_1770554810`) | texto |  |  |  |
| #AUTOMAÇÃO / PAGREALIZADO (`UF_CRM_32_1770558658`) | sim/não |  |  |  |
| CONTATOS / FORNECEDOR (`UF_CRM_32_1770560513`) | vínculo CRM |  |  | CONTACT |
| #AUTOMAÇÃO / TIPO PAGAMENTO (`UF_CRM_32_1770727615`) | lista |  |  | FORNECEDOR · VALE · SALARIO |
| ENVIAR / PEDIDO / FORNECEDOR (`UF_CRM_32_1770750399`) | lista |  | sim | WHATSAPP · E-MAIL |
| #AUTOMACAO / COLABORADOR (`UF_CRM_32_1770926487`) | colaborador |  |  |  |
| #ASAAS / TRANSFER ID (`UF_CRM_32_ASAAS_TRF_ID`) | texto |  |  |  |
| #ASAAS / BILL ID (`UF_CRM_32_ASAAS_BILL_ID`) | texto |  |  |  |
| #ASAAS / COMPROVANTE (`UF_CRM_32_ASAAS_RECPT`) | link |  |  |  |
| #ASAAS / STATUS (`UF_CRM_32_ASAAS_STATUS`) | texto |  |  |  |
| #ASAAS / TAXA R$ (`UF_CRM_32_ASAAS_FEE`) | número decimal |  |  |  |
| #AUTOMAÇÃO / APROVAÇÃOPAGAMENTO (`UF_CRM_32_1778331277`) | sim/não |  |  |  |
| ACRÉSCIMO (`UF_CRM_276_1759093556009`) | dinheiro |  |  |  |
| AGENDAMENTO / PEDIDO / FUTURO (`UF_CRM_276_1759416072724`) | data e hora |  |  |  |
| EMPRESAS (CLIENTES) (`UF_CRM_PARENT_ID_1316`) | vínculo CRM |  |  | LEAD |
| ID COTAÇÃO / PEDIDO (`UF_CRM_276_1758655595`) | texto |  |  |  |
| NÚMERO PEDIDOS (`UF_CRM_276_1759147135858`) | número decimal |  |  |  |
| SOLICITANTE (`UF_CRM_276_1759345725`) | colaborador |  |  |  |
| TRANSPORTADORAS (`UF_CRM_PARENT_ID_1324`) | vínculo CRM |  |  | LEAD |

### Créditos | Fornecedores (1752) — 6 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| ORDEM / COMPRA (`UF_CRM_290_1770999136`) | vínculo CRM |  |  | DYNAMIC_2216 |
| FORNECEDOR (`UF_CRM_290_1770999239`) | vínculo CRM |  |  | COMPANY |
| QDE. ÍTENS / PEDIDO (`UF_CRM_290_1770999317674`) | número decimal |  |  |  |
| QDE. ÍTENS / COMPRO (`UF_CRM_290_1770999334985`) | número decimal |  |  |  |
| QTD ITENS / DEVOLUÇÃO (`UF_CRM_290_1770999368609`) | número decimal |  |  |  |
| VALOR / UNITARIO (`UF_CRM_290_1771009541256`) | número decimal |  |  |  |

### Contas a Pagar | Futuro (1878) — 35 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| AQUISIÇÃO / PRODUTOS / MERCADORIA (`UF_CRM_344_1761163491`) | lista |  |  | AQUISIÇÃO - MERCADORIAS - REVENDA · AQUISIÇÃO - EMBALAGENS · AQUISIÇÃO - INSUMOS - PRODUÇÃO |
| CENTRO / CUSTO (`UF_CRM_344_1761163609`) | lista |  |  | AQUISIÇÃO - PRODUTOS - MERCADORIAS · GASTOS - PESSOAL · TRANSPORTE - LOGÍSTICA · DESPESAS - OPERACIONAIS · DESPESAS - ADMINISTRATIVAS · MANUTENÇÃO PREDIAL E LIMPEZA · SERVIÇOS - GRAVAÇÃO · TECNOLOGIA |
| NEGÓCIO / PEDIDO (`UF_CRM_344_1761163716`) | vínculo CRM |  |  | DEAL |
| Nº PEDIDO / FORNECEDOR (`UF_CRM_344_1761163784`) | texto |  |  |  |
| TICKET / PEDIDO / ÍTEM (`UF_CRM_344_1761163838`) | texto |  |  |  |
| VALOR / TOTAL / PAGAR (`UF_CRM_344_1761163872`) | dinheiro |  |  |  |
| VALOR / PAGO (`UF_CRM_344_1761164321`) | dinheiro |  |  |  |
| DATA/HORA / PAGAMENTO / REALIZADO (`UF_CRM_344_1761164375`) | data e hora |  |  |  |
| RESTANTE / PAGAR (`UF_CRM_344_1761164476`) | dinheiro |  |  |  |
| FORNECEDOR / CREDOR (`UF_CRM_344_1761165059`) | vínculo CRM |  |  | COMPANY |
| FORMA / PAGAMENTO (`UF_CRM_344_1761220442`) | lista |  |  | PIX - TRANSFERÊNCIA · BOLETO - BANCÁRIO · CARTÃO - CRÉDITO · DÉBITO - CONTA |
| DATA / VENCIMENTO / PAGAMENTO / RECORRENTE (`UF_CRM_344_1761228754`) | data |  |  |  |
| TIPO / CONTA (`UF_CRM_344_1761240162`) | lista |  |  | CUSTO · DESPESA |
| ORIGEM / CONTA (`UF_CRM_344_1761240316`) | lista |  |  | ALUGUEL - IMÓVEIS · ENERGIA - ELÉTRICA · ÁGUA - ESGOTO · TELEFONIA · INTERNET · MENSALIDADE - SOFWARES · INTELIGÊNCIA - ARTIFICIAL · ANÚNCIO - GOOGLE · DOMÍNIOS - REGISTRO BR · REGISTRO - MARCAS · SERVIÇOS - FREE LANCE - TECNOLOGIA · CAFÉ E LANCHE · LIMPEZA E CONSERVAÇÃO · MANUTENÇÃO - PREDIAL · MANUTENÇÃO - MÁQUINAS E EQUIPAMENTOS · AQUISIÇÃO - MÁQUINAS E EQUIPAMENTOS · TINTAS E SOLVENTES · IMPOSTO - FGTS · IMPOSTO - INSS · IMPOSTO - MEI · IMPOSTO - SIMPLES NACIONAL · IMPOSTO - SUBSTITUIÇÃO TRIBUTÁRIA · IMPOSTO - ICMS · ANÚNCIO - GUIA FREESHOP · MANUTENÇÃO - SITE · MENSALIDADE - HOSPEDAGEM - VPS · FRETE - TRANSPORTADORA · FRETE - TERCEIRIZADO · MOTOBOY E MOTORISTAS - APLICATIVO · HONORÁRIO - ADVOCACIA · HONORÁRIO - CONTABILIDADE · MATERIAL DE ESCRITÓRIO |
| FAVORECIDO (`UF_CRM_344_1761241931`) | texto |  |  |  |
| DATA / VENCIMENTO / CONTA (`UF_CRM_344_1761242905`) | data |  |  |  |
| MATRIZ x FILIAL (`UF_CRM_344_1761243363`) | lista |  |  | MATRIZ · FILIAL |
| AGÊNCIA / CÓDIGO / BENEFICIÁRIO (`UF_CRM_344_1761243420`) | texto |  |  |  |
| ARQUIVO / BOLETO (`UF_CRM_344_1761243462`) | arquivo |  |  |  |
| BANCO / CONTA / PAGAMENTO / OBRIGATÓRIO (`UF_CRM_344_1761243521`) | lista |  |  | INTER - BRASIL MARCAS · INTER - JOAQUIM ROSA · INTER - JOÃO ROSA · SICOOB - BRASIL MARCAS · SICOOB - JOÃO ROSA · SICOOB - JOAQUIM ROSA · ASAAS - BRASIL MARCAS · ASAAS - JOAQUIM ROSA · ASAAS - JOÃO ROSA |
| CHAVE / PIX / FAVORECIDO (`UF_CRM_344_1761243856`) | texto |  |  |  |
| CNPJ / CPF / BENEFICIÁRIO (`UF_CRM_344_1761243895`) | texto |  |  |  |
| CTE / TRANSPORTADORA (`UF_CRM_344_1761243927`) | texto |  |  |  |
| DATA / EMISSÃO / CTE (`UF_CRM_344_1761243951`) | data |  |  |  |
| Nº NF / PROMO BRINDES (`UF_CRM_344_1761244154`) | texto |  |  |  |
| Nº NOTA FISCAL / FORNECEDOR (`UF_CRM_344_1761244178`) | texto |  |  |  |
| NOME / BENEFICIÁRIO (`UF_CRM_344_1761244206`) | texto |  |  |  |
| NOSSO NÚMERO / BOLETO (`UF_CRM_344_1761244221`) | texto |  |  |  |
| NÚMERO / DOCUMENTO / BOLETO (`UF_CRM_344_1761244257`) | texto |  |  |  |
| OBSERVAÇÕES / SOLICITAÇÃO / PAGAMENTO (`UF_CRM_344_1761244281`) | texto |  |  |  |
| PADRÃO / PAGAMENTO (`UF_CRM_344_1761244580`) | lista |  |  | NORMAL · RECORRENTE · ALEATÓRIO |
| TIPO / CHAVE / PIX (`UF_CRM_344_1761244720`) | lista |  |  | CNPJ · CPF · CELULAR · E-MAIL · ALEATÓRIA · QR CODE |
| PAGAMENTO / PEDIDO / PERCENTUAL % (`UF_CRM_344_1761734626`) | lista |  |  | PAGAMENTO - TOTAL - QUITAÇÃO · PAGAMENTO - PARCIAL - ENTRADA 50% · PAGAMENTO - PARCIAL - RESTANTE 50% · PAGAMENTO - PARCIAL - FRACIONADO |
| STATUS / FATURAMENTO / CP / FUTURAS (`UF_CRM_344_1761742803`) | lista |  |  | DÉBITO - CRIADO · DÉBITO - CRIADO - BOLETO - EMITIDO · DÉBITO - CRIADO - AG - PAGAMENTO · DÉBITO - CRIADO - AG - VENCIMENTO · CONTA - PAGA - PARCIAL · CONTA - PAGA - TOTAL - QUITADA |
| DATA/HORA / CRIAÇÃO / DÉBITO (`UF_CRM_344_1761744000`) | data e hora |  |  |  |

### Gestão | Contas | Pagar (1946) — 14 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| ORIGEM / CONTA (`UF_CRM_372_1760975371270`) | lista |  |  | FORNECEDORES - REVENDA · TRANSPORTADORAS · FORNECEDORES - INSUMOS · FORNECEDORES - EMBALAGENS · FORNECEDORES - GRAVAÇÃO |
| FORMA / PAGAMENTO (`UF_CRM_372_1760975417311`) | lista |  |  | PIX - TRANSFERÊNCIA · BOLETO - BANCÁRIO |
| VALOR / TOTAL / DÉBITO (`UF_CRM_372_1760975493597`) | dinheiro |  |  |  |
| VALOR / PAGO (`UF_CRM_372_1760975525621`) | dinheiro |  |  |  |
| VALOR / RESTANTE (-) (`UF_CRM_372_1760975585726`) | dinheiro |  |  |  |
| DATA/HORA / PAGAMENTO (`UF_CRM_372_1760975663334`) | data e hora |  |  |  |
| VALOR / PAGAMENTO (`UF_CRM_372_1760975699502`) | dinheiro |  |  |  |
| COMPROVANTE / PAGAMENTO (`UF_CRM_372_1760975725294`) | arquivo |  |  |  |
| Nova data (`UF_CRM_372_1760975867447`) | data e hora |  |  |  |
| VALOR / PAGAMENTO / 02 (`UF_CRM_372_1760975903830`) | dinheiro |  |  |  |
|  COMPROVANTE / PAGAMENTO / 02 (`UF_CRM_372_1760975921486`) | arquivo |  |  |  |
| DATA/HORA / PAGAMENTO / 02 (`UF_CRM_372_1760975966719`) | data e hora |  |  |  |
| VALOR / PAGAMENTO / 03 (`UF_CRM_372_1760976050727`) | dinheiro |  |  |  |
|  COMPROVANTE / PAGAMENTO / 03 (`UF_CRM_372_1760976067272`) | arquivo |  |  |  |

### Contas a Pagar Exemplo (2268) — 0 campos

_Sem campos personalizados._

### Auditoria | Saídas (1140) — 0 campos

_Sem campos personalizados._

### Boleto Bancário (1238) — 46 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| NF / FATURAMENTO (`UF_CRM_68_1758224682714`) | arquivo |  |  |  |
| RAZÃO SOCIAL  (`UF_CRM_68_1758654142312`) | texto |  |  |  |
| CNPJ (`UF_CRM_68_1758654164688`) | texto |  |  |  |
| CEP (`UF_CRM_68_1758654214855`) | texto |  |  |  |
| ENDEREÇO (`UF_CRM_68_1758654232215`) | texto |  |  |  |
| CIDADE (`UF_CRM_68_1758654245783`) | texto |  |  |  |
| ESTADO (`UF_CRM_68_1758654257367`) | texto |  |  |  |
| NEGÓCIO (`UF_CRM_68_1759444742`) | vínculo CRM |  |  | DEAL |
| BANCO / CONTA / FATURAMENTO (`UF_CRM_68_1759445694037`) | lista |  |  | INTER - JOÃO ROSA · INTER - JOAQUIM ROSA · INTER - BRASIL MARCAS · SICOOB - JOÃO ROSA · SICOOB - JOAQUIM ROSA · SICOOB - BRASIL MARCAS · ASAAS - JOÃO ROSA · ASAAS - JOAQUIM ROSA · ASAAS - BRASIL MARCAS · INFINITY PAY · CELCOIN · TRANSFEERA · BINANCE |
| PARCELA 01 (`UF_CRM_68_1759445776701`) | data |  |  |  |
| VALOR R$ (`UF_CRM_68_1759445807100`) | dinheiro |  |  |  |
| VALOR / DESCONTO (`UF_CRM_68_1759445928956`) | dinheiro |  |  |  |
| VENCIMENTO / BOLETO (`UF_CRM_68_1759445944396`) | data |  |  |  |
| QUANTIDADE PARCELAS (`UF_CRM_68_1759446048366`) | lista |  |  | 01 · 02 · 03 · 04 · 05 · 06 · 07 |
| NF / FATURAMENTO (`UF_CRM_68_1762944457`) | vínculo CRM |  |  | DYNAMIC_1474 |
| PRAZO / PAGAMENTO (`UF_CRM_68_1762944543`) | lista |  |  | 21 DIAS - APARTIR DA ENTREGA DO PEDIDO · 28 DIAS - APARTIR DA ENTREGA DO PEDIDO · 50% ENTRADA / 50% APÓS A ENTREGA DO PEDIDO |
| VALOR / TOTAL / NEGÓCIO (`UF_CRM_68_1762944615`) | dinheiro |  |  |  |
| VALOR / ÍTENS / ENTREGUES (`UF_CRM_68_1762944667`) | dinheiro |  |  |  |
| VALOR / TOTAL / FATURADO (`UF_CRM_68_1762944717`) | dinheiro |  |  |  |
| VALOR / FRETE PRÉ NEGOCIADO (`UF_CRM_68_1762944861`) | dinheiro |  |  |  |
| VALOR / FRETE / FOB (`UF_CRM_68_1762945170`) | dinheiro |  |  |  |
| DATA / VENCIMENTO / 1ª PARCELA (`UF_CRM_68_1762947867`) | data |  |  |  |
| PRAZO / ENTRE / PARCELAS (`UF_CRM_68_1762948072`) | lista |  |  | 10 DIAS · 15 DIAS · 21 DIAS · 28 DIAS · 30 DIAS · 45 DIAS |
| VALOR / PARCELA / BOLETO (`UF_CRM_68_1762949250`) | dinheiro |  |  |  |
| NÚMERO / CLIENTE / SICOOB (`UF_CRM_68_1762950555`) | texto |  |  |  |
| CÓDIGO / MODALIDADE / SICOOB (`UF_CRM_68_1762950646`) | lista |  |  | 1 - SIMPLES COM REGISTRO |
| NÚMERO / CONTA CORRENTE / SICOOB (`UF_CRM_68_1762950766`) | texto |  |  |  |
| CÓDIGO / ESPECIAL / DOCUMENTO / SICOOB (`UF_CRM_68_1762950858`) | lista |  |  | NF - NOTA FISCAL |
| DATA / EMISSÃO / BOLETO / SICOOB (`UF_CRM_68_1762950943`) | data |  |  |  |
| NOSSO NÚMERO / SICOOB (`UF_CRM_68_1762950995`) | texto |  |  |  |
| SEU NÚMERO / SICOOB (`UF_CRM_68_1762951036`) | texto |  |  |  |
| IDENTIFICAÇÃO / BOLETO / EMPRESA / SICOOB (`UF_CRM_68_1762951081`) | texto |  |  |  |
| IDENTIFICAÇÃO / EMISSÃO / BOLETO / SICOOB (`UF_CRM_68_1762951154`) | lista |  |  | 1 - BANCO - EMITE · 2 - CLIENTE - EMITE |
| IDENTIFICAÇÃO / DISTRIBUIÇÃO / BOLETO / SICOOB (`UF_CRM_68_1762951224`) | lista |  |  | 1 - BANCO - DISTRIBUI · 2 - CLIENTE - DISTRIBUI |
| DATA / LIMITE / PAGAMENTO / BOLETO (`UF_CRM_68_1763142017`) | data |  |  |  |
| DATA/HORA / EMISSÃO / BOLETOS (`UF_CRM_68_1763146178`) | data e hora |  |  |  |
| DATA/HORA / QUITAÇÃO / BOLETO (`UF_CRM_68_1763207308`) | data e hora |  |  |  |
| COMPROVANTE / QUITAÇÃO / BOLETO (`UF_CRM_68_1763207786`) | arquivo |  |  |  |
| TIPO / QUITAÇÃO / BOLETO (`UF_CRM_68_1763209808`) | lista |  |  | AUTOMÁTICA · BAIXA - MANUAL |
| PARCELA (`UF_CRM_68_1763210346`) | lista |  |  | PARCELA - 1/1 · PARCELA - 1/2 · PARCELA - 1/3 · PARCELA - 1/4 · PARCELA - 1/5 · PARCELA - 1/6 |
| ARQUIVO / BOLETOS / EMITIDOS (`UF_CRM_68_1764010627`) | arquivo |  | sim |  |
| ERRO EMISSÃO DE BOLETO (`UF_CRM_68_1764757886500`) | lista |  |  | ERRO NOME SACADOR |
| #ASAAS / PAYMENT ID (`UF_CRM_68_ASAAS_PAY_ID`) | texto |  |  |  |
| #ASAAS / LINK PAGAMENTO (`UF_CRM_68_ASAAS_INV_URL`) | link |  |  |  |
| #ASAAS / PIX COPIA COLA (`UF_CRM_68_ASAAS_PIX_PL`) | texto |  |  |  |
| #ASAAS / STATUS (`UF_CRM_68_ASAAS_STATUS`) | texto |  |  |  |

### PIX e Transferências (1242) — 1 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| NOTA FISCAL (`UF_CRM_70_1758224644040`) | arquivo |  |  |  |

### Auditoria | Entradas (1428) — 0 campos

_Sem campos personalizados._

### NF | Simples Remessa (1470) — 24 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| NEGOCIO (`UF_CRM_178_1775222762`) | vínculo CRM |  |  | DEAL |
| ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO? (`UF_CRM_178_1775236147`) | lista |  |  | SIM · NÃO |
| CNPJ (`UF_CRM_178_1775236316`) | texto |  |  |  |
| RAZÃO SOCIAL (`UF_CRM_178_1775236327`) | texto |  |  |  |
| INSCRIÇÃO ESTADUAL (`UF_CRM_178_1775236338`) | texto |  |  |  |
| ENDEREÇO (`UF_CRM_178_1775236410`) | texto |  |  |  |
| CEP (`UF_CRM_178_1775236422`) | texto |  |  |  |
| CIDADE (`UF_CRM_178_1775236433`) | texto |  |  |  |
| ESTADO (`UF_CRM_178_1775236442`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD EXPSAIDA (`UF_CRM_178_1775402493`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD ACOMLOG (`UF_CRM_178_1775408934`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD COTLOG (`UF_CRM_178_1775410746`) | texto |  |  |  |
| ETIQUETA / TRANSPORTE (`UF_CRM_178_1775909603`) | arquivo |  |  |  |
| #AUTOMAÇÃO / NOTA EMITIDA? (`UF_CRM_178_1776164040`) | sim/não |  |  |  |
| #AUTOMAÇÃO / NOTAFISCAL (`UF_CRM_178_1777315285`) | texto |  |  |  |
| BLING / PARA EMITIR NOTA  (`UF_CRM_180_1757954528`) | lista |  |  | BRASIL MARCAS |
| NATUREZA DA OPERAÇÃO (`UF_CRM_180_1757954360`) | lista |  |  | SIMPLES REMESSA |
| NOTA FISCAL (`UF_CRM_180_1758313080`) | arquivo |  |  |  |
| PESO BRUTO / VOLUMES (`UF_CRM_180_1758070735`) | número decimal |  |  |  |
| PESO LIQUIDO / VOLUMES (`UF_CRM_180_1758070762`) | número decimal |  |  |  |
| TIPO DE FRETE (`UF_CRM_180_1772029634`) | lista |  |  | CIF / FRETE GRÁTIS · FOB / FRETE REPASSADO AO CLIENTE · PROPRIO |
| TRANSPORTADORA (`UF_CRM_180_1772028928`) | vínculo CRM |  |  | COMPANY |
| VALOR FRETE / TRANSPORTADORA (`UF_CRM_180_1757956672`) | dinheiro |  |  |  |
| VOLUMES (`UF_CRM_180_1758070681`) | número decimal |  |  |  |

### NF | Faturamento (1474) — 28 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| #AUTOMAÇÃO / IDCARD EXPSAIDA (`UF_CRM_180_1775402505`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD COTLOG (`UF_CRM_180_1775410775`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD ACOMLOG (`UF_CRM_180_1775410951`) | texto |  |  |  |
| BLING / FATURAMENTO (`UF_CRM_180_1757954528`) | lista |  |  | BRASIL MARCAS · JOAO BATISTA · JOAQUIM ATAIDES |
| CEP (`UF_CRM_178_1775236422`) | texto |  |  |  |
| CIDADE (`UF_CRM_178_1775236433`) | texto |  |  |  |
| CNPJ (`UF_CRM_178_1775236316`) | texto |  |  |  |
| ENDEREÇO (`UF_CRM_178_1775236410`) | texto |  |  |  |
| ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO? (`UF_CRM_178_1775236147`) | lista |  |  | SIM · NÃO |
| ESTADO (`UF_CRM_178_1775236442`) | texto |  |  |  |
| EXPEDIÇÃO / SAÍDAS (`UF_CRM_PARENT_ID_1506`) | vínculo CRM |  |  | LEAD |
| INSCRIÇÃO ESTADUAL (`UF_CRM_178_1775236338`) | texto |  |  |  |
| NATUREZA DA OPERAÇÃO (`UF_CRM_180_1757954360`) | lista |  |  | VENDAS DE MERCADORIAS DENTRO DO ESTADO · VENDAS DE MERCADORIAS FORA DO ESTADO |
| NEGOCIO (`UF_CRM_178_1775222762`) | vínculo CRM |  |  | DEAL |
| NOTA FISCAL (`UF_CRM_180_1758313080`) | arquivo |  |  |  |
| PESO BRUTO / VOLUMES (`UF_CRM_180_1758070735`) | número decimal |  |  |  |
| PESO LIQUIDO / VOLUMES (`UF_CRM_180_1758070762`) | número decimal |  |  |  |
| RAZÃO SOCIAL (`UF_CRM_178_1775236327`) | texto |  |  |  |
| TIPO DE FRETE (`UF_CRM_180_1772029634`) | lista |  |  | CIF / FRETE GRÁTIS · FOB / FRETE REPASSADO AO CLIENTE · PROPRIO |
| TRANSPORTADORA (`UF_CRM_180_1772028928`) | vínculo CRM |  |  | COMPANY |
| VALOR FRETE / TRANSPORTADORA (`UF_CRM_180_1757956672`) | dinheiro |  |  |  |
| VOLUMES (`UF_CRM_180_1758070681`) | número decimal |  |  |  |
| #AUTOMAÇÃO / IDCARD ACOMLOG (`UF_CRM_178_1775408934`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD COTLOG (`UF_CRM_178_1775410746`) | texto |  |  |  |
| #AUTOMAÇÃO / IDCARD EXPSAIDA (`UF_CRM_178_1775402493`) | texto |  |  |  |
| ETIQUETA / TRANSPORTE (`UF_CRM_178_1775909603`) | arquivo |  |  |  |
| Negócio (`UF_CRM_PARENT_ID_2`) | vínculo CRM |  |  | LEAD |
| #AUTOMAÇÃO / NOTA EMITIDA? (`UF_CRM_178_1776164040`) | sim/não |  |  |  |

### Contas a Receber (1674) — 14 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| NF / FATURAMENTO (`UF_CRM_268_1758224546953`) | arquivo |  |  |  |
| DATA / PEDIDO / NEGÓCIO (`UF_CRM_268_1761863807`) | data |  |  |  |
| EMPRESA (`UF_CRM_268_1761863907`) | vínculo CRM |  |  | COMPANY |
| NEGÓCIO (`UF_CRM_268_1761863943`) | vínculo CRM |  |  | DEAL |
| FORMA / PAGAMENTO (`UF_CRM_268_1761864032`) | lista |  |  | PIX - TRANSFERÊNCIA BANCÁRIA · BOLETO - BANCÁRIO |
| PRAZO / PAGAMENTO (`UF_CRM_268_1761864204`) | lista |  |  | 21 DIAS - APARTIR DA ENTREGA DO PEDIDO · 28 DIAS - APARTIR DA ENTREGA DO PEDIDO · 50% ENTRADA / 50% APÓS A ENTREGA DO PEDIDO |
| VALOR / FRETE PRÉ NEGOCIADO (`UF_CRM_268_1761864274`) | dinheiro |  |  |  |
| VALOR / TOTAL / NEGÓCIO (`UF_CRM_268_1761864301`) | dinheiro |  |  |  |
| VALOR / ÍTENS / ENTREGUES (`UF_CRM_268_1761864334`) | dinheiro |  |  |  |
| NF / FATURAMENTO (`UF_CRM_268_1761864382`) | vínculo CRM |  | sim | DYNAMIC_1474 |
| NF / SIMPLES REMESSA (`UF_CRM_268_1761864462`) | vínculo CRM |  | sim | DYNAMIC_1470 |
| VENDEDOR / CLOSER (`UF_CRM_268_1762120570`) | colaborador |  |  |  |
| DATA/HORA / ENTREGA / PEDIDO (`UF_CRM_268_1762120753`) | data e hora |  |  |  |
| VALOR / TOTAL / FATURADO (`UF_CRM_268_1762944754`) | dinheiro |  |  |  |

### Contas | Bancárias (2002) — 0 campos

_Sem campos personalizados._

### Centro | Custos (1246) — 1 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| DESPESAS - ADMINISTRATIVAS (`UF_CRM_72_1760830940097`) | lista |  |  | ALUGUEL · ENERGIA ELÉTRICA · TELEFONIA - INTERNET · ÁGUA - SANEAMENTO |

### Plano de Contas (1338) — 2 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| IMPOSTOS (`UF_CRM_116_1759175726883`) | lista |  |  | INSS · FGTS · SIMPLES NACIONAL |
| IMPOSTOS (`UF_CRM_116_1759175850506`) | lista |  |  | INSS · FGTS · SIMPLES NACIONAL |

### Conciliação | Bancária (1432) — 18 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| DATA - TRANSAÇÃO (`UF_CRM_162_1761046387`) | data |  |  |  |
| VALOR - TRANSAÇÃO (`UF_CRM_162_1761046451`) | dinheiro |  |  |  |
| TIPO - TRANSAÇÃO (`UF_CRM_162_1761046480`) | lista |  |  | CRÉDITO - RECEBIMENTO · DÉBITO - PAGAMENTO |
| STATUS - CONCILIAÇÃO (`UF_CRM_162_1761046597`) | lista |  |  | CONCILIADO - AUDITADO · NÃO CONCILIADO · EM ANÁLISE · PENDÊNCIA |
| CÓDIGO - REFERÊNCIA - BANCÁRIA (`UF_CRM_162_1761046754`) | texto |  |  |  |
| BANCO - CONTA - CONCILIAÇÃO (`UF_CRM_162_1761052819`) | lista |  |  | INTER - BRASIL MARCAS · INTER - JOÃO ROSA · INTER - JOAQUIM ROSA · SICOOB - BRASIL MARCAS · SICOOB - JOÃO ROSA · SICOOB - JOAQUIM ROSA · ASAAS - BRASIL MARCAS · ASAAS - JOÃO ROSA · ASAAS - JOAQUIM ROSA |
| CRÉDITO - RECEBIMENTO (`UF_CRM_162_1761055976`) | lista |  |  | CRÉDITO - PIX - RECEBIDO · CRÉDITO - BOLETO - RECEBIDO · CRÉDITO - ESTORNO - PIX · TRANSFERÊNCIA - ENTRE CONTAS - ENTRADA (+) · CRÉDITO - TRANSF.CONTAS - INTERCREDIS · CRÉDITO - TED |
| DÉBITO - PAGAMENTO (`UF_CRM_162_1761056326`) | lista |  |  | PAGAMENTO - BOLETO · PAGAMENTO - PIX · TRANSFERÊNCIA - ENTRE CONTAS - SAÍDA (-) · CARTÃO - DÉBITO · PAGAMENTO - FATURA - CARTÃO CRÉDITO · TARIFA - COBRANÇA - BANCÁRIA · SAQUE EM DINHEIRO · DÉBITO - TRANSF.CONTAS - INTERCREDIS · TARIFAS - BANCÁRIAS · JUROS - BANCO |
| CENTRO - CUSTO (`UF_CRM_162_1761058082`) | lista |  |  | AQUISIÇÃO - MERCADORIAS - REVENDA · GASTOS - PESSOAL · TRANSPORTE - LOGÍSTICA · DESPESAS - OPERACIONAIS · DESPESAS - ADMINISTRATIVAS · MANUTENÇÃO PREDIAL E LIMPEZA · SERVIÇOS - GRAVAÇÃO · IMPOSTOS - TRIBUTOS · AQUISIÇÃO - EMBALAGENS · AQUISIÇÃO - INSUMOS - PRODUÇÃO |
| TIPO - CONTA (`UF_CRM_162_1761058352`) | lista |  |  | CUSTO · DESPESA |
| FORNECEDOR / CREDOR (`UF_CRM_162_1761061197`) | vínculo CRM |  |  | COMPANY |
| CLIENTE (`UF_CRM_162_1761061303`) | vínculo CRM |  |  | COMPANY |
| NEGÓCIO - PEDIDO (`UF_CRM_162_1761061358`) | vínculo CRM |  |  | DEAL |
| CATEGORIA - TRANSAÇÃO (`UF_CRM_162_1761061481`) | lista |  |  | RECEBIMENTO - CLIENTES (+) · PAGAMENTO - FORNECEDORES - REVENDA (-) · PAGAMENTO - FORNECEDORES - INSUMO (-) · PAGAMENTO - FORNECEDORES - EMBALAGENS (-) · TARIFAS - BANCÁRIAS (-) · JUROS (-) · RETIRADA - SÓCIOS (-) · GASTOS - PESSOAL · PAGAMENTO - FORNECEDORES - TRANSPORTE (-) · PAGAMENTO - FORNECEDORES - SERVIÇOS - GRAVAÇÃO (-) |
| DATA/HORA - CONCILIAÇÃO (`UF_CRM_162_1761160546`) | data e hora |  |  |  |
| FORMA - PAGAMENTO (`UF_CRM_162_1761220599`) | lista |  |  | PIX - TRANSFERÊNCIA · BOLETO - BANCÁRIO · CARTÃO - CRÉDITO · DÉBITO - CONTA · CARTÃO - DÉBITO |
| FAVORECIDO (`UF_CRM_162_1761242202`) | texto |  |  |  |
| CATEGORIA - CONTA (`UF_CRM_162_1761245257`) | lista |  |  | MENSALIDADE - HOSPEDAGEM - VPS · MANUTENÇÃO - SITE · ANÚNCIO - GUIA - FREESHOP · IMPOSTO - ICMS · SERVIÇOS - TERCEIRIZADO - TECNOLOGIA · REGISTRO - MARCAS · DOMÍNIOS - REGISTRO BR · ANÚNCIO - GOOGLE · INTELIGÊNCIA - ARTIFICIAL · MENSALIDADE - SOFWARES · INTERNET · ALUGUEL - IMÓVEIS · DESPESAS - VIAGEM - HOSPEDAGEM · FORNECEDORES - EMBALAGEM · MATERIAL - ESCRITÓRIO · MATERIAL - LIMPEZA - CONSERVAÇÃO · BÔNUS - MOTORISTA - APLICATIVO · CAFÉ - LANCHE - COLABORADORES · HONORÁRIO - ADVOCACIA · HONORÁRIO - CONTABILIDADE · ENERGIA - ELÉTRICA · TELEFONIA · ÁGUA - ESGOTO · FORNECEDORES - TRANSPORTADORAS · FORNECEDORES - GRAVAÇÃO · MARKETING - BRINDES - CLIENTES |

### Jurídico (1782) — 0 campos

_Sem campos personalizados._

### Contabilidade (1786) — 0 campos

_Sem campos personalizados._

### Gestão | Notas Fiscais (1790) — 0 campos

_Sem campos personalizados._

### Controle | Patrimônio (1794) — 0 campos

_Sem campos personalizados._

### Fatura inteligente (31) — 100 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| WhatsApp Group Id (`UF_CRM_63E551DE69EBB`) | texto |  |  |  |
| Telegram Group Id (`UF_CRM_63E551DE8002C`) | texto |  |  |  |
| CNPJ (`UF_CRM_6898DD3E04C08`) | texto |  |  |  |
| É Repetição de Pedido? (`UF_CRM_6898DD3E17E65`) | sim/não |  |  |  |
| Motivo (`UF_CRM_6898DD3E1E72E`) | lista |  |  | Preço alto · Prazo curto · Não aprovou proposta |
| Pedido Aprovado? (`UF_CRM_6898DD3E270D4`) | sim/não |  |  |  |
| Endereço - Coleta (`UF_CRM_68B1FDD6D6EE7`) | texto |  |  |  |
| Endereço - Entrega (`UF_CRM_68B1FDD6EE4BB`) | texto |  |  |  |
| Categoria - Pedido (`UF_CRM_68B1FDD6F4138`) | lista |  | sim | DOCUMENTS · FOOD_DELIVERY · GROCERY · CLOTHING · ELECTRONICS · FURNITURE · OFFICE_ITEM · CONSTRUCTION_TOOLS · FLOWERS · E_COMMERCE · FRESH_PRODUCE · FROZEN_FOOD · PET · OTHER |
| Instruções de Manuseio - Pedido (`UF_CRM_68B1FDD71A771`) | lista |  | sim | KEEP_UPRIGHT · FRAGILE · CAREFUL_HANDLING · PROTECT_FROM_HEAT · PROTECT_FROM_COLD · PROTECT_FROM_WATER · DANGEROUS_GOODS · URGENT · REQUIRES_HELP · OTHER |
| Tipo de Serviço - Pedido (`UF_CRM_68B1FDD731178`) | lista |  |  | CAR · CARFOURH · HATCHBACK · LALAGO · LALAGOFOUR · LALAPRO · TRUCK330 · TRUCK_6H · UV_4H · UV_FIORINO · VAN · VANFOURH |
| Nome do Remetente - Pedido (`UF_CRM_68B1FDD739A44`) | texto |  |  |  |
| Celular Remetente - Pedido (`UF_CRM_68B1FDD7426CD`) | número decimal |  |  |  |
| Celular Recebedor - Pedido (`UF_CRM_68B1FDD748927`) | número inteiro |  |  |  |
| Nome do Parceiro - Pedido (`UF_CRM_68B1FDD753499`) | texto |  |  |  |
| Nome do Recebedor - Pedido (`UF_CRM_68B1FDD7597F3`) | texto |  |  |  |
| Peso aproximado - Pedido (`UF_CRM_68B1FDD761412`) | lista |  |  | LESS_THAN_3KG · 3KG_TO_5KG · 5KG_TO_10KG · 10KG_TO_15KG · 15KG_TO_20KG · 20KG_TO_25KG · 25KG_TO_30KG · 30KG_TO_40KG · 40KG_TO_50KG · 50KG_TO_60KG · 60KG+ |
| Order ID - Lalamove (`UF_CRM_68B1FDD7704B7`) | texto |  |  |  |
| Data de Agendamento - Pedido (`UF_CRM_68B1FDD7770FC`) | data e hora |  |  |  |
| Cliente - Entrega (`UF_CRM_68B1FDD77E8F7`) | vínculo CRM |  |  | COMPANY |
| Contato Responsavel pela Entrega (`UF_CRM_68B1FDD78602E`) | vínculo CRM |  |  | CONTACT |
| Novo campo (`UF_CRM_68B1FDD78D5A3`) | vínculo CRM |  |  | LEAD |
| Repetição de Pedido? (`UF_CRM_68DBC062CAC38`) | sim/não |  |  |  |
| Endereço de Entrega é o Mesmo de Faturamento? (`UF_CRM_68DBC062E8940`) | lista |  |  | Sim · Não |
| Envio Único ou Envio por Filiais? (`UF_CRM_68DBC063005D0`) | lista |  |  | Único · Filiais |
| Empresa (`UF_CRM_68DBC06308DEF`) | texto |  |  |  |
| Razão Social  (`UF_CRM_68DBC0630FA7F`) | texto |  |  |  |
| CNPJ - Empresa (`UF_CRM_68DBC06315E7F`) | texto |  |  |  |
| Inscrição Estadual (`UF_CRM_68DBC0631C691`) | texto |  |  |  |
| Numero do Pedido (`UF_CRM_68DBC06325875`) | texto |  |  |  |
| CEP - Faturamento (`UF_CRM_68DBC0632D32D`) | texto |  |  |  |
| Município - Faturamento (`UF_CRM_68DBC06336593`) | texto |  |  |  |
| Estado - Faturamento (`UF_CRM_68DBC0633ECA5`) | texto |  |  |  |
| Endereço de Faturamento (`UF_CRM_68DBC06346747`) | texto |  |  |  |
| Última atualização (`UF_CRM_68DBC0634E103`) | data |  |  |  |
| Forma de Pagamento (`UF_CRM_68DBC0635614F`) | lista |  |  | Boleto · Transferência |
| Prazo de Pagamento (`UF_CRM_68DBC0635E5DC`) | texto |  |  |  |
| Faturamento Individual por Filial? (`UF_CRM_68DBC06366873`) | lista |  |  | Único · Filial |
| Frete (`UF_CRM_68DBC0636F4C9`) | lista |  |  | CIF · FOB |
| Frete FOB - Valor Pré Negociado (`UF_CRM_68DBC063775C0`) | dinheiro |  |  |  |
| Código do Ticket Anterior (`UF_CRM_68DBC0637E9E8`) | texto |  |  |  |
| Layout (`UF_CRM_68DBC0638642A`) | arquivo |  | sim |  |
| Material de Evento (`UF_CRM_68DBC06398799`) | lista |  |  | Sim · Não |
| Data de Entrega (`UF_CRM_68DBC063A212D`) | data |  |  |  |
| Data do Pedido (`UF_CRM_68DBC063A9712`) | data |  |  |  |
| CEP- Entrega (`UF_CRM_68DBC063B151F`) | texto |  |  |  |
| Endereço de Entrega (`UF_CRM_68DBC063B9054`) | texto |  |  |  |
| Município - Entrega (`UF_CRM_68DBC063C1828`) | texto |  |  |  |
| Estado - Entrega (`UF_CRM_68DBC063C905C`) | texto |  |  |  |
| Data Limite Para Envio (`UF_CRM_68DBC063D16AE`) | data |  |  |  |
| TESTE 23/09/2025 (`UF_CRM_68DBC063D9E63`) | elemento de lista |  |  |  |
| MATERIAL - EVENTO (`UF_CRM_68FE9D56247E7`) | lista |  |  | SIM · NÃO |
| DATA LIMITE - DESPACHO - ENVIO (`UF_CRM_68FE9D563E503`) | data |  |  |  |
| TICKET - PEDIDO - ÍTEM (`UF_CRM_68FE9D5646A91`) | texto |  |  |  |
| DATA/HORA - PEDIDO (`UF_CRM_68FE9D564FA37`) | data e hora |  |  |  |
| STATUS - COMPRA (`UF_CRM_68FE9D56591BA`) | lista |  |  | PLANEJAMENTO - COMPRAS · MATERIAL COMPRO |
| STATUS - ARTES - FECHAMENTO (`UF_CRM_68FE9D5667C78`) | lista |  |  | AGUARDANDO - FECHAMENTO · ARQUIVO - FECHADO |
|  STATUS - LOGÍSTICA (`UF_CRM_68FE9D5676863`) | lista |  |  | AGUARDANDO - PLANEJAMENTO - TRANSPORTE · PLANEJAMENTO - TRANSPORTE - REALIZADO · MATERIAL EM TRANSPORTE |
| STATUS - GRAVAÇÃO (`UF_CRM_68FE9D56820C0`) | lista |  |  | AG - PLANEJAMENTO - GRAVAÇÃO · EM GRAVAÇÃO · GRAVADO - FINALIZADO |
| STATUS - MANUSEIO - EMBALAGEM (`UF_CRM_68FE9D568EDB8`) | lista |  |  | AG - MANUSEIO · EM MANUSEIO · MANUSEADO - FINALIZADO |
| STATUS - EXPEDIÇÃO - SAÍDA (`UF_CRM_68FE9D569B4B3`) | lista |  |  | AG - EXPEDIÇÃO · EM EXPEDIÇÃO · MATERIAL - LIBERADO - COLETA - BOX · MATERIAL - COLETADO - FINALIZADO |
| STATUS - TRIAGEM (`UF_CRM_68FE9D56A7677`) | lista |  |  | AG - TRIAGEM · EM TRIAGEM · TRIAGEM - REALIZADA |
| STATUS - ESTOQUE (`UF_CRM_68FE9D56B0B4F`) | lista |  |  | AG - ESTOQUE · MATERIAL - ARMAZENADO - AG - GRAVAÇÃO · MATERIAL - ARMAZENADO - AG - MANUSEIO |
| STATUS - PAGAMENTO (`UF_CRM_68FE9D56BCCE0`) | lista |  |  | PAGANDO EM DIAS · ATRASADO · PAGO - QUITADO |
| STATUS - FATURAMENTO (`UF_CRM_68FE9D56CECBA`) | lista |  | sim | NF - TRANSPORTE - EMITIDA · NF - FATURAMENTO - EMITIDA · PAG - PROGRAMADO - PIX/TED · BOLETO - EMITIDO |
| ENDEREÇO FATURAMENTO (`UF_CRM_68FE9D56EB852`) | texto |  |  |  |
| PRAZO - ENTREGA (`UF_CRM_68FE9D57033A6`) | lista |  |  | 14 DIAS - APÓS APROVAÇÃO DO PEDIDO + LAYOUT · 21 DIAS - APÓS APROVAÇÃO DO PEDIDO + LAYOUT · 28 DIAS - APÓS APROVAÇÃO DO PEDIDO + LAYOUT · 35 DIAS - APÓS APROVAÇÃO DO PEDIDO + LAYOUT |
| STATUS - CRIAÇÃO - ARTE (`UF_CRM_68FE9D570BE25`) | lista |  |  | FILA - CRIAÇÃO - LAYOUTS · EM CRIAÇÃO - LAYOUT · APROVAÇÃO - COORDENADOR · ENVIADO - VENDEDOR · CORREÇÃO - LAYOUT · PENDÊNCIA - FALTA INFORMAÇÕES |
| DATA/HORA - SOLICITAÇÃO - ARTE (`UF_CRM_68FE9D5717541`) | data e hora |  |  |  |
| PROPOSTA COMERCIAL (`UF_CRM_68FE9D571F5EE`) | arquivo |  |  |  |
| ARTE - IGUAL - PEDIDO ANTERIOR? (`UF_CRM_68FE9D57272A2`) | lista |  |  | SIM · NÃO |
| DATA - PREVISTA - FECHAMENTO (`UF_CRM_68FE9D57339FE`) | data |  |  |  |
| TEMPERATURA - NEGOCIAÇÃO (`UF_CRM_68FE9D573BECD`) | lista |  |  | FRIO · MORNO · QUENTE |
| PRINT - COTAÇÃO - FORNECEDOR - COMERCIAL (`UF_CRM_68FE9D580005B`) | arquivo |  |  |  |
| APROVAR - 1ª PEÇA FÍSICA (`UF_CRM_68FE9D5809226`) | lista |  |  | SIM · NÃO |
| PRINT - COTAÇÃO - GRAVAÇÃO - COMERCIAL (`UF_CRM_68FE9D5814592`) | arquivo |  |  |  |
| PRAZO - NEGOCIADO - FORNECEDOR (`UF_CRM_68FE9D5820445`) | data e hora |  |  |  |
| PRAZO - NEGOCIADO - GRAVAÇÃO (`UF_CRM_68FE9D582BDA6`) | data e hora |  |  |  |
| REPETIÇÃO - PEDIDO (`UF_CRM_68FE9D58356B5`) | vínculo CRM |  |  | DEAL |
| PRAZO - PAGAMENTO (`UF_CRM_68FE9D583CE37`) | lista |  |  | 21 DIAS - APARTIR DA ENTREGA DO PEDIDO · 28 DIAS - APARTIR DA ENTREGA DO PEDIDO · 50% ENTRADA / 50% APÓS A ENTREGA DO PEDIDO |
| FORMA - PAGAMENTO (`UF_CRM_68FE9D58474BE`) | lista |  |  | PIX - TRANSFERÊNCIA BANCÁRIA · BOLETO BANCÁRIO |
| ARTES - MOCKUP - APROVADO (`UF_CRM_68FE9D5853B5C`) | arquivo |  |  |  |
| STATUS - GERAL - PEDIDO (`UF_CRM_68FE9D585E3D1`) | lista |  |  | VALIDAR - DADOS · SOLICITAÇÃO - ANÁLISE - CADASTRAL · REPROVADO - FINANCEIRO · APROVADO - FINANCEIRO · GERAR - PDF - PEDIDO · REVISAR - PEDIDO · PEDIDO - ENVIADO - CLIENTE · AGUARDANDO - APROVAÇÃO - CLIENTE · PEDIDO - APROVADO - SUCESSO! · DESAGRUPAR - ÍTENS - PEDIDO · PEDIDO - DESAGRUPADO · NEGÓCIO - DECLINOU |
| ARTES - MOCKUP (`UF_CRM_68FE9D586A74A`) | arquivo |  | sim |  |
| STATUS - GERAL - ORÇAMENTO (`UF_CRM_68FE9D588379F`) | lista |  |  | SOLICITAÇÕES - ORÇAMENTO · FAZENDO - ORÇAMENTO · SOLICITAÇÃO - LAYOUT · REVISÃO - LAYOUT · CORREÇÃO - LAYOUT · GERAR - PDF - ORÇAMENTO · REVISÃO - PDF - ORÇAMENTO · ENVIAR - ORÇAMENTO + ARTE - CLIENTE · ORÇAMENTO - ENVIADO - CLIENTE · NEGOCIAÇÃO - VALORES · ACOMPANHAR - FOLLOW UP · ORÇAMENTO - APROVADO - SUCESSO!!! |
| Motivo - Correção de Layout (`UF_CRM_68FE9D588F8FE`) | texto |  |  |  |
| Solicitação Layout ja rodou? (`UF_CRM_68FE9D58A449A`) | sim/não |  |  |  |
| Correção Layout ja rodou? (`UF_CRM_68FE9D58AEB04`) | sim/não |  |  |  |
| OBSERVAÇÕES (`UF_CRM_68FE9D58BA977`) | texto |  |  |  |
| Agreed_expenses (`UF_CRM_68FE9D58C5E03`) | texto |  |  |  |
| ENDEREÇO DE ENTREGA (`UF_CRM_68FE9D58CE837`) | endereço |  |  |  |
| VALOR - FRETE PRÉ NEGOCIADO (`UF_CRM_68FE9D58D97D7`) | dinheiro |  |  |  |
| VALOR - UNITÁRIO - NEGOCIADO - FORNECEDOR (`UF_CRM_68FE9D58E4927`) | dinheiro |  |  |  |
| VALOR - UNITÁRIO - NEGOCIADO - GRAVAÇÃO (`UF_CRM_68FE9D58F05D3`) | dinheiro |  |  |  |
| INFORMAÇÕES VALIDADAS (`UF_CRM_68FE9D59073AE`) | lista |  |  | Sim |
| Nº PEDIDO - COMPRA - CLIENTE (`UF_CRM_68FE9D5913C6F`) | texto |  |  |  |
| PEDIDO - COMPRA - CLIENTE (`UF_CRM_68FE9D5920AD9`) | arquivo |  |  |  |
| FORNECEDOR - PROD - SUGESTÃO - COMERCIAL (`UF_CRM_68FE9D592A539`) | vínculo CRM |  |  | COMPANY |
| FORNECEDOR - GRAV - SUGESTÃO - COMERCIAL (`UF_CRM_68FE9D5936283`) | vínculo CRM |  |  | COMPANY |
| MOTIVO - CORREÇÃO LAYOUT (`UF_CRM_68FE9D593FBE9`) | lista |  |  | LOGO - DESPROPORCIONAL · LOGO - FORA DO LOCAL · COR - ERRADA · TÉCNICA GRAVAÇÃO - ERRADA |

## 11. RH / DP / Gestão de pessoas


### Contratação (1556) — 11 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| A QUEM SE REPORTA (`UF_CRM_220_1761259413`) | colaborador |  |  |  |
| DEPARTAMENTO - ALOCAÇÃO (`UF_CRM_220_1761259481`) | departamento/seção |  |  |  |
| JORNADA TRABALHO (`UF_CRM_220_1761259564`) | lista |  |  | PERÍODO INTEGRAL - DIURNO · PERÍODO INTEGRAL - NOTURNO |
| NÍVEL - HIERÁRQUICO (`UF_CRM_220_1761259611`) | lista |  |  | 1 - JÚNIOR · 2 - PLENO · 3 - SÊNIOR |
| SALÁRIO (`UF_CRM_220_1761259683`) | dinheiro |  |  |  |
| SEXO (`UF_CRM_220_1761259746`) | lista |  |  | MASCULINO · FEMININO |
| SOLICITANTE - CONTRATAÇÃO (`UF_CRM_220_1761259829`) | colaborador |  |  |  |
| TIPO DE CONTRATO (`UF_CRM_220_1761259862`) | lista |  |  | AUTÔNOMO · EFETIVO - CLT · ESTÁGIO · JOVEM APRENDIZ · PESSOA JURÍDICA - PJ · TEMPORÁRIO · TRAINEE · INTERMITENTE - CLT |
| CARGO (`UF_CRM_220_1761259942`) | lista |  |  | COORDENAÇÃO - RECURSOS HUMANOS · ANALISTA - RECURSOS HUMANOS · ASSISTENTE - RECURSOS HUMANOS · COORDENAÇÃO - COMPRAS · ANALISTA - COMPRAS · ASSISTENTE - COMPRAS · COORDENAÇÃO - ESTOQUE E TRIAGEM · AUXILIAR - ESTOQUE · ASSISTENTE - VENDAS - SDR · COORDENAÇÃO - CARGA E DESCARGA · COORDENAÇÃO - MANUSEIO E EMBALAGEM · EMBALADOR A MÃO · ASSISTENTE - ADMINISTRATIVO - FINANCEIRO · COORDENAÇÃO - LOGÍSTICA |
| VT - VALE TRANSPORTE (`UF_CRM_220_1761260048`) | sim/não |  |  |  |
| COLABORADOR - CONTRATADO (`UF_CRM_220_1761260152`) | colaborador |  |  |  |

### Desligamento (1560) — 0 campos

_Sem campos personalizados._

### Férias (1258) — 9 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| COLABORADOR - SOLICITANTE (`UF_CRM_78_1759440099`) | colaborador |  |  |  |
| PERÍODO - SOLICITADO (`UF_CRM_78_1759440248274`) | data |  |  |  |
| DATA - FINAL - SOLICITADA (`UF_CRM_78_1759440304553`) | data |  |  |  |
| DIAS - DISPONÍVEIS (`UF_CRM_78_1759440424185`) | número decimal |  |  |  |
| DIAS - UTILIZADOS (`UF_CRM_78_1759440460753`) | número decimal |  |  |  |
| VENCIMENTO (`UF_CRM_78_1759440640170`) | data |  |  |  |
| Novo campo (`UF_CRM_78_1759440716`) | departamento/seção |  |  |  |
| COORDENADOR (`UF_CRM_78_1759440939`) | colaborador |  |  |  |
| ABONO PECUNIÁRIO (VENDA FÉRIAS) - Nº DIAS SOLICITADO (`UF_CRM_78_1759441252803`) | texto |  |  |  |

### Controle | Jornada (1530) — 0 campos

_Sem campos personalizados._

### EPIs (1534) — 0 campos

_Sem campos personalizados._

### Vale | Transporte (1538) — 7 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| COLABORADOR (`UF_CRM_212_1761922179`) | colaborador |  |  |  |
| VALOR - DIA R$ (`UF_CRM_212_1761922316`) | dinheiro |  |  |  |
| CENTRO - CUSTO (`UF_CRM_212_1761922555`) | lista |  |  | GASTOS - PESSOAL |
| FORMA - PAGAMENTO (`UF_CRM_212_1761922631`) | lista |  |  | PIX - TRANSFERÊNCIA |
| FAVORECIDO (`UF_CRM_212_1761922693`) | texto |  |  |  |
| MATRIZ x FILIAL (`UF_CRM_212_1761922831`) | lista |  |  | MATRIZ · FILIAL |
| CHAVE - PIX - FAVORECIDO (`UF_CRM_212_1761922876`) | texto |  |  |  |

### Compras (1566) — 0 campos

_Sem campos personalizados._

### Gestão | Empréstimos (1604) — 0 campos

_Sem campos personalizados._

### Folha | Pagamento (1798) — 27 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| COLABORADOR (`UF_CRM_306_1760832128`) | colaborador |  |  |  |
| VALES (-) (`UF_CRM_306_1760832303160`) | dinheiro |  |  |  |
| HORA EXTRA 55% (+) (`UF_CRM_306_1760832371096`) | dinheiro |  |  |  |
| VALE - TRANSPORTE - COLABORADOR (`UF_CRM_306_1760832428311`) | dinheiro |  |  |  |
| VALE - REFEIÇÃO - COLABORADOR (`UF_CRM_306_1760832458248`) | dinheiro |  |  |  |
| COMISSÃO - COLABORADOR (+) (`UF_CRM_306_1760832484431`) | dinheiro |  |  |  |
| REMUNERAÇÃO - VARIÁVEL - COLABORADOR (`UF_CRM_306_1760832511128`) | dinheiro |  |  |  |
| PREMIAÇÃO - ESFORÇO EXTRAORDINÁRIO (`UF_CRM_306_1760832571288`) | dinheiro |  |  |  |
| FÉRIAS - COLABORADOR (`UF_CRM_306_1760832672712`) | dinheiro |  |  |  |
| 13º SALÁRIO - COLABORADOR (`UF_CRM_306_1760832698800`) | dinheiro |  |  |  |
| 13º SALÁRIO - COLABORADOR - 2ª PARCELA (`UF_CRM_306_1760832738033`) | dinheiro |  |  |  |
| DESCONTO - INSS (-) (`UF_CRM_306_1761164127385`) | dinheiro |  |  |  |
| DESCONTO - IMPOSTO RENDA - IRPF (-) (`UF_CRM_306_1761164157296`) | dinheiro |  |  |  |
| PARCELA - EMPRÉSTIMO (`UF_CRM_306_1761164209088`) | texto |  |  |  |
| DEPARTAMENTO (`UF_CRM_306_1762346968`) | departamento/seção |  |  |  |
| PAGAMENTO - REFERENTE (`UF_CRM_306_1762347271`) | data |  |  |  |
| D.S.R - SOBRE COMISSÕES (+) (`UF_CRM_306_1762347626`) | dinheiro |  |  |  |
| D.S.R - SOBRE HORAS EXTRAS (+) (`UF_CRM_306_1762347665`) | dinheiro |  |  |  |
| EMPRÉSTIMO - ECONSIGNADO (-) (`UF_CRM_306_1762347847`) | dinheiro |  |  |  |
| EMPRÉSTIMO - PESSOAL - EMPRESA (-) (`UF_CRM_306_1762347889`) | dinheiro |  |  |  |
| SALÁRIO - COLABORADOR (+) (`UF_CRM_306_1762348308`) | dinheiro |  |  |  |
| TOTAL - DESCONTOS (-) (`UF_CRM_306_1762348959`) | dinheiro |  |  |  |
| DATA - VALE (`UF_CRM_306_1762350177060`) | data |  |  |  |
| DATA - ABATIMENTO - VALE (`UF_CRM_306_1762350232250`) | data |  |  |  |
| COMPROVANTE - BANCÁRIO - VALE (`UF_CRM_306_1762350305666`) | arquivo |  |  |  |
| SITUAÇÃO - VALE (`UF_CRM_306_1762350585`) | lista |  |  | EM ABERTO · PAGO - QUITADO · PAUSADO |
| FOLHA - PAGAMENTO - VALE - DESCONTADO (`UF_CRM_306_1762351955`) | vínculo CRM |  |  | DYNAMIC_1798 |

### Solicit | Pag | Departamento Pessoal (2068) — 0 campos

_Sem campos personalizados._

### Banco | Talentos (1332) — 1 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| Novo campo (`UF_CRM_114_1758232219`) | lista do CRM |  |  | EMPLOYEES |

### Recrutamento (1550) — 55 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| FIT CULTURAL (`UF_CRM_218_1758217071531`) | lista |  |  | BAIXO FIT · MÉDIO FIT · ALTO FIT |
| ORIGEM - CANDIDATO (`UF_CRM_218_1758217184963`) | lista |  |  | LINKEDIN · PANDAPÉ |
| VAGA - RECRUTAMENTO (`UF_CRM_218_1758218182598`) | lista |  |  | COORDENAÇÃO - RECURSOS HUMANOS · ANALISTA - RECURSOS HUMANOS · ASSISTENTE - RECURSOS HUMANOS · COORDENAÇÃO - COMPRAS · ANALISTA - COMPRAS · ASSISTENTE - COMPRAS · COORDENAÇÃO - ESTOQUE E TRIAGEM · AUXILIAR - ESTOQUE · ASSISTENTE - VENDAS - SDR · COORDENAÇÃO - CARGA E DESCARGA · COORDENAÇÃO - MANUSEIO E EMBALAGEM · EMBALADOR A MÃO · ASSISTENTE - ADMINISTRATIVO - FINANCEIRO · COORDENAÇÃO - LOGÍSTICA |
| NÍVEL - HIERÁRQUICO (`UF_CRM_218_1758218296389`) | lista |  |  | 1 - JÚNIOR · 2 - PLENO · 3 - SÊNIOR |
| SOLICITANTE (`UF_CRM_218_1758218373`) | colaborador | SIM |  |  |
| PROPOSTA SALARIAL R$ (`UF_CRM_218_1758222027581`) | dinheiro |  |  |  |
| REMUNERAÇÃO VARIÁVEL - TASK GIFTS R$ (`UF_CRM_218_1758222153981`) | dinheiro |  |  |  |
| VT - VALE TRANSPORTE (`UF_CRM_218_1758222222261`) | sim/não |  |  |  |
| DATA INÍCIO (`UF_CRM_218_1758222265150`) | data |  |  |  |
| LINK CANDIDATO - SISTEMA RECRUTAMENTO (ATS) (`UF_CRM_218_1758223021079`) | link |  |  |  |
| A QUEM SE REPORTA (`UF_CRM_218_1758225049`) | colaborador |  |  |  |
| DEPARTAMENTO - ALOCAÇÃO (`UF_CRM_218_1758657011`) | departamento/seção |  |  |  |
| ÁREA DE ATUAÇÃO (`UF_CRM_218_1758724914`) | lista |  |  | ADMINISTRAÇÃO · AUDITORIA · COMERCIAL - VENDAS · COMÉRCIO EXTERIOR - IMPORTAÇÃO · COMPRAS · CONTÁBIL - FINANÇAS - ECONOMIA · PRODUÇÃO - FÁBRICA - INDUSTRIAL · INFORMÁTICA - TI · JURÍDICA · LOGÍSTICA · FOTOGRAFIA · MARKETING · PROCESSOS - QUALIDADE · RECURSOS HUMANOS · ESTOQUE - ALMOXARIFADO · CARGA - DESCARGA |
| NIVEL HIERÁRQUICO (`UF_CRM_218_1758725519046`) | lista |  |  | ESTAGIÁRIO · OPERACIONAL · AUXILIAR · ASSISTENTE · TRAINEE · ANALISTA · ENCARREGADO · SUPERVISOR · COORDENADOR · CONSULTOR · ESPECIALISTA · GERENTE · DIRETOR |
| TIPO DE CONTRATO (`UF_CRM_218_1758727972145`) | lista |  |  | AUTÔNOMO · EFETIVO - CLT · ESTÁGIO · JOVEM APRENDIZ · PESSOA JURÍDICA - PJ · TEMPORÁRIO · TRAINEE · INTERMITENTE - CLT |
| SEXO (`UF_CRM_218_1758728202766`) | lista |  | sim | MASCULINO · FEMININO |
| NÍVEL - ESCOLARIDADE (`UF_CRM_218_1758728322350`) | lista |  |  | ENSINO MÉDIO - 2º GRAU · ENSINO SUPERIOR · PÓS GRADUAÇÃO - ESPECIALIZAÇÃO - MBA · PÓS GRADUAÇÃO - MESTRADO |
| EXPERIÊNCIA - ATUAÇÃO (`UF_CRM_218_1758730430048`) | lista |  |  | 1 ANO · 2 ANOS · 3 ANOS · 4 ANOS · 5 ANOS · ACIMA 5 ANOS |
| PORTAIS DE RECRUTAMENTO - ATS (`UF_CRM_218_1758730631`) | lista |  |  | PANDAPÉ · LINKEDIN · CATHO |
| ANÚNCIO - VAGA (`UF_CRM_218_1758730813119`) | texto |  |  |  |
| GRADUAÇÃO - ESPECIALIZAÇÃO (`UF_CRM_218_1758731824`) | lista |  | sim | SUPERIOR - RECURSOS HUMANOS · TECNÓLOGO - RECURSOS HUMANOS · TECNÓLOGO - GESTÃO DE PESSOAS |
| JORNADA TRABALHO (`UF_CRM_218_1758732150921`) | lista |  |  | PERÍODO INTEGRAL - DIURNO · PERÍODO INTEGRAL - NOTURNO |
| CANDIDATO (A) (`UF_CRM_218_1761248137`) | vínculo CRM |  |  | CONTACT |
| ORIGEM (`UF_CRM_218_1764015420666`) | texto |  |  |  |
| ASSUNTO - PROCESSO 01 (`UF_CRM_218_1764015454276`) | texto |  |  |  |
| VALOR CAUSA - PROCESSO 01 (`UF_CRM_218_1764015507394`) | dinheiro |  |  |  |
| STATUS - PROCESSO 01 (`UF_CRM_218_1764015553362`) | texto |  |  |  |
| CLASSE - PROCESSO 01 (`UF_CRM_218_1764015705074`) | texto |  |  |  |
| AUTOR - PROCESSO 01 (`UF_CRM_218_1764015776666`) | texto |  |  |  |
| RÉU - PROCESSO 01 (`UF_CRM_218_1764015788914`) | texto |  |  |  |
| PROCESSOS (`UF_CRM_218_1764016194178`) | link |  | sim |  |
| TRIBUNAL - PROCESSO 02 (`UF_CRM_218_1764097911768`) | texto |  |  |  |
| PROCESSO - 02 (`UF_CRM_218_1764097932626`) | texto |  |  |  |
| CLASSE - PROCESSO 02 (`UF_CRM_218_1764097967176`) | texto |  |  |  |
| ASSUNTO - PROCESSO 02 (`UF_CRM_218_1764097984223`) | texto |  |  |  |
| VALOR CAUSA - PROCESSO 02 (`UF_CRM_218_1764098027574`) | dinheiro |  |  |  |
| STATUS - PROCESSO 02 (`UF_CRM_218_1764098055335`) | texto |  |  |  |
| AUTOR - PROCESSO 02 (`UF_CRM_218_1764098079515`) | texto |  |  |  |
| RÉU -  PROCESSO 02 (`UF_CRM_218_1764098113047`) | texto |  |  |  |
| TRIBUNAL - PROCESSO 03  (`UF_CRM_218_1764098144358`) | texto |  |  |  |
| PROCESSO - 03 (`UF_CRM_218_1764098291751`) | texto |  |  |  |
| CLASSE - PROCESSO 03 (`UF_CRM_218_1764098309270`) | texto |  |  |  |
| ASSUNTO - PROCESSO 03 (`UF_CRM_218_1764098332965`) | texto |  |  |  |
| VALOR CAUSA - PROCESSO 03 (`UF_CRM_218_1764098381955`) | dinheiro |  |  |  |
| STATUS - PROCESSO 03  (`UF_CRM_218_1764098409000`) | texto |  |  |  |
| AUTOR - PROCESSO 03 (`UF_CRM_218_1764098456284`) | texto |  |  |  |
| RÉU - PROCESSO 03 (`UF_CRM_218_1764098476050`) | texto |  |  |  |
| DATA INICIAL - PROCESSO 01 (`UF_CRM_218_1764168795326`) | data |  |  |  |
| DATA INICIAL - PROCESSO 02 (`UF_CRM_218_1764168822515`) | data |  |  |  |
| DATA INICIAL - PROCESSO 03 (`UF_CRM_218_1764168838818`) | data |  |  |  |
| QUANTIDADE - PROCESSOS (`UF_CRM_218_1764174396`) | texto |  |  |  |
| STATUS DA AUTOMATIZAÇÃO - N8N (`UF_CRM_218_1764180115651`) | texto |  |  |  |
| LINK PERFIL - PROCESSOS (`UF_CRM_218_1764189593743`) | texto |  |  |  |
| LINK - PROCESSOS  (`UF_CRM_218_1764190640366`) | link |  |  |  |
| PROCESSO - 01 (`UF_CRM_218_1764274815`) | texto |  |  |  |

### Gestão | Desenvolvimento (1570) — 0 campos

_Sem campos personalizados._

### Onboarding (1612) — 0 campos

_Sem campos personalizados._

### Treinamento (1616) — 0 campos

_Sem campos personalizados._

### Endomarketing (1802) — 0 campos

_Sem campos personalizados._

### Portal | Colaborador (2038) — 0 campos

_Sem campos personalizados._

### Gestão | Disciplinar (2060) — 0 campos

_Sem campos personalizados._

### Task Score | Pontuação (1350) — 0 campos

_Sem campos personalizados._

### Remuneração | Variável (1412) — 0 campos

_Sem campos personalizados._

### Gestão | Resultados (1886) — 0 campos

_Sem campos personalizados._

## 12. TI / Processos


### Criação | Acessos (1262) — 0 campos

_Sem campos personalizados._

### Gestão | Acessos (1266) — 1 campos

| Campo (código) | Tipo | Obrig. | Múltiplo | Valores da lista / vínculo |
|---|---|---|---|---|
| TESTE (`UF_CRM_82_1759415739700`) | lista |  |  | Teste 1 |

### Auditoria | Acessos (1270) — 0 campos

_Sem campos personalizados._

### Manutenção | Infra | Tecnologia (1276) — 0 campos

_Sem campos personalizados._

### Pagamentos | Tecnologia e Processos (1280) — 0 campos

_Sem campos personalizados._

### Compras | Tecnologia e Processos (1362) — 0 campos

_Sem campos personalizados._

### Automações | Execuções (2280) — 0 campos

_Sem campos personalizados._

## 13. Outros (limpeza/copa)


### Compras (1388) — 0 campos

_Sem campos personalizados._

### Limpeza (1514) — 0 campos

_Sem campos personalizados._