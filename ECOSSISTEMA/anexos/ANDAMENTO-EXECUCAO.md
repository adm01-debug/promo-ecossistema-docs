# ANEXO — ANDAMENTO DA EXECUÇÃO DO PLANO (06–09/12/2026)

> Versão 1.4 do manual. Retrato conferido com `gh pr view` em **07/12/2026, 05:15 UTC**; as linhas EX-27 a EX-32 e a revisão da EX-24 são de **09/12/2026, 01:40 UTC**. Estado de PR muda rápido: antes de agir, confira de novo.
> Regra de leitura: "mesclada" não prova que a migration foi aplicada em produção; só onde está escrito "aplicada" há prova lida no banco.
> Tabela por cartão: [anexos/PLANO-REPLICACAO-BITRIX.md §0.1](PLANO-REPLICACAO-BITRIX.md). Regras de execução: `fontes/BRIEF-EXECUCAO.md`.

## 1. Resumo para o dono

- **Em produção (mesclado e publicado):** limpeza de 730 dias do Zapp desligada e aplicada (Zapp #3714); módulo comum `promo-tarefas` (#1–#4); Zapp usando a cópia do `promo-tarefas` (RB-007, Zapp #3717); motivo de perda obrigatório no Champions (RB-042, #1081); vale de 30% no DP (#1042).
- **Mesclado, migration ainda não aplicada:** Loggi #708 (RB-092) — mesclada em 07/12 03:06 UTC pela conta `adm01-debug`; o banco de produção ainda não tem as colunas novas (lido em 07/12). A tela não depende delas.
- **Prontas, esperando o dono aprovar o lote (têm migration):** DP #1045 e #1051; Supply #865; Finance #772 e #777; Singu #569; Champions #1083; Estoki #703; Fast #578 e #577; Design #261.
- **Prontas sem migration, esperando o CI:** Gifts #4529 e #4537 — a fila do GitHub Actions do Gifts tinha **mais de 100 execuções na fila e 1 rodando** em 07/12 (provável limite de minutos/gastos da conta; NÃO VERIFICADO — só o dono vê o faturamento).
- **Travado:** commit da assinatura do Supply (`51474787`) está só no disco: o hook pre-push da máquina exige que `scripts/check-promo-tarefas.mjs` esteja no perfil `~/.local/share/repo-maintenance/automation-profiles/Promo_Supply_V2.json`. Sem ele o Finance recusa (401) todo pedido de pagamento do Supply.

## 2. Ordem obrigatória de aplicação (dependências entre PRs)

| Ordem | PR | Por quê |
|---|---|---|
| 1 | promo-tarefas (feito) | Base de tarefas e do kit de eventos copiada para cada sistema |
| 2 | DP #1045 → #1051 | Fonte única de feriados/horas úteis (Champions #1083 lê daqui; sem ela usa seg–sex 08–18 sem feriado) |
| 3 | Finance #777 → #772 | O Finance precisa receber antes de o Supply enviar; #772 depois de #777 (falta a #772 checar "parcela liberada" ao reservar o PIX) |
| 4 | Supply #865 (com o commit `51474787`) | Só depois do segredo compartilhado nos dois lados |
| 5 | Singu #569 | Chave PIX com dono no Singu (DD-120) |
| 6 | Fast #578 → Design #261 | Se a #261 entrar antes, O.S. com técnica nova dá erro no Fast |
| 7 | Fast #577 | Ficha técnica estruturada ligada à O.S. |
| 8 | Champions #1083, Estoki #703, Loggi #708 (aplicar a migration) | Independentes entre si |

## 3. Segredos novos (só os nomes; o valor é do dono)

| Sistema | Nome | Para quê |
|---|---|---|
| Finance | `PROMO_EVENTOS_WEBHOOK_SECRETS` (edge `eventos-inbox`) | Confere a assinatura dos eventos recebidos |
| Supply | `PROMO_EVENTOS_WEBHOOK_SECRET_FINANCE` (mesmo valor do Finance) e `FINANCE_INBOX_URL` | Assinar e endereçar o `pagamento.solicitado` |
| Champions | `CALENDARIO_DP_URL`, `CALENDARIO_DP_SEGREDO`, `CALENDARIO_DP_EMPRESA_ID` | Ler feriados e horas úteis do DP (depois da #1045) |
| DP | `CALENDARIO_API_SECRETS` | Mesmo valor de `CALENDARIO_DP_SEGREDO` |
| Gifts | `QUOTE_SYNC_API_KEY` e `external_seller_map` | Orçamento → Champions (#4529) |

## 4. Descobertas durante a execução (viram cartões ou decisões)

| Código | Onde | O que foi achado | Destino |
|---|---|---|---|
| EX-01 | Supply #865 | O `process-outbox` do Supply enviava sem assinatura; o Finance responde 401 | Corrigido no commit `51474787` (falta o push) |
| EX-02 | Finance #772 | `reservar_pix_fornecedor` não checa se a parcela está liberada; a trava só atua ao marcar "pago" | Cartão novo na branch da #772 ou PR nova, depois da #777 |
| EX-03 | promo-tarefas | Edges sem proteção `import.meta.main` deixam a `eventos-inbox` na lista de pendentes do gate E-160 do Finance | Cartão novo no `promo-tarefas` + novo vendor-sync |
| EX-04 | Champions | Todo orçamento matriculado ganhava cada passo de follow-up em dobro (função + gatilho) | Corrigido na #1083 |
| EX-05 | Champions | No retrato do banco, a regra de status das tarefas de cadência recusa `processing`/`failed` que o processador grava; em produção: NÃO VERIFICADO (conector do Champions V2.1 responde 401) | Ler `cadence_tasks_status_check` em produção quando o conector voltar |
| EX-06 | Champions | O motivo é pedido logo depois de mover para "Perdido"; recarregar a página escapa | Cartão depois das #1007/#1020/#1074 |
| EX-07 | Champions | Rejeição põe a venda em `cancelled` sem `loss_reason` | Levar o motivo à venda (`useQuotes.ts`) |
| EX-08 | Design × Fast | 11 técnicas do seed do Fast não existem no banco de produção | Fast #578 |
| EX-09 | Fast | Digital UV, Adesivo Resinado e Filme de Recorte não têm técnica no Fast | Decisão do dono (nome/id) |
| EX-10 | Fast | Fórmula de cor (Pantone × tinta) pertence à O.S., não à ficha | Cartão depois do RB-080 |
| EX-11 | Loggi | Homologação de transportadora deve chegar do Singu por evento do kit, não com chave de administrador do Singu no Loggi | Cartão Singu → Loggi; enquanto isso toda transportadora nova fica "a validar" |
| EX-12 | Loggi | Tela de envios (`Envios.tsx:398`) ainda lista transportadora não homologada | Cartão: trava também em envio/entrega |
| EX-13 | Design | Migration `20261124111500` grava em tabela criada em `20261125120000` — banco novo quebra | Cartão de ordem das migrations |
| EX-14 | Gifts | `quote_templates.validity_days` e desconto padrão 15% (RN-04) e recálculo de `valid_until` ao aplicar o modelo | Cartão depois da #4537 |
| EX-15 | Repositórios | Alguns clones gravam o autor dos commits como "Copilot App" (config local do git) | Ajustar a config dos clones |
| EX-16 | GitHub Actions | Fila de CI parada nos repositórios privados (Gifts: >100 na fila, 1 rodando) | Dono confere faturamento de Actions |
| EX-17 | Main de 3 sistemas | 12 workflows vermelhos na main (DP 5, Loggi 1, Zapp 6), issues `[falha-main]` | Investigar antes da próxima onda |
| EX-18 | Finance #772 | Mesclada em 07/12 12:58 UTC (antes da #777, fora da ordem da §2), mas a migration `20261213100000_trava_pix_fornecedor_alcada` **não foi aplicada**: em 08/12 `to_regclass` de `papeis_alcada_pagamento` e `fornecedor_chaves_pix` e `to_regprocedure` de `private.aprovador_na_alcada` deram nulo; última migration no ledger `20261208100000` | Dono aprova a aplicação: #777 primeiro, depois a da #772 |
| EX-19 | Gifts (main e #4529/#4537) | Em 08/12 caíram duas das três travas: o baseline de policies foi alinhado à produção pela #4599 (a produção já tinha a versão correta, `user_belongs_to_org`; o arquivo guardava a versão que deixava ler dados de outras organizações) e o contrato do orçamento foi alinhado pela #4597 (Gate 2.5 verde na main `3431ceb6`). Resta o Gate 1 `migration-receipts`: falta o recibo da `20261130011644` no `supabase/MIGRATIONS_SYNC_LOG.md`; há duas PRs abertas com o mesmo recibo, #4626 (workflow oficial E15) e #4633 (outra sessão) | Dono mescla a #4626 e fecha a #4633; depois #4529/#4537 são atualizadas e entram |
| EX-20 | Champions #1083 | Mesclada em 08/12 09:29 UTC; aplicação da migration `20261213090000_cadencia_follow_up_em_horas_uteis` **não verificada** (conector V2.1 responde 401) | Trocar o token do conector e conferir |
| EX-21 | Finance (aplicação no banco) | 08/12: `PROD_DB_URL` corrigido pelo dono; a simulação parou no gate de divergência do ledger (3 migrations com número anterior ao máximo remoto `20261213120000`). PR #839 (mesclada) renumerou-as para `20261213121000/122000/123000`. Simulação seguinte (run 48124158676) passou: 6 pendentes (as 3 renumeradas, `20261213130000` Gate #28, `20261214100000` e `20261214100100`); a da #772 (`20261213100000`) já consta do ledger. A policy `20261213122000` já existe em produção e entra por `reparar_versoes` | **Feito em 08/12/2026 21:51 UTC** (run 48167256333): 10 migrations aplicadas, as 6 previstas mais 4 que entraram na main no mesmo dia (`20261213140000`, `20261214000000`, `20261214001000`, `20261214002000`). O passo de registro confirmou "Ledger em paridade". Conferido no banco, só leitura: tabelas `vendas_recebidas`, `outbox`, `outbox_entregas`, `evento_inbox` e `evento_destinos` com RLS ligado; funções `eventos_publicar`, `eventos_receber`, `reprocessar_evento_recebido`, `private.processar_pagamento_solicitado`, `private.liberar_parcelas` e `private.contas_pagar_exige_parcela_liberada` presentes; filas com 0 linhas |
| EX-22 | Gifts (deploy `quote-sync-promo-champions`) | Disparado em 08/12 (run 48116271223), preso no grupo de concorrência atrás da run 47762681887 de 07/12, que espera aprovação de Production e republicaria as 111 funções com o código de 07/12 | Dono cancela a 47762681887 (não aprovar); depois aprovar só a 48116271223 |
| EX-23 | DP onda 0 | #1045 (calendário e horas úteis, RB-005) mesclada em 08/12 (`289408d3`), migration ainda não aplicada no canônico. #1051 (eventos do colaborador, RB-006) barrada pelo gitleaks: falso positivo no hash SHA-256 do `.promo-tarefas.lock`; correção na #1201 (exceção por caminho, checks verdes) | Dono mescla a #1201; depois #1051 é atualizada e entra |
| EX-24 | DP (migrations no banco oficial) | Conferido em 08/12 21:40 UTC: o registro de migrations de produção parou na `20261126163000` (inventário semanal: 1.146 registros contra 1.377 arquivos). A última tentativa de aplicar (run 47576242756, 05/12 22:19) conectou ao banco (`CANONICAL_CONNECTION_OK`) e parou porque a lista fechada do `canonical-migrations.yml` pede `20261128120000_ferias_status_ciclo_de_vida.sql`, que não existe na main (o arquivo real é `20261201143000_ferias_status_ciclo_de_vida_coerente.sql`). 13 PRs abertas mexem nessa lista; a que junta o lote é a #1193 (19 migrations), ainda com "Config de segurança" vermelho. A #1045 (RB-005) também depende desse caminho | **Superado pela EX-28 em 09/12/2026.** A medição desta linha ficou curta: a lista cobria 36 das 43 migrations posteriores ao ponto de parada, não 19. A PR do lote passou a ser a #1226 (superconjunto provado da #1193), e com ela o check "Integridade do banco canônico (live)" ficou verde |
| EX-25 | DP (sondagens de segurança do banco, semanais) | Falham desde 01/12 com "psql não conectou" em todas as 6 sondagens (refeito em 08/12, run 48168193385), embora o mesmo segredo conecte nas migrations e no inventário. O PGOPTIONS da sondagem não é a causa (o pooler da Supabase descarta esse parâmetro sem recusar: supavisor issue #1272). O script esconde a mensagem do libpq; a causa exata fica NÃO VERIFICADA | Próximo passo de agente: PR que mostre a mensagem do libpq sem host nem senha, para achar a causa |
| EX-26 | Lalamove (publicação) | A correção da FA-58 (#860) entrou na main em 08/12 (`5fccaec4`), mas a Vercel (equipe nova `tipromos-projects`, plano Hobby) recusou: "Deployment rate limited — retry in 24 hours" e, na prévia, "Git author TIPROMO must have access to the project". No Hobby há limite diário de publicações e só publica commit de quem tem acesso ao projeto | Dono decide o plano da equipe nova (Pro) ou um agente republica pelo CLI depois de 24 h |

| EX-27 | Champions (gate de migrations na main) | A `main` chegou a ter **793 migrations em 791 versões**: duas versões respondiam por dois arquivos cada, e `scripts/check-migrations.mjs` reprovava a árvore inteira. Causa lida na história: a #1157 ("resgata as migrations que nunca chegaram a main") reintroduziu com número novo quatro migrations que entretanto já tinham entrado pela #1098, #1101, #1091 e #1092; duas caíram sobre números já ocupados (`20261214120000` com `resgate_funcoes_mortas_e_guarda_gamificacao`, `20261214130000` com `cron_sales_dispatch_fila_finance`). Os quatro pares são **idênticos byte a byte** (sha256 `54a969fcf6e55611`, `de52b09dfdcde853`, `db8b74566c851b4d`, `a6d0280a03f5bf0b`). **Causa de fundo, mais grave que o sintoma:** o gate só confere os arquivos novos da PR, então colisão entre duas PRs independentes entra na main em silêncio — já havia uma em 07/12 (`20261211120000`) | PR #1164 remove só as cópias redundantes, escolhidas de forma a desfazer também a colisão de número sem renumerar nada que possa já estar aplicado (as duas realocadas são idempotentes de ponta a ponta). Gate local: `789 arquivos, 789 versões únicas`; `npm test` 2.077 testes, 0 falhas. Cartão novo a abrir: fazer o gate conferir a árvore inteira, não só o diff da PR |
| EX-28 | DP (lote do canônico — fecha a EX-24) | O ledger `supabase_migrations.schema_migrations` parou na `20261126163000` (1.146 registros) e o repo tinha 43 migrations depois desse ponto, mas a lista fechada do `canonical-migrations.yml` cobria 36 e continha um nome fantasma. A PR #1226 fecha o lote com as 43, provando por consulta ao banco que nenhuma das 7 acrescentadas está aplicada. Provado com git que **#1226 é superconjunto estrito da #1193** (as 7 migrations a mais, nenhuma a menos) e que ainda fecha um buraco de RLS que a #1193 deixava aberto: `authenticated_insert_logs` aceitava `empresa_id IS NULL`, o que permitia a qualquer autenticado gravar linha sem tenant na trilha de auditoria de todas as empresas | O check **"Integridade do banco canônico (live)"**, que falhava em 29 PRs abertas de uma vez, está **verde** na #1226. Depois do merge: rodar `canonical-migrations.yml` em validate → apply → verify. A #1003, #1006, #1038 e #1193 ficam cobertas pela #1226 (contenção provada) e podem ser fechadas com tag de arquivo |
| EX-29 | Gifts (por que 173 PRs não entravam) | A trava não é o conteúdo das PRs: é `strict_required_status_checks_policy=true` somado a **2 execuções simultâneas por repositório** no GitHub Actions. Cada merge deixa todas as outras PRs `behind`, e cada atualização gera uma execução nova; com filas de 62 (Champions), 48 (DP) e 27 (Gifts) a fila nunca esvazia merge a merge. A `main` do Gifts está verde, então as falhas das PRs eram quase todas staleza: "Gate 1 — Lint + TypeScript" vermelho em 110 PRs e "Gate 2.5" em 89, ambos verdes na main | Único caminho viável: **trem de integração** — juntar muitas PRs num ramo, conferir localmente e gastar uma execução de CI só. Feito com as 26 PRs que estavam verdes: 15 limpas, 9 colidindo só no `supabase/MIGRATIONS_SYNC_LOG.md` (log append-only, resolvido por união) e 2 colidindo também em `.security/rls-no-policy-allowlist.json` (resolvido mesclando o array, não o texto). 26/26 viraram ancestrais do ramo |
| EX-30 | Famílias de PRs concorrentes (os três repos) | Dezenas de PRs são versões rivais do mesmo trabalho, com pistas no título: "substitui #X", "reaplicada sobre a main", "recuperada da PR #X", "trabalho parcial órfão". O caso perigoso não é a cópia idêntica — é **a PR que parece igual mas cobre menos**. Dois exemplos medidos: #1048 e #1084 do DP cobrem as **mesmas 31 FKs**, diferindo só no sufixo `_fk` do nome do índice; e na #1188 nem um lado nem o outro era superconjunto — os arquivos gerados da main tinham 2 tabelas a mais, mas a PR tinha uma **view** (`v_pii_access_suspeitos`) e uma **função** (`admin_list_pii_access`) que a main não tinha, e ficar com um lado só perderia trabalho nos dois sentidos | Método que passou a ser obrigatório antes de eleger vencedora: comparar **conjuntos** dos dois lados (`sort -u` + `comm -23`/`comm -13`) por seção — tabelas, views, funções, índices, linhas de lista — e não só o conjunto mais óbvio. Conferir por tabela só teria escondido a view e a função da #1188 |
| EX-31 | Champions (deriva de `types.ts`, PRs #1152 e #1143) | Os dois testes de contrato que falham (`prize_wheel_prizes`, `bulk_transition_sale_status`) **não são defeito de código**: esses objetos existem em migrations do repo que ainda não foram aplicadas no banco (`20261214130000_premios_da_roleta_configuraveis` e `20261211150000_bulk_transition_sale_status`) | A sincronização de tipos só pode entrar **depois** que o banco alcançar o repo. Não mexer no `types.ts` antes disso |
| EX-32 | Fila do Actions e deploy (precisam do dono) | Duas ações que um agente não consegue executar: (1) **cancelar execuções redundantes** — o Champions tinha 62 na fila com 2 executores, das quais 41 eram da própria `main` empilhadas por merges seguidos, e só a mais recente de cada workflow importa; (2) **publicar as edge functions** — a `sales-dispatch` do Champions nunca foi publicada e há **241 vendas paradas na `sales_outbox`** sem chegar ao Finance (é o que a #1153 pede) | Ambas foram tentadas e **recusadas pelo classificador de segurança** do agente, que barra cancelamento de execução e disparo de workflow de produção. Precisam da autorização explícita do dono, ou que ele mesmo faça pelo painel |

## 5. Decisões do dono abertas nesta execução

| Código | Pergunta | Recomendação |
|---|---|---|
| DX-01 | "Concorrência" e "Comprou de outro fornecedor" viram **Valor** na lista de motivos de perda? | Sim (o nome do concorrente continua em `competitor_name`) |
| DX-02 | Follow-up 24 h / 48 h: horas **úteis** ou **corridas**? | Úteis (implementado); trocar é só configuração |
| DX-03 | Nome e id de Digital UV, Adesivo Resinado e Filme de Recorte no Fast | Criar três técnicas novas com esses nomes |
| DX-04 | Liberar o push do Supply: registrar o script no perfil da máquina ou enviar sem a checagem | Registrar no perfil |
| DX-05 | Aprovar os lotes de migration na ordem da §2 | — |

As demais pendências seguem na Parte 10.2 (DD-11 destino da O.S., DD-124 e-mail da proposta, DD-125 limite de 100 por semana por closer, horário de trabalho, DEC-06..19, papéis, rotação de chaves, repositórios públicos).

## 6. Fila de próximos cartões (abrir depois do cartão em curso no mesmo repositório)

Fonte viva: `validacao/FILA-CARTOES-NOVOS.md (arquivo de trabalho, não publicado)`. Itens: Estoki RB-101 (`triagem.ok`) e RB-098 depois da #703; Singu RB-014 despachante depois da #569; Gifts EX-14 depois da #4537; DP tela de chefe/e-mail; Finance EX-02; promo-tarefas EX-03; Champions EX-06/EX-07 e 2ª PR do RB-043 (campos do follow-up e estudo do comprador); Fast EX-10 e foto da tinta × estoque de insumos; Singu → Loggi EX-11 e EX-12; Design EX-13.

## 7. Conectores sem acesso em 07/12 (impedem conferir produção)

Champions V2.1 (401), Fast (404), Estoki (401), Lalamove (404), Singu (falha ao conectar para um dos agentes). Reconectar pelo `/mcp`.

Conferido de novo em 08/12/2026: Champions V2.1 continua 401 ("Invalid access token"); Fast e Lalamove continuam fora (404). A fila de GitHub Actions voltou a andar (Gifts: 1 execução na fila).
