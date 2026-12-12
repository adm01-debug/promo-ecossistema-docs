# ANEXO — VALIDAÇÃO DA MALHA DE EVENTOS (kit RB-004) EM BANCADA

Data: 11/12/2026. Objetivo do dono: "implementar, testar e validar a arquitetura 'ecossistema' planejada, onde cada sistema possui seu papel, com informações, gatilhos e tarefas interligados".

O que este anexo registra: a malha de eventos (outbox → despachante assinado → recebedor → inbox) foi executada de ponta a ponta **com o código real do kit e com Postgres de verdade**, fora de produção, e o resultado está abaixo. Nenhum banco de produção foi tocado para produzir estes números.

Regras deste texto: nenhum segredo copiado (as chaves usadas na bancada são valores de teste, descritas só pelo FORMATO); "NÃO VERIFICADO" onde não deu para conferir.

Última remedição de produção: **11/12/2026, 23h27 UTC** (§4 e §8).

---

## 1. O que foi montado

| Peça | O que é, de verdade |
| --- | --- |
| Produtor | banco Postgres 16.16 local com `sql/promo_eventos_modelo.sql` do `promo-tarefas` (kit canônico **0.11.0** na execução de 11/12; a matriz da §3 foi medida na 0.10.0): `evento_destinos`, `outbox`, `outbox_entregas`, `evento_publicacao_falha` e os 7 RPCs |
| Despachante | `despacharLote` do kit, sem alteração, lendo a fila pelos RPCs `eventos_reservar_lote` / `eventos_finalizar` |
| Destino | servidor HTTP local rodando `criarHandlerRecebedor` do kit, sem alteração |
| Consumidor | segundo banco Postgres local com o mesmo modelo; o recebedor grava por `eventos_receber` |

Ou seja: a assinatura HMAC, a janela de tempo, o dedup, o backoff e a inbox são os do kit — não uma imitação.

## 2. Resultado: 17 de 17 cenários passaram

| # | Cenário | Resultado |
| --- | --- | --- |
| 1 | Caminho feliz: publicar → despachar → destino grava | entregue; 1 linha na inbox |
| 1b | O `evento_id` devolvido ao produtor é o que chegou na inbox | confere |
| 2 | Despachante com segredo diferente do destino | destino recusa 401 `assinatura_invalida`; **nada** entra na inbox |
| 3 | Carimbo de 10 min atrás (replay de uma entrega antiga) | recusado `fora_da_janela` |
| 4 | Destino sem segredo configurado | responde 500 `sem_segredo` e **não grava** (falha fechada) |
| 5 | Despachante sem o segredo daquele destino | erro `sem_segredo:<env>`, sem nem fazer o POST |
| 6 | A mesma entrega reenviada | destino responde 200 e a inbox continua com 1 linha |
| 7 | Rotação: despachante assina com a chave `proxima` | destino aceita (confere com todas as chaves) |
| 8 | Rotação pela metade: `nome_chave` que não existe no segredo | erro `sem_chave:<env>#<nome>`, sem POST |
| 9 | Destino respondendo 500 sempre, com `max_tentativas=2` | 1ª falha vira `erro`, 2ª vira `morto` |
| 9b | `eventos_reenfileirar` numa entrega morta | volta para `pendente` com tentativas zeradas |
| 10 | Produtor manda `compra_id` (nome curto antigo) | destino grava o id universal `supply_pedido_compra_id` |
| 11 | Envelope v2 ligado, evento sem `correlacao_id` | recusado 422 `correlacao_ausente` |
| 12 | Envelope v2 com `correlacao_id` | entregue, e a correlação fica gravada na inbox |
| 13 | Publicar tipo que nenhum destino ativo assina | nada na outbox e 1 registro em `evento_publicacao_falha` |
| 14 | Publicar sem chave de negócio | recusado (`22023 chave_negocio_obrigatoria`) |
| 15 | Mesma chave de negócio publicada 2× | mesmo `evento_id`, 1 linha na outbox, 1 entrega |

Leitura em uma frase: **a arquitetura planejada funciona e falha fechada**. Nenhum caminho testado grava um evento sem assinatura válida, e nenhum evento válido se perde em silêncio.

## 3. O achado que decide a configuração de produção

Os três sistemas que já têm o kit estão em versões diferentes:

| Sistema | Versão do kit | Observação |
| --- | --- | --- |
| `promo-tarefas` (fonte) | **0.10.0** | tem chaves com nome, envelope v2 e conferência de contrato |
| `Promo_Finance_V2` | **0.4.0** | edges `eventos-despachante` e `eventos-inbox` já no repositório |
| `Promo_Supply` | **0.3.1** | sem `envelope.ts`; o recebedor vem na PR #1028, ainda aberta |

`assinatura.ts` e `http.ts` são **byte a byte iguais** nas três versões — então a assinatura em si atravessa as versões sem problema. A diferença está em **como cada versão lê o valor do segredo**:

- 0.10.0 aceita o segredo como mapa de chaves com nome (`{"ativa": "<chave>", "proxima": "<chave>"}`) e assina com a chave do nome configurado no destino;
- 0.4.0 e 0.3.1 usam **o valor inteiro da variável como se fosse a chave** (texto puro, ou vários separados por vírgula).

As 9 combinações despachante × recebedor foram executadas com os dois formatos:

| Segredo guardado como | Combinações que entregam |
| --- | --- |
| **texto puro** | **9 de 9** — qualquer versão fala com qualquer versão |
| **mapa com nome** (`{"ativa": …}`) | **5 de 9** — as 4 que cruzam versões recusam com 401 `assinatura_invalida` |

**Regra operacional que sai disso:** enquanto o Finance rodar 0.4.0 e o Supply 0.3.1, o segredo do barramento em produção tem de ser guardado como **texto puro**. Se alguém guardar no formato de mapa (que é o que a rotação sem apagão do kit 0.10.0 pede), o barramento para em silêncio do ponto de vista do negócio: cada evento é recusado com 401, volta para a fila, tenta 7 vezes e morre. A rotação com nome de chave só pode ser usada depois que todos os sistemas estiverem na mesma versão do kit.

## 4. Estado de cada sistema em produção (remedido em 11/12/2026, 23h27 UTC)

| Sistema | Objetos do kit no banco | Edges do barramento | `evento_destinos` |
| --- | --- | --- | --- |
| Promo Finance V2 | 12 funções `eventos_*` (falta `eventos_reenviar_janela`); `evento_publicacao_falha` e seu índice já existem | `eventos-inbox` e `eventos-despachante` publicadas, as duas respondendo 500 `sem_segredo`; `receber-venda-aprovada` responde 503 `secret_not_configured` | **1 linha**: destino `supply`, lê o segredo da variável `PROMO_EVENTOS_SUPPLY`, ativo |
| Promo Supply | as **7 funções `eventos_*`** do modelo estão lá (`eventos_receber`, que o inbox chama, e `eventos_reenviar_janela` incluídas) e as tabelas `outbox`, `outbox_entregas`, `evento_inbox` e `evento_destinos` respondem a consulta | `eventos-inbox` publicada, respondendo 500 `sem_segredo` | 0 linhas (o Supply ainda não publica, só recebe) |
| DP V3 | nenhuma | NÃO VERIFICADO | — |
| Lalamove V2 | NÃO VERIFICADO | ausente da lista de funções ativas | — |
| Zapp Web V2 | — | não responde | — |

Eram 4 os objetos que faltavam no Finance. **Dois entraram**: a tabela `evento_publicacao_falha` e o índice `evento_publicacao_falha_vez_idx` (medidos em 23h27 UTC de 11/12), que é o rastro do cenário 13 desta bancada. **Dois ainda faltam**: a view `evento_fila_saude` (sem PR) e a função `eventos_reenviar_janela` (PR `Promo_Finance_V2#909`, aberta em draft aguardando o dono).

Correção em relação à rodada anterior deste anexo: o `eventos-inbox` do Supply **está publicado** (antes registrado como 404). Mudou o fato medido, não a leitura.

Achado novo de 11/12, lendo `pg_proc` e `information_schema` dos dois bancos:

- **O Supply já grava.** ~~O Supply recebe mas não grava~~ — corrigido em 23h27 UTC de 11/12: o modelo de eventos foi aplicado no banco do Supply e as 7 funções `eventos_*` estão lá, `eventos_receber` (a que o `eventos-inbox` chama) incluída. Do lado do Supply, agora só falta o segredo.
- **No Finance, o contrato com o banco está certo.** As três funções que as edges chamam por `supabase-js` existem com nome e parâmetros iguais aos do kit: `eventos_reservar_lote(p_limite)`, `eventos_finalizar(p_evento_id, p_destino, p_ok, p_erro)` e `eventos_receber(p_evento_id, p_tipo, p_origem, p_ocorrido_em, p_ids, p_dados)`. Se o segredo entrar, o Finance despacha e recebe sem ajuste de código.
- **Nada passou por lá ainda.** Em 23h27 UTC de 11/12, `outbox`, `outbox_entregas`, `evento_inbox` e `evento_publicacao_falha` do Finance estão com **0 linhas**, e os quatro do Supply também. `evento_destinos` do Finance tem 1 linha (o destino `supply`, ativo). Não é fila parada: é fluxo que nunca começou.

Quer dizer: a malha está **pronta e provada em bancada, e desligada em produção** por uma coisa só, que só o dono libera — **pôr o segredo do barramento na variável de ambiente de cada serviço** (nunca no código, nunca no banco: o banco guarda só o NOME da variável). O destino já está cadastrado e o banco dos dois lados já tem o que as edges chamam.

## 5. Como reproduzir

1. Um Postgres local, dois bancos vazios, e os papéis `anon`, `authenticated`, `service_role` criados.
2. Aplicar `sql/promo_eventos_modelo.sql` do `promo-tarefas` nos dois.
3. Rodar o roteiro de 17 cenários apontando o despachante para um servidor local que use `criarHandlerRecebedor`, e a matriz de 9 combinações importando o `eventos.ts` de cada versão (`promo-tarefas/edge/_shared/…`, `Promo_Finance_V2/supabase/functions/_shared/…`, `Promo_Supply/supabase/functions/_shared/…`).

Desde 11/12/2026 isso virou **um comando** no `promo-tarefas`:

```
PROMO_TAREFAS_MOTOR=local npm run test:banco
```

Ele monta os dois bancos descartáveis, aplica o modelo 2× (prova de reaplicabilidade), roda os 59 testes de peça e, em seguida, os 17 cenários desta bancada. Saída da execução de 11/12: `59 passed | 0 failed` e `17 ok, 0 falha(s)`.

O que mudou: `edge/testes/bancada-malha.ts` não termina em `.test.ts`, então `deno test` nunca a coletava, e nenhum script ou workflow a chamava — a prova da malha existia escrita e **não era executada**. A PR #24 (mergeada em `8b68bf1`) ligou a bancada ao `scripts/testar-banco.sh`. Enquanto a PR #23 do kit seguir aberta, isso roda sob comando, não a cada push.

A matriz de 9 combinações entre versões continua fora do repositório, porque precisa dos caminhos locais dos três repositórios ao mesmo tempo.

## 6. Por que não há evento real atravessando ainda

O que falta não é código. É acesso e decisão:

| O que falta | Quem libera | Por que está parado |
| --- | --- | --- |
| Segredo do barramento em cada projeto | dono | O único caminho automatizado é a ferramenta de secrets de Edge Function do conector Supabase — aquela em que **o valor é digitado pelo dono no painel e não passa pelo agente**. Chamada em 11/12 para o Finance, respondeu `You do not have permission to perform this action`: o conector não enxerga os projetos da Promo (a listagem de projetos volta vazia). Os conectores dedicados de Finance e Supply não expõem nenhuma ferramenta de secrets. Em 11/12 21:46 UTC este é o único ponto que falta no lado do Finance, e ele já custa: o cron está ativo e a migration gravou a chave `promo_eventos_cron` em `integration_secrets`, mas o segredo `PROMO_EVENTOS_CRON_SECRET` da Edge não foi alinhado — as 10 execuções dos últimos 10 min aparecem `succeeded` em `cron.job_run_details` (o `pg_net` enfileirou), e as 10 respostas HTTP correspondentes em `net._http_response` são `500 {"erro":"sem_segredo"}`. São ~1440 chamadas recusadas por dia, sem perda de dado: a fila não esvazia porque não há o que esvaziar. |
| 2 objetos do modelo no Finance (view `evento_fila_saude` e função `eventos_reenviar_janela`) | dono | DDL em banco de produção. A função está na PR `Promo_Finance_V2#909`, aberta em draft; a view não tem PR. **Nenhum dos dois bloqueia o primeiro evento**: são painel e reenvio de janela |
| ~~Modelo de eventos no banco do Supply~~ | — | **Resolvido**: as 7 funções `eventos_*` estão aplicadas no banco do Supply (medido 11/12 23h27 UTC) |
| ~~Linha em `evento_destinos`~~ | — | **Resolvido**: 1 linha no Finance, destino `supply`, ativo, lendo o segredo de `PROMO_EVENTOS_SUPPLY` |

Saiu da lista em 11/12: o **agendamento de 1 min do despachante**. A migration `20261214190000` foi aplicada em produção e `eventos-despachante-1min` (`* * * * *`) está `active=true` em `cron.job`.

Como cada repositório aplica migration — a diferença já custou tempo aqui: no `Promo_Supply_V2` o apply acontece **no merge** para a `main`, pelo GitHub App do Supabase. No `Promo_Finance_V2` o merge **não** aplica nada: o apply é um `workflow_dispatch` de `prod-migrate.yml`, que exige aprovação no environment `Production-Ops`, confirmação digitada do project-ref e tem `dry_run=true` por padrão. Entre o merge (16:49 UTC) e o apply (até 21:46 UTC) a migration ficou na `main` com o banco intacto.

Enquanto esses quatro pontos não se mexem, o barramento está certo e desligado: todo evento válido é recusado por falta de segredo e nenhum evento inválido entra. É falha fechada, não perda silenciosa.

## 7. NÃO VERIFICADO

- O recebedor **com o handler próprio do Supply** (`pagamentoEfetuado.ts`): aqui foi validado o recebedor genérico do kit. O contrato dos payloads do Finance contra os schemas zod foi conferido em separado e o caminho feliz passa. **A metade de banco desse handler saiu do NÃO VERIFICADO em 11/12 23h34 UTC** — ver §8.4.
- Entrega real entre dois projetos Supabase (rede, cron, `pg_net`): tudo aqui é HTTP local.
- DP V3, Zapp, Lalamove, Champions e Design não têm o kit vendorizado, então não entraram na matriz.
- **Se os segredos já estão postos**: não conferido de propósito. A única rota automatizada de leitura (Management API, `/v1/projects/{ref}/secrets`) devolve o VALOR junto com o nome, o que traria segredo de produção para dentro da conversa. O que foi medido no lugar disso é o efeito: as 3 edges do barramento respondem 500 `sem_segredo`.
- **Os contratos de `conta_pagar.criada` e `conta_pagar.liberada`** foram escritos lendo o código que publica os eventos (`Promo_Finance_V2/supabase/migrations/20261214100100_recebe_pagamento_solicitado.sql`, linhas 258-265 e 570-580) e a DDL que restringe cada campo. **Nenhum payload real desses dois eventos foi observado** — porque nenhum atravessou produção ainda.

---

## 8. O que mudou em 11/12/2026, noite

### 8.1 O registro central de contratos cobriu o ciclo do dinheiro

Os dois eventos que o Financeiro publica quando uma compra vira contas a pagar **não tinham contrato registrado** — o código publicava, e nada conferia o formato. Agora têm:

| Contrato | O que o negócio vê |
| --- | --- |
| `conta_pagar.criada` v1 | cada parcela que nasce de um pedido de compra: valor, crédito abatido, qual gatilho a liberou, se já saiu liberada, e as pendências que travam o pagamento |
| `conta_pagar.liberada` v1 | a parcela que passou a poder ser paga, e por qual gatilho |

Entrou na PR `promo-tarefas#28`, **mergeada** (squash `1b68488`). Efeito: o registro central foi de 28 para **30 contratos** e o kit de `0.11.0` para **0.12.0**. Conferido na `main` depois do merge, não só na minha branch: `check-contratos` → `30 contrato(s) conferido(s), nenhum problema`; `gerar-manifesto --check` → `manifesto da versao 0.12.0 bate com o disco`.

Verificação que rodou junto, com a árvore limpa no commit `2b17400`: `tsc --noEmit` sem erro; `node --test scripts/*.test.mjs` → `82 pass, 0 fail`; `vitest run` → `779 passed, 1 todo (780)`; `deno test edge/_shared/` → `116 passed, 0 failed` (eram 107 — entraram 9 testes novos dos dois contratos, 6 deles reprovando de propósito: parcela sem id, gatilho inventado, `liberada` como texto, id fora da lista fechada). CI da PR: `guarda de PR` e `verificar + manifesto da versão` as duas **success**.

### 8.2 A função que falta no Finance foi provada em bancada antes de pedir o apply

`eventos_reenviar_janela` é o botão de "reenvia tudo que saiu entre tal e tal hora" — o que se usa quando o outro lado ficou fora do ar e já deu baixa nas entregas. O Supply tem; o Finance não.

Escrita como cópia fiel do modelo do kit e executada num banco Postgres descartável com o próprio `20261214100000_promo_eventos.sql` do Finance. **9 de 9 cenários passaram**:

| # | Cenário | Resultado |
| --- | --- | --- |
| 1 | entrega já dada como entregue, dentro da janela | devolveu 1 para a fila |
| 2 | a entrega de fora da janela | **intacta** — não foi mexida |
| 3 | chamar de novo na mesma janela | devolveu 0 (não duplica) |
| 4 | destino que não existe | devolveu 0, sem erro |
| 5 | janela invertida (fim antes do começo) | recusou com `janela_invalida` |
| 6 | destino nulo | recusou com `janela_invalida` |
| 7 | usuário comum do app (`authenticated`) e anônimo (`anon`) | `permission denied` nos dois |
| 8 | o serviço (`service_role`) | executa |
| 9 | estado final das entregas | as duas pendentes, zeradas, marcadas `reenvio_janela` |

A migration foi aplicada **duas vezes seguidas sem erro** (prova de reaplicabilidade), e a função resultante tem **md5 idêntico** (`b84ec7c…`) à que já roda em produção no Supply — ou seja, os dois sistemas passam a ter exatamente a mesma peça.

Está na PR `Promo_Finance_V2#909`, **aberta em draft**: é DDL em banco de produção, então o apply é do dono (`workflow_dispatch` de `prod-migrate.yml`, com `dry_run=true` primeiro).

### 8.3 O que segue travado, e por quê

| O que | Quem destrava |
| --- | --- |
| O segredo do barramento nas 3 edges (Finance despachante e inbox, Supply inbox) | dono. A ferramenta de secrets do conector respondeu `You do not have permission to perform this action`; não existe rota que não passe o valor pela conversa |
| Apply da `#909` no Finance | dono (`prod-migrate.yml`) |
| Qual contrato de `pagamento.efetuado` vale | dono. Há dois: o do registro central (`finance_titulo_id`, comprovante como texto) e o que já roda entre RB-012 e RB-013 (`finance_conta_pagar_id`, comprovante como objeto). O payload de produção passa (HTTP 200); o payload alinhado ao registro é recusado (`HTTP 400 evento_invalido`, campo `finance_conta_pagar_id`). A PR `Promo_Finance_V2#904` fica em draft e marcada **NÃO APLICAR** até a decisão |

### 8.4 A prova de banco da chegada do dinheiro no Compras existia e nunca havia rodado

O `eventos-inbox` do Supply não grava pelo recebedor genérico do kit: ele usa o handler próprio (`pagamentoEfetuado.ts`), que chama a função `registrar_pagamento_efetuado` — é essa função que transforma o `pagamento.efetuado` do Financeiro em **comprovante do fornecedor na OC, parcela marcada como paga e prazo de produção aberto**.

Essa função tem prova escrita no próprio repositório do Supply (`supabase/tests/sql/comprovante_fornecedor.{sh,stub.sql,test.sql}`, 919 linhas, com cluster Postgres descartável próprio), e **nenhum workflow a chamava** — `grep` por `tests/sql` em `.github/workflows` e `scripts` não acha nada. Mesmo padrão da bancada da malha, que também existia e não era executada (§5).

Executada em 11/12/2026 às 23h34 UTC, na versão da `main` do Supply (`16c0143`), em cluster descartável, sem tocar produção. **Passou inteira**, incluindo o ciclo de aplicação:

| Etapa do roteiro | Resultado |
| --- | --- |
| Migration aplicada 2× seguidas | sem erro (idempotente) |
| 9 blocos de verificação | `comprovante_fornecedor.test.sql: OK` |
| Rollback removeu as tabelas e a migration voltou a aplicar | `RB-013 SQL: OK` |

Os 9 blocos cobrem o que decide o negócio: o primeiro evento abre o comprovante e marca a parcela paga; o mesmo evento 2× não duplica; um evento **diferente** para a mesma parcela também não duplica; evento que não casa com a OC ou com a parcela é recusado **e não deixa rastro na inbox**; o prazo de produção só abre no primeiro marco; o comprador marca "enviado" uma vez só; quem não é de Compras nem do Financeiro não enxerga nem mexe; e falha de download do arquivo fica registrada, com o envio valendo só depois do arquivo.

Leitura para a decisão: quando o segredo entrar, o que chega do Financeiro **tem onde pousar e já se defende de duplicata e de evento trocado** — isso agora está medido, não suposto. O que segue no `grep`: nenhuma dessas 919 linhas roda a cada push, então a prova pode apodrecer sem ninguém ver (ligar isso mexe em workflow, que é decisão do dono).

---

## 9. Mapa da malha, evento por evento (lido no código em 12/12/2026, 00h22 UTC)

Até aqui este anexo provou que **o kit funciona**. Esta seção responde a outra pergunta, que é a da meta do dono: **a malha está realmente ligada?** Ou seja, para cada evento previsto no registro central, existe quem publique, quem receba e por onde passar.

Método: leitura do código na `main` de cada repositório (nenhum banco de produção consultado), mais busca de código em toda a conta `adm01-debug` pelos nomes do kit (`eventos_publicar`, `eventos_receber`, `outbox_entregas`, `despacharLote`). Cada afirmação abaixo tem arquivo e linha.

### 9.1 Só 4 sistemas de negócio têm o barramento instalado

A busca de código na conta inteira (branch padrão de cada repositório) encontra os nomes do kit **somente** em: Promo_Finance_V2, Promo_Supply_V2, Departamento_Pessoal_V3, Singu_V2 — mais `promo-tarefas`, que é a fonte do kit, e este repositório de documentação.

O Estoki_V2 aparece **uma única vez**, e não é código: é um comentário em `supabase/migrations/20261206235000_RB100_triagem_quantidades_e_grupos.sql:180`, dizendo que o gancho do `triagem.ok` existe e que "o RB-101 publica com eventos_publicar". O RB-101 não existe no repositório. Ou seja: **o Estoki tem o gancho e não tem o publicador**.

Nenhum outro sistema do ecossistema (Champions, Fast_Gravações, Loggi, Lalamove, Zapp, Sentinela, Visão, Task_Gifts, Fator_X, Gifts, Hello, Lux, Sicoob, Multiplixe, Fuxico, People_Hub, Match) tem qualquer peça do barramento.

### 9.2 Nem quem tem o kit tem as três pontas

| Sistema (commit lido) | Publica? | Despacha (fila → HTTP)? | Recebe (inbox)? |
| --- | --- | --- | --- |
| Promo_Finance_V2 (`46e1500`) | sim | sim — `supabase/functions/eventos-despachante` | sim — `supabase/functions/eventos-inbox` |
| Promo_Supply_V2 (`b4f0694`) | sim | sim — `supabase/functions/process-outbox` | sim — `supabase/functions/eventos-inbox` |
| Departamento_Pessoal_V3 (`021ccdd`) | sim | sim — `supabase/functions/eventos-despachante` | **não** — não existe pasta de recebedor |
| Singu_V2 (`e4edc14`) | sim | **não** — nenhuma das 111 edge functions despacha a fila | **não** |
| Estoki_V2 (`61194c7`) | **não** | não | não |

Leitura para o negócio: o **Singu grava o evento na fila e não tem quem o entregue**. Se o gatilho da chave PIX disparar hoje, o evento fica parado no `outbox` do Singu — não é perda de dado, mas também não chega a ninguém. O **DP publica e entrega, mas não escuta**: o que outros sistemas mandarem para o DP não tem onde pousar.

### 9.3 Quem publica e quem consome cada tipo, com linha

Produtores encontrados no código:

| Tipo | Publicado por | Arquivo:linha |
| --- | --- | --- |
| `conta_pagar.criada` | Finance | `supabase/migrations/20261214100100_recebe_pagamento_solicitado.sql:572` |
| `conta_pagar.liberada` | Finance | `supabase/migrations/20261214100100_recebe_pagamento_solicitado.sql:259` |
| `pagamento.efetuado` | Finance | `supabase/migrations/20261215110000_pagamento_efetuado_evento.sql:127` |
| `pagamento.solicitado` | Supply | `supabase/migrations/20261207010000_supply_pede_pagamento_ao_finance.sql:330` |
| `tarefa.criada` / `.atualizada` / `.concluida` / `.cancelada` | kit de tarefas (copiado nos repos) | `promo-tarefas/sql/promo_tarefas_modelo.sql:443-447` |
| `calendario.feriado.criado` | DP V3 | `supabase/migrations/20261207130200_calendario_feriado_eventos.sql:61` |
| `calendario.feriado.removido` | DP V3 | `supabase/migrations/20261207130200_calendario_feriado_eventos.sql:56` |
| `calendario.feriado.alterado` | DP V3 | `supabase/migrations/20261207130200_calendario_feriado_eventos.sql:68` |
| `colaborador.criado` | DP V3 | `supabase/migrations/20261207130100_colaborador_eventos_e_leitura.sql:130` |
| `colaborador.atualizado` | DP V3 | `supabase/migrations/20261207130100_colaborador_eventos_e_leitura.sql:143` |
| `colaborador.desligado` | DP V3 | `supabase/migrations/20261207130100_colaborador_eventos_e_leitura.sql:122` |
| `fornecedor.chave_pix.validada` | Singu | `supabase/migrations/20261207015300_chave_pix_fornecedor.sql:276` |
| `fornecedor.chave_pix.bloqueada` | Singu | `supabase/migrations/20261207015300_chave_pix_fornecedor.sql:278` |

Consumidores encontrados no código:

| Tipo | Consumido por | Arquivo:linha |
| --- | --- | --- |
| `pagamento.solicitado` | Finance (abre a conta a pagar) | `supabase/migrations/20261214100100_recebe_pagamento_solicitado.sql:605` |
| `pagamento.efetuado` | Supply (comprovante do fornecedor) | `supabase/functions/eventos-inbox/pagamentoEfetuado.ts:20` |
| `triagem.ok` | Finance (mapa de gatilho → `triagem_aprovada`) | `supabase/migrations/20261214100100_recebe_pagamento_solicitado.sql:205` |
| `calendario.feriado.criado` / `.removido` | kit de tarefas (recalcula prazo) | `promo-tarefas/sql/promo_tarefas_modelo.sql:607` |

### 9.4 Seis eventos rodam sem contrato no registro central

O registro central (`promo-tarefas/contratos/registro.json`, 30 contratos depois da PR #28) **não tem** estes seis tipos, que já têm publicador em código:

`colaborador.criado`, `colaborador.atualizado`, `colaborador.desligado`, `calendario.feriado.alterado` (DP V3) e `fornecedor.chave_pix.validada`, `fornecedor.chave_pix.bloqueada` (Singu).

É a mesma lacuna que a PR #28 fechou para o `conta_pagar.*`: sem contrato registrado, o validador não tem o que exigir, e quem for consumir esses eventos amanhã descobre o formato lendo o SQL de quem publica. Consertar isso é escrever contrato em repositório (escopo comum, sem tocar produção).

### 9.5 Dezenove dos trinta contratos não têm ninguém dos dois lados

Dos 30 tipos registrados, 11 aparecem em código de produção (os da §9.3). Os outros **19 não têm produtor nem consumidor em nenhum repositório da conta**:

`acesso.provisionar`, `acesso.revogar`, `champions.pedido.status`, `coleta.realizada`, `compra.emitida`, `gravacao.concluida`, `manuseio.concluido`, `nf.autorizada`, `ocorrencia.aberta`, `orcamento.criado`, `os.aberta`, `os.fechada`, `pedido.alterado`, `pedido.cancelado`, `pedido.criado`, `pedido.despachado`, `pedido.entregue`, `produto.variante.indisponivel`, `romaneio.pronto`.

Dois avisos de leitura, para não interpretar errado:

- `pedido.criado` e `pedido.alterado` **existem** no Finance, mas como nomes de evento do **Bling** (`supabase/functions/bling-webhook/`, `supabase/functions/webhook-simulator/index.ts:73`) — é outro canal, não o barramento. Para o barramento, continuam sem produtor.
- `triagem.ok` tem consumidor (Finance) e **nenhum produtor**: quem deveria publicar é o Estoki, e lá só existe o comentário da §9.1. É o único tipo hoje com um lado ligado e o outro não.

Esses 19 são o tamanho real do que falta construir para a arquitetura planejada existir de fato. Não é bug: é obra não feita.

### 9.6 NÃO VERIFICADO nesta seção

- **Se os despachantes estão agendados em produção.** Li que as funções existem no código; não conferi `cron.schedule` nem execução em produção nos quatro projetos. Os três segredos do barramento seguem ausentes (§4), então a entrega não roda de qualquer forma.
- **Se há linha parada no `outbox` do Singu.** Não há MCP do Singu nesta sessão; a conclusão da §9.2 vem do código (publica, ninguém despacha), não de consulta à fila.
- **Cobertura da busca de código.** A busca da conta lê a branch padrão de cada repositório. Trabalho em branch aberta, não mergeada, não aparece — e por isso não conta como produção, que é o critério desta seção.
