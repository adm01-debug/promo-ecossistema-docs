# Motor promo-tarefas — o que JA faz e o que NAO faz (catalogo com evidencia)

Repo: /home/user/promo-tarefas · main 04d8871 · VERSION 0.15.1 · somente leitura.
Regra: cada item cita arquivo:linha. O que o codigo/doc nao diz ficou como "nao encontrado".
Unica doc do repo: README.md (nao ha pasta docs/).

---------------------------------------------------------------------------------------------------
## 0. Visao geral / posicionamento

| Fato | Evidencia |
|---|---|
| Fonte unica de "tarefas, kanban, calendario e robos" do ecossistema (DD-88/DEC-01) | README.md:3 |
| Cada sistema recebe copia versionada em `src/vendor/promo-tarefas/` com trava de hash; editar a copia reprova PR | README.md:6, README.md:33-34 |
| Banco atras de adaptador (cada sistema pluga o proprio Supabase) | README.md:7, src/adapter.ts:1-17 |
| Front nasceu do modulo Tarefas do Zapp Web V2 (WorkItem) sem mudar comportamento | README.md:5, README.md:14 |
| Migration-modelo NAO e aplicada aqui (repo sem banco); cada sistema copia na PR de adocao | sql/promo_tarefas_modelo.sql:4-6 |
| `vendor-sync` copia src/, edges, supabase/promo-tarefas/ e scripts de checagem; ligar ao app e ao CI e a PR de adocao de cada sistema | README.md:97, README.md:104 |

---------------------------------------------------------------------------------------------------
## 1. Modelo SQL (sql/promo_tarefas_modelo.sql, 1222 linhas)

### 1.1 Tabelas
| Tabela | O que guarda | Evidencia |
|---|---|---|
| `acesso_usuario` | login (auth.uid) -> colaborador DP V3, ativo, valido_ate, departamento_id, chefe_id | :24-33 |
| `tarefa_feriados` | espelho de feriados do DP V3 (data, nome, origem) | :143-148 |
| `tarefa_quadros` | quadro por `sistema` + `time_id` + nome + ativo | :294-301 |
| `tarefa_colunas` | coluna do quadro: nome, `status` (1 dos 6), posicao, `limite_cartoes`, ativo | :303-311 |
| `regras_tarefa` | robo gatilho->tarefa (ver 1.3) | :317-349 |
| `tarefas` | a tarefa (ver 1.2) | :356-404 |
| `tarefa_checklist` | item, obrigatorio, posicao, feito, feito_por_id, feito_em | :425-434 |
| `tarefa_comentarios` | autor_id, texto, `mencoes uuid[]`, criado_em | :437-444 |
| `tarefa_anexos` | caminho no Storage do dono, tipo, hash_sha256, enviado_por_id | :447-455 |
| `tarefa_eventos` | historico por `seq` (tipo, versao, autor_id, dados) | :459-467 |
| `tarefa_inbox` | trava 1: evento recebido uma vez (evento_id PK) + resultado | :471-479 |

### 1.2 Colunas da tarefa (`tarefas`, :356-404)
- Identidade/escopo: `sistema`, `tipo` (default 'avulsa'), `titulo` nao vazio, `descricao` (:358-361).
- Pessoas: `responsavel_id` (colaborador DP), `time_id`, `criado_por_id` (null = criada por regra) (:362-364).
- Kanban: `quadro_id`, `coluna_id`, `posicao` (:365-367).
- Status fixo de 6 valores: backlog, todo, doing, waiting, done, cancelled (:368-369); `motivo_espera` obrigatorio se waiting (:370, :402).
- `prioridade` low/medium/high/urgent (:371); `etiquetas text[]` (:372).
- Prazo/SLA/lembrete: `prazo`, `sla_horas_uteis`, `lembrar_em`, `avisado_em` (:373-376); constraint `tarefas_prazo_finito` (:414-420).
- Agenda/recurso: `inicio_previsto`, `fim_previsto` (fim >= inicio), `recurso_id` (:377-379, :403).
- Vinculos de negocio: `origem_evento`, `origem_evento_id`, `ref_tipo`, `ref_id`, `pedido_id`, `item_id`, `os_id`, `compra_id`, `regra_id` (:380-388).
- Tarefa-mae entre sistemas: `tarefa_mae_sistema`, `tarefa_mae_id` (:389-390) — SEM nenhuma logica que use (grep: so aparecem na DDL).
- Conclusao: `conclusao` manual|por_evento|no_dono, `evento_conclusao`, `campos_travados` (:391-393). Valor `no_dono` nao tem logica nenhuma (grep).
- Concorrencia: `versao` (:394); idempotencia `chave_idempotencia` unica (:395, :406-407).
- `motivo_cancelamento` (:396) — sem constraint que o exija.
- Carimbos: created_at, updated_at, iniciada_em, concluida_em, status_mudou_em (:397-401).
- Indices: responsavel+status, fila do time sem dono, quadro/coluna/posicao, regra (:408-411).

### 1.3 Regras (robos) `regras_tarefa` (:317-349)
- Dono = sistema de destino (:319). Disparo por `evento` (texto livre, ex. 'pagamento.solicitado') (:321).
- `condicao` = lista [{campo, op, valor}] com op eq, neq, gt, gte, lt, lte, in, existe; "sem codigo livre"; E logico (:322-324; avaliador :849-890).
- Modelo de tarefa: `tipo`, `titulo_modelo`/`descricao_modelo` com marcadores {campo} (:325-327; preenchimento :827-846), `time_id`, `quadro_id`, `coluna_id` (:328-330).
- Responsavel: `{"tipo":"fixo",colaborador_id}` | `{"tipo":"campo",campo}` | default fila (:331-333). "papel/rodizio/carteira/alcada nascem com promo-acessos e Singu" (:332) = NAO implementado.
- `sla_horas_uteis` ou `prazo_campo` (data pronta no evento) (:334-335).
- `checklist_modelo` [{item, obrigatorio}] (:336).
- `chave_negocio` com marcadores; sem ela usa evento_id (:337-338).
- `conclusao` + `evento_conclusao`; por_evento exige evento_conclusao e chave_negocio (:339-340, :346-348).
- `prioridade`, `campos_travados`, `ativa` (:341-343).
- NENHUMA regra, quadro ou coluna vem semeada na migration (grep `insert into public.regras_tarefa|tarefa_quadros|tarefa_colunas` em sql/: zero). Exemplos so em teste: R-01 "pagar fornecedor" pagamento.solicitado -> conclui em pagamento.efetuado, checklist "Conferir chave PIX" obrigatorio (edge/testes/modelo.test.ts:67-79).

### 1.4 Processamento do evento `tarefas_processar_evento` (:894-1017)
- Trava 1: insere em `tarefa_inbox`; repetido devolve `repetido:true` (:919-925).
- Eventos de calendario `calendario.feriado.criado|removido` alimentam o espelho (:929-941).
- Criar: para cada regra ativa com `evento = p_tipo` e condicao verdadeira (:944-945); chave = `regra_id:chave_negocio|evento_id` (:946); responsavel fixo/campo/fila (:947-951); prazo = prazo_campo, senao SLA em horas uteis a partir de `now()` (:954-960); status = status da coluna da regra, senao 'todo' (:973); copia ref_tipo/ref_id/pedido_id/item_id/os_id/compra_id de `dados` (:975-978); trava 2 por `chave_idempotencia` (:981); cria checklist do modelo (:984-988).
- Concluir por evento: liga `promo_tarefas.via_evento`, fecha tarefas abertas com mesma regra+chave (trava 3) (:993-1009).
- Grava resultado na inbox (:1011-1015). Execucao so service_role (:1018-1019).
- O que NAO faz: nao trata `colaborador.*` / `acesso.*` (comentario diz que alimentam `acesso_usuario`, :20-23, mas nao ha codigo); nao cancela tarefa por evento (so conclui); nao move de coluna por evento; nao atualiza tarefa existente por evento.

### 1.5 Gatilhos da tarefa
- `tarefas_antes_de_gravar` (BEFORE UPDATE) (:484-528, :665-667):
  - conclusao por evento: tarefa `por_evento` nao conclui a mao (nem admin/API) (:493-497);
  - trava de prazo 0.15.1: pelo app so quem criou ou o chefe do responsavel muda `prazo` (:500-505, funcao :107-127);
  - carimbos status_mudou_em, iniciada_em, concluida_em, limpa lembrar_em/avisado_em em done/cancelled, limpa motivo_espera fora de waiting (:506-522);
  - `versao := versao+1`, updated_at (:523-524).
- `tarefas_registrar_evento` (AFTER INSERT/UPDATE): historico em `tarefa_eventos` com tipo criada/concluida/cancelada/atualizada e autor = colaborador logado (:636-662, :668-670); chama a ponte (:657-659).
- `tarefas_conferir_checklist` (BEFORE UPDATE): item obrigatorio pendente impede `done` a mao; conclusao via evento passa (:673-697).
- NAO existe no banco: maquina de transicoes (qualquer status -> qualquer status e aceito, exceto as travas acima); enforcement de `limite_cartoes` (coluna so na DDL :309); coerencia coluna<->status<->quadro ao mover; exigencia de `motivo_cancelamento`.

### 1.6 SLA em horas uteis e feriados
- `tarefas_eh_dia_util` (seg-sex fora do espelho) (:160-169).
- `tarefas_prazo_horas_uteis(inicio, horas)`: fuso America/Sao_Paulo, 08:00-18:00, pula feriado; espelho VAZIO = horas corridas (degradacao) (:179-234).
- `tarefas_horas_uteis_entre(inicio, fim)`: inverso, mesma regua (:244-282); teste de ida e volta (edge/testes/ponte.test.ts:85).
- Expediente fixo no SQL (constantes :190-192, :255-257): NAO ha expediente por time/sistema/pessoa nem feriado estadual/municipal por filial (origem so e texto, :146).
- Front espelha a conta: src/hooks/tasks/horasUteis.ts:1-16 (feriados entram por parametro, :8-11); `statusSla` ok/warning/critical (src/hooks/tasks/prazoUtil.ts:43-61).

### 1.7 Fila do time e permissoes
- `tarefas_meu_colaborador_id()` nulo para inativo/vencido (:46-58).
- `tarefas_pode(acao, responsavel, criador, time)`: so acoes ler/editar/comentar (:84-86); nivel P = responsavel ou criador (:87-89); chefe IMEDIATO do responsavel (:90-94); fila sem dono do meu departamento (:95-98). Visao de departamento inteiro/todos depende do futuro `acesso_pode` do promo-acessos (:60-64; README.md:55).
- RLS (:1107-1221): config (quadros, colunas, regras) so leitura para colaborador ativo; mudar = TI via service_role (:1126-1137); app insere tarefa so manual, sem regra/chave (:1150-1156); UPDATE por colunas de trabalho (:1163-1166); sem DELETE (:1105, README.md:56); checklist/comentarios/anexos seguem a tarefa (:1169-1214); historico so leitura (:1216-1220); inbox sem acesso do app (:1222).
- NAO ha: observador/coexecutor/participante com direito de ler; chefe de 2o nivel/diretoria; permissao por papel; quem pode configurar robo pela tela.

### 1.8 Trava de prazo (0.15.1)
- `tarefas_pode_mudar_prazo`: quem criou ou chefe do responsavel; tarefa de regra so o chefe (:103-127); aplicada so para authenticated/anon (:500-505); servidor passa. Testes: edge/testes/ponte.test.ts:485, :501. Front mostra toast `prazo_travado` (src/hooks/tasks/useMyWorkItems.ts:335).
- NAO ha fluxo de "pedir prorrogacao" / aprovacao de novo prazo.

### 1.9 Ponte de eventos tarefa -> outbox (0.15.0/0.15.1)
- `tarefas_origem`: regra | propria | atribuida (:550-561).
- `tarefas_publicar_ponte`: so quando status entra/sai de done/cancelled (:581-584); so se o kit de eventos existe (:585-587); publica `tarefa.reaberta` v1 (:599-607) e `tarefa.concluida`/`tarefa.cancelada` v2 com `atraso_horas_uteis` medido contra o prazo ANTERIOR (:609-629); chave `tarefa:{id}:v{versao}` (:597).
- NAO publica na outbox: `tarefa.criada`, `tarefa.atualizada`, delegacao, comentario, mudanca de coluna/prazo (so vao para `tarefa_eventos` local, :645-656). Os contratos `tarefa.criada` v1 e `tarefa.atualizada` v1 existem (contratos/registro.json:352-361, :406-415) mas nenhum produtor SQL os publica (grep).

### 1.10 Varredura diaria de atrasos
- `tarefas_varrer_atrasos(p_agora)` publica `tarefa.atrasada` v1 por tarefa aberta vencida, 1x por dia util, chave `tarefa:{id}:atraso:{AAAA-MM-DD}` (:717-796); sem kit/sem destino = 0 (:738-746); fim de semana/feriado = 0 (:747-750); erro por linha nao derruba as outras (:790-792); so service_role (:797-798).
- Agendada no pg_cron `promo-tarefas-varrer-atrasos` '15 11 * * 1-5' (08:15 BRT) se a extensao existir (:804-811).
- E so PUBLICACAO para pontuacao (Task_Gifts_V2/Zapp); NAO notifica responsavel/chefe, NAO escala, NAO muda prioridade nem responsavel.

### 1.11 API para outro sistema
- `tarefas_api_atualizar(tarefa_id, versao, patch, autor)`: lista fechada de campos (status, motivo_espera, prioridade, prazo, lembrar_em, descricao, titulo, posicao); versao velha -> `versao_desatualizada`; campo travado -> `campo_travado` (:1023-1073). NAO aceita responsavel, coluna, quadro, etiquetas. Nao chama `tarefas_pode` (confia na assinatura HMAC da edge).
- `tarefas_api_listar(responsavel_id, desde_seq)`: abertas + fechadas 30 dias + historico apos seq (limite 500) (:1077-1102). So por responsavel (nao lista fila do time nem por quadro).

### 1.12 Kit de eventos (sql/promo_eventos_modelo.sql)
- `evento_destinos` (url, tipos ou '*', segredo_env PROMO_EVENTOS_*, nome_chave, max_tentativas 7) (:27-47); `outbox` com chave de negocio obrigatoria (:50 em diante); `outbox_entregas` (:84); `evento_inbox` generico (:118-128); `evento_publicacao_falha` (:136); `eventos_publicar` (:160-); reserva/finaliza/recebe/reenfileira/reprocessa/reenvia janela (:224, :275, :310, :339, :368, :387); view `evento_fila_saude` (:426). README.md:61-72.
- O agendamento do despachante (pg_cron+pg_net) NAO esta na migration (grep `cron` so acha comentario :7); edge diz "chamada pelo cron a cada minuto" (edge/eventos-despachante/index.ts:2).
- `evento_inbox` generico nao chama `tarefas_processar_evento`: "cada sistema liga o que fazer por gatilho nessa tabela" (README.md:72). Tarefas entram pelo `tarefas-inbox` separado.

---------------------------------------------------------------------------------------------------
## 2. Edges (edge/)

| Edge | O que faz | Evidencia |
|---|---|---|
| `tarefas-inbox` | POST assinado (HMAC, `PROMO_TAREFAS_WEBHOOK_SECRETS`, modo estrito|transicao), le envelope, junta `ids` em `dados`, chama `tarefas_processar_evento`; 500 = remetente reenvia | edge/tarefas-inbox/index.ts:1-22; edge/_shared/promo-tarefas/inbox.ts:1-48 (ids->dados :39) |
| `tarefas-api` | acoes `listar` e `atualizar`; 404/409/422 por trava | edge/tarefas-api/index.ts:1-19; edge/_shared/promo-tarefas/api.ts:1-61 (status :15-22) |
| `eventos-despachante` | entrega outbox assinada por destino, `x-cron-secret` | edge/eventos-despachante/index.ts:1-25 |
| `eventos-inbox` | recebedor generico -> `evento_inbox`; valida contrato (off/avisar/exigir) e envelope (v1/v2) | edge/eventos-inbox/index.ts:1-33 |
| `_shared/http.ts` | so POST; sem segredo = 500 (falha fechada); assinatura invalida = 401 | edge/_shared/promo-tarefas/http.ts:22-50 |
| `_shared/banco.ts` | porta para RPC; erros de trava (conclusao_por_evento, checklist_obrigatorio) viram resposta | edge/_shared/promo-tarefas/banco.ts:26-43 |

Lacunas nas edges:
- `tarefas-inbox` NAO valida contrato de evento (so `lerEnvelope`; inbox.ts:30-31) — a validacao `validarContrato` so esta no `eventos-inbox` (README.md:66).
- `tarefas-api` nao tem acoes de criar tarefa, comentar, checklist, anexar, delegar, listar fila/quadro (api.ts:5-7, :35-55).
- `travaDoErro` nao mapeia `prazo_travado` (banco.ts:38-42) — irrelevante na API (service_role passa a trava), registrado so como fato.
- Testes em Postgres descartavel: modelo, prazo, ponte, idempotencia, fila, eventos (edge/testes/*.ts; README.md:96, :102).

---------------------------------------------------------------------------------------------------
## 3. Contratos de evento (contratos/registro.json)

### 3.1 Tipos `tarefa.*` (todos evento_matriz 46, dono "promo-tarefas (sistema dono da tarefa)")
| Tipo | Versao | Destinos | Chave | Produtor real | Evidencia |
|---|---|---|---|---|---|
| tarefa.atrasada | v1 | Task_Gifts_V2, Zapp_Web_V2 | tarefa:{id}:atraso:{dia} | `tarefas_varrer_atrasos` | registro.json:340-351; sql :717-796 |
| tarefa.atualizada | v1 | Zapp_Web_V2 | (sem) | NENHUM na outbox (so historico local) | registro.json:352-361 |
| tarefa.cancelada | v1 | Zapp_Web_V2 | (sem) | NENHUM (substituido pela v2) | registro.json:362-371 |
| tarefa.cancelada | v2 | Task_Gifts_V2, Zapp_Web_V2 | tarefa:{id}:v{versao} | `tarefas_publicar_ponte` | registro.json:372-383; sql :609-629 |
| tarefa.concluida | v1 | Zapp_Web_V2 | (sem) | NENHUM (substituido pela v2) | registro.json:384-393 |
| tarefa.concluida | v2 | Task_Gifts_V2, Zapp_Web_V2 | tarefa:{id}:v{versao} | `tarefas_publicar_ponte` | registro.json:394-405; sql :609-629 |
| tarefa.criada | v1 | Zapp_Web_V2 | (sem) | NENHUM na outbox | registro.json:406-415 |
| tarefa.reaberta | v1 | Task_Gifts_V2, Zapp_Web_V2 | tarefa:{id}:v{versao} | `tarefas_publicar_ponte` | registro.json:416-427; sql :599-607 |

Campos: v2/reaberta/atrasada levam ids `tarefa_dono_id`, `dp_colaborador_id`; dados `sistema_dono`, `versao_dono`, `titulo`, `tipo`, `origem`, prazo/concluida_em/atraso (contratos/eventos/tarefa.*/v*.json). v1 de criada/atualizada/concluida/cancelada levam ids de pedido/item/compra/OS (`champions_pedido_id`, `champions_item_id`, `supply_pedido_compra_id`, `design_os_id`) e `situacao`.

### 3.2 Outros eventos que tocam tarefas
| Tipo | Relacao com tarefa | Evidencia |
|---|---|---|
| conta_pagar.criada (Finance) | "gancho da tarefa Pagar fornecedor"; destino "quadro Contas a Pagar do componente promo-tarefas, cartao RB-024" | registro.json:106-114; contratos/eventos/conta_pagar.criada/v1.json:4-5 |
| conta_pagar.liberada (Finance) | mesmo quadro Contas a Pagar (evento 46, gatilho->tarefa) | registro.json:116-124; conta_pagar.liberada/v1.json:5 |
| calendario.feriado.criado / .removido (DP V3) | alimentam `tarefa_feriados` (consumido no SQL) | registro.json:25-44; sql :929-941 |
| colaborador.desligado (DP V3) | destino "sistemas que revogam acesso e fecham tarefa aberta do colaborador" — NAO implementado no SQL | registro.json:75-84; colaborador.desligado/v1.json:5 |
| colaborador.criado/atualizado, acesso.provisionar/revogar (DP V3) | "responsavel de tarefa", alimentar `acesso_usuario` — NAO implementado no SQL | registro.json:5-24, :55-74; sql :20-23 |
| pagamento.solicitado -> pagamento.efetuado | so como regra-exemplo em teste (R-01) | edge/testes/modelo.test.ts:67-79 |

Qualquer outro tipo do registro (pedido.*, os.*, compra.emitida, gravacao.concluida, manuseio.concluido, nf.autorizada, ocorrencia.aberta, orcamento.criado, coleta.realizada, romaneio.pronto, triagem.ok, produto.variante.indisponivel, fornecedor.chave_pix.*, champions.pedido.status) PODE criar tarefa via `regras_tarefa.evento` (texto livre, sql :321), mas nenhuma regra para eles existe no repo.

---------------------------------------------------------------------------------------------------
## 4. Front (src/components/tasks, src/hooks/tasks, src/adapters)

### 4.1 Escopo de dados (decisivo)
- Unico adaptador: `conversation_tasks` do Zapp (src/adapters/supabaseConversationTasks.ts:1-11, :34). A fonte da tabela `tarefas` (RB-003) NAO existe ainda ("ganha a sua propria fonte", :10; README.md:44).
- Vocabulario do contrato = Zapp: title, due_date, remind_at, assigned_to, contact_id, client_task_id (src/adapter.ts:26-67). Sem sistema, time, quadro, coluna, regra, checklist, SLA.
- Leitura filtra `created_by = usuario` (supabaseConversationTasks.ts:47, :79, :128) — so "minhas tarefas que eu criei"; `assigned_to` nulo = criador (adapter.ts:42-43). Sem visao de time, fila, chefe, quadro de departamento.
- Hook unico `useMyWorkItems` — "tarefas pessoais do usuario" (src/hooks/tasks/useMyWorkItems.ts:1-31, :186-224); concluidas 30 dias (:57); realtime invalida lista e badge (:213-224).

### 4.2 O que a tela JA faz
| Recurso | Evidencia |
|---|---|
| 3 modos Lista/Quadro/Agenda, salvo em localStorage, atalhos 1/2/3 | TasksModule.tsx:28, :55-56, :271-272, :409, :432, :453 |
| Quadro com 5 colunas FIXAS por status (Caixa de entrada, A fazer, Fazendo, Aguardando, Concluido) com politica por coluna | src/hooks/tasks/workItem.types.ts:48-61; board/TasksBoardMode.tsx:7 |
| Limite WIP: Fazendo hard 3; soft A fazer 15, Aguardando 5; barra e trava de drop | workItem.types.ts:63-70; board/BoardColumn.tsx:40-64; toast useMyWorkItems.ts:404 |
| Maquina de estados (done so reabre p/ todo; cancelled sem saida; backlog so de todo/waiting; waiting exige motivo) | src/hooks/tasks/workItemMachine.ts:12-50 |
| Motivo de espera obrigatorio (DnD/menu abre o painel no campo) | workItemMachine.ts:44-47, :100-105; board/MoveToMenu.tsx:14-23 |
| Arrastar com teclado, rolagem, pressao longa | board/boardInteracao.ts; board/TasksBoardMode.tsx:9-10 |
| MoveToMenu (mover sem arrastar, respeita WIP) | board/MoveToMenu.tsx:1-23 |
| Envelhecimento do cartao (dias na coluna, so doing/waiting) | shared/WorkItemCard.tsx:55; workItemMachine.ts:92-95 |
| QuickAdd com chips Data/Alarme/Prioridade/Contato, nasce em backlog | shared/QuickAdd.tsx:1-40; TasksModule.tsx:363-366 |
| Nova tarefa (modal): titulo, prioridade, prazo, lembrete, coerencia lembrete x prazo, contato, previa, rascunho; destino SEMPRE Caixa de entrada | shared/NewTaskDialog.tsx:21-40, :282, :345; new-task/DestinationBlock.tsx:1-26; workItemPresets.ts:67-97 |
| Painel WorkItemSheet: Titulo, Estado, Prioridade, Motivo, Contato, Prazo ("Ate quando concluir"), Lembrete ("Quando avisar voce"), Descricao; aviso "Esta tarefa mudou" | WorkItemSheet.tsx:503, :520, :543, :574, :600, :672; sheet/PlanejamentoSection.tsx:82, :123; useWorkItemDraft.ts:39 |
| Rodape: Concluir, Salvar, reabrir, copiar link interno, cancelar | sheet/PainelRodape.tsx:1-9 |
| Concluir/cancelar com desfazer (snapshot); cancelar = soft delete | useMyWorkItems.ts:441-497 |
| Lembrete: adiar (snooze 15min/1h/amanha 9h) e definir; bloqueio de horario passado | useMyWorkItems.ts:499-527; useWorkItemNotifications.ts:1-60 |
| Notificacao de alarme: abrir tarefa, abrir contato, adiar, concluir, marcar lida — DEPENDE do cron `notify_due_tasks()` do hospedeiro (Zapp) | useWorkItemNotifications.ts:5-27 |
| Filtros: busca, prioridade, contato, com alarme, mostrar concluidas, prazo (atrasadas/hoje/semana/sem prazo), na URL | workItemFilters.ts:1-36; shared/TasksFilterBar.tsx:61, :80, :122, :167, :173 |
| KPIs: Atrasadas, Para hoje, Fazendo x/3, Concluidas 7 dias, Tempo medio (lead e ciclo) | shared/TasksKpiStrip.tsx:336-401; workItemAggregates.ts:21-34, :270-299 |
| Agenda: semana, grupos Alarmes/Prazos/Sem hora, QuickAdd no dia | agenda/TasksAgendaMode.tsx:1-30 |
| Menu do modulo: atalhos de teclado, densidade | shared/TasksHeaderMenu.tsx:74-91 |
| Idempotencia do clique (client_task_id) | adapter.ts:65-66; useMyWorkItems.ts:96-106 |

### 4.3 Pecas RB-002 (puras, sem React/banco) — prontas mas NAO ligadas a tela principal
Usadas so pela vitrine `TarefasExemplo` (exemplo/TarefasExemplo.tsx:1-22) e exportadas no indice (src/index.ts:228-238). `TasksModule` nao as importa (grep).
| Peca | O que faz | Evidencia |
|---|---|---|
| Colunas por time | quadro do time, colunas ativas ordenadas, colunas padrao, agrupar por coluna, validar teto `limite_cartoes`, mover | src/hooks/tasks/colunasPorTime.ts:35-120 |
| Prazo/SLA horas uteis + regua 5.11 | statusSla; regua com 14 niveis e "alertar" coordenador/direcao | prazoUtil.ts:43-61, :77-129 |
| Checklist obrigatorio | progresso, pendentes, podeConcluir, checklist do modelo da regra | checklistObrigatorio.ts:1-72 |
| Raias, lote, filtros salvos | raias por responsavel/prioridade/time; lote mover/delegar/prioridade valida tudo antes; filtros salvos em localStorage (20) | quadroAvancado.ts:23-214 |
| Delegar/comentar/anexar | delegar com recusa (fechada, travada); mencoes @nome; anexo ate 25 MB com hash | colaboracao.ts:137-229 — NAO usado por nenhum componente (grep: so index.ts) |
| Recorrencia | daily/weekly/monthly, proximo dia util, chave `recorrencia:{serie}:{dia}` | recorrencia.ts:242-321 |

Desalinhamentos pecas x SQL:
- Recorrencia usa `recurrence_rule`/`parent_recurrence_id` (workItemExtra.types.ts:101-104) que NAO existem em `tarefas` (sql :356-404); a chave vai em `chave_idempotencia`, que a policy de insert do app exige nula (sql :1153-1156). Nao ha cron/gatilho que gere a proxima ocorrencia.
- Delegacao gera evento `tarefa.delegada` (colaboracao.ts:142) mas o app nao escreve em `tarefa_eventos` (sql :1216-1220) e nao ha contrato `tarefa.delegada` no registro.
- Regua 5.11 calcula `alertar` (prazoUtil.ts:116-122) mas nada envia esse alerta.

---------------------------------------------------------------------------------------------------
## 5. O que o promo-tarefas NAO faz (lacunas vs gerenciador estilo Bitrix24)

| # | Capacidade Bitrix24 | Estado no promo-tarefas | Evidencia |
|---|---|---|---|
| L01 | Robos por ETAPA (acao ao entrar numa coluna: criar tarefa, notificar, mudar responsavel, atrasar) | NAO. Robo so dispara por EVENTO externo (`regras_tarefa.evento`); coluna nao tem acao | sql :317-349, :944 |
| L02 | Gatilhos internos (tarefa mudou de coluna, comentario, prazo vencido, campo mudou) | NAO. So eventos da malha + feriado | sql :929-1009 |
| L03 | Condicoes OU/aninhadas, comparar datas/texto | NAO. Lista E de eq/neq/gt/gte/lt/lte/in/existe; gt.. so numero | sql :849-890 |
| L04 | Acoes de robo alem de criar/concluir (cancelar, mover, reatribuir, comentar, notificar, webhook) | NAO | sql :943-1009 |
| L05 | Atraso de robo / execucao agendada ("apos X horas") | NAO (so varredura diaria de atraso para pontos) | sql :717-811 |
| L06 | Aprovacoes (tarefa exige aceite do criador ao concluir; aprovacao de prazo) | NAO. Nao ha status "aguardando aprovacao" nem papel aprovador | sql :368-369 |
| L07 | Delegacao com historico | Parcial: pura (colaboracao.ts:145-162), sem tela, sem gravacao de evento, nao exposta na API (sql :1036) |
| L08 | Observadores / coexecutores / participantes | NAO existe coluna nem tabela; RLS so responsavel/criador/chefe/fila | sql :356-404, :84-99 |
| L09 | Subtarefas | Parcial: colunas `tarefa_mae_sistema/_id` sem logica; sem UI, sem roll-up | sql :389-390 |
| L10 | Dependencias (bloqueada por / fim-inicio, Gantt) | NAO (nada no schema; `inicio_previsto/fim_previsto` sem UI) | sql :377-379 |
| L11 | Templates de tarefa (manual) | Parcial: so via regra (`titulo_modelo`, `checklist_modelo`); usuario nao escolhe modelo ao criar | sql :325-336; NewTaskDialog.tsx |
| L12 | Recorrencia | Parcial: pura (recorrencia.ts), sem coluna no SQL, sem gerador | ver 4.3 |
| L13 | Controle de tempo (cronometro, horas gastas, estimativa) | NAO (so started_at/completed_at e KPI de ciclo/lead) | workItemAggregates.ts:270-299 |
| L14 | Relatorios (por pessoa, por time, eficiencia, atrasos, carga) | NAO. KPIs pessoais de 5 numeros; sem relatorio de time | TasksKpiStrip.tsx:336-401 |
| L15 | Kanban por funil / quadro por time com colunas configuraveis na tela principal | Parcial: tabelas + peca pura; tela principal usa 5 colunas fixas | sql :294-311; colunasPorTime.ts; workItem.types.ts:48-61 |
| L16 | Configurar quadros/colunas/robos pela tela | NAO. Config so por service_role (TI) | sql :1126-1137 |
| L17 | Campos customizados por quadro/tipo | NAO (so `etiquetas text[]`, `tipo` texto, refs fixas) | sql :359, :372, :382-387 |
| L18 | Automacao por SLA (ao estourar: escalar, mudar prioridade, avisar chefe) | NAO. SLA so calcula prazo; atraso so vira evento de pontos | sql :954-960, :717-796 |
| L19 | Escalonamento (coordenador -> direcao) | Parcial: regua calcula destinatario (prazoUtil.ts:110-129), nada envia; permissao so chefe imediato | sql :90-94 |
| L20 | Notificacoes (atribuida a mim, mencionado, comentario, prazo) | NAO no modulo. So alarme `reminder_due` do Zapp; mencoes gravadas sem aviso | useWorkItemNotifications.ts:5-9; sql :442 |
| L21 | Comentarios, checklist, anexos, historico na tela | NAO na tela (tabelas e RLS existem) | WorkItemSheet.tsx:503-672; sql :425-467 |
| L22 | Responsavel na criacao/edicao pela tela | NAO (modal so contato; destino fixo Caixa de entrada) | NewTaskDialog.tsx:282, :345; DestinationBlock.tsx:23 |
| L23 | Lista/Quadro do time, fila sem dono, visao do chefe | NAO na tela (fonte so `created_by`) | supabaseConversationTasks.ts:47 |
| L24 | Etiquetas/tags na tela | NAO (coluna existe) | sql :372 |
| L25 | Limite por coluna (teto) no banco | NAO (so DDL e peca pura) | sql :309; colunasPorTime.ts:102-108 |
| L26 | Motivo de cancelamento obrigatorio | NAO (coluna sem check; front cancela sem motivo) | sql :396; useMyWorkItems.ts:463-468 |
| L27 | Fechar/reatribuir tarefas de desligado | NAO (contrato pede, SQL nao trata) | registro.json:75-84 |
| L28 | Expediente por time/turno, feriado regional por filial | NAO (constantes 08-18 seg-sex) | sql :190-192 |
| L29 | Publicar criacao/atualizacao para o Zapp ("Minhas tarefas" agregadas) | NAO pela outbox (so historico local + `tarefas-api listar`) | sql :599-629; registro.json:352-415 |
| L30 | Validacao de contrato no recebedor de tarefas | NAO no `tarefas-inbox` | inbox.ts:28-41 |
| L31 | Exportar (CSV/Excel), impressao, busca global | Nao encontrado | — |
| L32 | Calendario de recursos (salas/maquinas, `recurso_id`) | NAO (coluna sem UI/logica) | sql :379 |
| L33 | Avaliacao/nota da tarefa, "resultado" obrigatorio ao concluir | Nao encontrado | — |
| L34 | Seed de quadros/colunas/regras por sistema | NAO (nenhum INSERT de configuracao) | sql (grep) |

---------------------------------------------------------------------------------------------------
## 6. Resumo em uma linha por camada
- SQL: motor completo de "evento -> tarefa -> conclusao por evento" com 3 travas de idempotencia, SLA em horas uteis com feriado do DP, fila do time, permissao P/chefe, trava de prazo, ponte para pontos e penalidade diaria. Falta: robos por etapa, acoes ricas, aprovacao, observadores, subtarefa/dependencia/recorrencia reais, escalonamento, config pela tela, seeds.
- Edges: inbox assinado + API listar/atualizar. Falta: criar/comentar/checklist/delegar pela API, validacao de contrato no inbox de tarefas.
- Contratos: tarefa.concluida/cancelada v2, reaberta v1, atrasada v1 produzidos; criada/atualizada v1 registrados sem produtor; conta_pagar.* sao os unicos "gancho de tarefa" declarados; colaborador.desligado pede fechar tarefa e nada faz.
- Front: modulo pessoal maduro (3 modos, WIP, motivo de espera, lembretes, filtros, KPIs) sobre `conversation_tasks`; tudo de equipe (colunas do time, raias, lote, checklist, recorrencia, SLA, delegar) existe so como funcao pura/vitrine, sem fonte da tabela `tarefas`.
