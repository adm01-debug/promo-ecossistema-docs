# E13 — Robôs, travas e tarefas por passo da jornada (extração dos anexos)

> Extração de 06/12/2026, só leitura de dois insumos: `capitulos/anexo-AUTOMACAO-POR-ETAPA.md` (631 linhas) e `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md` (407 linhas). Os passos seguem o índice em `capitulos/03-JORNADA-DO-PEDIDO.md:63-100`. Nenhum repositório nem banco foi consultado: os estados e as evidências (arquivo:linha) são **os que os anexos dão**. Onde o anexo não diz, aparece **NÃO VERIFICADO**.

## Como ler

- **Tabela 1 (robôs e travas):** uma linha por coluna de quadro cujo robô o anexo marca neste passo. "Quem": **AUTO** (100 % automático), **GENTE** (decisão humana; o robô prepara e cobra), **FÍSICO** (ato no chão, registrado com bipe ou clique) (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:303`). "Bitrix" = BizProc ou robô de etapa de origem. "Robô" = estado do robô no sistema herdeiro, com a evidência do anexo.
  - Linhas que começam com **(trava)** = trava que nunca é pulada e que toca o passo, com o estado no código da §2.4 do anexo (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:279-297`). Trava sem linha na §2.4 = **estado NÃO VERIFICADO**.
  - Linhas que começam com **(função)** = função de negócio do catálogo A6 (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:69-82`) que o robô do passo chama.
  - Linhas que começam com **(ligação)** = item que o anexo marca em outro passo ou sem passo, mas que age sobre este; não entra na contagem.
  - "**ligação inferida**" = o anexo não liga a trava a este passo; a ligação foi feita por esta extração porque o robô do passo faz o tipo de ação que a trava protege (ex.: mensagem ao cliente).
- **Tabela 2 (tarefas):** regra gatilho → tarefa (número 1–31 da §3 do anexo de tarefas), itens da fila 32–41 (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:356-367`) e tarefas citadas só no quadro do time (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:300-312`). Linhas que começam com **(…)** são contexto (calendário, inventário) e não entram na contagem.
- **Robô de faixa:** quando o anexo marca uma coluna com faixa de passos (ex.: "P19–P33"), a linha aparece em todos os passos da faixa, com a marca "faixa".
- **"No Zapp?":** regra geral do anexo de tarefas — toda tarefa de sistema dono aparece também em "Minhas tarefas" do **Zapp Web V2**, como cópia editável sincronizada nos dois sentidos, e o sistema dono vence em conflito (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:10`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:23`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:29`); avisos saem sempre pelo Zapp, pela régua de prazos (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:32`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:285-287`). Hoje a cópia dos sistemas no Zapp está **[A CONSTRUIR]** e o aviso a cada minuto **[CONSTRUÍDO]** (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:539`). Em toda tarefa criada por regra o Zapp **não muda** prazo, tipo, ids universais, regra de origem nem valor (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:264`); responsável só é reatribuído por coordenador do time no DP V3 (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:265`); valor e dados de fornecedor de tarefa do Financeiro só aparecem para quem é do Financeiro (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:274`). Abaixo, a coluna só diz o que é **específico** da tarefa.

**Códigos usados (para não deixar código "D" solto):**

| Código aqui | O que é | Fonte |
|---|---|---|
| trava-T1 … trava-T9 | Checagens do "mover para Pagar" no Finance | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:185-206` |
| trava-D1 … trava-D14 | Travas de **dinheiro** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:210-227` |
| trava-F1 … trava-F10 | Travas **fiscais (NF)** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:229-242` |
| trava-C1 … trava-C6 | Travas de **cancelamento** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:244-253` |
| trava-K1 … trava-K7 | Travas de **dados de cliente e mensagens** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:255-265` |
| trava-O1 … trava-O7 | Travas de **operação física** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:267-277` |
| RPF A1…A12, B1…B7, C3 | Regras de `validacao/REGRAS-PAGAMENTO-FORNECEDOR.md` citadas como fonte das travas | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:206` |
| plano-D1, plano-D16, plano-D18, plano-D19, plano-D24 | Decisões do plano citadas nos anexos sem o prefixo "plano-" | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:214`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:235`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:277`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:292` |
| "divergência n do BX-B2" | Divergências 1 a 8 de `validacao/BX-B2.md` (linhas 337–344), citadas no anexo com a letra D e o número da divergência | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:312`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:322`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:361`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:456`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:474`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:235`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:277` |
| #n | Evento da malha (Parte 7 §3) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:303` |

---

## P01 — Achar e cadastrar a empresa (Lux → Singu)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Singu V2 · Cadastro e homologação · Entrada | Recebe do Lux (`empresa.icp_captada` #2), do site e manual. Quem: AUTO · Bitrix: funis "Filtro \| Seleção" · Robô: **[A CONSTRUIR]**. **Divergência de nome de evento:** a jornada chama este evento de `empresa.icp_encontrada` (`capitulos/03-JORNADA-DO-PEDIDO.md:147`) | trava-K1 (linha abaixo) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:511` |
| Singu V2 · Cadastro e homologação · Consulta CNPJ | `consultar_cnpj` (Receita/CNPJá/Sintegra); o nome e o "Sobre" nossos não são sobrescritos. Quem: AUTO · Bitrix: 4482/4484/4486, "Automação \| CNPJá" · Robô: **[A CONSTRUIR]** | trava-K1 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:512` |
| Singu V2 · Cadastro e homologação · Verificar duplicidade | Procura pelo CNPJ com e sem pontuação, nome no CRM e razão social; achou → só completa. Quem: AUTO · Bitrix: "Verificar \| Duplicidade" · Robô: **[A CONSTRUIR]** (sem índice único; 221 CNPJs repetidos) | trava-K1 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:513` |
| Singu V2 · Cadastro e homologação · Cadastrado / Já existia / Pendência | Contato novo herda o dono da empresa; emite `empresa.criada`/`cliente.atualizado` (#3). Quem: AUTO · Bitrix: 4738, 4490 · Robô: **[A CONSTRUIR]** (Singu sem outbox, V4-14). Faixa P01–P02 | trava-K1 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:516` |
| (função) `consultar_cnpj` · Singu | Nenhuma função chama CNPJá/BrasilAPI (BX-B3 §3) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:80` |
| (trava) trava-K1 · dados de cliente | Cadastro é do Singu: robô de outro sistema não grava cliente/fornecedor, pede por evento; CNPJ gravado nunca é sobrescrito (divergência vai para revisão). Fonte: DD-03, P01 | **[A CONSTRUIR]**: sem índice único de CNPJ no Singu (`src/pages/cadastro/EmpresaForm.tsx:17`; 221 CNPJs repetidos) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:259`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:293` |
| (trava) trava-K4 · dados de cliente | Só dado profissional; nenhum robô exporta, baixa ou manda lista de contatos (LGPD; regra "nenhuma informação sai do sistema"). Ligação inferida (P01 capta contatos) | estado NÃO VERIFICADO (fora da §2.4) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:262` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos: nenhuma das 31 regras nem da fila 32–41 cai em P01; o Singu não tem quadro de tarefas na lista de times (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:12-23`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:300-312`) | — | — | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:320-352` |

## P02 — Distribuir carteira (Singu)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Singu V2 · Cadastro e homologação · Cadastrado / Já existia / Pendência | Contato novo herda o dono da empresa; `empresa.criada`/`cliente.atualizado` (#3). Quem: AUTO · Bitrix: 4738, 4490 · Robô: **[A CONSTRUIR]**. Faixa P01–P02 | trava-K2 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:516` |
| Singu V2 · Carteira · Prospect → Em rodízio → Na carteira, protegida → Proteção vencendo → Ex-cliente / volta ao rodízio | Em rodízio: `rotacionar_carteira` **[CONSTRUÍDO, SEM TESTE]**. Proteção vencendo: avisos a 90, 60, 30 e 15 dias pelo Zapp; teto de 100 por semana — **[A CONSTRUIR]** (malha #40). Ex-cliente / volta ao rodízio: AUTO no vencimento; GENTE só em disputa (plano-D39). Histórico da carteira **[CONSTRUÍDO, SEM TESTE]** (`src/hooks/useCarteira.ts:140`). Bitrix: 4488, 4490, 4738. Anexo marca P02/P45 (escrito em texto, uma linha no catálogo) | trava-K2 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:518` |
| (função) `rotacionar_carteira` · Singu | `Singu_V2/supabase/migrations/20260924181919_rodizio_bloco2_motor.sql:213` | **[CONSTRUÍDO, SEM TESTE]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:81` |
| (trava) trava-K2 · dados de cliente | Dono da carteira só muda pelo rodízio e pelas regras da carteira; robô não troca vendedor. Fonte: DD-41, RN-19 | estado NÃO VERIFICADO (fora da §2.4) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:260` |
| (ligação) DP V3 · Desligamento · Solicitado | `colaborador.desligado` → transferir carteira (RN-19); listado em "Itens sem passo" | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:527` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos para P02: a regra da fila sobre carteira (`singu.carteira.transferida` + avisos 90/60/30/15) o anexo liga a P45 (listada na seção P45 deste arquivo) | — | — | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:359` |

## P03 — Prospectar

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| nada nos anexos: nenhuma coluna de quadro é marcada P03; P03 só aparece na fase agregada "Lead e orçamento P03–P13" da estimativa de toques (16 → 5) | — | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:556` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos | — | — | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:320-352` |

## P04 — Lead

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Leads · Novo (fila do gestor) | Ao receber `lead.criado` (#1, só ligação **de entrada** de número que o Singu não conhece): cria o cartão e a tarefa "Distribuir lead" ao coordenador comercial, prazo 1 h útil (regra 3). Quem: GENTE (distribui, RN-06) · Bitrix: 590; robôs de aviso do Lead · Robô: **[A CONSTRUIR]**: `lead.criado` tem 0 ocorrências em Zapp, Hello, Champions e Singu (BX-B3 §3). Faixa P04–P05 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:307`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:311` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 3** (P04/P05): Site, Hello ou Zapp → `lead.criado` (Singu deduplica) → **"Distribuir lead"**. Prazo: proposta 1 h útil. Estado: **[A CONSTRUIR]** (`lead.criado` não aparece em lugar nenhum: BX-B3 §3) | Coordenador comercial (fila única, RN-06) | Promo Champions V2.1 (quadro Comercial) | Sim (cópia); aviso pela régua | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:324`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:14`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:308` |

## P05 — Primeiro contato

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Leads · Novo (fila do gestor) | Igual a P04 (faixa P04–P05). Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:311` |
| Champions V2.1 · Leads · Atribuído | Ao entrar: tarefa "Primeiro contato" ao closer, 1 h útil; vencido → coordenador; 10º dia → alerta; 15º dia → volta à fila. Quem: AUTO · Bitrix: robôs de aviso (1 dia / chefe em 3 dias; vale a RN-16/RN-20, divergência 2 do BX-B2) · Robô: **[PARCIAL]**: `src/components/analytics/LeadSLAMonitor.tsx:40` (padrão 24 h, não 1 h) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:312` |
| Champions V2.1 · Leads · Em contato | Ao mudar o campo "qualificado": move para Convertido ou Descartado. Quem: GENTE · Robô: **[A CONSTRUIR]**. Faixa P05–P06 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:313` |
| Champions V2.1 · Leads · Descartado | Motivo obrigatório; ligação de saída para fornecedor/transportadora nunca vira lead. Quem: AUTO · Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:315` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 3** (P04/P05): "Distribuir lead" — ver linha completa em P04. **[A CONSTRUIR]** | Coordenador comercial (RN-06) | Champions | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:324` |
| **Regra 4** (P05): Champions → `lead.atribuido` → **"Primeiro contato com {empresa}"**. Prazo **1 h útil** (RN-16). Estado: **[PARCIAL]**: monitor de prazo com padrão de 24 h (`Promo_Champions_V2.1/src/components/analytics/LeadSLAMonitor.tsx:40`), não 1 h; sem evento | Closer atribuído | Champions (Comercial) | Sim (cópia); vencido → coordenador pela régua | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:325` |

## P06 — Oportunidade

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Leads · Em contato | Ao mudar "qualificado": move para Convertido ou Descartado. Quem: GENTE · Robô: **[A CONSTRUIR]**. Faixa P05–P06 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:313` |
| Champions V2.1 · Leads · Convertido | Ao entrar: cria a oportunidade no Funil; registra interação no Singu (DD-45). Quem: AUTO · Bitrix: conversão do Lead · Robô: **[A CONSTRUIR]** (#35/#36 sem saída ao Singu) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:314` |
| Champions V2.1 · Funil de vendas · Oportunidade | Ao criar: dados da empresa e dono da carteira vindos do Singu. Quem: AUTO · Bitrix: 4534, 4536 · Robô: **[A CONSTRUIR]** (endereço/razão/IE no pedido: 0 ocorrências) | trava-K1, trava-K2 (ligação inferida: o robô lê cliente e dono da carteira do Singu) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:317`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:321` |
| (trava) trava-K1 · dados de cliente | Robô de outro sistema não grava cliente, pede por evento. Ligação inferida | **[A CONSTRUIR]** (`EmpresaForm.tsx:17`) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:259`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:293` |
| (trava) trava-K2 · dados de cliente | Robô não troca vendedor. Ligação inferida | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:260` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos | — | — | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:320-352` |

## P07 — Montar orçamento (Gifts)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Funil de vendas · Orçamento em montagem (Gifts) | Prazo de montagem por prioridade (ALTA 4 h, MÉDIA 24 h, BAIXA 48 h); vencido → responsável + direção. Quem: GENTE (monta) · Bitrix: 4852 (escrito e desligado) · Robô: **[A CONSTRUIR]**; o prazo depende de decisão do dono (divergência 7 do BX-B2: 4/24/48 h é do follow-up, não da montagem) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:322` |
| Gifts V4 · Orçamentos · Solicitações | Ao criar: número `ORC-AAAAMMDD-NNNN`; contato vinculado; prazo de montagem (R-06). Quem: AUTO · Bitrix: 4526/4528, 4504, 4852 · Robô: **[CONSTRUÍDO]** número (`supabase/migrations/20251214194907_…sql:123`) e contato (um por orçamento); prazo **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:343`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:347` |
| Gifts V4 · Orçamentos · Fazendo | Desconto acima da alçada → bloqueia o envio e cria "Aprovar desconto" ao coordenador comercial, 2 h (regra 7). Quem: GENTE · Robô: **[PARCIAL]**: tabela `discount_approval_requests` e status em `QuoteBuilderSummaryColumn.tsx:56`; evento e tarefa não existem | — (alçada de desconto é do coordenador comercial; não está no catálogo de travas) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:348` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 7** (P07): Gifts → `orcamento.pendente_aprovacao` (desconto acima da alçada) → **"Aprovar desconto — orçamento {n}"** (`conclusao = no_dono`). Prazo 2 h úteis (plano CH-81). Estado: **[PARCIAL]**: status existe no Gifts (`Promo_Gifts_V4/src/components/quotes/QuoteBuilderSummaryColumn.tsx:56`); evento e tarefa não existem | Coordenador comercial | Champions ou Gifts (o anexo dá os dois como "onde se faz") | Sim, mas a **aprovação fica travada** no Zapp ("Abrir no sistema") | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:328`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:260` |

## P08 — Layout

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Gifts V4 · Orçamentos · Solicitação de layout | `layout.solicitado` (#5): Design cria **um cartão de mockup por item**, responsável Coord. de Criação. Quem: AUTO · Bitrix: 4776, robô 522 · Robô: **[A CONSTRUIR]** (BX-B2 #25) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:349` |
| Design V2 · Criação · Aguardando fila | Sem briefing → devolve ao vendedor com tarefa; 4 h sem designer → alerta à coordenação; prazo 8 h úteis (RN-16). Quem: AUTO · Bitrix: 4810 (4 h/24 h corridas → vale 8 h úteis, divergência 1 do BX-B2), robôs 754/764, 1734, 756 · Robô: **[A CONSTRUIR]**: Design sem quadro e sem nenhum `sla` em `src/` (BX-B2 #26) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:357`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:361` |
| Design V2 · Criação · Fila / prioridades | Distribui por rodízio entre designers livres ou a coordenação escolhe. Quem: GENTE (coordenação) · Bitrix: 754/764 · Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:362` |
| Design V2 · Criação · Em criação | Prazo do cartão; 2 h antes do fim → designer; vencido → coordenação. Quem: AUTO · Bitrix: 4810 · Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:363` |
| Design V2 · Criação · Aprovação coordenador | Tarefa "Revisão de layout" à Coord. de Criação. Quem: GENTE · Bitrix: robô da 1114 (19 tarefas abertas) · Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:364` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 5** (P08): Gifts ou Champions → `layout.solicitado` → **"Criar layout/mockup — orçamento {n}"** (um por produto, BX 4776). Prazo **8 h úteis** (RN-16). Estado: **[A CONSTRUIR]** (malha #5; prazo de layout sem resultado no Design: BX-B2 #26; o Design não tem quadro) | Heloisa Santos (Coord. de Criação) distribui → Designer | Promo Design V2 (quadro Criação) | Sim (cópia); 4 h sem designer → alerta à coordenação | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:326`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:17`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:309` |
| Fila 32–41: "Revisão de Layout" (robô da SPA 1114) — sem número de regra, sem evento definido | NÃO VERIFICADO (o robô de `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:364` dá a Coord. de Criação) | Design (inferido) | NÃO VERIFICADO | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:365` |

## P09 — Mockup

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Gifts V4 · Orçamentos · Revisão de layout | Volta sozinho quando **todos** os mockups do orçamento estão aprovados internamente; copia o mockup. Quem: AUTO · Bitrix: 4530, 4508, 4558 · Robô: **[PARCIAL]** (BX-B2 #20) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:350` |
| Gifts V4 · Orçamentos · Correção de layout | Motivo obrigatório → cartão do item volta ao Design. Quem: GENTE · Bitrix: 4530 (limpa motivo) · Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:351` |
| Design V2 · Criação · Enviado ao vendedor | `layout.entregue` → Gifts volta o orçamento; tarefa ao closer (regra 6). Quem: AUTO · Bitrix: 1786, 4530 · Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:365` |
| Design V2 · Criação · Aprovado pelo cliente | Link público grava a aprovação e emite `mockup.aprovado` (#6). Quem: AUTO · Robô: **[PARCIAL]**: `src/features/mockup/pages/ClientApprovalPage.tsx:6` grava e não avisa ninguém | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:366` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 6** (P09): Design → `layout.entregue` → **"Revisar layout e enviar ao cliente"**. Prazo: revisão da coordenação 2 h / dúvida do executivo 4 h (DD-84, pendente). Estado: **[A CONSTRUIR]**: evento inexistente; `mockup.aprovado` **[PARCIAL]**, grava o token sem avisar ninguém (`Promo_Design_V2/src/features/mockup/pages/ClientApprovalPage.tsx:6`) | Closer do orçamento | Champions (Comercial) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:327` |

## P10 — Proposta pronta

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Gifts V4 · Orçamentos · Revisão PDF | Gera o PDF da proposta (ação A13 "gerar documento"). Quem: GENTE (confere) · Bitrix: modelo de documento · Robô: **[DEFEITO]** proposta pronta (P10, Parte 3) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:352`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:67` |
| Gifts V4 · Orçamentos · Enviar | `orcamento.criado`/`orcamento.enviado` ao Champions com itens; envio ao cliente pelo Zapp. Quem: AUTO · Bitrix: robô 1714 · Robô: **[DEFEITO]**: `quote-sync-promo-champions/index.ts:16` aponta para o banco antigo (malha #4). Faixa P10–P11 | trava-K3 (ligação inferida: mensagem ao cliente) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:353` |
| (trava) trava-K3 · mensagens | Mensagem a cliente só pelo Zapp, com modelo aprovado, na janela de horário, respeitando opt-out (RN-17, malha #41). Ligação inferida | **[A CONSTRUIR]**: gateway de mensagens do Zapp 0 de 102 etapas (malha #34) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:261`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:294` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos | — | — | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:320-352` |

## P11 — Enviar proposta

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Gifts V4 · Orçamentos · Enviar | Igual a P10 (faixa P10–P11). Robô: **[DEFEITO]** (malha #4) | trava-K3 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:353` |
| Champions V2.1 · Funil de vendas · Proposta enviada | Ao receber `orcamento.enviado` (#7): inicia a cadência de follow-up 4 h / 24 h / 48 h; aviso no 5º dia; para no 7º (RN-05). Quem: AUTO · Bitrix: 4852, robô 1714 · Robô: **[PARCIAL]**: `src/components/cadences/quote/EnrollQuoteCadenceDialog.tsx:30`. Faixa P11–P12 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:323` |
| (trava) trava-K3 · mensagens | Ver P10. Ligação inferida | **[A CONSTRUIR]** (malha #34) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:261`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:294` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos (a regra 8 do follow-up é marcada P12) | — | — | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:329` |

## P12 — Follow-up

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Funil de vendas · Proposta enviada | Cadência 4 h / 24 h / 48 h; aviso no 5º dia; para no 7º (RN-05). Robô: **[PARCIAL]** (`EnrollQuoteCadenceDialog.tsx:30`). Faixa P11–P12 | trava-K3 (inferida, se a cadência mandar mensagem ao cliente) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:323` |
| Champions V2.1 · Funil de vendas · Negociação | Parado 3 dias úteis → tarefa ao closer (regra de inatividade). Quem: GENTE · Robô: **[CONSTRUÍDO]** para o gatilho (`stage_inactivity_rules` + `useInactiveDeals.test.tsx`) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:324` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 8** (P12): Champions → `orcamento.enviado` → **"Follow-up do orçamento {n}"**, recorrente: 4 h, 24 h e 48 h conforme a prioridade; aviso no 5º dia; para no 7º (RN-05). Prazo 4 h / 24 h / 48 h (plano-D3). Estado: **[PARCIAL]**: cadência `quote_followup` (`Promo_Champions_V2.1/src/components/cadences/quote/EnrollQuoteCadenceDialog.tsx:30`); o 4852 do Bitrix nunca é disparado (BX-B2) | Closer | Champions (Comercial) | Sim (cópia); aviso no 5º dia | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:329` |

## P13 — Aprovação do cliente

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Funil de vendas · Aprovado pelo cliente | Ao receber `orcamento.aprovado` (#8): cria o pedido no quadro Pedido, número `NEG`, nº do orçamento. Quem: AUTO · Bitrix: robô 490, 4836–4842 · Robô: **[PARCIAL]**: numeração **[CONSTRUÍDO]** (`supabase/migrations/20260706160203_…sql:225`); #8 só por clique do vendedor. Faixa P13–P14 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:325` |
| Champions V2.1 · Funil de vendas · Perdido | Motivo obrigatório; empresa volta à carteira do Singu. Quem: GENTE · Bitrix: etapa [F] · Robô: **[PARCIAL]** (motivo de perda no funil, `PipelineBoard.tsx`) | trava-K2 (ligação inferida: volta à carteira) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:326` |
| (trava) trava-K2 · dados de cliente | Robô não troca vendedor; carteira só muda pelo rodízio. Ligação inferida | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:260` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos | — | — | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:320-352` |

## P14 — Converter em pedido

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Funil de vendas · Aprovado pelo cliente | Cria o pedido no quadro Pedido (número `NEG`). Robô: **[PARCIAL]** (numeração **[CONSTRUÍDO]** em `20260706160203_…sql:225`; #8 só por clique). Faixa P13–P14 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:325` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos | — | — | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:320-352` |

## P15 — Validar cadastro

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Validar dados | Cadastro incompleto → tarefa "Completar dados (Singu)" 4 h (regra 12); completo → avança. Quem: AUTO · Bitrix: 4536, 4538 · Robô: **[A CONSTRUIR]** | trava-K1 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:328`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:332` |
| Singu V2 · Cadastro e homologação · Consulta CNPJ | `consultar_cnpj` (Receita/CNPJá/Sintegra). Robô: **[A CONSTRUIR]**. Anexo marca P01 e P15 | trava-K1 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:512` |
| (função) `consultar_cnpj` · Singu | Nenhuma função chama CNPJá/BrasilAPI | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:80` |
| (trava) trava-K1 · dados de cliente | Dado corrigido só no Singu; robô de outro sistema pede por evento. Ligação inferida para P15 | **[A CONSTRUIR]** (`EmpresaForm.tsx:17`) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:259`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:293` |
| (trava) trava-F6 · fiscal | Cadastro do cliente completo vindo do Singu; entrega em outro CNPJ usa o endereço desse CNPJ (R-15). Ligação inferida (a trava age na emissão, P36) | **[A CONSTRUIR]** (F1–F10) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:238`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 12** (P15): Champions → `pedido.criado` com cadastro incompleto → **"Completar dados de faturamento e entrega (Singu)"**. Prazo: proposta 4 h úteis. Estado: **[A CONSTRUIR]**: o pedido não tem endereço de entrega (BX-B2 #28) | Closer | Champions (Comercial) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:333` |

## P16 — Crédito

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Crédito | 1ª venda ou restrição → `credito.solicitado` (#10); ao receber `credito.decidido` (#11) move sozinho. Quem: AUTO (decisão no Finance) · Bitrix: robô 1688, 4596/4598 · Robô: **[CONSTRUÍDO]** ida / **[CONSTRUÍDO, SEM TESTE]** volta (`Promo_Finance_V2/src/hooks/useAnalisesCredito.ts:35`) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:333` |
| Champions V2.1 · Pedido · Reprovado financeiro | Tarefa "negociar pagamento antecipado" (regra 10). Quem: GENTE · Bitrix: 4598 · Robô: **[A CONSTRUIR]** (reprovado sem fluxo) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:334` |
| Finance V2 · Contas a Receber · Análise de crédito | `credito.solicitado` → tarefa 2 h úteis à analista de crédito; decisão → `credito.decidido`. Quem: GENTE · Bitrix: robô 1688, 4596/4598 · Robô: **[PARCIAL]** (fila `/credito` existe; tarefa com prazo não) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:484`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:488` |
| (ligação) Finance V2 · Contas a Receber · Inadimplente | Robô marcado P40: tarefa de cobrança e **bloqueia novo crédito** | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:491` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 9** (P16): Champions → `credito.solicitado` → **"Analisar crédito — {cliente}"** (`conclusao = no_dono`). Prazo **2 h úteis** (RN-16). Estado: **[PARCIAL]**: evento **[CONSTRUÍDO]** e fila `/credito` existe (`Promo_Finance_V2/src/hooks/useAnalisesCredito.ts:35`); falta a fila virar tarefa com prazo de 2 h e cópia no Zapp | Larissa Silva (Analista de crédito) | Promo Finance V2 (quadro Contas a Receber) | Sim, mas **aprovar/reprovar crédito e mudar limite ficam travados** (RN-07..RN-10; só no Finance `/credito`) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:330`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:259`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:303` |
| **Regra 10** (P16): Finance → `credito.decidido` (reprovado) → **"Crédito reprovado: negociar pagamento antecipado"**. Prazo: proposta 4 h úteis. Estado: **[CONSTRUÍDO, SEM TESTE]** para o evento (malha #11); o caso "reprovado" não tem fluxo | Closer | Champions (Comercial) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:331` |

## P17 — Formalizar com o cliente

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Aguardando formalização | Tarefa "formalizar por e-mail corporativo" (regra 11); "pode fechar" no WhatsApp gera só a tarefa (trava-K7). Quem: GENTE (confirma com o e-mail) · Robô: **[A CONSTRUIR]** | trava-K7 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:335` |
| Zapp Web V2 · (peça) "Pode fechar" no WhatsApp | `zapp.aceite.intencao` → tarefa ao closer pedir o e-mail de formalização (trava-K7). Quem: AUTO · Robô: **[A CONSTRUIR]**. A tabela do Zapp não tem coluna de passo; ligado a P17 pela trava-K7 e por `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:335` | trava-K7 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:534`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:541` |
| (trava) trava-K7 · dados de cliente e mensagens | Robô não formaliza pelo cliente: "pode fechar" no WhatsApp não é formalização (RN-24) | estado NÃO VERIFICADO (fora da §2.4) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:265` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 11** (P17): Finance → `credito.decidido` (aprovado) → **"Formalizar pedido por e-mail corporativo do contato"** (RN-24). Prazo: proposta mesmo dia útil. Estado: **[A CONSTRUIR]** (P17) | Closer | Champions (Comercial) | Sim (cópia); o robô do Zapp (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:541`) também cria a tarefa a partir da conversa | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:332` |

## P18 — Separar itens

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Formalizado | `pedido.formalizado` (#9) → Finance cobra o sinal (regra 13), Loggi data-limite (14), Design O.S. por item (15), Supply compra por item (16); o grupo do item define o caminho (FABRICADO-PERSONALIZADO / FABRICADO-LISO / PRONTA ENTREGA-LISO); tiragem +2 % (+3 % vidro/porcelana). Quem: AUTO · Bitrix: robôs 736, 1810; 4542/4544; 4518/4548 · Robô: **[PARCIAL]**: só o Supply recebe, 1 evento por item, sem valor (malha #9); grupo e +2 % **[A CONSTRUIR]** (BX-B2 #24, #29). Faixa P18–P21 | trava-F5 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:336` |
| (trava) trava-F5 · fiscal | Quantidade e valor da NF = os do pedido formalizado; a tiragem +2 % é compra, não faturamento (DD-34, proposta de leitura). Ligação inferida (o robô do passo aplica a tiragem) | **[A CONSTRUIR]** (F1–F10) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:237`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos para P18 (as regras 13–16 que o `pedido.formalizado` dispara são marcadas P19–P21) | — | — | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:334-337` |

## P19 — Títulos a receber e data-limite de despacho

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Formalizado | Dispara regras 13 (sinal) e 14 (data-limite). Robô: **[PARCIAL]** (malha #9). Faixa P18–P21 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:336` |
| Champions V2.1 · Pedido · Em produção | Espelho automático pelos eventos #15, #20–#25 (compra, coleta, triagem, gravação, manuseio) com prazo Normal / Risco / Atrasado; "onde está meu pedido" no Zapp (#42). **Trava do robô:** produção só com o sinal pago (RN-07..09). Quem: AUTO · Bitrix: 10 "Atualizar Etapas" (4628…) · Robô: **[A CONSTRUIR]** (espinha da malha). Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Finance V2 · Contas a Receber · Emitir cobrança | `pedido.formalizado` → `gerar_cobranca` do sinal no Asaas e envio ao cliente pelo Zapp. Quem: AUTO · Bitrix: Boleto 1238 (49 de 82 emissões já eram automáticas) · Robô: **[A CONSTRUIR]** (PRs abertas Champions #1079 e Finance #770, regra 13) | trava-K3 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:489` |
| Finance V2 · Contas a Receber · Pago | `titulo.pago` (#31): baixa, conciliação; sinal pago libera a produção. Quem: AUTO · Bitrix: "Boletos Pagos" · Robô: **[A CONSTRUIR]**. Anexo marca P19 e P40 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:492` |
| Loggi Flow V2 · Logística · Solicitações | Recebe `compra.coleta_autorizada` (entrada), `pedido.formalizado` (data-limite, regra 14) e `manuseio.concluido` (saída, regra 27). Quem: AUTO · Bitrix: robôs 2268, 2274 · Robô: **[A CONSTRUIR]**. Anexo marca P19, P25, P35 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:451`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:455` |
| (função) `gerar_cobranca` · Finance | Régua agendada `Promo_Finance_V2/supabase/migrations/20260822115000_agendar_regua_cobranca.sql` | **[PARCIAL]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:74` |
| (trava) trava-K3 · mensagens | Cobrança ao cliente só pelo Zapp, modelo aprovado, janela e opt-out. Ligação inferida | **[A CONSTRUIR]** (malha #34) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:261`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:294` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 13** (P19): Champions → `pedido.formalizado` (com `credito.decidido` aprovado) → **"Emitir boleto e cobrar o sinal (50% para cliente novo, RN-07..09) e lançar títulos a receber"**. Produção só com o sinal. Prazo: proposta 1 dia útil. Estado: **[A CONSTRUIR]** na `main`; PRs abertas Champions #1079 e Finance #770 (malha #9) | Financeiro – Contas a Receber | Promo Finance V2 (quadro Contas a Receber) | Sim (cópia; valor só para o Financeiro, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:274`) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:334`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:303` |
| **Regra 14** (P19): Champions → `pedido.formalizado` → **"Definir data-limite de despacho"**. Prazo: proposta 1 dia útil. Estado: **[A CONSTRUIR]** (P19) | Logística | Loggi Flow V2 (quadro Logística) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:335`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:311` |
| (calendário) Data-limite de entrega (Champions) e de despacho (Loggi) aparecem como eventos na agenda do vendedor e da logística (BX-B3 regra 11) | — | Champions, Loggi | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:280` |

## P20 — Fechar O.S. (Design)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Formalizado | Dispara a O.S. por item no Design (regra 15). Robô: **[PARCIAL]**. Faixa P18–P21 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:336` |
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Design V2 · Fechamento de O.S. · Solicitações | `os.aberta` (#12): cria o cartão por item; quantidade ajustada = vendida × 1,02 arredondada para cima. Quem: AUTO · Bitrix: 4518, robô 1810 · Robô: **[A CONSTRUIR]** (malha #12; `1.02` sem resultado) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:368`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:372` |
| Design V2 · Fechamento de O.S. · Programado / Urgente / Diário | Ordena pela data-limite do pedido; prazo no mesmo dia útil (C2-10, a confirmar). Quem: AUTO · Bitrix: etapas da 1118 · Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:373` |
| (ligação) Design V2 · Fechamento de O.S. · Realizando | **Coluna sem robô** (a única do catálogo): GENTE (arte-final) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:374`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:546` |
| Design V2 · Fechamento de O.S. · Aprovação compras | Fabricado: `os.aprovada_compras` (#14) do Supply antes da compra. Quem: GENTE (Compras) · Bitrix: etapa "Aprovação Compras" · Robô: **[A CONSTRUIR]**. Faixa P20–P21 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:375` |
| Design V2 · Fechamento de O.S. · Finalizado | `os.fechada` (#13): Fast "Aceitar O.S." (regra 18), Supply "Liberar compra do fabricado" (regra 17), com arte, mockup, cores e nº do pedido. Quem: AUTO · Bitrix: 3078, 1458 · Robô: **[PARCIAL]**: ao Fast sem arte nem nº do pedido; ao Supply desligado em 03/12 (PND-10). Anexo marca P20→P31 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:376` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 15** (P20): Champions → `os.aberta` (`pedido.item.criado`) → **"Fechar O.S. do item {item}"** (fabricado personalizado: antes da compra). Prazo: mesmo dia útil (C2-10, a confirmar). Estado: **[A CONSTRUIR]** (malha #12) | Coord. de Arte-Final | Promo Design V2 (quadro Fechamento de O.S.) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:336`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:309` |
| **Regra 17** (P20→P21): Design → `os.fechada` → **"Liberar compra do fabricado — O.S. {n}"**. Prazo: mesmo dia útil (C2-10, a confirmar). Estado: **[PARCIAL]**: o envio do Design ao Supply foi desligado de propósito em 03/12 (malha #13, PND-10) | Analista de Compras | Promo Supply V2 (quadro Compras) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:338` |
| **Regra 18** (P20→P31): Design → `os.fechada` → **"Aceitar ou devolver O.S. {n}"** (`conclusao = no_dono`). Prazo: proposta 4 h úteis. Estado: **[PARCIAL]**: exercitado em 24/11 sem arte, mockup nem nº do pedido (malha #13) | Coord. de Gravação | Fast Gravações V2 (quadro Gravação) | Sim, mas **aceitar ou devolver O.S. fica travado** (DD-39/40; só no Fast/Design) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:339`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:262`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:305` |

## P21 — Cotar (Compras)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Formalizado | Dispara a compra por item no Supply (regra 16). Robô: **[PARCIAL]** (só o Supply recebe, 1 evento por item, sem valor). Faixa P18–P21 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:336` |
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Design V2 · Fechamento de O.S. · Aprovação compras | Fabricado: `os.aprovada_compras` (#14) antes da compra. Quem: GENTE (Compras) · Robô: **[A CONSTRUIR]**. Faixa P20–P21 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:375` |
| Supply V2 · Compras · Solicitações | Ao receber o item (#9): tiragem +2 % (+3 %), fornecedores principal e secundários do produto, prazo de cotação 8 h úteis; **fornecedor não homologado fica fora**. Quem: AUTO · Bitrix: 4546, 4548, 4550, 4582, robô 1810 · Robô: **[PARCIAL]** (malha #9: 284 itens parados na triagem) | trava-D2 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:380`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:384` |
| Supply V2 · Compras · Cotação | `cotar_fornecedor`: com API (XBZ, SPOT/Stricker, Asia) pede preço e estoque; os demais recebem pedido de cotação pelo Zapp (lista de transmissão); gravadora pela técnica; ranking mais barato / mais rápido. Quem: AUTO · Bitrix: 4600, 4604, 4608, 4612, etapas "Cotação Automática/Semi", "Ranking" · Robô: **[PARCIAL]**: valor total ↔ unitário **[CONSTRUÍDO, SEM TESTE]**; cotação por API e por técnica **[A CONSTRUIR]**. Anexo marca P21 e P32b | trava-K6 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:385` |
| Supply V2 · Compras · Fornecedor selecionado | Escolha automática só onde o coordenador de compras deixou (ex.: pronta entrega liso a preço de tabela); fabricado sempre por pessoa. Gera a OC; `compra.emitida` (#15). Quem: GENTE (fabricado) / AUTO (regra) · Bitrix: robô 2468, 4730 · Robô: **[PARCIAL]** (geração da OC existe; #15 **[A CONSTRUIR]**). Faixa P21–P22 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:386` |
| Singu V2 · Cadastro e homologação · Homologação (fornecedor) | Prepara o dossiê sozinho (Receita, Escavador, financeira, Street View, Reclame Aqui); decide o coord. de compras **ou** o diretor comercial; provisória vence em 15 dias → bloqueia. Quem: GENTE (decide) / AUTO (dossiê) · Bitrix: 1806 (10 etapas de validação) · Robô: **[PARCIAL]** (`suppliers.homologado`). Anexo marca P21, RPF A6–A7 | trava-D2 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:514` |
| (função) `cotar_fornecedor` / `emitir_oc` · Supply | Valor total ↔ unitário `Promo_Supply_V2/src/features/cotacoes/hooks/useCotacoes.ts:108`; geração da ordem `src/pages/gerar-ordem/GerarOrdem.tsx:241`; sem cotação automática por API nem lista de transmissão | **[PARCIAL]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:76` |
| (trava) trava-D2 · dinheiro | Beneficiário cadastrado no Singu e **homologado** (coord. de compras ou diretor comercial); provisório só na entrega, até R$ 5.000, 1 compra, 15 dias, nunca antecipado (RPF A6, A7) | **[PARCIAL]**: `Singu_V2/supabase/migrations/20260110000002_baseline_compat_idempotente.sql:1367` (`suppliers.homologado`, `data_homologacao`); provisória e bloqueio no pagamento: sem resultado | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:215`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:284` |
| (trava) trava-K6 · mensagens | Mensagem ao fornecedor só pelo canal do cadastro (RPF B2). Ligação inferida (pedido de cotação pelo Zapp) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:264` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 16** (P21): Champions → `pedido.criado` (item liberado) → **"Cotar e comprar {item} (+2%, ou +3% em vidro e porcelana)"**. Prazo **8 h úteis** para a cotação (RN-16). Estado: **[PARCIAL]**: chega ao Supply, um por item, sem valor nem prazo; 284 itens parados na triagem (malha #9); a regra do +2% não existe (BX-B2 #24) | Analista de Compras | Promo Supply V2 (quadro Compras) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:337`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:16`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:307` |
| **Regra 17** (P20→P21): "Liberar compra do fabricado — O.S. {n}" — ver linha completa em P20. **[PARCIAL]** (PND-10) | Analista de Compras | Supply | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:338` |

## P22 — Comprar (ordem de compra)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Supply V2 · Compras · Fornecedor selecionado | Gera a OC; `compra.emitida` (#15). Robô: **[PARCIAL]**. Faixa P21–P22 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:386` |
| Supply V2 · Compras · Ordem emitida | Envia o pedido ao fornecedor pelo Zapp; `pagamento.solicitado` (#16) com todas as parcelas e o gatilho de cada uma → Finance (regra 1). Quem: AUTO · Bitrix: robô 3066 → 1136; 4566 · Robô: **[DEFEITO]**: pagamento criado dentro do Supply (`…20261113122251_…sql:228`). Faixa P22–P23 | trava-D1; trava-K6 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:387` |
| (trava) trava-D1 · dinheiro | Só o Finance executa pagamento; robô de outro sistema só pede (`pagamento.solicitado`) (RPF A1, plano-D1) | **[DEFEITO]**: o Supply cria o pagamento dentro dele mesmo (`Promo_Supply_V2/supabase/migrations/20261113122251_fix_gatilhos_solicitacao_pagamento_orcamento.sql:228`, `auto_create_pagamento_on_delivery`); evento #16 inexistente | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:214`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:283` |
| (trava) trava-K6 · mensagens | Mensagem ao fornecedor só pelo canal do cadastro. Ligação inferida (envio do pedido pelo Zapp) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:264` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos para P22 (a regra 1, disparada pela ordem emitida, é marcada P23) | — | — | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:322` |

## P23 — Pagar fornecedor (exemplo do dono: "moveu o card, já faz o PIX")

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Supply V2 · Compras · Ordem emitida | `pagamento.solicitado` (#16) → Finance (regra 1). Robô: **[DEFEITO]** (`…20261113122251_…sql:228`). Faixa P22–P23 | trava-D1 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:387` |
| Supply V2 · Compras · Pago pelo Finance | Ao receber `pagamento.efetuado` (#17): move e **envia o comprovante ao fornecedor pelo Zapp, uma vez**, em nome do comprador; prazo de produção conta do aceite. Quem: AUTO · Bitrix: robôs 1746/3096 (mandavam 2 vezes) · Robô: **[A CONSTRUIR]** (malha #17). Faixa P23–P24 | trava-K6 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:388` |
| Estoki V2 · Triagem · Aprovadas | `triagem.ok` (#22) → Finance libera o saldo do fabricado (regra 24), Fast agenda (25), Supply e Champions. Quem: AUTO · Robô: **[A CONSTRUIR]**. Anexo marca P29→P23 e P31 | trava-D7 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:435` |
| Finance V2 · Contas a Pagar · Futuras / aguardando gatilho | Parcela cujo gatilho não chegou (saldo do fabricado espera `triagem.ok`; liso espera recebimento) — o evento a move sozinha. Quem: AUTO · Bitrix: 1878 · Robô: **[A CONSTRUIR]** | trava-D7 (trava-T5) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:468`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:472` |
| Finance V2 · Contas a Pagar · Solicitação (urgente / diária) | Ao receber `pagamento.solicitado` (#16): monta parcela, vencimento, empresa pagadora, abate crédito do fornecedor; checa trava-D2, trava-D7, trava-D8, trava-D9. Quem: AUTO · Bitrix: robô 3066 · Robô: **[A CONSTRUIR]** | trava-D2, trava-D7, trava-D8, trava-D9, trava-D10, trava-D11 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:473` |
| Finance V2 · Contas a Pagar · Validar chave | trava-D3/trava-D4 automáticas; chave nova → Bloqueado + "Validar chave por videochamada". Quem: AUTO (trava) / GENTE (vídeo, só na troca) · Bitrix: 4764/4766, robô 2028 (saem da TI, divergência 3 do BX-B2) · Robô: **[A CONSTRUIR]**; n8n atual **[DEFEITO]** | trava-D3, trava-D4 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:474` |
| Finance V2 · Contas a Pagar · Aguardando aprovação | Tarefa pela alçada: Clarkson até R$ 5.000, Danila acima (soma do dia). Quem: GENTE · Bitrix: robôs 1270/1272 (teto revogado) · Robô: **[PARCIAL]** (`RegistrarPagamentoDialog.tsx:63-70`) | trava-D5, trava-D6 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:475` |
| Finance V2 · Contas a Pagar · **Pagar** | **Mover = aprovar** se quem move tem a alçada; `pagar_pix`/`pagar_boleto` com a chave `compra:parcela` (§2.2). Quem: GENTE (1 movimento) → AUTO · Bitrix: etapas "Pagamento Autorizado / Automático" · Robô: **[PARCIAL]** (`asaas-proxy/index.ts:732-800` sem travas) | trava-T1 a trava-T9 (linhas abaixo) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:17`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:476` |
| Finance V2 · Contas a Pagar · Pago | Comprovante obrigatório; `pagamento.efetuado` (#17) ao Supply. Quem: AUTO · Bitrix: "Pagamento Realizado", "Enviar Comprovante" · Robô: **[A CONSTRUIR]** | trava-D13 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:477` |
| Finance V2 · Contas a Pagar · Não realizado | Motivo padronizado; tarefa ao analista; nova tentativa só depois de checar duplicidade. Quem: GENTE · Bitrix: "Pagamento Não Realizado" · Robô: **[A CONSTRUIR]** | trava-D9 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:478` |
| Finance V2 · Contas a Pagar · Arquivado | Conciliação com o extrato. Quem: AUTO · Bitrix: "Arquivar Comprovante", Conciliação 1432 · Robô: **[PARCIAL]** (tabela `regras_conciliacao`; executor NÃO VERIFICADO). Anexo marca P23 e P40 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:479` |
| Singu V2 · Cadastro e homologação · (campo chave PIX) | Ao mudar: `fornecedor.chave_pix.trocada` (#44), bloqueio de 24 h, tarefa de videochamada ao Financeiro; gravação na ficha; `…validada` libera. Quem: AUTO + GENTE (vídeo) · Bitrix: 4764/4766 · Robô: **[A CONSTRUIR]** | trava-D3, trava-D4 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:515` |
| (função) `pagar_pix` / `pagar_boleto` · Finance | `Promo_Finance_V2/supabase/functions/asaas-proxy/index.ts:732-800` (`transferir_pix`, idempotência reservada no banco antes do envio): paga, mas a chave PIX vem digitada e sem nenhuma trava da §2 | **[PARCIAL]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:73` |
| (trava) trava-T1 | Chave PIX = a cadastrada e validada no Singu? Não → Bloqueado: chave + tarefa "Validar chave" (= trava-D3) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:189`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:285` |
| (trava) trava-T2 | Titular da chave = CNPJ do fornecedor? Não → Bloqueado: titular (= trava-D3) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:190`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:285` |
| (trava) trava-T3 | Chave trocada há < 24 h ou sem videochamada gravada → Bloqueado: troca de chave, até as duas condições (= trava-D4) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:191`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:285` |
| (trava) trava-T4 | Fornecedor homologado? (provisório: só na entrega, ≤ R$ 5.000, 15 dias) Não → Bloqueado: homologação (= trava-D2) | **[PARCIAL]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:192`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:284` |
| (trava) trava-T5 | Gatilho da parcela cumprido? (saldo do fabricado: `triagem.ok`; liso: recebimento conferido; gravação externa: coleta liberada; importadora: a condição dela) Não → volta para "Futuras" (= trava-D7) | **[A CONSTRUIR]**: `triagem.ok` (#22) inexistente | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:193-194`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:288` |
| (trava) trava-T6 | Há OCF aberta deste fornecedor/compra? Sim → Bloqueado: OCF, saldo retido (= trava-D8) | **[A CONSTRUIR]**: nenhuma tabela de ocorrência de fornecedor (só `ocorrencias_perda` no Estoki) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:195`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:288` |
| (trava) trava-T7 | Já existe pagamento desta `compra:parcela`? Sim → Bloqueado: duplicidade (= trava-D9) | **[PARCIAL]**: idempotência no Asaas (`asaas-proxy/index.ts:733-760`); chave `compra:parcela`: sem resultado | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:196`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:289` |
| (trava) trava-T8 | Alçada: ≤ R$ 5.000 Clarkson ou Danila; > R$ 5.000 só Danila; soma do dia do mesmo fornecedor. Tem → confirmação na tela (valor, fornecedor, chave, parcela) = aprovação registrada; não tem → "Aguardando aprovação" + tarefa (o mover não paga) (= trava-D5) | **[PARCIAL]**: `RegistrarPagamentoDialog.tsx:63-70` + teste `alcada.test.tsx:139`: um aprovador acima de um valor, sem Clarkson/Danila nem soma do dia | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:197-200`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:286` |
| (trava) trava-T9 | Quem aprova não é quem pediu (Compras nunca aprova); senão → Aguardando aprovação de outra pessoa (= trava-D6) | **[PARCIAL]**: `check_workflow_sod` existe só para o workflow de compra do Supply (`20260513190856_…sql:89`) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:201`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:287` |
| (trava) fim do fluxo | Tudo ok → `pagar_pix` com chave `compra:parcela` → "Pago" → comprovante anexado → `pagamento.efetuado` ao Supply; falha no banco → "Não realizado" com motivo padronizado (nunca reenvia sozinho sem checar trava-T7). Fonte das regras: RPF A1–A10, B1–B7, C3; DD-43; DD-48 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:202-206` |
| (trava) trava-D1 · dinheiro | Só o Finance executa; outro sistema só pede (RPF A1, plano-D1) | **[DEFEITO]** (`auto_create_pagamento_on_delivery`, `…20261113122251_…sql:228`) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:214`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:283` |
| (trava) trava-D2 · dinheiro | Beneficiário homologado; provisório limitado (RPF A6, A7) | **[PARCIAL]** (`Singu_V2/…20260110000002_…sql:1367`) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:215`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:284` |
| (trava) trava-D3 · dinheiro | Chave PIX = a cadastrada e validada; titular = CNPJ; mesma checagem para favorecido e CNPJ de boleto; chave usada gravada no pagamento (RPF A10) | **[A CONSTRUIR]**: Finance valida só o formato (`src/components/asaas/TransferenciaPixDialog.tsx:66`); Singu sem tabela de chave/troca; fluxo n8n "PIX - Validacao" faz 3 `UPDATE` sem filtro **[DEFEITO]** (defeito nº 3 do BX-B3) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:216`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:285` |
| (trava) trava-D4 · dinheiro | Troca de chave: 24 h de espera **e** videochamada gravada, guardada para sempre na ficha do Singu (RPF A10, C3) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:217`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:285` |
| (trava) trava-D5 · dinheiro | Alçada registrada antes de pagar: até R$ 5.000 Clarkson; acima, só Danila; sobre o total da OC e a soma do dia do mesmo fornecedor (RPF A9, DD-43) | **[PARCIAL]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:218`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:286` |
| (trava) trava-D6 · dinheiro | Quem pediu não aprova; Compras não aprova nem vê a visão do Financeiro (plano-D1, DD-43; segregação `check_workflow_sod`) | **[PARCIAL]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:219`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:287` |
| (trava) trava-D7 · dinheiro | Gatilho da parcela: sinal do fabricado até 50 %; **saldo só depois da triagem aprovada**; liso: recebimento conferido; gravação externa: coleta liberada; importadoras pela condição delas (XBZ/SPOT integral antes) (RPF A3, A5, B1, DD-48) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:220`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:288` |
| (trava) trava-D8 · dinheiro | Sem OCF aberta: saldo retido enquanto houver ocorrência do fornecedor (RPF A4, RN-34) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:221`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:288` |
| (trava) trava-D9 · dinheiro | Sem duplicidade: uma conta por parcela (`compra:parcela` única) e `idempotency_key` no banco; manual só fecha com comprovante (RPF B1, B3) | **[PARCIAL]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:222`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:289` |
| (trava) trava-D10 · dinheiro | Valor = o da parcela da OC, já abatido o crédito com o fornecedor (RPF B7; tolerância zero: proposta) | estado NÃO VERIFICADO (fora da §2.4) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:223` |
| (trava) trava-D11 · dinheiro | Empresa pagadora = a que o fornecedor exige (ex.: SPOT paga pela empresa que comprou) (RPF B6) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:224` |
| (trava) trava-D12 · dinheiro | **Sem teto de valor** (o robô não inventa teto; o de R$ 3.000 está revogado) (RPF A8) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:225` |
| (trava) trava-D13 · dinheiro | Recusa exige motivo e avisa quem pediu; sem aprovação o sistema não deixa marcar "pago" (RPF B4) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:226` |
| (trava) trava-D14 · dinheiro | Interruptor "pagamento automático" no Finance: desligado, os robôs só criam a tarefa (proposta) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:227` |
| (trava) trava-C6 · cancelamento | Pagamento enviado não se cancela: vira estorno = novo pagamento com a coordenadora financeira (trava-D5) | estado NÃO VERIFICADO (fora da §2.4) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:253` |
| (trava) trava-K5 · dados | Valor e dados de fornecedor de uma tarefa do Financeiro não vão para cópia/mensagem de quem não é do Financeiro (`campos_visiveis` por papel) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:263`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:274` |
| (trava) trava-K6 · mensagens | Mensagem ao fornecedor só pelo canal do cadastro; **comprovante uma vez só, pelo Compras** (RPF B2; o Bitrix mandava duas vezes: robôs 1746 + 3096) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:264` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 1** (P23): Supply → `pagamento.solicitado` (compra emitida; uma solicitação por compra, com todas as parcelas) → **"Pagar fornecedor {fornecedor} — OC {n}, parcela {k}"**; fecha com `pagamento.efetuado` + comprovante (`conclusao = por_evento`). Prazo: aprovação 2 h úteis (RN-16); pagamento no vencimento da parcela; saldo do fabricado só depois de `triagem.ok` (RN-21). Estado: **[A CONSTRUIR]**: evento inexistente (malha #16); hoje o Supply cria o pagamento dentro dele mesmo (`Promo_Supply_V2/supabase/migrations/20261113122251_fix_gatilhos_solicitacao_pagamento_orcamento.sql:228`); Finance com alçada de 1 aprovador a partir de R$ 5.000 **[PARCIAL]** (`Promo_Finance_V2/src/components/contas-pagar/__tests__/RegistrarPagamentoDialog.alcada.test.tsx:139`), sem Clarkson/Danila e sem a soma do dia | Financeiro – Contas a Pagar: **até R$ 5.000 Clarkson Gabriel (Analista Financeiro); acima, Danila Silva (Coord. Financeira)**; alçada sobre o total da OC e a soma do dia do mesmo fornecedor (DD-43) | Promo Finance V2 (quadro Contas a Pagar) | Sim, mas **aprovar pagamento, marcar pago, anexar comprovante e escolher a chave PIX ficam travados** (DD-43, Parte 5.13); valor e fornecedor só para o Financeiro | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:322`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:258`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:274`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:302` |
| **Regra 2** (P23): Finance → `pagamento.efetuado` (com comprovante) → **"Enviar comprovante ao fornecedor pelo Zapp (uma vez)"**. Prazo: proposta 4 h úteis. Estado: **[A CONSTRUIR]** (malha #17) | Compras: comprador da OC (DD-43) | Promo Supply V2 (quadro Compras) | Sim (cópia); o envio ao fornecedor sai pelo Zapp | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:323`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:205` |
| **Regra 24** (P29→P23): Estoki → `triagem.ok` (fabricado) → **"Pagar saldo do fabricado — OC {n}"** (mesma alçada da regra 1). O momento exato do 2º pagamento é a DD-48. Prazo: vencimento da parcela; retido se houver ocorrência aberta (RN-34); DD-48 ainda pendente. Estado: **[A CONSTRUIR]** (malha #22) | Clarkson Gabriel (Analista Financeiro) até R$ 5.000 / Danila Silva (Coord. Financeira) acima | Finance (Contas a Pagar) | Sim, com a aprovação travada (como a regra 1) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:345`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:258` |
| Fila 32–41: `fornecedor.chave_pix.trocada` → **"Validar chave por videochamada"** (DD-43) | Financeiro (quem faz a videochamada — Financeiro ou Compras — é decisão pendente do dono) | Finance (Contas a Pagar: "Validar troca de chave PIX") | Sim; escolher a chave PIX fica travado no Zapp | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:362`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:302`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:625` |
| (quadro) Contas a Pagar também recebe: "Contas a pagar da semana (segunda, 07 h)" e "Boleto a pagar vencendo" — sem passo; listados em "Itens sem passo" | — | Finance | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:302` |

## P24 — Acompanhar fornecedor

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Supply V2 · Compras · Pago pelo Finance | Envia o comprovante ao fornecedor pelo Zapp, uma vez; prazo de produção conta do aceite. Robô: **[A CONSTRUIR]**. Faixa P23–P24 | trava-K6 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:388` |
| Supply V2 · Compras · Em produção no fornecedor | Prazo Normal / Risco / Atrasado; risco → cobrança automática ao fornecedor pelo Zapp; atrasado → tarefa ao comprador. Quem: AUTO · Bitrix: funil 1440 · Robô: **[PARCIAL]**: alerta por data **[CONSTRUÍDO]** (`src/lib/kanbanSla.ts` + 3 testes); cobrança pelo Zapp **[A CONSTRUIR]** | trava-K6 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:389` |
| Supply V2 · Compras · Primeira peça | `compra.primeira_peca_pronta` → "Aprovar primeira peça" ao closer e à Coord. de Criação (cliente quando DD-40). Quem: GENTE · Bitrix: etapa "Aprovação Peça Piloto" · Robô: **[A CONSTRUIR]** (malha #23) | trava-O5 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:390` |
| (trava) trava-O5 · operação | Primeira peça aprovada antes do lote (DD-39, DD-40) | estado NÃO VERIFICADO (fora da §2.4) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:275` |
| (trava) trava-K6 · mensagens | Comprovante uma vez só, pelo Compras; mensagem ao fornecedor só pelo canal do cadastro (RPF B2) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:264` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 19** (P24): Supply → `compra.primeira_peca_pronta` → **"Aprovar primeira peça — {item}"** (uma no Champions, uma no Design; o cliente também quando marcado: DD-39/40). Prazo: proposta 4 h úteis. Estado: **[A CONSTRUIR]** (malha #23) | Closer + Coord. de Criação | Champions (Comercial) e Design (Criação) | Sim, mas **aprovar primeira peça fica travado** (com foto e registro; só no Fast/Design) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:340`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:262`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:308` |
| Tarefa de quadro sem número de regra: **"Acompanhar o fornecedor"** | Compras | Supply (quadro Compras) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:307` |

## P25 — Liberar coleta

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Supply V2 · Compras · Liberado para coleta | `compra.coleta_autorizada` (#18) → Loggi "Planejar coleta" (regra 20); **importadora só depois do pagamento integral**. Quem: AUTO · Bitrix: robôs 2454, 3074 · Robô: **[A CONSTRUIR]** | trava-D7 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:391` |
| Loggi Flow V2 · Logística · Solicitações | Recebe `compra.coleta_autorizada` (entrada). Robô: **[A CONSTRUIR]**. Anexo marca P19, P25, P35 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:455` |
| (trava) trava-D7 · dinheiro | Importadoras pela condição delas (XBZ/SPOT integral antes); gravação externa: coleta liberada (RPF A3, A5, B1, DD-48) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:220`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:288` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 20** (P25): Supply → `compra.coleta_autorizada` → **"Planejar coleta (modal)"**. Prazo: proposta 4 h úteis. Estado: **[A CONSTRUIR]** (malha #18) | Logística | Loggi Flow V2 (quadro Logística) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:341`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:311` |

## P26 — Coleta / frete de entrada (cotação)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Loggi Flow V2 · Logística · Cotação | `cotar_frete` em todas as transportadoras + ranking; NF de transporte = ¼ do valor; compra SPOT abaixo de R$ 499,99 → coleta (critério do Loggi, divergência 8 do BX-B2). Quem: AUTO · Bitrix: 4758, 4750, 4732; robôs 1094–1110 · Robô: **[PARCIAL]**: ranking **[CONSTRUÍDO]**; ¼ e regra SPOT **[A CONSTRUIR]**. Anexo marca P26 e P35 | trava-F10 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:456` |
| Loggi Flow V2 · Logística · Transporte selecionado | Escolha pela regra (mais barato dentro do prazo); nenhuma atende → tarefa à logística; `frete.selecionado` (#27). Quem: AUTO / GENTE (exceção) · Bitrix: robô 1110 · Robô: **[PARCIAL]** (escolha não grava nem avisa). Anexo marca P26 e P35 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:457` |
| (função) `cotar_frete` / `contratar_transportadora` · Loggi | Funções `rodonaves-api`, `melhor-envio-api`, `normalize-freight-response`; ranking `Loggi_Flow_V2/src/hooks/logistics/useCarrierRankings.test.ts:7` | **[PARCIAL]**: ranking **[CONSTRUÍDO]**; escolha não grava nem avisa (evento #27) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:77` |
| (trava) trava-F10 · fiscal | NF de transporte com valor = ¼ do valor (DD-30) | **[A CONSTRUIR]** (F1–F10) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:242`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos (o robô de Transporte selecionado cria "tarefa à logística" quando nenhuma transportadora atende, sem número de regra) | Logística (pelo robô `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:457`) | Loggi | NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:457` |

## P27 — Coleta (execução)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Loggi Flow V2 · Logística · Coleta agendada | Transportadora: agenda pela API quando houver; interna: `pedir_corrida` no Lalamove. Quem: AUTO · Bitrix: Coletas 1222, robô 1018 · Robô: **[CONSTRUÍDO]** Lalamove (`lalamove-api/index.ts:364`); transportadora NÃO VERIFICADO | trava-C5 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:458` |
| Loggi Flow V2 · Logística · Coletado | Conferência de volumes na coleta. Quem: FÍSICO · Robô: **[CONSTRUÍDO]** (`src/components/coletas/PickupConference.tsx:60` + teste) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:459` |
| Lalamove V2 · Corridas · Solicitações → Agrupar pedidos → Cotação e pedido → Encontrando motorista → A caminho → Coletado → Entregue | Solicitações: AUTO, de `corrida.solicitada` (#19). Agrupar pedidos: AUTO, por região e janela (proposta). Cotação e pedido: AUTO, **[CONSTRUÍDO]**. Entregue: AUTO, `COMPLETED` + foto. Trocar motorista, taxa de urgência e cancelar: GENTE com motivo (**[CONSTRUÍDO]** / **[CONSTRUÍDO, SEM TESTE]**, `src/components/orders/OrderDetailModal.tsx:60-106`). Parado ou fora de rota → alerta à logística: **[A CONSTRUIR]**. Integração única Loggi ↔ Lalamove: **[A CONSTRUIR]** (malha #19). O processo 1306 travado desde 11/03/2026 não se herda. Bitrix: 1690 + 11 robôs da corrida. O anexo não dá passo; ligado a P27 pela coluna Coleta agendada (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:458`) e pelo índice (`capitulos/03-JORNADA-DO-PEDIDO.md:84`) | trava-C5 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:464` |
| (função) `pedir_corrida` / `cancelar_corrida` / `trocar_motorista` / `taxa_urgencia` · Lalamove | `Lalamove_V2/supabase/functions/lalamove-api/index.ts:364` (POST /v3/orders), `:1000` (cancelar), `:426`, `:439-451` | **[CONSTRUÍDO]** (cancelar, com teste) e **[CONSTRUÍDO, SEM TESTE]** (taxa, motorista) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:78` |
| (trava) trava-C5 · cancelamento | Corrida/coleta: cancelar só com motivo, taxa avisada (`lalamove-api/index.ts:1000`, `src/lib/lalamoveReasons`) | **[CONSTRUÍDO]**: `Lalamove_V2/src/lib/__tests__/lalamoveReasons.test.ts` | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:252`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:292` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos | — | — | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:320-352` |

## P28 — Receber em SP (Expedição – Entrada)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Supply V2 · Compras · Pendências / OCF | Ao receber divergência (#21): "Comunicar OCF ao fornecedor" 4 h (regra 22); OCF aberta segura o saldo (trava-D8). Quem: GENTE · Bitrix: etapa "Pendências" · Robô: **[PARCIAL]**: aviso por e-mail no Estoki; sem registro de OCF. Anexo marca P28 e P43 | trava-D8 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:392` |
| Estoki V2 · Expedição – Entrada · Em trânsito | Ao receber `coleta.realizada` (#20): cria o cartão com volumes a caminho. Quem: AUTO · Bitrix: robô 1018 · Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:419`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:423` |
| Estoki V2 · Expedição – Entrada · Remessa recebida | Bipar volumes (aceite em 15 min, RN-35); falta → motorista retido + alerta aos papéis do Estoki; sobra → não finaliza; igual → grava "100 % auditado". Quem: FÍSICO + AUTO · Bitrix: 4578, robô 1534 "Confirmar o Recebimento" · Robô: **[PARCIAL]**: `supabase/functions/alerta-divergencia-fornecedor/index.ts:70` | trava-O1, trava-O2 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:424` |
| Estoki V2 · Expedição – Entrada · Divergência | "Comunicar OCF" ao Supply (regra 22). Quem: AUTO · Bitrix: 4578 · Robô: **[PARCIAL]** | trava-D8 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:425` |
| Estoki V2 · Expedição – Entrada · Conferido | `recebimento.conferido` (#21) → Triagem (regra 23). Quem: AUTO · Bitrix: etapa "Remessa Conferida \| Liberado" · Robô: **[PARCIAL]** (estado só interno). Faixa P28–P29 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:426` |
| (trava) trava-O1 · operação | Material não anda sem bipe: robô não move cartão de estoque sem leitura (RN-33) | estado NÃO VERIFICADO (fora da §2.4) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:271` |
| (trava) trava-O2 · operação | Chegou menos do que saiu → motorista retido até liberação; chegou mais → não finaliza (R-07, BizProc 4578) | **[PARCIAL]**: `Estoki_V2/supabase/functions/alerta-divergencia-fornecedor/index.ts:70` (só quantidade ≠ pedida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:272`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:295` |
| (trava) trava-O7 · operação | Tudo passa pelo estoque; fornecedor não entrega direto na gravadora (plano-D19, RN-33, divergência 4 do BX-B2) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:277` |
| (trava) trava-D8 · dinheiro | Sem OCF aberta: saldo retido (RPF A4, RN-34) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:221`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:288` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 21** (P28): Loggi → `coleta.realizada` → **"Receber e conferir volumes da OC {n}"** (herda o robô 1534 "Confirmar o Recebimento"). Prazo: aceite 15 min (RN-35); conferência 4 h (plano-D51, pendente). Estado: **[A CONSTRUIR]** para o evento (malha #20); a tabela `tarefas` do Estoki já tem o tipo `recebimento` **[PARCIAL]** (`Estoki_V2/src/types/tarefas.ts:2-11`) | Expedição – Entrada | Estoki V2 (quadro Expedição Entrada) | Sim, mas **confirmar recebimento e contagem ficam travados** (exigem a contagem no sistema) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:342`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:261`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:310` |
| **Regra 22** (P28): Estoki → `recebimento.conferido` com divergência → **"Comunicar OCF ao fornecedor"**. Prazo **4 h úteis** (C5-E1-11). Estado: **[PARCIAL]**: o aviso de divergência sai por e-mail (`Estoki_V2/supabase/functions/alerta-divergencia-fornecedor/index.ts:70`); sem evento nem tarefa | Comprador da OC | Promo Supply V2 (quadro Compras) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:343`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:307` |

## P29 — Triagem

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Estoki V2 · Expedição – Entrada · Conferido | `recebimento.conferido` (#21) → Triagem (regra 23). Robô: **[PARCIAL]**. Faixa P28–P29 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:426` |
| Estoki V2 · Triagem · Programada / Urgente / Diária | Ordena pela data-limite do pedido; prazo 8 h (plano-D51, pendente). Quem: AUTO · Bitrix: etapas da 2178 · Robô: **[PARCIAL]** (tabela `tarefas`, tipo triagem: `src/types/tarefas.ts:2-11`) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:428`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:432` |
| Estoki V2 · Triagem · Em triagem | Amostragem AQL. Quem: FÍSICO · Robô: **[PARCIAL]** (`src/features/quality/components/__tests__/amostragemUtils.test.ts`) | trava-O1 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:433` |
| Estoki V2 · Triagem · Relatório final | Calcula defeitos, aprovados e o que falta gravar. Quem: AUTO · Bitrix: 4762 (com defeito na repescagem: não copiar) · Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:434` |
| Estoki V2 · Triagem · Aprovadas | `triagem.ok` (#22) → Finance libera o saldo do fabricado (regra 24), Fast agenda (25), Supply e Champions. Quem: AUTO · Robô: **[A CONSTRUIR]**. Anexo marca P29→P23 e P31 | trava-D7 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:435` |
| Estoki V2 · Triagem · Reprovadas | Troca (OCF + Supply) ou conserto interno (quadro Conserto, herda 1744). Quem: GENTE (troca × conserto) · Bitrix: 4762 · Robô: **[A CONSTRUIR]**. Anexo marca P29 e P43 | trava-D8 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:436` |
| (trava) trava-D7 · dinheiro | Saldo do fabricado só depois da triagem aprovada (RPF A3, A5, B1, DD-48) | **[A CONSTRUIR]**: `triagem.ok` (#22) inexistente | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:220`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:288` |
| (trava) trava-D8 · dinheiro | Reprovado por troca abre OCF: saldo retido (RPF A4, RN-34). Ligação inferida | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:221`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:288` |
| (trava) trava-O1 · operação | Material não anda sem bipe (RN-33). Ligação inferida | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:271` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 23** (P29): Estoki → `recebimento.conferido` → **"Triar e fazer o CQ do lote {n}"**. Prazo 8 h (plano-D51, pendente). Estado: **[PARCIAL]**: o estado existe só dentro do Estoki (malha #21) | Estoque e Triagem | Estoki V2 (quadro Triagem) | Sim, mas **triagem fica travada** (exige a contagem no sistema) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:344`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:261`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:310` |
| **Regra 24** (P29→P23): "Pagar saldo do fabricado — OC {n}" — ver linha completa em P23. **[A CONSTRUIR]** (malha #22) | Clarkson Gabriel (Analista Financeiro) / Danila Silva (Coord. Financeira) | Finance (Contas a Pagar) | Sim, aprovação travada | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:345` |

## P30 — Armazenagem

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (único robô do catálogo que alcança P30) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| (trava) trava-O1 · operação | Material não anda sem bipe (RN-33). Ligação inferida | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:271` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos (nenhuma regra numerada nem da fila). Só P28–P30 na fase "Recebimento, triagem e armazenagem" (12 → 3 toques) | — | — | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:561` |
| (inventário) A tabela `tarefas` do Estoki já tem o tipo `armazenagem` (`src/types/tarefas.ts:2-11`); não é regra gatilho → tarefa | — | Estoki | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:64` |

## P31 — Gravar (aceite e agenda)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Design V2 · Fechamento de O.S. · Finalizado | `os.fechada` (#13): Fast "Aceitar O.S." (regra 18). Robô: **[PARCIAL]** (ao Fast sem arte nem nº do pedido). Anexo marca P20→P31 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:376` |
| Estoki V2 · Triagem · Aprovadas | `triagem.ok` (#22) → Fast agenda (regra 25). Robô: **[A CONSTRUIR]**. Anexo marca P31 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:435` |
| Fast V2 · Gravação · Na fila | `os.fechada` → "Aceitar ou devolver O.S." (regra 18). Quem: GENTE (Coord. de Gravação) · Bitrix: "Criar Agendamento" · Robô: **[PARCIAL]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:397`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:401` |
| Fast V2 · Gravação · No jeito | Ao receber `triagem.ok` (#22) do item: material disponível; quantidade ajustada +2 %. Quem: AUTO · Bitrix: 10 "Adicionar Tiragem" · Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:402` |
| Fast V2 · Gravação · Agendado | `agendar_maquina` sugere máquina e horário livres; coordenação confirma com 1 clique (ou automático pela regra). Quem: GENTE (1 clique) · Bitrix: etapas "Material Agendado / Urgente / Diária"; Booking (50 estações) · Robô: **[CONSTRUÍDO]** agenda e trava; 50 estações e horário com fuso **[A CONSTRUIR]** | trava-O6 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:403` |
| (função) `agendar_maquina` · Fast | Agenda por máquina e horário com trava de conflito `Fast_Gravacoes_V2/supabase/migrations/20260511192402_…sql:1-49` (`check_job_overlap`) | **[CONSTRUÍDO]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:79` |
| (trava) trava-O6 · operação | Duas gravações não ocupam a mesma máquina no mesmo horário (`check_job_overlap`) | **[CONSTRUÍDO]**: `check_job_overlap` + teste `src/components/calendar/CalendarTimeline.test.tsx` | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:276`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:297` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 18** (P20→P31): "Aceitar ou devolver O.S. {n}" — ver linha completa em P20. **[PARCIAL]** | Coord. de Gravação | Fast Gravações V2 (quadro Gravação) | Sim, aceite travado | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:339`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:262` |
| **Regra 25** (P31): Estoki → `triagem.ok` → **"Agendar gravação (máquina e horário)"**: abre a agenda de máquinas. Prazo: proposta 1 dia útil. Estado: **[A CONSTRUIR]** para o evento; agenda por máquina e horário **[CONSTRUÍDO]** (`Fast_Gravacoes_V2/supabase/migrations/20260511192402_…sql:1-49`, teste `src/components/calendar/CalendarTimeline.test.tsx`) | Coord. de Gravação | Fast Gravações V2 (quadro Gravação) | Sim (cópia); quando o job ganha máquina e horário, `fim_previsto` e `recurso_id` vão para a tarefa e ela aparece na agenda do colaborador | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:346`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:279`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:305` |
| (calendário) Agenda de recursos fica no Fast (`WeeklyCalendar.tsx`, `CalendarTimeline.tsx`, `check_job_overlap`); faltam: 50 estações do Booking do Bitrix (15 tipos) em `machines` **[A CONSTRUIR]**, horário com fuso (hoje texto `HH:mm`) e horário útil de cada máquina | — | Fast | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:85`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:279` |

## P32 — Gravar (produção)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Fast V2 · Gravação · Em produção | `gravacao.iniciada`; primeira peça com foto → aprovação (DD-39). Quem: FÍSICO + GENTE · Bitrix: "Aprovação Peça Piloto" · Robô: **[A CONSTRUIR]** (malha #23) | trava-O5 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:404` |
| Fast V2 · Gravação · (campo Perdas) | Ao mudar perdas: ajustada − perdas ≥ pedido → segue; senão Pausado + "Repor peças" ao Compras; acima de 2 % → gravador repõe ou abate. Quem: AUTO · Bitrix: 4706–4724 · Robô: **[PARCIAL]** (registro de perdas existe; regra não). Anexo marca P32, RN-13 | trava-O4 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:405` |
| Fast V2 · Gravação · Finalizado | `gravacao.concluida` (#24) → Manuseio (regra 26) + espelho no pedido. Quem: AUTO · Bitrix: 4628… "Atualizar Etapas" · Robô: **[PARCIAL]**: só interno (`supabase/migrations/20260723125433_…sql:217` cria `packaging_tasks`). Faixa P32–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:406` |
| Fast V2 · Gravação · Atrasado | Ao vencer o fim previsto: move para Atrasado e avisa coordenação e closer. Quem: AUTO · Robô: **[PARCIAL]** (coluna de exceção existe; aviso não) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:407` |
| (trava) trava-O4 · operação | Quantidade ajustada − perdas < pedido → lote parado e reposição (R-10, 4706–4724, RN-13) | **[PARCIAL]**: perdas registradas (`Fast_Gravacoes_V2/supabase/migrations/20261129210000_production_losses_contador_atomico.sql`); regra "ajustada − perdas ≥ pedido": sem resultado | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:274`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:296` |
| (trava) trava-O5 · operação | Primeira peça aprovada antes do lote (DD-39, DD-40) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:275` |
| (trava) trava-O6 · operação | Uma máquina, um horário (`check_job_overlap`) | **[CONSTRUÍDO]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:276`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:297` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| Fila 32–41: `gravacao.perdas` → **"Repor peças"** | Compras | Supply (inferido: "Compras" no anexo) | NÃO VERIFICADO | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:364` |
| Tarefa de quadro sem número de regra: **"Primeira peça"** e **"Perdas → reposição"** no quadro Gravação | Coord. de Gravação (inferido: dono do quadro) | Fast Gravações V2 (quadro Gravação) | Sim, mas **aprovar primeira peça fica travado** | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:305`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:262` |

## P32b — Gravação externa (Supply)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (P32b fica dentro da faixa pela ordem do índice, `capitulos/03-JORNADA-DO-PEDIDO.md:87-89`; o anexo não cita P32b nesta linha) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Supply V2 · Compras · Cotação | `cotar_fornecedor`: **gravadora pela técnica**; ranking. Robô: **[PARCIAL]**; cotação por técnica **[A CONSTRUIR]**. Anexo marca P21 e P32b | trava-D7, trava-O7 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:385` |
| (trava) trava-T5 / trava-D7 · dinheiro | Gatilho da parcela de **gravação externa: coleta liberada** | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:193-194`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:220`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:288` |
| (trava) trava-O7 · operação | Tudo passa pelo estoque; **fornecedor não entrega direto na gravadora** (plano-D19, RN-33, divergência 4 do BX-B2: a SPOT podia entregar direto na gravadora) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:277` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| nada nos anexos (nenhuma regra numerada nem da fila 32–41 para gravação externa) | — | — | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:320-367` |

## P33 — Manusear e embalar (Fast, time próprio)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Em produção | Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:337` |
| Fast V2 · Gravação · Finalizado | `gravacao.concluida` (#24) → Manuseio (regra 26). Robô: **[PARCIAL]** (só interno). Faixa P32–P33 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:406` |
| Fast V2 · Manuseio · Fila | Recebe da gravação (regra 26) ou, para item liso, direto de `triagem.ok`. Quem: AUTO · Bitrix: funil Planejamento \| Times · Robô: **[PARCIAL]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:409`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:413` |
| Fast V2 · Manuseio · Em manuseio | Checklist de embalagem obrigatório; prazo 8 h (plano-D51, pendente). Quem: FÍSICO · Robô: **[PARCIAL]** (`packaging_checklist_items` existe) | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:414` |
| Fast V2 · Manuseio · Finalizado | `manuseio.concluido` (#25) → Loggi "Programar expedição" + Estoki "Conferir pedido completo" (regra 27); presente/brinde → "inserir presente na caixa". Quem: AUTO · Bitrix: 4616 · Robô: **[PARCIAL]**: só interno (`20260723142509_…sql:18` cria `shipments`). Faixa P33–P34 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:415` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 26** (P33): Fast (quadro Gravação) → `gravacao.concluida` → **"Manusear, embalar e montar kit — {pedido}"**, com checklist de embalagem. Prazo: manuseio 8 h (plano-D51, pendente). Estado: **[PARCIAL]**: só interno, um gatilho cria `packaging_tasks` (`Fast_Gravacoes_V2/supabase/migrations/20260723125433_…sql:217`); nada sai do Fast (malha #24) | Manuseio e Embalagem (time próprio, separado da gravação) | Fast Gravações V2 (quadro Manuseio) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:347`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:19`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:306` |

## P34 — Romaneio (Expedição – Saída)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Fast V2 · Manuseio · Finalizado | `manuseio.concluido` (#25) → Estoki "Conferir pedido completo" (regra 27). Robô: **[PARCIAL]**. Faixa P33–P34 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:415` |
| Estoki V2 · Expedição – Saída · Liberado para expedição | Recebe de `manuseio.concluido`. Quem: AUTO · Bitrix: 4614 · Robô: **[PARCIAL]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:438`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:442` |
| Estoki V2 · Expedição – Saída · Contagem | Contagem < pedido → "não lacre a caixa, recontagem". Quem: FÍSICO + AUTO · Bitrix: 4618 · Robô: **[A CONSTRUIR]** | trava-O3 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:443` |
| Estoki V2 · Expedição – Saída · Pedido completo | Todos os itens chegaram → `pedido.completo` → Faturamento (regra 28); volumes = soma das caixas PP…GG. Quem: AUTO · Bitrix: 4616, 4622 · Robô: **[PARCIAL]**: `supabase/functions/picking-confirm/index.ts:181`; soma de caixas **[A CONSTRUIR]** | trava-F1, trava-F2 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:444` |
| (trava) trava-O3 · operação | Contagem menor que o pedido → "não lacre a caixa" (R-08, 4618) | **[A CONSTRUIR]** ("não lacre": sem resultado) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:273`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:295` |
| (trava) trava-F1 · fiscal | Só o Finance (Faturamento) emite; o Estoki só pede (`pedido.completo`) (plano-D1, regra 28) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:233`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |
| (trava) trava-F2 · fiscal | Pedido completo e conferido antes de emitir: contagem ≥ pedido (R-08); todos os itens chegaram (R-09) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:234`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 27** (P34→P35): Fast (quadro Manuseio) → `manuseio.concluido` → **"Conferir pedido completo e separar volumes"** no Estoki (+ "Programar a expedição" no Loggi, em P35). Prazo: expedição 24 h (plano-D51, pendente). Estado: **[PARCIAL]**: só interno, cria `shipments` (`Fast_Gravacoes_V2/supabase/migrations/20260723142509_…sql:18`) (malha #25) | Expedição – Saída | Estoki V2 (quadro Expedição Saída) | Sim, mas **contagem fica travada** | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:348`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:261`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:310` |

## P35 — Frete de saída

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Loggi Flow V2 · Logística · Solicitações | Recebe `manuseio.concluido` (saída, regra 27). Robô: **[A CONSTRUIR]**. Anexo marca P19, P25, P35 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:455` |
| Loggi Flow V2 · Logística · Cotação | `cotar_frete` + ranking; NF de transporte = ¼. Robô: **[PARCIAL]** (ranking **[CONSTRUÍDO]**). Anexo marca P26 e P35 | trava-F10 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:456` |
| Loggi Flow V2 · Logística · Transporte selecionado | Mais barato dentro do prazo; exceção → tarefa à logística; `frete.selecionado` (#27). Robô: **[PARCIAL]**. Anexo marca P26 e P35 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:457` |
| (função) `cotar_frete` / `contratar_transportadora` · Loggi | Ver P26 | **[PARCIAL]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:77` |
| (trava) trava-F10 · fiscal | NF de transporte = ¼ do valor (DD-30) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:242`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 27** (P34→P35): Fast → `manuseio.concluido` → **"Programar a expedição (frete, coleta e romaneio)"** no Loggi. Prazo: expedição 24 h (plano-D51, pendente). Estado: **[PARCIAL]** (malha #25) | Logística | Loggi Flow V2 (quadro Logística) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:348`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:311` |

## P36 — Documento fiscal de saída (NF)

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Estoki V2 · Expedição – Saída · Aguardando NF | **Portão trava-F9**; ao receber `nf.autorizada` (#26): etiquetas e `romaneio.pronto` (#28) ao Loggi. Quem: AUTO · Bitrix: robôs 1148/1238 · Robô: **[A CONSTRUIR]** | trava-F9 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:445` |
| Finance V2 · Faturamento · Solicitações de NF | Recebe `pedido.completo` (regra 28). Quem: AUTO · Bitrix: robô 1110 (→ NF) · Robô: **[A CONSTRUIR]** | trava-F1 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:494`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:498` |
| Finance V2 · Faturamento · Validação | Travas F2–F7 automáticas; falha → tarefa ao Faturamento. Quem: AUTO (trava) · Bitrix: "Validação Tiragem Valores"; 4760 (não copiar) · Robô: **[A CONSTRUIR]** | trava-F2 a trava-F7 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:499` |
| Finance V2 · Faturamento · Emissão | `emitir_nf` automática quando a validação passa **e** o conflito RN-18 × plano-D16 está decidido; até lá, 1 clique do Faturamento. Quem: GENTE (fase inicial) → AUTO · Bitrix: "Emissão Automática / Manual" · Robô: **[A CONSTRUIR]** (`NovaNFeForm.tsx:219,477`) | trava-F3, trava-F7 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:500` |
| Finance V2 · Faturamento · NF emitida | `nf.autorizada` (#26) → Estoki e Loggi; 20 h: alerta se ainda cancelável. Quem: AUTO · Bitrix: robôs 1148/1238 · Robô: **[A CONSTRUIR]**. Faixa P36–P37 | trava-F8 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:501` |
| (função) `emitir_nf` · Finance | `Promo_Finance_V2/src/components/nfe/NovaNFeForm.tsx:219,477` (emissão desligada de propósito; NF real sai do Painel da VPS + Bling) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:75` |
| (trava) trava-F1 · fiscal | Só o Finance (Faturamento) emite; o Estoki só pede (plano-D1, regra 28) | **[A CONSTRUIR]**: emissão no V2 desligada (`NovaNFeForm.tsx:219,477`); CFOP fixo `'5102'` (`NovaNFeForm.tsx:64`) — vale para F1–F10 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:233`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |
| (trava) trava-F2 · fiscal | Pedido completo e conferido antes de emitir (R-08, R-09) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:234`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |
| (trava) trava-F3 · fiscal | Natureza da operação = modo fiscal do pedido × empresa emissora × UF, da tabela `empresas` do Finance homologada com o contador; não copiar o 4760. Enquanto o conflito **RN-18 × plano-D16** estiver aberto, a emissão **não é automática** (plano-D16, plano-D18, divergência 5 do BX-B2) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:235`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |
| (trava) trava-F4 · fiscal | Emissora e certificado/token da empresa certa (hoje o Bling tem um token para 3 empresas: **[DEFEITO]** no herdeiro) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:236`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |
| (trava) trava-F5 · fiscal | Quantidade e valor = os do pedido formalizado (a tiragem +2 % é compra, não faturamento) (DD-34, proposta de leitura) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:237`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |
| (trava) trava-F6 · fiscal | Cadastro do cliente completo vindo do Singu; entrega em outro CNPJ usa o endereço desse CNPJ (R-15) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:238`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |
| (trava) trava-F7 · fiscal | Uma NF por `pedido:remessa` (idempotência) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:239`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |
| (trava) trava-F8 · fiscal | Cancelar NF só pelo Faturamento, com motivo, dentro do prazo legal; alerta às 20 h se ainda cancelável (FI-38) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:240`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |
| (trava) trava-F9 · fiscal | **Portão:** sem `nf.autorizada`, Estoki e Loggi não despacham (regras 28–29) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:241`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |
| (trava) trava-F10 · fiscal | NF de transporte com valor = ¼ do valor (DD-30) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:242`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 28** (P36): Estoki → `pedido.completo` (pronto para expedir) → **"Faturar e emitir NF — pedido {n}"** (`conclusao = por_evento` `nf.autorizada`). **Portão:** sem NF, a tarefa de despacho do Estoki e do Loggi fica bloqueada. Prazo: proposta mesmo dia útil; alerta às 20 h se a NF ainda pode ser cancelada (FI-38). Estado: **[A CONSTRUIR]**: emissão no V2 desligada (malha #26) | Financeiro – Faturamento | Promo Finance V2 (quadro Faturamento) | Sim, mas **emitir NF fica travado** (ato fiscal; só no Finance) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:349`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:263`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:304` |

## P37 — Despachar

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Expedido | Ao receber `pedido.despachado` (#29): aviso ao cliente pelo Zapp com rastreio. Quem: AUTO · Bitrix: robô 1500 · Robô: **[PARCIAL]** (status no Loggi, aviso pela Evolution direta) | trava-K3 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:338` |
| Estoki V2 · Expedição – Saída · Box / pronto para coleta | Endereço de box. Quem: FÍSICO · Bitrix: Box 1510 · Robô: **[PARCIAL]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:446` |
| Estoki V2 · Expedição – Saída · Coletado | Bipe na coleta → `pedido.despachado`. Quem: FÍSICO + AUTO · Bitrix: "Material Coletado" · Robô: **[PARCIAL]** | trava-O1 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:447` |
| Finance V2 · Faturamento · NF emitida | `nf.autorizada` (#26) → Estoki e Loggi. Robô: **[A CONSTRUIR]**. Faixa P36–P37 | trava-F9 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:501` |
| (trava) trava-F9 · fiscal | Portão: sem `nf.autorizada`, Estoki e Loggi não despacham | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:241`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:290` |
| (trava) trava-K3 · mensagens | Aviso ao cliente só pelo Zapp, modelo aprovado, janela, opt-out. Ligação inferida (hoje o aviso sai pela Evolution direta) | **[A CONSTRUIR]** (malha #34) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:261`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:294` |
| (trava) trava-O1 · operação | Material não anda sem bipe (RN-33). Ligação inferida | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:271` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 29** (P37): Finance → `nf.autorizada` → **"Despachar pedido {n}"** no Estoki + **"Contratar e acompanhar transporte"** no Loggi. Prazo: data-limite de despacho (regra 14). Estado: **[A CONSTRUIR]** (malha #26) | Expedição – Saída / Logística | Estoki V2 (Expedição Saída) e Loggi Flow V2 (Logística) | Sim, mas **despachar fica travado** (ato logístico; só no Estoki/Loggi) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:350`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:263`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:310-311` |

## P38 — Transporte

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Loggi Flow V2 · Logística · Em trânsito (normal / risco / atrasado) | Rastreio a cada 2 h; risco → aviso ao cliente e ao closer pelo Zapp; atrasado → tarefa à logística. Quem: AUTO · Bitrix: robôs 1488/1490/1492, 1500 · Robô: **[PARCIAL]** (rastreio Rodonaves existe; aviso pela Evolution direta) | trava-K3 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:460` |
| (ligação) Lalamove V2 · Corridas | Corrida interna até "Entregue" (`COMPLETED` + foto); parado ou fora de rota → alerta **[A CONSTRUIR]** — linha completa em P27 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:464` |
| (trava) trava-K3 · mensagens | Aviso ao cliente só pelo Zapp. Ligação inferida | **[A CONSTRUIR]** (malha #34) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:261`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:294` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| Tarefa de quadro sem número de regra: **"Rastreio"** (e a tarefa "atrasado → tarefa à logística" do robô `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:460`) | Logística | Loggi Flow V2 (quadro Logística) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:311`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:460` |

## P39 — Entrega

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Entregue | Ao receber `pedido.entregue` (#30): tarefa pós-venda e NPS (regra 30). Quem: AUTO · Bitrix: Entregas 1234 · Robô: **[PARCIAL]** (só dentro de Loggi/Lalamove/Estoki). Anexo marca P39 e P42 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:339` |
| Loggi Flow V2 · Logística · Entregue | Comprovante → `pedido.entregue` (#30). Quem: AUTO · Bitrix: Entregas 1234 · Robô: **[PARCIAL]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:461` |
| (ligação) Lalamove V2 · Corridas · Entregue | AUTO, `COMPLETED` + foto — linha completa em P27 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:464` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 30** (P39→P42): Loggi ou Lalamove → `pedido.entregue` → **"Pós-venda: confirmar entrega e pedir NPS"** no Champions + **"Enviar NF de venda e boleto"** no quadro Faturamento do Finance. Prazo: proposta 1 dia útil. Estado: **[PARCIAL]**: "entregue" existe só dentro de Loggi, Lalamove e Estoki; nada sai (malha #30) | Closer / Faturamento e Contas a Receber | Champions (Comercial) e Finance (Faturamento) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:351` |

## P40 — NF de venda, boleto e cobrança

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Finance V2 · Contas a Pagar · Arquivado | Conciliação com o extrato. Robô: **[PARCIAL]** (`regras_conciliacao`; executor NÃO VERIFICADO). Anexo marca P23 e P40 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:479` |
| Finance V2 · Contas a Receber · Aguardando → vence na semana → vence hoje → vencido 1/3/7 dias | Movimento pela data; aviso ao cliente e ao vendedor da carteira 1 dia antes, no dia e em atraso (regra 31). Quem: AUTO · Bitrix: funil [1452] · Robô: **[PARCIAL]**: colunas por vencimento sem arrastar (`src/components/contas-receber/ContasReceberKanban.tsx`); régua agendada sem Zapp | trava-K3 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:490` |
| Finance V2 · Contas a Receber · Inadimplente | Tarefa de cobrança humana; bloqueia novo crédito. Quem: GENTE · Bitrix: "Inadimplente" · Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:491` |
| Finance V2 · Contas a Receber · Pago | `titulo.pago` (#31): baixa, conciliação. Robô: **[A CONSTRUIR]**. Anexo marca P19 e P40 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:492` |
| Finance V2 · Faturamento · Enviar ao cliente | Depois de `pedido.entregue`: NF de venda e boleto pelo Zapp/e-mail (regra 30). Quem: AUTO · Bitrix: "Enviar Cliente" · Robô: **[A CONSTRUIR]** | trava-K3 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:502` |
| Finance V2 · Faturamento · (agenda) | Semanal: entregues sem faturamento (#45). Quem: AUTO · Robô: **[A CONSTRUIR]** | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:503` |
| (função) `gerar_cobranca` · Finance | Régua agendada `Promo_Finance_V2/supabase/migrations/20260822115000_agendar_regua_cobranca.sql` | **[PARCIAL]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:74` |
| (trava) trava-K3 · mensagens | Cobrança e NF ao cliente só pelo Zapp, modelo aprovado, janela, opt-out. Ligação inferida (hoje a régua manda WhatsApp fora do Zapp) | **[A CONSTRUIR]** (malha #34) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:261`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:294` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 30** (parte Finance): **"Enviar NF de venda e boleto"** — o anexo de tarefas marca a regra P39→P42; o robô do Faturamento que a executa é marcado P40 (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:502`). **[PARCIAL]** (malha #30) | Faturamento e Contas a Receber | Promo Finance V2 (quadro Faturamento) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:351`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:304` |
| **Regra 31** (P40): Finance → `aviso.financeiro.boleto` (boleto do cliente 1 dia antes, no dia e em atraso) → **"Cobrar boleto {n} — {cliente}"**; fecha com `titulo.pago`. Prazo: 1 dia antes, no dia e a cada dia de atraso (DD-42). Estado: **[PARCIAL]**: a régua de cobrança é agendada (`Promo_Finance_V2/supabase/migrations/20260822115000_agendar_regua_cobranca.sql`), mas o WhatsApp não passa pelo Zapp e nenhuma tarefa é criada (malha #45) | Financeiro – Contas a Receber + vendedor da carteira (Singu) | Promo Finance V2 (quadro Contas a Receber) | Sim (cópia); **aviso ao cliente e ao vendedor da carteira pelo Zapp** | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:352`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:303` |
| Tarefa de quadro sem número de regra: **"Baixa e conciliação (P40)"** | Financeiro – Contas a Receber | Finance (Contas a Receber) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:303` |
| Tarefa de quadro sem número de regra: **"Entregues sem faturamento (relatório semanal, DD-42)"** (o mesmo do robô de agenda `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:503`) | Financeiro – Faturamento | Finance (Faturamento) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:304` |

## P41 — Pagar e conferir frete

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Loggi Flow V2 · Logística · Frete a pagar | CT-e × cotação: igual → `pagamento.solicitado` de frete ao Finance; diferente → tarefa à logística. Quem: AUTO / GENTE (divergência) · Bitrix: Pagamentos Log 1226 · Robô: **[A CONSTRUIR]** | trava-D1 a trava-D14 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:462` |
| (ligação) Finance V2 · Contas a Pagar (todas as colunas) | "Também entram neste quadro, com as mesmas travas: frete (P41)…" — o pagamento do frete segue o fluxo listado em P23 | trava-T1 a trava-T9 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:482` |
| (trava) trava-D1 a trava-D14 · dinheiro | Valem para **qualquer saída**, inclusive frete (estados como em P23: trava-D1 **[DEFEITO]**; trava-D2, trava-D5, trava-D6, trava-D9 **[PARCIAL]**; trava-D3, trava-D4, trava-D7, trava-D8 **[A CONSTRUIR]**; trava-D10 a trava-D14 NÃO VERIFICADO) | ver estados | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:210`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:283-289` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| Tarefa de quadro sem número de regra: **"Pagar frete (P41)"** | Financeiro – Contas a Pagar (alçada como na regra 1: NÃO VERIFICADO para frete) | Promo Finance V2 (quadro Contas a Pagar) | Sim, aprovação de pagamento travada | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:302`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:258` |
| Tarefa do robô (sem número de regra): divergência CT-e × cotação → **tarefa à logística** | Logística | Loggi | NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:462` |

## P42 — Pós-venda

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Entregue | `pedido.entregue` (#30): tarefa pós-venda e NPS (regra 30). Robô: **[PARCIAL]**. Anexo marca P39 e P42 | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:339` |
| Champions V2.1 · Pedido · Pós-venda | NPS automático pelo Zapp; nota baixa → tarefa ao closer e ao coordenador. Quem: GENTE (conversa) · Bitrix: funil [0] Pós Venda · Robô: **[PARCIAL]** | trava-K3 (inferida) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:340` |
| (trava) trava-K3 · mensagens | NPS ao cliente só pelo Zapp, modelo aprovado. Ligação inferida | **[A CONSTRUIR]** (malha #34) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:261`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:294` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| **Regra 30** (P39→P42): **"Pós-venda: confirmar entrega e pedir NPS"**. Prazo: proposta 1 dia útil. Estado: **[PARCIAL]** (malha #30) | Closer | Champions (Comercial) | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:351`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:308` |
| Tarefa do robô (sem número de regra): nota baixa de NPS → tarefa ao closer e ao coordenador | Closer + coordenador comercial | Champions | NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:340` |

## P43 — Ocorrências e cancelamento

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Champions V2.1 · Pedido · Cancelamento solicitado | Só o coordenador comercial decide (trava-C1); motivo; sinal vira nota de crédito; `pedido.cancelado` (#33). Quem: GENTE · Bitrix: Pedidos Cancelados 1738 · Robô: **[A CONSTRUIR]** | trava-C1 a trava-C4 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:341` |
| Supply V2 · Compras · Pendências / OCF | Divergência (#21) → "Comunicar OCF ao fornecedor" 4 h (regra 22); OCF aberta segura o saldo. Robô: **[PARCIAL]**. Anexo marca P28 e P43 | trava-D8 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:392` |
| Supply V2 · Compras · Cancelamento solicitado | C1–C3; nunca excluir. Quem: GENTE · Bitrix: 1738 · Robô: **[DEFEITO]** (`exclusaoPedido.ts:9`) | trava-C1 a trava-C3 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:393` |
| Estoki V2 · Triagem · Reprovadas | Troca (OCF + Supply) ou conserto interno (quadro Conserto, herda 1744). Robô: **[A CONSTRUIR]**. Anexo marca P29 e P43 | trava-D8 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:436` |
| (trava) trava-C1 · cancelamento | Depois de `compra.criada` o cliente não cancela; exceção só pelo **coordenador comercial**. **Robô nunca cancela pedido sozinho** (RN-11, RPF A11) | **[A CONSTRUIR]**: sem guarda de cancelamento no Champions (busca sem resultado) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:248`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:291` |
| (trava) trava-C2 · cancelamento | Motivo obrigatório; **nada é excluído**; histórico permanente (RN-11, RN-36) | **[DEFEITO]**: o Supply deixa excluir pedido cancelado (`Promo_Supply_V2/src/features/pedidos/exclusaoPedido.ts:9`) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:249`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:291` |
| (trava) trava-C3 · cancelamento | Sinal pago vira **nota de crédito**, não estorno automático (RPF A11) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:250`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:291` |
| (trava) trava-C4 · cancelamento | Cancelar emite `pedido.cancelado` (#33) a todos; cada sistema mostra o custo do que já foi feito (compra paga, gravação feita) (malha #33) | estado NÃO VERIFICADO (fora da §2.4) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:251` |
| (trava) trava-C5 · cancelamento | Corrida/coleta: cancelar só com motivo, taxa avisada | **[CONSTRUÍDO]** (`Lalamove_V2/src/lib/__tests__/lalamoveReasons.test.ts`) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:252`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:292` |
| (trava) trava-C6 · cancelamento | Pagamento enviado não se cancela: vira estorno = novo pagamento com a coordenadora financeira | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:253` |
| (trava) trava-D8 · dinheiro | OCF aberta retém o saldo (RPF A4, RN-34) | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:221`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:288` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| Fila 32–41: `ocorrencia.aberta` → tarefa a **Compras e Estoque** (P43) | Compras; Estoque | Supply e Estoki (inferido pelos times) | NÃO VERIFICADO | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:360` |
| **Regra 22** (P28) também alimenta a OCF de P43: "Comunicar OCF ao fornecedor" — linha completa em P28. **[PARCIAL]** | Comprador da OC | Supply | Sim (cópia) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:343` |

## P44 — Comissão

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| (ligação) Finance V2 · Contas a Pagar (todas as colunas) | Comissão (`comissao.apurada` #32) entra no quadro Contas a Pagar com as mesmas travas. O catálogo **não tem coluna de robô própria** para comissão (nem no Champions) | trava-D1 a trava-D14; trava-T1 a trava-T9 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:482` |
| (trava) trava-D1 a trava-D14 · dinheiro | Valem para qualquer saída, **inclusive comissão** (estados como em P23) | ver P23 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:210`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:283-289` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| Fila 32–41: `comissao.apurada` → **"Pagar comissão"** (P44) | Financeiro (Contas a Pagar, inferido pelo quadro) | Promo Finance V2 | Sim, aprovação de pagamento travada (inferido: `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:258` vale para pagamento com alçada) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:358` |

## P45 — Recompra / rodízio

| Sistema · quadro · coluna | Gatilho → ação (robô) | Trava (estado no código) | Fonte |
|---|---|---|---|
| Singu V2 · Carteira · Prospect → Em rodízio → Na carteira, protegida → Proteção vencendo → Ex-cliente / volta ao rodízio | Rodízio `rotacionar_carteira` **[CONSTRUÍDO, SEM TESTE]**; avisos 90/60/30/15 dias pelo Zapp e teto de 100 por semana **[A CONSTRUIR]** (malha #40); vencimento AUTO, disputa GENTE (plano-D39); histórico **[CONSTRUÍDO, SEM TESTE]** (`src/hooks/useCarteira.ts:140`). Bitrix: 4488, 4490, 4738. Anexo marca P02/P45 | trava-K2 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:518` |
| (função) `rotacionar_carteira` · Singu | `Singu_V2/supabase/migrations/20260924181919_rodizio_bloco2_motor.sql:213` | **[CONSTRUÍDO, SEM TESTE]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:81` |
| (trava) trava-K2 · dados de cliente | Dono da carteira só muda pelo rodízio e pelas regras da carteira; robô não troca vendedor (DD-41, RN-19) | estado NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:260` |

| Regra / tarefa criada | Quem recebe (cargo/time) | Sistema onde aparece | No Zapp? / aviso | Fonte |
|---|---|---|---|---|
| Fila 32–41: `singu.carteira.transferida` e avisos de 90/60/30/15 dias → **"Proteger cliente"** (P45, DD-41) | Closer | Champions (inferido: tarefas do Comercial) | Avisos pelo Zapp (o robô da Carteira manda os avisos pelo Zapp, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:518`) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:359` |

---

## Regras e travas transversais

### Decisões do dono de 06/12/2026 citadas nos anexos

| Decisão | Texto (resumo fiel) | Fonte |
|---|---|---|
| DD-88 | Cada sistema tem um mini módulo de tarefas; o gatilho cria a tarefa para o próximo colaborador (ex.: Compras comprou na XBZ → "pagar fornecedor" no kanban do Financeiro); reaproveitar código e kanbans existentes; juntar kanban, tarefas e calendário, ligados e automáticos | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:8` |
| Complemento da DD-88 (tarefas) | Cada colaborador vê as suas tarefas no sistema do dia a dia; as mesmas aparecem no Zapp Web V2, editáveis e replicáveis | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:10`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:12-23` |
| Complemento da DD-88 (robôs) | "Kanbans com automações igual projetamos no Bitrix24 em todos os sistemas! Tipo o usuário moveu o card já faz o PIX — o mais rápido e automatizado possível! Precisamos trabalhar com um número reduzido de pessoas!" | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:9` |
| Quadros de cada sistema (decisões de 06/12) | Financeiro em três quadros no Finance (Contas a Pagar, Contas a Receber com crédito e cobrança, Faturamento); Manuseio é time próprio no Fast, separado da Gravação; os demais times em Champions, Supply, Design, Estoki, Loggi (Lalamove por dentro), DP V3 | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:15-22`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:296-312` |
| Alçada de pagamento | Até R$ 5.000 Clarkson Gabriel (Analista Financeiro); acima, só Danila Silva (Coord. Financeira); sobre o total da OC e a soma do dia (DD-43); sem teto (o de R$ 3.000 está revogado) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:17`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:218`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:225`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:322` |
| Comprovante | Enviado ao fornecedor uma vez, pelo Compras (DD-43) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:264`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:323` |
| Pagamento do fabricado | Saldo só depois da triagem aprovada; momento exato do 2º pagamento = DD-48 (pendente no anexo de tarefas) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:220`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:345` |
| Cobrança (31ª regra) | Entrou pelo detalhe do dono sobre cobrança: 1 dia antes, no dia e em atraso, com aviso ao cliente e ao vendedor da carteira (DD-42) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:352`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:354` |

### Motor de robôs por etapa (parte do `promo-tarefas`)

| Tema | Regra | Fonte |
|---|---|---|
| Um motor só | O motor fica no componente `promo-tarefas` (o mesmo da DD-88); a tabela `regras_tarefa` vira caso particular do robô (gatilho "evento recebido" + ação "criar tarefa") | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:13` |
| Formato | Robô = gatilho → condições (todas verdadeiras) → ações em ordem; mesmo modelo dos robôs de etapa e dos 170 BizProc do Bitrix, com três diferenças: sai pela API e pela tela; toda execução registrada; nenhum robô "só se alguém apertar" sem estar escrito (no Bitrix 81 de 170 eram manuais e o 4852 nunca rodou) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:14`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:27-34` |
| Gatilhos G1–G8 | Entrar na coluna; sair da coluna; criar cartão; mudar campo; vencer prazo (horas úteis); receber evento da malha; agenda (dia e hora fixos; o Bitrix não tinha nenhum); botão no cartão | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:38-47` |
| Horas úteis | Prazo sempre em horas úteis, com feriados e expediente da fonte única do DP V3 (`feriados` + `eh_dia_util_br`); vigia de prazos a cada minuto | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:49`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:281` |
| Ações A1–A13 | Mudar campo; mover; criar tarefa (no sistema de destino); emitir evento (outbox, HMAC); mensagem pelo Zapp (modelo aprovado, janela RN-17, opt-out #41); chamar função de negócio (só o sistema dono); esperar (com tempo-limite); se/senão (sem fórmula livre); atribuir responsável (fixo, papel, rodízio, carteira, alçada — sempre colaborador do DP V3); pedir aprovação; bloquear; avisar/escalar pela régua; gerar documento | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:53-67` |
| Catálogo de funções (A6) | `pagar_pix`/`pagar_boleto` [PARCIAL]; `gerar_cobranca` [PARCIAL]; `emitir_nf` [A CONSTRUIR]; `cotar_fornecedor`/`emitir_oc` [PARCIAL]; `cotar_frete`/`contratar_transportadora` [PARCIAL]; Lalamove [CONSTRUÍDO]/[CONSTRUÍDO, SEM TESTE]; `agendar_maquina` [CONSTRUÍDO]; `consultar_cnpj` [A CONSTRUIR]; `rotacionar_carteira` [CONSTRUÍDO, SEM TESTE]; `criar_acessos`/`revogar_acessos` [PARCIAL] | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:69-82` |
| Onde fica a regra | Tabela `robos` no banco do sistema dono do quadro (migration modelo com GRANT + RLS + policies): quadro, coluna, ordem, gatilho e configuração, condições, ações, `categoria` (`comum`/`sensivel`), `ativo`, `modo` (`ensaio`/`valendo`), `versao`, `criado_por_id`, `aprovado_por_id`, `rodar_se_movido_por_robo` (padrão não) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:86-92` |
| Versões | `robos_versoes`: toda mudança grava a versão anterior, quem e por quê; a execução registra qual versão rodou | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:93` |
| Tela "Robôs" | Engrenagem no topo da coluna, como no Bitrix; texto em português; montar = escolher em listas; não existe campo de código | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:94` |
| Quem edita | Coordenador do time dono do quadro (cargo no DP V3) e TI; regra `sensivel` (dinheiro, NF, cancelamento, dado de cliente, mensagem externa) só liga com 2ª aprovação (coord. financeira para dinheiro; diretor para o resto) — proposta; todo robô novo começa em ensaio | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:15`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:95` |
| O que o admin não muda | As travas, a lista de funções e os eventos da malha | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:96` |
| Como roda | Gatilho do banco grava `robo_execucoes` (pendente) no mesmo commit; disparo imediato (pg_net → `robos-run`) + pg_cron a cada minuto; lote com `FOR UPDATE SKIP LOCKED`; ação local na transação do passo; ação externa pela outbox; função com chave de idempotência; esperar grava `executar_em` | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:100-110` |
| Erro e reprocesso | Novas tentativas 30 s, 1, 2, 4, 8 min; na 5ª falha → "morto", alerta ao coordenador do quadro e à TI; botão "Reprocessar" com a mesma chave | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:111-112` |
| Ordem e cascata | Execuções do mesmo cartão uma de cada vez, na ordem; profundidade máxima 3; a mesma regra não roda duas vezes no mesmo cartão pelo mesmo gatilho; movimento de robô marcado `origem = robo` | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:115-116` |
| Sistemas sem rotina agendada | Design, Fast e Estoki têm 0 `cron.schedule` (Champions 37, Gifts 75, Loggi 28, Singu 25, DP 24, Supply 14, Zapp 13, Finance 10, Lalamove 6, contagem de 06/12); o `promo-tarefas` leva o próprio relógio | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:117` |
| Ensaio, desligar, desfazer | Ensaio de 5 dias úteis (proposta), robô sensível não pula; desligar por robô, quadro, sistema e tipo de ação (ex.: "pagamento automático desligado"); desfazer até 24 h: campo e movimento sim; tarefa sim (vai para `cancelled`); evento compensa; mensagem não; PIX/boleto não (estorno = novo pagamento com a coord. financeira); NF não pelo robô (trava-F8); corrida compensa (cancelar com motivo) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:143-155` |
| Motores que já existem (reaproveitar) | Base do formato: Champions `automation_workflows`/`automation_runs` + `execute-workflow` + `AutomationBuilder.tsx` [PARCIAL, só roda por clique]; grafo com aprovação e segregação: Supply `workflow_*` + `check_workflow_sod` [PARCIAL]; pausa para aprovação: Fator X `workflow-engine-v2` [CONSTRUÍDO, SEM TESTE]; outbox: Champions `webhook-outbox-drain` [CONSTRUÍDO] e Supply `process-outbox` [CONSTRUÍDO, SEM TESTE]; inbox HMAC: Zapp e Supply [CONSTRUÍDO, SEM TESTE]; reprocesso: Singu, Estoki, Finance [PARCIAL]; "parado N dias": Champions `stage_inactivity_rules` [CONSTRUÍDO]; prazo por data: Supply `kanbanSla.ts` e Zapp aviso a cada minuto [CONSTRUÍDO]; alçada: Finance e Supply [PARCIAL]; Loggi `business_rules` roda no navegador — não serve de base | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:159-172` |

### Idempotência, fila e registro

| Tema | Regra | Fonte |
|---|---|---|
| Idempotência do robô | Evento recebido `(origem, evento_id)`; execução `robo_id:versao:cartao_id:gatilho_id`; passo `execucao_id:n_passo`; **fato de negócio** `compra_id:parcela`, `pedido_id:remessa`, `pedido_id:volume` — dois robôs, ou robô e pessoa, nunca pagam a mesma parcela nem emitem a mesma NF duas vezes; o Asaas recebe a mesma chave (`idempotency_key`, já obrigatória em `asaas-proxy/index.ts:733-760`) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:119-126` |
| Idempotência da tarefa | Três travas: `evento_id` em `tarefa_inbox` com chave única; `chave_idempotencia` = `regra_id:evento_id` ou `regra_id:chave_de_negocio`; conclusão por evento idempotente | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:164`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:204` |
| Fila de saída | Outbox com nova tentativa e "morto" (padrão Supply `process-outbox`, 2ⁿ × 30 s, morto após 5; Champions `webhook-outbox-drain`, 5 tentativas com teste de contrato) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:130` |
| Entrada | `tarefas-inbox`/`robos-inbox` com HMAC `x-webhook-signature` + `x-timestamp` | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:131`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:183` |
| Reprocesso visível | Modelo `crm_automation_reprocess_queue` do Singu (`max_retries`, `next_retry_at`, `last_error`) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:132` |
| Painel de exceções por quadro | Robôs mortos, cartões bloqueados por trava, esperas vencidas: a única tela que o coordenador precisa olhar todo dia | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:133` |
| Registro RN-36 | `robo_execucoes` e `robo_execucao_passos` só de inclusão (gatilho recusa UPDATE/DELETE), 5 anos, copiados para a trilha de auditoria selada por hora (plano 23, [A CONSTRUIR]); cada passo guarda robô, versão, gatilho, quem causou, antes/depois, trava que passou ou barrou, resposta externa sem segredo, duração; linha do tempo no cartão | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:137-139` |
| "Sem evento, sem tarefa" | 27 de 45 eventos da malha estão [A CONSTRUIR]; a regra só dispara quando o evento nascer; não se cria tarefa lendo o banco de outro sistema | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:206`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:611` |
| Sistema não mexe no banco do outro | Robô do Supply não paga: emite `pagamento.solicitado`; toda mensagem sai pelo Zapp; tudo registrado (RN-36) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:18` |

### Travas: princípio e estado no código (§2.4)

| Tema | Regra | Fonte |
|---|---|---|
| Princípio | A trava mora na função que executa, no sistema dono, dentro do banco (`SECURITY DEFINER` com `SET search_path` e checagem de quem pede); mover o cartão só **pede**; trava que falha → "Bloqueado: <trava>" + tarefa de desbloqueio; nenhuma trava é configurável pela tela Robôs (mudar trava = PR no sistema dono, com o dono avisado) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:16`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:178-183` |
| Estado das travas | trava-D1 [DEFEITO]; trava-D2 [PARCIAL]; trava-D3 e trava-D4 [A CONSTRUIR]; trava-D5 [PARCIAL]; trava-D6 [PARCIAL]; trava-D7 e trava-D8 [A CONSTRUIR]; trava-D9 [PARCIAL]; trava-F1 a trava-F10 [A CONSTRUIR]; trava-C1 a trava-C3 [A CONSTRUIR], com trava-C2 [DEFEITO]; trava-C5 [CONSTRUÍDO]; trava-K1 [A CONSTRUIR]; trava-K3 [A CONSTRUIR]; trava-O2 [PARCIAL]; trava-O3 [A CONSTRUIR]; trava-O4 [PARCIAL]; trava-O6 [CONSTRUÍDO]. **Sem estado na §2.4 (NÃO VERIFICADO):** trava-D10 a trava-D14, trava-C4, trava-C6, trava-K2, trava-K4 a trava-K7, trava-O1, trava-O5, trava-O7 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:281-297` |

### Tarefas: componente, sincronia e avisos

| Tema | Regra | Fonte |
|---|---|---|
| Componente único | Tarefas do Zapp Web V2 ("WorkItem", nota 8,5; 72 testes + 2 de ponta a ponta) + quatro peças: colunas configuráveis (Champions), prazo e alerta (Supply), checklist (DP V3), limite por coluna e raias (Fast); delegar, comentários, anexos e recorrência vêm dos pedidos do Zapp e do formato do Champions | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:27`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:55`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:87-105` |
| Inventário (contexto) | 14 kanbans avaliados (Zapp 8,5; Fast 7,5; Champions 7,5; DP 7,0; Supply 6,5; Loggi 6,0; Gifts 6,0; Sicoob 5,5; Finance 5,0; Estoki 5,0; Lux 5,0; Singu 4,5; Sentinela 4,0; Task Gifts 2,0); Design, Lalamove, Hello, Visão e Fator X sem kanban de tarefas; calendários (Fast 9,0 por máquina) e três fontes de feriado hoje | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:53-70`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:74-85` |
| Compartilhamento | Cópia versionada: repositório-fonte `promo-tarefas` copiado para `src/vendor/promo-tarefas/` de cada sistema, com `.promo-tarefas.lock` e checagem de hash que reprova edição local; sem pacote npm privado, monorepo nem submódulo | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:113-134` |
| Modelo da tarefa | Tabela `public.tarefas` no sistema dono (campos fixos: responsável = colaborador do DP V3, status `backlog/todo/doing/waiting/done/cancelled`, prazo em horas úteis, ids universais, `regra_id`, `conclusao` `manual/por_evento/no_dono`, `campos_travados`, `versao`, `chave_idempotencia`) + tabelas de checklist, comentários, anexos, eventos, quadros/colunas, `regras_tarefa`, recorrências | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:136-175` |
| Como o gatilho cria a tarefa | Origem emite evento pela outbox; destino (`tarefas-inbox`) confere HMAC, guarda o evento, lê `regras_tarefa`, avalia condição, monta tarefa, `INSERT … ON CONFLICT DO NOTHING`, emite `tarefa.criada` para o Zapp | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:179-190` |
| Dono da regra | O sistema **de destino** (sabe prazo, responsável e checklist); edita o coordenador do time de destino (tela "Regras") e a TI; campos da regra: evento, condição, tipo e título-modelo, time, responsável (fixo/papel/rodízio/carteira/alçada), prazo, checklist, conclusão, prioridade, ativa | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:30`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:192-203` |
| Fechar sozinha | Com `evento_conclusao`, o inbox conclui a tarefa aberta da mesma chave (ex.: `pagamento.efetuado` fecha "Pagar fornecedor" e abre "Enviar comprovante") | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:205` |
| Sincronia Zapp | Dono → Zapp por eventos assinados (aplica só se versão maior); Zapp → dono por comando com `versao_esperada` e `comando_id`; o dono vence sempre (409 + "reaplicar"); fora do ar → `pendente_envio`; `updated_at` não decide | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:208-239` |
| Replicar | Da conversa ("Criar tarefa para…") nasce no sistema do time de destino; de uma tarefa, cria filha com `tarefa_mae_*`; "duplicar para mim" cria tarefa pessoal; replicar nunca move | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:241-252` |
| Travado no Zapp | Aprovar/pagar (Finance), crédito (Finance), desconto acima da alçada (Champions/Gifts), recebimento/triagem/contagem (Estoki), primeira peça e aceitar/devolver O.S. (Fast/Design), emitir NF e despachar (Finance/Estoki/Loggi), prazo/tipo/ids/valor de tarefa de regra; responsável só por coordenador | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:254-267` |
| Permissões (RN-30) | Colaborador vê as suas; coordenador as do time; diretoria todas; segredo por par de sistemas; o dono confere sempre; `campos_visiveis` por papel | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:269-274` |
| Calendário | Agenda do colaborador a partir do `TasksAgendaMode` + Google Agenda + vista do `ActivityCalendar` do Champions; agenda de recursos no Fast; data-limite de entrega/despacho como eventos; feriados com fonte única no DP V3 | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:276-281` |
| Avisos (régua da Parte 5.11) | O dono calcula a faixa; o Zapp avisa. Prestes a vencer (2 dias antes) → responsável; hoje e vencido → + coordenador; atrasado (+2) e risco iminente (+3) → + direção; +10/+15/+30 → coordenador e direção; estouro da RN-16 → gestor da área e "Atrasado" na linha do tempo; aviso interno não segue a janela RN-17; fora do expediente vai para a próxima hora útil (exceto urgente) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:285-287` |
| Task Gifts | Só lê `tarefa.concluida`/`tarefa.cancelada` (pontos; atraso perde pontos por dia; bônus antes do prazo); não cria, não guarda, não aprova; gamificação de vendas fica no Champions (plano-D24); usa colaborador do DP V3; `task_scores` e `position_task_templates` reaproveitados (modelos por cargo viram regras recorrentes no sistema dono) | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:289-294` |

### Contagens

| O quê | Número | Fonte |
|---|---|---|
| Catálogo de robôs | **122 linhas de robô em 21 quadros de 12 sistemas** (120 linhas de tabela + Lalamove e Carteira); pela primeira marca: [CONSTRUÍDO] 12 · [CONSTRUÍDO, SEM TESTE] 1 · [PARCIAL] 47 · [A CONSTRUIR] 57 · [DEFEITO] 4 · 1 coluna sem robô (Realizando, no Design); por quem decide: AUTO 80 (66 %) · GENTE 34 (28 %) · FÍSICO 8 (7 %) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:546` |
| Regras gatilho → tarefa | **31 regras**: 0 [CONSTRUÍDO] · 1 [CONSTRUÍDO, SEM TESTE] (10) · 13 [PARCIAL] (4, 7, 8, 9, 16, 17, 18, 22, 23, 26, 27, 30, 31) · 17 [A CONSTRUIR] (1, 2, 3, 5, 6, 11, 12, 13, 14, 15, 19, 20, 21, 24, 25, 28, 29) · 0 [DEFEITO]; próximas da fila: 32 a 41 | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:354-367` |

### Toques manuais por pedido (estimativa, não medição)

Pedido-padrão: 2 itens (1 fabricado personalizado com sinal e saldo, 1 pronta entrega de importadora com gravação interna), cliente recorrente, frete por transportadora (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:552`).

| Fase | Passos | Antes | Depois | O que sobra para gente | Fonte |
|---|---|---|---|---|---|
| Lead e orçamento | P03–P13 | 16 | 5 | Distribuir o lead, montar o orçamento, criar a arte, aprovar a arte, revisar e enviar | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:556` |
| Pedido, crédito e formalização | P14–P19 | 12 | 2 | Decidir crédito (quando exigido) e confirmar a formalização | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:557` |
| O.S. e compra | P20–P22 | 19 | 4 | Fechar a O.S., escolher o fornecedor do fabricado, aprovar O.S. para compra, confirmar o pedido com o fornecedor do fabricado | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:558` |
| Pagamento (3 parcelas) | P23 | 27 | 3 | Um movimento por parcela (mover = aprovar e pagar) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:559` |
| Fornecedor, primeira peça e coleta | P24–P27 | 15 | 3 | Aprovar a primeira peça e tratar exceção de frete | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:560` |
| Recebimento, triagem e armazenagem | P28–P30 | 12 | 3 | Bipar, triar e guardar | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:561` |
| Gravação e manuseio | P31–P33 | 24 | 10 | Confirmar agenda, gravar, primeira peça, perdas, embalar (5 por item) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:562` |
| Expedição, NF, transporte e entrega | P34–P39 | 22 | 4 | Contar e lacrar, liberar a NF (fase inicial), entregar ao motorista | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:563` |
| Cobrança, frete, pós-venda e comissão | P40–P45 | 11 | 3 | Aprovar frete e comissão; conversa de pós-venda | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:564` |
| **Total** | | **~158** | **~37** | **−121 toques (−77 %)**; dos 37, ~19 decisões e ~15 atos físicos; ~4 h a menos por pedido (a ~2 min por toque); com 100 pedidos/mês ≈ 400 h ≈ 2,5 pessoas — volume real de pedidos NÃO MEDIDO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:19`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:565-567` |

Por papel (o que o robô assume e o que sobra): Diretor, Coord. TI/Processos, Analista Financeiro, Coord. Financeira, Analista de crédito, Analista e Coord. de Compras, Coord. Arte-Criação, Coord. Gravação, Closer, Logística, Expedição e estoque, DP/TI (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:571-584`).

### Ordem de construção

| Onda | Robôs (anexo de automação) | Tarefas (anexo de tarefas) | Fonte |
|---|---|---|---|
| 0 | Motor no `promo-tarefas` (tabelas, gatilho na transação, `robos-run`, vigia em horas úteis, outbox/inbox HMAC, ensaio/desligar/desfazer, tela "Robôs", registro RN-36); +1,5 | Repositório `promo-tarefas` a partir do Zapp (adaptador, responsável do DP V3, quadros/colunas, checklist, comentários, anexos, `horasUteis.ts`, migration modelo, `tarefas-api`/`tarefas-inbox`, cópia + hash); 3 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:594`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:377` |
| 1 | Exemplo do dono com todas as travas de dinheiro: chave PIX no Singu (#44) + 24 h + vídeo; `pagamento.solicitado` do Supply (desligar `auto_create_pagamento_on_delivery`); Contas a Pagar com "mover = aprovar"; `pagar_pix` com trava-D1 a trava-D14; `pagamento.efetuado` + comprovante; registro mínimo de OCF; saldo por `triagem.ok`; +2,5 | Regra do dono Supply → Finance (`pagamento.solicitado`, "Pagar fornecedor", `pagamento.efetuado` fecha e abre "Enviar comprovante"); 2,5 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:595`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:378` |
| 2 | Gateway mínimo de mensagens do Zapp; avisos da régua; "pode fechar" → tarefa; +1 | Cópia no Zapp para todos + replicar + avisos; 1,5 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:596`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:379` |
| 3 | Comercial e artes (Leads, Funil, Pedido, Orçamentos, primeiros quadros do Design, crédito e cobrança do sinal); +1,5 | Regras 3–15; Design ganha o primeiro quadro; 3 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:597`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:380` |
| 4 | Compras → operação (Supply, Loggi, Lalamove, Estoki, Fast, 50 estações e fuso); +2 | Regras 16–27; 3,5 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:598`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:381` |
| 5 | Faturamento com F1–F10 (depois de RN-18 × plano-D16), expedição, cobrança, frete, comissão, pós-venda, DP, Carteira; +1,5 | Regras 28–31 e 32–41; recorrentes por cargo; tarefa avulsa da diretoria; 2,5 | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:599`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:382` |
| 6 | Desligar robôs do Bitrix por quadro após 2 semanas em ensaio e em paralelo; +0,5 | Task Gifts lendo `tarefa.concluida`; limpar `bitrix_task_id`; 1 (+0,5 para desligar o Bitrix por time) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:600`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:383-384` |
| Total | ≈ 10,5 unidades extras (ondas 3 e 4 em paralelo) | ≈ 17,5 unidades | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:602`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:386` |

"Pronto" em cada onda = PR mergeada + deploy + um cartão real movido e o robô executado, visto no registro (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:590`) / uma tarefa real criada pelo gatilho e vista no sistema dono e no Zapp (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:373`).

### Riscos

| Risco | Como evitar | Fonte |
|---|---|---|
| Robô paga errado (fraude, chave trocada, duplicidade) | Travas na função do Finance; chave `compra:parcela`; 24 h + vídeo; interruptor de pagamento automático | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:608` |
| Coordenador monta regra errada | Listas fechadas, ensaio obrigatório, versão e desfazer; 2ª aprovação para sensível | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:609` |
| Cascata de robôs | Profundidade 3; uma execução por gatilho; `origem = robo` | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:610` |
| Eventos da malha não existem (27 de 45) | Cada onda entrega evento + robô/regra juntos, na ordem da espinha | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:611`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:392` |
| Serviço externo fora (Asaas, Bling, transportadora, Lalamove) | Fila, "morto" com alerta, reprocessar com a mesma chave | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:612` |
| Equipe para de olhar | Painel de exceções; régua escala | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:613` |
| Motor no navegador (Loggi) | Motor só no banco/Edge Function | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:614` |
| Design, Fast e Estoki sem rotina agendada | Vigia próprio do `promo-tarefas` | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:615` |
| Lovable/agente edita a cópia `vendor` | Checagem de hash; travas fora da cópia; regra no AGENTS.md | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:616`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:393`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:401` |
| Duas casas para a mesma regra | `robos` é a casa das regras de quadro; motores antigos emitem eventos e migram por quadro; `regras_tarefa` só cria tarefa | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:617`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:399` |
| Conflito Zapp × dono; cópia do Zapp vira segundo dono | Versão do dono, 409, "reaplicar"; `campos_travados`, `conclusao = no_dono/por_evento` | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:394-395` |
| Responsável sem cadastro no DP V3 (DP sem fila de eventos, V4-14) | Fila de colaboradores (#39) antes da onda 1; enquanto isso, API do DP | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:396` |
| Três fontes de feriado | Fonte única DP V3 na onda 0 | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:397` |
| Mudança grande no Zapp | Seletor começa em "Pessoais"; "Todos" opcional por 2 semanas | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:398` |
| Duas bibliotecas de arrastar | Aceitável; trocar só se o tamanho medido pesar | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:400` |

### Decisões que ainda dependem do dono (citadas nos anexos)

1. Emissão de NF automática só depois de decidido o conflito **RN-18 × plano-D16** (natureza da operação); até lá, 1 clique do Faturamento (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:621`).
2. Escolha automática de fornecedor (pronta entrega) e de transportadora ("mais barato dentro do prazo"): até que valor sem pessoa? (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:622`).
3. Segunda aprovação para ligar robô sensível (coord. financeira para dinheiro; diretor para o resto) — proposta (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:623`).
4. Prazos sem regra: montagem do orçamento (divergência 7 do BX-B2), triagem, manuseio e expedição (plano-D51), primeira peça e O.S. no Fast (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:624`); e os marcados "Proposta" na §3 do anexo de tarefas (4 h úteis para comprovante, primeira peça e O.S. no Fast; 1 dia útil para títulos, despacho e pós-venda) (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:406`).
5. Quem faz a videochamada de troca de chave: Financeiro (proposta) ou Compras (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:625`).
6. Feriados e expediente com o DP V3 como dono único (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:405`).
7. Continuidade do Task Gifts só como pontuação (reabre o TG-01) (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:407`).
8. Momento exato do 2º pagamento do fabricado: DD-48 marcada pendente no anexo de tarefas (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:345`); prazo de revisão de layout DD-84 pendente (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:327`).

### Divergências encontradas nesta extração

| # | Divergência | Fonte |
|---|---|---|
| 1 | Nome do evento do Lux para o Singu: `empresa.icp_captada` (anexo de automação) × `empresa.icp_encontrada` (jornada) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:511`, `capitulos/03-JORNADA-DO-PEDIDO.md:147` |
| 2 | Regra 30: o anexo de tarefas marca P39→P42; o robô do Faturamento que envia NF de venda e boleto é marcado P40 | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:351`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:502` |
| 3 | Alçada: o fluxo "mover para Pagar" diz "≤ R$ 5.000: Clarkson **ou** Danila"; a regra 1 e a trava-D5 dizem "até R$ 5.000 Clarkson; acima, só Danila" (compatíveis se Danila também puder aprovar abaixo de R$ 5.000; o anexo de tarefas não diz) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:198`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:218`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:322` |
| 4 | Prazo 4/24/48 h: usado para montar orçamento no Funil (`capitulos/anexo-AUTOMACAO-POR-ETAPA.md:322`) e para follow-up na regra 8 (`capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:329`); o próprio anexo aponta a divergência 7 do BX-B2 e pede decisão | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:322`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:624` |
| 5 | Comissão (P44) tem regra só na fila 32–41 e nenhuma coluna de robô própria; o pagamento entra no quadro Contas a Pagar por citação em texto | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:482`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:358` |
| 6 | P32b (gravação externa) não tem nenhuma regra de tarefa, só a cotação por técnica no Supply e a trava de coleta liberada | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:385`, `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:193-194` |

---

## Itens sem passo

| Item | Tipo | Estado | Fonte |
|---|---|---|---|
| Finance · Contas a Pagar · (agenda) toda segunda 07 h: contas da semana ao Financeiro pelo Zapp (#45); passo "—" | robô | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:480` |
| Fila 32–41: `aviso.financeiro.contas_da_semana` (segunda, 07 h) | tarefa (fila) | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:363`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:302` |
| Finance · Contas a Pagar · "Boleto a pagar vencendo" | tarefa de quadro | NÃO VERIFICADO | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:302` |
| Finance · Contas a Pagar recebe também **vale** (plano-D26) e **reembolso**, com as mesmas travas | robô (citação) | NÃO VERIFICADO | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:482` |
| DP V3 · Admissão · Solicitação de vaga: aprovação do chefe → diretor (Bitrix: lista 2019, "Solicitação de Contratação") | robô | **[PARCIAL]** (`supabase/migrations/20260402112748_…sql:3`) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:524` |
| DP V3 · Admissão · etapas com checklist obrigatório (Bitrix: Contratação 1556) | robô | **[CONSTRUÍDO]** (`src/components/admissoes/AdmissoesKanban.tsx` + teste) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:525` |
| DP V3 · Admissão · Concluída: `colaborador.criado` (#39) → criar acessos em todos os sistemas; perfil do Zapp pelo cargo (RN-30) | robô | **[PARCIAL]** (`disparo-webhooks` sem assinante) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:526` |
| DP V3 · Desligamento · Solicitado: `colaborador.desligado` → revogar acessos, transferir carteira (RN-19), redistribuir tarefas abertas ao coordenador (AUTO, TI confirma) | robô | **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:527` |
| DP V3 · Ausências/férias · Aprovada: aprovação chefe → RH → diretor; calendário e redistribuição automática das tarefas do ausente (Bitrix: Férias 1258, lista 27) | robô | **[PARCIAL]** (férias com aprovação; redistribuição não) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:528` |
| DP V3 · Vales · Em aberto: pedido → `pagamento.solicitado` ao Finance (Bitrix: Folha 1798) | robô | **[PARCIAL]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:529` |
| DP V3 · (feriados): fonte única dos prazos de todos os robôs (`feriados`, `eh_dia_util_br`) | robô | **[CONSTRUÍDO]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:530` |
| Função `criar_acessos` / `revogar_acessos` (DP V3 dispara) | função | **[PARCIAL]** (`disparo-webhooks` sem assinante, malha #39) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:82` |
| Fila 32–41: `colaborador.criado` → TI "Criar acessos"; `colaborador.desligado` → TI "Revogar acessos" | tarefa (fila) | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:361` |
| Quadro DP / RH: admissão, desligamento, acessos, férias | quadro de tarefas | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:22`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:312` |
| Zapp · Gateway de mensagens (ação A5): recebe pedido assinado, aplica modelo, janela e opt-out, devolve `mensagem.status` (#34) (Bitrix: 4556, 4566, 4602) — serve a todos os passos | robô | **[A CONSTRUIR]** (0 de 102 etapas; `public-api` responde 410) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:538` |
| Zapp · Minhas tarefas: avisos pela régua; conclusão por evento — serve a todos os passos | robô | **[CONSTRUÍDO]** aviso a cada minuto (`20260928140100_tasks_notify_due_cron.sql:6`); cópia dos sistemas **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:539` |
| Zapp · Conversa → tarefa: "promessa vira tarefa"; "Criar tarefa para…" outro time (GENTE, 1 clique) | robô | **[CONSTRUÍDO]** promessa (`PromessaTarefaRascunho.tsx`); replicar **[A CONSTRUIR]** | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:540`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:243-248` |
| Zapp · Encerramento e satisfação: encerra conversa parada; pesquisa CSAT (Bitrix: Canal Aberto) | robô | **[CONSTRUÍDO]** (`auto-close-conversations/index.test.ts`, `CSATAutoConfig.test.tsx`) | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:542` |
| Fila 32–41: tarefas recorrentes por cargo (modelos do Task Gifts levados ao sistema dono) | tarefa (fila) | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:366`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:294` |
| Fila 32–41: tarefa avulsa humana (delegação do diretor: 107 tarefas desde 01/10, BX-B3), em qualquer sistema ou no Zapp, sem regra | tarefa (fila) | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:367` |
| Task Gifts: só lê `tarefa.concluida`/`tarefa.cancelada` para pontuar | consumidor de tarefas | — | `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md:289-294` |
| Próximos passos do anexo de automação: (1) Onda 1 (PIX ao mover o cartão, com todas as travas); (2) corrigir o fluxo n8n "PIX - Validacao" que marca todas as chaves como validadas; (3) montar o motor no `promo-tarefas` a partir do `execute-workflow` do Champions | plano | — | `capitulos/anexo-AUTOMACAO-POR-ETAPA.md:627-631` |
