# PARTE 7 — MATRIZ DE INTEGRAÇÕES

> Manual do Ecossistema Promo Brindes · retrato de **06/12/2026** (versão 1.3: eventos `tarefa.*` e `acesso.*` dos anexos novos, seção 3-A "contrato único" e 3-B "webhooks sem autenticação", complemento 1-A com os achados do Bitrix e das conversas).
> **Correção v1.6 (11/12/2026)**: o §3-A dizia que o kit de eventos do RB-004 não existia em lugar nenhum. Existe: está construído e
> mesclado no **Promo Finance V2** (5 tabelas, 13 RPCs, painel `/admin/barramento`) e no **Promo Supply V2** (assinatura no
> despachante). Nenhum dos dois está em uso. As correções abaixo vêm de leitura de banco e de código, sempre só leitura, em
> 10 e 11/12/2026, e cada uma traz a prova. Nada foi escrito em banco nenhum.
> Fonte: os dossiês de cada sistema (pasta `sistemas/`). Na versão 1.1, as setas foram conferidas contra as validações V1 a V6
> de 06/12 (leitura de código, de banco e do servidor, sempre só leitura) e contra as PRs abertas (`gh pr view`).
> O que segue sem prova continua **NÃO VERIFICADO**. Nenhum sistema está em produção: todos estão em implantação, e tabela
> vazia não é falha.

## Resumo em 9 linhas

1. Nenhuma integração foi exercitada de ponta a ponta, na ida e na volta. A mais adiantada é o crédito Champions ⇄ Finance
   [PARCIAL]: a ida está construída e foi exercitada em teste (160 análises de teste, de 01 a 06/12); a volta da decisão ao
   Champions está construída e nunca foi testada. Outras três estão construídas pela metade [PARCIAL]: o item do pedido vai do
   Champions ao Supply, mas sem valor nem prazo e sem volta; a O.S. pronta do Design cria ordem no Fast, mas sem o arquivo; o
   Gifts lê clientes do Singu, e o vínculo do Zapp com o Singu está construído, mas parado à espera de 2 segredos (DD-23). O
   envio Design → Supply foi construído e desligado de propósito em 03/12. (V1-D-01; V2-OP-01; V3-C-01)
2. A entrada do pedido tem **[DEFEITO]**: o Gifts envia o orçamento ao banco **antigo** do Champions e só com o cabeçalho
   (`Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16`). Hoje nenhum orçamento vira pedido sozinho
   (dossiê Gifts §6.1; Champions §6.1, §8.1). **Em andamento:** a venda aprovada indo do Champions para o contas a receber do
   Finance está em PRs abertas: Champions #1079 e, no Finance, a #750 (`receber-venda-aprovada`) e a #776
   (`receber-venda`) — duas funções para o mesmo evento, escolher uma antes de mesclar; a #770 foi fechada sem merge
   em 06/12/2026 20:10 UTC.
3. **Nenhuma etapa volta ao Champions** (compra, O.S., triagem, gravação, NF, frete, entrega). O Champions não consegue
   cumprir "acompanhar a etapa do pedido" (dossiê Champions §8.3).
4. O que mais funciona entre sistemas é **leitura direta do banco de outro sistema**, não evento: Gifts e Zapp leem o
   Singu; Brindes V1, Sicoob, Estoki, Design e Premium leem o catálogo do Gifts.
5. O ramo O.S. existe pela metade. O Design manda a O.S. fechada ao Fast [PARCIAL]: foi exercitado (prova em 24/11), mas
   vai sem arte e sem número do pedido. O envio ao Supply foi desligado de propósito em 03/12 (dossiê Design §6.2; V2-OP-02).
6. **12 sistemas** ainda têm alguma ligação com o Bitrix24 (§4). Pela leitura do código, Champions, Gifts, Fuxico e Hello têm
   código que grava nele; quais gravam no dia a dia: NÃO VERIFICADO (V3-C-03).
7. Pelo menos 9 sistemas têm código para mandar WhatsApp sem o Zapp: Singu, Champions, Fator X, DP, Sentinela, Visão, Loggi e
   Match, mais o Lalamove como reserva; o site Promo Brindes V1 tem envio pela API oficial da Meta pronto e desligado; 4
   automações n8n de alerta mandam direto pela Evolution. Somando e-mail, SMS, voz e avisos: 89 envios em 30 sistemas ou
   fluxos (§5).
8. Dos **47** eventos da malha-alvo (pedido→entrega, os 6 das decisões DD-41..47 e, na v1.3, `tarefa.*` e `acesso.*` dos anexos de tarefas e de acessos): 1 [CONSTRUÍDO], 1 [CONSTRUÍDO, SEM TESTE],
   15 [PARCIAL], 2 [DEFEITO] e 28 [A CONSTRUIR] (§3). **Correção v1.6 (11/12/2026)**: o evento **16** (`pagamento.solicitado`) deixou de ser
   [A CONSTRUIR] e passou a [CONSTRUÍDO, SEM TESTE] — construído e mesclado nas duas pontas, nunca exercitado. Nova
   contagem: 1 / 2 / 15 / 2 / 27.
9. **Chaves de administrador entre sistemas:** o Gifts guarda a chave de administrador do Singu; o Sentinela passou, em 06/12,
   a copiar Singu, DP e Gifts com as chaves de administrador deles (a cópia do Singu tem [DEFEITO]); o portal Sicoob grava no
   Singu. Ver Parte 9 (alertas) (V4-02, V4-03, V1-C-01).
10. **O contrato único de integração não existe** (v1.3): o Champions, centro do pedido, não tem `integration_outbox` + `integration-inbound` (CH-11); usa uma fila por destino, e o Supply recebe o mesmo item do Champions e do Design (FA-18). O herdeiro de todas as filas é o kit de eventos do RB-004 (§3-A).
    **Correção v1.6 (11/12/2026)**: segue verdade **para o Champions**, e deixou de ser verdade para o ecossistema. O kit do RB-004 está
    construído e mesclado no Finance e no Supply, com o envelope v2 completo (assinatura `x-webhook-signature` como
    `sha256=HMAC("${x-timestamp}.${corpo}")`, janela de ±5 min e trava contra evento repetido). O Champions continua sem
    ele. Logo o kit não precisa ser escrito: precisa ser **ligado** no Finance e **copiado** para os outros (§3-A).
11. **Nenhuma entrada de webhook do legado exige assinatura**: 139 chamadas do Bitrix ao n8n (17 em endereço de teste), 85–89 webhooks do n8n abertos, `webhook - asaas` e `teste sicoob` aprovando qualquer chamada. Não se conserta o legado; **todo herdeiro nasce com assinatura obrigatória** (§3-B).

## Como ler

- **Status (5 marcas):** **[CONSTRUÍDO]** existe no código e já foi exercitado (teste, dado de teste ou execução registrada) ·
  **[CONSTRUÍDO, SEM TESTE]** existe no código, nunca exercitado de ponta a ponta · **[PARCIAL]** parte construída, o texto diz o
  que falta · **[A CONSTRUIR]** só no plano · **[DEFEITO]** construído, mas o código faz a coisa errada (o texto diz o quê e
  onde) · **NÃO VERIFICADO** = sem prova. "— não existe (nem no plano)" = ninguém pediu essa ligação.
- **Numeração:** DD-nn = decisão da Parte 10; plano-Dnn = decisão de plano antigo; RN-nn = regra do dono.
- **Meio** (como o dado viaja):
  - **edge function** = rotina no servidor;
  - **webhook** = aviso automático por HTTP;
  - **outbox** = fila de saída com reenvio;
  - **cron** = rotina agendada;
  - **leitura direta de banco** = um sistema consulta o banco do outro;
  - **n8n** = automação externa na VPS.
- **Evidência:** `Sistema §N` = seção N do dossiê daquele sistema (em `sistemas/`). `arquivo:linha` = arquivo do
  repositório citado pelo dossiê. "linha N do dossiê" = linha do próprio arquivo do dossiê.
  Abreviações: DP = Departamento Pessoal V3.
- **Regras gerais de toda integração (v1.2):**
  - **Fila com reenvio e alarme:** toda integração tem fila com reenvio. O Champions mostra um painel de saúde de todas as filas (pendentes, com erro, idade da mensagem); mensagem com erro por mais de **30 minutos** gera alerta à TI pelo Zapp, e a TI reprocessa pelo painel. [A CONSTRUIR] (plano CH-71, CH-11; `claude-planos-execucao-E01.md:3654,797` · COB-C5 C5-E1-26).
  - **Trilha de auditoria:** toda integração deixa registro (RN-36): qual sistema, quando, de onde e o que mudou; o registro não pode ser apagado nem alterado e fica guardado 5 anos, selado por lote a cada hora. [A CONSTRUIR] (plano 23; detalhes técnicos são propostas plano-D56..D58; `claude-planos-23-Trilha_auditoria_cadeia_custodia.md:28,84` · COB-C5 C5-PL-08).
  - **Transportadora só por canal oficial:** API documentada ou autorização escrita. Endereço interno de portal não é usado sem autorização por escrito (risco jurídico). Sem API, vira tarefa humana + e-mail à filial (`BRASPRESS - MCP - V2/docs/braspress-endpoints-inventario.md:4-22,151` · COB-C5 C5-LG-08).

---

## 1. Integrações entre sistemas próprios

**Em uma frase:** é a lista de quem passa o quê para quem entre os sistemas da casa; quase toda seta ainda está pela metade, e a maior parte do que já anda é um sistema lendo o banco do outro.

Todas as ligações citadas nos dossiês, inclusive as só planejadas e as quebradas. É uma linha por sentido, em ordem de
origem. Quando as duas pontas descrevem a mesma ligação, ficou uma linha só, com as duas fontes.

| Origem | Destino | Dado ou evento | Meio | Status | Evidência |
|---|---|---|---|---|---|
| (emissor desconhecido) | Promo Champions V2.1 | Orçamento "V4 legado" → `quotes` (sem itens) | webhook `receive-quote-sync` sem `x-webhook-event` (segredo `QUOTE_SYNC_WEBHOOK_SECRET`) | [PARCIAL] — emissor atual NÃO VERIFICADO | Champions §6.1 (porta B) |
| (origem não informada no dossiê) | Promo Design V2 | `acesso.provisionar` (provisionar acesso; login Google Workspace) | — | [A CONSTRUIR] S-13/plano-D36 | Design §8 item 11 |
| (sem emissor) | Promo Champions V2.1 | Orçamento completo com itens e PDF → cliente + cotação + venda | webhook `receive-quote-webhook` (`QUOTE_SYNC_API_KEY`) | [PARCIAL] — nenhum arquivo do Gifts chama; `quote_sync_logs` = 0 | Champions §6.1 (porta C), §8.1 |
| Brindes Sicoob V2 | Promo Champions V2.1 | Pedido Sicoob (aprovado/consolidado) | — | — não existe, nem no plano de 100 etapas do portal; o desenho-alvo exige | Brindes_Sicoob_V2 §2, §6 Saídas, §8.1 |
| Brindes Sicoob V2 | Promo Design V2 / Promo Finance V2 / Promo Supply V2 / Fast Gravações V2 / Estoki V2 / Loggi Flow V2 / Lalamove V2 | Arte, pagamento/NF, compra, gravação, estoque, envio | — | — não existe (nem no plano): o portal registra tudo à mão, por conta própria | Brindes_Sicoob_V2 §6 Saídas, §7 |
| Brindes Sicoob V2 | Promo Gifts V4 | Orçamento | — | — não existe (nem no plano): o orçamento usa motor copiado do Gifts, sem sincronia | Brindes_Sicoob_V2 §8.3 |
| Brindes Sicoob V2 | Singu V2 | Insert/update de empresa/contato | `crm-db-bridge` aceita escrita | [DEFEITO] — a ponte do portal grava, altera e apaga empresas, contatos, endereços, fornecedores e transportadoras direto no banco do Singu, para os papéis admin e dev. Contraria a regra do dono (só o Singu grava o cadastro de empresas). Se alguém já usou: NÃO VERIFICADO | V1-C-01; `Brindes_Sicoob_V2/supabase/functions/crm-db-bridge/index.ts:267-270,1280`; `_shared/portal-access-policy.ts:6,148-153` |
| Brindes Sicoob V2 | Zapp Web V2 | Aviso por WhatsApp | Canal `whatsapp` na fila de notificação | [PARCIAL]: canal existe, envio real não encontrado | Brindes_Sicoob_V2 §6; `dispatch-notification-queue/notification-channels.ts:6,26` |
| Brindes Web V1 | Promo Champions V2.1 / Promo Gifts V4 / Singu V2 / Promo Lux V2 / Zapp Web V2 | Lead/pedido | — | — não existe (nem no plano) | Brindes_Web_V1 §2, §6 |
| Cérebro | qualquer sistema de negócio | — | — | — nenhuma ligação prevista | Cerebro §3 |
| Departamento Pessoal V3 | Fator X V2 | Colaborador e cargo | rotina de espelho | [A CONSTRUIR] regra escrita, rotina não existe | DP V3 §2, §6.2; `Fator_X_V2/AGENTS.md:122-126` |
| Departamento Pessoal V3 | Hello V3 | Funcionários, ramais e ausências (`funcionario.atualizado`, `funcionario.ausencia`) | Evento assinado (HE-03, DP-07) | [A CONSTRUIR] zero código | Hello §6, §8 item 3; DP V3 §6 (linha 54 do dossiê DP: "nenhum consome") |
| Departamento Pessoal V3 | Multiplixe V2 | Lista de usuários (provisionamento) | — | [A CONSTRUIR] (plano-D36/DP-08) | Multiplixe §8 |
| Departamento Pessoal V3 | Promo Champions V2.1, Zapp Web V2, Fuxico V2 | Colaboradores, cargos, departamentos | — | [A CONSTRUIR] (fronteira esperada); nenhum consome | DP V3 §2 (tabela de fronteiras), §6.2 |
| Departamento Pessoal V3 | Promo Finance V2 | Total da folha | — (hoje digitação ou CSV) | [A CONSTRUIR] | DP V3 §2; `Promo_Finance_V2/src/components/tributario/historico/FolhaTab.tsx:47-61` |
| Departamento Pessoal V3 | Qualquer sistema assinante | `colaborador.criado` e outros | webhook de saída `disparo-webhooks` (HMAC) | [PARCIAL] — o envio assinado existe; falta um evento do DP chamá-lo e falta sistema assinante | DP V3 §6.2; `supabase/functions/disparo-webhooks/index.ts:2-41` |
| Departamento Pessoal V3 | Sentinela V2 | Colaborador, cargo, departamento, gestor, admissão/desligamento (CPF mascarado) | leitura direta de banco: Sentinela `sync-fonte-externa` lê a view `vw_colaboradores_completo` do DP e grava `colaboradores_espelho` | [PARCIAL] — cópia criada em 06/12 (PR #546; colunas corrigidas na PR #547), usando a chave de administrador do DP (`DP_SERVICE_KEY`); falta o agendamento (não existe no repositório); não alimenta `employees`. Com isso, "nenhum sistema lê o DP" deixou de ser verdade | V4-03; `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41,232`; `20261207020000_sincronizacao_fontes_externas.sql:9-139` |
| Departamento Pessoal V3 | Task Gifts V2 | Colaboradores, cargos, departamentos | — | [A CONSTRUIR] (DP-05 "mestre de funcionários"); hoje cadastro próprio | Task Gifts §2, §6.1; DP V3 §2 |
| Departamento Pessoal V3 | Todos os sistemas | Revogação de acessos no desligamento | — | [A CONSTRUIR] (etapa "revogação de acessos" existe só dentro do DP) | DP V3 §4.6, §8 |
| Departamento Pessoal V3 | Visão V2 | Colaboradores, cargos, departamentos | — | [A CONSTRUIR] só no desenho do dono (06/12); dossiê: "não existe e não está planejado em nenhum doc" | Visão §6 Entradas, §8 |
| Estoki V2 | Fast Gravações V2 | `triagem.ok` — material liberado para gravar | — | [A CONSTRUIR] ES-08 / FA-01 | Estoki §6.1; Fast §6 #5 |
| Estoki V2 | Loggi Flow V2 | Romaneio pronto abre a coleta (`romaneio.pronto`) | — | [A CONSTRUIR] ES-17 | Estoki §6.1; Loggi_Flow_V2.md (linha 336) |
| Estoki V2 | Promo Champions V2.1 | Status / pedido completo | — | [A CONSTRUIR] ES-13 | Estoki §6.1, §8 |
| Estoki V2 | Promo Finance V2 | `triagem.ok` libera a 2ª parcela ao fornecedor | — | [A CONSTRUIR] ES-08. Regra do dono RN-21: o saldo do fornecedor só é pago depois que a triagem aprova o material | Estoki §6.1; V5-04 |
| Estoki V2 | Promo Supply V2 | Recebimento conferido | — | [A CONSTRUIR] SU-30 | Supply §6 |
| Estoki V2 | Promo Supply V2 / Promo Champions V2.1 | Divergência e devolução | — (hoje só e-mail manual ao fornecedor) | [A CONSTRUIR] ES-05 — **nota 11/12/2026:** o Supply já grava foto do defeito por item (`devolucao_itens.fotos`, bucket `documentos`, path `{tenant}/{user}/devolucoes/{devolucao}/{item}/...`), pronta para o Estoki consumir; falta só decidir o contrato (leitura direta da tabela/bucket no mesmo Supabase vs. evento/endpoint dedicado) com quem está construindo o Estoki | Estoki §3.3, §6.1; Supply PR #1047 |
| Fast Gravações V2 | Estoki V2 | Retorno gravado; `manuseio.concluido` | — | [A CONSTRUIR] ES-03 / FA-08 / FA-10 | Estoki §6.1; Fast §6 #5 |
| Fast Gravações V2 | Promo Design V2 | `os.aceita` / `os.devolvida` (aceite técnico do líder da técnica, ou devolução com motivo) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §2, §5 (regra do dono, 06/12/2026) |
| Fast Gravações V2 | Promo Design V2, Promo Champions V2.1 | `receita.aprovada` (ficha técnica versão X + fórmula da cor + arte, para a recompra) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §2, §5 (regra do dono, 06/12/2026) |
| Fast Gravações V2 | Promo Gifts V4 | `ftpt.ajuste_proposto` (o lote mostrou que a ficha técnica precisa mudar; o líder técnico aprova e nasce nova versão) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §2, §5 (regra do dono, 06/12/2026) |
| Fast Gravações V2 | Loggi Flow V2 | coleta fornecedor→gravadora e gravadora→Expedição (`gravacao.redirecionada`) | evento | [A CONSTRUIR] (LO-11) | Loggi §6.3 |
| Fast Gravações V2 | Promo Champions V2.1 | Início, primeira peça (`gravacao.primeira_peca_pronta`, `primeira_peca.aprovada` / `primeira_peca.reprovada` — toda O.S., DD-39), conclusão, problema e perdas | — | [A CONSTRUIR] FA-06 / FA-10 | Fast §6 #4; regra do dono, 06/12/2026 |
| Fast Gravações V2 | Promo Design V2 | Primeira peça pronta (foto do registro) para o coordenador de design aprovar; resultado (`primeira_peca.aprovada` / `primeira_peca.reprovada`) | evento | [A CONSTRUIR] — o Fast não tem registro de primeira peça | DD-39 (regra do dono, 06/12/2026) |
| Promo Champions V2.1 | Fast Gravações V2 | Aprovação do vendedor e, quando o pedido marca, do cliente (pelo Champions/Zapp, com foto) | evento | [A CONSTRUIR] | DD-39, DD-40 |
| Fast Gravações V2 | Promo Finance V2 | Requisição de insumos de gravação | — | [A CONSTRUIR] FA-07 | Fast §8.2 |
| Fast Gravações V2 | Promo Supply V2 | Perdas acima da tiragem abrem reposição; saldo redirecionado a gravadora externa | — | [A CONSTRUIR] FA-06 / FA-14 | Fast §6 #8 |
| Fast Gravações V2 / Promo Supply V2 | Promo Design V2 | Confirmação "arquivo recebido" / pedido de correção | — | [A CONSTRUIR] DE-05, FA-02 | Design §6.1; Fast §8.2 |
| Fast Gravações V2, Estoki V2, Loggi Flow V2, Lalamove V2, Promo Finance V2 | Promo Champions V2.1 | Etapas do pedido (gravação, triagem, faturamento, despacho, entrega) | — | [A CONSTRUIR] — `preparing/shipped/delivered` sem produtor | Champions §4.4, §6.8, §8.3 |
| Fator X V2 | Departamento Pessoal V3 / Singu V2 / Promo Gifts V4 | Espelho por rotina com `external_ref` | — | [A CONSTRUIR]: sem tabela, cron nem edge | Fator_X_V2 §8.1 item 1 |
| Fator X V2 | Promo Champions V2.1, Promo Supply V2, Loggi Flow V2, Promo Finance V2, Departamento Pessoal V3, Promo Lux V2, Promo Design V2, Estoki V2, Task Gifts V2, Zapp Web V2 | — | — | — nenhuma ligação no código (0 referências na `main` de cada um) | Fator_X_V2 §0.7, §6.2 |
| Fator X V2 | Promo Gifts V4 | Edição, criação e exclusão de `products` | Escrita direta (`datahub-query`) | [DEFEITO] — o DataHub tem telas para editar, criar e apagar produtos do Gifts, conferindo só se a pessoa está logada. Usa a chave pública do destino, que o Gifts recusa para gravar; se grava de fato: NÃO VERIFICADO. Contraria a regra "o Gifts é a fonte única de produto" | Fator_X_V2 §8.2; `datahub-query/index.ts:810-885`; V4-01 |
| Fator X V2 | Sales Machine V1 | Texto/análise gerada pelo agente | Resposta HTTP das edges | [PARCIAL] | Fator_X_V2 §6.2 |
| Fator X V2 | Sales Machine V1 | Eventos `agent.reply`, `agent.tool_call`, `agent.handoff` | Webhook `webhooks/fatorx` (receptor existe no Sales Machine) | NÃO VERIFICADO: o dossiê do Fator X não mostra emissor desse webhook | Sales_Machine_V1 §3 (rota `webhooks/fatorx`) |
| Fator X V2 | Singu V2 | Edição, criação e exclusão de empresas e satélites | Escrita direta pela edge `datahub-query` (`update_field`, `batch_update`, `create_record`, `delete_record`), sem checar papel | [DEFEITO] — mesmas telas do DataHub, também sobre um RH antigo e um banco antigo de WhatsApp; sem checar papel e sem registrar quem alterou. Com a chave pública do Singu a gravação é recusada; se grava de fato: NÃO VERIFICADO. Contraria a regra "só o dono grava" | Fator_X_V2 §0.3, §3.2, §6.2; `datahub-query/index.ts:284-311,696-917`; V4-01 (`datahub-query/index.ts:733,806,874-877,904`) |
| Fator X V2 (Lia) | Promo Finance V2 | Consultas só de leitura: recebimentos do dia, atrasados por cliente, situação de pagamento a fornecedor, a pagar no dia, por empresa. Só para colaborador ativo no DP V3 com papel Financeiro ou Diretoria; cada resposta registrada | consulta só leitura | [A CONSTRUIR] (plano FI-50) | `claude-planos-execucao-E02.md:2761-2762` · COB-C5 C5-E1-23 |
| Fuxico V2 | Promo Champions V2.1 / Promo Supply V2 | E-mail aberto, clicado, encaminhado | — | [A CONSTRUIR] — só no desenho-alvo de 06/12; 0 referências no código. A DD-03 (06/12) substitui o plano-D8/FU-01, que mandava aposentar o Fuxico: o Fuxico fica e liga o Gmail ao Champions e ao Supply | Fuxico §6, §8 itens 1-2; V3-C-04; V5-45 |
| Fuxico V2 | Sales Machine V1 | Eventos de abertura e clique | Webhook genérico do Fuxico (`webhook-dispatch`) → `webhooks/fuxico` no Sales Machine | [PARCIAL] código existe nas duas pontas; configuração NÃO VERIFICADA | Sales Machine §3 (linha 85); Fuxico §6 (`webhook-dispatch`) |
| Fuxico V2 | Singu V2 | Engajamento do contato | — | [A CONSTRUIR] — 0 referências no código | Fuxico §6 |
| Hello V3 | Promo Champions V2.1 | `lead.criado (origem=telefone)` quando há ligação recebida ou perdida | Outbox HMAC (HE-01/HE-02, plano-D8) | [A CONSTRUIR] 0 referências | Hello §6, §7 |
| Hello V3 | Singu V2 | Fim de ligação vira registro no contato, com resumo e classificação por IA | Outbox HMAC (HE-02) | [A CONSTRUIR] 0 referências a Singu no código | Hello §6, §8 item 2 |
| Hello V3 / Singu V2 | Singu V2 | Fim de ligação e classificação de conversa vindos do Zapp e do Hello (não mais do Bitrix/Evolution) | Eventos (SI-10) | [A CONSTRUIR] | Singu §8.3 |
| Lalamove V2 | Estoki V2 | coleta concluída → recebimento (sempre via Loggi) | evento | [A CONSTRUIR] (LA-07) | Lalamove §6.2 |
| Lalamove V2 | Loggi Flow V2 | `corrida.status` | evento | [A CONSTRUIR] (LA-06) | Lalamove §6.2 |
| Lalamove V2 | Promo Champions V2.1 | status da entrega para pós-venda | evento | [A CONSTRUIR] (LA-06) | Lalamove §6.2 (Champions só tem comentário de CSS) |
| Lalamove V2 | Zapp Web V2 | Avisos a motorista, fornecedor e contato de entrega | Canal `_shared/channels/zapp.ts` → `${ZAPP_API_URL}/messages/send-text` e `/send-media` | [DEFEITO] esses endpoints não existem no Zapp; sem `ZAPP_API_URL` o Lalamove cai na Evolution direta | Zapp §6.3; `Lalamove_V2/supabase/functions/_shared/channels/zapp.ts:1-12` |
| Lalamove V2 | banco externo `doufsxqlfjyuvxuezpln` | fornecedores e filiais para endereço de coleta | leitura direta de banco (`external-companies`) | [PARCIAL]; a qual sistema pertence NÃO VERIFICADO | Lalamove §1, §6.2 |
| Loggi Flow V2 | Estoki V2 | `coleta.realizada` cria o recebimento (Lalamove sempre via Loggi, LA-07) | — | [A CONSTRUIR] ES-01 | Estoki §6.1; Lalamove_V2.md (linha 473) |
| Loggi Flow V2 | Lalamove V2 | `corrida.solicitada` | evento assinado | [A CONSTRUIR] (LA-01). Decidido pelo dono em 25–26/11 (plano-D2): o Loggi decide e cota, o Lalamove executa. Hoje o Loggi chama a API da Lalamove direto (integração duplicada) | Loggi §6.3; Lalamove §6.2; V5-01 |
| Loggi Flow V2 | Promo Champions V2.1 | status da entrega (em rota, risco, atraso), `pedido.entregue` + comprovante | evento | [A CONSTRUIR] (LO-20/21/22) | Loggi §6.3, §8 |
| Loggi Flow V2 | Promo Finance V2 | pedido de NF conforme `modo_fiscal`; consumo de `nf.autorizada` | evento | [A CONSTRUIR] (LO-12/13, FI-37) | Loggi §6.3; Finance §8.1 |
| Loggi Flow V2 | Promo Finance V2 | pedido de pagamento de frete | evento | [A CONSTRUIR] (LO-24) | Loggi §7.4 |
| Loggi Flow V2 | Zapp Web V2 | Cotação e status por mensagem ("via ZAPP, nunca Evolution direto", LO-08) | — | [A CONSTRUIR] hoje o Loggi usa a Evolution direto | Zapp §6.4; Loggi §6 (linha 352 do dossiê Loggi) |
| Loggi Flow V2 | outro projeto Supabase | ponte admin | `external-db-bridge` | [PARCIAL]; destino NÃO VERIFICADO | Loggi §3.2 |
| Match | Departamento Pessoal V3 | Candidato contratado → admissão | — | — não existe (o botão `iniciar_onboarding` é só rótulo). O DP V3 tem recrutamento próprio | Match §2, §6, §8.2; Departamento_Pessoal_V3 §(Recrutamento) |
| Multiplixe V2 | Champions, Singu, Zapp, DP V3 | — | — | — nenhuma ligação no código | Multiplixe §6 |
| People Hub V2 | Terceiros não identificados | Colaboradores, vagas, departamentos | `public-api` (token Bearer, escopo `read:employees`) | [PARCIAL] consumidor NÃO VERIFICADO | People Hub §2, §6; `supabase/functions/public-api/index.ts:2-49` |
| People Hub V2 e My Place V2 | Departamento Pessoal V3 | Módulos absorvidos (porte de código) | porte manual | [A CONSTRUIR] recomendação de 24/11; 0 código portado | People Hub §1, §8 |
| Promo Brindes Premium V1 | "Receptor comercial" (CRM não escolhido) | Briefing | Webhook HTTPS assinado (HMAC) | [A CONSTRUIR]/desligado: produção sem `BRIEFING_WEBHOOK_URL`/segredo/allowlist | Promo_Brindes_Premium_V1 §6 |
| Promo Brindes Premium V1 | Promo Gifts V4 | Oportunidade → proposta | — | [A CONSTRUIR] ("integração futura") | Promo_Brindes_Premium_V1 §6; `docs/ARQUITETURA_E_INTEGRACAO.md:9-25` |
| Promo Brindes V1 | Promo Champions V2.1 / Promo Gifts V4 | Oportunidade / orçamento | — | — não existe: o vendedor redigita o pedido do site | Promo_Brindes_V1 §2, §6, §7 |
| Promo Brindes V1 | Singu V2 | Lead (empresa/contato) | Previsto como `lead.criado` no Singu; no site, o ponto previsto é o webhook `COMMERCIAL_TEAM_WEBHOOK_URL` (não configurado) | [A CONSTRUIR] | Promo_Brindes_V1 §8; Singu_V2 §(entrada de leads, linha 411) |
| Promo Champions V2.1 | Brindes Sicoob V2 | Status do pedido | — | — não existe (nem no plano) | Brindes_Sicoob_V2 §7 |
| Promo Champions V2.1 | Estoki V2 | Pedido e itens | — | [A CONSTRUIR] ES-02 | Estoki §6.1 |
| Promo Champions V2.1 | Fast Gravações V2 | `calendario.atualizado`; pedido cancelado/alterado | — | [A CONSTRUIR] FA-12/13 | Fast §8.2 |
| Promo Champions V2.1 | Loggi Flow V2 | `pedido.formalizado` (planejamento de frete) | evento | [A CONSTRUIR] (LO-01) | Loggi §6.3 (`grep champions` = 0) |
| Promo Champions V2.1 | Promo Brindes V1 | Status do pedido para a Área do Cliente | — | — não existe (nem no plano) | Promo_Brindes_V1 §8 |
| Promo Champions V2.1 | Promo Design V2 | Item do pedido aprovado (`pedido.item.criado`) para abrir a O.S. de fechamento | — (`receive-order-item`/`integration-inbound` não existem) | [A CONSTRUIR] DE-02 | Design §6.1, §8 |
| Promo Champions V2.1 | Promo Design V2 | `pedido.cancelado` / `pedido.alterado` | — | [A CONSTRUIR] DE-21/DE-22 | Design §6.1 |
| Promo Champions V2.1 | Promo Finance V2 | `credito.solicitado` (pedido da 1ª venda, cliente, CNPJ, vendedor) | outbox `credit_outbox` + cron `credit-dispatch` (1 min) → `credito-solicitacao` (HMAC) | [CONSTRUÍDO] — ida exercitada em teste: 160 pedidos de análise de teste chegaram ao Finance entre 01 e 06/12 (66 com marca "E2E", os outros sem cliente nem CNPJ, valores de R$ 10 a R$ 999). Nenhum veio de pedido real | Champions §6.2, `credit-dispatch/index.ts:30-31`; Promo_Finance_V2 §6 (linha 390); V1-D-01; V2-OP-01 (consulta só leitura no banco do Finance, 06/12) |
| Promo Champions V2.1 | Promo Finance V2 | `pedido.formalizado` (nasce conta a receber) | evento | [A CONSTRUIR] na `main` (FI-21). **Em andamento:** Champions #1079 ("venda aprovada vai para o Promo Finance", fila `sales_outbox` + `sales-dispatch`, aberta) e, no Finance, a `receber-venda-aprovada` da #750 e a `receber-venda` da #776 ("recebe a venda aprovada do Promo Champions", → `contas_receber`), ambas abertas — duas funções para o mesmo evento: escolher uma antes de mesclar. A #770 foi **fechada sem merge** em 06/12/2026 20:10 UTC. Dependem de migration no Finance: o banco ainda não tem a coluna `origem` usada pelo código | Finance §6, §8.1; V1-D-04; V2-OP-16; `gh pr view 1079`, `gh pr view 770` (CLOSED 20:10 UTC), `#750` e `#776` (OPEN) (06/12, só leitura) |
| Promo Champions V2.1 | Promo Finance V2 | `comissao.apurada` | evento | [A CONSTRUIR] (plano-D10) | Finance §6 |
| Promo Champions V2.1 | Promo Gifts V4 | `quote_status_changed` (approved/rejected/expired/sent) | trigger `trg_enqueue_v4_callback` + cron `notify-v4-quote-status` (5 min) → `V4_CALLBACK_URL` → `receive-crm-callback` (`x-api-key`) | [PARCIAL] — Gifts só aceita `approved` a partir de `draft`, mas o envio já gravou `sent` (provável recusa); `converted` não gera callback, então `order_created` não tem produtor; 2 dead letters em 11/2026 | Champions §6.1; Gifts §6.2, §8.2 |
| Promo Champions V2.1 | Promo Supply V2 | `pedido.criado` por item (represado enquanto aguarda crédito) | outbox `supply_outbox` + cron `supply-dispatch` (1 min) → `receive-os-sync` (HMAC) | [PARCIAL] — envio construído e exercitado: 285 itens chegaram ao Supply de 24 a 26/11 (nada depois). Falta o Champions mandar **valor, prazo e um vendedor cadastrado no Supply**: por isso 284 ficaram na triagem (o Supply já aceita valor). Em 06/12 a alçada provisória do Supply abriu aprovação para eles (prazo 07/12). O plano-D12 manda pausar o envio. Não há volta ao Champions | Champions §6.3; V2-OP-11 (`Promo_Champions_V2.1/supabase/migrations/20261128130000_analise_credito_primeira_venda.sql:196-206`; `Promo_Supply_V2/supabase/functions/receive-os-sync/mapping.ts:16-23`); V2-OP-04 |
| Promo Champions V2.1 | Singu V2 | Pedido emitido → `customer_purchases`; ativa o cliente, alimenta o RFM e zera o relógio de 180 dias | RPC `registrar_pedido_erp` (só service_role) | [PARCIAL] — a porta de entrada no Singu (`registrar_pedido_erp`, só `service_role`) está construída e pronta, sem teste; falta o Champions chamá-la a cada pedido (0 chamadas, por isso `customer_purchases` está vazia) | Singu §6.1, §8.2 (REV-001); migration `20260924153509`; grep vazio em `~/projetos/Promo_Champions_V2.1`; V1-A-01 |
| Promo Champions V2.1 | Zapp Web V2 | Envio de proposta e mensagens ao cliente | — | [A CONSTRUIR] — hoje o WhatsApp sai pelo `send-multichannel-message`, com a credencial que o vendedor cadastrar (Evolution, Meta, Twilio ou Z-API), sem passar pelo Zapp; 0 referências ao Zapp no código | Champions §6.5, §8.8; V1-D-11 |
| Promo Champions V2.1 | banco Supabase externo (qual: NÃO VERIFICADO) | Leitura de `clients`, `sales`, `quotes`, `products` etc. | `external-db-bridge` (allowlist) | NÃO VERIFICADO — "sem consumidor comprovado" | Champions §3.2, §6.8; Singu_V2 (linha 370) |
| Promo Champions V2.1 (export humano) | Task Gifts V2 | Resultado de vendas por vendedor para campanhas | upload manual CSV/XLSX | [CONSTRUÍDO, SEM TESTE] manual; origem exata NÃO VERIFICADO ("provavelmente export do Champions/Bitrix") | Task Gifts §3.4, §6.1; `CampaignImportDialog.tsx:244` |
| Promo Champions V2.1 / Promo Gifts V4 | Promo Design V2 | Correção pedida pelo vendedor | — | [A CONSTRUIR] DE-12 | Design §6.1 |
| Promo Champions V2.1, Promo Gifts V4, Promo Design V2, Promo Finance V2 | Task Gifts V2 | Tarefas, XP, moedas | `external-api` + `external-webhook` | [PARCIAL] — as portas de entrada foram apagadas no PR #54 (13/11); ficaram a tela de chaves e as funções `process_external_task`, sem receptor. Falta decidir: religar ou remover | Task Gifts §6.1; `git show e1b0f36^:supabase/functions/external-api/index.ts:74-221` |
| Promo Design V2 | Fast Gravações V2 | `os.closed` — job de gravação (nº da O.S., cliente texto, produto, qtd, técnica mapeada, `priority=high` fixo, data, `external_ref`). Sem arte, mockup, cores, tiragem nem nº do pedido | `integration_queue` + `integration-dispatcher` (cron 1 min) → `erp-api POST /jobs` (`x-api-key`) | [PARCIAL] — envio construído e exercitado (prova de ponta a ponta em 24/11). Falta mandar a arte (ela já fica ligada à O.S. no Design, coluna `art_asset_id`), cores, tiragem e nº do pedido; a prioridade vai sempre "high", seja qual for a urgência | Design §6.2 (`adapters/fast_gravacoes.ts:55-75`); Fast §6 #1 (`erp-api/index.ts:87-96,232-269`); V2-OP-12 |
| Promo Design V2 | Fast Gravações V2 | `os.completed` (O.S. entregue) | idem (idempotente por `external_ref`) | [CONSTRUÍDO, SEM TESTE] no envio; tratamento no Fast NÃO VERIFICADO | Design §6.2 (migration `20261203160000:30-32`); Fast §7 #14 |
| Promo Design V2 | Fator X V2 | Sugestões de IA passam pelo Fator X | — | [A CONSTRUIR] plano-D22 (plano 05 §10) | Design §6.3 |
| Promo Design V2 | Ledger (trilha P14) | Lote de auditoria | — | [A CONSTRUIR] DE-23 | Design §8 item 12 |
| Promo Design V2 | Promo Champions V2.1 | `design.created/updated` (nome, produto, SKU, miniatura, e-mail) | `integration-dispatcher` (adapter `champions`) → `receive-design-sync` → `designs_inbound` | [PARCIAL] — 1 entrega comprovada em 03/12; sem vínculo com orçamento/pedido | Champions §6.4; Promo_Design_V2 §6 (linha 222) |
| Promo Design V2 | Promo Champions V2.1 | Status a cada passo da arte/O.S.; mockup aprovado volta ao orçamento | — | [A CONSTRUIR] DE-03 | Design §7.3 |
| Promo Design V2 | Promo Champions V2.1 | Decisão do cliente sobre o mockup (link público) | — | [PARCIAL] — o link público grava a decisão em `approval_tokens`; falta avisar o Champions | Design §4.2 (`decide_approval`, `20261121110000:140-161`) |
| Promo Design V2 | Promo Supply V2 | O.S. fechada para compra | `integration-dispatcher` → `receive-os-sync` (HMAC `PROMO_DESIGN_WEBHOOK_SECRET`) | [PARCIAL] — receptor (`receive-os-sync`) e adaptador existem; o gatilho foi **desligado de propósito em 03/12** pela decisão técnica PND-10 do Design ("a O.S. tem um destino só, o Fast"); os pendentes viraram `skipped`. Hoje nenhuma O.S. do Design chega ao Supply. A DD-11 (destino) **continua pendente** — recomendação: gravação externa e fabricado → Supply; a DEC-05 de 06/12 decidiu só que a cópia da O.S. fechada fica no Design: religar o envio só para esses destinos é **[A CONSTRUIR]** | Design §6.2; V2-OP-02, V2-OP-03 (`Promo_Design_V2/supabase/migrations/20261203160000_os_integracao_so_fast_gravacoes.sql:14-50`; `docs/pendencias/PND-10-webhooks-erp.md:12-22`) |
| Promo Design V2 | Promo Supply V2 | Arquivo final da O.S. | — | [A CONSTRUIR] SU-22 | Supply §6 |
| Promo Finance V2 | CRM "Gestão de Clientes" `pgxfvjmuubtbowutlide` | clientes (só leitura) | `external-data` | [PARCIAL]; uso NÃO VERIFICADO | Finance §6 |
| Promo Finance V2 | Estoki V2 | `nf.autorizada` libera a expedição | — | [A CONSTRUIR] ES-04 | Estoki §7, §8 |
| Promo Finance V2 | Fast Gravações V2 | Máquinas (patrimônio), `patrimonio.manutencao` | — | [A CONSTRUIR] RN-32 | Fast §6 #9, §8.2 |
| Promo Finance V2 | Promo Champions V2.1 | `credito.decidido` (aprovado/reprovado, limite, parcelas) | webhook `receive-credit-decision` → `aplicar_decisao_credito` | [CONSTRUÍDO, SEM TESTE] — a volta nunca foi exercitada: 0 das 160 análises de teste foi decidida, 0 devolvida ao Champions (`decidido_em` e `callback_em` vazios) | Champions §6.2; Promo_Finance_V2 §6 (linha 391), `credito-analise/index.ts:107-138`; V1-D-01; V2-OP-01 |
| Promo Finance V2 | Promo Supply V2 | `pagamento.pago` (plano: `pagamento.efetuado`) **com o comprovante**; o Supply (Compras) envia o comprovante ao fornecedor pelo Zapp (dono, 06/12; FI-15 revogado) | evento | [A CONSTRUIR] FI-14 | Supply §6; §3 evento 17 |
| Promo Supply V2 | Zapp Web V2 | Comprovante de pagamento ao fornecedor (Compras mantém o contato com o fornecedor) | API de envio do Zapp | [A CONSTRUIR] — o Zapp ainda não tem a porta de entrada para outros sistemas (`public-api` responde 410) | dono 06/12; anexo do Zapp V-01 |
| Promo Finance V2 | Zapp Web V2 | Avisos financeiros automáticos (`aviso.financeiro.*`, DD-42): contas a pagar e a receber da semana (segunda 07h), boleto 1 dia antes, no dia e em atraso (cliente + vendedor da carteira), relatório semanal "entregue sem faturamento" | evento → API de envio do Zapp | [A CONSTRUIR] — a régua de cobrança do Finance manda WhatsApp por função própria (`executar-regua-cobranca/index.ts:253-262` → `whatsapp-ia-proativo`), sem o Zapp | Finance §6; Zapp §6.4 (grep = 0); §3 evento 45 |
| Singu V2 | Promo Finance V2 | Chave PIX validada do fornecedor + gravação da videochamada de troca (`fornecedor.chave_pix.validada` / `.trocada`, DD-43) | evento + consulta | [A CONSTRUIR] o evento — **correção v1.3 (K4-09):** o Singu já tem a tabela `pix_accounts` (`Singu_V2/supabase/migrations/20260319185913_create_pix_accounts_table.sql`), vazia e sem a validação da DD-43; o Finance aceita chave digitada (`asaas-proxy/index.ts:732-800`); PR Finance #772 (aberta) trava o PIX na chave validada | §3 evento 44; `fontes/REGRAS-PAGAMENTO-FORNECEDOR.md` §D |
| Promo Gifts V4 | Brindes Sicoob V2 | Produtos, variações, estoque, técnicas de personalização, preço, validade do preço | Edge `external-db-bridge` do próprio portal (só leitura imposta em código, cache 10 min) + cron keepalive de 4 min | [CONSTRUÍDO] | Brindes_Sicoob_V2 §6 Entradas; `_shared/external-read-only.ts:19-21` |
| Promo Gifts V4 | Estoki V2 | Cadastro de produto (nunca o estoque) | edge `produtos-sync` + cron 30 min (até 5.000 SKUs/execução) | [CONSTRUÍDO] — 20.877 produtos | Estoki §6.1 (`produtos-sync/index.ts:1-19`; migration `20261126130000`) |
| Promo Gifts V4 | Fast Gravações V2 | Ficha técnica das técnicas (área, cores, tempo) | — | [A CONSTRUIR] FA-09 / GI-04 | Fast §6 #7 |
| Promo Gifts V4 | Promo Design V2, Fast Gravações V2 | `ftpt.validada` / `ftpt.versionada`: ficha técnica Produto × Técnica (FTPT), dona = Gifts, editada só pelos líderes técnicos do Fast; o Design herda a ficha na O.S. Base existente: `product_group_location_techniques` e `product_component_location_techniques` | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §2, §5 (regra do dono, 06/12/2026) |
| Promo Gifts V4 | Fator X V2 | Produtos, variantes, custo do fornecedor, técnicas e preço de gravação | Leitura direta de banco (`SUPABASE_URL_FUCHSIAKITE`) | [PARCIAL] | Fator_X_V2 §3.1, §6.1 |
| Promo Gifts V4 | Loggi Flow V2 | cotação de frete `POST /freight-quote` | rotina no servidor (edge function) | [A CONSTRUIR]: contrato só em documento do Gifts; Loggi não tem a rotina e o Gifts não chama | Loggi §3.2, §6.3; Gifts §6 (`docs/frete/contrato-cotacao-loggi.md`) |
| Promo Gifts V4 | Promo Brindes Premium V1 | 9 campos de `v_products_public` por ID | Script `sync-site-catalog.mjs` (leitura, sob demanda) | [CONSTRUÍDO] | Promo_Brindes_Premium_V1 §3, §6 |
| Promo Gifts V4 | Promo Brindes V1 | Catálogo público (nome, SKU, imagens, cores, mínimo, categorias; sem preço) | Leitura direta de banco: views `v_site_products_public` / `v_products_public`, chave publishable; contrato vigiado diariamente (`catalog-contract.yml`) | [CONSTRUÍDO]. O Gifts cita o site como leitor (plano GI-17) | Promo_Brindes_V1 §1, §6; `docs/agentes/banco.md:7-30`; Promo_Gifts_V4 §(gatilho de entrada, linha 567) |
| Promo Gifts V4 | Promo Champions V2.1 | `quote.sent` (só cabeçalho: nº, status, cliente, total, e-mail do vendedor) | botão → edge `quote-sync-promo-champions` → webhook `receive-quote-sync` (fluxo A, HMAC) | [DEFEITO] — emissor aponta para o banco antigo `rapjswienfhkobhlamxb`; o banco atual é `usyxfpqlsspldubptrdl`. Mesmo no banco certo, só vira espelho `quotes_inbound` (admin) | Gifts §6.1, `quote-sync-promo-champions/index.ts:16`; Champions §6.1, §8.1–2 |
| Promo Gifts V4 | Promo Champions V2.1 | `quote.<status>` a cada mudança de status | trigger `fn_notify_champions_on_quote_status` + `net.http_post` para URL no Vault `CHAMPIONS_RECEIVE_QUOTE_SYNC_URL` (segredo `WEBHOOK_DISPATCHER_SECRET`) | NÃO VERIFICADO — URL do Vault não conferida; log marca `delivered` sem ver a resposta HTTP | Gifts §6.1, §4.4; Champions §6.1 |
| Promo Gifts V4 | Promo Design V2 | Pedido de layout, status de mockup por item, correção | — | [A CONSTRUIR] (GI-11..14) | Gifts §6.6, §8.14 |
| Promo Gifts V4 | Promo Design V2 | Catálogo: produtos, variações, categorias, áreas e técnicas de gravação | leitura direta de banco (REST, chave anônima; cai para catálogo local se falhar) | [CONSTRUÍDO] | Design §6.1; `src/features/mockup/hooks/use-products.ts:122-497` |
| Promo Gifts V4 | Promo Supply V2 | Catálogo (mestre de produto, plano-D34) | `external-db-bridge` do Supply (leitura) | [PARCIAL] — vínculo `pim_product_id` 0%. O GI diz "não existe" porque o Gifts não chama nada | Promo_Supply_V2 (linha 311); Gifts §6.6 |
| Promo Gifts V4 | Promo Supply V2, Promo Design V2, Fast Gravações V2 | `produto.*`, `gravacao.*`, ficha técnica das técnicas | API assinada (a criar) | [A CONSTRUIR] (plano-D34; GI-03/04/27; FA-09) | Gifts §7.6, §8.13; Fast_Gravacoes_V2 (linha 334) |
| Promo Gifts V4 | Sentinela V2 | Produtos e técnicas de personalização | leitura direta de banco (`products`, `product_personalization_options`) | [PARCIAL] — cópia criada em 06/12 (PR #546; colunas corrigidas na PR #547) com a chave de administrador do Gifts (`PROMO_GIFTS_SERVICE_KEY`); falta o agendamento; uso no Sentinela não definido | Sentinela §6; `sync-fonte-externa/index.ts:277-310`; V4-03 |
| Promo Gifts V4 | Singu V2 | Catálogo (7.974 produtos, chave `sku`) para sugerir ofertas | Edge `sync-product-catalog` (lê `ERP_SUPABASE_URL`) | [PARCIAL] sem cron e sem chamador | Singu §3.8, §6.1 (MKT-040) |
| Promo Gifts V4 | Tributus | imposto no orçamento | — | NÃO VERIFICADO se há consulta | Tributus §2 |
| Promo Gifts V4 | Zapp Web V2 | Produtos, variações, categorias e fornecedores para o cartão de produto | Leitura direta de banco pela edge `promogifts-catalog` | [CONSTRUÍDO, SEM TESTE] código; uso NÃO VERIFICADO | Zapp §6.5; `promogifts-catalog/index.ts:379-383` |
| Promo Gifts V4 / Promo Champions V2.1 | Promo Design V2 | Pedido de layout / briefing do orçamento (O.S. de criação) | — | [A CONSTRUIR] DE-08 (GI-11 no Gifts) | Design §6.1 |
| Promo Hub (protótipo B) | Promo Champions V2.1 → Promo Finance V2 → Promo Supply V2/Estoki V2 → Fast Gravações V2 → Loggi Flow V2 | Pedido passando pelas etapas | Só rótulos em lista fixa, dados aleatórios | [A CONSTRUIR] (mock) | Promo_Hub §2, §6; `OrderKanban.tsx:70-104` |
| Promo Lux V2 | Promo Champions V2.1 | Nada direto; empresa chegaria via Singu | — | [A CONSTRUIR] (SI-03) | Lux §6.2; Champions §6.8 ("0 referências") |
| Promo Lux V2 | Sales Machine V1 | Empresas ICP (`public-api/companies`), decisores (`oracle-search-decisors`), enriquecimento (`oracle-enrich-contact`) | API REST | [DEFEITO] — SM manda `Authorization: Bearer` e `?resource=`; Lux exige `X-API-Key` e `/public-api/companies`; decisores: SM manda `company_id`, Lux exige `company_name` + `departments`; `api_keys` = 0 | Lux §6.2; Sales Machine §6, `Sales_Machine_V1/src/integrations/external/lux.server.ts:14,23-47`; `Promo_Lux_V2/supabase/functions/public-api/index.ts:4-8,311-321`; `oracle-search-decisors/index.ts:66-68` |
| Promo Lux V2 | Sales Machine V1 | Eventos do Lux | webhook | [DEFEITO] — Lux assina `X-Webhook-Signature` com `{event,data}`; SM exige `x-signature` com `{event_type,payload}` | Lux §6.2; Sales Machine §6, `webhooks/lux.ts:5-8,22` |
| Promo Lux V2 | Singu V2 | Empresas e contatos captados em redes sociais e fontes públicas (Receita/CNPJá, Google Maps, sites, Instagram, LinkedIn via Lusha/Apollo), entrando como prospect no rodízio (DD-41) + API de stakeholders com cota | `empresa.icp_captada` (§3 evento 2) | [A CONSTRUIR] — o Lux **alimenta** o Singu, que é o dono (DD-46); LX-01 / E11-163..171 "não iniciado"; hoje a única saída do Lux é o Bitrix24 (`oracle-push-bitrix/index.ts:80`) | Lux §6.2, §8; Singu_V2 (linha 411); COB-C4 L01–L05 |
| Singu V2 | Promo Lux V2 | Espelho somente leitura de fornecedores e transportadoras | leitura (`Promo_Lux_V2/src/hooks/useEspelhoEntidades.ts:10`) | [CONSTRUÍDO, SEM TESTE] — PR #459 (06/12); se a rotina de sincronização já roda: NÃO VERIFICADO (`EspelhoView.tsx:254`) | COB-C4 L05 |
| Promo Supply V2 | Estoki V2 | Pedido de compra e previsão de chegada | — (`lotes.pedido_compra` é texto livre) | [A CONSTRUIR] ES-05 | Estoki §3.2, §6.1 |
| Promo Supply V2 | Loggi Flow V2 / Lalamove V2 | `compra.coleta_autorizada` (interna → Lalamove, externa → Loggi) | — | [A CONSTRUIR] SU-29 | Supply §6; Lalamove_V2.md (linha 474) |
| Promo Supply V2 | Promo Champions V2.1 | Status da compra; `compra.criada` | — | [A CONSTRUIR] SU-05/SU-40 | Supply §6; Champions §6.3 ("sem volta") |
| Promo Supply V2 | Fast Gravações V2 | `compra.primeira_peca_pronta`: foto da primeira peça do fornecedor (fabricado) ou da gravadora (gravação externa) para o registro no Fast | evento | [A CONSTRUIR] — o Supply só tem a situação interna "primeira peça" (`Promo_Supply_V2/supabase/migrations/20260517123005_23dd31d1-6cda-4234-9f92-7307db517b26.sql:16`) | DD-39 (regra do dono, 06/12/2026) |
| Promo Supply V2 | Promo Design V2 | Aprovação da O.S. por Compras (`os.aprovada_compras`) | — | [A CONSTRUIR] DE-17 | Design §6.1 |
| Promo Supply V2 | Promo Finance V2 | `pagamento.solicitado` (pagar fornecedor) | evento | [A CONSTRUIR] (FI-10); o Supply não tem produtor. Decidido pelo dono em 25/11 (plano-D1): o Finance paga, o Supply só pede. Hoje o gatilho `trg_auto_create_pagamento_on_delivery` faz o Supply registrar o pagamento sozinho | Finance §6; Supply §6 (outbox sem alvo Finance); V5-01; V2 (conferido) |
| Promo Supply V2 | Zapp Web V2 | Mensagens a fornecedores e motoristas (primeiro cliente previsto do gateway) | `POST /functions/v1/integration-send` + webhook de status HMAC | [A CONSTRUIR] 102 etapas, 0 feitas | Zapp §6.3; `docs/integracoes/PLANO_GATEWAY_MENSAGENS_SMS_102_ETAPAS.md:1-80`; Supply §6 (SU-09/18) |
| Promo Supply V2 | Zapp Web V2 | Pedido de compra enviado ao fornecedor | — | [A CONSTRUIR] SU-09/18 | Supply §6 |
| RH antigo `hncgwjbzdajfdztqgefe` (fora da lista) | Fator X V2 | Colaboradores, cargos, departamentos, ponto | leitura direta de banco (`SUPABASE_URL_GESTAO`) | [DEFEITO] aponta para banco de RH antigo em vez do DP V3 | dossiê Fator X §6.1 (linhas 33-35, 356, 451) |
| Sales Machine V1 | Fator X V2 | Pedido de mensagem por agente de IA, teste, consulta ao Cérebro | REST (`agent-workflow-runner`, `quick-agent-test`, `cerebro-query`) | [PARCIAL] — configuração em produção NÃO VERIFICADA; único consumidor do Fator X em código | Sales Machine §6; Fator_X_V2 §6 (linha 363) |
| Sales Machine V1 | Fuxico V2 | Criar link/pixel rastreado | REST (`email-tracking.server.ts:38-42`) | [PARCIAL] — só se configurado; o dossiê do Fuxico não cita o SM | Sales Machine §6 |
| Sales Machine V1 | Promo Champions V2.1 | Lead quente (handoff) | — | [A CONSTRUIR] — sem endpoint (RF-09); plano-D21 manda portar o motor para o Champions | Sales Machine §6, §8; Champions (plano-D21 citado em Sales Machine §2) |
| Sales Machine V1 | Singu V2 | Pedido de envio WhatsApp (`evolution-api`), SMS (`send-sms-campaign`), e-mail (`sequence-processor`), próxima melhor ação, playbook | REST nas edges do Singu | [PARCIAL] — `entity_map.singu_id` nunca é preenchido, então ninguém recebe | Sales Machine §6, `singu.server.ts` |
| Sales Machine V1 | Zapp Web V2 | Envio de mensagens | — | [A CONSTRUIR] (plano-D21 + ZA-01) | Sales Machine §2, §8 |
| Singu V2 | Brindes Sicoob V2 | Empresas, contatos, endereços, e-mails, telefones, customers/suppliers/carriers | Edge `crm-db-bridge` do portal | [CONSTRUÍDO] leitura. **Atenção:** o portal também grava no Singu (ver a linha Brindes Sicoob V2 → Singu V2). O dossiê do Singu não lista o Sicoob entre os consumidores | Brindes_Sicoob_V2 §2, §6; `crm-db-bridge/index.ts:267-270`; Singu_V2 §6 |
| Singu V2 | Fator X V2 | Empresas (clientes, fornecedores, transportadoras), contatos, satélites, usuários | Leitura direta de banco pela edge `datahub-query`, com chave anon do Singu (`SUPABASE_URL_BANCODADOSCLIENTES`) | [PARCIAL]: código pronto; variáveis em produção NÃO VERIFICADO. O Singu confirma o consumo e avisa que, sob a RLS dele, a chave anon "deve enxergar pouco" | Fator_X_V2 §6.1; `datahub-query/index.ts:45-55`; Singu_V2 §6 (linha da tabela "Fator X V2") |
| Singu V2 | Hello V3 | Telefone e WhatsApp do contato (desenho do dono de 06/12) | — | [A CONSTRUIR] sem código; o Hello tem `contacts` próprio importado do Bitrix | Hello §2, §5 |
| Singu V2 | Loggi Flow V2 | clientes, fornecedores, transportadoras por CNPJ | rotina de espelho | [A CONSTRUIR]: regra escrita, rotina não existe | Loggi §6.3 (`docs/FONTE-DE-DADOS-CADASTROS.md:13-74`) |
| Singu V2 | Promo Champions V2.1 | Cliente e contato por id e CNPJ, com dedupe | API assinada (SI-01) | [A CONSTRUIR] (SI-01) — hoje o Champions usa a própria tabela `clients` e casa o cliente por e-mail e, se não achar, por telefone, descartando o id do Singu. Base possível para a API: a porta `external-data` e o servidor MCP de CRM que o Singu já tem | Singu §6.3, §8.3; `Promo_Champions_V2.1/docs/estado/13_INTEGRACOES.md:96`; V1-A-08 e V1-D-09; V4-06 (`Promo_Champions_V2.1/supabase/migrations/20261001190000_dedupe_unique_constraints.sql:140-165`) |
| Singu V2 | Promo Champions V2.1 | Perfil do comprador (antigo SPA 1954 do Bitrix) | — (SI-08) | [A CONSTRUIR] | Singu §8.3 |
| Singu V2 | Promo Finance V2 | Empresas, clientes, fornecedores e contatos para consulta | Leitura direta de banco pela edge `external-data` do Finance (chave de serviço do Singu) | [PARCIAL] uso NÃO VERIFICADO. O Finance tem uma função com o mesmo nome do Singu (`external-data`); qual das duas é usada: NÃO VERIFICADO | Singu §6.3; `Promo_Finance_V2/.env.example:96-99`; Finance §6; V1-A-08 |
| Singu V2 | Promo Gifts V4 | Empresas, contatos, endereços, telefones, e-mails, fornecedores, transportadoras | leitura direta do banco do Singu pela edge `crm-db-bridge` (escopo por vendedor) | [CONSTRUÍDO] leitura. **Atenção:** a mesma ponte guarda a chave de administrador do Singu e permite gravar, alterar e apagar em 9 tabelas dele (com cargo + MFA). Nenhuma tela do Gifts usa a escrita hoje | Gifts §6.4; Singu_V2 §6 (linha 366); V4-02; V1-D-07 (`Promo_Gifts_V4/supabase/functions/crm-db-bridge/index.ts:40,109,715,748,769,936`) |
| Singu V2 | Promo Supply V2 | Fornecedores (plano-D34: o Singu é mestre de fornecedor) | Segredo `SINGU_SUPABASE_SECRET_KEY` citado só em docs | [A CONSTRUIR] integração por código não encontrada | Singu §6.3; `Promo_Supply_V2/AGENTS.md:95`; Supply §6 |
| Singu V2 | Sales Machine V1 | Respostas, opt-out ("pare") e bounces | Webhooks `webhooks/singu` e `webhooks/singu-bounce` no Sales Machine | [CONSTRUÍDO, SEM TESTE] código do lado do Sales Machine; envio pelo Singu NÃO VERIFICADO | Sales Machine §3 (linhas 82-83 do dossiê) |
| Singu V2 | Sentinela V2 | Empresas (papel cliente/fornecedor/transportadora) e contatos | leitura direta de banco (`sync-fonte-externa` lê `companies`, `contacts`, `suppliers`, `carriers`) | [DEFEITO] — cópia criada em 06/12 (PR #546) com a chave de administrador do Singu, mas pede colunas que não existem em `companies` (`name, phone, email, address, city, state`) e não pagina (a API devolve no máximo 1.000 linhas). A PR #547 (06/12) corrigiu DP e Gifts, mas não o Singu. Pelo código, a cópia do Singu falha (não executada) | V4-03; `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41,141-190` (colunas em `:142-146` no commit `dc0f25a79`) |
| Singu V2 | Todos os consumidores | Eventos `empresa.criada/atualizada`, `contato.*`, `responsavel.alterado` | Outbox (SI-02) | [PARCIAL] — **corrigido em 09/12/2026 (v1.6)**: o Singu **tem** a fila desde a `20261207015200_promo_eventos` (tabelas `outbox`, `outbox_entregas`, `evento_destinos`, `evento_inbox` e as 4 funções do kit, conferidas em produção). O que faltava era o código: o `.promo-tarefas.lock` parou na 0.3.1 pedindo só a pasta `sql` e nunca trouxe `eventos-inbox` nem `eventos-despachante`. Entregue na branch `claude/feat-barramento-singu-261209-1120` (vendor-sync 0.4.0, 7 RPCs do painel, tela `/admin/barramento`). **Produtor entregue em 09/12 (v1.7)**, na branch `claude/feat-produtor-cadastro-261209-1900`: a `20261209190000_barramento_produtor_cadastro.sql` publica os 5 tipos (`empresa.criada`, `empresa.atualizada`, `responsavel.alterado`, `contato.criado`, `contato.atualizado`) por gatilho em `companies` e `contacts`, na mesma transação do fato, só quando muda campo de identidade e com `campos_alterados` no envelope. O responsável é `companies.user_id` (medido: `customers` tem 0 linhas), carga do Bitrix e `app.bulk_import_mode` não publicam, e o payload não leva DISC/VAK, `lead_score`, `notes`, CPF nem nascimento. 22 asserções em PostgreSQL 16.15 local; teste em `tests/rls/eventos_cadastro_produtor.sql`. **Falta ao dono:** aplicar as duas migrations, publicar as 2 edges, cadastrar os segredos, agendar o cron e **decidir quem assina cada tipo**. 0 rotas e 0 eventos até isso acontecer. O **DP** segue sem fila | Singu §8.3; V4-14; ANDAMENTO EX-94 |
| Singu V2 | Visão V2 | "Leitura externa" | — | NÃO VERIFICADO: o Singu cita só um doc do Visão; o dossiê do Visão diz zero chamadas a `singu` | Singu §6.3 (`Visao_V2/docs/agentes/banco.md:12`); Visão §6 |
| Singu V2 | Zapp Web V2 | Ficha 360, inteligência e painel lateral do contato por telefone, empresas por lote de telefones, busca avançada, nomes de empresa e cargo | Leitura direta de banco pela edge `crm-integration` (allowlist de 40 tabelas + RPCs `get_contact_360_by_phone`, `get_contact_sidebar_by_phone`…) | [CONSTRUÍDO] — mas com a chave de serviço do Singu guardada no Zapp e sem filtro por carteira: quem vê a conversa vê tudo, inclusive o perfil comportamental. Alvo (DD-47): leitura assinada `singu.contato.consultar` / `singu.carteira.dono`, filtrada por carteira e departamento (RN-30), sem cópia editável no Zapp | Zapp §6.2; `Zapp_Web_V2/supabase/functions/_shared/crm-integration-contract.ts:9-19`; Singu §6.3; anexo do Zapp §2 |
| Promo Champions V2.1 | Zapp Web V2 | Contexto da conversa: orçamento e validade, pedido e etapa com prazo, cadência, crédito e boletos (do Finance), último NPS (`champions.cliente.resumo`; eventos `champions.*`, §3 eventos 42–43) | consulta assinada + evento | [A CONSTRUIR] — o Zapp não lê nada do Champions (0 referências); a aba de vendas do Zapp lê uma tabela local vazia **[DEFEITO]** (`SalesViewTab.tsx:18-40`) | anexo do Zapp Z-14..Z-18; DD-47 |
| Singu V2 | Zapp Web V2 | Público do Multiplix (empresas por papel, ramo, UF) | Edge `multiplix-audience` + RPCs `multiplix_*` que não estão versionadas em nenhum repo | [PARCIAL] | Zapp §3.3, §8 item 8 |
| Task Gifts V2 | Departamento Pessoal V3 | Pontuação do colaborador no portal `/portal` | — | [A CONSTRUIR] | DP V3 §8 (`04_Portal do Colaborador - Bitrix24.xlsx`) |
| Task Gifts V2 | Departamento Pessoal V3 | Remuneração variável | — | [A CONSTRUIR] (planilha e campo Bitrix "REMUNERAÇÃO VARIÁVEL - TASK GIFTS R$") | Task Gifts §7.7, §9 |
| Task Gifts V2 | Promo Supply V2 / Promo Finance V2 | Prêmio resgatado (compra/pagamento) | — | — não existe (nem no plano) | Task Gifts §6.2, §8.6 |
| Task Gifts V2 | Qualquer sistema assinante | `task.completed`, `task.overdue`, `user.level_up`, `user.achievement_unlocked`, `attendance.check_in`, `quest.completed`, `kudos.given` | webhook de saída `webhook-dispatcher` (HMAC, contrato v2) | [PARCIAL] nenhum evento de negócio chama o dispatcher; 0 assinantes | Task Gifts §6.2; `src/pages/WebhookSubscriptionNew.tsx:18-26` |
| Tributus (módulo do Promo Finance V2) | Promo Finance V2 | — | mesmo código e banco | [CONSTRUÍDO, SEM TESTE] no código (não é integração: é módulo interno) | Tributus §1, §4 |
| Visão V2 | Demais sistemas próprios | — | — | — nenhuma ligação no código (busca em `src/` e `supabase/functions/`) | Visão §2, §6 |
| Visão V2 | Departamento Pessoal V3 | Trecho de vídeo e áudio como prova de advertência | — | [A CONSTRUIR] | `Modelos - Bate Papo Interno - Bitrix.xlsx` L41–44 · COB-C2 C2-05 |
| Zapp Web V2 | Fator X V2 | Contatos e mensagens de WhatsApp | Leitura direta do banco legado `rhqfnvvjdwvnulxybmrk` ("backupgiftstore"), não do banco do Zapp | [DEFEITO] — o Fator X lê o banco antigo `rhqfnvvjdwvnulxybmrk` ("backupgiftstore") em vez do banco do Zapp, onde as conversas são gravadas hoje | Fator_X_V2 §3.1, §6.1; V3-C-12; V4-01 (`datahub-query/index.ts:45-55`) |
| Zapp Web V2 | Lalamove V2 | Entregue, lido, resposta do motorista | `zapp-callback` no Lalamove (HMAC) | [DEFEITO] o Zapp não emite esses eventos; no Lalamove a edge está com `verify_jwt=true` e recusaria a chamada | Zapp §6.3; Lalamove §3 (linha 315 do dossiê Lalamove) |
| Zapp Web V2 | Promo Champions V2.1 | E-mail ou conversa que vira lead (ZA-21, plano-D8); "Venda realizada" no encerramento | — | [A CONSTRUIR] — encerrar a conversa como "Venda realizada" ainda não gera pedido | Zapp §4.1, §6.5; Fuxico §1 (ZA-21) |
| Zapp Web V2 | Singu V2 | Interação de cada conversa encerrada (canal, resumo, sentimento, atendente). Alvo (DD-45): `interacao.registrada` para **cada** mensagem, ligação de WhatsApp e SMS, guardada para sempre no Singu | Outbox `crm_sync_outbox` → cron `crm-sync-outbox` (2 min) → RPC `sync_interaction_from_zapp` | [DEFEITO] — manda um resumo por conversa encerrada, não cada interação (§3 evento 35). Fila e envio construídos. 474 conversas antigas (26/09 a 05/10) aguardam porque faltam 2 segredos no cofre do Zapp (`crm_sync_outbox_url`, `crm_sync_outbox_cron_secret`; só o dono cadastra). **O que destrava de verdade:** cadastrar os segredos envia só essas antigas; item novo só nasce quando o atendente encerra a conversa na tela do Zapp. Em implantação, a equipe ainda responde pelo celular (17 encerramentos pela tela até 27/09). O vínculo `crm_contact_links` (contato do Zapp ↔ do Singu) está construído e vazio até a fila rodar | Zapp §6.2, §4.7; `crm-integration/index.ts:55-85,626`; commit `1d57bbfdf48` (#3708); Singu §6.1; V1-B-01, B-03, B-04 |
| Zapp Web V2 | Singu V2 | Edição de campos de `companies` e `contacts` (admin/supervisor) | Edge `crm-integration` (`MUTABLE_FIELDS`) | [CONSTRUÍDO, SEM TESTE] código; uso NÃO VERIFICADO. **Contra a DD-47** (o Zapp lê, não edita): recomendação do anexo Z-D3 — o botão passa a abrir a ficha no Singu | Zapp §6.2; `crm-integration-contract.ts:23-34` |
| Zapp Web V2 (dados) | Singu V2 (projeto Supabase) | Schema `zapp_history` + 20 edges de IA hospedados no banco do Singu | Mesmo projeto Supabase | [PARCIAL] crons `zapp-*` inativos; quem chama as edges está NÃO VERIFICADO | Singu §3.8, §3.9, §8.5 |
| Zapp Web V2 | Singu V2 | Identificação do contato quando o WhatsApp entrega só o **LID** (código de identidade no lugar do telefone): guardar o par LID + telefone; procurar o telefone já conhecido antes de criar contato; o que não resolver vai para fila de conferência, nunca vira cadastro novo no Singu; juntar duplicados só com autorização do dono | — | [A CONSTRUIR] (595 de 1.515 contatos do V2 marcados "LID legado"; 44.064 registros com LID gravado como telefone, ago/2026) | `plano-lid-jid-evolution-50-etapas.md:1-40`; `PLANO_ZAPP_WEB_V2_100_ETAPAS.md:360` · COB-C5 C5-LG-12 |
| Sentinela V2 | Departamento Pessoal V3 | Print do PC ou do celular corporativo como prova de advertência | — | [A CONSTRUIR] | `Modelos - Bate Papo Interno - Bitrix.xlsx` L41–44 · COB-C2 C2-05 |
| Sistemas donos | Banco "BrasilMarcas" (VPS), schema `analytics` → Metabase | Cópia dos dados para relatórios da diretoria (só leitura); nenhum sistema grava dado de operação lá (plano-D23) | evento ou carga | [A CONSTRUIR] (25 visões e 3 visões materializadas existem; Metabase parado) | `claude-planos-00-README.md:250`; `claude-planos-16-Sistemas_na_VPS.md:187,212` · COB-C5 C5-ME-07, C5-IF-03 |

**Observações do lote de Operação:**
- O Design tem `external-db-bridge` (ações `sync_order`, `fetch_inventory`, `update_status`) que nenhum sistema da casa chama [PARCIAL] (Design §3.2, `contract.ts:9-10`). O Fast tem `external-db-bridge` órfã (Fast §3.2); no Estoki está marcada "removido" (Estoki §3.9).
- Processos paralelos fora de sistema próprio, ainda possivelmente vivos (uso NÃO VERIFICADO): Painel Compras (`TIPROMO/painel-compras`) trata "FAST GRAVAÇÃO" como fornecedor de gravação; planilha Apps Script "Fast Gravações" (fev/2026); planilha de manuseio do dia (Fast §6 #10-11, §8.4).
- Risco de duplicidade: o mesmo item pode entrar duas vezes no Supply (Champions usa id do item, Design usa id da O.S.) (Supply §3.2, `mapping.ts:15`). Hoje o risco está contido porque o envio do Design ao Supply foi desligado em 03/12.
- Atalho já existente para a aprovação do cliente por link: o Gifts tem a base de banco (`quote_approval_tokens`, `submit_quote_response`, sem página pública) e o portal Sicoob tem aprovação com assinatura funcionando em código (`quote-approval/index.ts:34-79`) (V1-D-03, C-02).
- Terceiro lugar decidindo o vendedor: o Champions tem roteamento automático de leads (`/lead-routing`, PR #878, 02/12), além da carteira do Singu e das regras do Zapp. O dono precisa escolher uma regra só (V1-D-05).


### 1-A Complemento v1.3: achados do Bitrix (telas e BizProc) e das conversas com IA

Fontes: `fontes/MUDANCAS-E11.md` §5 (Parte 7), `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md` (mapa 7.2, §5.5, DIV-*), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md`, `fontes/conversas/ANALISE-K4.md`. Vale o dono onde o código contradiz.

| Origem | Destino | Dado ou evento | Status | Evidência |
|---|---|---|---|---|
| Hello V3 | Singu V2 → Champions | `lead.criado` **só** para ligação **de entrada** de número que o Singu não conhece (hoje o Bitrix cria lead para toda ligação desconhecida, 473 de 474 leads de 01/11 a 05/12; ligação de saída vira só `interacao.registrada`, DD-45) | [A CONSTRUIR] | MUDANCAS-E11 §5 Parte 3; DIV-G01 |
| Zapp Web V2 / Hello V3 | Bitrix24 | `crm.lead.add` (criar lead no Bitrix) | [DEFEITO] — a desligar: `Hello_V3/supabase/functions/bitrix-api/index.ts:137-139`; Zapp `bitrix-api` (DIV-A10; PR Zapp #3663) | §4; RB Onda 8 |
| Bitrix24 | n8n | 139 chamadas (21 BizProc + 118 robôs de etapa; 17 em URL de teste), sem credencial | [CONSTRUÍDO] no legado, **sem autenticação** — requisito de assinatura no herdeiro (§3-B) | Parte 8-B §8B.6 |
| n8n `PIX - Validacao` (chamado pelo BizProc 4764/4766) | banco da VPS `supplier_pix_keys` | validação de chave PIX | [DEFEITO] — 3 `UPDATE` sem filtro: validar uma chave valida todas; requisito do Singu/Finance (DD-43, RB-015) | anexo Bitrix §5.5; 8B.9 nº 3 |
| n8n `Buscar Fornecedores Compras Gravação` | Bitrix SPA 2018 | "Limpa Campo" | [DEFEITO] — grava na SPA errada; requisito do Supply (DIV-TG06) | anexo Bitrix §5.5 |
| Qualquer sistema (evento da malha) | sistema do próximo time | **criar a tarefa do próximo colaborador** (DD-88): ex. `compra.emitida`/`pagamento.solicitado` (Supply) → "Pagar fornecedor" (Finance); arte pedida (Champions/Gifts) → mockup por item (Design); material enviado → "Confirmar recebimento" (Estoki). O dono da regra gatilho→tarefa é o sistema de destino | [A CONSTRUIR] — 31 regras no anexo de tarefas §3; componente `promo-tarefas` com `tarefas-inbox` (PR #2) | evento 46 |
| Promo Champions V2.1 | Promo Supply V2 | pacote por item **sem valor, prazo, técnica e grupo** | [DEFEITO] (mapa 7.2, Item 2054) — por isso 284 itens parados na triagem | anexo Bitrix §7.2 |
| Promo Supply V2 (entrada) | — | apaga o grupo de produção do item na entrada | [DEFEITO] (DIV-C03) | anexo Bitrix §9 |
| Promo Champions V2.1 **e** Promo Design V2 | Promo Supply V2 | o mesmo item chega pelos dois caminhos (compra em dobro) | [DEFEITO] (FA-18) | `Promo_Champions_V2.1/supabase/migrations/20261126090000_champions_supply_outbox.sql` |
| Promo Design V2 | Fast Gravações V2 | O.S. funde técnicas e manda prioridade fixa "alta" | [DEFEITO] (DIV-B02, DIV-B03) | linha `os.closed` acima |
| Promo Supply V2 | (ele mesmo) | aprova e marca "pago" (`Promo_Supply_V2/src/hooks/usePagamentos.ts:221-239`); e o Finance tem tela própria de pedido de compra | [DEFEITO] contra DD-10/DD-43 (DIV-C01, DIV-C02). Em andamento: PR Supply #865 (RB-008) e Finance #772 (abertas em 06/12) | evento 16 |
| Promo Gifts V4 | Promo Supply V2 | botão "Pedir Reposição" → `fn_create_purchase_order`, função inexistente | [DEFEITO] (K4-09) — `Promo_Gifts_V4/src/components/inventory/PurchaseOrderModal.tsx:60` | Parte 2.3-A |
| Singu V2 | Supply, Loggi | nota e homologação de fornecedor e transportadora (já existem no Singu, sem uso) | [A CONSTRUIR] a leitura; o motor está [CONSTRUÍDO, SEM TESTE] no Singu (K4-09) | Parte 2.3-A |
| Painel Compras / Cotações da VPS e Apps Script "CRM Vendas" | banco da VPS | operação real de compra, frete e aprovação de pedido | [CONSTRUÍDO] no legado — regras a herdar (K4-05, K2-06, FA-26, FA-28) | Parte 6 §9 |

---

## 2. Integrações externas

**Em uma frase:** são os serviços de fora (WhatsApp, banco, nota fiscal, fornecedores, transportadoras, IA); vários sistemas ligam no mesmo serviço cada um por conta própria, e boa parte da automação viva está no n8n, fora dos repositórios.

### 2.1 Visão por serviço (os pedidos do dono)

| Serviço externo | Quem usa e status | Observação |
|---|---|---|
| **Evolution API** (WhatsApp) | Zapp Web V2 [CONSTRUÍDO] (Evolution GO, instância `PRINCIPAL`) · DP V3 [CONSTRUÍDO] (32 mensagens em 01/12) · Sentinela V2 [CONSTRUÍDO] (483 mensagens até 11/08) · Match [CONSTRUÍDO] (instância própria) · Loggi Flow V2 [PARCIAL] (instância `PRINCIPAL`) · Promo Champions V2.1 [PARCIAL] (`wpp2`, 0 credenciais) · Singu V2 [PARCIAL] (`wpp2`, falta chave) · Lalamove V2 [PARCIAL] (nada sai) · Promo Finance V2 NÃO VERIFICADO · Visão V2 [A CONSTRUIR] · Fator X V2 NÃO VERIFICADO | Pelo desenho, só o Zapp deveria falar com a Evolution (ver §5). Fora dos repositórios, 4 automações n8n de alerta também mandam direto pela Evolution: "QR Alert — wpp2", "QA Imagens → WhatsApp Alert v2", "zapp-health-guard → WhatsApp Alert" e "Infra Health Guard → WhatsApp Alert v2" (V4-09) |
| **Bling** | Promo Finance V2 [CONSTRUÍDO, SEM TESTE]: a tela de emissão de NF está desligada de propósito (`NovaNFeForm.tsx:219,477`); tabela vazia (banco em implantação) · **Painel Financeiro da VPS** (fora do V2) [CONSTRUÍDO] com n8n e 3 contas · Estoki, Sicoob e Fator X: — não existe | A NF real sai do Painel da VPS, não do Finance V2 (dossiê Finance §1) |
| **Asaas** | Promo Finance V2 [CONSTRUÍDO, SEM TESTE]: o código aponta para a API de produção do Asaas atrás da chave geral `INTEGRACOES_DESATIVADAS`; a conta nunca foi configurada (V2) · Zapp Web V2 [A CONSTRUIR] (requisito de 2024) | — |
| **Bancos** | Promo Finance V2: Open Finance BB/Itaú/Bradesco [PARCIAL] (sandbox, 0 consentimentos); Inter, Sicoob, Cresol, Transfeera, Celcoin [A CONSTRUIR] · Promo Supply V2: Banco Inter [PARCIAL] · DP V3: CNAB e PIX em lote [PARCIAL] (simulados) | Nenhum banco ligado de verdade nos sistemas V2 |
| **XBZ** | Promo Gifts V4 [CONSTRUÍDO] (catálogo, estoque, imagens) · Promo Supply V2 [PARCIAL] (pedidos e pagamento): exercitado — 217 pedidos espelhados de 05/10 a 04/12 (198 pagos); a sincronia parou em 04/12 15:57 UTC; a rotina segue registrando "sucesso", mas o vigia `xbz_sync_watchdog` abriu o alerta "Sincronização XBZ parada" em 04/12 18:15 UTC (se o alerta chega a alguém: NÃO VERIFICADO) | Limite diário (v1.2): 36 consultas por CNPJ, com bloqueio temporário do cadastro de quem passar (houve bloqueio em mar/2026); pedidos e status têm prioridade sobre o catálogo (COB-C3 C3-C07) |
| **Stricker / SPOT** | Promo Gifts V4 [PARCIAL] (sem atualização desde 22/06/2026) · Promo Supply V2 [PARCIAL] (0 pedidos) | Limite diário (v1.2): 96 consultas de estoque e 22 dos demais dados (pedidos e autenticação sem limite; erro 14 = teto atingido). O fluxo n8n de preços de hora em hora faz 24 chamadas por dia, acima do teto; se é a causa dos erros de 06/12: NÃO VERIFICADO (`webservice_spot.pdf` p. 18 e 38 · COB-C3 C3-C07) |
| **Asia Import** | Promo Gifts V4 [PARCIAL] (`asia-ingestion`) · Promo Supply V2 [A CONSTRUIR] | Sem limite de consultas documentado (recomendado 1 por segundo) (COB-C3 C3-C07) |
| **Só Marcas** | Promo Gifts V4 [CONSTRUÍDO] (site lido via Jina) · Promo Supply V2 [A CONSTRUIR] | — |
| **Rodonaves** | Loggi Flow V2 [PARCIAL] (várias rotas 403, cotação quebrada) | Só a Rodonaves tinha rastreio no Bitrix (dossiê Bitrix §7). Fora dos repositórios, o fluxo n8n "Cotação Automatica LOG" já cota Jamef, Braspress e Total Express (V6-C-04) · Histórico (v1.2): em abr/2026, cerca de 1,4 frete por dia útil, 80% para cooperativas de crédito, sempre pela filial 207 (SP) (COB-C3 C3-D10) |
| **Melhor Envio** | Loggi Flow V2 [CONSTRUÍDO] na rotina, [PARCIAL] na tela (caixa fixa 20×20×20) | Histórico (v1.2): até abr/2026 era canal real de envio (960 envios desde jul/2021, 849 entregues, 69 cancelados). Pela plano-D14 vira reserva; a mudança mantém o histórico e o saldo da carteira no Loggi (COB-C3 C3-D10) |
| **Lalamove API** | Lalamove V2 [CONSTRUÍDO, SEM TESTE] com corrida real — os 50 pedidos de 29/07 a 27/08/2026 são **demonstração** criada de uma vez (seed), nenhuma corrida real pelo V2 (COB-C5 C5-LG-01; `PARIDADE_DB.md:84-101`); a operação de hoje roda pelos fluxos n8n · Loggi Flow V2 [PARCIAL] (segunda integração, duplicada; o plano-D2 manda o Loggi decidir e o Lalamove executar) | As duas não se falam (dossiê Loggi §6.3; Lalamove §6.2) · A Lalamove desativa o endereço de aviso de status depois de 10 tentativas sem resposta em 24 h; os avisos podem chegar fora de ordem; há o aviso `ORDER_EDITED`. Com a maioria dos eventos recebidos hoje sem assinatura ou com assinatura inválida, esse corte é risco real (`v3_Webhook_v1.4.pdf` · COB-C3 C3-D08) |
| **Resend** (e-mail) | [CONSTRUÍDO]: Gifts, Promo Brindes V1, Brindes Sicoob V2, Loggi, Estoki, Hello, Fuxico, Match, Multiplixe · [CONSTRUÍDO, SEM TESTE]: Champions (só em código) · [PARCIAL], falta a chave ou o envio ainda não foi exercitado: Supply, Fast, Lalamove, Visão, DP V3, Sentinela, Task Gifts, Singu | Cada sistema manda o próprio e-mail · Antes de qualquer sistema mandar e-mail com o domínio promobrindes.com.br: incluir o serviço no SPF e assinar com DKIM, pedido ao fornecedor terceirizado que cuida do DNS. Em 2026: DKIM do Google ativo, DMARC só monitorando, SPF só com o Google. Hoje: NÃO VERIFICADO (`EMAIL - ANTI SPAM/email-authentication.md` · COB-C6 C6-D-17) |
| **Gmail** | Zapp Web V2 [CONSTRUÍDO, SEM TESTE] em código (OAuth do atendente) · Fuxico V2 [CONSTRUÍDO] extensão, [PARCIAL] leitura OAuth · Promo Lux V2 [PARCIAL] (0 caixas) | — |
| **IA** (OpenRouter, DeepSeek, Lovable AI, OpenAI…) | OpenRouter: Hello [CONSTRUÍDO], Champions [CONSTRUÍDO, SEM TESTE] em código, Supply/Design/Task Gifts [PARCIAL] · DeepSeek: Singu [CONSTRUÍDO], Fator X [CONSTRUÍDO], Gifts [CONSTRUÍDO], DP [PARCIAL] · Lovable AI Gateway: Estoki, Lalamove, Sicoob [CONSTRUÍDO]; Lux, Fast, Sentinela, Visão [PARCIAL]; Fator X [DEFEITO] (a chave nunca existiu) | O desenho põe os agentes no Fator X; hoje só o Sales Machine usa o Fator X. Contagem de 06/12 (critério na V4-08): 126 funções chamam a IA direto e 216 contando as que passam por um módulo comum do próprio sistema. Maiores: Champions 47, Singu 33, Hello 22, Finance 18, Gifts 17, Sicoob 17; Supply e Visão têm 7 cada. **Atalho:** em Champions, Gifts, Sicoob, Supply, Design, DP e Visão a IA já passa por um único módulo; trocar esse módulo para o Fator X migra 105 funções de uma vez |
| **n8n** | Gifts [CONSTRUÍDO] fora do repo (importa fornecedores, envia ao Bitrix) · Lalamove: 8 fluxos "Lalamove LOG" exercitados fora do repo, 7 sem autenticação · Painel Financeiro da VPS [CONSTRUÍDO] · Design: fluxos "Artes" na VPS (uso atual NÃO VERIFICADO) · Singu [PARCIAL] · Sentinela V1 [CONSTRUÍDO] em fev/2026; hoje NÃO VERIFICADO · Loggi [A CONSTRUIR] · Finance NÃO VERIFICADO · 4 fluxos de alerta por WhatsApp (ver Evolution) · **Segurança (V6-C-01/C-02):** o endereço do webhook do Bitrix está em texto aberto nos 8 fluxos lidos (4 códigos diferentes), há senhas de transportadoras e da XBZ dentro de fluxos, e os webhooks públicos do n8n não pedem autenticação. Ver Parte 9 | Grande parte da automação viva está **fora dos repositórios** |
| **SMS** | Três escolhas diferentes de provedor: Zapp Web V2, SMSDev [A CONSTRUIR] (o Supply também registrou como o escolhido); Lalamove V2, Comtele/Zenvia/Twilio [PARCIAL]; Singu V2, Twilio [PARCIAL] + edge externa da Comtele (uso NÃO VERIFICADO); Champions, Twilio em código; DP V3, "API de SMS" sem provedor | Recomendação: um provedor só, contratado no Zapp, e todos pedem o SMS ao Zapp; o registro do SMS vai ao Singu (DD-45). Decisão pendente — ver Parte 10.2 (COB-C6 C6-D-09, C6-A-12) |
| **Sintegra** | Singu / Finance [A CONSTRUIR] | Validar a inscrição estadual do cliente (NF correta, ICMS) (COB-C2 C2-25) |
| **IBGE** | Singu / Loggi: NÃO VERIFICADO | Código e nome oficial do município (endereço e cobertura de transportadora) (COB-C2 C2-25) |
| **ERA Import, União/Pontual Brindes** | Supply / Gifts [A CONSTRUIR] | Catálogo e pedido como os outros fornecedores. União/Pontual: sem API, planilha baixada do site de hora em hora; preço = código "CV lado A" × 2,65, arredondado para cima; fotos da XBZ quando o produto for o mesmo. Se ainda é fornecedor ativo: NÃO VERIFICADO (COB-C2 C2-25; COB-C3 C3-C15) |
| **Power BI** (ideia de 2025) | Painel da diretoria: depende da DD-08 | Painéis por área (COB-C2 C2-25) |
| **Elephant Drive** | Infraestrutura: NÃO VERIFICADO | Backup em nuvem do servidor de arquivos (COB-C2 C2-25) |
| **Bitrix24** | Ver §4 | — |

### 2.2 Lista completa por sistema

| Sistema | Serviço externo | Para quê | Status | Evidência |
|---|---|---|---|---|
| Brindes Sicoob V2 | Lovable AI Gateway (Gemini/GPT) | 17 funções de IA (mockup, busca semântica/visual, recomendações, Flow, BI, kits) | [CONSTRUÍDO] | Brindes_Sicoob_V2 §6 Externas |
| Brindes Sicoob V2 | ElevenLabs | Voz (agente de voz, TTS, transcrição) | [CONSTRUÍDO] | Brindes_Sicoob_V2 §3.9, §6 |
| Brindes Sicoob V2 | Resend | E-mails transacionais e avisos de aprovação | [CONSTRUÍDO, SEM TESTE] no código (`RESEND_API_KEY` em produção NÃO VERIFICADO) | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Slack | Avisos de aprovação (alternativa ao e-mail) | [CONSTRUÍDO] | Brindes_Sicoob_V2 §6 Saídas |
| Brindes Sicoob V2 | CNPJa | Consulta de CNPJ | [CONSTRUÍDO] | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | VirusTotal + scanner Sicoob | Antivírus de upload | [CONSTRUÍDO] / [PARCIAL] (scanner depende de terceiro) | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Dropbox | Navegar arquivos curados | [CONSTRUÍDO] | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Cloudflare (DNS/WAF, Stream), Sentry | Infraestrutura | Sentry "desligado no build" | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Bitrix24 + n8n / SalesPro | CRM antigo | Em desligamento (desligado 28/11/2026) | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Bling, Sefaz/NF-e, bancos/boleto/PIX, fornecedores, transportadoras, Evolution | — | Não há integração | Brindes_Sicoob_V2 §6 Externas |
| Brindes Web V1 | IndexNow | Indexação de URLs em buscadores (job diário via `pg_net`) | [CONSTRUÍDO] desde 02/12/2026 | Brindes_Web_V1 §6 |
| Brindes Web V1 | Lovable (hospedagem `*.lovable.app`) | Produção | [CONSTRUÍDO] | Brindes_Web_V1 §1 |
| Brindes Web V1 | Gateway de pagamento (Stripe etc.) | Cobrança de planos | Não existe | Brindes_Web_V1 §6 |
| Cérebro | Qdrant Cloud | Base vetorial (~18.700 trechos) | [PARCIAL]/legado | Cerebro §1, §3 |
| Cérebro | GitHub + Cloudflare Worker/Vectorize | Vault + MCP com 16 ferramentas | [CONSTRUÍDO] | Cerebro §1, §3 |
| Departamento Pessoal V3 | Evolution API | WhatsApp para colaboradores, distribuição de holerites | [CONSTRUÍDO] 32 logs de mensagem em 01/12 | DP V3 §3.2, §6.3; `whatsapp-send/index.ts:9-12,106` (dossiê Zapp §6.4) |
| Departamento Pessoal V3 | Resend | E-mail de admissão, alertas do DP, relatórios | [PARCIAL] | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | BrasilAPI / ViaCEP | CEP e CNPJ | [CONSTRUÍDO] | DP V3 §6.1 |
| Departamento Pessoal V3 | gov.br | Login por SSO | [PARCIAL] uso NÃO VERIFICADO | DP V3 §6.1 |
| Departamento Pessoal V3 | Cloudflare Turnstile | Antirrobô no login | [PARCIAL] | DP V3 §3.2 (`auth-login`) |
| Departamento Pessoal V3 | eSocial, FGTS Digital, DCTFWeb | Obrigações trabalhistas | [PARCIAL] simulados (`ESOCIAL_SIMULATE`), 0 eventos | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Bancos (CNAB, PIX em lote) | Pagamento da folha | [PARCIAL] simulados, sem chamador | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Relógio Henry / AtecSoft (Firebird) | Batidas de ponto | [PARCIAL] 0 lotes; escrita de volta [A CONSTRUIR] | DP V3 §6.1, §6.3 |
| Departamento Pessoal V3 | Bitrix24 | Puxar departamentos, usuários, cargos | [PARCIAL] nunca rodou | DP V3 §3.5-E |
| Departamento Pessoal V3 | DeepSeek (Flash) | Assistente de IA de RH | [PARCIAL] sem chave responde "não configurado" | DP V3 §3.1; `supabase/functions/_shared/aiProvider.ts:4-17` |
| Departamento Pessoal V3 | OpenAI / AI Gateway | Alertas preditivos de turnover e absenteísmo; imagens de treinamento | [PARCIAL] | DP V3 §3.2 |
| Departamento Pessoal V3 | Slack | Alerta de folha (`folha-metrics`) | [PARCIAL] | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Metabase, Sentry, Prometheus | BI embutido, erros, métricas | [PARCIAL] | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Contabilidade (Domínio/Rubi/AFD) | Exportação da folha e do ponto | [A CONSTRUIR] | DP V3 §6.3 |
| Estoki V2 | NF-e (XML de entrada) | Leitura local do XML → lotes | [PARCIAL] — sem consulta à SEFAZ; XML não guardado | Estoki §6.2 (`ImportarNFDialog.tsx:64-149`) |
| Estoki V2 | Correios | Rastreio (tela) e cotação (sem chamador) | [PARCIAL] | Estoki §6.2 (`IntegracaoTransportadoras.tsx:104`) |
| Estoki V2 | Jadlog; cotação genérica (inclui "loggi 0,85" fixo) | Cotação de frete | [PARCIAL] — não é cotação real | Estoki §6.2 (`carrier-quote/index.ts:25-37`) |
| Estoki V2 | ViaCEP | `integration-correios` | [PARCIAL] — não publicada | Estoki §3.9 |
| Estoki V2 | Resend (e-mail) | Alerta de divergência ao fornecedor, relatórios agendados | [CONSTRUÍDO, SEM TESTE] — chave NÃO VERIFICADO | Estoki §6.2 (`useDivergencias.ts:165-177`) |
| Estoki V2 | Gateway de IA do Lovable | Previsão de demanda, OCR do scanner, assistente | [CONSTRUÍDO] | Estoki §6.2 |
| Estoki V2 | OpenAI | Edges pequenas de IA | [PARCIAL] — não chamadas | Estoki §6.2 |
| Estoki V2 | Mercado Livre, Amazon, iFood, Rappi, SAP, TOTVS | Herança do WMS genérico | [PARCIAL] — fora do negócio | Estoki §6.2 |
| Estoki V2 | Stripe, PIX/boleto (`api.qrserver.com`) | Pagamentos | [PARCIAL] — 0 linhas, fora do papel | Estoki §6.2 |
| Estoki V2 | Slack, WhatsApp, SMS, push | Notificações | [PARCIAL] — stubs, publicação NÃO VERIFICADO | Estoki §6.2 |
| Estoki V2 | AGV (robôs) | `agv-dispatch` | [PARCIAL] — não publicada | Estoki §6.2 |
| Estoki V2 | Bling | — | — não existe (nem no plano) | Estoki §6.1 |
| Fast Gravações V2 | Bitrix24 | Ver Parte 7 §4 e Parte 8.4 | ver Parte 7 §4 | Fast §6 #3 |
| Fast Gravações V2 | Resend (e-mail) | Alertas de rotina, relatórios, manutenção | [PARCIAL] — `RESEND_API_KEY` ausente | Fast §6 #13 |
| Fast Gravações V2 | Gateway de IA do Lovable (gemini-2.5-flash) | Assistente técnico | [PARCIAL] — `LOVABLE_API_KEY` ausente | Fast §6 #14 |
| Fast Gravações V2 | Twilio (WhatsApp/SMS) | Avisos de manutenção | [CONSTRUÍDO, SEM TESTE] — só a variável de ambiente; o canal é simulado (F-011 "parcial") | Fast §6 #15 |
| Fast Gravações V2 | Web Push (VAPID) | Notificações no navegador | [CONSTRUÍDO, SEM TESTE] em código (F-008 "resolvida"; segredos `VAPID_*` presentes); uso NÃO VERIFICADO | Fast §3.2, §6 |
| Fast Gravações V2 | SPOT / Stricker / XBZ | — | — não existe (nem no plano) | Fast §6 #12 |
| Fator X V2 | DeepSeek | LLM padrão das edges (`llm-gateway`) | [CONSTRUÍDO] por variável | Fator_X_V2 §1, §6.3 |
| Fator X V2 | HuggingFace | Embeddings, modelos abertos, pergunta em português → consulta no DataHub | [CONSTRUÍDO] por variável | Fator_X_V2 §6.3; `datahub-query/index.ts:579-591` (sentimento), `:1006-1042` (pergunta em português → `llm-gateway` com modelo HuggingFace); embeddings em `supabase/functions/rag-embed-v2/index.ts:61` |
| Fator X V2 | OpenAI / Anthropic / Google / OpenRouter (chave por workspace) | Modelos escolhidos por workspace | [PARCIAL]: coluna `key_value` recriada em texto claro | Fator_X_V2 §6.3 |
| Fator X V2 | Lovable AI Gateway | Lido por `crm-enrich`, `kb-translate-article`, `agent-conversational-builder` | [DEFEITO]: a chave `LOVABLE_API_KEY` nunca existiu no projeto | Fator_X_V2 §6.3 |
| Fator X V2 | Sentry | Erros | [CONSTRUÍDO] por variável | Fator_X_V2 §6.3 |
| Fator X V2 | Bitrix24 | Espelho CRM (webhook, REST, OAuth) e criação de negócio/contato/tarefa | [DEFEITO] (OAuth com 4 falhas, sem refresh; "morto na prática") | Fator_X_V2 §6.1, §8.1 item 4 |
| Fator X V2 | WhatsApp Meta Cloud API / Twilio | Inbound (`whatsapp-webhook`) e envio (`whatsapp-outbound`) | [PARCIAL] | Fator_X_V2 §3.5, §6.1-6.2 |
| Fator X V2 | Z-API / Evolution API | Provedores extras do serviço de saída de WhatsApp | NÃO VERIFICADO pelo dossiê do Fator X (o dossiê do Fator X afirma "nenhuma" Evolution); citado só pelo dossiê do Zapp | Zapp_Web_V2 §(tabela de envios, "Fator X V2"; `Fator_X_V2/src/services/whatsappOutboundService.ts:2-22`); Fator_X_V2 §6.3 |
| Fator X V2 | OpenClaw (gateway self-hosted na VPS) | WhatsApp inbound + autorresposta por agente | [PARCIAL]: trigger posta no projeto errado e engole o erro | Fator_X_V2 §6.1 |
| Fator X V2 | Slack | Eventos, alertas, notificação de agente, DLQ | [PARCIAL] (sem cron) | Fator_X_V2 §6.1-6.2, §8.1 item 5 |
| Fator X V2 | MCPs externos (Bitrix24, n8n, Chrome em `*.workers.dev`) | Ferramentas de agente | [A CONSTRUIR] ("não trate como infraestrutura do produto") | Fator_X_V2 §6.3 |
| Fator X V2 | Evolution, Bling, Sefaz, bancos, XBZ/Stricker/SPOT/Asia/Só Marcas, transportadoras, Gmail/Resend | — | Nenhuma no repo | Fator_X_V2 §6.3 |
| Fuxico V2 | Gmail (extensão Chrome + OAuth `gmail.readonly`) | Rastrear e-mails enviados pelo vendedor | [CONSTRUÍDO] extensão; [PARCIAL] leitura OAuth | Fuxico §6; `gmail-auth/index.ts:25` |
| Fuxico V2 | Bitrix24 | Contato, negócio e atividade "e-mail aberto" | [CONSTRUÍDO] pela aba | Fuxico §6 |
| Fuxico V2 | Slack / Microsoft Teams | Alerta de abertura e clique | [CONSTRUÍDO, SEM TESTE] Slack; Teams NÃO VERIFICADO | Fuxico §6 |
| Fuxico V2 | Zapier / webhooks genéricos | Eventos de rastreio | [CONSTRUÍDO] | Fuxico §6 |
| Fuxico V2 | Resend | Relatórios agendados (o único envio real de e-mail do sistema) | [CONSTRUÍDO] | Fuxico §3.3, §6 |
| Fuxico V2 | Lovable AI | Sugestão de assunto e follow-up | [PARCIAL] após a saída do Lovable NÃO VERIFICADO | Fuxico §3.3, §8 item 7 |
| Fuxico V2 | HubSpot, Salesforce, Pipedrive, RD Station | Anunciados no README | [A CONSTRUIR] 0 no código | Fuxico §6 |
| Hello V3 | Operadora SIP (Nvoip, Directcall, TotalVoice, genérico, Wavoip) | Tronco de telefonia | [CONSTRUÍDO, SEM TESTE] código; operadora ligada hoje NÃO VERIFICADA | Hello §6; `VoipTrunkFormDrawer.tsx:80-82` |
| Hello V3 | Bitrix24 | Registrar ligação no CRM, importar contatos, usuários e departamentos | [CONSTRUÍDO] | Hello §6; `bitrix-api/index.ts:14,131-162` |
| Hello V3 | OpenRouter | IA de 25 edges (resumo, sentimento, coaching, OCR, tradução, chatbot) | [CONSTRUÍDO, SEM TESTE]; uso e custo NÃO VERIFICADO | Hello §6 |
| Hello V3 | ElevenLabs | Transcrição real; agente de voz é stub | [CONSTRUÍDO]/[PARCIAL] | Hello §6; `elevenlabs-stub.ts:12-13` |
| Hello V3 | Wavoip | Ligação por WhatsApp | [PARCIAL] fachada | Hello §3.2; `wavoip-call/index.ts` |
| Hello V3 | Microsoft Teams (Graph) | Importar gravações de reunião | [PARCIAL] | Hello §6 |
| Hello V3 | Resend | Alertas de segurança por e-mail | [CONSTRUÍDO] | Hello §6 |
| Hello V3 | TURN, ip-api/ipapi.co, HIBP, LDAP | NAT, geobloqueio, senha vazada, diretório | [PARCIAL]/[CONSTRUÍDO] | Hello §6 |
| Hello V3 | Sonax | Telefonia pesquisada para o Bitrix | — não existe no código (só planilha) | Hello §6, §8 item 13 |
| Ideias de Novos Sistemas | Graphify | Memória de contexto dos repos | [CONSTRUÍDO] em uso | Ideias_de_Novos_Sistemas §3 |
| Ideias de Novos Sistemas | OmniRoute | Roteador de LLMs | — descartado (removido em 08/10/2026) | Ideias_de_Novos_Sistemas §3 |
| Lalamove V2 | API Lalamove v3 | cotação, pedido, cancelar, trocar motorista, taxa de urgência, webhooks | [CONSTRUÍDO, SEM TESTE] com corrida real — os 50 pedidos de 29/07 a 27/08/2026 são demonstração criada de uma vez (seed); a operação de hoje roda pelos fluxos n8n "Lalamove LOG" | Lalamove §6.1; COB-C5 C5-LG-01 |
| Lalamove V2 | UAPI (portal Lalamove) | carteira, extrato, histórico, cupons, frota | [PARCIAL] (0 sessões) | Lalamove §3.5 |
| Lalamove V2 | Mapbox / Google Maps | mapas e geocodificação | [CONSTRUÍDO] (62 chamadas Google em 21-22/11) | Lalamove §6.1 |
| Lalamove V2 | Lovable AI | chat de rotas (`route-analyzer`) | [CONSTRUÍDO], custo por token | Lalamove §6.1 |
| Lalamove V2 | Resend; SMS (Comtele/Zenvia/Twilio); Slack | avisos e alertas | [PARCIAL]: sem segredos em produção | Lalamove §6.1 |
| Lalamove V2 | Evolution API | WhatsApp a motorista/fornecedor (reserva do canal Zapp) | [PARCIAL]: nada sai (shadow_mode) | Lalamove §6.2; Zapp §6.4 |
| Lalamove V2 | n8n | 8 fluxos de produção (cotação, pedido, status, cancelar, agrupar) ligados ao Bitrix SPA 1690 | em uso real **fora do repo** (conteúdo atual NÃO VERIFICADO); 7 sem autenticação | Lalamove §6.2 |
| Loggi Flow V2 | Rodonaves (RTE) | rastreio, comprovante, cotação, prazo, coleta (criar/reagendar/cancelar), webhook de status | [PARCIAL]: várias rotas 403; cotação quebrada; webhook sem RTE configurada | Loggi §6.1 (`rodonaves-api/index.ts:856-865,1635`; `capabilities.ts:65-200`) |
| Loggi Flow V2 | Melhor Envio | cotação, compra de frete, etiqueta, rastreio, saldo | [CONSTRUÍDO] na rotina; [PARCIAL] na tela (caixa fixa 20×20×20) | Loggi §6.1 (`melhor-envio-api/index.ts:115-354`) |
| Loggi Flow V2 | API Lalamove | cotação, pedido, rastreio, webhook | [PARCIAL]: coordenada 0,0; criar pedido sem tela | Loggi §6.1 |
| Loggi Flow V2 | Total Express, Correios, Braspress, Jadlog, Jamef, Frenet, SSW | adaptadores de transportadora | [A CONSTRUIR] no Loggi (Worker `braspress-mcp` fora do repo, com token de produção e sem senha). Fora dos repositórios, o fluxo n8n "Cotação Automatica LOG" já cota Jamef, Braspress e Total Express; falta o Loggi herdar | Loggi §6.1; V6-C-04 |
| Loggi Flow V2 | Sudoeste Transportes (SSW) | Cotação (funciona); rastreio e coleta dependem de EDI ainda não liberado; cobertura diverge entre os documentos (confirmar com a transportadora) | [PARCIAL] fora do Loggi (29 ferramentas, 10 sem EDI) | `MCP - SUDOESTE TRANSPORTES/PROJETO.md:13-38` (COB-C5 C5-LG-09) |
| Loggi Flow V2 | Frenet (agregador, plano-D14) | Cotação por várias transportadoras | [PARCIAL] fora do Loggi: só 4 de 761 ativas; cada tabela nova custa R$ 197 (custo a aprovar pelo dono). O cadastro das transportadoras é do Singu (DD-03); o Loggi guarda só credencial e configuração | `FRENET/docs/FRENET_MCP_V2_COMPLETO.md:66,188` (COB-C5 C5-LG-09) |
| Loggi Flow V2 | Evolution API | cotação por WhatsApp a transportadora; aviso de status ao cliente | [PARCIAL] (flag; 401 provável no gatilho) | Loggi §6.4 |
| Loggi Flow V2 | Resend | relatórios, alertas de segurança | [CONSTRUÍDO] | Loggi §6.4 |
| Loggi Flow V2 | OpenAI | ler resposta de cotação em texto | [PARCIAL] ("R$ 1.500" vira R$ 1,50) | Loggi §3.2, §6.4 |
| Loggi Flow V2 | Google Gemini | assistente de IA e previsão de atraso | [PARCIAL] (previsão nunca roda: 401) | Loggi §6.4 |
| Loggi Flow V2 | OpenWeather; Nominatim/Photon/ViaCEP/BrasilAPI; Upstash Redis | clima/risco; endereço→coordenada; cache de cotação | [PARCIAL]; [CONSTRUÍDO]; [CONSTRUÍDO, SEM TESTE] no código | Loggi §6.4 |
| Loggi Flow V2 | n8n | 27 fluxos de logística herdados do Bitrix | [A CONSTRUIR]; cartão na tela sem função | Loggi §6.4 |
| Loggi Flow V2 | HIBP | checar senha vazada | [CONSTRUÍDO, SEM TESTE] no código | Loggi §3.2 |
| Match | Evolution API v2 (instância própria) | WhatsApp a candidatos | [CONSTRUÍDO] (mar/2026 "funcional"); `EVOLUTION_API_KEY` como placeholder após saída do Lovable | Match §3.6, §6, §8.4 |
| Match | Resend | E-mail a candidatos + webhook de entrega | [CONSTRUÍDO] | Match §3.6, §6 |
| Match | Lovable AI Gateway (Gemini) | Triagem, currículo, aderência, cultura, scorecard (6 edges) | [CONSTRUÍDO, SEM TESTE] no código; após saída do Lovable NÃO VERIFICADO | Match §3.6, §6 |
| Match | LinkedIn, Catho, Indeed, InfoJobs, Vagas.com | Divulgação/importação de vagas | [PARCIAL]/[A CONSTRUIR] (só front) | Match §6 |
| Match | Google Calendar / Outlook / Slack / Teams | Agenda e avisos | [PARCIAL] (sem edge) | Match §6 |
| Match | GitHub API | Proxy (`github-api`) | NÃO VERIFICADO (o dossiê só traz o cabeçalho) | Match §3.6 |
| Multiplixe V2 | Lovable AI Gateway | Resumo de playbook, geração de quiz | [CONSTRUÍDO, SEM TESTE] código | Multiplixe §6 |
| Multiplixe V2 | Resend | Alertas de segurança e resumo semanal aos admins | [CONSTRUÍDO, SEM TESTE] código | Multiplixe §6 |
| Multiplixe V2 | Slack / webhooks genéricos | Eventos de aprendizagem | [CONSTRUÍDO, SEM TESTE] código (destinos NÃO VERIFICADOS) | Multiplixe §6 |
| My Place V2 | Webhooks / BI | `integracoes-dispatcher`, `bi-export` | [PARCIAL] | People Hub §3.5, §6 |
| Painel Financeiro da VPS (fora do V2; ficha curta na Parte 6, §9) | n8n + Bling (3 contas) | emissão real de NF (workflow `kfNhnBZZ50ITnlqk`) | [CONSTRUÍDO], fora do repo | Finance §1, §6 (FI-35) |
| People Hub V2 | Provedor de e-mail e de IA (não informado no dossiê) | `send-email`, `analyze-sentiment` | [PARCIAL] — provedor NÃO VERIFICADO | People Hub §3.2, §6 |
| Promo Brindes Premium V1 | Webhook de receptor comercial (não escolhido) | Entrega de briefing | [A CONSTRUIR]/desligado | Promo_Brindes_Premium_V1 §6 |
| Promo Brindes V1 | Resend | E-mail ao cliente e alerta ao comercial; webhook de entrega (Svix) | [CONSTRUÍDO] (`RESEND_API_KEY` presente em produção) | Promo_Brindes_V1 §3.2, §6 |
| Promo Brindes V1 | WhatsApp Cloud API (Meta) | Cópia do orçamento ao cliente (template `confirmacao_orcamento_promo_brindes`) | [PARCIAL]: `WHATSAPP_*` ausentes em produção | Promo_Brindes_V1 §6 |
| Promo Brindes V1 | Vercel Analytics / Speed Insights | Funil do site | [CONSTRUÍDO] | Promo_Brindes_V1 §6 |
| Promo Champions V2.1 | Evolution API (instância `wpp2` na VPS) | WhatsApp de proposta e mensagens; respostas por `whatsapp-inbound-webhook` | [PARCIAL] — 0 credenciais, 0 mensagens | Champions §6.5, `send-multichannel-message/index.ts:143-171,309-377` |
| Promo Champions V2.1 | Twilio | Discador, click-to-call, WhatsApp/SMS por credencial do vendedor | [PARCIAL] — 0 gravações | Champions §3.2, §6.8 |
| Promo Champions V2.1 | Meta Cloud API, Z-API | Provedores alternativos de WhatsApp | [PARCIAL] — sem credencial | Champions §3.2, §6.5 |
| Promo Champions V2.1 | Resend | E-mail de proposta, alertas, churn, relatórios, e-mail em massa | [CONSTRUÍDO, SEM TESTE] código | Champions §6.6, `send-transactional-email/index.ts:234-273` |
| Promo Champions V2.1 | ElevenLabs | Voz (TTS/STT) | [PARCIAL] | Champions §3.2, §6.8 |
| Promo Champions V2.1 | Lovable AI Gateway / OpenRouter | IA (previsão, perguntas em linguagem natural, coaching) | [CONSTRUÍDO, SEM TESTE] código; **[DEFEITO] frente à plano-D22 (C7, v1.5; C7-A-05):** chama o OpenRouter direto (`_shared/ai-gateway.ts:1-11`), como o Supply (`_shared/ai_gateway.ts:12`) e várias funções do Gifts; pela D22 a IA passa só pelo `llm-gateway` do Fator X e, com ele fora, o pedido vai para a fila e o sistema segue sem IA (FA-23) | Champions §6.8 |
| Promo Champions V2.1 | Zendesk / Intercom / Freshdesk | Importar chamados de suporte | [PARCIAL] (146 de teste) | Champions §6.8, `helpdesk-sync/index.ts:184-195` |
| Promo Champions V2.1 | Slack | Aviso de orçamento convertido em venda | [PARCIAL] — só se `SLACK_WEBHOOK_URL` existir | Champions §6.8, `notify-quote-conversion/index.ts:265-266` |
| Promo Champions V2.1 | Bitrix24 | Sync de empresas e negócios | [CONSTRUÍDO] (ainda ligado) | Champions §6.7 |
| Promo Champions V2.1 | n8n | Só aparece como tipo de conexão no painel | [PARCIAL] | Champions §6.8, `AdminConexoesPage.tsx:104` |
| Promo Champions V2.1 | Provedor de assinatura digital | Tela `/assinatura-digital` | NÃO VERIFICADO (provedor não identificado) | Champions §3.1 |
| Promo Design V2 | OpenRouter (IA) | Remover fundo, sugerir posição, OCR, inferir guia de marca, imagens e vídeos | [PARCIAL] — `OPENROUTER_API_KEY` ausente em produção | Design §6.3 (`_shared/ai.ts:17-19`) |
| Promo Design V2 | Sentry | Erros do front | [PARCIAL] — só com `VITE_SENTRY_DSN` (NÃO VERIFICADO na Vercel) | Design §6.3 (`main.tsx:9-14`) |
| Promo Design V2 | Gotenberg (VPS) | PDF da O.S. (hoje jsPDF no navegador) | [A CONSTRUIR] | Design §6.3 |
| Promo Design V2 | Bitrix24 (via n8n da VPS) | Ver Parte 7 §4 e Parte 8.4 | ver Parte 7 §4 | Design §6.2, §9 |
| Promo Design V2 | Evolution, Gmail/Resend, Bling, bancos, transportadoras, fornecedores | — | nenhuma no código | Design §6.3 |
| Promo Finance V2 | Asaas | boleto, PIX, antecipação, webhook | [CONSTRUÍDO, SEM TESTE]: aponta para a API de produção atrás da chave `INTEGRACOES_DESATIVADAS`; conta nunca configurada | Finance §6 (`asaas-proxy/index.ts:44`) |
| Promo Finance V2 | Bling v3 | NF-e, pedidos, contas | [PARCIAL]: 0 linhas | Finance §6 (`bling-proxy/index.ts:23`) |
| Promo Finance V2 | SEFAZ | NF-e recebidas (DF-e) e manifestação; a emissão própria está desligada de propósito (`NovaNFeForm.tsx:219,477`) | [PARCIAL] (sem certificado) | Finance §6 |
| Promo Finance V2 | CNPJá | dados do CNPJ na análise de crédito | [CONSTRUÍDO] | Finance §6 |
| Promo Finance V2 | Open Finance (BB/Itaú/Bradesco) | extrato | [PARCIAL] (sandbox, 0 consentimentos) | Finance §6 |
| Promo Finance V2 | Banco Inter, Sicoob, Cresol, Transfeera, Celcoin | boleto/PIX/extrato por API | [A CONSTRUIR] | Finance §6 |
| Promo Finance V2 | Escavador / Serasa | consulta de crédito automática | [A CONSTRUIR] (plano-D33/FI-04) | Finance §6 |
| Promo Finance V2 | Evolution API | WhatsApp de cobrança e IA proativa | NÃO VERIFICADO em produção | Finance §6 |
| Promo Finance V2 | n8n | `n8n-dispatch` / `n8n-callback` | NÃO VERIFICADO se há workflow ligado | Finance §6 |
| Promo Finance V2 | VINDI | — | não existe no código | Finance §6 |
| Promo Gifts V4 | XBZ | Catálogo, estoque, imagens (API + site) | [CONSTRUÍDO] | Gifts §3.2 |
| Promo Gifts V4 | Spot / Stricker | Catálogo e estoque (webservice XML) | [PARCIAL] — sem atualização desde 22/06/2026 | Gifts §3.2 (R4c) |
| Promo Gifts V4 | Só Marcas | Catálogo e estoque (site com login, via Jina) | [CONSTRUÍDO] | Gifts §3.2 |
| Promo Gifts V4 | Asia Import | Catálogo (edge `asia-ingestion`) | [PARCIAL] | Gifts §3.2 |
| Promo Gifts V4 | n8n (`n8n.atomicabr.com.br`) | Importação dos fornecedores e envio ao Bitrix | [CONSTRUÍDO, SEM TESTE] (fora do repo; "XBZ - GESTÃO DE PRODUTOS" falhando em 11/2026, NÃO VERIFICADO hoje) | Gifts §3.2, §6.5 |
| Promo Gifts V4 | Bitrix24 (via n8n) | Negócio do orçamento | [CONSTRUÍDO] (legado) | Gifts §6.3 |
| Promo Gifts V4 | SalesPro (`SALESPRO_WEBHOOK_URL`) | Envio de orçamento | [PARCIAL] — dormente | Gifts §6.3 |
| Promo Gifts V4 | CNPJá | Consulta de CNPJ | [CONSTRUÍDO] | Gifts §6.7 |
| Promo Gifts V4 | Resend | E-mails do sistema (login, relatórios) | [CONSTRUÍDO] | Gifts §6.7 |
| Promo Gifts V4 | Cloudflare (Turnstile, Images) | Proteção de login e imagens | [CONSTRUÍDO] | Gifts §6.7 |
| Promo Gifts V4 | VirusTotal | Verificar arquivos enviados | [CONSTRUÍDO] | Gifts §6.7 |
| Promo Gifts V4 | ElevenLabs | Agente de voz | [CONSTRUÍDO] | Gifts §6.7 |
| Promo Gifts V4 | DeepSeek (Flash) e outros provedores de IA | Assistente de mockup e demais IAs | [CONSTRUÍDO, SEM TESTE]; provedor por edge NÃO VERIFICADO | Gifts §6.7 |
| Promo Gifts V4 | Jina | Leitura do site da Só Marcas | [CONSTRUÍDO] | Gifts §6.7 |
| Promo Gifts V4 | Sentry | Alertas de falha | [PARCIAL] | Gifts §6.7 |
| Promo Gifts V4 | Dropbox | Listar arquivos | [PARCIAL] | Gifts §6.7 |
| Promo Gifts V4 | MCP (agentes de IA) | Expor orçamentos e pedidos | [CONSTRUÍDO] técnico | Gifts §6.7 |
| Promo Hub (monorepo A) | Bitrix24, Evolution API, ElevenLabs | OAuth/sync, WhatsApp, voz | [PARCIAL] abandonado | Promo_Hub §6 |
| Promo Lux V2 | Raspador Google Maps próprio (Omkar, `gmaps.atomicabr.com.br`) | Captar empresas | [PARCIAL] — 24.919 execuções, `scrape_results` = 0 | Lux §6.1 |
| Promo Lux V2 | Google Places API (New) | Alternativa oficial | [PARCIAL] — desligada por flag | Lux §6.1 |
| Promo Lux V2 | CNPJá | Dados da Receita | [PARCIAL] — nunca enriqueceu | Lux §6.1 |
| Promo Lux V2 | Lusha (API + cookie) | Decisores | [PARCIAL] — 12 contatos | Lux §6.1 |
| Promo Lux V2 | LeadContact (cookie) | E-mail e telefone do decisor | [PARCIAL] | Lux §6.1 |
| Promo Lux V2 | Apollo.io | Decisores (complemento) | [PARCIAL] | Lux §6.1 |
| Promo Lux V2 | HikerAPI / Apify / BrightData | Instagram | [PARCIAL] — fila vazia; Apify sem chave no código do Lux, mas usado em mar/2026 **fora do Lux** (179 execuções; conta bloqueada por limite de gasto em 06/03/2026) | Lux §6.1; `diagnostico_apify_06032026.md` (COB-C4 L02) |
| Promo Lux V2 | Lovable AI Gateway (Gemini 2.5 Flash) | Agente IA, extração, notas | [PARCIAL] | Lux §6.1 |
| Promo Lux V2 | Gmail / Outlook (OAuth) | Enviar campanhas e ler respostas | [PARCIAL] — 0 caixas | Lux §6.1 |
| Promo Lux V2 | HubSpot | Enviar empresas | [PARCIAL] | Lux §6.2 |
| Promo Lux V2 | Bitrix24 | Contatos do Oráculo | [PARCIAL] | Lux §6.2 |
| Promo Lux V2 | Mapbox / Leaflet | Mapa | [CONSTRUÍDO] | Lux §6.1 |
| Promo Lux V2 | Cofre self-hosted (`supabase.atomicabr.com.br`) | Guardar cookies | [CONSTRUÍDO, SEM TESTE] código (`vault-cookie-health`) | Lux §3.3 |
| Promo Lux V2 | PhantomBuster | Raspagem LinkedIn | [A CONSTRUIR] no Lux (só estudo); fora do código, conta gratuita com 1 agente de busca no LinkedIn. PhantomBuster e LeadContact leem o LinkedIn pela API interna do site com cookie de conta logada: risco de bloqueio (SI-11) | Lux §6.1; `PHANTOMBUSTER_UNIFICADO.md` §3.1, §4, §8.3 (COB-C4 L06) |
| Promo Supply V2 | XBZ (`api.minhaxbz.com.br:5001`) | Sincronizar pedidos e detectar pagamento (cron 30 min) | [PARCIAL] — exercitado (217 pedidos de 05/10 a 04/12, 198 pagos); parou em 04/12 15:57 UTC com 21 falhas; a rotina segue registrando "sucesso", mas o vigia abriu alerta em `system_alerts` (04/12 18:15 UTC); `xbz-api-fetch` publicada à mão | Supply §3.2, §6 |
| Promo Supply V2 | SPOT / Stricker (`ws.spotgifts.com.br` + portal) | Pedidos via API e login-robô no portal | [PARCIAL] — `spot_pedidos` 0; risco de bloqueio do robô. A SPOT aceita pedido, envio de arte e cancelamento pelo webservice (`OrderV1`, `ServiceOrderV1`, `CancelOrderV1`); o portal bloqueia a conta com acesso simultâneo de lugares diferentes, por isso o acesso automático deve usar a sessão de quem já está logado (extensão de navegador) | Supply §3.2, §6; `webservice_spot.pdf` cap. 6–11 (COB-C3 C3-C08) |
| Promo Supply V2 | Asia Import, Só Marcas | Compras | [A CONSTRUIR] — só documentação no servidor. As duas APIs são só catálogo e não criam pedido: o Comprador faz o pedido no portal (ou com o vendedor do fornecedor) e registra o número no Supply | Supply §6; `PLANO_INTEGRACAO_ASIA_IMPORT.md`; `INTEGRACAO_API_SO_MARCAS_ESPECIFICACAO_TECNICA.md` (COB-C3 C3-C08) |
| Promo Supply V2 | OpenRouter (Gemini) | IA: leitura de NF, negociação, risco de fornecedor, compra guiada | [PARCIAL] — IA real | Supply §3.2, §6 |
| Promo Supply V2 | Resend (e-mail) | Cobrança de cotação ao fornecedor | [PARCIAL] — sem `RESEND_API_KEY`, e-mail não sai | Supply §3.2, §6 |
| Promo Supply V2 | Slack | Avisos | [PARCIAL] | Supply §6 |
| Promo Supply V2 | Banco Inter | Alvo `inter` no outbox | [PARCIAL] — sem produtor | Supply §6 |
| Promo Supply V2 | SEFAZ | Validação de NF de fornecedor com retry | [PARCIAL] | Supply §6 |
| Promo Supply V2 | ERP genérico, PunchOut (cXML), SCIM 2.0 | Sincronização, catálogo do fornecedor, provisionamento | [PARCIAL] — nenhum ERP configurado; PunchOut sem handshake real | Supply §3.2, §6 |
| Promo Supply V2 | Web Push | Notificações no navegador | NÃO VERIFICADO (não informado no dossiê) | Supply §3.3 |
| Sales Machine V1 | Unipile / PhantomBuster | LinkedIn / Instagram | [PARCIAL] — stub sem chaves | Sales Machine §6 |
| Sales Machine V1 | Lovable OAuth | Login social | [CONSTRUÍDO] | Sales Machine §6 |
| Sales Machine V1 | Webhook externo de alertas | Alertas operacionais assinados | [CONSTRUÍDO, SEM TESTE] código | Sales Machine §6, `alert-sweep.ts:167-174` |
| Sentinela V2 | Slack | Alertas de violação, resumo semanal, MTTR | [CONSTRUÍDO] 504 eventos até 11/08/2026 | Sentinela §6 |
| Sentinela V2 | Meta Cloud API ou Evolution API | WhatsApp de alerta aos gestores | [CONSTRUÍDO] 483 mensagens até 11/08/2026 | Sentinela §3.3, §6 |
| Sentinela V2 | Resend | Reset de senha, novo dispositivo | [PARCIAL] | Sentinela §6 |
| Sentinela V2 | Firebase FCM | Push no celular | [PARCIAL] | Sentinela §6 |
| Sentinela V2 | Lovable AI Gateway | OCR de capturas de tela (DLP) | [PARCIAL] | Sentinela §3.3, §6 |
| Sentinela V2 | Mapbox, TURN (WebRTC) | Mapa, visão ao vivo | [PARCIAL] | Sentinela §6 |
| Sentinela V2 | SIEM (Splunk/Sentinel/CEF) | Eventos de segurança | [PARCIAL] sem gatilho | Sentinela §3.3, §6 |
| Sentinela V2 | n8n + Gemini + Google Drive + Bitrix24 (V1) | PDF diário por colaborador para a diretoria | [CONSTRUÍDO] em fev/2026; hoje NÃO VERIFICADO | Sentinela §2, §6 |
| Singu V2 | DeepSeek | IA de cerca de 33 edges (antes era a Lovable AI) | [CONSTRUÍDO, SEM TESTE]; segredo em produção NÃO VERIFICADO | Singu §3.5, §6.4 |
| Singu V2 | ElevenLabs | Voz (TTS e transcrição) | [CONSTRUÍDO, SEM TESTE]; segredo NÃO VERIFICADO | Singu §6.4 |
| Singu V2 | Firecrawl / EnrichLayer (LinkedIn) | Raspagem de site e perfil do LinkedIn | [PARCIAL] | Singu §6.4 |
| Singu V2 | Evolution API (instância `wpp2`) | Entrada (`evolution-webhook`) e saída (`evolution-api`, `smart-notify`) de WhatsApp | [PARCIAL] instância "connecting"; faltam `EVOLUTION_API_KEY` e `EVOLUTION_INSTANCE_NAME` | Singu §6.1, §6.4; `_docs/EVIDENCIA-WHATSAPP-INGESTAO-25-11-2026.md` |
| Singu V2 | Twilio | SMS | [PARCIAL] o insert falha (MKT-002) | Singu §3.6, §6.4 |
| Singu V2 | Resend | E-mail transacional | [PARCIAL] | Singu §6.4 |
| Singu V2 | Bitrix24 | Carga inicial, webhook de ligação, envio manual de empresa/contato | [PARCIAL] | Singu §6.1, §6.2 |
| Singu V2 | n8n | Lux Intelligence; histórico de importação de CNPJ e de redes sociais | [PARCIAL] | Singu §6.1, §6.4 |
| Singu V2 | Receita Federal via BigQuery (`basedosdados.br_me_cnpj`) | Enriquecimento de CNPJ de cerca de 20 mil empresas | [CONSTRUÍDO] histórico, parado desde 28/02 | Singu §6.1, §6.5 |
| Singu V2 | Nominatim / ipapi / Leaflet | Mapa e geolocalização, chamados direto do navegador | [CONSTRUÍDO] sem proxy | Singu §6.4 |
| Singu V2 | Lusha, LeadContact, PhantomBuster, BigQuery, Bling, Mapbox, XBZ, SPOT, Rodonaves, Lalamove, Comtele | Edges **externas** hospedadas no projeto do Singu (23 sem JWT); sem código no repo | Uso NÃO VERIFICADO | Singu §3.8, §6.4; `docs/agentes/edges-externas.md` |
| Singu V2 | Apollo, BrasilAPI, ReceitaWS, CNPJá, BCB Olinda | Enriquecimento automático de CNPJ (SI-05) | [A CONSTRUIR] 0 ocorrências no código | Singu §6.4 |
| Singu V2 | Proxycurl, Stripe, GitHub, Slack, PagerDuty | Prometidos em docs | [A CONSTRUIR] | Singu §6.4 |
| Task Gifts V2 | OpenRouter | Coach de IA, curso por IA, quiz, churn, recomendação, risco de resgate | [PARCIAL] depende da lista liberada no front (NÃO VERIFICADO) | Task Gifts §3.5, §6.3 |
| Task Gifts V2 | Web Push (VAPID) | Push de campanha e segurança | [PARCIAL] 0 inscrições | Task Gifts §6.3 |
| Task Gifts V2 | Resend | E-mail de novo aparelho | [PARCIAL] secret NÃO VERIFICADO | Task Gifts §6.3 |
| Task Gifts V2 | Slack | Alertas críticos e digest | [PARCIAL] opcional | Task Gifts §6.3 |
| Task Gifts V2 | Upstash Redis, Sentry, Google OAuth (Lovable) | Rate limit, erros, login | NÃO VERIFICADO | Task Gifts §6.3 |
| Tributus | CNPJá | onboarding da empresa | [CONSTRUÍDO, SEM TESTE] no código | Tributus §4 |
| Visão V2 | SiliconFlow / Lovable AI Gateway (Gemini 1.5 Flash) | IA de visão (rosto, placa, EPI, comportamento) | [PARCIAL] | Visão §3.2, §6; `_shared/visionProvider.ts:34-86` |
| Visão V2 | Replicate (InsightFace) | Trilha alternativa de reconhecimento facial | [A CONSTRUIR] sem credencial | Visão §3.2, §6 |
| Visão V2 | MediaMTX (VPS) | Vídeo ao vivo (RTSP → HLS/WebRTC) | [PARCIAL] | Visão §1, §6 |
| Visão V2 | Telegram | Alertas e relatório de jornada | [PARCIAL] sem credencial em produção | Visão §6 Saídas |
| Visão V2 | Resend | Alertas por e-mail | [PARCIAL] sem credencial em produção | Visão §6 Saídas; `send-alert-notification/index.ts:94,122-137` |
| Visão V2 | Evolution API (padrão) | Alertas por WhatsApp | [CONSTRUÍDO, SEM TESTE] — falta a credencial | Visão §6 Saídas; `send-alert-notification/index.ts:226-243` |
| Visão V2 | Cloudflare R2 / AWS S3 Glacier | Arquivo de mídia em camadas | [A CONSTRUIR] sem objetos | Visão §3.2, §6 |
| Visão V2 | Mapbox | Mapa de câmeras | [PARCIAL] | Visão §6 |
| Visão V2 | Prometheus/Grafana/Alertmanager | Observabilidade | [PARCIAL] | Visão §6 Saídas |
| Visão V2 | Central de monitoramento 24h (SIA DC-09/Contact ID) | Despacho de alarmes | [A CONSTRUIR] dormente | Visão §6 Saídas |
| Visão V2 | Google/Apple OAuth (via Lovable) | Login | [CONSTRUÍDO] (tela `/auth`) | Visão §3.1, §5 |
| Zapp Web V2 | Evolution GO (Hostinger, instância `PRINCIPAL`) | Receber e enviar WhatsApp | [CONSTRUÍDO] | Zapp §6.1; `docs/agentes/evolution-go.md:5-12` |
| Zapp Web V2 | Gmail (Google OAuth) | E-mail do atendente: sincronização, envio, webhook | [CONSTRUÍDO, SEM TESTE] código; número de contas NÃO VERIFICADO | Zapp §6.5 |
| Zapp Web V2 | Resend | `send-email` (edge órfã) | [PARCIAL] | Zapp §3.3 |
| Zapp Web V2 | Bitrix24 | Lead a partir da conversa, sincronizar contatos, gravação de chamadas | [PARCIAL] falta `BITRIX_WEBHOOK_URL` | Zapp §6.5; `bitrix-api/index.ts:6-14` |
| Zapp Web V2 | Meta Cloud API (WhatsApp oficial) | Webhook `whatsapp-webhook` | [PARCIAL] NÃO VERIFICADO se há conexão | Zapp §6.5 |
| Zapp Web V2 | Meta CAPI | Conversões de anúncio | [PARCIAL] menu "Em Desenvolvimento" | Zapp §6.5 |
| Zapp Web V2 | ElevenLabs | TTS, STT, troca de voz, efeitos | [CONSTRUÍDO, SEM TESTE] código | Zapp §6.5 |
| Zapp Web V2 | Provedores de IA (Gemini, GPT etc.) | Copiloto, resumos, classificação | [CONSTRUÍDO] com falhas de orçamento (77% de falhas antes da PR #3544) | Zapp §3.2 D, §6.5 |
| Zapp Web V2 | Mapbox | Mapa de contatos | [CONSTRUÍDO] | Zapp §6.5 |
| Zapp Web V2 | SMS (SMSDev) | Reserva quando o WhatsApp falha | [A CONSTRUIR] | Zapp §6.5 |
| Zapp Web V2 | Asaas | Requisito de 2024 | [A CONSTRUIR]/não feito | Zapp §8 item 11 |
| hermes-promo | Slack, DeepSeek, MCPs Portainer/Supabase/GitHub/Cloudflare | Bot de infraestrutura | NÃO VERIFICADO (o dossiê só traz a identificação) | hermes-promo (`README.md:1-30`) |


**Observações sobre transportadoras (v1.2):**
- **Total Express:** proposta e contrato-modelo no servidor estão em branco (assinatura NÃO VERIFICADA): frete = tabela + GRIS de 0,20% a 2% da nota pelo risco do CEP + seguro de 0,40% + ICMS; devolução cobra 100% do frete; faturamento quinzenal com boleto em 15 dias; atraso acima de 7 dias pode suspender o serviço; teto de R$ 10 mil por nota. Tentativas de entrega sem custo: a proposta diz 3, o contrato diz 2 — acertar antes de assinar (`Proposta Comercial Total Express (1).pdf` · COB-C3 C3-D04).
- **Rastreio:** a consulta da Rodonaves "como portal do cliente" esconde a ocorrência 80 (extravio total) — consultar com a visão completa. Braspress: pedido de coleta e comprovante de entrega só pelo portal ou SAC, sem API (passo manual registrado no Loggi); rastreio cobre 90 dias. Total Express: previsão de entrega e ocorrências por consulta em lote, no mínimo de 1 em 1 h. Critério comum: "atrasado" = dias úteis desde o CT-e acima do prazo cotado, sem entrega; "parado" = mais de 48 h sem evento novo (COB-C3 C3-D11).
---

## 3. Malha-alvo: eventos que precisam existir do pedido à entrega

**Em uma frase:** são os 47 avisos que os sistemas precisam trocar para o Champions mostrar em que etapa está cada pedido sem o Bitrix; hoje quase todos estão por construir ou pela metade.

Pelo desenho de 06/12, o **Champions é o dono do pedido**. Os outros sistemas **recebem dele e devolvem status**, e toda
mensagem sai pelo **Zapp Web V2**. A tabela lista, na ordem do fluxo, os eventos necessários para isso funcionar sem
Bitrix.

**Existe hoje?** Usa as 5 marcas (ver "Como ler"). [PARCIAL] = existe só dentro de um sistema ou só de um lado; o texto diz o que falta.

Os nomes seguem os dos planos e do código quando existem.

| # | Evento | Produtor (dono) | Consumidores | Existe hoje? | O que falta | Fonte |
|---|---|---|---|---|---|---|
| 1 | `lead.criado` (site, telefone, e-mail, WhatsApp) | Singu V2 (recebe de Promo Brindes V1, Hello V3, Zapp Web V2) | Promo Champions V2.1 | [A CONSTRUIR] | Site: webhook comercial não configurado, pedido de orçamento só vai por e-mail. Hello: lead ainda vai ao Bitrix (`CRM_CREATE=1`). Zapp: ZA-21 planejado | Promo Brindes V1 §6, §8; Hello §6; Zapp §6.5 |
| 2 | `empresa.icp_captada` (empresa e contatos captados em redes sociais e fontes públicas) | Promo Lux V2 | Singu V2 (dono do cadastro; entra como prospect no rodízio) | [A CONSTRUIR] | O Lux absorve redes sociais e fontes públicas e **alimenta o Singu**, que é o dono (DD-46). LX-01 não iniciado; o Lux guarda `companies` próprio e a única saída é o Bitrix24 (`Promo_Lux_V2/supabase/functions/oracle-push-bitrix/index.ts:80`). O único fluxo existente entre os dois é o inverso: o Lux **lê** um espelho de fornecedores e transportadoras do Singu (PR #459, 06/12) | Lux §6.2, §8; Singu §8.5; COB-C4 L01–L06; COB-C6 C6-LUX |
| 3 | `empresa.criada` / `empresa.atualizada` / `contato.criado` / `contato.atualizado` / `responsavel.alterado` (o anexo do Zapp escrevia `singu.contato.atualizado` / `singu.empresa.atualizada`; o produtor usa o nome sem prefixo, como o evento 44, porque o envelope do kit já carrega `origem: singu`) | Singu V2 | Champions, Gifts, Zapp, Hello, Finance, Loggi, Fator X, Sentinela | [PARCIAL — produtor escrito em 09/12] | Outbox SI-02. **Correção:** a fila existe desde a `20261207015200` e o produtor dos 5 tipos está escrito na `20261209190000` (branch `claude/feat-produtor-cadastro-261209-1900`), aguardando o dono aplicar. Para o Zapp, o evento só avisa que o cadastro mudou: o Zapp não guarda cópia editável (DD-47). Hoje Gifts e Zapp leem o banco do Singu direto [CONSTRUÍDO]; Champions, Hello, Loggi e Finance usam cadastro próprio | Singu §6.3, §8.3 |
| 4 | `orcamento.criado` / `quote.sent` | Promo Gifts V4 | Promo Champions V2.1 | [DEFEITO] | O Gifts aponta para o banco antigo do Champions e manda só o cabeçalho (`quote-sync-promo-champions/index.ts:16`). Falta: apontar para o banco atual; mandar o orçamento com itens; escolher a porta oficial (A, B ou C) | Gifts §6.1; Champions §6.1, §8.1-2 |
| 5 | `layout.solicitado` (O.S. de criação) | Gifts V4 / Champions V2.1 | Promo Design V2 | [A CONSTRUIR] | DE-08 / GI-11 | Design §6.1 |
| 6 | `mockup.aprovado` (pelo cliente) | Promo Design V2 | Champions, Gifts | [PARCIAL] | O link público grava `approval_tokens`, mas não avisa ninguém | Design §4.2 |
| 7 | `orcamento.enviado` (ao cliente) | Promo Champions V2.1 → Zapp Web V2 | Cliente; Fuxico (rastreio) | [PARCIAL] | O e-mail sai pelo Resend [CONSTRUÍDO]. O WhatsApp sai direto pela Evolution `wpp2`, sem credencial. Nada passa pelo Zapp | Champions §6.5-6.6; Zapp §6.4 |
| 8 | `orcamento.aprovado` (pelo cliente, por e-mail) | Promo Champions V2.1 | Gifts (status), Finance, Supply | [PARCIAL] | Hoje a aprovação é um clique do vendedor; não há aprovação por e-mail. O retorno ao Gifts (`quote_status_changed`) é provavelmente recusado | Champions §6.6, §8.5; Gifts §6.2 |
| 9 | `pedido.criado` / `pedido.formalizado` | Promo Champions V2.1 | Finance (conta a receber), Supply, Design, Estoki, Loggi (planejar frete), Singu (`registrar_pedido_erp`), Gifts (`order_created`) | [PARCIAL] | Só o Supply recebe, um evento por item, sem valor nem prazo: 284 itens de 24 a 26/11 ficaram na triagem, e o plano-D12 manda pausar. O Gifts não recebe `order_created`. O Singu tem a porta `registrar_pedido_erp` pronta e sem chamador. **Em andamento:** venda aprovada → contas a receber do Finance nas PRs abertas Champions #1079 e Finance #750/#776 (06/12; a #770 foi fechada sem merge) | Champions §6.3; Supply §6; Singu §6.1; Finance FI-21; Loggi LO-01 |
| 10 | `credito.solicitado` | Promo Champions V2.1 | Promo Finance V2 | [CONSTRUÍDO] | Exercitado em teste: 160 análises de teste chegaram ao Finance (01 a 06/12), nenhuma de pedido real. Só cobre a 1ª venda; cliente recorrente com restrição não passa | Champions §6.2; Finance §6 |
| 11 | `credito.decidido` | Promo Finance V2 | Promo Champions V2.1 | [CONSTRUÍDO, SEM TESTE] | Nunca exercitado: nenhuma das 160 análises de teste foi decidida nem devolvida. Reprovado não tem fluxo: o vendedor decide fora do sistema | Champions §6.2, §8.6; Finance §4.1 |
| 12 | `os.aberta` (`pedido.item.criado`) | Promo Champions V2.1 | Promo Design V2 | [A CONSTRUIR] | DE-02; as rotinas de entrada no Design não existem | Design §6.1, §8 |
| 13 | `os.fechada` (`os.closed`) | Promo Design V2 | Fast Gravações V2, Supply, Champions | [PARCIAL] | Ao Fast [PARCIAL]: exercitado (prova em 24/11), mas sem arte, mockup, cores e nº do pedido. Ao Supply: desligado de propósito em 03/12 (PND-10). Ao Champions: não | Design §6.2; Fast §6 |
| 14 | `os.aprovada_compras` | Promo Supply V2 | Promo Design V2 | [A CONSTRUIR] | DE-17 (regra: material fabricado precisa da O.S. antes da compra) | Design §6.1 |
| 15 | `compra.emitida` / `compra.criada` | Promo Supply V2 | Champions, Estoki (previsão de chegada) | [A CONSTRUIR] | SU-05/SU-40; a outbox do Supply está vazia | Supply §6; Estoki §6.1 |
| 16 | `pagamento.solicitado` (com alçada) | Promo Supply V2 | Promo Finance V2 | [CONSTRUÍDO, SEM TESTE] | **Em andamento (06/12):** PR Supply #865 (RB-008, "Supply pede e deixa de pagar") e Finance #772 (RB-010/011, chave validada + alçada), abertas; ao chegar, cria a tarefa "Pagar fornecedor" no quadro Contas a Pagar do Finance (regra 1 do anexo de tarefas; RB-009). SU-27 / FI-10. Regra (DD-43): o Supply **pede**, o Finance **paga**; um pedido de pagamento por compra, com todas as parcelas e o gatilho de cada uma (fabricado: sinal até 50% e saldo só depois de `triagem.ok`, RN-21; saldo retido com ocorrência aberta, RN-34; importadoras pela condição delas); **sem teto de valor**; quem autoriza: até R$ 5.000 o analista financeiro, acima só a coordenadora financeira; PIX só na chave validada do Singu (evento 44). **Correção v1.6 (11/12/2026)**: **[CONSTRUÍDO, SEM TESTE]** — construído e mesclado nas duas pontas. No Supply, a migration `20261207010000_supply_pede_pagamento_ao_finance` está em `origin/main`, com `public.integration_outbox`, a função `registrar_pedido_pagamento`, o gatilho `trg_auto_create_pagamento_on_delivery` em `public.pedidos` e a edge `process-outbox` que assina no formato do kit (`process-outbox/destino.ts:39-45,78-83`), chamada pelo cron `outbox-worker-1min` (jobid 18, `*/15 * * * *`) com 1.138 execuções sem falha. No Finance, a migration `20261214100100_recebe_pagamento_solicitado` cria `private.processar_evento_recebido`, que aceita `pagamento.solicitado` só de origem `supply`/`promo_supply`. Falta, para rodar: publicar a edge `eventos-inbox` do Finance (responde HTTP 404; `asaas-proxy` responde 200 no mesmo teste), o segredo `PROMO_EVENTOS_WEBHOOK_SECRETS` nela e, no Supply, `FINANCE_INBOX_URL` + `PROMO_EVENTOS_WEBHOOK_SECRET_FINANCE` com o mesmo valor. O caminho **nunca rodou**: o gatilho só dispara em `UPDATE` de `pedidos` para `entregue`, e nenhum pedido foi marcado como entregue desde 07/08/2026, enquanto o produtor nasceu em 07/12/2026. Hoje um gatilho interno cria o pagamento no próprio Supply; a Matriz de Alçada do Supply (`approval_rules`) vale para a solicitação de compra, não para o pagamento **[PARCIAL]**; o PIX do Finance aceita qualquer chave digitada (`Promo_Finance_V2/supabase/functions/asaas-proxy/index.ts:732-800`) | Supply §4.3; Finance §6; `fontes/REGRAS-PAGAMENTO-FORNECEDOR.md` |
| 17 | `pagamento.efetuado` (nome adotado pelos anexos e pelo RB-012; a v1.2 usava `pagamento.pago`), **com o comprovante** — cria a tarefa "Enviar comprovante ao fornecedor pelo Zapp (uma vez)" no Supply (regra 2 do anexo de tarefas; RB-013) | Promo Finance V2 | Promo Supply V2 (envia o comprovante ao fornecedor **pelo Zapp**); Champions (status) | [A CONSTRUIR] | FI-14. **Quem envia o comprovante ao fornecedor é o Compras (Supply), pelo Zapp**, porque o Compras mantém o contato com o fornecedor (dono, 06/12); o Finance paga e manda o comprovante ao Supply neste evento. O plano FI-15 ("Finance envia") foi revogado. Pagamento manual só fecha com comprovante; falha fica "não realizado" com motivo | Supply §4.4; Finance §6; dono 06/12 |
| 18 | `compra.coleta_autorizada` | Promo Supply V2 | Loggi Flow V2 (coleta externa), Lalamove V2 (interna) | [A CONSTRUIR] | SU-29 | Supply §6; Loggi §7.1; Lalamove §6.2 |
| 19 | `corrida.solicitada` / `corrida.status` | Loggi Flow V2 ↔ Lalamove V2 | Lalamove, Loggi, Champions | [A CONSTRUIR] | LA-01 / LA-06. Hoje as duas integrações com a Lalamove são separadas | Loggi §6.3; Lalamove §6.2 |
| 20 | `coleta.realizada` | Loggi Flow V2 (Lalamove sempre via Loggi) | Estoki V2 (cria o recebimento) | [A CONSTRUIR] | LO-15 / ES-01. Hoje só muda um status interno do Loggi | Loggi §7.1; Estoki §6.1 |
| 21 | `recebimento.conferido` (com divergência/devolução) | Estoki V2 | Supply, Champions | [PARCIAL] | O estado existe só dentro do Estoki. SU-30 / ES-05 não feitos; divergência vai por e-mail manual ao fornecedor | Estoki §3.3, §4.1, §6.1 |
| 22 | `triagem.ok` | Estoki V2 | Fast (liberar gravação), Finance (2ª parcela ao fornecedor), Supply, Champions | [A CONSTRUIR] | ES-08. Aprovar na triagem não muda o lote nem avisa ninguém | Estoki §3.3, §6.1 |
| 23 | `gravacao.iniciada` / **primeira peça** (`gravacao.primeira_peca_pronta`, do Fast; `compra.primeira_peca_pronta`, do Supply; `primeira_peca.aprovada` / `primeira_peca.reprovada`, do registro no Fast) / `gravacao.perdas` | Fast Gravações V2 (Supply para a peça do fornecedor/gravadora) | Champions (vendedor; cliente quando marcado), Design (coordenador de design), Supply (liberar o lote; reposição) | [A CONSTRUIR] | FA-05 / FA-06 / FA-14. Toda O.S. tem primeira peça (regra do dono, 06/12/2026 — DD-39): aprovam o vendedor e o coordenador de design, e o cliente nos casos da DD-40 (pelo Champions). O Fast não tem a primeira peça como estado; o Supply tem só a situação interna "primeira peça", sem emitir evento. Os nomes substituem `gravacao.piloto` e `compra.piloto` do plano de 26/11 | Fast §8.2; DD-39 |
| 24 | `gravacao.concluida` | Fast Gravações V2 | Champions, Estoki | [PARCIAL] | Só interno: cria a tarefa de embalagem. Nada sai do Fast | Fast §4.2 |
| 25 | `manuseio.concluido` | Fast Gravações V2 | Estoki V2 (expedição), Champions | [PARCIAL] | Só interno: cria a remessa; 0 tarefas | Fast §4.2, §4.4; Estoki §6.1 |
| 26 | `nf.autorizada` | Promo Finance V2 | Estoki (libera a expedição), Loggi (despacho), Champions | [A CONSTRUIR] | FI-37 / ES-04. No V2 a emissão de NF está desligada de propósito (`NovaNFeForm.tsx:219,477`); a NF real sai do Painel da VPS (n8n + Bling) | Finance §1, §8.1; Estoki §7 |
| 27 | `frete.cotado` / `frete.selecionado` | Loggi Flow V2 | Finance (NF), Champions, Gifts (no orçamento), Lalamove | [PARCIAL] | A cotação existe dentro do Loggi, mas a escolha não grava na entrega nem avisa ninguém. Gifts → Loggi (`/freight-quote`) só existe em documento | Loggi §4.3, §7.2; Gifts §3.7 |
| 28 | `romaneio.pronto` | Estoki V2 | Loggi Flow V2 (coleta com peso real) | [A CONSTRUIR] | ES-17 / LO-03 | Estoki §6.1; Loggi §6.3 |
| 29 | `pedido.despachado` | Loggi Flow V2 | Champions, cliente via Zapp | [PARCIAL] | O status existe e tenta avisar o cliente pela Evolution direta, não pelo Zapp ([PARCIAL]). Não chega ao Champions | Loggi §6.3; Zapp §6.4 |
| 30 | `pedido.entregue` (com comprovante) | Loggi Flow V2 / Lalamove V2 / Estoki V2 | Champions (pós-venda), Finance (prazo de cobrança) | [PARCIAL] | Existe só dentro de cada um (`entregue`, `COMPLETED` + foto, romaneio `entregue`). Nada sai | Loggi LO-21; Lalamove LA-06; Estoki §4.11 |
| 31 | `titulo.emitido` / `titulo.pago` | Promo Finance V2 | Promo Champions V2.1 (e, por ele, o Zapp: `champions.credito.status`, evento 43) | [A CONSTRUIR] | A baixa em `contas_receber` é só interna | Finance §3.2 |
| 32 | `comissao.apurada` | Promo Champions V2.1 | Promo Finance V2 (pagar), DP V3 (premiações) | [A CONSTRUIR] | O Champions calcula a comissão internamente, só na venda "ganha". O Finance não tem tabela de comissão (plano-D10) | Champions §4.6; Finance §6; DP §7 |
| 33 | `pedido.cancelado` / `pedido.alterado` | Promo Champions V2.1 | Design, Supply, Fast, Estoki, Loggi, Lalamove | [A CONSTRUIR] | DE-21/22, SU-21, FA-12/13, ES-21, LO-27/28, LA-11 | Design §6.1; Fast §8.2; Lalamove §6.2 |
| 34 | `mensagem.status` (entregue, lido, resposta) — no anexo do Zapp: `zapp.mensagem.recebida` / `zapp.mensagem.status`, e `zapp.aceite.intencao` ("pode fechar", que não formaliza: RN-24) | Zapp Web V2 (gateway) | Sistema que pediu o envio (Supply, Lalamove, Loggi…) | [A CONSTRUIR] | Gateway de mensagens: 102 etapas planejadas, 0 feitas; a `public-api` responde 410 | Zapp §6.3 |
| 35 | `interacao.registrada` — canal WhatsApp, ligação de WhatsApp e SMS (hoje: `conversa.encerrada`) | Zapp Web V2 | Singu V2 (histórico do contato, para sempre — DD-45) | [DEFEITO] | Fila construída (`crm_sync_outbox` → `sync_interaction_from_zapp`), mas manda só **um resumo por conversa encerrada**, não cada interação; 474 conversas antigas aguardam 2 segredos (só o dono cadastra, DD-23); item novo só nasce quando o atendente encerra a conversa na tela. Ligação de WhatsApp e SMS não entram. A RPC do Singu não tem campo de pedido/orçamento nem de colaborador do DP. **Correção v1.6 (11/12/2026)**: os **2 segredos já existem** no Vault do Zapp desde 07/12/2026 — a trava declarada aqui ("aguardam 2 segredos, só o dono cadastra, DD-23") não é mais a de hoje; o defeito de mandar só um resumo por conversa encerrada permanece. A limpeza de 730 dias do Zapp foi desligada por decisão do dono (Zapp #3714 mesclada em 06/12/2026 22:09 UTC e aplicada: 0 rotinas `lgpd-*`, prazos 36.500 dias) | Zapp §4.7, §6.2; anexo do Zapp V-02 e §4 |
| 36 | `ligacao.finalizada` = `interacao.registrada` canal voz | Hello V3 | Singu V2 (registro no contato, para sempre — DD-45), Champions | [A CONSTRUIR] | HE-02 / SI-10. Hoje só vai ao Bitrix; o Hello guarda ligação, transcrição e resumo em `contact_interactions` próprio | Hello §4, §6 |
| 37 | `email.aberto` / `email.clicado` + `interacao.registrada` canal e-mail | Fuxico V2 (e-mail do Gmail; e-mail 1-a-1 do vendedor pelo Zapp: decisão pendente — ver Parte 10.2) | Champions, Supply; Singu (histórico do contato — DD-45) | [PARCIAL] | Sai só para o Bitrix, o Slack e webhooks genéricos (há receptor no Sales Machine). Ao Singu: nada (0 referências) **[A CONSTRUIR]** | Fuxico §6; Sales Machine §3 |
| 38 | `pedido_portal.criado` (pedido consolidado da cooperativa) | Brindes Sicoob V2 | Promo Champions V2.1 | [A CONSTRUIR] | Não está nem no plano de 100 etapas do Sicoob. Hoje o portal faz arte, pagamento, NF e envio à mão | Brindes Sicoob §2, §8.1 |
| 39 | `colaborador.criado` / `colaborador.atualizado` / `colaborador.desligado` e, na v1.3, `funcionario.ausencia` (férias/licença com substituto — RB-174, DP-07). `colaborador.criado` cria a tarefa "Criar acessos" e `colaborador.desligado` a tarefa "Revogar acessos" para a TI (anexo de tarefas §3) e dispara `acesso.provisionar`/`acesso.revogar` (evento 47; RB-161: < 5 min) | Departamento Pessoal V3 | Todos (Fator X, Hello, Visão, Sentinela, Task Gifts, Multiplixe, Zapp, Champions) | [PARCIAL] | `disparo-webhooks` existe sem assinante. Desde 06/12 o Sentinela copia colaboradores do DP com a chave de administrador do DP, sem agendamento (V4-03). O Fator X lê um banco de RH antigo. O desligamento não revoga acessos em outros sistemas. O DP ainda não tem fila de eventos (V4-14). **Correção v1.6 (11/12/2026)**: além de não ter assinante, o emissor e o receptor **do próprio DP** são incompatíveis — `disparo-webhooks/index.ts:96-98` assina só o corpo, no header `X-Webhook-Signature` e sem carimbo de hora, enquanto o envelope v2 do kit exige `${x-timestamp}.${corpo}` com janela de ±5 min. Ligar um assinante hoje não funcionaria | DP §4.6, §6.2; Sentinela §6; Fator X §6.1 |
| 40 | `singu.carteira.transferida` (rodízio, desligamento — RN-19, disputa — plano-D39) e avisos de proteção vencendo | Singu V2 | Zapp (reatribui conversas e número), Champions; vendedor pelo Zapp | [A CONSTRUIR] | Regra de carteira (DD-41): status ativo / ex-cliente / prospect; cada vendedor protege 20 empresas por 6 meses; avisos ao vendedor a 90, 60, 30 e 15 dias; teto de 100 por semana (se é por closer — recomendação: sim, como no Singu #561 —, o dono confirma na Parte 10.3). O rodízio ligado no Singu hoje gira clientes inativos há 180 dias toda segunda e não segue isso **[PARCIAL]**; não há SDR cadastrado; nada sai do Singu como evento | Singu §3.3; anexo do Zapp §6.2 |
| 41 | `singu.consentimento.alterado` (opt-in, opt-out, "não me mande nada") | Singu V2 | Zapp, Champions, Finance (toda mensagem de marketing) | [A CONSTRUIR] | Hoje há 3 listas separadas (Zapp, Champions, Singu `sms_opt_outs`) e o contato do Singu não tem campo de consentimento. Pedido de eliminação do titular: DD-51 (jurídico) | anexo do Zapp Z-11, V-07 |
| 42 | `champions.pedido.status` (etapa e prazo: Normal/Risco/Atrasado) | Promo Champions V2.1 | Zapp Web V2 (aba de vendas da conversa: "onde está meu pedido?"); cliente pelo Zapp | [A CONSTRUIR] | O Zapp não lê nada do Champions (0 referências); a aba "Propostas em aberto" do Zapp lê uma tabela local vazia (`Zapp_Web_V2/src/components/inbox/tabs/SalesViewTab.tsx:18-40`) **[DEFEITO]** no Zapp. Depende dos eventos 9–30 voltarem ao Champions (DD-47) | anexo do Zapp Z-14, Z-15 |
| 43 | `champions.orcamento.status` / `champions.cadencia.passo` / `champions.credito.status` (com título e boleto do Finance) / `champions.posvenda.nps` | Promo Champions V2.1 | Zapp Web V2 (contexto da conversa, sem cópia editável — DD-47); Singu (NPS) | [A CONSTRUIR] | O Champions já tem uma fila de webhooks genéricos (`deal.*`, `client.created`) que pode ser reaproveitada (`Promo_Champions_V2.1/supabase/migrations/20261208530000_webhook_outbox_generico.sql:4-13,52`); falta o resumo do cliente (`champions.cliente.resumo`) | anexo do Zapp §6.1–6.2 |
| 44 | `fornecedor.chave_pix.trocada` / `fornecedor.chave_pix.validada` / `fornecedor.chave_pix.bloqueada` | Singu V2 (dono da chave e do registro da validação — RB-015, sobre `pix_accounts`) | Promo Finance V2 (cópia de leitura `fornecedor_chaves_pix`, PR #772; só paga se a cópia estiver validada; guarda no pagamento qual chave usou); Promo Supply V2 | [A CONSTRUIR] | **Decisão de 06/12/2026:** dono no Singu; o Finance só lê pela cópia alimentada por estes eventos. Transição: até o RB-015 existir, a validação é registrada no Finance (PR #772) e migra depois para o Singu. Regra (DD-43): titular = CNPJ do fornecedor; troca de chave → 24 h de espera **e** videochamada gravada (Google Meet ou vídeo do WhatsApp), guardada para sempre na ficha do fornecedor no Singu; sem gravação a chave não é liberada; mesma checagem para favorecido e CNPJ do boleto. **Correção v1.3 (K4-09):** o Singu **tem** a tabela `pix_accounts` (`Singu_V2/supabase/migrations/20260319185913_create_pix_accounts_table.sql`), vazia, sem validação, espera, vídeo nem histórico de troca; a chave está também no Gifts (`notes`), no Zapp V3 e no banco da VPS (`supplier_pix_keys`, usada pelo n8n `PIX - Validacao`, que valida todas de uma vez); o Finance aceita qualquer chave digitada (`Promo_Finance_V2/supabase/functions/asaas-proxy/index.ts:732-800`) | `fontes/REGRAS-PAGAMENTO-FORNECEDOR.md` A10, §D |
| 45 | `aviso.financeiro.*` — `aviso.financeiro.contas_da_semana` (a pagar e a receber, toda segunda 07h), `aviso.financeiro.boleto` (1 dia antes, no dia e em atraso, ao cliente e ao vendedor da carteira), `aviso.financeiro.entregue_sem_faturamento` (relatório semanal) | Promo Finance V2 (gera) | Zapp Web V2 (entrega — DD-42); destinatários: cliente, vendedor (carteira do Singu), Financeiro | [PARCIAL] | A régua de cobrança do Finance existe e é agendada (`supabase/migrations/20260822115000_agendar_regua_cobranca.sql`), mas o WhatsApp sai por função própria do Finance (`executar-regua-cobranca/index.ts:253-262` → `whatsapp-ia-proativo`), não pelo Zapp; aviso ao vendedor: NÃO VERIFICADO. A lista de contas da semana e o relatório "entregue sem faturamento" não existem (o `gerar-resumo-executivo-semanal` é outro relatório) **[A CONSTRUIR]**. O Zapp ainda não tem a porta de entrada para outros sistemas (evento 34) | Finance §6; DD-42 |
| 46 | `tarefa.criada` / `tarefa.atualizada` / `tarefa.concluida` / `tarefa.cancelada` / `tarefa.reaberta` / `tarefa.comentada` / `tarefa.checklist` (dono → Zapp) e os comandos `tarefa.criar` / `tarefa.alterar` / `tarefa.mover` / `tarefa.comentar` / `tarefa.checklist.marcar` / `tarefa.concluir` (Zapp → dono, com `versao_esperada` e `comando_id`) | Sistema dono da tarefa (Finance, Supply, Design, Fast, Estoki, Loggi, Champions, DP V3) | Zapp Web V2 ("Minhas tarefas", cópia editável; o dono vence sempre, `409` em conflito); Task Gifts (só `tarefa.concluida`, para pontos) | [PARCIAL] | Componente `promo-tarefas` com migration-modelo (`tarefa_eventos`, `tarefa_inbox`) e edges `tarefas-inbox`/`tarefas-api` com 3 travas contra duplicata (PR promo-tarefas #2, mesclada 06/12; testes contra Postgres descartável). Nenhum sistema adotou nem emite ainda; a cópia no Zapp (`conversation_tasks` + `sistema_dono`, `tarefa_dono_id`, `versao_dono`) não existe (RB-001..003, RB-218/222; DD-88) | `anexos/TAREFAS-KANBAN-CALENDARIO.md` §2.3, §2.4.3 |
| 47 | `acesso.provisionar` / `acesso.alterado` / `acesso.revogar` / `acesso.matriz.publicada` (DP → sistema) e `acesso.aplicado` (sistema → DP) | Departamento Pessoal V3 (Central de Acessos) | Todos os 14 sistemas (receptor `acesso-sync`, componente `promo-acessos`) | [A CONSTRUIR] | Desligou no DP = sem acesso em todos em minutos (RN-19; RB-161 pede < 5 min); admissão provisiona pelo cargo; férias com substituto têm prazo. Hoje no DP "revogar acessos" é uma caixa de marcar e nenhum sistema guarda `dp_colaborador_id` (FA-07); só 3 de 14 sistemas conferem no banco se a pessoa está ativa | `anexos/GESTAO-DE-ACESSOS.md` §0, §4.2, §4.6, §4.9 |

**Contagem (v1.6, 11/12):** dos **47** eventos, **1 [CONSTRUÍDO]** (10), **2 [CONSTRUÍDO, SEM TESTE]** (11 e **16**),
**15 [PARCIAL]**, **2 [DEFEITO]** (4 e 35) e **27 [A CONSTRUIR]** — o 16 saiu de [A CONSTRUIR] (ver a linha dele).
Contagem anterior, mantida abaixo como registro. **Contagem (v1.3, 06/12):** dos **47** eventos, **1 [CONSTRUÍDO]** (10, só a ida do crédito, exercitada em teste), **1 [CONSTRUÍDO, SEM TESTE]**
(11, a volta do crédito), **15 [PARCIAL]** (6, 7, 8, 9, 13, 21, 24, 25, 27, 29, 30, 37, 39, 45, 46), **2 [DEFEITO]** (4 e 35) e
**28 [A CONSTRUIR]** (1, 2, 3, 5, 12, 14–20, 22, 23, 26, 28, 31–34, 36, 38, 40–44, 47). Mudou em relação à v1.2: entraram o 46 (`tarefa.*`, [PARCIAL]: componente construído, nenhum sistema adotou) e o 47 (`acesso.*`); o 4 (orçamento Gifts → Champions) tem correção na PR Gifts #4529 (aberta, CI; substitui a #4523, fechada em 06/12; antes de ligar, o `QUOTE_SYNC_API_KEY` do Gifts tem de ser o mesmo do Champions e o `external_seller_map` precisa estar preenchido) — segue [DEFEITO] até a mescla e a prova. Contagem v1.2 (45 eventos): 1/1/14/2/27. Mudou em relação à v1.1: entraram os eventos
40 a 45 (DD-41, DD-42, DD-43, DD-47) e o 35 (`interacao.registrada` do Zapp) passou de [PARCIAL] para [DEFEITO].

**Leitura para o dono:** o caminho crítico é a espinha **4 → 9 → 12/13 → 15 → 20/22 → 24/25 → 26 → 29/30**. Enquanto ele
não existir, o Champions não mostra em que etapa o pedido está, e o Bitrix24 (ou a planilha) continua sendo o lugar
onde a operação acontece.
Para a espinha nascer, o **Singu e o DP precisam primeiro de uma fila de eventos (outbox) ou de uma API de leitura**.
**Atualizado em 09/12/2026 (v1.6):** o **Singu já tem a fila** (`20261207015200_promo_eventos`) e agora tem o código de
entrega e a tela de operação (EX-94); falta ao dono aplicar o painel, publicar as edges, cadastrar os segredos, agendar o
cron e decidir as rotas. O **DP continua sem fila** (V4-14). Enquanto nenhuma rota estiver ligada, os outros sistemas
seguem lendo o banco deles direto.

---

## 3-A Contrato único de integração: não existe no centro (CH-11)

**Em uma frase:** o desenho de 26/11 previa um só jeito de os sistemas trocarem eventos; o Champions, que é o centro do pedido, ainda não tem esse jeito, e cada ponte nova copia um formato diferente.

- **O que o plano previa (README dos planos §5, linhas 115–145):** cada sistema com `integration_outbox` (fila de saída) + `integration-inbound` (entrada), um envelope comum com **id único do evento, carimbo de hora aceito em ±5 min, assinatura `x-webhook-signature` + `x-timestamp` e rotação de chave** (envelope v2), reenvio e alarme. No Champions, o cartão era o **CH-11 (onda 1)**.
- **O que existe (06/12/2026):** CH-11 tem **0 arquivos**. Há filas por destino: `supply_outbox` (`Promo_Champions_V2.1/supabase/migrations/20261126090000_champions_supply_outbox.sql`), `webhook_outbox` genérico com data futura (`…/20261208530000_webhook_outbox_generico.sql:4-13,52`), `winloss_webhook_outbox` e `credit-dispatch`. O envelope v2 não está no código **do Champions** nem estava no manual.
  **Correção v1.6 (11/12/2026)**: são **5** filas no Champions, não 4 — falta nesta lista `public.sales_outbox` (venda aprovada → Finance), criada
  por `20261211120000_sales_outbox_para_finance.sql:21-40`, com edge `sales-dispatch` e cron `sales-dispatch-1min`. E ela está
  pior que [PARCIAL]: **241 linhas, 100% `pending`, a mais antiga de 07/12/2026 19:42** — uma migration reescrita cortou o bloco
  do cron (`20261214130000_cron_sales_dispatch_fila_finance.sql:4-24`) e a PR Champions #1171 declara que todo envio dava 422 no
  receptor. Nenhuma venda aprovada abre título no Finance hoje. Sobre "data futura": 08/12 é passado; o defeito do nome é a hora
  `53`, que não existe, e não é um caso isolado — **35 migrations** no `main` do Champions têm carimbo posterior a agora (até
  `20261218160000`) e **9** têm hora impossível. A pausa do `supply-dispatch-1min` (plano-D12) não foi executada. Desde 26/11 entraram 236 commits no Champions, cerca de 9 sobre orçamento e pedido; CH-04, CH-05, CH-08 e CH-11 sem arquivos (FA-18; `git log origin/main --since=2026-11-26`).
- **Efeito:** o Supply recebe o mesmo item do Champions e do Design (compra em dobro); a O.S. não leva o número do pedido; cada sistema novo multiplica o retrabalho.
- **Herdeiro único (sem consertar o legado):** o **kit de eventos do RB-004** (`anexos/PLANO-REPLICACAO-BITRIX.md`, Onda 0): tabela `outbox` + despachante assinado + recebedor `inbox`, copiado por versão junto com o `promo-tarefas`, a partir do que já funciona no Champions, Supply e Design. Ordem recomendada pela FA-18: ponte do orçamento → formalização → crédito → item com grupo; as filas atuais migram para o envelope v2.
  **Correção v1.6 (11/12/2026)**: **[CONSTRUÍDO, SEM USO]**, não [A CONSTRUIR]. O kit está pronto e mesclado no **Finance**: tabelas `outbox`,
  `outbox_entregas`, `evento_destinos`, `evento_inbox` e `evento_inbox_erros`; RPCs `eventos_publicar`, `eventos_receber`,
  `eventos_reservar_lote`, `eventos_finalizar`, `eventos_reenfileirar`, `eventos_reprocessar_entrada`, `eventos_destino_salvar`,
  `eventos_destino_ativar` e as 4 de painel, todas `SECURITY DEFINER` e com `public.is_user_admin()` dentro do corpo (conferido
  por `pg_get_functiondef`); tela `/admin/barramento` com `src/hooks/admin/useBarramento.ts`; e as edges `eventos-despachante`
  (no ar, responde 405 a GET e `{"erro":"sem_segredo"}` a POST) e `eventos-inbox` (**HTTP 404, nunca publicada**). Testes do kit
  rodam em CI nos dois repositórios (`deno test supabase/functions/`; no Supply, 10 testes do despachante passando no run
  48674037075). O que falta para o primeiro fluxo nascer são 4 passos, todos de decisão do dono: publicar `eventos-inbox`;
  criar `PROMO_EVENTOS_WEBHOOK_SECRETS` nela e `PROMO_EVENTOS_CRON_SECRET` no despachante (o prefixo `PROMO_EVENTOS_` é
  obrigatório — `eventos-despachante/index.ts:13` ignora qualquer outro); mesclar a PR Finance #891, que agenda o cron, **só
  depois** do deploy, senão o job bate em 404 a cada minuto; e cadastrar um destino em `evento_destinos`, hoje com 0 linhas.
  Atenção de operação: o fan-out acontece **no instante do publish** (`eventos_publicar` grava em `outbox_entregas` só para
  destino ativo), então evento publicado antes do cadastro do destino nunca é entregue, nem retroativamente. As 5 tabelas estão
  com 0 linhas: o critério de pronto do RB-004 (assinatura funcionando e testada de ponta a ponta) nunca foi cumprido.
- **Modelos que já seguem o desenho certo (reaproveitar):** filas com assinatura do Champions, Design, Gifts e Supply; contrato versionado do Finance (`_shared/versioned-contract.ts`); `tarefas-inbox`/`tarefas-api` do `promo-tarefas` (assinatura + 3 travas contra duplicata, PR #2).

## 3-B Webhooks sem autenticação: requisito de assinatura em todo herdeiro

**Regra (README dos planos §5.3; plano-D40):** toda entrada que move dinheiro, NF, pedido ou cadastro aceita só chamada **assinada** (`x-webhook-signature` + `x-timestamp`, janela de ±5 min, id do evento contra repetição) e com segredo guardado no cofre do serviço, nunca no código.

| Onde (legado) | Situação em 06/12/2026 | Requisito no herdeiro | Fonte |
|---|---|---|---|
| Bitrix → n8n: 21 chamadas em 20 BizProc + 118 em robôs de etapa | nenhuma leva credencial; 17 usam o endereço de teste do n8n | entradas do herdeiro assinadas; as etapas que dependiam das 17 chamadas de teste não são supostas como existentes | Parte 8-B §8B.6; ROBOS-RESUMO §2.3 |
| Webhooks do próprio n8n (85–89 abertos, 27 financeiros ou de pedido pela auditoria de 26/11) | o caminho aleatório funciona como senha | idem | FA-27; Parte 8-B §8B.10.6 |
| `[1] Financeiro - recebe ordem`, `Baixa Pagamento - Comprovante`, `[3] Gerador de comprovante` | pagam ou marcam "pago" sem senha | Finance: pagar/baixar só por chamada assinada + alçada (DD-43) | 8B.9 nº 1–2; RB-008..016 |
| `webhook - asaas`, `teste sicoob` | respondem "aprovado" a qualquer chamada | Finance: webhook do Asaas autenticado e conferido no Asaas antes da baixa | 8B.9 nº 4, 6; RB-143, RB-211 |
| `PIX - Validacao` | sem senha e com `UPDATE` sem filtro | Singu/Finance: validação de chave só pelo fluxo da DD-43 | 8B.9 nº 3; RB-015 |
| MCP do Bitrix e MCPs de transportadora | registrados sem senha, com ferramentas que escrevem (pedir coleta, PIX, comprar frete) | fora do herdeiro; risco registrado para o dono (K4-03, FA-03) | `fontes/conversas/ANALISE-K4.md` K4-03 |

**Orientação do dono (06/12/2026):** não se mexe no legado; o risco de manter essas entradas abertas até o corte é decisão do dono (DEC-18). Cada herdeiro só entra em uso com a assinatura funcionando e testada (critério de pronto do RB-004).


## 4. Pontes que ainda falam com o Bitrix24 e precisam ser desligadas

**Em uma frase:** antes de desligar o Bitrix, cada sistema que ainda lê ou grava nele precisa parar; aqui estão essas pontes, na ordem sugerida.

**Contexto (dossiê Bitrix24 §6):**
- O dono decidiu aposentar o Bitrix em modo "arquivo só-leitura". Nada migra como dado de processo.
- **12 sistemas ainda têm alguma ligação com o Bitrix24:** 10 com funções próprias (Champions, Gifts, Singu, Lux, Zapp,
  Finance, Fast, Loggi, Lalamove, DP), o Fuxico (escreve no Bitrix ao criar lead) e o Design (via n8n). O Hello tem código
  que lê contatos e também grava lead e registro de ligação (`Hello_V3/supabase/functions/bitrix-api/index.ts:139,149`).
  Quais delas ainda gravam dados no dia a dia: NÃO VERIFICADO (V3-C-03). A tabela abaixo também lista restos em Supply,
  Estoki, Task Gifts e Fator X.
- O plano de desligamento registrava um script criando negócios a cada 2 s ([plano de desligamento do Bitrix,
  BX-04/BX-05]); **na conferência ao vivo de 06/12 isso não aparece** (só 75 negócios alterados em lote em 06/11) (V3-S-05).
- O Bitrix tem **21 webhooks de saída para o n8n** ([plano de desligamento do Bitrix]).

**Ordem sugerida pelos próprios dossiês:**
1. **Primeiro, as que escrevem de verdade:**
   - Champions: `bitrix24-sync`, nos dois sentidos; o agendamento horário saiu da `main` em 05/12/2026 e as funções ficam (C7, v1.5; C7-A-02).
   - Gifts: `sync-quote-bitrix` → n8n.
   - Hello: registro de ligação e lead.
   - Fuxico: atividade "e-mail aberto".
   - Fast: tenta escrever a cada mudança de status e falha.
2. **Antes de desligar, pôr o substituto no lugar:**
   - **Hello:** o Bitrix é a única saída dele. Sem o HE-02 (Hello → Singu/Champions), ele fica isolado (Hello §6).
   - **Lalamove:** a operação real de corridas é feita **direto no portal/app da Lalamove**, pela conta corporativa da Promo (~11 pessoas pedindo); a SPA 1690 do Bitrix, com 8 fluxos n8n fora do repositório, nasceu em 23–26/09/2025 e recebeu no máximo ~11% das 2.471 corridas de 23/09/2025 a 06/03/2026 (correção C9-B-13 (C9, v1.6))
     (Lalamove §6.2, §7).
   - **Leads:** telefonia e e-mail ainda criam cerca de 17 leads por dia útil no Bitrix (Bitrix §1).
3. **Por último, as que estão sem chamador ou sem chave:** só apagar o código e as tabelas `bitrix_*` vazias. Decisão do dono
   nos passos de remoção do Sicoob (Brindes Sicoob §8.5).

| Sistema | Ponte (função ou fluxo) | Sentido | O que mexe no Bitrix | Status hoje | Evidência |
|---|---|---|---|---|---|
| Promo Champions V2.1 | `bitrix24-sync` (cron `17 * * * *`) + `bitrix24-oauth` | lê e escreve | Empresas ↔ `clients`/`icp_data`; negócios ↔ `sales` | [CONSTRUÍDO] (ligado, tokens OAuth no banco) | Champions §6.7, `bitrix24-sync/index.ts:333-923,1102-1114` |
| Promo Gifts V4 | `sync-quote-bitrix` → n8n (`N8N_QUOTE_WEBHOOK_URL`) | escreve | Cria negócio com link do PDF (válido 7 dias) | [CONSTRUÍDO] (legado a desligar) | Gifts §6.3, `sync-quote-bitrix/index.ts:82` |
| Promo Gifts V4 | Botão "Sincronizar tudo" | escreve | Bitrix e Champions em paralelo | [CONSTRUÍDO] | Gifts §6.1, `useQuoteViewData.ts:318-355` |
| Promo Gifts V4 | `quote-sync` → n8n (+ SalesPro dormente) | escreve | Orçamento | [PARCIAL] | Gifts §6.3, `quote-sync/index.ts:132` |
| Promo Gifts V4 | `bitrix-sync` | — | — | [PARCIAL] (sem chamador) | Gifts §3.11 |
| Promo Gifts V4 | n8n "GIFTS-STORE → Bitrix24 \| Orçamento + Gravação" (webhook sem autenticação) | escreve | Cria o cartão na SPA 2272 e **apaga os cartões anteriores**; frete CIF/FOB; enquanto estiver em modo teste, tudo vai para o usuário 1 | [CONSTRUÍDO] fora do repo, em modo teste; plano manda desligar | Gifts §9; V6-C-06 |
| Promo Lux V2 | `oracle-push-bitrix` | escreve | Contato + card no SPA 1328 Stakeholders, funil 284 (VERIFICANDO_DUPLICADOS → CADASTRADO/DUPLICADO) | [CONSTRUÍDO] — testado 19/19 no CRM real em 16/07/2026; parado por decisão do dono de 17/07 (resultado fica no Lux). Destino pela DD-46: Singu [A CONSTRUIR] | Lux §6.2, `_shared/bitrix-client.ts:8-16`; COB-C5 C5-CL-11 |
| Singu V2 | `bitrix-outbound` (MKT-045) | escreve | Cria ou atualiza uma empresa ou um contato por chamada (idempotente por `bitrix_*_id`); deals ficam de fora | [PARCIAL] botão manual | Singu §3.8, §6.2 |
| Singu V2 | `bitrix24-webhook` | lê (recebe) | Fim de ligação → contato e interação no Singu | [PARCIAL] sem chamador configurado; busca contato de qualquer usuário (MKT-015) | Singu §3.8, §6.1; `bitrix24-webhook/index.ts:110-114` |
| Singu V2 | `evolution-bitrix-connector` (v7) | lê e escreve | Ponte WhatsApp ↔ Bitrix (`/inbound`, `/outbound`, `/open-chat`) | [PARCIAL] sem chamador no repo; plano manda desligar após SI-09/SI-10 | Singu §3.8, §8.3 |
| Singu V2 | `bitrix-extract-companies` (edge externa, sem código no repo) | lê | Extração de empresas (carga inicial) | [CONSTRUÍDO, SEM TESTE] histórico; uso atual NÃO VERIFICADO | Singu §3.8, §6.1 |
| Singu V2 | `bitrix24-proxy` (edge externa, sem JWT) | NÃO VERIFICADO | NÃO VERIFICADO | uso NÃO VERIFICADO | Singu §3.8 |
| Zapp Web V2 | `bitrix-api` | lê e escreve | Lista, cria e atualiza lead, contato, deal, atividade, chamada; `sync_contacts`, `push_contact`, `create_lead_from_conversation`; gravação de chamadas | [PARCIAL] falta `BITRIX_WEBHOOK_URL` | Zapp §3.3, §6.5; `bitrix-api/index.ts:6-14,120` |
| Hello V3 | `bitrix-api` + fila `crm_sync_queue` (cron `sync-crm-queue`, 5 min) | escreve | `telephony.externalcall.register/finish` (cria lead/contato se o número for novo); `crm.lead.add/update` | [CONSTRUÍDO] — é a única saída de dados do Hello; remoção prevista na onda 4 (HE-04) | Hello §6, §8 item 4; `useMultiChannelCall.ts:205-238,299` |
| Hello V3 | `bitrix-api` (`useBitrixSync`, `useBitrix`) | lê | Importa contatos, usuários e departamentos (`bitrix_users`, `bitrix_departments`) | [CONSTRUÍDO] | Hello §5, §6; `useBitrix.ts:150-215` |
| Fuxico V2 | `bitrix24-sync` | lê e escreve | `crm.contact.list/add`, `crm.deal.add`, `crm.activity.add` ("e-mail aberto" na linha do tempo do contato) | [CONSTRUÍDO, SEM TESTE] pela aba Bitrix; disparo automático NÃO VERIFICADO; remoção prevista (FU-02) | Fuxico §6, §8 item 3 |
| Promo Design V2 | `_shared/bitrix.ts` (cliente com circuit breaker) | escreve | — (só o dispatcher legado usa) | [PARCIAL] — só o dispatcher legado usa, e ele está desligado | Design §3.2, §6.2 |
| Promo Design V2 (fora do repo, VPS) | n8n "Artes - Fechamento Concluído → Bitrix24", "Artes - Notificar Bitrix24 Novo Pedido" (`/artes-novo-pedido`, **sem auth**), "Sincronizar Data Limite de Despacho", "Adicionar Tiragem" + app `fechamento-artes` (`artes.fechamentos`, 373 linhas) | escreve | SPA 1118 Fechamento O.S. e demais SPAs com data de despacho | dossiê diz "ainda em uso" (§9), mas também "NÃO VERIFICADO se o `fechamento-artes` segue ativo hoje" (§10) | Design §6.2, §7.1, §9, §10 |
| Promo Supply V2 | `process-outbox` alvo `bitrix` | escreve | — | [A CONSTRUIR] — alvo declarado, sem implementação | Supply §3.3, §6 |
| Promo Supply V2 (processo humano) | comprovante de pagamento postado "no grupo Bitrix" | escreve (manual) | chat do grupo | — processo manual, fora do sistema | Supply §9 |
| Fast Gravações V2 | `bitrix24-sync` — pull (`crm.deal.list` → ordens `BTX-<id>`) | lê | negócios do CRM | [PARCIAL] — sem chaves `BITRIX24_*`, token OAuth vazio; ~500 registros antigos | Fast §6 #3 (`bitrix24-sync/index.ts:410-466,601-613`) |
| Fast Gravações V2 | `bitrix24-sync` — push a cada mudança de status (`crm.deal.update`: etapa, qtd produzida, perdas, data) | escreve | negócios do CRM | [DEFEITO] — tenta em toda mudança e falha em silêncio (sem chaves) | Fast §4.1, §6 #3 (`jobsService.ts:283-296`) |
| Estoki V2 | `src/config/bitrix24-client.ts` (`listMotoristas`, `marcarACaminho`, `listRecebimentos`) | lê (e `marcarACaminho`) | SPA 1690 Lalamove e SPA 1502 Expedição | [PARCIAL] — sem consumidor no código; variáveis `VITE_BITRIX24` removidas | Estoki §6.1 (`src/config/index.ts:47`; `environment.ts:25-26`) |
| Loggi Flow V2 | `bitrix24-integration` (`sync_deals`, webhook de etapa, atividade de alerta) + tela `/bitrix24` | lê e escreve | SPAs 1186 "Gestão Compras" (vira coletas), 1234 "Entregas Log" (vira entregas), 1050 (ocorrências); cria atividade de alerta | [PARCIAL] → descomissionar (decisão 28/11); o webhook exige login, então o Bitrix não consegue chamar | Loggi §6.3 (`bitrix24-integration/index.ts:55,101-118,444-528,753-776`) |
| Lalamove V2 | `bitrix24-sync` (`crm.deal.update` + `crm.activity.add`), `bitrix24-process-queue`, `bitrix24-oauth-callback`, `rotate-tokens` | escreve (e OAuth) | **deals** (não o SPA 1690 que a operação usa — bug B21) | [PARCIAL]: sem credenciais; fila sem cron | Lalamove §6.2 (`bitrix24-sync/index.ts:288-330`) |
| Lalamove V2 (n8n no repo, f00–f04) | fluxos F01–F04 | lê e escreve | SPA 1690 (`crm.item.update`, campos `ufCrm276_*`) | [PARCIAL] no repo (nomes de evento inventados) | Lalamove §6.2 |
| Operação real (n8n fora do repo) | 8 fluxos "Lalamove LOG" | lê e escreve | SPA 1690; robô «Pedido Coletado» `DT1690_730:UC_ZD81JM` cria item no SPA 1502 "Expedição \| Entradas" (entrega na Promo) ou 1506 Saídas (C9, v1.6) | [CONSTRUÍDO] fora do repo; conteúdo atual NÃO VERIFICADO | Lalamove §6.2, §7, §9 |
| Promo Finance V2 | `bitrix24-sync`, `bitrix24-webhook` | lê e escreve | SPA de destino NÃO VERIFICADO | [PARCIAL]: tabelas `bitrix_*` vazias (banco em implantação) | Finance §3.3, §6 |
| Promo Finance V2 | `sincronizar-anomalia-bitrix24`, `log-sped-bitrix24`, `sync-profile-to-bitrix` | escreve | anomalias, registro de SPED, perfil de usuário | [PARCIAL] | Finance §3.3 |
| Tributus (no Finance) | `enviar-bitrix24-tributario` | escreve | dado tributário — NÃO VERIFICADO o quê | NÃO VERIFICADO | Tributus §5; Finance §3.3 |
| Departamento Pessoal V3 | `sincronizar-bitrix` (`department.get`, `user.get`, `WORK_POSITION`) | lê | departamentos, usuários, cargo em texto | [CONSTRUÍDO, SEM TESTE] — código publicado; tabelas de configuração e de log vazias | DP V3 §3.5-E; `supabase/functions/sincronizar-bitrix/index.ts:12,126,158,190,233` |
| Departamento Pessoal V3 | Campos `colaboradores.bitrix_id`, `bitrix_sync_status`, `timeman_*` | — | resquício de plano n8n → Bitrix Timeman | [PARCIAL] — campos sem leitor (resto de um plano n8n → Bitrix Timeman) | DP V3 §3.3, §9 |
| Sentinela V2 | V1: workflow n8n com bot do Bitrix24 | escreve | mensagem com link do PDF diário para os gestores | [CONSTRUÍDO] em fev/2026; hoje NÃO VERIFICADO | Sentinela §6, §9 |
| Task Gifts V2 | `bitrix24-webhook`, `bitrix24-oauth`, `bitrix24-api` | — | — | — removidas no PR #54; nenhuma ponte ativa. Restam tabelas `bitrix24_*` vazias, `createBitrixTaskScore` e `VITE_BITRIX_WEBHOOK_URL` no `.env.example` sem leitor | Task Gifts §3.5, §6.1, §8.9 |
| Fator X V2 | `bitrix24-webhook` | lê (recebe eventos) | Negócios, contatos, leads → `crm_*` e roteamento a agente | [PARCIAL] — recebe e grava o registro "casca" em `crm_*` e segue para o roteamento ao agente (`bitrix24-webhook/index.ts:319-345`); quando o domínio do Bitrix não está em `workspace_secrets`, só registra no log (`:302-317`). A hidratação pelo REST não funciona (ver `crm-bitrix-sync`, linha seguinte) | Fator_X_V2 §3.5, §6.1; `bitrix24-webhook/index.ts:302-345` |
| Fator X V2 | `crm-bitrix-sync` | lê (REST) | Carga inicial e hidratação de registros "casca" | [DEFEITO] (OAuth com 4 falhas, sem refresh) | Fator_X_V2 §3.1; `crm-bitrix-sync/index.ts:1-16,70-83` |
| Fator X V2 | `bitrix24-oauth` | — | Conectar conta | [DEFEITO] | Fator_X_V2 §3.5, §8.1 |
| Fator X V2 | `bitrix24-api` (preset `connectorPresets.ts:4`) | escreve | Criar negócio, contato, tarefa | [PARCIAL] (conector pronto) | Fator_X_V2 §6.2 |
| Brindes Sicoob V2 | `sync-quote-bitrix` (via n8n `N8N_QUOTE_WEBHOOK_URL`) | escreve | Negócio (deal) com produtos do orçamento; vendedor por mapa e-mail → ID | [PARCIAL] — sem chamador desde 28/11/2026; código ainda existe | Brindes_Sicoob_V2 §6, §8.5; `sync-quote-bitrix/index.ts:10-19` |
| Brindes Sicoob V2 | `bitrix-sync` | lê | Empresas/deals | [PARCIAL] — sem chamador; remoção prevista (§8.5 do dossiê) | Brindes_Sicoob_V2 §3.9, §6 |
| Brindes Sicoob V2 | `quote-sync` | escreve | CRM externo/n8n/SalesPro | — desativada de propósito (responde 410) | Brindes_Sicoob_V2 §3.9; `quote-sync/index.ts:12-16` |
| Brindes Sicoob V2 | Tabelas `bitrix_clients`, `bitrix_deals`, `bitrix_sync_logs` e colunas `bitrix_*` em `quotes` | — | — | — tabelas vazias; remoção depende do dono (passos 2–11) | Brindes_Sicoob_V2 §3.10, §8.5 |
| Promo Hub (monorepo A) | `bitrix24-integration`, `bitrix24-oauth`, `bitrix24-sync` | lê/escreve | OAuth/sync | — fora de uso (sem repositório ativo) | Promo_Hub §3, §6 |
| Banco antigo de RH `gestao_time_promo` (fora dos repositórios) | `publish-ponto-bitrix` (gatilho a cada batida) e `sync-ponto-bitrix`, alimentados pelo robô `sync_ponto.py` (AtecSoft, unidade de RV) | escreve | Batidas no Bitrix Timeman | Se ainda roda: NÃO VERIFICADO (último registro mar/2026); substituto: coletor do DP V3 (`ingest-ponto-rep`) | `CONTROLE DE PONTO - SUPABASE + BITRIX24/PROJETO.md:13,31-32,49,71`; `LOVABLE_DOC_gestao_time_promo.md:773-774` (COB-C5 C5-CL-04) |

**Pontes Lux → Bitrix que não devem ser construídas (v1.2):** os estudos de mar/2026 previam mais pontes Lux → Bitrix (Lusha: prospecção, empresas parecidas, sinais de compra; PhantomBuster ↔ n8n ↔ Bitrix; monitor de créditos por n8n). Não construir: o destino é o Singu (DD-46) (`LUSHA_API_ENCICLOPEDIA_DEFINITIVA.md`; `PHANTOMBUSTER_UNIFICADO.md` §9.1 · COB-C4 L01).

**Sem ponte com o Bitrix (segundo os dossiês):** Brindes Web V1, Cérebro / Ideias / hermes-promo, Match, Multiplixe V2, People Hub V2 e My Place V2, Promo Brindes Premium V1, Promo Brindes V1, Sales Machine V1, Sentinela V2, Visão V2. Também sem ponte: Promo Supply V2 (só um alvo `bitrix` declarado, sem implementação), Estoki V2 (cliente no código, sem consumidor) e Task Gifts V2 (pontes removidas no PR #54).

---

## 5. Envios de WhatsApp, e-mail, SMS, voz e avisos que saem por fora do Zapp Web V2

**Em uma frase:** a regra do dono é que toda mensagem saia pelo Zapp, mas hoje cada sistema tem o próprio caminho para mandar WhatsApp, e-mail ou SMS, porque o Zapp ainda não recebe pedidos de envio de outros sistemas.

**Regra do dono (06/12):** toda comunicação, interna ou com cliente, humana ou automática, passa pelo Zapp Web V2. Cada pedido de envio ao Zapp traz o tipo da mensagem (transacional, marketing ou interna), decidido pelo sistema que pede; o canal vem do cadastro do contato no Singu; se a entrega falhar, o Zapp devolve o motivo (número inválido, bloqueado, sem WhatsApp) ao sistema de origem, que tenta outro canal. Disparo em massa de WhatsApp: só pelo Multiplix (Zapp); o Champions fica só com e-mail em massa. [A CONSTRUIR] (plano ZA-01/02/04/07/08/19 · COB-C5 C5-E3-02). E-mail com o domínio da empresa só depois de SPF/DKIM do serviço (ver §2.1, linha Resend; COB-C6 C6-D-17).

**Mensagens-modelo por departamento (desenho do dono):** Compras, Logística, Financeiro e Comercial já usavam modelos: comprovante de pagamento ao fornecedor, O.S. para gravadora e fabricante, cotações, aviso de entrega, NF de faturamento, acompanhamento de proposta. Quem dispara é o sistema do passo (Supply, Loggi, Finance, Champions), sempre por dentro do Zapp; o comprovante ao fornecedor sai do Compras, pelo Zapp (DD-43). **[A CONSTRUIR]**: a validação não achou esse catálogo nos sistemas (`000 - Gestão de Atividades - Cadastros - Modelos\` · COB-C2 C2-01).

**SMS (Comtele):** só estudo de mar/2026 — gatilho por Bitrix/n8n, envio a grupo, agendamento, resposta gravada na ficha, status de entrega, alerta de saldo. Sem dono no ecossistema; se adotado, passa pelo Zapp (recomendação — decisão pendente, ver Parte 10.2) e respeita o "PARE". Cuidado: duas rotas "listar" da API criam registros. [A CONSTRUIR] (`Comtele_API_Analise_Completa.md` §9 · COB-C6 C6-A-12).

**Hoje o Zapp não tem como receber pedidos de envio de outros sistemas:**
- O gateway de mensagens está [A CONSTRUIR] (plano de 102 etapas). Hoje o Zapp só aceita pedidos de uma pessoa logada.
- A `public-api` responde 410 (dossiê Zapp §6.3).

Por isso **cada sistema manda por conta própria**. Pelo menos 9 sistemas têm código para mandar WhatsApp sem o Zapp: Singu,
Champions, Fator X, DP, Sentinela, Visão, Loggi e Match, mais o Lalamove como reserva; o site Promo Brindes V1 tem envio pela API
oficial da Meta pronto e desligado; 4 automações n8n de alerta mandam direto pela Evolution. Somando e-mail, SMS, voz e avisos,
a tabela tem 89 envios em 30 sistemas ou fluxos, mais as 4 automações n8n de alerta (última linha) (V4-09; V1-C-03).

**O que sai de verdade hoje (status [CONSTRUÍDO] nos dossiês), por destinatário:**

| Para quem | Envio que já sai fora do Zapp | Evidência |
|---|---|---|
| Cliente | Loggi: botão "Avisar cliente por WhatsApp" pela Evolution direta ([CONSTRUÍDO, SEM TESTE] em código). O aviso automático a cada mudança de status também está pronto, mas é [PARCIAL] (chave desligada; nenhuma entrega registrada ainda) | Loggi §3.1, §3.2, §6.4 |
| Cliente | Champions: proposta por e-mail (Resend, em código) | Champions §6.6 |
| Cliente | Promo Brindes V1: confirmação de orçamento por e-mail (Resend) | Promo Brindes V1 §6 |
| Cliente | Brindes Sicoob: proposta, aprovação e status por e-mail (Resend) | Brindes Sicoob §3.9 |
| Cliente | Fuxico: e-mail pelo Gmail do vendedor | Fuxico §2 |
| Cliente | Gifts e Design: link `wa.me` e link de aprovação mandados à mão | Gifts §6.6; Design §6.1 |
| Fornecedor | Estoki: e-mail de divergência (Resend) | Estoki §3.3 |
| Fornecedor | Compras: pedido ao fornecedor por grupos de WhatsApp, fora de qualquer sistema | Supply §3.2, §7 |
| Colaborador ou candidato | DP V3: WhatsApp e holerites pela Evolution direta (32 mensagens em 01/12) | DP §3.2, §6.3 |
| Colaborador ou candidato | Match: WhatsApp por uma Evolution própria, mais e-mail (Resend) | Match §3.6, §6 |
| Gestores | Sentinela: 483 WhatsApp e 504 Slack até 11/08/2026 | Sentinela §3.3, §6 |
| Gestores | Brindes Sicoob: 42.985 avisos de aprovação (e-mail/Slack) | Brindes Sicoob §6 |

**Instâncias da Evolution fora do Zapp:**
- `wpp2` (VPS AtomicaBR): Champions, Singu, Zapp V3 legado.
- `PRINCIPAL`: Loggi.
- `lalamove`: Lalamove.
- Instância própria: Match.
- URL por empresa: DP V3.
- Padrão Evolution: Visão, Finance.

Se alguma é o mesmo número do Zapp V2: NÃO VERIFICADO (dossiê Zapp §6.4, §10).

**Lista completa:**

| Sistema | Canal | Por onde sai | Para quem / para quê | Status | Evidência |
|---|---|---|---|---|---|
| Brindes Sicoob V2 | E-mail | Resend (`send-transactional-email`) | Cliente: proposta `quote_sent`, aprovação/recusa, pedido criado, mudança de status | [CONSTRUÍDO, SEM TESTE] no código | Brindes_Sicoob_V2 §3.9, §6 |
| Brindes Sicoob V2 | E-mail / Slack | `sicoob-approval-notifications` (fila, cron 1 min) | Aprovadores Sicoob | [CONSTRUÍDO] (42.985 despachos) | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | WhatsApp | Canal `whatsapp` na fila `dispatch-notification-queue` | Usuários | [PARCIAL]: envio real não encontrado | Brindes_Sicoob_V2 §6, §8.8 |
| Brindes Sicoob V2 | Voz | ElevenLabs (`voice-agent`, `elevenlabs-tts`) | Usuário do portal (agente de voz) | [CONSTRUÍDO] | Brindes_Sicoob_V2 §3.9 |
| Brindes Web V1 | E-mail | `mailto:contato@brindeshub.com.br` no navegador | Contato comercial / contratar plano | [PARCIAL] (não grava nada) | Brindes_Web_V1 §6 |
| Brindes Web V1 | WhatsApp (link) | Link de WhatsApp da própria empresa anunciante | Comprador → anunciante | [CONSTRUÍDO] (só link) | Brindes_Web_V1 §3.1 |
| Departamento Pessoal V3 | WhatsApp | Evolution API direta, URL/chave por empresa (`whatsapp-send`, `distribuir-holerites`) | colaboradores: mensagens e holerites | [CONSTRUÍDO] 32 logs em 01/12 | DP V3 §3.2, §6.3; dossiê Zapp §6.4 (`whatsapp-send/index.ts:9-12,106`) |
| Departamento Pessoal V3 | E-mail | Resend (`enviar-email-admissao`, `alertas-dp`, `enviar-relatorio`) | candidatos e RH: admissão, alertas, relatórios | [PARCIAL] | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Slack | `folha-metrics` | RH/TI: alerta da folha | [PARCIAL] | DP V3 §3.2 |
| Estoki V2 | e-mail | Resend (`alerta-divergencia-fornecedor` → `send-email-alert`; `notification-email`; `relatorios-agendados-enviar`) | fornecedor (divergência, botão manual); relatórios agendados | [CONSTRUÍDO, SEM TESTE] — chave NÃO VERIFICADO | Estoki §3.3, §6.2 |
| Estoki V2 | WhatsApp / SMS | edges `send-whatsapp`, `notification-whatsapp`, `send-sms`, `notification-sms` (stubs; não usam Evolution/Zapp) | — | [PARCIAL] — não publicadas / stubs | Estoki §3.9, §6.2 |
| Estoki V2 | Slack | `notify-slack` (webhook) | avisos internos | [PARCIAL] — não publicada | Estoki §3.9 |
| Fast Gravações V2 | e-mail | Resend (`cron-alert-email`, `send-email-report`, `send-tpm-email`, `send-loss-risk-alert`) | alertas de rotina, relatórios, manutenção, risco de perda | [PARCIAL] — sem `RESEND_API_KEY` | Fast §3.2, §6 #13 |
| Fast Gravações V2 | WhatsApp / SMS | Twilio (só variável de ambiente) | avisos de manutenção | [CONSTRUÍDO, SEM TESTE] — só a variável de ambiente; canal simulado | Fast §6 #15 |
| Fator X V2 | WhatsApp | `whatsapp-outbound` / `whatsapp-router` (Meta Cloud API / Twilio; autorresposta OpenClaw) | Cliente: respostas automáticas de agente | [PARCIAL] | Fator_X_V2 §3.5, §6.2, §8.2 |
| Fator X V2 | WhatsApp | `whatsappOutboundService` com 4 provedores (Twilio/Meta/Z-API/Evolution) | Agentes de IA | NÃO VERIFICADO no dossiê do Fator X (citado pelo do Zapp) | Zapp_Web_V2 §(tabela de envios, "Fator X V2") |
| Fator X V2 | E-mail / WhatsApp / Slack | `crm-cadence-runner` (passos de cadência) | Contatos do CRM próprio (prospecção) | [PARCIAL] | Fator_X_V2 §3.3, §3.5 |
| Fator X V2 | E-mail | `sendEmail()` — "retorna sucesso sem entregar" | — | [A CONSTRUIR] | Fator_X_V2 §6.2 |
| Fator X V2 | Slack | `slack-alert-dispatcher`, `slack-agent-notify` | Alertas internos | [PARCIAL] (sem chamador) | Fator_X_V2 §6.2 |
| Fator X V2 | Voz | `voice-synthesize`, `text-to-speech`, `voice-session` | Agentes de voz | não informado no dossiê (destinatário) | Fator_X_V2 §3.5 |
| Fuxico V2 | E-mail | Gmail do próprio vendedor (a extensão só insere pixel e links) | Propostas e follow-ups ao cliente | [CONSTRUÍDO] | Fuxico §2, §3.4 |
| Fuxico V2 | E-mail | Resend (`process-scheduled-reports`) | Relatórios agendados aos usuários | [CONSTRUÍDO] | Fuxico §3.3 |
| Fuxico V2 | Slack / Teams / push | webhook, Web Push | Alertas de abertura ao vendedor | [CONSTRUÍDO, SEM TESTE] (Teams NÃO VERIFICADO) | Fuxico §6 |
| Hello V3 | Voz | Tronco SIP direto do navegador (`jssip`) | Ligações com clientes | [CONSTRUÍDO, SEM TESTE] código; operadora atual NÃO VERIFICADA | Hello §6 |
| Hello V3 | E-mail | Resend (`notify-blocked-ip`, `notify-new-device`) | Alertas de segurança aos usuários | [CONSTRUÍDO] | Hello §6 |
| Hello V3 | WhatsApp (ligação) | Wavoip | Ligação por WhatsApp | [PARCIAL] fachada, não envia nada de verdade | Hello §3.2 |
| Lalamove V2 | WhatsApp | Evolution direta, instância padrão `lalamove` (reserva quando o canal Zapp está ausente) | motorista, fornecedor, contato de coleta/entrega: confirmação, aproximação, chegada | [PARCIAL]: nada sai em produção (sem segredos, `shadow_mode=true`) | Lalamove §3.7, §6.2; Zapp §6.4 (`send-notification/index.ts:1270-1337`) |
| Lalamove V2 | E-mail | Resend (`send-notification`, `new-device-alert`) | equipe: alertas, novo dispositivo | [PARCIAL]: sem segredo | Lalamove §6.1 |
| Lalamove V2 | SMS | Comtele/Zenvia/Twilio | reserva do WhatsApp | [PARCIAL]: `sms_provider='none'` | Lalamove §6.1 |
| Lalamove V2 | Slack | `send-notification` | equipe: alertas | [PARCIAL]: sem segredo | Lalamove §6.1 |
| Lalamove V2 (n8n) | Bitrix/n8n | `send-notification` canais Bitrix24 e n8n | NÃO VERIFICADO (não informado no dossiê) | [PARCIAL] | Lalamove §3.9 |
| Loggi Flow V2 | WhatsApp | Evolution direta, instância padrão `PRINCIPAL` (`notify-client-status` → `whatsapp-notification` → `evolution-whatsapp`) | cliente: aviso automático a cada mudança de status da entrega; `send_custom` permite texto livre a qualquer número | [PARCIAL] (flag `whatsapp_notifications_enabled`; 401 provável no gatilho; 0 entregas) | Loggi §3.2, §6.4; Zapp §6.4 (`evolution-whatsapp/index.ts:21-25,70-71`) |
| Loggi Flow V2 | WhatsApp | Evolution direta (`evolution-whatsapp`) | transportadoras: pedido de cotação ("Nexus Blast") e leitura da resposta por IA | [PARCIAL] | Loggi §3.1, §6.1 |
| Loggi Flow V2 | WhatsApp | Evolution direta | cliente: botão "Avisar cliente por WhatsApp" em Envios | [CONSTRUÍDO, SEM TESTE] no código | Loggi §3.1 (`AvisarClienteWhatsApp.tsx`) |
| Loggi Flow V2 | E-mail | Resend (`resend-email`, `scheduled-reports`) | equipe: relatórios agendados, alertas de segurança, digest | [CONSTRUÍDO] | Loggi §3.2, §6.4 |
| Loggi Flow V2 | E-mail | — | transportadora: "Email Automático Enviado" na cotação | [PARCIAL]: nada é enviado | Loggi §3.1 (`CotacaoMultiCanal.tsx:432-437`) |
| Loggi Flow V2 | Web push | VAPID (`push-send`) | usuários | [PARCIAL] | Loggi §3.2 |
| Match | WhatsApp | `send-whatsapp` → **Evolution API própria do Match** | Candidatos: convites, lembretes, comunicações | [CONSTRUÍDO] | Match §3.6, §6, §8.9 |
| Match | E-mail | `send-email` → Resend | Candidatos | [CONSTRUÍDO] | Match §6 |
| Match | E-mail/WhatsApp (canal não detalhado) | `interview-reminders` | Candidato e entrevistador: lembrete de entrevista | [CONSTRUÍDO, SEM TESTE] no código | Match §3.6 |
| Match | Slack / Teams | Serviço no front, sem edge | Avisos | [PARCIAL] | Match §6 |
| Multiplixe V2 | E-mail | Resend | Interno: alertas de segurança e resumo semanal aos admins | [CONSTRUÍDO, SEM TESTE] código | Multiplixe §3, §6 |
| Multiplixe V2 | Push / Slack | `send-push` (Web Push); `webhook-dispatch` (formato Slack) | Interno: notificações e eventos de aprendizagem | [CONSTRUÍDO, SEM TESTE] código | Multiplixe §3, §6 |
| My Place V2 | Notificação/digest | `notificacoes-digest` (canal não informado no dossiê) | colaboradores | [PARCIAL] | People Hub §3.5, §6 |
| People Hub V2 | E-mail | `send-email` (provedor não informado no dossiê) | usuários | [PARCIAL] | People Hub §3.2, §6 |
| Promo Brindes V1 | E-mail | Resend | Cliente: confirmação com protocolo | [CONSTRUÍDO] | Promo_Brindes_V1 §6 |
| Promo Brindes V1 | E-mail | Resend para `adm01@promobrindes.com.br` (padrão; webhook não configurado) | Time comercial: alerta de orçamento/contato/ajuste | [CONSTRUÍDO] | Promo_Brindes_V1 §6; `api/_lib/commercialTeamAlerts.ts:22-32` |
| Promo Brindes V1 | WhatsApp | WhatsApp Cloud API oficial da Meta (template `confirmacao_orcamento_promo_brindes`) | Cliente: cópia do orçamento | [PARCIAL]: desligado (sem credencial) | Promo_Brindes_V1 §6, §8 |
| Promo Brindes V1 | WhatsApp (link) | `wa.me` com número comercial | Cliente inicia conversa | [CONSTRUÍDO] (só link) | Promo_Brindes_V1 §6; `Layout.tsx:194,288` |
| Promo Champions V2.1 | WhatsApp / SMS | Evolution instância `wpp2` (VPS), Twilio, Meta Cloud ou Z-API, pela credencial do vendedor (`send-multichannel-message`) | Cliente: proposta e mensagens de cadência | [PARCIAL] — 0 credenciais, botão responde "sem credenciais" | Champions §6.5 |
| Promo Champions V2.1 | E-mail | Resend (`send-transactional-email`, `email-bulk-send`) | Cliente: proposta com link do PDF; e-mail em massa; alertas e relatórios internos | [CONSTRUÍDO, SEM TESTE] código | Champions §6.6 |
| Promo Champions V2.1 | Voz | Twilio (click-to-call) + ElevenLabs | Ligações do vendedor ao cliente | [PARCIAL] — 0 gravações | Champions §3.2 |
| Promo Champions V2.1 | SMS (código MFA) | `mfa-sms-code` (provedor não informado no dossiê) | Usuário interno: segundo fator de login | NÃO VERIFICADO | Champions §3.2 |
| Promo Champions V2.1 | Slack | `SLACK_WEBHOOK_URL` | Interno: aviso de venda convertida | [PARCIAL] | Champions §6.8 |
| Promo Design V2 | WhatsApp (manual) | link `wa.me` de compartilhamento no Magic Up | usuário compartilha imagem | [CONSTRUÍDO] (manual) | Design §2 (`DownloadMenu.tsx:85`) |
| Promo Design V2 | qualquer (manual) | designer copia o link de aprovação e envia "por fora" | cliente aprova o mockup | [CONSTRUÍDO] (manual) | Design §6.1 (`MockupEditor.tsx:1068-1110`) |
| Promo Design V2 (processo real via Bitrix/n8n) | WhatsApp / e-mail | n8n a partir do Bitrix (fora do repo) | vendedor envia proposta + mockups ao cliente | processo atual, fora dos repositórios; instância/canal exato NÃO VERIFICADO | Design §7.1 passo 6 |
| Promo Finance V2 | WhatsApp | Evolution direta (`whatsapp-ia-proativo`, régua de cobrança, `whatsapp-webhook` de entrada) | cliente: cobrança e relacionamento por IA. **Alvo (DD-42):** o Finance gera o aviso e o Zapp entrega (§3 evento 45) | [CONSTRUÍDO, SEM TESTE] — régua de cobrança ainda não exercitada (banco em implantação) | Finance §3.2, §6 |
| Promo Finance V2 | E-mail | não informado no dossiê qual provedor (`enviar-alerta-email`, `enviar-digest-conformidade`, régua) | cliente (cobrança) e equipe (alertas, digest) | [PARCIAL] | Finance §3.2, §3.3 |
| Promo Finance V2 | Web push | `send-push-notification` | usuários | NÃO VERIFICADO (não informado no dossiê) | Finance §3.3 |
| Promo Gifts V4 | WhatsApp | Link `wa.me` aberto pelo vendedor (manual), PDF anexado à mão | Cliente: texto da proposta | [CONSTRUÍDO] (manual) | Gifts §6.6, `useQuoteViewData.ts:255-274` |
| Promo Gifts V4 | E-mail | Resend (`send-transactional-email`) | Interno: login, relatórios, digest; proposta ao cliente NÃO VERIFICADO | [CONSTRUÍDO] | Gifts §6.6, §6.7 |
| Promo Hub (monorepo A) | WhatsApp | `evolution-api`, `evolution-webhook` | — | Abandonado | Promo_Hub §3, §6 |
| Promo Lux V2 | E-mail | Gmail / Outlook do usuário por OAuth (`campaign-dispatch`) | Prospects: campanhas outbound | [PARCIAL] — falta conectar as caixas de e-mail (nenhuma conectada ainda) | Lux §3.2, §6.1 |
| Promo Lux V2 | E-mail | `send-scheduled-reports` (provedor não informado no dossiê) | Interno: relatórios agendados | [CONSTRUÍDO] (não informado o uso) | Lux §3.2 |
| Promo Supply V2 | e-mail | Resend | cobrança de cotação ao fornecedor | [PARCIAL] — sem `RESEND_API_KEY`, não sai | Supply §3.2 |
| Promo Supply V2 | WhatsApp | `process-outbox` alvo `whatsapp` (meio não informado no dossiê) | — | [PARCIAL] — outbox vazia, sem produtor | Supply §3.3 |
| Promo Supply V2 | Slack | NÃO VERIFICADO (meio não informado no dossiê) | avisos | [PARCIAL] | Supply §6 |
| Promo Supply V2 (processo humano) | e-mail / WhatsApp / telefone | fora do sistema | pedido ao fornecedor; grupos de WhatsApp de Compras recebem o pedido | — processo manual, fora do sistema | Supply §3.2, §7 |
| Sales Machine V1 | WhatsApp / SMS / e-mail | Singu (`evolution-api` = Evolution direto; `send-sms-campaign`; `sequence-processor`) | Prospects: cadência e broadcast | [PARCIAL] — falta preencher o `singu_id` dos prospects | Sales Machine §6, §8 (ZA-01) |
| Sentinela V2 | WhatsApp | Meta Cloud API ou Evolution API (`send-whatsapp`, env `WHATSAPP_PROVIDER`) | gestores: alerta de violação | [CONSTRUÍDO] 483 mensagens até 11/08/2026 | Sentinela §3.3, §6 |
| Sentinela V2 | Slack | `slack-notify` e afins | gestores: violações, resumo semanal | [CONSTRUÍDO] 504 eventos até 11/08/2026 | Sentinela §6 |
| Sentinela V2 | E-mail | Resend | usuários: reset de senha, novo dispositivo | [PARCIAL] | Sentinela §6 |
| Sentinela V2 | Push | Firebase FCM | celulares: contestação, avisos | [PARCIAL] | Sentinela §6 |
| Singu V2 | WhatsApp | Evolution direta (`evolution-api`, 44 ações; `smart-notify`) — instância `wpp2` | Notificações e envios a contatos; também usado pelo Sales Machine para cadência | [PARCIAL] falta `EVOLUTION_API_KEY` | Singu §3.8, §6.4; Zapp §6.4; Sales Machine §6 |
| Singu V2 | WhatsApp | `evolution-bitrix-connector` (Evolution ↔ Bitrix) | Conversas espelhadas no Bitrix | [PARCIAL] sem chamador | Singu §3.8 |
| Singu V2 | SMS | Twilio (`send-sms-campaign`) | Campanhas de SMS. Recomendação: SMS sai pelo Zapp e entra no histórico do contato no Singu (DD-45; decisão pendente — ver Parte 10.2) | [PARCIAL] o insert falha | Singu §3.6, §6.4 |
| Singu V2 | E-mail | Resend (`send-transactional-email`, `sequence-processor`, `send-survey`) | E-mail transacional, sequências, NPS | [PARCIAL] sem disparo de campanha | Singu §3.6, §6.2 |
| Singu V2 | Voz | ElevenLabs (`elevenlabs-tts`, `voice-agent`) | Voz/TTS | [CONSTRUÍDO, SEM TESTE] código; segredo NÃO VERIFICADO | Singu §3.8, §6.4 |
| Singu V2 | Push | Web Push (`send-push-notification`) | Usuários | [PARCIAL] VAPID ausente | Singu §3.8 |
| Task Gifts V2 | E-mail | Resend (`detect-new-device`) | colaborador: aviso de novo aparelho | [PARCIAL] | Task Gifts §3.5, §6.2 |
| Task Gifts V2 | Push | Web Push (VAPID) | colaboradores: campanhas, segurança | [CONSTRUÍDO, SEM TESTE] — nenhum aparelho inscrito ainda | Task Gifts §6.2 |
| Task Gifts V2 | Slack | `dispatch-critical-alert`, `security-weekly-digest` | admin/TI: alertas | [PARCIAL] opcional | Task Gifts §6.2 |
| Tributus (no Finance) | E-mail | `enviar-relatorios-tributarios-agendados` (provedor não informado no dossiê) | relatórios tributários agendados | NÃO VERIFICADO | Tributus §4 |
| Visão V2 | WhatsApp | POST `{WHATSAPP_API_URL}/message/sendText/{instance}` (padrão Evolution, direto) | gestores: alertas | [A CONSTRUIR] sem credencial | Visão §6 Saídas; `send-alert-notification/index.ts:226-243` |
| Visão V2 | E-mail | Resend | gestores: alertas e manutenção | [PARCIAL] sem credencial | Visão §6 Saídas |
| Visão V2 | Telegram | Bot API (`send-telegram`, `telegram-bot`) | gestores: alertas, relatório de jornada | [PARCIAL] sem credencial | Visão §3.2, §6 Saídas |
| Zapp Web V3 (legado) | WhatsApp | Evolution v2/Baileys + RabbitMQ (AtomicaBR, instância `wpp2`) | Clientes (outra linha do Zapp, ainda no ar) | NÃO VERIFICADO se atende o mesmo número e se tem usuários (ficha curta na Parte 6, §9) | Zapp §10, §11 |
| hermes-promo | Slack | Bot Hermes | Interno (infraestrutura) | NÃO VERIFICADO (não informado no dossiê) | hermes-promo (`README.md:1-30`) |
| n8n da VPS (4 automações de alerta, fora dos repositórios) | WhatsApp | Evolution direta: "QR Alert — wpp2", "QA Imagens → WhatsApp Alert v2", "zapp-health-guard → WhatsApp Alert", "Infra Health Guard → WhatsApp Alert v2" | Interno: alertas de conexão, imagens e saúde do Zapp e da infraestrutura | [CONSTRUÍDO] fora do repo | V4-09 (leitura do n8n, 06/12) |

---

*Fontes: dossiês em `sistemas/` (um por sistema), `anexos/BITRIX24-LINHA-DO-TEMPO.md` e as validações V1 a V6 de 06/12 (`fontes/V1-COMERCIAL.md` a `V6-SERVIDOR-BITRIX.md`). Cada linha cita a seção, o arquivo ou o achado de origem.*
