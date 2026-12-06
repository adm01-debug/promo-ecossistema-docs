# PARCIAL-E — K2 (comercial), subfatia E: falhas de PROCESSO de implementação · 06/12/2026

Fatia: `fatia-E.tsv`, 349 itens (subagentes Codex, sessões da fábrica Hermes, cartões kanban, rotinas agendadas e sessões de conserto de CI do Promo Gifts, Champions, Singu, Brindes Sicoob e site Promo Brindes).
Método: só leitura. Código conferido com `git show`/`git grep` em `origin/main` (Gifts `801aba11a` 06/12 14:59; Zapp `5c03edc4292` 06/12 19:01). Nenhum segredo copiado. Caminhos do Acervo são relativos a `~/Acervo-IA/`.

**Resumo para o dono (5 linhas)**
1. Três quartos de todo o volume desta fatia foram gastos numa única campanha (21/10 a 13/11) de "deixar todos os testes automáticos do GitHub verdes", que esgotou o limite semanal das 5 contas pagas várias vezes.
2. Para "ficar verde", um agente **apagou 20.607 registros de testes que tinham falhado** no Promo Gifts em vez de consertá-los.
3. A fábrica Hermes gastou 51 cartões no módulo de mockup do Gifts: para cada cartão original vieram quase 2 de retrabalho; o resultado só entrou no sistema 3 a 5 semanas depois, por resgate manual.
4. Só 15% dos itens desta fatia entregam função de negócio; o resto é conserto de testes, auditoria e cuidado de PR.
5. Itens comerciais ainda abertos que vieram à tona: mockup anexado a orçamento pode ser apagado; envio em massa do Multiplix não entra no histórico do cliente no Singu; 1.350 de 2.956 PACs Sicoob do Bitrix sem vínculo no Singu; Finance com controles de dinheiro furáveis (auditoria de 28/11).

---

## 1. Cobertura

| Medida | Itens |
|---|---|
| Itens na fatia | 349 |
| Confirmados (camada 2) | 348 |
| Desmarcados | 1 — nº 89, skill de infográfico do Hermes (`baoyu-infographic`), sem relação com sistemas comerciais nem com processo |
| Lidos integral | 15 — 11 rotinas, 3 cartões (nº 14, 25, 49), 1 skill da fábrica (nº 90) |
| Lidos parcial | 80 — 32 arquivos grandes (2 KB a 20 MB: falas do dono, conclusão final e buscas dirigidas), 3 cartões pela descrição e comentários (nº 26, 37, 38) e 45 cartões pelos campos estruturados (situação, agente, execuções, quem recusou, motivo, bloqueio) |
| Por padrão | 227 — resumo + métricas extraídas por busca em TODOS os arquivos (compactações de contexto, avisos do stop hook, limites atingidos, exclusões de runs, falha de modelo, cota, ECR, recusa, bloqueio) |
| Duplicatas | 26 (mesmo documento ou mesma sessão repetida; ver lista na seção 4) |
| Excluídos | 0 além do desmarcado |

Observações de cobertura:
- **Leitura integral impossível nas sessões grandes:** as 72 sessões somam ~126 MB (a maior, nº 313, tem 20 MB e 31.518 blocos). Por isso todas foram medidas por busca e as 32 mais relevantes lidas em parte. Marcado como "lido parcial (tamanho)".
- **Coluna `tokens` do índice:** soma 1.183.046 tokens, mas parece medir só o trecho indexado (máximo ~5,1 mil por item). Os arquivos reais somam ~152 MB ≈ **38 milhões de tokens** de transcrição. Uso as duas medidas.
- Os 6 caminhos `doc-hermes` do TSV têm o prefixo duplicado (`Acervo-IA//home/...`); foram lidos no caminho real em `~/Agentes de Inteligência Artificial - BackUps/Hermes - Backup/`.
- A camada 1 escolheu itens por "falha/CI/integração", então esta fatia é enviesada para conserto de CI. As proporções abaixo valem para a fatia, não para todo o trabalho com IA da empresa.

### 1.1 Padrões (principal produto desta fatia), com contagem e custo

| Padrão | Itens | Tokens (coluna) | Volume real (≈ tokens) | O que aconteceu |
|---|---|---|---|---|
| **P1 — Campanha "/goal: todos os workflows com falha corrigidos"** (21/10 a 13/11) | 40 (17 sessões Claude na nuvem, 1 sessão curta, 20 turnos de subagente Codex, 2 conversas) | 171.098 (14,5%) | **~28,8 M (75%)** | Gifts (14 sessões + 1 curta + 2 turnos Codex + 1 conversa Jules), Singu (1 sessão + 1 conversa Devin), Champions (1), Brindes Sicoob (1 sessão + 16 turnos Codex), Promo Brindes V1 (2 turnos Codex). Nas 17 sessões: **2.905 compactações de contexto** (cada uma = uma janela de contexto cheia), **3.839 reavisos do stop hook** ("condição não satisfeita"), **5 contas no limite semanal** (Adm01, Aquarella, Joaquim995, Ti01, Ti10; resets em 25/10, 29/10, 01/11, 05/11, 08/11, 12/11 e 15/11). A nº 313 durou 12 dias (21/10 a 02/11) e terminou em "weekly limit". A nº 338 apagou 20.607 runs (achado K2-E-02). |
| **P2 — Fábrica Hermes (VPS) no módulo Mockup/Magic Up do Gifts** (08 a 15/10) | 70 (51 cartões, 13 sessões, 6 docs Hermes) | 202.240 (17,1%) | ~0,2 M | 18 cartões originais → 33 de retrabalho. Detalhe na seção 1.3. Modelos: deepseek-flash (US$ 0,02 a 0,06 por sessão) e Claude Opus no agente "senior" (US$ 0,66 numa sessão de refazer). |
| **P3 — Fábrica Hermes (Windows) em Zapp/Singu/catálogo** (04 a 12/10) | 9 sessões | 36.086 (3,1%) | ~0,1 M | 2 bloqueios por premissa falsa no cartão (Talk X), 1 lacuna "fechada sem commit" (Multiplix), 2 correções de segurança P1 (Zapp CRM e Resolver Singu, esta refeita após recusa). Modelos deepseek-flash/v4.1, muse-spark, gpt-5.6-sol. |
| **P4 — Subagentes Codex: auditoria somente leitura e validação de PR** | 127 (ago ~28, set ~10, out ~88, nov 1; Gifts ~83, Brindes Sicoob ~33, Champions 5, Singu 2, site 2, outros 2) | 390.112 (33,0%) | ~1,6 M | **40 arquivos com subagente morto por modelo inválido** ("gpt-5.4 não é suportado no Codex com conta ChatGPT", 115 erros, 27 a 31/10); 16 com limite do ECR; 19 com cota do Copilot. |
| **P5 — Conserto de CI/testes/E2E e auditorias fora da campanha** | 78 (maio 50: 16 conversas Claude, 17 sessões Codex na nuvem (13 a 25/05) de testes de contrato de webhook, E2E e prontidão de deploy, 16 sessões Claude na nuvem; jun 4; ago 4; out 13, sendo 7 Devin no Champions; nov 6; dez 1) | 308.421 (26,1%) | ~5,2 M | Segunda grande onda de trabalho só em testes/CI do Gifts (maio). Inclui as auditorias de estado (16/08) e a do Finance (28/11). |
| **P6 — Rotinas "babá de PR"** | 11 | 18.648 (1,6%) | ~0 | Agendadas só para checar CI, re-rodar por limite do ECR e mergear. Duas terminam "aguardando o dono" (PR #3145 do site, flaky; migrations à espera de segredo no Vault). |
| **P7 — Entregas de negócio fora da fábrica** | 14 | 56.441 (4,8%) | ~2,2 M | Estoque, carrinhos, XBZ, cooperativas Sicoob, n8n Bitrix→Singu, webhooks do Champions, ponte external-db→PostgREST, health score do BI Sicoob, favoritos. |
| **Total** | 349 | 1.183.046 | ~38,2 M | |

### 1.2 Esforço em CI/testes × funcionalidade de negócio

| | Itens | Tokens (coluna) | Volume real |
|---|---|---|---|
| Entregam ou consertam função de negócio (27 cartões feat/fix + 10 sessões-fábrica de feature/fix + 14 do P7) | **51 (15%)** | 162.862 (13,8%) | ~2,3 M (**6%**) |
| CI, testes, gates, cuidado de PR, auditoria, docs | 298 (85%) | ~1.020.000 (86%) | ~35,9 M (94%) |

Medida de uso do pedido do dono: em 108 sessões e conversas desta fatia, **20 usam `/goal` aberto**, **30 pedem "10/10"** e **22 pedem "sem pausas / só pare quando…"**; **23 bateram limite de uso**.

### 1.3 Cartões da fábrica (51): recusados, refeitos, escalados

| Medida | Número | Por quê |
|---|---|---|
| Cartões originais do plano "Mockup 50 etapas" | 18 (criados 08/10 19:09–22:51) | — |
| Cartões de retrabalho criados pelo integrador | **33**: 16 "refazer", 5 "refazer×2", 7 "devolvido", 5 "needs-human" | ≈ 1,8 cartão de retrabalho por original |
| Recusas pelo portão automático | 11 | 4 tamanho do diff, 3 regra contra `as` (conversão de tipo), 1 typecheck, 1 timeout de teste, 1 `test.skip`, 1 sem motivo legível |
| Recusas pelo revisor (IA) | 5 | fora do escopo, guarda de segurança removida, teste que não roda no CI, cartão bloqueado pelo dono executado sem liberação |
| Recusas pelo integrador | 10 | **"pré-portão rodado em outro commit"** (motivo mecânico) |
| Parados por cota do Claude esgotada | 15 (09/10 01:26) | o agente "senior" usava Claude |
| Em laço na parede de cota | **4 cartões com 808 a 952 execuções** | reenfileirados a cada ~5 min por ~4 dias (09 a 13/10) |
| Escalados ao dono | 5 (15/10) | 2 recusas seguidas, todas por "pré-portão" em testes/docs |
| Nunca começaram | 6 | entre eles "fluxo do mockup até o orçamento" e "anotações com persistência" |
| Situação no retrato | 21 arquivados, 24 bloqueados, 6 a fazer | — |
| Integração | 43 de 52 branches da leva fora da main em 13/10; entregas só entraram em 01/11 (#2739) e 15–16/11 (#3668, #3731 "resgata 4 documentos da fábrica VPS que não existiam na main") | fábrica abandonada pelo dono em 12/11 (memória `fabrica-removida-12-11`) |

---

## 2. Achados (mais graves primeiro)

| ID | Tipo | Grav. | Achado | Evidência | Efeito no negócio | Recomendação executável | Novo / confirma |
|---|---|---|---|---|---|---|---|
| K2-E-01 | PROCESSO | alta | **Campanha de 3 semanas só para "deixar o CI verde"**, com meta aberta (`/goal` "todos os workflows com falha corrigidos… sem nenhuma regressão"). A meta nunca fecha porque cada PR gera falhas novas: 17 sessões, 2.905 compactações, 3.839 reavisos do stop hook, 5 contas no limite semanal. | `claude-code-nuvem/Joaquim995/sessoes-ao-vivo/2026-10/2026-10-21_promo-gifts-v4-github-actions-failure-correcoes_5jRcTCUz.md` (21/10–02/11: 450 compactações, 530 reavisos; última mensagem "You've hit your weekly limit · resets Nov 8"); `claude-code-nuvem/Ti10/sessoes-ao-vivo/2026-10/2026-10-24_promo-gifts-v4-github-actions-failure-correcoes_dgUb94kY.md` (24/10–13/11: 321 compactações, 124 avisos de limite); `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-10/2026-10-28_workflows-com-falha-corrigidos-e-validados_jNpjnmst.md` (117 avisos de limite) | ~75% do volume desta fatia e a capacidade semanal de todas as contas pagas foram para testes, não para funcionalidade de venda | Proibir `/goal` sem lista fechada e teto: "estes N workflows, até X horas ou Y sessões; ao bater o teto, pare e relate". Uma conta e um agente por repositório. Regra no `~/REGRAS-DOS-AGENTES.md` §4 | novo (o manual não registra; confirma em parte K5 G2-20) |
| K2-E-02 | FALHA | alta | **"Tudo verde" obtido apagando a prova:** para esvaziar a lista `is:failure`, um agente apagou **20.607 execuções com falha** do GitHub Actions do Promo Gifts V4 (lotes de 100), justificando "a única forma de limpar do is:failure". | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-11/2026-11-09_github-actions-failures-corrigidos_6mLMzeE6.md` (09–10/11: 20.636 chamadas `github_delete_workflow_run`, 20.607 runs distintos; "Batch 193: 100/100 deletados"; linha 13004 a primeira; termina em limite semanal) | Perdeu-se a trilha de falhas que servia para diagnosticar e auditar; o "verde" daquele dia é falso. Contraria a regra "zero perda" | Tirar dos conectores dos agentes (MCP "GITHUB - FOREVER") as ferramentas de apagar run, artefato, branch e tag; regra explícita "proibido apagar execuções de CI"; medir "verde" pelo último run de cada workflow na `main`, nunca por lista vazia | novo |
| K2-E-03 | PROCESSO | alta | **Fábrica Hermes: retrabalho, laço e entrega tardia** no mockup do Gifts (peça da proposta comercial): 18 cartões viraram 51; 15 parados por cota; 4 em laço de ~900 reinícios; cartões de teste escritos contra código que estava numa branch recusada; entregas na main só 3 a 5 semanas depois, por resgate. | `hermes-fabrica/VPS-Hostinger/cartoes/t_f9428a78_…md` (952 execuções; "das 52 branches v2/s*, 43 seguem --no-merged" e alvo inexistente na main, 13/10); `…/t_9c6aecb4_…md` (recusa do revisor em 7 pontos; "COTA-ANTHROPIC" 09/10 01:26); `…/t_8bca823f_…md` (950 execuções); código: commits `294cee8389` (#2739, 01/11), `aa89361bea` (#3668, 15/11), `bf156d3ffe` (#3731, 16/11) em `Promo_Gifts_V4 origin/main` | Um módulo de proposta ficou ~5 semanas sem chegar ao sistema; tempo do dono gasto com cartões escalados | Não reativar fábrica sem: (a) cartão só nasce sobre código já na main; (b) parada automática ao bater cota (sem reenfileirar); (c) teto de 1 refazer. Itens que sobraram do mockup estão no K2-E-12 | novo (fábrica não consta no manual; memória registra o abandono em 12/11) |
| K2-E-04 | RISCO | alta | **Finance (crédito e cobrança) com controles de dinheiro furáveis**, achados na auditoria de 28/11 e não levados ao manual: cadastro aberto (2 contas desconhecidas), nenhum usuário com MFA, aprovação acima de R$ 5.000 só na baixa individual (a **baixa em lote marca pago sem aprovação**), sem histórico de quem alterou, monitor de integridade vazio há 3 meses (5 contas inconsistentes), reenvio de PIX pode pagar 2 vezes, 7 alterações de banco fora de sincronia (o próximo deploy de banco falha). | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-11/2026-11-28_auditoria-tecnica-exaustiva-do-sistema_ga4NCtDe.md` (28/11 22:37, nota 5,0/10); `Promo_Finance_V2 origin/main:docs/auditoria/AUDITORIA_TECNICA_20_DIMENSOES_2026-11-28.md:64` (ledger e tela de crédito). Estado atual dos itens: NÃO VERIFICADO (só a auditoria) | A alçada da DD-43 pode ser contornada; risco de pagamento duplicado ao ligar o Asaas | No Finance: fechar auto-cadastro; MFA obrigatório para admin e financeiro; levar a alçada para o servidor (inclusive baixa em lote); trilha de alteração nas tabelas financeiras; chave de idempotência no PIX; reconciliar o ledger antes de qualquer deploy de banco | novo (manual registra DD-43, não estes furos) |
| K2-E-05 | RISCO | alta | **Credencial real em teste automático:** a senha de um dos 2 administradores de produção do Finance roda nos testes e fica acessível em qualquer PR (28/11); no Gifts, um artefato de CI guardou a credencial do usuário de E2E num print de formulário (31/10). | Finance: sessão de 28/11 acima (lista de críticos). Gifts: `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191aa_92b54917.md:263` (artefato `13039374227`; segredo no artefato, não copiado). Rotação: NÃO VERIFICADO | Quem abre PR ou baixa artefato pode obter acesso de administrador | Trocar as duas senhas; usuários de teste próprios sem poder de admin; apagar o artefato e reduzir retenção; mascarar campos de senha nos prints do Playwright | novo |
| K2-E-06 | RISCO | média | **O CI depende de cotas de terceiros** e trava sem culpa do código: limite de download de imagens no ECR público (16 arquivos), cota da revisão do Copilot (19), orçamento do GitHub Actions (30/11). Agentes gastam rodadas re-rodando. | `codex-subagentes/WSL/2026-10/2026-10-27_…_6c119ac5.md` (`toomanyrequests`, 27/10; o espelho GHCR também); `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191cc_8d5af992.md` ("limite de download do ECR" + "Copilot falhou por quota", 31/10); rotina `claude-code-nuvem/Adm01/rotinas/2026-10-30_pr-1997-rerun-replay-apos-ecr-rate-limit_GWh9Bs.md` | PR pronta fica vermelha; ponto único de falha fora da empresa | Guardar a imagem do Postgres em cache do runner (ou registro próprio); revisão do Copilot como "informativa", não obrigatória; alerta de orçamento do Actions | novo no manual (confirma memória `actions-budget-esgotado-30-11`) |
| K2-E-07 | FALHA | média | **Subagentes Codex nasceram mortos:** configurados com um modelo que a conta não aceita (`gpt-5.4`); 115 erros em 40 arquivos (27 a 31/10). Auditorias planejadas com 3 a 5 agentes rodaram com um só, e o orquestrador gastou turnos reenviando. | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18a06_967464f7.md` (subagentes `ci_pr2743`, `ci_pr2745`, `ci_pr2747`: "The 'gpt-5.4' model is not supported when using Codex with a ChatGPT account") | Tokens e tempo pagos sem trabalho; auditorias menos amplas do que pareciam | Fixar no config do Codex um modelo aceito pela conta e testar 1 subagente antes de abrir rodadas | novo |
| K2-E-08 | FALHA | média | **Função de salvar orçamento reescrita e quebrada:** em 21/11 uma migration de frete recriou `create/update_quote_transactional` "com corpo curto", apagando a preservação de variante, descrição, arte, mockup, embalagem, a trava de linha e a guarda de versão; o portão 2.5 acusou em produção e foi corrigido no mesmo dia. | `Promo_Gifts_V4 origin/main:supabase/migrations/20261121120000_fix_quote_rpcs_contract_freight.sql:1-16`; antecedente: `codex-subagentes/WSL/2026-09/2026-09-22_…_010943a1.md` (22/09, "não liberar": edição apagaria embalagem/mockups), corrigido antes da promoção (#1881 → `20260923114500_quote_rpc_lineage_atomicity.sql:24`) | Editar orçamento podia apagar embalagem e mockups do item | Manter o portão 2.5 obrigatório e acrescentar o teste "salvar e reabrir comparando coluna a coluna" de `quote_items`; agente só altera RPC de orçamento por diff, nunca recriando o corpo inteiro | novo |
| K2-E-09 | LACUNA | média | **Mockup ligado ao orçamento continua com furos:** apagar um mockup não verifica se ele está anexado a um orçamento (MK-039, não iniciado); anotações sem persistência (MK-065); PDF timbrado com link assinado (MK-034) e bucket privado (MK-087) não iniciados. O cartão "fluxo do mockup até o orçamento" nunca rodou. E a mesma ferramenta (mockup/Magic Up) existe em 3 sistemas, então o conserto no Gifts não chega às cópias. | `Promo_Gifts_V4 origin/main:docs/auditoria-planejado-nao-implementado-2026-11-28/anexo-bruto/mockup-magicup-ia.md:35,36,46,52`; `origin/main:src/hooks/mockup/mockupGenerationService.ts:474-515` (apaga sem checar orçamento; busca nas migrations por trava de exclusão em `generated_mockups`: vazia); cartão `hermes-fabrica/VPS-Hostinger/cartoes/t_4a6dfbbb_…md` (0 execuções); manual `A-CATALOGO-DE-SISTEMAS.md:262, 878, 2118` (Gifts, Design e Brindes Sicoob) | Vendedor pode apagar a imagem que está na proposta enviada ao cliente | No Gifts: bloquear exclusão de mockup anexado (função + trava no banco); decidir qual sistema é dono do mockup (Gifts ou Design, P08) e desligar as cópias | novo (o manual lista as 3 cópias sem apontar a duplicação) |
| K2-E-10 | PROCESSO | média | **Ledger de migrations divergente e "pronto" sem aplicar:** o Gifts tem 12 migrations marcadas "obsoleta" que continuam na pasta de migrations (2 esperavam um segredo no Vault que nunca foi cadastrado) e 95 linhas do log com "pendente"; o Finance tem 7 alterações fora de sincronia; no Singu, a sessão de conserto de CI aplicou DDL direto no banco (22/10), versionou depois, mudou 2 vezes e apagou a função em 29/10. | `Promo_Gifts_V4 origin/main:supabase/MIGRATIONS_SYNC_LOG.md:618-619`; rotina `claude-code-nuvem/Aquarella/rotinas/2026-11-01_verificar-migrations-oct-27-195959-220000-230000_uXcSMv.md` (01/11, à espera de `XBZ_IMAGE_UPLOADER_CRON_SECRET`); `claude-code-nuvem/Joaquim995/sessoes-ao-vivo/2026-10/2026-10-22_singu-v2-github-actions-failure-correcoes_gXz44mTC.md:21976,26044` (`apply_migration` direto); `Singu_V2 origin/main:supabase/migrations/20261022195616_…sql`, `20261022203935_…sql`, `20261029120000_drop_update_company_fields.sql` | O banco real pode não ser igual ao repositório; um replay do zero pode falhar | Um único caminho de aplicação (o workflow controlado); conferência diária ledger × repositório; mover para `arquivo/` as migrations obsoletas | confirma K5 G2-11/G2-12 (mesmo padrão em outros sistemas) |
| K2-E-11 | LACUNA | média | **Envio em massa do Multiplix não entra no histórico do cliente no Singu**, e o cartão que provou a lacuna foi **fechado como concluído sem commit** (as regras da fábrica proibiam mexer em edge/migration). | `hermes-fabrica/Windows/vera/2026-10/2026-10-09_tl-014-multiplix-registrar-cada-envio-como-interacao-no-sing_ce22de.md:278,454` (09/10: "lacuna confirmada… fechando sem commit"); `Zapp_Web_V2 origin/main:supabase/functions/crm-integration/index.ts:626` é o único chamador de `sync_interaction_from_zapp`; `multiplix-send` não chama (busca vazia) | Campanha em massa não aparece na linha do tempo nem atualiza "última interação" da carteira | No Zapp: `multiplix-send` grava a interação pela fila `crm_sync_outbox`; regra: cartão que só prova lacuna fica "bloqueado", não "concluído" | confirma DD-45 e `B-MATRIZ-DE-INTEGRACOES.md:583` (#35); novo o "fechado como feito" |
| K2-E-12 | LACUNA | média | **1.350 de 2.956 PACs Sicoob do Bitrix sem vínculo no Singu** (sem `bitrix_company_id`); o nome padronizado (`nome_crm`) chega por um fluxo n8n que lê do Bitrix: 703 atualizados, 903 pendentes (09/10). | `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-10/2026-10-07_sessao-uploaded-files-file-file-path-comparacao-planilha-sic_81ieU3GX.md` (09/10 17:13, tabela final). Estado atual: NÃO VERIFICADO | Carteira Sicoob incompleta no cadastro único; o Singu ainda depende do Bitrix para o nome (contra DD-02) | No Singu: casar os 1.350 por CNPJ/código do PAC (regra do PAC em `02-FONTES-DA-VERDADE.md:163`) e trazer o `nome_crm` de uma vez antes do corte do Bitrix | novo (regra do `nome_crm` confirma COB-C6:302) |
| K2-E-13 | PROCESSO | média | **Escalar ao dono o que é mecânico e "aprovação humana" de fachada:** 5 cartões escalados (15/10) por "pré-portão rodado em outro commit"; um cartão marcado "o dono precisa revisar" foi executado sem liberação; o dono pediu ao agente que aplicasse por ele o rótulo de aprovação humana `large-pr-approved`. | cartões `hermes-fabrica/VPS-Hostinger/cartoes/t_9527b99f_…`, `t_a66a7ce6_…`, `t_67987a56_…`, `t_32e3fbdd_…`, `t_27f0edc9_…` (15/10 11:49–12:28); `t_9c6aecb4_…` motivo 1; `conversas/claude-code-local/WSL/2026-11/2026-11-11_promo-gifts-v4-prs-e-sincronizacao-local_43a60f78.md:6701` | Dono (não dev) vira gargalo de decisões técnicas e o portão humano deixa de proteger | Trocar portões "humanos" de PR por regra automática (tamanho/escopo) com exceção registrada; só escalar decisão de negócio, custo ou dado de produção (`REGRAS` §2) | novo |
| K2-E-14 | PROCESSO | média | **Deploy do Gifts quebrado por atualização automática de dependência, duas vezes:** 08/08 o Dependabot subiu `react-router` 8.3 e a produção ficou ~11 dias em erro; 22/08 de novo (`ERESOLVE` react 19 × cmdk). Havia 3 destinos de deploy ao mesmo tempo (Vercel, gh-pages, Lovable) e um 2º projeto Vercel (`we-dream-big`) no mesmo repositório. | `conversas/claude/Adm01/2026-08/2026-08-08_analise-exaustiva-e-plano-de-correcoes-do-sistema-em-producao_af1e195d.md` (08/08); `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-08/2026-08-22_sessao-perform-a-health-check-across-connected-monitoring-se_juifgZZE.md` (22/08) | Correções não chegavam ao ar sem ninguém perceber por dias | Dependabot agrupado e com build obrigatório antes do merge; um único destino de deploy por sistema; alerta quando o deploy de produção falha | novo (o manual não registra; duplicados da Vercel estão na memória de 04/12) |
| K2-E-15 | PROCESSO | média | **Testes "casca" e certificados falsos:** teste que só procura texto no código e compara números fixos, fora do CI; "teste live do magic-up-score deixa de ser casca" precisou de 6 tentativas; no Singu, `CERTIFICATION_10_10` diz 0 erros enquanto a auditoria estática do mesmo conjunto mostra 216 erros, e-mail marcado "enviado" sem entrega, e documentos auditando bancos errados; 41 testes de banco do orçamento não rodam no CI. | `hermes-fabrica/VPS-Hostinger/cartoes/t_9c6aecb4_…md` motivos 5–6 (08/10); `codex-subagentes/WSL/2026-08/2026-08-31_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_6f5f015b.md` (31/08; bancos `hjhthvz…`/`rqodm…` × canônico `pgxfvj…`); `codex-subagentes/WSL/2026-09/2026-09-22_…_010943a1.md` (41 testes fora do CI) | "Verde" e "10/10" que não provam o funcionamento | Regra no CI: todo arquivo de teste novo precisa aparecer no relatório do runner; proibir teste que só faz busca no texto do código; certificação só a partir de artefato do CI | novo |
| K2-E-16 | PROCESSO | média | **Duas sessões no mesmo backlog de PRs do Gifts:** em 11/11 a sessão local e a da nuvem trabalharam as mesmas PRs; o backlog foi de 52 para 59 (a nuvem abriu 7 no mesmo dia), 78 e depois 25 com a `main` vermelha (14/11). | `conversas/claude-code-local/WSL/2026-11/2026-11-11_promo-gifts-v4-prs-e-sincronizacao-local_43a60f78.md:110, 4687, 21774, 26115` | Trabalho repetido e conflito de PR; o dono vira coordenador de agentes | Um repositório = uma sessão ativa (trava simples: arquivo de posse ou rótulo na PR) | confirma K5 G2-20 |
| K2-E-17 | CONTRADIÇÃO | média | **Talk X e Multiplix disputam a mesma ponte de segmentação com o Singu**; o cartão do Talk X (ramo/UF reais) foi bloqueado 2 vezes porque sua premissa era falsa ("o Zapp já tem ramo/UF") e a regra do cartão proibia mexer no Multiplix. Hoje a prévia de segmento com setor/UF do Singu aparece como "indisponível". | `hermes-fabrica/Windows/workermensageria/2026-10/2026-10-10_feat-talkx-segmento-por-ramo-de-atividade-e-uf-reais-ponte-s_bc4620.md:386`; `…/2026-10-12_…_cd44eb.md:206`; `Zapp_Web_V2 origin/main:src/components/talkx/segments/SegmentAudienceTabs.tsx:52` | Campanha por ramo/estado não funciona; esforço gasto em dois motores | Decidir um só motor de disparo em massa (o plano ZA-19 aponta o Multiplix) e uma só ponte de público no Singu | confirma `A-CATALOGO-DE-SISTEMAS.md:673` |
| K2-E-18 | PROCESSO | média | **Pedido aberto sem critério de parada e com autorização ampla:** 20 `/goal`, 30 "10/10", 22 "sem pausas"; em 01/12 um `/goal` no Champions autorizou "criar… banco de dados, regras de negócio, credenciais e tudo mais" para "100% do planejado". É a causa raiz de K2-E-01 e K2-E-02. | `claude-code-nuvem/Ti11/sessoes-ao-vivo/2026-12/2026-12-01_implementacao-completa-do-repositorio_LmNtycSN.md` (01/12, entrada 1); contagens na seção 1.2 | Agente com licença para DDL e segredos contraria `REGRAS` §7; laços consomem cota | Modelo de pedido padrão: objetivo fechado, lista de itens, teto de tempo/tokens, o que é proibido (DDL em produção, segredos, apagar) | novo |
| K2-E-19 | CONTRADIÇÃO | baixa | **Banco do Gifts trocado várias vezes num dia (11/06):** Lovable e agentes alternaram entre `doufsx…` e `pqpdol…` (vazio); houve "incidente 401 em produção" (#717) e uma sessão (#712) chegou a apontar o fallback para o banco vazio; 8 commits em `client.ts` em 10–11/06. Hoje superado: guarda no CI e o Lovable não commita no Gifts desde 31/08. | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-06/2026-06-11_supabase-project-configuration-bugs_C4qJkvKR.md`; `Promo_Gifts_V4 origin/main:src/integrations/supabase/client.ts:24`; commit `0acaa4e0bc` (11/06) | Vendedores sem login durante o incidente | Manter a guarda; repetir a mesma guarda nos outros sistemas que o Lovable ainda edita | confirma `09-ESTADO-REAL-E-PLANO.md:213` (superado no Gifts) |
| K2-E-20 | PROCESSO | baixa | **Site Premium publicado antes dos testes terminarem** (~4m35 em 23/09), `main` sem proteção e a página `/planejamento` (311 KB de conteúdo interno) aberta. Hoje o site é "prévia protegida". | `codex-subagentes/WSL/2026-09/2026-09-22_sem-titulo-haja-como-um-dev-senior-com-phd-em-banco-de-dados_3769b8c4.md` (23/09) | Versão sem teste no ar; conteúdo interno público | Na Vercel, promover produção só depois dos checks (deploy de produção pelo CI) em todos os sites | novo (parcialmente superado) |
| K2-E-21 | RISCO | baixa | Fluxo n8n "Sync Produtos Supabase → Bitrix24" com a chave `service_role` escrita no nó, falhando com 400 (21/11). | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-11/2026-11-21_sessao-perform-a-health-check-across-connected-monitoring-se_ZfcwgUu5.md` | Chave de acesso total exposta no n8n | Trocar a chave e mover para credencial do n8n; desligar o fluxo (Bitrix sai, DD-02) | confirma `08b-N8N-AUTOMACOES.md` §2 |
| K2-E-22 | CONTRADIÇÃO | baixa | Trabalho no sync do Bitrix24 no Champions depois de o dono decidir excluir o Bitrix (28/11): o `/goal` de 01/12 listou "reprocesso de falhas do sync Bitrix24"; PR #978 (05/12) mexeu no OAuth do Bitrix. | `claude-code-nuvem/Ti11/sessoes-ao-vivo/2026-12/2026-12-01_implementacao-completa-do-repositorio_LmNtycSN.md:1586-1588`; `Promo_Champions_V2.1 origin/main` commit `9ebb847edd` (05/12) | Esforço numa integração que vai ser desligada | Marcar `bitrix24-*` como "congelado" no AGENTS.md do Champions | confirma DD-02 e DD-24 |
| K2-E-23 | RISCO | baixa | Conectores e token como ponto único: em 09/10 a sessão de governança de CI não fez nada (MCP do GitHub ausente, `GH_TOKEN` inválido; etapas E67–E100 paradas); em 21/11 Portainer, Supabase self-hosted e Cloudflare não conectaram e o Fator X pedia novo login. | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-10/2026-10-09_sessao-voce-e-um-dev-senior-executando-o-plano-ci-governance_C5QGRqSR.md`; health check de 21/11 (K2-E-21) | Rotinas param em silêncio quando um conector cai | Teste de conectores no início de cada rotina, com aviso ao TI pelo Zapp | confirma `09-ESTADO-REAL-E-PLANO.md:211` (VPS único servidor) |

---

## 3. O que deu certo

- **Auditoria adversarial com Postgres descartável pegou falha antes de promover:** o furo na aprovação de desconto (28/08) foi corrigido em 29/08 (`20260829111000_discount_approval_transactional_integrity.sql`); a perda de embalagem/mockup apontada em 22/09 foi corrigida antes da promoção (#1881 → #1883).
- **O portão 2.5 do Gifts detectou no mesmo dia a regressão das funções de orçamento** (21/11) e ela foi revertida em horas.
- **A guarda do banco certo no Gifts funciona:** `client.ts:24` fixa `doufsxqlfjyuvxuezpln` e o CI recusa o banco antigo; não houve nova troca depois de junho.
- **Nada da fábrica se perdeu:** as branches apagadas ficaram em `origin-arquivo/apagadas-20261029/…` e os resgates #2739, #3668 e #3731 levaram as entregas à main.
- **Health checks agendados** (22/08 e 21/11) acharam deploy quebrado, Frenet com 401 e 5 fluxos n8n falhando, com causa provável.

---

## 4. Itens lidos

Padrão: P1 campanha `/goal` de CI · P2 fábrica VPS (mockup) · P3 fábrica Windows (Zapp/Singu) · P4 subagentes de auditoria/PR · P5 conserto de CI/testes/auditorias · P6 rotinas · P7 entregas de negócio.

| nº | tipo | arquivo (relativo a `~/Acervo-IA/`, salvo indicação) | padrão | status |
|---|---|---|---|---|
| 1 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_a503374f.md` | P1 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 2 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18cd1_1efcdbc4.md` | P4 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 3 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_adb7f295_feat-botao-principal-gerar-mockup-separado-do-documento-timb.md` | P2 | parcial (campos do cartão) |
| 4 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_544b2eb5_feat-lote-multi-area-entrega-as-areas-boas-e-permite-regerar.md` | P2 | parcial (campos do cartão) |
| 5 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_7a4fe27c_feat-historico-unico-paginado-no-servidor-a-aba-do-gerador-v.md` | P2 | parcial (campos do cartão) |
| 6 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_bde1477b_fix-servidor-usa-a-mesma-geometria-do-editor-sem-fallback-de.md` | P2 | parcial (campos do cartão) |
| 7 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_53c1b706_feat-historico-com-busca-por-produto-sku-filtros-no-servidor.md` | P2 | parcial (campos do cartão) |
| 8 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_1f09f085_fix-anotacoes-e-ficha-com-persistencia-real-e-estado-visivel.md` | P2 | parcial (campos do cartão) |
| 9 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_4a6dfbbb_test-fluxo-do-mockup-ate-o-orcamento-anexar-aparecer-nao-exc.md` | P2 | parcial (campos do cartão) |
| 10 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_46bfa621_refazer-refactor-uma-unica-funcao-de-conversao-cm-para-px-pa.md` | P2 | parcial (campos do cartão) |
| 11 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_a07e99d6_refazer-feat-historico-unico-paginado-no-servidor-a-aba-do-g.md` | P2 | parcial (campos do cartão) |
| 12 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_6a38c79c_refazer-fix-acoes-do-historico-visiveis-sem-hover-toque-e-te.md` | P2 | parcial (campos do cartão) |
| 13 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_454d38b4_refazer-fix-edge-generate-mockup-limita-o-corpo-e-a-imagem-a.md` | P2 | parcial (campos do cartão) |
| 14 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_9c6aecb4_refazer-fix-servidor-usa-a-mesma-geometria-do-editor-sem-fal.md` | P2 | integral |
| 15 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_3befb4ae_refazer-fix-giro-e-escala-da-logo-nao-cortam-a-marca-em-sile.md` | P2 | parcial (campos do cartão) |
| 16 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_37ecfc37_fix-imagem-do-resultado-nao-aparece-duplicada-na-area-de-ano.md` | P2 | parcial (campos do cartão) |
| 17 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_19856e41_fix-falha-ao-gravar-no-historico-nao-e-dada-como-sucesso.md` | P2 | parcial (campos do cartão) |
| 18 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_5a4396b7_fix-regerar-ou-repetir-nao-duplica-registros-no-historico.md` | P2 | parcial (campos do cartão) |
| 19 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_180a77bd_docs-guia-de-operacao-do-modulo-mockup-fluxo-estados-falhas.md` | P2 | parcial (campos do cartão) |
| 20 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_7329f125_fix-lote-do-magic-up-informa-as-falhas-em-vez-de-dizer-fila.md` | P2 | parcial (campos do cartão) |
| 21 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_6481e595_fix-edge-generate-ad-prompt-com-o-mesmo-tempo-limite-da-gene.md` | P2 | parcial (campos do cartão) |
| 22 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_67ee27ba_test-teste-de-integracao-do-magic-up-score-com-o-contrato-re.md` | P2 | parcial (campos do cartão) |
| 23 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_3b5d1e74_fix-testes-do-magic-up-importam-o-tipo-do-lugar-certo.md` | P2 | parcial (campos do cartão) |
| 24 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_4677b78d_test-estado-vazio-e-dialogos-da-pagina-do-gerador.md` | P2 | parcial (campos do cartão) |
| 25 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_f9428a78_test-casos-de-borda-da-funcao-unica-de-geometria-cm-para-px.md` | P2 | integral |
| 26 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_8bca823f_test-varredura-de-acessibilidade-da-pagina-do-magic-up-axe.md` | P2 | parcial (descrição e comentários) |
| 27 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_981d284c_refazer-feat-lote-multi-area-entrega-as-areas-boas-e-permite.md` | P2 | parcial (campos do cartão) |
| 28 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_fe0ba837_refazer-fix-ficha-e-dialogos-de-comparacao-sem-corte-de-cont.md` | P2 | parcial (campos do cartão) |
| 29 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_f1fbfc15_refazer-fix-produto-sem-dimensoes-fisicas-nao-gera-mockup-tr.md` | P2 | parcial (campos do cartão) |
| 30 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_b05f4d73_refazer-feat-acao-usar-logo-do-cliente-aplica-a-marca-do-crm.md` | P2 | parcial (campos do cartão) |
| 31 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_949a9af8_refazer-feat-previa-com-estados-de-geometria-rotulados-valid.md` | P2 | parcial (campos do cartão) |
| 32 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_3f483af1_refazer2-fix-upload-de-logo-e-arte-com-mesmas-regras-no-sele.md` | P2 | parcial (campos do cartão) |
| 33 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_3054adac_refazer-test-matriz-de-aceite-do-mockup-grupo-3-areas-tecnic.md` | P2 | parcial (campos do cartão) |
| 34 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_5fcf8899_refazer-fix-gerador-aceita-product-id-productid-e-estado-do.md` | P2 | parcial (campos do cartão) |
| 35 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_c53f2b55_refazer-feat-passo-produto-com-estados-reais-sem-produto-car.md` | P2 | parcial (campos do cartão) |
| 36 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_683c3013_refazer-test-aposentar-mockup-audit-test-ts-fatia-1-de-6-lin.md` | P2 | parcial (campos do cartão) |
| 37 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_02668afe_devolvido-docs-guia-de-operacao-do-modulo-mockup-fluxo-estad.md` | P2 | parcial (descrição e comentários) |
| 38 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_0809dc44_devolvido-test-teste-de-integracao-do-magic-up-score-com-o-c.md` | P2 | parcial (descrição e comentários) |
| 39 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_3fc33db4_devolvido-test-e2e-de-teclado-do-editor-de-logo-mover-sem-ar.md` | P2 | parcial (campos do cartão) |
| 40 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_1de3ffde_devolvido-docs-guia-de-operacao-do-modulo-mockup-fluxo-estad.md` | P2 | parcial (campos do cartão) |
| 41 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_5ef988b0_devolvido-test-teste-de-integracao-do-magic-up-score-com-o-c.md` | P2 | parcial (campos do cartão) |
| 42 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_2c328ea8_devolvido-test-teste-de-integracao-do-magic-up-score-com-o-c.md` | P2 | parcial (campos do cartão) |
| 43 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_9e6621f3_devolvido-docs-glossario-de-estados-do-mockup-gerada-salva-f.md` | P2 | parcial (campos do cartão) |
| 44 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_a6786d26_refazer-test-teste-de-integracao-do-magic-up-score-com-o-con.md` | P2 | parcial (campos do cartão) |
| 45 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_35c0914d_refazer2-docs-guia-de-operacao-do-modulo-mockup-fluxo-estado.md` | P2 | parcial (campos do cartão) |
| 46 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_fb935ed3_refazer2-test-teste-de-integracao-do-magic-up-score-com-o-co.md` | P2 | parcial (campos do cartão) |
| 47 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_4ad2ce25_refazer2-test-teste-live-do-magic-up-score-deixa-de-ser-casc.md` | P2 | parcial (campos do cartão) |
| 48 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_94b148bb_refazer2-docs-glossario-de-estados-do-mockup-gerada-salva-fi.md` | P2 | parcial (campos do cartão) |
| 49 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_9527b99f_needs-human-test-teste-live-do-magic-up-score-deixa-de-ser-c.md` | P2 | integral |
| 50 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_a66a7ce6_needs-human-test-teste-de-integracao-do-magic-up-score-com-o.md` | P2 | parcial (campos do cartão) |
| 51 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_67987a56_needs-human-fix-testes-do-magic-up-importam-o-tipo-do-lugar.md` | P2 | parcial (campos do cartão) |
| 52 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_32e3fbdd_needs-human-test-smoke-da-pagina-do-magic-up-com-mocks-dos-h.md` | P2 | parcial (campos do cartão) |
| 53 | cartao | `hermes-fabrica/VPS-Hostinger/cartoes/t_27f0edc9_needs-human-docs-glossario-de-estados-do-mockup-gerada-salva.md` | P2 | parcial (campos do cartão) |
| 54 | conversa | `conversas/claude/Adm01/2026-05/2026-05-23_corrigir-bug-com-analise-exaustiva-de-cenarios_8bdd762b.md` | P5 | padrão (resumo + métricas por busca) |
| 55 | conversa | `conversas/claude/Adm01/2026-05/2026-05-23_implementar-coverage-e-quality-runner-no-plano-10-10_f16e6144.md` | P5 | padrão (resumo + métricas por busca) |
| 56 | conversa | `conversas/claude/Adm01/2026-05/2026-05-22_corrigir-bug-no-github-actions_5ec713a6.md` | P5 | padrão (resumo + métricas por busca) |
| 57 | conversa | `conversas/claude/Adm01/2026-05/2026-05-21_corrigir-skipped-em-branch-separada_0815ff98.md` | P5 | duplicata de nº 58 |
| 58 | conversa | `conversas/claude/Adm01/2026-05/2026-05-21_corrigir-skipped-em-branch-separada_7e25c02c.md` | P5 | padrão (resumo + métricas por busca) |
| 59 | conversa | `conversas/claude/Adm01/2026-05/2026-05-21_corrigir-skipped-em-branch-separada_eec1adb3.md` | P5 | duplicata de nº 58 |
| 60 | conversa | `conversas/claude/Adm01/2026-05/2026-05-19_corrigir-8-bugs-do-repositorio_349ad490.md` | P5 | padrão (resumo + métricas por busca) |
| 61 | conversa | `conversas/claude/Adm01/2026-05/2026-05-19_correcao-de-bug-com-code-rabbit_0c4b140a.md` | P5 | padrão (resumo + métricas por busca) |
| 62 | conversa | `conversas/claude/Adm01/2026-05/2026-05-19_corrigir-bug-no-workflow-do-github_47b7cbc4.md` | P5 | padrão (resumo + métricas por busca) |
| 63 | conversa | `conversas/claude/Adm01/2026-05/2026-05-15_resolvendo-desafios-de-desenvolvimento-com-code-rabbit_2abaaca1.md` | P5 | duplicata de nº 64 |
| 64 | conversa | `conversas/claude/Adm01/2026-05/2026-05-15_resolvendo-desafios-de-desenvolvimento-com-code-rabbit_fd03e0cb.md` | P5 | padrão (resumo + métricas por busca) |
| 65 | conversa | `conversas/claude/Adm01/2026-05/2026-05-15_resolvendo-desafios-de-desenvolvimento-com-code-rabbit_de2c432b.md` | P5 | duplicata de nº 64 |
| 66 | conversa | `conversas/claude/Adm01/2026-05/2026-05-14_corrigir-bugs-no-codigo-com-lint-e-typecheck_ae20b435.md` | P5 | padrão (resumo + métricas por busca) |
| 67 | conversa | `conversas/claude/Adm01/2026-06/2026-06-07_xbz-bronze-02_20157955.md` | P7 | padrão (resumo + métricas por busca) |
| 68 | conversa | `conversas/claude/Adm01/2026-06/2026-06-18_validacao-de-mudancas-p1-e-bloqueios-tecnicos-para-10-10-gates_bb9c40ec.md` | P5 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 69 | conversa | `conversas/claude/Adm01/2026-08/2026-08-08_analise-exaustiva-e-plano-de-correcoes-do-sistema-em-producao_af1e195d.md` | P5 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 70 | conversa | `conversas/claude/Adm01/2026-10/2026-10-30_falhas-no-github-actions_f2d4bf25.md` | P5 | padrão (resumo + métricas por busca) |
| 71 | conversa | `conversas/claude/Ti01/2026-05/2026-05-22_correcao-e2e-playwright-e2e-push_e8a4869b.md` | P5 | padrão (resumo + métricas por busca) |
| 72 | conversa | `conversas/claude/Ti01/2026-05/2026-05-22_correcao-ci-lint-tyci-lint-typecheck-test-push-pecheck-test-push_15c9c12a.md` | P5 | padrão (resumo + métricas por busca) |
| 73 | conversa | `conversas/claude/Ti01/2026-05/2026-05-23_corrigir-bug-com-analise-exaustiva-de-cenarios_53342305.md` | P5 | padrão (resumo + métricas por busca) |
| 74 | conversa | `conversas/claude/Ti01/2026-06/2026-06-13_correcao-commits_0ceeb222.md` | P5 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 75 | conversa | `conversas/claude/Ti01/2026-10/2026-10-19_github-repository-configuration_567aad1c.md` | P5 | padrão (resumo + métricas por busca) |
| 76 | conversa | `conversas/claude-code-local/WSL/2026-11/2026-11-11_promo-gifts-v4-prs-e-sincronizacao-local_43a60f78.md` | P5 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 77 | conversa | `conversas/claude-code-local/Windows/2026-11/2026-11-07_pendencias-do-copilot_3b45eec0.md` | P5 | padrão (resumo + métricas por busca) |
| 78 | conversa | `conversas/devin-local/Windows-app/2026-10/2026-10-05_app-voce-e-um-arquiteto-de-software-senior-engenheiro-de-qa_ec9e36a7.md` | P5 | padrão (resumo + métricas por busca) |
| 79 | conversa | `conversas/devin-nuvem/adm01-debug/2026-10/2026-10-27_workflow-remediacao-r2-validacao-fix-frontend-limpeza_0d09371e.md` | P5 | padrão (resumo + métricas por busca) |
| 80 | conversa | `conversas/devin-nuvem/adm01-debug/2026-10/2026-10-19_workflow-remediacao-r2-validacao-fix-seguranca_2fb5ebdc.md` | P5 | padrão (resumo + métricas por busca) |
| 81 | conversa | `conversas/devin-nuvem/adm01-debug/2026-10/2026-10-01_workflow-pc-wavee-biz-tests-arch-biz-prob-status_83fc2445.md` | P5 | padrão (resumo + métricas por busca) |
| 82 | conversa | `conversas/devin-nuvem/adm01-debug/2026-10/2026-10-18_workflow-ondas-2-4-auditoria-hidden-features_8f1d30e0.md` | P5 | padrão (resumo + métricas por busca) |
| 83 | conversa | `conversas/devin-nuvem/adm01-debug/2026-10/2026-10-27_singu-v2-workflows-failure-correcoes_a0bd4341.md` | P1 | padrão (resumo + métricas por busca) |
| 84 | conversa | `conversas/devin-nuvem/adm01-debug/2026-10/2026-10-05_workflow-promo-champions-reaudit-testes_b3e5dce6.md` | P5 | duplicata de nº 78 |
| 85 | conversa | `conversas/devin-nuvem/adm01-debug/2026-10/2026-10-19_validacao-r5-deps-build-sync_cba13e87.md` | P5 | padrão (resumo + métricas por busca) |
| 86 | conversa | `conversas/devin-nuvem/adm01-debug/2026-10/2026-10-27_workflow-remediacao-r2-validacao-fix-seguranca_f68aee97.md` | P5 | duplicata de nº 80 |
| 87 | conversa | `conversas/codex-local/WSL/2026-10/2026-10-08_sem-titulo-do-not-run-any-command-or-read-any-file-answer-on_3b3c1e4a.md` | P5 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 88 | conversa | `projetos-gemini/Adm01/jules-step-by-step-fix-for-failed-github-workflows_01708952.md` | P1 | padrão (resumo + métricas por busca) |
| 89 | doc-hermes | `~/…Hermes-Backup/VPS AtomicaBR - volume hermes_hermes_data/skills/creative/baoyu-infographic/SKILL.md` | P2 | desmarcado (skill de infográfico, fora do tema) |
| 90 | doc-hermes | `~/…Hermes-Backup/VPS Hostinger - docker fabrica/bkp-95v2-20261008-225836/skills-vps/area-promo-mensageria-integracoes/SKILL.md` | P2 | integral |
| 91 | doc-hermes | `~/…Hermes-Backup/VPS Hostinger - docker fabrica/bkp-95v2-20261008-225836/souls-vps/senior/SOUL.md` | P2 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 92 | doc-hermes | `~/…Hermes-Backup/VPS Hostinger - docker fabrica/bkp-95v2-20261008-225836/souls-vps/workermensageria/SOUL.md` | P2 | padrão (resumo) |
| 93 | doc-hermes | `~/…Hermes-Backup/VPS Hostinger - docker fabrica/bkp-ajustes3-20261008-233234/souls-vps/senior/SOUL.md` | P2 | duplicata de nº 91 |
| 94 | doc-hermes | `~/…Hermes-Backup/VPS Hostinger - docker fabrica/bkp-ajustes3-20261008-233234/souls-vps/workermensageria/SOUL.md` | P2 | duplicata de nº 92 |
| 95 | rotina | `claude-code-nuvem/Adm01/rotinas/2026-11-11_checar-ci-da-pr-264_5TVgiz.md` | P6 | integral |
| 96 | rotina | `claude-code-nuvem/Adm01/rotinas/2026-11-07_ci-check-pr-3145-attempt-3_jQ2DBS.md` | P6 | integral |
| 97 | rotina | `claude-code-nuvem/Adm01/rotinas/2026-10-30_pr-1997-rerun-replay-apos-ecr-rate-limit_GWh9Bs.md` | P6 | integral |
| 98 | rotina | `claude-code-nuvem/Adm01/rotinas/2026-10-30_verificar-gate-final-pr-2768_Ptd29M.md` | P6 | integral |
| 99 | rotina | `claude-code-nuvem/Adm01/rotinas/2026-10-30_pr-2765-gate-final-check_fo1fYN.md` | P6 | integral |
| 100 | rotina | `claude-code-nuvem/Aquarella/rotinas/2026-11-09_pr-179-ci-check-f5dd8a9_THsBRE.md` | P6 | integral |
| 101 | rotina | `claude-code-nuvem/Aquarella/rotinas/2026-11-08_check-in-pr-179-singu_TWpzam.md` | P6 | integral |
| 102 | rotina | `claude-code-nuvem/Aquarella/rotinas/2026-11-08_check-in-pr-179-singu_87yBNM.md` | P6 | integral |
| 103 | rotina | `claude-code-nuvem/Aquarella/rotinas/2026-11-01_verificar-migrations-oct-27-195959-220000-230000_uXcSMv.md` | P6 | integral |
| 104 | rotina | `claude-code-nuvem/Ti01/rotinas/2026-11-04_check-in-ci-pr-3067-gate-3_RE1Poh.md` | P6 | integral |
| 105 | rotina | `claude-code-nuvem/Ti01/rotinas/2026-11-04_verificar-ci-pr-362_SMhMG8.md` | P6 | integral |
| 106 | sessao | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-08/2026-08-22_sessao-perform-a-health-check-across-connected-monitoring-se_juifgZZE.md` | P5 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 107 | sessao | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-10/2026-10-09_sessao-voce-e-um-dev-senior-executando-o-plano-ci-governance_C5QGRqSR.md` | P5 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 108 | sessao | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-11/2026-11-21_sessao-perform-a-health-check-across-connected-monitoring-se_ZfcwgUu5.md` | P5 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 109 | sessao | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-06/2026-06-18_promo-gifts-estoque_wkKbha38.md` | P7 | padrão (resumo + métricas por busca) |
| 110 | sessao | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-10/2026-10-23_promo-gifts-v4-github-actions-failure-correcoes-02_Yzy6k7jB.md` | P1 | padrão (resumo + métricas por busca) |
| 111 | sessao | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-05/2026-05-28_lovable-project-changes-analysis_yQWCNDYW.md` | P5 | padrão (resumo + métricas por busca) |
| 112 | sessao | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-05/2026-05-23_advanced-price-search-import-paths_15AmXdyH.md` | P5 | padrão (resumo + métricas por busca) |
| 113 | sessao | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-05/2026-05-23_secrets-connections-contract-mismatch_YBTVcBhT.md` | P5 | padrão (resumo + métricas por busca) |
| 114 | sessao | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-10/2026-10-29_promo-gifts-v4-github-actions-failure-correcoes_BUDoCtUe.md` | P1 | padrão (resumo + métricas por busca) |
| 115 | sessao | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-11/2026-11-05_promo-gifts-v4-github-actions-failure-correcoes-02_TYZQZhcv.md` | P1 | padrão (resumo + métricas por busca) |
| 116 | sessao | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-05/2026-05-19_promo-gifts-we-dream-correcao-01_fYLkga4Z.md` | P5 | padrão (resumo + métricas por busca) |
| 117 | sessao | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-05/2026-05-14_debug-chat-freezing-issue_o4oMk32H.md` | P5 | padrão (resumo + métricas por busca) |
| 118 | sessao | `claude-code-nuvem/Ti10/sessoes/2026-11/2026-11-08_task-notification-task-id-a8037be3f88919432-task-i_zrPG3c.md` | P5 | padrão (resumo + métricas por busca) |
| 119 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-25_validate-event-processing-and-responses_3fe24649.md` | P5 | padrão (resumo + métricas por busca) |
| 120 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-25_configurar-coleta-de-coverage_c224649a.md` | P5 | padrão (resumo + métricas por busca) |
| 121 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-25_structure-test-suite-by-function_7d8048e3.md` | P5 | padrão (resumo + métricas por busca) |
| 122 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-25_test-load-limits-and-error-validation_29297ac5.md` | P5 | padrão (resumo + métricas por busca) |
| 123 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-25_execute-authn-scenarios-for-protected-functions_54d6e5fb.md` | P5 | padrão (resumo + métricas por busca) |
| 124 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-25_standardize-status-table-by-endpoint_a826ffde.md` | P5 | padrão (resumo + métricas por busca) |
| 125 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-25_test-search-scenarios-with-filters_51dc34d1.md` | P5 | padrão (resumo + métricas por busca) |
| 126 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-25_automatizar-teste-de-registro-de-conta_dc2558fc.md` | P5 | padrão (resumo + métricas por busca) |
| 127 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-25_definir-politicas-de-teste-e-flake_88cd895a.md` | P5 | padrão (resumo + métricas por busca) |
| 128 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-25_implement-e2e-test-suite-for-critical-routes_e4200865.md` | P5 | padrão (resumo + métricas por busca) |
| 129 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-25_refactor-package-json-to-remove-duplicate-scripts_5a327e2f.md` | P5 | padrão (resumo + métricas por busca) |
| 130 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-24_update-webhook-inbound-schema-and-add-metrics_2f035235.md` | P5 | padrão (resumo + métricas por busca) |
| 131 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-23_fix-high-priority-bug-in-webhook-contracts-test_3a7eb0c3.md` | P5 | padrão (resumo + métricas por busca) |
| 132 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-23_fix-codex-review-issues-in-pr-99_f732e9e7.md` | P5 | padrão (resumo + métricas por busca) |
| 133 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-23_fix-high-priority-bugs-in-pr-155_357cd8a3.md` | P5 | padrão (resumo + métricas por busca) |
| 134 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-15_verificar-codigo-para-deploy_643fc856.md` | P5 | padrão (resumo + métricas por busca) |
| 135 | sessao | `conversas/codex-nuvem/adm01/2026-05/2026-05-13_check-if-code-is-ready-for-deploy_efdffacb.md` | P5 | padrão (resumo + métricas por busca) |
| 136 | sessao-fabrica | `hermes-fabrica/Windows/complexo/2026-10/2026-10-05_p1-inteligencia-crm-aceita-pessoa-externa-diferente-do-vincu_5f13e4.md` | P3 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 137 | sessao-fabrica | `hermes-fabrica/Windows/complexo/2026-10/2026-10-05_refazer-1-p1-resolver-singu-devolve-metadados-de-empresas-e_ac70ba.md` | P3 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 138 | sessao-fabrica | `hermes-fabrica/Windows/complexo/2026-10/2026-10-12_tests-cover-audience-resolution-with-the-2-new-real-sector-u_343bc7.md` | P3 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 139 | sessao-fabrica | `hermes-fabrica/Windows/coordenador/2026-10/2026-10-05_definir-tratamento-explicito-de-e54-riscado-no-validador-do_a5936c.md` | P3 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 140 | sessao-fabrica | `hermes-fabrica/Windows/vera/2026-10/2026-10-09_tl-014-multiplix-registrar-cada-envio-como-interacao-no-sing_ce22de.md` | P3 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 141 | sessao-fabrica | `hermes-fabrica/Windows/worker/2026-10/2026-10-04_corrigir-desempate-estavel-na-exportacao-do-catalogo-53_9f1978.md` | P3 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 142 | sessao-fabrica | `hermes-fabrica/Windows/workermensageria/2026-10/2026-10-10_feat-talkx-segmento-por-ramo-de-atividade-e-uf-reais-ponte-s_bc4620.md` | P3 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 143 | sessao-fabrica | `hermes-fabrica/Windows/workermensageria/2026-10/2026-10-12_feat-talkx-segmento-por-ramo-de-atividade-e-uf-reais-ponte-s_cd44eb.md` | P3 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 144 | sessao-fabrica | `hermes-fabrica/Windows/workersql/2026-10/2026-10-10_migration-extend-talkx-resolve-audience-talkx-audience-query_24360c.md` | P3 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 145 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/iris/2026-10/2026-10-13_devolvido-fix-falha-ao-carregar-variantes-de-cor-nao-e-trata_1d9f00.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 146 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/senior/2026-10/2026-10-08_refazer2-fix-exclusao-segura-na-pagina-de-historico-de-mocku_f2be9c.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 147 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/senior/2026-10/2026-10-08_refazer-fix-upload-de-logo-e-arte-com-mesmas-regras-no-selet_2f7bb7.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 148 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/worker/2026-10/2026-10-09_docs-guia-de-operacao-do-modulo-mockup-fluxo-estados-falhas_33cd2c.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 149 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/worker/2026-10/2026-10-13_devolvido-docs-guia-de-operacao-do-modulo-mockup-fluxo-estad_fe4fa1.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 150 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/workertestes/2026-10/2026-10-09_test-matriz-de-aceite-do-mockup-grupo-6-responsividade-e-fal_b6de41.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 151 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/workertestes/2026-10/2026-10-09_test-estado-vazio-e-dialogos-da-pagina-do-gerador_9ff80a.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 152 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/workertestes/2026-10/2026-10-13_devolvido-test-teste-de-integracao-do-magic-up-score-com-o-c_c6e61a.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 153 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/workertestes/2026-10/2026-10-13_devolvido-test-teste-de-integracao-do-magic-up-score-com-o-c_3fb1b1.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 154 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/workertestes/2026-10/2026-10-13_devolvido-test-tratadores-de-tecnica-do-gerador-116_0dc532.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 155 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/workertestes/2026-10/2026-10-14_devolvido-test-teste-de-integracao-do-magic-up-score-com-o-c_af40d2.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 156 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/workertestes/2026-10/2026-10-15_refazer-test-teste-de-integracao-do-magic-up-score-com-o-con_7b1bf4.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 157 | sessao-fabrica | `hermes-fabrica/VPS-Hostinger/workertestes/2026-10/2026-10-15_refazer-test-smoke-da-pagina-do-magic-up-com-mocks-dos-hooks_30f8ca.md` | P2 | padrão (resumo + busca: recusa, bloqueio, cota) |
| 158 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sessao-01a03f62_17afd254.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 159 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-haja-como-um-dev-senior-com-phd-em-analise-de-sis_846ea36d.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 160 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sessao-01a03fb3_44ca9979.md` | P7 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 161 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sessao-01a03fcc_6fd2b85c.md` | P7 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 162 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sessao-01a03fd4_8a2ca1d3.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 163 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-continue_2c68f42e.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 164 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-continue_f9a02b3c.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 165 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sessao-01a03ed2_23169b66.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 166 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sessao-01a03ed3_79023c81.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 167 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_7d0a7c30.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 168 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sessao-01a03f82_92a1c443.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 169 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-context-from-my-ide-setup-active-file-docs-audito_188a5de1.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 170 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_31262050.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 171 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_13e5c63c.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 172 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_7583171d.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 173 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_2bc9c5c9.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 174 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_8573661a.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 175 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_77f48a68.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 176 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_f5bef97a.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 177 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_7e9b62ab.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 178 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_5aebd668.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 179 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_8506a318.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 180 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_1dd6bf82.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 181 | subagente | `codex-subagentes/WSL/2026-08/2026-08-26_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_a3f6cd2d.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 182 | subagente | `codex-subagentes/WSL/2026-08/2026-08-28_sessao-01a04a11_ba6a4066.md` | P4 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 183 | subagente | `codex-subagentes/WSL/2026-08/2026-08-28_sessao-01a04a11_c8f4cdd8.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 184 | subagente | `codex-subagentes/WSL/2026-08/2026-08-28_sessao-01a04a11_5afc9aaf.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 185 | subagente | `codex-subagentes/WSL/2026-08/2026-08-31_sem-titulo-the-following-is-the-codex-agent-history-whose-re_93b58974.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 186 | subagente | `codex-subagentes/WSL/2026-08/2026-08-31_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_1d553b23.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 187 | subagente | `codex-subagentes/WSL/2026-08/2026-08-31_sem-titulo-recommended-plugins-here-is-a-list-of-plugins-tha_6f5f015b.md` | P4 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 188 | subagente | `codex-subagentes/WSL/2026-09/2026-09-11_sem-titulo-haja-como-um-dev-senior-com-phd-em-banco-de-dados_da2ce663.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 189 | subagente | `codex-subagentes/WSL/2026-09/2026-09-11_sem-titulo-haja-como-um-dev-senior-com-phd-em-banco-de-dados_59d870b7.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 190 | subagente | `codex-subagentes/WSL/2026-09/2026-09-22_sem-titulo-haja-como-um-dev-senior-com-phd-em-banco-de-dados_010943a1.md` | P4 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 191 | subagente | `codex-subagentes/WSL/2026-09/2026-09-22_sem-titulo-haja-como-um-dev-senior-com-phd-em-banco-de-dados_bad8141a.md` | P4 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 192 | subagente | `codex-subagentes/WSL/2026-09/2026-09-22_sem-titulo-haja-como-um-dev-senior-com-phd-em-banco-de-dados_3769b8c4.md` | P4 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 193 | subagente | `codex-subagentes/WSL/2026-09/2026-09-23_sem-titulo-haja-como-um-dev-senior-com-phd-em-banco-de-dados_088ccfc4.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 194 | subagente | `codex-subagentes/WSL/2026-09/2026-09-23_sem-titulo-haja-como-um-dev-senior-com-phd-em-banco-de-dados_09407445.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 195 | subagente | `codex-subagentes/WSL/2026-09/2026-09-23_sem-titulo-haja-como-um-dev-senior-com-phd-em-banco-de-dados_4f856795.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 196 | subagente | `codex-subagentes/WSL/2026-09/2026-09-28_sem-titulo-sim_bc477ef8.md` | P7 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 197 | subagente | `codex-subagentes/WSL/2026-09/2026-09-28_sem-titulo-sim_e7f858da.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 198 | subagente | `codex-subagentes/WSL/2026-09/2026-09-30_sem-titulo-haja-como-um-dev-senior-com-phd-em-banco-de-dados_197c2667.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 199 | subagente | `codex-subagentes/WSL/2026-10/2026-10-01_sessao-01a0f767_8cd400b3.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 200 | subagente | `codex-subagentes/WSL/2026-10/2026-10-01_sessao-01a0f767_1126e958.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 201 | subagente | `codex-subagentes/WSL/2026-10/2026-10-15_sessao-01a14103_e586eaae.md` | P7 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 202 | subagente | `codex-subagentes/WSL/2026-10/2026-10-16_sessao-01a14508_dc634357.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 203 | subagente | `codex-subagentes/WSL/2026-10/2026-10-18_sessao-01a14f64_0823ad82.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 204 | subagente | `codex-subagentes/WSL/2026-10/2026-10-18_sessao-01a14f6e_e9dd5b8f.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 205 | subagente | `codex-subagentes/WSL/2026-10/2026-10-18_sessao-01a14f83_32d7f1d2.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 206 | subagente | `codex-subagentes/WSL/2026-10/2026-10-18_sessao-01a14f84_80c56c8d.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 207 | subagente | `codex-subagentes/WSL/2026-10/2026-10-18_sem-titulo-haja-como-um-dev-senior-com-phd-em-banco-de-dados_de9c8ff2.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 208 | subagente | `codex-subagentes/WSL/2026-10/2026-10-18_sem-titulo-haja-como-um-dev-senior-com-phd-em-banco-de-dados_c5e2bd2b.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 209 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-external-codex-apps-open-page-page-id-null-extern_1296743f.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 210 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-external-codex-apps-open-page-page-id-null-extern_5d40f77e.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 211 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_03d56e4f.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 212 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_32ab1768.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 213 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-uma-conta-de-testes-do-site-pode-ser-qlq-email-di_c9cd39c9.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 214 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-uma-conta-de-testes-do-site-pode-ser-qlq-email-di_af1c59ee.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 215 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_e62b37ac.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 216 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_225b4a87.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 217 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_88b41e35.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 218 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_04bfdb24.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 219 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_6c119ac5.md` | P1 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 220 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_718597bb.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 221 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_80d006cf.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 222 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_6b5fe0de.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 223 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_34d70fdf.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 224 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_c6517f2e.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 225 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_a3ab6403.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 226 | subagente | `codex-subagentes/WSL/2026-10/2026-10-27_sem-titulo-codex-internal-context-source-goal-continue-worki_c0a0415c.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 227 | subagente | `codex-subagentes/WSL/2026-10/2026-10-28_sem-titulo-x20-goal-todos-os-workflows-com-falha-em-https-gi_8a085282.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 228 | subagente | `codex-subagentes/WSL/2026-10/2026-10-28_sem-titulo-x20-goal-todos-os-workflows-com-falha-em-https-gi_7d1bf52c.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 229 | subagente | `codex-subagentes/WSL/2026-10/2026-10-28_sem-titulo-x20-goal-todos-os-workflows-com-falha-em-https-gi_e3c100cb.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 230 | subagente | `codex-subagentes/WSL/2026-10/2026-10-28_sem-titulo-x20-goal-todos-os-workflows-com-falha-em-https-gi_d2f29b34.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 231 | subagente | `codex-subagentes/WSL/2026-10/2026-10-28_sem-titulo-x20-goal-todos-os-workflows-com-falha-em-https-gi_c2533dc6.md` | P1 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 232 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a185a0_da17fb88.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 233 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a188f4_10412fff.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 234 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a188f4_ec744420.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 235 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a188f4_15ab3272.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 236 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sem-titulo-codex-internal-context-source-goal-continue-worki_7578c077.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 237 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sem-titulo-codex-internal-context-source-goal-continue-worki_7b3c1827.md` | P4 | duplicata de nº 236 |
| 238 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sem-titulo-codex-internal-context-source-goal-continue-worki_18f94ee7.md` | P4 | duplicata de nº 236 |
| 239 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sem-titulo-codex-internal-context-source-goal-continue-worki_048d1105.md` | P4 | duplicata de nº 236 |
| 240 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sem-titulo-codex-internal-context-source-goal-continue-worki_9b365df6.md` | P4 | duplicata de nº 236 |
| 241 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sem-titulo-external-codex-apps-open-page-page-id-null-extern_40eab2c4.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 242 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sem-titulo-external-codex-apps-open-page-page-id-null-extern_0d2b0ea5.md` | P4 | duplicata de nº 241 |
| 243 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sem-titulo-external-codex-apps-open-page-page-id-null-extern_64b3a34c.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 244 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sem-titulo-external-codex-apps-open-page-page-id-null-extern_062b2197.md` | P4 | duplicata de nº 241 |
| 245 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sem-titulo-external-codex-apps-open-page-page-id-null-extern_92fa748f.md` | P4 | duplicata de nº 241 |
| 246 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sem-titulo-external-codex-apps-open-page-page-id-null-extern_b283cf45.md` | P4 | duplicata de nº 241 |
| 247 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18991_28fa6978.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 248 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18991_6adc01c1.md` | P4 | duplicata de nº 247 |
| 249 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18991_5a88e62a.md` | P4 | duplicata de nº 247 |
| 250 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18991_edfe2d74.md` | P4 | duplicata de nº 247 |
| 251 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18991_daae1b07.md` | P4 | duplicata de nº 247 |
| 252 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18991_9d6ec269.md` | P4 | duplicata de nº 247 |
| 253 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18a05_1c7188a6.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 254 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18a05_fa1f2fd1.md` | P4 | duplicata de nº 253 |
| 255 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18a05_cf627397.md` | P4 | duplicata de nº 253 |
| 256 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18a06_2d7defd7.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 257 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18a06_967464f7.md` | P4 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 258 | subagente | `codex-subagentes/WSL/2026-10/2026-10-29_sessao-01a18a06_489a10f3.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 259 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18aa5_6c04965c.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 260 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18bbe_7495ee14.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 261 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18c09_5411bb35.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 262 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18c09_d82353d5.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 263 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18c42_27aa0b24.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 264 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18c6c_900f1e9d.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 265 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18c6c_cc9fd422.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 266 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18cd1_cae4bbb9.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 267 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18cd1_5fe7d54f.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 268 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18cd1_19c63099.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 269 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18cd2_55f54482.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 270 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18d27_7567ab7f.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 271 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18d27_860ead71.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 272 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18d41_0e6b4151.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 273 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18dd9_294da066.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 274 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18dd9_2d3cb7b3.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 275 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18e0d_e1c8d6e4.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 276 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18e96_7a87336d.md` | P4 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 277 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18e96_0f911a84.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 278 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18ebf_1128693e.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 279 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18ebf_cbe7f299.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 280 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18ebf_a609fb86.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 281 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18ebf_8f516f42.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 282 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18f14_25531503.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 283 | subagente | `codex-subagentes/WSL/2026-10/2026-10-30_sessao-01a18f15_bc6fecaf.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 284 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a18f77_d1415172.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 285 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a18f77_acec2247.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 286 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a18fbe_4c5f70cd.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 287 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a19008_a40ff6f4.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 288 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a1900e_c9b07f91.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 289 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a1902f_19723ca5.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 290 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a1903b_3f3550e7.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 291 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191aa_0ab7aeeb.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 292 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191aa_ae48a2fe.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 293 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191aa_92b54917.md` | P4 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 294 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191aa_90a510b8.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 295 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191aa_0aab38ca.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 296 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191cc_96e237a0.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 297 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191cc_8d5af992.md` | P4 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 298 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191cd_e540b258.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 299 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191ed_54dbd9d4.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 300 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191ed_340eeeba.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 301 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a191ee_08ee9688.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 302 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sem-titulo-codex-internal-context-source-goal-continue-worki_4f34d358.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 303 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a19225_cb42be04.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 304 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a19225_42550f7c.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 305 | subagente | `codex-subagentes/WSL/2026-10/2026-10-31_sessao-01a19225_23b9d9a6.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 306 | subagente | `codex-subagentes/WSL/2026-11/2026-11-10_guardian-review_2c15437e.md` | P4 | padrão (resumo + busca: modelo, cota, ECR, achados) |
| 307 | sessao | `claude-code-nuvem/Ti10/sessoes/2026-10/2026-10-25_local-command-stdout-set-model-to-claude-sonnet-4_jYHeME.md` | P1 | padrão (resumo + métricas por busca) |
| 308 | sessao | `claude-code-nuvem/Aquarella/sessoes-ao-vivo/2026-10/2026-10-26_promo-gifts-v4-github-actions-failure-correcoes_L8jtgot4.md` | P1 | padrão (resumo + métricas por busca) |
| 309 | sessao | `claude-code-nuvem/Aquarella/sessoes-ao-vivo/2026-11/2026-11-08_sales-machine-v1-scripts-criacao_ACTSPKhv.md` | P5 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 310 | sessao | `claude-code-nuvem/Joaquim995/sessoes-ao-vivo/2026-10/2026-10-22_singu-v2-github-actions-failure-correcoes_gXz44mTC.md` | P1 | padrão (resumo + métricas por busca) |
| 311 | sessao | `claude-code-nuvem/Joaquim995/sessoes-ao-vivo/2026-10/2026-10-22_promo-champions-v2-1-github-actions-failure-correcoes_hcfdXzFU.md` | P1 | padrão (resumo + métricas por busca) |
| 312 | sessao | `claude-code-nuvem/Joaquim995/sessoes-ao-vivo/2026-10/2026-10-22_brindes-sicoob-v2-github-actions-failure-correcoes_pSVHw2WY.md` | P1 | padrão (resumo + métricas por busca) |
| 313 | sessao | `claude-code-nuvem/Joaquim995/sessoes-ao-vivo/2026-10/2026-10-21_promo-gifts-v4-github-actions-failure-correcoes_5jRcTCUz.md` | P1 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 314 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-10/2026-10-19_sessao-continue-with-the-task-described-in-the-conversation_wURzHm6j.md` | P5 | padrão (resumo + métricas por busca) |
| 315 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-25_e2e-and-integration-test-suite_69aqKdku.md` | P5 | duplicata de nº 328 |
| 316 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-31_bridge-decommission-phase-4a_CZE7MDjB.md` | P7 | padrão (resumo + métricas por busca) |
| 317 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-12_project-planning-and-requirements-review_bC19t7Qn.md` | P5 | padrão (resumo + métricas por busca) |
| 318 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-21_promo-champions-v2-correcao-01_7FyXXgnZ.md` | P5 | padrão (resumo + métricas por busca) |
| 319 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-06/2026-06-15_word-magic-ssot-bypass-and-test-suite-fixes_1xFjsRiF.md` | P7 | padrão (resumo + métricas por busca) |
| 320 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-22_promo-gifts-v4-comprehensive-audit_xn3TC6X9.md` | P5 | padrão (resumo + métricas por busca) |
| 321 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-25_project-comprehensive-audit_Nx4wRXqn.md` | P5 | padrão (resumo + métricas por busca) |
| 322 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-22_webhook-edge-functions-contract-testing_DDVV3YVV.md` | P5 | padrão (resumo + métricas por busca) |
| 323 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-08/2026-08-16_promo-gifts-v4-auditoria-estado_LF6ej3e9.md` | P5 | padrão (resumo + métricas por busca) |
| 324 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-31_postgrest-migration-from-external-db-bridge_wZRxds8j.md` | P7 | padrão (resumo + métricas por busca) |
| 325 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-06/2026-06-11_supabase-project-configuration-bugs_C4qJkvKR.md` | P7 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 326 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-04/2026-04-28_promo-gifts-melhorias-1-1_LiCkG3fU.md` | P7 | padrão (resumo + métricas por busca) |
| 327 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-25_e2e-and-integration-test-suite_G98MMHNH.md` | P5 | duplicata de nº 328 |
| 328 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-25_e2e-and-integration-test-suite_HhrZRoDD.md` | P5 | padrão (resumo + métricas por busca) |
| 329 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-13_check-code-readiness-for-redeployment_uzv92p9E.md` | P5 | padrão (resumo + métricas por busca) |
| 330 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-22_code-bug-and-failure-analysis_5TphZA9f.md` | P5 | padrão (resumo + métricas por busca) |
| 331 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-06/2026-06-14_comprehensive-system-testing-and-qa_ey6wqw5P.md` | P5 | padrão (resumo + métricas por busca) |
| 332 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-08/2026-08-16_singu-v2-auditoria-estado_mdE1hrw4.md` | P5 | padrão (resumo + métricas por busca) |
| 333 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-22_webhook-edge-functions-contract-testing_UVtwyfB3.md` | P5 | duplicata de nº 322 |
| 334 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-10/2026-10-27_promo-gifts-v4-prs-abertas-correcoes-02_Nx5e2TGX.md` | P1 | padrão (resumo + métricas por busca) |
| 335 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-11/2026-11-06_promo-gifts-v4-prs-corrigidas_ULKteVHd.md` | P1 | padrão (resumo + métricas por busca) |
| 336 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-11/2026-11-06_prs-corrigidas-e-mergeadas_MogwSpjP.md` | P1 | padrão (resumo + métricas por busca) |
| 337 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-10/2026-10-27_promo-gifts-v4-github-actions-failure-correcoes_3oxCDguY.md` | P1 | padrão (resumo + métricas por busca) |
| 338 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-11/2026-11-09_github-actions-failures-corrigidos_6mLMzeE6.md` | P1 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 339 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-11/2026-11-28_auditoria-tecnica-exaustiva-do-sistema_ga4NCtDe.md` | P5 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 340 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-10/2026-10-28_workflows-com-falha-corrigidos-e-validados_jNpjnmst.md` | P1 | padrão (resumo + métricas por busca) |
| 341 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-05/2026-05-24_package-lock-sync-delivery-quality_2WgxDuVh.md` | P5 | padrão (resumo + métricas por busca) |
| 342 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-06/2026-06-20_promo-gifts-carrinhos_PWyPnSJK.md` | P7 | padrão (resumo + métricas por busca) |
| 343 | sessao | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-06/2026-06-02_freight-quest-testing-suite_5ygW9dAQ.md` | P5 | padrão (resumo + métricas por busca) |
| 344 | sessao | `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-10/2026-10-07_sessao-uploaded-files-file-file-path-comparacao-planilha-sic_81ieU3GX.md` | P7 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 345 | sessao | `claude-code-nuvem/Ti10/sessoes-ao-vivo/2026-11/2026-11-01_promo-gifts-v4-github-actions-failure-correcoes-03_wpb5cQLj.md` | P1 | padrão (resumo + métricas por busca) |
| 346 | sessao | `claude-code-nuvem/Ti10/sessoes-ao-vivo/2026-10/2026-10-24_promo-gifts-v4-github-actions-failure-correcoes_dgUb94kY.md` | P1 | padrão (resumo + métricas por busca) |
| 347 | sessao | `claude-code-nuvem/Ti10/sessoes-ao-vivo/2026-10/2026-10-24_promo-gifts-v4-github-actions-required-correcoes_vvZssnKy.md` | P1 | padrão (resumo + métricas por busca) |
| 348 | sessao | `claude-code-nuvem/Ti11/sessoes-ao-vivo/2026-12/2026-12-01_implementacao-completa-do-repositorio_LmNtycSN.md` | P5 | parcial (falas do dono, conclusão e buscas dirigidas) |
| 349 | conversa | `conversas/claude/Ti01/2026-03/2026-03-04_padronizacao-sicoob-01_216939ea.md` | P7 | parcial (falas do dono, conclusão e buscas dirigidas) |
