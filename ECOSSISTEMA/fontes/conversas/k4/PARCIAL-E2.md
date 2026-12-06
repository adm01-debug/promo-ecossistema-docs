# PARCIAL-E2 — K4 OPERAÇÃO, subfatia E2 (fornecedores: APIs, pedido de compra, estoque e pagamento ao fornecedor)

Analista: Claude (subagente), 06/12/2026. Só leitura (Acervo-IA, manual v1.2 em `_tmp/claude/manual/capitulos/`, `V2-OPERACAO.md`, `git show/grep origin/main` nos repositórios). Nenhum SQL, MCP ou escrita em repositório. Segredos citados só pelo caminho.

## 1. Cobertura

| Medida | Qtd | Observação |
|---|---|---|
| Itens na fatia | 347 | `fatia-E2.tsv` (146 doc-projeto, 77 notebooklm, 58 memória, 33 projeto, 21 conversa, 9 sessão, 2 artefato, 1 sessão-fábrica) |
| Marcados (arquitetura/integração/decisão/falha) | 178 | lista na seção 4 |
| Lidos integral | 43 | memórias e projetos de pedido a importadoras (SPOT/XBZ), MCPs de fornecedor, APIs Asia/Só Marcas/SPOT, credenciais n8n, Gift Store, processos de Compras 2025, sessão de crédito XBZ, NF-e desconhecidas, nota de crédito XBZ |
| Lidos parcial | 40 | arquivos grandes lidos por `grep`/trechos (decisão, erro, pedido, pagamento); 14 `PROJETO.md` cujo conteúdo é a mesma "memória do projeto" já lida integral; 5 sessões de catálogo (lidas só nos trechos de falha/migration) |
| Por padrão (agrupados) | 95 | G1 versões da análise da API XBZ (9) · G2 análises da API Asia em .docx (5) · G3 plano Só Marcas (1) · G4 documentação da API SPOT v2.1/site (9) · G5 arquivos de credenciais — **não abertos para não expor segredo** (8) · G6 manuais oficiais XBZ/Stricker copiados no NotebookLM (35) · G7 PDF "processos de Compras" v1.1 (fev/2024) e seus resumos/FAQs no NotebookLM e ChatGPT (24; lido 1 trecho-chave) · G8 artefatos de pedido de venda C4-629 (2) · G9 memórias genéricas de plataforma (2) |
| Fora do foco K4 | 169 | catálogo puro: importação/correção de produtos, cores, kits, categorias e imagens (XBZ/SPOT/Asia/Só Marcas/União), tabelas de preço de gravação para orçamento, páginas web genéricas capturadas no NotebookLM (Wikipédia, Serasa, Infojobs, SM Revenda), pesquisas avulsas (28886, 28887). Nenhum com decisão de arquitetura de compra; 2 sessões de catálogo entraram como evidência do K4-E2-13 |
| Excluídos | 0 | nenhum item pessoal, teste vazio ou jurídico pessoal |

Fora da fatia, usado só como evidência: a última sessão da rotina de health check (`claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-11/2026-11-29_sessao-perform-a-health-check-..._QX7A5qLd.md`) e a contagem das 266 sessões dessa rotina.

## 2. Achados (mais graves primeiro)

| ID | Tipo | Grav. | Achado | Evidência | Efeito no negócio | Recomendação executável |
|---|---|---|---|---|---|---|
| K4-E2-01 | CONTRADIÇÃO / PROCESSO | alta | O jeito certo de fazer pedido na SPOT pela API foi descoberto e usado em fev/2026 (fluxos n8n "Solicitar / Atualizar Status / Cancelar Pedido SPOT", do Bitrix), mas não chegou ao Supply. O Supply registra que o `OrderV1` "não tem contrato de payload" e que as tentativas dão erro genérico; tem 0 pedidos SPOT. Outro agente (projeto de catálogo) afirmou que a API SPOT "é só catálogo, sem pedido". Três projetos, três verdades. | Acervo: `projetos-claude/Ti01/Solicitar Pedidos Importadoras/PROJETO.md` (28/02/2026) e `memorias-claude/Ti01/projects/Solicitar Pedidos Importadoras/api-learnings.md` — campos `order`/`destination`, `"LineType": "simple"` obrigatório, cabeçalho `Accept: application/json`, CEP só com dígitos, referência interna até 30 caracteres sem "\|", erros 32 e 70, **pedido feito pela API não aparece no portal**; `memorias-claude/Ti01/projects/API - SPOT (019bc6ae)/overview.md` ("Order management is a significant gap"); `.../API - SPOT V2/overview.md` (cancelamento não testado). Código: `Promo_Supply_V2` origin/main `docs/agentes/estado-spot-sync.md:70-75` (21/11/2026); `supabase/functions/spot-api/index.ts:424-455`; `supabase/functions/_shared/spot_api.ts:243` (referência aleatória); `git grep LineType` vazio. Matriz B:466 diz `spot_pedidos` 0 | A compra SPOT segue manual ou pelo robô do portal; o próximo agente vai "descobrir" o formato de novo com pedido de dinheiro real; o espelho do Supply não vê pedido feito no portal (e vice-versa) | Supply: copiar as regras do Acervo para `docs/agentes/estado-spot-sync.md` e para testes do `createOrder`; usar o número da ordem de compra do Supply como `internalReference` (até 30 caracteres); 1 pedido-teste com `test=true` e aprovação humana. Manual B:466: registrar que pedido pela API não aparece no portal, então o pedido nasce sempre pela API e o portal não é fonte |
| K4-E2-02 | RISCO | alta | Segredos de fornecedor estão nas **memórias** do Claude, que entram em toda conversa nova do projeto: token da API e login do portal da XBZ, chaves de acesso da SPOT. A lista de segredos do manual cita só `projetos-claude/...`, não `memorias-claude/...` | Segredo em `memorias-claude/Ti01/projects/XBZ - MCP - V1/overview.md`; em `memorias-claude/Ti01/projects/Solicitar Pedidos Importadoras/api-learnings.md`; em `memorias-claude/Ti01/projects/GIFT STORE/overview.md`; menção a chave de serviço do Supabase SPOT em `memorias-claude/Ti01/projects/CREDENCIAIS - API/overview.md:15`. Manual `09-ESTADO-REAL-E-PLANO.md:194` (só caminhos `projetos-claude`) | Qualquer chat, agente ou exportação recebe as credenciais das contas de compra da Brasil Marcas; quem tiver o token pode consultar e emitir pedido na XBZ/SPOT | Rotacionar o token XBZ, a senha do portal MinhaXBZ e as chaves SPOT; apagar os valores das memórias no claude.ai (Ti01); incluir `memorias-claude/` na linha 194 do cap. 09 e na varredura do vigia |
| K4-E2-03 | CONTRADIÇÃO | média | Crédito com fornecedor: o manual põe no **Finance** (plano FI-63), mas o código já tem no **Supply** (tabela `creditos_fornecedor` e abatimento no pagamento) e nada no Finance. No uso real a XBZ trabalha com lote de créditos (58 créditos, R$ 25.760,28) e pagamento misto crédito + PIX; a conciliação foi feita à mão e a XBZ cobrou R$ 89,43 porque a lista enviada saiu sem 2 linhas | Manual `08-BITRIX24-DE-PARA.md:52`, `04-DEPARTAMENTOS.md:322`. Código `Promo_Supply_V2` origin/main `src/components/pagamentos/PagamentoDetailModal.tsx:45-50,148-179`; `git grep creditos_fornecedor` no Finance vazio. Acervo `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-09/2026-09-25_sessao-files-from-earlier-in-this-conversation-delivered-aut_nKb8AHZv.md` (25/09/2026) | Saldo de crédito em um sistema e pagamento em outro, sem dono claro; diferença com fornecedor descoberta só quando ele reclama | Decidir com o dono: Supply é dono do saldo de crédito e do abatimento; o pedido de pagamento (evento 16 `pagamento.solicitado`) leva valor líquido + lista dos créditos usados, e o Finance paga só o líquido. Atualizar 08:52 e 04:322 |
| K4-E2-04 | RISCO | média | O Promo Gifts guarda **chave PIX** e forma de pagamento do fornecedor em texto livre (campo `notes`), fora da chave validada do Singu (DD-43). Contato e condição de pagamento de fornecedor também são cadastrados no Gifts, no Champions e no portal Sicoob. A lista de cadastros duplicados do manual não cita Gifts nem Sicoob | `Promo_Gifts_V4` origin/main `src/components/admin/products/new-supplier/useNewSupplierForm.ts:446-452,690-720`; `Promo_Champions_V2.1` origin/main `src/pages/Fornecedores.tsx:53,201-205`; wiki Devin `conversas/devin-nuvem/adm01-debug/wiki/Brindes_Sicoob_V2/3-4_admin-cadastro-de-produtos-e-fornecedores.md:199-221`. Manual `02-FONTES-DA-VERDADE.md:17,169`; DD-43 | Alguém pode copiar a chave PIX "do Gifts" para pagar; chave trocada por golpe fica num lugar que ninguém confere | Gifts: tirar PIX e forma de pagamento do formulário (mostrar só leitura do Singu); levar as chaves já gravadas nas notas para revisão no Singu e apagar das notas. Incluir Gifts, Champions e Sicoob na Onda 1 de 02:169 |
| K4-E2-05 | PROCESSO | média | O alarme de fornecedor **existia**: uma rotina diária de "health check" (266 execuções de 15/05 a 29/11/2026) avisou por notificação as falhas das cargas de fornecedor, e nada foi corrigido. O manual diz "sem alarme" e não cita a rotina. Em 29/11 a carga "XBZ - GESTÃO DE PRODUTOS" falhava todo dia às 08:00 UTC por chave duplicada | Acervo `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-06/2026-06-16_sessao-perform-a-health-check-..._2owubX3T.md:413-455` (37 falhas em 24 h: XBZ, Só Marcas, Asia); `.../2026-11/2026-11-14_..._iF3LUDmV.md:238-239` (SPOT preços, 7 falhas); `.../2026-11/2026-11-29_..._QX7A5qLd.md:315` (índice `idx_supplier_colors_api_color_id_unique`). Manual `09-ESTADO-REAL-E-PLANO.md:214`; `B-MATRIZ-DE-INTEGRACOES.md:437` ("NÃO VERIFICADO hoje"). Confirma e explica a causa | Alerta caía no celular do dono (não é dev), sem responsável pela correção; tokens gastos todo dia para avisar a mesma falha | Painel de saúde (DD-08): designar a TI como dona do alerta, com prazo; ligar a rotina a ele ou desligá-la. Corrigir no n8n o passo "F3 Upsert supplier_colors" (gravar com `ON CONFLICT` no índice único) |
| K4-E2-06 | LACUNA | média | Manifestação de NF-e de fornecedor sem conferir com a compra: 24 notas (R$ 162.417,61, inclui Só Marcas R$ 12.160) foram marcadas "Desconheço" em jun/2026 e aceitas pela SEFAZ. O Finance manifesta só com uma justificativa, sem olhar se há ordem de compra no Supply ou recebimento no Estoki | Acervo `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-08/2026-08-31_sessao-da-qual-valor-numero-data-emissao-valor-r-fornecedor_HVD7RNcJ.md:12-40,100,138-146` (31/08/2026). Código `Promo_Finance_V2` origin/main `src/pages/tributario/NfeRecebidas.tsx:98-113,330-339`. Se as compras eram mesmo da Promo: NÃO VERIFICADO | Risco fiscal (negar operação real ou perder crédito de imposto) e compra recebida sem nota | Finance: ao "Desconhecer", mostrar ordem de compra/recebimento do mesmo CNPJ e valor; se houver, exigir aprovação da coordenadora financeira; relatório semanal "NF-e de fornecedor sem ordem de compra" |
| K4-E2-07 | RISCO | média | Robôs e servidores de compra fora dos repositórios e do manual: Worker `spot-mcp` v1.3.0 (checkout do portal SPOT, sessão capturada por extensão do Chrome, espaço de chaves compartilhado com `braspress-mcp`) e `somarcas-mcp-server` (extensão "SM Session Sync"). O Supply tem um terceiro robô no mesmo portal SPOT (`spot-proxy`, com login próprio) | Acervo `memorias-claude/Ti01/projects/SPOT - STRICKER - MCP - V1/overview.md` (KV compartilhado, `confirmar-orcamento` com aprovação humana pendente); `memorias-claude/Ti01/projects/SÓ MARCAS - MCP - V1/overview.md`. Código `Promo_Supply_V2` origin/main `supabase/functions/spot-proxy/index.ts:17-39,170-202`. `grep spot-mcp\|somarcas-mcp` no manual: vazio; não há clone em `~/projetos` | Dois robôs no mesmo login (o portal bloqueia acesso simultâneo — B:466); segredo de fornecedor misturado com o de transportadora; serviço ativo que ninguém mantém | Inventariar os dois Workers; decidir um caminho só (pedido pela API; robô só com a sessão do usuário logado); desligar o `spot-mcp` ou registrá-lo no manual, com espaço de chaves próprio |
| K4-E2-08 | LACUNA | baixa | Planilhas de compras paralelas fora do plano de migração e do zero perda: "Ordens de Compra 2024" ("hoje nossa principal ferramenta para gestão de compras", nov/2024); "Central de Ordens de Compra" + "Contas a Pagar" com Apps Script e pasta de comprovantes no Drive (jul–ago/2025), onde o comprador troca o "fornecedor sugerido pelo vendedor" pelo real ao pedir pagamento; "Faturamento e Entradas Estoque — Brasil Marcas" (set/2026, notas de fornecedor por UF) | Acervo `conversas/chatgpt/adm01/2024-11/2024-11-03_departamento-de-compras-promo-brindes_6727e1e8.md`; `conversas/claude/Ti01/2025-07/2025-07-17_purchase-order-vendor-sync-improvements_85dc2ee7.md`; `conversas/gemini/Ti02/2025-08/2025-08-13_atividades-avulsas-de-2025-08-13_dia-2025-08.md:16-96`; `conversas/claude/Adm01/2026-09/2026-09-19_estrutura-planilha-estoque-brasil-marcas_35a50cc4.md:46`. Manual `08-BITRIX24-DE-PARA.md:67`, `B-MATRIZ-DE-INTEGRACOES.md:252` (só Painel Compras e planilha do Fast). Uso atual: NÃO VERIFICADO | Histórico de preço, fornecedor real e pagamento de 2024–2025 pode ficar só em planilha; equipe continua alimentando planilha em paralelo | Zero perda: listar as 3 planilhas, confirmar uso com Compras; importar fornecedor/custo/pagamento no Supply; "entradas por UF" vira relatório do Finance (NF-e recebidas) |
| K4-E2-09 | CONTRADIÇÃO | baixa | Exceção de pagamento da fábrica de bonés: "RD BONÉS … pagamento controlado em planilha mensal" (processo de Compras v1.1, fev/2024). A DD-43 (06/12/2026) manda 50/50 para todo fabricado, sem exceção por fornecedor | Acervo `projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-compras-pdf_e00279d0.md:119-121`; `conversas/chatgpt/adm01/2025-07/2025-07-20_resumo-processos-compras_687d43e5.md` ("Cuidar de exceções (ex.: RD Bonés)"). Manual `10-DECISOES-E-GLOSSARIO.md:33`; grep "RD Bon" no manual: vazio | Se a exceção continua, o Supply/Finance vão bloquear ou pagar errado o principal fornecedor de bonés | Perguntar ao dono se vale (senão marcar "superada"); se vale, cadastrar no Supply a condição por fornecedor "faturamento mensal" e citar na DD-43 |
| K4-E2-10 | PROCESSO | baixa | n8n (edição Community): só uma pessoa (Léo) ativa fluxo, pela tela; ~40 fluxos de fornecedor criados por agentes estão inativos esperando ativação, incluindo uma **terceira** família de pedido XBZ (criar, consultar, cancelar), além dos fluxos do Bitrix e do Supply | Acervo `memorias-claude/Ti01/projects/CREDENCIAIS - API/overview.md:10,57-64`; `.../technical-learnings.md` (ativação só pela tela). Manual `08b-N8N-AUTOMACOES.md:20,70` cita só os fluxos do Bitrix | Ponto único de pessoa; risco de alguém ativar um fluxo antigo que emite pedido em duplicidade com o Supply | No inventário 08b, marcar esses fluxos "não ativar — dono é o Supply"; arquivar os de pedido XBZ |
| K4-E2-11 | RISCO | baixa | As contas de compra na XBZ e na SPOT estão em nome da Brasil Marcas (cliente XBZ e ClientID SPOT únicos; duas chaves SPOT apontam para a mesma conta). No Supply, o pedido SPOT lido pela rotina só ganha empresa se houver **exatamente uma** empresa cadastrada | Acervo `memorias-claude/Ti01/projects/Solicitar Pedidos Importadoras/overview.md`; `.../XBZ - MCP - V1/overview.md`. Código `Promo_Supply_V2` origin/main `supabase/functions/spot-api/index.ts:96-107`. Quantas empresas estão cadastradas no Supply: NÃO VERIFICADO (sem SQL) | Com as 3 empresas do grupo, pedidos SPOT sincronizados ficariam sem empresa (e sem custo por empresa) | Supply: empresa padrão da conta SPOT configurável (ou credencial por empresa, como a XBZ) |
| K4-E2-12 | PROCESSO | baixa | Pipeline de entrada de fornecedor marcava "processado" com erro (499 linhas) e as correções foram aplicadas por agente direto no banco de produção (7 migrations, 04–05/06/2026). Mesmo padrão de "sucesso falso" da sincronia XBZ (09:206) | Acervo `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-06/2026-06-05_supplier-products-raw-table-design_U2GvfZGn.md:73,309`; `.../2026-06-04_spot-supplier-migration-parity-audit_KMC5eXHM.md:19,29` | Custo e estoque do fornecedor (que o Supply lê em `v_compras_catalogo`) podem estar errados sem ninguém saber | Gifts: travar no banco "processado não pode ter erro" (a própria sessão propôs a regra) e alertar no painel de saúde |
| K4-E2-13 | PROCESSO | baixa | Números inventados em entregáveis de agente: o pacote do fluxo de cotação (12/11/2025) promete "R$ 24.000/ano", "erros de 5% para <0,1%" e "15 min → 30 s" sem medição; a análise XBZ v5 diz "validada 100% em 18 cenários simulados" | Acervo `conversas/claude/Ti01/2025-11/2025-11-12_coordinating-ready-delivery-quotation-workflow_cf513d4b.md:705-715`; `memorias-claude/Ti01/projects/XBZ - MCP - V1/overview.md` | Dono decide com base em ganho que não existe | Regra para agentes (AGENTS.md / regras): número de ganho sem medição sai como "estimativa não medida" |

## 3. O que deu certo
- As lições da API XBZ do Acervo chegaram ao código do Supply: login validado por `Id > 0`, resposta vazia tratada como falha, transporte fora do IP de datacenter (`Promo_Supply_V2` origin/main `supabase/functions/_shared/xbz_client.ts:10-14,102`).
- O Gifts fechou o custo do fornecedor para o acesso anônimo (`Promo_Gifts_V4` origin/main `supabase/migrations/20261124140000_close_anon_cost_surface.sql:55-56`).
- O Supply não emite ordem de compra sem cotação vencedora nem com fornecedor "chutado" (`src/pages/gerar-ordem/GerarOrdem.tsx:207-222,320-330`) e guarda a justificativa da escolha (`supabase/migrations/20260512191322_...sql:4-5`).
- Desenho seguro já usado por agente: confirmação de pedido no portal SPOT desligada de propósito até haver aprovação humana (`memorias-claude/Ti01/projects/SPOT - STRICKER - MCP - V1/overview.md`), igual à trava do manual (A:976).
- Memórias de projeto com "regras críticas" (não apagar produto, aprovação antes de mudar banco) reduziram retrabalho no catálogo (`memorias-claude/Ti01/projects/GIFT STORE/rules-and-learnings.md`).

## 4. Itens marcados (linha do índice | caminho | status)

Caminhos relativos a `~/Acervo-IA/`; `[takeout Gemini]` = `~/Agentes de Inteligência Artificial - BackUps/Gemini - Backup/Adm01/takeout-20261129T120650Z-1-001/Takeout/`.

- 9344 | `projetos-claude/Ti01/XBZ - MCP - V1/docs/analise_api_xbz.md` | padrão G1
- 9345 | `projetos-claude/Ti01/XBZ - MCP - V1/docs/INTEGRACAO_API_XBZ_COMPLETA.md` | parcial
- 9346 | `projetos-claude/Ti01/XBZ - MCP - V1/docs/INTEGRACAO_API_XBZ_COMPLETA.html` | padrão G1
- 9347 | `projetos-claude/Ti01/XBZ - MCP - V1/docs/INTEGRACAO_API_XBZ_COMPLETA (cdccd0).md` | padrão G1
- 9348 | `projetos-claude/Ti01/XBZ - MCP - V1/docs/ANALISE_EXAUSTIVA_API_XBZ_v3.html` | padrão G1
- 9349 | `projetos-claude/Ti01/XBZ - MCP - V1/docs/ANALISE_EXAUSTIVA_API_XBZ_v4.html` | padrão G1
- 9350 | `projetos-claude/Ti01/XBZ - MCP - V1/docs/ANALISE_DEFINITIVA_API_XBZ_v5_FINAL.html` | padrão G1
- 9351 | `projetos-claude/Ti01/XBZ - MCP - V1/docs/ANALISE_DEFINITIVA_API_XBZ_v5.md` | padrão G1
- 9352 | `projetos-claude/Ti01/XBZ - MCP - V1/docs/phase1_ruiz.py` | padrão G1
- 9353 | `projetos-claude/Ti01/API - ASIA IMPORT/docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_v2.docx` | padrão G2
- 9354 | `projetos-claude/Ti01/API - ASIA IMPORT/docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA.docx` | padrão G2
- 9355 | `projetos-claude/Ti01/API - ASIA IMPORT/docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA (eafb5d).docx` | padrão G2
- 9356 | `projetos-claude/Ti01/API - ASIA IMPORT/docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA (2a269f).docx` | padrão G2
- 9357 | `projetos-claude/Ti01/API - ASIA IMPORT/docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA (a05878).docx` | padrão G2
- 9358 | `projetos-claude/Ti01/API - SÓ MARCAS/docs/ANALISE_EXAUSTIVA_API_SO_MARCAS_BD.md` | padrão G3
- 9413 | `projetos-claude/Ti01/XBZ - SCRAPING - IMAGENS/docs/analise_api_xbz.md` | padrão G1
- 9414 | `projetos-claude/Ti01/XBZ - SCRAPING - IMAGENS/docs/CREDENCIAIS_ACESSO_COMPLETO.md` | padrão G5 (não aberto: credenciais)
- 9416 | `projetos-claude/Ti01/XBZ - SCRAPING - IMAGENS/docs/Cloudflare - Credenciais.txt` | padrão G5 (não aberto: credenciais)
- 9417 | `projetos-claude/Ti01/XBZ - SCRAPING - IMAGENS/docs/Site - Minha Xbz - Credenciais.txt` | padrão G5 (não aberto: credenciais)
- 9418 | `projetos-claude/Ti01/XBZ - SCRAPING - IMAGENS/docs/Site - Xbz Brindes - Credenciais.txt` | padrão G5 (não aberto: credenciais)
- 9430 | `projetos-claude/Ti01/IMAGENS - SPOT - FASE 02/docs/CREDENCIAIS_ACESSO_COMPLETO.md` | padrão G5 (não aberto: credenciais)
- 9449 | `projetos-claude/Ti01/CREDENCIAIS - API/docs/PROMPT_CONTINUACAO_N8N_CREDENCIAIS.md` | padrão G5 (não aberto: credenciais)
- 9509 | `projetos-claude/Ti01/API - SPOT V2/docs/API_SPOT_STRICKER_v2_1_FINAL.docx` | padrão G4
- 9510 | `projetos-claude/Ti01/API - SPOT V2/docs/API_SPOT_STRICKER_v2_1.md` | padrão G4
- 9511 | `projetos-claude/Ti01/API - SPOT V2/docs/API_SPOT_STRICKER_v2_1.html` | padrão G4
- 9512 | `projetos-claude/Ti01/API - SPOT V2/docs/API_SPOT_STRICKER_v2_1 (d1a804).html` | padrão G4
- 9513 | `projetos-claude/Ti01/API - SPOT V2/docs/spotgifts_analise_cirurgica.html` | padrão G4
- 9514 | `projetos-claude/Ti01/API - SPOT V2/docs/spotgifts_analise_cirurgica.md` | padrão G4
- 9515 | `projetos-claude/Ti01/API - SPOT V2/docs/spotgifts_analise_cirurgica (085425).html` | padrão G4
- 9880 | `projetos-claude/Ti01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/spotgifts_analise_exaustiva.md` | padrão G4
- 9881 | `projetos-claude/Ti01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/SPOT_catalogo_campos_produto.md` | padrão G4
- 9915 | `projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-04-Promo_Gifts_V4.md` | parcial
- 9973 | `conversas/devin-nuvem/adm01-debug/wiki/Brindes_Sicoob_V2/3-4_admin-cadastro-de-produtos-e-fornecedores.md` | parcial
- 10106 | `conversas/devin-nuvem/adm01-debug/wiki/Promo_Champions_V2.1/3-4_produtos-estoque-e-fornecedores.md` | parcial
- 10234 | `conversas/devin-nuvem/adm01-debug/wiki/Promo_Gifts_V4/8-1_gestao-de-produtos-fornecedores-e-personalizacao.md` | parcial
- 10480 | `projetos-notebooklm/Adm01/api-xbz-guia-completo-de-integracao_30913bf8/fontes/xbz-sistemas-login_17a041c5.md` | padrão G6
- 10481 | `projetos-notebooklm/Adm01/api-xbz-guia-completo-de-integracao_30913bf8/fontes/xbz-api-guiaintegracao-v001-pdf_93b7cab7.md` | padrão G6
- 10482 | `projetos-notebooklm/Adm01/xbz-api-guia-oficial-de-integracao-cliente_3a2cdf08/fontes/xbz-api-guiaintegracao-v001-pdf_9948ca79.md` | padrão G6
- 10483 | `projetos-notebooklm/Adm01/guia-de-integracao-da-api-xbz-v-001_3f721d47/fontes/xbz-api-guiaintegracao-v001-pdf_47847b81.md` | padrão G6
- 10506 | `projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/manual-webservices-br-v1-0-pdf_f43d380a.md` | padrão G6
- 10514 | `projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/otimizacao-de-processos-promobrindes-bpm-bpmn-e-automacao_69121664.md` | padrão G7
- 10520 | `projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/technicaldocumentation-pdf_f18b7a0a.md` | padrão G6
- 10522 | `projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/xbz-api-guiaintegracao-v001-pdf_18e95df1.md` | padrão G6
- 10559 | `projetos-notebooklm/Adm01/fluxos-de-trabalho-promobrindes_8926772e/fontes/manual-webservices-br-v1-0-pdf_3ab407da.md` | padrão G6
- 10567 | `projetos-notebooklm/Adm01/fluxos-de-trabalho-promobrindes_8926772e/fontes/otimizacao-de-processos-promobrindes-bpm-bpmn-e-automacao_4106c2c7.md` | padrão G7
- 10573 | `projetos-notebooklm/Adm01/fluxos-de-trabalho-promobrindes_8926772e/fontes/technicaldocumentation-pdf_16a8bddf.md` | padrão G6
- 10575 | `projetos-notebooklm/Adm01/fluxos-de-trabalho-promobrindes_8926772e/fontes/xbz-api-guiaintegracao-v001-pdf_fed18e05.md` | padrão G6
- 10588 | `projetos-notebooklm/Adm01/documentacao-tecnica-do-webservice-stricker_a4facbce/fontes/manual-webservices-br-v1-0-pdf_5cb2683f.md` | padrão G6
- 10589 | `projetos-notebooklm/Adm01/documentacao-tecnica-do-webservice-stricker_a4facbce/fontes/spot_32252b78.md` | padrão G6
- 10590 | `projetos-notebooklm/Adm01/documentacao-tecnica-do-webservice-stricker_a4facbce/fontes/technicaldocumentation-pdf_37e361df.md` | padrão G6
- 10591 | `projetos-notebooklm/Adm01/manual-webservices-stricker-brasil-v1-0_afdbf85b/fontes/manual-webservices-br-v1-0-pdf_3f1af664.md` | padrão G6
- 10592 | `projetos-notebooklm/Adm01/manual-webservices-stricker-brasil-v1-0_afdbf85b/fontes/technicaldocumentation-pdf_20beecd8.md` | padrão G6
- 10593 | `projetos-notebooklm/Adm01/manual-webservices-stricker-brasil-v1-0_afdbf85b/fontes/webservice-stricker-brasil-cronograma-e-personagens_40d9d9ec.md` | padrão G6
- 10605 | `memorias-claude/Adm01/areas/bitrix24-platform.md` | padrão G9
- 10632 | `memorias-claude/Adm01/projects/ANÁLISE - API - SPOT/index.md` | integral
- 10633 | `memorias-claude/Adm01/projects/ANÁLISE - API - SPOT/overview.md` | integral
- 10917 | `memorias-claude/Ti01/projects/BITRIX24 - AUTOMAÇÕES - JOAQUIM/ways-of-working.md` | padrão G9
- 10930 | `memorias-claude/Ti01/projects/API - SPOT/index.md` | integral
- 10931 | `memorias-claude/Ti01/projects/API - SPOT/overview.md` | integral
- 10962 | `memorias-claude/Ti01/projects/GIFT STORE/overview.md` | integral
- 10963 | `memorias-claude/Ti01/projects/GIFT STORE/rules-and-learnings.md` | integral
- 10974 | `memorias-claude/Ti01/projects/API - SPOT (019bc6ae)/index.md` | integral
- 10975 | `memorias-claude/Ti01/projects/API - SPOT (019bc6ae)/learnings-and-practices.md` | integral
- 10976 | `memorias-claude/Ti01/projects/API - SPOT (019bc6ae)/overview.md` | integral
- 10984 | `memorias-claude/Ti01/projects/XBZ - MCP - V1/api-learnings.md` | integral
- 10985 | `memorias-claude/Ti01/projects/XBZ - MCP - V1/decisions-and-ways-of-working.md` | integral
- 10986 | `memorias-claude/Ti01/projects/XBZ - MCP - V1/index.md` | integral
- 10987 | `memorias-claude/Ti01/projects/XBZ - MCP - V1/overview.md` | integral
- 10988 | `memorias-claude/Ti01/projects/API - ASIA IMPORT/index.md` | integral
- 10989 | `memorias-claude/Ti01/projects/API - ASIA IMPORT/overview.md` | integral
- 10992 | `memorias-claude/Ti01/projects/API - SÓ MARCAS/approach-and-principles.md` | integral
- 10993 | `memorias-claude/Ti01/projects/API - SÓ MARCAS/index.md` | integral
- 10994 | `memorias-claude/Ti01/projects/API - SÓ MARCAS/overview.md` | integral
- 11000 | `memorias-claude/Ti01/projects/IMPORTAÇÃO - CNPJÁ/learnings-and-approach.md` | integral
- 11008 | `memorias-claude/Ti01/projects/Solicitar Pedidos Importadoras/api-learnings.md` | integral
- 11009 | `memorias-claude/Ti01/projects/Solicitar Pedidos Importadoras/bitrix-field-reference.md` | integral
- 11010 | `memorias-claude/Ti01/projects/Solicitar Pedidos Importadoras/index.md` | integral
- 11011 | `memorias-claude/Ti01/projects/Solicitar Pedidos Importadoras/overview.md` | integral
- 11020 | `memorias-claude/Ti01/projects/CREDENCIAIS - API/overview.md` | parcial
- 11021 | `memorias-claude/Ti01/projects/CREDENCIAIS - API/technical-learnings.md` | integral
- 11039 | `memorias-claude/Ti01/projects/API - SPOT V2/environment-and-tooling.md` | integral
- 11040 | `memorias-claude/Ti01/projects/API - SPOT V2/index.md` | integral
- 11041 | `memorias-claude/Ti01/projects/API - SPOT V2/overview.md` | integral
- 11179 | `memorias-claude/Ti01/projects/SKILLS - CLAUDE CODE - VPS/overview.md` | parcial
- 11219 | `memorias-claude/Ti01/projects/SPOT - STRICKER - MCP - V1/index.md` | integral
- 11220 | `memorias-claude/Ti01/projects/SPOT - STRICKER - MCP - V1/overview.md` | integral
- 11221 | `memorias-claude/Ti01/projects/SÓ MARCAS - MCP - V1/index.md` | integral
- 11222 | `memorias-claude/Ti01/projects/SÓ MARCAS - MCP - V1/overview.md` | integral
- 11225 | `memorias-claude/Ti01/projects/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/overview.md` | parcial
- 11407 | `memorias-claude/Ti01/topics/infrastructure-reference.md` | parcial
- 11480 | `[takeout Gemini]/NotebookLM/API XBZ_ Guia Completo de Integração/Sources/XBZ_API__GuiaIntegracao__V001.pdf.html` | padrão G6
- 11485 | `[takeout Gemini]/NotebookLM/API XBZ_ Guia Completo de Integração/Sources/XBZ Sistemas_ Login.html` | padrão G6
- 11490 | `[takeout Gemini]/NotebookLM/API XBZ_ Guia Completo de Integração/Sources/MINHAXBZ _ LOGIN.html` | padrão G6
- 11501 | `[takeout Gemini]/NotebookLM/Documentação Técnica do Webservice Stricker/Sources/TechnicalDocumentation.pdf.html` | padrão G6
- 11502 | `[takeout Gemini]/NotebookLM/Documentação Técnica do Webservice Stricker/Sources/SPOT.html` | padrão G6
- 11503 | `[takeout Gemini]/NotebookLM/Documentação Técnica do Webservice Stricker/Sources/Manual Webservices BR v1.0.pdf.html` | padrão G6
- 11508 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Notes/Otimização de Processos_ PromoBrindes, BPM, BPMN e Automação.html` | padrão G7
- 11517 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Notes/Fluxos de Trabalho PromoBrindes.html` | padrão G7
- 11521 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Notes/Guia Essencial de BPMN e Processos de Negócio.html` | padrão G7
- 11522 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Notes/Fluxo Operacional Completo da PromoBrindes.html` | padrão G7
- 11523 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Notes/Fluxos de Processos PromoBrindes.html` | padrão G7
- 11524 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Notes/BPM, BPMN e Webservices Stricker Brasil_ Um Guia Completo.html` | padrão G7
- 11540 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Sources/Otimização de Processos_ PromoBrindes, BPM, BPMN e Automação.html` | padrão G7
- 11545 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Sources/XBZ_API__GuiaIntegracao__V001.pdf.html` | padrão G6
- 11572 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Sources/TechnicalDocumentation.pdf.html` | padrão G6
- 11583 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Sources/Manual Webservices BR v1.0.pdf.html` | padrão G6
- 11587 | `[takeout Gemini]/NotebookLM/Guia de Integração da API XBZ V.001/Sources/XBZ_API__GuiaIntegracao__V001.pdf.html` | padrão G6
- 11597 | `[takeout Gemini]/NotebookLM/Manual Webservices Stricker Brasil v1.0/Notes/Webservice Stricker Brasil_ Cronograma e Personagens.html` | padrão G6
- 11598 | `[takeout Gemini]/NotebookLM/Manual Webservices Stricker Brasil v1.0/Sources/Webservice Stricker Brasil_ Cronograma e Personagens.html` | padrão G6
- 11599 | `[takeout Gemini]/NotebookLM/Manual Webservices Stricker Brasil v1.0/Sources/TechnicalDocumentation.pdf.html` | padrão G6
- 11600 | `[takeout Gemini]/NotebookLM/Manual Webservices Stricker Brasil v1.0/Sources/Manual Webservices BR v1.0.pdf.html` | padrão G6
- 11601 | `[takeout Gemini]/NotebookLM/Manual de Operações e Compras Promo Brindes/Artifacts/Mapeamento de Fornecedores e Parceiros da Promo Brindes.md` | padrão G7
- 11603 | `[takeout Gemini]/NotebookLM/Manual de Operações e Compras Promo Brindes/Notes/Protocolo de Crédito e Ressarcimento XBZ.html` | integral
- 11710 | `[takeout Gemini]/NotebookLM/XBZ API_ Guia Oficial de Integração Cliente/Sources/XBZ_API__GuiaIntegracao__V001.pdf.html` | padrão G6
- 11713 | `projetos-claude/Adm01/ANÁLISE - API - SPOT/PROJETO.md` | parcial
- 11847 | `projetos-claude/Ti01/Cadastro de Fornecedor/PROJETO.md` | integral
- 11870 | `projetos-claude/Ti01/API - SPOT/PROJETO.md` | parcial
- 11886 | `projetos-claude/Ti01/API - SPOT (019bc6ae)/PROJETO.md` | parcial
- 11892 | `projetos-claude/Ti01/XBZ - MCP - V1/PROJETO.md` | parcial
- 11893 | `projetos-claude/Ti01/API - ASIA IMPORT/PROJETO.md` | parcial
- 11895 | `projetos-claude/Ti01/API - SÓ MARCAS/PROJETO.md` | parcial
- 11900 | `projetos-claude/Ti01/Solicitar Pedidos Importadoras/PROJETO.md` | integral
- 11904 | `projetos-claude/Ti01/CREDENCIAIS - API/PROJETO.md` | parcial
- 11910 | `projetos-claude/Ti01/API - SPOT V2/PROJETO.md` | parcial
- 11936 | `projetos-claude/Ti01/PRODUTO - VÁRIOS FORNECEDORES/PROJETO.md` | integral
- 11959 | `projetos-claude/Ti01/SKILLS - CLAUDE CODE - VPS/PROJETO.md` | parcial
- 11971 | `projetos-claude/Ti01/SPOT - STRICKER - MCP - V1/PROJETO.md` | parcial
- 11972 | `projetos-claude/Ti01/SÓ MARCAS - MCP - V1/PROJETO.md` | parcial
- 12075 | `projetos-notebooklm/Adm01/api-xbz-guia-completo-de-integracao_30913bf8/NOTEBOOK.md` | padrão G6
- 12078 | `projetos-notebooklm/Adm01/xbz-api-guia-oficial-de-integracao-cliente_3a2cdf08/NOTEBOOK.md` | padrão G6
- 12080 | `projetos-notebooklm/Adm01/guia-de-integracao-da-api-xbz-v-001_3f721d47/NOTEBOOK.md` | padrão G6
- 12085 | `projetos-notebooklm/Adm01/documentacao-tecnica-do-webservice-stricker_a4facbce/NOTEBOOK.md` | padrão G6
- 14522 | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-06/2026-06-16_sessao-perform-a-health-check-across-connected-monitoring-se_2owubX3T.md` | parcial
- 14556 | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-09/2026-09-25_sessao-files-from-earlier-in-this-conversation-delivered-aut_nKb8AHZv.md` | integral
- 15025 | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-11/2026-11-14_sessao-perform-a-health-check-across-connected-monitoring-se_iF3LUDmV.md` | parcial
- 16021 | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-06/2026-06-05_supplier-products-raw-table-design_U2GvfZGn.md` | parcial
- 16169 | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-06/2026-06-04_supplier-products-raw-table-design_JrQVdNqQ.md` | parcial
- 16170 | `claude-code-nuvem/Adm01/sessoes-ao-vivo/2026-06/2026-06-04_spot-supplier-migration-parity-audit_KMC5eXHM.md` | parcial
- 26435 | `hermes-fabrica/Windows/workertestes/2026-10/2026-10-08_tl-020-multiplix-piloto-compras-fornecedores-reais-84-com-pe_8eeca1.md` | parcial
- 28849 | `conversas/claude/Ti01/2025-11/2025-11-22_predicao-de-demanda-com-analise-sazonal-em-python_25c2dfe6.md` | parcial
- 28860 | `conversas/claude/Ti01/2026-02/2026-02-26_scraping-xbz-imagens-site_a1f67718.md` | parcial
- 29109 | `memorias-claude/Ti01/projects/CREDENCIAIS - API/index.md` | padrão G5 (não aberto: credenciais)
- 29117 | `memorias-claude/Ti01/topics/infrastructure-reference.md` | padrão G5 (não aberto: credenciais)
- 29174 | `projetos-claude/Ti01/PRODUTO - VÁRIOS FORNECEDORES/PROJETO.md` | integral
- 29392 | `artefatos-claude/Ti02/artifacts/063ea8bb-68fd-4733-9790-37031eeb5109` | padrão G8
- 29395 | `artefatos-claude/Ti02/artifacts/95c4b086-5bcd-4947-a4df-d3045c9a19ed` | padrão G8
- 29484 | `conversas/claude/Ti01/2025-07/2025-07-17_purchase-order-vendor-sync-improvements_85dc2ee7.md` | integral
- 29549 | `conversas/claude/Ti01/2025-11/2025-11-12_coordinating-ready-delivery-quotation-workflow_cf513d4b.md` | parcial
- 29737 | `conversas/gemini/Ti02/2025-08/2025-08-13_atividades-avulsas-de-2025-08-13_dia-2025-08.md` | parcial
- 29922 | `conversas/chatgpt/adm01/2025-07/2025-07-20_resumo-processos-compras_687d43e5.md` | integral
- 29923 | `conversas/chatgpt/adm01/2025-07/2025-07-27_departamento-de-compras-promo-brindes_68863ec8.md` | padrão G7
- 29932 | `conversas/chatgpt/adm01/2025-05/2025-05-05_processos-compras-promo-brindes_68194748.md` | integral
- 29935 | `conversas/chatgpt/adm01/2024-11/2024-11-03_departamento-de-compras-promo-brindes_6727e1e8.md` | parcial
- 30009 | `projetos-claude/Ti01/GIFT STORE/docs/DOC_ESTOQUE_REPOSICAO_SISTEMA.md` | parcial
- 30053 | `projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-compras-pdf_e00279d0.md` | parcial
- 30070 | `projetos-notebooklm/Adm01/fluxos-de-trabalho-promobrindes_8926772e/fontes/processos-compras-pdf_0b329a19.md` | padrão G7
- 30072 | `projetos-notebooklm/Adm01/manual-de-operacoes-e-compras-promo-brindes_c0e9a783/fontes/arquitetura-do-fluxo-de-compras-promo-brindes_6c4349eb.md` | parcial
- 30073 | `projetos-notebooklm/Adm01/manual-de-operacoes-e-compras-promo-brindes_c0e9a783/fontes/arquitetura-do-fluxo-de-compras-promo-brindes_b53bced3.md` | padrão G7
- 30074 | `projetos-notebooklm/Adm01/manual-de-operacoes-e-compras-promo-brindes_c0e9a783/fontes/processos-compras-pdf_74414756.md` | padrão G7
- 30079 | `memorias-claude/Ti01/projects/Documentação Compras/index.md` | integral
- 30080 | `memorias-claude/Ti01/projects/Documentação Compras/learnings-and-approach.md` | integral
- 30112 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Notes/Fluxos de Processos PromoBrindes.html` | padrão G7
- 30120 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Notes/Fluxos Operacionais PromoBrindes.html` | padrão G7
- 30138 | `[takeout Gemini]/NotebookLM/Fluxos de Trabalho PromoBrindes/Sources/Fluxos Operacionais PromoBrindes.html` | padrão G7
- 30140 | `[takeout Gemini]/NotebookLM/Manual de Operações e Compras Promo Brindes/Artifacts/Guia de Estudos_ Processos de Compras Promo Brindes.md` | padrão G7
- 30141 | `[takeout Gemini]/NotebookLM/Manual de Operações e Compras Promo Brindes/Notes/Arquitetura do Fluxo de Compras Promo Brindes.html` | padrão G7
- 30142 | `[takeout Gemini]/NotebookLM/Manual de Operações e Compras Promo Brindes/Chat History/Chat Session - 99d77b16-dc07-4349-afaf-c5529d60ba7c.html` | padrão G7
- 30143 | `[takeout Gemini]/NotebookLM/Manual de Operações e Compras Promo Brindes/Sources/Arquitetura do Fluxo de Compras Promo Brindes(1).html` | padrão G7
- 30144 | `[takeout Gemini]/NotebookLM/Manual de Operações e Compras Promo Brindes/Sources/Arquitetura do Fluxo de Compras Promo Brindes.html` | padrão G7
- 30145 | `[takeout Gemini]/NotebookLM/Manual de Operações e Compras Promo Brindes/Sources/processos_compras.pdf.html` | padrão G7
- 30160 | `projetos-claude/Ti01/Documentação Compras/PROJETO.md` | parcial
- 30175 | `projetos-notebooklm/Adm01/manual-de-operacoes-e-compras-promo-brindes_c0e9a783/NOTEBOOK.md` | parcial
- 30643 | `conversas/claude/Adm01/2026-09/2026-09-19_estrutura-planilha-estoque-brasil-marcas_35a50cc4.md` | parcial
- 30697 | `conversas/claude/Ti01/2025-11/2025-11-12_documentation-cleanup-and-deduplication_b4f5c4a1.md` | padrão G7
- 31179 | `claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-06/2026-06-06_spot-api-product-data-analysis_uKgxvAGN.md` | parcial
- 31562 | `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-11/2026-11-11_sessao-uploaded-files-file-file-path-pedidos-sicredi-central_ufukzd47.md` | parcial
- 31620 | `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-08/2026-08-31_sessao-da-qual-valor-numero-data-emissao-valor-r-fornecedor_HVD7RNcJ.md` | integral
- 31844 | `conversas/claude/Ti01/2026-03/2026-03-08_analise-exaustiva-e-documentacao-detalhada-do-sistema_692541aa.md` | parcial

Status: CONCLUÍDO (06/12/2026).
