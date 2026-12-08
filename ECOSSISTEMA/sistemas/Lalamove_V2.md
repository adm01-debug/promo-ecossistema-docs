# Dossiê — Lalamove V2 ("Lalamove Intelligence Hub" / antigo "Lalamove Guardian")

> Gerado em 06/12/2026, somente leitura. Repo `~/projetos/Lalamove_V2`, lido em **origin/main `182063e1` (2026-12-06)**.
> Legenda: **[REAL]** = implementado e ligado (rota + tela + dados) · **[PARCIAL]** = existe, mas incompleto, sem
> credencial ou sem uso real · **[PLANEJADO]** = só em plano, doc ou conversa · **NÃO VERIFICADO** = não consegui provar.
>
> **Resumo em 5 linhas, para o dono**
> 1. O sistema está pronto em código: cotação, pedido, cancelamento, troca de motorista, taxa de urgência, rastreio,
>    comprovante de entrega e alertas. Mas **nunca rodou de verdade em produção**: 50 pedidos de teste (seed),
>    nenhum pedido real e o último pedido é de 27/08/2026.
> 2. A operação real de corridas Lalamove acontece **direto no portal/app da Lalamove**, pela conta corporativa (~11 pessoas
>    pedindo). A SPA 1690 do Bitrix + fluxos n8n (fora deste repo) só nasceu em 23–26/09/2025 e recebeu no máximo ~11%
>    das 2.471 corridas de 23/09/2025 a 06/03/2026 (C9-B-13) (C9, v1.6).
> 3. Pelo plano aprovado (D2), quem **decide e cota** o frete é o **Loggi Flow V2**. O Lalamove V2 só **executa a
>    corrida**. Essa ligação ainda não existe, e o Loggi Flow tem edges Lalamove próprias, o que duplica o papel.
> 4. Não existe regra escrita "quando usar Lalamove × Loggi". A pergunta Q59 (só Grande SP? teto de R$ 150 sem
>    aprovação?) continua aberta.
> 5. WhatsApp para motorista e fornecedor, Bitrix e n8n estão ligados só em código. Faltam credenciais e, no caso do
>    WhatsApp, a API do lado do Zapp.

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome no app | "Lalamove Intelligence Hub" (título das telas); nome histórico "Lalamove Guardian" / "lalamove-flow-guardian" | `src/pages/LalamoveOperationsPage.tsx:14`; servidor `40 - SISTEMAS\Lalamove\02 - Planos e Análises\FUNCIONALIDADES_E_FERRAMENTAS.md:2` |
| Repositório | `adm01-debug/Lalamove_V2` (clone `~/projetos/Lalamove_V2`); antecessores `lalamove-guardian` e `lalamove-flow-guardian` (só histórico) | `~/Acervo-IA/sistemas/lalamove/LEIAME.md`; servidor `90 - Código - Versões Antigas\Github - Versões\` |
| Versão definitiva | Lalamove_V2 | AGENTS.md do repo |
| Último commit da main | `182063e1` 2026-12-06, "fix(auth)+feat(avaliacoes): resgata a etapa 286, o botao Avaliar motorista e o LiveMap em chunk proprio (#783)" | `git log -1 origin/main` |
| Visibilidade do repo | AGENTS.md diz "privado", mas a auditoria de 05/12 registra o repo como **público**. Há histórico de credenciais vazadas, e a rotação **NÃO VERIFICADA** | `docs/auditorias/PENDENCIAS_DOCS_X_REALIDADE_2026-12-05.md:795` |
| Stack | Vite + React + TypeScript, shadcn/ui; Supabase (Postgres, RLS, pg_cron, Edge Functions em Deno); Vercel; npm | AGENTS.md; `package.json` |
| URL de produção | `https://lalamove-v2.vercel.app` (projeto Vercel `lalamove-v2`, time `juca1`). README e `docs/DEPLOYMENT.md` ainda descrevem o deploy antigo pela Lovable (desatualizados) | `docs/PLANO_ESTADO_LALAMOVE_V2_2026-11-21.md` (PR #133 conferida no bundle desta URL) |
| Projeto Supabase | **`iecgydonctmabiijadsf`** (confirmado no repo) | `supabase/config.toml:1`; AGENTS.md |
| Banco externo lido | `doufsxqlfjyuvxuezpln` ("banco externo de produto": fornecedores e filiais). A qual sistema pertence: **NÃO VERIFICADO** | `supabase/functions/external-companies/index.ts:16-51` |
| Tamanho | 57 rotas (49 protegidas), 77 entradas em `src/pages`, 31 edge functions + `_shared`, 244 migrations | `inventario/estado/rotas.json`; `inventario/estado/edges.json`; `ls supabase/migrations` |
| Departamento dono | **Logística** (coletas e entregas urbanas). O LEIA-ME do servidor deixa "DEPARTAMENTO QUE ATENDE: (a preencher)" | servidor `40 - SISTEMAS\Lalamove\LEIA-ME.txt` |
| Quem usa (cargos) | Analista/assistente de Logística (operator: cria e acompanha corridas); coordenador de Logística (manager: aprovações, integrações, regras de risco); TI/admin (segurança, cotas). Recebimento da Expedição consome o resultado (motorista, placa, fotos). Cargos nominais: **NÃO VERIFICADO** | papéis em `supabase/functions/lalamove-api/index.ts:738-754`; Bitrix SPA 1502 em `docs/claude-planos-24-...md:872` |

---

## 2. Papel no ecossistema e fronteiras

**Papel.** O Lalamove V2 é o **executor de corridas urbanas rápidas** (moto, carro, Fiorino, van, caminhão) pela
API v3 da Lalamove. Ele cota, cria o pedido na Lalamove, acompanha o motorista em tempo real (webhooks +
rastreio), avalia o risco do motorista (score e fila de aprovação), recebe o comprovante de coleta/entrega
(POP/POD com foto), trata exceções (troca de motorista, taxa de urgência, cancelamento, motorista parado ou fora de
rota) e mostra o financeiro da conta corporativa (carteira, extrato, histórico, cupons, frota) pela UAPI do portal.
No uso real de hoje (Bitrix), a principal aplicação é a **coleta de material em fornecedor em São Paulo**, que
abastece o **Recebimento da Expedição** (robô do SPA 1690 → SPA 1502 "Expedição | Entradas"). Também aparece em
**entregas ao cliente** (Bitrix: funil 212 "Seleção Entrega", etapa "Entrega Lalamove"; funil 478 "Box Saída Exp",
etapa "Material Coletado Transportadora Lalamove").

**Desenho-alvo aprovado** (planos de modelagem, decisão **D2**): o **Loggi Flow V2 decide o modal e cota entre
transportadoras**. Quando o escolhido é Lalamove, o Loggi pede a corrida ao Lalamove V2 (evento `corrida.solicitada`).
O Lalamove V2 executa e devolve `corrida.status` ao Loggi e ao Promo Champions. O Lalamove V2 também é o
**cadastro-mestre de motoristas** (D34).
(`~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md:88-89,173,229,266`;
`claude-planos-07-Lalamove_V2.md`)

**O que NÃO é responsabilidade dele (fronteiras):**
- **Escolher o modal/transportadora e cotar entre transportadoras**: é do Loggi Flow V2 (`claude-planos-07-Lalamove_V2.md`, "Não é dono de decidir o modal nem de cotar entre transportadoras").
- **Expedição, recebimento físico, conferência, triagem e estoque**: são do Estoki V2 (ES-01: recebimento criado pela coleta, `claude-planos-08-Estoki_V2.md:16`).
- **Decidir se a coleta é interna ou externa**: é do Promo Supply V2 (SU-29: coleta interna → Lalamove, externa → Loggi, `claude-planos-03-Promo_Supply_V2.md:70`).
- **Dono do pedido de venda e do pós-venda**: é o Promo Champions V2.1 (só recebe status da entrega).
- **WhatsApp com cliente**: é do Zapp Web V2. O Lalamove V2 apenas pede envios (motorista, contato de coleta/entrega) por ele.
- **Frete de transportadora (Rodonaves, Braspress, etc.)**: Loggi Flow.
- **Fast Gravações**: nenhuma relação encontrada no código nem nos planos.

---

## 3. Funcionalidades exaustivas

### 3.1 Todas as rotas do app (57), a partir de `src/App.tsx:145-215` e `inventario/estado/rotas.json`

Papel mínimo: viewer < operator < manager < admin. "MFA" = exige segundo fator (17 rotas).

**Públicas / autenticação**

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/auth` | AuthPage | Login por e-mail/senha ou passkey; edges `login-guard` (IP, bloqueio por tentativas) e `passkey-login` | [REAL] |
| `/forgot-password` | ForgotPassword | Pede reset; o pedido vai para a fila de aprovação de reset (admin aprova) | [REAL] |
| `/reset-password` | ResetPassword | Define nova senha | [REAL] |
| `/mfa-verify` | MFA verify | Digita o código do 2º fator (`mfa-session-log`) | [REAL] |
| `/mfa-enroll` | MFA enroll | Cadastra o 2º fator | [REAL] |
| `/unauthorized` | Unauthorized | "Sem permissão" | [REAL] |
| `*` | NotFound | Página 404 | [REAL] |

**Principal**

| Rota | Tela | Papel | O que faz / botões | Status |
|---|---|---|---|---|
| `/`, `/dashboard` | DashboardRedesigned | viewer | Cartões "Total Pedidos, Ativas, Concluídas, Pendentes, Alertas, Tempo Médio, No Prazo, Motoristas"; blocos "Atenção Necessária" e "Ação Rápida"; chatbot de rotas por IA (`route-analyzer`: "Analisar rotas ativas", "Performance dos motoristas", "Verificar alertas") | [REAL] em código; sem dados reais (seed) |
| `/orders` | OrdersPage | operator | Lista de pedidos com filtros, "Atualizar pedidos", **exportar para Excel**, **Novo pedido** (NewOrderDialog), **Buscar pedido por ID** (FetchOrderDialog), **Importar CSV de IDs** (até 500, cada ID = chamada paga), modal do pedido com **Cancelar**, **Trocar motorista**, **Taxa de urgência**, **adicionar/bloquear na frota**, **Avaliar motorista** | [REAL] em código |
| `/contacts` | ContactsPage | operator | "Contatos salvos": remetentes/destinatários (`contacts.kind`: sender/recipient/both), busca e filtro por tipo | [REAL] |
| `/drivers` | DriversPage | operator | Lista de motoristas (status APPROVED/PENDING_APPROVAL/BLOCKED/WHITELIST/BLACKLIST), estatísticas, confirmação de ações | [REAL] |
| `/lalamove-operacoes` | LalamoveOperationsPage | operator | "Histórico, financeiro, cupons e frota diretamente da conta corporativa": painéis UAPI de histórico por cursor, extrato/comprovantes, cupons e frota corporativa | [PARCIAL]: depende de sessão UAPI (0 sessões em produção) |

**Operações**

| Rota | Tela | Papel | O que faz | Status |
|---|---|---|---|---|
| `/approvals` | ApprovalsPage | manager | Fila de aprovação manual de motorista (pendentes e histórico); RPCs `aprovar_motorista_da_fila` / `rejeitar_motorista_da_fila` / `classificar_motorista_da_fila` (`src/hooks/useApprovalActions.ts:31,48`) | [REAL] em código |
| `/incidents` | IncidentsPage | operator | "Lista de Incidentes" (desvio de rota, parada longa, atraso, reclamação, avaria) | [REAL] |
| `/evaluations` | EvaluationsPage | operator | Avaliações de motorista, botão "Avaliar motorista" (`evaluate-driver`) | [REAL] |
| `/live-map` | LiveMap | viewer | Mapa ao vivo das corridas ativas (`geo-gateway`, `get-mapbox-token`; `simulate-driver-movement` só em dev) | [REAL] |
| `/map` | — | — | Redireciona para `/live-map` | [REAL] |

**Analytics**

| Rota | Papel | O que faz | Status |
|---|---|---|---|
| `/analytics` | viewer | Painel analítico de pedidos | [REAL] em código |
| `/delivery-metrics` | viewer | Métricas de entrega (prazo, atraso) | [REAL] em código |
| `/heatmap` | viewer | Mapa de calor das coletas/entregas | [REAL] em código |
| `/map-tools` | manager | Ferramentas de mapa (geocodificação, rotas) via `geo-gateway` | [REAL] em código |
| `/metrics` | viewer | Métricas gerais | [REAL] em código |
| `/reports` | viewer | Relatórios | [REAL] em código |
| `/reports/advanced` | viewer | Relatórios avançados (lê department/cost_center, que nunca são gravados: `src/hooks/useAdvancedReports.ts:169`) | [PARCIAL] |
| `/sla` | viewer | Dashboard de SLA | [REAL] em código |

**Notificações**

| Rota | Papel | O que faz | Status |
|---|---|---|---|
| `/alerts` | operator | Alertas abertos (motorista parado, atraso, POD faltando, etc.) e reconhecimento | [REAL] (1.497 alertas em produção, segundo a auditoria de 05/12) |
| `/alert-configurations` | manager | Liga/desliga cada tipo de alerta, canais, destinatários, escalonamento; botão de teste (`test-notification`) | [REAL] em código; em produção tudo desligado e `recipients=[]` (`PENDENCIAS...:343`) |
| `/notification-history` | viewer | Histórico de notificações | [PARCIAL]: a tela que lê o ledger (etapa 138) está pendente (`docs/agentes/mensageria.md`, "O que ainda não existe") |

**Integrações** (todas exigem MFA)

| Rota | Papel | O que faz | Status |
|---|---|---|---|
| `/bitrix24` | manager | "Vincular Pedidos a Deals", "Mapeamento Status → Estágio", "Histórico de Sincronização", "Configurações"; botão que drena a fila (`bitrix24-process-queue`) | [PARCIAL]: integra **deals**, não o SPA 1690; sem credenciais |
| `/external-data` ("Base CRM") | manager | Consulta empresas, fornecedores e filiais do banco externo (`external-companies`) | [PARCIAL] |
| `/settings/lalamove` | manager | Credenciais e ambiente (sandbox/production), teste de webhook | [REAL] em código; a tela não lê `lalamove_webhook_config` (`PENDENCIAS...:2101-2102`) |
| `/settings/maps` | manager | Provedor de mapa (Mapbox/Google), orçamento, rotação de token (`geo-admin`) | [REAL] |
| `/settings/messaging` | **admin** | Configuração de mensageria (Zapp/Evolution, SMS) e teste | [PARCIAL]: sem segredos em produção |
| `/settings/uapi` | manager | Login/sessão UAPI do portal Lalamove | [PARCIAL] |
| `/webhooks` | manager | Eventos de webhook recebidos: "Ver payload", "Marcar como processado", "Reprocessar", "Remover" | [REAL] |

**Sistema**

| Rota | Papel | O que faz |
|---|---|---|
| `/cache-monitoring`, `/cache-status` | manager | Monitor do cache (views materializadas, geo_cache) |
| `/error-monitoring` | manager | Erros de runtime (`runtime_error_logs`) |
| `/job-queue` | manager | Fila de jobs (`job_queue`), reprocessar |
| `/lalamove-quota` | admin+MFA | "Quota Lalamove": uso atual, chamadas em 24 h, quota crítica, erros HTTP, endpoints mais chamados |
| `/performance` | manager | Telemetria de consultas |
| `/rate-limiting` | admin+MFA | Limites de chamadas |
| `/risk-rules` | manager+MFA | Regras de risco (`risk_rules`) usadas no score do motorista |
| `/settings` | manager | Configurações gerais: motorista parado, atraso, desvio de rota, som, push |
| `/slo` | manager | Objetivos de nível de serviço |
| `/system-health`, `/system-health-expanded` | manager | Saúde do sistema e das APIs externas (`check-external-api`) |
| `/telemetria` | admin+MFA | Telemetria |

Todas: [REAL] em código (telas de operação interna; uso em produção NÃO VERIFICADO).

**Segurança** (admin + MFA): `/geo-blocking` (bloqueio por país), `/ip-whitelist`, `/password-reset-approvals`
(aprovar reset de senha), `/permissions`, `/roles` (papéis), `/security` (sessões MFA, passkeys). [REAL]

**Mais** (viewer): `/preferences`, `/profile`. [REAL]

### 3.2 Criar uma corrida: tela "Novo pedido" (`src/components/orders/NewOrderDialog.tsx`, 1.220 linhas) [REAL em código]

- **Campos**: remetente e destinatário (nome e telefone, com seletor de contatos salvos); endereço de coleta e de
  entrega com CEP e autocomplete. O autocomplete também sugere **fornecedores e filiais** do banco externo
  (`AddressAutocomplete.tsx:41-53`). Cidade da coleta (padrão `BR CWB`); tipo de veículo (padrão `LALAGO`);
  observações; item (quantidade, peso, categorias, manuseio); pedidos especiais; **ID interno**; agendamento.
- **Bloco "Guardian"**: notificar fornecedor, contato do fornecedor (WhatsApp), foto obrigatória (POD), alerta de
  motorista parado (minutos), raio e ETA de "aproximação", avisar contato de entrega.
- **Cotação**: `lalamove-api` com `action:'quotation'` e **só 2 paradas**, coleta e uma entrega (`:325-340`).
- **Revalida a cotação antes de criar** (validade de ~5 min). Se o preço mudou, pede confirmação (`:404-427`).
- **Cria o pedido** com `action:'order'`: remetente = parada 0, destinatário = parada 1 (`:430-470`). O backend grava em
  `lalamove_orders` com `status='ASSIGNING_DRIVER'` (`lalamove-api/index.ts:820`). Se a gravação falhar, a API
  devolve o erro `ORDER_NOT_PERSISTED` (o pedido já foi pago na Lalamove) (`:799-912`).
- **Não registra quem pediu**: o formulário não tem campo de solicitante, departamento ou centro de custo
  (as colunas `department`/`cost_center` existem em `types.ts:1891-1963`, mas ninguém as grava).

### 3.3 Catálogo Lalamove Brasil (`src/lib/lalamoveCatalog.ts`, `src/types/lalamove.ts`)

**14 tipos de veículo** (`lalamoveCatalog.ts:35-137`):

| Código | Rótulo | Peso máx. | Cidades |
|---|---|---|---|
| LALAGO | Lalago (moto) | 20 kg | todas |
| LALAPRO | Lalapro (moto) | 20 kg | SAO, RIO |
| LALAGOFOUR | Lalago 4h | 20 kg | RIO, SAO |
| CAR | Carro | 300 kg | todas |
| CARFOURH | Carro 4h | 300 kg | SAO |
| HATCHBACK | Hatchback | 200 kg | todas |
| HATCHFOURH | Hatchback 4h | 200 kg | SAO |
| UV_FIORINO | Fiorino | 500 kg | 12 cidades |
| UV_4H | Fiorino 4h | 500 kg | BHZ, BSB, RIO, SAO |
| VAN | Van | 1.000 kg | BHZ, BSB, CWB, POA, RIO, SAO |
| VANFOURH | Van 4h | 1.000 kg | BHZ, RIO, SAO |
| TRUCK330 | Caminhão 3/4 | 1.500 kg | 7 cidades |
| TRUCK3_5T | Caminhão 3,5t | 2.500 kg | SAO |
| TRUCK_6H | Caminhão 6h | 1.500 kg | BHZ, RIO, SAO |

- **16 cidades**: AJU, BEL, BHZ, BSB, CWB, FLN, FOR, GYN, MAO, POA, RAO, REC, RIO, SAO, SLZ, SSA (`types/lalamove.ts:37-40`).
- **28 pedidos especiais** por serviço; refrigerado, isolado e congelado só em SP (`lalamoveCatalog.ts:149-156`).
- O filtro de serviço por praça entrou na PR #133 (`docs/PLANO_ESTADO_LALAMOVE_V2_2026-11-21.md`).

### 3.4 Ações da API Lalamove v3 (edge `lalamove-api`, mapa de papéis em `index.ts:738-754`)

| Ação | Papel | O que faz | Status |
|---|---|---|---|
| `cities` | viewer | Lista cidades e serviços | [REAL] |
| `quotation` / `get-quotation` | operator / viewer | Cria e consulta cotação (preço, distância, validade) | [REAL] |
| `order` | operator | Cria a corrida (**é paga**) e grava `lalamove_orders` + paradas (`coordinates.ts`) | [REAL] |
| `get-order` / `fetch-order` | viewer | Consulta pedido; `fetch-order` importa um pedido existente pelo ID | [REAL] |
| `fetch-orders-bulk` / `sync` | manager | Busca em lote e ressincroniza status (`statusMap` em `:563-572`) | [REAL] |
| `get-driver` | viewer | Dados do motorista (nome, placa, telefone, foto) | [REAL] |
| `cancel` | operator | Cancela com motivo (`:1011-1016`). A Lalamove só permite em ASSIGNING_DRIVER ou até 5 min após ON_GOING; depois responde 409. Grava `status='CANCELLED'` (`:1043-1053`) | [REAL] |
| `edit-order` | operator | Edita o pedido na Lalamove. Regra da API (diagrama `edit-order-scenario.png` da documentação da Lalamove guardado no servidor, sem data): só edita com o pedido em andamento (`ONGOING`) e **sem mudar os dados da coleta** — endereço de coleta, nome e telefone do remetente; nesses casos, ou depois da coleta, a resposta é `422 ERR_ORDER_EDIT` e o pedido não muda. O código já trava pela situação do pedido (`src/lib/lalamoveOrderEdit.ts:99-113`); se trava a mudança dos dados da coleta: NÃO VERIFICADO. Quando a tela for feita, bloquear esses três campos (C10-4-03) (C10, v1.7) | [PARCIAL]: nenhuma tela chama (grep em `src` sem resultado) |
| `change-driver` | manager | Troca o motorista. Pela documentação da API (diagrama `change-driver-scenario.png` guardado no servidor, sem data — conferir na documentação atual da Lalamove), a Lalamove só aceita com o pedido em andamento (`ONGOING`), **depois de 15 min do aceite** e antes da coleta; antes disso, ou depois da coleta, responde `422 ERR_CHANGE_DRIVER` e o motorista continua o mesmo. Isso bate com a regra dos capítulos ("só 15 min depois da designação", P26). **Lacuna:** a tela libera a troca a qualquer momento antes da coleta (`src/lib/lalamoveOrderEdit.ts:135-142`); falta bloquear nos primeiros 15 min (§8) (corrigido: dizia "até 15 min após o aceite"; C10-4-01) (C10, v1.7). Motivos em `:441-447`; `DRIVER_ASKED_FOR_MORE_MONEY` não é motivo oficial | [REAL] (modal do pedido, `OrderDetailModal.tsx:120`) |
| `priority-fee` | manager | Taxa de urgência (só pode aumentar). Pela documentação da API (diagrama `add-priority-fee-scenarios.png` guardado no servidor, sem data), só vale **enquanto a Lalamove procura motorista** (`ASSIGNING_DRIVER`); depois do aceite, a resposta é `422 ERR_INVALID_STATUS`; valor menor que o anterior recebe `422 ERR_INVALID_TIPS`; quando entra, chega o evento `ORDER_AMOUNT_CHANGED`. **Lacuna:** a tela libera a taxa até a coleta, inclusive com o pedido em andamento (`src/lib/lalamoveOrderEdit.ts:126-133`); falta bloquear depois do aceite (§8) (C10-4-02) (C10, v1.7). Histórico em `lalamove_priority_fee_history` (`:1089-1170`) | [REAL] (`OrderDetailModal.tsx:177`) |
| `set-webhook` / `webhook-selftest` | admin | Registra a URL do webhook na Lalamove e testa a assinatura. Não grava em `lalamove_webhook_config` (`PENDENCIAS...:765-767`) | [PARCIAL] |

**Multiparadas (rota com várias entregas)**: o backend aceita `stops[]` e `isRouteOptimized` (`lalamove-api/index.ts:322,350`).
O webhook trata `DRIVER_STOP_COMPLETED` e avança para a próxima parada (`lalamove-webhook/index.ts:436-440`), e há o
aviso M6 "próxima parada" para pedidos com 3+ paradas (`docs/agentes/mensageria.md`). **Mas a tela só cria 2 paradas**
→ [PARCIAL].

**Custos**: `total_cost`/`currency` vêm do `priceBreakdown` da cotação (`lalamove-api/index.ts:826`). Taxa de urgência,
mudança de valor (`ORDER_AMOUNT_CHANGED`) e taxa de espera chegam por webhook. O financeiro real (carteira, extrato,
comprovantes) só pela UAPI (`lalamove_uapi_statement_item`, `UapiStatementPanel`). Alerta `WALLET_LOW_BALANCE` quando o
saldo fica abaixo de 50 (`lalamove-webhook/index.ts:1169`). Não há centro de custo nem rateio por pedido/cliente.

### 3.5 UAPI (portal corporativo `br-uapi.lalamove.com`) [PARCIAL]

- Login do portal com token de 24 h e refresh de uso único, protegido pelo WAF "Argus". Usada para **carteira,
  extrato, histórico (`order_list_new`, 7.740 pedidos históricos extraídos), cupons e frota corporativa**
  (motoristas favoritos/bloqueados).
- Edges: `lalamove-uapi` (proxy) e `lalamove-token-refresh` (cron de hora em hora, minuto 17, `docs/CRON_JOBS.md`).
- Em produção: `lalamove_uapi_sessions = 0` → nada disso funciona hoje (`docs/PLANO_ESTADO_LALAMOVE_V2_2026-11-21.md`).

### 3.6 Motorista: score de risco, aprovação e frota [REAL em código]

- **Gatilho**: o webhook de motorista atribuído chama `evaluate-driver` (`lalamove-webhook/index.ts:655-667`).
- **Score** (`evaluate-driver/risk.ts`): falha 25%, incidentes 20%, atraso 15%, avaliação 15%, recência 15%, volume
  10%. Faixas LOW, MEDIUM, HIGH, CRITICAL (`docs/agentes/regras-dominio.md`).
- **Decisão** (`evaluate-driver/index.ts:77-135, 405-460, 592-640`):
  - BLACKLIST → bloqueio automático.
  - WHITELIST → aprovação automática.
  - **Primeira entrega do motorista** → aprova, mas pede aprovação manual.
  - CRITICAL → bloqueia (`drivers.status='BLOCKED'`), alerta `DRIVER_BLOCKED` e recomenda "trocar motorista".
  - HIGH → aprovação manual.
  - MEDIUM → aprovado com alerta ("monitorar").
  - LOW → aprovado.
- **Aprovação manual** vai para `driver_approval_queue` com prioridade e urgência por tempo de espera
  (<5, 5–15, 15–30, >30 min) + alerta `APPROVAL_REQUIRED`. O gestor decide em `/approvals`.
- **Rejeitar na fila NÃO troca o motorista na Lalamove sozinho**: a troca é o botão "Trocar motorista" do pedido
  (`OrderDetailModal.tsx:120`).
- **Frota corporativa** (adicionar/bloquear motorista na conta Lalamove): modal do pedido (`OrderDetailModal.tsx:139`)
  + painel UAPI.

### 3.7 Rastreio, alertas e "Guardian" [REAL em código]

- `DRIVER_LOCATION_UPDATED` → `active_tracking` (posição atual) + `tracking_events` (particionada por mês)
  (`lalamove-webhook/index.ts:787`).
- Cron `check-driver-alerts` a cada 2 min: motorista parado (limiar por pedido), M2 "confirmação com prazo"
  (pede "1 = coletado / 2 = problema" 2 min após a atribuição; sem resposta em 5 min → `DRIVER_NO_CONFIRMATION`),
  M11 lembrete do agendado 30 min antes (`docs/agentes/mensageria.md`).
- Geocercas (trigger `geo_evaluate_tracking`): aproximação e chegada na coleta e na entrega → `order_geo_events` →
  aviso ao contato.
- `escalate-alerts` (5 min): escala alerta sem reconhecimento. `send-notification` envia.
- **Na prática nada sai**: produção sem segredos Zapp/Evolution/SMS/Resend/Slack, `alerts_sent = 0`
  (`PENDENCIAS...:798,804`).

### 3.8 Comprovantes (POP/POD) [REAL em código, nunca exercitado]

- `POP_STATUS_CHANGED` → `lalamove_stops.pop_status='picked_up'` (`lalamove-webhook/index.ts:928`).
- `POD_STATUS_CHANGED` → `lalamove_stops` + `lalamove_stop_proofs` (fotos). Se falhar, alerta `POD_FAILED` (`:854`).
- Pedido com `requires_pod` e sem POD → alerta `MISSING_POD`. Job `pod_fetch` na fila (`job-worker/index.ts:1223`).
- `DELIVERY_CODE_STATUS_CHANGED` (código de entrega) (`:973`).
- Em produção: `lalamove_stops = 0` (`PENDENCIAS...:804`).

### 3.9 Edge functions (31), uma linha cada (`inventario/estado/edges.json`; `verify_jwt=false` marcado com †)

| Edge | O que faz |
|---|---|
| `bitrix24-oauth-callback` † | Retorno do OAuth do Bitrix24 |
| `bitrix24-process-queue` | Drena a fila `bitrix24_sync` (só por botão; sem cron) |
| `bitrix24-sync` | get_auth_url, refresh_token, **sync_order** (`crm.deal.update` + `crm.activity.add`), status, deals, disconnect |
| `check-driver-alerts` | Cron 2 min: motorista parado, confirmação M2, lembrete M11, próxima parada M6 |
| `check-external-api` | Health check das APIs externas |
| `escalate-alerts` | Cron 5 min: escala alertas não reconhecidos |
| `evaluate-driver` | Score de risco do motorista e decisão (aprovar/manual/bloquear) |
| `external-companies` | Lê empresas/fornecedores/filiais do banco externo `doufsxqlfjyuvxuezpln` |
| `external-db-bridge` | Ponte admin para banco externo |
| `geo-admin` | Rotaciona/revoga token Mapbox |
| `geo-gateway` | Camada única de mapas (Mapbox/Google, cache, orçamento) |
| `get-mapbox-token` | Entrega token público de mapa ao front |
| `job-worker` | Processa `job_queue`: webhook, notification, evaluation, bitrix_sync, email, whatsapp, slack, lalamove_sync, pod_fetch, geo_backfill, route_plan, eta_refresh (`index.ts:1191-1235`) |
| `lalamove-api` | BFF da API v3 (cotação, pedido, cancelamento, motorista, taxa, webhook) |
| `lalamove-gateway` | Roteia ações para `lalamove-api`/`lalamove-uapi` |
| `lalamove-token-refresh` | Cron horário: renova o token UAPI |
| `lalamove-uapi` | Proxy do portal UAPI (carteira, extrato, histórico, cupons, frota) |
| `lalamove-webhook` † | Recebe e valida (HMAC) os eventos da Lalamove e aplica status/efeitos |
| `llm-wh` † | Proxy de URL curta para o webhook |
| `login-guard` † | Registra IP do login e bloqueia por excesso de tentativas |
| `mcp-query` † | Introspecção do banco para admin |
| `mfa-session-log` | Log de sessões MFA |
| `new-device-alert` | E-mail de "novo dispositivo" (Resend) |
| `passkey-login` | Login por passkey (WebAuthn) |
| `rotate-tokens` | Rotação de tokens Bitrix |
| `route-analyzer` | Chat de IA sobre rotas/motoristas/alertas (Lovable AI, custo por token; só admin/manager) |
| `send-notification` | Despacho multicanal: WhatsApp (Zapp/Evolution), e-mail (Resend), Slack, SMS, Bitrix24, n8n |
| `simulate-driver-movement` | Só dev: movimento falso de motorista |
| `telemetry-csp-report` † | Recebe relatórios CSP (sem chamador) |
| `test-notification` | Envio de teste por canal |
| `zapp-callback` | Recebe eventos do Zapp (entregue/lido/resposta) com HMAC e anti-replay de 5 min. Em produção está com verify_jwt=true, então o callback seria recusado (`PENDENCIAS...`) |

### 3.10 Tabelas principais (entidades) e campos-chave

| Tabela | Para quê | Campos-chave |
|---|---|---|
| `lalamove_orders` | A corrida | lalamove_order_id, status, lalamove_status, internal_status, internal_order_id, service_type, scheduled_at, total_cost, currency, priority_fee, share_link, driver_id, requires_pod, pod_received, auto_notify_supplier, supplier_contact, stalled_threshold, quotation_expires_at, outcome, is_urgent, delay_minutes, custom_rating, **source, department, cost_center, bitrix24_deal_id, spa_id, spa_category_id** (`types.ts:1891-1963`) |
| `lalamove_stops` | Paradas (coleta/entregas) | stop_index, endereço/coord., contact_phone, pod_status, pop_status, completed_at |
| `lalamove_stop_proofs` | Fotos/assinatura de POD | — |
| `lalamove_status_history` | Linha do tempo de status | — |
| `lalamove_priority_fee_history` | Taxas de urgência | — |
| `lalamove_order_replacements` | Pedido substituído (`ORDER_REPLACED`) | — |
| `lalamove_webhook_config`, `webhook_events` | URL registrada / eventos recebidos | — |
| `lalamove_uapi_sessions`, `lalamove_uapi_snapshot`, `lalamove_uapi_statement_item` | Sessão e financeiro do portal | — |
| `lalamove_rate_limits` | Cotas da API | — |
| `drivers`, `driver_evaluations`, `driver_incidents`, `driver_approval_queue`, `driver_locations` | Motorista, score, incidentes, aprovação, posições | status, blacklisted/whitelisted, completed_deliveries |
| `active_tracking`, `tracking_events` (2026m05–m10) | Rastreio | tracking_status ACTIVE/ENDED |
| `alerts`, `alert_configurations`, `alert_dedup`, `alerts_sent` | Alertas e envios | type, severity, acknowledged_at |
| `contacts` | Remetentes/destinatários salvos | kind |
| `notification_messages`, `notification_routes`, `notification_optouts`, `message_templates`, `messaging_settings`, `messaging_usage` | Mensageria | status, shadow_mode, whatsapp_provider, sms_provider |
| `order_geo_events`, `geo_*` (budget, cache, defaults, price_list, settings, usage), `region_cache`, `map_settings_overrides` | Geocercas e mapas | notification_status |
| `bitrix24_tokens`, `bitrix24_sync`, `bitrix24_spa_sync`, `bitrix24_stage_mappings`, `bitrix24_activities` | Integração Bitrix | sync_status |
| `job_queue`, `job_queue_processing_log`, `cron_job_logs` | Fila e agendamentos | type, status |
| `risk_rules`, `feature_flags`, `report_presets`, `saved_filters` | Regras e preferências | — |
| Segurança: `user_roles`, `role_permissions`, `permissions`, `mfa_sessions`, `user_passkeys`, `webauthn_challenges`, `user_devices`, `new_device_alerts`, `login_attempts`, `auth_logs`, `blocked_ips`, `ip_whitelist`, `geo_blocks`, `password_reset_requests/tokens`, `email_verifications`, `audit_log`, `security_test_logs`, `rate_limit_logs` | Acesso | — |
| Observabilidade: `system_logs`, `runtime_error_logs`, `query_telemetry`, `cache_refresh_log`, `contract_version_usage(_monthly)`, `mcp_diagnostics_grants` | Monitoramento | — |

---

## 4. Ciclo de vida e estados

### 4.1 Status da corrida **na Lalamove** (API v3), em ordem (`src/types/lalamove.ts:44-75`; rótulos em `src/lib/lalamoveTimeline.ts:24-33`)

| # | Status Lalamove | Rótulo na tela | Gatilho |
|---|---|---|---|
| 0 | `ASSIGNING_DRIVER` | Buscando motorista | Pedido criado (`action:'order'`) |
| 1 | `ON_GOING` | Motorista a caminho | Motorista aceitou (webhook `ORDER_STATUS_CHANGED` + `DRIVER_ASSIGNED`) |
| 2 | `PICKED_UP` | Coletado | Motorista confirmou coleta no app (webhook; POP) |
| 3 | `DELIVERING` | Em entrega | Usado só no front/aliases; o backend o trata como ON_GOING |
| 4 | `COMPLETED` | Concluído | Última parada entregue (webhook; POD) |
| 4 | `CANCELED` | Cancelado | Botão "Cancelar" (operator) ou cancelamento pela Lalamove/motorista |
| 4 | `REJECTED` | Rejeitado | Lalamove recusou o pedido |
| 4 | `EXPIRED` | Expirado | Nenhum motorista aceitou no prazo |

Aliases aceitos no front: PENDING→ASSIGNING_DRIVER, MATCHED/ACCEPTED→ON_GOING, IN_TRANSIT→DELIVERING,
DELIVERED→COMPLETED, CANCELLED→CANCELED (`lalamoveTimeline.ts:36-53`).

### 4.2 Status **interno** do pedido (enum `order_status` no banco)

Valores: `PENDING, MATCHED, ON_GOING, PICKED_UP, COMPLETED, CANCELLED, REJECTED, EXPIRED`
(`supabase/migrations/20251224143803...sql:6-15`) + `QUOTED, ASSIGNING_DRIVER, DELIVERING`
(`20261122120000_baseline_order_status_values.sql:16-18`; `src/integrations/supabase/types.ts:5110-5123`).

| Ordem (posto) | Interno | Vem de | Quem/o quê dispara |
|---|---|---|---|
| — | `QUOTED` "Cotado" | — | **Nunca gravado pelo backend**: existe no enum e nos rótulos (`OrderCard.tsx:22`), mas nenhuma edge escreve |
| 0 | `ASSIGNING_DRIVER` | criação | `lalamove-api` grava o status cru ao criar (`index.ts:820`) |
| 0 | `PENDING` | ASSIGNING_DRIVER | sincronização/webhook (`_shared/orderStatus.ts:39-49`; `lalamove-api/index.ts:563-572`) → **dois nomes para o mesmo estado** |
| 0 | `MATCHED` | DRIVER_ASSIGNED/DRIVER_CHANGED | webhook (`lalamove-webhook/index.ts:623`) + avaliação do motorista |
| 1 | `ON_GOING` | ON_GOING ou DELIVERING | webhook `ORDER_STATUS_CHANGED` (`:713-749`) |
| 2 | `PICKED_UP` | PICKED_UP | webhook (`:755`) → `efeitoPickedUp` (marca a parada como concluída) |
| 4 | `COMPLETED` | COMPLETED | webhook (`:766`) → `efeitoCompleted` (soma entregas do motorista) |
| 4 | `CANCELLED` | CANCELED | botão Cancelar (`lalamove-api/index.ts:1043-1053`) ou webhook (`:779`) → `efeitoCancelled` |
| 4 | `REJECTED` / `EXPIRED` | idem | webhook |
| — | `DELIVERING` | — | existe no enum, mas o backend converte para ON_GOING |

**Regra de transição** (`_shared/orderStatus.ts:76-100`). O evento é ignorado quando:
- o estado atual é terminal (COMPLETED, CANCELLED, REJECTED, EXPIRED);
- o novo status tem posto menor que o atual (evento atrasado);
- o status é o mesmo;
- o `previousStatus` informado pela Lalamove diverge do atual;
- o status é desconhecido (`UNKNOWN_STATUS_IGNORED`).

Não há CHECK de transição no banco: a regra vive só na edge (pendência P-09).

### 4.3 Paradas, comprovantes e rastreio (CHECKs nas migrations)

- `lalamove_stops.pod_status`: `NOT_REQUIRED → pending → delivered | failed` (webhook POD).
- `lalamove_stops.pop_status`: `NOT_REQUIRED | pending → picked_up | failed` (webhook POP).
- `active_tracking.tracking_status`: `ACTIVE → ENDED` (fim da corrida).
- `delivery_outcome` (resultado): SUCCESS, FAILED, DAMAGED, STOLEN, LATE, WRONG_ADDRESS, CUSTOMER_UNAVAILABLE.

### 4.4 Motorista e aprovação

- `driver_status`: `PENDING_APPROVAL → APPROVED | BLOCKED`; listas `WHITELIST` / `BLACKLIST` (decisão do `evaluate-driver`, ou manual em `/drivers`).
- `approval_status` (fila): `PENDING → APPROVED | REJECTED` (gestor em `/approvals`). `approval_priority`: LOW, MEDIUM, HIGH, URGENT, CRITICAL.
- Faixa de risco: LOW, MEDIUM, HIGH, CRITICAL.
- Papel do motorista na mensageria: driver, pickup_contact, delivery_contact, internal (e supplier, customer).

### 4.5 Incidentes e alertas

- `incident_type`: ROUTE_DEVIATION, LONG_STOP, LATE_DELIVERY, CUSTOMER_COMPLAINT, DAMAGE, OTHER. `incident_severity`: LOW, MEDIUM, HIGH, CRITICAL.
- `alert_type` (17): DRIVER_BLOCKED, ROUTE_DEVIATION, DRIVER_STOPPED, LATE_DELIVERY, APPROVAL_REQUIRED, ORDER_CANCELLED, INTEGRATION_FAILURE, DRIVER_APPROACHING_PICKUP, DRIVER_ARRIVED_PICKUP, DRIVER_APPROACHING_DELIVERY, DRIVER_ARRIVED_DELIVERY, ETA_DELAY, SUPPLIER_DELAY_NOTICE, MISSING_POD, GEO_BUDGET_WARNING, DRIVER_ASSIGNED, DRIVER_NO_CONFIRMATION. `alert_severity`: INFO, WARNING, CRITICAL.

### 4.6 Filas e mensagens

- `job_queue.status`: `PENDING → PROCESSING → COMPLETED | FAILED | CANCELLED`.
- `bitrix24_spa_sync.sync_status`: `pending → success | error` (trigger `trigger_bitrix24_sync` em mudança de status, `20261213090000_fila_bitrix24_drenagem_automatica.sql`).
- `notification_messages.status`: `queued → sent → delivered → read` | failed | uncertain | expired | suppressed.
- `order_geo_events.notification_status`: queued, deferred, sent, failed, no_recipient, skipped, cancelled.
- Reset de senha: pending → approved | rejected.
- Ambiente Lalamove: sandbox | production.

### 4.7 Eventos de webhook tratados (`lalamove-webhook/index.ts`)

| Evento | Efeito |
|---|---|
| ORDER_STATUS_CHANGED (`:713`) | Aplica o status (regra 4.2) |
| DRIVER_ASSIGNED / DRIVER_CHANGED (`:623`) | MATCHED, avaliação do motorista, aviso ao motorista (`:708`) |
| ORDER_PICKED_UP / ORDER_COMPLETED / ORDER_CANCELLED (`:755`, `:766`, `:779`) | Status + efeitos |
| DRIVER_LOCATION_UPDATED (`:787`) | Rastreio |
| DRIVER_STOP_COMPLETED (`:436-440`) | Avança a parada |
| POD_STATUS_CHANGED (`:854`) / POP_STATUS_CHANGED (`:928`) | Comprovantes |
| DELIVERY_CODE_STATUS_CHANGED (`:973`) | Código de entrega |
| ORDER_REPLACED (`:996`) / ORDER_EDITED (`:1072`) / ORDER_CREATED (`:1111`) | Substituição, edição e criação |
| ORDER_AMOUNT_CHANGED (`:1138`) | Novo valor |
| WALLET_BALANCE_CHANGED (`:1169`) | Saldo; alerta abaixo de 50 |

Em produção: 1 ORDER_STATUS_CHANGED (25/11), 214 SIGNATURE_MISSING, 223 SIGNATURE_INVALID (`PENDENCIAS...:906`).

---

## 5. Perfis e papéis

`app_role`: **admin (4) > manager (3) > operator (2) > viewer (1)**. A tabela `user_roles` e as permissões finas ficam
em `role_permissions` / `permissions`. MFA é obrigatório em 17 rotas.

| Papel | Pode | Evidência |
|---|---|---|
| viewer | Ver dashboard, mapas, relatórios, SLA; consultar cidades, pedido, cotação, motorista | `lalamove-api/index.ts:738-754`; `rotas.json` |
| operator | + cotar, **criar corrida**, cancelar, editar; pedidos, contatos, motoristas, incidentes, avaliações, alertas, Operações UAPI | idem |
| manager | + trocar motorista, taxa de urgência, sincronização em lote; aprovações, integrações (Bitrix, Base CRM, Lalamove, mapas, UAPI, webhooks), regras de risco, sistema | idem |
| admin | + registrar webhook; mensageria, quota, rate limiting, telemetria e toda a área de Segurança | idem |

O mapeamento cargo → papel não está documentado (**NÃO VERIFICADO**).

---

## 6. Integrações

### 6.1 Externas

| Integração | Sentido | Meio | Status | Evidência |
|---|---|---|---|---|
| **API Lalamove v3** | saída + entrada | HMAC (`{ts}\r\n{METHOD}\r\n{PATH}\r\n\r\n{BODY}`), `Market: BR`, Request-ID; webhook assinado | [REAL] em código; **nunca operou em produção** (50 pedidos seed, webhook só com eventos inválidos) | `lalamove-api`, `lalamove-webhook`; `docs/PLANO_ESTADO...2026-11-21.md` |
| **UAPI (portal Lalamove)** | saída | sessão do portal | [PARCIAL] (0 sessões) | `lalamove-uapi`, `lalamove-token-refresh` |
| Mapbox / Google Maps | saída | `geo-gateway` com cache e orçamento | [REAL] (62 chamadas Google em 21-22/11) | `PENDENCIAS...:150` |
| Lovable AI | saída | `route-analyzer` | [REAL], com custo por token | AGENTS.md |
| Resend (e-mail) | saída | `send-notification`, `new-device-alert` | [PARCIAL]: sem segredo em produção | `PENDENCIAS...:798` |
| SMS (Comtele/Zenvia/Twilio) | saída | `_shared/channels/sms.ts` | [PARCIAL]: `sms_provider='none'` | idem |
| Slack | saída | `send-notification` | [PARCIAL]: sem segredo | idem |

### 6.2 Com os sistemas da Promo

| Sistema | O que deveria trafegar | O que existe hoje | Status | Evidência |
|---|---|---|---|---|
| **Loggi Flow V2** | ENTRADA `corrida.solicitada` (coleta_id, endereços, volumes) via HMAC; SAÍDA `corrida.status` | Nada no Lalamove V2. **O Loggi tem edges próprias `lalamove-api`, `lalamove-tracking` e `lalamove-webhook`** (sobreposição), tipo de coleta `"lalamove" \| "transportadora"` e cotação Lalamove na tela "Cotação Multicanal", que envia `lat:0,lng:0` (a Lalamove recusa com 422) e `prazo_dias:1` | [PLANEJADO] (LA-01, LA-06; LO-12, LO-14) | `~/projetos/Loggi_Flow_V2/supabase/functions/lalamove-*`; `Loggi_Flow_V2/src/components/coletas/types.ts:9`; `Loggi_Flow_V2/src/pages/CotacaoMultiCanal.tsx:100-107,318-333`; `claude-planos-06-Loggi_Flow_V2.md` |
| **Promo Champions V2.1** | SAÍDA status da entrega → pós-venda | Nada (a única menção é um comentário de CSS "Lalamove Style") | [PLANEJADO] (LA-06; outbox CH-11/12/20) | `Promo_Champions_V2.1/src/index.css:866`; `claude-planos-01-Promo_Champions_V2.1.md:35,36,44` |
| **Estoki V2** | Coleta concluída → cria recebimento (ES-01), sempre via Loggi (LA-07) | Nada no Lalamove V2. O Estoki tem um cliente Bitrix que **lê o SPA 1690** (motorista, placa, fotos, mapa) e o SPA 1502, exportado mas **sem nenhum consumidor** | [PLANEJADO] / código órfão no Estoki | `Estoki_V2/src/config/bitrix24-client.ts:39-60,262-280`; `src/config/index.ts:47` |
| **Promo Supply V2** | Coleta autorizada → interna = Lalamove, externa = Loggi (SU-29) | Nenhuma menção a Lalamove no repo | [PLANEJADO] | `claude-planos-03-Promo_Supply_V2.md:70`; `git grep` vazio |
| **Fast Gravações V2** | — | Nenhuma relação | — | `git grep` vazio |
| **Zapp Web V2 / Evolution (WhatsApp)** | SAÍDA avisos ao motorista, fornecedor e contato de entrega; ENTRADA respostas do motorista ("1 = coletado / 2 = problema", SAIR = opt-out) | Código completo (`send-notification`, `_shared/messaging/*`, `zapp-callback`). **Do lado do Zapp não existem** `integration-messages`/`send-text`/`integration_clients`. Produção sem ZAPP_*/EVOLUTION_*, `shadow_mode=true`; `zapp-callback` com verify_jwt=true | [PARCIAL]: hoje nenhum WhatsApp sai | `docs/agentes/mensageria.md`; `PENDENCIAS...:798,804,813` |
| **Bitrix24** | Hoje é onde a operação acontece (SPA 1690) | Edge `bitrix24-sync` sincroniza **deals** (`crm.deal.update`, `UF_CRM_*`, estágio via `bitrix24_stage_mappings`, padrão "NEW"); vínculo pedido→deal manual; trigger enfileira, mas nenhum cron drena; sem credenciais BITRIX24_CLIENT_*. **Não fala com o SPA 1690**, que é o que a operação usa (bug B21). Plano LA-10: desligar | [PARCIAL] | `bitrix24-sync/index.ts:288-330`; `src/hooks/useBitrix24.ts:192-205`; `docs/ANALISE_EXAUSTIVA...2026-11-21.md` (B21) |
| **n8n** | Os fluxos de março/2026 rodam a operação real | **Fora do repo**, em produção no n8n: "Cria Cotação LOG - Lalamove", "Cria Order dentro do Lalamove LOG", "Lalamove LOG - Atualização Status Entregas", "Cancelar Corrida Lalamove", "Agrupar Pedidos Lalamove - Bitrix24" (+ Taxa de Urgência e Trocar Motorista; 8 fluxos, 7 sem autenticação). F01/F02 chamam `rest.lalamove.com` direto. **No repo** (`n8n/workflows/f00–f04`): F01 cotação (lê SPA 1690 → geo-gateway → POST /v3/quotations → `crm.item.update` 1690); F02 pedido (orderId em campo `ufCrm276_*`, etapa IN_PROCESS); F03 eventos com **nomes inventados** (ORDER_ACCEPTED, DRIVER_ARRIVED…) → PREPARATION/IN_PROCESS/WON/LOSE; F04 POD → WON. O mapa de veículo do F01 usa serviços inválidos no BR (MOTORCYCLE, MPV, TRUCK550). Plano: desligar (LA-10) | [PARCIAL] (repo) / em uso real fora do repo (**NÃO VERIFICADO** o conteúdo atual) | `n8n/README.md`; `n8n/workflows/`; `docs/ANALISE_EXAUSTIVA...` §7; `claude-planos-12-n8n.md:104-112` |
| Banco externo de produto `doufsxqlfjyuvxuezpln` | ENTRADA fornecedores/filiais para o endereço de coleta | `external-companies` (somente leitura) | [PARCIAL] | `external-companies/index.ts:16-51` |

---

## 7. Linha do tempo no processo da empresa

**Onde entra no fluxo pedido-a-entrega:** em dois pontos da logística física.

**A) Coleta em fornecedor (entrada de material). Uso principal hoje.**
1. *Gatilho*: Compras fechou a compra e o material está pronto no fornecedor da Grande São Paulo
   (ex.: XBZ, depósito Cambuci). No plano, o Supply marca "coleta autorizada", interna (SU-29).
2. *Quem decide o modal*: hoje, a equipe de Logística no Bitrix (cria o card no SPA 1690, funil 730 "Automático",
   etapa "Solicitações Lalamove"). No plano, o **Loggi Flow** decide e pede a corrida (D2, LO-12).
3. *Agrupar*: a etapa "Agrupar Pedidos" junta coletas da mesma origem (n8n "Agrupar Pedidos Lalamove - Bitrix24").
   No Lalamove V2 **não existe agrupamento**.
4. *Cotação → Fazer Pedido*: no Bitrix, via n8n F01/F02. No V2, a tela "Novo pedido" (operator de Logística).
5. *Encontrando motorista → Motorista a caminho da coleta*: no V2, webhook + avaliação de risco. O gestor aprova
   na fila se for a 1ª corrida do motorista ou se o risco for alto. Exceções: "Acrescentar Taxa Urgência",
   "Trocar Motorista", "Cancelar Pedido".
6. *Robô do Bitrix (conferido em 06/12/2026)*: quem cria o item na **SPA 1502 "Expedição | Entradas"** (funil 474, etapa "⚡ Material Trânsito | Diário") é o robô da etapa **«Pedido Coletado»** (`DT1690_730:UC_ZD81JM`, modelo 1324), e só quando a entrega é na Promo; quando a coleta é na Promo, ele cria o item em "Expedição | Saídas" (1506). A etapa «Motorista a Caminho | Coleta» (`UC_JLLPP9`, modelo 1322) só preenche o item de Saídas com os dados do motorista (nome, celular, placa, foto, veículo). O código `UC_5XQMX0` citado antes não existe no funil: a cópia dos 11 campos em "Motorista a caminho" foi o **desenho de nov/2025** (três versões em n8n e um modelo BizProc recusado pelo Bitrix), nenhuma entre os 305 fluxos do n8n. **Para o herdeiro (Loggi → Estoki, LA-07/ES-01):** abrir **um** recebimento esperado por corrida, com o id do pedido Lalamove como chave contra duplicidade, e mandar à Expedição os dados do motorista quando ele sai para a coleta. (C9, v1.6)
7. *Pedido coletado → a caminho da entrega → entregue*: POP/POD com fotos.
8. *Saída*: a **Expedição (Recebimento)** confere e recebe ("Remessa Recebida | Conferência" → triagem/estoque).
   No plano, o Estoki recebe a coleta concluída via Loggi (LA-07, ES-01).
9. *Pagamento*: etapa "Solicitações | Pagamento" no funil 730. No V2: carteira e extrato pela UAPI. Sem rateio por
   pedido.

**B) Entrega rápida ao cliente (saída).** Material pronto e faturado → Expedição/Logística escolhe a entrega
Lalamove (funil 212 "Seleção Entrega", etapa "Entrega Lalamove"; funil 478 "Box Saída Exp", etapa "Material Coletado
Transportadora Lalamove") → mesma execução → status ao Champions para o pós-venda (plano LA-06). Saída para
"pedido.entregue" (`claude-planos-00-README.md:166`).

**C) Agendamento** (Bitrix funil 876 "Agendamentos Lalamove": validação de dados → cotação → solicitar
agendamento → corrida agendada → motorista aceitou). No V2: o campo de agendamento no "Novo pedido" (30 min a 30 dias)
e o lembrete M11.

**D) Manual** (Bitrix funil 1406: alguém pede a corrida pelo app da Lalamove e só registra no Bitrix). No V2:
"Buscar pedido por ID" e "Importar CSV" trazem esses pedidos.

**Quem pede a corrida (resposta direta)**
- Na prática: **Logística/Compras, para coleta em fornecedor em SP**. O SPA 1690 tem os campos "EMPRESA | SOLICITANTE |
  LALAMOVE" e "VENDEDOR" (`claude-planos-24-...md:1450`), então o vendedor aparece como referência do pedido de venda,
  não como quem pede a corrida.
- A conversa de 15/12/2025 registra o uso da Lalamove "para coletas em São Paulo" (produção em SP, administrativo em Goiás).
- No V2, **qualquer operator** cria a corrida, e o sistema **não registra solicitante, departamento nem centro de
  custo**.
- **Histórico da conta (C9-B-13):** 11 pessoas diferentes pediram corridas direto no portal (3 antes de set/2025, 9 depois). Esse histórico, com quem pediu cada corrida, pode ser importado pela UAPI (`order_list_new`), o que cobre a lacuna "o V2 não registra solicitante". Para o corte, o Lalamove V2 importa o histórico da conta e passa a ser o único caminho para pedir corrida; senão o pedido direto no portal continua fora de sistema (FA-12). (C9, v1.6)

**Uso real (histórico da conta corporativa, 10/09/2024 a 06/03/2026; C9-B-12):** 7.740 corridas, ~400 por mês (picos de 632 em abr/2025 e 612 em out/2025; ~300 em jun–ago/2025). 86% concluídas, 13,6% canceladas. As concluídas custaram R$ 536 mil (média R$ 80, mediana R$ 71, máxima R$ 437), quase todas pagas pela carteira corporativa pré-paga. Veículos mais usados: carro hatch (33%), utilitário/pick-up (19%) e moto (27%, LalaPro + LalaGo). Horário: dias úteis, 8h–18h. 99% das corridas têm uma coleta e uma entrega. Só metade toca o endereço da Promo em SP (24% saem dele, 24% chegam a ele); a outra metade vai de um terceiro a outro (fornecedor, gravadora, cliente). Isso dimensiona o Lalamove V2 e o Loggi: ~20 corridas por dia útil e ~R$ 30 mil de consumo por mês na carteira, para o Finance controlar (FA-12). (C9, v1.6)

**Quando usar Lalamove × Loggi Flow: não há regra explícita de distância, prazo ou volume.** O que existe:
- **D2**: o Loggi decide e cota. Nenhum critério foi escrito.
- **SU-29**: coleta **interna** → Lalamove; **externa** → Loggi (o critério é o tipo de coleta, não distância).
- **Q59, em aberto**: "Lalamove: só região metropolitana de SP? Valor máximo por corrida sem aprovação?" Sugestão
  "RMSP; até R$ 150 sem aprovação", **não decidida** (`claude-planos-20-Perguntas_abertas.md:104`).
- Loggi Flow: a assistente de IA "considera a Lalamove para entregas urbanas" (`ai-logistics-assistant/index.ts:259`)
  e a cotação Lalamove é ligada por flag (`lalamove_enabled`).
- Limite físico implícito: peso e dimensões por veículo (20 kg moto … 2.500 kg caminhão 3,5t) e cidade atendida (§3.3).
- **Dados para a DEC-11 e a Q59 (histórico da conta, set/2024–mar/2026; C9-B-14):** 3.580 motoristas fizeram as 6.675 corridas concluídas; nenhum chegou a 100 corridas com a Promo e só um passou de 70. Por isso o "mínimo de corridas do motorista" tem de ser **o total do motorista na Lalamove** (perfil da plataforma), não as corridas feitas para a Promo; contado na Promo, quase toda corrida iria para aprovação. A regra atual do V2 (primeira corrida do motorista com a Promo vai para aprovação) geraria ~200 aprovações por mês. Teto de R$ 150: atinge 7% das corridas (~26 por mês). Região: 94% das corridas são na Grande SP; ~6% são corridas locais no interior de SP ou em outras capitais (nenhuma interestadual); "só Grande SP" bloquearia essas ~24 por mês, que precisariam de outra regra (liberar por cidade atendida ou pedir aprovação). Decisão: continua com o dono (DD-13). (C9, v1.6)

---

## 8. Planejado e ainda não feito / lacunas

**Do plano de modelagem (`claude-planos-07-Lalamove_V2.md`, LA-01…LA-12)**
- LA-01 receber `corrida.solicitada` do Loggi (HMAC) e devolver status → **não existe**.
- LA-05 validação do motorista terceirizado → existe o score, mas Q60 (há motorista terceirizado fora da Lalamove?) está aberta.
- LA-06 status para Loggi e Champions → **não existe**.
- LA-07 evento ao Estoki sempre via Loggi → **não existe**.
- LA-10 desligar `bitrix24-sync` e os 7–8 fluxos n8n → **não feito**: os fluxos n8n seguem em uso, sem autenticação.
- LA-11 cancelamento por `pedido.cancelado` → **não existe** (só o botão manual).
- LA-12 trilha de auditoria → parcial (`audit_log`, `lalamove_status_history`).

**Lacunas funcionais no repo**
- Tela de criação com **2 paradas apenas**: a multiparada existe só no backend/webhook.
- **Sem agrupamento de pedidos** (no Bitrix há etapa e fluxo n8n para isso).
- **Sem solicitante, departamento ou centro de custo** na corrida → impossível ratear custo por pedido, cliente ou setor.
- `QUOTED` (cotação salva) nunca é gravado. A cotação não vira registro antes do pedido.
- Dois nomes para "buscando motorista" (`ASSIGNING_DRIVER` na criação, `PENDING` após sincronizar).
- `edit-order` sem tela. `set-webhook` não grava a configuração. A tela não mostra a URL registrada.
- **Código libera troca de motorista e taxa de urgência além do que a Lalamove aceita** (`src/lib/lalamoveOrderEdit.ts:126-142`, commit `c405587b`): a troca é liberada a qualquer momento antes da coleta, sem a trava dos 15 min depois do aceite; a taxa de urgência é liberada até a coleta, mas a Lalamove só aceita enquanto procura motorista (`ASSIGNING_DRIVER`). O operador vê o botão, e a API recusa com `422 ERR_CHANGE_DRIVER` / `ERR_INVALID_STATUS`. Regra da Lalamove pelos diagramas da documentação guardados no servidor (`Lalamove\03 - APIs e Integrações\API - Lalamove\`), sem data — conferir na documentação atual antes de corrigir. Item FA-58 do anexo de falhas (C10-4-01, C10-4-02) (C10, v1.7). **Corrigido no código em 08/12/2026** (Lalamove [#860](https://github.com/adm01-debug/Lalamove_V2/pull/860), `5fccaec4`; regra conferida na documentação atual da Lalamove): a taxa só aparece enquanto a Lalamove procura motorista e a troca só depois de 15 min do aceite e antes da coleta, com o tempo que falta na tela. A publicação na Vercel ficou pendente (limite de uso do plano; autor dos commits sem acesso ao projeto) (v1.8).
- Mensageria: tela Admin > Mensageria (133), editor de templates (134), matriz evento × papel (135), opt-outs (136),
  uso/custo (137) e histórico (138) dependem de migrations não aplicadas. Fallback WhatsApp→SMS por tempo não ligado
  (`docs/agentes/mensageria.md`).
- Pendências `docs/pendencias`: P-02 app mobile de motoristas, P-03 chat cliente–motorista, P-09 transições de status sem CHECK no banco.
- Bitrix: sincronizar SPA 1690 em vez de deals (B21), cron de drenagem da fila e credenciais.

**Lacunas de operação (produção, segundo as auditorias de 21/11 e 05/12)**
- 0 pedido real. Webhook recebendo só eventos sem assinatura ou com assinatura inválida. Causa **NÃO VERIFICADA**:
  não há como consultar a URL registrada (GET /v3/webhook → 405).
- Credenciais vazadas no histórico (repo público): rotação **NÃO VERIFICADA**.
- Sem segredos de WhatsApp, SMS, e-mail e Slack. Alertas configurados como desligados.

**Conflitos de responsabilidade**
- **Loggi Flow × Lalamove V2**: os dois têm edges `lalamove-api` e `lalamove-webhook`. Pela D2, o Loggi deveria só
  pedir a corrida, e a integração direta com a Lalamove ficaria **só** no Lalamove V2. Hoje há duas integrações e
  nenhuma ligação entre elas.
- **Estoki × Bitrix SPA 1690**: o Estoki tem um cliente que lê o SPA 1690 direto (código sem uso). No plano, o dado
  deve vir pelo Loggi.
- **Mestre de motoristas (D34)**: o Lalamove V2 tem `drivers`, mas a Expedição (SPA 1502) e o Loggi mantêm campos
  próprios de motorista.

---

## 9. Equivalente no Bitrix24

| Bitrix24 | O que é | Substituído por |
|---|---|---|
| **SPA 1690 "Lalamove"** (prefixo `UF_CRM_276_*`, 91–106 campos, 11 itens, última movimentação 05/04/2026) | A corrida | `lalamove_orders` + `lalamove_stops` |
| Funil **730 "Lalamove \| Automático"** (18 etapas): Solicitações → Agrupar Pedidos → Pedido Lalamove → Cotação → Fazer Pedido → Encontrando Motorista → Acrescentar Taxa Urgência → Motorista a Caminho Coleta → Trocar Motorista → Cancelar Pedido → Pendências (Fora Rota, Parado, Risco Atraso) → Pedido Coletado → Motorista a Caminho Entrega → Pedido Entregue → Solicitações Pagamento → Pedidos Declinados | Fluxo automático | Status 4.1/4.2 + botões do pedido + alertas (parado, desvio, atraso) |
| Funil **1406 "Manual"** (8 etapas) | Corrida pedida pelo app | "Buscar pedido por ID" / "Importar CSV" |
| Funil **876 "Agendamentos"** (11 etapas) | Corridas agendadas | Campo de agendamento + lembrete M11 |
| Funil **878 "Histórico"** (Concluídos, Cancelados…) | Arquivo | Status terminais + relatórios |
| Funil 512 "Auditoria Lalamove" (não configurado) | — | `audit_log` |
| Processos de negócio 4492 Trocar Motorista, 4494 Cancelar Pedido, 4496 Taxa de Urgência, 4510 Nome do Card, 4580 Adicionar Produtos | Ações manuais | `change-driver`, `cancel`, `priority-fee` |
| Robô «Pedido Coletado» `DT1690_730:UC_ZD81JM` → **SPA 1502 Expedição \| Entradas** (entrega na Promo) ou 1506 Saídas (coleta na Promo); «Motorista a Caminho \| Coleta» `UC_JLLPP9` preenche o motorista em Saídas (C9, v1.6) | Avisa o Recebimento | Plano: evento via Loggi → Estoki (LA-07, ES-01) |
| Funil 212 "Seleção Entrega" (etapa "Entrega Lalamove"), funil 478 "Box Saída Exp" (etapa "Material Coletado Transportadora Lalamove"), funil 202 "Programar Coletas" (etapa "Coleta Lalamove") | Pontos de escolha do modal | Loggi Flow (decisão) + Lalamove V2 (execução) |

Fontes: `claude-planos-24-Auditoria_Bitrix_SPA_a_SPA.md:336,872,895,1379,1419,1445-1452`;
`claude-planos-13-Bitrix24.md:25` (BX-10: processo travado desde 11/03/2026 no SPA 1690);
`~/Acervo-IA/memorias-claude/Ti01/areas/bitrix24-spas.md`.

---

## 10. Fontes consultadas

**Repo `~/projetos/Lalamove_V2` (origin/main 182063e1)**
- `AGENTS.md`, `README.md`, `supabase/config.toml`
- `inventario/estado/rotas.json`, `inventario/estado/edges.json`, `src/App.tsx`
- `docs/agentes/lalamove-api.md`, `docs/agentes/regras-dominio.md`, `docs/agentes/mensageria.md`, `docs/CRON_JOBS.md`
- `docs/PLANO_ESTADO_LALAMOVE_V2_2026-11-21.md`, `docs/ANALISE_EXAUSTIVA_E_PLANO_INTEGRACAO_2026-11-21.md`, `docs/auditorias/PENDENCIAS_DOCS_X_REALIDADE_2026-12-05.md`
- `src/components/orders/NewOrderDialog.tsx`, `OrderDetailModal.tsx`, `ImportCSVDialog.tsx`, `csvImport.ts`, `FetchOrderDialog.tsx`, `AddressAutocomplete.tsx`
- `src/lib/lalamoveCatalog.ts`, `src/lib/lalamoveTimeline.ts`, `src/types/lalamove.ts`, `src/hooks/useApprovalActions.ts`, `src/hooks/useBitrix24.ts`, `src/hooks/useAdvancedReports.ts`
- `src/pages/*.tsx` (títulos e abas)
- `supabase/functions/lalamove-api/index.ts`, `lalamove-webhook/index.ts`, `_shared/orderStatus.ts`, `evaluate-driver/index.ts`, `bitrix24-sync/index.ts`, `job-worker/index.ts`, `external-companies/index.ts`
- `supabase/migrations/*` (enums, CHECKs, crons), `src/integrations/supabase/types.ts`
- `n8n/README.md`, `n8n/workflows/f00–f04`

**Outros repos (origin/main de 06/12)**
- `~/projetos/Loggi_Flow_V2`: `src/components/coletas/types.ts`, `src/pages/CotacaoMultiCanal.tsx`, `supabase/functions/lalamove-*`, `ai-logistics-assistant`
- `~/projetos/Estoki_V2/src/config/bitrix24-client.ts`, `src/config/index.ts`
- `~/projetos/Promo_Champions_V2.1/src/index.css`
- `Promo_Supply_V2`, `Fast_Gravacoes_V2`, `Zapp_Web_V2`, `Promo_Gifts_V4`: busca por "lalamove" sem resultado em src/supabase

**Acervo**
- `~/Acervo-IA/sistemas/lalamove/LEIAME.md`, `~/Acervo-IA/sistemas/painel-logistico/LEIAME.md`, `~/Acervo-IA/sistemas/sistemas-2025-apps-script/LEIAME.md` (só contexto periférico; sem Lalamove explícito)
- `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`, `bitrix24-spas.md`
- `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-{00,01,03,06,07,08,12,13,20,21,24}-*.md`
- Conversas `2025-11-29_narracao-oficial`, `2025-12-15_requisitos-de-sistema-de-logistica`

**Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\`** (listado com `~/projetos/_tmp/claude/manual/ps/lalamove-ls.ps1`, saída `lalamove-ls.out`; `04 - Dados` e `_Credenciais` não abertos)
- `LEIA-ME.txt` (departamento "a preencher")
- `02 - Planos e Análises\Automação - Lalamove - Expedição.xlsx` (mapa de 11 campos SPA 1690 → SPA 1502)
- `02 - Planos e Análises\FUNCIONALIDADES_E_FERRAMENTAS.md` (levantamento de 31/12/2025, 25 telas do "Lalamove Guardian"; só os títulos foram lidos)
- `02 - Planos e Análises\Portal_Promo_Doc_BPMN.pdf` (não lido)
- `03 - APIs e Integrações\API - Lalamove\` (tutoriais v3, webhook v1.3/v1.4, cenários de taxa de urgência, troca de motorista e edição; planilhas "Ajustes - Hernanne", "Campos", "Fontes"; relatório de pedidos de 27/09/2025; não lidos por dentro)
- `03 - APIs e Integrações\Lalamove - Proxy\LALAMOVE_UNIFIED_PROXY_INTEGRATION.md` (não lido)
- `01 - Ideias e Requisitos\` (vazio na listagem)
- `90 - Código - Versões Antigas\` (zips do GitHub/Lovable de lalamove-flow-guardian, lalamove-guardian e Lalamove_V2; inclui `lalamove_order_history_full.json` de 21 MB e os fluxos n8n antigos f00–f04)
