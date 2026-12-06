**v1.3 (06/12/2026): o plano de conexão é o plano de replicação do Bitrix.** O dono aprovou em 06/12/2026 o
`capitulos/anexo-PLANO-REPLICACAO-BITRIX.md` ("todos aprovados!") e as decisões DEC-01..DEC-05 (`validacao/BRIEF-EXECUCAO.md`).
O plano tem **224 cartões RB-001..RB-224**, cada um do tamanho de uma PR de um só repositório, em **ondas 0 a 8**. Ele cobre
tudo o que o Bitrix faz ou planejou e o herdeiro ainda não tem: as linhas [PARCIAL], [A CONSTRUIR] e [DEFEITO] dos três mapas de
herança, as 31 regras gatilho → tarefa, os eventos da Parte 7 que faltam e os fluxos ativos do n8n (anexo §0 itens 1–2).
Princípios do dono: reaproveitar o melhor código que já existe (nada construído duas vezes); **não consertar o legado**
(Bitrix, n8n, painéis da VPS) — o defeito de lá vira critério de pronto do cartão; automação máxima com travas que nunca são
puladas (dinheiro, NF, cancelamento, dados de cliente) (`validacao/BRIEF-EXECUCAO.md`). As ondas 0–5 da v1.2 continuam
valendo como **ordem de negócio**; a tabela abaixo diz em que onda nova cada uma entrou. Extração completa por onda, por
lote e por decisão: `validacao/e13/plano-rb.md`.

**Ondas 0–8** (contagens recalculadas a partir das tabelas do anexo; batem com o anexo §5, linhas 458–467):

| Onda | Nome (anexo) | Cartões (com migration) | Sistemas | O que destrava | Conexões da 9.3 | Onda da v1.2 | Estimativa |
|---|---|---|---|---|---|---|---|
| **0** | Fundação: componente de tarefas, kit de eventos, feriados, colaborador, motor de robôs | 9 (2) | DP, `promo-tarefas`, Zapp | As peças que todas as ondas usam, feitas uma vez: `promo-tarefas` (RB-001..004, DEC-01), kit de eventos assinado (RB-004), feriados e horas úteis no DP (RB-005, DEC-02), saída de colaborador do DP (RB-006), Zapp usando a cópia (RB-007), motor de robôs (RB-218, RB-222) | C12 (RB-006) | 0 e 5 (parte) | 6,5 un. (5%) |
| **1** | Dinheiro seguro: Supply pede, Finance paga; PIX; NF por empresa; crédito | 19 (18) | Champions, Finance, Singu, Supply, Zapp | Nenhum real sai sem o Financeiro, para a chave certa, com a alçada do dono (RB-008..RB-016, RB-024); NF pela empresa certa (RB-018, DEC-03); crédito pela regra (RB-023); "Minhas tarefas" no Zapp (RB-026); fila de saída do Singu (RB-014) | C6 (RB-008, RB-009, RB-013); C2 (RB-014, base) | 2 (parte de dinheiro) | 11,5 un. (10%) |
| **2** | A venda sem Bitrix: lead → orçamento → pedido formalizado | 28 (21) | Champions, Gifts, Hello, Singu, sites, Supply, Zapp | Lead num lugar só com triagem (RB-027, RB-029, RB-031); orçamento com itens e fila com prazo (RB-033..RB-041, RB-223); proposta e formalização pelo Zapp com o gateway (RB-047, RB-048); cadência na régua do dono; pedido formalizado com crédito | C1 (RB-033), C2, C3 (RB-047, RB-048) | 1 | 15,75 un. (13%) |
| **3** | O pedido vira O.S. e compra (Champions → Design / Supply → Fast) | 30 (26) | Champions, Design, Fast, Gifts, Supply | Item completo do pedido ao Supply e ao Design (RB-053, RB-056); status por item no Champions (RB-054); quantidades da regra do dono (RB-058, DEC-08); O.S. completa ao Fast (RB-060, RB-061); 1ª peça em toda O.S. (RB-062, DEC-09); destino da O.S. fechada (RB-068, DEC-05); gravação externa (RB-076) | C4, C5, C10 (início) | 2 | 17,5 un. (15%) |
| **4** | O material chega a SP e é produzido (Supply → Loggi/Lalamove → Estoki → Fast) | 42 (40) | Estoki, Fast, Finance, Lalamove, Loggi, Supply | Coleta avisa quem recebe (RB-088, RB-097); Loggi pede corrida ao Lalamove (RB-089, RB-090); triagem libera gravação e o 2º pagamento (RB-101); 1ª peça e perdas pela regra do dono; Fast emite gravado/embalado (RB-116) | C7, C8, C10 (operação) | 3 | 25,25 un. (21%) |
| **5** | Faturar, expedir, entregar, cobrar e pós-venda | 28 (23) | Champions, Estoki, Finance, Lalamove, Loggi, Zapp | Sem NF não despacha (RB-130, DEC-03/DEC-04); expedição (RB-125); entrega avisa vendedor e Financeiro (RB-138); contas a receber nascem do pedido (RB-141, depende da Champions #1079); boleto e cobrança pelo Zapp (RB-143); pós-venda abre sozinho; painel da diretoria (RB-152, DEC-16) | C9, C10 (final), C11 (NÃO VERIFICADO o cartão exato da chamada `registrar_pedido_erp`) | 4 | 15,75 un. (13%) |
| **6** | Cadastros e inteligência comercial (Lux → Singu) | 6 (4) | Lux, Singu | O que o Lux capta entra no Singu, dono (DD-46); fornecedores, transportadoras e concorrentes completos | — | 1 (Lux → Singu) | 3,75 un. (3%) |
| **7** | Pessoas, TI e limpeza (DP V3, Finance, Task Gifts, Fator X) | 34 (30) | 15 repositórios | O DP abastece todos; acesso nasce e morre com o colaborador; listas de aprovação do Bitrix viram tarefa e pedido de pagamento (DEC-14, DEC-15) | C12 (completa) | 5 | 15,25 un. (13%) |
| **8** | Corte: desligar as pontes que os sistemas novos ainda têm com o Bitrix (sem apagar código) + cartões de prova + atividade real | 28 (4) | 19 repositórios | Desliga, por área, o código novo que fala com o Bitrix (RB-193..RB-209); prova o que está [CONSTRUÍDO, SEM TESTE] (RB-210..RB-217); traz só a atividade real (RB-219 leads de ligação de entrada, RB-220 tarefas abertas, RB-221 gravações da telefonia; DEC-18) | — | "Pode desligar no Bitrix" de cada onda | 8,75 un. (7%) |
| **Total** | | **224 (168)** | | | | | **≈ 120 unidades** (1 unidade = montar o `promo-tarefas`; P = 0,25 · M = 0,5 · G = 1) |

Fonte: `anexo-PLANO-REPLICACAO-BITRIX.md` §2 (linhas 30–346), §5 (linhas 452–471); extração `validacao/e13/plano-rb.md` "Resumo das
ondas 0–8". As Ondas 3 e 4 são as maiores e andam com 5 a 6 sistemas em paralelo. **O gargalo não é código, é aprovação de
migration** (anexo §0 item 5). As ondas de segurança da 9.8 (FA, horizonte "hoje e esta semana") correm antes e em paralelo.

**Lotes de migration (um por sistema por onda) — 48 lotes para os 168 cartões com migration** (regra: PR com migration fica
**aberta** com "lote <sistema> onda <n>" no título para o dono aprovar por lote; `validacao/BRIEF-EXECUCAO.md` passo 4).
Contagem exata pela coluna "Dono" do anexo (o anexo diz "cerca de 48"); lista RB por lote em `validacao/e13/plano-rb.md`
"Lote de migrations por sistema e onda".

| Sistema | Lotes (onda: nº de cartões com migration) | PRs que vão antes ou já estão no lote |
|---|---|---|
| Departamento_Pessoal_V3 | onda 0: 2 (RB-005, RB-006) · onda 7: 14 | DP #1038 (42 migrations, aguarda o dono) antes do RB-005; **DP #1045 = RB-005, lote DP onda 0, aberta** |
| Promo_Champions_V2.1 | 1: 1 · 2: 6 · 3: 3 · 5: 3 · 7: 1 · 8: 1 (só rotina) | Champions #1079 (venda aprovada → Finance) antes do RB-141 |
| Promo_Finance_V2 | 1: 8 · 4: 1 · 5: 11 · 7: 4 | Finance #768 (7 migrations só de produção) antes do RB-009; **Finance #772 (PIX + alçada) aberta** |
| Singu_V2 | 1: 2 · 2: 5 · 6: 4 · 7: 1 | Singu #554/#552 (alinhar com RB-014); **Singu #557 mergeada** antes do RB-224; **#561 aberta** |
| Promo_Supply_V2 | 1: 6 · 2: 1 · 3: 10 · 4: 1 · 7: 1 | **Supply #865 = RB-008, lote Supply onda 1, aberta**; Supply #860 (types) no RB-069 |
| Zapp_Web_V2 | 1: 1 · 2: 1 · 5: 1 · 7: 1 | Zapp #3663 (desliga o `crm.lead.add`) — não duplicar no RB-031 |
| Promo_Gifts_V4 | 2: 7 · 3: 2 · 7: 1 | Gifts #4492 e #4519 (validade) antes do RB-034; Gifts #4529 = RB-033 (sem migration) |
| Hello_V3 | 2: 1 · 7: 1 · 8: 1 (só rotina) | Hello #636 (RB-029, RB-165) |
| Promo_Design_V2 | 3: 9 · 7: 1 | — |
| Fast_Gravacoes_V2 | 3: 2 · 4: 10 · 7: 1 | Fast #572, #562, #539 (ficha) antes do RB-081 |
| Estoki_V2 | 4: 15 · 5: 3 · 7: 1 | Estoki #687 e #694 antes do RB-104; #698 antes do RB-125 |
| Loggi_Flow_V2 | 4: 9 · 5: 4 · 7: 1 | — |
| Lalamove_V2 | 4: 4 · 5: 1 · 7: 1 · 8: 1 (só rotina) | — |
| Task_Gifts_V2 | 7: 1 | — |
| Fuxico_V2 | 8: 1 | — |

Mais 9 cartões sem a marca de migration cujo texto sugere dado novo (RB-003, RB-004, RB-218, RB-222 no `promo-tarefas`, testados
em Postgres descartável; RB-039, RB-073, RB-080, RB-177, RB-186 — NÃO VERIFICADO); ficam fora da conta de 48.

**Decisões do dono que travam cartões.** Aprovadas em 06/12/2026 (texto do dono, `validacao/BRIEF-EXECUCAO.md`):

| Código | Decisão aprovada | Cartões que destrava |
|---|---|---|
| **DEC-01** | Repositório privado `promo-tarefas`, com cópia versionada em `src/vendor/promo-tarefas/` de cada sistema e checagem de hash (sem pacote npm) | RB-001 e, por ele, toda a DD-88 (tarefas, kanban, calendário, robôs) |
| **DEC-02** | O DP V3 é a fonte única de feriados e horas úteis | RB-005 e todo prazo em horas úteis (RN-16) |
| **DEC-03** | Bling com as 3 contas / empresas emissoras | RB-018, RB-021, RB-130 |
| **DEC-04** | Modo fiscal escolhido **sempre pelo vendedor** (campo obrigatório, sem padrão) | RB-132, RB-133 |
| **DEC-05** | A O.S. fechada fica guardada no Promo Design | RB-068, RB-076 |

**Divergência registrada (vale o dono):** o anexo de replicação (§4, linha 436) recomendava para a DEC-05 "gravação interna → Fast;
externa e fabricado → Supply"; o dono aprovou "O.S. fechada guardada no Design". Os dois cabem juntos se o Design guarda a O.S. e
**envia** ao Fast ou ao Supply conforme o destino; confirmar ao executar o RB-068 (NÃO VERIFICADO). Ainda pendentes, com a
recomendação do anexo (detalhe em `validacao/e13/plano-rb.md` "Decisões e travas"): DEC-06 prazo para montar o orçamento
(recomendação 4/24/48 h — RB-035); DEC-07 conversa no WhatsApp do vendedor e quem é o coordenador comercial (RB-027); DEC-08
arredondamento do +2%/+3% (para cima, peça inteira — RB-058, RB-070); DEC-09 quando o cliente também aprova a 1ª peça (DD-40 —
RB-062, RB-114); DEC-10 dono do box de saída e formato do endereço (RB-109, RB-124, RB-127, RB-128); DEC-11 Lalamove: corridas
mínimas e teto de R$ 150 (RB-084, RB-094, RB-095); DEC-12 RN-13 para gravadora externa e RD Bonés por fatura (DD-49/DD-50 — RB-076,
RB-115, RB-158); DEC-13 triagem opcional e tempos de permanência (RB-100, RB-108); DEC-14 pessoas (RB-157, 177, 179, 180,
184–187, 191); DEC-15 Task Gifts só pontuação (RB-190); DEC-16 comercial: comissão, expedição parcial, painel, temperatura (RB-043,
148, 149, 152); DEC-17 segredos que só o dono cadastra (RB-030, RB-150); DEC-18 arquivo e corte do Bitrix (RB-219, RB-221); DEC-19
robôs: 2ª aprovação, teto da escolha automática, quem faz a videochamada da troca de chave PIX (RB-015, RB-084, RB-222). As
decisões sem número DEC: metas DD-84 (RB-065), patrimônio DD-64 (RB-188), passos de remoção do Sicoob (RB-209). Conferência: o
anexo diz "19 decisões travam 45 cartões"; somando os cartões citados um a um dão 46 (a DEC-19 parece ter entrado depois).

**Corte do Bitrix por área** (anexo §3, linhas 401–426): uma área só desliga o Bitrix quando (1) todos os cartões dela estão
[CONSTRUÍDO] e testados; (2) rodou **2 semanas em paralelo** com pedido real conferido no banco; (3) o dono foi avisado antes, com o
jeito de voltar atrás em 3 linhas; (4) os cartões da Onda 8 da área desligaram as pontes dos sistemas novos. **Nenhum dado das
SPAs migra** (os cartões do Bitrix são de teste, orientação do dono de 06/12/2026); migra só a atividade real (RB-219..RB-221).
Ordem sugerida: Financeiro (pagar) → Compras → Comercial → Orçamento e arte → Logística → Triagem e estoque → Gravação →
Manuseio → Financeiro (receber e faturar) → Telefonia → RH/DP → TI → Limpeza → Cadastros (por último, porque todos leem). Onde
há SPA antiga e 2.0 (Compras; Estoque e triagem) as duas **somam** numa herança só (anexo §2.1). **Antes de desligar o Bitrix**
(E11, `validacao/MUDANCAS-E11.md` §5 Parte 9): (1) telefonia → Hello (as 5 linhas, plano-D29), com o filtro "só ligação de
entrada de número desconhecido vira lead"; (2) tarefas avulsas → mini módulo de tarefas de cada sistema (DD-88; RB-001..RB-007,
RB-220); (3) desligar o Zapp e o Hello criando lead no Bitrix (Zapp #3663; RB-031, RB-196). **Cartões de prova** do que está
[CONSTRUÍDO, SEM TESTE] antes do corte da área: RB-210 (SDR no Champions), RB-211 (Finance: parcial, contas por empresa,
receptor do Asaas com assinatura), RB-212 (movimentos do Estoki), RB-213 (agendamento Lalamove), RB-214 (rodízio do Singu,
depois da #557), RB-215 (cotação e pedido automático SPOT/XBZ no Supply), RB-216 (nota de ligação por IA no Hello), RB-217
(boas-vindas e filas do Zapp).

**O que o legado ensinou e fica como está até o corte** (anexo §7; nenhum vira cartão no Bitrix, n8n ou VPS — vira requisito do
herdeiro): `PIX - Validacao` valida todas as chaves → RB-015; webhooks sem credencial → RB-004 (assinatura obrigatória) e RB-009;
comprovante enviado duas vezes → RB-013; NF cancelada apagada → RB-131; `NFe Bling` não emite → RB-130; meses fixos no código →
RB-009, RB-023, RB-141, RB-151; gravação em SPA errada → RB-072, RB-022, RB-084; Lalamove em sandbox e taxa sem teto → RB-090,
RB-094; SPOT acima do limite diário → RB-075; proposta de 15 dias e rodízio anual → RB-034, RB-214; IA fora do Fator X → RB-039;
empresa criada no Bitrix só com o nome falado → RB-031. **O que não se constrói** (anexo §8): Negócio Distribuído Filiais/PAS
(DD-06/plano-D6), Modelagem de Concorrentes, Jurídico (sem desenho), "Automações | Execuções", modelos "Nome do Card", pedido
do saldo antes de "Liberado Coleta" (vale RN-21/DD-48), motores de catálogo do n8n que já gravam no Gifts.

O **roteiro de entrada em uso** de cada sistema (parágrafo no início desta 9.4) continua valendo e passa a ser aplicado a cada
área no corte.

Onde entram as decisões de 06/12 (detalhe na 9.4.1), na numeração nova: **já feito**, parar o expurgo de 730 dias do Zapp
(DD-45, Zapp #3714, aplicado); **Onda 1**, trava do PIX e alçada no Finance (DD-43; RB-010, RB-015, RB-016; Finance #772 aberta)
e Supply pede pagamento (RB-008; Supply #865 aberta); **Onda 2**, carteira DD-41 no Singu (RB-224; Singu #557 mergeada, #561
aberta), linha do tempo de interações no Singu (DD-45) e Zapp lendo Singu e Champions (DD-47) (a onda exata desses dois: NÃO VERIFICADO
no anexo); **Onda 3**, compra com +2%/+3%
também para gravação externa (DD-44; RB-058, RB-070, RB-076) e 1ª peça em toda O.S. (DD-39; RB-062); **Onda 4**, saldo do
fabricado depois da triagem (RN-21, DD-48; RB-101); **Onda 5**, avisos automáticos do Finance pelo Zapp (DD-42; boleto e cobrança no RB-143; o cartão dos avisos de segunda 07h e do
"entregue sem faturamento": NÃO VERIFICADO);
**Onda 6**, Lux → Singu (DD-46).
