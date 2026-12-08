# Bitrix24 da Promo Brindes — linha do tempo dos kanbans, do orçamento à entrega

Dossiê do Manual do Ecossistema. Escrito em 06/12/2026, **só com fontes locais**: o MCP do Bitrix24 não estava autenticado e não foi usado. Nada foi alterado no Bitrix, nos repositórios ou no n8n.

Portal: `promobrindes.bitrix24.com.br`. Situação: **vai ser aposentado**. O plano de saída é o doc 13 [D13]. O dono decidiu o modo "arquivo só-leitura" (D9) e que nada migra como dado de processo [D13 §1 BX-14 e §D].

## 0. Como ler

**Marcas usadas no texto**
- **[CONFIG]** — está configurado no portal e foi lido por API ou na tela por auditoria anterior (nome de funil, etapa, campo).
- **[ROBÔ]** — automação de etapa, processo de negócio (BizProc) ou fluxo do n8n. Foi lida na tela ou medida, e a fonte diz qual.
- **[DESENHO]** — o funil tem etapas configuradas mas nenhum robô. A sequência descreve o processo; nada move o cartão sozinho.
- **[NÃO CONFIG.]** — o funil ficou com as 5 etapas de fábrica: Iniciar → Preparar → Aprovação → Bem sucedido → Mal sucedido.
- **NÃO VERIFICADO** — inferido, ou as fontes discordam.
- **Sistema próprio**: [REAL], [PARCIAL] ou [PLANEJADO], como no brief. Aqui só há evidência de **plano** e da existência das pontes com o Bitrix nos repositórios (§6). Se a funcionalidade equivalente funciona de fato em cada app, quem confere é o dossiê daquele sistema.

**Siglas das fontes** (caminhos completos no §10)

Planos e auditorias do projeto "BITRIX 24 | MODELAGEM PROCESSOS - SISTEMAS NOVOS":
- **[D24]** — Auditoria SPA a SPA, 27/11/2026. Leu por REST 124 SPAs, 452 funis, 3.263 etapas e 2.566 campos; leu na tela 462 páginas do designer de automação. É a fonte principal.
- **[D13]** — Plano de desligamento do Bitrix24.
- **[D12]** — Plano do n8n.

Documentos de "regras de negócio" lidos na tela em 26/11/2026 (artefatos do Claude, conta Ti01):
- **[RV]** — Vendas: orçamento, negócio e item.
- **[RA]** — Artes.
- **[RC2]** — Compras 2.0.
- **[RCA]** — Compras antiga.
- **[RL]** — Logística.
- **[RCP]** — Contas a Pagar 1136.
- **[RCR1]** — Contas a Receber, parte 1.
- **[RCR2]** — Contas a Receber, parte 2 (NF).

Medições de 05/11/2026 (projeto "BITRIX24 - AUTOMAÇÕES - JOAQUIM"):
- **[AUD-ORC]** — Auditoria das pipelines Orçamento × Artes.
- **[FLX-ORC]** — Fluxo nativo Orçamento → Artes.

Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\`:
- **[SRV-079]** — Varredura do portal, 09/03/2026: 27 departamentos, chefes, 50 SPAs.
- **[SRV-077]** — Documentação mestre, 02/03/2026.
- **[SRV-076]** — Camada 2: automação.
- **[SRV-064]** e **[SRV-065]** — Planilhas de pipelines, etapas e soluções, ~29/11/2025.
- **[SRV-HEFLO]** — Template Heflo v2.2, nov/2025.
- **[SRV-004]** — Departamentos futuros.
- **[SRV-028]** — Cronologia do projeto.
- **[SRV-045]** — Rotina de Compras.

Outras:
- **[LEV147]** — Conversa "Levantamento de SPAs via webhook", 02/12/2025: 147 SPAs, 18 seções.
- **[NARR]** — Conversa "NARRAÇÃO - OFICIAL", 29/11/2025: IDs de etapa dos funis 30 e 42 daquela época.

---

## 1. Panorama em números e linha do tempo do próprio Bitrix

| Quando | Retrato | Fonte |
|---|---|---|
| 12/03/2019 | Primeiras automações: 5 listas com BizProc (Relatório de Despesas, Pedido de Compra, Solicitações Gerais, Viagem de Negócios, Deixar Aprovação) | [D24 §3.3] |
| 26/10/2024 | 6 aprovações do Drive (aprovação em 2 estágios etc.) | [D24 §3.3] |
| 19/08/2025 | Processo "Processar Lead" ao criar (modelo 590) | [D24 §3.3] |
| ago–nov/2025 | Desenho das SPAs por departamento: Artes, Compras, Financeiro, Logística, Estoque/Triagem, Gravação, Manuseio, RH/DP, TI, Inteligência de Dados | [LEV147], [SRV-064/065] |
| 29/11/2025 | Export: 146 SPAs, 453 pipelines, 3.246 etapas. Só 52 SPAs tinham algum item; 8 negócios, 9.473 leads, 51.125 empresas | [SRV-064], relatório do subagente do servidor |
| 02/12/2025 | `crm.type.list`: **147 SPAs em 18 seções**, 442 pipelines, 100% com automação e BizProc habilitados | [LEV147] |
| 06–07/12/2025 | Agentes de IA testam a API do Bitrix **gravando no portal real** com o webhook da diretoria e um aplicativo OAuth local: 11 campos de teste no Negócio, negócios/lead/contato/empresa/produto/orçamentos de teste, um funil de teste na SPA de Artes (1114), ~12 modelos BizProc "[CLAUDE]", 5 robôs de aplicativo, 3 atividades e 2 gatilhos de teste; alteram 8 cartões de Artes (prioridade "Média") e encerram uma aprovação de recebimento. Em nov–dez/2026 esses itens já não aparecem. É uma das origens do "lixo de teste" do portal e o motivo da regra atual: agente lê produção, não grava (C9-A-26) (C9, v1.6) | zip de backup dos agentes (C9) |
| 02–09/03/2026 | Documentação mestre e varredura: aparece o **Compras 2.0** (SPAs 2212, 2216, 2226); 27 departamentos com chefes | [SRV-077], [SRV-079] |
| 10/05/2026 | Última movimentação de processo em SPA | [D13 cabeçalho] |
| 04–05/11/2026 | 151 dos 170 BizProc são salvos de novo pelo aplicativo do Claude, com o sufixo "(Claude)". Medição empírica de Orçamento × Artes | [D24 §3.3], [AUD-ORC] |
| 25–27/11/2026 | Auditoria final: **124 SPAs em 19 seções**, 452 funis (211 nunca configurados), 3.263 etapas, 2.566 campos, 170 BizProc, **20 robôs por etapa em 14 funis**, **0 gatilhos**, 7.172 itens em SPA (76% cadastro) | [D24 §1–3], [D13] |
| 01/12/2026 | Pasta do servidor marcada "Bitrix24 (sera aposentado)" | `\\192.168.1.200\Gestão\40 - SISTEMAS\Bitrix24\LEIA-ME.txt` |

**Achado que muda a leitura:** os cartões dos kanbans de processo **eram teste** e não operação real.
- O dono decidiu: "Dados de SPAs de processo (são teste — dono)" [D13 §D]. Exemplo: os 86 itens do Contas a Pagar são teste [RCP Resumo].
- A rotina real de Compras corria por um grupo de WhatsApp ("Ordens de Serviço") e por planilhas [SRV-045].
- A cobrança corria pelas planilhas ReceberBD 2025/2026 [RCR1 B13].
- **Dados reais e volumosos no Bitrix** são só os cadastros: 51.916 empresas, 7.868 contatos, 3.415 em Empresas (Clientes), 1.464 Stakeholders e 591 Fornecedores. Também os **leads** que telefonia e e-mail criam todo dia: 19.872 no total, cerca de 17 por dia útil em nov/2026 [D13 BX-01, BX-04].

O que isso significa para o manual: **o Bitrix é a especificação do processo que o dono desenhou** (etapas, regras, responsáveis), mais do que o retrato do que a empresa executava.

---

## 2. (a) Inventário de funis e SPAs

### 2.1 Entidades nativas do CRM (fora dos SPAs) — [D24 §5.1]

| Entidade | Funil (CATEGORY_ID) | Etapas | Departamento | Robôs | Estado |
|---|---|---|---|---|---|
| Lead | único | 10: Não designado → FORNECEDORES \| CATALOGAR → Clientes \| Catalogar → Nome → Processada → Nome → Nome → Nome → Convertido → Cliente Potencial Sem Qualidade | Comercial (captação) | 7 robôs de aviso: NEW, IN_PROCESS e PROCESSED, com aviso na hora, lembrete em 1 dia e aviso ao chefe em 3 dias | **Vivo**: telefonia (5 linhas) e e-mail criam lead todo dia; 19.102 parados em "Não designado" [D13 BX-01/02] |
| Orçamento (QUOTE, tipo 7) | único | 11 etapas (§3.1) | Comercial + Artes | Ver §3.1 e o conflito §9.1 | Vivo até mai/2026 |
| Negócio | `0` ✨ Pós Venda | 5: Solicitação \| Pós Venda → Pós Venda \| Realizado \| Sucesso! → Pendências → Negócio Fechado → Cliente Declinou | Comercial (pós-venda) | 0 | [DESENHO] |
| Negócio | `30` ✅ Emissão \| Pedido | 5 (§3.3) | Comercial + Financeiro | Robôs 1688 e 736 [RV] | Funil principal do pedido |
| Negócio | `40` "Funil 40" | 7: Criar documentos → Fatura → Em andamento → Fatura final → Negócios Fechados → Negócios Fechados → Analisar falha | — | 0 | Órfão (`DEAL_STAGE_40`): não migrar [D13 §C onda 0] |
| Negócio | `42` ⚡ Visão 360º \| Pedidos | 16 em nov/2026; 20 no export de mar/2026 (§3.16) | Operação (visão do pedido) | 0 | [DESENHO], substituído pela cadeia de SPAs [D13 §D] |
| Fatura antiga | único | Nova → Enviado ao cliente → Pago → Não pago | Financeiro | 0 | Padrão |
| Fatura inteligente (tipo 31) | `2` | Nova → Enviada ao cliente → Pago → Não pago | Financeiro | 0; BizProc 4480 "Pedido de Vendas - Teste Joaquim" | Teste. 100 campos de pedido e logística (status por área, Lalamove) |
| Documentos (assinatura) | `SMART_B2E_DOC_STAGE_12`, `_34`, `SMART_DOCUMENT_STAGE_4` | Rascunho → Aprovando → (Preenchendo campos) → Assinando → Resultado → Arquivado → Não assinado | RH / Jurídico | 0 | Funcionalidade de assinatura do Bitrix |
| Empresa e Contato | — | Sem funil | Cadastro | Sem automação por etapa. 6 BizProc de empresa e 5 de contato, todos manuais (CNPJ, WhatsApp, e-mail, carteira) | **Vivo** (cadastro) |

### 2.2 SPAs (Smart Process) por seção — nov/2026, 124 SPAs [D24 §2 e §4]

A coluna "Fluxo?" diz o papel na linha do tempo do pedido:
- **P** — caminho principal do pedido.
- **A** — apoio ou cadastro.
- **G** — gestão interna sem ligação com o pedido.
- **X** — vazio ou nunca configurado.

O desenho completo de cada SPA (funis com todas as etapas, processos, campos) está no **Apêndice A**.

| Seção (Solução Automatizada) | entityTypeId · nome | Funis (configurados/total) | Itens (25/11/26) | Fluxo? |
|---|---|---|---|---|
| **Artes** | 1114 Artes \| Criação | 2/4 | 5 | P |
| | 1118 Fechamento \| O.S | 1/3 | 1 | P |
| | 2042 Ficha \| Técnica \| Artes \| Fechamento | 0/1 | 0 | X |
| **Compras** (antiga) | 1186 Gestão \| Compras | 5/5 | 8 | P (substituída pela 2.0) |
| | 1370 Suprimentos \| Compras (insumos) | 5/5 | 1 | A |
| | 1440 Acompanhamentos \| Compras | 3/7 | 1 | P (antiga) |
| | 1444 Ordem \| Serviço (O.S. gravação/fabricação) | 3/3 | 2 | P (antiga) |
| | 1806 Prospecção \| Fornecedores (validação) | 1/2 | 2 | A |
| | 1998 Cotação \| Compras (planejamento, fechamento O.S., cotações) | 6/7 | 4 | P (antiga) |
| | 2074 Cotações \| Fornecedores | 2/4 | 4 | P (antiga) |
| **Compras \| 2.0** | 2212 Solicitação \| Revenda | 5/8 | 132 | **P** |
| | 2216 Ordem \| Compra | 3/6 | 27 | **P** |
| | 2226 Acompanhamento \| Pedidos | 5/7 | 26 | **P** |
| **Contas a Pagar** | 1136 Contas a Pagar \| Diário | 3/5 | 86 | **P** |
| | 1140 Auditoria \| Saídas | 0/11 | 0 | X |
| | 1752 Créditos \| Fornecedores (crédito XBZ) | 1/1 | 1 | A |
| | 1878 Contas a Pagar \| Futuro | 2/3 | 3 | G |
| | 1946 Gestão \| Contas \| Pagar | 0/1 | 1 | X |
| | 2268 Contas a Pagar Exemplo (régua Asaas) | 1/1 | 2 | X (teste) |
| **Contas a Receber** | 1238 Boleto Bancário | 2/4 | 96 | **P** |
| | 1242 PIX e Transferências | 2/3 | 0 | P (vazio) |
| | 1428 Auditoria \| Entradas | 0/2 | 0 | X |
| | 1470 NF \| Simples Remessa | 1/2 | 22 | **P** |
| | 1474 NF \| Faturamento | 3/3 | 2 | **P** |
| | 1674 Contas a Receber | 2/4 | 2 | P |
| | 2002 Contas \| Bancárias | 0/1 | 0 | X |
| | 2006 Análise \| Cadastro (crédito) | 1/3 | 0 | **P** |
| **Controladoria** | 1246 Centro \| Custos | 0/9 | 0 | X |
| | 1338 Plano de Contas | 0/1 | 1 | X |
| | 1432 Conciliação \| Bancária | 2/2 | 1 | G |
| | 1782 Jurídico · 1786 Contabilidade · 1794 Controle \| Patrimônio | 0/1 cada | 0 | X |
| | 1790 Gestão \| Notas Fiscais (por empresa emissora) | 0/6 | 0 | X |
| **Departamento Pessoal** | 1258 Férias · 1530 Controle \| Jornada · 1534 EPIs · 1538 Vale \| Transporte · 1556 Contratação · 1560 Desligamento · 1566 Compras · 1604 Gestão \| Empréstimos · 1798 Folha \| Pagamento · 2068 Solicit \| Pag \| DP | 12/25 | 8 | G |
| **Estoque \| Triagem** | 2178 Recebimento \| Estoque | 5/7 | 5 | **P** |
| | 2186 Armazenagem \| Estoque | 4/8 | 4 | P |
| | 2194 Inventário \| Estoque | 1/1 | 0 | G |
| **Estoque Triagem - Excluir** (substituída) | 1404, 1478, 1482, 1486, 1494, 1686, 2046 | 14/24 | 15 | P (antiga) |
| **Expedição** | 1502 Expedição \| Entradas (ID interno 194) | 1/3 | 1 | **P** |
| | 1506 Expedição \| Saídas (ID interno 196) | 3/5 | 4 | **P** |
| | 1510 Box \| Expedição \| Saídas | 2/6 | 2 | P |
| **Gestão \| Produtividade** | 1350 Task Score \| Pontuação · 1412 Remuneração \| Variável | 0/2 | 0 | X |
| **Gravação** | 1284 Fiber Laser · 1288 Laser CO2 · 1292 Laser UV · 1296 Silk Têxtil · 1300 Silk Vinílico/UV Plano · 1304 Silk Vinílico/UV Rotativo · 1308 Tampografia · 1312 Hot Stamping · 1970 Prensa Térmica · 1974 Corte Mídia · 1978 Sublimação Caneca · 1988 Decalque Forno · 1992 Aplicação Mídia · 2050 Silk Decalque · 1702 Telas/Clichês | 1 planejamento + 1 funil por máquina (estúdio) | 109 | **P** |
| | 1366 Compras \| Gravação · 1698 DTF Têxtil · 1756 REQ Materiais Gravação · 1778 DTF UV · 1958 Ficha Técnica Gravação (18 funis) | quase todos [NÃO CONFIG.] | 2 | X |
| **Inteligência \| Dados** | 1316 Empresas (Clientes) · 1320 Fornecedores · 1324 Transportadoras · 1328 Stakeholders · 1466 Produtos · 1816 Colaboradores de Concorrentes/Fornecedores · 1820 Concorrentes | 19/22 | 5.485 | A (cadastro) |
| **Limpeza \| Copa \| Conservação** | 1388 Compras · 1514 Limpeza (um funil por dia da semana) | 0/7 | 1 | X |
| **Logística** | 1218 Cotações \| Log | 1/3 | 890 | **P** |
| | 1222 Coletas \| Log | 3/5 | 5 | **P** |
| | 1226 Pagamentos \| Log | 1/2 | 2 | P |
| | 1230 Acompanhamentos \| Log | 1/5 | 22 | **P** |
| | 1234 Entregas \| Log | 4/6 | 1 | **P** |
| | 1452 Planejamentos \| Log | 1/4 | 73 | **P** |
| | 1690 Lalamove (ID interno 276) | 4/4 | 11 | **P** |
| | 1810 Validação \| Transporte | 2/2 | 0 | A |
| **Manuseio \| Embalagem** | 1518 Gestão \| Manuseio (planejamento + 10 times) | 11/11 | 0 | **P** |
| | 1744 Conserto \| Interno | 1/1 | 0 | P |
| | 2264 Box \| Manuseio | 1/2 | 0 | P |
| **RH \| Gestão de Talentos** | 1332 Banco \| Talentos · 1550 Recrutamento · 1570 Gestão \| Desenvolvimento · 1612 Onboarding · 1616 Treinamento · 1802 Endomarketing · 2038 Portal \| Colaborador · 2060 Gestão \| Disciplinar | 8/29 | 5 | G |
| **Tecnologia \| Processos** | 1262 Criação \| Acessos · 1266 Gestão \| Acessos · 1270 Auditoria \| Acessos · 1276 Manutenção Infra · 1280 Pagamentos TI · 1362 Compras TI · 1824 Modelagem \| Concorrentes · 2272 Gravação (teste) | 0/14 | 6 | X |
| **(sem seção)** | 1886 Gestão \| Resultados | 0/4 | 1 | X |
| | 1954 Follow Up \| Orçamentos | 1/4 | 0 | P (desenho) |
| | 2010 Comercial \| SDR | 0/3 | 0 | X |
| | 2018 Cotações \| Comercial (cotação feita pelo vendedor) | 2/8 | 11 | P |
| | 2034 Cotação \| Gravação \| Comercial | 0/1 | 1 | X |
| | **2054 Item \| Negócio** | 2/2 | 54 | **P** |
| | 2274 Negócio Distribuído \| Filiais / PAS | 1/1 | 26 | P |
| | 2280 Automações \| Execuções | 0/1 | 0 | X |
| | 2284 Item \| Orçamento (mockup por item) | 1/1 | 0 | P |

### 2.3 SPAs que existiam em 2025–mar/2026 e sumiram até nov/2026

Fonte: [SRV-064/065] e `~/projetos/_tmp/claude/manual/ps/bitrix-txt/pipelines_etapas_ordenadas.txt`.

| entityTypeId · nome (seção) | Desenho | O que virou |
|---|---|---|
| 1694 Lalamove - Compras (Compras) | Agendamentos Lalamove: solicitação → corridas agendadas → pendências; Histórico | Juntada à 1690 (o funil 876 de Agendamentos existe lá) — NÃO VERIFICADO |
| 1436 Pagamentos - Compras (Compras) | Solicitações Pag → Pagamentos Realizados → Comprovante Enviado → Validado Fornecedor | Substituída pelo funil PIX da 1136 + Ordem de Compra 2216 [RC2 C13] |
| 1424 Compras - Financeiro CP | Só a etapa inicial "Solicitações - Compras" | O Heflo a descrevia como peça antifraude; no export era quase só fábrica [SRV-HEFLO] |
| 2064 Logística - Compras | Solicitações de transporte de compras (normal/urgente) → levantamento de coleta → Lalamove / fornecedor… | Absorvida pelo robô 2454 da 2226 (§3.7) — NÃO VERIFICADO |
| 2026 Visão 360º - Pedidos (sem seção) | Pedido Emitido → Material Compro → Gravação → Manuseio → Expedição → Transporte → Entregue → Realizar Pós Venda | Substituída pelo funil 1722 da 2054 |
| 1490 Armazenamento, 1938 Box Entrada (Estoque) | Porta-pallet PP01 seções 1–10 | Virou a 2186 Armazenagem |
| 1966 Histórico Fretes, 2078 Cotação Transportadoras, 1380 Compras - Expedição, 1600 Compras - Artes, 1620 Manutenção - Artes, 1666 Material Publicitário (Catálogos, Fly), 1942 Histórico Pedidos (Asia Import), 1346 Metas, 1358 KPI, 1546 Gestão Gravação, 1898 Avaliação Testes, 2022 Agente IA Comercial SDR, 2084 Teste | Todas [NÃO CONFIG.] | Apagadas |

**Nomes e datas das SPAs apagadas antes de 2026 (C9-A-20):** entre 01/12/2025 (146 SPAs) e 02/12/2025 (147 SPAs), 8 SPAs foram apagadas: 1346 Metas, 1358 KPI, 1522 Seladora - Shrink, 1526 Seladora - Manual, 1600 Compras - Artes, 1620 Manutenção - Artes, 1666 Material - Publicitário e 1678 Box - Manuseio (depois veio a 2264 «Box | Manuseio»). No mesmo dia nasceram 9 SPAs sem nome e sem seção (2116–2122 e 2142–2150), que também não chegaram a nov/2026. Ainda existiam em 02/12/2025 e sumiram até nov/2026: 1374 Compras - Manuseio, 1392 Manutenção - Predial, 1396 Manutenção - Máquinas - Equipamentos, 1400 Compras - Manutenção, 1920 REQ - Materiais - Manutenção (seção 64 inteira), 1420 Compras - Financeiro - CR, 1542 Gestão - Manuseio, 1916 REQ - Materiais - Expedição, 1950 Relatórios - Financeiro - CR e 1962 Ficha - Técnica - Manuseio. A 1518 se chamava "Estúdios - Manuseio". O Manuseio chegou a ter uma SPA por tipo de seladora (Shrink e Manual), como a Gravação tem uma por técnica. Todas tinham só campos de sistema, sem campo próprio. Fontes: planilhas "CAMPOS_DOCUMENTO_BP_DESIGNER" (01/12/2025) e "LEVANTAMENTO_SPAs" (02/12/2025) do Drive "Automações - Bitrix24". (C9, v1.6)

Seções que existiam em 29/11/2025 e mudaram até nov/2026 [SRV-065] (data corrigida: a planilha [SRV-065] foi gerada em 29/11/2025, não em mar/2026; C9, v1.6):
- **62 MANUSEIO** tinha 9 SPAs; em 02/12/2025 já eram 6 (Seladora - Shrink, Seladora - Manual e Box - Manuseio apagadas entre 01 e 02/12/2025); em nov/2026 sobram 3.
- **64 MANUTENÇÃO** (4 SPAs) sumiu.
- **76 AGENTES IA** (2022) sumiu.
- **78 TESTE** (2084) sumiu.

---

## 3. (b) Cada kanban, na ordem do pedido: etapas, quem age, gatilho e automação

A ordem segue a vida do pedido. Os departamentos fora do pedido estão no §3.18–3.22. Nomes de pessoas e cargos vêm de [RV/RA/RC2/RL/RCP] (nov/2026) e [SRV-079] (mar/2026). Responsáveis fixos dentro de robôs são apontados como risco nas próprias fontes.

### 3.0 Captação — Lead (Comercial / SDR)
- **Etapas:** ver §2.1. Cinco nomes estão como "Nome": etapas sem nome [D24 §5.1; D13 A15].
- **Entrada:** telefonia (5 linhas: 10.293 leads de ligação), e-mail (5.385), Canal Aberto e app Whatcrm (linha 34: 1.217 leads) [D13 BX-01, BX-11].
- **Histórico (out/2023):** em 09/10/2023 foi testado o conector **PowerZap WhatsApp API** (plano de teste, número por QR Code, aba WhatsApp no contato, mensagem na linha do tempo, atividade de WhatsApp em regra de automação de etapa do negócio e campanha por segmento). Não foi adotado: o portal lido em 2026 não tem PowerZap; ficaram o app Whatcrm e o Canal Aberto. Em que portal foi o teste (o da Promo ou um de teste): NÃO VERIFICADO. (fonte: servidor `…\Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\image_2023-10-09_*.png`; C10-1-01) (C10, v1.7)
- **Automações:** BizProc 590 "Processar Lead" ao criar [D24 §3.3]. Robôs de aviso: na hora, em 24 h e ao chefe após 3 dias parado [D24 §3.1; D13 BX-03].
- **Quem age:** o responsável do lead; o chefe é avisado.
- **Saída:** "Convertido" vira contato, empresa ou negócio. Só 759 de 19.872 foram convertidos.

### 3.1 Orçamento (entidade QUOTE) — vendedor + Artes

Etapas em nov/2026, com `STATUS_ID` [AUD-ORC §1; RV]:

| # | Etapa | STATUS_ID | Quem age | Automação (gatilho → efeito) |
|---|---|---|---|---|
| 1 | ⚠ Solicitações \| Orçamento | `DRAFT` | Vendedor | Robô 486 / BizProc 4526: título "ORÇAMENTO - empresa - nº" (V1) |
| 2 | ⚡ Fazendo \| Orçamento | `SENT` | Vendedor | BizProc 4528: renomeia "nº \| ORÇAMENTO \| empresa"; **bug: o número vem vazio** [AUD-ORC §6] |
| 3 | ✨ Solicitação \| Layout | `UC_1AS4M3` | Vendedor pede arte | Robô 522: cria o cartão em **Artes \| Criação** (funil 52, "⏱ Aguardando"), copia os produtos, abre o chat do orçamento e avisa a coordenação, uma vez só (V3). O BizProc 4776 cria um cartão por produto em **Item \| Orçamento (2284)**, responsável Heloisa [FLX-ORC] |
| 4 | ⚡ Revisão \| Layout | `UC_E19GJC` | Vendedor | Robô 498: avisa o vendedor que a arte chegou (V4) |
| 5 | ⚠ Correção \| Layout | `UC_JYOJ5L` | Vendedor | Robô 1716: devolve o cartão de Artes para "Correção" com o motivo (V5) |
| 6 | ⚡ Revisão PDF \| Orçamento | `UC_SB5402` | Vendedor | Robô 1506: lembrete de conferência (V6). O PDF vem do n8n "Proposta Comercial PDF" (Gotenberg) (V8) |
| 7 | ✅ Enviar \| Orçamento \| Arte \| Cliente | `UC_C8RG8S` | Vendedor | Robô 1714: envia por WhatsApp (app Whatcrm, linha 44, em nome do usuário 1), por e-mail ou pelos dois, e move para Negociação. Sem canal marcado, volta para "Revisão PDF" (V7) |
| 8 | ✳ Negociação \| Valores \| Prazos | `UC_SVC109` | Vendedor | — (sem prazo nem lembrete; o BizProc 4852 "Fila \| Prazo e Cobrança" existe e não está ligado) |
| 9 | ⏱ Acompanhar \| Follow Up | `UC_GIH912` | Vendedor | — (a SPA 1954 Follow Up é só desenho) |
| 10 | ✅ Orçamento Aprovado \| Sucesso!!! | `APPROVED` | Vendedor (quando o cliente dá OK) | Robô 490: **cria o Negócio no funil 30** ("⚡ Validar Dados") com contato, empresa, campos e produtos (BizProc 2496, 2510, 2720) (V9) |
| 11 | ⚠ Infelizmente \| Perdemos a Negociação | `DECLAINED` | Vendedor | — (não registra motivo da perda) |

- **Outra entrada:** o n8n "GIFTS-STORE → Bitrix24 \| Orçamento + Gravação" cria ou atualiza o orçamento a partir do Promo Gifts / Gifts Store (V2) [RV].
- **Numeração:** BizProc 4836/4838/4840/4842 gera números "ORÇ-0n/26" e "NEG-n/26", com o ano fixo [RV; D24 §3.3].
- **Espelho Artes → Orçamento:** o BizProc 4558, no cartão de Artes, chama o 4508 no orçamento-pai, que grava `STATUS | CRIAÇÃO | ARTE`. Em 05/11/2026 foi ampliado de 8 para 14 ramos [AUD-ORC §4–5].
- **Plano Heflo/BPMN:** desenhava 14 etapas para o orçamento, com GERAR-PDF, ENVIADO e dois APROVADO [SRV-HEFLO; `01_CRM_ORCAMENTOS.bpmn`]. É plano, não configuração.

### 3.2 Artes \| Criação (SPA 1114) — Coordenação de Artes e designers

- **Quem age:** a coordenadora Heloisa Santos (usuário 5182, chefe de "Arte Criação") distribui e aprova; os designers do departamento "Arte - Criação (Design)" criam [RA; SRV-079].
- **Cartão duplo:**
  - funil **52** ✅ Coordenação (10 etapas): ⏱ Aguardando \| Fila \| Criação → ▶ Fila \| Criação \| Layouts → ⚠ Prioridades \| Criação \| Layout → ⚡ Em Criação \| Layout → ⚠ Correção \| Layout → ⚡ Aprovação \| Coordenador → ✅ Aprovado \| Coordenador → ✳ Layout \| Enviado \| Vendedor → ✨ Layout \| Aprovado \| Cliente → ⛔ Pendências;
  - funil **56** ✳ Designer (8 etapas): ▶ Fila → ⚠ Prioridades → ⚡ Em Criação → ⚠ Correção → ⚡ Aprovação \| Coordenador → ✅ Aprovado \| Coordenador → ✨ Layout \| Aprovado \| Cliente → ⛔ Pendências [D24].
- **Automações** [RA A1–A7; AUD-ORC §2]:
  - **Entrada:** robô 522 do Orçamento.
  - **"▶ Fila" e "⚠ Prioridades"** (robôs 754/764):
    - o designer escolhido precisa ser do departamento de Artes; senão o cartão volta para "Aguardando", com aviso (antes de 05/11 voltava **sem** aviso);
    - cria o cartão gêmeo no funil 56 e grava os ids cruzados;
    - prioridade ALTA faz o cartão nascer em "Prioridades".
  - **Designer → "⚡ Aprovação \| Coordenador"** (robô 1734): move o cartão da coordenação e anexa os mockups.
  - **"✅ Aprovado \| Coordenador"** (robô 1786): roda o BizProc 2406/4530 no orçamento, que leva o mockup e move o orçamento para "⚡ Revisão \| Layout"; o cartão da coordenação vai para "Layout \| Enviado \| Vendedor".
  - **Correção:** robô 1716 no orçamento → robô 756 move o cartão do designer para "Correção" com o motivo.
  - **SLA:** o BizProc 4810 "Artes \| SLA layout parado sem designer" (05/11) existe.
- **Buraco:** o orçamento aprovado não avisa Artes; nada leva o cartão a "✨ Layout \| Aprovado \| Cliente" [RA Furos].
- **Item \| Orçamento (SPA 2284, funil 1756):** MOCKUP \| PENDENTE → EM CRIAÇÃO → AGUARDANDO APROVAÇÃO → APROVADO → REPROVADO. Um cartão por produto, criado pelo BizProc 4776. 0 itens em nov/2026 [D24; FLX-ORC].

### 3.3 Negócio funil 30 "✅ Emissão \| Pedido" — vendedor + Financeiro (crédito)

| Etapa (nov/2026) | Quem age | Automação |
|---|---|---|
| ⚡ Validar Dados \| Emitir Pedido (`C30:NEW`) | Vendedor | Entrada vinda do robô 490 do orçamento. BizProc 4536 → n8n "Adicionar Dados da Empresa no Negocio" e "Buscar Empresa Endereço Entrega Diferente": completa CNPJ, razão social, IE e endereço. **Só roda se alguém disparar** (V10) |
| ⚠ Análise Cadastral \| 1ª Venda | Vendedor move; o Financeiro (Larissa Silva) analisa | Robô 1688: cria um cartão em **Análise \| Cadastro (SPA 2006)**, uma vez só (V11). **Nada obriga cliente novo a passar por aqui** [RV Furos] |
| ✅ Aprovado \| Financeiro | Financeiro | Recebe a volta da 2006 (BizProc 4596 / 3188) |
| ⚠ Desagrupar \| Ítens (sucesso) | Vendedor | Robô 736 (V12) cria, de uma vez: a **NF \| Faturamento (SPA 1474)**, responsável Clarkson Gabriel; um **Item \| Negócio (SPA 2054)** por produto; e o **Planejamento \| Log (SPA 1452)**, responsável Andressa Galvão. Desligados dentro dele: entrega por filial (cria a SPA 2274) e posts de comemoração |
| ⛔ Reprovado \| Financeiro (fracasso) | Financeiro | Recebe a volta "reprovado" da 2006 (BizProc 4598 / 3190) |

**Versão anterior** (29/11/2025, 12 etapas) [NARR linhas 2636–2647]:
1. `C30:NEW` VALIDAR-DADOS-EMITIR-PEDIDO
2. `UC_ITIYOG` SOLICITAÇÃO-ANÁLISE-CADASTRAL-1ª VENDA
3. `UC_Z84LTB` REPROVADO-FINANCEIRO
4. `UC_PRE8M2` APROVADO-FINANCEIRO
5. `UC_TXVFWI` GERAR-PDF-NEGÓCIO
6. `UC_TOG68B` REVISAR-NEGÓCIO
7. `UC_9T02IM` ENVIAR-NEGÓCIO-CLIENTE
8. `FINAL_INVOICE` AGUARDANDO-APROVAÇÃO-CLIENTE
9. `UC_GJ8KN2` NEGÓCIO-APROVADO-SUCESSO!
10. `UC_ZUZ7WP` NEGÓCIO/PEDIDO-DESAGRUPADO
11. `WON` ENVIAR-PEDIDO-COMPRAS
12. `LOSE` NEGÓCIO-DECLINOU

Nessa versão havia o passo **"pedido formalizado com o cliente"** (gerar PDF → enviar → aguardar aprovação). Na de 5 etapas ele sumiu: a formalização deixou de ter etapa. O export de mar/2026 já tinha as 5 etapas [SRV-077/079].

### 3.4 Análise \| Cadastro (SPA 2006) — Financeiro (crédito)
- **Funil 1270** ✅ Clientes: ⚠ Solicitação \| Análise \| Cadastro \| Clientes → ⚡ Validação \| Dados Receita → ⚡ Consulta \| Escavador → ⚡ Consulta \| Financeira → ✅ Crédito Aprovado → ⛔ Crédito Reprovado.
- Os funis 1718 (Fornecedores) e 1720 (Transportadoras) estão [NÃO CONFIG.] [D24].
- **Automações** [RCR2 A1–A3]:
  - o n8n consulta o Escavador (processos judiciais pelo CNPJ);
  - "Crédito Aprovado" roda o robô 2204 → BizProc 3188 no negócio, que vai para "Aprovado \| Financeiro";
  - "Crédito Reprovado" roda o robô 2206 → BizProc 3190.
- **Quem age:** Financeiro / análise de crédito (Larissa Silva).
- **Não existe:** campo de parcelamento permitido. A decisão "pode parcelar e em quantas vezes" do fluxo real do dono **não tem campo nem etapa** — NÃO VERIFICADO. Nenhuma fonte cita um campo assim.

### 3.5 Item \| Negócio (SPA 2054) — vendedor → Artes + Compras
- **Funil 1372** ✅ Item \| Negócio: Detalhamento \| Ítens \| Negócio → Enviar Pedido \| Compras → Mal sucedido.
- **Quem age:** o vendedor detalha o item (cor, gravação, quantidade).
- **Automações:**
  - BizProc 4542/4544 → n8n "Classificar Grupo Produto - SPA ITEM NEGOCIO" marca o `GRUPO | PRODUÇÃO` (Pronta Entrega Liso / Fabricado Liso / Fabricado Personalizado). **Nenhum robô inicia esse processo** (V13).
  - Em "Enviar Pedido \| Compras", o robô 1810 (V14, C1, A8), uma vez só, cria **em paralelo**:
    - o **Fechamento \| O.S (SPA 1118)** para Matheus Santos;
    - a **Solicitação \| Revenda (SPA 2212)** no funil do grupo de produção;
    - uma cotação de gravação quando é Pronta Entrega Liso.
    - Também avisa o vendedor de que mudanças passam a ir ao coordenador de Compras (V15).
  - **Sem `GRUPO | PRODUÇÃO`, a compra não nasce** [RV Furos].
- **Funil 1722** ⚡ Visão 360º \| Item (17 etapas, [DESENHO], ninguém move): Pedido \| Emitido → Cotação \| Compras → Compro \| Pronta Entrega → Transporte \| Externo → Transporte \| Interno → Triagem → Fabricação \| Fornecedor → Armazenado → Gravação \| Interna → Gravação \| Externa → Manuseio → Expedição → Transporte \| Cliente → Entregue → Pendência → Bem/Mal sucedido.
- **Negócio Distribuído \| Filiais / PAS (SPA 2274, funil 1744):** Pedidos → Separar \| Filial \| PA → Filial \| PA → Pedido \| Separado \| Filial \| PA → Pendência. 26 itens. Entrega por filial; o robô que a criava está desligado. O dono mandou descartar a regra D6 [D13 §D].

### 3.6 Fechamento \| O.S (SPA 1118) — Arte final (Coordenação de Arte Final)
- **Funil 54** (10 etapas): ▶ Solicitações \| Fechamento → ⏱ Fechamento \| Programado → ⚠ Fechamento \| Urgente → ⚡ Fechamento \| Diário → ✨ Realizando \| Fechamento → ⚠ Correção \| Fechamento → ⚡ Aprovação \| Compras → ✳ Fechamento \| Aprovado → ✅ Fechamento \| Finalizado → ⛔ Pendências.
- **Quem age:** Matheus Santos, chefe de "Fechamento O.S." [RA A8; SRV-079].
- **Automações:**
  - robô 3078 na entrada, com o aviso "já pode seguir… o setor de compras já foi acionado";
  - BizProc 4518 "Tiragem Adicionada": +2%, arredondado para cima [D24; SRV-HEFLO];
  - em "✅ Fechamento \| Finalizado", o robô 1458 grava o arquivo final da O.S. na **Ordem \| Compra (2216)** (A9);
  - o n8n "Sincronizar Data Limite de Despacho" escreve aqui.
- **Buraco:** a "⚡ Aprovação \| Compras" é manual e pode ser pulada [RA Furos].
- **Regra do dono sobre fabricado** (Design fecha a O.S. **antes** da compra): **não existe no Bitrix**. O robô 1810 dispara O.S. e compra ao mesmo tempo para todos os grupos [RV V14] — NÃO VERIFICADO se havia exceção para fabricado; nenhuma fonte cita.
- **Versão antiga:** funil 1460 "Planejamento \| Fechamento \| O.S" da SPA 1998 (12 etapas, terminando em "Arquivo \| Enviado \| Fornecedor \| Grav").

### 3.7 Compras 2.0 — Solicitação \| Revenda (2212) → Ordem \| Compra (2216) → Acompanhamento \| Pedidos (2226)

**Quem age** (nov/2026) [RC2]:
- conta Compras01 (responsável das solicitações);
- Engel Oliveira e Amanda Lima (Compras; Amanda na coordenação do acompanhamento);
- Danila Silva (Diretora Financeira), observadora em tudo.

Em mar/2026, a gestora de Compras era Vanessa e a coordenação, Thaina [SRV-079].

**2212 Solicitação \| Revenda — cotação** [D24; RC2 C1–C9]
- **Funil 1580 ✅ Cot \| Pronta Entrega \| Liso** — o único automatizado:

| Etapa | Automação |
|---|---|
| ▶ Solicitações \| Compras | Robô 2458 avisa o comprador |
| ✨ Reunião \| Alinhamento \| Comercial | — |
| ⚡ Levantamento \| Fornecedores | Robô 3010 → n8n "Criar SPAs por Fornecedor": um cartão por fornecedor (principal + secundários) |
| ✳ Lista \| Transmissão \| Fornecedores | Robô 3012: adiciona o produto, com trava |
| ⚡ Cotação \| Automática | — (sem robô) |
| ⚡ Cotação \| Semi-automática | Robô 2462: WhatsApp e/ou e-mail. **Aponta para a URL de teste do n8n** [D13 BX-13] |
| Ranking + Barato → Ranking + Rápido | Escolha humana (C7) |
| ✅ Fornecedor \| Selecionado | Robô 2468: cria a **Ordem \| Compra** e arquiva os perdedores em "⏱ Histórico \| Produto" |
| ⚠ Pendências | — |

- **1590** Cot \| Fabricado \| Personalizado (11) e **1592** Cot \| Fabricado \| Liso (10): mesmo rito, [DESENHO]. O item vendido cria o cartão aqui, mas nada roda depois.
- **1594** Cot \| Gravação (9): robôs 3242/3244/3246/3256. Seleciona a gravadora e **não cria ordem** (C9).
- **1632** Homologação \| Fornecedor (10, [DESENHO]): Validar → Receita → Escavador → Financeira → Street View → Google → Reclame Aqui → Motoboy presencial → Validado / Risco de Fraude.

**2216 Ordem \| Compra — pedido e pagamento** [RC2 C10–C16]
- **Funil 1596 ✅ Compras \| Pronta Entrega \| Liso:**

| Etapa | Automação |
|---|---|
| ✅ Ordem \| Compra | Robô 3060: traz o PIX do cadastro do fornecedor |
| ⚡ Pedido \| Automático | Robô 3062 → n8n: pedido pela API da **XBZ** ou da **SPOT** |
| ⚡ Pedido \| Semi-automático | Robô 3064: pedido por WhatsApp e/ou e-mail |
| ⏱ Pedido Realizado \| Ag. Pagamento | Robô 3066: cria a solicitação no **Contas a Pagar 1136** (Urgente ou Diário), uma vez só, e avisa Larissa Silva e Clarkson Gabriel |
| ✅ Pagamento Realizado | Recebe a volta da 1136 (robô 1280) |
| ⚡ Enviar Pagamento \| Fornecedor | Robô 3096: comprovante por WhatsApp ou e-mail |
| ✨ Pagamento Validado \| Fornecedor | Robô 3074: cria o **Acompanhamento \| Pedidos** (Amanda Lima) |
| ⛔ Solicitar \| Cancelamento \| Pedido | Robô 3076 → n8n cancela na XBZ ou na SPOT (SPOT pela URL de teste) |

- **1598/1600** Fabricado Personalizado/Liso ([DESENHO]): Ordem \| Compra → Solicitação \| Pag \| Entrada → Enviar \| Pedido \| Fornecedor → Pedido \| Enviado → Pedido \| Produção → Pendências. **Sinal pago antes de enviar o pedido.**
- **BizProc:** 4730 Valor Total, 4732 Tipo de Frete SPOT, 4734 Entrega SPOT.

**2226 Acompanhamento \| Pedidos — produção no fornecedor e liberação para coleta** [RC2 C17–C18]
- **Funil 1606 ✅ Pronta Entrega \| Liso:**

| Etapa | Automação |
|---|---|
| ⚡ Status Pedido \| Fornecedor | Robô 2440 define o transporte: XBZ = interno (depósito Cambuci); SPOT com coleta = interno; SPOT entregando = externo |
| ⚠ Pedido em Separação | — |
| ⚠ Em Transporte \| Fornecedor | — |
| ✅ Liberado para Coleta | Robô 2448 (XBZ pula para Solicitação \| Transporte) |
| ⏱ Em Rota de Entrega | — |
| ✅ Solicitação \| Transporte | Robô 2454: interno → cria a corrida na **Lalamove 1690** ("📦 COLETA AUTORIZADA"); externo SPOT → **Acompanhamentos \| Log 1230**; externo dos outros → **Cotações \| Log 1218** |
| ⛔ Pendências | — |

- **1608/1610** Fabricado (12 etapas, [DESENHO]): Pedido Enviado → Produção \| Prazo Normal → Risco de Atraso → Atrasada → Aprovação \| Peça Piloto → Finalizado Parcial/Total → Solicitação \| Pag \| Restante → Liberado \| Coleta \| Entrega → Pendências → Solicitação \| Transporte \| Log \| Compras.
- **1614** Gravação \| Interna e **1612** Gravação \| Externa ([DESENHO]): O.S. Enviada → Produção (3 faixas de prazo) → Peça Piloto → Finalizado → Liberado → (Pagamento, só na externa) → Solicitação \| Transporte.
- **Regras por tempo (n8n):**
  - status SPOT a cada 30 min (ligado);
  - status XBZ a cada 15 min (desligado);
  - "Sincronizar Data Limite de Despacho" replica a data em 5 SPAs (2054, 2212, 2216, 2226, 1118).

**Compras antiga** (SPAs 1186, 1370, 1440, 1444, 1998, 2074) [RCA; D24]
- É o desenho anterior, com 43 robôs vazios.
- **Vale resgatar:**
  - O.S. de gravação: funil 1464 da 1186 e funis 404/406/394 da 1444, com a etapa "Gravação \| Validou \| Recebimento";
  - ficha técnica de boné e as três aprovações (tecido, gravação, 1ª peça);
  - pagamento a fornecedor 50% na O.S. + 50% no despacho ou após a triagem;
  - registro do recebimento físico.
- **1370 Suprimentos** — compra de **insumos** (não revenda): solicitação → cotação → compra → fabricação. Não tem par no Compras 2.0.
- **1440 Acompanhamentos:** funis por importadora (XBZ, Spot, Asia Import), [NÃO CONFIG.].

### 3.8 Contas a Pagar \| Diário (SPA 1136) — Financeiro (pagamento a fornecedor e vales)

- **Quem age:** Larissa Silva (responsável); Danila Silva (observadora; chefe de "Contas a Pagar" em mar/2026); o usuário 14, Abner Pereira, aprova acima de R$ 3.000 [RCP R4, R6; SRV-079].
- **Funil 104 ✅ Contas \| Pagar \| PIX** (12 etapas) [D24; RCP]:

| Etapa | Automação |
|---|---|
| ⚠ Solicitação \| Pag \| Urgente / ⚡ Solicitação \| Pag \| Diário | Entrada pelo robô 3066 da Ordem de Compra. Acima de R$ 3.000, os robôs 1270/1272 abrem a tarefa de aprovação |
| ⚠ Automação \| Validar \| PIX | Robô 2028 → n8n "PIX - Validacao". **Bug: valida todas as chaves** [D12 N8-21] |
| ✅ Pagamento \| Autorizados | Robô 1274 avisa o aprovador |
| ⚡ Pagamento \| Automático | Robô 1276 → n8n "[1] Financeiro - recebe ordem" → segundo n8n → banco. **No PIX aponta para a URL de teste**: 33 itens parados, R$ 5.300,50 [D12 N8-22] |
| ⚠ Pagamento \| Manual | Pessoa do Financeiro |
| ⚠ Pagamento \| Não Realizado | — |
| ✅ Pagamento \| Realizado | Robô 1280: move a Ordem de Compra para "Pagamento Realizado" e avisa o solicitante |
| ▶ Enviar \| Comprovante \| Pag | Robô 1746: comprovante por WhatsApp (Evolution) ou e-mail |
| ✨ Arquivar \| Comprovante \| Pag (×2) | — |
| ⛔ Pendências | — |

- **Funil 912 ✅ Boletos** (10 etapas): robô de webhook em `DT1136_912:UC_YG2NJU` → n8n [D24 §3.1]. Sem aprovação nem validação [RCP].
- **Funil 1366 ⚡ Solicitações \| Pagamento \| PIX** (7 etapas): entrada de **vale de colaborador** pelo chatbot n8n "VALE RH" (desligado) [RCP R5].
- **Outros Financeiro CP** (§2.2): 1878 Futuro (contas e boletos a vencer); 1752 Créditos XBZ; 1140 Auditoria de Saídas (11 funis de fábrica: folha, fretes, gravações, Lalamove, Melhor Envio, INSS, FGTS, Simples).
- **Regra do dono "Compras só paga com autorização do Financeiro":** no Bitrix é a combinação do robô 3066 com a alçada de R$ 3.000 e a validação de PIX. **Boleto passa sem alçada** [RCP Furos].

### 3.9 Logística — Planejamento (1452) → Cotações (1218) → Coletas (1222) → Acompanhamentos (1230) → Entregas (1234); Lalamove (1690); Pagamentos (1226); Validação (1810)

- **Quem age:** Andressa Galvão, chefe de Logística (usuário 5140) [RL; SRV-079].
- 39 etapas com robô e 18 fluxos n8n ligados [RL Resumo].

| SPA · funil | Etapas em ordem | Gatilho de entrada | Automações |
|---|---|---|---|
| **1452 Planejamentos \| Log** · 424 | Solicitações \| Planejamento → Levantamento \| Transportadoras → Lista \| Transmissão → Cotação \| Automática → Cotação \| Semi-Automática → Ranking + Barato → Ranking + Rápido → Pré-Selecionada → Pendências | Robô 736 do negócio (pedido emitido), "PPLOG \| …" | Robô 2268 → n8n "Buscar Transportadoras". Robôs 4376/2270: um cartão por transportadora. **2272: cotação automática pela URL de teste, com o fluxo desligado.** 2274: mensagem. 2284 → "Sincronizar Data Limite" e arquiva os perdedores (L1–L4) |
| **1218 Cotações \| Log** · 188 | Material Liberado \| Transporte/Cotação → Levantamento \| Transportadoras → Lista / Transmissão → Cotação \| Automática → Cotação \| Semi-Automática → Ranking → Transporte Selecionado → Pendências | Robô 2454 da 2226 (compra, frete externo) ou material liberado para o cliente | 1094: puxa a pré-seleção. 1788: um cartão por transportadora. 1098: Braspress, Rodonaves, FedEx, Total Express, Jamef e Melhor Envio vão para a automática. 1100 → n8n "Cotação Automatica LOG". 1102: mensagem. n8n "Ranking". **1110 em "Transporte Selecionado"**: para cliente, cria **Acompanhamento 1230 + NF 1470 ou 1474 + Lalamove 1690**; para fornecedor, cria a **Coleta 1222** (L5–L11) |
| **1222 Coletas \| Log** · 190 Coleta \| Transportadoras | Agendamento → Solicitação Coleta → Coleta Agendada → Aguardando → Coleta Realizada → Solicitação \| Pagamento → Material Recebido \| Transportadora/Cliente → Pendências | Robô 1110 | Processo 3106 (não aberto). **"Material Recebido" (robô 1018) cria o Acompanhamento 1230 e a Expedição \| Entradas 1502** (L12) |
| 1222 · 202 ⚡ Programar \| Coletas | Transporte Selecionado → Solicitar Emissão NF → NF Emitida → Material Liberado Coleta → Análise Prazos → Coleta por Transportadora / Lalamove / Terceirizados → Pendências | — | "Solicitar Emissão NF" chama **URL de teste inexistente** |
| 1222 · 1654 ▶ Motorista Terceirizado | Localizar → Contratado → Validar → Aguardando → Realizada → Recebido → Pagamento → Recebido → Pendências | — | — |
| **1230 Acompanhamentos \| Log** · 194 | Material Recebido/Coletado → Trânsito → Em Trânsito \| Normal → Risco de Atraso → Atrasado → Material \| Entregue → Entrega \| Finalizada → Pendências | Robôs 1110, 1018, 2454 | 1488/1490/1492 → n8n "Acompanhar-Entrega-Rodonaves" a cada 2 h (**só Rodonaves**). 4436: comprovante ao vendedor (**URL de teste**). 1500: "Entrega Finalizada" cria o cartão em Entregas 1234 (L13–L14). As faixas de atraso não se movem por prazo |
| **1234 Entregas \| Log** · 212 Seleção \| Entrega | Chegou \| Filial Destino → Reanálise de Prazos → Entrega \| Transportadora / Motorista Terceirizado / Lalamove | Robô 1500 | Muda de funil |
| 1234 · 214, 216, 218 | 214 Transportadora: Entrega → Em Rota → Risco → Atrasada → Entregue → Pendências. 216 Motorista (15 etapas, com autorização de retirada e pagamento). 218 Validação de Motorista (documentos → videochamada → restrições jurídicas e financeiras → aprovado/reprovado) | — | **Copy SPA** 216 ↔ 218 (robôs 1034/1036/1030) [D24 §3.1] |
| **1690 Lalamove** (ID interno 276) · 730 ✅ Automático | 18 etapas: Solicitações → Agrupar Pedidos → Pedido Lalamove → Cotação → Fazer Pedido → Encontrando Motorista → Acrescentar Taxa Urgência → Motorista a Caminho Coleta → Trocar Motorista → Cancelar Pedido → Pendências (fora de rota/parado/risco) → Pedido Coletado → Motorista a Caminho Entrega → Pedido Entregue → Solicitações Pagamento → Pedidos Declinados → (repetidas) | Robô 2454 (compras), robô 1110 (cliente) | 11 robôs + 9 fluxos n8n: cotação válida por 5 min, pedido, urgência, troca, cancelamento, webhook de status e comprovante. A coleta no depósito cria entrada e saída na Expedição. Gatilho registrado em memória: `DT1690_730:UC_5XQMX0 → DT1502_474:UC_91T2ZK` [MEM-SPAS] — a etapa `UC_5XQMX0` não existe no funil 730; o robô real é «Pedido Coletado» `UC_ZD81JM` (C9, v1.6). BizProc 4492/4494/4496 (L15) |
| 1690 · 876 ⚡ Agendamentos, 1406 ▶ Manual, 878 ⏱ Histórico | Agendamento (11 etapas), Manual (8), Histórico (4) | — | 5 robôs no Agendamento. "Validação \| Dados" chama **URL inexistente**. Processo travado desde 11/03/2026 (`DYNAMIC_1690_382`) [D13 BX-10] |
| 1226 Pagamentos \| Log · 192 | Solicitações → Pagamentos Realizados → Comprovante Enviado → Validado Beneficiário → Pendências | — | **Nenhuma automação nem ligação ao CP**: frete pago fora da alçada [RL Furos] |
| 1810 Validação \| Transporte · 836 e 1368 | Validação de transportadora (Receita → Escavador → Financeira → Street View → Google → Reclame Aqui → Motoboy) e de motorista (… placa do veículo) | — | [DESENHO], nunca exigida |

### 3.10 Expedição \| Entradas (SPA 1502, ID interno 194) — recebimento do material na Promo
- **Funil 474 ✅ Recebimento:** ▶ Material Trânsito \| Expedição → ⚡ Material Trânsito \| Diário → ⚠ Remessa Recebida \| Conferência → ✅ Remessa Conferida \| Liberado → ⚡ Enviado \| Estoque / Triagem → ✅ Material Entregue \| Estoque / Triagem → ⛔ Pendências [D24].
- **Quem age:** Expedição de entrada; chefe Gabriel Souza (usuário 5296) em mar/2026 [SRV-079].
- **Entrada:** robô 1018 da Coleta 1222 ("Material Recebido") e a coleta Lalamove (1690 → `DT1502_474:UC_91T2ZK`) [RL L12/L15; MEM-SPAS].
- **Automações:** BizProc 4576 Adicionar Produtos e 4578 Nome Card. **Sem robô de etapa** [D24].
- **Confusão nas skills:** as skills `bitrix24-spa-expedicao` e `rodonaves-mcp-deep` tratam o ID interno "194" como se fosse o entityTypeId e descrevem etapas (AGUARDANDO_NF, NF_EMITIDA, EM_TRANSITO…) e campos `UF_CRM_194_*` de **despacho e rastreio**, que não existem no export [SRV-065 L88; D24].
  - O mapa EventCode Rodonaves → `DT1502_474:UC_*` é só "estágio **sugerido**" [`AUDITORIA_MCP_RODONAVES (d1367e).md`:1280-1297].
  - O código certo é **1502 = recebimento**. **O despacho é a 1506.**

### 3.11 Recebimento \| Estoque (SPA 2178) — triagem, conferência e conserto (Estoque/Triagem)

| Funil | Etapas em ordem | Automação |
|---|---|---|
| 1516 ✔ Recebimento | ✅ Remessa \| Entrada → ❎ Separação \| Pedidos → ⚠ Pedidos \| Desagrupados → ⚡ Conferência \| Pedido → ⚠️ Divergência \| Pedido → ☑ Enviado \| Triagem → ⛔ Pedido \| Parcial → ✅ Armazenagem → ❌ Pendência | — |
| 1568 ⚡ Triagem \| Itens | ⌚ Triagem \| Programada → ⚡ Urgente → ⚡ Diária → ✳ Em Triagem → ⛔ Repescagem \| Triagem → ⚡ Relatório \| Final → ⚠ Desagrupar \| Ítens → ♻ Ítens \| Conserto \| Interno → ✅ Peças \| Aprovadas → ❌ Peças \| Reprovadas | BizProc 4762 "Controle de Qualidade Produtos" (CQ com 4 repescagens [D24 §3.3]) |
| 1570 ♻ Conserto \| Interno | ⌚ Programado → ⚡ Urgente → ⌛ Diário → ✅ Pedido em Conserto → ✅ Peças \| Consertadas → ❌ Peças \| Sem Conserto | **Copy SPA** em `DT2178_1570:FAIL`: peça sem conserto vai para o funil 1566 Trocas |
| 1566 ⚠ Trocas \| Itens · 1572 ❌ Devolução \| Itens | Solicitações → Validar → Aprovação → Bem/Mal sucedido | — |

- **Quem age:** Estoque/Triagem — NÃO VERIFICADO. A varredura de mar/2026 não lista chefe de triagem nos 8 chefes citados.
- **Versão antiga** (seção "Estoque Triagem - Excluir"):
  - 1478 Estoque \| Entrada: classifica em Revenda Liso, Revenda Personalizado, Estoque Liso e Suprimento → triagem → etiqueta de código de barras → armazenamento;
  - 1482 Triagem: aprovadas/reprovadas/conserto/troca/devolução, e o funil 652 "Liberação \| Total/Parcial \| Gravação";
  - 1494 Trocas/Devoluções XBZ, até o crédito liberado.
- **Armazenagem (2186)**, sem robô:
  - 1530 Armazenagem \| Entrada: local → disponível / reservado / ocupado → armazenado;
  - 1562 Saída e 1662 Solicitação de Material: programada / urgente / diária → trânsito → entregue;
  - porta-pallet PP01 com 10 seções.
- **Inventário (2194):** 1ª, 2ª e 3ª contagem → divergência → ajustado.

### 3.12 Gravação (20 SPAs, um por técnica) — produção interna
- **Padrão** [D24 §4.12]:
  - um funil **Planejamento** (9 etapas): ▶ Criar \| Agendamento → ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Material Coletado → ⛔ Pendências → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado;
  - um funil **Studio** por máquina (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências.
- **Máquinas e estúdios:** Fiber FB01–04; Laser CO2 LC01–02; Laser UV LUV01; Silk Têxtil ST01–09; Silk Vinílico Plano SVP01–05; Rotativo SVR01–05; Tampografia TP01–04; Hot Stamping HS01; Prensa Térmica PRT-01–11; Corte Mídia CM01–03; Sublimação Caneca SC01–02; Decalque Forno FN01–04; Aplicação AP01–03; Silk Decalque SD01. Telas e Clichês (1702) têm funis de planejamento e de gravação.
- **Quem age:** Gravação; chefe Deive (usuário 24516) em mar/2026 [SRV-079].
- **Automações:** nenhum robô de etapa. 50 BizProc:
  - Adicionar Produtos, Nome do Card, Adicionar Tiragem, Atualizar Etapas;
  - **Aviso de Perdas** (ex.: 4708 na Fiber).
- **Entrada:** NÃO VERIFICADO. Nenhuma fonte cita robô que crie cartão de gravação a partir da triagem; o funil 652 "Liberação \| Gravação" da 1482 antiga é só desenho.
- **Ficha Técnica \| Gravação (1958):** 18 funis por técnica, [NÃO CONFIG.].

### 3.13 Manuseio \| Embalagem (SPA 1518) — "braço da gravação"
- **Funil 492 Planejamento \| Times:** Fila \| Manuseio → Agendado → Urgente → Diário → Em Manuseio → Bem/Mal sucedido.
- **Funis por time** (Manu 01–10, 10–11 etapas): Fila → Manuseio Diário → Em Manuseio → Aprovação \| Peça Piloto → Manuseio \| Finalizado → **Registro \| Percas** → Material \| Liberado \| Coleta → (Contagem) → Material \| Coletado → Pendências.
- **Quem age:** Manuseio; chefe Ana Maria (usuário 5302) em mar/2026 [SRV-079].
- 0 itens; sem robô.
- **Também:** 1744 Conserto \| Interno (9 etapas) e 2264 Box \| Manuseio (entrada com etapas sem nome).

### 3.14 Expedição \| Saídas (SPA 1506, ID interno 196) + Box (1510) — despacho
- **Funil 476 Despachar \| Material** (12 etapas): Material Liberado \| Expedição → Contagem → Agrupar \| Ítens \| Pedido → Pedido \| Reagrupado → Seleção Presente \| Comprador → Material \| Finalizado \| Relatório \| Final → Impressão \| Nota Fiscal \| Etiquetas → Conferência \| Final → Material \| Armazenado \| Box → Material \| Coletado → Bem sucedido → ⛔ Pendências.
- **1752** Despachar \| Filial: igual, sem reagrupar.
- **1476** Coletas \| Expedição: Futura / Diária / Atrasada → Pedido Coletado.
- **Quem age:** Expedição de saída; chefe Wesley (usuário 5298) em mar/2026 [SRV-079].
- **Automações:**
  - BizProc 4524/4614 Adicionar Produtos (EXP / N8N), 4616 Atualiza Status Produtos, **4618 Conferência de Produtos**, 4620 Nome do Card, **4622 Somar Volumes**;
  - **entrada pela NF:** em "NF Emitida", a NF 1474/1470 move o cartão da 1506 para a etapa de saída, com transportadora, número e arquivo da NF e data da coleta lida da 1218 [RCR2 N7].
- **Box 1510:** Box 01–16 → "Material \| Coletado \| Transportadora \| Lalamove".

### 3.15 NF \| Faturamento (1474) e NF \| Simples Remessa (1470) — Financeiro/Fiscal
- **1474 · funil 452:** Solicitações → Validação \| Tiragem \| Valores → Emissão \| Automática → Emissão \| Manual → NF \| Faturamento \| Emitida → Tipo \| Pagamento → Enviar \| Cliente → Validar \| Recebimento \| Cliente → NF \| Cancelar → Pendências.
- **1474 · outros funis:** 698 "Tipos \| Pagamento" (Boleto / PIX) e 1736 Histórico.
- **1470 · funil 450:** Solicitações → NF \| Validadas \| Ajuste \| Valor \| Peso → Emissão Automática → Manual → Emitida → Pendências.
- **Quem age:** Clarkson Gabriel (nota fiscal) [RV V12].
- **Entrada:** robô 736 do negócio (1474) e robô 1110 da cotação de frete (1470 ou 1474) [RCR2 N1].
- **Automações** [RCR2 N2–N9]:
  - robôs 1148/1238: frete próprio se não houver transportadora; natureza da operação pela empresa emissora × UF;
  - "Emissão Automática" → n8n `nfe-bling` (Bling por empresa: Brasil Marcas, João Batista, Joaquim Ataides) + etiqueta PDF;
  - "NF Emitida" libera a Expedição 1506 e o Acompanhamento 1230;
  - janela de cancelamento de 24 h (aviso em 20 h) e depois o histórico.
- **Modo fiscal herdado:** simples remessa (1470) **em produção**; faturamento (1474) **em URL de teste**. A carga saía com remessa e a NF de venda vinha depois da entrega, pela regra B14 "NF só depois da entrega" [D13 §D2; RCR1 B14].
- **Segunda geração** já fora do Bitrix: o n8n "Nota Fiscal \| Painel Financeiro" emite a partir do banco do Promo Finance V2 [RCR2 Resumo].

### 3.16 Cobrança — Boleto Bancário (1238), PIX e Transferências (1242), Contas a Receber (1674)
- **1238 · funil 236 Emissão Boleto:** Solicitações → Valores/Datas/Dados Validados → Emissão Automática → Manual → Boletos Emitidos → Enviar Cliente → Validar Recebimento → Pendências.
- **1238 · funil 1452 Status \| Pagamento:** Aguardando → Vence Essa Semana → Vence Hoje → Boletos Pagos → Vencido 01 Dia → 03 Dias → 07 Dias → Inadimplente. **Nenhum robô move por data** [RCR1 B10].
- **Automações:**
  - robô 1196 → n8n emite boleto (Inter, Sicoob, Asaas; por empresa pagadora; até 7 parcelas);
  - integração **Asaas** (sandbox, mar/2026) com webhook de baixa automática (PAYMENT_RECEIVED / OVERDUE) [RCR1 B3–B9].
- **Entrada:** à mão. Os fluxos que criavam o boleto a partir do negócio ou da NF estão desligados [RCR1 tabela De/Para].
- **Prazo de pagamento:** 21 ou 28 dias da entrega, ou 50/50.
- **1674 Contas a Receber** (SPA-mãe, nada a preenche):
  - funil 1418: Negócio Emitido → Entregue Parcial → Entregue Total → Faturado Parcial → Faturado Total;
  - funil 1420: Pedido \| Item → Produção → Entregue Parcial/Total [RCR2 CR1].
- **1432 Conciliação Bancária** (CP e CR): Conciliação → Auditada (automação/manual) → Discrepância (valor/data) → Transação Ausente (sistema/extrato) → Pendências. Sem robô.
- **Auditoria real:** planilhas ReceberBD 2025/2026 → `financeiro.vendas_unificadas` [RCR1 B13].

### 3.17 Pós-venda — Negócio funil 0 e Visão 360º (funil 42)
- **Funil 0:** Solicitação \| Pós Venda → Pós Venda \| Realizado \| Sucesso! → Pendências → Negócio Fechado → Cliente Declinou. [DESENHO]; nada cria cartão aqui.
- **Entrada desenhada:** o robô 4436 / n8n "Enviar Dados de Entrega - Pos Vendas" manda o comprovante ao **vendedor**, pela URL de teste [RL L14].
- **Funil 42 ⚡ Visão 360º \| Pedidos:**
  - nov/2026 (16 etapas): Planejamento \| Compras → Cotação \| Compras → Pedido \| Compro → Em Separação \| Fornecedor → Em Produção \| Fornecedor → Em Transporte \| Externo → Armazenado \| Aguardando Manuseio → Em Triagem → Pendência \| Troca → Armazenado \| Aguardando Gravação → Em Gravação \| Interna → Em Gravação \| Terceirizado → Em Manuseio → Expedição \| Saída → Pedido \| Entregue → Em Transporte \| Cliente;
  - "Em Transporte \| Cliente" estava como FRACASSO [D13 §D/A14];
  - IDs de 2025: `C42:NEW` … `C42:UC_5JSE3R` [NARR 2655–2671].
- **É a linha do tempo inteira do pedido num funil só**, mas nada o move. A operação real foi desmembrada em SPAs.
- **Sucessores:** SPA 2026 "Visão 360º - Pedidos" (apagada; tinha a etapa "Realizar Pós Venda") e funil 1722 da 2054.

### 3.18 Inteligência \| Dados (cadastros) — SDR / prospecção
- **1316 Empresas (Clientes):** funis 278 CNPJá, 828 Raspagem Instagram, 862 LinkedIn, 832 Agente IA (site → Instagram → LinkedIn → Facebook → Google Maps → CNPJá → validação → duplicidade → cadastro).
  - Robô em `DT1316_278:NEW` → n8n `/webhook/Empresas_Clientes`.
- **1320 Fornecedores:** 7 funis (CNPJá, Instagram, Facebook ×2, Google Maps, Agente IA, Planilhas).
  - Robôs em 280 e 846 → n8n.
- **1324 Transportadoras:** CNPJá, Guias, Agente IA.
  - Robô em 282.
- **1328 Stakeholders** (contatos por departamento, via LinkedIn e Instagram): 1.464 itens, movimentado até 16/07/2026.
- **1816 Colaboradores** e **1820 Concorrentes:** [DESENHO].
- **Todas:** Filtro/Seleção → Automação (CNPJá / raspagem) → Validação → Verificar Duplicidade → Cadastrando → Cadastrado / Já Cadastrado [D24 §4.13].

### 3.19 Comercial fora do pedido
- **1954 Follow Up \| Orçamentos:** funil 1430 Análise \| Perfil \| Comprador (rastreio de redes → pontos de conexão → perfil comportamental → objeções → dores do cargo e do ramo → Cadência 01/02/03). Funis de cadência [NÃO CONFIG.].
- **2018 Cotações \| Comercial:** cotação feita pelo vendedor antes do orçamento. Funis 1306 Pronta Entrega Liso e 1322 Gravação, com ranking. Funis por categoria (Bonés, Camisetas, Eletrônicos, Importados) [NÃO CONFIG.]. BizProc 4600/4604/4606.
- **2010 Comercial \| SDR** (Vendas Mensal, Follow Up, Listagem de Prospecção): [NÃO CONFIG.].
- **2034 Cotação \| Gravação \| Comercial:** [NÃO CONFIG.].

### 3.20 Departamento Pessoal e RH (gestão interna)
- **1556 Contratação:** 5 fases encadeadas por **Copy SPA**, 536 → 568 → 570 → 572 [D24 §3.1]:
  - Fase 1: documentos, pasta no Drive, exame;
  - Fase 2: agendamento e pagamento do exame, termo, envio à contabilidade;
  - Fase 3: assinatura;
  - Fase 4: acessos de TI, ponto, uniformes, EPIs, kit;
  - Fase 5: estação, entrega, início do onboarding.
- **1550 Recrutamento:**
  - funil 528: vaga → divulgação → inscritos → triagem → pré-selecionados → finalistas;
  - Fases 1–4 do processo seletivo, com consultas a restrições, Infosimples, Escavador, Maltego e OSINT. Robô `DT1550_544:UC_LUKMSE` → n8n RH-Escavador;
  - funil 534: bateria de testes.
- **Outras:**
  - 1258 Férias: RH → coordenador → diretor;
  - 1530 Atestados;
  - 1560 Desligamento;
  - 1604 Empréstimos: coordenador → RH → gestor;
  - 1798 Vales;
  - 1566 Compras do DP;
  - 1612 Onboarding: treinamentos Quem Somos, Fluxograma, Bitrix24, Whaticket, Gmail etc.;
  - 1570 Avaliações de experiência de 15/30/60/90 dias, [NÃO CONFIG.];
  - 1534 EPIs, 1538 VT, 1332 Banco de Talentos, 1616, 1802, 2038, 2060: [NÃO CONFIG.].

### 3.21 Tecnologia \| Processos, Limpeza, Produtividade, Controladoria
- **Tudo [NÃO CONFIG.]:**
  - acessos: criação de Gmail, Bitrix, Whaticket, PC e ponto; gestão; auditoria de computador, celular e aplicações;
  - backup e manutenção de infraestrutura; pagamentos e compras de TI;
  - limpeza (um funil por dia da semana);
  - Task Score, Remuneração Variável, Gestão de Resultados (Objetivos, Plano de Cargos e Salários, Avaliação);
  - Centro de Custos (9 categorias), Plano de Contas, Jurídico, Contabilidade, Gestão de NFs (por empresa emissora), Patrimônio [D24].

### 3.22 Fora dos SPAs
- **Documentos com assinatura** (B2E e Smart Document) [D24 §5.1].
- **Listas** de 2019 com aprovação: Pedido de Compra, Relatório de Despesas, Solicitações Gerais, Viagem, Deixar Aprovação.
- **Tarefas:** robôs de tarefas não foram lidos [D24 §1].
- **BizProc 5558** "Agente de IA de pontuação de chamadas" (23/10/2026).
- **Bot "Lia" / "ChatBot Joaquim com IA e Bitrix24"** no chat [D13 BX-15; RV].

---

## 4. (c) Como os funis se encadeiam

```
LEAD (telefonia/e-mail/Whatcrm) ──converter──► CONTATO/EMPRESA ──► ORÇAMENTO (QUOTE)
  Promo Gifts/Gifts Store ──n8n──► ORÇAMENTO
ORÇAMENTO ✨Solicitação|Layout ──robô 522──► ARTES|CRIAÇÃO 1114 (f.52 Coordenação) ──robôs 754/764──► f.56 Designer
                               ──BizProc 4776──► ITEM|ORÇAMENTO 2284 (1 mockup por produto)
ARTES f.52 ✅Aprovado|Coordenador ──robô 1786 / BP 2406→4530──► ORÇAMENTO ⚡Revisão|Layout   (espelho BP 4558→4508: STATUS|CRIAÇÃO|ARTE)
ORÇAMENTO ⚠Correção ──robô 1716 → 756──► ARTES (Correção, no cartão do designer)
ORÇAMENTO ✅Enviar ──robô 1714──► WhatsApp (Whatcrm l.44)/e-mail → ✳Negociação
ORÇAMENTO ✅Aprovado ──robô 490──► NEGÓCIO funil 30 ⚡Validar Dados
NEGÓCIO f.30 ⚠Análise Cadastral 1ª Venda ──robô 1688──► ANÁLISE|CADASTRO 2006 ──robôs 2204/2206 (BP 3188/3190)──► NEGÓCIO ✅Aprovado / ⛔Reprovado
NEGÓCIO f.30 ⚠Desagrupar|Ítens ──robô 736──┬─► NF|FATURAMENTO 1474
                                            ├─► ITEM|NEGÓCIO 2054 (1 por produto)
                                            ├─► PLANEJAMENTOS|LOG 1452 (cota e pré-seleciona transportadora)
                                            └─ (desligado) NEGÓCIO DISTRIBUÍDO 2274
ITEM|NEGÓCIO 2054 Enviar Pedido|Compras ──robô 1810──┬─► FECHAMENTO|O.S 1118 (arte final, Matheus)
                                                      └─► SOLICITAÇÃO|REVENDA 2212 (funil do GRUPO|PRODUÇÃO; + Cot|Gravação)
SOLICITAÇÃO 2212 ✅Fornecedor Selecionado ──robô 2468──► ORDEM|COMPRA 2216
FECHAMENTO O.S 1118 ✅Finalizado ──robô 1458──► ORDEM|COMPRA 2216 (arquivo final)
ORDEM 2216 ⚡Pedido Automático ──n8n──► API XBZ / SPOT
ORDEM 2216 ⏱Ag. Pagamento ──robô 3066──► CONTAS A PAGAR 1136 (PIX: alçada >R$3.000, valida PIX, paga por n8n→banco)
CONTAS A PAGAR 1136 ✅Realizado ──robô 1280──► ORDEM 2216 ✅Pagamento Realizado → comprovante ao fornecedor (robô 3096)
ORDEM 2216 ✨Pagamento Validado ──robô 3074──► ACOMPANHAMENTO|PEDIDOS 2226
ACOMPANHAMENTO 2226 ✅Solicitação|Transporte ──robô 2454──┬─► LALAMOVE 1690 (interno: XBZ/SPOT coleta em SP)
                                                           ├─► ACOMPANHAMENTOS|LOG 1230 (SPOT entrega)
                                                           └─► COTAÇÕES|LOG 1218 (demais)
COTAÇÕES 1218 Transporte Selecionado ──robô 1110──┬─ fornecedor → COLETAS|LOG 1222
                                                   └─ cliente → ACOMPANHAMENTO 1230 + NF 1470/1474 + LALAMOVE 1690
COLETAS 1222 Material Recebido ──robô 1018──► ACOMPANHAMENTO 1230 + EXPEDIÇÃO|ENTRADAS 1502
LALAMOVE 1690 (f.730) coleta no depósito ──► EXPEDIÇÃO|ENTRADAS 1502 («Pedido Coletado» DT1690_730:UC_ZD81JM → DT1502_474:UC_91T2ZK; C9, v1.6) e Saídas
EXPEDIÇÃO|ENTRADAS 1502 ✅Material Entregue Estoque/Triagem ──(manual? NÃO VERIFICADO)──► RECEBIMENTO|ESTOQUE 2178
RECEBIMENTO 2178 f.1568 Triagem → ✅Peças Aprovadas ──(NÃO VERIFICADO)──► GRAVAÇÃO (Planejamento da técnica) → Studio → MANUSEIO 1518 (time) 
RECEBIMENTO 2178 f.1570 Sem conserto ──Copy SPA──► f.1566 Trocas
NF 1474/1470 NF Emitida ──► EXPEDIÇÃO|SAÍDAS 1506 (etapa de saída + NF + data de coleta) e ACOMPANHAMENTO 1230
ACOMPANHAMENTO 1230 (Rodonaves a cada 2h) → Material Entregue ──robô 4436 (URL teste)──► vendedor (pós-venda)
ACOMPANHAMENTO 1230 Entrega Finalizada ──robô 1500──► ENTREGAS|LOG 1234
BOLETO 1238 ◄── à mão (fluxos desligados) ; NEGÓCIO funil 0 (pós-venda) ◄── nada
n8n "Sincronizar Data Limite de Despacho" ⇄ 2054, 2212, 2216, 2226, 1118 (+1452 na pré-seleção)
```

Fontes do diagrama: [RV], [RA], [RC2], [RCP], [RL], [RCR1/RCR2], [MEM-SPAS], [D24 §3.1]. As setas marcadas NÃO VERIFICADO não têm robô em nenhuma fonte: a passagem Expedição Entradas → Estoque → Gravação → Manuseio → Expedição Saídas dependia de alguém mover ou criar o cartão.

**Comparando com o fluxo real descrito pelo dono** (memória `ecossistema-sistemas.md`):

| Passo do dono | No Bitrix |
|---|---|
| Cliente aprova → Financeiro analisa crédito (restrição, parcelas) | Existe (funil 30 + SPA 2006), mas **opcional** (a etapa é escolhida à mão) e **sem campo de parcelamento** |
| Pedido formalizado por e-mail | Existia em 2025 (funil 30: gerar PDF / enviar / aguardar aprovação); **sumiu** na versão de 5 etapas |
| Compras + Design fecham a O.S.; liso = em paralelo, fabricado = O.S. antes da compra | Robô 1810 dispara O.S. e compra **sempre em paralelo**; a regra do fabricado não está automatizada |
| Logística traz o material → triagem → gravação → manuseio | Logística → 1502 automatizado; 1502 → 2178 → Gravação → Manuseio **sem robô** |
| Faturar + cotar frete → expedição | Cotação de frete planejada já na venda (1452) e repetida na liberação (1218); NF por robô (1110/736) → Bling → libera a 1506 |
| Compras só paga com autorização do Financeiro | Robô 3066 + alçada > R$ 3.000 + PIX validado; **boleto e frete (1226) ficam fora da alçada** |
| Financeiro emite boleto/NF e cobra atrasados | NF automatizada; boleto manual; régua de vencimento só desenhada |

---

## 5. (d) Campos personalizados relevantes

Totais: 2.566 campos. São 145 "#AUTOMAÇÃO" (só controle de robô; não migrar [D13 §D]). Negócio 68, Fatura 100, Empresa 152, Contato 45, Orçamento 28, Lead 9 [D24 §5.2].

| Entidade | Campos que carregam regra | Fonte |
|---|---|---|
| Orçamento | ENVIAR \| PROPOSTA \| ORÇAMENTO (canal), PRAZO \| ENVIAR ORÇAMENTO, PRIORIDADE \| ORÇAMENTO, ID Card Artes (Layout), STATUS \| CRIAÇÃO \| ARTE, DATA/HORA \| SOLICITAÇÃO \| ARTE, ARTE IGUAL \| PEDIDO ANTERIOR, PREVISÃO \| FECHAMENTO, TEMPERATURA \| NEGOCIAÇÃO, FORMA/PRAZO \| PAGAMENTO, FRETE, VALOR FRETE FOB PRÉ-NEGOCIADO, MOTIVO \| CORREÇÃO \| LAYOUT, BRIEFING \| LAYOUT, ARQUIVO \| LOGO, REPETIÇÃO \| PEDIDO, ORIGEM \| CLIENTE; `UF_CRM_CARD_ARTES_ID` (userfield 12044, trava do mockup) | [D24 §5.2; FLX-ORC] |
| Negócio | VENDEDOR \| CLOSER; os **10 STATUS por área** (COMPRA, ARTES FECHAMENTO, LOGÍSTICA, GRAVAÇÃO, MANUSEIO/EMBALAGEM, EXPEDIÇÃO SAÍDA, TRIAGEM, ESTOQUE, PAGAMENTO, FATURAMENTO); PRAZO NEGOCIADO \| FORNECEDOR/GRAVAÇÃO; VALOR UNITÁRIO NEGOCIADO \| FORNECEDOR/GRAVAÇÃO; FORNECEDOR \| PROD/GRAV \| SUGESTÃO COMERCIAL; COTAÇÃO \| FORNECEDOR/GRAVAÇÃO \| COMERCIAL; CNPJ/RAZÃO/IE/ENDEREÇO "VALIDADO?"; EXIGÊNCIA \| FATURAMENTO; DATA ENTREGA \| PEDIDO; DATA LIMITE \| DESPACHO \| ENVIO; ANÁLISE \| CADASTRO e STATUS \| ANÁLISE; NEGÓCIO DISTRIBUÍDO \| FILIAIS/PAS; TIPO DE NOTA DE TRANSPORTE; APROVAR \| 1ª PEÇA FÍSICA; Nº PEDIDO COMPRA \| CLIENTE; `UF_CRM_NUM_NEGOCIO`, `UF_CRM_NUM_ORCAMENTO_ORIGEM`; ORÇAMENTO (`UF_CRM_1765203480`) | [D24 §5.2; SRV-077] |
| Item \| Negócio 2054 | GRUPO \| PRODUÇÃO (Pronta Entrega Liso / Fabricado Liso / Fabricado Personalizado), "Automação executou?" | [RV] |
| Compras 2.0 | FORNECEDOR \| PRINCIPAL / SECUNDÁRIOS; ENVIAR \| COTAÇÃO \| FORNECEDOR; TÉCNICA/LOCAL/QDE CORES/TAMANHO da gravação; ENVIAR \| PEDIDO \| FORNECEDOR; PRIORIDADE \| PAGAMENTO; Nº PEDIDO \| FORNECEDOR; STATUS \| PEDIDO \| #XBZ; STATUS \| GERAL \| PEDIDO \| #SPOT; TIPO \| FRETE \| FORNECEDOR; TIPO \| TRANSPORTE; QUANTIDADE AJUSTADA (+) (tiragem +2%) | [RC2] |
| Contas a Pagar 1136 | CHAVE PIX / FAVORECIDO / TIPO PIX, BANCO \| CONTA \| PAGAMENTO (Inter, Sicoob, Asaas, Celcoin, Transfeera × Brasil Marcas / João Rosa / Joaquim Rosa), SOLICITANTE, COMPROVANTE, centro de custo e tipo de conta (vazios), MOTIVO \| PAG \| NÃO AUTORIZADO | [RCP] |
| NF 1474/1470 | BLING \| FATURAMENTO (empresa emissora), NATUREZA DA OPERAÇÃO, TIPO DE FRETE, TRANSPORTADORA, VOLUMES, PESO BRUTO/LÍQUIDO, ETIQUETA \| TRANSPORTE, NOTA FISCAL | [RCR2] |
| Boleto 1238 | BANCO \| CONTA \| FATURAMENTO, QUANTIDADE PARCELAS (1–7), PRAZO ENTRE PARCELAS (10–45 dias), VENCIMENTO, PRAZO \| PAGAMENTO (21/28 dias da entrega, 50/50), #ASAAS PAYMENT ID / LINK / PIX COPIA COLA / NOSSO NÚMERO, TIPO \| QUITAÇÃO | [RCR1] |
| Análise \| Cadastro 2006 | VENDEDOR \| SOLICITANTE, IDCARD NEGOCIO, STATUS DA AUTOMATIZAÇÃO N8N, processos 01–03 (tribunal, status, réu, autor, classe, assunto, valor) | [RCR2] |
| Lalamove 1690 | 96 campos `UF_CRM_276_*`: endereços, motorista, Order ID, taxa de urgência, comprovante | [MEM-SPAS; D24] |
| Fatura inteligente | WhatsApp/Telegram Group Id; os mesmos STATUS por área do negócio; dados Lalamove (Order ID, remetente, recebedor, peso); Envio Único ou por Filiais | [D24 §5.2] |
| Empresa | RAMO / GRUPO (NICHO) / TIPO (COOPERATIVA), RESPONSÁVEL ATUAL e HISTÓRICO \| CARTEIRA COMERCIAL, CLIENTE ATIVADO?, PODER DE COMPRA, dados CNPJá (F)/(C), códigos Bling por empresa, FORMA PAGAMENTO / PIX (fornecedor), TRANSPORTADORA PRINCIPAL/SECUNDÁRIAS, PRAZO DE TRANSPORTE POR TRECHO, CORES DO LOGO | [D24 §5.2] |
| Contato | perfil comportamental, hobbies, time, signo, filhos, cargo, RECEBE \| ORÇAMENTO \| PEDIDO, CPF/RG/CNH | [D24 §5.2] |
| Fechamento O.S 1118 | COORDENADOR \| FECHAMENTO, TÉCNICA, LOCAL e TAMANHO de gravação (01…), APROVAÇÃO \| PEÇA PILOTO, GRUPO \| COR \| ÍTEM, NUANCE | [D24 §4.1] |

---

## 6. (e) Qual sistema próprio substitui cada funil ou SPA

Situação dos substitutos: **[PLANEJADO]** em todos os casos. É o destino definido em [D24 §4] ("dono futuro" + item de plano) e [D13 §C], com as regras "Como replicar" de [RV/RA/RC2/RL/RCP]. Se cada app já tem o equivalente funcionando: **NÃO VERIFICADO aqui** — ver o dossiê de cada sistema.

**Pontes que ainda escrevem no Bitrix** — verificado por `ls supabase/functions` em 06/12/2026; comportamento NÃO VERIFICADO:

| Repositório (último commit na main) | Funções que falam com o Bitrix |
|---|---|
| Promo_Champions_V2.1 (358f1da28b, 2026-12-06) | `bitrix24-oauth`, `bitrix24-sync` |
| Promo_Gifts_V4 (801aba11a) | `bitrix-sync`, `sync-quote-bitrix` |
| Singu_V2 (62a2708b0) | `bitrix-outbound`, `bitrix24-webhook`, `evolution-bitrix-connector` |
| Promo_Lux_V2 (8713c4d9a) | `oracle-push-bitrix` |
| Zapp_Web_V2 (5c98993e0bd) | `bitrix-api` |
| Promo_Finance_V2 (1a48b2d38, 2026-12-04) | `bitrix24-sync`, `bitrix24-webhook`, `enviar-bitrix24-tributario`, `log-sped-bitrix24`, `sincronizar-anomalia-bitrix24`, `sync-profile-to-bitrix` |
| Fast_Gravacoes_V2 (36cbbec30) | `bitrix24-sync` |
| Loggi_Flow_V2 (371dc216) | `bitrix24-integration` |
| Lalamove_V2 (182063e1) | `bitrix24-oauth-callback`, `bitrix24-process-queue`, `bitrix24-sync` |
| Departamento_Pessoal_V3 (debdb838d1) | `sincronizar-bitrix` |
| Promo_Supply_V2, Estoki_V2, Promo_Design_V2, Task_Gifts_V2, Visao_V2 | nenhuma |

[D13 BX-04/BX-05]: essas pontes precisam parar, e "um script cria negócios a cada 2 s" (origem a descobrir entre ZAPP, Champions e Gifts).

| Bitrix (funil/SPA) | Sistema próprio | Item de plano / observação |
|---|---|---|
| Lead + telefonia + e-mail + Canal Aberto + Whatcrm | **SINGU V2** (leads, SI-09/10) + **Hello V3** (telefonia, D8) + **Zapp Web V2** (WhatsApp/e-mail) | BX-01, BX-11; portar as linhas antes (D29) |
| Empresas 1316, Stakeholders 1328, Transportadoras 1324, Fornecedores 1320, Colaboradores 1816, Concorrentes 1820, Prospecção Fornecedores 1806 | **SINGU V2 / Promo Lux V2** (fornecedor também no Supply; transportadora no Loggi) | SI-19..23, SU-46/47, LO-36 |
| Orçamento (QUOTE), Item \| Orçamento 2284, Cotações \| Comercial 2018, Cotação Gravação Comercial 2034 | **Promo Gifts V4** (gera orçamento, número e PDF) | GI-34/35; V1/V2/V8 |
| Envio da proposta (robô 1714 / Whatcrm) | **Zapp Web V2** do próprio vendedor | V7 "Corrigir" |
| Artes \| Criação 1114, Fechamento O.S 1118, Ficha Técnica Artes 2042 | **Promo Design V2** | DE-24; A1–A9 |
| Negócio funil 30, Item \| Negócio 2054, Negócio Distribuído 2274, funil 42 e Visão 360º 1722, pós-venda funil 0, Follow Up 1954, Comercial SDR 2010 | **Promo Champions V2.1** (dono do pedido, linha do tempo, pós-venda, metas) | CH-89/90; V9, V12, V14 |
| Análise \| Cadastro 2006 (crédito) | **Promo Finance V2** | FI-01..03; V11 "Corrigir: obrigatória" |
| Contas a Pagar 1136, 1878, 1946, 1752, 2268; Auditoria Saídas 1140 | **Promo Finance V2** | FI-06..12, FI-62..65, FI-73 |
| NF 1474/1470, Boleto 1238, PIX 1242, Contas a Receber 1674, Auditoria Entradas 1428, Contas Bancárias 2002 | **Promo Finance V2** (n8n "Nota Fiscal \| Painel Financeiro" já emite do banco do Finance) | FI-21..38, FI-66/67 |
| Controladoria: Centro Custos 1246, Plano de Contas 1338, Conciliação 1432, Jurídico 1782, Contabilidade 1786, Gestão NF 1790, Patrimônio 1794 | **Promo Finance V2** (Patrimônio: doc 19 "Patrimonio_Finance_V2") | FI-68..72 |
| Compras 2.0 (2212, 2216, 2226), Homologação 1632, Suprimentos 1370, Compras antiga (1186, 1440, 1444, 1998, 2074) | **Promo Supply V2** | SU-01..30, SU-44..50; resgates G1–G7 [RCA] |
| Planejamentos 1452, Cotações 1218, Coletas 1222, Acompanhamentos 1230, Entregas 1234, Pagamentos Log 1226, Validação 1810 | **Loggi Flow V2** | LO-01..25, LO-36 |
| Lalamove 1690 | **Lalamove V2** | LA-01..10 |
| Expedição Entradas 1502, Saídas 1506, Box 1510; Recebimento 2178 (com conserto), Armazenagem 2186, Inventário 2194; antiga "Estoque Triagem - Excluir" | **Estoki V2** | ES-01..18, ES-26..35 |
| Gravação (20 SPAs), Telas/Clichês 1702, REQ Materiais 1756, Ficha Técnica 1958; Manuseio 1518, Conserto 1744, Box Manuseio 2264 | **Fast Gravações V2** | FA-01..11, FA-17..33 |
| DP (1258, 1530, 1534, 1538, 1556, 1560, 1566, 1604, 1798, 2068), RH (1332, 1550, 1570, 1612, 1616, 1802, 2038, 2060), Produtividade (1350, 1412), Gestão Resultados 1886, Limpeza (1388, 1514) | **Departamento Pessoal V3** ("Sistema de DP") | DP-11..31 [doc 14 Segunda onda] |
| Tecnologia \| Processos (1262, 1266, 1270, 1276, 1280, 1362, 1824, 2272) | **nenhum** — "TI interno (fora do escopo)" | BX-18/19: apagar |
| Bot Lia (chat) | **Fator X** | BX-15 (D13) |
| Automações \| Execuções 2280 (log) | **Promo Ledger** (trilha de auditoria, doc 23) | BX-16/17 |
| Task Gifts V2 / Visão V2 | Nenhuma SPA é atribuída a eles em [D24]. [D13 §C onda 4] cita "Task Gifts, Visão" só como sistemas da segunda onda. "TASK GIFTS" aparece na cronologia do projeto [SRV-028] | NÃO VERIFICADO: provável substituto das **Tarefas** do Bitrix e da gestão por indicadores (Metas/KPI/Task Score) |

---

## 7. (f) O que existia no Bitrix e ainda NÃO tem sistema que o substitua

Ou que tem destino só no papel. Itens com destino "nenhum", "descartar" ou sem dono, e regras desenhadas que nenhum plano cobre de ponta a ponta:

1. **Tecnologia \| Processos** (8 SPAs: acessos, auditoria de acesso, backup, compras e pagamentos de TI): destino "fora do escopo / apagar" [D24 §4.18; D13 BX-18/19]. **Sem sistema.** A Fase 4 da Contratação (pedido de acesso de TI) depende disso.
2. **Documentos com assinatura eletrônica** (B2E e Smart Document) [D24 §5.1]: nenhum plano cita substituto — NÃO VERIFICADO.
3. **Listas com aprovação** (Relatório de Despesas, Solicitações Gerais, Viagem de Negócios, Deixar Aprovação) e **aprovações do Drive**: sem destino nos planos lidos — NÃO VERIFICADO.
4. **Tarefas do Bitrix** (17 abertas; robôs de tarefas não lidos) [D13 BX-10; D24 §1]: substituto não nomeado. Task Gifts é candidato — NÃO VERIFICADO.
5. **Telefonia**: depende da escolha da operadora/tronco do Hello V3 (D29 pendente) [D13 §E].
6. **Validação de fornecedor, transportadora e motorista** (Homologação 1632, 1806, 1810, 1234/218): planejada (SU-46, LO), mas no Bitrix **nunca foi exigida**. É regra nova a construir, não migração.
7. **Régua de cobrança e cadência** (1238 funil 1454 Fluxo de Cadência, B10, B12) e **Follow Up de orçamento** com prazo (BizProc 4852 não ligado): só desenho → "Construir" [RV; RCR1].
8. **Motivo de perda do orçamento**: não existia ("Construir") [RV].
9. **Parcelamento permitido na análise de crédito**: não existia campo [§3.4].
10. **Formalização do pedido com o cliente** (gerar PDF / enviar / aguardar aprovação do negócio): existia em 2025 e foi removida [§3.3]. No desenho novo, NÃO VERIFICADO em que sistema mora.
11. **O.S. antes da compra para fabricado**: nunca foi automatizada no Bitrix [§3.6].
12. **Passagem física Expedição Entradas → Triagem → Gravação → Manuseio → Expedição Saídas**: sem robô no Bitrix, e nenhuma fonte prova a automação. Destinos: Estoki + Fast. A ligação entre eles fica a conferir nos dossiês desses sistemas.
13. **Pagamento de frete** (Pagamentos \| Log 1226) fora da alçada do CP; **boleto de fornecedor sem aprovação** [RL; RCP]: lacuna de controle a fechar no Finance + Loggi.
14. **Rastreio só da Rodonaves** (as outras 5 transportadoras com API só cotam) [RL].
15. **Limpeza / Copa / Conservação**, **Endomarketing**, **Portal do Colaborador**, **Gestão Disciplinar**: destino DP V3 só como item de plano; no Bitrix eram [NÃO CONFIG.].
16. **Marketing / Material Publicitário** (SPA 1666 "Catálogos", "Fly Promocional", apagada) e **Importação** (só pasta no servidor): sem SPA ativa e sem sistema próprio nomeado [SRV-004; §8].

---

## 8. Departamentos sem kanban no Bitrix (e o que só o MCP autenticado confirmaria)

**Departamentos sem nenhum funil configurado** (só etapas de fábrica, ou nenhuma SPA):

| Departamento | Situação | Fonte |
|---|---|---|
| Marketing | Nenhuma SPA ativa. A 1666 Material Publicitário existiu sem configuração e foi apagada | [SRV-064; SRV-004 lista como "futuro"] |
| Importação (Asia Import etc.) | Nenhuma SPA. Funis "Status \| Pedidos \| Asia Import" (1440) e "Pedidos - Asia Import" (1942) [NÃO CONFIG.]. Só a pasta `Visão\Gestão\Departamentos\Departamento - Importação\` | [D24; SRV] |
| Produtos / Catálogo | SPA 1466 Produtos [NÃO CONFIG.]. Os 15.081 produtos ficavam no catálogo nativo (6.133 em nov/2026), dono Gifts | [D24; D13 §D] |
| Diretoria / Gestão por resultados | 1886 Gestão de Resultados e Metas/KPI [NÃO CONFIG.] | [D24; SRV] |
| Fiscal / Contábil, Jurídico | 1786, 1782, 1790 [NÃO CONFIG.] | [D24] |
| Tecnologia e Processos | 8 SPAs [NÃO CONFIG.] | [D24] |
| Confecção, Modelagem, Gestão por Processos, Agentes de IA, cobrança Fintech | Só "departamentos futuros" | [SRV-004] |
| SAC / Pós-venda | Só o funil 0 do negócio, sem robô | [D24] |
| Manutenção (de máquinas) | Seção 64 com 4 SPAs em nov–dez/2025; apagada até nov/2026 (C9, v1.6) | [SRV-065] |

**O que só o MCP do Bitrix24 (autenticado) ou a tela logada poderiam confirmar:**
1. **Robôs de etapa do Orçamento** — as fontes se contradizem (§9.1).
2. **Robôs de tarefas e de listas** — nunca lidos [D24 §1].
3. **Estado atual** (dez/2026) de cada funil — o último retrato é de 25–27/11/2026.
4. **Quem move os cartões entre Expedição Entradas, Triagem, Gravação, Manuseio e Saídas** — histórico de movimentação (`crm.stagehistory.list`).
5. **Os 5 BizProc ainda não abertos**, citados nas fontes: 2406, 3106, 3162, 4340, 2942.
6. **Se havia regra de "fabricado: O.S. antes da compra"** em algum processo manual.
7. **Responsáveis atuais de cada funil** — os nomes nos robôs são de nov/2026; os chefes de departamento, de mar/2026.

---

## 9. Conflitos entre fontes

1. **Robôs do Orçamento.** Três fontes:
   - [AUD-ORC]/[FLX-ORC] (05/11/2026): mediram que a etapa "✨ Solicitação \| Layout" cria o cartão de Artes e o chat por **regra de etapa**;
   - [RV] (26/11, lido na tela): lista os robôs 486, 522, 498, 1716, 1506, 1714 e 490 no Orçamento;
   - [D24 §3.1/§5.1] (27/11): diz "orçamentos (tipo 7) têm designer aberto e **zero robôs**".

   **NÃO VERIFICADO** qual vale. Provável falha de leitura da página do orçamento no D24: o robô 522 aparece citado também em [RA A1].
2. **Expedição "194" × "1502".** 194 é o ID interno do tipo; 1502 é o entityTypeId, e é **recebimento**. As skills `bitrix24-spa-expedicao` e `rodonaves-mcp-deep` estão erradas [SRV-065 L88]. Mesmo padrão: Lalamove entityTypeId 1690 = ID interno 276 (`UF_CRM_276_*`) [MEM-SPAS].
3. **Quantidade de SPAs:** 146/147 (nov–dez/2025, 18 seções) → 50 citadas na varredura de mar/2026 → 124 (nov/2026, 19 seções). SPAs foram apagadas e criadas (Compras 2.0, Recebimento 2178, Armazenagem 2186, Inventário 2194 e Box Manuseio 2264 são de 2026). O funil da 2194 segue o do desenho "Sistema de Estoque e Triagem V5.0" de 02/12/2025, cujos campos nunca foram criados (C9-A-13) (C9, v1.6).
4. **Funil 30:** 12 etapas em nov/2025 [NARR] → 5 em mar/2026 [SRV] e em nov/2026 [D24]. Resumos intermediários falam em 7.
5. **Funil 42:** 17 etapas com IDs em nov/2025 [NARR], 20 no export de mar/2026 [SRV] e 16 em nov/2026 [D24].
6. **Webhooks n8n do Bitrix:** 21 webhooks de saída [D13 cabeçalho]; 7 robôs de webhook no designer [D24 §3.1]; 20 chamadas n8n em BizProc [D13 §G]. São contagens de coisas diferentes, não erro.
7. **Etapas da skill `promo-process-flows`** (Recebimento → Qualificação → Cotação → Proposta → Negociação → Fechamento) e da skill `bitrix24-spa-expedicao` (AGUARDANDO_NF…): **não correspondem** a nenhum funil configurado. São genéricas.

---

## 10. Fontes consultadas

**Acervo** (`/home/joaquim_ataides/Acervo-IA/`):
- `projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/`:
  - `claude-planos-24-Auditoria_Bitrix_SPA_a_SPA.md` [D24] — §1–3 linhas 1–106; §4 linhas 107–1840; §5–7 linhas 1841–1885;
  - `claude-planos-13-Bitrix24.md` [D13];
  - `claude-planos-12-n8n.md` [D12], linhas 9–38 e apêndice 76–352.
- `projetos-claude/Ti01/BITRIX24 - AUTOMAÇÕES - JOAQUIM/docs/`:
  - `AUDITORIA_PIPELINES_ORCAMENTO_ARTES_2026-11-05.md` [AUD-ORC];
  - `claude-FLUXO_ORCAMENTO_ARTES_NATIVO_2026-11-05.md` [FLX-ORC].
- Artefatos "regras de negócio" de 26/11/2026, índice `acervo.sqlite` (tabela `itens`/`busca`). Ids: 9920 [RV], 9873 [RA], 9899 [RC2], 9941 [RCA], 9942 [RL], 9906 [RCP], 9887 [RCR1], 9895 [RCR2]. Caminho lógico `artefatos-claude/Ti01/artifacts/<uuid>` — a pasta está vazia no disco; o texto só existe no índice. Cópia extraída, com tokens mascarados, em `/home/joaquim_ataides/projetos/_tmp/claude/manual/ps/bitrix/regras/<id>.md`.
- Conversas:
  - `conversas/claude/Ti01/2025-12/2025-12-02_levantamento-de-spas-no-bitrix-via-webhook-ok_ade4244d.md` [LEV147];
  - `conversas/claude/Ti01/2025-11/2025-11-29_narracao-oficial_6f4dd639.md` [NARR], linhas 2600–2671.
- Memórias:
  - `memorias-claude/Ti01/areas/bitrix24-spas.md` [MEM-SPAS];
  - `memorias-claude/Ti01/areas/ecossistema-sistemas.md`.
- `projetos-claude/Ti01/MCP - RODONAVES/docs/AUDITORIA_MCP_RODONAVES (d1367e).md`, linhas 1280–1297.
- Índice do tema: `assuntos/bitrix24/LEIAME.md`.

**Skills** (`/home/joaquim_ataides/projetos/promo-brindes-claude-skills/`, commit 4542f0f 2026-12-03): `bitrix24-architecture`, `bitrix24-bizproc-automation`, `bitrix24-deal-pattern`, `bitrix24-spa-expedicao`, `promo-process-flows`, `rodonaves-mcp-deep` (SKILL.md). São genéricas ou erradas nos pontos do §9.2 e §9.7.

**Servidor** `\\192.168.1.200\Gestão\40 - SISTEMAS\`, lido por PowerShell; cópias em `/home/joaquim_ataides/projetos/_tmp/claude/manual/ps/copias/bitrix/` e texto em `/home/joaquim_ataides/projetos/_tmp/claude/manual/ps/bitrix-txt/`:
- `_Geral\APIs - Turbo 2026\Bitrix24 - Api\Turbo - 2026\`:
  - `VARREDURA-PORTAL-BITRIX24-PROMOBRINDES.md` [SRV-079];
  - `DOCUMENTACAO-MESTRE-BITRIX24.md` [SRV-077];
  - `CAMADA2-AUTOMACAO-BITRIX24.md` [SRV-076];
  - `bitrix24-full-extraction.json`, `portal-bitrix24-raw-data.json`.
- `_Geral\Claude + Bitrix24\Planilhas - Automações\`:
  - `Pipelines_Etapas_SPAs_Completo.xlsx` [SRV-064];
  - `Solucoes_x_SPAs_PromoBrindes.xlsx` [SRV-065];
  - `Analise_Completa_CRM_PromoBrindes.xlsx`, `SPAs_PromoBrindes_Completo.xlsx`, `Catalogo_Campos_SPAs_Solucoes.xlsx`.
  - Lista ordenada: `/home/joaquim_ataides/projetos/_tmp/claude/manual/ps/bitrix-txt/pipelines_etapas_ordenadas.txt`, 451 linhas.
- `Bitrix24\Projeto Bitrix 2026\`:
  - `HEFLO_TEMPLATE_PROMO_BRINDES (1).docx` [SRV-HEFLO];
  - `01_CRM_ORCAMENTOS.bpmn`;
  - `000 - Automações - Bitrix24 - Pipelines.xlsx`;
  - `000 - DEPARTAMENTOS - FUTUROS - IMPLEMENTAR.xlsx` [SRV-004];
  - `0000 - Tarefas - Geral\000 - Etapas - Cronologia - Projeto.xlsx` [SRV-028].
- `Bitrix24\Melhorias Bitrix26 - Abner + Joaquim\Melhorias - Bitrix26.xlsx`.
- `Bitrix24\LEIA-ME.txt`.
- `...\44 - Material a Processar\Mapeamento de Processos\Passo a Passo e Rotinas\`, rotina de Compras [SRV-045]. Os outros PDFs de rotina (Vendas, Atendimento, Artes, Financeiro, Logística, Prospecção) foram copiados e **não lidos a fundo**.

**Não abertos de propósito:** `04 - Dados`, `_Credenciais` e `tokens-atualizados.txt`. Arquivos com URL de webhook com token foram lidos sem transcrever o token.

**Repositórios:** só `ls supabase/functions` e `git log -1 origin/main` (§6).

---

# Apêndice A — Os 124 SPAs, funil por funil e etapa por etapa (nov/2026)

Gerado mecanicamente a partir de [D24 §4] (linhas 107–1840), sem edição de conteúdo.
- As listas de campos foram cortadas em ~420 caracteres; a lista completa está no D24.
- "não configurado" = 5 etapas de fábrica.
- "Nos planos" e "Veredito" usam os IDs de item dos planos de cada sistema (FI-, SU-, ES-, FA-, LO-, SI-, DE-, GI-, CH-, DP-, BX-).


### A.4.1 Seção Artes — dono futuro: Promo Design V2 (3 SPAs)

#### SPA 1114 · Artes \| Criação

- **Estado:** 5 itens · última movimentação 2026-02-17 · 4 funis (2 não configurados) · 28 etapas · 17 campos (5 de controle de automação)
- **Funis e etapas:**
  - `52` ✅ Artes \| Criação \| Coordenação (10 etapas): ⏱ Aguardando \| Fila \| Criação → ▶ Fila \| Criação \| Layouts → ⚠ Prioridades \| Criação \| Layout → ⚡ Em Criação \| Layout → ⚠ Correção \| Layout → ⚡ Aprovação \| Coordenador → ✅ Aprovado \| Coordenador → ✳ Layout \| Enviado \| Vendedor → ✨ Layout \| Aprovado \| Cliente → ⛔ Pendências
  - `56` ✳ Artes \| Criação \| Designer (8 etapas): ▶ Fila \| Criação \| Layouts → ⚠ Prioridades \| Criação \| Layout → ⚡ Em Criação \| Layout → ⚠ Correção \| Layout → ⚡ Aprovação \| Coordenador → ✅ Aprovado \| Coordenador → ✨ Layout \| Aprovado \| Cliente → ⛔ Pendências
  - `1698` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1376` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4506 Adicionar Produtos [manual, 2026-11-05]; 4558 Modelo de Processos de Negócios [ao editar, 2026-11-05]; 4810 Artes \| SLA layout parado sem designer [ao criar, 2026-11-05]
- **Campos (12 distintos):** DESIGN \| RESPONSÁVEL, COORDENADOR \| ARTES, DATA/HORA \| ENVIO \| ARTE \| APROVAÇÃO \| VENDEDOR, DATA/HORA \| ENVIO ARTE \| APROVAÇÃO \| COORDENADOR, MOTIVO \| CORREÇÃO LAYOUT, BRIEFING \| LAYOUT \| CRIAÇÃO, PRIORIDADE \| ARTES \| CRIAÇÃO, DATA/HORA \| SOLICITAÇÃO \| ARTE \| VENDEDOR, DATA/HORA \| DELEGAÇÃO \| DESIGN, ARTE \| IGUAL PEDIDO ANTERIOR, REPETIÇÃO \| PEDIDO, ARTES \| MOCK UP
- **Nos planos:** por nome em 04; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Design V2)

#### SPA 1118 · Fechamento \| O.S

- **Estado:** 1 itens · última movimentação 2026-03-26 · 3 funis (2 não configurados) · 20 etapas · 32 campos (0 de controle de automação)
- **Funis e etapas:**
  - `54` ✅ Fechamento \| O.S (10 etapas): ▶ Solicitações \| Fechamento → ⏱ Fechamento \| Programado → ⚠ Fechamento \| Urgente → ⚡ Fechamento \| Diário → ✨ Realizando \| Fechamento → ⚠ Correção \| Fechamento → ⚡ Aprovação \| Compras → ✳ Fechamento \| Aprovado → ✅ Fechamento \| Finalizado → ⛔ Pendências
  - `1268` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1462` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4518 Tiragem Adicionada [ao editar, 2026-11-05]; 4520 Adicionar Produtos [manual, 2026-11-05]; 4540 Nome do Card - Atualiza [ao editar, 2026-11-05]
- **Campos (32 distintos):** COORDENADOR \| FECHAMENTO, TÉCNICA \| GRAVAÇÃO \| PERSONALIZAÇÃO, LOCAL \| GRAVAÇÃO 01, TAMANHO \| GRAVAÇÃO 01, ATENÇÃO!, ARTES \| MOCKUP \| APROVADO, APROVAÇÃO \| PEÇA PILOTO, DATA ENTREGA \| PEDIDO, DATA LIMITE \| DESPACHO \| ENVIO, DATA/HORA \| NEGÓCIO, GRUPO \| COR \| ÍTEM, GRUPO \| PRODUÇÃO, MATERIAL \| EVENTO, NUANCE \| COR \| ÍTEM, QUANTIDADE \| PEDIDO, QUANTIDADE \| AJUSTADA (+),  …
- **Nos planos:** por id em 05
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Design V2)

#### SPA 2042 · Ficha \| Técnica \| Artes \| Fechamento

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1336` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DE-24 (05)**
- **Veredito:** Lacuna corrigida nesta versão → DE-24

### A.4.2 Seção Compras — dono futuro: Promo Supply V2 (7 SPAs)

#### SPA 1186 · Gestão \| Compras

- **Estado:** 8 itens · última movimentação 2026-02-28 · 5 funis (0 não configurados) · 43 etapas · 91 campos (0 de controle de automação)
- **Funis e etapas:**
  - `126` Compras \| Pronta Entrega \| Liso (11 etapas): Compras \| Pronta Entrega \| Liso → Pedido \| Automático → Pedido \| Semi-Automático → Pedido \| Realizado \| Aguardando Pagamento → Pagamento \| Validado \| Fornecedor → Solicitar \| Cancelamento \| Pedido → Status \| Pedido \| Fornecedor → Coleta/Entrega \| Autorizada → Pendências → Bem sucedido → Mal sucedido
  - `384` Compras \| Fabricado \| Personalizado (10 etapas): Compras \| Fabricado \| Personalizado → Solicitações \| Pagamento \| Entrada → Pagamento \| Realizado → Enviar \| Pedido \| Fornecedor → Pedido \| Enviado → Fornecedor \| Validou \| Recebimento \| Pedido \| Pagamento → Pedido \| Produção → Pendências → Bem sucedido → Mal sucedido
  - `124` Compras \| Fabricado \| Liso (10 etapas): Compras \| Fabricado \| Liso → Solicitações \| Pagamento \| Entrada → Pagamento \| Realizado → Enviar \| Pedido \| Fornecedor → Pedido \| Enviado → Fornecedor \| Validou \| Recebimento \| Pedido \| Pagamento → Pedido \| Produção → Pendências → Bem sucedido → Mal sucedido
  - `1464` O.S \| Gravação \| Pronta Entrega \| Liso (7 etapas): Enviar \| O.S. \| Gravação \| Pronta Entrega \| Liso → O.S \| Enviada \| Gravação → Gravação \| Validou \| Recebimento → Produção \| Programada → Pendências → Bem sucedido → Mal sucedido
  - `1190` Visão 360º \| Compras (5 etapas): Planejamento \| Compras → Preparar → Aprovação → Bem sucedido → Mal sucedido
- **Campos (91 distintos):** FORNECEDOR - SELECIONADO, DATA / HORA - PAGAMENTO, ESTOQUE - EXTERNO - PREVISÃO, COLETA - RETIRADA, BANCO - CONTA - PAGAMENTO, VALOR - PEDIDO R$, COMPROVANTE - PAGAMENTO, TIPO - CONTA, DATA - RETIRADO - ENVIADO - FINALIZADO, VALOR UNITÁRIO, VALOR TOTAL, FORMA - PAGAMENTO, ORDEM DE COMPRA, OBSERVAÇÕES - PEDIDO, EMITIR PEDIDO - GRUPO - EMPRESA, TIPO - ENTREGA - RETIRADA, FATURA, Nº PEDIDO C …
- **Nos planos:** por id em 03; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Não migrar (duplicado do Compras 2.0))

#### SPA 1370 · Suprimentos \| Compras

- **Estado:** 1 itens · última movimentação 2025-10-01 · 5 funis (0 não configurados) · 41 etapas · 1 campos (0 de controle de automação)
- **Funis e etapas:**
  - `308` Solicitações \| Compra \| Insumos (6 etapas): Solicitações \| Compra → Compras \| Validadas → Prazo \| Urgente → Prazo \| Normal → Bem sucedido → Mal sucedido
  - `408` Cotação \| Insumos (8 etapas): Cotação \| Insumos \| Pronta Entrega → Lista \| Transmissão \| Fornecedores → Cotação \| Manual → Resultado \| Cotações → Fornecedor \| Selecionado → Pendências → Bem sucedido → Mal sucedido
  - `410` Cotação \| Insumos \| Fabricados (8 etapas): Cotação \| Insumos \| Fabricado → Lista \| Transmissão \| Fornecedores → Cotação \| Manual → Resultado \| Cotações → Fornecedor \| Selecionado → Pendências → Bem sucedido → Mal sucedido
  - `412` Compra \| Insumos \| Pronta Entrega (9 etapas): Compras \| Insumos \| Pronta Entrega → Pedido \| Manual → Pedido \| Realizado \| Aguardando \| Pagamento → Pagamento \| Validado → Aguardando \| Liberação \| Coleta → Coleta \| Autorizada → Pendências → Bem sucedido → Mal sucedido
  - `414` Compra \| Insumos \| Fabricado (10 etapas): Compras \| Insumos \| Fabricado → Solicitações \| Pagamento → Pagamento \| Realizado → Enviar \| Pedido \| Fornecedor → Pedido \| Enviado → Fornecedor \| Validou \| Recebimento \| Pedido \| Pagamento → Pedido \| Produção → Pendências → Bem sucedido → Mal sucedido
- **Campos (1 distintos):** SOLICITANTE
- **Nos planos:** **resgatado agora como SU-44 (03)**
- **Veredito:** Lacuna corrigida nesta versão → SU-44

#### SPA 1440 · Acompanhamentos \| Compras

- **Estado:** 1 itens · última movimentação 2025-10-01 · 7 funis (4 não configurados) · 54 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `966` Status \| Pedidos \| XBZ — *não configurado (etapas de fábrica)*
  - `968` Status \| Pedidos \| Spot — *não configurado (etapas de fábrica)*
  - `970` Status \| Pedidos \| Asia Import — *não configurado (etapas de fábrica)*
  - `1448` Status \| Pedido \| Pronta Entrega \| Liso — *não configurado (etapas de fábrica)*
  - `386` Fabricação \| Produto \| Personalizado (12 etapas): Acompanhar \| Produção → Aprovação \| Peça Piloto → Produção \| Prazo \| Normal → Produção \| Risco \| Atraso → Produção \| Atrasada → Pedido \| Finalizado → Solicitação \| Pagamento \| Restante → Pagamento \| Validado \| Fornecedor → Material \| Liberado \| Coleta \| Entrega → Pendências → Bem sucedido → Mal sucedido
  - `392` Fabricação \| Produto \| Liso (11 etapas): Acompanhar \| Produção → Aprovação \| Peça Piloto → Produção \| Prazo \| Normal → Produção \| Risco \| Atraso → Produção \| Atrasada → Pedido \| Finalizado → Solicitação \| Pagamento \| Restante → Material \| Liberado \| Coleta → Pendências → Bem sucedido → Mal sucedido
  - `418` Fabricação \| Insumos (11 etapas): Acompanhar \| Produção → Aprovação \| Peça Piloto → Produção \| Prazo \| Normal → Produção \| Risco \| Atraso → Produção \| Atrasada → Pedido \| Finalizado → Solicitação \| Pagamento \| Restante → Material \| Liberado \| Coleta → Pendências → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como SU-48 (03)**; citado no doc 13 (plano de saída)
- **Veredito:** Lacuna corrigida nesta versão → SU-48

#### SPA 1444 · Ordem \| Serviço

- **Estado:** 2 itens · última movimentação 2025-10-30 · 3 funis (0 não configurados) · 20 etapas · 7 campos (0 de controle de automação)
- **Funis e etapas:**
  - `404` Fluxo \| Ordem de Serviço (8 etapas): O.S. \| Gravação → O.S. \| Fabricação → Solicitação \| Fechamento \| Padrão → Solicitação \| Fechamento \| Urgente → Solicitação \| Fechamento \| Diário → Pendências → Bem sucedido → Mal sucedido
  - `406` Ordem de Serviço \| Gravação (6 etapas): Gravação \| Selecionada \| Enviar \| O.S. → O.S. \| Enviada → Gravação \| Validou \| Recebimento → Pendências → Bem sucedido → Mal sucedido
  - `394` Ordem Serviço \| Fabricação (6 etapas): O.S \| Fabricação \| Enviar → O.S \| Enviada → Fornecedor \| Validou \| Recebimento → Pendências → Bem sucedido → Mal sucedido
- **Campos (7 distintos):** PRAZO - NEGOCIADO - GRAVAÇÃO, PRINT - COTAÇÃO - GRAVAÇÃO - COMERCIAL, STATUS - FECHAMENTO - O.S, VALOR - UNITÁRIO - NEGOCIADO - GRAVAÇÃO, VALOR - TOTAL - NEGOCIADO - GRAVAÇÃO, TÉCNICA - GRAVAÇÃO, QUANTIDADE - CORES
- **Nos planos:** **resgatado agora como SU-49 (03)**; citado no doc 13 (plano de saída)
- **Veredito:** Lacuna corrigida nesta versão → SU-49

#### SPA 1806 · Prospecção \| Fornecedores

- **Estado:** 2 itens · última movimentação 2025-11-29 · 2 funis (1 não configurados) · 17 etapas · 31 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1252` Prospecção \| Fornecedores — *não configurado (etapas de fábrica)*
  - `826` Validação \| Fornecedores (12 etapas): Validar \| Fornecedor → Validação \| Dados \| Receita → Consulta \| Escavador → Consulta \| Financeira → Imagens \| Google Street View → Comentários \| Google → Info \| Reclame Aqui → Validação \| Presencial \| Motoboy → Fornecedor \| Validado → Risco de Fraude \| Pendências → Bem sucedido → Mal sucedido
- **Robôs por etapa:** funil 826 `DT1806_826:PREPARATION` → [API & Webhooks] Request to API(Webhook): POST JSON n8n webhook.atomicabr.com.br/webhook/Escavador-Fornecedor {Nome_da_Fornecedor: UF_CRM_310_1764278702, Id_Kanban}
- **Campos (31 distintos):** ASSUNTO - PROCESSO 01, ASSUNTO - PROCESSO 02, ASSUNTO - PROCESSO 03, AUTOR - PROCESSO 01, AUTOR - PROCESSO 02, AUTOR - PROCESSO 03, CLASSE - PROCESSO 01, CLASSE - PROCESSO 02, CLASSE - PROCESSO 03, DATA INICIAL - PROCESSO 01, DATA INICIAL - PROCESSO 02, DATA INICIAL - PROCESSO 03, LINK - PROCESSOS, PROCESSO - 01, PROCESSO - 02, PROCESSO - 03, QUANTIDADE - PROCESSOS, RÉU - PROCESSO 01, RÉU …
- **Nos planos:** **resgatado agora como SU-46 (03)**
- **Veredito:** Lacuna corrigida nesta versão → SU-46

#### SPA 1998 · Cotação \| Compras

- **Estado:** 4 itens · última movimentação 2025-11-29 · 7 funis (1 não configurados) · 50 etapas · 46 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1254` Planejamento \| Compras (9 etapas): Solicitações \| Compras \| Revenda → Compras \| Tiragem \| Adicionada → Automação \| Separação \| Tipo \| Produto → Pronta Entrega \| Liso → Fabricado \| Personalizado → Fabricado \| Liso → Pendências → Bem sucedido → Mal sucedido
  - `1460` Planejamento \| Fechamento \| O.S (12 etapas): Fila \| Fechamento \| Pedidos \| Aprovados → Fila \| Fechamento \| Diário → Fila \| Fechamento \| Urgente → Realizando \| Fechamento → Correção \| Fechamento → Fechamento \| Em Aprovação \| Compras → Fechamento \| Aprovado \| Compras → Fechamento \| O.S. Finalizado → Arquivo \| Enviado \| Fornecedor \| Grav → Pendências → Bem sucedido → Mal sucedido
  - `1256` Cotação \| Pronta Entrega \| Liso (6 etapas): Cotação \| Pronta Entrega \| Liso → Fluxo \| Cotação \| Fornecedores → Fornecedor \| Selecionado → Pendências → Bem sucedido → Mal sucedido
  - `1258` Cotação \| Fabricado \| Personalizado (6 etapas): Cotação \| Fabricado \| Personalizado → Fluxo \| Cotação \| Fornecedores → Fornecedor \| Selecionado → Pendências → Bem sucedido → Mal sucedido
  - `1260` Cotação \| Fabricado \| Liso (6 etapas): Cotação \| Fabricado \| Liso → Fluxo \| Cotação \| Fornecedores → Fornecedor \| Selecionado → Pendências → Bem sucedido → Mal sucedido
  - `1458` Cotação \| Gravação (6 etapas): Cotação \| Gravação → Fluxo \| Cotação \| Gravação → Fornecedor \| Gravação \| Selecionado → Pendências → Bem sucedido → Mal sucedido
  - `1450` Visão 360º \| Cotação — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4500 Enviar Produtos para SPA Compras [manual, 2026-11-05]; 4502 Teste [ao criar, 2026-11-05]
- **Campos (46 distintos):** DATA LIMITE - DESPACHO - ENVIO, DATA/HORA - PEDIDO, MATERIAL - EVENTO, PRAZO - NEGOCIADO - FORNECEDOR - COMERCIAL, STATUS - FECHAMENTO - O.S, VALOR - UNITÁRIO - NEGOCIADO - FORNECEDOR, VENDEDOR, PRINT - COTAÇÃO - FORNECEDOR - COMERCIAL, COTAÇÃO - FORNECEDORES - COMERCIAL, QUANTIDADE - PEDIDO, QUANTIDADE - AJUSTADA (+), FORNECEDOR - PRINCIPAL, FORNECEDORES - SECUNDÁRIOS, FORNECEDOR - PROD  …
- **Nos planos:** por id em 05; falso positivo descartado: doc 05 cita o funil 1998 das Artes, não o SPA Cotação | Compras; **resgatado agora como SU-50 (03)**; citado no doc 13 (plano de saída)
- **Veredito:** Lacuna corrigida nesta versão → SU-50

#### SPA 2074 · Cotações \| Fornecedores

- **Estado:** 4 itens · última movimentação 2025-11-29 · 4 funis (2 não configurados) · 30 etapas · 34 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1432` Cotação \| Fornecedores (10 etapas): Cotação \| Fornecedores → Levantamento \| Fornecedores \| Secundários → Lista \| Transmissão \| Fornecedores → Cotação \| Semiautomática \| Fornecedores → Cotação \| Automática \| Fornecedor → Ranking \| Mais Barato → Ranking \| Mais Rápido → Fornecedor \| Selecionado → Bem sucedido → Mal sucedido
  - `1466` Cotação \| Gravação (10 etapas): Cotação \| Gravação → Levantamento \| Fornecedores \| Gravação → Lista \| Transmissão \| Gravação → Cotação \| Semiautomática \| Gravação → Cotação \| Automática \| Gravação → Ranking \| Mais Barato → Ranking \| Mais Rápido → Gravação \| Selecionada → Bem sucedido → Mal sucedido
  - `1468` Visão 360º \| Cotações — *não configurado (etapas de fábrica)*
  - `1442` Histórico \| Cotações \| Fornecedores — *não configurado (etapas de fábrica)*
- **Campos (34 distintos):** FORNECEDOR - PRINCIPAL, VALOR - UNITÁRIO, DATA/HORA - COTAÇÃO, MATERIAL - EVENTO, DATA/HORA - PEDIDO, DATA ENTREGA - PEDIDO, DATA LIMITE - DESPACHO - ENVIO, FORNECEDOR, GRUPO - COR - ÍTEM, VARIAÇÃO - COR - ÍTEM, NUANCE - COR - ÍTEM, QUANTIDADE - PEDIDO, QUANTIDADE - AJUSTADA (+), GRUPO - PRODUÇÃO, ARTES - MOCKUP - APROVADO, RAMO DE ATIVIDADE - FORNECEDOR - PRODUTO, FORNECEDORES - SECUNDÁR …
- **Nos planos:** **resgatado agora como SU-45 (03)**
- **Veredito:** Lacuna corrigida nesta versão → SU-45

### A.4.3 Seção Compras \| 2.0 — dono futuro: Promo Supply V2 (3 SPAs)

#### SPA 2212 · Solicitação \| Revenda

- **Estado:** 132 itens · última movimentação 2026-03-28 · 8 funis (3 não configurados) · 65 etapas · 105 campos (8 de controle de automação)
- **Funis e etapas:**
  - `1580` ✅ Cot \| Pronta Entrega \| Liso (10 etapas): ▶ Solicitações \| Compras → ✨ Reunião \| Alinhamento \| Comercial → ⚡ Levantamento \| Fornecedores → ✳ Lista \| Transmissão \| Fornecedores → ⚡ Cotação \| Automática → ⚡ Cotação \| Semi-automática → Ranking + Barato → Ranking + Rápido → ✅ Fornecedor \| Selecionado → ⚠ Pendências
  - `1590` Cot \| Fabricado \| Personalizado (11 etapas): Solicitações \| Compras → Cotação \| Fabricado \| Personalizado → Levantamento \| Fornecedores → Lista \| Transmissão \| Fornecedores → Cotação \| Automática → Cotação \| Semi-automática → Ranking + Barato → Ranking + Rápido → Pendências → Fornecedor \| Selecionado → Mal sucedido
  - `1592` Cot \| Fabricado \| Liso (10 etapas): Solicitações \| Compras → Cotação \| Fabricado \| Liso → Levantamento \| Fornecedores → Lista \| Transmissão \| Fornecedores → Cotação \| Semi-automática → Ranking + Barato → Ranking + Rápido → Pendências → Fornecedor \| Selecionado → Mal sucedido
  - `1594` Cot \| Gravação (9 etapas): ✅ Solicitações \| Gravação → Cotação \| Gravação → Levantamento \| Fornecedores → Lista \| Transmissão \| Fornecedores → Cotação \| Semi-automática → Ranking + Barato → Ranking + Rápido → ✅ Fornecedor \| Selecionado → ⚠ Pendências
  - `1632` Homologação \| Fornecedor (10 etapas): Validar \| Fornecedor → Validação \| Dados \| Receita → Consulta \| Escavador → Consulta \| Financeira → Imagens \| Google Street View → Comentários \| Google → Info \| Reclame Aqui → Validação \| Presencial \| Motoboy → Fornecedor \| Validado → Risco de Fraude \| Pendências
  - `1666` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1588` ⏱ Histórico \| Produto — *não configurado (etapas de fábrica)*
  - `1730` ⏱ Histórico \| Gravação — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4546 Adicionar Produtos [manual, 2026-11-05]; 4548 Adicionar Tiragem [manual, 2026-11-05]; 4550 Vincula Contato a Empresa [manual, 2026-11-05]; 4552 Adicionar Valor Total\|Unitário \| Produto [ao editar, 2026-11-05]; 4582 Adicionar Fornecedor [manual, 2026-11-05]; 4584 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4608 Adicionar Foto SKU Gravação [manual, 2026-11-05]; 4610 Adicionar Valor Total\|Unitário \| Gravação [ao editar, 2026-11-05]; 4612 Buscar Gravações [ao editar, 2026-11-05]
- **Campos (97 distintos):** REPETIÇÃO \| PEDIDO, FORNECEDOR \| PRINCIPAL, DATA/HORA \| NEGÓCIO, DATA ENTREGA \| PEDIDO, DATA LIMITE \| DESPACHO \| ENVIO, ARTES \| MOCKUP \| APROVADO, COMPROVANTE \| PAGAMENTO, DATA/HORA \| COTAÇÃO, DATA/HORA \| EMISSÃO PEDIDO \| FORNECEDOR, DATA/HORA \| STATUS \| PEDIDO \| FORNECEDOR, EMITIR PEDIDO \| GRUPO \| EMPRESA, EMPRESA \| FORNECEDOR, FORMA \| PAGAMENTO, LOCAL \| COLETA \| FOR …
- **Nos planos:** por id em 03; por nome em 03, 04
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Supply V2)

#### SPA 2216 · Ordem \| Compra

- **Estado:** 27 itens · última movimentação 2026-05-10 · 6 funis (3 não configurados) · 39 etapas · 116 campos (6 de controle de automação)
- **Funis e etapas:**
  - `1596` ✅ Compras \| Pronta Entrega \| Liso (8 etapas): ✅ Ordem \| Compra → ⚡ Pedido \| Automático → ⚡ Pedido \| Semi-automático → ⏱ Pedido Realizado \| Ag. Pagamento → ✅ Pagamento Realizado → ⚡ Enviar Pagamento \| Fornecedor → ✨ Pagamento Validado \| Fornecedor → ⛔ Solicitar \| Cancelamento \| Pedido
  - `1598` Compras \| Fabricado \| Personalizado (8 etapas): Ordem \| Compra → Solicitação \| Pag \| Entrada → Enviar \| Pedido \| Fornecedor → Pedido \| Enviado → Pedido \| Produção → Pendências → Bem sucedido → Mal sucedido
  - `1600` Compras \| Fabricado \| Liso (8 etapas): Ordem \| Compra → Solicitação \| Pag \| Entrada → Enviar \| Pedido \| Fornecedor → Pedido \| Enviado → Pedido \| Produção → Pendências → Bem sucedido → Mal sucedido
  - `1668` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1604` ⏱ Histórico — *não configurado (etapas de fábrica)*
  - `1738` Pedidos Cancelados — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4554 Adicionar Produtos [manual, 2026-11-05]; 4586 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4730 Valor Total Produtos [ao editar, 2026-11-05]; 4732 Tipo de Frete SPOT [ao editar, 2026-11-05]; 4734 Entrega SPOT [ao editar, 2026-11-05]
- **Campos (110 distintos):** ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?, OBSERVAÇÕES:, REPETIÇÃO \| PEDIDO, ARTES \| MOCKUP \| APROVADO, DATA/HORA \| COTAÇÃO, Nº NOTA FISCAL/FATURA, PRAZO \| NEGOCIADO \| FORNECEDOR, PRAZO \| NEGOCIADO \| GRAVAÇÃO, PRINT \| VALOR UNITÁRIO COM DESCONTO \| NEGOCIADO C/ VENDEDOR, RAMO DE ATIVIDADE \| FORNECEDOR \| PRODUTO, STATUS \| PEDIDO \| FORNECEDOR \| SECUNDÁRIO, TEXTO \| COTAÇÃ …
- **Nos planos:** por id em 03; por nome em 03, 12; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Supply V2)

#### SPA 2226 · Acompanhamento \| Pedidos

- **Estado:** 26 itens · última movimentação 2026-03-26 · 7 funis (2 não configurados) · 64 etapas · 56 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1606` ✅ Pronta Entrega \| Liso (7 etapas): ⚡ Status Pedido \| Fornecedor → ⚠ Pedido em Separação → ⚠ Em Transporte \| Fornecedor → ✅ Liberado para Coleta → ⏱ Em Rota de Entrega → ✅ Solicitação \| Transporte → ⛔ Pendências
  - `1608` Fabricado \| Personalizado (12 etapas): Pedido \| Enviado \| Fornecedor → Produção \| Prazo \| Normal → Produção \| Risco \| Atraso → Produção \| Atrasada → Aprovação \| Peça Piloto → Pedido \| Finalizado \| Parcial → Pedido \| Finalizado \| Total → Solicitação \| Pag \| Restante → Pedido \| Liberado \| Coleta \| Entrega → Pendências → Solicitação \| Transporte \| Log \| Compras → Mal sucedido
  - `1610` Fabricado \| Liso (12 etapas): Pedido \| Enviado \| Fornecedor → Produção \| Prazo \| Normal → Produção \| Risco \| Atraso → Produção \| Atrasada → Aprovação \| Peça Piloto → Pedido \| Finalizado \| Total → Pedido \| Finalizado \| Parcial → Solicitação \| Pag \| Restante → Pedido \| Liberado \| Coleta \| Entrega → Pendências → Solicitação \| Transporte \| Log \| Compras → Mal sucedido
  - `1614` Gravação \| Interna (11 etapas): O.S. \| Enviada \| Gravação → Produção \| Prazo \| Normal → Produção \| Risco \| Atraso → Produção \| Atrasada → Aprovação \| Peça Piloto → Pedido \| Finalizado \| Total → Pedido \| Finalizado \| Parcial → Pedido \| Liberado \| Coleta \| Entrega → Pendências → Solicitação \| Transporte \| Log \| Compras → Mal sucedido
  - `1612` Gravação \| Externa (12 etapas): O.S. \| Enviada \| Gravação → Produção \| Prazo \| Normal → Produção \| Risco \| Atraso → Produção \| Atrasada → Aprovação \| Peça Piloto → Pedido \| Finalizado \| Parcial → Gravação \| Finalizada \| Total → Pedido \| Liberado \| Coleta \| Entrega → Solicitação \| Pagamento → Pendências → Solicitação \| Transporte \| Log \| Compras → Mal sucedido
  - `1670` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1692` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4560 Adicionar Produtos [manual, 2026-11-05]; 4588 Nome do Card - Atualiza [ao editar, 2026-11-05]
- **Campos (56 distintos):** OBSERVAÇÕES:, REPETIÇÃO \| PEDIDO, ARTES \| MOCKUP \| APROVADO, Nº NOTA FISCAL/FATURA, STATUS \| PEDIDO \| FORNECEDOR \| SECUNDÁRIO, DATA/HORA \| ENTREGA \| FORNECEDOR, COMPROVANTE \| PAGAMENTO, DATA ENTREGA \| PEDIDO, DATA LIMITE \| DESPACHO \| ENVIO, DATA/HORA \| EMISSÃO PEDIDO \| FORNECEDOR, DATA/HORA \| NEGÓCIO, GRUPO \| COR \| ÍTEM, LOCAL \| COLETA, LOCAL \| COLETA \| RETIRADA \| ASI …
- **Nos planos:** por id em 03
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Supply V2)

### A.4.4 Seção Contas a Pagar — dono futuro: Promo Finance V2 (6 SPAs)

#### SPA 1136 · Contas a Pagar \| Diário

- **Estado:** 86 itens · última movimentação 2026-05-10 · 5 funis (2 não configurados) · 39 etapas · 74 campos (6 de controle de automação)
- **Funis e etapas:**
  - `104` ✅ Contas \| Pagar \| PIX (12 etapas): ⚠ Solicitação \| Pag \| Urgente → ⚡ Solicitação \| Pag \| Diário → ⚠ Automação \| Validar \| PIX → ✅ Pagamento \| Autorizados → ⚡ Pagamento \| Automático → ⚠ Pagamento \| Manual → ⚠ Pagamento \| Não Realizado → ✅ Pagamento \| Realizado → ▶ Enviar \| Comprovante \| Pag → ✨ Arquivar \| Comprovante \| Pag → ✨ Arquivar \| Comprovante \| Pag → ⛔ Pendências
  - `912` ✅ Contas \| Pagar \| Boletos (10 etapas): Solicitações \| Pagamento → Pagamentos \| Validados \| Autorizados → Pagamento \| Automático → Pagamento \| Manual → Pagamento \| Não Realizado → Pagamento \| Realizado → Envio \| Comprovante \| Pagamento → Comprovante \| Enviado → ✨ Arquivar \| Comprovante \| Pag → ⛔ Pendências
  - `1366` ⚡ Solicitações \| Pagamento \| PIX (7 etapas): ▶ Solicitação \| Pagamento → ⚠ Solicitação \| Pag \| Urgente → ⚡ Solicitação \| Pag \| Diário → ✅ Pagamento \| Realizado → ⛔ Pagamento \| Não Autorizado → ▶ Enviar Comprovante \| Favorecido → ⛔ Pendências
  - `1220` ⏱ Histórico \| Pagamentos — *não configurado (etapas de fábrica)*
  - `1700` ⛔ Pendências — *não configurado (etapas de fábrica)*
- **Robôs por etapa:** funil 912 `DT1136_912:UC_YG2NJU` → Webhook de saída: GET n8n webhook.atomicabr.com.br/webhook/049d…1af com valor, cod_boleto, arquivo_boleto, favorecido, CNPJ, comprovante, etapa, banco, id_crm, pipeline, id_externo, forma_pagamento, data_vencimento
- **Processos de negócio:** 4764 Validar Chave PIX [manual, 2026-11-05]; 4766 Validar Chave PIX Bloqueada [manual, 2026-11-05]
- **Campos (68 distintos):** ID COTAÇÃO \| PEDIDO, ACRÉSCIMO, NÚMERO PEDIDOS, SOLICITANTE, AGENDAMENTO \| PEDIDO \| FUTURO, CHAVE PIX \| FAVORECIDO, FAVORECIDO \| PIX, SOLICITANTE \| PAGAMENTO, COMPROVANTE \| PAGAMENTO, FORNECEDOR \| CREDOR, Nº PEDIDO \| FORNECEDOR, Nº NOTA FISCAL \| FORNECEDOR, BANCO \| CONTA \| PAGAMENTO, PAGAMENTO \| PEDIDO \| PERCENTUAL %, PADRÃO \| PAGAMENTO, TIPO \| CHAVE PIX, PAGAMENTO BOLETO  …
- **Nos planos:** por id em 00, 02, 12, 14, 15; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Finance V2) — o robô de webhook do funil 912 (pagamento → n8n) só foi lido agora (BX-20/N8-26)

#### SPA 1140 · Auditoria \| Saídas

- **Estado:** 0 itens · última movimentação nunca · 11 funis (11 não configurados) · 55 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `112` Auditoria \| Folha \| Pagamento — *não configurado (etapas de fábrica)*
  - `224` Auditoria \| Fretes — *não configurado (etapas de fábrica)*
  - `226` Auditoria \| Acerto \| Gravações — *não configurado (etapas de fábrica)*
  - `230` Auditoria \| Pagamentos \| Fornecedores — *não configurado (etapas de fábrica)*
  - `232` Auditoria \| Remuneração Variável — *não configurado (etapas de fábrica)*
  - `234` Auditoria \| Vale Transporte — *não configurado (etapas de fábrica)*
  - `512` Auditoria \| Lalamove — *não configurado (etapas de fábrica)*
  - `514` Auditoria \| Melhor Envio — *não configurado (etapas de fábrica)*
  - `516` Auditoria \| INSS — *não configurado (etapas de fábrica)*
  - `518` Auditoria \| FGTS — *não configurado (etapas de fábrica)*
  - `520` Auditoria \| Simples — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como FI-65 (02)**
- **Veredito:** Lacuna corrigida nesta versão → FI-65

#### SPA 1752 · Créditos \| Fornecedores

- **Estado:** 1 itens · última movimentação 2026-04-29 · 1 funis (0 não configurados) · 5 etapas · 6 campos (0 de controle de automação)
- **Funis e etapas:**
  - `784` Créditos \| XBZ (5 etapas): Crédito Disponível → Preparar → Aprovação → Bem sucedido → Mal sucedido
- **Processos de negócio:** 4726 Adicionar Produtos [manual, 2026-11-05]
- **Campos (6 distintos):** ORDEM \| COMPRA, FORNECEDOR, QDE. ÍTENS \| PEDIDO, QDE. ÍTENS \| COMPRO, QTD ITENS \| DEVOLUÇÃO, VALOR \| UNITARIO
- **Nos planos:** **resgatado agora como FI-63 (02)**
- **Veredito:** Lacuna corrigida nesta versão → FI-63

#### SPA 1878 · Contas a Pagar \| Futuro

- **Estado:** 3 itens · última movimentação 2025-10-29 · 3 funis (1 não configurados) · 18 etapas · 35 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1374` Contas \| Pagar \| Futuras (7 etapas): Contas \| Pagar \| Futuras → Contas \| Pagar \| Futuras \| Agendadas → Contas \| Pagar \| Futuras \| Pag \| Parcial → Contas \| Pagar \| Futuras \| Pag \| Quitadas → Pendências → Bem sucedido → Mal sucedido
  - `918` Boletos a Vencer (6 etapas): Caixa Entrada \| Análise → Pagamento \| Validade → Pagamento \| Não \| Validado → Pendências → Bem sucedido → Mal sucedido
  - `920` Impostos a Vencer — *não configurado (etapas de fábrica)*
- **Campos (35 distintos):** AQUISIÇÃO \| PRODUTOS \| MERCADORIA, CENTRO \| CUSTO, NEGÓCIO \| PEDIDO, Nº PEDIDO \| FORNECEDOR, TICKET \| PEDIDO \| ÍTEM, VALOR \| TOTAL \| PAGAR, VALOR \| PAGO, DATA/HORA \| PAGAMENTO \| REALIZADO, RESTANTE \| PAGAR, FORNECEDOR / CREDOR, FORMA \| PAGAMENTO, DATA \| VENCIMENTO \| PAGAMENTO \| RECORRENTE, TIPO \| CONTA, ORIGEM \| CONTA, FAVORECIDO, DATA \| VENCIMENTO \| CONTA, MATRIZ x F …
- **Nos planos:** **resgatado agora como FI-62 (02)**
- **Veredito:** Lacuna corrigida nesta versão → FI-62

#### SPA 1946 · Gestão \| Contas \| Pagar

- **Estado:** 1 itens · última movimentação 2025-10-20 · 1 funis (1 não configurados) · 5 etapas · 14 campos (0 de controle de automação)
- **Funis e etapas:**
  - `980` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos (14 distintos):** ORIGEM \| CONTA, FORMA \| PAGAMENTO, VALOR \| TOTAL \| DÉBITO, VALOR \| PAGO, VALOR \| RESTANTE (-), DATA/HORA \| PAGAMENTO, VALOR \| PAGAMENTO, COMPROVANTE \| PAGAMENTO, Nova data, VALOR \| PAGAMENTO \| 02, COMPROVANTE \| PAGAMENTO \| 02, DATA/HORA \| PAGAMENTO \| 02, VALOR \| PAGAMENTO \| 03, COMPROVANTE \| PAGAMENTO \| 03
- **Nos planos:** **resgatado agora como FI-64 (02)**
- **Veredito:** Lacuna corrigida nesta versão → FI-64

#### SPA 2268 · Contas a Pagar Exemplo

- **Estado:** 2 itens · última movimentação 2026-01-21 · 1 funis (1 não configurados) · 9 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1732` Pipeline padrão (9 etapas): Aguardando Pagamento → Gerar Cobrança no Asaas → Erro na Emissão do Boleto → Dia do Vencimento → Atraso até 29 dias → Atraso + de 30 dias → Atraso + de 60 dias → Fatura Paga → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 06; falso positivo descartado: doc 06 cita o robô 2268, não o SPA Contas a Pagar Exemplo; **resgatado agora como FI-73 (02)**
- **Veredito:** Lacuna corrigida nesta versão → FI-73

### A.4.5 Seção Contas a Receber — dono futuro: Promo Finance V2 (8 SPAs)

#### SPA 1238 · Boleto Bancário

- **Estado:** 96 itens · última movimentação 2026-03-11 · 4 funis (2 não configurados) · 30 etapas · 46 campos (0 de controle de automação)
- **Funis e etapas:**
  - `236` ✅ Emissão Boleto (10 etapas): Solicitações \| Emissão \| Boleto → Valores \| Datas \| Dados \| Validados → Emissão \| Automática → Emissão \| Manual → Boletos \| Emitidos → Enviar \| Cliente → Validar \| Recebimento \| Cliente → Pendências → Bem sucedido → Mal sucedido
  - `1452` ⚡ Status \| Pagamento \| Boleto (10 etapas): Aguardando \| Pagamento → Vence \| Essa Semana → Vence \| Hoje → Boletos \| Pagos → Vencido \| 01 Dia → Vencido \| 03 Dias → Vencido \| 07 Dias → Inadimplente → Bem sucedido → Mal sucedido
  - `1454` ⚠ Fluxo de Cadência \| Cobrança — *não configurado (etapas de fábrica)*
  - `1456` ⏱ Histórico \| Boletos — *não configurado (etapas de fábrica)*
- **Campos (45 distintos):** NF \| FATURAMENTO, RAZÃO SOCIAL, CNPJ, CEP, ENDEREÇO, CIDADE, ESTADO, NEGÓCIO, BANCO \| CONTA \| FATURAMENTO, PARCELA 01, VALOR R$, VALOR \| DESCONTO, VENCIMENTO \| BOLETO, QUANTIDADE PARCELAS, PRAZO \| PAGAMENTO, VALOR \| TOTAL \| NEGÓCIO, VALOR \| ÍTENS \| ENTREGUES, VALOR \| TOTAL \| FATURADO, VALOR \| FRETE PRÉ NEGOCIADO, VALOR \| FRETE \| FOB, DATA \| VENCIMENTO \| 1ª PARCELA, PRAZO  …
- **Nos planos:** por id em 02; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Finance V2)

#### SPA 1242 · PIX e Transferências

- **Estado:** 0 itens · última movimentação nunca · 3 funis (1 não configurados) · 15 etapas · 1 campos (0 de controle de automação)
- **Funis e etapas:**
  - `238` ⏱ Programação \| Pix e Transferência (5 etapas): Programar \| Datas → Datas \| Programadas → Pendências → Bem sucedido → Mal sucedido
  - `700` Agendado \| Janeiro \| 2026 (5 etapas): Agendados → Pagos → Em Aberto → Bem sucedido → Mal sucedido
  - `702` Agendado \| Fevereiro \| 2026 — *não configurado (etapas de fábrica)*
- **Campos (1 distintos):** NOTA FISCAL
- **Nos planos:** por id em 02
- **Veredito:** Já estava nos planos (vazio; dono futuro Promo Finance V2)

#### SPA 1428 · Auditoria \| Entradas

- **Estado:** 0 itens · última movimentação nunca · 2 funis (2 não configurados) · 10 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `336` Auditoria \| Boletos — *não configurado (etapas de fábrica)*
  - `508` Auditoria \| Pix e Transferências — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como FI-66 (02)**
- **Veredito:** Lacuna corrigida nesta versão → FI-66

#### SPA 1470 · NF \| Simples Remessa

- **Estado:** 22 itens · última movimentação 2026-04-29 · 2 funis (1 não configurados) · 13 etapas · 24 campos (5 de controle de automação)
- **Funis e etapas:**
  - `450` Nota Fiscal \| Simples Remessa (8 etapas): Solicitações \| NF \| Simples Remessa → NF \| Validadas \| Ajuste \| Valor \| Peso → Emissão \| Automática → Emissão \| Manual → NF \| Simples Remessa \| Emitida → Pendências → Bem sucedido → Mal sucedido
  - `1750` Histórico \| NF \| Emitidas — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4754 Adicionar Produtos [manual, 2026-11-05]
- **Campos (19 distintos):** NEGOCIO, ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?, CNPJ, RAZÃO SOCIAL, INSCRIÇÃO ESTADUAL, ENDEREÇO, CEP, CIDADE, ESTADO, ETIQUETA \| TRANSPORTE, NATUREZA DA OPERAÇÃO, BLING \| PARA EMITIR NOTA, VALOR FRETE \| TRANSPORTADORA, VOLUMES, PESO BRUTO \| VOLUMES, PESO LIQUIDO \| VOLUMES, NOTA FISCAL, TRANSPORTADORA, TIPO DE FRETE
- **Nos planos:** por id em 02, 15; por nome em 06, 12; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Finance V2)

#### SPA 1474 · NF \| Faturamento

- **Estado:** 2 itens · última movimentação 2026-05-04 · 3 funis (0 não configurados) · 20 etapas · 28 campos (7 de controle de automação)
- **Funis e etapas:**
  - `452` Emissão \| NF \| Faturamento (12 etapas): Solicitações \| NF \| Faturamento → Validação \| Tiragem \| Valores → Emissão \| Automática → Emissão \| Manual → NF \| Faturamento \| Emitida → Tipo \| Pagamento → Enviar \| Cliente → Validar \| Recebimento \| Cliente → NF \| Cancelar → Pendências → Bem sucedido → Mal sucedido
  - `698` Tipos \| Pagamento (5 etapas): Pagamento \| Boleto → Pagamento \| PIX e Transferência → Aprovação → Bem sucedido → Mal sucedido
  - `1736` Histórico \| NF \| Emitidas (3 etapas): Histórico \| NF \| Emitidas → Bem sucedido → Mal sucedido
- **Processos de negócio:** 4756 Adicionar Produtos [manual, 2026-11-05]; 4760 Tipo de Faturamento [ao editar, 2026-11-05]
- **Campos (21 distintos):** NEGOCIO, ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?, CNPJ, RAZÃO SOCIAL, INSCRIÇÃO ESTADUAL, ENDEREÇO, CEP, CIDADE, ESTADO, ETIQUETA \| TRANSPORTE, NATUREZA DA OPERAÇÃO, BLING \| FATURAMENTO, VALOR FRETE \| TRANSPORTADORA, VOLUMES, PESO BRUTO \| VOLUMES, PESO LIQUIDO \| VOLUMES, NOTA FISCAL, TRANSPORTADORA, TIPO DE FRETE, EXPEDIÇÃO \| SAÍDAS, Negócio
- **Nos planos:** por id em 02, 15; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Finance V2)

#### SPA 1674 · Contas a Receber

- **Estado:** 2 itens · última movimentação 2025-10-26 · 4 funis (2 não configurados) · 23 etapas · 14 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1418` ✅ Contas a Receber \| Negócios (7 etapas): ▶ Negócio \| Emitido → ⚠ Negócio \| Entregue \| Parcial → ✅ Negócio \| Entregue \| Total → ⚠ Negócio \| Faturado \| Parcial → ✅ Negócio \| Faturado \| Total → Bem sucedido → Mal sucedido
  - `1420` ▶ Contas a Receber \| Pedido \| Item (6 etapas): Pedido \| Produção → Pedido \| Produção → Pedido \| Entregue \| Parcial → Pedido \| Entregue \| Total → Bem sucedido → Mal sucedido
  - `718` Realizar Programação — *não configurado (etapas de fábrica)*
  - `1244` Boletos \| Vencidos \| Aberto — *não configurado (etapas de fábrica)*
- **Campos (13 distintos):** NF \| FATURAMENTO, DATA \| PEDIDO / NEGÓCIO, EMPRESA, NEGÓCIO, FORMA \| PAGAMENTO, PRAZO \| PAGAMENTO, VALOR \| FRETE PRÉ NEGOCIADO, VALOR \| TOTAL \| NEGÓCIO, VALOR \| ÍTENS \| ENTREGUES, NF \| SIMPLES REMESSA, VENDEDOR \| CLOSER, DATA/HORA \| ENTREGA \| PEDIDO, VALOR \| TOTAL \| FATURADO
- **Nos planos:** por id em 02
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Finance V2)

#### SPA 2002 · Contas \| Bancárias

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1264` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como FI-67 (02)**
- **Veredito:** Lacuna corrigida nesta versão → FI-67

#### SPA 2006 · Análise \| Cadastro

- **Estado:** 0 itens · última movimentação nunca · 3 funis (2 não configurados) · 16 etapas · 35 campos (1 de controle de automação)
- **Funis e etapas:**
  - `1270` ✅ Análise \| Cadastro \| Clientes (6 etapas): ⚠ Solicitação \| Análise \| Cadastro \| Clientes → ⚡ Validação \| Dados Receita → ⚡ Consulta \| Escavador → ⚡ Consulta \| Financeira → ✅ Crédito Aprovado → ⛔ Crédito Reprovado
  - `1718` ✅ Análise \| Cadastro \| Fornecedores — *não configurado (etapas de fábrica)*
  - `1720` ✅ Análise \| Cadastro \| Transportadoras — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4594 Adicionar Produtos [manual, 2026-11-05]
- **Campos (34 distintos):** LINK \| PROCESSOS, QUANTIDADE \| PROCESSOS, STATUS DA AUTOMATIZAÇÃO \| N8N, VENDEDOR \| SOLICITANTE, ORIGEM \| PROCESSO, DATA \| PROCESSO 01, DATA \| PROCESSO 02, DATA \| PROCESSO 03, TRIBUNAL \| PROCESSO 01, TRIBUNAL \| PROCESSO 02, TRIBUNAL \| PROCESSO 03, STATUS \| PROCESSO 01, STATUS \| PROCESSO 02, STATUS \| PROCESSO 03, RÉU \| PROCESSO 01, RÉU \| PROCESSO 02, RÉU \| PROCESSO 03, CLA …
- **Nos planos:** por id em 02
- **Veredito:** Já estava nos planos (vazio; dono futuro Promo Finance V2)

### A.4.6 Seção Controladoria — dono futuro: Promo Finance V2 (7 SPAs)

#### SPA 1246 · Centro \| Custos

- **Estado:** 0 itens · última movimentação nunca · 9 funis (9 não configurados) · 45 etapas · 1 campos (0 de controle de automação)
- **Funis e etapas:**
  - `240` Custos \| Negócio — *não configurado (etapas de fábrica)*
  - `1382` Custos \| Item — *não configurado (etapas de fábrica)*
  - `1384` Custos \| Logística — *não configurado (etapas de fábrica)*
  - `1386` Custos \| Transportadoras — *não configurado (etapas de fábrica)*
  - `1388` Custos \| Produtos \| Revenda — *não configurado (etapas de fábrica)*
  - `1390` Custos \| Embalagens — *não configurado (etapas de fábrica)*
  - `1392` Custos \| Gravação — *não configurado (etapas de fábrica)*
  - `1394` Custos \| Tecnologias — *não configurado (etapas de fábrica)*
  - `1396` Custos \| Produtos \| Insumos — *não configurado (etapas de fábrica)*
- **Campos (1 distintos):** DESPESAS - ADMINISTRATIVAS
- **Nos planos:** **resgatado agora como FI-69 (02)**; citado no doc 13 (plano de saída)
- **Veredito:** Lacuna corrigida nesta versão → FI-69

#### SPA 1338 · Plano de Contas

- **Estado:** 1 itens · última movimentação 2025-09-29 · 1 funis (1 não configurados) · 5 etapas · 2 campos (0 de controle de automação)
- **Funis e etapas:**
  - `288` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos (1 distintos):** IMPOSTOS
- **Nos planos:** **resgatado agora como FI-68 (02)**
- **Veredito:** Lacuna corrigida nesta versão → FI-68

#### SPA 1432 · Conciliação \| Bancária

- **Estado:** 1 itens · última movimentação 2025-10-22 · 2 funis (0 não configurados) · 20 etapas · 18 campos (0 de controle de automação)
- **Funis e etapas:**
  - `338` Contas \| Pagar (10 etapas): Conciliação \| Contas \| Pagar → Conciliação \| Auditada \| Automação → Conciliação \| Auditada \| Manual → Discrepância \| Valor → Discrepância \| Data → Transação \| Ausente \| Sistema → Transação \| Ausente \| Extratos \| Bancários → Pendências → Bem sucedido → Mal sucedido
  - `1370` Contas \| Receber (10 etapas): Conciliação \| Contas \| Receber → Conciliação \| Auditada \| Automação → Conciliação \| Auditada \| Manual → Discrepância \| Valor → Discrepância \| Data → Transação \| Ausente \| Sistema → Transação \| Ausente \| Extratos \| Bancários → Pendências → Bem sucedido → Mal sucedido
- **Campos (18 distintos):** DATA - TRANSAÇÃO, VALOR - TRANSAÇÃO, TIPO - TRANSAÇÃO, STATUS - CONCILIAÇÃO, CÓDIGO - REFERÊNCIA - BANCÁRIA, BANCO - CONTA - CONCILIAÇÃO, CRÉDITO - RECEBIMENTO, DÉBITO - PAGAMENTO, CENTRO - CUSTO, TIPO - CONTA, FORNECEDOR / CREDOR, CLIENTE, NEGÓCIO - PEDIDO, CATEGORIA - TRANSAÇÃO, DATA/HORA - CONCILIAÇÃO, FORMA - PAGAMENTO, FAVORECIDO, CATEGORIA - CONTA
- **Nos planos:** por nome em 02, 12
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Finance V2)

#### SPA 1782 · Jurídico

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `804` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como FI-70 (02)**
- **Veredito:** Lacuna corrigida nesta versão → FI-70

#### SPA 1786 · Contabilidade

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `806` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 05; falso positivo descartado: doc 05 cita o robô 1786 das Artes, não o SPA Contabilidade; **resgatado agora como FI-71 (02)**
- **Veredito:** Lacuna corrigida nesta versão → FI-71

#### SPA 1790 · Gestão \| Notas Fiscais

- **Estado:** 0 itens · última movimentação nunca · 6 funis (6 não configurados) · 30 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `808` NF \| Entrada \| Brasil Marcas \| Matriz — *não configurado (etapas de fábrica)*
  - `810` NF \| Entrada \| Filial — *não configurado (etapas de fábrica)*
  - `812` NF \| Faturamento \| Brasil Marcas \| Matriz — *não configurado (etapas de fábrica)*
  - `814` NF \| Faturamento \| Brasil Marcas \| Filial — *não configurado (etapas de fábrica)*
  - `816` NF \| Faturamento \| Joaquim Rosa — *não configurado (etapas de fábrica)*
  - `818` NF \| Faturamento \| João Rosa — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como FI-72 (02)**
- **Veredito:** Lacuna corrigida nesta versão → FI-72

#### SPA 1794 · Controle \| Patrimônio

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `820` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 19; por nome em 19
- **Veredito:** Já estava nos planos (vazio; dono futuro Promo Finance V2)

### A.4.7 Seção Departamento Pessoal — dono futuro: Sistema de DP (10 SPAs)

#### SPA 1258 · Férias

- **Estado:** 1 itens · última movimentação 2025-10-03 · 2 funis (0 não configurados) · 13 etapas · 9 campos (0 de controle de automação)
- **Funis e etapas:**
  - `246` Solicitação \| Férias (8 etapas): Solicitações \| Férias → Análise \| RH → Análise \| Coordenador \| Responsável → Análise \| Diretor → Aprovado → Reprovado → Bem sucedido → Mal sucedido
  - `564` Gestão \| Férias (5 etapas): Férias \| Vencidas → Férias \| A Vencer → Em Férias \| Ausente → Bem sucedido → Mal sucedido
- **Campos (9 distintos):** COLABORADOR - SOLICITANTE, PERÍODO - SOLICITADO, DATA - FINAL - SOLICITADA, DIAS - DISPONÍVEIS, DIAS - UTILIZADOS, VENCIMENTO, Novo campo, COORDENADOR, ABONO PECUNIÁRIO (VENDA FÉRIAS) - Nº DIAS SOLICITADO
- **Nos planos:** por id em 14; por nome em 14; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Sistema de DP)

#### SPA 1530 · Controle \| Jornada

- **Estado:** 0 itens · última movimentação nunca · 4 funis (3 não configurados) · 23 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `674` Gestão \| Atestados (8 etapas): Notificação \| Atestados → Digitalização \| Informações \| Atestados → Validação \| Manual \| Atestados → Atestados \| Validados → Ajuste \| Controle \| Ponto \| Manual → Atestados \| Inconsistência \| Pendências → Bem sucedido → Mal sucedido
  - `676` Gestão \| Faltas — *não configurado (etapas de fábrica)*
  - `498` Extrair \| Info \| Ponto — *não configurado (etapas de fábrica)*
  - `632` Sincronizar \| Informações \| Bitrix — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-14 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-14

#### SPA 1534 · EPIs

- **Estado:** 0 itens · última movimentação nunca · 3 funis (3 não configurados) · 15 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `500` Solicitações \| EPIs — *não configurado (etapas de fábrica)*
  - `636` Gestão \| EPIs — *não configurado (etapas de fábrica)*
  - `1378` Ficha Técnica \| Cargos \| EPIs — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-15 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-15

#### SPA 1538 · Vale \| Transporte

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 7 campos (0 de controle de automação)
- **Funis e etapas:**
  - `502` Gestão \| Vale Transporte — *não configurado (etapas de fábrica)*
- **Campos (7 distintos):** COLABORADOR, VALOR - DIA R$, CENTRO - CUSTO, FORMA - PAGAMENTO, FAVORECIDO, MATRIZ x FILIAL, CHAVE - PIX - FAVORECIDO
- **Nos planos:** **resgatado agora como DP-16 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-16

#### SPA 1556 · Contratação

- **Estado:** 0 itens · última movimentação nunca · 5 funis (0 não configurados) · 46 etapas · 11 campos (0 de controle de automação)
- **Funis e etapas:**
  - `536` Contratação \| Fase 1 (9 etapas): Solicitações \| Contratação → Cadastro \| Prévio \| Bitrix24 → Solicitação \| Documentos → Validação \| Documentos → Criação \| Pasta \| Drive → Exame \| Admissional → Pendências → Bem sucedido → Mal sucedido
  - `568` Contratação \| Fase 2 (13 etapas): Exame \| Admissional → Agendamento \| Exame → Solicitações \| Pagamento \| Exame → Notificação \| Candidato \| Exame → Recebimento \| Exame → Termo \| Contratação → Envio \| Docs \| Contabilidade → Validar \| Recebimento \| Email → Contabilidade \| Docs → Validar \| Docs \| Contabilidade → Pendências → Bem sucedido → Mal sucedido
  - `570` Contratação \| Fase 3 (8 etapas): Preenchimento \| Docs \| Internos \| Contratação → Notificar \| Candidato \| Data \| Início → Coletar \| Assinatura \| Candidato \| Documentos → Validação \| Assinatura \| Documentos → Digitalizar \| Arquivar \| Documentos \| Assinados → Pendências → Bem sucedido → Mal sucedido
  - `572` Contratação \| Fase 4 (8 etapas): Solicitação \| TI \| Usuário \| Acessos → Cadastro \| Ponto \| Eletrônico → Solicitações \| Estoque \| Uniformes → Solicitações \| Estoque \| EPIs → Solicitações \| Estoque \| Kit On Boarding → Pendências → Bem sucedido → Mal sucedido
  - `574` Contratação \| Fase 5 (8 etapas): Organizar \| Estação \| Trabalho → Entregar \| Unifomes → Entregar \| EPIs → Entregar \| Kit \| Onboarding → Início \| On Boarding → Pendências → Bem sucedido → Mal sucedido
- **Robôs por etapa:** funil 536 `DT1556_536:UC_J5I2N9` → Copy SPA: Copia o item para o funil 568 (etapa DT1556_568:NEW); funil 568 `DT1556_568:UC_RQ1H7P` → Copy SPA: Copia o item para o funil 570 (etapa DT1556_570:NEW); funil 570 `DT1556_570:UC_J23EZ0` → Copy SPA: Copia o item para o funil 572 (etapa DT1556_572:NEW)
- **Campos (11 distintos):** A QUEM SE REPORTA, DEPARTAMENTO - ALOCAÇÃO, JORNADA TRABALHO, NÍVEL - HIERÁRQUICO, SALÁRIO, SEXO, SOLICITANTE - CONTRATAÇÃO, TIPO DE CONTRATO, CARGO, VT - VALE TRANSPORTE, COLABORADOR - CONTRATADO
- **Nos planos:** por nome em 06; falso positivo descartado: doc 06 fala de contratação de frete, não do SPA Contratação; **resgatado agora como DP-12 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-12

#### SPA 1560 · Desligamento

- **Estado:** 0 itens · última movimentação nunca · 4 funis (3 não configurados) · 21 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `630` Gestão \| Desligamento (6 etapas): Solicitações \| Desligamento → Desligamento \| Solicitação \| Colaborador → Desligamento \| Solicitação \| Empresa → Desligamento \| Acordo → Bem sucedido → Mal sucedido
  - `538` Desligamento \| Solicitação \| Colaborador — *não configurado (etapas de fábrica)*
  - `626` Desligamento \| Solicitação \| Empresa — *não configurado (etapas de fábrica)*
  - `628` Desligamento \| Acordo — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** por nome em 00, 12, 14, 23; falso positivo descartado: docs falam do desligamento do Bitrix, não do SPA Desligamento; **resgatado agora como DP-13 (14)**; citado no doc 13 (plano de saída)
- **Veredito:** Lacuna corrigida nesta versão → DP-13

#### SPA 1566 · Compras

- **Estado:** 3 itens · última movimentação 2025-10-30 · 1 funis (0 não configurados) · 10 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `540` Solicitações \| Compra (10 etapas): Solicitação \| Compra → Aguardando \| Validação → Compra \| Realizada → Compra \| Transporte → Compra \| Recebida \| Estoque → Aguardando \| Retirada \| Estoque → Coletado \| Estoque → Solicitação \| Reprovada → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-18 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-18

#### SPA 1604 · Gestão \| Empréstimos

- **Estado:** 0 itens · última movimentação nunca · 1 funis (0 não configurados) · 8 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `576` Solicitação \| Empréstimos (8 etapas): Solicitação \| Empréstimos → Autorização \| Coordenador \| Responsável → Autorização \| RH → Autorização \| Gestor → Empréstimo \| Autorizado → Empréstimo \| Negado → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-17 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-17

#### SPA 1798 · Folha \| Pagamento

- **Estado:** 4 itens · última movimentação 2025-11-07 · 3 funis (2 não configurados) · 15 etapas · 27 campos (0 de controle de automação)
- **Funis e etapas:**
  - `822` Folha \| Pagamento — *não configurado (etapas de fábrica)*
  - `1422` Gestão \| Vales (5 etapas): Vales \| Em Aberto → Vales \| Quitados → Pendências → Bem sucedido → Mal sucedido
  - `1424` Gestão \| Empréstimos — *não configurado (etapas de fábrica)*
- **Campos (27 distintos):** COLABORADOR, VALES (-), HORA EXTRA 55% (+), VALE - TRANSPORTE - COLABORADOR, VALE - REFEIÇÃO - COLABORADOR, COMISSÃO - COLABORADOR (+), REMUNERAÇÃO - VARIÁVEL - COLABORADOR, PREMIAÇÃO - ESFORÇO EXTRAORDINÁRIO, FÉRIAS - COLABORADOR, 13º SALÁRIO - COLABORADOR, 13º SALÁRIO - COLABORADOR - 2ª PARCELA, DESCONTO - INSS (-), DESCONTO - IMPOSTO RENDA - IRPF (-), PARCELA - EMPRÉSTIMO, DEPARTAMENTO …
- **Nos planos:** **resgatado agora como DP-19 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-19

#### SPA 2068 · Solicit \| Pag \| Departamento Pessoal

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1410` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-26 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-26

### A.4.8 Seção Estoque \| Triagem — dono futuro: Estoki (3 SPAs)

#### SPA 2178 · Recebimento \| Estoque

- **Estado:** 5 itens · última movimentação 2026-04-29 · 7 funis (2 não configurados) · 45 etapas · 72 campos (1 de controle de automação)
- **Funis e etapas:**
  - `1516` ✔ Recebimento (9 etapas): ✅ Remessa \| Entrada → ❎ Separação \| Pedidos → ⚠ Pedidos \| Desagrupados → ⚡ Conferência \| Pedido → ⚠️ Divergência \| Pedido → ☑ Enviado \| Triagem → ⛔ Pedido \| Parcial → ✅ Armazenagem → ❌ Pendência
  - `1568` ⚡ Triagem \| Itens (10 etapas): ⌚ Triagem \| Programada → ⚡ Triagem \| Urgente → ⚡ Triagem \| Diária → ✳ Em Triagem → ⛔ Repescagem \| Triagem → ⚡ Relatório \| Final → ⚠ Desagrupar \| Ítens → ♻ Ítens \| Conserto \| Interno → ✅ Peças \| Aprovadas → ❌ Peças \| Reprovadas
  - `1570` ♻ Conserto \| Interno (6 etapas): ⌚ Conserto \| Programado → ⚡ Conserto \| Urgente → ⌛ Conserto \| Diário → ✅ Pedido em Conserto → ✅ Peças \| Consertadas → ❌ Peças \| Sem Conserto
  - `1566` ⚠ Trocas \| Itens (5 etapas): Solicitações \| Troca → Validar \| Trocas → Aprovação → Bem sucedido → Mal sucedido
  - `1572` ❌ Devolução \| Itens (5 etapas): Solicitações \| Devolução → Preparar → Aprovação → Bem sucedido → Mal sucedido
  - `1708` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1706` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Robôs por etapa:** funil 1570 `DT2178_1570:FAIL` → Copy SPA: Peça sem conserto → copia o item para o funil 1566 ⚠ Trocas \| Itens (etapa DT2178_1566:NEW)
- **Processos de negócio:** 4590 Adicionar Produtos [manual, 2026-11-05]; 4592 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4762 Controle de Qualidade Produtos [ao editar, 2026-11-05]
- **Campos (71 distintos):** DATA/HORA \| RECEBIMENTO, TIPO \| RECEBIMENTO, FORNECEDOR, NOTA FISCAL \| FORNECEDOR, QTD. VOLUMES, TIPO \| EMBALAGEM, CONFERENTE, MOTORISTA \| TRANSPORTADORA, TRANSPORTADORA, DIVERGÊNCIAS \| OBSERVAÇÕES:, REMESSA \| TRANSPORTE, FOTO ÍTEM \| RECEBIDO ESTOQUE, BOX ENTRADA - ESTOQUE \| TRIAGEM, FOTO REMESSA -  ESTOQUE \| TRIAGEM, ORDEM \| COMPRA, MOTIVO \| DIVERGÊNCIA PEDIDO, FOTO ÍTEM \| F …
- **Nos planos:** por id em 08, 21; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Estoki) — mas o funil 1570 Conserto Interno e o robô "sem conserto → trocas" só entraram agora (ES-26, doc 21 §3c)

#### SPA 2186 · Armazenagem \| Estoque

- **Estado:** 4 itens · última movimentação 2026-05-02 · 8 funis (4 não configurados) · 55 etapas · 31 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1530` ✅ Armazenagem \| Entrada (8 etapas): Solicitação \| Armazenagem → Local \| Armazenagem → ✅ Disponível → ⚠️ Reservado → ⛔ Ocupado → Em Movimentação → ✅ Armazenado → ❌ Pendência
  - `1562` ♻ Armazenagem \| Saída (7 etapas): Solicitação \| Programada → Solicitação \| Urgente → Solicitação \| Diária → Material \| Trânsito → Material \| Entregue \| Destino → ✅ Solicitação \| Concluida → ⛔ Solicitação \| Cancelada
  - `1662` ⚡ Solicitação \| Material (7 etapas): ⏱ Solicitação \| Programada → ⚠ Solicitação \| Urgente → ⚡ Solicitação \| Diária → ✨ Material \| Trânsito \| Movimento → ✅ Material \| Entregue \| Destino → ✅ Solicitação \| Concluida → ⛔ Solicitação \| Cancelada
  - `1552` Porta Pallet \| PP01 (13 etapas): PP01 \| Seção 01 → PP01 \| Seção 02 → PP01 \| Seção 03 → PP01 \| Seção 04 → PP01 \| Seção 05 → PP01 \| Seção 06 → PP01 \| Seção 07 → PP01 \| Seção 08 → PP01 \| Seção 10 → PP01 \| Seção 09 → PP01 \| Seção 10 → Bem sucedido → Mal sucedido
  - `1554` Porta Pallet \| PP02 — *não configurado (etapas de fábrica)*
  - `1556` Porta Pallet \| PP03 — *não configurado (etapas de fábrica)*
  - `1714` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1564` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4728 Adicionar Produtos [manual, 2026-11-05]
- **Campos (31 distintos):** PORTA PALLET \| PP, ANDAR \| NÍVEL, SEÇÃO, DATA/HORA \| ARMAZENAMENTO, FOTO \| ARMAZENAMENTO, QDE. VOLUMES, RESPONSÁVEL \| ARMAZENAMENTO, FOTO ÍTEM \| RECEBIDO ESTOQUE, SOLICITANTE \| MATERIAL, RESPONSÁVEL \| MOVIMENTAÇÃO, QDE. ÍTENS \| ARMAZENADOS, PRAZO \| ENTREGA, SETOR \| ENTREGA, AGENDAMENTO \| ENTREGA, STUDIO \| GRAVAÇÃO \| ENTREGA, RESPONSÁVEL \| RECEBIMENTO, FOTO \| ENTREGA \| ÍTE …
- **Nos planos:** **resgatado agora como ES-34 (08)**
- **Veredito:** Lacuna corrigida nesta versão → ES-34

#### SPA 2194 · Inventário \| Estoque

- **Estado:** 0 itens · última movimentação nunca · 1 funis (0 não configurados) · 8 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1534` Inventário (8 etapas): Estoque \| Planejado → 1ª Contagem → 2ª Contagem → 3ª Contagem → Divergência → Ajustado → Concluído → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 08; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vazio; dono futuro Estoki)

### A.4.9 Seção Estoque Triagem - Excluir — dono futuro: Não migrar (seção substituída) (7 SPAs)

#### SPA 1404 · Compras \| Estoque/Triagem

- **Estado:** 0 itens · última movimentação nunca · 4 funis (4 não configurados) · 20 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `324` Trocas \| XBZ — *não configurado (etapas de fábrica)*
  - `726` Devoluções \| XBZ — *não configurado (etapas de fábrica)*
  - `770` Trocas \| Geral — *não configurado (etapas de fábrica)*
  - `772` Devoluções \| Geral — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como ES-31 (08)**
- **Veredito:** Lacuna corrigida nesta versão → ES-31

#### SPA 1478 · Estoque \| Entrada

- **Estado:** 11 itens · última movimentação 2025-12-06 · 6 funis (1 não configurados) · 53 etapas · 21 campos (0 de controle de automação)
- **Funis e etapas:**
  - `734` Entrada \| Classificação (10 etapas): Recebimento \| Mercadoria → Desmembrar \| Pedidos → Conferência \| Produtos \| Recebidos → Entrada \| Revenda \| Liso → Entrada \| Revenda \| Personalizado → Entrada \| Estoque \| Liso → Entrada \| Suprimento → Pendências → Bem sucedido → Mal sucedido
  - `462` Entrada \| Revenda \| Liso (10 etapas): Entrada \| Revenda \| Liso → Triagem → Peças \| Aprovadas \| Triagem → Separação \| Embalagem \| Armazenamento → Entrada \| Estoque \| Sistema → Impressão \| Etiquetas \| Código Barra → Armazenamento → Pendências → Bem sucedido → Mal sucedido
  - `464` Entrada \| Revenda \| Personalizado (8 etapas): Entrada \| Revenda \| Personalizado → Separação \| Embalagem \| Armazenamento → Entrada \| Estoque \| Sistema → Armazenamento → Impressão \| Etiquetas \| Código Barra → Pendências → Bem sucedido → Mal sucedido
  - `456` Entrada \| Suprimentos (10 etapas): Entrada \| Suprimentos → Triagem \| Suprimentos → Peças \| Aprovadas → Separação \| Embalagem \| Armazenamento → Entrada \| Estoque \| Sistema → Impressão \| Etiquetas \| Código Barra → Armazenamento → Pendências → Bem sucedido → Mal sucedido
  - `460` Entrada \| Estoque \| Liso (10 etapas): Entrada \| Estoque \| Liso → Triagem → Peças \| Aprovadas → Separação \| Embalagem \| Armazenamento → Entrada \| Estoque \| Sistema → Armazenamento → Impressão \| Etiquetas \| Código Barra → Pendências → Bem sucedido → Mal sucedido
  - `1192` Visão 360º \| Estoque — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4512 Automações que Rodam na Criação [ao criar, 2026-11-05]; 4514 Automações que Rodam na Atualização [ao editar, 2026-11-05]; 4516 Adicionar Produtos [manual, 2026-11-05]
- **Campos (20 distintos):** RESPONSÁVEL \| RECEBIMENTO \| ESTOQUE, QUANTIDADE \| VOLUMES \| RECEBIDOS, FOTO \| MATERIAL \| ENTREGUE \| ESTOQUE, DATA/HORA \| RECEBIMENTO \| ESTOQUE, TIPO \| MERCADORIA, TRIAGEM, RESPONSÁVEL \| TRIAGEM, FOTO \| PRODUTO, QUANTIDADE \| ÍTENS \| COMPROS, FORNECEDOR, Nº PEDIDO, Nº NOTA \| FISCAL, NOTA \| FISCAL \| MERCADORIA, DATA/HORA \| INÍCIO \| TRIAGEM, QUANTIDADE \| ÍTENS \| PEDIDO, E …
- **Nos planos:** **resgatado agora como ES-27 (08)**
- **Veredito:** Lacuna corrigida nesta versão → ES-27

#### SPA 1482 · Triagem

- **Estado:** 1 itens · última movimentação 2025-11-28 · 4 funis (1 não configurados) · 32 etapas · 5 campos (0 de controle de automação)
- **Funis e etapas:**
  - `458` Triagem (10 etapas): Fila \| Aguardando \| Triagem → Material \| Triagem → Peças \| Aprovadas → Peças \| Reprovadas → Conserto \| Interno → Peças \| Recuperadas → Trocar \| Material → Devolver \| Material → Bem sucedido → Mal sucedido
  - `642` Conserto \| Interno (12 etapas): Solicitações \| Conserto \| Interno → Conserto \| Costura → Conserto \| Pintura → Conserto \| Colagem → Conserto \| Polimento → Conserto \| Substituição \| Peças → Material \| Conserto → Conserto \| Finalizado → Peças \| Consertadas → Peças \| Reprovadas → Bem sucedido → Mal sucedido
  - `652` Liberação \| Gravação (5 etapas): Liberação \| Total \| Gravação → Liberação \| Parcial \| Gravação → Aprovação → Bem sucedido → Mal sucedido
  - `1194` Visão 360º \| Triagem — *não configurado (etapas de fábrica)*
- **Campos (5 distintos):** DATA/HORA \| INÍCIO \| TRIAGEM, DATA/HORA \| FIM \| TRIAGEM, FOTO \| PRODUTO \| RECEBIDO \| ESTOQUE, QUANTIDADE \| ÍTENS \| COMPROS, QUANTIDADE \| ÍTENS \| PEDIDO
- **Nos planos:** **resgatado agora como ES-28 (08)**
- **Veredito:** Lacuna corrigida nesta versão → ES-28

#### SPA 1486 · Estoque \| Saída

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `466` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como ES-32 (08)**
- **Veredito:** Lacuna corrigida nesta versão → ES-32

#### SPA 1494 · Trocas \| Devoluções

- **Estado:** 0 itens · última movimentação nunca · 4 funis (1 não configurados) · 30 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `470` Trocas \| XBZ (10 etapas): Solicitações \| Troca \| XBZ → Validar \| Trocas → Enviar \| E-mail \| Solicitando \| Troca → Troca \| Aprovada → Preparar \| Material \| Troca → Enviar \| Material \| XBZ → Material \| Recebido \| XBZ → Crédito \| Troca \| Liberado → Bem sucedido → Mal sucedido
  - `774` Devoluções \| XBZ (10 etapas): Solicitações \| Devolução \| XBZ → Validar \| Devolução → Enviar \| Email \| Solicitando \| Devolução → Devolução \| Aprovada → Enviar \| Material \| XBZ → Preparar \| Material \| Devolução → Material \| Recebido \| XBZ → Crédito \| Devolução \| Liberado → Bem sucedido → Mal sucedido
  - `710` Trocas \| Geral — *não configurado (etapas de fábrica)*
  - `776` Devoluções \| Geral (5 etapas): Iniciar → Preparar → Emitir \| Nota \| Devolução → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** por nome em 00, 08; falso positivo descartado: doc 21 cobre troca/devolução ao fornecedor (OCF), mas o desenho dos funis XBZ/Geral e o crédito não foram levados; **resgatado agora como ES-29 (08)**
- **Veredito:** Lacuna corrigida nesta versão → ES-29

#### SPA 1686 · REQ \| Materiais \| Estoque/Triagem

- **Estado:** 2 itens · última movimentação 2025-10-08 · 4 funis (1 não configurados) · 29 etapas · 8 campos (0 de controle de automação)
- **Funis e etapas:**
  - `724` Requisições \| Revenda \| Liso (8 etapas): Solicitações \| Urgente → Solicitações \| Diária → Solicitações \| Programadas → Material \| A Caminho → Material \| Entregue → Pendências → Bem sucedido → Mal sucedido
  - `738` Requisições \| Revenda \| Personalizado (8 etapas): Solicitações \| Urgente → Solicitações \| Diária → Solicitações \| Programadas → Material \| A Caminho → Material \| Entregue → Pendências → Bem sucedido → Mal sucedido
  - `728` Requisições \| Suprimentos (8 etapas): Solicitações \| Urgente → Solicitações \| Diária → Solicitações \| Programadas → Material \| A Caminho → Material \| Entregue → Pendências → Bem sucedido → Mal sucedido
  - `1196` Visão 360º \| Requisições — *não configurado (etapas de fábrica)*
- **Campos (7 distintos):** LOCAL \| SILK \| TÊXTIL, PRODUTO, QUANTIDADE, COR, QUANTIDADE VOLUMES, ESTOQUE, SEÇÃO
- **Nos planos:** **resgatado agora como ES-30 (08)**
- **Veredito:** Lacuna corrigida nesta versão → ES-30

#### SPA 2046 · Ficha \| Técnica \| Triagem

- **Estado:** 1 itens · última movimentação 2025-10-15 · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1338` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como ES-33 (08)**
- **Veredito:** Lacuna corrigida nesta versão → ES-33

### A.4.10 Seção Expedição — dono futuro: Estoki (3 SPAs)

#### SPA 1502 · Expedição \| Entradas

- **Estado:** 1 itens · última movimentação 2026-04-14 · 3 funis (2 não configurados) · 17 etapas · 30 campos (1 de controle de automação)
- **Funis e etapas:**
  - `474` ✅ Recebimento (7 etapas): ▶ Material Trânsito \| Expedição → ⚡ Material Trânsito \| Diário → ⚠ Remessa Recebida \| Conferência → ✅ Remessa Conferida \| Liberado → ⚡ Enviado \| Estoque / Triagem → ✅ Material Entregue \| Estoque / Triagem → ⛔ Pendências
  - `1702` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1474` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4576 Adicionar Produtos [manual, 2026-11-05]; 4578 Nome Card [ao editar, 2026-11-05]
- **Campos (29 distintos):** QTD. VOLUMES \| RECEBIDOS, QDE. VOLUMES \| CAMINHO, MOTORISTA \| LALAMOVE, NÚMERO PLACA \| MOTORISTA \| LALAMOVE, NOTA FISCAL \| FORNECEDOR, DATA/HORA \| RECEBIMENTO \| EXPEDIÇÃO, QTD. VOLUMES \| TRANSFERIDOS \| ESTOQUE, DATA/HORA \| TRANSFERÊNCIA \| ESTOQUE, RESPONSÁVEL \| RECEBIMENTO \| ESTOQUE, ACOMPANHAMENTO \| MAPA \| LALAMOVE, TIPO \| VEÍCULO, FOTOS COLETA \| MOTORISTA \| LALAMOVE,  …
- **Nos planos:** por id em 06, 08, 21; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Estoki)

#### SPA 1506 · Expedição \| Saídas

- **Estado:** 4 itens · última movimentação 2026-04-13 · 5 funis (2 não configurados) · 39 etapas · 43 campos (10 de controle de automação)
- **Funis e etapas:**
  - `476` Despachar \| Material (12 etapas): Material Liberado \| Expedição → Contagem → Agrupar \| Ítens \| Pedido → Pedido \| Reagrupado → Seleção Presente \| Comprador → Material \| Finalizado \| Relatório \| Final → Impressão \| Nota Fiscal \| Etiquetas → Conferência \| Final → Material \| Armazenado \| Box → Material \| Coletado → Bem sucedido → ⛔ Pendências
  - `1752` Despachar \| Material \| Filial (10 etapas): Material Liberado \| Expedição → Contagem → Seleção Presente \| Comprador → Material \| Finalizado \| Relatório \| Final → Impressão \| Nota Fiscal \| Etiquetas → Conferência \| Final → Material \| Armazenado \| Box → Material \| Coletado → Bem sucedido → ⛔ Pendências
  - `1476` Coletas \| Expedição (7 etapas): Expedição \| Futura → Expedição \| Diária → Expedição \| Atrasada → Pedido \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `1704` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1046` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4524 Adicionar Produtos EXP [manual, 2026-11-05]; 4614 Adicionar Produtos N8N [ao editar, 2026-11-05]; 4616 Atualiza Status Produtos [manual, 2026-11-05]; 4618 Conferência de Produtos [ao editar, 2026-11-05]; 4620 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4622 Somar Volumes [ao editar, 2026-11-05]
- **Campos (33 distintos):** DATA/HORA \| PEDIDO, DATA LIMITE \| DESPACHO \| ENVIO, ARTES \| MOCKUP \| APROVADO, MATERIAL \| EVENTO, ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?, PESO BRUTO \| VOLUMES, PESO LIQUIDO \| VOLUMES, TRANSPORTADORA, NOTA FISCAL, ETIQUETA \| TRANSPORTE, RESPONSÁVEL \| COTAÇÃO, QUANTIDADE \| ENVIADA, QUANTIDADE \| COMPRA, QUANTIDADE \| PEDIDO, DATA/HORA \| ARMAZENAMENTO, NOME \| MOTORISTA, C …
- **Nos planos:** por id em 08, 21; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Estoki)

#### SPA 1510 · Box \| Expedição \| Saídas

- **Estado:** 2 itens · última movimentação 2025-10-09 · 6 funis (4 não configurados) · 41 etapas · 8 campos (0 de controle de automação)
- **Funis e etapas:**
  - `478` Box \| Saída \| Exp \| 01/08 (11 etapas): Box \| 01 → Box \| 02 → Box \| 03 → Box \| 04 → Box \| 05 → Box \| 06 → Box \| 07 → Box \| 08 → Material \| Coletado \| Transportadora \| Lalamove → Bem sucedido → Mal sucedido
  - `1044` Box \| Saída \| Exp \| 09/16 (10 etapas): Box \| 09 → Box \| 10 → Box \| 11 → Box \| 12 → Box \| 13 → Box \| 14 → Box \| 15 → Box \| 16 → Bem sucedido → Mal sucedido
  - `960` Box \| Manuseio \| Expedição — *não configurado (etapas de fábrica)*
  - `1202` Visão 360º \| Box \| Expedição — *não configurado (etapas de fábrica)*
  - `1712` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1710` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Campos (8 distintos):** BOX \| SAÍDA \| EXPEDIÇÃO, FOTO \| MATERIAL, DATA/HORA \| ARMAZENAMENTO, RESPONSÁVEL \| ENTREGA \| TRANSPORTADORA \| LALAMOVE, FOTO \| SAÍDA \| MATERIAL, DOC \| ASSINADO \| SAÍDA, DATA/HORA \| SAÍDA \| MATERIAL, DOC \| MOTORISTA
- **Nos planos:** por id em 08, 21; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Estoki)

### A.4.11 Seção Gestão \| Produtividade — dono futuro: Sistema de DP (2 SPAs)

#### SPA 1350 · Task Score \| Pontuação

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `298` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-28 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-28

#### SPA 1412 · Remuneração \| Variável

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `328` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-29 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-29

### A.4.12 Seção Gravação — dono futuro: Fast Gravações (20 SPAs)

#### SPA 1284 · Fiber \| Laser

- **Estado:** 11 itens · última movimentação 2026-03-12 · 7 funis (2 não configurados) · 51 etapas · 63 campos (5 de controle de automação)
- **Funis e etapas:**
  - `1112` ✅ Planejamento \| Fiber \| Laser (9 etapas): ▶ Criar \| Agendamento → ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Material Coletado → ⛔ Pendências → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado
  - `262` Studio \| FB01 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1078` Studio \| FB02 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1080` Studio \| FB03 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1082` Studio \| FB04 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1740` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1742` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4658 Adicionar Produtos [manual, 2026-11-05]; 4660 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4662 Adicionar Tiragem [ao editar, 2026-11-05]; 4664 Atualizar Etapas [ao editar, 2026-11-05]; 4708 Aviso de Perdas [ao editar, 2026-11-05]
- **Campos (38 distintos):** LOCAL \| GRAVAÇÃO, GESTÃO \| TEMPO \| PRODUÇÃO, ENTREGA MATERIAL \| STÚDIO, PREVISÃO \| INÍCIO, PREVISÃO \| FIM, DATA/HORA \| FINALIZAÇÃO PEDIDO, VARIAÇÃO \| COR \| ÍTEM, NUANCE \| COR \| ÍTEM, GRUPO \| COR \| ÍTEM, CÓDIGO \| PANTONE, STUDIO \| FIBER \| LASER, RESPONSÁVEL \| GRAVAÇÃO, AGENDAMENTO \| STUDIO, REGISTRO DE PERCAS, QUANTIDADE DE PERCAS, FOTO \| FINALIZAÇÃO PEDIDO, TAMANHO \| G …
- **Nos planos:** **resgatado agora como FA-17 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-17

#### SPA 1288 · Laser \| CO2

- **Estado:** 7 itens · última movimentação 2026-03-12 · 3 funis (0 não configurados) · 25 etapas · 47 campos (5 de controle de automação)
- **Funis e etapas:**
  - `1344` Planejamento \| Laser CO2 (9 etapas): ▶ Criar \| Agendamento → ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `264` Studio \| LC01 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1086` Studio \| LC02 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
- **Processos de negócio:** 4666 Adicionar Produtos [manual, 2026-11-05]; 4668 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4670 Adicionar Tiragem [ao editar, 2026-11-05]; 4672 Atualizar Etapas [ao editar, 2026-11-05]; 4710 Aviso de Perdas [ao editar, 2026-11-05]
- **Campos (36 distintos):** GRUPO \| COR \| ÍTEM, VARIAÇÃO \| COR \| ÍTEM, NUANCE \| COR \| ÍTEM, STUDIO \| LASER \| CO2, RESPONSÁVEL \| GRAVAÇÃO, AGENDAMENTO \| STUDIO, ENTREGA MATERIAL \| STÚDIO, REGISTRO DE PERCAS, QUANTIDADE DE PERCAS, FOTO \| FINALIZAÇÃO PEDIDO, DATA/HORA \| FINALIZAÇÃO PEDIDO, PREVISÃO \| INÍCIO, PREVISÃO \| FIM, LOCAL \| GRAVAÇÃO, TAMANHO \| GRAVAÇÃO, OBSERVAÇÕES \| PEDIDO, ARQUIVO \| EZECAD  …
- **Nos planos:** **resgatado agora como FA-18 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-18

#### SPA 1292 · Laser \| UV

- **Estado:** 5 itens · última movimentação 2026-03-12 · 2 funis (0 não configurados) · 17 etapas · 42 campos (5 de controle de automação)
- **Funis e etapas:**
  - `1346` Planejamento \| Laser UV (9 etapas): ▶ Criar \| Agendamento → ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `266` Studio \| LUV01 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
- **Processos de negócio:** 4674 Adicionar Produtos [manual, 2026-11-05]; 4676 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4678 Adicionar Tiragem [ao editar, 2026-11-05]; 4680 Atualizar Etapas [ao editar, 2026-11-05]; 4712 Aviso de Perdas [ao editar, 2026-11-05]
- **Campos (36 distintos):** GRUPO \| COR \| ÍTEM, VARIAÇÃO \| COR \| ÍTEM, NUANCE \| COR \| ÍTEM, STUDIO \| LASER \| UV, RESPONSÁVEL \| GRAVAÇÃO, AGENDAMENTO \| STUDIO, ENTREGA MATERIAL \| STÚDIO, REGISTRO DE PERCAS, QUANTIDADE DE PERCAS, FOTO \| FINALIZAÇÃO PEDIDO, DATA/HORA \| FINALIZAÇÃO PEDIDO, PREVISÃO \| INÍCIO, PREVISÃO \| FIM, LOCAL \| GRAVAÇÃO, TAMANHO \| GRAVAÇÃO, OBSERVAÇÕES \| PEDIDO, ARQUIVO \| EZECAD \ …
- **Nos planos:** **resgatado agora como FA-19 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-19

#### SPA 1296 · Silk \| Têxtil

- **Estado:** 30 itens · última movimentação 2026-03-13 · 12 funis (0 não configurados) · 91 etapas · 43 campos (5 de controle de automação)
- **Funis e etapas:**
  - `268` ✅ Planejamento \| Silk \| Têxtil (9 etapas): ▶ Criar \| Agendamento → ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1660` Studio \| ST01 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `760` Studio \| ST02 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `762` Studio \| ST03 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `764` Studio \| ST04 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1100` Studio \| ST05 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1102` Studio \| ST06 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1104` Studio \| ST07 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1106` Studio \| ST08 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1108` Studio \| ST09 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1690` ⛔ Pendências (5 etapas): Iniciar → Preparar → Aprovação → Bem sucedido → ⛔ Pendências
  - `1664` ⏱ Histórico (5 etapas): Iniciar → Preparar → Aprovação → Bem sucedido → ⛔ Pendências
- **Processos de negócio:** 4626 Adicionar Produtos [manual, 2026-11-05]; 4628 Atualizar Etapas [ao editar, 2026-11-05]; 4630 Adicionar Tiragem [ao editar, 2026-11-05]; 4632 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4706 Aviso de Perdas [ao editar, 2026-11-05]
- **Campos (37 distintos):** STUDIO \| SILK \| TÊXTIL, RESPONSÁVEL \| GRAVAÇÃO, AGENDAMENTO \| STUDIO, ENTREGA MATERIAL \| STÚDIO, REGISTRO DE PERCAS, QUANTIDADE DE PERCAS, FOTO \| FINALIZAÇÃO PEDIDO, DATA/HORA \| FINALIZAÇÃO PEDIDO, PREVISÃO \| INÍCIO, PREVISÃO \| FIM, LOCAL \| GRAVAÇÃO, TAMANHO \| GRAVAÇÃO, OBSERVAÇÕES \| PEDIDO, ARQUIVO \| FOTOLITO \| SERIGRAFIA, ARTE IGUAL \| PEDIDO ANTERIOR, ORDEM \| COMPRA, DAT …
- **Nos planos:** **resgatado agora como FA-20 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-20

#### SPA 1300 · Silk \| Vinílico/UV \| Plano

- **Estado:** 15 itens · última movimentação 2026-03-13 · 6 funis (0 não configurados) · 49 etapas · 46 campos (5 de controle de automação)
- **Funis e etapas:**
  - `270` Planejamento \| Silk \| Vinílico/UV \| Plano (9 etapas): ▶ Criar \| Agendamento → ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1114` Studio \| SVP01 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1116` Studio \| SVP02 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1118` Studio \| SVP03 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1340` Studio \| SVP04 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1342` Studio \| SVP05 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
- **Processos de negócio:** 4634 Adicionar Produtos [manual, 2026-11-05]; 4636 Adicionar Tiragem [ao editar, 2026-11-05]; 4638 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4640 Atualizar Etapas [ao editar, 2026-11-05]; 4714 Aviso de Perdas [ao editar, 2026-11-05]
- **Campos (37 distintos):** STUDIO \| SILK \| VINILICO UV \| PLANO, RESPONSÁVEL \| GRAVAÇÃO, AGENDAMENTO \| STUDIO, ENTREGA MATERIAL \| STÚDIO, REGISTRO DE PERCAS, QUANTIDADE DE PERCAS, FOTO \| FINALIZAÇÃO PEDIDO, DATA/HORA \| FINALIZAÇÃO PEDIDO, PREVISÃO \| INÍCIO, PREVISÃO \| FIM, LOCAL \| GRAVAÇÃO, TAMANHO \| GRAVAÇÃO, OBSERVAÇÕES \| PEDIDO, ARQUIVO \| FOTOLITO \| SERIGRAFIA, ARTE IGUAL \| PEDIDO ANTERIOR, ORDEM  …
- **Nos planos:** **resgatado agora como FA-21 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-21

#### SPA 1304 · Silk \| Vinílico/UV \| Rotativo

- **Estado:** 10 itens · última movimentação 2026-03-13 · 6 funis (0 não configurados) · 49 etapas · 43 campos (5 de controle de automação)
- **Funis e etapas:**
  - `1110` Planejamento \| Silk \| Vinílico/UV \| Rotativo (9 etapas): ▶ Criar \| Agendamento → ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `272` Studio \| SVR01 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1088` Studio \| SVR02 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1090` Studio \| SVR03 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1092` Studio \| SVR04 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1094` Studio \| SVR05 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
- **Processos de negócio:** 4642 Adicionar Produtos [manual, 2026-11-05]; 4644 Adicionar Tiragem [ao editar, 2026-11-05]; 4646 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4648 Atualizar Etapas [ao editar, 2026-11-05]; 4716 Aviso de Perdas [ao editar, 2026-11-05]
- **Campos (37 distintos):** STUDIO \| SILK \| VINILICO UV \| ROTATIVO, RESPONSÁVEL \| GRAVAÇÃO, AGENDAMENTO \| STUDIO, ENTREGA MATERIAL \| STÚDIO, REGISTRO DE PERCAS, QUANTIDADE DE PERCAS, FOTO \| FINALIZAÇÃO PEDIDO, DATA/HORA \| FINALIZAÇÃO PEDIDO, PREVISÃO \| INÍCIO, PREVISÃO \| FIM, LOCAL \| GRAVAÇÃO, TAMANHO \| GRAVAÇÃO, OBSERVAÇÕES \| PEDIDO, ARQUIVO \| FOTOLITO \| SERIGRAFIA, ARTE IGUAL \| PEDIDO ANTERIOR, ORD …
- **Nos planos:** **resgatado agora como FA-22 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-22

#### SPA 1308 · Tampografia

- **Estado:** 7 itens · última movimentação 2026-03-13 · 5 funis (0 não configurados) · 41 etapas · 43 campos (5 de controle de automação)
- **Funis e etapas:**
  - `1126` ✅ Planejamento \| Tampografia (9 etapas): ▶ Criar \| Agendamento → ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `274` Studio \| TP01 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1120` Studio \| TP02 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1122` Studio \| TP03 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1124` Studio \| TP04 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
- **Processos de negócio:** 4682 Adicionar Produtos [manual, 2026-11-05]; 4684 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4686 Adicionar Tiragem [ao editar, 2026-11-05]; 4688 Atualizar Etapas [ao editar, 2026-11-05]; 4718 Aviso de Perdas [ao editar, 2026-11-05]
- **Campos (37 distintos):** STUDIO \| TAMPOGRAFIA, RESPONSÁVEL \| GRAVAÇÃO, AGENDAMENTO \| STUDIO, ENTREGA MATERIAL \| STÚDIO, REGISTRO DE PERCAS, QUANTIDADE DE PERCAS, FOTO \| FINALIZAÇÃO PEDIDO, DATA/HORA \| FINALIZAÇÃO PEDIDO, PREVISÃO \| INÍCIO, PREVISÃO \| FIM, LOCAL \| GRAVAÇÃO, TAMANHO \| GRAVAÇÃO, OBSERVAÇÕES \| PEDIDO, ARQUIVO \| FOTOLITO \| TAMPOGRAFIA, ARTE IGUAL \| PEDIDO ANTERIOR, ORDEM \| COMPRA, DATA/ …
- **Nos planos:** falso positivo descartado: doc 18 só cita a tampografia na simulação; o desenho do SPA não foi levado ao Fast; **resgatado agora como FA-23 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-23

#### SPA 1312 · Hot Stamping

- **Estado:** 4 itens · última movimentação 2026-03-13 · 2 funis (0 não configurados) · 17 etapas · 43 campos (5 de controle de automação)
- **Funis e etapas:**
  - `276` Planejamento \| Hot Stamping (9 etapas): ▶ Criar \| Agendamento → ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1128` Studio \| HS01 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
- **Processos de negócio:** 4690 Adicionar Produtos [manual, 2026-11-05]; 4692 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4694 Adicionar Tiragem [ao editar, 2026-11-05]; 4696 Atualizar Etapas [ao editar, 2026-11-05]; 4720 Aviso de Perdas [ao editar, 2026-11-05]
- **Campos (37 distintos):** STUDIO \| HOT STAMPING, RESPONSÁVEL \| GRAVAÇÃO, AGENDAMENTO \| STUDIO, ENTREGA MATERIAL \| STÚDIO, REGISTRO DE PERCAS, QUANTIDADE DE PERCAS, FOTO \| FINALIZAÇÃO PEDIDO, DATA/HORA \| FINALIZAÇÃO PEDIDO, PREVISÃO \| INÍCIO, PREVISÃO \| FIM, LOCAL \| GRAVAÇÃO, TAMANHO \| GRAVAÇÃO, OBSERVAÇÕES \| PEDIDO, ARQUIVO \| HOT STAMPING, ARTE IGUAL \| PEDIDO ANTERIOR, ORDEM \| COMPRA, DATA/HORA \| NE …
- **Nos planos:** **resgatado agora como FA-24 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-24

#### SPA 1366 · Compras \| Gravação

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `306` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como FA-33 (09)**; citado no doc 13 (plano de saída)
- **Veredito:** Lacuna corrigida nesta versão → FA-33

#### SPA 1698 · DTF \| Têxtil

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `766` Impressão \| DTF \| Têxtil — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como FA-31 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-31

#### SPA 1702 · Gravação \| Telas \| Clichês

- **Estado:** 0 itens · última movimentação nunca · 4 funis (0 não configurados) · 36 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1358` Planejamento \| Telas (7 etapas): Fila \| Agendamento → Material \| Agendado → Material \| Produção → Material \| Finalizado → Pendências → Bem sucedido → Mal sucedido
  - `768` Gravação \| Telas (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `1360` Planejamento \| Clichês (7 etapas): Fila \| Agendamento → Material \| Agendado → Material \| Produção → Material \| Finalizado → Pendências → Bem sucedido → Mal sucedido
  - `802` Gravação \| Cliché (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 09, 19; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vazio; dono futuro Fast Gravações)

#### SPA 1756 · REQ \| Materiais \| Gravação

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 8 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `786` Novo Pipeline (8 etapas): Solicitações \| Urgente → Solicitações \| Diária → Solicitações \| Programadas → Material \| a Caminho → Material \| Entregue → Pendências → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 09, 19
- **Veredito:** Já estava nos planos (vazio; dono futuro Fast Gravações)

#### SPA 1778 · DTF \| UV

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `796` Impressão \| DTF \| UV — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como FA-32 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-32

#### SPA 1958 · Ficha \| Técnica \| Gravação

- **Estado:** 2 itens · última movimentação 2025-12-06 · 18 funis (18 não configurados) · 90 etapas · 17 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1000` Ficha Técnica \| Gravação \| Silk Têxtil — *não configurado (etapas de fábrica)*
  - `1004` Ficha Técnica \| Gravação \| Silk \| Vinílico \| Plano — *não configurado (etapas de fábrica)*
  - `1008` Ficha Técnica \| Gravação \| Silk \| Vinílico \| Rotativo — *não configurado (etapas de fábrica)*
  - `1006` Ficha Técnica \| Gravação \| Silk \| UV \| Plano — *não configurado (etapas de fábrica)*
  - `1010` Ficha Técnica \| Gravação \| Silk \| UV \| Rotativo — *não configurado (etapas de fábrica)*
  - `1012` Ficha Técnica \| Gravação \| Fiber \| Laser — *não configurado (etapas de fábrica)*
  - `1022` Ficha Técnica \| Gravação \| Laser \| UV \| Rotativo — *não configurado (etapas de fábrica)*
  - `1014` Ficha Técnica \| Gravação \| Fiber \| Laser \| Rotativo — *não configurado (etapas de fábrica)*
  - `1016` Ficha Técnica \| Gravação \| Laser \| CO2 — *não configurado (etapas de fábrica)*
  - `1018` Ficha Técnica \| Gravação \| Laser \| CO2 \| Rotativo — *não configurado (etapas de fábrica)*
  - `1020` Ficha Técnica \| Gravação \| Laser \| UV — *não configurado (etapas de fábrica)*
  - `1024` Ficha Técnica \| Gravação \| Laser \| UV \| Rotativo — *não configurado (etapas de fábrica)*
  - `1026` Ficha Técnica \| Gravação \| Tampografia — *não configurado (etapas de fábrica)*
  - `1028` Ficha Técnica \| Gravação \| Hot Stamping — *não configurado (etapas de fábrica)*
  - `1030` Ficha Técnica \| Gravação \| DTF \| Têxtil — *não configurado (etapas de fábrica)*
  - `1032` Ficha Técnica \| Gravação \| DTF \| UV — *não configurado (etapas de fábrica)*
  - `1034` Ficha Técnica \| Gravação \| Sublimação — *não configurado (etapas de fábrica)*
  - `1038` Ficha Técnica \| Gravação \| Telas — *não configurado (etapas de fábrica)*
- **Campos (16 distintos):** GRAVAÇÃO \| SERIGRAFIA \| TINTA, GRAVAÇÃO \| SERIGRA \| TELA, TAMANHO \| TELA \| SERIGRAFIA, FIOS \| TELA \| SERIGRAFIA, VELOCIDADE \| ESTEIRA UV, TEMPERATURA \| ESTEIRA UV, TEMPERATURA \| FLASH CURE, MARCA \| TINTA, MARCA \| TINTA \| FOTO, GRUPO \| PRODUTOS, STUDIO \| ST01, QUANTIDADE \| DEMÃOS, TIPO RODO \| SERIGRAFIA, TAMANHO \| RODO \| SERIGRAFIA, DUREZA \| SHORE \| RODO \| SERIGRAFIA …
- **Nos planos:** por id em 03, 04
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Gifts V4)

#### SPA 1970 · Prensa Térmica

- **Estado:** 14 itens · última movimentação 2026-03-16 · 12 funis (0 não configurados) · 97 etapas · 39 campos (5 de controle de automação)
- **Funis e etapas:**
  - `1132` Planejamento \| Prensa Térmica (9 etapas): ▶ Criar \| Agendamento → ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1134` Studio \| PRT-01 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1136` Studio \| PRT-02 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1138` Studio \| PRT-03 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1140` Studio \| PRT-04 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1142` Studio \| PRT-05 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1144` Studio \| PRT-06 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1146` Studio \| PRT-07 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1148` Studio \| PRT-08 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1150` Studio \| PRT-09 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1152` Studio \| PRT-10 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1154` Studio \| PRT-11 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
- **Processos de negócio:** 4698 Adicionar Produtos [manual, 2026-11-05]; 4700 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4702 Adicionar Tiragem [ao editar, 2026-11-05]; 4704 Atualizar Etapas [ao editar, 2026-11-05]; 4724 Aviso de Perdas [ao editar, 2026-11-05]
- **Campos (32 distintos):** ARTE IGUAL \| PEDIDO ANTERIOR, REPETIÇÃO \| PEDIDO, Nova lista, LAYOUT \| ARQUIVO \| CDR, STUDIO \| PRENSA TERMICA, RESPONSÁVEL \| GRAVAÇÃO, AGENDAMENTO \| STUDIO, ENTREGA MATERIAL \| STÚDIO, REGISTRO DE PERCAS, QUANTIDADE DE PERCAS, FOTO \| FINALIZAÇÃO PEDIDO, DATA/HORA \| FINALIZAÇÃO PEDIDO, PREVISÃO \| INÍCIO, PREVISÃO \| FIM, LOCAL \| GRAVAÇÃO, TAMANHO \| GRAVAÇÃO, OBSERVAÇÕES \| PEDI …
- **Nos planos:** por nome em 19; falso positivo descartado: doc 19 lista a prensa térmica como máquina do patrimônio; o desenho do SPA não foi levado ao Fast; **resgatado agora como FA-25 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-25

#### SPA 1974 · Corte \| Mídia

- **Estado:** 0 itens · última movimentação nunca · 4 funis (0 não configurados) · 40 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1348` Planejamento \| Corte \| Mídia (7 etapas): Fila \| Agendamento → Material \| Agendado → Material \| Produção → Material \| Finalizado → Pendências → Bem sucedido → Mal sucedido
  - `1156` Studio \| CM01 (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `1160` Studio \| CM02 (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `1188` Studio \| CM03 (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como FA-27 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-27

#### SPA 1978 · Sublimação \| Caneca

- **Estado:** 0 itens · última movimentação nunca · 3 funis (0 não configurados) · 29 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1352` Planejamento \| Sublimação \| Caneca (7 etapas): Fila \| Agendamento → Material \| Agendado → Material \| Produção → Material \| Finalizado → Pendências → Bem sucedido → Mal sucedido
  - `1158` Studio \| SC01 (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `1216` Studio \| SC02 (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como FA-28 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-28

#### SPA 1988 · Decalque \| Forno

- **Estado:** 0 itens · última movimentação nunca · 8 funis (2 não configurados) · 66 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1354` Planejamento \| Decalque \| Forno (7 etapas): Fila \| Agendamento → Material \| Agendado → Material \| Produção → Material \| Finalizado → Pendências → Bem sucedido → Mal sucedido
  - `1172` Silk \| Decalque \| Studio \| SD01 (5 etapas): Nome → Nome → Nome → Bem sucedido → Mal sucedido
  - `1174` Aplicação \| Decalque \| Studio \| AP01 — *não configurado (etapas de fábrica)*
  - `1186` Aplicação \| Decalque \| Studio \| AP02 — *não configurado (etapas de fábrica)*
  - `1176` Forno \| Decalque \| FN01 (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `1178` Forno \| Decalque \| FN02 (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `1180` Forno \| Decalque \| FN03 (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `1182` Forno \| Decalque \| FN04 (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como FA-29 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-29

#### SPA 1992 · Aplicação \| Mídia

- **Estado:** 0 itens · última movimentação nunca · 4 funis (0 não configurados) · 40 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1350` Planejamento \| Aplicação \| DTF-UV / Decalque (7 etapas): Fila \| Agendamento → Material \| Agendado → Material \| Produção → Material \| Finalizado → Pendências → Bem sucedido → Mal sucedido
  - `1210` Studio \| AP01 (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `1212` Studio \| AP02 (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `1214` Studio \| AP03 (11 etapas): Fila \| Gravação → Gravação \| Diária → Em Gravação → Aprovação \| Peça Piloto → Gravação \| Finalizada → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como FA-30 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-30

#### SPA 2050 · Silk \| Decalque

- **Estado:** 4 itens · última movimentação 2026-03-16 · 2 funis (0 não configurados) · 17 etapas · 43 campos (5 de controle de automação)
- **Funis e etapas:**
  - `1356` Planejamento \| Silk \| Decalque (9 etapas): ▶ Criar \| Agendamento → ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
  - `1362` Studio \| SD01 (8 etapas): ⏱ Material \| Agendado → ⚡ Gravação Urgente → ✳ Gravação Diária → ✅ Em Gravação → ⚠ Aprovação \| Peça Piloto → ✨ Material Finalizado → ✅ Material Coletado → ⛔ Pendências
- **Processos de negócio:** 4650 Adicionar Produtos [manual, 2026-11-05]; 4652 Nome do Card - Atualiza [ao editar, 2026-11-05]; 4654 Adicionar Tiragem [ao editar, 2026-11-05]; 4656 Atualizar Etapas [ao editar, 2026-11-05]; 4722 Aviso de Perdas [ao editar, 2026-11-05]
- **Campos (37 distintos):** STUDIO \| SILK \| DECALQUE, RESPONSÁVEL \| GRAVAÇÃO, AGENDAMENTO \| STUDIO, ENTREGA MATERIAL \| STÚDIO, REGISTRO DE PERCAS, QUANTIDADE DE PERCAS, FOTO \| FINALIZAÇÃO PEDIDO, DATA/HORA \| FINALIZAÇÃO PEDIDO, PREVISÃO \| INÍCIO, PREVISÃO \| FIM, LOCAL \| GRAVAÇÃO, TAMANHO \| GRAVAÇÃO, OBSERVAÇÕES \| PEDIDO, ARQUIVO \| FOTOLITO \| SERIGRAFIA, ARTE IGUAL \| PEDIDO ANTERIOR, ORDEM \| COMPRA, D …
- **Nos planos:** **resgatado agora como FA-26 (09)**
- **Veredito:** Lacuna corrigida nesta versão → FA-26

### A.4.13 Seção Inteligência \| Dados — dono futuro: SINGU / Promo Lux (7 SPAs)

#### SPA 1316 · Empresas (Clientes)

- **Estado:** 3415 itens · última movimentação 2025-10-30 · 5 funis (1 não configurados) · 45 etapas · 38 campos (0 de controle de automação)
- **Funis e etapas:**
  - `278` Cadastro \| Empresas \| CNPJá (8 etapas): Filtro \| Seleção → Automação \| CNPJá → Validação \| Dados → Verificar \| Duplicidade → Cadastrado \| Realizado → Empresa \| Já Constava no CRM → Bem sucedido → Mal sucedido
  - `828` Cadastro \| Empresas \| Raspagem \| Instagram (9 etapas): Seleção \| Instagram \| Concorrente → Automação \| Raspagem → Validação \| Dados → Verificar \| Duplicidade → Cadastrando → Cadastrado \| Realizado → Pendências \| Já Cadastrado → Bem sucedido → Mal sucedido
  - `862` Cadastro \| Empresas \| Raspagem \| LinkedIn (9 etapas): Seleção \| LinkedIn \| Concorrente → Automação \| Raspagem → Validação \| Dados → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastrado → Bem sucedido → Mal sucedido
  - `832` Cadastro \| Empresas \| Agente IA (14 etapas): Adicionar \| Link \| Info \| Empresa (Cliente) → Raspagem \| Site → Raspagem \| Instagram → Raspagem \| LinkedIn → Raspagem \| Facebook → Raspagem \| Google Maps → Automação \| CNPJá → Validação \| Dados → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastrado → Bem sucedido → Mal sucedido
  - `884` Atualização \| Empresa \| Dados \| CNPJá — *não configurado (etapas de fábrica)*
- **Robôs por etapa:** funil 278 `DT1316_278:NEW` → [API & Webhooks] Request to API(Webhook): POST JSON n8n webhook.atomicabr.com.br/webhook/Empresas_Clientes {trigger: filtro_aplicado, item_id, titulo, stage_id, filtros: porte, tipo, natureza_juridica…}
- **Campos (34 distintos):** Novo campo, TIPO, DATA - ABERTURA, SITUAÇÃO CADASTRAL, ENDEREÇO, ESTADOS, CIDADES, CNAES, Capital Social, PORTE, CAPITAL SOCIAL, 0, NATUREZA JURÍDICA, Nome da Empresa, CNPJ da Empresa, Data Inicial da Empresa, Natureza Juridica, Ramo, Telefone Principal, Telefone Secundário, Email, Endereço, CEP, Codigo IBGE, CNAES Secundário, CNAES Principal, Nome fantasia, Cidade, Estado, Atividade Econ …
- **Nos planos:** **resgatado agora como SI-19 (11)**
- **Veredito:** Lacuna corrigida nesta versão → SI-19

#### SPA 1320 · Fornecedores

- **Estado:** 591 itens · última movimentação 2025-11-24 · 7 funis (0 não configurados) · 65 etapas · 31 campos (0 de controle de automação)
- **Funis e etapas:**
  - `280` Cadastro \| Fornecedores \| CNPJá (9 etapas): Filtro \| Seleção → Automação \| CNPJá → Validação \| Dados → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastradas → Bem sucedido → Mal sucedido
  - `844` Cadastro \| Fornecedores \| Raspagem \| Instagram (9 etapas): Seleção \| Link \| Instagram → Automação \| Raspagem → Cadastro \| Realizado → Verificar \| Duplicidade → Validação \| Dados → Cadastrando → Pendências \| Já Cadastradas → Bem sucedido → Mal sucedido
  - `858` Cadastro \| Fornecedores \| Raspagem \| Amigos \| Facebook (9 etapas): Seleção \| Facebook → Automação \| Raspagem → Validação \| Dados → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastradas → Bem sucedido → Mal sucedido
  - `860` Cadastro \| Fornecedores \| Raspagem \| Amigos \| Facebook (9 etapas): Seleção \| Facebook → Automação \| Raspagem → Validação \| Dados → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastradas → Bem sucedido → Mal sucedido
  - `848` Cadastro \| Fornecedores \| Google Maps (10 etapas): Seleção \| Cidade \| Google Maps → Seleção \| Ramo de Atividade → Automação \| Raspagem → Validação \| Dados → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastradas → Bem sucedido → Mal sucedido
  - `846` Cadastro \| Fornecedores \| Agente IA (14 etapas): Adicionar \| Link \| Info \| Fornecedor → Raspagem \| Site → Raspagem \| Instagram → Raspagem \| LinkedIn → Raspagem \| Google Maps → Raspagem \| Facebook → Validação \| Dados → Automação \| CNPJá → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastradas → Bem sucedido → Mal sucedido
  - `872` Cadastro \| Fornecedores \| Planilhas (5 etapas): Adicionar \| Planilha → Preparar → Aprovação → Bem sucedido → Mal sucedido
- **Robôs por etapa:** funil 280 `DT1320_280:NEW` → [API & Webhooks] Request to API(Webhook): POST JSON n8n webhook.atomicabr.com.br/webhook/Fornecedores {trigger: filtro_aplicado, item_id, titulo, stage_id, filtros: porte, tipo, natureza_juridica…}; funil 846 `DT1320_846:NEW` → [API & Webhooks] Request to API(Webhook): POST JSON n8n.atomicabr.com.br/webhook/9e93…1a1 {ID, LINK_PLANILHA, RAMO, tipo_fornecedor, link_raspagem}
- **Campos (28 distintos):** Novo campo, PORTE, TIPO, Capital Social, Situação Cadastral, Natureza Juridica, Nome da Empresa, Nome Fantasia, CNPJ, Data Inicial, Email, CNAE Principal, CNAE Segundário, Endereço, Estado, Cidade, Codigo do IBGE, CEP, Atividade Economica, Teste N, Quadro Societário, Telefone Principal, Telefone Secundario, CATEGORIA - FORNECEDOR, TIPO - FORNECEDOR, RAMO DE ATIVIDADE - FORNECEDORES, LINK  …
- **Nos planos:** **resgatado agora como SU-47 (03)**
- **Veredito:** Lacuna corrigida nesta versão → SU-47

#### SPA 1324 · Transportadoras

- **Estado:** 15 itens · última movimentação 2025-10-20 · 3 funis (0 não configurados) · 28 etapas · 23 campos (0 de controle de automação)
- **Funis e etapas:**
  - `282` Cadastro \| Transportadoras \| CNPJá (8 etapas): Filtro \| Seleção → Automação \| CNPJá → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastrada → Bem sucedido → Mal sucedido
  - `850` Cadastro \| Transportadoras \| Guias (9 etapas): Site \| Raspagem → Automação \| Raspagem \| Site → Validação \| Dados → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastrada → Bem sucedido → Mal sucedido
  - `854` Cadastro \| Transportadoras \| Agente IA (11 etapas): Requisição \| Cadastro \| Empresa → Busca \| Google → Busca \| Instagram → Busca \| Google Maps → Busca \| CNPJá → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastrada → Bem sucedido → Mal sucedido
- **Robôs por etapa:** funil 282 `DT1324_282:NEW` → [API & Webhooks] Request to API(Webhook): POST JSON n8n webhook.atomicabr.com.br/webhook/Transportadora {trigger: filtro_aplicado, item_id, titulo, stage_id, filtros: porte, tipo, natureza_juridica…}
- **Campos (21 distintos):** Porte, TIPO, Capital Social, Situação Cadastral, Natureza Juridica, Nome da Empresa, Nome Fantasia, CNPJ, Data Inicial, Email, CNAE Principal, CNAE Secundario, Endereço, CEP, Codigo IBGE, Cidade, Estado, Atividade Economica, Quadro Societário, Telefone Principal, Telefone Secundario
- **Nos planos:** **resgatado agora como LO-36 (06)**
- **Veredito:** Lacuna corrigida nesta versão → LO-36

#### SPA 1328 · Stakeholders (Empresas)

- **Estado:** 1464 itens · última movimentação 2026-07-16 · 3 funis (0 não configurados) · 29 etapas · 4 campos (0 de controle de automação)
- **Funis e etapas:**
  - `284` ☑ Stakeholders \| LinkedIn (11 etapas): Seleção \| Empresa + Departamentos → ✨ Abra Cadabra → Buscando Empresa → Buscando Cargos → Verificando Duplicidade → Cadastrando Informações → Departamento Não Encontrados → Cadastro Realizado → Contato Já Cadastrado → Bem sucedido → Mal sucedido
  - `856` ✅ Stakeholders \| Instagram (9 etapas): Link \| Pessoa \| Instagram → Automação \| Raspagem → Validação \| Dados → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastrado → Bem sucedido → Mal sucedido
  - `870` ⚡ Agente IA \| Stakeholders (9 etapas): Link \| Pessoa \| LinkedIn → Automação \| Raspagem → Validação \| Dados → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastrado → Bem sucedido → Mal sucedido
- **Campos (4 distintos):** DEPARTAMENTO \| PROSPECÇÃO, CARGO \| PROSPECÇÃO, EMPRESA \| CAPTAÇÃO \| STAKEHOLDERS, CONTATO
- **Nos planos:** **resgatado agora como SI-20 (11)**; citado no doc 13 (plano de saída)
- **Veredito:** Lacuna corrigida nesta versão → SI-20

#### SPA 1466 · Produtos

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `440` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como GI-35 (04)**
- **Veredito:** Lacuna corrigida nesta versão → GI-35

#### SPA 1816 · Colaboradores \| Concorrentes \| Fornecedores

- **Estado:** 0 itens · última movimentação nunca · 1 funis (0 não configurados) · 10 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `864` Cadastro \| Colaboradores \| Raspagem \| LinkedIn (10 etapas): Seleção \| LinkedIn \| Concorrente \| Fornecedor → Automação \| Colaboradores \| Atuais → Automação \| Ex Colaboradores → Validação \| Dados → Verificar \| Duplicidade → Cadastrando → Cadastro \| Realizado → Pendências \| Já Cadastradas → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como SI-21 (11)**
- **Veredito:** Lacuna corrigida nesta versão → SI-21

#### SPA 1820 · Concorrentes \| Inteligência Dados

- **Estado:** 0 itens · última movimentação nunca · 2 funis (1 não configurados) · 19 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `866` Cadastro \| Concorrentes \| Agente IA (14 etapas): Adicionar \| Link \| Info \| Fornecedor → Raspagem \| Site → Automação \| CNPJá → Raspagem \| Instagram → Raspagem \| Google Maps → Raspagem \| LinkedIn → Raspagem \| Facebook → Validação \| Dados → Verificar \| Duplicidade → Pendências \| Já Cadastradas → Cadastro \| Realizado → Cadastrando → Bem sucedido → Mal sucedido
  - `868` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como SI-22 (11)**
- **Veredito:** Lacuna corrigida nesta versão → SI-22

### A.4.14 Seção Limpeza \| Copa \| Conservação — dono futuro: Sistema de DP (2 SPAs)

#### SPA 1388 · Compras

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `316` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-30 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-30

#### SPA 1514 · Limpeza

- **Estado:** 1 itens · última movimentação 2025-12-03 · 6 funis (6 não configurados) · 30 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `480` Segunda — *não configurado (etapas de fábrica)*
  - `482` Terça — *não configurado (etapas de fábrica)*
  - `484` Quarta — *não configurado (etapas de fábrica)*
  - `486` Quinta — *não configurado (etapas de fábrica)*
  - `488` Sexta — *não configurado (etapas de fábrica)*
  - `490` Sábado — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-31 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-31

### A.4.15 Seção Logística — dono futuro: Loggi Flow V2 (8 SPAs)

#### SPA 1218 · Cotações \| Log

- **Estado:** 890 itens · última movimentação 2026-04-26 · 3 funis (2 não configurados) · 18 etapas · 54 campos (10 de controle de automação)
- **Funis e etapas:**
  - `188` ✅ Cotações \| Log (8 etapas): Material Liberado \| Transporte/Cotação → Levantamento \| Transportadoras → Lista / Transmissão \| Transportadoras → Cotação \| Automática → Cotação \| Semi-Automática → Ranking → Transporte Selecionado → Pendências
  - `1672` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1652` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4562 Nome do Card [manual, 2026-11-05]; 4564 Adicionar Produtos [manual, 2026-11-05]; 4758 Ranking Transportadoras [manual, 2026-11-05]
- **Campos (44 distintos):** FRETE, VALOR \| COTAÇÃO R$, Nº COTAÇÃO, REMETENTE, DESTINATÁRIO, PESO TOTAL, VALOR DA NOTA FISCAL, QTD VOLUMES TOTAL, TRANSPORTADORAS, CONTATO \| TRANSPORTADORA, TIPO \| COLETA, ORDEM \| COMPRA, NOTA FISCAL, PREVISÃO \| ENTREGA, GRUPO \| PRODUÇÃO, NEGOCIO, TRANSPORTADORA \| PRE-SELECIONADA, TRANSPORTADORA \| SELECIONADA, CONTATO \| TRANSPORTADORA PRE-SELECIONADA, VALOR \| FRETE PRE-SELECI …
- **Nos planos:** por id em 06
- **Veredito:** Já estava nos planos (vivo; dono futuro Loggi Flow V2)

#### SPA 1222 · Coletas \| Log

- **Estado:** 5 itens · última movimentação 2026-04-21 · 5 funis (2 não configurados) · 38 etapas · 23 campos (1 de controle de automação)
- **Funis e etapas:**
  - `190` ✅ Coleta \| Transportadoras (8 etapas): Agendamento Coleta \| Transportadoras → Solicitação Coleta → Coleta Agendada → Aguardando Coleta → Coleta Realizada → Solicitação \| Pagamento → Material Recebido \| Transportadora / Cliente → Pendências
  - `1654` ▶ Coleta \| Motorista Terceirizado (9 etapas): Localizar \| Motorista Terceirizado → Motorista Contratado → Validar Motorista → Aguardando Coleta \| Motorista / Terceirizado → Coleta Realizada → Material Recebido \| Transportadora / Cliente → Solicitação \| Pagamento → Material Recebido \| Transportadora / Cliente → Pendências
  - `202` ⚡ Programar \| Coletas (11 etapas): Transporte \| Selecionado → Solicitar \| Emissão \| Nota Fiscal → Nota Fiscal \| Emitida → Material \| Liberado \| Coleta → Análise \| Prazos → Coleta \| Transportadoras → Coleta \| Lalamove → Coleta \| Terceirizados → Pendências → Bem sucedido → Mal sucedido
  - `1674` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1658` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4568 Adicionar Produtos [manual, 2026-11-05]
- **Campos (22 distintos):** FRETE POR CONTA, VALOR - COTAÇÃO R$, Nº COTAÇÃO, REMETENTE, DESTINATÁRIO, PESO TOTAL, VALOR DA NOTA FISCAL, CAIXA PP \| A10 x L31 x C31, CAIXA P \| A27 x L33 x C33, CAIXA M \| A33 x L33 x C47, CAIXA G \| A36 x L36 x C54, CAIXA GG \| A40 x L50 x C060, VOLUMES TOTAL, TRANSPORTADORAS, CONTATO \| TRANSPORTADORA, ORDEM \| COMPRA, PREVISÃO DE COLETA, RESPONSÁVEL \| COLETA \| TRANSPORTADORA, NOT …
- **Nos planos:** por id em 06
- **Veredito:** Já estava nos planos (vivo; dono futuro Loggi Flow V2)

#### SPA 1226 · Pagamentos \| Log

- **Estado:** 2 itens · última movimentação 2025-10-19 · 2 funis (1 não configurados) · 12 etapas · 9 campos (0 de controle de automação)
- **Funis e etapas:**
  - `192` Solicitações \| Pagamento \| Logística (7 etapas): Solicitações \| Pagamento \| Logística → Pagamentos \| Realizados → Comprovante \| Pagamento \| Enviado → Pagamento \| Validado \| Beneficiário → Pendências → Bem sucedido → Mal sucedido
  - `1048` Histórico \| Pagamentos \| Log — *não configurado (etapas de fábrica)*
- **Campos (9 distintos):** PRAZO \| PAGAMENTO, NEGÓCIO, FAVORECIDO, CHAVE \| PIX \| FAVORECIDO, TIPO \| CHAVE \| PIX, PIX VALIDADO, OBSERVAÇÕES \| SOLICITAÇÃO \| PAGAMENTO, FAVORECIDO \| CREDOR, TIPO PAGAMENTO \| LOG
- **Nos planos:** por id em 06
- **Veredito:** Já estava nos planos (vivo; dono futuro Loggi Flow V2)

#### SPA 1230 · Acompanhamentos \| Log

- **Estado:** 22 itens · última movimentação 2026-04-30 · 5 funis (4 não configurados) · 28 etapas · 36 campos (2 de controle de automação)
- **Funis e etapas:**
  - `194` ✅ Acompanhamento \| Transportadoras (8 etapas): Material \| Recebido/Coletado \| Transportadora → Material Trânsito \| Transportadora → Em Trânsito \| Normal → Em Trânsito \| Risco de Atraso → Em Trânsito \| Atrasado → Material \| Entregue → Entrega \| Finalizada → Pendências
  - `880` Acompanhamento \| Automático \| API \| Transportadoras — *não configurado (etapas de fábrica)*
  - `882` Acompanhamento \| Manual \| Transportadoras — *não configurado (etapas de fábrica)*
  - `1676` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1656` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4572 Adicionar Produtos [manual, 2026-11-05]; 4736 Nome Card [ao editar, 2026-11-05]
- **Campos (34 distintos):** FRETE, VALOR \| COTAÇÃO R$, Nº COTAÇÃO, REMETENTE, DESTINATÁRIO, PESO TOTAL, VALOR DA NOTA FISCAL, QDT VOLUMES TOTAL, TRANSPORTADORAS, CONTATO \| TRANSPORTADORA, ORDEM \| COMPRA, PREVISÃO DE COLETA, RESPONSÁVEL \| COLETA \| TRANSPORTADORA, PREVISÃO \| ENTREGA, #TIPOLOG, GRUPO \| PRODUÇÃO, NOTA FISCAL, RESPONSÁVEL \| RECEBIMENTO, CÓDIGO \| RASTREIO, DATA ENTREGA \| PEDIDO, COMPROVANTE \| E …
- **Nos planos:** por id em 06
- **Veredito:** Já estava nos planos (vivo; dono futuro Loggi Flow V2)

#### SPA 1234 · Entregas \| Log

- **Estado:** 1 itens · última movimentação 2025-12-22 · 6 funis (2 não configurados) · 47 etapas · 42 campos (0 de controle de automação)
- **Funis e etapas:**
  - `212` ✅ Seleção \| Entrega (7 etapas): Chegou \| Filial Destino → Reanálise de Prazos → Entrega \| Transportadora → Entrega \| Motorista \| Terceirizado → Entrega \| Lalamove → Bem sucedido → Mal sucedido
  - `214` Entrega \| Transportadora (6 etapas): ▶ Entrega \| Transportadora → ✅ Em Rota de Entrega → ⚠ Entrega \| Risco de Atraso → ⛔ Entrega \| Atrasada → ✨ Material Entregue → ⚠ Pendências
  - `216` Entrega \| Motorista Terceirizado (15 etapas): Entrega \| Motorista \| Terceirizado → Notificar \| Transportadora \| Coleta → Localizar \| Motorista \| Terceirizado → Motorista \| Contratado → Validar \| Motorista → Criar \| Autorização \| Retira → Enviar \| Autorização → Validar \| Recebimento \| Autorização → Aguardando \| Coleta \| Motorista \| Terceirizado → Coleta \| Realizada → Material \| Entregue \| Cliente → Material \| Entregue \| Cliente → Solicitações \| Pagamento → Bem sucedido → Mal sucedido
  - `218` Validação \| Motorista Terceirizado (9 etapas): Validação \| Motorista → Solicitação \| Documentos \| Motorista → Chamada \| Vídeo \| Validando Identidade → Consulta \| Restrições \| Jurídicas \| Motorista → Consulta \| Restrições \| Financeiras → Motorista \| Aprovado → Motorista \| Reprovado → Bem sucedido → Mal sucedido
  - `1696` ⛔ Pendências — *não configurado (etapas de fábrica)*
  - `1694` ⏱ Histórico — *não configurado (etapas de fábrica)*
- **Robôs por etapa:** funil 216 `DT1234_216:UC_9EPKSR` → Copy SPA: Copia o item para o funil 218 (etapa DT1234_218:NEW); funil 218 `DT1234_218:UC_85AQ46` → Copy SPA: Copia o item de volta para o funil 216 (etapa DT1234_216:UC_DKJRXC)
- **Processos de negócio:** 4574 Adicionar Produtos [manual, 2026-11-05]
- **Campos (42 distintos):** FRETE POR CONTA, VALOR \| COTAÇÃO R$, Id's \| Produto, Id \| Cliente, Quantidade \| Produto, Peso Bruto \| Produto, Peso Liquido \| Produto, TIPO DE NOTA, Nº COTAÇÃO, CPF_CNPJ_CLIENTE, CEP_ENTREGA, REMETENTE, DESTINATÁRIO, PESO TOTAL, VALOR DA NOTA FISCAL, CAIXA PP \| A10 x L31 x C31, CAIXA P \| A27 x L33 x C33, CAIXA M \| A33 x L33 x C47, CAIXA G \| A36 x L36 x C54, CAIXA GG \| A40 x L50 …
- **Nos planos:** por id em 06; por nome em 06
- **Veredito:** Já estava nos planos (vivo; dono futuro Loggi Flow V2)

#### SPA 1452 · Planejamentos \| Log

- **Estado:** 73 itens · última movimentação 2026-04-15 · 4 funis (3 não configurados) · 24 etapas · 35 campos (5 de controle de automação)
- **Funis e etapas:**
  - `424` ✅ Planejamento \| Transporte (9 etapas): Solicitações \| Planejamento → Levantamento \| Transportadoras → Lista \| Transmissão \| Transportadoras → Cotação \| Automática → Cotação \| Semi-Automática → Ranking + Barato → Ranking + Rápido → Pré-Selecionada → Pendências
  - `1208` Visão 360º \| Logística — *não configurado (etapas de fábrica)*
  - `1748` Transportadora \| Pre-Selecionada — *não configurado (etapas de fábrica)*
  - `1746` ⏱ Histórico \| Cotação — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4522 Adicionar Produtos LOG [manual, 2026-11-05]; 4748 Nome Card [ao editar, 2026-11-05]; 4750 Valor Cotação [manual, 2026-11-05]; 4752 Quantidade Volumes [ao criar e ao editar, 2026-11-05]
- **Campos (30 distintos):** VENDEDOR, NEGOCIO, DATA/HORA \| PEDIDO, DATA LIMITE \| DESPACHO \| ENVIO, ARTES \| MOCKUP \| APROVADO, MATERIAL \| EVENTO, REMETENTE, TRANSPORTADORAS, CONTATO \| TRANSPORTADORA, VALOR NOTA \| FRETE, CAIXA PP \| A10 x L31 x C31, CAIXA P \| A27 x L33 x C33, CAIXA M \| A33 x L33 x C47, CAIXA GG \| A40 x L50 x C60, CAIXA G \| A36 x L36 x C54, PESO TOTAL, QTD VOLUMES TOTAL, VALOR \| COTAÇÃO, V …
- **Nos planos:** por id em 06
- **Veredito:** Já estava nos planos (vivo; dono futuro Loggi Flow V2)

#### SPA 1690 · Lalamove

- **Estado:** 11 itens · última movimentação 2026-04-05 · 4 funis (0 não configurados) · 41 etapas · 96 campos (3 de controle de automação)
- **Funis e etapas:**
  - `730` ✅ Lalamove \| Automático (18 etapas): Solicitações \| Lalamove → Agrupar \| Pedidos → Pedido \| Lalamove → Cotação → Fazer Pedido → Encontrando Motorista → Acrescentar \| Taxa Urgência → Motorista a Caminho \| Coleta → Trocar Motorista → Cancelar Pedido → Pendências \| Fora Rota \| Parado \| Risco Atraso → Pedido Coletado → Motorista a Caminho \| Entrega → Pedido \| Entregue → Solicitações \| Pagamento → Pedidos \| Declinados → Pedido \| Entregue → Pedidos \| Declinados
  - `1406` ▶ Lalamove \| Manual (8 etapas): Solicitação \| Lalamove \| Manual → Coleta \| Solicitada \| Aplicativo → Motorista \| Aceitou \| Corrida → Coleta \| Realizada → Material \| Entregue \| Destinatário → Pendências → Bem sucedido → Mal sucedido
  - `876` ⚡ Agendamentos \| Lalamove (11 etapas): Solicitação \| Agendamento \| Lalamove → Validação \| Dados → Cotação → Solicitar \| Agendamento da Corrida → Corrida \| Agendada \| Sistema → Corrida \| Agendada \| Motorista Aceitou → Trocar \| Motorista → Cancelar \| Pedido → Pendências → Bem sucedido → Mal sucedido
  - `878` ⏱ Histórico (4 etapas): Concluídos → Cancelados → Bem sucedido → Mal sucedido
- **Processos de negócio:** 4492 Trocar Motorista - LOG [manual, 2026-11-05]; 4494 Cancelar Pedido - LOG [manual, 2026-11-05]; 4496 Taxa de Urgência - LOG [manual, 2026-11-05]; 4510 Nome do Card [ao editar, 2026-11-05]; 4580 Adicionar Produtos [manual, 2026-11-05]
- **Campos (91 distintos):** VENDEDOR, DATA/HORA \| PEDIDO, DATA LIMITE \| DESPACHO \| ENVIO, FRETE, MATERIAL \| EVENTO, ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?, OBSERVAÇÕES:, DATA ENTREGA \| PEDIDO, VALOR TOTAL COTAÇÃO \| PEDIDO, DATA/HORA \| COLETA \| PEDIDO, EMPRESA \| SOLICITANTE \| LALAMOVE, NÚMERO PLACA \| MOTORISTA, CELULAR \| MOTORISTA, ACOMPANHAMENTO \| MAPA \| LALAMOVE, STATUS GERAL \| LALAMOVE, STOP  …
- **Nos planos:** por id em 07
- **Veredito:** Já estava nos planos (vivo; dono futuro Lalamove V2)

#### SPA 1810 · Validação \| Transporte

- **Estado:** 0 itens · última movimentação nunca · 2 funis (0 não configurados) · 22 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `836` Validação \| Transportadora (12 etapas): Validar \| Transportadora → Validação \| Dados \| Receita → Consulta \| Escavador → Consulta \| Financeira → Imagens \| Google Street View → Comentários \| Google → Info \| Reclame Aqui → Validação \| Presencial \| Motoboy → Transportadora \| Validada → Risco de Fraude \| Pendências → Bem sucedido → Mal sucedido
  - `1368` Validação \| Motorista \| Terceirizado (10 etapas): Validação \| Motorista → Solicitação \| Documentos \| Motorista → Chamada \| Vídeo \| Validando Identidade → Consulta \| Restrições \| Jurídicas \| Motorista → Consulta \| Restrições \| Financeiras → Motorista \| Aprovado → Consulta \| Placa \| Veículo → Motorista \| Reprovado → Bem sucedido → Mal sucedido
- **Processos de negócio:** 4570 Adicionar Produtos [manual, 2026-11-05]
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 05, 06; por nome em 06
- **Veredito:** Já estava nos planos (vazio; dono futuro Loggi Flow V2)

### A.4.16 Seção Manuseio \| Embalagem — dono futuro: Fast Gravações (3 SPAs)

#### SPA 1518 · Gestão \| Manuseio

- **Estado:** 0 itens · última movimentação nunca · 11 funis (0 não configurados) · 116 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `492` Planejamento \| Times (7 etapas): Fila \| Manuseio → Manuseio \| Agendado → Manuseio \| Urgente → Manuseio \| Diário → Em Manuseio → Bem sucedido → Mal sucedido
  - `1682` Time \| Manu 01 (10 etapas): Fila \| Manuseio → Manuseio Diário → Em Manuseio → Aprovação \| Peça Piloto → Manuseio \| Finalizado → Registro \| Percas → Material \| Liberado Coleta → Contagem → ✅ Material \| Coletado → ⚠ Pendências
  - `742` Manu \| 02 (11 etapas): Fila \| Manuseio → Manuseio \| Diário → Em Manuseio → Aprovação \| Peça Piloto → Manuseio \| Finalizado → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `744` Manu \| 03 (11 etapas): Fila \| Manuseio → Manuseio \| Diário → Em Manuseio → Aprovação \| Peça Piloto → Manuseio \| Finalizado → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `746` Manu \| 04 (11 etapas): Fila \| Manuseio → Manuseio \| Diário → Em Manuseio → Aprovação \| Peça Piloto → Manuseio \| Finalizado → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `748` Manu \| 05 (11 etapas): Fila \| Manuseio → Manuseio \| Diário → Em Manuseio → Aprovação \| Peça Piloto → Manuseio \| Finalizado → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `750` Manu \| 06 (11 etapas): Fila \| Manuseio → Manuseio \| Diário → Em Manuseio → Aprovação \| Peça Piloto → Manuseio \| Finalizado → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `752` Manu \| 07 (11 etapas): Fila \| Manuseio → Manuseio \| Diário → Em Manuseio → Aprovação \| Peça Piloto → Manuseio \| Finalizado → Nome → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `754` Manu \| 08 (11 etapas): Fila \| Manuseio → Manuseio \| Diário → Em Manuseio → Aprovação \| Peça Piloto → Manuseio \| Finalizado → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `756` Manu \| 09 (11 etapas): Fila \| Manuseio → Manuseio \| Diário → Em Manuseio → Aprovação \| Peça Piloto → Manuseio \| Finalizado → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
  - `758` Manu \| 10 (11 etapas): Fila \| Manuseio → Manuseio \| Diário → Em Manuseio → Aprovação \| Peça Piloto → Manuseio \| Finalizado → Registro \| Percas → Material \| Liberado \| Coleta → Material \| Coletado → Pendências → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 00, 08, 09, 21; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vazio; dono futuro Fast Gravações) — os 10 times de manuseio (FA-08) e o registro de perdas por time conferidos

#### SPA 1744 · Conserto \| Interno

- **Estado:** 0 itens · última movimentação nunca · 1 funis (0 não configurados) · 9 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `780` Solicitações \| Conserto (9 etapas): Solicitações \| Conserto → Consertos \| Diário → Consertos \| Urgente → Material \| Em Conserto → Material \| Consertado → Material \| Sem Conserto → Pendências → Bem sucedido → Mal sucedido
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como ES-35 (08)**
- **Veredito:** Lacuna corrigida nesta versão → ES-35

#### SPA 2264 · Box \| Manuseio

- **Estado:** 0 itens · última movimentação nunca · 2 funis (1 não configurados) · 12 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1678` Box \| Entrada (7 etapas): Iniciar → Preparar → Aprovação → Nome → Nome → Bem sucedido → Mal sucedido
  - `1680` Box \| Saída — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 21; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vazio; dono futuro Fast Gravações)

### A.4.17 Seção RH \| Gestão de Talentos — dono futuro: Sistema de DP (8 SPAs)

#### SPA 1332 · Banco \| Talentos

- **Estado:** 1 itens · última movimentação 2025-09-19 · 1 funis (1 não configurados) · 5 etapas · 1 campos (0 de controle de automação)
- **Funis e etapas:**
  - `286` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos (1 distintos):** Novo campo
- **Nos planos:** por id em 14; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro Sistema de DP)

#### SPA 1550 · Recrutamento

- **Estado:** 4 itens · última movimentação 2025-11-27 · 6 funis (0 não configurados) · 61 etapas · 55 campos (0 de controle de automação)
- **Funis e etapas:**
  - `528` Recrutamento (10 etapas): Solicitação \| Vaga → Planejamento \| Vaga → Divulgação \| Vaga → Inscritos → Triagem → Pré-Selecionados → Finalistas → Candidatos \| Eliminados → Bem sucedido → Mal sucedido
  - `544` Processo \| Seletivo \| Fase 1 (16 etapas): Aprovados \| Processo \| Seletivo \| Fase 1 → Consulta \| Restrições \| Financeiras → Consulta \| Infosimples → Consulta \| Escavador → Consulta \| Maltego → Consulta \| OSINT → Resultado \| Consulta \| Infosimples → Análise \| Instagram → Análise \| LinkedIn → Análise \| Facebook → Análise \| X (Antigo Twitter) → Consulta \| Último \| Empregador → Aprovados \| Fase 2 → Candidatos \| Eliminados → Bem sucedido → Mal sucedido
  - `578` Processo \| Seletivo \| Fase 2 (6 etapas): Aprovados \| Processo \| Seletivo \| Fase 2 → Vídeo \| Entrevista \| Virtual → Aprovados \| Fase 3 → Candidatos \| Eliminados → Bem sucedido → Mal sucedido
  - `580` Processo \| Seletivo \| Fase 3 (8 etapas): Processo \| Seletivo \| Fase 3 → Enviar \| Informações \| Candidato → Entrevista \| Pessoal → Bateria \| Testes → Aprovados → Candidatos \| Eliminados → Bem sucedido → Mal sucedido
  - `534` Testes \| Seleção (13 etapas): Teste \| Raciocínio \| Lógico → Teste \| Fit Cultural → Teste \| Conhecimento \| Técnico → Teste \| Tecnologia \| Teórico → Teste \| Tecnologia \| Prático → Teste \| Inteligência \| Emocional → Teste \| Conhecimento \| Métodos Ágeis → Teste \| Argumentação \| Telefone → Teste \| Comunicação \| Escrita → Teste \| Comunicação \| Oral → Teste \| Comunicação \| Oral → Bem sucedido → Mal sucedido
  - `532` Processo \| Seletivo \| Fase 4 (8 etapas): Entrevistas Finais → Oferta \| Emprego → Oferta \| Emprego \| Aceita → Fechamento \| Vaga → Solicitação \| Contratação \| Candidato → Pendências → Bem sucedido → Mal sucedido
- **Robôs por etapa:** funil 544 `DT1550_544:UC_LUKMSE` → [API & Webhooks] Request to API(Webhook): POST JSON n8n webhook.atomicabr.com.br/webhook/RH-Escavador {Dados: UF_CRM_218_1761248137, ID_Kanban}
- **Campos (55 distintos):** FIT CULTURAL, ORIGEM - CANDIDATO, VAGA - RECRUTAMENTO, NÍVEL - HIERÁRQUICO, SOLICITANTE, PROPOSTA SALARIAL R$, REMUNERAÇÃO VARIÁVEL - TASK GIFTS R$, VT - VALE TRANSPORTE, DATA INÍCIO, LINK CANDIDATO - SISTEMA RECRUTAMENTO (ATS), A QUEM SE REPORTA, DEPARTAMENTO - ALOCAÇÃO, ÁREA DE ATUAÇÃO, NIVEL HIERÁRQUICO, TIPO DE CONTRATO, SEXO, NÍVEL - ESCOLARIDADE, EXPERIÊNCIA - ATUAÇÃO, PORTAIS DE RE …
- **Nos planos:** **resgatado agora como DP-11 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-11

#### SPA 1570 · Gestão \| Desenvolvimento

- **Estado:** 0 itens · última movimentação nunca · 7 funis (7 não configurados) · 35 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `546` Avaliação \| Desempenho — *não configurado (etapas de fábrica)*
  - `548` Plano \| Desenvolvimento \| Pessoal — *não configurado (etapas de fábrica)*
  - `550` Plano \| Desenvolvimento \| Liderança — *não configurado (etapas de fábrica)*
  - `618` Avaliação \| Experiência \| 15 Dias — *não configurado (etapas de fábrica)*
  - `620` Avaliação \| Experiência \| 30 Dias — *não configurado (etapas de fábrica)*
  - `622` Avaliação \| Experiência \| 60 Dias — *não configurado (etapas de fábrica)*
  - `624` Avaliação \| Experiência \| 90 Dias — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-20 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-20

#### SPA 1612 · Onboarding

- **Estado:** 0 itens · última movimentação nunca · 11 funis (9 não configurados) · 55 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `604` Treinamento \| Quem Somos (5 etapas): Quem Somos → O que Fazemos → Princípios e Valores → Bem sucedido → Mal sucedido
  - `594` Treinamento \| Departamentos \| Empresa — *não configurado (etapas de fábrica)*
  - `602` Treinamento \| Fluxograma \| Empresa (5 etapas): Como Fazemos → Preparar → Aprovação → Bem sucedido → Mal sucedido
  - `606` Tour \| Empresa — *não configurado (etapas de fábrica)*
  - `590` Treinamento \| PC e Rede — *não configurado (etapas de fábrica)*
  - `610` Treinamento \| Bitrix24 — *não configurado (etapas de fábrica)*
  - `586` Treinamento \| Telefonia — *não configurado (etapas de fábrica)*
  - `592` Treinamento \| Whaticket — *não configurado (etapas de fábrica)*
  - `588` Treinamento \| Gmail — *não configurado (etapas de fábrica)*
  - `596` Treinamento \| Tarefas e Rotinas \| Específico Vaga — *não configurado (etapas de fábrica)*
  - `600` Treinamento \| Tarefas e Rotinas \| Departamento — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 03; falso positivo descartado: doc 03 cita o funil 1612 de Compras 2.0, não o SPA Onboarding; **resgatado agora como DP-21 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-21

#### SPA 1616 · Treinamento

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `616` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-22 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-22

#### SPA 1802 · Endomarketing

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `824` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-23 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-23

#### SPA 2038 · Portal \| Colaborador

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1334` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-24 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-24

#### SPA 2060 · Gestão \| Disciplinar

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1380` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-25 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-25

### A.4.18 Seção Tecnologia \| Processos — dono futuro: TI interno (fora do escopo) (8 SPAs)

#### SPA 1262 · Criação \| Acessos

- **Estado:** 0 itens · última movimentação nunca · 5 funis (5 não configurados) · 25 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `248` Criação \| Gmail — *não configurado (etapas de fábrica)*
  - `442` Criação \| Bitrix24 — *não configurado (etapas de fábrica)*
  - `444` Criação \| Whaticket — *não configurado (etapas de fábrica)*
  - `446` Criação \| Acesso \| PC — *não configurado (etapas de fábrica)*
  - `448` Criação \| Ponto \| Digital — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 19; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vazio; dono futuro TI interno (fora do escopo))

#### SPA 1266 · Gestão \| Acessos

- **Estado:** 2 itens · última movimentação 2025-10-02 · 1 funis (1 não configurados) · 5 etapas · 1 campos (0 de controle de automação)
- **Funis e etapas:**
  - `250` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos (1 distintos):** TESTE
- **Nos planos:** por id em 19; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vivo; dono futuro TI interno (fora do escopo))

#### SPA 1270 · Auditoria \| Acessos

- **Estado:** 0 itens · última movimentação nunca · 3 funis (3 não configurados) · 15 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `252` Auditoria \| Computador — *não configurado (etapas de fábrica)*
  - `258` Auditoria \| Celular \| Corporativo — *não configurado (etapas de fábrica)*
  - `260` Auditoria \| Aplicações \| Comunicação — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 19; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vazio; dono futuro TI interno (fora do escopo))

#### SPA 1276 · Manutenção \| Infra \| Tecnologia

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `254` Rotina \| Backup — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 19; por nome em 19; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vazio; dono futuro TI interno (fora do escopo))

#### SPA 1280 · Pagamentos \| Tecnologia e Processos

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `256` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 19
- **Veredito:** Já estava nos planos (vazio; dono futuro TI interno (fora do escopo))

#### SPA 1362 · Compras \| Tecnologia e Processos

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `304` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como BX-18 (13)**
- **Veredito:** Lacuna corrigida nesta versão → BX-18

#### SPA 1824 · Modelagem \| Concorrentes

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `886` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como SI-23 (11)**
- **Veredito:** Lacuna corrigida nesta versão → SI-23

#### SPA 2272 · Gravação

- **Estado:** 4 itens · última movimentação 2026-02-24 · 1 funis (1 não configurados) · 5 etapas · 6 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1734` Pipeline Padrão — *não configurado (etapas de fábrica)*
- **Campos (6 distintos):** VALOR UNITARIO GRAVAÇÃO, VALOR TOTAL GRAVAÇÃO, TIPO DE GRAVAÇÃO, TAMANHO DA GRAVAÇÃO, NOME DO PRODUTO, CÓDIGO \| PRODUTO
- **Nos planos:** **resgatado agora como BX-19 (13)**; citado no doc 13 (plano de saída)
- **Veredito:** Lacuna corrigida nesta versão → BX-19

### A.4.19 Seção (sem seção) — dono futuro: vários (9 SPAs)

#### SPA 1886 · Gestão \| Resultados

- **Estado:** 1 itens · última movimentação 2025-12-05 · 4 funis (4 não configurados) · 20 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `924` Gestão \| Objetivos — *não configurado (etapas de fábrica)*
  - `1162` Plano de Cargos e Salários — *não configurado (etapas de fábrica)*
  - `1164` Avaliação — *não configurado (etapas de fábrica)*
  - `1166` Testes — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como DP-27 (14)**
- **Veredito:** Lacuna corrigida nesta versão → DP-27

#### SPA 1954 · Follow Up \| Orçamentos

- **Estado:** 0 itens · última movimentação nunca · 4 funis (3 não configurados) · 27 etapas · 8 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1430` Análise \| Perfil \| Comprador (12 etapas): Análise \| Perfil \| Comprador → Rastreio \| Redes \| Sociais → Pontos \| Conexão \| Empatia → Perfil \| Comportamental \| Comprador → Levantamento \| Objeções → Levantamento \| Dores \| Cargo → Levantamento \| Dores \| Ramo de Atividade → Fluxo \| Cadência \| 01 → Fluxo \| Cadência \| 02 → Fluxo \| Cadência \| 03 → Bem sucedido → Mal sucedido
  - `998` Fluxo \| Cadência \| 01 — *não configurado (etapas de fábrica)*
  - `1426` Fluxo \| Cadência \| 02 — *não configurado (etapas de fábrica)*
  - `1428` Fluxo \| Cadência \| 03 — *não configurado (etapas de fábrica)*
- **Campos (8 distintos):** TEMPERATURA - NEGOCIAÇÃO, CONTATO, CONECTADO?, DATA - PREVISTA - FECHAMENTO, FONTE - CLIENTE, PRIMEIRA - NEGOCIAÇÃO, RISCO - PERDA - NEGÓCIO, 01. teste
- **Nos planos:** por id em 01, 11; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vazio; dono futuro Promo Champions V2.1 (cadência) + SINGU/Lux (perfil))

#### SPA 2010 · Comercial \| SDR

- **Estado:** 0 itens · última movimentação nunca · 3 funis (3 não configurados) · 15 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1290` Vendas \| Mensal \| SDR — *não configurado (etapas de fábrica)*
  - `1310` Follow Up \| SDR — *não configurado (etapas de fábrica)*
  - `1312` Listagem \| Empresas \| Prospecção — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como CH-90 (01)**
- **Veredito:** Lacuna corrigida nesta versão → CH-90

#### SPA 2018 · Cotações \| Comercial

- **Estado:** 11 itens · última movimentação 2026-01-06 · 8 funis (6 não configurados) · 48 etapas · 32 campos (8 de controle de automação)
- **Funis e etapas:**
  - `1306` ✅ Cot \| Pronta Entrega \| Liso (9 etapas): ▶ Realizar Cotação → ⚡ Levantamento \| Fornecedores → ✳ Lista \| Transmissão \| Fornecedores → ⚡ Cotação \| Automática → ⚡ Cotação \| Semi-Automática → Ranking \| Mais Barato → Ranking \| Mais Rápido → ✅ Fornecedor \| Selecionado → ⚠ Pendências
  - `1322` ▶ Cot \| Gravação (9 etapas): ▶ Realizar Cotação → ⚡ Levantamento \| Fornecedores → ✳ Lista \| Transmissão \| Fornecedores → ⚡ Cotação \| Automática → ⚡ Cotação \| Semi-Automática → Ranking \| Mais Barato → Ranking \| Mais Rápido → ✅ Fornecedor \| Selecionado → ⚠ Pendências
  - `1314` Cotação \| Bonés — *não configurado (etapas de fábrica)*
  - `1316` Cotação \| Camisetas — *não configurado (etapas de fábrica)*
  - `1318` Cotação \| Eletrônicos — *não configurado (etapas de fábrica)*
  - `1320` Cotação \| Importados — *não configurado (etapas de fábrica)*
  - `1726` ⏱ Histórico \| Cot \| Produto — *não configurado (etapas de fábrica)*
  - `1728` ⏱ Histórico \| Cot \| Gravação — *não configurado (etapas de fábrica)*
- **Processos de negócio:** 4600 Adiciona Fornecedores [manual, 2026-11-05]; 4604 Adicionar Tiragem [manual, 2026-11-05]; 4606 Adicionar Valor Total\|Unitário [ao editar, 2026-11-05]
- **Campos (24 distintos):** FORNECEDOR \| PRINCIPAL, DATA/HORA \| COTAÇÃO, VENDEDOR \| CLOSER, VALOR \| UNITÁRIO, VALOR \| TOTAL, VARIAÇÃO \| COR \| ÍTEM, QDE. \| ÍTENS \| COTAÇÃO, GRUPO \| COR \| ÍTEM, RAMO DE ATIVIDADE \| FORNECEDOR \| PRODUTO, GRUPO \| PRODUÇÃO, NUANCE \| COR \| ÍTEM, FOTO \| MOCKUP \| COTAÇÃO, PRAZO \| ENTREGA \| COTAÇÃO, TEXTO \| COTAÇÃO, ENVIAR \| COTAÇÃO \| FORNECEDOR, OBSERVAÇÕES \| COTAÇÃO, …
- **Nos planos:** **resgatado agora como GI-34 (04)**
- **Veredito:** Lacuna corrigida nesta versão → GI-34

#### SPA 2034 · Cotação \| Gravação \| Comercial

- **Estado:** 1 itens · última movimentação 2025-10-14 · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1332` Novo Pipeline — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 04
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Gifts V4)

#### SPA 2054 · Item \| Negócio

- **Estado:** 54 itens · última movimentação 2026-03-28 · 2 funis (0 não configurados) · 20 etapas · 62 campos (1 de controle de automação)
- **Funis e etapas:**
  - `1372` ✅ Item \| Negócio (3 etapas): Detalhamento \| Ítens \| Negócio → Enviar Pedido \| Compras → Mal sucedido
  - `1722` ⚡ Visão 360º \| Item (17 etapas): Pedido \| Emitido → Cotação \| Compras → Compro \| Pronta Entrega → Transporte \| Externo → Transporte \| Interno → Triagem → Fabricação \| Fornecedor → Armazenado → Gravação \| Interna → Gravação \| Externa → Manuseio → Expedição → Transporte \| Cliente → Entregue → Pendência → Bem sucedido → Mal sucedido
- **Processos de negócio:** 4498 Adicionar Produtos [manual, 2026-11-05]; 4544 Grupo de Produtos [manual, 2026-11-05]
- **Campos (61 distintos):** STUDIO \| GRAVAÇÃO, STATUS \| COMPRA, STATUS \| ARTES \| FECHAMENTO, STATUS \| LOGÍSTICA, STATUS \| GRAVAÇÃO, STATUS \| MANUSEIO \| EMBALAGEM, STATUS \| EXPEDIÇÃO \| SAÍDA, STATUS \| TRIAGEM, STATUS \| ESTOQUE, STATUS \| PAGAMENTO, STATUS \| FATURAMENTO, PRINT \| COT \| FORNECEDOR \| COMERCIAL, REPETIÇÃO \| PEDIDO, PRAZO \| PAGAMENTO, STATUS - GERAL - PEDIDO, VALOR \| FRETE \| PRÉ-NEGOCIA …
- **Nos planos:** **resgatado agora como CH-89 (01)**; citado no doc 13 (plano de saída)
- **Veredito:** Lacuna corrigida nesta versão → CH-89

#### SPA 2274 · Negócio Distribuído \| Filiais / PAS

- **Estado:** 26 itens · última movimentação 2026-04-26 · 1 funis (0 não configurados) · 5 etapas · 32 campos (8 de controle de automação)
- **Funis e etapas:**
  - `1744` Separação \| Filial (5 etapas): Pedidos → Separar \| Filial \| PA → Filial \| PA → Pedido \| Separado \| Filial \| PA → Pendência
- **Processos de negócio:** 4740 Adicionar Produtos [manual, 2026-11-05]; 4742 Nome Card [ao editar, 2026-11-05]; 4744 Quantidade Produto [ao editar, 2026-11-05]; 4746 Editar Quantidade [ao editar, 2026-11-05]
- **Campos (24 distintos):** FRETE, MATERIAL \| EVENTO, PROPOSTA \| COMERCIAL, ARTE IGUAL \| PEDIDO ANTERIOR, REPETIÇÃO \| PEDIDO, VALOR \| FRETE \| PRÉ-NEGOCIADO, RAZÃO SOCIAL \| VALIDADA?, FILIAIS \| EMPRESA, ENDEREÇO DE ENTREGA É O MESMO DE FATURAMENTO?, ENDEREÇO, CEP, CIDADE, ESTADO, CNPJ \| VALIDADO?, NEGOCIO, ARTES \| MOCKUP \| APROVADO, EXIGÊNCIA \| FATURAMENTO, DATA ENTREGA \| PEDIDO, CNPJ, RAZÃO SOCIAL, INSC …
- **Nos planos:** por id em 00, 01, 06
- **Veredito:** Já estava nos planos (vivo; dono futuro Promo Champions V2.1)

#### SPA 2280 · Automações \| Execuções

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1754` Pipeline padrão — *não configurado (etapas de fábrica)*
- **Campos:** nenhum personalizado
- **Nos planos:** **resgatado agora como BX-17 (13)**
- **Veredito:** Lacuna corrigida nesta versão → BX-17

#### SPA 2284 · Item \| Orçamento

- **Estado:** 0 itens · última movimentação nunca · 1 funis (1 não configurados) · 5 etapas · 0 campos (0 de controle de automação)
- **Funis e etapas:**
  - `1756` Pipeline padrão (5 etapas): MOCKUP \| PENDENTE → MOCKUP \| EM CRIAÇÃO → MOCKUP \| AGUARDANDO APROVAÇÃO → MOCKUP \| APROVADO → MOCKUP \| REPROVADO
- **Campos:** nenhum personalizado
- **Nos planos:** por id em 04, 05; citado no doc 13 (plano de saída)
- **Veredito:** Já estava nos planos (vazio; dono futuro Promo Gifts V4)

