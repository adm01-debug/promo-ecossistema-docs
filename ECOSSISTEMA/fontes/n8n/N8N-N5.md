# N8N-N5 — Fechamento da cobertura: 14 fluxos sem dono, 36 arquivados e conferência final — 06/12/2026

Fonte: conector `N8N - MCP - V JUCA`, só leitura (`n8n_list_workflows` paginado com `limit` 25 até o fim — 13 páginas, 305 fluxos — e `n8n_list_executions` só para contagem/data/status). Nada foi alterado, executado ou ativado. A leitura nó a nó foi feita por script em memória com máscara de segredos; nenhum JSON cru foi gravado por este estudo e **nenhum valor de segredo aparece aqui**. Rascunho de trabalho (só scripts e lista de metadados id/nome/datas): `~/projetos/_tmp/claude/n8n-n5/`.

**Faixa N5:** (a) os 14 fluxos que nenhuma faixa cobriu; (b) os 36 arquivados que não aparecem no N1 (leitura curta; 16 deles o N3 já tinha citado, refeitos aqui); (c) a conferência de cobertura dos 305 fluxos, que achou mais 1 fluxo sem dono — `Cleanup Backups EVO-N8N Fix 20260816` — lido aqui também. **Total lido no N5: 51 fluxos.**

**Por que havia buracos:** o N1 ordenou os **305** fluxos (com arquivados); o N2 e o N3 ordenaram só os **254 não arquivados**. As posições deixaram de bater na letra "C" (Campeonato… → Cancelar… → Captação… → cerebro…) e os 51 arquivados ficaram, em parte, fora de todas as faixas. O `N8N-N4.md` (posições 238–305 da lista com arquivados) apareceu durante este trabalho e entrou na conferência final: 10 arquivados desta faixa também estão nele.

**Fuso:** o n8n roda no horário de Brasília (o `cerebro-daily-digest`, agendado "30 6", executou às 09:30 UTC = 06:30 BRT). Horários abaixo em Brasília.

## 1. Resumo (10 linhas)

1. Lidos 51 fluxos: 14 sem dono (5 ativos), 36 arquivados e 1 achado na conferência (ativo). **Conferência final: os 305 fluxos estão cobertos por pelo menos um relatório (N1–N5); nenhum id sem dono** (tabela na seção 7).
2. **Defeito ativo — `Cancelar Corrida Lalamove`:** só trata como erro a resposta 422; qualquer outro erro da Lalamove (409 "não pode mais cancelar", 401, 500) cai no caminho de **sucesso**: o card vai para "cancelado" e o Bitrix escreve "Pedido Cancelado com Sucesso" sem a corrida ter sido cancelada. O herdeiro (Lalamove V2) já cancela direito.
3. **`Cancelar Pedido XBZ`** considera "cancelado" se a XBZ devolver 200 com o número do pedido, mesmo sem o status "CANCELADO" — risco de falso sucesso. **`Cancelar Pedido SPOT`** roda uma versão diferente da salva (o parâmetro do pedido mudou de nome entre as duas).
4. Os 9 fluxos **"Campeonato"** (todos desligados, datas fixas de jul–out/2026) trazem as regras reais das premiações de vendas — mais detalhadas que a DD-55 do manual: só o **1º colocado** do dia ganha; ativação/resgate vale **R$ 100 por venda acima de R$ 5 mil**; pedido conta só se for do dia, **aprovado pelo financeiro por e-mail e lançado até 17:50**; prêmio pago às 18:00; ranking ao vivo **sem nomes**.
5. `Captação de lead - Linkedin` (ativo) busca até **20 pessoas por departamento** na Lusha usando o **cookie de sessão do painel da Lusha** (não a API oficial), cria cards na SPA 1328 do Bitrix; quando o cookie vence, o vendedor recebe só "aviso de instabilidade". O Lux já tem o mesmo motor (`lusha-search`) — herdeiro [PARCIAL].
6. `cerebro-daily-digest` (ativo, ferramenta interna dos agentes) **falhou nas 2 execuções visíveis** (05/12 e 06/12 às 06:30).
7. `Cleanup Backups EVO-N8N Fix 20260816` (ativo, diário) já cumpriu o papel em 16/08 (apagou 3 tabelas de backup do banco do n8n); hoje só repete um "apaga se existir" vazio — fluxo morto ligado.
8. Arquivados: 10 são testes/vazios ("My workflow 9/16–20/24", "testando cron", "credenciais", "OC Sync 2", "SKUs Metal"); 6 são duplicatas/versões antigas de fluxos ativos (Lalamove cancela/troca motorista/taxa de urgência, Enviar Fatura ×2, SPOT estoque). **Os arquivados da Lalamove guardam a mesma chave+segredo da Lalamove usada pelos 6 fluxos ativos** — arquivar não protege o segredo.
9. Regras novas achadas: cancelamento de NF exige justificativa ≥ 15 letras e **o Bling (API v3) não cancela NF autorizada — tem que ser à mão no Bling**; o fluxo arquivado apagava a NF do banco mesmo assim. Uma cotação Lalamove por item do negócio; uma cotação de transporte por transportadora escolhida; troca de motorista Lalamove só por 4 motivos.
10. Segredos escritos nos fluxos lidos: token de webhook Bitrix (usuários 14, 1654, 9208, 25466, 25468, 26164), CLIENT_ID do bot do Bitrix 28112, chave **service_role** do Supabase da VPS (8 fluxos), chave+segredo Lalamove (4), 2 chaves de acesso SPOT, token XBZ (2 contas), credencial Celcoin sandbox, credenciais do Banco Inter (produção e sandbox), token Bearer do "Cérebro".

## 2. Tabela completa da faixa N5 (51 fluxos)

### 2.a Os 14 fluxos sem dono (leitura completa) + o achado da conferência

| # | id · nome · ativo · criado → alterado | Gatilho | O que faz (passo a passo) | Regra de negócio escondida | Segredos (onde, sem valor) | Bitrix? | Herdeiro (P-nn/RN/DD) | Estado no herdeiro | Uso real |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `7BThdovpgyFQ3eUA` · 🏆 Campeonato 50k / Empresa ativadas - Resultado Final · desligado · 14/07/26 → 14/07/26 | Agenda de data fixa: 14/07 às 18:00 (uma vez) | Chama duas funções do Supabase da VPS (`financeiro.ranking_vendas_hoje` e `financeiro.empresas_reativadas_ou_novas_hoje`), junta, monta UMA mensagem de fechamento do dia e manda para 9 pessoas pelo **bot do Bitrix** (`imbot.message.add`, bot 28112). | Meta do dia **R$ 50 mil por vendedor**: quem bateu leva **R$ 200**; por empresa **nova** ou **resgatada** no dia, **R$ 100 cada** (soma). Sem ninguém na meta → mensagem de incentivo. Lista fixa de 9 destinatários (8 vendedores + id 14). | chave service_role do Supabase da VPS em «🏆 Supabase - Ranking Final» e «🔍 Supabase - Empresas Final»; token webhook Bitrix (usuário 14) + CLIENT_ID do bot em «💬 Bitrix24 - Fechamento» | sim (bot do Bitrix) | **Champions** — premiação de incentivo, fora da comissão (DD-55; manual "Metas, ranking e gamificação C6-C-04"); aviso pelo **Zapp**/aviso interno | [PARCIAL] o Champions tem cadastro de bônus (`Promo_Champions_V2.1/src/hooks/useCommissionBonuses.ts:5` tipos first_sale/milestone/ranking/streak; tabela `commission_bonuses` `:33`) e a tela `src/pages/AdminPremiacoes.tsx`; apuração diária automática e aviso [A CONSTRUIR] (manual linha 1617) | desligado; agenda já passou |
| 2 | `EZPxYblUFJn1NuwX` · 📊 Campeonato Diario · desligado · 14/07/26 → 22/10/26 | Agenda de data fixa: 22/10 às 10:30, 11:30, 13:30, 14:30, 15:30, 16:30, 17:30 | Lê `financeiro.ranking_vendas_hoje`, monta para cada vendedor o ranking do dia e uma frase (líder/não líder) e manda pelo bot do Bitrix. Nó solto «Supabase - Ranking1» (`Consultar_Vendas_Dia`) sem ligação. | **Só o 1º do dia** ganha: ≥ R$ 50 mil → R$ 200; ≥ R$ 100 mil → R$ 400; abaixo de R$ 50 mil "prêmio bloqueado". Ranking ao vivo mostra **só posição e valor, sem nome**. | service_role VPS em 2 nós Supabase; token Bitrix 14 + CLIENT_ID do bot em «💬 Bitrix24 - Enviar Mensagem» | sim | **Champions** (DD-55) | [PARCIAL] idem 1 | desligado |
| 3 | `6lF8qFdewBUvvrU2` · 🚀 Campeonato - Diario · desligado · 13/07/26 → 20/10/26 | Manual (botão) | Manda a mensagem de abertura da dinâmica do dia para os 9 pelo bot do Bitrix e, depois de cada uma, um GIF. | Lembra a semanal (19 a 23/10: R$ 200 mil na semana → R$ 1.000; 1º com meta → + R$ 1.000). Diária: 1º do dia acima de R$ 50 mil → R$ 200; R$ 100 mil → R$ 400. **Cliente novo ou parado há mais de 6 meses**: venda **acima de R$ 5 mil** → **R$ 100 por ativação**, acumulativo. Pedido conta só se for **do próprio dia**, **validado pelo financeiro por aprovação por e-mail**, lançado **até 17:50**; prêmio pago **às 18:00**. | token Bitrix 14 + CLIENT_ID do bot em 2 nós | sim | **Champions** (DD-55) | [PARCIAL] idem 1 | desligado |
| 4 | `bMOBmMr3ZPVSppEs` · 🚀 Campeonato - Diario Final de Mes · desligado · 29/09/26 → 29/09/26 | Manual | Igual ao 3, com o texto da "dupla competição de fim de mês". | Fechamento de mês (dias 28 a 30): **1º lugar acima de R$ 100 mil → R$ 1.000**; semana 28 a 02: meta R$ 200 mil e 1º lugar → R$ 1.000; mais a diária e a de ativação (acima de R$ 5 mil → R$ 100). | token Bitrix 14 + CLIENT_ID do bot em 2 nós | sim | **Champions** (DD-55) | [PARCIAL] idem 1 | desligado |
| 5 | `F31cUA9OOvch7jdD` · 🚀 Campeonato - Diario SerieB · desligado · 21/08/26 → 21/08/26 | Manual | Anúncio da "Série B" para 2 vendedores (+ id 14) pelo bot do Bitrix, com GIF. | Série B: entre os 2, **quem vender mais e passar de R$ 20 mil no dia leva R$ 400**; os dois abaixo de R$ 20 mil → ninguém leva. | token Bitrix 14 + CLIENT_ID do bot em 2 nós | sim | **Champions** (DD-55) | [PARCIAL] idem 1 | desligado |
| 6 | `3YT3jlBrTOyO4gbz` · 📊 Campeonato - Ranking Ao Vivo · desligado · 13/07/26 → 20/10/26 | Agenda de data fixa: 19 a 23/10, às 10, 11, 13, 14, 15, 16 e 17h (o nome do nó diz "12h/14h/16h" — não bate) | Lê `financeiro.ranking_vendas_semana`, monta barra de progresso (10 quadrados) contra a meta da semana e manda para os 9 pelo bot do Bitrix, com GIF. | Meta semanal **R$ 200 mil**; prêmios R$ 1.000 (meta) + R$ 1.000 (1º com meta); só aparece quem vendeu > 0; **sem nomes**, só medalha, %, valor, nº de pedidos e quanto falta. | service_role VPS em «📈 Supabase - Buscar Ranking»; token Bitrix 14 + CLIENT_ID em 2 nós | sim | **Champions** (DD-55) | [PARCIAL] idem 1 | desligado |
| 7 | `bpRAT91GP3NWJY3j` · 🏆 Campeonato - Resultado Final · desligado · 13/07/26 → 13/07/26 | Manual + agenda 13/07 às 18:00 (o nome diz 17:50) | Lê `ranking_vendas_hoje`; o 1º da lista é o campeão; manda a ele "CAMPEÃO DO DIA … R$ 100,00 chegando" e aos outros o resultado com o valor do campeão. Lista com 8 (sem o id 14). | Versão de julho: campeão do dia leva **R$ 100**, **sem valor mínimo**. | service_role VPS em «📈 Supabase - Ranking Final»; token Bitrix 14 + CLIENT_ID em 2 nós | sim | **Champions** (DD-55) | [PARCIAL] idem 1 | desligado |
| 8 | `lLMuG710BrXi12tm` · Campeonato - Semanal · desligado · 10/08/26 → 13/10/26 | Manual | Anúncio da premiação semanal para os 9 pelo bot do Bitrix, com GIF. | Semana 13 a 16: R$ 200 mil na semana → R$ 1.000; bater a meta **e** ser 1º → + R$ 1.000 (total R$ 2.000). | token Bitrix 14 + CLIENT_ID em 2 nós | sim | **Champions** (DD-55) | [PARCIAL] idem 1 | desligado |
| 9 | `fJ84RXmAA03XaYqf` · 📊 Campeonato - SerieB · desligado · 19/08/26 → 31/08/26 | Agenda de data fixa: 31/08 às 10:40, 14:40, 16:40, 17:40 | Lê `financeiro.ranking_vendas_hoje_serieb` e manda o ranking da Série B aos 2 vendedores (+ id 14). | Série B: R$ 20 mil mínimo, R$ 400 ao líder; ranking sem nomes. | service_role VPS em «🏆 Supabase - Ranking»; token Bitrix 14 + CLIENT_ID em «💬 Bitrix24 - Enviar Mensagem» | sim | **Champions** (DD-55) | [PARCIAL] idem 1 | desligado |
| 10 | `Ij0aineZTF3Yg7zQ` · Cancelar Corrida Lalamove · **ativo** · 12/03/26 → 12/03/26 | Webhook POST (caminho = código aleatório, sem autenticação), chamado pela automação do card da SPA 1690 (Lalamove LOG) com `orderID` e `idCard` | Assina o pedido (HMAC) e manda `DELETE /v3/orders/{id}` à Lalamove (produção). Se a resposta for erro **422** → comenta "Erro ao cancelar o Pedido". **Qualquer outra resposta (inclusive outros erros, porque o nó segue em frente no erro)** → muda o card para a etapa `DT1690_730:UC_33EC5W` (+ 2 campos de lista) e comenta "Pedido Cancelado com Sucesso". | A Lalamove só deixa cancelar até o motorista estar a caminho (depois devolve 409) — **o fluxo trata o 409 como sucesso** (DEFEITO). Mercado fixo "BR". | **chave e segredo da Lalamove escritos no nó «Code»** (mesma chave de 9 fluxos, 6 ativos); token webhook Bitrix (usuário 25468) em 3 nós | sim (SPA 1690: etapa, campos, comentário) | **Lalamove V2** (P26–P27; plano-D2: Loggi decide, Lalamove executa) | [CONSTRUÍDO] `Lalamove_V2/supabase/functions/lalamove-api/index.ts:1000` (`case 'cancel'`) e `:415` (`cancelOrder`), com teste do retorno 204 em `supabase/functions/lalamove-api/cancel-204.test.ts:3` — uso em produção NÃO VERIFICADO | nenhuma execução visível desde 04/12 |
| 11 | `sZioc7vi6y9h7Sg2` · Cancelar Pedido SPOT · **ativo** · 06/03/26 → 12/03/26 · **versão ativa ≠ salva** | Webhook POST `/Cancelar-Pedido-SPOT` (sem autenticação), da automação do card da SPA 2216 | Autentica na SPOT, chama `CancelOrderV1` com o número do pedido e o motivo fixo "Cancelamento solicitado pelo cliente". Cancelou → campo de status do card = "ANULADA" e comentário "PEDIDO SPOT CANCELADO"; senão → comentário com o código/mensagem de erro da SPOT e "solicite cancelamento diretamente à SPOT". | Motivo enviado é sempre "pedido do cliente". **A versão que roda lê o parâmetro `CodigoPedido`; a salva lê `NumeroPedido`** — se alguém publicar a salva sem ajustar a automação do Bitrix, o cancelamento para. | **chave de acesso SPOT na URL** de «Autenticar SPOT» (a mesma de `Solicitar Pedido SPOT` e `Atualizar Status Pedidos SPOT`); token Bitrix 14 em 3 nós | sim (SPA 2216) | **Supply** (cancelamento de pedido ao fornecedor, com confirmação humana — P22/P24) | [A CONSTRUIR] o Supply só planeja (`Promo_Supply_V2/DOCS/INTEGRACOES/SPOT_STRICKER_PLANO_SO_COMPRAS.md:158` "CancelOrderV1 … com confirmação humana"); `git grep CancelOrder` no código do Supply: nada | nenhuma execução visível desde 04/12 |
| 12 | `cOU48PCeRzLBNlEl` · Cancelar Pedido XBZ via Bitrix24 · **ativo** · 06/03/26 → 12/03/26 | Webhook POST `/Cancelar-Pedido-XBZ` (sem autenticação) com `IDCard` e `NumeroPedido` | Sem número → comenta erro no card. Com número → `PUT /api/clientes/PedidoCancelar` na XBZ; interpreta a resposta (conta bloqueada "aguarde 15–30 min", "não permite cancelamento — pedidos em separação ou finalizados", número inválido, erros 400/401/403/500). Sucesso → grava 2 campos de lista do card (SPA 2216) e comenta; sempre posta o resultado na linha do tempo. | XBZ não cancela pedido em separação/finalizado — aí só por telefone (o número da XBZ está no texto). **Conta "sucesso" se vier HTTP 200 com o número do pedido, mesmo sem status "CANCELADO"** (risco de falso sucesso). Conta XBZ = CNPJ 36.835.552/0001-67. | **token da XBZ no cabeçalho** de «Cancelar Pedido XBZ»; token Bitrix 14 em 2 nós | sim (SPA 2216) | **Supply** (P22/P24) | [CONSTRUÍDO, SEM TESTE] `Promo_Supply_V2/supabase/functions/_shared/xbz_client.ts:576` (`xbzCancelarPedido`) e `src/hooks/useXbzIntegration.ts:513` (`cancelarPedido`) | nenhuma execução visível desde 04/12 |
| 13 | `ZRnakqmCSpGub7Wu` · Captação de lead - Linkedin · **ativo** · 21/11/25 → 15/09/26 · 26 nós · **versão ativa ≠ salva** | Webhook POST (código aleatório, sem autenticação), da automação da SPA 1328 (funil 284) com empresa, cargo, departamentos, card, código da empresa e usuário | Pega o cookie da Lusha na tabela `cookies_config` (Supabase da VPS); limpa o nome da empresa (2 primeiras partes do título, sem números e "/"); busca a empresa no painel da Lusha. Não achou → volta o card à etapa inicial e comenta "não encontrou nenhuma empresa". Achou → traduz cada departamento pedido (mapa de 137 nomes PT→EN) e, para cada um, busca pessoas na Lusha (`search-agent`), pega **as 20 primeiras** e chama o sub-fluxo `Processa dados - Linkedin` (`FmKbqDhnWGWNusrQ`); departamento sem ninguém → cria card "EMPRESA \| DEPARTAMENTO \| X" na SPA 1328 com comentário. No fim, card em "concluído" no nome do usuário. Erro de cookie → card volta à etapa de erro e o vendedor recebe no chat "Aviso de Instabilidade". | Até **20 contatos por departamento**; departamento fora do mapa é ignorado em silêncio; usa o **painel web da Lusha com cookie de sessão** (não é a API oficial — quebra quando o cookie vence, e o vendedor não sabe o motivo). Na versão salva o nó do cookie está desligado do resto; a ativa está ligada. | chave service_role do Supabase da VPS no cabeçalho de «Busca Cookie Lusha»; token Bitrix 14 em 9 nós; token Bitrix 9208 em «Alerta Cookie Expirado»; cookie da Lusha lido do banco (não escrito no fluxo) | sim (SPA 1328: cria, move, comenta; chat) | **Promo Lux → Singu** (P01; manual linha 5162) | [PARCIAL] o Lux já usa o mesmo `search-agent` e a mesma `cookies_config` (`Promo_Lux_V2/supabase/functions/_shared/lusha-client.ts:22`, `_shared/cookies.ts:150`, `functions/lusha-search/index.ts:56` ainda recebe `bitrix_card_id`); entrega no Singu NÃO VERIFICADA | nenhuma execução visível desde 04/12 |
| 14 | `PVjTjzvFcdxFCl46` · cerebro-daily-digest · **ativo** · 14/08/26 → 14/08/26 | Agenda diária 06:30 | Chama o servidor "Cérebro" dos agentes (`claude-cerebro-mcp.adm01.workers.dev`) para pegar os 10 últimos commits e as tarefas pendentes; monta um resumo e manda por WhatsApp (Evolution, instância `wpp2`, número da variável `ALERT_PHONE` ou um fixo). | Resumo das últimas 24 h; ferramenta interna de TI, não é processo de negócio. | **token Bearer do Cérebro escrito em «Cerebro Recent» e «Cerebro Tasks»**; chave da Evolution vem de variável (ok) | não | Ferramenta interna dos agentes — **n8n continua** (fora do ecossistema de negócio) | — (não é sistema de negócio) | **erro nas 2 execuções visíveis**: 05/12 e 06/12 às 06:30 |
| 15 | `cleanup-evo-bkp-20260816` · Cleanup Backups EVO-N8N Fix 20260816 · **ativo** · 09/08/26 → 09/08/26 | Agenda a cada 24 h | No banco do próprio n8n: **se já passou de 16/08/2026 10:00 UTC, apaga as tabelas `bkp_workflow_entity_20260809`, `bkp_workflow_history_20260809` e `bkp_variables_20260809`**; depois lê `v_evolution_api_workflow_health`. | Faxina de backups com data marcada — já executou; hoje só repete o "apaga se existir". | nenhum (credencial Postgres do n8n) | não | **Desligar (cumpriu o papel)** — infraestrutura do n8n | — | nenhuma execução visível desde 04/12 |

### 2.b Arquivados fora do N1 (leitura curta; todos desligados e arquivados)

| # | id · nome · criado → alterado | O que fazia | Regra de negócio escondida | Segredo? | Bitrix? | Herdeiro / estado |
|---|---|---|---|---|---|---|
| 16 | `uxC8cC4WWbJY0eHL` · Cancela Order LOG · 01/10/25 → 12/03/26 | Cópia exata do nº 10 (mesmo caminho de webhook). | Mesmo defeito do 422. | **sim** — chave+segredo Lalamove no «Code» (mesma dos ativos); token Bitrix 25468 em 3 nós | sim (SPA 1690) | Lalamove V2 [CONSTRUÍDO] (ver 10); duplicado |
| 17 | `mu4akE4IEJuRCjf2` · celcoin · 05/11/25 → 24/11/25 | Teste do sandbox da Celcoin: a cada 10 min pegava token OAuth. | — | **sim** — credencial Celcoin sandbox (id:segredo) no nó «hash» e cabeçalho Authorization literal em 2 nós | não | desligar (teste); o Finance usa Asaas |
| 18 | `zeVvsxdLCivhWLZx` · Change Driver LOG · 01/10/25 → 12/03/26 | Troca de motorista Lalamove (`DELETE /v3/orders/{id}/drivers/{driver}`); erro 422 → "Muito cedo para trocar motorista ou motorista não pode ser trocado, somente cancelando"; sucesso → etapa `UC_0SKETT`. | Só 4 motivos aceitos: motorista atrasado/parado/fora da rota, não responde, sem educação, pediu para cancelar. | **sim** — chave+segredo Lalamove no «Code in JavaScript»; token Bitrix 25468 em 4 nós | sim (SPA 1690) | Lalamove V2 [CONSTRUÍDO] `src/lib/lalamoveReasons.ts:13`, `supabase/functions/lalamove-api/index.ts:742` (só gerente); versão antiga de `Trocar Motorista` |
| 19 | `v8zVLnv7VD0ZWxWX` · credenciais · 22/09/25 → 26/09/25 | Chat de teste com Gemini (sem ferramenta). | — | não (credencial do n8n) | não | desligar (teste) |
| 20 | `3DdG6GyWNxDsZljU` · Criação de tarefas p/ fechamento · 27/02/25 → 12/03/26 | A cada 3 min lia a planilha "Artes - Fechamentos - Teste - 2025" (aba Janeiro); para cada pedido sem tarefa criava tarefa no Bitrix (responsável fixo 1654) e gravava o id da tarefa e "SINCRONIZADO". | Fechamento de arte = uma tarefa por pedido, responsável fixo. | **sim** — token Bitrix 1654 em «HTTP Request» | sim (tarefas) | Design (P20 O.S.) — rascunho antigo |
| 21 | `Y62smYPd3SrEFCCD` · Criar SPAs por Transportadoras\|PlanejamentoLOG · 27/03/26 → 27/03/26 | Lia o card da SPA 1218; para **cada transportadora marcada** criava um card-cópia na SPA 1218 (funil 188, etapa `UC_UWAYZI`) com produto, quantidade, valor e o arquivo anexo; gravava no card de origem os ids criados. | **Uma cotação de transporte por transportadora escolhida**, todas ligadas ao card de origem. | sim — token Bitrix 14 em 4 nós | sim (SPA 1218) | **Loggi** (P26 cotar) — o Loggi recebe cotações por transportadora (`Loggi_Flow_V2/supabase/functions/nexus-webhook-receiver/index.ts:322`) [PARCIAL] |
| 22 | `z02Ag4YAzW3ZvW5T` · Cria SPA Orders - Lalamove · 22/08/25 → 09/01/26 | Do negócio, lia os produtos e criava **um item na SPA 1090 por produto** com endereço de coleta/entrega, categoria, instruções, tipo de serviço e data agendada. | Uma corrida/cotação por item; data agendada guardada no horário local (sem converter para UTC). | sim — token Bitrix 25468 em 2 nós | sim | Lalamove V2 (P26–P27) — versão antiga |
| 23 | `mBMNnJwiHW5s3ANS` · Enviar Fatura SPA · 17/09/25 → 09/01/26 | Na automação do negócio: lia negócio, empresa e produtos e criava "Contas Receber - <negócio> - <empresa>" na SPA 1674 (valor do negócio, contato fixo 2782, responsável 14) e depois a descrição dos produtos. | Etapa usada (`DT1238_236:NEW`) é de outra SPA (1238) — erro de cópia. | sim — token Bitrix 14 em 5 nós | sim | **Finance** (P19/P40 títulos a receber); duplicado do 24 |
| 24 | `RH2ITiOOVv00CU14` · Enviar Fatura SPA · 12/09/25 → 30/12/25 | Versão anterior do 23 (com 3 nós de consulta de campos soltos). | igual | sim — token Bitrix 14 em 8 nós | sim | Finance; duplicado |
| 25 | `6tELLoj7nJ8NqKjH` · [Financeiro] Importar Planilhas → vendas_unificadas + parcelas · 21/05/26 → 22/05/26 | Disparo único por webhook: lia as planilhas "Controle de Venda" 2025 (jan–dez) e 2026 (jan–mai), abas de vendas e "ReceberBD", gravava no Supabase da VPS (`financeiro.bulk_upsert_vendas`, `bulk_insert_parcelas`) e marcava parcelas vencidas. | Pedido-pai = padrão "letra+números-números" (ex.: P123-1). | não (credencial Postgres) | não | **Finance** (P40) — carga inicial do Painel da VPS; o Finance não lê `vendas_unificadas` (`git grep` sem resultado) [A CONSTRUIR] |
| 26 | `9ItWH1gQZ873RQao` · Health Guard → WhatsApp Alert · 05/07/26 | Webhook `zapp-health-guard-alert` → WhatsApp com o alerta para um número fixo, pela Evolution (instância wpp2). | — | **sim** — chave service_role (JWT) no cabeçalho `apikey` | não | monitoramento do Zapp/Sentinela — desligar (arquivado) |
| 27 | `bhoevJqxei1DsqGN` · ING-SPOT-SUPPLEMENTS · 07/06/26 | Domingo 05:00: pegava a chave SPOT por função do Gifts, baixava tabelas de personalização e cores da SPOT/Stricker e gravava na camada "bronze" do Gifts com registro de execução. | — | não no fluxo (chave lida do Gifts) | não | **Gifts** [CONSTRUÍDO] `Promo_Gifts_V4/supabase/migrations/20260606133357_spot_access_key_getter.sql:2` |
| 28 | `Csrhobs8yljqxKBo` · Integração Bitrix24 - Banco Inter · 01/09/25 → 09/01/26 | Teste: token OAuth do Inter (produção e sandbox), consulta de saldo em **produção**, PIX e boleto em sandbox. | — | **sim** — client id/segredo do Inter (produção e sandbox) em nós «Banco Inter Produção/Sandbox»; chave PIX de destino em «Enviar PIX funcionando» | não | **Finance** (P23/P40) — pagamento via Inter [A CONSTRUIR] (só logo/link do Inter em `Promo_Finance_V2/supabase/functions/open-finance/index.ts:275`) |
| 29 | `WAFuB3584PswYNvs` · Lalamove Webhook - Produção · 25/08/25 | Só um webhook, sem ação. | — | não | não | desligar (vazio) |
| 30 | `8HU3ogedEkhFcCLF` · Listar itens - SPA \| LALAMOVE LOG · 11/10/25 | Teste de listagem da SPA. | — | **sim** — token Bitrix 25466 dentro do JSON de «Variávies-Api-Config» | sim | desligar (teste) |
| 31 | `1r5dJ15brCNYz5mn` · My workflow 16 · 09/10/25 | Rascunho da "Automatização CNPJá": buscava empresas ativas no CNPJá (40 por página, filtro por código 2011), guardava no Redis e criava itens na SPA 1316 (funil 278); sem empresa → card "ERRO! não contém Empresa". | — | sim — chave CNPJá no cabeçalho de «Pegando outra pagina»; token Bitrix 26164 | sim | Lux → Singu (P01) — rascunho |
| 32 | `XAXfSNnEqpVsUMNe` · My workflow 17 · 24/10/25 | Migração manual: planilha "CONTATOS BITRIX" do Drive → tabela `contatos` (Postgres). | — | não | não | desligar (migração única) |
| 33 | `uMuA4usgxvWiZzEJ` · My workflow 18 · 07/01/26 | Chat de teste com Gemini. | — | não | não | desligar (teste) |
| 34 | `fWSK46Xccr4w5BKHvHpmU` · My workflow 19 · 02/02/26 → 02/05/26 | Lê a tabela `image_types`. | — | não | não | desligar (teste) |
| 35 | `s4Rn5Rf2GOvapAKM` · My workflow 20 · 23/02/26 | Vazio (0 nós). | — | não | não | desligar (vazio) |
| 36 | `6Mhcc1306Sv0HZL4` · My workflow 24 · 28/04/26 | Teste HTML → PDF no Gotenberg (imagem embutida). | — | não | não | desligar (teste) |
| 37 | `wT7IbESouyqwc7vz` · My workflow 9 · 25/09/25 | Chamava um webhook interno do n8n em laço (gatilho por segundos desligado). | — | não | não | desligar (teste) |
| 38 | `u0oL20xK1jbeBmzC` · Nfe Cancelamento · 10/06/26 → 11/06/26 | Webhook `nfe-cancelar`: exigia nota, id Bling, conta Bling (1, 2 ou 3) e justificativa; renovava o token Bling da tabela `financeiro.bling_token`; consultava a NF no Bling; **sempre** apagava a NF de `financeiro.notas_fiscais`, limpava a NF de venda em `vendas_unificadas` e **apagava as cotações de frete** "aguardando coleta/cotado" do pedido. | Justificativa **mínimo 15 caracteres**; **o Bling (API v3) não cancela NF autorizada — o cancelamento tem que ser feito à mão no Bling**; o fluxo avisava "AÇÃO NECESSÁRIA". Apagava do banco mesmo com a NF ainda válida no Bling. | não escrito (tokens Bling lidos da tabela) | não | **Finance** (P36/P40) [CONSTRUÍDO, SEM TESTE] `Promo_Finance_V2/src/hooks/bling/useNFe.ts:47` (`cancelar_nfe`) e `src/hooks/useBlingNFe.ts:216` (RPC `cancelar_nfe_estornar_xml_destacado`) |
| 39 | `yxQ5ISV1LNuP4sNS` · OC Sync - Fluxo 2 - UPDATE · 18/05/26 | Vazio (0 nós). | — | não | não | desligar (vazio) |
| 40 | `GUrT80mZiC6d4dRD` · QA Imagens → WhatsApp Alert · 21/06/26 → 05/07/26 | Webhook `qa-image-alert` → WhatsApp para "SEU_NUMERO_WHATSAPP" (número nunca preenchido). | — | **sim** — chave service_role (JWT) no cabeçalho `apikey` | não | Gifts (qualidade de imagens) — desligar (nunca configurado) |
| 41 | `BnKuA1neyYErZoPv` · Reconciliação Vendas 2025-2026 (Planilha x Banco) · 22/05/26 | Diário 06h (desligado): comparava as planilhas "Controle de Venda" com `financeiro.vendas_unificadas` por pedido-pai e valor; gravava em `audit_log` e fazia relatório "falta no banco / divergente". | Conferência planilha × banco por pedido-pai. | não | não | **Finance** (P40) [A CONSTRUIR] |
| 42 | `9Xdmjgz49yVWGBlq` · 🏷️ SKUs Metal → Bitrix24 (Variantes) · 16/02/26 | Vazio (0 nós). | — | não | — | desligar (vazio) |
| 43 | `88ktOZEvWZiDLw7b` · SPOT - Atualiza Estoque · 09/02/26 → 07/06/26 | A cada 2 h: baixava as variantes da SPOT (`OptionalsComplete`) e gravava em `supplier_products_raw` (fornecedor fixo); só atualizava se mudasse um dos 24 campos (preços 1–10, quantidades mínimas, sem estoque, catálogos, sem reposição); novo → avisava outro webhook do n8n. | Comparação campo a campo para evitar regravação. | **sim** — chave de acesso SPOT (2ª chave) em «Configuracoes» | não | **Gifts** (catálogo de fornecedor, P07) [PARCIAL] (Gifts tem `supplier_products_raw` — `supabase/functions/asia-ingestion/index.ts:28` — e a carga SPOT do nº 27) |
| 44 | `fssNdowvlZ6QTYxv` · SPOT - Atualiza Estoque teste · 10/02/26 | Teste (3 nós) do 43. | — | **sim** — mesma chave SPOT em «Configuracoes» | não | desligar (teste) |
| 45 | `XHgsNFM8u83RB2Cc` · SPOT - Automation Final [BACKUP] · 30/01/26 → 09/02/26 | Cópia do 43 (a cada 30 min). Tem um nó solto **«Criar Produto4» que apaga todos os registros de `supplier_products_raw` menos um SKU**. | — | **sim** — chave SPOT em «Configuracoes» | não | desligar (backup); nó perigoso registrado |
| 46 | `yzbrG1yYzPGyAsEMrDU2p` · SPOT - VERIFICA CATEGORIA · 27/01/26 | Sub-fluxo incompleto: criava categoria no Supabase a partir da categoria SPOT; vários nós soltos. | — | não | não | Gifts — rascunho |
| 47 | `bi7cqdOxLfoWBdrg` · SUB - Resumo Financeiro Consolidado · 22/04/26 | Sub-fluxo: lia "ReceberBD" das planilhas 2025 e 2026 filtrando um status (ex.: VENCIDA) e calculava um resumo "determinístico, sem IA". | Resumo de contas a receber direto da planilha. | não | não | **Finance** (P40) |
| 48 | `gVX89lBUf01o0DXF` · Taxa de Urgencia · 07/10/25 → 12/03/26 | Adicionava taxa de prioridade numa corrida Lalamove (`POST /v3/orders/{id}/priority-fee`); erro → comentário; sucesso → etapa `UC_0SKETT`. | A taxa **só pode aumentar** e **não pode passar do valor da cotação**. | **sim** — chave+segredo Lalamove no «Code in JavaScript»; token Bitrix 25468 em 3 nós | sim | Lalamove V2 [CONSTRUÍDO] `supabase/functions/lalamove-api/index.ts:425` ("só aumenta"); duplicado do ativo `Taxa de Urgencia` |
| 49 | `E11m2OWvPzRTlo9ANU7TV` · testando cron · 26/01/26 | Vazio. | — | não | — | desligar (vazio) |
| 50 | `HXSznVUM3oFYY766` · Valida Chave Pix · 08/05/26 | Só o webhook (rascunho do `PIX - Validacao`). | — | não | não | desligar (rascunho) |
| 51 | `yFC8EWjEaehilt5B` · XBZ - GET Product List · 19/12/24 → 07/06/26 | A cada 35 min das 7h às 17h: lista de produtos da XBZ → tabela MySQL `produtos_xbz` (por IdProduto). | Segunda conta XBZ (CNPJ 24.028.460/0001-96). | **sim** — token XBZ na URL de «Consulta produtos» | não | **Gifts** (catálogo XBZ, P07) — NÃO VERIFICADO no Gifts (só achado o domínio XBZ no `image-proxy`) |

## 3. Regras de negócio novas para o manual (texto pronto)

| # | Onde entra | Texto pronto |
|---|---|---|
| R1 | Parte 3, P44 / DD-55 (premiação de incentivo) | "Regras praticadas jul–out/2026 (fluxos n8n 'Campeonato'): **diária** — só o **1º colocado do dia** ganha: acima de R$ 50 mil, R$ 200; acima de R$ 100 mil, R$ 400 (em julho: R$ 100 ao campeão, sem mínimo; numa versão de 14/07, R$ 200 a todos que passassem de R$ 50 mil). **Ativação/resgate** — cliente que nunca comprou ou está **há mais de 6 meses sem comprar**: venda **acima de R$ 5 mil** = **R$ 100 por ativação**, acumulativo. **Semanal** — R$ 200 mil na semana = R$ 1.000; 1º lugar com a meta = + R$ 1.000. **Fechamento do mês (28 a 30)** — 1º acima de R$ 100 mil = R$ 1.000. **Série B** (2 vendedores) — líder do dia acima de R$ 20 mil = R$ 400." |
| R2 | Parte 3, P44 / DD-55 | "Só conta para premiação o pedido **do próprio dia**, **aprovado pelo financeiro (aprovação por e-mail)** e **lançado até 17:50**; o prêmio do dia é pago **às 18:00**. Pedido de data anterior não conta." |
| R3 | Champions — tela de ranking | "Ranking ao vivo mostra posição, valor, nº de pedidos e quanto falta, **sem o nome do vendedor**; o nome aparece só no resultado final." |
| R4 | P26–P27 (Lalamove) | "Cancelar corrida: só enquanto a Lalamove permitir (antes do motorista seguir viagem); depois disso o cancelamento é recusado e **o card não pode ir para 'cancelado'**. Troca de motorista só por 4 motivos: atrasado/parado/fora da rota; não responde; sem educação; pediu para cancelar. Taxa de urgência só pode **aumentar** e não passa do valor cotado." |
| R5 | P22/P24 (Supply — cancelar pedido ao fornecedor) | "Cancelamento de pedido em fornecedor com API (SPOT, XBZ) só antes da separação; pedido em separação/finalizado se cancela por telefone com o fornecedor. O cancelamento só é dado como feito quando o fornecedor devolve o status 'cancelado'." |
| R6 | P36/P40 (NF) | "Cancelar NF exige justificativa de **no mínimo 15 caracteres**. O Bling (API v3) **não cancela NF autorizada** — quem cancela é o Financeiro, na tela do Bling; o sistema só marca e estorna depois de confirmado na SEFAZ (como faz o Finance com `cancelar_nfe_estornar_xml_destacado`)." |
| R7 | P26 (Loggi) | "Cotação de transporte: **um pedido de cotação por transportadora escolhida**, todos ligados ao pedido de origem." |
| R8 | P01 (Lux → Singu) | "Busca de decisores por departamento: até **20 pessoas por departamento** pedido; departamento fora da lista de 137 nomes conhecidos é ignorado — o vendedor deve ser avisado (hoje não é)." |

## 4. Contradições com regras do dono (vale o dono)

1. **Premiação diária no manual × no n8n:** o manual (linha 1001 e DD-55) registra "R$ 50/R$ 100 por venda a cliente novo ou ex-cliente há 6+ meses" e "R$ 200 acima de R$ 50 mil no dia" como se valesse para todos; o n8n paga a diária **só ao 1º colocado** e a ativação **só acima de R$ 5 mil (R$ 100)**. Vale o dono (DD-55 segue em aberto) — o texto R1 acima traz os números do n8n para o dono decidir.
2. **Aprovação "por e-mail" (n8n) × aprovação no sistema (manual, P13–P16 no Champions/Finance):** o texto do campeonato exige aprovação do financeiro por e-mail. Vale o dono: aprovação dentro do sistema.
3. **NF apagada do banco** (`Nfe Cancelamento`, arquivado) × regra do dono de não apagar registro e só estornar após SEFAZ (Finance atual). Vale o dono; o fluxo está arquivado.
4. **Mensagens pelo bot do Bitrix** (Campeonato, LinkedIn) × DD-24 (congelar processo no Bitrix) e Zapp como comunicação interna: o herdeiro avisa pelo Zapp/Champions, não pelo Bitrix.
5. **Lusha pelo cookie do painel** (LinkedIn, e também no Lux): depende de sessão de usuário, não de API contratada — risco de bloqueio da conta. Não há regra do dono escrita sobre isso; registrar como decisão pendente (não é contradição, é lacuna).

## 5. Segredos por fluxo (para troca) — sem valores

| Segredo | Fluxos (N5) | Observação |
|---|---|---|
| Token de webhook Bitrix, usuário **14** | Campeonato ×9 (`7BTh`, `EZPx`, `6lF8`, `bMOB`, `F31c`, `3YT3`, `bpRA`, `lLMu`, `fJ84`); `sZio`; `cOU4`; `ZRna` (9 nós); arquivados `Y62s`, `mBMN`, `RH2I` | mesmo código em todos |
| **CLIENT_ID do bot do Bitrix** (bot 28112) | os 9 Campeonato | dá para falar como o bot |
| Token webhook Bitrix, usuário **25468** | `Ij0a` (ativo); arquivados `uxC8`, `zeVv`, `z02A`, `gVX8` | |
| Token webhook Bitrix, usuário **9208** | `ZRna` («Alerta Cookie Expirado») | |
| Token webhook Bitrix, usuário **1654** | arquivado `3DdG` | |
| Token webhook Bitrix, usuário **25466** | arquivado `8HU3` (dentro de JSON) | |
| Token webhook Bitrix, usuário **26164** | arquivado `1r5d` | |
| **Chave service_role do Supabase da VPS** (`supabase.atomicabr.com.br`) | `7BTh`, `EZPx`, `3YT3`, `bpRA`, `fJ84`, `ZRna` (ativo); arquivados `9ItW`, `GUrT` | acesso total ao banco da VPS |
| **Chave + segredo da Lalamove (produção)** | `Ij0a` (ativo); arquivados `uxC8`, `zeVv`, `gVX8` | a mesma chave está em 9 fluxos, 6 ativos (conferido por impressão digital, sem copiar) |
| Chave de acesso **SPOT** nº 1 | `sZio` (na URL) | mesma de `Solicitar Pedido SPOT` e `Atualizar Status Pedidos SPOT` (ativos) |
| Chave de acesso **SPOT** nº 2 | arquivados `88kt`, `fssN`, `XHgs` | |
| Token **XBZ** (conta 36.835.552/0001-67) | `cOU4` (cabeçalho) | |
| Token **XBZ** (conta 24.028.460/0001-96) | arquivado `yFC8` (URL) | |
| Token Bearer do **Cérebro** (`claude-cerebro-mcp`) | `PVjT` (2 nós) | |
| Credenciais **Banco Inter** (produção e sandbox) + chave PIX de destino | arquivado `Csrh` | produção incluída |
| Credencial **Celcoin** sandbox | arquivado `mu4a` | |
| Chave **CNPJá** | arquivado `1r5d` | |

## 6. Fluxos mortos, duplicados ou de teste (listar, não apagar)

- **Ligado e morto:** `cleanup-evo-bkp-20260816` (missão cumprida em 16/08; roda todo dia à toa).
- **Ligado e falhando:** `cerebro-daily-digest` (erro em 05/12 e 06/12).
- **Desligados com data passada (campanhas encerradas):** os 9 "Campeonato" — guardam as regras; não apagar até o Champions assumir (DD-55).
- **Duplicados arquivados de fluxos ativos:** `Cancela Order LOG` (= `Cancelar Corrida Lalamove`), `Change Driver LOG` (≈ `Trocar Motorista`), `Taxa de Urgencia` arquivado (≈ o ativo), `Enviar Fatura SPA` ×2 (`mBMN`, `RH2I`), `SPOT - Automation Final [BACKUP]`, `SPOT - Atualiza Estoque teste`.
- **Testes/vazios:** `celcoin`, `credenciais`, `My workflow 9/16/17/18/19/20/24`, `testando cron`, `OC Sync - Fluxo 2 - UPDATE`, `🏷️ SKUs Metal → Bitrix24`, `Lalamove Webhook - Produção`, `Listar itens - SPA | LALAMOVE LOG`, `Valida Chave Pix`, `QA Imagens → WhatsApp Alert` (número nunca configurado), `Integração Bitrix24 - Banco Inter` (teste, mas consultava saldo em produção).
- **Nó perigoso registrado:** «Criar Produto4» em `SPOT - Automation Final [BACKUP]` apaga quase toda a `supplier_products_raw` se alguém o ligar.

## 7. Conferência de cobertura — id → relatório que cobre (305 fluxos)

Método: lista completa paginada (`n8n_list_workflows`, `limit` 25, 13 páginas → **305 fluxos: 137 ativos, 117 desligados, 51 arquivados**), ordenada por nome (sem acento/maiúscula/símbolo); para cada id, busca exata do id em `N8N-N1.md`, `N8N-N2.md`, `N8N-N3.md`, `N8N-N4.md` e neste `N8N-N5.md`. Antes do N5 (e do N4) havia **35 ids sem nenhum relatório** (14 da lista do pedido, 20 arquivados e `cleanup-evo-bkp-20260816`).

| Pos | id | nome | estado | relatório(s) |
|---|---|---|---|---|
| 1 | `AM9DfoP5IiZVWw3c` | [1.1] CP - Verifica se tem todas informacoes | ativo | N1 |
| 2 | `z5G4DSjxjlul4tXU` | [1.1] Fluxo buscador - processa conversa | ativo | N1 |
| 3 | `VbWHMhZzVud5LfjH` | [1] Financeiro - recebe ordem | ativo | N1 |
| 4 | `YGCOrB4cOEZH1iSc` | [1] Fluxo Buscador - identifica nomes | desligado | N1 |
| 5 | `m22Y5xYFtfVw3RWM` | [1] Fluxo Buscador - identifica nomes copy | desligado | N1 |
| 6 | `BZ4Vty0a6podtFnG` | [2] Fluxo Buscador - registra | ativo | N1 |
| 7 | `RVR1OprHeJ6pEZfx` | [3.1] Worker - Acha empresa com mesmo nome | ativo | N1 |
| 8 | `v3VchtT92n1UZ2Kq` | [3] Financeiro - Gerador de comprovante | ativo | N1 |
| 9 | `eL8YlBVX6Ws8dTMe` | [3] Fluxo Buscador - Cadastra cliente e empresa | ativo | N1 |
| 10 | `aYwJSYeSQ9a9ZQgi` | Acompanhar-Entrega-Rodonaves | ativo | N1 |
| 11 | `DqwSNx1R622y1FZ0` | Adiciona Fornecedores por Produto | ativo | N1 |
| 12 | `7RmmgYzS3Fe9aEkp` | Adicionar Dados da Empresa no Negocio | ativo | N1 |
| 13 | `sFP0Yn6DfeW2EeeW` | Adicionar Novo Fornecedor Bitrix24 | arquivado | N1 |
| 14 | `Y4K7cmj8WpYwrbU4` | Adicionar Novo Fornecedor Bitrix24 | desligado | N1 |
| 15 | `DlWfw2mHJ7jNDYdl` | Adicionar novo item - SPA \| LALAMOVE LOG | arquivado | N1 |
| 16 | `pT2gShSexJ5D4Vkl` | Agrupar Pedidos Expedição Saida | ativo | N1 |
| 17 | `q1RdAG1wkceqhPoO` | Agrupar Pedidos Lalamove - Bitrix24 | ativo | N1 |
| 18 | `yxLVtJ9PLbfAzoqA` | AI-ENRICH-PRODUCTS-DEEPSEEK | desligado | N1 |
| 19 | `rSUmKdWlPU8BOLdI` | AI-ENRICH-PRODUCTS-DEEPSEEK-V2 | desligado | N1 |
| 20 | `styVofru022z2trw` | 🚨 Alertas - Entregas Paradas → Bitrix24 | ativo | N1 |
| 21 | `zGeN8hVJNkPmCvcfXunuk` | 🗑️ Apagar TODOS os Produtos - Bitrix24 | desligado | N1 |
| 22 | `QH9uX8w6tLtvh3EJ` | Aprovação de Pedidos - Sync Automático | ativo | N1 |
| 23 | `_iw8EQazTNKLHedNZbmtG` | Aprovação Peça Piloto Grupo Bitrix | ativo | N1 |
| 24 | `OD4LE8B3ED9HBBzZ` | Armazena id de arquivos da pasta | desligado | N1 |
| 25 | `hqlpRaj8pIa19jjA` | Artes - Fechamento Concluído → Bitrix24 | ativo | N1 |
| 26 | `SQM4YFnQijR9e8W4` | Artes - Notificar Bitrix24 Novo Pedido | ativo | N1 |
| 27 | `5e5de815-0eed-49af-b3e4-b26e5a5268db` | ASIA - ATUALIZAÇÃO ESTOQUE + PREÇO | desligado | N1 |
| 28 | `mG0X1FPmDMBXfrQK` | ASIA - GESTÃO DE PRODUTOS | desligado | N1 |
| 29 | `8bI0GdtoKJMFIPsh` | ASIA - IMPORTAR IMAGENS + VÍDEOS | ativo | N1 |
| 30 | `H6VYhi77j18JGNOA` | ativa workflow pra buscador de conversas | arquivado | N1 |
| 31 | `X1vDU4kUbREb1iuf` | Atualiza Bitrix - XBZ - Atualiza estoque e preço | desligado | N1 |
| 32 | `0uonVD1GxhOljtpI` | Atualização Dados Item - SPA \| LALAMOVE LOG | arquivado | N1 |
| 33 | `Ox7AHtvldzDR9qbG` | Atualização Histórico Carteira Comercial | arquivado | N1 |
| 34 | `zfnFMxHadmaVbTyU` | 🔄 Atualizar Dados Empresas CNPJJá — Singu | desligado | N1 |
| 35 | `S4nGkUgm2RmaYHSg` | Atualizar Dados Fornecedor Bitrix24 | desligado | N1 |
| 36 | `AVbpizeRsocL6q8I` | Atualiza registro Bitrix com imagem | ativo | N1 |
| 37 | `T7FXbu7BCmG227BS` | Atualizar Status Pedidos SPOT | ativo | N1 |
| 38 | `Z9D3jFTLu1JFVGYd` | Atualiza status Lalamove | arquivado | N1 |
| 39 | `xL3Yw53TIIptMJfO` | Atualiza tabela de IDs - Bitrix <=> Fornecedores | desligado | N1 |
| 40 | `jyavCTGYmtdfmKmf` | Atualiza Tracking Painel | ativo | N1 |
| 41 | `sSgAkj82Zi5wJMOz` | Auditoria Financeiro Planilhas vs Banco | arquivado | N1 |
| 42 | `rWMIeRqmTnhMOgXy` | Automação Bitrix - busca transportadorasCopia | arquivado | N1 |
| 43 | `0ZBzxclsifUm69hD` | Automação bitrix/planilhas - fornecedores | ativo | N1 |
| 44 | `dDJ3DFOIjE0ClNkz` | Automatização CNPJá - EMPRESAS(CLIENTES) | ativo | N1 |
| 45 | `xCQes9xfiBZLImJ3` | Automatização CNPJá - FORNECEDORES | ativo | N1 |
| 46 | `B0aOeyf5oiHgensh` | Automatização CNPJá - TRANSPORTADORA | ativo | N1 |
| 47 | `3jlQlyxocmFmWBi1` | Automatização de CNPJ | desligado | N1 |
| 48 | `5Yms4QxVqUPpLrk6` | Backup - Workflows | ativo | N1 |
| 49 | `zMQv0mrlu7PfNazl` | Baixa Pagamento - Comprovante | ativo | N1 |
| 50 | `LqL5DxG7UCW3OK-CwMIt6` | Bitrix24 - Agendamento Mudança de Etapa (SILK TÊXTIL) | arquivado | N1 |
| 51 | `MFVqHBUakZLVIUpQ` | **Bitrix24 - Envio WhatsApp via EvolutionAPI | arquivado | N1 |
| 52 | `yQmA6i7qcfEdeu9g` | Bitrix24 - Excluir Fornecedores | desligado | N1 |
| 53 | `pwPeCScrNlCYkXIw` | Bitrix - Asia - Atualiza estoque e preço | desligado | N1 |
| 54 | `JnYp0hdEwXkkKCD5` | Bitrix - Atualiza estoque e preço | desligado | N1 |
| 55 | `2tAq1PZAzNMbOAa5` | Bitrix - Atualizar cor no campo de seleção | desligado | N1 |
| 56 | `ScwDNrC7pc0JsXBw` | Bitrix - Cadastra Novos Items | desligado | N1 |
| 57 | `t0Dt1VySFA20yUeE` | Bitrix - Criar tarefas | desligado | N1 |
| 58 | `W7EqpQm5YSRYA2Sa` | Bitrix - Inserir cores no campo de seleção | desligado | N1 |
| 59 | `bGjpLk9kxjkiRNtp` | Bitrix - SOMARCAS - Atualiza estoque e preço | desligado | N1 |
| 60 | `99NltupQAXv8ni5o` | Bling OAuth — Reautorizar Conta | ativo | N1 |
| 61 | `bsR7Qy3BDnEfMaAd` | Bolao da Semana | desligado | N1 |
| 62 | `AF2NqUjlTkry0Gab` | Bolao Diario | desligado | N1 |
| 63 | `aS1ktyFcEeyjuX1B` | BOLÃO DIÁRIO - Bitrix24 Enquete | arquivado | N1 |
| 64 | `b2i9P1aQnqgg40Ic` | Bolao Diario SerieB | desligado | N1 |
| 65 | `UvZftuvR8nr5zjDI` | ⚡ Bootstrap Alert — wpp2 Recreate Detector | ativo | N1 |
| 66 | `YUtadE7XrbEFIYF9` | Bot Financeiro - Lia | ativo | N1 |
| 67 | `FEhSRaUtRJtqIK7Z` | Bot Vales Colaboradores | arquivado | N1 |
| 68 | `h6k3t9tcXuiOoV9B` | Busca dados cadastrais | ativo | N1 |
| 69 | `ifHhkfq7r2h6kfEE` | Busca dados cadastrais | desligado | N1 |
| 70 | `khB3rHpYOWL8ghud` | Busca dados cadastrais | arquivado | N1 |
| 71 | `QIvPfVjCys3mDHDr` | Busca Dados Fornecedor Bitrix24 | desligado | N1 |
| 72 | `wq5OfAHtPSefZncx` | Buscar Campos no Bitrix24 | desligado | N1 |
| 73 | `4wuagljlBfReWe1T` | Buscar dados item - SPA\| LALAMOVE LOG | arquivado | N1 |
| 74 | `lLzyYXFO73fcRcS4` | Buscar Empresa Endereço Entrega Diferente | ativo | N1 |
| 75 | `JoSKIpKNFDt2uGwc` | Buscar Endereço Bitrix24 | arquivado | N1 |
| 76 | `ERfhZM2TwUTqSMus` | Buscar Fornecedores Compras Gravação | ativo | N1 |
| 77 | `MqfcMjdHhMfkabOE` | Buscar Fornecedores COT Gravação | ativo | N1 |
| 78 | `tk0rw7hljTkbBb8B` | Buscar NF Bling para Cotações (Brasil Marcas) - a cada 30min | desligado | N1 |
| 79 | `054ml58YIAUo2Yx1` | Buscar Transportadoras \| COTAÇÃO TRANSPORTE | ativo | N1 |
| 80 | `vSLYV7myz1IwBTrb` | Buscar Transportadoras \| Planejamento LOG | ativo | N1 |
| 81 | `jWQt71CghmHdgP8t` | Buscar última Atualização | ativo | N1 |
| 82 | `6tTxNL74jnA6pxZD` | 🏢 Cadastrar Empresas via CNPJ Já | desligado | N1 |
| 83 | `mdlSuk4j2v66JQ1u` | CALC - Ano Consolidado | ativo | N1 |
| 84 | `L5J1K3wh4f0OgfPD` | calcular_parcelas_receberbd | ativo | N1 |
| 85 | `C4cDOJa4GfUFw0oz` | CALC - Vendas Mensais | ativo | N1,N3,N4 |
| 86 | `B5ugdCvEJ1pyKAEO` | Campeonato 100 + 100 | desligado | N1,N4 |
| 87 | `7BThdovpgyFQ3eUA` | 🏆 Campeonato 50k / Empresa ativadas - Resultado Final | desligado | N5 |
| 88 | `6lF8qFdewBUvvrU2` | 🚀 Campeonato - Diario | desligado | N5 |
| 89 | `EZPxYblUFJn1NuwX` | 📊 Campeonato Diario | desligado | N5 |
| 90 | `bMOBmMr3ZPVSppEs` | 🚀 Campeonato - Diario Final de Mes | desligado | N5 |
| 91 | `F31cUA9OOvch7jdD` | 🚀 Campeonato - Diario SerieB | desligado | N5 |
| 92 | `3YT3jlBrTOyO4gbz` | 📊 Campeonato - Ranking Ao Vivo | desligado | N5 |
| 93 | `bpRAT91GP3NWJY3j` | 🏆 Campeonato - Resultado Final | desligado | N5 |
| 94 | `lLMuG710BrXi12tm` | Campeonato - Semanal | desligado | N5 |
| 95 | `fJ84RXmAA03XaYqf` | 📊 Campeonato - SerieB | desligado | N5 |
| 96 | `uxC8cC4WWbJY0eHL` | Cancela Order LOG | arquivado | N5 |
| 97 | `Ij0aineZTF3Yg7zQ` | Cancelar Corrida Lalamove | ativo | N5 |
| 98 | `sZioc7vi6y9h7Sg2` | Cancelar Pedido SPOT | ativo | N5 |
| 99 | `cOU48PCeRzLBNlEl` | Cancelar Pedido XBZ via Bitrix24 | ativo | N5 |
| 100 | `ZRnakqmCSpGub7Wu` | Captação de lead - Linkedin | ativo | N5 |
| 101 | `mu4akE4IEJuRCjf2` | celcoin | arquivado | N5 |
| 102 | `PVjTjzvFcdxFCl46` | cerebro-daily-digest | ativo | N5 |
| 103 | `cerebro-pend-bx01` | cerebro-pendencias-bitrix | ativo | N2 |
| 104 | `mO5G9fHuMV13l5M9` | cerebro-revisao-semanal | ativo | N2 |
| 105 | `zeVvsxdLCivhWLZx` | Change Driver LOG | arquivado | N5 |
| 106 | `MzNGsMuqC1iazuhH` | ChatBot Joaquim com IA e Bitrix24 | ativo | N2 |
| 107 | `YYJq1ecyXYZ7UCXa` | Classificar Grupo Produto - SPA ITEM NEGOCIO | ativo | N2 |
| 108 | `cleanup-evo-bkp-20260816` | Cleanup Backups EVO-N8N Fix 20260816 | ativo | N5 |
| 109 | `4GjuJTwl10M1oT9W` | Comparação Planilha Sicoob com Banco Singu | desligado | N2 |
| 110 | `P6gdryULwG6tOzVS` | Comparação Planilha Sicredi com Banco Singu | desligado | N2 |
| 111 | `GnoTk77W9XAU6qW0` | Conciliação Bancária | ativo | N2 |
| 112 | `y19jhkYrxnRmjLgK` | Cooperativas — Relatório Hierárquico (Singu) | desligado | N2 |
| 113 | `lLI5ZgwntfyjVy8w` | Cotação Automatica LOG | ativo | N2 |
| 114 | `haS2HuCPZZY23ASK` | Cotação Automatica Planejamento LOG | desligado | N2 |
| 115 | `k2ffNANXUFW2ZeD5` | Cotação Lalamove ==> Painel de Compras | ativo | N2 |
| 116 | `v8zVLnv7VD0ZWxWX` | credenciais | arquivado | N5 |
| 117 | `3DdG6GyWNxDsZljU` | Criação de tarefas p/ fechamento | arquivado | N5 |
| 118 | `cwJP4r31a7wbkBBn` | Cria Cotação LOG - Lalamove | ativo | N2 |
| 119 | `OQA0C5w3h1GhR20Q` | Cria Order dentro do Lalamove LOG - Lalamove | ativo | N2 |
| 120 | `INntZCn7dGpm9UR4` | Criar Abas Mensais - Planilhas Comerciais | ativo | N2 |
| 121 | `1dfoAAhXzn0iYR8F` | Criar Ordem no Lalamove | desligado | N2 |
| 122 | `zyJspvR9Spjt77Wx` | Criar SPA COT COMERCIAL GRAVAÇÃO | ativo | N2 |
| 123 | `jeVyfAyBtBECWEp5` | Criar SPA COT COMPRAS GRAVAÇÃO | ativo | N2 |
| 124 | `asqVTdQraBBryDwB` | Criar SPA Orçamento Comercial | ativo | N2 |
| 125 | `cOJb7XtgZkSVG4Jx` | Criar SPAs por Fornecedor | ativo | N2 |
| 126 | `l2S4SQQeATcRi9Be` | Criar SPAs por Transportadoras | ativo | N2 |
| 127 | `Y62smYPd3SrEFCCD` | Criar SPAs por Transportadoras\|PlanejamentoLOG | arquivado | N5 |
| 128 | `z02Ag4YAzW3ZvW5T` | Cria SPA Orders - Lalamove | arquivado | N5 |
| 129 | `T47r3GqOByd8Q9FI` | Cronograma Manuseio | desligado | N2 |
| 130 | `26ucuCR3U4wc5rJ8` | debug-lalamove-get-order | desligado | N2 |
| 131 | `nMY4idTy2bUvMhVr` | Deleta produtos | desligado | N2 |
| 132 | `QLlbCuGecYkYzOhI` | 🛡️ Deploy Guardian — we-dream-big (Produção) | desligado | N2 |
| 133 | `OdDPE7XVvdPlgKYG` | [DESATIVADO] Busca conversas | desligado | N2 |
| 134 | `5TJn0I3iEmTITjWV` | Descobrir NCM via Gemini | ativo | N2 |
| 135 | `k8C4mVxmd2M9R0UP` | Distribuição Produtos por Filial | ativo | N2 |
| 136 | `lHZJ8yXpJRn7c50f` | Editar Quantidade Filial - Devolução para Matriz | ativo | N2 |
| 137 | `qzY4GNzfVbex68bq` | 📄 Emissão NF Simples Remessa → Bitrix24 | ativo | N2 |
| 138 | `fAVtR9YO6Z5wwRrS` | Encerrar Bolão Diario | desligado | N2 |
| 139 | `ouuSavJb3EsHksMB` | Encerrar Bolão Semanal | desligado | N2 |
| 140 | `9HIxv9eyqnSrja6T` | Encerrar Bolão SerieB | desligado | N2 |
| 141 | `mErg0l1gNizezGKq` | enc-motorista-lalamove | ativo | N2 |
| 142 | `hrRVaHIzz4dwABqQ` | Enquete Diaria | desligado | N2 |
| 143 | `lr8hC6cOBArOULXW` | Enquete Diaria SerieB | desligado | N2 |
| 144 | `RDRHi30bYq9oYg9E` | Enquete Semanal | desligado | N2 |
| 145 | `TXIGuW7DTNVaP0MA` | Enriquecer Empresas - Site e Redes Sociais (Firecrawl) | desligado | N2 |
| 146 | `uv2Sd90sJdhZAMed` | ✅ Entrega Confirmada → Bitrix24 | ativo | N2 |
| 147 | `8fwUZdsHk8iH86fs` | Envia Filial para Planejamento LOG | ativo | N2 |
| 148 | `x0WywTTzsjf7vxauu14Z1` | Enviar Comprovante de Pagamento Fornecedor | ativo | N2 |
| 149 | `aS2T2eb3Gl_GqKdUqQgAX` | Enviar Comprovante de Pagamento Ordem Compras | ativo | N2 |
| 150 | `EO6uwgeONdOJZ5zf` | Enviar Dados de Entrega - Pos Vendas | ativo | N2 |
| 151 | `mBMNnJwiHW5s3ANS` | Enviar Fatura SPA | arquivado | N5 |
| 152 | `RH2ITiOOVv00CU14` | Enviar Fatura SPA | arquivado | N5 |
| 153 | `o5oUpgMhgc9QOoOzkzvIt` | Enviar Mensagem Cotação LOG | ativo | N2 |
| 154 | `huIFDMj81oH0FcoS4ctyV` | Enviar Mensagem COT Fornecedor Compras | ativo | N2 |
| 155 | `p6a0wdS8vA78KvBb8lLEB` | Enviar Mensagem COT Fornecedor Gravação | ativo | N2 |
| 156 | `TmqT0yI0Tn04_siQgkFQ_` | Enviar Mensagem Ordem de Compras Fornecedor | ativo | N2 |
| 157 | `63wG2IY2KdYAdJdZ` | Enviar Mensagem Planejamento LOG | ativo | N2 |
| 158 | `XtYglvu8YPmJ5Dho` | Evolution DB - Cleanup Diário Automático | desligado | N2 |
| 159 | `085vARBUIhnJn9nn` | Extrair fornecedores - instagram | desligado | N2 |
| 160 | `1RARiRWU7jgi7tcp` | Extrair - Transportadoras | ativo | N2 |
| 161 | `Fw62XeGQVdnEE5Sp` | 🏁 Fechamento da Semana - Bolão de Vendas | desligado | N2 |
| 162 | `6tELLoj7nJ8NqKjH` | [Financeiro] Importar Planilhas → vendas_unificadas + parcelas | arquivado | N5 |
| 163 | `8BNE86U9aEWVZRYK` | Fluxo - CNPJ  - Escavador | ativo | N2 |
| 164 | `i9dS4K0KFd9MWj2g` | Fluxo - DIrectdata | desligado | N2 |
| 165 | `vP4nTiJtvS7yCrPG` | Fluxo - Escavador - Fornecedor | ativo | N2 |
| 166 | `Cqi3FYJjBOSLTnA5` | Fluxo RH - Escavador | ativo | N2 |
| 167 | `i4415XhbD1yFXZpb` | Gerador de Etiquetas PDF - Corrigido | desligado | N2 |
| 168 | `6CSdzNkvBzbej7xd` | GIFTS-STORE → Bitrix24 \| Orçamento + Gravação | ativo | N2 |
| 169 | `MfaX5Lfgl22cKY7M` | Google Drive para Boletos Bitrix24 v2 | desligado | N2 |
| 170 | `67dWSoWEPUGTX5mA` | Graph Sync — Dispatcher | desligado | N2,N4 |
| 171 | `MsApP0iJjEe7zEbr` | Graph Sync — GitHub Webhook | desligado | N2,N3,N4 |
| 172 | `qWH83goQCASyCXJW` | Graph Sync — Heartbeat Monitor | ativo | N2,N3 |
| 173 | `9ItWH1gQZ873RQao` | Health Guard → WhatsApp Alert | arquivado | N3,N5 |
| 174 | `SMnuQ01hl3WyG3bf` | HTTPS [importantes] | desligado | N2,N3 |
| 175 | `KUt5IKW1On1fRcp1` | Infra Health Guard → WhatsApp Alert v2 | ativo | N2,N3 |
| 176 | `VFUpORfuMJ9JrFGD` | ING-ASIA-CATALOG | ativo | N2,N3 |
| 177 | `bhoevJqxei1DsqGN` | ING-SPOT-SUPPLEMENTS | arquivado | N3,N5 |
| 178 | `PDEyzpAkA617YF2c` | Inserir Vendas no Banco + Update | ativo | N2,N3 |
| 179 | `Csrhobs8yljqxKBo` | Integração Bitrix24 - Banco Inter | arquivado | N3,N5 |
| 180 | `WKC0KViNvm9RCwc2` | Integração Bitrix24 com API de 2 Fornecedores | ativo | N2,N3 |
| 181 | `VWrj0U4IzN5X9gAd` | Integração Dropbox | desligado | N2,N3 |
| 182 | `TI1uvqVI1uRAKrMu` | KITS - ENRIQUECER DIMENSOES DIARIO | desligado | N2,N3 |
| 183 | `TmhRE2bMU3iEeVlD` | Lalamove LOG - Atualização Status Entregas | ativo | N2,N3 |
| 184 | `WAFuB3584PswYNvs` | Lalamove Webhook - Produção | arquivado | N3,N5 |
| 185 | `0lT7o21N5DIOwBG6` | Listar Fornecedores Bitrix24 | desligado | N2,N3 |
| 186 | `8HU3ogedEkhFcCLF` | Listar itens - SPA \| LALAMOVE LOG | arquivado | N3,N5 |
| 187 | `okL0T8PgxeyFOnUn` | 🚚 LLM-F01 — Cotação Lalamove | desligado | N2,N3 |
| 188 | `ToXinkm39hBH816c` | Lusha Company Lookalikes - Prospecção Automática | desligado | N2,N3 |
| 189 | `CRQUvluvNo6GxnUy` | mantem bitrix atualizado | desligado | N2,N3 |
| 190 | `NQm8irYvlblI8jgS` | Mensagem Rodizio de Clientes Anual | desligado | N2,N3 |
| 191 | `1r5dJ15brCNYz5mn` | My workflow 16 | arquivado | N3,N5 |
| 192 | `XAXfSNnEqpVsUMNe` | My workflow 17 | arquivado | N3,N5 |
| 193 | `uMuA4usgxvWiZzEJ` | My workflow 18 | arquivado | N3,N5 |
| 194 | `fWSK46Xccr4w5BKHvHpmU` | My workflow 19 | arquivado | N3,N5 |
| 195 | `s4Rn5Rf2GOvapAKM` | My workflow 20 | arquivado | N3,N5 |
| 196 | `6Mhcc1306Sv0HZL4` | My workflow 24 | arquivado | N3,N5 |
| 197 | `wT7IbESouyqwc7vz` | My workflow 9 | arquivado | N3,N5 |
| 198 | `TVBNj3IFZPMa8aEj` | NFe Bling | ativo | N2,N3 |
| 199 | `BOvTngw6bu8QKwyG` | Nfe Bling - Endereço Diferente | ativo | N2,N3 |
| 200 | `u0oL20xK1jbeBmzC` | Nfe Cancelamento | arquivado | N3,N5 |
| 201 | `HbmikHJB2p32AX9E` | NFe Financeiro - Reemissão | ativo | N2,N3 |
| 202 | `a4a4eXQ7A8Tpq9Zs` | Normalizador - Endereço, Telefone e E-mail | desligado | N2,N3 |
| 203 | `kfNhnBZZ50ITnlqk` | Nota Fiscal \| Painel Financeiro | ativo | N2,N3 |
| 204 | `Vk5Sr6xyJBE8GFkL` | notificação-emitir-nf | desligado | N2,N3 |
| 205 | `JGqBzpWVUTlBP3Eb` | notificação-entregas-semanais | desligado | N2,N3 |
| 206 | `qoDmKHa9pZaSVTOB` | notificação-lanche | desligado | N2,N3 |
| 207 | `nB1lu9RhLzCUJIwz` | notificação-material-aguardando-compra | desligado | N2,N3 |
| 208 | `ftBej5v9VhQDOrjp` | notificacao-pagamento-realizado | desligado | N2,N3 |
| 209 | `eG37xUlEzKsmemnN` | notificação-parcelas-vencidas | desligado | N2,N3 |
| 210 | `LkuB8TcE2shKkaZf` | notificação-quantidade-faltante | desligado | N3 |
| 211 | `0j32OPBExhsDnA5d` | notificação-recebimentos-semanais | desligado | N3 |
| 212 | `XRQW5BtX7mCDEjZN` | notificacao-solicitar-pagamentos | desligado | N3 |
| 213 | `srPSiM9JF7UFKWa3` | [OBSOLETO] Atualiza Bitrix | desligado | N3 |
| 214 | `yxQ5ISV1LNuP4sNS` | OC Sync - Fluxo 2 - UPDATE | arquivado | N3,N5 |
| 215 | `4yICyTR01oWCAc9Y` | Orçamento Comercial | ativo | N3 |
| 216 | `O9ZOSlPDiMrgPTxn` | Painel Cotação Sync | ativo | N3 |
| 217 | `fmqK2n1znqhNNSSp` | Parabenizar Vendedor Cliente Ativado ou Recuperado | desligado | N3 |
| 218 | `e3AW8YXwkxCZ4zQY` | PG14-PGSS-Semanal-vs-Baseline | ativo | N3 |
| 219 | `zIIqqtHdpeU17O9q` | PIX - Validacao | ativo | N3 |
| 220 | `ycViXARI9mjkhMIZ` | privilege-monitor-n8n-app | ativo | N3 |
| 221 | `vKf5qmSq4YkU6mH9` | Probe login QA Visual — Zapp Web V2 | desligado | N3 |
| 222 | `FmKbqDhnWGWNusrQ` | Processa dados - Linkedin | ativo | N3,N5 |
| 223 | `iwKxZtGhSkn3bsCR` | Processa dados transportadoras | ativo | N2,N3 |
| 224 | `2suix2f2syy14l5K` | Proposta Comercial PDF | ativo | N3 |
| 225 | `DebKpc40cZZawYJT` | Prospecção B2B - Principal | desligado | N3 |
| 226 | `rfpRcrI7ttaikSxb` | Prospecção B2B - Sub-Workflow Perfis | ativo | N3 |
| 227 | `GUrT80mZiC6d4dRD` | QA Imagens → WhatsApp Alert | arquivado | N3,N5 |
| 228 | `yAWR9a1Oqqi0oKVp` | QA Imagens → WhatsApp Alert v2 | ativo | N3 |
| 229 | `vkRITWzEp6cWAGuY` | QR Alert — wpp2 reconexao automatica | ativo | N3 |
| 230 | `iafsX9tKDHSHIFty` | Ranking de Transportadoras | ativo | N3 |
| 231 | `obdC0ZAnzCyVTtrS` | Ranking Fechamento mês semana Mil | desligado | N3 |
| 232 | `HDlNeOQoV2Es1jmq` | Ranking   Final de Mes | desligado | N3 |
| 233 | `BnKuA1neyYErZoPv` | Reconciliação Vendas 2025-2026 (Planilha x Banco) | arquivado | N3,N5 |
| 234 | `tRym4qWqUTRcFuA1` | Refesh Cookie Lusha | ativo | N3 |
| 235 | `9tGeALbbS0LxNMBk` | Refresh Token Bling | ativo | N3 |
| 236 | `d4VGpGk0U9qPde3m` | Repescagem fornecedores não encontrados | desligado | N3 |
| 237 | `FSWHWFqpjZpgnkho` | Responde Mensagem ChatBot Joaquim | desligado | N3,N4 |
| 238 | `CB7EBfEs9jOWVFtx` | Resultado Final 18 horas | desligado | N3,N4 |
| 239 | `5Zl1XVBs6DUhD7Jb` | Resultado Final Bolao | desligado | N3,N4 |
| 240 | `E43RsmD1ar10Brdg` | Resumo Diario Executivo | ativo | N3,N4 |
| 241 | `PnyehmCqCdEyRuWS` | ⚠️ Risco de Atraso → Bitrix24 | ativo | N3,N4 |
| 242 | `HLPy1J1MZCaC3gDy` | Rodizio de Cliente | ativo | N3,N4 |
| 243 | `klEJedpXaQsBqVil` | SemiWoker - contatos_history | ativo | N3,N4 |
| 244 | `dfULpkfrHccnAcIr` | SemiWoker - extracao de contatos | desligado | N3,N4 |
| 245 | `rzxZQEJAd4jza9vo` | Semiworker - Cadastra empresas da nfe | ativo | N3,N4 |
| 246 | `X321DVl9iOc72YxW` | 🛡️ SENTINELA | ativo | N3,N4 |
| 247 | `V3kmX2xxOtV6FO0m` | Sentinela - Alerta Diretoria (Bitrix24) | desligado | N3,N4 |
| 248 | `u1MoxDqbIimUgxzN` | Sincronizar Data Limite de Despacho entre SPA | ativo | N3,N4 |
| 249 | `6RfQ7bueUChJ4x81` | Sincronizar Nome CRM Bitrix → Singu | desligado | N3,N4 |
| 250 | `VESO9fdjWSCBmPy7` | Sincronizar Status Pedidos XBZ → Bitrix24 | desligado | N3,N4 |
| 251 | `9Xdmjgz49yVWGBlq` | 🏷️ SKUs Metal → Bitrix24 (Variantes) | arquivado | N4,N5 |
| 252 | `bpe6eGB5Yu0XvlDs` | Solicitar Pedido SPOT | ativo | N3,N4 |
| 253 | `wvjTscMEAeP0pHdZ` | Solicitar Pedido XBZ via Bitrix24 | ativo | N3,N4 |
| 254 | `6rLiyPPDKrqYqCxu` | SÓ MARCAS - ATUALIZAÇÃO ESTOQUE + PREÇO | desligado | N3,N4 |
| 255 | `GxHE7tqSpgO0Yi33` | SÓ MARCAS - GESTÃO DE PRODUTOS | ativo | N3,N4 |
| 256 | `AycxjHM386INNvIB` | SÓ MARCAS - IMAGENS → CLOUDFLARE | ativo | N3,N4 |
| 257 | `xOzV2EOv3uJUgKyJ` | SPOT - ATUALIZAÇÃO ESTOQUE | desligado | N3,N4 |
| 258 | `8Cjg3eY2neYBH4Yb` | SPOT - ATUALIZAÇÃO PREÇOS | ativo | N3,N4 |
| 259 | `88ktOZEvWZiDLw7b` | SPOT - Atualiza Estoque | arquivado | N4,N5 |
| 260 | `fssNdowvlZ6QTYxv` | SPOT - Atualiza Estoque teste | arquivado | N4,N5 |
| 261 | `XHgsNFM8u83RB2Cc` | SPOT - Automation Final [BACKUP] | arquivado | N4,N5 |
| 262 | `2PvnD15sj7AhsOgB` | SPOT - GESTÃO DE PEDIDOS | desligado | N3,N4 |
| 263 | `1uKqFK3xbAWf8ycU` | SPOT - GESTÃO DE PERSONALIZAÇÃO | ativo | N3,N4 |
| 264 | `AF0p45RVqCQZvGTC` | SPOT - GESTÃO DE PRODUTOS | desligado | N3,N4 |
| 265 | `QZRw79pFFf4oIjeY` | SPOT - IMAGENS → CLOUDFLARE | ativo | N3,N4 |
| 266 | `yzbrG1yYzPGyAsEMrDU2p` | SPOT - VERIFICA CATEGORIA | arquivado | N4,N5 |
| 267 | `nXxtYpg9b3ZDJkUj` | SPOT - VÍDEOS VIMEO - STRICKER UE | desligado | N3,N4 |
| 268 | `bi7cqdOxLfoWBdrg` | SUB - Resumo Financeiro Consolidado | arquivado | N4,N5 |
| 269 | `XlB5aPi5yjy7nfV1` | Sync Aprovação → Atualizar Planilhas | ativo | N3,N4 |
| 270 | `HFYoOtPpwOtZJsNR` | Sync Contas a Pagar -> pagamentos_diarios | ativo | N3,N4 |
| 271 | `zjzXYNA8czqGEHp4` | Sync imagens b24 | desligado | N3,N4 |
| 272 | `ioW7QADOTqJ0yTF7` | Sync Parcelas ReceberBD → Supabase | desligado | N3,N4 |
| 273 | `5wtMX4HiIxTrU8Ek` | 🔄 Sync Produtos Supabase → Bitrix24 | desligado | N3,N4 |
| 274 | `gVX89lBUf01o0DXF` | Taxa de Urgencia | arquivado | N4,N5 |
| 275 | `wllVoeYCo2VmiP3i` | Taxa de Urgencia | ativo | N3,N4 |
| 276 | `E11m2OWvPzRTlo9ANU7TV` | testando cron | arquivado | N4,N5 |
| 277 | `vq7M9WkjKETF2v6ek-tXt` | teste | desligado | N3,N4 |
| 278 | `PyRGxpgAOwVRXAwN` | teste drive | desligado | N3,N4 |
| 279 | `vq6JOV3gnPd0FSEJ` | teste sicoob | ativo | N3,N4 |
| 280 | `9MTIr2Pm01ggbxpX` | ⏰  TIC TAC | desligado | N3,N4 |
| 281 | `mqkjNOVmTIY2KWiV` | [TOOL] Cadastro + Atualização Total | desligado | N3,N4 |
| 282 | `5N2O9ixURBtkViHB` | Tracking Painel - 30 Minutos | ativo | N3,N4 |
| 283 | `AB67ZncaJjTJSw2Y` | Transportadora Pre Selecionada | ativo | N3,N4 |
| 284 | `Z1vK1kWNgEZnbhnP` | Trocar Motorista | ativo | N3,N4 |
| 285 | `93pjGYCXhwI3g369` | 🤖 VALE RH - Chatbot Respostas | desligado | N3,N4 |
| 286 | `pmroZNBwExij3HF6` | 📢 VALE RH - Disparo Dia 14 (08h) | ativo | N3,N4 |
| 287 | `dVv9SMcq6cQF0UXv` | ⏰ VALE RH - Lembrete 13h (Pendentes) | ativo | N3,N4 |
| 288 | `TM7PEjxjEB7x0N5A` | ⏰ VALE RH - Lembrete FINAL 17h (Pendentes) | ativo | N3,N4 |
| 289 | `HXSznVUM3oFYY766` | Valida Chave Pix | arquivado | N4,N5 |
| 290 | `7TKqw24E4qDgQjg7` | Warroom Alert Receiver - Evolution DB | desligado | N3,N4 |
| 291 | `rlO4kTg2kGcHDAud` | webhook - asaas | ativo | N3,N4 |
| 292 | `jCkgUxGcuDPOKyEG` | webhook - atualizacoes | ativo | N3,N4 |
| 293 | `hbFk66VdfCqcGp7R` | Worker - Atualiza convesation_db | desligado | N3,N4 |
| 294 | `u3VhHMslQJZkk8pX` | Worker - Busca maior pelo nome cloente | ativo | N1,N3,N4 |
| 295 | `4PXSguIhzBIQ1REo` | Worker - classifica conversa | ativo | N3,N4 |
| 296 | `1B5BXzMg9dDYtBu2` | worker - formata mensagem | ativo | N3,N4 |
| 297 | `SpZvCTsP9yR6ULG3` | XBZ - ATUALIZAÇÃO ESTOQUE + PREÇO | desligado | N3,N4 |
| 298 | `fHFf2KFBKSx8ov7S` | XBZ - GESTÃO DE PRODUTOS | ativo | N3,N4 |
| 299 | `yFC8EWjEaehilt5B` | XBZ - GET Product List | arquivado | N4,N5 |
| 300 | `zGewsy5SyGFjlZZy` | XBZ - IMAGENS → CLOUDFLARE | ativo | N3,N4 |
| 301 | `Bu1K5GpgSn2bStKc` | zapp-health-guard → WhatsApp Alert | ativo | N3,N4 |
| 302 | `2xGCoqegPF67RL9v` | ZAPP Media Downloader | desligado | N3,N4 |
| 303 | `nlgqIGlkWMOby4Yj` | ZAPP - Media Download Worker | desligado | N3,N4 |
| 304 | `kfNDIcAZ3ldGnY5V` | ZAPP Media Queue Health Monitor | desligado | N3,N4 |
| 305 | `sFRtJ9LcyqlLq0xr` | 🔔 Zapp Webb — Alerta Crítico Externo (Bitrix24) | desligado | N3,N4 |

**Resultado:** 305 fluxos; sem relatório: **0**. Combinações: N1: 84, N1,N3,N4: 2, N1,N4: 1, N2: 58, N2,N3: 26, N2,N3,N4: 1, N2,N4: 1, N3: 22, N3,N4: 58, N3,N5: 17, N4,N5: 10, N5: 25.

Obs.: um fluxo citado em mais de um relatório aparece com todos (ex.: os 16 arquivados que o N3 já citava e o N5 releu). Se o `N8N-N4.md` for criado depois, rodar de novo `python3 -I ~/projetos/_tmp/claude/n8n-n5/cobertura.py` (só lê os relatórios e a lista de metadados).
