# Anexo — Automação por etapa: robôs em todos os kanbans (complemento da DD-88)

> Desenho, só leitura. Levantamento de 06/12/2026 nos clones `~/projetos/<Repo>` com `git -C … grep/show origin/main` (todas as `origin/main` de 06/12/2026). Nenhum banco foi consultado; nada foi criado, alterado ou publicado nos repositórios.
> Base: `anexo-TAREFAS-KANBAN-CALENDARIO.md` (componente `promo-tarefas`, 31 regras gatilho→tarefa, 6 ondas — absorvidas pelas ondas 0–8 do `anexo-PLANO-REPLICACAO-BITRIX.md`, o backlog oficial), `validacao/BX-B1.md`, `BX-B2.md`, `BX-B3.md`, `anexo-BITRIX24-AUTOMACOES-E-KANBANS.md`, `validacao/REGRAS-PAGAMENTO-FORNECEDOR.md` e a malha de 47 eventos (Parte 7 §3, `B-MATRIZ-DE-INTEGRACOES.md`; v1.3: 1 [CONSTRUÍDO], 1 [CONSTRUÍDO, SEM TESTE], 15 [PARCIAL], 2 [DEFEITO], 28 [A CONSTRUIR]).
> Marcas: **[CONSTRUÍDO]**, **[CONSTRUÍDO, SEM TESTE]**, **[PARCIAL]**, **[A CONSTRUIR]**, **[DEFEITO]**. Sem evidência = **NÃO VERIFICADO**. Prazo marcado "proposta" ainda não é regra do dono.

## 0. A decisão em uma página

**Decisão do dono (06/12/2026, complemento da DD-88):** "precisamos ter kanbans com automações igual projetamos no Bitrix24 em todos os sistemas! tipo o usuário moveu o card já faz o PIX — o mais rápido e automatizado possível!!! precisamos trabalhar com um número reduzido de pessoas!!!"

**Os 7 pontos que decidem o desenho:**

1. **Um motor só, dentro do `promo-tarefas`.** O mesmo componente de kanban que a DD-88 já escolheu (Tarefas do Zapp, cópia versionada em cada sistema) passa a trazer o **motor de robôs por etapa**: em cada coluna de cada quadro, uma lista de robôs, como a tela "Automação" do Bitrix. Não nasce um segundo motor: a tabela `regras_tarefa` do anexo de tarefas **vira um caso particular** do robô (gatilho "evento recebido" + ação "criar tarefa").
2. **Robô = gatilho → condições → ações.** Gatilhos: entrar na coluna, sair dela, criar cartão, mudar campo, vencer prazo, receber evento de outro sistema, agenda (toda segunda 07 h) e botão. Ações: mudar campo, mover, criar tarefa para outro time, emitir evento da malha, mandar mensagem pelo Zapp, chamar uma **função de negócio** do sistema (pagar PIX, emitir NF, cotar fornecedor, contratar transportadora, chamar Lalamove, agendar máquina…), esperar, condição "se/senão", pedir aprovação e bloquear.
3. **A regra fica no sistema dono do quadro**, numa tabela, e o **coordenador do time edita pela tela, sem programador**, escolhendo de listas fechadas (sem código livre). Regra que mexe com dinheiro, NF, cancelamento ou mensagem ao cliente pode ser montada pelo coordenador, mas **só liga com uma segunda aprovação** (coordenadora financeira para dinheiro; diretor para o resto) — proposta.
4. **As travas não ficam na regra: ficam na função que executa.** O robô do Finance pode "pagar", mas a função de pagar confere sozinha chave PIX validada, titular = CNPJ, alçada registrada, triagem aprovada, OCF aberta e duplicidade. Nenhuma regra, nenhum admin e nenhum robô consegue pular uma trava. Trava que falha põe o cartão em **"Bloqueado: motivo"** e cria a tarefa para quem resolve.
5. **"Moveu o card, já faz o PIX":** no quadro Contas a Pagar do Finance, quem arrasta para **"Pagar"** e **tem a alçada daquele valor** aprova e paga no mesmo movimento (uma confirmação na tela com valor, fornecedor e chave). Quem não tem a alçada só consegue levar até "Aguardando aprovação", e o robô chama a pessoa certa (Clarkson até R$ 5.000; Danila acima). Detalhe na §2.2.
6. **Um sistema nunca mexe no banco do outro.** Robô do Supply não paga: emite `pagamento.solicitado`; o robô do Finance recebe, monta o cartão e segue. Toda mensagem sai pelo Zapp. Tudo fica registrado sem poder apagar (RN-36).
7. **Efeito esperado:** num pedido-padrão de 2 itens, os toques manuais caem de **~158 para ~37 (−77 %)**; os 37 que sobram são decisões (aprovar, escolher) e atos físicos (contar, gravar, embalar). Estimativa, não medição (§4).

---

## 1. O motor de robôs por etapa (parte do `promo-tarefas`)

### 1.1 O que é um robô

```
GATILHO ──► CONDIÇÕES (todas verdadeiras?) ──► AÇÕES, em ordem
 entrou na coluna "Pagar"     valor <= alçada de quem moveu        1. pedir à função "pagar_pix" do Finance
                              fornecedor homologado                2. mover para "Pago" (se a função confirmou)
                                                                   3. emitir pagamento.efetuado (com comprovante)
```

É o mesmo modelo dos robôs de etapa do Bitrix (BX-B2 §2.3) e dos 170 BizProc decodificados (BX-B2 §2.2), com três diferenças: (a) o robô **sai pela API e pela tela** (no Bitrix a API escondia os robôs de etapa); (b) **toda execução fica registrada** passo a passo; (c) **nenhum robô roda "só se alguém apertar"** sem que isso esteja escrito — no Bitrix, 81 dos 170 modelos eram manuais e o 4852 "Prazo e Cobrança" nunca rodou (BX-B2 item 5).

### 1.2 Gatilhos

| # | Gatilho | Exemplo | Herança no Bitrix |
|---|---|---|---|
| G1 | **Ao entrar na coluna** | Ordem de compra entra em "Emitida" → pede pagamento ao Finance | robôs de etapa (3066, 2468, 736…) |
| G2 | **Ao sair da coluna** | Cartão sai de "Em gravação" sem perdas registradas → pede o registro | — (novo) |
| G3 | **Ao criar o cartão** | Orçamento novo → número e vínculo do contato | BizProc "ao criar" (13 modelos) |
| G4 | **Ao mudar um campo** (campo, valor de, valor para) | Perdas > 0 → confere se a sobra cobre o pedido | BizProc "ao alterar" (70 modelos) |
| G5 | **Ao vencer prazo** (prazo do cartão, tempo parado na coluna ou data de um campo ± N horas úteis) | Layout 4 h sem designer → alerta à coordenação | esperas dentro de 4810, 4852, robôs de lead (1 dia / 3 dias) |
| G6 | **Ao receber evento da malha** (de outro sistema) | `triagem.ok` chega ao Finance → libera o saldo do fabricado | webhooks Bitrix→n8n: 21 chamadas dentro dos BizProc (BX-B3 §2.5) + 118 dentro dos robôs de etapa, 17 delas para URL de teste `webhook-test` (`validacao/bx2/VALIDACAO-TELAS.md` V-34, V-25) |
| G7 | **Agenda** (dia e hora fixos) | Toda segunda 07 h → contas da semana | nenhum no Bitrix ("nenhum por agenda", BX-B2 item 2) |
| G8 | **Botão no cartão** ("rodar robô") | "Reenviar comprovante ao fornecedor" | BizProc manuais (81 modelos) |

**Prazo sempre em horas úteis**, com os feriados e o expediente da fonte única do DP V3 (`feriados` + `eh_dia_util_br`, anexo de tarefas §2.5). O vigia de prazos roda a cada minuto.

### 1.3 Ações

| # | Ação | Quem executa | Observação |
|---|---|---|---|
| A1 | Mudar campo do cartão | o próprio sistema | Só campos marcados como "editável por robô" no quadro |
| A2 | Mover o cartão (neste quadro) | o próprio sistema | Respeita a regra de passagem entre colunas (`workItemMachine` do componente) |
| A3 | **Criar tarefa** para outro time ou sistema | o **sistema de destino**, ao receber o evento | É a regra gatilho→tarefa do anexo de tarefas; prazo, responsável e checklist vêm do destino |
| A4 | **Emitir evento da malha** | o próprio sistema, pela fila de saída (outbox) | Só eventos da Parte 7 §3; assinado com HMAC |
| A5 | **Mandar mensagem pelo Zapp** (interna ao colaborador ou externa a cliente/fornecedor) | o Zapp (gateway de mensagens) | Só **modelo aprovado**, com marcadores; mensagem externa respeita a janela de horário (RN-17) e o opt-out (evento #41) |
| A6 | **Chamar função de negócio** do sistema | **só o sistema dono da função** | Catálogo fechado (tabela abaixo). A função faz as travas (§2) e devolve "feito", "bloqueado: motivo" ou "erro" |
| A7 | **Esperar** (N horas úteis, até uma data, ou até um evento, sempre com tempo-limite) | o motor | Ex.: esperar `titulo.pago` do sinal até 3 dias úteis; vencido → alerta |
| A8 | **Condição "se/senão"** | o motor | Campo, operador (igual, diferente, maior, menor, contém, vazio, está na lista) e valor; sem fórmula livre |
| A9 | **Atribuir responsável** | o motor | Fixo, papel ("coordenador do time"), rodízio no time, carteira (vendedor dono no Singu) ou alçada (Clarkson/Danila) — sempre colaborador do DP V3 |
| A10 | **Pedir aprovação** | o motor + tarefa | Cria a tarefa de aprovação, pausa o robô e retoma quando a pessoa decide (aprovar / recusar com motivo) |
| A11 | **Bloquear** | o motor | Põe em "Bloqueado: motivo" e cria a tarefa de desbloqueio para quem resolve |
| A12 | **Avisar / escalar** pela régua de prazos | o Zapp | Faixas da Parte 5.11: responsável → coordenador → direção |
| A13 | **Gerar documento** (romaneio, etiqueta, PDF da proposta) | o sistema dono do documento | — |

**Catálogo inicial de funções de negócio (A6)** — cada uma só existe no sistema dono:

| Função | Sistema dono | Peça que já existe | Estado |
|---|---|---|---|
| `pagar_pix` / `pagar_boleto` | Finance | `Promo_Finance_V2/supabase/functions/asaas-proxy/index.ts:732-800` (`transferir_pix`, idempotência reservada no banco antes do envio) | **[PARCIAL]**: paga, mas a chave PIX vem digitada; sem nenhuma trava da §2 |
| `gerar_cobranca` (boleto/PIX ao cliente) | Finance | régua agendada `Promo_Finance_V2/supabase/migrations/20260822115000_agendar_regua_cobranca.sql` | **[PARCIAL]** |
| `emitir_nf` | Finance | `Promo_Finance_V2/src/components/nfe/NovaNFeForm.tsx:219,477` (emissão desligada de propósito; NF real sai do Painel da VPS + Bling) | **[A CONSTRUIR]** |
| `cotar_fornecedor` / `emitir_oc` | Supply | valor total ↔ unitário `Promo_Supply_V2/src/features/cotacoes/hooks/useCotacoes.ts:108`; geração da ordem `src/pages/gerar-ordem/GerarOrdem.tsx:241` | **[PARCIAL]**: sem cotação automática por API nem lista de transmissão |
| `cotar_frete` / `contratar_transportadora` | Loggi | funções `rodonaves-api`, `melhor-envio-api`, `normalize-freight-response`; ranking `Loggi_Flow_V2/src/hooks/logistics/useCarrierRankings.test.ts:7` | **[PARCIAL]**: ranking **[CONSTRUÍDO]**; escolha não grava nem avisa (evento #27) |
| `pedir_corrida` / `cancelar_corrida` / `trocar_motorista` / `taxa_urgencia` | Lalamove | `Lalamove_V2/supabase/functions/lalamove-api/index.ts:364` (POST /v3/orders), `:1000` (cancelar), `:426`, `:439-451` | **[CONSTRUÍDO]** (cancelar, com teste `supabase/functions/lalamove-api/cancel-204.test.ts`; taxa de urgência, com teste `supabase/functions/lalamove-api/priority-fee.test.ts`) e **[CONSTRUÍDO, SEM TESTE]** (trocar motorista) |
| `agendar_maquina` | Fast | agenda por máquina e horário com trava de conflito `Fast_Gravacoes_V2/supabase/migrations/20260511192402_…sql:1-49` (`check_job_overlap`) | **[CONSTRUÍDO]** |
| `consultar_cnpj` | Singu | nenhuma função chama CNPJá/BrasilAPI (BX-B3 §3) | **[A CONSTRUIR]** |
| `rotacionar_carteira` | Singu | `Singu_V2/supabase/migrations/20260924181919_rodizio_bloco2_motor.sql:213` | **[CONSTRUÍDO, SEM TESTE]** |
| `criar_acessos` / `revogar_acessos` | DP V3 (dispara) | `disparo-webhooks` sem assinante (malha #39) | **[PARCIAL]** |

### 1.4 Onde fica a regra (editável por admin, sem programador)

- **Tabela `robos` no banco do sistema dono do quadro**, criada pela migration modelo do `promo-tarefas` (GRANT + RLS + policies na mesma migration):
  - `id`, `quadro_id`, `coluna_id` (nulo para gatilhos do quadro todo), `nome`, `ordem` (vários robôs na mesma coluna rodam em ordem, como no Bitrix);
  - `gatilho` (G1…G8) e `gatilho_config` (campo e valores; evento da malha; minutos/horas úteis; agenda);
  - `condicoes` (lista campo · operador · valor) e `acoes` (lista A1…A13 com parâmetros);
  - `categoria` (`comum` ou `sensivel`: dinheiro, NF, cancelamento, dado de cliente, mensagem externa);
  - `ativo`, `modo` (`ensaio` ou `valendo`), `versao`, `criado_por_id`, `aprovado_por_id` (segunda aprovação para `sensivel`);
  - `rodar_se_movido_por_robo` (padrão: não — contra cascata).
- **Histórico de versões** (`robos_versoes`): toda mudança grava a versão anterior, quem mudou e por quê. A execução sempre registra **qual versão** rodou.
- **Tela "Robôs" em cada quadro** (engrenagem no topo da coluna, igual ao Bitrix): lista os robôs de cada coluna, com o texto em português ("Quando o cartão entra em Pagar, se o valor for até a alçada de quem moveu, paga por PIX e move para Pago"). Montar = escolher em listas: gatilho, campos do quadro, operadores, ações do catálogo, modelos de mensagem aprovados, funções de negócio. **Não existe campo de código.**
- **Quem edita:** coordenador do time dono do quadro (cargo no DP V3) e TI. Regra `sensivel`: o coordenador monta; liga só com a segunda aprovação (proposta). Todo robô novo começa em **modo ensaio** (§1.9).
- **O que o admin não muda:** as travas da §2 (ficam no código e no banco da função), a lista de funções e os eventos da malha.

### 1.5 Como roda (fila, ordem e reprocessamento)

```
1. Mudança no cartão (mover, criar, campo) ou evento recebido
   └► no MESMO commit, um gatilho do banco grava em robo_execucoes (status 'pendente')
      ── se o commit falha, o robô não existe; se dá certo, o robô não se perde
2. Disparo imediato (pg_net chama a função robos-run) + rede de segurança: pg_cron a cada minuto
   └► robos-run pega o lote com FOR UPDATE SKIP LOCKED (dois trabalhadores nunca pegam o mesmo)
3. Para cada execução: confere condições → executa as ações em ordem → grava cada passo
   ├► ação local (mudar campo, mover): na mesma transação do passo
   ├► ação em outro sistema: grava na outbox (evento assinado) — quem entrega é o drenador da outbox
   ├► função de negócio: chamada com chave de idempotência; a função devolve feito / bloqueado / erro
   └► esperar: grava executar_em e solta; o vigia retoma na hora certa
4. Erro: nova tentativa com espera crescente (30 s, 1 min, 2 min, 4 min, 8 min); na 5ª falha → 'morto'
   └► alerta ao coordenador do quadro e à TI; botão "Reprocessar" na tela (mesma chave de idempotência)
```

- **Ordem garantida por cartão:** execuções do mesmo cartão rodam uma de cada vez, na ordem em que nasceram.
- **Contra cascata:** profundidade máxima 3 (robô que move cartão que dispara robô…); a mesma regra não roda duas vezes no mesmo cartão pelo mesmo gatilho; movimento feito por robô leva a marca `origem = robo`.
- **Sistemas sem nenhuma rotina agendada hoje:** Design, Fast e Estoki têm **0 `cron.schedule`** nas migrations (contagem de 06/12; Champions 37, Gifts 75, Loggi 28, Singu 25, DP 24, Supply 14, Zapp 13, Finance 10, Lalamove 6). O `promo-tarefas` leva o próprio relógio (pg_cron do vigia), não depende do que o sistema tem.

### 1.6 Idempotência (nada acontece duas vezes)

| Camada | Chave única | Efeito |
|---|---|---|
| Evento recebido | `(origem, evento_id)` | Evento repetido responde 200 e não faz nada (padrão `Promo_Supply_V2/supabase/functions/_shared/idempotency.ts:2-79` e `Zapp_Web_V2/supabase/migrations/20261009012702_ia_outbox_stats_hmac.sql:38-57`, `unique (origem, event_id)` + HMAC) |
| Execução do robô | `robo_id : versao : cartao_id : gatilho_id` | O mesmo gatilho não roda a mesma regra duas vezes |
| Passo | `execucao_id : n_passo` | Reprocessar não repete passo já feito |
| **Fato de negócio** | ex.: `compra_id : parcela` (pagamento), `pedido_id : remessa` (NF), `pedido_id : volume` (etiqueta) | **Dois robôs diferentes, ou um robô e uma pessoa, nunca pagam a mesma parcela nem emitem a mesma NF duas vezes.** A função de negócio guarda essa chave; o Asaas recebe a mesma chave como `idempotency_key` (já obrigatória em `asaas-proxy/index.ts:733-760`) |

### 1.7 Fila de saída e reprocessamento

- Saída para outros sistemas: **outbox com nova tentativa e "morto"**, o padrão que já existe em `Promo_Supply_V2/supabase/functions/process-outbox/index.ts:8-12,89-99` (espera 2ⁿ × 30 s, morto após 5, alerta por gatilho `alert_on_outbox_dead`) e em `Promo_Champions_V2.1/supabase/functions/webhook-outbox-drain/index.ts:18-20` (5 tentativas, com teste de contrato).
- Entrada: `tarefas-inbox`/`robos-inbox` com HMAC `x-webhook-signature` + `x-timestamp` (anexo de tarefas §2.3).
- Fila de reprocessamento visível: o modelo `crm_automation_reprocess_queue` do Singu (`max_retries`, `next_retry_at`, `last_error`; `Singu_V2/supabase/migrations/20260509175700_…sql:6-15`).
- **Painel de exceções por quadro:** robôs mortos, cartões bloqueados por trava, esperas vencidas. É a única tela que o coordenador precisa olhar todo dia quando o resto anda sozinho.

### 1.8 Registro e auditoria (RN-36)

- `robo_execucoes` e `robo_execucao_passos` são **só de inclusão**: sem UPDATE nem DELETE para nenhum papel (gatilho do banco recusa), guardados 5 anos e copiados para a trilha de auditoria selada por hora (plano 23, **[A CONSTRUIR]**).
- Cada passo guarda: robô e versão, gatilho, quem causou (colaborador do DP V3 ou "robô X"), valores **antes e depois**, resultado da trava (qual trava passou ou barrou), resposta da função externa (sem segredo), duração.
- **Linha do tempo no cartão:** "14:02 — Robô *Pagar PIX* (v3) pagou R$ 2.300,00 a XBZ, parcela 1/2, chave validada em 02/12; aprovado por Clarkson ao mover para Pagar". O colaborador vê o que o robô fez sem abrir outro sistema.

### 1.9 Ensaio, desligar e desfazer

- **Modo ensaio:** robô novo ou alterado roda **sem fazer nada** por um período (proposta: 5 dias úteis), gravando o que faria. O coordenador compara e liga. Robô `sensivel` não pula o ensaio.
- **Desligar:** por robô, por quadro, por sistema e por tipo de ação (ex.: "pagamento automático desligado" no Finance → os robôs de pagar voltam a só criar a tarefa). Um clique, com registro.
- **Desfazer** (botão na execução, até 24 h, pelo coordenador do quadro):

| Tipo de passo | Desfazer | Como |
|---|---|---|
| Mudar campo, mover cartão | **Sim**, se ninguém mexeu depois | Volta o valor/coluna anterior; grava "desfeito por" |
| Criar tarefa | **Sim** | Cancela a tarefa (vai para `cancelled` com motivo), no sistema dono |
| Emitir evento | **Compensa** | Emite o evento de correção (ex.: `pedido.alterado`); não "apaga" o que o outro sistema já fez |
| Mensagem enviada | **Não** | Só mensagem de correção, com modelo próprio |
| PIX/boleto pago | **Não** | Estorno = **novo** pedido de pagamento ao contrário, com a coordenadora financeira e motivo |
| NF autorizada | **Não pelo robô** | Cancelamento só pelo Faturamento, dentro do prazo legal (trava F8) |
| Corrida/coleta contratada | **Compensa** | Cancelar com motivo (taxa avisada) |

### 1.10 O que já existe de motor parecido (reaproveitar, não construir duas vezes)

Busca nas migrations de 15 repositórios por `automation|rule|workflow|outbox|queue|trigger` (06/12). Há **motor de regra em 8 sistemas**; nenhum dispara sozinho por mudança de etapa e grava passo a passo com trava. O `promo-tarefas` junta as melhores peças e as demais continuam fazendo o que fazem (podem emitir eventos para ele).

| Peça | Onde está (evidência) | Estado | O que vira no motor |
|---|---|---|---|
| **Formato da regra + tela de montagem + registro de execução** (gatilho `deal_created/stage_changed/activity_logged/scheduled/manual/no_activity_days`; condições `eq/neq/gt/lt/contains`; ações `create_task/send_notification/update_stage/log_activity/assign_owner/create_call_now_task`) | Champions: `supabase/migrations/20260416200128_…sql:2-46` (`automation_workflows`, `automation_runs`); `supabase/functions/execute-workflow/index.ts:5-31`, `actions.ts`; tela `src/pages/AutomationBuilder.tsx`; teste `src/hooks/automation/useAutomationWorkflows.test.tsx` | **[PARCIAL]**: só roda quando alguém aperta (`src/hooks/automation/useAutomationWorkflows.ts:205` chama a função); nenhum gatilho do banco o dispara ao mudar etapa | **Base do formato** de `robos` e da tela "Robôs" |
| Grafo com nó de aprovação e **segregação de funções** (quem pede não aprova) | Supply: `supabase/migrations/20260513190856_…sql:1-60` (`workflow_templates/nodes/edges/instances`, nós `start/end/approval/condition/action/delay`), `:89` `check_workflow_sod`; `supabase/functions/workflow-engine/index.ts:60-180`; teste `src/pages/admin/__tests__/WorkflowAdmin.monitoramento.test.tsx` | **[PARCIAL]**: inicia e aprova; os nós `condition`, `action` e `delay` não são executados | A checagem de segregação vira a trava D6; o desenho de grafo fica para fluxos longos |
| Pausa para aprovação humana, ramos condicionais e retomada | Fator X: `supabase/functions/workflow-engine-v2/index.ts:395-442` (`hitl_gate`, `conditional`) | **[CONSTRUÍDO, SEM TESTE]** (testes NÃO VERIFICADOS) | Modelo da ação A10 "pedir aprovação" |
| Outbox com nova tentativa e "morto" | Supply `process-outbox/index.ts:8-12,89-99`; Champions `webhook-outbox-drain` (contrato com teste) | **[CONSTRUÍDO]** (Champions) / **[CONSTRUÍDO, SEM TESTE]** (Supply; teste NÃO VERIFICADO) | Drenador da outbox do motor |
| Inbox com HMAC e chave única | Zapp `outbox_events` (`20261009012702_…sql:38-57`); Supply `_shared/idempotency.ts` | **[CONSTRUÍDO, SEM TESTE]** | `robos-inbox` |
| Fila de reprocessamento | Singu `crm_automation_reprocess_queue`; Estoki `job_queue` + `queue-process`/`queue-retry` (`20260713104838_…sql:3`); Finance `webhook_dlq` | **[PARCIAL]** (executores NÃO VERIFICADOS) | Botão "Reprocessar" |
| Gatilho "parado há N dias na etapa" (leve, moderado, crítico) | Champions `stage_inactivity_rules` (`20260723145227_…sql:1-14`) + tela `src/pages/AdminRegrasInatividade.tsx` + teste `src/hooks/useInactiveDeals.test.tsx` | **[CONSTRUÍDO]** | Gatilho G5 |
| Prazo e alerta por data | Supply `src/lib/kanbanSla.ts:1-44`; Zapp aviso a cada minuto `Zapp_Web_V2/supabase/migrations/20260928140100_tasks_notify_due_cron.sql:54` | **[CONSTRUÍDO]** | Vigia de prazos (G5) em horas úteis |
| Alçada configurável por empresa | Finance `src/components/contas-pagar/RegistrarPagamentoDialog.tsx:63-70` (`useConfiguracaoAprovacao(empresaDaAlcada)`), teste `__tests__/RegistrarPagamentoDialog.alcada.test.tsx:139`; Supply `approval_rules` (`20260111025047_…sql:2`, para **compra**) | **[PARCIAL]**: um aprovador a partir de um valor; sem a divisão Clarkson/Danila nem a soma do dia | Trava D5 |
| Regras na tela com log (Loggi `business_rules` + `RuleExecutionLogs.tsx`), Singu `automation_rules`, Zapp `automations`, Fator X `automation_rules`, DP `workflows_definicoes/etapas/execucoes` | evidência na lista de tabelas (06/12); Loggi `src/hooks/logistics/useBusinessRuleEngine.tsx` roda **no navegador** | **[PARCIAL]** | **Não são a base**: motor no navegador não serve para robô confiável. Continuam no seu escopo; migram para `robos` quando o quadro do sistema entrar no `promo-tarefas` |

---

## 2. Travas que nunca podem ser puladas

### 2.1 O princípio

1. **A trava mora na função que executa, no sistema dono, dentro do banco** (função `SECURITY DEFINER` com `SET search_path` e checagem de quem pede). Robô, tela, Zapp e admin passam pela mesma porta.
2. **Mover o cartão não basta.** Mover para "Pagar" **pede** o pagamento; quem paga é a função, depois de todas as travas.
3. **Trava que falha não some:** o cartão vai para "Bloqueado: <trava>" e o robô cria a tarefa de desbloqueio para quem resolve; a execução registra qual trava barrou.
4. **Nenhuma trava é configurável pela tela Robôs.** Mudar trava = PR no sistema dono, com o dono avisado.

### 2.2 "Mover para Pagar" no quadro Contas a Pagar do Finance

```
Arrastou o cartão para PAGAR
 ├─ T1 chave PIX = a cadastrada e validada no Singu?            não → Bloqueado: chave + tarefa "Validar chave"
 ├─ T2 titular da chave = CNPJ do fornecedor?                   não → Bloqueado: titular
 ├─ T3 chave trocada há < 24 h ou sem videochamada gravada?     sim → Bloqueado: troca de chave (até as duas condições)
 ├─ T4 fornecedor homologado? (provisório: só na entrega, ≤ R$ 5.000, 15 dias)   não → Bloqueado: homologação
 ├─ T5 gatilho da parcela cumprido? (saldo do fabricado: triagem.ok; liso: recebimento conferido;
 │      gravação externa: coleta liberada; importadora: a condição dela)        não → volta para "Futuras" (espera o evento)
 ├─ T6 há OCF aberta deste fornecedor/compra?                   sim → Bloqueado: OCF (saldo retido)
 ├─ T7 já existe pagamento desta compra:parcela?               sim → Bloqueado: duplicidade
 ├─ T8 alçada: quem moveu pode aprovar este valor?
 │      (≤ R$ 5.000: Clarkson ou Danila; > R$ 5.000: só Danila; soma do dia do mesmo fornecedor)
 │      ├─ sim → confirmação na tela (valor, fornecedor, chave, parcela) = APROVAÇÃO REGISTRADA
 │      └─ não → vai para "Aguardando aprovação" + tarefa para quem tem a alçada (o mover não paga)
 ├─ T9 quem aprova não é quem pediu (Compras nunca aprova)       senão → Aguardando aprovação de outra pessoa
 └─ tudo ok → pagar_pix com chave compra:parcela → "Pago" → comprovante anexado → pagamento.efetuado ao Supply
              falha no banco → "Não realizado" com motivo padronizado (nunca reenvia sozinho sem checar T7)
```

Se a pessoa que move **é** a aprovadora daquele valor, **mover = aprovar e pagar**, num único movimento com uma confirmação. Se não é, mover só leva o cartão até "Aguardando aprovação". Fonte das regras: `validacao/REGRAS-PAGAMENTO-FORNECEDOR.md` A1–A10, B1–B7, C3; DD-43; DD-48.

### 2.3 Travas por tipo de ação

**Dinheiro** — vale para qualquer saída (fornecedor, frete, comissão, vale, reembolso, devolução a cliente):

| # | Trava | Fonte |
|---|---|---|
| D1 | Só o Finance executa pagamento; robô de outro sistema só pede (`pagamento.solicitado`) | A1, D1 |
| D2 | Beneficiário cadastrado no Singu e **homologado** (coord. de compras ou diretor comercial); provisório só na entrega, até R$ 5.000, 1 compra, 15 dias, nunca antecipado | A6, A7 |
| D3 | Chave PIX = a cadastrada e validada; **titular = CNPJ do fornecedor**; mesma checagem para favorecido e CNPJ de boleto; a chave usada fica gravada no pagamento | A10 |
| D4 | Troca de chave: **24 h de espera E videochamada gravada** guardada para sempre na ficha do Singu; as duas valem juntas | A10, C3 |
| D5 | **Alçada registrada antes de pagar:** até R$ 5.000 Clarkson; acima, só Danila; sobre o total da OC e a soma do dia do mesmo fornecedor | A9, DD-43 |
| D6 | Quem pediu não aprova; Compras não aprova nem vê a visão do Financeiro | D1, DD-43; segregação: `check_workflow_sod` do Supply |
| D7 | Gatilho da parcela: sinal do fabricado até 50 %; **saldo só depois da triagem aprovada**; liso: recebimento conferido; gravação externa: coleta liberada; importadoras pela condição delas (XBZ/SPOT integral antes) | A3, A5, B1, DD-48 |
| D8 | **Sem OCF aberta**: saldo retido enquanto houver ocorrência do fornecedor | A4, RN-34 |
| D9 | Sem duplicidade: uma conta por parcela (`compra:parcela` única) e `idempotency_key` no banco; manual só fecha com comprovante | B1, B3 |
| D10 | Valor = o da parcela da OC, já abatido o crédito com o fornecedor | B7 (tolerância zero: proposta) |
| D11 | Empresa pagadora = a que o fornecedor exige (ex.: SPOT paga pela empresa que comprou) | B6 |
| D12 | **Sem teto de valor** (o robô não inventa teto; o de R$ 3.000 está revogado) | A8 |
| D13 | Recusa exige motivo e avisa quem pediu; sem aprovação o sistema não deixa marcar "pago" | B4 |
| D14 | Interruptor "pagamento automático" no Finance: desligado, os robôs só criam a tarefa | proposta |

**Fiscal (NF):**

| # | Trava | Fonte |
|---|---|---|
| F1 | Só o Finance (Faturamento) emite; o Estoki só pede (`pedido.completo`) | D1, regra 28 do anexo de tarefas |
| F2 | Pedido completo e conferido antes de emitir: contagem ≥ pedido ("não lacre a caixa", R-08); todos os itens chegaram (R-09) | BX-B2 R-08, R-09 |
| F3 | Natureza da operação = modo fiscal do pedido × empresa emissora × UF, da tabela `empresas` do Finance homologada com o contador; **não copiar o 4760**. Enquanto o conflito **RN-18 × D16** estiver aberto, a emissão **não é automática** (pessoa confirma) | D16, D18, BX-B2 D-05 |
| F4 | Emissora e certificado/token **da empresa certa** (hoje o Bling tem um token para 3 empresas: [DEFEITO] no herdeiro) | anexo Bitrix §1 item 8 |
| F5 | Quantidade e valor = os do pedido formalizado (a tiragem +2 % é compra, não faturamento) | DD-34 (proposta de leitura) |
| F6 | Cadastro do cliente completo vindo do Singu; entrega em outro CNPJ usa o endereço desse CNPJ | R-15 |
| F7 | Uma NF por `pedido:remessa` | idempotência |
| F8 | Cancelar NF só pelo Faturamento, com motivo, dentro do prazo legal; alerta às 20 h se ainda cancelável | FI-38 |
| F9 | **Portão:** sem `nf.autorizada`, Estoki e Loggi não despacham | regra 28–29 |
| F10 | NF de transporte com valor = ¼ do valor | DD-30 |

**Cancelamento:**

| # | Trava | Fonte |
|---|---|---|
| C1 | Depois de `compra.criada` o cliente não cancela; exceção só pelo **coordenador comercial**. **Robô nunca cancela pedido sozinho** | RN-11, A11 |
| C2 | Motivo obrigatório; **nada é excluído** (hoje o Supply deixa excluir pedido cancelado: `Promo_Supply_V2/src/features/pedidos/exclusaoPedido.ts:9` **[DEFEITO]**); histórico permanente | RN-11, RN-36 |
| C3 | Sinal pago vira **nota de crédito**, não estorno automático | A11 |
| C4 | Cancelar emite `pedido.cancelado` (#33) a todos; cada sistema mostra o custo do que já foi feito (compra paga, gravação feita) | malha #33 |
| C5 | Corrida/coleta: cancelar só com motivo, taxa avisada | `lalamove-api/index.ts:1000`, `src/lib/lalamoveReasons` |
| C6 | Pagamento enviado não se cancela: vira estorno = novo pagamento com a coordenadora financeira | D5 |

**Dados de cliente e mensagens:**

| # | Trava | Fonte |
|---|---|---|
| K1 | Cadastro é do **Singu**: robô de outro sistema não grava cliente/fornecedor, pede por evento; CNPJ gravado nunca é sobrescrito (divergência vai para revisão) | DD-03, P01 |
| K2 | Dono da carteira só muda pelo rodízio e pelas regras da carteira; robô não troca vendedor | DD-41, RN-19 |
| K3 | Mensagem a cliente só pelo Zapp, com **modelo aprovado**, na janela de horário, respeitando opt-out | RN-17, malha #41 |
| K4 | Só dado profissional; **nenhum robô exporta, baixa ou manda lista** de contatos | LGPD, regra "nenhuma informação sai do sistema" |
| K5 | Valor e dados de fornecedor de uma tarefa do Financeiro não vão para cópia/mensagem de quem não é do Financeiro (`campos_visiveis` por papel) | anexo de tarefas §2.4.6 |
| K6 | Mensagem ao fornecedor só pelo canal do cadastro; comprovante **uma vez só**, pelo Compras | B2 (o Bitrix mandava duas vezes: robôs 1746 + 3096) |
| K7 | Robô não formaliza pelo cliente: "pode fechar" no WhatsApp não é formalização | RN-24 |
| K8 | **Nunca dado pessoal ou financeiro em URL** (nome, telefone, chave PIX, favorecido, valor): chamada entre sistemas só por POST com o dado no **corpo assinado** (despachante do kit de eventos, RB-004); log de acesso não guarda corpo | Legado ensina: o robô `Enviar-Mensagem-Ordem-Compras-Fornecedor` do Bitrix manda `Nome`, `Telefone`, `Chave`, `Pix`, `Favorecido` e `Valor` na query string (GET) para o n8n (`validacao/bx2/ROBOS/ROBOS-2216.md:51,64`, valores mascarados); o mesmo com `Nome`/`Telefone` em `Enviar-Mensagem-Cotacao-LOG`, `Enviar-Comprovante-Pagamento`, `Enviar-Comprovante-fornecedor` e endereço em `Solicitar-Pedido-SPOT` — fica em log de servidor e de proxy. Não se conserta o legado (DD-90): é requisito do herdeiro (FA-57) |

**Operação física (estoque, produção, expedição):**

| # | Trava | Fonte |
|---|---|---|
| O1 | Material não anda sem bipe: robô não move cartão de estoque sem leitura | RN-33 |
| O2 | Chegou menos do que saiu → motorista retido até liberação; chegou mais → não finaliza | R-07 (BizProc 4578) |
| O3 | Contagem menor que o pedido → "não lacre a caixa" | R-08 (4618) |
| O4 | Quantidade ajustada − perdas < pedido → lote parado e reposição | R-10 (4706–4724), RN-13 |
| O5 | Primeira peça aprovada antes do lote | DD-39, DD-40 |
| O6 | Duas gravações não ocupam a mesma máquina no mesmo horário | `check_job_overlap` |
| O7 | Tudo passa pelo estoque; fornecedor não entrega direto na gravadora | D19, RN-33, BX-B2 D-04 |

### 2.4 Estado das travas no código (06/12)

| Travas | Estado | Evidência |
|---|---|---|
| D1 (Supply pede, Finance paga) | **[DEFEITO]** | O Supply cria o pagamento **dentro dele mesmo** (`Promo_Supply_V2/supabase/migrations/20261113122251_fix_gatilhos_solicitacao_pagamento_orcamento.sql:228`, `auto_create_pagamento_on_delivery`); evento #16 inexistente |
| D2 homologação | **[PARCIAL]** | `Singu_V2/supabase/migrations/20260110000002_baseline_compat_idempotente.sql:1367` (`suppliers.homologado`, `data_homologacao`); provisória e bloqueio no pagamento: sem resultado |
| D3, D4 chave PIX | **[A CONSTRUIR]** | Finance valida só o formato (`src/components/asaas/TransferenciaPixDialog.tsx:66`); Singu sem tabela de chave/troca; o fluxo n8n "PIX - Validacao" faz 3 `UPDATE` sem filtro **[DEFEITO]** (BX-B3 D3) |
| D5 alçada | **[PARCIAL]** | `RegistrarPagamentoDialog.tsx:63-70` + teste `alcada.test.tsx:139`: um aprovador acima de um valor, sem Clarkson/Danila nem soma do dia |
| D6 segregação | **[PARCIAL]** | `check_workflow_sod` existe só para o workflow de compra do Supply (`20260513190856_…sql:89`) |
| D7, D8 gatilho da parcela e OCF | **[A CONSTRUIR]** | `triagem.ok` (#22) inexistente; nenhuma tabela de ocorrência de fornecedor (só `ocorrencias_perda` no Estoki) |
| D9 duplicidade | **[PARCIAL]** | idempotência no Asaas (`asaas-proxy/index.ts:733-760`); chave `compra:parcela`: sem resultado |
| F1–F10 | **[A CONSTRUIR]** | emissão no V2 desligada (`NovaNFeForm.tsx:219,477`); CFOP fixo `'5102'` (`NovaNFeForm.tsx:64`) |
| C1–C3 | **[A CONSTRUIR]** / C2 **[DEFEITO]** | sem guarda de cancelamento no Champions (busca sem resultado); exclusão no Supply (`exclusaoPedido.ts:9`) |
| C5 | **[PARCIAL]** | motivo obrigatório só na tela (`Lalamove_V2/src/components/orders/OrderDetailModal.tsx:433`); a função aceita cancelar sem motivo e grava `USER_REQUESTED` (`Lalamove_V2/supabase/functions/lalamove-api/index.ts:1017`); aviso da taxa de cancelamento **[A CONSTRUIR]**; teste das razões em `Lalamove_V2/src/lib/__tests__/lalamoveReasons.test.ts` |
| K1 | **[A CONSTRUIR]** | sem índice único de CNPJ no Singu (`src/pages/cadastro/EmpresaForm.tsx:17`; 221 CNPJs repetidos) |
| K3 | **[A CONSTRUIR]** | gateway de mensagens do Zapp 0 de 102 etapas (malha #34) |
| K8 | **[PARCIAL]** | o kit de eventos já entrega por POST com corpo assinado (`promo-tarefas/edge/_shared/promo-tarefas/eventos.ts:78-104`, mesclado na promo-tarefas #3, RB-004); nenhum sistema adotou ainda (cada adoção é um cartão) |
| O2, O3 | **[PARCIAL]** / **[A CONSTRUIR]** | `Estoki_V2/supabase/functions/alerta-divergencia-fornecedor/index.ts:70` (só quantidade ≠ pedida); "não lacre": sem resultado |
| O4 | **[PARCIAL]** | perdas registradas (`Fast_Gravacoes_V2/supabase/migrations/20261129210000_production_losses_contador_atomico.sql`); regra "ajustada − perdas ≥ pedido": sem resultado |
| O6 | **[CONSTRUÍDO]** | `check_job_overlap` + teste `src/components/calendar/CalendarTimeline.test.tsx` |

---

## 3. Catálogo por sistema e por kanban

**Como ler.** Cada linha é uma coluna do quadro e o robô que roda nela. **Quem**: **AUTO** = 100 % automático; **GENTE** = decisão humana (o robô prepara, avisa, cobra e segue sozinho depois); **FÍSICO** = ato no chão (contar, gravar, embalar) registrado com bipe ou um clique. **Bitrix** = BizProc ou robô de etapa de origem (BX-B2). **Estado** = estado do robô no herdeiro (evento + lugar onde cai). "#n" = evento da malha (Parte 7 §3); "regra n" = regra do anexo de tarefas §3.

### 3.1 Promo Champions V2.1

**Quadro "Leads"** (herda Lead 1, BizProc 590 e os 7 robôs de aviso do Lead)

| Coluna | Robô | Quem | Bitrix | Passo | Estado (evidência) |
|---|---|---|---|---|---|
| Novo (fila do gestor) | Ao receber `lead.criado` (#1, só ligação **de entrada** de número que o Singu não conhece): cria o cartão, tarefa "Distribuir lead" ao coordenador comercial, prazo 1 h útil (regra 3) | GENTE (distribui, RN-06) | 590; robôs de aviso | P04–P05 | **[A CONSTRUIR]**: `lead.criado` tem 0 ocorrências em Zapp, Hello, Champions e Singu (BX-B3 §3) |
| Atribuído | Ao entrar: tarefa "Primeiro contato" ao closer, 1 h útil; vencido → coordenador; 10º dia → alerta; 15º dia → volta à fila | AUTO | robôs de aviso (1 dia / chefe em 3 dias; vale a RN-16/RN-20, BX-B2 D-02) | P05 | **[PARCIAL]**: `src/components/analytics/LeadSLAMonitor.tsx:40` (padrão 24 h, não 1 h) |
| Em contato | Ao mudar campo "qualificado": move para Convertido ou Descartado | GENTE | — | P05–P06 | **[A CONSTRUIR]** |
| Convertido | Ao entrar: cria a oportunidade no Funil; registra interação no Singu (DD-45) | AUTO | conversão do Lead | P06 | **[A CONSTRUIR]** (#35/#36 sem saída ao Singu) |
| Descartado | Motivo obrigatório; ligação de saída para fornecedor/transportadora nunca vira lead | AUTO | — | P05 | **[A CONSTRUIR]** |

**Quadro "Funil de vendas"** (herda Negócio 2 e o desenho do Follow Up 1954)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Oportunidade | Ao criar: dados da empresa e dono da carteira vindos do Singu | AUTO | 4534, 4536 | P06 | **[A CONSTRUIR]** (endereço/razão/IE no pedido: 0 ocorrências) |
| Orçamento em montagem (Gifts) | Prazo de montagem por prioridade (ALTA 4 h, MÉDIA 24 h, BAIXA 48 h); vencido → responsável + direção | GENTE (monta) | 4852 (escrito e desligado) | P07 | **[A CONSTRUIR]**; prazo depende da decisão D-07 do dono |
| Proposta enviada | Ao receber `orcamento.enviado` (#7): inicia a cadência de follow-up 4 h / 24 h / 48 h; aviso no 5º dia; para no 7º (RN-05) | AUTO | 4852, robô 1714 | P11–P12 | **[PARCIAL]**: `src/components/cadences/quote/EnrollQuoteCadenceDialog.tsx:30` |
| Negociação | Parado 3 dias úteis → tarefa ao closer (regra de inatividade) | GENTE | — | P12 | **[CONSTRUÍDO]** para o gatilho (`stage_inactivity_rules` + `useInactiveDeals.test.tsx`) |
| Aprovado pelo cliente | Ao receber `orcamento.aprovado` (#8): cria o pedido no quadro Pedido, número `NEG`, nº do orçamento | AUTO | robô 490, 4836–4842 | P13–P14 | **[PARCIAL]**: numeração **[CONSTRUÍDO]** (`supabase/migrations/20260706160203_…sql:225`); #8 só clique do vendedor |
| Perdido | Motivo obrigatório; empresa volta à carteira do Singu | GENTE | etapa [F] | P13 | **[PARCIAL]** (motivo de perda no funil, `PipelineBoard.tsx`) |

**Quadro "Pedido"** (herda funil 30 Emissão | Pedido, Visão 360º [42]/[1722] e Pós Venda [0])

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Validar dados | Cadastro incompleto → tarefa "Completar dados (Singu)" 4 h (regra 12); completo → avança | AUTO | 4536, 4538 | P15 | **[A CONSTRUIR]** |
| Crédito | 1ª venda ou restrição → `credito.solicitado` (#10); ao receber `credito.decidido` (#11) move sozinho | AUTO (decisão no Finance) | robô 1688, 4596/4598 | P16 | **[CONSTRUÍDO]** ida / **[CONSTRUÍDO, SEM TESTE]** volta (`Promo_Finance_V2/src/hooks/useAnalisesCredito.ts:146-175`) |
| Reprovado financeiro | Tarefa "negociar pagamento antecipado" (regra 10) | GENTE | 4598 | P16 | **[A CONSTRUIR]** (reprovado sem fluxo) |
| Aguardando formalização | Tarefa "formalizar por e-mail corporativo" (regra 11); "pode fechar" no WhatsApp gera só a tarefa (K7) | GENTE (confirma com o e-mail) | — | P17 | **[A CONSTRUIR]** |
| Formalizado | `pedido.formalizado` (#9) → Finance cobra o sinal (regra 13), Loggi data-limite (14), Design O.S. por item (15), Supply compra por item (16); grupo do item define o caminho (FABRICADO-PERSONALIZADO / FABRICADO-LISO / PRONTA ENTREGA-LISO); tiragem +2 % (+3 % vidro/porcelana) | AUTO | robôs 736, 1810; 4542/4544; 4518/4548 | P18–P21 | **[PARCIAL]**: só o Supply recebe, 1 evento por item, sem valor (malha #9); grupo e +2 % **[A CONSTRUIR]** (BX-B2 #24, #29) |
| Em produção | Espelho automático pelos eventos #15, #20–#25 (compra, coleta, triagem, gravação, manuseio) com prazo Normal / Risco / Atrasado; "onde está meu pedido" no Zapp (#42). **Trava:** produção só com o sinal pago (RN-07..09) | AUTO | 10 "Atualizar Etapas" (4628…) | P19–P33 | **[A CONSTRUIR]** (espinha da malha) |
| Expedido | Ao receber `pedido.despachado` (#29): aviso ao cliente pelo Zapp com rastreio | AUTO | robô 1500 | P37 | **[PARCIAL]** (status no Loggi, aviso pela Evolution direta) |
| Entregue | Ao receber `pedido.entregue` (#30): tarefa pós-venda e NPS (regra 30) | AUTO | Entregas 1234 | P39, P42 | **[PARCIAL]** (só dentro de Loggi/Lalamove/Estoki) |
| Pós-venda | NPS automático pelo Zapp; nota baixa → tarefa ao closer e ao coordenador | GENTE (conversa) | funil [0] Pós Venda | P42 | **[PARCIAL]** |
| Cancelamento solicitado | Só o coordenador comercial decide (C1); motivo; sinal vira nota de crédito; `pedido.cancelado` (#33) | GENTE | Pedidos Cancelados 1738 | P43 | **[A CONSTRUIR]** |

### 3.2 Promo Gifts V4 — quadro "Orçamentos" (herda Orçamento 7)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Solicitações | Ao criar: número `ORC-AAAAMMDD-NNNN`; contato vinculado; prazo de montagem (R-06) | AUTO | 4526/4528, 4504, 4852 | P07 | **[CONSTRUÍDO]** número (`supabase/migrations/20251214194907_…sql:123`) e contato (um por orçamento); prazo **[A CONSTRUIR]** |
| Fazendo | Desconto acima da alçada → bloqueia o envio e cria "Aprovar desconto" ao coordenador comercial, 2 h (regra 7) | GENTE | — | P07 | **[PARCIAL]**: tabela `discount_approval_requests` e status no `QuoteBuilderSummaryColumn.tsx:56`; evento e tarefa não existem |
| Solicitação de layout | `layout.solicitado` (#5): Design cria **um cartão de mockup por item**, responsável Coord. de Criação | AUTO | 4776, robô 522 | P08 | **[A CONSTRUIR]** (BX-B2 #25) |
| Revisão de layout | Volta sozinho quando **todos** os mockups do orçamento estão aprovados internamente; copia o mockup | AUTO | 4530, 4508, 4558 | P09 | **[PARCIAL]** (BX-B2 #20) |
| Correção de layout | Motivo obrigatório → cartão do item volta ao Design | GENTE | 4530 (limpa motivo) | P09 | **[A CONSTRUIR]** |
| Revisão PDF | Gera o PDF da proposta | GENTE (confere) | modelo de documento | P10 | **[DEFEITO]** proposta pronta (P10, Parte 3) |
| Enviar | `orcamento.criado`/`orcamento.enviado` ao Champions com itens; envio ao cliente pelo Zapp | AUTO | robô 1714 | P10–P11 | **[DEFEITO]**: `quote-sync-promo-champions/index.ts:16` aponta para o banco antigo (malha #4) |

### 3.3 Promo Design V2 — o primeiro quadro do Design

**Quadro "Criação"** (herda Artes 1114 e SPA 2284 Mockup)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Aguardando fila | Sem briefing → devolve ao vendedor com tarefa; 4 h sem designer → alerta à coordenação; prazo 8 h úteis (RN-16) | AUTO | 4810 (4 h/24 h corridas → vale 8 h úteis, D-01), robôs 754/764, 1734, 756 | P08 | **[A CONSTRUIR]**: Design sem quadro e sem nenhum `sla` em `src/` (BX-B2 #26) |
| Fila / prioridades | Distribui por rodízio entre designers livres ou a coordenação escolhe | GENTE (coordenação) | 754/764 | P08 | **[A CONSTRUIR]** |
| Em criação | Prazo do cartão; 2 h antes do fim → designer; vencido → coordenação | AUTO | 4810 | P08 | **[A CONSTRUIR]** |
| Aprovação coordenador | Tarefa "Revisão de layout" à Coord. de Criação | GENTE | robô 1734 da Artes 1114 só move para a aprovação do coordenador; **nenhum robô de Artes cria tarefa** — as 19 tarefas abertas de 11/2025 vieram de um robô que não existe mais; no CRM inteiro a única tarefa criada por robô é "Executar Triagem – {título}" (1478) (`validacao/bx2/VALIDACAO-TELAS.md` V-04, V-05) | P08 | **[A CONSTRUIR]** |
| Enviado ao vendedor | `layout.entregue` → Gifts volta o orçamento; tarefa ao closer (regra 6) | AUTO | 1786, 4530 | P09 | **[A CONSTRUIR]** |
| Aprovado pelo cliente | Link público grava a aprovação e emite `mockup.aprovado` (#6) | AUTO | — | P09 | **[PARCIAL]**: `src/features/mockup/pages/ClientApprovalPage.tsx:6` grava e não avisa ninguém |

**Quadro "Fechamento de O.S."** (herda O.S 1118)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Solicitações | `os.aberta` (#12): cria o cartão por item; quantidade ajustada = vendida × 1,02 arredondada para cima | AUTO | 4518, robô 1810 | P20 | **[A CONSTRUIR]** (malha #12; `1.02` sem resultado) |
| Programado / Urgente / Diário | Ordena pela data-limite do pedido; prazo no mesmo dia útil (C2-10, a confirmar) | AUTO | etapas da 1118 | P20 | **[A CONSTRUIR]** |
| Realizando | — | GENTE (arte-final) | — | P20 | — |
| Aprovação compras | Fabricado: `os.aprovada_compras` (#14) do Supply antes da compra | GENTE (Compras) | etapa "Aprovação Compras" | P20–P21 | **[A CONSTRUIR]** |
| Finalizado | `os.fechada` (#13): Fast "Aceitar O.S." (regra 18), Supply "Liberar compra do fabricado" (regra 17), com arte, mockup, cores e nº do pedido | AUTO | 3078, 1458 | P20→P31 | **[PARCIAL]**: ao Fast sem arte nem nº do pedido; ao Supply desligado em 03/12 (PND-10) |

### 3.4 Promo Supply V2 — quadro "Compras"

(herda Solicitação Revenda 2212, Cotação 1998/2074, Ordem 2216, Gestão 1186, Acompanhamento 2226/1440, O.S. Fabricação 1444; colunas atuais em `src/pages/kanban/KanbanWorkflow.tsx:17-23`)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Solicitações | Ao receber o item (#9): tiragem +2 % (+3 %), fornecedores principal e secundários do produto, prazo de cotação 8 h úteis; fornecedor não homologado fica fora | AUTO | 4546, 4548, 4550, 4582, robô 1810 | P21 | **[PARCIAL]** (malha #9: 284 itens parados na triagem) |
| Cotação | `cotar_fornecedor`: com API (XBZ, SPOT/Stricker, Asia) pede preço e estoque; os demais recebem pedido de cotação pelo Zapp (lista de transmissão); gravadora pela técnica; ranking mais barato / mais rápido | AUTO | 4600, 4604, 4608, 4612, etapas "Cotação Automática/Semi", "Ranking" | P21, P32b | **[PARCIAL]**: valor total ↔ unitário **[CONSTRUÍDO, SEM TESTE]**; cotação por API e por técnica **[A CONSTRUIR]** |
| Fornecedor selecionado | Escolha automática só onde o coordenador de compras deixou (ex.: pronta entrega liso a preço de tabela); fabricado sempre por pessoa. Gera a OC; `compra.emitida` (#15) | GENTE (fabricado) / AUTO (regra) | robô 2468, 4730 | P21–P22 | **[PARCIAL]** (geração da OC existe; #15 **[A CONSTRUIR]**) |
| Ordem emitida | Envia o pedido ao fornecedor pelo Zapp; `pagamento.solicitado` (#16) com todas as parcelas e o gatilho de cada uma → Finance (regra 1) | AUTO | robô 3066 → 1136; 4566 | P22–P23 | **[DEFEITO]**: pagamento criado dentro do Supply (`…20261113122251_…sql:228`) |
| Pago pelo Finance | Ao receber `pagamento.efetuado` (#17): move e **envia o comprovante ao fornecedor pelo Zapp, uma vez**, em nome do comprador; prazo de produção conta do aceite | AUTO | robôs 1746/3096 (mandavam 2 vezes) | P23–P24 | **[A CONSTRUIR]** (malha #17) |
| Em produção no fornecedor | Prazo Normal / Risco / Atrasado; risco → cobrança automática ao fornecedor pelo Zapp; atrasado → tarefa ao comprador | AUTO | funil 1440 | P24 | **[PARCIAL]**: alerta por data **[CONSTRUÍDO]** (`src/lib/kanbanSla.ts` + 3 testes); cobrança pelo Zapp **[A CONSTRUIR]** |
| Primeira peça | `compra.primeira_peca_pronta` → "Aprovar primeira peça" ao closer e à Coord. de Criação (cliente quando DD-40) | GENTE | etapa "Aprovação Peça Piloto" | P24 | **[A CONSTRUIR]** (malha #23) |
| Liberado para coleta | `compra.coleta_autorizada` (#18) → Loggi "Planejar coleta" (regra 20); importadora só depois do pagamento integral | AUTO | robôs 2454, 3074 | P25 | **[A CONSTRUIR]** |
| Pendências / OCF | Ao receber divergência (#21): "Comunicar OCF ao fornecedor" 4 h (regra 22); OCF aberta segura o saldo (D8) | GENTE | etapa "Pendências" | P28, P43 | **[PARCIAL]**: aviso por e-mail no Estoki; sem registro de OCF |
| Cancelamento solicitado | C1–C3; nunca excluir | GENTE | 1738 | P43 | **[DEFEITO]** (`exclusaoPedido.ts:9`) |

### 3.5 Fast Gravações V2

**Quadro "Gravação"** (colunas atuais `src/pages/KanbanBoard.tsx:39-50`: Na Fila → No Jeito → Agendado → Em Produção → Finalizado; exceções Pausado, Atrasado, Retrabalho; herda Planejamento + 10 estúdios)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Na fila | `os.fechada` → "Aceitar ou devolver O.S." (regra 18) | GENTE (Coord. de Gravação) | "Criar Agendamento" | P31 | **[PARCIAL]** |
| No jeito | Ao receber `triagem.ok` (#22) do item: material disponível; quantidade ajustada +2 % | AUTO | 10 "Adicionar Tiragem" | P31 | **[A CONSTRUIR]** |
| Agendado | `agendar_maquina` sugere máquina e horário livres; coordenação confirma com 1 clique (ou automático pela regra) | GENTE (1 clique) | etapas "Material Agendado / Urgente / Diária"; Booking (50 estações) | P31 | **[CONSTRUÍDO]** agenda e trava; 50 estações e horário com fuso **[A CONSTRUIR]** |
| Em produção | `gravacao.iniciada`; primeira peça com foto → aprovação (DD-39) | FÍSICO + GENTE | "Aprovação Peça Piloto" | P32 | **[A CONSTRUIR]** (malha #23) |
| (campo Perdas) | Ao mudar perdas: ajustada − perdas ≥ pedido → segue; senão Pausado + "Repor peças" ao Compras; acima de 2 % → gravador repõe ou abate | AUTO | 4706–4724 | P32, RN-13 | **[PARCIAL]** (registro de perdas existe; regra não) |
| Finalizado | `gravacao.concluida` (#24) → Manuseio (regra 26) + espelho no pedido | AUTO | 4628… "Atualizar Etapas" | P32–P33 | **[PARCIAL]**: só interno (`supabase/migrations/20260723125433_…sql:217` cria `packaging_tasks`) |
| Atrasado | Ao vencer o fim previsto: move para Atrasado e avisa coordenação e closer | AUTO | — | P32 | **[PARCIAL]** (coluna de exceção existe; aviso não) |

**Quadro "Manuseio"** (time próprio; herda o desenho da 1518, que nunca recebeu cartão)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Fila | Recebe da gravação (regra 26) ou, para item liso, direto de `triagem.ok` | AUTO | funil Planejamento \| Times | P33 | **[PARCIAL]** |
| Em manuseio | Checklist de embalagem obrigatório; prazo 8 h (plano-D51, pendente) | FÍSICO | — | P33 | **[PARCIAL]** (`packaging_checklist_items` existe) |
| Finalizado | `manuseio.concluido` (#25) → Loggi "Programar expedição" + Estoki "Conferir pedido completo" (regra 27); presente/brinde → "inserir presente na caixa" | AUTO | 4616 | P33–P34 | **[PARCIAL]**: só interno (`20260723142509_…sql:18` cria `shipments`) |

### 3.6 Estoki V2

**Quadro "Expedição – Entrada"** (herda 1502, 1478, 2178)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Em trânsito | Ao receber `coleta.realizada` (#20): cria o cartão com volumes a caminho | AUTO | robô 1018 | P28 | **[A CONSTRUIR]** |
| Remessa recebida | Bipar volumes (aceite em 15 min, RN-35); falta → motorista retido + alerta aos papéis do Estoki; sobra → não finaliza; igual → grava "100 % auditado" | FÍSICO + AUTO | 4578, robô 1534 "Confirmar o Recebimento" | P28 | **[PARCIAL]**: `supabase/functions/alerta-divergencia-fornecedor/index.ts:70` |
| Divergência | "Comunicar OCF" ao Supply (regra 22) | AUTO | 4578 | P28 | **[PARCIAL]** |
| Conferido | `recebimento.conferido` (#21) → Triagem (regra 23) | AUTO | etapa "Remessa Conferida \| Liberado" | P28–P29 | **[PARCIAL]** (estado só interno) |

**Quadro "Triagem"** (herda 1482 e 2178 Triagem \| Itens)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Programada / Urgente / Diária | Ordena pela data-limite do pedido; prazo 8 h (plano-D51, pendente) | AUTO | etapas da 2178 | P29 | **[PARCIAL]** (tabela `tarefas`, tipo triagem: `src/types/tarefas.ts:2-11`) |
| Em triagem | Amostragem AQL | FÍSICO | — | P29 | **[PARCIAL]** (`src/features/quality/components/__tests__/amostragemUtils.test.ts`) |
| Relatório final | Calcula defeitos, aprovados e o que falta gravar | AUTO | 4762 (com defeito na repescagem: não copiar) | P29 | **[A CONSTRUIR]** |
| Aprovadas | `triagem.ok` (#22) → Finance libera o saldo do fabricado (regra 24), Fast agenda (25), Supply e Champions | AUTO | — | P29→P23, P31 | **[A CONSTRUIR]** |
| Reprovadas | Troca (OCF + Supply) ou conserto interno (quadro Conserto, herda 1744) | GENTE (troca × conserto) | 4762 | P29, P43 | **[A CONSTRUIR]** |

**Quadro "Expedição – Saída"** (herda 1506 e Box 1510)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Liberado para expedição | Recebe de `manuseio.concluido` | AUTO | 4614 | P34 | **[PARCIAL]** |
| Contagem | Contagem < pedido → "não lacre a caixa, recontagem" | FÍSICO + AUTO | 4618 | P34 | **[A CONSTRUIR]** |
| Pedido completo | Todos os itens chegaram → `pedido.completo` → Faturamento (regra 28); volumes = soma das caixas PP…GG | AUTO | 4616, 4622 | P34 | **[PARCIAL]**: `supabase/functions/picking-confirm/index.ts:181`; soma de caixas **[A CONSTRUIR]** |
| Aguardando NF | **Portão F9**; ao receber `nf.autorizada` (#26): etiquetas e `romaneio.pronto` (#28) ao Loggi | AUTO | robôs 1202/1242 pedem a NF ao n8n (o 1202 na URL de teste `webhook-test/nfe-bling`) e 1206/1246 avisam a Expedição Saídas 1506 e o Acompanhamento 1230; os 1148/1238 só gravam "frete PRÓPRIO" quando não há transportadora e não criam boleto (`validacao/bx2/VALIDACAO-TELAS.md` V-21) | P36 | **[A CONSTRUIR]** |
| Box / pronto para coleta | Endereço de box | FÍSICO | Box 1510 | P37 | **[PARCIAL]** |
| Coletado | Bipe na coleta → `pedido.despachado` | FÍSICO + AUTO | "Material Coletado" | P37 | **[PARCIAL]** |

### 3.7 Loggi Flow V2 — quadro "Logística" (com Lalamove V2 por dentro)

(herda Planejamento 1452, Cotação 1218, Coletas 1222, Acompanhamento 1230, Entregas 1234, Pagamentos Log 1226)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Solicitações | Recebe `compra.coleta_autorizada` (entrada), `pedido.formalizado` (data-limite, regra 14) e `manuseio.concluido` (saída, regra 27) | AUTO | robôs 2268, 2274 | P19, P25, P35 | **[A CONSTRUIR]** |
| Cotação | `cotar_frete` em todas as transportadoras + ranking; NF de transporte = ¼ do valor; compra SPOT abaixo de R$ 499,99 → coleta (critério do Loggi, D-08) | AUTO | 4758, 4750, 4732; robôs 1094–1110 | P26, P35 | **[PARCIAL]**: ranking **[CONSTRUÍDO]**; ¼ e regra SPOT **[A CONSTRUIR]** |
| Transporte selecionado | Escolha pela regra (mais barato dentro do prazo); nenhuma atende → tarefa à logística; `frete.selecionado` (#27) | AUTO / GENTE (exceção) | robô 1110 | P26, P35 | **[PARCIAL]** (escolha não grava nem avisa) |
| Coleta agendada | Transportadora: agenda pela API quando houver; interna: `pedir_corrida` no Lalamove | AUTO | Coletas 1222, robô 1018 | P27 | **[CONSTRUÍDO]** Lalamove (`lalamove-api/index.ts:364`); transportadora NÃO VERIFICADO |
| Coletado | Conferência de volumes na coleta | FÍSICO | — | P27 | **[CONSTRUÍDO]** (`src/components/coletas/PickupConference.tsx:60` + teste) |
| Em trânsito (normal / risco / atrasado) | Rastreio a cada 2 h; risco → aviso ao cliente e ao closer pelo Zapp; atrasado → tarefa à logística | AUTO | robôs 1488/1490/1492, 1500 | P38 | **[PARCIAL]** (rastreio Rodonaves existe; aviso pela Evolution direta) |
| Entregue | Comprovante → `pedido.entregue` (#30) | AUTO | Entregas 1234 | P39 | **[PARCIAL]** |
| Frete a pagar | CT-e × cotação: igual → `pagamento.solicitado` de frete ao Finance; diferente → tarefa à logística | AUTO / GENTE (divergência) | Pagamentos Log 1226 | P41 | **[A CONSTRUIR]** |

**Lalamove V2 — "Corridas"** (herda 1690 e as **16 etapas com robô** da corrida: 11 no funil 730 "Automático" + 5 no 876 "Agendamentos"; `validacao/bx2/VALIDACAO-TELAS.md` V-19): Solicitações (AUTO, de `corrida.solicitada` #19) → Agrupar pedidos (AUTO, por região e janela — proposta) → Cotação e pedido (AUTO, **[CONSTRUÍDO]**) → Encontrando motorista → A caminho → Coletado → Entregue (AUTO, `COMPLETED` + foto). Trocar motorista, taxa de urgência e cancelar: GENTE com motivo (**[CONSTRUÍDO]** / **[CONSTRUÍDO, SEM TESTE]**, `src/components/orders/OrderDetailModal.tsx:60-106`). Parado ou fora de rota → alerta à logística (**[A CONSTRUIR]**). Integração única Loggi ↔ Lalamove: **[A CONSTRUIR]** (malha #19). O processo 1306 travado desde 11/03/2026 não se herda.

### 3.8 Promo Finance V2

**Quadro "Contas a Pagar"** (herda 1136 PIX e Boletos, 1878 Futuras, 1752 Créditos)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Futuras / aguardando gatilho | Parcela cujo gatilho não chegou (saldo do fabricado espera `triagem.ok`; liso espera recebimento) — o evento a move sozinha | AUTO | 1878 | P23 | **[A CONSTRUIR]** |
| Solicitação (urgente / diária) | Ao receber `pagamento.solicitado` (#16): monta parcela, vencimento, empresa pagadora, abate crédito do fornecedor; checa D2, D7, D8, D9 | AUTO | robô 3066 | P23 | **[A CONSTRUIR]** |
| Validar chave | D3/D4 automáticas; chave nova → Bloqueado + "Validar chave por videochamada" | AUTO (trava) / GENTE (vídeo, só na troca) | robô 2028 (só depois do pagamento aprovado; senão volta à etapa anterior) → fluxo n8n "PIX - Validacao" (`pix-validar`) → **o n8n** inicia o BizProc 4764 (chave nova: validação em Compras) ou 4766 (chave bloqueada); nenhum robô chama 4764/4766 (`validacao/bx2/VALIDACAO-TELAS.md` V-13, V-37; `validacao/n8n/N8N-N3.md` #219). Saem da TI (D-03) | P23 | **[A CONSTRUIR]**; n8n atual **[DEFEITO]** |
| Aguardando aprovação | Tarefa pela alçada: Clarkson até R$ 5.000, Danila acima (soma do dia) | GENTE | robôs 1270/1272 (teto revogado) | P23 | **[PARCIAL]** (`RegistrarPagamentoDialog.tsx:63-70`) |
| **Pagar** | **Mover = aprovar** se quem move tem a alçada; `pagar_pix`/`pagar_boleto` com a chave `compra:parcela` (§2.2) | GENTE (1 movimento) → AUTO | etapas "Pagamento Autorizado / Automático" | P23 | **[PARCIAL]** (`asaas-proxy/index.ts:732-800` sem travas) |
| Pago | Comprovante obrigatório; `pagamento.efetuado` (#17) ao Supply | AUTO | "Pagamento Realizado", "Enviar Comprovante" | P23 | **[A CONSTRUIR]** |
| Não realizado | Motivo padronizado; tarefa ao analista; nova tentativa só depois de checar duplicidade | GENTE | "Pagamento Não Realizado" | P23 | **[A CONSTRUIR]** |
| Arquivado | Conciliação com o extrato | AUTO | "Arquivar Comprovante", Conciliação 1432 | P23, P40 | **[PARCIAL]** (tabela `regras_conciliacao`; executor NÃO VERIFICADO) |
| (agenda) | Toda segunda 07 h: contas da semana ao Financeiro pelo Zapp (#45) | AUTO | — | — | **[A CONSTRUIR]** |

Também entram neste quadro, com as mesmas travas: frete (P41), comissão (`comissao.apurada` #32), vale (plano-D26) e reembolso.

**Quadro "Contas a Receber"** (herda 1238 Boleto, Status Pagamento [1452], Análise de Cadastro 2006)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Análise de crédito | `credito.solicitado` → tarefa 2 h úteis à analista de crédito; decisão → `credito.decidido` | GENTE | robô 1688, 4596/4598 | P16 | **[PARCIAL]** (fila `/credito` existe; tarefa com prazo não) |
| Emitir cobrança | `pedido.formalizado` → `gerar_cobranca` do sinal no Asaas e envio ao cliente pelo Zapp | AUTO | Boleto 1238 (49 de 82 emissões já eram automáticas) | P19 | **[A CONSTRUIR]** (PRs abertas Champions #1079 e Finance #750/#776 — a #770 foi fechada sem merge em 06/12; #750 e #776 criam funções diferentes para o mesmo evento, escolher uma antes de mesclar; regra 13) |
| Aguardando → vence na semana → vence hoje → vencido 1/3/7 dias | Movimento pela data; aviso ao cliente e ao vendedor da carteira 1 dia antes, no dia e em atraso (regra 31) | AUTO | funil [1452] | P40 | **[PARCIAL]**: colunas por vencimento sem arrastar (`src/components/contas-receber/ContasReceberKanban.tsx`); régua agendada sem Zapp |
| Inadimplente | Tarefa de cobrança humana; bloqueia novo crédito | GENTE | "Inadimplente" | P40 | **[A CONSTRUIR]** |
| Pago | `titulo.pago` (#31): baixa, conciliação; sinal pago libera a produção | AUTO | "Boletos Pagos" | P19, P40 | **[A CONSTRUIR]** |

**Quadro "Faturamento"** (herda NF 1474/1470)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Solicitações de NF | Recebe `pedido.completo` (regra 28) | AUTO | robô 1110 (→ NF) | P36 | **[A CONSTRUIR]** |
| Validação | Travas F2–F7 automáticas; falha → tarefa ao Faturamento | AUTO (trava) | "Validação Tiragem Valores"; 4760 (não copiar) | P36 | **[A CONSTRUIR]** |
| Emissão | `emitir_nf` automática quando a validação passa **e** o conflito RN-18 × D16 está decidido; até lá, 1 clique do Faturamento | GENTE (fase inicial) → AUTO | "Emissão Automática / Manual" | P36 | **[A CONSTRUIR]** (`NovaNFeForm.tsx:219,477`) |
| NF emitida | `nf.autorizada` (#26) → Estoki e Loggi; 20 h: alerta se ainda cancelável | AUTO | robôs 1206/1246 (aviso de NF emitida à 1506 e à 1230); emissão pelos 1202/1242; os 1148/1238 só gravam o frete (`validacao/bx2/VALIDACAO-TELAS.md` V-21) | P36–P37 | **[A CONSTRUIR]** |
| Enviar ao cliente | Depois de `pedido.entregue`: NF de venda e boleto pelo Zapp/e-mail (regra 30) | AUTO | "Enviar Cliente" | P40 | **[A CONSTRUIR]** |
| (agenda) | Semanal: entregues sem faturamento (#45) | AUTO | — | P40 | **[A CONSTRUIR]** |

### 3.9 Singu V2

**Quadro "Cadastro e homologação"** (herda 1316, 1320, 1324, 1328 e Prospecção \| Fornecedores 1806)

| Coluna | Robô | Quem | Bitrix | Passo | Estado |
|---|---|---|---|---|---|
| Entrada | Recebe do Lux (`empresa.icp_captada` #2), do site e manual | AUTO | funis "Filtro \| Seleção" | P01 | **[A CONSTRUIR]** |
| Consulta CNPJ | `consultar_cnpj` (Receita/CNPJá/Sintegra); o nome e o "Sobre" nossos não são sobrescritos | AUTO | 4482/4484/4486, "Automação \| CNPJá" | P01, P15 | **[A CONSTRUIR]** |
| Verificar duplicidade | Procura pelo CNPJ com e sem pontuação, nome no CRM e razão social; achou → só completa | AUTO | "Verificar \| Duplicidade" | P01 | **[A CONSTRUIR]** (sem índice único; 221 CNPJs repetidos) |
| Homologação (fornecedor) | Prepara o dossiê sozinho (Receita, Escavador, financeira, Street View, Reclame Aqui); decide o coord. de compras **ou** o diretor comercial; provisória vence em 15 dias → bloqueia | GENTE (decide) / AUTO (dossiê) | 1806 (10 etapas de validação) | P21, A6–A7 | **[PARCIAL]** (`suppliers.homologado`) |
| (campo chave PIX) | Ao mudar: `fornecedor.chave_pix.trocada` (#44), bloqueio de 24 h, tarefa de videochamada ao Financeiro; gravação na ficha; `…validada` libera | AUTO + GENTE (vídeo) | 4764/4766 | P23 | **[A CONSTRUIR]** |
| Cadastrado / Já existia / Pendência | Contato novo herda o dono da empresa; `empresa.criada`/`cliente.atualizado` (#3) | AUTO | 4738, 4490 | P01–P02 | **[A CONSTRUIR]** (Singu sem outbox, V4-14) |

**Quadro "Carteira"** (P02/P45): Prospect → Em rodízio (`rotacionar_carteira`, **[CONSTRUÍDO, SEM TESTE]**) → Na carteira, protegida → Proteção vencendo (avisos a 90, 60, 30 e 15 dias pelo Zapp; teto de 100 por semana; **[A CONSTRUIR]**, malha #40) → Ex-cliente / volta ao rodízio (AUTO no vencimento; GENTE só em disputa, plano-D39). Histórico da carteira: **[CONSTRUÍDO, SEM TESTE]** (`src/hooks/useCarteira.ts:140`). Bitrix: 4488, 4490, 4738.

### 3.10 Departamento Pessoal V3

| Quadro · coluna | Robô | Quem | Bitrix | Estado |
|---|---|---|---|---|
| Admissão · Solicitação de vaga | Aprovação do chefe → diretor | GENTE | lista 2019 (aprovação), "Solicitação de Contratação" | **[PARCIAL]** (vagas: `supabase/migrations/20260402112748_…sql:3`) |
| Admissão · etapas com checklist | Checklist obrigatório por etapa | GENTE | Contratação 1556 | **[CONSTRUÍDO]** (`src/components/admissoes/AdmissoesKanban.tsx` + teste) |
| Admissão · Concluída | `colaborador.criado` (#39) → criar acessos em todos os sistemas; perfil do Zapp pelo cargo (RN-30) | AUTO | — | **[PARCIAL]** (`disparo-webhooks` sem assinante) |
| Desligamento · Solicitado | `colaborador.desligado` → revogar acessos, transferir carteira (RN-19), redistribuir tarefas abertas ao coordenador | AUTO (TI confirma) | — | **[A CONSTRUIR]** |
| Ausências / férias · Aprovada | Aprovação chefe → RH → diretor; ao aprovar: calendário e **redistribuição automática das tarefas do ausente** | GENTE (aprova) / AUTO | Férias 1258, lista 27 | **[PARCIAL]** (férias com aprovação; redistribuição não) |
| Vales · Em aberto | Pedido → `pagamento.solicitado` ao Finance | AUTO | Folha 1798 | **[PARCIAL]** (tabelas de vale no DP) |
| (feriados) | Fonte única dos prazos de todos os robôs | AUTO | — | **[CONSTRUÍDO]** (`feriados`, `eh_dia_util_br`) |

### 3.11 Zapp Web V2

O Zapp não é dono de quadro de negócio; ele é a **saída de todas as mensagens** dos robôs e a tela "Minhas tarefas".

| Peça | Robô | Quem | Bitrix | Estado |
|---|---|---|---|---|
| Gateway de mensagens (ação A5) | Recebe pedido de envio assinado, aplica modelo, janela de horário e opt-out, devolve `mensagem.status` (#34) | AUTO | 4556, 4566, 4602 (Whatcrm/e-mail) | **[A CONSTRUIR]** (0 de 102 etapas; `public-api` responde 410) |
| Minhas tarefas | Avisos pela régua de prazos; conclusão por evento | AUTO | — | **[CONSTRUÍDO]** aviso a cada minuto (`Zapp_Web_V2/supabase/migrations/20260928140100_tasks_notify_due_cron.sql:54`); cópia dos sistemas **[A CONSTRUIR]** |
| Conversa → tarefa | "Promessa vira tarefa"; "Criar tarefa para…" outro time | GENTE (1 clique) | — | **[CONSTRUÍDO]** promessa (`PromessaTarefaRascunho.tsx`); replicar **[A CONSTRUIR]** |
| "Pode fechar" no WhatsApp | `zapp.aceite.intencao` → tarefa ao closer pedir o e-mail de formalização (K7) | AUTO | — | **[A CONSTRUIR]** |
| Encerramento e satisfação | Encerra conversa parada; pesquisa CSAT | AUTO | Canal Aberto | **[CONSTRUÍDO]** (`auto-close-conversations/index.test.ts`, `CSATAutoConfig.test.tsx`) |

### 3.12 Contagem do catálogo

**122 linhas de robô em 21 quadros de 12 sistemas** (120 linhas de tabela + Lalamove e Carteira, escritos em texto, uma linha cada). Pela primeira marca de cada linha: **[CONSTRUÍDO] 12 · [CONSTRUÍDO, SEM TESTE] 1 · [PARCIAL] 47 · [A CONSTRUIR] 57 · [DEFEITO] 4** · 1 coluna sem robô (Realizando, no Design). Por quem decide (primeira marca): **AUTO 80 (66 %) · GENTE 34 (28 %)** — crédito, desconto, arte, fornecedor do fabricado, primeira peça, troca × conserto, alçada de pagamento, homologação, cancelamento — **· FÍSICO 8 (7 %)** — bipe, contagem, gravação, embalagem.

---

## 4. Quantas tarefas manuais por pedido somem

**Pedido-padrão da estimativa:** 2 itens (1 fabricado personalizado comprado com sinal e saldo, 1 pronta entrega de importadora com gravação interna), cliente recorrente, frete por transportadora. "Toque" = mover cartão, digitar ou copiar dado, mandar mensagem, cobrar alguém ou decidir. **Antes** = cadeia do Bitrix (BX-B2 §2.4, cadeias A–D: robôs de etapa + 81 BizProc manuais + chat/WhatsApp). **Depois** = com os robôs da §3. **Estimativa, não medição.**

| Fase | Passos | Antes | Depois | O que sobra para gente |
|---|---|---|---|---|
| Lead e orçamento | P03–P13 | 16 | 5 | Distribuir o lead, montar o orçamento, criar a arte, aprovar a arte, revisar e enviar |
| Pedido, crédito e formalização | P14–P19 | 12 | 2 | Decidir crédito (quando exigido) e confirmar a formalização |
| O.S. e compra | P20–P22 | 19 | 4 | Fechar a O.S., escolher o fornecedor do fabricado, aprovar O.S. para compra, confirmar o pedido com o fornecedor do fabricado |
| Pagamento (3 parcelas) | P23 | 27 | 3 | **Um movimento por parcela** (mover = aprovar e pagar) |
| Fornecedor, primeira peça e coleta | P24–P27 | 15 | 3 | Aprovar a primeira peça e tratar exceção de frete |
| Recebimento, triagem e armazenagem | P28–P30 | 12 | 3 | Bipar, triar e guardar (físicos) |
| Gravação e manuseio | P31–P33 | 24 | 10 | Confirmar agenda, gravar, primeira peça, perdas, embalar (5 por item) |
| Expedição, NF, transporte e entrega | P34–P39 | 22 | 4 | Contar e lacrar, liberar a NF (fase inicial), entregar ao motorista |
| Cobrança, frete, pós-venda e comissão | P40–P45 | 11 | 3 | Aprovar frete e comissão; conversa de pós-venda |
| **Total** | | **~158** | **~37** | **−121 toques (−77 %)**: dos 37, ~19 são decisões e ~15 são atos físicos |

**Em horas (ilustração):** com ~2 minutos por toque, são **~4 horas de trabalho a menos por pedido**. Com 100 pedidos por mês seriam ~400 horas, **cerca de 2,5 pessoas em tempo integral**. O volume real de pedidos por mês é **NÃO MEDIDO** neste anexo.

**Quem deixa de ter trabalho repetitivo:**

| Papel | Repetitivo hoje (fonte) | O robô assume | Sobra |
|---|---|---|---|
| Diretor | Delega tarefas avulsas (107 desde 01/10, BX-B3 §2.2); recebe as escaladas do 4810 e do 4852; aprova por último nas listas | Escalada só por exceção; tarefas de rotina viram robô | Painel de exceções; 2ª aprovação de robô sensível |
| Coord. TI/Processos | Valida chave PIX com print (4764/4766); recebe os alertas de recebimento e expedição escritos para "Andressinha" (4578, 4618) | Tudo sai dele (D-03): PIX no Finance, alertas aos papéis do Estoki | Nada de rotina |
| Analista Financeiro (Clarkson) | ~9 toques por parcela (solicitar, validar, aprovar, pagar, anexar, enviar, arquivar, mover); cobrança por telefone (o financeiro fez 731 ligações desde 01/11) | Monta o cartão, confere as travas, paga, anexa, avisa o Supply; régua de cobrança automática | **1 movimento por parcela até R$ 5.000**; cobrança só do inadimplente |
| Coord. Financeira (Danila) | Aprovações acima do teto antigo | Dossiê pronto no cartão | Aprovar acima de R$ 5.000; troca de chave; estorno |
| Analista de crédito | Fila sem prazo | Fila com prazo de 2 h e dados do Singu prontos | Decidir |
| Analista e Coord. de Compras | Levantar fornecedores, transmitir lista, cotar, gerar OC, enviar comprovante, cobrar fornecedor | Cotação por API e por Zapp, OC, comprovante, cobrança de prazo | Escolher o fornecedor do fabricado e tratar OCF |
| Coord. Arte-Criação | Distribuir a fila, cobrar prazo, devolver briefing incompleto | Fila, devolução e alerta automáticos | Aprovar layout |
| Coord. Gravação | Pede informação a vendas (28 tarefas desde 01/10), arte-final (9) e compras (8) | Robôs levam arte, mockup, nº do pedido e quantidade ajustada; agenda sugerida | Aceitar O.S., confirmar agenda, aprovar primeira peça |
| Closer | Copiar dados, avisar financeiro, follow-up, responder "onde está meu pedido" | Cadência, espelho do pedido e avisos ao cliente | Negociar, formalizar, pós-venda |
| Logística | Cotar, escolher, agendar coleta, rastrear, avisar cliente | Cotação + ranking + rastreio a cada 2 h + aviso | Exceção (nenhuma transportadora no prazo, atraso) |
| Expedição e estoque | Digitar volumes, etiquetas, conferir contra o pedido | Soma de caixas, etiquetas, "não lacre", pedido completo | Bipar e lacrar |
| DP / TI | Criar e revogar acessos em ~15 sistemas | Admissão e desligamento por evento | Confirmar |

---

## 5. Ordem de construção (nas 6 ondas do anexo de tarefas) e riscos

> As 6 ondas do anexo de tarefas foram absorvidas pelas **ondas 0–8 do plano de replicação**, que é o backlog oficial (`anexo-PLANO-REPLICACAO-BITRIX.md` §2 e §6).

"Pronto" em cada onda = PR mergeada + deploy + **um cartão real movido e o robô executado, visto no registro**. Esforço na mesma unidade do anexo de tarefas (1 = montar o `promo-tarefas` a partir do Zapp).

| Onda | O que entra de robô | Sistemas | Esforço extra | Depende de |
|---|---|---|---|---|
| **0** | **Motor no `promo-tarefas`:** tabelas `robos`, `robos_versoes`, `robo_execucoes`, `robo_execucao_passos`; gatilho do banco na mesma transação; `robos-run` (pg_net + pg_cron, `SKIP LOCKED`); vigia de prazos em horas úteis; outbox/inbox com HMAC; ensaio, desligar e desfazer; tela "Robôs" (formato do Champions); registro só de inclusão (RN-36) | promo-tarefas, Zapp | +1,5 | Onda 0 do anexo de tarefas |
| **1** | **O exemplo do dono, com todas as travas de dinheiro:** chave PIX no Singu (#44) + bloqueio 24 h + vídeo; `pagamento.solicitado` do Supply (desligar `auto_create_pagamento_on_delivery`); quadro Contas a Pagar com "mover = aprovar"; `pagar_pix` com D1–D14; `pagamento.efetuado` + comprovante pelo Supply; registro mínimo de OCF; gatilho do saldo por `triagem.ok` | Singu, Supply, Finance, Estoki (só o evento), Zapp | +2,5 | Onda 1 do anexo de tarefas; outbox do Supply e do Singu |
| **2** | Gateway mínimo de mensagens do Zapp (ação A5 com modelos, janela e opt-out); avisos da régua; "pode fechar" → tarefa | Zapp | +1 | Onda 1 |
| **3** | Comercial e artes: robôs de Leads, Funil, Pedido (Champions), Orçamentos (Gifts), **primeiros quadros do Design** (Criação e O.S.); crédito e cobrança do sinal | Champions, Gifts, Design, Finance | +1,5 | `lead.criado`, `layout.solicitado`, `os.aberta` |
| **4** | Compras → operação: cotação automática (Supply), cotação/coleta/rastreio (Loggi + Lalamove), Entrada/Triagem (Estoki), Gravação/Manuseio (Fast), 50 estações e horário com fuso | Supply, Loggi, Lalamove, Estoki, Fast | +2 | Eventos #15, #18–#25 |
| **5** | Faturamento com as travas fiscais F1–F10 (depois da decisão RN-18 × D16), expedição, cobrança, frete, comissão, pós-venda; DP (acessos, ausências); Carteira (avisos 90/60/30/15) | Finance, Estoki, Loggi, Champions, DP, Singu | +1,5 | `nf.autorizada`, `pedido.entregue`, #39, #40 |
| **6** | Desligar os robôs do Bitrix por quadro, depois de 2 semanas em ensaio e em paralelo | todos | +0,5 | cada onda |

**Total extra ≈ 10,5 unidades** sobre as 17,5 do anexo de tarefas. As ondas 3 e 4 andam em paralelo (repositórios e times diferentes).

**Riscos e como evitar:**

| Risco | Efeito | Como evitar |
|---|---|---|
| Robô paga errado (fraude, chave trocada, duplicidade) | Prejuízo direto | Travas na função do Finance, não na regra; chave `compra:parcela`; 24 h + vídeo; interruptor de pagamento automático |
| Coordenador monta regra errada | Mensagem errada ao cliente, cartão movido errado | Listas fechadas, modo ensaio obrigatório, versão e desfazer; 2ª aprovação para regra sensível |
| Cascata de robôs (um dispara o outro sem fim) | Fila travada, mensagens repetidas | Profundidade máxima 3; uma execução por gatilho; marca `origem = robo` |
| Eventos da malha não existem (28 de 47 a construir) | Robô pronto que não dispara | Cada onda entrega evento + robô juntos, na ordem da espinha da Parte 7 |
| Serviço externo fora (Asaas, Bling, transportadora, Lalamove) | Ação não acontece | Fila com nova tentativa, "morto" com alerta, reprocessar com a mesma chave; nada é dado como feito sem confirmação |
| Equipe para de olhar porque "anda sozinho" | Bloqueios esquecidos | Painel de exceções por quadro; régua de prazos escala para coordenador e direção |
| Motor no navegador (como o do Loggi) | Regra não roda se a tela fechar | Motor só no banco/Edge Function |
| Design, Fast e Estoki sem rotina agendada | Prazo nunca vence | O `promo-tarefas` leva o próprio vigia |
| Lovable ou agente edita a cópia `vendor` | Motor diferente em cada sistema | Checagem de hash da DD-88; travas ficam fora da cópia, no sistema dono |
| Duas casas para a mesma regra (motores antigos de 8 sistemas) | Regra duplicada | `robos` é a casa das regras de quadro; os motores antigos só emitem eventos e migram por quadro |

**Decisões que dependem do dono:**

1. **Emissão de NF automática** — condição cumprida pela DEC-04 (aprovada em 06/12/2026: modo fiscal escolhido sempre pelo vendedor, campo obrigatório): o robô emite depois de `pedido.completo` e da homologação (Parte 10.3.1); até a homologação, 1 clique do Faturamento.
2. **Escolha automática** de fornecedor (pronta entrega) e de transportadora pela regra "mais barato dentro do prazo": até que valor sem pessoa?
3. **Segunda aprovação para ligar robô sensível** (coordenadora financeira para dinheiro; diretor para o resto) — proposta.
4. Prazos ainda sem regra: montagem do orçamento (D-07), triagem, manuseio e expedição (plano-D51), primeira peça e O.S. no Fast.
5. Quem faz a **videochamada** de troca de chave — pendente na DEC-19 (recomendação: Compras, que mantém o contato com o fornecedor; gravação guardada no Singu e conferida pelo Financeiro).

## Próximos passos

1. **Construir a Onda 1 (o PIX ao mover o cartão, com todas as travas)** — é o pedido exato do dono e o que mais tira trabalho do Financeiro e do Compras · Singu (chave PIX), Supply (pedir pagamento), Finance (quadro Contas a Pagar e `pagar_pix`).
2. **Não corrigir o n8n `PIX - Validacao` (DD-90):** o defeito (valida todas as chaves quando valida uma) é requisito do RB-015/RB-016 (Singu #569 e Finance #772, abertas); o risco até o corte é decisão do dono (DEC-18).
3. **Montar o motor de robôs no `promo-tarefas` (Onda 0)** a partir do formato de regra que o Champions já tem, para que todos os quadros usem o mesmo motor · repositório `promo-tarefas`, base em `Promo_Champions_V2.1/supabase/functions/execute-workflow`.
