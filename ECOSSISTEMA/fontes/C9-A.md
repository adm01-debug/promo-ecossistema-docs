# C9-A — Documentos dentro dos zips dos backups dos agentes (fatia A, os 180)

- **Fatia:** C9-A (ids `C9-A-NN`). Os 180 documentos de `~/projetos/_tmp/claude/manual/validacao/c9-zip/ext/` (índice em `INDICE.tsv`).
- **Data:** 08/12/2026.
- **Modo:** só leitura. Nada foi alterado fora deste arquivo. Uma consulta de leitura foi feita no banco do Gifts (projeto confirmado antes) para medir o efeito do achado C9-A-01.
- **Como li:** os 180 foram divididos em 9 grupos por assunto (G1 a G9), cada um lido por um leitor com o mesmo roteiro. Pdf, docx e xlsx foram lidos pelo `NNN.conv.txt`. Duas conversões estavam cortadas em 4.096 bytes (036 e 049); essas duas planilhas foram lidas direto do `.xlsx`. Cada fato foi comparado por `grep` com o manual 1.5, `sistemas/`, `capitulos/`, `anexos/`, `fontes/` (COB-C1..C6, C7, C8, BX-B, V1..V4) e `c5-partes/`. Achado repetido entre grupos foi juntado num id só (02, 04, 06 e 07).
- **Conclusão curta:** quase tudo já estava no manual. Boa parte destes zips são cópias dos mesmos documentos do servidor que as coberturas COB-C1 (processos de 2024), COB-C3 (APIs de fornecedores e "Produtos - Bitrix24") e o anexo do Bitrix ([SRV-064], [SRV-065]) já leram. Sobraram 26 achados: regras de fornecedores (preço, estoque, pedido), valores propostos para Compras, sobras do Bitrix de dez/2025 e duas contradições internas do manual.

## 1. Tabela-resumo

| Métrica | Valor |
|---|---|
| Arquivos na fatia | 180 (145 únicos por md5) |
| Lidos inteiros | 106 |
| Lidos por estrutura (abas, cabeçalhos, contagens, busca) | 32 (planilhas e JSON grandes: 040, 050, 059, 065, 071, 083, 088, 089, 099, 108, 114, 155 e outros) |
| Comparados por `diff` com uma versão lida inteira | 5 (100 com 085; 121, 122, 124 e 125 com 123) |
| Duplicatas (md5 idêntico) | 35: 035, 043, 045, 046, 051, 053, 056, 058, 061, 067, 076, 077, 080, 081, 086, 087, 090, 091, 092, 095, 096, 097, 098, 101, 102, 103, 104, 106, 111, 113, 115, 116, 117, 118, 178 |
| Excluídos | 2, por serem só credencial: 007 (`Spot.txt`) e 153 (`OAUTH_TOKENS_BACKUP.json`), não abertos. Nenhum documento pessoal ou jurídico na fatia |
| Achados | 26 (C9-A-01 a C9-A-26) |

Por grupo: G1 001–011 (processos e Stricker); G2 012–033 (Fast, My Place, planilhas de processos, Compras); G3 034–059 parte e 126–127 (RH, WMS, Estoque V5); G4 055–104 parte e 178 (APIs de fornecedores e catálogo); G5 163–180 menos 178 (automação de produtos); G6 068–107 parte (orçamento, artes, calendário, estrutura); G7 036, 049, 057, 062, 064, 066, 108–118 (campos e SPAs do Bitrix); G8 119–125 e 128–137 (plano 12 do n8n, Lalamove); G9 138–162 (fila de Artes, testes da API do Bitrix).

## 2. Achados em uma linha

| Id | Tipo | Assunto |
|---|---|---|
| C9-A-01 | COMPLEMENTO | SPOT: "Price" é preço de tabela; o preço da Promo é o "YourPrice" (o Gifts usa o Price1 como custo) |
| C9-A-02 | NOVO + COMPLEMENTO | Estoque do fornecedor não firme: catálogo "Stockout" da SPOT sem reposição, próximas entradas, selo de confiança e "ponta de estoque" da XBZ |
| C9-A-03 | NOVO (decisão do dono) | Preço promocional ou de liquidação do fornecedor é temporário; o manual não diz como orçar com ele |
| C9-A-04 | COMPLEMENTO | Só Marcas: preço calculado para uma quantidade de referência (25–500); desconto por tiragem sem regra |
| C9-A-05 | CONTRADIÇÃO | Só Marcas informa IPI por produto (0–20%); o padrão "IPI 0%" deixa o custo abaixo do real |
| C9-A-06 | COMPLEMENTO | Asia Import: matriz em Joinville; estoque em SP separado, não segue a unidade que fatura |
| C9-A-07 | COMPLEMENTO + DIV. HISTÓRICA | XBZ: um produto por pedido, recusa sem estoque, cadastro de transportadora; pedido em dobro em 01/12/2025 |
| C9-A-08 | COMPLEMENTO (pista) | API da XBZ bloqueia chamadas de servidor em nuvem: causa possível da cópia parada desde 04/12 |
| C9-A-09 | NOVO (lacuna) | Variações do produto além da cor: tamanho, gênero e pauta |
| C9-A-10 | COMPLEMENTO + DIV. HISTÓRICA | Valores propostos (dez/2025) para a alçada da solicitação de compra |
| C9-A-11 | COMPLEMENTO | Tolerâncias propostas da conferência pedido × recebimento × nota |
| C9-A-12 | COMPLEMENTO | Pesos propostos para a nota do fornecedor |
| C9-A-13 | COMPLEMENTO | A SPA 2194 "Inventário \| Estoque" é a sobra do desenho V5; campos nunca criados |
| C9-A-14 | DIV. HISTÓRICA | Desenho V5 de estoque usa endereço e zonas genéricos que não seguem o layout real nem a DEC-10 |
| C9-A-15 | COMPLEMENTO | Match: perfil "caçado" entra sem consentimento; faltam estados de LGPD do candidato |
| C9-A-16 | COMPLEMENTO (pergunta ao dono) | Convenia: limites da API se houver histórico de RH a migrar ao DP V3 |
| C9-A-17 | COMPLEMENTO | Calendário do Bitrix com feriados americanos; nada a herdar |
| C9-A-18 | COMPLEMENTO (lacuna) | Reserva de sala de reunião não existe em sistema nenhum |
| C9-A-19 | DIV. HISTÓRICA | POP de nov/2025 dava ao vendedor autonomia total de preço; vale a alçada de desconto |
| C9-A-20 | COMPLEMENTO | Nomes e data das SPAs apagadas em 01–02/12/2025 e das SPAs sem nome |
| C9-A-21 | CONTRADIÇÃO | O [SRV-065] é de 29/11/2025, não de mar/2026 |
| C9-A-22 | CONTRADIÇÃO | Robô Lalamove → Expedição: a etapa citada no manual não existe; quem cria é «Pedido Coletado» |
| C9-A-23 | DIV. HISTÓRICA | Plano 12 manda editar o n8n; a DD-90 proíbe; a 8B.10.6 item 6 ainda manda |
| C9-A-24 | COMPLEMENTO | Gatilhos do banco "BrasilMarcas" que chamam o n8n saem só com o congelamento dos schemas |
| C9-A-25 | COMPLEMENTO | Os 5 defeitos da fila de Artes no Bitrix viram critérios de aceite da fila do Design |
| C9-A-26 | DIV. HISTÓRICA | Dez/2025: agentes de IA gravaram dados de teste no Bitrix de produção |

Mapa dos ids dos leitores para os ids finais: G1-01→01; G1-02 e G5-03→02; G4-06→03; G4-03 e G5-01→04; G4-02→05; G4-04 e G5-04→06; G4-01, G4-05 e G5-05→07; G2-04→08; G5-02→09; G2-01..03→10..12; G3-01..04→13..16; G6-01..03→17..19; G7-01..02→20..21; G8-01..03→22..24; G9-01..02→25..26.

**Recomendação de segurança (sem valor copiado):** trocar as credenciais achadas nestes zips — chave da SPOT, token da XBZ, usuário e senha da Só Marcas, chaves e senha do portal da Asia Import, webhook de entrada do Bitrix (usuário 1) e o aplicativo OAuth local (client secret e tokens). Caminhos no §5.


## 3. Lista arquivo a arquivo

### G1

Resumo: 11 arquivos. Os 5 cadernos de processo de 2024 (002–006) têm **o mesmo tamanho em bytes** dos nº 358, 359, 257, 260 e 261 lidos pela COB-C1 (`fontes/COB-C1.md:885-889,986-987`): são as mesmas versões. Li os cinco inteiros e conferi item a item contra COB-C1 (C1-A-01..23), COB-C6 (C6-C-07, C6-C-09..11), V5-ACERVO, o dossiê `sistemas/Visao_V2.md` §11 (resumo completo desses cadernos e do BPMN de 2023) e `anexos/FICHAS-POR-TECNICA.md` (regras técnicas "[AR]"): não sobrou regra de negócio nova. O plano de mai/2025 (001) e o BPMN de 2023 (011) já estão em C6-C-10 e C8-4/C8-5. O perfil da empresa (010) já está em COB-C2 (C2-08 e vizinhos). Só a documentação da Stricker/SPOT (008–009) trouxe 2 achados.

- 001 (`estrategia_automacao_promo_brindes.pdf`) → inteiro → nada novo (C6-C-10: ERPNext/Frappe/Mautic/MindsDB/Typesense, 300 pedidos/mês, 1.500 produtos, metas −50%/−70%; DIVERGÊNCIA HISTÓRICA já registrada).
- 002 (`processo_criacao_artes.pdf`, v2.0 27/09/2024; mesmos 2.042.079 bytes do nº 358 da COB-C1) → inteiro → nada novo (C6-C-07, C1-A-16; manual P08 `MANUAL:715` e `:3464`; Trello e pasta `SERVIDOR-ULTRA` em `sistemas/Promo_Design_V2.md:351` e `Visao_V2.md:532`).
- 003 (`processos_artes.pdf`, v2.0 20/09/2024; mesmos 32.295.371 bytes do nº 359) → inteiro → nada novo (C1-A-19/20, V5-27; P20 `MANUAL:757`, `:3486`; laser claro/escuro, DTF folha 1 cm e 1 cm entre logos, filmes A e B em `anexos/FICHAS-POR-TECNICA.md:1112-1114,1279`; grupos "Fila de Fechamento" e "grupo de Compras do vendedor" em `Visao_V2.md:536`).
- 004 (`processos_compras.pdf`, v1.1 29/02/2024; mesmos 1.275.657 bytes do nº 257) → inteiro → nada novo (C1-A-01..04, C1-A-23, C6-C-11; matriz de gravadoras `MANUAL:3525`; `Visao_V2.md:548-563`).
- 005 (`processos_financeiro.pdf`, 14/03/2024; mesmos 749.479 bytes do nº 260) → inteiro → nada novo (C1-A-08..10, C6-C-09, V5-15; Rodonaves 15 em 15 dias `MANUAL:867`; `Visao_V2.md:610-624`).
- 006 (`processos_logistica.pdf`, v1.0 06/03/2024; mesmos 929.453 bytes do nº 261) → inteiro → nada novo (C1-A-05..07; 70 corridas/DEC-11 `MANUAL:10745`; carta de autorização `MANUAL:890`; presentes `MANUAL:4670`; `Visao_V2.md:592-606`).
- 007 (`Spot.txt`, 46 bytes) → excluído: credencial (2 linhas, uma com rótulo de acesso); valor não aberto → ver "Segredos".
- 008 (`TechnicalDocumentation.pdf` — webservice da **Stricker Europa**, `ws.stricker-europe.com`) → inteiro → nada novo isolado; serve de apoio ao C9-A-01 (mesmos campos Price/YourPrice, ServiceOrder, aprovação de maquete — já em `MANUAL:3491`).
- 009 (`Manual Webservices BR v1.0.pdf` — webservice da **Stricker Brasil/SPOT**, 2022) → inteiro → **C9-A-01, C9-A-02** (limites 96/22 por dia, reclamação e prazos já em COB-C3 C3-C01..C03; reserva de 15 dias aguardando arte já em `MANUAL:3491`).
- 010 (`A Promo Brindes.docx`, perfil da empresa) → inteiro → nada novo (COB-C2 `fontes/COB-C2.md:223-236`: "jeito Disney", cartão com QR Code, frete grátis como divergência histórica `MANUAL:831`; Brasil Marcas, B2B só PJ, BlaBlaCar, Lalamove e departamentos já na Parte 1/4).
- 011 (`Portal_Promo_Doc_BPMN.pdf`, 25/10/2023) → inteiro → nada novo (C6-C-10; C8-4/C8-5 "faturamento especial", evento abaixo da data mínima; contagem PV/PC, prateleira A-1, 50 canetas por embalagem, QR na caixa, CNPJ escolhe a conta do Bling; `Visao_V2.md:572-606`).

Contagem: 10 lidos inteiros (001–006, 008–011), 0 por estrutura, 0 duplicatas md5 (002–006 são a mesma versão dos arquivos do servidor lidos pela COB-C1, conferido por tamanho em bytes), 1 excluído (007).

### G2

| NNN | Caminho no zip | Como foi lido | Achado? |
|---|---|---|---|
| 012 | fast-grava-es-melhorias.zip · docs/ACCESSIBILITY.md | inteiro | nada novo (técnico: WCAG/ARIA) |
| 013 | fast-grava-es-melhorias.zip · docs/ARCHITECTURE.md | inteiro | nada novo (Fast = MES já no dossiê `sistemas/Fast_Gravacoes_V2.md:16`; `fast-grava-es` já citado como versão anterior arquivada, `:19`) |
| 014 | fast-grava-es-melhorias.zip · docs/AUTHORIZATION.md | inteiro | nada novo (papéis admin/supervisor/operator/viewer do antecessor arquivado; o V2 tem coordenador/gerente/operador/admin, dossiê §5 `:311`) |
| 015 | fast-grava-es-melhorias.zip · docs/FILE_UPLOADS.md | inteiro | nada novo (técnico) |
| 016 | fast-grava-es-melhorias.zip · docs/OFFLINE_SUPPORT.md | inteiro | nada novo (PWA já no dossiê, `/install` `:75`) |
| 017 | fast-grava-es-melhorias.zip · docs/REALTIME.md | inteiro | nada novo (técnico) |
| 018 | fast-grava-es-melhorias.zip · CONTRIBUTING.md | inteiro | nada novo (técnico) |
| 019 | my-place-48-melhorias.zip · my-place/CONTRIBUTING.md | por estrutura (grep de regras) | nada novo (técnico) |
| 020 | my-place-48-melhorias.zip · my-place/docs/API.md | por estrutura (empréstimo, Bitrix, limites) | nada novo (geração antiga do My Place, 12/2025; o dossiê já diz que o documento antigo descreve "uma geração anterior", `sistemas/People_Hub_V2.md` §3.5; absorção no DP V3 = DD-16) |
| 021 | my-place-48-melhorias.zip · my-place/docs/ARCHITECTURE.md | inteiro | nada novo (mesma geração anterior; papéis colaborador/gestor/rh/admin/diretor e 13 edges antigas; C7-B já marcou MY PLACE como coberto, `fontes/C7-B.md:41`) |
| 022 | my-place-48-melhorias.zip · my-place/CHANGELOG.md | inteiro | nada novo (histórico 16–21/12/2025, já resumido no dossiê "12/2025 my-place criado", `People_Hub_V2.md:195`) |
| 023 | my-place-48-melhorias.zip · my-place/RELATORIO_48_MELHORIAS_FINAL.md | inteiro | nada novo (técnico) |
| 024 | Processos - Promo Brindes · Integrações - Existentes - Bitrix24.xlsx | inteiro (.conv.txt) | nada novo (Lalamove, Bling, CNPJá, Fale Fácil, Wavoip, WhatsCRM/Whatcrm, bancos, fornecedores e ponto já no manual e em `fontes/BX-B3.md`) |
| 025 | Processos - Promo Brindes · Fundamentos - Objetivo - Automação - Bitrix24.xlsx | inteiro (.conv.txt) | nada novo (objetivos genéricos; Power BI já em `capitulos/B-MATRIZ-DE-INTEGRACOES.md:312`) |
| 026 | Processos - Promo Brindes · Cargos e Funções - Promo Brindes.xlsx | inteiro (.conv.txt) | nada novo (é o CF26, 32 cargos, já em `anexos/ORGANOGRAMA.md:13,70`) |
| 027 | Processos - Promo Brindes · Departamentos - Bitrix24.xlsx | inteiro (.conv.txt) | nada novo (só glossário de 5 termos; já citado em `anexos/ORGANOGRAMA.md:310`) |
| 028 | Processos - Promo Brindes · Departamentos - Promo Brindes.xlsx | inteiro (.conv.txt) | nada novo (23 grupos + Contabilidade "Futuro – Lucro Real", idêntico a `anexos/ORGANOGRAMA.md:35-61`) |
| 029 | rag_knowledge_base_compras.zip · rag_knowledge_base/RAG_KNOWLEDGE_BASE_DOCS.md | por estrutura (técnico: Qdrant/chunking) | nada novo |
| 030 | files (2).zip · REDESENHO_FLUXO_COMPRAS_V2_BEST_PRACTICES.md | inteiro (1.519 linhas) | C9-A-10, C9-A-11, C9-A-12 |
| 031 | files (2).zip · FLUXO_P2P_COMPRAS_VISUAL.html | inteiro (texto extraído) | nada novo (versão visual do 030) |
| 032 | files (2).zip · ECOSSISTEMA_COMPRAS_PROMO_BRINDES.xlsx | inteiro (.conv.txt, 10 abas) | nada novo (SPAs/pipelines/campos do Bitrix já nos anexos e em `BX-B1-anexo-campos.md`) |
| 033 | files (2).zip · ECOSSISTEMA_COMPRAS_PROMO_BRINDES_COMPLETO.md | inteiro (955 linhas; campos lidos por estrutura) | C9-A-08 |

Observação geral: 030, 031 e 033 são propostas de um agente de IA ("Pink e Cerébro – Agente de Processos", 05–06/12/2025, `030.md:1517`). Não são decisões do dono. Onde batem com regra de 25–26/11/2026 ou DD do manual, vale o manual.

### G3

Zip de origem (salvo indicação): "DRIVE - AUTOMAÇÕES - BITRIX24" (`fe26956d…__DRIVE - AUTOMAÇÕES - BITRIX24-20251208T113325Z-3-001.zip`). Duplicatas conferidas por md5 nesta sessão (034=035, 038=045, 040=043=046, 044=053, 050=051, 054=056).

- 034 (`DRIVE - AUTOMAÇÕES - BITRIX24/Documentacao_API_Convenia(2).docx`) → inteiro → C9-A-16 (complemento fraco, marcado NÃO VERIFICADO)
- 035 (`…/Documentacao_API_Convenia(2).docx`, cópia) → duplicata de 034 (md5 igual) → —
- 037 (`…/Backup_Completo_InHire_ATS(1).docx`) → inteiro → C9-A-15 (benchmark de ATS; sem nome de pessoa ou candidato)
- 038 (`…/Quickin_Backup_Completo_Conversa(1).docx`) → inteiro → C9-A-15
- 045 (`…/Quickin_Backup_Completo_Conversa(1).docx`, cópia) → duplicata de 038 (md5 igual) → —
- 039 (`…/Analise_Sistema_Base_WMS.docx`) → inteiro → nada novo (benchmark do Base.com/BaseLinker; o Estoki V2 já cobre endereçamento, inventário cíclico, picking e alertas de estoque mínimo — `sistemas/Estoki_V2.md:113-143`)
- 040 (`…/LEVANTAMENTO_COMPRAS_ANTIGAS.xlsx`) → por estrutura (abas RESUMO, CAMPOS, CAMPOS_CUSTOM, ENUMERACOES, CATEGORIAS, ESTAGIOS e uma por SPA) → nada novo (as 10 SPAs da "solução antiga" de Compras — 1186, 1370, 1436, 1440, 1444, 1694, 1806, 1942, 1998, 2074 — já estão no BX-B1, no anexo Bitrix e no manual; ficha de boné fabricado e as 3 aprovações já cobertas em SU-25/`MANUAL…:658,761`). Sem dado pessoal copiado.
- 043 (`…/LEVANTAMENTO_COMPRAS_ANTIGAS.xlsx`, cópia) → duplicata de 040 → —
- 046 (`…/LEVANTAMENTO_COMPRAS_ANTIGAS.xlsx`, cópia) → duplicata de 040 → —
- 041 (`…/Analise-Sistema-Qulture-Rocks.docx`) → inteiro → nada novo (benchmark; Qulture já citado em `sistemas/People_Hub_V2.md:195` e `sistemas/Departamento_Pessoal_V3.md:638`)
- 047 (`…/Analise_Exaustiva_5_Sistemas_Financeiros(1).docx`) → inteiro → nada novo (benchmark Kamino/VHSYS/Simetrik/Conciliadora/Nibo; régua de cobrança, OFX, Open Finance e alçada já estão no Promo Finance — `sistemas/Promo_Finance_V2.md:89,159-167,359`)
- 048 (`…/Analise_Humand_RH_TH(1).docx`) → inteiro → nada novo (benchmark; Humand já citado em `sistemas/People_Hub_V2.md:195` e `sistemas/Task_Gifts_V2.md:535`)
- 042 (`…/INDICE_ARTEFATOS_PROMO_BRINDES.docx`) → inteiro → nada novo (só títulos de artefatos de dez/2025; os conteúdos não estão no zip; Transfeera/Inter/Sicoob/Asaas, ARIA, Heflo e Gotenberg já estão no manual)
- 044 (`…/INSTALACAO_MANUAL_BITRIX24.xlsx`) → inteiro (5 abas de SPA + resumo) → C9-A-13, C9-A-14
- 053 (`…/INSTALACAO_MANUAL_BITRIX24.xlsx`, cópia) → duplicata de 044 → —
- 050 (`…/SISTEMA_ESTOQUE_TRIAGEM_V5_INSTALACAO_MANUAL(1).xlsx`) → por estrutura (RESUMO, PIPELINES, 5 SPAs, AUTOMAÇÕES, CHECKLIST; mesmo conteúdo de 059 em forma resumida) → C9-A-13, C9-A-14
- 051 (`…/SISTEMA_ESTOQUE_TRIAGEM_V5_INSTALACAO_MANUAL(1).xlsx`, cópia) → duplicata de 050 → —
- 052 (`…/SISTEMA_ESTOQUE_V5_ETAPAS_PIPELINES.xlsx`) → inteiro → C9-A-13
- 054 (`…/SISTEMA_ESTOQUE_TRIAGEM_V5_DOCUMENTACAO_COMPLETA.docx`) → inteiro → C9-A-13, C9-A-14
- 056 (`…/SISTEMA_ESTOQUE_TRIAGEM_V5_DOCUMENTACAO_COMPLETA.docx`, cópia) → duplicata de 054 → —
- 059 (`…/SISTEMA_ESTOQUE_TRIAGEM_V5_COMPLETO.xlsx`) → por estrutura (RESUMO, ETAPAS, CAMPOS, 5 SPAs, AUTOMAÇÕES, CHECKLIST) → C9-A-13, C9-A-14
- 126 (zip `ESTOQUE_TRIAGEM_V5.zip` → `estoque_triagem_v5/ARQUITETURA.md`) → inteiro → C9-A-13
- 127 (zip `ESTOQUE_TRIAGEM_V5.zip` → `estoque_triagem_v5/campos_especificacao/ENUMERACOES.md`) → inteiro → C9-A-14

Total: 23 arquivos listados no pedido (16 únicos + 7 duplicatas; o pedido dizia 25/18, mas a lista tem 23 números) — 13 lidos inteiros (034, 037, 038, 039, 041, 042, 044, 047, 048, 052, 054, 126, 127), 3 por estrutura (040, 050, 059), 7 duplicatas (035, 043, 045, 046, 051, 053, 056), 0 excluídos.

### G4

Resumo: 31 arquivos (13 únicos + 18 duplicatas, conferidas por `cmp` do `.conv.txt`). Quase todos já foram lidos pela COB-C3 nas versões do servidor (`fontes/COB-C3.md:932-1033`: Stricker, Só Marcas, Asia Import e "Produtos - Bitrix24"; guia oficial XBZ em C3-C05..C07). Comparei cada arquivo com COB-C3 (C3-C03..C12, C3-E-05/09/10/11), COB-C5 (C5-CT-10/11, C5-ME-02), as partes G1–G7 desta rodada, o manual (P07, P21, P22, P25, regras de cadastro, Parte 7 §2) e os anexos. Sobrou pouco, mas há 6 achados verificados.

- 055 (`DRIVE - AUTOMAÇÕES - BITRIX24/XBZ_API_CATALOGO_CAMPOS_COMPLETO.xlsx`, campos da API XBZ, 01/12/2025) → inteiro → **C9-A-07**, **C9-A-03** (campo "ponta de estoque").
- 058 (`…/Cópia de XBZ_API_CATALOGO_CAMPOS_COMPLETO.xlsx`) → duplicata de 055.
- 178 (`AUTOMAÇÃO - PRODUTOS - BITRIX24 _ <nome>/API - XBZ/DOC - ATUAL - CLAUDE - XBZ/XBZ_API_CATALOGO_CAMPOS_COMPLETO (1).xlsx`; nome de pessoa na pasta omitido) → duplicata de 055.
- 060 (`…/XBZ_API_DOCUMENTACAO_TECNICA(1).docx`, 01/12/2025) → inteiro → **C9-A-07** (status, cancelamento e formas de entrega já em C3-C05/C3-C12). Contém segredo.
- 061 (`…/XBZ_API_DOCUMENTACAO_TECNICA.docx`) → duplicata de 060.
- 063 (`…/Cópia de XBZ_API_MAPEAMENTO_FINAL.xlsx`) → inteiro (abas de transportadoras/gravadoras por estrutura) → **C9-A-07**, **C9-A-07**. Contém segredo.
- 067 (`…/XBZ_API_MAPEAMENTO_FINAL.xlsx`) → duplicata de 063.
- 078 (`…/XBZ_API_MAPEAMENTO(1).xlsx`, 30/11/2025: só o catálogo liberado; plano de 4 fases e fluxos n8n para o Bitrix) → inteiro → nada novo (desenho antigo Bitrix; o pedido saiu pelo n8n 253 e hoje é do Supply — manual 9128, 4201). Contém segredo.
- 081 (`…/XBZ_API_MAPEAMENTO.xlsx`) → duplicata de 078.
- 065 (`…/XBZ_EMPRESAS_TRANSPORTADORAS_GRAVACOES_COMPLETO.xlsx`, 71 KB) → por estrutura (resumo + amostra das abas; lista truncada em 300 linhas por aba) → **C9-A-07**.
- 069 (`…/Cópia de Catalogo_Produtos_Inventario_COMPLETO.xlsx`, catálogo antigo do Bitrix: 15.081 produtos, 591 fornecedores, 86 propriedades, 3 grupos de produção, categorias Revenda/Suprimento-Insumo/Matéria-prima) → inteiro → nada novo (COB-C3 `:368` "só referência de migração"; grupos de produção `MANUAL:654-658`; insumos `MANUAL:901`; 591→237 fornecedores em FA-16).
- 095, 097, 104 (`…/Catalogo_Produtos_Inventario_COMPLETO(1)/(2)/.xlsx`) → duplicatas de 069.
- 071 (`…/Cópia de CATALOGO_SECOES_CATEGORIAS_COMPLETO.xlsx`, 66 KB: 222 seções, 29 raízes, 4 níveis, inclui raízes "BRINDES - SICOOB/SICREDI/CRESOL/UNIMED", "SUPRIMENTOS - INSUMOS", "MATÉRIA - PRIMA") → por estrutura → nada novo (222 categorias e máx. 4 níveis já na DD-94 `capitulos/10-DECISOES-E-GLOSSARIO.md:45`; COB-C3 nº 376–377).
- 073 (`…/Analise_Variacoes_Produtos_COMPLETO.xlsx`, padrões de código de SKU no Bitrix) → inteiro → nada novo (COB-C3 nº 374; técnico).
- 103 (`…/Analise_Variacoes_Produtos_COMPLETO(1).xlsx`) → duplicata de 073.
- 075 (`…/Cópia de Campos_Catalogos_25_27_COMPLETO.xlsx`, campos dos catálogos 25/27 do Bitrix) → inteiro → nada novo (COB-C3 nº 378; técnico).
- 092, 102 (`…/Campos_Catalogos_25_27_COMPLETO.xlsx`, `…(1).xlsx`) → duplicatas de 075.
- 079 (`…/MAPEAMENTO_API_STRICKER(1).xlsx`) → inteiro → nada novo (COB-C3 nº 337; YourPrice/Stockout já em C9-A-01/C9-A-02; "No shipping" em C3-C12). Contém segredo.
- 080 (`…/MAPEAMENTO_API_STRICKER.xlsx`) → duplicata de 079.
- 088 (`…/ANALISE_COMPLETA_API_STRICKER.xlsx`, 109 KB) → por estrutura (resumo, catálogos, técnicas, tabelas) → nada novo (COB-C3 nº 333; tabelas de personalização e prazos em C3-C02/C5-CT-11). Contém segredo.
- 091 (`…/ANALISE_COMPLETA_API_STRICKER(1).xlsx`) → duplicata de 088.
- 082 (`…/API_SO_MARCAS_ESPECIFICACAO_COMPLETA.xlsx`, 30/11/2025) → inteiro → **C9-A-05**, **C9-A-04**. Contém segredo.
- 083 (`…/API_ASIA_IMPORT_DOCUMENTACAO_COMPLETA.xlsx`, 86 KB, 30/11/2025) → por estrutura (todas as abas; amostra de 300 das 1.077 variações contada) → **C9-A-06**, **C9-A-03**. Contém segredo.
- 086 (`…/API_ASIA_IMPORT_DOCUMENTACAO_COMPLETA(1).xlsx`) → duplicata de 083.

Contagem: 31 arquivos — 9 lidos inteiros (055, 060, 063, 069, 073, 075, 078, 079, 082), 4 por estrutura (065, 071, 083, 088), 18 duplicatas, 0 excluídos.

### G5

Observação geral: 170, 179 e 180 são cópias dos mesmos arquivos do servidor já lidos na COB-C3 (itens 250, 265 e 266 → C3-E-09 e C3-E-10). A maior parte das regras deles já está no manual (L4992–L4993). Só registrei o que ficou de fora.

- 163 (`API - ASIA IMPORT/DOC - ORIGINAL - ASIA IMPORT/Manual de Integração com a API da Asia Import.pdf`) → inteiro (163.conv.txt) → nada novo (SP/SC, máx. 100 por página e limite já no manual L399, L8097, L9509).
- 164 (`API - ASIA IMPORT/DOC - ATUAL - CLAUDE - ASIA IMPORT/workflow_n8n_asia_import.json`) → por estrutura (nós e parâmetros) → nada novo. Rascunho de 30/11/2025 (a cada 6 h, alerta de estoque < 50). Não está no inventário do n8n (grep "Sincronização Catálogo" = 0). A regra "estoque baixo = 50 na Asia" já está no manual (L728). Segredo no arquivo.
- 165 (`API - SÓ MARCAS/DOC - ATUAL - CLAUDE - SÓ MARCAS/SO_MARCAS_PONTO_ACESSO_INTEGRACAO.md`) → inteiro → nada novo. Questionário de descoberta em branco, superado por 172/173 (dizia "sem API"; a API existe).
- 166 (`API - ASIA IMPORT/DOC - ATUAL - CLAUDE - ASIA IMPORT/INTEGRACAO_ASIA_IMPORT_PROMO_BRINDES.md`) → inteiro → C9-A-06. Segredo no arquivo.
- 167 (`API - ASIA IMPORT/DOC - ORIGINAL - ASIA IMPORT/ASIA.txt`) → por estrutura (valores mascarados) → nada novo. Só credencial e link de documentação. Segredo no arquivo; segundo 168, essa chave não funcionava.
- 168 (`API - ASIA IMPORT/DOC - ATUAL - CLAUDE - ASIA IMPORT/BACKUP_SESSAO_ASIA_IMPORT_2025-11-30.md`) → inteiro → C9-A-06. Segredos no arquivo (chaves de API, login do portal, webhook do Bitrix).
- 169 (`API - ASIA IMPORT/DOC - ATUAL - CLAUDE - ASIA IMPORT/DOCUMENTACAO_COMPLETA_API_ASIA_IMPORT.md`) → inteiro (comparado com 168: mesmo conteúdo, com contagem por categoria e cor) → C9-A-06 (L488–489). Segredo no arquivo.
- 170 (`DÚVIDAS - <dono>/Automação - Produtos - <analista>.xlsx`) → inteiro (35 textos, aba GERAL; a aba APIS está vazia; conferido no XML) → C9-A-04 e C9-A-09. Já lido na COB-C3 (item 250); as dúvidas de tamanho, gênero e desconto por tiragem não chegaram ao manual.
- 171 (`API - SÓ MARCAS/DOC - ORIGINAL - SÓ MARCAS/Especificação de API atualizada 2024.pdf`) → inteiro → nada novo (preço informativo, atualização 2×/dia e UF já no manual L728, L399).
- 172 (`API - SÓ MARCAS/DOC - ATUAL - CLAUDE - SÓ MARCAS/BACKUP_CONVERSA_API_SO_MARCAS_2025-11-30.md`) → inteiro → C9-A-04. Segredo no arquivo (senha do portal e token).
- 173 (`API - SÓ MARCAS/DOC - ATUAL - CLAUDE - SÓ MARCAS/INTEGRACAO_API_SO_MARCAS_ESPECIFICACAO_TECNICA.md`) → por estrutura (títulos e seções de regra) → C9-A-04 (apoio). Segredo no arquivo.
- 174 (`API - SÓ MARCAS/DOC - ATUAL - CLAUDE - SÓ MARCAS/API_SO_MARCAS_CAMPOS_COMPLETOS_AUTOMACAO.md`) → por estrutura (campos, estatísticas, observações) → C9-A-04. Segredo no arquivo (senha).
- 175 (`API - XBZ/DOC - ORIGINAL - XBZ/XBZ_API__GuiaIntegracao__V001.pdf`) → inteiro → C9-A-07. O resto já está na COB-C3 (C3-C05, C3-C08).
- 176 (`API - SPOT/DOC - ATUAL - CLAUDE - SPOT/stricker-api-ponto-acesso.docx`) → inteiro → nada novo. Descoberta de 30/11/2025 que diz "sem API pública"; superada pelo webservice SPOT já no manual.
- 177 (`API - XBZ/DOC - ATUAL - CLAUDE - XBZ/XBZ_API_MAPEAMENTO_COMPLETO.xlsx`) → inteiro → C9-A-02 e C9-A-07. Segredo no arquivo (token XBZ).
- 178 → não lido: duplicata de 055 (outro grupo).
- 179 (`DOC - PRODUTOS - BITRIX24/Campos - Produtos - <analista>.xlsx`) → inteiro → C9-A-02. Já lido na COB-C3 (item 265 → C3-E-09/10). São campos do catálogo de produtos do Bitrix (catálogo 25), que não estão no anexo de campos do CRM.
- 180 (`DOC - PRODUTOS - BITRIX24/Campos - Variações - Produtos - <analista>.xlsx`) → inteiro → C9-A-09. Já lido na COB-C3 (item 266 → C3-E-09). Preço por cor da Asia e reposição por cor já estão no manual (L4992, L398).

Contagem: 17 arquivos do grupo. Inteiro 13 (163, 165, 166, 168, 169, 170, 171, 172, 175, 176, 177, 179, 180). Por estrutura 4 (164, 167, 173, 174). Duplicata 0 (o 178 é contado no outro grupo). Excluído 0.

### G6

Zip: `DRIVE - AUTOMAÇÕES - BITRIX24` (pasta `DRIVE - AUTOMAÇÕES - BITRIX24/`). Duplicatas conferidas por md5 do arquivo e do `.conv.txt`.

- 068 (`POPs_PROMO_BRINDES_Orcamentos_Artes(1).docx`) → inteiro → C9-A-19; o resto já está em `sistemas/Promo_Design_V2.md` §7.1 (l. 241-260), `fontes/COB-C4.md` C17 e `anexos/BITRIX24-LINHA-DO-TEMPO.md` (IDs de etapa).
- 070 (`CRM_ORCAMENTOS_HEFLO.docx`) → inteiro → reforça C9-A-19 (l. 148, 183); o resto nada novo (já citado em `sistemas/Promo_Champions_V2.1.md:538,569`).
- 072 (`HEFLO_TEMPLATE_PROMO_BRINDES(1).docx`) → inteiro → nada novo (tiragem +2%, desagrupamento, cotação automática/semi, separação anti-fraude 1436/1424, data-limite da Logística: tudo no manual — l. 746-758, 795; `capitulos/08-BITRIX24-DE-PARA.md:55,78`).
- 074 (`Processo_de_Orçamento_e_Criação_de_artes_e_Pedido.pdf`, v1.4) → inteiro → nada novo (coberto por COB-C1 C1-A-11 a C1-A-16, DD-59, DD-84; manual l. 716, 733, 3436, 3455).
- 076 (`CRM_ORCAMENTOS_HEFLO(1).docx`) → duplicata de 070.
- 077 (`HEFLO_TEMPLATE_PROMO_BRINDES.docx`) → duplicata de 072.
- 084 (`BACKUP_CONVERSA_2025-11-30_LEVANTAMENTOS_COMPLETOS.xlsx`) → inteiro → nada novo (departamentos, grupos, SPAs e as 50 estações do Booking já estão no manual l. 8752 e no `anexos/GESTAO-DE-ACESSOS.md`, com dado ao vivo de 06/12/2026, que vence).
- 085 (`SALAS_REUNIAO_BOOKING_COMPLETO.xlsx`) → inteiro → C9-A-18.
- 087 (`Processo_de_Orçamento_e_Criação_de_artes_e_Pedido(1).pdf`) → duplicata de 074.
- 089 (`ESTRUTURA_EMPRESA_COMPLETA.xlsx`) → por estrutura (abas departamentos, cargos, hierarquia; nomes não copiados) → nada novo (organograma e acessos ao vivo de 06/12 já no `anexos/ORGANOGRAMA.md` e `anexos/GESTAO-DE-ACESSOS.md:166-208`).
- 090 (`SALAS_REUNIAO_BOOKING_COMPLETO(1).xlsx`) → duplicata de 085.
- 093 (`CALENDARIO_COMPLETO(1).xlsx`) → inteiro → C9-A-17 (e reforça C9-A-18).
- 094 (`Agendamento_Online_COMPLETO(1).xlsx`) → inteiro → reforça C9-A-17; o resto nada novo (8 reservas de teste já no manual l. 8752).
- 096 (`Agendamento_Online_COMPLETO.xlsx`) → duplicata de 094.
- 098 (`CALENDARIO_COMPLETO.xlsx`) → duplicata de 093.
- 099 (`ESTRUTURA_EMPRESA_COMPLETA_COM_IDs(1).xlsx`) → por estrutura + `diff` com 089 (mesmo conteúdo, só muda o rótulo das colunas) → nada novo.
- 100 (`BOOKING_COMPLETO_CORRIGIDO.xlsx`) → por `diff` com 085 (mesmos 50 recursos e 8 reservas; só reorganizado) → nada novo.
- 101 (`ESTRUTURA_EMPRESA_COMPLETA_COM_IDs.xlsx`) → duplicata de 099.
- 105 (`Cópia de Analise_Completa_CRM_PromoBrindes.xlsx`) → inteiro → nada novo (inventário de 146 SPAs, 51.125 empresas, 9.473 leads de 29/11/2025; manual e `anexos/BITRIX24-LINHA-DO-TEMPO.md` já têm o retrato ao vivo de 06/12/2026).
- 106 (`Analise_Completa_CRM_PromoBrindes.xlsx`) → duplicata de 105.
- 107 (`Lucro Real x Lucro Presumido x Simples Nacional - Simulador Online.pdf`) → inteiro → nada novo (página de simulador de um escritório de contabilidade com valores de exemplo; não traz decisão nem o regime da empresa).

Total: 21 arquivos — 11 lidos inteiros, 2 por estrutura (089, 099), 1 por `diff` (100), 8 duplicatas, 0 excluídos (planilhas 084/089/093/099 têm nomes e e-mails de pessoas: lidos, nada copiado).

### G7

Leitura: as `.conv.txt` vêm truncadas (036/049 param em 4.096 bytes). Por isso extraí cada `.xlsx` inteiro com um leitor próprio (zip + XML, só leitura) e comparei por md5 e `diff`. Comparei com `anexos/BITRIX24-LINHA-DO-TEMPO.md` (§1, §2.2, §2.3, §8, §10), `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md` (§10.1), `fontes/BX-B1-anexo-campos.md`, `validacao/BX-B1/B2/B3 (arquivo de trabalho, não publicado)`, `fontes/bx2/ROBOS/*` e o manual (Parte 8, §4.11, linha 3745).

**Achado de contexto:** 4 planilhas deste zip são **o mesmo arquivo** (md5 igual) que as cópias do servidor que o manual já usa como fonte:
- 108 = `ps/copias/bitrix/064_Pipelines_Etapas_SPAs_Completo.xlsx` [SRV-064];
- 109 = `065_Solucoes_x_SPAs_PromoBrindes.xlsx` [SRV-065];
- 110 = `066_SPAs_PromoBrindes_Completo.xlsx`;
- 112 = `063_Catalogo_Campos_SPAs_Solucoes.xlsx`.

O 057 é a planilha gerada na conversa [LEV147] (02/12/2025), que o manual já cita pelos números (147 SPAs, 18 seções, 442 funis).

- 036 (`DRIVE - AUTOMAÇÕES - BITRIX24/CAMPOS_DEAL_NEGOCIO_ATUALIZADO_2025-12-07.xlsx`) → inteiro (xlsx extraído: 28 campos custom do Negócio por categoria + 13 campos de sistema; colunas "HERDAR? (S/N)" e "SPA DESTINO" vazias) → nada novo. Todos os campos estão em `BX-B1-anexo-campos.md` (ex.: l.36, 45, 65, 157); o mapa de herança por área já existe (B1 `heranca-*`, manual l.69).
- 049 (`…/CAMPOS_DEAL_NEGOCIO_ATUALIZADO_2025-12-07(1).xlsx`) → por diff com 036: conteúdo das abas idêntico (`diff` vazio); só mudam os desenhos internos do xlsx → nada novo.
- 057 (`…/LEVANTAMENTO_SPAs_BITRIX24_PROMOBRINDES.xlsx`) → inteiro (147 SPAs, por seção, estatísticas, IDs) → **C9-A-20**, **C9-A-21**.
- 062 (`…/CAMPOS_DOCUMENTO_BP_DESIGNER(2).xlsx`) → inteiro (resumo de 11 entidades; campos de documento de 1118, 1114, 1690) → nada novo. Os alertas da O.S. ("ATENÇÃO!") estão em KANBANS l.1324/1741; os extras da Lalamove em KANBANS l.1470/1811 e PLANO-REPLICACAO RB-096; o motivo de correção de layout em `sistemas/Promo_Design_V2.md` l.255.
- 114 (`…/CAMPOS_DOCUMENTO_BP_DESIGNER.xlsx`) → por estrutura: resumo geral de 151 entidades, 146 SPAs e 6.756 campos em 01/12/2025, e uma aba por SPA. Conferi por amostra os campos de regra das SPAs apagadas: 1436 percentual de pagamento e PIX validado, 1490 porta-pallet, 1546, 1538 → **C9-A-20** (lista de SPAs de 01/12/2025); campos: nada novo (estão em BX-B1 l.582 e KANBANS l.1405/1434).
- 118 (`…/CAMPOS_DOCUMENTO_BP_DESIGNER(1).xlsx`) → duplicata md5 de 114.
- 064 (`…/LEVANTAMENTO_IDS_STUDIO_AUTOMACAO.xlsx`) → inteiro (59 modelos de BizProc só com ID e tipo estimado, 146 SPAs, 453 funis, 3.393 etapas, 6 instâncias rodando em 01/12/2025, catálogo genérico de atividades) → nada novo: nenhuma regra, e a contagem de modelos não muda decisão.
- 066 (`…/BITRIX24_STUDIO_FERRAMENTAS.xlsx`) → inteiro. Catálogo genérico de ferramentas do Bitrix (110 ações de BizProc, 42 regras, 23 gatilhos, funções, métodos de API). Os "exemplos Promo Brindes" são ilustrativos, não decisões → nada novo.
- 108 (`…/Pipelines_Etapas_SPAs_Completo.xlsx`) → por estrutura (146 SPAs, 453 funis, 3.246 etapas, resumo por solução). Mesmo arquivo que [SRV-064] (md5 igual) → nada novo. Serve de prova para **C9-A-21**: criado em 29/11/2025.
- 115 (`…/Pipelines_Etapas_SPAs_Completo(1).xlsx`) → duplicata md5 de 108.
- 117 (`…/Cópia de Pipelines_Etapas_SPAs_Completo.xlsx`) → duplicata md5 de 108.
- 109 (`…/Solucoes_x_SPAs_PromoBrindes.xlsx`) → inteiro. Mesmo arquivo que [SRV-065] (md5 igual) → **C9-A-21** (a data do [SRV-065] no manual está errada).
- 111 (`…/Cópia de Solucoes_x_SPAs_PromoBrindes.xlsx`) → duplicata md5 de 109.
- 110 (`…/Cópia de SPAs_PromoBrindes_Completo.xlsx`) → inteiro. Mesmo arquivo que a cópia do servidor `066_SPAs_PromoBrindes_Completo.xlsx` → nada novo.
- 113 (`…/SPAs_PromoBrindes_Completo.xlsx`) → duplicata md5 de 110.
- 112 (`…/Catalogo_Campos_SPAs_Solucoes.xlsx`) → por estrutura (6.145 campos, 1.125 custom, com valores das listas). Mesmo arquivo que a cópia do servidor `063_Catalogo_…` → nada novo. Conferi por amostra "PAGAMENTO - PEDIDO - PERCENTUAL %", que está em BX-B1 l.582.
- 116 (`…/Cópia de Catalogo_Campos_SPAs_Solucoes.xlsx`) → duplicata md5 de 112.

Total: 17 arquivos listados no pedido (11 únicos por md5 + 6 duplicatas md5). O pedido fala em "20 (12 + 8)". Os números passados ao grupo somam 17, e não achei outros.

### G8

Grupo: `planos-por-repositorio` (5 zips: plano 12 do n8n e validação da simulação v3) e `files (2).zip` (automação Lalamove → Expedição de nov/2025 e base de conhecimento do Bitrix). 17 arquivos.

Cobertura anterior conferida antes de ler: o plano 12 já foi lido na versão estendida `claude-planos-execucao-E12.md` pela COB-C5 (H3, "27 blocos de item lidos (N8-01..26, AU-12)", `fontes/COB-C5.md:2520`), e a Parte 8-B (manual, linhas 8856–9972) já traz o inventário nó a nó dos 305 fluxos, o dual-run de 5 dias úteis (8B.4 item 5), as variáveis de regra (8B.4 item 6, DD-57), o `PIX - Validacao` sem filtro, os fluxos em erro, a versão publicada × rascunho (`fontes/n8n/N8N-N3.md:239`, `N8N-N4.md:9`), a gamificação no Champions (D24), o VALE no Fator X/Finance (D26/D27, DD-102), a Lia (FX-03/FI-50, identidade em `COB-C5.md:1012`) e o "[1] Financeiro - recebe ordem" com R$ 5.300,50 parados (`anexos/BITRIX24-LINHA-DO-TEMPO.md:399`). Por isso, do plano 12, só sobra o que está abaixo.

- 119 (`validacao/sim_v3_result.json`) → inteiro (25 chaves de lacuna; exemplos de cenário lidos por amostra) → nada novo: as 25 lacunas da simulação v3 de 26/11 já estão resolvidas ou registradas (número banido, aquecimento e chip no CNPJ: manual :701, :4559, :10713; comissão em cancelamento parcial: P44 :869; modo fiscal só o Financeiro muda: :3686; desligamento: :4612; acesso único de leitura ao Bitrix: :8812; manuseio no Fast: plano-D32; identidade da Lia/vale: COB-C5 :1012; backup frágil: FA-34). Os contadores ("count") são da simulação, não fato de negócio.
- 120 (`validacao/sim_v3_result_v4.json`) → inteiro (2 bytes, `{}`) → nada novo.
- 121 (`12-n8n.md`, zip 4fc8f17e) → comparado por `diff` com 123 → nada novo. Diferença: não tem o item N8-25 (exportar execuções para o Promo Ledger) nem a seção 3 (simulação v4.1); a seção 2 aparece datada 27/11 (na 123, 26/11).
- 122 (`12-n8n.md`, zip 5b2f7bdc) → `diff` com 123 → nada novo. Diferença: sem N8-25 e sem as seções 2 e 3 (tem a seção 1, decisões de 26/11).
- 123 (`12-n8n.md`, zip 65ed7c08) → inteiro (380 linhas; a versão mais completa) → C9-A-23, C9-A-24.
- 124 (`out/12-n8n.md`, zip 2afd7b4f) → `diff` com 123 → nada novo. Diferença: sem N8-25 e sem as seções 1, 2 e 3 (tem a regra de transição A2).
- 125 (`12-n8n.md`, zip a1a576cd) → `diff` com 123 → nada novo. Versão mais antiga: sem N8-25, sem a regra A2 (dual-run) e sem as seções 1–3.
  Ordem das versões, da mais antiga à mais nova: 125 → 124 (+A2) → 122 (+§1 decisões 26/11) → 121 (+§2 revisão v4) → 123 (+N8-25, +§3 simulação v4.1).
- 128 (`ANALISE-FALHA-BPT-2ETAPAS.md`) → inteiro → apoio ao C9-A-22 (o modelo BizProc `.bpt` Lalamove → Expedição de nov/2025 era recusado pelo Bitrix ao importar: "Incorrect workflow template").
- 129 (`BITRIX24-QUICK-REFERENCE.md`) → inteiro → nada novo (referência genérica da API do Bitrix).
- 130 (`BITRIX24-KNOWLEDGE-BASE-PART2-REST-API.md`) → por estrutura (títulos + busca por termos da Promo) → nada novo (documentação genérica da API; exemplo com `entityTypeId 1690`).
- 131 (`BITRIX24-KNOWLEDGE-BASE-PART1-ECOSYSTEM.md`) → por estrutura → nada novo (SDKs e bibliotecas do Bitrix).
- 132 (`n8n-lalamove-expedicao-WEBHOOK-TRIGGER.json`) → por estrutura (nós e parâmetros, segredo mascarado) → C9-A-22.
- 133 (`script-python-oauth-completo.md`) → por estrutura + trechos (mapeamento e conclusão) → apoio ao C9-A-22 (conclusão do autor: a API REST não cria BizProc; usar o editor visual ou n8n).
- 134 (`guia-oauth-criar-automacao-api.md`) → inteiro → apoio ao C9-A-22; nada novo de negócio.
- 135 (`guia-instalacao-automacao-completo.md`) → inteiro → apoio ao C9-A-22 (o desenho previa criar um item novo na Expedição a cada criação, edição ou mudança de etapa do card Lalamove).
- 136 (`n8n-workflow-lalamove-expedicao-v2-completa.json`) → por estrutura (15 campos mapeados, 9 "a criar") → C9-A-22.
- 137 (`n8n-workflow-lalamove-expedicao-v1.json`) → por estrutura (6 campos) → C9-A-22.

Totais: inteiro 7 (119, 120, 123, 128, 129, 134, 135) · por estrutura 6 (130, 131, 132, 133, 136, 137) · comparados por `diff` com a 123 (variantes) 4 (121, 122, 124, 125) · duplicata md5 0 · excluído 0 = 17.

### G9

Leitura só de leitura em 08/12/2026. Todos os 25 arquivos são de 06–07/12/2025 e saíram de sessões de agentes de IA testando a API do Bitrix24 da Promo. Quase tudo é técnica de API de terceiro; só a fila de Artes (138–140) traz processo.

- 138 (CORRECAO_BUGS_ARTES_DIAGNOSTICO_COMPLETO.docx) → inteiro (`138.conv.txt`) → C9-A-25, C9-A-26
- 139 (BUGS_ARTES_REFERENCIA.xlsx) → inteiro (`139.conv.txt`, 6 abas) → C9-A-25
- 140 (BUGS_ARTES_DIAGNOSTICO_SOLUCOES.md) → inteiro → C9-A-25
- 141 (GUIA_CRIAR_TEMPLATES_API_DEFINITIVO.md) → inteiro → nada novo (formato .bpt da API; os modelos de teste 2432–2438 não estão mais entre os 170 BizProc do BX-B2)
- 142 (ferramenta_bpt_upload.html) → inteiro (texto visível + 1 script) → nada novo; contém segredo (ver abaixo)
- 143 (INSTRUCOES_EXPORTAR_BPT.txt) → inteiro → nada novo
- 144 (GUIA_EXPORTAR_BPT.html) → inteiro (texto visível) → nada novo
- 145 (GUIA_EXPORTAR_BPT_BITRIX24.md) → inteiro → nada novo; contém segredo
- 146 (RELATORIO_CAPACIDADES_AUTOMACAO.md) → inteiro → C9-A-26 (robôs, atividades e gatilhos de aplicativo de teste)
- 147 (COMPACTACAO_CORRECAO_100_TODAS_CATEGORIAS.md) → inteiro → nada novo (parâmetros de API; bots já na §5.8 do anexo Bitrix)
- 148 (COMPACTACAO_CORRECAO_100_CRM_DRIVE_TAREFAS_2025-12-06.md) → por estrutura (títulos e contagens) → nada novo (variante de 147/149)
- 149 (COMPACTACAO_CORRECAO_100_BITRIX24_2025-12-06.md) → por estrutura → nada novo (variante de 148)
- 150 (COMPACTACAO_HELPDESK_BITRIX24_2025-12-06.md) → por estrutura + trechos → nada novo ("Help Desk" é a central de ajuda do Bitrix, não um helpdesk de TI da Promo); contém segredo
- 151 (ANALISE_EXAUSTIVA_HELPDESK_BITRIX24.md) → por estrutura + trechos (SPAs, canal aberto, recomendações) → nada novo (SPAs 1114/1118/1136/1140/1186 e "Canal Aberto" já no manual)
- 152 (COMPACTACAO_VERIFICACAO_API_BITRIX24_2025-12-06.md) → por estrutura + trechos → C9-A-26 (tarefa de aprovação real encerrada pela API); contém segredo
- 153 (OAUTH_TOKENS_BACKUP.json) → excluído: segredo, conteúdo não aberto
- 154 (ANALISE_EXAUSTIVA_API_BITRIX24_FINAL.docx) → inteiro (`154.conv.txt`) → nada novo (contagens de dez/2025; "50 SPAs" é a página padrão da API — o manual já tem 147 SPAs em 02/12/2025)
- 155 (relatorio_final_consolidado.json, 3,2 MB) → por estrutura (`keys`, tamanhos por módulo, amostras de 9 módulos só com nomes de métodos) → nada novo; os blocos grandes (CRM Status, Empresas, Deals, Contatos, Usuários) são respostas cruas da API com dados de clientes e usuários e não foram abertos
- 156 (COMPACTACAO_SIMULACAO_API_BITRIX24_2025-12-06.md) → inteiro → C9-A-26; contém segredos
- 157 (relatorio_simulacao_final.json) → inteiro (19 categorias) → C9-A-26
- 158 (RELATORIO_SIMULACAO_BITRIX24_CLAUDE.docx) → inteiro (`158.conv.txt`) → C9-A-26
- 159 (SIMULACAO_EXAUSTIVA_BITRIX24.xlsx) → inteiro (`159.conv.txt`, 4 abas) → C9-A-26; aba "Credenciais" com segredos
- 160 (workflow_gerado_demo.json) → inteiro → nada novo (exemplo gerado por IA: "orçamento > R$ 10.000 pede aprovação do diretor em 24 h"; não é regra do dono e não aparece no manual)
- 161 (ANALISE_COMPLETA_BIZPROC_API.docx) → inteiro (`161.conv.txt`) → nada novo ("mega workflow" de orçamento com 7 SPAs é proposta de IA, não processo; os 2 itens de Artes 494 entram em C9-A-26)
- 162 (ANALISE_API_BIZPROC_BITRIX24_COMPLETA.md) → inteiro → nada novo (as 7 aprovações pendentes são as "Confirmar o Recebimento" do robô 1534, já no anexo Bitrix §5.11)

Totais: 25 arquivos — 18 inteiros, 6 por estrutura (148, 149, 150, 151, 152, 155), 0 duplicatas, 1 excluído (153).

## 4. Achados

### C9-A-01 — SPOT/Stricker: "Price" é o preço de tabela; o preço da Promo é o "YourPrice"

- **Tipo:** COMPLEMENTO (com ponto de atenção no Gifts).
- **Fato:** no webservice da Stricker Brasil, o campo **Price** (faixas Price1–5) é o preço padrão, igual a 50% do valor do catálogo impresso, **sem** as condições comerciais do cliente; o **YourPrice** é o preço já com as condições comerciais da Promo, e há produtos em que a condição não se aplica. O Gifts grava o Price1 como custo e, na tela de fornecedores do produto, mostra o YourPrice como "preço de venda". Hoje os dois valores coincidem em 396 de 399 SKUs com YourPrice (consulta só leitura no projeto do Gifts, 08/12/2026), então o efeito no custo é pequeno; o risco é quando a SPOT der condição diferente (as condições 2025/26 falam em 45% sobre o preço sugerido — C3-C03).
- **Fonte:** `009.conv.txt` linhas 70–81 (convertido: "Preço… (50% do valor do catálogo físico) e não consideram condições comerciais"; "Preço/Your Price"); `008.conv.txt` (mesmos feeds). Código: `Promo_Gifts_V4/supabase/migrations/20260607120216_fn_spot_direct_prices_gold.sql:62,74,86,97` (`cost_price = Price1`; `your_price` guardado à parte); `Promo_Gifts_V4/src/hooks/products/useProductSupplierSources.ts:112` (`sale_price: raw.your_price ?? raw.list_price`). Banco do Gifts (projeto `doufsxqlfjyuvxuezpln`, confirmado por `get_project_url`): `variant_supplier_sources` com `source='hot_path_prices'` → 399 com YourPrice, 396 iguais ao custo, 3 menores, razão média 0,997.
- **Onde entra no manual:** P07 complementos de preço (`MANUAL:714`, bloco "Fornecedores do catálogo" `MANUAL:732`) e P21 cotação (`MANUAL:758`); dossiê do Gifts (custo por fornecedor).
- **Prova de que é novo:** `grep -i "your price|catálogo físico|50% do valor do catálogo|yourprice"` no manual, `sistemas/`, `capitulos/`, `anexos/`: 0 com esse sentido; "YourPrice" só aparece como nome de campo do fluxo n8n 258 (`fontes/n8n/N8N-N4.md:70`), sem dizer o que significa. C3-C03 traz o desconto de 45% das condições comerciais, mas não diz qual campo da API carrega o preço da Promo.
- **Texto sugerido para o manual:** "**Custo SPOT/Stricker:** na API da SPOT, o 'Price' (faixas 1–5) é o preço de tabela (50% do catálogo impresso, sem condição comercial) e o 'YourPrice' é o preço com a condição comercial da Promo. O custo do item no Gifts deve ser o YourPrice quando ele vier preenchido (hoje o Gifts usa o Price1 e mostra o YourPrice como 'preço de venda' na tela de fornecedores do produto — corrigir o rótulo e a regra; em 08/12/2026 os dois coincidiam em 396 de 399 SKUs). Produtos sem condição comercial vêm com os dois iguais. (C9, v1.6)"

### C9-A-02 — Estoque do fornecedor nem sempre é firme: catálogo "Stockout" da SPOT, selo de confiança e "ponta de estoque" da XBZ
- **Tipo:** NOVO (regra de fornecedor) + COMPLEMENTO. Junta os achados G1-02 e G5-03 dos leitores.
- **Fato:** A Stricker lança dois catálogos por ano, SPOT e Stockout. Item com `IsStockout = true` não tem reposição: acabou, não volta. Para os demais, a API informa as próximas entradas de estoque ("Next Quantities"). A XBZ manda junto do estoque um status de confiabilidade, tem dois números de estoque e marca o produto descontinuado como "ponta de estoque" (`PontaDeEstoque`). O `IsStockout` da Stricker tem sentido diferente do `is_stockout` do Gifts, que quer dizer "o fornecedor deixou de vender, estoque zero".
- **Fonte:** `009.conv.txt:45-49` (próximas entradas), `:118-126` (catálogos SPOT e Stockout, `OnlineExclusive`), `:788` (`IsStockOut`); `055.conv.txt:49` (`PontaDeEstoque`: promoção/liquidação); `177.conv.txt:52` (status de confiabilidade); `179.conv.txt:62, 76, 79` (campos previstos no catálogo do Bitrix: "Produto descontinuado - Ponta de Estoque").
- **Onde entra no manual:** Fase 1, P07, bloco "Preço firme × preço de referência" (`MANUAL:728`) e montagem do orçamento (`MANUAL:714`); regras de cadastro do Gifts, regra C5-ME-01 sobre `is_stockout` (`MANUAL:5003`); Parte 2.1, regra de compra do fornecedor (`MANUAL:398`).
- **Prova de que é novo:** `grep -i "OnlineExclusive|Next Quantities|próximas entradas|estoque futuro|sem reposição|confiabilidade|ponta de estoque|PontaDeEstoque|dois estoques"` no manual, `sistemas/`, `capitulos/`, `anexos/`: 0. "Stockout" no manual só aparece como a coluna `is_stockout` do Gifts (`MANUAL:5003`); "IsStockOut" só em `fontes/n8n/N8N-N4.md:35`, como gatilho de mudança de produto.
- **Texto sugerido para o manual:** "**Estoque do fornecedor que não é firme.** (1) SPOT: item do catálogo 'Stockout' não tem reposição. O vendedor só promete o que está em estoque agora e não oferece recompra do mesmo item. Para os demais itens, a API da SPOT informa as próximas entradas; o Gifts mostra essa data quando o estoque atual não cobre o pedido. (2) XBZ: quando o status de confiabilidade diz que o estoque não é confiável, o item mostra 'estoque a confirmar' e o vendedor confirma antes de prometer. A XBZ tem dois números de estoque; o Gifts guarda os dois e não os soma sem conferir. (3) Produto marcado como 'ponta de estoque' (XBZ) ou 'Stockout' (SPOT) leva selo de última unidade, sem data de reposição. Não confundir com o `is_stockout` do Gifts (produto que o fornecedor deixou de vender). (C9, v1.6)"

### C9-A-03 — Preço promocional do fornecedor é temporário e o manual não diz como orçar com ele

- **Tipo:** NOVO (lacuna; decisão do dono)
- **Fato:** os fornecedores marcam produtos em promoção ou liquidação: a XBZ tem o campo "ponta de estoque" (promoção/liquidação); a Asia Import tinha 51 de 393 produtos "em promoção", com etiquetas como "Black November" (45), "-15% a -51% OFF", "Oportunidade" e "baixou o preço". Esse preço acaba numa data que a API não informa. Um orçamento feito com ele pode virar compra mais cara depois.
- **Fonte:** `055.conv.txt:49` (XBZ `PontaDeEstoque`); `083.conv.txt:14` (51 em promoção), `:125-171` (etiquetas).
- **Onde entra no manual:** P07, bloco "Preço firme × preço de referência" (`MANUAL:728`); P21 (`MANUAL:758`).
- **Prova de que é novo:** `grep -i "black november|ponta de estoque|PontaDeEstoque|promoção do fornecedor|preço promocional|liquidação|% OFF"` no manual, `sistemas/`, `capitulos/`, `anexos/`, `fontes/`: 0 com esse sentido. A "Promoção" com data de fim do C3-E-10 é selo da própria Promo, não preço do fornecedor. O "Stockout" da SPOT está em C9-A-02.
- **Texto sugerido para o manual:** "**Preço promocional do fornecedor (a confirmar com o dono):** item que o fornecedor marca como promoção, ponta de estoque ou liquidação (XBZ, Asia Import) entra no orçamento com o aviso 'preço promocional do fornecedor'. A validade da proposta não passa de poucos dias, e o Compras confirma o preço antes da formalização; se a promoção acabou, vale o preço cheio. (C9, v1.6)"

### C9-A-04 — Só Marcas: o preço da API vale para uma quantidade de referência; o desconto por tiragem segue sem regra
- **Tipo:** COMPLEMENTO. Junta G4-03 e G5-01.
- **Fato:** Cada produto da Só Marcas traz a quantidade usada para calcular o preço mostrado (`quantidade_calculo_preco`: 25, 50, 100, 250, 300 ou 500 peças; média 158) e um mínimo sugerido (`quantidade_minima_sugerida`: 3 a 100; média 30). O preço lido da API é o de um pedido daquele tamanho; orçamento com menos peças tende a custar mais. Em nov/2025 o dono deixou em aberto como tratar o desconto progressivo por tiragem da Só Marcas e da SPOT.
- **Fonte:** `082.conv.txt:51-52, 75-80`; `174.md:54-55, 86-101`; `172.md:100-101`; `173.md:146-147, 182-183`; `170.conv.txt:15-16, 19` (dúvidas do dono).
- **Onde entra no manual:** Fase 1, P07, "Preço firme × preço de referência" (`MANUAL:728`, C3-C10); P21 (`MANUAL:758`); Parte 6, Gifts, C3-E-09 (`MANUAL:4992`, que só cita as 5 faixas da SPOT).
- **Prova de que é novo:** `quantidade_calculo_preco`, `quantidade_minima_sugerida`, "desconto progressivo", "desconto por volume", "base de cálculo do preço": 0 no manual, `sistemas/`, `capitulos/`, `anexos/`, `fontes/` e `c5-partes/`. C3-C10 (`fontes/COB-C3.md:318-326`) traz "preço informativo" e o mínimo de 3 a 100, mas não a quantidade-base.
- **Texto sugerido para o manual:** "Na Só Marcas, o preço da lista é calculado para uma quantidade de referência informada em cada produto (de 25 a 500 peças); há também um mínimo sugerido (de 3 a 100). O Gifts guarda essa quantidade junto do preço. Quando o orçamento pede quantidade diferente, o item leva 'preço a confirmar' e o Compras pede à Só Marcas o preço daquela tiragem antes da formalização. Como lançar no custo o desconto progressivo por tiragem da Só Marcas e da SPOT é dúvida do dono ainda sem resposta. (C9, v1.6)"

### C9-A-05 — Só Marcas cobra IPI por produto (0 a 20%); o padrão "IPI 0%" do cadastro deixa o custo menor do que é

- **Tipo:** CONTRADIÇÃO
- **Fato:** a API da Só Marcas traz o IPI de cada produto (0 a 20%; média 4,07%; valores 0; 3,25; 5; 5,2; 6,5; 9,75; 10; 13; 20). O preço "com impostos" é exatamente o preço "sem impostos" mais o IPI: 18,15 × 1,065 = 19,33 e 18,74 × 1,065 = 19,96. O manual manda usar IPI 0% "padrão para importado sem NF-e do fornecedor" e trata a Só Marcas como importada; aplicado à Só Marcas, o custo fica até 20% abaixo do real.
- **Fonte:** `082.conv.txt:35-38` (4 preços), `:41` (campo `ipi`), `:69-74` (estatística do IPI).
- **Onde entra no manual:** regras de cadastro do Gifts (`MANUAL:5002`, C5-CT-06/C5-ME-02); P07, bloco "Preço firme × preço de referência" (`MANUAL:728`) e margem da Só Marcas (`MANUAL:724`).
- **Prova de que é novo:** o manual diz em `MANUAL:5002`: "Só Marcas tratada como importada; IPI 0% para nacional e 0% padrão para importado sem NF-e do fornecedor". `grep -i "IPI"` no manual: só `:5002` e `:6460` (apuração fiscal). `grep -i "ipi"` em `fontes/` e `c5-partes/`: só o padrão 0% (C5-ME-02, `c5-partes/H10.md:52-63`, `H6.md:158-168`); nada sobre o IPI da Só Marcas.
- **Texto sugerido para o manual:** "**IPI do fornecedor:** o padrão 'IPI 0%' só vale quando o fornecedor não informa o imposto. A Só Marcas informa o IPI de cada produto na API (de 0% a 20%), e o preço 'com impostos' dela é o preço mais esse IPI. O custo de um item Só Marcas no Gifts usa o IPI informado por ela; o Finance confere com a NF de compra. (C9, v1.6)"

### C9-A-06 — Asia Import: matriz em Joinville (SC); a unidade que fatura não diz onde está o estoque
- **Tipo:** COMPLEMENTO (corrige um pressuposto do P25). Junta G4-04 e G5-04.
- **Fato:** Na Asia Import, SC é a matriz, em Joinville, e SP é a filial. Em 30/11/2025, 228 produtos faturavam por SP e 165 por SC; o catálogo tinha 393 produtos e 1.077 SKUs (cabe na carga diária de 5×100). A API dá, por cor, dois números de estoque: `qtd_estoque` e `qtd_estoque_em_sp`, que não seguem a unidade que fatura. Numa amostra de 300 variações, 199 das 235 faturadas por SP tinham estoque zero em SP, e há itens faturados por SC com estoque em SP. Que os dois números sejam depósitos separados: NÃO VERIFICADO com a Asia. A promoção chega como marca no produto e por etiquetas ("Promoção", "-xx% OFF", "baixou o preço", "Black November", "Lançamento", "Reposição").
- **Fonte:** `083.conv.txt:45-46` (campos), `:413-416` (filial SP, matriz Joinville), `:722`, `:741`, `:857` (exemplos), contagem sobre `:721-1022`; `169.md:82, 488-489`; `168.md:77-85, 209-257`; `166.md:97-98`.
- **Onde entra no manual:** P25, "produto da Asia Import faturado pela matriz em SC não é coleta urbana" (`MANUAL:762`); Parte 2.1, "Produtos, unidade que fatura" (`MANUAL:399`); Parte 7 §2.1, linha Asia Import (`MANUAL:8097`); limite "Asia 5×100 por dia" (`MANUAL:9509`).
- **Prova de que é novo:** "Joinville" = 0 no manual e nas fontes; `MANUAL:399` diz só "Asia Import: SP ou SC". "estoque_em_sp" e "estoque em SP" = 0 no manual, `sistemas/`, `capitulos/`, `anexos/`; em `fontes/` o campo só é citado em C5-CT-11 (`fontes/COB-C5.md:1326`), sem a regra. "Black November" = 0.
- **Texto sugerido para o manual:** "**Asia Import — onde está o estoque:** a matriz fica em Joinville (SC) e a filial em São Paulo; cada produto informa por qual das duas é faturado (em 30/11/2025: 228 por SP e 165 por SC; 393 produtos e 1.077 SKUs). A Asia informa, por cor, o estoque em SP separado do outro estoque, e isso não segue a unidade que fatura: muitos itens faturados por SP não têm estoque em SP. A coleta urbana em SP só vale quando o estoque em SP cobre a quantidade comprada; senão o Loggi cota transportadora (ou o Comprador pergunta à Asia o prazo de transferência), e o prazo ao cliente soma esse trajeto. O Gifts guarda os dois estoques e converte as etiquetas de promoção da Asia para o selo de promoção dele. (C9, v1.6)"

### C9-A-07 — XBZ: cada pedido pela API leva um só produto; sem estoque a XBZ recusa; pedido em dobro já aconteceu
- **Tipo:** COMPLEMENTO + DIVERGÊNCIA HISTÓRICA. Junta G4-01, G4-05 e G5-05.
- **Fato:** O pedido pela API da XBZ (`PedidoEnviar`) tem um único código de produto (código por cor) e uma quantidade. Uma ordem de compra com várias cores ou itens vira vários pedidos XBZ, cada um com número, valor e pagamento próprios. Sem estoque para a quantidade, a XBZ recusa (código 411), não aceita encomenda. Envio por transportadora (tipo 30) ou entrega a uma gravadora (tipo 40) só funciona se a empresa estiver no cadastro da XBZ (1.401 empresas); sem isso, erro 409. Na lista real de 01/12/2025 há dois pedidos idênticos abertos (mesmo cliente, produto e 32 peças, aguardando pagamento); se foi erro: NÃO VERIFICADO. Nos 8 pedidos, o campo "ordem de compra" da XBZ levava o nome do cliente final, não o número da OC da Promo.
- **Fonte:** `055.conv.txt:110-118` (corpo do pedido); `060.conv.txt:41, 44-47, 147-164` (tipos 30/40, códigos 406–411, 1.401 empresas); `065.conv.txt:1-8`; `063.conv.txt:361-369` e `177.conv.txt:33, 69-90` (pedidos reais de 01/12/2025); `175.conv.txt:236-245` (`PedidoEnviar`).
- **Onde entra no manual:** Fase 3, P22, "Canal de pedido por fornecedor" e "Trava do pedido automático" (`MANUAL:759`, `:3518`); regra R-N3-10 "número do fornecedor gravado na OC" (`MANUAL:4361`, `:9504`); dossiê Supply, canal de pedido (`MANUAL:5843`) e "XBZ só separa depois do pagamento" (`MANUAL:5858`); Parte 7 §2.1, linha XBZ (`MANUAL:8095`).
- **Prova de que é novo:** `grep -i "um produto por pedido|um item por pedido|1 item por pedido|EmpresasGravacao|1\.401|411|P6471"` no ECOSSISTEMA: 0 com esse sentido. O manual fala em "o número do fornecedor" no singular (`MANUAL:4361`) e cita só o erro 406 por código de cor (FA-29, `MANUAL:1960`). "PedidoEnviar" aparece só em `fontes/COB-C3.md:302` (tipo de entrega e pagamento) e `fontes/n8n/N8N-N4.md:65`. O manual trata o pedido em dobro como risco (`MANUAL:3518`, `:5808`) sem caso real no fornecedor.
- **Texto sugerido para o manual:** "**Pedido na XBZ, um produto por vez:** pela API, cada pedido XBZ leva um só código de produto (uma cor) e uma quantidade. Uma ordem de compra com várias cores ou itens gera vários pedidos XBZ; o Supply liga todos os números à mesma OC e o Finance paga cada um (a separação só começa quando o pedido é pago). Sem estoque para a quantidade, a XBZ recusa o pedido (não há encomenda): o Comprador divide a compra ou troca de fornecedor. Envio por transportadora ou entrega a uma gravadora só funciona se a empresa já estiver no cadastro da XBZ; o Supply guarda o número da XBZ de cada transportadora usada. A entrega direta na gravadora continua proibida por padrão (DD-62). **Pedido em dobro já aconteceu:** em 01/12/2025 dois pedidos iguais ficaram abertos na XBZ aguardando pagamento. Proposta [A CONSTRUIR]: antes de enviar ou pagar, o Supply confere se não há pedido igual (mesmo produto, quantidade e OC) aberto no mesmo dia. *Divergência histórica:* em 2025 o campo 'ordem de compra' da XBZ levava o nome do cliente; a regra atual é levar o número da OC da Promo (R-N3-10). (C9, v1.6)"

### C9-A-08 — A API da XBZ recusa chamadas vindas de servidor em nuvem
- **Tipo:** COMPLEMENTO (pista de causa)
- **Fato:** A documentação de Compras de dez/2025 lista como problema conhecido que a API da XBZ bloqueia chamadas de IPs de datacenter. O Supply chama a XBZ de funções na nuvem, e a cópia dos pedidos XBZ está parada desde 04/12 com 21 falhas "XBZ sem resposta". O bloqueio de IP é uma causa possível — NÃO VERIFICADO.
- **Fonte:** `033.md:882-885` ("Problemas Conhecidos", item 2).
- **Onde entra no manual:** Parte 4.6, linha "Hoje" ("espelho da XBZ … cópia parada desde 04/12 sem alarme", `MANUAL…:3528`); dossiê `sistemas/Promo_Supply_V2.md:122` e `:406`; `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` FA-24.
- **Prova de que é novo:** `grep -i "datacenter|data center"` e `XBZ.{0,80}IP` no manual, sistemas, anexos e fontes = nenhum resultado sobre a XBZ (só telas de bloqueio de IP de outros sistemas).
- **Texto sugerido para o manual:** "Atenção: a documentação de Compras de dez/2025 registra que a API da XBZ bloqueia chamadas de endereços de servidor em nuvem (datacenter). É uma causa possível da cópia de pedidos XBZ parada desde 04/12 ('XBZ sem resposta'). Antes de corrigir o código, conferir com a XBZ se o IP de saída do Supply precisa ser liberado (NÃO VERIFICADO) (C9, v1.6)."

### C9-A-09 — Variações do produto além da cor: tamanho, gênero e pauta
- **Tipo:** NOVO (lacuna)
- **Fato:** O desenho do catálogo de nov/2025 previa variações do mesmo produto por tamanho (padrão de roupa; calçados, ex. chinelo 36/37/38; agenda, caderno e caderneta), por gênero (camiseta masculina ou feminina), por pauta e por local de gravação (frente/verso). O dono listou tamanho (roupas PP, P, M…; calçados 35, 36, 37) e gênero como dúvidas e anotou que há produtos com variação de cor e tamanho ao mesmo tempo. Na SPOT, o código usado no pedido junta referência + cor + tamanho.
- **Fonte:** `180.conv.txt:22, 30-35`; `170.conv.txt:4-5, 11, 18, 21`.
- **Onde entra no manual:** Parte 2.1, linha "Produtos (cadastro, variantes/cores, SKU…)" (L360). Dossiê Gifts, §3.4, regras R1–R5 (`sistemas/Promo_Gifts_V4.md:183`). P07 (L714: "escolhe cor").
- **Prova de que é novo:** "gênero|genero|masculin" = 0 no manual e no dossiê do Gifts. "PP, P|calçado|roupa|grade de tamanho" = 0. "pauta" = 0. No Gifts, só o item do orçamento tem `size_code` (`sistemas/Promo_Gifts_V4.md:223`). A COB-C3 leu as listas de tamanhos e de gênero "sem achado próprio" (COB-C3 L1189, L1197).
- **Texto sugerido para o manual:** "Variações do produto além da cor: tamanho (roupas P/M/G…, calçados, agendas e cadernos), gênero (ex.: camiseta masculina e feminina) e pauta (caderno com ou sem pauta). Cada combinação de cor e tamanho é um item próprio, com estoque e código do fornecedor próprios. Na SPOT, o código do pedido junta referência + cor + tamanho. O Gifts já guarda o tamanho no item do orçamento (`size_code`). Se o cadastro do produto guarda a grade de tamanhos e o gênero: NÃO VERIFICADO. (C9, v1.6)"

### C9-A-10 — Valores propostos para a alçada da solicitação de compra (dez/2025)
- **Tipo:** COMPLEMENTO (com parte DIVERGÊNCIA HISTÓRICA)
- **Fato:** A proposta de dez/2025 trazia uma matriz de alçada da **compra** (não do pagamento): até R$ 2.500 aprova sozinha e avisa o coordenador; R$ 2.500–10.000 o Coordenador de Compras (sobe ao diretor após 4 h); R$ 10.000–50.000 coordenador + diretor (sobe ao sócio após 12 h); acima de R$ 50.000 coordenador + diretor + no mínimo 3 cotações. Exceções: material de evento aprova sozinho até R$ 10.000 e avisa coordenador e diretor ao mesmo tempo; pedido repetido aprova sozinho se o preço variou menos de 5%. O manual diz que a alçada real do Supply ainda está para ser definida (valores, aprovadores, escalonamento).
- **Fonte:** `030.md:376-420` (matriz e exceções), `030.md:427-470` (fluxo); repetida em `031.html` (tabela "Matriz de Alçadas").
- **Onde entra no manual:** Parte 4.6, linha "Hoje" (`MANUAL…:3528`); pendência da alçada real (`MANUAL…:10504`); dossiê `sistemas/Promo_Supply_V2.md:104`.
- **Prova de que é novo:** `grep -c "2\.500"` no manual = 1 (outro assunto); "alçada" + valores de compra: o manual só diz "baixo valor aprova sozinho; acima → workflow" (`MANUAL…:758`) e "Definir a alçada real (valores, aprovadores de Compras e Financeiro, escalonamento)" (`MANUAL…:10504`). **Divergência histórica:** a exceção "fornecedor novo só precisa do coordenador" da proposta perde para a DD-43 (fornecedor não homologado não recebe cotação, ordem nem pagamento, `MANUAL…:4690`) e a RN-22; o "mínimo de 3 cotações" perde para a regra de 3 a 5 secundários escolhidos à mão (V5-23, `MANUAL…:3513`).
- **Texto sugerido para o manual:** "Ponto de partida para a alçada da solicitação de compra (proposta de dez/2025, não decidida): até R$ 2.500 aprova sozinha e avisa o Coordenador de Compras; de R$ 2.500 a R$ 10.000, o Coordenador de Compras (sobe ao diretor após 4 h); de R$ 10.000 a R$ 50.000, coordenador e diretor (sobe ao sócio após 12 h); acima de R$ 50.000, coordenador e diretor com cotação de ao menos 3 fornecedores. Exceções propostas: material de evento aprova sozinho até R$ 10.000, com aviso ao coordenador e ao diretor; pedido repetido aprova sozinho se o preço mudou menos de 5%. Fornecedor não homologado segue a DD-43 (não recebe ordem). Esta alçada é da compra; a do pagamento continua sendo a da DD-43, no Finance. Valores a confirmar pelo dono (C9, v1.6)."

### C9-A-11 — Tolerâncias da conferência tripla (pedido × recebimento × nota)
- **Tipo:** COMPLEMENTO
- **Fato:** A proposta fixava tolerâncias para a conferência antes de pagar: quantidade ±3% (sobra ou falta de produção do fornecedor, escrita na ordem de compra), valor unitário ±R$ 0,50, valor total ±R$ 50, prazo +2 dias (só registra atraso). Fora disso, revisão manual. Casos: veio a menos dentro de 3% → paga só o recebido; veio a mais → pergunta se o cliente aceita, senão devolve o excedente; preço da nota acima do pedido → bloqueia o pagamento e pede nota corrigida; peças reprovadas na triagem → paga só as boas, o resto vira crédito e pede reposição.
- **Fonte:** `030.md:649` (termo na ordem de compra), `030.md:985-1048` (tolerâncias e 4 cenários).
- **Onde entra no manual:** Parte 5.13, 1º item (conferência do Supply, `MANUAL…:4684`); DD-10 (`MANUAL…:10620`); Parte 4.6, ocorrência com fornecedor (bloco OCF).
- **Prova de que é novo:** `grep -i "under-run|over-run|±3"` no manual, anexos, capítulos, sistemas e fontes = 0 (só ±360 de técnica). O manual cita a conferência "pedido × nota × recebimento" sem nenhum número de tolerância (`MANUAL…:4684`, `:5819`, `:10620`). As tolerâncias de R$ 0,50/R$ 1,00 que existem no manual são da **conciliação bancária** (`MANUAL…:4042`), outro assunto.
- **Texto sugerido para o manual:** "Tolerâncias propostas para a conferência pedido × recebimento × nota (dez/2025, não decididas): quantidade ±3% (vale como cláusula na ordem de compra), valor unitário ±R$ 0,50, valor total ±R$ 50; atraso de até 2 dias só é registrado. Fora da tolerância, o pagamento espera revisão. Falta dentro de 3%: paga-se só o que chegou. Sobra: o vendedor pergunta se o cliente quer; se não, devolve-se. Preço da nota acima do pedido: pagamento bloqueado até a nota ser corrigida. Peças reprovadas na triagem: paga-se só o aprovado; o resto vira crédito com o fornecedor e pedido de reposição. Valores a confirmar pelo dono (C9, v1.6)."

### C9-A-12 — Pesos propostos para a nota do fornecedor (dez/2025)
- **Tipo:** COMPLEMENTO (DIVERGÊNCIA HISTÓRICA nas faixas)
- **Fato:** A proposta dava pesos à nota do fornecedor: pontualidade de entrega 30%, qualidade (defeitos) 25%, preço 20%, rapidez de resposta 15%, flexibilidade 10%; faixas: acima de 90 preferencial, 70–90 aprovado, 50–70 em observação, abaixo de 50 bloqueado. O manual tem a nota de 0 a 100 do fornecedor (preço, prazo, qualidade, histórico de entrega) sem pesos; o peso de cada medida é decisão pendente (C5-CT-10).
- **Fonte:** `030.md:1399-1415`.
- **Onde entra no manual:** Parte 2, linha "Fornecedores, nota medida em três lugares" (`MANUAL…:396`); Supply item 16 (`MANUAL…:5861`).
- **Prova de que é novo:** `grep -i "responsividade|flexibilidade.{0,30}10"` = 0 no manual e fontes. Os pesos 30/25/20/15/10 do manual são da **transportadora** (`MANUAL…:6193`), não do fornecedor. As 5 faixas do Singu (Excelente a Crítico, `MANUAL…:5861`) diferem das 4 faixas da proposta: vale o Singu.
- **Texto sugerido para o manual:** "Sugestão de pesos para a nota única do fornecedor (proposta de dez/2025, não decidida): pontualidade 30%, qualidade na triagem 25%, preço 20%, rapidez de resposta 15%, flexibilidade 10%. Nota abaixo de 50 bloqueia o fornecedor. As faixas seguem as 5 do Singu (Excelente a Crítico). Pesos a confirmar pelo dono (C5-CT-10) (C9, v1.6)."

### C9-A-13 — A SPA 2194 "Inventário | Estoque" é o que sobrou do desenho V5 de 02/12/2025; os campos nunca foram criados porque o webhook do Bitrix não cria campo
- **Tipo:** COMPLEMENTO
- **Fato:** O "Sistema de Estoque e Triagem V5.0" (gerado em 02/12/2025) desenhou 5 SPAs (Recebimento, Triagem, Estoque-Posições, Movimentação, Inventário). O funil de Inventário dele é idêntico ao da SPA 2194 que existe hoje: Planejado → 1ª contagem → 2ª contagem (recontagem) → 3ª contagem (desempate) → Divergência → Ajustado → Concluído. O V5 previa 31 campos (quantidade do sistema, 3 contagens, quantidade final, % e valor da divergência, tipo de ajuste, contador 1 e 2, aprovador do ajuste); nenhum foi criado, porque o webhook do Bitrix cria SPA, funil e etapa, mas recusa criar campo customizado (`userfieldconfig.add` → "You are not allowed to create custom fields"). Isso explica a 2194 com 0 campos próprios e 0 itens. O V5 também mandava **aprovar sozinho** o ajuste vindo do inventário; o Estoki exige aprovação do supervisor (fica a regra do Estoki).
- **Fonte:** `126.md:17` (erro do webhook), `126.md:23-30` (instalação automática de SPA/funil/etapa e campos à mão); `127.md:4` (data 02/12/2025); `052.conv.txt:44-50` e `059.conv.txt:49-55,351-360` (etapas do Inventário); `044.conv.txt:175-219` (31 campos); `054.conv.txt:175-184` (ajuste "Aprovar automaticamente").
- **Onde entra no manual:** `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:367` (linha da 2194) e `anexos/BITRIX24-LINHA-DO-TEMPO.md:769` (nota "2194 … são de 2026"); referência cruzada no cartão RB-110 (`MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:2416`).
- **Prova de que é novo:** `grep -rn -i "userfieldconfig\|not allowed to create custom"` em ECOSSISTEMA → vazio; `grep -rn -i "triagem v5\|V5\.0\|ESTOQUE_TRIAGEM"` → só o desenho V3 de 01/12/2025 (`sistemas/Estoki_V2.md:929-934,969`); a 2194 aparece só como "VAZIA, 0 campos" (`fontes/BX-B1.md:118`), sem origem. Regra do Estoki que vence: `sistemas/Estoki_V2.md:705-706` (ajuste pendente → supervisor aprova).
- **Texto sugerido para o manual:** "Origem da SPA 2194 (Inventário | Estoque): o funil (Planejado → 1ª, 2ª e 3ª contagem → Divergência → Ajustado → Concluído) veio do desenho "Sistema de Estoque e Triagem V5.0" de 02/12/2025. Os 31 campos previstos nunca foram criados: o webhook do Bitrix cria SPA, funil e etapa, mas não cria campo customizado (erro em `userfieldconfig.add`), e a criação à mão não foi feita. Por isso a 2194 tem 0 campos e 0 itens: não há regra nem dado a herdar dela além da sequência de etapas (já no RB-110). O V5 aprovava sozinho o ajuste de inventário; no Estoki o ajuste fica pendente até o supervisor aprovar. (C9, v1.6)"

### C9-A-14 — O desenho V5 (dez/2025) tem endereço e zonas genéricos que não batem com o layout físico nem com a DEC-10
- **Tipo:** DIVERGÊNCIA HISTÓRICA
- **Fato:** O V5 endereçava o estoque como "A01-E02-N03-P04" (corredor-estante-nível-posição), em 5 zonas por giro (A alta, B média, C baixa, D especiais, E quarentena), com locais genéricos (gaveta, câmara fria, área externa), unidades KG/LT e turnos de 24 h. Isso é um modelo genérico de WMS: não segue o layout do desenho V3 do dia anterior (3 porta-paletes × 10 seções × 4 andares + 16 boxes) nem a DEC-10 (formato que o Estoki já lê). As outras 4 SPAs do V5 (IDs previstos 2142, 2144, 2146 e 2150) nunca existiram no Bitrix; o que ficou foi 2178/2186/2194 com outros funis.
- **Fonte:** `044.conv.txt:110-112` (código de endereço, tipo de local, zonas), `044.conv.txt:217` (turnos); `127.md` (enumerações `ZONA_ARMAZEM`, `TIPO_LOCALIZACAO`, `UNIDADE_MEDIDA`, `TURNO_TRABALHO`); `054.conv.txt:79-93`; `059.conv.txt:12-18` (IDs 2142–2150).
- **Onde entra no manual:** decisão DEC-10 (`MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:10744`; `capitulos/10-DECISOES-E-GLOSSARIO.md:142`) e dossiê Estoki §3.4 (`sistemas/Estoki_V2.md:234`).
- **Prova de que é novo:** `grep -rn "\b2142\b\|\b2144\b"` em ECOSSISTEMA → vazio; `grep -n "A01-E02\|Alta Rotatividade\|câmara fria"` → vazio. O manual só registra o layout V3 (`sistemas/Estoki_V2.md:234`) e a DEC-10 ("o formato que o Estoki já lê").
- **Texto sugerido para o manual:** "Desenho V5 do estoque (02/12/2025) — não usar como referência: propunha endereço "A01-E02-N03-P04" e zonas A–E por giro (com quarentena), câmara fria, KG/LT e turnos de 24 h. É um modelo genérico, que não segue o layout real (PP1–PP3 × 10 seções × 4 andares + 16 boxes, desenho V3 de 01/12/2025) nem a DEC-10. Das 5 SPAs do V5 (IDs previstos 2142–2150), nenhuma foi criada com esses IDs; só a sequência de etapas do inventário chegou à 2194. (C9, v1.6)"

### C9-A-15 — Perfil "caçado" no Match entra sem consentimento: falta o status LGPD do candidato (lição dos ATS estudados em dez/2025)
- **Tipo:** COMPLEMENTO
- **Fato:** Em dez/2025 o RH estudou ATS prontos (InHire; Quickin, a partir de R$ 290/mês) e um plano Quickin → n8n → Bitrix24 (vaga vira SPA; contratado vira contato) → Convenia (onboarding). Nenhum foi contratado: o caminho foi construir o Match (V1 nasceu em dez/2025). Os dois ATS tratam a LGPD do banco de talentos com 4 estados: **consentido** (aceitou no formulário), **requer consentimento** (perfil prospectado à mão pela extensão do navegador), **expirado** (passou o prazo de retenção configurado) e **pediu exclusão**; talentos não são compartilhados entre empresas. O Match tem a extensão "caçador" (`hunter-sync`) que grava perfis sem consentimento, e o dossiê não fala em consentimento nem em prazo de retenção.
- **Fonte:** `038.conv.txt:45,111-118,286-290` (LGPD e status), `038.conv.txt:127-149,167,175` (plano Bitrix/n8n/Convenia), `038.conv.txt:179` (preço); `037.conv.txt:36,71` (talentos por empresa, formulário LGPD de diversidade).
- **Onde entra no manual:** seção Match (`MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:6904-6950`, lista "Top lacunas") e dossiê `sistemas/Match.md` §2/§6 (`:37`, `:144`, `:184`).
- **Prova de que é novo:** `grep -rn -i "inhire\|quickin"` em ECOSSISTEMA → vazio; `grep -n -i "consentim\|reten" sistemas/Match.md` → vazio (só `/termos` e `/privacidade`, `:75`); o DP V3 tem `/lgpd` genérico (`sistemas/Departamento_Pessoal_V3.md:148`), não ligado a candidato.
- **Texto sugerido para o manual:** "Lacuna LGPD do recrutamento (onde quer que fique, DD-09): perfil trazido pela extensão "caçador" (`hunter-sync`) entra sem o consentimento do candidato. Seguir o padrão dos ATS estudados em dez/2025 (InHire, Quickin): cada candidato tem estado **consentido**, **requer consentimento** (caçado), **expirado** (passou o prazo de retenção definido pela empresa) ou **pediu exclusão**; candidato caçado só recebe mensagem depois de consentir, e os dados expiram no prazo. Os ATS prontos foram estudados e não contratados: a Promo construiu o Match. (C9, v1.6)"

### C9-A-16 — Convenia: se houver histórico de RH lá, a API limita a migração para o DP V3
- **Tipo:** COMPLEMENTO (confiança baixa — uso do Convenia pela Promo NÃO VERIFICADO)
- **Fato:** A memória do acervo diz que o RH no Bitrix (Smart Processes) veio "no lugar do Convenia", e em dez/2025 os estudos ainda citavam o Convenia como destino do onboarding. A API pública do Convenia (v3) permite puxar colaboradores ativos e desligados, histórico salarial, dependentes, férias, faltas/afastamentos e benefícios, mas com limite de 50 requisições por minuto, 1.000 registros por página, e **não entrega dados da folha** (por segurança). O manual não registra que a Promo usou o Convenia nem se há dados a migrar para o DP V3.
- **Fonte:** `034.conv.txt:24,118-122,165-173,236-242`; `038.conv.txt:149,167`; memória `~/Acervo-IA/memorias-claude/Adm01/areas/bitrix24-platform.md:7`; `fontes/conversas/ANALISE-K1.md:33`.
- **Onde entra no manual:** dossiê `sistemas/Departamento_Pessoal_V3.md` (lacunas/origem dos dados; hoje só cita o Convenia como concorrente, `:638`) e capítulo DP no manual (linha 323 da tabela de papéis).
- **Prova de que é novo:** `grep -c -i "convenia" MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` → 0; nos dossiês só aparece como concorrente (`Departamento_Pessoal_V3.md:638`) e como termo de busca (`Match.md:46`).
- **Texto sugerido para o manual:** "Pergunta ao dono (DP V3): a Promo ainda tem conta no Convenia com histórico de colaboradores (salário, férias, afastamentos, dependentes)? A memória do acervo diz que o RH no Bitrix substituiu o Convenia. Se houver dados, a migração para o DP V3 pode usar a API pública do Convenia (até 50 requisições por minuto, 1.000 registros por página), mas a folha de pagamento não sai pela API e teria de vir por relatório. NÃO VERIFICADO se a conta existe. (C9, v1.6)"

### C9-A-17 — Feriados do Bitrix estão no padrão americano; nada a herdar
- **Tipo:** COMPLEMENTO
- **Fato:** O calendário do Bitrix (30/11/2025) usa expediente 8h–18h, de segunda a sexta, mas a lista de feriados é o padrão de fábrica: 01/01, 04/07, 01/11 e 25/12. Não há feriados brasileiros. Prazo em horas úteis calculado pelo Bitrix sai errado (conta Carnaval, Tiradentes etc. como dia útil e para em 4 de julho).
- **Fonte:** `093.conv.txt:12-16`; `094.conv.txt:57-63`.
- **Onde entra no manual:** `anexos/TAREFAS-KANBAN-CALENDARIO.md:83` (linha "Feriados e horas úteis") e manual l. 376 (dono de "Feriados e dias úteis" = DP V3).
- **Prova de que é novo:** `grep -rn "04/07\|04.07\|padrão americano"` em manual, capitulos, anexos, fontes e c5-partes: só aparece "04:07 UTC" (horário de rotina do Fast). O anexo cita três fontes de feriado (DP V3, Gifts, Zapp), sem dizer o que o Bitrix tem.
- **Texto sugerido para o manual:** "O Bitrix não serve de fonte de feriados: o calendário dele (expediente 8h–18h, seg–sex) traz só a lista de fábrica — 01/01, 04/07, 01/11 e 25/12 —, sem nenhum feriado brasileiro. Nada é migrado do Bitrix; feriados e horas úteis nascem no DP V3. (C9, v1.6)"

### C9-A-18 — Reserva de sala de reunião não existe em sistema nenhum
- **Tipo:** COMPLEMENTO (lacuna)
- **Fato:** No módulo de reservas (Booking) do Bitrix, o tipo "sala" existe, mas sem nenhuma sala cadastrada. O local da reunião vai como texto livre (ex.: "SR"). Os 50 recursos do Booking são só máquinas e estações de gravação. Como o DP V3 também não tem reserva de salas (o My Place tinha), hoje nenhum sistema reserva sala.
- **Fonte:** `085.conv.txt:13-16` (aba RESUMO: "SALAS DE REUNIÃO — NÃO CONFIGURADAS"; "LOCATION='SR' é texto livre") e `:168-169`; `093.conv.txt:99` (evento com local "SR").
- **Onde entra no manual:** manual l. 7550 (= `capitulos/A-CATALOGO-DE-SISTEMAS.md:2854`, linha "My Place: serviços internos").
- **Prova de que é novo:** `grep -rn -i "sala de reunião\|salas de reunião\|LOCATION\|'SR'"` em manual, sistemas, capitulos, anexos, fontes e c5-partes: nada. O manual só diz que a reserva de salas do My Place "não existe no DP V3".
- **Texto sugerido para o manual:** "Reserva de salas: o Bitrix também não tem. O tipo 'sala' do módulo de reservas está vazio, e o local da reunião é texto livre (ex.: 'SR'). Os 50 recursos do Booking são só máquinas de gravação, que vão para o Fast. Hoje nenhum sistema reserva sala; se o dono quiser, é função nova do DP V3. (C9, v1.6)"

### C9-A-19 — POP de nov/2025 dava ao vendedor autonomia total de preço
- **Tipo:** DIVERGÊNCIA HISTÓRICA
- **Fato:** O POP 001 do vendedor e o mapeamento HEFLO (nov/2025) dizem que, na etapa de negociação, o vendedor "tem autonomia para ajustar valores" de preço e prazo, sem aprovação. A regra atual é outra: alçada de desconto por vendedor (padrão 5%/10%); acima dela o orçamento trava e vai para aprovação em 2 h úteis (regra 7).
- **Fonte:** `068.conv.txt:97` ("você tem autonomia para ajustar valores"); `070.conv.txt:148,151,183`.
- **Onde entra no manual:** manual l. 719 (P12 Negociação e follow-up) ou junto da regra 7, l. 1288-1292; alçada no Gifts, l. 4977.
- **Prova de que é novo:** `grep -rn -i "autonomia"` em manual, capitulos, dossiês do Gifts e do Champions, COB-C1, COB-C4, V1-COMERCIAL e c5-partes: nenhuma menção à autonomia de preço do vendedor. O manual só traz a alçada (l. 1288, 1292, 4977, 7125).
- **Texto sugerido para o manual:** "Até nov/2025 (POP 001 do vendedor e mapeamento HEFLO), o vendedor negociava preço e prazo com autonomia, sem aprovação. Vale a regra atual: alçada de desconto por vendedor (padrão 5%/10%); acima dela, o orçamento trava e pede aprovação (regra 7, 2 h úteis). Não voltar a dar autonomia total em roteiro, treinamento ou agente de IA. (C9, v1.6)"

### C9-A-20 — Nomes e data das SPAs que sumiram antes de 2026 (faltam no §2.3)
- **Tipo:** COMPLEMENTO
- **Fato:**
  - Entre 01/12/2025 (resumo do 114: 146 SPAs) e 02/12/2025 (057: 147 SPAs), **8 SPAs foram apagadas**: 1346 Metas, 1358 KPI, 1522 Seladora - Shrink, 1526 Seladora - Manual, 1600 Compras - Artes, 1620 Manutenção - Artes, 1666 Material - Publicitário e 1678 Box - Manuseio. No mesmo dia nasceram **9 SPAs sem nome e sem seção** (2116, 2118, 2120, 2122, 2142, 2144, 2146, 2148, 2150).
  - Outras SPAs de dez/2025 que não existem em nov/2026 também não têm nome no manual (o manual só cita algumas como "etapas órfãs" pelo número): 1374 Compras - Manuseio; 1392 Manutenção - Predial; 1396 Manutenção - Máquinas - Equipamentos; 1400 Compras - Manutenção; 1920 REQ - Materiais - Manutenção; 1420 Compras - Financeiro - CR; 1542 Gestão - Manuseio; 1916 REQ - Materiais - Expedição; 1950 Relatórios - Financeiro - CR; 1962 Ficha - Técnica - Manuseio.
  - A 1518 se chamava "Estúdios - Manuseio" em dez/2025; hoje é "Gestão \| Manuseio".
  - Em dez/2025 o Manuseio tinha **uma SPA por tipo de seladora** (Shrink e Manual), como a Gravação tem uma por técnica.
- **Fonte:**
  - `114.conv.txt` l.3 (data 01/12/2025 11:27), l.44, 46, 79, 80, 91, 95, 96, 98, 157;
  - `057.conv.txt` l.40, 43–45, 48, 68, 72, 107, 108, 112, 115, 141–149, 164–165, 173, 176;
  - `109.conv.txt` l.155–156.
- **Onde entra no manual:** `anexos/BITRIX24-LINHA-DO-TEMPO.md` §2.3 (l.177–195), na tabela, logo depois da linha "1966 Histórico Fretes…" (l.189); e `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md` §10.1.3 (l.2068).
- **Prova de que é novo:**
  - "SELADORA - SHRINK" ou "Seladora - Manual" como SPA, "Predial", "Máquinas - Equipamentos", "REQ - MATERIAIS - EXPEDIÇÃO", "RELATÓRIOS - FINANCEIRO - CR", "Ficha Técnica Manuseio", "Compras - Financeiro CR" e "ESTÚDIOS - MANUSEIO": 0 ocorrências como nome de SPA no corpus. Seladora e Shrink só aparecem como cargo ou posto (manual l.3641/3645).
  - 1542, 1916, 1950, 1962 e 2116–2150 não aparecem em nenhuma tabela de SPA.
  - O §2.3 diz que 1346, 1358, 1600, 1620 e 1666 foram "Apagadas", sem data.
- **Texto sugerido para o manual:** "SPAs apagadas antes de 2026, com nome e data. Entre 01/12/2025 (146 SPAs) e 02/12/2025 (147 SPAs), 8 SPAs foram apagadas: 1346 Metas, 1358 KPI, 1522 Seladora - Shrink, 1526 Seladora - Manual, 1600 Compras - Artes, 1620 Manutenção - Artes, 1666 Material - Publicitário e 1678 Box - Manuseio (depois veio a 2264 Box \| Manuseio). No mesmo dia nasceram 9 SPAs sem nome e sem seção (2116–2122 e 2142–2150), que também não chegaram a nov/2026. Ainda existiam em 02/12/2025 e sumiram até nov/2026: 1374 Compras - Manuseio, 1392 Manutenção - Predial, 1396 Manutenção - Máquinas - Equipamentos, 1400 Compras - Manutenção, 1920 REQ - Materiais - Manutenção (seção 64 inteira), 1420 Compras - Financeiro - CR, 1542 Gestão - Manuseio, 1916 REQ - Materiais - Expedição, 1950 Relatórios - Financeiro - CR e 1962 Ficha - Técnica - Manuseio. A 1518 se chamava 'Estúdios - Manuseio'. O Manuseio chegou a ter uma SPA por tipo de seladora (Shrink e Manual), como a Gravação tem uma por técnica. Todas tinham só campos de sistema, sem campo próprio. Fontes: planilhas 'CAMPOS_DOCUMENTO_BP_DESIGNER' (01/12/2025) e 'LEVANTAMENTO_SPAs' (02/12/2025) do Drive 'Automações - Bitrix24'. (C9, v1.6)"

### C9-A-21 — O [SRV-065] é de 29/11/2025, não de mar/2026
- **Tipo:** CONTRADIÇÃO (data atribuída à fonte)
- **Fato:**
  - O manual data de "mar/2026" duas afirmações tiradas do [SRV-065]: "62 MANUSEIO tinha 9 SPAs" e "Seção 64 com 4 SPAs em mar/2026".
  - O [SRV-065] é a planilha `Solucoes_x_SPAs_PromoBrindes.xlsx`. Ela é idêntica (md5) ao arquivo 109 deste zip, foi criada em **29/11/2025 14:36** e conta 146 SPAs. O próprio §0 do dossiê data o [SRV-064/065] de ~29/11/2025.
  - Em 02/12/2025 o Manuseio já tinha **6** SPAs (3 apagadas em 01–02/12/2025), e a seção 64 Manutenção ainda tinha as 4.
  - Não há prova, nesta fonte, de que a seção 64 existia em mar/2026.
- **Fonte:**
  - `109.conv.txt` l.155–156 (Manuseio 9, Manutenção 4) e l.176 (146 SPAs);
  - `109.xlsx` `docProps/core.xml` (criado em 2025-11-29T14:36:50Z);
  - md5 `7f731205df7dbac7d377371be38fd37e` igual a `ps/copias/bitrix/065_Solucoes_x_SPAs_PromoBrindes.xlsx`;
  - `057.conv.txt` l.164–165, 173.
- **Onde entra no manual:**
  - `anexos/BITRIX24-LINHA-DO-TEMPO.md` l.191–193 ("Seções que existiam em mar/2026…") e l.747;
  - `MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` l.3745 e `capitulos/04-DEPARTAMENTOS.md` l.529 ("Seção de 4 SPAs (mar/2026), apagada").
- **Prova de que é novo:**
  - O que o manual diz: LINHA-DO-TEMPO l.191 "Seções que existiam em mar/2026 e mudaram até nov/2026 [SRV-065]" e l.747 "Seção 64 com 4 SPAs em mar/2026".
  - Isso contradiz o §0 do próprio dossiê (l.32: "[SRV-064] e [SRV-065] — Planilhas… ~29/11/2025") e a data interna do arquivo.
- **Texto sugerido para o manual:** "Correção de data: o [SRV-065] (Solucoes_x_SPAs_PromoBrindes.xlsx) foi gerado em 29/11/2025, não em mar/2026. Em 29/11/2025 a seção 62 Manuseio tinha 9 SPAs e a seção 64 Manutenção tinha 4. Em 02/12/2025 o Manuseio já tinha 6 SPAs (Seladora - Shrink, Seladora - Manual e Box - Manuseio foram apagadas entre 01 e 02/12/2025), e a Manutenção ainda tinha 4. Em nov/2026 sobram 3 no Manuseio, e a seção 64 não existe mais. Não há fonte que mostre a seção 64 em mar/2026: troque 'Seção de 4 SPAs (mar/2026)' por 'Seção de 4 SPAs (nov–dez/2025)'. (C9, v1.6)"

### C9-A-22 — Robô Lalamove → Expedição: a etapa "Motorista a caminho" (`UC_5XQMX0`) citada no manual não existe; quem cria o item é «Pedido Coletado»
- **Tipo:** CONTRADIÇÃO
- **Fato:** O dossiê do Lalamove, a Parte 8 e a linha do tempo do Bitrix dizem que o robô da etapa "Motorista a caminho" (`DT1690_730:UC_5XQMX0`) cria o item na SPA 1502 "Expedição | Entradas" copiando 11 campos. Esse código de etapa **não existe** no funil 730 (as 18 etapas lidas em 06/12 não o têm). O robô que cria o item na 1502 é o da etapa **«Pedido Coletado»** (`UC_ZD81JM`, modelo 1324), e só quando a entrega é na Promo; quando a coleta é na Promo ele cria em "Expedição | Saídas" (1506). A etapa «Motorista a Caminho | Coleta» (`UC_JLLPP9`, modelo 1322) só atualiza o item de Saídas com nome, celular, placa, foto e tipo de veículo do motorista. Os arquivos de nov/2025 mostram que "Motorista a caminho" era o **desenho** da automação: 3 versões em n8n (6, 15 e 7 campos) e 1 modelo BizProc `.bpt` recusado pelo Bitrix na importação. As versões n8n não estão entre os 305 fluxos (caminhos `lalamove-to-expedicao` e `lalamove-stage-changed` ausentes). Uma delas filtrava a etapa `UC_33EC5W`, que é **"Pedidos | Declinados"**, não "Motorista a caminho". O desenho também criava um item novo na Expedição a cada edição do card (duplicaria).
- **Fonte:** `132.json:7,30` (caminho `lalamove-stage-changed`; filtro `DT1690_730:UC_33EC5W` com o rótulo "Se Motorista a Caminho?"); `136.json:7` e `137.json:7` (caminho `lalamove-to-expedicao`; 15 e 6 campos); `128.md:31,64,74,76` (BPT 1690 → 1502, etapa destino `DT1502_474:UC_91T2ZK`, erro "Incorrect workflow template"); `133.md:445,461` (REST não cria BizProc); `135.md` "Triggers" (criar, atualizar e mover etapa → item novo). Conferência ao vivo: `fontes/bx2/ROBOS/ROBOS-1690.md:71-76` (Motorista a Caminho | Coleta = `UC_JLLPP9`, atualiza 1506) e `:92-105` (Pedido Coletado = `UC_ZD81JM`, cria 1502 ou 1506); lista de etapas do funil 730 nos dados crus `~/projetos/_tmp/claude/manual/validacao/bx*` (sem `UC_5XQMX0`; `UC_33EC5W` = "Pedidos | Declinados"; `DT1502_474:UC_91T2ZK` = "⚡ Material Trânsito | Diário").
- **Onde entra no manual:** dossiê `sistemas/Lalamove_V2.md:498` (passo 6) e `:591` (tabela "Equivalente no Bitrix"); manual `MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:8518` (linha "Operação real (n8n fora do repo)"); `anexos/BITRIX24-LINHA-DO-TEMPO.md:614`. A versão correta já está na Parte 8, `:2253`.
- **Prova de que é novo:** `grep -rn "5XQMX0"` acha só essas três ocorrências, sem correção registrada em `fontes/` (MUDANCAS, COB, BX-B*); `grep "lalamove-to-expedicao\|lalamove-stage-changed"` = 0 no manual, sistemas, anexos e fontes; `UC_5XQMX0` não aparece na lista de etapas do funil 730.
- **Texto sugerido para o manual** (trocar o passo 6 do dossiê Lalamove e ajustar :591, :8518 e a linha do tempo :614):
  > *Robô do Bitrix (conferido em 06/12/2026):* quem cria o item na **SPA 1502 "Expedição | Entradas"** (funil 474, etapa "⚡ Material Trânsito | Diário") é o robô da etapa **«Pedido Coletado»** (`DT1690_730:UC_ZD81JM`, modelo 1324), e só quando a entrega é na Promo. Quando a coleta é na Promo, ele cria o item em "Expedição | Saídas" (1506). A etapa «Motorista a Caminho | Coleta» (`UC_JLLPP9`, modelo 1322) só preenche o item de Saídas com os dados do motorista (nome, celular, placa, foto, veículo). O código `UC_5XQMX0` citado antes não existe no funil. A cópia dos 11 campos na etapa "Motorista a caminho" foi o **desenho de nov/2025**: três versões em n8n e um modelo BizProc que o Bitrix recusou na importação. Nenhuma está entre os 305 fluxos do n8n. Uma das versões filtrava a etapa "Pedidos | Declinados" por engano. **Para o herdeiro (Loggi → Estoki, LA-07/ES-01):** abrir **um** recebimento esperado por corrida, com o id do pedido Lalamove como chave contra duplicidade (o desenho antigo criava um item novo a cada edição do card), e mandar à Expedição os dados do motorista quando ele sai para a coleta. (C9, v1.6)

### C9-A-23 — Plano 12 (26/11) manda editar o n8n; a DD-90 (06/12) proíbe, e a 8B.10.6 item 6 ainda manda
- **Tipo:** DIVERGÊNCIA HISTÓRICA
- **Fato:** A Parte A do plano 12 (26/11) manda **editar o n8n** em vários itens que não são segredo: N8-08 (corrigir os 8 fluxos ligados em erro), N8-09 (criar um fluxo de erro global, com aviso pelo Zapp e e-mail ao TI, e ligá-lo em todos os fluxos que ficam), N8-14/N8-15 (reconciliar versão publicada e rascunho), N8-18 (revisar os 146 nós "continue on fail") e N8-21 (corrigir o WHERE do `PIX - Validacao`). A DD-90 (06/12) proíbe consertar o legado; as únicas exceções são segredo exposto e cópia de dado que só existe no legado. O manual já trata o N8-21 pela DD-90, mas a seção 8B.10.6, que se diz "com a orientação de 06/12", ainda manda "criar um fluxo de erro único" (item 6, vindo do N8-09).
- **Fonte:** `123.md:20` (N8-08), `:21` (N8-09), `123.md:26` (N8-14), `:27` (N8-15), `:30` (N8-18), `:33` (N8-21); `123.md:64-66` (seção C: pedido de OK em lote para N8-08, N8-09, N8-14 e N8-15).
- **Onde entra no manual:** `MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:9966` (8B.10.6, item 6); referência `:10643` (DD-90) e `:8862` (cabeçalho da 8-B).
- **Prova de que é novo:** `:9966` diz "Criar um fluxo de erro único que avisa a TI pelo Zapp e por e-mail" sem ressalva; a DD-90 (`:10643`) só cita o `PIX - Validacao` como sugestão de conserto descartada. `grep "N8-08\|N8-09\|N8-14\|N8-15\|N8-18"` no manual: só a fonte do item 6 (`:9969`), sem nota de divergência.
- **Texto sugerido para o manual** (substituir o item 6 da 8B.10.6 e acrescentar nota ao fim da seção):
  > 6. **Erro sem aviso.** Nenhum fluxo avisa quando falha. **Não se cria fluxo de erro no n8n** (DD-90): o aviso de falha é critério de pronto de cada herdeiro (alerta à TI pelo Zapp quando o job falha), e os fluxos que ficam como infraestrutura seguem como estão até o corte.
  > **Divergência histórica:** o plano do n8n de 26/11 (Parte A) mandava editar o próprio n8n: corrigir os 8 fluxos em erro (N8-08), criar um fluxo de erro global (N8-09), reconciliar versão publicada e rascunho (N8-14/N8-15), revisar os nós "continue on fail" (N8-18) e corrigir o filtro do `PIX - Validacao` (N8-21). Pela DD-90 (06/12/2026), nada disso é feito. Do plano, só valem as ações de segredo e de cópia de segurança (troca de credenciais e segredos, credenciais de freelancers, backup no Drive da empresa), e cada uma com o OK do dono (DD-23, DEC-18). (C9, v1.6)

### C9-A-24 — Gatilhos do banco "BrasilMarcas" que chamam o n8n saem só com o congelamento dos schemas
- **Tipo:** COMPLEMENTO
- **Fato:** O banco self-hosted "BrasilMarcas" da VPS tem gatilhos que chamam o n8n: `artes.notificar_bitrix_*` (disparam o aviso de pedido novo para Artes no Bitrix) e `vendas.fn_trg_ncm_enqueue_n8n` (põe produto sem NCM na fila do n8n). Pela revisão v4 de 26/11, esses gatilhos só saem junto com o congelamento dos schemas (FI-53, plano-D23), não antes; senão o painel atual para de avisar. O manual descreve o `Descobrir NCM via Gemini` só como "manual (botão)" e não cita gatilho no banco. Se os gatilhos existem hoje: NÃO VERIFICADO no banco (fonte é o plano).
- **Fonte:** `123.md:373` (seção 2, R-11: "Triggers no banco self-hosted que chamam n8n (`artes.notificar_bitrix_*`, `vendas.fn_trg_ncm_enqueue_n8n`) | Saem junto com FI-53 (congelamento) — não antes, senão o painel atual para de notificar"); `123.md:205` (Artes - Notificar, migrar onda 2–3) e `:244` (Descobrir NCM, gatilho manual).
- **Onde entra no manual:** Parte 2, parágrafo do banco "BrasilMarcas" (plano-D23), `MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:540`; nota na linha do `Descobrir NCM via Gemini` da 8B.5, `:9150`.
- **Prova de que é novo:** `grep -rn "notificar_bitrix\|ncm_enqueue\|enqueue_n8n"` = 0 no manual, `sistemas/`, `capitulos/`, `anexos/`, `fontes/` e `c5-partes/`; a linha `:9150` dá o gatilho do fluxo NCM como "Manual (botão)"; `:540` fala em congelar os schemas sem citar gatilhos.
- **Texto sugerido para o manual** (acrescentar ao fim do parágrafo de `:540`):
  > **Ordem do congelamento (revisão de 26/11, R-11):** o banco "BrasilMarcas" tem gatilhos que chamam o n8n: `artes.notificar_bitrix_*` (aviso de pedido novo a Artes) e `vendas.fn_trg_ncm_enqueue_n8n` (fila de produtos sem NCM para a IA). Eles saem **no mesmo passo** do congelamento dos schemas, não antes, senão o painel atual para de avisar; e o aviso a Artes e a fila de NCM precisam estar funcionando nos herdeiros (Design + Zapp; Gifts + Finance) antes do corte. Se os gatilhos ainda existem: NÃO VERIFICADO no banco. (C9, v1.6)

### C9-A-25 — Os 5 defeitos da fila de Artes no Bitrix (dez/2025) viram critérios de aceite da fila do Design
- **Tipo:** COMPLEMENTO
- **Fato:** Em 07/12/2025 a área de Artes listou 5 defeitos da SPA 1114, por ordem de prioridade: (1) o mockup aprovado não chegava ao vendedor no orçamento; (2) as etapas dos funis 52 (Coordenação) e 56 (Designer) têm o mesmo nome e códigos diferentes, e o robô que escolhe a etapa pelo nome joga o cartão na raia errada; (3) o campo "Design Responsável" mostra todos os usuários do portal, porque o Bitrix não filtra esse tipo de campo por departamento; (4) existiam dois campos de briefing na mesma SPA e o texto chegava cortado ou sem quebras de linha; (5) dados do orçamento não chegavam ao cartão (a prioridade não era copiada: 8 cartões estavam sem prioridade e receberam "Média" à mão). Um teste posterior pela API (138) disse que 4 dos 5 "funcionavam", mas só testou cópia por API, não o robô; no Bitrix de nov/2026 o retorno do mockup ao orçamento continua sem robô (2406 apagado).
- **Fonte:** `140.md:10-20` (quadro dos 5 defeitos), `140.md:88` (nomes iguais, códigos diferentes), `140.md:139` (campo sem filtro por departamento), `140.md:205` (mockup não chega), `140.md:295-297` (dois campos de briefing), `140.md:341-347` (ordem de correção); `139.conv.txt:47-52` (tabela de etapas "IDs diferentes!"), `139.conv.txt:40` (prioridade Alta/Média/Baixa); `138.conv.txt:33`, `:61`, `:65`.
- **Onde entra no manual:** Parte 4.4 Artes – Criação (`MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:3452-3460`, depois do bullet "Kanban ALVO (Design)"); e no cartão RB-064 (`MANUAL…:1344`; `anexos/PLANO-REPLICACAO-BITRIX.md:162`).
- **Prova de que é novo:** `grep -rn -i "raia errada\|nomes iguais\|1764179930405\|dois campos de briefing\|parentId7"` em manual + sistemas + capitulos + anexos + fontes → nada. O manual só diz que o robô 754/764 confere se o designer é do departamento (`MANUAL…:1326`) e que o retorno ao orçamento dependia do 2406, que não existe (`MANUAL…:1365`). O dossiê do Design não lista esses defeitos (`sistemas/Promo_Design_V2.md:247-256`, `:305-312`). O campo duplicado de briefing não está mais nos 17 campos da 1114 (`fontes/BX-B1-anexo-campos.md:444-462`): foi apagado depois.
- **Texto sugerido para o manual:** "- **Defeitos que a área já apontava no Bitrix (07/12/2025) — critérios de aceite da fila do Design (RB-064):** (1) o mockup aprovado pela coordenação volta sozinho ao item do orçamento e o vendedor vê, sem cópia manual — era o defeito nº 1 e o Bitrix de nov/2026 continua sem esse robô; (2) coordenação e designer usam a mesma lista de etapas — no Bitrix os funis 52 e 56 têm etapas com o mesmo nome e códigos diferentes, e o robô que escolhia pelo nome jogava o cartão na raia errada; (3) o campo "designer responsável" só oferece pessoas do departamento Arte-Criação — o Bitrix mostrava todos os usuários; (4) um só campo de briefing, texto longo, que guarda as quebras de linha — o Bitrix chegou a ter dois campos de briefing na mesma SPA; (5) todo pedido de layout nasce com prioridade definida pelo sistema (pedido já fechado = prioridade; proposta = fila normal) — em dez/2025 havia cartões sem prioridade, e o robô mandava tudo o que não era ALTA para a fila normal. (C9, v1.6)"

### C9-A-26 — Dez/2025: agentes de IA testaram a API escrevendo no Bitrix de produção
- **Tipo:** DIVERGÊNCIA HISTÓRICA
- **Fato:** Em 06–07/12/2025, sessões de agentes de IA usaram o webhook do usuário 1 (diretoria, 64 escopos) e um aplicativo OAuth local para testar a API do Bitrix **gravando no portal real**: 11 campos `UF_CRM_CLAUDE_*` no Negócio, negócios "[CLAUDE TEST]" (2356–2364), lead, contato, empresa, produto, orçamentos 268/270/276, tarefas, evento de agenda, um funil "[CLAUDE TESTE] Pipeline" (1636) dentro da SPA 1114 e itens de Artes (494–498, 514/516), cerca de 12 modelos BizProc "[CLAUDE]" (2416–2438), 5 robôs de aplicativo, 3 atividades e 2 gatilhos personalizados de teste, um bot e um departamento criado e apagado. Também mexeram em registros existentes: 8 cartões de Artes receberam prioridade "Média" e uma aprovação de "Confirmar o Recebimento" (tarefa 36, Lalamove/SPOT) foi encerrada pela API. Na leitura de nov–dez/2026 esses campos, o funil 1636 e os modelos de teste já não aparecem (foram limpos); a regra de hoje (produção só leitura para agente) não existia.
- **Fonte:** `156.md:40-85` (campos, modelos, negócios e outros artefatos criados); `159.conv.txt:43-66` (funil 1636 na SPA 1114, itens criados); `157.json` categorias "Campo", "Deal", "SPA Item"; `158.conv.txt` ("Artefatos Criados"); `146.md:50-72` (robôs, atividades e gatilhos registrados); `138.conv.txt:65-67` (8 cartões alterados; orçamento 276 → cartões 514/516); `152.md:163-178` (tarefa 36 encerrada com STATUS=3); `147.md:200` (bot 26406 registrado).
- **Onde entra no manual:** Parte 8.6 / anexo Bitrix — linha do tempo (`anexos/BITRIX24-LINHA-DO-TEMPO.md:61-62`, entre "02/12/2025" e "02–09/03/2026") e nota em §5.4 "Gatilhos, robôs de aplicativo" (`anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:934-945`), que hoje diz que esses itens não podem ser lidos pela credencial atual.
- **Prova de que é novo:** `grep -rn -i "UF_CRM_CLAUDE\|CLAUDE TEST\|\[CLAUDE\]\|claude_notification_robot\|helpdesk_test_robot\|api_trigger"` em manual + anexos + fontes → nada. O manual só registra os 156 BizProc "(Claude)" reescritos em nov/2026 (`MANUAL…:7651`) e os "ZZ Sonda"; o funil 1636 não está entre os 4 funis da 1114 (`anexos/BITRIX24-AUTOMACOES-E-KANBANS.md:1278`); os 16 campos de teste do BX-B1 não incluem os `UF_CRM_CLAUDE_*` (`fontes/BX-B1.md:1839`).
- **Texto sugerido para o manual:** "| 06–07/12/2025 | Agentes de IA testam a API do Bitrix **gravando no portal real** com o webhook da diretoria: 11 campos de teste no Negócio, negócios/lead/contato/empresa/produto/orçamentos de teste, um funil de teste na SPA de Artes (1114), ~12 modelos BizProc \"[CLAUDE]\", 5 robôs de aplicativo, 3 atividades e 2 gatilhos de teste; alteram 8 cartões de Artes (prioridade \"Média\") e encerram uma aprovação de recebimento. Em nov–dez/2026 esses itens já não aparecem. É uma das origens do \"lixo de teste\" do portal e o motivo da regra atual: agente lê produção, não grava. | zip de backup 9d21e784 (C9) |  (C9, v1.6)"

## 5. Segredos e exclusões (nenhum valor copiado)

### G1

- **Segredo:** `Automação e IA em Brindes Corporativos.zip → Spot.txt` (`ext/007.txt`, 46 bytes, 2 linhas, rótulo de acesso): credencial da SPOT; valor não aberto, não copiado. Recomendação: rotacionar a chave da SPOT e tirá-la de arquivos soltos.
- 008 e 009 trazem só chaves e tokens **de exemplo** da documentação do fornecedor (não são da Promo); nada copiado.
- Pessoas: 003 cita um fornecedor de bonés pelo primeiro nome e 006 cita o primeiro nome de uma atendente de transportadora; não registrados.
- Nenhum documento pessoal ou jurídico neste grupo.

### G2

- Nenhum segredo encontrado nos 22 arquivos. `020.md:16-17` só mostra modelos (`<access_token>`, `<supabase_anon_key>`), sem valor.
- Dado pessoal de terceiro não copiado: `030.md` (bloco "Pedido de Compra", ~linhas 600-640) traz nome, telefone e e-mail de um contato do fornecedor XBZ e o nome de uma compradora; `030.md` e `033.md` listam contas bancárias com nomes de pessoas físicas (já registradas em `BX-B1-anexo-campos.md:518`).
- Nenhum arquivo excluído (nenhum documento pessoal ou jurídico no grupo).

### G3

- Segredos: nenhum. `034.conv.txt:130` traz só o exemplo "Bearer seu_token_aqui" (texto de modelo, não é chave). Nenhum arquivo do grupo tem token, senha ou URL com credencial.
- Excluídos: nenhum. 037 e 038 são análises de ferramentas, sem dado de candidato; 040 tem só nomes de campos, categorias e etapas do Bitrix (nenhum nome de pessoa copiado).

### G4

Segredos (valores não copiados; recomendado rotacionar e tirar dos arquivos):
- `060.conv.txt` (e duplicata 061): token da API XBZ e CNPJ de acesso (linhas 18, 62, 81) — segredo em 060/061, não copiado.
- `063.conv.txt` (e 067): token XBZ (linha 6) — segredo, não copiado.
- `078.conv.txt` (e 081): token XBZ (linha 6) — segredo, não copiado.
- `079.conv.txt` (e 080): chave de acesso e id de cliente do webservice SPOT (aba CREDENCIAIS_INFO, linhas 204-205) — segredo, não copiado.
- `088.conv.txt` (e 091): chave de acesso SPOT (linha 5) — segredo, não copiado.
- `082.conv.txt`: usuário e senha da API Só Marcas e cabeçalho Basic com a mesma credencial (linhas 9-11 e 277) — segredo, não copiado.
- `083.conv.txt` (e 086): `api_key` e `secret_key` da Asia Import (linhas 5-6 e 1025-1026) — segredo, não copiado.
- 055/058/178, 065, 069/095/097/104, 071, 073/103, 075/092/102: sem segredo (055 só tem a URL base e o CNPJ do cliente).
- Também há nome, telefone e e-mail do técnico de suporte da API XBZ (060:172-175; 078:20-23) e nomes de pessoas (MEI) nas listas de empresas da XBZ (063, 065): não copiados.

Exclusões: nenhuma. A pasta do arquivo 178 tem o nome de uma pessoa; foi omitido na lista.

### G5

Segredos (valores não copiados):
- segredo em `164.json` (chave e segredo da API Asia Import nos parâmetros do nó HTTP), não copiado.
- segredo em `166.md` (chave e segredo da API Asia Import), não copiado.
- segredo em `167.txt` (chave da Asia Import e duas chaves coladas de WhatsApp), não copiado.
- segredo em `168.md` (chaves da API Asia, login e senha do portal Asia, URL de webhook do Bitrix24 com token), não copiado.
- segredo em `169.md` (chave e segredo da API Asia Import), não copiado.
- segredo em `172.md` (senha do portal Só Marcas, em texto e dentro do comando base64, e o token Basic), não copiado.
- segredo em `173.md` (token Basic da Só Marcas e credenciais), não copiado.
- segredo em `174.md` (usuário e senha da API Só Marcas), não copiado.
- segredo em `177.conv.txt` / `177.xlsx` (token da API XBZ junto do CNPJ da empresa), não copiado.

Os arquivos 163, 171 e 175 têm só exemplos genéricos de credencial, de manual de fornecedor, sem segredo real.

Exclusões: nenhuma. Não há documento pessoal ou jurídico. O 178 não foi lido porque é duplicata do 055, de outro grupo. Nomes de pessoas das fontes (contatos de fornecedor, analista e dono) não foram copiados.

### G6

- **Segredos:** nenhum valor de segredo encontrado. `072.conv.txt:319` e `070.conv.txt:249` trazem o webhook do Bitrix com `{token}` como marcador (sem token real). `072.conv.txt:320` traz o ID de app local do Bitrix (identificador, não segredo; não copiado para o manual).
- **Dados pessoais (lidos, não copiados):** 084, 089, 093, 099 trazem nomes, e-mails e IDs de colaboradores. 093 (aba Eventos e Eventos Recorrentes, l. 81-88, 115-116, 166-176) traz lembretes de contas pessoais da direção no calendário do Financeiro; tratados como pessoais e não registrados.
- **Excluídos:** nenhum.

### G7

- Segredos: nenhum nos 17 arquivos. Procurei token, segredo, senha, password e URL de webhook REST: nada. O 114 tem como título de campo a URL pública de um formulário CRM do Bitrix (SPA 1546). Não é credencial e não foi copiada.
- Excluídos: nenhum (não há documento pessoal ou jurídico).
- Dados pessoais: 057 traz IDs de usuário em "Criado Por" (1, 14, 26176). Não foram copiados nem ligados a nomes.

### G8

- `132.json`, `136.json`, `137.json` (`files (2).zip`): URL de webhook de entrada do Bitrix (`promobrindes.bitrix24.com.br/rest/1/<token>`) escrita nos nós HTTP — segredo nos 3 arquivos, não copiado.
- `135.md` (`files (2).zip`, "Passo 2: Buscar IDs dos Novos Campos"): comando `curl` com código de webhook de entrada junto ao domínio da Promo — segredo em 135.md, não copiado. O mesmo código aparece em `130.md:62` com o domínio de exemplo `example.bitrix24.com`; pode ser só o exemplo da documentação do Bitrix, mas foi tratado como segredo e não copiado.
- `133.md` e `134.md`: só espaços reservados (`local.XXXXXXXX.YYYYYYYY`, `SEU_CLIENT_SECRET`), sem segredo real.
- `123.md` (e variantes 121, 122, 124, 125): cita o id do projeto Supabase do Gifts e nomes de credenciais/variáveis (sem valores); nenhum valor de segredo copiado.
- Pessoas: os planos citam freelancers e um diretor pelo nome; nenhum nome foi levado para os achados.
- Excluídos: nenhum (não há documento pessoal ou jurídico no grupo).

### G9

- **Segredos (valor não copiado):**
  - segredo em `142.html` (URL de webhook de entrada do Bitrix com token, usuário 1), não copiado
  - segredo em `145.md` (o mesmo webhook, 2 vezes), não copiado
  - segredo em `150.md` (o mesmo webhook), não copiado
  - segredo em `152.md` (o mesmo webhook; seção "OAuth Tokens (válidos)"), não copiado
  - segredo em `156.md` (o mesmo webhook, 3 vezes; client id, client secret, access token e refresh token do aplicativo OAuth local), não copiado
  - segredo em `159.conv.txt` / `159.xlsx` aba "Credenciais" (client id, início de access e refresh token, webhook), não copiado
  - O token do webhook é o mesmo nos 9 lugares (comparado por contagem, sem exibir). É o webhook "permanente" do usuário 1; se ainda estiver ativo, deve ser rotacionado (fica para o dono/TI decidir).
- **Excluídos:**
  - `153.json` (OAUTH_TOKENS_BACKUP.json) — segredo; conteúdo não aberto.
  - `155.json` — lido só por estrutura; os módulos grandes são respostas cruas da API com dados de clientes, contatos e usuários (nomes, e-mails); não abertos.
  - Nomes de pessoas citados em 138–140 (coordenação de Artes, designer, TI) não foram transcritos.
