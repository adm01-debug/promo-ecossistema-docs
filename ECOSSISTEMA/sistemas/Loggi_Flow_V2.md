# Dossiê — Loggi Flow V2 (LogiFlow / "Nexus")

> Escrito em 06/12/2026 a partir de leitura (somente leitura) do repositório, dos docs internos, do Acervo-IA e do servidor de arquivos.
> Marcas: **[REAL]** = implementado e ligado (rota + tela + dados no código); **[PARCIAL]** = existe mas incompleto, simulado, quebrado ou sem integração;
> **[PLANEJADO]** = só em plano/doc/conversa. **NÃO VERIFICADO** = sem prova nesta leitura.
> Aviso que vale para o documento inteiro: em produção o sistema **não tem operação real** — `entregas`, `coletas`, `clientes`, `fornecedores`,
> `cotacoes_frete` e `ocorrencias` estão com **0 linhas** (contagem ao vivo em 05/12/2026, `docs/audit/2026-12-05_auditoria_exaustiva/G_banco_producao_ao_vivo.md:24-38`).
> Portanto "[REAL]" abaixo quer dizer "o código faz", nunca "a empresa usa".

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Loggi Flow V2 (o código e a UI se chamam também "LogiFlow" e "Nexus") | `docs/INVENTARIO_FUNCIONALIDADES.md:1`; menu "Config Nexus", "Webhooks Nexus" em `src/components/layout/AppSidebar.tsx:164,193` |
| Repositório | `adm01-debug/Loggi_Flow_V2`, branch `main`, **público** | `AGENTS.md` (seção Fluxo Git) |
| Versão definitiva | V2 (o antigo `loggi-flow` foi arquivado; V2 público desde 11/05/2026) | `~/Acervo-IA/sistemas/loggi-flow/LEIAME.md` |
| Último commit da main | `371dc216` em 2026-12-06 | `git -C ~/projetos/Loggi_Flow_V2 log -1 origin/main` |
| URL de produção | `https://loggi-flow-v2.vercel.app` (Vercel, projeto `loggi-flow-v2`, time `juca1`; merge na main = deploy) | `AGENTS.md` seção Serviços; `docs/prod-readiness.md:23` |
| Supabase | **`jvfhclubfpxrtrrazrgr`** (oficial). `hgicfqjayrjurivtygqf` = Lovable Cloud antigo, só referência; `uwbpzfcysppwikfpnzok` = ref morto | `supabase/config.toml:1`; `AGENTS.md` seção Banco |
| Stack | Vite + React 18 + TS, Tailwind/shadcn, TanStack Query, Supabase (46 edge functions + `_shared`, 303 migrations), PWA, MapLibre sem token | `AGENTS.md`; `ls supabase/functions` (46 pastas de função + `_shared`); `ls supabase/migrations/*.sql \| wc -l` = 303 |
| Tamanho | 61 caminhos de rota + `*` (62 `<Route>`), 13 só para admin; 126 tabelas em `public` (124 do `types.ts` + partições), 35 crons ativos | `src/App.tsx:150-211`; `G_banco_producao_ao_vivo.md:9-21` |
| Departamento dono | Logística (analista e coordenador de logística) + Expedição | Planejamento: `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\02 - Planos e Análises\WorkFlow-Logística.xlsx` e `processos_logistica.pdf` (manual de 06/03/2024) |
| Quem usaria (cargos) | Analista/coordenador de Logística (cotação, coleta, despacho, rastreio, ocorrência); Expedição (conferência de coleta, box, despacho); Financeiro (conciliação de fatura de frete, custos); Gestão (painéis); Admin TI | Cargos inferidos dos módulos e do manual de 2024; **no banco só existem os papéis `admin` e `user`** (`src/integrations/supabase/types.ts:6335`) |
| Usuários hoje | 7 contas em `auth.users` (papéis em `user_roles`: 3 admin, 6 user), nenhuma com 2FA | `G_banco_producao_ao_vivo.md:35-36` |

---

## 2. Papel no ecossistema e fronteiras

**Papel desenhado (arquitetura aprovada + plano de 26/11/2026).** O Loggi Flow é o sistema da **Logística**: decide *como* o material se move e
quanto custa. Ele cuida de duas pernas do fluxo pedido-a-entrega: (1) **entrada** — trazer o material do fornecedor/gravadora até a Expedição
da Promo (coleta), e (2) **saída** — cotar o frete, escolher a transportadora, despachar com NF, rastrear até a entrega, registrar ocorrências e
comprovante, e conciliar a fatura de frete. No desenho aprovado ele recebe do **Promo Champions** o evento "pedido formalizado", cota com as
transportadoras, pede a NF ao **Promo Finance**, pede a corrida ao **Lalamove V2**, recebe do **Estoki** o romaneio pronto e devolve ao Champions
os status (em rota, risco, atraso, entregue + comprovante) (`~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-06-Loggi_Flow_V2.md:16-53`;
decisões D2, D5, D14, D16 em `.../claude-planos-00-README.md:229-266`; memória `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`).

**Papel real hoje (código na main 371dc216).** É um app isolado: cadastros próprios (clientes, fornecedores, transportadoras), coletas e
entregas digitadas à mão na tela, cotação contra tabelas locais + Rodonaves/Melhor Envio/Lalamove, rastreio Rodonaves por botão, e uma ponte
com o Bitrix24 (que o dono decidiu descomissionar em 28/11/2026). **Não há nenhuma integração de código com Champions, Estoki, Fast Gravações,
Promo Gifts, SINGU, Finance ou Lalamove V2** (`grep -ri "champions\|estoki\|singu\|fast grav" src supabase` = 0 resultados).

**O que NÃO é responsabilidade dele (fronteiras do plano):**

| Não faz | Quem faz | Fonte |
|---|---|---|
| Dono do pedido, etapa comercial, aviso ao vendedor | Promo Champions | arquitetura aprovada (`ecossistema-sistemas.md`) |
| Emitir NF / DANFE (venda ou simples remessa), pagar frete, cobrar | Promo Finance (Bling hoje) | D16, LO-12/LO-13/LO-24 em `claude-planos-06...md:37-38,59` |
| Conferir material, triagem, embalar, **romaneio**, bipagem de caixas, entradas/saídas da Expedição | Estoki V2 | D5; LO-03/LO-34; `claude-planos-08-Estoki_V2.md:16` (ES-01, ES-17) |
| Executar a corrida Lalamove, cadastrar/validar motorista terceirizado | Lalamove V2 (repo próprio, Supabase `iecgydonctmabiijadsf`) | D2; `claude-planos-07-Lalamove_V2.md` (LA-01, LA-05, LA-06) |
| Cadastro mestre de empresas (cliente/fornecedor) | SINGU V2 (`companies` com `is_customer/is_supplier/is_carrier`) | `docs/FONTE-DE-DADOS-CADASTROS.md:7-12,33-45` |
| Catálogo, peso/caixa do produto | Promo Gifts V4 | `docs/FONTE-DE-DADOS-CADASTROS.md:76-89` |
| Mensagem ao cliente/transportadora | Zapp Web V2 (plano diz "cotação por mensagem via ZAPP, nunca Evolution direto", LO-08) | `claude-planos-06...md:28` |

**Conflitos de fronteira já visíveis:**
- **Cadastro de transportadoras**: D34 diz "Loggi é o mestre de transportadoras" (`claude-planos-06...md:122`), mas o doc do repo diz que transportadora vem do SINGU (`docs/FONTE-DE-DADOS-CADASTROS.md:9`) e o LO-36 fala da SPA 1324 com SINGU como dono (`claude-planos-06...md:143`).
- **Frete duplicado no Estoki**: o Estoki V2 tem 23 edge functions de frete/etiqueta/rastreio próprias (`carrier-quote`, `carrier-quote-correios`, `carrier-quote-jadlog`, `carrier-book`, `carrier-label`, `carrier-track`, `shipping-label`, `shipping-manifest`, `shipping-pod`, `track-shipment`… — `ls ~/projetos/Estoki_V2/supabase/functions`), que o plano ES-17 manda desligar.
- **Lalamove duplicado**: Loggi tem `lalamove-api`, `lalamove-tracking`, `lalamove-webhook`; o Lalamove V2 tem `lalamove-api`, `-gateway`, `-token-refresh`, `-uapi`, `-webhook` (levantamento do Acervo; `claude-planos-07-Lalamove_V2.md`).
- **Painel logístico paralelo**: o repo `TIPROMO/painel-cotacoes` (conta Ti02) lê `logistica.vw_entregas` do banco self-hosted da VPS — schema que a decisão D23 congela (`~/Acervo-IA/sistemas/painel-logistico/LEIAME.md`; `~/Acervo-IA/conversas/claude/Ti02/2026-11/2026-11-19_calendario-de-entregas-semanal_ce45ee21.md:39`).
- **Uso operacional real** ainda está em planilhas/telefone/WhatsApp: rastreio "por ligação diária", "Planilha de Controle Logística" (`SRV/02 - Planos e Análises/processos_logistica.pdf`), e sistemas Apps Script de 2025 (`~/Acervo-IA/sistemas/sistemas-2025-apps-script/LEIAME.md`).

---

## 3. Funcionalidades exaustivas

### 3.1 Todas as rotas (fonte: `src/App.tsx:150-211`; menu: `src/components/layout/AppSidebar.tsx:87-200`)

Todas exigem login (`ProtectedRoute`), exceto `/auth`, `/rastrear`, `/reset-password`. "admin" = `requiredRole="admin"` (`src/App.tsx:194-206`);
não-admin que abre rota de admin é devolvido para `/` (`src/components/auth/ProtectedRoute.tsx:113-129`).
Status por tela vem da varredura de 05/12 (`docs/audit/2026-12-05_auditoria_exaustiva/C_telas_e_navegacao.md`) e desta leitura.

#### Visão Geral (menu "Visão Geral")
| Rota | Tela (arquivo) | O que faz / botões | Status |
|---|---|---|---|
| `/` | Dashboard (`pages/Index.tsx`) | KPIs (OTIF, tempo de coleta, Nexus Score), mapa logístico, widget de IA, ações rápidas | **[PARCIAL]** — sem dado mostra números inventados: "92% no prazo", "36 h", atrasadas = 10% (`hooks/.../useDashboardMetrics.tsx:105-112`); recomendações de IA com texto fixo "Box 12", "12% Curitiba" (`useLogisticsIntelligence.tsx:47,58,68`); botão "Otimizar rotas" só mostra aviso (`LogisticsMapWidget.tsx:271-276`) |
| `/analytics` | Analytics (`Analytics.tsx`) | Gráficos de volume, benchmark de KPI, rastreio por período (`useAnalytics`, `useKPIBenchmark`, `useTrackingAnalytics`) | [REAL] no código (sem dado em produção) |
| `/dashboard-executivo` | Dashboard Executivo | KPIs de coletas/entregas/ocorrências para gestão | [PARCIAL] — metas fixas no código (95%, 48 h…) `DashboardExecutivo.tsx:373-380` |
| `/sla-dashboard` | Dashboard SLA | SLA por transportadora + ranking (`useSLAMetrics`, `useCarrierRankings`) | [REAL] no código |
| `/painel-otif` | Painel OTIF | On-time-in-full das entregas | [PARCIAL] — RPC `get_dashboard_metrics` soma entregas excluídas (ao vivo, `G_banco...md:47`) |
| `/painel-sla` | Painel SLA | SLA de coletas e entregas abertas, metas por `useSLAMetas` | [REAL] no código; metas em `localStorage` segundo ficha 03-28 (NÃO VERIFICADO) |
| `/exportacao` | Exportação de Dados | Exporta entregas, cotações, fretes internos, transportadoras em CSV/PDF (`ExportacaoDados.tsx:72`) | [REAL] — **conflita com a regra do dono "nenhuma informação sai do sistema"** |
| `/calendario` | Calendário Logístico | Coletas e entregas previstas por dia (`useLogisticsCalendar`) | [REAL] no código |

#### Financeiro
| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/custos` | Custos Logísticos | Custo de frete por período/transportadora (`useLogisticsCosts`), realtime em `entregas` | [REAL] no código |
| `/inteligencia-frete` | Inteligência de Frete | Análise de gasto, consolidação, exportar PDF | [PARCIAL] — "economia potencial" = 30% fixo (`useFreightIntelligence.tsx:190-192`) |
| `/conciliacao` | Conciliação Financeira | Importa fatura da transportadora (CSV/Excel), casa com entregas, marca conciliado/divergência/ignorado (`conciliacoes`, `conciliacao_itens_importados`) | [PARCIAL] — casa só pelo valor/referência, risco de pagar duas vezes; apaga registro fisicamente (`useConciliacao.tsx:255-263,413-416`) |
| `/alertas-custo` | Alertas de Custo | Limites de gasto por transportadora/rota/global (`alertas_custo`, `notificacoes_custo`) | [PARCIAL] — o formulário grava outra coisa que o escolhido (`AlertasCusto.tsx:169-185`) |

#### Operações
| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/coletas` | **Coletas Compras** (`Coletas.tsx`, `components/coletas/*`) | Lista e KPIs de coletas no fornecedor; botão **Nova coleta** (`PickupDialog`: fornecedor, endereço, contato, NF do fornecedor, peso estimado, volumes, data prevista, tipo `transportadora` ou `lalamove`, urgente); **Detalhes** (`PickupDetailsDialog`) com ações RTE quando a transportadora é Rodonaves; **Conferência** (`PickupConference`: qtd recebida, peso efetivo, % divergência); **Comprovante da coleta** (`PickupReceiptUpload`) | [REAL] no código — cadastro **manual**; nenhuma coleta é criada por integração (exceto `sync_deals` do Bitrix, ver §6). `coletas` não está no realtime (`G_banco...md:18`) |
| `/despachos` | **Cotação e Despacho** (`Despachos.tsx`) | Quadro com 4 colunas: Pronto despacho → Cotação de frete → NF emitida → Despachado (`Despachos.tsx:196-201`); botão de avançar; bloqueia "Despachado" sem NF de remessa (`:262`); grava `kanban_history` | [REAL] no código |
| `/envios` | **Envios Clientes** (`Envios.tsx`) | Cadastro de entrega (cliente, endereço, transportadora, tipo de frete CIF/FOB/cortesia, NF de remessa, valor do frete, previsão), número `ENT-<ano>-<seq>` gerado no banco; botão **Avisar cliente por WhatsApp** (`components/envios/AvisarClienteWhatsApp.tsx`, usado em `Envios.tsx:947`) | [REAL] no código (insert manual); WhatsApp depende da flag `whatsapp_notifications_enabled` |
| `/kanban-entregas` | Kanban de Entregas | Arrastar entre 5 colunas: Pronto despacho, NF emitida, Despachado, Em trânsito, Entregue (`KanbanEntregas.tsx:79-112`); controle de versão (concorrência) | [PARCIAL] — o kanban não tem as colunas `cotacao_frete`, `saiu_entrega`, `ocorrencia`, `finalizado`; arrastar de "Pronto despacho" para "NF emitida" é recusado pelo banco (exige passar por `cotacao_frete`, `20261124090000_fn_valida_transicao_entrega.sql:27`) |
| `/fretes-internos` | Fretes Internos | Transporte próprio/interno: origem, destino, **motorista (texto livre)**, previsão, quantidade, XP de recompensa | [REAL] no código; sem cadastro de motorista/veículo (coluna `motorista` texto, `types.ts:2328-2345`) |
| `/gestao-box` | Gestão de BOX | 16 boxes de expedição; alocar/remover entrega no box (`entregas.box_alocado`), cross-docking, leitor de código | [PARCIAL] — leitor aceita casamento parcial do id (`GestaoBox.tsx:183-190`) |
| `/ocorrencias` | Ocorrências | Registro de ocorrência por coleta ou entrega (tipo, descrição, fotos no bucket `ocorrencias-fotos`, ação tomada, resolver em lote, comentários, histórico) | [REAL] no código; bucket permite qualquer logado apagar foto (`G_banco...md:20`) |
| `/logistica-reversa` | Logística Reversa | Devolução: motivo, prioridade, código de rastreio reverso, valor de estorno; Aprovar → Em trânsito → Recebido; Cancelar | [PARCIAL] — qualquer usuário aprova/estorna (`LogisticaReversa.tsx:433-460`; policy confirmada ao vivo `G_banco...md:45`) |

#### Rede Logística
| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/transportadoras` | Transportadoras | Cadastro (razão social, CNPJ, contato comercial, e-mail, WhatsApp operacional, regiões, prazo médio, homologada, "API disponível", credenciais, configuração sem API, URL de rastreio, score); abas de rotas, tabelas de frete, webhooks de frete, normalização de resposta | [PARCIAL] — **credenciais legíveis por qualquer logado** (5 de 5 preenchidas, `G_banco...md:54`); Total Express e Correios marcados "API homologada" sem integração (`:70`); aba webhooks grava `freight_webhooks` que ninguém lê (`:52`) |
| `/rotas-transportadoras` | Rotas | Rotas por transportadora (UF/cidade/faixa de CEP origem-destino, prazo, preço/kg, taxa fixa) — `transportadora_rotas` | [PARCIAL] — botão "Selecionar" só mostra toast (`RotasTransportadoras.tsx:58-63`) |
| `/cotacao-frete` | Cotação Frete | Cotação interna por `tabelas_frete` + regras `freight_selection_rules`; aba **Rodonaves** (`components/freight/RodonavesQuotation.tsx`); aba IA (`smart-carrier-selection`); cotações por entrega (`cotacoes_frete`, marcar selecionada) | [PARCIAL] — "Selecionar" não leva ao despacho (`useQuotationFlow.tsx:236-239`); modelos/favoritos só no navegador; cotação Rodonaves quebrada (ver §6) |
| `/cotacao-multicanal` | **Cotação Multi-Canal ("Nexus Blast")** | Busca transportadoras locais pela rota; dispara em paralelo Rodonaves (API), Melhor Envio (API) e Lalamove (API, se flag `lalamove_enabled`); para as demais: canal "api" (tabela local), "whatsapp" (envia pela Evolution se houver conexão) ou "email" | [PARCIAL] — "cotar via API" faz conta em tabela local (`CotacaoMultiCanal.tsx:482-507`); "Email Automático Enviado" sem envio (`:432-437`); Lalamove cotado com coordenada 0,0 (`:320-325`); Melhor Envio com caixa fixa 20×20×20 (`:286`); erros engolidos ("Silent catch" `:315,338`) |
| `/dashboard-cotacoes` | Dashboard Cotações | Comparativo de cotações multicanal por trecho (`cotacoes_multicanal`) | [REAL] no código |
| `/mapa-rotas` | Mapa de Rotas | Entregas em mapa, zonas de risco (clima), telemetria BIOSYNC | [PARCIAL] — anomalia falsa a cada 5º ponto (`MapaRotas.tsx:290-293`); `risk_zones` nunca preenchida (`G_banco...md:69`); **não há roteirização** |
| `/central-rastreamento` | Central de Rastreamento | Rastreio unificado de coletas+entregas (`useUnifiedTracking`) + previsão de atraso | [PARCIAL] — previsão nunca roda em produção (401, `G_banco...md:67`) |
| `/rastreamento-motorista` | Rastreamento Motorista | Coletas `tipo_coleta = lalamove`, posição do motorista via `lalamove-tracking` (`RastreamentoMotorista.tsx:52-60`) | [PARCIAL] — só funciona se o código do pedido Lalamove estiver gravado na coleta; nenhuma tela cria o pedido |
| `/gestao-rodonaves` | Rodonaves RTE | Painel RTE: rastreio (NF/protocolo), pedidos, cotação avançada, coleta avançada (criar/agendar), autoatendimento, comprovantes, anomalias de frete, saúde dos gateways, sincronizar rastreio (`components/rodonaves/*`) | [PARCIAL] — muitas rotas da RTE respondem 403 (ver §6); "Cancelar coleta" em 1 clique (`RTEPickupActions.tsx:25-29,76`) |
| `/melhor-envio` | Melhor Envio | Ambiente (produção/sandbox), cotação, carrinho, compra de frete, **etiquetas** (gerar, imprimir, cancelar), rastreio, saldo, agências | [REAL] edge function (30+ ações); [PARCIAL] painel de webhooks só no navegador (`MEWebhookPanel.tsx:33-71`) |
| `/bitrix24` (admin) | Integração Bitrix24 | Configura SPAs (coletas/entregas/ocorrências), testa conexão, sincroniza, vê logs | [PARCIAL] → **DESCOMISSIONAR** (decisão 28/11/2026, `2026-12-05_auditoria_exaustiva_planejado_vs_implementado.md:224-237`) |
| `/config-frete` | Config Nexus | Gateways de integração por transportadora (`freight_integration_mappings`: endpoint, `codigo_externo`, ligado/desligado), regras de seleção (pesos preço/prazo/performance), RPA | [PARCIAL] — fluxo RPA "ainda não implementado" (`ConfiguracoesFrete.tsx:1233-1242`) |
| `/rastreamento/:id` | Rastreamento em tempo real | Mapa de uma entrega, linha do tempo, QR/link "Partilha Segura" | [PARCIAL] — link gera `?id=` e a página pública lê `?code=` → cliente vê página vazia (`RastreamentoRealTime.tsx:336`; `RastreamentoPublico.tsx:133`); HTML do balão sem escape (`:139,142,172`) |
| `/rastrear` (pública) | Rastreamento Público | Cliente consulta por código/NF/número (RPC `get_public_tracking`, única executável por anônimo) | [REAL] no código (busca por `codigo_rastreamento`, `nf_remessa` ou `numero_entrega`, `G_banco...md:98`) |

#### Cadastros e ferramentas
| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/fornecedores` | Fornecedores | Cadastro local (razão social, CNPJ, endereço, contato) + coletas do fornecedor | [PARCIAL] — cadastro paralelo ao SINGU; validação de CNPJ/e-mail desligada (`Fornecedores.tsx:659-664`) |
| `/clientes` | Clientes | Cadastro local (destinatário, horário e restrições de entrega) + entregas do cliente | [PARCIAL] — idem (`Clientes.tsx:739-744`) |
| `/relatorios` | Relatórios | Relatórios de coletas, entregas, fretes internos, desempenho por usuário | [REAL] no código |
| `/relatorio-pdf` | Relatório PDF | Relatório de entregas em PDF | [REAL] no código |
| `/conciliacao-automatica` | Conciliação Automática | Cruza itens importados × entregas com tolerância | [PARCIAL] — resultado só na memória, não grava; casa por 5 letras do nome (`ConciliacaoAutomatica.tsx:105-188,128-145`) |
| `/importacao-massa` | Importação em Massa | Importa CSV/Excel (entregas e cadastros) | [REAL] no código; validação Zod própria da tela |
| `/automacao-regras` | Automação de Regras | Regras de negócio (gatilho → ação: e-mail, notificação…) — `business_rules`, `rule_execution_logs` | [PARCIAL] — roda no navegador e só em mudança de status (`useRuleTriggers.ts:11-35`); ação e-mail sempre 401 (`useBusinessRuleEngine.tsx:31`) |

#### Gamificação e usuário
| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/ranking` | Ranking | Leaderboard por XP/nível | [PARCIAL] — período ignorado (`get_leaderboard`, `G_banco...md:51`) |
| `/conquistas` | Conquistas | Medalhas e progresso | [REAL] no código |
| `/loja` | Loja de Recompensas | Troca moedas por itens (`reward_items`, `purchase_reward`) | [PARCIAL] — XP sem limite para qualquer conta (`G_banco...md:44`) |
| `/notificacoes` | Notificações | Central de notificações (`notifications`) | [REAL] |
| `/perfil` | Perfil | Dados do usuário, troca de senha | [REAL] (troca sem pedir senha atual, `Profile.tsx:95-106`) |
| `/configuracoes` | Configurações | Preferências, cartões de integração (Supabase, Bitrix, n8n) | [PARCIAL] — status "conectado" fixo; cartão n8n sem função (`Configuracoes.tsx:90,105-113`) |

#### Administração (todas `requiredRole="admin"`, `src/App.tsx:194-206`)
| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/gerenciamento-usuarios` | Usuários | Lista usuários e troca papel | [PARCIAL] — trocar papel sempre falha (`GerenciamentoUsuarios.tsx:127-129`) |
| `/aprovacao-reset-senha` | Reset de Senha | Admin aprova pedidos de reset (`password_reset_requests`, edge `send-password-reset`) | [REAL] |
| `/seguranca` | Segurança | Sessões, dispositivos, bloqueio IP/país, matriz de permissões, 2FA, passkeys | [PARCIAL] — bloqueio roda no navegador e falha aberto (`auth/authUtils.ts:23-35`); matriz de permissões não é lida por ninguém |
| `/rate-limit` | Rate Limit | Painel de `rate_limit_logs` | [REAL] |
| `/audit-trail` | Audit Trail | Trilha de auditoria (`audit_logs`, 57 tabelas com trigger) | [REAL] |
| `/lixeira` | Lixeira | Itens com `deleted_at` (exclusão lógica) para restaurar | [REAL] |
| `/api-docs` | Documentação API | Catálogo das edge functions | [REAL] (estático) |
| `/admin/telemetria` | Telemetria | `query_telemetry`, limpar >7 dias | [REAL] (limpa sem confirmar) |
| `/webhooks` | Webhooks Nexus | Webhooks de saída para clientes (`client_webhooks`, `webhook_deliveries`) | [REAL] — disparado por trigger em `entregas`/`coletas` (`20261203190000_webhook_saida_status.sql:130,137`) |
| `/admin/adr` | ADRs | Decisões de arquitetura (`architecture_decisions`) | [REAL] |
| `/admin/db-health` | Saúde do Banco | Snapshot/regressão/SLO do banco | [REAL] |
| `/admin/quality-gate` | Quality Gate | Lê `public/quality-gate-report.json` estático | [PARCIAL] |
| `/bitrix24` | (ver Rede Logística) | | |

#### Públicas / sistema
`/auth` (login, cadastro, esqueci senha — autocadastro aberto, 1 identidade Google, `G_banco...md:101`), `/reset-password`, `/rastrear`, `*` (404).

### 3.2 Edge functions (46 + `_shared`) — `supabase/functions/*/index.ts`

Status de cada uma conforme `docs/audit/2026-12-05_auditoria_exaustiva/D_edge_functions.md` (F01–F46), cruzado com o código.

**Transportadoras, frete e rastreio**
| Função | 1 linha | Status |
|---|---|---|
| `rodonaves-api` | Gateway RTE com ~60 ações: rastreio (NF, lote, etapas), comprovante de entrega, cotação, prazo, fator de cubagem, cliente por CNPJ, **coleta (criar, por cotação, datas, reagendar, cancelar)**, autoatendimento, `sync-tracking` que atualiza `entregas` e cria `ocorrencias` (`rodonaves-api/index.ts:1401-1999`, gateways `:19-30`) | [PARCIAL] — sem checagem de quem chama (`:1360-1415`); cotação quebrada; várias rotas 403 |
| `rodonaves-webhook` | Recebe evento RTE (HMAC), mapeia código → `entrega_status` e cria ocorrência (`rodonaves-webhook/index.ts:12-31,206,221`) | [PARCIAL] — nenhuma RTE configurada para chamar (BLOQUEADO por contrato) |
| `lalamove-api` | Cotação, criar pedido, consultar, cancelar na Lalamove (HMAC) | [PARCIAL] — sem auth; formato v3 NÃO VERIFICADO; "criar pedido" não é chamado por nenhuma tela |
| `lalamove-tracking` | Detalhe do pedido e posição do motorista | [PARCIAL] |
| `lalamove-webhook` | Eventos Lalamove → `rastreamento_historico`, alerta, e **coleta vira `chegou_expedicao` quando o pedido conclui** (`lalamove-webhook/index.ts:17-27,198-203`) | [PARCIAL] — assinatura lida do header, compatibilidade com Lalamove NÃO VERIFICADA |
| `melhor-envio-api` | 30+ ações: calcular frete, carrinho, comprar frete, gerar/imprimir/cancelar **etiqueta**, rastrear, agências, saldo, logística reversa (`melhor-envio-api/index.ts:115-354`) | [REAL] — qualquer papel compra frete |
| `carrier-webhook-receiver` | Webhook genérico de transportadora (HMAC) → status da entrega + ocorrência | [PARCIAL] — "saiu para entrega" vira **entregue** (`:20-24`); nenhum parceiro configurado |
| `nexus-webhook-receiver` | Recebe resposta de cotação por WhatsApp (Evolution), acha a transportadora pelo telefone e grava preço/prazo em `cotacoes_multicanal` via IA (`nexus-webhook-receiver/index.ts:281-345`) | [PARCIAL] — usa coluna `contato_whatsapp` que não existe em `transportadoras` (`:293`); depende de webhook configurado |
| `normalize-freight-response` | Extrai preço/prazo de texto livre (regex → IA OpenAI) | [PARCIAL] — "R$ 1.500" vira R$ 1,50 (`_shared/number.ts:18-19`) |
| `smart-carrier-selection` | Recomenda transportadora por pesos preço/prazo/performance (`freight_selection_rules`, `tabelas_frete`) e grava `freight_decisions` | [PARCIAL] — lê coluna inexistente `valor_total`, ignora preço (`:176-181`) |
| `predict-delays` / `predict-delays-scheduled` | Previsão de atraso por IA (clima, histórico) a cada 30 min | [PARCIAL] — cron recebe 401 sempre; 0 previsões (`G_banco...md:67`) |
| `sync-risk-zones` | Zonas de risco por clima (OpenWeather) para o mapa | [PARCIAL] — 0 linhas gravadas |
| `geocode-address` | Endereço/CEP → coordenada (Nominatim, Photon, ViaCEP) | [REAL] |
| `get-weather-data` | Clima por coordenada | [PARCIAL] (sem consumidor) |
| `ocr-receipt-processor` | "OCR" de comprovante de entrega | [PARCIAL] — OCR **não implementado**, só marca para revisão manual (`ocr-receipt-processor/index.ts:50-68`) |
| `accuracy-meta-monitor` / `accuracy-weekly-digest` | Alerta diário e resumo semanal de acurácia das previsões | [PARCIAL] / [REAL] (sem dado) |
| `ai-logistics-assistant` | Chat de IA logística (Gemini via `GOOGLE_API_KEY`) | [REAL] |
| `execute-protocol` | "Protocolo Nexus" por veículo (só grava log) | [PARCIAL] — tela diz "executado com sucesso" sem efeito |
| `ingest-biosync` | Telemetria de batimento do motorista | [PARCIAL] — sem chamador |

**Cliente, mensageria e CRM**
| Função | 1 linha | Status |
|---|---|---|
| `notify-client-status` | Chamada por trigger a cada mudança de status de `entregas`; manda WhatsApp ao cliente via `whatsapp-notification` se a flag estiver ligada | [PARCIAL] — provável 401 (trigger sem Authorization); sem tráfego (0 entregas) |
| `whatsapp-notification` | Monta texto de status/entrega e envia pela **Evolution API** (`whatsapp-notification/index.ts:74-77`) | [PARCIAL] — `send_custom` permite texto livre a qualquer número |
| `evolution-whatsapp` | Envia cotação/mensagem por conexão WhatsApp da empresa; lista conexões | [PARCIAL] — usado pela Cotação Multicanal |
| `webhook-status` | Webhook de saída (HMAC) aos clientes cadastrados em `/webhooks` | [REAL] |
| `bitrix24-integration` | Bitrix24: testar, listar/criar/atualizar item de SPA, `sync_deals` (cria `entregas`/`coletas`/`clientes`), webhook de etapa, atividade de alerta | [PARCIAL] → DESCOMISSIONAR |
| `resend-email` | E-mail transacional (Resend), só chamada interna | [REAL] |
| `scheduled-reports` | Relatórios agendados por e-mail (cron) | [REAL] |
| `push-send` | Web push (VAPID) | [PARCIAL] |
| `external-db-bridge` | Ponte para outro projeto Supabase (admin, allowlist) — projeto de destino NÃO VERIFICADO | [PARCIAL] (sem tela) |

**Segurança, saúde e manutenção**: `validate-login` (IP/país/tentativas — [PARCIAL], burlável), `log-login-attempt`, `log-security-event`, `new-device-alert`, `check-password-breach` (HIBP), `check-rate-limit`, `secure-store` (cifrar PII, sem uso), `lgpd-erase-user` (sem tela), `send-password-reset`, `health`, `health-check`, `health-probe`, `db-health-snapshot`, `db-health-weekly-report`, `db-regression-monitor`, `nexus-auto-healing` ([PARCIAL] — **inventa `data_entrega_efetiva = updated_at` todo dia às 05:22**, cron 110 ativo, `nexus-auto-healing/index.ts:37-43`).

**Não existe** edge function para: cotação chamada pelo Promo Gifts (`/freight-quote` / `_shared/freightQuoteContract.ts` — contrato escrito só do lado do Gifts em `~/projetos/Promo_Gifts_V4/docs/frete/contrato-cotacao-loggi.md`), Braspress, Total Express, Correios direto, Jadlog direto, Frenet, SSW, Jamef, Bling/NF, CT-e, Champions, Estoki.

### 3.3 Tabelas principais (campos-chave) — `src/integrations/supabase/types.ts`

| Tabela | Campos-chave | Linhas em produção (05/12) |
|---|---|---|
| `coletas` (`types.ts:1275`) | `numero_coleta`, `fornecedor_id`, `transportadora_id`, `tipo_coleta` (enum), `status` (enum), `endereco_coleta`, `contato_coleta`, `nf_fornecedor`, `nf_anexo_url`, `peso_estimado_kg`, `peso_efetivo`, `qtd_volumes`, `qtd_recebida`, `divergencia_percentual`, `data_prevista_coleta`, `data_efetiva_coleta`, `data_recebimento`, `responsavel_recebimento`, `codigo_rastreamento`, `link_rastreamento`, `comprovante_coleta_url`, `custo_estimado`, `custo_real`, `is_urgent`, `is_reverse`, `version`, `deleted_at` | 0 (77 inseridas e apagadas) |
| `entregas` (`types.ts:1929`) | `numero_entrega`, `cliente_id`, `transportadora_id`, `status` (enum), `tipo_frete` (enum), `endereco_entrega`, `contato_cliente`, `nf_remessa`, `nf_remessa_url`, `valor_frete`, `codigo_rastreamento`, `link_rastreamento`, `box_alocado`, `is_cross_docking`, `data_despacho`, `previsao_entrega`, `data_entrega_efetiva`, `recebedor`, `comprovante_entrega_url`, `comprovante_audit_info`, `ocr_data_extraida`, `latitude/longitude`, `weather_risk_score`, `tags`, `version`, `deleted_at` | 0 (68 inseridas e apagadas) |
| `cotacoes_frete` (`:1577`) | `entrega_id`, `transportadora_id`, `valor`, `prazo_dias`, `selecionada` | 0 |
| `cotacoes_multicanal` (`:1628`) | `transportadora_id`, `canal` (api/whatsapp/email), `status`, origem/destino UF-cidade, `peso_kg`, `volumes`, `valor_mercadoria`, `valor_cotado`, `prazo_dias`, `expires_at` (24 h), `normalization_data` | NÃO VERIFICADO |
| `transportadoras` (`:4987`) | `razao_social`, `nome_fantasia`, `cnpj`, `api_disponivel`, `homologada`, `credentials` (jsonb), `non_api_config`, `regioes_atendidas`, `prazo_medio_dias`, `url_rastreamento`, `whatsapp_operacional`, `score_performance` | 5 (Rodonaves, Lalamove, Total Express, Correios, Melhor Envio — `20261202190000_codigo_externo_freight_gateway.sql:4-5`) |
| `transportadora_rotas` / `tabelas_frete` (`:4919`, `:4827`) | faixas de CEP/UF, prazo, preço/kg, taxa fixa, peso mín/máx | NÃO VERIFICADO |
| `ocorrencias` (`:2985`) | `coleta_id` ou `entrega_id`, `tipo_ocorrencia`, `descricao`, `fotos_urls`, `acao_tomada`, `resolvida`, `data_resolucao` | 0 |
| `logistica_reversa` (`:2740`) | `entrega_id`, `cliente_id`, `motivo`, `status`, `prioridade`, `codigo_rastreio_reverso`, `valor_estorno` | 1 |
| `fretes_internos` (`:2328`) | `origem`, `destino`, `motorista` (texto), `status` (enum), `quantidade_itens`, `xp_reward` | 0 |
| `rastreamento_historico` (particionada por mês, `:3391`) | `lalamove_order_id`, `coleta_id`, `driver_*` (nome, telefone, placa), lat/lng, `order_status` | 0 |
| `kanban_history` (`:2627`) | `delivery_id`, `from_status`, `to_status`, `action_by` | 0 |
| `delivery_receipt_audit` (`:1879`) | `delivery_id`, `storage_path`, `upload_status`, `ocr_status` | NÃO VERIFICADO |
| `freight_integration_mappings`, `freight_selection_rules`, `freight_decisions`, `freight_webhooks`, `carrier_rankings`, `sla_alerts`, `rastreamento_alertas` | gateways por transportadora, pesos da recomendação, histórico de decisão, webhooks por transportadora (sem consumidor), ranking, alertas | `freight_webhooks`=0, `sla_alerts` sem produtor |
| `clientes`, `fornecedores` (`:1218`, `:2112`) | cadastro local (CNPJ, endereço, contato; cliente tem `horario_entrega`, `restricoes_entrega`) | 0 e 0 |
| `bitrix_sync_config`, `bitrix_sync_logs`, `business_rules_config` | ponte Bitrix (SPA ids em `business_rules_config`) | — |

**Não existem tabelas** de: motorista próprio, veículo, rota planejada/roteirização, romaneio, CT-e, chave NF-e, DANFE, fatura de transportadora, envio por transportadora (`envios_transportadora`), pedido do Champions (`entregas` e `coletas` não têm `pedido_id` nem OS). Confirmado pela lista de tabelas de `types.ts` e pelo plano RTE R15 (`docs/PLANO_TRANSPORTADORAS_200_ETAPAS.md:75`). A antiga `lalamove_orders` (`20260102100002_lalamove_orders.sql`) foi apagada (`20260831120100_drop_legacy_objects_d2.sql`).

---

## 4. Ciclo de vida / estados

Enums do banco: `supabase/migrations/20251215123841_69fdc13e-5215-49b0-abfb-1c49d264c2a0.sql:2-5` (coleta, entrega, frete_tipo),
`20251220130822_...sql:2` (frete interno), `20251215125853_...sql:2` (app_role); espelho em `src/integrations/supabase/types.ts:6334-6369`.
A ordem é imposta no banco por trigger desde 24/11/2026: `fn_valida_transicao_coleta` (`20261124090200_fn_valida_transicao_coleta.sql:21-29`) e
`fn_valida_transicao_entrega` (`20261124090000_fn_valida_transicao_entrega.sql:25-36`); transição inválida dá erro SQLSTATE 23514.
Não existe status "cancelada" nem para coleta nem para entrega (`G_banco...md:15`).

### 4.1 Coleta no fornecedor (inbound) — enum `coleta_status` (7)

| # | Status (rótulo na tela) | Próximos permitidos no banco | Quem/o que dispara |
|---|---|---|---|
| 1 | `aguardando_liberacao` (Aguardando Liberação) | `solicitada` | Criação manual na tela Coletas (`PickupDialog.tsx:85,113`); ou `sync_deals` do Bitrix ao importar card da SPA 1186 (`bitrix24-integration/index.ts:519`) |
| 2 | `solicitada` (Solicitada) | `em_transito`, `chegou_expedicao` | Analista de Logística muda na tela (Detalhes/edição, `PickupDialog.tsx:328-331`) após pedir a coleta (telefone/portal ou RTE por `pickup-create` na tela Rodonaves) |
| 3 | `em_transito` (Em Trânsito) | `chegou_expedicao` | Manual na tela |
| 4 | `chegou_expedicao` (Chegou na Expedição) | `conferencia_ok`, `divergencia` | Manual; **ou automático** pelo `lalamove-webhook` quando o pedido Lalamove fica `COMPLETED` (`lalamove-webhook/index.ts:198-203`) — por isso o banco aceita pular de `solicitada` |
| 5a | `conferencia_ok` (Conferência OK) | `finalizada` | Expedição no botão **Conferência** (`PickupConference.tsx:86`): sem divergência de quantidade/peso |
| 5b | `divergencia` (Divergência) | `conferencia_ok`, `finalizada` | Mesmo botão, quando qtd recebida ≠ volumes ou peso diverge (`PickupConference.tsx:86,105`) |
| 6 | `finalizada` (Finalizada) | — | Manual |

`coleta_tipo`: `lalamove` | `transportadora` (padrão `transportadora`, `PickupDialog.tsx:80`) — decide se a tela mostra rastreio Lalamove ou ações RTE (`PickupDetailsDialog.tsx:303,343-347`).
Observação: no banco **só admin pode fazer UPDATE** em `coletas`, `entregas`, `fretes_internos`, `ocorrencias`, `cotacoes_frete` (ao vivo, `G_banco...md:46`) — o operador com papel `user` não consegue mudar nenhum status.

### 4.2 Entrega/expedição ao cliente (outbound) — enum `entrega_status` (10)

| # | Status | Próximos permitidos no banco | Quem/o que dispara |
|---|---|---|---|
| 1 | `aguardando_producao` | `pronto_despacho` | Criação em Envios (manual) ou `sync_deals` do Bitrix (SPA 1234, `bitrix24-integration/index.ts:472`) |
| 2 | `pronto_despacho` | `cotacao_frete` | Logística no quadro Cotação e Despacho (`Despachos.tsx:196-231`) |
| 3 | `cotacao_frete` | `nf_emitida` | Idem (cotação feita fora do fluxo da entrega: a tela de cotação não grava de volta na entrega, `useQuotationFlow.tsx:236-239`) |
| 4 | `nf_emitida` | `despachado` | Manual (não há integração com Bling/Finance) |
| 5 | `despachado` | `em_transito`, `saiu_entrega`, `entregue`, `ocorrencia` | Manual — **bloqueado no banco sem `nf_remessa`** (`20261124090300_trigger_entrega_nf_obrigatoria.sql:20-23`); webhook Bitrix com etapa contendo "despacho" (`bitrix24-integration/index.ts:753-760`); webhook genérico |
| 6 | `em_transito` | `saiu_entrega`, `entregue`, `ocorrencia` | Rodonaves `sync-tracking` (botão; sem cron) ou `rodonaves-webhook` (códigos 2–6, 20–27); `carrier-webhook-receiver`; Kanban |
| 7 | `saiu_entrega` | `entregue`, `ocorrencia`, `em_transito` | Rodonaves (códigos 7–10, `rodonaves-webhook/index.ts:21`) |
| 8 | `entregue` | `finalizado` | Rodonaves código 1; webhook genérico (com o defeito "saiu para entrega" → entregue); Kanban; upload de comprovante; `nexus-auto-healing` preenche data se faltar |
| — | `ocorrencia` (desvio) | `em_transito`, `saiu_entrega`, `entregue`, `finalizado` | Rodonaves códigos 40–85 (extravio, avaria…) cria linha em `ocorrencias` (`rodonaves-webhook/index.ts:23-29`; `rodonaves-api/index.ts:1955-1960`) |
| 9 | `finalizado` | — | Manual / webhook Bitrix com "final" |

Colunas visuais: **Cotação e Despacho** = 4 (`pronto_despacho`, `cotacao_frete`, `nf_emitida`, `despachado`); **Kanban de Entregas** = 5 (`pronto_despacho`, `nf_emitida`, `despachado`, `em_transito`, `entregue`). O front oferece só o caminho linear (`src/lib/statusTransitions.ts:15-26`); o banco aceita atalhos das integrações.
Efeitos colaterais de toda mudança de status (triggers): webhook de saída para clientes (`20261203190000_webhook_saida_status.sql:130-140`), WhatsApp ao cliente (`20261203230000_notificacao_status_cliente.sql:60-62`), auditoria, `kanban_history` (gravado pela tela).

`frete_tipo`: `cif` | `fob` | `cortesia`.

### 4.3 Cotação
- `cotacoes_multicanal.status`: `pendente` → `respondido` → `selecionado`, ou `expirado` (24 h) — CHECK em `20260317213459_b43e2938-...sql:7`; `canal`: `api` | `whatsapp` | `email` (`:6`). Disparos: criação pelo "Nexus Blast" (`CotacaoMultiCanal.tsx:356-437`); `respondido` por resposta API registrada (`:204`) ou por WhatsApp recebido no `nexus-webhook-receiver`; `selecionado` pelo botão de escolha (`selectCotacao`).
- `cotacoes_frete`: sem status, só `selecionada` (boolean) por entrega.
- `freight_decisions.status`: texto livre gravado pela `smart-carrier-selection` (NÃO VERIFICADO quais valores).

### 4.4 Rastreio
- `rastreamento_historico.order_status` (Lalamove, texto): `aguardando_motorista`, `em_transito`, `coletado`, `entregue`, `cancelado`, `rejeitado`, `expirado`, `motorista_alocado` (`lalamove-webhook/index.ts:17-27,229`).
- `rastreamento_alertas.alert_type`: `order_canceled`, `order_expired`, `evento_desconhecido` (severity `high`/`medium`) (`lalamove-webhook/index.ts:238-256`).
- Rodonaves: código numérico → `entrega_status` (tabela em `rodonaves-webhook/index.ts:12-31`).
- `sla_alerts`: nenhuma função grava (`G_banco...md:53`).

### 4.5 Motorista / rota / frete interno
- `frete_interno_status`: `pendente` | `em_transito` | `entregue` | `atrasado` | `cancelado` (manual na tela Fretes Internos).
- **Não existe enum nem tabela de motorista, veículo ou rota.** Motorista só aparece como texto em `fretes_internos.motorista` e como dados do motorista Lalamove em `rastreamento_historico` (`driver_name`, `driver_phone`, `driver_plate`).

### 4.6 Outros estados do domínio
- `logistica_reversa.status` (texto, sem CHECK): `pendente` → `aprovado` → `em_transito` → `recebido`, ou `cancelado` (`supabase/migrations/20260512191343_9d4eff37-8f6a-4916-8ed2-2a474def2be8.sql`, comentário da coluna; `LogisticaReversa.tsx:436-458,677`).
- `conciliacoes.status`: `rascunho` → `em_andamento` → `concluida` → `arquivada`; itens: `pendente` | `conciliado` | `divergencia` | `ignorado` (`20251224023625_cb7c0f38-...sql:9,32`).
- `notification_type`: `info` | `success` | `warning` | `error` | `achievement`.

---

## 5. Perfis / papéis

| Papel | O que pode | Evidência |
|---|---|---|
| `admin` | Todas as telas, inclusive as 13 de admin; único que consegue **atualizar** coletas, entregas, fretes internos, ocorrências, cotações, alertas de custo | `src/App.tsx:194-206`; RLS ao vivo `G_banco...md:46,49` |
| `user` | Ver tudo e criar registros; **não consegue mudar status** de nada (RLS); vê no menu itens de admin que o devolvem para o início | `G_banco...md:46`; `C_telas_e_navegacao.md` UI-Rotas-03/04 |
| (inexistentes) operador, motorista, gestor, financeiro | Citados em docs/ADR, **não existem no banco** | `docs/agentes/regras-dominio.md:7-9`; `G_banco...md:72` |
| Anônimo | `/rastrear` (RPC `get_public_tracking`) e `/auth` (autocadastro aberto vira `user`) | `G_banco...md:17,101` |

Permissões finas: a tabela `role_permissions` e a "Matriz de permissões" existem mas nada as lê (`C_telas_e_navegacao.md` UI-Seguranca-03). 2FA: tela existe, nenhuma policy usa `exigir_aal2`, 0 fatores cadastrados.

---

## 6. Integrações

### 6.1 Transportadoras — chamada real por API × só cadastro

| Transportadora | O que existe no Loggi | Status | Evidência |
|---|---|---|---|
| **Rodonaves (RTE)** | API própria completa: rastreio por NF/lote, comprovante de entrega (foto comprimida), cotação, prazo, cubagem, cliente por CNPJ, **coleta** (consultar, datas, criar, criar por cotação, reagendar, cancelar), `sync-tracking` que move `entregas`; webhook HMAC; saúde dos 9 gateways com cron `rte-gateway-health-check` (15 min) | **[PARCIAL]** — liberadas: `track`, `track-batch`, `tracking-steps`, `delivery-proof`, `quotation`, `deadline`, `cubage-factor`, `pickup-get`, `pickup-available-dates`, `customer-get-by-taxid`, `city-by-zipcode`, `unit-data`, `sync-tracking`; **403**: comprovante HQ, `delivery-info`, lote de comprovantes, ocorrências, `orders`, clientes/endereços, coleta Express; **não testadas**: criar/reagendar/cancelar coleta (`src/lib/rodonaves/capabilities.ts:65-200`). Cotação quebrada por payload antigo e resposta sem `success` (`rodonaves-api/index.ts:856-865,1635`; `useRodonavesTracking.tsx:101`). Gateway de prazo com URL desconhecida (`rodonaves-api/index.ts:21-24`). Rastreio automático sem cron. Webhook sem RTE configurada |
| **Melhor Envio** | Cotação (agrega Correios, Jadlog, Loggi, Azul…), carrinho, compra de frete, **etiqueta** (gerar/imprimir/pré-visualizar/cancelar), rastreio, agências, saldo, logística reversa | **[REAL]** edge; [PARCIAL] na tela (caixa fixa 20×20×20 na multicanal; webhooks só no navegador) | `melhor-envio-api/index.ts:115-354`; `CotacaoMultiCanal.tsx:282-312` |
| **Lalamove** | Cotação, criar/consultar/cancelar pedido, posição do motorista, webhook de status | **[PARCIAL]** — cotação com coordenadas 0,0; **criar pedido nunca é chamado por tela** (`useLalamoveOrders.tsx:67` sem consumidor); webhook move coleta para `chegou_expedicao` | `lalamove-api`, `lalamove-tracking`, `lalamove-webhook`; `CotacaoMultiCanal.tsx:318-340` |
| **Total Express** | Só linha no cadastro com `api_disponivel=true` e `homologada=true` | **[PLANEJADO]** (cadastro mente) — Worker `totalexpress-mcp` com 11 ferramentas existe **fora** do repo | `G_banco...md:70`; `SRV/03 - APIs e Integrações/Total Express/...MANUAL_TOTAL_EXPRESS_MCP.md:86-418` (via levantamento); plano RTE 143–152 |
| **Correios (direto)** | Só cadastro com API "homologada"; só ViaCEP é usado para endereço | **[PLANEJADO]** | `G_banco...md:70`; `geocode-address/index.ts:66`; `PLANO_BRASPRESS...md:103,145-150` |
| **Braspress** | Nada no banco de produção (só no `seed.sql:37` com CNPJ falso); Worker Cloudflare `braspress-mcp` fora do repo, **com token de produção e sem senha de entrada** | **[PLANEJADO]** (+ risco) | `docs/PLANO_BRASPRESS_MULTITRANSPORTADORAS_200_ETAPAS.md:34-50`; `G_banco...md:90,100` |
| **Jadlog / Jamef / Azul / Loggi (transportadora)** | Só `seed.sql:36-39`; Jadlog aparece só em teste | **[PLANEJADO]** | `PLANO_BRASPRESS...md:104-105,151-161` |
| **Frenet** | Nada no código | **[PLANEJADO]** (D14: segundo agregador; Worker `frenet` existe fora) | `grep -ri frenet` = 0; plano 06 |
| **SSW** (base de ~1.860 transportadoras) | Nada no código | **[PLANEJADO]** (LO-06/LO-17: cadastro e homologação partindo da SSW) | `claude-planos-06...md:104` |
| **Ônibus, aéreo, BlaBlaCar, motoboy** | Nada | Processo manual (manual de 2024 e pipelines em planilha) | `SRV/02 - Planos e Análises/processos_logistica.pdf`; `SRV/01 - Ideias e Requisitos/Departamento - Logística` |
| Transportadoras sem API | Canal WhatsApp (Evolution) ou e-mail (que não envia) + leitura da resposta por IA | [PARCIAL] | `CotacaoMultiCanal.tsx:378-437`; `nexus-webhook-receiver` |

### 6.2 Documentos e provas

| Tema | Situação | Evidência |
|---|---|---|
| **Etiqueta** | Só pelo Melhor Envio (`gerarEtiquetas`, `imprimirEtiquetas`). Não há etiqueta própria (CODE-128C RTE e Mini DANFE estão em plano/servidor) | **[PARCIAL]** `melhor-envio-api/index.ts:204-262`; `docs/PLANO_TRANSPORTADORAS_200_ETAPAS.md:112`; `SRV/Logística/Mini Danfe/` |
| **NF / DANFE** | Só o **número** da NF de simples remessa (`entregas.nf_remessa`) e um anexo (`nf_remessa_url`); NF do fornecedor na coleta (`nf_fornecedor`, `nf_anexo_url`). Banco exige `nf_remessa` para despachar. Sem chave NF-e, sem DANFE, sem integração Bling/Sefaz | **[PARCIAL]** `20261124090300_...sql:20-23`; `types.ts:1275-1310,1929-1965` |
| **CT-e** | Não há campo nem tabela; aparece só como texto em análise de ocorrência RTE | **[PLANEJADO]** `PLANO_TRANSPORTADORAS...md:47,75,241`; `PLANO_BRASPRESS...md:243-245` |
| **Romaneio** | Não existe no Loggi; pelo plano é do Estoki (ES-17, evento `romaneio.pronto`) | **[PLANEJADO]** D5; `claude-planos-06...md:18` |
| **Comprovante de entrega (POD)** | Upload manual de foto/PDF para o bucket privado `documents/entregas/` + trilha `delivery_receipt_audit`; "OCR" não implementado; comprovante da RTE baixável pela API (`delivery-proof`). **Sem assinatura digital** | **[PARCIAL]** `components/shipping/DeliveryReceiptUpload.tsx:45-120`; `ocr-receipt-processor/index.ts:50-68`; `useRodonavesTracking.tsx:206` |
| **Comprovante de coleta** | Upload para `documents/coletas/` (`comprovante_coleta_url`) — policies criadas no último dia | **[REAL]** no código `PickupReceiptUpload.tsx:16-79`; `20261206134943_storage_comprovante_coleta.sql` |
| **Rastreio público ao cliente** | `/rastrear` por código/NF/número | [REAL]; link "Partilha Segura" quebrado ([PARCIAL]) |

### 6.3 Sistemas do ecossistema

| Sistema | Direção | O que trafega | Status | Evidência |
|---|---|---|---|---|
| **Promo Champions** | Entrada `pedido.formalizado` / saída status e `pedido.entregue` | Nada hoje ("nada vem do Champions") | **[PLANEJADO]** (LO-01, LO-20, LO-21) | `grep -ri champions src supabase` = 0; `claude-planos-06...md:16,50-51` |
| **Estoki V2** | Entrada `romaneio.pronto` / saída `coleta.realizada` | Nada | **[PLANEJADO]** (LO-03, LO-15, LO-16, LO-34; ES-01, ES-17) — e o Estoki tem frete próprio concorrente | `claude-planos-06...md:18,40-41,131`; `ls ~/projetos/Estoki_V2/supabase/functions` |
| **Fast Gravações** | Coleta fornecedor→gravadora e gravadora→Expedição | Nada no código do Loggi | **[PLANEJADO]** (LO-11 "gravacao.redirecionada"; processos 10–12 do BPMN) — no Fast só um teste usa "Loggi" como provedor (NÃO VERIFICADO) | `claude-planos-06...md:133`; `SRV/02 - Planos e Análises/Portal_Promo_Doc_BPMN.pdf` |
| **Promo Gifts V4** | Gifts chama `POST /freight-quote` do Loggi para cotar | Contrato escrito só no Gifts; **lado Loggi não existe** | **[PARCIAL]** (só um lado) | `~/projetos/Promo_Gifts_V4/docs/frete/contrato-cotacao-loggi.md`; ausência de `freight-quote` em `supabase/functions` |
| **SINGU V2** | Espelho de clientes/fornecedores/transportadoras por CNPJ | Regra escrita, rotina não existe; cadastros locais com 0 linhas | **[PLANEJADO]** | `docs/FONTE-DE-DADOS-CADASTROS.md:13-74` |
| **Promo Finance / Bling** | Pedir NF conforme `modo_fiscal`; receber `nf.autorizada`; pedir pagamento de frete | Nada (só número de NF digitado) | **[PLANEJADO]** (LO-12, LO-13, LO-24; D16) | `grep -ri bling` = 0 em `src`/`supabase` |
| **Lalamove V2** | Pedir corrida (`corrida solicitada`) e receber status | Nada; o Loggi chama a API Lalamove direto | **[PLANEJADO]** (D2, LA-01, LA-06) / sobreposição | `claude-planos-07-Lalamove_V2.md` |
| **Zapp Web V2** | Mensagens a cliente/transportadora | O Loggi fala direto com a **Evolution API** (`evolution-whatsapp`, `whatsapp-notification`), contra o LO-08 | [PARCIAL] / conflito | `whatsapp-notification/index.ts:74-77`; `claude-planos-06...md:28` |
| **Bitrix24** | Bidirecional: lê SPAs, cria entregas/coletas/clientes, recebe webhook de etapa, cria atividade de alerta | SPAs **1186 (coletas, "Gestão Compras")**, **1234 (entregas, "Entregas Log")**, **1050 (ocorrências)**, configuráveis em `business_rules_config` | **[PARCIAL] → DESCOMISSIONAR** — o webhook fica atrás de `requireUser`, então o Bitrix não consegue chamar (`bitrix24-integration/index.ts:55`); ingestão grava endereço "Importado do Bitrix24" | `bitrix24-integration/index.ts:101-118,444-528,753-776`; `20261126160000_bitrix_spa_ocorrencias_no_business_rules.sql:7` |
| **Bitrix SPA EXPEDIÇÃO (entityTypeId 194)** | — | **O número 194 não aparece no código.** A auditoria SPA a SPA diz que 194 é o **funil "Acompanhamento \| Transportadoras" da SPA 1230** (8 etapas: Material Recebido/Coletado → Material Trânsito → Em Trânsito Normal → Risco de Atraso → Atrasado → Material Entregue → Entrega Finalizada → Pendências; 22 itens, últ. mov. 30/04/2026); a skill `bitrix24-spa-expedicao` diz que é uma SPA própria com DANFE/CT-e/frete. Conflito NÃO VERIFICADO no Bitrix real | **[PLANEJADO]** (premissa 7 do plano RTE: comprovante e status voltam ao card da SPA EXPEDIÇÃO, etapas 169–171) | `docs/PLANO_TRANSPORTADORAS_200_ETAPAS.md:124`; `.../claude-planos-24-Auditoria_Bitrix_SPA_a_SPA.md`; `~/.claude/skills/bitrix24-spa-expedicao/SKILL.md` |

### 6.4 Outras externas
| Integração | Uso | Status |
|---|---|---|
| Evolution API (WhatsApp) | cotação a transportadora, aviso de status ao cliente | [PARCIAL] (flag, 401 provável no trigger) |
| Resend (e-mail) | relatórios, alertas de segurança, digest | [REAL] (regra "enviar e-mail" do motor de regras dá 401) |
| OpenAI | normalizar resposta de cotação | [PARCIAL] |
| Google Gemini (`GOOGLE_API_KEY`) | assistente e previsão de atraso | [PARCIAL] (previsão nunca roda) |
| OpenWeather | clima para risco | [PARCIAL] |
| OSM Nominatim/Photon + ViaCEP + BrasilAPI | geocodificação/CEP | [REAL] |
| Upstash Redis | cache de cotação (Lalamove, RTE, ME) | [REAL] no código (secret NÃO VERIFICADO) |
| Mapbox | revogado; mapas sem token (CARTO/OSM) | — |
| n8n | cartão na tela sem nada por trás; 27 fluxos n8n de logística herdados do Bitrix pertencem ao Loggi no plano | [PLANEJADO] (`Configuracoes.tsx:105-113`; `claude-planos-06...md`) |
| Banco self-hosted VPS (`logistica.*`, 85 transportadoras, views `vw_entregas*`) | semente de cadastro e critérios de risco/atraso (LO-06, LO-19/20) | [PLANEJADO]; hoje lido pelo painel paralelo `TIPROMO/painel-cotacoes` |

---

## 7. Linha do tempo do sistema dentro do processo da empresa

Fluxo aprovado: cliente aprova → Financeiro analisa crédito → pedido formalizado → Compras + Design fecham OS → **Logística traz o material** →
triagem (Estoque) → gravação → manuseio → faturar + **cotar frete** → **expedição**. O Loggi entra em três momentos.

### 7.1 Etapa A — Trazer o material (coleta no fornecedor / gravadora)
- **Gatilho de entrada (planejado):** compra emitida/autorizada no Supply/Compras com tipo de frete e ponto de coleta do fornecedor (LO-11; XBZ → depósito Cambuci, SPOT, Artstilo, Polo, Barilog). **Hoje:** analista digita a coleta em *Coletas Compras → Nova coleta*.
- **Passos internos (hoje no código):** 1) cadastrar coleta (`aguardando_liberacao`) com fornecedor, NF do fornecedor, peso/volumes; 2) liberar e pedir a coleta → `solicitada` (o pedido em si é feito fora: telefone/portal; se a transportadora for Rodonaves, pela tela RTE; se Lalamove, fora do sistema — o "criar pedido" não está ligado); 3) acompanhar → `em_transito` (Lalamove: posição do motorista em *Rastreamento Motorista*); 4) chegada → `chegou_expedicao` (manual ou automático pelo webhook Lalamove); 5) **Expedição confere** quantidade e peso → `conferencia_ok` ou `divergencia` (com %); 6) anexar comprovante da coleta; 7) `finalizada`. Ocorrências de coleta (avaria, falta) em *Ocorrências*.
- **Quem executa:** Logística (analista) pede e acompanha; Expedição confere. Pelo manual de 2024, coletas em SP vão de Lalamove (fornecedor→gravadora, gravadora→Expedição, fornecedor→Expedição), motorista com menos de 70 corridas exige aprovação da Gestão, retirada em transportadora exige carta de autorização (`SRV/02 - Planos e Análises/processos_logistica.pdf`).
- **Gatilho de saída (planejado):** evento `coleta.realizada` → Estoki cria o recebimento/triagem (LO-15, ES-01). **Hoje:** nada sai do Loggi; a triagem não sabe da chegada (só webhook de saída genérico para clientes cadastrados em `/webhooks`).

### 7.2 Etapa B — Cotar o frete de saída
- **Gatilho (planejado):** `pedido.formalizado` do Champions cria o planejamento de frete (LO-01) e `romaneio.pronto` do Estoki dispara recotação com peso real (LO-03). **Hoje:** cotação avulsa, digitando UF/CEP/peso em *Cotação Multi-Canal* ou *Cotação Frete*; sem vínculo com pedido.
- **Passos:** buscar transportadoras da rota (`transportadora_rotas`) → disparar Rodonaves/Melhor Envio/Lalamove por API e as demais por WhatsApp (Evolution) → respostas por WhatsApp lidas por IA → comparar em *Dashboard Cotações* → selecionar. Recomendação automática por *smart-carrier-selection* (pesos preço/prazo/performance).
- **Quem:** analista de Logística; aprovação da Gestão Administrativa no processo de 2024 (cotação no grupo "Cotações" do Bitrix).
- **Saída (planejada):** `frete.selecionado` → Finance emite NF conforme `modo_fiscal` (padrão simples remessa) e, se for Lalamove, pedido de corrida ao Lalamove V2 (LO-12). **Hoje:** a seleção não grava na entrega nem chama ninguém.

### 7.3 Etapa C — Expedir, rastrear e entregar
- **Gatilho:** entrega cadastrada em *Envios Clientes* (`aguardando_producao`) — manual; ou importada do Bitrix (a desligar).
- **Passos:** `pronto_despacho` (material embalado; box alocado em *Gestão de BOX*) → `cotacao_frete` → `nf_emitida` (número da NF digitado; NF vem do Financeiro/Bling fora do sistema) → `despachado` (banco exige NF) → rastreio: Rodonaves por botão "Sincronizar" ou webhook; Melhor Envio por consulta; demais manual → `saiu_entrega` → `entregue` (upload de comprovante; data de entrega) → `finalizado`. Desvios: `ocorrencia` (extravio, avaria, SEFAZ, atraso) com foto e ação. A cada mudança: WhatsApp ao cliente (se ligado) e webhook ao cliente cadastrado.
- **Quem:** Expedição (box, despacho, comprovante), Logística (rastreio, ocorrência), cliente final (página pública `/rastrear`).
- **Saída (planejada):** `pedido.entregue` com comprovante → Champions (pós-venda) e Finance (LO-21); faixas risco/atraso avisam o vendedor (LO-20). **Hoje:** nada sai para Champions/Finance.

### 7.4 Etapa D — Depois da entrega
- **Conciliação** da fatura da transportadora (*Conciliação*, *Conciliação Automática*) e custos (*Custos Logísticos*, *Alertas de Custo*). Planejado: pedido de pagamento ao Finance (LO-24) e conciliação de peso cotado × cobrado (LO-25).
- **Logística reversa** (devolução, estorno) e **retorno de troca** (LO-33).

---

## 8. Planejado e ainda não feito / lacunas

**Do plano do ecossistema (`claude-planos-06-Loggi_Flow_V2.md`, todos os LO-xx em "PLANEJADO"):**
1. Entrada de pedido do Champions (LO-01) e saída de status/entregue/comprovante ao Champions (LO-20/21/22) — nenhuma linha de código.
2. Eventos com Estoki (romaneio → recotação LO-03; coleta realizada → recebimento LO-15/16; bipagem na doca LO-34) — nada.
3. Pedido de NF ao Finance por `modo_fiscal` e consumo de `nf.autorizada` com DANFE/etiqueta (LO-12/13); pedido de pagamento de frete (LO-24).
4. Delegação da corrida ao Lalamove V2 (D2/LA-01) — hoje o Loggi chama a Lalamove direto.
5. Adaptadores diretos Jamef, Braspress, FedEx, Total Express (LO-29..32, D14) com Melhor Envio como reserva e Frenet como segundo agregador.
6. Rastreio automático de todas as transportadoras a cada ~30 min (LO-19) — hoje só Rodonaves por botão.
7. Homologação de transportadora (CNPJá, consulta financeira) e cadastro a partir da base SSW (LO-06, LO-17).
8. Cancelamento/alteração de pedido refletidos (LO-27/28), devolução com responsável (LO-33).
9. Motorista terceirizado referenciado do Lalamove V2 (LO-18); **frota própria** como opção no motor de recomendação (`PLANO_TRANSPORTADORAS...md:1439-1445`).

**Dos planos do repo (940 etapas: 34 completas = 3,6%, 179 parciais, 526 não iniciadas, 155 bloqueadas — `2026-12-05_auditoria_exaustiva_planejado_vs_implementado.md:46-56`):**
- Tabela `envios_transportadora` com protocolo, CT-e, chave NF-e, prazo, último evento (`PLANO_TRANSPORTADORAS...md:241`); `faturas_transportadora` + itens por CT-e (`:281-285`); etiqueta CODE-128C; EDI (NOTFIS, CONEMB, OCOREN); `codigo_integracao` por transportadora incluindo `frota`.
- Plano Braspress (200 etapas, 4 completas): cotação, rastreio por NF, CT-e, contestação, fatura.
- Plano Google Maps (150, 0 completas): roteirização, PostGIS — **não há roteirização nem cadastro de rota/veículo**.
- Plano antigo (`SRV/01 - Ideias e Requisitos/Funcionalidades/FUNCIONALIDADES-COMPLETAS-LOGGI-FLOW.md`, 15/03/2026): romaneio com QR code no kanban de despachos, POD com **assinatura digital**, SPA de Expedição e SPA de Lalamove bidirecionais.
- Pipelines de planilha (`SRV/01 - Ideias e Requisitos/Departamento - Logística` e `Departamento - Expedição`): até 3 trechos por pedido, nota 1–10 do coordenador por frete, pendências padronizadas (extravio, ônibus não descarregou, outra filial, cliente errado, retida na SEFAZ, atraso), saída da Expedição com 2 vias da NF assinadas pelo motorista, Mini DANFE, foto do box e documento do motorista — **nada disso existe**.

**Lacunas de dados/modelo:** `entregas` e `coletas` sem `pedido_id`/OS/cliente do Champions; sem status "cancelada"; papéis de domínio inexistentes (operador não consegue mudar status); cadastros locais em vez do SINGU; `coletas` fora do realtime.

**Defeitos que estouram no 1º dia de operação** (hoje invisíveis porque não há dado): auto-cura inventa data de entrega (cron diário); webhook genérico marca "saiu para entrega" como entregue; previsão de atraso com 401; cotação "R$ 1.500" vira R$ 1,50; conciliação pode pagar duas vezes; credenciais das transportadoras legíveis por qualquer logado; `lalamove-api` e `rodonaves-api` sem checagem de quem chama (cria/cancela pedido pago) — `2026-12-05_auditoria_exaustiva_planejado_vs_implementado.md:68-140`.

**Conflitos de responsabilidade:** (a) frete/etiqueta/POD também no Estoki; (b) Lalamove no Loggi e no Lalamove V2; (c) cadastro de transportadora: Loggi (D34) × SINGU (doc do repo, LO-36); (d) WhatsApp direto na Evolution × Zapp (LO-08); (e) painel logístico paralelo no banco da VPS (D23); (f) SPAs Bitrix usadas pelo código (1186/1234/1050) ≠ SPAs do mapa de logística (1222 Coletas, 1234 Entregas, 1230 Acompanhamentos/funil 194) — o 1186 do código é "Gestão Compras", não a SPA de Coletas.

---

## 9. Equivalente no Bitrix24

O Loggi substitui as **8 SPAs de Logística** do Bitrix (35 funis, 230 etapas, 39 com robô), mais a de transportadoras (`claude-planos-06-Loggi_Flow_V2.md`, levantamento):

| SPA Bitrix | Nome | Equivalente no Loggi |
|---|---|---|
| 1218 | Cotações | Cotação Multi-Canal / Cotação Frete (`cotacoes_multicanal`, `cotacoes_frete`) |
| 1222 | Coletas | Coletas Compras (`coletas`) — o código importa da SPA **1186** "Gestão Compras" |
| 1226 | Pagamentos (de frete) | Conciliação (pagamento em si é do Finance) |
| 1230 | Acompanhamentos — inclui o funil **194 "Acompanhamento \| Transportadoras"** (8 etapas de Material Recebido a Pendências) | Kanban de Entregas / Central de Rastreamento / Ocorrências |
| 1234 | Entregas (funil 212 decide Transportadora/Terceirizado/Lalamove; funil 214 Em Rota → Risco → Atrasada → Entregue) | Envios Clientes + Cotação e Despacho (`entregas`) — **única SPA de fato ligada no código** |
| 1452 | Planejamentos | (nenhuma tela; LO-01 planejado) |
| 1690 | Lalamove | Rastreamento Motorista (execução vai para o Lalamove V2) |
| 1810 | Validação Transporte | (nenhuma tela; LO-17 planejado) |
| 1324 | Transportadoras (Inteligência \| Dados) | Transportadoras (`transportadoras`) |
| 1050 | Ocorrências (lista usada pelo código) | Ocorrências |
| 1502 / 1506 / 1510 | Expedição — Entradas / Saídas (12 etapas, inclui "Impressão Nota Fiscal Etiquetas", "Material Armazenado Box") | **Não é do Loggi**: vai para o Estoki (D5); hoje o Loggi tem Gestão de BOX parcial |

Robôs herdados citados no plano: 736/2268 (planejamento de frete), 1098 (reconhece "tem API" por ID), 1018 (coleta → entrada SPA 1502), 4436/1500 (dados de entrega ao pós-venda), 1034/1036/1030 (motorista terceirizado).

---

## 10. Fontes consultadas

**Repositório `~/projetos/Loggi_Flow_V2` (main `371dc216`, 2026-12-06)**
- `AGENTS.md`; `ESTADO_ATUAL.md` (histórico, 16/08/2026); `docs/prod-readiness.md`; `docs/INVENTARIO_FUNCIONALIDADES.md`; `docs/FONTE-DE-DADOS-CADASTROS.md`
- `docs/agentes/regras-dominio.md`, `integracoes.md`, `mapa-integracao-20261112.md`
- `docs/audit/2026-12-05_auditoria_exaustiva_planejado_vs_implementado.md` e anexos `docs/audit/2026-12-05_auditoria_exaustiva/{C_telas_e_navegacao,D_edge_functions,G_banco_producao_ao_vivo}.md`
- `docs/PLANO_TRANSPORTADORAS_200_ETAPAS.md`, `docs/PLANO_BRASPRESS_MULTITRANSPORTADORAS_200_ETAPAS.md`
- `src/App.tsx`, `src/components/layout/AppSidebar.tsx`, `src/components/auth/ProtectedRoute.tsx`, `src/lib/statusTransitions.ts`, `src/lib/rodonaves/capabilities.ts`, `src/integrations/supabase/types.ts`
- Páginas: `src/pages/{CotacaoMultiCanal,Despachos,KanbanEntregas,Envios,Coletas,LogisticaReversa,RastreamentoMotorista,FretesInternos,GestaoBox,Ocorrencias}.tsx`; `src/components/coletas/{PickupDialog,PickupConference,PickupDetailsDialog,PickupReceiptUpload}.tsx`; `src/components/shipping/DeliveryReceiptUpload.tsx`; `src/components/envios/AvisarClienteWhatsApp.tsx`; hooks `useLalamoveOrders`, `useRodonavesTracking`, `useQuotationFlow`, `useFreightQuotation`
- Edge functions: `supabase/functions/*/index.ts` (cabeçalhos de todas; leitura de `lalamove-webhook`, `rodonaves-api`, `rodonaves-webhook`, `carrier-webhook-receiver`, `nexus-webhook-receiver`, `bitrix24-integration`, `melhor-envio-api`, `notify-client-status`, `whatsapp-notification`, `ocr-receipt-processor`); `supabase/config.toml`; `supabase/seed.sql`
- Migrations: `20251215123841_...` (enums), `20260317213459_...` (cotacoes_multicanal), `20251224023625_...` (conciliação), `20261124090000/090200/090300_...` (transições e NF obrigatória), `20261203190000_webhook_saida_status.sql`, `20261203230000_notificacao_status_cliente.sql`, `20261126160000_bitrix_spa_ocorrencias_no_business_rules.sql`, `20261202190000_codigo_externo_freight_gateway.sql`, `20261206134943_storage_comprovante_coleta.sql`, `20260102100002_lalamove_orders.sql`, `20260901000000_cron_jobs_canonical.sql`

**Outros repositórios (só para fronteiras):** `~/projetos/Estoki_V2/supabase/functions` (lista); `~/projetos/Lalamove_V2/{AGENTS.md,README.md}`; `~/projetos/Promo_Gifts_V4/docs/frete/contrato-cotacao-loggi.md`

**Docs extras:** `~/projetos/_docs/Loggi_Flow_V2/MAPA-INTEGRACAO.md`

**Acervo-IA**
- `~/Acervo-IA/sistemas/loggi-flow/LEIAME.md`; `~/Acervo-IA/sistemas/painel-logistico/LEIAME.md`; `~/Acervo-IA/sistemas/sistemas-2025-apps-script/LEIAME.md`
- `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`
- `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/{claude-planos-00-README,claude-planos-06-Loggi_Flow_V2,claude-planos-07-Lalamove_V2,claude-planos-08-Estoki_V2,claude-planos-24-Auditoria_Bitrix_SPA_a_SPA}.md`
- `~/Acervo-IA/conversas/claude/Ti01/2025-12/2025-12-15_requisitos-de-sistema-de-logistica-para-promo-brindes_b42cd7f9.md`; `.../2025-07/2025-07-10_purchase-order-tracking-system-update_70f18dee.md`; `.../2026-04/2026-04-22_levantamento-de-materiais-comigo-na-rodonaves_d33819ba.md`; `~/Acervo-IA/conversas/claude/Ti02/2026-11/2026-11-19_calendario-de-entregas-semanal_ce45ee21.md`
- `~/Acervo-IA/projetos-claude/Adm01/LOGGI FLOW V2 - INTEGRAÇÃO - GERAL/docs/PLANO_BRASPRESS_MULTITRANSPORTADORAS_200_ETAPAS.md`; `~/Acervo-IA/revisoes-devin/Loggi_Flow_V2/`
- Skill `~/.claude/skills/bitrix24-spa-expedicao/SKILL.md` (afirma SPA 194)

**Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\`** (lido por `~/projetos/_tmp/claude/manual/ps/loggi-*.ps1`; listagem em `~/projetos/_tmp/claude/manual/ps/loggi-ls.out`; cópias em `~/projetos/_tmp/claude/manual/ps/copias/loggi/`)
- `01 - Ideias e Requisitos/Funcionalidades/FUNCIONALIDADES-COMPLETAS-LOGGI-FLOW.md`; `01 - Ideias e Requisitos/Departamento - Logística`; `Departamento - Expedição`
- `02 - Planos e Análises/processos_logistica.pdf` (06/03/2024); `Portal_Promo_Doc_BPMN.pdf` (17/11/2024); `WorkFlow-Logística.xlsx`
- `03 - APIs e Integrações/` (Rodonaves, Total Express, Braspress, Melhor Envio, ICS/SSW, Frenet, JadLog, MapBox)
- `Logística/` (Mini Danfe, Buslog/Eucatur, Resíduos 2024/2025, Resíduos Joaquim — CT-e/CTC/embarques)
- Não abertos de propósito: `04 - Dados`, `_Credenciais`, arquivos de credenciais (MapBox, Melhor Envio).

**NÃO VERIFICADO nesta leitura:** edge functions realmente publicadas e seus secrets (a Management API recusou o token na auditoria de 05/12); comportamento das telas em navegador; formato atual das APIs Lalamove v3 e cotação RTE contra o parceiro; existência/estado do Bitrix SPA/funil 194 no Bitrix real; projeto de destino do `external-db-bridge`; se os 27 fluxos n8n e as views `logistica.*` da VPS seguem ativos; volumes reais por transportadora; documentos do servidor de auditoria/esquema/CRUD-18 e a modelagem Expedição-Recebimento (cópia falhou por caminho longo); contagem de linhas de `cotacoes_multicanal`, `tabelas_frete`, `transportadora_rotas`.
