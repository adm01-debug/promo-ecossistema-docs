# Dossiê — Promo_Brindes_Premium_V1 (vitrine premium — prévia)

Levantado em 06/12/2026, somente leitura. Repo `~/projetos/Promo_Brindes_Premium_V1`, `origin/main` = `330c7aa` (2026-11-30).

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Promo Brindes Premium — vitrine de presentes corporativos de alto padrão (preto, champanhe, marfim) | `README.md:1-3` |
| Repo / versão | `adm01-debug/Promo_Brindes_Premium_V1` — **prévia técnica**, não é o site definitivo | `docs/DECISOES_PRODUTO_OPERACAO_2026-09-23.md:5-9` |
| Último commit main | `330c7aa` 2026-11-30 | `git log -1 origin/main` |
| URL | https://promo-brindes-premium-v1.vercel.app — prévia protegida, `noindex`, sem domínio comercial | `docs/audit/2026-09-22-production-environment.md:3`, `README.md` (Limites) |
| Stack | Next.js 16 + React 19 + TypeScript (rotas App Router + route handlers `src/app/api`) | `README.md:20` |
| Supabase próprio | `whwloseshzraipljisqo` (catálogo curado + briefings) | `AGENTS.md:6` |
| Supabase catálogo (só leitura) | `doufsxqlfjyuvxuezpln` (Promo Gifts V4) via `v_products_public`, chave publishable | `AGENTS.md:3-5`, `docs/CATALOGO_ORIGEM_SOMENTE_LEITURA.md` |
| Dono funcional previsto | "Coordenação Comercial Premium" (titular e substituto ainda não nomeados) | `docs/OPERACAO_COMERCIAL_E_SLA.md:5-12` |
| Quem usa hoje | Ninguém em produção comercial; dono/agentes na prévia e no console `/operacoes` | §5 |

## 2. Papel e fronteiras

Projeto paralelo ao `Promo_Brindes_V1` (criado 12 dias depois, 20/09/2026, pelo Codex — acervo `conversas/codex-local/WSL/2026-09/2026-09-20_promo-brindes-premium_1be16c19.md`) para testar uma **vitrine curada premium** com 8 produtos reais. Mesmo conceito do V1: sem preço, sem pedido; o visitante monta uma seleção e um briefing. Diferença central: **não envia lead** — o briefing é baixado como arquivo no navegador enquanto não houver receptor comercial homologado (`README.md` "Limites desta entrega"). Decisão registrada: **adiar lançamento comercial, manter prévia privada noindex e sem coleta** (`docs/DECISOES_PRODUTO_OPERACAO_2026-09-23.md:7`).

Não faz: preço, estoque, pedido, conta de cliente, envio por e-mail/WhatsApp, upload de logo/simulação de arte, CRM (`docs/DECISOES_PRODUTO_OPERACAO_2026-09-23.md:21-29`). Não escreve no Promo Gifts (`AGENTS.md:3-7`).

## 3. Funcionalidades

### Rotas (`src/app/**/page.tsx`)

| Rota | Tela | Status |
|---|---|---|
| `/` | Home editorial (`Storefront.tsx`): coleções, personalização, processo, FAQ, busca normalizada por nome/SKU/categoria com sugestão de erro de digitação, filtros (ocasião, tipo, personalização, quantidade mínima), favoritos, seleção persistente, detalhe rápido, briefing com validação e **download local** | [REAL] (briefing [PARCIAL]: só download) `README.md` "O que funciona" |
| `/catalogos` | Biblioteca com 6 coleções, busca por ocasião, filtro por tema, compartilhamento | [REAL] `docs/CATALOGOS.md` |
| `/catalogos/[slug]` | Página da coleção com produtos publicados | [REAL] |
| `/produtos/[slug]` | Ficha permanente do produto (metadados, recomendações da mesma coleção) | [REAL] |
| `/privacidade` | Aviso de privacidade da prévia | [REAL] |
| `/planejamento` | Plano interativo de 200 etapas (local; 404 na Vercel) | [REAL só local] `README.md:14` |
| `/operacoes` | Console do dono: catálogo, ficha técnica, publicação, leads, limites; login por token → cookie 8 h | [REAL atrás de flag] `docs/CONSOLE_DE_OPERACAO.md` |

### API (`src/app/api`)
- `GET /api/catalog` — catálogo público paginado com facetas, lido do banco premium (`premium_catalog_items` publicados).
- `POST /api/briefings` — valida, aplica rate limit, persiste idempotente em `premium_briefings` e entrega a webhook HTTPS assinado (HMAC) **somente** se `BRIEFING_DELIVERY_ENABLED=true` + `BRIEFING_WEBHOOK_URL` + allowlist de host + segredo; senão responde indisponível e a UI cai no download (`README.md` Limites; `src/lib/briefing-delivery-config.ts:76`). Respostas 201/200/202/409/422/429/503 (`docs/ARQUITETURA_E_INTEGRACAO.md`).
- `POST|DELETE /api/operacoes/sessao`, `GET /api/operacoes/dados`, `POST /api/operacoes/acoes` — console interno.
- Sem Supabase Edge Functions. Scripts: `scripts/sync-site-catalog.mjs` (confere IDs na view do Gifts e grava no banco premium), `manage-site-publication.mjs`, `push-site-migrations.mjs`.

### Tabelas (`supabase/migrations/`)
- `premium_catalog_items` (curadoria publicada, janela de publicação, ficha técnica) — `20260922110900`, `20260922221500`, `20261125212000`.
- `premium_briefings`: `protocol` (`PB-XXXXXXXXXXXX`), `idempotency_key`, `request_hash`, `contact_name`, `company`, `email`, `occasion`, `desired_date`, `budget`, `message`, `items` (≤24), `status`, `delivery_status`, lease de entrega — `20260922110900_create_premium_site_core.sql:30-45`, `20260922123000_claim_briefing_delivery.sql`.
- `premium_briefing_rate_limits`, `premium_catalog_sync_state`, `premium_maintenance_state`.

## 4. Estados

- `premium_briefings.status`: `received → qualified → closed` (`create_premium_site_core.sql:43`).
- `delivery_status`: `pending → delivering → delivered | failed` (`20260922123000_claim_briefing_delivery.sql:9`).
- Estados de negócio **planejados** (não no banco): `received`, `in_review`, `needs_information`, `proposal_ready`, `closed_won`, `closed_lost/disqualified`; qualificação `qualified/needs_information/disqualified`; atribuição por rodízio entre vendedores Premium; SLA 1 dia útil (`docs/OPERACAO_COMERCIAL_E_SLA.md:16-60`) — [PLANEJADO].

## 5. Perfis

Visitante anônimo; operador do console (um token compartilhado, sem usuário individual) (`docs/CONSOLE_DE_OPERACAO.md`). Sem área do cliente.

## 6. Integrações

| Direção | Sistema | O quê / meio | Status |
|---|---|---|---|
| Entrada | Promo Gifts V4 (`doufsxqlfjyuvxuezpln`) | GET de 9 campos de `v_products_public` por ID, sob demanda do script de sync | [REAL] `docs/CATALOGO_ORIGEM_SOMENTE_LEITURA.md` |
| Saída | "Receptor comercial" (CRM não escolhido) | Webhook HTTPS assinado | [PLANEJADO/desligado]: produção tem `BRIEFING_DELIVERY_ENABLED`, mas **não tem** `BRIEFING_WEBHOOK_URL`/`SECRET`/`ALLOWED_HOSTS` (`vercel env ls production`, 06/12/2026) → entrega impossível |
| Saída | Promo Gifts V4 (proposta) | Diagrama prevê "Oportunidade → Promo Gifts V4 → proposta" | [PLANEJADO] `docs/ARQUITETURA_E_INTEGRACAO.md:9-25` ("integração futura") |
| — | Champions, SINGU, Zapp, Bitrix24, e-mail, WhatsApp | — | Inexistente |

## 7. Linha do tempo no processo

Hoje: nenhuma — não gera lead. Planejado: Marketing/visitante descobre → monta seleção e briefing → intake `premium_briefings` → webhook para receptor comercial → Coordenação Comercial Premium qualifica e atribui → orçamento/proposta no Promo Gifts V4.

## 8. Planejado e não feito / lacunas

- Receptor comercial, controlador de dados LGPD, canal de direitos, licença das imagens, aprovação nominal dos 8 produtos, staging e piloto — todos "blocked" (`docs/DECISOES_PRODUTO_OPERACAO_2026-09-23.md:7`).
- Plano de 200 etapas: 116 comprovadas, 41 parciais, 43 sem entrega (`README.md` "O que funciona").
- **Sobreposição com Promo_Brindes_V1**: dois sites públicos para o mesmo papel (vitrine + orçamento). O V1 já recebe leads, tem área do cliente e back-office; o Premium tem só curadoria e visual premium. O próprio repo tem `docs/AUDITORIA_COMPARATIVA_PROMO_BRINDES_V1.md` e `docs/BACKLOG_APROVEITAMENTO_V1.csv` (32 recomendações de aproveitar o V1). Decisão do dono sobre fundir/encerrar/manter como linha premium: **NÃO VERIFICADO** (nada achado no acervo).
- Se ligado, o Premium criaria uma segunda caixa de entrada de leads, separada da do V1 — mais um ponto sem ligação com Champions/SINGU.

## 9. Equivalente no Bitrix24

Nenhum (não há fluxo em produção).

## 10. Fontes consultadas

- `~/projetos/Promo_Brindes_Premium_V1/`: `AGENTS.md`, `README.md`, `docs/ARQUITETURA_E_INTEGRACAO.md`, `docs/OPERACAO_COMERCIAL_E_SLA.md`, `docs/DECISOES_PRODUTO_OPERACAO_2026-09-23.md`, `docs/CATALOGO_ORIGEM_SOMENTE_LEITURA.md`, `docs/CONSOLE_DE_OPERACAO.md`, `docs/audit/2026-09-22-production-environment.md`, `src/app/**`, `src/lib/briefing-delivery-config.ts`, `src/lib/operations-console.ts`, `supabase/migrations/*.sql`.
- `vercel env ls production --scope juca1` (só nomes de variáveis, 06/12/2026).
- `~/projetos/_docs/Promo_Brindes_Premium_V1/MAPA-INTEGRACAO.md` (0 pendências em 21/11).
- Acervo: `~/Acervo-IA/sistemas/promo-brindes-site/LEIAME.md`; conversa Codex 2026-09-20 "PROMO BRINDES PREMIUM" (só título/resumo).
- Servidor: não há pasta própria do Premium em `40 - SISTEMAS` (só `Site Promo Brindes (Porto)`, ver dossiê do V1).
