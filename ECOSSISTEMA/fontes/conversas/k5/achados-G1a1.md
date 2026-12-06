# Achados — subfatia G1a1 (Promo Finance / financeiro-fiscal / Tributus — conversas, 1ª metade) — 06/12/2026

Fonte: `indice-G1a1.tsv` (293 linhas, ~2,24 M tokens). Período coberto: mai/2025 → nov/2026, quase tudo Claude conta Ti01 (Abner, coordenador de TI) e Adm01 (dono).
Código conferido só por leitura em `origin/main` (Promo_Finance_V2 `068ff6501`, 06/12/2026; Departamento_Pessoal_V3). Nenhuma escrita, SQL ou MCP de escrita.

## 1. Cobertura

| Medida | Número |
|---|---|
| Itens na subfatia | **293** (279 `conversa`, 14 `artefato`) — 213 arquivos distintos (o índice repete o mesmo arquivo com 2–3 classificações) |
| Marcados | **170** itens = 132 arquivos (122 conversas + 10 pastas de artefato), ~1,10 M tokens |
| Lidos (conversas marcadas) | **122 conversas**: resumo do próprio Claude no topo do arquivo + todas as mensagens do dono até a 14ª de cada conversa (cortadas em 450 caracteres; blocos de código colados pulados). Leitura dirigida na íntegra (busca por decisão/trecho) em 9: G1-0021, 0022, 0023, 0046, 0057, 0227, 0246, 0287, 0288. **Limite declarado:** em conversas com mais de 14 mensagens do dono (ex.: G1-0234 com 455, G1-0268 com 565) as mensagens seguintes não foram lidas uma a uma; o resumo do Claude cobre o desfecho. |
| Artefatos | 2 lidos integral pelo conector (G1-0003 "Mapa de implementação — regras do Bitrix por aplicativo", Doc de 26/11; G1-0009 "Auditoria Promo Finance V2", 02/09). As pastas no Acervo estão **vazias** (conteúdo não exportado). G1-0000 (conta Adm01) não abre ("not found"). G1-0001/0002/0004..0008 contados pelo resumo (regras do Bitrix já consolidadas em `REGRAS-PAGAMENTO-FORNECEDOR.md` e no manual). |
| Contados por padrão (não marcados) | **123** itens: 111 conversas de Google Apps Script mai–nov/2025 (planilhas de contas a pagar, ordens de compra, frete, parcelas, painel de vendas — correções de bug e layout, sem decisão de arquitetura); 8 de jul/2026 (gráfico de vendas, arredondamento, fuso horário ×3, 2 e-mails de cobrança/venda à ordem, planilha de cartão de crédito); 4 artefatos Ti02 (relatórios de divergência compra × pagamento). |
| Excluídos | 0 por conteúdo pessoal. Nenhum item jurídico pessoal. |

## 2. Achados (mais graves primeiro)

| código | tipo | gravidade | achado | evidência | efeito no negócio | recomendação executável |
|---|---|---|---|---|---|---|
| G1a1-01 | RISCO | **alta** | **Segredos de produção colados em conversas e nunca confirmados como trocados.** Chave de produção do Asaas (permite PIX de saída) + senha de uma conta de e-mail da empresa; o dono responde "ainda não fiz — vou fazer agora" quando o agente pede a troca. Também: 4 tokens do GitHub, chaves secretas dos bancos do Gifts e do Singu, token de gestão do Supabase + senha do Postgres do Finance V2, segredo de cliente do Bling, chave de API do n8n, segredo da sandbox do Banco Inter, chave anônima do banco `financeiro_promo`. | segredo em `Adm01/2026-03/2026-03-09_analise-api-01_50473f1a.md` (U7, U9, U11); `Adm01/2026-05/2026-05-17_promo-finance-01_7a869bea.md` (U4); `Ti01/2025-12/2025-12-15_descompactar-arquivo-no-github_1334f9f9.md` (U4, U12); `Ti01/2025-12/2025-12-16_finance-hub_447ac2b5.md` (U1); `Adm01/2026-11/2026-11-21_credenciais-do-supabase_f307584c.md` (U1, U2); `Ti01/2026-07/2026-07-28_auditoria-mcp-promo-finance-com-lovable_7bfee25b.md` (25/08, U11); `Ti01/2026-03/2026-03-03_analise-api-01_a9769a3a.md` (U11); `Adm01/2026-03/2026-03-10_automacao-de-pagamentos-asaas-e-bitrix24-via-n8n_f357f4e0.md` (19:19); `Ti01/2025-09/2025-09-17_pix-integration-project-flow_b92aa8b2.md` (resumo); `Ti01/2026-03/2026-03-16_financeiro-01_331ce40a.md` (U1) — todos em `~/Acervo-IA/conversas/claude/` | Quem tiver cópia do acervo ou das exportações pode tirar dinheiro do Asaas e mexer nos bancos de dados | Trocar, nesta ordem: chave Asaas de produção, senha da conta de e-mail, token `sbp_` e senha do Postgres do Finance V2, chaves secretas do Gifts e do Singu, tokens GitHub, Bling, n8n, Inter. Registrar data da troca em `~/projetos/_docs` (sem o valor). Tratar o próprio Acervo-IA como cofre (acesso só do dono) |
| G1a1-02 | RISCO | **alta** | **No Painel Financeiro da VPS (o sistema onde o dinheiro real roda), qualquer usuário logado lê CPF/chave PIX de colaboradores e apaga nota fiscal.** 03/07/2026: o agente criou 4 políticas `USING (true)` para `authenticated` em `financeiro.colaboradores` e `financeiro.emprestimos`. 03/08/2026: o dono pediu "qualquer perfil pode apagar a nota" e o agente deu `GRANT EXECUTE` de `financeiro.apagar_nota_fiscal` (SECURITY DEFINER, sem checar papel) a `authenticated`, depois de alertar o risco. O mesmo Supabase da VPS atende o Zapp Web V3 (schema `zapp`), então os logins do Zapp V3 também são `authenticated`. | `Adm01/2026-07/2026-07-03_permissoes-do-analista-no-schema-financeiro_c125b2df.md` (U4 + resumo); `Ti01/2026-08/2026-08-03_erro-no-supabase-da-atomica_a4cc45ab.md` (U6 "qualquer perfil pode apagar a nota corrija para mim"; chamada `supabase_db_grant ... to_role authenticated`); manual v1.1 linha 4139 (banco da VPS guarda `financeiro`, `vendas`, chaves PIX de fornecedores e `zapp`). Estado atual no banco: **NÃO VERIFICADO** (proibido SQL) | Vazamento de dado pessoal (LGPD) e perda de nota fiscal sem rastro; a regra errada pode ser copiada para o Finance V2 na absorção (plano-D30) | No Painel: trocar `USING (true)` por checagem de papel em `financeiro.app_usuarios`; tirar o GRANT da função de apagar NF e permitir só "cancelar" com papel Financeiro + motivo. No Finance V2: registrar como regra de absorção **"não herdar"**: NF nunca é apagada, só cancelada dentro das 24 h, com trilha |
| G1a1-03 | CONTRADIÇÃO | **alta** | **Cinco sistemas financeiros construídos em paralelo em 18 meses**, cada um refazendo contas a pagar/receber, NF e conciliação: (1) planilhas + Apps Script (mai/2025 → ainda alimentam "Pagamentos Diários" em jun/2026); (2) SPAs FINANCEIRO-CP/CR/Controladoria no Bitrix + n8n (set/2025 → mar/2026; o dono em 04/12/2025: "está falho, não está funcional"); (3) finance-hub + banco `financeiro_promo` `xyykivpcdbfukaongpbw` (dez/2025 → mar/2026, hibernado); (4) Painel Financeiro da VPS (mai → nov/2026, o que a empresa usa); (5) Promo Finance V2 (Lovable → `bwwbeyolnnzppeuhgkcd`): em 02/09/2026 tinha **0 linhas de negócio** e não emite NF. | `Ti01/2026-01/2026-01-02_migracao-de-ids-de-planilhas-por-ano_720e1a28.md`; `Ti01/2026-06/2026-06-18_implementar-modulo-de-pagamentos-diarios-com-sincronizacao_f802938c.md` (U1: sincronizar da planilha `1X6c…`); `Ti01/2025-12/2025-12-04_analise-comparativa-…_27eb7ab6.md` (U4, 22:14); `Ti01/2026-03/2026-03-16_financeiro-01_331ce40a.md`; artefato G1-0009 (auditoria 02/09: "0 linhas de negócio em produção"); `Adm01/2026-11/2026-11-21_analise-do-sistema-promo-finance-v2_f3ea0f91.md` (resumo: "does not emit invoices at all") | Retrabalho repetido e regras de negócio espalhadas; a equipe opera no sistema que vai ser desligado | Congelar evolução do Painel da VPS (só correção). Abrir no Finance V2 uma lista "regras do Painel a absorver" item a item (D30), com origem em cada conversa do Painel desta subfatia (ver G1a1-14). Nada de novo sistema financeiro fora do Finance V2 |
| G1a1-04 | FALHA | **alta** | **O código do sistema financeiro real não está versionado.** O Painel Financeiro é editado na máquina local (`D:/Projetos/promo-financeiro`) e não é commitado; as cópias na VPS estão desatualizadas. O padrão de trabalho é "me mande o passo a passo que faço local / não comite". | `Ti01/2026-06/2026-06-18_implementar-modulo-de-pagamentos-diarios-…_f802938c.md` (resumo: "edita localmente … sem commitar, portanto os repos no VPS … estão desatualizados"); `Ti01/2026-06/2026-06-27_unificar-pedidos-…_5b246d1c.md` (U1 "não faça nada não comiti"); `Adm01/2026-06/2026-06-27_modulo-de-notas-fiscais-…_ebf76b36.md` (U2); manual v1.1 linha 4152 ("fora dos repositórios") | Se a máquina falhar, perde-se o sistema que emite NF e paga fornecedor; as regras a absorver (D30) não podem ser lidas por agentes | Criar repo privado `Painel_Financeiro_VPS` em `adm01-debug`, subir o estado atual de `D:/Projetos/promo-financeiro` e do painel de cotações como arquivo (somente leitura), com `.env` fora; daí em diante mudança só por PR |
| G1a1-05 | LACUNA | **alta** | **O banco da VPS (Painel Financeiro, vendas, chaves PIX de fornecedores, Zapp V3) está fora da rotina de backup.** A rotina `backup-supabase` lista 26 projetos e nenhum é o AtomicaBR. A VPS caiu por desligamento do hipervisor em 07/07/2026 e chegou a 100% de disco em 24/08/2026 (runners do GitHub). O manual já registra "sem backup externo" (linha 5458); a evidência nova é a lista do backup. | `~/projetos/backup-supabase/projetos.json` (26 nomes, nenhum AtomicaBR); `Ti01/2026-07/2026-07-07_portainer-mcp-e-lentidao-do-supabase_0baf1b64.md` (resumo); `Ti01/2026-08/2026-08-24_promo-finance-v2-02_8977dade.md` (resumo: disco 100%, ~80 GB de cache dos runners) | Uma falha de disco apaga ~3.281 vendas, ~1.278 NFs, ~2.960 pagamentos e as chaves PIX validadas | Incluir os schemas `financeiro`, `vendas` (e a tabela de chaves PIX) do Supabase da VPS na rotina `backup-supabase` (pg_dump diário, cópia fora da VPS) e fazer 1 teste de restauração; limpar o cache dos runners por rotina |
| G1a1-06 | CONTRADIÇÃO | **alta** | **Pagamentos automáticos a fornecedor montados no n8n sem as travas do dono (A9/A10).** (a) mar/2026: PIX de saída pelo Asaas disparado ao mover o card da SPA 1136 no Bitrix ("O PIX AUTOMÁTICO É PARA MIM REALIZAR PAGAMENTOS"), 4 fluxos ativados e aprovados; (b) nov/2025: fluxo n8n que paga boleto/PIX por Inter, Sicoob, Asaas, Transfeera e Celcoin, por empresa, com tokens no Redis; (c) planilhas 2025: tipo de chave PIX "OUTROS sem validação" e fornecedor editável na hora de pedir pagamento. Nenhum confere chave validada/titular = CNPJ, espera de 24 h, videochamada ou alçada R$ 5.000. | `Adm01/2026-03/2026-03-10_automacao-de-pagamentos-asaas-e-bitrix24-via-n8n_f357f4e0.md` (U2, U4, 15:21 "APROVADO", 15:34 "Ativar 4 toggles"); `Ti01/2025-11/2025-11-25_analise-de-fluxo-de-pagamento-de-boletos_fed6b271.md`, `…/2025-11-26_renomear-nos-com-funcoes_924c262a.md`, `…/2025-11-28_erro-de-autorizacao-…_b1fbcf99.md`; `Ti01/2025-06/2025-06-04_pix-payment-key-sidebar-masking_1724deeb.md` (U7); `Ti01/2025-07/2025-07-08_supplier-selection-in-purchase-orders_c59bfa68.md` (U1). Se ainda estão ativos: **NÃO VERIFICADO** | Um card movido por engano ou uma chave trocada paga terceiro sem dupla checagem — risco já vivido pela empresa (dono, 04/12/2025: houve desvio de valor elevado) | Listar no n8n os fluxos de saída de dinheiro (Asaas `asaas-financial`, "[1] Financeiro - recebe ordem", pagamento de boletos) e desligar o PIX de saída por card até o Finance V2 ter A9/A10; enquanto existir, exigir no fluxo a chave cadastrada e validada |
| G1a1-07 | CONTRADIÇÃO | **alta** | **IA do financeiro fora do Fator X — e presa ao Lovable que o dono está abandonando.** 17 funções do Finance V2 chamam `ai.gateway.lovable.dev` com `LOVABLE_API_KEY`; a chave não existe no Finance V2 ("sem elas … as funções de IA não funcionam", 11/11); o dono declarou o abandono do Lovable em 24/08. Fora do Finance: classificação de NCM por Gemini direto no n8n (mai/2026, grava NCM em `vendas.produtos_ncm_mapa` do Painel — 4ª cópia de NCM, dono é o Gifts); bot "Lia" antigo no n8n + Gemini lendo planilhas pelo chat do Bitrix (abr/2026), sem controle visível de quem pergunta. | `git grep ai.gateway.lovable.dev origin/main -- supabase/functions` em Promo_Finance_V2 (17 funções, ex.: `expert-agent`, `conciliacao-ia`, `copilot-tributario`, `processar-nf-ocr`, `whatsapp-ia-proativo`); `Adm01/2026-11/2026-11-11_credenciais-do-projeto-promo-finance-v2_e3046e2e.md`; `Ti01/2026-08/2026-08-24_promo-finance-v2-01_2f2a82b7.md` (U1); `Adm01/2026-05/2026-05-26_correcoes-no-workflow-de-classificacao-ncm_132d6bb2.md`; `Ti01/2026-05/2026-05-27_buscar-pedido-sem-codigo-de-produto_276cd54b.md`; `Ti01/2026-04/2026-04-21_conversa-vazia_6dc3bf00.md` (Gemini ×44, Google Sheets ×30) | Funções de IA mortas no Finance; NCM decidido por IA sem dono do produto; dado financeiro respondido a qualquer um no chat | Finance V2: trocar as 17 chamadas por chamada ao `llm-gateway` do Fator X (um agente por função). NCM: agente do Fator X que propõe e o **Gifts** grava. Lia antiga: desligar quando a Lia do Fator X (FI-50) entrar; até lá, restringir aos usuários do Financeiro/Diretoria |
| G1a1-08 | RISCO | **alta** | **Modelo fiscal "fatura em RR, despacha em SP" apontado como irregular.** No caso Medcof, o agente (como contador) concluiu que as duas notas soltas (João Batista-RR vende; Brasil Marcas-SP despacha) **não são venda à ordem válida**: a nota de RR documenta uma circulação que fisicamente não existe e, se a compra entra no CNPJ de RR com benefício e a mercadoria nunca vai a RR, o risco aumenta. Propôs dois caminhos (venda à ordem com 3 notas amarradas 6.119/6.923/6.120, ou tudo pela Brasil Marcas). O manual trata a venda à ordem só como conflito do Sicoob (DD-26). | `Adm01/2026-08/2026-08-21_estrutura-de-duas-empresas-para-faturamento-e-despacho_69dc74b7.md` (linhas 33–56); `Adm01/2026-08/2026-08-14_cfops-para-notas-de-venda-entre-estados_9a2b5030.md`; `Ti01/2026-07/2026-07-20_esclarecimento-sobre-operacao-de-venda-a-ordem_5f1230c8.md`; manual v1.1 linhas 744, 5610 (DD-26) | Autuação de ICMS e glosa de benefício; cliente recusa a nota | Levar ao contador da empresa a pergunta do caso Medcof e registrar o parecer como decisão do dono. No Finance V2, o 3º modo fiscal da DD-26 deve ser a venda à ordem **de 3 notas amarradas pela chave**; bloquear o modelo de 2 notas soltas |
| G1a1-09 | PROCESSO | **alta** | **Mudanças de banco feitas direto em produção, fora do histórico de migrations.** 09–10/09/2026, Finance V2: 9 crons via `cron.schedule`, 10 constraints, views e funções aplicadas pelo MCP; o cron `sefaz-dfe-dispatcher-15min` (NF-e recebidas da SEFAZ) **não existe em nenhuma migration**. 25/08: "rodar `fix_critical_gaps_v2.sql` no V2" + deploy das 87 funções. No Painel: constraint, políticas, trigger e GRANT alterados pelo MCP (jun–ago/2026). | `Adm01/2026-09/2026-09-09_migracao-de-banco-de-dados-mcp_4962c09d.md` (U3, U5); `git grep sefaz-dfe-dispatcher-15min origin/main -- supabase/migrations` = vazio; `Ti01/2026-07/2026-07-28_auditoria-mcp-…_7bfee25b.md` (U11); `Ti01/2026-06/2026-06-12_erro-de-constraint-ao-liquidar-venda_43bbbd01.md` (resumo) | Recriar o banco a partir do repositório perde a captura de NF-e de entrada e outras peças; o que está no banco não é o que está no código | PR de reconciliação no Finance V2 com o `cron.schedule` do SEFAZ e qualquer diferença do schema-drift; ligar o workflow `schema-drift.yml` como obrigatório |
| G1a1-10 | FALHA | média | **As vendas do Painel nascem de planilhas dos vendedores**, sincronizadas pelo n8n para `vendas.ordens_compra`: um defeito de marca-d'água perdeu 4 pedidos de junho; um pedido duplicado ("1030", R$ 6.000) voltava porque continuava na planilha; a conferência é feita contra "gabaritos" enviados à mão por vendedora; exclusões de pedidos são feitas direto no banco a pedido. | `Adm01/2026-06/2026-06-18_pedidos-de-junho-nao-aparecem-na-tabela_38c75b28.md` (U1, U9–U12); `Adm01/2026-06/2026-06-01_buscar-pedido-c6-778-em-vendas-unificadas_bfc8b7a4.md` (U2–U4); `Ti01/2026-06/2026-06-13_status-de-pedidos-com-nota-fiscal-…_c20550c2.md` (U12–U14) | Base de títulos que vai migrar (D31) tem erros de origem; comissão e faturamento calculados sobre dado duplicado | Antes da D31, conciliar pedido a pedido Painel × Champions × NF emitida; marcar como "excluído" (não apagar) o que sair; desligar a sincronização de planilha quando o Champions virar a origem do pedido |
| G1a1-11 | RISCO | média | **A trilha de quem emitiu cada NF foi reescrita no banco.** 16 NFs sem emissor atribuídas por UPDATE a um analista (18/07); 70 NFs "manuais" transferidas de um analista para outra a pedido (28/06); o campo gravava e-mail em vez de pessoa. | `Ti01/2026-07/2026-07-18_notas-fiscais-emitidas-manualmente-sem-usuario_fb9768c7.md`; `Adm01/2026-06/2026-06-27_modulo-de-notas-fiscais-inserindo-solicitante-incorretamente_ebf76b36.md` (U9–U11) | Indicador "quem mais emitiu" e responsabilização por nota errada deixam de valer | Finance V2: emissor = usuário logado (identidade do DP V3), imutável; correção só por "ajuste de atribuição" com motivo e autor |
| G1a1-12 | LACUNA | média | **Venda entregue e não faturada por ~7 meses**: 250 sacolas entregues ao Sicoob com simples remessa em 23/12/2024, achada só numa auditoria em jul/2026 ("fragilidades do nosso financeiro"). Confirma a necessidade do relatório "entregue sem faturamento" (DD-42), ainda **[A CONSTRUIR]**. | `Ti01/2026-07/2026-07-27_regularizacao-de-venda-nao-faturada-ao-sicoob_f51c9dec.md` (U1); manual v1.1 linha 749 | Receita não cobrada e risco fiscal da remessa sem venda | Construir no Finance V2 o saldo "a faturar" por pedido e o aviso semanal pelo Zapp; rodar uma vez no Painel atual para achar outras remessas sem venda |
| G1a1-13 | CONTRADIÇÃO | média | **O Finance V2 tem identidade própria (SSO, servidor SCIM, MFA, `login_attempts`)**, enquanto a decisão é DP V3 provisionar/revogar acessos e login pelo Google Workspace (plano-D36). O DP V3 não tem nenhuma referência ao Finance. O manual não cita o SCIM do Finance. | `Promo_Finance_V2` `origin/main`: `supabase/functions/scim-server`, `sso-initiate`, `sso-callback`, `sso-logout`; artefato G1-0009 (dimensão Autenticação); `git grep -i "scim\|promo.?finance" origin/main` em Departamento_Pessoal_V3 = 0 resultados no código | Demitido no DP continua com acesso ao sistema que paga | Ligar o Finance ao evento `acesso.provisionar/revogar` do DP V3; desligar o SCIM/SSO próprio (ou apontá-lo para o DP); acrescentar ao manual |
| G1a1-14 | LACUNA | média | **Regras do Painel Financeiro que nasceram nas conversas e não estão no manual**: "Envio Único" e "Envio c/ Desconto" concluem o pedido mesmo com saldo; venda vai para "Atrasados" se **qualquer** parcela vencer; liquidação por desconto (`forma_pagamento = DESCONTO`) não conta como dinheiro recebido; kit controlado por tipo de nota (remessa × faturamento); aumento de valor unitário pelo comprador exige motivo e aprovação do Financeiro; NF de pedidos unificados gera **1 boleto para N parcelas** (o dono avisou que a conciliação não acha). | `Ti01/2025-08/2025-08-21_envio-unico-order-status-workflow_cbdeb4bf.md`; `Ti01/2026-06/2026-06-12_erro-de-constraint-ao-liquidar-venda_43bbbd01.md` (U6); `Adm01/2026-11/2026-11-07_nota-de-simples-remessa_d425e74a.md` (U9, U10); `Ti01/2026-07/2026-07-01_validacao-de-preco-unitario-…_23a598e8.md` (U1); `Ti01/2026-06/2026-06-27_unificar-pedidos-…_5b246d1c.md` (U8). `grep "Envio Único"` no manual = 0 | Ao trocar o Painel pelo Finance, regras somem e a operação reclama | Acrescentar estas 6 regras à lista de absorção (D30) no manual (P36/P40) e como critérios de aceite no Finance V2; conciliação aceitando 1 boleto ↔ N parcelas |
| G1a1-15 | CONTRADIÇÃO | média | **Cadastro de colaboradores (CPF, chave PIX, departamento, cidade, tipo de contrato) criado no Painel Financeiro**, populado por planilha (53 com contrato preenchido em massa como "CONTABILIDADE"), para vales e empréstimos. O manual registra os vales em dois bancos, mas não esta cópia do cadastro de pessoas. | `Ti01/2026-06/2026-06-13_modulo-de-vales-e-emprestimos-para-painel-financeiro_f6dd5173.md` (U1 + resumo); manual v1.1 linha 349 | Dado pessoal fora do DP V3 (dono de pessoas) e sem o controle de acesso dele (ver G1a1-02) | Na migração, colaborador vem do DP V3 (Finance guarda só o id); apagar a cópia do Painel só depois de conferida contra o DP |
| G1a1-16 | PROCESSO | média | **Trabalho sobrescrito por force-push e segredos versionados.** Ao espelhar o Finance para o repositório `lalamove-v2-27` ("exclua tudo no destino"), o HEAD anterior `21aefb5b` foi substituído; o próprio agente escreveu "se ninguém tinha clone local, esse conteúdo está perdido". Os arquivos `.env` de produção/staging estavam no histórico e foram copiados junto; no monorepo PROMO-HUB havia 8 `.env` expostos. | `Adm01/2026-05/2026-05-17_promo-finance-01_7a869bea.md` (linha 485; U1, U3); `Ti01/2025-12/2025-12-16_finance-hub_447ac2b5.md` (U13); `git cat-file -t 21aefb5b` em Promo_Finance_V2 e Lalamove_V2 = objeto não existe | Possível perda de trabalho de outro agente; segredos em histórico de 2 repositórios | Procurar `21aefb5b` no GitHub (eventos do repo) e em `refs/arquivo`; se achado, criar tag `arquivo/…`; trocar os segredos dos `.env` antigos (ver G1a1-01) |
| G1a1-17 | LACUNA | média | **Conciliação bancária do Painel depende de casar texto**: Sicoob pelo sufixo "NF-parcela" com 3 formatos de arquivo e zeros à esquerda divergentes; Asaas pelo CNPJ; extratos baixados à mão. No Finance V2, bancos estão **[A CONSTRUIR]** e o Open Finance tem 0 consentimentos. | `Ti01/2026-06/2026-06-11_implementacao-do-modulo-de-conciliacao-bancaria_48dd4952.md` (U1 + resumo); manual v1.1 linha 4434 | Recebimento não baixado ou baixado no título errado | No Finance V2, conciliar pelo id do boleto/cobrança emitido pelo próprio sistema (nosso número / id Asaas), não pelo número da NF; importar os 3 layouts do Sicoob como fonte de teste |
| G1a1-18 | LACUNA | média | **Conferência de recebimento por volume, não por unidade.** Caso Medcof: faltaram 912 unidades de doce; a NF do fornecedor dizia 350 volumes, chegaram 233 e o "detalhamento de remessa" enviado depois somava 246. | `Adm01/2026-08/2026-08-28_identificar-discrepancia-de-doces_0bec6ea2.md` (U4–U8 + resumo) | Perda absorvida pela empresa e cliente sem explicação documentada | No Estoki, recebimento por unidade quando a unidade de venda difere da caixa (display × caixa), com divergência abrindo ocorrência de fornecedor (OCF, retém o saldo — regra A4) |
| G1a1-19 | PROCESSO | média | **Custo alto de tokens e erros por "copiar e colar".** O desenvolvimento do Painel foi feito colando arquivos de 2.500 linhas e recebendo "passo a passo" para aplicar à mão: conversas de 1,1 a 2,2 milhões de caracteres (G1-0033, G1-0261, G1-0266), erros de TypeScript em cascata por colagem incompleta; no finance-hub, 455 mensagens de "modo turbo infinito" e nota "S+ 99/100" enquanto o build só passava porque o `tsc` foi tirado do script. | `Adm01/2026-06/2026-06-03_integracao-de-notas-fiscais-com-painel-de-cotacao_7aa5c98e.md` (2,24 M caracteres, 253 mensagens do dono); `Ti01/2026-06/2026-06-18_…_f802938c.md` (resumo: "erros TypeScript em cascata causados por paste incompleto"); `Ti01/2026-01/2026-01-20_finance-hub-melhoria-codigo-02_03c0712c.md` (resumo: build trocado para `vite build` para pular a checagem); `Ti01/2025-12/2025-12-30_finance-hub-melhoria-codigo-01_acd0aab1.md` | Gasto de tokens e de tempo; "pronto" que não está pronto | Trabalho em repositório com worktree e PR (regras §1/§4); nenhuma nota de qualidade sem build + typecheck + testes rodados |
| G1a1-20 | PROCESSO | média | **Ferramentas de acesso ao banco (workers MCP) sem versão e com o mesmo defeito em série**: o worker do Finance só existia publicado (não no GitHub); 12 workers irmãos com código idêntico e os mesmos 3 erros de SQL; o worker do n8n perdia o segredo a cada republicação. | `Ti01/2026-08/2026-08-24_promo-finance-v2-02_8977dade.md` (U4 itens 2–3); `Adm01/2026-03/2026-03-10_automacao-…_f357f4e0.md` (resumo, "Tool Knowledge"); `ls ~/projetos/_mcp` (só `lovable-mcp-server-restored`, `mcp-frota`) | Agentes leem dado errado e ninguém consegue corrigir os 12 de uma vez | Repositório único dos workers MCP em `~/projetos/_mcp`, com deploy por CI e segredo via `wrangler secret`, nunca por placeholder |
| G1a1-21 | LACUNA | baixa | **Banco de origem do Finance no Lovable (`lszcmoymovkpckehlagr`) não aparece no manual nem no backup**; a última auditoria (10/09) fechou "ÍNTEGRA, 0 P1", mas a de 28/07 tinha achado tabelas fiscais e funções não migradas. | `Adm01/2026-09/2026-09-09_migracao-…_4962c09d.md` (U11); `Ti01/2026-07/2026-07-28_auditoria-mcp-…_7bfee25b.md` (U7); `grep lszcmoy` no manual e em `backup-supabase/projetos.json` = 0 | Desligar o Lovable sem registro pode perder o que só ficou lá | Registrar o banco na lista "zero perda" (Parte 2.6) com a data da auditoria ÍNTEGRA; tirar um dump final antes de cancelar a conta |
| G1a1-22 | LACUNA | baixa | **Regras de fornecedor importador e crédito com fornecedor tratadas fora do sistema**: condições comerciais SPOT 2025-26 (pagamento, prazos de gravação, ICMS-ST SP × outros estados) analisadas só em conversa; crédito XBZ controlado por PDF (relação incompleta gerou cobrança de R$ 89,43). | `Adm01/2025-10/2025-10-04_commercial-conditions-for-2025-26_82b1b9dd.md`; `Adm01/2026-09/2026-09-25_verificacao-soma-pedidos_2ad5af1b.md`; Supply tem tabelas de crédito (`20260321004207_…sql`), uso NÃO VERIFICADO | Pagamento ou crédito errado com importadora | Cadastrar no Supply, na ficha do fornecedor (Singu), a condição de pagamento da importadora (A5) e lançar o crédito XBZ no saldo do fornecedor (B7) |

**Decisões superadas (não são falha):** contas a receber/pagar dentro do Bitrix (nov/2025–mar/2026) e "criar SPAs novas do zero" (04/12/2025) — superadas pela saída do Bitrix; bot de vale no Bitrix por n8n (27/10/2025) — superado pelo bot de vale no Fator X; alçada "acima de R$ 3.000" no mapa de 26/11 (G1-0003, R6) — superada pela A8/A9 (06/12); "Finance envia o comprovante ao fornecedor" no mesmo mapa — revogado (B2); "empresa não trabalha com estoque, modelo tipo drop shipping" (06/08/2025, G1-0187) — superado pelo Estoki.

## 3. O que deu certo

- A auditoria de 02/09 (G1-0009) achou funções públicas sem identidade, CORS `*`, limites de cobertura falsos e `strict` desligado — **hoje corrigido** no `origin/main`: guardas `exigirChamadaInterna`/`exigirPapel` nas funções, CORS por lista (`_shared/cors.ts:115`), cobertura 66/58/59/65 (`vitest.config.ts:74-79`), `"strict": true` (`tsconfig.json:24`).
- Reforma Tributária: as alíquotas fabricadas (8,8%) viraram fonte única de cronograma (PRs #492, #493, #495 mergeadas) logo depois da análise contra o código oficial da Receita (G1-0061).
- O dono decidiu cedo por **chave PIX validada, alçada e trava de duplicidade** (planilhas 2025, mapa de 26/11) — a regra existe; falta o código (G1a1-06).
- Conferências de faturamento linha a linha (Sicoob Unicentro, Medcof, gabaritos por vendedora) acharam diferenças exatas (R$ 6.000, R$ 275, R$ 89,43): o método serve de teste de aceite para a migração D31.
- Agentes avisaram o risco antes de executar (GRANT de apagar NF; perda no force-push) — falta o passo de **parar** quando o risco é alto.

## 4. Lista dos marcados (170)

| id | por que foi marcado |
|---|---|
| G1-0000 | artefato: regras do Bitrix → apps / auditoria do Finance (decisão, arquitetura) |
| G1-0001 | artefato: regras do Bitrix → apps / auditoria do Finance (decisão, arquitetura) |
| G1-0002 | artefato: regras do Bitrix → apps / auditoria do Finance (decisão, arquitetura) |
| G1-0003 | artefato: regras do Bitrix → apps / auditoria do Finance (decisão, arquitetura) |
| G1-0004 | artefato: regras do Bitrix → apps / auditoria do Finance (decisão, arquitetura) |
| G1-0005 | artefato: regras do Bitrix → apps / auditoria do Finance (decisão, arquitetura) |
| G1-0006 | artefato: regras do Bitrix → apps / auditoria do Finance (decisão, arquitetura) |
| G1-0007 | artefato: regras do Bitrix → apps / auditoria do Finance (decisão, arquitetura) |
| G1-0008 | artefato: regras do Bitrix → apps / auditoria do Finance (decisão, arquitetura) |
| G1-0009 | artefato: regras do Bitrix → apps / auditoria do Finance (decisão, arquitetura) |
| G1-0014 | desenho de compras/financeiro no Bitrix (decisão superada) |
| G1-0015 | pesquisa de API (Bling/Transfeera) para pagamento/NF |
| G1-0016 | pesquisa de API (Bling/Transfeera) para pagamento/NF |
| G1-0017 | vale por bot no Bitrix (regra do vale; superada pelo Fator X) |
| G1-0018 | arquitetura de conciliação 3 CNPJs × 5 bancos |
| G1-0019 | condições comerciais SPOT (pagamento a importadora, A5) |
| G1-0020 | desenho de compras/financeiro no Bitrix (decisão superada) |
| G1-0021 | Asaas: PIX automático a fornecedor, segredos colados (pagamento, segurança) |
| G1-0022 | Asaas: PIX automático a fornecedor, segredos colados (pagamento, segurança) |
| G1-0023 | espelhamento do repo do Finance com force-push (perda, segredos .env) |
| G1-0024 | classificação de NCM por Gemini no n8n (IA fora do Fator X, fiscal) |
| G1-0025 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0026 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0027 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0028 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0029 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0030 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0031 | dados de vendas do Painel (sincronismo com planilhas, exclusões no banco) |
| G1-0032 | dados de vendas do Painel (sincronismo com planilhas, exclusões no banco) |
| G1-0033 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0034 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0035 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0036 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0037 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0038 | dados de vendas do Painel (sincronismo com planilhas, exclusões no banco) |
| G1-0039 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0040 | RLS aberta a qualquer autenticado (colaboradores/empréstimos) + aprovação de valor |
| G1-0041 | RLS aberta a qualquer autenticado (colaboradores/empréstimos) + aprovação de valor |
| G1-0042 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0043 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0044 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0045 | estrutura fiscal RR × SP / venda à ordem (risco fiscal) |
| G1-0046 | estrutura fiscal RR × SP / venda à ordem (risco fiscal) |
| G1-0047 | viabilidade de templates no Finance V2 (retrabalho visual) |
| G1-0048 | falta de 912 unidades: conferência de recebimento × NF de fornecedor |
| G1-0049 | falta de 912 unidades: conferência de recebimento × NF de fornecedor |
| G1-0050 | plano de contas e DRE |
| G1-0051 | plano de contas e DRE |
| G1-0052 | migração Lovable → Finance V2 com DDL direto em produção |
| G1-0053 | crédito com fornecedor XBZ (B7) |
| G1-0054 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0055 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0056 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0057 | credenciais do Finance V2; chaves secretas de Gifts/Singu (segurança) |
| G1-0058 | Finance V2: NF desligada, Reforma Tributária, Receita Federal (fiscal) |
| G1-0059 | Finance V2: NF desligada, Reforma Tributária, Receita Federal (fiscal) |
| G1-0060 | credenciais do Finance V2; chaves secretas de Gifts/Singu (segurança) |
| G1-0061 | Finance V2: NF desligada, Reforma Tributária, Receita Federal (fiscal) |
| G1-0062 | auditoria de vendas em planilha (controle de acesso) |
| G1-0081 | trava de pagamento em duplicidade (planilhas 2025) |
| G1-0082 | trava de pagamento em duplicidade (planilhas 2025) |
| G1-0088 | chave PIX 'OUTROS sem validação' na solicitação de pagamento |
| G1-0089 | chave PIX 'OUTROS sem validação' na solicitação de pagamento |
| G1-0107 | pagamento de frete/extra a motorista com chave PIX (planilhas) |
| G1-0117 | pagamento de frete/extra a motorista com chave PIX (planilhas) |
| G1-0129 | fornecedor editável na solicitação de pagamento |
| G1-0130 | fornecedor editável na solicitação de pagamento |
| G1-0156 | fornecedor editável na solicitação de pagamento |
| G1-0157 | fornecedor editável na solicitação de pagamento |
| G1-0160 | incongruências/fluxo de pagamentos restantes (planilhas) |
| G1-0161 | incongruências/fluxo de pagamentos restantes (planilhas) |
| G1-0162 | incongruências/fluxo de pagamentos restantes (planilhas) |
| G1-0163 | incongruências/fluxo de pagamentos restantes (planilhas) |
| G1-0168 | notificação de pagamento via n8n → Bitrix |
| G1-0186 | sistema comercial paralelo (Supabase, ago/2025) |
| G1-0187 | sistema comercial paralelo (Supabase, ago/2025) |
| G1-0188 | Odoo multiempresa para NF (alternativa avaliada) |
| G1-0189 | Odoo multiempresa para NF (alternativa avaliada) |
| G1-0190 | Odoo multiempresa para NF (alternativa avaliada) |
| G1-0191 | dashboard de ordens de compra (fonte: planilhas de vendedores) |
| G1-0192 | dashboard de ordens de compra (fonte: planilhas de vendedores) |
| G1-0193 | regra 'Envio Único' conclui pedido com saldo |
| G1-0194 | contas a receber/boleto/NF no Bitrix via n8n |
| G1-0195 | contas a receber/boleto/NF no Bitrix via n8n |
| G1-0196 | contas a receber/boleto/NF no Bitrix via n8n |
| G1-0197 | PIX/boleto Banco Inter via n8n (segredos de sandbox) |
| G1-0198 | contas a receber/boleto/NF no Bitrix via n8n |
| G1-0199 | PIX/boleto Banco Inter via n8n (segredos de sandbox) |
| G1-0200 | contas a receber/boleto/NF no Bitrix via n8n |
| G1-0201 | contas a receber/boleto/NF no Bitrix via n8n |
| G1-0202 | PIX/boleto Banco Inter via n8n (segredos de sandbox) |
| G1-0203 | PIX/boleto Banco Inter via n8n (segredos de sandbox) |
| G1-0204 | emissão de NF-e Bling via n8n (3 empresas emissoras) |
| G1-0207 | prazos de download de XML de NF de entrada |
| G1-0208 | fluxo n8n de pagamento de boletos/PIX em 5 bancos (pagamento) |
| G1-0210 | fluxo n8n de pagamento de boletos/PIX em 5 bancos (pagamento) |
| G1-0211 | fluxo n8n de pagamento de boletos/PIX em 5 bancos (pagamento) |
| G1-0212 | fluxo n8n de pagamento de boletos/PIX em 5 bancos (pagamento) |
| G1-0213 | fluxo n8n de pagamento de boletos/PIX em 5 bancos (pagamento) |
| G1-0214 | inventário do Bitrix (146 SPAs) |
| G1-0215 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0216 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0217 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0218 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0219 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0220 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0221 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0222 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0223 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0224 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0225 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0226 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0227 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0228 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0229 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0230 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0231 | benchmarking e requisitos do financeiro; Bitrix 'falho' (decisão) |
| G1-0232 | monorepo Lovable, .env expostos, PATs colados (segurança) |
| G1-0233 | monorepo Lovable, .env expostos, PATs colados (segurança) |
| G1-0234 | finance-hub 'modo turbo' (pronto falso, retrabalho) |
| G1-0235 | sistema de pagamentos em planilha ainda vivo em 2026 |
| G1-0236 | finance-hub 'modo turbo' (pronto falso, retrabalho) |
| G1-0237 | finance-hub 'modo turbo' (pronto falso, retrabalho) |
| G1-0238 | sistema de pagamentos em planilha ainda vivo em 2026 |
| G1-0239 | sistema de pagamentos em planilha ainda vivo em 2026 |
| G1-0240 | emissão de NF-e Bling via n8n (3 empresas emissoras) |
| G1-0241 | API do Banco Central (titular de PIX) |
| G1-0242 | Bling API, segredo colado |
| G1-0243 | banco financeiro_promo (xyykivp) paralelo |
| G1-0244 | auditoria do banco do Gifts (duplicidades, Lovable intermediário) |
| G1-0245 | Tributus (motor tributário) |
| G1-0246 | bot Lia antigo no n8n + Gemini + planilhas (IA fora do Fator X) |
| G1-0247 | bot Lia antigo no n8n + Gemini + planilhas (IA fora do Fator X) |
| G1-0248 | bot Lia antigo no n8n + Gemini + planilhas (IA fora do Fator X) |
| G1-0249 | bot Lia antigo no n8n + Gemini + planilhas (IA fora do Fator X) |
| G1-0250 | bot Lia antigo no n8n + Gemini + planilhas (IA fora do Fator X) |
| G1-0251 | classificação de NCM por Gemini no n8n (IA fora do Fator X, fiscal) |
| G1-0252 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0253 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0254 | faturamento distribuído por P.A. / divisão de NF (fiscal) |
| G1-0255 | faturamento distribuído por P.A. / divisão de NF (fiscal) |
| G1-0256 | faturamento distribuído por P.A. / divisão de NF (fiscal) |
| G1-0257 | faturamento distribuído por P.A. / divisão de NF (fiscal) |
| G1-0258 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0259 | conciliação bancária Sicoob/Asaas no Painel |
| G1-0260 | liquidação por desconto e regra de atrasados (regra a absorver) |
| G1-0261 | vales e empréstimos + cadastro de colaboradores no Painel (DP, LGPD) |
| G1-0262 | dados de vendas do Painel (sincronismo com planilhas, exclusões no banco) |
| G1-0263 | dados de vendas do Painel (sincronismo com planilhas, exclusões no banco) |
| G1-0264 | Pagamentos Diários sincronizados da planilha; código sem commit |
| G1-0265 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0266 | unificação de pedidos e boleto × parcelas (conciliação) |
| G1-0267 | aprovação de aumento de valor unitário; comprovante no Drive |
| G1-0268 | aprovação de aumento de valor unitário; comprovante no Drive |
| G1-0270 | lentidão/queda da VPS (ponto único) |
| G1-0275 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0276 | erro 401 por token expirado no Painel |
| G1-0277 | faturamento distribuído por P.A. / divisão de NF (fiscal) |
| G1-0278 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0279 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0280 | módulo de NF do Painel Financeiro (fiscal, regras a absorver) |
| G1-0281 | emissor de NF reescrito no banco (trilha de auditoria) |
| G1-0282 | emissor de NF reescrito no banco (trilha de auditoria) |
| G1-0286 | venda entregue e não faturada por 7 meses |
| G1-0287 | migração/auditoria Lovable → Finance V2; segredos; VPS 100%; MCP sem versão |
| G1-0288 | GRANT de apagar NF a qualquer perfil (segurança) |
| G1-0289 | GRANT de apagar NF a qualquer perfil (segurança) |
| G1-0290 | migração/auditoria Lovable → Finance V2; segredos; VPS 100%; MCP sem versão |
| G1-0291 | migração/auditoria Lovable → Finance V2; segredos; VPS 100%; MCP sem versão |
| G1-0292 | migração/auditoria Lovable → Finance V2; segredos; VPS 100%; MCP sem versão |
