# ANEXO — VALIDAÇÃO DA MALHA DE EVENTOS (kit RB-004) EM BANCADA

Data: 11/12/2026. Objetivo do dono: "implementar, testar e validar a arquitetura 'ecossistema' planejada, onde cada sistema possui seu papel, com informações, gatilhos e tarefas interligados".

O que este anexo registra: a malha de eventos (outbox → despachante assinado → recebedor → inbox) foi executada de ponta a ponta **com o código real do kit e com Postgres de verdade**, fora de produção, e o resultado está abaixo. Nenhum banco de produção foi tocado para produzir estes números.

Regras deste texto: nenhum segredo copiado (as chaves usadas na bancada são valores de teste, descritas só pelo FORMATO); "NÃO VERIFICADO" onde não deu para conferir.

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

## 4. Estado de cada sistema em produção (medido em 11/12/2026, tarde)

| Sistema | Objetos do kit no banco | Edges do barramento | `evento_destinos` |
| --- | --- | --- | --- |
| Promo Finance V2 | 13 de 17 | `eventos-inbox` e `eventos-despachante` publicadas, as duas respondendo 500 `sem_segredo`; `receber-venda-aprovada` responde 503 `secret_not_configured` | **0 linhas** |
| Promo Supply | **só a tabela `evento_inbox`** — nenhuma função `eventos_*` ou `tarefas_*` existe no banco | `eventos-inbox` publicada, respondendo 500 `sem_segredo` | — |
| DP V3 | nenhuma | NÃO VERIFICADO | — |
| Lalamove V2 | NÃO VERIFICADO | ausente da lista de funções ativas | — |
| Zapp Web V2 | — | não responde | — |

Os 4 objetos que faltam no Finance, por nome: tabela `evento_publicacao_falha`, índice `evento_publicacao_falha_vez_idx`, view `evento_fila_saude` e função `eventos_reenviar_janela`. Sem a tabela, uma publicação para um tipo sem destino ativo não deixa rastro — e é justamente o cenário 13 desta bancada.

Correção em relação à rodada anterior deste anexo: o `eventos-inbox` do Supply **está publicado** (antes registrado como 404). Mudou o fato medido, não a leitura.

Achado novo de 11/12, lendo `pg_proc` e `information_schema` dos dois bancos:

- **O Supply recebe mas não grava.** A tabela `evento_inbox` existe lá e é idêntica à do modelo (as mesmas 8 colunas, na mesma ordem), mas a função `eventos_receber` **não existe** — o banco do Supply não tem nenhuma função do kit. O `eventos-inbox` do Supply chama exatamente essa função. Quer dizer: configurar o segredo do Supply não faz o primeiro evento atravessar; a entrega passaria pela assinatura e morreria no destino. Falta aplicar o modelo de eventos no banco do Supply, não só o segredo.
- **No Finance, o contrato com o banco está certo.** As três funções que as edges chamam por `supabase-js` existem com nome e parâmetros iguais aos do kit: `eventos_reservar_lote(p_limite)`, `eventos_finalizar(p_evento_id, p_destino, p_ok, p_erro)` e `eventos_receber(p_evento_id, p_tipo, p_origem, p_ocorrido_em, p_ids, p_dados)`. Se o segredo entrar, o Finance despacha e recebe sem ajuste de código.
- **Nada passou por lá ainda.** `outbox`, `outbox_entregas`, `evento_inbox` e `evento_destinos` do Finance estão com 0 linhas. Não é fila parada: é fluxo que nunca começou.

Quer dizer: a malha está **pronta e provada em bancada, e desligada em produção** por três coisas que só o dono libera — cadastrar os destinos em `evento_destinos`, pôr o segredo do barramento na variável de ambiente de cada serviço (nunca no código, nunca no banco: o banco guarda só o NOME da variável) e aplicar no Finance os 4 objetos que faltam.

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
| 4 objetos do modelo no Finance | dono | DDL em banco de produção |
| Modelo de eventos no banco do Supply | dono | DDL em banco de produção — hoje só a tabela `evento_inbox` está lá, sem a função que grava; a PR de adoção do modelo está aberta e com CI verde |
| Linha em `evento_destinos` | dono | define para onde o evento sai; hoje 0 linhas |

Saiu da lista em 11/12: o **agendamento de 1 min do despachante**. A migration `20261214190000` foi aplicada em produção e `eventos-despachante-1min` (`* * * * *`) está `active=true` em `cron.job`.

Como cada repositório aplica migration — a diferença já custou tempo aqui: no `Promo_Supply_V2` o apply acontece **no merge** para a `main`, pelo GitHub App do Supabase. No `Promo_Finance_V2` o merge **não** aplica nada: o apply é um `workflow_dispatch` de `prod-migrate.yml`, que exige aprovação no environment `Production-Ops`, confirmação digitada do project-ref e tem `dry_run=true` por padrão. Entre o merge (16:49 UTC) e o apply (até 21:46 UTC) a migration ficou na `main` com o banco intacto.

Enquanto esses quatro pontos não se mexem, o barramento está certo e desligado: todo evento válido é recusado por falta de segredo e nenhum evento inválido entra. É falha fechada, não perda silenciosa.

## 7. NÃO VERIFICADO

- O recebedor **com o handler próprio do Supply** (`pagamentoEfetuado.ts` da PR #1028): aqui foi validado o recebedor genérico do kit. O contrato dos payloads do Finance contra os schemas zod da #1028 foi conferido em separado e o caminho feliz passa.
- Entrega real entre dois projetos Supabase (rede, cron, `pg_net`): tudo aqui é HTTP local.
- DP V3, Zapp, Lalamove, Champions e Design não têm o kit vendorizado, então não entraram na matriz.
