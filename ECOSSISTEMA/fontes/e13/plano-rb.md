# Plano de replicação do Bitrix24 — cartões RB por passo, ondas, lotes de migration e travas (extração para a v1.3)

> Fonte única: `capitulos/anexo-PLANO-REPLICACAO-BITRIX.md` (540 linhas, lido inteiro em 06/12/2026). "Linha no anexo" = número da linha nesse arquivo. Nomes de passo: índice da jornada em `capitulos/03-JORNADA-DO-PEDIDO.md` linhas 60-108. Somente extração: nada foi verificado em código ou banco; o que o anexo marca como NÃO VERIFICADO continua assim.
>
> Como foi feito: um script leu as tabelas de cartões do anexo (ID, repositório, tamanho, colunas "Depende" e "Dono", e todo `P-nn` citado na linha do cartão); o resumo de 1 linha e o passo deduzido foram escritos à mão a partir do texto do cartão. Regras gatilho → tarefa `R-nn` citadas no cartão foram convertidas em passo pela tabela do `anexo-TAREFAS-KANBAN-CALENDARIO.md` §3 (linhas 320-350) e contam como "(deduzido)".
>
> Legenda: **(deduzido)** = o cartão não cita esse passo, o passo foi deduzido pelo assunto ou pela regra `R-nn`. **Migration?** = flag "DDL" da coluna "Dono" do anexo (PR fica aberta até o dono aprovar); quando o anexo não marca, o texto do cartão foi lido e a dedução vem marcada. Siglas de repositório: anexo linha 25.

## Cartões por passo

### P01 — achar e cadastrar a empresa

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-014 | Fila de saída do Singu (`empresa.*`, `contato.*`, `responsavel.alterado`) + leitura assinada filtrada, sem chave de administrador (deduzido) | 1 | Singu_V2 (SI) | Sim (DDL) | RB-004 · Singu #554 e #552 abertas: alinhar | 64 |
| RB-051 | Consulta automática de CNPJ no cadastro do Singu (Receita/CNPJá/Sintegra) + trava de CNPJ único | 2 | Singu_V2 (SI) | Sim (DDL) — outras flags: $ (CNPJá); SEG | — | 110 |
| RB-153 | Saída do Lux para o Singu: empresas, decisores e fornecedores captados (só dado profissional público), com dedupe; Lusha pela API oficial (deduzido) | 6 | Promo_Lux_V2 (LX) | Não marcado — outras flags: $ (créditos de API) | RB-014, RB-051 | 250 |
| RB-154 | Singu recebe `empresa.icp_captada`: estados 'contato já cadastrado'/'departamento não encontrado' e lista-alvo de cargos (deduzido) | 6 | Singu_V2 (SI) | Sim (DDL) | RB-153 | 251 |
| RB-157 | Coletores que faltam no Lux (Facebook, transportadoras, colaboradores de concorrentes e fornecedores), só dado profissional público (deduzido) | 6 | Promo_Lux_V2 (LX) | Não marcado — outras flags: $; DEC-14 (parecer LGPD para a 1816) | RB-153 | 254 |

Total no passo: 5 cartões (citam o passo: 1; deduzidos: 4).

### P02 — distribuir carteira

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-014 | Fila de saída do Singu (`empresa.*`, `contato.*`, `responsavel.alterado`) + leitura assinada filtrada, sem chave de administrador (deduzido) | 1 | Singu_V2 (SI) | Sim (DDL) | RB-004 · Singu #554 e #552 abertas: alinhar | 64 |
| RB-050 | Contato novo herda o responsável da empresa no Singu (deduzido) | 2 | Singu_V2 (SI) | Sim (DDL) | — · Singu #557 (rodízio) em andamento: não mexer no rodízio | 109 |
| RB-224 | Adoção do promo-tarefas no Singu: quadro 'Carteira' com avisos de proteção a 90/60/30/15 dias pelo Zapp e devolução à fila (deduzido) | 2 | Singu_V2 (SI) | Sim (DDL) | RB-003, RB-218 · Singu #557 (rodízio) antes | 113 |

Total no passo: 3 cartões (citam o passo: 0; deduzidos: 3).

### P03 — prospecção

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-052 | Origem do cliente em lista fechada (14 origens) no Singu, lida pelo Champions | 2 | Singu_V2 (SI) | Sim (DDL) | — | 111 |
| RB-153 | Saída do Lux para o Singu: empresas, decisores e fornecedores captados (só dado profissional público), com dedupe; Lusha pela API oficial (deduzido) | 6 | Promo_Lux_V2 (LX) | Não marcado — outras flags: $ (créditos de API) | RB-014, RB-051 | 250 |
| RB-157 | Coletores que faltam no Lux (Facebook, transportadoras, colaboradores de concorrentes e fornecedores), só dado profissional público (deduzido) | 6 | Promo_Lux_V2 (LX) | Não marcado — outras flags: $; DEC-14 (parecer LGPD para a 1816) | RB-153 | 254 |

Total no passo: 3 cartões (citam o passo: 1; deduzidos: 2).

### P04 — lead (site e demais canais)

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-027 | `lead.criado` com dedupe no Singu, fila única do coordenador comercial e triagem (fornecedor, cliente, sem perfil) (deduzido) | 2 | Singu_V2 (SI) | Sim (DDL) — outras flags: DEC-07 | RB-014 | 86 |
| RB-028 | Oportunidade com as tarefas 'Distribuir lead' (R-03) e 'Primeiro contato' em 1 h útil (R-04); SLA de lead 8 h → 1 h útil (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-027, RB-049, RB-005 | 87 |
| RB-029 | Ligação de entrada de número desconhecido vira `lead.criado`; toda ligação vira interação do contato no Singu (não vai ao Bitrix) (deduzido) | 2 | Hello_V3 (HE) | Sim (DDL) | RB-027 · Hello #636 | 88 |
| RB-031 | Conversa nova de número desconhecido no Zapp vira `lead.criado`, com nome e empresa só como sugestão para a triagem (deduzido) | 2 | Zapp_Web_V2 (ZA) | Sim (DDL) | RB-027 · Zapp #3663 desliga o `crm.lead.add` (não duplicar) | 90 |
| RB-032 | Pedido de orçamento do site vira `lead.criado` assinado no Singu, com itens e vendedor da carteira (deduzido) | 2 | Promo_Brindes_V1 (SITE) | Não marcado | RB-027 | 91 |
| RB-049 | Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite na agenda do vendedor (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-003 | 108 |
| RB-052 | Origem do cliente em lista fechada (14 origens) no Singu, lida pelo Champions | 2 | Singu_V2 (SI) | Sim (DDL) | — | 111 |

Total no passo: 7 cartões (citam o passo: 1; deduzidos: 6).

### P05 — atendimento / primeiro contato

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-027 | `lead.criado` com dedupe no Singu, fila única do coordenador comercial e triagem (fornecedor, cliente, sem perfil) (deduzido) | 2 | Singu_V2 (SI) | Sim (DDL) — outras flags: DEC-07 | RB-014 | 86 |
| RB-028 | Oportunidade com as tarefas 'Distribuir lead' (R-03) e 'Primeiro contato' em 1 h útil (R-04); SLA de lead 8 h → 1 h útil (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-027, RB-049, RB-005 | 87 |
| RB-029 | Ligação de entrada de número desconhecido vira `lead.criado`; toda ligação vira interação do contato no Singu (não vai ao Bitrix) (deduzido) | 2 | Hello_V3 (HE) | Sim (DDL) | RB-027 · Hello #636 | 88 |
| RB-030 | As 5 linhas da operadora no Hello configuradas por segredo, com verificação de saúde do tronco (deduzido) | 2 | Hello_V3 (HE) | Não marcado — outras flags: SEG; DEC-17 | — | 89 |
| RB-031 | Conversa nova de número desconhecido no Zapp vira `lead.criado`, com nome e empresa só como sugestão para a triagem (deduzido) | 2 | Zapp_Web_V2 (ZA) | Sim (DDL) | RB-027 · Zapp #3663 desliga o `crm.lead.add` (não duplicar) | 90 |
| RB-049 | Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite na agenda do vendedor (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-003 | 108 |
| RB-052 | Origem do cliente em lista fechada (14 origens) no Singu, lida pelo Champions | 2 | Singu_V2 (SI) | Sim (DDL) | — | 111 |
| RB-150 | Cada mensagem do Zapp vira `interacao.registrada` no histórico do contato no Singu (deduzido) | 5 | Zapp_Web_V2 (ZA) | Sim (DDL) — outras flags: SEG; DEC-17 | — | 238 |

Total no passo: 8 cartões (citam o passo: 1; deduzidos: 7).

### P06 — oportunidade

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-028 | Oportunidade com as tarefas 'Distribuir lead' (R-03) e 'Primeiro contato' em 1 h útil (R-04); SLA de lead 8 h → 1 h útil (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-027, RB-049, RB-005 | 87 |

Total no passo: 1 cartões (citam o passo: 0; deduzidos: 1).

### P07 — orçamento

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-034 | Validade do orçamento em 7 dias (sem cair para 30) e desconto padrão de 15% (deduzido) | 2 | Promo_Gifts_V4 (GI) | Sim (DDL) | — · Gifts #4492 e #4519 mexem na validade: conferir antes; se cobrirem, o cartão fica só com o desconto | 93 |
| RB-035 | Fila 'Solicitações' de orçamento com prioridade Alta/Média/Baixa e prazo 4/24/48 h para sair da fila, com alerta (deduzido) | 2 | Promo_Gifts_V4 (GI) | Sim (DDL) — outras flags: DEC-06 | RB-005 | 94 |
| RB-036 | Estados que faltam no orçamento, estado do mockup por item e bloqueio de proposta com item sem imagem (deduzido) | 2 | Promo_Gifts_V4 (GI) | Sim (DDL) | — | 95 |
| RB-037 | Listas fechadas de condição de pagamento e prazo de entrega contado da aprovação do pedido e do layout (deduzido) | 2 | Promo_Gifts_V4 (GI) | Sim (DDL) | — | 96 |
| RB-038 | Grupo de produção (4 grupos) como atributo do produto, levado ao item do orçamento (deduzido) | 2 | Promo_Gifts_V4 (GI) | Sim (DDL) | — | 97 |
| RB-040 | Cotação pré-venda no Supply (comercial e de gravação) com ranking mais barato e mais rápido e histórico | 2 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-073 (envio pelo Zapp) para a lista de transmissão | 99 |
| RB-041 | Botão 'pedir cotação' no orçamento do Gifts e resultado mostrado no item | 2 | Promo_Gifts_V4 (GI) | Não marcado | RB-040 | 100 |
| RB-049 | Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite na agenda do vendedor (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-003 | 108 |
| RB-223 | Adoção do promo-tarefas no Gifts: quadro 'Orçamentos' com robôs (fila com prazo pela prioridade, layout, revisão, envio) (deduzido) | 2 | Promo_Gifts_V4 (GI) | Sim (DDL) | RB-003, RB-218 | 112 |

Total no passo: 9 cartões (citam o passo: 2; deduzidos: 7).

### P08 — layout / mockup (pedido)

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-064 | Fila de arte por item (coordenação → designer), briefing, motivo de correção, marcos de data; mockup ligado ao orçamento e ao item (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) | RB-066 | 134 |
| RB-065 | Adoção do promo-tarefas no Design: quadros Criação e Fechamento de O.S.; R-05 (mockup em 8 h úteis), R-15 (fechar O.S. no mesmo dia útil) (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) — outras flags: DEC (DD-84 metas) | RB-003, RB-064 | 135 |
| RB-066 | Gifts emite `layout.solicitado` ao Design, um por produto do orçamento (deduzido) | 3 | Promo_Gifts_V4 (GI) | Sim (DDL) | RB-004, RB-036 | 136 |
| RB-223 | Adoção do promo-tarefas no Gifts: quadro 'Orçamentos' com robôs (fila com prazo pela prioridade, layout, revisão, envio) (deduzido) | 2 | Promo_Gifts_V4 (GI) | Sim (DDL) | RB-003, RB-218 | 112 |

Total no passo: 4 cartões (citam o passo: 0; deduzidos: 4).

### P09 — layout / mockup (entrega e revisão)

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-036 | Estados que faltam no orçamento, estado do mockup por item e bloqueio de proposta com item sem imagem (deduzido) | 2 | Promo_Gifts_V4 (GI) | Sim (DDL) | — | 95 |
| RB-049 | Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite na agenda do vendedor (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-003 | 108 |
| RB-064 | Fila de arte por item (coordenação → designer), briefing, motivo de correção, marcos de data; mockup ligado ao orçamento e ao item (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) | RB-066 | 134 |
| RB-065 | Adoção do promo-tarefas no Design: quadros Criação e Fechamento de O.S.; R-05 (mockup em 8 h úteis), R-15 (fechar O.S. no mesmo dia útil) (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) — outras flags: DEC (DD-84 metas) | RB-003, RB-064 | 135 |
| RB-067 | Design emite `mockup.aprovado` e `layout.entregue` a Gifts e Champions, que espelham o status (cria 'Revisar layout e enviar') (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) | RB-064 | 137 |

Total no passo: 5 cartões (citam o passo: 0; deduzidos: 5).

### P10 — proposta pronta

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-033 | Confere e completa a ponte Gifts → Champions com itens, grupo e mockups (em andamento na PR Gifts #4529) (deduzido) | 2 | Promo_Gifts_V4 (GI) | Não marcado | Gifts #4529 | 92 |
| RB-036 | Estados que faltam no orçamento, estado do mockup por item e bloqueio de proposta com item sem imagem (deduzido) | 2 | Promo_Gifts_V4 (GI) | Sim (DDL) | — | 95 |
| RB-067 | Design emite `mockup.aprovado` e `layout.entregue` a Gifts e Champions, que espelham o status (cria 'Revisar layout e enviar') (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) | RB-064 | 137 |

Total no passo: 3 cartões (citam o passo: 0; deduzidos: 3).

### P11 — envio da proposta

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-047 | Envio da proposta e da formalização pelo Zapp (WhatsApp, WhatsApp + e-mail ou e-mail) com status de volta (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Não marcado | RB-048 | 106 |
| RB-048 | Primeira fatia do gateway de envio do Zapp para outros sistemas: API assinada, janela de horário RN-17, linha certa, `mensagem.status` (usado também por cotação, cobrança e avisos) (deduzido) | 2 | Zapp_Web_V2 (ZA) | Não marcado — outras flags: SEG | RB-004 | 107 |
| RB-223 | Adoção do promo-tarefas no Gifts: quadro 'Orçamentos' com robôs (fila com prazo pela prioridade, layout, revisão, envio) (deduzido) | 2 | Promo_Gifts_V4 (GI) | Sim (DDL) | RB-003, RB-218 | 112 |

Total no passo: 3 cartões (citam o passo: 0; deduzidos: 3).

### P12 — follow-up

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-043 | Cadência de follow-up em horas (4/24/48 h pela prioridade), aviso no 5º dia, para no 7º; campos de risco, temperatura e estudo do comprador (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) — outras flags: DEC-16 (temperatura) | RB-035 · CH #1076 mexe no follow-up: rebase depois | 102 |
| RB-044 | Desliga o lembrete diário de follow-up do Gifts sem apagar (cadência só no Champions) (deduzido) | 2 | Promo_Gifts_V4 (GI) | Sim — rotina agendada (DDL) | RB-043 | 103 |
| RB-049 | Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite na agenda do vendedor (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-003 | 108 |

Total no passo: 3 cartões (citam o passo: 0; deduzidos: 3).

### P13 — decisão do cliente

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-042 | Motivo de perda em lista fechada (Valor, Prazo, Atendimento, Desistiu) e obrigatório no funil e no 'Rejeitar' | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | — | 101 |
| RB-156 | Concorrente como empresa enriquecida (CNPJ, redes) ligado ao win/loss | 6 | Singu_V2 (SI) | Sim (DDL) | RB-155 | 253 |

Total no passo: 2 cartões (citam o passo: 2; deduzidos: 0).

### P14 — converter em pedido

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-151 | Vendas e metas mensais por vendedor lidas do pedido do Champions, sem planilha e sem mês fixo | 5 | Promo_Champions_V2.1 (CH) | Não marcado | RB-054 | 239 |

Total no passo: 1 cartões (citam o passo: 1; deduzidos: 0).

### P15 — validar cadastro

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-045 | Champions lê o cliente do Singu pelo id e valida CNPJ, razão social, IE e endereços; cadastro incompleto gera 'Completar dados' (R-12) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-014 · Singu #554 | 104 |
| RB-049 | Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite na agenda do vendedor (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-003 | 108 |
| RB-051 | Consulta automática de CNPJ no cadastro do Singu (Receita/CNPJá/Sintegra) + trava de CNPJ único | 2 | Singu_V2 (SI) | Sim (DDL) — outras flags: $ (CNPJá); SEG | — | 110 |

Total no passo: 3 cartões (citam o passo: 2; deduzidos: 1).

### P16 — crédito

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-022 | Regras de crédito RN-07..10 no Finance (sinal 50% cliente novo, análise 90 dias, bloqueio, boleto 14 dias, 3 parcelas) + Escavador e consulta automáticos (deduzido) | 1 | Promo_Finance_V2 (FI) | Sim (DDL) | — | 72 |
| RB-023 | Crédito também para cliente recorrente com restrição ou análise vencida (não só na 1ª venda) (deduzido) | 1 | Promo_Champions_V2.1 (CH) | Sim (DDL) | — · CH #1079 mexe em outra função | 73 |
| RB-024 | Adoção do promo-tarefas no Finance: quadros Contas a Pagar/Receber/Faturamento; R-01, R-24, fila de crédito (R-09); quem tem alçada arrasta para 'Pagar' e o movimento aprova e paga (deduzido) | 1 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-003, RB-009, RB-016, RB-218 | 74 |
| RB-049 | Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite na agenda do vendedor (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-003 | 108 |

Total no passo: 4 cartões (citam o passo: 0; deduzidos: 4).

### P17 — formalizar com o cliente

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-046 | Formalização: PDF do pedido → aprovação do cliente por link assinado ou e-mail corporativo → `pedido.formalizado` | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-045 | 105 |
| RB-047 | Envio da proposta e da formalização pelo Zapp (WhatsApp, WhatsApp + e-mail ou e-mail) com status de volta (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Não marcado | RB-048 | 106 |
| RB-049 | Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite na agenda do vendedor (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-003 | 108 |

Total no passo: 3 cartões (citam o passo: 1; deduzidos: 2).

### P18 — separar itens

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-038 | Grupo de produção (4 grupos) como atributo do produto, levado ao item do orçamento (deduzido) | 2 | Promo_Gifts_V4 (GI) | Sim (DDL) | — | 97 |
| RB-053 | Item do pedido completo no Champions (valores negociados, prazos, data-limite, técnica, grupo, cor, 1ª peça, repetição) levado no pacote ao Supply (deduzido) | 3 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-023 (mesmo arquivo de migration: depois dele), RB-038 | 123 |
| RB-054 | Status por item (17 etapas) e por departamento, alimentado só por eventos; linha do tempo do pedido preenchida (deduzido) | 3 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-053 | 124 |
| RB-055 | Champions emite `os.aberta` por item ao Design e `pedido.cancelado`/`pedido.alterado` aos sistemas da operação (deduzido) | 3 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-053 | 125 |
| RB-069 | Grupo de produção real no banco do Supply (4 grupos, com gravação externa) | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-053 · Supply #860 (types) | 139 |

Total no passo: 5 cartões (citam o passo: 1; deduzidos: 4).

### P19 — títulos a receber + data-limite de despacho

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-049 | Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite na agenda do vendedor (deduzido) | 2 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-003 | 108 |
| RB-086 | Data-limite de despacho nasce do pedido formalizado (R-14) e aparece nos calendários de logística e vendedor | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-046 | 165 |
| RB-122 | Adoção do promo-tarefas no Loggi: quadro Logística; R-14, R-20, R-27, R-29 (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-003 | 201 |
| RB-141 | Contas a receber nascem do pedido: títulos por item, entregue/faturado parcial e total, `titulo.emitido`/`titulo.pago`, sinal do cliente novo (R-13) (deduzido) | 5 | Promo_Finance_V2 (FI) | Sim (DDL) | CH #1079 | 229 |

Total no passo: 4 cartões (citam o passo: 1; deduzidos: 3).

### P20 — fechar O.S.

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-055 | Champions emite `os.aberta` por item ao Design e `pedido.cancelado`/`pedido.alterado` aos sistemas da operação (deduzido) | 3 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-053 | 125 |
| RB-056 | Design recebe `os.aberta`: a O.S. ganha pedido/item, vendedor, coordenadores, grupo, data-limite, Pantone e alertas; sem assinatura é recusado (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) | RB-055 | 126 |
| RB-057 | Estados do fechamento de O.S. (Programado/Urgente/Diário, Realizando, Correção, Aprovação de Compras, Pendências) | 3 | Promo_Design_V2 (DS) | Sim (DDL) | RB-056 | 127 |
| RB-058 | Quantidades na O.S.: liso = vendida e liberada pela triagem; fabricado +2% (+3% vidro e porcelana) (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) — outras flags: DEC-08 | RB-056 | 128 |
| RB-059 | Mapa de técnicas 1:1 com os ids do Fast (26 técnicas, sem fundir nem apagar nenhuma) (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) | — | 129 |
| RB-060 | Envio completo da O.S. ao Fast (prioridade real, local, tamanho, cores, Pantone, alertas, arquivos, 1ª peça, arte igual) (deduzido) | 3 | Promo_Design_V2 (DS) | Não marcado | RB-057, RB-059, RB-061 | 130 |
| RB-062 | Primeira peça em toda O.S.; a marca só define se o cliente também aprova (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) — outras flags: DEC-09 | RB-056 | 132 |
| RB-063 | Marca 'arte igual ao pedido anterior/repetição' com vínculo ao pedido anterior (arquivo, tela/clichê, configuração) (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) | RB-056 | 133 |
| RB-065 | Adoção do promo-tarefas no Design: quadros Criação e Fechamento de O.S.; R-05 (mockup em 8 h úteis), R-15 (fechar O.S. no mesmo dia útil) (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) — outras flags: DEC (DD-84 metas) | RB-003, RB-064 | 135 |
| RB-068 | Religa `os.fechada` do Design ao Supply conforme o destino da O.S. fechada (DEC-05); libera a compra do fabricado (deduzido) | 3 | Promo_Design_V2 (DS) | Não marcado — outras flags: DEC-05 | RB-057 | 138 |
| RB-079 | Ficha técnica Produto × Técnica versionada no Gifts, editada só pelos líderes técnicos do Fast, com aceite do Fast (deduzido) | 3 | Promo_Gifts_V4 (GI) | Sim (DDL) | — | 149 |
| RB-080 | A O.S. do Design herda a ficha técnica do Gifts (deduzido) | 3 | Promo_Design_V2 (DS) | Não marcado; vínculo O.S. ↔ ficha pode exigir coluna (deduzido, NÃO VERIFICADO) | RB-079, RB-056 | 150 |

Total no passo: 12 cartões (citam o passo: 1; deduzidos: 11).

### P21 — cotação

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-020 | Homologação de fornecedor como tarefa com checklist obrigatório (Receita, Escavador, financeira, Street View, visita…) e provisório RN-22; não homologado não recebe cotação, ordem nem pagamento (deduzido) | 1 | Promo_Supply_V2 (SU) | Sim (DDL) — outras flags: $ (Escavador por consulta) | RB-002, RB-025 | 70 |
| RB-068 | Religa `os.fechada` do Design ao Supply conforme o destino da O.S. fechada (DEC-05); libera a compra do fabricado (deduzido) | 3 | Promo_Design_V2 (DS) | Não marcado — outras flags: DEC-05 | RB-057 | 138 |
| RB-070 | Compra +2% (+3% vidro/porcelana) calculada no servidor, também para gravação externa; mostra vendidas × a comprar (deduzido) | 3 | Promo_Supply_V2 (SU) | Sim (DDL) — outras flags: DEC-08 | RB-069 | 140 |
| RB-071 | Supply recebe valor, prazo e vendedor do Champions; técnica, local e cores estruturados; uma solicitação por item | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-069 | 141 |
| RB-072 | Cotação com separação por tipo de produto, cotação de gravação, fornecedor principal/secundário/sugerido e vínculos fornecedor ↔ produto/técnica | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-071 | 142 |
| RB-073 | Cotação e ordem de compra ao fornecedor pelo Zapp (lista de transmissão, 6 textos-modelo, filtros, ranking mais rápido) | 3 | Promo_Supply_V2 (SU) | Não marcado; lista de transmissão e textos-modelo sugerem dado novo (deduzido, NÃO VERIFICADO) | RB-048, RB-072 | 143 |
| RB-078 | Regras de tarefa do Compras: R-16 (cotar e comprar em 8 h úteis), R-17 (liberar compra do fabricado), R-22 (comunicar OCF em 4 h úteis) (deduzido) | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-025 | 148 |
| RB-082 | Insumo de produção separado da revenda; 'compras validadas'; aguardando liberação de coleta | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-069 | 152 |

Total no passo: 8 cartões (citam o passo: 4; deduzidos: 4).

### P22 — ordem de compra

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-008 | O Supply deixa de pagar: troca o botão 'pago' por pedido de pagamento (`pagamento.solicitado`) com todas as parcelas e o gatilho de cada uma (deduzido) | 1 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-004 | 58 |
| RB-017 | Desliga no Finance a tela de pedido de compra (Compras é no Supply), sem apagar código nem a tabela (deduzido) | 1 | Promo_Finance_V2 (FI) | Não marcado | RB-009 | 67 |
| RB-019 | Pedido de compra cancelado não pode ser excluído e cancelar exige motivo (deduzido) | 1 | Promo_Supply_V2 (SU) | Sim (DDL) | — | 69 |
| RB-021 | Empresa compradora na OC (3 empresas) + integração XBZ por empresa; o pedido de pagamento leva a mesma empresa (deduzido) | 1 | Promo_Supply_V2 (SU) | Sim (DDL) — outras flags: DEC-03 | RB-008 | 71 |
| RB-025 | Adoção do promo-tarefas no Supply: quadro Compras, regra R-02 (enviar comprovante) e robôs do §3.4 (deduzido) | 1 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-003 | 75 |
| RB-070 | Compra +2% (+3% vidro/porcelana) calculada no servidor, também para gravação externa; mostra vendidas × a comprar (deduzido) | 3 | Promo_Supply_V2 (SU) | Sim (DDL) — outras flags: DEC-08 | RB-069 | 140 |
| RB-073 | Cotação e ordem de compra ao fornecedor pelo Zapp (lista de transmissão, 6 textos-modelo, filtros, ranking mais rápido) | 3 | Promo_Supply_V2 (SU) | Não marcado; lista de transmissão e textos-modelo sugerem dado novo (deduzido, NÃO VERIFICADO) | RB-048, RB-072 | 143 |
| RB-074 | Supply emite `compra.emitida`, `os.aprovada_compras` e `compra.primeira_peca_pronta` (deduzido) | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-004 | 144 |
| RB-075 | Material de evento marcado na compra e status do pedido por fornecedor (Asia Import, Só Marcas, secundário) respeitando o teto da API da SPOT | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | — | 145 |
| RB-078 | Regras de tarefa do Compras: R-16 (cotar e comprar em 8 h úteis), R-17 (liberar compra do fabricado), R-22 (comunicar OCF em 4 h úteis) (deduzido) | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-025 | 148 |
| RB-082 | Insumo de produção separado da revenda; 'compras validadas'; aguardando liberação de coleta | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-069 | 152 |

Total no passo: 11 cartões (citam o passo: 3; deduzidos: 8).

### P23 — pagar fornecedor

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-008 | O Supply deixa de pagar: troca o botão 'pago' por pedido de pagamento (`pagamento.solicitado`) com todas as parcelas e o gatilho de cada uma (deduzido) | 1 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-004 | 58 |
| RB-009 | O Finance recebe `pagamento.solicitado` e cria uma conta a pagar por parcela ligada à OC, sem duplicar e com checagem de dados completos (deduzido) | 1 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-008 · Finance #768 (7 migrations de produção) entra antes | 59 |
| RB-010 | Alçada de pagamento: até R$ 5.000 o analista financeiro, acima só a coordenadora financeira (soma do dia por fornecedor); teto antigo de R$ 3.000 revogado (deduzido) | 1 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-009 | 60 |
| RB-011 | Pagamento manual só fecha com comprovante; 'não realizado' com motivo padrão; fila urgente × diária; caixa de boletos recebidos e ciclo de contas futuras (deduzido) | 1 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-009 | 61 |
| RB-012 | O Finance emite `pagamento.efetuado` com o comprovante oficial confirmado pelo banco/Asaas (deduzido) | 1 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-009, RB-004 | 62 |
| RB-013 | O Supply recebe `pagamento.efetuado` e envia o comprovante ao fornecedor uma vez só (ou cria a tarefa R-02); prazo de produção conta do pagamento (deduzido) | 1 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-012, RB-025 | 63 |
| RB-015 | Chave PIX do fornecedor no Singu: titular = CNPJ, histórico, espera de 24 h, videochamada gravada, estados e validação de uma chave só (deduzido) | 1 | Singu_V2 (SI) | Sim (DDL) | RB-014 | 65 |
| RB-016 | PIX só para a chave validada do Singu: `transferir_pix`/`pagar_pix` confere chave, titular e as travas T1–T9 sozinho (deduzido) | 1 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-015, RB-010 | 66 |
| RB-024 | Adoção do promo-tarefas no Finance: quadros Contas a Pagar/Receber/Faturamento; R-01, R-24, fila de crédito (R-09); quem tem alçada arrasta para 'Pagar' e o movimento aprova e paga (deduzido) | 1 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-003, RB-009, RB-016, RB-218 | 74 |
| RB-025 | Adoção do promo-tarefas no Supply: quadro Compras, regra R-02 (enviar comprovante) e robôs do §3.4 (deduzido) | 1 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-003 | 75 |
| RB-101 | Estoki emite `triagem.ok` com a quantidade liberada ao Fast, Finance (2ª parcela), Supply e Champions (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-100 | 180 |
| RB-123 | Finance retém a parcela de saldo com `ocorrencia.aberta` e a libera com `triagem.ok` (R-24) (deduzido) | 4 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-009, RB-101, RB-102 | 202 |
| RB-144 | Avisos `aviso.financeiro.*`: contas a pagar e a receber da semana (segunda 07h), boleto, 'entregue sem faturamento' (deduzido) | 5 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-048 | 232 |
| RB-158 | Fornecedor marcado 'faturamento mensal' (fatura conferida contra pedidos e triagem; não gera pedido de pagamento por OC) (deduzido) | 6 | Singu_V2 (SI) | Sim (DDL) — outras flags: DEC-12 | RB-155 | 255 |

Total no passo: 14 cartões (citam o passo: 0; deduzidos: 14).

### P24 — acompanhar produção do fornecedor

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-013 | O Supply recebe `pagamento.efetuado` e envia o comprovante ao fornecedor uma vez só (ou cria a tarefa R-02); prazo de produção conta do pagamento (deduzido) | 1 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-012, RB-025 | 63 |
| RB-074 | Supply emite `compra.emitida`, `os.aprovada_compras` e `compra.primeira_peca_pronta` (deduzido) | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-004 | 144 |
| RB-075 | Material de evento marcado na compra e status do pedido por fornecedor (Asia Import, Só Marcas, secundário) respeitando o teto da API da SPOT | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | — | 145 |
| RB-077 | Acompanhamento do fornecedor com etapas de pagamento, liberação, risco de atraso, parcial × total e 3 aprovações do fabricado sob medida | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-074 | 147 |

Total no passo: 4 cartões (citam o passo: 2; deduzidos: 2).

### P25 — liberar coleta

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-083 | Supply emite `compra.coleta_autorizada` com o critério SPOT (abaixo de R$ 499,99 coleta pela Promo) e destino sempre o estoque (deduzido) | 4 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-074 | 162 |
| RB-084 | Planejamento e cotação de coleta no Loggi ligados ao pedido/OC/item (tipo de coleta, nota, ranking preço e prazo, caixas, aprovação) (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) — outras flags: DEC-11 (aprovação acima do teto) | RB-083 | 163 |
| RB-122 | Adoção do promo-tarefas no Loggi: quadro Logística; R-14, R-20, R-27, R-29 (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-003 | 201 |

Total no passo: 3 cartões (citam o passo: 0; deduzidos: 3).

### P26 — escolher modal

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-084 | Planejamento e cotação de coleta no Loggi ligados ao pedido/OC/item (tipo de coleta, nota, ranking preço e prazo, caixas, aprovação) (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) — outras flags: DEC-11 (aprovação acima do teto) | RB-083 | 163 |
| RB-085 | Cotação nas 13 transportadoras que o n8n cota hoje, com as regras dele e senhas só em segredo (deduzido) | 4 | Loggi_Flow_V2 (LO) | Não marcado — outras flags: SEG; $ (contas nas transportadoras) | RB-084 | 164 |
| RB-086 | Data-limite de despacho nasce do pedido formalizado (R-14) e aparece nos calendários de logística e vendedor | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-046 | 165 |
| RB-089 | Loggi pede a corrida ao Lalamove V2 (`corrida.solicitada`) e recebe o status (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-090 | 168 |
| RB-090 | Lalamove V2 atende `corrida.solicitada` em produção (não sandbox) e devolve o status por aviso, sem consulta repetida (deduzido) | 4 | Lalamove_V2 (LA) | Sim (DDL) — outras flags: SEG | RB-004 | 169 |
| RB-091 | Motorista terceirizado: funil de contratação, carta de autorização de retirada e validação do motorista como tarefa com checklist (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-002 | 170 |
| RB-092 | Transportadora nasce 'a validar' e passa pela tarefa de homologação com checklist; não aparece na cotação antes (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-020 (mesmo modelo de checklist) | 171 |
| RB-094 | Regras da corrida Lalamove: cancelar só até 5 min, acima de R$ 150 a coordenação aprova, cotação vencida volta, taxa de prioridade com teto (deduzido) | 4 | Lalamove_V2 (LA) | Sim (DDL) — outras flags: DEC-11 | RB-090 | 173 |
| RB-095 | Número único de corridas mínimas do motorista sem aprovação (hoje 50 no código, 100 no Bitrix, 70 no manual; DEC-11) (deduzido) | 4 | Lalamove_V2 (LA) | Sim (DDL) — outras flags: DEC-11 | — | 174 |
| RB-096 | Campos da corrida (bônus, retorno, favoritos, 9 veículos, taxas), corrida manual com etapas e agrupamento pelo par coleta → entrega | 4 | Lalamove_V2 (LA) | Sim (DDL) | RB-090 | 175 |

Total no passo: 10 cartões (citam o passo: 2; deduzidos: 8).

### P27 — coleta

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-087 | Coletas com estados de agendamento (agendada, aguardando) e pedido de pagamento da coleta | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-084 | 166 |
| RB-088 | Loggi emite `coleta.realizada` ao Estoki (recebimento esperado); Lalamove sempre via Loggi (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-004 | 167 |
| RB-089 | Loggi pede a corrida ao Lalamove V2 (`corrida.solicitada`) e recebe o status (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-090 | 168 |
| RB-090 | Lalamove V2 atende `corrida.solicitada` em produção (não sandbox) e devolve o status por aviso, sem consulta repetida (deduzido) | 4 | Lalamove_V2 (LA) | Sim (DDL) — outras flags: SEG | RB-004 | 169 |
| RB-091 | Motorista terceirizado: funil de contratação, carta de autorização de retirada e validação do motorista como tarefa com checklist (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-002 | 170 |
| RB-094 | Regras da corrida Lalamove: cancelar só até 5 min, acima de R$ 150 a coordenação aprova, cotação vencida volta, taxa de prioridade com teto (deduzido) | 4 | Lalamove_V2 (LA) | Sim (DDL) — outras flags: DEC-11 | RB-090 | 173 |
| RB-096 | Campos da corrida (bônus, retorno, favoritos, 9 veículos, taxas), corrida manual com etapas e agrupamento pelo par coleta → entrega | 4 | Lalamove_V2 (LA) | Sim (DDL) | RB-090 | 175 |

Total no passo: 7 cartões (citam o passo: 2; deduzidos: 5).

### P28 — receber em SP

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-078 | Regras de tarefa do Compras: R-16 (cotar e comprar em 8 h úteis), R-17 (liberar compra do fabricado), R-22 (comunicar OCF em 4 h úteis) (deduzido) | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-025 | 148 |
| RB-088 | Loggi emite `coleta.realizada` ao Estoki (recebimento esperado); Lalamove sempre via Loggi (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-004 | 167 |
| RB-097 | Recebimento esperado no Estoki a partir de `coleta.realizada` (trânsito, aceite, motorista, confirmação R-21) (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-088 | 176 |
| RB-098 | Recebimento por tipo, box de entrada, vínculo OC/coleta, divergência, pedido parcial; falta de volume segura o motorista | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-097 | 177 |
| RB-099 | Quadro de lotes com colunas de status que existem e com a quarentena | 4 | Estoki_V2 (ES) | Não marcado | — | 178 |
| RB-106 | Etiqueta QR `VOL-` por volume, bip em cada setor e recusa de volume que pulou setor (RN-33) (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-098 | 185 |
| RB-108 | Tempo parado por setor calculado de verdade (recebimento 4 h, triagem 8 h, expedição 24 h, estoque sem pedido 30 dias) (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) — outras flags: DEC-13 | RB-106 | 187 |
| RB-121 | Adoção do promo-tarefas no Estoki: Expedição Entrada, Triagem e Expedição Saída; R-21, R-23, R-27, R-29; a tabela `tarefas` migra sem perda (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-003 | 200 |

Total no passo: 8 cartões (citam o passo: 2; deduzidos: 6).

### P29 — triagem

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-100 | Triagem com filas, repescagem até 4, quantidades aprovada/reprovada/liberada, 5 motivos novos, até 4 grupos de reprovação e teste funcional | 4 | Estoki_V2 (ES) | Sim (DDL) — outras flags: DEC-13 | RB-098 | 179 |
| RB-101 | Estoki emite `triagem.ok` com a quantidade liberada ao Fast, Finance (2ª parcela), Supply e Champions (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-100 | 180 |
| RB-102 | OCF numerada aberta na reprovação/divergência, prazo 24/48 h, `ocorrencia.aberta` ao Supply e ao Finance (retém saldo) (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-100 | 181 |
| RB-103 | Conserto com fila, tipo em lista, responsável, agenda e cobrança do conserto ao fornecedor | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-102 | 182 |
| RB-105 | Ficha de triagem por produto (o que conferir, teste funcional) no lugar do checklist fixo | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-100 | 184 |
| RB-108 | Tempo parado por setor calculado de verdade (recebimento 4 h, triagem 8 h, expedição 24 h, estoque sem pedido 30 dias) (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) — outras flags: DEC-13 | RB-106 | 187 |
| RB-121 | Adoção do promo-tarefas no Estoki: Expedição Entrada, Triagem e Expedição Saída; R-21, R-23, R-27, R-29; a tabela `tarefas` migra sem perda (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-003 | 200 |

Total no passo: 7 cartões (citam o passo: 3; deduzidos: 4).

### P30 — armazenagem

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-106 | Etiqueta QR `VOL-` por volume, bip em cada setor e recusa de volume que pulou setor (RN-33) (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-098 | 185 |
| RB-107 | Custódia RN-35: alerta de aceite em 15 min e 1 h, contagem cega diária, testes de governança (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-106 | 186 |
| RB-108 | Tempo parado por setor calculado de verdade (recebimento 4 h, triagem 8 h, expedição 24 h, estoque sem pedido 30 dias) (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) — outras flags: DEC-13 | RB-106 | 187 |
| RB-109 | Armazenagem: estado 'em movimentação', reserva por pedido, perfil do volume e classificação da mercadoria | 4 | Estoki_V2 (ES) | Sim (DDL) — outras flags: DEC-10 (formato do endereço) | — | 188 |
| RB-110 | Inventário com 3ª contagem e 'Ajustado' como etapa | 4 | Estoki_V2 (ES) | Sim (DDL) | — | 189 |

Total no passo: 5 cartões (citam o passo: 2; deduzidos: 3).

### P31 — agendar gravação

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-059 | Mapa de técnicas 1:1 com os ids do Fast (26 técnicas, sem fundir nem apagar nenhuma) (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) | — | 129 |
| RB-060 | Envio completo da O.S. ao Fast (prioridade real, local, tamanho, cores, Pantone, alertas, arquivos, 1ª peça, arte igual) (deduzido) | 3 | Promo_Design_V2 (DS) | Não marcado | RB-057, RB-059, RB-061 | 130 |
| RB-061 | Ordem do Fast recebe os dados novos da O.S. (técnica exata, local, tamanho, cores, Pantone, arquivos, pedido/item) (deduzido) | 3 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | — | 131 |
| RB-079 | Ficha técnica Produto × Técnica versionada no Gifts, editada só pelos líderes técnicos do Fast, com aceite do Fast (deduzido) | 3 | Promo_Gifts_V4 (GI) | Sim (DDL) | — | 149 |
| RB-081 | Ficha técnica do Fast com parâmetros estruturados (tinta, tela, rodo, demãos, cura) e ligada à ordem (deduzido) | 3 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | — · Fast #572, #562, #539 mexem na ficha: depois delas | 151 |
| RB-101 | Estoki emite `triagem.ok` com a quantidade liberada ao Fast, Finance (2ª parcela), Supply e Champions (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-100 | 180 |
| RB-111 | Requisição de material por setor e estúdio (ST01–ST05) com foto e aceite de quem recebe; recebe `material.requisitado` do Fast | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-004 | 190 |
| RB-112 | Fast pede material ao estoque e registra a chegada ao estúdio (data + foto) | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | RB-111 | 191 |
| RB-113 | Estados de produção do Fast como fila (Urgente/Diária/Programada), aprovação de 1ª peça, material coletado, pendências com motivo | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | RB-061 | 192 |
| RB-117 | Agenda de máquinas: as 50 estações (15 tipos) do Bitrix em `machines`, com fuso e horário útil; conflito recusado | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | — | 196 |
| RB-118 | Fila de produção de tela e clichê ligada à ordem | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | RB-113 | 197 |
| RB-120 | Adoção do promo-tarefas no Fast: quadros Gravação e Manuseio; R-18, R-25, R-26 e 'Repor peças' (deduzido) | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | RB-003 | 199 |

Total no passo: 12 cartões (citam o passo: 5; deduzidos: 7).

### P32 — gravação

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-062 | Primeira peça em toda O.S.; a marca só define se o cliente também aprova (deduzido) | 3 | Promo_Design_V2 (DS) | Sim (DDL) — outras flags: DEC-09 | RB-056 | 132 |
| RB-081 | Ficha técnica do Fast com parâmetros estruturados (tinta, tela, rodo, demãos, cura) e ligada à ordem (deduzido) | 3 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | — · Fast #572, #562, #539 mexem na ficha: depois delas | 151 |
| RB-113 | Estados de produção do Fast como fila (Urgente/Diária/Programada), aprovação de 1ª peça, material coletado, pendências com motivo | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | RB-061 | 192 |
| RB-114 | Primeira peça com foto, quem aprova, quando, motivo de reprovação e trava do lote; eventos de 1ª peça (deduzido) | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) — outras flags: DEC-09 | RB-113 | 193 |
| RB-115 | Perdas RN-13: % sobre a tiragem, alerta acima de 2%, reposição ou abatimento, foto; 'ajustada − perdas ≥ vendida' libera a coleta (deduzido) | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) — outras flags: DEC-12 | RB-113 | 194 |
| RB-116 | Fast emite `gravacao.concluida` e `manuseio.concluido` para fora e espelha a etapa no item do pedido (deduzido) | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | RB-004 | 195 |
| RB-118 | Fila de produção de tela e clichê ligada à ordem | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | RB-113 | 197 |
| RB-120 | Adoção do promo-tarefas no Fast: quadros Gravação e Manuseio; R-18, R-25, R-26 e 'Repor peças' (deduzido) | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | RB-003 | 199 |

Total no passo: 8 cartões (citam o passo: 2; deduzidos: 6).

### P32b — gravação externa

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-072 | Cotação com separação por tipo de produto, cotação de gravação, fornecedor principal/secundário/sugerido e vínculos fornecedor ↔ produto/técnica | 3 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-071 | 142 |
| RB-076 | Gravação externa: O.S. à gravadora, validação do recebimento, produção (no prazo/risco/atraso), finalização total/parcial e pedido de pagamento | 3 | Promo_Supply_V2 (SU) | Sim (DDL) — outras flags: DEC-05, DEC-12 | RB-068, RB-008 | 146 |

Total no passo: 2 cartões (citam o passo: 2; deduzidos: 0).

### P33 — manuseio

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-111 | Requisição de material por setor e estúdio (ST01–ST05) com foto e aceite de quem recebe; recebe `material.requisitado` do Fast | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-004 | 190 |
| RB-115 | Perdas RN-13: % sobre a tiragem, alerta acima de 2%, reposição ou abatimento, foto; 'ajustada − perdas ≥ vendida' libera a coleta (deduzido) | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) — outras flags: DEC-12 | RB-113 | 194 |
| RB-116 | Fast emite `gravacao.concluida` e `manuseio.concluido` para fora e espelha a etapa no item do pedido (deduzido) | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | RB-004 | 195 |
| RB-119 | Manuseio por times (Manu 01–10), fila, 1º kit como primeira peça, perdas como etapa e contagem antes da coleta | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | RB-114 | 198 |
| RB-120 | Adoção do promo-tarefas no Fast: quadros Gravação e Manuseio; R-18, R-25, R-26 e 'Repor peças' (deduzido) | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | RB-003 | 199 |
| RB-124 | Boxes de entrada e saída do manuseio (funil 960 / SPA 2264) | 4 | Fast_Gravacoes_V2 (FG) | Sim (DDL) — outras flags: DEC-10 | RB-119 | 203 |

Total no passo: 6 cartões (citam o passo: 3; deduzidos: 3).

### P34 — romaneio

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-108 | Tempo parado por setor calculado de verdade (recebimento 4 h, triagem 8 h, expedição 24 h, estoque sem pedido 30 dias) (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) — outras flags: DEC-13 | RB-106 | 187 |
| RB-121 | Adoção do promo-tarefas no Estoki: Expedição Entrada, Triagem e Expedição Saída; R-21, R-23, R-27, R-29; a tabela `tarefas` migra sem perda (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-003 | 200 |
| RB-125 | Expedição de saída: contagem, agrupar/reagrupar, presente do comprador, NF e etiquetas, conferência, 'não lacre', volumes pela soma das caixas | 5 | Estoki_V2 (ES) | Sim (DDL) | RB-121 · Estoki #698 (picking) antes | 213 |
| RB-126 | Estoki emite `pedido.completo` (pronto para expedir) e `romaneio.pronto` com peso real (deduzido) | 5 | Estoki_V2 (ES) | Sim (DDL) | RB-125 | 214 |
| RB-127 | Box de saída no Estoki com foto de saída, documento assinado e documento do motorista (deduzido) | 5 | Estoki_V2 (ES) | Sim (DDL) — outras flags: DEC-10 | RB-125 | 215 |
| RB-149 | Expedição/faturamento parcial pedido pelo vendedor e aprovado pela Gestão Administrativa (deduzido) | 5 | Promo_Champions_V2.1 (CH) | Sim (DDL) — outras flags: DEC-16 | RB-054 | 237 |

Total no passo: 6 cartões (citam o passo: 1; deduzidos: 5).

### P35 — frete de saída

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-085 | Cotação nas 13 transportadoras que o n8n cota hoje, com as regras dele e senhas só em segredo (deduzido) | 4 | Loggi_Flow_V2 (LO) | Não marcado — outras flags: SEG; $ (contas nas transportadoras) | RB-084 | 164 |
| RB-092 | Transportadora nasce 'a validar' e passa pela tarefa de homologação com checklist; não aparece na cotação antes (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-020 (mesmo modelo de checklist) | 171 |
| RB-122 | Adoção do promo-tarefas no Loggi: quadro Logística; R-14, R-20, R-27, R-29 (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-003 | 201 |
| RB-134 | Programar a coleta da saída: pede a NF, analisa prazos, escolhe o modal e só despacha com `nf.autorizada` (R-29) (deduzido) | 5 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-130 | 222 |

Total no passo: 4 cartões (citam o passo: 0; deduzidos: 4).

### P36 — documento fiscal

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-018 | Bling por empresa emissora: token e renovação por empresa; as 3 contas convivem e emitem NF de homologação (deduzido) | 1 | Promo_Finance_V2 (FI) | Sim (DDL) — outras flags: SEG; DEC-03 | — | 68 |
| RB-039 | NCM do produto sugerido por IA via Fator X e revisado por pessoa antes de ir para NF (deduzido) | 2 | Promo_Gifts_V4 (GI) | Não marcado; a marca "a revisar" no produto sugere campo novo (deduzido, NÃO VERIFICADO) — outras flags: $ (IA) | — | 98 |
| RB-126 | Estoki emite `pedido.completo` (pronto para expedir) e `romaneio.pronto` com peso real (deduzido) | 5 | Estoki_V2 (ES) | Sim (DDL) | RB-125 | 214 |
| RB-130 | Faturamento: NF de venda pela empresa emissora certa, NCM obrigatório, `nf.autorizada`; despacho bloqueado até a NF; alerta das 20h (deduzido) | 5 | Promo_Finance_V2 (FI) | Sim (DDL) — outras flags: DEC-03 | RB-018, RB-126 | 218 |
| RB-131 | Reemissão e cancelamento de NF com motivo, sem apagar a NF cancelada | 5 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-130 | 219 |
| RB-132 | Natureza da operação/CFOP por empresa emissora × UF × modo fiscal; NF de venda só depois da entrega no modo remessa + venda | 5 | Promo_Finance_V2 (FI) | Sim (DDL) — outras flags: DEC-04 | RB-130 | 220 |
| RB-133 | NF de simples remessa: solicitação, validação de valor/peso/volumes, natureza, frete, emissão só pela empresa definida | 5 | Promo_Finance_V2 (FI) | Sim (DDL) — outras flags: DEC-04 | RB-132 | 221 |
| RB-149 | Expedição/faturamento parcial pedido pelo vendedor e aprovado pela Gestão Administrativa (deduzido) | 5 | Promo_Champions_V2.1 (CH) | Sim (DDL) — outras flags: DEC-16 | RB-054 | 237 |

Total no passo: 8 cartões (citam o passo: 3; deduzidos: 5).

### P37 — despacho

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-121 | Adoção do promo-tarefas no Estoki: Expedição Entrada, Triagem e Expedição Saída; R-21, R-23, R-27, R-29; a tabela `tarefas` migra sem perda (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-003 | 200 |
| RB-122 | Adoção do promo-tarefas no Loggi: quadro Logística; R-14, R-20, R-27, R-29 (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-003 | 201 |
| RB-127 | Box de saída no Estoki com foto de saída, documento assinado e documento do motorista (deduzido) | 5 | Estoki_V2 (ES) | Sim (DDL) — outras flags: DEC-10 | RB-125 | 215 |
| RB-128 | Loggi deixa de cuidar do box (sem apagar código) e lê o box do Estoki (deduzido) | 5 | Loggi_Flow_V2 (LO) | Não marcado — outras flags: DEC-10 | RB-127 | 216 |
| RB-134 | Programar a coleta da saída: pede a NF, analisa prazos, escolhe o modal e só despacha com `nf.autorizada` (R-29) (deduzido) | 5 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-130 | 222 |
| RB-137 | Loggi emite `pedido.despachado` e `pedido.entregue` com comprovante ao Champions e ao Finance (deduzido) | 5 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-004 | 225 |

Total no passo: 6 cartões (citam o passo: 0; deduzidos: 6).

### P38 — rastreio

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-129 | O rastreio sai do Estoki: a tela lê o rastreio do Loggi (funções continuam no repositório) (deduzido) | 5 | Estoki_V2 (ES) | Não marcado | RB-137 | 217 |
| RB-135 | Rastreio em todas as transportadoras usadas, a cada 30 min, sem chave de banco no código | 5 | Loggi_Flow_V2 (LO) | Não marcado — outras flags: SEG; $ | RB-085 | 223 |
| RB-136 | Faixas Normal/Risco/Atrasado pela data prevista, último trecho, saídas futura/diária/atrasada e aviso ao vendedor pelo Zapp | 5 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-135, RB-048 | 224 |

Total no passo: 3 cartões (citam o passo: 2; deduzidos: 1).

### P39 — entrega

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-136 | Faixas Normal/Risco/Atrasado pela data prevista, último trecho, saídas futura/diária/atrasada e aviso ao vendedor pelo Zapp | 5 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-135, RB-048 | 224 |
| RB-137 | Loggi emite `pedido.despachado` e `pedido.entregue` com comprovante ao Champions e ao Finance (deduzido) | 5 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-004 | 225 |
| RB-138 | Lalamove emite a entrega e o status final da corrida ao Loggi (que repassa `pedido.entregue`) (deduzido) | 5 | Lalamove_V2 (LA) | Sim (DDL) | RB-090 | 226 |
| RB-139 | Reentrega RN-14: quem paga e o custo; ocorrência 'retida na SEFAZ' (deduzido) | 5 | Loggi_Flow_V2 (LO) | Sim (DDL) | — | 227 |

Total no passo: 4 cartões (citam o passo: 1; deduzidos: 3).

### P40 — cobrança / NF de venda / boleto

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-018 | Bling por empresa emissora: token e renovação por empresa; as 3 contas convivem e emitem NF de homologação (deduzido) | 1 | Promo_Finance_V2 (FI) | Sim (DDL) — outras flags: SEG; DEC-03 | — | 68 |
| RB-130 | Faturamento: NF de venda pela empresa emissora certa, NCM obrigatório, `nf.autorizada`; despacho bloqueado até a NF; alerta das 20h (deduzido) | 5 | Promo_Finance_V2 (FI) | Sim (DDL) — outras flags: DEC-03 | RB-018, RB-126 | 218 |
| RB-132 | Natureza da operação/CFOP por empresa emissora × UF × modo fiscal; NF de venda só depois da entrega no modo remessa + venda | 5 | Promo_Finance_V2 (FI) | Sim (DDL) — outras flags: DEC-04 | RB-130 | 220 |
| RB-141 | Contas a receber nascem do pedido: títulos por item, entregue/faturado parcial e total, `titulo.emitido`/`titulo.pago`, sinal do cliente novo (R-13) (deduzido) | 5 | Promo_Finance_V2 (FI) | Sim (DDL) | CH #1079 | 229 |
| RB-142 | Régua de cobrança DD-42 (1 dia antes, no dia, atraso 1/3/7/30/60) com aviso ao cliente e ao vendedor, entregue pelo Zapp (deduzido) | 5 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-048 | 230 |
| RB-143 | Boleto: validação, emissão automática × manual, envio pelo Zapp, faixas de vencimento, registro Sicoob, PIX, baixa com juros e Asaas com assinatura | 5 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-141 | 231 |
| RB-144 | Avisos `aviso.financeiro.*`: contas a pagar e a receber da semana (segunda 07h), boleto, 'entregue sem faturamento' (deduzido) | 5 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-048 | 232 |

Total no passo: 7 cartões (citam o passo: 2; deduzidos: 5).

### P41 — pagar frete

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-093 | Pedido de pagamento da Logística (frete, corrida, bônus, reembolso) ao Finance como `pagamento.solicitado` (deduzido) | 4 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-009 | 172 |
| RB-145 | Auditoria de saídas por tipo (11 funis: folha, fretes, gravações, fornecedores, impostos…) | 5 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-093 | 233 |
| RB-146 | Centro de custo por negócio e por item; 9 categorias do Bitrix e listas TIPO CONTA e ORIGEM CONTA | 5 | Promo_Finance_V2 (FI) | Sim (DDL) | — | 234 |

Total no passo: 3 cartões (citam o passo: 2; deduzidos: 1).

### P42 — pós-venda

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-140 | Pós-venda e NPS abertos por `pedido.entregue` (R-30); estados 'Negócio fechado' (recompra) e 'Cliente declinou' (deduzido) | 5 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-137 | 228 |

Total no passo: 1 cartões (citam o passo: 0; deduzidos: 1).

### P43 — ocorrências

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-102 | OCF numerada aberta na reprovação/divergência, prazo 24/48 h, `ocorrencia.aberta` ao Supply e ao Finance (retém saldo) (deduzido) | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-100 | 181 |
| RB-104 | Trocas e devoluções (XBZ termina em crédito, geral em nota de devolução); reprovado na triagem abre a troca sozinho | 4 | Estoki_V2 (ES) | Sim (DDL) | RB-102 · Estoki #687 (trocas) e #694 (cadastros do Singu) antes | 183 |
| RB-123 | Finance retém a parcela de saldo com `ocorrencia.aberta` e a libera com `triagem.ok` (R-24) (deduzido) | 4 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-009, RB-101, RB-102 | 202 |
| RB-139 | Reentrega RN-14: quem paga e o custo; ocorrência 'retida na SEFAZ' (deduzido) | 5 | Loggi_Flow_V2 (LO) | Sim (DDL) | — | 227 |

Total no passo: 4 cartões (citam o passo: 1; deduzidos: 3).

### P44 — comissão

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-148 | Champions emite `comissao.apurada` ao Finance (pagar) e ao DP (folha) (deduzido) | 5 | Promo_Champions_V2.1 (CH) | Sim (DDL) — outras flags: DEC-16 | RB-004 | 236 |
| RB-191 | Pontos do Task Gifts → valor em R$ na folha (remuneração variável de cargos não comerciais), se o dono quiser | 7 | Departamento_Pessoal_V3 (DP) | Não marcado — outras flags: DEC-14 | RB-190 | 297 |

Total no passo: 2 cartões (citam o passo: 1; deduzidos: 1).

### P45 — recompra / rodízio

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-140 | Pós-venda e NPS abertos por `pedido.entregue` (R-30); estados 'Negócio fechado' (recompra) e 'Cliente declinou' (deduzido) | 5 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-137 | 228 |
| RB-224 | Adoção do promo-tarefas no Singu: quadro 'Carteira' com avisos de proteção a 90/60/30/15 dias pelo Zapp e devolução à fila (deduzido) | 2 | Singu_V2 (SI) | Sim (DDL) | RB-003, RB-218 · Singu #557 (rodízio) antes | 113 |

Total no passo: 2 cartões (citam o passo: 0; deduzidos: 2).

## Cartões sem passo da jornada

Fundação, pessoas/DP, TI, cadastros, financeiro interno, corte, prova. Em cartões de corte e prova, o passo que a ponte ou o teste toca aparece como "passo relacionado (deduzido)", só para orientar; eles não entram nas tabelas por passo.

| RB-nnn | O que entrega (1 linha) | Onda | Sistema(s) | Migration? | Depende de | Linha no anexo |
|---|---|---|---|---|---|---|
| RB-001 | [Fundação (tarefas)] Cria o repositório-fonte `promo-tarefas` a partir do quadro de tarefas do Zapp (WorkItem), com o acesso ao Supabase isolado num adapter | 0 | promo-tarefas (novo) (PT) | Não marcado — outras flags: DEC-01 | — | 42 |
| RB-002 | [Fundação (tarefas)] Acrescenta ao componente de tarefas colunas por time, prazo em horas úteis, checklist obrigatório, raias, lote, filtros salvos, delegação, comentários, anexos e recorrência | 0 | promo-tarefas (novo) (PT) | Não marcado | RB-001 | 43 |
| RB-003 | [Fundação (tarefas)] Migration-modelo das tabelas de tarefas (com GRANT + RLS + policy), Edges `tarefas-api`/`tarefas-inbox` assinadas e checagem de hash da cópia vendor | 0 | promo-tarefas (novo) (PT) | Migration-modelo no repo novo, testada em Postgres descartável; o anexo não marca DDL de produção (deduzido) | RB-001 | 44 |
| RB-004 | [Fundação (eventos)] Kit de eventos (outbox + despachante assinado + inbox) copiado por versão junto do promo-tarefas; assinatura obrigatória | 0 | promo-tarefas (novo) (PT) | Migration-modelo (outbox/inbox) no repo novo, testada em Postgres descartável; o anexo não marca DDL de produção (deduzido) | RB-003 | 45 |
| RB-005 | [Fundação (calendário)] Feriados e horas úteis com fonte única no DP (leitura assinada + evento `calendario.feriado.*`) | 0 | Departamento_Pessoal_V3 (DP) | Sim (DDL) — outras flags: DEC-02 | — · DP #1038 (42 migrations aguardando) vai antes | 46 |
| RB-006 | [Pessoas/DP (fundação)] Fila de saída de colaborador no DP (evento #39) + leitura assinada de colaborador, cargo e departamento | 0 | Departamento_Pessoal_V3 (DP) | Sim (DDL) | RB-004 · Hello #636 e Estoki #694 já leem o DP: alinhar o contrato | 47 |
| RB-007 | [Fundação (tarefas)] O Zapp passa a usar a cópia vendor do promo-tarefas, sem mudar comportamento (72 testes verdes) | 0 | Zapp_Web_V2 (ZA) | Não marcado | RB-003 · 52 PRs abertas no Zapp: conferir que nenhuma toca `src/components/tasks` | 48 |
| RB-026 | [Fundação (tarefas)] 'Minhas tarefas' no Zapp: cópia editável de todas as tarefas do colaborador, sincronizada nos dois sentidos; aprovação de pagamento nunca vale feita no Zapp | 1 | Zapp_Web_V2 (ZA) | Sim (DDL) | RB-007, RB-024 | 76 |
| RB-147 | [Financeiro interno] Despesas e reembolso (relatório, viagem, solicitações gerais) com aprovação chefe → diretor | 5 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-024 | 235 |
| RB-152 | [Gestão (painel)] Painel da diretoria (vendas, operação, dinheiro) e resumo diário pelo Zapp | 5 | Promo_Champions_V2.1 (CH) | Não marcado — outras flags: DEC-16 | RB-054, RB-141 | 240 |
| RB-155 | [Cadastros] Fornecedores e transportadoras no Singu com listas CATEGORIA, TIPO e RAMO e telas próprias; Supply e Loggi leem | 6 | Singu_V2 (SI) | Sim (DDL) | RB-014 | 252 |
| RB-159 | [Pessoas/DP] Contratação por fases no DP (exame, documentos, TI, ponto, estoque, estação), uma fase abrindo a seguinte; contratos Autônomo e Trainee | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) | RB-006 · DP #1038, #1035 | 265 |
| RB-160 | [TI (acessos)] Cargo → papel por sistema; eventos `acesso.provisionar`/`acesso.revogar`; relatório mensal 'quem tem acesso a quê' | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) | RB-006 | 266 |
| RB-161 | [TI (acessos)] Champions: desligamento desativa o login e devolve a carteira à fila (RN-19); provisionar cria login com papel do cargo | 7 | Promo_Champions_V2.1 (CH) | Sim (DDL) | RB-160 | 267 |
| RB-162 | [TI (acessos)] Gifts: login criado/desativado por `acesso.provisionar`/`acesso.revogar` (idem RB-161) | 7 | Promo_Gifts_V4 (GI) | Sim (DDL) | RB-160 | 268 |
| RB-163 | [TI (acessos)] Singu: login por evento de acesso, com a carteira transferida (`singu.carteira.transferida`) | 7 | Singu_V2 (SI) | Sim (DDL) | RB-160 | 269 |
| RB-164 | [TI (acessos)] Zapp: login por evento de acesso, reatribuindo conversas e número | 7 | Zapp_Web_V2 (ZA) | Sim (DDL) | RB-160 | 270 |
| RB-165 | [TI (acessos)] Hello: login e ramal por evento de acesso | 7 | Hello_V3 (HE) | Sim (DDL) | RB-160 · Hello #636 | 271 |
| RB-166 | [TI (acessos)] Design: login por evento de acesso | 7 | Promo_Design_V2 (DS) | Sim (DDL) | RB-160 | 272 |
| RB-167 | [TI (acessos)] Fast: login por evento de acesso (operador × máquina) | 7 | Fast_Gravacoes_V2 (FG) | Sim (DDL) | RB-160 | 273 |
| RB-168 | [TI (acessos)] Supply: login por evento de acesso | 7 | Promo_Supply_V2 (SU) | Sim (DDL) | RB-160 | 274 |
| RB-169 | [TI (acessos)] Finance: login por evento de acesso; a alçada passa ao substituto | 7 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-160 | 275 |
| RB-170 | [TI (acessos)] Estoki: login por evento de acesso | 7 | Estoki_V2 (ES) | Sim (DDL) | RB-160 · Estoki #694 | 276 |
| RB-171 | [TI (acessos)] Loggi: login por evento de acesso | 7 | Loggi_Flow_V2 (LO) | Sim (DDL) | RB-160 | 277 |
| RB-172 | [TI (acessos)] Lalamove V2: login por evento de acesso | 7 | Lalamove_V2 (LA) | Sim (DDL) | RB-160 | 278 |
| RB-173 | [Pessoas/DP] Férias com 3º nível (diretor) e ordem RH → coordenador → diretor | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) | — | 279 |
| RB-174 | [Pessoas/DP] `funcionario.ausencia` com substituto para Champions, Hello e Zapp redistribuírem o atendimento | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) | RB-006 | 280 |
| RB-175 | [Pessoas/DP] Fluxo do atestado: leitura do documento, validação manual, ajuste do ponto, inconsistência | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) — outras flags: $ (leitura por IA) | — | 281 |
| RB-176 | [Pessoas/DP] EPI: ficha cargo × EPIs obrigatórios e pedido de EPI que vira tarefa do estoque | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) | — | 282 |
| RB-177 | [Pessoas/DP] Percentual de hora extra configurável pela convenção (hoje 50% fixo; Bitrix 55%) | 7 | Departamento_Pessoal_V3 (DP) | Não marcado; percentual configurável sugere configuração gravada (deduzido, NÃO VERIFICADO) — outras flags: DEC-14 | — | 283 |
| RB-178 | [Pessoas/DP] Vale com teto de 30%, situação 'pausado', comprovante, vínculo à folha e campanha mensal pelo Zapp (dia 14) | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) | RB-048 | 284 |
| RB-179 | [Pessoas/DP] Pedido de pagamento do DP ao Finance (folha, vale-transporte por PIX, exame admissional, empréstimo) | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) — outras flags: DEC-14 | RB-009 | 285 |
| RB-180 | [Pessoas/DP] Finance recebe os pedidos de pagamento do DP e é dono do título de vale e empréstimo | 7 | Promo_Finance_V2 (FI) | Sim (DDL) — outras flags: DEC-14 | RB-179 | 286 |
| RB-181 | [Pessoas/DP] Empréstimo com 3 autorizações e 'negado'; pessoal × eConsignado; DSR sobre comissões e hora extra como verbas próprias | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) | — | 287 |
| RB-182 | [Pessoas/DP] Avaliações de experiência de 15, 30, 60 e 90 dias criadas sozinhas após a admissão | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) | RB-187 | 288 |
| RB-183 | [Pessoas/DP] As 11 trilhas de onboarding cadastradas e ligadas à admissão | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) | RB-159 · DP #1035 | 289 |
| RB-184 | [Pessoas/DP] Banco de talentos portado do People Hub para o DP | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) — outras flags: DEC-14 | — | 290 |
| RB-185 | [Pessoas/DP] Recrutamento com etapas, 11 testes, vídeo-entrevista e campos; contratado vira admissão | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) — outras flags: DEC-14 | RB-159 | 291 |
| RB-186 | [Pessoas/DP] Checagens do candidato (restrições, processos, redes) só depois de parecer jurídico/LGPD e com consentimento | 7 | Departamento_Pessoal_V3 (DP) | Não marcado; consentimento registrado sugere dado novo (deduzido, NÃO VERIFICADO) — outras flags: DEC-14; $ | RB-185 | 292 |
| RB-187 | [Pessoas/DP · TI · limpeza] Adoção do promo-tarefas no DP: quadros DP/RH e TI; admissão, desligamento, acessos, férias; recorrentes de backup e limpeza | 7 | Departamento_Pessoal_V3 (DP) | Sim (DDL) — outras flags: DEC-14 (limpeza) | RB-003 | 293 |
| RB-188 | [TI · patrimônio] Patrimônio (RN-32): bens, depreciação, manutenção, computador/celular para auditoria de acessos, licenças de TI | 7 | Promo_Finance_V2 (FI) | Sim (DDL) — outras flags: DEC (DD-64) | — | 294 |
| RB-189 | [Compra interna] Compra interna (DP, TI, limpeza e copa): solicitação → validação → compra → estoque → retirada | 7 | Promo_Finance_V2 (FI) | Sim (DDL) | RB-111 (retirada no Estoki) | 295 |
| RB-190 | [Pessoas (pontuação)] Task Gifts só lê `tarefa.concluida`/`tarefa.cancelada` e dá pontos (atraso perde); `task_scores` sem id do Bitrix | 7 | Task_Gifts_V2 (TG) | Sim (DDL) — outras flags: DEC-15 | RB-026 | 296 |
| RB-192 | [TI (agentes de IA)] Bots do Bitrix como agentes do Fator X (financeiro, logística, gravação, sentinela, assistente comercial) | 7 | Fator_X_V2 (FX) | Não marcado — outras flags: $ (IA) | RB-048 | 298 |
| RB-193 | [Corte (ponte do sistema novo)] Desliga no Champions o `bitrix24-sync` e o push de vendas ao Bitrix — passo relacionado (deduzido): P06–P14 | 8 | Promo_Champions_V2.1 (CH) | Sim — rotina agendada (DDL) | Corte Comercial | 308 |
| RB-194 | [Corte (ponte do sistema novo)] Desliga no Gifts `sync-quote-bitrix`, botão "Sincronizar tudo", `quote-sync`, `bitrix-sync` — passo relacionado (deduzido): P07–P10 | 8 | Promo_Gifts_V4 (GI) | Não (só desliga, sem apagar) | Corte Orçamento | 309 |
| RB-195 | [Corte (ponte do sistema novo)] Confere o desligamento do `bitrix-api` (`crm.lead.add`) no Zapp, feito pela PR Zapp #3663 — passo relacionado (deduzido): P04–P05 | 8 | Zapp_Web_V2 (ZA) | Não (só desliga, sem apagar) | Zapp #3663 | 310 |
| RB-196 | [Corte (ponte do sistema novo)] Desliga no Hello o `bitrix-api` e a fila `crm_sync_queue` → Bitrix (cron de 5 min) — passo relacionado (deduzido): P05 | 8 | Hello_V3 (HE) | Sim — rotina agendada (DDL) | RB-029, corte Telefonia | 311 |
| RB-197 | [Corte (ponte do sistema novo)] Desliga no Singu `bitrix-outbound`, `bitrix24-webhook`, `evolution-bitrix-connector` — passo relacionado (deduzido): P01–P02 | 8 | Singu_V2 (SI) | Não (só desliga, sem apagar) | Corte Cadastros | 312 |
| RB-198 | [Corte (ponte do sistema novo)] Desliga no Lux o `oracle-push-bitrix` — passo relacionado (deduzido): P01 | 8 | Promo_Lux_V2 (LX) | Não (só desliga, sem apagar) | RB-153 | 313 |
| RB-199 | [Corte (ponte do sistema novo)] Desliga no Fuxico o `bitrix24-sync` e passa a registrar o e-mail no Singu (`interacao.registrada` canal e-mail) — passo relacionado (deduzido): P05, P12 | 8 | Fuxico_V2 (FU) | Sim (DDL) | Corte Comercial | 314 |
| RB-200 | [Corte (ponte do sistema novo)] Desliga no Design o `_shared/bitrix.ts` e o dispatcher legado — passo relacionado (deduzido): P08–P09, P20 | 8 | Promo_Design_V2 (DS) | Não (só desliga, sem apagar) | Corte Artes | 315 |
| RB-201 | [Corte (ponte do sistema novo)] Desliga no Fast o push do `bitrix24-sync` por status e o pull de negócios — passo relacionado (deduzido): P31–P33 | 8 | Fast_Gravacoes_V2 (FG) | Não (só desliga, sem apagar) | Corte Gravação | 316 |
| RB-202 | [Corte (ponte do sistema novo)] Desliga no Estoki o `src/config/bitrix24-client.ts` — passo relacionado (deduzido): P28–P30, P34 | 8 | Estoki_V2 (ES) | Não (só desliga, sem apagar) | Corte Estoque | 317 |
| RB-203 | [Corte (ponte do sistema novo)] Desliga no Loggi o `bitrix24-integration` e a tela `/bitrix24` — passo relacionado (deduzido): P26–P27, P35, P38 | 8 | Loggi_Flow_V2 (LO) | Não (só desliga, sem apagar) | Corte Logística | 318 |
| RB-204 | [Corte (ponte do sistema novo)] Desliga no Lalamove V2 `bitrix24-sync`, `bitrix24-process-queue` e fluxos f00–f04 — passo relacionado (deduzido): P26–P27 | 8 | Lalamove_V2 (LA) | Sim — rotina agendada (DDL) | RB-089, RB-090, corte Logística | 319 |
| RB-205 | [Corte (ponte do sistema novo)] Desliga no Finance as 6 funções de sync/webhook/tributário com o Bitrix — passo relacionado (deduzido): P16, P23, P36, P40 | 8 | Promo_Finance_V2 (FI) | Não (só desliga, sem apagar) | Corte Financeiro | 320 |
| RB-206 | [Corte (ponte do sistema novo)] Desliga no DP o `sincronizar-bitrix`; campos `bitrix_*`/`timeman_*` ficam sem uso | 8 | Departamento_Pessoal_V3 (DP) | Não (só desliga, sem apagar) | Corte RH | 321 |
| RB-207 | [Corte (ponte do sistema novo)] Desliga no Task Gifts `createBitrixTaskScore` e `VITE_BITRIX_WEBHOOK_URL` | 8 | Task_Gifts_V2 (TG) | Não (só desliga, sem apagar) | RB-190 | 322 |
| RB-208 | [Corte (ponte do sistema novo)] Desliga no Fator X `bitrix24-webhook`, `crm-bitrix-sync`, `bitrix24-oauth` | 8 | Fator_X_V2 (FX) | Não (só desliga, sem apagar) | RB-192 | 323 |
| RB-209 | [Corte (ponte do sistema novo)] Desliga no Brindes Sicoob `sync-quote-bitrix`, `bitrix-sync` (já sem chamador) | 8 | Brindes_Sicoob_V2 | Não (só desliga, sem apagar) — outras flags: DEC (passos do Sicoob) | decisão do dono nos passos de remoção do Sicoob | 324 |
| RB-210 | [Prova] fluxo SDR ponta a ponta (`/sdr`, cadência `prospecting`, SPA 2010) — passo relacionado (deduzido): P03 | 8 | Promo_Champions_V2.1 (CH) | Não (só testes) | — | 330 |
| RB-211 | [Prova] pagamento parcial, contas bancárias por empresa e receptor do Asaas com assinatura — passo relacionado (deduzido): P23, P40 | 8 | Promo_Finance_V2 (FI) | Não (só testes) | — | 331 |
| RB-212 | [Prova] movimentos de estoque e `transferir_estoque` (SPA 1486) — passo relacionado (deduzido): P30 | 8 | Estoki_V2 (ES) | Não (só testes) | — | 332 |
| RB-213 | [Prova] agendamento, troca de motorista e taxa de prioridade da Lalamove — passo relacionado (deduzido): P26–P27 | 8 | Lalamove_V2 (LA) | Não (só testes) | — | 333 |
| RB-214 | [Prova] rodízio, histórico da carteira e "última atualização" (depois da PR Singu #557) — passo relacionado (deduzido): P02, P45 | 8 | Singu_V2 (SI) | Não (só testes) | — | 334 |
| RB-215 | [Prova] valor total ↔ unitário da cotação e pedido automático SPOT/XBZ — passo relacionado (deduzido): P21–P22 | 8 | Promo_Supply_V2 (SU) | Não (só testes) | — | 335 |
| RB-216 | [Prova] nota da ligação por IA e extração de campos (CoPilot do Bitrix) no Hello — passo relacionado (deduzido): P05 | 8 | Hello_V3 (HE) | Não (só testes) | — | 336 |
| RB-217 | [Prova] mensagem de boas-vindas e filas do Zapp (Canal Aberto) — passo relacionado (deduzido): P05 | 8 | Zapp_Web_V2 (ZA) | Não (só testes) | — | 337 |
| RB-218 | [Fundação (robôs)] Motor de robôs por etapa no promo-tarefas (tabelas, gatilhos, ações, fila `SKIP LOCKED`, cascata máxima 3) | 0 | promo-tarefas (novo) (PT) | Tabelas `robos`… no repo novo, testadas em Postgres descartável; o anexo não marca DDL de produção (deduzido) | RB-003, RB-004 | 345 |
| RB-219 | [Corte (atividade real)] traz do Bitrix (só leitura) os leads de ligação de entrada de número desconhecido, na janela que o dono escolher — passo relacionado (deduzido): P04–P05 | 8 | Singu_V2 (SI) | Não marcado (rotina de carga única) — outras flags: DEC-18 (janela) | RB-027, RB-029 | 397 |
| RB-220 | [Corte (atividade real)] tarefas avulsas abertas no Bitrix no dia do corte recriadas pela `tarefas-api` no sistema do time | 8 | promo-tarefas (novo) (PT) | Não marcado (rotina de carga única) | RB-003, adoção de tarefas do time | 398 |
| RB-221 | [Corte (atividade real)] gravações (914 desde 01/11) e registro das ligações trazidos para o Hello, ligados ao contato no Singu — passo relacionado (deduzido): P05 | 8 | Hello_V3 (HE) | Não marcado (rotina de carga única) — outras flags: DEC-18; $ (armazenamento) | RB-029, RB-030 | 399 |
| RB-222 | [Fundação (robôs)] Tela "Robôs" com listas fechadas, modo ensaio, versão, desligar/desfazer e 2ª aprovação para robô de dinheiro, NF, cancelamento ou mensagem ao cliente | 0 | promo-tarefas (novo) (PT) | Não marcado; versão e registro usam as tabelas do RB-218 (deduzido) — outras flags: DEC-19 | RB-218 | 346 |

**Conferência da cobertura:**

- Cartões em alguma seção de passo: 150 distintos (243 ocorrências, porque um cartão pode estar em mais de um passo).
- Cartões sem passo: 74. Sobreposição entre as duas seções: 0.
- União: **224 de 224** (RB-001 a RB-224). Números que faltam: nenhum. Números citados que não existem no anexo: nenhum (busca de todo `RB-nnn` no anexo também não achou número fora de 001-224).
- Os IDs não seguem a ordem das ondas: RB-223 e RB-224 estão na Onda 2 (linhas 112-113); RB-218 e RB-222 na Onda 0 (seção "Motor de robôs", linhas 345-346, que manda colocá-los "na Onda 0, depois do RB-004", linha 341); RB-219 a RB-221 são do corte (linhas 397-399) e contam na Onda 8.

## Resumo das ondas 0–8

| Onda | Nome | Nº de cartões | Sistemas | O que destrava | Estimativa relativa (seção 5) | Fonte (linhas) |
|---|---|---|---|---|---|---|
| 0 | Fundação (componente de tarefas, kit de eventos, feriados, colaborador) + motor de robôs | 9 (2 com DDL) | DP, PT, ZA (3) | As peças que todas as outras ondas usam, feitas uma vez (linha 38): componente de tarefas, motor de robôs, kit de eventos, feriados, colaborador | 6,50 un. (5%) | 36, 341; tabela 458 |
| 1 | Dinheiro seguro (Supply pede, Finance paga; PIX; NF por empresa; crédito) | 19 (18 com DDL) | CH, FI, SI, SU, ZA (5) | Nenhum real sai sem o Financeiro, para a chave certa, com a alçada do dono; NF pela empresa certa; crédito pela regra (linha 54) | 11,50 un. (10%) | 52; tabela 459 |
| 2 | A venda sem Bitrix (lead → orçamento → pedido formalizado) | 28 (21 com DDL) | CH, GI, HE, SI, SITE, SU, ZA (7) | Lead num lugar só, orçamento com itens, cadência na régua do dono, pedido formalizado e com crédito (linha 82) | 15,75 un. (13%) | 80; tabela 460 |
| 3 | O pedido vira O.S. e compra (Champions → Design / Supply → Fast) | 30 (26 com DDL) | CH, DS, FG, GI, SU (5) | Item chega ao Design e ao Supply com valor, prazo, técnica e grupo; O.S. completa; compra com +2% (linha 119) | 17,50 un. (15%) | 117; tabela 461 |
| 4 | O material chega a SP e é produzido (Supply → Loggi/Lalamove → Estoki → Fast) | 42 (40 com DDL) | ES, FG, FI, LA, LO, SU (6) | Coleta avisa quem recebe; recebimento confere; triagem libera gravação e 2º pagamento; 1ª peça e perdas seguem o dono (linha 158) | 25,25 un. (21%) | 156; tabela 462 |
| 5 | Faturar, expedir, entregar, cobrar e pós-venda | 28 (23 com DDL) | CH, ES, FI, LA, LO, ZA (6) | Sem NF não despacha; entrega avisa vendedor e Financeiro; cobrança pelo Zapp; pós-venda abre sozinho (linha 209) | 15,75 un. (13%) | 207; tabela 463 |
| 6 | Cadastros e inteligência comercial (Lux → Singu) | 6 (4 com DDL) | LX, SI (2) | O que o Lux capta entra no Singu (dono); fornecedores, transportadoras e concorrentes completos (linha 246) | 3,75 un. (3%) | 244; tabela 464 |
| 7 | Pessoas, TI e limpeza (DP V3, Finance, Task Gifts, Fator X) | 34 (30 com DDL) | CH, DP, DS, ES, FG, FI, FX, GI, HE, LA, LO, SI, SU, TG, ZA (15) | O DP abastece todos; acesso nasce e morre com o colaborador; listas de aprovação viram tarefa e pedido de pagamento (linha 261) | 15,25 un. (13%) | 259; tabela 465 |
| 8 | Corte: pontes dos sistemas novos + cartões de prova + atividade real | 28 (4 com DDL) | Brindes_Sicoob_V2, CH, DP, DS, ES, FG, FI, FU, FX, GI, HE, LA, LO, LX, PT, SI, SU, TG, ZA (19) | Desliga, por área e sem apagar, o código dos sistemas novos que fala com o Bitrix; prova o que está sem teste; traz leads de ligação, tarefas abertas e gravações (linhas 304, 393) | 8,75 un. (7%) | 302, 326, 391; tabela 466 |
| **Total** | | **224** (168 com DDL) | | | ≈ 120 unidades (1 unidade = montar o repositório-fonte de tarefas a partir do Zapp; P = 0,25 · M = 0,5 · G = 1, linha 454) | 467 |

Conferência: as contagens de cartões e de cartões com DDL por onda, recalculadas pelo script, batem com a tabela da seção 5 (linhas 458-467). O número de repositórios por onda (entre parênteses na coluna "Sistemas") também bate com a coluna "Repositórios em paralelo" da seção 5 (3, 5, 7, 5, 6, 6, 2, 15, 19). Leitura do anexo (linha 471): as Ondas 3 e 4 são as maiores e mais paralelas; o que limita é a aprovação das migrations e as decisões DEC-01 e DEC-02, que seguram a Onda 0 inteira.

## Lote de migrations por sistema e onda

Regra do plano: 168 dos 224 cartões mexem no banco de produção (DDL) e, pela regra 6/7, a PR fica aberta para o dono; proposta: **um lote de migrations por sistema por onda**, cerca de 48 aprovações no plano inteiro em vez de 168 (linhas 13, 24, 471). Nome do lote nesta extração: "lote <sistema> onda <n>". A flag "DDL (rotina)" é rotina agendada (cron) e entra no lote do mesmo sistema e onda.

| Sistema | Onda | RB com migration | Observação |
|---|---|---|---|
| Departamento_Pessoal_V3 (DP) | 0 | RB-005, RB-006 (2) | lote Departamento_Pessoal_V3 onda 0; DP #1038 (42 migrations aguardando o dono) vai antes (RB-005, linha 46); RB-005 também depende da DEC-02 |
| Promo_Champions_V2.1 (CH) | 1 | RB-023 (1) | lote Promo_Champions_V2.1 onda 1; CH #1079 mexe em outra função (RB-023) |
| Promo_Finance_V2 (FI) | 1 | RB-009, RB-010, RB-011, RB-012, RB-016, RB-018, RB-022, RB-024 (8) | lote Promo_Finance_V2 onda 1; Finance #768 (7 migrations de produção) entra antes (RB-009, linha 59); RB-018 tem SEG e DEC-03 |
| Singu_V2 (SI) | 1 | RB-014, RB-015 (2) | lote Singu_V2 onda 1; Singu #554 e #552 abertas: alinhar (RB-014) |
| Promo_Supply_V2 (SU) | 1 | RB-008, RB-013, RB-019, RB-020, RB-021, RB-025 (6) | lote Promo_Supply_V2 onda 1; RB-021 depende da DEC-03; RB-020 tem custo ($) do Escavador |
| Zapp_Web_V2 (ZA) | 1 | RB-026 (1) | lote Zapp_Web_V2 onda 1 |
| Promo_Champions_V2.1 (CH) | 2 | RB-028, RB-042, RB-043, RB-045, RB-046, RB-049 (6) | lote Promo_Champions_V2.1 onda 2; RB-043 depende da DEC-16; CH #1076 mexe no follow-up |
| Promo_Gifts_V4 (GI) | 2 | RB-034, RB-035, RB-036, RB-037, RB-038, RB-044, RB-223 (7) | lote Promo_Gifts_V4 onda 2; Inclui rotina agendada desligada (RB-044); RB-035 depende da DEC-06; Gifts #4492 e #4519 mexem na validade (RB-034) |
| Hello_V3 (HE) | 2 | RB-029 (1) | lote Hello_V3 onda 2; Hello #636 (RB-029) |
| Singu_V2 (SI) | 2 | RB-027, RB-050, RB-051, RB-052, RB-224 (5) | lote Singu_V2 onda 2; RB-027 depende da DEC-07; Singu #557 (rodízio) antes do RB-224 |
| Promo_Supply_V2 (SU) | 2 | RB-040 (1) | lote Promo_Supply_V2 onda 2 |
| Zapp_Web_V2 (ZA) | 2 | RB-031 (1) | lote Zapp_Web_V2 onda 2; Zapp #3663 desliga o `crm.lead.add` (RB-031, não duplicar) |
| Promo_Champions_V2.1 (CH) | 3 | RB-053, RB-054, RB-055 (3) | lote Promo_Champions_V2.1 onda 3; RB-053 vai depois do RB-023 (mesmo arquivo de migration) |
| Promo_Design_V2 (DS) | 3 | RB-056, RB-057, RB-058, RB-059, RB-062, RB-063, RB-064, RB-065, RB-067 (9) | lote Promo_Design_V2 onda 3; RB-058 (DEC-08), RB-062 (DEC-09), RB-065 (decisão de metas DD-84, sem número DEC) |
| Fast_Gravacoes_V2 (FG) | 3 | RB-061, RB-081 (2) | lote Fast_Gravacoes_V2 onda 3; Fast #572, #562, #539 mexem na ficha: RB-081 depois delas |
| Promo_Gifts_V4 (GI) | 3 | RB-066, RB-079 (2) | lote Promo_Gifts_V4 onda 3 |
| Promo_Supply_V2 (SU) | 3 | RB-069, RB-070, RB-071, RB-072, RB-074, RB-075, RB-076, RB-077, RB-078, RB-082 (10) | lote Promo_Supply_V2 onda 3; RB-070 (DEC-08), RB-076 (DEC-05, DEC-12); Supply #860 (types) no RB-069 |
| Estoki_V2 (ES) | 4 | RB-097, RB-098, RB-100, RB-101, RB-102, RB-103, RB-104, RB-105, RB-106, RB-107, RB-108, RB-109, RB-110, RB-111, RB-121 (15) | lote Estoki_V2 onda 4; RB-100 e RB-108 (DEC-13), RB-109 (DEC-10); Estoki #687 e #694 antes do RB-104 |
| Fast_Gravacoes_V2 (FG) | 4 | RB-112, RB-113, RB-114, RB-115, RB-116, RB-117, RB-118, RB-119, RB-120, RB-124 (10) | lote Fast_Gravacoes_V2 onda 4; RB-114 (DEC-09), RB-115 (DEC-12), RB-124 (DEC-10) |
| Promo_Finance_V2 (FI) | 4 | RB-123 (1) | lote Promo_Finance_V2 onda 4 |
| Lalamove_V2 (LA) | 4 | RB-090, RB-094, RB-095, RB-096 (4) | lote Lalamove_V2 onda 4; RB-094 e RB-095 dependem da DEC-11; RB-090 tem SEG |
| Loggi_Flow_V2 (LO) | 4 | RB-084, RB-086, RB-087, RB-088, RB-089, RB-091, RB-092, RB-093, RB-122 (9) | lote Loggi_Flow_V2 onda 4; RB-084 depende da DEC-11 |
| Promo_Supply_V2 (SU) | 4 | RB-083 (1) | lote Promo_Supply_V2 onda 4 |
| Promo_Champions_V2.1 (CH) | 5 | RB-140, RB-148, RB-149 (3) | lote Promo_Champions_V2.1 onda 5; RB-148 e RB-149 (DEC-16) |
| Estoki_V2 (ES) | 5 | RB-125, RB-126, RB-127 (3) | lote Estoki_V2 onda 5; RB-127 (DEC-10); Estoki #698 (picking) antes do RB-125 |
| Promo_Finance_V2 (FI) | 5 | RB-130, RB-131, RB-132, RB-133, RB-141, RB-142, RB-143, RB-144, RB-145, RB-146, RB-147 (11) | lote Promo_Finance_V2 onda 5; RB-130 (DEC-03), RB-132 e RB-133 (DEC-04); RB-141 depende da PR CH #1079 |
| Lalamove_V2 (LA) | 5 | RB-138 (1) | lote Lalamove_V2 onda 5 |
| Loggi_Flow_V2 (LO) | 5 | RB-134, RB-136, RB-137, RB-139 (4) | lote Loggi_Flow_V2 onda 5 |
| Zapp_Web_V2 (ZA) | 5 | RB-150 (1) | lote Zapp_Web_V2 onda 5; RB-150 tem SEG e DEC-17 |
| Singu_V2 (SI) | 6 | RB-154, RB-155, RB-156, RB-158 (4) | lote Singu_V2 onda 6; RB-158 (DEC-12) |
| Promo_Champions_V2.1 (CH) | 7 | RB-161 (1) | lote Promo_Champions_V2.1 onda 7 |
| Departamento_Pessoal_V3 (DP) | 7 | RB-159, RB-160, RB-173, RB-174, RB-175, RB-176, RB-178, RB-179, RB-181, RB-182, RB-183, RB-184, RB-185, RB-187 (14) | lote Departamento_Pessoal_V3 onda 7; RB-179, 184, 185, 187 (DEC-14); DP #1038 e #1035 antes do RB-159; DP #1035 antes do RB-183 |
| Promo_Design_V2 (DS) | 7 | RB-166 (1) | lote Promo_Design_V2 onda 7 |
| Estoki_V2 (ES) | 7 | RB-170 (1) | lote Estoki_V2 onda 7; Estoki #694 (RB-170) |
| Fast_Gravacoes_V2 (FG) | 7 | RB-167 (1) | lote Fast_Gravacoes_V2 onda 7 |
| Promo_Finance_V2 (FI) | 7 | RB-169, RB-180, RB-188, RB-189 (4) | lote Promo_Finance_V2 onda 7; RB-180 (DEC-14), RB-188 (decisão DD-64, sem número DEC) |
| Promo_Gifts_V4 (GI) | 7 | RB-162 (1) | lote Promo_Gifts_V4 onda 7 |
| Hello_V3 (HE) | 7 | RB-165 (1) | lote Hello_V3 onda 7; Hello #636 (RB-165) |
| Lalamove_V2 (LA) | 7 | RB-172 (1) | lote Lalamove_V2 onda 7 |
| Loggi_Flow_V2 (LO) | 7 | RB-171 (1) | lote Loggi_Flow_V2 onda 7 |
| Singu_V2 (SI) | 7 | RB-163 (1) | lote Singu_V2 onda 7 |
| Promo_Supply_V2 (SU) | 7 | RB-168 (1) | lote Promo_Supply_V2 onda 7 |
| Task_Gifts_V2 (TG) | 7 | RB-190 (1) | lote Task_Gifts_V2 onda 7; RB-190 (DEC-15) |
| Zapp_Web_V2 (ZA) | 7 | RB-164 (1) | lote Zapp_Web_V2 onda 7 |
| Promo_Champions_V2.1 (CH) | 8 | RB-193 (1) | lote Promo_Champions_V2.1 onda 8; Só rotina: desagendar `bitrix24-sync` (RB-193); depende do corte Comercial |
| Fuxico_V2 (FU) | 8 | RB-199 (1) | lote Fuxico_V2 onda 8; RB-199 grava o e-mail no Singu; depende do corte Comercial |
| Hello_V3 (HE) | 8 | RB-196 (1) | lote Hello_V3 onda 8; Só rotina: cron de 5 min da `crm_sync_queue` (RB-196); depende do corte Telefonia |
| Lalamove_V2 (LA) | 8 | RB-204 (1) | lote Lalamove_V2 onda 8; Só rotina (RB-204); depende do corte Logística |

**Total: 48 lotes** para 168 cartões com DDL. O anexo diz "cerca de 48" (linhas 13 e 471); a contagem exata pela coluna "Dono" dá 48.

Cartões **sem** flag DDL no anexo cujo texto sugere dado novo (deduzido; não entram na conta acima):

| Sistema | Onda | RB | Observação |
|---|---|---|---|
| promo-tarefas (novo) (PT) | 0 | RB-003 | Migration-modelo no repo novo, testada em Postgres descartável; o anexo não marca DDL de produção (deduzido) |
| promo-tarefas (novo) (PT) | 0 | RB-004 | Migration-modelo (outbox/inbox) no repo novo, testada em Postgres descartável; o anexo não marca DDL de produção (deduzido) |
| promo-tarefas (novo) (PT) | 0 | RB-218 | Tabelas `robos`… no repo novo, testadas em Postgres descartável; o anexo não marca DDL de produção (deduzido) |
| promo-tarefas (novo) (PT) | 0 | RB-222 | Não marcado; versão e registro usam as tabelas do RB-218 (deduzido) |
| Promo_Gifts_V4 (GI) | 2 | RB-039 | Não marcado; a marca "a revisar" no produto sugere campo novo (deduzido, NÃO VERIFICADO) |
| Promo_Supply_V2 (SU) | 3 | RB-073 | Não marcado; lista de transmissão e textos-modelo sugerem dado novo (deduzido, NÃO VERIFICADO) |
| Promo_Design_V2 (DS) | 3 | RB-080 | Não marcado; vínculo O.S. ↔ ficha pode exigir coluna (deduzido, NÃO VERIFICADO) |
| Departamento_Pessoal_V3 (DP) | 7 | RB-177 | Não marcado; percentual configurável sugere configuração gravada (deduzido, NÃO VERIFICADO) |
| Departamento_Pessoal_V3 (DP) | 7 | RB-186 | Não marcado; consentimento registrado sugere dado novo (deduzido, NÃO VERIFICADO) |

## Decisões e travas

### Seção 4 — decisões do dono que travam cartões (com a recomendação do anexo)

| DEC | Decisão (1 linha) | Recomendação do anexo | Cartões travados | Linha |
|---|---|---|---|---|
| DEC-01 | Criar o repositório novo `promo-tarefas` (mudança de arquitetura) | Sim, com cópia versionada (sem pacote npm) | RB-001 e, por ele, toda a DD-88 | 432 |
| DEC-02 | Feriados e expediente com o DP V3 como fonte única | Sim | RB-005 e todo prazo em horas úteis | 433 |
| DEC-03 | Emitentes × empresas (DD-17) e autorizar as 3 contas do Bling (só o dono, DD-23) | Confirmar a lista da SPA 1790 (4 emitentes) e autorizar | RB-018, 021, 130 | 434 |
| DEC-04 | Modo fiscal (DD-27), NF de transporte com 1/4 do valor (DD-30), venda à ordem (DD-26) | Vendedor escolhe o modo no pedido; 1/4 só com parecer do contador; venda à ordem só para o Sicoob | RB-132, 133 | 435 |
| DEC-05 | Destino da O.S. fechada (DD-11) | Gravação interna → Fast; externa e fabricado → Supply | RB-068, 076 | 436 |
| DEC-06 | Existe prazo para montar o orçamento (4/24/48 h)? | Sim, como no BizProc 4852 | RB-035 | 437 |
| DEC-07 | Conversa no WhatsApp do vendedor: dele ou da fila? Quem é o coordenador comercial (DD-33)? | Carteira fica com o vendedor; desconhecido vai à fila; nomear o coordenador (até lá, o diretor) | RB-027 | 438 |
| DEC-08 | Arredondamento do +2%/+3% | Para cima, peça inteira | RB-058, 070 | 439 |
| DEC-09 | Quando o cliente também aprova a 1ª peça (DD-40) | Quando pediu, 1ª compra, cor de marca crítica, fabricado sob medida | RB-062, 114 | 440 |
| DEC-10 | Dono do box de saída (Estoki × Loggi) e formato do endereço do estoque | Box no Estoki; manter o formato de endereço que o Estoki já lê | RB-109, 124, 127, 128 | 441 |
| DEC-11 | Lalamove: corridas mínimas do motorista (70 × 100 × 50) e teto de R$ 150 sem aprovação (DD-13) | 100 corridas e R$ 150 | RB-084, 094, 095 | 442 |
| DEC-12 | RN-13 vale para gravadora externa (DD-50)? RD Bonés segue em fatura mensal (DD-49)? | Sim e sim | RB-076, 115, 158 | 443 |
| DEC-13 | Triagem opcional para suprimento e estoque liso? Tempos de permanência 4 h / 8 h / 24 h / 30 dias? | Triagem sempre, menos suprimento; aceitar os tempos | RB-100, 108 | 444 |
| DEC-14 | Pessoas: DP pede pagamento (DD-67)? Hora extra 55%? Variável não comercial? Recrutamento no DP ou Match (DD-09)? Checagens só com parecer jurídico? Limpeza no DP? | Sim (Finance dono do título); conferir convenção; só depois da DD-32; DP; sim, jurídico antes; sim | RB-157, 177, 179, 180, 184–187, 191 | 445 |
| DEC-15 | Task Gifts continua só como pontuação? | Sim | RB-190 | 446 |
| DEC-16 | Comercial: % de comissão (DD-32), expedição parcial (DD-63), painel da diretoria (DD-08), temperatura do cliente | Tabela de % por papel até o dono fixar; vendedor pede e Gestão Administrativa aprova; painel no Champions; vendedor marca | RB-043, 148, 149, 152 | 447 |
| DEC-17 | Segredos que só o dono cadastra (2 do Zapp ↔ Singu; tronco e senhas da telefonia) | Cadastrar | RB-030, 150 | 448 |
| DEC-18 | Arquivo e corte do Bitrix: janela dos leads, destino das gravações, até quando pagar o só-leitura, riscos do legado aceitos | Leads dos últimos 90 dias; gravações para o Hello; só-leitura até a última área cortar | RB-219, 221 | 449 |
| DEC-19 | Robôs: 2ª aprovação para robô de dinheiro/NF/cancelamento/mensagem; teto da escolha automática; quem faz a videochamada da troca de chave PIX | 2ª aprovação sim (coordenadora financeira para dinheiro, diretor para o resto); escolha automática até R$ 5.000; videochamada pelo Compras, gravada no Singu e conferida pelo Financeiro | RB-015, RB-084, RB-222 | 450 |

- **DEC-01 a DEC-05** são as que o resumo chama de "espinha" (linha 15). As 19 decisões estão na seção 4 (linhas 428-450).
- Conferência: os cartões citados explicitamente na coluna "Cartões travados" somam **46 distintos**; o resumo (linha 15) diz "19 decisões do dono travam 45 cartões". Divergência de 1 cartão(ões), registrada sem correção (o DEC-19 parece ter entrado depois do resumo; sem ele seriam 44).
- Decisões **sem número DEC** citadas na coluna "Dono" dos cartões: metas da DD-84 (RB-065, linha 135), patrimônio DD-64 (RB-188, linha 294), passos de remoção do Sicoob (RB-209, linha 324).

### Seção 3 — corte do Bitrix por área

- **Regra geral (linha 403):** a área só desliga o Bitrix quando (1) todos os cartões dela estão [CONSTRUÍDO] e testados; (2) rodou 2 semanas em paralelo com pedido real conferido no banco; (3) o dono foi avisado antes, com o jeito de voltar atrás em 3 linhas; (4) os cartões da Onda 8 da área desligaram as pontes dos sistemas novos. Bitrix e n8n não são mexidos antes disso.
- **Migração de dados (linha 405):** nenhuma SPA migra (dados de teste); listas de valores e cadastros de recursos (50 estações, porta-pallets) entram como carga inicial dos cartões que os criam; só há 3 migrações reais: RB-219, RB-220, RB-221.

| Área | Cartões que precisam estar [CONSTRUÍDO] e testados | Migração | Linha |
|---|---|---|---|
| 1. Comercial: lead, negócio, follow-up, SDR | RB-027, 028, 029, 031, 032, 033 (Gifts #4529), 042, 043, 045, 046, 047, 048, 049, 210 + Onda 8: 193, 195, 199 | Leads de ligação de entrada (RB-219). Nada das SPAs 1954, 2010, 2274 | 409 |
| 2. Cadastros e inteligência (1316, 1320, 1324, 1328, 1816, 1820) | RB-014, 050, 051, 052, 153–157, 214 + Onda 8: 197, 198 | Nenhuma. Empresas e contatos do CRM padrão (fora das SPAs): o Singu já recebeu carga histórica (`bitrix-extract-companies`); só uma conferência por CNPJ, sem cópia nova (NÃO VERIFICADO se há diferença) | 410 |
| 3. Orçamento e arte (7, 2284, 2018, 2034, 2272, 1114, 1118, 2042) | RB-034–041, 044, 056–060, 062–067, 079, 080 + Onda 8: 194, 200 | Nenhuma | 411 |
| 4. Compras (antiga + 2.0, seção 2.1) | RB-008, 013, 019, 020, 021, 025, 040, 069–078, 082, 083, 215 | Nenhuma (créditos com fornecedor: conferir com o fornecedor e lançar no herdeiro, não copiar do Bitrix) | 412 |
| 5. Homologação (fornecedor, transportadora, motorista) | RB-020, 091, 092, 095 | Nenhuma | 413 |
| 6. Triagem e estoque (antiga + 2.0, seção 2.1) | RB-097–111, 121, 212 + Onda 8: 202 | Nenhuma (o saldo físico vem de inventário real no Estoki) | 414 |
| 7. Gravação | RB-059, 061, 081, 112–118, 120 + Onda 8: 201 | Nenhuma (estações = carga de desenho do RB-117) | 415 |
| 8. Manuseio e conserto | RB-103, 119, 124 | Nenhuma | 416 |
| 9. Logística e expedição (inclui Lalamove) | RB-084–096, 122, 125–129, 134–139, 213 + Onda 8: 203, 204 | Nenhuma | 417 |
| 10. Financeiro (pagar, receber, controladoria) | RB-009–012, 015–018, 022, 024, 123, 130–133, 141–147, 211 + Onda 8: 205 | Nenhuma | 418 |
| 11. RH e DP | RB-005, 006, 159, 173–187 + Onda 8: 206 | Nenhuma | 419 |
| 12. TI e processos | RB-160, 161–172, 187, 188 | Nenhuma | 420 |
| 13. Limpeza e copa | RB-187 (recorrentes), 189 | Nenhuma | 421 |
| Telefonia (viva) | RB-029, 030, 216, 221 + Onda 8: 196 | Gravações e registro das ligações (RB-221) | 422 |
| Tarefas avulsas e robôs que criam tarefa (vivos) | RB-001–004, 007, 024–026, 049, 065, 078, 120–122, 187, 190, 218 | Tarefas abertas no dia do corte (RB-220) | 423 |
| Canais (Canal Aberto, formulários, lead por e-mail) | RB-031, 032, 048, 150, 217 | Nenhuma | 424 |

- **Ordem sugerida de corte (linha 426):** Financeiro (pagar) → Compras → Comercial → Orçamento e arte → Logística → Triagem e estoque → Gravação → Manuseio → Financeiro (receber e faturar) → Telefonia → RH/DP → TI → Limpeza → Cadastros (por último, porque todos leem). Telefonia e tarefas avulsas são as que o time sente.

### Cartões de prova (o que está [CONSTRUÍDO, SEM TESTE] e precisa de teste antes do corte da área)

- RB-210 (Promo_Champions_V2.1) — fluxo SDR ponta a ponta (`/sdr`, cadência `prospecting`, SPA 2010); pronto quando: Teste e2e do SDR verde (linha 330)
- RB-211 (Promo_Finance_V2) — pagamento parcial, contas bancárias por empresa e receptor do Asaas com assinatura; pronto quando: Testes verdes (linha 331)
- RB-212 (Estoki_V2) — movimentos de estoque e `transferir_estoque` (SPA 1486); pronto quando: Teste da tela de movimentos verde (linha 332)
- RB-213 (Lalamove_V2) — agendamento, troca de motorista e taxa de prioridade da Lalamove; pronto quando: Testes verdes (linha 333)
- RB-214 (Singu_V2) — rodízio, histórico da carteira e "última atualização" (depois da PR Singu #557); pronto quando: Testes verdes — depois da PR Singu #557 (linha 334)
- RB-215 (Promo_Supply_V2) — valor total ↔ unitário da cotação e pedido automático SPOT/XBZ; pronto quando: Testes verdes (linha 335)
- RB-216 (Hello_V3) — nota da ligação por IA e extração de campos (CoPilot do Bitrix) no Hello; pronto quando: Testes verdes (linha 336)
- RB-217 (Zapp_Web_V2) — mensagem de boas-vindas e filas do Zapp (Canal Aberto); pronto quando: Testes verdes (linha 337)

### Cartões do corte: a atividade real que o Bitrix tem hoje (linhas 391-399)

- Orientação do dono (linha 393): os cartões das SPAs foram criados só para testar as automações; contagens por etapa não indicam uso e não priorizam nada; não há migração de dados das SPAs.
- RB-219 (Singu_V2) — traz do Bitrix (só leitura) os leads de ligação de entrada de número desconhecido, na janela que o dono escolher; depende de RB-027, RB-029; dono: DEC-18 (janela) (linha 397)
- RB-220 (promo-tarefas (novo)) — tarefas avulsas abertas no Bitrix no dia do corte recriadas pela `tarefas-api` no sistema do time; depende de RB-003, adoção de tarefas do time; dono: — (linha 398)
- RB-221 (Hello_V3) — gravações (914 desde 01/11) e registro das ligações trazidos para o Hello, ligados ao contato no Singu; depende de RB-029, RB-030; dono: DEC-18 · $ (armazenamento) (linha 399)

### Seção 7 — o que o legado ensinou e fica como está até o corte (linhas 484-504)

Nenhum destes pontos vira cartão no Bitrix, no n8n ou na VPS; cada um é requisito de um cartão do herdeiro (linha 486).

- `PIX - Validacao` valida todas as chaves quando valida uma → vira requisito em RB-015 (fonte N3-219; linha 490)
- Webhooks de pagamento do n8n e 21 chamadas Bitrix → n8n sem credencial → vira requisito em RB-004 (assinatura obrigatória), RB-009 (fonte N1 resumo item 2; anexo §5.5; linha 491)
- Comprovante enviado duas vezes pelo número comercial → vira requisito em RB-013 (fonte N2-125/126; linha 492)
- "Validar chave" perguntando ao fornecedor pelo WhatsApp → vira requisito em RB-015 (fonte N2-131; linha 493)
- NF cancelada apagada do banco → vira requisito em RB-131 (fonte N3 resumo item 8; linha 494)
- `NFe Bling` não emite (nó desligado da emissão) → vira requisito em RB-130 (fonte N2-160; linha 495)
- Planilhas com meses fixos no código (param em janeiro) → vira requisito em RB-009, 023, 141, 151 (fonte N1-22; N2-99, 150; N3-178; N3 anexo 270; linha 496)
- Busca de gravadora apaga campo na SPA errada; Escavador grava na SPA errada; erro da cotação LOG no cartão 0 → vira requisito em RB-072, 022, 084 (fonte N1-76; N2-137; N2-128; linha 497)
- Lalamove em sandbox; espera por motorista por consulta repetida; taxa de prioridade sem teto → vira requisito em RB-090, 094 (fonte N2-96, 118, 98; linha 498)
- Alerta de entregas paradas só às 8h (dizia 8h e 13h) → vira requisito em RB-136 (fonte N1-20; linha 499)
- SPOT acima do limite diário da API → vira requisito em RB-075 (fonte N1-37; N3 anexo 258; linha 500)
- Proposta "válida por 15 dias"; rodízio anual por lista → vira requisito em RB-034, 214 (fonte N3-224; N3 anexo 242; linha 501)
- IA chamada direto (Gemini/OpenAI) fora do Fator X → vira requisito em RB-039 (fonte N2-111; N3 resumo item 8; linha 502)
- Empresa criada no Bitrix só com o nome falado na conversa → vira requisito em RB-031 (fonte N1-2/6/7/9; linha 503)
- Exposição de segurança **sem cartão** (decisão do dono): servidor MCP do Bitrix sem credencial entregando as senhas SIP das 5 linhas; segredos escritos em ~180 fluxos (Bitrix, Bling, transportadoras, Lalamove, CNPJá, Portainer, Banco Inter, chave de administrador de bancos); `teste sicoob` e `webhook - asaas` aprovando qualquer chamada → vira requisito em Nos herdeiros: todo segredo em cofre/variável (RB-030, 051, 085, 090, 135); receptores com assinatura (RB-004, 143) (fonte anexo §11; N1–N3 §5; linha 504)

### Seção 8 — o que não se constrói (registrar, não apagar; linhas 506-516)

- Negócio Distribuído Filiais/PAS (2274), funil 1752 "Despachar Material Filial", BizProc 4740–4746, fluxos n8n 112, 113, 124 — DD-06 / plano-D6: descartado até haver filial operando (os 3 fluxos seguem ativos no n8n; não são mexidos) (linha 510)
- Modelagem de Concorrentes (1824) — Fora do escopo (§8.2 do manual) (linha 511)
- Jurídico (1782) — Sem desenho no Bitrix; volta quando o dono desenhar (linha 512)
- Automações \ — Execuções (2280) (linha 513)
- Modelos "Nome do Card" (~25 BizProc) e etapas "Nome" sem configuração — Coisa do Bitrix, não do processo (linha 514)
- Pedido do saldo antes de "Liberado Coleta" (Compras 2.0, funis 1608/1610) — Vale RN-21/DD-48 (linha 515)
- Motores de catálogo do n8n que já gravam no Gifts (ASIA, XBZ, SPOT, Só Marcas) e fluxos de infraestrutura — Já [CONSTRUÍDO] como "n8n motor gravando no dono" ou ficam no n8n por decisão (08b) (linha 516)

### Seção 2.1 — versão antiga e 2.0 no Bitrix = uma herança só (linhas 348-389)

- Regra (linha 350): onde há SPA antiga e 2.0, as duas têm informação relevante; a 2.0 é a evolução e o herdeiro junta o melhor das duas, dizendo de onde veio cada requisito. A divergência DIV-G07 ("não herdar nada da seção 'Estoque Triagem - Excluir'") fica superada: as telas antigas não são herdadas, mas as regras que só elas têm entram.
- **Compras** (linha 352): antiga = 1186, 1370, 1440, 1444, 1998, 2074, 1806; 2.0 = 2212, 2216, 2226.
  - Três linhas de compra (PE liso, fabricado liso, fabricado personalizado) + gravação — origem: as duas (1186 e 2212/2216/2226) → RB-069 (linha 356)
  - Pedido automático / semiautomático (XBZ, SPOT com API) — origem: antiga (1186) → RB-075, RB-215 (linha 357)
  - Status do pedido por fornecedor (XBZ, SPOT, Asia Import, PE liso) — origem: antiga (1440) + 2.0 (campo STATUS de 2212/2216/2226) → RB-075 (linha 358)
  - Solicitar cancelamento ao fornecedor; motivo; histórico de cancelados (funil 1738) — origem: antiga (1186) + 2.0 (2216) → RB-019 (linha 359)
  - Pagamento validado pelo fornecedor; pedido de pagamento de entrada e do restante — origem: as duas (1186, 1440; 2216, 2226) → RB-008, RB-077 (linha 360)
  - Coleta/entrega autorizada; solicitação de transporte à Logística — origem: antiga (1186) + 2.0 (2226) → RB-083 (linha 361)
  - Risco de atraso como etapa; pedido finalizado parcial × total — origem: antiga (1440) + 2.0 (2226) → RB-077 (linha 362)
  - Insumos (suprimentos de produção) separados da revenda — origem: antiga (1370) → RB-082 (linha 363)
  - O.S. à gravadora/fabricante com filas padrão/urgente/diário; técnica, cores e valor negociado — origem: antiga (1444) + 2.0 (funil Gravação de 2212, Gravação Externa de 2226) → RB-076 (linha 364)
  - Separação automática por tipo de produto; tiragem adicionada; fornecedor principal × secundário × sugerido — origem: antiga (1998) → RB-072, RB-070 (linha 365)
  - Lista de transmissão, textos-modelo, filtros, ranking mais barato / mais rápido — origem: antiga (2074) + 2.0 (2212) → RB-073 (linha 366)
  - Reunião de alinhamento com o comercial; levantamento de fornecedores; cotação desmembrada — origem: 2.0 (2212) → RB-071, RB-040 (linha 367)
  - Homologação: etapas de validação e processos judiciais — origem: antiga (1806, funil 826) + 2.0 (funil 1632 da 2212) → RB-020 (linha 368)
  - Aprovação de peça piloto no acompanhamento — origem: 2.0 (2226) → RB-077, RB-114 (linha 369)
  - Pedido do saldo antes de "Liberado Coleta" (funis 1608/1610) — origem: 2.0 → **não herdado**: vale RN-21/DD-48 (saldo depois da triagem) (linha 370)
- **Estoque e triagem** (linha 372): antiga = seção "Estoque Triagem - Excluir" (1404, 1478, 1482, 1486, 1494, 1686, 2046); 2.0 = 2178, 2186, 2194.
  - Tipos de recebimento, box de entrada, divergência por modelo/cor, vínculo OC e coleta — origem: 2.0 (2178) → RB-098 (linha 376)
  - Classificação da mercadoria (revenda liso, revenda personalizado, estoque liso, suprimento); "desmembrar pedidos" — origem: antiga (1478) → RB-109, RB-098 (linha 377)
  - Entrada no sistema → etiquetas de código de barras → armazenamento — origem: antiga (1478) + 2.0 (2186) → RB-106, RB-109 (linha 378)
  - Fila programada/urgente/diária, repescagem, relatório final, motivos de reprovação, teste funcional — origem: 2.0 (2178 funil 1568) → RB-100 (linha 379)
  - Peças recuperadas voltam ao estoque; reprovado vai direto para trocar/devolver — origem: antiga (1482) → RB-103, RB-104 (linha 380)
  - Liberação para a gravação total/parcial (funil 652) — origem: antiga (1482) → RB-101 (linha 381)
  - Conserto por tipo — origem: antiga (funil 642, campo CONSERTO/INTERNO) + 2.0 (funil 1570) → RB-103 (linha 382)
  - Troca XBZ termina em **crédito liberado**; geral termina em **nota de devolução**; e-mail ao fornecedor; preparar e enviar material; XBZ separado do geral — origem: antiga (1494, 1404) + 2.0 (1566/1572) → RB-104 (linha 383)
  - Requisição de material por tipo de mercadoria e por estúdio (ST01–ST05) — origem: antiga (1686) + 2.0 (2186 funis 1562/1662) → RB-111 (linha 384)
  - Ficha técnica de triagem por produto — origem: antiga (2046) → RB-105 (linha 385)
  - Porta-pallet, seções, andares; reserva; perfil do volume — origem: 2.0 (2186) → RB-109 (linha 386)
  - 1ª, 2ª e 3ª contagem; ajustado — origem: 2.0 (2194) → RB-110 (linha 387)
- Nenhum outro par antiga × 2.0 aparece na lista de seções do portal; se o dono conhecer outro, entra na tabela com o mesmo critério (linha 389).

### Seção 6 — encaixe do anexo de automação por etapa (linhas 473-482)

- **Motor único** (linha 477): RB-218 (motor) e RB-222 (tela, ensaio, 2ª aprovação) na Onda 0, no `promo-tarefas`; a `regras_tarefa` vira robô com gatilho "evento recebido" + ação "criar tarefa"; os motores dos 8 sistemas só emitem eventos; o do Loggi roda no navegador e não serve de base.
- **Travas na função, não na regra** (linha 478): dinheiro (série T de 1 a 9 e a série de 14 travas de dinheiro do anexo de automação) em RB-008, 009, 010, 015, 016; NF (série F de 1 a 10) em RB-130, 132, 133; cancelamento (série C de 1 a 5) em RB-019, 055; cadastro e mensagem (série K de 1 a 3) em RB-051, 048; operação (série O de 1 a 6) em RB-098, 115, 117, 125.
- **"Moveu o cartão, já faz o PIX"** (linha 479): RB-024 (quadro Contas a Pagar) + RB-016 (`pagar_pix` com as travas).
- **Catálogo de 122 robôs em 21 quadros de 12 sistemas** (linha 480): entra pelos cartões de adoção: Champions RB-049, Gifts RB-223, Design RB-065, Supply RB-025 e RB-078, Fast RB-120, Estoki RB-121, Loggi RB-122, Finance RB-024, Singu RB-224, DP RB-187, Zapp RB-026.
- **Divergência com a orientação do dono** (linha 481): a sugestão do anexo de automação de corrigir o fluxo n8n "PIX - Validacao" não vira cartão (não consertar o legado); o defeito é requisito do RB-015 e a exposição fica para o dono (DEC-18).
- **Efeito esperado** (linha 482, estimativa do anexo de automação, não medição): num pedido-padrão de 2 itens, toques manuais caem de ~158 para ~37 (−77%).

## Resumo para o dono (seção 0)

> Cópia fiel das linhas 9-18 do anexo (título original na linha 7: "0. Resumo para o dono (10 linhas)").

1. **224 cartões**, cada um do tamanho de uma PR e de um só repositório, cobrindo tudo o que o Bitrix faz ou planejou e o herdeiro ainda não tem: as linhas [PARCIAL], [A CONSTRUIR] e [DEFEITO] dos três mapas de herança, as 31 regras gatilho → tarefa, os eventos da Parte 7 que faltam e os fluxos ativos do n8n (N1–N3).
2. **Ordem:** Onda 0, fundação (o componente único de tarefas, o kit de eventos, os feriados); **Onda 1, dinheiro seguro** (Supply pede, Finance paga; PIX validado; NF por empresa; crédito); Onda 2, a venda sem Bitrix; Onda 3, pedido → O.S. → compra; Onda 4, material chega a SP e é produzido; Onda 5, faturar, entregar, cobrar e pós-venda; Onda 6, cadastros e inteligência; Onda 7, pessoas e TI; Onda 8, desligar as pontes nos sistemas novos e cortar.
3. **Nada é construído duas vezes:** o quadro de tarefas é o do Zapp (WorkItem, 72 testes), copiado por versão para todos; o kit de eventos sai da fila que já funciona no Champions; a checagem de homologação de fornecedor, transportadora e motorista é a mesma lista de tarefa com checklist.
4. **Estimativa:** ≈ 120 unidades (1 unidade = montar o repositório-fonte de tarefas). Ondas 0–1 ≈ 18; Onda 2 ≈ 16; Onda 3 ≈ 17,5; Onda 4 ≈ 25; Onda 5 ≈ 16; Ondas 6–8 ≈ 28 (seção 5). As Ondas 3 e 4 andam com 5 a 6 sistemas em paralelo.
5. **O gargalo não é código, é aprovação de migration:** 168 dos 224 cartões mexem no banco de produção (DDL) e, pela regra 6/7, a PR fica aberta para o dono. Proposta: **um lote de migrations por sistema por onda** (cerca de 48 aprovações no plano inteiro, não 168).
6. **PRs de outros agentes que já fazem parte deste plano** (não duplicar): Gifts #4529 (orçamento chega ao Champions com itens), Champions #1079 (venda aprovada vai ao Finance), Zapp #3663 (desliga o Bitrix no Zapp), Singu #557 (rodízio DD-41). Bloqueiam faixas: DP #1038 (42 migrations aguardando o dono) e Finance #768 (7 migrations de produção).
7. **19 decisões do dono travam 45 cartões** (seção 4). As que travam a espinha: repositório novo de tarefas (DEC-01), feriados no DP (DEC-02), emitentes × empresas do Bling (DEC-03), modo fiscal (DEC-04) e destino da O.S. fechada (DEC-05).
8. **Corte por área** (seção 3): cada área só desliga o Bitrix quando os cartões dela estão [CONSTRUÍDO] e testados com pedido real e depois de 2 semanas em paralelo. **Nenhum dado das SPAs migra** (os cartões delas foram criados só para testar as automações, orientação do dono de 06/12); as contagens de cartões também não foram usadas para priorizar. Migra só a atividade real: leads de ligação de entrada, tarefas avulsas abertas e as gravações da telefonia (RB-219 a RB-221). Onde há SPA antiga e 2.0 (Compras; Estoque e triagem), o herdeiro junta o melhor das duas e diz de onde veio cada requisito (seção 2.1).
9. **A primeira entrega que muda o dia a dia:** Compras pede o pagamento e o Financeiro recebe a tarefa "Pagar fornecedor", com alçada até R$ 5.000 / acima, chave PIX validada e comprovante de volta ao Compras (cartões RB-008 a RB-016).
10. **Automação por etapa incorporada:** o `anexo-AUTOMACAO-POR-ETAPA.md` chegou durante o fechamento; o motor de robôs é o RB-218/RB-222 (um motor só, no `promo-tarefas`), as travas ficam na função que executa e "moveu o cartão, já faz o PIX" é o RB-024 + RB-016 (seção 6). A sugestão daquele anexo de corrigir o fluxo n8n "PIX - Validacao" **não** virou cartão, pela orientação do dono.

