# Dossiê — Estoki V2 (WMS: recebimento, triagem, armazenagem, inventário e expedição interna)

> Gerado em 06/12/2026 só com leitura: repositório, acervo de IA e servidor de arquivos. Nenhum SQL, MCP de banco, branch ou push.
> Legenda: **[REAL]** = implementado e ligado (rota + tela + dados); **[PARCIAL]** = existe, mas está incompleto, é mock ou não tem integração; **[PLANEJADO]** = só existe em plano, doc ou conversa; **NÃO VERIFICADO** = sem prova.
> Caminhos sem prefixo são relativos a `~/projetos/Estoki_V2/`; `src/...` = front, `supabase/...` = banco e edge functions.

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | **Estoki V2**. O app se chama "Estoki WMS" e o código nasceu como o WMS genérico "Elite WMS" | `AGENTS.md`; `docs/history/DOCUMENTACAO_TECNICA_ESTOKI_WMS.md` |
| Repositório definitivo | `adm01-debug/Estoki_V2` (**público**). O antigo `adm01-debug/estoki` está arquivado | `~/Acervo-IA/sistemas/estoki/LEIAME.md` |
| Último commit da main | `9eb729a0` (06/12/2026) | `git -C ~/projetos/Estoki_V2 log -1 origin/main` |
| Stack | Vite 6, React 18, TypeScript, Supabase (Postgres, edge functions em Deno, pg_cron, Storage, Realtime). Criado no Lovable | `AGENTS.md`, `package.json` |
| Projeto Supabase | `ookjbflsnoefnsixrspc` | `supabase/config.toml:1`, `AGENTS.md` |
| Projetos onde o Estoki **não pode** escrever | `pgxfvjmuubtbowutlide`, `doufsxqlfjyuvxuezpln` (catálogo mestre), `tnnnlkbymytvtqngbbqh` | `AGENTS.md` |
| URL de produção | Para o CI é `https://estoki-v2.vercel.app` (`cd.yml:90`). O projeto Vercel oficial é `estoki-v2` (team juca1, escolhido pelo dono em 04/12), com os domínios `estoki-v2-juca1.vercel.app` e `estoki-v2-git-main-juca1.vercel.app`. **Qual endereço serve produção hoje: NÃO VERIFICADO** (o próprio doc admite que nenhuma URL foi testada por HTTP) | `docs/agentes/deploy.md:5-25` |
| Tamanho | 85 rotas (`path=`), 57 páginas em `src/pages`, 7 módulos em `src/features`, 247 edge functions com `index.ts` (o diretório tem 252 entradas: + `_shared`, `tests`, `README.md`, `deno.json`, `deno.lock`), 254 migrations `.sql` | `docs/agentes/mapa-repo.md`; contagem em `supabase/functions/` e `supabase/migrations/` |
| Banco medido em 02/12/2026 | 96 tabelas (0 sem RLS), 323 policies, 85 funções, 6 crons ativos (519 execuções e 0 falhas em 7 dias). Edge functions: 100 publicadas e 147 sem deploy; a UI chama 22 | `ESTADO_ATUAL.md`; `inventario/estado/banco.json` |
| Departamento dono | **Estoque e Triagem** | Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Estoki\LEIA-ME.txt` |
| Quem usa | Operador de estoque/triagem ("triador"), conferente de recebimento, supervisor/coordenador de estoque, administrador. Pelos planos também Expedição e Logística | papéis em `src/routes/*`; `claude-planos-08-Estoki_V2.md` |

**Maturidade.** Pela auditoria de 05/12/2026 (`docs/estado/auditoria-planejado-vs-implementado-261205/D1-modulos-negocio.md`, HEAD a486f10), o percentual concluído de cada módulo é:

| Módulo | Concluído |
|---|---|
| Recebimento/NF-e | 43% |
| Triagem/qualidade | 39% |
| Estoque/armazenamento | 65% |
| Picking | 45% |
| Ondas | 29% |
| Expedição | 44% |
| Trocas | 71% |
| Inventário | 47% |
| Transportadoras | 26% |
| Integrações externas | 14% |

**Dados.** Pelo `inventario/estado/banco.json` (02/12), a separação entre dado de teste (seed) e dado operacional real nunca foi feita, e quase tudo tem poucas linhas. Exemplos: `lotes` 37, `eventos_triagem` 11, `orders` 5, `romaneios` 25, `comprovantes_entrega` 0, `receivings` 0, `purchase_orders` 0 e `shipments` 0. A exceção é `produtos`, com 20.877 linhas vindas do catálogo mestre. **Uso real em operação: NÃO VERIFICADO.**

---

## 2. Papel no ecossistema e fronteiras

**Papel aprovado** (`~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-08-Estoki_V2.md`; memória `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`):
- O Estoki é o sistema do **Estoque e Triagem**.
- Ele cuida do material físico que entra na Promo:
  - recebimento físico do que o fornecedor entrega;
  - conferência de quantidade e avaria contra a NF/OS;
  - triagem (controle de qualidade peça a peça, com fotos);
  - endereçamento no porta-palete;
  - guarda até a gravação/manuseio;
  - inventário;
  - trocas e devoluções ao fornecedor (ex.: XBZ);
  - preparação da saída (conferência de expedição, romaneio, box de saída).
- Na linha do tempo da empresa, entra **depois de Compras/Logística trazer o material** e **antes da Gravação (Fast)**. Volta a atuar entre gravação/manuseio e expedição (material pronto → BOX → coleta).

**O que NÃO é responsabilidade dele** (fronteiras dos planos):
- **Pedido do cliente:** o dono é o **Promo Champions**. O Estoki só deveria receber pedido e itens (ES-02).
- **Compra e fornecedor:** o dono é o **Promo Supply**. Divergência deveria voltar para Supply/Champions (ES-05).
- **Catálogo e estoque de catálogo:** o dono é o **Promo Gifts / Gestão de Produtos** (`doufsxqlfjyuvxuezpln`). O Estoki só replica o cadastro (`supabase/functions/produtos-sync/index.ts:1-19`).
- **Gravação e manuseio:** o dono é o **Fast Gravações** (decisão D32/ES-12: "o manuseio é braço da gravação").
- **Frete:** o **Loggi Flow** contrata a transportadora e rastreia (decisão D5/ES-17). O Estoki confere e embala, e o romaneio dele deveria abrir a coleta no Loggi.
- **Faturamento, cobrança, NF de saída e boleto:** o dono é o **Promo Finance**.

**Conflitos atuais.** O código tem funções que invadem essas fronteiras. O detalhe está na seção 8.
- Cadastro próprio de pedidos e clientes (`/pedidos`, `/clientes`).
- Pagamentos, PIX e boleto (edges `payment-create`, `pix-generate`, `boleto-generate`, `stripe-webhook`; tabela `pagamentos`).
- Cotação e rastreio próprios de transportadora (`carrier-*`, `/transportadoras`).
- Integrações de marketplace e ERP genéricas (Mercado Livre, Amazon, iFood, Rappi, SAP, TOTVS).

---

## 3. Funcionalidades exaustivas

### 3.1 Rotas do app (todas)

Fonte: `src/App.tsx` e `src/routes/{wmsRoutes,analyticsRoutes,adminRoutes,featureRoutes}.tsx`. Papel "op+" = operador, supervisor e admin; "sup+" = supervisor e admin; "adm" = só admin; "—" = qualquer usuário logado.

**Públicas (sem login)**

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/auth`, `/auth/login` | Login | E-mail/senha, passkey (WebAuthn) e 2FA | [REAL] |
| `/auth/forgot-password`, `/auth/reset-password` | Recuperar senha | Pedido de redefinição; tabela `password_reset_requests` com aprovação | [REAL] |
| `/auth/verify-email` | Verificar e-mail | Confirmação de cadastro | [REAL] |
| `/2fa` | TwoFactorAuth | Segundo fator | [REAL] |
| `/unauthorized` | Sem permissão | Aviso de acesso negado | [REAL] |

**Layout principal (`/`)**

| Rota | Tela | Papel | O que faz | Status |
|---|---|---|---|---|
| `/` (index) | Painel Principal (`features/dashboard/pages/DashboardPage.tsx`) | — | Indicadores do dia e atividade recente | [REAL] |
| `/dashboard` | Dashboard (`pages/Dashboard.tsx`) | — | Painel antigo com exportação em PDF | [REAL] |
| `/monitor` | Monitor operacional (`DashboardOperacional` → `OperationalMonitorPage`) | — | Monitor ao vivo de tarefas | [REAL] |
| `/hub` | Hub de Integração (`pages/Hub.tsx`) | — | **Mock.** Unidades "São Paulo/Curitiba/Rio" fixas no código (`Hub.tsx:34`), "loading" falso de 1,2 s | [PARCIAL] |

**Operação WMS (`wmsRoutes`)**

| Rota | Tela | Papel | O que faz / botões | Status |
|---|---|---|---|---|
| `/recebimento` | Recebimento (`features/receiving/pages/RecebimentoPage.tsx`) | op+ | Lista os "recebimentos", que na verdade são linhas de `lotes`, com realtime (`features/receiving/hooks/useRecebimentos.ts`). Botões: **Novo recebimento** (produto, nº do lote, fornecedor, NF de entrada, qtd pedida/recebida, previsão, pedido de compra, validade, fabricação, status) e **Importar NF (XML)** | [REAL] |
| `/recebimento/:id`, `/recebimento/conferencia/:id` | Conferência de recebimento (`ConferenciaRecebimento.tsx`) | sup+ | Conferência por volume, scan do produto e da posição, voz, balança e assinatura; grava `conferido` ou `divergencia` (detalhe em 3.3) | [REAL] (com lacunas) |
| `/triagem` | Triagem Operacional / Controle de Qualidade (`features/quality/pages/TriagemPage.tsx`) | op+ | Fila de triagem, scanner rápido, cards de status e botão **Iniciar triagem** | [PARCIAL] (o evento nasce sem lote; ver 3.3) |
| `/triagem/:id` | Formulário de Triagem (`FormularioTriagem.tsx`) | op+ | Amostragem, checklist, fotos obrigatórias, resultado aprovado/reprovado e plano de conserto | [REAL] (com lacunas) |
| `/formulario-triagem`, `/qualidade` | — | op+ | Redirecionam para `/triagem` | [REAL] |
| `/triador` | Meu Dashboard (`features/quality/pages/DashboardTriador.tsx`) | op+ | Painel pessoal do triador (produtividade e XP) | [REAL] |
| `/setor-conserto` | Setor de Conserto (`pages/SetorConserto.tsx`) | op+ | Material reprovado em recuperação, com status `em_recuperacao`, `recuperado` ou `sucata` (`consertoService.ts:7`) | [REAL] (tabelas vazias em 02/12) |
| `/estoque` | Estoque (`features/inventory/pages/EstoquePage.tsx`) | op+ | Saldo por produto, lote e posição (`estoque_posicao`) | [REAL] |
| `/movimentacao` | — | op+ | Redireciona para `/inventory/movements` | [REAL] |
| `/inventory` | Centro de Inventário (`InventoryPage.tsx`) | sup+ | Hub de inventário | [REAL] |
| `/inventory/movements` | Histórico Operacional (`StockMovementsPage.tsx`) | sup+ | Movimentações (`rastreamento_historico`) e registro de nova movimentação | [REAL] |
| `/armazenamento` | Armazenamento (`pages/Armazenamento.tsx`) | op+ | Fila de armazenagem: tarefas `pendente`/`atribuida` (`Armazenamento.tsx:71-76`), sugestão de cross-docking quando há `order_items` (`:104-110`) | [PARCIAL] (as tarefas só nascem à mão) |
| `/putaway` | Lista / Executando Putaway (`pages/putaway/PutawayPage.tsx`) | op+ | Executa a guarda: move para `estoque_posicao` e grava `rastreamento_historico` (`hooks/usePutaway.ts:105,142`) | [REAL] |
| `/enderecamento` | Endereçamento Automático | op+ | Sugere posição por regra (peso, giro, ocupação) | [REAL] (NÃO VERIFICADO se grava) |
| `/posicoes` | Posições de Estoque (`pages/Posicoes.tsx`) | sup+ | Cadastro dos endereços (porta-palete/seção/nível e box), status livre, ocupado, reservado ou bloqueado (`PosicaoActions.tsx:10`) | [REAL] |
| `/ocupacao` | Mapa Visual – Portapaletes (`OcupacaoVisual.tsx`) | op+ | Mapa de ocupação dos porta-paletes | [REAL] |
| `/scanner` | Scanner (`pages/Scanner.tsx`) | op+ | Lê QR/código de barras e leva ao recebimento (`:92`), à triagem (`:96`) ou à posição no estoque (`:99`) | [REAL] |
| `/produtos` | Produtos | op+ | Consulta o cadastro, replicado do catálogo mestre | [REAL] |
| `/lotes` | Lotes | op+ | Lista de lotes | [REAL] |
| `/etiquetas` | Etiquetas (`pages/Etiquetas.tsx`) | op+ | Etiquetas de lote (`:52`) e de entrega (`romaneio_itens`, `:74`) | [REAL] |
| `/seriais` | Números de série (`pages/serials/SerialsPage.tsx`) | op+ | `serial_numbers` com status `disponivel`, `reservado`, `expedido`, `devolvido` ou `descartado` | [REAL] |
| `/inventario` | Inventário Cíclico (`features/inventory/pages/InventarioCiclico.tsx`) | sup+ | Cria e inicia ciclos (`inventario_ciclos`) | [PARCIAL] (o ciclo não cria contagens; D1-INV-M3) |
| `/inventario/:id` | Detalhe do ciclo (`InventarioCicloDetalhe.tsx`) | sup+ | Lança contagem e recontagem | [PARCIAL] |
| `/curva-abc` | Curva ABC (`ABCAnalysisPage.tsx`) | sup+ | Classificação A ≤ 80%, B ≤ 95%, C o resto (edge `abc-analysis`) | [REAL] |
| `/ajustes` | Ajustes de Estoque (`AjustesEstoque.tsx`) | — (de propósito: o operador solicita) | Solicita ajuste (motivo: perda, quebra, correcao, inventario ou vencimento); o supervisor **Aprova** ou **Rejeita** (`:486`, `:498`) | [REAL] |
| `/picking` | Lista de Picking (`features/picking/pages/PickingPage.tsx`) | op+ | Tarefas `tipo=separacao` (`pickingService.ts:20`) | [REAL] (as tarefas só nascem à mão ou por onda) |
| `/picking/:taskId` | Executando Picking | op+ | RPCs `iniciar_tarefa_picking` e `concluir_tarefa_picking` (`pickingService.ts:50,65`), que dão baixa no estoque | [REAL] |
| `/ondas` | Ondas de Separação (`pages/Ondas.tsx`) | sup+ | Agrupa tarefas de separação em ondas (`NovoOndaDialog.tsx:64-67`) | [PARCIAL] (ondas não fecham; D1-OND-M10/M13) |
| `/tarefas` | Gestão de Tarefas (`GestaoTarefas.tsx`) | op+ | **Nova tarefa** (manual, `hooks/useTarefas.ts:41`) e concluir. O botão **Iniciar** só mostra um toast (`useGestaoTarefasPage.ts:99-101`) | [PARCIAL] |
| `/romaneios` | Romaneios de Entrega (`pages/Romaneios.tsx`) | op+ | Cria o romaneio (`rascunho`) e os botões **Confirmar** → **Iniciar Rota** (`em_transito`) → Detalhes / registrar entrega (Entregue ou Recusado) | [PARCIAL] (sem comprovante; ver 4) |
| `/kanban` | Pipeline de Materiais (`KanbanPipeline.tsx`) | op+ | Kanban dos lotes por status (`useKanbanData.ts:20`) | [PARCIAL] (4 colunas sempre vazias; ver 4) |

**Análises (`analyticsRoutes`, todas sup+)**

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/relatorios` | Relatórios | Relatórios gerais e exportação | [REAL] |
| `/kpis-operacionais` | KPIs (`features/analytics/pages/KPIsPage.tsx`) | KPIs via edge `calculate-kpis` | [REAL] |
| `/produtividade` | Produtividade | Produtividade por operador (`tarefas`) | [REAL] |
| `/alertas` | Alertas Inteligentes | Alertas de estoque mínimo, vencimento e gargalo (`alertas_historico`) | [REAL] |
| `/rastreabilidade` | Rastreabilidade | Linha do tempo de lote e produto (`rastreamento_historico`) | [REAL] |
| `/divergencias` | Relatório de Divergências | Lotes em divergência e botão de alerta ao fornecedor (`useDivergencias.ts:165-177`) | [REAL] |
| `/fornecedores` | Relatório de Fornecedores | Score por fornecedor (`fornecedor_scores`, recalculado a partir dos lotes em `services/fornecedorScoreService.ts:176-190`) | [REAL] |
| `/trocas` | Trocas e Devoluções (`TrocasDevolucoes.tsx`) | Registro de troca/devolução (`trocas_devolucoes`) | [REAL] |
| `/trocas-dashboard` | Painel de Trocas | Indicadores de trocas | [REAL] |

**Administração (`adminRoutes`, só admin, salvo indicação)**

| Rota | O que faz | Status |
|---|---|---|
| `/admin/saude-backend` | Saúde do backend (edge `backend-health`) | [REAL] |
| `/admin/circuit-breakers` | Circuit breakers. Os circuitos bitrix24, correios, lalamove, sefaz e ai são declarados, mas nenhum está em uso (`src/lib/circuit-breaker.ts:166-169`) | [PARCIAL] |
| `/admin/api` | Portal de API (`ApiPortalPage`) | [PARCIAL] (NÃO VERIFICADO) |
| `/admin/simulacao` | Simulação de carga (edge `simulation-test`) | [REAL] |
| `/admin/usuarios` | Usuários | [REAL] |
| `/admin/roles` | Papéis e permissões | [REAL] |
| `/admin/configuracoes` | Configurações do sistema | [REAL] |
| `/admin/auditoria` | Log de auditoria | [REAL] |
| `/admin/auditoria-critica` | Auditoria crítica | [REAL] |
| `/admin/integracoes` | Integrações (`IntegrationsPage.tsx`): cartões de Mercado Livre, Amazon, iFood, Rappi, SAP e TOTVS, mais o **Catálogo Mestre** (`CatalogoMestreCard`, `:163`) | [PARCIAL] (só o catálogo funciona de verdade) |
| `/admin/observabilidade` | Observabilidade | [REAL] |
| `/admin/funcionalidades` | Feature flags | [REAL] |
| `/admin/automacoes` | Automações (agenda das edges) | [REAL] |
| `/admin/telemetria` | Telemetria de queries | [REAL] |
| `/seguranca` | Central de Segurança | [REAL] |
| `/governanca` (sup+) | Governança, com 3 abas. **Custódia**: transferência entre zonas Recebimento, Triagem, PP1, PP2, PP3, Expedição e BOX (`components/governanca/CustodiaTab.tsx:100`). **Checkpoints**. **Ocorrências de perda** (status aberto → investigacao → encerrado) | [REAL] |

**Funcionalidades gerais (`featureRoutes`)**

| Rota | Papel | O que faz | Status |
|---|---|---|---|
| `/categorias` | sup+ | Categorias de produto | [REAL] |
| `/clientes`, `/clientes/:id` | sup+ | **Cadastro próprio de clientes** (conflita com Champions/SINGU) | [REAL] (fora do papel) |
| `/pedidos`, `/pedidos/:id` | sup+ | **Pedidos próprios** (`orders`, criados à mão por `services/orderService.ts:101`); status com transições fixas | [REAL] (fora do papel; sem vínculo com o Champions) |
| `/armazens`, `/armazens/:id` | sup+ | Multi-armazém (`armazens`, `warehouse_id`) | [REAL] |
| `/dashboard-gerencial` | sup+ | Painel multi-armazém (RPC `get_multi_warehouse_dashboard`) | [REAL] |
| `/dashboard-realtime` | sup+ | Dashboard em tempo real | [REAL] |
| `/import-export` | sup+ | Importação e exportação (edges `import-*` e `export-data`) | [REAL] |
| `/automacoes` | sup+ | Automações (inclui o botão de `stock-alert`, `Automacoes.tsx:140`) | [REAL] |
| `/relatorios-agendados` | sup+ | Relatórios agendados (edge `relatorios-agendados-enviar`) | [REAL] |
| `/aprovacoes` | sup+ | Aprovação de Movimentações (`aprovacoes_movimentacao`). **Aprovar não altera o estoque** (D1-EST-M31) | [PARCIAL] |
| `/fornecedores-avancado` | sup+ | Painel de Fornecedores | [REAL] |
| `/transportadoras` | sup+ | Integração Transportadoras: rastreio Correios (edge `carrier-track`, `IntegracaoTransportadoras.tsx:104`) | [PARCIAL] |
| `/previsao-demanda` | sup+ | Previsão de Demanda com IA (edge `previsao-demanda`, gateway de IA do Lovable) | [REAL] |
| `/configuracoes`, `/perfil`, `/ajuda`, `/notificacoes` | — | Preferências, perfil, ajuda e central de notificações | [REAL] |
| `/gamificacao` | — | XP, níveis e desafios diários (edge `gerar-desafios-diarios`; trigger `trigger_xp_tarefa_completa`) | [REAL] |
| `/assistente-ia` | — | Assistente de IA (edge `ai-assistant`) | [REAL] |
| `/modo-offline` | — | Modo offline (PWA) | [PARCIAL] (NÃO VERIFICADO) |
| `*` | — | Página não encontrada | [REAL] |

### 3.2 Recebimento do material do fornecedor (foco)

1. **Registro da chegada.** Pode ser feito de duas formas, e as duas gravam em `lotes`. Não existem as tabelas `recebimentos` e `receivings` em uso: `receivings` está vazia e `recebimentos` não existe em produção (`inventario/estado/banco.json`).
   - **Novo recebimento** (manual). O formulário só oferece os status `aguardando`, `em_transito` e `recebido` (`features/receiving/components/novo-recebimento/FormFields.tsx:217-219`). [REAL]
   - **Importar NF (XML)**. O dialog lê o XML da NF-e e:
     - grava `nfe_documents` com status `imported` (`ImportarNFDialog.tsx:102-113`) e os `nfe_items` (`:129`);
     - cria **um lote por item da NF**, com `numero_lote = <nº NF>-<código do produto>`, status `recebido` e fornecedor igual à razão social do emitente (`:140-149`).
     - Lacuna: grava `xml_content` vazio (`:92`). [REAL] com lacuna.
2. **Vínculo com a compra.** `lotes.pedido_compra` e `lotes.fornecedor` são **texto livre**. Não há chave para pedido de compra do Promo Supply nem para OS do Champions (colunas em `src/integrations/supabase/types.ts`, tabela `lotes`). [PARCIAL]
3. **Previsão de chegada.** Existe `previsao_chegada`, e o status `em_transito` fica na coluna Aguardando do kanban. Ninguém alimenta isso automaticamente: no plano, isso viria do evento `coleta.realizada` do Loggi/Lalamove (ES-01). [PARCIAL]

### 3.3 Conferência (quantidade, avaria, fotos) e triagem (foco)

**Conferência de recebimento** (`src/features/receiving/pages/ConferenciaRecebimento.tsx`, 761 linhas):
- **Volumes:** calculados automaticamente como `ceil(qtd/100)` (`:84-101`). Não usa a contagem real de caixas da NF.
- **Integridade por volume:** ok, avariado ou crítico, mais o "handoff". **Só existe na tela, nada é gravado** (`:126-138`). A avaria por volume se perde. [PARCIAL]
- **Leituras:** scan do produto e scan da posição de destino, que precisa estar livre ou ocupada (`:220-240`). Entrada por voz (`useSpeechRecognition`) e peso pela balança (`useBalanca`, `:25,58`; PR #168).
- **Gravação no lote:** update otimista com controle de versão em `lotes`, com status `conferido` ou `divergencia`, `quantidade_atual` e `observacoes_conferencia` (`:277-300`). Se houver posição de destino, faz upsert do saldo em `estoque_posicao` (`:303-315`). [REAL]
- **Assinatura e foto da conferência:** `AssinaturaConferenciaDialog` envia para o bucket `triagem-fotos` e atualiza o lote (`components/conferencia/AssinaturaConferenciaDialog.tsx:43-80`). [REAL]
- **A conferência não é cega:** a quantidade esperada aparece para o conferente (`:508-514`; D1-REC-M8). Nenhum fluxo grava `em_conferencia` (D1-REC-M17). Não existe "cancelar recebimento" (D1-REC-M6). [PARCIAL]
- **Divergência:** o lote vai para `divergencia`. O alerta ao fornecedor é **manual**, pelo botão em `/divergencias` (`useDivergencias.ts:165-177` → edge `alerta-divergencia-fornecedor` → `send-email-alert`/Resend). Não avisa o Supply nem o Champions. [PARCIAL]

**Triagem** (`src/features/quality/`):
- **Iniciar triagem** em `/triagem` cria `eventos_triagem` só com `operador_id`, **sem lote nem produto** (`TriagemPage.tsx:242-256`). [PARCIAL]
- Os cards "Em gravação" e "Em manuseio" filtram a coluna `status_producao`, que não existe, e por isso **ficam sempre em 0** (`TriagemPage.tsx:224-225`). [PARCIAL]
- **Formulário de triagem** (`FormularioTriagem.tsx:247-330`):
  - **amostragem ISO 2859-1 simplificada** (AQL nível II, 2,5; `amostragemUtils.ts`, uso em `:622`): bloqueia aprovar quando os defeitos passam do número de rejeite;
  - **fotos obrigatórias** geral + etiqueta, salvas no bucket `triagem-fotos` (`hooks/useTriagemFotos.ts`). A obrigatoriedade só é checada no front (`:268`);
  - resultado: aceita só `aprovado` ou `reprovado` (`:247`). "Ressalva" existe no tipo, mas não no envio, e "parcial" não existe;
  - grava `resultado` e `data_fim`, mas não grava `data_inicio` real;
  - se reprovado com conserto, chama `consertoService.registrarPlanoConserto` e grava em `recuperacao_materiais` e `setores_checkpoint`;
  - dá XP de gamificação.
  - [REAL] com lacunas.
- **A aprovação na triagem não muda o status do lote, não cria tarefa de armazenagem e não avisa ninguém.** Não existe o evento `triagem.ok` previsto no plano (ES-08: avisar Finance para a 2ª parcela, Supply e Fast). [PARCIAL]
- `inspecoes_qualidade` (resultado `aprovado`, `rejeitado` ou `condicional`; 25 linhas) e `quality_inspections` (1 linha) são tabelas paralelas sem fluxo que as alimente de verdade. A edge `quality-inspection` é stub (D1). [PARCIAL]
- **Na prática real** (servidor, planilhas de 2025), a triagem compara o material físico com a **O.S.**, usando um checklist de tamanho, cor e qualidade, e o responsável é o coordenador de estoque, de compras ou o vendedor. O Estoki não tem a O.S. dentro dele. Ver seção 7.

### 3.4 Armazenamento e endereçamento (foco)

- **Endereços** (`posicoes_estoque`): tipo `porta_palete` ou `box`, com os campos `porta_palete`, `secao`, `nivel`, `box`, `zona`, `capacidade_kg` e status `livre`, `ocupado`, `reservado` ou `bloqueado`. São 384 em `locations` e 164 em `posicoes_estoque` (banco 02/12). [REAL]
- **Layout planejado** (doc V3 de 01/12/2025): 3 porta-paletes (PP1–PP3) × 10 seções × 4 andares = **120 posições**, mais **16 boxes só para saída**. Endereço no formato `PP1-S05-N2` / `BOX-12`; o andar segue a regra de peso e giro. O repo marca as 120 posições como NÃO VERIFICADO (`docs/agentes/regras-dominio.md`).
- **Saldo**: `estoque_posicao` (posição × produto × lote, UNIQUE). [REAL]
- **Movimentação**: `movimentacaoService.registrar` → RPC `move_stock`, com guarda de tenant e filial (`supabase/migrations/20261202130000_SEC_move_stock_guarda_tenant_filial.sql`). [REAL]
- **Putaway**: `/putaway` move o saldo e grava o histórico. As tarefas de armazenagem **não nascem sozinhas** depois da conferência ou da triagem; só são criadas à mão em `/tarefas` (`hooks/useTarefas.ts:41`; não há trigger que insira em `tarefas`). [PARCIAL]
- **Custódia por zona** (`custodia_transferencias`, `checkpoints_zona`, `ocorrencias_perda`): zonas fixas Recebimento, Triagem, PP1, PP2, PP3, Expedição e BOX (`CustodiaTab.tsx:100`, `CheckpointsTab.tsx:76`, `OcorrenciasTab.tsx:131`). [REAL], mas manual.

### 3.5 Reserva por pedido (foco)

- **Não existe tabela de reserva em produção.** A edge `inventory-reserve` diz isso no próprio cabeçalho: "Não existe tabela de reservas no banco: a reserva é o vínculo order_items → pedido + a baixa que concluir_tarefa_picking faz" (`supabase/functions/inventory-reserve/index.ts:9-18`). E **ninguém a chama** (D1).
- Uma migration antiga cria `stock_reservations` (active, confirmed, released, expired; `supabase/migrations/20240118_stock_reservations.sql:10`), mas ela também está em `migrations_orfas` do `inventario/estado/banco.json`, ou seja, não existe no banco.
- Na prática, a "reserva" é marcar à mão a **posição** como `reservado` (`PosicaoActions.tsx:10`, colunas `reservado_por`/`reservado_em`), ou o status `reservado` de um número de série.
- Não há reserva de saldo vinculada a um pedido do Champions. [PARCIAL]

### 3.6 Saída para gravação (Fast) e para expedição (Loggi Flow) (foco)

- **Saída para gravação e manuseio:** **não há fluxo**. Os eventos `saida_para_gravacao`, `retorno_da_gravacao`, `saida_para_manuseio` e `retorno_do_manuseio` existem só no enum `tipo_evento_rastreamento_v2` (`supabase/migrations/20260517130725_*.sql`), que **nenhuma coluna usa**: `rastreamento_historico.tipo_evento` usa a v1.
  - Aparecem apenas como rótulo em `src/components/rastreabilidade/constants.ts:38-41`.
  - O seletor de movimentação só oferece armazenamento, transferencia, separacao, saida_transporte, devolucao e ajuste_estoque (`src/components/movimentacao/movimentacaoHelpers.ts:4-10`).
  - `setores_checkpoint` aceita `gravacao` e `manuseio` como setor, mas só o conserto grava nele, e a tabela tinha 0 linhas em 02/12.
  - [PLANEJADO]/[PARCIAL]
- **Expedição:**
  - **Picking** (tarefas `separacao`, RPC que dá baixa) [REAL].
  - **Romaneio** com motorista, placa, rota e itens com cliente, endereço, pedido de referência e NF de saída (`romaneios`/`romaneio_itens`; `shippingService.ts:132-172`) [REAL].
  - **Entrega:** só Entregue ou Recusado (`RomaneioDetalhesDialog.tsx:142,150`), sem assinatura nem foto. `comprovantes_entrega` tem 0 linhas (D1-EXP-M7/20/21/22). [PARCIAL]
  - **Envio ao Loggi Flow: não existe.** O romaneio não abre coleta em lugar nenhum. As edges `create-shipment`/`shipping-label` gravam colunas que não existem em `shipments` (D1). [PLANEJADO]

### 3.7 Inventário (foco)

- `inventario_ciclos` (status `agendado` → `em_andamento` → `concluido`/`cancelado`) e `inventario_contagens` (quantidade do sistema, contada e recontada, ajuste; status `pendente`, `em_andamento`, `concluido` ou `divergencia`). Em 02/12: 12 ciclos e 40 contagens.
- **O ciclo novo não gera as contagens** (D1-INV-M3), então o inventário cíclico está quebrado no ponto de partida. A máquina de estados do front (`src/lib/state-machines.ts:18-25`) só é usada aqui. [PARCIAL]
- Correção de saldo: `/ajustes` (solicitar → aprovar/rejeitar). O trigger casa `pendente → aprovado` literalmente, e o CHECK que limita o vocabulário foi adicionado em `supabase/migrations/20261202135000_WMS_ajustes_estoque_vocabulario.sql:26-60`. [REAL]
- Edges `cycle-count`, `inventory-count`, `inventory-reconcile` e `inventory-snapshot` existem, mas a UI não as chama (ver 3.9).

### 3.8 Amostras (foco)

- **Não existe nada de "amostra comercial"** (amostra enviada ao cliente ou recebida do fornecedor) no código.
- A palavra "amostra" só aparece como **amostragem estatística da triagem**: `features/quality/components/AmostragemSelecao.tsx`, `AmostragemProgresso.tsx`, `amostragemUtils.ts` e o ciclo de inventário (`components/inventario/NovoCicloDialog.tsx`).
- Controle de amostras: **[PLANEJADO]/NÃO VERIFICADO**. Também não foi achado em plano específico do Estoki.

### 3.9 Edge functions (todas, agrupadas)

Formato: `nome` (linhas) — o que faz [flags]. As flags são:
- "chamada pela UI" = o front chama a função;
- "cron" = roda por agendamento;
- "STUB eco" = função de 34–35 linhas que só devolve o que recebe;
- a decisão registrada em `scripts/edge-functions/decisao-edges.json`: `mantem` = manter publicada; `nao-publicada` = existe no repo, mas não tem deploy; `removido` = marcada para sair; `publica-por-design` = sem JWT de propósito.

Fonte: `supabase/functions/*/index.ts`; uso em `inventario/estado/edges.json`. Estado de deploy medido em 02/12: 100 publicadas, 147 não (`ESTADO_ATUAL.md`).

Total no inventário: 247 funções; listadas: 247.

**IA e previsão** (12)

- `abc-analysis` (127 l.) — Cortes da curva: A ate 80% do valor acumulado, B ate 95%, C o resto. [chamada pela UI; mantem]
- `ai-assistant` (92 l.) — sem descrição no cabeçalho (externo: ai.lovable.dev) [chamada pela UI; mantem]
- `ai-classification` (127 l.) — grava/lê audit_log [mantem]
- `ai-classify` (38 l.) — sem descrição no cabeçalho (externo: api.openai.com) [nao-publicada]
- `ai-completion` (36 l.) — sem descrição no cabeçalho (externo: api.openai.com) [nao-publicada]
- `ai-embedding` (35 l.) — sem descrição no cabeçalho (externo: api.openai.com) [mantem]
- `ai-sentiment` (126 l.) — sem descrição no cabeçalho [mantem]
- `ai-summarize` (36 l.) — sem descrição no cabeçalho (externo: api.openai.com) [mantem]
- `ai-translate` (37 l.) — sem descrição no cabeçalho (externo: api.openai.com) [mantem]
- `previsao-demanda` (258 l.) — grava/lê produtos, rastreamento_historico (externo: ai.gateway.lovable.dev) [chamada pela UI; mantem]
- `demand-forecast` (118 l.) — demand-forecast — previsão real de demanda diária por produto. Estratégia: [nao-publicada]
- `scanner-ocr` (141 l.) — sem descrição no cabeçalho (externo: ai.gateway.lovable.dev) [chamada pela UI; mantem]

**Alertas e reposição** (14)

- `alert-expiration` (138 l.) — grava/lê alertas_historico, lotes, produtos [cron; mantem]
- `alert-monitor` (36 l.) — sem descrição no cabeçalho [removido]
- `alert-pending-orders` (80 l.) — Alertas para pedidos que estouraram o SLA de espera. Antes consultava orders com join em customers e gravava em alerts [mantem]
- `alert-productivity` (50 l.) — sem descrição no cabeçalho [mantem]
- `alert-quality` (50 l.) — sem descrição no cabeçalho [mantem]
- `alert-sla-breach` (50 l.) — sem descrição no cabeçalho [mantem]
- `alert-stock-low` (107 l.) — Gera alerta para todo produto cujo estoque total está no ponto de pedido ou abaixo. Lê produtos + estoque_posicao… [mantem]
- `alerta-divergencia-fornecedor` (234 l.) — grava/lê alertas_historico, lotes, notificacoes, suppliers [chamada pela UI; mantem]
- `stock-alert` (89 l.) — grava/lê alertas_config, alertas_historico, produtos [cron; mantem]
- `reorder-check` (75 l.) — grava/lê products, reorder_suggestions, suppliers [cron; mantem]
- `reorder-suggestions` (45 l.) — grava/lê products [nao-publicada]
- `check-reorder` (36 l.) — grava/lê products [chamada pela UI; mantem]
- `db-alert-monitor` (106 l.) — POST (externo: check_db_alert_thresholds) [mantem]
- `backend-health` (189 l.) — grava/lê alertas_historico, audit_log, query_telemetry, user_roles [chamada pela UI; mantem]

**Recebimento e qualidade** (8)

- `quality-inspection` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `receiving-cancel` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `receiving-confirm` (154 l.) — grava/lê audit_log, receiving_items, receivings [nao-publicada]
- `receiving-create` (109 l.) — grava/lê audit_log, receiving_items, receivings [nao-publicada]
- `receiving-inspect` (29 l.) — sem descrição no cabeçalho [nao-publicada]
- `receiving-putaway` (187 l.) — Endereça (putaway) os itens de um recebimento: lança a entrada em estoque_posicao e registra em rastreamento_historico. [mantem]
- `receiving-reject` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `return-order` (40 l.) — sem descrição no cabeçalho [nao-publicada]

**Lote, estoque, reserva e inventário** (28)

- `create-lot` (69 l.) — grava/lê lotes, produtos [mantem]
- `lot-tracking` (107 l.) — Escrita de lote com service role: sem sessao, qualquer portador da chave publica mexia no estoque. [mantem]
- `cycle-count` (201 l.) — Registra contagem de inventário ciclico em inventario_contagens e devolve a divergência por item, seguindo o fluxo de [mantem]
- `inventory-batch-adjust` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `inventory-count` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `inventory-reconcile` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `inventory-release` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `inventory-reserve` (114 l.) — Reserva saldo de um produto para um pedido. Antes gravava em inventory_reservations (inexistente) com .catch no fim [mantem]
- `inventory-snapshot` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `inventory-sync` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `inventory-transfer` (59 l.) — sem descrição no cabeçalho [nao-publicada]
- `inventory-valuation` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `adjust-inventory` (121 l.) — Abre uma solicitação de ajuste de estoque em ajustes_estoque, que é a tabela lida pela tela… [mantem]
- `transfer-stock` (103 l.) — Move saldo entre posições usando o RPC move_stock, que já é a rota do app (src/services/movimentacaoService.ts:64). [mantem]
- `stock-movement` (307 l.) — Operação de estoque sobre as tabelas que existem em produção: estoque_posicao (saldos por posição), lotes… [mantem]
- `safety-stock` (117 l.) — Estoque de segurança e ponto de reposicao por produto. Regra do WMS: estoque de seguranca = giro mensal x fator de… [mantem]
- `release-stock` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `reserve-stock` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `register-serial` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `location-utilization` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `warehouse-metrics` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `search-locations` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `search-orders` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `search-products` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `kpi-calculator` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `calculate-kpis` (53 l.) — grava/lê eventos_triagem, metricas_operacionais, posicoes_estoque [chamada pela UI; mantem]
- `dashboard-stats` (61 l.) — Janela em dias; mesmo default de get_dashboard_metrics. [chamada pela UI; mantem]
- `gerar-desafios-diarios` (268 l.) — Templates de desafios por tipo Triagens [chamada pela UI; mantem]

**Picking, ondas e embalagem** (20)

- `packing-cancel` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `packing-confirm` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `packing-repack` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `packing-split` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `packing-start` (110 l.) — Inicia a embalagem de um pedido já separado. Antes gravava em packings (inexistente), com status packing/packing_id [mantem]
- `picking-assign` (165 l.) — Atribui tarefas de separação a um operador. Antes usava users (role, status, current_tasks) e pick_lists — [mantem]
- `picking-batch` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `picking-cancel` (28 l.) — sem descrição no cabeçalho [nao-publicada]
- `picking-confirm` (188 l.) — Confirma a separação de itens de um pedido. Antes operava em pick_lists / pick_list_items (não existem) e chamava o [mantem]
- `picking-optimize` (141 l.) — Ordena a coleta de um lote de pedidos pelo caminho mais curto no armazém. Antes tentava ler… [mantem]
- `picking-skip` (28 l.) — sem descrição no cabeçalho [nao-publicada]
- `picking-split` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `wave-cancel` (28 l.) — sem descrição no cabeçalho [nao-publicada]
- `wave-merge` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `wave-optimize` (114 l.) — grava/lê ondas_separacao, order_items [nao-publicada]
- `wave-planning` (118 l.) — Agrupa tarefas de separação em onda, como a tela src/pages/Ondas.tsx:59 faz sobre ondas_separacao. [mantem]
- `wave-release` (95 l.) — Libera a onda para execução: coloca as tarefas vinculadas em pendente (prontas para picking-assign) e marca a onda… [mantem]
- `wave-split` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `generate-pick-list` (152 l.) — Monta a lista de separação de um pedido com endereçamento real. Antes usava location_stock + locations(code, zone,… [mantem]
- `generate-putaway-list` (60 l.) — grava/lê locations, putaway_orders [removido]

**Transportadora e expedição** (21)

- `calculate-shipping` (58 l.) — sem descrição no cabeçalho [mantem]
- `carrier-book` (45 l.) — sem descrição no cabeçalho [mantem]
- `carrier-cancel` (51 l.) — sem descrição no cabeçalho [mantem]
- `carrier-label` (94 l.) — Gera o rastreio da etiqueta dentro do próprio envio. Antes gravava em shipping_labels (inexistente) e devolvia [mantem]
- `carrier-quote` (45 l.) — sem descrição no cabeçalho [mantem]
- `carrier-quote-correios` (84 l.) — sem descrição no cabeçalho [mantem]
- `carrier-quote-jadlog` (55 l.) — sem descrição no cabeçalho [mantem]
- `carrier-rates-cache` (51 l.) — sem descrição no cabeçalho [mantem]
- `carrier-track` (107 l.) — grava/lê shipments [chamada pela UI; mantem]
- `carrier-webhooks` (49 l.) — sem descrição no cabeçalho [mantem]
- `create-shipment` (51 l.) — grava/lê orders, shipments [nao-publicada]
- `shipping-cancel` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `shipping-label` (94 l.) — grava/lê orders, shipments [nao-publicada]
- `shipping-manifest` (100 l.) — Fecha um manifesto de coleta agrupando shipments. Antes gravava em shipping_manifests (inexistente) e lia colunas que [mantem]
- `shipping-pod` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `shipping-rate` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `shipping-track-webhook` (61 l.) — sem descrição no cabeçalho [nao-publicada]
- `track-shipment` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `label-print` (98 l.) — grava/lê locations, products, shipments [nao-publicada]
- `print-label` (113 l.) — Etiqueta de produto ou de posicao de estoque. O codigo do produto vem do catalogo real do WMS (produtos), nao da tabela [mantem]
- `integration-correios` (166 l.) — sem descrição no cabeçalho (externo: viacep.com.br) [nao-publicada]

**Fiscal (NF-e/CT-e)** (9)

- `cte-import` (34 l.) — sem descrição no cabeçalho [STUB eco; removido]
- `danfe-generate` (101 l.) — grava/lê nfe_documents [removido]
- `nfe-cancel` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `nfe-correct` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `nfe-distribution` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `nfe-import` (129 l.) — grava/lê nfe_documents, nfe_items [chamada pela UI; mantem]
- `nfe-manifest` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `nfe-process` (115 l.) — grava/lê pagamentos [nao-publicada]
- `nfe-validate` (96 l.) — grava/lê nfe_documents [nao-publicada]

**Vendas, compras e pagamento (fora do papel do Estoki)** (13)

- `cancel-order` (89 l.) — Cancela um pedido em orders respeitando o fluxo de status do kanban (src/lib/schemas/pedidoFormSchema.ts,… [mantem]
- `create-customer` (48 l.) — sem descrição no cabeçalho [mantem]
- `create-sales-order` (102 l.) — Cria pedido de venda no mesmo formato que a tela usa (src/services/orderService.ts:96: orders + order_items). [mantem]
- `process-sales-order` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `create-purchase-order` (77 l.) — Guarda de PAPEL, nao so de sessao: esta funcao cria pedido de compra com [mantem]
- `receive-purchase-order` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `create-payment-intent` (49 l.) — Balde por usuario, nao por IP: o contador fica em memoria por isolate, entao trocar de IP ou cair em outro isolate… [mantem]
- `create-subscription` (42 l.) — success_url/cancel_url vem do SERVIDOR, nunca do corpo: com URL definida pelo cliente qualquer um montava uma sessao… (externo: estoki-v2.vercel.app) [removido]
- `payment-create` (89 l.) — grava/lê pagamentos (externo: api.qrserver.com) [nao-publicada]
- `pix-generate` (120 l.) — grava/lê pagamentos (externo: api.qrserver.com) [nao-publicada]
- `boleto-generate` (108 l.) — grava/lê pagamentos [mantem]
- `invoice-generate` (91 l.) — grava/lê pagamentos [nao-publicada]
- `stripe-webhook` (60 l.) — sem descrição no cabeçalho [nao-publicada]

**Integrações externas** (18)

- `integration-accounting` (22 l.) — sem descrição no cabeçalho [removido]
- `integration-ecommerce` (22 l.) — sem descrição no cabeçalho [removido]
- `integration-erp` (22 l.) — sem descrição no cabeçalho [removido]
- `integration-marketplace` (22 l.) — sem descrição no cabeçalho [removido]
- `integration-amazon` (221 l.) — grava/lê integration_logs (externo: sellingpartnerapi-na.amazon.com) [chamada pela UI; mantem]
- `integration-ifood` (143 l.) — grava/lê integration_logs (externo: merchant-api.ifood.com.br) [chamada pela UI; mantem]
- `integration-mercado-livre` (165 l.) — grava/lê integration_logs, products (externo: api.mercadolibre.com) [chamada pela UI; mantem]
- `integration-rappi` (157 l.) — grava/lê integration_logs (externo: services.rappi.com.br) [chamada pela UI; mantem]
- `integration-sap` (175 l.) — grava/lê integration_logs [chamada pela UI; mantem]
- `integration-totvs` (194 l.) — grava/lê integration_logs, products [chamada pela UI; mantem]
- `sync-external-api` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `sync-inventory` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `produtos-sync` (350 l.) — Replica o catalogo mestre de produtos (projeto externo de GESTAO DE PRODUTOS) para a tabela produtos do WMS. [cron; mantem]
- `agv-dispatch` (154 l.) — grava/lê agv_devices, agv_missions [nao-publicada]
- `external-db-bridge` (222 l.) — Emit structured telemetry log and persist to query_telemetry table. Uses fire-and-forget pattern: persistence NEVER… [removido]
- `edi-process` (107 l.) — grava/lê audit_log [nao-publicada]
- `webhook-handler` (106 l.) — grava/lê alertas_historico [nao-publicada]
- `webhook-receiver` (61 l.) — sem descrição no cabeçalho [nao-publicada]

**Arquivos, importação/exportação e relatórios** (39)

- `export-data` (90 l.) — sem descrição no cabeçalho [chamada pela UI; mantem]
- `export-pdf` (33 l.) — sem descrição no cabeçalho [removido]
- `export-products` (33 l.) — sem descrição no cabeçalho [removido]
- `generate-barcode` (33 l.) — sem descrição no cabeçalho [removido]
- `generate-csv` (39 l.) — sem descrição no cabeçalho [removido]
- `generate-excel` (32 l.) — sem descrição no cabeçalho [removido]
- `generate-pdf-report` (63 l.) — grava/lê estoque_posicao, eventos_triagem, receivings [nao-publicada]
- `generate-report` (68 l.) — grava/lê eventos_triagem, posicoes_estoque [removido]
- `generate-sku` (33 l.) — sem descrição no cabeçalho [removido]
- `import-csv` (34 l.) — sem descrição no cabeçalho [removido]
- `import-data` (90 l.) — sem descrição no cabeçalho [nao-publicada]
- `import-products` (34 l.) — sem descrição no cabeçalho [nao-publicada]
- `parse-excel` (106 l.) — sem descrição no cabeçalho [nao-publicada]
- `parse-pdf` (73 l.) — sem descrição no cabeçalho [nao-publicada]
- `merge-pdfs` (157 l.) — Junta PDFs enviados e devolve o arquivo unico. A versao anterior nao juntava nada: gravava uma linha em merged_documents [nao-publicada]
- `delete-file` (33 l.) — Guarda de PAPEL, nao so de sessao: esta funcao remove arquivo do storage com service_role (BYPASSRLS), entao sessao… [removido]
- `download-file` (34 l.) — sem descrição no cabeçalho [STUB eco; removido]
- `upload-file` (34 l.) — O bucket "files" nao existe no projeto; o app usa estes dois (ver upload-image). [nao-publicada]
- `upload-image` (86 l.) — Upload de foto (multipart, campo file) para um bucket que existe no projeto. Antes escrevia no bucket images, que… [mantem]
- `upload-multiple` (38 l.) — sem descrição no cabeçalho [nao-publicada]
- `validate-data` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `validate-ean` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `scan-barcode` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `report-custom` (55 l.) — sem descrição no cabeçalho [nao-publicada]
- `report-daily` (56 l.) — Janela padrao por relatorio: diario=1, semanal=7, mensal=30, inventario=90. [nao-publicada]
- `report-export-excel` (55 l.) — sem descrição no cabeçalho [nao-publicada]
- `report-export-pdf` (55 l.) — sem descrição no cabeçalho [nao-publicada]
- `report-inventory` (56 l.) — Janela padrao por relatorio: diario=1, semanal=7, mensal=30, inventario=90. [nao-publicada]
- `report-inventory-accuracy` (52 l.) — sem descrição no cabeçalho [nao-publicada]
- `report-monthly` (56 l.) — Janela padrao por relatorio: diario=1, semanal=7, mensal=30, inventario=90. [nao-publicada]
- `report-picking-performance` (52 l.) — sem descrição no cabeçalho [nao-publicada]
- `report-receiving` (52 l.) — sem descrição no cabeçalho [nao-publicada]
- `report-shipping` (52 l.) — sem descrição no cabeçalho [nao-publicada]
- `report-supplier-performance` (52 l.) — sem descrição no cabeçalho [nao-publicada]
- `report-turnover` (52 l.) — sem descrição no cabeçalho [nao-publicada]
- `report-valuation` (46 l.) — grava/lê products [nao-publicada]
- `report-weekly` (56 l.) — Janela padrao por relatorio: diario=1, semanal=7, mensal=30, inventario=90. [nao-publicada]
- `reports` (749 l.) — grava/lê estoque_posicao, fornecedor_scores, inventario_contagens, lotes, posicoes_estoque, pr [mantem]
- `relatorios-agendados-enviar` (171 l.) — Envio dos relatorios agendados (F667). Antes nao existia envio agendado: nenhuma edge lia relatorios_agendados, e o… [?]

**Notificações** (13)

- `notification-email` (69 l.) — Envio de e-mail transacional pelo Resend, reaproveitando RESEND_API_KEY. (externo: api.resend.com) [nao-publicada]
- `notification-push` (22 l.) — sem descrição no cabeçalho [nao-publicada]
- `notification-sms` (22 l.) — sem descrição no cabeçalho [nao-publicada]
- `notification-whatsapp` (22 l.) — sem descrição no cabeçalho [nao-publicada]
- `notifications` (186 l.) — CRUD de notificações sobre notificacoes, a tabela que a tela lê (src/services/notificacaoService.ts). Antes usava… [mantem]
- `notify-slack` (72 l.) — Aviso no Slack via webhook. webhook do body so e aceito com o service role (cron/edge interna): quem [nao-publicada]
- `notify-user` (64 l.) — Grava a notificação na tabela que a tela /notifications realmente lê (notificacoes, usada por… [mantem]
- `push-notification` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `send-email` (53 l.) — sem descrição no cabeçalho [nao-publicada]
- `send-email-alert` (71 l.) — sem descrição no cabeçalho (externo: api.resend.com) [chamada pela UI; mantem]
- `send-push` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `send-sms` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `send-whatsapp` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]

**Login, sessão e segurança** (19)

- `auth-2fa-setup` (132 l.) — sem descrição no cabeçalho [mantem]
- `auth-2fa-verify` (139 l.) — sem descrição no cabeçalho [mantem]
- `auth-change-password` (33 l.) — sem descrição no cabeçalho [publica-por-design]
- `auth-login` (35 l.) — sem descrição no cabeçalho [publica-por-design]
- `auth-logout` (26 l.) — sem descrição no cabeçalho [publica-por-design]
- `auth-refresh-token` (31 l.) — sem descrição no cabeçalho [publica-por-design]
- `auth-register` (61 l.) — grava/lê user_roles [publica-por-design]
- `auth-reset-password` (34 l.) — sem descrição no cabeçalho [publica-por-design]
- `auth-session-list` (45 l.) — Listar sessões de usuário — PUBLICADA E NÃO CONSTRUÍDA. Antes respondia { success: true, function:… [publica-por-design]
- `auth-session-revoke` (48 l.) — Revogar sessão de usuário — PUBLICADA E NÃO CONSTRUÍDA. Antes esta função respondia { success: true, function:… [publica-por-design]
- `auth-social-login` (34 l.) — sem descrição no cabeçalho [removido]
- `auth-verify-email` (51 l.) — sem descrição no cabeçalho [publica-por-design]
- `webauthn-auth-options` (111 l.) — grava/lê passkey_credentials, profiles, webauthn_challenges [chamada pela UI; mantem]
- `webauthn-auth-verify` (131 l.) — grava/lê passkey_credentials, webauthn_challenges [chamada pela UI; mantem]
- `webauthn-register-options` (82 l.) — grava/lê passkey_credentials, webauthn_challenges [chamada pela UI; mantem]
- `webauthn-register-verify` (135 l.) — grava/lê passkey_credentials, webauthn_challenges [chamada pela UI; mantem]
- `get-permissions` (56 l.) — grava/lê user_roles [mantem]
- `rate-limit` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `rate-limiter` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]

**Infra, filas e agenda** (32)

- `analytics` (47 l.) — grava/lê analytics_events [chamada pela UI; mantem]
- `audit-log` (124 l.) — Guarda de PAPEL, nao so de sessao: esta funcao grava e le a trilha de auditoria com service_role (BYPASSRLS), entao… [mantem]
- `backup-database` (77 l.) — grava/lê backups [mantem]
- `batch-processor` (11 l.) — sem descrição no cabeçalho [removido]
- `bulk-delete` (14 l.) — count: exact devolve o número real de linhas removidas (antes vinha null). [removido]
- `bulk-insert` (10 l.) — sem descrição no cabeçalho [removido]
- `bulk-update` (17 l.) — Concorrência limitada: paraleliza sem saturar o pool de conexões do Postgres. [removido]
- `bulk-upsert` (13 l.) — sem descrição no cabeçalho [removido]
- `broadcast-event` (44 l.) — sem descrição no cabeçalho [mantem]
- `cache` (61 l.) — sem descrição no cabeçalho [mantem]
- `cache-invalidate` (36 l.) — sem descrição no cabeçalho [removido]
- `health` (24 l.) — sem descrição no cabeçalho [publica-por-design]
- `health-check` (125 l.) — grava/lê profiles [chamada pela UI; mantem]
- `function-slots` (48 l.) — function-slots — quantas Edge Functions o projeto tem publicadas hoje. O plano free conta funcoes PUBLICADAS (nao… [?]
- `metrics` (212 l.) — GET /metrics — Prometheus scrape endpoint (P2 #26). Auth: Authorization: Bearer <METRICS_TOKEN> (preferred for… [nao-publicada]
- `simulation-test` (192 l.) — grava/lê alertas_historico [nao-publicada]
- `data-migration` (34 l.) — sem descrição no cabeçalho [STUB eco; removido]
- `cleanup-old-data` (64 l.) — Guarda de PAPEL, nao so de sessao: esta funcao apaga linhas de alertas_historico e notificacoes com service_role… [mantem]
- `cleanup-sessions` (74 l.) — Limpa o que acumula e pode ser apagado com segurança: notificações já lidas e expiradas por idade, e eventos antigos… [mantem]
- `complete-job` (42 l.) — Guarda de PAPEL, nao so de sessao: esta funcao fecha job de fila com service_role (BYPASSRLS), entao sessao de… [mantem]
- `cron-daily` (104 l.) — Rotina diária orquestrada. Antes apagava de sessions (inexistente) e gravava o log em cron_logs [nao-publicada]
- `cron-weekly` (112 l.) — Rotina semanal: relatório de reposição, limpeza de auditoria antiga e lembrete de itens vencendo. [nao-publicada]
- `queue-add` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `queue-job` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `queue-process` (47 l.) — Worker da fila job_queue — NÃO CONSTRUÍDO (e não publicado). Antes fabricava o resultado de cada job e o marcava… [nao-publicada]
- `queue-retry` (83 l.) — grava/lê job_queue [nao-publicada]
- `process-queue` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `schedule-task` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `scheduler-cleanup` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `scheduler-daily-tasks` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `scheduler-reports` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]
- `scheduler-sync` (34 l.) — sem descrição no cabeçalho [STUB eco; nao-publicada]

**Outras** (1)

- `expiration-check` (34 l.) — grava/lê  [removido]

**Cron ativo** (`ESTADO_ATUAL.md`, 02/12):

| Job | Horário |
|---|---|
| `reorder-check-daily` | 06:30 |
| `stock-alert-daily` | 06:45 |
| `alert-expiration-daily` | 07:00 |
| `dashboard-mv-refresh` | 07:20 |
| `db-health-check` | de hora em hora |
| `produtos-sync-catalogo` | a cada 30 min |

**Achados das edge functions:**
- **14 edges** estão com `verify_jwt=false` (`AGENTS.md`).
- **43 tabelas** que as edges pressupõem nunca foram criadas (`ESTADO_ATUAL.md`).
- As 5 edges novas `picking-skip`, `picking-cancel`, `wave-cancel`, `return-order` e `receiving-inspect` **sempre falham**: chamam com a chave de serviço, mas a RPC exige `auth.uid()` (F670, D1).

### 3.10 Tabelas principais (entidades e campos-chave)

Fonte: `src/integrations/supabase/types.ts`. Contagem de linhas de `inventario/estado/banco.json` (02/12).

| Tabela | Para que serve | Campos-chave | Linhas |
|---|---|---|---|
| `lotes` | **O "recebimento" real**: cada entrada de material | numero_lote, produto_id, fornecedor (texto), nf_entrada, pedido_compra (texto), quantidade_pedida/inicial/atual, previsao_chegada, data_recebimento/conferencia/validade/fabricacao, conferido_por, observacoes_conferencia, status (`status_recebimento`), version, warehouse_id | 37 |
| `eventos_triagem` | A triagem real | lote_id, produto_id, operador_id, data_inicio/fim, fotos[], resultado (texto), observacoes | 11 |
| `inspecoes_qualidade` / `quality_inspections` | Inspeções paralelas | pontuacao, resultado, fotos | 25 / 1 |
| `recuperacao_materiais`, `setores_checkpoint` | Conserto e passagem entre setores (recepcao, triagem, pallet, gravacao, manuseio, expedicao, conserto) | status, setor_origem/destino, status_integridade | 0 / 0 |
| `posicoes_estoque` | Endereços | codigo, tipo, porta_palete, secao, nivel, box, zona, status, capacidade_kg, reservado_por/em, bloqueado_por/em | 164 |
| `locations` | Endereços (modelo antigo em inglês) | — | 384 |
| `estoque_posicao` | Saldo por posição × produto × lote | posicao_id, produto_id, lote_id, quantidade | 6 |
| `produtos` | Cadastro replicado do catálogo mestre | sku, barcode, curva_abc, estoque_min/max, ponto_pedido, fornecedor_principal | 20.877 |
| `produtos_sync_estado` | Controle da réplica | cursor e última execução | — |
| `tarefas` | Tarefas WMS | tipo, status, prioridade, onda_id, operador_id, posicao_origem/destino, rota, tempos | 66 |
| `ondas_separacao` | Ondas | status_onda | NÃO VERIFICADO |
| `orders` / `order_items` | Pedidos próprios | codigo, cliente_id, cliente_nome, status, prioridade, data_prometida | 5 / 30 |
| `romaneios` / `romaneio_itens` | Carga de expedição | motorista, placa_veiculo, tipo_veiculo, rota, totais; cliente, endereco_entrega, pedido_referencia, nf_saida, lote_id | 25 / 40 |
| `comprovantes_entrega` | Prova de entrega | assinatura_url, foto_entrega_url, recebedor_*, motivo_recusa, lat/long, status_entrega | 0 |
| `inventario_ciclos` / `inventario_contagens` | Inventário cíclico | status; quantidade_sistema/contada/recontada, ajuste | 12 / 40 |
| `ajustes_estoque` / `aprovacoes_movimentacao` | Ajuste e aprovação | motivo, status, aprovado_por; tipo, status | 4 / 25 |
| `custodia_transferencias`, `checkpoints_zona`, `ocorrencias_perda` | Governança e custódia | zona_origem/destino, assinaturas, status; zona, tipo; tipo, zona_detectada, status, ultimo_checkpoint_id | 30 / 24 / 18 |
| `trocas_devolucoes` | Trocas e devoluções | tipo_registro_td, status_registro_td, motivo_td | 30 |
| `rastreamento_historico` | Linha do tempo | tipo_evento (v1), setor_atual, status_timeline | 500 |
| `nfe_documents` / `nfe_items` | NF-e de entrada importada | status, xml_content (vazio) | 1 / NÃO VERIFICADO |
| `fornecedor_scores` | Score de fornecedor | recalculado dos lotes | 5 |
| `armazens` | Multi-armazém | — | 4 |
| `serial_numbers` | Números de série | status | NÃO VERIFICADO |
| `metricas_operacionais` | KPIs | sem escritor válido (D1-DAS-M11) | 30 |
| `pagamentos` | Pagamentos (fora do papel) | status pendente…falhou | 0 |
| `receivings`, `receiving_items`, `purchase_orders`, `shipments`, `suppliers` | Modelo em inglês **vazio**, alvo das edges genéricas | — | 0 |

**Não existem em produção:** `recebimentos` e `triagens`. As migrations `20251220114459_create_recebimentos_table.sql` e `20251220114813_create_triagens_table.sql` estão no repo, mas o `inventario/estado/banco.json` (02/12) as lista em `migrations_orfas`: migration cujo objeto não existe no banco.

---

## 4. Ciclo de vida e estados

Fontes: `CREATE TYPE` nas migrations e `src/integrations/supabase/types.ts:5657-5775`. Os CHECK de texto vêm das migrations citadas.

**Atenção:** o banco **não impõe** nenhuma transição. Qualquer update pode pular etapa (D1-RN-01). Só o inventário usa a máquina de estados do front (`src/lib/state-machines.ts:18-25`).

### 4.1 Lote / recebimento — `status_recebimento` (coluna `lotes.status`)

Enum: `20251220131737_*.sql:2`; `quarentena` foi adicionado em `20260513191848_*.sql:2`.

| # | Estado | O que dispara | Quem |
|---|---|---|---|
| 1 | `aguardando` | Novo recebimento manual (`FormFields.tsx:217`) | Estoque/Compras |
| 2 | `em_transito` | Escolha manual no formulário. No plano, viria da coleta Loggi/Lalamove (ES-01) | Estoque |
| 3 | `recebido` | Novo recebimento manual ou **Importar NF** (`ImportarNFDialog.tsx:148`) | Recebimento |
| 4 | `em_conferencia` | **Nenhum fluxo grava** (D1-REC-M17) | — |
| 5a | `conferido` | Botão de finalizar na Conferência (`ConferenciaRecebimento.tsx:277`) | Conferente (sup+) |
| 5b | `divergencia` | Conferência com quantidade diferente (`:277`) | Conferente |
| 6 | `quarentena` | Não achei quem grave → NÃO VERIFICADO | — |
| 7 | `cancelado` | Não existe ação de cancelar (D1-REC-M6) | — |

- A versão antiga do enum (aguardando, chegou, conferencia, divergencia, ok, finalizado; `20251220114459`) é a do desenho Bitrix V3 e ainda aparece em `src/types/estoque.ts`.
- Depois de `conferido`, **o lote não muda mais de status**: a triagem e a armazenagem não mexem nele.

**Colunas do Kanban `/kanban`** (`src/components/kanban/constants.ts`; lê `lotes`):

| Coluna | Status que entram nela |
|---|---|
| Aguardando | aguardando, em_transito |
| Recebido | recebido, em_conferencia |
| Conferido/Triagem | conferido |
| Armazenado | armazenado |
| Em Separação | em_separacao |
| Expedido/Entregue | expedido, entregue |
| Divergência | divergencia, cancelado |

`armazenado`, `em_separacao`, `expedido` e `entregue` **não existem no enum**, então essas 4 colunas ficam sempre vazias. [PARCIAL]

### 4.2 Triagem

- **Enum `status_triagem`**: `aguardando` → `em_triagem` → `aprovado` | `ressalva` | `reprovado` → `conserto` | `descarte` (`20251220114813:13`). **Não está em `types.ts` e a tabela `triagens` não existe em produção.** [PLANEJADO]
- **Real**: `eventos_triagem.resultado` (texto).
  - Valores: `aprovado` | `reprovado` | `ressalva` (`features/quality/types/index.ts`). O envio só aceita `aprovado`/`reprovado` (`FormularioTriagem.tsx:247`).
  - Disparo: o triador, no Formulário de Triagem.
  - Evento "em triagem": é a linha criada por **Iniciar triagem** sem `data_fim`.
- **Prioridade** (`prioridade_triagem`): urgente, alta, normal, baixa.
- **Embalagem** (`tipo_embalagem`): original, plastica, generica.
- **Conserto** (`STATUS_CONSERTO`, `consertoService.ts:7`; CHECK em `20261130130000_UI_setor_conserto.sql:36`): `em_recuperacao` → `recuperado` | `sucata`. Disparo: o reprovado com conserto na triagem; o setor de conserto atualiza.
- **Inspeção** (`inspecoes_qualidade.resultado`, CHECK em `20260512191837_*.sql:5`): aprovado, rejeitado, condicional.

### 4.3 Posição — `status_posicao`

- Estados: `livre` ⇄ `ocupado` ⇄ `reservado` ⇄ `bloqueado`.
- Disparo: ações manuais em `/posicoes` (`PosicaoActions.tsx:10`). O status vira ocupado/livre pelo saldo no putaway e na movimentação (NÃO VERIFICADO se é automático).
- Tipo (`tipo_posicao`): porta_palete, box.

### 4.4 Tarefa — `status_tarefa` e `tipo_tarefa`

- **Status:** `pendente` → `atribuida` → `em_andamento` → `concluida`, mais `bloqueada`, `cancelada` e `atrasada` (`20251216160741:5`, `20260513191848:5-6`).
  - Criação: manual em `/tarefas` (`useTarefas.ts:41`).
  - Início: RPC `iniciar_tarefa_picking` no picking. Em `/tarefas`, o botão Iniciar é só um toast (`useGestaoTarefasPage.ts:99-101`).
  - Conclusão: RPC `concluir_tarefa_picking` (dá baixa) ou o putaway. O trigger `trigger_xp_tarefa_completa` dá XP.
- **Tipo:** separacao, armazenagem, transferencia, inventario, expedicao, e depois recebimento, triagem, manutencao (`20260513191947`).
- **Prioridade:** baixa, media, alta, urgente.

### 4.5 Onda — `status_onda`

- Estados: `pendente` → `em_andamento` → `concluida` | `cancelada`.
- Disparo: criada em `/ondas` (sup+). **A onda não fecha sozinha** (D1-OND-M10/M13). A edge `wave-cancel` sempre falha (F670).

### 4.6 Inventário

- **Ciclo** (`status_ciclo_inventario`): `agendado` → `em_andamento` → `concluido` | `cancelado`. Supervisor, em `/inventario`.
- **Contagem** (`status_contagem`): `pendente` → `em_andamento` → `concluido` | `divergencia` (`20251216155903`). Operador, em `/inventario/:id`.
- Modelo antigo em inglês (`20240117_inventory_count.sql:8,27`), sem uso: pending, in_progress, completed, cancelled; pending, counted, recounted, verified.

### 4.7 Ajuste e aprovação de movimentação

- **Ajuste** (`ajustes_estoque.status`, CHECK em `20261202135000_*.sql:27`): `pendente` → `aprovado` | `rejeitado`.
  - O operador solicita; o supervisor clica Aprovar/Rejeitar (`AjustesEstoque.tsx:486,498`).
  - O trigger aplica o ajuste em `pendente → aprovado`.
  - Motivos (`:60`): perda, quebra, correcao, inventario, vencimento.
- **Aprovação de movimentação** (`aprovacoes_movimentacao.status`, sem CHECK, default `pendente`): pendente → aprovado/rejeitado, em `/aprovacoes`. Aprovar **não altera o estoque** (D1-EST-M31).

### 4.8 Custódia, checkpoints e perdas (texto livre, sem CHECK)

- **Transferência de custódia** (`custodia_transferencias.status`): `pendente` → `confirmado`. A zona de origem registra e a de destino confirma (`components/governanca/*`; migration `20260317202521_*.sql:18`).
- **Ocorrência de perda** (`ocorrencias_perda.status`): `aberto` → `investigacao` → `encerrado`. Supervisor, em `/governanca` (`:69`).
- **Checkpoint de zona** (`checkpoints_zona.tipo`): entrada (default) ou saída (`:42`).

### 4.9 Rastreamento (linha do tempo do material)

- **`tipo_evento_rastreamento`** (v1, a que está em uso; `20251216162229`): recebimento_nf, conferencia, triagem_inicio, triagem_fim, armazenamento, reserva, separacao, conferencia_expedicao, carregamento, saida_transporte, entrega, devolucao, ajuste_estoque.
  - Gravados de fato: armazenamento (putaway), movimentação manual (armazenamento, transferencia, separacao, saida_transporte, devolucao, ajuste_estoque; `movimentacaoHelpers.ts:4-10`), recebimento/conferência (NÃO VERIFICADO quais).
  - **Sem gravador** (D1): carregamento, conferencia_expedicao, entrega, reserva, triagem_inicio e triagem_fim.
- **`tipo_evento_rastreamento_v2`** (`20260517130725`): recebimento_entrada, triagem_conferencia, armazenamento_pallet, saida_para_gravacao, retorno_da_gravacao, saida_para_manuseio, retorno_do_manuseio, setor_conserto_entrada, setor_conserto_saida, expedicao_saida_conferencia, expedicao_saida_liberado, devolucao_fornecedor, perda_confirmada. **Nenhuma coluna usa este enum.** [PLANEJADO]

### 4.10 Pedido próprio — `order_status`

- Estados: `pendente` → `em_separacao` → `embalagem` → `aguardando_transporte` → `enviado`, mais `cancelado`.
- As transições permitidas ficam no front (`src/lib/schemas/pedidoFormSchema.ts:37-44`, `TRANSICOES_PEDIDO`).
- Mudança: manual em `/pedidos/:id` (`services/orderService.ts:84`).
- **Sem origem no Champions.**

### 4.11 Romaneio e entrega

- **Romaneio** (`status_romaneio`): `rascunho` → `confirmado` → `em_transito` → `entregue` | `parcial`, mais `cancelado`.
  - **Criar** grava `rascunho` (`shippingService.ts:141`).
  - **Confirmar** grava `confirmado` e o responsável (`:209`).
  - **Iniciar Rota** grava `em_transito` e `data_saida` (`Romaneios.tsx:531-536`; `shippingService.ts:223-228`).
  - Entregue/parcial gravam `data_retorno`.
  - **Cancelar** é bloqueado se o romaneio já está entregue ou cancelado (`:249-265`).
  - Quem age: Expedição (op+).
- **Entrega por item** (`status_entrega`): `pendente` → `em_rota` → `entregue` | `recusado` | `parcial` | `reagendado`. A tela só oferece Entregue e Recusado (`RomaneioDetalhesDialog.tsx:142,150`).

### 4.12 Troca e devolução

- **Tipo** (`tipo_registro_td`): troca, devolucao.
- **Status** (`status_registro_td`): `aberto` → `em_analise` → `aprovado` | `recusado` → `em_transito` → `recebido` → `finalizado`. Manual, em `/trocas`.
- **Motivo** (`motivo_td`): defeito, cor_errada, tamanho_errado, quantidade_errada, produto_errado, avaria_transporte, desistencia, outro.

### 4.13 Outros enums e CHECKs

| Entidade | Valores | Fonte |
|---|---|---|
| `serial_numbers.status` | disponivel, reservado, expedido, devolvido, descartado | `20260520120000_create_cadastros_tables.sql:95` |
| `tipo_alerta` | estoque_minimo, estoque_maximo, ponto_pedido, posicao_ociosa, vencimento_proximo, gargalo_triagem, divergencia_inventario, item_sem_movimentacao, webhook, sistema | migrations / types.ts |
| `severidade_alerta` | info, aviso, critico, urgente | migrations / types.ts |
| `status_alerta` | ativo, reconhecido, resolvido, ignorado | migrations / types.ts |
| `pagamentos.status` | pendente, processando, pago, expirado, cancelado, falhou | `20261130140000_UI_pagamentos_registro.sql:21` |
| `metricas_dashboard.tipo` | entrada, saida, triagem | `20260512154028_*.sql:5` |
| `stock_reservations.status` (tabela ausente no banco) | active, confirmed, released, expired | `20240118_stock_reservations.sql:10` |
| `password_reset_requests.status` | pendente, aprovado, rejeitado, expirado | `20251231131407_*.sql:6` |
| AGV (robôs; `agv_devices`, `agv_missions`, edge `agv-dispatch` não publicada) | offline, idle, busy, error, maintenance; queued, dispatched, running, paused, completed, failed, cancelled | `20260723153520_*.sql:10,45` |

---

## 5. Perfis e permissões

- **Papéis** (`app_role`): `operador`, `supervisor`, `admin` (`AGENTS.md`; `user_roles`).
- Nas rotas, o `RoleRoute` aplica (`src/routes/*`):
  - **operador**: telas de execução (recebimento, triagem, estoque, armazenamento, putaway, picking, tarefas, romaneios, kanban, triador, conserto, scanner, etiquetas, seriais, endereçamento);
  - **supervisor**: tudo do operador, mais a conferência de recebimento, posições, inventário, curva ABC, ondas, todas as análises, pedidos, clientes, armazéns, aprovações, transportadoras, previsão e governança;
  - **admin**: tudo, mais `/admin/*` e `/seguranca`.
- **A conferência de recebimento exige supervisor ou admin**: um operador comum não confere a chegada. O Scanner manda o operador sem permissão para `/recebimento` (`Scanner.tsx:92`).
- **Permissões finas** (`permissions`/`role_permissions`, `supabase/migrations/20251231130323_*.sql`):
  - estoque: `estoque.view/edit/transfer/adjust`;
  - recebimento: `recebimento.view/create/conferir`;
  - triagem: `triagem.view/execute/approve`;
  - tarefas: `tarefas.view/create/assign/execute`;
  - expedição: `expedicao.view/create/manage`;
  - relatórios: `relatorios.view/export/kpis`;
  - configuração: `config.view/edit/users/security`;
  - alertas: `alertas.view/manage/resolve`.
  - Uso em todo o front: NÃO VERIFICADO (as rotas usam o papel).
- **Multi-tenant fase 1:** `warehouse_id` em posicoes_estoque, lotes, orders e tarefas, com guarda de tenant/filial no `move_stock` (`supabase/migrations/20261122134000_WMS9_fase2_tenant_isolation.sql`; `20261202130000_SEC_move_stock_*`). Isolamento efetivo em produção: NÃO VERIFICADO.
- **Login:** e-mail/senha, 2FA e passkey WebAuthn (edges `webauthn-*`, chamadas pela UI).
- **Segurança:** SEC-01, senha de produção no histórico git (`AGENTS.md`). O repositório é público.

---

## 6. Integrações

### 6.1 Com o ecossistema Promo

| Sistema | Direção | O que trafega | Meio | Status | Evidência |
|---|---|---|---|---|---|
| **Gestão de Produtos / catálogo mestre** (`doufsxqlfjyuvxuezpln`; Promo Gifts) | ENTRADA | Cadastro de produto (sku, nome, descrição, barcode, unidade, peso, volume, fornecedor); **nunca o estoque** | Edge `produtos-sync` + cron a cada 30 min, até 5.000 SKUs por execução; tabela de controle `produtos_sync_estado`; cartão "Catálogo Mestre" em `/admin/integracoes` | **[REAL]** (20.877 produtos) | `supabase/migrations/20261126130000_CAT_produtos-sync.sql`; `supabase/functions/produtos-sync/index.ts:1-19`; `src/components/integracoes/CatalogoMestreCard.tsx:23` |
| **Promo Champions** (pedido) | ENTRADA prevista: pedido e itens; SAÍDA prevista: status | — | Nenhum código | **[PLANEJADO]**. O Estoki tem pedidos próprios digitados à mão (`orders`) | grep sem ocorrências de "champions" em `src/` e `supabase/`; plano ES-02/ES-13 |
| **Promo Supply / Compras** | ENTRADA prevista: pedido de compra e previsão; SAÍDA prevista: divergência e devolução | — | Nenhum código. `lotes.pedido_compra` e `fornecedor` são texto livre | **[PLANEJADO]** | ES-05; `types.ts` (lotes) |
| **Fast Gravações** | SAÍDA prevista: material triado e liberado para gravação; ENTRADA prevista: retorno gravado e manuseado | — | Só os enums v2 e rótulos | **[PLANEJADO]** | `20260517130725`; `rastreabilidade/constants.ts:38-41`; ES-03, ES-08 |
| **Loggi Flow** | SAÍDA prevista: romaneio abre a coleta; ENTRADA prevista: `coleta.realizada` cria o recebimento | — | Nenhum código. "loggi" só aparece no seed (`supabase/seed.sql:52-53`) e como multiplicador fixo 0,85 em `carrier-quote/index.ts:25-37` | **[PLANEJADO]** | ES-01, ES-17 |
| **Lalamove (sistema/app)** | idem | — | Só o seed e o cliente Bitrix morto (abaixo) | **[PLANEJADO]** | `seed.sql:52-53` |
| **Promo Finance** | SAÍDA prevista: `triagem.ok` libera a 2ª parcela | — | Nenhum código. O Estoki tem `pagamentos`, PIX e boleto próprios (sem uso; 0 linhas) | **[PLANEJADO]** / conflito | ES-08 |
| **Bitrix24** | Leitura prevista do SPA LALAMOVE (1690) e da EXPEDIÇÃO (1502) | `listMotoristas`, `marcarACaminho`, `listRecebimentos` | `src/config/bitrix24-client.ts` (294 linhas). **Nenhum consumidor**: só é reexportado em `src/config/index.ts:47`. As variáveis `VITE_BITRIX24` foram removidas (`src/config/environment.ts:25-26`). O circuito "bitrix24" é declarado sem uso (`circuit-breaker.ts:166-169`) | **[PARCIAL]** (código morto) | arquivos citados |
| **Bling** | — | — | **Zero ocorrências** no repo | **[PLANEJADO]/inexistente** | grep "bling" sem resultado |

### 6.2 Externas

| Serviço | O que faz | Status | Evidência |
|---|---|---|---|
| **NF-e (XML de entrada)** | Parse local do XML na tela → `nfe_documents`, `nfe_items` e lotes. A edge `nfe-import` é chamada pela UI. `nfe-process` grava a NF-e em `pagamentos` (erro de modelagem). Não há consulta à SEFAZ (circuito "sefaz" sem uso) | [PARCIAL] | `ImportarNFDialog.tsx:64-149`; D1 |
| **Correios** | Rastreio (`carrier-track`) ligado à tela. Cotação (`carrier-quote-correios`) sem chamador | [PARCIAL] | `IntegracaoTransportadoras.tsx:104`; D1 |
| **Jadlog** | `carrier-quote-jadlog` sem chamador | [PARCIAL] | edges |
| **Cotação genérica** | `carrier-quote` com multiplicadores fixos por transportadora (inclui loggi 0,85) | [PARCIAL] (não é cotação real) | `carrier-quote/index.ts:25-37` |
| **Resend (e-mail)** | `send-email-alert` / `notification-email`: alerta de divergência ao fornecedor e relatórios agendados | [REAL] (NÃO VERIFICADO se a chave está configurada) | `useDivergencias.ts:165-177` |
| **IA** | Gateway de IA do Lovable (`ai.gateway.lovable.dev`, `ai.lovable.dev`): previsão de demanda, OCR do scanner, assistente. OpenAI (`api.openai.com`) em edges pequenas não chamadas | [REAL] (Lovable) / [PARCIAL] (OpenAI) | `edges.json`; cabeçalhos das edges |
| **Mercado Livre, Amazon, iFood, Rappi, SAP, TOTVS** | Cartões em `/admin/integracoes` com edges `integration-*` | [PARCIAL] (herança do WMS genérico; não fazem parte do negócio) | `pages/admin/IntegrationsPage.tsx` |
| **Stripe, PIX, boleto** | `stripe-webhook`, `pix-generate`, `boleto-generate`, `payment-create` | [PARCIAL] (sem uso; fora do papel) | edges; `pagamentos` com 0 linhas |
| **WhatsApp, SMS, Slack, push** | `send-whatsapp`, `notification-whatsapp`, `send-sms`, `notify-slack`, `send-push`… Não usam a Evolution/Zapp | [PARCIAL] (NÃO VERIFICADO se publicadas e chamadas) | edges |
| **AGV (robôs)** | `agv-dispatch` (não publicada) | [PARCIAL] | `20260723153520` |

---

## 7. Linha do tempo do Estoki no processo da empresa

**Fluxo real da Promo.** O dono e o servidor descrevem: cliente aprova → Financeiro (crédito) → pedido formalizado → Compras + Design fecham a OS → **Logística traz o material → triagem (Estoque) → gravação → manuseio** → faturar + cotar frete → expedição.

A tabela mostra, para cada etapa, o que acontece **hoje no Estoki** e o que diz o desenho dos planos.

| # | Etapa do processo | Gatilho de entrada | Quem executa | O que acontece hoje no Estoki | Desenho dos planos | Saída / próximo |
|---|---|---|---|---|---|---|
| 1 | Material a caminho | Compra feita no Supply ou coleta pela Logística | Compras / Logística | Recebimento manual com status `aguardando`/`em_transito` [PARCIAL] | `coleta.realizada` (Loggi/Lalamove) cria o recebimento sozinho (ES-01) | Chegada na doca |
| 2 | Chegada e NF | Caixas chegam | Recebimento (Estoque) | **Importar NF (XML)** cria um lote por item, com status `recebido` [REAL] | Bitrix V3: SPA1 10 Aguardando → 20 Chegou (< 30 min) | Conferência |
| 3 | Conferência de quantidade e avaria | Lote recebido | Conferente (precisa ser supervisor/admin no app) | Conferência por volume, balança, voz, scan, assinatura → `conferido`/`divergencia` [REAL]. Avaria por volume não é gravada [PARCIAL] | SPA1 30 Conferência (< 1 h) → 40 Divergência (coordenador, < 4 h) → 50 Conf. OK cria a triagem | Triagem ou divergência |
| 3a | Divergência | Qtd ou avaria diferente | Coordenador de estoque / Compras | Lote em `divergencia`; e-mail **manual** ao fornecedor [PARCIAL] | Avisar Supply/Champions (ES-05); OCF (ocorrência ao fornecedor: aberta → comunicada → aceita/contestada → … → fechada) | Compras negocia (fora do Estoki) |
| 4 | Triagem / CQ | Conferência OK | Triador | **Iniciar triagem** (sem lote) → Formulário: amostragem AQL, fotos obrigatórias, aprovado/reprovado; reprovado → conserto [PARCIAL] | Comparar o físico com a **O.S.** por checklist de tamanho, cor e qualidade (planilhas do servidor); até 4 repescagens (ES-06); fila Programada/Urgente/Diária (ES-07); prioridade 1º eventos, 2º prazo curto, 3º restante (conversa de 01/12/2025) | Armazenar até a gravação |
| 4a | Defeito | Triagem reprovada | Triador + coordenador de Compras | Plano de conserto (`recuperacao_materiais`) [REAL]; troca/devolução em `/trocas` [REAL] | Relatório de defeitos por quantidade e tipo, com fotos e vídeo; devolução parcial ou total; local próprio para devolução XBZ e outro para as demais (planilha "Liso – Triagem – Não") | Devolução ao fornecedor (XBZ etc.) |
| 5 | Etiquetar e endereçar | Triagem OK | Estoque | Etiquetas de lote [REAL]; posição/putaway **manual** (tarefa criada à mão) [PARCIAL] | Etiqueta por caixa com resumo da O.S. e "volume 1/3, 2/3…"; endereço como "Porta-Pallet 2, Seção 4, Andar D"; **foto do material armazenado** (padrão de foto); QR por volume `VOL-AAMM-NNNNNN` (plano 21) | Aguardar agendamento da gravação |
| 6 | Saída para gravação (interna) ou gravadora externa | Agendamento / orientação | Estoque → Fast | **Nada** [PLANEJADO] | "Material entregue – Gravação – Foto". Gravação interna: já desembalar e deixar contado. Gravação externa: etiqueta com destinatário "empresa de gravação" e saída pela expedição (planilhas). `triagem.ok` → Fast (ES-08) | Fast Gravações |
| 7 | Retorno gravado e manuseio | Fast conclui | Fast (o manuseio é dele, D32) | **Nada** [PLANEJADO] | ES-03: gravação concluída no Fast volta ao Estoki. Material personalizado (já vem gravado do fornecedor) também passa por conferência contra a O.S. e vai para o manuseio | Pedido completo (ES-13) |
| 8 | Separação e expedição | Pedido completo e faturado (`nf.autorizada`, ES-04) | Expedição | Picking [REAL], romaneio [REAL], entrega sem comprovante [PARCIAL]. Cotação e rastreio próprios [PARCIAL] | Romaneio do Estoki → coleta no Loggi Flow (ES-17); BOX de saída (16 boxes); retirada FOB (ES-20) | Loggi Flow / cliente |
| 9 | Pós-entrega | Devolução ou troca do cliente | Estoque | `/trocas` [REAL] | ES-22/23 devoluções; ES-24 rastreabilidade por volume | Champions (pós-venda) |
| — | Pedido interno de insumos | Pedido de colaborador ou departamento | Estoque | **Nada** | Planilhas "Entrada – Insumos" e "Pedido Interno – Insumos": baixa automática, entrega com assinatura, notificar o solicitante; SPA Bitrix 1686 "REQ Materiais"; doc `REQUISIÇÃO-DE-MATERIAL-DO-ALMOXARIFADO.doc` | — |

---

## 8. Planejado e não feito; lacunas e conflitos

**Lacunas de fluxo** (de D1, de 05/12, e da leitura do código):
1. **Nenhuma integração com Champions, Supply, Fast, Loggi Flow, Lalamove, Finance ou Bling.** O Estoki hoje é uma ilha, ligada só ao catálogo mestre.
2. **Recebimento não nasce da compra:** pedido de compra e fornecedor são texto livre. Falta a chave da OS/pedido do Champions e da compra do Supply.
3. **Triagem não se liga ao lote quando iniciada pela tela** e **não move o fluxo**: o lote não muda de status, não nasce tarefa de armazenagem e não há o evento `triagem.ok` (ES-08).
4. **A triagem não compara com a O.S.**, como faz o processo real. O Estoki não tem a O.S. nem o mockup (que estão no Champions/Promo Design).
5. **Conferência:** não é cega, não grava avaria por volume, não grava `em_conferencia`, não tem cancelamento. O número de volumes é estimado (qtd/100).
6. **Fotos:** a obrigatoriedade só existe no front. Falta a foto do material armazenado e a foto da entrega na gravação, previstas em todas as planilhas de pipeline.
7. **Reserva por pedido:** não existe tabela; `inventory-reserve` não é chamada.
8. **Saída e retorno da gravação e do manuseio:** só existem no enum v2, que não é usado.
9. **Inventário cíclico:** o ciclo não gera as contagens (D1-INV-M3).
10. **Expedição:** entrega sem comprovante (assinatura/foto/GPS); `ShippingPage.tsx:75` marca como entregue sem checar os itens (D1); `create-shipment`/`shipping-label` gravam colunas inexistentes.
11. **Ondas não fecham.** Aprovar movimentação não altera o estoque. `metricas_operacionais` não tem escritor válido.
12. **As 5 edges novas sempre falham** (F670: chave de serviço contra uma RPC que exige `auth.uid()`). 43 tabelas pressupostas pelas edges não existem. 147 edges sem deploy.
13. **O banco não impõe transição de estado** (D1-RN-01).
14. **Kanban `/kanban`** com 4 colunas de status inexistentes.
15. **Hub de Integração `/hub`** é mock (`Hub.tsx:34`).
16. **Amostras** (comerciais): inexistentes.
17. **Pedido interno de insumos/almoxarifado:** inexistente.
18. **Rastreabilidade por volume** (plano 21): o modelo `volumes`, `volume_movimentos`, `volume_custodia`, `volume_fotos`, `ocorrencias_fornecedor`, `ocorrencias_internas`, `quarentena`, `estacoes` e a API `POST /volumes/bipar` para Fast/Loggi **não existem**. Regras: RN-33 bipar sempre; RN-34 reprovação gera OCF + quarentena; RN-35 custódia com foto. Estados do volume: recebido → conferido → em_triagem → aprovado/reprovado → armazenado → separado → em_gravacao → gravado → em_terceiro → em_manuseio → pronto → expedido → entregue/devolvido/perda/avaria.
19. **Refactor pela metade:** `src/pages` × `src/features` (`ESTADO_ATUAL.md`). Pendente a branch `claude/chore-est01-stock-backbone-211120` (PR #138) (`~/projetos/_docs/Estoki_V2/MAPA-INTEGRACAO.md`).
20. **Separação de seed e dado real** nunca foi feita (`inventario/estado/banco.json`).

**Conflitos de responsabilidade** (o código faz o papel de outro sistema):

| Função no Estoki | Dono pelo desenho aprovado |
|---|---|
| Pedidos e clientes próprios (`/pedidos`, `/clientes`, edges `create-sales-order`, `create-customer`, `cancel-order`) | **Champions** / **SINGU** |
| Compras (`create-purchase-order`, `receive-purchase-order`; tabela `purchase_orders` vazia) | **Supply** |
| Pagamentos, PIX, boleto, fatura, Stripe | **Finance** |
| Cotação, etiqueta, coleta e rastreio de transportadora (`carrier-*`, `shipping-*`, `/transportadoras`) | **Loggi Flow** (D5/ES-17 manda desligar a contratação de frete própria) |
| WhatsApp, SMS e notificações próprias | **Zapp Web V2** (Evolution) |
| Marketplaces e ERPs genéricos (ML, Amazon, iFood, Rappi, SAP, TOTVS) | Não fazem parte do negócio (herança do "Elite WMS") |

**Itens do plano E08 sem implementação** (ES-01..ES-35, `claude-planos-08-Estoki_V2.md`):
- ES-01 recebimento por evento de coleta;
- ES-02 pedido e itens do Champions;
- ES-03 retorno da gravação;
- ES-04 `nf.autorizada`;
- ES-05 divergência → Supply/Champions;
- ES-06 CQ com até 4 repescagens;
- ES-07 fila Programada/Urgente/Diária;
- ES-08 `triagem.ok` → Finance/Supply/Fast;
- ES-12 manuseio no Fast;
- ES-13 pedido completo;
- ES-16 fluxo de expedição;
- ES-17 romaneio → Loggi;
- ES-20 retirada FOB;
- ES-21 cancelado;
- ES-22/23 devoluções;
- ES-24 rastreabilidade por volume;
- ES-25 auditoria;
- ES-26 conserto interno (existe em parte);
- ES-27..35 absorver os SPAs Bitrix (ver 9).

Decisões ainda pendentes do dono: segredos entre sistemas, tolerância do CQ e D5. O plano de execução tem 311 etapas (`claude-planos-execucao-E08.md`, 4.702 linhas, **não lido nesta passada**).

**Dependência a resolver:** "CH-45" do plano diz que as telas de estoque e os triggers (`tr_manage_stock` etc.) **saem do Champions** e passam ao Estoki. Hoje o Champions ainda tem estoque próprio (NÃO VERIFICADO neste dossiê; ver o dossiê do Champions).

---

## 9. Equivalente no Bitrix24

O Estoki deve substituir os SPAs/funis abaixo (`claude-planos-08-Estoki_V2.md`, ES-27..35; doc V3 de 01/12/2025):

| SPA / funil Bitrix | entityTypeId / funil | O que é no Estoki |
|---|---|---|
| Estoque \| Entrada | 1478 | `/recebimento` + conferência |
| Recebimento | 2178 | `/recebimento` |
| Triagem | 1482 (funis 458 e 642 = conserto) | `/triagem`, `/setor-conserto` |
| Trocas \| Devoluções XBZ | 1494 | `/trocas` |
| REQ Materiais (requisição interna) | 1686 | **não existe** |
| (sem nome no plano) | 1404 | NÃO VERIFICADO |
| Saída | 1486 | romaneio / expedição |
| Ficha Técnica | 2046 | NÃO VERIFICADO (cadastro do catálogo) |
| Armazenagem \| Estoque | 2186 (funis 1530 entrada / 1562 saída) | `/armazenamento`, `/posicoes`, `/putaway` |
| Conserto Interno | 1744 | `/setor-conserto` |
| Expedição (Entradas-Expedição, Visão 360) | 1502 (stages RECEBIMENTO 474, VISAO_360 1198), 1506, 1510 | `/romaneios` (o cliente Bitrix morto lê o 1502: `src/config/bitrix24-client.ts`) |
| Inventário | 2194 | `/inventario` |
| Box | 2264 | posições tipo `box` |
| Manuseio | 1518 | **sai para o Fast** (D32) |
| Lalamove (AUTOMATICO 730, AGENDAMENTOS 876, MANUAL 1406, HISTORICO 878) | 1690 | não é do Estoki (Loggi/Lalamove) |
| Compras | 1186 | Supply (integração prevista no V3) |

**Desenho Bitrix V3** (01/12/2025, base do enum antigo):
- **SPA1 Recebimento:** 10 Aguardando (Logística) → 20 Chegou (Expedição, < 30 min) → 30 Conferência (Triagem, < 1 h) → 40 Divergência (Coord., < 4 h) → 50 Conf. OK (cria a triagem) → 60 Finalizado → 70 Recusa.
- **SPA2 Triagem:** Aguardando → Em triagem (2–4 h) → Teste → Aprovado → Ressalva → Reprovado → Conserto → Descarte → Finalizado; checklist de 7 itens.
- **SPA3 Localização:** Aguardando → Definido → Armazenado → Confirmado.
- **Fluxo físico:** RECEB → TRIAG → PP → GRAV → PP → PRONTO → BOX → CLIENTE.

---

## 10. Fontes consultadas

**Repositório** `~/projetos/Estoki_V2` (main `9eb729a0`, 06/12/2026):
- Documentos de estado: `AGENTS.md`, `ESTADO_ATUAL.md`, `docs/agentes/regras-dominio.md`, `docs/agentes/mapa-repo.md`, `docs/agentes/deploy.md`, `docs/estado/auditoria-planejado-vs-implementado-261205/D1-modulos-negocio.md`, `docs/history/DOCUMENTACAO_TECNICA_ESTOKI_WMS.md`.
- Inventário e configuração: `inventario/estado/banco.json`, `inventario/estado/edges.json`, `scripts/edge-functions/decisao-edges.json`, `supabase/config.toml`, `supabase/seed.sql`, `vercel.json`.
- Migrations:
  - recebimento e triagem: `20251220114459`, `20251220114813`, `20251220131737`, `20260513191848`, `20260513191947`;
  - tarefas, inventário e rastreio: `20251216155903`, `20251216160741`, `20251216162229`, `20260517130725`;
  - governança e qualidade: `20260317202521`, `20260512184350`, `20260512191837`;
  - cadastros, pagamentos e conserto: `20260520120000`, `20261130130000`, `20261130140000`;
  - estoque, catálogo e tenant: `20261202135000`, `20261202130000`, `20261126130000`, `20261122134000`;
  - permissões e reservas: `20251231130323`, `20240118_stock_reservations`;
  - inventário antigo, AGV e senha: `20240117_inventory_count`, `20260723153520`, `20251231131407`.
- Rotas: `src/App.tsx`, `src/routes/*.tsx`.
- Telas e serviços:
  - recebimento: `src/features/receiving/**` (RecebimentoPage, ConferenciaRecebimento, ImportarNFDialog, FormFields, useRecebimentos);
  - qualidade: `src/features/quality/**` (TriagemPage, FormularioTriagem, amostragemUtils, types);
  - picking: `src/features/picking/services/pickingService.ts`;
  - expedição: `src/features/shipping/services/shippingService.ts`;
  - páginas: `src/pages/{Romaneios,Armazenamento,Scanner,Etiquetas,AjustesEstoque,AprovacaoMovimentacoes,Hub,GestaoTarefas,KanbanPipeline}.tsx`;
  - componentes: `src/components/{kanban,governanca,conferencia,romaneios,movimentacao,rastreabilidade,integracoes}/*`;
  - hooks e serviços: `src/hooks/{useTarefas,useGestaoTarefasPage,usePutaway,useDivergencias}.ts`, `src/services/{orderService,fornecedorScoreService,consertoService}.ts`;
  - configuração e tipos: `src/config/{bitrix24-client,index,environment}.ts`, `src/lib/{circuit-breaker,state-machines}.ts`, `src/lib/schemas/pedidoFormSchema.ts`, `src/integrations/supabase/types.ts`.
- Edge functions: `supabase/functions/*/index.ts` (cabeçalhos das 247; em especial `produtos-sync`, `inventory-reserve`, `carrier-quote`).

**Docs do dono:** `~/projetos/_docs/Estoki_V2/MAPA-INTEGRACAO.md`.

**Acervo de IA:**
- `~/Acervo-IA/sistemas/estoki/LEIAME.md`
- `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`
- `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-08-Estoki_V2.md`
- `.../docs/claude-planos-21-Rastreabilidade_interna_material.md`
- `~/Acervo-IA/projetos-claude/Ti01/BITRIX24 - AUTOMAÇÕES - JOAQUIM/docs/SISTEMA_ESTOQUE_TRIAGEM_DETALHADO_V3_2025-12-01.md`
- Conversa `~/Acervo-IA/conversas/claude/Ti01/2025-12/2025-12-01_mapa-das-instalacoes-da-promo-brindes_7d929d75.md` (processo de triagem e priorização)
- Contexto histórico: `~/Acervo-IA/sistemas/painel-logistico/LEIAME.md` e `~/Acervo-IA/sistemas/sistemas-2025-apps-script/LEIAME.md`
- Buscas: `~/Acervo-IA/ferramentas/buscar` com "estoque", "triagem" e "recebimento"

**Servidor** `\\192.168.1.200\Gestão\40 - SISTEMAS\Estoki\`:
- Acesso por `~/projetos/_tmp/claude/manual/ps/estoki-ls.ps1` (listagem em `estoki-ls.out`) e `estoki-copia.ps1` (cópias em `ps/copias/estoki/`). Não foram abertos `04 - Dados` nem `05 - Credenciais`.
- `LEIA-ME.txt`.
- `01 - Ideias e Requisitos\Departamento - Estoque e Triagem\`: 9 planilhas "Pipeline - Estoque - …" (Entrada Insumos, Liso Devolução XBZ, Liso Triagem Não, Liso Triagem OK, Liso Triagem OK Gravação Externa, Liso Troca XBZ, Pedido Interno Insumos, Personalizado Não, Personalizado OK; ago/2025), `Sistemas - Modelagem - Departamento - Estoque.xlsx` e `- Triagem.xlsx` (benchmark de WMS), `REQUISIÇÃO-DE-MATERIAL-DO-ALMOXARIFADO.doc` (não lido) e imagens (não abertas).
- `01 - Ideias e Requisitos\Funcionalidades\DOCUMENTACAO_TECNICA_ESTOKI_WMS.md`.
- `02 - Planos e Análises\ESTOKI-WMS-ESPECIFICACAO-ULTRA-COMPLETA.md` (mar/2026). Cita uma edge `bitrix24-sync` e um hook `useBitrix24` que **não existem no repo atual**. Também há `Portal_Promo_Doc_BPMN.pdf` (não lido).
- `03 - APIs e Integrações\`: vazio.
- `90 - Código - Versões Antigas\`: `estoki-main`, `Estoki_V2-main`, `compra-vibe-connect-main` (outro app de compras com a mesma documentação do Estoki), "Lovable - Original/ESTOKI - V2". Só listados.
