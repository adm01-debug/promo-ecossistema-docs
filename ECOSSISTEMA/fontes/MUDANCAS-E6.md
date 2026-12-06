# MUDANÇAS — E6 (primeira peça em toda O.S.)

Origem de todas as mudanças: **regra do dono, mensagem direta de 06/12/2026** ("TODA O.S. precisa aprovar a primeira peça; alguns
casos apenas com o vendedor e o coordenador de design, outros casos com o cliente também"), somada à DD-39 (registro no Fast) e à
nova leitura da RN-12 (a primeira peça existe sempre; o pedido do cliente é um dos casos em que o cliente entra na aprovação).

## Evidência no código (só leitura, `main` de 06/12/2026)

| Sistema (commit) | Achado | Marca usada |
|---|---|---|
| Promo Design V2 (`fa80943e`) | `service_orders.aprovar_primeira_peca BOOLEAN DEFAULT FALSE` (`supabase/migrations/20260317181517_9712c083-b95c-4691-918d-642b758df950.sql:30`); caixa na tela `src/features/service-orders/pages/ServiceOrder.tsx:795` | [PARCIAL] — caixa sim/não opcional; falta virar "cliente também aprova", vir do pedido e ter tela de aprovação do coordenador |
| Promo Supply V2 (`da92d3c8`) | enum `status_producao_enum` com `primeira_peca` (`supabase/migrations/20260517123005_23dd31d1-6cda-4234-9f92-7307db517b26.sql:16`); tela "AGUARDANDO APROVAÇÃO 1ª PEÇA" (`src/pages/pedidos/PedidoDetailsDialog.tsx:431,476`) | [PARCIAL] — situação existe; sem foto, sem quem aprovou, sem ligação com o Fast, sem evento |
| Fast Gravações V2 (`36cbbec30`) | `git grep` de "piloto", "primeira_peca", "primeira pe", "first_piece": nenhum resultado. Existe `lot_quality_inspections` (fotos, aprovado/rejeitado/condicional) em `supabase/migrations/20251220142015_2e9cca54-f820-43ff-b527-c074f79eebb4.sql:52` | Primeira peça [A CONSTRUIR]; a inspeção de lote citada só como base possível (se foi exercitada: NÃO VERIFICADO) |
| Promo Champions V2.1 (`358f1da28b`) | `git grep` de primeira peça: só "piloto" da gamificação (corrida), nada de primeira peça | [A CONSTRUIR] |

## Mudanças por capítulo

**10-DECISOES-E-GLOSSARIO.md (Parte 10)**
- DD-39: "primeira peça de acerto interna só em fichas *em teste* e lotes grandes; falta definir lote grande" → "Toda O.S. tem aprovação da primeira peça, feita e registrada no Fast; aprovam sempre o vendedor e o coordenador de design; o cliente também nos casos definidos (DD-40)", com reprovação → ajuste/nova peça/motivo e a nova leitura da RN-12. Pendência do "lote grande" removida.
- 10.2: nova **DD-40 PENDENTE** "Em quais casos o cliente também aprova a primeira peça?" com a recomendação (cliente pediu — RN-12; primeira compra; Pantone crítico; fabricado sob medida; ficha *em teste*; valor acima de um limite) e "o vendedor marca no pedido; o Design herda na O.S.".
- Glossário: "Peça piloto / 1ª peça — só existe quando o cliente pede" → dois verbetes: **Primeira peça** (toda O.S., quem faz, onde registra, quem aprova) e **Peça piloto** (nome antigo para a primeira peça quando o cliente também aprova).

**03-JORNADA-DO-PEDIDO.md (Parte 3)**
- Grupo fabricado personalizado: "peça piloto só se o cliente pediu" → "primeira peça do fornecedor aprovada antes do lote, em toda O.S. — DD-39".
- Status do Champions 7 e 11: "Peça piloto em aprovação (só quando o cliente pediu)" → "Primeira peça em aprovação / aprovada / reprovada — nova peça", com os eventos novos.
- P18: marca "cliente quer peça piloto" → "cliente também aprova a primeira peça" (RN-12 + DD-40; Design herda).
- P20: ficha "peça piloto só se o cliente pediu" → "quem aprova a primeira peça"; estado da caixa `aprovar_primeira_peca` marcado [PARCIAL] com arquivo:linha.
- P24 (fabricado): reescrito o trecho da peça piloto → quem faz (fornecedor), quem aprova (vendedor + coordenador de design; + cliente quando marcado), onde (foto pelo Supply → registro no Fast; aviso pelo Zapp; cliente pelo Champions/Zapp com foto), reprovada (ajuste, nova peça, motivo), status no Champions; eventos `compra.primeira_peca_pronta`, `primeira_peca.aprovada/reprovada`; estado [PARCIAL] com a prova do Supply.
- P32 (interna): "peça piloto só quando o cliente pediu; sem pedido segue direto" → primeira peça em toda O.S. (técnico grava, líder registra no Fast, aprovações, lote só depois, reprovação, status); evento `gravacao.primeira_peca_pronta`; estado [A CONSTRUIR] com a busca vazia no Fast e a base `lot_quality_inspections`.
- P32b (externa): "na 1ª peça Compras compara a foto e libera" → mesma regra, foto da gravadora pelo Supply ao registro do Fast; eventos.
- P33: "peça piloto do kit (só se o cliente pediu)" → "primeiro kit aprovado antes do lote (kit é campo da O.S. → DD-39)".

**04-DEPARTAMENTOS.md (Parte 4)**
- 4.3 Closer: novo item "Primeira peça" (aprova sempre; marca quando o cliente aprova; manda foto ao cliente) [A CONSTRUIR].
- 4.5 Arte Final: campo "aprovação de peça piloto (só se o cliente pediu)" → "o cliente também aprova a primeira peça (herdado do pedido)"; novo item "Aprovação da primeira peça" pelo coordenador de design, com estado [PARCIAL] e arquivo:linha; FTPT "peça piloto" → "quem aprova a primeira peça".
- 4.6 Compras: 1ª peça da gravadora e do fabricante vai ao registro no Fast e só libera depois das aprovações; Kanban alvo "Peça piloto em aprovação (só se o cliente pediu)" → "Primeira peça em aprovação (toda O.S.)".
- 4.10 Gravação: processo, Kanban alvo e "Hoje" — peça piloto condicional → primeira peça de toda O.S. [A CONSTRUIR].
- 4.11 Manuseio: Kanban alvo "Peça piloto do kit (só se o cliente pediu)" → "Primeiro kit aprovado".

**05-COLABORADORES.md (Parte 5)**
- Closer: "escolhe a peça piloto quando o cliente pede" → marca quando o cliente também aprova + nova tarefa de aprovar a primeira peça de toda O.S.
- Coordenador(a) de Fechamento de Arquivos: entra também em P24/P32/P32b; recebe a foto; **nova tarefa: aprovar a primeira peça**; estado [A CONSTRUIR].
- Coordenador(a) de Compras: "peça piloto só quando o cliente pede" → primeira peça do fornecedor/gravadora em toda O.S.
- Coordenador(a) de Gravação: nova responsabilidade (garantir que o líder de cada técnica registre a primeira peça) e evento `gravacao.primeira_peca_pronta`.
- Técnicos de gravação: "peça piloto só quando o cliente pediu" → primeira peça em toda O.S. (técnico grava, líder registra, espera aprovação).
- Dia-exemplo (5.8): passo 8 (marca do cliente só no boné; nota sobre a DD-40 "primeira compra"), passo 14 (caneta: primeira peça aprovada pelo Closer e pelo coordenador de design antes do lote), passo 16 (boné: foto pelo Supply → Fast; três aprovações; o que acontece se reprovar); "Situação da construção" ganhou a linha da primeira peça.

**A-CATALOGO-DE-SISTEMAS.md (Parte 6)**
- Champions: novo módulo "Primeira peça" [A CONSTRUIR].
- Design: nova linha "Primeira peça na O.S." [PARCIAL] com arquivo:linha.
- Supply: "Peça piloto, ficha técnica, prova de gravação [A CONSTRUIR]" → primeira peça [PARCIAL] com prova; resto [A CONSTRUIR]; nota "gravação terceirizada e sua peça piloto" ajustada.
- Fast: linha "Peça piloto… só quando o cliente pede (RN-12)" → Fast é o registro de toda primeira peça [A CONSTRUIR]; saída ao Champions com os eventos novos; nova saída ao Design; lacuna 3 reescrita.

**B-MATRIZ-DE-INTEGRACOES.md (Parte 7)**
- Fast → Champions: "peça piloto" → eventos da primeira peça; novas linhas Fast → Design, Champions → Fast (aprovação do vendedor/cliente) e Supply → Fast (`compra.primeira_peca_pronta`).
- Evento 23: `gravacao.piloto` → família da primeira peça (`gravacao.primeira_peca_pronta`, `compra.primeira_peca_pronta`, `primeira_peca.aprovada`/`reprovada`), produtor, consumidores e o que falta.

**08-BITRIX24-DE-PARA.md (Parte 8)** — funil de gravação: anotado que a etapa "Aprovação da peça piloto" é herdada pela primeira peça de toda O.S. no Fast.
**08b-N8N-AUTOMACOES.md (Parte 8-B)** — fluxo `Aprovação Peça Piloto Grupo Bitrix`: herdeiro passa a ser o registro do Fast (com Supply, Zapp e Champions), nas duas tabelas.
**00-CAPA-E-VISAO-GERAL.md (Parte 1)** — Fast: "peça piloto só quando o cliente pede — RN-12" → "registro e aprovação da primeira peça de toda O.S. — DD-39".
**anexo-FICHA-TECNICA-DESIGN-FAST.md** — camada 2 "peça piloto" → "quem aprova a primeira peça"; situação *em teste* sem "1ª peça obrigatória" (agora é de toda O.S.); §5 passo 5 reescrito (primeira peça de toda O.S., registro, aprovações, reprovação, fabricado/externa, eventos); lista de eventos do §5; §7 linha do Design corrigida (`aprovar_primeira_peca` é caixa sim/não, não texto) e nova linha do registro no Fast [A CONSTRUIR]; §9 DD-39 reescrita e DD-40 acrescentada.
**anexo-FICHAS-POR-TECNICA.md** — só a nota de abertura: novo item dizendo que "primeira peça" é a de toda O.S. e que nenhuma ficha a dispensa. Nenhuma ficha dizia que a primeira peça era opcional (busca por "opcional", "só se o cliente", "piloto" perto de "primeira peça": nada a corrigir).

## Escolhas da engenharia (não são texto do dono — conferir)
1. **"Coordenador de design"** foi lido como a **Coordenação de Fechamento de O.S. (Arte Final — hoje Matheus Santos)**, dona da O.S. Se o dono quis dizer a Coordenação de Criação, troca-se só o nome (avisado na 4.5).
2. **Caminho da foto do fornecedor/gravadora:** o Compras sobe no Supply e o Supply leva ao registro do Fast (para cumprir "registrada no Fast" também em P24/P32b).
3. **Onde cada um aprova:** vendedor e cliente pelo Champions/Zapp, coordenador de design pela foto do registro (aviso pelo Zapp). A tela exata é decisão de construção.
4. **Nomes de evento** `gravacao.primeira_peca_pronta`, `compra.primeira_peca_pronta`, `primeira_peca.aprovada`, `primeira_peca.reprovada` substituem `gravacao.piloto` e `compra.piloto` do plano de 26/11 (README:169,175).
5. **Manuseio:** o primeiro kit entra na regra porque kit e caixa são campos da O.S. (Parte 4, 4.5).

## Não aplicado (e por quê)
- **Contagem de eventos da Parte 7 (39 eventos; 22 [A CONSTRUIR])** não mudou: a primeira peça foi incluída na linha 23, que segue [A CONSTRUIR]; o Supply só tem a situação interna, sem evento.
- **Nomes de etapas do Bitrix** ("Aprovação da peça piloto", funil Studio "Aprovação | Peça Piloto", Manu 01–10 "Peça Piloto", funis 1608/1610) mantidos: são nomes reais do Bitrix; só foi anotado o herdeiro.
- **anexo-COBERTURA-DAS-FONTES.md:** a única menção é o nome do fluxo n8n — nada a corrigir.
- **09-ESTADO-REAL-E-PLANO.md (Parte 9):** sem menção; incluir a primeira peça no plano em ondas (Fast registro + Design caixa + Supply foto + Champions aprovação do cliente) fica para quem edita a Parte 9.
- **02-FONTES-DA-VERDADE.md:** sem menção; se a Parte 2 listar "dono de cada dado", o registro da primeira peça é do Fast (DD-39) — para o editor da Parte 2.
