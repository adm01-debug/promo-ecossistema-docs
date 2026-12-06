# ORGANOGRAMA — Promo Brindes (departamentos → cargos → pessoas → sistema principal)

> Base para a linha do tempo por colaborador do Manual do Ecossistema.
> Montado em 06/12/2026 a partir do servidor `\\192.168.1.200\Gestão` (só leitura), do código do DP V3 (via dossiê `Departamento_Pessoal_V3.md`) e dos demais dossiês desta pasta.
> **Atenção:** não existe um organograma "2026" com nomes. A estrutura 2026 (departamentos e cargos) existe em planilhas; os **nomes de pessoas** só existem no retrato de **set/2024** (e numa planilha de jun/2023). Os nomes abaixo são do retrato de 2024: **NÃO VERIFICADO para 2026**. Nenhum dado pessoal além de primeiro nome + departamento foi copiado (sem CPF, sem salário).

---

## 0. Resumo em 8 linhas

1. A empresa tem **2 polos**: **Rio Verde (RV)** = escritório (Comercial, Artes, Compras, Logística, Financeiro, RH/DP, TI, Controladoria) e **São Paulo (SP)** = fábrica/operação (Expedição, Triagem/Estoque, Gravação, Manuseio e Embalagem). Fonte: `PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx`, abas POLOS e DEPARTAMENTOS.
2. A taxonomia oficial mais nova tem **23 grupos de trabalho** (planilha `Departamentos - Promo Brindes.xlsx`, versão 2026 em `00 - ENTRADA\Para Revisar\-- 00 - 2026\Material - Gabriel - Lindezo\`).
3. Os cargos de 2026 estão em `Cargos e Funções - Promo Brindes.xlsx` (32 cargos) e no **Plano de Cargos e Salários 2026** (níveis Jr/Pl/Sr + CBO), este só preenchido para Comercial, Compras, Financeiro, DP, RH e Importação — os arquivos de Artes, Estoque e Triagem, Expedição e Logística, Gravação e Manuseio são **cópias não preenchidas do modelo do Financeiro**.
4. A produção de SP tem quadro próprio de 2025 (36 cargos, `00 - Cargos - Produção - São Paulo - 2025.xlsx`), muito mais detalhado em Gravação (técnico por técnica) e Manuseio (seladora, shrink).
5. Em set/2024 eram **23 pessoas em RV** e **28 em SP** (51 no total). Headcount por cargo: 2022 → 2023 → 2024 (Vendedor 3 → 5 → 10; Expedição 5 → 6 → 8).
6. **Nenhum sistema é hoje a fonte única de colaboradores/cargos.** O DP V3 tem departamentos/cargos de **demonstração** (Diretoria, Marketing, Atendimento… com centros de custo fictícios), não os reais; Task Gifts, Sentinela, Visão, Hello, Zapp, Champions e Fuxico têm cadastro/login próprio (ver §6).
7. O "sistema principal" de cada cargo abaixo segue a **arquitetura aprovada pelo dono** (Champions no centro; Bitrix24 a aposentar). Na prática de 2024–2026 quase todos os cargos de RV trabalham no **Bitrix24** (ver `BITRIX24-LINHA-DO-TEMPO.md`).
8. Diretriz de time comercial (2026): **5 times de 2 Closers + 1 SDR; 1 Designer atende 2 times** (fonte: `09_Rotina - Departamento Pessoal - 2026.xlsx`, citada no dossiê do DP V3 §A.3).

---

## 1. Polos

| Polo | Sigla | Departamentos (2024) | Pessoas (set/2024) | Fonte |
|---|---|---|---|---|
| Rio Verde (GO) | RV | Comercial, Compras, Logística, Financeiro, RH – Departamento Pessoal, Artes, TI (+ Controladoria, Gestão de Processos, Inovação e Melhorias, Limpeza no organograma RV) | 23 | `Gestão\Organograma\PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx` (aba DEPARTAMENTOS); `Organograma - Promo Brindes - Rio Verde.xlsx` (aba GERAL) |
| São Paulo (SP) | SP | Expedição, Manuseio e Embalagens, Triagem, Gravação (Fast Gravações) (+ Limpeza) | 28 | idem; `Organograma - Promo Brindes - São Paulo.xlsx` (aba GERAL) |

Base de todos os caminhos de servidor deste documento: `\\192.168.1.200\Gestão\40 - SISTEMAS\Visão\Gestão\` (salvo indicação). A pasta "Organograma e Processos 2026" é nome de pasta; o conteúdo é de 2023–2025.

---

## 2. Departamentos oficiais (taxonomia 2026) e função

Fonte: `\\192.168.1.200\Gestão\00 - ENTRADA\Para Revisar\-- 00 - 2026\Material - Gabriel - Lindezo\Departamentos - Promo Brindes.xlsx` (aba DEPARTAMENTOS, colunas "DEPARTAMENTOS (GRUPOS DE TRABALHO) | PRINCIPAL FUNÇÃO"). A versão anterior (ago/2025, 17 departamentos) está em `Organograma e Processos 2026\Departamentos - Promo Brindes.xlsx`.

| # | Departamento (grupo de trabalho) | Principal função (texto da planilha, resumido) | Polo |
|---|---|---|---|
| 1 | Comercial – Closer (Gestor de Carteira) | Fazer orçamentos e fechar negócios com clientes ativos | RV |
| 2 | Comercial – Inteligência de Dados (Seleção e Cadastro do Cliente Ideal) | Analisar bases de empresas, selecionar e cadastrar no CRM as que encaixam no cliente ideal | RV |
| 3 | Comercial – SDR (Prospecção Ativa) | Prospectar clientes pré-selecionados e cadastrados no CRM | RV |
| 4 | Artes – Criação (Design) | Criar layouts e propostas (orçamentos com imagem) | RV |
| 5 | Artes – Fechamento de Ordem de Serviço | Criar O.S. detalhada (produto + personalização) | RV |
| 6 | Compras | Comprar produtos/serviços para revenda e insumos para consumo | RV |
| 7 | Compras – Logística | Cotar frete e acompanhar o transporte até o recebimento | RV |
| 8 | Estoque e Triagem | Armazenar, avaliar defeitos de fabricação (triagem), logística interna | SP |
| 9 | Expedição – Recebimento | Receber volumes de fornecedores e conferir | SP |
| 10 | Expedição – Saída | Contar, encaixotar e despachar mercadoria de clientes | SP |
| 11 | Financeiro – Controladoria | Auditar 1:1 todas as saídas e entradas; achar falhas/fraudes | RV |
| 12 | Financeiro – Contas a Pagar | Pagar fornecedores, contas recorrentes e colaboradores | RV |
| 13 | Financeiro – Faturamento e Contas a Receber | NF de remessa e de faturamento, boletos, cobrança, agendar pagamentos com clientes | RV |
| 14 | Gravação (Personalização) | Gravar produtos (serigrafia, tampografia, laser etc.); cada técnica tem um ou mais "studios" | SP |
| 15 | Logística – Entrega ao Cliente | Cotar frete e acompanhar até o cliente receber | RV |
| 16 | Manuseio e Embalagem | Embalar e triar produtos personalizados pelo fabricante | SP |
| 17 | Marketing | Campanhas (e-mail, redes sociais) | RV (NÃO VERIFICADO — sem pessoa em 2024) |
| 18 | Departamento Pessoal | Ponto, folha, registro/desligamento com a contabilidade terceirizada | RV |
| 19 | RH – Gestão de Talentos | Recrutar e selecionar, avaliação de desempenho, motivação e saúde emocional | RV |
| 20 | Tecnologia e Sistemas | Manter telefone, internet, câmeras e computadores nas 2 sedes; gestão de usuários nos sistemas | RV |
| 21 | Manutenção | Manutenção preventiva e corretiva de máquinas e equipamentos | SP |
| 22 | Limpeza e Conservação | Limpeza predial, lanche e café da manhã | RV e SP |
| 23 | Importação | Prospectar/validar fornecedores no exterior, simular e acompanhar a importação | RV (NÃO VERIFICADO) |
| — | Contabilidade | "Futuro – Lucro Real" (não existe ainda) | — |

Departamentos **futuros a implementar** (planilha `\\192.168.1.200\Gestão\40 - SISTEMAS\Bitrix24\Projeto Bitrix 2026\000 - DEPARTAMENTOS - FUTUROS - IMPLEMENTAR.xlsx`): Importação, Confecção, Marketing, Gestão por Processos, Portal do Colaborador, Diretoria – Joaquim, Fiscal – Contabilidade, Modelagem, Agentes de IA, Jurídico, Fintech (Bluetech – gestão de cobranças). [PLANEJADO]

---

## 3. Organograma: departamento → cargos → pessoas → sistema principal

Legenda das fontes de cargo: **CF26** = `Cargos e Funções - Promo Brindes.xlsx` (2026, mesma pasta do §2; cópia idêntica em `40 - SISTEMAS\Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\10 - Material a Processar\`); **PCS26** = `40 - SISTEMAS\Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - <Depto>.xlsx`; **RCS** = `...\02 - Cargos e Salários - Promo Brindes\Relação - Cargos e Salários.xlsx`; **SP25** = `40 - SISTEMAS\Fast Gravações\Produção\Gestão da Produção SP 2025\00 - Cargos - Produção - São Paulo - 2025.xlsx`.
Legenda de pessoas: **ORG24** = organogramas RV/SP de set/2024 (`Gestão\Organograma\Organograma - Promo Brindes - {Rio Verde,São Paulo}.xlsx`); **T23** = `Gestão\Organograma\Time Promo Brindes - 2M.xlsx` (jun/2023, vagas "???" = em aberto); **BX** = aba "Nomes no Bitrix" de `40 - SISTEMAS\Departamento Pessoal\RH\Avulsos 2023\Listagem de Colaboradores e Cargos.xlsx`.
Coluna "Sistema principal (alvo)": o sistema próprio que deve ser a ferramenta diária do cargo segundo a arquitetura aprovada (memória `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`) e os dossiês desta pasta; "Hoje" = onde o trabalho acontece de fato (Bitrix24 até a aposentadoria).

### 3.1 Diretoria

| Cargo | Fonte | Pessoas (retrato) | Sistema principal (alvo) | Observação |
|---|---|---|---|---|
| Diretor Geral (CEO; a planilha escreve "Seo") | CF26, RCS | Joaquim (BX: "Diretor Administrativo"; ORG24: "Inovação e Melhorias") | **Nenhum painel de diretoria existe.** O Visão V2 NÃO é painel de gestão (é videomonitoramento com IA — `Visao_V2.md`); indicadores de venda ficam no Champions (`BIGestor`) e de dinheiro no Promo Finance | Autoriza pedidos com prazo curto e envio de amostras (`PROCESSOS E ESTRUTURA…xlsx`, aba TAREFAS – COMERCIAL). Painel de diretoria = decisão do dono em aberto |
| Diretor(a) Financeiro | CF26 ("Diretora – Financeiro"), PCS26 Financeiro (ocupante: Danila) | Danila (ORG24: Controladoria) | **Promo Finance V2** | Aprova crédito e pagamentos a fornecedor |

### 3.2 Comercial (RV)

| Cargo | Níveis / CBO (PCS26) | Fonte | Pessoas (retrato) | Sistema principal (alvo) | Secundários | Etapa do fluxo |
|---|---|---|---|---|---|---|
| Comercial – Closer / **Executivo de Vendas (Closer)** (Gestor de Carteira) | 2.1–2.3 (Jr/Pl/Sr) · CBO 5211-05 | CF26, PCS26 Comercial, RCS | ORG24 "Gestão de Clientes": Sirlei, Henrique, Letícia, Andrielle, Gabryelle, Danyelle, Vanessa (BX: Letícia, Sirlei, Henrique = "Gestor(a) de Contas") | **Promo Champions V2.1** (dono do pedido: orçamento → pedido → acompanhamento → pós-venda, metas, comissão) | Promo Gifts V4 (monta o orçamento), Zapp Web V2 (WhatsApp/e-mail), Promo Design (pede layout), Hello V3 (voz — sem integração), Fuxico (rastreio de e-mail no Gmail) | Orçamento → aprovação → pedido → pós-venda |
| Comercial – **SDR** / Assistente de Vendas – SDR (Prospecção Ativa) | 1.1–1.3 · CBO 3541-25 · "auxilia 2 Closers" | CF26, PCS26, RCS | ORG24 "SDR": Róger, Guilherme | **Promo Champions V2.1** (papel `sdr`, cadências) | SINGU V2, Sales Machine V1 (prospecção), Hello V3 (discador) | Prospecção → passa lead ao Closer |
| Comercial – **LDR** | — | RCS | — | Promo Champions (papel `ldr`) / Promo Lux | — | Pré-prospecção (NÃO VERIFICADO o escopo exato) |
| Comercial – **Inteligência de Dados** (Seleção e cadastro do cliente ideal) | — (sem PCS) | §2 #2; T23 "Prospecção – Inteligência" | T23: Emy | **Promo Lux V2** e **SINGU V2** (captação/enriquecimento de empresas e contatos) | Sales Machine V1 | Antes do SDR: monta a base de clientes ideais |
| Coordenador de Vendas (Closer) – "Comercial (Full)" | 3.1–3.3 · CBO 1423-20 | PCS26 | NÃO VERIFICADO (a autorização de prazo curto cita "Vanessa ou Joaquim") | **Promo Champions V2.1** (papel gestor/manager, BIGestor) | Promo Gifts (aprova desconto: supervisor/coordenador) | Supervisão do time; aprovação de descontos |

Headcount "Vendedor": 3 (2022) → 5 (2023) → 10 (2024); "Prospecção – Apresentação (Pré-venda)": 0 → 1 → 4; "Prospecção – Cadastro": 1 → 1 → 2 (`Listagem de Colaboradores e Cargos.xlsx`, abas 2022/2023/2024). Meta de faturamento mensal registrada: 600 (2023) e 1000 (2024) — unidade não informada (provável R$ mil), NÃO VERIFICADO.

### 3.3 Artes (RV)

| Cargo | Fonte | Pessoas (retrato) | Sistema principal (alvo) | Etapa |
|---|---|---|---|---|
| Coordenador – Criação (Design) | CF26, RCS | NÃO VERIFICADO | **Promo Design V2** (criação/mockup; aprova tecnicamente o layout — RACI "Aprovação Técnica R/A") | Orçamento: layout |
| Designer | CF26, RCS | ORG24 "Artes – Criação": Heloísa, Emy, Camile | **Promo Design V2** | Orçamento: layout/mockup |
| Coordenador – Fechamento de Arquivos (Arte Final) | CF26, RCS | ORG24 "Fechamento de Arquivos": Matheus (T23: "Arte Final 01") | **Promo Design V2** (fechamento da O.S.) | Pós-pedido: O.S. |
| Arte Final (arte-finalista) | T23 (Arte Final 01–04) | T23: Matheus, Heloíza | **Promo Design V2** | O.S. |

PCS26 de Artes: arquivo existe, mas é cópia do modelo do Financeiro (não preenchido). Headcount "Arte Final": 1 → 2 → 3 (2022–2024).

### 3.4 Compras e Logística (RV)

| Cargo | Níveis / CBO (PCS26) | Fonte | Pessoas (retrato) | Sistema principal (alvo) | Etapa |
|---|---|---|---|---|---|
| Coordenador – Compras | Jr/Pl/Sr · CBO 3542-10 | CF26, PCS26, RCS | NÃO VERIFICADO | **Promo Supply V2** | Compra + acompanhamento de produção no fornecedor |
| Analista de Compras (Comprador) | Pl/Sr · CBO 3542-05 | PCS26; CF26 ("Analista de Compras 01/02") | ORG24: Ana Júlia | **Promo Supply V2** | Compra |
| Assistente Administrativo – Compras | Jr/Pl/Sr · CBO 4110-10 | PCS26; RCS ("Assistente – Compras") | — | Promo Supply V2 | Compra |
| Auxiliar Administrativo – Compras | CBO 4110-05 | PCS26 | — | Promo Supply V2 | Compra |
| Assistente – Compras – Logística | — | RCS | — | **Loggi Flow V2** (cotação de frete inbound) | Logística de entrada |
| Coordenador – Logística | — | CF26, RCS | ORG24 "Logística": Andressa (T23 "Logística 01": Adrielly; BX: Danyelle "Logística/Compras") | **Loggi Flow V2** (frete) + **Lalamove V2** (última milha) | Cotar frete, coleta, entrega ao cliente |

Headcount "Compras": 1 → 1 → 2; "Logística": 1 → 1 → 1 (2022–2024). Tarefa diária da Logística em 2024: "Alimentar planilha – Cotação de Fretes" (`PROCESSOS E ESTRUTURA…xlsx`, aba TAREFAS – LOGÍSTICA).

### 3.5 Financeiro e Controladoria (RV)

| Cargo | Níveis / CBO (PCS26 Financeiro) | Fonte | Pessoas (retrato) | Sistema principal (alvo) | Etapa |
|---|---|---|---|---|---|
| Diretor(a) – Financeiro | — | CF26, PCS26 | Danila | Promo Finance V2 | Crédito, autorização de pagamentos |
| Coordenador – Financeiro | Jr/Pl/Sr · CBO 4101-05 | PCS26 | — | Promo Finance V2 | — |
| Analista Administrativo Financeiro | Jr/Pl/Sr · CBO 2521-05 | PCS26 | — | Promo Finance V2 | — |
| Assistente Administrativo Financeiro | Jr/Pl/Sr · CBO 4110-10 | PCS26 | — | Promo Finance V2 | — |
| Auxiliar Administrativo Financeiro | CBO 4110-05 | PCS26 | — | Promo Finance V2 | — |
| Financeiro – Contas a Receber e Faturamento | — | CF26, RCS | ORG24 "Financeiro": Andriele; T23 "Contas a Receber": vaga | **Promo Finance V2** (+ Bling para NF-e) | Análise de crédito, boleto, NF, cobrança |
| Contas a Pagar | — | T23 | T23: Náudia (BX: Náudia "Financeiro") | Promo Finance V2 | Pagar fornecedor (só com autorização) |
| Controladoria (auditoria 1:1) | — | §2 #11; ORG24 | ORG24 "Controladoria": Danila | Promo Finance V2 (conciliação/anomalias) | Auditoria |

Rotina diária 2024 do Financeiro (`PROCESSOS E ESTRUTURA…xlsx`, aba TAREFAS – FINANCEIRO): emitir NF e boletos, baixar boletos pagos e transferências, conferir extratos, conciliação de entradas/saídas, lançar vendas na planilha mensal, conferir boletos de transporte (2ª-feira), pagar contas da semana na 2ª-feira, controle de empréstimos e vales.

### 3.6 Pessoas: DP e RH (RV)

| Cargo | Níveis / CBO (PCS26) | Fonte | Pessoas (retrato) | Sistema principal (alvo) |
|---|---|---|---|---|
| Coordenador – Departamento Pessoal | — | CF26 | — | **Departamento Pessoal V3** |
| Analista de DP (Analista de folha de pagamento) | Jr/Pl/Sr · CBO 4131-05 | PCS26 DP | — | Departamento Pessoal V3 |
| Assistente (Auxiliar) de DP | Jr/Pl/Sr · CBO 4110-30 | PCS26 DP; RCS ("Auxiliar – Departamento Pessoal") | ORG24 "RH – Capital Humano": Náudia | Departamento Pessoal V3 |
| Coordenador – RH – Melhores Talentos | Jr/Pl/Sr (PCS26 RH, sem CBO) | CF26, PCS26 RH | — | **Match** (recrutamento) — conflito: o DP V3 também tem `/recrutamento` real (ver `Match.md` §8) |
| Analista de RH | Jr/Pl/Sr · CBO 2524-05 | PCS26 RH | — | DP V3 / Match / Multiplixe V2 (treinamento) |
| Assistente de RH | Jr/Pl/Sr | PCS26 RH | — | idem |

### 3.7 Tecnologia, Processos e Inovação (RV)

| Cargo | Fonte | Pessoas (retrato) | Sistema principal (alvo) |
|---|---|---|---|
| Coordenador – Suporte e TI | CF26, RCS | ORG24 "Tecnologias": Abner (T23 "TI e Processos") | Infra (VPS, Vercel, Supabase), **Fator X V2** (agentes IA); recebe relatórios do **Sentinela** (monitoramento de colaboradores — `Sentinela_V2.md`) |
| Gestão de Processos | ORG24; T23 "TI e Processos" | Gabriel | NÃO VERIFICADO (Bitrix24 até hoje; pasta `Bitrix24\Projeto Bitrix 2026\000 - Tarefas - Gabriel - Top Bitrix`) |
| Inovação e Melhorias | ORG24 | Joaquim | Todos (dono/arquiteto dos sistemas) |
| Manutenção do Site / TI | `Listagem…xlsx` (1 → 2 → 2); T23 "Manutenção Site" (vaga) | — | Site Promo Brindes / Brindes Web |

### 3.8 Operação São Paulo — Estoque e Triagem

| Cargo | Fonte | Qtde (SP25) | Pessoas (ORG24) | Sistema principal (alvo) |
|---|---|---|---|---|
| Coordenador – Estoque e Triagem | CF26, RCS, SP25 | 1 | Thaís ("Triagem – Coordenação") | **Estoki V2** (WMS: recebimento, triagem, posições) |
| Especialista – Triagem | SP25 | 3 | Sandra, Laysla ("Triagem – Geral") | Estoki V2 |
| Analista – Controle de Qualidade | CF26 | — | — | Estoki V2 |
| Estoquista ("só o estoquista guarda/retira nos porta-pallets") | CF26, RCS, SP25 | 1 | — | Estoki V2 |

### 3.9 Operação São Paulo — Expedição

| Cargo | Fonte | Qtde (SP25) | Pessoas (ORG24) | Sistema principal (alvo) |
|---|---|---|---|---|
| Coordenador – Expedição (CF26 separa "Entrada" e "Saída") | CF26, RCS, SP25 | 1 | Wesley ("Expedição – Coordenação") | **Estoki V2** (conferência de recebimento e expedição) + **Loggi Flow V2** (despacho) |
| Auxiliar Geral – Expedição (recebimento primário, contagem, envio) | SP25 | 3 | Roberto, Lucas | Estoki V2 |
| Ajudante de Carga e Descarga | CF26, RCS | — | — | Estoki V2 |

Headcount "Expedição": 5 → 6 → 8 (2022–2024).

### 3.10 Operação São Paulo — Gravação (Fast Gravações)

| Cargo | Fonte | Qtde (SP25) | Pessoas (ORG24) | Sistema principal (alvo) |
|---|---|---|---|---|
| Coordenador – Gravação | CF26, RCS, SP25 | 1 | Leandro ("Gravação (Fast) – Coordenação") | **Fast Gravações V2** (jobs, máquinas/studios, operadores, TPM) |
| Líder de Setor – Serigrafia / Tampografia / Laser / Aplicação (DTF, Sublimação, Decalque); Líder – Impressão | SP25 | 1 cada | — | Fast Gravações V2 |
| Técnico – Serigrafia | CF26, RCS, SP25 | 4 | — | Fast Gravações V2 |
| Técnico – Tampografia | CF26, RCS, SP25 | 2 | — | Fast Gravações V2 |
| Técnico – Laser ("opera a máquina de gravação a laser") | CF26, RCS, SP25 | 3 | — | Fast Gravações V2 |
| Técnico – Aplicação (DTF, Sublimação, Decalque) | SP25 | 3 | — | Fast Gravações V2 |
| Técnico – Prensa Térmica | SP25 | 3 | — | Fast Gravações V2 |
| Técnico – Hot Stamping; Impressão Digital UV; Impressão DTF Têxtil; Impressão DTF UV; Sublimação de Canecas; Forno de Decalque; Gravação de Telas e Clichês; Corte e Refile | SP25 | 1 cada | — | Fast Gravações V2 |
| Ajudante de Serigrafia / Tampografia / Laser | CF26, RCS | — | — | Fast Gravações V2 |
| Auxiliar Geral – Gravação | SP25 | 4 | ORG24 "Gravação – Geral": Priscila, Elizeu, Isaque | Fast Gravações V2 |
| Transporte Interno – Gravação | SP25 | 1 | — | Fast Gravações V2 |

### 3.11 Operação São Paulo — Manuseio e Embalagem

| Cargo | Fonte | Qtde (SP25) | Pessoas (ORG24) | Sistema principal (alvo) |
|---|---|---|---|---|
| Coordenador – Manuseio e Embalagem | CF26, RCS, SP25 | 1 | Ana, Renata (02) ("Manuseio – Coordenação") | **Fast Gravações V2** (painel de embalagem/kiosk — segundo o relatório de 15/08/2026; NÃO VERIFICADO no código por este agente) |
| Líder de Setor – Manuseio | SP25 | 1 | — | idem |
| Operador – Seladora | SP25 | 4 | — | idem |
| Operador – Shrink | SP25 | 4 | — | idem |
| Embalador a Mão / Auxiliar Geral – Manuseio | CF26, RCS, SP25 | 8 | ORG24 "Manuseio – Geral" (14): Ana Cássia, Ana Paula, Bruna, Delaine, Denis, Fabiana, Giselia, Gisely, Karina, Lais, Luciana, Raphael, Raquel, Renata (01) | idem |
| Transporte Interno – Manuseio | SP25 | 1 | — | idem |

### 3.12 Apoio

| Cargo | Fonte | Pessoas (ORG24) | Sistema |
|---|---|---|---|
| Auxiliar de Limpeza / Auxiliar Geral – Copa, Limpeza e Conservação | CF26, RCS, SP25 | RV: Ivone · SP: Tânia | Nenhum (esperado) |
| Especialista – Manutenção de Máquinas e Equipamentos (depto "a definir") | SP25 | — | Fast Gravações V2 (TPM só das máquinas de gravação) |
| Técnico – Costura (depto Confecção e Costura — futuro) | SP25 | — | Nenhum |
| Auxiliar – Importação | PCS26 Importação · CBO 4110-45 | — | Nenhum dedicado (Promo Gifts só faz ingestão de catálogo Asia; Promo Supply cobre sourcing) |

---

## 4. Quem faz o quê no orçamento (RACI oficial v1.4, nov/2025)

Fonte: `Gestão\Resíduos a Processar 2025\Processo_de_Orçamento_e_Criação_de_artes_e_Pedido.pdf`, Anexo B (pág. 34) e §2 "Atores Envolvidos". R = executa, A = aprova, C = consultado, I = informado.

| Atividade | Executivo de Vendas (Closer) | Coordenador de Criação de Artes | Designer | Financeiro | Cliente |
|---|---|---|---|---|---|
| Solicitação de orçamento | R/A | I | I | – | C |
| Inserir dados no sistema (hoje Bitrix24) | R/A | – | – | – | I |
| Solicitar layout | R/A | I | I | – | – |
| Elaborar layout | I | I | R/A | – | – |
| Aprovação técnica | I | R/A | I | – | – |
| Aprovação comercial | R/A | I | I | – | – |
| Correção de layout | I | C | R/A | – | – |
| Aprovar layout final | I | I | I | – | R/A |
| Negociar valores | R/A | – | – | – | R |
| Validar dados cadastrais | R/A | – | – | – | R |
| Análise de cadastro (crédito) | C | – | – | R/A | I |
| Emitir pedido de venda | R/A | – | – | I | I |

O mesmo documento atribui ao Executivo de Vendas: desagrupar o negócio em pedidos individuais por item, validar e mover os pedidos para Compras, emitir/enviar o pedido de venda e acompanhar todos os pedidos do negócio até a conclusão. O Coordenador de Criação define o tempo de criação (padrão 15 min) e o motivo de reprovação. Motivos de reprovação financeira: cliente novo sem histórico, restrição de crédito, valor alto para primeiro negócio, cadastro incompleto, setor de alto risco.

Regras comerciais de 2024 (`PROCESSOS E ESTRUTURA…xlsx`, aba TAREFAS – COMERCIAL): prazo padrão de entrega 21 a 30 dias; pedido com prazo curto precisa de autorização da direção; envio de amostra só com aprovação do Diretor; pós-venda após a entrega; Comercial acompanha prazos junto a Compras e Logística.

---

## 5. Campos de cadastro de colaborador previstos (para o sistema de Pessoas)

Fonte: `\\192.168.1.200\Gestão\40 - SISTEMAS\Bitrix24\Projeto Bitrix 2026\00 - Campos - Criar - Departamentos\Campos - Criar - Departamentos - Tarefas - Piepeline.xlsx`, linhas "DEPARTAMENTO PESSOAL". Úteis para a linha do tempo por colaborador:
- Contratação: pessoa gestora (seleção), **departamento**, **time**, **cargo**, centro de custo, vínculo (CLT / PJ / estágio), categoria, data de admissão, período de experiência (30+60 / 45+45 / 15+75), jornada, horas mensais, termos e contratos.
- **Nível de cargo** Júnior / Pleno / Sênior (1, 2, 3); **líder direto** (busca colaborador já cadastrado — "a quem se reporta"); status (em admissão / em atividade).
- **Histórico/trajetória na empresa**: data de início + cargo (+ remuneração) e cada alteração de cargo ao longo do tempo — é exatamente o dado que a linha do tempo por colaborador precisa. [PLANEJADO]
- Férias (saldo, período, status, data-limite de aprovação), formação, benefícios.

---

## 6. Onde cada sistema guarda "colaborador / cargo / departamento" hoje (divergências)

| Sistema | Cadastro de pessoas | Departamentos/cargos | Lê do DP V3? | Fonte |
|---|---|---|---|---|
| Departamento Pessoal V3 | `colaboradores` (16 em 01/12/2026) | 11 departamentos e 14 cargos **de demonstração** (Diretoria CC-001, Administrativo, Marketing, Atendimento, Produção→Tecnologia…; cargos "Diretor Presidente", "Vendedor Interno", "Motorista"…), sem vínculo cargo→departamento e sem gestor. **Não refletem a Promo real** | — (é a fonte pretendida) | `Departamento_Pessoal_V3.md` §3.5 |
| People Hub V2 | próprio | seed genérico (Engenharia, Produto, Design…) | não; tem a única `public-api` de leitura de pessoas | `People_Hub_V2.md` |
| Task Gifts V2 | `profiles`, `departments` (Tecnologia, Vendas, Marketing, RH), `positions` | próprios | **não** | `Task_Gifts_V2.md` |
| Sentinela V2 | `employees` (cargo e departamento em texto livre) | texto livre | só um espelho (`sync-fonte-externa`, view `vw_colaboradores_completo`) criado em 06/12, **sem cron**; espelho não ligado a `employees` | `Sentinela_V2.md` |
| Visão V2 | `registered_persons` (department/role texto livre) | texto livre | **não** | `Visao_V2.md` |
| Hello V3 | usuários/departamentos importados do **Bitrix24** | Bitrix | não (HE-03 "não iniciado") | `Hello_V3.md` |
| Fuxico V2 | login próprio (admin/user) | — | não | `Fuxico_V2.md` |
| Zapp Web V2 | `profiles.job_title` livre; papéis admin/supervisor/agent | — | não | `Zapp_Web_V2.md` |
| Promo Champions V2.1 | `salesperson_role` (closer, sdr, ldr, gestor) | — | NÃO VERIFICADO | `Promo_Champions_V2.1.md` |
| Fator X V2 | regra escrita "colaborador e cargo vêm do DP V3" | — | [PLANEJADO] — rotina não existe | `Fator_X_V2/AGENTS.md:122-126` (via dossiê DP) |

Conclusão: **o organograma real (§2–§3) não está em nenhum sistema.** Para a linha do tempo por colaborador funcionar, a estrutura do §2/§3 precisa ser carregada no DP V3 (departamentos reais, cargos do PCS26/SP25 com nível e CBO, polo, líder direto) e os demais sistemas precisam ler dele (webhook `colaborador.criado` já existe no DP, sem assinantes; ou portar a `public-api` do People Hub).

---

## 7. Mapa cargo → sistema principal → etapa do fluxo (resumo para a linha do tempo)

| Etapa do fluxo (pedido-a-entrega) | Cargo que executa | Departamento / polo | Sistema principal (alvo) | Hoje |
|---|---|---|---|---|
| Seleção e cadastro de cliente ideal | Inteligência de Dados / LDR | Comercial / RV | Promo Lux V2, SINGU V2 | Bitrix24 + planilhas |
| Prospecção ativa | SDR (Assistente de Vendas) | Comercial / RV | Promo Champions (cadências), Sales Machine, Hello | Bitrix24 |
| Atendimento e orçamento | Closer (Executivo de Vendas) | Comercial / RV | Promo Gifts V4 (orçamento) + Champions (dono) + Zapp V2 | Bitrix24 (negócio) |
| Layout/mockup | Designer + Coordenador de Criação | Artes / RV | Promo Design V2 | Bitrix24 |
| Análise de crédito | Financeiro (Contas a Receber) / coordenadora financeira (Danila; no Bitrix: Diretora - Financeiro) | Financeiro / RV | Promo Finance V2 | Bitrix24 + planilha |
| Pedido de venda e desagrupamento | Closer | Comercial / RV | Promo Champions V2.1 | Bitrix24 |
| Fechamento de O.S. | Coordenador de Fechamento de Arquivos / Arte Final | Artes / RV | Promo Design V2 | Bitrix24 |
| Compra e acompanhamento no fornecedor | Comprador / Coordenador de Compras | Compras / RV | Promo Supply V2 | Bitrix24 + planilhas |
| Pagamento ao fornecedor | Contas a Pagar (com autorização da Diretoria Financeira) | Financeiro / RV | Promo Finance V2 | planilha/banco |
| Frete de entrada (fornecedor → SP) | Compras – Logística / Coordenador de Logística | Compras-Logística / RV | Loggi Flow V2, Lalamove V2 | planilha "Cotação de Fretes" |
| Recebimento | Coordenador de Expedição (Entrada), Auxiliar de Expedição | Expedição / SP | Estoki V2 | Bitrix24/planilha |
| Triagem e estoque | Coordenador e Especialistas de Triagem, Estoquista | Estoque e Triagem / SP | Estoki V2 | Bitrix24 |
| Gravação | Coordenador, Líderes e Técnicos de Gravação | Gravação / SP | Fast Gravações V2 | Bitrix24/planilha |
| Manuseio e embalagem | Coordenador, Operadores de Seladora/Shrink, Embaladores | Manuseio / SP | Fast Gravações V2 (NÃO VERIFICADO) | papel/planilha |
| Faturamento (NF) e boleto | Financeiro – Faturamento e Contas a Receber | Financeiro / RV | Promo Finance V2 (+ Bling) | Bling/planilha |
| Cotação de frete de saída e despacho | Coordenador de Logística; Coordenador de Expedição (Saída) | Logística / RV; Expedição / SP | Loggi Flow V2, Lalamove V2, Estoki V2 | planilha |
| Cobrança de atrasados | Financeiro – Contas a Receber | Financeiro / RV | Promo Finance V2 | planilha |
| Pós-venda | Closer | Comercial / RV | Promo Champions V2.1 + Zapp V2 | Bitrix24/WhatsApp |
| Admissão, ponto, folha, desligamento | DP (Assistente/Analista) | DP / RV | Departamento Pessoal V3 | contabilidade terceirizada + planilhas |
| Recrutamento e seleção | RH (Coordenador de Talentos, Analista) | RH / RV | Match **ou** DP V3 (decisão pendente) | — |
| Treinamento | RH + gestores | RH / RV | Multiplixe V2 | — |
| Monitoramento de colaboradores (PC/celular) | TI + Direção | TI / RV | Sentinela V2 | n8n + Bitrix (V1, fev/2026) |
| Videomonitoramento (câmeras) | TI + Direção | TI | Visão V2 (20,7% pronto) | — |

Sistemas **sem cargo dono definido** (LEIA-ME do servidor "a preencher"): Visão V2, Task Gifts V2, Sentinela V2, Hello V3, Fuxico V2, Match.

---

## 8. NÃO VERIFICADO / lacunas deste organograma

- **Pessoas em 2026**: não há organograma nominal de 2026 no servidor. Nomes são de set/2024 (ORG24), jun/2023 (T23) e da lista "Nomes no Bitrix" (2023). Admissões e desligamentos posteriores não foram verificados (os documentos de funcionários do RH não foram abertos, por regra do dono). Pastas `Bitrix24\Projeto Bitrix 2026\000 - Tarefas - {Arthur, Gabriel - Top Bitrix, Gabriel Ex, Hernanne}` sugerem pessoas atuando no projeto Bitrix 2026 — papel NÃO VERIFICADO.
- **Quem coordena** Comercial, Compras, Logística, Artes, DP e RH em 2026: NÃO VERIFICADO (CF26 lista os cargos de coordenação sem ocupante).
- **PCS 2026** sem conteúdo para Artes, Estoque e Triagem, Expedição e Logística, Gravação e Manuseio (arquivos são cópias do modelo do Financeiro).
- `Organograma - Abril 2025.pdf` (pastas `Bitrix24\Vision360` e `Bitrix24\Projeto Bitrix 2026\44 - Material a Processar`) **não é da Promo**: é o organograma geral da Petrobras (material de referência).
- Marketing e Importação: departamentos oficiais sem pessoa identificada.
- Hierarquia formal (quem reporta a quem) só existe em diretriz: coordenações reportam à direção; 5 times de 2 Closers + 1 SDR; 1 Designer para 2 times (citado do `09_Rotina - Departamento Pessoal - 2026.xlsx` pelo dossiê do DP; não reaberto aqui).
- "Sistema principal (alvo)" segue a arquitetura aprovada e o relatório "Departamentos × Sistemas" de 15/08/2026 (`~/Acervo-IA/projetos-claude/Adm01/DEPARTAMENTOS E SISTEMAS - PROMO BRINDES/docs/relatorio-departamentos-promo-brindes.md`); o uso real de cada sistema por cada cargo não foi medido.

---

## 9. Fontes consultadas

Servidor (cópias locais em `~/projetos/_tmp/claude/manual/ps/copias/org/`; listagens em `ps/org-ls.out` e `ps/ls40-filtrado.out`):
- `\\192.168.1.200\Gestão\00 - ENTRADA\Para Revisar\-- 00 - 2026\Material - Gabriel - Lindezo\Cargos e Funções - Promo Brindes.xlsx`, `Departamentos - Promo Brindes.xlsx`, `Departamentos - Bitrix24.xlsx` (só glossário)
- `\\192.168.1.200\Gestão\40 - SISTEMAS\Visão\Gestão\Organograma\` — `Organograma - Promo Brindes - Rio Verde.xlsx`, `Organograma - Promo Brindes - São Paulo.xlsx` (set/2024), `PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx` (set/2024), `Time Promo Brindes - 2M.xlsx` (jun/2023), `Listagem de Colaboradores.xlsx` (mai/2024; usados só nome e polo)
- `\\192.168.1.200\Gestão\40 - SISTEMAS\Visão\Gestão\Organograma e Processos 2026\` — `Departamentos - Promo Brindes.xlsx` (ago/2025), `Campos - Pedido - O.S..xlsx`, `Tarefas Bitrix - Automação.xlsx`
- `\\192.168.1.200\Gestão\40 - SISTEMAS\Visão\Gestão\Resíduos a Processar 2025\Processo_de_Orçamento_e_Criação_de_artes_e_Pedido.pdf` (v1.4, RACI) — cópia em `ps/copias/visao/047_*.pdf`
- `\\192.168.1.200\Gestão\40 - SISTEMAS\Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\*.xlsx` e `Relação - Cargos e Salários.xlsx` (lidos sem valores de salário)
- `\\192.168.1.200\Gestão\40 - SISTEMAS\Departamento Pessoal\RH\Avulsos 2023\Listagem de Colaboradores e Cargos.xlsx` (contagem por cargo 2022–2024 e aba "Nomes no Bitrix")
- `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Gestão da Produção SP 2025\00 - Cargos - Produção - São Paulo - 2025.xlsx`
- `\\192.168.1.200\Gestão\40 - SISTEMAS\Bitrix24\Projeto Bitrix 2026\000 - DEPARTAMENTOS - FUTUROS - IMPLEMENTAR.xlsx`, `00 - Campos - Criar - Departamentos\Campos - Criar - Departamentos - Tarefas - Piepeline.xlsx`, `44 - Material a Processar\Organograma - Abril 2025.pdf`

Acervo e dossiês:
- `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md` (arquitetura aprovada)
- `~/Acervo-IA/projetos-claude/Adm01/DEPARTAMENTOS E SISTEMAS - PROMO BRINDES/` (PROJETO.md e relatório v3 de 15/08/2026)
- Dossiês nesta pasta: `Departamento_Pessoal_V3.md` (§3.5 departamentos/cargos do código), `People_Hub_V2.md`, `Task_Gifts_V2.md`, `Sentinela_V2.md`, `Visao_V2.md`, `Hello_V3.md`, `Fuxico_V2.md`, `Match.md`, `Promo_Champions_V2.1.md`, `Promo_Gifts_V4.md`, `Promo_Lux_V2.md`, `Zapp_Web_V2.md`, `Promo_Design_V2.md`, `Estoki_V2.md`, `Loggi_Flow_V2.md`, `Lalamove_V2.md`, `Multiplixe_V2.md`, `Fator_X_V2.md`, `Sales_Machine_V1.md`
