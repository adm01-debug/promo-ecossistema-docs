# ANEXO — COBERTURA DAS FONTES (prova do que foi lido para o manual)

Este anexo diz, fonte por fonte, **o que foi lido para escrever e validar o manual, o que foi lido só em parte e o que não foi lido, com o motivo**. Escrito em 06/12/2026 a partir das seções "Fontes lidas" das validações V1 a V6, das seções "Fontes" dos dossiês, do inventário do servidor e da contagem das pastas do Acervo-IA. Nenhum segredo nem dado pessoal foi copiado para cá.

**Como ler as três colunas:**
- **Lido integralmente** — o arquivo, a lista ou a resposta da consulta foi lido inteiro.
- **Lido por amostra ou busca** — lido em parte: trechos, listagem de nomes, busca por palavra ou uma amostra.
- **Não lido (motivo)** — não foi aberto. O motivo está escrito; "sem motivo de negócio" quer dizer que a fonte não fala do processo da empresa.

**Limite desta contagem:** "citado" foi medido de forma automática, procurando o nome de cada arquivo no texto do manual, dos dossiês e das validações. Nomes genéricos (README, LEIA-ME, index) foram ignorados para não contar acerto falso. O número serve como indicador, não como lista de leitura conferida item a item.

---

## 1. Resumo em uma tabela

| Fonte | Tamanho | Lido integralmente | Lido por amostra ou busca | Não lido (motivo) |
|---|---|---|---|---|
| Manual 1.0 (`MANUAL-ECOSSISTEMA-PROMO-BRINDES.md`) | 4.177 linhas | Inteiro, pela validação V3 | Trechos por parte em V1, V2, V4, V5, V6 | — |
| Dossiês (`~/projetos/_docs/ECOSSISTEMA/sistemas/` e `anexos/`) | 32 + 3 arquivos | Os 35 foram escritos para o manual; cada um tem a própria lista de fontes (§3) | V1–V6 conferiram trechos | — |
| Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS` — documentos de planejamento | **2.018 documentos** | 84 copiados e lidos pela V6 + cerca de 466 arquivos copiados para os dossiês | **518 de 2.018 lidos ou citados (26%)**; nomes de todos vistos por listagem | **1.500 não lidos** (§4.3), retrato da v1.1. Na v1.2 as coberturas COB-C1 a C4 leram 1.718 documentos dessas pastas (§9) |
| Servidor — pastas excluídas de propósito | 35.776 documentos em `90 - Código - Versões Antigas`, mais `_Credenciais`, `04 - Dados`, documentos pessoais de RH e arquivos operacionais | — | Só nomes | Excluídas de propósito (§4.4) |
| Acervo-IA — decisões do dono (`claude-planos-00-README.md`) | 360 linhas | §4, §7 e §7.3 (linhas 74–114 e 224–338) | Restante por busca | — |
| Acervo-IA — `sistemas/` | 35 páginas | — | 30 citadas por dossiês | 5 (§5.1), retrato da v1.1. Lidas depois pela COB-C6 e pela C7 (§9) |
| Acervo-IA — `assuntos/` | 29 pastas + 2 listas | 9 páginas lidas pela V5 | — | 20 pastas + 2 listas (§5.2), retrato da v1.1. Todas percorridas pela COB-C6 (b) (§9) |
| Acervo-IA — `projetos-claude/` | 357 projetos em 6 contas | ~100 projetos lidos (PROJETO.md e docs/) | — | ~255 (§5.3), retrato da v1.1. Percorridos pela COB-C5 (Ti01), pela COB-C6 (a) (demais contas) e pela C7 (os 29 projetos com nome de sistema e os planos 01, 03 e 04), §9.4 |
| Acervo-IA — conversas, memórias, NotebookLM, sessões | 8.825 conversas; 817 memórias; 22 cadernos | Cerca de 60–80 conversas, ~25 memórias e 3 cadernos | Busca no índice `acervo.sqlite` | O resto (§5.4–5.7) |
| Backups crus (`~/Agentes de Inteligência Artificial - BackUps`) | 137 GB | — | 3 notas do NotebookLM, só para confirmar | O resto: é a origem do Acervo, que já foi lido no lugar dele (§5.8) |
| **(v1.0–1.2, superado pelas linhas v1.3 abaixo)** Bitrix24 ao vivo | 124 SPAs, 27 departamentos, 170 BizProc | Lista das 124 SPAs, dos 27 departamentos e dos 170 BizProc | Etapas de ~40 SPAs; 13 BizProc do Orçamento por dentro | Robôs de etapa do Orçamento: a API não mostra (§6) |
| **(v1.0–1.2, superado pelas linhas v1.3 abaixo)** n8n ao vivo | 253 fluxos (135 ativos) | **11 fluxos nó a nó** | 253 pela lista; execuções de 80 dos 135 ativos | 242 não abertos por dentro (§7) |
| **v1.3 — n8n nó a nó** (N1–N5) | 305 fluxos | **305** (todos; conferência id a id no N5 §7) | — | Execuções antes de 04/12 ~17h (o n8n não guarda); 55 ativos invisíveis ao conector para execução (§10.2) |
| **v1.3 — Bitrix pela API** (B1–B3) | 128 entidades, 456 funis, 2.366 campos, 170 BizProc, tarefas, telefonia | Inventário inteiro; 170 BizProc decodificados | Contagens (não dados de cliente) | Gatilhos/robôs de aplicativo e eventos de saída: a credencial não lê (§10.2) |
| **v1.3 — Bitrix pelas telas** | 458 funis | **457** funis, 3.227 etapas, 230 modelos de etapa, 42 listas, permissões do CRM e de 23 seções de automação | — | 1 funil (SPA 2280, automação não habilitada); Drive, grupos e lista de administradores (§10.2) |
| **v1.3 — conversas com IA** (K1–K6) | 67.734 itens (com sobreposição) | ≈1.890 | ≈1.050 em parte; ≈16.000 agrupados + ≈23.800 por script | ≈320 + duplicatas (§10.2) |
| **Coberturas da v1.2** (COB-C1 a COB-C6): servidor (4 fatias) e Acervo-IA (Ti01, Adm01, Ti02, Ti10, Joaquim995, Aquarella, `assuntos/`, NotebookLM, linha do tempo, memórias Adm01) | Servidor: 1.718 documentos nas 4 fatias; Acervo: 1.195 + 546 + 243 + 24 + 285 arquivos e 11.440 itens de `assuntos/` | Servidor: 641; Acervo Ti01: 651; Acervo C6: 250 (inclui o caderno `bitrix-2026` inteiro) | O restante de cada fatia, por estrutura, resumo ou falas do dono, com o motivo | Duplicatas, vazios, pessoais e credenciais, com motivo (§9.1); o que ainda ficou de fora está no §9.2 |
| Repositórios e bancos | 32 sistemas | Arquivos citados nos dossiês e em V1, V2, V4 | Buscas | Ver cada dossiê (§3) |

---

## 2. Validações V1 a V6 (o que cada validador leu)

Publicados em `fontes/` (na pasta de trabalho `~/projetos/_tmp/claude/manual/`, mesmo nome na subpasta `validacao`). Todas foram só leitura.

| Validação | Lido integralmente | Lido por amostra ou busca | Não lido (motivo) |
|---|---|---|---|
| **V1 — Comercial (P01–P19)**, §4 | Funções de integração de Gifts, Champions, Finance, Singu, Lux, Sales Machine, Hello, Zapp, Fuxico, sites (lista de arquivos em V1 §4) | Manual (linhas 1–380, 674–1206, 1291–1429, 2478–2850, 4016–4105); bancos Finance, Singu, Zapp e Sicoob só com SELECT; PRs pelo `gh` | Servidor e Acervo (não eram o escopo) |
| **V2 — Operação (P20–P45)**, §4 | Funções e migrations de Supply, Design, Finance, Champions, Fast, Loggi, Estoki | Manual (281–480, 548–740, 1432–2045, 4016–4145); anexo Bitrix §3.5–§3.14; bancos Supply, Finance e Lalamove só com SELECT | Servidor e Acervo (não eram o escopo) |
| **V3 — Consistência**, §5 | **Manual 1.0 inteiro (linhas 1–4177)** | Listas de `sistemas/` e `anexos/`; checagem automática de links; Bitrix ao vivo: `department.get` e `user.get` | Banco, n8n e servidor (não eram necessários) |
| **V4 — Dados**, §4 | `anexos/AUDITORIA-DUPLICACAO-DADOS.md`; `types.ts` de 23 repositórios; funções do Fator X, Gifts, Champions, Sentinela | Manual (1–44, 187–280, 2050–2125, 4105–4145); bancos Singu e Zapp (contagens); n8n `search_workflows("whatsapp")` | — |
| **V5 — Acervo**, §4 | README das decisões do dono (§4, §7, §7.3); ~40 projetos do Claude (PROJETO.md e docs/); 9 páginas de `assuntos/`; memórias de 15 áreas Ti01 e 4 Adm01; ~60 conversas | Índice `acervo.sqlite`; NotebookLM (4 cadernos); Bitrix `crm.type.list` | Ver §5 |
| **V6 — Servidor, Bitrix e n8n**, §4 | 84 documentos do servidor (74 + 10, convertidos em texto); 8 fluxos n8n nó a nó; lista dos 170 BizProc e das 124 SPAs | Etapas de ~40 SPAs; execuções do n8n; inventário das pastas que faltavam (`srv/ls-falta.out`) | `_Credenciais`, `04 - Dados`, RH pessoal, `90 - Código`, `Promo Supply\Compras` (3.165 arquivos operacionais), `Promo Supply\02`, `Promo Lux\02`, e os arquivos fora de assunto 021 e 052–054 |

---

## 3. Dossiês dos sistemas (cada um traz a própria lista de fontes)

Pasta `~/projetos/_docs/ECOSSISTEMA/sistemas/` (32 arquivos) e `anexos/` (3 arquivos). A última coluna diz onde está a lista completa de fontes do dossiê. "Sim" quer dizer que o dossiê cita pelo menos um caminho daquela fonte.

| Dossiê | Linhas | Cita servidor | Cita Acervo | Cita código do repositório | Lista de fontes |
|---|---|---|---|---|---|
| Brindes_Sicoob_V2 | 513 | Sim | Sim | Sim | §10, linha 507 |
| Brindes_Web_V1 | 191 | Sim | Sim | Sim | §10, linha 186 |
| Cerebro | 38 | Sim | Sim | Não | §5, linha 35 |
| Departamento_Pessoal_V3 | 660 | Sim | Sim | Sim | §10, linha 613 |
| Estoki_V2 | 981 | Sim | Sim | Sim | §10, linha 937 |
| Fast_Gravacoes_V2 | 542 | Sim | Sim | Sim | §10, linha 491 |
| Fator_X_V2 | 547 | Sim | Sim | Sim | §10, linha 486 |
| Fuxico_V2 | 338 | Sim | Sim | Sim | §10, linha 316 |
| Hello_V3 | 505 | Sim | Sim | Sim | §10, linha 468 |
| Ideias_de_Novos_Sistemas | 34 | Sim | Sim | Não | §5, linha 32 |
| Lalamove_V2 | 634 | Sim | Sim | Sim | §10, linha 600 |
| Loggi_Flow_V2 | 482 | Sim | Sim | Sim | §10, linha 451 |
| Match | 237 | Sim | Sim | Sim | §10, linha 232 |
| Multiplixe_V2 | 119 | Sim | Sim | Sim | §10, linha 114 |
| People_Hub_V2 | 338 | Sim | Sim | Sim | §10, linha 309 |
| Promo_Brindes_Premium_V1 | 90 | Sim | Sim | Sim | §10, linha 84 |
| Promo_Brindes_V1 | 150 | Sim | Sim | Sim | §10, linha 144 |
| Promo_Champions_V2.1 | 569 | Sim | Sim | Sim | §10, linha 545 |
| Promo_Design_V2 | 379 | Sim | Sim | Sim | §10, linha 355 |
| Promo_Finance_V2 | 550 | Sim | Sim | Sim | §10, linha 510 |
| Promo_Gifts_V4 | 824 | Sim | Sim | Sim | §10, linha 641 |
| Promo_Hub | 111 | Sim | Sim | Sim | §10, linha 108 |
| Promo_Lux_V2 | 305 | Sim | Sim | Sim | §10, linha 288 |
| Promo_Supply_V2 | 463 | Sim | Sim | Sim | §10, linha 429 |
| Sales_Machine_V1 | 190 | Sim | Sim | Sim | §10, linha 179 |
| Sentinela_V2 | 339 | Sim | Sim | Sim | §10, linha 331 |
| Singu_V2 | 616 | Sim | Sim | Sim | §10, linha 557 |
| Task_Gifts_V2 | 547 | Sim | Sim | Sim | §10, linha 503 |
| Tributus | 70 | Sim | Sim | Sim | §7, linha 67 |
| Visao_V2 | 693 | Sim | Sim | Sim | §10, linha 423 |
| Zapp_Web_V2 | 503 | Sim | Sim | Sim | §12, linha 479 |
| hermes-promo | 7 | Não | Não | Só o README | **Sem lista de fontes:** é só identificação; o dono mandou não trabalhar nesse repositório |
| anexos/AUDITORIA-DUPLICACAO-DADOS | 418 | Não | Não | Sim | §7, linha 409 |
| anexos/BITRIX24-LINHA-DO-TEMPO | 2.360 | Sim | Sim | Sim | §10, linha 777 |
| anexos/ORGANOGRAMA | 322 | Sim | Sim | Não | §9, linha 307 |

Cópias de trabalho que os dossiês leram estão em `~/projetos/_tmp/claude/manual/ps/copias/` (cerca de 466 arquivos de documentos e listagens, fora 2.365 arquivos de código copiados de Sentinela e Match) e as listagens das pastas em `ps/*-ls.out`.

---

## 4. Servidor de arquivos `\\192.168.1.200\Gestão\40 - SISTEMAS`

Inventário completo: `~/projetos/_tmp/claude/manual/ps/srv-inv.txt` (957.065 arquivos, todos os tipos). Inventário de documentos de 17 pastas: `ps/srv-docs.txt` (23.661). Pastas que faltavam no segundo: `srv/ls-falta.out` (não publicado; na pasta de trabalho, subpasta `validacao`).

### 4.1 O que conta como "documento de planejamento"

> **Versão 1.5:** estes números ficam como retrato da versão 1.1; o estado atual da leitura está no §9 (COB-C1 a COB-C6 e cobertura C7, §9.4).

Documento (`.md`, `.pdf`, `.docx`, `.xlsx`, `.txt`, `.csv`, `.xls`, `.doc`, `.pptx`) nas pastas de planejamento de cada sistema:
- `01 - Ideias e Requisitos`, `02 - Planos e Análises` e `03 - APIs e Integrações`;
- o `LEIA-ME` da raiz;
- e as pastas de processo: `Bitrix24\Projeto Bitrix 2026`, `Vision360` e `2022`; `Fast Gravações\Produção`; `Loggi Flow\Logística`; `Task Gifts\Material 2026`; `Visão\Gestão`.

Por essa regra existem **2.018 documentos de planejamento**. **518 (26%)** foram lidos ou citados no manual, nos dossiês ou nas validações. **1.500 não foram lidos.**

### 4.2 Por sistema

> **Versão 1.5:** esta tabela fica como retrato da versão 1.1; o estado atual da leitura está no §9 (COB-C1 a COB-C6 e cobertura C7, §9.4).

| Sistema | Documentos de planejamento | Lidos ou citados | Não lidos |
|---|---|---|---|
| Bitrix24 (projeto do portal) | 422 | 69 | 353 |
| Brindes Sicoob | 14 | 4 | 10 |
| Departamento Pessoal | 211 | 46 | 165 |
| Estoki | 17 | 17 | 0 |
| Fast Gravações | 111 | 22 | 89 |
| Fator X | 114 | 7 | 107 |
| Fuxico | 6 | 6 | 0 |
| Hello | 15 | 15 | 0 |
| Lalamove | 19 | 6 | 13 |
| Loggi Flow | 137 | 24 | 113 |
| Match | 10 | 10 | 0 |
| Multiplixe | 8 | 4 | 4 |
| Portal - Brindes Web | 1 | 1 | 0 |
| Promo Champions | 46 | 31 | 15 |
| Promo Design | 22 | 17 | 5 |
| Promo Finance | 63 | 25 | 38 |
| Promo Gifts | 64 | 8 | 56 |
| Promo Hub | 1 | 1 | 0 |
| Promo Lux | 38 | 5 | 33 |
| Promo Supply | 140 | 24 | 116 |
| Sales Machine | 1 | 1 | 0 |
| Sentinela | 7 | 7 | 0 |
| Singu | 36 | 20 | 16 |
| Site Promo Brindes (Porto) | 41 | 24 | 17 |
| Task Gifts | 15 | 4 | 11 |
| Visão | 432 | 110 | 322 |
| Zapp Web | 27 | 10 | 17 |
| **Total** | **2.018** | **518** | **1.500** |

### 4.3 Pastas de planejamento NÃO lidas (as maiores) e por quê

> **Versão 1.2:** as pastas desta tabela foram lidas arquivo por arquivo pelas coberturas COB-C1 a COB-C4 (§9.1). A tabela fica como retrato da versão 1.1.

| Pasta | Não lidos | O que tem (pelo nome das subpastas) | Por que não foi lida |
|---|---|---|---|
| `Visão\Gestão` | 322 | Organograma e Processos 2026, Infraestrutura do prédio SP, Rotinas e Processos, Gestão de Processos 2020, Tarefas e Metas 2024, Concorrentes | Lida só em parte (110 documentos, pelo dossiê Visão e pelo organograma). O resto ficou de fora por volume. **Lacuna**: "Rotinas e Processos" e "Organograma e Processos 2026" podem ter regras do dono |
| `Bitrix24\Projeto Bitrix 2026` | 173 | "44 - Material a Processar" (149) e modelos de tarefas | Material ainda não organizado pelo próprio dono. Os documentos centrais (HEFLO, prazos, pendências, motivos de transporte, segurança, cronologia) foram lidos |
| `Departamento Pessoal\01 - Ideias e Requisitos` | 165 | "Gestão Total - 5X1" (126), Cargos e Salários (32) | Cargos e salários têm dado pessoal. "Gestão Total 5X1": **lacuna**, não lida por volume |
| `Bitrix24\Vision360` | 154 | APIs (61), "Papel de cada ferramenta" (33), modelos de tarefas | Documentação de APIs de terceiros. "Papel de cada ferramenta": **lacuna** |
| `Fator X\01 - Ideias e Requisitos` | 107 | Agente de IA assistente dos colaboradores (105) | Lido pelo dossiê só por amostra; não trata do fluxo do pedido |
| `Promo Supply\03 - APIs e Integrações` | 100 | APIs de fornecedores (Spot, Só Marcas, XBZ, Asia) | Manuais técnicos de fornecedor; o dossiê Supply leu a listagem e os guias principais |
| `Loggi Flow\03 - APIs e Integrações` | 72 | APIs de transportadoras | Manuais técnicos de terceiros |
| `Fast Gravações\01 - Ideias e Requisitos` e `Produção` | 89 | Requisitos e planilhas de produção | Lido por amostra (22). **Lacuna** parcial |
| `Promo Lux\03` e `Promo Lux\02` | 33 + 3 | Apify, Chrome MCP, raspagem de fornecedores | Técnico. A V6 pulou o `02` por limite de escopo |
| `Promo Gifts\01` e `02` | 24 + 29 | Requisitos e planos do catálogo | Lido por amostra (8). **Lacuna** parcial |
| `Bitrix24\2022` | 25 | Listas do Salesforce de 2022 (cargos, bairros, religião, time de futebol…) | Sistema anterior ao Bitrix; não é processo atual |
| `Loggi Flow\Logística` | 19 | Abrangência de transportadoras, Mini DANFE, "Resíduos a Processar" (CT-e, embarques, planilhas de 2024–2025) | Material operacional solto. Os pipelines de logística que a V6 leu ficam em `Loggi Flow\01 - Ideias e Requisitos` (12 documentos) |

### 4.4 Pastas excluídas de propósito (não são planejamento)

| Pasta | Tamanho | Motivo |
|---|---|---|
| `90 - Código - Versões Antigas` (todos os sistemas) | 35.776 documentos (e centenas de milhares de arquivos de código) | Código antigo. O código atual foi lido direto nos repositórios |
| `_Credenciais` | — | Senhas e chaves. Não se abre |
| `04 - Dados` (onde existe) | — | Dados de clientes e colaboradores, não regras |
| Documentos pessoais de RH (`Departamento Pessoal\RH`: RH 2024, provas de recrutamento, contratações) | 760 (6 citados: só documentos de processo, como o onboarding) | Dado pessoal de colaboradores e candidatos |
| `Departamento Pessoal\Cópia V3 - Muri` | 2.096 | Cópia de código e `node_modules` do DP V3 |
| `Promo Supply\Compras` | 8.006 documentos pelo inventário (a V6 contou 3.165 arquivos, com outro critério) | Arquivo operacional: catálogos, listas de fornecedores, fotos de recebimento. Só os nomes foram vistos |
| `Promo Gifts\Produtos` | 2.398 | Fotos e fichas de produto (catálogo), não regra |
| `Promo Finance\Financeiro` | 1.118 | Boletos emitidos, extratos, acertos: dado financeiro |
| `Promo Champions\Comercial` | 998 | "BD Comercial" (dados de clientes) e resíduos a processar; só o regulamento de vendas foi lido (dossiê Champions) |
| `Promo Design\Marketing` | 245 | Imagens do site e de catálogos |
| `_Geral` | 3.995 | Código (`Claude + Bitrix24\Github`, 2.459), modelos de n8n de terceiros (213), cópia de memórias do Claude (517). Não lido como fonte de regra; partes aparecem nos dossiês por busca |

---

## 5. Acervo-IA (`~/Acervo-IA`)

O Acervo é derivado dos backups crus e foi regerado pelo próprio dono (`~/Acervo-IA/LEIAME.md`). Cada item foi classificado por IA em 03/12/2026 (28.546 itens). A **fonte de maior autoridade** usada no manual é o README das decisões do dono: `projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md`.

### 5.1 `sistemas/` (35 páginas, uma por sistema)

| Lido integralmente | Lido por amostra ou busca | Não lido (motivo) |
|---|---|---|
| — | **30 páginas** citadas pelos dossiês (o `LEIAME.md` de cada sistema serve de índice para conversas e projetos) | `promo-supply` (o dossiê Supply foi às fontes pelo README dos planos e pela página do Finance — **lacuna**); `evolution-api`, `hermes-fabrica`, `openclaw`, `glicount` (infraestrutura e ferramentas, não processo de negócio) |

### 5.2 `assuntos/` (29 pastas + 2 listas)

| Lido integralmente | Lido por amostra ou busca | Não lido (motivo) |
|---|---|---|
| 9 páginas, pela V5: gestao-empresa, vendas-atendimento, financeiro-fiscal, fornecedores, transportadoras, produtos-catalogo, rh-recrutamento, bitrix24, n8n | — | **prospeccao** e **marketing** (lidas na v1.2 pela COB-C6 parte B, §9.1; antes: **lacuna**: falam de captação e campanha, que tocam Lux, Singu e Sales Machine); juridico, email, whatsapp-terceiros (**lacuna** menor); agentes-prompts, computador, estudo-pesquisa, ferramentas-ia, ferramentas-rh, github-ci, google-planilhas, lovable, mcp, outro, pessoal, referencias-terceiros, supabase, teste-vazio, vps-infra (ferramentas, infraestrutura, pessoal ou sem conteúdo de negócio); `sem-classificacao.md` e `sistemas-fora-da-lista.md` (listas de sobra) |

### 5.3 `projetos-claude/` (357 projetos em 6 contas)

> **Versão 1.5:** esta tabela fica como retrato da versão 1.1; o estado atual da leitura está no §9 (COB-C1 a COB-C6 e cobertura C7, §9.4).

| Conta | Projetos | Lidos ou citados | Quase vazios (menos de 4 KB) | Não lido (motivo) |
|---|---|---|---|---|
| Ti01 | 219 | 78 (inclui os ~35 que a V5 abriu e achou vazios) | 83 | ~140: **lacuna** parcial; muitos são vazios, e o projeto principal (BITRIX 24 - MODELAGEM PROCESSOS) foi lido |
| Adm01 | 115 | 15 | 38 | ~100: **lacuna** parcial; a V5 escolheu pelo nome os de processo |
| Ti02 | 13 | 13 (todos vazios; COB-C6, v1.2) | 13 | — |
| Joaquim995 | 5 | 1 (só a lição de processo, sem nomes) | 2 | 4 pessoais |
| Aquarella | 4 | 4 (COB-C6, v1.2) | 2 | — **Não é outra empresa:** é uma conta auxiliar com projetos da Promo (Gifts V4, cooperativas do Singu, scripts de repositório, prompt de auditoria do GitHub), todos técnicos ou vazios |
| Ti10 | 1 | 0 | 0 | Só um prompt |

No projeto principal foram lidos: o README (§4, §7, §7.3), os planos 16, 18 e 20 (trechos), o 02 (busca) e, nesta versão, os planos 12 (n8n, itens N8-01 a N8-05) e 13 (Bitrix, itens BX-07 a BX-14) para as Partes 8 e 8-B. Os planos de execução E01–E17 e os planos 21–24 foram lidos só pelos dossiês que os citam.

### 5.4 Memórias (`memorias-claude/`, 817 arquivos)

| Lido integralmente | Lido por amostra ou busca | Não lido (motivo) |
|---|---|---|
| Ti01: 15 áreas (ecossistema-sistemas, bitrix24-spas, bitrix24-platform e as dos sistemas); Adm01: 3 áreas + `projects/SINGU/areas/singu-rodizio.md` (V5) | 23 caminhos de memória citados pelos dossiês (áreas e `projects/*/overview.md`) | A maior parte: a Ti01 tem 518 arquivos (12 áreas, 161 projetos) e a Adm01 285 (20 áreas, 83 projetos); as memórias de projeto foram abertas só quando um dossiê precisou (**lacuna** parcial). Aquarella e Ti10 (fora do escopo); obra-residencia, `people/`, vercel, e2e, evolution, hermes, zapp (pessoais ou técnicas) |

### 5.5 Conversas (`conversas/`, 8.825 arquivos)

| Provedor | Arquivos | Lido integralmente | Lido por busca | Não lido (motivo) |
|---|---|---|---|---|
| claude | 3.892 | 36 citadas por caminho (dossiês e validações) + ~38 listadas pela V5 (há sobreposição) | Índice `acervo.sqlite` | Restante: alcançado só por busca de palavra |
| gemini-web e gemini | 381 + 418 | ~17 (V5) e 12 citadas por caminho (há sobreposição) | Busca | Idem |
| chatgpt | 225 | 1 | Busca | Idem |
| codex-local, codex-nuvem, devin-local, devin-nuvem, hermes | 1.177 + 250 + 375 + 825 + 1.004 | 2 citadas | — | Sessões de agentes de código: o resultado delas está nos repositórios, que foram lidos direto |
| claude-code-local, claude-design, google-ai-mode, google-ai-studio, grok | 77 + 11 + 111 + 69 + 10 | — | — | Sem regra de negócio identificada; **não lido** |

### 5.6 Linha do tempo, NotebookLM e outras pastas

| Pasta | Lido integralmente | Lido por amostra ou busca | Não lido (motivo) |
|---|---|---|---|
| `LINHA-DO-TEMPO.md` e `linha-do-tempo/` (24 meses) | O índice `LINHA-DO-TEMPO.md` (V5: "é só um índice mensal, sem decisões") | — | Os 24 arquivos mensais: são listas do que foi criado em cada mês; o conteúdo foi alcançado pela busca |
| `projetos-notebooklm/` (22 cadernos) | Fontes de 3 cadernos de processo (manual de operações e compras; fluxos de trabalho; cópia de fluxos de trabalho) | estrutura-de-notebooks (sugestão de IA) | **bitrix-2026** (lido inteiro na v1.2 pela COB-C6 parte C, §9.1; antes: 4 arquivos, **lacuna**); guias de API de XBZ, Stricker e SPOT e cadernos de Bitrix e técnicas de venda (material de terceiros); 5 cadernos "untitled" (não abertos) |
| `claude-code-nuvem/` (5.238) | 3 sessões (aprovação de pedido; NF de simples remessa; criação do CLAUDE.md do Match) | — | Restante: sessões de código |
| `revisoes-codex/` e `revisoes-devin/` (5.647 + 5.171) | — | 2 PRs citados | Revisões de pull request: o código atual foi lido direto |
| `hermes-fabrica/` (10.975), `codex-subagentes/` (1.535), `reflexoes-claude/` (6), `projetos-gemini/` (15), `_antigos/` (625) | — | — | Fábrica de agentes e resumos automáticos; sem regra de negócio; **não lido** |

### 5.7 Segredos achados no Acervo (não copiados)

A V5 registrou segredos em `projetos-claude/Adm01/LALAMOVE - N8N - BITRIX24/PROJETO.md`, em `projetos-claude/Ti01/Solicitar Pedidos Importadoras/PROJETO.md` (chaves da SPOT) e nos arquivos de credenciais de `projetos-claude/Adm01/ASAAS - N8N - BITRIX24/docs/`. O próprio `LEIAME.md` do Acervo avisa que ele contém credenciais em texto puro.

### 5.8 Backups crus (`~/Agentes de Inteligência Artificial - BackUps`, 137 GB)

Pastas: Antropic - Claude, Devin, Gemini, Grok, Hermes e Open IA - GPT. São a **origem** do Acervo-IA (`~/Acervo-IA/LEIAME.md`: "Backups originais (intocados)"); o Acervo é a versão legível e com busca. Por isso o manual leu o Acervo, não os zips. Única leitura direta: 3 notas do NotebookLM no takeout do Gemini (Adm01), só para confirmar a V5. **O que só existe nos zips** (íntegra das chamadas de ferramenta, anexos e imagens de conversas): **não lido**.

---

## 6. Bitrix24 ao vivo (`promobrindes.bitrix24.com.br`)

> **Superado na versão 1.3:** o Bitrix foi relido por inteiro pela API (B1–B3) e pelas telas (457 funis, permissões). Os números e o que ficou de fora estão no §10. Esta seção fica como registro da v1.0–1.2.

Leitura feita pelo servidor `bitrix24-full-mcp-server`, só com métodos de consulta; na V6, por um script com trava contra métodos de escrita (`bx-leitura.sh`). Saídas em `bx/` (script e respostas cruas da API **não são publicados**: ficam na pasta de trabalho, subpasta `validacao`).

| Objeto | Total | Lido integralmente | Lido por amostra | Não lido (motivo) | Método |
|---|---|---|---|---|---|
| SPAs (kanbans) | **124** | Lista das 124, com nome e número | Funis e etapas de ~40 SPAs (121 funis registrados em `stages1.txt`/`stages2.txt` + as 22 SPAs de Gravação) | Funis e etapas das outras ~84 SPAs ao vivo: não relidos em 06/12. Valem os da auditoria de 27/11 (abaixo) | `crm.type.list`, `crm.category.list`, `crm.status.list` |
| Departamentos | **27** | Todos, com hierarquia e chefe | — | — | `department.get` |
| Usuários | 58 ativos | Nome, cargo e departamento | — | Dados pessoais além disso: não usados | `user.get {ACTIVE:true}` |
| BizProc (processos de negócio) | **170** | Lista dos 170 (número, nome, documento) | **13 do Orçamento lidos por dentro** (`quote-templates.json`), entre eles 4852, 4776, 4840, 4526/4528, 4504, 4530 | Os outros 157 por dentro: não abertos em 06/12 (a auditoria de 27/11 leu o designer de automação na tela) | `bizproc.workflow.template.list` |
| Robôs de etapa | README dos planos: "~200 robôs de etapa lidos na tela"; manual 8.1: "20 robôs de etapa em 14 funis" — contagens diferentes, não conferidas | — | — | **Os do Orçamento: SEM PROVA.** A API devolve lista vazia; só a tela do portal mostra | `bizproc.robot.list` (vazio), `crm.automation.trigger.list` (0 gatilhos) |
| Movimento de itens | — | Contagens de leads, negócios e orçamentos alterados desde 01/11 e itens das SPAs de processo | — | — | `crm.item.list`, `crm.deal.list`, `crm.lead.list` |
| Instâncias em andamento | — | — | Consulta feita pela V6 | — | `bizproc.workflow.instance.list` |

**Auditoria anterior usada como base (não refeita):** a auditoria SPA a SPA de 27/11/2026 (plano 24 do projeto do dono) leu por REST 124 SPAs, 452 funis, 3.263 etapas e 2.566 campos, e leu na tela 462 páginas do designer de automação (`anexos/BITRIX24-LINHA-DO-TEMPO.md` §0). O README dos planos fala em 456 funis e 169 processos: diferença pequena entre as duas contagens, não conferida.

---

## 7. n8n ao vivo (`n8n.atomicabr.com.br`)

> **Superado na versão 1.3:** o n8n tem **305 fluxos** (254 não arquivados, 51 arquivados), e **todos foram lidos nó a nó** pelos estudos N1–N5 (§10). Esta seção fica como registro da v1.0–1.2.

Leitura pelo conector oficial do n8n, só busca e leitura; nenhum fluxo foi editado nem executado.

| Objeto | Total | Lido integralmente (nó a nó) | Lido pela lista | Não lido (motivo) |
|---|---|---|---|---|
| Fluxos | **253** (135 ativos) | **11**: `[1] Financeiro - recebe ordem` (102 nós), `NFe Bling` (51), `Rodizio de Cliente` (9) — na versão 1.0; `Proposta Comercial PDF`, `Orçamento Comercial`, `GIFTS-STORE → Bitrix24`, `Cotação Automatica LOG` (51), `Agrupar Pedidos Expedição Saida`, `Aprovação Peça Piloto Grupo Bitrix`, `Classificar Grupo Produto`, `Cancelar Pedido XBZ via Bitrix24` — na V6 | **253** (nome, ativo/inativo, data de edição); a V4 buscou os fluxos com "whatsapp" | **242 não abertos por dentro**. O que cada um faz foi deduzido do nome; o manual marca isso na Parte 8-B |
| Execuções | Desde 04/12 às 17h (Brasília) | — | Execuções dos fluxos visíveis ao conector | **55 dos 135 ativos não são visíveis ao conector** (entre eles Lalamove, NF, Aprovação de Pedidos e VALE RH): execuções não lidas |
| Auditoria do dono (26/11) | 301 fluxos e 3.839 nós na época | Plano do n8n (`claude-planos-12-n8n.md`), itens N8-01 a N8-05, lido no Acervo | — | Não refeita ao vivo |

---

## 8. O que esta cobertura muda na leitura do manual

1. **Regras do dono** vêm em primeiro lugar do README dos planos (lido nas partes de decisão) e dos documentos do servidor efetivamente lidos (518 de 2.018). Onde o manual não tem prova, ele escreve **NÃO VERIFICADO**.
2. **Lacunas de leitura que podem esconder regras do dono** — **lidas na versão 1.2** pelas coberturas COB-C1 a COB-C6 (§9); o que ainda ficou de fora está no §9.2. A lista original era:
   - `Visão\Gestão` ("Rotinas e Processos", "Organograma e Processos 2026");
   - `Departamento Pessoal\01 - Ideias e Requisitos\04 - Gestão Total - 5X1`;
   - `Bitrix24\Vision360\Papel de Cada Ferramenta`;
   - o caderno NotebookLM `bitrix-2026`;
   - as páginas `assuntos/prospeccao` e `assuntos/marketing` do Acervo.
3. **Bitrix e n8n:** os números de estrutura (124 SPAs, 27 departamentos, 170 BizProc, 253 fluxos) foram lidos inteiros. O **conteúdo por dentro** foi lido só por amostra: ~40 SPAs, 13 BizProc e 11 fluxos. **Superado na v1.3:** os 305 fluxos do n8n foram lidos nó a nó (N1–N5) e o Bitrix foi relido pela API (B1–B3) e pelas telas (457 funis) — §10.

---

## 9. Leituras de cobertura da versão 1.2 (COB-C1 a COB-C6, 06/12/2026)

Na versão 1.2, seis leitores percorreram as maiores lacunas apontadas nos §4.3, §5.2, §5.6 e §8, arquivo por arquivo, e compararam cada um com o manual. Os relatórios completos, com a lista arquivo a arquivo, ficam na pasta de validação do manual (`fontes/COB-C1.md` a `COB-C6.md`, mais as partes `COB-C6-parteA` a `parteD`; as partes `c5-partes/H0` a `H10` não são publicadas e ficam só na pasta de trabalho). O que cada achado mudou no manual está nos capítulos, citado pelo código do achado (ex.: "COB-C5 C5-E1-03").

### 9.1 Números por fatia

Cada leitor contou com critério próprio (alguns incluíram material de terceiros e cópias). Por isso os totais abaixo **não se somam** aos 2.018 documentos do §4.2.

| Fatia | Total | Lido inteiro | Lido por estrutura ou busca | Duplicata | Excluído (motivo) | Outros |
|---|---|---|---|---|---|---|
| **COB-C1** — servidor, `Visão\Gestão` | 422 documentos (828 arquivos com imagens e mídia) | 185 | 129 (material de terceiros, listas só pelo cabeçalho, diagramas genéricos, versões antigas por comparação) | 89 | 19: 12 vazios, 4 travas do Excel, 1 lista pessoal do dono, 1 catálogo de concorrente com senha, 1 atalho | Não lidos: áudio `.wav`, 3 vídeos, ~340 imagens, zips |
| **COB-C2** — servidor, DP "Gestão Total 5X1" e "Cargos e Salários", Bitrix24 Vision360, Projeto Bitrix 2026 | 465 caminhos = 370 arquivos únicos | 167 | 162 (livros, e-books e manuais de terceiros) + 20 PDFs só imagem | 70 | 25 sem abrir (`Bitrix24\2022\Salesforce`: dados pessoais); 1 aberto e não usado (pessoal) | 15 já citados no manual; 5 ilegíveis (de terceiros) |
| **COB-C3** — servidor, planejamento de Fast, Gifts, Supply, Loggi e Lalamove | 426 | 167 | 100 (manuais de equipamento e software, análises técnicas de API, planilhas de catálogo) | 117 | 28: 12 instaladores de software, 11 arquivos de credenciais (não abertos), 4 temporários do Office, 1 inexistente | 14 vazios ou sem texto |
| **COB-C4** — servidor, planejamento de Finance, Champions, Design, Singu, Zapp, Task Gifts, Brindes Sicoob, Lux, site, Multiplixe e Fator X; processo e regra do Comercial e do Financeiro | 500 | 122 | 133 + 13 PDFs só imagem | 110 | 6 com segredo (não abertos); ≈2.452 em bloco, sem abrir (dados de clientes, boletos, extratos, acertos individuais, peças de marketing) | 109 já citados; 5 vazios; 3 não copiados |
| **COB-C5** — Acervo, conta Ti01: 141 projetos não lidos, planos E01–E17 e 02–24 do projeto principal, 148 memórias de projeto | 1.195 | 651 | 418 | 101 | 25 (credenciais e documentos pessoais) | 172 achados |
| **COB-C6 (a)** — Acervo, projetos Adm01, Ti02, Ti10, Joaquim995, Aquarella | 546 | 58 (+9 em trechos) | 351 + 68 PROJETO.md técnicos | — | 46: 5 de credenciais; 41 pessoais e jurídicos | 14 já lidos pela V5 |
| **COB-C6 (b)** — Acervo, `assuntos/` (todas as pastas) | 11.440 itens | 19 + os LEIAME de prospecção e marketing | 195 pelas falas do dono; 10.670 pelo resumo | — | 30 (pessoal, investigação de pessoa, processos com nomes) | 526 cobertos pelas partes (a) e (e) |
| **COB-C6 (c)** — NotebookLM | 243 | 18 (o caderno `bitrix-2026` inteiro) + 1 em trecho | 148 | 58 | — | 13 já lidos; 5 cadernos vazios |
| **COB-C6 (d)** — linha do tempo (24 meses) | 24 arquivos, 11.862 linhas | 5 meses linha a linha (+63 itens abertos) | 19 meses por filtro | — | 1 recusado (contrato pessoal) | — |
| **COB-C6 (e)** — memórias Adm01 | 285 | 150 | 125 | — | 10 | 4 já lidos |

Com isso ficaram cobertas as lacunas listadas no §4.3 (`Visão\Gestão`, "Gestão Total 5X1", Vision360 "Papel de cada ferramenta", "44 - Material a Processar", Fast/Gifts/Supply/Loggi/Lalamove por amostra), no §5.2 (prospecção e marketing), no §5.3 (projetos Ti01 e Adm01) e no §5.6 (caderno `bitrix-2026`).

### 9.2 O que ainda ficou de fora

> **Versão 1.5 (08/12/2026):** a cobertura C7 (§9.4) leu os projetos Ti01 com nome de sistema e os planos 01, 03 e 04. Ficam de fora só o áudio, os vídeos, imagens e zips e a base de conhecimento do Lovable. (C7, v1.5) Os diagramas de processo do servidor foram lidos depois, na cobertura C8 (§9.5). (C8, v1.5)
>
> **Versão 1.6 (08/12/2026):** os documentos dentro dos zips (backups dos agentes e servidor) foram lidos pela cobertura C9 (§9.6). Ficam de fora só as imagens e os vídeos (vistos pelo nome) e a base de conhecimento do Lovable. (C9, v1.6)
>
> **Versão 1.7 (08/12/2026):** as imagens e os vídeos de processo restantes do servidor foram lidos pela cobertura C10 (§9.7): 752 imagens únicas, uma a uma, e as 6 gravações da Promo sobre processo. Ficam de fora só: imagens e vídeos sem regra de processo, por natureza (catálogos de fornecedor, fotos e vídeos de produto, gravações de produção do Fast, marketing, fontes e ícones, código, sites e portal, contratos digitalizados, notas fiscais e documentos pessoais, base de clientes, obras e infraestrutura do prédio, instaladores, cursos e vídeos de terceiros, templates de n8n — lista no §9.7); 2 imagens não abertas por serem documento pessoal pelo nome do arquivo; e a base de conhecimento do Lovable. (C10, v1.7)

- ~~O áudio `Visão\Gestão\Avulsos 2025\Fluxos de Trabalho PromoBrindes.wav`~~ **transcrito na v1.5** (C7-C, 08/12/2026, transcrição local com faster-whisper `small`, sem envio a serviço externo): 7,6 min, 162 linhas em `fontes/C7-C-audio-fluxos.md`. É um resumo em forma de conversa gerado por IA (NotebookLM) a partir dos documentos de processo de 2024 (Artes, Compras, Tratamento, Expedição, Logística, Financeiro), já lidos pela COB-C1. Conferido fato a fato com o manual: redesenho de logo, Trello com cor por designer, nacional × importado, laser sem linhas sobrepostas, DTF UV em CMYK, prova em tamanho real, foto da primeira peça, QR nas caixas, Lalamove com checagem do motorista, ônibus e aéreo pelo Melhor Envio, retenção na SEFAZ e NF/etiqueta pelo Bling já estão no manual. Único complemento (C7-C-01): a decisão de mandar parcial ou esperar é da Gestão Administrativa **com o Financeiro** (Parte 3, regra "Pedido incompleto na hora de despachar").
- **Diagramas de processo do servidor lidos na v1.5** pela cobertura C8 (§9.5; `fontes/C8-1.md` a `C8-5.md`): 155 imagens abertas uma a uma. As imagens e vídeos de processo restantes foram lidos na v1.7 pela cobertura C10 (§9.7); continuam fora só os sem regra de processo, por natureza (lista no §9.7). Os zips foram abertos pela cobertura C9 (§9.6). (C8, v1.5; C9, v1.6; C10, v1.7)
- **Lidos na v1.5** pela cobertura C7 (§9.4; `fontes/C7-B.md`; antes, não abertos): cerca de 20 projetos da conta Ti01 com nome de sistema (29 pastas, 146 arquivos): SINGU, HELLO, MATCH, MULTIPLIXE, SENTINELA, LOGGI, ZAPP WEB, ESTOKI, TASK GIFTS, FAST GRAVA, MY PLACE, FINANCE HUB, Bitrix, GITHUB - PROMO BRINDES, Painel Financeiro, QDRANT, API - EVOLUTION API e os MCPs de Sentinela e Match.
- **Lidos na v1.5** pela cobertura C7 (§9.4; `fontes/C7-A.md`; antes, citados só pelo código): os planos 01, 03 e 04 do projeto principal, inteiros, conferidos com o código de 07–08/12/2026. Itens cortados dos planos de execução E01–E17: os de Champions, Supply e Gifts (CH-89/90, SU-44..50, GI-34) estão nesses três planos; os demais têm o texto completo nos planos 11, 13, 14 e 24, lidos pela COB-C5 (o 24 por estrutura).
- A base de conhecimento do Lovable (~1.834 memórias em 13/04/2026): nenhuma cópia foi achada no Acervo (NÃO VERIFICADO). Exportar antes de encerrar a conta (COB-C5 C5-IF-05).

**Cautela:** a cidade da sede que aparece nas memórias de IA (Curitiba, São Paulo, Goiânia) não serve de fonte. O manual usa Rio Verde (GO) e São Paulo (SP) (COB-C5 C5-ME-10).

### 9.3 Segredos achados em texto aberto — pendência de troca para o dono

Nenhum valor foi copiado. Abaixo só os caminhos. Toda chave, senha ou token que esteve num destes arquivos deve ser **trocada** e passar a morar só no cofre de segredos do serviço; o arquivo fica, sem o segredo (nada é apagado).

**Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\`:**
- `Bitrix24\Vision360\APIs\API Fornecedores\Asia Import\ASIA.txt`, `...\Spot\API\Spot.txt` e `...\XBZ\XBZ.txt` (COB-C2 C2-31).
- Loggi Flow, APIs de transportadoras: Total Express (`API Previsão de entrega e ocorrência - Final.pdf`); Braspress (`BRASPRESS_MCP_GUIA_RAPIDO.md`, `ANALISE_EXAUSTIVA_API_BRASPRESS.md`); MapBox (`MAPBOX_DOCUMENTO_DEFINITIVO.md`, `MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md`, `MapBox - Credenciais - Api.txt`); Melhor Envio (`MELHOR_ENVIO_REFERENCIA_TECNICA_DEFINITIVA.md`, com token da Cloudflare; `Melhor Envio - Credenciais - Api.txt`); Rodonaves (`Analise_Exaustiva_API_Rodonaves_Transportes.docx`, `RODONAVES_API_ANALISE_UNIFICADA.md`, `RODONAVES_MCP_DOCUMENTACAO_COMPLETA.md`) (COB-C3, parte D).
- Mais de 30 documentos comuns com chave das APIs de Asia Import, SPOT, XBZ e Só Marcas (COB-C3, parte C) e, no Gifts, `Promo Gifts\01 - Ideias e Requisitos\PROMPTS - CLAUDE - 03.docx` e `Promo Gifts\03 - APIs e Integrações\API - SUPABASE\CREDENCIAIS_ACESSO_COMPLETO.md` (e o `.pdf`) (COB-C3 C3-E-12).
- Arquivos de credencial não abertos: Promo Finance `Asaas -Credenciais - SandBox - Api.txt`; Zapp Web `Credenciais - Evolution Api.txt`, um `client_secret_….json` e `MapBox - Credenciais - Api.txt`; Promo Lux `MapBox - Credenciais - Api.txt` e `Credenciais - API - Cloudflare - Workers.txt`; estudos do Lux (Lusha, Chrome MCP, MapBox) (COB-C4 §1.3).

**Acervo-IA (`~/Acervo-IA/`):**
- Já registrados antes (§5.7): `projetos-claude/Adm01/LALAMOVE - N8N - BITRIX24/PROJETO.md`, `projetos-claude/Ti01/Solicitar Pedidos Importadoras/PROJETO.md`, `projetos-claude/Adm01/ASAAS - N8N - BITRIX24/docs/`.
- Conta Ti01 (COB-C5): GIFT STORE (chaves de SPOT, XBZ e do banco, inclusive a de serviço); `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/PROJETO.md`; os 15 PROJETO.md "MCP - SUPABASE - LOVABLE CLOUD - …" (chave da função `migrate-helper`); MCP - CLAUDE; PORTAINER (PROJETO e HANDOFFs); MCP - SUPABASE - SELF HOSTED; VS CODE - MCP - VPS; `LOVABLE - MCP/docs/ZAPP_WEB_Diagnostico_Webhook.docx`; `LalaMove via Bitrix24`; `LUX - INFO`; `RASPAGEM INSTAGRAM - AUTOMAÇÃO`; `XBZ - SCRAPING - IMAGENS/docs/*Credenciais.txt`; o glossário `systems-reference.md`. A chave da Evolution já é dada como comprometida nos próprios documentos (COB-C5 C5-LG-18).
- Conta Adm01 (COB-C6 parte A): `ANÁLISE - API - PHANTOMBUSTER/docs/` (9 arquivos), `Auditoria de Bancos/PROJETO.md`, `CLAUDE CODE - AJUSTES LOVABLE/docs/LOVABLE-SUPABASE-ACCESS-PLAYBOOK.md`, `DEPLOY OFICIAL - PROMO GIFTS/PROJETO.md`, `LUX - SCRAPING/PROJETO.md`, `MCP - SUPABASE - LOVABLE CLOUD - PROMO_FINANCE_V2/PROJETO.md`, `MCP - SUPABASE-LOVABLE CLOUD - DEPARTAMENTO_PESSOAL_V3/PROJETO.md`, `MURILO - DEV JUNIOR/PROJETO.md`, `SALESPRO - UNIFICAÇÃO/docs/` (2 prompts), `SUPABASE - FATOR X - V2 - SUPABASE - MCP/PROJETO.md`, `SUPABASE - TASK GIFTS - V2 - SUPABASE - MCP/docs/MCP-ENTREGA-eidsaqymo.md`, `SUPABASE - VISÃO - V2 - MCP/PROJETO.md`, `VPS - PROMO GIFTS/docs/` (2 playbooks), `ZAPP WEB V2 - INSTALAÇÃO/docs/PLANO_CORRECOES_ZAPP_WEB_V2_50_ETAPAS.md`.
- Memórias Adm01 (COB-C6 parte D): `projects/Auditoria de Bancos/` (index e overview), `projects/LALAMOVE - N8N - BITRIX24/overview.md`, `projects/LUX - SCRAPING/stack-and-endpoints.md`, `projects/MURILO - DEV JUNIOR/ways-of-working.md`, `projects/SUPABASE - VISÃO - V2 - MCP/overview.md`.
- Conversas (COB-C6 partes B e C): 12 conversas de mar–jul/2026 das contas Ti01 e Adm01 (análises de API, Instagram, Cresol, Lux, Google Places, Freeshop, Lusha, missão em 30 tarefas), a de 09/10/2026 sobre CNAE/CNPJá e a de 13/07/2026 sobre a competição de vendas no n8n. Lista completa em `COB-C6-parteB.md` §4 e `COB-C6-parteC.md`.

### 9.4 Cobertura C7 (v1.5, 08/12/2026)

Última lacuna de leitura do Acervo-IA (C7, v1.5). Dois leitores, só leitura, compararam cada arquivo com o manual 1.4 e com as coberturas anteriores. Relatórios completos: `fontes/C7-A.md` (planos 01, 03 e 04) e `fontes/C7-B.md` (projetos Ti01 com nome de sistema). Cada achado entrou no manual com a marca "(C7, v1.5)".

| Fatia | Total | Lido inteiro | Lido por estrutura ou busca | Duplicata | Excluído (motivo) | Outros |
|---|---|---|---|---|---|---|
| **C7-A** — planos 01 (Champions), 03 (Supply) e 04 (Gifts) do projeto principal | 3 arquivos (227 + 166 + 115 linhas) | 3 | 0 | 0 | 0 | 8 achados; itens dos planos conferidos com o código da `main` de 07–08/12/2026 (`fontes/C7-A.md` §4) |
| **C7-B** — 29 projetos Ti01 com nome de sistema | 146 arquivos | 35 (29 PROJETO.md + 6 documentos de negócio) | ~91 (auditorias, planos de etapas, specs, `.sql`, `.ts`, `.json`) | 20 cópias em 18 conjuntos | 0; 4 PROJETO.md com credencial em texto aberto, valores não copiados | 7 achados; 22 pastas sem nada novo |

**Segredos (não copiados):** `projetos-claude/Ti01/LOGGI FLOW V2 - MIGRATIONS/PROJETO.md`, `API - EVOLUTION API/PROJETO.md`, `MCP - SUPABASE - LOVABLE CLOUD - MATCH_V2/PROJETO.md` e `MCP - SUPABASE - LOVABLE CLOUD - SENTINELA_V2/PROJETO.md` (trocar, como no §9.3; FA-04).

**Achados e onde entraram:**
- **C7-A-01** — O que sai do Champions, o que fica e como retirar uma tela (CH-40..46) → dossiê Champions §2; catálogo, Champions, divergências.
- **C7-A-02** (CONTRADIÇÃO, corrigida) — a ponte Champions ↔ Bitrix24 não roda mais de hora em hora (cron retirado em 05/12/2026) → dossiê Champions §2, §3, §6.7, §8; catálogo; Partes 7 e 8; RB-193.
- **C7-A-03** — nenhum e-mail do Champions sai sem o remetente que o dono precisa escolher → dossiê Champions §6.6; catálogo; DD-126.
- **C7-A-04** — telas que gravam regras que nenhuma rotina lê (`/automacoes`, limites de contato) → dossiê Champions §3.1 e §8; catálogo.
- **C7-A-05** — regra de queda da IA (plano-D22) e chamadas diretas ao OpenRouter em Champions, Supply e Gifts → FA-23; Parte 7 (matriz); dossiê Champions §6.8.
- **C7-A-06** — repositórios públicos já decididos pelo dono em 26/11 (plano-D15) → FA-02; Parte 9.8 item 7; DD-105.
- **C7-A-07** (DIVERGÊNCIA HISTÓRICA + pergunta) — comissão na devolução e na nota de crédito → DD-21, DD-127, P44, RN-26, 10.3.2.
- **C7-A-08** — trava de qualidade do PDF da proposta no Gifts (`pdf-quality.yml`) → dossiê Gifts §3.6.
- **C7-B-01** (DIVERGÊNCIA HISTÓRICA) — "Hello" já foi um sistema de notificações omnichannel → catálogo, Hello V3 e Multiplixe V2; 10.3.2.
- **C7-B-02** — fluxo de admissão do modelo genérico HEFLO "Registro e Integração de Novo Empregado", escolhido e convertido pelo dono (RH, Infra, Telecom e TI em paralelo; origem corrigida em C8-1-01, C8, v1.5) → dossiê DP V3, `/admissoes`.
- **C7-B-03** — iniciativas de IA ARIA e Customer 360 na geração 1 do Cérebro → dossiê Cérebro §3.
- **C7-B-04** — lições da migração do Loggi Flow V2 (linhas sumidas, delta-sync) → Parte 2.6; Parte 9.4.
- **C7-B-05** — condição de troca do Painel Compras, competição de vendas e exclusão de NF sem log → catálogo, painéis da VPS.
- **C7-B-06** — terceira grafia da razão social → Parte 2.1 (empresas do grupo); DD-17.
- **C7-B-07** — Finance-Hub v2.0, terceiro código financeiro parado → catálogo, Promo Hub.

### 9.5 Cobertura C8 — diagramas de processo do servidor (v1.5, 08/12/2026)

Cinco leitores, só leitura, abriram cada imagem de processo copiada de `\\192.168.1.200\Gestão\40 - SISTEMAS\` e compararam com o manual e com as coberturas COB-C1 a COB-C4. Relatórios: `fontes/C8-1.md` a `fontes/C8-5.md`. Cada achado entrou no manual com a marca "(C8, v1.5)". (C8, v1.5)

**Critério de seleção:** imagem com nome que contém fluxo, processo, bpmn, organograma, mapa, jornada, kanban, funil, diagrama ou arquitetura. Foram 227 achadas; 155 depois de tirar duplicatas, fotos de produto, comprovantes e contratos. Cada número tem o caminho original no índice da leitura (`indice.tsv`, pasta de validação C8).

| Parte | Imagens | Lidas | Ilegíveis | Excluídas (dado pessoal) | Duplicatas | Achados |
|---|---|---|---|---|---|---|
| **C8-1** — Bitrix24, DP, Loggi Flow, Champions | 31 (001–031) | 31 | 0 | 7 (012, 013, 023, 024, 025, 030, 031) | 4 | 2 |
| **C8-2** — Champions, Comercial | 31 (032–062) | 31 | 0 | 0 | não contadas | 0 |
| **C8-3** — Champions, Design, Finance, Supply | 31 (063–093) | 31 | 0 | 4 (090–093) | 1 | 2 |
| **C8-4** — Supply, site, Visão | 31 (094–124) | 31 | 0 | 1 (096); 094 e 095 descritas só pelo modelo do formulário | 1 | 3 |
| **C8-5** — Visão, rotinas e processos 2023 | 31 (125–155) | 31 | 0 | 0 | 11 | 2 |
| **Total** | **155** | **155** | **0** | **12** | **17** (sem a C8-2) | **9** |

**Exclusões por dado pessoal:** telas de demonstração de software de terceiros com nome, telefone, placa ou endereço (C8-1) e folhas de aprovação de arte com dado de cliente (C8-3 e C8-4). Nenhuma foi descrita. **Resultado geral:** quase tudo é material de terceiros (modelos genéricos do HEFLO, infográficos de blog, demonstrações de software) ou BPMN de 2023 já lido em PDF (COB-C1; dossiê Visão §11).

**Achados e onde entraram:**
- **C8-1-01** (CONTRADIÇÃO, corrigida) — o fluxo de admissão do `/admissoes` é o modelo genérico do HEFLO "Registro e Integração de Novo Empregado", não desenho do dono → dossiê DP V3, `/admissoes`; §9.4 (C7-B-02).
- **C8-1-02** — regras do modelo de admissão que a conversão perdeu; prazos de 5 e 3 dias sem fonte → dossiê DP V3; Parte 4 (Departamento Pessoal); DD-130.
- **C8-3-01** (DIVERGÊNCIA HISTÓRICA) — em 2023 o Comprador pagava o fornecedor → P23; 10.3.2.
- **C8-3-02** (DIVERGÊNCIA HISTÓRICA) — em 2023 a importadora levava direto à gravação → P32b; DD-62; 10.3.2. P24 e P32b alinhados à DD-62.
- **C8-4-01** — o que o cliente confere na arte (telefone, endereço, texto, imagem) → P17.
- **C8-4-02** — cotação de pronta-entrega liso com um cartão por fornecedor; quem escolhe o vencedor → P21; DD-128.
- **C8-4-03** — mesmo assunto da C8-1-02 (cópia do BPMN em `Visão\Gestão\Departamentos\Material - Diversos\`) → junto da C8-1-02; DD-130.
- **C8-5-01** — parte boa de um lote com defeito: liberar ou segurar → P29, P31; DD-129.
- **C8-5-02** — mockup ou foto do catálogo, item a item, no PDF da proposta → P10.

### 9.6 Cobertura C9 — documentos dentro dos zips (v1.6)

Leitura só de leitura dos documentos guardados dentro de arquivos zip, em duas fatias. Relatórios publicados em `fontes/C9-A.md` (backups dos agentes) e `fontes/C9-B.md` (servidor). Cada achado entrou no manual com a marca "(C9, v1.6)". Pessoas só por cargo; nenhum segredo, nome de cliente ou valor de pedido copiado. (C9, v1.6)

**Backups dos agentes (C9-A):** 436 zips, com 22.616 documentos. Ficaram fora 1.920 documentos de plugins de terceiros e 570 de código (que já está em `~/projetos`). O resto já estava no Acervo-IA (conferido por conteúdo, por nome e por busca de texto); sobraram **180 documentos**, lidos na C9-A: 106 inteiros, 32 por estrutura (abas, cabeçalhos, contagens), 5 por `diff` com uma versão lida inteira, 35 duplicatas (md5 igual) e 2 excluídos por serem só credencial (não abertos). Achados: 26 (C9-A-01 a C9-A-26).

**Servidor (C9-B):** 4.428 zips em `\\192.168.1.200\Gestão\40 - SISTEMAS`. Ficaram fora por natureza (sem regra de processo ou com dado pessoal): 3.009 catálogos de fornecedor, cerca de 1.000 fotos de produto, versões antigas de código, fontes e gabaritos, a base comercial de clientes e documentos pessoais. **34 zips** com possível processo foram abertos: 773 documentos, dos quais 708 já estavam no Acervo-IA ou na C9-A; os **65 restantes** foram lidos na C9-B (18 inteiros, 47 por estrutura). Achados: 16 (C9-B-01 a C9-B-16).

**Segredos:** os zips trazem chaves e senhas de fornecedores (SPOT, XBZ, Só Marcas, Asia Import), da Lalamove, do serviço de geocodificação e webhooks do Bitrix; nenhum valor foi copiado. A troca segue a DD-23 (caminhos em `fontes/C9-A.md` §5 e `fontes/C9-B.md` §5).

**Achados e onde entraram:**
- **C9-A-01** — "Price" × "YourPrice" na API da SPOT (custo do Gifts) → P07, complementos.
- **C9-A-02** — estoque do fornecedor que não é firme (Stockout da SPOT, confiabilidade e ponta de estoque da XBZ) → P07, complementos; regra C5-ME-01 do Gifts (Parte 6).
- **C9-A-03** (decisão do dono) — preço promocional do fornecedor → P07, complementos; DD-131.
- **C9-A-04** — Só Marcas: preço para uma quantidade de referência; desconto por tiragem → P07, complementos; DD-134.
- **C9-A-05** (CONTRADIÇÃO, corrigida) — IPI da Só Marcas × padrão "IPI 0%" → regras de cadastro do Gifts (Parte 6, C5-ME-02); P07, complementos.
- **C9-A-06** — Asia Import: matriz em Joinville, estoque em SP à parte → P25; Parte 2.1 (unidade que fatura).
- **C9-A-07** (complemento + divergência histórica) — XBZ: um produto por pedido, recusa sem estoque, pedido em dobro → Parte 4.6 (trava do pedido automático); 10.3.2.
- **C9-A-08** — API da XBZ bloqueia servidor em nuvem (pista da cópia parada) → Parte 4.6 (Hoje).
- **C9-A-09** — variações além da cor (tamanho, gênero, pauta) → P07, complementos.
- **C9-A-10** (complemento + divergência histórica) — valores propostos para a alçada da compra → Parte 4.6; DD-135; 10.3.2.
- **C9-A-11** — tolerâncias da conferência pedido × recebimento × nota → Parte 5.13; DD-136.
- **C9-A-12** (complemento + divergência histórica) — pesos da nota do fornecedor → Parte 2 (nota do fornecedor); DD-137; 10.3.2.
- **C9-A-13** — origem da SPA 2194 (desenho V5; campos nunca criados) → anexo BITRIX24-AUTOMACOES-E-KANBANS (2194); anexo BITRIX24-LINHA-DO-TEMPO; 10.3.2.
- **C9-A-14** (DIVERGÊNCIA HISTÓRICA) — endereço e zonas genéricos do desenho V5 → DEC-10; 10.3.2.
- **C9-A-15** — LGPD do candidato caçado no Match → Parte 6, Match (top lacunas).
- **C9-A-16** (decisão do dono) — Convenia e migração para o DP V3 → DD-132; dossiê DP V3 §8.
- **C9-A-17** — feriados do Bitrix no padrão americano → anexo TAREFAS-KANBAN-CALENDARIO (feriados e horas úteis).
- **C9-A-18** (decisão do dono) — reserva de sala de reunião em nenhum sistema → Parte 6 (People Hub e My Place); DD-138.
- **C9-A-19** (DIVERGÊNCIA HISTÓRICA) — autonomia total de preço do vendedor em nov/2025 → P12; 10.3.2.
- **C9-A-20** — nomes e datas das SPAs apagadas em dez/2025 → anexo BITRIX24-LINHA-DO-TEMPO §2.3; anexo BITRIX24-AUTOMACOES-E-KANBANS §10.1.3.
- **C9-A-21** (CONTRADIÇÃO, corrigida) — o [SRV-065] é de 29/11/2025 → anexo BITRIX24-LINHA-DO-TEMPO §2.3 e §10; Parte 4 (Manutenção).
- **C9-A-22** (CONTRADIÇÃO, corrigida) — quem cria o item da Expedição é «Pedido Coletado» → dossiê Lalamove; Parte 7 (matriz); P27; anexo BITRIX24-LINHA-DO-TEMPO.
- **C9-A-23** (DIVERGÊNCIA HISTÓRICA) — plano 12 mandava editar o n8n → 8B.10.6, item 6.
- **C9-A-24** — gatilhos do banco "BrasilMarcas" que chamam o n8n → Parte 2 (banco BrasilMarcas); 8B.5 (Descobrir NCM).
- **C9-A-25** — 5 defeitos da fila de Artes no Bitrix → Parte 4.4 (critérios de aceite da fila do Design, RB-064).
- **C9-A-26** (DIVERGÊNCIA HISTÓRICA) — agentes de IA gravaram no Bitrix de produção em dez/2025 → anexo BITRIX24-LINHA-DO-TEMPO; 10.3.2.
- **C9-B-01** — como era a planilha de Ordens de Compra (2024–2025) → Parte 4.6 (depois da rotina diária de 2024).
- **C9-B-02** — volume real de compras por mês e parte de evento → Parte 4.6.
- **C9-B-03** — status antigos da OC e de-para para o kanban do Supply → Parte 4.6.
- **C9-B-04** (divergência histórica + complemento) — pedido de pagamento dentro da OC → Parte 5.13; 10.3.2.
- **C9-B-05** — sobra comprada de verdade (~+5% em 2024, ~+2% em 2025) → Parte 4.6 (quantidade a comprar).
- **C9-B-06** — prazos medidos (venda → entrega; gravadora) → Parte 3.10.
- **C9-B-07** — rede real de gravadoras e ranking de técnicas → Parte 4.6; DD-139.
- **C9-B-08** — prefixo do código do pedido é da carteira → P14.
- **C9-B-09** — malha da Rodonaves sem Nordeste → regras da Fase 6 (P35); dossiê Loggi (Parte 6).
- **C9-B-10** — 2 de cada 3 unidades da Rodonaves são franquias → regras da Fase 6 (P38).
- **C9-B-11** — levantamento de franquias de abr/2026 é proposta de agente → regras da Fase 6.
- **C9-B-12** — uso real da Lalamove (7.740 corridas) → dossiê Lalamove §7; P26.
- **C9-B-13** (CONTRADIÇÃO, corrigida) — a Lalamove era pedida direto no portal, não pelo Bitrix → P26; Parte 7 (matriz); dossiê Lalamove (resumo e §7).
- **C9-B-14** — dados para a DEC-11 e a Q59 → DEC-11; P26; dossiê Lalamove §7.
- **C9-B-15** — grupo de material do produto (vidro, porcelana) → P22.
- **C9-B-16** (decisão do dono) — CNPJ no rodapé da proposta → P10; DD-133.

### 9.7 Cobertura C10 — imagens e vídeos restantes do servidor (v1.7)

Leitura só de leitura das imagens e dos vídeos de processo que sobraram em `\\192.168.1.200\Gestão\40 - SISTEMAS` depois da C8. Relatórios publicados em `fontes/C10-1.md` a `fontes/C10-6.md` (imagens) e `fontes/C10-V.md` (vídeos). Cada achado entrou no manual com a marca "(C10, v1.7)". Pessoas só por cargo; nenhum nome de cliente, segredo ou dado pessoal copiado; imagem com dado pessoal foi excluída sem descrição. (C10, v1.7)

**Imagens.** O servidor `40 - SISTEMAS` tem cerca de 300 mil imagens. Ficaram fora por natureza (sem regra de processo ou com dado pessoal): catálogos de fornecedor, fotos de produto, marketing, fontes e ícones, código (`node_modules`, versões antigas), sites e portal, contratos digitalizados, notas fiscais e documentos pessoais, base de clientes, obras e infraestrutura do prédio e instaladores. Nas pastas de ideias, requisitos, processos e Bitrix sobraram 1.006 imagens: 146 já lidas na C8 (§9.5), 860 copiadas (2 falharam na cópia) e, das 858 copiadas, 106 duplicatas; as **752 únicas** foram abertas uma a uma, em 6 partes.

| Parte | Pastas principais | Imagens | Lidas | Ilegíveis | Excluídas (dado pessoal) | Achados |
|---|---|---|---|---|---|---|
| **C10-1** | Bitrix24 (Projeto Bitrix 2026, "44 - Material a Processar", Vision360), DP | 127 | 127 | 1 | 0 | 1 |
| **C10-2** | DP, RH, My Place | 120 | 120 | 0 | 1 | 1 |
| **C10-3** | My Place, RH, Fast (modelo de O.S.), kit de imprensa do Bitrix24 | 127 | 127 | 0 | 3 | 2 |
| **C10-4** | Fator X (kit do Bitrix24), Lalamove (API), Loggi Flow, Champions | 127 | 127 | 0 | 2 | 3 |
| **C10-5** | Champions (Comercial), Design, Finance, Supply, Gifts | 126 | 124 | 0 | 8 (2 não abertas: documento pessoal pelo nome do arquivo) | 5 |
| **C10-6** | Visão (Gestão, departamentos de Importação e Manutenção) | 125 | 125 | 0 | 1 | 2 |
| **Total** | | **752** | **750** | **1** | **15** | **14** |

**Resultado geral das imagens:** quase tudo é referência de mercado (telas de demonstração de software, propaganda, infográficos de blog, tutoriais do Bitrix24 com portal de demonstração). O que é da Promo: o teste do PowerZap (2023), o painel de uso do Bitrix (2025), a O.S. impressa e a prova virtual do Fast (2024), os diagramas da documentação da API da Lalamove, o quadro de solicitações de criação do Design e o quadro "COD" do Trello (2025), uma tela do Bitrix do Financeiro (2025) e a tabela de campos XBZ (2025).

**Vídeos.** O servidor tem 891 vídeos. Ficaram fora por natureza: 360 de catálogos de fornecedor, cerca de 320 de produção e gravação de produtos do Fast, fotos e vídeos de produto, cursos e vídeos de terceiros (vendas, tutoriais de máquina CNC, demonstrações Convenia/Kiip), gravações de tela de análise de template do site (2023) e templates de n8n. As **6 gravações da Promo sobre processo** foram lidas (→ `fontes/C10-V.md`): 3 Looms do Bitrix de out/2025, transcritos localmente com faster-whisper, sem envio a serviço externo; 2 vídeos do modelo de O.S. do Fast e 1 do fluxo de Compras (animação de produto de mercado), sem fala, lidos por quadros. Achados: 4.

**Achados e onde entraram:**
- **C10-1-01** (histórico) — teste do conector PowerZap (WhatsApp API) no Bitrix em 09/10/2023, não adotado → anexo BITRIX24-LINHA-DO-TEMPO §3.0.
- **C10-2-01** — uso real do Bitrix por ferramenta (set/2024–set/2025): chat e CRM, quase nada de Tarefas → Parte 9.4 (linha de base da Fase 0).
- **C10-3-01** — a O.S. impressa do Fast tem blocos por setor (Troca, Gravação, Expedição, Retirada) que o sistema não tem → dossiê Fast Gravações §3.4.
- **C10-3-02** (novo) — prova virtual do Fast: modelo fixo e regras de cor e de responsabilidade → P08.
- **C10-4-01** (CONTRADIÇÃO, corrigida) — troca de motorista só depois de 15 min do aceite (o dossiê dizia "até 15 min"); o código não trava → dossiê Lalamove §3.4 e §8; FA-58.
- **C10-4-02** (CONTRADIÇÃO código × documentação) — taxa de urgência só enquanto a Lalamove procura motorista; o código libera até a coleta → dossiê Lalamove §3.4 e §8; FA-58.
- **C10-4-03** — edição do pedido só em andamento e sem mudar os dados da coleta → dossiê Lalamove §3.4.
- **C10-5-01** (histórico) — quadro "Solicitações de criação" do Design fora do Bitrix (2025) → Parte 4.4.
- **C10-5-02** (novo + divergência histórica) — tipos de solicitação de criação e 2 h por tipo → Parte 4.4; 10.3.2.
- **C10-5-03** — quadro "COD" do Trello com o número da proposta de cada vendedor → Parte 4.4 (numeração).
- **C10-5-04** (DIVERGÊNCIA HISTÓRICA) — conciliação bancária com um funil por conta Sicoob (set/2025) → anexo BITRIX24-AUTOMACOES-E-KANBANS (SPA 1432); 10.3.2.
- **C10-5-05** — campos essenciais do produto XBZ e quais são críticos → Parte 6, Promo Gifts (regras do catálogo).
- **C10-6-01** — modelo de referência da importação própria (Logcomex) → Parte 4.15 (Importação).
- **C10-6-02** — modelo de referência do chamado de manutenção (Trilogo) → Parte 4.14 (Manutenção de máquinas e bens).
- **C10-V-01** — campos do cadastro conforme a categoria do fornecedor → anexo PLANO-REPLICACAO-BITRIX (RB-155); dossiê Singu (`/parceiros`).
- **C10-V-02** — reserva de estúdio de gravação por horário, feita pelo coordenador → P31.
- **C10-V-03** — consulta de antecedentes do candidato em duas etapas, com dados completos antes → Parte 4.15 (RH – Gestão de Talentos).
- **C10-V-04** — modelo impresso da "Ordem de Produção – Laser" (set/2024) → dossiê Fast Gravações §3.4 (junto da C10-3-01).
- **C10-V, vídeo 01** (DIVERGÊNCIA HISTÓRICA) — numeração do pedido desagrupado "26 01 1/2/3" → 10.3.2 (vale o P14).

---

## 10. Cobertura somada da versão 1.3 (06/12/2026)

Esta seção soma **tudo** o que foi lido para o manual até a v1.3 e diz o que ficou de fora e por quê. Os relatórios-fonte completos estão publicados em `fontes/` (mesmo nome da subpasta `validacao` da pasta de trabalho). Nenhuma leitura alterou dado: Bitrix, n8n, bancos e repositórios foram só lidos.

### 10.1 O que foi lido, fonte por fonte

| Leitura | Relatório-fonte | O que cobre | Total da fonte | Lido inteiro | Lido em parte / por contagem | Fora (motivo resumido) |
|---|---|---|---|---|---|---|
| Validações V1–V6 (v1.1) | `fontes/V1-COMERCIAL.md` … `V6-SERVIDOR-BITRIX.md` | Manual 1.0 contra código, Acervo, servidor e Bitrix | Manual 1.0 (4.177 linhas) | Inteiro (V3) | Por parte (V1, V2, V4, V5, V6) | — (§2) |
| COB-C1 | `fontes/COB-C1.md` | Servidor `Visão\Gestão` | 422 documentos | 185 | 129 | 89 duplicatas; 19 excluídos (§9.1) |
| COB-C2 | `fontes/COB-C2.md` | DP 5X1, Cargos e Salários, Vision360, Bitrix 2026 | 370 arquivos únicos | 167 | 162 + 20 PDFs imagem | 70 duplicatas; 25 com dados pessoais |
| COB-C3 | `fontes/COB-C3.md` | Planejamento Fast, Gifts, Supply, Loggi, Lalamove | 426 | 167 | 100 | 117 duplicatas; 28 (instaladores, 11 credenciais não abertas) |
| COB-C4 | `fontes/COB-C4.md` | Planejamento Finance, Champions, Design, Singu, Zapp, Task Gifts, Sicoob, Lux, site, Multiplixe, Fator X | 500 | 122 | 133 + 13 PDFs imagem | 110 duplicatas; 6 com segredo; ≈2.452 em bloco (dados de clientes, boletos, extratos) |
| COB-C5 | `fontes/COB-C5.md` (as partes `c5-partes/H0`–`H10` não são publicadas: pasta de trabalho) | Acervo, conta Ti01: projetos, planos E01–E17 e 02–24, memórias | 1.195 | 651 | 418 | 101 duplicatas; 25 credenciais e pessoais |
| COB-C6 | `fontes/COB-C6.md` (+ partes A–D) | Acervo: Adm01, Ti02, Ti10, Joaquim995, Aquarella, `assuntos/`, NotebookLM, linha do tempo, memórias Adm01 | 546 + 11.440 + 243 + 24 + 285 | 250 (inclui o caderno `bitrix-2026` inteiro) | O restante por estrutura, resumo ou falas do dono | Pessoais, jurídicos, credenciais (§9.1) |
| **N1** | `fontes/n8n/N8N-N1.md` | n8n, posições 1–85 (com arquivados) | 85 fluxos, 1.253 nós | 85 | Execuções desde 04/12 | Segredos não copiados |
| **N2** | `fontes/n8n/N8N-N2.md` | posições 86–170 (não arquivados) | 85 | 85 | idem | idem |
| **N3** | `fontes/n8n/N8N-N3.md` | posições 171–237 + 58 da faixa do N4 | 67 + 58 | 125 | idem | 10 arquivados da faixa do N4 (lidos pelo N4) |
| **N4** | `fontes/n8n/N8N-N4.md` | posições 238–305 | 68 | 68 (10 novos + 58 reconferidos) | Uso real de 20 ativos consultado | — |
| **N5** | `fontes/n8n/N8N-N5.md` | 14 fluxos sem dono, 36 arquivados, conferência id a id | 51 | 51 | — | **0 fluxos sem relatório** (N5 §7) |
| **B1** | `fontes/BX-B1.md` (+ `BX-B1-anexo-campos.md`; os mapas `heranca-H-A..E` do B1 não são publicados: pasta de trabalho) | CRM do Bitrix: entidades, funis, etapas, campos, contagens, herança | 128 entidades, 456 funis, 3.181 etapas de SPA, 2.366 campos, 8.484 valores de lista | Tudo pela API (5.240 contagens, só `id`) | — | Lead e Orçamento sem funis (só lista de etapas); nenhum dado de cliente |
| **B2** | `fontes/BX-B2.md` | 170 modelos BizProc + robôs de etapa | 170 | 170 decodificados (124 distintos) | Robôs de etapa: pela execução viva e pela tela de 27/11 | O REST esconde os modelos de automação (403) — resolvido pelas telas |
| **B3** | `fontes/BX-B3.md` | Tarefas, telefonia, gatilhos, webhooks, Booking, grupos, listas, formulários, calendários, Drive | 107 tarefas avulsas (01/10–05/12), 1.768 ligações (desde 01/11), 474 leads, 21 webhooks em 20 BizProc, 50 máquinas | Tudo o que a credencial lê | Tarefas sem título; pessoas só por cargo | Gatilhos, robôs de aplicativo, eventos de saída, placements (sem escopo) |
| **Telas — robôs** | `fontes/bx2/VALIDACAO-TELAS.md`, `bx2/ROBOS/ROBOS-RESUMO.md`, `bx2/ROBOS/ROBOS-<entidade>.md` | "Regras de automação" de cada funil, pelo navegador logado do dono (só leitura) | 458 funis | **457** funis, 3.227 etapas, 246 com automação, 230 modelos de etapa, 1.620 ações, 42 listas, 59 aberturas de BizProc chamados por robô (54 BizProc distintos, todos apagados) | — | SPA 2280 (automação não habilitada); fatura antiga não abriu |
| **Telas — acessos** | `fontes/bx2/ACESSOS-TELAS.md` | Permissões do CRM, de 23 seções de automação, Tarefas, processos e listas, telefonia, "Outras configurações" | — | Tudo o que a tela carrega | — | Permissões do Drive, permissões internas dos grupos, lista nominal do grupo Administradores |
| **Acessos (pesquisa)** | `anexos/GESTAO-DE-ACESSOS.md` §7 | Documentação oficial do Bitrix24 + API do portal (departamentos, usuários, SPAs, grupos, log) + 14 repositórios | 27 departamentos, 94 contas (58 ativas), 20 grupos | Tudo pela API, só leitura | — | Navegador não usado (outro agente estava nele) |
| **K1–K6** | `fontes/conversas/ANALISE-K1.md` … `K6.md`; consolidado em `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §2 | Todas as conversas com IA do Acervo (índice de 31.958 linhas) | 67.734 itens com sobreposição | ≈1.890 | ≈1.050 em parte; ≈16.000 agrupados; ≈23.800 por script (10.818 páginas de revisão de PR, 2.160 rotinas) | ≈320 + duplicatas (pessoal, jurídico pessoal, 27 documentos de credenciais não abertos de propósito) |
| Repositórios (planos de tarefas, automação, replicação, acessos) | `anexos/TAREFAS-…`, `AUTOMACAO-…`, `PLANO-REPLICACAO-…`, `GESTAO-DE-ACESSOS.md` | `git show/grep origin/main` de 06/12/2026 nos clones `~/projetos/<Repo>` | ~15 repositórios | Trechos citados com arquivo:linha | — | Bancos dos herdeiros: nenhuma consulta (NÃO VERIFICADO no plano) |
| Execução (PRs de 06/12) | `LEIA-PRIMEIRO-AGENTES-IA.md` §5 | `gh pr list/view` nos repositórios do plano | — | Estado de cada PR e do CI às 23:31 UTC de 06/12/2026 | — | Deploy e comportamento de cada PR: só onde dito |

### 10.2 O que ficou de fora, e por quê

| Fonte | O que não foi lido | Por quê | Efeito no manual |
|---|---|---|---|
| n8n | Execuções antes de 04/12/2026 ~17h; execuções de 55 dos ativos | O n8n só guarda desde 04/12; o conector não enxerga todos | "0 execuções visíveis" não prova que o fluxo parou |
| n8n | Valores dos segredos | Regra: nunca copiar segredo | Lista de segredos por fluxo, sem valor, nos §5 de cada N |
| Bitrix (API) | Gatilhos, robôs de aplicativo, eventos de saída, placements | A credencial não tem escopo ("Application context required") | Gatilhos conferidos pela tela: 0 em 457 funis |
| Bitrix (telas) | SPA 2280 "Automações \| Execuções"; fatura antiga (INVOICE) | Automação não habilitada; tela não carrega | Herdeiro da 2280 (Promo Ledger) = NÃO VERIFICADO |
| Bitrix (telas) | Permissões por pasta do Drive; permissões internas dos grupos; quem está no grupo Administradores | Só abrem em pop-up por pasta ou não são listadas | Matriz de acessos sem essas três camadas |
| Bitrix | Dados de clientes, títulos de tarefa, nomes de quem liga | Regra: só nome e cargo | Só contagens e cargos |
| Bitrix | 54 BizProc chamados pelos robôs | Estão **apagados** no portal (o Criador abre vazio) | A cadeia "robô cria cartão → BizProc preenche" está quebrada no 2º passo |
| Conversas com IA | ≈55 mil itens fora dos filtros; 38 pastas de artefatos vazias no Acervo; 370 linhas do índice sem classificação; arquivos gigantes lidos em parte | Tamanho (≈115 milhões de tokens) e pastas vazias (conteúdo só no backup original) | Temas fora do filtro = NÃO VERIFICADO além do resumo |
| Conversas com IA | 27 documentos de credenciais | Abertos de propósito não | Aparecem só como "segredo em <caminho>" |
| Rede e produção | Estado atual de Workers, chaves trocadas, produção da VPS | Fora do escopo de leitura dos analistas | FA com "NÃO VERIFICADO" onde importa |
| Bancos dos sistemas novos | Contagens e estado dos dados dos herdeiros no plano de replicação | O plano foi escrito só com código | Cada cartão verifica o banco ao ser executado |
| Servidor e Acervo | O áudio `Fluxos de Trabalho PromoBrindes.wav` (transcrito na v1.5, C7-C), vídeos, imagens, zips; ~20 projetos Ti01 com nome de sistema; planos 01, 03 e 04 (estes dois lidos na v1.5, §9.4); base de conhecimento do Lovable | Ver §9.2 | Ver §9.2 |

### 10.3 Contas de conferência

- **n8n:** 305 = 85 (N1) + 85 (N2) + 67 (N3) + 68 (N4, faixa 238–305), com os 51 arquivados distribuídos pelas faixas e conferidos id a id no N5 §7: nenhum fluxo sem relatório.
- **Bitrix:** 458 funis na lista das telas = 456 da API (B1) + Orçamento + Fatura nova; 457 lidos pela tela. Etapas: 3.227 pela tela × 3.228 pela API (3.181 de SPA + 26 de Negócio + 10 de Lead + 11 de Orçamento); a diferença de 1 não foi reconciliada (provável: o funil da SPA 2280, que não abriu na tela — NÃO VERIFICADO).
- **Conversas:** a soma das fatias (67.734) passa do índice (31.958) porque o mesmo item cai em mais de uma área.
