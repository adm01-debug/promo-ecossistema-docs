# PARCIAL-E1 — K4 Operação · tema fornecedores (APIs, pedido de compra, estoque, pagamento ao fornecedor)

> Analista: Claude (subfatia E1). Data: 06/12/2026. Fonte: `fatia-E1.tsv` (348 itens). Comparado com o manual v1.2 (`capitulos/`), `V2-OPERACAO.md` e o código em `origin/main` (só leitura). **CONCLUÍDO.**
> Sobreposição com a outra metade (E2): o achado K4-E1-07 é o mesmo da nota N2 do `PARCIAL-E2.md` (crédito com fornecedor); o K4-E1-02 complementa a N5 do E2 (chave PIX gravada no Gifts).

## 1. Cobertura

| Medida | Qtd. | Observação |
|---|---:|---|
| Itens na fatia | **348** | 229 conversa, 114 doc-projeto, 3 artefato, 1 projeto, 1 memória |
| Resumos lidos (camada 1) | 348 | todos |
| Marcados (arquitetura / integração / decisão / falha) | **184** | |
| Lidos integral | 9 | curtos: 238, 299, 933, 1727, 1990, 2736, 3581, 7625, 7652 |
| Lidos parcial | 25 | arquivos de 8 KB a 1,1 MB; lidos em blocos + `grep` (decisão, erro, bloqueio, pedido, pagamento) — motivo: tamanho |
| Não lidos (vazios) | 3 | artefatos 505, 513, 514 (pedido de venda C4-629): só existe a pasta `versions/` vazia no Acervo |
| Por padrão | **147** | P1 segredos (varredura automática, só contagem) 12 · P2 análise de API de fornecedor repetida / plano de ligar ao Bitrix (superado) 38 · P3 automação de Compras no Bitrix/n8n e planilhas (superada) 24 · P4 mensagens-modelo a fornecedor 5 · P5 carga/estoque do catálogo em camadas 38 · P6 estudo do site SPOT em versões repetidas 23 · P7 tabelas de preço de gravadoras 5 · P8 checagem de CNPJ 1 · P9 ferramenta falhou 1 |
| Fora do foco K4 | **163** | 149 só catálogo (imagens, cores, categorias, materiais, kits, mapeamento de colunas) + 14 pesquisas avulsas de compra/sourcing (bonés, mochilas, caixas, ZAX etc.) |
| Excluídos | 1 | 2825: conversa vazia ("continue"), sem conteúdo |

## 2. Achados (mais graves primeiro)

| ID | Tipo | Grav. | Achado | Evidência | Efeito no negócio | Recomendação executável |
|---|---|---|---|---|---|---|
| K4-E1-01 | FALHA | alta | **O estoque da XBZ mostrado ao vendedor ficou errado de junho a dezembro, com a rotina dizendo "sucesso".** A atualização de 15 em 15 min grava direto na camada final e pula a padronização, contra a regra do dono de 05/06/2026 ("nada vai para a Gold… só depois de tudo tratado"). Em 08/06 um agente "corrigiu" a função e declarou diferença zero; em 05/12 outra correção mediu que ela lia um campo nunca alimentado: **577 SKUs apareciam disponíveis estando esgotados e 903 esgotados tendo estoque**; o agendamento tinha **0 falhas em 490 execuções**. O manual não registra. | `conversas/claude/Ti01/2026-06/2026-06-05_correcao-02-bronze-spot_38b96b95.md:5556` (regra, 05/06/2026); `conversas/claude/Adm01/2026-06/2026-06-08_xbz-bronze-04_b1dbdaac.md:17,231,801` (grava direto no Gold); `Promo_Gifts_V4 origin/main:supabase/migrations/20261205150000_xbz_stock_fast_sync_quantity_field.sql:4-25` (PR #4472, 05/12). Correção já rodando em produção: NÃO VERIFICADO | Vende item que o fornecedor não tem (a compra falha no P22) e deixa de vender item que tem | **Gifts:** confirmar que a migration de 05/12 foi aplicada; fazer a carga rápida passar pela camada intermediária (regra do dono) e criar conferência diária "estoque exibido × estoque do fornecedor" com alarme (soma ao item 14 da ficha Gifts). **Manual:** registrar em 09 |
| K4-E1-02 | CONTRADIÇÃO | alta | **A chave PIX do fornecedor já tem tabela no Singu, e o manual diz que não tem.** Em 19/03/2026 um agente criou `pix_accounts` direto no banco do Singu pelo MCP e desligou a proteção RLS "para seguir o padrão do CRM"; a migration só entrou no repositório depois, "recuperada da produção". Hoje: RLS ligada, **0 linhas, nenhum uso no código**, e sem os campos da DD-43 (titular = CNPJ, 24 h, vídeo). O manual diz "nenhuma tabela de chave PIX" e cita outra, `supplier_pix_keys`, no banco do Zapp V3; o Finance aceita chave digitada; o Gifts grava PIX em texto livre (E2 N5). **Quatro lugares para a mesma chave.** | `conversas/claude/Adm01/2026-03/2026-03-19_cadastro-de-dados-pix-no-supabase_7f675627.md:375,617-621`; `Singu_V2 origin/main:supabase/migrations/20260319185913_create_pix_accounts_table.sql:1-9`; `Singu_V2 origin/main:inventario/estado/banco.json:6430-6440`; manual `A-CATALOGO-DE-SISTEMAS.md:394,2709`, `B-MATRIZ-DE-INTEGRACOES.md:177` | Pagamento em chave errada ou trocada sem a checagem que o dono exigiu (golpe de troca de PIX) | **Singu:** usar `pix_accounts` como a única tabela, acrescentando validação de titular = CNPJ, histórico de trocas, 24 h e link do vídeo; **Finance:** pagar só por `pix_id`; arquivar `supplier_pix_keys` e o PIX do Gifts. **Manual:** corrigir A-394 e B-177 |
| K4-E1-03 | RISCO | alta | **A única integração de pedido que funciona (XBZ no Supply) depende de rotas não documentadas do portal, com login e senha do comprador.** O cliente usa `/api/ruiz/` e `/api/carrinho/` e deixa a API oficial (36 consultas/dia) "apenas como fallback". As rotas foram achadas por engenharia reversa do portal em 08/03/2026, depois do bloqueio do IP do servidor, com proposta de proxy no Cloudflare para "contornar o bloqueio". O próprio código registra que um atalho "morreu" em nov/2026. Contraria a regra "nunca login-robô" do manual, que só é aplicada à SPOT. | `Promo_Supply_V2 origin/main:supabase/functions/_shared/xbz_client.ts:4-15,303-351`; `conversas/claude/Ti01/2026-03/2026-03-08_analise-api-02_9b03d3a8.md:15,112,200,601`; manual `03-JORNADA-DO-PEDIDO.md:209` (C3-C08). Ligação com a parada de 04/12 (V2-OP-14): NÃO VERIFICADO | A XBZ muda o portal ou bloqueia o cadastro e a compra/espelho para sem aviso | **Compras/Diretoria:** pedir à XBZ acesso oficial ao que hoje vem das rotas internas (ou liberação do IP); **Supply:** marcar a dependência como risco na ficha, com alarme quando a resposta mudar de formato. **Manual:** estender a regra C3-C08 à XBZ |
| K4-E1-04 | LACUNA | alta | **Terceiro caminho de compra fora dos sistemas: servidores MCP por fornecedor, sem dono no manual e sem clone em `~/projetos`.** Workers no Cloudflare para SPOT (`spot-mcp`: 28 rotas do portal, carrinho/frete atrás de uma chave de liga-desliga e um roteiro de pedido pelo n8n), Só Marcas (3 repositórios, com extensão de navegador que copia a sessão do portal, que tem CAPTCHA) e Asia (`asia-import-mcp`). Na mesma sessão da Só Marcas um agente gravou 2.326 linhas direto no banco de produção do catálogo; em 07/06 outro abriu a tabela de sessões do portal para a chave pública (já revertido: hoje só a chave de serviço). | `gh repo view adm01-debug/spot-mcp` e `somarcas-mcp-server` (privados, último commit 18/08/2026); `conversas/claude/Ti01/2026-06/2026-06-04_evolucao-da-api-da-spot_576b513f.md:13-21,99`; `conversas/claude/Ti01/2026-06/2026-06-04_transformando-api-em-mcp-avancado_57682b29.md:15,160,333`; `conversas/claude/Ti01/2026-06/2026-06-07_so-marcas-bronze-03_877a6169.md:8341-8376`; `Promo_Gifts_V4 origin/main:supabase/baseline/20261205023000_baseline_schema.sql:112152`; segredo em `…57682b29.md:321` | Pedido pode sair por um caminho que nenhum sistema registra; credencial de portal em servidor sem dono | **Dono/Supply:** decidir se os MCPs de fornecedor viram parte do Supply (único que fala com fornecedor) ou são desligados; clonar em `~/projetos` os que ficarem. **Manual:** incluir na ficha do Supply e na matriz |
| K4-E1-05 | RISCO | alta | **Chave de administrador do banco do catálogo/Gifts copiada em 124 conversas e a do Singu em 13.** Contagem feita lendo só o "papel" e o "projeto" de cada token, sem copiar nenhum. O manual lista os **projetos** com segredo, não as conversas, e não diz se a chave já foi trocada. | Ex.: `conversas/claude/Ti01/2026-01/2026-01-02_gift-store-02_aace3bd5.md` (catálogo); `conversas/claude/Ti01/2026-03/2026-03-01_credenciais-02_7c2c16e9.md` (Singu); manual `09-ESTADO-REAL-E-PLANO.md:194`. Rotação: NÃO VERIFICADO | Quem tiver o backup das conversas lê, altera e apaga o catálogo e o cadastro de empresas | **TI:** trocar as chaves de serviço do catálogo e do Singu (se ainda não foi) e registrar a data; **Manual:** acrescentar "conversas Ti01 jan–mar/2026" à linha 194 |
| K4-E1-06 | CONTRADIÇÃO | média | **Dois caminhos de pedido ao fornecedor ligados ao mesmo tempo (n8n + Bitrix e Supply), e o manual omite o cancelamento da SPOT.** Ativos no n8n: `Cancelar Pedido SPOT`, `Atualizar Status Pedidos SPOT`, `Cancelar Pedido XBZ via Bitrix24` (criados em 10–11/03/2026 a partir do cartão do Bitrix). O Supply tem cliente SPOT próprio (criar, listar, status; sem cancelar) e XBZ (cancela). O manual diz que o cancelamento automático "só cancela na XBZ". Atenuante: as SPAs de Compras do Bitrix estão sem movimento desde 01/11 (`08-BITRIX24-DE-PARA.md:132`). | `validacao/n8n/lista-200-nome-asc.tsv` (id `sZioc7vi6y9h7Sg2`, ativo); `conversas/claude/Ti02/2026-03/2026-03-11_cancelamento-de-pedido-com-status-processing_cdf99e6d.md:144,402`; `Promo_Supply_V2 origin/main:supabase/functions/spot-api/index.ts:4,41`, `_shared/xbz_client.ts:576`; manual `08b-N8N-AUTOMACOES.md:20,70` | Pedido criado ou cancelado por fora do Supply; status do fornecedor com duas fontes | **n8n:** desativar os fluxos de pedido/cancelamento de fornecedor quando o Supply assumir (P21–P22); até lá, exigir segredo no webhook. **Manual:** incluir `Cancelar Pedido SPOT` em 08b |
| K4-E1-07 | CONTRADIÇÃO | média | **Crédito com fornecedor: o manual manda para o Finance (FI-63), mas o Supply já tem o módulo** (`creditos_fornecedor` + aba "Créditos" em Devoluções, desde 21/03/2026). Enquanto isso, a conferência de um lote de **58 créditos XBZ (R$ 25.760,28)** e de uma cobrança de R$ 89,43 foi feita à mão com PDFs e IA em 25/09/2026. (Mesmo achado da N2 do E2.) | `Promo_Supply_V2 origin/main:supabase/migrations/20260321004207_7804c1ec-1e9d-4651-85ea-6fdf82dd01ec.sql:45`; `src/pages/devolucoes/Devolucoes.tsx:42,89`; `conversas/claude/Adm01/2026-09/2026-09-25_verificacao-soma-pedidos_2ad5af1b.md:64,143`; manual `08-BITRIX24-DE-PARA.md:52`, `03-JORNADA:318` | Dois donos para o mesmo saldo; conferência manual sujeita a erro | **Dono:** decidir o dono do saldo (recomendo Supply registra o crédito, Finance abate no pagamento); **Manual:** corrigir 08:52 e P43 |
| K4-E1-08 | CONTRADIÇÃO | média | **A SPOT também vende faturado, e houve fatura vencida sem ninguém ver.** O manual diz "XBZ e SPOT: integral, antes". A leitura do portal da SPOT (até mar/2026) achou 68 documentos financeiros (mai/2025–mar/2026) e uma fatura **vencida em 01/12/2025, R$ 8.506,30, "Não Liquidada"**. Nenhum sistema lê as faturas do portal do fornecedor. | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/SPOT_addendum_v6.md:211-229`; manual `03-JORNADA:210`. Se foi paga depois: NÃO VERIFICADO | Juros, bloqueio de compra no fornecedor, dívida esquecida | **Finance/Supply:** cadastrar a condição real de cada fornecedor (antecipado × faturado) e conciliar a lista de faturas do fornecedor com o contas a pagar; **Manual:** corrigir P23 |
| K4-E1-09 | LACUNA | média | **O pedido automático precisa do código do fornecedor por cor, e o contrato Gifts→Supply não o prevê.** Em 02/03/2026 o pedido XBZ falhou com **406 "PRODUTO NÃO IDENTIFICADO"** porque o código montado não era o código composto da XBZ; a correção foi copiar o `CodigoXbz` para as variantes do catálogo. A matriz só fala do vínculo `pim_product_id` (0%). | `conversas/gemini-web/Ti02/2026-03/2026-03-02_nodes-parameters-httpmethod-post-path-solicitar-pedido-xbz-o_b7e1c32f.md:678-747`; `conversas/claude/Ti01/2026-03/2026-03-05_sincronizacao-de-codigoxbz-na-tabela-product-variants_46b86416.md`; `Promo_Gifts_V4 origin/main:supabase/migrations/20260610120511_p0_carrossel_01_hash_canonico_e_enrich_tipado.sql:45`; manual `B-MATRIZ:190-191` | Pedido automático recusado pelo fornecedor; compra manual | **Gifts→Supply:** incluir no evento `produto.*` o "código de pedido no fornecedor" por variante (XBZ: código composto; SPOT: referência + cor) |
| K4-E1-10 | LACUNA | média | **A tabela de preços das gravadoras terceirizadas foi montada e não entrou em nenhum sistema.** 8 gravadoras (Easy, Central, LTP, Marques, Techy Laser, Brasil Gravações e outras), 30+ métodos, ~2.365 faixas, **47 inconsistências** apontadas, só 861 faixas no XLSX. `git grep` por LTP/OmniTek/Central/Easy em Supply, Gifts e Fast: 0. | `projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/CONSOLIDADO_GRAVACOES_DEFINITIVO (91a25d).html`; conversas índice 2581, 2867, 2869, 2871, 2874 (jan–mar/2026) | Orçamento com gravação externa (P07) e cotação da gravadora (P21/P32b) sem custo de referência | **Dono:** dizer qual sistema guarda o custo da gravação externa (sugestão: Supply, por gravadora, lido pelo Gifts no orçamento); importar a tabela depois de resolver as 47 inconsistências |
| K4-E1-11 | PROCESSO | média | **A mesma API de fornecedor foi "analisada exaustivamente" de 6 a 11 vezes.** XBZ em 8 conversas + 2 guias; Asia em 6 + 3 docs; SPOT em 9 conversas + **24 versões quase iguais** do estudo do site (várias chamadas "definitiva"); Só Marcas em 6. As 5 de nov/2025 eram planos de ligar cada fornecedor ao Bitrix, superados. Em 04/10/2025 um agente ainda descreveu rotas REST da SPOT que não existem (`/orders` POST, `/customization/deadlines`). | Índice: XBZ 934, 2263, 2323, 2324, 2714, 2823, 7649, 7654; Asia 181, 2280, 2285, 2325, 2711, 2726; SPOT 927, 932, 936, 948, 2281, 2322, 2818, 2851, 7637 + 8708–8731; Só Marcas 2293, 2326, 2690, 2746, 2750, 3206; `conversas/claude/Adm01/2025-10/2025-10-04_commercial-conditions-for-2025-26_82b1b9dd.md` (resposta das 16:06); rotas reais em `B-MATRIZ:466` | Tokens e horas gastos para redescobrir o mesmo; risco de construir em cima de rota inventada | **Supply:** uma ficha por fornecedor no repositório (rotas reais, limites, quem guarda a senha, o que já foi testado), e os agentes leem dela antes de analisar de novo |
| K4-E1-12 | PROCESSO | média | **No mesmo dia, um agente construía o pedido SPOT pela API e outro dizia que a API "só tem catálogo".** Em 28/02/2026 o projeto do catálogo concluiu que não havia rotas de pedido, enquanto outro montava criar/cancelar pedido; o manual do webservice com gestão de encomendas já estava no NotebookLM. | `conversas/claude/Ti01/2026-02/2026-02-28_cancelar-pedido-na-spot_8bdcd580.md`; `conversas/claude/Ti01/2026-02/2026-02-28_workflow-n8n-para-pedidos-na-spot-via-bitrix_97a088c1.md:15-21`; `projetos-notebooklm/Adm01/manual-webservices-stricker-brasil-v1-0_afdbf85b/NOTEBOOK.md:46-48` | Decisão errada por falta de contexto ("não dá para cancelar") | Mesma ficha única do K4-E1-11 |
| K4-E1-13 | RISCO | baixa | **As mensagens de cotação de Compras saem pelo número comercial (`wpp2`).** O fluxo de cotação de gravação a fornecedores envia pela instância `wpp2`, o mesmo número que a DD-78 manda migrar do V3 para o V2; a DD-78 não lista os fluxos de Compras entre o que precisa ser reapontado. | `conversas/claude/Ti01/2026-01/2026-01-15_automacao-de-cotacao-via-whatsapp-com-n8n-e-evolution-api_d4dc771a.md:628,725`; manual `10-DECISOES-E-GLOSSARIO.md:100` | Cotações param no dia da troca de número | **Zapp/n8n:** incluir os fluxos de Compras na lista de reapontamento da DD-78 |
| K4-E1-14 | PROCESSO | baixa | **84 fornecedores apagados do Bitrix por API sem cópia antes (27/11/2025), com a chave do webhook escrita na conversa.** Critério: criados em 24–27/11 por um usuário, ramo "Plástico"; nenhum passo de backup. Anterior à regra "proibido excluir" (30/11/2026). | `conversas/claude/Ti01/2025-11/2025-11-27_deletar-fornecedores-recentes-do-bitrix24-via-api_0e7496b9.md:27,911`; segredo em `…0e7496b9.md:365,1195` | Lição para a migração Bitrix→Singu: apagar sem cópia perde histórico | **Singu:** na migração de fornecedores, exportar antes e só arquivar; trocar a chave do webhook 14 do Bitrix |

**Confirmações (não são achados novos):** confirma `09-ESTADO-REAL:214` (carga de fornecedor parando sem alarme — sessões de jun/2026, índice 1176, 3225, 3230); confirma V2-OP-14 (XBZ, e a causa provável em K4-E1-03 e K4-E1-01); confirma `02-FONTES-DA-VERDADE:74` (cadastros de fornecedor divergentes: Bitrix 237 × Singu marcado 589 em fev/2026 × 754 hoje — `conversas/claude/Ti01/2026-02/2026-02-10_analise-de-campos-de-endereco-no-bitrix24_f1a51f65.md:15-17`; `Singu_V2 origin/main:inventario/estado/banco.json`); confirma `08-BITRIX24-DE-PARA:55` (Compras 2.0 no Bitrix desenhado em dez/2025 "só com ferramentas nativas do Bitrix", decisão superada pela saída do Bitrix — `conversas/claude/Ti01/2025-12/2025-12-05_analise-exaustiva-de-automacoes-promo-brindes-no-bitrix24-ok_475933f6.md:17`).

## 3. O que deu certo

- O cliente XBZ do Supply tem disjuntor (para de chamar depois de 5 falhas) e testes próprios (`_shared/xbz_client_*_test.ts`), e lê o pagamento real do pedido na XBZ (`loteDebitoStatusCliente`, descoberto em 08/03/2026).
- A migration que conserta o estoque XBZ (05/12) explica a causa com números medidos e traz o desfazer (`rollbacks/20261205150000_rollback.sql`) — padrão a repetir.
- A migration de PIX criada fora do repositório foi recuperada para o histórico com cabeçalho explicando a origem (Singu `20260319185913`), destravando o CI.
- O `spot-mcp` deixa as ações de escrita desligadas por padrão e não expõe "confirmar pedido" — a confirmação fica com uma pessoa, como manda o manual (trava do pedido automático).
- A conferência dos créditos XBZ em centavos inteiros achou a diferença exata (R$ 89,43, duas devoluções fora da lista) — bom modelo para a conciliação automática.

## 4. Itens marcados (linha do índice | caminho | status)

| Linha | Caminho (`~/Acervo-IA/…`) | Status |
|---|---|---|
| 111 | `projetos-notebooklm/Adm01/api-xbz-guia-completo-de-integracao_30913bf8/fontes/minhaxbz-login_a54cc423.md` | padrão P2 |
| 152 | `projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/CONSOLIDADO_GRAVACOES_DEFINITIVO (91a25d).html` | parcial |
| 181 | `conversas/chatgpt/adm01/2024-11/2024-11-17_especialista-asia-import-geral-api-fornecedor_673a3c13.md` | padrão P2 |
| 190 | `projetos-claude/Ti01/ANALISE IMPORTAÇÃO - ASIA IMPORT/docs/PLANO_CORRECAO_50_ETAPAS_ASIA_IMPORT.md` | padrão P5 |
| 238 | `projetos-notebooklm/Adm01/manual-webservices-stricker-brasil-v1-0_afdbf85b/NOTEBOOK.md` | integral |
| 299 | `memorias-claude/Ti01/projects/API - ASIA IMPORT/approach-and-tools.md` | integral |
| 505 | `artefatos-claude/Ti02/artifacts/063ea8bb-68fd-4733-9790-37031eeb5109` | não lido (pasta vazia no Acervo) |
| 513 | `artefatos-claude/Ti02/artifacts/95c4b086-5bcd-4947-a4df-d3045c9a19ed` | não lido (pasta vazia no Acervo) |
| 514 | `artefatos-claude/Ti02/artifacts/b70ff58d-6c8f-4bea-9897-66334bf4a8a8` | não lido (pasta vazia no Acervo) |
| 924 | `conversas/claude/Adm01/2024-11/2024-11-03_bitrix24-promotional-gifts_627a46db.md` | padrão P2 |
| 927 | `conversas/claude/Adm01/2024-11/2024-11-25_stricker-webservices-overview_b94cc609.md` | padrão P2 |
| 932 | `conversas/claude/Adm01/2025-10/2025-10-04_stricker-web-service-api-integration_b3af258a.md` | padrão P2 |
| 933 | `conversas/claude/Adm01/2025-10/2025-10-04_commercial-conditions-for-2025-26_82b1b9dd.md` | integral |
| 934 | `conversas/claude/Adm01/2025-10/2025-10-06_xbz-api-integration-support_93fbc1ae.md` | padrão P2 |
| 936 | `conversas/claude/Adm01/2025-10/2025-10-28_stricker-webservice-api-documentation_bda76bf5.md` | padrão P2 |
| 948 | `conversas/claude/Adm01/2026-03/2026-03-08_analise-01-pink_faaae3cc.md` | padrão P2 |
| 974 | `conversas/claude/Adm01/2026-03/2026-03-19_cadastro-de-dados-pix-no-supabase_7f675627.md` | parcial |
| 1155 | `conversas/claude/Adm01/2026-06/2026-06-08_xbz-bronze-04_b1dbdaac.md` | parcial |
| 1176 | `conversas/claude/Adm01/2026-06/2026-06-03_tratamento-01_7db36b05.md` | parcial |
| 1727 | `conversas/claude/Adm01/2026-09/2026-09-25_verificacao-soma-pedidos_2ad5af1b.md` | integral |
| 1910 | `conversas/claude/Ti01/2025-06/2025-06-17_supplier-registration-app-script_737669f4.md` | padrão P3 |
| 1951 | `conversas/claude/Ti01/2025-07/2025-07-01_sidebar-order-search-interface_668e0ec7.md` | padrão P3 |
| 1990 | `conversas/claude/Ti01/2025-07/2025-07-17_purchase-order-vendor-sync-improvements_85dc2ee7.md` | integral |
| 2224 | `conversas/claude/Ti01/2025-09/2025-09-24_bitrix24-supplier-field-api-query_3b9049c1.md` | padrão P3 |
| 2245 | `conversas/claude/Ti01/2025-10/2025-10-13_bitrix24-logistics-data-retrieval_6f2fcf20.md` | padrão P3 |
| 2263 | `conversas/claude/Ti01/2025-11/2025-11-07_analise-api_a23d1ad9.md` | padrão P2 |
| 2280 | `conversas/claude/Ti01/2025-11/2025-11-18_analise-tecnica-de-integracao-de-api-com-bitrix24-e-n8n_d5c66080.md` | padrão P2 |
| 2281 | `conversas/claude/Ti01/2025-11/2025-11-18_analise-tecnica-de-integracao-de-api-com-bitrix24-e-n8n_77822cbb.md` | padrão P2 |
| 2285 | `conversas/claude/Ti01/2025-11/2025-11-20_analise-tecnica-de-api-para-integracao-bitrix24-e-n8n_0f87991d.md` | padrão P2 |
| 2293 | `conversas/claude/Ti01/2025-11/2025-11-22_api-so-marcas_83888a28.md` | padrão P2 |
| 2294 | `conversas/claude/Ti01/2025-11/2025-11-22_predicao-de-demanda-com-analise-sazonal-em-python_25c2dfe6.md` | padrão P2 |
| 2295 | `conversas/claude/Ti01/2025-11/2025-11-23_api-request-for-product-listing_cd2843f2.md` | padrão P2 |
| 2311 | `conversas/claude/Ti01/2025-11/2025-11-27_deletar-fornecedores-recentes-do-bitrix24-via-api_0e7496b9.md` | parcial |
| 2322 | `conversas/claude/Ti01/2025-11/2025-11-30_api-spot_87c2bb15.md` | padrão P2 |
| 2323 | `conversas/claude/Ti01/2025-11/2025-11-30_integracao-da-api-xbz-brindes-ao-bitrix24_181c4a9a.md` | padrão P2 |
| 2324 | `conversas/claude/Ti01/2025-11/2025-11-30_api-xbz-brindes_415f8fcb.md` | padrão P2 |
| 2325 | `conversas/claude/Ti01/2025-11/2025-11-30_api-asia-import_8b781e8a.md` | padrão P2 |
| 2326 | `conversas/claude/Ti01/2025-11/2025-11-30_api-so-marcas_e291c357.md` | padrão P2 |
| 2365 | `conversas/claude/Ti01/2025-12/2025-12-11_enriquecer-dados-do-fluxo-n8n-com-informacoes-adicionais_2a5d4df0.md` | padrão P3 |
| 2382 | `conversas/claude/Ti01/2025-12/2025-12-09_remix-de-carmack-coder-state-machine-refactored_18f08439.md` | padrão P3 |
| 2398 | `conversas/claude/Ti01/2025-12/2025-12-08_transformar-arquivos-em-base-de-conhecimento-rag_c062ac6c.md` | padrão P3 |
| 2429 | `conversas/claude/Ti01/2025-12/2025-12-06_desenvolvimento-de-aplicativo-bitrix24-para-promo-brindes_10eef8f0.md` | padrão P3 |
| 2433 | `conversas/claude/Ti01/2025-12/2025-12-05_analise-exaustiva-de-automacoes-promo-brindes-no-bitrix24-ok_475933f6.md` | parcial |
| 2457 | `conversas/claude/Ti01/2026-01/2026-01-05_busca-de-fornecedor-no-n8n-nao-funciona-corretamente_6318e3b6.md` | padrão P3 |
| 2563 | `conversas/claude/Ti01/2026-01/2026-01-15_automacao-de-cotacao-via-whatsapp-com-n8n-e-evolution-api_d4dc771a.md` | parcial |
| 2581 | `conversas/claude/Ti01/2026-01/2026-01-20_gravacao-precos-tabelas-concorrentes-analise_a93126b1.md` | padrão P7 |
| 2647 | `conversas/claude/Ti01/2026-02/2026-02-10_analise-de-campos-de-endereco-no-bitrix24_f1a51f65.md` | parcial |
| 2663 | `conversas/claude/Ti01/2026-02/2026-02-06_erro-ao-carregar-dados-apos-adicionar-fornecedor_1eb195f6.md` | padrão P3 |
| 2685 | `conversas/claude/Ti01/2026-01/2026-01-31_ajustes-no-bd-03_b206465f.md` | padrão P1 |
| 2686 | `conversas/claude/Ti01/2026-01/2026-01-31_ajustes-no-bd-04_010dabf1.md` | padrão P1 |
| 2690 | `conversas/claude/Ti01/2026-01/2026-01-30_analise-exaustiva-da-api-para-implementacao-do-banco-de-dados_ea7d473a.md` | padrão P2 |
| 2693 | `conversas/claude/Ti01/2026-01/2026-01-29_acesso-ao-supabase_d1376260.md` | padrão P1 |
| 2694 | `conversas/claude/Ti01/2026-01/2026-01-29_localizar-documentacao-do-banco-de-dados-supabase_42ccf4be.md` | padrão P1 |
| 2709 | `conversas/claude/Ti01/2026-01/2026-01-27_funcao-classify_2aaca5b9.md` | padrão P2 |
| 2711 | `conversas/claude/Ti01/2026-01/2026-01-27_analise-exaustiva-da-api-asia-import_f90a86d8.md` | padrão P2 |
| 2714 | `conversas/claude/Ti01/2026-01/2026-01-26_analise-01_360b8aab.md` | padrão P2 |
| 2725 | `conversas/claude/Ti01/2026-03/2026-03-01_analise-de-credenciais-da-api-so-marcas-no-n8n_9b90fade.md` | padrão P1 |
| 2726 | `conversas/claude/Ti01/2026-03/2026-03-01_analise-de-credenciais-da-api-asia-import-no-n8n_0337fb24.md` | padrão P1 |
| 2727 | `conversas/claude/Ti01/2026-03/2026-03-01_analise-de-credenciais-xbz-no-n8n_331cd269.md` | padrão P1 |
| 2729 | `conversas/claude/Ti01/2026-03/2026-03-01_credenciais-02_7c2c16e9.md` | padrão P1 |
| 2730 | `conversas/claude/Ti01/2026-03/2026-03-01_credenciais-01_944f63f3.md` | padrão P1 |
| 2735 | `conversas/claude/Ti01/2026-02/2026-02-28_workflow-n8n-para-pedidos-na-spot-via-bitrix_97a088c1.md` | parcial |
| 2736 | `conversas/claude/Ti01/2026-02/2026-02-28_cancelar-pedido-na-spot_8bdcd580.md` | integral |
| 2740 | `conversas/claude/Ti01/2026-02/2026-02-28_integracao-de-pedidos-xbz-via-bitrix-e-n8n_0c1cac44.md` | parcial |
| 2745 | `conversas/claude/Ti01/2026-02/2026-02-26_scraping-xbz-imagens-site_a1f67718.md` | padrão P9 |
| 2746 | `conversas/claude/Ti01/2026-02/2026-02-26_so-marcas-extracao_7e09f25a.md` | padrão P2 |
| 2750 | `conversas/claude/Ti01/2026-02/2026-02-25_analise-api-02_fd703bee.md` | padrão P2 |
| 2763 | `conversas/claude/Ti01/2026-02/2026-02-23_importacao-asia-import_334fbaec.md` | padrão P1 |
| 2767 | `conversas/claude/Ti01/2026-02/2026-02-22_acesso-as-credenciais-do-supabase_9390a116.md` | padrão P1 |
| 2818 | `conversas/claude/Ti01/2026-03/2026-03-08_analise-exaustiva-e-documentacao-detalhada-do-sistema_692541aa.md` | padrão P2 |
| 2823 | `conversas/claude/Ti01/2026-03/2026-03-08_analise-api-02_9b03d3a8.md` | parcial |
| 2838 | `conversas/claude/Ti01/2026-03/2026-03-05_sincronizacao-de-codigoxbz-na-tabela-product-variants_46b86416.md` | parcial |
| 2851 | `conversas/claude/Ti01/2026-03/2026-03-03_analise-api-01_5f54f7ad.md` | padrão P2 |
| 2858 | `conversas/claude/Ti01/2026-03/2026-03-16_gift-sore-06-bitrix24-padronizacao_1def647d.md` | parcial |
| 2864 | `conversas/claude/Ti01/2026-03/2026-03-21_json-parameter-validation-error-in-n8n_9b9603f4.md` | padrão P3 |
| 2865 | `conversas/claude/Ti01/2026-03/2026-03-21_n8n-http-request-error-troubleshooting_a74df52a.md` | padrão P3 |
| 2867 | `conversas/claude/Ti01/2026-03/2026-03-22_etapa-02_3162a84c.md` | padrão P7 |
| 2869 | `conversas/claude/Ti01/2026-03/2026-03-22_etapa-04_9af8335f.md` | padrão P7 |
| 2871 | `conversas/claude/Ti01/2026-03/2026-03-22_etapa-05_0da734ea.md` | padrão P7 |
| 2874 | `conversas/claude/Ti01/2026-03/2026-03-22_etapa-06_d73549f3.md` | padrão P7 |
| 2880 | `conversas/claude/Ti01/2026-03/2026-03-23_reuniao-de-alinhamento_658fe35a.md` | padrão P3 |
| 2893 | `conversas/claude/Ti01/2026-03/2026-03-27_inteligencia-comercial_8f169fc1.md` | parcial |
| 3205 | `conversas/claude/Ti01/2026-06/2026-06-04_evolucao-da-api-da-spot_576b513f.md` | parcial |
| 3206 | `conversas/claude/Ti01/2026-06/2026-06-04_transformando-api-em-mcp-avancado_57682b29.md` | parcial |
| 3214 | `conversas/claude/Ti01/2026-06/2026-06-05_correcao-01_acf98b1d.md` | padrão P5 |
| 3215 | `conversas/claude/Ti01/2026-06/2026-06-05_correcao-02-bronze-spot_38b96b95.md` | parcial |
| 3216 | `conversas/claude/Ti01/2026-06/2026-06-05_correcao-03-bronze-xbz_87520ece.md` | padrão P5 |
| 3217 | `conversas/claude/Ti01/2026-06/2026-06-06_correcao-04-bronze-asia-import_d9ca3965.md` | padrão P5 |
| 3218 | `conversas/claude/Ti01/2026-06/2026-06-06_correcao-05-bronze-so-marcas_d9829e7a.md` | padrão P5 |
| 3222 | `conversas/claude/Ti01/2026-06/2026-06-06_spot-bronze-01_badb57dc.md` | parcial |
| 3223 | `conversas/claude/Ti01/2026-06/2026-06-06_asia-import-bronze-01_fc15eea5.md` | padrão P5 |
| 3224 | `conversas/claude/Ti01/2026-06/2026-06-06_so-marcas-bronze-01_513db6ba.md` | padrão P5 |
| 3225 | `conversas/claude/Ti01/2026-06/2026-06-07_verificar-informacoes-faltantes-na-api-da-spot_35b4f5ea.md` | parcial |
| 3226 | `conversas/claude/Ti01/2026-06/2026-06-07_so-marcas-bronze-02_ed026705.md` | padrão P5 |
| 3228 | `conversas/claude/Ti01/2026-06/2026-06-07_asia-import-bronze-02_c87cd32f.md` | padrão P5 |
| 3230 | `conversas/claude/Ti01/2026-06/2026-06-07_so-marcas-bronze-03_877a6169.md` | parcial |
| 3234 | `conversas/claude/Ti01/2026-06/2026-06-08_asia-import-bronze-03_e2d1f451.md` | parcial |
| 3235 | `conversas/claude/Ti01/2026-06/2026-06-08_so-marcas-bronze-04_e9c8e92f.md` | padrão P5 |
| 3581 | `conversas/claude/Ti01/2026-07/2026-07-21_verificacao-de-confiabilidade-do-fornecedor_99caed73.md` | integral |
| 3868 | `conversas/claude/Ti01/2026-09/2026-09-16_verificacao-cadastral-e-situacao-legal-de-cnpj_d5f1128f.md` | padrão P8 |
| 3963 | `conversas/claude/Ti02/2026-03/2026-03-11_cancelamento-de-pedido-com-status-processing_cdf99e6d.md` | parcial |
| 3964 | `conversas/claude/Ti02/2026-03/2026-03-11_loop-para-atualizar-multiplos-pedidos-no-bitrix_aa4f18a2.md` | padrão P3 |
| 3965 | `conversas/claude/Ti02/2026-03/2026-03-11_no-code-para-quebrar-linhas_c2ebc82b.md` | padrão P3 |
| 3967 | `conversas/claude/Ti02/2026-03/2026-03-11_mapeamento-de-status-de-pedidos-spot-no-bitrix_d73498e7.md` | padrão P3 |
| 3968 | `conversas/claude/Ti02/2026-03/2026-03-10_json-parameter-validation-error-in-n8n_a47c1268.md` | padrão P3 |
| 4503 | `conversas/gemini/Ti02/2026-03/2026-03-05_vamos-criar-um-worflow-para-buscar-pagamento-e-situacao-dos-pedidos-e_ee3fa7ca7c65.md` | padrão P3 |
| 4506 | `conversas/gemini/Ti02/2026-03/2026-03-02_nodes-parameters-httpmethod-post-path-solicitar-pedido-xbz-opti_7f99ea35b7e1.md` | padrão P3 |
| 4529 | `conversas/gemini/Ti02/2026-01/2026-01-15_criar-variacoes-para-essa-mensagem-mantendo-as-variaveis-ola-nome-tudo_57caf5201e5a.md` | padrão P4 |
| 4540 | `conversas/gemini/Ti02/2026-01/2026-01-06_ola-contatos-fornecedor-texto-tudo-bem-com-voce-estou-precisando-verif_b4104392f532.md` | padrão P4 |
| 4563 | `conversas/gemini/Ti02/2025-12/2025-12-12_me-ajude-a-formatar-mensagem-para-enviar-para-fornecedores-perguntado_a900bb7aa900.md` | padrão P4 |
| 4645 | `conversas/gemini/Ti02/2025-08/2025-08-04_inclua-informacoes-no-prompt-sobre-as-provaveis-tabelas-fornecedores-d_189b28ea4bc2.md` | padrão P3 |
| 7625 | `conversas/chatgpt/adm01/2025-09/2025-09-07_prospeccao-de-fornecedores_68bd8571.md` | integral |
| 7637 | `conversas/chatgpt/adm01/2025-10/2025-10-04_analise-de-api-fornecedor_68e106b9.md` | padrão P2 |
| 7649 | `conversas/chatgpt/adm01/2025-10/2025-10-28_analise-de-api-fornecedor_6900e77a.md` | padrão P2 |
| 7652 | `conversas/chatgpt/adm01/2025-11/2025-11-05_sugestoes-de-nome-de-cargo_690bb78a.md` | integral |
| 7654 | `conversas/chatgpt/adm01/2025-11/2025-11-07_analise-api-xbz-brindes_690dec75.md` | padrão P2 |
| 7793 | `conversas/chatgpt/adm01/2025-05/2025-05-10_api-spot_681f89a9.md` | padrão P2 |
| 7794 | `conversas/chatgpt/adm01/2025-05/2025-05-10_automacao-n8n-stricker_681f8504.md` | padrão P2 |
| 7799 | `conversas/chatgpt/adm01/2025-05/2025-05-10_problema-visualizacao-api_681f6e56.md` | padrão P2 |
| 7810 | `conversas/chatgpt/adm01/2024-11/2024-11-25_stricker-webservice-manual_67443592.md` | padrão P2 |
| 7999 | `conversas/gemini-web/Ti02/2026-01/2026-01-15_variacoes-de-mensagem-para-disponibilidade-de-produto_1e5a4925.md` | padrão P4 |
| 8055 | `conversas/gemini-web/Ti02/2026-03/2026-03-02_nodes-parameters-httpmethod-post-path-solicitar-pedido-xbz-o_b7e1c32f.md` | parcial |
| 8102 | `conversas/gemini-web/Ti02/2025-12/2025-12-12_formatacao-de-mensagem-para-fornecedores_a90052fc.md` | padrão P4 |
| 8188 | `conversas/gemini-web/Ti02/2026-03/2026-03-05_workflow-bitrix24-e-xbz-pedidos_7c654357.md` | padrão P3 |
| 8708 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_tecnica_v4.md` | padrão P6 |
| 8709 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v5.md` | padrão P6 |
| 8710 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/SPOT_addendum_v6.md` | parcial |
| 8711 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v5 (1752a9).md` | padrão P6 |
| 8712 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_tecnica_v4 (c6dd95).md` | padrão P6 |
| 8713 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/SPOT_addendum_v6 (821a37).md` | padrão P6 |
| 8714 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v5 (82420d).md` | padrão P6 |
| 8715 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_tecnica_v4 (f5067e).md` | padrão P6 |
| 8716 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_exaustiva.html` | padrão P6 |
| 8717 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_exaustiva.md` | padrão P6 |
| 8718 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_real_v3.html` | padrão P6 |
| 8719 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_real_v3.md` | padrão P6 |
| 8720 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_exaustiva (3ed6a6).html` | padrão P6 |
| 8721 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_exaustiva (a7be0d).md` | padrão P6 |
| 8722 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_real_v3 (b295a4).html` | padrão P6 |
| 8723 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_real_v3 (b0d064).md` | padrão P6 |
| 8724 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_tecnica_v4 (84ac81).md` | padrão P6 |
| 8725 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v5 (5da4a2).md` | padrão P6 |
| 8726 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/SPOT_addendum_v6 (fda6d3).md` | padrão P6 |
| 8727 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v5 (ce6675).md` | padrão P6 |
| 8728 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_tecnica_v4 (2b931f).md` | padrão P6 |
| 8729 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_consolidada_v6.html` | padrão P6 |
| 8730 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v7.html` | padrão P6 |
| 8731 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v7.md` | padrão P6 |
| 8806 | `projetos-claude/Adm01/ASAAS - N8N - BITRIX24/docs/CAMADA2-AUTOMACAO-BITRIX24.md` | padrão P3 |
| 8912 | `projetos-claude/Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/spot-pipeline-map.md` | padrão P5 |
| 8913 | `projetos-claude/Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/xbz-pipeline-map.md` | padrão P5 |
| 8914 | `projetos-claude/Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/asia-pipeline-map.md` | padrão P5 |
| 8915 | `projetos-claude/Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/asia-pipeline-map (205060).md` | padrão P5 |
| 8916 | `projetos-claude/Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/ingestao-apis-fornecedores.md` | padrão P5 |
| 8917 | `projetos-claude/Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/ingestao-apis-fornecedores (056157).md` | padrão P5 |
| 8918 | `projetos-claude/Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/ingestao-apis-fornecedores (364f65).md` | padrão P5 |
| 8919 | `projetos-claude/Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/ingestao-apis-fornecedores (bdb0e9).md` | padrão P5 |
| 8920 | `projetos-claude/Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/migration_spot_cutover_v2.sql` | padrão P5 |
| 8921 | `projetos-claude/Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/xbz-fontes-de-dados.md` | padrão P5 |
| 8925 | `projetos-claude/Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/xbz-fontes-de-dados (bcfe03).md` | padrão P5 |
| 9053 | `projetos-claude/Ti01/BITRIX24 - AUTOMAÇÕES - JOAQUIM/docs/BACKUP_CONVERSA_XBZ_API_2025-11-30.md` | padrão P2 |
| 9054 | `projetos-claude/Ti01/BITRIX24 - AUTOMAÇÕES - JOAQUIM/docs/COMPACTACAO_PODCASTS_PROMO_BRINDES.md` | parcial |
| 9092 | `projetos-claude/Ti01/BITRIX24 - AUTOMAÇÕES - JOAQUIM/docs/MEMORIAL_DESCRITIVO_TABELAS_PERSONALIZACAO.md` | padrão P3 |
| 9093 | `projetos-claude/Ti01/BITRIX24 - AUTOMAÇÕES - JOAQUIM/docs/GUIA_API_XBZ_DADOS_REAIS.docx` | padrão P2 |
| 9149 | `projetos-claude/Ti01/QDRANT - MEMÓRIA RAG - JANELA DE CONTEXTO/docs/BASE_CONHECIMENTO_PROMOBRINDES_RAG.json` | padrão P3 |
| 9169 | `projetos-claude/Ti01/GIFT STORE/docs/API_SPOT_STRICKER_DOCUMENTACAO_COMPLETA.md` | padrão P2 |
| 9209 | `projetos-claude/Ti01/GIFT STORE/docs/DOC_variant_stocks_MAPEADO_SPOT.md` | padrão P5 |
| 9212 | `projetos-claude/Ti01/GIFT STORE/docs/DOC_variant_stocks_MAPEADO_SPOT (addc40).md` | padrão P5 |
| 9229 | `projetos-claude/Ti01/GIFT STORE/docs/README.md` | padrão P5 |
| 9230 | `projetos-claude/Ti01/GIFT STORE/docs/IMPLEMENTACAO_MULTI_FORNECEDOR_CONSOLIDADO.md` | padrão P5 |
| 9247 | `projetos-claude/Ti01/GIFT STORE/docs/IMPLEMENTACAO_ORDEM_EXECUCAO.md` | padrão P5 |
| 9248 | `projetos-claude/Ti01/GIFT STORE/docs/ARQUITETURA_UNIVERSAL_IMPORTACAO_PRODUTOS.md` | padrão P5 |
| 9249 | `projetos-claude/Ti01/GIFT STORE/docs/ARQUITETURA_UNIVERSAL_IMPORTACAO_PRODUTOS (374de6).md` | padrão P5 |
| 9250 | `projetos-claude/Ti01/GIFT STORE/docs/MAPEAMENTO_FORNECEDORES_BD_OFICIAL.md` | padrão P5 |
| 9260 | `projetos-claude/Ti01/GIFT STORE/docs/DOC_supplier_products_raw_MAPEADO.md` | padrão P5 |
| 9261 | `projetos-claude/Ti01/GIFT STORE/docs/ANALISE_COMPLETA_API_SPOT_vs_TABELA.md` | padrão P5 |
| 9263 | `projetos-claude/Ti01/GIFT STORE/docs/GUIA_FASE2_PROCESSAMENTO_PRODUTOS.md` | padrão P5 |
| 9265 | `projetos-claude/Ti01/GIFT STORE/docs/CREDENCIAIS_ACESSO_COMPLETO.md` | padrão P1 |
| 9266 | `projetos-claude/Ti01/GIFT STORE/docs/RELATORIO_AUDITORIA_EXAUSTIVA.md` | padrão P5 |
| 9267 | `projetos-claude/Ti01/GIFT STORE/docs/DOCUMENTACAO_COMPLETA_ASIA_IMPORT.md` | padrão P5 |
| 9268 | `projetos-claude/Ti01/GIFT STORE/docs/RESUMO_EXECUTIVO_ASIA.md` | padrão P5 |
| 9269 | `projetos-claude/Ti01/GIFT STORE/docs/DOCUMENTACAO_COMPLETA_IMPORTACAO_SPOT_29-01-2026.md` | padrão P5 |
| 9278 | `projetos-claude/Ti01/GIFT STORE/docs/DOC_IMPLEMENTACAO_ESTOQUE_MULTI_FORNECEDOR.md` | padrão P5 |
| 9302 | `projetos-claude/Ti01/GIFT STORE/docs/ANALISE_EXAUSTIVA_PLANO_ASIA_vs_BD.md` | padrão P5 |

Legenda dos padrões: P1 segredos (só contagem) · P2 análise de API repetida / plano Bitrix superado · P3 automação de Compras no Bitrix/n8n e planilhas (superada) · P4 mensagens-modelo a fornecedor · P5 carga/estoque do catálogo em camadas · P6 estudo do site SPOT repetido · P7 tabelas de gravadoras · P8 checagem de CNPJ · P9 ferramenta falhou.
