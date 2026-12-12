# Processos do Bitrix24 por sistema: o que existe, para onde vai e como fica no promo-tarefas

Data: 12/12/2026. Quem vai ler: o dono do negócio (seções 1, 4 e 5) e o time de engenharia (todas).
Fontes: a doc do ecossistema (anexo `BITRIX24-AUTOMACOES-E-KANBANS.md`, cap. 08 DE-PARA, `PLANO-REPLICACAO-BITRIX.md`, `TAREFAS-KANBAN-CALENDARIO.md`, `AUTOMACAO-POR-ETAPA.md`), uma conferência no Bitrix24 real feita em 12/12/2026 (só leitura) e o código do `promo-tarefas` 0.15.1 (commit `04d8871`).
Regra deste relatório: o que não tem evidência está marcado **NÃO VERIFICADO**. Onde a doc já diz o destino (cap. 08, plano de replicação), este relatório segue a doc e marca as divergências.

Legenda de status do promo-tarefas (cada coluna aponta para um destes 6): `backlog` (entrada), `todo` (a fazer), `doing` (fazendo), `waiting` (aguardando; exige motivo), `done` (concluído), `cancelled` (cancelado).

---

## 1. Resumo em 10 linhas

1. **Tamanho do Bitrix:** 124 kanbans próprios (SPAs) mais Lead, Negócio, Orçamento e Fatura (128 entidades); 456 a 458 funis (a doc traz três números diferentes); 3.227 etapas; 2.366 campos; 170 processos automáticos (BizProc). A conferência de 12/12 achou as **124 SPAs** no portal e as **38 etapas-chave conferidas bateram 100%** com a doc.
2. **Automação:** 246 etapas têm robô, em 107 dos 457 funis (230 modelos com 1.620 ações e mais 20 robôs simples). Há **0 gatilhos** e 118 chamadas ao n8n, 17 delas para URL de teste. **Os 54 BizProc que os robôs mandam iniciar foram apagados**, então quase toda cadeia "um robô cria o cartão e um BizProc o preenche" para no 2º passo.
3. **Trabalho para pessoa criado por robô:** 1 tarefa ("Executar Triagem"), 2 aprovações de pagamento acima de R$ 3.000 e 1 revisão ("Confirmar o Recebimento"). O resto dos robôs move cartões, cria cartões, avisa ou chama o n8n.
4. **O que funciona hoje no Bitrix:** a telefonia (1.768 ligações desde 01/11), o lead que ela cria a cada número desconhecido (20.122 leads no total; 473 dos 474 desde 01/11), as **107 tarefas avulsas** da diretoria e das coordenações desde 01/10 e os robôs do Lead. Os kanbans das SPAs têm só cartões de teste: **são a especificação, nenhum dado migra** (DD-91).
5. **Para onde vai** (cap. 08): cadastros para o Singu; venda, pós-venda e SDR para o Champions; orçamento para o Gifts; arte e O.S. para o Design; compras para o Supply; gravação e manuseio para o Fast; recebimento, triagem, estoque e expedição para o Estoki; logística para o Loggi e o Lalamove; dinheiro, NF e crédito para o Finance; RH para o DP V3; telefone e WhatsApp para o Hello e o Zapp.
6. **Tarefas e kanbans de todos esses sistemas** usam um componente só, o `promo-tarefas` (DD-88). Cada sistema copia a versão para dentro dele. O motor de robôs por coluna (RB-218/RB-222) também é desse componente, mas **ainda não existe no código**.
7. **O que o promo-tarefas já faz:** quadros por sistema e time, colunas com nome livre e limite de cartões, e a regra "evento de outro sistema → cria tarefa", com responsável fixo, por campo ou fila do time, condição simples, prazo em horas úteis, checklist obrigatório e conclusão automática por evento.
8. **O que falta para replicar o Bitrix:** a tela principal ainda mostra 5 colunas fixas e não as do time. Também não existem robô por coluna (mover, avisar, escalar, aprovar), responsável por papel, rodízio ou alçada, mais de um quadro por time e tela de configuração.
9. **Eventos:** das 31 regras gatilho → tarefa da doc, cerca de metade usa eventos que **ainda não estão** no registro de contratos (`lead.criado`, `credito.*`, `layout.*`, `pedido.formalizado`, `recebimento.conferido`, `pedido.completo`…).
10. **Divergências doc × Bitrix:** nenhum ID da doc falta no Bitrix e nenhuma etapa conferida diverge. Faltam na doc a SPA 1366, 3 processos de lista e ~20 funis. Quatro rótulos de status estão errados ("ABANDONADA"/"CONGELADA" em SPAs que têm itens) e há 6 destinos em que a própria doc se contradiz (seção 4).

---

## 2. Mapa por sistema destino

Como ler cada quadro proposto:
- Cada etapa do Bitrix vira **uma coluna** com nome próprio, apontando para um dos 6 status. O modelo aceita várias colunas com o mesmo status (`tarefa_colunas` não tem unicidade por status, `sql/promo_tarefas_modelo.sql:303-311`). O cartão vai para a coluna pelo `coluna_id` e, sem ele, pelo status (`src/hooks/tasks/colunasPorTime.ts:74-88`).
- **Regra de tradução usada em todo o relatório:**
  - a etapa de entrada ou fila vira `backlog`/`todo`;
  - a etapa de trabalho vira `doing`;
  - aprovação, espera de terceiro e "Pendências" viram `waiting`. No Bitrix, "Pendências" costuma ser a etapa de **fracasso [F]**, mas na prática é espera, não perda;
  - a etapa de sucesso [S] vira `done`;
  - perda real ("Perdemos", "Reprovado", "Declinou") vira `cancelled`, com `motivo_cancelamento`.
- Robô do Bitrix vira uma de duas coisas:
  - uma **linha em `regras_tarefa`**, quando é "algo aconteceu em outro sistema e alguém precisa agir". Campos: `evento`, `condicao`, `responsavel` (fixo/campo/fila), `sla_horas_uteis`, `checklist_modelo`, `conclusao` (manual/por_evento/no_dono), `evento_conclusao`, `chave_negocio` (`sql/promo_tarefas_modelo.sql:317-349`);
  - uma **função de negócio do sistema dono**, quando é cálculo, número, integração externa ou trava (ex.: tiragem × 1,02, emitir NF, pagar PIX). Isso não é tarefa (`AUTOMACAO-POR-ETAPA.md` §0 item 4 e §1.3 A6).
- "Evento no registro?" diz se o evento já está em `contratos/registro.json` (39 contratos). Quando não está, a regra fica **A CONSTRUIR**.
- SLA: o que é regra do dono vem marcado (RN-16). O resto é proposta da doc (`TAREFAS-KANBAN-CALENDARIO.md` §3) ou NÃO VERIFICADO.

### 2.1 Singu V2 (cadastro de clientes, fornecedores e transportadoras; rodízio de carteira)

**Processos do Bitrix que vão para cá:**
- Cadastro de Empresas 1316 (3.415 itens);
- Fornecedores 1320 (591);
- Transportadoras 1324 (15);
- Stakeholders 1328 (1.464), que entra pelo Promo Lux (DD-46);
- BizProc de carteira: 4488 rodízio, 4490 histórico e 4738 (o contato herda o dono da empresa);
- Homologação de fornecedor (funil 1632 da 2212 e funil 826 da 1806) e Validação | Transporte 1810. Os dois têm **destino divergente**, ver seção 4.

**Etapas originais (1316):** Filtro | Seleção → Automação | CNPJá → Validação | Dados → Verificar | Duplicidade → Cadastrado | Realizado → Empresa | Já Constava no CRM → [S] / [F].

**Quadro proposto "Cadastro" (time Inteligência/Cadastro):**

| Coluna | Status | Observação |
|---|---|---|
| A cadastrar | backlog | entra pela captação (Lux) ou pela mão |
| Validar dados (CNPJá/Receita) | doing | a consulta ao CNPJá é **função** do Singu (`consultar_cnpj`, A CONSTRUIR), não coluna manual |
| Duplicidade / pendência | waiting | motivo obrigatório |
| Cadastrado | done | |
| Já existia | cancelled | motivo "duplicado" |

**Quadro proposto "Homologação de fornecedor / transportadora / motorista":** um cartão por fornecedor novo, com **checklist obrigatório** (Receita, Escavador, consulta financeira, Street View, Google, Reclame Aqui, visita presencial). Para motorista: documentos, videochamada, restrições jurídicas e financeiras, placa. Colunas: Validar (todo) → Em checagem (doing) → Risco de fraude (waiting) → Homologado (done). O plano diz exatamente isso: "a checagem de homologação … é a mesma lista de tarefa com checklist" (`PLANO-REPLICACAO-BITRIX.md` §0 item 3). **Cabe hoje** no checklist obrigatório (`sql/promo_tarefas_modelo.sql:673-697`). Quem homologa: o coordenador de compras ou o diretor comercial (DD-43). É uma regra nova, nunca exigida no Bitrix.

**Regras propostas:**

| Evento | Tarefa | Responsável | SLA | Conclusão | Evento no registro? |
|---|---|---|---|---|---|
| fornecedor novo cadastrado | "Homologar fornecedor {nome}" + checklist | fila do time Compras (o doc diz coordenador de compras) | NÃO VERIFICADO | manual (o checklist trava o fim) | **Não** (não existe `fornecedor.criado`) |
| `fornecedor.chave_pix.bloqueada` | (consumida pelo Finance, ver 2.9) | — | — | — | Sim |

**Não cabe hoje:**
- o rodízio (4488) e "o contato herda o dono" (4738): são regra de dado do Singu, não tarefa;
- o responsável por **carteira** ("vendedor dono no Singu"): o modelo só tem fixo, campo e fila (`sql/promo_tarefas_modelo.sql:331-333`, onde o comentário diz que papel, rodízio, carteira e alçada "nascem com promo-acessos e Singu");
- os 6 robôs do aplicativo removido nas SPAs de cadastro: nunca rodaram e não há o que herdar.

### 2.2 Promo Champions V2.1 (lead distribuído, negócio, pós-venda, SDR, follow-up)

**Processos:**
- Lead (fila do gestor; Singu é o dono do cadastro);
- Negócio funil 30 "Emissão | Pedido";
- Pós-venda funil 0;
- Visão 360º (funil 42 e 2054/1722);
- Item | Negócio 2054/1372;
- Follow Up 1954 (vazio);
- SDR 2010 (só modelo);
- a parte de follow-up do Orçamento (Negociação, Acompanhar), segundo o cap. 08 "Gifts monta → Champions acompanha".

**Etapas originais:**
- **Lead:** Não designado → FORNECEDORES | CATALOGAR → Clientes | Catalogar → (4 etapas "Nome", lixo de configuração, não migrar) → Processada → Convertido [S] / Cliente Potencial Sem Qualidade [F].
- **Funil 30:** Validar Dados | Emitir Pedido → Análise Cadastral | 1ª Venda → Aprovado | Financeiro → Desagrupar | Ítens [S] / Reprovado | Financeiro [F].
- **Funil 0:** Solicitação | Pós Venda → Pós Venda | Realizado | Sucesso! (**é etapa em andamento, não sucesso**) → Pendências → Negócio Fechado [S] / Cliente Declinou [F].
- **2054/1372:** Detalhamento | Ítens | Negócio → Enviar Pedido | Compras [S] / Mal sucedido [F].
- **1954:** Análise Perfil Comprador → Rastreio Redes Sociais → Pontos Conexão/Empatia → Perfil Comportamental → Levantamento Objeções → Dores do Cargo → Dores do Ramo → Cadência 01 → 02 → 03 → [S]/[F].

**Quadro proposto "Comercial" (time Comercial; colunas da `TAREFAS-KANBAN-CALENDARIO.md` §2.8):**

| Coluna | Status | Vem de |
|---|---|---|
| Leads a distribuir | backlog | Lead "Não designado" |
| Primeiro contato | todo | Lead "Clientes \| Catalogar" |
| Em atendimento | doing | Lead "Processada" |
| Completar cadastro / validar dados | doing | funil 30 "Validar Dados" |
| Aguardando crédito | waiting (motivo "Financeiro") | funil 30 "Análise Cadastral" |
| Formalizar pedido | todo | depois de "Aprovado \| Financeiro" (RN-24) |
| Follow-up de orçamento | waiting (motivo "cliente") | Orçamento "Negociação" e "Acompanhar" |
| Pós-venda | todo | funil 0 "Solicitação \| Pós Venda" |
| Pendências | waiting | funil 0 "Pendências" |
| Concluído | done | Convertido / Desagrupar / Negócio Fechado |
| Perdido / sem qualidade | cancelled | Sem Qualidade / Reprovado / Declinou |

Os passos de estudo do comprador do 1954 cabem como **checklist** da tarefa "Preparar abordagem" (RB1-A03), não como 7 colunas.

**Visão 360º (42 e 1722):** é uma **tela de consulta** do andamento do pedido, não quadro de tarefa. Não tem robôs nem itens: o funil 42 está vazio e o 1722 também. O Champions já tem `/acompanhamento-pedidos` (pela doc). A etapa "Em Transporte | Cliente" está marcada como fracasso **no Bitrix real**: é defeito, não copiar.

**Regras propostas** (números = regras da `TAREFAS-KANBAN-CALENDARIO.md` §3):

| # | Evento | Tarefa | Responsável | SLA | Conclusão | Evento no registro? |
|---|---|---|---|---|---|---|
| 3 | `lead.criado` (só ligação **de entrada** de número que o Singu não conhece; RN-06) | "Distribuir lead" | fila do gestor comercial | 1 h útil (proposta) | manual | **Não** |
| 4 | `lead.atribuido` | "Primeiro contato com {empresa}" | campo `closer_id` | **1 h útil (RN-16)** | manual | **Não** |
| 8 | `orcamento.enviado` | "Follow-up do orçamento {n}" | campo closer | 4/24/48 h por prioridade (plano-D3) | manual | **Não** |
| 10 | `credito.decidido` (reprovado) | "Crédito reprovado: negociar antecipado" | campo closer | 4 h (proposta) | manual | **Não** |
| 11 | `credito.decidido` (aprovado) | "Formalizar pedido por e-mail corporativo" | campo closer | mesmo dia (proposta) | por_evento `pedido.formalizado` | **Não** |
| 12 | `pedido.criado` com cadastro incompleto | "Completar dados de faturamento e entrega" | campo closer | 4 h (proposta) | manual | Sim (`pedido.criado`) |
| 30 | `pedido.entregue` | "Pós-venda: confirmar entrega e pedir NPS" | campo closer | 1 dia (proposta) | manual | Sim |

**Robôs do Bitrix → destino no novo:**
- **Robôs de aviso do Lead** (na hora, +1 dia e ao chefe em +3 dias): o SLA da regra cobre só o primeiro prazo. "Avisar o chefe em 3 dias" **não cabe** porque não há escalonamento (seção 3).
- **BizProc 590 "Processar Lead"** (cria a tarefa): vira a regra 3. Atenção: a doc se contradiz sobre se ele cria tarefa (seção 4).
- **4534/4836/4842** (nome "NEG-{ID}/26"): função do Champions, não tarefa.
- **4536** (copia os dados da empresa quando a entrega = o faturamento): função do Champions + Singu.
- **Robô 1688** (abre a Análise de Cadastro 2006): vira o evento `credito.solicitado` para o Finance (2.9).
- **4596/4598** (gravam o crédito e **movem** para Aprovado/Reprovado): vira `credito.decidido` + regras 10 e 11. **Mover o cartão do negócio por evento não cabe hoje** (seção 3).
- **Robô 736** (negócio ganho → cria NF, itens e planejamento): vira `pedido.criado` (no registro), que alimenta Finance, Supply, Design, Estoki e Loggi.
- **BizProc 4544/4542** (classificar o grupo do produto pelo n8n): o grupo vem do cadastro do produto no Gifts (RB3-05), não é tarefa.

**Não cabe hoje:** o escalonamento ao chefe; mover o cartão por evento; o responsável por carteira; a cadência recorrente de follow-up (4/24/48 h, aviso no 5º dia, parar no 7º): a recorrência do módulo é de calendário (`src/hooks/tasks/recorrencia.ts`), não de cadência com parada por evento (NÃO VERIFICADO se cobre).

### 2.3 Promo Gifts V4 (montagem, número e PDF do orçamento)

**Processos:** Orçamento 7 (11 etapas, 13 BizProc), até "Enviar ao cliente". O follow-up vai ao Champions (2.2). Cotações | Comercial 2018 tem destino divergente (seção 4).

**Etapas originais:** Solicitações | Orçamento → Fazendo | Orçamento → Solicitação | Layout → Revisão | Layout → Correção | Layout → Revisão PDF | Orçamento → Enviar | Orçamento | Arte | Cliente → Negociação | Valores | Prazos → Acompanhar | Follow Up → Orçamento Aprovado [S] / Infelizmente | Perdemos a Negociação [F].

**Quadro proposto "Orçamentos" (time Comercial; `AUTOMACAO-POR-ETAPA.md` §3.2):**

| Coluna | Status | Limite |
|---|---|---|
| Fila de orçamentos | backlog | — |
| Montando orçamento | doing | por pessoa, NÃO VERIFICADO |
| Aguardando layout | waiting (motivo "Design") | — |
| Revisar layout | doing | — |
| Correção de layout | waiting (motivo obrigatório da lista RB1-A05) | — |
| Revisar PDF | doing | — |
| Enviar ao cliente | todo | — |
| Enviado (passa ao Champions) | done | — |
| Perdido | cancelled (motivo: Valor, Prazo, Atendimento, Desistiu; cap. 08 §8.3 item 7) | — |

**Regras propostas:**

| Evento | Tarefa | Responsável | SLA | Conclusão | No registro? |
|---|---|---|---|---|---|
| `orcamento.criado` / solicitação do vendedor | "Montar orçamento {n}" | fila do time | 4 h ALTA / 24 h MÉDIA (vazio = MÉDIA) / 48 h BAIXA (BizProc 4852, RB2-06) | manual | `orcamento.criado` sim (mas o dono dele é o próprio Gifts, que o manda ao Champions) |
| `orcamento.pendente_aprovacao` (desconto acima da alçada, regra 7) | "Aprovar desconto — orçamento {n}" | coordenador comercial | 2 h (plano CH-81) | no_dono | **Não** |
| `layout.entregue` (regra 6) | "Revisar layout e enviar ao cliente" | campo closer | 2 h / 4 h (DD-84 pendente) | manual | **Não** |

O SLA por prioridade **cabe** como 3 regras com `condicao` `prioridade eq ALTA/MEDIA/BAIXA`, se o evento trouxer a prioridade (NÃO VERIFICADO no payload). Regra extra: o 4852 é o prazo para o orçamento **sair da fila**, não o follow-up (cap. 08 §8.3 item 6).

**Robôs → destino:**
- 486/4526/4528 (nome "ORÇ-0n/26"; o 4528 tem um bug que deixa o número vazio): função do Gifts;
- 4504 (vincula os contatos): função do Gifts/Singu;
- **522 + 4776** (cria o cartão de Artes e **um mockup por produto** na 2284): evento `layout.solicitado` → tarefas no Design (2.4);
- 4558→4508 (espelha o status da arte no orçamento): **não cabe**, ver "sincronia mãe/filha" na seção 3;
- 4530 (traz o mockup e **move** para Revisão | Layout): mover por evento não cabe;
- **1714** (envia a proposta por WhatsApp e move para Negociação): o Zapp manda a mensagem, chamado pelo Champions (cap. 08); mover não cabe;
- 490 (aprovado → negócio no funil 30): vira o pedido no Champions.

**Não cabe hoje:** a coluna "Perdido" visível no quadro principal (seção 5, item 6); mover por evento; o espelho do status da arte.

### 2.4 Promo Design V2 (criação de arte/mockup e fechamento de O.S.)

**Processos:** Artes | Criação 1114 (funis 52 Coordenação e 56 Designer), Item | Orçamento 2284 (mockup por item; vazio), Fechamento | O.S 1118, Ficha Técnica Artes/Fechamento 2042.

**Etapas originais:**
- **1114/52:** Aguardando | Fila | Criação → Fila | Criação | Layouts → Prioridades | Criação | Layout → Em Criação | Layout → Correção | Layout → Aprovação | Coordenador → Aprovado | Coordenador → Layout | Enviado | Vendedor → Layout | Aprovado | Cliente [S] / Pendências [F].
- **2284:** MOCKUP PENDENTE → EM CRIAÇÃO → AGUARDANDO APROVAÇÃO → APROVADO [S] / REPROVADO [F].
- **1118:** Solicitações → Programado / Urgente / Diário → Realizando → Correção → Aprovação | Compras → Aprovado → Finalizado [S] / Pendências [F].

**Quadro proposto "Criação" (um cartão por produto, como o 4776):**

| Coluna | Status | Limite |
|---|---|---|
| Aguardando distribuição | backlog | — |
| Fila do designer | todo | — |
| Em criação | doing | por designer (o limite pessoal de 3 do módulo se aplica, ver seção 5) |
| Correção | doing | — |
| Aprovação da coordenação | waiting (motivo "coordenação") | — |
| Enviado ao vendedor/cliente | waiting (motivo "cliente") | — |
| Aprovado pelo cliente | done | — |
| Reprovado | cancelled | — |

**Quadro proposto "Fechamento de O.S.":** Solicitações (backlog) → Programado / Diário (todo; "Urgente" vira **prioridade `urgent`**, não coluna) → Realizando (doing) → Correção (doing) → Aprovação de Compras (waiting) → Finalizado (done).

**Regras propostas:**

| # | Evento | Tarefa | Responsável | SLA | Conclusão | No registro? |
|---|---|---|---|---|---|---|
| 5 | `layout.solicitado` (um por produto; chave `{orcamento}:{item}`) | "Criar mockup — orç {n}, item {k}" | fila do time Criação (a coordenação distribui) | **8 h úteis (RN-16)** | por_evento `mockup.aprovado` (proposta) | **Não** |
| 15 | `os.aberta` | "Fechar O.S. do item {item}" | fila Arte-Final | mesmo dia útil (C2-10, a confirmar) | **por_evento `os.fechada`**, chave `os:{id}:v{ciclo}` | **Sim, os dois** |

A regra 15 **cabe inteira no modelo de hoje**: os dois eventos estão no registro e a chave de negócio está definida.

**Robôs → destino:**
- **754/764** (criam o cartão do designer só se o "Design Responsável" é do departamento Arte-Criação, por prioridade): o responsável **por departamento/papel não cabe**; a prioridade cabe em `condicao`;
- **4810** (4 h sem designer avisa a coordenação; 24 h avisa a coordenação e a diretoria): o prazo cabe, mas o **aviso em dois níveis não cabe**. Há também uma divergência: RN-16 diz 8 h úteis (seção 4);
- 1734/1786 (manda para aprovação do coordenador e devolve ao vendedor): aprovação e mover não cabem;
- 3078 (avisa o coordenador de fechamento no chat): aviso customizado não cabe; hoje só há os eventos `tarefa.*` para o Zapp;
- 4518 (quantidade × 1,02 arredondada para cima): função do Design/Supply;
- 1458 (copia o layout para a OC): vai no payload de `os.fechada`.

**Não cabe hoje:** o responsável por departamento; o aviso em dois níveis; a aprovação do coordenador como passo próprio.

### 2.5 Promo Supply V2 (cotação, ordem de compra, acompanhamento do fornecedor)

**Processos:**
- Solicitação | Revenda 2212 (132 itens);
- Ordem | Compra 2216 (27);
- Acompanhamento | Pedidos 2226 (26);
- Gestão | Compras 1186 (versão antiga; junta com a 2.0, DD-44);
- Suprimentos 1370;
- Acompanhamentos | Compras 1440;
- Ordem | Serviço 1444;
- Cotação | Compras 1998;
- Cotações | Fornecedores 2074 (destino NÃO VERIFICADO na doc);
- compras internas (DP 1566, limpeza 1388 e TI 1362, pelo SU-41).

**Etapas originais:**
- **2212/1580:** Solicitações | Compras → Reunião | Alinhamento | Comercial → Levantamento | Fornecedores → Lista | Transmissão → Cotação | Automática → Semi-automática → Ranking + Barato → Ranking + Rápido → Fornecedor | Selecionado [S] / Pendências [F].
- **2216/1596:** Ordem | Compra → Pedido | Automático → Semi-automático → Pedido Realizado | Ag. Pagamento → Pagamento Realizado → Enviar Pagamento | Fornecedor → Pagamento Validado | Fornecedor [S] / Solicitar | Cancelamento [F].
- **2226/1606:** Status Pedido | Fornecedor → Em Separação → Em Transporte | Fornecedor → Liberado para Coleta → Em Rota de Entrega → Solicitação | Transporte [S] / Pendências [F].
- **1440:** Acompanhar | Produção → Aprovação | Peça Piloto → Produção Normal / Risco de Atraso / Atrasada → Finalizado → Pagamento do restante → … → Material Liberado.

**Quadro proposto "Compras"** (um quadro que junta 2212, 2216, 2226 e 1440, na linha da DD-44):

| Coluna | Status | Observação |
|---|---|---|
| Solicitações de compra | backlog | uma por item do pedido |
| Alinhar com o comercial | todo | |
| Cotando | doing | a lista de transmissão e a cotação automática são **função** `cotar_fornecedor` (PARCIAL) |
| Escolher fornecedor | doing | os rankings mais barato e mais rápido aparecem na tela, não são colunas |
| Emitir OC | todo | |
| Aguardando pagamento (Finance) | waiting | motivo fixo "Finance" |
| Em produção no fornecedor | doing | "risco de atraso" e "atrasada" viram **cor pelo prazo**, não colunas |
| Aprovar peça piloto | waiting | |
| Liberado para coleta | done | |
| Pendências | waiting | |
| Cancelado | cancelled | |

**Regras propostas:**

| # | Evento | Tarefa | Responsável | SLA | Conclusão | No registro? |
|---|---|---|---|---|---|---|
| 16 | `pedido.criado` (item liberado) | "Cotar e comprar {item} (+2%, ou +3% em vidro e porcelana)" | fila Compras | **8 h úteis para a cotação (RN-16)** | manual (ou por_evento `compra.emitida`, mesma chave) | Sim / Sim |
| 17 | `os.fechada` | "Liberar compra do fabricado — O.S. {n}" | fila Compras | mesmo dia (C2-10) | manual | Sim |
| 2 | `pagamento.efetuado` | "Enviar comprovante ao fornecedor pelo Zapp (uma vez)" | campo comprador da OC | 4 h (proposta) | manual | Sim |
| 22 | `recebimento.conferido` com divergência / `ocorrencia.aberta` | "Comunicar OCF ao fornecedor" | campo comprador | **4 h úteis** (C5-E1-11) | manual | `ocorrencia.aberta` sim (Estoki → Supply); `recebimento.conferido` **não** |
| 19 | `compra.primeira_peca_pronta` | (a tarefa vai ao Champions e ao Design) | — | 4 h (proposta) | — | **Não** |

**Robôs → destino:**
- 2468 (fornecedor selecionado → cria a OC): função `emitir_oc` do Supply;
- **3066** (pedido realizado → 2 cartões em Contas a Pagar): o Supply **emite** `pagamento.solicitado` e a tarefa nasce no Finance (2.9);
- 3074 (pagamento validado → acompanhamento): coluna seguinte do mesmo cartão, mas mover por evento não cabe;
- **2440** (escolhe o transporte: XBZ → Lalamove; SPOT com local = transportadora → Lalamove; SPOT sem local → transportadora): vai para o **Loggi** como critério (RB-225, DIV-AU09);
- 3062/3076 (pedido e cancelamento automático na XBZ e na SPOT pelo n8n; o 3076 usa URL de teste): funções do Supply;
- 3096 e 1746 (comprovante enviado **duas vezes**): vira **uma** tarefa (regra 2; DD-43);
- BizProc 4548/4604/4518 e robô 1844 (tiragem × 1,02 com arredondamento inconsistente) e 4552/4606 (total ↔ unitário): função do Supply.

**Não cabe hoje:** mover a mesma compra pelas colunas quando chegam `pagamento.efetuado` / `coleta.realizada`; o bloqueio "não paga sem triagem" (a trava é do Finance).

### 2.6 Fast Gravações V2 (gravação por técnica e máquina, manuseio)

**Processos:**
- 20 SPAs de gravação, cada uma com um funil de Planejamento e um funil "Studio" **por máquina**: ST01–09, SVP01–05, SVR01–05, FB01–04, LC01–02, LUV01, TP01–04, HS01, PRT-01–11, SD01, mais CM01–03, SC01–02, AP01–03 e FN01–04, que existem no Bitrix mas a doc chama de "sem uso";
- Telas/Clichês 1702;
- Gestão | Manuseio 1518 (Manu 01–10; vazio);
- REQ | Materiais | Gravação 1756 (o Fast pede e o Estoki entrega);
- Ficha Técnica 1958;
- a agenda Booking de 50 máquinas.

**Etapas originais (planejamento):** Criar | Agendamento → Material | Agendado → Gravação Urgente → Gravação Diária → Em Gravação → Aprovação | Peça Piloto → Material Finalizado → Material Coletado [S] / Pendências [F]. **Manuseio:** Fila → Diário → Em Manuseio → Aprovação da Peça Piloto → Finalizado → Registro de Perdas → Liberado para Coleta → Contagem → Coletado.

**Quadro proposto "Gravação"** (um quadro só; a máquina é o `recurso_id` da tarefa, `sql/promo_tarefas_modelo.sql:379`, e não um quadro por máquina):

| Coluna | Status | Observação |
|---|---|---|
| Agendar | backlog | só o coordenador agenda (RB1-B07) |
| Agendado | todo | "Urgente" e "Diária" viram prioridade e data, não colunas |
| Em gravação | doing | |
| Aprovar peça piloto | waiting | **exige foto** (RB2-19) |
| Finalizado (aguarda coleta) | todo | |
| Coletado | done | |
| Pendências | waiting | |

**Quadro proposto "Manuseio"** (time próprio, `TAREFAS-KANBAN-CALENDARIO.md` §2.8): Fila (backlog) → Em manuseio (doing) → Aprovar peça piloto (waiting) → Contagem (doing) → Liberado para coleta (done), com o checklist de embalagem.

**Regras propostas:**

| # | Evento | Tarefa | Responsável | SLA | Conclusão | No registro? |
|---|---|---|---|---|---|---|
| 18 | `os.fechada` | "Aceitar ou devolver O.S. {n}" | coord. de Gravação (fixo) | 4 h (proposta) | no_dono | Sim |
| 25 | `triagem.ok` | "Agendar gravação (máquina e horário)" | coord. de Gravação | 1 dia (proposta) | manual | Sim |
| 26 | `gravacao.concluida` | "Manusear, embalar e montar kit — {pedido}" + checklist | fila Manuseio | 8 h (plano-D51, pendente) | manual (ou por_evento `manuseio.concluido`) | Sim / Sim (o evento é do próprio Fast: precisa sair pela outbox e voltar pela inbox, NÃO VERIFICADO) |

**Robôs → destino:**
- "Material Agendado → **espera a data** → move para Gravação Diária": o gatilho de tempo que move **não cabe**;
- "Peça piloto **sem foto volta** para Em Gravação; com foto avisa um grupo de 6 papéis": a trava de coluna por anexo e o aviso a um grupo **não cabem**. Só o checklist trava, e só a ida para `done` (`sql/promo_tarefas_modelo.sql:673-697`);
- "Atualizar Etapas" (espelha a etapa do estúdio no cartão-mãe): o modelo tem `tarefa_mae_id` (`sql/promo_tarefas_modelo.sql:389-390`), mas não sincroniza;
- "Aviso de Perdas" 4706–4724 (ajustada − perdas ≥ pedido → segue; senão para e avisa): campo numérico mais condição; é função do Fast, não tarefa;
- "Adicionar Tiragem" (+2% sem arredondar): função do Fast; diverge do Supply (seção 4).

**Não cabe hoje:** raia ou filtro por **máquina** (as raias são só por responsável, prioridade ou time, `src/hooks/tasks/quadroAvancado.ts:23`); mover por tempo; travar a coluna por foto.

### 2.7 Estoki V2 (recebimento, triagem, armazenagem, inventário, expedição)

**Processos:**
- Expedição | Entradas 1502;
- Recebimento | Estoque 2178 (recebimento 1516, triagem 1568, conserto 1570, trocas 1566, devolução 1572);
- Armazenagem 2186;
- Inventário 2194 (vazio);
- Conserto | Interno 1744 (o cap. 08 já corrigiu para Estoki);
- Trocas/Devoluções 1494 e 1404 (o título real da 1404 é "Compras | Estoque/Triagem");
- REQ | Materiais 1686;
- Expedição | Saídas 1506;
- Box 1510 (dono divergente: Estoki × Loggi);
- Estoque | Entrada 1478 e Triagem 1482, da seção "Excluir" (divergência, seção 4).

**Etapas originais:**
- **1502:** Material Trânsito | Expedição → Trânsito Diário → Remessa Recebida | Conferência → Conferida | Liberado → Enviado | Estoque / Triagem → Entregue [S] / Pendências [F].
- **2178/1516:** Remessa | Entrada → Separação | Pedidos → Pedidos | Desagrupados → Conferência → Divergência → Enviado | Triagem → Pedido | Parcial → Armazenagem [S] / Pendência [F].
- **1568:** Programada / Urgente / Diária → Em Triagem → Repescagem → Relatório Final → Desagrupar → Conserto Interno → Peças Aprovadas [S] / Reprovadas [F].
- **1506:** Material Liberado → Contagem → Agrupar Itens → Reagrupado → Seleção de Presente → Relatório Final → Impressão NF/Etiquetas → Conferência Final → Armazenado em Box → Coletado → [S] / Pendências [F].
- **2194:** Planejado → 1ª, 2ª e 3ª contagem → Divergência → Ajustado → Concluído.

**Quadros propostos** (`TAREFAS-KANBAN-CALENDARIO.md` §2.8):
- **Expedição Entrada:** A caminho (backlog) → Aceitar remessa (todo; aceite em 15 min, RN-35) → Conferindo volumes (doing) → Divergência (waiting) → Enviado à triagem (done).
- **Triagem:** Fila (backlog; "Urgente" vira prioridade) → Em triagem (doing) → Repescagem (doing) → Conserto interno (waiting) → Aprovado (done) → Reprovado: troca ou conserto (cancelled ou nova tarefa; NÃO VERIFICADO qual é melhor).
- **Expedição Saída:** Liberado (backlog) → Contagem (doing) → Agrupar pedido (doing) → Aguardando NF (waiting; **portão**: sem `nf.autorizada` não despacha) → Etiquetas e conferência final (doing) → No box (todo) → Coletado (done).
- **Inventário** (fora das 31 regras): Planejado → 1ª/2ª/3ª contagem (doing) → Divergência (waiting) → Ajuste aprovado pelo supervisor (waiting, aprovação) → Concluído.

**Regras propostas:**

| # | Evento | Tarefa | Responsável | SLA | Conclusão | No registro? |
|---|---|---|---|---|---|---|
| 21 | `coleta.realizada` | "Receber e conferir volumes da OC {n}" (herda o robô 1534 "Confirmar o Recebimento") | fila Expedição Entrada | aceite 15 min (RN-35); conferência 4 h (plano-D51, pendente) | manual | Sim |
| 23 | `recebimento.conferido` | "Triar e fazer o CQ do lote {n}" (herda o robô 2154 "Executar Triagem") | fila Triagem | 8 h (plano-D51, pendente) | manual | **Não** |
| 27 | `manuseio.concluido` | "Conferir pedido completo e separar volumes" | fila Expedição Saída | 24 h (pendente) | manual | Sim |
| 29 | `nf.autorizada` | "Despachar pedido {n}" | fila Expedição Saída | data-limite de despacho | por_evento `pedido.despachado` (proposta) | Sim / Sim (o dono do `pedido.despachado` é o Loggi) |

**Robôs → destino:**
- **1534** ("Confirmar o Recebimento" com botão "Conferido", uma das 4 automações que geram trabalho para pessoa): regra 21;
- **2154** ("Executar Triagem", a única tarefa criada por robô no CRM): regra 23. Atenção: a SPA 1478 está na seção "Excluir" (seção 4);
- 1530 (move para conferência) e 1538 (cria cartão no Recebimento): mover não cabe; 1538 vira o encadeamento por evento;
- **4578** (volumes recebidos × a caminho: faltou → segura o motorista; sobrou → não libera; bateu → "100% auditado"): trava de função do Estoki, não tarefa;
- **4618** (conferência: separada < pedido → "não lacre a caixa"): trava de função;
- 4762 (cálculo do CQ; tem um defeito que testa a repescagem 1 no lugar da 2): função;
- 4622/4752 (soma de volumes): função;
- 3282 (agrupa itens pelo n8n): função.

**Não cabe hoje:** a aprovação do supervisor no ajuste de inventário; o aceite com prazo de 15 min e o aviso em níveis.

### 2.8 Loggi Flow V2 (+ Lalamove V2) (planejamento de transporte, cotação de frete, coleta, rastreio, entrega)

**Processos:**
- Planejamentos | Log 1452 (73 itens);
- Cotações | Log 1218 (890);
- Coletas | Log 1222;
- Acompanhamentos | Log 1230;
- Entregas | Log 1234;
- Pagamentos | Log 1226 (o pagamento vai ao Finance);
- Validação | Transporte 1810 (destino divergente);
- Lalamove 1690 (16 etapas com robô; cotação travada desde 11/03/2026).

**Etapas originais:**
- **1452:** Solicitações → Levantamento de Transportadoras → Lista/Transmissão → Cotação Automática → Semi-automática → Ranking + Barato → Ranking + Rápido → Pré-Selecionada [S] / Pendências [F].
- **1222/190:** Agendamento → Solicitação → Coleta Agendada → Aguardando → Realizada → Solicitação de Pagamento → Material Recebido [S] / Pendências.
- **1230:** Recebido/Coletado → Trânsito → Normal → Risco de Atraso → Atrasado → Entregue → Finalizada.
- **1690/730:** 18 etapas, com "Pedido | Entregue" e "Pedidos | Declinados" repetidas (em andamento e final).

**Quadro proposto "Logística":**

| Coluna | Status | Observação |
|---|---|---|
| Planejar transporte | backlog | |
| Cotando frete | doing | a cotação e o ranking são **função** `cotar_frete` (ranking construído) |
| Agendar coleta | todo | |
| Aguardando coleta | waiting | |
| Em trânsito | doing | "Normal", "Risco de atraso" e "Atrasado" viram **cor pelo prazo**, não colunas |
| Entregue | done | |
| Pendências | waiting | |

O Lalamove fica dentro do Loggi como tipo de transporte. As etapas da corrida (motorista a caminho, trocar motorista, taxa de urgência) são estados da corrida no Lalamove V2, não tarefa.

**Regras propostas:**

| # | Evento | Tarefa | Responsável | SLA | Conclusão | No registro? |
|---|---|---|---|---|---|---|
| 14 | `pedido.formalizado` (a doc) ou `pedido.criado` | "Definir data-limite de despacho" | fila Logística | 1 dia (proposta) | manual | `pedido.formalizado` **não**; `pedido.criado` sim (o Loggi é destino) |
| 20 | `compra.coleta_autorizada` | "Planejar coleta (modal)" | fila Logística | 4 h (proposta) | por_evento `coleta.realizada` | **Não** / Sim |
| 27 | `manuseio.concluido` | "Programar a expedição (frete, coleta, romaneio)" | fila Logística | 24 h (pendente) | manual | Sim |
| 29 | `nf.autorizada` | "Contratar e acompanhar transporte" | fila Logística | data-limite | por_evento `pedido.entregue` | Sim / Sim |

**Robôs → destino:**
- 2268/4376/2272/2274 (buscar transportadoras, criar cartões, cotar; o 2272 pela URL de teste): função `cotar_frete`;
- 2284 (sincroniza a data-limite de despacho): dado da regra 14;
- 1110 (transporte selecionado → acompanhamento + NF + Lalamove ou coleta): vira eventos;
- 1018 (material recebido → Expedição Entradas): `coleta.realizada` (no registro, destino Estoki);
- **1488/1490/1492** (rastreio Rodonaves em laço de 2 h): vigia de rastreio do Loggi; **gatilho de agenda não cabe** no promo-tarefas;
- 4436 (comprovante de entrega pela URL de teste): função;
- 16 robôs do Lalamove e os BizProc 4492/4494/4496: funções `pedir_corrida`, `cancelar_corrida`, `trocar_motorista` e `taxa_urgencia` (CONSTRUÍDO no Lalamove V2, pela doc).

**Não cabe hoje:** mover "Em trânsito → Risco → Atrasado" pelo prazo; o gatilho por agenda.

### 2.9 Promo Finance V2 (contas a pagar, crédito, NF, cobrança, conciliação)

**Processos:**
- Análise | Cadastro 2006 (crédito; vazio);
- Contas a Pagar | Diário 1136 (86 itens), Contas a Pagar | Futuro 1878, Gestão Contas a Pagar 1946;
- Créditos | Fornecedores 1752 (dono divergente);
- régua Asaas 2268;
- Boleto 1238 (96);
- PIX 1242;
- NF | Faturamento 1474 e Simples Remessa 1470;
- Contas a Receber 1674;
- Conciliação 1432;
- Fatura 31;
- controladoria (1140, 1428, 1246, 1338, 1790, 1786, 1794, 2002; o Jurídico 1782 não tem destino);
- Pagamentos | Log 1226 e Pagamentos de TI 1280.

**Etapas originais:**
- **1136/104:** Solicitação Urgente / Diário → Automação | Validar | PIX → Autorizados → Automático / Manual → Não Realizado → Realizado → Enviar Comprovante → Arquivar Comprovante (duas vezes; a 2ª é [S]) / Pendências [F].
- **2006/1270:** Solicitação → Validação Receita → Escavador → Consulta Financeira → Crédito Aprovado [S] / Reprovado [F].
- **1474:** Solicitações → Validação → Emissão Automática / Manual → Emitida → Tipo de Pagamento → Enviar ao Cliente → Validar Recebimento → Cancelar.

**Quadros propostos** (`TAREFAS-KANBAN-CALENDARIO.md` §2.8; `AUTOMACAO-POR-ETAPA.md` §2.2):

**Contas a Pagar:**

| Coluna | Status | Observação |
|---|---|---|
| Pedidos de pagamento | backlog | vindos do `pagamento.solicitado` |
| Aguardando aprovação | waiting | quem não tem alçada só leva até aqui |
| Pagar | doing | "moveu o card, já faz o PIX": a função `pagar_pix` confere a chave validada, o titular = CNPJ, a alçada, a triagem e a OCF |
| Bloqueado: motivo | waiting | criado pela trava |
| Pago | done | fecha com `pagamento.efetuado` |

**Contas a Receber:** Analisar crédito (todo) → Cobrar sinal (todo) → Aguardando pagamento (waiting) → Recebido (done).

**Faturamento:** Faturar (todo) → Emitindo NF (doing) → NF emitida (done), com o portão para o Estoki e o Loggi.

**Regras propostas:**

| # | Evento | Tarefa | Responsável | SLA | Conclusão | No registro? |
|---|---|---|---|---|---|---|
| 1a | `pagamento.solicitado`, `valor lte 5000` | "Pagar fornecedor {f} — OC {n}, parcela {k}" | fixo: analista financeiro | aprovação **2 h úteis (RN-16)**; pagamento no vencimento (`prazo_campo`) | **por_evento `pagamento.efetuado`** | Sim / Sim |
| 1b | idem, `valor gt 5000` | idem | fixo: coordenadora financeira | idem | idem | idem |
| 24 | `triagem.ok` (fabricado) | "Pagar saldo do fabricado — OC {n}" (DD-48) | mesma alçada (2 regras) | vencimento | por_evento `pagamento.efetuado` | Sim |
| — | `fornecedor.chave_pix.bloqueada` | "Validar troca de chave PIX — {fornecedor}" | fila Contas a Pagar | NÃO VERIFICADO | por_evento `fornecedor.chave_pix.validada` | Sim / Sim |
| — | `conta_pagar.criada` / `conta_pagar.liberada` | cartão do quadro Contas a Pagar (RB-024) | — | — | — | Sim |
| 9 | `credito.solicitado` | "Analisar crédito — {cliente}" | fixo: analista de crédito | **2 h úteis (RN-16)** | no_dono | **Não** no registro do promo-tarefas (a doc diz que o evento existe no Finance) |
| 13 | `pedido.formalizado` (com crédito aprovado) | "Emitir boleto e cobrar o sinal" | fila Contas a Receber | 1 dia (proposta) | por_evento `titulo.pago` | **Não** / **Não** |
| 28 | `pedido.completo` | "Faturar e emitir NF — pedido {n}" | fila Faturamento | mesmo dia (proposta) | **por_evento `nf.autorizada`** | **Não** / Sim |
| 30 | `pedido.entregue` | "Enviar NF de venda e boleto" | fila Faturamento | 1 dia (proposta) | manual | Sim |
| 31 | `aviso.financeiro.boleto` | "Cobrar boleto {n} — {cliente}" | fila Contas a Receber + vendedor da carteira | 1 dia antes, no dia e a cada dia de atraso (DD-42) | por_evento `titulo.pago` | **Não** |

A alçada **cabe em parte**: duas regras com `condicao` `valor lte/gt 5000` e responsável fixo cobrem o valor de uma OC. **Não cabe** a soma do dia do mesmo fornecedor (DD-43), porque a condição só olha os dados do evento (`sql/promo_tarefas_modelo.sql:849-890`). Para fechar por evento, a chave de negócio tem de sair igual dos dois payloads. O registro define para `pagamento.efetuado` a chave `compra:{oc}:parcela:{k}:pagamento:{pagamento_id}`, então a regra precisa usar só `{oc}:{k}`, e isso depende de os dois eventos trazerem esses campos (NÃO VERIFICADO).

**Robôs → destino:**
- **1270/1272** (acima de R$ 3.000: aprovação com botões "Autorizado/Recusado", para o coordenador de Tecnologia e Processos; revogado pela DD-43): vira as regras 1a/1b. O **tipo "aprovação" com aprovar/recusar e motivo não existe** no modelo;
- **2028** (só manda ao n8n "pix-validar" depois da aprovação, senão **volta** à etapa anterior): trava da função `pagar_pix`;
- **4764/4766** (pedido de informação "a chave PIX é a mesma?" com print obrigatório): tarefa com anexo obrigatório; o checklist não exige anexo;
- 1276 (pagamento automático pela URL de teste), 1196/1202/1242 (emissão de boleto e de NF pelo Bling; o 1202 pela URL de teste) e 1256 (contas a receber pela URL de teste): funções do Finance;
- 1280 (pagamento realizado → atualiza a OC): `pagamento.efetuado` para o Supply;
- 4760 (natureza da operação por emitente × UF): função; tem conflito RN-18 × plano-D16 (seção 4);
- 4750 (frete = valor ÷ 4): função.

**Não cabe hoje:** a aprovação com dois botões; a alçada pela soma do dia; o anexo obrigatório (print).

### 2.10 Departamento Pessoal V3 (admissão, desligamento, férias, jornada, vales, recrutamento; acessos)

**Processos:**
- Contratação 1556 (5 fases);
- Desligamento 1560;
- Férias 1258;
- Controle | Jornada 1530;
- EPIs 1534;
- Vale Transporte 1538;
- Empréstimos 1604;
- Folha e Vales 1798, e o pedido de pagamento do DP 2068 (DIV-E04);
- Recrutamento 1550 e Banco de Talentos 1332;
- Desenvolvimento, Onboarding e Treinamento (1570, 1612, 1616) e o restante das SPAs de RH;
- listas com aprovação 19–27;
- acessos de TI pelo evento `acesso.provisionar` (as SPAs de TI ficam fora do escopo).

**Etapas originais:**
- **Contratação:** Fase 1 (cadastro, documentos, pasta no Drive) → Fase 2 (exame, contabilidade) → Fase 3 (assinatura) → Fase 4 (TI, ponto, uniformes, EPIs, kit) → Fase 5 (estação, entrega, início).
- **Férias:** Solicitação → Análise RH → Análise Coordenador → Análise Diretor → Aprovado / Reprovado.
- **Empréstimo:** Solicitação → Autorização Coordenador → RH → Gestor → Autorizado / Negado.

**Quadro proposto "DP / RH":**
- **Admissão:** Fase 1 a Fase 5 viram **5 colunas `doing`**, e cada fase leva o seu **checklist obrigatório** (os passos de cada fase), com Pendências (waiting) e Admitido (done);
- **Férias e empréstimo:** uma tarefa de **aprovação em cadeia**;
- **Atestado:** Notificação → Digitalização → Validação manual (doing) → Inconsistência (waiting) → Validado (done).

**Regras propostas:**

| Evento | Tarefa | Responsável | SLA | Conclusão | No registro? |
|---|---|---|---|---|---|
| `colaborador.criado` | "Criar acessos de {nome}" (Fase 4) | fila TI | NÃO VERIFICADO | por_evento (acesso provisionado; o evento de volta é NÃO VERIFICADO) | Sim (`colaborador.criado`, `acesso.provisionar`) |
| `colaborador.desligado` | "Revogar acessos de {nome}" | fila TI | NÃO VERIFICADO | manual | Sim |

**Robôs → destino:**
- **3 robôs "Copy SPA"** (copiam o cartão de fase em fase, 536 → 568 → 570 → 572; a Fase 5 não está na cadeia): viram colunas do mesmo cartão. Se cada fase for uma tarefa separada, "tarefa concluída cria a próxima" depende de o sistema consumir o próprio `tarefa.concluida`, que hoje só vai para o Task Gifts e o Zapp no registro (NÃO VERIFICADO);
- listas 19–27 (despesas, compra, solicitações gerais, viagem, licença: aprovação do chefe e do Diretor): **aprovação em cadeia não cabe**;
- robô "Consulta | Escavador" do Recrutamento (aplicativo removido; só depois de parecer jurídico): não herdar.

**Não cabe hoje:** a aprovação em cadeia (RH → coordenador → diretor; coordenador → RH → gestor); o responsável "chefe imediato" (por papel).

### 2.11 Entrada de canais: Hello V3, Zapp Web V2, Promo Lux, Fator X

- **Telefonia** (5 linhas Fale Fácil) → Hello V3. **Canal Aberto WhatsApp** (Linha 44, Whatcrm) → Zapp V2. **Captação** (LinkedIn, Instagram, Agente IA das SPAs 1316/1320/1324/1328 e 1816) → Promo Lux, que alimenta o Singu. **Bots** → Fator X.
- Não são quadros de tarefa. A ligação dos canais com o promo-tarefas é o evento **`lead.criado`, que não existe** (nem no registro, nem nos herdeiros; cap. 08). Hoje o Zapp e o Hello ainda criam lead **no Bitrix** [DEFEITO].
- O Zapp recebe os eventos `tarefa.*` (registro) e é o canal de todo aviso (`TAREFAS-KANBAN-CALENDARIO.md` §2.6).

### 2.12 Sem sistema (descartado ou fora do escopo)

- Negócio Distribuído | Filiais 2274 (26 itens): descartado até haver filial (DD-06/plano-D6). Os BizProc 4740–4746 seguem ativos e não devem ser herdados.
- Limpeza 1514 (funis de segunda a sábado): fora do escopo; um checklist no DP V3 é decisão do dono (DIV-E08). Compras de limpeza 1388 → Supply SU-41.
- Tecnologia e Processos (1262, 1266, 1270, 1276): fora do escopo. Pagamentos de TI 1280 → Finance; Compras de TI 1362 → Supply; 2280 → Promo Ledger, mas no Bitrix a 2280 é "Automações | Execuções" (seção 4).
- Modelagem de Concorrentes 1824 e Jurídico 1782: nenhum destino definido. Box | Manuseio 2264: destino não definido.

### 2.13 Tarefas avulsas e kanbans dos grupos "TIME | depto"

- **107 tarefas avulsas** desde 01/10, todas com responsável e prazo e muitas com checklist; quem mais delega é o Diretor e a Coordenação de Gravação. Viram tarefa `tipo = 'avulsa'` (`sql/promo_tarefas_modelo.sql:359`). **Cabe hoje.** As tarefas abertas são das poucas coisas que migram (RB-219 a RB-221).
- **3 modelos recorrentes "Comprovantes"** (parados desde 10/2024, 158 pendentes) → recorrência do módulo (`src/hooks/tasks/recorrencia.ts`).
- **Colunas próprias dos grupos**, por exemplo:
  - TIME | ARTES: Aguardando → Em andamento → Revisão Pendente → Concluída;
  - TIME | COMPRAS: Compra pendente → Materiais comprados → Gravação pendente → Aprovar Fechamento → Concluída → Pendências.
  O modelo aceita (`tarefa_colunas`), mas o quadro principal não mostra (seção 5, item 1).

---

## 3. Robôs do Bitrix que o promo-tarefas ainda não sabe fazer

**Base:** o promo-tarefas de hoje só tem **evento → criar tarefa** e **evento → concluir tarefa** (`sql/promo_tarefas_modelo.sql:944-1009`), mais o vigia de atraso que publica `tarefa.atrasada` (`sql/promo_tarefas_modelo.sql:700-812`). Não há tabela de robôs (a busca por `robos`/`robo_execucoes` no repositório volta vazia). O motor está planejado como RB-218 (motor) e RB-222 (tela) (`PLANO-REPLICACAO-BITRIX.md`, "Motor de robôs por etapa").

Contagens do Bitrix: `BITRIX24-AUTOMACOES-E-KANBANS.md` §1 e §5.11; `AUTOMACAO-POR-ETAPA.md` §1.2.

| Capacidade que falta | Quanto aparece no Bitrix | Exemplos | Cabe hoje? |
|---|---|---|---|
| **Ação ao entrar ou sair da coluna** (G1/G2) | 246 etapas com automação em 107 funis; 230 modelos com 1.620 ações + 20 robôs simples | 3066 (OC → Contas a Pagar), 2468 (cria a OC), 1810 (cria O.S. + solicitações), 522 (cria Artes) | **Não.** A coluna não tem robô |
| **Mover cartão por evento ou condição** | NÃO VERIFICADO (contagem por ação não publicada); exemplos em 6 sistemas | 4596/4598 (Aprovado/Reprovado), 4530 (Revisão Layout), 1714 (Negociação), 2154 (Peças Aprovadas), 1530 (conferência), 2028 (volta à etapa) | **Não.** Por evento, só a conclusão (`done`) com `conclusao = por_evento` |
| **Mover por tempo / esperar até data** (G5, A7) | esperas no 4810, 4852, robôs do Lead (1 dia / 3 dias), estúdios (data agendada), Rodonaves (2 h) | Material Agendado → Gravação Diária na data | **Não.** Só existe o prazo (SLA) e o aviso de atraso diário |
| **Ao criar / ao mudar campo** (G3/G4) | 13 BizProc "ao criar" + 70 "ao alterar" | 4526 (número do orçamento), 4518/4548 (+2%), 4706–4724 (perdas), 4578 (volumes) | **Não**, e na maior parte **não deve**: é função do sistema dono (cálculo e trava). A tarefa não tem campos personalizados |
| **Botão "rodar robô"** (G8) | 81 BizProc manuais (73 no CRM) | 4852 (prazo da fila, que nunca rodou), 4758 (ranking), 4492/4494/4496 (Lalamove) | **Não** |
| **Agenda (dia e hora fixos)** (G7) | 0 no Bitrix; a doc pede "toda segunda 07 h, contas da semana" | — | **Não** (o único "agendado" é o vigia de atraso) |
| **Avisar / notificar com texto próprio** (A5) | quase todo robô de aviso | robôs do Lead, 3078 (coordenador de fechamento), 4578/4618 (alerta + Abner), peça piloto (grupo de 6 papéis) | **Parcial.** Saem só os eventos padrão `tarefa.criada/atualizada/concluida/cancelada/atrasada` para o Zapp (registro) |
| **Escalar por prazo em níveis** (A12) | robôs do Lead (+1 dia → chefe +3 dias), 4810 (4 h → coordenação; 24 h → + diretoria), 4852 (responsável + diretoria) | régua da Parte 5.11 | **Não** |
| **Pedir aprovação** (aprovar/recusar com motivo, pausa e retomada; A10) | 2 aprovações vivas (1270/1272) + 1 revisão (1534) + pedido de informação 4764/4766 + listas 19–27 + cadeias de férias e empréstimo | pagamento acima da alçada; férias RH → coordenador → diretor | **Não.** Há só `conclusao = no_dono` e `waiting` com motivo; não há decisão registrada |
| **Atribuir responsável por papel, rodízio, carteira ou alçada** (A9) | 754/764 (por departamento), 4488 (rodízio), 4738 (dono da empresa), alçada R$ 5.000, "chefe imediato" nas listas | — | **Parcial.** Fixo, campo do evento ou fila (`sql/promo_tarefas_modelo.sql:331-333, 947-951`); alçada só por valor do evento |
| **Travar a coluna por condição** (A11) | foto da peça piloto, PIX só depois da aprovação (2028), volumes batendo (4578), conferência (4618) | — | **Parcial.** Só trava o checklist obrigatório (só para ir a `done`), o limite de cartões e o motivo em `waiting` |
| **Espelhar a etapa entre cartões ligados** | 4558→4508 (arte → orçamento), 10 "Atualizar Etapas" da gravação (estúdio → planejamento), Visão 360º | — | **Não.** Existe `tarefa_mae_id`, sem sincronia |
| **Criar cartão em outro quadro/sistema** (A3) | 181 chamadas "iniciar BizProc" para 54 BizProc apagados; dezenas de robôs "cria cartão na SPA x" | 736, 1810, 2454, 1110, 1018, 1500, 1538, 3278 | **Sim, se o evento existir**: a regra no sistema de destino cria a tarefa. Muitos eventos ainda faltam (seção 5, item 9) |
| **Chamar integração externa** (A6) | 118 chamadas ao n8n nos robôs (17 para URL de teste) + 21 nos BizProc | NF pelo Bling, XBZ/SPOT, Lalamove, Rodonaves, CNPJá | **Fora do escopo do promo-tarefas**: é a função de negócio do sistema dono, com as travas |

**O que já cabe hoje, sem nada novo:**
- evento → tarefa com título por modelo, condição simples (eq, neq, gt, gte, lt, lte, in, existe), responsável fixo/campo/fila, prazo por campo ou SLA em horas úteis com feriados do DP, checklist obrigatório, prioridade e campos travados;
- conclusão automática por evento com chave de negócio, e idempotência (3 travas);
- raias por responsável, prioridade ou time; limite por coluna; recorrência; tarefa avulsa.

Isso cobre: as regras 1, 2, 15, 16, 17, 18, 21, 24, 25, 26, 27, 29 e 30, quando os eventos existirem e o quadro estiver configurado; a homologação por checklist; e as tarefas avulsas.

---

## 4. Divergências: doc × Bitrix real, e a doc com ela mesma

### 4.1 Doc × Bitrix (conferência de 12/12/2026, só leitura)

| Tipo | Achado |
|---|---|
| Bate | As 124 SPAs existem; todos os IDs de SPA e de funil citados na doc existem. As **38 etapas conferidas** (Lead, Orçamento, Fatura, Negócio C0/C30/C42, 2054, 2274, 2284, 1114, 1118, 2006, 2212, 2216, 2226, 2178, 1136, 1690, 1674, 1506, 1518, 2010) batem em nome e ordem. **Os outros ~380 funis não foram conferidos** (NÃO VERIFICADO), por limite do conector |
| Falta na doc | A SPA **1366 Compras \| Gravação** (só modelo) e os processos de lista **62 Solicitação de Contratação, 64 Atualizar dados e 66 Serviço – Gravação – Serigrafia** |
| Falta na doc | Funis "Visão 360º" 1452/1208, 1478/1192, 1482/1194, 1686/1196, 1510/1202, 1998/1450 e 2074/1468; 1452/1748 Transportadora Pré-Selecionada; 1510/960 Box Manuseio Expedição; 1878/920 Impostos a Vencer; 2186/1714 e 1564; os funis Pendências/Histórico de 1218, 1222, 1226, 1230, 1234, 1238, 1284, 1296, 1502 e 1506; 1514 Sábado |
| Falta detalhe | 1246 (9 funis de custo), 1262 (5 funis por sistema), 1270 (3), 1276 (Rotina Backup), 1790 (6 funis de NF por empresa), 1886 (4), 1816, 1820 e 1404 (4 funis de trocas e devoluções) |
| Nome ou papel errado | **2280** está como "TI – Acessos", mas é "Automações \| Execuções" (categorias desativadas, 0 itens). **1466** está como "Inteligência de concorrentes", mas é "Produtos" (1 funil modelo, 0 itens). **1404** está como "Trocas/Devoluções legado", mas é "Compras \| Estoque/Triagem" |
| "Sem uso" errado | Os estúdios CM01–03 (1974), SC01–02 (1978), AP01–03 (1992) e SD01/AP01–02/FN01–04 (1988) **existem como funis** |
| Status errado | "ABANDONADA" em 1316, 1320 e 1226, que têm 3.415, 591 e 2 itens. "CONGELADA" em 1328, 2018 e 2178, que têm 1.464, 11 e 5. Os rótulos "VAZIA" (1954, 2006, 2010, 1518, 2194, 2284) se confirmam |
| Semântica não explícita | C0: "Pós Venda \| Realizado \| Sucesso!" é etapa em andamento; o sucesso é "Negócio Fechado". C42: "Em Transporte \| Cliente" é fracasso (o defeito apontado pela doc se confirma). 1136/104 e 1690/730: os nomes duplicados são uma etapa em andamento + a etapa final |
| Funil padrão | O funil 0 do Negócio (Pós Venda) existe e tem etapas, mas `crm.category.list` não o lista |

### 4.2 A doc contradiz a si mesma (afeta o destino ou a regra)

| Ponto | Uma fonte | Outra fonte | Recomendação |
|---|---|---|---|
| Homologação de fornecedor (2212/1632) | Singu V2 (extração do anexo, linhas 306, 312) | Supply V2, SU-14/SU-38, + Singu (anexo, linha 1351; cap. 08 põe o 1632 no Supply) | O dono decide; até lá, tarefa no Supply e resultado gravado no Singu |
| Validação \| Transporte 1810 | Singu V2 (anexo, linha 306) | Loggi Flow V2 (cap. 08 §8.2; anexo, linha 1464 "Loggi hoje / Singu dono") | Igual acima |
| Cotações \| Comercial 2018 | Supply V2 (anexo, linha 173) | Gifts (cap. 08 §8.2 e §8.2 antiga), "nada lá" (anexo, linha 1206) | Decisão do dono |
| Créditos \| Fornecedores 1752 | Finance (cap. 08) | "Supply hoje / Finance (RN-34)" (anexo, linha 1373) | Vale o cap. 08: Finance |
| Box 1510 | Estoki (plano-D5) | código atual no Loggi (anexo, linhas 1968, 1974) | Em aberto na doc |
| Estoque \| Entrada 1478 (robô 2154) | seção "Excluir": não herdar (anexo, linha 330) | herdeiro Estoki [PARCIAL] (anexo, linha 1087) | Herdar só a **regra** (tarefa "Executar Triagem"), não a SPA |
| BizProc 590 "Processar Lead" | cria a tarefa (anexo, linha 88) | "nenhum modelo cria tarefa" (anexo, linha 978); só 1 tarefa por robô no CRM (linha 1058) | NÃO VERIFICADO; para o herdeiro não muda nada (regra 3) |
| SLA do lead | dono: 1 h (RN-16) | Champions: 8 h (check-lead-sla) × 24 h (LeadSLAMonitor) | Vale o dono: 1 h |
| SLA do layout | dono: 8 h úteis (RN-16) | Bitrix 4810: aviso em 4 h, escala em 24 h | 8 h de prazo; os 4 h/24 h viram faixas de aviso (quando houver escalonamento) |
| Tiragem × 1,02 | arredonda para cima (4518, 4548, robô 1844) | não arredonda (4604, gravação 4630…4702); dono: +3% em vidro e porcelana | O dono confirma (anexo, linha 2037) |
| Número do orçamento | `<nº>/<AA>` a partir de 10001 (§7.2) | `ORC-AAAAMMDD-NNNN` (§7.7) | Decisão do Gifts |
| Parque de máquinas | 50 estações em 15 tipos (cap. 08) | ~45 postos (anexo, linha 1317); SVP 3 × 5; AP 4 × 3 | Conferir no chão de fábrica (cap. 08) |
| Contagem de funis | 456 (linha 9) | 457/458 (linhas 13, 946, 1050) | Irrelevante para o desenho |
| Modo fiscal | RN-18 (o vendedor escolhe) | plano-D16 (vazio = remessa + venda); DEC-04 aprovou "sempre o vendedor, obrigatório" | Vale a DEC-04 |
| Alçada de pagamento | Bitrix: > R$ 3.000, coordenador de TI | DD-43: até R$ 5.000 analista; acima, coordenadora | Vale a DD-43 |
| Duplicatas na extração | Lead, Orçamento, C30, 2284, 1114 e outros aparecem 2 a 3 vezes | — | Deduplicar: este relatório já usa uma entrada por processo |

---

## 5. Lacunas de produto no promo-tarefas para replicar o Bitrix (por impacto)

1. **O quadro principal não usa as colunas do time.** `TasksBoardMode` e `BoardColumn` desenham as 5 colunas fixas de `KANBAN_COLUMNS` (`src/components/tasks/board/TasksBoardMode.tsx:7,34-40`; `src/components/tasks/board/BoardColumn.tsx:39`; ordem fixa em `src/components/tasks/board/boardInteracao.ts:14`). A lógica de colunas por time (`src/hooks/tasks/colunasPorTime.ts`) só é usada na tela de exemplo (`src/components/tasks/exemplo/TarefasExemplo.tsx:12,69,136`). **Sem isso, nenhum quadro das seções 2.1 a 2.10 aparece como foi desenhado.**
2. **Motor de robôs por coluna (RB-218).** Gatilhos: entrar ou sair da coluna, tempo, campo, agenda e botão. Ações: mover, avisar, escalar, atribuir, aprovar e bloquear. Nada disso existe no código. É a capacidade que concentra os 246 pontos de automação do Bitrix (seção 3).
3. **Mover a tarefa por evento para uma coluna que não seja `done`.** A regra põe a tarefa nova numa coluna (`regras_tarefa.coluna_id`, `sql/promo_tarefas_modelo.sql:330`), mas não leva a tarefa existente de uma coluna para outra quando chega o 2º evento (ex.: `credito.decidido` → Aprovado/Reprovado; `pagamento.efetuado` → "Em produção").
4. **Aprovação como tipo de tarefa:** aprovar ou recusar com motivo, decisão registrada, alçada por valor e **cadeia sequencial** (RH → coordenador → diretor). Afeta o pagamento (a primeira entrega do plano, RB-008..016), férias, empréstimo, inventário, desconto e as listas 19–27.
5. **Responsável por papel, rodízio, carteira ou alçada.** Hoje só fixo, campo ou fila (`sql/promo_tarefas_modelo.sql:331-333`). Sem isso, as regras dependem de UUID fixo de pessoa (frágil: o RB/DIV-AU03 diz que o "robô aponta para o PAPEL") ou de o evento já trazer o responsável.
6. **Coluna de perda visível e motivo de perda.** `cancelled` não tem coluna no quadro (`src/hooks/tasks/colunasPorTime.ts:72,83`; o quadro principal só tem 5 status). O modelo tem `motivo_cancelamento` (`sql/promo_tarefas_modelo.sql:396`), mas não há lista fechada (ex.: Valor, Prazo, Atendimento, Desistiu).
7. **Escalonamento e avisos em níveis pela régua de prazos** (responsável → coordenador → direção). Hoje há um só prazo por tarefa e o `tarefa.atrasada` diário (`sql/promo_tarefas_modelo.sql:700-812`).
8. **Mais de um quadro por time e raia por máquina.** `quadroDoTime` devolve só o primeiro quadro ativo por nome (`src/hooks/tasks/colunasPorTime.ts:34-41`). Isso impede, por exemplo, Finance com Contas a Pagar, Contas a Receber e Faturamento no mesmo time, ou Estoki com Entrada, Triagem e Saída. As raias não têm o modo "recurso/máquina" (`src/hooks/tasks/quadroAvancado.ts:23`), embora a tarefa tenha `recurso_id`.
9. **Eventos que faltam no registro** (`contratos/registro.json`, 39 contratos): `lead.criado`, `lead.atribuido`, `orcamento.enviado`, `orcamento.pendente_aprovacao`, `layout.solicitado`, `layout.entregue`, `mockup.aprovado`, `credito.solicitado`, `credito.decidido`, `pedido.formalizado`, `pedido.completo`, `recebimento.conferido`, `compra.coleta_autorizada`, `compra.primeira_peca_pronta`, `titulo.pago`, `aviso.financeiro.boleto`, `fornecedor.criado`. Sem eles, cerca de 15 das 31 regras ficam paradas.
10. **Tela de configuração de quadros, colunas e regras.** Não há tela no código (nenhum componente lê ou grava `tarefa_quadros`/`regras_tarefa`). Pelo SQL, gravar é só do `service_role` ("por enquanto, TI", `sql/promo_tarefas_modelo.sql:1126-1128`). A doc pede que o coordenador edite, com modo ensaio e 2ª aprovação (RB-222, DEC-19).
11. **Travas de coluna além do checklist:** anexo obrigatório para entrar ou sair da coluna (foto da peça piloto, print da chave PIX) e um campo preenchido. Hoje só se trava a ida para `done` pelo checklist (`sql/promo_tarefas_modelo.sql:673-697`).
12. **O limite pessoal de 3 em "Fazendo" e os quadros de time.** `WIP_LIMITS.doing.hard = 3` (`src/hooks/tasks/workItem.types.ts:63-70`) vale também em `validarMovimento` (`src/hooks/tasks/colunasPorTime.ts:102-108`). Em quadros com várias colunas `doing` (gravação, criação, compras), é NÃO VERIFICADO como o `doingCount` é contado: por pessoa ou pelo quadro.
13. **Sincronia mãe/filha** (espelhar a etapa entre a tarefa do item e a do pedido, Visão 360º). Existe `tarefa_mae_id` (`sql/promo_tarefas_modelo.sql:389-390`), sem lógica.
14. **Gatilho por agenda e "esperar até a data"**, para contas da semana, rastreio periódico e a data de agendamento da gravação.

---

## 6. Fontes (arquivo:linhas)

**Código do promo-tarefas** (`/home/user/promo-tarefas`, v0.15.1, commit `04d8871`):
- `sql/promo_tarefas_modelo.sql:294-311`: `tarefa_quadros` e `tarefa_colunas` (6 status, `limite_cartoes`);
- `sql/promo_tarefas_modelo.sql:317-351`: `regras_tarefa` (evento, condição, responsável fixo/campo/fila, SLA em horas úteis, checklist, conclusão manual/por_evento/no_dono, `campos_travados`);
- `sql/promo_tarefas_modelo.sql:356-403`: `tarefas` (`recurso_id`, `tarefa_mae_id`, refs, `motivo_cancelamento`, `waiting` exige motivo);
- `sql/promo_tarefas_modelo.sql:482-697`: gatilhos (conclusão só por evento, checklist obrigatório);
- `sql/promo_tarefas_modelo.sql:700-812`: `tarefa.atrasada` diário;
- `sql/promo_tarefas_modelo.sql:814-1019`: condição, preenchimento de modelo e `tarefas_processar_evento` (criar/concluir);
- `sql/promo_tarefas_modelo.sql:1126-1137`: configuração só leitura para o colaborador e gravação pela TI;
- `src/hooks/tasks/colunasPorTime.ts:34-41` (`quadroDoTime` devolve 1 quadro), `:50-61` (padrão de 5 colunas), `:74-88` (distribuição; `cancelled` sem coluna), `:102-119` (movimento + limite);
- `src/hooks/tasks/workItem.types.ts:48-70`: `KANBAN_COLUMNS` (5 rótulos fixos) e `WIP_LIMITS` (Fazendo = 3);
- `src/components/tasks/board/TasksBoardMode.tsx:7,34-40`, `src/components/tasks/board/BoardColumn.tsx:39`, `src/components/tasks/board/boardInteracao.ts:14`: o quadro real usa os rótulos fixos;
- `src/components/tasks/exemplo/TarefasExemplo.tsx:12,69,136`: único uso das colunas por time;
- `src/hooks/tasks/quadroAvancado.ts:23`: raias (nenhuma, responsável, prioridade, time);
- `contratos/registro.json` (39 contratos, `atualizado_em` 2026-12-12).

**Doc do ecossistema** (`/home/user/adm01-debug/promo-ecossistema-docs/ECOSSISTEMA/`):
- `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md`:
  - §1 linhas 7-20 (totais) e §5.11 linhas 1045-1066 (robôs lidos na tela);
  - processos e robôs nas linhas 11-1100 (1ª faixa) e 1100-2145 (2ª faixa, incluindo RB1/RB2/RB3 e DIV);
  - as linhas citadas na seção 4.2 (88, 173, 306, 312, 330, 978, 1058, 1087, 1206, 1317, 1351, 1373, 1464, 1968, 1974, 2037);
- `capitulos/08-BITRIX24-DE-PARA.md:40-78` (de → para) e `:80-97` (o que não tem casa);
- `anexos/PLANO-REPLICACAO-BITRIX.md:7-19` (resumo; homologação = checklist, item 3), `:63-77` (Onda 0: RB-001..007), `:370-378` (motor de robôs RB-218/RB-222);
- `anexos/TAREFAS-KANBAN-CALENDARIO.md:296-314` (quadros por sistema) e `:316-370` (as 31 regras gatilho → tarefa e as próximas);
- `anexos/AUTOMACAO-POR-ETAPA.md:7-22` (decisão), `:36-83` (gatilhos G1–G8, ações A1–A13, funções de negócio).

**Conferência no Bitrix24 real:** relatório de 12/12/2026, só leitura (`crm.type.list`, `crm.category.list`, `crm.status.list`, `crm.item.list` com `limit=1`, `lists.get`). Ela é a fonte das 124 SPAs, da lista de funis, das 38 etapas conferidas, das contagens de itens e das seções 4.1/5a–d. Rascunhos dos batches: (arquivo de trabalho da sessão, não versionado) e (arquivo de trabalho da sessão, não versionado).
