# MUDANCAS-E4 — Partes 6, 7 e 9 (manual 1.1)

Editor: E4 · data: 06/12/2026 · capítulos: `capitulos/A-CATALOGO-DE-SISTEMAS.md` (Parte 6), `capitulos/B-MATRIZ-DE-INTEGRACOES.md`
(Parte 7), `capitulos/09-ESTADO-REAL-E-PLANO.md` (Parte 9). Conferências só leitura: `gh pr view` (Champions #1079, Finance #770
e outras citadas nas fatias), `git status`/`git log` dos clones, grep em `Promo_Supply_V2`, `Promo_Design_V2`, `Hello_V3`. Nenhum
valor de segredo foi copiado.

## Premissas para os outros editores
1. Frases únicas de integrações e de WhatsApp fora do Zapp: copiadas da MUDANCAS-E1 (Premissas 2 e 3), iguais nas Partes 7 (Resumo 1
   e 7, §5) e 9 (9.1, C3).
2. Contagens unificadas: jornada com **46 passos** = 37 [PARCIAL], 7 [A CONSTRUIR], 2 [DEFEITO] (P10, P44), lidos da tabela-resumo
   da Parte 3 já editada; malha de 39 eventos = 1 [CONSTRUÍDO] / 1 [CONSTRUÍDO, SEM TESTE] / 14 [PARCIAL] / 1 [DEFEITO] / 22
   [A CONSTRUIR]; 38 setas no mapa-alvo (V3 I-06). A Parte 1 deve usar os mesmos números.
3. Sentinela: a PR #547 (06/12, `dc0f25a79`) corrigiu as cópias de DP e Gifts; a do Singu continua [DEFEITO]
   (`sync-fonte-externa/index.ts:142-146`).
4. XBZ: **há alarme**. O vigia `xbz_sync_watchdog` abriu um alerta em 04/12 18:15 UTC (reconferido pela fatia A2 no banco do
   Supply, só leitura). O "sem alarme" da V2 está errado. Se o alerta chega a alguém: NÃO VERIFICADO.
5. Hello: o código grava no Bitrix (lead e registro de ligação: `Hello_V3/supabase/functions/bitrix-api/index.ts:139,149`;
   `useMultiChannelCall.ts:208`). A frase "o Hello só lê" da V3 C-03 vale só para contatos.
6. Regras novas do dono (06/12/2026) aplicadas:
   - **Quantidades (vendidas × a comprar, +2%/+3%):**
     - Supply [A CONSTRUIR]: só uma quantidade por item (`receive-os-sync/mapping.ts:31,139-154`).
     - Design [PARCIAL]: `qtd_compra`/`qtd_liberada` em texto livre (`20260317181517_…sql:25,31-32`; `use-service-orders.ts:294`); o envio ao Fast leva só `quantity` (`fast_gravacoes.ts:44`).
     - Supply `tipo_produto` chama "fabricado" de "liso" (`20260517123005_…sql:3,26`), o que não bate com os termos do dono.
   - **FTPT:** acrescentei linhas nas fichas Gifts, Design e Fast e as setas `ftpt.*`, `os.aceita`/`os.devolvida`, `receita.aprovada` e `ftpt.ajuste_proposto` na Parte 7 §1, todas [A CONSTRUIR]. Também entrou na Onda 3 (9.4).

## Mudanças — Parte 7 (B-MATRIZ-DE-INTEGRACOES.md)

| Trecho | Antes → depois (1 linha) | Achado de origem |
|---|---|---|
| Troca mecânica | [REAL]→[CONSTRUÍDO] 113 / [CONSTRUÍDO, SEM TESTE] 48; [PLANEJADO]→[A CONSTRUIR] 114; [QUEBRADA]→[DEFEITO] 17; Dnn→plano-Dnn 19; "[D13…]"→"plano de desligamento do Bitrix" | BRIEF regras 1–2 |
| Cabeçalho | "Nenhum banco… foi consultado" → conferido contra V1–V6 e PRs; critério de implantação | BRIEF |
| Resumo 1 | "só uma funciona nas duas pontas… crédito" → frase única E1 (crédito [PARCIAL]: ida exercitada em teste 160, volta nunca testada) | V1 D-01; V2-OP-01; V3 C-01 |
| Resumo 2 | "quebrada" → [DEFEITO] com `quote-sync-promo-champions/index.ts:16` + PRs #1079/#770 em andamento | V1; `gh pr view` |
| Resumo 5 | Design→Fast [CONSTRUÍDO] → [PARCIAL] exercitado 24/11; Supply desligado de propósito | V2-OP-02, V2-OP-12 |
| Resumo 6 | "10 repositórios; Hello escreve" → 12 sistemas; gravação diária NÃO VERIFICADO | V3 C-03 |
| Resumo 7 | "30 sistemas ou fluxos" → frase única E1 (9 sistemas + site desligado + 4 n8n) + 89 envios | V4-09; V1 C-03 |
| Resumo 8 | "2 existem, 15 metade, 22 não" → contagem nas 5 marcas | BRIEF; V3 M-03 |
| Resumo 9 (novo) | chaves de administrador entre sistemas | V4-02, V4-03, V1 C-01 |
| Como ler | legenda antiga de status → 5 marcas + numeração DD/plano-D/RN | BRIEF |
| Aberturas §1–§5 | + 1 frase em linguagem de negócio no início de cada seção | pedido do coordenador |
| §1 Sicoob→Singu | "Nenhuma escrita" → [DEFEITO]: grava/altera/apaga no Singu (admin/dev) | V1 C-01 |
| §1 DP→Sentinela, Gifts→Sentinela | → [PARCIAL] cópia 06/12 com chave admin, falta agendamento | V4-03; fatia A3 |
| §1 Singu→Sentinela | → [DEFEITO] colunas inexistentes, sem paginação, `:142-146` | V4-03; fatia A3 |
| §1 Fator X→Gifts/Singu | → [DEFEITO] DataHub edita/cria/apaga sem papel; gravação real NÃO VERIFICADO | V4-01 |
| §1 Fuxico→Champions/Supply | plano-D8 aposentar → DD-03 substitui plano-D8/FU-01 | V3 C-04; V5-45 |
| §1 Loggi→Lalamove; Supply→Finance | + decidido pelo dono 25–26/11 (plano-D2, plano-D1); gatilho que paga sozinho | V5-01; V2 |
| §1 Estoki→Finance | + RN-21 saldo só após triagem | V5-04 |
| §1 crédito ida / volta | → [CONSTRUÍDO] exercitado em teste (160) / [CONSTRUÍDO, SEM TESTE] (0 decididas) | V1 D-01; V2-OP-01 |
| §1 pedido.formalizado→Finance | + PRs #1079/#770 OPEN sem conflito; falta coluna `origem` | V1 D-04; V2-OP-16 |
| §1 Champions→Supply | + causa (sem valor, prazo, vendedor); alçada provisória | V2-OP-11; V2-OP-04 |
| §1 Champions→Singu | → [PARCIAL]: `registrar_pedido_erp` pronto, sem chamador | V1 A-01 |
| §1 Champions→Zapp | + envio hoje por `send-multichannel-message` | V1 D-11 |
| §1 Design→Fast | [CONSTRUÍDO] → [PARCIAL] (arte em `art_asset_id`, prioridade fixa) | V2-OP-12 |
| §1 Design→Supply | "pontas divergem" → desligado de propósito 03/12 (PND-10), depende da DD-11 | V2-OP-02, V2-OP-03 |
| §1 Singu→Champions | + casa por e-mail e depois telefone (`…:140-165`) | V1 A-08, D-09; V4-06 |
| §1 Singu→Gifts | + a ponte guarda chave admin do Singu e permite escrita | V4-02; V1 D-07 |
| §1 Singu→todos | + Singu e DP sem outbox nem API de leitura | V4-14 |
| §1 Zapp→Fator X | + banco antigo `rhqfnvvjdwvnulxybmrk` | V3 C-12; V4-01 |
| §1 Zapp→Singu | "encerramento quebrado" → [PARCIAL]; os segredos liberam só as 474 antigas | V1 B-01, B-03, B-04 |
| §1 "Não existe/Nenhuma/Inexistente" (12 linhas) | → "— não existe (nem no plano)" ou [A CONSTRUIR] | BRIEF |
| §1 observações | + atalho de aprovação por link (Gifts/Sicoob) e 3º lugar decidindo vendedor | V1 D-03, C-02, D-05 |
| §1 FTPT (4 linhas novas) | `ftpt.*` Gifts→Design/Fast; `os.aceita`/`os.devolvida`, `receita.aprovada`, `ftpt.ajuste_proposto` [A CONSTRUIR] | regra do dono 06/12 (anexo FICHA-TECNICA) |
| §2.1 Evolution | + 4 automações n8n de alerta | V4-09 |
| §2.1 Bling | Finance [PARCIAL] → [CONSTRUÍDO, SEM TESTE], NF desligada (`NovaNFeForm.tsx:219,477`) | V2-OP-05; fatia A3 |
| §2.1/§2.2 Asaas | "sandbox" → API de produção atrás da chave, nunca configurada [CONSTRUÍDO, SEM TESTE] | V2; fatia A3 |
| §2.1/§2.2 XBZ | [REAL, parado] → [PARCIAL] exercitado (217 pedidos), sincronia parada, vigia abriu alerta | V2; fatia A2 |
| §2.1 Rodonaves; §2.2 Loggi transportadoras | + n8n "Cotação Automatica LOG" cota Jamef/Braspress/Total | V6 C-04 |
| §2.1/§2.2 Lalamove API | "nunca operou" → [CONSTRUÍDO] exercitado (50 pedidos, 8 concluídos) | V2 |
| §2.1 IA | + contagem 126/216, Supply e Visão 7 cada, atalho 105 funções | V4-08 |
| §2.1 n8n | + segurança: webhook do Bitrix aberto 8/8 (4 códigos), senhas, webhooks sem autenticação | V6 C-01, C-02 |
| §2.1 Resend | heurística errada → [CONSTRUÍDO] e Champions [CONSTRUÍDO, SEM TESTE] | correção da troca mecânica |
| §2.2 "Ver seção B / ver B" (Fast, Design) | → "Ver Parte 7 §4 e Parte 8.4" | V3 E-06 |
| §2.2 status sem marca (Estoki/Bling, Fast/Twilio, Hello/Sonax, OmniRoute, Match, Supply Web Push, hermes, People Hub, Sentinela V1, SEFAZ) | → marca ou "— não existe"/NÃO VERIFICADO; SEFAZ: "simulador" → desligada | BRIEF; V2-OP-05 |
| §2.2 Visão Evolution | [A CONSTRUIR] → [CONSTRUÍDO, SEM TESTE] falta credencial | fatia A3 |
| §2.2 Painel Financeiro | + aponta para a ficha curta da Parte 6 §9 | V3 |
| §3 legenda e coluna | sim/parcial/não → 5 marcas; evento 4 [DEFEITO], 10 [CONSTRUÍDO], 11 [CONSTRUÍDO, SEM TESTE] | BRIEF; V1 D-01 |
| §3 eventos 9, 13, 26, 35, 39 | + PRs/`registrar_pedido_erp`; Fast [PARCIAL]; NF desligada; sem "quebrado"; Sentinela copia DP | V1; V2; V4-03 |
| §3 contagem e leitura | recontada; + Singu e DP sem fila | V4-14 |
| §4 contexto | 10 repositórios → 12 sistemas; Hello grava (código) | V3 C-03; `Hello_V3/.../bitrix-api/index.ts:139,149` |
| §4 "script a cada 2 s" | → não aparece na conferência ao vivo (75 alterados em 06/11) | V3 S-05 |
| §4 GIFTS-STORE | + cria cartão na SPA 2272 e apaga os anteriores; modo teste | V6 C-06 |
| §4 status sem marca (Supply, Estoki, DP, Task, Sicoob, Promo Hub, Lux, Finance, Sentinela, Fator X) | "morto/nunca/resquício/abandonado" → marcas neutras | BRIEF |
| §5 abertura | 102 etapas "0 feitas" → [A CONSTRUIR]; frase única WhatsApp; + linha das 4 automações n8n | V4-09; E1 premissa 3 |
| §5 status (Loggi, Fast, Finance régua, Lux, Sales Machine, Task Gifts, Design, Supply, Zapp V3, hermes) | "0 entregas/0 uso/nenhum envio real/0 aparelhos/falso" → neutro; Zapp V3 → ficha | BRIEF; V3 |
| Rodapé | `sistemas/BITRIX24-LINHA-DO-TEMPO.md` → `anexos/…` + validações V1–V6 | V3 E-03 |

## Mudanças — Parte 9 (09-ESTADO-REAL-E-PLANO.md)

| Trecho | Antes → depois (1 linha) | Achado de origem |
|---|---|---|
| Topo (novo) | critério de implantação + 5 marcas | BRIEF |
| 9.1 | "45 etapas… ~120 análises em produção… 2/15/22" → frase única E1; 46 passos; 38 setas; malha em 5 marcas; PRs #1079/#770 | V3 C-01, I-01, I-06; V1 D-01 |
| 9.2 | colunas [REAL]/[PARCIAL]/[PLANEJADO] → 5 marcas por passo (alinhado à Parte 3); P14/P16 saem de "real"; P10 e P44 [DEFEITO] com arquivo:linha; total 0/0/37/7/2; + placar das 12 conexões | BRIEF; V3 M-03; Parte 3 |
| 9.3 coluna nova "Estado hoje" | C1–C12 com marca | BRIEF |
| 9.3 C2 | `:81` → `:140-165` e-mail depois telefone; id do Singu descartado | V4-06 |
| 9.3 C3 | "8 sistemas" → frase única (9 + site + 4 n8n); Zapp só aceita pessoa logada | V4-09; V1 D-11 |
| 9.3 C4–C9 | "dossiê…" → evidência exata | V2-OP-19 |
| 9.3 C5 | + Design→Supply desligado, arte em `art_asset_id`, regra de quantidades do dono | V2-OP-02, V2-OP-12; regra 06/12 |
| 9.3 C6 | + Supply paga sozinho pelo gatilho, contra o plano-D1 | V2; V5-01 |
| 9.3 C8 | + RN-21 | V5-04 |
| 9.3 C9 | + NF desligada `NovaNFeForm.tsx:219,477` | V2-OP-05 |
| 9.3 C10 | + modelo pronto `webhook_outbox` | V1 D-14 |
| 9.3 C11 | "`registrar_pedido_erp` quebrado" → pronto, sem chamador [PARCIAL] | V1 A-01, A-05 |
| 9.3 C12 | "nenhum guarda dp_colaborador_id" → Sentinela copia o DP desde 06/12; DP sem fila | V4-03, V4-14 |
| 9.4 espinha | + Singu e DP sem fila/API antes da espinha | V4-14 |
| 9.4 Onda 0 (nova) | arquivar só `clients`; **não retirar `customers`**; tirar edição do DataHub | V4-04, V4-01 |
| 9.4 Onda 0.5 (nova) | Credenciais: nenhuma chave de admin entre sistemas; casamento por CNPJ/filial | V4-18 |
| 9.4 Onda 1 | + motivo de perda já existe (tornar obrigatório), aprovação por link reaproveitada, 1 regra de vendedor, saída de eventos do Singu, segredos liberam só as 474 | V1 D-02, D-03, D-05, B-03 |
| 9.4 Onda 2 | + alçada provisória "TI 02" (294 pendentes, 07/12), Champions manda valor/prazo, quantidades pela regra do dono, PND-10 × DD-11 | V2-OP-04, V2-OP-11; regra 06/12 |
| 9.4 Onda 3 | + RN-21 e FTPT [A CONSTRUIR] | V5-04; regra 06/12 (FTPT) |
| 9.4 Onda 4 | + PRs #1079/#770, Asaas, regras do Painel VPS (plano-D23/D30/D31) | V5-08; V2 |
| 9.4 Onda 5 | + atalho IA 105 funções; view de compatibilidade antes de renomear | V4-08, V4-18 |
| 9.5 | Singu "`clients` e `customers`" → só `clients`; + Loggi lalamove-api, Fast `/logistics`, Finance simulador a remover, Supply TI 02/gatilho, Lalamove [DEFEITO] `zapp.ts:9-11`, Fator X banco antigo, Sentinela chaves, Sicoob linha própria, Estoki 22 funções, linha das fichas curtas | V2-OP-15; V4; V1 C-01; fatia A2 |
| 9.6 Segurança | + V6 C-01 (8/8, 4 códigos, senhas transportadoras/XBZ, só nomes de fluxo), V6 C-02, Gifts chave admin Singu, Sicoob grava Singu, Sentinela chaves, DataHub, segredos do Acervo (só caminhos), V6 A-16 | V6; V4-01/02/03; V1 C-01; V5 |
| 9.6 Operação | + alçada provisória, XBZ com vigia aberto, Lalamove→Zapp [DEFEITO], cópia Singu [DEFEITO]; 474 itens reescrito; DD-14/DD-23 | V2-OP-04; V2; fatia A2; V4-03 |
| 9.6 Governança (novo) | clones espelho Champions/Finance com arquivos não versionados e `_worktrees/`; Fast com HEAD destacado — só registro | `git status` só leitura 06/12 16:59 |

## Mudanças — Parte 6 (A-CATALOGO-DE-SISTEMAS.md)

Troca mecânica feita pelo E4 antes das fatias:
- [REAL]→[CONSTRUÍDO] 214 / [CONSTRUÍDO, SEM TESTE] 56;
- [PLANEJADO]→[A CONSTRUIR] 68;
- [QUEBRADA]→[DEFEITO] 11;
- Dnn→plano-Dnn 50;
- "[D13…]"→"plano de desligamento do Bitrix".

As fichas foram editadas em três fatias por ajudantes. O E4 acrescentou à mão:
- FTPT nas fichas Gifts, Design e Fast;
- a frase "`sales_deals`, nunca usada" → "ainda vazia: banco em implantação".

Os registros das fatias seguem na íntegra.


---

### Registro de mudanças — fatia A1 (Parte 6: Como ler, Mapa rápido, Conflitos, Champions, Gifts, Singu, Lux)

Data: 06/12/2026. Arquivo editado: `~/projetos/_tmp/claude/e4/A1.md`. Conferências só leitura: `gh pr view` (Champions #1079, #889, #878; Finance #770; Lux #450; Singu #393, #397, #453, #378) e leitura de código em `~/projetos/Promo_Gifts_V4` e `~/projetos/Promo_Champions_V2.1`.

#### Mudanças

| Ficha/trecho | Antes → depois (1 linha) | Achado de origem |
|---|---|---|
| Topo (cabeçalho) | "Fonte única: os dossiês… Nada foi medido de novo" → um só aviso de fonte e data (v1.1), citando dossiês + validação V1–V6 | V3 G-06 |
| Como ler | Legenda antiga de 4 marcas → 5 marcas do critério do dono + frase "Tabela vazia, '0 registros'… prova de exercício" + aviso do \* no Mapa | BRIEF-FATIA; V3 C-07 |
| Como ler | `sistemas/ORGANOGRAMA.md` → `anexos/ORGANOGRAMA.md` | V3 E-03 |
| Mapa rápido | Coluna "Situação real hoje" reescrita sistema a sistema sem tratar uso zero como falha (ex.: Zapp "Em produção; quebrados" → "em implantação; 626 respostas no celular, nenhuma pela tela; transferir funciona") | BRIEF-FATIA; V1 B-03, B-09; V2-OP-01, OP-03, OP-05, OP-11; V1 A-09; V4-03 |
| Mapa rápido | \* em 16 sistemas com papel do dossiê + nota "papel tirado do dossiê; o dono ainda não confirmou" | V3 C-07 |
| Mapa rápido | +5 linhas: Singu V1, promo-site-porto, Zapp Web V3, Evolution API Stack, Painel Financeiro da VPS (âncoras para a seção 9 da A3) | V3 L-01, L-02 |
| Mapa rápido | Sales Machine "Ligações com Lux quebradas" → "[DEFEITO]: contrato diferente nos dois lados; porte não começou" | V1 A-15; V1 §3 (Lux ↔ Sales Machine) |
| Conflitos 1 e 2 | Fuxico e transportadoras → "resolvido pela DD-03", com a frase "DD-03 (06/12) substitui plano-D34… e plano-D8/FU-01…; o Loggi guarda só os dados de API" | V3 C-04; V5-45 |
| Conflitos 4 | + choque: Design já segue "O.S. só para o Fast" (PND-10, 03/12) × recomendação da DD-11 | V2-OP-03 |
| Conflitos 5 | + causa real: Champions não manda valor nem prazo; e-mails não batem; nada novo desde 26/11 (mantido plano-D12) | V2-OP-11 |
| Conflitos 10 (novo) | Saldo do fabricado: dono decidiu RN-21 (saldo só após triagem aprovar; RN-34 retém com ocorrência); Estoki e P24 seguem RN-21 | V2-OP-08 × V5-04 |
| Conflitos 11 (novo) | Modo fiscal: plano-D16 × RN-18 → "CONFLITO NAS DECISÕES DO DONO — vai para a Parte 10" (sem escolher) | V5-14 |
| Conflitos 12 (novo) | Três lugares decidem o vendedor (Singu, Zapp, Champions `/lead-routing`); sugestão: Singu manda | V1 D-05 |
| Conflitos 13 (novo) | Singu continua ganhando telas de venda (PR #453 02/12, PR #378 26/11); sugestão congelar | V1 A-07 |
| Champions — módulos | + linha "Motivo de perda" [PARCIAL], falta obrigatório (PR #889; `gh` mostra merge em 04/12, não 02/12) | V1 D-02 |
| Champions — módulos | + linha "Roteamento automático de leads" [CONSTRUÍDO, SEM TESTE] (PR #878, 0 regras) | V1 D-05 |
| Champions — módulos | Pedidos: + conversão copia só nome/quantidade/preço, gravação se perde (`20261208450000_…sql:118-139`) | V1 D-10 |
| Champions — módulos | Crédito "[CONSTRUÍDO, SEM TESTE] em código" → ida [CONSTRUÍDO] (160 análises de teste, 66 E2E, nenhuma decidida) / volta [CONSTRUÍDO, SEM TESTE] | V1 D-01; V2-OP-01 |
| Champions — módulos | Compras: + ida exercitada (284 itens) sem valor nem prazo | V2-OP-11 |
| Champions — módulos | Cadências "[PARCIAL] 0 cadências" → [CONSTRUÍDO, SEM TESTE], motor próprio listado; 0 cadências como contexto (auditoria 29/11); porte do Sales Machine não começou | V1 D-13, A-15 |
| Champions — módulos | IA: + 7 diretas / 47 com módulo comum; voz [CONSTRUÍDO, SEM TESTE] | V4-08 |
| Champions — E/S | Fluxo A: "visível só ao admin" → "só aparece numa tela de admin (o banco deixa o vendedor ler)"; [DEFEITO] com `index.ts:16`, banco antigo × atual, só cabeçalho | V1 D-08; C1 do manual |
| Champions — E/S | Fluxo C: "[PARCIAL] nunca recebeu" → "[PARCIAL] porta pronta; falta quem envie" | BRIEF (uso zero) |
| Champions — E/S | Status → Gifts: mantido [PARCIAL] + recusa `sent→approved` (`fn_apply_crm_callback`:25-31) | V1 §3; Parte 7 |
| Champions — E/S | Crédito ida [CONSTRUÍDO] (exercitado em teste) / volta [CONSTRUÍDO, SEM TESTE] (`credito-analise/index.ts:32-33`) | V1 D-01; V2-OP-01 |
| Champions — E/S | Cliente: WhatsApp via `send-multichannel-message` com credencial do vendedor (Twilio/Meta/Evolution/Z-API), sem Zapp; e-mail Resend com PDF assinado 30 dias; WhatsApp [CONSTRUÍDO, SEM TESTE] | V1 D-11 |
| Champions — E/S | + linha Sai → Singu `registrar_pedido_erp`: [PARCIAL] (porta [CONSTRUÍDO, SEM TESTE]; Champions não chama) | V1 A-01 |
| Champions — E/S | + linha Sai → Finance venda aprovada → contas a receber: [A CONSTRUIR] na main; PRs #1079 e #770 OPEN (conferido 06/12); depende de migration no Finance | V1 D-04; V2-OP-16 |
| Champions — Situação | "Sem operação real" → "Em implantação, exercitado com dados de teste"; + bullet do crédito; WhatsApp reescrito sem tratar 0 como falha | BRIEF; V1 D-01 |
| Champions — Divergências | + casamento por e-mail → telefone, id do Singu descartado (`…dedupe_unique_constraints.sql:140-165`) | V1 D-09; V4-06 |
| Champions — Divergências | WhatsApp "direto pela Evolution `wpp2`" → "pelo provedor do vendedor, `send-multichannel-message:128,151`" | V1 D-11; V4-09 |
| Champions — Divergências | + pontos de partida da aprovação por link (Gifts `quote_approval_tokens`; Sicoob `quote-approval` com assinatura); + gravação se perde; + 3º lugar que decide o vendedor; + dois motores de cadência | V1 D-03, C-02, D-10, D-05, A-15 |
| Champions — Lacunas | 2: + `webhook_outbox` como modelo; 5: porta já pronta; 6: partir de Gifts/Sicoob; + 8 (valor/prazo ao Supply, gravação no item) e 9 (motivo de perda obrigatório) | V1 D-14, A-01, D-03, C-02; V2-OP-11; V1 D-10, D-02 |
| Gifts — Quem usa | "supervisor e coordenador (aprovam desconto)" → só supervisor/manager/admin; 'coordenador' não pode (`can_approve_discount`) | V1 D-06 |
| Gifts — módulos | Gravação: 17 técnicas na tabela do cálculo; `personalization_techniques` ~10; números do retrato de 06/12 (branch `contexto`) | V1 D-12 |
| Gifts — módulos | Orçamento "[CONSTRUÍDO, SEM TESTE] (quase sem uso)" → [CONSTRUÍDO] (exercitado: ~4 orçamentos, 10 itens, 5 pedidos) | BRIEF (heurística errou) |
| Gifts — módulos | + linha "Aprovação do cliente por link" [PARCIAL]: sem página pública; anônimo revogado em 02/12 | V1 D-03 |
| Gifts — módulos | Desconto [CONSTRUÍDO] → [CONSTRUÍDO, SEM TESTE] (0 pedidos de aprovação no retrato) + regra de papéis | V1 D-06 |
| Gifts — módulos | BI e IA: + 7 diretas / 17 com módulo comum | V4-08 |
| Gifts — E/S | `quote.sent` [DEFEITO]: banco antigo `rapjswienfhkobhlamxb` × atual `usyxfpqlsspldubptrdl`, só cabeçalho, caminho completo `…/index.ts:16` | C1 do manual; V1 §3 |
| Gifts — E/S | Callback do Champions: "provável recusa" → recusa no código (`fn_apply_crm_callback`:25-31); mantido [PARCIAL] (Parte 7) | V1 §3 |
| Gifts — E/S | Singu: + risco da chave de administrador do Singu (`EXTERNAL_CRM_SERVICE_ROLE_KEY`, index.ts:40,109,936), escrita em 9 tabelas, nenhuma tela usa; valor não copiado | V1 D-07; V4-02 |
| Gifts — Situação/Divergências | "Orçamento quase sem uso" → "exercitado em pequena escala"; volta "provavelmente recusada… NÃO VERIFICADO" → "recusada pelo código"; + divergência da chave de administrador | BRIEF; V1 §3; V4-02 |
| Gifts — Lacunas | + 8 (ponte só leitura, trocar chave) e 9 (página pública de aprovação) | V4-02; V1 D-03 |
| Singu — Papel | + DD-03: Singu dono das transportadoras; Loggi guarda só dados de API | V3 C-04; V5-45 |
| Singu — Quem usa | "26 usuários… um único admin" → 18 logins, 23 perfis, 12 vendedores com carteira, 2 admins | V1 A-10 |
| Singu — módulos | Cadastro: + sem trava de CNPJ (221 CNPJs em 445 cadastros); SI-07 antes do Lux | V1 A-06 |
| Singu — módulos | Fornecedores/transportadoras: já marca (754/114); falta ficha própria; `/parceiros` só admin; homologação vazia sem tela | V1 A-04; V4-05 |
| Singu — módulos | Carteira: "não há compras registradas" → "falta a entrada das compras, que vem do Champions" | BRIEF (uso zero) |
| Singu — módulos | Rodízio: ligado em modo real, toda segunda 03:00, 10 execuções com 0 elegíveis; motor armado | V1 A-05 |
| Singu — módulos | CRM de vendas: + telas novas (PR #453, #378) | V1 A-07 |
| Singu — módulos | Admin: "com brechas" → brechas corrigidas em 30/11 e 01/12 (PRs #393, #397); publicação NÃO VERIFICADA | V1 A-02 |
| Singu — E/S | Zapp: "parada: 474 itens nunca tentados" → 474 antigas + faltam 2 segredos + item novo só com encerramento na tela | V1 B-01 |
| Singu — E/S | `registrar_pedido_erp` "[A CONSTRUIR] sem chamador" → [PARCIAL] (porta [CONSTRUÍDO, SEM TESTE]; falta o Champions chamar) | V1 A-01 |
| Singu — E/S | Receita "parado desde 28/02" → "lote concluído; última carga em 28/02" | BRIEF (uso zero) |
| Singu — E/S | Finance `external-data`: porta genérica do Singu + MCP de CRM; função homônima no Finance; qual é usada NÃO VERIFICADO | V1 A-08 |
| Singu — E/S | + linha Sentinela [DEFEITO]: cópia pede colunas inexistentes e não pagina (`sync-fonte-externa/index.ts:34-41,143-145`) | V4-03 |
| Singu — E/S | + linha Gifts/Sicoob gravam no Singu com chave de administrador [CONSTRUÍDO, SEM TESTE], risco | V1 D-07, C-01; V4-02 |
| Singu — Situação | 57.475 → 56.979 ativas + 496 excluídas; "Zero compras" → compras ainda não chegam (2 com compra, 542 "ativado"); + `customers` é papel cliente e fica, `clients` arquivável; + faturamento incompleto (47% IE, 87% CNPJ); + prazo de 15 dias não programado (há 7 dias); + IA 33 | V1 A-09, A-05, A-12; V4-04; V1 A-11, A-14; V4-08 |
| Singu — Divergências | + telas de venda novas (sugestão congelar); + escrita direta de Gifts/Sicoob e cópia do Sentinela; "Não há API única nem eventos" → sem API de leitura publicada nem outbox; `external-data` + MCP podem virar SI-01 | V1 A-07, D-07, C-01; V4-02, V4-03, V4-14; V1 A-08 |
| Singu — Lacunas | 1, 4, 5, 6 complementados; + 8 (ficha de fornecedor/transportadora, DD-03) e 9 (fechar escrita direta) | V1 A-01, A-06, A-08, B-01, A-04; V4-02 |
| Lux — Fronteiras | "transportadora → Loggi" → "transportadora → Singu (DD-03, substitui plano-D34); Loggi só usa" | V3 C-04 |
| Lux — módulos | Agente IA e Campanhas "[PARCIAL] (0 …)" → [CONSTRUÍDO, SEM TESTE]; Empresas "exercitado: 5"; Enriquecimento: worker roda, não enriqueceu (causa NÃO VERIFICADA); IA 5 funções | BRIEF; V4-08 |
| Lux — módulos | API/webhooks/HubSpot separados: webhooks [CONSTRUÍDO] (63 entregas), chaves [CONSTRUÍDO, SEM TESTE], HubSpot [PARCIAL] | BRIEF |
| Lux — módulos | + linha "Outros": MCP, `scim`, `email-verify`, `conversation-intel`, `technographics-detect` — uso NÃO VERIFICADO | V1 A-16 |
| Lux — E/S | `oracle-push-bitrix` [PARCIAL] → [CONSTRUÍDO, SEM TESTE]; webhooks genéricos → [CONSTRUÍDO] (63 entregas); "nenhum sistema envia" → "— (não existe nem no plano)" | BRIEF |
| Lux — Situação | Números com fonte `Promo_Lux_V2/docs/estado` 04/12, banco não consultado; raspagem/CNPJá reescritos sem tratar zero como falha; falha `admin-list-companies` corrigida (PR #450, 05/12), publicação NÃO VERIFICADA; 63 → 65 funções | V1 A-18, A-03, A-13 |
| Lux — Divergências/Lacunas | Envio ao Singu não existe, saída é o Bitrix (fonte A-17); lacuna 6 → "conferir publicação" da PR #450 | V1 A-17, A-03 |
| Conversões manuais de variantes | Nenhuma variante `[REAL…]`/`[PARCIAL…]`/`[PLANEJADO]`/`[QUEBRAD…]` restava; correções manuais de marcas erradas pela heurística: Champions BI/Pós-venda/Crédito/Cadências/IA, Gifts Orçamento/Desconto, Lux 5 linhas (listadas acima) | BRIEF |

#### Não aplicados

| Achado | Motivo |
|---|---|
| V1 D-01 (frases "a única integração completa") | Estão nas Partes 1.2, 1.4, 9.1, 9.2 e no P16 (Parte 3); nesta fatia só ajustei os status das setas. |
| V1 D-02, D-06, D-10, D-11 (texto dos passos P07, P11, P13, P14) | Pertencem à Parte 3 (jornada) e à Parte 5.2; aqui só nas fichas. |
| V1 D-04 / V2-OP-16 (P19) | Texto do P19 é da Parte 3; aqui só a linha de saída do Champions. |
| V1 D-07 / V4-02 / C-01 (Parte 2.3 "exceção grave") | Pertence à Parte 2; aqui só nas fichas Gifts e Singu. |
| V1 A-04 / V4-05 (Parte 2.3 Fornecedores/Transportadoras) e V4-04 (Onda 0) | Partes 2.3 e 2.6; aqui só na ficha do Singu. |
| V1 A-05, A-06, A-14 (colunas HOJE de P01/P02) | Parte 3; aplicado na ficha do Singu. |
| V1 A-17 (Parte 5.2 LDR) | Parte 5. |
| V1 B-01..B-12 (Zapp, Fuxico) | Fichas na fatia A2; só usei B-01/B-03/B-09 no Mapa rápido e na linha Zapp → Singu da ficha do Singu. |
| V1 C-01..C-06 (sites) | Fichas na fatia A3; só citei C-01/C-02 como evidência nas fichas Champions/Singu. |
| V2-OP-08 / V5-04 (texto de P24 e da ficha do Estoki) | P24 é da Parte 3; ficha do Estoki é da fatia A2. Aqui só o item 10 dos Conflitos. |
| V5-14 (pendência na 10.2 e linha de venda à ordem na 3.9) | Partes 10 e 3; aqui só o item 11 dos Conflitos, sem escolher. |
| V3 C-04 (a) e (c) e V5-45 (texto na 10.1 / DD-25) | Parte 10. |
| V3 C-07 (cabeçalho "Papel (ALVO)" na tabela 1.3) | Parte 1. |
| V3 G-06 (repetições na Parte 7) | Parte 7 é do E4; aqui ficou um só aviso no topo da Parte 6. |
| V3 L-01 / L-02 (fichas curtas) | Fatia A3 (seção 9); aqui só as 5 linhas do Mapa rápido com as âncoras pedidas. |
| V4-09 (4 automações n8n que mandam WhatsApp) | Parte 2.3; na ficha do Champions só a evidência `send-multichannel-message:128,151`. |
| V4-14 (padrão único, Parte 2.4) | Parte 2; aqui só "Singu não tem outbox nem API publicada". |
| V2-OP-03 (texto na DD-11) | Parte 10; aqui só o item 4 dos Conflitos. |

---

### Registro de mudanças — fatia A2 (Zapp, Hello, Fuxico, Design, Supply, Fast, Estoki, Loggi, Lalamove)

Conferências feitas só em leitura em 06/12/2026: repositórios em `~/projetos/<Repo>` (`origin/main`) e banco do Supply (`lmypcdfsrgfftzhxawao`, MCP PROMO_SUPPLY, só SELECT).

#### Mudanças

| Ficha/trecho | Antes → depois (1 linha) | Achado de origem |
|---|---|---|
| Zapp / módulo Chat | "transferir e encerrar [PARCIAL — quebrado em produção]: 0 encerramentos" → "[CONSTRUÍDO]: 5 transferências em 30 dias (última 04/12), 17 encerramentos na vida toda" | V1 B-03 |
| Zapp / módulo Filas | "[PARCIAL] rebalanceamento falhava 100% (PR #3476 aguardando DDL)" → "[CONSTRUÍDO] corrigido pela PR #3554 (main desde 05/12), fechamento automático pela PR #3570; #3458/#3476 fechadas sem merge" | V1 B-02 |
| Zapp / Teams, E-mail, Talk X, Multiplix | "uso NÃO VERIFICADO" / "0 disparos reais" → contexto de implantação: Teams 4 mensagens; e-mail 3.427, último 08/10; Talk X 10 campanhas, nenhuma disparada; Multiplix "ainda sem disparo" | V1 B-08 |
| Zapp / Contatos e CRM 360 | "[CONSTRUÍDO] 4.346 contatos" → "[CONSTRUÍDO]; banco em implantação" (forma neutra, sem contagem) | V1 B-05, V4-10 |
| Zapp / Catálogo | + "`products` do Zapp não tem escrita no código (só leitura em `useRecommendedProducts.ts:75`): tabela sem cadastro" | V4-10 |
| Zapp / IA | + "8 funções com IA, todas diretas, sem o Fator X" | V4-08 |
| Zapp / Entra WhatsApp | "10.089 mensagens em 7 dias" → "exercitado: 9.187 em 7 dias (06/12); medição de 02/12 = 10.089" | V1 B-09 |
| Zapp / Sai Singu (fila) | "[DEFEITO] 474 itens parados há ~70 dias; faltam 2 segredos" → "[PARCIAL]: construído nas duas pontas; 474 antigas (26/09–05/10) sem envio por falta de 2 segredos (dono, DD-23); item novo só nasce quando o atendente encerra na tela" | V1 B-01 |
| Zapp / nova linha Sai Fator X | + "[DEFEITO] — o Fator X lê o banco legado `rhqfnvvjdwvnulxybmrk` em vez do banco do Zapp" (`Fator_X_V2/supabase/functions/datahub-query/index.ts:1232`; `src/services/datahubService.ts:184`) | V3 C-12 |
| Zapp / Entra outros sistemas (gateway) | + caminho do plano de 102 etapas, `public-api/index.ts:7` e "só aceita envio de pessoa logada" | V1 B-12 |
| Zapp / Situação 1º item | "0 logins e 0 atendentes online" → "Em implantação: equipe responde pelo celular; 02/12: 10.089/3; 06/12: 9.187 recebidas, 626 no celular, 0 pela tela; último login 21/11 (V1 B-09, consulta de 06/12)" | V1 B-09, V3 S-04 |
| Zapp / Situação 2º e 3º itens | "Transferir e encerrar quebrados" → "Transferir funciona…; abertas porque a equipe responde pelo celular"; "Nenhum atendimento chega ao Singu" → "o que destrava de verdade: segredos + equipe atendendo e encerrando no Zapp" | V1 B-01, B-03 |
| Zapp / Situação (V3) | + "repositório Zapp Web V3 = próxima versão; ficha curta em `#zapp-web-v3`; relação com o V2 pendente do dono" | pedido do E4 (V3 L-01, L-08) |
| Zapp / Divergências | `public-api` 410 + "só aceita pessoa logada (`config.toml:49-50`)"; lista de envios diretos → 8 sistemas + reserva do Lalamove + 4 fluxos n8n wpp2; 4.346 contatos → vínculo `crm_contact_links` construído e vazio, modelo; `sales_deals` nunca usada → esconder; `client_wallet_rules` só estrutura; Teams "uso não comprovado" → "4 mensagens" | V1 B-04..B-08, B-12; V4-09; V4-10 |
| Zapp / Top lacunas 1–5 | lacuna 2 "PRs #3458/#3476 aguardam DDL" → "esconder `sales_deals` e ler carteira do Singu"; lacuna 3 → segredos (DD-23) + encerrar no Zapp; lacuna 4 → 8 sistemas + 4 fluxos n8n; lacuna 5 → "atender e encerrar pela tela" | V1 B-01, B-02, B-06, B-07; V4-09 |
| Hello / Papel e fronteira | + "Voz é do Hello (DD-18; plano-D8 decidido em 26/11)"; + "não há envio de WhatsApp no código do Hello" | V4-13, V5-01, V4-09 |
| Hello / IA da conversa | + "22 funções com IA, todas diretas, sem o Fator X" | V4-08 |
| Hello / Contatos | + "o Hello só lê contatos do Bitrix (`src/components/contacts/useBitrixSync.ts`), não grava contato lá" | V3 C-03 |
| Hello / Situação | "O uso real está NÃO VERIFICADO" → "Quanto já foi exercitado está NÃO VERIFICADO" | critério 06/12 |
| Hello / Divergências | Inbox: + "(DD-18: Zapp = texto)" | V4-13 |
| Fuxico / Papel | "plano-D8/FU-01 manda aposentar, conflita com 06/12" → "DD-03 substitui plano-D8/FU-01: o Fuxico fica; DD-15 recomenda o Fuxico como dono do rastreio" | V3 C-04, V5-45 |
| Fuxico / Fronteiras | + `gmail.readonly` (`gmail-auth/index.ts:25`) e "nenhuma tela de envio envia"; captura de lead: plano-D8 → Zapp, DD-03 põe o Gmail no Fuxico | V1 B-10, V5-45 |
| Fuxico / módulo Sequências… A/B | "[PARCIAL] não enviam, mas registram enviado" → "[DEFEITO]: sequências gravam 'enviado' (`process-sequences/index.ts:217-223`), A/B soma envios (`ab-test-dispatch/index.ts:115-118`), massa/lote/mala direta ficam 'na fila' (`send-mass-email/index.ts:58`); esconder telas" | V1 B-10 |
| Fuxico / Sai Champions/Supply/Singu | "Inexistente" → "[A CONSTRUIR] (DD-03); hoje só Bitrix24 e Slack" | V1 B-11, V3 C-04 |
| Fuxico / Situação, Divergências, Lacunas 1–3 | uso "NÃO VERIFICADO" neutro; + "nada chega ao Champions/Supply/Singu"; FU-01 "substituído pela DD-03"; lacuna 1 "o dono decidir" → "seguir a DD-03"; lacuna 3 → "esconder até existir envio" | V1 B-10, B-11; V3 C-04 |
| Design / Papel | "material fabricado: O.S. fecha antes" → personalizado: O.S. antes; liso: ficha técnica antes, O.S. de gravação pode fechar junto | V2-OP-09 |
| Design / novo módulo "Quantidades da O.S." | + "[PARCIAL]: `quantity` + `qtd_compra`/`qtd_liberada` em texto livre; falta qtd liberada vir do Estoki, separar liso × fabricado, +2% no fabricado; envio ao Fast leva só `quantity` (`fast_gravacoes.ts:44`)" + lacuna 7 | regra do dono 06/12 (BRIEF-V1.1 fim) |
| Design / Sai Fast | "[CONSTRUÍDO]" → "[PARCIAL]: envio construído e exercitado (24/11); falta arte (já ligada por `art_asset_id`), cores e nº do pedido; prioridade fixa 'high' (`adapters/fast_gravacoes.ts:61`)" | V2-OP-12 |
| Design / Sai Supply | "[PARCIAL] desligado (adapter existe, nenhum gatilho)" → "[PARCIAL]: receptor e adaptador existem; gatilho desligado em 03/12 (PND-10), pendentes viraram `skipped` (`20261203160000_…sql:14-50`)" | V2-OP-02 |
| Design / Situação | "Uso baixo: 20 O.S. … `mockup_drafts` vazia" → "Em implantação. Exercitado: 20 O.S., 1 evento ao Champions, 4 na fila do Fast"; IA "parada" → "5 funções, todas pelo módulo comum, esperam a `OPENROUTER_API_KEY`" | critério 06/12; V4-08 |
| Design / Divergências | conflito Supply × Design → explica PND-10 × DD-11 e o que religar se o dono aprovar; + arte gravada dentro do banco (`service_orders.art_file_data_url`) | V2-OP-03, V4-11 |
| Design / Lacunas 4–5 | 4 → "dono decidir DD-11 (choca com PND-10)"; 5 → "mandar arte (já ligada), cores, nº do pedido, prioridade real" | V2-OP-03, V2-OP-12 |
| Supply / Papel e fronteira | + "O.S. do Design hoje desligada"; plano-D1 "decidido pelo dono em 25/11: Finance paga, Supply só pede" | V2-OP-02, V5-01 |
| Supply / Entrada da necessidade | "284 presas em triagem" → "receptor exercitado; 284 do Champions (24–26/11) na triagem porque o Champions não manda valor nem prazo (Supply aceita, `mapping.ts:16-23`); Design desligado desde 03/12" | V2-OP-11, V2-OP-02 |
| Supply / novo módulo "Quantidade vendida × a comprar" | + "[A CONSTRUIR]: uma quantidade só por item (`mapping.ts:31,139-154`); sem +2%/+3%, sem categoria vidro/porcelana; `tipo_produto` chama fabricado de 'liso' (`20260517123005_…sql:3,26`)" + lacuna 8 | regra do dono 06/12 (BRIEF-V1.1 fim) |
| Supply / Solicitações e alçada | "`approval_rules` = 0" → "1 regra provisória desde 06/12 03:16 UTC: qualquer valor, conta 'TI 02', 24 h, sem escalonamento; 294 pendentes (284 Champions); vencem 07/12 ~03:16 UTC; falta alçada real (`20261205140000_backfill_alcada_aprovacao.sql`)" — reconferido no banco em 06/12: 1 regra, 294 pendentes | V2-OP-04 |
| Supply / Cotação | "última em 06/08" → "exercitado: 61 cotações, a última em 06/08" | V2 conferido |
| Supply / Pagamentos | "[PARCIAL, contra plano-D1]" → "[CONSTRUÍDO], a desligar: gatilho `trg_auto_create_pagamento_on_delivery` paga sozinho na entrega, contra plano-D1 (decidida 25/11); 3 pagamentos" | V2 conferido, V5-01 |
| Supply / Recebimento e estoque | "[PARCIAL, contra papel do Estoki]" → "[PARCIAL] — duplica o papel do Estoki (`estoque` 24 linhas)" | conversão de variante; V2 conferido |
| Supply / XBZ (módulo e linha Ida e volta) | "XBZ [REAL, parado (desde 04/12)]" → "[PARCIAL]: espelho exercitado (217 pedidos 05/10–04/12, 198 pagos, copiados do portal); cópia parou 04/12 12:57 (Brasília); agendamento 'com sucesso'; o vigia abriu alerta interno 04/12 15:15 (Brasília), aberto em 06/12; se chega a alguém: NÃO VERIFICADO" | V2-OP-14 (corrigido com consulta `system_alerts` de 06/12) |
| Supply / Entra Champions | "sem valor/data/solicitante; `index.ts:157`" → "exercitado: 285 pedidos 24–26/11, nada desde 26/11; sem valor nem prazo; e-mail do vendedor não casa"; citação trocada por `mapping.ts:16-23` + Champions `20261128130000_…sql:196-206` | V2-OP-11 |
| Supply / Entra Design | "[PARCIAL] — NÃO VERIFICADO se ligado" → "[PARCIAL]: receptor existe; Design desligou o envio em 03/12 (PND-10)" | V2-OP-02 |
| Supply / Situação | números "~300/~60/~30" → "exercitado: 296/61/34/3/10 fornecedores"; "Compras opera por WhatsApp…" como implantação; XBZ com alerta do vigia; `integration_outbox` = 0 | V2 conferido, V2-OP-14 |
| Supply / Divergências | pagamento sozinho via gatilho, contra plano-D1 decidida; + "não segue RN-21 (saldo só após triagem) nem RN-34 (retido com ocorrência)"; + "IA: 7 funções via `_shared/ai_gateway.ts` (OpenRouter)" | V5-01, V5-04, V4-08 |
| Supply / Lacunas 1, 6, 7, 8 | 1: "correção é no Champions"; 6: trocar regra provisória 'TI 02' pela alçada real; 7: religar XBZ + alerta chegar a uma pessoa, fornecedor do Singu (DD-03); 8 (nova): vendidas × a comprar +2%/+3% e solicitação de alteração de valor | V2-OP-11, V2-OP-04, V2-OP-14, V5-12, regra do dono 06/12 |
| Fast / módulos Embalagem, Remessas, Manutenção, Rastreabilidade | "[PARCIAL] — 0 tarefas/0 remessas/0 registros/vazio" → "[CONSTRUÍDO, SEM TESTE] — nenhum registro ainda"; Remessas: + "fora do papel: deixar ao Estoki/Loggi" | critério 06/12; V2-OP-15 |
| Fast / Máquinas e Indicadores | "NÃO VERIFICADO (uso)" → "[CONSTRUÍDO] 10 máquinas recebem ordens" / "[CONSTRUÍDO, SEM TESTE]; exercício NÃO VERIFICADO" | conversão de variante |
| Fast / Fichas técnicas e IA | + "2 funções com IA direta" | V4-08 |
| Fast / Peça piloto | + "não existe no código do Fast; hoje passa pelo fluxo n8n 'Aprovação Peça Piloto Grupo Bitrix'; RN-12: só quando o cliente pede" (também na lacuna 3) | V2 conferido, V6 C-05, RN-12 |
| Fast / Entra Design (os.closed) | "[CONSTRUÍDO]" → "[PARCIAL]: recebe (exercitado 24/11); sem arte, cores, nº do pedido; prioridade fixa 'high'" | V2-OP-12 |
| Fast / Situação e Divergências | "Só a fila tem uso… 0 linhas" → "Exercitado: ~650 ordens; demais ainda sem registros"; arte já ligada no Design; `/logistics` (`shipments`) → Estoki/Loggi; técnica editada só pelo coordenador (`TechniqueManagement.tsx:55-58`) | V2-OP-12, V2-OP-15, V4-17 |
| Fast / Lacuna 4 | "reposição acima de 2%" → "+2% na maioria, +3% vidros e porcelanas (regra do dono, 06/12/2026)" | regra do dono 06/12 (BRIEF-V1.1 fim) |
| Estoki / Departamento dono | "Estoque e Triagem" → "Estoque e Triagem; Expedição – Entrada; Expedição – Saída (SP)" | V3 C-10 |
| Estoki / Reserva, amostras, requisição | "Reserva [PARCIAL]; inexistentes" → "[A CONSTRUIR]: `stock_reservations` não existe no banco; reserva = status da posição" | V2 conferido; conversão de variante |
| Estoki / Saída para gravação | "(só enum sem uso)" → "(só existe o valor na lista de status)" | critério 06/12 |
| Estoki / Sai `triagem.ok` | "libera gravação e 2ª parcela" → "libera gravação e saldo do fornecedor (RN-21: só após triagem aprovada; RN-34: retido com ocorrência); hoje aprovar a triagem não move nada (`eventos_triagem` só gatilhos de XP)" | V2-OP-08, V5-04, V2 conferido |
| Estoki / Situação | "poucas linhas; teste e real nunca separados; uso NÃO VERIFICADO" → "Em implantação. Exercitado: lotes 37, eventos 11, orders 5, romaneios 25" | critério 06/12 |
| Estoki / Divergências | frete: "22 rotinas (das 23, `lot-tracking` é rastreio de lote)"; + "IA: 7 funções diretas" | V2 conferido, V4-08 |
| Estoki / Lacunas 3 e 6 | 3: + reprovação abre ocorrência, retém pagamento, Coordenador de Compras decide (RN-34); 6: + RN-33/RN-35, entrada só conta volumes | V5-10, V5-30 |
| Loggi / Fronteiras | plano-D2 "decidido pelo dono 25–26/11"; transportadoras: "DD-03 substitui o plano-D34; Loggi guarda só dados de API ligados ao Singu" | V5-01, V3 C-04 |
| Loggi / Cotação de frete + nova linha de saída | + "Jamef (homologação), Braspress e Total Express já cotam no n8n ('Cotação Automatica LOG', P35); falta o Loggi herdar" (+ linha Entra/Sai e lacuna 2) | V6 C-04, C-07 |
| Loggi / Sai Lalamove V2 | "hoje chama a Lalamove direto" → "integração própria `lalamove-api`/`-tracking`/`-webhook` duplicando o Lalamove V2; plano-D2 decidido" | V2-OP-15, V5-01 |
| Loggi / Sai WhatsApp cliente; Divergências | + `evolution-whatsapp/index.ts:70`; plano-D34 → DD-03; + IA 3 funções; Estoki 23 → 22 rotinas | V4-09, V3 C-04, V4-08, V2 conferido |
| Loggi / Situação | "Sem operação real… 0 linhas" → "Em implantação (retrato 05/12, só contexto)…; 77 coletas e 68 entregas inseridas e apagadas (exercício)"; operação em planilhas → implantação | critério 06/12 |
| Lalamove / Papel | plano-D2 "decidida pelo dono em 25–26/11" | V5-01 |
| Lalamove / Novo pedido, API Lalamove v3, Guardian | "[CONSTRUÍDO, SEM TESTE]… nunca operou" → "[CONSTRUÍDO] exercitado: 50 pedidos (29/07–27/08/2026), 8 concluídos"; Guardian: "1.497 alertas gerados; envio desligado nas configurações" | V2 conferido |
| Lalamove / Comprovantes, UAPI | "nunca exercitado"/"[PARCIAL]: 0 sessões" → "[CONSTRUÍDO, SEM TESTE] — ainda sem foto / nenhuma sessão" | critério 06/12 |
| Lalamove / Sai Zapp | "[DEFEITO]: a API do lado do Zapp não existe" → "[DEFEITO]: chama `{ZAPP_API_URL}/messages/send-text` (`_shared/channels/zapp.ts:289`), rota que o Zapp não tem; sem a URL cai na Evolution (`zapp.ts:9-11`)" | V1 B-04, V3 C-12 |
| Lalamove / Situação | "Nunca operou: 50 pedidos de teste" → "Exercitado: 50 pedidos, 8 concluídos; 'de teste' NÃO VERIFICADO"; corridas no Bitrix → implantação | V2 conferido |
| Lalamove / Divergências e Lacunas | + IA 1 função; + `zapp.ts:289`; lacuna 2 "primeira corrida real em produção" → "ligar a operação no sistema"; lacuna 7 (nova) regras de corrida do plano (cobertura no código NÃO VERIFICADA) | V4-08, V1 B-04, V5-46 |
| Conversões manuais de variantes (resumo) | `[PARCIAL — quebrado em produção]`, `[PARCIAL, contra plano-D1]`, `[PARCIAL, contra papel do Estoki]`, `[REAL, parado]` ×2, "Inexistente"/"inexistentes" ×2, "NÃO VERIFICADO (uso)" ×2 → uma das 5 marcas | BRIEF-FATIA |

#### Não aplicados

| Achado | Motivo |
|---|---|
| V1 B-01..B-12 nos passos P02, P05, P12 e 9.6 | Pertencem às Partes 3 (Jornada) e 9; aqui só as fichas. |
| V1 B-04 (Parte 2.3 "Lalamove já usa o Zapp") e V4-09/V4-10 na Parte 2 | Pertencem à Parte 2 (Fontes da verdade). |
| V2-OP-02 (P20), V2-OP-03 (texto da DD-11), V2-OP-08 (decisão sobre o saldo do fabricado), V2-OP-09 (seção 4.5) | P20/4.5 → Partes 3 e 4; DD-11 e a pergunta do saldo → Parte 10. Na ficha Estoki já ficou alinhado à RN-21 (regra do dono). |
| V2-OP-15 (tabela 9.5) | Parte 9; nas fichas Loggi e Fast o conteúdo foi aplicado. |
| V3 C-03 (frase única "12 sistemas com ligação ao Bitrix", tabela 8.4) | Partes 1, 7 e 8. **Atenção E4:** "O Hello só lê" vale para contatos; o código do Hello **registra ligações** (`telephony.externalcall.register/finish`, `src/hooks/useMultiChannelCall.ts:208`) e **cria lead** no Bitrix (`src/hooks/useBitrix.ts:250-260`). Na ficha mantive a saída "registro de ligação" e escrevi "só lê contatos". |
| V3 C-04 (a), (c) — texto em 10.1 e eventual DD-25 | Parte 10. |
| V3 C-12 (outras ocorrências de Lalamove→Zapp e Zapp→Fator X) | Partes 1, 2 e 7; na fatia, ambos aplicados como [DEFEITO]. |
| V6 C-04 — "[A CONSTRUIR]" de Total Express, Braspress, Jamef | O "[A CONSTRUIR]" está na Parte 7 (`B-MATRIZ-DE-INTEGRACOES.md:333`), não na ficha. Na ficha acrescentei que já cotam no n8n. |
| V6 C-05 — mover o fluxo de P20 para P24/P32 | Partes 3 e 8b; na ficha Fast acrescentado. |
| V5-10/V5-30 completos (repescagem, embalagem original, metas, tempos por setor) | Partes 3/4; na ficha Estoki só o essencial nas lacunas. |
| V5-46 (pendências do dono: webhook, sandbox, fonte da verdade, mapa de veículos) | Parte 10. |
| V2-OP-14 — "o vigia não percebeu" / "sem alarme" | **Não aplicado como estava: o banco desmente.** `system_alerts` tem alerta `xbz_sync_stalled` "Sincronização XBZ parada" criado em 04/12 18:15 UTC, aberto, último `checked_at` 06/12 19:15 UTC. Logo não é [DEFEITO] do vigia; ficou [PARCIAL] com "falta o alerta chegar a uma pessoa (NÃO VERIFICADO)". |

---

### Registro de mudanças — fatia A3 (Promo Finance V2 até o fim da Parte 6 + seção 9)

Conferências só leitura feitas em 06/12: `gh pr view 770` (adm01-debug/Promo_Finance_V2) e `gh pr view 1079` (adm01-debug/Promo_Champions_V2.1);
`origin/main` de Promo_Finance_V2 `1a48b2d38`, Sentinela_V2 `dc0f25a79`, Fator_X_V2 `bc02959db`, Visao_V2 `dbef130ff`,
Departamento_Pessoal_V3 `6f4c8ba28f`, Brindes_Sicoob_V2 `91b4aa0f8`, Promo_Champions_V2.1 `358f1da28b`, Singu_V2 `d1a028337`;
`ls`/README/AGENTS de Singu_V1, Zapp_Web_V3, Evolution_Api_Stack e promo-site-porto; dossiês Promo_Finance_V2, Zapp_Web_V2 §10–11, Singu_V2 §10.1, Visao_V2 §6.

#### Mudanças

| Ficha/trecho | Antes → depois (1 linha) | Achado de origem |
|---|---|---|
| Finance / Papel | "único que paga fornecedor (plano-D1)" → acrescido "decidido pelo dono em 25/11: Finance paga, Supply só pede" | V5-01 |
| Finance / módulo Análise de crédito | "[CONSTRUÍDO] (~120 análises)" → recebimento [CONSTRUÍDO] (160 pedidos de teste 01–06/12, 66 E2E); decisão e devolução [CONSTRUÍDO, SEM TESTE] (0 decididas/devolvidas) | V2-OP-01; V1 D-01 |
| Finance / módulo Contas a receber | "[PARCIAL]: ~20 linhas; não nasce do pedido" → "[PARCIAL]: falta nascer do pedido (FI-21; PRs #770/#1079)" | V2-OP-16; critério de uso |
| Finance / módulo Asaas | "[PARCIAL]: 0 linhas, sandbox" → "[CONSTRUÍDO, SEM TESTE]: API de produção `api.asaas.com/v3`, atrás de `INTEGRACOES_DESATIVADAS`, nunca configurado; não é sandbox" | V2-OP-06 |
| Finance / módulo NF-e de saída | "simulador (`Math.random`)" → "Desligada ('Emissão indisponível', `NovaNFeForm.tsx:219,477`); simulador sem tela, remover; NF real no Painel da VPS" | V2-OP-05 |
| Finance / módulo Régua | "[PARCIAL]: 0 uso; grava em colunas inexistentes" → "[PARCIAL]: rotina pronta; auditoria 17/11 achou escrita em colunas inexistentes (correção NÃO VERIFICADA)" | critério de uso |
| Finance / módulo Alçada | "alçada [REAL no banco, sem uso]" → "[CONSTRUÍDO]: 3 faixas (5 mil, 50 mil, 999.999), 1 aprovador ≠ quem lançou; 10 pedidos (2/2/6)" | V2-OP-07 |
| Finance / Entradas `credito.solicitado` | "[CONSTRUÍDO]" → "[CONSTRUÍDO] — exercitado em teste: 160 pedidos" | V2-OP-01 |
| Finance / Saídas `credito.decidido` | "[CONSTRUÍDO]" → "[CONSTRUÍDO, SEM TESTE] — 0 decididas, 0 devolvidas" | V2-OP-01; V1 D-01 |
| Finance / Entradas `pedido.formalizado` | "[A CONSTRUIR]" → "[A CONSTRUIR] na main; em andamento PRs #1079/#770 (OPEN, sem rascunho, sem conflito em 06/12); falta coluna `origem` no banco" | V2-OP-16; V1 D-04 |
| Finance / Entradas Asaas, Bling, Bitrix24 | "[PARCIAL] (sandbox/0 linhas)" → "[CONSTRUÍDO, SEM TESTE] (nunca configurado/exercitado)" | V2-OP-06; critério de uso |
| Finance / Saída WhatsApp cobrança | NÃO VERIFICADO → acrescido "o envio não aparece no código; Finance só recebe por `whatsapp-webhook`" | V4-09 |
| Finance / Situação | "Uso baixo… ~120 análises" → "Banco em implantação…; 160 pedidos de teste, nenhum decidido; '~120 em produção' estava errado" + linha IA 18 funções | V2-OP-01; V4-08 |
| Finance / Situação | Painel da VPS → acrescido "ficha na seção 9" | V3 L-02 |
| Finance / Divergências | "NF de saída é simulador, risco de emitir sem efeito" → "código do simulador (tela já desligada) continua: remover" | V2-OP-05; V2-OP-15 |
| Finance / Divergências | Alçada em dois lugares → acrescido "plano-D1: alçada no Finance" | V5-01 |
| Finance / Divergências | Nova: título liga ao pedido só por `bitrix_deal_id`; emissora, conta bancária, centro de custo, plano de contas sem dono | V4-07; V4-11 |
| Finance / Lacuna 1 | "migrar parcelas, vendas e NFs" → absorver regras (plano-D30, lista do plano 16 §11.2), migrar só títulos em aberto (plano-D31), banco antigo só leitura (plano-D23), onda 4 | V5-08 |
| Finance / Lacuna 2 | acrescido "em andamento nas PRs #1079/#770; falta coluna `origem`" | V2-OP-16 |
| Tributus / Saída Bitrix24 | "NÃO VERIFICADO o que envia" → "[CONSTRUÍDO, SEM TESTE]; o que envia: NÃO VERIFICADO" | critério de marcas |
| Tributus / Lacuna 3 | "Confirmar uso real em produção" → "Exercitar a apuração de ponta a ponta com um mês de teste" | critério de uso |
| DP / Papel | acrescido plano-D26/RN-31 (People Hub e My Place sem perder função; desligar após 100% de paridade) | V5-43 |
| DP / Entrada Bitrix24 | "[PARCIAL] nunca rodou (0 linhas)" → "[CONSTRUÍDO, SEM TESTE] (nunca executado)" | critério de uso |
| DP / Entrada Henry | "[PARCIAL] 0 lotes" → "[PARCIAL]: 61 de 120 etapas; nenhum lote ainda" | critério de uso |
| DP / Saída webhooks | "[PARCIAL] 0 assinantes, nada chama" → "[PARCIAL]: falta o gatilho e os assinantes" | critério de uso |
| DP / Saída Sentinela | "[PARCIAL] sem agendamento" → espelho `colaboradores_espelho` com `DP_SERVICE_KEY`, PR #546/#547, falta agendamento | V4-03 |
| DP / Saída WhatsApp | acrescido `_shared/outboundDelivery.ts:143` (também em Divergências) | V4-09 |
| DP / Situação | "sem uso real pela empresa" → "a operação real ainda não entrou"; departamentos: alvo 23 (Parte 4) × 27 Bitrix | critério de uso; V3 C-05 |
| DP / Divergências | "nenhum sistema o consome… exceção nova" → deixou de ser verdade: Sentinela lê por espelho com chave de administrador | V4-03 |
| DP / Divergências | Novas: identidade e acesso [A CONSTRUIR] (DP dono de quem é/ativo; desligamento bloqueia todos); IA 5 funções fora do Fator X | V4-12; V4-08 |
| DP / Lacunas 1–3 | "11 departamentos em 2 polos" → 23 da taxonomia 2026 + mapa dos 27 do Bitrix; porta de saída com credencial só leitura; revogação de acesso [A CONSTRUIR] | V3 C-05; V4-03; V4-12 |
| Visão / Papel | acrescido "DD-03: deve ler o DP; hoje não lê" | V3 C-08 |
| Visão / Quem usa, Supabase | "Uso real: 1 perfil" → "Banco em implantação"; "está morto" → "está desativado" | critério de uso |
| Visão / Entrada DP | "não existe (grep zero)" → "[A CONSTRUIR] (DD-03; onda 5); hoje não lê" | V3 C-08 |
| Visão / Entrada indicadores | "não existe (grep zero)" → "— (não existe; depende da decisão do dono)" | critério de marcas |
| Visão / Saídas WhatsApp, webhook, central 24h | "[A CONSTRUIR]" → "[CONSTRUÍDO, SEM TESTE]" com arquivo:linha (código existe: `send-alert-notification:228, 251-308`, `monitoring-center-dispatch`) | V4-09; dossiê Visão §6 |
| Visão / Divergências | Nova: o Visão TEM IA — 7 funções via `_shared/visionProvider` (lista), fora do Fator X; "nem plano escrito" → "nem plano no repositório (está na Parte 9, onda 5)" | V4-08 |
| Sentinela / módulo Sincronização | "[PARCIAL] tela pronta, sem agendamento" → "código e tela (PR #546/#547); falta agendamento e corrigir cópia do Singu" | V4-03 |
| Sentinela / Entrada DP | acrescido `colaboradores_espelho`, `DP_SERVICE_KEY`, colunas corrigidas na #547 | V4-03 |
| Sentinela / Entrada Singu | "[PARCIAL] sem agendamento; secrets NÃO VERIFICADO" → "[DEFEITO]: pede `name, phone, email, address, city, state`, que não existem em `companies` (`index.ts:142-146` na main `dc0f25a79`; a #547 não corrigiu o Singu)" | V4-03 |
| Sentinela / Entrada Gifts | acrescido `PROMO_GIFTS_SERVICE_KEY`; colunas corrigidas na #547 | V4-03 |
| Sentinela / Saída WhatsApp | acrescido `send-whatsapp/index.ts:36` | V4-09 |
| Sentinela / Saída PDF V1 | "[REAL em fev/2026]" → "[CONSTRUÍDO] (rodou em fev/2026, na V1)" | conversão manual de variante |
| Sentinela / Situação | "Sistema dormente" → "Banco em implantação"; sync: commits `b1e900ce4`/`dc0f25a79`, cópia total, sem agendamento no repo, sem paginação (máx. 1.000 linhas), chave de administrador | critério de uso; V4-03 |
| Sentinela / módulo Relatórios | acrescido "0 funções com IA" | V4-08 |
| Sentinela / Divergências e Lacuna 1 | Nova divergência (chave de administrador dos donos); lacuna 1 inclui corrigir cópia do Singu, paginar, credencial só leitura | V4-03 |
| Task Gifts / Quem usa, Situação | "ninguém em operação", "nenhum usuário jamais usou" → "Em implantação…"; nova linha IA 6 funções | critério de uso; V4-08 |
| Task Gifts / Entradas/Saídas | Bitrix "removido… 3 tabelas vazias" → "— (removido; 3 tabelas órfãs)"; `external-api` [DEFEITO] → [PARCIAL] (sem arquivo:linha de defeito; é porta apagada); DP → [A CONSTRUIR] (onda 5); webhook → "falta gatilho e assinantes"; pontos/prêmios → "— (depende da TG-01)" | critério de marcas |
| Task Gifts / Lacuna 3 | "(hoje 0 tarefas)" → "(o motor existe sem tela nem gerador)" | critério de uso |
| Match / Saída DP | "Não existe" → "— (não existe; depende da decisão do dono)" | critério de marcas |
| Multiplixe / Entradas, Situação | status "nenhuma integração" → "—"; "Uso real" → "Exercício"; nova linha IA 2 funções | critério; V4-08 |
| Promo Brindes V1 / Avisos e Saída WhatsApp | "[PARCIAL]: sem credencial" → "[CONSTRUÍDO, SEM TESTE]: API oficial da Meta pronta (`notificationProviders.ts:146-158`), desligada (sem `WHATSAPP_*`)" | V1 C-03 |
| Promo Brindes V1 / Saída lead | "Não existe" → "— (não existe; ponto previsto é o webhook comercial)"; Porto → "ver seção 9" | critério de marcas; V3 L-01 |
| Sicoob / Papel | acrescido sistema comercial completo, maior pedido paralelo fora do centro | V1 C-04 |
| Sicoob / Fronteira e Entrada Singu | "escrita NÃO VERIFICADO" → "Escrita [DEFEITO]: grava/altera/apaga no banco do Singu para admin/dev (`crm-db-bridge/index.ts:267-270,1280`; `portal-access-policy.ts:6,148-153`)" | V1 C-01 |
| Sicoob / módulo Aprovação pelo cliente | acrescido `quote-approval/index.ts:34-79`, ponto de partida para o Champions | V1 C-02 |
| Sicoob / módulo Pedido legado | "0 linhas, mas a rota está ativa" → "rota ativa, nunca exercitada" | critério de uso |
| Sicoob / Saída Bitrix24 | "Desligado em 28/11" → "— (desligado na tela em 28/11; `sync-quote-bitrix` e `bitrix-sync` publicadas, remover)" | V1 C-05 |
| Sicoob / Saída pedido | "**Não existe** (nem no plano…)" → "— (não existe nem no plano de 100 etapas)" | critério de marcas |
| Sicoob / Situação | "Em construção, sem operação real; quotes 0…" → "Em implantação. Exercitado em teste: 14 pedidos de teste, último 16/10, todos os status; quotes 0, orders 0" | V1 C-07 |
| Sicoob / Divergências e Lacuna 8 | IA 17 funções via `_shared/ai-usage`; escrita no Singu; telas de fornecedor/variação barradas → "abrir no Gifts/Singu"; restos Bitrix publicados; lacuna 8 nova | V4-08; V1 C-01, C-05, C-06 |
| Premium / Quem usa | "ninguém em produção comercial" → "ainda nenhum cliente (prévia técnica)" | critério de uso |
| Fator X / cabeçalho de módulos | "[CONSTRUÍDO, SEM TESTE] aqui quer dizer código ligado" → "marcas seguem o dossiê ('código ligado'); exercício caso a caso NÃO VERIFICADO" | critério de marcas |
| Fator X / módulo DataHub | descrição: 4 bancos (Singu, Gifts, RH antigo, WhatsApp antigo); edição = [DEFEITO] | V4-01 |
| Fator X / Entrada RH antigo | acrescido `datahub-query/index.ts:54,1233` | V4-01 |
| Fator X / Entrada WhatsApp antigo | "[PARCIAL] (não é o banco do Zapp)" → "[DEFEITO]: lê banco legado 'backupgiftstore', não o do Zapp (`datahub-query/index.ts:55,1232`)" | V3 C-12 |
| Fator X / Entrada Bitrix | retirado "morto na prática" | critério de uso |
| Fator X / Saída escrita DataHub | "[PARCIAL]: contraria 'só espelha'" → "[DEFEITO]: editar/criar/apagar em Singu, Gifts, RH antigo, WhatsApp antigo (`:704,781,844,877`); só login; sem registro de quem alterou; chave `SUPABASE_ANON_KEY_*` → se grava: NÃO VERIFICADO" | V4-01 |
| Fator X / Saída demais sistemas | "Nenhuma integração" → "[A CONSTRUIR] (onda 5)" | critério de marcas |
| Fator X / Situação | "210 de 215 tabelas vazias", "prova de uso", "nenhum em produção" → "banco em implantação", "execução registrada", "nenhum publicado ainda" | critério de uso |
| Fator X / Divergências | DataHub reescrito com ação "tirar editar/criar/apagar já"; WhatsApp legado = [DEFEITO]; nova contagem de IA 126/216, maiores, atalho 105, substitui 179 | V4-01; V3 C-12; V4-08 |
| Fator X / Lacunas 2 e 3 | lacuna 2: tirar já a edição do DataHub; lacuna 3: também conversas para o banco do Zapp | V4-01; V3 C-12 |
| Cérebro / Entradas | "[PARCIAL/legado]" → "[PARCIAL] (geração antiga)" | conversão manual de variante |
| Sales Machine / Situação, Divergências, Lacuna 1 | "Uso real NÃO VERIFICADO" → "Exercício em produção NÃO VERIFICADO"; porte plano-D21 não começou, Champions já tem motor próprio (6 funções), decidir qual motor fica e o que vai (LGPD, limites, aprovação da IA) | V1 A-15; critério de uso |
| Brindes Web / Módulos, Saída, Situação | "vazia em produção", "ninguém gera", "Não existe", "catálogo vazio" → reescritos (sem produto publicado; falta quem gere; não existe nem no plano; em implantação) | critério de uso/marcas |
| People Hub/My Place / Papel, módulos, Entradas, Lacunas 2 e 4 | plano-D26/RN-31; "automações paradas" → "desligadas"; DP → [A CONSTRUIR]; "se alguém usa" → "levantar dados para migrar"; desligar só após 100% de paridade | V5-43; critério de uso |
| Promo Hub / Quem usa | "ninguém" → "nenhum usuário (abandonado e protótipo sem banco)" | critério de uso |
| Bitrix24 / Dossiê | link `sistemas/BITRIX24-LINHA-DO-TEMPO.md` → `anexos/BITRIX24-LINHA-DO-TEMPO.md` | V3 E-04 |
| Bitrix24 / Divergências | "10 repositórios… Capítulo B §4" → "12 sistemas (10 + Fuxico + Design via n8n; Hello só lê); quem grava NÃO VERIFICADO; código: Champions, Gifts, Fuxico… Parte 7, §4" | V3 C-03; V3 E-05 |
| Bitrix24 / Divergências | "script cria negócios a cada 2 s" → "registrado no plano; na conferência de 06/12 não aparece (75 negócios alterados em lote em 06/11)" | V3 S-05 |
| Bitrix24 / O que existe lá | acrescido: 156 de 170 BizProc reescritos por IA em nov/2026 "(Claude)"; 5 "ZZ Sonda" de teste | V6 B-02 |
| Seção nova 9 | Criada "## 9. Sistemas e repositórios sem ficha completa" com Singu V1, promo-site-porto, Zapp Web V3, Evolution API Stack, Painel Financeiro da VPS | V3 L-01; V3 L-02; V3 L-08; V5-08 |
| Conversões manuais de variantes (resumo) | [REAL no banco, sem uso] → [CONSTRUÍDO] (alçada); [REAL em fev/2026] → [CONSTRUÍDO] (rodou em fev); [PARCIAL/legado] → [PARCIAL]; "Não existe"/"nenhuma" como status → [A CONSTRUIR] (quando há plano) ou "—"; [A CONSTRUIR] do Visão com código existente → [CONSTRUÍDO, SEM TESTE]; [DEFEITO] sem arquivo:linha no Task Gifts → [PARCIAL] | BRIEF-FATIA |

#### Não aplicados

| Achado | Motivo |
|---|---|
| V2-OP-01 / V1 D-01 — trechos de P16, 1.2, 1.4, 4.13, 5.6, 9.1, 9.2 | Pertencem às Partes 1, 3, 4, 5 e 9; aqui só a ficha do Finance. Status a propagar: recebimento [CONSTRUÍDO], devolução [CONSTRUÍDO, SEM TESTE] |
| V2-OP-05/06 — P36, 4.13, 9.3 C9, 9.5 | Partes 3, 4 e 9 |
| V2-OP-07 — P23, 4.14, 5.1 ("quórum") | Partes 3, 4 e 5 |
| V2-OP-15 — linha Finance da 9.5 ("deixar de fazer") | Parte 9 (9.5). Aplicado o equivalente nas Divergências da ficha Finance |
| V2-OP-16 / V1 D-04 — P19 HOJE, 9.3 | Partes 3 e 9. Observação do V1 D-04 sobre arquivos sem commit nos clones espelho: não é texto do manual |
| V5-08 — linhas em 2.3 e em cada departamento | Partes 2 e 4 (aplicado só na ficha Finance e na ficha nova do Painel) |
| V5-01 — mover plano-D1 para 10.1 | Parte 10 |
| V4-01 — Parte 2.3 "Exceção grave", anexo K12, Onda 3 | Parte 2 e anexos (aplicado na ficha Fator X) |
| V4-03 — Parte 2.3 linha Colaboradores, anexo 2.2 | Parte 2 e anexo (aplicado nas fichas DP e Sentinela) |
| V4-07 / V4-11 — linhas novas em 2.1 | Parte 2 (só 1 linha na ficha Finance) |
| V4-08 — Parte 2.3 Agentes de IA, anexo 2.6, Onda 3 | Parte 2 e anexo (números aplicados nas fichas Fator X, Finance, DP, Visão, Sentinela, Task, Multiplixe, Sicoob) |
| V4-09 — Parte 2.3 Comunicação, 4 fluxos n8n | Parte 2 (os fluxos n8n citados só na ficha Evolution API Stack) |
| V4-12 — linha nova em 2.1 | Parte 2 (aplicado como divergência/lacuna na ficha DP) |
| V3 C-03 — L179, L3650, tabela 8.4 (incluir Fuxico e Design) | Partes 1, 7 e 8 (aplicado só na ficha Bitrix) |
| V3 C-05 — tabela "Bitrix hoje (27) × taxonomia 2026 (23)" | Parte 4 |
| V3 C-08 — L162 | Parte 1 (aplicado na ficha Visão) |
| V3 C-12 — Lalamove→Zapp | Fora da fatia (ficha Lalamove/Zapp em A2). Zapp→Fator X aplicado como [DEFEITO], por instrução do E4 (o V3 sugeria [PARCIAL]) |
| V3 L-08 — DD-25/DD-26 na Parte 10 | Parte 10 (a ficha Zapp Web V3 diz "vai para a Parte 10") |
| V3 I-07 — L167 "ver Parte 6" | Parte 1; agora há ficha na seção 9 |
| V6 B-01 — BizProc 2406, 3106, 3162, 4340, 2942 | O trecho não está na ficha Bitrix desta fatia (está no anexo/Parte 8) |
| V1 C-01 — Parte 2.3 "Exceções graves" | Parte 2 (aplicado na ficha Sicoob) |
| V1 C-02 — P13 | Parte 3 (aplicado na ficha Sicoob) |
| V1 C-03 — Partes 1.4, 2.3, 9.3 (número 7/8) | Partes 1, 2 e 9 |
| V1 C-04 — Parte 1.3 linha "Sites do cliente" | Parte 1 (aplicado no Papel da ficha Sicoob) |
| V1 C-07 — P04 | Parte 3 (aplicado na Situação da ficha Sicoob) |

---

## Achados NÃO aplicados pelo E4 (Partes 7 e 9)

| Achado | Motivo |
|---|---|
| V3 C-01, I-01, I-06 na Parte 1 (L138, L173) | Pertence à Parte 1 (E1). Os números de 9.1 e 9.2 estão na Premissa 2 para o E1 alinhar |
| V1 D-02/D-03/D-05, V2-OP-04/08/11, P13/P16/P19 por passo | Pertencem à Parte 3; usei a tabela-resumo dela como fonte do placar 9.2 |
| CONFLITO plano-D16 × RN-18; DD-11 × PND-10; saldo do fabricado (V2-OP-08 × RN-21); DD-25/DD-26; Zapp V3 × V2 | Parte 10. Não escolhi; só citei os conflitos |
| V4-04/05/06/07 (cadastros mestres) fora do que toca às setas | Parte 2 |
| V6 C-03..C-07 e A-01..A-15 (detalhe dos fluxos n8n e do Bitrix) | Partes 8 e 8-B; nas Partes 7 e 9 entraram só C-01, C-02, C-04, C-06 e A-16 |
| Eventos FTPT na malha §3 da Parte 7 | Ficaram na §1 (setas) e na Onda 3; recontar os 39 eventos mudaria o número da Parte 1. Proposta: o E1 decidir se a malha passa a ter 44 eventos |
| PR #889 (motivo de perda) mergeada em 04/12, não em 02/12 | Corrigido na Parte 6 (fatia A1); conferir na Parte 3 |
