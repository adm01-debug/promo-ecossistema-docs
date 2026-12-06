# BX-B1 — Kanbans do CRM do Bitrix24: inventário completo e mapa de herança (06/12/2026)

Agente B1. Só leitura do portal e dos repositórios. Anexo com **todos os 2.366 campos** (nome, tipo, obrigatório, valores da lista): `validacao/BX-B1-anexo-campos.md`. Respostas cruas: `validacao/bx2/B1/`. Mapas de herança por área (fonte das seções 3–5): `validacao/bx2/B1/heranca-H-A.md` … `heranca-H-E.md`.

## 0. Como foi lido (só leitura, 06/12/2026)

- Servidor `bitrix24-full-mcp-server` (ferramentas `b24_call` e `b24_batch`), por um script com trava contra métodos de escrita (`bx2/B1/bt.py`), no máximo ~1,7 chamada por segundo. Métodos usados: `crm.type.list` (todas as páginas), `crm.type.get` (124, para os vínculos pai/filho), `crm.automatedsolution.list` (as 19 seções do menu), `crm.category.list` (128 entidades), `crm.status.list` (todas as páginas: 3.356 etapas e listas), `crm.item.fields` (128 entidades, com `useOriginalUfNames=Y`), `crm.item.list` só com `select: id` para **contar** (5.240 contagens: por etapa, por funil, por entidade e por data de alteração/criação), `user.get` (só nome e cargo de quem cria leads, que não vai para o relatório).
- Respostas cruas em `validacao/bx2/B1/`: `types.json`, `type_get.json`, `automatedsolutions.json`, `categories.json`, `status_all.json`, `funnels.json`, `fields/<entityTypeId>.json` (128 arquivos), `counts.json`, `last.json`, `lead_sources.json`, `resumo.json`.
- Datas de corte das contagens: "30 dias" = alterado desde 06/11/2026; "90 dias" = desde 07/09/2026; "12 meses" = desde 06/12/2025.
- **O que não foi possível ler:** `crm.category.list` não aceita Lead (1) nem Orçamento (7) — os dois não têm funis, só uma lista única de etapas, lida por `crm.status.list` (`STATUS` e `QUOTE_STATUS`). Robôs de etapa e BizProc não são escopo do B1 (ver V6 B-05 e o agente de BizProc); aqui só aparece quantos modelos de BizProc estão presos a cada entidade.
- Nenhum dado de cliente: só contagens e nomes de campos/etapas.

## 1. Resumo em 10 linhas

1. O CRM do Bitrix tem **124 SPAs + Lead, Negócio, Orçamento e Fatura** = 128 entidades, **456 funis**, **3.181 etapas de SPA** (+ 26 de Negócio, 10 de Lead, 11 de Orçamento) e **2.366 campos personalizados** com **8.484 valores de lista**.
2. **Só uma entidade está viva:** o **Lead** (20.035 itens; 424 alterados e 1.588 criados nos últimos 90 dias). **97 % dos leads novos vêm do WhatsApp do próprio vendedor** (origem "Marketing | Whatsapp", criados no usuário do vendedor) e **todos ficam parados na 1ª etapa** ("Não designado": 19.265 de 20.035).
3. **Nenhuma das 124 SPAs teve um item alterado nos últimos 90 dias.** 57 estão **vazias** (nunca usadas), 39 estão **congeladas** (usadas em 2026, paradas desde mar–mai/2026) e 28 estão **abandonadas** (nada em 12 meses, inclusive os cadastros Empresas 1316 = 3.415 e Fornecedores 1320 = 591).
4. Negócios (76) e Orçamentos (7) só se mexeram por script em 06/11/2026; dos 456 funis, **314 nunca tiveram item**.
5. O desenho cobre 13 áreas; as maiores são Gravação (19 SPAs, 101 funis, 773 etapas), Financeiro (22 entidades, 66 funis), RH/DP (21 SPAs, 60 funis) e Compras (10 SPAs, 53 funis).
6. Vínculos pai→filho mostram o **eixo do pedido**: Negócio → Item | Negócio 2054 → Artes 1114 / O.S. 1118 / Compras 1186 / Cotação 1998 / Ordem de Serviço 1444 / Contas a Pagar 1136 e 1878 / Pagamentos Log 1226. Compras 2.0 (2212/2216/2226), Estoque (2178/2186) e toda a Gravação **não têm vínculo** com Negócio nem Item — ligavam-se só por campo "#AUTOMAÇÃO | ID…" preenchido por robô.
7. Herança (seção 3, 254 linhas, evidência em `origin/main`): **31 [CONSTRUÍDO] · 7 [CONSTRUÍDO, SEM TESTE] · 118 [PARCIAL] · 65 [A CONSTRUIR] · 33 [DEFEITO]**. Mais graves: entrada de lead só existe no Bitrix (Zapp/Hello ainda criam lead lá); "Supply só pede, Finance só paga" quebrada nos dois lados; técnicas somem no envio Design→Fast (Hot Stamping, Corte, Decalque nunca chegam); peça piloto (DD-39) inexistente no Fast; OCF (RN-34) inexistente no Estoki; Bling com um só token para 3 empresas; vale a 40 % no DP (RN-15 = 30 %).
8. Há regras do dono escondidas só nos nomes de etapas e listas (ex.: experiência 15/30/60/90 dias, cadência de cobrança do boleto, funil de 3 linhas de compra, fila por máquina "Studio") — seção 4.
9. Divergências com o dono: funil 42 com "Em transporte" como fracasso, leads do WhatsApp do vendedor sem passar pelo gestor (RN-06), 4 emitentes de NF contra 3 empresas (DD-17), Negócio Distribuído vivo com 4 BizProc (DD-06) — seção 5.
10. Itens mortos: 57 SPAs vazias, 32 funis com nome padrão "Novo pipeline", 8 conjuntos de etapas de SPAs já apagadas, 1 funil de Negócio apagado (40), 16 campos de teste, 3 etapas de Lead chamadas "Nome", a seção inteira "Estoque Triagem - Excluir" — seção 6 (só listar).

## 1.1 Os leads (único fluxo vivo) — contagem por origem

| Origem (lista SOURCE) | Total de leads | Criados nos últimos 90 dias |
|---|---|---|
| Marketing \| Whatsapp | 10.456 | 1.545 |
| Marketing \| E-mail | 5.385 | 43 |
| WHATSAPP | 1.217 | 0 |
| Prospecção \| Comercial \| SDR | 8 | 0 |
| [whatcrm] WhatsApp line #46 | 1 | 0 |
| Orgânico \| Google | 1 | 0 |
| As outras 11 origens da lista (Closer, Agente IA, SMS, Google, Guias e portais, LinkedIn, Instagram, Indicação, whatcrm #48, Feiras e eventos, Site) | 0 | 0 |
| Sem origem da lista (diferença para 20.035) | ≈ 2.967 | NÃO VERIFICADO (origem fora da lista) |

- Dos 1.588 leads criados em 90 dias, **todos estão em "Não designado"** e o criador é sempre o mesmo usuário a quem o lead está atribuído (10 usuários, quase todos com cargo "Executivo de Vendas") → é a integração do WhatsApp de cada vendedor criando lead por conversa, não uma fila do gestor.
- Etapas de Lead e contagem: Não designado 19.265 · FORNECEDORES \| CATALOGAR 3 · Clientes \| Catalogar 3 · Nome 1 · Processada 1 · Nome 0 · Nome 0 · Nome 0 · **Convertido 759 [S]** · Cliente Potencial Sem Qualidade 3 [F].
- **Correção ao manual §8.5:** o manual diz que o fluxo vivo é "telefonia/e-mail". Ao vivo, é **WhatsApp do vendedor (97 %)**; e-mail é 3 %; telefone não aparece entre as origens.


## 2. Inventário completo

Grupos por departamento/processo (a seção do menu do Bitrix aparece na tabela). Os campos personalizados de cada entidade estão no anexo, nos mesmos grupos.

### 2.1 Tabela-resumo das 124 SPAs + Lead, Negócio, Orçamento e Fatura (128 entidades)

Legenda do estado (contagem por data de modificação, 06/12/2026): **VIVA** = item alterado nos últimos 30 dias; **MORNA** = 30–90 dias; **CONGELADA** = teve itens alterados em 2026 mas nada há mais de 90 dias; **ABANDONADA** = tem itens, mas nenhum alterado em 12 meses; **VAZIA** = zero itens (nunca usada ou limpa). "BizProc" = quantos modelos de BizProc estão presos a essa entidade (de `bx/templates.json`). "Pai/Filho" = vínculos configurados entre entidades (Contato/Empresa omitidos: todas têm).


#### 1. Comercial (lead, negócio, follow-up, SDR)

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lead (1) | (CRM nativo) | 1 | 10 | 20035 | 424 / 1640 / 11792 | 1588 | 2026-12-05 | 8 (0) | 1 | VIVA | — | — |
| Negócio (2) | (CRM nativo) | 3 | 26 | 76 | 0 / 75 / 75 | 3 | 2026-11-06 | 67 (0) | 9 | MORNA (mexida há 30–90 d) | — | — |
| Item \| Negócio (2054) | (menu CRM principal) | 2 | 20 | 54 | 0 / 0 / 54 | 0 | 2026-03-28 | 62 (0) | 2 | CONGELADA (usada em 2026, nada em 90 d) | Negócio (2), Cotação \| Gravação \| Comercial (2034) | Artes \| Criação (1114), Fechamento \| O.S (1118), Contas a Pagar \| Diário (1136), Gestão \| Compras (1186), Pagamentos \| Log (1226), Ordem \| Serviço (1444), Contas a Pagar \| Futuro (1878), Cotação \| Compras (1998), Cotação \| Gravação \| Comercial (2034) |
| Follow Up \| Orçamentos (1954) | (menu CRM principal) | 4 | 27 | 0 | 0 / 0 / 0 | 0 | — | 8 (0) | 0 | VAZIA | — | — |
| Comercial \| SDR (2010) | (menu CRM principal) | 3 | 15 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Negócio Distribuído \| Filiais / PAS (2274) | (menu CRM principal) | 1 | 5 | 26 | 0 / 0 / 26 | 0 | 2026-04-26 | 32 (0) | 4 | CONGELADA (usada em 2026, nada em 90 d) | Negócio (2), Fatura (antiga) (14) | Negócio (2) |

#### 2. Comercial — cadastros e inteligência de dados

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Empresas (Clientes) (1316) | Inteligência \| Dados | 5 | 45 | 3415 | 0 / 0 / 0 | 0 | 2025-10-30 | 38 (0) | 0 | ABANDONADA (nada em 12 meses) | Boleto Bancário (1238), Expedição \| Saídas (1506) | Boleto Bancário (1238), Expedição \| Saídas (1506), Contas a Receber (1674) |
| Fornecedores (1320) | Inteligência \| Dados | 7 | 65 | 591 | 0 / 0 / 0 | 0 | 2025-11-24 | 31 (0) | 0 | ABANDONADA (nada em 12 meses) | — | — |
| Transportadoras (1324) | Inteligência \| Dados | 3 | 28 | 15 | 0 / 0 / 0 | 0 | 2025-10-20 | 23 (0) | 0 | ABANDONADA (nada em 12 meses) | — | — |
| Stakeholders (Empresas) (1328) | Inteligência \| Dados | 3 | 29 | 1464 | 0 / 0 / 1463 | 0 | 2026-07-16 | 4 (0) | 0 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Produtos (1466) | Inteligência \| Dados | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | Boleto Bancário (1238) | Boleto Bancário (1238), Planejamentos \| Log (1452), Triagem (1482) |
| Colaboradores \| Concorrentes \| Fornecedores (1816) | Inteligência \| Dados | 1 | 10 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Concorrentes \| Inteligência Dados (1820) | Inteligência \| Dados | 2 | 19 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Modelagem \| Concorrentes (1824) | Tecnologia \| Processos | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |

#### 3. Orçamento / Arte

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Orçamento (7) | (CRM nativo) | 1 | 11 | 7 | 0 / 7 / 7 | 3 | 2026-11-06 | 28 (0) | 13 | MORNA (mexida há 30–90 d) | — | — |
| Item \| Orçamento (2284) | (menu CRM principal) | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | Orçamento (7), Artes \| Criação (1114) | — |
| Cotações \| Comercial (2018) | (menu CRM principal) | 8 | 48 | 11 | 0 / 0 / 10 | 0 | 2026-01-06 | 32 (0) | 3 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Cotação \| Gravação \| Comercial (2034) | (menu CRM principal) | 1 | 5 | 1 | 0 / 0 / 0 | 0 | 2025-10-14 | 0 (0) | 0 | ABANDONADA (nada em 12 meses) | Negócio (2), Item \| Negócio (2054) | Negócio (2), Ordem \| Serviço (1444), Cotação \| Compras (1998), Item \| Negócio (2054) |
| Gravação (2272) | Tecnologia \| Processos | 1 | 5 | 4 | 0 / 0 / 4 | 0 | 2026-02-24 | 6 (0) | 0 | CONGELADA (usada em 2026, nada em 90 d) | Negócio (2), Orçamento (7) | — |
| Artes \| Criação (1114) | Artes | 4 | 28 | 5 | 0 / 0 / 5 | 0 | 2026-02-17 | 17 (0) | 3 | CONGELADA (usada em 2026, nada em 90 d) | Negócio (2), Orçamento (7), Item \| Negócio (2054) | Negócio (2), Orçamento (7), Item \| Orçamento (2284) |
| Fechamento \| O.S (1118) | Artes | 3 | 20 | 1 | 0 / 0 / 1 | 0 | 2026-03-26 | 32 (1) | 3 | CONGELADA (usada em 2026, nada em 90 d) | Negócio (2), Fatura (antiga) (14), Item \| Negócio (2054) | — |
| Ficha \| Técnica \| Artes \| Fechamento (2042) | Artes | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |

#### 4. Compras

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gestão \| Compras (1186) | Compras | 5 | 43 | 8 | 0 / 0 / 2 | 0 | 2026-02-28 | 91 (1) | 0 | CONGELADA (usada em 2026, nada em 90 d) | Negócio (2), Orçamento (7), Fatura (antiga) (14), Contas a Pagar \| Diário (1136), Item \| Negócio (2054) | Negócio (2), Contas a Pagar \| Diário (1136) |
| Suprimentos \| Compras (1370) | Compras | 5 | 41 | 1 | 0 / 0 / 0 | 0 | 2025-10-01 | 1 (0) | 0 | ABANDONADA (nada em 12 meses) | Lead (1), Negócio (2), Orçamento (7), Fatura (antiga) (14), Fatura inteligente (31) | Lead (1), Negócio (2), Orçamento (7), Fatura inteligente (31) |
| Acompanhamentos \| Compras (1440) | Compras | 7 | 54 | 1 | 0 / 0 / 0 | 0 | 2025-10-01 | 0 (0) | 0 | ABANDONADA (nada em 12 meses) | Lead (1), Negócio (2), Orçamento (7), Fatura (antiga) (14), Fatura inteligente (31) | Lead (1), Negócio (2), Orçamento (7), Fatura inteligente (31) |
| Ordem \| Serviço (1444) | Compras | 3 | 20 | 2 | 0 / 0 / 0 | 0 | 2025-10-30 | 7 (0) | 0 | ABANDONADA (nada em 12 meses) | Negócio (2), Cotação \| Gravação \| Comercial (2034), Item \| Negócio (2054) | Negócio (2) |
| Cotação \| Compras (1998) | Compras | 7 | 50 | 4 | 0 / 0 / 0 | 0 | 2025-11-29 | 46 (0) | 2 | ABANDONADA (nada em 12 meses) | Negócio (2), Fatura (antiga) (14), Cotação \| Gravação \| Comercial (2034), Item \| Negócio (2054) | Contas a Pagar \| Futuro (1878), Cotações \| Fornecedores (2074) |
| Cotações \| Fornecedores (2074) | Compras | 4 | 30 | 4 | 0 / 0 / 0 | 0 | 2025-11-29 | 34 (0) | 0 | ABANDONADA (nada em 12 meses) | Cotação \| Compras (1998) | — |
| Solicitação \| Revenda (2212) | Compras \| 2.0 | 8 | 65 | 132 | 0 / 0 / 132 | 0 | 2026-03-28 | 105 (0) | 9 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Ordem \| Compra (2216) | Compras \| 2.0 | 6 | 39 | 27 | 0 / 0 / 27 | 0 | 2026-05-10 | 116 (0) | 5 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Acompanhamento \| Pedidos (2226) | Compras \| 2.0 | 7 | 64 | 26 | 0 / 0 / 26 | 0 | 2026-03-26 | 56 (0) | 2 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Compras \| Gravação (1366) | Gravação | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |

#### 5. Homologação (fornecedor, transportadora, motorista)

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prospecção \| Fornecedores (1806) | Compras | 2 | 17 | 2 | 0 / 0 / 0 | 0 | 2025-11-29 | 31 (0) | 0 | ABANDONADA (nada em 12 meses) | — | — |
| Validação \| Transporte (1810) | Logística | 2 | 22 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 1 | VAZIA | — | — |

#### 6. Triagem / Estoque

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Recebimento \| Estoque (2178) | Estoque \| Triagem | 7 | 45 | 5 | 0 / 0 / 5 | 0 | 2026-04-29 | 72 (0) | 3 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Armazenagem \| Estoque (2186) | Estoque \| Triagem | 8 | 55 | 4 | 0 / 0 / 3 | 0 | 2026-05-02 | 31 (0) | 1 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Inventário \| Estoque (2194) | Estoque \| Triagem | 1 | 8 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Compras \| Estoque/Triagem (1404) | Estoque Triagem - Excluir | 4 | 20 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Estoque \| Entrada (1478) | Estoque Triagem - Excluir | 6 | 53 | 11 | 0 / 0 / 1 | 0 | 2025-12-06 | 21 (0) | 3 | CONGELADA (usada em 2026, nada em 90 d) | REQ \| Materiais \| Estoque/Triagem (1686), Ficha \| Técnica \| Triagem (2046) | Triagem (1482), REQ \| Materiais \| Estoque/Triagem (1686) |
| Triagem (1482) | Estoque Triagem - Excluir | 4 | 32 | 1 | 0 / 0 / 0 | 0 | 2025-11-28 | 5 (0) | 0 | ABANDONADA (nada em 12 meses) | Produtos (1466), Estoque \| Entrada (1478), Ficha \| Técnica \| Triagem (2046) | — |
| Estoque \| Saída (1486) | Estoque Triagem - Excluir | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | REQ \| Materiais \| Estoque/Triagem (1686) |
| Trocas \| Devoluções (1494) | Estoque Triagem - Excluir | 4 | 30 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| REQ \| Materiais \| Estoque/Triagem (1686) | Estoque Triagem - Excluir | 4 | 29 | 2 | 0 / 0 / 0 | 0 | 2025-10-08 | 8 (0) | 0 | ABANDONADA (nada em 12 meses) | Negócio (2), Fiber \| Laser (1284), Silk \| Vinílico/UV \| Plano (1300), Silk \| Vinílico/UV \| Rotativo (1304), Tampografia (1308), Estoque \| Entrada (1478), Estoque \| Saída (1486), REQ \| Materiais \| Gravação (1756) | Estoque \| Entrada (1478) |
| Ficha \| Técnica \| Triagem (2046) | Estoque Triagem - Excluir | 1 | 5 | 1 | 0 / 0 / 0 | 0 | 2025-10-15 | 0 (0) | 0 | ABANDONADA (nada em 12 meses) | — | Estoque \| Entrada (1478), Triagem (1482) |

#### 7. Gravação / Produção

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fiber \| Laser (1284) | Gravação | 7 | 51 | 11 | 0 / 0 / 11 | 0 | 2026-03-12 | 63 (0) | 5 | CONGELADA (usada em 2026, nada em 90 d) | — | REQ \| Materiais \| Estoque/Triagem (1686) |
| Laser \| CO2 (1288) | Gravação | 3 | 25 | 7 | 0 / 0 / 7 | 0 | 2026-03-12 | 47 (0) | 5 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Laser \| UV (1292) | Gravação | 2 | 17 | 5 | 0 / 0 / 5 | 0 | 2026-03-12 | 42 (0) | 5 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Silk \| Têxtil (1296) | Gravação | 12 | 91 | 30 | 0 / 0 / 28 | 0 | 2026-03-13 | 43 (0) | 5 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Silk \| Vinílico/UV \| Plano (1300) | Gravação | 6 | 49 | 15 | 0 / 0 / 15 | 0 | 2026-03-13 | 46 (0) | 5 | CONGELADA (usada em 2026, nada em 90 d) | — | REQ \| Materiais \| Estoque/Triagem (1686) |
| Silk \| Vinílico/UV \| Rotativo (1304) | Gravação | 6 | 49 | 10 | 0 / 0 / 10 | 0 | 2026-03-13 | 43 (0) | 5 | CONGELADA (usada em 2026, nada em 90 d) | — | REQ \| Materiais \| Estoque/Triagem (1686) |
| Tampografia (1308) | Gravação | 5 | 41 | 7 | 0 / 0 / 7 | 0 | 2026-03-13 | 43 (0) | 5 | CONGELADA (usada em 2026, nada em 90 d) | — | REQ \| Materiais \| Estoque/Triagem (1686) |
| Hot Stamping (1312) | Gravação | 2 | 17 | 4 | 0 / 0 / 4 | 0 | 2026-03-13 | 43 (0) | 5 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Prensa Térmica (1970) | Gravação | 12 | 97 | 14 | 0 / 0 / 14 | 0 | 2026-03-16 | 39 (0) | 5 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Silk \| Decalque (2050) | Gravação | 2 | 17 | 4 | 0 / 0 / 4 | 0 | 2026-03-16 | 43 (0) | 5 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| DTF \| Têxtil (1698) | Gravação | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| DTF \| UV (1778) | Gravação | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Gravação \| Telas \| Clichês (1702) | Gravação | 4 | 36 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Corte \| Mídia (1974) | Gravação | 4 | 40 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Sublimação \| Caneca (1978) | Gravação | 3 | 29 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Decalque \| Forno (1988) | Gravação | 8 | 66 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Aplicação \| Mídia (1992) | Gravação | 4 | 40 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| REQ \| Materiais \| Gravação (1756) | Gravação | 1 | 8 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | REQ \| Materiais \| Estoque/Triagem (1686) |
| Ficha \| Técnica \| Gravação (1958) | Gravação | 18 | 90 | 2 | 0 / 0 / 1 | 0 | 2025-12-06 | 17 (0) | 0 | CONGELADA (usada em 2026, nada em 90 d) | — | — |

#### 8. Manuseio

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gestão \| Manuseio (1518) | Manuseio \| Embalagem | 11 | 116 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Conserto \| Interno (1744) | Manuseio \| Embalagem | 1 | 9 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Box \| Manuseio (2264) | Manuseio \| Embalagem | 2 | 12 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |

#### 9. Logística / Expedição

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Planejamentos \| Log (1452) | Logística | 4 | 24 | 73 | 0 / 0 / 73 | 0 | 2026-04-15 | 35 (0) | 4 | CONGELADA (usada em 2026, nada em 90 d) | Negócio (2), Fatura (antiga) (14), Produtos (1466) | — |
| Cotações \| Log (1218) | Logística | 3 | 18 | 890 | 0 / 0 / 890 | 0 | 2026-04-26 | 54 (0) | 3 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Coletas \| Log (1222) | Logística | 5 | 38 | 5 | 0 / 0 / 4 | 0 | 2026-04-21 | 23 (0) | 1 | CONGELADA (usada em 2026, nada em 90 d) | Negócio (2), Fatura (antiga) (14), Expedição \| Saídas (1506) | Negócio (2), Expedição \| Saídas (1506) |
| Pagamentos \| Log (1226) | Logística | 2 | 12 | 2 | 0 / 0 / 0 | 0 | 2025-10-19 | 9 (3) | 0 | ABANDONADA (nada em 12 meses) | Negócio (2), Fatura (antiga) (14), Item \| Negócio (2054) | Negócio (2), Contas a Pagar \| Diário (1136) |
| Acompanhamentos \| Log (1230) | Logística | 5 | 28 | 22 | 0 / 0 / 22 | 0 | 2026-04-30 | 36 (0) | 2 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Entregas \| Log (1234) | Logística | 6 | 47 | 1 | 0 / 0 / 1 | 0 | 2025-12-22 | 42 (0) | 1 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Lalamove (1690) | Logística | 4 | 41 | 11 | 0 / 0 / 11 | 0 | 2026-04-05 | 96 (1) | 5 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Expedição \| Entradas (1502) | Expedição | 3 | 17 | 1 | 0 / 0 / 1 | 0 | 2026-04-14 | 30 (0) | 2 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Expedição \| Saídas (1506) | Expedição | 5 | 39 | 4 | 0 / 0 / 3 | 0 | 2026-04-13 | 43 (0) | 6 | CONGELADA (usada em 2026, nada em 90 d) | Negócio (2), Coletas \| Log (1222), Empresas (Clientes) (1316), NF \| Simples Remessa (1470), Box \| Expedição \| Saídas (1510) | Negócio (2), Coletas \| Log (1222), Empresas (Clientes) (1316), NF \| Simples Remessa (1470), Box \| Expedição \| Saídas (1510) |
| Box \| Expedição \| Saídas (1510) | Expedição | 6 | 41 | 2 | 0 / 0 / 0 | 0 | 2025-10-09 | 8 (0) | 0 | ABANDONADA (nada em 12 meses) | Expedição \| Saídas (1506) | Expedição \| Saídas (1506) |

#### 10. Financeiro (contas a pagar, a receber, controladoria)

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Análise \| Cadastro (2006) | Contas a Receber | 3 | 16 | 0 | 0 / 0 / 0 | 0 | — | 35 (0) | 1 | VAZIA | — | — |
| Contas a Pagar \| Diário (1136) | Contas a Pagar | 5 | 39 | 86 | 0 / 0 / 78 | 0 | 2026-05-10 | 74 (0) | 2 | CONGELADA (usada em 2026, nada em 90 d) | Negócio (2), Gestão \| Compras (1186), Pagamentos \| Log (1226), Item \| Negócio (2054) | Negócio (2), Gestão \| Compras (1186), Folha \| Pagamento (1798), Contas \| Bancárias (2002) |
| Créditos \| Fornecedores (1752) | Contas a Pagar | 1 | 5 | 1 | 0 / 0 / 1 | 0 | 2026-04-29 | 6 (0) | 1 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Contas a Pagar \| Futuro (1878) | Contas a Pagar | 3 | 18 | 3 | 0 / 0 / 0 | 0 | 2025-10-29 | 35 (0) | 0 | ABANDONADA (nada em 12 meses) | Negócio (2), Fatura inteligente (31), Cotação \| Compras (1998), Item \| Negócio (2054) | — |
| Gestão \| Contas \| Pagar (1946) | Contas a Pagar | 1 | 5 | 1 | 0 / 0 / 0 | 0 | 2025-10-20 | 14 (0) | 0 | ABANDONADA (nada em 12 meses) | Fatura inteligente (31) | — |
| Contas a Pagar Exemplo (2268) | Contas a Pagar | 1 | 9 | 2 | 0 / 0 / 2 | 0 | 2026-01-21 | 0 (0) | 0 | CONGELADA (usada em 2026, nada em 90 d) | — | — |
| Auditoria \| Saídas (1140) | Contas a Pagar | 11 | 55 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | Lead (1), Negócio (2), Orçamento (7), Fatura (antiga) (14), Fatura inteligente (31) | Lead (1), Negócio (2), Orçamento (7), Fatura inteligente (31) |
| Boleto Bancário (1238) | Contas a Receber | 4 | 30 | 96 | 0 / 0 / 86 | 0 | 2026-03-11 | 46 (0) | 0 | CONGELADA (usada em 2026, nada em 90 d) | Negócio (2), Empresas (Clientes) (1316), Produtos (1466), NF \| Faturamento (1474), Contas a Receber (1674) | Negócio (2), Empresas (Clientes) (1316), Produtos (1466), Contas a Receber (1674) |
| PIX e Transferências (1242) | Contas a Receber | 3 | 15 | 0 | 0 / 0 / 0 | 0 | — | 1 (0) | 0 | VAZIA | Contas a Receber (1674) | Contas a Receber (1674) |
| Auditoria \| Entradas (1428) | Contas a Receber | 2 | 10 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | Contas a Receber (1674) | Contas a Receber (1674) |
| NF \| Simples Remessa (1470) | Contas a Receber | 2 | 13 | 22 | 0 / 0 / 22 | 0 | 2026-04-29 | 24 (0) | 1 | CONGELADA (usada em 2026, nada em 90 d) | Negócio (2), Expedição \| Saídas (1506) | Negócio (2), Expedição \| Saídas (1506), Contas a Receber (1674) |
| NF \| Faturamento (1474) | Contas a Receber | 3 | 20 | 2 | 0 / 0 / 2 | 0 | 2026-05-04 | 28 (0) | 2 | CONGELADA (usada em 2026, nada em 90 d) | — | Boleto Bancário (1238), Contas a Receber (1674) |
| Contas a Receber (1674) | Contas a Receber | 4 | 23 | 2 | 0 / 0 / 0 | 0 | 2025-10-26 | 14 (0) | 0 | ABANDONADA (nada em 12 meses) | Fatura inteligente (31), Boleto Bancário (1238), PIX e Transferências (1242), Empresas (Clientes) (1316), Auditoria \| Entradas (1428), NF \| Simples Remessa (1470), NF \| Faturamento (1474) | Boleto Bancário (1238), PIX e Transferências (1242), Auditoria \| Entradas (1428) |
| Contas \| Bancárias (2002) | Contas a Receber | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | Contas a Pagar \| Diário (1136) | — |
| Centro \| Custos (1246) | Controladoria | 9 | 45 | 0 | 0 / 0 / 0 | 0 | — | 1 (0) | 0 | VAZIA | — | — |
| Plano de Contas (1338) | Controladoria | 1 | 5 | 1 | 0 / 0 / 0 | 0 | 2025-09-29 | 2 (0) | 0 | ABANDONADA (nada em 12 meses) | — | — |
| Conciliação \| Bancária (1432) | Controladoria | 2 | 20 | 1 | 0 / 0 / 0 | 0 | 2025-10-22 | 18 (0) | 0 | ABANDONADA (nada em 12 meses) | — | — |
| Jurídico (1782) | Controladoria | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Contabilidade (1786) | Controladoria | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Gestão \| Notas Fiscais (1790) | Controladoria | 6 | 30 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Controle \| Patrimônio (1794) | Controladoria | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Fatura inteligente (31) | (CRM nativo) | 1 | 4 | 1 | 0 / 0 / 1 | 0 | 2025-12-06 | 100 (0) | 1 | CONGELADA (usada em 2026, nada em 90 d) | — | — |

#### 11. RH / DP / Gestão de pessoas

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Contratação (1556) | Departamento Pessoal | 5 | 46 | 0 | 0 / 0 / 0 | 0 | — | 11 (0) | 0 | VAZIA | — | — |
| Desligamento (1560) | Departamento Pessoal | 4 | 21 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Férias (1258) | Departamento Pessoal | 2 | 13 | 1 | 0 / 0 / 0 | 0 | 2025-10-03 | 9 (0) | 0 | ABANDONADA (nada em 12 meses) | — | — |
| Controle \| Jornada (1530) | Departamento Pessoal | 4 | 23 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| EPIs (1534) | Departamento Pessoal | 3 | 15 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Vale \| Transporte (1538) | Departamento Pessoal | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 7 (0) | 0 | VAZIA | — | — |
| Compras (1566) | Departamento Pessoal | 1 | 10 | 3 | 0 / 0 / 0 | 0 | 2025-10-30 | 0 (0) | 0 | ABANDONADA (nada em 12 meses) | — | — |
| Gestão \| Empréstimos (1604) | Departamento Pessoal | 1 | 8 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Folha \| Pagamento (1798) | Departamento Pessoal | 3 | 15 | 4 | 0 / 0 / 0 | 0 | 2025-11-07 | 27 (0) | 0 | ABANDONADA (nada em 12 meses) | Contas a Pagar \| Diário (1136) | — |
| Solicit \| Pag \| Departamento Pessoal (2068) | Departamento Pessoal | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Banco \| Talentos (1332) | RH \| Gestão de Talentos | 1 | 5 | 1 | 0 / 0 / 0 | 0 | 2025-09-19 | 1 (0) | 0 | ABANDONADA (nada em 12 meses) | — | — |
| Recrutamento (1550) | RH \| Gestão de Talentos | 6 | 61 | 4 | 0 / 0 / 0 | 0 | 2025-11-27 | 55 (1) | 0 | ABANDONADA (nada em 12 meses) | Lead (1), Negócio (2), Orçamento (7), Fatura (antiga) (14), Fatura inteligente (31) | Lead (1), Negócio (2), Orçamento (7), Fatura inteligente (31) |
| Gestão \| Desenvolvimento (1570) | RH \| Gestão de Talentos | 7 | 35 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | Lead (1), Negócio (2), Orçamento (7), Fatura (antiga) (14), Fatura inteligente (31) | Lead (1), Negócio (2), Orçamento (7), Fatura inteligente (31) |
| Onboarding (1612) | RH \| Gestão de Talentos | 11 | 55 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Treinamento (1616) | RH \| Gestão de Talentos | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Endomarketing (1802) | RH \| Gestão de Talentos | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Portal \| Colaborador (2038) | RH \| Gestão de Talentos | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Gestão \| Disciplinar (2060) | RH \| Gestão de Talentos | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Task Score \| Pontuação (1350) | Gestão \| Produtividade | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Remuneração \| Variável (1412) | Gestão \| Produtividade | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Gestão \| Resultados (1886) | (menu CRM principal) | 4 | 20 | 1 | 0 / 0 / 0 | 0 | 2025-12-05 | 0 (0) | 0 | ABANDONADA (nada em 12 meses) | — | — |

#### 12. TI / Processos

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Criação \| Acessos (1262) | Tecnologia \| Processos | 5 | 25 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Gestão \| Acessos (1266) | Tecnologia \| Processos | 1 | 5 | 2 | 0 / 0 / 0 | 0 | 2025-10-02 | 1 (0) | 0 | ABANDONADA (nada em 12 meses) | — | — |
| Auditoria \| Acessos (1270) | Tecnologia \| Processos | 3 | 15 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Manutenção \| Infra \| Tecnologia (1276) | Tecnologia \| Processos | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Pagamentos \| Tecnologia e Processos (1280) | Tecnologia \| Processos | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Compras \| Tecnologia e Processos (1362) | Tecnologia \| Processos | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Automações \| Execuções (2280) | (menu CRM principal) | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |

#### 13. Outros (limpeza/copa)

| SPA (id) | Seção no Bitrix | Funis | Etapas | Itens | Alterados 30 d / 90 d / 12 m | Criados 90 d | Última alteração | Campos próprios (obrig.) | BizProc | Estado | Pai ← | → Filho |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Compras (1388) | Limpeza \| Copa \| Conservação | 1 | 5 | 0 | 0 / 0 / 0 | 0 | — | 0 (0) | 0 | VAZIA | — | — |
| Limpeza (1514) | Limpeza \| Copa \| Conservação | 6 | 30 | 1 | 0 / 0 / 0 | 0 | 2025-12-03 | 0 (0) | 0 | ABANDONADA (nada em 12 meses) | — | — |

### 2.2 Todos os funis e etapas, com contagem de itens por etapa

Formato: `[id do funil] Nome do funil` — itens no funil (alterados em 30 d / 90 d) — etapas em ordem, com a quantidade de itens entre parênteses; **[S]** = etapa de sucesso, **[F]** = etapa de fracasso. Lead e Orçamento não têm funis (uma lista única de etapas).


#### 1. Comercial (lead, negócio, follow-up, SDR)


**Lead (1)**

- (lista única) — 20035 itens: Não designado (19265) → FORNECEDORES | CATALOGAR (3) → Clientes | Catalogar (3) → Nome (1) → Processada (1) → Nome (0) → Nome (0) → Nome (0) → Convertido (759)[S] → Cliente Potencial Sem Qualidade (3)[F]

**Negócio (2)**

- `[30]` ✅ Emissão | Pedido — 74 itens (0/74): ⚡ Validar Dados | Emitir Pedido (42) → ⚠ Análise Cadastral | 1ª Venda (0) → ✅ Aprovado | Financeiro (0) → ⚠ Desagrupar | Ítens (32)[S] → ⛔ Reprovado | Financeiro (0)[F]
- `[42]` ⚡ Visão 360º | Pedidos — 0 itens (0/0): Planejamento | Compras (0) → Cotação | Compras (0) → Pedido | Compro (0) → Em Separação | Fornecedor (0) → Em Produção | Fornecedor (0) → Em Transporte | Externo (0) → Armazenado | Aguardando Manuseio (0) → Em Triagem (0) → Pendência | Troca (0) → Armazenado | Aguardando Gravação (0) → Em Gravação | Interna (0) → Em Gravação | Terceirizado (0) → Em Manuseio (0) → Expedição | Saída (0) → Pedido | Entregue (0)[S] → Em Transporte | Cliente (0)[F]
- `[0]` ✨ Pós Venda — 2 itens (0/1): Solicitação | Pós Venda (1) → Pós Venda | Realizado | Sucesso! (0) → Pendências (1) → Negócio Fechado (0)[S] → Cliente Declinou (0)[F]

**Item | Negócio (2054)**

- `[1372]` ✅ Item | Negócio — 54 itens (0/0): Detalhamento | Ítens | Negócio (9) → Enviar Pedido | Compras (45)[S] → Mal sucedido (0)[F]
- `[1722]` ⚡ Visão 360º | Item — 0 itens (0/0): Pedido | Emitido (0) → Cotação | Compras (0) → Compro | Pronta Entrega (0) → Transporte | Externo (0) → Transporte | Interno (0) → Triagem (0) → Fabricação | Fornecedor (0) → Armazenado (0) → Gravação | Interna (0) → Gravação | Externa (0) → Manuseio (0) → Expedição (0) → Transporte | Cliente (0) → Entregue (0) → Pendência (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Follow Up | Orçamentos (1954)**

- `[1430]` Análise | Perfil | Comprador — 0 itens (0/0): Análise | Perfil | Comprador (0) → Rastreio | Redes | Sociais (0) → Pontos | Conexão | Empatia (0) → Perfil | Comportamental | Comprador (0) → Levantamento | Objeções (0) → Levantamento | Dores | Cargo (0) → Levantamento | Dores | Ramo de Atividade (0) → Fluxo | Cadência | 01 (0) → Fluxo | Cadência | 02 (0) → Fluxo | Cadência | 03 (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[998]` Fluxo | Cadência | 01 — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1426]` Fluxo | Cadência | 02 — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1428]` Fluxo | Cadência | 03 — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Comercial | SDR (2010)**

- `[1290]` Vendas | Mensal | SDR — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1310]` Follow Up | SDR — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1312]` Listagem | Empresas | Prospecção — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Negócio Distribuído | Filiais / PAS (2274)**

- `[1744]` Separação | Filial — 26 itens (0/0): Pedidos (0) → Separar | Filial | PA (1) → Filial | PA (0) → Pedido | Separado | Filial | PA (25)[S] → Pendência (0)[F]

#### 2. Comercial — cadastros e inteligência de dados


**Empresas (Clientes) (1316)**

- `[278]` Cadastro | Empresas | CNPJá — 3415 itens (0/0): Filtro | Seleção (1) → Automação | CNPJá (0) → Validação | Dados (0) → Verificar | Duplicidade (1498) → Cadastrado | Realizado (411) → Empresa | Já Constava no CRM (1505) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[828]` Cadastro | Empresas | Raspagem | Instagram — 0 itens (0/0): Seleção | Instagram | Concorrente (0) → Automação | Raspagem (0) → Validação | Dados (0) → Verificar | Duplicidade (0) → Cadastrando (0) → Cadastrado | Realizado (0) → Pendências | Já Cadastrado (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[862]` Cadastro | Empresas | Raspagem | LinkedIn — 0 itens (0/0): Seleção | LinkedIn | Concorrente (0) → Automação | Raspagem (0) → Validação | Dados (0) → Verificar | Duplicidade (0) → Cadastrando (0) → Cadastro | Realizado (0) → Pendências | Já Cadastrado (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[832]` Cadastro | Empresas | Agente IA — 0 itens (0/0): Adicionar | Link | Info | Empresa (Cliente) (0) → Raspagem | Site (0) → Raspagem | Instagram (0) → Raspagem | LinkedIn (0) → Raspagem | Facebook (0) → Raspagem | Google Maps (0) → Automação | CNPJá (0) → Validação | Dados (0) → Verificar | Duplicidade (0) → Cadastrando (0) → Cadastro | Realizado (0) → Pendências | Já Cadastrado (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[884]` Atualização | Empresa | Dados | CNPJá — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Fornecedores (1320)**

- `[280]` Cadastro | Fornecedores | CNPJá — 400 itens (0/0): Filtro | Seleção (1) → Automação | CNPJá (0) → Validação | Dados (0) → Verificar | Duplicidade (32) → Cadastrando (0) → Cadastro | Realizado (335) → Pendências | Já Cadastradas (32) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[844]` Cadastro | Fornecedores | Raspagem | Instagram — 0 itens (0/0): Seleção | Link | Instagram (0) → Automação | Raspagem (0) → Cadastro | Realizado (0) → Verificar | Duplicidade (0) → Validação | Dados (0) → Cadastrando (0) → Pendências | Já Cadastradas (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[858]` Cadastro | Fornecedores | Raspagem | Amigos | Facebook — 0 itens (0/0): Seleção | Facebook (0) → Automação | Raspagem (0) → Validação | Dados (0) → Verificar | Duplicidade (0) → Cadastrando (0) → Cadastro | Realizado (0) → Pendências | Já Cadastradas (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[860]` Cadastro | Fornecedores | Raspagem | Amigos | Facebook — 0 itens (0/0): Seleção | Facebook (0) → Automação | Raspagem (0) → Validação | Dados (0) → Verificar | Duplicidade (0) → Cadastrando (0) → Cadastro | Realizado (0) → Pendências | Já Cadastradas (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[848]` Cadastro | Fornecedores | Google Maps — 0 itens (0/0): Seleção | Cidade | Google Maps (0) → Seleção | Ramo de Atividade (0) → Automação | Raspagem (0) → Validação | Dados (0) → Verificar | Duplicidade (0) → Cadastrando (0) → Cadastro | Realizado (0) → Pendências | Já Cadastradas (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[846]` Cadastro | Fornecedores | Agente IA — 190 itens (0/0): Adicionar | Link | Info | Fornecedor (2) → Raspagem | Site (0) → Raspagem | Instagram (0) → Raspagem | LinkedIn (0) → Raspagem | Google Maps (0) → Raspagem | Facebook (0) → Validação | Dados (0) → Automação | CNPJá (0) → Verificar | Duplicidade (0) → Cadastrando (1) → Cadastro | Realizado (153) → Pendências | Já Cadastradas (34) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[872]` Cadastro | Fornecedores | Planilhas — 1 itens (0/0): Adicionar | Planilha (1) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Transportadoras (1324)**

- `[282]` Cadastro | Transportadoras | CNPJá — 15 itens (0/0): Filtro | Seleção (2) → Automação | CNPJá (0) → Verificar | Duplicidade (3) → Cadastrando (0) → Cadastro | Realizado (7) → Pendências | Já Cadastrada (3) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[850]` Cadastro | Transportadoras | Guias — 0 itens (0/0): Site | Raspagem (0) → Automação | Raspagem | Site (0) → Validação | Dados (0) → Verificar | Duplicidade (0) → Cadastrando (0) → Cadastro | Realizado (0) → Pendências | Já Cadastrada (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[854]` Cadastro | Transportadoras | Agente IA — 0 itens (0/0): Requisição | Cadastro | Empresa (0) → Busca | Google (0) → Busca | Instagram (0) → Busca | Google Maps (0) → Busca | CNPJá (0) → Verificar | Duplicidade (0) → Cadastrando (0) → Cadastro | Realizado (0) → Pendências | Já Cadastrada (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Stakeholders (Empresas) (1328)**

- `[284]` ☑ Stakeholders | LinkedIn — 1463 itens (0/0): Seleção | Empresa + Departamentos (3) → ✨ Abra Cadabra (0) → Buscando Empresa (6) → Buscando Cargos (0) → Verificando Duplicidade (4) → Cadastrando Informações (9) → Departamento Não Encontrados (38) → Cadastro Realizado (1003) → Contato Já Cadastrado (297) → Bem sucedido (83)[S] → Mal sucedido (20)[F]
- `[856]` ✅ Stakeholders | Instagram — 0 itens (0/0): Link | Pessoa | Instagram (0) → Automação | Raspagem (0) → Validação | Dados (0) → Verificar | Duplicidade (0) → Cadastrando (0) → Cadastro | Realizado (0) → Pendências | Já Cadastrado (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[870]` ⚡ Agente IA | Stakeholders — 1 itens (0/0): Link | Pessoa | LinkedIn (0) → Automação | Raspagem (1) → Validação | Dados (0) → Verificar | Duplicidade (0) → Cadastrando (0) → Cadastro | Realizado (0) → Pendências | Já Cadastrado (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Produtos (1466)**

- `[440]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Colaboradores | Concorrentes | Fornecedores (1816)**

- `[864]` Cadastro | Colaboradores | Raspagem | LinkedIn — 0 itens (0/0): Seleção | LinkedIn | Concorrente | Fornecedor (0) → Automação | Colaboradores | Atuais (0) → Automação | Ex Colaboradores (0) → Validação | Dados (0) → Verificar | Duplicidade (0) → Cadastrando (0) → Cadastro | Realizado (0) → Pendências | Já Cadastradas (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Concorrentes | Inteligência Dados (1820)**

- `[866]` Cadastro | Concorrentes | Agente IA — 0 itens (0/0): Adicionar | Link | Info | Fornecedor (0) → Raspagem | Site (0) → Automação | CNPJá (0) → Raspagem | Instagram (0) → Raspagem | Google Maps (0) → Raspagem | LinkedIn (0) → Raspagem | Facebook (0) → Validação | Dados (0) → Verificar | Duplicidade (0) → Pendências | Já Cadastradas (0) → Cadastro | Realizado (0) → Cadastrando (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[868]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Modelagem | Concorrentes (1824)**

- `[886]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

#### 3. Orçamento / Arte


**Orçamento (7)**

- (lista única) — 7 itens: ⚠ Solicitações | Orçamento (6) → ⚡ Fazendo | Orçamento (0) → ✨ Solicitação | Layout (0) → ⚡ Revisão | Layout (0) → ⚠ Correção | Layout (0) → ⚡ Revisão PDF | Orçamento (0) → ✅ Enviar | Orçamento | Arte | Cliente (0) → ✳ Negociação | Valores | Prazos (0) → ⏱ Acompanhar | Follow Up (0) → ✅ Orçamento Aprovado | Sucesso!!! (1)[S] → ⚠ Infelizmente | Perdemos a Negociação (0)[F]

**Item | Orçamento (2284)**

- `[1756]` Pipeline padrão — 0 itens (0/0): MOCKUP | PENDENTE (0) → MOCKUP | EM CRIAÇÃO (0) → MOCKUP | AGUARDANDO APROVAÇÃO (0) → MOCKUP | APROVADO (0)[S] → MOCKUP | REPROVADO (0)[F]

**Cotações | Comercial (2018)**

- `[1306]` ✅ Cot | Pronta Entrega | Liso — 3 itens (0/0): ▶ Realizar Cotação (1) → ⚡ Levantamento | Fornecedores (0) → ✳ Lista | Transmissão | Fornecedores (0) → ⚡ Cotação | Automática (1) → ⚡ Cotação | Semi-Automática (0) → Ranking | Mais Barato (0) → Ranking | Mais Rápido (0) → ✅ Fornecedor | Selecionado (1)[S] → ⚠ Pendências (0)[F]
- `[1322]` ▶ Cot | Gravação — 4 itens (0/0): ▶ Realizar Cotação (2) → ⚡ Levantamento | Fornecedores (0) → ✳ Lista | Transmissão | Fornecedores (0) → ⚡ Cotação | Automática (0) → ⚡ Cotação | Semi-Automática (0) → Ranking | Mais Barato (0) → Ranking | Mais Rápido (0) → ✅ Fornecedor | Selecionado (2)[S] → ⚠ Pendências (0)[F]
- `[1314]` Cotação | Bonés — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1316]` Cotação | Camisetas — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1318]` Cotação | Eletrônicos — 1 itens (0/0): Iniciar (1) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1320]` Cotação | Importados — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1726]` ⏱ Histórico | Cot | Produto — 3 itens (0/0): Iniciar (3) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1728]` ⏱ Histórico | Cot | Gravação — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Cotação | Gravação | Comercial (2034)**

- `[1332]` Novo Pipeline — 1 itens (0/0): Iniciar (1) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Gravação (2272)**

- `[1734]` Pipeline Padrão — 4 itens (0/0): Iniciar (4) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Artes | Criação (1114)**

- `[52]` ✅ Artes | Criação | Coordenação — 3 itens (0/0): ⏱ Aguardando | Fila | Criação (1) → ▶ Fila | Criação | Layouts (0) → ⚠ Prioridades | Criação | Layout (0) → ⚡ Em Criação | Layout (0) → ⚠ Correção | Layout (0) → ⚡ Aprovação | Coordenador (0) → ✅ Aprovado | Coordenador (0) → ✳ Layout | Enviado | Vendedor (2) → ✨ Layout | Aprovado | Cliente (0)[S] → ⛔ Pendências (0)[F]
- `[56]` ✳ Artes | Criação | Designer — 2 itens (0/0): ▶ Fila | Criação | Layouts (0) → ⚠ Prioridades | Criação | Layout (0) → ⚡ Em Criação | Layout (0) → ⚠ Correção | Layout (0) → ⚡ Aprovação | Coordenador (0) → ✅ Aprovado | Coordenador (2) → ✨ Layout | Aprovado | Cliente (0)[S] → ⛔ Pendências (0)[F]
- `[1698]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1376]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Fechamento | O.S (1118)**

- `[54]` ✅ Fechamento | O.S — 1 itens (0/0): ▶ Solicitações | Fechamento (0) → ⏱ Fechamento | Programado (0) → ⚠ Fechamento | Urgente (0) → ⚡ Fechamento | Diário (0) → ✨ Realizando | Fechamento (0) → ⚠ Correção | Fechamento (0) → ⚡ Aprovação | Compras (0) → ✳ Fechamento | Aprovado (0) → ✅ Fechamento | Finalizado (1)[S] → ⛔ Pendências (0)[F]
- `[1268]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1462]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Ficha | Técnica | Artes | Fechamento (2042)**

- `[1336]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

#### 4. Compras


**Gestão | Compras (1186)**

- `[126]` Compras | Pronta Entrega | Liso — 7 itens (0/0): Compras | Pronta Entrega | Liso (2) → Pedido | Automático (1) → Pedido | Semi-Automático (0) → Pedido | Realizado | Aguardando Pagamento (2) → Pagamento | Validado | Fornecedor (1) → Solicitar | Cancelamento | Pedido (0) → Status | Pedido | Fornecedor (0) → Coleta/Entrega | Autorizada (1) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[384]` Compras | Fabricado | Personalizado — 1 itens (0/0): Compras | Fabricado | Personalizado (1) → Solicitações | Pagamento | Entrada (0) → Pagamento | Realizado (0) → Enviar | Pedido | Fornecedor (0) → Pedido | Enviado (0) → Fornecedor | Validou | Recebimento | Pedido | Pagamento (0) → Pedido | Produção (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[124]` Compras | Fabricado | Liso — 0 itens (0/0): Compras | Fabricado | Liso (0) → Solicitações | Pagamento | Entrada (0) → Pagamento | Realizado (0) → Enviar | Pedido | Fornecedor (0) → Pedido | Enviado (0) → Fornecedor | Validou | Recebimento | Pedido | Pagamento (0) → Pedido | Produção (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1464]` O.S | Gravação | Pronta Entrega | Liso — 0 itens (0/0): Enviar | O.S. | Gravação | Pronta Entrega | Liso (0) → O.S | Enviada | Gravação (0) → Gravação | Validou | Recebimento (0) → Produção | Programada (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1190]` Visão 360º | Compras — 0 itens (0/0): Planejamento | Compras (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Suprimentos | Compras (1370)**

- `[308]` Solicitações | Compra | Insumos — 1 itens (0/0): Solicitações | Compra (1) → Compras | Validadas (0) → Prazo | Urgente (0) → Prazo | Normal (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[408]` Cotação | Insumos — 0 itens (0/0): Cotação | Insumos | Pronta Entrega (0) → Lista | Transmissão | Fornecedores (0) → Cotação | Manual (0) → Resultado | Cotações (0) → Fornecedor | Selecionado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[410]` Cotação | Insumos | Fabricados — 0 itens (0/0): Cotação | Insumos | Fabricado (0) → Lista | Transmissão | Fornecedores (0) → Cotação | Manual (0) → Resultado | Cotações (0) → Fornecedor | Selecionado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[412]` Compra | Insumos | Pronta Entrega — 0 itens (0/0): Compras | Insumos | Pronta Entrega (0) → Pedido | Manual (0) → Pedido | Realizado | Aguardando | Pagamento (0) → Pagamento | Validado (0) → Aguardando | Liberação | Coleta (0) → Coleta | Autorizada (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[414]` Compra | Insumos | Fabricado — 0 itens (0/0): Compras | Insumos | Fabricado (0) → Solicitações | Pagamento (0) → Pagamento | Realizado (0) → Enviar | Pedido | Fornecedor (0) → Pedido | Enviado (0) → Fornecedor | Validou | Recebimento | Pedido | Pagamento (0) → Pedido | Produção (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Acompanhamentos | Compras (1440)**

- `[966]` Status | Pedidos | XBZ — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[968]` Status | Pedidos | Spot — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[970]` Status | Pedidos | Asia Import — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1448]` Status | Pedido | Pronta Entrega | Liso — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[386]` Fabricação | Produto | Personalizado — 1 itens (0/0): Acompanhar | Produção (1) → Aprovação | Peça Piloto (0) → Produção | Prazo | Normal (0) → Produção | Risco | Atraso (0) → Produção | Atrasada (0) → Pedido | Finalizado (0) → Solicitação | Pagamento | Restante (0) → Pagamento | Validado | Fornecedor (0) → Material | Liberado | Coleta | Entrega (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[392]` Fabricação | Produto | Liso — 0 itens (0/0): Acompanhar | Produção (0) → Aprovação | Peça Piloto (0) → Produção | Prazo | Normal (0) → Produção | Risco | Atraso (0) → Produção | Atrasada (0) → Pedido | Finalizado (0) → Solicitação | Pagamento | Restante (0) → Material | Liberado | Coleta (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[418]` Fabricação | Insumos — 0 itens (0/0): Acompanhar | Produção (0) → Aprovação | Peça Piloto (0) → Produção | Prazo | Normal (0) → Produção | Risco | Atraso (0) → Produção | Atrasada (0) → Pedido | Finalizado (0) → Solicitação | Pagamento | Restante (0) → Material | Liberado | Coleta (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Ordem | Serviço (1444)**

- `[404]` Fluxo | Ordem de Serviço — 0 itens (0/0): O.S. | Gravação (0) → O.S. | Fabricação (0) → Solicitação | Fechamento | Padrão (0) → Solicitação | Fechamento | Urgente (0) → Solicitação | Fechamento | Diário (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[406]` Ordem de Serviço | Gravação — 0 itens (0/0): Gravação | Selecionada | Enviar | O.S. (0) → O.S. | Enviada (0) → Gravação | Validou | Recebimento (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[394]` Ordem Serviço | Fabricação — 2 itens (0/0): O.S | Fabricação | Enviar (2) → O.S | Enviada (0) → Fornecedor | Validou | Recebimento (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Cotação | Compras (1998)**

- `[1254]` Planejamento | Compras — 0 itens (0/0): Solicitações | Compras | Revenda (0) → Compras | Tiragem | Adicionada (0) → Automação | Separação | Tipo | Produto (0) → Pronta Entrega | Liso (0) → Fabricado | Personalizado (0) → Fabricado | Liso (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1460]` Planejamento | Fechamento | O.S — 0 itens (0/0): Fila | Fechamento | Pedidos | Aprovados (0) → Fila | Fechamento | Diário (0) → Fila | Fechamento | Urgente (0) → Realizando | Fechamento (0) → Correção | Fechamento (0) → Fechamento | Em Aprovação | Compras (0) → Fechamento | Aprovado | Compras (0) → Fechamento | O.S. Finalizado (0) → Arquivo | Enviado | Fornecedor | Grav (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1256]` Cotação | Pronta Entrega | Liso — 3 itens (0/0): Cotação | Pronta Entrega | Liso (0) → Fluxo | Cotação | Fornecedores (2) → Fornecedor | Selecionado (1) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1258]` Cotação | Fabricado | Personalizado — 1 itens (0/0): Cotação | Fabricado | Personalizado (1) → Fluxo | Cotação | Fornecedores (0) → Fornecedor | Selecionado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1260]` Cotação | Fabricado | Liso — 0 itens (0/0): Cotação | Fabricado | Liso (0) → Fluxo | Cotação | Fornecedores (0) → Fornecedor | Selecionado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1458]` Cotação | Gravação — 0 itens (0/0): Cotação | Gravação (0) → Fluxo | Cotação | Gravação (0) → Fornecedor | Gravação | Selecionado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1450]` Visão 360º | Cotação — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Cotações | Fornecedores (2074)**

- `[1432]` Cotação | Fornecedores — 4 itens (0/0): Cotação | Fornecedores (0) → Levantamento | Fornecedores | Secundários (0) → Lista | Transmissão | Fornecedores (1) → Cotação | Semiautomática | Fornecedores (0) → Cotação | Automática | Fornecedor (1) → Ranking | Mais Barato (1) → Ranking | Mais Rápido (0) → Fornecedor | Selecionado (1) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1466]` Cotação | Gravação — 0 itens (0/0): Cotação | Gravação (0) → Levantamento | Fornecedores | Gravação (0) → Lista | Transmissão | Gravação (0) → Cotação | Semiautomática | Gravação (0) → Cotação | Automática | Gravação (0) → Ranking | Mais Barato (0) → Ranking | Mais Rápido (0) → Gravação | Selecionada (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1468]` Visão 360º | Cotações — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1442]` Histórico | Cotações | Fornecedores — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Solicitação | Revenda (2212)**

- `[1580]` ✅ Cot | Pronta Entrega | Liso — 46 itens (0/0): ▶ Solicitações | Compras (0) → ✨ Reunião | Alinhamento | Comercial (12) → ⚡ Levantamento | Fornecedores (2) → ✳ Lista | Transmissão | Fornecedores (4) → ⚡ Cotação | Automática (0) → ⚡ Cotação | Semi-automática (1) → Ranking + Barato (0) → Ranking + Rápido (0) → ✅ Fornecedor | Selecionado (27)[S] → ⚠ Pendências (0)[F]
- `[1590]` Cot | Fabricado | Personalizado — 3 itens (0/0): Solicitações | Compras (3) → Cotação | Fabricado | Personalizado (0) → Levantamento | Fornecedores (0) → Lista | Transmissão | Fornecedores (0) → Cotação | Automática (0) → Cotação | Semi-automática (0) → Ranking + Barato (0) → Ranking + Rápido (0) → Pendências (0) → Fornecedor | Selecionado (0)[S] → Mal sucedido (0)[F]
- `[1592]` Cot | Fabricado | Liso — 0 itens (0/0): Solicitações | Compras (0) → Cotação | Fabricado | Liso (0) → Levantamento | Fornecedores (0) → Lista | Transmissão | Fornecedores (0) → Cotação | Semi-automática (0) → Ranking + Barato (0) → Ranking + Rápido (0) → Pendências (0) → Fornecedor | Selecionado (0)[S] → Mal sucedido (0)[F]
- `[1594]` Cot | Gravação — 48 itens (0/0): ✅ Solicitações | Gravação (45) → Cotação | Gravação (0) → Levantamento | Fornecedores (1) → Lista | Transmissão | Fornecedores (1) → Cotação | Semi-automática (1) → Ranking + Barato (0) → Ranking + Rápido (0) → ✅ Fornecedor | Selecionado (0)[S] → ⚠ Pendências (0)[F]
- `[1632]` Homologação | Fornecedor — 0 itens (0/0): Validar | Fornecedor (0) → Validação | Dados | Receita (0) → Consulta | Escavador (0) → Consulta | Financeira (0) → Imagens | Google Street View (0) → Comentários | Google (0) → Info | Reclame Aqui (0) → Validação | Presencial | Motoboy (0) → Fornecedor | Validado (0)[S] → Risco de Fraude | Pendências (0)[F]
- `[1666]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1588]` ⏱ Histórico | Produto — 35 itens (0/0): Iniciar (35) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1730]` ⏱ Histórico | Gravação — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Ordem | Compra (2216)**

- `[1596]` ✅ Compras | Pronta Entrega | Liso — 27 itens (0/0): ✅ Ordem | Compra (0) → ⚡ Pedido | Automático (0) → ⚡ Pedido | Semi-automático (0) → ⏱ Pedido Realizado | Ag. Pagamento (1) → ✅ Pagamento Realizado (0) → ⚡ Enviar Pagamento | Fornecedor (0) → ✨ Pagamento Validado | Fornecedor (26)[S] → ⛔ Solicitar | Cancelamento | Pedido (0)[F]
- `[1598]` Compras | Fabricado | Personalizado — 0 itens (0/0): Ordem | Compra (0) → Solicitação | Pag | Entrada (0) → Enviar | Pedido | Fornecedor (0) → Pedido | Enviado (0) → Pedido | Produção (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1600]` Compras | Fabricado | Liso — 0 itens (0/0): Ordem | Compra (0) → Solicitação | Pag | Entrada (0) → Enviar | Pedido | Fornecedor (0) → Pedido | Enviado (0) → Pedido | Produção (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1668]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1604]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1738]` Pedidos Cancelados — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Acompanhamento | Pedidos (2226)**

- `[1606]` ✅ Pronta Entrega | Liso — 26 itens (0/0): ⚡ Status Pedido | Fornecedor (26) → ⚠ Pedido em Separação (0) → ⚠ Em Transporte | Fornecedor (0) → ✅ Liberado para Coleta (0) → ⏱ Em Rota de Entrega (0) → ✅ Solicitação | Transporte (0)[S] → ⛔ Pendências (0)[F]
- `[1608]` Fabricado | Personalizado — 0 itens (0/0): Pedido | Enviado | Fornecedor (0) → Produção | Prazo | Normal (0) → Produção | Risco | Atraso (0) → Produção | Atrasada (0) → Aprovação | Peça Piloto (0) → Pedido | Finalizado | Parcial (0) → Pedido | Finalizado | Total (0) → Solicitação | Pag | Restante (0) → Pedido | Liberado | Coleta | Entrega (0) → Pendências (0) → Solicitação | Transporte | Log | Compras (0)[S] → Mal sucedido (0)[F]
- `[1610]` Fabricado | Liso — 0 itens (0/0): Pedido | Enviado | Fornecedor (0) → Produção | Prazo | Normal (0) → Produção | Risco | Atraso (0) → Produção | Atrasada (0) → Aprovação | Peça Piloto (0) → Pedido | Finalizado | Total (0) → Pedido | Finalizado | Parcial (0) → Solicitação | Pag | Restante (0) → Pedido | Liberado | Coleta | Entrega (0) → Pendências (0) → Solicitação | Transporte | Log | Compras (0)[S] → Mal sucedido (0)[F]
- `[1614]` Gravação | Interna — 0 itens (0/0): O.S. | Enviada | Gravação (0) → Produção | Prazo | Normal (0) → Produção | Risco | Atraso (0) → Produção | Atrasada (0) → Aprovação | Peça Piloto (0) → Pedido | Finalizado | Total (0) → Pedido | Finalizado | Parcial (0) → Pedido | Liberado | Coleta | Entrega (0) → Pendências (0) → Solicitação | Transporte | Log | Compras (0)[S] → Mal sucedido (0)[F]
- `[1612]` Gravação | Externa — 0 itens (0/0): O.S. | Enviada | Gravação (0) → Produção | Prazo | Normal (0) → Produção | Risco | Atraso (0) → Produção | Atrasada (0) → Aprovação | Peça Piloto (0) → Pedido | Finalizado | Parcial (0) → Gravação | Finalizada | Total (0) → Pedido | Liberado | Coleta | Entrega (0) → Solicitação | Pagamento (0) → Pendências (0) → Solicitação | Transporte | Log | Compras (0)[S] → Mal sucedido (0)[F]
- `[1670]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1692]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Compras | Gravação (1366)**

- `[306]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

#### 5. Homologação (fornecedor, transportadora, motorista)


**Prospecção | Fornecedores (1806)**

- `[1252]` Prospecção | Fornecedores — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[826]` Validação | Fornecedores — 2 itens (0/0): Validar | Fornecedor (1) → Validação | Dados | Receita (0) → Consulta | Escavador (1) → Consulta | Financeira (0) → Imagens | Google Street View (0) → Comentários | Google (0) → Info | Reclame Aqui (0) → Validação | Presencial | Motoboy (0) → Fornecedor | Validado (0) → Risco de Fraude | Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Validação | Transporte (1810)**

- `[836]` Validação | Transportadora — 0 itens (0/0): Validar | Transportadora (0) → Validação | Dados | Receita (0) → Consulta | Escavador (0) → Consulta | Financeira (0) → Imagens | Google Street View (0) → Comentários | Google (0) → Info | Reclame Aqui (0) → Validação | Presencial | Motoboy (0) → Transportadora | Validada (0) → Risco de Fraude | Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1368]` Validação | Motorista | Terceirizado — 0 itens (0/0): Validação | Motorista (0) → Solicitação | Documentos | Motorista (0) → Chamada | Vídeo | Validando Identidade (0) → Consulta | Restrições | Jurídicas | Motorista (0) → Consulta | Restrições | Financeiras (0) → Motorista | Aprovado (0) → Consulta | Placa | Veículo (0) → Motorista | Reprovado (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

#### 6. Triagem / Estoque


**Recebimento | Estoque (2178)**

- `[1516]` ✔ Recebimento — 2 itens (0/0): ✅ Remessa | Entrada (0) → ❎ Separação | Pedidos (0) → ⚠ Pedidos | Desagrupados (1) → ⚡ Conferência | Pedido (0) → ⚠️ Divergência | Pedido (0) → ☑ Enviado | Triagem (1) → ⛔ Pedido | Parcial (0) → ✅ Armazenagem (0)[S] → ❌ Pendência (0)[F]
- `[1568]` ⚡ Triagem | Itens — 1 itens (0/0): ⌚ Triagem | Programada (0) → ⚡ Triagem | Urgente (0) → ⚡ Triagem | Diária (0) → ✳ Em Triagem (0) → ⛔ Repescagem | Triagem (0) → ⚡ Relatório | Final (0) → ⚠ Desagrupar | Ítens (1) → ♻ Ítens | Conserto | Interno (0) → ✅ Peças | Aprovadas (0)[S] → ❌ Peças | Reprovadas (0)[F]
- `[1570]` ♻ Conserto | Interno — 0 itens (0/0): ⌚ Conserto | Programado (0) → ⚡ Conserto | Urgente (0) → ⌛ Conserto | Diário (0) → ✅ Pedido em Conserto (0) → ✅ Peças | Consertadas (0)[S] → ❌ Peças | Sem Conserto (0)[F]
- `[1566]` ⚠ Trocas | Itens — 0 itens (0/0): Solicitações | Troca (0) → Validar | Trocas (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1572]` ❌ Devolução | Itens — 1 itens (0/0): Solicitações | Devolução (1) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1708]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1706]` ⏱ Histórico — 1 itens (0/0): Iniciar (1) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Armazenagem | Estoque (2186)**

- `[1530]` ✅ Armazenagem | Entrada — 1 itens (0/0): Solicitação | Armazenagem (1) → Local | Armazenagem (0) → ✅ Disponível (0) → ⚠️ Reservado (0) → ⛔ Ocupado (0) → Em Movimentação (0) → ✅ Armazenado (0)[S] → ❌ Pendência (0)[F]
- `[1562]` ♻ Armazenagem | Saída — 1 itens (0/0): Solicitação | Programada (0) → Solicitação | Urgente (1) → Solicitação | Diária (0) → Material | Trânsito (0) → Material | Entregue | Destino (0) → ✅ Solicitação | Concluida (0)[S] → ⛔ Solicitação | Cancelada (0)[F]
- `[1662]` ⚡ Solicitação | Material — 1 itens (0/0): ⏱ Solicitação | Programada (0) → ⚠ Solicitação | Urgente (0) → ⚡ Solicitação | Diária (0) → ✨ Material | Trânsito | Movimento (1) → ✅ Material | Entregue | Destino (0) → ✅ Solicitação | Concluida (0)[S] → ⛔ Solicitação | Cancelada (0)[F]
- `[1552]` Porta Pallet | PP01 — 1 itens (0/0): PP01 | Seção 01 (0) → PP01 | Seção 02 (0) → PP01 | Seção 03 (1) → PP01 | Seção 04 (0) → PP01 | Seção 05 (0) → PP01 | Seção 06 (0) → PP01 | Seção 07 (0) → PP01 | Seção 08 (0) → PP01 | Seção 10 (0) → PP01 | Seção 09 (0) → PP01 | Seção 10 (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1554]` Porta Pallet | PP02 — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1556]` Porta Pallet | PP03 — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1714]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1564]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Inventário | Estoque (2194)**

- `[1534]` Inventário — 0 itens (0/0): Estoque | Planejado (0) → 1ª Contagem (0) → 2ª Contagem (0) → 3ª Contagem (0) → Divergência (0) → Ajustado (0) → Concluído (0)[S] → Mal sucedido (0)[F]

**Compras | Estoque/Triagem (1404)**

- `[324]` Trocas | XBZ — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[726]` Devoluções | XBZ — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[770]` Trocas | Geral — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[772]` Devoluções | Geral — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Estoque | Entrada (1478)**

- `[734]` Entrada | Classificação — 8 itens (0/0): Recebimento | Mercadoria (1) → Desmembrar | Pedidos (0) → Conferência | Produtos | Recebidos (4) → Entrada | Revenda | Liso (1) → Entrada | Revenda | Personalizado (1) → Entrada | Estoque | Liso (0) → Entrada | Suprimento (0) → Pendências (0) → Bem sucedido (1)[S] → Mal sucedido (0)[F]
- `[462]` Entrada | Revenda | Liso — 3 itens (0/0): Entrada | Revenda | Liso (0) → Triagem (0) → Peças | Aprovadas | Triagem (1) → Separação | Embalagem | Armazenamento (0) → Entrada | Estoque | Sistema (1) → Impressão | Etiquetas | Código Barra (0) → Armazenamento (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (1)[F]
- `[464]` Entrada | Revenda | Personalizado — 0 itens (0/0): Entrada | Revenda | Personalizado (0) → Separação | Embalagem | Armazenamento (0) → Entrada | Estoque | Sistema (0) → Armazenamento (0) → Impressão | Etiquetas | Código Barra (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[456]` Entrada | Suprimentos — 0 itens (0/0): Entrada | Suprimentos (0) → Triagem | Suprimentos (0) → Peças | Aprovadas (0) → Separação | Embalagem | Armazenamento (0) → Entrada | Estoque | Sistema (0) → Impressão | Etiquetas | Código Barra (0) → Armazenamento (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[460]` Entrada | Estoque | Liso — 0 itens (0/0): Entrada | Estoque | Liso (0) → Triagem (0) → Peças | Aprovadas (0) → Separação | Embalagem | Armazenamento (0) → Entrada | Estoque | Sistema (0) → Armazenamento (0) → Impressão | Etiquetas | Código Barra (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1192]` Visão 360º | Estoque — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Triagem (1482)**

- `[458]` Triagem — 1 itens (0/0): Fila | Aguardando | Triagem (0) → Material | Triagem (0) → Peças | Aprovadas (0) → Peças | Reprovadas (1) → Conserto | Interno (0) → Peças | Recuperadas (0) → Trocar | Material (0) → Devolver | Material (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[642]` Conserto | Interno — 0 itens (0/0): Solicitações | Conserto | Interno (0) → Conserto | Costura (0) → Conserto | Pintura (0) → Conserto | Colagem (0) → Conserto | Polimento (0) → Conserto | Substituição | Peças (0) → Material | Conserto (0) → Conserto | Finalizado (0) → Peças | Consertadas (0) → Peças | Reprovadas (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[652]` Liberação | Gravação — 0 itens (0/0): Liberação | Total | Gravação (0) → Liberação | Parcial | Gravação (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1194]` Visão 360º | Triagem — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Estoque | Saída (1486)**

- `[466]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Trocas | Devoluções (1494)**

- `[470]` Trocas | XBZ — 0 itens (0/0): Solicitações | Troca | XBZ (0) → Validar | Trocas (0) → Enviar | E-mail | Solicitando | Troca (0) → Troca | Aprovada (0) → Preparar | Material | Troca (0) → Enviar | Material | XBZ (0) → Material | Recebido | XBZ (0) → Crédito | Troca | Liberado (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[774]` Devoluções | XBZ — 0 itens (0/0): Solicitações | Devolução | XBZ (0) → Validar | Devolução (0) → Enviar | Email | Solicitando | Devolução (0) → Devolução | Aprovada (0) → Enviar | Material | XBZ (0) → Preparar | Material | Devolução (0) → Material | Recebido | XBZ (0) → Crédito | Devolução | Liberado (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[710]` Trocas | Geral — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[776]` Devoluções | Geral — 0 itens (0/0): Iniciar (0) → Preparar (0) → Emitir | Nota | Devolução (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**REQ | Materiais | Estoque/Triagem (1686)**

- `[724]` Requisições | Revenda | Liso — 2 itens (0/0): Solicitações | Urgente (2) → Solicitações | Diária (0) → Solicitações | Programadas (0) → Material | A Caminho (0) → Material | Entregue (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[738]` Requisições | Revenda | Personalizado — 0 itens (0/0): Solicitações | Urgente (0) → Solicitações | Diária (0) → Solicitações | Programadas (0) → Material | A Caminho (0) → Material | Entregue (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[728]` Requisições | Suprimentos — 0 itens (0/0): Solicitações | Urgente (0) → Solicitações | Diária (0) → Solicitações | Programadas (0) → Material | A Caminho (0) → Material | Entregue (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1196]` Visão 360º | Requisições — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Ficha | Técnica | Triagem (2046)**

- `[1338]` Novo Pipeline — 1 itens (0/0): Iniciar (1) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

#### 7. Gravação / Produção


**Fiber | Laser (1284)**

- `[1112]` ✅ Planejamento | Fiber | Laser — 2 itens (0/0): ▶ Criar | Agendamento (1) → ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F] → ✅ Em Gravação (1) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0)
- `[262]` Studio | FB01 — 6 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (5) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (1) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1078]` Studio | FB02 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1080]` Studio | FB03 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1082]` Studio | FB04 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1740]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1742]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Laser | CO2 (1288)**

- `[1344]` Planejamento | Laser CO2 — 3 itens (0/0): ▶ Criar | Agendamento (2) → ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (0) → ✅ Em Gravação (1) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[264]` Studio | LC01 — 3 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (3) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1086]` Studio | LC02 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]

**Laser | UV (1292)**

- `[1346]` Planejamento | Laser UV — 3 itens (0/0): ▶ Criar | Agendamento (2) → ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (0) → ✅ Em Gravação (1) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[266]` Studio | LUV01 — 2 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (1) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]

**Silk | Têxtil (1296)**

- `[268]` ✅ Planejamento | Silk | Têxtil — 13 itens (0/0): ▶ Criar | Agendamento (7) → ⏱ Material | Agendado (2) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (1) → ✨ Material Finalizado (2) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1660]` Studio | ST01 — 6 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (5) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (1)[S] → ⛔ Pendências (0)[F]
- `[760]` Studio | ST02 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[762]` Studio | ST03 — 2 itens (0/0): ⏱ Material | Agendado (1) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[764]` Studio | ST04 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1100]` Studio | ST05 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1102]` Studio | ST06 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1104]` Studio | ST07 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1106]` Studio | ST08 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1108]` Studio | ST09 — 3 itens (0/0): ⏱ Material | Agendado (1) → ⚡ Gravação Urgente (1) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1690]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → ⛔ Pendências (0)[F]
- `[1664]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → ⛔ Pendências (0)[F]

**Silk | Vinílico/UV | Plano (1300)**

- `[270]` Planejamento | Silk | Vinílico/UV | Plano — 5 itens (0/0): ▶ Criar | Agendamento (4) → ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1114]` Studio | SVP01 — 5 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (5) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1116]` Studio | SVP02 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1118]` Studio | SVP03 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1340]` Studio | SVP04 — 2 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (2) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1342]` Studio | SVP05 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]

**Silk | Vinílico/UV | Rotativo (1304)**

- `[1110]` Planejamento | Silk | Vinílico/UV | Rotativo — 3 itens (0/0): ▶ Criar | Agendamento (2) → ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (0) → ✅ Em Gravação (1) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[272]` Studio | SVR01 — 3 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (2) → ✅ Em Gravação (1) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1088]` Studio | SVR02 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1090]` Studio | SVR03 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1092]` Studio | SVR04 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1094]` Studio | SVR05 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]

**Tampografia (1308)**

- `[1126]` ✅ Planejamento | Tampografia — 2 itens (0/0): ▶ Criar | Agendamento (1) → ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[274]` Studio | TP01 — 2 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (2) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1120]` Studio | TP02 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1122]` Studio | TP03 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1124]` Studio | TP04 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]

**Hot Stamping (1312)**

- `[276]` Planejamento | Hot Stamping — 2 itens (0/0): ▶ Criar | Agendamento (1) → ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1128]` Studio | HS01 — 2 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (2) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]

**Prensa Térmica (1970)**

- `[1132]` Planejamento | Prensa Térmica — 2 itens (0/0): ▶ Criar | Agendamento (1) → ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1134]` Studio | PRT-01 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1136]` Studio | PRT-02 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1138]` Studio | PRT-03 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1140]` Studio | PRT-04 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1142]` Studio | PRT-05 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1144]` Studio | PRT-06 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1146]` Studio | PRT-07 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1148]` Studio | PRT-08 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1150]` Studio | PRT-09 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1152]` Studio | PRT-10 — 1 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1154]` Studio | PRT-11 — 2 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (2) → ✅ Em Gravação (0) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]

**Silk | Decalque (2050)**

- `[1356]` Planejamento | Silk | Decalque — 2 itens (0/0): ▶ Criar | Agendamento (1) → ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (0) → ✅ Em Gravação (1) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]
- `[1362]` Studio | SD01 — 2 itens (0/0): ⏱ Material | Agendado (0) → ⚡ Gravação Urgente (0) → ✳ Gravação Diária (1) → ✅ Em Gravação (1) → ⚠ Aprovação | Peça Piloto (0) → ✨ Material Finalizado (0) → ✅ Material Coletado (0)[S] → ⛔ Pendências (0)[F]

**DTF | Têxtil (1698)**

- `[766]` Impressão | DTF | Têxtil — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**DTF | UV (1778)**

- `[796]` Impressão | DTF | UV — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Gravação | Telas | Clichês (1702)**

- `[1358]` Planejamento | Telas — 0 itens (0/0): Fila | Agendamento (0) → Material | Agendado (0) → Material | Produção (0) → Material | Finalizado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[768]` Gravação | Telas — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1360]` Planejamento | Clichês — 0 itens (0/0): Fila | Agendamento (0) → Material | Agendado (0) → Material | Produção (0) → Material | Finalizado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[802]` Gravação | Cliché — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Corte | Mídia (1974)**

- `[1348]` Planejamento | Corte | Mídia — 0 itens (0/0): Fila | Agendamento (0) → Material | Agendado (0) → Material | Produção (0) → Material | Finalizado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1156]` Studio | CM01 — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1160]` Studio | CM02 — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1188]` Studio | CM03 — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Sublimação | Caneca (1978)**

- `[1352]` Planejamento | Sublimação | Caneca — 0 itens (0/0): Fila | Agendamento (0) → Material | Agendado (0) → Material | Produção (0) → Material | Finalizado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1158]` Studio | SC01 — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1216]` Studio | SC02 — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Decalque | Forno (1988)**

- `[1354]` Planejamento | Decalque | Forno — 0 itens (0/0): Fila | Agendamento (0) → Material | Agendado (0) → Material | Produção (0) → Material | Finalizado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1172]` Silk | Decalque | Studio | SD01 — 0 itens (0/0): Nome (0) → Nome (0) → Nome (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1174]` Aplicação | Decalque | Studio | AP01 — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1186]` Aplicação | Decalque | Studio | AP02 — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1176]` Forno | Decalque | FN01 — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1178]` Forno | Decalque | FN02 — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1180]` Forno | Decalque | FN03 — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1182]` Forno | Decalque | FN04 — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Aplicação | Mídia (1992)**

- `[1350]` Planejamento | Aplicação | DTF-UV / Decalque — 0 itens (0/0): Fila | Agendamento (0) → Material | Agendado (0) → Material | Produção (0) → Material | Finalizado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1210]` Studio | AP01 — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1212]` Studio | AP02 — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1214]` Studio | AP03 — 0 itens (0/0): Fila | Gravação (0) → Gravação | Diária (0) → Em Gravação (0) → Aprovação | Peça Piloto (0) → Gravação | Finalizada (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**REQ | Materiais | Gravação (1756)**

- `[786]` Novo Pipeline — 0 itens (0/0): Solicitações | Urgente (0) → Solicitações | Diária (0) → Solicitações | Programadas (0) → Material | a Caminho (0) → Material | Entregue (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Ficha | Técnica | Gravação (1958)**

- `[1000]` Ficha Técnica | Gravação | Silk Têxtil — 2 itens (0/0): Iniciar (2) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1004]` Ficha Técnica | Gravação | Silk | Vinílico | Plano — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1008]` Ficha Técnica | Gravação | Silk | Vinílico | Rotativo — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1006]` Ficha Técnica | Gravação | Silk | UV | Plano — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1010]` Ficha Técnica | Gravação | Silk | UV | Rotativo — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1012]` Ficha Técnica | Gravação | Fiber | Laser — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1022]` Ficha Técnica | Gravação | Laser | UV | Rotativo — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1014]` Ficha Técnica | Gravação | Fiber | Laser | Rotativo — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1016]` Ficha Técnica | Gravação | Laser | CO2 — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1018]` Ficha Técnica | Gravação | Laser | CO2 | Rotativo — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1020]` Ficha Técnica | Gravação | Laser | UV — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1024]` Ficha Técnica | Gravação | Laser | UV | Rotativo — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1026]` Ficha Técnica | Gravação | Tampografia — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1028]` Ficha Técnica | Gravação | Hot Stamping — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1030]` Ficha Técnica | Gravação | DTF | Têxtil — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1032]` Ficha Técnica | Gravação | DTF | UV — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1034]` Ficha Técnica | Gravação | Sublimação — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1038]` Ficha Técnica | Gravação | Telas — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

#### 8. Manuseio


**Gestão | Manuseio (1518)**

- `[492]` Planejamento | Times — 0 itens (0/0): Fila | Manuseio (0) → Manuseio | Agendado (0) → Manuseio | Urgente (0) → Manuseio | Diário (0) → Em Manuseio (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1682]` Time | Manu 01 — 0 itens (0/0): Fila | Manuseio (0) → Manuseio Diário (0) → Em Manuseio (0) → Aprovação | Peça Piloto (0) → Manuseio | Finalizado (0) → Registro | Percas (0) → Material | Liberado Coleta (0) → Contagem (0) → ✅ Material | Coletado (0)[S] → ⚠ Pendências (0)[F]
- `[742]` Manu | 02 — 0 itens (0/0): Fila | Manuseio (0) → Manuseio | Diário (0) → Em Manuseio (0) → Aprovação | Peça Piloto (0) → Manuseio | Finalizado (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[744]` Manu | 03 — 0 itens (0/0): Fila | Manuseio (0) → Manuseio | Diário (0) → Em Manuseio (0) → Aprovação | Peça Piloto (0) → Manuseio | Finalizado (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[746]` Manu | 04 — 0 itens (0/0): Fila | Manuseio (0) → Manuseio | Diário (0) → Em Manuseio (0) → Aprovação | Peça Piloto (0) → Manuseio | Finalizado (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[748]` Manu | 05 — 0 itens (0/0): Fila | Manuseio (0) → Manuseio | Diário (0) → Em Manuseio (0) → Aprovação | Peça Piloto (0) → Manuseio | Finalizado (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[750]` Manu | 06 — 0 itens (0/0): Fila | Manuseio (0) → Manuseio | Diário (0) → Em Manuseio (0) → Aprovação | Peça Piloto (0) → Manuseio | Finalizado (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[752]` Manu | 07 — 0 itens (0/0): Fila | Manuseio (0) → Manuseio | Diário (0) → Em Manuseio (0) → Aprovação | Peça Piloto (0) → Manuseio | Finalizado (0) → Nome (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[754]` Manu | 08 — 0 itens (0/0): Fila | Manuseio (0) → Manuseio | Diário (0) → Em Manuseio (0) → Aprovação | Peça Piloto (0) → Manuseio | Finalizado (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[756]` Manu | 09 — 0 itens (0/0): Fila | Manuseio (0) → Manuseio | Diário (0) → Em Manuseio (0) → Aprovação | Peça Piloto (0) → Manuseio | Finalizado (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[758]` Manu | 10 — 0 itens (0/0): Fila | Manuseio (0) → Manuseio | Diário (0) → Em Manuseio (0) → Aprovação | Peça Piloto (0) → Manuseio | Finalizado (0) → Registro | Percas (0) → Material | Liberado | Coleta (0) → Material | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Conserto | Interno (1744)**

- `[780]` Solicitações | Conserto — 0 itens (0/0): Solicitações | Conserto (0) → Consertos | Diário (0) → Consertos | Urgente (0) → Material | Em Conserto (0) → Material | Consertado (0) → Material | Sem Conserto (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Box | Manuseio (2264)**

- `[1678]` Box | Entrada — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Nome (0) → Nome (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1680]` Box | Saída — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

#### 9. Logística / Expedição


**Planejamentos | Log (1452)**

- `[424]` ✅ Planejamento | Transporte — 43 itens (0/0): Solicitações | Planejamento (41) → Levantamento | Transportadoras (1) → Lista | Transmissão | Transportadoras (0) → Cotação | Automática (1) → Cotação | Semi-Automática (0) → Ranking + Barato (0) → Ranking + Rápido (0) → Pré-Selecionada (0)[S] → Pendências (0)[F]
- `[1208]` Visão 360º | Logística — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1748]` Transportadora | Pre-Selecionada — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1746]` ⏱ Histórico | Cotação — 30 itens (0/0): Iniciar (28) → Preparar (0) → Aprovação (0) → Bem sucedido (2)[S] → Mal sucedido (0)[F]

**Cotações | Log (1218)**

- `[188]` ✅ Cotações | Log — 22 itens (0/0): Material Liberado | Transporte/Cotação (0) → Levantamento | Transportadoras (0) → Lista / Transmissão | Transportadoras (0) → Cotação | Automática (0) → Cotação | Semi-Automática (0) → Ranking (0) → Transporte Selecionado (22)[S] → Pendências (0)[F]
- `[1672]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1652]` ⏱ Histórico — 868 itens (0/0): Iniciar (868) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Coletas | Log (1222)**

- `[190]` ✅ Coleta | Transportadoras — 4 itens (0/0): Agendamento Coleta | Transportadoras (3) → Solicitação Coleta (0) → Coleta Agendada (0) → Aguardando Coleta (0) → Coleta Realizada (0) → Solicitação | Pagamento (0) → Material Recebido | Transportadora / Cliente (1)[S] → Pendências (0)[F]
- `[1654]` ▶ Coleta | Motorista Terceirizado — 0 itens (0/0): Localizar | Motorista Terceirizado (0) → Motorista Contratado (0) → Validar Motorista (0) → Aguardando Coleta | Motorista / Terceirizado (0) → Coleta Realizada (0) → Material Recebido | Transportadora / Cliente (0) → Solicitação | Pagamento (0) → Material Recebido | Transportadora / Cliente (0)[S] → Pendências (0)[F]
- `[202]` ⚡ Programar | Coletas — 1 itens (0/0): Transporte | Selecionado (0) → Solicitar | Emissão | Nota Fiscal (1) → Nota Fiscal | Emitida (0) → Material | Liberado | Coleta (0) → Análise | Prazos (0) → Coleta | Transportadoras (0) → Coleta | Lalamove (0) → Coleta | Terceirizados (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1674]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1658]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Pagamentos | Log (1226)**

- `[192]` Solicitações | Pagamento | Logística — 2 itens (0/0): Solicitações | Pagamento | Logística (2) → Pagamentos | Realizados (0) → Comprovante | Pagamento | Enviado (0) → Pagamento | Validado | Beneficiário (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1048]` Histórico | Pagamentos | Log — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Acompanhamentos | Log (1230)**

- `[194]` ✅ Acompanhamento | Transportadoras — 22 itens (0/0): Material | Recebido/Coletado | Transportadora (6) → Material Trânsito | Transportadora (0) → Em Trânsito | Normal (0) → Em Trânsito | Risco de Atraso (0) → Em Trânsito | Atrasado (0) → Material | Entregue (16) → Entrega | Finalizada (0)[S] → Pendências (0)[F]
- `[880]` Acompanhamento | Automático | API | Transportadoras — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[882]` Acompanhamento | Manual | Transportadoras — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1676]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1656]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Entregas | Log (1234)**

- `[212]` ✅ Seleção | Entrega — 0 itens (0/0): Chegou | Filial Destino (0) → Reanálise de Prazos (0) → Entrega | Transportadora (0) → Entrega | Motorista | Terceirizado (0) → Entrega | Lalamove (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[214]` Entrega | Transportadora — 1 itens (0/0): ▶ Entrega | Transportadora (1) → ✅ Em Rota de Entrega (0) → ⚠ Entrega | Risco de Atraso (0) → ⛔ Entrega | Atrasada (0) → ✨ Material Entregue (0)[S] → ⚠ Pendências (0)[F]
- `[216]` Entrega | Motorista Terceirizado — 0 itens (0/0): Entrega | Motorista | Terceirizado (0) → Notificar | Transportadora | Coleta (0) → Localizar | Motorista | Terceirizado (0) → Motorista | Contratado (0) → Validar | Motorista (0) → Criar | Autorização | Retira (0) → Enviar | Autorização (0) → Validar | Recebimento | Autorização (0) → Aguardando | Coleta | Motorista | Terceirizado (0) → Coleta | Realizada (0) → Material | Entregue | Cliente (0) → Material | Entregue | Cliente (0) → Solicitações | Pagamento (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[218]` Validação | Motorista Terceirizado — 0 itens (0/0): Validação | Motorista (0) → Solicitação | Documentos | Motorista (0) → Chamada | Vídeo | Validando Identidade (0) → Consulta | Restrições | Jurídicas | Motorista (0) → Consulta | Restrições | Financeiras (0) → Motorista | Aprovado (0) → Motorista | Reprovado (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1696]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1694]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Lalamove (1690)**

- `[730]` ✅ Lalamove | Automático — 11 itens (0/0): Solicitações | Lalamove (4) → Agrupar | Pedidos (0) → Pedido | Lalamove (3) → Cotação (1) → Fazer Pedido (0) → Encontrando Motorista (0) → Acrescentar | Taxa Urgência (0) → Motorista a Caminho | Coleta (1) → Trocar Motorista (0) → Cancelar Pedido (0) → Pendências | Fora Rota | Parado | Risco Atraso (0) → Pedido Coletado (0) → Motorista a Caminho | Entrega (0) → Pedido | Entregue (0) → Solicitações | Pagamento (0) → Pedidos | Declinados (0) → Pedido | Entregue (2)[S] → Pedidos | Declinados (0)[F]
- `[1406]` ▶ Lalamove | Manual — 0 itens (0/0): Solicitação | Lalamove | Manual (0) → Coleta | Solicitada | Aplicativo (0) → Motorista | Aceitou | Corrida (0) → Coleta | Realizada (0) → Material | Entregue | Destinatário (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[876]` ⚡ Agendamentos | Lalamove — 0 itens (0/0): Solicitação | Agendamento | Lalamove (0) → Validação | Dados (0) → Cotação (0) → Solicitar | Agendamento da Corrida (0) → Corrida | Agendada | Sistema (0) → Corrida | Agendada | Motorista Aceitou (0) → Trocar | Motorista (0) → Cancelar | Pedido (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[878]` ⏱ Histórico — 0 itens (0/0): Concluídos (0) → Cancelados (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Expedição | Entradas (1502)**

- `[474]` ✅ Recebimento — 1 itens (0/0): ▶ Material Trânsito | Expedição (0) → ⚡ Material Trânsito | Diário (0) → ⚠ Remessa Recebida | Conferência (0) → ✅ Remessa Conferida | Liberado (0) → ⚡ Enviado | Estoque / Triagem (0) → ✅ Material Entregue | Estoque / Triagem (1)[S] → ⛔ Pendências (0)[F]
- `[1702]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1474]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Expedição | Saídas (1506)**

- `[476]` Despachar | Material — 3 itens (0/0): Material Liberado | Expedição (0) → Contagem (0) → Agrupar | Ítens | Pedido (2) → Pedido | Reagrupado (0) → Seleção Presente | Comprador (0) → Material | Finalizado | Relatório | Final (0) → Impressão | Nota Fiscal | Etiquetas (1) → Conferência | Final (0) → Material | Armazenado | Box (0) → Material | Coletado (0) → Bem sucedido (0)[S] → ⛔ Pendências (0)[F]
- `[1752]` Despachar | Material | Filial — 0 itens (0/0): Material Liberado | Expedição (0) → Contagem (0) → Seleção Presente | Comprador (0) → Material | Finalizado | Relatório | Final (0) → Impressão | Nota Fiscal | Etiquetas (0) → Conferência | Final (0) → Material | Armazenado | Box (0) → Material | Coletado (0) → Bem sucedido (0)[S] → ⛔ Pendências (0)[F]
- `[1476]` Coletas | Expedição — 1 itens (0/0): Expedição | Futura (0) → Expedição | Diária (1) → Expedição | Atrasada (0) → Pedido | Coletado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1704]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1046]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Box | Expedição | Saídas (1510)**

- `[478]` Box | Saída | Exp | 01/08 — 2 itens (0/0): Box | 01 (1) → Box | 02 (0) → Box | 03 (0) → Box | 04 (0) → Box | 05 (0) → Box | 06 (0) → Box | 07 (0) → Box | 08 (0) → Material | Coletado | Transportadora | Lalamove (1) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1044]` Box | Saída | Exp | 09/16 — 0 itens (0/0): Box | 09 (0) → Box | 10 (0) → Box | 11 (0) → Box | 12 (0) → Box | 13 (0) → Box | 14 (0) → Box | 15 (0) → Box | 16 (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[960]` Box | Manuseio | Expedição — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1202]` Visão 360º | Box | Expedição — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1712]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1710]` ⏱ Histórico — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

#### 10. Financeiro (contas a pagar, a receber, controladoria)


**Análise | Cadastro (2006)**

- `[1270]` ✅ Análise | Cadastro | Clientes — 0 itens (0/0): ⚠ Solicitação | Análise | Cadastro | Clientes (0) → ⚡ Validação | Dados Receita (0) → ⚡ Consulta | Escavador (0) → ⚡ Consulta | Financeira (0) → ✅ Crédito Aprovado (0)[S] → ⛔ Crédito Reprovado (0)[F]
- `[1718]` ✅ Análise | Cadastro | Fornecedores — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1720]` ✅ Análise | Cadastro | Transportadoras — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Contas a Pagar | Diário (1136)**

- `[104]` ✅ Contas | Pagar | PIX — 68 itens (0/0): ⚠ Solicitação | Pag | Urgente (4) → ⚡ Solicitação | Pag | Diário (2) → ⚠ Automação | Validar | PIX (1) → ✅ Pagamento | Autorizados (1) → ⚡ Pagamento | Automático (33) → ⚠ Pagamento | Manual (6) → ⚠ Pagamento | Não Realizado (13) → ✅ Pagamento | Realizado (5) → ▶ Enviar | Comprovante | Pag (3) → ✨ Arquivar | Comprovante | Pag (0) → ✨ Arquivar | Comprovante | Pag (0)[S] → ⛔ Pendências (0)[F]
- `[912]` ✅ Contas | Pagar | Boletos — 16 itens (0/0): Solicitações | Pagamento (1) → Pagamentos | Validados | Autorizados (0) → Pagamento | Automático (4) → Pagamento | Manual (2) → Pagamento | Não Realizado (5) → Pagamento | Realizado (2) → Envio | Comprovante | Pagamento (2) → Comprovante | Enviado (0) → ✨ Arquivar | Comprovante | Pag (0)[S] → ⛔ Pendências (0)[F]
- `[1366]` ⚡ Solicitações | Pagamento | PIX — 2 itens (0/0): ▶ Solicitação | Pagamento (1) → ⚠ Solicitação | Pag | Urgente (1) → ⚡ Solicitação | Pag | Diário (0) → ✅ Pagamento | Realizado (0) → ⛔ Pagamento | Não Autorizado (0) → ▶ Enviar Comprovante | Favorecido (0)[S] → ⛔ Pendências (0)[F]
- `[1220]` ⏱ Histórico | Pagamentos — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1700]` ⛔ Pendências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Créditos | Fornecedores (1752)**

- `[784]` Créditos | XBZ — 1 itens (0/0): Crédito Disponível (1) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Contas a Pagar | Futuro (1878)**

- `[1374]` Contas | Pagar | Futuras — 3 itens (0/0): Contas | Pagar | Futuras (3) → Contas | Pagar | Futuras | Agendadas (0) → Contas | Pagar | Futuras | Pag | Parcial (0) → Contas | Pagar | Futuras | Pag | Quitadas (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[918]` Boletos a Vencer — 0 itens (0/0): Caixa Entrada | Análise (0) → Pagamento | Validade (0) → Pagamento | Não | Validado (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[920]` Impostos a Vencer — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Gestão | Contas | Pagar (1946)**

- `[980]` Novo Pipeline — 1 itens (0/0): Iniciar (1) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Contas a Pagar Exemplo (2268)**

- `[1732]` Pipeline padrão — 2 itens (0/0): Aguardando Pagamento (1) → Gerar Cobrança no Asaas (0) → Erro na Emissão do Boleto (0) → Dia do Vencimento (0) → Atraso até 29 dias (0) → Atraso + de 30 dias (1) → Atraso + de 60 dias (0) → Fatura Paga (0)[S] → Mal sucedido (0)[F]

**Auditoria | Saídas (1140)**

- `[112]` Auditoria | Folha | Pagamento — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[224]` Auditoria | Fretes — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[226]` Auditoria | Acerto | Gravações — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[230]` Auditoria | Pagamentos | Fornecedores — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[232]` Auditoria | Remuneração Variável — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[234]` Auditoria | Vale Transporte — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[512]` Auditoria | Lalamove — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[514]` Auditoria | Melhor Envio — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[516]` Auditoria | INSS — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[518]` Auditoria | FGTS — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[520]` Auditoria | Simples — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Boleto Bancário (1238)**

- `[236]` ✅ Emissão Boleto — 82 itens (0/0): Solicitações | Emissão | Boleto (11) → Valores | Datas | Dados | Validados (0) → Emissão | Automática (49) → Emissão | Manual (3) → Boletos | Emitidos (17) → Enviar | Cliente (0) → Validar | Recebimento | Cliente (0) → Pendências (2) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1452]` ⚡ Status | Pagamento | Boleto — 14 itens (0/0): Aguardando | Pagamento (8) → Vence | Essa Semana (1) → Vence | Hoje (0) → Boletos | Pagos (3) → Vencido | 01 Dia (2) → Vencido | 03 Dias (0) → Vencido | 07 Dias (0) → Inadimplente (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1454]` ⚠ Fluxo de Cadência | Cobrança — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1456]` ⏱ Histórico | Boletos — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**PIX e Transferências (1242)**

- `[238]` ⏱ Programação | Pix e Transferência — 0 itens (0/0): Programar | Datas (0) → Datas | Programadas (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[700]` Agendado | Janeiro | 2026 — 0 itens (0/0): Agendados (0) → Pagos (0) → Em Aberto (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[702]` Agendado | Fevereiro | 2026 — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Auditoria | Entradas (1428)**

- `[336]` Auditoria | Boletos — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[508]` Auditoria | Pix e Transferências — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**NF | Simples Remessa (1470)**

- `[450]` Nota Fiscal | Simples Remessa — 0 itens (0/0): Solicitações | NF | Simples Remessa (0) → NF | Validadas | Ajuste | Valor | Peso (0) → Emissão | Automática (0) → Emissão | Manual (0) → NF | Simples Remessa | Emitida (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1750]` Histórico | NF | Emitidas — 22 itens (0/0): Iniciar (22) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**NF | Faturamento (1474)**

- `[452]` Emissão | NF | Faturamento — 1 itens (0/0): Solicitações | NF | Faturamento (0) → Validação | Tiragem | Valores (0) → Emissão | Automática (1) → Emissão | Manual (0) → NF | Faturamento | Emitida (0) → Tipo | Pagamento (0) → Enviar | Cliente (0) → Validar | Recebimento | Cliente (0) → NF | Cancelar (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[698]` Tipos | Pagamento — 0 itens (0/0): Pagamento | Boleto (0) → Pagamento | PIX e Transferência (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1736]` Histórico | NF | Emitidas — 1 itens (0/0): Histórico | NF | Emitidas (1) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Contas a Receber (1674)**

- `[1418]` ✅ Contas a Receber | Negócios — 0 itens (0/0): ▶ Negócio | Emitido (0) → ⚠ Negócio | Entregue | Parcial (0) → ✅ Negócio | Entregue | Total (0) → ⚠ Negócio | Faturado | Parcial (0) → ✅ Negócio | Faturado | Total (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1420]` ▶ Contas a Receber | Pedido | Item — 0 itens (0/0): Pedido | Produção (0) → Pedido | Produção (0) → Pedido | Entregue | Parcial (0) → Pedido | Entregue | Total (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[718]` Realizar Programação — 2 itens (0/0): Iniciar (1) → Preparar (0) → Aprovação (1) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1244]` Boletos | Vencidos | Aberto — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Contas | Bancárias (2002)**

- `[1264]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Centro | Custos (1246)**

- `[240]` Custos | Negócio — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1382]` Custos | Item — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1384]` Custos | Logística — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1386]` Custos | Transportadoras — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1388]` Custos | Produtos | Revenda — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1390]` Custos | Embalagens — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1392]` Custos | Gravação — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1394]` Custos | Tecnologias — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1396]` Custos | Produtos | Insumos — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Plano de Contas (1338)**

- `[288]` Novo Pipeline — 1 itens (0/0): Iniciar (1) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Conciliação | Bancária (1432)**

- `[338]` Contas | Pagar — 1 itens (0/0): Conciliação | Contas | Pagar (1) → Conciliação | Auditada | Automação (0) → Conciliação | Auditada | Manual (0) → Discrepância | Valor (0) → Discrepância | Data (0) → Transação | Ausente | Sistema (0) → Transação | Ausente | Extratos | Bancários (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1370]` Contas | Receber — 0 itens (0/0): Conciliação | Contas | Receber (0) → Conciliação | Auditada | Automação (0) → Conciliação | Auditada | Manual (0) → Discrepância | Valor (0) → Discrepância | Data (0) → Transação | Ausente | Sistema (0) → Transação | Ausente | Extratos | Bancários (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Jurídico (1782)**

- `[804]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Contabilidade (1786)**

- `[806]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Gestão | Notas Fiscais (1790)**

- `[808]` NF | Entrada | Brasil Marcas | Matriz — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[810]` NF | Entrada | Filial — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[812]` NF | Faturamento | Brasil Marcas | Matriz — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[814]` NF | Faturamento | Brasil Marcas | Filial — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[816]` NF | Faturamento | Joaquim Rosa — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[818]` NF | Faturamento | João Rosa — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Controle | Patrimônio (1794)**

- `[820]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Fatura inteligente (31)**

- `[2]` Novo pipeline — 1 itens (0/0): Nova (1) → Enviada ao cliente (0) → Pago (0)[S] → Não pago (0)[F]

#### 11. RH / DP / Gestão de pessoas


**Contratação (1556)**

- `[536]` Contratação | Fase 1 — 0 itens (0/0): Solicitações | Contratação (0) → Cadastro | Prévio | Bitrix24 (0) → Solicitação | Documentos (0) → Validação | Documentos (0) → Criação | Pasta | Drive (0) → Exame | Admissional (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[568]` Contratação | Fase 2 — 0 itens (0/0): Exame | Admissional (0) → Agendamento | Exame (0) → Solicitações | Pagamento | Exame (0) → Notificação | Candidato | Exame (0) → Recebimento | Exame (0) → Termo | Contratação (0) → Envio | Docs | Contabilidade (0) → Validar | Recebimento | Email (0) → Contabilidade | Docs (0) → Validar | Docs | Contabilidade (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[570]` Contratação | Fase 3 — 0 itens (0/0): Preenchimento | Docs | Internos | Contratação (0) → Notificar | Candidato | Data | Início (0) → Coletar | Assinatura | Candidato | Documentos (0) → Validação | Assinatura | Documentos (0) → Digitalizar | Arquivar | Documentos | Assinados (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[572]` Contratação | Fase 4 — 0 itens (0/0): Solicitação | TI | Usuário | Acessos (0) → Cadastro | Ponto | Eletrônico (0) → Solicitações | Estoque | Uniformes (0) → Solicitações | Estoque | EPIs (0) → Solicitações | Estoque | Kit On Boarding (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[574]` Contratação | Fase 5 — 0 itens (0/0): Organizar | Estação | Trabalho (0) → Entregar | Unifomes (0) → Entregar | EPIs (0) → Entregar | Kit | Onboarding (0) → Início | On Boarding (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Desligamento (1560)**

- `[630]` Gestão | Desligamento — 0 itens (0/0): Solicitações | Desligamento (0) → Desligamento | Solicitação | Colaborador (0) → Desligamento | Solicitação | Empresa (0) → Desligamento | Acordo (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[538]` Desligamento | Solicitação | Colaborador — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[626]` Desligamento | Solicitação | Empresa — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[628]` Desligamento | Acordo — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Férias (1258)**

- `[246]` Solicitação | Férias — 1 itens (0/0): Solicitações | Férias (1) → Análise | RH (0) → Análise | Coordenador | Responsável (0) → Análise | Diretor (0) → Aprovado (0) → Reprovado (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[564]` Gestão | Férias — 0 itens (0/0): Férias | Vencidas (0) → Férias | A Vencer (0) → Em Férias | Ausente (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Controle | Jornada (1530)**

- `[674]` Gestão | Atestados — 0 itens (0/0): Notificação | Atestados (0) → Digitalização | Informações | Atestados (0) → Validação | Manual | Atestados (0) → Atestados | Validados (0) → Ajuste | Controle | Ponto | Manual (0) → Atestados | Inconsistência | Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[676]` Gestão | Faltas — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[498]` Extrair | Info | Ponto — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[632]` Sincronizar | Informações | Bitrix — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**EPIs (1534)**

- `[500]` Solicitações | EPIs — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[636]` Gestão | EPIs — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1378]` Ficha Técnica | Cargos | EPIs — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Vale | Transporte (1538)**

- `[502]` Gestão | Vale Transporte — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Compras (1566)**

- `[540]` Solicitações | Compra — 3 itens (0/0): Solicitação | Compra (0) → Aguardando | Validação (0) → Compra | Realizada (3) → Compra | Transporte (0) → Compra | Recebida | Estoque (0) → Aguardando | Retirada | Estoque (0) → Coletado | Estoque (0) → Solicitação | Reprovada (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Gestão | Empréstimos (1604)**

- `[576]` Solicitação | Empréstimos — 0 itens (0/0): Solicitação | Empréstimos (0) → Autorização | Coordenador | Responsável (0) → Autorização | RH (0) → Autorização | Gestor (0) → Empréstimo | Autorizado (0) → Empréstimo | Negado (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Folha | Pagamento (1798)**

- `[822]` Folha | Pagamento — 3 itens (0/0): Iniciar (3) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1422]` Gestão | Vales — 1 itens (0/0): Vales | Em Aberto (1) → Vales | Quitados (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1424]` Gestão | Empréstimos — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Solicit | Pag | Departamento Pessoal (2068)**

- `[1410]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Banco | Talentos (1332)**

- `[286]` Novo Pipeline — 1 itens (0/0): Iniciar (1) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Recrutamento (1550)**

- `[528]` Recrutamento — 3 itens (0/0): Solicitação | Vaga (0) → Planejamento | Vaga (1) → Divulgação | Vaga (0) → Inscritos (2) → Triagem (0) → Pré-Selecionados (0) → Finalistas (0) → Candidatos | Eliminados (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[544]` Processo | Seletivo | Fase 1 — 1 itens (0/0): Aprovados | Processo | Seletivo | Fase 1 (0) → Consulta | Restrições | Financeiras (0) → Consulta | Infosimples (0) → Consulta | Escavador (1) → Consulta | Maltego (0) → Consulta | OSINT (0) → Resultado | Consulta | Infosimples (0) → Análise | Instagram (0) → Análise | LinkedIn (0) → Análise | Facebook (0) → Análise | X (Antigo Twitter) (0) → Consulta | Último | Empregador (0) → Aprovados | Fase 2 (0) → Candidatos | Eliminados (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[578]` Processo | Seletivo | Fase 2 — 0 itens (0/0): Aprovados | Processo | Seletivo | Fase 2 (0) → Vídeo | Entrevista | Virtual (0) → Aprovados | Fase 3 (0) → Candidatos | Eliminados (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[580]` Processo | Seletivo | Fase 3 — 0 itens (0/0): Processo | Seletivo | Fase 3 (0) → Enviar | Informações | Candidato (0) → Entrevista | Pessoal (0) → Bateria | Testes (0) → Aprovados (0) → Candidatos | Eliminados (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[534]` Testes | Seleção — 0 itens (0/0): Teste | Raciocínio | Lógico (0) → Teste | Fit Cultural (0) → Teste | Conhecimento | Técnico (0) → Teste | Tecnologia | Teórico (0) → Teste | Tecnologia | Prático (0) → Teste | Inteligência | Emocional (0) → Teste | Conhecimento | Métodos Ágeis (0) → Teste | Argumentação | Telefone (0) → Teste | Comunicação | Escrita (0) → Teste | Comunicação | Oral (0) → Teste | Comunicação | Oral (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[532]` Processo | Seletivo | Fase 4 — 0 itens (0/0): Entrevistas Finais (0) → Oferta | Emprego (0) → Oferta | Emprego | Aceita (0) → Fechamento | Vaga (0) → Solicitação | Contratação | Candidato (0) → Pendências (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Gestão | Desenvolvimento (1570)**

- `[546]` Avaliação | Desempenho — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[548]` Plano | Desenvolvimento | Pessoal — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[550]` Plano | Desenvolvimento | Liderança — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[618]` Avaliação | Experiência | 15 Dias — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[620]` Avaliação | Experiência | 30 Dias — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[622]` Avaliação | Experiência | 60 Dias — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[624]` Avaliação | Experiência | 90 Dias — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Onboarding (1612)**

- `[604]` Treinamento | Quem Somos — 0 itens (0/0): Quem Somos (0) → O que Fazemos (0) → Princípios e Valores (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[594]` Treinamento | Departamentos | Empresa — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[602]` Treinamento | Fluxograma | Empresa — 0 itens (0/0): Como Fazemos (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[606]` Tour | Empresa — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[590]` Treinamento | PC e Rede — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[610]` Treinamento | Bitrix24 — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[586]` Treinamento | Telefonia — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[592]` Treinamento | Whaticket — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[588]` Treinamento | Gmail — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[596]` Treinamento | Tarefas e Rotinas | Específico Vaga — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[600]` Treinamento | Tarefas e Rotinas | Departamento — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Treinamento (1616)**

- `[616]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Endomarketing (1802)**

- `[824]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Portal | Colaborador (2038)**

- `[1334]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Gestão | Disciplinar (2060)**

- `[1380]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Task Score | Pontuação (1350)**

- `[298]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Remuneração | Variável (1412)**

- `[328]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Gestão | Resultados (1886)**

- `[924]` Gestão | Objetivos — 1 itens (0/0): Iniciar (1) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1162]` Plano de Cargos e Salários — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1164]` Avaliação — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[1166]` Testes — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

#### 12. TI / Processos


**Criação | Acessos (1262)**

- `[248]` Criação | Gmail — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[442]` Criação | Bitrix24 — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[444]` Criação | Whaticket — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[446]` Criação | Acesso | PC — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[448]` Criação | Ponto | Digital — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Gestão | Acessos (1266)**

- `[250]` Novo Pipeline — 2 itens (0/0): Iniciar (1) → Preparar (1) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Auditoria | Acessos (1270)**

- `[252]` Auditoria | Computador — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[258]` Auditoria | Celular | Corporativo — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[260]` Auditoria | Aplicações | Comunicação — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Manutenção | Infra | Tecnologia (1276)**

- `[254]` Rotina | Backup — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Pagamentos | Tecnologia e Processos (1280)**

- `[256]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Compras | Tecnologia e Processos (1362)**

- `[304]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Automações | Execuções (2280)**

- `[1754]` Pipeline padrão — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

#### 13. Outros (limpeza/copa)


**Compras (1388)**

- `[316]` Novo Pipeline — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

**Limpeza (1514)**

- `[480]` Segunda — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[482]` Terça — 1 itens (0/0): Iniciar (1) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[484]` Quarta — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[486]` Quinta — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[488]` Sexta — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]
- `[490]` Sábado — 0 itens (0/0): Iniciar (0) → Preparar (0) → Aprovação (0) → Bem sucedido (0)[S] → Mal sucedido (0)[F]

## 3. Mapa de herança

Cada linha: item do Bitrix → herdeiro → passo/regra → estado no herdeiro → evidência `Repo:arquivo:linha` em `origin/main` (06/12/2026: Champions d509ab05fd, Gifts 801aba11a, Singu 92538d331, Lux 58281c1b0, Zapp 5c03edc4292, Hello 11e760f2, Design 37dbbb3f, Fast 36cbbec30, Supply 15b38c60, Finance 08c3375a0, Estoki 02b49735, Loggi 371dc216, Lalamove 034fab4d, DP V3 6f4c8ba28f, Task Gifts c9bf2792). Lido só com `git grep`/`git show`; o estado do **banco** de produção dos herdeiros é NÃO VERIFICADO.

### 3.0 Placar por área (linhas do mapa)

| Área | Linhas | [CONSTRUÍDO] | [CONSTRUÍDO, SEM TESTE] | [PARCIAL] | [A CONSTRUIR] | [DEFEITO] |
|---|---|---|---|---|---|---|
| Comercial, cadastros, orçamento (H-A) | 38 | 2 | 2 | 15 | 9 | 10 |
| Artes, gravação, manuseio (H-B) | 49 | 6 | 0 | 24 | 13 | 6 |
| Compras, homologação, financeiro (H-C) | 53 | 6 | 2 | 23 | 13 | 9 |
| Estoque, logística, expedição (H-D) | 51 | 3 | 2 | 33 | 8 | 5 |
| RH/DP, TI, limpeza (H-E) | 63 | 14 | 1 | 23 | 22 | 3 |
| **Total** | **254** | **31** | **7** | **118** | **65** | **33** |

Leitura: só 12 % do que o Bitrix desenhou está construído e ligado no herdeiro; 46 % está parcial, 26 % não existe e 13 % existe com defeito contra o desenho ou contra regra do dono.


### 3.1 H-A — Comercial, cadastros e orçamento (Champions, Gifts, Singu, Lux, Zapp, Hello)


##### 1.1 Uma linha por SPA do escopo

| Item do Bitrix (SPA/funil/etapas/campo) | Herdeiro | Passo P-nn / RN / DD | Estado | Evidência (Repo:arquivo:linha) | Etapas/campos do Bitrix sem equivalente |
|---|---|---|---|---|---|
| **Lead (1)** — 10 etapas, 20.035 itens, VIVA (~17/dia útil). Não designado → FORNECEDORES \| CATALOGAR → Clientes \| Catalogar → Nome → Processada → Nome → Nome → Nome → Convertido [S] → Cliente Potencial Sem Qualidade [F] | Champions (oportunidade) + Singu (empresa/contato); entrada por Zapp (WhatsApp) e Hello (telefone) | P03–P05, RN-06, RN-16, RN-20, DD-18 | **[A CONSTRUIR]** | Nenhum herdeiro tem entidade "lead" com etapas de triagem. Singu só tem a coluna de texto livre `lead_status` em empresas (SI:supabase/migrations/20260110000001_compat_colunas_producao.sql:67), marcada "Só externo" (SI:src/pages/AdminFieldMapping.tsx:47). Champions usa `sales.status = 'lead'` (CH:src/constants/index.ts:43-55). Zapp e Hello ainda criam lead **no Bitrix** (ver linhas 1.2) | Todas as etapas de triagem: "Não designado" (fila do gestor, RN-06), "Fornecedores \| Catalogar" (lead que na verdade é fornecedor), "Clientes \| Catalogar", "Processada", "Cliente potencial sem qualidade" (descarte). As três etapas "Nome" são lixo de configuração (nome padrão do Bitrix, 1 item só) — não migrar |
| **Negócio (2) funil 30 "Emissão \| Pedido"** — Validar Dados \| Emitir Pedido (42) → Análise Cadastral \| 1ª Venda → Aprovado \| Financeiro → Desagrupar \| Itens [S] (32) → Reprovado \| Financeiro [F] | Champions (`orders.credit_status` + filas `credit_outbox` / `supply_outbox`) | P14–P18, RN-07..RN-10, DD-22 | **[PARCIAL]** | `orders.credit_status` com `nao_aplicavel / aguardando_credito / aprovado / reprovado` (CH:supabase/migrations/20261128130000_analise_credito_primeira_venda.sql:26-35); gatilho da 1ª venda (mesmo arquivo:73-109); teste de contrato (CH:supabase/functions/receive-credit-decision/contract.test.ts) e tela (CH:src/pages/admin/AdminCreditAnalysisPage.test.tsx); desagrupar = um item por linha na `supply_outbox` (mesmo arquivo:191-207) | "Validar Dados \| Emitir Pedido" (checagem de CNPJ, razão social, IE e endereço — o Champions não lê o Singu, P15). Campos de checagem "CNPJ / VALIDADO?", "RAZÃO SOCIAL / VALIDADA?", "INSCRIÇÃO ESTADUAL / VALIDADA?", "ENDEREÇO / ENTREGA / VALIDADO?" sem coluna. Ver também Divergência D-03 (crédito só na 1ª venda) |
| **Negócio (2) funil 42 "Visão 360º \| Pedidos"** — 16 etapas (0 itens; desenho) | Champions (`/acompanhamento-pedidos`) | P19–P41, DD-01 | **[PARCIAL]** | Status real do pedido só tem 6 valores: `pending, confirmed, preparing, shipped, delivered, cancelled` (CH:supabase/migrations/20260422151947_37e13489-51d3-4414-8a2d-9f0b34c481b0.sql:6). Linha do tempo de 8 etapas operacionais + 4 financeiras + 3 de pós-venda existe só como desenho de tela (CH:src/lib/orderTracking/stages.ts:60-178, com teste `stages.test.ts`), e o próprio hook diz que "a listagem atual não o preenche" (CH:src/hooks/orders/useOrderTracking.ts:6-7) | Sem equivalente nem no desenho de tela: "Em Separação \| Fornecedor", "Em Produção \| Fornecedor", "Armazenado \| Aguardando Manuseio", "Armazenado \| Aguardando Gravação", "Pendência \| Troca", e a separação "Gravação Interna" × "Gravação Terceirizada" (a tela tem só "Personalização"). Compras tem 3 etapas no Bitrix (Planejamento, Cotação, Pedido Compro) e 1 na tela |
| **Negócio (2) funil 0 "Pós Venda"** — Solicitação \| Pós Venda → Realizado \| Sucesso → Pendências → Negócio Fechado [S] / Cliente Declinou [F] | Champions (NPS, chamados, sucesso do cliente) | P42, P43, P45, RN-26 | **[PARCIAL]** | Tabelas `nps_surveys` (CH:supabase/migrations/20260416105317_628b38a5-14b7-40c1-8a58-aaa7576bca19.sql:2), `support_tickets` / `renewals` (CH:supabase/migrations/20260416232618_f6dcab79-5212-4086-b46f-7ff5f3532a80.sql:42,64); testes `useNPSSurveys.test.tsx`, `CustomerSuccessHub.test.tsx` | Nada abre o pós-venda quando o pedido é entregue (busca por `delivered`+`nps` / `pedido.entregue` vazia em migrations e functions). "Negócio Fechado" (pós-venda que vira recompra) e "Cliente Declinou" não têm estado |
| **Item \| Negócio (2054) funil 1372** — Detalhamento \| Itens \| Negócio (9) → Enviar Pedido \| Compras [S] (45) → Mal sucedido [F] | Champions → Supply (`supply_outbox`) | P18, DD-34, plano-D12 | **[DEFEITO]** | O pacote por item leva só produto, quantidade, empresa e e-mail do vendedor (CH:supabase/migrations/20261128130000_analise_credito_primeira_venda.sql:196-206): **sem valor negociado, sem prazo, sem técnica, sem grupo de produção**. `order_items` não tem colunas para isso (CH:supabase/migrations/20260422151947_37e13489-51d3-4414-8a2d-9f0b34c481b0.sql:15-22). Teste de contrato existe (CH:supabase/functions/supply-dispatch/contract.test.ts) | Campos do item sem coluna: GRUPO / PRODUÇÃO (3 valores), TÉCNICA / GRAVAÇÃO (26 técnicas), GRUPO / NUANCE / VARIAÇÃO DE COR, APROVAR 1ª PEÇA FÍSICA, DATA LIMITE / DESPACHO, PRAZO / FORNECEDOR e PRAZO / GRAVAÇÃO, VALOR UNITÁRIO NEGOCIADO fornecedor e gravação, VALOR FRETE PRÉ-NEGOCIADO, REPETIÇÃO / PEDIDO, ARTE IGUAL / PEDIDO ANTERIOR |
| **Item \| Negócio (2054) funil 1722 "Visão 360º \| Item"** — 17 etapas (0 itens; desenho) | Champions | P19–P41 | **[A CONSTRUIR]** | `order_items` não tem status (CH:supabase/migrations/20260422151947_37e13489-51d3-4414-8a2d-9f0b34c481b0.sql:15-22); nenhum `ALTER TABLE public.order_items` adiciona estado (busca vazia) | Todas as 17: Pedido Emitido, Cotação Compras, Compro Pronta Entrega, Transporte Externo, Transporte Interno, Triagem, Fabricação Fornecedor, Armazenado, Gravação Interna, Gravação Externa, Manuseio, Expedição, Transporte Cliente, Entregue, Pendência, Bem/Mal sucedido. Os 10 campos "STATUS / <departamento>" do item (Compra, Fechamento O.S., Logística, Gravação, Manuseio, Expedição, Triagem, Estoque, Pagamento, Faturamento) também não têm coluna |
| **Follow Up \| Orçamentos (1954)** — 4 funis, 27 etapas, VAZIA. Funil 1430: Análise Perfil Comprador → Rastreio Redes Sociais → Pontos Conexão/Empatia → Perfil Comportamental → Levantamento Objeções → Dores do Cargo → Dores do Ramo → Cadência 01/02/03 → [S]/[F]; funis 998/1426/1428 = cadências 1-2-3 (modelo padrão) | Champions (cadência `quote_followup`, `/follow-up`); perfil do comprador no Singu | P12, plano-D3, D11, D21 | **[DEFEITO]** | A cadência padrão de orçamento semeada no banco tem passos nos **dias 1, 3, 7, 14 e 21**, com "Avaliar perda" no dia 21 (CH:supabase/migrations/20260420123930_76e7578c-8365-49dc-84a7-448a1307ab4f.sql:129-133); a unidade do passo é dia inteiro (`day_number INTEGER`, CH:supabase/migrations/20251213122333_bd6a3540-97c2-4bbf-98a8-1e4fc57436ee.sql:15), então 4 h não cabe. Matrícula automática ao enviar (mesmo arquivo 20260420…:112) com teste (CH:supabase/tests/auto_enroll_log_assertions.sql). Perfil: DISC (SI:supabase/migrations/20260110000000_baseline_tabelas_base.sql:627) e objeções ocultas (SI:supabase/migrations/20260111130846_783060ff-715f-4433-b3e4-1c0ef5409533.sql:58-59) | Régua 4 h / 24 h / 48 h (D3). Etapas de análise "Rastreio de redes sociais", "Pontos de conexão/empatia", "Dores do cargo", "Dores do ramo" sem estado no Champions. Campos: TEMPERATURA (escolhida pelo vendedor) → o Champions **calcula** pela inatividade (≤3 d quente, ≤7 morno, ≤14 frio; CH:src/components/follow-up/types.ts:70-75); RISCO - PERDA (preço mais baixo do concorrente / falta de conexão com o comprador), CONECTADO?, PRIMEIRA NEGOCIAÇÃO e DATA PREVISTA DE FECHAMENTO sem coluna |
| **Comercial \| SDR (2010)** — 3 funis (Vendas Mensal SDR, Follow Up SDR, Listagem Empresas Prospecção), todos com etapas-modelo Iniciar/Preparar/Aprovação; VAZIA, 0 campos | Champions (`/sdr`, cadência `prospecting`) + rodízio do Singu | P02–P03, RN-03 | **[CONSTRUÍDO, SEM TESTE]** | Rota `/sdr` (CH:src/routes/AppRoutes.tsx:260); tipo de cadência `prospecting` (CH:supabase/migrations/20260420123930_76e7578c-8365-49dc-84a7-448a1307ab4f.sql:3); só há teste de componente isolado (`SDRAlertHistory.test.tsx`), nenhum do fluxo | Nada a herdar além dos nomes: "meta mensal do SDR" e "lista de empresas para prospectar" (vem do rodízio do Singu, que o Champions não lê) |
| **Negócio Distribuído \| Filiais / PAS (2274)** — Pedidos → Separar Filial/PA → Filial/PA → Pedido Separado [S] (25) → Pendência [F]; 32 campos, 9 "#AUTOMAÇÃO" | **nenhum** (descartado até haver filial operando) | DD-06, plano-D6 | **[A CONSTRUIR]** (adiado por decisão) | Nenhum código de filial/entrega distribuída no Champions (busca `distribu[ií]do\|filial_entrega\|multi_delivery` sem tabela) | Toda a SPA. Regra de desenho a guardar: pedido-matriz que se divide em cartões por filial (MATRIZ/FILIAL, sequência por filial, quantidade editável por filial) |
| **Empresas (Clientes) (1316)** — 5 funis, 45 etapas, 3.415 itens, ABANDONADA. Funil CNPJá: Filtro → Automação CNPJá → Validação → Verificar Duplicidade → Cadastrado / Já constava no CRM; funis Instagram, LinkedIn, Agente IA, Atualização | Promo Lux (captação e enriquecimento) → Singu (dono do cadastro) | P01, DD-46, RN-27 | **[PARCIAL]** | Lux tem as fontes: `cnpj-enrich`, `instagram-worker`, `gmaps-places-search`, `web-scrape-*`, `oracle-search-decisors` (pastas em LX:supabase/functions/); a única saída do Lux é o Bitrix (`oracle-push-bitrix`, LX:src/hooks/useOracleV2.ts:238). Singu guarda os dados da Receita: situação, porte, natureza, capital, matriz/filial (SI:supabase/migrations/20260110000001_compat_colunas_producao.sql:39-40,57-62) e CNAEs (SI:supabase/migrations/20260110000000_baseline_tabelas_base.sql:356,425) | "Verificar Duplicidade": não há trava de CNPJ único no Singu (só a função de contagem `find_duplicate_companies_by_cnpj`, SI:src/integrations/supabase/types.ts:62625). Envio Lux → Singu (busca `singu` em LX:supabase/functions sem envio, só espelho de leitura). "Empresa já constava no CRM" depende dessa trava. Fonte Facebook do funil "Agente IA" sem coletor no Lux |
| **Fornecedores (1320)** — 7 funis, 65 etapas, 591 itens, ABANDONADA (CNPJá, Instagram, Facebook ×2, Google Maps, Agente IA, Planilhas) | Singu (cadastro) + Lux (captação; hoje só lê o espelho) | P01, DD-03, DD-46 | **[PARCIAL]** | Tabela `suppliers` com `categoria`, `tipo_fornecedor`, `ramo_atividade` em texto livre (SI:supabase/migrations/20260110000000_baseline_tabelas_base.sql:897-902), homologação e score (SI:supabase/migrations/20260111000000_garante_colunas_homologacao_suppliers.sql:14-17). Nenhuma tela do Singu lê `suppliers` (busca `from('suppliers')` em SI:src vazia); quem mostra é o Lux, como espelho só-leitura (commit `58281c1b0`, LX:src/components/lux/EspelhoView.tsx:122) | Listas sem enum: CATEGORIA - FORNECEDOR (transportadora, revenda, suprimento, gravação, facção corte-costura, **concorrente**), TIPO - FORNECEDOR (fabricante, distribuidor, revenda, importadora, representante), RAMO DE ATIVIDADE (lista longa). Funil "Planilhas" (importar fornecedores de planilha) sem equivalente |
| **Transportadoras (1324)** — 3 funis, 28 etapas, 15 itens, ABANDONADA (CNPJá, Guias, Agente IA) | Singu (cadastro); Loggi usa | P01, DD-03 | **[PARCIAL]** | Tabela `carriers` com `tipo_transporte` e `tipo_frete` (SI:supabase/migrations/20260110000000_baseline_tabelas_base.sql:313-321); visão `vw_carriers` (SI:supabase/migrations/20260319204303_recreate_views_suppliers_carriers_with_pix.sql:45); sem tela no Singu | Funil "Guias" (raspar guias de transportadoras) e "Agente IA" (busca Google/Instagram/Maps/CNPJá) sem coletor de transportadora no Lux |
| **Stakeholders (Empresas) (1328)** — 3 funis, 29 etapas, 1.464 itens, CONGELADA. LinkedIn: Seleção Empresa + Departamentos → Abra Cadabra → Buscando Empresa → Buscando Cargos → Duplicidade → Cadastrando → Departamento Não Encontrado (38) → Cadastro Realizado (1.003) → Contato Já Cadastrado (297) | Promo Lux (busca de decisores) → Singu (contatos) | P01, RN-27 | **[PARCIAL]** | Busca de decisores com grupos de departamento que incluem Compras, Marketing e RH (LX:src/components/lux/lusha/constants.ts:4-9); edge `oracle-search-decisors`, `lusha-decision-makers`; testes e2e `oracle-decisor-flow.spec.ts`, `lusha-flows.spec.ts` | Saída para o Singu (só Bitrix). Lista-alvo de cargos do Bitrix (Diretor, Gerente, Coordenador, Supervisor, Head) não aparece como filtro fixo no Lux. "Departamento não encontrado" e "Contato já cadastrado" sem estado |
| **Produtos (1466)** — 1 funil-modelo, VAZIA, 0 campos | Promo Gifts V4 (catálogo) | P07, DD-03 | **[CONSTRUÍDO, SEM TESTE]** | `quote_items.product_id` referencia `products` (GI:supabase/migrations/20250103080000_complete_schema.sql:464-467). Testes do catálogo NÃO VERIFICADOS | Nada (SPA nunca usada) |
| **Colaboradores \| Concorrentes \| Fornecedores (1816)** — raspar no LinkedIn colaboradores atuais e ex-colaboradores de concorrentes e fornecedores; VAZIA | Promo Lux | P01 | **[A CONSTRUIR]** | Nada encontrado (padrões buscados em LX: `concorrente\|competitor` em migrations e src/pages — só comentários técnicos) | Toda a SPA (regra escondida R-07) |
| **Concorrentes \| Inteligência Dados (1820)** — cadastro de concorrentes por agente IA (site, CNPJá, Instagram, Maps, LinkedIn, Facebook); VAZIA | Singu (lista de concorrentes do win/loss) | P13 (perda para concorrente) | **[PARCIAL]** | Tela de motivos e concorrentes do win/loss (SI:src/pages/WinLossSetup.tsx:22) | Cadastro de concorrente como empresa enriquecida (CNPJ, redes) — hoje é só um nome para escolher na perda |
| **Modelagem \| Concorrentes (1824)** — funil-modelo, seção "Tecnologia \| Processos", VAZIA | nenhum | §8.2 ("Tecnologia \| Processos: fora do escopo") | **[A CONSTRUIR]** (fora do escopo) | — | Nada a herdar |
| **Orçamento (7)** — 11 etapas, 7 itens, MORNA, 13 BizProc | Promo Gifts V4 (montagem, número, PDF) → Champions (acompanhamento) | P07–P13, RN-04, RN-05, RN-16, RN-20, RN-23, D3 | **[PARCIAL]** | Gifts: 10 status `draft, pending_approval, pending, sent, viewed, approved, converted, rejected, expired, cancelled` com matriz de transição no banco (GI:supabase/migrations/20261203190000_quotes_status_transitions_guard.sql:33-42) e testes (GI:tests/db/quote-status-transitions-guard.test.ts, GI:src/lib/__tests__/quote-status-transitions.matrix.test.ts). Champions: só 5 (`draft, sent, approved, rejected, expired`, CH:src/hooks/useQuotes.ts:78-85) | Etapa a etapa abaixo (1.3). Sem estado: Solicitações (fila antes de começar), Solicitação Layout, Revisão Layout, Correção Layout, Revisão PDF, Negociação, Acompanhar Follow Up |
| **Item \| Orçamento (2284)** — MOCKUP PENDENTE → EM CRIAÇÃO → AGUARDANDO APROVAÇÃO → APROVADO [S] / REPROVADO [F]; VAZIA (criada pelo BizProc 4776, um cartão por item) | Promo Design V2 (O.S. de criação) + Gifts (guarda o mockup no item) | P08–P09, D4, RN-23 | **[PARCIAL]** | Gifts guarda só a lista de imagens por item (`mockup_urls`, `artwork_urls`, GI:supabase/migrations/20250103080000_complete_schema.sql:488-489); não há status de mockup por item (busca `mockup_status\|art_status\|layout_status` vazia) | Os 5 estados do mockup por item e o "um cartão por item" automático |
| **Cotações \| Comercial (2018)** — 8 funis, 48 etapas, 11 itens, CONGELADA. Pronta Entrega Liso e Gravação: Realizar Cotação → Levantamento Fornecedores → Lista de Transmissão → Cotação Automática → Semi-Automática → Ranking Mais Barato → Ranking Mais Rápido → Fornecedor Selecionado [S]; + Bonés, Camisetas, Eletrônicos, Importados, Histórico Produto, Histórico Gravação | Gifts (segundo o §8.2) — nada lá; o que existe é a cotação de **Compras** no Supply | P07 (produto fora do catálogo), DD-60 | **[A CONSTRUIR]** | Nada no Gifts (padrões `supplier_quote\|rfq\|cotacao_fornecedor\|price_request` vazios). Supply tem `cotacoes` de compra (SU:supabase/migrations/20250102000000_compras_production.sql:25) — é outra etapa (depois da venda) | Toda a cotação pré-venda feita pelo vendedor: lista de transmissão a fornecedores, mensagem-modelo, ranking mais barato / mais rápido, histórico por produto e por gravação |
| **Cotação \| Gravação \| Comercial (2034)** — funil-modelo, 1 item, ABANDONADA, 0 campos (vínculo com Negócio e Item 2054) | Gifts (tabela de preços de gravação) | P07, DD-56 | **[PARCIAL]** | Gifts calcula personalização por item (`personalization_config`, `personalization_cost`, GI:supabase/migrations/20250103080000_complete_schema.sql:476-478) | Cotação manual de gravação com gravadora quando a técnica não está na tabela |
| **Gravação (2272)** — funil-modelo, 4 itens, CONGELADA; 6 campos (valor unitário/total, tipo, tamanho, nome e código do produto); criada pelo n8n da loja | Site Promo Brindes V1 → Singu + Champions | P04, DD-19 | **[A CONSTRUIR]** (envio) | O site grava o pedido de orçamento no próprio banco e avisa a equipe por e-mail (SITE:api/_lib/leadHandler.ts:6, SITE:api/_lib/commercialTeamAlerts.ts); nenhum envio ao Champions/Singu (busca `bitrix\|2272\|champions` em SITE:api vazia). Champions só aceita orçamento vindo do Gifts (`source: "gift_store"`, CH:supabase/functions/receive-quote-webhook/index.ts:155) | Itens com gravação vindos da loja chegam sem ponte até o vendedor |

##### 1.2 Linhas extras — campos e pontes que carregam regra

| Item do Bitrix (SPA/funil/etapas/campo) | Herdeiro | Passo / RN / DD | Estado | Evidência (Repo:arquivo:linha) | Sem equivalente |
|---|---|---|---|---|---|
| Validade da proposta **7 dias** (RN-05) | Gifts (gera `valid_until`) + Champions (expira) | P10–P12, RN-05 | **[DEFEITO]** | Orçamento novo nasce com 7 dias (GI:src/hooks/quotes/useQuoteBuilderState.ts:89,938), mas orçamento carregado sem data cai para **30 dias** (GI:src/hooks/quotes/useQuoteBuilderState.helpers.ts:516) e modelo de orçamento padrão = 30 (GI:src/hooks/quotes/useQuoteTemplates.ts:36,222). Champions expira pela data recebida e avisa 3 dias antes (CH:supabase/functions/check-quote-expiration/index.ts:54,102) | Aviso no 5º dia (manual P12) |
| Desconto até **15%** sem aprovação (RN-04) | Gifts | P07, RN-04 | **[DEFEITO]** | Limite por vendedor, com padrão **5%** no banco (GI:supabase/migrations/20260414193435_871210cd-f0d8-40ee-ae9f-401b4887727f.sql:6) e na tela (GI:src/components/admin/DiscountManagementPanel.tsx:348); acima do limite vira `pending_approval` (teste GI:src/hooks/quotes/__tests__/discountApprovalFlow.test.ts) | Valor 15% como padrão da empresa |
| PRIORIDADE / ORÇAMENTO (Alta/Média/Baixa) + PRAZO / ENVIAR ORÇAMENTO — BizProc 4852: Alta 4 h, Média 24 h, Baixa 48 h, sem prioridade = Média; avisa se o orçamento ainda está em "Solicitações" ou "Fazendo" | Gifts / Champions | P07, RN-16 | **[A CONSTRUIR]** | Gifts tem coluna `priority` texto, padrão `'normal'` (GI:supabase/migrations/20250103080000_complete_schema.sql:416), sem uso em telas ou funções (busca em GI:src/hooks/quotes, src/components/quotes vazia); Champions sem prioridade de orçamento | Prazo de elaboração por prioridade e alerta de estouro |
| Motivo de perda (owner: Valor, Prazo, Atendimento, Desistiu da compra) | Champions | P13 | **[DEFEITO]** | Lista do Champions: Preço, Prazo de entrega, Concorrência, Sem orçamento, Sem resposta, Produto não atende, Decisão interna, Comprou de outro, Outro (CH:src/components/pipeline/motivoDePerda.ts:38-48, teste `motivoDePerda.test.ts`) — **não tem "Atendimento"**; é opcional no `/pipeline` e o "Rejeitar" do orçamento não pede motivo (`rejection_reason` texto livre, CH:supabase/migrations/20260224122543_2f8671be-0b7b-4e02-a676-c51df0746d97.sql:15). Gifts: motivo só chega como texto livre pelo retorno do CRM (GI:supabase/migrations/20260709160300_20260709160300_fn_apply_crm_callback.sql:3) | "Atendimento" e obrigatoriedade |
| SLA de lead **1 h útil** (RN-16) | Champions | P05, RN-16 | **[DEFEITO]** | `check-lead-sla` usa 8 h como padrão (CH:supabase/functions/check-lead-sla/index.ts:91) e o valor semeado é 8 (CH:supabase/migrations/20261001214000_app_config_sla_xp.sql:51) | — |
| Número do orçamento "ORÇ-0{nº}/26" (BizProc 4526/4528) | Gifts | P07 | **[CONSTRUÍDO]** | `generate_quote_number` gera `<nº>/<AA>` a partir de 10001 (GI:supabase/migrations/20260626151333_harden_generate_quote_number_int4_overflow.sql:25-55); e2e `e2e/quotes/quote-pdf-quote-number.spec.ts` | Prefixo "ORÇ-0" (cosmético) |
| FRETE: CIF/frete grátis · FOB repassado · FOB pré-negociado | Gifts | P07 | **[CONSTRUÍDO]** | `shipping_type` `cif/fob/fob_pre` no cálculo (GI:supabase/migrations/20260515000000_onda17_fn_quotes_recalc_subtotal_completo.sql:30,103); teste GI:src/components/pdf/__tests__/PdfGenerationModule.test.ts:207-218 | — |
| PRAZO / PAGAMENTO (21 ou 28 dias da entrega; 50%+50%) e FORMA (PIX/boleto) | Gifts | P07, P16, RN-07, RN-10 | **[PARCIAL]** | `payment_terms` texto livre (GI:supabase/migrations/20250103080000_complete_schema.sql:423) | Lista fechada de condições; ver Divergência D-05 |
| PRAZO / ENTREGA (14/21/28/35/45 dias **após aprovação da proposta e do layout**) | Gifts | P07, P19 | **[PARCIAL]** | `estimated_delivery_days` inteiro (GI:supabase/migrations/20250103080000_complete_schema.sql:421) | Marco "conta a partir da aprovação do pedido + layout" |
| ORIGEM / CLIENTE (14 origens: SDR, closer, agente IA, WhatsApp, e-mail, SMS, Google, guias, LinkedIn, Instagram, indicação, feiras, orgânico Google, site) | Champions / Singu | P03–P05 | **[PARCIAL]** | `clients.lead_source` texto livre (CH:supabase/migrations/20260509153607_6ed3db5a-aaaf-4fe4-b1af-94fc3fd7846d.sql:5) | Lista fechada |
| MOTIVO / CORREÇÃO / LAYOUT (logo desproporcional, logo fora do local, cor errada, técnica errada) | Design (fora do meu escopo) / Gifts | P09 | **[A CONSTRUIR]** | Nada no Gifts (busca `motivo` em quotes vazia) | Lista inteira |
| ENVIAR / PROPOSTA (WhatsApp · WhatsApp+e-mail · e-mail) | Champions → Zapp | P11 | **[PARCIAL]** | Ver P11 do manual (envio direto por provedor, não pelo Zapp) — não reconferido aqui | — |
| Ponte Gifts → Champions (orçamento completo) | Gifts | P10 | **[DEFEITO]** | Envia para o banco **antigo** do Champions (`rapjswienfhkobhlamxb`, GI:supabase/functions/quote-sync-promo-champions/index.ts:15-16) e só o cabeçalho (linhas 18-27) | Itens, gravação, mockups |
| Ponte Gifts → Bitrix (ainda ativa na tela) | Gifts | §8.4 | **[DEFEITO]** | Botão chama `sync-quote-bitrix` (GI:src/pages/quotes/quote-view/QuoteActionHandlers.ts:169) | Precisa desligar antes do Bitrix sair |
| Lead pelo WhatsApp (Zapp) e por telefone (Hello) | Zapp, Hello → Champions | P03–P05, DD-18 | **[DEFEITO]** | Zapp cria lead **no Bitrix** (`crm.lead.add`, ZA:supabase/functions/bitrix-api/index.ts:305-318); Hello idem (`create_lead`, HE:supabase/functions/bitrix-api/index.ts:138; HE:src/hooks/useBitrix.ts:250-252). Nenhuma tela chama essas funções hoje (só testes) | Caminho Zapp/Hello → Champions + dedupe no Singu |
| Ponte Champions ↔ Bitrix (`bitrix24-sync`) | Champions | §8.4 | **[DEFEITO]** (sem efeito hoje) | Mapeia etapas genéricas do Bitrix (`NEW, PREPARATION, …`), não os funis reais 30/42/0 (CH:supabase/functions/bitrix24-sync/index.ts:495-503); etapa desconhecida vira `lead` (linha 604) e ainda empurra vendas para o Bitrix (linhas 909-913). Nenhum cron a chama (teste CH:supabase/tests/bitrix_fora_do_ecossistema_assertions.sql) | Não usar para migração |

##### 1.3 Orçamento (7) etapa por etapa

| # | Etapa no Bitrix | Gifts (status) | Champions (status) | Situação |
|---|---|---|---|---|
| 1 | ⚠ Solicitações \| Orçamento (fila, 6 itens) | — (`draft` já é "fazendo") | — | **sem equivalente** (fila com prazo por prioridade, BizProc 4852) |
| 2 | ⚡ Fazendo \| Orçamento | `draft` | `draft` | ok |
| 3 | ✨ Solicitação \| Layout | — | — | **sem equivalente** (P08 no Design, A CONSTRUIR) |
| 4 | ⚡ Revisão \| Layout | — | — | **sem equivalente** |
| 5 | ⚠ Correção \| Layout | — | — | **sem equivalente** |
| 6 | ⚡ Revisão PDF \| Orçamento | — (`pending_approval` é aprovação de desconto) | — | **sem equivalente** |
| 7 | ✅ Enviar \| Orçamento \| Arte \| Cliente | `pending` → `sent` (+ `viewed`) | `sent` | ok |
| 8 | ✳ Negociação \| Valores \| Prazos | — | — (existe em `sales.status = 'negotiation'`, não no orçamento) | **sem equivalente no orçamento** |
| 9 | ⏱ Acompanhar \| Follow Up | — | matrícula em cadência, não é status | parcial |
| 10 | ✅ Orçamento Aprovado [S] | `approved` → `converted` | `approved` | ok |
| 11 | ⚠ Infelizmente \| Perdemos [F] | `rejected` / `expired` / `cancelled` | `rejected` / `expired` | ok, mas sem motivo obrigatório |

##### 1.4 Funil 30 e lista "STATUS - GERAL - PEDIDO" (campo do 2054) × Champions

| Bitrix | Champions | Situação |
|---|---|---|
| Validar Dados \| Emitir Pedido | — | **sem equivalente** (P15) |
| Solicitação – Análise Cadastral / Análise Cadastral 1ª Venda | `credit_status = aguardando_credito` | ok (só 1ª venda) |
| Aprovado – Financeiro | `credit_status = aprovado` | ok |
| Reprovado – Financeiro [F] | `credit_status = reprovado` | ok (o vendedor decide; não cancela) |
| Gerar PDF Pedido → Revisar → Enviado ao Cliente → Aguardando Aprovação Cliente → Pedido Aprovado (lista do 2054) | — | **sem equivalente** (formalização P17/DD-20, A CONSTRUIR) |
| Desagrupar Itens [S] / Pedido Desagrupado | `supply_outbox` por item | defeito do pacote (ver 1.1) |
| Negócio Declinou | `orders.status = cancelled` | ok |

##### Contagem por marca (linhas das tabelas 1.1 e 1.2)

| Marca | 1.1 (22 SPAs/funis) | 1.2 (16 extras) | Total |
|---|---|---|---|
| [CONSTRUÍDO] | 0 | 2 | 2 |
| [CONSTRUÍDO, SEM TESTE] | 2 | 0 | 2 |
| [PARCIAL] | 11 | 4 | 15 |
| [A CONSTRUIR] | 7 | 2 | 9 |
| [DEFEITO] | 2 | 8 | 10 |

---


### 3.2 H-B — Artes, gravação e manuseio (Design, Fast, Gifts)


##### 1.1 Uma linha por SPA do escopo

| Item do Bitrix (SPA/funil/etapas/campo) | Herdeiro | Passo P-nn / RN / DD | Estado | Evidência (Repo:arquivo:linha) | Etapas/campos do Bitrix sem equivalente |
|---|---|---|---|---|---|
| **Artes \| Criação (1114)** — 4 funis (52 Coordenação 10 etapas, 56 Designer 8, 1698 Pendências, 1376 Histórico); 5 itens; 17 campos | Promo Design V2 | P08–P09 · RN-16 (8 h) · RN-23 · plano-D4 | **[PARCIAL]** | Editor de mockup `DS:src/App.tsx:149` + `DS:supabase/migrations/20260317181830_272ffdba…:22-32` (`mockup_drafts`, sem status nem responsável); aprovação do cliente por link `DS:supabase/migrations/20261121110000_approval_tokens.sql:15-28`, teste `DS:supabase/functions/mockup-approval/index_test.ts`. Nenhuma tabela de pedido de arte/fila (lista de tabelas do Design: não há `art_request`, `briefing`, fila ou coordenação) | Aguardando Fila · Fila Criação · Prioridades · Em Criação · Correção · Aprovação Coordenador · Aprovado Coordenador · Layout Enviado Vendedor · Pendências · Histórico. Campos: designer responsável, coordenador, motivo de correção, prioridade, briefing, 4 marcos de data/hora, arte igual/repetição, 3 flags #AUTOMAÇÃO |
| **Fechamento \| O.S (1118)** — funil 54 (10 etapas), 1268 Pendências, 1462 Histórico; 32 campos (1 obrigatório) | Promo Design V2 | P20 · DD-11 · DD-37(d) · DD-39/40 | **[PARCIAL]** | Tabela `service_orders` `DS:supabase/migrations/20260317181517_9712c083…:2-38`; status `DS:supabase/migrations/20261127193000_hardening_rls_filas_e_status_transitions.sql:24-27` (aberta, aprovada, em_producao, pronta, entregue, concluida, cancelada); transições `DS:src/features/service-orders/hooks/use-service-orders.ts:38-46`; testes `DS:src/features/service-orders/lib/__tests__/row-to-order.test.ts`, `order-edit-guard.test.ts`, `StatusHistoryPanel.test.tsx` | Programado · Urgente · Diário · Realizando · Correção · Aprovação Compras (o "aprovada" não exige Compras) · Pendências. Campos: coordenador de fechamento (obrigatório), coordenador de compras, vendedor, negócio/item, grupo de produção, data limite de despacho, repetição/arte igual, Pantone estruturado |
| **Ficha \| Técnica \| Artes \| Fechamento (2042)** — 1 funil genérico, 0 itens, 0 campos (VAZIA) | Promo Design V2 (pela DD-37 a ficha vive no Gifts e a O.S. herda) | P20 · DD-37 | **[A CONSTRUIR]** | Nada no Design (padrões: `ficha`, `technical_sheet`, `ftpt` em `src` e `supabase` — só aparece "ficha do personagem" em `DS:src/features/video/pages/CharacterStudio.tsx:117`) | Funil inteiro (era só esqueleto) |
| **Fiber \| Laser (1284)** — 7 funis (Planejamento + Studio FB01–FB04 + Pendências + Histórico); 11 itens; 63 campos | Fast Gravações V2 | P31–P32 · DD-39 · RN-13 | **[PARCIAL]** | Técnica `fiber-laser` `FG:mig/20251212212803…:85`; ordem com máquina `…:29`; fila por máquina (ver 1.2). O Design manda "laser fiber/fibra" e "laser co2" para o mesmo id `laser` `DS:supabase/migrations/20261125180000_fix_fg_technique_map_ids.sql:16-21` | Aprovação Peça Piloto · Material Coletado · Gravação Diária (como fila) · arquivo EZCAD/.EZD · "laser claro/escuro" · foto da peça piloto · entrega do material no estúdio (data + foto) |
| **Laser \| CO2 (1288)** — Planejamento + LC01–LC02; 7 itens; 47 campos | Fast | P31–P32 | **[PARCIAL]** | Técnica `laser-co2` `FG:mig/20251212212803…:86`; Design funde com Fiber (`…20261125180000…:17-18`) | Mesmas lacunas da 1284; o tipo de laser se perde no envio |
| **Laser \| UV (1292)** — Planejamento + LUV01; 5 itens; 42 campos | Fast | P31–P32 | **[PARCIAL]** | Técnica `laser-uv` `FG:mig/20251212212803…:87`; Design manda "laser uv" **e** "dtf uv" para o mesmo id `uv` `DS:…20261125180000…:22,42-43` | Mesmas lacunas; campo do Bitrix "STUDIO / LASER / UV" lista LC-01 (erro de cadastro, ver §3) |
| **Silk \| Têxtil (1296)** — 12 funis (Planejamento + ST01–ST09 + Pendências + Histórico); 30 itens (a mais usada); 43 campos | Fast | P31–P32 | **[PARCIAL]** | Técnica `silk-textile` `FG:mig/20251212212803…:81`; Design funde silk têxtil, vinílico plano e rotativo em `serigrafia` `DS:…20261125180000…:34-37` | Peça piloto · Material Coletado · Diária · registro de perdas com foto · tela/fotolito ligado à ordem |
| **Silk \| Vinílico/UV \| Plano (1300)** — Planejamento + SVP01–SVP05; 15 itens | Fast | P31–P32 | **[PARCIAL]** | `silk-vinyl-flat` `FG:mig/20251212212803…:82`; fundido em `serigrafia` | idem 1296 |
| **Silk \| Vinílico/UV \| Rotativo (1304)** — Planejamento + SVR01–SVR05; 10 itens | Fast | P31–P32 | **[PARCIAL]** | `silk-vinyl-rotative` `FG:mig/20251212212803…:83`; fundido em `serigrafia` | idem 1296 |
| **Tampografia (1308)** — Planejamento + TP01–TP04; 7 itens | Fast | P31–P32 | **[PARCIAL]** | `tampo` `FG:mig/20251212212803…:88`; mapa `tampografia` `DS:…20261125180000…:23-24` | Peça piloto · Material Coletado · clichê ligado à ordem |
| **Hot Stamping (1312)** — Planejamento + HS01; 4 itens | Fast | P31–P32 | **[DEFEITO]** | Fast tem a técnica (`hot-stamp` `FG:mig/20251212212803…:89` e `hotstamp` `FG:supabase/migrations/20261124111000_add_techniques_personalizacao.sql:14`), mas o Design **apaga** "hot stamp/hot stamping" do mapa `DS:…20261125180000…:47-52` → a O.S. fica "skipped" e **não vira ordem no Fast**. Mapa editável na tela (`DS:supabase/migrations/20261127020000_mapa_tecnicas_editavel.sql`): estado em produção NÃO VERIFICADO | Funil inteiro na prática (a O.S. não chega) |
| **Prensa Térmica (1970)** — 12 funis (Planejamento + PRT-01–PRT-11); 14 itens | Fast | P31–P32 | **[PARCIAL]** | `thermal-press` `FG:mig/20251212212803…:90`; Design manda "prensa termica" para `sublimacao` `DS:…20261125180000…:27` (prensa térmica também aplica transfer/DTF) | Peça piloto · Material Coletado · Diária |
| **Silk \| Decalque (2050)** — Planejamento + SD01; 4 itens | Fast | P31–P32 | **[PARCIAL]** | `silk-decal` `FG:mig/20251212212803…:84`; nenhuma linha "silk decalque" no mapa do Design (`DS:…20261125180000…:16-43`) → provável "skipped" (NÃO VERIFICADO) | Peça piloto · Material Coletado |
| **DTF \| Têxtil (1698)** — 1 funil genérico, VAZIA | Fast | P31–P32 | **[PARCIAL]** | `dtf-textile` `FG:mig/20251212212803…:94`; mapa "dtf textil"→`dtf` `DS:…20261125180000…:40-41` | Bitrix só tinha esqueleto; o Fast usa a fila genérica |
| **DTF \| UV (1778)** — 1 funil genérico, VAZIA | Fast | P31–P32 | **[PARCIAL]** | `dtf-uv` `FG:mig/20251212212803…:95`; mapa "dtf uv"→`uv` (mesmo id do Laser UV) | idem |
| **Gravação \| Telas \| Clichês (1702)** — Planejamento Telas/Clichês (7 etapas) + Gravação Telas/Cliché (11 etapas); VAZIA | Fast | P31–P32 | **[A CONSTRUIR]** | Nenhuma fila de produção de tela/clichê (padrões: `clich`, `fotolito`, `stencil`, `emuls`, `tela` em `src` e `supabase/migrations`). Existe só a categoria de insumo `screen` no estoque `FG:supabase/migrations/20260509124023_04666a2c…:5` | Todas: Fila Agendamento · Material Agendado/Produção/Finalizado · Fila/Diária/Em Gravação · Aprovação Peça Piloto · Gravação Finalizada · Registro Percas · Liberado Coleta · Coletado |
| **Corte \| Mídia (1974)** — Planejamento + CM01–CM03; VAZIA | Fast | P31–P32 | **[DEFEITO]** | Fast tem `cut-media` e `corte` (`FG:mig/20251212212803…:96`; `FG:…20261124111000…:12`); o Design apaga "corte/corte midia" do mapa `DS:…20261125180000…:49` → O.S. não chega | Funil inteiro na prática |
| **Sublimação \| Caneca (1978)** — Planejamento + SC01–SC02; VAZIA | Fast | P31–P32 | **[PARCIAL]** | `sublimation-mug` `FG:mig/20251212212803…:92`; mapa "sublimacao caneca"→`sublimacao` `DS:…20261125180000…:28-29` | Peça piloto · Registro Percas · Liberado Coleta |
| **Decalque \| Forno (1988)** — 8 funis (Planejamento, SD01, AP01–02, FN01–FN04); VAZIA | Fast | P31–P32 | **[DEFEITO]** | Fast tem `decal-oven` e `decalque` (`FG:mig/20251212212803…:93`; `FG:…20261124111000…:13`); o Design apaga "decalque/decalque forno" do mapa `DS:…20261125180000…:50` | Funil inteiro na prática; no Bitrix o funil 1172 tem etapas "Nome/Nome/Nome" (não copiar) |
| **Aplicação \| Mídia (1992)** — Planejamento DTF-UV/Decalque + AP01–AP03; VAZIA | Fast | P31–P32 | **[PARCIAL]** | `dtf-uv-application` `FG:mig/20251212212803…:93-94`; mapa "aplicacao dtf uv"→`uv` `DS:…20261125180000…:43` | Peça piloto · Registro Percas |
| **REQ \| Materiais \| Gravação (1756)** — funil 786: Solicitações Urgente/Diária/Programadas → Material a Caminho → Entregue → Pendências; VAZIA; filho 1686 REQ Estoque/Triagem | Fast (pede) + Estoki (entrega) | P31 · RN-33/35 | **[A CONSTRUIR]** | Fast só tem estoque de insumos com baixa ligada à ordem (`inventory_items`/`inventory_movements` `FG:supabase/migrations/20260509124023_04666a2c…:2-12,33-41`, teste `FG:src/features/inventory/hooks/useInventory.test.ts`); pedido de material ao estoque com fila e "a caminho/entregue": nada encontrado (padrões: `requisi`, `material_request`, `promo.?supply`, `solicitacao_interna`) | Todas as 6 etapas |
| **Ficha \| Técnica \| Gravação (1958)** — 18 funis (um por técnica, inclusive variantes rotativas); 2 itens; 17 campos de parâmetro | Fast (biblioteca) + Gifts (FTPT) | DD-37 · anexo FICHA-TECNICA | **[PARCIAL]** | Fast: `technical_sheets` (técnica × categoria × material, passos, materiais, dicas, máquina recomendada) `FG:supabase/migrations/20251213164630_61ce46c4…:21-35,38-48,50-58`; versões e testes `FG:src/hooks/technical-sheets/useTechnicalSheetVersions.test.tsx`, `FG:src/hooks/technical-sheets/useSheetCatalogMutations.test.ts`; tela `/knowledge` `FG:src/routes/AppRoutes.tsx:248`. A ficha **não se liga à ordem** (a tabela `jobs` não tem `technical_sheet_id`; só manutenção/TPM têm — `FG:supabase/migrations/20260508134459_928b5a62…:3`) | Parâmetros estruturados: tinta (9 tipos), marca de tinta, tela (tamanho e fios), rodo (tipo, tamanho, dureza shore, acabamento), demãos, esteira UV (velocidade/temperatura), flash cure — hoje só texto livre |
| **Gestão \| Manuseio (1518)** — 11 funis: Planejamento \| Times + Time Manu 01 + Manu 02–10; VAZIA | Fast | P33 · plano-D32 · DD-39 | **[PARCIAL]** | Tarefa de embalagem nasce quando a ordem termina `FG:supabase/migrations/20260723125433_314d8f93…:26-43,209-230`; status pending/in_triage/packaging/ready_to_ship/on_hold `…:29-30`; defeitos com foto e decisão `…:96-110`; telas `/packaging` e `/packaging/kiosk` `FG:src/routes/AppRoutes.tsx:208-209`; testes `FG:src/features/packaging/services/packagingService.test.ts`, `FG:src/features/packaging/types/packaging.schema.test.ts`, `FG:src/pages/PackagingKioskPage.error.test.tsx`, `FG:tests/e2e/packaging.spec.ts` | Times Manu 01–10 e Planejamento por time · Manuseio Agendado/Urgente/Diário (fila) · Aprovação Peça Piloto (1º kit) · Registro Percas (etapa) · Contagem · Material Coletado |
| **Conserto \| Interno (1744)** — funil 780: Solicitações → Diário → Urgente → Em Conserto → Consertado / Sem Conserto → Pendências; VAZIA | **Estoki V2** (a §8.2 do manual diz Fast — ver §3) | P29 · plano-D60 | **[PARCIAL]** | `ES:supabase/migrations/20261130130000_UI_setor_conserto.sql:1-40` (quantidade recuperada × perdida, com trava de soma); tela `ES:src/pages/SetorConserto.tsx`; teste `ES:src/features/quality/services/__tests__/consertoService.test.ts`. No Fast só existe a decisão `rework` de defeito do manuseio `FG:…20260723125433…:104-105` | Fila Diário/Urgente · Pendências |
| **Box \| Manuseio (2264)** — Box Entrada (7 etapas, com "Nome/Nome" não configuradas) e Box Saída; VAZIA | **não definido** no manual (§8.2 não cita a 2264) | P33/P34 | **[A CONSTRUIR]** | Nada no Fast nem no Estoki (padrões: `box`/`boxes` nas migrations dos dois) | Funil inteiro (era esqueleto) |

##### 1.2 Funis, etapas e campos que carregam regra

| Item do Bitrix (SPA/funil/etapas/campo) | Herdeiro | Passo P-nn / RN / DD | Estado | Evidência (Repo:arquivo:linha) | Etapas/campos do Bitrix sem equivalente |
|---|---|---|---|---|---|
| Funis 52 Coordenação e 56 Designer (fila, prioridades, correção, aprovação do coordenador, envio ao vendedor) | Design | P08 · RN-16 · plano-D4 | **[A CONSTRUIR]** | Nada encontrado (padrões: `coordena`, `fila de arte/criação`, `art_request`, `briefing`, `sla`, `priority`, `motivo`, `correcao` em `src`, `supabase/functions` e `supabase/migrations` do Design) | As 10 etapas da Coordenação e as 8 do Designer |
| Etapa "✨ Layout Aprovado Cliente" | Design | P09 · RN-23 | **[CONSTRUÍDO]** | `DS:supabase/migrations/20261121110000_approval_tokens.sql:15-28` (pendente/aprovado/reprovado/expirado, nota da decisão); página `DS:src/App.tsx:105`; teste `DS:supabase/functions/mockup-approval/index_test.ts` | Não passa pela etapa "Layout Enviado Vendedor" (ver §3, D16) |
| Campo ARTES / MOCK UP (1114) | Design | P08 | **[CONSTRUÍDO]** | `DS:src/App.tsx:134-149` (novo, rascunhos, editor); testes `DS:src/features/mockup/hooks/__tests__/use-mockup-editor-exports.test.ts` e outros 4 | Sem vínculo com orçamento/item (o mockup não tem `quote`/`pedido`) |
| Campos MOTIVO / CORREÇÃO LAYOUT (6 motivos), PRIORIDADE (alta/média/baixa), 4 marcos DATA/HORA (solicitação, delegação, envio ao coordenador, envio ao vendedor), DESIGN RESPONSÁVEL, COORDENADOR, BRIEFING | Design | P08 · RN-16 | **[A CONSTRUIR]** | Nada encontrado (mesmos padrões acima; `mockup_drafts` só tem nome, produto, miniatura e estado do editor `DS:…20260317181830…:22-32`) | Todos |
| Funil 54 Fechamento O.S. (Solicitações → Programado/Urgente/Diário → Realizando → Correção → Aprovação Compras → Aprovado → Finalizado → Pendências) | Design | P20 | **[PARCIAL]** | `DS:…20261127193000…:24-27`; `DS:src/features/service-orders/hooks/use-service-orders.ts:38-46` | Programado/Urgente/Diário · Realizando · Correção · Aprovação Compras · Pendências. O Design tem estados que são do Fast/Estoki (em_producao, entregue, concluida) |
| Prioridade da O.S. enviada ao Fast | Design → Fast | P20 · P31 | **[DEFEITO]** | `DS:supabase/functions/integration-dispatcher/adapters/fast_gravacoes.ts:61` (`priority: "high"` fixo) | A fila Programado/Urgente/Diário definida por Compras não chega ao Fast |
| Uma SPA por técnica (1284…2050, 1698…1992) × mapa de técnicas Design → Fast | Design → Fast | P20 · P31 · DD-37 | **[DEFEITO]** | `DS:supabase/migrations/20261125180000_fix_fg_technique_map_ids.sql:16-43` funde Fiber+CO2→`laser`, Laser UV+DTF UV+Aplicação DTF-UV→`uv`, Silk têxtil/plano/rotativo→`serigrafia`, Prensa térmica→`sublimacao`; `:47-52` apaga corte, decalque, embossing e hot stamping | O tipo exato de técnica (e, com ele, a máquina e a ficha) se perde no envio |
| Funil Planejamento das técnicas principais (9 etapas: Criar agendamento → Material agendado → Urgente → Diária → Em gravação → Aprovação peça piloto → Material finalizado → Material coletado[S] → Pendências[F]) | Fast | P31–P32 | **[PARCIAL]** | Estados `FG:src/features/jobs/services/jobStateMachine.ts:13-23` (queue, scheduled, ready, production, paused, delayed, rework, finished, cancelled); colunas `FG:src/pages/KanbanBoard.tsx:40-50`; CHECK `FG:supabase/migrations/20260723125433_314d8f93…:19-21`; teste `FG:src/features/jobs/services/jobStateMachine.test.ts` | **Urgente** e **Diária** viram só prioridade (`urgent`; não há "diária/programada") · **Aprovação peça piloto** (nenhum estado) · **Material coletado** (nenhum estado; a embalagem nasce sozinha) · **Pendências** com motivo padrão (há só `delay_reason`/`rework_reason` livres) |
| Funis "Studio \| XX01…" (um por máquina/posto) e campo STUDIO / <técnica> (FB-01…, PRT-01…11) | Fast | P31 · P13 (capacidade) · RN-32 | **[CONSTRUÍDO]** | Cadastro `machines` com técnica `FG:mig/20251212212803…:12-19`; ordem com `machine_id` `…:29`; calendário diário com uma linha por máquina `FG:src/components/calendar/CalendarTimeline.tsx:179,263` (`FG:src/pages/DailyCalendar.tsx:331`); conflito por máquina `FG:src/features/jobs/hooks/useSchedulingConflicts.ts:50-60`; testes `FG:src/features/jobs/hooks/useSchedulingData.test.tsx:142-153` (`getJobsByMachine`) e `FG:src/features/jobs/hooks/useDragDrop.test.ts` | O cadastro inicial do repositório tem 10 máquinas com outros códigos (`FG:mig/20251212212803…:99-109`); os ~45 postos do Bitrix (tabela em §2, R8) não estão no código — cadastro real em produção NÃO VERIFICADO. A máquina não vem do Patrimônio do Finance (RN-32; ver §3) |
| Funil curto das técnicas de apoio (Planejamento 7 etapas) + funis Studio de apoio (11 etapas, com Aprovação Peça Piloto e Registro Percas) | Fast | P31–P32 | **[PARCIAL]** | Mesma fila genérica da linha acima | Registro Percas (etapa obrigatória antes de liberar) · Material Liberado Coleta · Material Coletado · Peça piloto |
| #AUTOMAÇÃO / FOTO PILOTO ENVIADA + APROVAÇÃO / PEÇA PILOTO (arquivo, múltiplo) — em todas as 9 SPAs com campos | Fast | P32 · DD-39 · DD-40 | **[A CONSTRUIR]** | Nenhuma ocorrência de `piloto`, `primeira peça`, `first_piece`, `pilot` em `FG:src` e `FG:supabase` | Foto, quem aprovou (vendedor + coordenador de design + cliente quando marcado), quando, motivo da reprovação, trava do lote |
| APROVAÇÃO / PEÇA PILOTO na O.S. (1118) | Design | P20 · DD-39 | **[DEFEITO]** | Caixa sim/não **desmarcada por padrão** `DS:…20260317181517…:30`; não vai no envio ao Fast `DS:supabase/functions/integration-dispatcher/adapters/fast_gravacoes.ts:55-74` | DD-39: a primeira peça é de **toda** O.S.; a marca deveria dizer só "o cliente também aprova" |
| QUANTIDADE DE PERCAS (número) + REGISTRO DE PERCAS (arquivo) | Fast | P32 · RN-13 | **[CONSTRUÍDO]** | `jobs.lost_pieces` `FG:mig/20251212212803…:39`; detalhe `production_losses` (quantidade, operador, nota) `FG:supabase/migrations/20260512175348_b2547eed…:2-9` + tipo OEE `FG:supabase/migrations/20260516190619_29267167…:3`; testes `FG:src/features/jobs/hooks/useSchedulingData.test.tsx:161-168`, `FG:src/components/jobs/JobDetailsModal.cancel.test.tsx` | Foto da perda ligada ao registro (só há `production_photos` geral da ordem); `loss_category` aparece no tipo `FG:src/integrations/supabase/types.ts:1582` mas nenhuma migration a cria |
| Regra RN-13 (até 2%; acima, o gravador repõe ou abate; aviso a Compras e ao vendedor) | Fast | P32 · RN-13 · DD-44/50 | **[A CONSTRUIR]** | Nenhum limite de 2% nem reposição/abate (padrões: `0.02`, `2 ?%`, `threshold`, `excess`, `loss_rate` — `loss_rate` só existe como meta de operador `FG:src/components/operators/CreateGoalModal.tsx:85`) | Cálculo %, alerta, reposição/abatimento |
| ARTE IGUAL / PEDIDO ANTERIOR + REPETIÇÃO / PEDIDO (1114, 1118 e 9 SPAs de gravação) | Design + Fast | P20 · V5-27 | **[PARCIAL]** | Só cópia manual: "Duplicar OS" `DS:src/features/service-orders/pages/ServiceOrderList.tsx:164,562`; `FG:src/features/jobs/hooks/useDuplicateJob.ts:11` | Marca "arte igual" e vínculo com o pedido anterior (para reaproveitar arquivo, tela/clichê e configuração) |
| RESPONSÁVEL / GRAVAÇÃO | Fast | P32 | **[CONSTRUÍDO]** | `jobs.operator_id` `FG:supabase/migrations/20260512171551_633dc19f…:1-6`; operador × máquina `FG:supabase/migrations/20251214111919_d4d04242…:2`; teste `FG:src/components/operators/MachineAssignmentModal.test.tsx` | — |
| Dados técnicos da O.S.: TÉCNICA (lista), LOCAL, TAMANHO, GRAVAÇÃO/CORES (1–4/full), CÓDIGO PANTONE, ATENÇÃO! (3 alertas), arquivos JPG/CDR/fotolito/EZD | Design → Fast | P20 · P31 · DD-38 | **[PARCIAL]** | Design guarda em texto livre: técnica, área, largura/altura, cores da arte, arquivo `DS:…20260317181517…:15-24`; Pantone como texto `DS:src/features/service-orders/pages/ServiceOrder.tsx:711-713`; arte `art_asset_id` `DS:supabase/migrations/20260421123743…`. Fast recebe só nº, cliente, produto, quantidade, técnica, data e notas `DS:supabase/functions/integration-dispatcher/adapters/fast_gravacoes.ts:55-74`; a ordem do Fast tem só `gravure_color` `FG:mig/20251212212803…:35` | Local, tamanho, cores, Pantone, alertas e arquivos não chegam ao estúdio; "ATENÇÃO!" vira observação livre |
| COORDENADOR / FECHAMENTO (obrigatório), COORDENADOR / COMPRAS, VENDEDOR, NEGÓCIO / ÍTEM | Design | P20 | **[A CONSTRUIR]** | `service_orders` só tem quem criou e quem alterou por último (`user_id`, `last_modified_by`) `DS:…20260317181517…:4` e `DS:supabase/migrations/20260513165119_6d0b8ab1…`; sem `pedido_id`/`item_id` (padrões: `pedido_id`, `item_id`, `vendedor`, `seller`, `coordenador`) | Todos |
| GRUPO / PRODUÇÃO (pronta entrega liso · fabricado liso · fabricado personalizado) e DATA LIMITE / DESPACHO | Design | P20 (+2% no fabricado) | **[A CONSTRUIR]** | Nada encontrado (padrões: `fabricado`, `pronta.entrega`, `despacho` no Design) | Os 3 tipos que decidem se a O.S. fecha antes da compra e se leva +2% |
| Parâmetros da Ficha 1958 (tinta, marca, tela/fios, rodo, demãos, esteira UV, flash cure, grupo de produto) | Fast (biblioteca) / Gifts (FTPT) | DD-37 | **[A CONSTRUIR]** | Fast só tem materiais da ficha como texto (`technical_sheet_materials.name/specification/quantity` `FG:…20251213164630…:50-58`); Gifts: nada (padrões: `demão`, `shore`, `rodo`, `flash.?cure`, `mesh`, `ink_type`) | Todos os 17 campos como listas de valores |
| Ficha Técnica Produto × Técnica (DD-37a) | Gifts | P07 · P20 · DD-37 | **[PARCIAL]** | `product_personalization_areas` (produto × técnica × área, tamanho máximo, nº de cores, custos) `GF:supabase/migrations/20260324201423_2dcd7bae…:2-20` — nenhuma tela lê essa tabela (`from('…personaliz…')` no `src` só acha `quote_item_personalizations` e `personalization_techniques`); regras técnica × material na tabela de preço `GF:supabase/migrations/20261205160000_tecnica_jato_areia_e_uvdig_papel.sql:8-24` | Parte de produção da ficha (tinta, tela, demãos, cura, laser), versão, aceite pelo Fast |
| Funis do Manuseio por time (Planejamento \| Times; Manu 01–10) | Fast | P33 · plano-D32 | **[A CONSTRUIR]** | Nenhum time/bancada no manuseio (padrões: `team_id`, `team`, `bancada`, `workbench`, `equipe` em `FG:src/features/packaging` e migrations) | Distribuição por time, fila por time |
| Tarefa de manuseio/embalagem (Fila → Em Manuseio → Finalizado, com checklist e defeitos) | Fast | P33 | **[CONSTRUÍDO]** | `FG:…20260723125433…:26-43,96-110,209-230`; checklist `FG:supabase/migrations/20260723150514_21fd854c…:3,34`; testes citados na linha da 1518 | (as lacunas estão na linha da 1518) |
| ENTREGA MATERIAL / STÚDIO (data + arquivo/foto) e #AUTOMAÇÃO / MATERIAL AGENDADO | Fast (+ Estoki) | P31 · RN-35 | **[A CONSTRUIR]** | Nada encontrado (padrões: `material_received`, `received_at`, `entrega…material`, `triagem` em `FG:supabase/migrations` e `FG:src/features/jobs`) | Registro de quando e com que foto o material chegou ao estúdio |

---


### 3.3 H-C — Compras, homologação de fornecedor e financeiro (Supply, Finance)


##### 1a. Compras (grupo 4) — herdeiro Promo Supply V2

| Item do Bitrix (SPA/funil/etapas/campo) | Herdeiro | Passo P-nn / RN / DD | Estado | Evidência (Repo:arquivo:linha) | Etapas/campos do Bitrix sem equivalente |
|---|---|---|---|---|---|
| **Gestão \| Compras (1186)** — 5 funis: PE Liso, Fabricado Personalizado, Fabricado Liso, O.S. Gravação PE Liso, Visão 360º (8 itens, congelada) | Supply | P21–P25 · DD-10 · DD-34 | **[DEFEITO]** as três linhas de compra existem só na tela; no banco toda solicitação é `material` e a tela converte `material`→PE_LISO, então Fabricado some | SUP:`supabase/migrations/20251220181110_c3da115e-7cad-4dc4-b147-3b888d4c332e.sql:95` (tipo ∈ material/servico/equipamento/urgente/contrato); SUP:`supabase/functions/receive-os-sync/mapping.ts:9-10` (tudo entra `tipo='material'`); SUP:`src/pages/solicitacoes/solicitacoesHelpers.ts:83` (material→PE_LISO, servico→FAB_LISO, resto→FAB_PERSONALIZADO); SUP:`src/schemas/solicitacao.schema.ts:10` | Pedido automático/semi-automático (só XBZ/SPOT têm API); Pagamento validado fornecedor; Solicitar cancelamento pedido; Status pedido fornecedor; Coleta/Entrega autorizada; Solicitações pagamento entrada; Fornecedor validou recebimento pedido+pagamento; funil O.S. Gravação inteiro |
| **Suprimentos \| Compras (1370)** — 5 funis de insumos (solicitação, cotação PE/fabricado, compra PE/fabricado) | Supply (+ Estoki para insumos internos, Parte 4) | P21–P22 | **[PARCIAL]** Supply aceita qualquer material e tem prioridade (baixa/média/alta/urgente), mas não distingue insumo de revenda | SUP:`supabase/migrations/20251220181110_…sql:95-97` | "Compras validadas"; Prazo urgente × normal só via `prioridade`; Lista de transmissão; Aguardando liberação de coleta; Coleta autorizada |
| **Acompanhamentos \| Compras (1440)** — Status XBZ/Spot/Asia Import/PE Liso; Fabricação Personalizado/Liso/Insumos | Supply | P24 · DD-39 · DD-29 | **[PARCIAL]** existe status de produção por item e faixa de prazo (no prazo/atenção/crítico/atrasado) com testes; faltam etapas de pagamento e coleta | SUP:`supabase/migrations/20260517123005_23dd31d1-6cda-4234-9f92-7307db517b26.sql:16` (`pendente, primeira_peca, em_producao, personalizando, concluido`); SUP:`src/pages/acompanhamento/AcompanhamentoHelpers.ts:17,73-94`; testes SUP:`src/pages/acompanhamento/__tests__/statusKanban.test.ts` | Produção "risco de atraso" como etapa própria (existe só como cor); Pedido finalizado; **Solicitação pagamento restante**; Pagamento validado fornecedor; Material liberado coleta/entrega; status por fornecedor Asia Import |
| **Ordem \| Serviço (1444)** — Fluxo O.S. (Gravação/Fabricação/fechamento Padrão·Urgente·Diário), O.S. Gravação, O.S. Fabricação | Design (fechamento) + **Supply** (O.S. à gravadora/fabricante, DD-11) | P20 · P32b · DD-11 | **[A CONSTRUIR]** no Supply (Design fora do meu escopo — NÃO VERIFICADO) | nada encontrado em SUP (padrões: `gravadora`, `gravação`, `ordem de servi`, `tecnica`) — a técnica só vira texto livre: SUP:`supabase/functions/receive-os-sync/mapping.ts:165,179` | O.S. enviada; Gravação/Fornecedor validou recebimento; filas Padrão/Urgente/Diário; campos TÉCNICA GRAVAÇÃO, QTDE CORES, VALOR NEGOCIADO GRAVAÇÃO |
| **Cotação \| Compras (1998)** — Planejamento Compras, Planejamento Fechamento O.S., Cotação PE Liso/Fab Pers/Fab Liso/Gravação, Visão 360º | Supply | P21 · RN-16 · DD-34 | **[PARCIAL]** cotações por solicitação + comparação "menor total" com testes; sem separação automática por tipo e sem cotação de gravação | SUP:`supabase/migrations/20251220181110_…sql:150,169` (cotacoes, status pendente/analisando/aprovada/rejeitada/expirada); SUP:`src/pages/cotacao/cotacaoHelpers.ts:50-55`; testes SUP:`src/pages/cotacao/__tests__/cotacaoComparadores.test.ts` | "Automação Separação Tipo Produto"; Compras tiragem adicionada; funil Planejamento Fechamento O.S. inteiro (é do Design); Cotação Gravação; Fornecedor principal × secundários × sugerido pelo comercial |
| **Cotações \| Fornecedores (2074)** — Cotação Fornecedores / Cotação Gravação / Histórico | Supply | P21 · DD-03 (Zapp transporta) | **[PARCIAL]** ranking "+ barato" existe (ordenação por total); "+ rápido" só como texto; envio a fornecedor por WhatsApp/e-mail não existe | SUP:`src/pages/cotacao/cotacaoHelpers.ts:54-71`; nada de Zapp em SUP (padrão `zapp`: 0 arquivos) | Levantamento fornecedores secundários; **Lista de transmissão**; Cotação semiautomática/automática; Ranking + rápido; Gravação selecionada; campos TEXTO COTAÇÃO, ENVIAR COTAÇÃO (WhatsApp/e-mail), FILTRO FORNECEDORES |
| **Solicitação \| Revenda (2212)** — Cot PE Liso (46), Fab Pers, Fab Liso, Gravação (48), Pendências, Histórico Produto/Gravação | Supply | P21 · DD-34 · DD-44 | **[DEFEITO]** mesma perda das três linhas (ver 1186); funil de gravação não tem casa | mesmas evidências da 1186; SUP:`supabase/functions/receive-os-sync/mapping.ts:9-10` | Reunião alinhamento comercial; Levantamento fornecedores; Lista transmissão; Cotação automática/semi; Ranking + barato/+ rápido como etapas; Cot Gravação inteiro |
| ↳ funil **Homologação \| Fornecedor (1632)** da 2212 (e funil 826 da 1806): Validar → Receita → Escavador → Consulta financeira → Street View → Google → Reclame Aqui → Presencial motoboy → Validado / Risco de fraude | Supply (homologação SU-14/SU-38) | P21 · RN-22 · DD-43 | **[PARCIAL]** só qualificação genérica (requisitos, documentos, nota; status qualified/pending/disqualified), sem teste; sem o checklist do dono e sem homologação provisória | SUP:`src/pages/qualificacao/QualificacaoFornecedores.tsx:48-50`; SUP:`src/hooks/useSupplierQualification.ts:13-26`; SUP:`supabase/migrations/20251220181110_…sql:72` (fornecedor ativo/inativo/bloqueado/pendente) | Todas as 8 etapas de validação; "Risco de Fraude"; **RN-22** provisório (R$ 5.000, 1 compra, 15 dias) — padrão `provisori`: 0 arquivos; regra "não homologado não recebe cotação nem ordem" |
| **Ordem \| Compra (2216)** — PE Liso (27), Fab Pers, Fab Liso, Pendências, Histórico, Pedidos Cancelados | Supply (pede) + Finance (paga) | P22–P23 · DD-10 · RN-21 · DD-43 | **[DEFEITO]** o Supply aprova e marca o pagamento como pago sozinho; não pede nada ao Finance | SUP:`src/hooks/usePagamentos.ts:221-239` (`markAsPaid` → status `pago`; `approvePagamento` → `aprovado` com `aprovador_id` do próprio usuário); SUP:`src/pages/pagamentos/Pagamentos.tsx:71`; SUP:`supabase/migrations/20251220181110_…sql:283` | Pedido automático [CONSTRUÍDO] só para XBZ (`xbz-sync-pedidos`) e SPOT; Enviar pagamento fornecedor; Pagamento validado fornecedor; Solicitação pag. entrada; Pedido em produção |
| ↳ funil **Pedidos Cancelados (1738)** | Supply | RN-11 · RN-36 | **[DEFEITO]** pedido cancelado pode ser **excluído** e não guarda motivo | SUP:`src/features/pedidos/exclusaoPedido.ts:9` (`STATUS_PEDIDO_EXCLUIVEL = ['pendente','cancelado']`); padrão `motivo_cancel`: 0 arquivos | Motivo do cancelamento (campo SOLICITAÇÃO CANCELAMENTO PEDIDO XBZ); histórico permanente de cancelados |
| **Acompanhamento \| Pedidos (2226)** — PE Liso (26), Fab Pers, Fab Liso, Gravação Interna, Gravação Externa, Pendências, Histórico | Supply → Loggi (coleta) / Fast (interna) | P24–P25 · DD-29 · DD-39 | **[PARCIAL]** kanban de acompanhamento com faixa de prazo e status `parcial`; sem liberação de coleta e sem pedido do saldo | SUP:`src/features/pedidos/statusTransitions.ts:19-32`; SUP:`supabase/migrations/20251220181110_…sql:213` (pendente/aprovado/enviado/em_transito/entregue/parcial/cancelado); P25 [A CONSTRUIR] no manual | Pedido em separação; Liberado para coleta; Em rota; **Solicitação transporte → Log** (P25); Aprovação peça piloto (só `primeira_peca`); Finalizado parcial × total; Solicitação pag. restante |
| ↳ funis **Gravação Interna / Gravação Externa** da 2226 | Supply (externa, P32b) + Fast (interna) | P32b · DD-44 · DD-50 · DD-62 | **[A CONSTRUIR]** no Supply | nada encontrado em SUP (padrões `gravadora`, `gravação externa`, `gravacao_externa`) | O.S. enviada gravação; produção prazo/risco/atraso da gravadora; Gravação finalizada total/parcial; Solicitação pagamento gravadora |
| **Compras \| Gravação (1366)** — 1 funil padrão, vazia | Supply | P32b | **[A CONSTRUIR]** | nada encontrado (mesmos padrões) | — (SPA nunca configurada) |

##### 1b. Prospecção \| Fornecedores (grupo 5, parcial)

| Item do Bitrix | Herdeiro | Passo / RN / DD | Estado | Evidência | Sem equivalente |
|---|---|---|---|---|---|
| **Prospecção \| Fornecedores (1806)** — funil Prospecção (padrão) e Validação de Fornecedores (10 etapas, 2 itens); 31 campos de até 3 processos judiciais (nº, tribunal, autor, réu, classe, assunto, valor da causa, status) + "status da automatização n8n" | Singu (cadastro, DD-03) + Supply (homologação) | P21 · DD-43 · SU-14 | **[A CONSTRUIR]** no Supply: nada de processos/Escavador para fornecedor | padrões `escavador`, `reclame`, `processo_judicial` em SUP: 0 arquivos relevantes (os 2 de `street` são endereço) | Todas as etapas de validação; campos de processos judiciais; integração n8n/Escavador para fornecedor |

##### 1c. Financeiro (grupo 10) — herdeiro Promo Finance V2

| Item do Bitrix | Herdeiro | Passo / RN / DD | Estado | Evidência | Sem equivalente |
|---|---|---|---|---|---|
| **Análise \| Cadastro (2006)** funil **Clientes** (1270): Solicitação → Validação Receita → Escavador → Consulta financeira → Crédito aprovado/reprovado | Finance | P16 · RN-07..10 | **[CONSTRUÍDO]** fila de análise da 1ª venda, vinda do Champions; CNPJ automático, Escavador e consulta financeira registrados pelo analista; devolve aprovado/reprovado; limite e nº de parcelas | FIN:`supabase/migrations/20261126193000_analises_credito.sql:16-55` (status pendente/em_analise/aprovado/reprovado; `limite_aprovado`, `parcelas_max`); FIN:`supabase/functions/credito-analise/index.ts:245`; FIN:`src/components/clientes/AnaliseCreditoPanel.tsx:417`; teste FIN:`supabase/functions/_shared/credito/regras_test.ts` | Escavador e consulta financeira são texto manual (não automáticos); 3 processos judiciais estruturados (campos da 2006) |
| ↳ funis **Fornecedores (1718)** e **Transportadoras (1720)** da 2006 | Finance? (ou Supply/Loggi) | DD-43 · DD-36 | **[A CONSTRUIR]** | `analises_credito.origem` só `promo_champions` (FIN:`…analises_credito.sql:18`) | funis inteiros (estavam vazios) |
| Regras de crédito **RN-07..RN-10** (sinal 50% cliente novo, reconsulta 90 dias, bloqueio com boleto vencido 15 dias, boleto 14 dias e 3x só > R$ 5.000) | Finance | P16 · P19 · DD-22 · DD-28 | **[PARCIAL]** só existe limite por cliente; nenhuma das regras temporais/percentuais está codificada | FIN:`supabase/functions/credito-analise/index.ts:245,279` (grava `limite_credito`); padrões `90 dias`/`reconsulta`/`5000`/`sinal` em crédito: nada além de reconsulta de CNPJ | sinal 50%; validade 90 dias; bloqueio por atraso 15 dias; 14 dias à vista; 3x > R$ 5.000 |
| **Contas a Pagar \| Diário (1136)** — funis PIX (68), Boletos (16), Solicitações PIX, Histórico, Pendências | Finance | P23 · DD-43 | **[PARCIAL]** contas a pagar com alçada por empresa (testada), detecção de duplicidade, PIX via Asaas; faltam as etapas operacionais | FIN:`supabase/migrations/20260712113738_8b3287f0-60cd-4532-b198-c3087c7f46b5.sql:3-5` (pendente/pago/vencido/cancelado/parcial); teste FIN:`src/components/contas-pagar/__tests__/RegistrarPagamentoDialog.alcada.test.tsx:2-6`; FIN:`supabase/functions/asaas-proxy/index.ts:732` | Solicitação Urgente × Diária; Automação validar PIX; Pagamento automático × manual × **não realizado** (com motivo); Enviar/Arquivar comprovante; vínculo com ordem de compra |
| Separação anti-fraude **"Supply só pede, Finance só paga"** (1136 PIX + 2216) | Supply + Finance | DD-10 · plano-D1 · DD-43 | **[DEFEITO]** os dois lados violam: Supply paga sozinho; Finance mantém tela de pedido de compra; não há canal Supply→Finance | SUP:`src/hooks/usePagamentos.ts:221-239`; FIN:`src/routes/financeiroRoutes.tsx:183` (rota `/compras`) + FIN:`src/pages/Compras.tsx:61` (`pedidos_compra`); FIN:`supabase/migrations/20260509124809_15e4585b-8aa7-4c90-bed7-97264b3f8b77.sql:2`; padrão `supply` em FIN functions: só `credito-solicitacao` | pedido de pagamento do Supply; aviso "pago" de volta; visão do Financeiro invisível a Compras |
| **Créditos \| Fornecedores (1752)** — Créditos XBZ (qtd pedido, qtd comprou, qtd devolução, valor unitário) | Supply (hoje) / Finance (RN-34) | RN-34 · P29 | **[CONSTRUÍDO]** crédito de fornecedor nascido de devolução e abatido no pagamento, com testes — mas mora no Supply | SUP:`supabase/migrations/20260321004207_7804c1ec-1e9d-4651-85ea-6fdf82dd01ec.sql:45-57`; SUP:`src/components/pagamentos/PagamentoDetailModal.tsx:50,206`; testes SUP:`src/hooks/__tests__/useDevolucoes.credito.test.tsx` | no Finance não há crédito de fornecedor (padrão `xbz`: 0; RN-34 pede o Finance retendo/abatendo) |
| **Contas a Pagar \| Futuro (1878)** — Futuras (agendadas, pag. parcial, quitadas), Boletos a vencer, Impostos a vencer | Finance | P23 · P41 | **[PARCIAL]** recorrentes e parcelamento existem; "boletos a vencer" (caixa de entrada de boletos recebidos) não | FIN:`supabase/migrations/20251224130327_7fcb2545-3aea-42ab-9af9-bb16ee1db8b4.sql:2` (pagamentos_recorrentes); colunas `total_parcelas`, `parcela_atual`, `recorrencia_parent_id` em `contas_pagar` | Caixa entrada/análise de boletos recebidos; Pagamento não validado; status do campo STATUS FATURAMENTO CP FUTURAS (débito criado → boleto emitido → ag. vencimento → paga parcial → quitada) |
| **Gestão \| Contas \| Pagar (1946)** — valor total/pago/restante, até 3 pagamentos | Finance | P23 | **[CONSTRUÍDO, SEM TESTE]** pagamento parcial (`valor_pago`, status `parcial`) | FIN:`supabase/migrations/20260712113738_…sql:3-5`; coluna `valor_pago` em `contas_pagar` | — |
| **Contas a Pagar Exemplo (2268)** — na verdade régua de **cobrança** Asaas: Aguardando → Gerar cobrança Asaas → Erro emissão → Vencimento → Atraso ≤29 / +30 / +60 → Paga | Finance | P40 · DD-42 | **[PARCIAL]** cobrança Asaas e régua existem; faixas 30/60 dias e "erro na emissão" não | FIN: tabelas `asaas_payments`, `regua_cobranca` (FIN:`supabase/migrations/20251224131124_ba505513-65a5-41ab-a825-33ced2883024.sql:2`) | Erro na emissão do boleto; faixas +30 e +60 dias |
| **Auditoria \| Saídas (1140)** — 11 funis: Folha, Fretes, Acerto Gravações, Pagamentos Fornecedores, Remuneração Variável, Vale Transporte, Lalamove, Melhor Envio, INSS, FGTS, Simples (vazia) | Finance (+ Loggi para fretes, DP para folha) | P41 · RN-36 | **[A CONSTRUIR]** `auditoria_financeira` é só log de alterações, não auditoria por tipo | FIN:`supabase/migrations/20260317000749_a5a47522-0909-46d5-bc2e-1ee69a61a744.sql` (auditoria_financeira = tabela, operação, dados antigos/novos); padrão `melhor envio` em FIN: 0; `lalamove` só em stubs de tokens | Todas as 11 auditorias; Finance só tem peças soltas (folha resumida `folha_pagamento`, tributário INSS/FGTS) |
| **Boleto Bancário (1238)** — Emissão (82), Status Pagamento (14) | Finance | P40 · RN-10 | **[PARCIAL]** boletos e emissão via Asaas; status simples | FIN:`supabase/migrations/20251214202322_c2c8f197-ca41-4b7a-bc54-9b03076d0d5c.sql:2`; FIN:`supabase/migrations/20260825220000_check_constraints_e46.sql:211` (pendente/enviado/pago/vencido/cancelado); teste só de código de barras FIN:`src/components/boletos/__tests__/BoletoBarcode.test.tsx` | Valores/datas validados; Emissão automática × manual; Enviar cliente; Validar recebimento; Vence essa semana / Vence hoje / Vencido 1-3-7 dias / Inadimplente; registro Sicoob (padrão `sicoob`: 1 arquivo) |
| ↳ funil **"Fluxo de Cadência \| Cobrança" (1454)** da 1238 | Finance gera, Zapp entrega | DD-42 · RN-17 | **[DEFEITO]** régua existe (−3, 0, +1, +7 dias), mas WhatsApp só monta link `wa.me` (não envia), não passa pelo Zapp e não avisa o vendedor | FIN:`supabase/migrations/20251224131124_…sql:84-100`; FIN:`supabase/functions/executar-regua-cobranca/index.ts:233-257`; FIN:`supabase/functions/whatsapp-ia-proativo/index.ts:498` | aviso 1 dia antes (DD-42 pede −1, régua tem −3); aviso ao vendedor da carteira; entrega pelo Zapp |
| **PIX e Transferências (1242)** — Programação PIX/Transferência, Agendados por mês (vazia) | Finance | P40 | **[PARCIAL]** tela PixHub e `pix_templates` existem; programação de recebimentos NÃO VERIFICADA em detalhe; sem teste encontrado | FIN:`src/pages/PixHub.tsx`; FIN:`supabase/migrations/20260317204739_9b9bd442-5bde-4395-8f30-805fe7e4754f.sql:3` | Programar datas; Agendados / Pagos / Em aberto por mês |
| **Auditoria \| Entradas (1428)** — Auditoria Boletos, Auditoria PIX (vazia) | Finance (conciliação) | P40 | **[CONSTRUÍDO]** coberto pela conciliação de recebimentos (tela + testes) | FIN:`supabase/migrations/20260317000749_…sql:174` (conciliacoes); teste FIN:`src/hooks/__tests__/useConciliacao.confirmar.test.tsx` | — |
| **NF \| Simples Remessa (1470)** — Solicitações → Validadas (ajuste valor/peso) → Emissão automática/manual → Emitida (22 no histórico) | Finance | P36 · plano-D16 · DD-26/27 | **[A CONSTRUIR]** não há NF de simples remessa nem modo fiscal; "remessa" no Finance é logística do Bling | padrões `simples remessa`, `5.923/6.949`, `modo_fiscal`, `venda a ordem`: 0; `remessa` só em FIN:`src/components/bling/BlingLogisticaPanel.tsx:33` | Toda a SPA; campos NATUREZA (simples remessa), PESO BRUTO/LÍQUIDO, VOLUMES, TIPO DE FRETE, "endereço de entrega = faturamento?" |
| **NF \| Faturamento (1474)** — Emissão NF (Solicitações → Validação tiragem/valores → Emissão auto/manual → Emitida → Tipo pagamento → Enviar cliente → Validar recebimento → Cancelar), Tipos Pagamento, Histórico | Finance (Bling por empresa emissora) | P36 · P40 · DD-17 · DD-23 | **[DEFEITO]** NF-e via Bling existe (criar, enviar SEFAZ, cancelar; testes), mas guarda **um único token Bling**: ao autorizar uma conta apaga as outras — só 1 das 3 empresas emite | FIN:`supabase/functions/bling-proxy/index.ts:564-572` (criar/enviar/cancelar NF-e); FIN:`supabase/functions/bling-proxy/index.ts:807` (`bling_tokens.delete().neq(...)`); testes FIN:`src/hooks/useCancelamentoNFe.test.ts` | Validação de tiragem/valores; Enviar ao cliente (Zapp); Validar recebimento pelo cliente; NF por empresa emissora |
| **Contas a Receber (1674)** — Negócios (emitido → entregue parcial/total → faturado parcial/total), Pedido/Item, Realizar programação, Boletos vencidos | Finance | P19 · P40 · plano-D17 | **[PARCIAL]** contas a receber existem (tela + 11 testes), mas não nascem do pedido: Champions só fala com o Finance sobre crédito | FIN:`supabase/migrations/001_create_tables.sql:116`; padrão `champions` em FIN: só arquivos de crédito; padrões `entregue_parcial`/`faturado_parcial`/`pedido.entregue`: 0 | Negócio emitido; Entregue parcial/total; Faturado parcial/total; títulos por item |
| **Contas \| Bancárias (2002)** | Finance | — | **[CONSTRUÍDO, SEM TESTE]** contas bancárias por empresa | FIN:`supabase/migrations/20251214170739_b7e0e8b0-39a4-42c5-844e-0a57a5e3916d.sql:193-196` | — |
| **Centro \| Custos (1246)** — 9 funis: Negócio, Item, Logística, Transportadoras, Produtos Revenda, Embalagens, Gravação, Tecnologias, Insumos (vazia) | Finance | P41 · DD-10 | **[PARCIAL]** árvore de centros de custo com orçado × realizado; sem teste; sem custo por negócio/item; as 9 categorias do Bitrix não estão semeadas | FIN:`supabase/migrations/20251214170739_…sql:220-228`; FIN:`src/pages/CentroCustosArvoreOrcadoVsRealizado.tsx` | Custo por negócio e por item do pedido; categorias do dono |
| **Plano de Contas (1338)** — campo IMPOSTOS (INSS, FGTS, Simples) | Finance | — | **[CONSTRUÍDO]** | FIN:`supabase/migrations/20260317000749_…sql:16`; teste FIN:`src/lib/__tests__/plano-contas-csv-importer.test.ts` | — |
| **Conciliação \| Bancária (1432)** — Pagar e Receber: Auditada automação/manual, Discrepância valor/data, Transação ausente no sistema/no extrato | Finance | P40 · DD-68 | **[CONSTRUÍDO]** conciliação + divergências + tela + testes | FIN:`supabase/migrations/20260508115859_fdb6b6f7-0ab1-4c36-b14b-9ce769d5bf1c.sql:21-26` (tipos saldo_final/valor_parcial/data_descolada); testes FIN:`src/components/conciliacao/__tests__/ConciliacaoManualDialog.test.tsx` | "Transação ausente no sistema" e "ausente no extrato" como tipos explícitos |
| **Jurídico (1782)** — vazia | nenhum definido | — | **[A CONSTRUIR]** | "jurídico" no Finance é só etapa/tom da régua: FIN:`src/components/cobranca/ReguaCobrancaConfig.tsx:75` | SPA inteira (sem desenho) |
| **Contabilidade (1786)** — vazia | Finance | — | **[CONSTRUÍDO]** lançamentos contábeis, SPED, acesso do contador, com testes | FIN:`supabase/migrations/20260421123700_26d4bd4b-8ec6-422d-9f6b-0800a6b95659.sql:11`; funções `convidar-contador`, `gerar-sped-ecd` | — |
| **Gestão \| Notas Fiscais (1790)** — NF Entrada Matriz, Entrada Filial, Faturamento Matriz, Faturamento Filial, Faturamento empresa 2, empresa 3 (vazia) | Finance | P28 · P36 · DD-17 | **[PARCIAL]** NF de **entrada** por empresa construída (certificado por empresa, SEFAZ DF-e); NF de **saída** por empresa com o defeito do token Bling | FIN:`supabase/functions/sefaz-dfe-puxar/index.ts:29,110-114`; FIN:`supabase/migrations/20260722193652_033f461a-fac8-4db7-8a60-4371347bd7c5.sql:97` (nfe_recebidas); ver linha 1474 | NF de faturamento separada por empresa emissora |
| **Controle \| Patrimônio (1794)** — vazia | Finance | **RN-32** · DD-64 | **[A CONSTRUIR]** nenhuma tabela de bens/depreciação/manutenção | padrões `bens`, `imobilizado`, `patrimon` em `create table`: 0 (só "patrimônio líquido" contábil) | Módulo inteiro da RN-32 |
| **Fatura inteligente (31)** — Nova → Enviada → Paga / Não paga; 100 campos (cópia dos do Negócio) | Finance (cobrança) + Champions (campos do pedido) | P40 | **[PARCIAL]** cobrança Asaas cobre o ciclo da fatura; campos de pedido ficam no Champions (fora do meu escopo) | FIN: `asaas_payments`, `contas_receber` (FIN:`supabase/migrations/001_create_tables.sql:116`) | — |

##### 1d. Campos que carregam regra (grupos 4 e 10)

| Campo do Bitrix (SPA) | Herdeiro | Regra | Estado | Evidência | Observação |
|---|---|---|---|---|---|
| GRUPO / PRODUÇÃO = PE Liso · Fabricado Liso · Fabricado Personalizado (1998, 2074, 2212, 2216, 2226) | Supply | P18 · DD-61 | **[DEFEITO]** | SUP:`supabase/functions/receive-os-sync/mapping.ts:9-10`; SUP:`src/pages/solicitacoes/solicitacoesHelpers.ts:83` | o grupo que vem do Champions vira `material` e é exibido como PE Liso; o 4º grupo "gravação externa" (P18) nem existe no tipo da tela (SUP:`src/schemas/solicitacao.schema.ts:10`) |
| TÉCNICA / LOCAL / QDE CORES gravação (2212, 2216, 2226, 1444) | Supply | P20 · P32b | **[PARCIAL]** | SUP:`supabase/functions/receive-os-sync/mapping.ts:165,179` | só texto livre na descrição |
| QUANTIDADE PEDIDO × QUANTIDADE AJUSTADA (+) (1998, 2074) | Supply | DD-34 · DD-44 | **[PARCIAL]** | SUP:`src/pages/solicitacoes/solicitacoesHelpers.ts:82` (`Math.ceil(quantidade * 1.02)`) | +2% fixo, só na tela; +3% vidro/porcelana não existe |
| PAGAMENTO / PERCENTUAL (total · entrada 50% · restante 50% · fracionado), FORMA PAGAMENTO FORNECEDOR (100% antecipado · 50% O.S./50% despacho · 50% O.S./50% após triagem SP), VALOR ENTRADA / RESTANTE (1186, 2216, 1136, 1878) | Supply → Finance | **RN-21** · DD-29 · DD-48 | **[A CONSTRUIR]** | condição de pagamento é texto da cotação: SUP:`src/pages/gerar-ordem/GerarOrdem.tsx:373`; padrões `sinal`, `saldo.*triagem`: 0 | nenhuma trava "saldo só após triagem aprovada" |
| EMITIR PEDIDO / GRUPO / EMPRESA (3 empresas) (1186, 2212, 2216) | Supply | DD-17 | **[A CONSTRUIR]** | integração XBZ usa uma só conta: SUP:`supabase/migrations/20261204150000_xbz_api_via_pg_net.sql:4` | ordem de compra sem empresa compradora |
| MATERIAL / EVENTO (1186, 1998, 2074, 2212, 2216, 2226) | Supply | P14 · V5-26 (fila de Compras) | **[A CONSTRUIR]** | padrão `evento` em SUP só "evento de sourcing" | sem marca de evento na compra |
| PRIORIDADE / PAGAMENTO (alta·média·baixa) e PRAZO / PAGAMENTO (urgente·normal) (2216, 1136) | Supply / Finance | 05-COLABORADORES "urgente gera alerta" | **[PARCIAL]** | SUP:`supabase/migrations/20251220181110_…sql:97` (prioridade da solicitação); prioridade do pagamento NÃO VERIFICADA | — |
| TIPO CHAVE PIX + PIX VALIDADO (1136, 2216, 1878) | Finance (+ Singu) | DD-43 | **[DEFEITO]** | FIN:`supabase/functions/asaas-proxy/index.ts:732-734` (aceita `chave_pix` do pedido, sem cadastro/titular/espera) | confirma o que o manual já registra |
| MOTIVO PAG NÃO AUTORIZADO (risco duplicidade · inconsistência · já pago); PAGAMENTO PIX ERRO; PAGAMENTO BOLETO ERRO (1136) | Finance | DD-43 | **[PARCIAL]** | duplicidade construída e testada: FIN:`supabase/migrations/20260508200327_cb379296-ba4d-4201-9f04-d175b2535749.sql:2`, FIN:`src/components/dashboard/__tests__/DashboardExecutivo.duplicidades.test.tsx` | listas de erro de PIX/boleto não existem |
| CENTRO DE CUSTO · TIPO CONTA (custo/despesa) · ORIGEM CONTA (1136, 1878, 1432) | Finance | — | **[PARCIAL]** | FIN: `centros_custo`, `plano_contas`, colunas `categoria_id`, `plano_conta_id` em `contas_pagar` | listas do dono não semeadas |
| NATUREZA DA OPERAÇÃO · BLING/FATURAMENTO (3 empresas) · TIPO DE FRETE (CIF/FOB/próprio) · PESO/VOLUMES (1470, 1474) | Finance | P36 · DD-17 · DD-30 | **[PARCIAL]** | FIN:`supabase/migrations/20251214170739_…sql:427` (`natureza_operacao`) | sem simples remessa e sem conta Bling por empresa |
| #AUTOMAÇÃO / COTAÇÃO = ORIGINAL · DESMEMBRADA (2212) | Supply | P21 ("uma só solicitação por item") | **[A CONSTRUIR]** | padrão `desmembr`: 0 | — |
| STATUS pedido por fornecedor — #XBZ, #SPOT, Asia Import, Só Marcas, secundário (1186, 2212, 2216, 2226) | Supply | P22 · P24 | **[PARCIAL]** | XBZ: SUP:`supabase/migrations/20261202060000_xbz_pedidos_retirada.sql:19` + `xbz_pedido_status_history`; SPOT: SUP:`supabase/migrations/20260315173730_7339fd92-4c67-404b-8051-3157db7a50bc.sql:29` | Asia Import, Só Marcas e fornecedor secundário: nada |

---


### 3.4 H-D — Estoque, triagem, logística e expedição (Estoki, Loggi, Lalamove)


##### Grupo 6 — Triagem / Estoque (herdeiro: Estoki V2)

| # | Item do Bitrix (SPA/funil/etapas/campo) | Herdeiro | Passo / RN / DD | Estado | Evidência (Repo:arquivo:linha) | Etapas/campos do Bitrix sem equivalente |
|---|---|---|---|---|---|---|
| 1 | **SPA 2178 Recebimento \| Estoque** (7 funis, 45 etapas, 72 campos, CONGELADA) — visão geral | Estoki | P28–P30, P43; RN-33, RN-34 | [PARCIAL] | Estoki_V2:supabase/migrations/20251220131737_519dad07-0fa6-4fae-a817-4733b51ee14b.sql:2 (status do lote); Estoki_V2:src/lib/state-machines.ts:17-26 | Ver linhas 2 a 8. O recebimento no Estoki é por **lote** (`lotes`), sem tipo de recebimento, sem box, sem ligação à Ordem de Compra nem à coleta |
| 2 | 2178 funil **1516 Recebimento**: Remessa entrada → Separação pedidos → Pedidos desagrupados → Conferência pedido → Divergência → Enviado triagem → Pedido parcial → Armazenagem / Pendência | Estoki (`lotes`) | P28 | [PARCIAL] | Estoki_V2:src/lib/state-machines.ts:17-26 (aguardando → em_transito → recebido → em_conferencia → conferido / divergencia / quarentena / cancelado); Estoki_V2:src/routes/wmsRoutes.tsx:82,122 (telas recebimento e conferência); testes Estoki_V2:src/features/receiving/pages/__tests__/ConferenciaRecebimento.concorrencia.test.tsx, Estoki_V2:src/services/__tests__/batchService.test.ts | **Etapas sem equivalente:** Separação de pedidos, Pedidos desagrupados (card "desmembrado"), Pedido parcial, Enviado para triagem, Armazenagem. **Campos sem coluna:** TIPO/RECEBIMENTO (5 tipos), MOTIVO/DIVERGÊNCIA PEDIDO (modelo/cor), BOX ENTRADA 01–06, ORDEM/COMPRA (vínculo), REMESSA/TRANSPORTE (vínculo com a coleta), GRUPO/PRODUTO, MATERIAL/EVENTO, DATA LIMITE/DESPACHO, TIPO/EMBALAGEM, #AUTOMAÇÃO/NOMECARD. A tabela `recebimentos` (com tipo de embalagem e % de divergência) existe só na migration Estoki_V2:supabase/migrations/20251220114459_create_recebimentos_table.sql:22 e **não está no banco** (ausente do types.ts) |
| 3 | Quadro (Kanban) do recebimento/lotes | Estoki | P28–P37 | [DEFEITO] | Estoki_V2:src/components/kanban/constants.ts:38,47,56 | As colunas "Armazenado", "Em separação" e "Expedido/Entregue" filtram status (`armazenado`, `em_separacao`, `expedido`, `entregue`) que **não existem** no enum do lote (migration 20251220131737…:2) → ficam sempre vazias; lote em `quarentena` não aparece em coluna nenhuma |
| 4 | 2178 funil **1568 Triagem \| Itens**: Programada → Urgente → Diária → Em triagem → Repescagem → Relatório final → Desagrupar itens → Conserto interno → Peças aprovadas / reprovadas | Estoki (`eventos_triagem`, Formulário de Triagem) | P29; RN-34; DD-34 | [PARCIAL] | Estoki_V2:src/types/triagem.ts:6-9 (status/resultado aprovado, aprovado_parcial, reprovado); Estoki_V2:src/features/quality/hooks/useTriagens.ts:8 (tabela `eventos_triagem`); Estoki_V2:src/features/quality/components/FotosLoteObrigatorias.tsx:39; amostragem AQL Estoki_V2:src/features/quality/components/AmostragemAutomatica.tsx:43; testes Estoki_V2:src/features/quality/pages/__tests__/FormularioTriagem.etapas.test.tsx, Estoki_V2:src/services/__tests__/qualityService.test.ts, Estoki_V2:src/features/quality/components/__tests__/amostragemUtils.test.ts | **Sem equivalente:** fila Programada / Urgente / Diária (e prioridade "evento"), Repescagem (até 4), Relatório final, Desagrupar itens. `eventos_triagem` não guarda quantidade aprovada/reprovada nem **quantidade liberada para personalização** (DD-34) (types.ts L1407: só datas, fotos, resultado, observações). A tabela `triagens` com prioridade e quantidades existe só na migration Estoki_V2:supabase/migrations/20251220114813_create_triagens_table.sql:27 — órfã |
| 5 | Campos de regra da triagem (2178): MOTIVO/REPROVAÇÃO 01–04 (9 valores), QDE. ÍTENS/REPROVAÇÃO 01–04, STATUS DE RECUPERAÇÃO (defeito × conserto), TESTE FUNCIONAL, TRIAGEM (sem/urgente/diário/agendada), QDE. ÍTENS/COMPLETAR/GRAVAÇÃO | Estoki | P29; RN-34 | [PARCIAL] | Estoki_V2:src/types/triagem.ts:12-20 (8 tipos: risco, mancha, amassado, quebrado, faltando_pecas, cor_diferente, tamanho_incorreto, outro); Estoki_V2:src/features/quality/components/formulario/VisualDefectTagging.tsx:44-45; teste funcional só como tipo TS Estoki_V2:src/types/estoque.ts:144 | **Motivos que faltam:** rachadura, rasgado/perfurado, modelo diferente do pedido, zíper com defeito, embalagem com defeito. **Sem equivalente:** destino por grupo de reprovação (troca/devolução × conserto), até 4 grupos com quantidade e foto cada, teste funcional (liga/desliga, carga elétrica, zíper) gravado, "quantidade a completar para gravação", modo "sem triagem" |
| 6 | **OCF — ocorrência de fornecedor** (RN-34, D53) aberta na reprovação | Estoki → Supply → Finance | P29, P43; RN-34; D53; DD-43 | [A CONSTRUIR] | nada encontrado (padrões buscados: `ocf`, `ocorrencia_fornecedor`, `ocorrencias_fornecedor` em src, supabase/migrations, supabase/functions). Existe só a **quarentena** do lote: Estoki_V2:supabase/migrations/20260513191848_cf991444-9a15-4486-94cd-3d43a5f8c14d.sql:2 e Estoki_V2:src/pages/Automacoes.tsx:100-108; e a nota do fornecedor Estoki_V2:src/services/fornecedorScoreService.ts | OCF numerada, prazo 24 h/48 h com escalonamento, retenção do saldo, ligação com Supply/Finance |
| 7 | 2178 funil **1570 Conserto \| Interno** (Programado → Urgente → Diário → Em conserto → Consertadas / Sem conserto) + 1482 funil 642 + campo CONSERTO/INTERNO (costura, pintura, colagem, polimento, substituição de peças) | Estoki (setor de conserto) | P29, P43; D60 | [PARCIAL] | Estoki_V2:supabase/migrations/20260517130725_ce0a1234-45a0-40c5-90a4-d9b4318a68fc.sql:38-51 (`recuperacao_materiais`); Estoki_V2:src/features/quality/services/consertoService.ts:7 (em_recuperacao / recuperado / sucata); Estoki_V2:src/routes/wmsRoutes.tsx:351; teste Estoki_V2:src/features/quality/services/__tests__/consertoService.test.ts | Fila Programado / Urgente / Diário; **tipo de conserto como lista** (hoje texto livre `defeito_identificado`); responsável e agenda por conserto (até 2); cobrança do conserto ao fornecedor (D60) |
| 8 | 2178 funis **1566 Trocas \| Itens** e **1572 Devolução \| Itens** + campo TROCA OU DEVOLUÇÃO? | Estoki (`/trocas`) | P43; RN-34; RN-13 | [PARCIAL] | Estoki_V2:supabase/migrations/20251220131534_db6fc727-11ce-4564-950a-f265c5c097e0.sql:5,8 (status aberto → em_analise → aprovado/recusado → em_transito → recebido → finalizado; 8 motivos); crédito Estoki_V2:src/components/trocas-page/DetalheRegistroDialog.tsx:29-65; testes Estoki_V2:src/components/trocas/__tests__/statusTrocas.test.ts, Estoki_V2:src/components/trocas-page/__tests__/NovoRegistroDialog.falha.test.tsx, Estoki_V2:src/hooks/__tests__/useTrocasDevolucoes.sucesso-falso.test.tsx | **XBZ × geral** (fornecedor é texto livre); "Enviar e-mail solicitando troca/devolução"; "Preparar material"; "Emitir nota de devolução" (devolução geral); origem cliente × fornecedor; trava "só antes da gravação e na embalagem original"; volta da troca como **novo recebimento ligado** (RN-34) |
| 9 | **SPA 1404 Compras \| Estoque/Triagem** (VAZIA; funis Trocas XBZ, Devoluções XBZ, Trocas Geral, Devoluções Geral, todos com etapas-modelo) | Estoki | P43 | [PARCIAL] | mesma evidência da linha 8 | Nunca teve etapas próprias; só o desenho "XBZ separado do geral", que o Estoki não tem |
| 10 | **SPA 1494 Trocas \| Devoluções** (VAZIA, legado): funil 470 Trocas XBZ (Solicitação → Validar → E-mail → Aprovada → Preparar → Enviar → Recebido XBZ → **Crédito liberado**), 774 Devoluções XBZ, 710/776 Geral (… → **Emitir nota de devolução**) | Estoki | P43; RN-34 | [PARCIAL] | mesma evidência da linha 8 | E-mail ao fornecedor, preparo/envio do material, nota de devolução — ver linha 8 |
| 11 | Funis-modelo **Pendências / Histórico / Visão 360º** de todas as SPAs do escopo (2178: 1708/1706; 2186: 1714/1564; 1478: 1192; 1482: 1194; 1686: 1196; 1218: 1672/1652; 1222: 1674/1658; 1226: 1048; 1230: 1676/1656; 1234: 1696/1694; 1690: 878; 1502: 1702/1474; 1506: 1704/1046; 1510: 1712/1710/1202; 1452: 1208/1746) | cada herdeiro | — | [PARCIAL] | histórico de movimento Estoki_V2:src/services/movimentacaoService.ts (`rastreamento_historico`); Loggi_Flow_V2:src/hooks/logistics/useBoxManagement.tsx:156 (`kanban_history`) | São etapas-modelo do Bitrix (Iniciar/Preparar/Aprovação), não processo. Nos herdeiros viram histórico/auditoria; falta uma **fila de pendências por setor** com motivo padrão (lista de pendências do servidor, P43) |
| 12 | **SPA 2186 Armazenagem \| Estoque** funil **1530 Entrada**: Solicitação → Local → Disponível → Reservado → Ocupado → Em movimentação → Armazenado / Pendência | Estoki (`posicoes_estoque`, armazenamento, putaway) | P30; RN-33 | [PARCIAL] | Estoki_V2:supabase/migrations/20251216155903_52c599ec-7e02-4b42-9164-1542337d24f0.sql:28-32 (livre/ocupado/reservado/bloqueado), :38 (tabela); Estoki_V2:src/routes/wmsRoutes.tsx:96,257; testes Estoki_V2:src/lib/__tests__/filaArmazenagem.test.ts, Estoki_V2:src/features/inventory/__tests__/enderecamento.test.ts, Estoki_V2:src/features/inventory/hooks/__tests__/useEstoque.test.tsx | "Em movimentação" não existe; "Reservado" é só status da posição — **reserva por pedido** não existe (tabela `stock_reservations` só em migration, ausente do types.ts). Campos TAMANHO/PESO/FRAGILIDADE do volume sem coluna |
| 13 | 2186 funis **1552/1554/1556 Porta Pallet PP01–PP03** (PP01 Seção 01–10) + campos PORTA PALLET (PP-01..03), ANDAR (1º baixo..4º alto), SEÇÃO (S-01..10) | Estoki | P30 | [CONSTRUÍDO] | Estoki_V2:supabase/migrations/20251216155903_52c599ec-7e02-4b42-9164-1542337d24f0.sql:22-24,42-45 (tipo porta_palete/box; colunas porta_palete, secao, nivel, box); Estoki_V2:src/features/inventory/components/PortaPaleteForm.tsx; teste Estoki_V2:src/features/inventory/__tests__/enderecamento.test.ts:20 ("lê o código de porta-palete") | No Bitrix, PP02 e PP03 nunca foram configurados e PP01 tem "Seção 10" duplicada. Ver divergência D-6 (formato de endereço) |
| 14 | 2186 funis **1562 Armazenagem \| Saída** e **1662 Solicitação \| Material** (Programada / Urgente / Diária → Material em trânsito → Entregue no destino → Concluída / Cancelada) + campos SETOR/ENTREGA, STUDIO/GRAVAÇÃO, PRAZO/ENTREGA, SOLICITAÇÃO/MOVIMENTAÇÃO | Estoki (tarefas) | P31, P33; RN-35 | [PARCIAL] | tarefas com tipo transferência/separação e prioridade (types.ts, enums `tipo_tarefa` e `prioridade_tarefa`); Estoki_V2:src/routes/wmsRoutes.tsx:282 | **Pedido de material por setor/estúdio** (Manuseio, Silk têxtil, Laser, Tampografia, Expedição; ST01–ST05) — nada encontrado (padrões: `requisi`, `studio`, `estúdio`); entrega no destino com foto e aceite de quem recebe |
| 15 | **SPA 2194 Inventário \| Estoque** funil 1534: Planejado → 1ª → 2ª → 3ª contagem → Divergência → Ajustado → Concluído | Estoki (inventário cíclico) | P30 | [PARCIAL] | Estoki_V2:supabase/migrations/20251216155903_52c599ec-7e02-4b42-9164-1542337d24f0.sql:6-18,111; types.ts L1956 (`quantidade_recontada`, `ajuste_realizado`); Estoki_V2:src/routes/wmsRoutes.tsx:183,195; testes Estoki_V2:src/hooks/__tests__/useInventarioCiclico.transicoes.test.ts, Estoki_V2:src/hooks/useInventarioCiclico/__tests__/registrarContagem.test.ts | **3ª contagem** (o Estoki tem contagem + 1 recontagem); "Ajustado" é só uma marca, não etapa |
| 16 | **SPA 1478 Estoque \| Entrada** (legado "Excluir", CONGELADA): funil 734 Classificação (Revenda liso / Revenda personalizado / Estoque liso / Suprimento) + funis 462/464/456/460 (… → Entrada estoque sistema → Etiquetas código de barras → Armazenamento) | Estoki | P28, P30 | [PARCIAL] | etiquetas: Estoki_V2:src/routes/featureRoutes.tsx:341; recebimento por lote (linha 2) | **Classificação da mercadoria** (revenda liso/personalizado, estoque liso, suprimento) — nada encontrado (padrões: `grupo_produto`, `revenda`, `suprimento`, `pronta entrega`); "Desmembrar pedidos"; campo CARD DESMEMBRADO? |
| 17 | **SPA 1482 Triagem** (legado, ABANDONADA) funil 458: Fila → Material → Aprovadas → Reprovadas → Conserto → Recuperadas → Trocar → Devolver | Estoki | P29 | [PARCIAL] | coberta pelas linhas 4, 7 e 8 | "Peças recuperadas" volta ao estoque (existe: `recuperado` em consertoService.ts:7); "Trocar/Devolver material" sem ligação automática com /trocas |
| 18 | 1482 funil **652 Liberação \| Gravação** (Total / Parcial / Aprovação) | Estoki → Fast | P29 → P31; DD-34 | [A CONSTRUIR] | nada encontrado (padrões: `libera.*grava`, `personaliz`, `qtd_liberada`); `saida_para_gravacao` é só um rótulo de rastreio Estoki_V2:src/components/rastreabilidade/constants.ts:38 | Liberação total/parcial para a gravação com a quantidade liberada (evento `triagem.ok`) |
| 19 | **SPA 1486 Estoque \| Saída** (VAZIA, só "Novo Pipeline") | Estoki (movimentos de estoque) | P31, P37 | [CONSTRUÍDO, SEM TESTE] | Estoki_V2:src/pages/inventory/StockMovementsPage.tsx; RPC `transferir_estoque` (types.ts) | Nada desenhado no Bitrix. Nenhum teste da tela de movimentos encontrado |
| 20 | **SPA 1686 REQ \| Materiais \| Estoque/Triagem** (ABANDONADA): funis Revenda liso / Revenda personalizado / Suprimentos (Urgente / Diária / Programadas → A caminho → Entregue) + campo LOCAL/SILK/TÊXTIL (ST01–ST05) | Estoki | P31, P33 | [PARCIAL] | ver linha 14 | Requisição por estúdio e por tipo de mercadoria |
| 21 | **SPA 2046 Ficha \| Técnica \| Triagem** (1 item, sem campos) | Estoki | P29 | [PARCIAL] | checklist fixo de triagem: Estoki_V2:src/types/triagem.ts:63-72; migration Estoki_V2:supabase/migrations/20251220114813_create_triagens_table.sql:42-50 (órfã) | Ficha por produto (o que conferir, qual teste funcional) — nada encontrado (padrão: `ficha.?t[eé]cnica`) |
| 22 | Campo **BOX ENTRADA – ESTOQUE/TRIAGEM** (BOX 01–06) em 2178, 1478 e 1502 | Estoki | P28, P29 | [PARCIAL] | Estoki_V2:src/features/inventory/components/BoxForm.tsx:86 (cria 24 boxes genéricos `BOX-01..24`) | Não separa box de **entrada** (6) de box de **saída** (16) |
| 23 | RN-33 — volume com etiqueta QR `VOL-` e bip em cada passagem | Estoki (+ Fast, Loggi pela API) | P28–P37; RN-33 | [PARCIAL] | Estoki_V2:src/components/rastreabilidade/constants.ts:35-45 (eventos por setor); `setores_checkpoint` Estoki_V2:src/features/quality/services/consertoService.ts:68 | Não há etiqueta por volume nem recusa de volume que pulou setor; o único "VOL-" do código é dado fixo de tela (Estoki_V2:src/features/inventory/components/AlertaPerdaLogistica.tsx:11). Sem teste |
| 24 | RN-35 — custódia (entrega + aceite + foto) e ocorrência interna (OCI) | Estoki | RN-35; D54/D55 | [PARCIAL] | Estoki_V2:supabase/migrations/20260317202521_922d6054-37f3-476c-b141-40fe9b09645c.sql:7 (`custodia_transferencias`), :60 (`ocorrencias_perda`); Estoki_V2:src/components/governanca/CustodiaTab.tsx, OcorrenciasTab.tsx | Alerta de aceite em 15 min / 1 h, contagem cega diária. Nenhum teste de governança/custódia |
| 25 | **D51 — tempo padrão de permanência por setor** (recebimento 4 h, triagem 8 h, expedição 24 h, estoque sem pedido 30 dias) | Estoki | D51; RN-35 | [A CONSTRUIR] | nada encontrado (padrões: `permanencia`, `tempo_parado`, `volume parado`). O painel "alerta de perda" da tela Estoque é **dado fixo** (Estoki_V2:src/features/inventory/components/AlertaPerdaLogistica.tsx:8-25, usado em EstoquePage.tsx) | Alerta de volume parado por setor |

##### Grupo 9 — Logística / Expedição (herdeiros: Loggi Flow V2, Lalamove V2, Estoki V2)

| # | Item do Bitrix (SPA/funil/etapas/campo) | Herdeiro | Passo / RN / DD | Estado | Evidência (Repo:arquivo:linha) | Etapas/campos do Bitrix sem equivalente |
|---|---|---|---|---|---|---|
| 26 | **SPA 1452 Planejamentos \| Log** funil 424: Solicitações → Levantamento transportadoras → Lista/transmissão → Cotação automática → Semiautomática → Ranking + barato → Ranking + rápido → Pré-selecionada | Loggi (Cotação Multicanal, Rotas) | P26, P35; D2, D14 | [PARCIAL] | Loggi_Flow_V2:supabase/migrations/20260317213459_b43e2938-7e00-4530-a940-3aba5c9e7b05.sql:7 (canal api / whatsapp / email = automática / transmissão); Loggi_Flow_V2:src/pages/RotasTransportadoras.tsx (levantamento); testes Loggi_Flow_V2:src/pages/cotacao-multicanal/CotacaoResultsTable.test.tsx, Loggi_Flow_V2:tests/contracts/cotacao-multicanal-persistencia.spec.ts, Loggi_Flow_V2:src/pages/RotasTransportadoras.test.tsx | Solicitação de planejamento **ligada ao pedido**; **Ranking + rápido** (só ordena por preço: Loggi_Flow_V2:src/pages/cotacao-multicanal/CotacaoResultsTable.tsx:73-76); Pré-selecionada e VALOR/FRETE/PRÉ-NEGOCIADO (nada: `pre.?negociad`, `pre.?selecion`); caixas padrão (PP…GG) |
| 27 | Campo **DATA LIMITE / DESPACHO / ENVIO** (em 1452, 2178, 2186, 1506, 1690) | Loggi (define) + Estoki | 4.7; P26, P34 | [A CONSTRUIR] | nada encontrado nos dois (padrões: `data_limite`, `limite_despacho`, `prazo_despacho`, `despachar_ate`) | A data contra a qual Compras, Artes, Estoque e Logística trabalham |
| 28 | **SPA 1218 Cotações \| Log** funil 188 (890 itens — a SPA mais usada do escopo): Material liberado → Levantamento → Transmissão → Automática → Semiautomática → Ranking → Transporte selecionado | Loggi | P35; DD-13 | [PARCIAL] | Loggi_Flow_V2:supabase/migrations/20260317213459_b43e2938-7e00-4530-a940-3aba5c9e7b05.sql:8 (pendente / respondido / expirado / selecionado); Loggi_Flow_V2:src/pages/CotacaoMultiCanal.tsx:584-598; teste Loggi_Flow_V2:supabase/functions/smart-carrier-selection/index_test.ts | "Material liberado" como gatilho; vínculo com pedido/OC/item; campos TIPO/COLETA, #TIPOLOG (fornecedor × cliente), TIPO DE NOTA (simples remessa × faturamento), cotação por **filial** (NOMECARD "Transportadoras/Filial", SEQUENCIAFILIAL); aprovação da Gestão (DD-13) |
| 29 | **SPA 1222 Coletas \| Log** funil 190: Agendamento → Solicitação → Coleta agendada → Aguardando → Realizada → Solicitação pagamento → Material recebido | Loggi (`coletas`) | P27 | [PARCIAL] | Loggi_Flow_V2:supabase/migrations/20251215123841_69fdc13e-5215-49b0-abfb-1c49d264c2a0.sql:3 (aguardando_liberacao → solicitada → em_transito → chegou_expedicao → conferencia_ok / divergencia → finalizada); testes Loggi_Flow_V2:src/components/coletas/PickupDialog.test.tsx, PickupReceiptUpload.test.tsx, PickupConferenceResponsavel.test.tsx | Agendamento / Coleta agendada / Aguardando (só existe a data prevista); Solicitação de pagamento. Ver divergência D-3 (conferência na coleta) |
| 30 | 1222 funil **1654 Coleta \| Motorista Terceirizado** (Localizar → Contratado → Validar → Aguardando → Realizada → Recebido → Pagamento) + campo TIPO/COLETA "MOTORISTA TERCEIRIZADO" | Loggi | P26, P27 | [A CONSTRUIR] | Loggi_Flow_V2:supabase/migrations/20251215123841_69fdc13e-5215-49b0-abfb-1c49d264c2a0.sql:2 (tipo de coleta só `lalamove` / `transportadora`); "Frota Terceirizada" é só rótulo (Loggi_Flow_V2:src/components/coletas/PickupDetailsDialog.tsx:305) | Todo o funil |
| 31 | 1222 funil **202 Programar \| Coletas**: Transporte selecionado → Solicitar emissão NF → NF emitida → Material liberado → Análise prazos → Coleta transportadora / Lalamove / terceirizados | Loggi (`entregas`, Despachos) | P36, P37 | [PARCIAL] | Loggi_Flow_V2:supabase/migrations/20251215123841_69fdc13e-5215-49b0-abfb-1c49d264c2a0.sql:4 (aguardando_producao → pronto_despacho → cotacao_frete → nf_emitida → despachado → …); teste Loggi_Flow_V2:src/pages/Despachos.test.tsx | "Solicitar emissão de NF" (pedido ao Finance), "Material liberado para coleta", "Análise de prazos", escolha do modal como etapa |
| 32 | **SPA 1226 Pagamentos \| Log** (ABANDONADA): Solicitação → Realizado → Comprovante enviado → Validado pelo beneficiário + campos obrigatórios TIPO PAGAMENTO/LOG, TIPO CHAVE PIX, PRAZO urgente/normal | Loggi → Finance | P41; DD-43 | [PARCIAL] | só conciliação de fatura: Loggi_Flow_V2:supabase/migrations/20251224023625_cb7c0f38-8bb9-4611-8c3b-c3b13cabed0a.sql:4 (faturas_entregas / custos_previstos_realizados / pagamentos_notas); teste Loggi_Flow_V2:src/lib/conciliacaoImport.test.ts | **Pedido de pagamento** de frete/corrida/bônus — nada (padrões: `pagamento`, `payment` em pages/components/migrations do Loggi); os 4 tipos de pagamento; PIX com tipo e validação |
| 33 | **SPA 1230 Acompanhamentos \| Log** funil 194: Recebido/Coletado → Trânsito → Normal → Risco de atraso → Atrasado → Entregue → Finalizada | Loggi | P38 | [PARCIAL] | `entregas` em_transito / saiu_entrega / entregue (migration 20251215123841…:4); previsão de atraso por IA Loggi_Flow_V2:src/hooks/logistics/useDelayPrediction.tsx:130; coleta atrasada Loggi_Flow_V2:src/hooks/analytics/useDashboardMetrics.tsx:34 | Faixas **Normal / Risco / Atrasado** que andam pela data prevista (hoje: previsão por IA e alerta, não etapa) |
| 34 | 1230 funis **880 Acompanhamento Automático (API)** × **882 Manual** (no Bitrix: só o nome, etapas-modelo) | Loggi | P38; D14 | [CONSTRUÍDO] | Loggi_Flow_V2:src/hooks/logistics/useUnifiedTracking.tsx:20 (origem `lalamove` / `rodonaves` / `interno` / `manual`); testes Loggi_Flow_V2:supabase/functions/rodonaves-webhook/index_test.ts, carrier-webhook-receiver/index_test.ts, melhor-envio-api/index_test.ts | API só para Rodonaves, Melhor Envio e Lalamove; Jamef, Braspress, Total Express e FedEx ainda a integrar (D14) |
| 35 | **SPA 1234 Entregas \| Log** funis 212 Seleção (Chegou filial destino → Reanálise de prazos → Transportadora / Terceirizado / Lalamove) e 214 Entrega transportadora (Em rota → Risco → Atrasada → Entregue) | Loggi | P39 | [PARCIAL] | `entregas` (migration 20251215123841…:4); comprovante Loggi_Flow_V2:src/components/shipping/DeliveryReceiptUploadOcrFlag.test.tsx | "Chegou na filial de destino", "Reanálise de prazos", escolha do último trecho, Risco/Atrasada como etapa |
| 36 | 1234 funil **216 Entrega \| Motorista Terceirizado** (… Criar autorização de retira → Enviar → Validar recebimento → Coleta → Entregue → Pagamento) | Loggi | P39 | [A CONSTRUIR] | nada encontrado (padrões: `autoriza[cç][aã]o.*retir`, `retirada`) | Todo o funil, inclusive a carta de autorização de retirada |
| 37 | **Validação \| Motorista Terceirizado**: SPA 1810 funil 1368 e 1234 funil 218 (Documentos → Videochamada identidade → Restrições jurídicas → Restrições financeiras → Aprovado → Placa → Reprovado) | Lalamove V2 (só motoristas da Lalamove); Loggi nada | 4.7 "Validação antes da 1ª contratação" | [PARCIAL] | Lalamove_V2:supabase/migrations/20251224143803_3b1f0374-1b95-4fba-a31b-f44a9fd14494.sql:26 (APPROVED / PENDING_APPROVAL / BLOCKED / WHITELIST / BLACKLIST); Lalamove_V2:supabase/functions/evaluate-driver/risk.ts:39-46; fila de aprovação `driver_approval_queue`; testes Lalamove_V2:supabase/functions/evaluate-driver/risk.test.ts, Lalamove_V2:src/hooks/__tests__/useApprovalActions.test.tsx | Avalia só o **histórico de corridas**. Sem documentos, videochamada, consulta jurídica/financeira, placa. Motorista terceirizado fora da Lalamove: nada |
| 38 | **SPA 1810 Validação \| Transporte** funil 836 Validação Transportadora (Receita → Escavador → Financeira → Street View → Google → Reclame Aqui → Visita motoboy → Validada / Risco de fraude) | Loggi (cadastro hoje) / Singu (dono do cadastro pela DD-03) | 4.7; DD-03 | [DEFEITO] | Loggi_Flow_V2:supabase/migrations/20251215123841_69fdc13e-5215-49b0-abfb-1c49d264c2a0.sql:20-21 (`homologada BOOLEAN DEFAULT TRUE`, `data_homologacao DEFAULT now()`) | Toda transportadora **nasce homologada**, sem checklist — contradiz "nenhuma transportadora é contratada sem validação" (04 §4.7) e o desenho 836. Nenhuma referência ao Singu no Loggi (padrão `singu` em src e supabase: nada) |
| 39 | **Reentrega RN-14** e ocorrências de transporte | Loggi | P38, P39; RN-14 | [PARCIAL] | Loggi_Flow_V2:src/lib/constants.ts:44-53 (atraso, avaria, extravio, endereço incorreto, ausente, recusa, documentação, outros); etiqueta "reentrega" Loggi_Flow_V2:src/lib/tagsEntrega.ts:14 (teste tagsEntrega.test.ts); logística reversa Loggi_Flow_V2:supabase/migrations/20260512191343_9d4eff37-8f6a-4916-8ed2-2a474def2be8.sql:6-9 | **Quem paga** a reentrega (cliente / Promo / transportadora) e o custo; tipo "retida na SEFAZ" |
| 40 | **SPA 1690 Lalamove** funil **730 Automático** (18 etapas: Solicitações → Agrupar → Pedido → Cotação → Fazer pedido → Encontrando motorista → Taxa urgência → A caminho da coleta → Trocar motorista → Cancelar → Pendências fora de rota/parado/risco → Coletado → A caminho da entrega → Entregue → Pagamento → Declinados) | Lalamove V2 | P26, P27; D2 / DD-12 | [CONSTRUÍDO] | Lalamove_V2:supabase/migrations/20251224143803_3b1f0374-1b95-4fba-a31b-f44a9fd14494.sql:6 e 20261122120000_baseline_order_status_values.sql:16-18 (PENDING, QUOTED, ASSIGNING_DRIVER, MATCHED, ON_GOING, PICKED_UP, DELIVERING, COMPLETED, CANCELLED, REJECTED, EXPIRED); troca de motorista Lalamove_V2:src/lib/lalamoveReasons.ts:11-17; taxa de prioridade Lalamove_V2:supabase/functions/lalamove-api/index.ts:1116-1161; alertas ROUTE_DEVIATION / DRIVER_STOPPED / LATE_DELIVERY (types.ts L5068); testes Lalamove_V2:supabase/functions/lalamove-webhook/orderStatusUpdate.test.ts, lalamove-api/priority-fee.test.ts, lalamove-api/cancel-204.test.ts, src/lib/__tests__/lalamoveReasons.test.ts | "Agrupar pedidos" da Promo (há multiparadas, não agrupamento); "Solicitações de pagamento" (bônus). **Ligação Loggi → Lalamove V2: nada** (nenhuma referência a Loggi no Lalamove V2) |
| 41 | Regras da corrida: cancelar só até 5 min; corrida até R$ 150 sem aprovação (DD-13); cotação vencida volta à preparação | Lalamove V2 | P26; DD-13 | [A CONSTRUIR] | nada encontrado (padrões: janela de cancelamento, `max_cost`, `cost_limit`, `limite.*valor`); a coluna `quotation_expires_at` existe (types.ts L1890) mas nenhum fluxo a usa nas telas/funções lidas | As três regras |
| 42 | 1690 funil **876 Agendamentos** (Solicitação → Validação dados → Cotação → Solicitar agendamento → Agendada sistema → Motorista aceitou → Trocar/Cancelar) | Lalamove V2 | P26 | [CONSTRUÍDO, SEM TESTE] | Lalamove_V2:src/components/orders/NewOrderDialog.tsx:955; Lalamove_V2:src/components/orders/OrderDetailModal.tsx:859 (`scheduled_at`) | "Validação de dados" como etapa. Nenhum teste do agendamento (só um teste de relatório usa a coluna) |
| 43 | 1690 funil **1406 Manual** (Solicitação manual → Coleta pedida no aplicativo → Motorista aceitou → Coleta → Entregue) | Lalamove V2 | P26, P27 | [PARCIAL] | importa as corridas feitas no aplicativo: Lalamove_V2:supabase/functions/lalamove-uapi/index.ts; teste Lalamove_V2:src/components/lalamove/__tests__/UapiOrderHistoryPanel.test.tsx | Registro da corrida manual com as etapas acima |
| 44 | Campos de regra da 1690 (96 campos): TIPO/VEÍCULO (9), PESO APROXIMADO (11 faixas), TAXA/PRIORIDADE (R$ 5–100), TAXA ESPERA, TAXA CARGA c/ ajudante, BÔNUS/MOTORISTA, CORRIDA DE RETORNO, MOTORISTAS FAVORITADOS PRIMEIRO, PEDIDO DECLINADO/MOTIVO, TROCA/MOTORISTA/MOTIVO, #ERRO/PEDIDO | Lalamove V2 | P26, P27 | [PARCIAL] | veículo: enum MOTORCYCLE / CAR / VAN / TRUCK (types.ts, `vehicle_type`); declinado = CANCELLED / REJECTED / EXPIRED (bate com o Bitrix); motivos de troca: Lalamove_V2:src/lib/lalamoveReasons.ts:11-17; serviços especiais: Lalamove_V2:src/components/orders/NewOrderDialog.tsx:255 | Bônus ao motorista, corrida de retorno, favoritos — nada encontrado (padrões: `bonus`, `bônus`, `corrida.?de.?retorno`, `favorit`); veículo com 4 tipos × 9 do Bitrix; taxa de espera/carga: NÃO VERIFICADO (depende da lista de serviços especiais) |
| 45 | Campos **MOTORISTA / QUANTIDADE CORRIDAS** (50–100 / 101–200 / 200+) e **MOTORISTA + 100** | Lalamove V2 | 4.7 | [DEFEITO] | Lalamove_V2:supabase/migrations/20251224181603_0ace1e1d-c3a8-4569-b3ec-02bdee6d54c9.sql:108-109 (regra "menos de 50 entregas"); Lalamove_V2:supabase/functions/evaluate-driver/risk.ts:99-102 (faixas < 10 e < 30) | Três números diferentes para a mesma regra: Bitrix 100, manual 70, código 50 (ver D-5) |
| 46 | **SPA 1502 Expedição \| Entradas** funil 474: Material em trânsito → Trânsito diário → Remessa recebida/conferência → Conferida/liberada → Enviado estoque/triagem → Entregue estoque/triagem | Estoki (`lotes`) | P28; RN-33 | [PARCIAL] | Estoki_V2:src/lib/state-machines.ts:18-22; teste Estoki_V2:src/features/receiving/pages/__tests__/ConferenciaRecebimento.concorrencia.test.tsx | "Trânsito diário"; passagem **Expedição → Estoque/Triagem** com aceite; coleta do Loggi abrindo o recebimento esperado (nenhuma referência a Loggi no Estoki); campos do motorista Lalamove, CONFIRMAÇÃO DE RECEBIMENTO, TIPO/EMBALAGEM (6) |
| 47 | **SPA 1506 Expedição \| Saídas** funil 476: Material liberado → Contagem → Agrupar itens → Reagrupado → Seleção presente comprador → Relatório final → Impressão NF/etiquetas → Conferência final → Armazenado box → Coletado | Estoki (pedidos, picking, romaneio) | P34, P37; D5 | [PARCIAL] | Estoki_V2:supabase/migrations/20260512180116_3205b2c7-9a11-48f3-b9b2-e5ed6a3ae7b9.sql:5 (pendente → em_separacao → embalagem → aguardando_transporte → enviado); romaneio Estoki_V2:supabase/migrations/20251216162229_9c79ef99-3503-4fdf-ad96-34eba3110e3a.sql:19 (rascunho / confirmado / em_transito / entregue / parcial / cancelado); testes Estoki_V2:src/features/picking/services/pickingService.test.ts, Estoki_V2:src/features/shipping/services/shippingService.test.ts | Contagem, Agrupar/Reagrupar itens do pedido, Presente do comprador, Relatório final, Impressão NF/etiquetas, Conferência final, Box, Coletado; campos AGRUPAR × ENVIO ÚNICO e TIPO DE ENVIO total × parcial |
| 48 | 1506 funil **1752 Despachar \| Material \| Filial** | Estoki / Loggi | P34, P37 | [A CONSTRUIR] | nada encontrado (padrão `filial` em shipping/romaneio do Estoki e em pages/migrations do Loggi; no Estoki "filial" é só a empresa/unidade do usuário) | Todo o funil |
| 49 | 1506 funil **1476 Coletas \| Expedição** (Futura / Diária / Atrasada → Coletado) | Loggi | P37 | [PARCIAL] | Loggi_Flow_V2:src/pages/CalendarioLogistico.tsx:24,166; Loggi_Flow_V2:src/hooks/analytics/useDashboardMetrics.tsx:109,175; teste Loggi_Flow_V2:tests/contracts/calendar-teto-coletas.spec.ts | Separação futura / diária / atrasada das **saídas** |
| 50 | **SPA 1510 Box \| Expedição \| Saídas** funis 478 (Box 01–08 → Coletado transportadora/Lalamove) e 1044 (Box 09–16); campos BOX/SAÍDA (01–15), FOTO/SAÍDA, DOC/ASSINADO, DOC/MOTORISTA | **Loggi** (o manual §8.2 diz Estoki) | P34, P37; D5 | [DEFEITO] | Loggi_Flow_V2:src/hooks/logistics/useBoxManagement.tsx:37 (`TOTAL_BOXES = 16`), :147; Loggi_Flow_V2:supabase/migrations/20251215123841_69fdc13e-5215-49b0-abfb-1c49d264c2a0.sql:105 (`entregas.box_alocado`); teste Loggi_Flow_V2:src/hooks/logistics/useBoxManagement.test.ts. No Estoki: boxes genéricos Estoki_V2:src/features/inventory/components/BoxForm.tsx:86 | Funciona, mas no sistema errado (D5: Estoki confere/embala/romaneio) e com **dois cadastros de box**. Faltam foto de saída, documento assinado e documento do motorista. Funil 960 Box Manuseio fica com a Fast (fora deste escopo) |
| 51 | (sem SPA própria) Rastreio de transportadora **dentro do Estoki** | Loggi (D5) | P38; D5 | [DEFEITO] | Estoki_V2:src/pages/IntegracaoTransportadoras.tsx:114 (chama `carrier-track`); funções `carrier-quote`, `carrier-track`, `calculate-shipping` em Estoki_V2:supabase/functions/ | Duplica o Loggi (D5: "Loggi contrata e rastreia") |

---


### 3.5 H-E — RH/DP, TI e limpeza (DP V3, Task Gifts)


| Item do Bitrix (SPA/funil/etapas/campo) | Herdeiro | Passo P-nn / RN / DD | Estado | Evidência (Repo:arquivo:linha) | Etapas/campos do Bitrix sem equivalente |
|---|---|---|---|---|---|
| **1556 Contratação** (5 funis/46 etapas, 0 itens) | DP V3 `/admissoes` (kanban interno) + `/contratacao` (portal público do candidato, por token) | fora do ciclo do pedido; D25, RN-31, DP-12 | **[PARCIAL]** | etapas: `DP:M-adm:15-24` (enum `etapa_admissao`: solicitacao, documentos, validacao, pendente, exame, contrato, assinatura, esocial) + `DP:supabase/migrations/20261012140000_admissao_etapa_concluida_cancelada.sql:12-13`; checklist: `DP:M-adm:40-47`; portal: `DP:src/pages/ContratacaoPage.tsx:44-49` (Dados → Documentos → Contrato → Assinatura); testes: `DP:src/hooks/__tests__/useAdmissaoWorkflow.test.ts`, `DP:src/components/__tests__/AdmissoesKanban.test.tsx` | As 5 fases viraram **um** kanban de 10 etapas; Fase 4 e Fase 5 (TI, ponto, uniformes, EPIs, kit, estação) não existem como etapa — ver linhas abaixo |
| 1556 · funil 536 Fase 1 | DP V3 admissões | DP-12 | **[PARCIAL]** | `DP:M-adm:15-24` (solicitacao/documentos/validacao/pendente) | "Cadastro Prévio Bitrix24" (= criar a admissão; ok), **"Criação Pasta Drive"** (nada encontrado; padrões: `drive`, `pasta`) |
| 1556 · funil 568 Fase 2 | DP V3 admissões + SST (ASO) | DP-12 | **[PARCIAL]** | etapa `exame` `DP:M-adm:20`; ASO marca checklist `DP:M-onb:59-60`; tipo de exame admissional `DP:supabase/migrations/20260717193052_200bcc63-2c75-402b-8511-8095e2ed32f9.sql:7` | **Agendamento exame, Solicitação pagamento exame, Notificação candidato exame, Recebimento exame**; **Envio docs contabilidade → Validar recebimento e-mail → Validar docs contabilidade** (nada encontrado; padrões: `contabilidade` nas admissões) |
| 1556 · funil 570 Fase 3 | DP V3 portal de contratação (assinatura digital) | DP-12 | **[PARCIAL]** | `DP:src/pages/ContratacaoPage.tsx:163` (`admissao_assinar_contrato`) | **"Notificar candidato data de início"**; "Digitalizar/arquivar assinados" (coberto pelo documento digital) |
| 1556 · funil 572 Fase 4 (pedidos a TI, ponto, estoque) | DP V3 (tarefas de onboarding) → `acesso.provisionar` (§5.5/DP-08) | D36, DP-08, RN-32 | **[PARCIAL]** | só 3 tarefas fixas criadas na admissão: "Configuração de E-mail", "Acessos ao Sistema", "Entrega de Kit" `DP:M-onb:76-84` | **Solicitação TI usuário/acessos** (sem evento; nada encontrado: `acesso.provisionar`, `provisionar`), **Cadastro ponto eletrônico**, **Solicitação estoque uniformes / EPIs / kit onboarding** |
| 1556 · funil 574 Fase 5 (entregas e início) | DP V3 kit de onboarding + EPIs | DP-12 | **[PARCIAL]** | `DP:src/services/onboardingJornadaService.ts:197` (`onboarding_kits`); teste `DP:src/components/__tests__/KitOnboardingDialog.test.tsx` | **Organizar estação de trabalho**, **Entregar uniformes** (nada: `uniforme`), Entregar EPIs não é passo da admissão (fica no módulo EPI) |
| 1556 · robôs "Copy SPA" (fase concluída abre a seguinte) | DP V3 `workflows_execucoes` | DP-12 | **[PARCIAL]** | `DP:src/hooks/useAdmissaoWorkflow.ts:134-166` (`avancarEtapa`, manual) | Encadeamento automático por fase |
| 1556 · campo TIPO DE CONTRATO (8 valores) | DP V3 `tipo_contrato` | — | **[PARCIAL]** | `DP:src/pages/colaboradorFormSchema.ts:41` (clt, pj, estagiario, temporario, intermitente, aprendiz) | **AUTÔNOMO**, **TRAINEE** |
| **1560 Desligamento** (4 funis/21 etapas) | DP V3 `/desligamentos` | DP-13, DP-07 | **[CONSTRUÍDO]** | tipos `DP:M-adm:3-10` (pedido_demissao, sem_justa_causa, acordo, justa_causa, fim_contrato, falecimento); etapas `DP:src/constants/workflow-status.ts:100-110` (… devolucao_equipamentos, revogacao_acessos …); checklist `DP:src/components/desligamentos/DesligamentoChecklist.tsx:44-45`; teste `DP:src/services/__tests__/desligamentoService.test.ts` | Nenhuma etapa sem equivalente (Colaborador = pedido_demissao; Empresa = sem_justa_causa/justa_causa; Acordo = acordo) |
| 1560 · saída para os outros apps (`funcionario.desligado`, `acesso.revogar`) | DP V3 → todos os apps | DP-07, DP-08, D36, §5.5 | **[A CONSTRUIR]** | nada encontrado (padrões: `funcionario\.desligado`, `acesso\.(provisionar\|revogar)`, `employee\.terminated`, `outbox`); revogação é só um checkbox manual `DP:src/components/desligamentos/DesligamentoChecklist.tsx:44` | — |
| **1258 Férias** (2 funis/13 etapas, 1 item) | DP V3 `/ferias`, `/ferias/programacao` | DP-03, DP-07(+) | **[CONSTRUÍDO]** | status `DP:src/constants/workflow-status.ts:15-25`; períodos aquisitivos/vencidos `DP:src/components/ferias/FeriasForm.tsx:95-97`; testes `DP:src/hooks/__tests__/useFeriasAprovacao.test.ts`, `DP:src/components/__tests__/FeriasForm.test.tsx` | ver linhas abaixo |
| 1258 · funil 246 Solicitação (Análise RH → Coordenador → **Diretor**) | DP V3 aprovação de férias | manual cap. 04 ("RH → coordenador → diretor") | **[DEFEITO]** | `DP:src/hooks/useFeriasAprovacao.ts:18-45` (`aprovarGestor` → `aprovarRH`: 2 níveis, gestor primeiro) | **Análise Diretor** não existe; ordem invertida (Bitrix: RH primeiro) |
| 1258 · funil 564 Gestão (Vencidas, A vencer, Em férias) | DP V3 férias | — | **[CONSTRUÍDO]** | `DP:src/constants/workflow-status.ts:22,25` (em_gozo, vencida); `DP:src/components/ferias/FeriasInsights.tsx:15` | — |
| 1258 · campo ABONO PECUNIÁRIO (venda de férias, nº dias) + DIAS DISPONÍVEIS/UTILIZADOS + VENCIMENTO | DP V3 | — | **[CONSTRUÍDO]** | `DP:src/components/ferias/FeriasForm.tsx:71`; `DP:supabase/functions/calcular-ferias/index.ts:159` | — |
| 1258 · ausência com substituto (`funcionario.ausencia`) | DP V3 → Champions/Hello/Zapp | DP-07(+), §5.5 | **[A CONSTRUIR]** | nada encontrado (padrão: `funcionario\.ausencia`) | — |
| **1530 Controle \| Jornada** (4 funis/23 etapas) | DP V3 `/ponto`, `/faltas`, `/admin/ponto/divergencias` | DP-14 | **[PARCIAL]** | rotas `DP:src/App.tsx:269-270,418`; tipos de falta `DP:src/constants/workflow-status.ts:117-135` | ver linhas abaixo; o funil 632 "Sincronizar Bitrix" tem a função `DP:supabase/functions/sincronizar-bitrix/index.ts`, que o plano manda **remover** (DP-04, D9) |
| 1530 · funil 674 Gestão Atestados (Notificação → Digitalização → Validação manual → Validados → Ajuste ponto manual → Inconsistência) | DP V3 faltas | DP-14 | **[PARCIAL]** | atestado é só um **tipo de falta** com link do documento `DP:src/pages/FaltasPage.tsx:31,362`; teste `DP:src/services/__tests__/faltasService.test.ts` | **Digitalização (leitura do atestado)**, **Validação manual**, **Ajuste do ponto a partir do atestado**, **Inconsistência** — nada encontrado (padrão: `atestado` em OCR/ponto) |
| 1530 · funil 676 Faltas | DP V3 faltas | DP-14 | **[CONSTRUÍDO]** | `DP:src/constants/workflow-status.ts:117`; teste `DP:src/services/__tests__/faltasService.test.ts` | — |
| 1530 · funil 498 Extrair info ponto | DP V3 REP/AFD | DP-14 | **[CONSTRUÍDO]** | funções `DP:supabase/functions/ingest-ponto-rep/`, `DP:supabase/functions/parse-afdt/`; testes `DP:e2e/authenticated/ponto-afdt-espelho.spec.ts`, `DP:src/components/__tests__/ImportarAFDTDialog.test.tsx` | — |
| **1534 EPIs** (3 funis/15 etapas) | DP V3 `/epis`, `/admin/sst/epis` | RN-32, DP-15 | **[PARCIAL]** | rota `DP:src/App.tsx:319,450`; ficha assinada com hash `DP:M-epi:2-14` | ver linhas abaixo |
| 1534 · funil 636 Gestão EPIs (entrega/devolução) | DP V3 | DP-15 | **[CONSTRUÍDO]** | `DP:M-epi:7` (entrega, devolucao, substituicao, recusa); testes `DP:src/services/__tests__/episService.test.ts`, `DP:src/components/__tests__/EpiEntregasTable.test.tsx` | — |
| 1534 · funil 1378 **Ficha Técnica Cargos × EPIs** | DP V3 | DP-15 ("confirmar ficha por cargo") | **[A CONSTRUIR]** | nada encontrado (padrões: `cargo_epis`, `epis_cargo`, `epi.*cargo_id`, `cargos_epis`); só uma lista livre de "EPIs obrigatórios" no PDF da OS NR-01 `DP:supabase/functions/gerar-ltcat-os/index.ts:23,120` | Cadastro cargo → EPIs obrigatórios |
| 1534 · funil 500 Solicitações EPIs | DP V3 | DP-15 | **[A CONSTRUIR]** | nada encontrado (padrão: `solicita.*epi`) | Pedido de EPI pelo colaborador/gestor |
| **1538 Vale \| Transporte** (7 campos) | DP V3 benefícios (cálculo) → Finance (pagamento) | DP-16 | **[PARCIAL]** | tabela `DP:supabase/migrations/20260306005901_26c3c73c-a102-4dd0-9a79-68ab94792f06.sql:22`; tela `DP:src/pages/ValesPage.tsx:41-45`; desconto 6% na folha `DP:supabase/functions/calcular-folha/index.ts:497-500`; teste `DP:src/pages/__tests__/ValesPage.test.tsx`. O hook `DP:src/hooks/useValeTransporte.ts` não é usado por nenhuma tela | Campos **FORMA PAGAMENTO = PIX**, **FAVORECIDO / CHAVE PIX**, **CENTRO DE CUSTO "GASTOS - PESSOAL"**, **MATRIZ × FILIAL**: o VT da Promo é pago em PIX, e o DP não gera o título no Finance (nada encontrado: `pagamento\.solicitado`, `finance`) |
| **1566 Compras (DP)** (1 funil/10 etapas, 3 itens) | Supply (solicitação interna SU-41) + Estoki (retirada) | RN-32, DP-18 | **[A CONSTRUIR]** | nada encontrado no DP nem no Supply (padrões: `solicitacao_interna`, `compra_interna`, `uso_interno`) | Todas: Solicitação → Validação → Realizada → Transporte → Recebida estoque → **Aguardando retirada** → **Coletado** / Reprovada |
| **1604 Gestão \| Empréstimos** (Solicitação → Autorização Coordenador → RH → Gestor → Autorizado/Negado) | DP V3 `/descontos` (consignado) + Finance (pagamento) | RN-31, D26, DP-17 | **[PARCIAL]** | `DP:M-desc:2-14` (`emprestimos_consignados`, nasce `ativo`); margem 35% `DP:supabase/functions/emprestimo-consignado/index.ts:17,141-145`; teste `DP:src/services/__tests__/consignadoService.test.ts` | ver linhas abaixo |
| 1604 · 3 autorizações em sequência | DP V3 | DP-17 ("confirmar as 3 aprovações") | **[A CONSTRUIR]** | status só `ativo/quitado/suspenso/cancelado` `DP:src/services/consignadoService.ts:23` | **Solicitação**, **Autorização Coordenador**, **Autorização RH**, **Autorização Gestor**, **Negado** |
| 1604 · pagamento do empréstimo pela empresa | Finance | D26, RN-31 | **[A CONSTRUIR]** | nada encontrado no Finance (padrões: `emprestim`, `vale`, `adiantament` em migrations/pages/functions) | — |
| **1798 Folha \| Pagamento** (3 funis, 27 campos) | DP V3 `/folha` | DP-19, P44 | **[CONSTRUÍDO]** | status `DP:src/constants/workflow-status.ts:73`; cálculo `DP:supabase/functions/calcular-folha/index.ts`; testes `DP:src/services/__tests__/folhaService.test.ts`, `DP:src/hooks/__tests__/useCalculoFolha.test.ts` | ver linhas abaixo |
| 1798 · campo **HORA EXTRA 55% (+)** | DP V3 cálculo da folha | — | **[DEFEITO]** | HE fixa em 50%: `DP:supabase/functions/calcular-folha/index.ts:458` (`valorHora * 1.5`), também `DP:supabase/functions/calcular-ferias/index.ts:138`; nenhum percentual configurável (nada: `percentual_he`, `hora_extra` em sindicatos) | Percentual de 55% |
| 1798 · funil 1422 Gestão Vales + campo SITUAÇÃO VALE (Em aberto · Pago-quitado · **Pausado**) | DP V3 adiantamentos | RN-15, D26 | **[PARCIAL]** | status `DP:supabase/migrations/20261203100000_adiantamento_status_cancelado.sql:15` (pendente, aprovado, rejeitado, pago, cancelado); testes `DP:src/components/__tests__/AdiantamentosTable.test.tsx` | **PAUSADO**; comprovante bancário do vale; vínculo "vale descontado na folha X" |
| 1798 · limite do vale (RN-15: 30% do salário, 1 por mês) | DP V3 `adiantamento-salarial` | RN-15 | **[DEFEITO]** | padrão **40%**: `DP:supabase/functions/adiantamento-salarial/index.ts:94` (`let pctMax = 40`, ajustável por parâmetro `ADIANTAMENTO_PCT_MAX`, linha 99); 1 por competência ok (linhas 114-126) | — |
| 1798 · ligação Folha → Contas a Pagar Diário (1136) | DP V3 → Finance | DP-19, §5.3 | **[A CONSTRUIR]** | nada encontrado (padrões: `pagamento\.solicitado`, `promo.?finance`, `bwwbeyolnnzppeuhgkcd`); o Finance tem só `folha_pagamento` de histórico manual `FI:src/hooks/useHistoricoFinanceiro.ts:63-96` | — |
| 1798 · campos COMISSÃO (+), D.S.R. sobre comissões, REMUNERAÇÃO VARIÁVEL, PREMIAÇÃO ESFORÇO EXTRAORDINÁRIO, EMPRÉSTIMO eCONSIGNADO × EMPRÉSTIMO PESSOAL EMPRESA | DP V3 eventos variáveis ← Champions (`comissao.apurada`) | P44, RN-02 | **[PARCIAL]** | eventos lançados entram no cálculo `DP:supabase/functions/calcular-folha/index.ts:484`; DSR por domingos/feriados `:220-236`; comissão do Champions: nada (padrão `comissao\.apurada`) | Separação **empréstimo pessoal da empresa × eConsignado** (só texto `instituicao_financeira` `DP:M-desc:12`); **DSR sobre comissões e sobre HE** como verbas próprias não encontrado |
| **2068 Solicit \| Pag \| DP** (não configurado) | Finance (pedido de pagamento origem DP) | DP-26, DP-02(+) | **[A CONSTRUIR]** | nada encontrado (padrão: `pagamento\.solicitado`) | — (ver Divergência D-4) |
| **1332 Banco \| Talentos** (1 item) | DP V3 | DD-09, RN-31, DP-03 | **[A CONSTRUIR]** | DP: só em dados de demonstração `DP:src/mocks/recrutamentoMock.ts:1014`; existe no People Hub `PH:supabase/migrations/20260726161329_f67680c7-93a5-4339-9760-51afc6073b5d.sql:44` (`talent_pools`), não portado | — |
| **1550 Recrutamento** (6 funis/61 etapas, 55 campos) | DP V3 `/recrutamento` (DD-09 em aberto: DP ou Match) | DD-09, DP-11 | **[PARCIAL]** | etapas `DP:src/components/recrutamento/pipelineEtapas.ts:14` (triagem, entrevista, teste, proposta, contratado); tabelas `DP:M-rec:33-75`; testes `DP:src/services/__tests__/recrutamentoService.test.ts`, `DP:e2e/authenticated/recrutamento-pipeline.spec.ts` | ver linhas abaixo; `vaga_etapas` (etapas por vaga) existe `DP:M-rec:68` mas nenhuma tela usa |
| 1550 · funil 528 Recrutamento | DP V3 | DP-11 | **[PARCIAL]** | `DP:src/components/recrutamento/pipelineEtapas.ts:26-36` | **Solicitação vaga, Planejamento vaga, Divulgação vaga, Inscritos, Pré-selecionados, Finalistas, Candidatos eliminados** |
| 1550 · funil 544 Fase 1 (Restrições financeiras, Infosimples, Escavador, Maltego, OSINT, Instagram, LinkedIn, Facebook, X, Último empregador) | DP V3 (+ n8n "RH-Escavador") | DP-11, DP-10 (LGPD) | **[A CONSTRUIR]** | nada encontrado (padrões: `escavador`, `infosimples`, `osint`, `maltego`, `antecedente`) | Todas as 10 checagens |
| 1550 · funil 578 Fase 2 (Vídeo entrevista virtual) | DP V3 | DP-11 | **[A CONSTRUIR]** | só "Entrevista" genérica `DP:src/components/recrutamento/pipelineEtapas.ts:28` | Vídeo-entrevista |
| 1550 · funil 534 Testes (11 testes: raciocínio lógico, fit cultural, técnico, tecnologia teórico/prático, inteligência emocional, métodos ágeis, argumentação telefone, comunicação escrita/oral) | DP V3 | DP-11 | **[PARCIAL]** | só "Teste Técnico" `DP:src/components/recrutamento/pipelineEtapas.ts:34` | Os outros 10 testes |
| 1550 · funil 532 Fase 4 (Entrevistas finais → Oferta → Oferta aceita → Fechamento vaga → **Solicitação contratação**) | DP V3 recrutamento → admissão | DD-09, cap. 05 ("Contratado → admissão no DP") | **[A CONSTRUIR]** | nada liga candidato contratado à admissão (padrões: `admiss` no serviço/telas de recrutamento; `candidato_id` em admissões) | Oferta aceita, Fechamento vaga, **passagem para a Contratação** |
| 1550 · campos com regra | DP V3 | — | **[PARCIAL]** | existem origem, pretensão, LinkedIn `DP:src/components/recrutamento/CandidatoFormDialog.tsx:40-44`; senioridade e tipo de contrato `DP:src/components/recrutamento/NovaVagaDialog.tsx:44-45` | **FIT CULTURAL (baixo/médio/alto)**, **ESCOLARIDADE**, **PORTAIS ATS (Pandapé/LinkedIn/Catho)**, **REMUNERAÇÃO VARIÁVEL - TASK GIFTS R$**, **PROCESSOS JUDICIAIS 01–03** (tribunal, classe, assunto, valor, autor, réu) |
| **1570 Gestão \| Desenvolvimento** (7 funis, não configurados) | DP V3 `/avaliacao` (ciclos, PDI) | DP-20 | **[PARCIAL]** | tipos de ciclo `DP:src/constants/workflow-status.ts:55-64` (desempenho, pdi, experiencia…); `pdis` `DP:M-aval:49` | ver linhas abaixo |
| 1570 · 546 Avaliação desempenho / 548 PDI pessoal / 550 PDI liderança | DP V3 | DP-20 | **[CONSTRUÍDO]** | `DP:M-aval:3,49`; teste `DP:src/services/__tests__/avaliacaoService.test.ts` | PDI de liderança como trilha própria (não encontrado separado) |
| 1570 · 618/620/622/624 **Avaliação de experiência 15/30/60/90 dias** | DP V3 | DP-20 ("régua 15/30/60/90 como gatilho após admitido"), cap. 05 | **[PARCIAL]** | só o contrato de experiência 45+45 / 30+60 / 90 `DP:src/components/colaborador-detalhes/ExperienciaTab.tsx:29-30,115-117` e o aviso do fim `DP:src/hooks/useProximosEventos.ts:69-74`; teste `DP:src/components/__tests__/ExperienciaTab.test.tsx` | **As 4 avaliações (15, 30, 60, 90 dias)** e o gatilho automático após a admissão — nada encontrado (padrões: `experiencia.*(15\|30\|60\|90)`, `avaliacao_experiencia`) |
| **1612 Onboarding** (11 funis = 11 trilhas) | DP V3 `/onboarding` + `/treinamentos` (trilhas) | DP-21, DP-10 | **[PARCIAL]** | tarefas fixas `DP:M-onb:76-84`; jornada `DP:src/services/onboardingJornadaService.ts:152-173`; trilhas de treinamento existem (teste `DP:src/components/treinamentos/__tests__/TrilhaSequencia.test.tsx`); testes `DP:src/services/__tests__/onboardingJornadaService.test.ts` | As **11 trilhas** (Quem Somos/O que fazemos/Princípios e valores, Departamentos, Fluxograma, Tour, PC e Rede, Bitrix24, Telefonia, Whaticket, Gmail, Tarefas e rotinas da vaga, Tarefas e rotinas do departamento) não estão cadastradas nem ligadas à admissão |
| **1616 Treinamento** (não configurado) | DP V3 `/treinamentos` | DP-22 | **[CONSTRUÍDO]** | `DP:src/App.tsx:307`; teste `DP:src/components/treinamentos/__tests__/treinamentosDerivacoes.test.ts` | — |
| **1802 Endomarketing** (não configurado; plano: não migrar) | DP V3 `/comunicacao-interna` | DP-23 | **[CONSTRUÍDO]** | `DP:src/App.tsx:504`; teste `DP:src/services/__tests__/comunicacaoService.test.ts` | — |
| **2038 Portal \| Colaborador** (não configurado) | DP V3 `/portal` (= My Place dentro do DP) | DP-24, DP-06 | **[CONSTRUÍDO]** | `DP:src/App.tsx:526`; teste `DP:src/components/__tests__/PortalOverviewTab.test.tsx` | — |
| **2060 Gestão \| Disciplinar** (não configurado) | DP V3 `/medidas-disciplinares` + ciência por link | DP-25 | **[CONSTRUÍDO]** | tipos `DP:src/components/medidas-disciplinares/MedidasGravityScale.tsx:13-16` (adv. verbal, adv. escrita, suspensão, justa causa); `DP:src/App.tsx:212,515`; teste `DP:src/services/__tests__/medidasDisciplinaresService.test.ts` | — |
| **1350 Task Score \| Pontuação** (não configurado) | Task Gifts (tarefas por cargo com pontos e penalidades) | DP-28 (plano: não migrar, produtividade pelo Ledger) | **[CONSTRUÍDO, SEM TESTE]** | `TG:M-tg:18-28,50` (`position_task_templates`, `task_scores`, penalidade por atraso/retrabalho); tela `TG:src/pages/AdminPanel.tsx:206`; nenhum teste de `positionsService`/`task_scores` encontrado | — |
| **1412 Remuneração \| Variável** (não configurado) | DP V3 `/premiacoes` (regras/pagamentos) ← Champions (comissão) ← Task Gifts (pontos) | DP-29, P44 | **[PARCIAL]** | `DP:src/services/premiacoesService.ts:52-82`; teste `DP:src/services/__tests__/premiacoesService.test.ts`; Task Gifts: nada (padrões `remunera`, `variable_comp`, `payout`) | Ligação **pontos do Task Gifts → valor em R$ na folha** (o Recrutamento já prevê "REMUNERAÇÃO VARIÁVEL - TASK GIFTS R$") |
| **1886 Gestão \| Resultados** (Objetivos, Plano de cargos e salários, Avaliação, Testes) | DP V3 OKRs + `/cargos-salarios` + avaliação | DP-27 | **[CONSTRUÍDO]** | `metas_okrs` `DP:M-aval:16`; `DP:src/App.tsx:290-291,303`; testes `DP:src/components/__tests__/MetasOKRsDerivacoes.test.tsx`, `DP:scripts/tests/migrations-p1-pcs-contract.sh` | Funil "Testes" (sem conteúdo definido) |
| **1262 Criação \| Acessos** (Gmail, Bitrix24, Whaticket, PC, Ponto digital) | DP V3 `acesso.provisionar` → cada app; Google Workspace (D36) | §5.5, D36, DP-08, RN-29/30 | **[A CONSTRUIR]** | nada encontrado (padrões: `acesso\.provisionar`, `provisionar`, `cargo.*papel`, `papel_por_app`). `DP:src/pages/UsuariosPage.tsx:84` só desativa usuário do próprio DP, à mão | Todos os 5 tipos de acesso |
| **1266 Gestão \| Acessos** (2 itens; campo "TESTE") | DP V3 tabela cargo → papel por app | DP-08, Q71 | **[A CONSTRUIR]** | nada encontrado (mesmos padrões). `controle_acesso` do DP é registro de **entrada física** (catraca/geolocalização), não acesso a sistemas: `DP:supabase/migrations/20260315212539_5eef123e-5aa4-4387-9c22-3e75d716d1a8.sql:168-181` | — |
| **1270 Auditoria \| Acessos** (Computador, Celular corporativo, Aplicações de comunicação) | DP V3 (relatório mensal "quem tem acesso a quê") + Finance Patrimônio (computador/celular — RN-32) | DP-08, RN-32 | **[A CONSTRUIR]** | DP: nada (padrões acima); Finance: nada de patrimônio (padrões: `patrim`, `bens`, `ativos_fixos`) | Todas |
| **1276 Manutenção \| Infra \| Tecnologia** (Rotina Backup) | TI interno — sem sistema (doc 24: "fora do escopo"); manual cap. 04 sugere checklist num funil do Task Gifts | — | **[A CONSTRUIR]** | nada no Task Gifts (padrões: `day_of_week`, `rotina`, `backup` em migrations). O `/backup` do DP (`DP:src/App.tsx:358`) é backup do **próprio app**, não da empresa | Rotina de backup |
| **1280 Pagamentos \| TI** | Finance (assinaturas/licenças — RN-32) | RN-32 | **[A CONSTRUIR]** | nada encontrado no Finance (padrões: `assinaturas_software`, `licenc`) | — |
| **1362 Compras \| TI** | Supply SU-41 (doc 13: "apagar") | RN-32 | **[A CONSTRUIR]** | nada encontrado no Supply (padrões de 1566) | — |
| **2280 Automações \| Execuções** | Promo Ledger (doc 23) | RN-36, BX-17 | **[A CONSTRUIR]** | fora dos repos deste lote — NÃO VERIFICADO no Ledger | — |
| **1388 Compras (limpeza/copa)** | Supply SU-41 | RN-32, DP-30 | **[A CONSTRUIR]** | nada encontrado no Supply (padrões de 1566) | — |
| **1514 Limpeza** (um funil por dia da semana, 1 item) | nenhum (manual §8.2: fora do escopo) / doc 14 DP-31: checklist recorrente no DP | — | **[A CONSTRUIR]** | nada no DP (a função `limpeza` do DP é limpeza de dados) nem no Task Gifts (tarefas por cargo só têm `daily/weekly/monthly`, sem dia da semana: `TG:M-tg:23`) | Segunda…Sexta |

**Contagem (63 linhas):** [CONSTRUÍDO] 14 · [CONSTRUÍDO, SEM TESTE] 1 · [PARCIAL] 23 · [A CONSTRUIR] 22 · [DEFEITO] 3.
Só as 30 SPAs: [CONSTRUÍDO] 8 · [SEM TESTE] 1 · [PARCIAL] 9 · [A CONSTRUIR] 12 · [DEFEITO] 0.

##### Observação — People Hub V2 × DP V3 (RN-31, só observação)
Comparando nomes de tabelas (`create table` em `supabase/migrations`) e buscas em `src/pages`, `src/services` e migrations do DP, **não achei no DP V3** estes módulos que o People Hub tem:
- **Banco de talentos** (`talent_pools`, `talent_pool_members`) — `PH:supabase/migrations/20260726161329_f67680c7-93a5-4339-9760-51afc6073b5d.sql:44`
- **Remuneração variável** (`variable_compensation`) — `PH:supabase/migrations/20260517124732_d1b96c20-cb5f-4d97-9fdc-1d20ec437fc8.sql:70`
- **Plano de carreira** (`career_paths`, `career_steps`) — `PH:supabase/migrations/20260517125848_cbefea4d-1028-4d5d-9f9b-5342ac467e47.sql:4`
- **Sucessão** (`succession_plans`) — mesmo arquivo do banco de talentos, linha 5
- **Calibração de avaliação** (`calibration_sessions`) — `PH:supabase/migrations/20260726161017_06ff8579-b4b2-408d-8a5a-f7f9fa154481.sql:5`
- **Reuniões 1:1** (`one_on_ones`) — `PH:supabase/migrations/20260418013707_a5182360-ccc0-4405-9d10-1b7bcaf07dfa.sql:184` (no DP há 1 arquivo citando "one on one/1:1"; não conferido)
Padrões buscados no DP: `talent_pool|banco_talentos`, `sucess|succession`, `calibra`, `plano.?de.?carreira|career`, `remunera.*vari|variable_comp` (0 arquivos fora de testes/mocks). Comparação feita por nome; a paridade fina (tela × regra) fica para a matriz DP-09. My Place V2 não conferido (sem clone local).


## 4. Regras de negócio escondidas no desenho que o manual não tem

Texto pronto para colar, com "Onde entra". Numeração local de cada área.


### 4.1 H-A — Comercial, cadastros e orçamento (Champions, Gifts, Singu, Lux, Zapp, Hello)


**R-01 — Prazo para o orçamento sair da fila, pela prioridade (não é follow-up).**
> "Todo pedido de orçamento entra com prioridade Alta, Média ou Baixa. O vendedor tem **4 h (Alta), 24 h (Média) ou 48 h (Baixa)** para tirar o orçamento da fila e começar/entregar; sem prioridade, vale Média. Se o prazo estoura com o orçamento ainda em 'Solicitações' ou 'Fazendo', o sistema avisa." (BizProc 4852, `validacao/bx/quote-templates.json`.)
Onde entra: Parte 3, P07 (fila de orçamentos) e Parte 8, §8.1/§8.3 item 6 — separar desta régua a cadência de follow-up 4/24/48 h do plano-D3, que é outra coisa (depois do envio).

**R-02 — Triagem do lead antes de distribuir.**
> "Todo lead novo cai em 'Não designado'. Antes de ir a um vendedor, alguém classifica: se é **fornecedor**, vai para catalogação de fornecedor no Singu (não é venda); se é **cliente**, vai para catalogação de cliente; se não tem perfil, sai como **'Cliente potencial sem qualidade'** (descartado, com registro)."
Onde entra: P03–P05 e RN-06 (fila única do gestor).

**R-03 — Antes de insistir no follow-up, o vendedor estuda o comprador.**
> "Sequência do follow-up de orçamento: 1) rastrear as redes sociais do comprador; 2) achar pontos de conexão e empatia; 3) traçar o perfil comportamental; 4) levantar objeções; 5) levantar as dores do cargo; 6) levantar as dores do ramo de atividade; só então seguir a cadência 1 → 2 → 3." Registrar também **temperatura** (quente/morno/frio, escolhida pelo vendedor), **risco de perda** (preço mais baixo de concorrente; falta de conexão com o comprador), se o comprador está **conectado**, se é **primeira negociação** e a **data prevista de fechamento**.
Onde entra: P12 (o manual cita a SPA 1954 de passagem; faltam os campos e a lista de riscos).

**R-04 — Prazo de entrega conta da aprovação do pedido E do layout.**
> "O prazo de entrega oferecido (14, 21, 28, 35 ou 45 dias) começa a contar quando o cliente aprova o pedido **e** o layout — não da data do orçamento."
Onde entra: P07 (proposta) e P19 (data-limite de despacho).

**R-05 — Motivos de correção de layout padronizados.**
> "Quando o vendedor devolve o layout, escolhe o motivo: logo desproporcional, logo fora do local, cor errada ou técnica de gravação errada."
Onde entra: P09 (o manual diz "devolve com motivo" sem a lista).

**R-06 — Origem do cliente com lista fechada (14 origens).**
> "Todo orçamento registra a origem: prospecção do SDR, do closer ou de agente de IA; marketing por WhatsApp, e-mail ou SMS; publicidade no Google, em guias/portais, LinkedIn ou Instagram; indicação de outro cliente; feiras e eventos; orgânico do Google; orgânico do site."
Onde entra: P03–P05 e painéis da Parte 9.

**R-07 — Prospectar pelos clientes e ex-funcionários dos concorrentes.**
> "A inteligência comercial seleciona o Instagram e o LinkedIn de concorrentes para achar empresas-cliente deles e cadastrá-las; e raspa no LinkedIn os colaboradores atuais e ex-colaboradores de concorrentes e fornecedores." (funis 828/862 da SPA 1316 e SPA 1816.)
Onde entra: P01 (Lux). Atenção LGPD (base legal para tratar dados de pessoas).

**R-08 — Stakeholder-alvo por departamento e cargo.**
> "Na empresa-alvo, buscar decisores de **Compras, Marketing e RH**, nos cargos **Diretor, Gerente, Coordenador, Supervisor e Head**. Departamento não encontrado fica registrado."
Onde entra: P01 e RN-27 (ferramenta do Lux dentro do Singu).

**R-09 — Cotação de produto fora do catálogo feita pelo vendedor.**
> "Produto que não está no catálogo: o vendedor levanta fornecedores do ramo, manda a mesma mensagem-modelo por lista de transmissão (WhatsApp ou e-mail), recebe as respostas, monta o ranking **mais barato** e **mais rápido** e escolhe o fornecedor; a cotação fica no histórico do produto e da gravação." (SPA 2018; há funis prontos para bonés, camisetas, eletrônicos e importados.)
Onde entra: P07 (e DD-60, cotação manual).

**R-10 — Pedido repetido reaproveita a arte.**
> "Pedido que repete um anterior fica ligado a ele (REPETIÇÃO / PEDIDO) e marca 'arte igual ao pedido anterior': a arte não volta para criação."
Onde entra: P08 (pula a fila do Design) e P14.

**R-11 — Checagem do cadastro é campo a campo.**
> "Na validação do pedido, o vendedor marca um por um: CNPJ validado, razão social validada, inscrição estadual validada, endereço de entrega validado, e se o endereço de entrega é o mesmo do faturamento."
Onde entra: P15.

---


### 4.2 H-B — Artes, gravação e manuseio (Design, Fast, Gifts)


Texto pronto para colar. Conferido por busca nos capítulos 03, 04, 08, 10 e anexos de ficha técnica.

**R1 — Motivos padronizados de correção de layout.** "Toda correção de layout registra um destes motivos: logo desproporcional; logo fora do local; logo com cor errada; produto com cor errada; produto com modelo errado; técnica de gravação errada. O motivo é obrigatório para mandar a arte de volta e alimenta o indicador de retrabalho da criação." — *Onde entra:* cap. 03, P08–P09 (coluna "Regra"), e cap. 04, Artes.

**R2 — Prioridade e marcos do SLA da arte.** "Cada pedido de arte tem prioridade **alta, média ou baixa** e quatro marcos de horário: pedido do vendedor, entrega ao designer, envio para aprovação do coordenador e envio ao vendedor. O SLA de 8 h úteis (RN-16) é medido do primeiro ao último marco, e cada trecho é mostrado separado para saber onde a arte parou." — *Onde entra:* P08 e RN-16 (cap. 10).

**R3 — A marca "arte igual a pedido anterior" vai até o estúdio.** "Quando o vendedor marca 'arte igual ao pedido anterior', a O.S. liga o pedido de origem e a marca segue para a gravação: o estúdio reaproveita arquivo de máquina, tela ou clichê e a configuração já aprovada." — *Onde entra:* P20 (complementa a regra de pedido repetido) e P31.

**R4 — Alertas padrão na O.S.** "A O.S. tem uma lista de alertas de marcar: usar tinta específica que não solte; tinta branca com boa cobertura; conferir na peça piloto se as fontes pequenas ficaram legíveis. Alerta marcado aparece para o técnico e para quem aprova a primeira peça." — *Onde entra:* P20 e P32 (DD-39).

**R5 — Arquivo de máquina do laser.** "A O.S. de laser leva o arquivo da máquina (EZCAD, .EZD), além do JPG; e a cor da gravação a laser é 'claro' ou 'escuro'." — *Onde entra:* P20 e anexo FICHAS-POR-TECNICA (laser).

**R6 — As técnicas de apoio também têm peça piloto e registro de perdas.** "O funil curto (Fila → Agendado → Produção → Finalizado) é só o planejamento. No posto, telas/clichês, corte, sublimação de caneca, decalque/forno e aplicação seguem: Fila → Diária → Em gravação → Aprovação da peça piloto → Gravação finalizada → **Registro de perdas** → Material liberado para coleta → Material coletado → Pendências." — *Onde entra:* cap. 08 §8.1 (corrige a descrição do funil curto) e P31–P32.

**R7 — Quem agenda e quem executa.** "Só o planejamento da técnica tem a etapa 'Criar agendamento': o coordenador agenda e escolhe a máquina; a fila de cada máquina já começa em 'Material agendado'. O operador vê só a fila do seu posto." — *Onde entra:* P31.

**R8 — Postos cadastrados por técnica (carga inicial do cadastro de máquinas).** Fiber Laser FB-01 a FB-04 (4) · Laser CO2 LC-01 e LC-02 (2) · Laser UV LUV-01 (1) · Silk têxtil ST-01 a ST-09 (9) · Silk vinílico/UV plano SVP-01 a SVP-05 (5) · Silk vinílico/UV rotativo SVR-01 a SVR-05 (5) · Tampografia TP-01 a TP-04 (4) · Hot stamping HS-01 (1) · Prensa térmica PRT-01 a PRT-11 (11) · Silk decalque SD-01 (1) · Corte mídia CM-01 a CM-03 (3) · Sublimação caneca SC-01 e SC-02 (2) · Forno de decalque FN-01 a FN-04 (4) · Aplicação AP-01 a AP-03 (3). — *Onde entra:* P31 e cap. 04 (Gravação). Conferir no chão de fábrica antes de cadastrar.

**R9 — Manuseio por time, com contagem antes da coleta.** "O manuseio é planejado por **time** (Manu 01 a Manu 10): Fila → Agendado → Urgente → Diário → Em manuseio no planejamento; em cada time: Fila → Diário → Em manuseio → Aprovação da peça piloto → Finalizado → Registro de perdas → Liberado para coleta → **Contagem** → Coletado." — *Onde entra:* P33 (hoje diz "pessoa e bancada").

**R10 — A gravação pede o material ao estoque.** "A gravação abre uma requisição de material ao Estoque/Triagem com prioridade **urgente, diária ou programada** e acompanha 'material a caminho' → 'material entregue'. A entrega no estúdio registra data e foto." — *Onde entra:* P31 (antes da regra do bip/aceite, RN-33/35).

**R11 — Parâmetros da ficha de silk e UV (valores do desenho).** "Tinta: vinílica brilhante, vinílica fosca, vinílica metálica, epóxi, UV, hidrocolor, plastisol, plasicolor, colorpaper; marca da tinta (com foto). Tela 20×30 ou 30×40, 55 ou 75 fios. Rodo de madeira ou alumínio, 15 ou 20 cm, dureza 60 (laranja), 70 (amarelo) ou 80 shore (azul), acabamento reto ou chanfrado. Demãos 1 a 4. Esteira UV: velocidade 1–3 e 50/60/70 °C. Flash cure 50/60 °C." — *Onde entra:* anexo FICHA-TECNICA-DESIGN-FAST (campos da FTPT/biblioteca, DD-37).

**R12 — Variantes rotativas e silk UV têm ficha própria.** "Há ficha separada para Fiber Laser rotativo, Laser CO2 rotativo, Laser UV rotativo, Silk UV plano e Silk UV rotativo (diferentes do Silk vinílico)." — *Onde entra:* anexo FICHAS-POR-TECNICA e DD-37.

**R13 — Data-limite de despacho na O.S.** "Além da data de entrega ao cliente, a O.S. e a ordem de gravação levam a **data-limite de despacho**, que é o prazo interno da produção." — *Onde entra:* P20 e P31.

---


### 4.3 H-C — Compras, homologação de fornecedor e financeiro (Supply, Finance)


Conferi cada uma contra `capitulos/*.md` com busca literal; as abaixo **não** aparecem.

1. **Pagamento a fornecedor que não sai tem motivo padronizado.** "Quando o Financeiro não autoriza um pagamento, registra um motivo de uma lista fixa: risco de pagamento em duplicidade, informações inconsistentes ou pagamento já realizado. Quando o pagamento falha no banco, registra o erro: PIX — chave incorreta, saldo insuficiente, valor acima do limite do PIX, PIX fora do ar, contatar o suporte do banco; boleto — não registrado, saldo insuficiente, código de barras inválido, boleto já pago. Todo pagamento com motivo volta para Compras com o motivo visível." — **Onde entra:** Parte 3, P23; Parte 4 (Financeiro – Contas a Pagar). Fonte: 1136, campos MOTIVO/PAG/NÃO AUTORIZADO, PAGAMENTO/PIX/ERRO, PAGAMENTO BOLETO/NÃO REALIZADO/ERRO#.
2. **Prioridade do pagamento.** "Toda ordem de compra leva prioridade de pagamento alta, média ou baixa; o Financeiro paga nessa ordem dentro do dia." — **Onde entra:** P22/P23. Fonte: 2216/2226 PRIORIDADE / PAGAMENTO.
3. **Cotação desmembrada.** "Uma solicitação pode ser desmembrada em mais de uma cotação (por exemplo, quando nenhum fornecedor atende a quantidade inteira); a cotação guarda se é a original ou uma desmembrada." — **Onde entra:** P21 (hoje diz "uma só solicitação por item"; precisa dizer o que acontece quando a compra é dividida). Fonte: 2212 #AUTOMAÇÃO / COTAÇÃO.
4. **Como escolher os fornecedores a cotar.** "A lista de fornecedores da cotação sai de um de três filtros: só os secundários do produto, só os do mesmo ramo de atividade, ou os dois juntos; o envio é por WhatsApp, e-mail ou os dois, com texto-modelo (há 6 modelos)." — **Onde entra:** P21 (complementa "3 a 5 secundários escolhidos à mão"). Fonte: 2074 FILTRO FORNECEDORES COTAÇÃO, TEXTO COTAÇÃO, ENVIAR COTAÇÃO; 2212 RAMO DE ATIVIDADE.
5. **Material de evento vai escrito no pedido ao fornecedor.** "Quando o pedido é de evento, a ordem de compra leva a observação 'material de evento — atenção especial nos prazos'; pedido de amostras leva 'pedido de amostras'." — **Onde entra:** P22. Fonte: 1186 OBSERVAÇÕES PRAZO/AMOSTRA SPOT.
6. **Retirada na XBZ: depósito, não showroom.** "Na XBZ a retirada padrão é no depósito (CD); o showroom é exceção." (o Bitrix marca o CD com ✅ e o showroom com ⚠) — **Onde entra:** P25/P26. Fonte: 2216 LOCAL/COLETA/RETIRADA/XBZ.
7. **Pedido XBZ: erros e status que pedem ação.** "Pedido na XBZ pode travar em 'aguardando aprovação do vendedor da XBZ', 'aguardando chegada de encomenda do fornecedor parceiro' ou 'cancelado após conferência'; erro de emissão por 'IP bloqueado / limite de acessos / cadastro bloqueado' exige ação manual." — **Onde entra:** P22/P24. Fonte: 2216 STATUS/PEDIDO/#XBZ e #ERRO/PEDIDO/XBZ.
8. **Fabricado personalizado (boné) tem três aprovações antes do lote.** "No fabricado sob medida aprovam-se, nesta ordem: o tecido, a gravação (bordado ou silk) e a primeira peça (costura e acabamento)." — **Onde entra:** P24 / DD-39–DD-40 (a DD-40 fala de "fabricado sob medida", mas não das três aprovações). Fonte: 1186/1998 APROVAR TECIDO, APROVAR GRAVAÇÃO, APROVAR 1ª PEÇA.
9. **Créditos com fornecedor por quantidade.** "Crédito com fornecedor (ex.: XBZ) é controlado por pedido: quantidade pedida, quantidade comprada, quantidade devolvida e valor unitário; o saldo é usado como abatimento na próxima compra." — **Onde entra:** P29/RN-34 (Finance). Fonte: 1752.
10. **Contas a pagar futuras têm ciclo próprio.** "Conta futura: débito criado → boleto emitido → aguardando pagamento → aguardando vencimento → paga parcial → quitada; cada conta tem padrão normal, recorrente ou aleatório, e marca de reembolso." — **Onde entra:** Parte 4 (Financeiro), P23. Fonte: 1878 STATUS/FATURAMENTO/CP/FUTURAS, PADRÃO/PAGAMENTO; 1136 REEMBOLSO.
11. **Faixas de vencimento do boleto.** "O boleto anda sozinho por faixas: aguardando → vence esta semana → vence hoje → pago, ou vencido 1 dia → 3 dias → 7 dias → inadimplente; a régua da 2268 acrescenta atraso até 29 dias, +30 e +60." — **Onde entra:** P40/DD-42 (o manual cita "vence na semana / vence hoje" só no cap. 04; faltam as faixas de atraso 1/3/7/30/60 e quando vira "inadimplente"). Fonte: 1238 funil 1452; 2268.
12. **Boleto: quitação automática ou baixa manual, e erro de emissão.** "Todo boleto registra se foi quitado automaticamente (retorno do banco) ou por baixa manual; erro na emissão (ex.: nome do sacador) volta para correção." — **Onde entra:** P40. Fonte: 1238 TIPO/QUITAÇÃO, ERRO EMISSÃO.
13. **Conciliação: categorias fixas.** "Toda transação do extrato recebe categoria de uma lista fixa (recebimento de cliente, pagamento a fornecedor de revenda/insumo/embalagem, tarifas, juros, retirada de sócios, transferência entre contas, gastos de pessoal etc.) e status conciliado-auditado, não conciliado, em análise ou pendência; divergência é de valor, de data, transação ausente no sistema ou ausente no extrato." — **Onde entra:** P40 / Parte 4 (Controladoria). Fonte: 1432.
14. **NF de simples remessa sai só pela Brasil Marcas e só depois de ajustar valor e peso.** "A nota de simples remessa é emitida pela Brasil Marcas, depois de conferir valor, peso bruto/líquido e volumes, e indica se o endereço de entrega é o mesmo do faturamento." — **Onde entra:** P36 / DD-26. Fonte: 1470 etapas e campos BLING/PARA EMITIR NOTA, PESO, "ENDEREÇO DE ENTREGA É O MESMO".
15. **NF de faturamento: depois de emitida, escolhe-se o meio de pagamento e o cliente confirma o recebimento.** "Após a NF de venda: definir boleto ou PIX/transferência, enviar ao cliente e registrar que o cliente recebeu; NF errada vai para 'cancelar'." — **Onde entra:** P36/P40. Fonte: 1474 funis 452 e 698.
16. **Auditorias de saída por tipo.** "O Financeiro audita, por tipo de saída: folha, fretes, acerto com gravadoras, pagamentos a fornecedores, remuneração variável, vale-transporte, Lalamove, Melhor Envio, INSS, FGTS e Simples." — **Onde entra:** P41 e Parte 4 (Controladoria); hoje o manual só tem "pagar e conferir frete". Fonte: 1140 (11 funis).

---


### 4.4 H-D — Estoque, triagem, logística e expedição (Estoki, Loggi, Lalamove)


Conferido por busca nos capítulos 03, 04 e 10 (padrões: zíper, desmembr, teste funcional, fragil, pré-negociado, caixa PP, corrida de retorno, autorização de retira, TIPOLOG, liberação parcial, bônus de funcionário, tipo de chave PIX). Texto pronto para colar:

1. **Tipos de recebimento.** Todo recebimento é de um destes tipos: compra de fornecedor, troca de fornecedor, devolução de cliente, amostra de fornecedor ou material de terceiros/cliente. Cada tipo segue um caminho: compra e troca vão para a triagem contra a O.S.; devolução de cliente vai para a triagem e para a decisão do P43; amostra vai para o estoque de amostras; material do cliente não entra no estoque da Promo. — **Onde entra:** P28 e P43 (03-JORNADA).
2. **Recebimento desmembrado por pedido.** Uma entrega que traz itens de vários pedidos vira um registro por pedido (original × desmembrado). Faltou peça → "pedido parcial". Divergência de pedido tem motivo padrão: modelo errado ou cor errada. — **Onde entra:** P28.
3. **Motivos padrão de reprovação na triagem (9):** mancha/sujeira, amassado, arranhado, rachadura, rasgado/perfurado, modelo diferente do pedido, cor diferente do pedido, zíper com defeito, embalagem com defeito. Um lote pode ter até 4 grupos de reprovação, cada um com quantidade, fotos e destino: "defeito (troca/devolução)" ou "conserto (reparo manual)". — **Onde entra:** P29 (é a lista do "motivo padronizado" da OCF, RN-34).
4. **Teste funcional na triagem.** Item elétrico: testar liga/desliga e carga; item com zíper: testar o zíper. O resultado fica registrado. — **Onde entra:** P29.
5. **Quantidade a completar para a gravação** = quantidade necessária para gravar − quantidade aprovada na triagem; quando positiva, dispara reposição/recompra. — **Onde entra:** P29 → P21/P25 (complementa a DD-34).
6. **Conserto interno por tipo:** costura, pintura, colagem, polimento ou substituição de peças, numa fila programada/urgente/diária, com responsável e data marcada; termina em "peças consertadas" ou "peças sem conserto". — **Onde entra:** P29 e P43 (com a plano-D60).
7. **Troca/devolução com a XBZ:** pedido de troca por e-mail → troca aprovada → preparar e enviar o material → XBZ recebe → **crédito liberado**. **Devolução a outros fornecedores** termina com a **emissão da nota de devolução**. — **Onde entra:** P43 / RN-34.
8. **Liberação para a gravação total ou parcial.** A triagem libera o lote inteiro ou só a parte aprovada, e a gravação começa com o que foi liberado. — **Onde entra:** P29 → P31.
9. **Classificação da mercadoria na entrada:** revenda liso, revenda personalizado, estoque liso ou suprimento (e o grupo de produto: pronta entrega liso, fabricado liso, fabricado personalizado). A classe decide se passa pela triagem, que etiqueta recebe e onde é guardada. — **Onde entra:** P28 e P30.
10. **Armazenagem pelo perfil do volume:** tamanho (pequeno/médio/grande), peso (leve/médio/pesado) e fragilidade (normal/frágil/muito frágil, risco de quebrar) escolhem o andar — pesado embaixo (1º andar). — **Onde entra:** P30.
11. **Pedido de material ao estoque por setor e estúdio:** Manuseio, Silk têxtil, Laser, Tampografia ou Expedição; estúdios ST01–ST05; prazo urgente, diário ou programado; movimentação normal, agendada ou urgente; entrega no destino com foto e nome de quem recebeu. — **Onde entra:** P31 e P33 (detalha "o Estoki separa e entrega na gravação").
12. **Caixas padrão para cotar frete:** PP 10×31×31, P 27×33×33, M 33×33×47, G 36×36×54, GG 40×50×60, EG 45×66×62, caixa churrasqueira, pallet médio 1,25×1,00×1,20 e pallet 1,96×1,00×1,20; a cotação informa quantas de cada. — **Onde entra:** P34 e P35.
13. **Planejamento do frete:** a Logística pode pré-selecionar uma transportadora com **valor de frete pré-negociado**; a cotação mostra dois rankings (mais barato e mais rápido); pergunta-se sempre se o endereço de entrega é o de faturamento. — **Onde entra:** P26 e P35.
14. **A mesma cotação serve entrada e saída** (logística de fornecedores × de clientes) e pode ter trecho até a **filial** da transportadora, com despacho específico "para filial". — **Onde entra:** P26, P35 e P37.
15. **Programar a coleta de saída:** transporte selecionado → pedir a NF ao Financeiro → NF emitida → material liberado → análise de prazos → coleta por transportadora, Lalamove ou motorista terceirizado. — **Onde entra:** P36 e P37.
16. **Entrega pelo destino:** a carga chega à filial de destino → reanálise do prazo → último trecho por transportadora, motorista terceirizado ou Lalamove; com motorista terceirizado, a Promo cria, envia e confere a **autorização de retirada** na filial da transportadora. — **Onde entra:** P38 e P39.
17. **Pagamentos da Logística têm 4 tipos:** bônus a motorista de aplicativo, frete/corrida de motorista terceirizado, frete de transportadora e **bônus a funcionário da transportadora**; tipo de chave PIX obrigatório (CNPJ, CPF, celular, aleatória) e data de validação da chave; prazo urgente ou normal; termina com comprovante enviado e "pagamento validado pelo beneficiário". — **Onde entra:** P41 (com a DD-43 para PIX).
18. **Lalamove — extras do desenho:** bônus ao motorista; chamar primeiro os motoristas favoritos; corrida de retorno; taxa de prioridade em degraus de R$ 5 a R$ 100; códigos de erro do pedido (autenticação, paradas insuficientes ou em excesso, dados faltando, cotação expirada). — **Onde entra:** P26 e P27.


### 4.5 H-E — RH/DP, TI e limpeza (DP V3, Task Gifts)


Buscas feitas nos capítulos do manual: `55 ?%`, `DSR`, `pausad`, `v[ií]deo.?entrevista`, `aut[oô]nomo|trainee`, `exame admissional`, `retirada.*estoque`, `esfor[cç]o extraordin`, `consignado` (só em 02 e 10, outro contexto). O manual **já tem**: 5 fases da contratação, férias RH → coordenador → diretor, experiência 15/30/60/90, VT calculado no DP e pago pelo Finance, Escavador/OSINT, limpeza por dia da semana, rotina de TI.

1. **Hora extra a 55%.** "A hora extra na Promo é paga com acréscimo de **55%** (campo da folha no Bitrix), não 50%. O DP V3 deve usar o percentual da empresa/convenção, configurável, e não um valor fixo." — **Onde entra:** cap. 04 (Departamento Pessoal, fechamento do mês) e cap. 05 (DP). Confirmar com o dono se é da convenção coletiva.
2. **Verbas próprias da folha.** "A folha separa: DSR sobre comissões, DSR sobre horas extras, premiação por esforço extraordinário, remuneração variável, vale-refeição, 13º em duas parcelas, empréstimo **eConsignado** (banco) **separado** do empréstimo **pessoal da empresa**, vales descontados e total de descontos." — **Onde entra:** cap. 04 (DP) e P44.
3. **Situação do vale e prova de pagamento.** "Cada vale tem situação **Em aberto / Pago-quitado / Pausado** (pausar = adiar o desconto), data do vale, data do abatimento, comprovante bancário anexado e a folha em que foi descontado." — **Onde entra:** cap. 04 (vales, RN-15) e cap. 05.
4. **Empréstimo da empresa com 3 autorizações.** "Pedido de empréstimo ao colaborador passa por **coordenador do colaborador → RH → gestor/diretoria**, nesta ordem; qualquer um pode negar." — **Onde entra:** cap. 04 (DP) e RN-31/D26.
5. **Vale-transporte em dinheiro por PIX.** "O VT é pago por PIX ao favorecido (chave PIX do colaborador), com valor por dia, lançado no centro de custo **Gastos - Pessoal** e separado por **Matriz × Filial**." — **Onde entra:** cap. 04 e cap. 05 (VT), e o pedido de pagamento DP → Finance.
6. **Exame admissional pago pela empresa e passos da contabilidade.** "Na Fase 2 o DP agenda o exame, pede ao Finance o pagamento do exame, avisa o candidato e recebe o resultado; depois manda os documentos ao escritório de contabilidade e confere o recebimento por e-mail. Na Fase 1 cria a pasta do colaborador no Drive; na Fase 3 avisa a data de início." — **Onde entra:** cap. 04 (Contratação 5 fases) e cap. 05.
7. **Fase 4 da contratação dispara pedidos a 3 áreas.** "Ao concluir a Fase 3, o DP pede: à TI os acessos (Gmail, sistemas, PC, ponto digital), ao ponto o cadastro, e ao estoque **uniformes, EPIs e kit de onboarding**; na Fase 5 entrega tudo, organiza a estação de trabalho e só então começa o onboarding." — **Onde entra:** cap. 04 (Contratação) e §5.5 (`acesso.provisionar`).
8. **EPI por cargo.** "Cada cargo tem uma **ficha técnica de EPIs obrigatórios**; a entrega ao colaborador sai dessa ficha, e pedidos de EPI são registrados à parte da gestão (entrega/devolução)." — **Onde entra:** cap. 04 (DP/SST) e RN-32.
9. **Fluxo do atestado.** "Atestado: aviso → digitalização (ler os dados) → validação manual pelo DP → ajuste manual do ponto → se houver inconsistência, fica pendente." — **Onde entra:** cap. 04 (DP, ponto/atestados).
10. **Recrutamento detalhado.** "Fase 1: checagens (restrições financeiras, Infosimples, Escavador, Maltego, OSINT, Instagram, LinkedIn, Facebook, X e último empregador) e até **3 processos judiciais** do candidato registrados (tribunal, classe, assunto, valor, autor, réu). Fase 2: **vídeo-entrevista**. Fase 3: entrevista pessoal e bateria de testes (11 testes: raciocínio lógico, fit cultural, conhecimento técnico, tecnologia teórico e prático, inteligência emocional, métodos ágeis, argumentação ao telefone, comunicação escrita e oral). Fase 4: entrevistas finais → oferta → oferta aceita → fechamento da vaga → **pedido de contratação**. Candidato classificado por fit cultural (baixo/médio/alto); origem por portal (Pandapé, LinkedIn, Catho)." — **Onde entra:** cap. 04 (RH – Gestão de Talentos), DD-09 (com a ressalva LGPD já escrita no cap. 04).
11. **Proposta com remuneração variável do Task Gifts.** "A proposta salarial já traz o valor de **remuneração variável pelo Task Gifts (R$)**, junto de salário, VT e data de início." — **Onde entra:** cap. 04/05 (Task Gifts e remuneração variável); ver Divergência D-5.
12. **Tipos de contrato.** "A Promo contrata como: Autônomo, CLT efetivo, Estágio, Jovem aprendiz, PJ, Temporário, **Trainee** e CLT intermitente; jornada integral diurna ou **noturna**; nível Júnior/Pleno/Sênior." — **Onde entra:** cap. 05 (cadastro do colaborador no DP V3).
13. **Desligamento começa por triagem.** "Todo desligamento entra numa fila única e é classificado em: pedido do colaborador, iniciativa da empresa ou acordo." — **Onde entra:** cap. 04 (DP, Desligamento).
14. **PDI de liderança separado.** "Há PDI pessoal e **PDI de liderança** (para quem tem equipe), além da avaliação de desempenho." — **Onde entra:** cap. 04 (RH – Gestão de Talentos).
15. **11 trilhas de onboarding com nomes.** "Onboarding = 11 trilhas: Quem somos (o que fazemos, princípios e valores), Departamentos, Fluxograma da empresa, Tour, PC e rede, CRM (era Bitrix24), Telefonia, WhatsApp de atendimento (era Whaticket), Gmail, Tarefas e rotinas da vaga, Tarefas e rotinas do departamento." — **Onde entra:** cap. 04 (RH) e cap. 05.
16. **Compras do DP com retirada no estoque.** "Compra pedida pelo DP: validação → compra → transporte → recebida no estoque → **aguardando retirada** → coletada (ou reprovada)." — **Onde entra:** cap. 04 (solicitação interna, RN-32/SU-41).
17. **Auditoria de TI por tipo.** "A TI audita periodicamente: computadores, celulares corporativos e aplicações de comunicação." — **Onde entra:** cap. 04 (Tecnologia e Sistemas), junto da rotina de TI.


## 5. Divergências (vale o dono)

### 5.0 Divergências do desenho do Bitrix com o dono, vistas no inventário (vale o dono)

| # | O que o Bitrix tem (evidência) | Regra do dono | O que fazer no herdeiro |
|---|---|---|---|
| BX-D1 | Leads entram **direto no usuário do vendedor** cujo WhatsApp recebeu a conversa (criador = responsável, 1.588 leads em 90 dias; `bx2/B1/lead_sources.json`, consulta de `createdBy`) e ficam em "Não designado" para sempre (19.265) | RN-06: lead que chega passa pelo **gestor comercial**, que distribui na mão (fila única); RN-20: parado 15 dias volta à fila (alerta no 10º) | O herdeiro (Zapp → Champions/Singu) precisa decidir se conversa no número do vendedor já é dele ou vai à fila do gestor — **pergunta ao dono** (o Bitrix fazia o contrário da RN-06). A volta à fila em 15 dias nunca existiu no Bitrix. |
| BX-D2 | Funil 42 "Visão 360º \| Pedidos": "Em Transporte \| Cliente" é etapa de **fracasso** e fica depois de "Pedido \| Entregue" (`status_all.json`, `DEAL_STAGE_42`) | Ordem natural do pedido (manual 8.1, V6 B-07) | Não copiar: Em transporte → Entregue. |
| BX-D3 | SPA 1790 "Gestão \| Notas Fiscais": 6 funis por emitente — Brasil Marcas Matriz (entrada e faturamento), Filial (entrada e faturamento) e **duas emitentes com nome de sócio** | DD-17: **3 empresas** do grupo, cadastradas no Finance | Conferir com o dono quais são as 3 empresas; o Bitrix desenhou 4 emitentes de faturamento. |
| BX-D4 | SPA 2274 "Negócio Distribuído \| Filiais / PAS": 26 itens e 4 BizProc presos | DD-06: entrega em várias filiais **descartada** até haver filial operando | Nada a herdar agora; registrar como desenho guardado. O mesmo vale para o funil 1752 "Despachar Material \| Filial" da 1506 e 1044/478 "Box Saída Exp". |
| BX-D5 | Funil 30 de Negócio: Validar dados → Análise cadastral 1ª venda → Aprovado financeiro → **Desagrupar itens [S]** / Reprovado financeiro [F] — não há etapa de **formalização** | RN-24 / DD-20: formalização pelo e-mail corporativo antes do pedido seguir | O Champions precisa da etapa "Formalizado" entre aprovação de crédito e desagrupar. |
| BX-D6 | Em todas as SPAs de Gravação, "Aprovação da peça piloto" é etapa **fixa** do funil | RN-12 (26/11): piloto só se o cliente pedir **foi substituída** por DD-39 (06/12): toda O.S. tem aprovação da primeira peça | O Bitrix está de acordo com a regra **mais nova** (DD-39). O manual deve marcar a RN-12 como superada. |
| BX-D7 | A seção "Estoque Triagem - Excluir" ainda tem 15 itens e a SPA 1478 com 3 BizProc | O próprio dono marcou "Excluir" | Não herdar nada da seção antiga; a referência é 2178/2186/2194. |
| BX-D8 | Contas a Pagar 1136 tem funil "Solicitações \| Pagamento \| PIX" e a SPA 2068 "Solicit \| Pag \| Departamento Pessoal"; Logística 1226 pede pagamento | DD-10 / D1: Supply só pede; Finance só paga. O manual lista quem pede pagamento | Incluir o **DP** e a **Logística** entre quem pede pagamento ao Finance (o Bitrix já previa). |


### 5.1 H-A — Comercial, cadastros e orçamento (Champions, Gifts, Singu, Lux, Zapp, Hello)


**D-01 — Follow-up do Champions contradiz a régua do dono (plano-D3).** O Champions vem com a cadência "Follow-up de Orçamento" nos dias 1, 3, 7, 14 e 21, com "Avaliar perda" no dia 21 e "possível oferta de desconto" no dia 14 (CH:supabase/migrations/20260420123930_76e7578c-8365-49dc-84a7-448a1307ab4f.sql:129-133). O dono decidiu 4 h / 24 h / 48 h; a validade é 7 dias (RN-05) e o parado vira fila do gestor em 15 dias (RN-20). Além disso, o passo é contado em dias inteiros, então 4 h exige mudar a tabela. Vale o dono.

**D-02 — Dois motores de follow-up rodando.** O Gifts ainda tem o lembrete diário (09h17) para orçamento enviado há mais de 2 dias (GI:supabase/functions/quote-followup-reminders/index.ts:32,43; agendamento GI:supabase/migrations/20260623172143_fix10_stagger_daily_jobs_3am_storm_v2.sql:75). O plano-D3 manda o Gifts desligar isso e deixar só o Champions.

**D-03 — Crédito só na primeira venda (Champions) × RN-07..RN-09 e DD-22.** O Champions manda ao Financeiro só quando o cliente não tem pedido anterior liberado (CH:supabase/migrations/20261128130000_analise_credito_primeira_venda.sql:93-100). O dono mandou também: inativo reativado (RN-07), ativo acima do limite ou com consulta de mais de 90 dias (RN-08, DD-22) e cliente com boleto vencido há 15 dias (RN-09). O Bitrix também só olhava a "1ª venda" — vale o dono.

**D-04 — Desconto padrão 5% no Gifts × 15% da RN-04.** (GI:supabase/migrations/20260414193435_871210cd-f0d8-40ee-ae9f-401b4887727f.sql:6.) Vendedor sem limite cadastrado precisa de aprovação a partir de 5%.

**D-05 — Prazos de pagamento do Bitrix × RN-10.** O Bitrix oferecia boleto em 21 ou 28 dias a partir da entrega; a RN-10 diz boleto em 14 dias, até 3x só acima de R$ 5.000. A opção "50% de entrada + 50% após a entrega" bate com a RN-07 (cliente novo). Não copiar a lista 21/28 do Bitrix.

**D-06 — Validade do orçamento: 7 × 30 dias.** Novo orçamento no Gifts = 7 dias (certo), mas orçamento sem data e modelos de orçamento usam 30 (GI:src/hooks/quotes/useQuoteBuilderState.helpers.ts:516; GI:src/hooks/quotes/useQuoteTemplates.ts:36,222). Vale RN-05 (7 dias).

**D-07 — Motivo de perda do Champions não é a lista do dono.** Falta "Atendimento" e o motivo é opcional (CH:src/components/pipeline/motivoDePerda.ts:38-48). O dono tinha: Valor, Prazo, Atendimento, Desistiu da compra. Os motivos do Champions podem ficar como detalhe, mas os quatro do dono têm que existir e ser obrigatórios.

**D-08 — Temperatura calculada × escolhida.** No Bitrix (1954 e Orçamento) o vendedor escolhe quente/morno/frio; no Champions é calculada pelos dias sem atividade (CH:src/components/follow-up/types.ts:70-75) e no Zapp por IA lendo a conversa (ZA:supabase/functions/ai-lead-temperature/index.ts:47-56). Três critérios para a mesma palavra — o dono precisa escolher um (sugestão: o vendedor marca; o sistema só sugere).

**D-09 — SLA de lead 8 h × 1 h (RN-16).** (CH:supabase/functions/check-lead-sla/index.ts:91; CH:supabase/migrations/20261001214000_app_config_sla_xp.sql:51.)

**D-10 — Zapp e Hello apontam o lead para o Bitrix × DD-18.** Os dois têm código que cria lead no Bitrix (ZA:supabase/functions/bitrix-api/index.ts:305-318; HE:supabase/functions/bitrix-api/index.ts:138) e nenhum caminho para o Champions. Como o Lead (1) é a única SPA viva do grupo (~17 por dia útil, vindos da telefonia/e-mail/canal aberto do próprio Bitrix), desligar o Bitrix hoje **para a entrada de leads**.

**D-11 — Lux lê o Singu em vez de alimentá-lo × DD-46.** O commit de 06/12 pôs no Lux uma tela que lê o espelho de fornecedores/transportadoras/contatos do Singu (LX:src/components/lux/EspelhoView.tsx:122); o envio Lux → Singu continua inexistente e a saída do Lux segue sendo o Bitrix (LX:src/hooks/useOracleV2.ts:238).

**D-12 — Defeito de desenho do Bitrix a não copiar (já no manual, confirmado).** No funil 42, "Em Transporte \| Cliente" está como fracasso depois de "Pedido Entregue". O desenho de tela do Champions já põe "Logística Final" antes de "Entregue" (CH:src/lib/orderTracking/stages.ts:108-116) — correto.

**D-13 — Manual mistura duas réguas 4/24/48 h.** O §8.1 e o §8.3 item 6 dizem que o BizProc 4852 "é a mesma régua" do follow-up (plano-D3). Não é: o 4852 mede o tempo para o orçamento **sair da fila** (Solicitações/Fazendo) pela prioridade; o D3 é a cadência **depois do envio**. A P-fase 1 do capítulo 3 (linha 159) já separa as duas; corrigir o capítulo 8.


### 5.2 H-B — Artes, gravação e manuseio (Design, Fast, Gifts)


**Herdeiro contra o dono (vale o dono):**
- **D1 — Peça piloto (DD-39).** Design: a caixa "aprovar primeira peça" vem desmarcada e funciona como opcional (`DS:supabase/migrations/20260317181517_9712c083…:30`) e nem vai ao Fast; Fast: nenhum registro de primeira peça. O desenho do Bitrix (etapa em todo posto) e a DD-39 dizem: toda O.S. tem primeira peça.
- **D2 — Técnicas fundidas ou descartadas no envio Design → Fast** (`DS:supabase/migrations/20261125180000_fix_fg_technique_map_ids.sql:16-52`). O Bitrix tem uma SPA, máquinas e ficha por técnica, e a DD-37 manda ficha por par produto × técnica. Hoje Fiber e CO2 viram "laser"; Laser UV, DTF UV e Aplicação DTF-UV viram "uv"; os três silks viram "serigrafia"; prensa térmica vira "sublimação"; hot stamping, corte, decalque e embossing não chegam ao Fast. O mapa pode ser editado na tela (`…20261127020000_mapa_tecnicas_editavel.sql`); estado em produção NÃO VERIFICADO.
- **D3 — Prioridade fixa "alta"** (`DS:supabase/functions/integration-dispatcher/adapters/fast_gravacoes.ts:61`): a fila Programado/Urgente/Diário que Compras define (V5-26, P20/P31) não chega ao Fast.
- **D4 — Cadastro de máquinas (RN-32).** A RN-32 manda o Fast **ler** as máquinas do Patrimônio do Finance; o Fast tem cadastro próprio (`FG:supabase/migrations/20251212212803_e2782029…:12-19`) sem ligação com o Finance.
- **D5 — Duas fichas técnicas.** DD-37(a) põe a FTPT no Gifts; o Fast tem a sua `technical_sheets` técnica × categoria × material (`FG:supabase/migrations/20251213164630_61ce46c4…:21-35`). Pela DD-37(b) a do Fast deve virar a biblioteca (tintas, configurações) que a ficha do Gifts aponta, não uma segunda ficha.
- **D6 — Arte direto ao cliente (RN-23).** O link de aprovação do mockup (`DS:supabase/migrations/20261121110000_approval_tokens.sql`) não passa pela etapa "Layout enviado ao vendedor". A RN-23 diz que o vendedor é a ponte. O link deve ser enviado pelo vendedor (a confirmar no fluxo da tela).

**Manual contra o código (corrigir o manual):**
- **D7 — Conserto 1744:** a §8.2 diz Fast; a jornada P29 (plano 21 §3c) e o código dizem Estoki (`ES:supabase/migrations/20261130130000_UI_setor_conserto.sql`). Corrigir a §8.2.
- **D8 — Fila por máquina:** o P31 diz "fila só por técnica — estúdio, máquina e capacidade [A CONSTRUIR]". O Fast já tem ordem com máquina, calendário com uma linha por máquina e teste (`FG:src/components/calendar/CalendarTimeline.tsx:263`; `FG:src/features/jobs/hooks/useSchedulingData.test.tsx:142`). O que falta é o cadastro dos ~45 postos reais (R8) e a etapa de peça piloto.
- **D9 — Manuseio "sem teste":** o P33 diz [CONSTRUÍDO, SEM TESTE]. Existem `FG:src/features/packaging/services/packagingService.test.ts`, `FG:src/features/packaging/types/packaging.schema.test.ts`, `FG:src/pages/PackagingKioskPage.error.test.tsx` e `FG:tests/e2e/packaging.spec.ts`.
- **D10 — Funil curto de apoio:** a §8.1 descreve só o planejamento. Os postos de apoio têm 11 etapas, com peça piloto e registro de perdas (R6).
- **D11 — Ficha do Fast:** o P32 e o anexo FICHA-TECNICA dizem que o Fast "tem só o cadastro básico de técnicas e máquinas" e que não há tabela de ficha. O Fast tem `technical_sheets` com passos, materiais, dicas e versões, e tem testes. Os parâmetros estruturados (tinta, demãos, tela, cura) continuam [A CONSTRUIR].

**Desenho do Bitrix com defeito (não copiar):**
- **D12 —** No planejamento da Fiber Laser (funil 1112), "Material Coletado" (sucesso) e "Pendências" (fracasso) estão antes de "Em Gravação". É a exceção dos "10 das 11" que a §8.1 cita.
- **D13 —** O campo "STUDIO / LASER / UV" lista **LC-01** (código do CO2). O posto certo é LUV-01.
- **D14 —** Etapas sem nome ("Nome") no Manu 07 (no lugar de "Registro | Percas"), no Decalque | Studio SD01 (funil 1172) e no Box Entrada (2264). A configuração ficou pela metade.
- **D15 —** Campos duplicados na Fiber Laser (1284): 6× "ENTREGA MATERIAL / STÚDIO", 3× "PREVISÃO / INÍCIO", 2× "VARIAÇÃO / COR". São sobras de cópia e não são regra.

**Achados técnicos que não são regra do dono (registrar para a engenharia):**
- **D16 —** O Design diz que a produção do Fast usa ids curtos (`laser`, `serigrafia`, `sublimacao`, `uv`, `dtf`…; `DS:…20261125180000…:1-7`). Nenhuma migration do Fast cria esses ids: ela cria `fiber-laser`, `silk-textile`… e duplicados (`hot-stamp`/`hotstamp`, `cut-media`/`corte`, `decal-oven`/`decalque`). Ou seja, o banco de produção não é reproduzível pelas migrations do repositório. Estado do banco: NÃO VERIFICADO.
- **D17 —** `jobs.loss_category` existe no tipo TypeScript (`FG:src/integrations/supabase/types.ts:1582`), mas nenhuma migration cria a coluna.
- **D18 —** A O.S. do Design tem estados de produção e de entrega (`em_producao`, `entregue`, `concluida`). Isso duplica o que o Fast e o Estoki controlam; o desenho do Bitrix (1118) termina em "Fechamento Finalizado".


### 5.3 H-C — Compras, homologação de fornecedor e financeiro (Supply, Finance)


| # | Desenho / código | Contradiz | Vale | Detalhe |
|---|---|---|---|---|
| D1 | **Supply aprova e marca pago** (SUP:`src/hooks/usePagamentos.ts:221-239`) | DD-10 / plano-D1 / DD-43 ("Supply só pede, Finance só paga") | o dono | Herdeiro contradiz o dono. Também: o crédito de fornecedor é abatido no Supply (SUP:`src/components/pagamentos/PagamentoDetailModal.tsx:206`), e a RN-34 põe crédito/abatimento no Finance. |
| D2 | **Finance tem tela de pedido de compra** (FIN:`src/routes/financeiroRoutes.tsx:183`, `pedidos_compra`) | DD-10 ("o Finance perde a de pedido de compra") | o dono | Herdeiro contradiz o dono. |
| D3 | **Grupo de produção apagado** na entrada do Supply (SUP:`supabase/functions/receive-os-sync/mapping.ts:9-10`) | P18 / DD-61 (grupo obrigatório; 4 grupos) e o desenho do Bitrix (3 linhas + gravação) | o dono | Fabricado e gravação externa aparecem como pronta-entrega; a regra de saldo após triagem (RN-21) e o +3% (DD-34) não têm onde se apoiar. |
| D4 | **Bling com um token só** (FIN:`supabase/functions/bling-proxy/index.ts:807`) | DD-17 (3 empresas) e DD-23 (3 contas do Bling) | o dono | Autorizar uma empresa desliga as outras. |
| D5 | **Régua de cobrança: −3 dias, WhatsApp por link `wa.me`, sem vendedor** (FIN:`…20251224131124…sql:84-100`; FIN:`supabase/functions/whatsapp-ia-proativo/index.ts:498`) | DD-42 (aviso 1 dia antes, no dia e em atraso; ao cliente **e ao vendedor**; o Zapp entrega) | o dono | Herdeiro contradiz o dono. |
| D6 | **Pedido cancelado pode ser excluído** (SUP:`src/features/pedidos/exclusaoPedido.ts:9`) | RN-36 (trilha append-only de 5 anos) e o funil "Pedidos Cancelados" do Bitrix (guardar) | o dono | Também falta o motivo do cancelamento. |
| D7 | Bitrix: prazo de boleto **21 ou 28 dias a partir da entrega**, até **7 parcelas** com intervalos de 10 a 45 dias (1238, 1674, campo PRAZO PAGAMENTO e QUANTIDADE PARCELAS) | RN-10 (14 dias à vista; até 3x só acima de R$ 5.000) | o dono (RN-10) | Desenho antigo do Bitrix; registrar como histórico. |
| D8 | Bitrix: forma de pagamento ao fornecedor "**50% envio O.S. / 50% despacho do pedido**" e "100% antecipado" (1186, 2216) | RN-21 / DD-29 / DD-48 (saldo só após triagem aprovada) | o dono | O próprio Bitrix tinha a variante "50% quando passar pela triagem em SP", que é a regra atual. |
| D9 | Bitrix: endereços de entrega do fornecedor incluem as **gravadoras parceiras** (1186/2216 LISTA ENDEREÇO ENTREGA SPOT/XBZ/ASIA) — e o manual repete isso em `02-FONTES-DA-VERDADE.md:45` | DD-62 (fornecedor entregar direto na gravadora: proibido por padrão) | o dono (DD-62) | Divergência **dentro do manual**: corrigir a linha 45 do cap. 02 para "gravadora só com aval do Coordenador de Compras (DD-62)". |
| D10 | Bitrix 2216: "EMITIR PEDIDO / GRUPO / EMPRESA" com empresa de **RR** em duas grafias e UF diferentes entre SPAs (1186: RR e MG; 2216: RR e RR) | DD-17 (razão social e UF conforme o cadastro do Finance) | o dono | Mais uma grafia divergente para a conferência da DD-17. |
| D11 | **Finance ainda escreve no Bitrix**: `crm.deal.add/update`, `tasks.task.add`, `crm.contact.update` (FIN:`supabase/functions/bitrix24-sync/index.ts:646,747`; FIN:`supabase/functions/enviar-bitrix24-tributario/index.ts:131`; FIN:`supabase/functions/log-sped-bitrix24/index.ts:145`; FIN:`supabase/functions/sincronizar-anomalia-bitrix24/index.ts:180`; FIN:`supabase/functions/sync-profile-to-bitrix/index.ts:242`) | DD-02 / DD-24 (Bitrix sai; congelar escrita) | o dono | Entra na lista de pontes a desligar (cap. 08 §8.4). |
| D12 | **Cadastros duplicados**: Supply e Finance têm tabela própria de `fornecedores`; Supply tem `cost_centers` e Finance `centros_custo` | DD-03 (fornecedor = Singu) e DD-10 (centro de custo do Finance) | o dono | Supply não lê o Singu (padrão `singu`: 0 uso real). |


### 5.4 H-D — Estoque, triagem, logística e expedição (Estoki, Loggi, Lalamove)


| # | O que diverge | Lado A | Lado B | Quem vale / sugestão |
|---|---|---|---|---|
| D-1 | **Dono do box de saída** | Manual §8.2 e D5: Box 1510 → Estoki | Loggi tem o box de saída (16 boxes, Loggi_Flow_V2:src/hooks/logistics/useBoxManagement.tsx:37); Estoki tem 24 boxes genéricos (BoxForm.tsx:86) | Vale o dono (D5). O box é lugar físico da expedição → Estoki; o Loggi só lê |
| D-2 | **Rastreio de transportadora no Estoki** | D5: Loggi contrata e rastreia | Estoki_V2:src/pages/IntegracaoTransportadoras.tsx:114 chama `carrier-track`; funções de cotação/rastreio no Estoki | Vale a D5: o Estoki deve só mostrar o que o Loggi informa |
| D-3 | **Conferência na coleta** | P28: a Expedição de entrada (Estoki) confere volumes, peso e avaria | Loggi tem `conferencia_ok` / `divergencia` na coleta (migration 20251215123841…:3) | Vale o P28: a coleta termina em "chegou à expedição"; conferir é do Estoki |
| D-4 | **Homologação de transportadora** | 04 §4.7: nenhuma transportadora é contratada sem validação; DD-03: Singu é o dono do cadastro | Loggi cria transportadora já homologada (`homologada DEFAULT TRUE`, migration 20251215123841…:20) e não conversa com o Singu | Vale o dono. Mudar o padrão para "não homologada" e ler o cadastro do Singu |
| D-5 | **Corridas mínimas do motorista sem aprovação** | Bitrix: "MOTORISTA + 100" e faixas 50–100 / 101–200 / 200+ | Manual 04 §4.7: "menos de 70 corridas exige aprovação"; código Lalamove V2: regra "< 50" (migration 20251224181603…:108) e risco < 10 / < 30 (risk.ts:99-102) | Dono decide o número (70 está no manual; o Bitrix sugere 100); o código segue o que ele decidir |
| D-6 | **Formato do endereço no estoque** | Bitrix 2186: porta-pallet PP-01..03 × seção S-01..10 × andar 1–4 | Manual 04: "Rua 1–2 · Módulo 1–30 · Andar A–D (ex.: R1-M12-C)" | Estoki lê os dois formatos (enderecamento.test.ts:15-20); dono escolhe um como oficial |
| D-7 | **Número de boxes de saída** | Bitrix funis 478+1044: 16 boxes; manual: BOX 01–16 | Campo BOX/SAÍDA/EXPEDIÇÃO da 1510: só BOX-01..15 | Erro do Bitrix; vale 16 |
| D-8 | **Triagem opcional** | Campo TRIAGEM da 2178 tem "SEM / TRIAGEM"; campo TRIAGEM SIM/NÃO na 1478 | P29/RN-34: a triagem vem antes da gravação (exceção só na gravação externa direta, P32b rota b) | Vale o manual; "sem triagem" só para suprimento/estoque liso, se o dono confirmar |
| D-9 | **Pagar o frete antes de receber** | Bitrix 1222 funil 190: "Coleta realizada → Solicitação de pagamento → Material recebido" | P41: fatura conferida contra a cotação antes de pagar; DD-43 | Vale o manual; no Bitrix a ordem era só de trabalho |
| D-10 | **Pontes que ainda escrevem no Bitrix** | DD-24 / plano-D9: desligar a escrita no Bitrix | Loggi_Flow_V2:supabase/functions/bitrix24-integration/index.ts:277,320 (`crm.item.update` / `crm.item.add`); Lalamove_V2:supabase/functions/bitrix24-sync/index.ts:315 (`crm.deal.update`); Lalamove guarda `bitrix24_deal_id` | Vale a DD-24; entra na lista do §8.4 |
| D-11 | **Manual desatualizado sobre testes do Lalamove** | 04 §4.7: "Lalamove V2 [CONSTRUÍDO, SEM TESTE]" | Há testes de status, troca de motorista, prioridade, cancelamento e risco (linhas 37 e 40) | Corrigir o manual para [CONSTRUÍDO] na corrida automática |
| D-12 | **Tabelas órfãs no Estoki** | Migrations criam `recebimentos`, `triagens`, `stock_reservations` | Não existem no banco (ausentes do types.ts); as telas usam `lotes` e `eventos_triagem` | Decidir: ligar (terminar) ou registrar como pendência — não apagar (regra §5) |


### 5.5 H-E — RH/DP, TI e limpeza (DP V3, Task Gifts)


- **D-1 · Férias (herdeiro × manual/Bitrix).** Bitrix e manual cap. 04: RH → coordenador → **diretor**. DP V3: gestor → RH, sem diretor (`DP:src/hooks/useFeriasAprovacao.ts:18-45`). Vale o dono: falta o 3º nível e a ordem está trocada.
- **D-2 · Limite do vale (herdeiro × RN-15).** RN-15: até **30%** do salário. DP V3 usa **40%** como padrão (`DP:supabase/functions/adiantamento-salarial/index.ts:94`), só muda se alguém cadastrar o parâmetro `ADIANTAMENTO_PCT_MAX`.
- **D-3 · Quem processa o vale (herdeiro × D26).** D26 e DP-02 (alterado): o colaborador pede pelo Zapp ao bot do Fator X, **o Finance aprova e paga**, o DP só desconta. Hoje o **DP V3 tem a própria tela/função de pedido e aprovação** (`adiantamento-salarial`) e o **Finance não tem nada de vale** (nada encontrado: `vale`, `adiantament`, `emprestim`). O mesmo vale para empréstimo (RN-31 manda o módulo de empréstimo do My Place para o DP, conversando com o Finance para pagar — a parte do Finance não existe).
- **D-4 · DP pode pedir pagamento? (manual × Bitrix/plano).** Manual cap. 04/05: "**Só Compras e Logística pedem pagamento**". O Bitrix tem a SPA 2068 "Solicitação de Pagamento do DP", o VT/exame admissional/empréstimo precisam ser pagos, e o plano (DP-02(+), DP-26) manda o DP emitir `pagamento.solicitado` origem `dp`. Dono precisa dizer se o DP (folha, VT, vale, exame) é exceção à regra.
- **D-5 · Remuneração variável (Bitrix × plano).** O Bitrix liga remuneração variável ao **Task Gifts** (campo "REMUNERAÇÃO VARIÁVEL - TASK GIFTS R$" no Recrutamento) e tem SPA própria (1412). O plano (doc 14, DP-29) diz que a variável "é do Champions (comissão)" e o DP-28/D24 tiram o Task Gifts da gamificação de vendas. Para cargos **não comerciais**, o desenho do dono aponta para Task Gifts → folha; isso não está decidido em lugar nenhum.
- **D-6 · Hora extra (herdeiro × Bitrix).** Bitrix: HE 55%. DP V3: 50% fixo no código (`DP:supabase/functions/calcular-folha/index.ts:458`). Confirmar com o dono se 55% é regra da convenção; se for, o DP calcula errado.
- **D-7 · "Sincronizar Bitrix" ainda vivo no herdeiro.** `DP:supabase/functions/sincronizar-bitrix/` existe; D9 (Bitrix só leitura) e DP-04 mandam remover na onda 4. Não é erro hoje, mas precisa sair antes do desligamento.
- **D-8 · Limpeza (manual × plano).** Manual §8.2/cap. 04: Limpeza "fora do escopo". Plano doc 14 DP-31: "vira checklist/rotina no DP V3 ou fica fora". Cap. 04 também cita "checklist diário e registro assinado". Dono decide se tem sistema.
- **D-9 · Recrutamento sem dono decidido.** DD-09 aberto (DP V3 ou Match). O DP V3 já tem recrutamento com testes, mas **não entrega o contratado à admissão** — o mesmo defeito que o manual registra para os dois sistemas.


## 6. Itens mortos (só listar — nada aqui é proposta de apagar)

**6.1 SPAs vazias (0 itens, 57):** ver coluna "Estado = VAZIA" na tabela 2.1. Por área: Comercial 1954 Follow Up, 2010 SDR; Cadastros 1466 Produtos, 1816, 1820, 1824; Orçamento 2042, 2284 Item \| Orçamento (é para onde o BizProc 4776 mandaria os mockups — nunca recebeu); Compras 1366; Homologação 1810; Estoque 1404, 1486, 1494, 2194; Gravação 1698, 1702, 1756, 1778, 1974, 1978, 1988, 1992; Manuseio 1518, 1744, 2264 (o manuseio inteiro nunca teve cartão); Financeiro 1140, 1242, 1246, 1428, 1782, 1786, 1790, 1794, 2002, 2006; RH/DP 1350, 1412, 1530, 1534, 1538, 1556, 1560, 1570, 1604, 1612, 1616, 1802, 2038, 2060, 2068; TI 1262, 1270, 1276, 1280, 1362, 2280; Limpeza 1388.

**6.2 Funis sem nenhum item:** 314 dos 456. Destes, **32 ainda têm o nome padrão** "Novo pipeline"/"Pipeline padrão" (nunca configurados).

**6.3 Etapas órfãs de SPAs já apagadas** (ficaram na lista de etapas, sem SPA): `DYNAMIC_1374`, `1392`, `1396`, `1400`, `1546`, `1774`, `1920`, `2208` — todas com as 5 etapas padrão (Iniciar → Preparar → Aprovação → Bem sucedido / Mal sucedido). E o **funil de Negócio 40, apagado**, cujas 7 etapas continuam no cadastro (Criar documentos, Fatura, Em andamento, Fatura final, Negócios Fechados ×2, Analisar falha).

**6.4 Seção marcada pelo dono para excluir:** "Estoque Triagem - Excluir" (7 SPAs: 1404, 1478, 1482, 1486, 1494, 1686, 2046). Foi substituída pela seção "Estoque \| Triagem" (2178, 2186, 2194). Ainda tem 15 itens e 3 BizProc presos à 1478.

**6.5 Modelos e testes:** SPA 2268 "Contas a Pagar Exemplo" (2 itens); seção "Automação - Agentes IA" sem nenhuma SPA; Fatura inteligente 31 com 1 item e campos "TESTE 23/09/2025" e "Novo campo".

**6.6 Campos de teste (16):** Lead — "NOVO CAMPO", "TESTE \| MANUS LEAD", "LAYOUT TESTE", "TESTE MEGA"; 1316 Empresas — "Novo campo" ×2, "teste CNAE"; 1320 Fornecedores — "Novo campo", "Teste N"; 1332 — "Novo campo"; 1258 Férias — "Novo campo"; 1266 — "TESTE"; 1954 — "01. teste"; 2178 — "TESTE FUNCIONAL"; 31 — "Novo campo", "TESTE 23/09/2025".

**6.7 Etapas sem sentido:** Lead tem **3 etapas chamadas "Nome"** (0 itens) e uma "Nome" com 1 item, mais "Processada" (1). Fornecedores 1320 tem **dois funis com o mesmo nome** "Cadastro \| Fornecedores \| Raspagem \| Amigos \| Facebook" (858 e 860, ambos vazios).

**6.8 Listas de assinatura eletrônica (fora das SPAs):** existem as listas de etapas `SMART_DOCUMENT_STAGE_4` e `SMART_B2E_DOC_STAGE_12/34` (rascunho → aprovando → assinando → assinado/não assinado) — é o módulo de assinatura do Bitrix; a contagem de documentos não foi feita (não é `crm.item`). Ligado ao item 2 de §8.3 do manual (assinatura eletrônica sem casa).

**6.9 Campos "#AUTOMAÇÃO" (173 campos):** são campos-cola preenchidos por robô para ligar cartões entre SPAs (ex.: "#AUTOMAÇÃO \| NOMECARD" ×14, "IDCARD ORIGINAL" ×13, "FOTO PILOTO ENVIADA" ×10, "MATERIAL AGENDADO" ×10, "ID ÍTEM \| NEGOCIO" ×6, "NOTA EMITIDA?" ×2, "PAGSOLICITADO", "#ASAAS \| STATUS" ×2, "#ERRO \| PEDIDO \| XBZ"). Não são regra de negócio a herdar como campo — no sistema novo viram vínculos reais (chave estrangeira/evento). As flags que indicam um **fato** (foto da piloto enviada, nota emitida, pagamento solicitado, material agendado) precisam de equivalente como status/evento no herdeiro.
