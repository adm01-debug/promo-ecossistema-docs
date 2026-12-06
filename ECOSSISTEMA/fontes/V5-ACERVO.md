# V5-ACERVO — o planejamento feito com as IAs (Acervo-IA) comparado ao manual

**Manual verificado:** `~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md`, Partes 3, 4, 5 e 10 e o glossário.
**Data:** 06/12/2026.
**Critério (correção do dono, 06/12):** nenhum sistema está em produção. Tabela vazia, dado de teste ou falta de uso não contam como falha. Cada achado diz o que o processo ou o sistema deve fazer e o que falta construir.
**Forma de trabalho:** só leitura. Fiz uma única consulta de leitura ao Bitrix (`crm.type.list`). Não alterei banco, n8n nem o manual.

## 1. Resumo

Encontrei **46 achados**:

| Tipo | Quantidade |
|---|---|
| CONTRADIÇÃO | 12 |
| LACUNA | 27 |
| IMPRECISO | 6 |
| MELHORIA | 1 |

| Severidade | Quantidade |
|---|---|
| ALTA | 19 |
| MÉDIA | 20 |
| BAIXA | 7 |

A maior falha é uma só. Em 25 e 26/11/2026 o dono respondeu, num projeto do Claude, **60 decisões (D1–D60) e 36 regras de negócio (RN-01..RN-36)**. Estão em `Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md` §4 e §7. O manual quase não usou esse material.

Os 5 achados mais graves:

1. **V5-01.** A Parte 10 deixa como "pendentes" 8 assuntos que o dono já decidiu: D-10, D-12, D-16, D-17, D-18, D-20, D-21 e D-22.
2. **V5-02.** Comissão. O manual recomenda "liberar quando o título é pago". O dono decidiu outra coisa: a comissão é provisionada na formalização, consolida 15 dias depois do pedido e só tem estorno total quando o cliente cancela.
3. **V5-05 e V5-06.** Crédito e prazo de pagamento do cliente. O manual fala em "até 60 parcelas" e "21/28 dias". O dono decidiu boleto em 14 dias, no máximo 3 parcelas e só acima de R$ 5.000, e 50% de sinal para cliente novo, com a produção esperando o sinal.
4. **V5-03 e V5-04.** O manual torna a peça piloto obrigatória e paga o saldo ao fornecedor "antes da coleta". O dono decidiu que a peça piloto só existe quando o cliente pede e que o saldo só é pago depois que a triagem aprova o material.
5. **V5-08 e V5-07.** Os 4 painéis legados da VPS (Painel Financeiro, Painel Compras, Painel Cotações e Fechamento Artes) guardam regras de negócio que o dono mandou absorver nos sistemas novos (D30). A formalização por e-mail (P17) tem regras definidas (RN-24 e o modelo de out/2026). O manual não lista essas regras como requisito do que falta construir.

**Um ponto para o dono decidir.** Em out/2026 houve fraude de vendas forjadas. Na conversa do caso, a lição registrada foi "comissão só depois do título pago". Em 26/11 o dono decidiu a regra D10, que é diferente. Como a D10 é mais recente e é decisão expressa dele, ela vale. Mesmo assim, ele precisa saber que as duas existem (ver V5-02).

## 2. Achados

Legenda das fontes:
- **README** = `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md`. As decisões do dono estão nas linhas 92–114 e 224–337.
- **P16** = o arquivo `claude-planos-16-Sistemas_na_VPS.md` da mesma pasta.
- **Q** = o arquivo `claude-planos-20-Perguntas_abertas.md` da mesma pasta.
- **ACV** = `~/Acervo-IA/`.

| ID | Tipo | Sev | Onde no manual | O que o manual diz | O que é verdade | Evidência | Correção pronta |
|---|---|---|---|---|---|---|---|
| V5-01 | CONTRADIÇÃO | ALTA | Parte 10.2: D-10, D-12, D-16, D-17, D-18, D-20, D-21, D-22 | Trata as 8 como pendentes, com recomendação da engenharia | O dono decidiu todas em 25–26/11/2026. **D1:** Finance paga, Supply só pede. **D2:** Loggi decide e cota, Lalamove executa. **D25/D26/RN-31:** People Hub e My Place entram no DP V3. **D18:** 3 empresas, tabela `empresas` no Finance. **D8:** Hello = telefone, Zapp = WhatsApp e e-mail. **RN-24:** formalização por e-mail. **D10/RN-02:** comissão. **RN-08:** reconsulta do crédito a cada 90 dias | README §7 (linhas 228–254) e §7.3 (linhas 296–334) | Passar para a 10.1 ("Já decididas"), com a data 25–26/11/2026 e o código original. Exemplo: "D-10 → decidida (D1, 25/11): o Financeiro paga e o Supply só pede; a conferência do Supply vira checagem antes do pedido de pagamento". A D-12 fica só com o limite de valor (D-13 continua pendente). |
| V5-02 | CONTRADIÇÃO | ALTA | D-21, P44, 5.8 | "Comissão apurada na venda ganha; liberada quando o título é pago (regra a confirmar)" | **D10/RN-02:** a comissão nasce provisionada na formalização e consolida 15 dias depois do pedido. Cancelou antes: a provisão some. Cancelou depois: estorno total no mês corrente. Esse é o único estorno: não há estorno por inadimplência nem por redução de quantidade. **RN-01:** a base é o % sobre a venda sem frete. **RN-25:** meta e ranking contam na data da formalização. **D41:** os percentuais estão pendentes. Para vendedor CLT, a comissão entra na folha com DSR | README linhas 237, 298–299, 333; ACV `conversas/claude/Ti01/2026-10/2026-10-25_planilha-de-comissao-recalculada_ed6d039b.md`. A lição da fraude ("comissão só após pagamento") está em `conversas/claude/Joaquim995/2026-10/2026-10-26_vendedora-com-vendas-forjadas_8c9694d7.md` e é anterior à D10 | P44: "A comissão nasce provisionada quando o pedido é formalizado e fica firme 15 dias depois do pedido. Se o cliente cancelar antes disso, a comissão é cancelada. Se cancelar depois, a comissão é estornada inteira no mês. Atraso de pagamento do cliente não mexe na comissão. A base é o valor vendido sem o frete. A comissão firme vai para a folha no DP V3." Na 10.2, deixar só a pergunta "D41: qual o % do closer e do SDR?". |
| V5-03 | CONTRADIÇÃO | ALTA | P24, P32, P32b, P33, glossário "Peça piloto" | A peça piloto aparece como etapa de toda produção | **RN-12:** peça piloto só quando o cliente pede, marcada no pedido. Quando pedida, o lote espera a aprovação. Na prática (jan/2026), a aprovação é feita num grupo e a foto é obrigatória: sem foto, o cartão volta | README linha 321; ACV `conversas/gemini-web/Ti02/2026-01/2026-01-17_mensagens-para-aprovacao-de-peca-piloto_475aa55e.md` | "Peça piloto só existe quando o cliente pede (campo 'cliente quer peça piloto' no pedido). Quando pedida, a produção do lote só começa depois da aprovação, sempre com foto. Sem pedido do cliente, a produção segue direto." |
| V5-04 | CONTRADIÇÃO | ALTA | P23, P24, 4.6, 5.8 passo 15 | "Sinal de 50% no fabricado… saldo de 50% antes da coleta" | **RN-21:** sinal de no máximo 50%. O saldo só é pago depois que a triagem do Estoki aprova o material. Importadoras seguem a condição delas. **RN-34:** pagamento retido enquanto houver ocorrência com o fornecedor. **Regra de 2024:** importado é pago integralmente antes, pela Gestão; fabricado nacional é pago em 2 vezes, com aprovação do Gestor Administrativo; o fabricante de bonés recebe por planilha mensal | README linhas 330 e 314; ACV `projetos-notebooklm/Adm01/manual-de-operacoes-e-compras-promo-brindes_c0e9a783/fontes/processos-compras-pdf_74414756.md` §1.7–1.8 | P24: "O saldo do fornecedor só é pago depois que a triagem aprova o material (P29). Se houver ocorrência aberta com o fornecedor, o pagamento fica retido até ela fechar. Importadoras: pagamento conforme a condição delas (em geral à vista, antes)." |
| V5-05 | CONTRADIÇÃO | ALTA | P16 ("até 60 parcelas"), P19, P39, 3.10 ("Entrega + 21/28 dias") | O vencimento é 21/28 dias após a entrega, com até 60 parcelas | **RN-10:** boleto em 14 dias à vista. Até 3x, só acima de R$ 5.000. Outro prazo só com aprovação registrada da coordenadora do Financeiro ou do coordenador comercial. **D17:** o prazo conta da entrega total; faturamento parcial só com marcação no pedido. Em 2024 a regra era 30 dias (45 para clientes grandes). O "21/28" é um campo antigo do Bitrix | README §4.2 (linhas 104–114), linhas 251 e 319; ACV `projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-financeiro-pdf_8f892d19.md` §2.3 | P19 e 3.10: "Boleto em 14 dias, contados da entrega completa (ou da saída, se o modo fiscal for 'venda na saída'). Parcelar em até 3 vezes só em pedido acima de R$ 5.000. Qualquer outro prazo precisa de aprovação registrada da coordenadora do Financeiro ou do coordenador comercial." |
| V5-06 | LACUNA | ALTA | P16, 3.9 "Cliente recorrente" e "Crédito reprovado" | "Serasa, validade de 90 dias e sinal de 50% só no plano" | Regra decidida (**RN-07..RN-09**, tabela §4.2). **Cliente novo ou reativado:** o Finance define o limite, e o cliente paga 50% de sinal + 50% na entrega; a produção só começa com o sinal. **Ativo, sem atraso, dentro do limite, com consulta de até 90 dias:** liberação automática. **Acima do limite ou consulta vencida:** o Finance reconsulta (Serasa + score interno). **Boleto vencido há 15 dias ou restrição:** só pagamento antecipado. O piso inicial de limite é R$ 5.000. Na prática, desde out/2026 o Financeiro aprova todo pedido no Painel Financeiro. Em 2024 o sinal era 30% | README linhas 106–113, 316–318; ACV `conversas/gemini-web/Ti02/2026-10/2026-10-14_ajuste-de-modelo-de-aprovacao_801f45fe.md` | Colar no P16 a tabela de 4 linhas acima, com o título "Regra de crédito (decidida pelo dono em 26/11/2026)". Em 3.9: "Cliente com boleto vencido há 15 dias ou mais só compra pagando antes, até regularizar." |
| V5-07 | CONTRADIÇÃO | ALTA | P13, P15, P17, D-20, 5.6 | P17 aparece como "[PLANEJADO]; removido na versão 2026", e a D-20 pergunta se a formalização "volta" | **Já é feita desde set–out/2026:** 1. o vendedor manda um e-mail-modelo (prazo, arte, quantidade, CNPJ, endereço, forma de pagamento e o aviso de que mudar depois tem custo); 2. o cliente responde "APROVADO"; 3. o vendedor encaminha a conversa a financeiro@; 4. um fluxo do n8n grava em `financeiro.aprovacao_pedidos`; 5. o Financeiro aprova ou nega no Painel Financeiro. Regra do dono (**RN-24**): vale o e-mail do domínio corporativo do cliente; o WhatsApp não formaliza; e-mail pessoal só com liberação do gestor comercial. Cooperativas e bancos não emitem pedido de compra. Desde fev/2026 a proposta traz a cláusula "Termos e Condições de Aceite", que ainda diz que o WhatsApp vale, o que contraria a RN-24. Lição da fraude de out/2026: o aceite só vale se vier do contato cadastrado | README linha 333; ACV `conversas/gemini-web/Ti02/2026-10/2026-10-14_ajuste-de-modelo-de-aprovacao_801f45fe.md`; `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-09/2026-09-03_sessao-vamos-criar-um-fluxo-no-n8n-para-inserir-pedido-de-ap_vKJPLmW2.md`; `conversas/claude/Ti01/2026-02/2026-02-18_clausula-de-aprovacao-de-orcamento-por-e-mail_be1864fa.md`; `conversas/claude/Ti01/2026-07/2026-07-28_resolucao-de-pedido-nao-autorizado-e-procedimentos-de-compra_bf8664b6.md` | P17: "O Champions precisa reproduzir o modelo já definido (out/2026): e-mail com prazo, arte, quantidade, CNPJ, endereço e pagamento; resposta 'APROVADO' do cliente; aprovação do Financeiro registrada no pedido; se negado, nova autorização do cliente." Regra: "Só vale o 'de acordo' vindo do e-mail corporativo de um contato cadastrado no Singu. Mensagem de WhatsApp não formaliza; ela só dispara o reenvio do e-mail." D-20 → decidida (RN-24). Ajustar a cláusula da proposta à RN-24. |
| V5-08 | LACUNA | ALTA | P20–P41; 4.5, 4.6, 4.7, 4.13, 4.14 | Os painéis legados da VPS não aparecem como fonte de regras dos sistemas novos | A leitura ao vivo de 26/11 mostrou 4 painéis em produção no Supabase da VPS, com dado real: **Painel Financeiro** (vendas, parcelas, notas, pagamentos diários, vales, empréstimos); **Painel Compras** (stack 169, 3.367 ordens de compra); **Painel Cotações** (685 cotações e 1.800 eventos; ao aprovar o frete, cria a NF de simples remessa pendente); **Fechamento Artes** (373 fechamentos de O.S.). Há também o Painel Logístico (rastreio Rodonaves/Braspress/Total, kanban, contestação de CT-e). O dono decidiu absorver as regras desses painéis nos sistemas novos (D30), migrar só os títulos em aberto (D31) e manter o banco como arquivo de leitura (D23). Regras que os sistemas novos precisam ter: aprovação de pedido pelo Financeiro; solicitação de alteração de valor; liquidação e prorrogação de parcela; unificação de pedidos irmãos; NF ligada a vários pedidos; NF de simples remessa pedida ao aprovar o frete; critérios de entrega em risco e atrasada; fechamento de O.S. por ordem de compra, com motivo de pendência | P16 §11.1–11.2 (linhas 176–213); README D23, D30, D31; ACV `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-11/2026-11-06_sessao-quando-aprova-o-frete-nao-esta-criando-a-nota-de-simp_9phQFmEr.md`; `conversas/claude/Ti02/2026-11/2026-11-20_kanban-de-pedidos-com-status_07f55add.md`; `projetos-claude/Ti01/Painel Compras/PROJETO.md` | Nova linha em 2.3 e em cada departamento: "Os painéis legados da VPS (Painel Compras, Painel Financeiro, Painel Cotações/Logístico e Fechamento Artes) contêm regras que Supply, Finance, Loggi e Design precisam reproduzir antes de substituí-los (D30). Lista das regras no plano 16 §11.2. Na troca, só os títulos em aberto migram (D31)." |
| V5-09 | LACUNA | ALTA | Parte 3, abertura e 3.9 | Não explica o modelo de compra | Mais de 15 mil SKUs e quase nenhum estoque próprio. **A compra só acontece depois da venda fechada.** 100% do que se vende é personalizado. Os clientes são eventos com prazo curto. **D19:** não existe entrega direta do fornecedor ao cliente nem material fornecido pelo cliente; tudo passa pelo estoque da Promo e é compra | ACV `conversas/claude/Ti01/2025-12/2025-12-02_automacoes-e-processos-para-bitrix24-na-promo-brindes_4ac7e703.md` linhas 15–17 e 1625–1660; README linha 253 | Abertura da Parte 3: "A Promo não vende de estoque: compra sob demanda depois que o cliente aprova, e personaliza 100% do que vende. Todo material passa pela Promo em SP; não há entrega direta do fornecedor nem material fornecido pelo cliente (D19)." |
| V5-10 | LACUNA | ALTA | P29, P43, 3.9, 4.8, 4.6 | A triagem compara com a O.S. e faz repescagem, mas não diz o que acontece quando reprova | Regras do dono (02/12/2025): **a importadora não troca depois de personalizado**, por isso a triagem é feita antes da gravação. Devolução só sem personalização e **na embalagem original** (proibido jogar o saco fora antes da triagem OK). Se a importadora não tem mais peças, **volta o lote inteiro**. **Quem decide trocar ou consertar é o Coordenador de Compras**, junto com Estoque e Gravação/Manuseio. Divergência: foto + e-mail ao fornecedor com contagem por peça. Meta: divergência ≤2% ao mês. **RN-34:** toda reprovação abre ocorrência numerada com o fornecedor (OCF) e quarentena, e o pagamento fica retido. **D53:** fornecedor responde em 24 h úteis; sem resposta, coordenador; em 48 h, diretor. **D60:** cobrar do fornecedor o conserto feito internamente. Na XBZ o ressarcimento vira **crédito para compras futuras**, não dinheiro | ACV conversa de 2025-12-02, linhas 1800–2120; README linhas 314, 285 e 288; ACV `projetos-notebooklm/Adm01/manual-de-operacoes-e-compras-promo-brindes_c0e9a783/fontes/processos-compras-pdf_74414756.md` §3–4 | P29: "Reprovou na triagem → ocorrência com o fornecedor (fotos, motivo, contagem). O material fica separado e não grava. Guardar a embalagem original até a triagem aprovar. O Coordenador de Compras decide entre troca, devolução do lote inteiro ou conserto interno (cobrado do fornecedor quando o defeito é de fabricação). Fornecedor sem resposta em 24 h úteis → coordenador; em 48 h → diretor. Crédito da XBZ fica como saldo para abater em compras futuras." |
| V5-11 | LACUNA | ALTA | 4.3, P07, P35 | Não tem política de frete | **Política de 05/11/2026 (Diretoria Financeira), para entrega única:** até R$ 2.999,99, FOB (o cliente paga); de R$ 3.000 a 4.999,99, a Promo paga até R$ 150; de R$ 5.000 a 9.999,99, a Promo paga até R$ 250; a partir de R$ 10.000, frete grátis. Substitui o "frete grátis acima de R$ 299" do n8n (Q24) e o "frete cortesia" de 2024 | ACV `conversas/gemini-web/Ti02/2026-11/2026-11-05_novo-comunicado-de-politica-de-frete_1e634481.md` | P07: "Frete conforme a política de 05/11/2026: abaixo de R$ 3.000 o cliente paga o frete; de R$ 3.000 a R$ 4.999,99 a Promo paga até R$ 150; de R$ 5.000 a R$ 9.999,99 até R$ 250; a partir de R$ 10.000 o frete é grátis. Vale para entrega única. O Gifts calcula e o Loggi respeita o teto." Confirmar com o dono que vira decisão (10.1). |
| V5-12 | LACUNA | ALTA | P22, P23, 4.6, 4.14 | Não fala de mudança de custo depois do orçamento | O Comprador não lança custo maior que o cotado pelo vendedor. Se o fornecedor subiu o preço, abre uma "solicitação de alteração de valor" (valor antigo, valor novo, motivo). O Financeiro aprova ou rejeita numa aba própria e fica registrado quem aprovou. Planejado: **bloquear o pagamento enquanto a solicitação estiver pendente** e registrar toda NF apagada | ACV `conversas/claude/Ti01/2026-07/2026-07-01_validacao-de-preco-unitario-com-aprovacao-financeira_23a598e8.md`; `conversas/gemini-web/Ti02/2026-11/2026-11-27_mensagem-para-nova-funcao_b7485061.md`; `projetos-claude/Ti01/Painel Financeiro e Compras/PROJETO.md` | P22: "Se o fornecedor cobrar mais que o custo previsto no orçamento, o Comprador abre uma solicitação de alteração de valor (antes, depois, motivo). O Financeiro aprova ou recusa. Enquanto estiver pendente, o pagamento não sai." |
| V5-13 | LACUNA | ALTA | P07, P16, 4.3 | Não tem margem mínima | Desde 23/11/2026 o preço de venda precisa ser **pelo menos 2 vezes o custo do fornecedor**. Abaixo disso aparece o aviso "o Financeiro pode recusar; a margem foi aprovada pelo diretor comercial?". Item de kit com valor zero não dispara o aviso | ACV `conversas/claude/Ti02/2026-11/2026-11-23_remover-botoes-e-margem-de-produto_509aa7f4.md` | P07: "Preço de venda menor que 2× o custo do fornecedor precisa de aprovação do diretor comercial; sem ela, o Financeiro pode recusar o pedido em P16." A regra veio da equipe: confirmar com o dono. |
| V5-14 | CONTRADIÇÃO | ALTA | P15, P36, 4.13, glossário "NF de remessa" | "Faturamento escolhe… modo fiscal (faturamento ou simples remessa)" | **D16:** cada cliente tem um modo fiscal padrão no Singu, copiado para o pedido; depois só o Financeiro muda; a NF de venda sai até 3 dias após a entrega. **RN-18** (mais recente): "o vendedor é obrigado a escolher no pedido; não há padrão". Em uso desde 2026 com o Sicoob, a **venda à ordem**: a Brasil Marcas emite a simples remessa (CFOP 5.923/6.949) para o destinatário e a outra empresa do grupo emite a NF de venda (5.120/6.102). Isso contradiz a D19 ("não existe modo triangular") | README linhas 100, 250 e 327; ACV `conversas/gemini-web/Ti02/2026-06/2026-06-02_esclarecimento-de-notas-fiscais-venda-a-ordem_685ba591.md`; `conversas/claude/Ti01/2026-07/2026-07-20_esclarecimento-sobre-operacao-de-venda-a-ordem_5f1230c8.md` | P15: "O vendedor escolhe o modo fiscal no pedido (obrigatório): simples remessa com a carga e NF de venda após a entrega, ou NF de venda na saída. Depois da formalização, só o Financeiro altera." Nova linha em 3.9: "Venda à ordem (Sicoob): duas notas de duas empresas do grupo para o mesmo pedido." Nova pendência na 10.2: "A venda à ordem continua? Se sim, o Finance precisa de um 3º modo fiscal." |
| V5-15 | LACUNA | ALTA | P40 | Régua de cobrança automática pelo Zapp | Regra de 2024: antes de cobrar o cliente, o Financeiro avisa o vendedor dono da carteira e o vendedor autoriza o contato. A Coordenadora financeira recebe os alertas de erro de pagamento e de vencidos. Proposto e ainda não ligado: negativação automática com mais de 30 dias (Asaas) | ACV `projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-financeiro-pdf_8f892d19.md` §2.7; `projetos-claude/Adm01/ASAAS - N8N - BITRIX24/docs/ASAAS_DOC_FINAL.md` §4.3 e §7 | P40: "Antes da primeira mensagem de cobrança, o vendedor da carteira é avisado no Champions e pode pedir para falar antes com o cliente. Negativar só com decisão do dono." |
| V5-16 | LACUNA | ALTA | P34, P37, 3.9 | Pressupõe pedido sempre completo | **Pedido incompleto:** a Gestão Administrativa decide entre mandar parcial (com nota parcial) ou esperar; enquanto espera, o material fica na prateleira de pendências. **D17:** faturamento parcial só com marcação no pedido. Se o cliente exige um valor máximo por nota, o pedido é dividido em várias notas, sem partir itens. O cliente valida o espelho da nota antes da emissão. Uma cotação de frete e uma nota podem juntar vários pedidos do mesmo cliente, com o frete rateado pelo valor de cada item | ACV `projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-financeiro-pdf_8f892d19.md` §1.2; README linha 251; ACV `conversas/claude/Ti01/2026-07/2026-07-17_divisao-de-nota-fiscal-para-acelerar-pagamento_a8514642.md`; `conversas/gemini-web/Ti02/2026-04/2026-04-30_alinhamento-de-faturamento-e-emissao-de-nota_df3f6081.md`; `conversas/claude/Ti02/2026-11/2026-11-19_views-dos-projetos_c88bc161.md` | Nova linha em 3.9: "Pedido incompleto na hora de despachar: a Gestão Administrativa decide entre mandar parcial (exige a marcação 'faturar parcial') ou esperar completar. Nota com valor máximo exigido pelo cliente: o Faturamento divide em várias notas, com itens inteiros." |
| V5-17 | LACUNA | ALTA | Parte 10.2 (falta um bloco) | A lista de pendências vai só até D-24 | Pendências do dono que vêm de 26/11: **D35** (retenção de mensagens); **D41** (% de comissão); **D42–D60** (propostas com recomendação, por exemplo D51 tempo máximo por setor, D53 prazo do fornecedor, D55 perda interna até R$ 500 com o coordenador de logística); **Q1–Q82**. Entre as perguntas: Q9 pedido do site sem vendedor; Q11 teto de desconto do gestor 25%; Q13 critério do ICP; Q30 faturamento parcial; Q31 alçadas R$ 3.000 / 20.000; Q40 3 cotações acima de R$ 2.000; Q49 amostra de triagem 10% com mínimo de 20 peças, reprovando acima de 3%; Q55 diferença de frete absorvida até 10%; Q74 tela do diretor; Q78 empresa emissora | README §7.1 (linhas 256–292) e §7.2; Q | Criar a 10.3 "Pendências herdadas do planejamento de 26/11", listando D35, D41, D42–D60 e as Q de maior peso acima, cada uma com a recomendação já escrita no plano. |
| V5-18 | CONTRADIÇÃO | MÉDIA | P11, P12 | "Link assinado de aprovação (válido 30 dias)" | **RN-05:** o orçamento vale 7 dias; vencido, o vendedor reemite com o preço recalculado. **RN-04:** desconto de até 15% o vendedor dá sozinho; acima disso, o gestor comercial aprova (o teto do gestor, 25%, é a Q11, pendente). **D3:** follow-up do orçamento no Champions em 4 h, 24 h e 48 h | README linhas 233, 304–305 | P11: "A proposta vale 7 dias; vencida, o vendedor reemite com o preço atualizado." P07: "Desconto de até 15% pelo vendedor; acima disso, aprovação do gestor comercial." P12: "Follow-up em 4 h, 24 h e 48 h." |
| V5-19 | IMPRECISO | MÉDIA | P02, 4.2, 4.3, glossário "Carteira/rodízio" | "O vendedor tem 15 dias para agir; o rodízio semanal devolve ao anel empresas sem compra há 180 dias" | São duas regras que o manual mistura. **RN-03 (rodízio):** ativo = comprou nos últimos 6 meses; ICP e inativos são distribuídos por igual e automaticamente, e cada vendedor tem 6 meses para ativar; o closer mantém o cliente vendendo pelo menos 1 vez a cada 6 meses; o SDR recebe só na primeira compra. **Lead que chega:** fila única, o gestor distribui (RN-06); parado 15 dias volta ao gestor, com alerta no 10º dia (RN-20). Também: carteira de quem saiu redistribuída em 48 h (RN-19); em disputa, vence o 1º contato registrado, o gestor decide exceções em 24 h e a comissão não se divide (D39); desde ago/2026 o vendedor não vê a carteira dos outros; em nov/2026 as empresas não ativadas foram para um usuário "pool" | README linhas 300, 306, 328–329, 270; ACV `projetos-claude/Adm01/SINGU/docs/ARQUITETURA_RODIZIO_SINGU_V2.md`; `conversas/gemini-web/Ti02/2026-08/2026-08-27_conflito-de-carteira-na-prospeccao_7c5da2ca.md`; `conversas/claude/Ti01/2026-11/2026-11-18_carteira-de-clientes-bitrix24_1172d984.md` | P02: "Duas regras. (1) Lead novo que chega: o gestor comercial distribui; se ficar 15 dias parado, volta para ele (alerta no 10º dia). (2) Carteira e rodízio: o cliente é do closer enquanto ele vender pelo menos 1 vez a cada 6 meses; ICPs e inativos são distribuídos por igual e automaticamente pelo Singu, e cada vendedor tem 6 meses para ativar. Ninguém vê a carteira do outro; em disputa, vence o primeiro contato registrado." |
| V5-20 | CONTRADIÇÃO | MÉDIA | 3.9 "Gravação perdeu peças acima da tiragem" | "Supply compra a diferença" | **RN-13:** perda de até 2% é aceita; acima disso, **o gravador (interno ou terceiro) repõe ou abate**. A tiragem de 2% com mínimo de +1 peça, ou % por técnica, é a Q23 (pendente) | README linha 322 | "Perda acima de 2%: o gravador responsável repõe as peças ou abate do valor. A compra extra pelo Supply só acontece com esse custo cobrado de quem errou." |
| V5-21 | LACUNA | MÉDIA | 3.9, P43 | Não cobre cancelamento, reentrega nem defeito depois da entrega | **RN-11:** o cliente não pode cancelar depois que o material foi comprado; antes disso, cancela sem custo e o sinal é devolvido. **RN-14:** na reentrega, paga quem errou (cliente: endereço ou recusa; Promo: cadastro; transportadora: falha). **RN-26:** defeito após a entrega é decidido caso a caso pelo gestor comercial, sempre com fotos, e vira alteração do pedido ou nota de crédito | README linhas 320, 323, 335 | 3 linhas novas em 3.9 com essas regras, escritas como acima. |
| V5-22 | LACUNA | MÉDIA | P05, P08, P16, P21, 4.x | Prazos só de referência (NÃO VERIFICADO) | **RN-16:** prazos máximos em horas úteis: lead 1 h; cotação de Compras 8 h; layout do Design 8 h; aprovação do Finance 2 h. Estourou, o gestor da área recebe alerta. **RN-17:** mensagem transacional das 7h às 21h, todos os dias; marketing de segunda a sexta, das 8h às 18h (D11) | README linhas 325–326, 238 | Acrescentar em 3.10: "Prazos máximos decididos pelo dono: lead 1 h, cotação 8 h, layout 8 h, aprovação financeira 2 h (horas úteis)." |
| V5-23 | LACUNA | MÉDIA | P21, 4.6 | "Cotação com fornecedores do produto" | **Desenho de Compras (nov/2025):** dois cartões, a cotação automática do fornecedor principal por API e a cotação manual. **O coordenador escolhe à mão 3 a 5 fornecedores secundários relevantes** (não todos), para preservar o relacionamento. O sistema ranqueia pelo menor preço. Sem cotação viável, faz um replanejamento de emergência com o vendedor. **D37/RN-22, homologação provisória:** até R$ 5.000, 1 compra, aval do diretor, pagamento na entrega, 15 dias para homologar | `projetos-claude/Ti01/Documentação Compras/PROJETO.md`; README linhas 269 e 331 | P21: "O coordenador de Compras escolhe de 3 a 5 fornecedores secundários para cotar, além do principal por API, e o menor preço sobe ao topo. Fornecedor novo pode ser usado uma vez, até R$ 5.000, com aval do diretor e pagamento na entrega; tem 15 dias para ser homologado." |
| V5-24 | LACUNA | MÉDIA | 4.6, 4.7 (homologação) | Não tem os critérios | Score em produção desde 31/03/2026 no banco de clientes. **Fornecedor:** 4 critérios (preço, prazo, qualidade, histórico de entrega); Compras homologa. **Transportadora:** pontualidade 30%, conservação 25%, preço do frete 20%, cobertura 15%, rastreamento 10%; o Coordenador de Logística homologa. Notas de 0 a 100 em 5 faixas (Excelente, Bom, Regular, Insuficiente, Crítico), com checagem diária e aviso de homologação vencendo. A RN-34 manda toda ocorrência com fornecedor alimentar esse score | `projetos-claude/Ti01/SCORE - FORNECEDOR/PROJETO.md` e `docs/HANDOFF_CARRIER_QUALIFICATION.md` | 4.6/4.7: "Homologação por nota de 0 a 100 (5 faixas). Fornecedor: preço, prazo, qualidade, entregas; Compras homologa. Transportadora: pontualidade 30%, conservação 25%, preço 20%, cobertura 15%, rastreio 10%; o Coordenador de Logística homologa. Já existe no banco desde 03/2026; o Supply e o Loggi devem ler essa nota." |
| V5-25 | LACUNA | MÉDIA | Parte 4 (rotinas), 5.x | Não tem o ritual diário de alinhamento | **Reunião de alinhamento diária (abr–mai/2026, calendário do Bitrix, cerca de 58 eventos por dia):** 08:20 Diretoria; das 08:30 às 09:12, 1:1 de 5 min entre cada um dos 8 vendedores e os 7 coordenadores (Compras, Gravação, Manuseio, Triagem, Logística, Artes/Fechamento, Expedição), em rodízio pela fórmula V[(F+C)%8]; 09:20–09:30 Compras × Gravação. A TI observa, exceto na Diretoria e em Compras × Gravação. Criada todo mês no último dia útil. Pendente: tirar o dono das reuniões | `projetos-claude/Ti01/REUNIÃO DE ALINHAMENTO/PROJETO.md` | Nova rotina em 4.1: "Todo dia útil: 08:20 diretoria; 08:30–09:12 conversas de 5 min entre cada vendedor e cada coordenador da operação (rodízio); 09:20 Compras × Gravação. A agenda do mês é criada no último dia útil do mês anterior." Falta o sistema que gera essa agenda fora do Bitrix (sugestão: Task Gifts ou Champions). |
| V5-26 | CONTRADIÇÃO | ALTA | P31, P33, 4.10, 4.11, 5.4 | A prioridade é definida pelas coordenações de SP (fila Programada/Urgente/Diária) | **Compras** monta o cronograma do Manuseio no fim do dia anterior (evento em primeiro, depois prazo, destino e quantidade), define a ordem dos fechamentos em Artes e diz qual material fura a fila da triagem. Hoje a planilha é impressa em 5 cópias | ACV `projetos-notebooklm/Adm01/manual-de-operacoes-e-compras-promo-brindes_c0e9a783/fontes/processos-compras-pdf_74414756.md` §5; conversa de 2025-12-02 (Estoque); `conversas/claude/Ti01/2026-04/2026-04-29_organizacao-do-departamento-de-manuseio_e544f813.md` | P31/P33: "Quem prioriza as filas de Artes, Triagem e Manuseio é o Coordenador de Compras, no fim do dia anterior (evento primeiro, depois prazo). As coordenações de SP executam a ordem. No Fast e no Estoki, essa ordem vem do Supply, e as 5 cópias impressas deixam de existir." |
| V5-27 | LACUNA | MÉDIA | P20, 4.5 | Fila e ficha técnica, sem regras de fechamento | **Regras de Artes (2024):** Compras define a ordem; em pedido repetido, reaproveitar o arquivo conferindo se a logo mudou; logo sem vetor vai para redesenho; logo diferente da do cliente, avisar o Comercial; a técnica da proposta pode mudar (confirmar com Compras); arquivo "parcialmente fechado" passa por Compras; toda O.S. leva a logo em tamanho real, mockup, quantidade e observações. **Regras técnicas:** laser normal até 3 cm e rotativo acima disso; silk cobrado por cor; DTF com margem de 1 cm e sobra de folha aproveitada; 360º usa o gabarito do fornecedor; sublimação espelhada; UV e DTF em CMYK. **Boné:** campos de tecido, aba, costura, tela, entretela, fecho e apliques | ACV `projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-artes-pdf_3a7ae245.md` §1.1–1.9 | Acrescentar ao P20 as regras listadas, como checagens que o Design faz antes de liberar a O.S. |
| V5-28 | LACUNA | MÉDIA | P07 | "Regras de personalização do Gifts" | **Preço de gravação:** markup padrão ×2,15 (115%); o setup é piso, não soma, então cobra-se o maior entre o setup e quantidade × preço (regra UNIF-01); faturamento mínimo por técnica (ex.: silk R$ 190 por cor, fotolito A3 +R$ 50 por cor, DTF R$ 80); multiplicador do silk por número de cores (1; 1,8; 2,55; 3,2); a função oficial é a v12. Faltam: técnicas para Cadernetas (316 produtos) e preço mínimo unitário em 47 técnicas | `projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/PROJETO.md`; `Ti01/PADRONIZAÇÃO - ÁREAS GRAVAÇÃO + TÉCNICAS/PROJETO.md`; `Adm01/GRAVAÇÃO PRODUTOS/PROJETO.md` | P07: "O preço da gravação é o custo × 2,15, nunca abaixo do faturamento mínimo da técnica; o setup é o valor mínimo, não uma soma (cobra-se o maior entre setup e quantidade × preço)." |
| V5-29 | LACUNA | MÉDIA | P32b, P24 | "Estoki expede o material liso para a gravadora" | Hoje vai por WhatsApp e foto, e "material some". Falta um **romaneio de saída e de volta, com contagem de peças**. Na 1ª peça da gravadora externa, Compras compara a foto com o layout aprovado e só então libera o resto, cobra o prazo e avisa a Triagem e a Logística. Se a peça já gravada tem defeito, a gravadora refaz e Compras aprova | conversa de 2025-12-02 (Estoque), linhas 1800–2120; `processos-compras-pdf_74414756.md` §2.6–2.9 | P32b: "Saída e retorno da gravadora com romaneio e contagem de peças nos dois sentidos; diferença vira ocorrência contra quem estava com o material." |
| V5-30 | LACUNA | MÉDIA | P28–P30, 4.8, 4.9 | Recebimento com conferência de volume, quantidade, peso e avaria | Na prática, **a Expedição de entrada só conta volumes (não abre)** e a Triagem abre e confere quantidade e qualidade; o material aprovado fica numa caixa identificada até a vez da gravação. Regras do dono: **RN-33** material não anda sem bipar; **RN-35** todo volume tem um responsável, com aceite e foto a cada transferência. Propostas: tempo máximo por setor (recebimento 4 h, triagem 8 h, laser 24 h, manuseio 8 h, expedição 24 h; D51) e reetiquetar sempre (D50) | conversa de 2025-12-02; README linhas 313, 315 e 283–282 | P28: "A entrada confere o número de volumes, sem abrir. A Triagem abre e confere peças e qualidade. Cada passagem de setor é bipada, com aceite de quem recebe." |
| V5-31 | LACUNA | MÉDIA | 4.15, 5.7 | DP com ponto do Henry/AtecSoft | Decisões no DP: só supervisor ou coordenador muda a configuração do ponto (papéis novos). Matriz e filial batem ponto por digital. No fim do mês, o DP imprime, colhe assinaturas e manda ao contador. Ordem da folha (2024): espelho de ponto, horas, vales e empréstimos, salário, comissão, extras, contador, holerites, pagamento. **RN-15:** vale de até 30% do salário, 1 por mês, aprovado pelo Finance e descontado na folha seguinte; o pedido é feito pelo Zapp (D26) | `memorias-claude/Ti01/areas/departamento-pessoal-v3.md`; `processos-financeiro-pdf_8f892d19.md` §4–5; README linhas 324 e 247 | 4.15: "Fechamento do mês: o DP confere o ponto, aplica vales (até 30%, 1 por mês), soma comissão e extras, colhe as assinaturas, manda ao contador e entrega a folha ao Finance para pagar." |
| V5-32 | LACUNA | MÉDIA | P15, P34, 4.12 | Não fala de presente | Em todo pedido o vendedor escolhe, com a gestão, um **presente para quem comprou**, conforme o valor do pedido e sem repetir. A Expedição separa e a Logística registra (data, cliente, pessoa, presente) | `processos-logistica-pdf_3fc8b969.md` §8.1 (caderno `fluxos-de-trabalho-promobrindes_8926772e`); NotebookLM "FAQ Processos" | Nova etapa entre P34 e P37: "Separar o presente do comprador, escolhido pelo vendedor no pedido." Sugestão: o Champions guarda a regra e o histórico, e o Estoki separa. |
| V5-33 | LACUNA | MÉDIA | P14, P18, 3.9 "Prazo curto" | "Urgente" precisa de autorização da direção | **Tipos de pedido:** PADRÃO, EVENTO, URGENTE, AMOSTRA e REPOSIÇÃO. Evento tem data própria; abaixo do prazo mínimo, o vendedor consulta Compras antes de prometer. **Número do pedido:** C<nº do vendedor>-<sequência>-<item>, por exemplo C1-597-1 (no Bitrix era PEDIDO-2638-1) | `conversas/claude/Ti01/2026-02/2026-02-05_dashboard-de-vendas-com-meta-e-comissao_6b078c87.md`; sessão de 2026-09-03; `mapeamento-dos-processos-internos-da-promobrindes_7ea9fcfd.md:46` | P14: "Todo pedido tem um tipo (padrão, evento, urgente, amostra, reposição) e um número C<vendedor>-<sequência>-<item>, mostrado em todos os sistemas. Evento abaixo do prazo mínimo: o vendedor confirma com Compras antes de prometer." |
| V5-34 | LACUNA | MÉDIA | 4.3, P44, Parte 8 | Sem remuneração nem prêmios | **Remuneração (fev/2026):** fixo de R$ 1.518, comissão de 2,5%, prêmio mensal por faixa (R$ 25 mil → R$ 250, até R$ 200 mil → R$ 2.000) e meta de R$ 300 mil/mês. **Prêmios automáticos (n8n + Bitrix):** prata e ouro no dia (R$ 50 mil e R$ 100 mil); semana de R$ 200 mil; empresa ativada ou resgatada (R$ 50/100); ranking sem nomes. Isso entra em D24 (gamificação no Champions) | `conversas/claude/Ti01/2026-02/2026-02-05_dashboard-de-vendas-com-meta-e-comissao_6b078c87.md` linhas 37 e 297–308; `conversas/gemini-web/Ti02/2026-07/2026-07-17_alerta-de-meta-de-vendas-e-premio_681d0e09.md`; README D24 | 4.3: "Prêmios de venda (dia, semana, ativação) são calculados no Champions (D24) e pagos pelo DP/Finance." Os valores ficam como "a confirmar pelo dono" (vieram da equipe, não dele). |
| V5-35 | IMPRECISO | MÉDIA | 3.9 "Amostra", 4.3 | "Limite de 1 por referência/cor" | A fonte da empresa só diz "amostra só com aprovação do Diretor". O limite "1 por referência/cor" é **regra do fornecedor SPOT** | `anexos/ORGANOGRAMA.md:230`; ACV `conversas/claude/Adm01/2025-10/2025-10-04_commercial-conditions-for-2025-26_82b1b9dd.md:122` | "Amostra só com aprovação do Diretor. Alguns fornecedores limitam (ex.: SPOT, 1 por referência/cor)." |
| V5-36 | IMPRECISO | MÉDIA | P26, P35, P38, 4.7 | Aprovação do frete "quando exigida"; transportadoras sem API por WhatsApp | **Regra de 2024:** toda cotação de saída era aprovada pela Gestão Administrativa. Em pedido urgente ou de evento com poucos volumes, cota-se também aéreo (Melhor Envio, com minuta) e ônibus. **D14:** integrar direto Jamef, Braspress, FedEx e Total Express; Melhor Envio só como reserva. A Rodonaves fatura de 15 em 15 dias, e o valor cobrado é conferido contra a cotação. Mercadoria retida na SEFAZ: a Logística resolve com a SEFAZ da cidade e avisa o Financeiro | `processos-logistica-pdf_3fc8b969.md` §2, §6–7; `processos-financeiro-pdf_8f892d19.md` §6.2; README linha 249 | P35: "Toda cotação de frete de saída precisa de aprovação (Gestão Administrativa) até o dono definir um valor de alçada (D-13). Urgente ou evento: cotar também aéreo e ônibus." P41: "Conferir a fatura quinzenal da Rodonaves contra as cotações." |
| V5-37 | LACUNA | MÉDIA | P05, 4.3, D-18 | O Zapp aparece sem as regras de atendimento | O dono planejou (out/2026) o atendimento no **Whaticket**: um número por vendedor; um vendedor não vê a conversa do outro; números gerais para Compras, Logística e Financeiro; o gestor vê tudo; assunto de nota é transferido ao Financeiro; não se marca conversa como "resolvida"; ronda nos chats parados há mais de 3 dias. **D7/D28:** um número por vendedor, em celular corporativo com chip no CNPJ. **RN-30:** Zapp ajustado por departamento. Essas regras são requisito do Zapp | `conversas/claude/Joaquim995/2026-10/2026-10-25_planejamento-de-atendimento-multi-numero_2cf6b77d.md`; `conversas/gemini-web/Ti02/2026-08/2026-08-10_acesso-ao-whaticket-nova-politica_f0a2dba4.md`; README linhas 234, 258, 311 | P05: "Regras de atendimento que o Zapp precisa cumprir: número próprio por vendedor; ninguém vê a conversa do outro; o gestor vê todas; assunto de nota vai para o Financeiro; conversa parada há mais de 3 dias entra na ronda do gestor." |
| V5-38 | MELHORIA | ALTA | Singu, P01 | — | O cadastro de contatos de 2024 coletava **religião**, time, signo e perfil comportamental. Religião é dado sensível pela LGPD (art. 5º, II) | `projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-prospec-ativa-pdf_db9b91de.md` §2.9 | P01: "Não coletar religião nem outro dado sensível. Revisar esses campos antes de migrar contatos para o Singu." |
| V5-39 | LACUNA | MÉDIA | P03, 4.2 | Prospecção pelo Champions, Hello e Zapp | **Regras de 2024:** o gestor define segmento e vendedor; não se prospecta empresa com orçamento em andamento; o portfólio sai do e-mail do dono da carteira; se a empresa exige cadastro de fornecedor, cadastrar a Promo; registro no CRM às 8h e às 17h. **RN-27** (o vendedor não usa o Lux) já está no manual | `processos-prospec-ativa-pdf_db9b91de.md` §1–3 | 4.2: "Não prospectar empresa com orçamento aberto ou que esteja na carteira de outro vendedor; registrar os contatos no mesmo dia." |
| V5-40 | IMPRECISO | BAIXA | P42 | O pós-venda é feito pelo "Closer / CS" | Em 2024, a Logística confirmava a entrega e mandava o pós-venda para o vendedor responsável | `processos-logistica-pdf_3fc8b969.md` §4.6–4.7 | "A entrega registrada no Loggi abre a tarefa de pós-venda no Champions para o closer." |
| V5-41 | CONTRADIÇÃO | BAIXA | Parte 4, abertura ("23 departamentos") | 23 departamentos | A taxonomia oficial (planilha "00 - Departamentos", v3, 15/08/2026) tem **24 grupos**, contando "Contabilidade (futuro — Lucro Real)" | `projetos-claude/Adm01/DEPARTAMENTOS E SISTEMAS - PROMO BRINDES/docs/relatorio-departamentos-promo-brindes.md` | "24 grupos, sendo 1 futuro (Contabilidade – Lucro Real)." |
| V5-42 | IMPRECISO | BAIXA | D-17 | "Brasil Marcas, João Batista, Joaquim Ataides" | Os nomes divergem entre as fontes: "Brasil Marcas, Joaquim Rosa, João Rosa" em `Ti01/Pagamentos Bitrix via api de bancos` e "João Batista Rosa" na venda à ordem. **D18:** são 3 empresas, e os nomes vêm do cadastro oficial | `projetos-claude/Ti01/Pagamentos Bitrix via api de bancos/PROJETO.md`; README linha 252 | Trocar os nomes por "3 empresas do grupo (razão social conforme o cadastro do Finance, D18)". NÃO VERIFICADO qual grafia está certa. |
| V5-43 | LACUNA | BAIXA | D-16 | Só cita o People Hub | **D26/RN-31:** o My Place também entra no DP V3; nada se perde; os dois sistemas só são congelados depois de 100% de paridade e de um período de uso lado a lado; os dados migram | README linhas 247, 312 | "People Hub e My Place entram no DP V3 sem perder nenhuma função; só são desligados depois de 100% de paridade conferida." |
| V5-44 | IMPRECISO | BAIXA | D-02 | "Nada de processo migra" | **D31:** migrar os títulos em aberto (a receber, a pagar, vales, empréstimos) no dia da troca. O histórico pago fica só para leitura | README linha 262 | Acrescentar: "Exceção: os títulos em aberto migram no dia da troca (D31)." |
| V5-45 | CONTRADIÇÃO | BAIXA | D-03, D-15 | Fuxico liga o Gmail; transportadoras no Singu | **D8 (26/11):** o e-mail fica no Zapp. **D34:** transportadoras no Loggi. A D-03 (06/12) diz o contrário | README linhas 234, 266; manual D-03 | Registrar na 10.1: "A D-03 (06/12) substitui a D8 (e-mail) e a D34 (transportadoras) de 26/11." |
| V5-46 | LACUNA | BAIXA | P26, 4.7 (Lalamove) | Lalamove V2 sem as regras de corrida | Regras do plano: cancelar só até 5 min; troca de motorista com 4 motivos; cotação vencida faz o cartão voltar à preparação; motorista com menos de 70 corridas precisa de aprovação. Pendências do dono: webhook, sandbox, fonte da verdade e o mapa veículo → serviço | `projetos-claude/Adm01/LALAMOVE V2 - INTEGRAÇÃO/docs/` (estado-e-plano, 21/11); `Adm01/LALAMOVE - N8N - BITRIX24/PROJETO.md` | 4.7: "Lalamove V2 deve: cancelar só até 5 min; trocar motorista só com motivo; voltar o cartão à preparação quando a cotação vence; pedir aprovação para motorista com menos de 70 corridas." Levar ao dono as 4 pendências (webhook, sandbox, fonte da verdade, mapa de veículos). |

## 3. Conferido e certo

- **Tiragem +2%.** Bate com RN-13 e com a estratégia de comprar 2% a mais da conversa do Estoque.
- **Ordem liso × fabricado.** No liso, compra e O.S. andam juntas; no fabricado, o Design fecha a O.S. antes da compra. Bate com README §4.1.
- **"Compras nunca paga sozinho".** Bate com D1 e README §4.1: são três liberações do Finance (crédito, pagamento, faturamento).
- **Sinal de 50% no fabricado (P23).** Bate com a regra de 2024 e com RN-21 (no máximo 50%).
- **Champions no centro (D-01), Bitrix só para leitura (D-02), Sales Machine portado (D-05), filiais descartadas (D-06).** Batem com D9, D21 e D6. O fork C avisa que em 2024 havia entrega dividida por filial ou PA no Sicoob; ver V5-14.
- **SPA "Fechamento | O.S" = 1118.** A consulta ao Bitrix (`crm.type.list`, 06/12) confirmou 1118, 2212 "Solicitação | Revenda", 2216 "Ordem | Compra" e 2226 "Acompanhamento | Pedidos". **A SPA 2220 citada na memória do Claude não existe**, então o manual está certo em usar 1118.
- **Bate com as fontes:**
  - rodadas de layout sem limite (RN-23);
  - SLA de layout de 8 h;
  - Compras aprova a ficha;
  - prioridade da triagem por evento;
  - alçada de R$ 3.000 no Bitrix;
  - prazo padrão de entrega de 21–30 dias (fonte de 2024; continua o conflito com os 15 dias do n8n, Q24);
  - RN-27 (Lux) e RN-32 (patrimônio no Finance);
  - relógio Henry/AtecSoft;
  - nota pelo Bling com escolha do CNPJ;
  - 24 h para cancelar nota;
  - motorista Lalamove com menos de 70 corridas;
  - carta de autorização para retirar na transportadora.
- **Já citados no manual:** os planos 00–19, 21 e 24 e a matriz de gravadoras externas.
- **Não citados:** os planos 20 (perguntas abertas, só uma menção), 22, 23 e E01–E17.

## 4. Fontes lidas (prova de cobertura)

### Manual e dossiês

- `~/projetos/_tmp/claude/manual/validacao/BRIEF-VALIDACAO.md`
- **`~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md`:** linhas 1–43, 281–781 e 4105–4177, mais buscas de termos.
- **Em `~/projetos/_docs/ECOSSISTEMA/sistemas/`:**
  - `Promo_Finance_V2.md`: linhas 25–40 e buscas.
  - `Promo_Supply_V2.md`: linhas 24–32 e 345–365.
  - `Promo_Gifts_V4.md`: buscas.
  - `Visao_V2.md`: linhas 590–640.
  - `Singu_V2.md` e `Promo_Lux_V2.md`: buscas.
- **Em `~/projetos/_docs/ECOSSISTEMA/anexos/`:** `ORGANOGRAMA.md` (linhas 62–64 e 228–232) e `BITRIX24-LINHA-DO-TEMPO.md` (buscas).

### Projetos do Claude (`~/Acervo-IA/projetos-claude/`)

Li o PROJETO.md e os docs/ de cada um.

**Conta Adm01:**
- DEPARTAMENTOS E SISTEMAS - PROMO BRINDES (com `docs/relatorio-departamentos-promo-brindes.md`)
- Emissao de Nota Simples Remessa…
- GRAVAÇÃO PRODUTOS
- Painel de Compras
- LALAMOVE - N8N - BITRIX24
- SISTEMA - GESTÃO DE TAREFAS - ANALISE
- ASAAS - N8N - BITRIX24 (`docs/ASAAS_DOC_FINAL.md` §4.3 e §7)
- LALAMOVE V2 - INTEGRAÇÃO (estado e plano de 21/11)
- DANILA (só as regras de processo; nenhum dado pessoal copiado)
- SINGU (`docs/ARQUITETURA_RODIZIO_SINGU_V2.md`, buscas)
- Sem conteúdo útil: RESOLUÇÃO - ABACAXIS - ANDRIELLE (vazio), SALESPRO - UNIFICAÇÃO e LO.

**Conta Ti01, com conteúdo:**
- Painel de Cotação
- Painel Compras
- Painel Financeiro e Compras
- Regulamentação Carteira de Clientes - Time Comercial
- REUNIÃO DE ALINHAMENTO
- Documentação Compras
- DEPARTAMENTO - ESTOQUE E TRIAGEM
- DEPARTAMENTO - FINANCEIRO
- Pagamentos Bitrix via api de bancos
- MÓDULO ESTOQUE - FORNECEDORES
- COMPRAS - PROMO SUPPLY
- TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES
- PADRONIZAÇÃO - ÁREAS GRAVAÇÃO + TÉCNICAS
- DEPARTAMENTO - RH
- DEPARTAMENTO PESSOAL - SISTEMA
- ESPECIALISTA - BITRIX24
- Projeto Aplicação de Gestão Refine
- BANCO DE DADOS - FINANCEIRO
- AGENTE COMERCIAL - CLOSER
- COMPRAS
- Solicitar Pedidos Importadoras
- SCORE - FORNECEDOR (com `docs/HANDOFF_CARRIER_QUALIFICATION.md`)
- Danila
- **BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS:**
  - `docs/claude-planos-00-README.md` (linhas 92–114 e 224–338)
  - `claude-planos-16-Sistemas_na_VPS.md` (linhas 101–119, 143–156 e 176–215)
  - `claude-planos-18-Simulacao_dia_a_dia.md`
  - `claude-planos-20-Perguntas_abertas.md`
  - `claude-planos-02-Promo_Finance_V2.md` (buscas)

**Conta Ti01, vazios** (PROJETO.md com cerca de 180 bytes, sem docs):
- Logistica, Gravação, Expedição, Comercial - PA, Controle de Vendas
- DEPARTAMENTO - COMPRAS, Diagramas Processo Promo, Triagem e Estoque
- Ordens de compras, Ordens de Compras (01982cb6), Ordens de Compras - Refatoração, Ordem de Compras - Refactor
- Pagamentos Diário de Produtos e Gravação
- Contas a Pagar, Contas a receber, Controle de Presentes, Cadastro de Fornecedor
- Solicitar Coleta Interna, Frete, Dashboard - Vendas, Relatório Controle de Vendas
- Comercial, Comercial - Refatorado, kpc, Projeto P, Gráfico de Vendas, SALES PRO, Bitrix24

**Conta Ti02, vazios:**
- Fechamento Artes (dois), Painel Logistico, Painel de Cotação, Painel de Vendas 2.0
- Promo Financeiro, Painel Compras, Bitrix24, Prospecção Contatos

**Conta Joaquim995:**
- RESOLUÇÃO - ABACAXIS: só `docs/claude-registro-decisoes.md` (linhas 30–50) e uma busca por "comiss". É um caso trabalhista e criminal; dele só usei a lição de processo (V5-07 e V5-02), sem nomes.

### Memórias (`~/Acervo-IA/memorias-claude/*/areas/`)

- **Ti01:** ecossistema-sistemas, bitrix24-spas, bitrix24-platform, promo-finance-v2, loggi-flow-v2, fast-gravacoes-v2, promo-gifts-v4, singu-v2, promo-brindes-v1, departamento-pessoal-v3, departamento-pessoal-v2, self-hosted-infrastructure, vps-atomicabr, arquitetura-multiagentes, fator-x-v2.
- **Adm01:** promo-finance-v2, loggi-flow-v2, promo-gifts-v4, e `projects/SINGU/areas/singu-rodizio.md`.
- **Pulados por serem pessoais ou fora do escopo:** obra-residencia, people/, vercel, e2e, evolution, hermes, zapp.

### Assuntos e linha do tempo (fork A)

- `~/Acervo-IA/assuntos/{gestao-empresa,vendas-atendimento,financeiro-fiscal,fornecedores,transportadoras,produtos-catalogo,rh-recrutamento,bitrix24,n8n}/LEIAME.md`
- `~/Acervo-IA/LINHA-DO-TEMPO.md` (é só um índice mensal, sem decisões)
- `~/Acervo-IA/LEIAME.md`

### Conversas e sessões (`~/Acervo-IA/`)

**`conversas/gemini-web/Ti02/`:**
- 2026-10-14 ajuste-de-modelo-de-aprovacao
- 2026-08-27 conflito-de-carteira
- 2026-08-10 whaticket
- 2026-11-05 politica-de-frete
- 2026-11-27 mensagem-para-nova-funcao
- 2026-07-17 alerta-de-meta
- 2026-09-28 premiacao
- 2026-06-02 venda-a-ordem
- 2026-04-30 alinhamento-de-faturamento
- 2026-02-27 cancelamento-de-nota
- 2026-01-17 peca-piloto
- 2026-01-26 pagamento-de-gravacao
- 2026-11-04 mercadoria-retida
- 2026-11-04 politica-de-e-mails

**`conversas/gemini/Ti02/`:** 2026-11-05, 2026-08-10 e 2026-03-30.

**`conversas/claude/Ti01/`:**
- 2025-12-02 automacoes-e-processos (Estoque e triagem; linhas 15–17, 1625–1660 e 1800–2120)
- 2025-11-06 sales-order-approval
- 2025-12-09 regras de comissão
- 2025-12-14 sistema financeiro
- 2025-12-01 desenho de processos
- 2026-01-28 regulamento de carteira
- 2026-02-05 dashboard-meta-comissao
- 2026-02-18 clausula-de-aprovacao
- 2026-04-21 assistente comercial
- 2026-04-29 manuseio
- 2026-07-01 validacao-de-preco
- 2026-07-14 nome do produto na NF
- 2026-07-17 divisao-de-NF
- 2026-07-20 venda-a-ordem
- 2026-07-28 pedido-nao-autorizado
- 2026-08-05 horas extras
- 2026-10-25 comissao-recalculada (só as rubricas)
- 2026-11-18 carteira-bitrix24

**`conversas/claude/Ti02/`:**
- 2026-07-14 empresas-inativas
- 2026-07-15 parabens-ativacao
- 2026-11-16 e 2026-11-26 simples remessa (só os cabeçalhos)
- 2026-11-19 views-dos-projetos
- 2026-11-20 kanban-de-pedidos
- 2026-11-20 status-de-entrega
- 2026-11-21 entregas paradas
- 2026-11-23 margem
- 2026-11-24 frete Total Express

**`conversas/claude/Joaquim995/`:** 2026-10-25 atendimento-multi-numero e 2026-10-26 vendas-forjadas (só o processo).

**Outras:**
- `conversas/claude/Adm01/2025-10/2025-10-04` condições comerciais
- `conversas/chatgpt/adm01/2025-07/2025-07-20` resumo-processos-compras
- `claude-code-nuvem/Ti02/sessoes-ao-vivo/`: 2026-09-03 (aprovação de pedido) e 2026-11-06 (NF de simples remessa ao aprovar frete)
- Índice `~/Acervo-IA/acervo.sqlite`: artefato 9875 "Orçamentos | Modelo de Criação, Envio e Follow-up"

### NotebookLM (`~/Acervo-IA/projetos-notebooklm/Adm01/`)

**`manual-de-operacoes-e-compras-promo-brindes_c0e9a783/`:**
- `validacao/processos-compras-pdf_74414756.md (arquivo de trabalho, não publicado)`
- `validacao/arquitetura-do-fluxo-de-compras (arquivo de trabalho, não publicado)…_6c4349eb.md`
- `NOTEBOOK.md`

**`copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/`:**
- processos-financeiro, processos-artes, processos-prospec-ativa
- mapeamento-dos-processos-internos, fluxo-de-pedidos-producao-embalagem-e-logistica
- processos-operacionais, operacao-promobrindes-processos-e-funcoes, fluxos-operacionais
- plano-automacao-completo (início)

**`fluxos-de-trabalho-promobrindes_8926772e/fontes/`:**
- processos-logistica, fluxo-de-processos (início)
- estrategia-automacao (início), mapeamento-dos-processos-internos_7ea9fcfd

**Outros cadernos:**
- `estrutura-de-notebooks-promobrindes_c29e444a`: sugestão de IA, sem regra
- `fluxos-operacionais-promobrindes_437cd7b3` e `_e20e4f3d`

**Pulados:** cadernos genéricos de terceiros (BPMN, Heflo, SoftExpert, técnicas de venda) e cadernos vazios.

**Notas do backup (só para confirmar):** `~/Agentes de Inteligência Artificial - BackUps/Gemini - Backup/Adm01/takeout-20261129T120650Z-1-001/Takeout/NotebookLM/Fluxos de Trabalho PromoBrindes/Notes/` ("Seleção do Prazo de Entrega no Pedido de Venda", "FAQ Processos", "Briefing Operacional").

### Ao vivo (só leitura)

- **Bitrix24:** `crm.type.list` filtrando os entityTypeId 1118, 2212, 2216, 2220 e 2226, pelo `bx-leitura.sh` em 06/12/2026.

### Segredos encontrados (não copiados)

- segredo em `~/Acervo-IA/projetos-claude/Adm01/LALAMOVE - N8N - BITRIX24/PROJETO.md:71`
- segredo em `~/Acervo-IA/projetos-claude/Ti01/Solicitar Pedidos Importadoras/PROJETO.md:36` (chaves de acesso do fornecedor SPOT)
- segredos em `~/Acervo-IA/projetos-claude/Adm01/ASAAS - N8N - BITRIX24/docs/`, nos arquivos de credenciais (`*Credenciais*.txt`, `tokens-atualizados.txt`)
