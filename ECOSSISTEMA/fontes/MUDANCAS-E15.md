# MUDANCAS-E15 — v1.3: Partes 2, 6, 7 e 8-B (06/12/2026)

Editor E15. Arquivos: `capitulos/02-FONTES-DA-VERDADE.md`, `capitulos/A-CATALOGO-DE-SISTEMAS.md`, `capitulos/B-MATRIZ-DE-INTEGRACOES.md`, `capitulos/08b-N8N-AUTOMACOES.md`. Só leitura em repositórios e no n8n (1 `n8n_get_workflow` do `B5ugdCvEJ1pyKAEO`). Nenhum valor de segredo copiado (varredura por `eyJ…`, `sbp_`, `rest/<n>/<token>`, e-mails e números longos: só nomes de campo do Bitrix e 2 e-mails corporativos de alerta já citados no N2).

## 1. Parte 8-B — reescrita (`08b-N8N-AUTOMACOES.md`, 19,7 KB → 289 KB)

| Mudança | Origem |
|---|---|
| "253 fluxos / 135 ativos / 80 visíveis" → **305 fluxos: 137 ativos, 117 desligados, 51 arquivados** | N8N-N5 §7; N8N-N1 cabeçalho |
| §8B.1 resumo (12 linhas) e §8B.2 totais por área, por estado, dependência do Bitrix (185; 83 ativos), cartões RB (104) e marca do herdeiro | N1–N5; anexo RB §9 |
| §8B.5 **inventário completo dos 305** em 12 áreas: pos, id, nome, estado, relatório de origem (Rel.), gatilho, o que faz (resumo), Bitrix?, herdeiro, RB-nnn, marca. Gerado por script das tabelas N1–N5 (N4 §2.b acrescenta [N4]) | N1 §2, N2 §2, N3 §2 e §7, N4 §2.a/§2.b, N5 §2.a/§2.b |
| `Campeonato 100 + 100` (único id sem detalhe em nenhum relatório) lido pelo E15: manual, bot 28112, 9 destinatários; regras fechamento do mês 28–30 (>R$ 100 mil e 1º = R$ 1.000) e semana (R$ 200 mil e 1º = R$ 1.000); segredo: token Bitrix usuário 14 + CLIENT_ID (sem valor) | `n8n_get_workflow` 06/12 |
| §8B.6 **139 chamadas Bitrix → n8n**: 118 dos robôs agrupadas por caminho com SPA chamadora e fluxo casado pelo caminho do gatilho; **17 em `/webhook-test/`** (Silk ×5 desligados, Cancelar-Pedido-SPOT, Comprovante-Entrega-LOG, Cotacao-Automatica-Plane-LOG, Enviar-Mensagem-COT-Fornecedor-Compras, nfe-bling, nfe-bling-endereco-diferente, 6 mascarados); 21 dos BizProc com posição no inventário | bx2/ROBOS/ROBOS-RESUMO §2.3 e ROBOS-<SPA>.md; anexo Bitrix §5.5 |
| §8B.7 regras escondidas (todas, com "Onde entra"), §8B.8 contradições, §8B.10 segredos por fluxo sem valor, §8B.11 mortos/duplicados (+ correções N4 ao N3): texto integral dos §3/§4/§5/§6 de cada relatório | N1–N5 |
| §8B.9 **48 defeitos**, cada um com requisito do herdeiro e RB — nenhum cartão de conserto no n8n | orientação do dono 06/12; N1–N5; anexo RB |
| §8B.12 uso real visível (27 fluxos com execução ou erro) | coluna "Uso real" N1–N5 |
| §8B.3/§8B.4/§8B.13 mantidos da v1.2 com correções: `NFe Bling` não emite; GIFTS-STORE vai ao vendedor da lista de 7; Painel Cotação Sync cota 13; regra 10 "não consertar o legado" | N2 resumo 3–4; N3 resumo 5 |
| "Ação: trocar códigos e senhas…" → decisão do dono (DEC-18); obrigatório é o herdeiro nascer assinado (RB-004) | orientação do dono; anexo RB §7 |

## 2. Parte 2 (`02-FONTES-DA-VERDADE.md`)

| Mudança | Origem |
|---|---|
| Fornecedores/chave PIX: "Singu não tem tabela de chave PIX" → `pix_accounts` existe (`Singu_V2/supabase/migrations/20260319185913_create_pix_accounts_table.sql`; RLS religada em `20261127000000_…:103,138`), [PARCIAL] | K4-09, FA-14; conferido em `origin/main` |
| **Dono da chave PIX** = Singu (RB-015 sobre `pix_accounts`); Finance com cópia de leitura `fornecedor_chaves_pix` (PR #772) por `fornecedor.chave_pix.validada/.bloqueada`, paga só se validada; transição no Finance até o RB-015 | mensagem do coordenador (decisão técnica coerente com DD-43) |
| Feriados: Champions → **DP V3** (DEC-02), PR DP #1045 aberta | brief v1.3; `gh pr list` |
| Gravadora parceira só com aval do Coordenador de Compras (DD-62) | MUDANCAS-E11 §5 Parte 2 (DIV-C09) |
| Linhas novas em 2.1: **Tarefas** (dono = sistema do time; código `promo-tarefas`; Zapp cópia editável, dono vence) e **Acessos** (DP V3 Central de Acessos; `promo-acessos`) | anexo tarefas §0/§2.4; anexo acessos §0/§4.2 |
| 2.2 Pedido de compra em **5 lugares** (+ Painel Compras VPS; botão quebrado do Gifts `PurchaseOrderModal.tsx:60`) | K4-09, K4-05 |
| **2.3-A nova:** duplicidades (pedido de compra 5, fornecedor 4, transportadora 5, chave PIX 4, crédito com fornecedor, orçamento/pedido com Apps Script "CRM Vendas", operação real nos painéis VPS, colaborador, treinamento/assinatura/recrutamento, CRM do Fator X, estoque) com dono decidido ou pendente | K4-05, K4-09, K2-06; FA-13, FA-14, FA-26, FA-28 |
| 2.5: ids de tarefa e de acesso; **ID universal** (id do Singu + CNPJ em todos; `dp_colaborador_id` no login; CNPJ alfanumérico) | FA-13, FA-07 |

## 3. Parte 6 (`A-CATALOGO-DE-SISTEMAS.md`)

| Mudança | Origem |
|---|---|
| Bloco **"Complemento v1.3"** em 21 fichas (Champions, Gifts, Singu, Lux, Zapp, Hello, Fuxico, Design, Supply, Fast, Estoki, Loggi, Lalamove, Finance, DP V3, Visão, Sentinela, Task Gifts, Promo Brindes V1, Brindes Sicoob, Fator X): quadros DD-88 e regras gatilho→tarefa; robôs por etapa com marcas; acessos hoje (§3.1) + riscos R#; acessos no alvo; fluxos n8n herdados (principal/secundário, ativos com marca); cartões RB por onda (e DDL); FA-nn que citam o sistema; estado do código com evidência e PRs de 06/12 | anexos de tarefas, automação, acessos, RB, falhas; 8B.5 |
| Fichas novas **promo-tarefas** (repo privado criado 06/12; PRs #1 e #2 mescladas; `VERSION` 0.2.0) e **promo-acessos** ([A CONSTRUIR]); 2 linhas no Mapa rápido | `gh pr view`; `git ls-tree origin/main`; anexo acessos §4.9 |
| Fichas curtas novas na §9: **Painéis Compras/Cotações da VPS** e **Apps Script "CRM Vendas"** | K4-05, K2-06; FA-26, FA-28 |
| Correções K4-09: chave PIX (Singu `pix_accounts`), homologação de fornecedor e de transportadora já no Singu → [PARCIAL] "ligar, não construir"; crédito com fornecedor fica no Supply | K4-09; migrations Singu conferidas |
| Bitrix24: 139 chamadas ao n8n, 54 BizProc apagados, 0 gatilhos | ROBOS-RESUMO §2 |
| Itens E11 Parte 6: Task Gifts não é sistema de tarefas; Hello herda telefonia (5 linhas, 1.768 ligações, 914 gravadas) e cria lead no Bitrix (`bitrix-api/index.ts:137-139`, conferido); Fast agenda 50 máquinas; pontes Bitrix (Finance, Loggi/Lalamove, DP, Zapp) | MUDANCAS-E11 §5 |
| Decisão da chave PIX nas fichas Singu e Finance | mensagem do coordenador |

## 4. Parte 7 (`B-MATRIZ-DE-INTEGRACOES.md`)

| Mudança | Origem |
|---|---|
| Eventos **46 `tarefa.*`** ([PARCIAL]) e **47 `acesso.*`** ([A CONSTRUIR]); 39 ganha `funcionario.ausencia` e liga a `acesso.*`; 16/17 com PRs Supply #865 e Finance #772 e nome `pagamento.efetuado`; 44 com `fornecedor.chave_pix.bloqueada`, dono Singu e cópia no Finance | anexos tarefas §2.3/§2.4.3, acessos §4.6, RB-161/174; coordenador |
| **Placar recalculado:** 47 eventos = 1 [CONSTRUÍDO] · 1 [CONSTRUÍDO, SEM TESTE] · 15 [PARCIAL] · 2 [DEFEITO] · 28 [A CONSTRUIR] (v1.2: 45 = 1/1/14/2/27) | — |
| **§3-A contrato único** (CH-11 com 0 arquivos; filas por destino; envelope v2 ausente; compra em dobro; herdeiro RB-004) | FA-18 |
| **§3-B webhooks sem autenticação** → requisito de assinatura em todo herdeiro (DEC-18 para o legado) | FA-27, FA-09, K4-03; 8B.6 |
| **§1-A** achados Bitrix/conversas: lead só de ligação de entrada; Zapp/Hello → Bitrix [DEFEITO]; PIX - Validacao; SPA errada; tarefa no próximo sistema; Champions→Supply sem valor; Supply apaga grupo; compra em dobro; Design→Fast; Supply marca pago; botão do Gifts; homologação no Singu; painéis/Apps Script | MUDANCAS-E11 §5 Parte 7; K4-09 |
| Linha Singu → Finance (PIX) corrigida (`pix_accounts` existe) | K4-09 |
| Resumo: itens 8, 10 e 11 | — |

## 5. Não aplicado (e por quê)

- Partes 3, 4, 5, 9, 10 dos "PARA OUTROS CAPÍTULOS" do E11: não são meus arquivos.
- "Corrigir o PIX - Validacao" e "pôr assinatura nos webhooks do n8n" (E11 Parte 9): contra a orientação do dono (não consertar o legado) — virou requisito de herdeiro e DEC-18.
- Coluna "Segredos" por fluxo no inventário: não repetida (está no §8B.10, texto integral dos relatórios); contagem "≈226 com segredo" é automática da coluna — conferir no relatório de origem.
- Cartões RB por fluxo: quando o anexo RB liga um grupo de fluxos a uma faixa de cartões, a linha lista a faixa inteira (ex.: RB-008..016).
- Códigos `D2–D4`, `D-1`, `D48` pré-existentes no catálogo (linhas de outros editores: ADR do Zapp e "dia anterior"): não mexidos.
- `MUDANCAS-E12.md` (robôs das telas): não existia quando escrevi; os robôs entraram pelos `bx2/ROBOS`.
