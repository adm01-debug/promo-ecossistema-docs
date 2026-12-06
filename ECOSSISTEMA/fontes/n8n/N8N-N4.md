# N8N-N4 — Fluxos do n8n, posições 238 a 305 (ordem por nome) — leitura nó a nó, 06/12/2026

Fonte: conector `N8N - MCP - V JUCA`, só leitura (`n8n_list_workflows` em 2 páginas de 250 = **305 fluxos**, cada um completo com nós e versão ativa; `n8n_list_executions` por fluxo, só data/status). Nada foi alterado, ativado, executado ou testado. **Nenhum valor de segredo foi copiado** para este arquivo.

**Faixa e fronteira.** Ordem por nome ignorando acento, emoji, espaço, pontuação e maiúsculas. Conferido: posição 85 = `C4cDOJa4GfUFw0oz` (CALC - Vendas Mensais), 86 = `B5ugdCvEJ1pyKAEO`, 170 = `67dWSoWEPUGTX5mA` (Graph Sync — Dispatcher), **171 = `MsApP0iJjEe7zEbr` (Graph Sync — GitHub Webhook)**, **237 = `FSWHWFqpjZpgnkho` (Responde Mensagem ChatBot Joaquim, última do N3)**, **238 = `CB7EBfEs9jOWVFtx` (Resultado Final 18 horas, primeira do N4)**, 305 = `sFRtJ9LcyqlLq0xr`. Sem divergência de fronteira com o N3. Dos 305, **51 estão arquivados**; na minha faixa são exatamente os 10 que o N3 não leu (251, 259, 260, 261, 266, 268, 274, 276, 289, 299).

**Como dividimos o trabalho.** O N3 já tinha lido 58 fluxos desta faixa (`N8N-N3.md` §7). Eu li **os 68 nó a nó** antes do aviso do coordenador; abaixo: (a) os 10 que faltavam, com todas as colunas do brief; (b) os outros 58 em tabela-resumo apontando para o N3, **mais o que eu achei a mais** (defeitos e segredos que o N3 não registrou — lista na §7); (c) uso real que o N3 deixou "não consultado" (20 fluxos ativos) — consultei agora.

> Atenção para quem herdar: o n8n guarda **duas versões** de cada fluxo (rascunho e a que está rodando). Na faixa, 7 fluxos ativos rodam versão diferente do rascunho (246 Sentinela, 252, 258, 265, 286, 287, 288). Onde muda o sentido, está dito na linha.

---

## 1. Resumo em 10 linhas

1. Faixa 238–305 = **68 fluxos**: **32 ativos**, 36 inativos (10 deles arquivados). Só **9 ativos rodaram de fato** entre 04/12 e 06/12 (o n8n guarda ~2 dias de histórico).
2. Os 10 arquivados que eram só meus: **todos mortos** — 2 vazios (251, 276), 1 esqueleto (289), 1 duplicado idêntico de fluxo ativo (274 = 275), 5 versões antigas de catálogo SPOT/XBZ (259, 260, 261, 266, 299) e 1 ferramenta de IA do financeiro (268). Nenhum precisa voltar; 4 guardam **senha/chave escrita no código**.
3. **O "dia do vale" do RH não funciona sozinho**: os 3 fluxos ativos (286/287/288) têm a agenda do dia 14 **desligada da sequência** (só rodam se alguém clicar), também na versão em execução; o receptor das respostas (285) está inativo e o código dele aceita o **dia 12**, não o 14.
4. **Dinheiro sem trava**: `webhook - asaas` (291) responde "APROVADO" para qualquer chamada; `webhook - atualizacoes` (292, retorno do Banco Inter) repassa a baixa sem a conferência de pagamento duplicado (Redis solto); `teste sicoob` (279) também aprova tudo e está ativo.
5. **Contas a pagar de dezembro não chegam ao Painel Financeiro**: o fluxo 270 (a cada 3 min) lê só Janeiro…Novembro e grava o ano fixo 2026.
6. Catálogo dos fornecedores (Só Marcas, SPOT/Stricker, XBZ) já grava direto no banco do **Gifts** e roda todo dia com sucesso (255, 256, 258, 265, 300); só `XBZ - GESTÃO DE PRODUTOS` (298) falhou em 05 e 06/12.
7. **Lalamove** (taxa de prioridade 275 e troca de motorista 284) já existe no **Lalamove V2** (`supabase/functions/lalamove-api/index.ts:427` e `:451`); os fluxos do n8n ainda carregam **chave e segredo da Lalamove escritos no código**.
8. **Segredos expostos na faixa**: 8 chaves de acesso total ao banco ("service_role") escritas em texto (Supabase da VPS em 11 fluxos, Gifts em 3, Singu em 1), token do Bitrix em ~30 fluxos, senha/token XBZ na URL, chave SPOT, chave Gemini e senha do Metabase de reserva.
9. Monitoramento de funcionários (**SENTINELA**, 246, ativo 19h seg–sex) lê o **texto digitado** pelos colaboradores e dá nota; o alerta da diretoria (247, inativo) torna o PDF **público na internet**. Decisão de LGPD é do dono.
10. Herdeiros: Gifts (14 fluxos de catálogo, n8n continua motor), Finance (8), Zapp (9), Lalamove/Loggi (6), DP V3 (5), Singu (5), Supply (4), Champions (5); **24 fluxos para desligar** (§6).

---

## 2. Tabela completa da faixa (68 fluxos)

### 2.a Os 10 que só o N4 leu (detalhe completo)

| # | Fluxo (id · nome · estado · criado → alterado) | Gatilho | O que faz, passo a passo | Regra de negócio escondida | Segredos (sem valor) | Bitrix? | Herdeiro (passo/regra) | Estado no herdeiro (evidência) | Uso real |
|---|---|---|---|---|---|---|---|---|---|
| 251 | `9Xdmjgz49yVWGBlq` · 🏷️ SKUs Metal → Bitrix24 (Variantes) · inativo, **arquivado** · 16/02/26 → 16/02/26 | nenhum | **Vazio: 0 nós.** | — | nenhum | não | **desligar (vazio)** | — | arquivado, sem gatilho |
| 259 | `88ktOZEvWZiDLw7b` · SPOT - Atualiza Estoque · inativo, **arquivado** · 09/02/26 → 07/06/26 | agenda a cada 2 h | Lê a chave de acesso SPOT **escrita no nó** «Configuracoes» → autentica → baixa o catálogo completo (OptionalsComplete) → para cada SKU confere `supplier_products_raw` (fornecedor SPOT) no banco de produtos; se mudou preço (Price1–10, MinQt1–10, YourPrice), "sem estoque", catálogos ou "sem reposição", atualiza o registro bruto; produto novo é criado e avisado a outro webhook do n8n (`webhook.atomicabr.com.br/webhook/<código>`). | Preço SPOT tem até 10 faixas por quantidade mínima; "IsStockOut" e "NoReplenishment" (sem reposição) contam como mudança de produto. | **chave de acesso SPOT** (texto em «Configuracoes») | não | **Gifts** (catálogo, P05) — substituído por 257/258/264 | [CONSTRUÍDO] preço e estoque SPOT no Gifts: `Promo_Gifts_V4/supabase/migrations/20260607120216_fn_spot_direct_prices_gold.sql` e função no esquema `docs/db/BACKUP_SCHEMA_ONLY_2026-12-05.sql:47123` | arquivado |
| 260 | `fssNdowvlZ6QTYxv` · SPOT - Atualiza Estoque teste · inativo, **arquivado** · 10/02/26 → 07/06/26 | nenhum ligado (3 nós) | Teste: só autentica no SPOT e baixa o catálogo; não grava. | — | **chave de acesso SPOT** (texto em «Configuracoes») | não | **desligar (teste)** | — | arquivado |
| 261 | `XHgsNFM8u83RB2Cc` · SPOT - Automation Final [BACKUP] · inativo, **arquivado** · 30/01/26 → 09/02/26 | agenda "5 e 35" de cada hora | Cópia de segurança do 259 (cria/atualiza `supplier_products_raw`). Tem um nó solto «Criar Produto4» que **apaga linhas** da tabela bruta com filtro "diferente de" (apagaria quase tudo se fosse ligado). | — | **chave de acesso SPOT** (texto) | não | **desligar (backup)** | — | arquivado |
| 266 | `yzbrG1yYzPGyAsEMrDU2p` · SPOT - VERIFICA CATEGORIA · inativo, **arquivado** · 27/01/26 → 29/01/26 | sub-fluxo (com dado de teste de um produto Stricker gravado) | Remove categorias repetidas do lote, procura a categoria principal e a subcategoria pelo nome na tabela `categories` do banco de produtos e cria a que falta (nome, descrição, ativo, slug). | Categoria do fornecedor vira categoria do catálogo por **nome parecido** (busca "contém"). | nenhum | não | **Gifts** (categorias, P05) — desligar | [CONSTRUÍDO] tabela `categories` no Gifts: `Promo_Gifts_V4/docs/db/BACKUP_SCHEMA_ONLY_2026-12-05.sql:58996` | arquivado |
| 268 | `bi7cqdOxLfoWBdrg` · SUB - Resumo Financeiro Consolidado · inativo, **arquivado** · 22/04/26 → 22/04/26 | sub-fluxo (ferramenta da IA "Lia"; entra `status`, ex. VENCIDA) | Lê a aba "ReceberBD" (contas a receber) das planilhas 2025 e 2026 (duas planilhas diferentes), filtra pelo status, e calcula **sem IA**: total, total por ano, ranking das 20 empresas que mais devem, **faixas de atraso 1–30 / 31–60 / 61–90 / mais de 90 dias**, 10 maiores parcelas e a parcela mais antiga em atraso. | Faixas de atraso de recebíveis 1–30/31–60/61–90/>90; linhas com valor 0 são ignoradas; empresa sem nome vira "(sem nome)". | nenhum | não | **Finance** (P40 contas a receber / inadimplência) | [PARCIAL] o BI do Finance já mostra faixas "A vencer / 1-30 / 31-60…" (`Promo_Finance_V2/src/pages/BI.tsx:248-250`); ranking por empresa e "parcela mais antiga" não verificados | arquivado |
| 274 | `gVX89lBUf01o0DXF` · Taxa de Urgencia · inativo, **arquivado** · 07/10/25 → 12/03/26 | webhook POST (caminho = código aleatório) | **Cópia idêntica** (mesmos nós, parâmetros e ligações — conferido por comparação) do 275 ativo: assina e chama a Lalamove para pôr taxa de prioridade na corrida e atualiza o card da SPA 1690. | Ver 275. | **API KEY e SECRET da Lalamove** escritos no código «Code in JavaScript»; token de webhook Bitrix (usuário 25468) em 3 nós | sim (SPA 1690) | **desligar (duplicado)** | — | arquivado |
| 276 | `E11m2OWvPzRTlo9ANU7TV` · testando cron · inativo, **arquivado** · 26/01/26 → 29/01/26 | nenhum | **Vazio: 0 nós.** | — | nenhum | não | **desligar (vazio)** | — | arquivado |
| 289 | `HXSznVUM3oFYY766` · Valida Chave Pix · inativo, **arquivado** · 08/05/26 → 08/05/26 | webhook POST `/Valida-Chave-Pix` | **Só o gatilho (1 nó)** — ninguém terminou a validação. | A intenção (validar chave PIX antes de pagar) é a regra A10 do dono: pagar só na chave cadastrada e com titular = CNPJ. | nenhum | não | **Finance** (P23 pagar fornecedor; `REGRAS-PAGAMENTO-FORNECEDOR.md` A10) | [A CONSTRUIR] no Finance a chave PIX é recebida e repassada ao Asaas sem conferência de titular (`Promo_Finance_V2/supabase/functions/asaas-proxy/index.ts:733-749`); validação titular × CNPJ não achada | arquivado |
| 299 | `yFC8EWjEaehilt5B` · XBZ - GET Product List · inativo, **arquivado** · 19/12/24 → 07/06/26 | agenda a cada 35 min, 7h–17h | Baixa o catálogo XBZ (com **outro CNPJ**, não o da Brasil Marcas, e o token na URL), "conserta" o texto quebrado da resposta removendo aspas por posição e grava no **MySQL antigo** `produtos_xbz`. | — | **token XBZ na URL** «Consulta produtos» | não | **desligar (legado)** — substituído por `XBZ - GESTÃO DE PRODUTOS` (298) gravando no Gifts | [CONSTRUÍDO] estoque/preço XBZ no Gifts: `Promo_Gifts_V4/supabase/migrations/20260608140817_fix_fn_xbz_stock_fast_sync_v3_variant_id.sql` | arquivado |

### 2.b Os 58 já detalhados pelo N3 (§7 de `N8N-N3.md`) — resumo + o que o N4 acrescenta

Colunas completas (gatilho, passo a passo, regra, segredos, herdeiro, estado com evidência) estão no N3. Aqui: o essencial, o herdeiro e **[N4]** = achado novo meu. Uso real: "N3" = registrado lá; o resto consultei agora (06/12).

| # | id · nome · estado | O que faz (1 linha) | Herdeiro | [N4] acréscimo / correção | Uso real |
|---|---|---|---|---|---|
| 238 | `CB7EBfEs9jOWVFtx` · Resultado Final 18 horas · inativo | Campanha de 14/08: ranking do dia + prêmio (≥R$100 mil = R$400; ≥R$50 mil = R$200; empresa nova/resgatada R$50 até R$5 mil, R$100 acima) por bot do Bitrix a 9 vendedores | Champions (gamificação) ou desligar | **[DEFEITO]** o nó «Supabase - Empresas Final» não está ligado ao «Merge»: o bloco de empresas novas/resgatadas e o prêmio delas **nunca entram** na mensagem | inativo |
| 239 | `5Zl1XVBs6DUhD7Jb` · Resultado Final Bolao · inativo | Bolão de 14/08: R$150 divididos entre quem acertou o campeão; só paga se o campeão passou de R$50 mil | desligar (campanha) | — | inativo |
| 240 | `E43RsmD1ar10Brdg` · Resumo Diario Executivo · ATIVO | 8h: login no Metabase, 7 cartões (faturamento, ticket, inadimplência, NFs, mensagens, contatos, n8n) → WhatsApp para o número da empresa | Visão / Finance | senha do Metabase de **reserva escrita** no corpo do login (N3 já cita) | N3: erro 05 e 06/12 08h — confirmado por mim |
| 241 | `PnyehmCqCdEyRuWS` · ⚠️ Risco de Atraso → Bitrix24 · ATIVO | Recebe aviso de risco de atraso, busca empresa/vendedor em `logistica.vw_entregas` e avisa 3 gestores fixos + o vendedor pelo bot LogiPromo | Loggi (P38–39) → aviso pelo Zapp | chave "service_role" do Supabase da VPS em texto | N3: 3 OK em 06/12 |
| 242 | `HLPy1J1MZCaC3gDy` · Rodizio de Cliente · ATIVO | Troca o responsável de todos os contatos da empresa para o novo dono da carteira | Singu (carteira) | token Bitrix usuário 14 escrito no nó Set «Variávies-Api-Token» | N3: nenhuma |
| 243 | `klEJedpXaQsBqVil` · SemiWoker - contatos_history · ATIVO | Planilhas do Drive → IA acha colunas nome/telefone/e-mail → normaliza celular (55+DDD, põe o 9) → `conversations.contacts_history` | Fator X / Singu | — | **nenhuma desde 04/12** |
| 244 | `dfULpkfrHccnAcIr` · SemiWoker - extracao de contatos · inativo | Versão maior do 243 + lê XML de NF-e e manda cadastrar emitente/destinatário | desligar | — | inativo |
| 245 | `rzxZQEJAd4jza9vo` · Semiworker - Cadastra empresas da nfe · ATIVO | Empresa da NF-e → acha nome por IA (294) → cadastra cliente e empresa (fluxo [3] do Buscador) | Singu | — | **nenhuma desde 04/12** |
| 246 | `X321DVl9iOc72YxW` · 🛡️ SENTINELA · ATIVO | 19h seg–sex: relatórios HTML do programa que vigia os PCs → sites e **texto digitado** → Gemini → nota 0–100 (sites 50 + conversas 30 + comportamento 20) → PDF no Drive | DP V3 (decisão LGPD do dono) | a versão em execução é a de **fevereiro** (Gemini 2.0, Google Docs para PDF, webhook público `sentinela-upload`); nos dois casos o "alerta urgente" (nota < 60) **não manda nada** e "Salvar no Banco" não grava; chave Gemini na URL (3 nós) | N3: erro 04/12 19h |
| 247 | `V3kmX2xxOtV6FO0m` · Sentinela - Alerta Diretoria · inativo | Pega PDFs do dia, **torna públicos** e manda o link a Joaquim e Abner pelo bot | DP V3 / desligar | token Bitrix escrito no código (`const BX`) | inativo |
| 248 | `u1MoxDqbIimUgxzN` · Sincronizar Data Limite de Despacho entre SPA · ATIVO | Copia a data limite de despacho do negócio para 5 SPAs (2054, 2212, 2216, 2226, 1118) | Champions (dono do prazo) | — | N3: nenhuma |
| 249 | `6RfQ7bueUChJ4x81` · Sincronizar Nome CRM Bitrix → Singu · inativo | Planilha exportada do Bitrix → nome normalizado em `companies.nome_crm` do **Singu** (só Sicredi singulares) | Singu (carga única) | chave **service_role do Singu** em texto («⚙️ Credenciais») | inativo |
| 250 | `VESO9fdjWSCBmPy7` · Sincronizar Status Pedidos XBZ → Bitrix24 · inativo | Status do pedido na XBZ → status pedido/logístico/financeiro e etapa na SPA 2226 | Supply (P22–24) | senha XBZ na URL | inativo |
| 252 | `bpe6eGB5Yu0XvlDs` · Solicitar Pedido SPOT · ATIVO | Card da ordem de compra → pedido no SPOT → nº do pedido e comentário "pagamento PIX" | Supply (P21) | versão em execução não monta a mensagem de sucesso (sem comentário no card); chave SPOT na URL | **nenhuma desde 04/12** |
| 253 | `wvjTscMEAeP0pHdZ` · Solicitar Pedido XBZ via Bitrix24 · ATIVO | Card → código XBZ (cache no produto) → PedidoEnviar → nº e status no card | Supply (P21) + Gifts (3 códigos XBZ) | **[DEFEITO provável]** quando o produto não tem código XBZ em cache, o caminho passa por «Extrair CodigoXbz» que está **desativado** — o pedido não sai e o card não recebe explicação | N3: nenhuma |
| 254 | `6rLiyPPDKrqYqCxu` · SÓ MARCAS - ATUALIZAÇÃO ESTOQUE + PREÇO · inativo | 15 min: preço revenda SP → bronze → processamento | Gifts | — | inativo |
| 255 | `GxHE7tqSpgO0Yi33` · SÓ MARCAS - GESTÃO DE PRODUTOS · ATIVO | 6h: API + site + categorias + cores + vídeos → Gifts | Gifts (n8n motor) | — | **OK 05/12 e 06/12 06h (≈3 min)** |
| 256 | `AycxjHM386INNvIB` · SÓ MARCAS - IMAGENS → CLOUDFLARE · ATIVO | 4h: fila de imagens → Cloudflare Images → Gifts | Gifts | chave Supabase do Gifts em texto (tipo **anon**, não total) | **OK 05/12 e 06/12 04h** |
| 257 | `xOzV2EOv3uJUgKyJ` · SPOT - ATUALIZAÇÃO ESTOQUE · inativo | 30 min: estoque SPOT → Gifts | Gifts | — | inativo |
| 258 | `8Cjg3eY2neYBH4Yb` · SPOT - ATUALIZAÇÃO PREÇOS · ATIVO | Preços SPOT (5 faixas + "YourPrice") → Gifts | Gifts | roda **de hora em hora** (versão em execução), não às 3h do rascunho | N3: OK 06/12 |
| 262 | `2PvnD15sj7AhsOgB` · SPOT - GESTÃO DE PEDIDOS · inativo | Lista pedidos SPOT em produção / aguardando estoque / enviados | Supply (P22–24) | — | inativo |
| 263 | `1uKqFK3xbAWf8ycU` · SPOT - GESTÃO DE PERSONALIZAÇÃO · ATIVO | Dia 1 de cada mês: técnicas de gravação → Gifts | Gifts | — | nenhuma desde 04/12 (esperado: mensal) |
| 264 | `AF0p45RVqCQZvGTC` · SPOT - GESTÃO DE PRODUTOS · inativo | Carga completa SPOT em 7 fases; marca ausentes só se vierem ≥3.000 produtos | Gifts | chave **service_role do Gifts** de reserva escrita no nó «Get Supabase Key» | inativo |
| 265 | `QZRw79pFFf4oIjeY` · SPOT - IMAGENS → CLOUDFLARE · ATIVO | 4h30: imagens SPOT → Cloudflare → Gifts | Gifts | chave Gifts (anon) em texto | **OK 05/12 e 06/12 04h30** |
| 267 | `nXxtYpg9b3ZDJkUj` · SPOT - VÍDEOS VIMEO - STRICKER UE · inativo | Só conta a fila de vídeos Vimeo | Gifts / desligar | — | inativo |
| 269 | `XlB5aPi5yjy7nfV1` · Sync Aprovação → Atualizar Planilhas · ATIVO | Painel Financeiro aprova/recusa → grava APROVADO/RECUSADO na coluna AF da planilha do vendedor | Finance (P16) → Champions | código do pedido diz o vendedor (TI, CI, C2…C8); meses fixos Novembro/Dezembro; webhook sem senha | N3: nenhuma |
| 270 | `HFYoOtPpwOtZJsNR` · Sync Contas a Pagar -> pagamentos_diarios · ATIVO | Planilha Contas a Pagar → `financeiro.pagamentos_diarios` a cada 3 min | Finance (P23) | **[DEFEITO]** lista de meses vai até Novembro e o ano é fixo 2026 (N3 cita Dezembro) | N3: OK até 04/12 |
| 271 | `zjzXYNA8czqGEHp4` · Sync imagens b24 · inativo | Imagens do Gifts → catálogo do Bitrix | desligar | agenda solta; manual roda 1 SKU de teste e para; service_role do Gifts em 3 nós de código | inativo |
| 272 | `ioW7QADOTqJ0yTF7` · Sync Parcelas ReceberBD → Supabase · inativo | Contas a receber (planilhas) → `fin_sync_parcelas_planilha` | Finance (P40) | parcela com "pago em" vira PAGO mesmo com outro status | inativo |
| 273 | `5wtMX4HiIxTrU8Ek` · 🔄 Sync Produtos Supabase → Bitrix24 · inativo | Gifts → catálogo do Bitrix (produto + variantes) | desligar | **preço no Bitrix = preço de venda; se for zero, usa o CUSTO**; qtd mínima arredondada para 10/15/25/50/100/200/300/400/500/1000; service_role do Gifts em 5 nós | inativo |
| 275 | `wllVoeYCo2VmiP3i` · Taxa de Urgencia · ATIVO | Taxa de prioridade na corrida Lalamove (só aumenta; não passa da cotação) | Lalamove V2 | [CONSTRUÍDO] no herdeiro: `Lalamove_V2/supabase/functions/lalamove-api/index.ts:427`; chave e segredo Lalamove em texto | **nenhuma desde 04/12** |
| 277 | `vq7M9WkjKETF2v6ek-tXt` · teste · inativo | Testes soltos; nó que apaga `product_images` | desligar | — | inativo |
| 278 | `PyRGxpgAOwVRXAwN` · teste drive · inativo | Protótipo: boleto na SPA 1238 a partir da NF (DANFE anexada) | Finance (P40) / desligar | — | inativo |
| 279 | `vq6JOV3gnPd0FSEJ` · teste sicoob · ATIVO | Responde sempre "APPROVED" | desligar (teste) | — | **nenhuma desde 04/12** |
| 280 | `9MTIr2Pm01ggbxpX` · ⏰ TIC TAC · inativo | Campanha de 13/07 ("R$100 em jogo até 18h") | desligar | — | inativo |
| 281 | `mqkjNOVmTIY2KWiV` · [TOOL] Cadastro + Atualização Total · inativo | MySQL antigo de produtos → sub-fluxo | desligar | — | inativo |
| 282 | `5N2O9ixURBtkViHB` · Tracking Painel - 30 Minutos · ATIVO | 8h–23h a cada 30 min: até 50 cotações com rastreio → dispara "Atualiza Tracking Painel" | Loggi (P38–39) | service_role do Supabase da VPS em texto | N3: OK 06/12 |
| 283 | `AB67ZncaJjTJSw2Y` · Transportadora Pre Selecionada · ATIVO | Copia transportadora/contato/valor "pré-selecionada" do planejamento (SPA 1452) para a cotação (SPA 1218) | Loggi (P25) | — | **nenhuma desde 04/12** |
| 284 | `Z1vK1kWNgEZnbhnP` · Trocar Motorista · ATIVO | Troca motorista Lalamove pelos 4 motivos aceitos | Lalamove V2 | [CONSTRUÍDO] no herdeiro: `Lalamove_V2/supabase/functions/lalamove-api/index.ts:451` (só perfil gerente, `:742`); chave e segredo Lalamove em texto | **nenhuma desde 04/12** |
| 285 | `93pjGYCXhwI3g369` · 🤖 VALE RH - Chatbot Respostas · inativo | Conversa do vale pelo bot: valida dia, valor, cria card PIX na SPA 1136 com a chave PIX do cadastro do usuário no Bitrix | DP V3 → Finance | código aceita **dia 12** (nós dizem 14); **sem teto de valor**; "dúvidas: Danila, Diretora Financeira" | inativo |
| 286 | `pmroZNBwExij3HF6` · 📢 VALE RH - Disparo Dia 14 (08h) · ATIVO | GIF + pergunta do vale a todos os usuários ativos do Bitrix; registra PENDENTE | DP V3 | **[DEFEITO]** a agenda do dia 14 **não está ligada** a nenhum nó (rascunho e versão em execução) — só roda clicando | **nenhuma desde 04/12** |
| 287 | `dVv9SMcq6cQF0UXv` · ⏰ VALE RH - Lembrete 13h · ATIVO | Lembra quem não respondeu | DP V3 | **[DEFEITO]** mesma agenda solta | **nenhuma desde 04/12** |
| 288 | `TM7PEjxjEB7x0N5A` · ⏰ VALE RH - Lembrete FINAL 17h · ATIVO | Último lembrete | DP V3 | **[DEFEITO]** mesma agenda solta | **nenhuma desde 04/12** |
| 290 | `7TKqw24E4qDgQjg7` · Warroom Alert Receiver - Evolution DB · inativo | Alerta crítico/aviso → WhatsApp | Zapp / Visão | — | inativo |
| 291 | `rlO4kTg2kGcHDAud` · webhook - asaas · ATIVO | Responde sempre "APPROVED" | Finance (Asaas) | — | N3: nenhuma |
| 292 | `jCkgUxGcuDPOKyEG` · webhook - atualizacoes · ATIVO | Retorno do Banco Inter → repassa ao n8n de pagamentos | Finance (P23) | — | **nenhuma desde 04/12** |
| 293 | `hbFk66VdfCqcGp7R` · Worker - Atualiza convesation_db · inativo | Lê conversas da Evolution (gravação solta) | desligar | — | inativo |
| 294 | `u3VhHMslQJZkk8pX` · Worker - Busca maior pelo nome cloente · ATIVO | Acha nome do cliente/empresa pelo telefone e IA; liga contato à empresa no Bitrix | Singu + Fator X | **[DEFEITO se alcançado]** os nós que criam contato/empresa no Bitrix têm **dados de teste fixos** ("testexxx", "teste123x", um telefone fixo, busca fixa "SICOOB CREDIVALE - 3053"); token Bitrix usuário 26162 em 4 nós | **nenhuma desde 04/12** |
| 295 | `4PXSguIhzBIQ1REo` · Worker - classifica conversa · ATIVO | IA lê a conversa e acha empresa e nome do cliente (não confundir com o vendedor) | Zapp + Fator X → Singu | — | **nenhuma desde 04/12** |
| 296 | `1B5BXzMg9dDYtBu2` · worker - formata mensagem · ATIVO | Mídia do WhatsApp vira texto (áudio transcrito, imagem descrita, PDF lido) → `n8n_chat_histories` | Zapp | nó solto rotulado "insert ai message" que na verdade **apaga o histórico** do número da empresa | **nenhuma desde 04/12** |
| 297 | `SpZvCTsP9yR6ULG3` · XBZ - ATUALIZAÇÃO ESTOQUE + PREÇO · inativo | 15 min: estoque XBZ → Gifts | Gifts | senha XBZ na URL | inativo |
| 298 | `fHFf2KFBKSx8ov7S` · XBZ - GESTÃO DE PRODUTOS · ATIVO | 5h: catálogo, estoque, cores, site e vídeos XBZ → Gifts | Gifts (n8n motor) | token e senha XBZ na URL (3 nós) | N3: erro 05 e 06/12 05h |
| 300 | `zGewsy5SyGFjlZZy` · XBZ - IMAGENS → CLOUDFLARE · ATIVO | 5h30: imagens XBZ → Cloudflare → Gifts | Gifts | — | **OK 05/12 e 06/12 05h30** |
| 301 | `Bu1K5GpgSn2bStKc` · zapp-health-guard → WhatsApp Alert · ATIVO | Alerta do vigia do Zapp → WhatsApp do número da empresa | Zapp | — | **nenhuma desde 04/12** |
| 302 | `2xGCoqegPF67RL9v` · ZAPP Media Downloader · inativo | Fila de mídia → MinIO | Zapp / desligar | chave do banco e da Evolution em texto | inativo |
| 303 | `nlgqIGlkWMOby4Yj` · ZAPP - Media Download Worker · inativo | Versão anterior do 302 (não guarda o arquivo) | desligar | service_role do Supabase da VPS em texto | inativo |
| 304 | `kfNDIcAZ3ldGnY5V` · ZAPP Media Queue Health Monitor · inativo | Saúde da fila de mídia → WhatsApp de um número pessoal fixo + reseta travados | Zapp | service_role do Supabase da VPS e chave Evolution em texto | inativo |
| 305 | `sFRtJ9LcyqlLq0xr` · 🔔 Zapp Webb — Alerta Crítico Externo · inativo | Alerta → notificação no Bitrix (usuário 1) + e-mail para TI | Zapp / Visão | — | inativo |

(As posições 238–250, 252–258, 262–265, 267, 269–273, 275, 277–288, 290–298, 300–305 somam os 58 do N3.)

---

## 3. Regras de negócio novas para o manual (texto pronto)

| # | Regra | Onde entra | Texto pronto |
|---|---|---|---|
| R1 | Faixas de atraso de recebíveis (268, e o BI do Finance já usa) | Parte 3, P40 (contas a receber) | "A inadimplência é acompanhada em faixas de atraso: a vencer, 1 a 30 dias, 31 a 60, 61 a 90 e mais de 90 dias, com ranking das empresas que mais devem e a parcela mais antiga em aberto." |
| R2 | Parcela com data de pagamento é paga (272) | Parte 3, P40 | "Se a parcela tem data de pagamento, ela conta como PAGA, mesmo que o status escrito diga outra coisa. Tipos de lançamento: entrada, frete e parcela." |
| R3 | Código do pedido identifica o vendedor (269) | Parte 2 / P13 (pedido) | "O prefixo do código do pedido diz de quem é a venda: TI, CI, C2, C3… C8 (um por vendedor). Sub-pedidos com final -1, -2 são o mesmo pedido." (a lista nome × código fica no Champions, não no código) |
| R4 | Data limite de despacho é única por pedido (248) | P13–P14 e P21 | "A data limite de despacho é definida uma vez no pedido e vale para a ordem de compra, a revenda, o acompanhamento e a OS; mudou no pedido, muda em todos." |
| R5 | Transportadora pré-selecionada (283) | P25 (cotação de frete) | "A transportadora marcada como pré-selecionada no planejamento logístico vira a escolhida na cotação do pedido, com o contato e o valor de frete dela." |
| R6 | Taxa de prioridade Lalamove (275) | P26–P27 | "A taxa de prioridade (gorjeta) de uma corrida Lalamove só pode subir e não pode passar do valor cotado." |
| R7 | Troca de motorista Lalamove (284) | P26–P27 | "Motorista só é trocado por um destes motivos: atrasado/parado/fora da rota, não responde, sem educação ou pediu para cancelar. Se for cedo demais, a Lalamove recusa e a saída é cancelar a ordem." (o Lalamove V2 já tem; só gerente pode trocar) |
| R8 | Dia do vale (285/286) | DP V3 (nova linha na jornada de colaborador) | "O vale é pedido em um dia fixo do mês e depositado no dia seguinte; fora desse dia, só vale emergencial. Cada colaborador pede uma vez por mês; quem recusou pode mudar de ideia no mesmo dia. O valor é conferido pelo financeiro antes de pagar e a chave PIX vem do cadastro do colaborador." — **o dono precisa dizer o dia (o código diz 12, as telas dizem 14) e se há teto de valor**. |
| R9 | Pedido ao fornecedor SPOT/XBZ sai da ordem de compra (252/253) | P21 | "O pedido ao fornecedor é enviado a partir da ordem de compra, com a referência interna do pedido; o número que o fornecedor devolve fica gravado na ordem de compra. Pagamento SPOT por PIX." |
| R10 | Rodízio de carteira (242) | Parte 2 (Singu: carteira por vendedor) | "Quando a empresa troca de responsável, todos os contatos dela passam junto para o novo responsável." |
| R11 | Catálogo: marcar ausentes com trava (264) | Gifts (R4 do Gifts) | "Produto que some do feed do fornecedor só é marcado ausente se a carga veio completa (no SPOT, 3.000 produtos ou mais); carga parcial nunca desativa catálogo." (ver contradição C4) |
| R12 | Normalização de celular (243/244) | Singu / Fator X (contatos) | "Telefone brasileiro é gravado como 55 + DDD + número; celular de 8 dígitos começando com 6–9 ganha o 9 na frente." |

---

## 4. Contradições com regras do dono (vale o dono)

| # | O que o fluxo faz | Regra do dono | Consequência para o herdeiro |
|---|---|---|---|
| C1 | `webhook - asaas` (291) e `teste sicoob` (279) aprovam qualquer chamada | Pagamento só com autorização real (`REGRAS-PAGAMENTO-FORNECEDOR.md`) | Finance não pode ter "aprovação automática"; confirmar no Asaas se o endereço do 291 está cadastrado como validação de transferência (NÃO VERIFICADO) |
| C2 | VALE RH cria pagamento PIX na chave **digitada no cadastro do usuário do Bitrix**, sem conferir titular | A10: paga só na chave cadastrada e validada | DP V3 é a fonte do colaborador (fontes da verdade) e a chave tem de ser validada antes do Finance pagar |
| C3 | `Sync Produtos Supabase → Bitrix24` (273) usa o **custo** como preço quando o preço de venda está zerado | Preço de venda é do Gifts; custo não é preço | Não copiar; Champions lê preço do Gifts |
| C4 | `SPOT - GESTÃO DE PRODUTOS` (264) marca ausentes/inativos sozinho (com trava de 3.000) | R4 do Gifts (N3): só aviso; desativar com autorização | Gifts mantém o aviso; desativar só com aprovação |
| C5 | SENTINELA (246) lê mensagens digitadas por funcionários; 247 publica o PDF para "qualquer pessoa com o link" | "Nenhuma informação sai do sistema" (regra 8) e LGPD | Decisão do dono antes de herdar; link público é proibido |
| C6 | `Sincronizar Nome CRM Bitrix → Singu` e o Buscador (294) cadastram cliente/empresa a partir de planilhas e IA | Edição/importação em massa só no Singu, com dono do dado = Singu | Carga única feita pelo Singu, não pelo n8n |

---

## 5. Segredos por fluxo (sem valores) — para troca

Tipos: **BX** = token de webhook do Bitrix (no endereço); **CLIENT_ID** = identificador do bot do Bitrix (vai junto com o BX); **SR** = chave "service_role" (acesso total ao banco); **anon** = chave pública do banco (menos grave, mas não deveria estar no texto).

| # | Fluxo | Onde (nó) → tipo |
|---|---|---|
| 238, 239 | Resultado Final 18h / Bolão | «Supabase - Ranking Final», «Supabase - Empresas Final» → **SR Supabase VPS**; «Bitrix24 - Resultado…», «Votos da Enquete» → BX usuário 14 + CLIENT_ID |
| 240 | Resumo Diario Executivo | «Login Metabase» → **senha de reserva** do usuário bot do Metabase |
| 241 | Risco de Atraso | «Supabase - Empresa e Vendedor» → **SR Supabase VPS**; «Bitrix24 - LogiPromo» → BX 14 + CLIENT_ID |
| 242 | Rodizio de Cliente | «Variávies-Api-Token» → **BX 14 escrito em campo** |
| 246 | SENTINELA | «Gemini Social», «Gemini Conversas», «Gemini Relatório» → **chave da API Gemini na URL** |
| 247 | Sentinela - Alerta Diretoria | «Enviar Mensagens» → BX 14 no código + CLIENT_ID |
| 249 | Nome CRM → Singu | «⚙️ Credenciais» → **SR do Singu** |
| 250 | Status XBZ → Bitrix | «Buscar Pedidos XBZ» → **senha XBZ na URL**; «Buscar Cards», «Atualizar Card», «Postar no Feed» → BX 14 |
| 252 | Solicitar Pedido SPOT | «Autenticar SPOT» → **chave de acesso SPOT na URL**; 4 nós → BX 14 |
| 253 | Solicitar Pedido XBZ | «Buscar SKU na XBZ», «Enviar Pedido XBZ» → **token XBZ no cabeçalho**; 4 nós → BX 14 |
| 256, 265 | Imagens Só Marcas / SPOT | «Buscar CF Creds», «Buscar Fila», «Atualizar product_images», «Atualizar primary_image_url» → chave **anon** do Gifts |
| 259, 260, 261 | SPOT antigos (arquivados) | «Configuracoes» → **chave de acesso SPOT** |
| 264 | SPOT - Gestão de Produtos | «Get Supabase Key» → **SR do Gifts** (reserva) |
| 271 | Sync imagens b24 | «Buscar Produtos Pendentes», «Buscar Produtos SKU», «Sync Imagens» → **SR do Gifts**; «Sync Imagens» → BX 14 |
| 273 | Sync Produtos → Bitrix | «Buscar Produto», «Criar Produto B24», «Salvar Variantes IDs», «Sync Variantes B24», «Criar Variantes B24» → **SR do Gifts**; «Buscar Variantes», «Buscar Variantes Update», «Salvar B24 ID» → SR do Gifts no cabeçalho; «Atualizar Produto B24», «Criar Variantes B24» → BX 14 |
| 274, 275, 284 | Taxa de Urgência (2) / Trocar Motorista | «Code in JavaScript» → **API KEY e SECRET da Lalamove**; mensagens/etapas → BX usuário 25468 |
| 278 | teste drive | 7 nós → BX 14; «Upload para Drive NFE» → BX 25468 |
| 280 | TIC TAC | 2 nós → BX 14 + CLIENT_ID |
| 282 | Tracking Painel - 30 Minutos | «⚙️ Config» → **SR Supabase VPS** |
| 285 | VALE RH - Chatbot | «SUPABASE - Verifica Status», «Marca SOLICITADO», «Marca RECUSADO» → **SR Supabase VPS**; ~17 nós de mensagem/consulta/cartão → BX 14 + CLIENT_ID |
| 286, 287, 288 | VALE RH disparo/lembretes | nós «SUPABASE - …» → **SR Supabase VPS**; nós «BITRIX»/«MSG» → BX 14 + CLIENT_ID |
| 294 | Worker - Busca maior | «atualiza company id», «busca empresa1», «cria company1», «cria contato…» → BX usuário 26162 |
| 297, 298 | XBZ estoque/gestão | «F1 Buscar Catalogo XBZ» → **token XBZ na URL**; «F2 Buscar Estoque», «F3 Buscar Cores» → **senha XBZ na URL** |
| 299 | XBZ - GET Product List (arquivado) | «Consulta produtos» → **token XBZ na URL** (outro CNPJ) |
| 302 | ZAPP Media Downloader | «Claim Batch», «Mark Done», «Mark Failed» → chave do banco VPS (formato não-JWT); «Download Media» → **chave da Evolution** |
| 303 | ZAPP Media Download Worker | «Claim Media Batch», «Mark Complete», «Mark Failed» → **SR Supabase VPS** |
| 304 | ZAPP Media Queue Health | «Health Check», «Auto-Reset Stuck» → **SR Supabase VPS**; «Alerta via Evolution API» → **chave da Evolution** |
| 305 | Zapp Webb — Alerta Crítico | «Notificar Bitrix24» → BX 14 |

Sem segredo escrito: 243, 244, 245, 248 (OAuth do n8n), 251, 254, 255, 257, 258, 262, 263, 266, 267, 268, 269, 270, 272, 276, 277, 279, 281, 283, 289, 290, 291, 292, 293, 295, 296, 300, 301.

**Webhooks sem senha** na faixa (qualquer um que saiba o endereço dispara): 241, 242, 248, 252, 253, 269, 275, 279, 283, 284, 285, 290, 291, 292, 301, 305 e o `sentinela-upload` da versão em execução do 246. Os de caminho com nome legível (`/rodizio-clientes`, `/Solicitar-Pedido-XBZ`, `/Solicitar-Pedido-SPOT`, `/atualizar-status-planilha`, `/risco-de-atraso`) são os mais fáceis de adivinhar.

---

## 6. Fluxos mortos, duplicados ou de teste (listar, não apagar)

| Tipo | Fluxos |
|---|---|
| Vazios / esqueleto | 251 SKUs Metal (0 nós), 276 testando cron (0 nós), 289 Valida Chave Pix (só gatilho) |
| Teste | 260 SPOT Atualiza Estoque teste, 277 teste, 278 teste drive, **279 teste sicoob (ATIVO)** |
| Duplicado | 274 Taxa de Urgencia (idêntico ao 275 ativo), 261 SPOT Automation Final [BACKUP], 303 ZAPP Media Download Worker (versão anterior do 302) |
| Substituído por versão nova | 244 (→243), 254 (→255), 257 (→264/258), 259 (→257/258/264), 266 (→pipeline do Gifts), 297 (→298), 299 (→298), 281 (MySQL antigo) |
| Campanha de data única (já passou) | 238, 239 (14/08), 280 (13/07) |
| Leva dados para o Bitrix que sai | 271 Sync imagens b24, 273 Sync Produtos → Bitrix24 |
| Ativos que **não rodam sozinhos** (agenda solta) | 286, 287, 288 (VALE RH) |
| Ativos sem nenhuma execução em 04–06/12 (só por chamada externa) | 242, 243, 245, 248, 252, 253, 269, 275, 279, 283, 284, 291, 292, 294, 295, 296, 301 |

---

## 7. O que o N4 acrescenta ou corrige no N3 (§7 dele)

1. **238**: nó de empresas novas/resgatadas solto do Merge — o prêmio por empresa nunca aparece (N3 não registrou).
2. **286/287/288**: a agenda do dia 14 não está ligada em nenhuma das duas versões; na prática o "dia do vale" depende de alguém clicar (o N3 registra o receptor 285 desligado, não a agenda solta).
3. **294**: nós de criação no Bitrix com dados de teste fixos.
4. **296**: nó solto que apaga o histórico do número da empresa.
5. **253**: caminho sem cache depende de nó desativado.
6. **273**: preço do Bitrix cai para o custo quando o de venda é zero.
7. **Segredos**: service_role do Gifts em 264, 271, 273 e do Singu em 249; chaves dos 256/265 são **anon** (não total) — conferido decodificando o tipo, sem copiar o valor.
8. **Uso real** dos 20 ativos que o N3 deixou "não consultado": só 255, 256, 265 e 300 rodaram (OK, diários); os outros 16 não tiveram execução visível desde 04/12 (263 é mensal, esperado).

---

## 8. Fontes e limites

- Lista e fluxos: `n8n_list_workflows` (limit 250, 2 páginas, 305 fluxos únicos). Ordem calculada por script (normalização NFKD, só letras/números, minúsculas); bate com as âncoras do coordenador (85/86, 170/171).
- Estado no herdeiro: `git grep … origin/main` em `Promo_Gifts_V4` (4ef0cc8a5), `Promo_Finance_V2` (068ff6501), `Lalamove_V2` (034fab4d), só leitura.
- Execuções: `n8n_list_executions` (limit 3) por fluxo; o n8n só guarda ~2 dias, então "nenhuma" = nenhuma desde 04/12, não "nunca".
- **Limite**: o Claude Code gravou sozinho as respostas cruas do conector (com segredos) em `~/.claude/projects/-mnt-c-Users-Joaquim-Ataides/<sessão>/tool-results/` — não foi escolha minha nem cópia para `~/projetos`; não apaguei (regra "nunca apagar"). Meus resumos de trabalho ficaram mascarados no scratchpad da sessão.
- NÃO VERIFICADO: se o endereço do `webhook - asaas` está cadastrado no Asaas; quem chama os webhooks sem uso recente.
