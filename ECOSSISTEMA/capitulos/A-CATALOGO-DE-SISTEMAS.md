# PARTE 6 — CATÁLOGO DE SISTEMAS

> Manual do Ecossistema Promo Brindes · retrato de **06/12/2026** (versão 1.3; a v1.3 acrescentou em cada ficha o bloco "Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas", as fichas `promo-tarefas` e `promo-acessos` e as fichas curtas dos painéis da VPS e do Apps Script "CRM Vendas").
> Fontes: os dossiês de cada sistema (pasta `sistemas/`) e a validação de 06/12 (relatórios V1 a V6), que conferiu parte
> dos números no código e nos bancos, só leitura. O que ninguém conseguiu provar continua **NÃO VERIFICADO**.

## Como ler

- **Papel (desenho-alvo do dono)** = a decisão do dono de 06/12/2026. Quando o sistema não aparece nessa decisão, a ficha
  usa o papel descrito no dossiê e avisa: "papel segundo o dossiê". No Mapa rápido esses sistemas levam **\***.
- **Critério do dono (06/12/2026):** nenhum sistema está em produção; todos estão em implantação. Cada função ou
  integração é avaliada pelo que está **construído**, com só 5 marcas:
  - **[CONSTRUÍDO]** = existe no código e já foi exercitado (teste, dado de teste ou execução registrada).
  - **[CONSTRUÍDO, SEM TESTE]** = existe no código, nunca exercitado de ponta a ponta.
  - **[PARCIAL]** = parte construída; a ficha diz o que falta.
  - **[A CONSTRUIR]** = só no plano.
  - **[DEFEITO]** = construído, mas o código faz a coisa errada; a ficha diz o quê e onde (arquivo:linha).
  - **NÃO VERIFICADO** = ninguém conseguiu provar.
- Tabela vazia, "0 registros" ou "dados de teste" não são falha: contagens aparecem só como prova de exercício.
- **Fonte**: `(§6.2)` = seção do dossiê do próprio sistema. `arquivo:linha` = arquivo do repositório citado pelo dossiê.
  "Dossiê X §N" = seção de outro dossiê.
- Termos que aparecem muito:
  - **Edge function** = rotina que roda no servidor (Supabase).
  - **Webhook** = aviso automático de um sistema para outro.
  - **Outbox** = fila de saída de eventos.
  - **Cron** = rotina agendada.
  - **RLS** = regra de permissão do banco.
- Quem é quem na empresa (cargos, polos, departamentos): ver `anexos/ORGANOGRAMA.md`.
- **Onde roda cada coisa (plano-D40, 26/11/2026):** código no GitHub (`adm01-debug`), mudança só por PR; tela na **Vercel** (merge na `main` = deploy); banco num **projeto Supabase próprio** por sistema, migrations por GitHub Actions; segredos no ambiente da Vercel e em `supabase secrets`. O Lovable saiu de todos os projetos em 26/11: `*.lovable.app` ou "Lovable Cloud" é versão antiga. A **VPS AtomicaBR** (Portainer) não hospeda sistema do alvo: guarda infraestrutura e legado em uso (n8n, Evolution `wpp2`, Supabase próprio, painéis Financeiro/Compras/Cotações/Fechamento Artes, Metabase, Typebot, MCPs). Cópias do Zapp e do Gifts que rodaram lá (jul/2026) não valem; vale a da Vercel. Na VPS, o repositório `atomica-swarm-infra` é a fonte da verdade: mudança feita no painel precisa virar registro no repositório em até 10 minutos, e a Evolution só muda pelo repositório, senão a próxima atualização desfaz a mudança (`claude-planos-00-README.md:65,72,272`; `PORTAINER/docs/RELATORIO-FINAL-hardening-26072026.md:92-106`; `REPOSITÓRIO - ATOMICABR - GITHUB/PROJETO.md` · COB-C5 C5-IF-01, C5-M-04).
- **Bancos antigos que conectores e documentos ainda citam (não usar; o oficial é o da ficha):** Design `qmwvvvrdufjpgkcorjeb`, Estoki `wrhidiguevvnqywlueps`, Singu `hjhthvzwtvwgdrochcam`, Lux `pesfxhlbsjfmlysdkzhr`, DP `ciziytrrjjotlsjzshnm`, Multiplixe `gyqtndkjvwvtkfeaxtlv`, Supply `trwgmplubeqxrxpncdgf` (vazio). Regra para agentes de IA: conferir qual projeto respondeu contra o identificador do `AGENTS.md`. Em set/2026, nos conectores de Lalamove, Champions e Fuxico, a chave cadastrada como "de serviço" era a pública (memórias Ti01 "MCP - SUPABASE - LOVABLE CLOUD", `PROJETO.md:257-274` · COB-C5 C5-IF-06).

## Mapa rápido (uma linha por sistema)

| Camada | Sistema | Papel em uma linha | Situação hoje (em implantação; o que está construído) |
|---|---|---|---|
| Comercial e Clientes | [Promo Champions V2.1](#promo-champions-v21) | Centro e dono do pedido | Construído e exercitado com dados de teste (957 vendas de teste em 02/12). Crédito: ida exercitada em teste, volta sem teste. Ainda não recebe o orçamento completo do Gifts nem chama o Singu |
| Comercial e Clientes | [Promo Gifts V4](#promo-gifts-v4) | Produtos, gravações e orçamento | Catálogo e gravação construídos (~8,5 mil produtos, ~28,4 mil preços de gravação). Orçamento exercitado (~4 orçamentos, 5 pedidos). Envio ao Champions **[DEFEITO]**: aponta para o banco antigo |
| Comercial e Clientes | [Singu V2](#singu-v2) | Clientes, fornecedores e transportadoras | Cadastro carregado (56.979 empresas ativas; 35.122 clientes com vendedor). A tela de empresas ainda não mostra ao vendedor a própria carteira. Rodízio ligado, à espera das compras do Champions |
| Comercial e Clientes | [Promo Lux V2](#promo-lux-v2) | Acha empresas do perfil ideal (ICP) e cadastra no Singu | Nota ICP, raspagem e enriquecimento construídos; banco em implantação (5 empresas, `docs/estado` 04/12). Raspagem ainda não guarda o resultado; envio ao Singu [A CONSTRUIR] |
| Comunicação | [Zapp Web V2](#zapp-web-v2) | Canal único de conversa (WhatsApp/e-mail) | Construído. Em implantação: a equipe ainda responde pelo celular (06/12: 626 respostas no celular em 7 dias, nenhuma pela tela). Transferir funciona; encerrar existe, sem uso na tela desde 27/09 |
| Comunicação | [Hello V3](#hello-v3) | Central telefônica | Construído; uso NÃO VERIFICADO; as 5 linhas da empresa seguem no Bitrix24 até a portabilidade |
| Comunicação | [Fuxico V2](#fuxico-v2) | Rastreio de e-mail do Gmail → Champions/Supply | Rastreio construído; hoje só entrega ao Bitrix/Slack. Fica no ecossistema: DD-03 (06/12) substitui o plano-D8/FU-01 |
| Comunicação | [Zapp Web V3](#zapp-web-v3) | Linha paralela do Zapp, a aposentar | **Não é a próxima versão:** o V2 é o definitivo (DD-25); do V3 entram no V2 só algumas funções; depois do porte o V3 é arquivado, sem migrar dados. Falta o dono marcar a data do corte (COB-C5 C5-E3-01); último commit 01/12 |
| Comunicação | [Evolution API Stack](#evolution-api-stack) | Servidor de WhatsApp | Em uso hoje por vários sistemas, cada um direto; no alvo só o Zapp fala com ele |
| Operação do Pedido | [Promo Design V2](#promo-design-v2) | Mockup/arte e fechamento de O.S. | O.S. → Fast exercitada (24/11), sem o arquivo. Envio ao Supply desligado de propósito desde 03/12 (PND-10). Artes ainda no Bitrix24 e num app da VPS |
| Operação do Pedido | [Promo Supply V2](#promo-supply-v2)\* | Compras | 284 itens do Champions (24–26/11) parados na triagem porque chegam sem valor nem prazo. Compras ainda opera por WhatsApp e planilha |
| Operação do Pedido | [Fast Gravações V2](#fast-gravações-v2)\* | Gravação e manuseio | Fila/Kanban exercitada (~650 ordens). 93% do banco é log de erro; aviso ao Bitrix falha em silêncio |
| Operação do Pedido | [Estoki V2](#estoki-v2)\* | Recebimento, triagem, estoque, romaneio | Recebe o catálogo do Gifts (20.877 produtos); triagem e romaneio exercitados em pequena escala (37 lotes, 25 romaneios) |
| Operação do Pedido | [Loggi Flow V2](#loggi-flow-v2)\* | Frete: cotação, coleta, despacho, rastreio | Construído; banco em implantação (coletas e entregas de teste apagadas em 05/12); 5 transportadoras cadastradas |
| Operação do Pedido | [Lalamove V2](#lalamove-v2)\* | Corridas urbanas | 50 pedidos de **demonstração** criados de uma vez; nunca operou corrida real ([CONSTRUÍDO, SEM TESTE] com corrida real); a operação segue direto no portal/app da Lalamove; a SPA 1690 do Bitrix + n8n cobre só uma parte pequena (COB-C5 C5-LG-01; correção C9-B-13 (C9, v1.6)) |
| Financeiro | [Promo Finance V2](#promo-finance-v2)\* | Crédito, NF, boleto, cobrança, pagamentos | Crédito exercitado em teste (160 análises de teste, 01–06/12, nenhuma decidida). Emissão de NF desligada na tela. NF e pagamento reais seguem no Painel Financeiro da VPS |
| Financeiro | [Tributus](#tributus)\* | Planejamento tributário | Não é sistema separado: é módulo do Promo Finance V2 |
| Financeiro | [Painel Financeiro da VPS](#painel-financeiro-da-vps) | Onde NF e pagamento reais acontecem hoje | Em uso (n8n + Bling); a ser substituído pelo Promo Finance V2. Sem ficha completa |
| Pessoas e Gestão | [Departamento Pessoal V3](#departamento-pessoal-v3) | Colaboradores e cargos | Construído; 16 colaboradores cadastrados (01/12); departamentos e cargos ainda são de demonstração |
| Pessoas e Gestão | [Visão V2](#visão-v2) | Videomonitoramento com IA | 19 câmeras e 993 alertas após limpeza de dados falsos (PR #268); não lê nenhum sistema |
| Pessoas e Gestão | [Sentinela V2](#sentinela-v2) | Monitoramento dos PCs dos colaboradores | Alertas exercitados até 11/08/2026 (483 WhatsApp, 504 Slack). Cópia de Singu, DP e Gifts entrou em 06/12 (#546), com chave de administrador |
| Pessoas e Gestão | [Task Gifts V2](#task-gifts-v2) | Gamificação dos colaboradores | Construído; ainda sem usuários finais (auditoria 08/2026) |
| Pessoas e Gestão | [Match](#match-ats-de-recrutamento)\* | Recrutamento e seleção | Duplica o recrutamento do DP V3, em outro banco |
| Pessoas e Gestão | [Multiplixe V2](#multiplixe-v2)\* | Treinamento interno | Construído (320+ testes); uso não informado no dossiê |
| Sites para clientes | [Promo Brindes V1](#promo-brindes-v1) | Site público e pedido de orçamento | Pedido de orçamento chega por e-mail; não vira lead no Singu nem no Champions. WhatsApp pronto no código e desligado |
| Sites para clientes | [Brindes Sicoob V2](#brindes-sicoob-v2) | Portal das cooperativas Sicoob | Exercitado com 14 pedidos de teste; faz pedido, aprovação por link, arte, NF e envio por conta própria, sem ponte com o Champions |
| Sites para clientes | [Promo Brindes Premium V1](#promo-brindes-premium-v1) | Vitrine premium | Prévia técnica privada, 8 produtos, não coleta leads |
| Sites para clientes | [promo-site-porto](#promo-site-porto) | Site WordPress, sem git | Papel NÃO VERIFICADO. Sem ficha completa |
| Plataforma e IA | [promo-tarefas](#promo-tarefas-componente-comum-de-tarefas-kanban-calendário-e-robôs) | Componente comum de tarefas, kanban, calendário e robôs (DD-88, DEC-01) | Repositório criado em 06/12 (privado); PRs #1 (RB-001, módulo extraído do Zapp, 91 arquivos de teste), #2 (RB-003, migration-modelo + `tarefas-inbox`/`tarefas-api`), #3 (RB-004, kit de eventos: outbox, despachante assinado, recebedor) e #4 (vendor-sync `--pastas`) mescladas em 06/12; adoção nos sistemas [A CONSTRUIR] |
| Plataforma e IA | [promo-acessos](#promo-acessos-componente-comum-de-acessos-a-construir) | Componente comum de acessos (matriz no DP V3, aplicada em cada sistema) | [A CONSTRUIR] — proposta do anexo de acessos §4.9 |
| Plataforma e IA | [Fator X V2](#fator-x-v2) | Fábrica dos agentes de IA | Construído; nenhuma função de negócio com execução registrada; só o Sales Machine o usa; lê bancos antigos de RH e WhatsApp |
| Plataforma e IA | [Cérebro](#cérebro)\* | Memória das IAs | Não é sistema de negócio |
| Descontinuados ou fora do fluxo | [Sales Machine V1](#sales-machine-v1)\* | Prospecção ativa (motor vai para o Champions, plano-D21) | Ligação com o Lux **[DEFEITO]**: contrato diferente nos dois lados. Porte para o Champions não começou |
| Descontinuados ou fora do fluxo | [Brindes Web V1](#brindes-web-v1-brindeshub)\* | Marketplace de brindes de terceiros | Negócio à parte; 12 produtos cadastrados, pendentes (02/12) |
| Descontinuados ou fora do fluxo | [People Hub V2 e My Place V2](#people-hub-v2-e-my-place-v2)\* | "Absorvidos" pelo DP V3 | Absorvidos só no papel: apps no ar, nenhum código portado ao DP V3 |
| Descontinuados ou fora do fluxo | [Promo Hub](#promo-hub)\* | Nenhum papel ativo | Protótipo com dados aleatórios / monorepo abandonado (dossiê) |
| Descontinuados ou fora do fluxo | [Singu V1](#singu-v1) | Versão antiga do Singu | Destino: arquivar depois de conferir que nada roda nela. Sem ficha completa |
| Descontinuados ou fora do fluxo | [Bitrix24](#bitrix24-a-aposentar) | A aposentar | Leads vivos (~17 por dia útil) e cadastros; cartões de processo eram teste |
| Descontinuados ou fora do fluxo | [Ideias de Novos Sistemas](#ideias-de-novos-sistemas-pasta-do-servidor)\* | Planilha, não é sistema | — |
| Descontinuados ou fora do fluxo | [hermes-promo](#hermes-promo)\* | Bot de infraestrutura | Só identificação (ordem do dono: não trabalhar nele) |

\* Papel tirado do dossiê; o dono ainda não confirmou.

## Conflitos entre dossiês e decisões que dependem do dono

Os dossiês discordam entre si ou contra a decisão de 06/12 nestes pontos. A ficha de cada sistema traz o detalhe.

1. **Fuxico V2 — resolvido pela DD-03:** a decisão de 06/12 o mantém (Gmail → Champions/Supply). DD-03 (06/12)
   substitui plano-D34 (Loggi mestre de transportadoras) e plano-D8/FU-01 (aposentar o Fuxico); o Loggi guarda só os
   dados de API da transportadora, ligados ao cadastro do Singu (validação V3-C-04; V5-45; dossiê Fuxico §8).
2. **Dono das transportadoras — resolvido pela DD-03:** Singu, como dizem a decisão de 06/12 e o documento do
   repositório do Loggi. O plano-D34 (Loggi) foi substituído pela DD-03 (ver item 1; dossiê Loggi §6).
3. **Recrutamento:** existem dois, o Match e o módulo `/recrutamento` do DP V3, em bancos diferentes (dossiê Match §2, §8).
4. **Destino da O.S.:** hoje toda O.S. "Pronta" vira trabalho no Fast. O plano manda gravação terceirizada e produto
   fabricado ao Supply, com aprovação de Compras. O envio Design → Supply está desligado de propósito desde 03/12
   (dossiê Design §6.2). O dossiê do Supply só diz que não se sabe se está ligado. **Choque de decisões:** o Design já
   segue, no código, a regra "O.S. só para o Fast" (PND-10, 03/12: `Promo_Design_V2/docs/pendencias/PND-10-webhooks-erp.md:12-22`),
   enquanto a DD-11 (destino) **continua pendente** — a DEC-05, aprovada pelo dono em 06/12/2026, decidiu só a guarda ("O.S. fechada guardada no Promo
   Design", lida com o destino: gravação interna → Fast; externa e fabricado → Supply — conferir no RB-068). É preciso
   religar o envio ao Supply só para gravação externa e fabricado (validação V2-OP-03) **[A CONSTRUIR]**.
5. **Envio Champions → Supply:** o código existe e a ida foi exercitada: 284 itens chegaram ao Supply entre 24 e 26/11
   e estão parados na triagem. A decisão plano-D12 manda pausar o envio (dossiê Supply §6). **Causa real:** o
   Champions não manda valor nem prazo (`Promo_Champions_V2.1/supabase/migrations/20261128130000_analise_credito_primeira_venda.sql:196-206`),
   embora o Supply já saiba receber valor (`receive-os-sync/mapping.ts:16-23`); os e-mails dos vendedores não batem
   com os usuários do Supply; nada novo chegou desde 26/11 (validação V2-OP-11).
6. **DP V3 → Sentinela:** o dossiê do DP diz "nenhum sistema consome o DP". O do Sentinela mostra uma leitura nova, de
   06/12 (#546), sem agendamento (dossiê Sentinela §6).
7. **Multiplixe × Multiplix:** o dossiê do Singu põe "cadência" no Multiplixe. O Multiplixe só faz treinamento; o disparo
   em massa é o módulo "Multiplix" do Zapp (dossiê Multiplixe §2; Zapp §3.3).
8. **Duas Evolution (WhatsApp):** a instância `wpp2` (VPS AtomicaBR) aparece no Champions, no Singu e no Zapp V3. O Zapp V2
   usa a instância `PRINCIPAL` (Evolution GO, Hostinger), e o Loggi usa uma instância com o mesmo nome. Se são o mesmo
   número: NÃO VERIFICADO (dossiê Zapp §6.4, §10).
9. **Segurança, a tratar com o dono:** os dossiês registram uma senha de produção no histórico público do Estoki
   (SEC-01), uma chave de serviço do My Place que vazou e não teve a troca confirmada, e chave e senha de banco expostas
   num arquivo do Brindes Web V1. Os valores não foram copiados para este manual.
10. **Saldo do fabricado (quando pagar os 50% restantes):** o manual 1.0 dava três momentos (antes da coleta, como no
    Bitrix 2.0; no despacho; depois da triagem). O dono já decidiu: **RN-21** — sinal de no máximo 50%, e o saldo só é
    pago depois que a triagem do Estoki aprova o material (RN-34: pagamento retido enquanto houver ocorrência aberta com
    o fornecedor). A ficha do Estoki e o passo P24 devem seguir a RN-21 (validação V2-OP-08 × V5-04).
11. **Modo fiscal do pedido — decidido (DEC-04, aprovada pelo dono em 06/12/2026; resolve a DD-27):** o vendedor
    escolhe sempre no pedido, campo obrigatório, sem padrão por cliente (RN-18). O modo fiscal padrão no cadastro do
    cliente (Singu) do plano-D16 fica superado (validação V5-14).
12. **Quem decide o vendedor de cada cliente:** hoje três lugares decidem — a carteira do Singu
    (`customers.vendedor_id`), a regra de distribuição do Zapp e o roteamento automático de leads do Champions
    (`/lead-routing`, desde 02/12, PR #878). O dono precisa escolher uma regra só; sugestão: a carteira do Singu manda e
    os outros só leem (validação V1-D-05).
13. **Telas de venda no Singu:** comissão, funil e metas são do Champions, mas o Singu continua ganhando telas de venda
    novas: comissões do vendedor em 02/12 (PR #453) e funil de vendas em 26/11 (PR #378). Sugestão para o dono:
    congelar essas telas no Singu e levar o trabalho ao Champions (validação V1-A-07).

---

## 1. Comercial e Clientes

### Promo Champions V2.1

**Dossiê completo:** [sistemas/Promo_Champions_V2.1.md](../sistemas/Promo_Champions_V2.1.md)

**Papel (desenho-alvo do dono):** centro do ecossistema e dono do pedido. O vendedor envia o orçamento, faz follow-up, registra a aprovação (por e-mail), converte em pedido, acompanha as etapas, faz pós-venda e vê metas e comissão. Os outros sistemas recebem dele e devolvem status.

**O que ele NÃO faz (fronteiras):**
- Cadastro e enriquecimento de empresas e contatos → Singu V2 / Promo Lux V2 (dossiê §2).
- Catálogo, gravações, preço e montagem do orçamento → Promo Gifts V4 (§2).
- Arte, mockup e fechamento de OS → Promo Design V2 (§2).
- Compra → Promo Supply V2; crédito, boleto, NF, cobrança → Promo Finance V2; estoque físico → Estoki V2; frete e entrega → Loggi Flow V2 / Lalamove V2; WhatsApp → Zapp Web V2 (§2).

**Quem usa:** vendedor/closer, SDR (pré-vendas), LDR, gestor comercial, administrador. O Financeiro só indiretamente: a decisão de crédito chega por webhook (rotina que avisa outro sistema) (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://promo-champions-v2-1.vercel.app` (deploy automático no merge) (§1) |
| Repositório | `adm01-debug/Promo_Champions_V2.1` (público); último commit `358f1da28b` em 06/12/2026 (§1) |
| Supabase | `usyxfpqlsspldubptrdl`. O banco antigo `rapjswienfhkobhlamxb` não é mais deste sistema (§1) |
| Departamento dono | Comercial (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Painéis | Painel geral, SDR, Closer, por vendedor, painel montável (§3.1) | [CONSTRUÍDO] |
| Vendas e pipeline | Lista de vendas, Kanban de negócios em 7 colunas, clientes, mapa, agenda, atividades, tarefas (§3.1, §4.3) | [CONSTRUÍDO] (exercitado com dados de teste) |
| Motivo de perda | Ao mover um negócio para "Perdido" no `/pipeline`, pergunta motivo (lista fixa), concorrente e detalhe; grava em `sales.loss_reason` (PR #889, mergeada em 04/12/2026; `src/components/pipeline/MotivoDePerdaDialog.tsx:29-45`) | [PARCIAL] — falta tornar obrigatório (hoje dá para fechar sem responder); o "Rejeitar" do orçamento não pede motivo (validação V1-D-02) |
| Roteamento automático de leads | `/lead-routing`: regras por origem, valor e cargo do contato, 3 estratégias; gatilho `trg_auto_assign_lead_on_sale` em toda venda sem vendedor; ligado em 02/12 (PR #878) | [CONSTRUÍDO, SEM TESTE] — nenhuma regra cadastrada ainda (`Promo_Champions_V2.1/src/routes/AppRoutes.tsx:556`; validação V1-D-05) |
| Orçamentos | Lista, "Novo CPQ" local, Enviar, Aprovar, Rejeitar, PDF, Converter em venda (§3.1, §7) | [CONSTRUÍDO] |
| Pedidos | Acompanhamento Criado → Confirmado → Em preparação → Enviado → Entregue; só "Confirmado" e o crédito são gravados (§4.4). A conversão (`fn_convert_quote_to_sale`) copia de cada item só nome, quantidade e preço: a gravação (técnica, local, cores) se perde (`supabase/migrations/20261208450000_quote_to_sale_audit_failure_visivel.sql:118-139`) | [PARCIAL] — faltam as etapas depois de "Confirmado" e a gravação no item |
| Análise de crédito (1ª venda) | Pedido nasce "aguardando crédito", vai ao Finance e volta aprovado/reprovado (§4.4, §6.2) | Ida [CONSTRUÍDO]: exercitada em teste — 160 análises de teste no Finance (01–06/12), 66 com marca E2E, nenhuma decidida. Volta [CONSTRUÍDO, SEM TESTE]: nenhuma decisão voltou ao Champions (validação V1-D-01, V2-OP-01) |
| Compras (ida ao Supply) | Cada item do pedido liberado vira pedido de compra no Supply (§6.3) | [PARCIAL] — a ida foi exercitada (284 itens, 24–26/11), mas sem valor nem prazo; não há volta (validação V2-OP-11) |
| Primeira peça (regra do dono, 06/12/2026 — DD-39, DD-40) | O vendedor marca no item quando o cliente também aprova a primeira peça (cliente pediu — RN-12; demais casos na DD-40), aprova a primeira peça de toda O.S. e, quando marcado, manda a foto ao cliente e registra a resposta; mostra o status "Primeira peça em aprovação / aprovada / reprovada — nova peça" | [A CONSTRUIR] — nenhuma ocorrência de primeira peça no código do Champions (busca em `main`, 06/12/2026) |
| Designs recebidos | Mostra ao admin as artes vindas do Promo Design (§6.4) | [PARCIAL] |
| Prospecção e cadências | Cadências, follow-up, sequências, e-mail em massa, discador; motor próprio (`auto-enroll-cadence`, `process-cadence-tasks`, `sequence-runner`, `sequence-enroll`, `sequence-record-reply`, `sequence-ab-promote`) (§3.1) | [CONSTRUÍDO, SEM TESTE] — nenhuma cadência cadastrada ainda (auditoria de 29/11; não reconferido no banco). O porte do Sales Machine (plano-D21) não começou (validação V1-D-13, A-15). **[DEFEITO] (C7, v1.5; C7-A-04):** a tela `/automacoes` grava regras em `workflow_rules` que nenhuma rotina lê, e os limites de contato por vendedor (ligações e mensagens por dia, intervalo mínimo) não são lidos pela cadência; o gestor configura e nada acontece (dossiê §8.16) |
| Comissão | Comissão do closer e do SDR quando a venda vira "ganha"; aprovar/pagar (§4.6) | [CONSTRUÍDO] (exercitado: 944 linhas de teste) |
| Metas, ranking e gamificação | Meta mensal, metas de atividade, ranking, "Race Arena", desafios (§3.1) | [CONSTRUÍDO] |
| BI e previsão | Cerca de 40 telas de análise, relatórios e previsão (§3.1) | [CONSTRUÍDO] (exercitado só com dados de teste) |
| Pós-venda (Customer Success) | NPS, saúde do cliente, visão 360, onboarding, alertas de churn (§3.1) | [CONSTRUÍDO] (exercitado só com dados de teste) |
| IA e voz | Assistentes, busca por linguagem natural, coaching, transcrição de ligações; 7 funções chamam a IA direto, 47 contando o módulo comum de IA (§3.2; validação V4-08) | [CONSTRUÍDO, SEM TESTE] (voz: nenhuma gravação ainda) |
| Catálogo, fornecedores e estoque locais | `/produtos` (17 itens), `/fornecedores` (6), `/estoque` (§3.1) | [PARCIAL] (sobrepõe Gifts, Supply, Estoki) |
| Administração e integrações | Conexões, filas de retorno ao Gifts, crédito, entrada de orçamentos, webhooks, auditoria (§3.1) | [CONSTRUÍDO] |
| Metas, ranking e gamificação — complemento (C6-C-04) | As premiações de incentivo usadas de verdade em jul–set/2026 rodam fora dos sistemas. Eram diárias, semanais, um bolão e o campeonato "100 + 100". Um fluxo n8n soma as vendas do dia e avisa pelo bot do Bitrix. Alvo: o Champions apura em desafios e temporadas (`/desafios`, `/competitive-seasons`) **[A CONSTRUIR]**. (fonte: `~/Acervo-IA/conversas/gemini-web/Ti02/2026-07/2026-07-16_dinamica-de-vendas-promo-brindes_be76a0c3.md`; `conversas/gemini/Ti02/2026-08/2026-08-10_const-meta-semana-200000-…_4c8f91655739.md`; `conversas/gemini/Ti02/2026-09/2026-09-28_vamos-ajustar-a-mensagem-…_a29ec60b4310.md` — COB-C6 C6-C-04) | [A CONSTRUIR] |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Orçamento (só cabeçalho) → espelho `quotes_inbound`, que só aparece numa tela de admin (o banco deixa o vendedor ler, mas não há tela para ele) | webhook `receive-quote-sync` (fluxo A) | [DEFEITO] — o Gifts aponta para o banco antigo `rapjswienfhkobhlamxb` (o atual é `usyxfpqlsspldubptrdl`) e manda só o cabeçalho | §6.1; `Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16`; validação V1-D-08 |
| Entra | Promo Gifts V4 | Orçamento com itens → cotação + venda | webhook `receive-quote-webhook` (fluxo C) | [PARCIAL] — a porta está pronta; falta quem envie: o Gifts manda para o fluxo A (`quote_sync_logs` vazio) | §6.1, §8.1 |
| Sai | Promo Gifts V4 | Mudança de status da cotação | fila + cron `notify-v4-quote-status` (5 min) | [PARCIAL] — a fila envia (2 falhas pendentes em 11/2026); o Gifts recusa `approved` quando o orçamento já está `sent` | §6.1; Gifts `fn_apply_crm_callback`, linhas 25-31 |
| Sai | Promo Finance V2 | `credito.solicitado` (pedido da 1ª venda) | outbox (fila de saída) + `credit-dispatch` (1 min) | [CONSTRUÍDO] — exercitado em teste: 160 análises de teste chegaram ao Finance (01–06/12), 66 com marca E2E | §6.2; validação V1-D-01, V2-OP-01 |
| Entra | Promo Finance V2 | `credito.decidido` (limite, parcelas) | webhook `receive-credit-decision` | [CONSTRUÍDO, SEM TESTE] — nenhuma das 160 análises foi decidida, então nenhuma decisão voltou | §6.2; `Promo_Finance_V2/supabase/functions/credito-analise/index.ts:32-33` |
| Sai | Promo Supply V2 | `pedido.criado` por item | outbox + `supply-dispatch` (1 min) | [PARCIAL] — ida exercitada (284 itens, 24–26/11), mas sem valor nem prazo, por isso parados na triagem do Supply; sem retorno | §6.3; `supabase/migrations/20261128130000_analise_credito_primeira_venda.sql:196-206`; validação V2-OP-11 |
| Entra | Promo Design V2 | `design.created/updated` | webhook `receive-design-sync` | [PARCIAL] | §6.4 |
| Sai | Cliente | Proposta: e-mail (Resend) com link do PDF assinado válido por 30 dias; WhatsApp pelo `send-multichannel-message`, com a credencial do vendedor (Twilio, Meta, Evolution ou Z-API), sem passar pelo Zapp | edge function (rotina no servidor) `send-quote-to-client` | [CONSTRUÍDO] e-mail / [CONSTRUÍDO, SEM TESTE] WhatsApp (nenhuma credencial cadastrada ainda); **sem remetente configurado nada sai** (503 `email_provider_not_configured`; pendência do dono DD-126; C7, v1.5) | §6.5, §6.6; `send-quote-to-client/index.ts:143-168,205-248`; validação V1-D-11 |
| Sai | Singu V2 | Pedido emitido (ativa o cliente e zera o relógio do rodízio) | RPC `registrar_pedido_erp` do Singu | [PARCIAL] — a porta está pronta no Singu ([CONSTRUÍDO, SEM TESTE]); o Champions não a chama (nenhuma referência no código) | Singu `supabase/migrations/20260924153509_rodizio_bloco1_erp_contract.sql:1-77`; validação V1-A-01 |
| Sai | Promo Finance V2 | Venda aprovada → título em contas a receber | fila `sales_outbox` + `sales-dispatch` → `receber-venda` do Finance | [A CONSTRUIR] na `main` — em andamento: Champions #1079 (aberta) e, no Finance, a `receber-venda-aprovada` da #750 (aberta) e a `receber-venda` da #776 (aberta) — duas funções para o mesmo evento, escolher uma antes de mesclar; a #770 foi **fechada sem merge** em 06/12 20:10 UTC (`gh pr view` em 06/12); depende de migration no Finance (a coluna `origem` de `contas_receber` ainda não existe) | validação V1-D-04, V2-OP-16 |
| Entra/Sai | Bitrix24 | Empresas ↔ clientes; negócios ↔ vendas | `bitrix24-sync` (o cron horário foi retirado na `main` em 05/12/2026, `supabase/migrations/20261209013000_bitrix24_sai_do_cron.sql`; em produção já era recusado) | [DESLIGADO no agendamento; funções e tabelas mantidas] (C7, v1.5); aplicação em produção NÃO VERIFICADA | §6.7 |
| Entra | Zendesk/Intercom/Freshdesk | Chamados de suporte | `helpdesk-sync` | [PARCIAL] | §6.8 |
| Sai | Zapp Web V2 | Contexto do negócio para a conversa: orçamentos abertos com validade, pedido e etapa com prazo, cadência ativa, crédito e boletos (do Finance), último NPS (`champions.cliente.resumo`, `champions.pedido.status`, `champions.orcamento.status`, `champions.cadencia.passo`, `champions.credito.status`, `champions.posvenda.nps`) | consulta assinada + evento | [A CONSTRUIR] — DD-47; 0 referências entre os dois repositórios. A fila genérica `webhook_outbox` (`deal.*`, `client.created`) pode ser reaproveitada | anexo do Zapp §2, §6; Parte 7 §3 eventos 42–43 |
| De/Para\ / Dado\ / Meio\ / Status) / Sai | Departamento Pessoal V3 | Premiação de incentivo apurada, junto com a comissão | evento `comissao.apurada` | [A CONSTRUIR]: hoje o cálculo é feito no n8n e o aviso sai pelo bot do Bitrix | mesmas fontes — COB-C6 C6-C-04 |

**Situação real hoje:**
- **Em implantação, exercitado com dados de teste.** Em 02/12/2026: 957/957 vendas, 101/101 clientes, 124/124 contas e 574/575 cotações são de teste; a última atividade fora do teste é de 15/08/2026; 385 pedidos vêm do teste automático (§1; `docs/DECISOES_PENDENTES_DO_DONO.md:343-376`).
- Crédito: a ida foi exercitada em teste (160 análises de teste no Finance, 01–06/12, 66 com marca E2E); nenhuma foi decidida, então a volta ao Champions ainda não rodou (validação V1-D-01, V2-OP-01).
- Porte: 186 rotas, 179 edge functions, 767 migrations, 405 tabelas, 32 crons (§1).
- WhatsApp: nenhum vendedor cadastrou credencial ainda (`channel_credentials` vazio); sem credencial, o botão Enviar por WhatsApp avisa "sem credenciais" (§6.5).
- Bitrix24: o agendamento horário foi retirado na `main` em 05/12/2026; sem as credenciais, o CRM não recebia venda nova desde 06/10 (`PENDENCIAS.md` do repositório, 01/12). Funções, tela `/bitrix24` e tabelas ficam até o dono decidir a remoção (§6.7; C7, v1.5, C7-A-02).
- Webhooks genéricos e crons de pós-venda só ganharam produtor/agenda em 12/2026 (§8.13, §8.14).

**Divergências entre o desenho-alvo e o código:**
- O orçamento que o Gifts envia fica só num espelho que aparece numa tela de admin; não vira cotação, venda nem pedido para o vendedor (§6.1, §8.1; validação V1-D-08).
- Tem CPQ e catálogo próprios (`products`, 17 linhas), além de fornecedores e estoque locais: sobrepõe Gifts, Supply e Estoki (§2).
- Tabela `clients` própria; não lê nem escreve no Singu (§6.8; Singu dossiê §6.3). O cliente é casado pelo e-mail e, se não achar, pelo telefone; o id do Singu que vem do Gifts é descartado (`supabase/migrations/20261001190000_dedupe_unique_constraints.sql:140-165`; validação V1-D-09, V4-06).
- WhatsApp sai direto pelo provedor que o vendedor cadastrar (Meta, Evolution, Twilio ou Z-API), pelo `send-multichannel-message`, sem passar pelo Zapp Web V2 (§6.5; `send-multichannel-message/index.ts:128,151`; validação V4-09).
- Ponte com o Bitrix24: agendamento desligado em 05/12/2026, mas funções, tela e tabelas continuam no projeto (§6.7; C7, v1.5).
- **O que sai e o que fica (plano 01, CH-40 a CH-46, 26/11/2026) (C7, v1.5; C7-A-01):** saem do Champions catálogo e preço (→ Gifts), fornecedores, previsão de demanda e inteligência de compras (→ Supply; cadastro de fornecedor no Singu, D34), estoque e os 3 gatilhos de estoque na venda (→ Estoki), ICP, pontuação e fonte de leads, deduplicação e enriquecimento (→ Singu/Lux) e a tela do Bitrix24. **Ficam:** curva ABC de clientes, ranking de produtos mais vendidos, mapa de clientes, territórios, comissão, metas, ranking e gamificação. **Como retirar:** sai do menu, dados só leitura, apagar só após 30 dias sem uso e com OK do dono. **[A CONSTRUIR]** — em 07/12/2026 todas essas telas ainda estão no menu (`sidebarMenuData.ts`).
- A OS vai direto ao Supply; o Design não recebe nada do Champions (§6.3, §6.4).
- Não existe aprovação do cliente por e-mail: aprovar é um clique do vendedor (§6.6). Pontos de partida que já existem: a base de banco no Gifts (`quote_approval_tokens`, sem página pública) e o portal Sicoob, com aprovação por link e assinatura (`Brindes_Sicoob_V2/supabase/functions/quote-approval/index.ts:34-79`) (validação V1-D-03, C-02).
- Na conversão em pedido, a gravação (técnica, local, cores) se perde: só nome, quantidade e preço vão para o item (validação V1-D-10).
- Um terceiro lugar decide o vendedor: o roteamento automático de leads (`/lead-routing`), além da carteira do Singu e da regra do Zapp (ver Conflitos, item 12).
- Três caminhos de aprovação dão três resultados: "Aprovar" deixa a venda "Arquivada" e sem comissão; só "Converter" gera comissão (§4.6, §8.7).
- Dois motores de cadência: o Champions já tem o seu; portar o Sales Machine (plano-D21) significa escolher qual fica e levar ao Champions o que falta (consentimento LGPD, limites diários, aprovação da mensagem da IA) (validação V1-A-15).

**Top lacunas para cumprir o papel:**
1. Definir a porta oficial e fazer o orçamento do Gifts chegar como cotação completa (com itens) para o vendedor (§8.1, §8.2).
2. Criar o retorno de status das etapas (Supply, Design, Fast, Estoki, Finance, Loggi/Lalamove) e as etapas reais no pedido (§8.3). A fila genérica `webhook_outbox` (deal.won, deal.lost, deal.stage_changed) pode servir de modelo (`supabase/migrations/20261208530000_webhook_outbox_generico.sql:1-30`; validação V1-D-14).
3. Mandar a OS ao Design antes da compra quando o material é fabricado (§8.4).
4. Enviar mensagens ao cliente pelo Zapp Web V2, não pela Evolution direta (§8.8); o SMS por Twilio do envio multicanal também sai do Champions (recomendação: SMS pelo Zapp — DD-45; `send-multichannel-message/index.ts:14,74-102`).
10. Publicar o resumo do cliente e os eventos de orçamento, pedido, cadência, crédito e NPS para o Zapp mostrar na conversa (DD-47; anexo do Zapp §6.3 passo 6). O roteamento automático de leads não decide dono de conversa (recomendação Z-D10).
5. Ler clientes do Singu e registrar o pedido lá: a porta `registrar_pedido_erp` já está pronta no Singu; falta o Champions chamá-la a cada pedido (§8.10; Singu dossiê §6; validação V1-A-01).
6. Formalizar o pedido e registrar a aprovação do cliente por e-mail (§8.5), partindo da base do Gifts e da aprovação por link do portal Sicoob.
7. Desligar a sincronização com o Bitrix24 (§8.9).
8. Mandar ao Supply valor, prazo e vendedor cadastrado em cada item; levar a gravação do orçamento para o item do pedido (validação V2-OP-11, V1-D-10).
9. Tornar obrigatório o motivo de perda (já existe, é opcional) (validação V1-D-02).

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Promo Champions V2.1)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e calendário (DD-88), com o componente `promo-tarefas`:** quadro(s) Comercial (Leads, Negócios, Pós-venda). Regras gatilho → tarefa que caem aqui: nº 3, 6, 10, 19, 30 (anexo de tarefas §3). Estado: componente extraído (promo-tarefas PRs #1 a #4 — módulo, migration-modelo, kit de eventos e vendor-sync —, mescladas em 06/12); adoção neste sistema **[A CONSTRUIR]**.
- **Robôs por etapa (anexo de automação §3.1, Promo Champions V2.1):** 21 linhas de robô (11 [A CONSTRUIR], 8 [PARCIAL], 2 [CONSTRUÍDO]); os robôs rodam no motor único do `promo-tarefas` (RB-218/RB-222), com as travas na função que executa.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: admin, manager, salesperson (+ sdr/closer/hybrid); Função de checagem no banco: `has_role`, `get_user_role`, `is_admin_or_manager`, `has_permission(resource, action)`; Confere se está ativo: não (`is_active` só em `salespeople`); Recorte: dono / papel; `teams` existe sem uso; Guarda na tela: `ProtectedRoute`, tela `PermissionMatrix`; Permissões finas: `permissions(resource, action)`; **JSON fonte única + gerador + teste**; Auditoria: **gatilho genérico com mascaramento de dado pessoal**; Papel no cadastro: salesperson.
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 34 como herdeiro principal (10 ativos, 24 desligados, 0 arquivados) e 17 como herdeiro secundário ou canal. Ativos: 12 · Adicionar Dados da Empresa no Negocio [A CONSTRUIR]; 22 · Aprovação de Pedidos - Sync Automático [PARCIAL]; 74 · Buscar Empresa Endereço Entrega Diferente [A CONSTRUIR]; 107 · Classificar Grupo Produto - SPA ITEM NEGOCIO [PARCIAL]; 120 · Criar Abas Mensais - Planilhas Comerciais [A CONSTRUIR]; 147 · Envia Filial para Planejamento LOG [A CONSTRUIR]; 178 · Inserir Vendas no Banco + Update [A CONSTRUIR]; 215 · Orçamento Comercial [PARCIAL]; 248 · Sincronizar Data Limite de Despacho entre SPA [A CONSTRUIR]; 269 · Sync Aprovação → Atualizar Planilhas [PARCIAL]. Desligados/arquivados (pos): 61, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 138, 139, 140, 142, 143, 144, 161, 217, 231, 232, 238, 239, 280.
- **Cartões RB-nnn (19; 15 com DDL):** por onda Onda 1: 1, Onda 2: 7, Onda 3: 3, Onda 5: 5, Onda 7: 1, Onda 8: 2. RB-023 (M); RB-028 (G); RB-042 (P); RB-043 (G); RB-045 (G); RB-046 (G); RB-047 (M); RB-049 (M); RB-053 (G); RB-054 (G); RB-055 (M); RB-140 (M); RB-148 (M); RB-149 (P); RB-151 (M); RB-152 (M); RB-161 (P); RB-193 (P); RB-210 (P).
- **Falhas e lacunas que citam o sistema:** FA-02, FA-12, FA-13, FA-16, FA-18, FA-19, FA-22, FA-28, FA-32, FA-35, FA-41, FA-51 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Orçamento → pedido: a ponte do Gifts aponta para o banco antigo **[DEFEITO]** (`Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:5,15-16`, FA-19); correção na PR Gifts #4529 (aberta em 06/12, CI; substitui a #4523, **fechada** em 06/12 23:23 UTC com o conteúdo nas tags `arquivo/2026-12-06/claude-fix-champions-url-261206-1830` e `arquivo/2026-12-06/pr4523-head-final`). Antes de ligar: o `QUOTE_SYNC_API_KEY` do Gifts tem de ser o mesmo do Champions e o `external_seller_map` (vendedor do Gifts → vendedor do Champions) precisa estar preenchido, senão a venda entra sem vendedor (corpo da #4529).
  - Venda aprovada → Finance: PR Champions #1079 + Finance #776 (abertas em 06/12).
  - Contrato único de integração (CH-11: `integration_outbox` + `integration-inbound`) **não existe**: há filas por destino (`supply_outbox`, `webhook_outbox`, `winloss_webhook_outbox`, `credit-dispatch`) (`supabase/migrations/20261126090000_champions_supply_outbox.sql`; `…20261208530000_webhook_outbox_generico.sql`; FA-18) **[A CONSTRUIR]**.
  - Cliente identificado por e-mail/telefone; o id do Singu é descartado (FA-13) **[DEFEITO]**.


---

### Promo Gifts V4

**Dossiê completo:** [sistemas/Promo_Gifts_V4.md](../sistemas/Promo_Gifts_V4.md)

**Papel (desenho-alvo do dono):** dono dos produtos e de como cada um pode ser personalizado (técnicas, locais e preço de gravação). É onde o vendedor monta e gera o orçamento, que depois segue para o Promo Champions.

**O que ele NÃO faz (fronteiras):**
- Enviar o orçamento ao cliente e fazer follow-up → Promo Champions V2.1 pelo Zapp Web V2 (dossiê §2; plano GI-18/19).
- Pedido, etapas, comissão, metas → Promo Champions V2.1 (§2, §3.9).
- Cadastro de empresas e contatos → Singu V2 (o Gifts só lê) (§2, §6.4).
- Layout oficial e fechamento de OS → Promo Design V2 (o mockup do Gifts é rascunho) (§2).
- Compra, gravação, logística, financeiro e NF → Supply, Fast, Estoki, Loggi/Lalamove, Finance (§2).

**Quem usa:** vendedor (carrinho e orçamento), supervisor (aprova desconto acima da alçada), time de Produtos (cadastro e gravação), admin e dev (§1, §5). Só os papéis supervisor, manager ou admin aprovam desconto; o papel 'coordenador' não pode (`can_approve_discount`; validação V1-D-06). Para o Coordenador de Vendas aprovar, ele precisa receber o papel supervisor no Gifts.

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://www.promogifts.com.br` aparece no sitemap; NÃO VERIFICADO se é o app interno ou o site (§1) |
| Repositório | `adm01-debug/Promo_Gifts_V4` (público); último commit `801aba11a` em 06/12/2026 (§1) |
| Supabase | `doufsxqlfjyuvxuezpln`; lê clientes do banco do Singu `pgxfvjmuubtbowutlide` (§1) |
| Departamento dono | Comercial (orçamento) e Produtos/Compras (catálogo e gravação); dono formal NÃO VERIFICADO (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Catálogo | Vitrine, filtros, ficha do produto, novidades, favoritos, comparar, busca por foto (§3.1) | [CONSTRUÍDO] |
| Entrada de fornecedores | XBZ, Só Marcas [CONSTRUÍDO]; Spot/Stricker com estoque parado; Asia Import parcial; via n8n + SQL + cron (§3.2) | [CONSTRUÍDO] / [PARCIAL] |
| Cadastros (admin) | Produtos, fornecedores, caixas, categorias, personalização, embalagens, validade de preço (§3.3) | [CONSTRUÍDO] |
| Gravação: técnicas e preço | 17 técnicas (1 desligada) na tabela usada no cálculo (a outra tabela, `personalization_techniques`, tem cerca de 10), ~90 tabelas de preço, faixas, cálculo (produto + gravação) × markup (§3.4; números do retrato automático de 06/12, branch `contexto`, não de consulta direta — validação V1-D-12) | [CONSTRUÍDO]; regras R8–R10 [A CONSTRUIR] |
| Ficha técnica Produto × Técnica (FTPT) | Parte de produção de cada produto × técnica (tinta, demãos, tela, cura, laser, gabarito, tempo, perda esperada), com versões; editada só pelo papel "Líder técnico" do Fast. Regra do dono, 06/12/2026 (anexo FICHA-TECNICA-DESIGN-FAST §2, §7). Base que já existe: `product_group_location_techniques` e `product_component_location_techniques` (produto × local × técnica, nº máximo de cores) [CONSTRUÍDO] | [A CONSTRUIR] — nenhum campo de produção no Gifts |
| Carrinho do vendedor | Vários carrinhos, converte em orçamento (§3.5) | [CONSTRUÍDO] |
| Orçamento e proposta | Monta itens, gravação por item, frete CIF/FOB, desconto, markup de negociação, PDF, versões, kanban (§3.6) | [CONSTRUÍDO] (exercitado: ~4 orçamentos com 10 itens, 5 pedidos) |
| Aprovação do cliente por link | Tabela `quote_approval_tokens` (guarda quando o cliente abriu o link) e funções `get_quote_token_public` e `submit_quote_response` (aprovar/recusar) | [PARCIAL] — falta a página pública; o acesso anônimo às funções foi revogado em 02/12 (`supabase/migrations/20261202160200_revoke_anon_execute_submit_quote_response.sql:1-28`; validação V1-D-03) |
| Aprovação de desconto | Alçada por vendedor (padrão 5%/10%); acima dela, aprovam só os papéis supervisor, manager ou admin — o papel 'coordenador' não pode (`can_approve_discount`) (§3.6, §4.2; validação V1-D-06) | [CONSTRUÍDO, SEM TESTE] (nenhum pedido de aprovação ainda: `discount_approval_requests` vazio no retrato de 06/12) |
| Lembrete de follow-up | Avisa o vendedor de orçamento parado há 2+ dias (§3.6) | [CONSTRUÍDO] (sobrepõe o Champions) |
| Simuladores | Preço [CONSTRUÍDO]; frete calcula caixas mas não cota transportadora [PARCIAL] (§3.7) | [CONSTRUÍDO] / [PARCIAL] |
| Mockup e Magic Up | Mockup rascunho (1 linha gerada) e imagens publicitárias com IA (§3.7) | [CONSTRUÍDO] técnico |
| Revista digital | Catálogos digitais com link público (~2,3 mil) (§3.7) | [CONSTRUÍDO] |
| Clientes | Leitura do Singu, com escopo por vendedor (§3.8) | [CONSTRUÍDO] |
| BI e IA | Painéis, inteligência comercial, assistentes de IA; 7 funções chamam a IA direto, 17 contando o módulo comum (§3.8; validação V4-08) | [CONSTRUÍDO] |
| Pedido, comissão, metas (restos) | Telas descontinuadas; `orders` com 5 linhas sem tela (§3.9) | [PARCIAL] |
| Administração e segurança | Usuários, papéis, conexões, auditoria, reprocessar retornos do Champions (§3.10) | [CONSTRUÍDO] |
| Acesso por agentes de IA (MCP) | `mcp-server` expõe orçamentos e pedidos (§3.11) | [CONSTRUÍDO] técnico |
| Complemento (v1.2) (C1-C-11) | Coleções por nicho mapeadas pelo dono: cooperativas de crédito (Sicoob, Sicredi), onboarding de colaboradores, kits gourmet, kits premium, ecológicos, agro, aromatizadores, RH e kit de entrega de chaves para construtoras. Se o Gifts já tem essas coleções: NÃO VERIFICADO. (fonte: servidor `40 - SISTEMAS\Visão\Gestão\Concorrentes\00 - Modelagem - Concorrentes - Produtos - Nichos\` (nº 019–027) · COB-C1 C1-C-11) | NÃO VERIFICADO |
| Histórico de estoque e preço no fornecedor | leitura a cada 15 min (7h–19h), retrato guardado 14 dias e resumo diário; velocidade de venda 7/30/90 dias, dias até a ruptura, curva ABC e sinais "hot", "risco de ruptura" (< 7 dias), "parado" e "oportunidade de negociação" (fonte: repo `Promo_Gifts_V4/supabase/migrations/20260327193336_create_stock_snapshots_and_daily_summary.sql` … `20260329171833_create_fn_product_market_intelligence.sql`, `20260622111500_supplier_reliability_pipeline_v1.sql`; servidor `…\Promo Gifts\02 - Planos e Análises\Módulo - Acompanhamento Estoque e Preço - Fornecedor\modulo_historico_estoque.md`; COB-C3 C3-E-06) | [CONSTRUÍDO] (migrations no repositório; documento de 27/03/2026; uso atual NÃO VERIFICADO). Alertas para Compras (diário dos "hot", urgente < 3 dias, ABC semanal, lista mensal de negociação): [A CONSTRUIR]. |
| Preço defasado | item cujo preço não foi conferido com o fornecedor há mais de 60 dias (prazo ajustável em `/admin/validade-precos`) mostra selo e trava o orçamento até o vendedor clicar "Confirmar com fornecedor"; estoque baixo = 10 unidades ou menos (Asia Import: 50) (fonte: repo `Promo_Gifts_V4/src/utils/price-freshness.ts:25` (60 dias), `src/lib/catalog-stock-status.ts:27` (10 unidades), `src/hooks/quotes/stale-price-guard.ts:20-43` (trava); o "Asia Import: 50" só está no documento do servidor; servidor `…\Promo Gifts\01 - Ideias e Requisitos\Badges - Etiquetas - Produtos\badge-system-docs.md`; COB-C3 C3-E-11) | [CONSTRUÍDO, SEM TESTE]. |
| Complemento (v1.2) (C3-E-01) | Regra de preço por cor que o motor de preço precisa aplicar: 2ª cor +0,80 (total ×1,80), 3ª +0,75 (×2,55), 4 cores ×3,20, ou o desconto próprio da tabela (tampografia de caneta −10%/−15%); setup e faturamento mínimo também ×nº de cores quando a técnica cobra por cor; nenhuma gravação abaixo de R$ 1,50 por peça; fotolito A3 +R$ 50 por cor; silk 360° = preço do lado ×1,5, só 1 cor; o setup é custo e leva o mesmo markup. Os campos existem (desconto 2ª/3ª/4ª cor, `preco_minimo_unitario`); se o cálculo segue a regra: NÃO VERIFICADO. (fonte: servidor `…\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\DOC_REFERENCIA_TECNICAS_SQUEEZE_METAL_COMPLETA.md`, `…\Sacochilas\CONSOLIDADO_GRAVACAO_SACOCHILA.md`, `…\Caneta - Plástica\RAIOX_CANETA_PLASTICA_BD_20260325.xlsx`; dossiê Gifts §3.4; COB-C3 C3-E-01) | NÃO VERIFICADO |
| Complemento (v1.2) (C3-E-02) | Cada local de gravação recebe uma única técnica; o produto pode ter vários locais e o preço é a soma deles, cada técnica com o próprio faturamento mínimo, sem desconto por combinar. Sublimação não combina com outra técnica na mesma peça e só vai em tecido sublimático. (fonte: servidor `…\Squeeze - Garrafas - Metal\BRIEFING_LOVABLE_AGRUPAMENTO_AREAS.md.pdf`; `…\Sacochilas\CONSOLIDADO_GRAVACAO_SACOCHILA.md`; COB-C3 C3-E-02) | — |
| Complemento (v1.2) (C3-E-09) | Cada produto guarda a regra de compra do fornecedor: mínimo, múltiplo de venda, prazo de fabricação/liberação e reposição prevista por cor. Produto de revenda da XBZ entra como Categoria "Revenda", Grupo de produção "Pronta entrega – liso", Origem "Importado"; SPOT traz preço de compra em 5 faixas (1/25/50/100/250); Asia Import tem preço por cor. Se o cadastro já guarda tudo isso: NÃO VERIFICADO. (fonte: servidor `…\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\API - Xbz\API - XBZ - Luis - Automação.xlsx`, `…\API - Spot\API - Spot - Luis - Automação.xlsx`, `…\API - Asia Import\API - Asia Import - Luis - Automação.xlsx`; COB-C3 C3-E-09) | NÃO VERIFICADO |
| Cadastro mínimo do produto XBZ (C10-5-05) | Tabela da tarefa de catálogo de 07/11/2025 com os campos XBZ de cada produto e o grau de importância. **Crítico:** o código XBZ (SKU, `XBZ_CODIGO`) — sem ele a compra pela API não sai. **Importantes:** URL da imagem, disponível (filtro de ativo), quantidade mínima (validação), preço unitário (orçamento), data, status e hash da última sincronia (detectar mudança). **Complementares:** ID XBZ (chave única), código composto (variações), descrição, link do site, data do preço e data de cadastro. O Gifts marca como "incompleto para compra" o produto XBZ sem código (ligação com P22). (fonte: servidor `…\Promo Gifts\02 - Planos e Análises\000 - Tarefas - [colaborador]\WhatsApp Image 2025-11-07 at 11.14.34.jpeg`) (C10, v1.7) |
| Complemento (v1.2) (C3-E-10) | Regras de cadastro que afetam a venda: todo produto tem pedido mínimo de venda (o maior entre o mínimo do fornecedor e o mínimo viável para gravar e faturar) e o orçamento não aceita menos; produto inativo exige motivo; selo "Lançamento" expira em 30 dias; promoção sempre tem data de fim (restrição `chk_on_sale_requires_expires` no banco); até 5 fornecedores por produto (principal + 4); datas comemorativas ligadas por cor, com campanha 30 dias antes. O cadastro indica por qual CNPJ (polo GO ou SP) se compra — confirmar com o dono. Fora a restrição da promoção, as demais regras no código: NÃO VERIFICADO. (fonte: servidor `…\000 - Tarefas - Luis\Cadastro - Produtos - Geral.xlsx`, `…\Campos - Produtos - Luis.xlsx`, `…\Badges - Etiquetas - Produtos\badge-system-docs.md`, `…\Funcionalidades\LEVANTAMENTO_EXAUSTIVO_DATAS_COMEMORATIVAS_COMPLETO.md`; COB-C3 C3-E-10) | NÃO VERIFICADO |
| Complemento (v1.2) (C6-D-08 (só a parte do Gifts)) | Cada vendedor vê só os próprios orçamentos; coordenação e diretoria veem todos (regra da Onda 18 do deploy oficial). Se o código já aplica a regra: NÃO VERIFICADO. (fonte: `~/Acervo-IA/memorias-claude/Adm01/projects/DEPLOY OFICIAL - PROMO GIFTS/overview.md` — COB-C6 C6-D-08) | NÃO VERIFICADO |
| Produto com reincidência | 3 ocorrências com o fornecedor (OCF) do mesmo produto em 90 dias marcam o produto no catálogo como "fornecedor com reincidência", visível para comprador e vendedor (fonte: ~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-execucao-E04.md:3280 · COB-C5 C5-E1-11) | [A CONSTRUIR] (plano GI-33) |
| Gravação: técnicas e preço — complemento (C5-GS-02) | Regras das tabelas de gravação aprovadas em fev/2026: piso de **R$ 1,50 por unidade**; desconto por cor a mais depende da tabela (serigrafia em metal: 2ª cor −20%, 3ª −25%; UV digital em plástico: 2ª −10%, 3ª −15%, e preço = metal −20%); na serigrafia o setup é **por cor** e recebe o mesmo markup; o markup entra na hora do orçamento e nunca é gravado no custo; o setup de cada tabela é definido à mão por quem aprova as tabelas (hoje, o dono). Se o código aplica tudo isso: NÃO VERIFICADO. (fonte: ~/Acervo-IA/projetos-claude/Ti01/GIFT STORE/docs/DOC_REFERENCIA_TECNICAS_SQUEEZE_METAL_COMPLETA.md:460-530; GIFT STORE/PROJETO.md:38; GIFT STORE/docs/DOC_AJUSTES_PRECIFICACAO_GRAVACAO_METAL_20260209.md:62-75, :326, :330 · COB-C5 C5-GS-02) | NÃO VERIFICADO |
| Configuração por categoria | cada categoria tem mínimo de venda (ex.: canetas premium, sacochilas e cadernetas 50; blocos 100), técnica padrão, áreas de gravação e público sugerido; o orçamento usa o **maior** entre o mínimo da categoria e o da técnica (R8d); configurada categoria por categoria e aprovada pelo dono (fonte: ~/Acervo-IA/projetos-claude/Ti01/GIFT STORE/docs/SESSAO_2026-01-23_CONFIG_CATEGORIAS.md:44-51, :62-72; …/SESSAO_2026-01-24_ANALISE_ESCRITORIO.md:195 · COB-C5 C5-GS-07) | NÃO VERIFICADO no código (sessões de jan/2026) |
| Datas comemorativas | dono do calendário; produto entra na data pela cor da variante; exclusão com motivo; campanha 30 dias antes; sites e Marketing só leem (fonte: ~/Acervo-IA/projetos-claude/Ti01/GIFT STORE/docs/LEVANTAMENTO_EXAUSTIVO_DATAS_COMEMORATIVAS_COMPLETO.md:41-75 · COB-C5 C5-GS-06) | [PARCIAL] — a edge `commemorative-dates` existe; as regras de elegibilidade no código: NÃO VERIFICADO; Promo Brindes V1 e Brindes Sicoob V2 ainda têm cópia própria |
| Cadastros (admin) — complemento (C5-GS-10) | Quando o fornecedor não informa a embalagem, o Gifts marca "não informado", nunca "com caixa"; o produto entra na lista de cadastro incompleto e o vendedor confirma com o fornecedor antes de prometer caixa. Produto que vem só com saquinho plástico mostra as embalagens opcionais e o preço delas. A XBZ não informa embalagem. Se o código já faz isso: NÃO VERIFICADO. (fonte: ~/Acervo-IA/projetos-claude/Ti01/GIFT STORE/docs/DOC_CLASSIFICACAO_UNIVERSAL_EMBALAGEM.md:47-53, :276-305 · COB-C5 C5-GS-10) | NÃO VERIFICADO |
| Conteúdo do produto | descrição comercial gerada por IA a partir da ficha do fornecedor (característica → vantagem → benefício; edge `generate-ai-description`) e revisada por quem cuida do catálogo; depois de revisada vale a da Promo (R3b); cada produto tem **uma** categoria principal (vinda do fornecedor) e extras postas à mão; perguntas frequentes por produto, por categoria ou para o catálogo todo. Pela DD-03 a IA deve passar pelo Fator X (fonte: ~/Acervo-IA/projetos-claude/Ti01/GIFT STORE/docs/FERRAMENTAS_VENDAS_COPYWRITING.md:2-19; …/DOC_product_category_assignments_MAPEADO_SPOT.md:215-240; …/DOC_product_faqs_MAPEADO_SPOT.md:620-645 · COB-C5 C5-GS-12) | NÃO VERIFICADO no código (documentos de fev/2026) |
| Vitrine por cor do cliente | produto com variante na cor da marca de um cliente (ex.: cooperativas em verde) aparece sozinho na vitrine daquele cliente (portal Sicoob, filtro no orçamento), sem vínculo manual; a cor da marca vem do cadastro do cliente no Singu (Parte 2.1) (fonte: ~/Acervo-IA/projetos-claude/Ti01/GIFT STORE/docs/DOC_SISTEMA_AUTO_LINK_COR_CATEGORIA.md:1-30 · COB-C5 C5-GS-13) | NÃO VERIFICADO no código: o documento de 31/01/2026 descreve o gatilho `trg_auto_link_variant_color` (verde → categorias SICOOB, SICREDI, UNIMED, tabela `category_colors`) |
| Regras de cadastro (C5-CT-06, C5-ME-02) | **Padrões de cadastro decididos pelo dono em 22/03/2026 (confirmar se continuam valendo):** país de origem é decisão de negócio, padrão "China"; marca Stricker sempre "Spot \ / Stricker", sem submarcas; Só Marcas tratada como importada; IPI 0% para nacional e 0% padrão para importado sem NF-e do fornecedor (correção C9-A-05: o padrão só vale quando o fornecedor não informa o IPI; a Só Marcas informa o IPI de cada produto, de 0% a 20%, e o custo usa o dela — ver P07 (C9, v1.6)) (CST/CFOP/ICMS/PIS/COFINS de XBZ e 88 Brindes vêm da NF-e de compra; regra de imposto no Finance); correção em massa só depois de "APROVADO". Pendências: 124 variantes esperando decisão de cor; 112 registros marcados como apagados sumiram do banco sem causa achada. (fonte: `PADRONIZAÇÃO - BANCO DE DADOS - PRODUTOS/PROJETO.md:23-27,51,71,78` e `overview.md:23-25`; `HIGIENIZAÇÃO BANCO DE DADOS - PRODUTOS/PROJETO.md:38,46,56` e `technical-principles.md:12` — COB-C5 C5-CT-06, C5-ME-02) | — |
| Regras de cadastro (C5-ME-01) | Produto que o fornecedor deixou de vender fica no catálogo com estoque zero (`is_stockout`), para guardar histórico de orçamentos e a página do site. Não confundir com o "Stockout" da SPOT (item sem reposição) nem com a "ponta de estoque" da XBZ, que são estoque não firme do fornecedor — ver P07, C9-A-02 (C9, v1.6). Exclusão física proibida. Desativar só por pedido autorizado (`product_deactivation_requests`; o banco bloqueia a desativação direta). (fonte: `GIFT STORE/rules-and-learnings.md:10`; `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/ways-of-working.md:24` e `PROJETO.md:117` — COB-C5 C5-ME-01) | — |
| Importação do fornecedor: padrão Promo (C5-CT-07) | NCM no formato `XXXX.XX.XX`; cor do fornecedor ligada à paleta Promo (`color_equivalences`: exata, próxima, aproximada); categoria ligada à categoria Promo; foto sempre copiada para o CDN da Promo; embalagem vira variante (Só Marcas `-900`/`-BCO`/`-EPP`); conjunto vira kit com componentes (18 SKUs ainda marcados como produto simples); área de gravação nunca maior que a peça. Aplicação em todos os fornecedores: NÃO VERIFICADO. (fonte: `ANALISE IMPORTAÇÃO - ASIA IMPORT/docs/RELATORIO_FINAL_COMPLETO_ASIA_IMPORT.md:20,32,36,50-51`; `ANALISE IMPORTAÇÃO - SÓ MARCAS/docs/PLANO_IMPORTACAO_SO_MARCAS_v2.md:277-279`; `PADRONIZAÇÃO - ÁREAS GRAVAÇÃO + TÉCNICAS - PRODUTOS - SUPABASE/PROJETO.md:25,38` — COB-C5 C5-CT-07) | NÃO VERIFICADO |
| Similares e estoque do fornecedor (C5-ME-03) | Se o produto estiver sem estoque no fornecedor, o Gifts mostra **similares de outros fornecedores** (69 grupos, ~35% do catálogo) com preço e estoque. O Gifts acompanha o estoque dos fornecedores (a cada 15 min, 7h–19h): queda rápida avisa Compras de risco de falta; produto parado vira oportunidade de negociar. Estado no código: NÃO VERIFICADO. (fonte: `GIFT STORE/overview.md:10,25`; `MÓDULO ESTOQUE - FORNECEDORES/overview.md:8,11,19-20` — COB-C5 C5-ME-03) | NÃO VERIFICADO |
| 88 Brindes — complemento (C5-CT-11, C5-ME-04) | **Fornecedores do catálogo (dez/2026):** Stricker/SPOT, XBZ, Asia Import e Só Marcas com carga automática. 88 Brindes (GO, sem API): ~40 itens carregados à mão, sem rotina ativa, fora do escopo pelo README de 26/11. União Import Brindes: só raspagem do site (245 produtos sem preço, estoque nem dado fiscal), não entra assim. Se entram como fornecedores de cotação manual ou com carga própria: decisão pendente — ver Parte 10.2. (fonte: `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/FONTES_DE_INFORMACAO_PROMO_BRINDES.md` §1, §6; `PONTUAL - UNIÃO BRINDES - RASPAGEM SITE/docs/uniao_import_COMPLETO.json`; `GIFT STORE/overview.md:18,35` — COB-C5 C5-CT-11, C5-ME-04) | — |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Promo Champions V2.1 | `quote.sent` (só cabeçalho e total) | botão → edge `quote-sync-promo-champions` | [DEFEITO] — aponta para o banco antigo `rapjswienfhkobhlamxb` (o Champions atual é `usyxfpqlsspldubptrdl`) e manda só o cabeçalho | §6.1; `Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16` |
| Sai | Promo Champions V2.1 | `quote.<status>` a cada mudança | trigger do banco + `net.http_post` para URL no Vault | NÃO VERIFICADO (URL no Vault) | §6.1 |
| Entra | Promo Champions V2.1 | approved, rejected, order_created, sent_to_client, expired | edge `receive-crm-callback` | [PARCIAL] — a porta recebe, mas recusa `approved` quando o orçamento já está `sent` (só aceita a partir de `draft`) | §6.2; `docs/contexto/supabase/functions/public/fn_apply_crm_callback__871c8be4c18af68b.sql:25-31` (branch `contexto`) |
| Entra | Singu V2 | Empresas, contatos, telefones, e-mails, fornecedores, transportadoras | leitura direta do banco (`crm-db-bridge`) | [CONSTRUÍDO] leitura. **Risco:** a mesma ponte guarda a chave de administrador do Singu (`EXTERNAL_CRM_SERVICE_ROLE_KEY`) e permite gravar, alterar e apagar em 9 tabelas do Singu (admin, supervisor e gerente, com MFA); nenhuma tela do Gifts usa essa escrita hoje | §6.4; `supabase/functions/crm-db-bridge/index.ts:40,109,936`; `crm-db-bridge/query-policy.ts:1-11`; validação V1-D-07, V4-02 |
| Entra | XBZ, Spot/Stricker, Só Marcas, Asia Import | Catálogo, estoque, imagens | n8n + funções SQL + cron | [CONSTRUÍDO] / Spot [PARCIAL] | §3.2, §6.5 |
| Entra | Promo Lux V2 | Produto raspado do site de fornecedor (o Lux só descobre; o fornecedor vai ao Singu, DD-46) | — | [A CONSTRUIR], sem código | COB-C4 L03 |
| Sai | Promo Brindes V1 | Catálogo (sem preço) | leitura direta das views públicas | [CONSTRUÍDO] | §7.2; Promo_Brindes_V1 dossiê §6 |
| Sai | Bitrix24 | Negócio + link do PDF | n8n (`sync-quote-bitrix`) | [CONSTRUÍDO] (legado) | §6.3 |
| Sai | Supply, Design, Fast | Cadastro de produto e gravação (`produto.*`, `gravacao.*`) | API assinada | [A CONSTRUIR] (plano-D34) | §7.6 |
| Sai | Promo Design V2, Fast Gravações V2 | `ftpt.validada` / `ftpt.versionada` (ficha técnica do produto × técnica) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Entra | Fast Gravações V2 | `ftpt.ajuste_proposto` (o lote mostrou que a ficha precisa mudar; o líder técnico aprova e nasce nova versão) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Sai | Cliente | Texto da proposta | link `wa.me` aberto à mão + PDF baixado | [CONSTRUÍDO] (manual) | §6.6 |

**Situação real hoje:**
- Usado sobretudo como catálogo e motor de gravação: ~8,5 mil produtos, 26,7 mil variantes, 28,4 mil preços de personalização (§2; `ctx:stats.md`).
- Orçamento exercitado em pequena escala: ~4 orçamentos com 10 itens e 5 pedidos; a gravação por item (`quote_item_personalizations`) ainda não tem linhas (§2, §3.6; retrato de 06/12, branch `contexto`).
- Banco: 441 tabelas, 149 crons, 5,5 GB. Código: 3.147 migrations, 112 edge functions, 89 workflows de CI (§1).
- Spot/Stricker sem atualização desde 22/06/2026 (§3.2, regra R4c).
- Deploy na Vercel no merge; último commit 06/12/2026 (§1).

**Divergências entre o desenho-alvo e o código:**
- O envio ao Champions vai para o banco antigo e leva só o cabeçalho: sem itens, gravação, cores nem arquivos (§6.1, §8.0–1).
- A volta do Champions é recusada pelo código: `approved` só é aceito a partir de `draft`, mas o envio já grava `sent` (§6.2; `fn_apply_crm_callback`, linhas 25-31, no retrato do código de produção).
- Dois canais de envio paralelos (botão e trigger), com segredos diferentes e risco de duplicidade (§8.3).
- Ainda escreve no Bitrix24 via n8n (§6.3).
- Guarda a chave de administrador do Singu e tem ponte que pode gravar e apagar no cadastro mestre do Singu, contra a regra do dono (só o dono grava) (validação V1-D-07, V4-02).
- Mantém lembrete de follow-up próprio e restos de pedido/metas/comissão, que são do Champions (§3.6, §3.9, §8.5).
- Supply, Design e Fast ainda não consomem o cadastro de produto e gravação do Gifts (§7.6). O Singu mantém espelho de produtos (`products`, 7.974) e o Champions tem catálogo próprio (Singu dossiê §6; Champions dossiê §2).
- Código de produto Promo próprio (R1) não existe: `sku_promo` guarda o código do fornecedor (§3.4).
- Divergência histórica (2019): o preço somava tarifa do boleto, frete por peça, comissão 5%, imposto 5% e BV de 10–15% (sentido do BV NÃO VERIFICADO). Conferir se o markup do Gifts cobre esses itens; percentual de comissão pendente (DD-32). (fonte: servidor `40 - SISTEMAS\Visão\Gestão\A Organizar 2019\PLANILHA DE CUSTOS.xlsx` (nº 002) · COB-C1 C1-B-14)
- Frequência de leitura dos fornecedores diverge entre documentos: catálogo 1×/dia, estoque 1×/hora e status de pedido a cada 30 min (planilhas de automação) × estoque a cada 15 min (módulo de histórico). Áreas de gravação por categoria: o gatilho de fev/2026 criava só 3 das 9 áreas e foi removido; hoje `fn_apply_print_profiles` copia do produto mais comum; a decisão R9.1 (04/12/2026) manda voltar à herança por categoria. (fonte: servidor `…\Squeeze - Garrafas - Metal\ANALISE_TRIGGER_AUTO_LINK_SQUEEZE_METAL.md`, `…\ARQUITETURA_TECNICAS_GRAVACAO_CATEGORIAS.docx`; COB-C3 C3-E-09)
- As planilhas de preço e medida de gravação do Squeeze Metal no servidor (09 a 22/02/2026) se contradizem (preço por faixa, largura e altura máximas, setups). São histórico: vale a tabela oficial do Gifts e o modelo por categoria decidido em 04/12/2026 (R9). (fonte: servidor `…\Squeeze - Garrafas - Metal\PRECOS_GRAVACAO_METAL (1).xlsx`, `TABELA_FIBER_PL_01_LASER_PLANO.xlsx`, `RAIOX_SQUEEZE_METAL_BD_20260222.xlsx` e outros; COB-C3 C3-E-04)
- **Divergência histórica:** a regra antiga do Gifts era "não existe orçamento aprovado; o orçamento vira só PDF". Ela foi superada pela DD-20: a aprovação do cliente é registrada no Champions. Continua valendo que o Gifts é só orçamento e guarda os dados do cliente como fotografia. (fonte: `~/Acervo-IA/memorias-claude/Adm01/projects/DEPLOY OFICIAL - PROMO GIFTS/architecture-and-technical-learnings.md` ("Locked architecture decisions") — COB-C6 C6-D-16)
- Histórico: em fev/2026 foi implantado um SKU interno no formato referência do fornecedor + código de cor (ex.: `57360-9.1`, cor "grupo.variação", 17 grupos). A R1 (03–04/12) troca isso pelo código Promo próprio. O código de cor "grupo.variação" continua como código de cor interno, os SKUs antigos ficam como apelido de busca e o `supplier_sku` nunca muda. (fonte: ~/Acervo-IA/projetos-claude/Ti01/GIFT STORE/docs/DOC_SISTEMA_SKU_INTERNO_IMPLEMENTADO.md:20-45, :31 · COB-C5 C5-GS-03)
- O desenho de fev/2026 escolhia o fornecedor sozinho (quem atende, depois menor custo, depois menor prazo: função `get_best_supplier_for_quantity`, um `is_preferred` por variante) e reservava estoque no fornecedor ao montar o carrinho. Pela R2b isso vira **sugestão**: o vendedor escolhe; reserva de estoque e pedido de compra são do Supply (P21). Se o código ainda decide sozinho: NÃO VERIFICADO. (fonte: ~/Acervo-IA/projetos-claude/Ti01/GIFT STORE/docs/IMPLEMENTACAO_MULTI_FORNECEDOR_CONSOLIDADO.md:634, :895-950, :1062-1100 · COB-C5 C5-GS-04)
- Foto principal: os documentos de 2026 se contradizem (uma foto `main` por cor × capa `set` com todas as cores, que é a de ~97% dos produtos Spot). Recomendação: capa do produto = `set`; no orçamento e na proposta, a foto `main` da cor escolhida; uma capa só por produto. Decisão pendente — ver Parte 10.2. (fonte: ~/Acervo-IA/projetos-claude/Ti01/GIFT STORE/docs/DOC_PROCESSO_IMPORTACAO_IMAGENS.md:347-359; …/BRIEFING_LOVABLE_IMAGENS_v2.md:238-253 · COB-C5 C5-GS-11)
- O preço de venda sugerido nasce como custo × 1,5 (markup 50% em `suppliers.default_markup_percent`), abaixo da margem mínima de 2× o custo (V5-13). Todo orçamento que use o preço sugerido cairia na aprovação do diretor comercial. Qual o markup padrão por fornecedor ou categoria: decisão pendente — ver Parte 10.2. Até lá, o preço sugerido não é preço final. (fonte: `ANALISE IMPORTAÇÃO - SÓ MARCAS/docs/AUDITORIA_IMPORTACAO_SO_MARCAS_26-02-2026.md:57-59,261`; `HIGIENIZAÇÃO BANCO DE DADOS - PRODUTOS/docs/mapeamento_banco_dados.docx:92-98` — COB-C5 C5-CT-01)
- **Divergência histórica:** o plano de carga pelo n8n (jun/2026) e o feed "produtos cancelados" da Stricker desativavam sozinhos o SKU que sumia do fornecedor. Pela R4 (04/12/2026), isso vira só aviso à equipe; a desativação passa pelo pedido autorizado. Quem migrar a carga do n8n para o app (GI-23) não copia a desativação automática. (fonte: `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/plano_ingestao_n8n_medallion.md:150-153`; `FONTES_DE_INFORMACAO_PROMO_BRINDES.md` §2.1 — COB-C5 C5-CT-08)
- **Divergência histórica:** desenhos de fev–mar/2026 tratavam o Gifts como loja virtual com `orders` e `payments` próprios e disparavam o pedido à XBZ/Stricker a partir do negócio ganho ou da "Arte Aprovada" no Bitrix. No alvo, pedido é do Champions e compra do Supply (P22). (fonte: `XBZ - MCP - V1/PROJETO.md`; `API - SPOT V2/docs/API_SPOT_STRICKER_v2_1.md`; `IMAGENS - SPOT - FASE 02/docs/ETAPA_01_INVENTARIO_PROCESSOS (ef8684).md` grupos 6-7 — COB-C5 C5-CT-09)

**Top lacunas para cumprir o papel:**
1. Apontar o envio para o banco atual do Champions, unificar os dois canais e mandar o orçamento completo (itens, gravação, NCM, arquivos) (§8.0, §8.1, §8.3).
2. Corrigir a regra de retorno para aceitar `sent → approved → converted` (§8.2).
3. Publicar o cadastro de produto e gravação para Supply, Design e Fast (plano-D34; GI-04, GI-27) (§7.6, §8.13).
4. Implantar as regras aprovadas em 04/12: código Promo, mesmo produto em vários fornecedores, travas, modelo de gravação por categoria, preço de gravação (§8.9–11).
5. Trazer a entrada de fornecedores para dentro do app e resolver a Spot parada (GI-23) (§8.12).
6. Criar o pedido de layout ao Promo Design (GI-11..14) (§8.14).
7. Desligar as pontes com o Bitrix24 (§8.6).
8. Deixar a `crm-db-bridge` só de leitura e trocar a chave de administrador do Singu por credencial só de leitura (validação V4-02).
9. Criar a página pública de aprovação do orçamento sobre a base que já existe (`quote_approval_tokens`) (validação V1-D-03).
10. Criar a ficha técnica Produto × Técnica (FTPT) sobre as tabelas de produto × local × técnica, com versões e edição só pelos líderes técnicos do Fast (regra do dono, 06/12/2026; anexo FICHA-TECNICA-DESIGN-FAST §2, §8).
11. Requisitos do portal de 2023 que o Gifts não tem (confirmar com o dono se continuam): vários carrinhos por atendimento (um por pedido); filtro por prazo de produção; páginas por segmento; prazo de entrega calculado por produto; marca d'água nas imagens. **[A CONSTRUIR]**. (fonte: servidor `40 - SISTEMAS\Visão\Gestão\Requisitos Portal\Req funcionais.txt` (nº 295) e nº 268 · COB-C1 C1-A-25)
12. Conferir todas as tabelas de gravação pela regra de não-inversão: o total de uma quantidade maior nunca fica abaixo do total da faixa anterior, e o preço unitário não sobe quando a faixa sobe. Caso conhecido: UVDIG-CN-01 (faixa 2 a R$ 0,40, mais cara que a faixa 1 a R$ 0,33). (fonte: servidor `…\Sacochilas\CONSOLIDADO_GRAVACAO_SACOCHILA.md`; `…\Caneta - Plástica\RAIOX_CANETA_PLASTICA_BD_20260325.xlsx`; COB-C3 C3-E-08)
13. Ler os fornecedores dentro do teto diário deles: SPOT, 96 consultas de estoque e 22 dos demais dados por dia; XBZ, 36 por CNPJ (passou disso, o cadastro é bloqueado por um tempo e a compra pela API para; houve bloqueio em mar/2026). Catálogo no máximo 1 vez por dia; estoque em intervalo que caiba no teto. (fonte: servidor `…\Promo Supply\03 - APIs e Integrações\…\API - Spot\2026\webservice_spot.pdf` p. 18 e 38; `…\API - XBZ\ANALISE_DEFINITIVA_API_XBZ_v5.md`; COB-C3 C3-C07)
14. Alarme de atraso na entrada de fornecedores [A CONSTRUIR]: avisar quem cuida do catálogo quando um fornecedor passa 2 ciclos sem atualizar, quando a sincronia não termina em 4 h ou quando mais de 5% dos itens dão erro; mostrar ao vendedor a hora da última atualização do fornecedor. Frequência esperada pelos planos: Spot e Asia a cada 4 h, XBZ 1 vez por dia às 03:00 (até 36 chamadas por dia), Asia no máximo 1 requisição por segundo. A Spot já tinha parado em fev/2026 (última atualização 09/02) e parou de novo em 22/06/2026 sem ninguém perceber. (fonte: ~/Acervo-IA/projetos-claude/Ti01/GIFT STORE/docs/DOC_ESTOQUE_REPOSICAO_SISTEMA.md:578; GIFT STORE/PROJETO.md:16; …/PLANO_IMPLEMENTACAO_XBZ_10_FASES.md:207-208, :1385, :1449-1450; …/ANALISE_EXAUSTIVA_PLANO_ASIA_vs_BD (93704f).md:872-874 · COB-C5 C5-GS-05)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Promo Gifts V4)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e calendário (DD-88), com o componente `promo-tarefas`:** quadro(s) Orçamentos. Estado: componente extraído (promo-tarefas PRs #1 a #4 — módulo, migration-modelo, kit de eventos e vendor-sync —, mescladas em 06/12); adoção neste sistema **[A CONSTRUIR]**.
- **Robôs por etapa (anexo de automação §3.2, Promo Gifts V4 — quadro "Orçamentos" (herda Orçamento 7)):** 7 linhas de robô (1 [CONSTRUÍDO], 2 [PARCIAL], 2 [A CONSTRUIR], 2 [DEFEITO]); os robôs rodam no motor único do `promo-tarefas` (RB-218/RB-222), com as travas na função que executa.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: admin, manager, vendedor, supervisor, dev, agente, coordenador + `org_role`; Função de checagem no banco: `has_role` (virou INVOKER), `is_admin()` (= supervisor ou acima); Confere se está ativo: não; Recorte: dono / organização; Guarda na tela: `ProtectedRoute`, `AdminRoute`, `DevRoute`; Permissões finas: `permissions(code)` + `role_permissions`; Auditoria: gatilho genérico com redação de dado pessoal e segredo; Papel no cadastro: vendedor; edge `manage-users` derruba sessões ao desativar. Riscos: R8 (§5).
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 41 como herdeiro principal (15 ativos, 23 desligados, 3 arquivados) e 6 como herdeiro secundário ou canal. Ativos: 11 · Adiciona Fornecedores por Produto [CONSTRUÍDO, SEM TESTE]; 29 · ASIA - IMPORTAR IMAGENS + VÍDEOS [CONSTRUÍDO]; 124 · Criar SPA Orçamento Comercial [PARCIAL]; 134 · Descobrir NCM via Gemini [PARCIAL]; 168 · GIFTS-STORE → Bitrix24 \| Orçamento + Gravação [PARCIAL]; 176 · ING-ASIA-CATALOG [CONSTRUÍDO]; 224 · Proposta Comercial PDF [PARCIAL]; 228 · QA Imagens → WhatsApp Alert v2 [PARCIAL]; 255 · SÓ MARCAS - GESTÃO DE PRODUTOS [CONSTRUÍDO]; 256 · SÓ MARCAS - IMAGENS → CLOUDFLARE [CONSTRUÍDO]; 258 · SPOT - ATUALIZAÇÃO PREÇOS [CONSTRUÍDO]; 263 · SPOT - GESTÃO DE PERSONALIZAÇÃO [CONSTRUÍDO]; 265 · SPOT - IMAGENS → CLOUDFLARE [CONSTRUÍDO]; 298 · XBZ - GESTÃO DE PRODUTOS [CONSTRUÍDO]; 300 · XBZ - IMAGENS → CLOUDFLARE [CONSTRUÍDO]. Desligados/arquivados (pos): 18, 19, 27, 28, 31, 39, 53, 54, 55, 56, 58, 59, 131, 182, 213, 254, 257, 259, 264, 266, 267, 271, 273, 281, 297, 299.
- **Cartões RB-nnn (14; 10 com DDL):** por onda Onda 2: 10, Onda 3: 2, Onda 7: 1, Onda 8: 1. RB-033 (P); RB-034 (M); RB-035 (M); RB-036 (M); RB-037 (M); RB-038 (M); RB-039 (P); RB-041 (P); RB-044 (P); RB-223 (M); RB-066 (P); RB-079 (G); RB-162 (P); RB-194 (P).
- **Falhas e lacunas que citam o sistema:** FA-01, FA-02, FA-06, FA-13, FA-14, FA-15, FA-19, FA-25, FA-28, FA-32, FA-33, FA-34, FA-35, FA-37, FA-39, FA-47, FA-50 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Botão "Pedir Reposição" chama `fn_create_purchase_order`, função que não existe em nenhuma migration (`src/components/inventory/PurchaseOrderModal.tsx:60`; `git grep` nas migrations = 0) **[DEFEITO]** (K4-09, FA-14); o pedido de compra é do Supply.
  - Chave PIX de fornecedor em texto livre no campo `notes` (`useNewSupplierForm.ts:446-452`, K4-09) — contra DD-43 (dono: Singu).
  - Catálogo dos fornecedores já entra direto no Gifts pelos fluxos n8n (ASIA, SPOT, XBZ, Só Marcas) **[CONSTRUÍDO]** (8B.5.05).
  - Guarda a chave de administrador do Singu (`crm-db-bridge`, Parte 2.3) — trocar por leitura.


---

### Singu V2

**Dossiê completo:** [sistemas/Singu_V2.md](../sistemas/Singu_V2.md)

**Papel (desenho-alvo do dono):** dono de clientes, fornecedores e transportadoras: empresas, contatos, telefones e WhatsApp. Os outros sistemas leem dele. Também guarda a carteira de cada vendedor e o rodízio dos **ex-clientes** (DD-41; dossiê §2). A DD-03 (06/12) confirma o Singu como dono das transportadoras; o Loggi guarda só os dados de API delas.
- **Carteira (DD-41, 06/12):** status do cliente = ativo / ex-cliente / prospect ("inativo" aposentado); cada vendedor protege **20 empresas por 6 meses**; avisos ao vendedor a **90, 60, 30 e 15 dias**; teto de **100 por semana**.
- **Histórico de interações (DD-45):** toda interação com o contato — WhatsApp, e-mail, ligação de voz, ligação de WhatsApp e SMS, enviados e recebidos — fica registrada no Singu **para sempre**. Fontes: Zapp (WhatsApp, ligação de WhatsApp e, pela recomendação, SMS), Gmail/Fuxico (e-mail), Hello (voz).
- **Chave PIX do fornecedor (DD-43):** a chave cadastrada e validada (titular = CNPJ), o histórico de trocas e a **gravação da videochamada** de validação ficam na ficha do fornecedor, para sempre; o Finance só paga nessa chave.
- **Quem alimenta:** o Promo Lux capta empresas e contatos em redes sociais e fontes públicas e **entrega ao Singu**, que é o dono (DD-46). O Zapp e o Champions **leem** do Singu, sem cópia editável (DD-47).

**O que ele NÃO faz (fronteiras):**
- Produtos, gravações e orçamento: é o Promo Gifts V4 (dossiê §2; `ARCHITECTURE.md` "Módulos Proibidos: Produtos, Propostas").
- Pedido, cadência de venda, metas e comissão: é o Promo Champions V2.1. Mesmo assim, o Singu ainda tem as telas `/pipeline`, `/metas` e `/comissoes` (dossiê §2, §3.4).
- Crédito, boleto e nota fiscal: Promo Finance V2. Homologação de fornecedor: Promo Supply V2. Colaboradores: Departamento Pessoal V3 (dossiê §2).
- Conversa com o cliente por WhatsApp e e-mail: Zapp Web V2. Telefone: Hello V3 (decisão plano-D8, dossiê §2).
- Não participa de OS, compra, produção, gravação, expedição nem nota fiscal (dossiê §7).
- Dado pessoal do contato vindo do WhatsApp (data de nascimento, perfil, hobby) só entra no Singu depois do parecer de LGPD (V5-38; pendência jurídica). (fonte: servidor `40 - SISTEMAS\Visão\Gestão\Organograma e Processos 2026\Tarefas Bitrix - Automação.xlsx` (nº 235) · COB-C1 C1-A-26)

**Quem usa:** o Comercial: gestor ou coordenador, vendedores (closer e SDR) e o time de inteligência comercial. A TI administra. Em 06/12/2026: 18 logins (23 perfis), 12 vendedores com carteira e 2 administradores (validação V1-A-10).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://singu-v2.vercel.app` (a URL antiga do Lovable era `dialogue-diamond.lovable.app`) |
| Repositório | `adm01-debug/Singu_V2` (público) |
| Supabase | `pgxfvjmuubtbowutlide` (no MCP aparece como "GESTÃO DE CLIENTES") |
| Departamento dono | o servidor diz "(a preencher)"; na prática é o Comercial (dossiê §1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Empresas (`/empresas`, detalhe, analytics) | Lista, filtra, cria e edita empresas; mostra a ficha com abas | [CONSTRUÍDO] lista e edição; [PARCIAL] logo sem bucket, importação/exportação CSV com colunas erradas e abas que dão erro (§3.1) |
| Cadastro (`/cadastro`) | Cria empresa, pessoa e vínculo entre elas | [PARCIAL] não confere duplicidade e o CNPJ não tem validação real (`EmpresaForm.tsx:17`). Não há trava de CNPJ no banco: 221 CNPJs aparecem em 445 cadastros ativos. A trava SI-07 precisa vir antes de o Lux cadastrar (validação V1-A-06) |
| Clientes 360 e hierarquia de cooperativas (`/clientes`) | Visão completa do cliente e da cadeia confederação → central → singular → PAC | [CONSTRUÍDO] só leitura |
| Grupos econômicos, fornecedores e transportadoras (`/grupos-economicos`, `/parceiros`) | Lista grupos, fornecedores e transportadoras. O cadastro de empresa já marca fornecedor e transportadora (aba Classificação: 754 fornecedores e 114 transportadoras) | [PARCIAL] — falta a ficha própria (homologação, nota, prazos, cobertura, dados bancários, condição de pagamento, endereço de coleta); `/parceiros` só abre para admin; as tabelas de homologação e nota existem vazias, sem tela; categoria e tipo de fornecedor ainda vazios (§3.1; `CompanyFormClassificationTab.tsx:20-32`; validação V1-A-04, V4-05) |
| Deduplicação e qualidade cadastral | Acha duplicatas e mescla; mede lacunas de preenchimento | [PARCIAL] só varre 2.000 registros do próprio usuário (§3.1) |
| Enriquecimento e mapa | Busca dados de sites, LinkedIn, e-mail e telefone; mostra as empresas no mapa | [PARCIAL] enriquecimento; [CONSTRUÍDO] mapa (§3.1) |
| Contatos (`/contatos`, ficha 360, network) | Cadastro de pessoas, papel de cada uma no cliente, linha do tempo | [CONSTRUÍDO] lista; [PARCIAL] ficha 360 e abas do contato dão erro (§3.2) |
| Carteira (`/carteira`) | Painel do vendedor e do gestor: quem ativou, quem inativou, quem está em risco | [PARCIAL] a tela lê a carteira; falta a entrada das compras, que deve vir do Champions por `registrar_pedido_erp` (§3.3) |
| Rodízio (`/rodizio`) | Passa os clientes inativos há 180 dias para outro vendedor, toda semana. **Regra do dono (DD-41):** ativo / ex-cliente / prospect; 20 empresas protegidas por vendedor por 6 meses; avisos a 90, 60, 30 e 15 dias; teto de 100 por semana — o motor atual **não segue isso** e não há SDR cadastrado: a ajustar | [PARCIAL] — o motor está ligado em modo real e roda toda segunda às 03:00 (exercitado: 10 execuções, sempre com 0 elegíveis, porque nenhum cliente tem data de rotação). Falta a entrada das compras. **Motor armado:** antes de preencher as datas, as compras do Champions precisam chegar, senão ele tira clientes ativos dos vendedores (§3.3; validação V1-A-05) |
| Lead scoring | Dá nota aos leads | [PARCIAL] 100% das empresas estão como "novo" (§3.3) |
| CRM de vendas (pipeline, metas, comissões, forecast, deal rooms, playbooks, ABM, `/erp`) | Funções de venda herdadas do Lovable, e ainda ganhando telas novas: comissões do vendedor em 02/12 (PR #453) e funil de vendas em 26/11 (PR #378) | [PARCIAL] 3 negócios no banco; sobrepõe o Champions (§3.4; validação V1-A-07) |
| Interações e WhatsApp importado (`/interacoes`, `/whatsapp/importar`) | Histórico de conversas e importação em lote. Alvo (DD-45): linha do tempo de **toda** interação do contato, por canal, para sempre (nenhuma rotina apaga interações no banco do Singu: `cron.job` conferido em 06/12) | [CONSTRUÍDO] interações (10.461); [PARCIAL] importação sem link no menu (§3.2, §3.4). Para a DD-45: [PARCIAL] — a tabela `interactions` e as leituras (`get_contact_timeline`, `get_interaction_history`) existem; faltam canal separado (ligação de WhatsApp, voz, SMS), colaborador do DP (hoje só o nome em texto), pedido/orçamento ligado e o arquivo como referência ao sistema dono (anexo do Zapp §4.2) |
| Chave PIX e conta de pagamento do fornecedor (DD-43) | Chave validada (titular = CNPJ), trocas com 24 h de espera e gravação da videochamada guardada para sempre, ligada ao pagamento no Finance | [PARCIAL] — **correção v1.3 (K4-09, FA-14):** a tabela `pix_accounts` existe no Singu (`supabase/migrations/20260319185913_create_pix_accounts_table.sql`: empresa, tipo, chave, favorecido, ativo), vazia e sem uso, e sem validação, espera de 24 h, videochamada e histórico de troca; ligar e completar, não criar outra (`fontes/REGRAS-PAGAMENTO-FORNECEDOR.md` §D) |
| Inteligência e IA (dashboard, insights, DISC, assistente) | Perfis comportamentais e análises por IA (DeepSeek) | [PARCIAL] há números fixos e dados fictícios (§3.5) |
| Marketing (campanhas, nurturing, SMS, NPS, landing pages) | Automação de marketing | [PARCIAL] nenhuma das 59 regras de automação executa; SMS falha (§3.6) |
| Administração e segurança | Papéis, MFA para admin, auditoria, bloqueio por IP/país | [CONSTRUÍDO]. As brechas SEG-010 (usuário sem papel passava pelas guardas) e `/eventos` sem login foram corrigidas no código em 30/11 e 01/12 (PRs #393 e #397); publicação NÃO VERIFICADA (§3.7; validação V1-A-02) |
| Enriquecimento pela Receita/CNPJá (C09 + F02) | Fluxo do dono: filtro → consulta → deduplicar por nome, telefone e endereço → preencher fantasia, razão, CNPJ, IE, telefones, endereço de faturamento, UF, município, CEP, CNAE principal e secundários (código + descrição), capital social, data de abertura e sócios (QSA: nome + cargo). Regras: "Nome da empresa" e "Sobre" são nossos e **a API não sobrescreve**; criar o campo Capital Social; atenção: a IE perde os zeros à esquerda (anotação do dono). Se o Singu já segue isso: NÃO VERIFICADO. (fonte: `40 - SISTEMAS\Promo Champions\02 - Planos e Análises\Criar - Automação - Agrupar - Ítens - Pedido.xlsx`; `Promo Finance\02 - Planos e Análises\...\000 - Automação - Cnpjá - Caio.xlsx` · COB-C4 C09, F02) | NÃO VERIFICADO |
| Complemento (v1.2) (C6-A-01) | Regra do dono (mar/2026) para cooperativas: o cadastro do Singu é a única fonte; Banco Central, Receita e portais só validam e completam. O nome é conferido no site oficial da cooperativa; o nome de exibição segue "Nome fantasia - número da cooperativa"; cada singular e PAC fica ligado à central e à confederação. Nenhuma alteração em massa sem simular antes e sem aprovação. Se o Singu aplica isso hoje: NÃO VERIFICADO. (fonte: Acervo-IA `projetos-claude/Adm01/BANCO DE DADOS  - SUPABASE - EMPRESAS/docs/PROMPT_CONTINUACAO_SICOOB_SESSAO5.md:25-132`; `…/PROJETO.md` ("REGRA SICOOB", "REGRA SICREDI DELETE"); COB-C6 C6-A-01) | NÃO VERIFICADO |
| Matriz de acesso (quem vê o quê) | carteira + departamento + contexto, decidida em 24/09/2026 (texto completo na Parte 2.4); `liberado_comercial` em fornecedor e transportadora, controlado por Compras/Logística (fonte: Acervo-IA `…/claude-PLANO_BANCO_UNICO_SINGU_200_ETAPAS.md` §4, §5; COB-C6 C6-A-04) | status no código: NÃO VERIFICADO. |
| Complemento (v1.2) (C3-F18) | Cada fornecedor tem prioridade (principal ou secundário) e canal de pedido (API, site, e-mail, WhatsApp). Principais: XBZ, Asia Import, SPOT; secundários por WhatsApp/ligação: ASA Comércio, Estrela América do Sul, Esonic, JudyBazar, MM Promocional, Nossos Brindes, Samanta Import. Onde o canal de pedido fica (Singu ou Supply, que guarda as condições comerciais pela Parte 2.1): conferir. (fonte: servidor `…\Promo Supply\01 - Ideias e Requisitos\Processo - Compras\processos_compras.pdf`; COB-C3 C3-F18) | — |
| Rodízio — complemento (C6-C-03) | Regras do dono de 24/09/2026 a conferir no motor: o anel tem só os closers ativos (a diretoria fica fora). O cliente só volta ao primeiro closer depois de passar por todos. O closer anterior fica com o crédito só se o novo ainda não fez contato registrado. O SDR atua só na 1ª venda e troca a cada 6 meses se não ativar. O motor já segue isso? NÃO VERIFICADO. (fonte: `~/Acervo-IA/conversas/claude/Adm01/2026-09/2026-09-24_rodizio-de-empresas-comercial_96007491.md` — COB-C6 C6-C-03) | NÃO VERIFICADO |
| Cadastro — complemento (C6-D-02, C6-B-07) | Critério da checagem de duplicidade: busca ao mesmo tempo por CNPJ com e sem pontuação, nome no CRM e razão social parecidos. Se achar, não grava e mostra a empresa existente. CNPJ confirmado na Receita com nome + cidade ou nome + telefone. Cadastra só a matriz (filial a pedido). Empresa incorporada: cadastrar a que incorporou, com a ligação. O papel (cliente/fornecedor/transportadora) é confirmado por quem cadastra. Cada dado guarda a fonte e se é confirmado ou deduzido; em conflito vale o site oficial. (fonte: `~/Acervo-IA/memorias-claude/Adm01/projects/MURILO - DEV JUNIOR/ways-of-working.md`; `memorias-claude/Ti01/projects/MURILO - DEV/ways-of-working.md`; `projetos-claude/Ti01/IMPORTAÇÃO - CNPJÁ/PROJETO.md` — COB-C6 C6-D-02, C6-B-07) | — |
| Regras de cadastro de cooperativa (C5-CL-07) | A árvore Confederação → Central → Singular → PAC vem do **BCB** (API Olinda; campo FILIACAO; vazio = independente). PAE do BCB não entra. Não deduzir singular nem matriz pela raiz do CNPJ no Sicredi e no Cresol. Ascoob (BA) fica no Cresol; Ailos, Unicred, Uniprime e CrediSIS são sistemas próprios; as 6 ligadas à Uniprime ficam Independentes (06/12). Enriquecimento por CNPJá/Receita (SI-05) não serve para PAC. Leitura do BCB: [A CONSTRUIR]. (fonte: `COOP-005_PROMPT_OPERACIONAL_v2.md:31-50`; `COOP-006_PROMPT_OPERACIONAL_v2.md:40-46,125-129,304-309`; `BANCO DE DADOS - SUPABASE - EMPRESAS/docs/DOC_API_BCB_OLINDA_v2.md:121,184-210`; `IMPORTAÇÃO - CNPJÁ/PROJETO.md:17` — COB-C5 C5-CL-07) | [A CONSTRUIR] |
| Regras de cadastro de empresa (C5-CL-08, C5-ME-17) | Procurar por CNPJ e por nome antes de cadastrar; cadastrar só a matriz, salvo pedido de filial; filial que a Receita marca como matriz é tratada como principal; CNPJ com 14 dígitos, formato `XX.XXX.XXX/XXXX-XX`, nunca sobrescrito; casamento automático só por nome + cidade ou nome + telefone. Empresa baixada/incorporada entra marcada pela **situação na Receita**, separada do status comercial (ativo/ex-cliente/prospect, DD-41). Dado deduzido fica marcado; conflito entre fontes é sinalizado. (fonte: `MURILO - DEV/PROJETO.md` e `ways-of-working.md:17-21`; `COOP-006_PROMPT_OPERACIONAL_v2.md:262-267`; `IMPORTAÇÃO - CNPJÁ/PROJETO.md:54` — COB-C5 C5-CL-08, C5-ME-17) | — |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Bitrix24 | Carga inicial de cerca de 49 mil empresas e 4,4 mil contatos | Export de 10/02 + edge externa `bitrix-extract-companies` | [CONSTRUÍDO] carga já feita | §6.1 |
| Entra | Bitrix24 | Fim de ligação vira contato e interação | edge `bitrix24-webhook` | [PARCIAL] sem chamador configurado | §6.1 |
| Entra | Zapp Web V2 | Interação de cada conversa encerrada | outbox do Zapp → RPC `sync_interaction_from_zapp` | [PARCIAL] — 474 conversas antigas (26/09 a 05/10) nunca enviadas porque faltam 2 segredos no Zapp; item novo só nasce quando o atendente encerra a conversa na tela do Zapp | §6.1; `Zapp_Web_V2/.../crm-integration/index.ts:626`; validação V1-B-01 |
| Entra | Promo Champions V2.1 | Pedido emitido, para ativar o cliente e zerar o relógio de inativação | RPC `registrar_pedido_erp` | [PARCIAL] — a porta está pronta no Singu ([CONSTRUÍDO, SEM TESTE]); falta o Champions chamá-la (nenhuma referência no código do Champions) | §6.1; REV-001; `supabase/migrations/20260924153509_rodizio_bloco1_erp_contract.sql:1-77`; validação V1-A-01 |
| Entra | Promo Gifts V4 | Catálogo (7.974 produtos) para sugerir oferta | edge `sync-product-catalog` | [PARCIAL] sem cron e sem chamador | §6.1 |
| Entra | n8n "Lux Intelligence" | Stakeholders (até 50 por empresa) viram contatos | `lux-trigger` → n8n → `lux-webhook` | [PARCIAL] | §6.1 |
| Entra | Promo Lux V2 (o app) | Empresas e contatos captados em redes sociais e fontes públicas, como prospect | `empresa.icp_captada` | [A CONSTRUIR] — DD-46; hoje o Lux manda ao Bitrix24 | Parte 7 §3 evento 2 |
| Entra | Hello V3 / Fuxico V2 (Gmail) | Ligações de voz e e-mails do contato | `interacao.registrada` | [A CONSTRUIR] — DD-45; 0 referências ao Singu no código dos dois | Parte 7 §3 eventos 36–37 |
| Sai | Promo Finance V2 | Chave PIX validada do fornecedor e gravação da troca | `fornecedor.chave_pix.validada` / `.trocada` | [A CONSTRUIR] — DD-43 | Parte 7 §3 evento 44 |
| Sai | Zapp Web V2 / Promo Champions V2.1 | Carteira transferida (e avisos de proteção vencendo ao vendedor), consentimento | `singu.carteira.transferida`, `singu.consentimento.alterado` | [A CONSTRUIR] — o Singu não tem fila de saída | Parte 7 §3 eventos 40–41 |
| Entra | WhatsApp (Evolution, instância `wpp2`) | Mensagens recebidas | edge `evolution-webhook` | [PARCIAL] provado uma vez com dado sintético; instância "connecting" | §6.1 |
| Entra | Receita Federal (BigQuery) + n8n | Dados de CNPJ de cerca de 20 mil empresas | lote único | [CONSTRUÍDO] lote concluído; última carga em 28/02 | §6.1 |
| Sai | Promo Gifts V4 | Empresas, contatos, endereços e carteira do vendedor | o Gifts lê direto no banco (edge `crm-db-bridge` do Gifts) | [CONSTRUÍDO] | §6.3 |
| Sai | Zapp Web V2 | Ficha 360, empresa por telefone, público do Multiplix | o Zapp lê direto (edge `crm-integration`) | [CONSTRUÍDO] — com a chave de serviço do Singu e sem filtro por carteira; o alvo é leitura assinada, filtrada por carteira e departamento, sem cópia editável (DD-47) | §6.3; anexo do Zapp §2 |
| Sai | Promo Finance V2 | Cadastro para consulta | edge `external-data` | [PARCIAL] — o Singu tem uma porta genérica `external-data` (ler, gravar, apagar, chamar função) e um servidor MCP de CRM; o Finance tem função própria de mesmo nome. Qual das duas o Finance usa: NÃO VERIFICADO | §6.3; `Singu_V2/supabase/functions/external-data/index.ts:73-75`; validação V1-A-08 |
| Sai | Fator X V2 | Clientes e contatos para o DataHub | leitura com chave anon | [PARCIAL] deve enxergar pouco (NÃO VERIFICADO) | §6.3 |
| Sai | Bitrix24 | Uma empresa ou um contato por vez | edge `bitrix-outbound`, botão manual | [PARCIAL] | §6.2 |
| Sai | Clientes (e-mail, SMS, WhatsApp, push) | Campanhas e notificações | Resend, Twilio, Evolution, Web Push | [PARCIAL] nenhum disparo registrado; SMS falha (§3.6) | §6.2 |
| Sai | Sentinela V2 | Cópia de empresas e contatos | `sync-fonte-externa` do Sentinela, com a chave de administrador do Singu | [DEFEITO] — a cópia pede colunas que não existem em `companies` (`name, phone, email, address, city, state`) e não pagina (máximo de 1.000 linhas por consulta) | `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41,143-145`; validação V4-03 |
| Entra | Promo Gifts V4 e Brindes Sicoob V2 | Gravação, alteração e exclusão de empresas, contatos, fornecedores e transportadoras | pontes `crm-db-bridge` com a chave de administrador do Singu | [CONSTRUÍDO, SEM TESTE] — risco: escrita fora do dono; nenhuma tela do Gifts usa hoje | `Promo_Gifts_V4/supabase/functions/crm-db-bridge/index.ts:40,109,936`; validação V1-D-07, C-01; V4-02 |

**Situação real hoje:**
- Cadastro carregado: 56.979 empresas ativas, mais 496 excluídas (54.919 clientes, 754 fornecedores, 114 transportadoras e 1.580 sem papel; uma empresa pode ter mais de um papel), 4.755 contatos e 11.451 cooperativas ativas (§1; validação V1-A-09).
- A carteira real está em `customers.vendedor_id` (35.122 clientes com vendedor). Mas a permissão da tela de empresas filtra por `user_id`, vazio em 94% das empresas. Resultado: o vendedor não vê a própria carteira na tela de empresas (§5).
- As compras ainda não chegam ao Singu (o Champions não chama `registrar_pedido_erp`): 2 clientes têm compra registrada e 542 estão marcados como "ativado"; o rodízio, ligado, ainda não acha cliente para girar (§3.3, §8.2; validação V1-A-05).
- `customers` não é cadastro duplicado: é o papel "cliente" da empresa (carteira, vendedor, SDR, datas), ligado a `companies`, e deve ficar, como `suppliers` e `carriers`. Só `clients` está vazia e pode ser arquivada (validação V1-A-12, V4-04).
- Dados de faturamento incompletos: entre os 54.919 clientes, 47% têm Inscrição Estadual e 87% têm CNPJ; os endereços (91.154) têm tipos despadronizados ("faturamento", "Comercial | Faturamento", "entrega") (validação V1-A-11).
- O prazo de 15 dias para o vendedor agir sobre lead de fora (RN-06/RN-20) ainda não está programado; hoje só existe o prazo de 7 dias para o primeiro contato depois do rodízio (validação V1-A-14).
- IA: 33 funções chamam a IA direto (validação V4-08).
- A auditoria de 28/11 achou 840 itens planejados: 50% feitos, 32% parciais, 10% não feitos (§1).
- Banco pesado: 1.143 migrations, 114 edges, 432 tabelas, 3,35 GB. Há 370 migrations fora do registro de produção, o check "Supabase Preview" está vermelho e os testes rodam contra produção (§1, §8.4).
- Último commit da main: 06/12/2026 (§1).
- Nas memórias de 2026, 46% dos contatos do Singu estavam sem empresa ligada. Número de hoje: NÃO VERIFICADO. (fonte: `~/Acervo-IA/memorias-claude/Adm01/projects/LOVABLE MCP - SINGU/*`; `…/BANCO DE DADOS  - SUPABASE - EMPRESAS/*` — COB-C6 C6-D-LUX)

**Divergências entre o desenho-alvo e o código:**
- O Champions, dono do pedido, tem tabela `clients` própria e não lê nem escreve no Singu (§6.3; `Promo_Champions_V2.1/docs/estado/13_INTEGRACOES.md:96`).
- O Promo Lux tem `companies` próprio e não cadastra nada no Singu, contra a DD-46 (o Lux alimenta o Singu). O desenho LX-01 (empresa nasce `NAO_ATIVADO` — no vocabulário da DD-41, prospect — no rodízio) não existe (§8.5; `Promo_Lux_V2/AGENTS.md:108`).
- O Zapp mantém 4.346 contatos próprios e ainda pode editar empresas e contatos do Singu. O "banco único no Singu" decidido em 24/09 não foi executado (§8.5).
- O Singu envia WhatsApp direto pela Evolution (`evolution-api`, `smart-notify`, `evolution-bitrix-connector`), sem passar pelo Zapp (§3.8; Zapp §6.4).
- Ainda tem pontes com o Bitrix24: `bitrix-outbound`, `bitrix24-webhook` e `evolution-bitrix-connector` (§3.8).
- Sobreposição com o Champions: pipeline, metas, comissões, forecast e cadências (§8.5). E o Singu continua ganhando telas de venda novas (comissões em 02/12, PR #453; funil em 26/11, PR #378). Sugestão para o dono: congelar essas telas no Singu e levar o trabalho ao Champions (validação V1-A-07).
- O Gifts e o portal Sicoob podem gravar e apagar direto no cadastro do Singu (pontes `crm-db-bridge` com a chave de administrador), e o Sentinela copia o Singu com a mesma chave (validação V1-D-07, C-01; V4-02, V4-03).
- O banco "mestre" hospeda 43 edges de outros sistemas (23 sem JWT) e o schema `zapp_history` do Zapp (§3.8).
- Não há API de leitura publicada nem fila de eventos (outbox): cada consumidor tem sua própria ponte e sua própria credencial (§2, §6.2; validação V4-14). A porta `external-data` e o servidor MCP de CRM podem virar a API do Singu (SI-01), se a gravação por outros sistemas for fechada (validação V1-A-08).
- Divergência histórica: em 2026, duplicata de cooperativa Sicredi era apagada de vez (hard delete), contra a regra mais nova de exclusão auditada (etapa 72 do plano de 24/09/2026). Vale a mais nova. (fonte: idem; COB-C6 C6-A-01)
- O Singu tem um módulo "Lux Intelligence" (`lux_intelligence`) e um "CNPJ Cache" marcados como "não usados, avaliar". Decidir se viram a porta de entrada do Lux (LX-01) ou se são aposentados. (fonte: COB-C6 C6-LUX item 5 (evidência no Anexo A/D))
- **Divergência histórica:** o regulamento de carteira de 2025 (dono, 28/01/2026) dava 20 empresas sem compra por vendedor. O prazo de prospecção era de 12 meses (listagem Sicoob e ativadas pelo vendedor) ou 6 meses (captação interna). O dossiê (`Singu_V2.md:495`) ainda cita "20 inativas, revisão semestral a partir de jan/2027". Vale a DD-41: status ativo / ex-cliente / prospect, 20 empresas protegidas por 6 meses. (fonte: `~/Acervo-IA/conversas/claude/Ti01/2026-01/2026-01-28_regulamento-e-legislacao-da-carteira-de-clientes_1762b2a6.md` — COB-C6 C6-C-01)
- **Divergência histórica:** o CRM de fev/2026 tinha alerta único aos 150/165/180 dias, ciclo EM_RISCO/CRÍTICO/INATIVO, rodízio anual e módulo separado de cooperativas (`coop_entidades`/`coop_territorios`). Superado pela DD-41 (ativo/ex-cliente/prospect; avisos 90/60/30/15) e pela hierarquia em `companies` com um só `parent_id`. Continua válida a ideia de atribuir o vendedor num nível da árvore e deixar descer aos filhos. (fonte: `BANCO DE DADOS - SUPABASE - EMPRESAS/docs/DOC_SISTEMA_ALERTAS.md:13-25`; `FLUXOGRAMAS_PROCESSOS.md:12-24`; `ARQUITETURA_BD_SUPABASE.md:152-153`; `PROJETO.md:19` — COB-C5 C5-CL-02)

**Top lacunas para cumprir o papel:**
1. Fazer o Champions registrar o pedido no Singu (`registrar_pedido_erp`, porta já pronta), para a carteira e o rodízio funcionarem (REV-001, §8.2).
2. Fazer o Champions consumir o cliente do Singu em vez da tabela `clients` própria (SI-01, §8.3).
3. Corrigir a visibilidade da carteira: o vendedor deve ver só a dele, por `customers.vendedor_id` (decisão de 06/12, §5).
4. Criar uma trava única por CNPJ e checar duplicidade na criação (SI-07, §8.1): hoje há 221 CNPJs repetidos; a trava vem antes de o Lux cadastrar.
5. Publicar eventos `empresa.criada/atualizada` e `contato.*` e uma API assinada de consulta (SI-01/SI-02, §8.3), partindo da `external-data` e do servidor MCP de CRM.
6. Religar a sincronização de interações vinda do Zapp: faltam 2 segredos no Zapp, e só entra item novo quando o atendente encerra a conversa na tela (§6.1; validação V1-B-01).
7. Receber as empresas ICP do Promo Lux no anel do rodízio (LX-01, §8.5).
8. Criar a ficha própria de fornecedor e de transportadora, aberta a Compras e Logística (DD-03; validação V1-A-04, V4-05).
9. Fechar a escrita direta do Gifts e do portal Sicoob no Singu e trocar as chaves de administrador por credenciais só de leitura (validação V4-02, V1-C-01).
10. Ajustar a carteira à DD-41: vocabulário ativo / ex-cliente / prospect, proteção de 20 empresas por 6 meses, avisos a 90/60/30/15 dias, teto de 100 por semana; cadastrar os SDR.
11. Ampliar `interactions` para a DD-45 (canal separado, colaborador do DP, pedido/orçamento, arquivo por referência) e receber Zapp, Hello e Fuxico por `interacao.registrada`; desligar a Evolution própria do Singu só depois que o Zapp mandar mensagens e ligações (anexo Z-D6).
12. Criar a chave PIX validada do fornecedor, com 24 h de espera e gravação da videochamada na troca (DD-43).
13. **Ficha de empresa desenhada pelo dono (40 campos):** dados da Receita/CNPJá e IBGE; nicho, segmento, tipo (cooperativa) e grupo econômico (matriz, filiais, grupo); responsável da carteira (regras da DD-41); transportadora principal e secundárias com prazo; cor predominante e secundária do logo; vários contatos por cargo; históricos automáticos de transporte, carteira (vendedor + período), prospecção e compras; "última atualização" com quem alterou. Hoje: em parte [CONSTRUÍDO]; cores do logo, transportadoras com prazo e histórico de transporte **[A CONSTRUIR]**. (fonte: `40 - SISTEMAS\Promo Champions\Comercial\Cadastro de Empresas (Clientes).xlsx` · COB-C4 C10)
14. Ficha própria da transportadora: cidades e UFs atendidas, tipo (rodoviária, ônibus, aérea, aplicativo), rotas e horários, com busca por cidade (ex.: "quem atende Belo Horizonte"). **[A CONSTRUIR]**. (fonte: `40 - SISTEMAS\Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\Tarefas - Abner - Tecnologia 2.xlsx` · COB-C2 C2-12)
15. Corrigir a skill de agentes `sicoob-sicredi-cooperativas`: manda apagar de vez (contra a regra do dono "proibido excluir") e usa `type='singular'` em vez de `tipo_cooperativa='SINGULAR'`. A skill `sales-playbook` define o cliente ideal como "50+ funcionários", sem cooperativas: alinhar com os critérios do dono. (fonte: `40 - SISTEMAS\Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\E4_regras_migrations_skills.md` §9 · COB-C4 S02)
16. Antes de gravar empresa vinda do Lux ou do cadastro manual, conferir duplicidade em 4 chaves: CNPJ com máscara, CNPJ só com dígitos, nome no CRM e razão social. Empresa nova entra como "não ativada" e vai ao rodízio (RN-03); empresa que já existe só é completada, sem trocar o vendedor dono. (fonte: Acervo-IA `projetos-claude/Adm01/MURILO - DEV JUNIOR/PROJETO.md`; COB-C6 C6-LUX, C6-A-LUX)
17. Definir a ficha mínima de "empresa pronta para o rodízio": CNPJ, razão social, nome fantasia, nome no CRM, endereço com código IBGE, ao menos um telefone e um e-mail, site e redes, ramo/CNAE, grupo econômico, logo e cores da marca (DD-38) e pelo menos um stakeholder de Compras, Marketing ou RH. Sem esse mínimo, a empresa fica em "Enriquecida", não "Validada". [A CONSTRUIR] (fonte: Acervo-IA `projetos-claude/Adm01/BANCO DE DADOS  - SUPABASE - EMPRESAS/PROJETO.md` ("REGRA SICREDI ENRIQUECIMENTO"); COB-C6 C6-A-02)
18. Sinais de compra vindos do Lux (vaga aberta em Marketing, Eventos, Compras ou RH; compra pública de brindes em NF-e ou PNCP; seguir mútuo nas redes) sobem a prioridade da empresa no rodízio e avisam o vendedor dono. [A CONSTRUIR] (fonte: Acervo-IA `projetos-claude/Adm01/LUX - SCRAPING/PROJETO.md`; COB-C6 C6-A-09)
19. Consulta "esta empresa já tem dono?" por CNPJ ou por lista (ex.: expositores de uma feira). O Singu responde só **livre / com dono / em orçamento**, sem mostrar quem é o dono. Se livre, reserva a empresa para quem consultou (plano-D39). **[A CONSTRUIR]**: hoje a checagem é feita à mão pelo coordenador. Decisão pendente — ver Parte 10.2. (fonte: `~/Acervo-IA/conversas/gemini-web/Ti02/2026-08/2026-08-27_conflito-de-carteira-na-prospeccao_7c5da2ca.md`; `conversas/claude/Ti01/2026-11/2026-11-18_carteira-de-clientes-bitrix24_1172d984.md` — COB-C6 C6-C-02, C6-B-04)
20. O enriquecimento pago segue a mesma regra do Promo Lux (ver ficha do Lux): teto de custo por busca, nunca repetir busca de empresa ou contato já pesquisado e aviso à TI com 80% do plano gasto ou login da ferramenta vencido. [A CONSTRUIR] (fonte: ~/Acervo-IA/projetos-claude/Ti01/Apify - API/PROJETO.md · COB-C5 C5-M-02)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Singu V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e calendário (DD-88), com o componente `promo-tarefas`:** quadro(s) Cadastro e homologação (herda 1316/1320/1324/1328/1806). Regras gatilho → tarefa que caem aqui: nº 12 (anexo de tarefas §3). Estado: componente extraído (promo-tarefas PRs #1 a #4 — módulo, migration-modelo, kit de eventos e vendor-sync —, mescladas em 06/12); adoção neste sistema **[A CONSTRUIR]**.
- **Robôs por etapa (anexo de automação §3.9, Singu V2):** 6 linhas de robô (5 [A CONSTRUIR], 1 [PARCIAL]); os robôs rodam no motor único do `promo-tarefas` (RB-218/RB-222), com as travas na função que executa.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: admin, manager, salesperson, moderator, user; Função de checagem no banco: `has_role`; Confere se está ativo: não; Recorte: **dono = carteira do vendedor**; Guarda na tela: `RequireAdmin`, `useRBAC`; Permissões finas: `permissions` + `role_permissions`; Auditoria: particionada + por entidade; Papel no cadastro: **nenhum**. Riscos: R7 (§5).
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 24 como herdeiro principal (12 ativos, 11 desligados, 1 arquivados) e 30 como herdeiro secundário ou canal. Ativos: 6 · [2] Fluxo Buscador - registra [A CONSTRUIR]; 7 · [3.1] Worker - Acha empresa com mesmo nome [PARCIAL]; 9 · [3] Fluxo Buscador - Cadastra cliente e empresa [A CONSTRUIR]; 36 · Atualiza registro Bitrix com imagem [A CONSTRUIR]; 68 · Busca dados cadastrais [A CONSTRUIR]; 81 · Buscar última Atualização [CONSTRUÍDO, SEM TESTE]; 160 · Extrair - Transportadoras [PARCIAL]; 223 · Processa dados transportadoras [PARCIAL]; 242 · Rodizio de Cliente [CONSTRUÍDO, SEM TESTE]; 243 · SemiWoker - contatos_history [A CONSTRUIR]; 245 · Semiworker - Cadastra empresas da nfe [A CONSTRUIR]; 294 · Worker - Busca maior pelo nome cloente [PARCIAL]. Desligados/arquivados (pos): 33, 34, 82, 109, 110, 112, 185, 189, 190, 202, 244, 249.
- **Cartões RB-nnn (15; 12 com DDL):** por onda Onda 1: 2, Onda 2: 5, Onda 6: 4, Onda 7: 1, Onda 8: 3. RB-014 (M); RB-015 (G); RB-027 (G); RB-050 (P); RB-051 (M); RB-052 (P); RB-224 (M); RB-154 (M); RB-155 (G); RB-156 (M); RB-158 (P); RB-163 (P); RB-197 (P); RB-214 (P); RB-219 (M).
- **Falhas e lacunas que citam o sistema:** FA-01, FA-02, FA-05, FA-06, FA-07, FA-09, FA-12, FA-13, FA-14, FA-15, FA-16, FA-17, FA-20, FA-21, FA-22, FA-24, FA-30, FA-31, FA-32, FA-35, FA-36, FA-46, FA-48, FA-49, FA-52 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - `pix_accounts` **existe** (migration `20260319185913_create_pix_accounts_table.sql`, aplicada em produção) com tipo, chave e favorecido, mas **sem** validação, espera de 24 h, videochamada nem histórico (DD-43); RLS desligada em 19/03 (`20260319204207…:14`) e religada em 27/11 com regra "dono do registro da empresa" (`20261127000000_legado_dormant_reativado.sql:103,138`) → **[PARCIAL]**: ligar e completar, não construir (K4-09). **Dono decidido (06/12/2026, coerente com DD-43):** a chave PIX do fornecedor e o registro da validação (videochamada, quem, quando, 24 h, titular = CNPJ) são do **Singu** (RB-015, sobre `pix_accounts`); o Singu emite `fornecedor.chave_pix.validada` / `fornecedor.chave_pix.bloqueada` (Parte 7, evento 44) e o Finance só lê. Até o RB-015 existir, a validação é registrada no Finance (PR #772) e migra depois para cá.
  - Nota e homologação de fornecedor e transportadora **já existem** (`20260329175425_create_supplier_scores_and_qualification_config.sql`, `20260330121322_create_carrier_homologations.sql`, `20260330121348_create_carrier_scores.sql`) → **[CONSTRUÍDO, SEM TESTE]** (K4-09; o manual dizia [A CONSTRUIR] no Supply/Loggi).
  - Rodízio contra DD-41/DD-52 (anel fixo com ids do Bitrix, FA-49); PR #557 em andamento.
  - Saída para o Bitrix24 criada depois do corte de 25/11 (PR #427 mesclada em 01/12; `bitrix-outbound/index.ts:3-5`, FA-21) **[DEFEITO]** contra a decisão.


---

### Promo Lux V2

**Dossiê completo:** [sistemas/Promo_Lux_V2.md](../sistemas/Promo_Lux_V2.md)

**Papel (desenho-alvo do dono):** absorve **redes sociais e fontes públicas** (Receita/CNPJá, Google Maps, sites das empresas, Instagram, LinkedIn por Lusha/Apollo) e **alimenta o Singu V2**, que é o dono do cadastro; o Lux só alimenta (DD-46, 06/12). Busca empresas e contatos com o perfil de cliente ideal (ICP). Pelo plano, a empresa entra no Singu como prospect ("não ativada" no plano antigo; vocabulário da DD-41) e cai no rodízio de carteira (dossiê §2, LX-01). Hoje o Lux manda ao Bitrix24, não ao Singu: **[A CONSTRUIR]**.

**O que ele NÃO faz (fronteiras):**
- Cadastro mestre de empresa-cliente → Singu V2 (plano-D34) (§2).
- Orçamento → Promo Gifts V4; pedido e cadência de follow-up → Promo Champions V2.1 (§2).
- Conversa por WhatsApp/e-mail com cliente → Zapp Web V2 (§2).
- Crédito → Finance; fornecedor → Supply; transportadora → Singu (DD-03, que substitui o plano-D34); o Loggi só usa os dados de API dela (§2; validação V3-C-04).
- O Lux só guarda **dado profissional público** do contato: nome, cargo, departamento, empresa, LinkedIn, e-mail e telefone corporativos. Não guarda foto, formação, habilidades, recomendações, contas pessoais nem busca da pessoa em outras redes. Coleta em massa de funcionários de um cliente só com finalidade definida e descarte do que não for usado (recomendação; LGPD = pendência jurídica). (fonte: idem · COB-C4 L02)
- Achar fornecedor (Facebook, Google Maps) e raspar produto no site dele: o Lux só descobre. O fornecedor vai ao **Singu** (papel "fornecedor"; o Supply homologa, DD-03/DD-43) e o produto vai ao **Gifts**. **[A CONSTRUIR]**, sem código. (fonte: `40 - SISTEMAS\Promo Lux\02 - Planos e Análises\01 - …Facebook.xlsx`, `20 - …Produtos - Site - Fornecedores.xlsx` · COB-C4 L03)
- Saída única: o Singu (DD-46). O Lux guarda só a fila de trabalho (fonte, data, nota ICP, situação: encontrada → enriquecida → validada → enviada) e, depois do envio, `singu_empresa_id`/`singu_contato_id`. (fonte: COB-C6 C6-LUX, C6-A-LUX)

**Quem usa:** coordenador comercial e analistas de inteligência comercial (papel `sdr` no app). O vendedor não acessa o Lux (RN-27) (§1). Na prática, em 2026: o Diretor operou pessoalmente as sessões de raspagem; Murilo Diniz (cadastro) cadastra empresas novas e repassa ao time; os SDRs fazem prospecção ativa e não operam o Lux; vendedores recebiam listas prontas (de acordo com a RN-27). (fonte: Acervo-IA `projetos-claude/Adm01/ASAAS - N8N - BITRIX24/docs/CAMADA5…`, `CAMADA3…:63-69`; COB-C6 C6-LUX, C6-A-LUX)

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://promo-lux-v2.vercel.app` (merge = deploy) (§1) |
| Repositório | `adm01-debug/Promo_Lux_V2` (público); último commit `8713c4d9a` em 06/12/2026 (§1) |
| Supabase | `pttzwlbidamibjssqiqb` (§1) |
| Departamento dono | Comercial — coordenador comercial + inteligência comercial (RN-27) (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Perfil ideal e nota (IPC Score) | Define setores, locais, porte e pesos; nota 0–100; qualificada = nota ≥ 60 (§3.2, §4.3) | [CONSTRUÍDO] |
| Empresas | Lista, filtros, ficha, favoritos, lixeira, exportar CSV (§3.2) | [CONSTRUÍDO] (exercitado: 5 empresas) |
| Raspagem Google Maps | Cria e acompanha busca por termo + cidade (§3.2) | [PARCIAL] (resultado bruto não é guardado) |
| Enriquecimento (CNPJá, site, Instagram) | Dados da Receita, extração de site com IA, perfis do Instagram (§3.3) | [PARCIAL] — o worker do CNPJá roda, mas ainda não enriqueceu nenhuma empresa (causa NÃO VERIFICADA) |
| Oráculo (decisores) | Busca decisores na Lusha/Apollo, revela e-mail/telefone (LeadContact), envia ao Bitrix (§3.2) | [PARCIAL] (12 contatos; atrás de flag) |
| Stakeholders e sinais de intenção | Decisores por empresa e sinais de compra (§3.2) | [PARCIAL] |
| Pipeline (Deals) | Funil de vendas próprio: Lead → Ganho/Perdido (§3.2, §4.5) | [CONSTRUÍDO] (fora do papel; 6 negócios) |
| Campanhas de e-mail | Sequências, A/B, envio pelo Gmail/Outlook do usuário (§3.2) | [CONSTRUÍDO, SEM TESTE] (nenhuma caixa de e-mail conectada ainda) |
| Workflows e automações | Raspar → enriquecer → pontuar → notificar (§3.2) | [CONSTRUÍDO] (deploy do motor com erro 500) |
| Mapa de empresas | Mapa por nota, com raio (§3.2) | [CONSTRUÍDO] |
| Agente IA | Chat com contexto do banco (Gemini); 5 funções chamam a IA (§3.2; validação V4-08) | [CONSTRUÍDO, SEM TESTE] (nenhuma conversa ainda) |
| API pública, webhooks, HubSpot | Chaves de API, webhooks de saída, envio ao HubSpot (§3.3) | Webhooks [CONSTRUÍDO] (1 webhook, 63 entregas); chaves de API [CONSTRUÍDO, SEM TESTE] (nenhuma chave criada); HubSpot [PARCIAL] (sem cron) |
| Outros | Acesso por agentes de IA (MCP: `mcp`, `mcp-query`), provisionamento de usuários (`scim`), verificação de e-mail (`email-verify`), análise de conversas (`conversation-intel`), detecção de tecnologias do site (`technographics-detect`) | [CONSTRUÍDO, SEM TESTE] — código; uso NÃO VERIFICADO (validação V1-A-16) |
| Operação e segurança | Workspaces, status, monitoramento, violações entre organizações, lixeira (§3.2) | [CONSTRUÍDO] |
| Fontes, dados e cuidados (C6-LUX (3), C6-A-LUX (b)) | Fontes: Receita/CNPJá (e base CNPJ), Registro.br, site oficial da empresa (vale em conflito), Banco Central (cooperativas, só conferência), Google Maps/Meu Negócio pelo raspador próprio, redes sociais da empresa (LinkedIn, Instagram, Facebook), Gupy, Portal da Transparência, PNCP, CAGED, listas de expositores de feiras. Ordem: grátis primeiro, pagas por último (Lusha, Apollo, LeadContact, PhantomBuster, BrightData, Apify), com consumo registrado e teto por busca. Meta de empresas por mês e teto de gasto: decisão pendente — ver Parte 10.2. (fonte: Acervo-IA `memorias-claude/Adm01/projects/LUX - SCRAPING/stack-and-endpoints.md`; `projetos-claude/Adm01/LUX - SCRAPING/PROJETO.md`; COB-C6 C6-LUX, C6-A-LUX) | — |
| Fontes, dados e cuidados (C6-LUX (3), C6-A-LUX (item 2)) | Empresa: CNPJ, razão social e fantasia, situação, matriz/filial, CNAEs, capital, porte, ramo, grupo econômico, fundação, endereço com IBGE e coordenadas, telefones, e-mail, site, redes, logo e cores, Place ID, vínculo cooperativo, prioridade A/B/C, nota ICP. Contato: nome, cargo, departamento (Marketing/Comunicação, Compras/Suprimentos, Feiras e Eventos, RH — 2 a 3 decisores por empresa), senioridade, LinkedIn, e-mail e telefone de trabalho, cada dado com fonte e data. (fonte: Acervo-IA `projetos-claude/Adm01/BANCO DE DADOS  - SUPABASE - EMPRESAS/PROJETO.md`; `memorias-claude/Adm01/projects/LUX - SCRAPING/overview.md`; COB-C6 C6-LUX, C6-A-LUX) | — |
| Stakeholders e sinais de intenção — complemento (C6-A-09, C6-LUX (item 4)) | Sinais a registrar e mandar ao Singu: vaga aberta na área compradora, compra pública de brindes (NF-e, PNCP), post de kit de fim de ano, expositor em feira, época do Natal (set–out) e seguir mútuo nas redes, que vale mais que curtida ou comentário (fala do dono). Envio ao Singu: [A CONSTRUIR]. (fonte: Acervo-IA `projetos-claude/Adm01/LUX - SCRAPING/PROJETO.md`; COB-C6 C6-A-09, C6-LUX) | [A CONSTRUIR] |
| Perfil ideal e nota — complemento (C6-B-06, C6-C-16) | O dono ainda não escreveu os critérios do ICP: o regulamento de 28/01/2026 deixou o campo em branco. Pistas nos documentos: médio e grande porte, por CNAE e capital social mínimo; cooperativas (crédito, saúde, agro), bancos, indústrias, órgãos federais e expositores de feiras; decisores em Compras, Marketing, RH e Eventos; época forte em setembro e outubro. Decisão pendente — ver Parte 10.2. (fonte: `~/Acervo-IA/conversas/claude/Ti01/2026-03/2026-03-02_raspar-seguidores-do-instagram_ece0e83c.md`; `conversas/gemini-web/Ti02/2026-10/2026-10-19_prospeccao-de-expositores-em-grandes-feiras_35191c53.md`; `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-09/2026-09-27_*_cQyLJFL3.md` — COB-C6 C6-B-06, C6-C-16) | — |
| Complemento (v1.2) (C6-D-LUX (só o painel Gmaps)) | Painel "Gmaps \ / Promo" (raspador do Google Maps na VPS): 4 telas (Nova busca, Jobs, Resultados, Configurações), embutido no Bitrix, mandando o lead ao Bitrix. Decisão da época: tudo próprio, sem Lovable; o endereço HTTPS dependia de um registro de DNS. [CONSTRUÍDO] em mar/2026; se ainda roda: NÃO VERIFICADO. (fonte: `~/Acervo-IA/memorias-claude/Adm01/projects/GOOGLE - PLACE - RASPAGEM - PROJETO PROMO/gmaps-promo.md`, `learnings-and-approach.md` — COB-C6 C6-D-LUX) | [CONSTRUÍDO] |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Singu V2 | Empresa ICP (razão social, fantasia, CNPJ, IE, CNAE, capital social, abertura, sócios, endereço, telefone, e-mail, site, LinkedIn, Instagram, Facebook, nota IPC) e contato (nome, cargo, departamento, LinkedIn, e-mail e telefone corporativos), como prospect + busca de stakeholders com cota | `empresa.icp_captada` (API a criar) | [A CONSTRUIR] (DD-46; LX-01 não iniciado; nenhum código: `grep -ril singu supabase src` só acha o espelho de leitura abaixo) | §6.2; COB-C4 L05 |
| Entra | Singu V2 | Espelho somente leitura de fornecedores e transportadoras | `src/hooks/useEspelhoEntidades.ts:10`, `src/components/lux/EspelhoView.tsx:122` | [CONSTRUÍDO, SEM TESTE] — PR #459 (06/12); se a sincronização já roda: NÃO VERIFICADO (`EspelhoView.tsx:254`) | COB-C4 L05 |
| Sai | Bitrix24 (SPA 1328, funil 284) | Contato + card "Cadastrado/Duplicado" | edge `oracle-push-bitrix` | [CONSTRUÍDO] — testado de ponta a ponta no CRM real em 16/07/2026 (19/19) e parado por decisão do dono de 17/07 (o resultado do Oráculo fica no Lux, separado por usuário). Pela DD-46 o destino é o Singu: [A CONSTRUIR]. Se o admin da organização vê as buscas de todos: decisão pendente — ver Parte 10.2 | §6.2; `LUSHA - API/docs/HANDOFF_ORACLE_V2_LUX.md:21,30,194` (COB-C5 C5-CL-11) |
| Sai | Sales Machine V1 | Lista de empresas, decisores, eventos | `public-api` + webhook | [DEFEITO] (contrato incompatível nos dois lados) | §6.2; `Promo_Lux_V2/supabase/functions/public-api/index.ts:4-8,311-321` |
| Sai | HubSpot | Empresas | `hubspot-sync` | [PARCIAL] (sem cron) | §6.2 |
| Sai | Qualquer sistema | `companies.insert`, `deals.update` etc. | webhooks genéricos | [CONSTRUÍDO] (exercitado: 1 webhook, 63 entregas) | §6.2 |
| Entra | Google Maps, CNPJá, Lusha, Apollo, LeadContact, Instagram | Empresas, dados da Receita, decisores | raspador, APIs e cookies | [PARCIAL] | §6.1 |
| Entra | Sistemas da empresa | — | — | — (não existe nem no plano) | §6.2 |
| Entra | Gupy (vagas), Portal da Transparência (NF-e federais), PNCP (licitações), CAGED/RAIS | Empresas que estão contratando ou comprando brindes (sinais de compra) | download/raspagem | [A CONSTRUIR] — estudo de mar/2026 | Acervo-IA `projetos-claude/Adm01/LUX - SCRAPING/PROJETO.md` ("On the horizon"); COB-C6 C6-LUX |

**Situação real hoje:**
- Banco em implantação: `companies` = 5, `scrape_jobs` = 1, `lusha_contacts` = 12; o Lux ainda não abastece os leads da empresa (§3.4). Fonte dos números: `Promo_Lux_V2/docs/estado`, 04/12/2026; banco não consultado (validação V1-A-18).
- A raspagem foi exercitada (24.919 execuções com sucesso) e ainda não guarda o resultado bruto (`scrape_results` vazio) (§6.1).
- O worker do CNPJá rodou 12.460 vezes e ainda não enriqueceu nenhuma empresa; causa NÃO VERIFICADA (§6.1).
- Nenhuma chave de API criada ainda; 1 webhook cadastrado, com 63 entregas (§3.2).
- A falha de segurança em `admin-list-companies` (mostrava empresas de todas as organizações) foi corrigida no código em 05/12 (PR #450): agora a lista filtra pelas organizações do admin. Publicação NÃO VERIFICADA (`supabase/functions/admin-list-companies/index.ts:66-70,89-97`; validação V1-A-03).
- Porte: 65 edge functions (sem contar `_shared`), 96 tabelas, ~362 arquivos de migration, 30–48 crons (§1; validação V1-A-13).
- Apify: a conta foi usada em mar/2026 **fora do Lux** (179 execuções em 3 dias, perfis de LinkedIn e Instagram de cooperativas e busca de pessoas em outras redes) e foi bloqueada por limite de gasto em 06/03/2026. No código do Lux o Apify segue sem chave. (fonte: `40 - SISTEMAS\Promo Lux\03 - APIs e Integrações\Apify - Api\diagnostico_apify_06032026.md` · COB-C4 L02)
- Hoje a captação corre por quatro caminhos paralelos, nenhum pela ponte Lux → Singu: (a) n8n → Bitrix (SPA 1328; o raspador do Maps mandava lead com origem "Gmaps · Promo"); (b) schema `prospeccao` no Supabase AtomicaBR (set–out/2026, 43 empresas do "Radar", contatos tirados em planilha); (c) planilhas do CNPJá distribuídas aos vendedores; (d) gravação direta no banco do Singu (cooperativas; em jul/2026, cada cadastro foi feito em dois bancos). Tudo vira histórico quando a LX-01 existir: o conteúdo vai ao Singu e a cópia é aposentada. (fonte: Acervo-IA `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-09/2026-09-15_*`; COB-C6 C6-LUX)
- O LinkedIn bloqueia buscas feitas de servidor (só roda pela extensão no navegador do operador ou por serviço com IP residencial); o LeadContact exige que uma pessoa digite, de tempos em tempos, o código recebido por e-mail; a Gupy é lida pelo bloco de dados da página; a NF-e federal vem melhor em ZIP mensal; o CAGED não traz nome. A conta da Apify foi bloqueada por estourar o limite do mês em poucos dias. (fonte: Acervo-IA `memorias-claude/Adm01/projects/LUX - SCRAPING/learnings.md`; COB-C6 C6-LUX, C6-A-LUX)
- Linha do tempo: 09/03/2026, primeira ideia (botão no Singu/Bitrix); 04/04/2026, repositório PROMO LUX; 14–16/07/2026, o Lux começa a substituir o n8n (Lusha + LeadContact); 30/07/2026, Lux V2 vai para o Supabase; 08 e 28/11/2026, lista de funções pendentes; 06/12/2026, regra "o Lux alimenta o Singu" (DD-46). (fonte: `~/Acervo-IA/linha-do-tempo/` (2026-03 a 2026-12) — COB-C6 C6-C-LUX item 3)

**Divergências entre o desenho-alvo e o código:**
- Nenhum código envia ao Singu, contra a DD-46; a única saída de lead é o Bitrix24, que será aposentado (`supabase/functions/oracle-push-bitrix/index.ts:80`) (§2, §6.2; validação V1-A-17).
- Tem tabela `companies` própria, paralela ao cadastro do Singu (§3.4; Singu dossiê §2 "Ressalva 3").
- Funil de vendas próprio (Pipeline Deals) sobrepõe o Champions, dono do pedido (§2).
- Campanhas de e-mail próprias sobrepõem o Sales Machine/Champions (cadência) e o Zapp (envio) (§2).
- Botões "Exportar CSV" e PDF conflitam com a regra "nenhuma informação sai do sistema" (§8).
- Homônimo: no Singu, "Lux" (`lux-trigger`/`lux-webhook`) é um fluxo n8n, não este app (§6.2).
- Divergência histórica (mar/2026): os estudos de APIs do Lux no servidor (Lusha, PhantomBuster, raspagem de fornecedores) mandavam tudo ao Bitrix24. Vale a DD-46: onde o estudo diz Bitrix24, leia Singu (empresa e contato) e Gifts (produto de fornecedor). (fonte: `40 - SISTEMAS\Promo Lux\03 - APIs e Integrações\Lusha - Api\Turbo - 2026\LUSHA_API_ENCICLOPEDIA_DEFINITIVA.md`; `Phantombuster - Api\PHANTOMBUSTER_UNIFICADO.md` §9.1 · COB-C4 L01)
- Histórico: em mar/2026 o enriquecimento de contatos gravava no banco do catálogo do Gifts (`enriched_contacts`, `enrichment_log`, `company_email_patterns`, `api_usage`), com "Bitrix fora do escopo", e o raspador do Maps empurrava leads direto ao Bitrix. Verificar se essas tabelas ainda existem no banco do Gifts; se sim, levar os contatos ao Singu e tirar do catálogo (o Gifts é dono só de produto). Nome do raspador: a matriz e o dossiê dizem "Omkar"; a memória diz imagem `gosom/google-maps-scraper` — qual roda hoje: NÃO VERIFICADO. (fonte: Acervo-IA `projetos-claude/Adm01/LUX - SCRAPING/PROJETO.md`; `projetos-claude/Adm01/GOOGLE - PLACE - RASPAGEM - PROJETO PROMO/PROJETO.md`; COB-C6 C6-A-10, C6-LUX)

**Top lacunas para cumprir o papel:**
1. Construir a ponte Lux → Singu: empresa ICP "não ativada" no rodízio e busca de stakeholders com cota (LX-01, E11-163..171) (§8).
2. Fazer os dados persistirem: guardar resultado da raspagem e fazer o enriquecimento CNPJá funcionar (§8).
3. Trocar a dependência de cookies (Lusha, LeadContact) por integração estável ou abandonar (SI-11) (§8).
4. Desligar `oracle-push-bitrix` depois da ponte com o Singu (§8).
5. Importar no Singu os cartões do Bitrix SPA 1316 (3.415) e SPA 1328 (1.464) (SI-19/SI-20) (§8, §9).
6. Conferir se a correção do vazamento entre organizações em `admin-list-companies` (PR #450, 05/12) já está publicada (§8; validação V1-A-03).
7. Decidir o destino do Pipeline Deals e das campanhas de e-mail próprias (§2, §8).
8. Três ideias dos estudos viram funções do Lux que alimentam o Singu, **[A CONSTRUIR]**: (1) empresas parecidas com os melhores clientes; (2) sinais de compra, como uma empresa contratando muito; (3) monitor de créditos das APIs pagas. (fonte: idem · COB-C4 L01)
9. LeadContact e PhantomBuster leem o LinkedIn pela API interna do site, com o cookie de uma conta logada: risco de bloqueio da conta e de quebra sem aviso. Trocar por fonte com contrato (Lusha API, Apollo) antes de escalar (SI-11). (fonte: `40 - SISTEMAS\Promo Lux\03 - APIs e Integrações\LeadContact - Api\LeadContact_Modus_Operandi.md` cap. 3; `PHANTOMBUSTER_UNIFICADO.md` §8.3 · COB-C4 L06)
10. Regras: legítimo interesse B2B, só dado profissional, origem de cada dado registrada, "não quero contato" vale para todos os sistemas pelo Singu; nada de dado sensível (V5-38), perfil pessoal, investigação de pessoa ou conta/cookie pessoal. Riscos achados a eliminar: cookie de LinkedIn de pessoa no enriquecimento e no PhantomBuster; extensão do LeadContact retirada da Chrome Web Store em 03/04/2026 por violar política; raspagem de Instagram contra os termos; pedidos de "contornar CAPTCHA"; base `prospeccao` exportando contatos em planilha; uma análise do Freeshop tentou ler pedidos de outros anunciantes (não aproveitar). (fonte: Acervo-IA `conversas/claude/Adm01/2026-03/2026-03-23_lux-01_5a2fcae1.md`; `projetos-claude/Adm01/LUX - SCRAPING/PROJETO.md`; COB-C6 C6-LUX, C6-A-LUX)
11. Canal não explorado: compras públicas e portais de compras de grandes empresas (SICAF/Compras.gov.br, SAP Ariba, Mercado Eletrônico, Portal de Compras Públicas, "Espaço do Fornecedor" das cooperativas); um monitor de licitações alimentaria o Lux com editais de brindes. Hoje não há processo nem responsável. Decisão pendente — ver Parte 10.2. (fonte: Acervo-IA `projetos-claude/Adm01/LUX - SCRAPING/docs/Inventário Completo de Portais de Compras para Fornecedores de Brindes Corporativos no Brasil.md` §7–§9; COB-C6 C6-A-08)
12. Antes de qualquer campanha por e-mail, a TI completa a autenticação do domínio: incluir no SPF todo sistema que envia, subir o DMARC de "só monitora" para "quarentena" e confirmar o DKIM ativo (estado de 2026; hoje NÃO VERIFICADO). Mudança de DNS passa pelo provedor terceirizado. (fonte: Acervo-IA `projetos-claude/Adm01/EMAIL - ANTI SPAM/PROJETO.md`; COB-C6 C6-A-13)
13. Custo das ferramentas pagas de captação (Apify, Lusha, LinkedIn, PhantomBuster) [A CONSTRUIR]: em 03/2026 a conta da Apify foi bloqueada por estourar o teto do mês em poucos dias, com gasto perdido em buscas repetidas. Regra: toda busca paga tem teto de custo por execução; o Lux confere no Singu antes e não repete empresa ou contato já pesquisado; avisa a TI quando o gasto do mês passa de 80% do plano ou quando o login da ferramenta expira (hoje há um vigia de 20 em 20 min só para o login do LinkedIn/Lusha). (fonte: ~/Acervo-IA/projetos-claude/Ti01/Apify - API/PROJETO.md; ~/Acervo-IA/projetos-claude/Ti01/LUX - INFO/PROJETO.md · COB-C5 C5-M-02)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Promo Lux V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e robôs (DD-88):** sem quadro próprio no desenho de 06/12 (anexo de tarefas §2.8); avisos e tarefas pessoais pelo Zapp.
- **Acessos:** não está entre os 14 sistemas lidos no anexo de acessos §3.1 — NÃO VERIFICADO.
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 14 como herdeiro principal (8 ativos, 5 desligados, 1 arquivados) e 2 como herdeiro secundário ou canal. Ativos: 43 · Automação bitrix/planilhas - fornecedores [A CONSTRUIR]; 44 · Automatização CNPJá - EMPRESAS(CLIENTES) [A CONSTRUIR]; 45 · Automatização CNPJá - FORNECEDORES [A CONSTRUIR]; 46 · Automatização CNPJá - TRANSPORTADORA [A CONSTRUIR]; 100 · Captação de lead - Linkedin [PARCIAL]; 222 · Processa dados - Linkedin [PARCIAL]; 226 · Prospecção B2B - Sub-Workflow Perfis [PARCIAL]; 234 · Refesh Cookie Lusha [PARCIAL]. Desligados/arquivados (pos): 145, 159, 188, 191, 225, 236.
- **Cartões RB-nnn (3; 0 com DDL):** por onda Onda 6: 2, Onda 8: 1. RB-153 (G); RB-157 (M); RB-198 (P).
- **Falhas e lacunas que citam o sistema:** FA-13, FA-21, FA-24, FA-36, FA-54 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Única saída é o Bitrix (`oracle-push-bitrix/index.ts:80`); envio ao Singu (DD-46) **[A CONSTRUIR]**.
  - Motor Lusha (`lusha-search`) é o mesmo do fluxo `Captação de lead - Linkedin` (pos 100) **[PARCIAL]**; depende do cookie de sessão do painel da Lusha (N5 §4 item 5 — decisão pendente).


---

## 2. Comunicação

### Zapp Web V2

**Dossiê completo:** [sistemas/Zapp_Web_V2.md](../sistemas/Zapp_Web_V2.md)

**Papel (desenho-alvo do dono):** canal único de toda comunicação da empresa, interna e com o cliente, humana ou automática. Lê telefone e WhatsApp do Singu. Os outros sistemas deveriam mandar mensagens por ele.
- **Contexto da conversa (DD-47, 06/12):** ao lado de cada conversa, o Zapp mostra o que o **Singu** sabe do contato (quem é, empresa, carteira e vendedor, status ativo/ex-cliente/prospect, marca, consentimento) e o que o **Champions** sabe do negócio (orçamento e validade, pedido e etapa, cadência, crédito e boleto do Finance, pós-venda). Lê na hora, filtrado por carteira e departamento (RN-30), **sem cópia editável**. Desenho completo: `anexos/ZAPP-CONTEXTO-CHAMPIONS-SINGU.md`.
- **Histórico no Singu (DD-45):** cada mensagem de WhatsApp, ligação de WhatsApp e SMS (recomendação: SMS pelo Zapp) vira `interacao.registrada` no Singu, guardada para sempre. A limpeza de 730 dias do Zapp foi **desligada por decisão do dono** (Zapp #3714 mesclada em 06/12/2026 22:09 UTC e aplicada: 0 rotinas `lgpd-*`, prazos 36.500 dias).
- **Entrega dos avisos de outros sistemas:** avisos financeiros gerados pelo Finance (DD-42) e o comprovante de pagamento que o Compras (Supply) envia ao fornecedor (dono, 06/12).

**O que ele NÃO faz (fronteiras):**
- Cadastro mestre de empresas e contatos: é o Singu V2. Os `contacts` do Zapp são "contatos de conversa", chaveados por telefone (dossiê §2), e ficam só como índice da conversa: correção de cadastro é feita no Singu (DD-47).
- Catálogo e preços: é o Promo Gifts V4. O Zapp só lê o catálogo para mandar o cartão do produto (§2).
- Orçamento, pedido, etapas e comissão: é o Promo Champions V2.1. O Zapp não tem pedido (§2).
- Servidor do WhatsApp: a Evolution GO roda fora do repositório, numa VPS da Hostinger (§2).
- Não é multiempresa: é single-tenant por decisão do dono (§2).

**Quem usa:** papéis admin, supervisor e agent (atendente). Em 03/11 eram 4 admins, 3 supervisores e 4 atendentes. Os cargos reais (vendedor, SDR, compras) estão NÃO VERIFICADO (§1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://zapp-web-v2.vercel.app`. Atenção: `zappweb.app.br` serve a V3, não a V2 (§1) |
| Repositório | `adm01-debug/Zapp_Web_V2` (público) |
| Supabase | `tnnnlkbymytvtqngbbqh`. Também lê o Singu (`pgxfvjmuubtbowutlide`) e o Gifts (`doufsxqlfjyuvxuezpln`) |
| Departamento dono | NÃO DEFINIDO ("(a preencher)" no servidor) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Chat (caixa de entrada) | Conversas em tempo real: responder, transferir, encerrar com motivo, IA, enviar produto | Receber e enviar [CONSTRUÍDO]; transferir e encerrar [CONSTRUÍDO]: 5 transferências nos últimos 30 dias (a última em 04/12) e 17 encerramentos na vida toda (consulta de 06/12; V1-B-03) |
| Filas, SLA e distribuição | Filas com rodízio, menos ocupado ou por habilidade; prazos de 1ª resposta | [CONSTRUÍDO] o rebalanceamento foi corrigido (PR #3554, na main desde 05/12) e roda sem falha; o fechamento automático de conversas inativas roda por cron (PR #3570). As PRs #3458 e #3476 foram fechadas sem merge (V1-B-02) |
| Teams (chat interno) | Conversa entre colaboradores e departamentos | [CONSTRUÍDO] tela; em implantação: 4 mensagens até 06/12 (V1-B-08) |
| E-mail e Gmail | Caixa de e-mail ligada ao contato e cliente Gmail completo | [CONSTRUÍDO] exercitado: 3.427 e-mails, o último em 08/10 (V1-B-08) |
| Telefonia | Discador SIP e histórico de chamadas | [PARCIAL] a gravação depende do Bitrix (§3.2 A) |
| Tarefas e agendamentos | Tarefas da conversa e mensagens agendadas | [CONSTRUÍDO] (§3.2 A) |
| Contatos e CRM 360 | Contatos por tipo (cliente, fornecedor, transportadora, colaborador, prestador) + ficha 360 lida do Singu | [CONSTRUÍDO]; banco em implantação (§3.2 B; V4-10) |
| Catálogo | Busca produtos no Promo Gifts e envia o cartão ao cliente | [CONSTRUÍDO, SEM TESTE] código (§3.2 B). A tabela local `products` do Zapp não tem escrita no código (só leitura em `src/hooks/chat/useRecommendedProducts.ts:75`): é tabela sem cadastro, não catálogo paralelo (V4-10) |
| Talk X (campanhas) | Disparo em massa com público, modelo, A/B, opt-out e limite de 500 por dia por conexão | [CONSTRUÍDO, SEM TESTE] motor; em implantação: 10 campanhas criadas (9 rascunhos, 1 cancelada), nenhuma disparada ainda (V1-B-08) |
| Multiplix | Disparo em massa para empresas do Singu, filtradas por papel, ramo e UF | [PARCIAL] 11 de 200 etapas feitas; ainda sem disparo (§3.2 C) |
| Chatbot e automações | Robô de 1º atendimento e regras automáticas | [CONSTRUÍDO] chatbot; [PARCIAL] automações (§3.2 C) |
| IA (copiloto) | Resumo, sugestão de resposta, objeções, risco de perda, voz | [PARCIAL] 77% das chamadas falhavam antes da PR #3544 (§3.2 D). 8 funções com IA, todas chamando o provedor direto, sem o Fator X (V4-08) |
| Conexões e Monitor Evolution | Conectar o número por QR, saúde e reconexão automática | [CONSTRUÍDO] 1 conexão ativa (§3.2 E) |
| Omnichannel | Instagram, Telegram, Messenger, Webchat | [PARCIAL] 100% das mensagens são de WhatsApp (§3.2 E) |
| Segurança, LGPD e admin | Bloqueio de IP/país, passkeys, consentimento, auditoria | [CONSTRUÍDO]/[PARCIAL] (§3.2 E) |
| Contexto do cliente vindo do Singu e do Champions (DD-47) | Painel ao lado da conversa: identificação, carteira, marca, perfil, histórico de interações (Singu); orçamento, pedido e etapa, cadência, crédito, NPS (Champions) | Singu: [PARCIAL] — lê pela RPC 360 com a **chave de serviço do Singu** e **sem filtro por carteira** (qualquer atendente vê o perfil comportamental); roteamento pela carteira do Singu [A CONSTRUIR]. Champions: [A CONSTRUIR] (0 referências). A aba "Propostas em aberto" é [DEFEITO]: lê a tabela local vazia `sales_deals`, não o Champions (`src/components/inbox/tabs/SalesViewTab.tsx:18-40`) (anexo Z-01..Z-20) |
| SMS (recomendação: o Zapp é o dono do SMS — DD-45; decisão pendente — ver Parte 10.2) | Enviar e receber SMS e registrar no Singu | [A CONSTRUIR] — só o plano com o provedor SMSDev (`docs/integracoes/PLANO_GATEWAY_MENSAGENS_SMS_102_ETAPAS.md`) |
| Complemento (v1.2) (C6-A-07) | Regras propostas para o disparo em massa (ADR-007, 26/09/2026; aceite do dono NÃO VERIFICADO): até 500 mensagens por dia por número e 200 destinatários por envio sem confirmação extra; intervalo de 5 a 15 s com "digitando…"; pausa da conexão após 3 falhas seguidas ou aviso de bloqueio. Fornecedor e transportadora podem receber; ~~cliente só se escreveu nos últimos 180 dias~~ — **recusado pelo dono**: vale "todos aptos" por padrão (ADR-007 de 26/09, reconfirmado em 03/11; FA-46); consentimento "revogado" nunca recebe (DD-93 c); quem disse "PARE" sai de todas as listas; telefone geral da empresa só para fornecedor e transportadora. (fonte: Acervo-IA `projetos-claude/Adm01/ZAPP WEB V2 - REDESIGN/docs/ADR-007-MULTIPLIX.md` D2–D4; COB-C6 C6-A-07) | NÃO VERIFICADO |
| Complemento (v1.2) (C6-B-11 (parte do Zapp)) | Regra do dono, decidida em fev e reforçada em ago/2026 depois de uma perda de dados: cada atendente vê só as conversas atribuídas a ele. O histórico de outro colega é pedido ao coordenador. Se o Zapp já aplica: NÃO VERIFICADO. (fonte: `~/Acervo-IA/conversas/gemini-web/Ti02/2026-02/2026-02-10_mudanca-de-permissoes-whaticket_fe621a33.md`; `…/2026-08/2026-08-10_acesso-ao-whaticket-nova-politica_f0a2dba4.md` — COB-C6 C6-B-11) | NÃO VERIFICADO |
| Tipo de cada mensagem | todo envio leva o tipo, informado pelo sistema que pede: **transacional** (proposta pedida pelo cliente, confirmação de pedido, boleto, NF, comprovante, rastreio, cotação a fornecedor) sai das 7h às 21h, todo dia, fora da cota, e chega mesmo a quem saiu do marketing; **marketing** (cadência, campanha, follow-up de proposta) só seg–sex 8h–18h, em dia útil, dentro da cota do número, nunca a descadastrado; **interna** (alertas ao time). O canal vem do cadastro do contato no Singu; sem canal, não sai. Falha volta ao sistema que pediu, com o motivo. "Não me mande nada" = bloqueio total, decidido e registrado por uma pessoa; lista de descadastro única (fonte: ~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-execucao-E10.md:216, :347, :611, :947, :1077; …/claude-planos-10-Zapp_Web_V2.md:15, :21 · COB-C5 C5-E3-02, C5-PL-12) | [A CONSTRUIR] (plano ZA-01/02/04/07/08) |
| Linhas e ciclo do número | uma linha por vendedor + linhas de setor (Financeiro, Compras, Logística, Marketing, Gravação), cada uma com prazo de 1ª resposta, limite de conversas e horário. Número novo passa por **aquecimento** (14 dias no plano CH-52; 2–3 semanas no plano-D28) só com mensagens transacionais antes de entrar em cadência. Número banido ou caído: as cadências do vendedor param e as conversas vão para a linha do setor; aparelho desconectado há 10 min avisa a TI; perda ou roubo: a TI derruba a sessão e gera QR novo (fonte: …/claude-planos-execucao-E10.md:479, :2553, :2755; …/claude-planos-execucao-E01.md:1001-1002, :2692; …/claude-planos-10-Zapp_Web_V2.md:82, :94 · COB-C5 C5-E3-03, C5-PL-12, C5-E1-16) | [A CONSTRUIR] (plano ZA-03/24/26, CH-15/52) |
| Fator X fora do ar | o Zapp responde "estou indisponível, retorno em breve" no máximo 1 vez por hora por contato, guarda a mensagem e a entrega quando o Fator X voltar (o plano 10 fala em passar à fila humana); nenhum outro sistema responde sozinho (fonte: …/claude-planos-execucao-E10.md:2363; …/claude-planos-10-Zapp_Web_V2.md:66 · COB-C5 C5-E3-04, C5-PL-12) | [A CONSTRUIR] (plano ZA-22) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | WhatsApp (Evolution GO, instância `PRINCIPAL`) | Mensagens recebidas, inclusive respostas dadas pelo celular | webhook `evolution-webhook` | [CONSTRUÍDO] exercitado: 9.187 mensagens recebidas em 7 dias (reconferência de 06/12; a medição de 02/12 deu 10.089) | §6.1; V1-B-09 |
| Sai | WhatsApp (Evolution GO) | Mensagens do atendente | fila `enqueue_outbound_message` → `message-delivery` | [CONSTRUÍDO] | §6.1 |
| Entra | Singu V2 | Ficha 360, empresa por telefone, busca, público do Multiplix | leitura direta de banco (`crm-integration`, `multiplix-audience`) | [CONSTRUÍDO] | §6.2 |
| Sai | Singu V2 | Interação de cada conversa encerrada. Alvo (DD-45): `interacao.registrada` para cada mensagem, ligação de WhatsApp e SMS | outbox `crm_sync_outbox` → RPC `sync_interaction_from_zapp` | [DEFEITO] — manda só um resumo por conversa encerrada, não cada interação; construído nas duas pontas; 474 conversas antigas (26/09 a 05/10) nunca foram enviadas porque faltam 2 segredos no cofre do Zapp (só o dono cadastra, DD-23). Cadastrar os segredos envia só essas antigas: item novo só nasce quando o atendente encerra a conversa na tela do Zapp | §6.2; commit `1d57bbfdf48`; V1-B-01 |
| Sai | Singu V2 | Edição de campos de empresa e contato | `crm-integration` (`MUTABLE_FIELDS`) | [CONSTRUÍDO, SEM TESTE] código — **contra a DD-47** (o Zapp lê, não edita); recomendação Z-D3: o botão abre a ficha no Singu | §6.2; `supabase/functions/_shared/crm-integration-contract.ts:23-37` |
| Entra | Promo Champions V2.1 | Orçamento, pedido e etapa, cadência, crédito e boletos, NPS (`champions.cliente.resumo`, `champions.pedido.status` e demais `champions.*`) | consulta assinada + evento | [A CONSTRUIR] — DD-47 | anexo do Zapp §6 |
| Entra | Promo Finance V2 / Promo Supply V2 | Avisos financeiros automáticos (DD-42) e comprovante de pagamento ao fornecedor (enviado pelo Compras) | API de envio do Zapp | [A CONSTRUIR] — depende da porta de entrada para outros sistemas (linha abaixo) | Parte 7 §3, eventos 17 e 45 |
| Sai | Fator X V2 | Contatos e mensagens de WhatsApp | leitura direta de banco pelo Fator X | [DEFEITO] — o Fator X lê o banco legado `rhqfnvvjdwvnulxybmrk` ("backupgiftstore") em vez do banco do Zapp `tnnnlkbymytvtqngbbqh` | `Fator_X_V2/supabase/functions/datahub-query/index.ts:55,197-202,1263`; `Fator_X_V2/src/services/datahubService.ts:184`; V3-C-12 |
| Entra | Promo Gifts V4 | Produtos, variações, categorias, fornecedores | leitura direta (`promogifts-catalog`) | [CONSTRUÍDO, SEM TESTE] código | §6.5 |
| Entra/Sai | Gmail | E-mails do atendente | OAuth + sincronização a cada 5 min | [CONSTRUÍDO, SEM TESTE] código | §6.5 |
| Sai | Bitrix24 | Lead a partir da conversa, contatos, chamadas | edge `bitrix-api` | [PARCIAL] falta `BITRIX_WEBHOOK_URL` | §6.5 |
| Entra | Outros sistemas (Lalamove, Supply…) | Pedido de envio de mensagem | gateway `integration-send` | [A CONSTRUIR] plano de 102 etapas em `docs/integracoes/PLANO_GATEWAY_MENSAGENS_SMS_102_ETAPAS.md`, 0 feitas; `public-api` responde 410 (`public-api/index.ts:7`). Hoje o Zapp só aceita envio de pessoa logada nele | §6.3; V1-B-12 |

**Situação real hoje:**
- Em implantação: a equipe ainda responde pelo celular. Medição de 02/12 (repositório): 10.089 mensagens de clientes em 7 dias e só 3 respostas pela tela. Reconferência de 06/12: 9.187 mensagens recebidas em 7 dias, 626 respostas dadas no celular e nenhuma pela tela; último login em 21/11 (V1-B-09, consulta de 06/12) (§1; `docs/PRONTO_PRODUCAO.md:14-24`).
- Transferir funciona: 5 transferências nos últimos 30 dias, a última em 04/12. Encerrar existe: 17 encerramentos na vida toda, o último em 27/09. As 3.098 conversas abertas são porque a equipe responde pelo celular, não por defeito (V1-B-03; `docs/PRONTO_PRODUCAO.md:29-30`).
- O histórico do cliente no Singu ainda não recebe atendimentos do Zapp. O que destrava de verdade: os 2 segredos (só o dono cadastra) + a equipe atendendo e encerrando as conversas no Zapp (§6.2; V1-B-01).
- Tamanho: 94 edges, 228 tabelas, 1.200 migrations, 35 crons. Último commit da main: 06/12/2026 (§1).
- Dois "Zapp" no ar: a V3 (`zapp.atomicabr.com.br` e `zappweb.app.br`) roda em outro banco e com outra Evolution (§10). O Zapp Web V3 **não é a próxima versão**: o V2 é o definitivo (DD-25, plano-D20). Do V3 entram no V2 só: linhas por vendedor e por setor; filas, transferência, notas e prazo do atendimento; segurança (segundo fator, limite de tentativas, bloqueio por país); agendamento de campanha, se o Multiplix não tiver. A gamificação de atendentes do V3 não entra (é do Champions). Depois do porte, `zappweb.app.br` aponta para o V2 e o V3 é arquivado, sem migrar dados (ZA-14..ZA-20; ficha curta em [Zapp Web V3](#zapp-web-v3)) (fonte: `claude-planos-execucao-E10.md:1624,1711-2075,2148` · COB-C5 C5-E3-01).
- Em 05/10/2023 a Brasil Marcas contratou uma software house externa para novas funções do antigo ZappWeb (2 módulos, 83 requisitos, 29 dias úteis, código da Promo). A entrega não foi cumprida. Lição: o código fica no GitHub da Promo, com a regra de PR. (fonte: `40 - SISTEMAS\Zapp Web\01 - Ideias e Requisitos\Execução Contrato\Contrato Zappweb assinado.pdf`, Anexos I/II · COB-C4 Z01)
- Retrato de mar/2026 da Evolution: instância principal ligada (Baileys v2.3.7), ~369 mil mensagens desde set/2025, ~7,7 mil contatos, 3,4 mil conversas, 217 grupos; webhook com só 2 eventos; nenhum chatbot ativo. (fonte: `40 - SISTEMAS\Zapp Web\03 - APIs e Integrações\Evolution - Api\Evolution_API_Diagnostico_LIVE.html` · COB-C4 Z03)

**Divergências entre o desenho-alvo e o código:**
- O Zapp não tem API para os outros sistemas mandarem mensagens: a `public-api` responde 410 e o gateway existe só em plano (§6.3). Hoje ele só aceita envio de uma pessoa logada nele (`message-delivery` com `verify_jwt = true`, `supabase/config.toml:49-50`); falta a "porta de sistemas", com chave própria por sistema e aviso de entregue/lido (V1-B-12).
- Oito sistemas mandam WhatsApp sem o Zapp: Singu, Champions, Fator X, DP V3, Sentinela, Visão, Loggi e o site Promo Brindes. O Lalamove usa a Evolution como reserva. E 4 fluxos n8n de alerta mandam direto pela Evolution `wpp2`: "QR Alert — wpp2", "QA Imagens → WhatsApp Alert v2", "zapp-health-guard → WhatsApp Alert" e "Infra Health Guard → WhatsApp Alert v2" (§6.4; V4-09).
- O Zapp tem cadastro próprio de contatos (nascem do número de WhatsApp de quem escreve), ainda sem ligação com o Singu. O vínculo `crm_contact_links` (contato do Zapp ↔ contato do Singu) está construído, mas vazio até a fila Zapp → Singu rodar; serve de modelo de código para os outros sistemas (§8 item 13; V1-B-04, B-05; V4-10).
- A tela e a tabela de negócios `sales_deals` existem, mas nunca foram usadas: basta esconder a tela, não há dado a migrar (V1-B-07).
- A "carteira" do Zapp (`client_wallet_rules`, atendente ↔ conexão) é só estrutura, vazia: não há carteira paralela em uso. Quando ligar, ler a carteira do Singu em vez de preencher essa tabela (§8 item 13; V1-B-06).
- Ainda tem ponte com o Bitrix24 (`bitrix-api`) (§6.5).
- A comunicação interna existe (Teams), em implantação: 4 mensagens até 06/12 (§3.2 A; V1-B-08).
- Encerrar com "Venda realizada" não gera pedido em lugar nenhum (§4.1).
- Divergência histórica (2023–24): "proibido ligar pelo WhatsApp" (a telefonia era VoIP, Sonax/Microsip). Hoje a ligação de WhatsApp passa pelo Zapp e fica no histórico do Singu (DD-45). Regra nova "ligar só pelo Zapp, nunca pelo WhatsApp do celular": decisão pendente — ver Parte 10.2. (fonte: `40 - SISTEMAS\Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\Equipe\Time de Rio Verde\00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx` · COB-C2 C2-27)
- 7 dos 9 documentos da pasta `Loggi Flow\01 - Ideias e Requisitos\Funcionalidades` do servidor são do Zapp. As metas de atendimento deles (1ª resposta em 5 min, 2 min se urgente; resolução em 2 h; 24 h → aguardando cliente; fechamento automático em 7 dias) não são regra do dono: conferir com o modelo de atendimento rápido antes de usar. (fonte: servidor `…\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\FLUXOS-PROCESSO-BPMN.md`, `ZAPP-ESPECIFICACAO-TECNICA-COMPLETA-V2.md`; COB-C3 C3-F21)
- A ficha lista Talk X e Multiplix lado a lado como disparo em massa, sem dizer qual é o oficial. Pelo plano ZA-19 o disparo em massa de WhatsApp é o **Multiplix**; o Champions fica só com e-mail em massa. (fonte: …/claude-planos-execucao-E10.md:2075 · COB-C5 C5-E3-02)
- Número do vendedor que sai: os planos divergem. CH-74 e o texto da RN-19 mandam o número junto com a carteira para o substituto; ZA-24 e o plano 10 mandam o número para a linha do setor (mensagem a quem saiu vira lead). Decisão pendente — ver Parte 10.2. (fonte: …/claude-planos-execucao-E10.md:2553; …/claude-planos-execucao-E01.md:3803; …/claude-planos-10-Zapp_Web_V2.md:82 · COB-C5 C5-E3-03, C5-PL-12)
- O Zapp distribui conversa sozinho (gatilhos `auto_assign_contact`/`auto_assign_to_queue_agent`, rodízio, menos ocupado ou habilidade, rebalanceio a cada 5 min). A RN-06 manda o número geral para a fila única com distribuição **manual** pelo coordenador comercial. Para cumprir a RN-06: fila do número geral em modo manual; rodízio automático só em filas internas (Compras, Logística, Financeiro). Conversa no número do vendedor fica com ele (plano-D7). Em set/2026, 99,5% dos contatos do Zapp não tinham dono. (fonte: `ZAPP WEB V2 - MELHORIAS/docs/PLANO_ZAPP_WEB_V2_100_ETAPAS.md:302-308`; `docs/HANDOFF_ZAPP_WEB_V2_20260901.md:433-438`; dossiê `Zapp_Web_V2.md` §4.2 — COB-C5 C5-LG-10)
- **Divergência histórica:** o Zapp V1 e o antigo "FATOR X" (abr/2026) tinham funil de negócios e de pagamento próprio (`evolution_deals`: novo cliente → novo pedido → pagamento pendente → pago); no alvo, funil é do Champions, pagamento do Finance, e o Zapp só transporta a conversa. (fonte: `LOVABLE - MCP/docs/ZAPP_WEB_NEW_KB.md:46-57,123` — COB-C5 C5-IF-08)

**Top lacunas para cumprir o papel:**
1. Construir o gateway de mensagens (`integration-send` + webhooks de status) para os outros sistemas enviarem pelo Zapp: 0 de 102 etapas (§6.3, §8 item 1; V1-B-12).
2. Esconder a tela de negócios (`sales_deals`, ainda vazia: banco em implantação) e, quando ligar a carteira, ler a do Singu. Transferência, encerramento e filas já estão construídos (PRs #3554 e #3570 na main) (V1-B-02, B-03, B-06, B-07).
3. Cadastrar os 2 segredos da fila Zapp → Singu (só o dono, DD-23): isso envia as 474 conversas antigas; as novas dependem de a equipe encerrar as conversas no Zapp (§6.2; V1-B-01).
4. Migrar para o Zapp os envios diretos dos 8 sistemas, a reserva do Lalamove e os 4 fluxos n8n de alerta (§6.4; V4-09).
5. Levar a equipe a atender e encerrar as conversas pela tela, e não pelo celular (§8 item 4).
6. Marcar a data do corte e apontar `zappweb.app.br` para o V2; o V3 fica arquivado (DD-25) (§10; COB-C5 C5-E3-01).
7. Expurgo LGPD de 730 dias: o dono decidiu **desligar** (DD-45, histórico para sempre); feito: Zapp #3714 mesclada em 06/12/2026 22:09 UTC e aplicada (0 rotinas `lgpd-*`, prazos 36.500 dias). Pedido de eliminação e opt-out ficam como pendência jurídica (DD-51) (§8 item 5; anexo do Zapp §4.4).
8. Mandar ao Singu **cada** interação (mensagem, ligação de WhatsApp, SMS), não só o resumo da conversa encerrada, com colaborador do DP e pedido/orçamento ligado (DD-45; anexo do Zapp §6.3 passo 2).
9. Ler o contexto do Champions e filtrar o do Singu por carteira e departamento; trocar a aba "Propostas em aberto" para ler o Champions; parar de editar o cadastro do Singu (DD-47; anexo Z-D3, Z-D4).
10. **Biblioteca de mensagens-modelo por departamento [A CONSTRUIR]:** Compras (comprovante de pagamento ao fornecedor — XBZ, Spot, Asia, Só Marcas, União/Pontual —, O.S. para gravadora e fabricante, cotação de produto, gravação e DTF, consulta de estoque, troca e devolução na XBZ, acompanhamento de O.S.); Logística (cotação de frete, "atende esta cidade? qual o prazo?", aviso de entrega); Financeiro (NF de faturamento, data de faturamento); Comercial (acompanhamento de proposta). O sistema do passo dispara, sempre pelo Zapp (comprovante ao fornecedor = Compras, DD-43). (fonte: `40 - SISTEMAS\Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Modelos - Whatsapp - Templates.xlsx` e vizinhos · COB-C2 C2-01)
11. Termos de Uso próprios do Zapp: **[A CONSTRUIR]** se for oferecido a terceiros. Há no servidor só um modelo de referência de terceiro (Whaticket). (fonte: `40 - SISTEMAS\Zapp Web\01 - Ideias e Requisitos\Modelagem - ZappWeb\Termos de Uso (D9FE7EA0).docx` · COB-C4 Z02)
12. Casar o contato novo do WhatsApp com o cadastro do Singu pela regra da Parte 2.1 (o Singu vence no cadastro; o Zapp guarda o dado de atendimento). Em 24/09/2026, ~77% dos contatos do WhatsApp não existiam no CRM. (fonte: Acervo-IA `…/claude-PLANO_BANCO_UNICO_SINGU_200_ETAPAS.md` §8 item 4; COB-C6 C6-A-06)
13. SMS (Comtele): só estudo de mar/2026 (gatilho, envio a grupo, agendamento, resposta na ficha do cliente, status de entrega, alerta de saldo baixo). Se adotado, passa pelo Zapp e respeita o mesmo "PARE". Cuidado: na API da Comtele duas rotas "listar" criam registros. [A CONSTRUIR] (fonte: Acervo-IA `projetos-claude/Adm01/ANÁLISE - API - COMTELE/docs/Comtele_API_Analise_Completa.md` §9; COB-C6 C6-A-12)
14. Antes de desligar as linhas antigas, trazer para o Zapp todo número que o cliente conhece (ex.: linha 44 do Whatcrm); senão o cliente que salvou o número fala com o vazio (plano ZA-26). (fonte: …/claude-planos-execucao-E10.md:2755; …/claude-planos-10-Zapp_Web_V2.md:94 · COB-C5 C5-E3-03, C5-PL-12)
15. **Alarme de silêncio** [A CONSTRUIR]: avisar quando não chega mensagem há X horas em horário comercial (em 2026 um número ficou um mês desconectado sem ninguém notar, na linha V3/Evolution Stack). Alertas internos precisam de segundo canal (e-mail ou aviso no sistema), não só o mesmo WhatsApp. Mensagem tentada com o WhatsApp fora do ar falha na hora ou fica na fila: decisão pendente — ver Parte 10.2. (fonte: `EVO API - SUPABASE SELF HOSTED/docs/AUDITORIA_EXAUSTIVA_EVO_API_20260703.md:20-31`; `RELATORIO_EXECUCAO_10_10_20260703.md:20`; `N8N - API/docs/Relatorio_n8n_Promo_Brindes_Marco2026.md:294` — COB-C5 C5-LG-11)
16. Mídia de clientes (fotos, áudios, documentos) ficava em pastas abertas a quem tivesse o link: "os 7 buckets são públicos" (set/2026; correção E43 pendente com o dono). Estado atual: NÃO VERIFICADO. Conferir e, se abertas, trocar por link temporário assinado, em janela combinada com o dono. (fonte: `ZAPP WEB V2 - MELHORIAS/docs/PLANO_ZAPP_WEB_V2_100_ETAPAS.md:22,454` — COB-C5 C5-LG-14)
17. Ficam protegidos (não desativar, pausar nem apagar sem decisão do dono) os bancos antigos com conversas de clientes: `allrjhkpuscmgbsnmjlv` (Zapp V1 no Lovable; o plano de abr/2026 previa desativá-lo e apagar o `legacy_staging` em 30 dias); `tdprnylgyrogbbhgdoik` (antigo "FATOR X", 43 mil registros migrados em 14/04/2026); schema `evo` da VPS (histórico da `wpp2`, ~1,18 milhão de mensagens e ~10 mil contatos em abr/2026). (fonte: `LOVABLE - MCP/docs/HANDOFF_v3_ZAPP_WEB_MIGRATION (9284a9).md:16,30,35,136`; `LOVABLE - MCP/docs/ZAPP_WEB_Diagnostico_Webhook.docx:48-50` — COB-C5 C5-IF-04)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Zapp Web V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e calendário (DD-88), com o componente `promo-tarefas`:** quadro(s) "Minhas tarefas" de todos os sistemas (cópia editável, o dono vence) — não é dono de quadro de negócio. Regras gatilho → tarefa que caem aqui: nº 2, 31 (anexo de tarefas §3). Estado: componente extraído (promo-tarefas PRs #1 a #4 — módulo, migration-modelo, kit de eventos e vendor-sync —, mescladas em 06/12); adoção neste sistema **[A CONSTRUIR]**.
- **Robôs por etapa (anexo de automação §3.11, Zapp Web V2):** 6 linhas de robô (2 [A CONSTRUIR], 3 [CONSTRUÍDO]); os robôs rodam no motor único do `promo-tarefas` (RB-218/RB-222), com as travas na função que executa.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: admin, manager, supervisor, agent, special_agent, dev (enum **só no snapshot**, não em migration); Função de checagem no banco: `zapp.has_role`, `user_has_permission`; Confere se está ativo: não; Recorte: responsável pelo contato **ou** admin/supervisor; **departamento e fila não aplicados**; Guarda na tela: menu por papel (`requiredRoles`); Permissões finas: `zapp.permissions` + `role_permissions`; Auditoria: `audit_logs` + `log_security_event`; Papel no cadastro: agent. Riscos: R4, R5 (§5).
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 17 como herdeiro principal (7 ativos, 10 desligados, 0 arquivados) e 45 como herdeiro secundário ou canal. Ativos: 2 · [1.1] Fluxo buscador - processa conversa [A CONSTRUIR]; 65 · ⚡ Bootstrap Alert — wpp2 Recreate Detector fica no n8n; 175 · Infra Health Guard → WhatsApp Alert v2 fica no n8n; 229 · QR Alert — wpp2 reconexao automatica fica no n8n; 295 · Worker - classifica conversa [PARCIAL]; 296 · worker - formata mensagem [PARCIAL]; 301 · zapp-health-guard → WhatsApp Alert fica no n8n. Desligados/arquivados (pos): 4, 5, 132, 133, 158, 293, 302, 303, 304, 305.
- **Cartões RB-nnn (8; 4 com DDL):** por onda Onda 0: 1, Onda 1: 1, Onda 2: 2, Onda 5: 1, Onda 7: 1, Onda 8: 2. RB-007 (M); RB-026 (G); RB-031 (M); RB-048 (G); RB-150 (M); RB-164 (P); RB-195 (P); RB-217 (P).
- **Falhas e lacunas que citam o sistema:** FA-02, FA-04, FA-06, FA-07, FA-08, FA-10, FA-13, FA-15, FA-20, FA-21, FA-22, FA-25, FA-30, FA-31, FA-32, FA-33, FA-34, FA-35, FA-37, FA-41, FA-42, FA-43, FA-45, FA-46, FA-47, FA-48, FA-52, FA-53, FA-54 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Limpeza de 730 dias **desligada e aplicada em 06/12** (PR #3714 mesclada: 0 jobs `lgpd-*`, prazos 36500 dias, ledger `20261204190000`) — DD-45 [CONSTRUÍDO]; alerta sobre migrations não chegadas à `main` na PR #3709 (aberta) e na #3713 (aberta): a migration `20261205150000_058_agendar_jobs_lgpd_purge.sql` religaria `lgpd-purge-talkx-dados` (histórico de campanha) **e** `lgpd-purge-voice-logs` (comandos de voz, 30 dias) — o dono decidiu guardar a voz para sempre (DD-101): **não mesclar a 058 com esses jobs**.
  - Módulo Tarefas (WorkItem, 72 testes) virou a fonte do `promo-tarefas` (PR promo-tarefas #1) — o Zapp será a tela "Minhas tarefas" de todos (DD-88) **[A CONSTRUIR]** a sincronia.
  - `bitrix-api` ainda cria lead no Bitrix (DIV-A10) **[DEFEITO]** a desligar (PR #3663).


---

### Hello V3

**Dossiê completo:** [sistemas/Hello_V3.md](../sistemas/Hello_V3.md)

**Papel (desenho-alvo do dono):** central telefônica da empresa (softphone no navegador, filas, gravação e IA). Deve ler telefone e WhatsApp do Singu e substituir a telefonia do Bitrix24. Ligação recebida deveria virar lead no Champions e registro no contato do Singu (decisão plano-D8, dossiê §2). Voz é do Hello: DD-18 (Hello = voz, Zapp = texto) e plano-D8, decidido pelo dono em 26/11 (Hello = telefone; Zapp = WhatsApp e e-mail) (V4-13, V5-01).

**O que ele NÃO faz (fronteiras):**
- WhatsApp e e-mail com o cliente: é o Zapp Web V2 (plano-D8). A Inbox do Hello só recebe; não há envio de WhatsApp no código do Hello (§2; V4-09).
- Dono do cliente e da empresa: Singu V2 / Promo Lux V2 (§2).
- Pedido, pós-venda, metas, ranking e comissão: Promo Champions V2.1 (§2).
- Cadastro de funcionários e ramais: planejado vir do Departamento Pessoal V3 (HE-03) (§2).
- Não participa de orçamento, OS, compras, produção, faturamento, frete nem expedição (§2).

**Quem usa:** papéis admin, supervisor, agent (atendente ou vendedor) e viewer. Uso principal: Comercial (vendedores e SDR), atendimento e gestão comercial. Não existe mapa cargo → papel (§1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://hello-v3.vercel.app` (a trilha antiga do Lovable não foi desligada) |
| Repositório | `adm01-debug/Hello_V3` (público) |
| Supabase | `cfmlmcdyjuotqobjapng` (o anterior, `dyibdjwuoibwwpidgsxu`, não deve receber escrita) |
| Departamento dono | Não definido ("(a preencher)" no servidor) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Discador e softphone (`/`, `/calls`) | Ligar e atender pelo navegador, espera, transferência, conferência | [CONSTRUÍDO] SIP de verdade; [PARCIAL] ligação por WhatsApp (Wavoip) e agente de voz são simulados (§3.2) |
| Filas, grupos de toque, ramais e estacionamento | Distribuir chamadas e ver quem está livre | [CONSTRUÍDO] (§3.2) |
| URA e roteamento (`/call-flow-designer`, `/routing-rules`) | Desenhar o fluxo da chamada recebida | [CONSTRUÍDO] na tela; execução no tronco NÃO VERIFICADA (§3.2) |
| Discador de campanha e preditivo | Ligações em lote com lista "não ligue" e horário legal | [CONSTRUÍDO] campanha; [PARCIAL] preditivo (§3.2) |
| Troncos SIP, portabilidade, 0800 | Cadastro da operadora (Nvoip, Directcall, TotalVoice, genérico, Wavoip) | [CONSTRUÍDO] troncos; [PARCIAL] portabilidade só grava o pedido (§3.2) |
| Gravação e transcrição | Grava, transcreve e analisa o sentimento | [CONSTRUÍDO], mas só grava o microfone do atendente, sem o áudio do cliente (`useCallRecording.ts:32-33`) (§3.3) |
| IA da conversa | Resumo, momentos-chave, objeções ao vivo, tradução, busca em transcrições | 22 funções com IA, todas chamando o provedor direto, sem o Fator X (V4-08). [CONSTRUÍDO] a maioria; [CONSTRUÍDO] a barra de chamada ativa (corrigida em 23/11 com o contexto de chamada único: `Hello_V3/src/components/calls/ActiveCallBar.tsx:58-60`, montada em `AppLayout.tsx:92`; testes `src/components/calls/__tests__/ActiveCallBar.espera.test.tsx`) (§3.3) |
| Supervisão e qualidade | Painéis, notas de qualidade, coaching, escalas, ranking | [CONSTRUÍDO]/[PARCIAL]: há números fixos e botões que criam dados fictícios em produção (§3.4) |
| Contatos | Cadastro próprio, importado do Bitrix | [CONSTRUÍDO] (§3.5). O Hello só **lê** os contatos do Bitrix (`src/components/contacts/useBitrixSync.ts`); não grava contato lá (V3-C-03) |
| CRM paralelo (`/deals`, `/accounts`, `/renewals`, `/cadences`) | Negócios, saúde da conta, renovações | [PARCIAL] sobrepõe o Champions (§3.5) |
| Inbox omnichannel (`/inbox`) | Conversas de voz, WhatsApp, e-mail e chat | [PARCIAL] a resposta não sai do sistema (`useConversations.ts:157`) (§3.5) |
| Configurações, segurança e admin | MFA, passkeys, bloqueio de IP/país, integração Bitrix | [CONSTRUÍDO]/[PARCIAL] (§3.6) |
| Páginas de venda (`/landing`, `/pricing`, `/vs/3cplus`) | Marketing do produto como SaaS | [PARCIAL] (§3.1) |
| Ramal de quem está ausente | férias ou licença registradas no DP V3 indicam um substituto; o ramal do ausente encaminha para ele e volta sozinho no fim da ausência (fonte: ~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-execucao-E16.md:200; …/claude-planos-execucao-E14.md:798 · COB-C5 C5-E3-06) | [A CONSTRUIR] (plano HE-01; depende do evento de ausência do DP, HE-03) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Operadora SIP | Ligações recebidas e feitas | SIP no navegador + credencial pela edge `sip-config` | [CONSTRUÍDO, SEM TESTE] código; operadora ligada hoje NÃO VERIFICADA | §6 |
| Entra | Bitrix24 | Contatos, leads, negócios, usuários e departamentos | edge `bitrix-api` | [CONSTRUÍDO] | §6 |
| Sai | Bitrix24 | Registro de cada ligação atendida no card (cria lead ou contato se o número for novo) | `telephony.externalcall.register/finish` + fila `crm_sync_queue` | [CONSTRUÍDO] (sem anexar o áudio) | §6; `useMultiChannelCall.ts:205-238` |
| Sai | Singu V2 / Promo Champions V2.1 | Fim de ligação no contato (`interacao.registrada`, canal voz: data, direção, duração, quem atendeu, resumo/transcrição e referência da gravação, que fica no Hello); `lead.criado (origem=telefone)` | outbox HMAC | [A CONSTRUIR] 0 referências no código (HE-01/HE-02). Regra do dono (DD-45): toda ligação fica no histórico do contato no Singu, para sempre. Hoje o Hello guarda ligação, transcrição e resumo em `contact_interactions` próprio (`supabase/migrations/20261204250000_contact_interactions_estrutura_ausente.sql:16-25`) | §6, §8; anexo do Zapp §4.1 |
| Entra | Departamento Pessoal V3 | Funcionários, ramais e ausências | evento assinado | [A CONSTRUIR] (HE-03) | §6 |
| Entra | Singu V2 | Telefone e WhatsApp do contato | — | [A CONSTRUIR]: o desenho-alvo pede, mas não há código (0 referências a Singu) | §6 |
| Entra | Wavoip (WhatsApp) / e-mail / widget | Mensagens recebidas | webhooks `whatsapp-inbound`, `email-inbound`, `chat-widget-session` | [PARCIAL] sem origem configurada | §6 |
| Sai | Resend | Alertas de segurança por e-mail | API | [CONSTRUÍDO] | §6 |

**Situação real hoje:**
- As 5 linhas telefônicas da empresa continuam no Bitrix24. A portabilidade para um tronco do Hello depende de contratar operadora (decisão plano-D29 pendente). O Hello ainda não é a telefonia de produção (§1).
- Quanto já foi exercitado está NÃO VERIFICADO: o banco não foi consultado (§1).
- A única saída de dados para outro sistema é o registro de ligação no Bitrix24, e ele será desligado na onda 4 (§7).
- Tamanho: 108 rotas, 100 edges, 335 migrations, 168 tabelas. Último commit: 06/12/2026, com a CI aplicando 315/315 migrations e rodando 62/62 testes de RLS (§1).

**Divergências entre o desenho-alvo e o código:**
- Não lê telefone nem WhatsApp do Singu: tem `contacts` e `accounts` próprios, importados do Bitrix (§2, §5).
- Escreve as ligações no Bitrix24, que vai ser aposentado (§6).
- A Inbox recebe WhatsApp e e-mail, papel que é do Zapp (DD-18: Zapp = texto) (§8 item 9).
- Tem CRM paralelo (negócios, contas, renovações, cadências, ranking) que sobrepõe o Champions (§8 item 10).
- Usuários e departamentos vêm do Bitrix, não do DP V3 (§5).
- **DIVERGÊNCIA HISTÓRICA (C7, v1.5; C7-B-01):** o nome "Hello" já designou um **Sistema de Notificações Omnichannel** (395+ funcionalidades, 16 sistemas, 5 canais de entrega, 850+ usuários; projeto Ti01 de mar/2026, `~/Acervo-IA/projetos-claude/Ti01/HELLO/docs/RESUMO_VISUAL_FUNCIONALIDADES.md:5-13`), antes de ser redefinido como telefonia (Hello V3). É o mesmo conceito de "hub de avisos" da pasta do Multiplixe. Pela DD-03, toda comunicação é do Zapp: o hub de notificações é legado e não entra no desenho-alvo.

**Top lacunas para cumprir o papel:**
1. Contratar a operadora e portar as 5 linhas do Bitrix (HE-01, plano-D29) (§8 item 1).
2. Mandar cada ligação ao histórico do contato no Singu (`interacao.registrada`, DD-45) e o `lead.criado` ao Champions antes de desligar o Bitrix (HE-02) (§8 item 2).
3. Gravar os dois lados da ligação, não só o atendente (§8 item 6).
4. Receber funcionários e ramais do DP V3 (HE-03) (§8 item 3).
5. Tirar a Inbox e o CRM paralelos, ou ligá-los ao Zapp e ao Champions (§8 itens 9-10).
6. Remover os botões que criam dados fictícios e os números fixos dos painéis (§8 item 11).

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Hello V3)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e robôs (DD-88):** sem quadro próprio no desenho de 06/12 (anexo de tarefas §2.8); avisos e tarefas pessoais pelo Zapp.
- **Acessos:** não está entre os 14 sistemas lidos no anexo de acessos §3.1 — NÃO VERIFICADO.
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda:** nenhum como herdeiro (8B.5).
- **Cartões RB-nnn (6; 3 com DDL):** por onda Onda 2: 2, Onda 7: 1, Onda 8: 3. RB-029 (G); RB-030 (M); RB-165 (P); RB-196 (P); RB-216 (P); RB-221 (G).
- **Falhas e lacunas que citam o sistema:** FA-02, FA-13, FA-21, FA-22, FA-43 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Herda a telefonia viva do Bitrix (5 linhas Fale Fácil; 1.768 ligações desde 01/11, 914 gravadas) **[PARCIAL]** (MUDANCAS-E11 §5, Parte 6).
  - Ainda tem código que cria lead no Bitrix: `Hello_V3/supabase/functions/bitrix-api/index.ts:138-139` (`create_lead` → `crm.lead.add`) **[DEFEITO]**.


---

### Fuxico V2

**Dossiê completo:** [sistemas/Fuxico_V2.md](../sistemas/Fuxico_V2.md)

**Papel (desenho-alvo do dono):** integrado ao Gmail, deve levar informação ao Champions, ao Supply e a outros sistemas. Hoje é um rastreador dos e-mails que o vendedor manda pelo Gmail: avisa quando o cliente abre, clica ou encaminha (§1). A decisão DD-03 (06/12) substitui o plano-D8/FU-01, que mandava **aposentar** o Fuxico: o Fuxico fica e liga o Gmail ao Champions e ao Supply. A DD-15 recomenda o Fuxico como dono do rastreio de e-mail (§1, §8; V3-C-04, V5-45).

**O que ele NÃO faz (fronteiras):**
- Não envia e-mail: quem envia é o Gmail do vendedor. O login Google é só leitura (`gmail.readonly`, `gmail-auth/index.ts:25`). Sequências, massa, lote, mala direta e A/B não enviam e-mail nenhum (ver o módulo abaixo) (§3.4; V1-B-10).
- Não captura lead por e-mail hoje (§2). O plano-D8 mandava isso ao Zapp Web V2; a DD-03 (06/12) põe o Gmail no Fuxico (V5-45).
- Não é comunicação interna nem chat entre colaboradores (§1).
- Não guarda cliente (Singu) nem pedido (Champions) e não participa do fluxo pedido → entrega (§2, §7).

**Quem usa:** papéis admin e user (vendedor). Na prática é o Comercial. Quantos vendedores usam está NÃO VERIFICADO (§1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://fuxico-v2.vercel.app` + extensão Chrome "FUXICO — Email Tracker" |
| Repositório | `adm01-debug/Fuxico_V2` (visibilidade NÃO VERIFICADA) |
| Supabase | `xmyvefffgltlrobazrmg` (os refs antigos `blopallcxuotfutblkoe` e `npjfwzzapbtcguoupozd` estão mortos) |
| Departamento dono | Não definido ("(a preencher)") |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Rastreio (extensão + e-mails, links, documentos) | Pixel de abertura, links e documentos rastreados, alertas | [CONSTRUÍDO] (§3.3) |
| Analytics | Abertura e clique por período, hora, país e aparelho | [CONSTRUÍDO, SEM TESTE]; o benchmark está NÃO VERIFICADO (§3.3) |
| IA (otimizador, insights, follow-up) | Sugere assunto, horário e texto de follow-up | [PARCIAL] depende do gateway de IA do Lovable (§3.3) |
| Engajamento (lead scoring, follow-up, enquetes, descadastro) | Nota do contato, lembretes, enquete no e-mail, lista LGPD | [CONSTRUÍDO] (§3.3) |
| Sequências, campanhas em massa, lote, mala direta, A/B | Cadência e disparos | [DEFEITO] — não enviam e-mail nenhum: as sequências gravam "enviado" (`process-sequences/index.ts:217-223`) e o A/B soma envios nas métricas (`ab-test-dispatch/index.ts:115-118`); massa, lote e mala direta ficam "na fila" para sempre (`send-mass-email/index.ts:58`). Esconder as telas até existir envio (§3.4; V1-B-10) |
| Assinatura de documento (`/sign/:token`) | O cliente assina o documento enviado | [CONSTRUÍDO] (§3.1) |
| Integrações (Bitrix24, Slack, webhooks, Zapier, WhatsApp) | Avisos e sincronização | [CONSTRUÍDO] Bitrix, Slack e webhooks; [PARCIAL] WhatsApp é só um formulário (§3.3) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Gmail do vendedor (extensão) | Criação do rastreio, atividades, devoluções | 10 chamadas HTTP | [CONSTRUÍDO] | §6 |
| Entra | Cliente | Abertura, clique, voto, assinatura | pixel, link, páginas públicas | [CONSTRUÍDO] | §6 |
| Entra | Google | Login e leitura (escopo `gmail.readonly`) | OAuth | [PARCIAL] | `gmail-auth/index.ts:25` |
| Sai | Bitrix24 | Contato, negócio e atividade "e-mail aberto" | `bitrix24-sync` | [CONSTRUÍDO, SEM TESTE] pela aba; automático NÃO VERIFICADO | §6 |
| Sai | Slack / Teams / webhooks / Zapier | Alertas de abertura e clique | HTTP | [CONSTRUÍDO, SEM TESTE] (Teams NÃO VERIFICADO) | §6 |
| Sai | Resend | Relatórios agendados | API | [CONSTRUÍDO] | §6 |
| Sai | Promo Champions V2.1 / Promo Supply V2 / Singu V2 | Abertura e clique de e-mail; ao Singu, cada e-mail como `interacao.registrada` (canal e-mail), guardado para sempre (DD-45) | — | [A CONSTRUIR] (DD-03, DD-45); hoje 0 referências no código: a única saída é Bitrix24 e Slack. Quem envia e recebe o e-mail 1-a-1 do vendedor (Zapp ou Fuxico/Gmail): decisão pendente — ver Parte 10.2 (recomendação do anexo Z-D7: Zapp envia, Fuxico rastreia, os dois registram no Singu) | §6; V1-B-11; anexo do Zapp §4.1 |

**Situação real hoje:**
- O rastreio está construído (pixel, link, documento, extensão); quanto já foi exercitado está NÃO VERIFICADO (§1).
- Tamanho: 52 edges, todas com `verify_jwt = false`; 139 tabelas; 230 migrations. Último commit: 05/12/2026 (§1, §3.5).
- A única saída para outro sistema é o Bitrix24 (e alertas no Slack): nada chega ao Champions, ao Supply nem ao Singu (V1-B-11). Quando o Bitrix sair, o Fuxico fica isolado (§7).

**Divergências entre o desenho-alvo e o código:**
- O desenho de 06/12 pede que o Fuxico leve informação ao Champions e ao Supply, mas não existe nenhuma ligação com eles (§6).
- O plano-D8/FU-01 mandava aposentar o sistema (substituído pela DD-03 de 06/12) e dizia que o rastreio "está no Sales Machine". O código mostra que o rastreio completo está no Fuxico (§8 itens 1-2).
- Escreve atividades no Bitrix24 (§6).
- Sequências e A/B contam como "enviados" e-mails que nunca saíram; massa, lote e mala direta ficam "na fila". Os relatórios dessas telas não valem (§3.4; V1-B-10).

**Top lacunas para cumprir o papel:**
1. Seguir a DD-03: o Fuxico fica e liga o Gmail ao Champions e ao Supply (substitui o plano-D8/FU-01) (§8 item 2; V3-C-04).
2. Criar a saída de eventos (e-mail aberto ou clicado) para o Champions, no lugar do `bitrix24-sync` (§7, §8 item 3).
3. Esconder sequências, massa, lote, mala direta e A/B até existir envio de verdade (§8 item 4; V1-B-10).
4. Trocar a IA do Lovable por um provedor próprio (§8 item 7).
5. Ligar o contato rastreado ao contato do Singu e registrar cada e-mail no histórico dele (`interacao.registrada`, DD-45) (§6: 0 referências hoje).
6. Rastrear e-mail de campanha só depois de a TI completar a autenticação do domínio da Promo (SPF com todos os sistemas que enviam, DMARC em "quarentena", DKIM ativo). Estado medido em 2026: DMARC só monitorando e SPF cobrindo só o Google; hoje NÃO VERIFICADO. (fonte: Acervo-IA `projetos-claude/Adm01/EMAIL - ANTI SPAM/PROJETO.md`; COB-C6 C6-A-13)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Fuxico V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e robôs (DD-88):** sem quadro próprio no desenho de 06/12 (anexo de tarefas §2.8); avisos e tarefas pessoais pelo Zapp.
- **Acessos:** não está entre os 14 sistemas lidos no anexo de acessos §3.1 — NÃO VERIFICADO.
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda:** nenhum como herdeiro (8B.5).
- **Cartões RB-nnn (1; 1 com DDL):** por onda Onda 8: 1. RB-199 (M).
- **Falhas e lacunas que citam o sistema:** FA-02 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Única ponte é com o Bitrix (`bitrix24-sync`); a desligar no RB da Onda 8.


---

## 3. Operação do Pedido

### Promo Design V2

**Dossiê completo:** [sistemas/Promo_Design_V2.md](../sistemas/Promo_Design_V2.md)

**Papel (desenho-alvo do dono):** criação de mockup/arte junto do orçamento e fechamento da O.S. (Ordem de Serviço) de produção com a especificação da gravação. O mockup aprovado volta ao orçamento (Gifts/Champions); a O.S. fechada segue para quem grava. Material liso: compra e O.S. em paralelo. Fabricado personalizado: a O.S. fecha antes da compra. Fabricado liso: a ficha técnica do produto (medidas, material) fecha antes da compra; a O.S. de gravação pode fechar junto (dossiê §2; V2-OP-09).

**O que ele NÃO faz (fronteiras):**
- Mockup automático da proposta comercial → Promo Gifts V4 (`generate-mockup`, `mockup-assistant`) (dossiê §2).
- Gravar → Fast Gravações V2; comprar → Promo Supply V2; faturar → Promo Finance V2 (dossiê §2).
- Falar com cliente por WhatsApp/e-mail → Zapp Web V2; não há Evolution/Resend/SMTP no código (dossiê §2, §6.3).
- Cadastro de clientes → Singu V2 (hoje há `/clients` próprio, ver divergências) (dossiê §2, §8 item 8).

**Quem usa:** Coordenador(a) de Artes, Designers (criação), Arte-finalista (fechamento de O.S.); vendedores só recebem o link público ou veem pelo Champions (dossiê §1). Papéis no sistema: owner, admin, designer, approver, viewer (dossiê §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://promo-design-v2.vercel.app` (dossiê §1) |
| Repositório | `adm01-debug/Promo_Design_V2` (privado segundo AGENTS; o acervo o lista como público) (dossiê §1) |
| Supabase | `fygxlswpkjtjpcefjfty`; lê o catálogo do Gifts `doufsxqlfjyuvxuezpln` só para leitura (dossiê §1) |
| Departamento dono | Artes (Criação/Design e Fechamento de O.S.) (dossiê §1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Painel | Métricas do dia, widgets, custo/uso de IA | [CONSTRUÍDO] (dossiê §3.1) |
| Mockup Studio | Novo mockup em 3 passos com produto do Gifts, rascunhos, templates, comparador, editor multi-vista, exportar PDF/PNG | [CONSTRUÍDO] (dossiê §3.1) |
| Aprovação do cliente | Link público `/mockup/approve/:token` para o cliente aprovar/rejeitar | [CONSTRUÍDO], mas a decisão fica só no Design (dossiê §4.2) |
| Ordens de Serviço | Formulário, lista com próximo status, painel por status/técnica, PDF no navegador | [CONSTRUÍDO] (dossiê §3.1) |
| Quantidades da O.S. | Regra do dono, 06/12/2026: peça lisa (personalizada na Promo) — a O.S. traz a quantidade vendida e a liberada pela triagem do Estoki; peça fabricada — a O.S. já sai com +2% para o fabricante | [PARCIAL] — a O.S. tem `quantity` e os campos `qtd_compra` e `qtd_liberada`, digitados à mão em texto livre (`migrations/20260317181517_…sql:25,31-32`; `use-service-orders.ts:294`; PDF em `ServiceOrderPdf.ts:265`). Falta: a quantidade liberada vir da triagem do Estoki, separar peça lisa de fabricada e aplicar os +2% na O.S. de fabricado. O envio ao Fast leva só `quantity` (`adapters/fast_gravacoes.ts:44`) |
| O.S. herda a ficha técnica (FTPT) | Ao abrir a O.S., trazer a ficha técnica Produto × Técnica do Gifts e, na recompra, a receita aprovada da última vez; a Arte-Final só completa o que é da O.S. Hoje a técnica é texto livre (`technique`) e a peculiaridade vai em `gravacao_detalhe`, sem ligação com o cadastro de técnicas do Gifts [PARCIAL] (regra do dono, 06/12/2026; anexo FICHA-TECNICA-DESIGN-FAST §2, §5, §7) | [A CONSTRUIR] |
| Primeira peça na O.S. (regra do dono, 06/12/2026 — DD-39) | Toda O.S. tem primeira peça; a O.S. herda do pedido se o cliente também aprova; o coordenador de design aprova (junto com o vendedor) a foto do registro no Fast contra a arte; reprovada → ajuste com motivo | [PARCIAL] — só a caixa sim/não "aprovar primeira peça", desmarcada por padrão (`supabase/migrations/20260317181517_9712c083-b95c-4691-918d-642b758df950.sql:30`; `src/features/service-orders/pages/ServiceOrder.tsx:795`); herança do pedido e tela de aprovação [A CONSTRUIR] |
| Integrações | Fila `integration_queue` com "Reprocessar" e mapa de técnicas editável | [CONSTRUÍDO] (dossiê §3.1) |
| DAM (biblioteca de arquivos) | Logos, artes, fotos, versões, coleções, lixeira, busca por texto (OCR) | [CONSTRUÍDO]; OCR [PARCIAL] (dossiê §3.1) |
| Clientes e guia de marca | Cadastro local de clientes, cores/fontes por cliente, versões, link público | [CONSTRUÍDO]; IA [PARCIAL] (dossiê §3.1) |
| Catálogo local | Produtos locais, usados se o catálogo do Gifts falhar | [CONSTRUÍDO] (sobreposição) (dossiê §3.1, §3.3) |
| Magic Up e Video Studio | Geração de imagens e vídeos promocionais por IA | [PARCIAL] — sem `OPENROUTER_API_KEY` (dossiê §3.1) |
| Organização e Auditoria | Membros, papéis, MFA por papel, cota de IA, log de auditoria | [CONSTRUÍDO] (dossiê §3.1, §5) |
| Fila da coordenação, aprovação da coordenação, SLA | Distribuir layouts e aprovar antes do vendedor | [A CONSTRUIR] DE-09..13 (dossiê §8) |
| O.S. ligada ao pedido/item do Champions | Nº do pedido, item e orçamento na O.S. | [A CONSTRUIR] DE-01/02 (dossiê §8) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Produtos, variações, áreas e técnicas de gravação | leitura direta de banco (chave anônima) | [CONSTRUÍDO] | dossiê §6.1; `use-products.ts:122` |
| Entra | Cliente final | Aprovado/rejeitado no mockup | edge function (rotina no servidor) `mockup-approval` | [CONSTRUÍDO] (link enviado à mão) | dossiê §6.1 |
| Entra | Promo Champions V2.1 | Item do pedido aprovado para abrir a O.S. | — | [A CONSTRUIR] DE-02 | dossiê §6.1 |
| Entra | Gifts V4 / Champions | Pedido de layout (briefing) e correção | — | [A CONSTRUIR] DE-08/DE-12 | dossiê §6.1 |
| Entra | Promo Supply V2 | Aprovação da O.S. por Compras | — | [A CONSTRUIR] DE-17 | dossiê §6.1 |
| Sai | Fast Gravações V2 | Job de gravação ao fechar a O.S. (`os.closed`), sem arte e sem nº do pedido | fila `integration_queue` + `integration-dispatcher` → `erp-api POST /jobs` | [PARCIAL] — envio construído e exercitado (prova de 24/11); falta mandar a arte (já ligada à O.S. pela coluna `art_asset_id`), as cores e o nº do pedido; a prioridade vai sempre "high" (`adapters/fast_gravacoes.ts:61`) | dossiê §6.2; `adapters/fast_gravacoes.ts:55-75`; `migrations/20260421123743_…sql:1`; V2-OP-12 |
| Entra | Promo Gifts V4 | `ftpt.validada` / `ftpt.versionada` (ficha técnica do produto × técnica) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Entra | Fast Gravações V2 | `os.aceita` / `os.devolvida` (aceite técnico do líder da técnica, ou devolução com motivo) e `receita.aprovada` | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Sai | Fast Gravações V2 | O.S. entregue (`os.completed`) | idem | [CONSTRUÍDO] | dossiê §6.2 |
| Sai | Promo Champions V2.1 | Design criado/alterado (`design.created/updated`) | webhook HMAC → `receive-design-sync` | [CONSTRUÍDO] (1 entrega, sem vínculo com orçamento) | dossiê §6.2 |
| Sai | Promo Supply V2 | O.S. fechada para compra | `integration-dispatcher` → `receive-os-sync` | [PARCIAL] — receptor (no Supply) e adaptador existem; o gatilho foi desligado de propósito em 03/12 (decisão técnica PND-10 do repositório: "O.S. só para o Fast") e os eventos pendentes viraram `skipped` | dossiê §6.2; `migrations/20261203160000_os_integracao_so_fast_gravacoes.sql:14-50`; `docs/pendencias/PND-10-webhooks-erp.md:12-22`; V2-OP-02 |
| Sai | "ERP genérico" | Eventos de O.S. | fila legada `os_webhook_queue` | [PARCIAL] — sem URL, responde `disabled` | dossiê §6.2 |

**Situação real hoje:**
- Em implantação. Exercitado: 20 O.S. no banco em 24/11; 1 evento entregue ao Champions e 4 na fila do Fast (auditoria 28/11) (dossiê §7.2).
- O processo real de Artes continua no Bitrix24 (SPAs 1114 e 1118) e no app `fechamento-artes` da VPS (373 linhas) (dossiê §7.1, §9).
- Integração com o Fast provada ponta a ponta em 24/11 (job criado com `technique_id=sublimacao`) (dossiê §6.2).
- A IA (5 funções, todas pelo módulo comum de IA do próprio Design; nenhuma chama o provedor direto — V4-08) espera a `OPENROUTER_API_KEY` em produção (dossiê §8 item 9).
- Último commit da main em 05/12/2026 (#256); 858 arquivos, 12 edge functions, ~192 migrations (dossiê §1).
- Arquivos aprovados até 2024: servidor `Artes\Enviar para Clientes - Aprovação\<ano>\<mês>\<dia>`, nome "<código da proposta> <empresa>". O código antigo era 2 dígitos do vendedor + sequência (processo v2.0 de 27/09/2024). Hoje o número vem do orçamento do Gifts (ORC-…); a regra antiga só serve para achar arquivos antigos. (fonte: `~/Acervo-IA/projetos-notebooklm/Adm01/fluxos-de-trabalho-promobrindes_8926772e/fontes/processo-criacao-artes-pdf_f5eb1e1a.md` — COB-C6 C6-C-07)

**Divergências entre o desenho-alvo e o código:**
- Não recebe nada do Champions nem do Gifts: toda O.S. é digitada, cliente é texto livre, sem nº do pedido/item/orçamento (dossiê §8 item 1).
- Cadastro de clientes próprio (`/clients`) em vez do Singu V2; catálogo local em paralelo ao Gifts V4 (dossiê §8 item 8).
- Aprovação do cliente por link copiado e enviado "por fora", não pelo Zapp Web V2; o resultado não volta ao Champions (dossiê §4.2, §8 item 2).
- Conflito Supply × Design: o código manda toda O.S. "Pronta" ao Fast, inclusive gravação terceirizada e produto fabricado, porque o repositório registrou em 03/12 a decisão técnica PND-10 ("O.S. só para o Fast; a compra nasce no Champions"). Ela choca com a recomendação da DD-11 (**pendente**; a DEC-05 de 06/12 decidiu só que a cópia fica no Design): ambos, conforme o destino. Falta religar o envio ao Supply só para gravação externa e fabricado e incluir na O.S. o campo "destino da produção" (dossiê §8 item 4; V2-OP-03).
- A arte também pode ficar gravada dentro do banco (`service_orders.art_file_data_url`), não só como arquivo (V4-11).
- Bitrix24 ainda é o caminho real (robôs + n8n da VPS "Artes - Fechamento Concluído → Bitrix24") (dossiê §6.2, §9).
- IA própria via OpenRouter, sem passar pelo Fator X V2 (dossiê §6.3, §8 item 9).

**Top lacunas para cumprir o papel:**
1. Receber o item do pedido do Champions e gravar nº do pedido/item/orçamento na O.S. (DE-01/02) (dossiê §8).
2. Receber pedido de layout do Gifts/Champions e devolver o mockup aprovado e o status (DE-08, DE-03) (dossiê §7.3).
3. Criar fila e aprovação da coordenação de Artes, com SLA (DE-09..13) (dossiê §8 item 3).
4. Aplicar a DD-11 (destino da O.S.: Fast × Supply), **ainda pendente** (a DEC-05 de 06/12 decidiu só a guarda no Design), que hoje choca com a PND-10 no código (RB-068), e decidir a aprovação de Compras antes de finalizar (DE-17/19) (dossiê §8 item 4; V2-OP-03).
5. Mandar ao Fast a arte (já ligada à O.S. por `art_asset_id`; correção pequena), as cores e o nº do pedido, com prioridade e data reais em vez de "high" fixo (DE-04, DE-06) (dossiê §8 item 5; V2-OP-12).
6. Trazer os estados do fechamento do Bitrix (Diário/Urgente, Correção, Arquivo enviado) (DE-16/20) (dossiê §8 item 6).
7. Quantidades da O.S. pela regra do dono de 06/12/2026: quantidade liberada lida da triagem do Estoki, peça lisa × fabricada, +2% na O.S. de fabricado.
8. Fazer a O.S. herdar a ficha técnica Produto × Técnica do Gifts e a receita aprovada do cliente; receber o aceite ou a devolução do Fast (regra do dono, 06/12/2026; anexo FICHA-TECNICA-DESIGN-FAST §2, §5, §7).
9. As imagens por IA são geradas no Freepik/Magnific, fora do sistema. Em set/2026, 250 mil créditos acabaram em menos de 1 mês, e o plano anual foi comprado 3 vezes em 2026. Regra: procurar antes no banco compartilhado do Artes (DAM); créditos só para kits, eventos e mockup personalizado; toda imagem gerada entra no banco, sem mexer na pasta de outro designer; o consumo conta na cota de IA (RN-28). **[A CONSTRUIR]** no Design. (fonte: `~/Acervo-IA/conversas/gemini-web/Ti02/2026-09/2026-09-29_alerta-sobre-uso-de-creditos_391df3a5.md` e `conversas/gemini/Ti02/2026-09/` — COB-C6 C6-C-08, C6-B-10)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Promo Design V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e calendário (DD-88), com o componente `promo-tarefas`:** quadro(s) Criação · Fechamento de O.S.. Regras gatilho → tarefa que caem aqui: nº 5, 15, 19 (anexo de tarefas §3). Estado: componente extraído (promo-tarefas PRs #1 a #4 — módulo, migration-modelo, kit de eventos e vendor-sync —, mescladas em 06/12); adoção neste sistema **[A CONSTRUIR]**.
- **Robôs por etapa (anexo de automação §3.3, Promo Design V2 — o primeiro quadro do Design):** 11 linhas de robô (8 [A CONSTRUIR], 2 [PARCIAL]); os robôs rodam no motor único do `promo-tarefas` (RB-218/RB-222), com as travas na função que executa.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: owner, admin, designer, approver, viewer (por organização); Função de checagem no banco: `has_role`, `has_any_role`, `is_member_of` (por organização); Confere se está ativo: não; Recorte: organização (0 policies `USING(true)`); Guarda na tela: **só exige login**; Permissões finas: não tem; Auditoria: particionada + gatilho; Papel no cadastro: quem cria a organização vira owner; convite por código. Riscos: R16 (§5).
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 3 como herdeiro principal (2 ativos, 0 desligados, 1 arquivados) e 2 como herdeiro secundário ou canal. Ativos: 25 · Artes - Fechamento Concluído → Bitrix24 [A CONSTRUIR]; 26 · Artes - Notificar Bitrix24 Novo Pedido [A CONSTRUIR]. Desligados/arquivados (pos): 117.
- **Cartões RB-nnn (14; 10 com DDL):** por onda Onda 3: 12, Onda 7: 1, Onda 8: 1. RB-056 (G); RB-057 (M); RB-058 (M); RB-059 (M); RB-060 (M); RB-062 (P); RB-063 (P); RB-064 (G); RB-065 (M); RB-067 (M); RB-068 (M); RB-080 (M); RB-166 (P); RB-200 (P).
- **Falhas e lacunas que citam o sistema:** FA-01, FA-02, FA-18, FA-30, FA-34 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - O.S. → Fast exercitada sem arquivo e sem número do pedido [PARCIAL]; envio ao Supply desligado de propósito (03/12).
  - Herda os 2 fluxos `Artes - …` do n8n e a SPA 1114 (robô "Revisão de Layout").


---

### Promo Supply V2

**Dossiê completo:** [sistemas/Promo_Supply_V2.md](../sistemas/Promo_Supply_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): receber a necessidade de compra do pedido do Champions (ou da O.S. do Design, para fabricado/personalizado — hoje desligado pelo Design, ver entradas), cotar com fornecedores, gerar a ordem de compra, acompanhar a produção no fornecedor até a coleta, homologar fornecedor e pedir pagamento ao Finance (dossiê §2).
- **Pagamento a fornecedor (DD-43, 06/12):** o Supply **pede** (um pedido de pagamento por compra, com as parcelas e o gatilho de cada uma) e o Finance paga. Depois do pagamento, o Finance devolve o comprovante no evento `pagamento.pago` e **o Compras envia o comprovante ao fornecedor pelo Zapp**, porque é o Compras que mantém o contato com o fornecedor (dono, 06/12; o plano FI-15 "Finance envia" foi revogado). **Fornecedor novo é homologado pelo coordenador de compras ou pelo diretor comercial**; o resultado vai para a ficha do fornecedor no Singu.
- **Quantidade a comprar (DD-44):** +2% (vidro e porcelana +3%) também quando a gravação é externa; o pedido da gravadora LTP de 15–20% a mais foi recusado.

**O que ele NÃO faz (fronteiras):**
- Pagar fornecedor → Promo Finance V2 (plano-D1, decidido pelo dono em 25/11: o Finance paga, o Supply só pede) (dossiê §2; V5-01).
- Cotar frete → Loggi Flow V2 / Lalamove V2 (plano-D2) (dossiê §2).
- Conferir o material recebido → Estoki V2 (dossiê §2).
- Ser mestre de fornecedor → Singu V2; mestre de produto → Promo Gifts V4 (plano-D34) (dossiê §2).

**Quem usa:** Departamento de Compras. Papéis: admin, coordenador de compras, comprador, finance (aprova), viewer, supplier (portal do fornecedor) (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `promo-supply-v2.vercel.app` (time `juca1`); domínio `promosupply.com.br` NÃO VERIFICADO (dossiê §1) |
| Repositório | `adm01-debug/Promo_Supply_V2` (público) (dossiê §1) |
| Supabase | `lmypcdfsrgfftzhxawao` (dossiê §1) |
| Departamento dono | Compras (dossiê §1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Entrada da necessidade | `receive-os-sync` cria solicitação a partir do Champions ou do Design | [PARCIAL] — receptor construído e exercitado. 284 pedidos do Champions (24 a 26/11) estão na triagem porque o Champions não manda valor nem prazo; o Supply já aceita valor (`receive-os-sync/mapping.ts:16-23`). A entrada do Design está desligada desde 03/12 (dossiê §3.2; V2-OP-11, V2-OP-02) |
| Quantidade vendida × quantidade a comprar | Regra do dono, 06/12/2026: mostrar ao Compras as peças vendidas e as que devem ser compradas, com +2% na maioria dos casos (perdas de gravação) e +3% para vidros e porcelanas, **inclusive com gravadora externa** (DD-44; o pedido da LTP de 15–20% foi recusado) | [A CONSTRUIR] — cada item tem uma quantidade só (`receive-os-sync/mapping.ts:31,139-154`); não há acréscimo de 2%/3% nem categoria de material (vidro/porcelana). Existe `produtos.tipo_produto` (importado/fabricado/personalizado), mas o comentário chama "fabricado" de "liso" (`migrations/20260517123005_…sql:3,26`), o que não bate com os termos do dono |
| Solicitações e alçada | Kanban de solicitações, aprovação por valor | [PARCIAL] — desde 06/12, 03:16 UTC, existe 1 regra provisória: qualquer valor precisa da aprovação da conta "TI 02" em 24 h, sem escalonamento. Ela abriu 294 aprovações pendentes (284 dos pedidos do Champions sem valor), com prazos vencendo em 07/12, ~03:16 UTC. Falta a alçada real com Compras e Financeiro (`migrations/20261205140000_backfill_alcada_aprovacao.sql`; consulta de 06/12; V2-OP-04) |
| Cotação | Registrar, comparar e pontuar cotações; cobrança automática do fornecedor | [PARCIAL] — o e-mail de cobrança ao fornecedor não sai; exercitado: 61 cotações, a última em 06/08 (dossiê §3.2; V2 conferido) |
| Ordem de compra | Gerar pedido de compra a partir da cotação | [PARCIAL] (dossiê §3.2) |
| Acompanhamento | Kanban cotação → entregue, status de produção, faixa de prazo | [PARCIAL] (dossiê §3.2) |
| Pagamentos | Tela e tabela próprias; pagamento criado ao marcar "entregue" | [CONSTRUÍDO], a desligar: contra a plano-D1 (decidida pelo dono em 25/11: o Finance paga, o Supply só pede). O gatilho `trg_auto_create_pagamento_on_delivery` cria o pagamento sozinho na entrega; exercitado: 3 pagamentos (dossiê §3.2; V2 conferido; V5-01) |
| Recebimento, devolução, estoque | Conferência, devolução com crédito/reposição | [PARCIAL] — duplica o papel do Estoki (a tabela `estoque` tem 24 linhas) (dossiê §3.2) |
| Fornecedores | Cadastro, qualificação, risco por IA, desempenho, portal | [PARCIAL] (dossiê §3.2) |
| Fornecedores com API | XBZ (pedidos e pagamento), SPOT/Stricker, PunchOut | XBZ [PARCIAL] — espelho dos pedidos do portal da XBZ construído e exercitado (217 pedidos); a cópia parou em 04/12 e falta o alerta chegar a uma pessoa; SPOT [PARCIAL] (dossiê §3.2; V2-OP-14) |
| Centro de custo | Orçamento por centro de custo e trava | [PARCIAL] — trava só na tela (dossiê §3.2) |
| Fiscal e contratos | NF de fornecedor lida por IA, validação SEFAZ, contratos com assinatura | [PARCIAL] (dossiê §3.2) |
| Sourcing, licitações, negociação IA, recompra | Leilão reverso e sugestões | [PARCIAL] — várias telas com números fixos (dossiê §3.2) |
| Envio do pedido ao fornecedor | Por e-mail/WhatsApp pelo Zapp | [A CONSTRUIR] SU-09/18 (dossiê §3.2) |
| Comprovante de pagamento ao fornecedor (dono, 06/12) | Recebe do Finance (`pagamento.pago`) e envia ao fornecedor pelo Zapp, uma vez, pelo canal do cadastro | [A CONSTRUIR] — o Supply não recebe evento do Finance e o Zapp ainda não aceita envio de outros sistemas |
| Homologação de fornecedor (DD-43) | Aprovação do coordenador de compras ou do diretor comercial; não homologado não recebe cotação nem ordem e o Finance não paga | [PARCIAL] — há qualificação de fornecedor (linha "Fornecedores"); o aprovador pelo cargo e a gravação do resultado no Singu: [A CONSTRUIR] |
| Primeira peça (fornecedor e gravadora), ficha técnica, prova de gravação | Rito da O.S. de fabricado e de gravação terceirizada: a primeira peça de toda O.S. (DD-39) chega com foto, vai ao registro no Fast e o lote só é liberado depois das aprovações | Primeira peça [PARCIAL] — existe a situação de produção "primeira peça" e a tela "AGUARDANDO APROVAÇÃO 1ª PEÇA" (`supabase/migrations/20260517123005_23dd31d1-6cda-4234-9f92-7307db517b26.sql:16`; `src/pages/pedidos/PedidoDetailsDialog.tsx:431,476`), sem foto, sem quem aprovou e sem ligação com o Fast; ficha técnica e prova de gravação [A CONSTRUIR] SU-24/25/26 (dossiê §3.2) |
| Regras por fornecedor (C2-23) | **Spot (condições 2024–25):** tabela sem gravação; desconto de revenda de 45%; sem mínimo. Produto liso: pedido até 16h sai no dia útil seguinte (Grande SP). Gravação pela Spot: de 48 h a 10 dias conforme a quantidade, contados da aprovação da arte; 48 h só com pedido até 15h. O Supply deve guardar prazos e horários de corte por fornecedor e usá-los na data prevista (P24), revistos a cada catálogo anual; também servem ao prazo do orçamento no Gifts. Se já guarda: NÃO VERIFICADO. (fonte: `40 - SISTEMAS\Bitrix24\Vision360\APIs\API Fornecedores\Spot\` (`spot_condicoes_comerciais2024_25`, `spot_prazos_personalizacoes2024_25`) · COB-C2 C2-23) | NÃO VERIFICADO |
| Complemento (v1.2) (C3-F16) | A OCF (RN-34) leva o nº do ticket do fornecedor quando existir (XBZ: ticket automático por e-mail; a etiqueta do volume devolvido leva empresa, material, quantidade, nº do pedido e nº do ticket). Crédito do fornecedor (a XBZ ressarce em crédito para compra futura) vira saldo a usar no Supply e no Finance. Defeito de gravação: retrabalho pela gravadora, sem ressarcimento em dinheiro, aprovado por Compras. (fonte: servidor `…\Promo Supply\01 - Ideias e Requisitos\Processo - Compras\DOCUMENTACAO_PROCESSOS_COMPRAS.md` (processos 3 e 4); COB-C3 C3-F16) | — |
| Complemento (v1.2) (C3-F17) | Compras fecha no fim do expediente o cronograma do dia seguinte (evento URGENTE primeiro; depois data, destino, quantidade e problemas do pedido), com data, prioridade, cliente, material, quantidade vendida e comprada. O Fast mostra em três listas: a despachar, a revisar, prontos aguardando despacho (com previsão). Vendedor, Logística, Financeiro e as gestões de GO e SP veem o mesmo cronograma no sistema (a cópia impressa sai de uso). (fonte: servidor `…\Promo Supply\01 - Ideias e Requisitos\Processo - Compras\DOCUMENTACAO_PROCESSOS_COMPRAS.md` (processo 5); `…\02 - Planos e Análises\Portal_Promo_Doc_BPMN.pdf` §5; COB-C3 C3-F17) | — |
| Fornecedores com API — complemento (C5-M-01) | Trava do pedido automático [A CONSTRUIR]: quando o Supply manda o pedido ao fornecedor por API ou robô de portal (SPOT/Stricker, XBZ), a confirmação final só sai depois de um aprovador humano (Comprador) conferir item, quantidade, preço e endereço. Em erro, o sistema **não reenvia sozinho**: avisa o Comprador, que confere no portal se o pedido já foi criado (risco de pedido em dobro). Na integração SPOT o envio ficou desligado de propósito até existir esse fluxo. (fonte: ~/Acervo-IA/projetos-claude/Ti01/SPOT - STRICKER - MCP - V1/PROJETO.md ("Key learnings") · COB-C5 C5-M-01 (= C5-ME-19)) | [A CONSTRUIR] |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Champions V2.1 | Pedido aprovado, um evento por item | webhook HMAC `supply-dispatch` → `receive-os-sync` | [PARCIAL] — exercitado: 285 pedidos de 24 a 26/11, nada novo desde 26/11. Chegam sem valor nem prazo, e o e-mail do vendedor não casa com nenhum usuário do Supply | dossiê §6; `receive-os-sync/mapping.ts:16-23`; Champions `migrations/20261128130000_analise_credito_primeira_venda.sql:196-206`; V2-OP-11 |
| Entra | Promo Design V2 | O.S. fechada | webhook HMAC `integration-dispatcher` → `receive-os-sync` | [PARCIAL] — o receptor existe; o Design desligou o envio em 03/12 (decisão técnica PND-10) | dossiê §6; Design `migrations/20261203160000_os_integracao_so_fast_gravacoes.sql:14-50`; V2-OP-02 |
| Entra | Promo Gifts V4 | Catálogo (PIM) | `external-db-bridge` (leitura) | [PARCIAL] — vínculo 0% | dossiê §6 |
| Entra | Singu V2 | Fornecedor mestre | — | [A CONSTRUIR] plano-D34 | dossiê §6 |
| Entra | Estoki V2 | Recebimento conferido | — | [A CONSTRUIR] SU-30 | dossiê §6 |
| Sai | Promo Champions V2.1 | Status da compra, `compra.criada` | — | [A CONSTRUIR] SU-05/SU-40 | dossiê §6 |
| Sai | Promo Finance V2 | `pagamento.solicitado` com conferência tripla (um por compra, com parcelas e gatilhos; o Finance aplica a alçada da DD-43) | — | [A CONSTRUIR] SU-27 | dossiê §6; Parte 7 §3 evento 16 |
| Entra | Promo Finance V2 | `pagamento.pago` com o comprovante | evento | [A CONSTRUIR] FI-14 | Parte 7 §3 evento 17 |
| Sai | Zapp Web V2 | Comprovante de pagamento ao fornecedor | API de envio do Zapp | [A CONSTRUIR] (dono, 06/12) | Parte 7 §1 |
| Sai | Loggi Flow V2 / Lalamove V2 | `compra.coleta_autorizada` | — | [A CONSTRUIR] SU-29 | dossiê §6 |
| Sai | Zapp Web V2 | Pedido de compra ao fornecedor | — | [A CONSTRUIR] SU-09/18 | dossiê §6 |
| Ida e volta | XBZ, SPOT/Stricker | Pedidos, pagamento, catálogo | API | XBZ [PARCIAL] — espelho construído e exercitado: 217 pedidos de 05/10 a 04/12 (198 pagos), copiados do portal da XBZ (o comprador compra lá; o Supply só espelha). A cópia parou em 04/12 às 12:57 (Brasília) e o agendamento segue "com sucesso". O vigia `xbz-sync-watchdog-hourly` abriu o alerta interno "Sincronização XBZ parada" em 04/12 às 15:15 (Brasília), ainda aberto em 06/12; se esse alerta chega a alguém está NÃO VERIFICADO. SPOT [PARCIAL] | dossiê §6; V2-OP-14; consulta `system_alerts` de 06/12; função `xbz_sync_watchdog` em `migrations/20261122090000_corrige_watchdog_xbz_cego.sql` |
| Entra | Promo Gifts V4 | risco de ruptura por produto e lista mensal "oportunidade de negociação" (itens parados com muito estoque) | alerta/consulta (a definir) | [A CONSTRUIR] | dossiê Supply; COB-C3 C3-E-06 |

**Situação real hoje:**
- Exercitado: 296 solicitações (284 do Champions na triagem), 61 cotações, 34 pedidos, 3 pagamentos e 10 fornecedores (consulta de 06/12; dossiê §1; V2 conferido).
- Em implantação: Compras ainda opera por WhatsApp, planilha e Bitrix; a última cotação e o último pedido no sistema são de 06/08/2026 (dossiê §1, §8.2 item 4).
- A cópia dos pedidos da XBZ (217) parou em 04/12 às 15:57 UTC (12:57 de Brasília), com 21 falhas "XBZ sem resposta". O agendamento segue "com sucesso"; o vigia abriu alerta interno em 04/12, ainda aberto em 06/12 (dossiê §3.2; V2-OP-14).
- "O Supply recebe, mas não avisa ninguém": `integration_outbox` = 0 (dossiê §6).
- 145 tabelas, 42 edge functions, 441 migrations, 28 crons; main `a4327cb7` de 06/12 (dossiê §1, cabeçalho).

**Divergências entre o desenho-alvo e o código:**
- Paga fornecedor sozinho: o gatilho `trg_auto_create_pagamento_on_delivery` cria o pagamento quando o pedido vira entregue (tela `/pagamentos`), contra a plano-D1 (decidida pelo dono em 25/11: o Finance paga, o Supply só pede; V5-01). O Finance também tem `pedidos_compra` próprio (dossiê §8.2 item 1).
- Não segue a RN-21 nem a RN-34: o saldo do fornecedor só pode sair depois que a triagem do Estoki aprova o material, e o pagamento fica retido enquanto houver ocorrência aberta com o fornecedor; hoje o pagamento nasce na entrega (V5-04).
- Recebimento e estoque próprios, duplicando o Estoki (dossiê §8.2 item 2).
- Cadastro de fornecedores próprio (~10), sem ponte com o Singu; produto próprio, ponte com o Gifts em 0% (dossiê §2, §8.2 item 3).
- Saída de WhatsApp/Bitrix/Banco Inter declarada no outbox, fora do Zapp, sem produtor (dossiê §3.3, §6).
- Mesmo item pode virar duas solicitações (Champions usa id do item, Design usa id da O.S.) (dossiê §8.2 item 6).
- Edge `xbz-api-fetch` existe só em produção, sem código no repositório (dossiê §3.3).
- IA: 7 funções, todas pelo módulo comum `_shared/ai_gateway.ts` (OpenRouter), sem o Fator X (V4-08).
- O dossiê diz que XBZ e Asia recebem pedido "por e-mail"; os documentos dizem que a API da Asia Import e a da Só Marcas são só catálogo e não criam pedido: o Comprador faz o pedido no portal (ou com o vendedor do fornecedor) e registra o número no Supply. XBZ e SPOT aceitam pedido e cancelamento pela API. A SPOT bloqueia conta com acesso de lugares diferentes, por isso o acesso automático aos portais usa a sessão de quem já está logado (extensões), nunca login-robô. (fonte: servidor `…\API - Asia Import\…\PLANO_INTEGRACAO_ASIA_IMPORT.md`; `…\Só Marcas - Api\…\INTEGRACAO_API_SO_MARCAS_ESPECIFICACAO_TECNICA.md`; `…\Turbo Master - 02\spotgifts_analise_cirurgica.md`; COB-C3 C3-C08)

**Top lacunas para cumprir o papel:**
1. Destravar a entrada do Champions: a correção é no Champions (mandar valor, prazo e vendedor cadastrado); chave única por item do pedido; decidir plano-D12 (pausar o envio) (dossiê §3.2, §6; SU-01; V2-OP-11).
2. Pedir pagamento ao Finance e desligar o pagamento próprio (SU-27, plano-D1, DD-43); receber o comprovante do Finance e enviá-lo ao fornecedor pelo Zapp (dono, 06/12) (dossiê §8.2 item 1).
3. Devolver status da compra ao Champions (SU-05/SU-40) (dossiê §6).
4. Pedir coleta ao Loggi/Lalamove e receber a conferência do Estoki (SU-29/SU-30) (dossiê §7).
5. Enviar o pedido ao fornecedor pelo Zapp (SU-09/18) (dossiê §3.2).
6. Trocar a regra provisória ("TI 02" aprova qualquer valor) pela alçada real da solicitação de compra, com valores, aprovadores e escalonamento (a alçada do **pagamento** é do Finance: DD-43); homologação de fornecedor pelo coordenador de compras ou diretor comercial (DD-43; SU-14/38) (dossiê §3.2; V2-OP-04).
7. Religar a cópia da XBZ e fazer o alerta do vigia chegar a uma pessoa; ler fornecedor do Singu (DD-03; plano-D34) (dossiê §8.2 itens 3 e 7; V2-OP-14).
8. Mostrar quantidade vendida × a comprar com +2% (+3% para vidros e porcelanas) (regra do dono, 06/12/2026) e criar a solicitação de alteração de valor: se o fornecedor cobrar mais que o custo do orçamento, o Comprador pede, o Financeiro aprova e o pagamento espera (V5-12).
9. O acompanhamento da gravação externa precisa dos campos que Compras usava em 2025: quantidade do pedido, quantidade comprada, quantidade produzida pela gravadora, tipo de gravação, data de envio e data de retirada, com filtro por evento e data de entrega. Serve à conta de perdas da RN-13 (gravadora externa: DD-50 pendente). As planilhas jan–jul/2025 são fonte para migrar o histórico. (fonte: servidor `40 - SISTEMAS\Visão\Gestão\Organograma e Processos 2026\...\Compras\Ordens de Compra - 2025\*.html` · COB-C1 C1-D-04)
10. O cadastro da gravadora externa guarda as condições que mudam custo e prazo: prazo de reclamação (LTP: 30 dias da retirada), tolerância de cor (LTP: Pantone Solid Coated obrigatório, variação de até 20%), taxas de urgência (LTP: 48 h +50%, 24 h +100%, mesmo dia +150%), custo da foto de aprovação e regras de retirada (pagamento antes, motorista informado). A compra continua com +2% (+3% vidro/porcelana) também na gravação externa (DD-44); perda acima disso na gravadora externa: DD-50. (fonte: servidor `…\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\…\Manual para o cliente - LTP.pdf`; COB-C3 C3-F01)
11. Guardar por fornecedor a tabela de prazos e a hora de corte, para o vendedor não prometer o que o fornecedor não cumpre. SPOT: produto liso pedido no site até 16h e liberado pelo financeiro dela sai no dia útil seguinte (Grande SP); gravação expressa de 48h só se pedida na compra e até 15h; demais gravações de 48h a 10 dias por técnica e quantidade, contadas da aprovação da arte, sem o transporte (prazo "estimado, não vinculativo"). (fonte: servidor `…\Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\spot_condicoes_comerciais2025_26_….pdf`, `spot_prazos_personalizacoes2025_26_….pdf`; COB-C3 C3-C02)
12. O campo `spot_pedidos.status` é texto livre. Traduzir para o kanban os 8 status oficiais da API SPOT: aguardando arte, maquete para aprovar, em processamento, aguardando estoque, processado, faturado, expedido (com rastreio) e cancelado; no portal, 10 nomes em português (Submetida … Anulada). Pedido com gravação reserva o estoque por até 15 dias esperando a arte. Os status VALIDATING, ARC, WORK, STOPPED, CANCEL e RFD de dois documentos vêm da API europeia: não usar. (fonte: servidor `…\API - Spot\2026\webservice_spot.pdf` pp. 39–45; `…\Spot - Api\Turbo Master - 02\SPOT_addendum_v6.md` §5; `…\API - Spot\API - CLAUDE - SPOT\API_REFERENCE.md`; COB-C3 C3-C04)
13. Na XBZ a separação só começa depois do pagamento, então o pagamento da XBZ entra como urgente no Finance (pela alçada da DD-43). O Supply traduz os 14 status logísticos da XBZ para o kanban (aguardando pagamento, em separação, pronto para retirada, aguardando transportadora, finalizado, cancelado). Cancelamento pela API só enquanto o pedido não entrou em produção. (fonte: servidor `…\API - XBZ\XBZ_API__GuiaIntegracao__V001 (1).pdf`; `…\Xbz - Api\Minha Xbz - Ruiz - Api - Turbo\ANALISE_DEFINITIVA_API_XBZ_v5.md`; COB-C3 C3-C05)
14. Pedidos e status têm prioridade sobre o catálogo dentro do teto diário de consultas (SPOT: pedidos sem limite; XBZ: 36 por CNPJ, com bloqueio do cadastro de quem passar). (fonte: servidor `…\API - Spot\2026\webservice_spot.pdf`; `…\API - XBZ\XBZ_API_NOVIDADES_E_MELHORIAS_2026-11.md`; COB-C3 C3-C07)
15. A Só Marcas tem o programa "SM Revenda": white label/dropshipping, mais de 2.000 produtos, frete CIF em SP e região e FOB no resto. Antes de qualquer acordo, conferir os CNPJs do grupo: um estudo de 2025 achou CNPJs baixados ou inaptos. (fonte: `~/Acervo-IA/projetos-notebooklm/Adm01/solucoes-sm-revenda-para-brindes-corporativos-whit_27c73bf4/` — COB-C6 C6-C-13)
16. **Homologação de fornecedor com nota de 0 a 100** (preço, prazo, qualidade, histórico de entrega), em 5 faixas (Excelente, Bom, Regular, Insuficiente, Crítico), com aviso quando a nota cai ou a homologação vai vencer. Homologa o coordenador de compras ou o diretor comercial (DD-43). [PARCIAL] — **correção v1.3 (K4-09):** o motor de nota e homologação já existe no **Singu** desde mar/2026 (`Singu_V2/supabase/migrations/20260329175425_create_supplier_scores_and_qualification_config.sql`, `…20260329175516_create_supplier_score_history_and_recalc_function.sql`), sem uso; ligar ao Supply em vez de construir (critérios do V5-24 ainda não aplicados). (fonte: `SCORE - FORNECEDOR/overview.md:22-23,29-32`; `engineering-notes.md:15` — COB-C5 C5-ME-15)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Promo Supply V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e calendário (DD-88), com o componente `promo-tarefas`:** quadro(s) Compras. Regras gatilho → tarefa que caem aqui: nº 2, 16, 17, 22 (anexo de tarefas §3). Estado: componente extraído (promo-tarefas PRs #1 a #4 — módulo, migration-modelo, kit de eventos e vendor-sync —, mescladas em 06/12); adoção neste sistema **[A CONSTRUIR]**.
- **Robôs por etapa (anexo de automação §3.4, Promo Supply V2 — quadro "Compras"):** 10 linhas de robô (5 [PARCIAL], 2 [DEFEITO], 3 [A CONSTRUIR]); os robôs rodam no motor único do `promo-tarefas` (RB-218/RB-222), com as travas na função que executa.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: admin, coordinator, buyer, finance, viewer, supplier; Função de checagem no banco: `has_role`, `has_permission(module, action)`; Confere se está ativo: não; Recorte: tenant / organização; Guarda na tela: `PermissionGate`, `ProtectedRoute`; Permissões finas: `permissions(module, action)` + `role_permissions`; Auditoria: **trilha só de inclusão com elo de hash**; Papel no cadastro: viewer; tem **SCIM** (`active=false` bloqueia).
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 22 como herdeiro principal (17 ativos, 5 desligados, 0 arquivados) e 12 como herdeiro secundário ou canal. Ativos: 37 · Atualizar Status Pedidos SPOT [A CONSTRUIR]; 76 · Buscar Fornecedores Compras Gravação [A CONSTRUIR]; 77 · Buscar Fornecedores COT Gravação [A CONSTRUIR]; 98 · Cancelar Pedido SPOT [A CONSTRUIR]; 99 · Cancelar Pedido XBZ via Bitrix24 [CONSTRUÍDO, SEM TESTE]; 122 · Criar SPA COT COMERCIAL GRAVAÇÃO [A CONSTRUIR]; 123 · Criar SPA COT COMPRAS GRAVAÇÃO [A CONSTRUIR]; 125 · Criar SPAs por Fornecedor [PARCIAL]; 148 · Enviar Comprovante de Pagamento Fornecedor [A CONSTRUIR]; 149 · Enviar Comprovante de Pagamento Ordem Compras [A CONSTRUIR]; 154 · Enviar Mensagem COT Fornecedor Compras [A CONSTRUIR]; 155 · Enviar Mensagem COT Fornecedor Gravação [A CONSTRUIR]; 156 · Enviar Mensagem Ordem de Compras Fornecedor [PARCIAL]; 165 · Fluxo - Escavador - Fornecedor [A CONSTRUIR]; 180 · Integração Bitrix24 com API de 2 Fornecedores sem herdeiro (desligar); 252 · Solicitar Pedido SPOT [CONSTRUÍDO, SEM TESTE]; 253 · Solicitar Pedido XBZ via Bitrix24 [CONSTRUÍDO, SEM TESTE]. Desligados/arquivados (pos): 57, 207, 208, 250, 262.
- **Cartões RB-nnn (21; 19 com DDL):** por onda Onda 1: 6, Onda 2: 1, Onda 3: 11, Onda 4: 1, Onda 7: 1, Onda 8: 1. RB-008 (G); RB-013 (M); RB-019 (P); RB-020 (G); RB-021 (M); RB-025 (M); RB-040 (M); RB-069 (M); RB-070 (M); RB-071 (M); RB-072 (G); RB-073 (M); RB-074 (M); RB-075 (M); RB-076 (G); RB-077 (M); RB-078 (M); RB-082 (P); RB-083 (M); RB-168 (P); RB-215 (P).
- **Falhas e lacunas que citam o sistema:** FA-02, FA-12, FA-13, FA-14, FA-15, FA-16, FA-18, FA-24, FA-26, FA-28, FA-37 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Supply aprova e marca pago (`src/hooks/usePagamentos.ts:221-239`, DIV-C01) contra DD-10/DD-43; PR #865 "Supply pede o pagamento ao Finance e deixa de pagar" (RB-008, aberta em 06/12).
  - O crédito com fornecedor **já existe** no Supply (K4-09; o manual o punha no Finance, FI-63) → fica no Supply.
  - Operação real de compras está no Painel Compras da VPS (~3.350 itens em `vendas.ordens_compra`, 25/11; Supply 34 pedidos — K4-05, FA-26).


---

### Fast Gravações V2

**Dossiê completo:** [sistemas/Fast_Gravacoes_V2.md](../sistemas/Fast_Gravacoes_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): executor da gravação interna (chão de fábrica — fila, máquina, operador, perdas) e dono do manuseio/embalagem (decisão plano-D32, emite `manuseio.concluido`) (dossiê §2.1).

**O que ele NÃO faz (fronteiras):**
- Arte, mockup, aprovação de arte e emissão da O.S. → Promo Design V2 (dossiê §2.2).
- Gravação terceirizada → Promo Supply V2 (SU-26) (dossiê §2.2); a primeira peça da gravadora é acompanhada pelo Supply, mas registrada no Fast (DD-39). A compra da gravação externa segue a DD-43 (Supply pede, Finance paga) e a quantidade a mais da DD-44 (+2%, vidro e porcelana +3%); se a RN-13 vale para gravadora externa: DD-50, pendente.
- Recebimento, triagem e expedição física → Estoki V2 (dossiê §2.2).
- Frete → Loggi Flow V2 / Lalamove V2; preço da gravação → Promo Gifts V4 (dossiê §2.2).
- Cadastro de máquinas (planejado no Finance) e ficha técnica oficial (planejada no Gifts) — hoje ficam no próprio Fast (dossiê §2.2).

**Quem usa:** departamentos Gravação; Manuseio e Embalagem. Perfis coordenador, gerente, operador e admin; ~10 contas de login (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `fast-gravacoes-v2.vercel.app`; domínio `fastgravacoes.com.br` citado em CORS/CSP (dossiê §1) |
| Repositório | `adm01-debug/Fast_Gravacoes_V2` (público) (dossiê §1) |
| Supabase | `uoujzvpecohinketylud` (refs antigos não usar) (dossiê §1) |
| Departamento dono | Gravação; Manuseio e Embalagem (dossiê §1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Fila de produção e Kanban | Ordens por técnica, 3 "No Jeito" por técnica automáticas, arrastar muda status | [CONSTRUÍDO] — ~650 ordens (dossiê §1, §3.1) |
| Painel do operador | Iniciar/pausar/finalizar, quantidade, perdas e fotos | [CONSTRUÍDO] (dossiê §3.1, §4.1) |
| Nova ordem manual | Coordenador/gerente cria ordem de gravação | [CONSTRUÍDO] (dossiê §3.1) |
| API externa `erp-api` | Outros sistemas criam e consultam ordens (usada pelo Design) | [CONSTRUÍDO] (dossiê §6 #2) |
| Rastreio público `/track` | Cliente vê o status da ordem sem o nome do cliente | [CONSTRUÍDO] (dossiê §6 #16) |
| Embalagem/manuseio | Tarefa nasce ao finalizar a gravação; checklist, SLA, defeitos, retrabalho | [CONSTRUÍDO, SEM TESTE] — nenhuma tarefa no banco ainda (dossiê §4.2) |
| Remessas (`/logistics`) | Remessa nasce ao ficar "pronto para envio"; transportadora e rastreio à mão | [CONSTRUÍDO, SEM TESTE] — nenhuma remessa ainda; fora do papel do Fast: deixar ao Estoki/Loggi (dossiê §4.4; V2-OP-15) |
| Máquinas, operadores, turnos, gamificação | Cadastro, produtividade, passagem de turno, ranking | [CONSTRUÍDO] — 10 máquinas recebem ordens (dossiê §3.1, §9.4) |
| Indicadores | KPIs, OEE, controle estatístico, BI, custeio ABC | [CONSTRUÍDO, SEM TESTE]; exercício NÃO VERIFICADO (dossiê §3.1) |
| Manutenção (TPM) e previsão de falha | Planos, execuções, alertas; previsão por IA | [CONSTRUÍDO, SEM TESTE] — nenhum registro ainda (dossiê §1, §8.1) |
| Rastreabilidade de lotes e insumos | Lotes com assinatura eletrônica; estoque de tinta/tela | [CONSTRUÍDO, SEM TESTE] — nenhum lote ainda (dossiê §8.1 item 10) |
| Fichas técnicas e assistente de IA | Base de conhecimento e chat técnico | [PARCIAL] — IA sem chave; 2 funções com IA direta, sem o Fator X (dossiê §3.2; V4-08) |
| Biblioteca de insumos, fórmulas de cor e receitas aprovadas | Tintas, fórmulas de cor (Pantone × tinta), telas, clichês e gabaritos, com local; receita aprovada de cada cliente para a recompra; aceite ou devolução da O.S. pelo líder da técnica; proposta de ajuste da ficha técnica do Gifts. Os líderes técnicos do Fast são os únicos que editam a FTPT, que fica no Gifts. Hoje a técnica tem só nome, cor e tempo de preparação (regra do dono, 06/12/2026; anexo FICHA-TECNICA-DESIGN-FAST §2, §5, §7) | [A CONSTRUIR] |
| Primeira peça, telas/clichês, fila por estúdio | Etapas do processo real da fábrica. **Primeira peça (regra do dono, 06/12/2026 — DD-39):** o Fast é o registro de toda primeira peça (internas, do fornecedor e da gravadora): foto, quem aprovou, quando; aprovam o vendedor e o coordenador de design, + o cliente quando marcado (DD-40); reprovada → nova peça com motivo | [A CONSTRUIR] FA-03/04/05 (dossiê §8). A primeira peça não existe no código do Fast (nenhuma ocorrência de "piloto" nem de "primeira peça" na `main` de 06/12/2026); a inspeção de qualidade do lote, com fotos e aprovado/rejeitado (`supabase/migrations/20251220142015_2e9cca54-f820-43ff-b527-c074f79eebb4.sql:52`), pode servir de base, mas não é por O.S. nem tem as aprovações. Hoje a aprovação passa pelo fluxo n8n "Aprovação Peça Piloto Grupo Bitrix", que manda a foto ao grupo do Bitrix (V6-C-05) |
| Complemento (v1.2) (C3-F08) | O Fast é dono do cadastro de estúdios e máquinas, com um código único por máquina, usado na fila por técnica/estúdio/máquina. Antes de migrar do Bitrix, montar a tabela de equivalência entre os códigos do plano de SP (Digital 01–02, DTF T01–02/UV01, Laser F01–F05, Silk C01–C05, Tampo 01–04 etc.) e os dos SPAs de Gravação. (fonte: servidor `…\Fast Gravações\…\Tarefas - Fast Gravações SP.xlsx`; COB-C3 C3-F08) | — |
| Complemento (v1.2) (C3-F17) | O Fast mostra o cronograma do dia seguinte, fechado por Compras, em três listas: a despachar, a revisar e prontos aguardando despacho (com previsão de entrega). (fonte: servidor `…\Promo Supply\01 - Ideias e Requisitos\Processo - Compras\DOCUMENTACAO_PROCESSOS_COMPRAS.md`; COB-C3 C3-F17) | — |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Design V2 | O.S. fechada vira ordem "Na Fila" (`os.closed`), sem arte/mockup/cores/tiragem | `erp-api POST /jobs` (chave `x-api-key`) | [PARCIAL] — recebe e cria a ordem (exercitado em 24/11); a ordem chega sem arte, cores e nº do pedido, e a prioridade vem sempre "high" (`adapters/fast_gravacoes.ts:61` no Design) | dossiê §6 #1; V2-OP-12 |
| Entra | Promo Design V2 | O.S. entregue (`os.completed`) | idem | [CONSTRUÍDO, SEM TESTE]; o que o Fast faz com ele NÃO VERIFICADO | dossiê §7 #14 |
| Entra | Promo Gifts V4 | `ftpt.validada` / `ftpt.versionada` (ficha técnica do produto × técnica) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Sai | Promo Design V2 | `os.aceita` / `os.devolvida`; `receita.aprovada` | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Sai | Promo Gifts V4 | `ftpt.ajuste_proposto` (proposta de nova versão da ficha) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Entra e sai | Bitrix24 | Negócios viram ordens `BTX-<id>`; status, quantidade e perdas voltam | `bitrix24-sync` | [PARCIAL] — sem chaves; envio falha em silêncio | dossiê §6 #3 |
| Entra | Estoki V2 | `triagem.ok` libera a ordem | — | [A CONSTRUIR] FA-01 | dossiê §6 #5 |
| Entra | Promo Gifts V4 | Ficha técnica das técnicas | — | [A CONSTRUIR] FA-09 | dossiê §6 #7 |
| Sai | Promo Champions V2.1 | Início, primeira peça (`gravacao.primeira_peca_pronta`, `primeira_peca.aprovada`, `primeira_peca.reprovada`), conclusão, perdas | — | [A CONSTRUIR] FA-06/FA-10 | dossiê §6 #4; DD-39 |
| Sai | Promo Design V2 | Primeira peça pronta para o coordenador de design aprovar; resultado da aprovação | evento | [A CONSTRUIR] | DD-39 |
| Sai | Estoki V2 | `manuseio.concluido` / material gravado | — | [A CONSTRUIR] FA-08/FA-10 | dossiê §6 #5 |
| Sai | Promo Supply V2 | Perdas acima da tiragem (reposição), redirecionar para gravadora externa | — | [A CONSTRUIR] FA-06/FA-14 | dossiê §6 #8 |
| Sai | Cliente final | Status da ordem | página pública `/track` | [CONSTRUÍDO] | dossiê §6 #16 |
| Entra | Promo Finance V2 (Patrimônio) | cadastro das máquinas e aviso de manutenção; máquina em manutenção sai da capacidade e a fila é recalculada | meio não definido no plano | [A CONSTRUIR] (PA-RN-09/15, PA-15) | …/claude-planos-19-Patrimonio_Finance_V2.md:42, :48; …/claude-planos-execucao-E02.md:4620 · COB-C5 C5-PL-01, C5-E1-24 |
| Sai | Promo Finance V2 (Patrimônio) | chamado de manutenção, parada e horímetro da máquina | meio não definido no plano | [A CONSTRUIR] (PA-RN-09) | …/claude-planos-19-Patrimonio_Finance_V2.md:42 · COB-C5 C5-PL-01 |

**Situação real hoje:**
- Exercitado: fila/Kanban com ~650 ordens. Embalagem, remessa, manutenção e arquivo ainda sem registros (em implantação) (dossiê §1).
- Banco é 93% log de erro: `error_logs` ~2,9 milhões de linhas, 1,3 GB (dossiê §3.3).
- As 37 linhas do plano FA (240 etapas) estão "não iniciado" (dossiê §8.2).
- Bitrix deixou de ser usado para gravação desde mar/2026; processos paralelos (Apps Script, Painel Compras, planilha) com uso NÃO VERIFICADO (dossiê §8.4, §9).
- Crons de produção com execução recente `succeeded`; main `36cbbec30` de 06/12 (dossiê §3.2, cabeçalho).

**Divergências entre o desenho-alvo e o código:**
- A ordem nasce sem material e sem arquivo: nada liga a ordem à triagem do Estoki nem traz a arte do Design; a arte já fica ligada à O.S. no Design, falta mandá-la (dossiê §8.1 item 1; V2-OP-12).
- Toda mudança de status tenta avisar o Bitrix24 e falha em silêncio (dossiê §8.1 item 9).
- Remessa própria (`/logistics`, tabela `shipments`) sobrepõe Estoki/Loggi; o plano diz que o Fast não expede: deixar ao Estoki/Loggi (dossiê §8.1 item 6; V2-OP-15).
- Máquinas e fichas técnicas próprias, contra o plano (Finance e Gifts) (dossiê §2.2). A tabela de técnicas é editada no próprio Fast, só pelo coordenador (`src/components/settings/TechniqueManagement.tsx:55-58`; V4-17).
- Técnicas desencontradas: banco usa `laser`/`serigrafia`, código usa `silk-textile` (dossiê §3.5).
- Avisos de manutenção por WhatsApp/SMS (Twilio) são falsos; e-mail via Resend sem chave — nada passa pelo Zapp (dossiê §6 #13, #15).
- Manutenção das máquinas: a ficha põe no Fast (TPM, [CONSTRUÍDO, SEM TESTE]). A RN-32 e o plano 19 põem o cadastro das máquinas e as ordens de manutenção (preventiva e corretiva) no Promo Finance V2, módulo Patrimônio; o Fast fica com a tela de chão de fábrica (abre o chamado, registra parada e horímetro) e lê as máquinas. Decisão pendente — ver Parte 10.2. (fonte: ~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-19-Patrimonio_Finance_V2.md:42, :48 · COB-C5 C5-PL-01)

**Top lacunas para cumprir o papel:**
1. Ordem em dois tempos: "aguardando material" até o `triagem.ok` do Estoki, com o arquivo copiado (FA-01) (dossiê §8.2).
2. Receber e confirmar o arquivo de gravação do Design (FA-02, DE-04) (dossiê §8.2).
3. Registro da primeira peça de toda O.S. (foto, quem aprovou, quando), com aprovação do vendedor e do coordenador de design e do cliente quando marcado (regra do dono, 06/12/2026 — DD-39, DD-40; FA-05); hoje passa por um fluxo n8n + grupo do Bitrix (dossiê §8.1 item 2; V6-C-05).
4. Perdas avisam vendedor/Compras e abrem reposição acima da margem de perdas: +2% na maioria dos casos, +3% para vidros e porcelanas (regra do dono, 06/12/2026) (FA-06) (dossiê §8.1 item 4).
5. Emitir `manuseio.concluido` e conclusão ao Champions e ao Estoki (FA-08/FA-10) (dossiê §8.2).
6. Desligar o `bitrix24-sync` (FA-11) (dossiê §8.2).
7. Fila por estúdio/máquina com capacidade por dia (FA-03) (dossiê §8.1 item 3).
8. Biblioteca de insumos e fórmulas de cor, receita aprovada por cliente, aceite/devolução da O.S. e proposta de ajuste da ficha técnica ao Gifts (regra do dono, 06/12/2026; anexo FICHA-TECNICA-DESIGN-FAST §2, §5, §7).
9. Plano antigo, não confirmado: a Fast atender outras empresas de brindes (meta de 20–25 clientes, R$ 100–125 mil/mês), com pagamento na retirada e portal para o cliente ver o status. Se o dono mantiver, o Fast precisa de cliente externo (cadastro no Singu), preço de serviço, faturamento pelo Finance e prioridade entre pedido Promo × cliente externo. Decisão pendente — ver Parte 10.2. Situação hoje: NÃO VERIFICADO. (fonte: servidor `…\Fast Gravações\…\Tarefas - Fast Gravações SP.xlsx`; `…\Fast Gravações - Aquisições e Melhorias(Recuperado Automaticamente).xlsx`; COB-C3 C3-F06)
10. Plano de 2025 para o manuseio: contar itens pequenos por peso (balança de precisão: peso unitário × peso do lote) e controlar como insumo, no checklist da tarefa, envelopes translúcidos adesivos em 5 tamanhos e sacos PP adesivos. Se já existe: NÃO VERIFICADO. (fonte: servidor `…\Fast Gravações\…\Melhorias - Processos - Embalar - 2025.xlsx`; `…\Envelopes Personalizados.xlsx`; COB-C3 C3-F05)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Fast Gravações V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e calendário (DD-88), com o componente `promo-tarefas`:** quadro(s) Gravação · Manuseio (time próprio). Regras gatilho → tarefa que caem aqui: nº 18, 25, 26 (anexo de tarefas §3). Estado: componente extraído (promo-tarefas PRs #1 a #4 — módulo, migration-modelo, kit de eventos e vendor-sync —, mescladas em 06/12); adoção neste sistema **[A CONSTRUIR]**.
- **Robôs por etapa (anexo de automação §3.5, Fast Gravações V2):** 10 linhas de robô (7 [PARCIAL], 2 [A CONSTRUIR], 1 [CONSTRUÍDO]); os robôs rodam no motor único do `promo-tarefas` (RB-218/RB-222), com as travas na função que executa.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: coordinator, operator, manager, admin; Função de checagem no banco: `has_role` (2 versões), `has_permission`; Confere se está ativo: **sim**; Recorte: papel / tudo; Guarda na tela: `ProtectedRoute` (`allowedRoles`, `requiredPermission`) e menu; Permissões finas: `role_permissions(... is_granted)`; Auditoria: elo de hash + `login_audit`; Papel no cadastro: operator. Riscos: R12 (§5).
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 3 como herdeiro principal (1 ativos, 1 desligados, 1 arquivados). Ativos: 23 · Aprovação Peça Piloto Grupo Bitrix [A CONSTRUIR]. Desligados/arquivados (pos): 50, 129.
- **Cartões RB-nnn (14; 13 com DDL):** por onda Onda 3: 2, Onda 4: 10, Onda 7: 1, Onda 8: 1. RB-061 (M); RB-081 (M); RB-112 (M); RB-113 (M); RB-114 (G); RB-115 (M); RB-116 (M); RB-117 (M); RB-118 (M); RB-119 (G); RB-120 (M); RB-124 (P); RB-167 (P); RB-201 (P).
- **Falhas e lacunas que citam o sistema:** FA-01, FA-02, FA-04, FA-30, FA-34, FA-35, FA-36, FA-41, FA-42, FA-50, FA-56 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Agenda por máquina com **alerta** de conflito (marca o job; não impede agendar) existe (`src/components/calendar/CalendarTimeline.tsx:232,263`; `src/features/jobs/hooks/useSchedulingConflicts.ts:91-96`; teste `src/features/jobs/hooks/useSchedulingConflicts.test.tsx:62`) [CONSTRUÍDO]; 50 máquinas a carregar do Bitrix (RB3-10).
  - Quadro Manuseio separado (time próprio, DD-88) [A CONSTRUIR]; `packaging_checklist_items` já existe.


---

### Estoki V2

**Dossiê completo:** [sistemas/Estoki_V2.md](../sistemas/Estoki_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): sistema do Estoque e Triagem — recebe o material do fornecedor, confere quantidade e avaria, faz a triagem peça a peça com fotos, endereça, guarda até a gravação, faz inventário, trocas/devoluções e prepara a saída (romaneio, box) (dossiê §2).

**O que ele NÃO faz (fronteiras):**
- Pedido do cliente → Promo Champions V2.1; cliente → Singu V2 (dossiê §2, §8).
- Compra e fornecedor → Promo Supply V2 (dossiê §2).
- Catálogo → Promo Gifts V4 (o Estoki só replica o cadastro) (dossiê §2).
- Gravação e manuseio → Fast Gravações V2 (plano-D32) (dossiê §2).
- Frete → Loggi Flow V2 (plano-D5/ES-17); faturamento, NF e boleto → Promo Finance V2 (dossiê §2).
- WhatsApp/SMS → Zapp Web V2 (dossiê §8).

**Quem usa:** operador de estoque/triagem (triador), conferente, supervisor/coordenador de estoque, administrador; pelos planos também Expedição e Logística. Papéis: operador, supervisor, admin — a conferência de recebimento exige supervisor (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | NÃO VERIFICADO — CI aponta `https://estoki-v2.vercel.app`; projeto Vercel oficial `estoki-v2` (team juca1) (dossiê §1) |
| Repositório | `adm01-debug/Estoki_V2` (público) (dossiê §1) |
| Supabase | `ookjbflsnoefnsixrspc` (dossiê §1) |
| Departamento dono | Estoque e Triagem; Expedição – Entrada; Expedição – Saída (SP) (dossiê §1; V3-C-10) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Recebimento | Novo recebimento manual ou importar NF (XML), um lote por item | [CONSTRUÍDO] — 43% concluído (dossiê §1, §3.2) |
| Conferência de recebimento | Volumes, scan, voz, balança, assinatura → conferido/divergência | [CONSTRUÍDO] com lacunas (não é cega; avaria não é gravada) (dossiê §3.3) |
| Triagem / qualidade | Amostragem, fotos obrigatórias, aprovado/reprovado, setor de conserto | [PARCIAL] — 39% (dossiê §1, §3.3) |
| Estoque e armazenagem | Posições porta-palete/box, putaway, mapa, endereçamento, etiquetas | [CONSTRUÍDO]; tarefas de guarda só à mão [PARCIAL] — 65% (dossiê §3.4) |
| Custódia por zona | Transferência entre zonas com assinatura, checkpoints, ocorrências de perda | [CONSTRUÍDO], manual (dossiê §3.4) |
| Inventário e ajustes | Ciclos e contagens; ajuste solicitado e aprovado | Ciclo [PARCIAL] (não gera contagens); ajustes [CONSTRUÍDO] — 47% (dossiê §3.7) |
| Picking e ondas | Separação com baixa de estoque; ondas | Picking [CONSTRUÍDO]; ondas [PARCIAL] (dossiê §3.1) |
| Romaneio e entrega | Carga, motorista, rota; entregue/recusado | [PARCIAL] — sem comprovante (dossiê §3.6) |
| Trocas e devoluções | Registro e painel | [CONSTRUÍDO] — 71% (dossiê §1, §3.1) |
| Análises | KPIs, alertas, divergências, score de fornecedor, rastreabilidade | [CONSTRUÍDO] (dossiê §3.1) |
| Pedidos e clientes próprios | Cadastro manual de pedidos e clientes | [CONSTRUÍDO] (fora do papel) (dossiê §3.1) |
| Transportadoras, pagamentos, marketplaces | Cotação/rastreio próprio, PIX/boleto/Stripe, Mercado Livre/Amazon/SAP/TOTVS | [PARCIAL] (fora do papel) (dossiê §6.2) |
| Saída e retorno da gravação/manuseio | Material vai ao Fast e volta | [A CONSTRUIR] (só existe o valor na lista de status) (dossiê §3.6) |
| Reserva por pedido, amostras, requisição de insumos | — | [A CONSTRUIR] — não existe reserva por pedido: `stock_reservations` é migration que não está no banco, e a "reserva" é só o status da posição; amostras e requisição só no plano (dossiê §3.5, §3.8, §8; V2 conferido) |
| Complemento (v1.2) (C3-F04) | Formato do endereço do estoque de SP (plano de 2025): Rua 1–2 · Módulo 1–30 · Andar A–D (ex.: R1-M12-C), em 2 porta-pallets. O Estoki cadastra as posições nesse formato e a etiqueta do volume mostra o endereço. (fonte: servidor `…\Fast Gravações\…\00 - Estoque e Armazenamento - São Paulo - 2025.xlsx`; COB-C3 C3-F04) | — |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Cadastro de produto (nunca o estoque) | edge `produtos-sync` + cron 30 min | [CONSTRUÍDO] — 20.877 produtos | dossiê §6.1 |
| Entra | Fornecedor (NF-e) | XML da NF de entrada | importação manual na tela | [PARCIAL] (XML não é guardado) | dossiê §3.2, §6.2 |
| Entra | Promo Champions V2.1 | Pedido e itens | — | [A CONSTRUIR] ES-02 | dossiê §6.1 |
| Entra | Promo Supply V2 | Pedido de compra e previsão | — | [A CONSTRUIR] ES-05 | dossiê §6.1 |
| Entra | Loggi Flow V2 | `coleta.realizada` cria o recebimento | — | [A CONSTRUIR] ES-01 | dossiê §6.1 |
| Entra | Promo Finance V2 | `nf.autorizada` libera expedição | — | [A CONSTRUIR] ES-04 | dossiê §8 |
| Entra | Fast Gravações V2 | Retorno do material gravado e manuseado | — | [A CONSTRUIR] ES-03 | dossiê §6.1 |
| Sai | Fast / Finance / Supply | `triagem.ok` (libera a gravação e o saldo do fornecedor: pela regra do dono RN-21, o saldo só é pago depois que a triagem aprova; pela RN-34, o pagamento fica retido com ocorrência aberta; regra de pagamento ao fornecedor na DD-43; o segundo 50% do fabricado é pago **depois da triagem aprovada no Estoki** — DD-48, decidida pelo dono em 06/12/2026) | — | [A CONSTRUIR] ES-08; hoje aprovar a triagem não move nada (`eventos_triagem` só tem gatilhos de XP e `updated_at`) | dossiê §6.1; V2-OP-08, V5-04; V2 conferido |
| Sai | Supply / Champions | Divergência e devolução | — | [A CONSTRUIR] ES-05 | dossiê §6.1 |
| Sai | Loggi Flow V2 | Romaneio abre a coleta | — | [A CONSTRUIR] ES-17 | dossiê §6.1 |
| Sai | Fornecedor | Alerta de divergência por e-mail | Resend (`alerta-divergencia-fornecedor`), botão manual | [CONSTRUÍDO, SEM TESTE] (chave NÃO VERIFICADO) | dossiê §3.3, §6.2 |

**Situação real hoje:**
- Em implantação. Exercitado: `lotes` 37, `eventos_triagem` 11, `orders` 5, `romaneios` 25; `comprovantes_entrega` e `receivings` ainda vazios (dossiê §1).
- Exceção: 20.877 produtos replicados do catálogo do Gifts (dossiê §6.1).
- 247 edge functions: 100 publicadas, 147 sem deploy, a tela chama 22; 43 tabelas que as edges supõem não existem (dossiê §1, §3.9).
- 6 crons ativos, 519 execuções e 0 falhas em 7 dias (medição de 02/12) (dossiê §1).
- Segurança: senha de produção no histórico do git (SEC-01) em repositório público (dossiê §5).

**Divergências entre o desenho-alvo e o código:**
- É uma ilha: nenhuma integração com Champions, Supply, Fast, Loggi, Lalamove, Finance ou Bling (dossiê §8 item 1; conferido no código, V2).
- Pedidos e clientes próprios, em vez de Champions e Singu (dossiê §8, tabela de conflitos).
- Pagamentos, PIX, boleto e Stripe próprios, em vez do Finance (dossiê §8).
- Cotação, etiqueta e rastreio de frete próprios (22 rotinas; das 23 contadas, `lot-tracking` é rastreio de lote, não de frete), em vez do Loggi Flow (plano-D5/ES-17 manda desligar) (dossiê §8; V2 conferido).
- IA: 7 funções, todas chamando o provedor direto, sem o Fator X (V4-08).
- WhatsApp/SMS próprios (stubs), em vez do Zapp Web V2 (dossiê §6.2, §8).
- Estoque também existe no Champions (CH-45, NÃO VERIFICADO) e recebimento/estoque no Supply (dossiê §8; dossiê Supply §8.2).

**Top lacunas para cumprir o papel:**
1. Receber pedido e itens do Champions (ES-02) e ligar o recebimento à compra do Supply (dossiê §8 item 2).
2. Recebimento criado pela coleta do Loggi/Lalamove (ES-01) (dossiê §3.2).
3. Triagem ligada ao lote, comparando com a O.S., e emitir `triagem.ok` (ES-08). Na reprovação, abrir ocorrência com o fornecedor (fotos, motivo, contagem), separar o material e reter o pagamento (RN-34); o Coordenador de Compras decide troca, devolução do lote ou conserto (dossiê §8 itens 3 e 4; V5-10).
4. Saída para gravação e retorno do Fast (ES-03) (dossiê §8 item 8).
5. Romaneio abrindo a coleta no Loggi, com comprovante de entrega (ES-17) (dossiê §3.6, §8 item 10).
6. Rastreabilidade por volume com bip e foto (ES-24, plano 21): material não anda sem bipar (RN-33); todo volume tem responsável, com aceite e foto a cada transferência (RN-35). A entrada só conta volumes; a Triagem abre e confere (dossiê §8 item 18; V5-30).
7. Desligar as funções fora do papel (pedidos, pagamentos, frete, marketplaces) (dossiê §8).
8. Insumos padrão do manuseio a controlar: envelopes translúcidos adesivos em 5 tamanhos e sacos PP adesivos; balança de precisão para contagem por peso ligada ao Fast/Estoki. (fonte: servidor `…\Fast Gravações\…\Melhorias - Processos - Embalar - 2025.xlsx`; COB-C3 C3-F05)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Estoki V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e calendário (DD-88), com o componente `promo-tarefas`:** quadro(s) Expedição Entrada · Triagem · Expedição Saída. Regras gatilho → tarefa que caem aqui: nº 21, 23, 27, 28, 29 (anexo de tarefas §3). Estado: componente extraído (promo-tarefas PRs #1 a #4 — módulo, migration-modelo, kit de eventos e vendor-sync —, mescladas em 06/12); adoção neste sistema **[A CONSTRUIR]**.
- **Robôs por etapa (anexo de automação §3.6, Estoki V2):** 15 linhas de robô (6 [A CONSTRUIR], 9 [PARCIAL]); os robôs rodam no motor único do `promo-tarefas` (RB-218/RB-222), com as travas na função que executa.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: operador, supervisor, admin (por tenant); Função de checagem no banco: `has_role` com tenant; Confere se está ativo: não; Recorte: tenant / papel; Guarda na tela: `RoleRoute`, `AccessControl`; Permissões finas: `permissions(code)` + `role_permissions(granted_by)`; Auditoria: linhas sensíveis, `login_logs`; Papel no cadastro: operador. Riscos: R12 (§5).
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 5 como herdeiro principal (1 ativos, 2 desligados, 2 arquivados) e 2 como herdeiro secundário ou canal. Ativos: 16 · Agrupar Pedidos Expedição Saida [A CONSTRUIR]. Desligados/arquivados (pos): 75, 167, 196, 210.
- **Cartões RB-nnn (23; 19 com DDL):** por onda Onda 4: 16, Onda 5: 4, Onda 7: 1, Onda 8: 2. RB-097 (G); RB-098 (G); RB-099 (P); RB-100 (G); RB-101 (M); RB-102 (G); RB-103 (M); RB-104 (G); RB-105 (M); RB-106 (G); RB-107 (M); RB-108 (M); RB-109 (M); RB-110 (P); RB-111 (M); RB-121 (M); RB-125 (G); RB-126 (M); RB-127 (M); RB-129 (P); RB-170 (P); RB-202 (P); RB-212 (P).
- **Falhas e lacunas que citam o sistema:** FA-01, FA-02, FA-13, FA-14, FA-17, FA-30, FA-51 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - A NF importada nasce "recebida" e os volumes são inventados na tela (FA-30, K4-08) **[DEFEITO]**.
  - Herda `Agrupar Pedidos Expedição Saida` (sem trava contra repetição — requisito RB-125).


---

### Loggi Flow V2

**Dossiê completo:** [sistemas/Loggi_Flow_V2.md](../sistemas/Loggi_Flow_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12). É o sistema da Logística: decide como o material se move e quanto custa. Cuida da coleta no fornecedor ou na gravadora até a Expedição e da saída ao cliente: cotar frete, escolher a transportadora, despachar com NF, rastrear, registrar ocorrências e comprovante, conciliar a fatura de frete (dossiê §2). Pela regra de 06/12, recebe o pedido do Promo Champions V2.1 e devolve os status a ele.

**O que ele NÃO faz (fronteiras):**
- Dono do pedido e aviso ao vendedor → Promo Champions V2.1 (dossiê §2).
- Emitir NF/DANFE, pagar frete, cobrar → Promo Finance V2 (hoje Bling) (dossiê §2, plano-D16).
- Conferir, triar, embalar, montar romaneio (lista de volumes da carga) e bipar caixas → Estoki V2 (dossiê §2, plano-D5).
- Executar a corrida Lalamove e cadastrar motorista terceirizado → Lalamove V2 (dossiê §2; plano-D2, decidido pelo dono em 25–26/11: o Loggi decide e cota, o Lalamove executa — V5-01).
- Cadastro mestre de clientes, fornecedores e transportadoras → Singu V2 (DD-03 de 06/12, que substitui o plano-D34; `docs/FONTE-DE-DADOS-CADASTROS.md:7-12`). O Loggi guarda só os dados de API da transportadora (cotação, rastreio), ligados ao cadastro do Singu (V3-C-04).
- Peso e caixa do produto → Promo Gifts V4 (dossiê §2).
- Mensagem a cliente e transportadora → Zapp Web V2 (dossiê §2, LO-08).
- O Loggi só usa API oficial e documentada da transportadora, ou autorização escrita. Endereço interno do portal descoberto não é usado sem autorização por escrito (risco jurídico). Sem API para coleta, comprovante ou fatura: o Loggi abre tarefa para a Logística e manda e-mail à filial. (fonte: `BRASPRESS - MCP - V2/docs/braspress-endpoints-inventario.md:4-22,151` — COB-C5 C5-LG-08)

**Quem usa:** analista e coordenador de Logística, Expedição, Financeiro (conciliação de frete), Gestão (painéis), Admin TI. No banco só existem os papéis `admin` e `user`. Hoje: 7 contas, nenhuma com 2FA (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://loggi-flow-v2.vercel.app` (Vercel `loggi-flow-v2`; merge na main = deploy) |
| Repositório | `adm01-debug/Loggi_Flow_V2` (público), main `371dc216` de 06/12/2026 |
| Supabase | `jvfhclubfpxrtrrazrgr` (oficial); `hgicfqjayrjurivtygqf` antigo, só referência |
| Departamento dono | Logística + Expedição |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Painéis (Dashboard, Analytics, Executivo, SLA, OTIF, Calendário) | KPIs de coleta e entrega; sem dado, o dashboard mostra números inventados ("92% no prazo") | [PARCIAL] (dossiê §3.1) |
| Coletas Compras | Cadastro manual da coleta no fornecedor, conferência de quantidade/peso e comprovante | [CONSTRUÍDO, SEM TESTE] no código, entrada manual (dossiê §3.1) |
| Cotação e Despacho / Kanban de Entregas | Quadro Pronto despacho → Cotação → NF emitida → Despachado; banco bloqueia despacho sem NF | [CONSTRUÍDO] / Kanban [PARCIAL]: arrastar para "NF emitida" é recusado pelo banco (dossiê §3.1) |
| Envios Clientes | Cadastro da entrega (`ENT-<ano>-<seq>`) e botão "avisar cliente por WhatsApp" | [CONSTRUÍDO, SEM TESTE] no código (dossiê §3.1) |
| Cotação de frete (Frete, Multi-Canal "Nexus Blast", Dashboard) | Cota em tabela local + Rodonaves, Melhor Envio e Lalamove; demais por WhatsApp/e-mail | [PARCIAL]: "Selecionar" não volta para a entrega; e-mail não envia; Lalamove com coordenada 0,0 (dossiê §3.1). Jamef (em homologação), Braspress e Total Express já cotam no n8n (fluxo "Cotação Automatica LOG", frete final P35); falta o Loggi herdar (V6-C-04, C-07) |
| Rodonaves RTE | Rastreio, comprovante, cotação, coleta (criar/agendar/cancelar) | [PARCIAL]: várias rotas respondem 403; cotação quebrada (dossiê §6.1) |
| Melhor Envio | Cotação, compra de frete, etiqueta, rastreio, saldo | [CONSTRUÍDO] na rotina do servidor (dossiê §6.1) |
| Rastreio (Central, Motorista, Mapa, página pública `/rastrear`) | Acompanhamento unificado e consulta do cliente por código/NF | `/rastrear` [CONSTRUÍDO, SEM TESTE]; link "Partilha Segura" quebrado; previsão de atraso nunca roda [PARCIAL] (dossiê §3.1) |
| Ocorrências / Logística reversa | Avaria, extravio, devolução com estorno | [CONSTRUÍDO] / [PARCIAL]: qualquer usuário aprova estorno (dossiê §3.1) |
| Gestão de BOX / Fretes internos | 16 boxes de expedição; frete próprio com motorista em texto livre | [PARCIAL] / [CONSTRUÍDO] (dossiê §3.1) |
| Financeiro do frete (Custos, Inteligência, Conciliação, Alertas) | Custo por transportadora, importação de fatura de frete | [PARCIAL]: conciliação pode pagar duas vezes (dossiê §3.1) |
| Cadastros locais (Transportadoras, Fornecedores, Clientes, Rotas) | Cadastro próprio, paralelo ao Singu | [PARCIAL]: credenciais das transportadoras legíveis por qualquer logado (dossiê §3.1) |
| Exportação de Dados | Exporta entregas, cotações e transportadoras em CSV/PDF | [CONSTRUÍDO], conflita com a regra "nenhuma informação sai do sistema" (dossiê §3.1) |
| Integração Bitrix24 (admin) | Lê SPAs e cria entregas/coletas | [PARCIAL], a desligar (decisão de 28/11) (dossiê §3.1) |
| Gamificação, Admin e segurança | Ranking/XP/loja; usuários, auditoria, lixeira, webhooks de saída | [CONSTRUÍDO]/[PARCIAL]: trocar papel de usuário sempre falha (dossiê §3.1) |
| Complemento (v1.2) (C3-F11) | BlaBlaCar: só com motorista validado (videochamada, CNH, antecedentes criminais e situação financeira, registrados no Loggi); paga 50% ao entregar a carga e 50% depois da foto da entrega. Ônibus: foto em cada etapa (embarque, chegada, retirada), gratificação a quem carrega e descarrega o bagageiro, ponta final por táxi ou motoboy local. Valor da gratificação e limite de valor de carga: decisão pendente — ver Parte 10.2. (fonte: servidor `…\Loggi Flow\01 - Ideias e Requisitos\…\Pipeline - Logística  - Cliente - BlablaCar.xlsx`, `…\Pipeline - Logística - Cliente - Ônibus.xlsx`; COB-C3 C3-F11) | — |
| Complemento (v1.2) (C3-D01) | Cada envio guarda a data-limite para reclamar na transportadora e avisa antes de vencer (Total Express: 15 dias corridos da entrega para contestar a entrega; 90 dias da última movimentação para extravio; resposta em 3 dias úteis). O ressarcimento vira crédito a receber no Finance e não se abate da fatura do frete (a Total Express trata isso como inadimplência). (fonte: servidor `…\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\Manual de Sinistros Total Express 2025.pdf`; COB-C3 C3-D01) | — |
| Complemento (v1.2) (C3-D03) | Antes de escolher o frete, o Loggi confere o que a transportadora aceita: peso e medidas por volume, valor máximo por nota, regiões atendidas e itens proibidos (ex.: Total Express não leva porcelana, louça, cristal nem líquido e limita o Standard a 30 kg; PAC/SEDEX 30 kg; Buslog não atende vários estados). Essas restrições ficam nos dados de API da transportadora no Loggi. Na homologação, conferir também situação na Receita e RNTRC ativo. (fonte: servidor `…\API - Total Express\CPS - Transporte de Mercadorias - Embarcadores 14.07 (22)_Padrão Regional (1).docx` cl. 8.2; `…\Proposta Comercial Total Express (1).pdf` item 8; `…\Melhor Envio - Api\MELHOR_ENVIO_REFERENCIA_TECNICA_DEFINITIVA.md` §2; `…\Rodonaves - Api\Levantamento - Terceirizados\files1\RELATORIO_EXECUTIVO_v2.md`; COB-C3 C3-D03) | — |
| Complemento (v1.2) (C3-D09) | O Melhor Envio desconta de saldo pré-pago (alerta de saldo baixo em R$ 200; recarga por boleto ou PIX); cancelar a etiqueta devolve o valor ao saldo; o carrinho expira em 14 dias e o link da etiqueta em 30 min. A Logística pede a recarga ao Finance como pedido de pagamento; o Finance concilia o extrato da carteira contra as etiquetas. (fonte: servidor `…\Loggi Flow\03 - APIs e Integrações\Melhor Envio - Api\MELHOR_ENVIO_REFERENCIA_TECNICA_DEFINITIVA.md` §5–§8; COB-C3 C3-D09) | — |
| Validação da transportadora antes da 1ª contratação | Receita, Escavador, consulta financeira (contrato único do Finance, plano-D33), Street View, comentários do Google, Reclame Aqui e visita de motoboy → "Validada" ou "Risco de fraude"; o Loggi não deixa contratar quem não está validado; a nota de desempenho vem depois, com o uso. O cadastro da transportadora é do Singu (DD-36) (fonte: ~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-execucao-E06.md:1767 · COB-C5 C5-E2-02) | [A CONSTRUIR] (plano LO-17) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Champions V2.1 | `pedido.formalizado` | evento (planejado) | [A CONSTRUIR] | dossiê §6.3 (LO-01) |
| Sai | Promo Champions V2.1 | status da entrega, `pedido.entregue` + comprovante | evento (planejado) | [A CONSTRUIR] | dossiê §6.3 (LO-20/21) |
| Entra | Estoki V2 | `romaneio.pronto` | evento (planejado) | [A CONSTRUIR] | dossiê §6.3 (LO-03) |
| Sai | Estoki V2 | `coleta.realizada` | evento (planejado) | [A CONSTRUIR] | dossiê §6.3 (LO-15) |
| Entra | Promo Gifts V4 | pedido de cotação `POST /freight-quote` | rotina no servidor (edge function) | [A CONSTRUIR]: contrato escrito só no Gifts; nenhum lado chama nem recebe | dossiê §3.2, §6.3; Gifts §6 |
| Sai | Promo Finance V2 | pedido de NF; pedido de pagamento de frete | evento (planejado) | [A CONSTRUIR] | dossiê §6.3 (LO-12/24) |
| Sai | Lalamove V2 | `corrida.solicitada` | evento (planejado) | [A CONSTRUIR]; hoje o Loggi chama a API da Lalamove direto, por integração própria (`lalamove-api`, `lalamove-tracking`, `lalamove-webhook`), duplicando o Lalamove V2 | dossiê §6.3 (plano-D2, decidido pelo dono em 25–26/11 — V5-01); V2-OP-15 |
| Entra/Sai | Singu V2 | espelho de clientes/fornecedores/transportadoras por CNPJ | rotina (planejada) | [A CONSTRUIR] | dossiê §6.3 |
| Entra/Sai | Jamef (homologação), Braspress, Total Express | cotação do frete final (P35) | hoje no n8n, fluxo "Cotação Automatica LOG" | [A CONSTRUIR] no Loggi; já cota no n8n, falta o Loggi herdar | V6-C-04, C-07 |
| Entra/Sai | Rodonaves, Melhor Envio, Lalamove (API) | cotação, coleta, etiqueta, rastreio | rotinas no servidor + webhooks | [PARCIAL] / Melhor Envio [CONSTRUÍDO] | dossiê §6.1 |
| Sai | Cliente final | WhatsApp de status da entrega | Evolution direta (instância `PRINCIPAL`) | [PARCIAL] | dossiê §6.4; Zapp §6.4; `evolution-whatsapp/index.ts:70` (V4-09) |
| Sai | Clientes cadastrados | webhook de status | gatilho no banco → `webhook-status` | [CONSTRUÍDO, SEM TESTE] no código | dossiê §3.1 |
| Entra/Sai | Bitrix24 | SPAs 1186, 1234, 1050 | `bitrix24-integration` | [PARCIAL] → desligar | dossiê §6.3 |
| Entra | Lalamove V2 | resultado da validação do motorista terceirizado (aprovado ou reprovado) | meio não definido no plano | [A CONSTRUIR] (LO-18, LA-05) | …/claude-planos-execucao-E07.md:625 · COB-C5 C5-E2-02 |

**Situação real hoje:**
- Em implantação (retrato do banco em 05/12/2026, só como contexto): `entregas`, `coletas`, `clientes`, `fornecedores`, `cotacoes_frete` e `ocorrencias` ainda sem linhas; 77 coletas e 68 entregas já foram inseridas e apagadas (exercício) (dossiê aviso inicial, §3.3).
- Só 5 transportadoras cadastradas (Rodonaves, Lalamove, Total Express, Correios, Melhor Envio); Total Express e Correios marcadas "API homologada" sem integração (dossiê §3.3, §6.1).
- 940 etapas de plano no repo: 34 completas (3,6%), 155 bloqueadas (dossiê §8).
- Usuário comum (`user`) não consegue mudar nenhum status: só admin pode atualizar coletas e entregas (dossiê §4.1, §5).
- Em implantação: a operação ainda segue em planilhas, telefone e WhatsApp (dossiê §2).
- Total Express: só o serviço Expresso, até 10 kg por envio; o Standard não está contratado. Peso cobrado: o maior entre o real e o cubado (A×L×P/6000). Braspress: pedir, agendar e cancelar coleta só à mão no portal (tem reCAPTCHA); o comprovante com o nome de quem recebeu é pago. Base SSW: 1.860 transportadoras e 13.977 filiais. (fonte: `~/Acervo-IA/memorias-claude/Adm01/projects/TOTAL EXPRESS - API/overview.md`, `api-notes.md`; `…/BRASPRESS - MCP/*`; `…/MCP - SSW TRANSPORTES/overview.md` — COB-C6 C6-D-15)
- O banco oficial (`jvfhclubfpxrtrrazrgr`) **não recebeu** a configuração real de frete: 53 faixas de `tabelas_frete`, as 5 transportadoras reais (Rodonaves, Melhor Envio, Lalamove, Correios, Total Express) e as regras (`business_rules` 7, `business_rules_config` 24), que ficaram no projeto antigo `hgicfqjayrjurivtygqf`. Recebeu no lugar dados fictícios de 26/08 (56 transportadoras, 90 clientes, 48 coletas, 45 entregas). Antes de cotar: trazer a tabela real; apagar o fictício só com ordem do dono. Se já foi recuperado: NÃO VERIFICADO. (fonte: `LOGGI FLOW V2 - MIGRATIONS/docs/auditoria_migracao_loggi_flow_v2.md:77-81`; `docs/plano_100_etapas_migracao_loggi_flow_v2.md` — COB-C5 C5-LG-01)

**Divergências entre o desenho-alvo e o código:**
- Nenhuma linha de código fala com Champions, Estoki, Singu, Finance ou Lalamove V2 (`grep` = 0) (dossiê §2).
- Cadastros próprios de clientes, fornecedores e transportadoras em vez do Singu. A DD-03 (06/12) substitui o plano-D34 ("Loggi é mestre de transportadoras"): o Singu é dono das transportadoras e o Loggi guarda só os dados de API (cotação, rastreio) ligados ao cadastro do Singu (dossiê §2; V3-C-04).
- WhatsApp direto na Evolution, sem passar pelo Zapp (`evolution-whatsapp/index.ts:70`) (dossiê §6.3; V4-09).
- Integração Lalamove própria (`lalamove-api`, `lalamove-tracking`, `lalamove-webhook`) duplicando o Lalamove V2 (dossiê §2; V2-OP-15).
- IA: 3 funções chamam a IA direto, sem o Fator X (V4-08).
- Ponte Bitrix24 ainda no código (dossiê §6.3).
- Estoki V2 tem 22 rotinas de frete/etiqueta/rastreio concorrentes (das 23 contadas, `lot-tracking` é rastreio de lote) (dossiê §2; V2 conferido).
- Defeitos que aparecem no 1º dia de uso: rotina diária inventa data de entrega; webhook genérico marca "saiu para entrega" como entregue; cotação "R$ 1.500" vira R$ 1,50 (dossiê §8).
- A auditoria do código (15/03/2026) diz que a escolha automática de transportadora pontua preço 40%, prazo 30%, desempenho 20%, cobertura 10%; a homologação do manual usa outros pesos (V5-24). São duas notas diferentes: o dono confirma os pesos da escolha por envio, e o desempenho deve vir da nota de homologação. Pesos no código atual: NÃO VERIFICADO. (fonte: servidor `…\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\AUDITORIA-PROFUNDA-LOGGI-FLOW.md`; COB-C3 C3-F22)
- O contrato da Total Express traz a contratante "Levai Logística" com o CNPJ da Brasil Marcas — conferir com o dono (ver Parte 2.1, Empresas do grupo). NÃO VERIFICADO. (fonte: Acervo-IA `projetos-claude/Adm01/TOTAL EXPRESS - API/PROJETO.md:17-19`; COB-C6 C6-A-14)

**Top lacunas para cumprir o papel:**
1. Receber o pedido do Champions e devolver status/entregue/comprovante (LO-01, LO-20/21); `entregas` e `coletas` nem têm `pedido_id` (dossiê §8).
2. Criar o lado Loggi da cotação para o Gifts (`/freight-quote`) e herdar do n8n a cotação Jamef/Braspress/Total Express (dossiê §3.2; V6-C-04).
3. Ligar eventos com Estoki (romaneio → recotação; coleta → recebimento) (dossiê §8).
4. Pedir a corrida ao Lalamove V2 em vez de chamar a Lalamove direto (plano-D2) (dossiê §8; V2-OP-15).
5. Ler cadastros do Singu e mandar mensagens pelo Zapp (dossiê §2, §6.3).
6. Corrigir permissões e os defeitos de 1º dia (operador sem poder mudar status; credenciais expostas; `rodonaves-api`/`lalamove-api` sem checar quem chama) (dossiê §8).
7. Desligar a ponte Bitrix24 (dossiê §6.3).
8. Ao cotar, filtrar as transportadoras pela cidade de destino (cobertura lida da ficha da transportadora no Singu) e sugerir a transportadora preferida do cliente (melhor prazo, menor preço) no P35. **[A CONSTRUIR]**. (fonte: `...\Time de Rio Verde\Tarefas - Abner - Tecnologia 2.xlsx`; `...\Flow - Programa de Gestão - Interligado ao Site.xlsx` · COB-C2 C2-12)
9. No Melhor Envio, cerca de 80% dos envios tiveram peso divergente, alguns com cobrança a mais. Falta: romaneio com peso e medidas conferidos na balança antes da cotação final, e fatura do frete conferida contra o romaneio. O Loggi já faz isso? NÃO VERIFICADO. (fonte: `~/Acervo-IA/memorias-claude/Adm01/projects/ANÁLISE - API - MELHOR ENVIO/learnings-and-workflow.md` — COB-C6 C6-D-15)
10. Depois de cotar em todas, o Loggi ordena por preço e prazo e aplica alertas (`freight_selection_rules`): acima de ~30 kg, Rodonaves primeiro (só quando o CEP de destino está na malha da Rodonaves, que não tem unidade no Nordeste nem em AC, AM, AP e RR — ver P35, C9-B-09 (C9, v1.6)); até 5 kg para capital, J&T; urgência < 48 h, aéreo/SEDEX; Norte (AC, AM, RO), Azul Cargo; NF > R$ 3.000, conferir o seguro. Conferir peso e cubagem da fatura contra o peso real do romaneio; diferença vira ocorrência. A variável do n8n "frete grátis acima de R$ 299" nunca foi decidida pelo dono e não deve ser herdada. (fonte: `FRENET/docs/MCP_LOGISTICA_CENARIOS_COMPLETOS.md:136-145`; `MCP_LOGISTICA_10_DE_10.md:162-179`; `FRENET/learnings.md:11-14`; `N8N - MCP/docs/SISTEMA-VARIAVEIS-FINAL-v2.md:61-67` — COB-C5 C5-LG-05, C5-ME-20)
11. Metas propostas (a confirmar pelo dono), **configuráveis no Loggi e não fixas no código**: entrega no prazo ≥ 94–95%; divergência de peso cobrado ≤ 5%; frete mais barato em ≥ 85% dos pedidos. Referência real: mar/2026, Rodonaves levou 124 fretes da Promo, 94,4% entregues, 1 extravio. (fonte: `FRENET/docs/MCP_LOGISTICA_10_DE_10.md:200-210`; `MCP_LOGISTICA_RELATORIO_TESTES.md:101-125`; `BRASPRESS - MCP - V2/docs/braspress-mcp-v2-analise-roadmap.md:633` — COB-C5 C5-LG-06)
12. **Homologação de transportadora com nota de 0 a 100:** pontualidade 30%, conservação da carga 25%, preço 20%, cobertura 15%, rastreamento 10%; homologa a Logística; 5 faixas (Excelente a Crítico); aviso quando a nota cai ou a homologação vai vencer. O cadastro da transportadora continua no Singu (DD-03). [PARCIAL] — **correção v1.3 (K4-09):** homologação, avaliação e nota de transportadora já existem no **Singu** (`Singu_V2/supabase/migrations/20260330121322_create_carrier_homologations.sql`, `…121336_create_carrier_evaluations.sql`, `…121348_create_carrier_scores.sql`, `…121520_create_fn_recalcular_carrier_score.sql`), sem uso; ligar ao Loggi em vez de construir. (fonte: `SCORE - FORNECEDOR/overview.md:22-23,29-32` — COB-C5 C5-ME-15)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Loggi Flow V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e calendário (DD-88), com o componente `promo-tarefas`:** quadro(s) Logística (Lalamove por dentro). Regras gatilho → tarefa que caem aqui: nº 14, 20, 27, 28, 29 (anexo de tarefas §3). Estado: componente extraído (promo-tarefas PRs #1 a #4 — módulo, migration-modelo, kit de eventos e vendor-sync —, mescladas em 06/12); adoção neste sistema **[A CONSTRUIR]**.
- **Robôs por etapa (anexo de automação §3.7, Loggi Flow V2 — quadro "Logística" (com Lalamove V2 por dentro)):** 8 linhas de robô (2 [A CONSTRUIR], 4 [PARCIAL], 2 [CONSTRUÍDO]); os robôs rodam no motor único do `promo-tarefas` (RB-218/RB-222), com as travas na função que executa.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: admin, user; Função de checagem no banco: `has_role`, `has_permission`; Confere se está ativo: não; Recorte: **autenticado vê tudo**; Guarda na tela: `ProtectedRoute`, `PermissionGate`; Permissões finas: `permissions(code, module)` (leitura aberta); Auditoria: particionada + gatilho; Papel no cadastro: user. Riscos: R12 (§5).
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 20 como herdeiro principal (16 ativos, 2 desligados, 2 arquivados) e 14 como herdeiro secundário ou canal. Ativos: 10 · Acompanhar-Entrega-Rodonaves [PARCIAL]; 20 · 🚨 Alertas - Entregas Paradas → Bitrix24 [A CONSTRUIR]; 40 · Atualiza Tracking Painel [PARCIAL]; 79 · Buscar Transportadoras \| COTAÇÃO TRANSPORTE [PARCIAL]; 80 · Buscar Transportadoras \| Planejamento LOG [PARCIAL]; 113 · Cotação Automatica LOG [PARCIAL]; 126 · Criar SPAs por Transportadoras [PARCIAL]; 146 · ✅ Entrega Confirmada → Bitrix24 [PARCIAL]; 150 · Enviar Dados de Entrega - Pos Vendas [PARCIAL]; 153 · Enviar Mensagem Cotação LOG [PARCIAL]; 157 · Enviar Mensagem Planejamento LOG [PARCIAL]; 216 · Painel Cotação Sync [PARCIAL]; 230 · Ranking de Transportadoras [PARCIAL]; 241 · ⚠️ Risco de Atraso → Bitrix24 [PARCIAL]; 282 · Tracking Painel - 30 Minutos [PARCIAL]; 283 · Transportadora Pre Selecionada [PARCIAL]. Desligados/arquivados (pos): 42, 114, 127, 205.
- **Cartões RB-nnn (19; 15 com DDL):** por onda Onda 4: 11, Onda 5: 6, Onda 7: 1, Onda 8: 1. RB-225 (P, v1.3: modal sugerido pelo fornecedor da compra); RB-084 (G); RB-085 (G); RB-086 (M); RB-087 (M); RB-088 (M); RB-089 (M); RB-091 (G); RB-092 (M); RB-093 (M); RB-122 (M); RB-128 (P); RB-134 (M); RB-135 (G); RB-136 (M); RB-137 (M); RB-139 (P); RB-171 (P); RB-203 (P).
- **Falhas e lacunas que citam o sistema:** FA-01, FA-02, FA-04, FA-12, FA-13, FA-16, FA-21, FA-26, FA-30, FA-51 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Só Rodonaves e Melhor Envio no código; o n8n cota 13 transportadoras (`Painel Cotação Sync`) → RB-085 [PARCIAL].
  - Transportadora nasce `homologada DEFAULT TRUE` (DIV-D04) **[DEFEITO]**; homologação já existe no Singu (K4-09).
  - Integração nova com o Bitrix em 06/12 (`cb8dc2503`, FA-21).


---

### Lalamove V2

**Dossiê completo:** [sistemas/Lalamove_V2.md](../sistemas/Lalamove_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12). Executa corridas urbanas rápidas (moto, carro, Fiorino, van, caminhão) pela API da Lalamove: cota, cria o pedido, acompanha o motorista, avalia o risco do motorista, recebe fotos de coleta e entrega e trata exceções. Pela decisão plano-D2 (decidida pelo dono em 25–26/11: o Loggi decide e cota, o Lalamove executa — V5-01), só executa a corrida que o Loggi Flow V2 pedir; também é o cadastro mestre de motoristas (plano-D34) (dossiê §2).

**O que ele NÃO faz (fronteiras):**
- Escolher o meio de transporte e cotar entre transportadoras → Loggi Flow V2 (dossiê §2).
- Recebimento físico, conferência, triagem e estoque → Estoki V2 (dossiê §2).
- Decidir se a coleta é interna ou externa → Promo Supply V2 (SU-29) (dossiê §2).
- Pedido de venda e pós-venda → Promo Champions V2.1 (dossiê §2).
- WhatsApp → Zapp Web V2 (só pede envios por ele) (dossiê §2).
- Frete por transportadora (Rodonaves, Braspress…) → Loggi Flow V2 (dossiê §2).

**Quem usa:** analista/assistente de Logística (operator: cria e acompanha corridas), coordenador de Logística (manager: aprovações, integrações, regras de risco), TI (admin). A Expedição usa o resultado (motorista, placa, fotos). Cargos nominais NÃO VERIFICADO (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://lalamove-v2.vercel.app` (Vercel `lalamove-v2`) |
| Repositório | `adm01-debug/Lalamove_V2`, main `182063e1` de 06/12/2026; AGENTS diz privado, auditoria de 05/12 diz **público** |
| Supabase | `iecgydonctmabiijadsf`; lê também o banco externo `doufsxqlfjyuvxuezpln` (dono NÃO VERIFICADO) |
| Departamento dono | Logística (LEIA-ME do servidor diz "a preencher") |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Novo pedido | Cota, revalida o preço e cria a corrida (paga) com coleta e uma entrega | [CONSTRUÍDO] exercitado: 50 pedidos, 8 concluídos; só 2 paradas na tela (dossiê §3.2, §3.4; V2 conferido) |
| Pedidos | Lista, busca por ID, importa CSV, cancelar, trocar motorista, taxa de urgência, avaliar motorista | [CONSTRUÍDO, SEM TESTE] em código (dossiê §3.1) |
| Motoristas e aprovações | Score de risco, bloqueio automático, fila de aprovação do gestor | [CONSTRUÍDO, SEM TESTE] em código (dossiê §3.6) |
| Rastreio e alertas ("Guardian") | Mapa ao vivo, motorista parado, desvio, atraso, escalonamento | [CONSTRUÍDO] exercitado: 1.497 alertas gerados; o envio está desligado nas configurações de alerta (dossiê §3.7) |
| Comprovantes (POP/POD) | Fotos de coleta e entrega por webhook | [CONSTRUÍDO, SEM TESTE] — ainda sem foto recebida (`lalamove_stops` vazia) (dossiê §3.8) |
| Operações UAPI (portal corporativo) | Carteira, extrato, histórico, cupons, frota | [CONSTRUÍDO, SEM TESTE] — nenhuma sessão aberta ainda (dossiê §3.5) |
| Analytics e relatórios | Métricas, SLA, mapa de calor, relatórios | [CONSTRUÍDO, SEM TESTE] em código; relatório avançado lê colunas nunca gravadas [PARCIAL] (dossiê §3.1) |
| Mensageria | Avisos ao motorista, fornecedor e contato de entrega | [PARCIAL]: sem segredos em produção (dossiê §6.2) |
| Integrações (Bitrix24, Base CRM, configurações) | Liga deals do Bitrix; consulta fornecedores no banco externo | [PARCIAL] (dossiê §3.1) |
| Sistema e segurança | Fila de jobs, cotas, MFA em 17 rotas, bloqueio de IP/país | [CONSTRUÍDO] (dossiê §3.1) |
| Complemento (v1.2) (C3-D05) | Cada corrida tem 1 coleta e até 15 entregas. Recusada por 2 motoristas seguidos = "rejeitada"; ninguém aceitou = "expirada"; canceladas, rejeitadas e expiradas vão para um único quadro "Pedidos declinados", com o motivo no cartão. Troca de motorista só 15 min depois da designação e com motivo padrão (atrasado/parado, pediu para cancelar, não responde, falta de educação). Toda corrida é criada com comprovante de entrega por foto ligado, e os dados do motorista (nome, placa, telefone, foto) ficam na corrida depois de encerrada. (fonte: servidor `…\Lalamove\03 - APIs e Integrações\API - Lalamove - Ajustes - Hernanne - Final.xlsx`; `…\API - Lalamove\v3_Tutorial.pdf`; COB-C3 C3-D05) | — |
| Complemento (v1.2) (C3-F14) | O Lalamove V2 envia ao remetente o nome e a foto do motorista e a lista de volumes; quem entrega o material registra o próprio nome e a foto da CNH do motorista; se o motorista não sai para a coleta no tempo esperado, alerta para trocar. Ao fim, confirmar os volumes com o destinatário. (fonte: servidor `…\Promo Supply\01 - Ideias e Requisitos\…\Pipeline - Logística Interna - Lalamove.xlsx`; COB-C3 C3-F14) | — |
| Complemento (v1.2) (C3-D09) | A Lalamove não manda fatura: desconta de saldo pré-pago. Sem saldo, a corrida não é criada (erro 402 "recarregue sua carteira"); há aviso de "saldo da carteira mudou". A Logística pede a recarga ao Finance como pedido de pagamento; o Finance concilia o extrato da carteira contra as corridas; estorno de cancelamento volta como crédito na carteira. (fonte: servidor `…\Lalamove\03 - APIs e Integrações\API - Lalamove - Ajustes - Hernanne - Final.xlsx` (aba #ERRO); COB-C3 C3-D09) | — |
| Complemento (v1.2) (C6-D-18) | Aviso de motorista chegando: avisar pelo Zapp o responsável pela coleta quando o motorista estiver perto. É o uso prioritário dos mapas (decisão do dono de 21/11; Google Maps ou Mapbox, escolhido pelo custo). **[A CONSTRUIR]**; NÃO VERIFICADO no código. (fonte: `~/Acervo-IA/memorias-claude/Adm01/projects/LALAMOVE V2 - INTEGRAÇÃO - LALAMOVE/areas/lalamove-v2.md` — COB-C6 C6-D-18) | [A CONSTRUIR] |
| Validação do motorista terceirizado | uma vez, antes da 1ª corrida: documentos → videochamada → restrições jurídicas → restrições financeiras → placa → aprovado ou reprovado; o Loggi usa o resultado (fonte: ~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-execucao-E07.md:625 · COB-C5 C5-E2-02) | [A CONSTRUIR] (plano LA-05) |
| Complemento (v1.2) (C5-LG-02) | Além das corridas urbanas, o uso real (mar/2026) é levar a carga de saída da Promo até o terminal da transportadora que não coleta na Promo (Rodonaves, Braspress, Terminal de Cargas Fernão Dias), com "ajuda do motorista" de R$ 20–25. O frete fica com duas pernas (Lalamove + transportadora): o Loggi soma as duas na cotação e registra as duas no despacho. Endereço oficial de coleta na conta: NÃO VERIFICADO. (fonte: `API - LALAMOVE/docs/lalamove_documentacao_completa.md:960-1010` — COB-C5 C5-LG-02) | NÃO VERIFICADO |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Loggi Flow V2 | `corrida.solicitada` | evento com assinatura (planejado) | [A CONSTRUIR] (LA-01) | dossiê §6.2 |
| Sai | Loggi Flow V2 e Promo Champions V2.1 | `corrida.status` | evento (planejado) | [A CONSTRUIR] (LA-06) | dossiê §6.2 |
| Sai | Estoki V2 (via Loggi) | coleta concluída → recebimento | evento (planejado) | [A CONSTRUIR] (LA-07) | dossiê §6.2 |
| Entra | Promo Supply V2 | coleta autorizada interna | evento (planejado) | [A CONSTRUIR] (SU-29) | dossiê §6.2 |
| Sai/Entra | Zapp Web V2 | avisos e respostas do motorista | canal Zapp no código | [DEFEITO] — o canal chama `{ZAPP_API_URL}/messages/send-text` (`_shared/channels/zapp.ts:289`), rota que o Zapp não tem (a `public-api` do Zapp responde 410); sem a URL configurada, cai direto na Evolution (`zapp.ts:9-11`); `zapp-callback` recusaria chamadas | dossiê §6.2; Zapp §6.3; V1-B-04; V3-C-12 |
| Sai | Motorista/fornecedor | WhatsApp | Evolution direta (instância `lalamove`), reserva do canal Zapp | [PARCIAL]: segredos de mensageria ausentes; ainda sem envio registrado | Zapp §6.4; dossiê §3.7, §6.2 |
| Sai/Entra | API Lalamove v3 | cotação, pedido, status, webhooks | rotinas no servidor | [CONSTRUÍDO, SEM TESTE] com corrida real — os 50 pedidos de 29/07 a 27/08/2026 (8 `COMPLETED`) são demonstração criada de uma vez (20 motoristas, 30 contatos, 15 incidentes, 216 eventos); nenhuma corrida real pelo V2 (`LALAMOVE V2 - MIGRATIONS - CORREÇÃO/docs/PARIDADE_DB.md:84-101`, COB-C5 C5-LG-01) | dossiê §6.1; V2 conferido |
| Entra | Banco externo `doufsxqlfjyuvxuezpln` | fornecedores e filiais | leitura direta de banco | [PARCIAL] | dossiê §6.2 |
| Sai | Bitrix24 | deals (não o SPA 1690) | `bitrix24-sync` | [PARCIAL], sem credenciais | dossiê §6.2 |

**Situação real hoje:**
- Exercitado: 50 pedidos de 29/07 a 27/08/2026, 8 concluídos. Se eram de teste está NÃO VERIFICADO: a tabela não tem marca de teste (dossiê resumo, §6.1; V2 conferido).
- Webhook recebeu 1 evento válido, 214 sem assinatura e 223 com assinatura inválida; causa NÃO VERIFICADA (dossiê §4.7, §8).
- 1.497 alertas gerados; o envio está desligado nas configurações de alerta (dossiê §3.1, §3.7).
- Em implantação: as corridas são pedidas **direto no portal/app da Lalamove**, pela conta corporativa; a SPA 1690 do Bitrix + 8 fluxos n8n de março/2026 (7 sem autenticação) receberam no máximo ~11% das corridas de 23/09/2025 a 06/03/2026 (correção C9-B-13 (C9, v1.6)) (dossiê resumo, §6.2).
- Credenciais vazadas no histórico do repo público; rotação NÃO VERIFICADA (dossiê §1, §8).

**Divergências entre o desenho-alvo e o código:**
- O Loggi Flow V2 tem integração Lalamove própria; as duas não se falam (dossiê §8; V2-OP-15).
- IA: 1 função chama a IA direto, sem o Fator X (V4-08).
- WhatsApp cai na Evolution direta porque o Zapp não tem a API de integração: o canal chama uma rota que o Zapp não tem (`zapp.ts:289`) (Zapp §6.3; V1-B-04).
- Ponte Bitrix24 sincroniza deals, não o SPA 1690 (bug B21) (dossiê §6.2); a maior parte da operação nem passa pela SPA 1690 (C9-B-13) (C9, v1.6).
- A corrida não guarda quem pediu, departamento nem centro de custo; não dá para ratear custo por pedido (dossiê §3.2, §8).
- Regra "quando usar Lalamove × transportadora" não existe (pergunta Q59 aberta) (dossiê §7).
- Custo real de uma corrida = cotação + taxa de urgência/prioridade + tempo de espera + ajuda na carga/descarga + taxa de cancelamento (depois do aceite) + pedágio e estacionamento pagos ao motorista. Quando há ajuste depois do aceite, a Lalamove cancela a corrida e cria outra, clonada, com novo número; o Lalamove V2 liga as duas pelo evento de substituição para não contar duas corridas. Valor pago ao motorista fora do aplicativo é registrado na corrida, com pedido e centro de custo. (fonte: servidor `…\API - Lalamove\v3_Webhook_v1.4.pdf` ("Cancel-and-Clone"); `…\Order-Report_en_783514191_2025-09-27_2025-09-27.xlsx`; `…\Loggi Flow\Logística\Resíduos a Processar 2025\order_receipt_3328678049603551953.pdf`; COB-C3 C3-D06)

**Top lacunas para cumprir o papel:**
1. Receber `corrida.solicitada` do Loggi e devolver status ao Loggi e ao Champions (LA-01, LA-06) (dossiê §8).
2. Ligar a operação de corridas no sistema: credenciais e webhook com assinatura válida (dossiê §8).
3. Enviar avisos pelo Zapp (depende da API do lado do Zapp) (dossiê §6.2).
4. Registrar solicitante, pedido e centro de custo em cada corrida (dossiê §8).
5. Desligar `bitrix24-sync` e os fluxos n8n (LA-10) depois da migração (dossiê §8).
6. Decidir a regra de uso (região, valor máximo sem aprovação — Q59) (dossiê §7).
7. Conferir e completar as regras de corrida do plano: cancelar só até 5 min; trocar motorista só com motivo; cotação vencida volta o cartão à preparação; motorista com menos de 70 corridas precisa de aprovação. O que o código já cobre: NÃO VERIFICADO (V5-46).
8. Desde 23/11/2026, a retirada na XBZ (Cambuci) por Lalamove, motoboy ou transportadora exige o motorista cadastrado como portador no portal da XBZ antes da chegada (nome, RG, CPF e placa; 1 portador ativo por cliente — cadastrar outro revoga o anterior). O Lalamove V2 precisa entregar os dados do motorista ao Supply assim que a corrida é aceita, para o cadastro na XBZ; sem isso a coleta volta vazia. RG e CPF do motorista não ficam guardados fora da XBZ. (fonte: servidor `…\Xbz - Api\XBZ_API_NOVIDADES_E_MELHORIAS_2026-11.md` §3.6; COB-C3 C3-C06)
9. A Lalamove desliga o endereço de aviso de status depois de 10 tentativas sem resposta em 24 h; depois disso nenhum status chega até alguém recadastrar o endereço no Partner Portal. O Lalamove V2 precisa: responder "200" antes de processar e conferir a assinatura; alarme para corrida ativa sem status há mais de X minutos; ordenar os avisos pela hora (chegam fora de ordem); tratar o aviso "pedido editado" (`ORDER_EDITED`). (fonte: servidor `…\API - Lalamove\v3_Webhook_v1.4.pdf` ("Receiving the webhooks"); COB-C3 C3-D08)
10. Conferir a regra "cancelar só até 5 min" (V5-46): nos documentos de API da Lalamove do servidor, os 5 minutos são a validade da cotação; o cancelamento tem janela própria da Lalamove e pode gerar taxa depois que o motorista aceita. Se a regra do dono é "cancelar só até 5 min do pedido", manter; se veio da validade da cotação, corrigir. (fonte: servidor `…\Lalamove\03 - APIs e Integrações\` (arquivos 080, 081, 083, 085 do mapa C3); COB-C3 C3-D07)
11. A conta empresa é **pré-paga** (saldo de R$ 2.574,80 em mar/2026, ~50 corridas/mês): sem saldo, a corrida não é criada. Exige foto do comprovante de entrega em toda corrida e tem seguro básico ligado. A cotação vale **5 minutos**: a aprovação (DD-13) precisa caber nesse prazo, ou o sistema recota antes de criar. Quem pede a recarga, quem paga e o saldo mínimo do aviso: decisão pendente — ver Parte 10.2. (fonte: `API - LALAMOVE/docs/lalamove_documentacao_completa.md:835,870,873,887,916`; `lalamove_api_docs.md:76,475,714-715` — COB-C5 C5-LG-03)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Lalamove V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e calendário (DD-88), com o componente `promo-tarefas`:** quadro(s) dentro do quadro Logística do Loggi. Estado: componente extraído (promo-tarefas PRs #1 a #4 — módulo, migration-modelo, kit de eventos e vendor-sync —, mescladas em 06/12); adoção neste sistema **[A CONSTRUIR]**.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: admin, manager, operator, viewer; `user_roles` com `is_active`, **`expires_at`**, `assigned_by`; Função de checagem no banco: `has_role`, `has_permission`; Confere se está ativo: **sim + prazo + só o próprio**; Recorte: papel / tudo; Guarda na tela: `PermissionGate`; Permissões finas: `permissions(module, action)`; Auditoria: `audit_log`, `auth_logs`; Papel no cadastro: nenhum (papel entra à mão); **espelho do DP** (colaboradores, cargos, departamentos) só leitura. Riscos: R12 (§5).
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 15 como herdeiro principal (9 ativos, 2 desligados, 4 arquivados). Ativos: 17 · Agrupar Pedidos Lalamove - Bitrix24 [A CONSTRUIR]; 97 · Cancelar Corrida Lalamove [CONSTRUÍDO]; 115 · Cotação Lalamove ==> Painel de Compras [CONSTRUÍDO, SEM TESTE]; 118 · Cria Cotação LOG - Lalamove [CONSTRUÍDO, SEM TESTE]; 119 · Cria Order dentro do Lalamove LOG - Lalamove [CONSTRUÍDO, SEM TESTE]; 141 · enc-motorista-lalamove [PARCIAL]; 183 · Lalamove LOG - Atualização Status Entregas [CONSTRUÍDO, SEM TESTE]; 275 · Taxa de Urgencia [CONSTRUÍDO, SEM TESTE]; 284 · Trocar Motorista [CONSTRUÍDO, SEM TESTE]. Desligados/arquivados (pos): 38, 96, 105, 121, 128, 187.
- **Cartões RB-nnn (8; 7 com DDL):** por onda Onda 4: 4, Onda 5: 1, Onda 7: 1, Onda 8: 2. RB-090 (M); RB-094 (M); RB-095 (P); RB-096 (M); RB-138 (P); RB-172 (P); RB-204 (M); RB-213 (P).
- **Falhas e lacunas que citam o sistema:** FA-06, FA-12, FA-21, FA-22, FA-24, FA-32, FA-36, FA-37, FA-50 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Corrida automática exercitada → [CONSTRUÍDO] (DIV-D11); cancelamento trata erro direito (contrário do n8n `Cancelar Corrida`, N5).
  - Ampliação do `bitrix24-sync` em 05/12 (FA-21).


---

## 4. Financeiro

### Promo Finance V2

**Dossiê completo:** [sistemas/Promo_Finance_V2.md](../sistemas/Promo_Finance_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12). Analisa o crédito do cliente na 1ª venda, emite boleto e NF, cobra atrasados, é o único que paga fornecedor (plano-D1, decidido pelo dono em 25/11: o Finance paga, o Supply só pede; V5-01), cuida de contas a pagar e a receber, conciliação, fluxo de caixa, DRE e centro de custo, e paga a comissão apurada pelo Champions (plano-D10) (dossiê §2). Pela regra de 06/12, recebe do Promo Champions V2.1 e devolve status a ele.
- **Pagamento a fornecedor (DD-43, 06/12):** o Finance paga, o Supply pede. Fabricado 50/50: sinal de até 50% e saldo só depois da triagem aprovada (RN-21); saldo retido com ocorrência de fornecedor aberta (RN-34); importadoras pela condição delas. **Sem teto de valor** (o teto de R$ 3.000 do plano FI-07 está revogado). **Quem autoriza:** até R$ 5.000 o analista financeiro; acima, só a coordenadora financeira. **PIX só na chave cadastrada e validada no Singu** (titular = CNPJ do fornecedor; troca = 24 h de espera + videochamada gravada, guardada na ficha do fornecedor e ligada ao pagamento). Depois de pagar, o Finance manda o comprovante ao **Supply** no evento `pagamento.pago`; **quem envia o comprovante ao fornecedor é o Compras, pelo Zapp** (dono, 06/12; o plano FI-15 "Finance envia" foi revogado). Regras completas: `fontes/REGRAS-PAGAMENTO-FORNECEDOR.md`.
- **Avisos automáticos (DD-42):** o Finance gera e o Zapp entrega: contas a pagar e a receber da semana, toda segunda às 07h; boleto 1 dia antes, no dia e em atraso, ao cliente e ao vendedor da carteira; relatório semanal "entregue sem faturamento".

**O que ele NÃO faz (fronteiras):**
- Dono do pedido → Promo Champions V2.1 (dossiê §2).
- Cotação e ordem de compra → Promo Supply V2 (dossiê §2).
- Frete → Loggi Flow V2 / Lalamove V2 (dossiê §2).
- Estoque → Estoki V2 (dossiê §2).
- Folha → Departamento Pessoal V3 (dossiê §2).

**Quem usa:** Departamento Financeiro e Controladoria; papéis `admin`, `financeiro`, `operacional`, `visualizador`, `contador` (contador externo por token) (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://app.promo-finance.com` (Vercel `promo-finance-v2`) |
| Repositório | `adm01-debug/Promo_Finance_V2`, main `1a48b2d38` de 04/12/2026 |
| Supabase | `bwwbeyolnnzppeuhgkcd` |
| Departamento dono | Financeiro e Controladoria |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Análise de crédito 1ª venda | Recebe pedido do Champions, mostra alertas do CNPJá, decide limite e parcelas, devolve a decisão | Recebimento [CONSTRUÍDO] — exercitado em teste: 160 pedidos de análise de teste de 01 a 06/12 (66 com marca E2E, os outros sem cliente). Decisão e devolução ao Champions [CONSTRUÍDO, SEM TESTE]: nenhuma análise decidida nem devolvida até 06/12 (`credito-analise/index.ts:32-33`) (V2-OP-01) |
| Contas a receber | Cadastro, baixa (inclusive automática pelo extrato), etapa de cobrança | [PARCIAL]: falta nascer do pedido do Champions (FI-21; em andamento nas PRs Champions #1079 + Finance #750/#776, ver Entradas) (dossiê §3.2) |
| Boleto / PIX (Asaas) | Emissão e 30 ações via Asaas. **PIX a fornecedor (DD-43):** só na chave validada do Singu | PIX a fornecedor: [A CONSTRUIR] — a transferência (`transferir_pix`) aceita qualquer chave digitada, não compara com o cadastro do fornecedor, não confere titular/CNPJ nem espera 24 h após troca; só tem trava de duplicidade (`supabase/functions/asaas-proxy/index.ts:732-800`). Boleto/PIX: [CONSTRUÍDO, SEM TESTE]: código aponta para a API de **produção** do Asaas (`https://api.asaas.com/v3`, `asaas-proxy/index.ts:44`), atrás do interruptor `INTEGRACOES_DESATIVADAS` e da chave `ASAAS_API_KEY` (`:166-171`); nunca configurado (0 configurações, 0 cobranças). Não é "sandbox". Ligar exige a chave do dono e um teste com 1 boleto real (V2-OP-06) |
| NF-e de saída | Telas de emissão | **Desligada** no Finance V2: a tela mostra "Emissão indisponível" (`NovaNFeForm.tsx:219,477`). O simulador antigo (`Math.random`, `src/lib/sefaz-simulator/handlers.ts:28-29`) ficou no código sem tela que o chame — remover. A NF real sai do Painel Financeiro da VPS (n8n + Bling; ficha na seção 9) (V2-OP-05) |
| NF-e de entrada (SEFAZ) | Puxa notas recebidas e manifesta | [PARCIAL]: sem certificado cadastrado (dossiê §3.2) |
| Cobrança (régua) | Régua diária por WhatsApp e e-mail, acordos, protesto | [PARCIAL]: rotina diária pronta (agendada às 09:00, `supabase/migrations/20260822115000_agendar_regua_cobranca.sql`); o WhatsApp sai pela função própria `whatsapp-ia-proativo`, não pelo Zapp (`executar-regua-cobranca/index.ts:253-262`; 0 referências ao Zapp no código), contra a DD-42; a auditoria de 17/11 achou escrita em colunas que não existem no banco (correção NÃO VERIFICADA) (dossiê §3.2, §3.4) |
| Contas a pagar + alçada | Cadastro, recorrentes, vencidas; aprovação obrigatória acima de R$ 5.000. **Regra do dono (DD-43):** até R$ 5.000 aprova o analista financeiro; acima, só a coordenadora financeira; sem teto de valor | Contas a pagar [PARCIAL] (dossiê §3.2). Alçada para a DD-43: [PARCIAL] — a faixa de R$ 5 mil existe e bloqueia autoaprovação (`supabase/migrations/20261130150000_fecha_autoaprovacao_solicitacoes_aprovacao.sql:201-278`); se a faixa acima de R$ 5 mil está amarrada só à coordenadora financeira: NÃO VERIFICADO. Alçada [CONSTRUÍDO]: 3 faixas ativas (a partir de R$ 5 mil, R$ 50 mil e R$ 999.999), todas com 1 aprovador que não pode ser quem lançou; exercitada: 10 pedidos de aprovação (2 aprovados, 2 rejeitados, 6 pendentes) (V2-OP-07; migration `20261130150000_fecha_autoaprovacao_solicitacoes_aprovacao.sql:206-237`) |
| Conciliação bancária | Importa OFX, sugestões por IA, Open Finance em sandbox | [PARCIAL] (dossiê §3.2) |
| DRE, balanço, centro de custo, fluxo de caixa | Demonstrativos por competência, 8 centros de custo | [PARCIAL] (dossiê §3.2) |
| Compras (módulo próprio) | Pedidos de compra com aprovação | [PARCIAL], concorre com o Supply (dossiê §3.2, §8.2) |
| Tributário / Reforma / SPED (Tributus) | ~40 telas: simulação de regime, ICMS-ST, SPED, DARF | [PARCIAL] (dossiê §3.2; ver ficha Tributus) |
| Comissão de vendedor | — | [A CONSTRUIR] (plano-D10) (dossiê §3.2) |
| Avisos financeiros automáticos (DD-42) | Contas da semana (segunda 07h), boleto D-1/no dia/em atraso a cliente e vendedor, relatório semanal "entregue sem faturamento", entregues pelo Zapp | [PARCIAL] — só a régua de boleto existe (linha "Cobrança"), fora do Zapp; aviso ao vendedor: NÃO VERIFICADO. Contas da semana e "entregue sem faturamento": [A CONSTRUIR] (o `gerar-resumo-executivo-semanal` é outro relatório) |
| Administração (SSO, SCIM, auditoria, IA, saúde) | Acesso corporativo, copilotos, observabilidade | [PARCIAL]/[CONSTRUÍDO] por tela (dossiê §3.1, §3.3) |
| Complemento (v1.2) (F11) | O agente de IA do centro de custos (ver ficha do Fator X) classifica os extratos pela lista fechada do Finance. (fonte: ver linha F11 no Fator X · COB-C4 F11) | — |
| Patrimônio, suprimentos internos e assinaturas (RN-32) | todo bem nasce de uma compra (solicitação → ordem no Supply → conta a pagar marcada "é bem" → NF → "aguardando ativação" → quem recebe ativa, com etiqueta QR, local e responsável); termo de responsabilidade para notebook, celular, chip e ferramenta; depreciação mensal para bem de R$ 1.200 ou mais e vida útil acima de 1 ano (taxas padrão: máquinas, móveis e instalações 10% ao ano; computadores, veículos e software 20%, até o contador confirmar); transferência e baixa com motivo e alçada; inventário anual e rotativo mensal pelo celular; alerta de garantia e seguro 30 dias antes e de assinaturas 30 e 7 dias antes; suprimento abaixo do mínimo pede reposição ao Supply; painel "substituir ou manter" por bem (fonte: ~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-19-Patrimonio_Finance_V2.md:34-53, :152; …/claude-planos-execucao-E02.md:3978-5020 · COB-C5 C5-PL-04, C5-E1-24) | [A CONSTRUIR] (plano 19, PA-RN-01..20; parâmetros = propostas plano-D43..D48) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Champions V2.1 | `credito.solicitado` | outbox do Champions → rotina `credito-solicitacao` (assinada) | [CONSTRUÍDO] — exercitado em teste: 160 pedidos de análise de teste (01–06/12) | dossiê §6; Champions §6.2; V2-OP-01 |
| Sai | Promo Champions V2.1 | `credito.decidido` (limite, parcelas) | `credito-analise` → `receive-credit-decision` | [CONSTRUÍDO, SEM TESTE] — nenhuma decisão tomada nem devolvida até 06/12 (0 `decidido_em`, 0 `callback_em`) | dossiê §6; Champions §6.2; V2-OP-01 |
| Entra | Promo Champions V2.1 | `pedido.formalizado`, `comissao.apurada` | evento (planejado) | [A CONSTRUIR] na `main`. Em andamento: Champions #1079 ("venda aprovada vai para o Promo Finance", aberta) e, no Finance, a `receber-venda-aprovada` da #750 (aberta) e a `receber-venda` da #776 (aberta) — duas funções para o mesmo evento: escolher uma antes de mesclar; a #770 foi **fechada sem merge** em 06/12/2026 20:10 UTC (`gh pr view` em 06/12): venda aprovada → `contas_receber` pela fila `sales_outbox`. O banco do Finance ainda não tem a coluna `origem` que esse código usa | dossiê §6 (FI-21, plano-D10); V2-OP-16 |
| Entra | Promo Supply V2 | `pagamento.solicitado` (um por compra, com parcelas e gatilhos; aplica a alçada da DD-43) | evento (planejado) | [A CONSTRUIR] | dossiê §6 (FI-10); Parte 7 §3 evento 16 |
| Sai | Promo Supply V2 | `pagamento.pago` **com o comprovante**; o Supply envia ao fornecedor pelo Zapp | evento (planejado) | [A CONSTRUIR] | dossiê §6 (FI-14); dono 06/12; Parte 7 §3 evento 17 |
| Entra | Singu V2 | Chave PIX validada do fornecedor e gravação da troca | `fornecedor.chave_pix.validada` / `.trocada` | [A CONSTRUIR] — DD-43 | Parte 7 §3 evento 44 |
| Sai | Zapp Web V2 | Avisos financeiros (`aviso.financeiro.*`) | evento → API do Zapp | [A CONSTRUIR] — DD-42 | Parte 7 §3 evento 45 |
| Entra | Loggi Flow V2 | pedido de NF e de pagamento de frete | evento (planejado) | [A CONSTRUIR] (lado Loggi) | Loggi §6.3 |
| Sai/Entra | Asaas | boleto, PIX, webhook | rotina no servidor (`asaas-proxy`) | [CONSTRUÍDO, SEM TESTE] (API de produção do Asaas, nunca configurada) | dossiê §6; V2-OP-06 |
| Sai/Entra | Bling v3 | NF, pedidos, contas | rotina no servidor (`bling-proxy`, `bling-webhook`) | [CONSTRUÍDO, SEM TESTE] (nunca exercitado) | dossiê §6 |
| Entra | SEFAZ | NF-e recebidas | rotina a cada 15 min | [PARCIAL] (sem certificado) | dossiê §6 |
| Sai/Entra | Bitrix24 | anomalias, tributário, SPED, perfil | 6 rotinas | [CONSTRUÍDO, SEM TESTE] (nunca exercitado; a desligar com o Bitrix24) | dossiê §3.3, §6 |
| Sai | Cliente | cobrança por WhatsApp | função própria `whatsapp-ia-proativo`, chamada pela régua | [CONSTRUÍDO, SEM TESTE] — a régua chama o envio (`executar-regua-cobranca/index.ts:253-262`, corrigido na PR #571); por qual provedor ele entrega: NÃO VERIFICADO; não passa pelo Zapp (contra a DD-42). Corrige o "o envio não aparece no código" da versão 1.1 | dossiê §3.2, §6; V4-09 |
| Sai | Fator X V2 (Lia) | respostas só de leitura: recebimentos do dia, atrasados por cliente, situação de pagamento a fornecedor, a pagar no dia, por empresa | consulta só leitura | [A CONSTRUIR] (plano FI-50) | …/claude-planos-execucao-E02.md:2761-2762 · COB-C5 C5-E1-23 |

**Situação real hoje:**
- Banco em implantação: 1 empresa, ~10 clientes, ~20 contas a pagar, ~20 a receber, 6 boletos, 5 NFs (dossiê §1). Análise de crédito: 160 pedidos de análise de teste vindos do Champions (01–06/12), nenhum decidido (V2-OP-01). A contagem antiga "~120 análises em produção" estava errada.
- O sistema financeiro que a empresa usa é outro: o Painel Financeiro da VPS (~5.256 parcelas, ~3.281 vendas, ~1.278 NFs), com n8n + Bling (dossiê §1; ficha na seção 9).
- IA: 18 funções chamam a IA direto, nenhuma pelo Fator X (contagem de 06/12, V4-08).
- 273 tabelas, 114 rotinas no servidor, 43 agendamentos ativos (dossiê §1).
- Banco desalinhado do código: 188 de 272 tabelas com colunas divergentes; 39 escritas em coluna inexistente (17/11; correção NÃO VERIFICADA) (dossiê §3.4).

**Divergências entre o desenho-alvo e o código:**
- Tabela própria de `clientes` e `fornecedores` em vez de ler do Singu (dossiê §3.1, §3.4).
- Módulo Compras próprio concorre com o Supply (dossiê §8.2).
- Alçada de pagamento em dois lugares (Finance R$ 5.000 × Supply sem regras) (dossiê §8.2). Pela decisão plano-D1 (25/11) e pela DD-43 (06/12), a alçada fica no Finance, que paga: até R$ 5.000 o analista financeiro, acima só a coordenadora financeira, sem teto; o Supply só pede (V5-01). A Matriz de Alçada do Supply (`approval_rules`) vale para a solicitação de compra, não para o pagamento.
- O PIX a fornecedor aceita qualquer chave digitada (`asaas-proxy/index.ts:732-800`), contra a DD-43 (só a chave validada no Singu).
- WhatsApp de cobrança direto na Evolution, sem Zapp (dossiê §6).
- 6 rotinas ainda escrevendo no Bitrix24 (dossiê §3.3).
- Código do simulador de NF (tela já desligada) continua no repositório: remover (V2-OP-05, V2-OP-15).
- O título a receber liga ao pedido só pelo `bitrix_deal_id` (nenhuma coluna de pedido do Champions); empresa emissora, conta bancária, centro de custo e plano de contas do título não têm dono definido na Parte 2 (V4-07, V4-11).
- Lê o CRM antigo "Gestão de Clientes" (`pgxfvjmuubtbowutlide`) (dossiê §6).
- **Divergência histórica (2024):** o Financeiro cobrava o cliente 30 dias após a entrega (45 dias para três clientes grandes). O dossiê do Visão ainda traz esses prazos (`sistemas/Visao_V2.md:621`). Vale a RN-10: boleto em 14 dias. Prazo maior para um cliente: decisão pendente — ver Parte 10.2. (fonte: `~/Acervo-IA/projetos-notebooklm/Adm01/fluxos-de-trabalho-promobrindes_8926772e/fontes/fluxos-operacionais-e-pessoal-da-promobrindes_1cf224b7.md` — COB-C6 C6-C-09)

**Top lacunas para cumprir o papel:**
1. Substituir o Painel Financeiro da VPS (onda 4 da Parte 9). Antes, absorver as regras dele (plano-D30): aprovação de pedido pelo Financeiro, alteração de valor, liquidação e prorrogação de parcela, unificação de pedidos irmãos, NF ligada a vários pedidos, NF de simples remessa ao aprovar o frete (lista no plano 16 §11.2). Na troca, migrar só os títulos em aberto (plano-D31) e manter o banco antigo como arquivo de leitura (plano-D23) (V5-08; dossiê §8.1, FI-43..53).
2. Conta a receber nascendo de `pedido.formalizado` do Champions (FI-21) — em andamento nas PRs abertas #1079 (Champions) e #750/#776 (Finance; a #770 foi fechada sem merge em 06/12); falta a coluna `origem` no banco (dossiê §8.1; V2-OP-16).
3. NF real (Bling, emissor único, evento `nf.autorizada`) e boleto real (Asaas/banco) (FI-33/35/37, FI-24) (dossiê §8.1).
4. Pagamento a fornecedor pedido pelo Supply, com aviso de volta e comprovante ao Supply, que o envia ao fornecedor pelo Zapp (FI-10..14; DD-43); alçada analista até R$ 5.000 / coordenadora acima; PIX só na chave validada do Singu (dossiê §8.1).
5. Comissão vinda do Champions (plano-D10) (dossiê §8.1).
6. Corrigir o desalinhamento do banco antes de usar cobrança e Asaas (dossiê §8.2).
7. Ler clientes do Singu e cobrar pelo Zapp (decisão de 06/12; dossiê §6).
8. Construir os avisos automáticos da DD-42 (contas da semana, boleto D-1/no dia/em atraso com vendedor, "entregue sem faturamento") e entregá-los pelo Zapp.
9. O plano de contas e os centros de custo da Promo (por polo RV/SP e por departamento) ainda precisam ser definidos no Finance, em lista fechada. Semente real: a classificação da conciliação de 2024, em 3 níveis (Custo/Despesa > Grupo > Categoria): Produção, Transporte, Embalagens, DP, Financeiro, Investimento, Operacional, Expediente, Marketing, Tributário, Retirada de sócio. Não usar o "Centro de Custos.docx" do servidor: é modelo genérico de comunicação visual. (fonte: `40 - SISTEMAS\Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\10 - Material a Processar\Centro de Custos.docx`; `40 - SISTEMAS\Promo Finance\Financeiro\…\Cópia de Conciliação Bancária - Saída - 2024.xlsx` (só a coluna de classificação) · COB-C2 C2-24; COB-C4 F10)
10. Bancos por empresa: Sicoob, Inter e Asaas nas 3 empresas; Transfeera só na Brasil Marcas. Regras do dono para integrar bancos: servidor separado e seguro, dados criptografados, revisão de segurança contratada e **só uma pessoa** (Abner, coordenador de Tecnologia) com acesso ao modo de produção e às senhas. (fonte: `40 - SISTEMAS\Promo Finance\02 - Planos e Análises\000 - Tarefas - Washington\…\000 - Automação - Bancos - Washington.xlsx` · COB-C4 F03)
11. Herdar também: o saldo "a faturar" (só NF de venda) e o saldo "a remeter" (só NF de simples remessa) andam separados; kits são controlados por tipo de nota, sem misturar; NF de remessa rejeitada é reemitida no mesmo registro; NF com número do Bling = automática, sem número = manual. (fonte: `~/Acervo-IA/memorias-claude/Adm01/projects/Emissao de Nota Simples Remessa Via painel cotacao e financeiro/schema-and-query-gotchas.md` — COB-C6 C6-D-10)
12. **Bling (3 contas, uma por empresa emissora):** cada conta precisa que o dono autorize o acesso (o código vale uma vez e por menos de 1 minuto; o receptor do Finance tem de estar no ar antes) e cadastre os webhooks à mão na "Central de Extensões" (não há como pela API). O Bling emite NF-e e **NFS-e**; o Finance precisa tratar as duas (consulta de NFS-e: no máximo ~30 dias por chamada). Até o Champions emitir pedidos, a NF de saída do Bling é a única fonte real de compras para ativar clientes no Singu (`registrar_pedido_erp`, por CNPJ). (fonte: `BLING - API/PROJETO.md` ("Critical non-obvious Bling API v3 behaviors") — COB-C5 C5-CL-10)
13. Antes de desligar o banco antigo `financeiro_promo` (`xyykivpcdbfukaongpbw`, 92 tabelas, hibernado desde mar/2026), comparar com o Finance V2 o que só existe lá: régua de cobrança, negativação e protesto, apuração tributária (DARF, retenções), Asaas. Contagem atual: NÃO VERIFICADO. (fonte: `CONTROLE DE PONTO - SUPABASE + BITRIX24/docs/DOC_LOVABLE_BANCOS_DADOS_PROMO.md:1190-1206` — COB-C5 C5-CL-06)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Promo Finance V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e calendário (DD-88), com o componente `promo-tarefas`:** quadro(s) Contas a Pagar · Contas a Receber (crédito e cobrança) · Faturamento (portão da NF). Regras gatilho → tarefa que caem aqui: nº 1, 9, 13, 24, 28, 30, 31 (anexo de tarefas §3). Estado: componente extraído (promo-tarefas PRs #1 a #4 — módulo, migration-modelo, kit de eventos e vendor-sync —, mescladas em 06/12); adoção neste sistema **[A CONSTRUIR]**.
- **Robôs por etapa (anexo de automação §3.8, Promo Finance V2):** 20 linhas de robô (15 [A CONSTRUIR], 5 [PARCIAL]); os robôs rodam no motor único do `promo-tarefas` (RB-218/RB-222), com as travas na função que executa.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: enum `app_role` (admin, financeiro, operacional, visualizador + contador, manager, operator, viewer) + papel por empresa `org_papel`; Função de checagem no banco: `has_role`, `has_any_role`, `has_permission`, `empresa_acessivel`; Confere se está ativo: `has_role` e `has_permission` **sim**; **`has_any_role` não** (K5); Recorte: por **empresa** (multiempresa); Guarda na tela: `PermissionGate`, `ProtectedRoute` (+ MFA); Permissões finas: `permissions(name, module)` + `role_permissions`; Auditoria: `audit_logs`, `user_action_audit`, auditoria cross-tenant; Papel no cadastro: **1º usuário = admin**; demais visualizador; tem **SCIM** e SSO. Riscos: R3, R14 (§5).
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 41 como herdeiro principal (22 ativos, 9 desligados, 10 arquivados) e 12 como herdeiro secundário ou canal. Ativos: 1 · [1.1] CP - Verifica se tem todas informacoes [PARCIAL]; 3 · [1] Financeiro - recebe ordem [PARCIAL]; 8 · [3] Financeiro - Gerador de comprovante [PARCIAL]; 49 · Baixa Pagamento - Comprovante [PARCIAL]; 60 · Bling OAuth — Reautorizar Conta [PARCIAL]; 66 · Bot Financeiro - Lia [PARCIAL]; 83 · CALC - Ano Consolidado [A CONSTRUIR]; 84 · calcular_parcelas_receberbd [A CONSTRUIR]; 85 · CALC - Vendas Mensais [A CONSTRUIR]; 111 · Conciliação Bancária [PARCIAL]; 137 · 📄 Emissão NF Simples Remessa → Bitrix24 [PARCIAL]; 163 · Fluxo - CNPJ - Escavador [PARCIAL]; 198 · NFe Bling [PARCIAL]; 199 · Nfe Bling - Endereço Diferente [PARCIAL]; 201 · NFe Financeiro - Reemissão [A CONSTRUIR]; 203 · Nota Fiscal | Painel Financeiro [PARCIAL]; 219 · PIX - Validacao [A CONSTRUIR]; 235 · Refresh Token Bling [CONSTRUÍDO, SEM TESTE]; 240 · Resumo Diario Executivo [A CONSTRUIR]; 270 · Sync Contas a Pagar -> pagamentos_diarios [PARCIAL]; 291 · webhook - asaas [CONSTRUÍDO, SEM TESTE]; 292 · webhook - atualizacoes [A CONSTRUIR]. Desligados/arquivados (pos): 41, 78, 101, 151, 152, 162, 164, 169, 179, 200, 204, 209, 211, 212, 233, 268, 272, 278, 289.
- **Cartões RB-nnn (28; 24 com DDL):** por onda Onda 1: 10, Onda 4: 1, Onda 5: 11, Onda 7: 4, Onda 8: 2. RB-228 (M, v1.3: ligar as telas à trava do PIX da PR #772; sem DDL próprio); RB-009 (G; PR #777 aberta); RB-010 (M); RB-011 (M); RB-012 (M); RB-016 (M); RB-017 (P); RB-018 (M); RB-022 (M); RB-024 (M); RB-123 (P); RB-130 (G); RB-131 (M); RB-132 (M); RB-133 (G); RB-141 (G); RB-142 (M); RB-143 (M); RB-144 (M); RB-145 (G); RB-146 (M); RB-147 (M); RB-169 (P); RB-180 (M); RB-188 (G); RB-189 (M); RB-205 (P); RB-211 (P).
- **Falhas e lacunas que citam o sistema:** FA-01, FA-02, FA-06, FA-07, FA-09, FA-10, FA-11, FA-12, FA-13, FA-14, FA-17, FA-23, FA-26, FA-28, FA-29, FA-32, FA-35, FA-41, FA-42, FA-47, FA-56 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - `transferir_pix` reserva a chave de idempotência no banco antes do PIX (`supabase/functions/asaas-proxy/index.ts:732-740`), mas **aceita a chave digitada** (`:732-800`) — contra DD-43 → PR #772 "PIX só na chave validada, espera de 24 h e alçada por papel" (aberta, aguarda o dono). **Papel do Finance na chave PIX (decisão de 06/12/2026):** guarda só uma **cópia de leitura** (`fornecedor_chaves_pix`, criada pela PR #772) alimentada pelos eventos `fornecedor.chave_pix.validada` / `.bloqueada` do Singu (dono, RB-015) e **só paga se a cópia estiver validada**; até o RB-015 existir, a validação é registrada no próprio Finance e migra depois para o Singu.
  - `has_any_role` não confere `is_active` (~307 usos, FA-06; R3 do anexo de acessos) **[DEFEITO]**.
  - Pontes que ainda escrevem no Bitrix: `bitrix24-sync`, `enviar-bitrix24-tributario`, `log-sped-bitrix24`, `sincronizar-anomalia-bitrix24`, `sync-profile-to-bitrix` (DIV-C11; PR #762 de 06/12 ainda espelha perfil no CRM).
  - NF e pagamento reais saem hoje do n8n + Painel Financeiro da VPS (8B.5.01).


---

### Tributus

**Dossiê completo:** [sistemas/Tributus.md](../sistemas/Tributus.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12). Planejamento e apuração tributária da empresa (não do pedido): simula Simples × Presumido × Real, recomenda regime, aponta economia legal de imposto, projeta a Reforma Tributária; no Finance ganhou apuração (ICMS-ST, PIS/COFINS, IRPJ/CSLL, DARF, SPED) (dossiê §2). **Não é sistema separado:** vive dentro do Promo Finance V2, nas rotas `/tributario/*` (dossiê aviso inicial).

**O que ele NÃO faz (fronteiras):**
- Emitir NF de venda → Financeiro/Bling (dossiê §2).
- Calcular imposto item a item no orçamento → Promo Gifts V4; NÃO VERIFICADO se o Gifts consulta este motor (dossiê §2).

**Quem usa:** Financeiro/Fiscal, o dono e o contador (dossiê §1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | dentro de `https://app.promo-finance.com`, rotas `/tributario/*` (URL do Finance, dossiê Promo Finance §1) |
| Repositório | não existe próprio; código em `adm01-debug/Promo_Finance_V2` |
| Supabase | `bwwbeyolnnzppeuhgkcd` (o do Finance) |
| Departamento dono | Financeiro / Fiscal |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Simulação e recomendação de regime | Simples, Presumido, Real e recomendação | [PARCIAL]: cálculo duplicado (navegador × servidor); rotinas `simular-*` não são chamadas pela tela (dossiê §5) |
| Apuração (ICMS-ST, IPI/ISS, PIS/COFINS, IRPJ/CSLL, DARF, retenções) | Telas de cálculo e guias | [CONSTRUÍDO, SEM TESTE] no código; uso NÃO VERIFICADO (dossiê §4) |
| SPED, PER/DCOMP, fechamento mensal | Arquivos e fechamento | [CONSTRUÍDO, SEM TESTE] no código; uso NÃO VERIFICADO (dossiê §4) |
| NF-e recebidas / SEFAZ | Notas de entrada e certificados | [CONSTRUÍDO, SEM TESTE] no código; uso NÃO VERIFICADO (dossiê §4) |
| Reforma Tributária (IBS/CBS, split payment) | Projeção 2026-2033 | [CONSTRUÍDO, SEM TESTE] no código; uso NÃO VERIFICADO (dossiê §4) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Bitrix24 | dado tributário | `enviar-bitrix24-tributario` | [CONSTRUÍDO, SEM TESTE]; o que envia: NÃO VERIFICADO | dossiê §5 |
| Entra | CNPJá | dados do CNPJ | `cnpja-lookup` | [CONSTRUÍDO, SEM TESTE] no código | dossiê §4 |

**Situação real hoje:**
- Sem repositório, sem pasta no servidor; só o módulo no Finance (dossiê §1).
- O código "10/10 completo" de abril/2026 no Claude.ai não é o do Finance; não há prova de importação (dossiê §5).

**Divergências entre o desenho-alvo e o código:**
- Ainda envia dados ao Bitrix24, que será aposentado (dossiê §5).
- Nasceu planejado para o banco do Zapp; acabou no do Finance (dossiê §3).

**Top lacunas para cumprir o papel:**
1. Uma fonte única de cálculo (hoje duplicado) (dossiê §5).
2. Desligar o envio ao Bitrix24 (dossiê §5).
3. Exercitar a apuração de ponta a ponta com um mês de teste (exercício registrado: NÃO VERIFICADO) (dossiê §4).

---

## 5. Pessoas e Gestão

### Departamento Pessoal V3

**Dossiê completo:** [sistemas/Departamento_Pessoal_V3.md](../sistemas/Departamento_Pessoal_V3.md)

**Papel (desenho-alvo do dono):** dono de colaboradores e cargos. É a fonte única de pessoas (colaborador, cargo, departamento, centro de custo, local, time) e de tudo o que é trabalhista: admissão, ponto, férias, folha, benefícios, SST (saúde e segurança do trabalho), eSocial e desligamento. Visão V2, Sentinela V2 e Task Gifts V2 devem conversar com ele. Absorveu, no papel, o People Hub V2 e o My Place V2 (dossiê §1): pela decisão plano-D26/RN-31, os dois entram no DP V3 sem perder função e só são desligados depois de 100% de paridade conferida (V5-43).

**O que ele NÃO faz (fronteiras):**
- Não é a contabilidade: calcula a folha, mas o fechamento oficial e as guias são do escritório contábil externo (dossiê §2).
- Não é o financeiro: o Promo Finance V2 recebe o total da folha digitado ou por CSV (dossiê §2; `Promo_Finance_V2/.../FolhaTab.tsx:47-61`).
- Não é o relógio de ponto legal: o registro oficial continua no AtecSoft/Henry; o DP só lê as batidas (dossiê §2).
- Não é login único (SSO) dos outros sistemas: cada sistema tem o próprio login (dossiê §6.2).
- Não é o catálogo comercial de brindes: `/promo-brindes` é só brinde interno (kit de onboarding e premiação) (dossiê §3.1).
- O colaborador usa só o DP V3 e não vê o AtecSoft. Quem bate ponto no relógio Henry bate só nele: o app e o quiosque do DP V3 não registram o ponto dessas pessoas. Só supervisor e coordenador mudam a configuração do ponto. Avisos aos colaboradores vão pelo Zapp e, sem WhatsApp, por SMS. (fonte: mesma fonte — COB-C6 C6-D-11)

**Quem usa:** papéis admin (6), rh (1), gestor (1), user/colaborador (2); supervisor e coordenador existem sem usuário (dados de 17/11, dossiê §5). Departamento que atende: Departamento Pessoal e RH.

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://departamento-pessoal-v3.vercel.app (HTTP 200 em 06/12) |
| Repositório | `adm01-debug/Departamento_Pessoal_V3` (público) |
| Supabase | `frjbfeamybqsejlvmqbl` |
| Departamento dono | Departamento Pessoal e RH (LEIA-ME do servidor, citado no dossiê People Hub §1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Painéis e indicadores | Painel do RH, painel executivo, turnover/absenteísmo/headcount | [PARCIAL] |
| Cadastro de colaboradores | Ficha com 149 campos | [PARCIAL] (16 colaboradores) |
| Estrutura da empresa | Empresas, departamentos, cargos com CBO, plano de cargos e salários, centros de custo, locais, times, organograma | [PARCIAL] (estrutura de demonstração; dossiê §3.5) |
| Recrutamento | Vagas e funil Triagem → Entrevista → Teste → Proposta → Contratado | [PARCIAL] |
| Admissão | Kanban em 10 etapas, portal público do candidato, contrato assinado por link | [PARCIAL] (8 admissões) |
| Onboarding | Trilhas de integração e kit de brindes | [PARCIAL] |
| Ponto | Registro, quiosque, importação AFDT (arquivo do relógio), espelho assinado, divergências | [PARCIAL] (1 batida, 121 registros) |
| Tempo e ausências | Banco de horas, hora extra, faltas, afastamentos, férias, escalas, feriados | [PARCIAL] (15 férias) |
| Folha e remuneração | Cálculo, fechamento, holerites, rubricas, provisões, 13º, rescisão | [PARCIAL] (4 folhas, 0 holerites; 2 motores de INSS divergentes) |
| Benefícios e despesas | VT, VA, saúde, seguro, convênios, pensões, reembolsos | [PARCIAL] |
| Governo e bancos | eSocial, FGTS Digital, DCTFWeb, guias, CNAB e PIX em lote | [PARCIAL] (simulados) |
| Desenvolvimento | Avaliação, metas/OKR, feedback 360, PDI, 9-box, treinamentos, clima | [PARCIAL] (9-box de prévia usa mock) |
| Vida funcional | Movimentações, medidas disciplinares, premiações, sindicatos | [PARCIAL] |
| Desligamento | 10 etapas, 13 status, homologação rh → financeiro → jurídico → colaborador | [PARCIAL] (2 desligamentos) |
| Documentos e compliance | Assinatura eletrônica, gerador de documentos, LGPD, canal de ética, auditoria | [PARCIAL] |
| SST | EPIs, exames, ASO, CAT, clínicas, extintores, regimento | [PARCIAL] |
| Portal do colaborador (`/portal`) | Férias, holerite, ponto, documentos, pesquisas | [PARCIAL] |
| Assistente de IA | Chat sobre RH (DeepSeek Flash) | [PARCIAL] (sem chave responde "não configurado") |
| Vida funcional — complemento (C2-05) | **Medidas disciplinares gradativas (desenho do dono):** advertência verbal → escrita → suspensão. Cada uma anexa a prova (vídeo e áudio do Visão V2 ou print do PC/celular corporativo do Sentinela V2); o colaborador dá ciência por link no DP V3, com cópia ao DP, ao coordenador e à direção. Motivos padrão: conversa paralela, uso indevido do computador, do celular corporativo e celular pessoal no expediente. Pré-condição: termo de ciência de monitoramento (com áudio) e termo do celular corporativo. Hoje: tela [PARCIAL]; recebimento da prova **[A CONSTRUIR]**. Validar com o jurídico antes de usar áudio. (fonte: `40 - SISTEMAS\Bitrix24\Projeto Bitrix 2026\000 - Gestão de Atividades - Cadastros - Modelos\Modelos - Bate Papo Interno - Bitrix.xlsx` L41–44; `sistemas/Departamento_Pessoal_V3.md:109` · COB-C2 C2-05) | [PARCIAL] |
| Pedidos do colaborador (C2-15) | Pedidos que o colaborador abre no DP V3: folga, atestado, empréstimo pessoal e pedido de desligamento, cada um com dono, prazo e resposta registrada. O Financeiro confere o acerto demissional e as guias antes de pagar. Quais o DP V3 já tem: NÃO VERIFICADO. (fonte: `40 - SISTEMAS\Bitrix24\Projeto Bitrix 2026\...\00 - Modelos - Templates - Tarefas\Modelos - Templates - Tarefas.xlsx` · COB-C2 C2-15) | NÃO VERIFICADO |
| Complemento (v1.2) (C6-D-12) | Colaborador em teletrabalho: admissão com termo aditivo (CLT art. 75-C e 62, III) e sem controle de jornada. O DP V3 não cobra batida de ponto dele. Se o código trata esse caso: NÃO VERIFICADO. (fonte: `~/Acervo-IA/memorias-claude/Adm01/projects/DANILA/labor-law-practices.md` — COB-C6 C6-D-12) | NÃO VERIFICADO |
| Complemento (v1.2) (C6-B-13) | A comissão do vendedor interno com controle de jornada entra no cálculo da hora extra (Súmula 340 do TST). O vendedor externo, sem controle de jornada, não tem hora extra. O DP V3 já calcula assim? NÃO VERIFICADO. (fonte: `~/Acervo-IA/memorias-claude/Ti01/projects/Danila/labor-and-billing-principles.md` — COB-C6 C6-B-13) | NÃO VERIFICADO |
| Complemento (v1.2) (C6-B-11 (parte de identidade e acesso)) | A senha do e-mail corporativo é criada e trocada só pelo TI. Esse e-mail é a conta Google que serve de login em todos os sistemas (plano-D36). Política de 04/11/2026. (fonte: `~/Acervo-IA/conversas/gemini-web/Ti02/2026-11/2026-11-04_nova-politica-de-seguranca-para-e-mails-corporativos_6eaaf362.md` — COB-C6 C6-B-11) | — |
| Desligamento — complemento (C5-PL-05, C5-E3-06) | Falta também: travar a rescisão até a devolução dos bens (ou o desconto combinado) e avisar todos os sistemas no ato do desligamento. (fonte: …/claude-planos-19-Patrimonio_Finance_V2.md:38; …/claude-planos-execucao-E14.md:798 · COB-C5 C5-PL-05, C5-E3-06) | — |
| Regras herdadas do RH antigo — confirmar com o dono (C5-CL-05, C5-ME-11) | Jornada padrão 44 h (8h48 por dia, seg–sex); outras: 44 h seg–sáb, 40 h, estágio 6 h/4 h, 12x36. Sábado é sempre hora extra. Tolerância de 10 min. 18 motivos de falta da CLT. Banco de horas por acordo individual, 6 meses (até 12), teto 40 h, alerta com −8 h. Venda de férias até 10 dias. Desligamento: aberto → contabilidade → homologação → concluído, um por vez. Colaborador com registro trabalhista nunca é apagado. Turnover e absenteísmo mensais. Ordem de aprovação das férias (antigo: gestor → RH → contabilidade; manual: RH → coordenador → diretor): decisão pendente — ver Parte 10.2. (fonte: `BANCO DE DADOS - TIME PROMO/docs/LOVABLE_DOC_gestao_time_promo.md:327-331,361,413-421,575-576,699-715`; `CONTROLE DE PONTO - SUPABASE + BITRIX24/overview.md:20-22` — COB-C5 C5-CL-05, C5-ME-11) | — |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Bitrix24 | Departamentos, usuários, cargos | edge function (rotina no servidor) `sincronizar-bitrix` | [CONSTRUÍDO, SEM TESTE] (nunca executado: sem configuração nem registro de execução) | §3.5-E, §6.1 |
| Entra | Relógio Henry / AtecSoft | Batidas de ponto | coletor Windows → `ingest-ponto-rep` | [PARCIAL]: 61 de 120 etapas do plano; nenhum lote recebido ainda | §6.1, §8 |
| Entra | Arquivos AFDT/ACJEF/AEJ | Batidas | upload manual (`parse-afdt`) | [PARCIAL] | §6.1 |
| Entra | Candidato | Documentos de admissão | portal público `/contratacao` | [PARCIAL] | §6.1 |
| Entra | BrasilAPI / ViaCEP | CEP e CNPJ | HTTP | [CONSTRUÍDO] | §6.1 |
| Entra | Qualquer sistema | Evento genérico | `webhook` com HMAC (assinatura de segurança) | [PARCIAL] sem emissor conhecido | §6.1 |
| Sai | Qualquer sistema assinante | `colaborador.criado` e outros eventos | `disparo-webhooks` | [PARCIAL]: falta o gatilho que chama a função e os assinantes | §6.2 |
| Sai | Sentinela V2 | Colaborador, cargo, departamento, gestor, admissão/desligamento | leitura direta do banco (view `vw_colaboradores_completo`) feita pelo Sentinela, cópia total para `colaboradores_espelho` com a chave de administrador do DP (`DP_SERVICE_KEY`) | [PARCIAL]: código desde 06/12 (PR #546; colunas corrigidas na #547); falta o agendamento | dossiê Sentinela §6; V4-03; `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41` |
| Sai | Fator X V2 | Colaborador e cargo | rotina de espelho | [A CONSTRUIR] | §2; `Fator_X_V2/AGENTS.md:122-126` |
| Sai | Promo Finance V2 | Total da folha | — (hoje digitação/CSV) | [A CONSTRUIR] | §2 |
| Sai | Colaboradores | Mensagens e holerites por WhatsApp | Evolution API direta (`whatsapp-send`, `distribuir-holerites`; envio em `_shared/outboundDelivery.ts:143`) | [CONSTRUÍDO] 32 mensagens registradas | §3.2, §6.3; V4-09 |
| Sai | Candidatos / RH | E-mails de admissão, alertas, relatórios | Resend | [PARCIAL] | §6.3 |
| Sai | Governo (eSocial, FGTS, DCTFWeb) e bancos (CNAB, PIX) | Eventos e pagamentos | edge functions | [PARCIAL] simulados | §6.3 |
| Sai | Contabilidade externa | Mensagens; layouts Domínio/Rubi | canal `/contabilidade/canal`; exportação | [PARCIAL] canal / [A CONSTRUIR] exportação | §2, §6.3 |
| De/Para\ / Dado\ / Meio\ / Status) / Sai | Relógio Henry / AtecSoft | Atestado, férias, afastamento/licença, folga/abono, admissão e desligamento lançados no DP V3 | integração de mão dupla | [A CONSTRUIR] | mesma fonte — COB-C6 C6-D-11 |
| Sai | Finance, Singu/Champions, Zapp, Fator X e TI | desligamento: o Finance lista os bens sob a guarda da pessoa (a rescisão só fecha com a devolução conferida) e os vales e empréstimos em aberto (descontados na rescisão, nunca cobrados depois por WhatsApp); a carteira é redistribuída em até 48 h (RN-19); cadências e número de WhatsApp são realocados; o agente de IA da pessoa é encerrado; acessos e assentos de software são revogados no mesmo dia; comissão pendente vai para acerto no Finance | evento `colaborador.desligado` | [A CONSTRUIR] (PA-RN-05, FI-17, CH-74, DP-07, ZA-24) | ~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-19-Patrimonio_Finance_V2.md:38; …/claude-planos-02-Promo_Finance_V2.md:41; …/claude-planos-17-Revisao_exaustiva_v4.md:43; …/claude-planos-execucao-E01.md:3803 · COB-C5 C5-PL-05, C5-E1-17 |
| Sai | Champions, Zapp, Hello | ausência temporária (férias, licença) com substituto indicado: clientes, tarefas, ramal e WhatsApp vão ao substituto e voltam sozinhos no fim; cadências já iniciadas seguem e nenhuma nova começa; a carteira não muda | evento | [A CONSTRUIR] (CH-75, DP-07, HE-01) | …/claude-planos-execucao-E01.md:3902; …/claude-planos-execucao-E14.md:798; …/claude-planos-execucao-E16.md:200 · COB-C5 C5-E1-17, C5-E3-06 |

**Situação real hoje:**
- Banco em implantação (01/12): 1 empresa real, 16 colaboradores, 1 batida, 121 registros de ponto, 4 folhas, 0 holerites. No ar; a operação real da empresa ainda não entrou (§1).
- Departamentos (11) e cargos (14) são de demonstração, criados em 27/07; Comercial aparece sob Marketing e nenhum cargo tem departamento (§3.5-B). A estrutura-alvo são os 23 departamentos da taxonomia 2026 (Parte 4); o Bitrix tem 27 hoje (V3-C-05).
- Placar de telas (16/08): 0 completas, 74 parciais, 31 sugeridas, 4 mortas (§3.1). Estado declarado "~80% pronto" (§1).
- 71 edge functions publicadas em 01/12; workflow de publicação vermelho depois disso (deploy NÃO VERIFICADO) (§3.2).
- `main` com 5 alertas de falha abertos (CI, segurança, migrations, inventário, edge functions) (§1).
- MFA quase não ativado: 9 usuários rh/admin, 1 com TOTP (§5).
- Em 25/10/2026 o dono disse que vai passar todos os vendedores de CLT para PJ ou representante comercial, todos em casa. Já foi feito? NÃO VERIFICADO. Se for feito, a comissão sai da folha e vira pagamento a PJ no Finance, e ponto e hora extra deixam de valer para eles. Decisão pendente — ver Parte 10.2. (fonte: `~/Acervo-IA/conversas/claude/Joaquim995/2026-10/2026-10-25_mudanca-de-clt-para-pj-representante_ce5b46d1.md` (só as falas do dono) — COB-C6 C6-C-15)

**Divergências entre o desenho-alvo e o código:**
- O dono quer o DP como fonte única de pessoas; não há SSO, API de leitura nem webhook com assinante (§6.2). "Nenhum sistema consome o DP" deixou de ser verdade em 06/12: o Sentinela lê o DP por espelho (`colaboradores_espelho`, PR #546), mas usando a chave de administrador do DP em vez de credencial só de leitura (V4-03).
- Identidade e acesso: cada sistema tem login e papéis próprios. O DP deve ser dono de *quem é a pessoa* e *se está ativa*; desligamento no DP deve bloquear o login em todos os sistemas — [A CONSTRUIR] (V4-12).
- A IA (5 funções, 4 delas pelo módulo comum `_shared/aiProvider`) não passa pelo Fator X (contagem de 06/12, V4-08).
- Task Gifts (`departments` própria), Sentinela (`employees` própria) e Visão (`registered_persons`) mantêm cadastros paralelos de pessoas (§6.2; dossiê Visão §2).
- O Fator X lê colaboradores de um projeto de RH antigo (`hncgwjbzdajfdztqgefe`), não do DP V3 (dossiê Fator X §6.1).
- WhatsApp sai direto pela Evolution API, sem passar pelo Zapp Web V2 (`_shared/outboundDelivery.ts:143`) (§3.2; dossiê Zapp §6.4; V4-09).
- O caminho previsto para importar a estrutura real é o sync do Bitrix24, que será aposentado (§3.5-E).
- Recrutamento duplicado com o Match; premiação sobreposta a Task Gifts e Champions (§7; dossiê Match §8).
- Alertas da folha saem pelo Slack (comunicação interna fora do Zapp) (§3.2).
- A ficha lista "espelho assinado" no módulo Ponto, e o dossiê tem a tabela `ponto_espelhos_assinados`. Mas o dono decidiu que a assinatura do espelho mensal continua no papel: o DP V3 só mostra e calcula. A assinatura eletrônica fica desligada até o dono decidir outra coisa. (fonte: `~/Acervo-IA/memorias-claude/Adm01/projects/DEPARTAMENTO PESSOAL V3 - INTEGRAÇÃO - PONTO ATEC SOFWARE - HENRY/areas/departamento-pessoal-v3.md` — COB-C6 C6-D-11)

**Top lacunas para cumprir o papel:**
1. Carregar os 23 departamentos da taxonomia 2026 (Parte 4), marcando quais dos 27 departamentos do Bitrix viram cada um (os 11 atuais são de demonstração), os cargos do PCS 2026 e os colaboradores reais de Rio Verde e São Paulo (§3.5-A, §8; V3-C-05).
2. Criar a porta de saída para os outros sistemas: API de leitura de pessoas (o People Hub tinha uma) ou webhooks com assinantes, com credencial só de leitura no lugar da chave de administrador que o Sentinela usa (§6.2; dossiê People Hub §8; V4-03).
3. Revogar acessos nos outros sistemas ao desligar alguém: desligamento no DP → bloqueio do login em todos — [A CONSTRUIR] (§4, §8; V4-12).
4. Ligar o ponto automático do Henry/AtecSoft: 61 de 120 etapas, 0 lotes recebidos (§8).
5. Mandar o WhatsApp pelo Zapp Web V2 em vez da Evolution direta (§6.3).
6. Enviar o total da folha ao Promo Finance V2 sem digitação (§2).
7. Tirar a `main` do vermelho e trocar eSocial, FGTS, CNAB e PIX de simulado para real (§8).
8. **Carreira e promoção [A CONSTRUIR]:** no PCS Comercial 2026, subir de nível exige 3 meses seguidos acima da meta do nível, cursos do PDI concluídos, avaliação positiva dos superiores e tempo mínimo de casa. Valor da meta por nível, tempo de casa e salários estão em branco: decisão pendente — ver Parte 10.2. Pedidos do dono: departamento no holerite, teste de seleção por cargo, padrão de fit cultural. (fonte: `40 - SISTEMAS\Departamento Pessoal\01 - Ideias e Requisitos\02 - Cargos e Salários - Promo Brindes\Plano de Cargos e Salários - 2026\Plano - Cargos e Salários - Comercial.xlsx` · COB-C2 C2-06)
9. Guardar no DP V3 o regulamento interno com as regras de conduta da Parte 5.10 (feriados e compensação, celular, segredo do negócio, termo de recebimento de senhas). Se já existe: NÃO VERIFICADO. (fonte: `...\Time de Rio Verde\Tarefas - Andrielle - Comercial.xlsx` (aba Virtudes – Skills); `00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx` · COB-C2 C2-04)
10. Quando o coletor do DP V3 (`ingest-ponto-rep`) estiver no ar, desligar o robô antigo `sync_ponto.py` (lê o AtecSoft na unidade de RV, seg–sáb, a cada 15 min) e as funções `publish-ponto-bitrix`/`sync-ponto-bitrix` do banco antigo `gestao_time_promo`. Se ainda rodam: NÃO VERIFICADO (último registro mar/2026). (fonte: `CONTROLE DE PONTO - SUPABASE + BITRIX24/PROJETO.md:13,31-32,49,71`; `BANCO DE DADOS - TIME PROMO/PROJETO.md:20,27` — COB-C5 C5-CL-04)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Departamento Pessoal V3)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e calendário (DD-88), com o componente `promo-tarefas`:** quadro(s) DP / RH. Estado: componente extraído (promo-tarefas PRs #1 a #4 — módulo, migration-modelo, kit de eventos e vendor-sync —, mescladas em 06/12); adoção neste sistema **[A CONSTRUIR]**.
- **Robôs por etapa (anexo de automação §3.10, Departamento Pessoal V3):** 7 linhas de robô (4 [PARCIAL], 2 [CONSTRUÍDO], 1 [A CONSTRUIR]); os robôs rodam no motor único do `promo-tarefas` (RB-218/RB-222), com as travas na função que executa.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: `app_role` (admin, gestor, rh, user, supervisor, coordenador) + `dp_user_role` (colaborador, gestor, rh, auditoria, admin, dpo); Função de checagem no banco: `has_role`, `is_admin`, `dp_has_role`, `pode_gerir_rh_para`; Confere se está ativo: só `dp_has_role` (com prazo); Recorte: **empresa**; Guarda na tela: `AdminRoute`, `PermissionRoute` (+ MFA); Permissões finas: **`controle_acesso`: perfil × recurso × ler/escrever/deletar/exportar, por empresa**, com tela; Auditoria: `log_audit_change` + mascaramento; Papel no cadastro: user; edge `admin-usuarios` só dentro do DP. Riscos: R13 (§5).
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 7 como herdeiro principal (4 ativos, 2 desligados, 1 arquivados) e 9 como herdeiro secundário ou canal. Ativos: 166 · Fluxo RH - Escavador [A CONSTRUIR]; 286 · 📢 VALE RH - Disparo Dia 14 (08h) [A CONSTRUIR]; 287 · ⏰ VALE RH - Lembrete 13h (Pendentes) [A CONSTRUIR]; 288 · ⏰ VALE RH - Lembrete FINAL 17h (Pendentes) [A CONSTRUIR]. Desligados/arquivados (pos): 67, 206, 285.
- **Cartões RB-nnn (22; 18 com DDL):** por onda Onda 0: 2, Onda 7: 19, Onda 8: 1. RB-226 (P, v1.3: só o papel Financeiro aprova o vale); RB-227 (P, v1.3: 1 vale por colaborador e competência); RB-005 (M); RB-006 (M); RB-159 (G); RB-160 (G); RB-173 (P); RB-174 (M); RB-175 (M); RB-176 (M); RB-177 (P); RB-178 (M); RB-179 (M); RB-181 (M); RB-182 (M); RB-183 (M); RB-184 (M); RB-185 (G); RB-186 (M); RB-187 (M); RB-191 (P); RB-206 (P).
- **Falhas e lacunas que citam o sistema:** FA-04, FA-06, FA-07, FA-10, FA-22, FA-23, FA-32, FA-35, FA-37, FA-41, FA-43, FA-49, FA-56 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Vale corrigido de 40% para 30% (RN-15): PR #1042 **mesclada** em 06/12.
  - DP fonte única de feriados e horas úteis (DEC-02/RB-005): PR #1045 aberta, aguarda o dono.
  - 42 migrations em lote aguardando o dono (PR #1038); `sincronizar-bitrix` ainda lê o Bitrix (DIV-E07).
  - Fonte de quem é colaborador ativo e de cargo/departamento (Central de Acessos — `promo-acessos`) [A CONSTRUIR].


---

### Visão V2

**Dossiê completo:** [sistemas/Visao_V2.md](../sistemas/Visao_V2.md)

**Papel (desenho-alvo do dono):** interage com o Departamento Pessoal V3 (DD-03: deve ler os colaboradores do DP; **hoje não lê** — V3-C-08). Pelo código, é a central de videomonitoramento com IA das sedes (câmeras, rosto, placa, EPI, alarmes, gravações), com um módulo "Gestão" que mede presença, jornada e fluxo dos colaboradores pelas câmeras (dossiê §2). **Não é** painel de diretoria com indicadores de todos os sistemas: nenhuma linha de código lê outro sistema (dossiê, aviso inicial).

**O que ele NÃO faz (fronteiras):**
- Não é BI da diretoria: não lê pedidos, vendas, financeiro, compras, estoque nem entregas (§2).
- Não é cadastro de colaboradores: pessoas são digitadas à mão em `/people` (isso é do DP V3) (§2).
- Não emite ponto nem folha: mede presença por câmera, o ponto é do DP V3 (§2).
- Não participa do fluxo pedido → entrega (§7).
- "Metas & KPIs" daqui são de comportamento por câmera, não metas de venda (essas são do Champions) (§2).

**Quem usa:** papéis do app viewer, operator, manager, admin; pelo desenho, dono/diretoria e portaria/segurança. Banco em implantação: 1 perfil e 2 papéis cadastrados (16/08) (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://visao-v2-juca1.vercel.app e https://visao-v2-kappa.vercel.app |
| Repositório | `adm01-debug/Visao_V2` (público) |
| Supabase | `pmzxbffnbenkmzpnbehb` (o antigo `fsisdfdwlbfeadwfqpir` está desativado) |
| Departamento dono | "(a preencher)" no servidor; na prática Segurança/Gestão — NÃO VERIFICADO (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Câmeras e frota | Cadastro ONVIF/RTSP com assistente, status, saúde da frota, NVRs, agentes locais | [CONSTRUÍDO] cadastro; [PARCIAL] NVRs e agentes (tabelas vazias) |
| Ao vivo | Monitor por câmera, mosaicos, saúde do stream, consumo de banda | [PARCIAL] depende do servidor de vídeo MediaMTX |
| Alertas e eventos | Lista, linha do tempo, reconhecer/resolver, fora de área, noturnos, pânico | [CONSTRUÍDO] |
| Regras e alarmes | Regras gatilho → ação, esquemas de alarme, modo teste, agendamentos | [PARCIAL] |
| Gravações | Gravações, playback multicâmera, download do NVR, timelapse | [PARCIAL] 0 mídia armazenada |
| Pessoas e reconhecimento facial | Cadastro com foto, listas (funcionário, visitante...), busca e logs | [CONSTRUÍDO] 12 pessoas digitadas no Visão; [PARCIAL] facial ao vivo |
| Placas (leitura automática) | Veículos cadastrados e histórico | [CONSTRUÍDO] histórico; [PARCIAL] grava placa aleatória se a IA falha |
| EPI e comportamento | Falta de EPI por zona, comportamento suspeito | [CONSTRUÍDO] EPI com dado de demonstração; [PARCIAL] comportamento com mock |
| Gestão de colaboradores por câmera | Jornada por zona, fluxo entre zonas, produtividade, metas comportamentais | [CONSTRUÍDO] jornada e fluxo (desde 02/12); [PARCIAL] produtividade sempre vazia e metas com 8 colaboradores fictícios |
| Zonas, mapa de calor, planta baixa | Áreas na imagem, calor, câmeras na planta | [CONSTRUÍDO] zonas e planta; [PARCIAL] mapa de calor com pontos aleatórios |
| Relatórios | Relatórios, semanal, analytics | [CONSTRUÍDO] relatórios; [PARCIAL] analytics com números sorteados |
| Evidência | Prova selada (cadeia de custódia), atestado de trajetória | [CONSTRUÍDO] registro; [PARCIAL] atestado |
| Notificações | Telegram, e-mail, WhatsApp, webhook | [PARCIAL] sem credencial em produção |
| Administração e API | Usuários, operação do banco, manutenção, API pública | [CONSTRUÍDO] usuários/operação; [PARCIAL] API pública sem consumidor |
| Público | Landing, página de preços (Free/Pro/Enterprise), docs da API | [PARCIAL] sem pagamento |
| Complemento (v1.2) (C2-30) | Uniforme por cor de setor em SP (Manuseio verde 1, Expedição azul-marinho, Gravação verde 2, Triagem roxo): a cor ajuda a ver pela câmera quem está fora do seu setor. Confirmar com o dono se está em uso. (fonte: `...\Time de Rio Verde\00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx` · COB-C2 C2-30) | — |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Câmeras IP / NVR das sedes | Vídeo RTSP, eventos ONVIF, gravações Dahua | MediaMTX na VPS + edge functions + agente local | [PARCIAL] 0 mídia armazenada | §6 Entradas |
| Entra | Usuário | Pessoas com foto, placas, zonas | digitação nas telas | [CONSTRUÍDO] | §6 Entradas |
| Entra | Departamento Pessoal V3 | Colaboradores, cargos, departamentos | — | [A CONSTRUIR] (DD-03; Parte 9, onda 5). Hoje não lê: busca no código sem resultado | §6 Entradas; V3-C-08 |
| Entra | Champions, Gifts, Finance, Supply, Singu, Zapp, Bitrix24, n8n | Indicadores | — | — (não existe; depende da decisão do dono, lacuna 1) | §6 Entradas |
| Sai | Gestores | Alertas, relatório de jornada | Telegram | [PARCIAL] sem credencial | §6 Saídas |
| Sai | Gestores | Alertas | E-mail Resend | [PARCIAL] sem credencial | §6 Saídas |
| Sai | Gestores | Alertas | WhatsApp padrão Evolution, direto (não via Zapp) | [CONSTRUÍDO, SEM TESTE]: código pronto (`send-alert-notification/index.ts:228`), sem credencial em produção | §6 Saídas; V4-09 |
| Sai | Qualquer sistema | `alert.created` | webhook com HMAC | [CONSTRUÍDO, SEM TESTE] (`send-alert-notification/index.ts:251-308`) | §6 Saídas |
| Sai | Central de monitoramento 24h | Alarmes | protocolo SIA/Contact ID | [CONSTRUÍDO, SEM TESTE], desligado (`monitoring-center-dispatch`) | §6 Saídas |
| Sai | Terceiros | Câmeras, eventos, alertas | API pública v1 | [PARCIAL] documentação aponta para host antigo | §6 Saídas |
| Sai | Departamento Pessoal V3 | Trecho de vídeo e áudio como prova de advertência | — | [A CONSTRUIR] | `...\Modelos - Bate Papo Interno - Bitrix.xlsx` L41–44 · COB-C2 C2-05 |

**Situação real hoje:**
- Maturidade medida pelo próprio repositório: 20,7% (55 de 266 itens) (§1).
- Até 02/12 um seed reinseria câmeras falsas sem parar: 87.433 câmeras e cerca de 24 mil alertas falsos, limpos na PR #268. Ficaram 19 câmeras e 993 alertas (§3, §3.3).
- 0 de 10 buckets (pastas de arquivos) com objeto: nenhuma gravação real guardada (§8).
- Credenciais de Telegram e Resend ausentes em produção; WhatsApp sem configuração (§8).
- 397 migrations no repositório × 3 registradas no banco (16/08); 31,5% dos arquivos de `src/` inalcançáveis (§8).
- Produto desenhado como SaaS multiempresa com planos pagos, não como sistema interno (§1).

**Divergências entre o desenho-alvo e o código:**
- O dono quer o Visão conversando com o DP V3; o código tem cadastro próprio de pessoas (`registered_persons`, cargo e departamento em texto livre) e nenhuma ligação com o DP, nem plano escrito no repositório (o plano está na Parte 9, onda 5) (§2, §8).
- A pasta "Gestão" do servidor (organograma, processos, metas) foi posta dentro do Visão, mas o produto não trata nada disso (§8).
- Alertas saem por Telegram, e-mail e WhatsApp direto na Evolution, fora do Zapp Web V2 (§6 Saídas).
- Presença e jornada por câmera sobrepõem o ponto do DP V3 e do Sentinela (§2, §7).
- O Visão **tem IA**: 7 funções (`analyze-image`, `analyze-license-plate`, `compare-faces`, `detect-behavior`, `detect-faces`, `generate-face-encoding`, `process-frame`) chamam a IA pelo módulo comum `_shared/visionProvider` (SiliconFlow ou gateway do Lovable), não pelo Fator X. Trocar esse módulo migra as 7 de uma vez (V4-08; dossiê §6).

**Top lacunas para cumprir o papel:**
1. Decisão do dono: o Visão ganha módulo de gestão com indicadores dos sistemas, ou a pasta Gestão aponta para outro sistema (§8).
2. Receber colaboradores, cargos e departamentos do DP V3 no lugar de `registered_persons` (§8).
3. Pôr as credenciais de produção e mandar alertas pelo Zapp Web V2 (§6, §8).
4. Guardar mídia de verdade (gravações e evidências) (§8).
5. Dar fonte de dados à Produtividade e às Metas & KPIs: a tabela `activity_logs` não existe (§8).
6. Alinhar migrations do repositório com o banco (397 × 3) (§8).
7. Câmera geral por setor e câmera por bancada ou máquina; câmeras externas e foto de todo veículo na carga e descarga; uma TV com as câmeras para cada coordenador; detecção de ausência ligada ao painel de produtividade; gravação na nuvem e alarme ligado à sirene. O que o Visão V2 já cobre disso: NÃO VERIFICADO. (fonte: servidor `40 - SISTEMAS\Visão\Gestão\Infraestrutura - Prédio SP\...\Câmeras - Monitoramento\Tarefas - Câmeras - Monitoramento.xlsx` (nº 162); nº 194; nº 139 · COB-C1 C1-C-19)
8. Nenhum monitoramento de colaborador é ligado antes de todos assinarem o termo de ciência de monitoramento (RN-36). [A CONSTRUIR] como trava de ativação (plano 23). (fonte: ~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-23-Trilha_auditoria_cadeia_custodia.md:77, :90, :113 · COB-C5 C5-PL-08)
9. Gravar 6 câmeras sem parar gera ~130 GB por dia (~4 TB por mês), mais do que o servidor comporta (52 GB livres); destino proposto R2/MinIO em camadas. Por quantos dias guardar o vídeo contínuo (e se só trechos com alerta ficam mais tempo): decisão pendente — ver Parte 10.2. Até decidir, nada se apaga e o custo cresce todo mês. (fonte: `MEDIA  MTX - VISÃO/PROJETO.md:33,43,63`; `Visao_V2.md:238-242` — COB-C5 C5-LG-17)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Visão V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e robôs (DD-88):** sem quadro próprio no desenho de 06/12 (anexo de tarefas §2.8); avisos e tarefas pessoais pelo Zapp.
- **Acessos:** não está entre os 14 sistemas lidos no anexo de acessos §3.1 — NÃO VERIFICADO.
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda:** nenhum como herdeiro (8B.5).
- **Cartões RB-nnn:** nenhum no plano de replicação.
- **Falhas e lacunas que citam o sistema:** FA-08, FA-14, FA-36 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Sem herança de n8n; aparece em FA-08/FA-14/FA-36 (colaborador fora do DP).


---

### Sentinela V2

**Dossiê completo:** [sistemas/Sentinela_V2.md](../sistemas/Sentinela_V2.md)

**Papel (desenho-alvo do dono):** interage com o Departamento Pessoal V3. No código, é o monitoramento de produtividade e conduta dos colaboradores: um agente instalado no PC captura telas, teclas, aplicativos e tempo ocioso, bloqueia USB e gera violações com alerta ao gestor (dossiê §2).

**O que ele NÃO faz (fronteiras):**
- Não monitora os outros sistemas da empresa: as telas de "saúde" olham só para o próprio Sentinela (§2).
- Não é dono do cadastro de colaboradores (DP V3), de clientes e fornecedores (Singu V2) nem de produtos (Promo Gifts V4) (§2).
- Não entra no fluxo orçamento → pedido → entrega (§7).
- Não fala com cliente por WhatsApp (isso é do Zapp Web V2) (§2).

**Quem usa:** gestores e diretoria (admin e supervisor). Na V1, os relatórios iam para Joaquim e Abner. O colaborador monitorado só usa o agente, a página pública de políticas e a ciência/contestação de violações (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://sentinela-v2.vercel.app |
| Repositório | `adm01-debug/Sentinela_V2` (público) |
| Supabase | `jgnmwvzephsozsqmcpzb` (antigos `ybvdtjpyolbnjirjrthe` e `rmiznlzpbwqpbzaiyydw`: não escrever) |
| Departamento dono | "(a preencher)" no servidor; na prática Gestão/Diretoria + TI (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Pessoas | Funcionários (cadastro próprio), equipes, departamentos, organograma | [CONSTRUÍDO] 8 funcionários, 7 equipes; [PARCIAL] departamentos e organograma |
| Agente e coleta | Atividades, capturas de tela, gravação de sessão, visão ao vivo, cópia de arquivos | [PARCIAL] tabelas de coleta vazias; [CONSTRUÍDO] transferências (10) |
| Ponto e jornada | Ponto, presença, folhas de horas, escalas, cerca geográfica (geofence) | [CONSTRUÍDO] 42 pontos, 30 presenças, 5 cercas; [PARCIAL] demais |
| Violações e alertas | Violação → alerta ao gestor → ciência ou contestação do colaborador | [CONSTRUÍDO] 15 violações |
| Regras e dispositivos | Sites/apps/palavras bloqueados, acesso à internet, PCs e celulares pareados | [CONSTRUÍDO] 6 dispositivos; [PARCIAL] 0 regras |
| Segurança avançada | DLP (vazamento de dados), UEBA (risco por comportamento), SIEM, MITRE, forense | [PARCIAL] telas sem dado |
| Relatórios e "IA" | Relatórios, agendados, exportação, análises (regras e estatística, sem modelo de IA: 0 funções com IA, V4-08) | [PARCIAL] |
| Gamificação e projetos | Ranking, pontos, projetos e tarefas | [PARCIAL] pontos = 0 |
| Notificações | Slack, WhatsApp, e-mail, push, webhooks | [CONSTRUÍDO] Slack e WhatsApp; [PARCIAL] resto |
| Sincronização de fontes | Espelhos só de leitura de Singu, DP V3 e Promo Gifts | [PARCIAL]: código e tela prontos (PR #546 e #547, 06/12); falta o agendamento e corrigir a cópia do Singu ([DEFEITO], ver Entradas) |
| Administração e LGPD | Usuários, papéis, políticas de monitoramento, retenção, pedidos do titular, SSO/SCIM | [CONSTRUÍDO] usuários e políticas; [PARCIAL] resto |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Agente no PC do colaborador | Atividade, teclas, prints, gravações, DLP, cópia de arquivo | edge functions `agent-collector` e outras | [PARCIAL] | §6 |
| Entra | Celular do colaborador | Posição e atividade | `mobile-collector`, `check-geofence` | [PARCIAL] 0 logs mobile | §3.2, §6 |
| Entra | Departamento Pessoal V3 | Colaborador, cargo, departamento, gestor, admissão/desligamento | leitura direta de banco (`sync-fonte-externa`, view `vw_colaboradores_completo`) → `colaboradores_espelho`, com a chave de administrador do DP (`DP_SERVICE_KEY`) | [PARCIAL]: colunas corrigidas na PR #547; falta agendamento; não alimenta `employees` | §6; V4-03 |
| Entra | Singu V2 | Empresas (cliente/fornecedor/transportadora) e contatos | leitura direta de banco (`sync-fonte-externa`) → `empresas_espelho`, com a chave de administrador do Singu (`SINGU_SERVICE_KEY`) | [DEFEITO]: a cópia pede colunas que não existem em `companies` do Singu (`name, phone, email, address, city, state`; `sync-fonte-externa/index.ts:142-146` na `main` `dc0f25a79` — a PR #547 corrigiu DP e Gifts, não o Singu); pelo código, a cópia do Singu falha | §6; V4-03 |
| Entra | Promo Gifts V4 | Produtos e técnicas de personalização | leitura direta de banco (`sync-fonte-externa`) → `produtos_espelho`, com a chave de administrador do Gifts (`PROMO_GIFTS_SERVICE_KEY`) | [PARCIAL]: colunas corrigidas na PR #547; uso no Sentinela não definido | §6; V4-03 |
| Entra | Automações internas (Claude/MCP) | Consultas SQL | `mcp-query` | [CONSTRUÍDO] | §6 |
| Sai | Gestores | Alertas de violação, resumo semanal | Slack | [CONSTRUÍDO] 504 eventos até 11/08 | §6 |
| Sai | Gestores | Alertas de violação | WhatsApp por Meta Cloud API ou Evolution, direto (não via Zapp; `send-whatsapp/index.ts:36`) | [CONSTRUÍDO] 483 mensagens até 11/08 | §6; V4-09 |
| Sai | Usuários | Reset de senha, novo dispositivo | E-mail Resend | [PARCIAL] | §6 |
| Sai | Celulares | Notificações | Push Firebase | [PARCIAL] | §6 |
| Sai | SIEM / webhooks | Eventos de segurança | `siem-forwarder`, `send-webhook` | [PARCIAL] 0 cadastrados | §6 |
| Sai | Diretoria (V1) | PDF diário por colaborador | n8n + Gemini + Google Drive + bot do Bitrix24 | [CONSTRUÍDO] (rodou em fev/2026, na V1); hoje NÃO VERIFICADO | §6, §9 |
| Sai | Departamento Pessoal V3 | Print do PC ou do celular corporativo como prova de advertência | — | [A CONSTRUIR] | `...\Modelos - Bate Papo Interno - Bitrix.xlsx` L41–44 · COB-C2 C2-05 |

**Situação real hoje:**
- Banco em implantação: última escrita de negócio em 11/08/2026, 2 usuários, 8 funcionários, 52% das tabelas sem registro (§8).
- 79 rotas, 57 edge functions, 207 tabelas no código, 6 rotinas agendadas ativas (25/11) (§1, §3.3).
- A sincronização com DP, Singu e Gifts entrou no código em 06/12 (commit `b1e900ce4`, PR #546; ajustada na PR #547, commit `dc0f25a79`). Ela copia as tabelas inteiras e foi feita para rodar por rotina agendada, mas o agendamento ainda não existe no repositório. Não pagina: cada consulta traz no máximo 1.000 linhas. Usa a chave de administrador de cada dono (`sync-fonte-externa/index.ts:34-41`). A publicação da #546 falhou em produção e a #547 corrigiu; se a migration está aplicada hoje: NÃO VERIFICADO (§8; V4-03).
- Dashboard com números fixos no código (§3.1, §8).
- Repositório público com segredos ainda no histórico git (§8).

**Divergências entre o desenho-alvo e o código:**
- Segundo cadastro de funcionários (`employees`, cargo e departamento em texto livre) ao lado do espelho do DP, sem ligação entre os dois (§8).
- Segundo ponto/jornada (ponto, presença, escalas, geofence) que também existe no DP V3 (§2, §8).
- WhatsApp por Meta Cloud ou Evolution direto, e alertas internos por Slack, fora do Zapp Web V2 (§6).
- Na V1 a entrega aos gestores passava pelo bot do Bitrix24, que será aposentado (§9).
- Espelha produtos do Promo Gifts sem finalidade definida (§6).
- Os espelhos usam a chave de administrador de cada dono (Singu, DP, Gifts), não uma credencial só de leitura (V4-03).

**Top lacunas para cumprir o papel:**
1. Corrigir a cópia do Singu (colunas que não existem), paginar, agendar a sincronização com credencial só de leitura e ligar `employees` ao espelho do DP V3 (ou substituir) (§8; V4-03).
2. Decidir quem é dono do ponto: DP V3 ou Sentinela (§8).
3. Ao desligar no DP, desativar o agente e o funcionário automaticamente (hoje nada faz isso) (§7).
4. Mandar alertas pelo Zapp Web V2 (§6).
5. Base legal LGPD para monitorar teclas e tela: decisão do dono (§8).
6. Definir o departamento dono (§8).
7. Além da base legal, nenhum monitoramento é ligado antes de todos os colaboradores assinarem o termo de ciência de monitoramento (RN-36). [A CONSTRUIR] como trava de ativação (plano 23). (fonte: ~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-23-Trilha_auditoria_cadeia_custodia.md:77, :90, :113 · COB-C5 C5-PL-08)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Sentinela V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e robôs (DD-88):** sem quadro próprio no desenho de 06/12 (anexo de tarefas §2.8); avisos e tarefas pessoais pelo Zapp.
- **Acessos:** não está entre os 14 sistemas lidos no anexo de acessos §3.1 — NÃO VERIFICADO.
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 2 como herdeiro principal (1 ativos, 1 desligados, 0 arquivados). Ativos: 246 · 🛡️ SENTINELA [PARCIAL]. Desligados/arquivados (pos): 247.
- **Cartões RB-nnn:** nenhum no plano de replicação.
- **Falhas e lacunas que citam o sistema:** FA-02, FA-06, FA-08, FA-14, FA-23, FA-27, FA-36 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Lê texto digitado pelos colaboradores (fluxo `🛡️ SENTINELA`, ativo 19h seg–sex) e publica PDF por link público (fluxo 247, desligado) — decisão do dono/LGPD (FA-08).


---

### Task Gifts V2

**Dossiê completo:** [sistemas/Task_Gifts_V2.md](../sistemas/Task_Gifts_V2.md)

**Papel (desenho-alvo do dono):** interage com o Departamento Pessoal V3. No código, é uma plataforma de gamificação e engajamento dos colaboradores: XP, moedas, jogos, loja de prêmios, trilhas de aprendizagem, metas, PDI, clima e campanhas de incentivo (dossiê §2). Apesar do nome, **não** é gerenciador de tarefas operacionais (§2).

**O que ele NÃO faz (fronteiras):**
- Não recebe tarefas de nenhum sistema: as portas de entrada foram apagadas no PR #54 (13/11) (§2).
- Não é dono de metas, ranking e comissão de vendedores: isso é do Champions (decisão plano-D24) (§2).
- Não é cadastro mestre de pessoas (é o DP V3), mas mantém cadastro próprio (§2).
- Não é ponto oficial: o "Ponto" daqui dá XP por pontualidade (§2).
- Não paga nem compra prêmios: o resgate termina em "entregue" marcado à mão (§2).
- Não fala com cliente (§2).

**Quem usa:** todo colaborador (employee), gestor de área (manager), administrador (admin). Em implantação: nenhum colaborador em operação ainda (§1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://task-gifts-v2.vercel.app |
| Repositório | `adm01-debug/Task_Gifts_V2` (público) |
| Supabase | `eidsaqymojyuhprobfpn` |
| Departamento dono | "(a preencher)" no servidor; pelo conteúdo, Gestão/RH (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Meu progresso | Painel com XP, nível, moedas, missões do dia, conquistas, estatísticas | [CONSTRUÍDO] |
| Objetivos | Metas/OKR, check-ins 1:1, PDI, mentoria | [CONSTRUÍDO] |
| Ponto gamificado | Check-in/check-out com XP por pontualidade | [CONSTRUÍDO] (não é ponto legal) |
| Aprendizado | Trilhas com módulos e certificado, quiz diário e relâmpago | [CONSTRUÍDO]; [PARCIAL] recursos de IA |
| Jogos e economia | Ligas, duelos, roleta, raspadinha, álbum, bingo, leilão, previsões, chefão, guerra de departamentos | [CONSTRUÍDO] |
| Loja de prêmios | Resgate em moedas com aprovação dupla quando o risco é alto | [CONSTRUÍDO] (1 resgate) |
| Campanhas de vendas | Meta em R$ por vendedor/equipe, resultado por planilha, ranking | [CONSTRUÍDO] manual (5 campanhas) |
| Comunicação e clima | Feed, kudos, anúncios, feedback 360, pesquisas, clima, NR-1, planos de ação | [CONSTRUÍDO]; [PARCIAL] diagnóstico (exige 5 respondentes) |
| Gestão e análise | Painel do gestor, criador de missões, relatórios, BI, painel executivo | [CONSTRUÍDO] painel e missões; [PARCIAL] relatórios/BI/executivo com métrica fictícia |
| Motor de tarefas | Cargo → modelos de tarefa → tarefa pontuada com penalidade por atraso | [PARCIAL] 0 tarefas, sem tela e sem gerador |
| Integrações | Chaves de API e webhooks de saída | [PARCIAL] chaves sem API; webhooks sem emissor |
| Administração e SRE | 22 abas de admin, permissões, auditoria, runbooks, orçamento de erro, postmortems | [CONSTRUÍDO] |
| Motor de tarefas — complemento (C1-B-01) | Faixas de prazo do desenho do dono: sem prazo → este mês → em 2 semanas → próxima semana → esta semana → prestes a vencer (2 dias antes) → amanhã → hoje (alerta ao coordenador); depois do vencimento: risco iminente (+3 dias), +10, +15 e +30 dias, com alerta ao coordenador e à direção. Etiquetas: Urgente, Alta prioridade, Atrasado, Evento. Resumo por pessoa e departamento: paradas, em execução, concluídas, pendências. Motor hoje [PARCIAL] (0 tarefas, sem tela e sem gerador). (fonte: servidor `40 - SISTEMAS\Visão\Gestão\Departamentos\Pipelines - Tarefas - Prazos - Departamentos.xlsx` (nº 035, 036, 037, 039) · COB-C1 C1-B-01) | [PARCIAL] |
| Motor de tarefas — complemento (C1-B-10) | Modelo do dono por cargo: tarefas da semana (com prioridade), tarefas gerais, rotina diária e virtudes/skills. As 16 fichas de 2024 são a carga inicial dos modelos de tarefa por cargo, com o cargo vindo do DP V3 (entrada [A CONSTRUIR]). Checklists previstos: cotação de frete, fechamento de arquivo, boleto, NF, prospecção, reinício de TI, contratação, desligamento e documentos mensais. (fonte: servidor `40 - SISTEMAS\Visão\Gestão\Tarefas e Metas 2024\00 - Tarefas - Padrão.xlsx` (nº 393); nº 407 · COB-C1 C1-B-10) | [A CONSTRUIR] |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Bitrix24 | Eventos de tarefa para dar XP | `bitrix24-webhook` | — (removido no PR #54; restam 3 tabelas `bitrix24_*` órfãs) | §6.1 |
| Entra | Qualquer sistema (Champions, Gifts, Design, Finance, n8n) | Tarefas, XP, moedas | `external-api` | [PARCIAL]: a porta foi apagada no PR #54; ficaram a tela de chaves e as funções do banco, sem receptor | §6.1 |
| Entra | Planilha de vendas (export humano, provavelmente Champions/Bitrix) | Resultado por vendedor | upload manual CSV/XLSX | [CONSTRUÍDO] manual | §3.4, §6.1 |
| Entra | Departamento Pessoal V3 | Colaboradores, cargos, departamentos | — | [A CONSTRUIR] (Parte 9, onda 5; hoje cadastro próprio) | §6.1 |
| Sai | Qualquer sistema assinante | `task.completed`, `user.level_up` e outros | `webhook-dispatcher` | [PARCIAL]: falta o gatilho e os assinantes | §6.2 |
| Sai | Champions, Finance, DP, Supply | Pontos, prêmios, remuneração variável | — | — (não existe; depende da decisão TG-01) | §6.2 |
| Sai | Colaborador | Notificação no app, push, e-mail de novo aparelho | in-app, Web Push, Resend | [CONSTRUÍDO] in-app; [PARCIAL] push (0 aparelhos) e e-mail | §6.2 |
| Sai | Admin/TI | Alertas de segurança | Slack (opcional) | [PARCIAL] | §6.2 |

**Situação real hoje:**
- Banco: cerca de 8 perfis, 4 departamentos, 0 membros de equipe, 0 tarefas, 1 resgate, 5 campanhas, 0 aparelhos com push (§1).
- Em implantação: a auditoria de 08/2026 registrou que nenhum usuário final tinha entrado ainda (§1).
- IA: 6 funções chamam a IA direto, nenhuma pelo Fator X (contagem de 06/12, V4-08).
- Tamanho: 88 rotas, 22 edge functions, 240 tabelas, 35 rotinas agendadas (§1).
- Plano pós-Bitrix classificou o repositório como "template genérico de gamificação" e reduziu o TG-01 a "não usar"; continuidade é decisão aberta do dono (§2, §8).
- Incidente aberto de credencial exposta (`migrate-helper`); correção sem deploy (§8).

**Divergências entre o desenho-alvo e o código:**
- Cadastro próprio de pessoas, departamentos e cargos; não lê o DP V3 e aceita auto-cadastro aberto (§5, §6.1).
- Campanhas de vendas com meta em R$ e ranking de vendedor sobrepõem o Champions (decisão plano-D24) (§8).
- PDI, 9-box, 360, clima, eNPS, check-in e ponto competem com o DP V3 (§8).
- Trilhas e certificados sobrepõem o Multiplixe V2 (LMS) (§8).
- Restos do Bitrix no banco e no código (tabelas `bitrix24_*`, `createBitrixTaskScore`) (§8).
- Classificação de tarefa: o desenho do dono usa a matriz de Eisenhower (urgente e importante = fazer já, vermelho; importante = agendar, laranja; urgente = delegar, verde; nenhum = descartar) e registra o meio (telefone, e-mail, WhatsApp, pessoalmente). O servidor tem ainda duas listas de prioridade e status (Vision360: 5 níveis e 10 status; Projeto 2026), diferentes da do Task Gifts (baixa, média, alta, crítica). Qual lista vale: decisão pendente — ver Parte 10.2. (fonte: `40 - SISTEMAS\Bitrix24\Vision360\Gestão de Tarefas - Cadastros - Modelos\` (`00 - Classificação de Tarefas.xlsx`, `Cadastro de Prioridade de Tarefas.xlsx`, `Cadastro Status de Tarefas.xlsx`, `00 - Meios - Execução de Tarefas.xlsx`) · COB-C2 C2-16)

**Top lacunas para cumprir o papel:**
1. Decisão do dono: continuar ou aposentar o Task Gifts (TG-01) (§8).
2. Se continuar: receber colaboradores, cargos e departamentos do DP V3 e fechar o auto-cadastro (§8).
3. Dar uma fonte de tarefas e uma tela de tarefas ao colaborador (o motor existe sem tela nem gerador) (§8).
4. Tirar as campanhas de vendas daqui ou ligá-las ao Champions (§8).
5. Ligar a loja a Compras/Financeiro para o prêmio não ser comprado por fora (§8).
6. Corrigir painéis com métrica fictícia (§8).
7. **Premiação no desenho do dono:** moeda interna Gift Coin; tarefa atrasada perde pontos por dia; mudança de regulamento avisada com 30 dias; no Comercial: prospecção, ativação de cliente novo, margem, campanha do mês, troféu mensal e anual e avaliações conquistadas no Google. Champions mede (plano-D24), Task Gifts mostra pontos, DP V3 paga na folha. Critérios e forma legal (PLR ou prêmio): decisão pendente — ver Parte 10.2 (junto com a DD-32). (fonte: servidor `40 - SISTEMAS\Visão\Gestão\Departamentos\Departamento - Metas - Task Gifts\00 - Task Gifts - Ideias.xlsx` (nº 050); `...\00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx` · COB-C1 C1-B-09; COB-C2 C2-20)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Task Gifts V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e robôs (DD-88):** sem quadro próprio no desenho de 06/12 (anexo de tarefas §2.8); avisos e tarefas pessoais pelo Zapp.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: admin, manager, employee + `departments` e `team_members(is_manager)`; Função de checagem no banco: `has_role`, `is_department_manager`; Confere se está ativo: não; Recorte: dono / **departamento (gestor vê o time)**; Guarda na tela: `ProtectedRoute` (papel, permissão, nível mínimo), `RolePermissionsManager`; Permissões finas: `permissions` + `roles` + `role_permissions`; Auditoria: `audit_logs`, logs de IP e geolocalização; Papel no cadastro: nenhum.
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 1 como herdeiro principal (1 ativos, 0 desligados, 0 arquivados). Ativos: 103 · cerebro-pendencias-bitrix [A CONSTRUIR].
- **Cartões RB-nnn (2; 1 com DDL):** por onda Onda 7: 1, Onda 8: 1. RB-190 (M); RB-207 (P).
- **Falhas e lacunas que citam o sistema:** FA-01, FA-02, FA-32 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Gamificação (catálogo, XP, desafios); **não é sistema de tarefas** (plano 14, TG-01; DD-88): só lê tarefas concluídas para dar pontos.


---

### Match (ATS de recrutamento)

**Dossiê completo:** [sistemas/Match.md](../sistemas/Match.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** ATS (sistema de recrutamento e seleção) do RH. Cobre vaga, candidatura, triagem por IA, funil de 12 etapas, provas, 14 avaliações comportamentais, "Deu Match" cultural, entrevistas e proposta com assinatura eletrônica. Termina quando o candidato vira `contratado` (§2).

**O que ele NÃO faz (fronteiras):** a admissão (documentos, contrato, eSocial, cadastro do colaborador) é do Departamento Pessoal V3. **Não existe integração Match → DP V3** (§2). E o DP V3 tem o **próprio** módulo de recrutamento: hoje existem dois ATS (§2, §8.1).

**Quem usa:** recrutador (`rh`), gestor da vaga (`gestor`), `admin` e candidatos externos (portal com login próprio) (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://match-v2.vercel.app (no ar hoje: NÃO VERIFICADO) (§1) |
| Repositório | `adm01-debug/Match_V2` (privado), sem clone local; estado da `main`: NÃO VERIFICADO (§1) |
| Supabase | `syinhicmyrsdeaeyayjs` (ainda sob a conta Lovable Cloud) (§1, §8.4) |
| Departamento dono | Não definido no servidor; na prática, RH (§1) |

**Funcionalidades por módulo:** (status do código copiado em set/2026; uso em produção NÃO VERIFICADO)
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Carreiras e candidatura | Vagas públicas, candidatura em um clique, portal do candidato | [CONSTRUÍDO] (§3.1, §3.2) |
| Vagas e funil | Criar e aprovar vagas; kanban de 12 etapas; ranking | [CONSTRUÍDO] (§3.4) |
| Triagem por IA | Leitura de currículo, nota de aderência, scorecard | [CONSTRUÍDO] (IA via Lovable) (§3.6) |
| Provas e avaliações | Provas técnicas, 14 testes comportamentais, "Deu Match" | [CONSTRUÍDO] (§3.4) |
| Entrevistas e comunicação | Agenda com lembretes; e-mail e WhatsApp | [CONSTRUÍDO]; Google/Outlook [PARCIAL] (§3.4) |
| Proposta | Link de aceite e assinatura | [CONSTRUÍDO, SEM TESTE] no código (§3.4) |
| Automações | Gatilhos → ações | [PARCIAL] (§3.4) |
| Complemento (v1.2) (C5-ME-23) | Já houve desenho de bot de triagem ("SELENA/TALON"): nota do currículo contra requisitos obrigatórios e desejáveis, pré-entrevista pelo WhatsApp e ranking. Onde quer que o recrutamento fique (DD-09), o bot nasce no Fator X e conversa pelo Zapp. (fonte: `AGENTE DE IA - RECRUTAMENTO - SELEÇÃO/overview.md:11-20`; `approach-and-principles.md:19` — COB-C5 C5-ME-23) | — |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Candidato / extensão do recrutador | Candidatura, currículo, perfis caçados | `public-apply`, `hunter-sync` | [CONSTRUÍDO, SEM TESTE] no código | §6 |
| Sai | Candidato | WhatsApp | **Evolution API própria do Match** | [CONSTRUÍDO] | §6 |
| Sai | Candidato | E-mail | Resend | [CONSTRUÍDO] | §6 |
| Sai | Departamento Pessoal V3 | Candidato contratado | — | — (não existe; depende da decisão do dono, lacuna 1) | §6 |

**Situação real hoje:** PRs até 29/11/2026 (#107–#116). A saída do Lovable está incompleta: as chaves `EVOLUTION_API_KEY` e `RESEND_API_KEY` são placeholders, e a `migrate-helper` expôs uma chave (removida na PR #115; se a chave foi trocada: NÃO VERIFICADO) (§1, §8.4).

**Divergências entre o desenho-alvo e o código:** dois sistemas de recrutamento em bancos diferentes (Match e DP V3 `/recrutamento`). O WhatsApp usa uma instância própria da Evolution, fora do Zapp Web V2. A IA vem do Lovable, não do Fator X (§2, §8.1, §8.9).

**Top lacunas para cumprir o papel:**
1. Decisão do dono: Match é o ATS e o DP só recebe o contratado, ou o DP absorve o recrutamento (§8.1).
2. Se o Match ficar: passagem "contratado → nova admissão no DP V3" (§8.2).
3. WhatsApp via Zapp Web V2 (§8.9).
4. Concluir a saída do Lovable (banco, chaves, provedor de IA) (§8.4).
5. LGPD do candidato (C9-A-15; onde quer que o recrutamento fique, DD-09): perfil trazido pela extensão "caçador" (`hunter-sync`) entra sem o consentimento do candidato. Seguir o padrão dos ATS estudados em dez/2025 (InHire, Quickin, que não foram contratados — a Promo construiu o Match): cada candidato tem estado **consentido**, **requer consentimento** (caçado), **expirado** (passou o prazo de retenção definido pela empresa) ou **pediu exclusão**; candidato caçado só recebe mensagem depois de consentir, e os dados expiram no prazo. (C9, v1.6)

---

### Multiplixe V2

**Dossiê completo:** [sistemas/Multiplixe_V2.md](../sistemas/Multiplixe_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): plataforma interna de treinamento (cursos, trilhas, playbooks de vendas, onboarding, avaliações, gamificação e certificados). Não é sistema de leads nem de disparo em massa (§ cabeçalho, §2).

**O que ele NÃO faz (fronteiras):**
- Prospecção, cadência e disparo → Promo Lux V2 / Champions / Zapp Web V2 (§2).
- Cadastro oficial de funcionário → Departamento Pessoal V3 (§2).
- Metas e ranking de vendas → Promo Champions V2.1 (o ranking daqui é de XP de estudo) (§2).

**Quem usa:** todos os colaboradores com e-mail `@promobrindes.com.br` (alunos), gestores e administradores (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://multiplixe-v2.vercel.app` (protegido por login da Vercel) (§1) |
| Repositório | `adm01-debug/Multiplixe_V2` (público); último commit `6787e88` em 01/12/2026 (§1) |
| Supabase | `ywsblgsikhiscvpmopkp` (§1) |
| Departamento dono | RH / Gestão, com foco em vendas (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Cursos, aulas e trilhas | Catálogo, player de aula com XP, trilhas com certificado (§3) | [CONSTRUÍDO] |
| Playbooks de vendas | Playbooks com comentários e resumo por IA (§3) | [CONSTRUÍDO] |
| Onboarding de vendas | Fluxos configuráveis para novo vendedor (§3) | [CONSTRUÍDO] |
| Avaliações | Avaliações de habilidade, quizzes, flashcards; certificado com nota ≥ 90% (§3, §4) | [CONSTRUÍDO] |
| Gamificação | XP, ligas, ranking, loja de recompensas com moedas (§3) | [CONSTRUÍDO, SEM TESTE] (prêmio físico NÃO VERIFICADO) |
| Mentoria | Pedidos de mentoria (§3) | [CONSTRUÍDO, SEM TESTE] código |
| Administração e segurança | Conteúdo, usuários, MFA, bloqueio de IP, alertas (§3) | [CONSTRUÍDO] |
| Onboarding de vendas — complemento (C14) | Aulas de integração do vendedor novo (desenho do dono): CRM e agenda, Gmail, telefonia, ramais, rede e acessos (TI); atendimento por WhatsApp e telefone; quem somos, o que fazemos, público-alvo, principais fornecedores, nicho a prospectar, conhecer cada colaborador. Saindo do Bitrix, essas aulas vão para o Multiplixe. Se o conteúdo já está cadastrado: NÃO VERIFICADO. (fonte: `40 - SISTEMAS\Promo Champions\Comercial\Integração - Aulas.xlsx` · COB-C4 C14) | NÃO VERIFICADO |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Webhooks genéricos / Slack | `curso.concluido`, `certificado.emitido`, `conquista.desbloqueada`, `ranking.semanal` | `webhook-dispatch` | [CONSTRUÍDO, SEM TESTE] código (destinos NÃO VERIFICADOS) | §4, §6 |
| Entra | Departamento Pessoal V3 | Lista de usuários | — | [A CONSTRUIR] (plano-D36/DP-08) | §8 |
| — | Champions, Singu, Zapp, DP V3 | — | — | — (nenhuma integração; busca sem resultado) | §6 |

**Situação real hoje:**
- Porte: 100 migrations, 13 edge functions, ~75 tabelas, 320+ testes (§1).
- Exercício (alunos, cursos concluídos): não informado no dossiê.
- IA: 2 funções chamam a IA direto, nenhuma pelo Fator X (contagem de 06/12, V4-08).
- A lista de usuários não vem do DP V3; o cadastro aceita só o domínio da empresa (§4, §7).

**Divergências entre o desenho-alvo e o código:**
- Três candidatos ao papel de treinamento: Multiplixe, People Hub V2 e DP V3 (o plano diz "DP V3 cobre") (§8; `claude-planos-14-Segunda_onda.md:171`).
- A ideia original no servidor (gestão de pessoas com prêmios e viagens por meta, vendida a outras empresas) não é o que o código faz (§8).
- A pasta do Multiplixe no servidor guarda a especificação (02/01/2026) de um **Sistema de Notificações Unificado** (16 sistemas, 5 canais, integração com o Bitrix24). Não é o Multiplixe V2 de hoje (treinamento); é o 3º conceito para o mesmo nome. Pela Parte 2, comunicação é do Zapp: virar função do Zapp ou descartar é decisão pendente — ver Parte 10.2. (fonte: `40 - SISTEMAS\Multiplixe\01 - Ideias e Requisitos\Funcionalidades\ESPECIFICACAO_V2_PARTE1_ARQUITETURA.md`, `PARTE2_EDGE_FUNCTIONS.md` · COB-C4 M01). O mesmo conceito já teve o nome "Hello" (projeto Ti01 de mar/2026; ver ficha Hello V3; C7, v1.5, C7-B-01).

**Top lacunas para cumprir o papel:**
1. Decidir quem é dono de treinamento: Multiplixe, People Hub V2 ou DP V3 (§8).
2. Receber os usuários do DP V3 (plano-D36/DP-08) (§8).
3. Registro de treinamento assinado (AU-11) (§8).
4. Conferir se a chave `service_role` precisa ser trocada (antigo `migrate-helper`; NÃO VERIFICADO) (§8).

---

## 6. Sites para clientes

### Promo Brindes V1

**Dossiê completo:** [sistemas/Promo_Brindes_V1.md](../sistemas/Promo_Brindes_V1.md)

**Papel (desenho-alvo do dono):** site público que os clientes acessam: vitrine B2B do catálogo (sem preço) e porta de entrada dos pedidos de orçamento. O visitante monta uma seleção, preenche um briefing e recebe um protocolo. O comercial é avisado e pode responder dentro do próprio site (dossiê §2).

**O que ele NÃO faz (fronteiras):**
- Não mostra preço, não cobra e não cria pedido. Pedido é do Promo Champions V2.1 (§2).
- Não escreve no catálogo: só lê do Promo Gifts V4 (§2).
- Não cadastra cliente no Singu V2 nem cria orçamento no Promo Gifts V4: hoje o vendedor redigita (§2, §7).
- Não envia nada ao Bitrix24, Zapp ou n8n (§2).

**Quem usa:** visitante ou comprador B2B; cliente cadastrado (Área do Cliente); operador comercial (lista única `commercial_operators`, sem distinção entre vendedor e gestor) (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://promo-brindes-v1.vercel.app (domínio comercial definitivo: NÃO VERIFICADO) (§1) |
| Repositório | `adm01-debug/Promo_Brindes_V1` (§1) |
| Supabase | `xlzmclcjdncjfdrjxclt` (do site) + `doufsxqlfjyuvxuezpln` (catálogo do Gifts, só leitura) (§1) |
| Departamento dono | Comercial (recebe os pedidos) / Marketing (vitrine); o servidor diz "a preencher" (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Vitrine (home, catálogo, coleções, produto, ideias, datas comemorativas) | Busca, filtros, comparação, ficha com quantidade mínima | [CONSTRUÍDO] (§3.1) |
| Montar kit | N kits × itens, entra na seleção como grupo | [CONSTRUÍDO] (§3.1) |
| Seleção + briefing (`/orcamento`) | Envia o pedido de orçamento com protocolo, anexos e consentimento LGPD | [CONSTRUÍDO] (§3.1) |
| Seleção compartilhada | Link revogável e com prazo | [CONSTRUÍDO] (§3.1) |
| Contato | Formulário de contato | [CONSTRUÍDO] (§3.1) |
| Área do Cliente (`/minha-conta`) | Login, meus orçamentos, proposta em PDF, pedir ajuste, direitos LGPD | [CONSTRUÍDO] (§3.1) |
| Back-office comercial (`/admin/orcamentos`, `/admin/contatos`) | Fila por estágio, publicar proposta, responder ajuste, reprocessar avisos | [CONSTRUÍDO] (§3.1) |
| Avisos | E-mail ao cliente e ao comercial; cópia por WhatsApp | E-mail [CONSTRUÍDO]; WhatsApp [CONSTRUÍDO, SEM TESTE], desligado em produção (§6; V1-C-03) |
| SEO, sitemap, retenção | Páginas com metadados; apaga dados após 24 meses | [CONSTRUÍDO] (§3.2) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Catálogo (nome, SKU, imagens, cores, mínimo); sem preço | Leitura direta de banco (views públicas, chave publishable); contrato vigiado todo dia | [CONSTRUÍDO] | §6 Entradas |
| Entra | Visitante | Orçamento, contato, anexos | Funções serverless `api/*` | [CONSTRUÍDO] | §6 Entradas |
| Sai | Time comercial | Alerta de novo orçamento, contato ou ajuste | E-mail (Resend) para `adm01@promobrindes.com.br`; webhook previsto, não configurado | [CONSTRUÍDO] por e-mail | §6 Saídas |
| Sai | Cliente | Confirmação com protocolo | E-mail (Resend) | [CONSTRUÍDO] | §6 Saídas |
| Sai | Cliente | Cópia por WhatsApp | WhatsApp Cloud API da Meta (oficial) | [CONSTRUÍDO, SEM TESTE]: envio pronto no código (`api/_lib/notificationProviders.ts:146-158`), **desligado** em produção — sem variáveis `WHATSAPP_*` (06/12) | §6 Saídas; V1-C-03 |
| Sai | Champions, Singu, Gifts, Zapp, Bitrix24 | Lead / orçamento | — | — (não existe; o ponto previsto é o webhook comercial, ainda sem destino) | §6 Saídas |

**Situação real hoje:**
- Produção com `RESEND_API_KEY` configurada e sem `COMMERCIAL_TEAM_WEBHOOK_URL`: todo alerta cai no e-mail padrão (vercel env, 06/12/2026) (§6).
- WhatsApp desligado em produção (sem variáveis `WHATSAPP_*`) (§6).
- Último commit na `main`: 06/12/2026 (§1).
- Quantidade de orçamentos recebidos ou de clientes ativos: não informado no dossiê.

**Divergências entre o desenho-alvo e o código:**
- O lead não chega ao Singu (cadastro) nem ao Champions (pedido): a passagem é manual (§2, §8).
- O back-office tem fila, estágio e proposta próprios, o que sobrepõe Champions e Gifts. O status também não volta dos sistemas internos (§8).
- WhatsApp pela API oficial da Meta, fora do Zapp Web V2 (§8).
- `closed` não distingue ganho de perdido (§8).
- O LEIA-ME do servidor ainda aponta para a versão WordPress/Porto, que está vazia (§8; ver `promo-site-porto` na seção 9).

**Top lacunas para cumprir o papel:**
1. Ponte lead → Singu (empresa e contato) e → Champions (oportunidade). O webhook comercial é o ponto previsto (§8).
2. Status do Champions voltando para a Área do Cliente (§8).
3. Proposta gerada no Promo Gifts V4 em vez de PDF publicado à mão (§7).
4. WhatsApp pelo Zapp Web V2 (§8).
5. Domínio comercial definitivo (§8).
6. Ganho ou perdido, com motivo (§8).

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Promo Brindes V1)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e robôs (DD-88):** sem quadro próprio no desenho de 06/12 (anexo de tarefas §2.8); avisos e tarefas pessoais pelo Zapp.
- **Acessos:** não está entre os 14 sistemas lidos no anexo de acessos §3.1 — NÃO VERIFICADO.
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda:** nenhum como herdeiro (8B.5).
- **Cartões RB-nnn (1; 0 com DDL):** por onda Onda 2: 1. RB-032 (M).
- **Falhas e lacunas que citam o sistema:** nenhuma (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Pedido de orçamento só por e-mail; `lead.criado` ao Singu [A CONSTRUIR].


---

### Brindes Sicoob V2

**Dossiê completo:** [sistemas/Brindes_Sicoob_V2.md](../sistemas/Brindes_Sicoob_V2.md)

**Papel (desenho-alvo do dono):** site que os clientes acessam, aqui as cooperativas do Sistema Sicoob. O gerente do PA (posto de atendimento) escolhe os brindes, o gestor de compras consolida e o pedido segue para o vendedor da Promo (dossiê §2). Hoje o código vai muito além de site: é um sistema comercial completo — orçamento, aprovação do cliente, pedido próprio (`sicoob_orders`), verba do PA, alçadas, arte, parcelas, NF anexada e envio — sem falar com o Champions. É o maior pedido paralelo fora do centro (dossiê §2, §3; V1-C-04).

**O que ele NÃO faz (fronteiras):**
- Não é dono do catálogo nem do preço: só lê do Promo Gifts V4 e é proibido por código de escrever lá (§2).
- Não é dono do cadastro de empresas e contatos: busca no Singu V2 (§2). Mas o código também grava, altera e apaga direto no banco do Singu (ver Entradas; V1-C-01).
- Pelo desenho-alvo, não deveria ser dono do pedido: quem é dono é o Promo Champions V2.1. Hoje **não entrega o pedido a nenhum outro sistema** (§2).
- Arte deveria ser do Promo Design; cobrança e NF do Promo Finance; envio da logística. Hoje o portal faz tudo isso sozinho, à mão (§7, §8).

**Quem usa:** lado Sicoob: Agente, Comprador PAC, Gerente PA, Gestor Singular (`comprador_singular`), Gestor de Compras. Lado Promo: vendedor da carteira Sicoob, supervisor comercial, dev (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://brindes-sicoob-v2.vercel.app (§1) |
| Repositório | `adm01-debug/Brindes_Sicoob_V2` (público) (§1) |
| Supabase | `cfmzkthhgliqelozlmwu`; lê também o banco do Promo Gifts `doufsxqlfjyuvxuezpln` e o do Singu `pgxfvjmuubtbowutlide` (§1) |
| Departamento dono | NÃO VERIFICADO ("a preencher"); pelo desenho, Comercial (carteira Sicoob) (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Catálogo e produto | Busca, filtros, coleções, favoritos, comparação, estoque, aviso de preço vencido (dados do Gifts) | [CONSTRUÍDO] (§3.1) |
| Ferramentas de venda herdadas do Gifts | Simulador de preço, kits, mockup por IA, Magic Up, assistente "Flow", voz | [CONSTRUÍDO] (§3.2) |
| Orçamentos do vendedor | Montar com empresa do Singu, recálculo no servidor, PDF, "Enviar ao cliente", follow-up, recompra | [CONSTRUÍDO, SEM TESTE] no código, 0 orçamentos em 30/11 (§3.3) |
| Alçada de desconto | Pedir aprovação de desconto acima do limite | [PARCIAL]: desligada para 100% dos vendedores (§3.3) |
| Aprovação pelo cliente | Cliente aprova ou recusa e assina pelo link público (nome, documento, assinatura desenhada, trilha de evidência) | [CONSTRUÍDO] (`quote-approval/index.ts:34-79`) — ponto de partida para a aprovação do cliente no Champions (§3.4; V1-C-02) |
| Pedidos Sicoob | Converter orçamento em pedido, pedir aprovação, aprovar, rejeitar, escalar à diretoria | [CONSTRUÍDO], 14 pedidos de teste (§3.5) |
| Verba do PA e alçadas | Verba mensal do PA (planejado, reservado, comprometido, consumido) e delegação | [CONSTRUÍDO], com defeito de fuso horário (§3.6) |
| Consolidação | Gestor Singular junta pedidos de vários PAs num lote para o vendedor | [CONSTRUÍDO] (§3.6) |
| Arte do pedido | Versões de arte e aprovação pelo aprovador Sicoob | [CONSTRUÍDO] (§3.5) |
| Financeiro, NF e envio do pedido | Parcelas, NF anexada e rastreio, tudo digitado à mão | [CONSTRUÍDO] manual, sem banco, Sefaz ou transportadora (§3.5) |
| Estrutura Sicoob | Centrais, cooperativas, singulares, PAs, centros de custo, convites | [CONSTRUÍDO] (§3.6) |
| Pedido "legado" (`/pedidos`) | Segunda máquina de pedido, herdada do Gifts | [PARCIAL]: rota ativa, nunca exercitada (§3.10, §8.2) |
| Avisos | E-mail (Resend) e Slack; canal WhatsApp na preferência | E-mail/Slack [CONSTRUÍDO]; WhatsApp [PARCIAL] (§6) |
| Admin, dev, QA e segurança | Usuários, papéis, conexões, RLS, telemetria | [CONSTRUÍDO] (§3.7) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Produtos, variações, estoque, gravação, preço | Edge `external-db-bridge` (só leitura, cache de 10 min) | [CONSTRUÍDO] | §6 Entradas |
| Entra/Sai | Singu V2 | Empresas e contatos do cliente | Edge `crm-db-bridge` | Leitura [CONSTRUÍDO, SEM TESTE]. Escrita [DEFEITO]: para papéis `admin`/`dev`, o portal grava, altera e apaga direto no banco do Singu (empresas, contatos, endereços, redes sociais, e-mails, telefones, clientes, fornecedores, transportadoras: `crm-db-bridge/index.ts:267-270,1280`; `_shared/portal-access-policy.ts:6,148-153`) — viola a regra do dono (o Singu é o dono do cadastro) | §6 Entradas; V1-C-01 |
| Entra | CNPJa | Dados de CNPJ | Edge `cnpj-lookup` | [CONSTRUÍDO] | §6 Entradas |
| Entra | Cliente (navegador) | Aprovação assinada | Edge `quote-approval` | [CONSTRUÍDO] | §6 Entradas |
| Sai | Cliente e usuários | Proposta, aprovação, mudança de status do pedido | E-mail via Resend | [CONSTRUÍDO, SEM TESTE] (chave em produção: NÃO VERIFICADO) | §6 Saídas |
| Sai | Aprovadores | Avisos de aprovação | Fila → e-mail (Resend) ou Slack | [CONSTRUÍDO] | §6 Saídas |
| Sai | Usuário | Aviso por WhatsApp | Fila de notificação | [PARCIAL]: sem envio real | §6 Saídas |
| Sai | Bitrix24 (via n8n) | Orçamento como negócio | `sync-quote-bitrix` | — (desligado na tela em 28/11/2026; as funções `sync-quote-bitrix` e `bitrix-sync` continuam publicadas e devem ser removidas no desligamento do Bitrix) | §6 Saídas; V1-C-05 |
| Sai | Champions, Supply, Design, Finance, Fast, Estoki, logística | Pedido | — | — (não existe nem no plano de 100 etapas) | §6 Saídas |
| Entra | Promo Gifts V4 | produtos ligados sozinhos à cor da cooperativa (ex.: verde) para a vitrine do portal | leitura do catálogo do Gifts | NÃO VERIFICADO (hoje o portal só tem `analyze-logo-colors`) | ~/Acervo-IA/projetos-claude/Ti01/GIFT STORE/docs/DOC_SISTEMA_AUTO_LINK_COR_CATEGORIA.md:1-30 · COB-C5 C5-GS-13 |

**Situação real hoje:**
- Em implantação. Exercitado em teste: 14 pedidos Sicoob de teste, o último de 16/10/2026, passando por todos os status (rascunho → entregue/concluído); nenhum orçamento no portal (`quotes` = 0) nem pedido legado (`orders` = 0) (06/12; V1-C-07). `profiles` 14, cerca de 10 usuários (30/11, §1).
- 146 rotas, 110 pastas de edge, 656 migrations, 244 tabelas, todas com RLS (§1, §3.8, §5).
- A Vercel publica a `main` sem esperar o CI. Não há homologação Supabase, o E2E autenticado não roda, 64 edges foram publicadas fora da lista de deploy (02/12) e o Sentry está desligado (§1, §8.7).
- Plano de 100 etapas: "as 1.000 subetapas permanecem pendentes" (§8.6).
- Defeitos conhecidos: alçada de desconto desligada, desconto em R$ que fura a alçada, PDF com total diferente do gravado, fuso UTC na verba e na validade, SLA de 48 h sem feriados (§8.4).

**Divergências entre o desenho-alvo e o código:**
- O portal tem **pedido próprio** (`sicoob_orders`) e não fala com o Champions, que é o dono do pedido (§2, §8.1).
- O orçamento usa um motor copiado do Promo Gifts, sem sincronia: o orçamento Sicoob não aparece no Gifts nem no Champions (§8.3).
- Arte, parcelas, NF e envio estão duplicados dentro do portal, em vez de passarem por Design, Finance e logística (§7, §8.1).
- Há duas máquinas de pedido no mesmo app (`orders` e `sicoob_orders`) (§8.2).
- A IA passa pelo Lovable AI Gateway (17 funções, todas pelo módulo comum `_shared/ai-usage`), não pelo Fator X (§6 Externas; V4-08).
- O portal grava direto no banco do Singu para papéis admin/dev (ver Entradas). Deve virar chamada à API do Singu (V1-C-01).
- O admin tem telas de cadastro de fornecedor e de variação/material de produto que tentam gravar no Gifts e são barradas pela ponte só-leitura (`useSuppliersManager.ts:303,306`; `useProductVariants.ts:69,77,85`; bloqueio em `Brindes_Sicoob_V2/supabase/functions/external-db-bridge/index.ts:484-485`). É trabalho não terminado: devem virar "abrir no Gifts/Singu" (o dono), não ser "consertadas" (V1-C-06).
- Restos do Bitrix: edges (`sync-quote-bitrix`, `bitrix-sync` ainda publicadas), tabelas `bitrix_*` e um mapa fixo de e-mail → ID do vendedor no Bitrix (§8.5; V1-C-05).

**Top lacunas para cumprir o papel:**
1. Ponte pedido Sicoob → Promo Champions, com o status voltando ao portal (§8.1).
2. Orçamento gerado ou espelhado no Promo Gifts V4 (§8.3).
3. Arte para o Promo Design, cobrança e NF para o Promo Finance, envio para a logística (§7).
4. Corrigir as regras com defeito: alçada, PDF e fuso (§8.4).
5. Terminar o desligamento do Bitrix (passos 2–11 dependem do dono) (§8.5).
6. Homologação, E2E e Sentry antes do piloto com compras reais (§8.6, §8.7).
7. Aviso por WhatsApp via Zapp Web V2 (§8.8).
8. Fechar a escrita direta no banco do Singu e trocar as telas de fornecedor/variação por "abrir no dono" (V1-C-01, C-06).

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Brindes Sicoob V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e robôs (DD-88):** sem quadro próprio no desenho de 06/12 (anexo de tarefas §2.8); avisos e tarefas pessoais pelo Zapp.
- **Acessos:** não está entre os 14 sistemas lidos no anexo de acessos §3.1 — NÃO VERIFICADO.
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda:** nenhum como herdeiro (8B.5).
- **Cartões RB-nnn (1; 0 com DDL):** por onda Onda 8: 1. RB-209 (P).
- **Falhas e lacunas que citam o sistema:** FA-02, FA-30 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - Ponte com o Bitrix (`sync-quote-bitrix`, `bitrix-sync` sem chamador) a desligar (RB-209); grava no Singu com papel admin/dev (Parte 2.3).


---

### Promo Brindes Premium V1

**Dossiê completo:** [sistemas/Promo_Brindes_Premium_V1.md](../sistemas/Promo_Brindes_Premium_V1.md)

**Papel (desenho-alvo do dono):** um dos sites que os clientes acessam: vitrine curada de presentes corporativos de alto padrão, com 8 produtos. Hoje é uma **prévia técnica** privada (sem indexação em buscadores) e não coleta leads (§1, §2).

**O que ele NÃO faz (fronteiras):**
- Não mostra preço ou estoque, não cria pedido, não tem conta de cliente e não envia e-mail nem WhatsApp (§2).
- Não escreve no Promo Gifts V4: só lê (§2).

**Quem usa:** ainda nenhum cliente (prévia técnica, lançamento adiado). Dono previsto: "Coordenação Comercial Premium", sem nomes definidos. O console `/operacoes` usa um token compartilhado (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://promo-brindes-premium-v1.vercel.app (prévia protegida) (§1) |
| Repositório | `adm01-debug/Promo_Brindes_Premium_V1` (§1) |
| Supabase | `whwloseshzraipljisqo` + `doufsxqlfjyuvxuezpln` (Gifts, só leitura) (§1) |
| Departamento dono | Coordenação Comercial Premium (prevista) (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Vitrine, coleções e produto | Home editorial, 6 coleções, busca e filtros, ficha do produto | [CONSTRUÍDO] (§3) |
| Briefing | Seleção + briefing; o arquivo só é baixado no navegador | [PARCIAL] (§3) |
| Console `/operacoes` | Catálogo, publicação, leads, limites | [CONSTRUÍDO] atrás de flag (§3) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | 9 campos de `v_products_public` | Script de sincronização (leitura) | [CONSTRUÍDO] | §6 |
| Sai | "Receptor comercial" (CRM não escolhido) | Briefing | Webhook HTTPS assinado | [A CONSTRUIR]: URL e segredo ausentes em produção | §6 |
| Sai | Promo Gifts V4 | Oportunidade → proposta | — | [A CONSTRUIR] | §6 |

**Situação real hoje:** lançamento comercial adiado (decisão de 23/09/2026). Plano de 200 etapas: 116 comprovadas, 41 parciais, 43 sem entrega. Último commit em 30/11/2026 (§1, §2, §8).

**Divergências entre o desenho-alvo e o código:** é um segundo site para o mesmo papel do Promo Brindes V1. Se for ligado, cria outra caixa de entrada de leads, também sem Champions e sem Singu. O repo tem 32 recomendações de aproveitar o V1 (§8).

**Top lacunas para cumprir o papel:**
1. Decisão do dono: fundir com o V1, encerrar ou manter como linha premium (NÃO VERIFICADO no acervo) (§8).
2. Receptor do briefing ligado ao Singu e ao Champions (§6).
3. Pendências bloqueadas: controlador LGPD, licença das imagens, aprovação dos 8 produtos, piloto (§8).

---

## 7. Plataforma e IA

### Fator X V2

**Dossiê completo:** [sistemas/Fator_X_V2.md](../sistemas/Fator_X_V2.md)

**Papel (desenho-alvo do dono):** é onde o agente de IA de cada sistema é criado, gerenciado e treinado. No código chama-se "Nexus Agents Studio": uma fábrica de agentes (montar, testar, publicar, medir custo e qualidade) (dossiê §0.1, §2). A única área de que ele é dono: agentes, prompts, memória e custos de IA (dossiê §8.3).

**O que ele NÃO faz (fronteiras):**
- Não é dono de cliente, fornecedor nem transportadora. Quem faz é o Singu V2 (dossiê §2, `regras-dominio.md`).
- Não é dono de colaborador nem de cargo. Quem faz é o Departamento Pessoal V3 (dossiê §2).
- Não é dono de produto nem de gravação. Quem faz é o Promo Gifts V4 (dossiê §2).
- Não é dono de orçamento, pedido nem comissão (Promo Champions V2.1), da conversa com o cliente (Zapp Web V2) nem de mockup e OS (Promo Design) (dossiê §2).
- Pelas regras do próprio repo, ele nunca cria tabela de cadastro: só espelha (dossiê §2, "Nunca").
- Antes de responder, o bot confere o telefone no DP V3 (colaborador) ou no Singu (cliente); número desconhecido recebe recusa padrão. Assunto financeiro e vale só para colaborador **ativo** (a Lia só para papel Financeiro ou Diretoria), com código no e-mail corporativo na 1ª conversa do mês. Toda resposta fica registrada (quem, o quê, quando). (fonte: …/claude-planos-execucao-E15.md:312, :699; …/claude-planos-execucao-E02.md:2761-2762; …/claude-planos-17-Revisao_exaustiva_v4.md:41-44 · COB-C5 C5-E3-04, C5-E1-23, C5-PL-12)

**Quem usa:** hoje o dono e agentes de engenharia (2 usuários medidos em 08/2026). Previsto: todos os departamentos. Papéis: `workspace_admin`, `agent_editor`, `operator`, `auditor`, `agent_viewer`. O RBAC (controle de acesso por papel) só vale na tela (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://fator-x-v2.vercel.app (`nexus.promobrindes.com.br` aparece no código; se está no ar: NÃO VERIFICADO) (dossiê §1) |
| Repositório | `adm01-debug/Fator_X_V2`, **público** (dossiê §1) |
| Supabase | `qdlnzopxrlsoljcrcmzv` (dossiê §1) |
| Departamento dono | Não definido ("a preencher"); na prática TI/Diretoria (dossiê §1) |

**Funcionalidades por módulo:** (nenhuma tem execução de negócio registrada; as marcas seguem o dossiê, que classificou por "código ligado" — se cada módulo já foi exercitado de ponta a ponta: NÃO VERIFICADO; dossiê, aviso inicial)
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Agentes (`/agents`, `/builder/:id`, versões, traces, `/chat`) | Criar, configurar em 15 abas, versionar, testar e conversar com o agente | [CONSTRUÍDO] (`/agents/new` e detalhe [PARCIAL]) (§3.4) |
| Ciclo de publicação | Agente passa de rascunho → teste → homologação → produção → aposentado | [CONSTRUÍDO] (§4) |
| Workflows e orquestração (`/workflows`, `/automation`, `/orchestration`, `/routing`) | Encadear agentes, automações e escolher qual agente atende cada canal | [PARCIAL] (§3.4) |
| Super Cérebro, memória e RAG (`/brain`, `/memory`, `/knowledge*`) | Memória da empresa (fatos, entidades, busca em documentos) para os agentes | [CONSTRUÍDO] / [PARCIAL] (§3.4) |
| Oráculo (`/oracle`) | Várias IAs deliberam sobre uma pergunta | [CONSTRUÍDO] (§3.4) |
| Avaliação e testes (`/agent-evals`, `/arena`, experimentos) | Medir a qualidade dos agentes | [CONSTRUÍDO]; `/prompts/experiments` grava dado inventado [PARCIAL] (§3.4, §8.1) |
| Custos de IA (`/billing`, `/budgets`, `/llm-cost-by-caller`) | Gasto por agente e por quem chama | [CONSTRUÍDO] (§3.4) |
| DataHub (`/datahub`, 10 abas) | Visor ao vivo de 4 bancos de outros sistemas (Singu, Gifts, RH antigo, WhatsApp antigo); também tem telas para editar, criar e apagar registros neles | [PARCIAL]: 5 abas chamam ações que não existem (erro 400) (§3.2); a edição é [DEFEITO] (ver Saídas; V4-01) |
| CRM próprio (`/crm`) | Negócios, contatos, empresas, ICP e cadências espelhados do Bitrix24 | [PARCIAL]: alimentação quebrada (§3.3) |
| Canais (WhatsApp Meta/Twilio, OpenClaw, Slack, widget de site) | Agente recebe e responde mensagens | [PARCIAL] (§6.1, §6.2) |
| Mockup de produto (edge `product-mockup`) | Aplica logo em foto de produto | [PARCIAL]: sem tela (§3.5) |
| Voz, visão, navegador, computer use | Agentes de voz e automação de tela | misto: `/voice-agents` [CONSTRUÍDO], `/voice` e `/vision` [A CONSTRUIR] (§3.4) |
| Observabilidade, segurança, LGPD, administração | Monitorar, auditar, controlar acesso | [CONSTRUÍDO] / [PARCIAL] (§3.4) |
| 32 modelos de agente por squad | Closer, Cotador, Compras, Logística, Financeiro, RH etc. | [A CONSTRUIR]: carregados por migration em 01/12; se a migration foi aplicada: NÃO VERIFICADO (§0.9, §8.1) |
| Bots de sistema | só o Fator X cria bot: Lia (dúvidas financeiras dos colaboradores; só lê o Finance, nunca grava), bot de vale, atendimento inicial (qualifica lead novo e entrega ao vendedor; transcreve áudio; informa ao cliente o status do pedido pela linha do tempo do Champions e o rastreio do Loggi; manda a 2ª via do boleto) e respostas automáticas da cadência (fonte: ~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-execucao-E15.md:312, :441, :699, :915; …/claude-planos-execucao-E02.md:2761-2762 · COB-C5 C5-E3-04, C5-E1-23, C5-PL-12) | [A CONSTRUIR] (plano FX-02/03/05/07, FI-50) |
| Orçamento de IA estourado | prioridade: 1º atendimento transacional (vale, Lia, resposta a cliente), 2º classificação operacional, 3º cadência e marketing, 4º relatórios; alerta à TI com 80% do orçamento do sistema; o usuário é avisado com 80% da cota e cortado em 100% (fonte: …/claude-planos-execucao-E15.md:915 · COB-C5 C5-E3-04) | [A CONSTRUIR] (plano FX-07) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Singu V2 | Empresas (clientes, fornecedores, transportadoras), contatos | Leitura direta de banco (edge `datahub-query`, chave anon) | [PARCIAL] (variáveis em produção: NÃO VERIFICADO) | §6.1 |
| Entra | Promo Gifts V4 | Produtos, variantes, gravação, preço de gravação | Leitura direta de banco | [PARCIAL] | §6.1 |
| Entra | RH antigo `hncgwjbzdajfdztqgefe` (não é o DP V3) | Colaboradores, cargos, ponto | Leitura direta de banco | [DEFEITO]: aponta para banco errado (`datahub-query/index.ts:54,184,1264`) | §0.4, §6.1 |
| Entra | Departamento Pessoal V3 | Colaborador e cargo | Nenhum | [A CONSTRUIR] | §6.1 |
| Entra | Zapp Web V2 (no código: WhatsApp antigo `rhqfnvvjdwvnulxybmrk`) | Contatos e mensagens | Leitura direta de banco legado | [DEFEITO]: lê o banco legado "backupgiftstore", não o do Zapp (`datahub-query/index.ts:55,197-202,1263`) | §6.1; V3-C-12 |
| Entra | Bitrix24 | Negócios, contatos, empresas, leads | Webhook + REST + OAuth | [DEFEITO] (dossiê: OAuth com 4 falhas) | §6.1 |
| Entra | Sales Machine V1 | Pedido para rodar agente, teste rápido, consulta ao Cérebro | Chamada REST às edges | [PARCIAL] (config. em produção: NÃO VERIFICADO) | §6.1 |
| Sai | Singu V2, Promo Gifts V4, RH antigo `hncgwjbzdajfdztqgefe` e WhatsApp antigo `rhqfnvvjdwvnulxybmrk` | Edição, criação e exclusão de registros (editar em lote até 100) | Edge `datahub-query` | [DEFEITO]: telas para editar, criar e apagar cadastros direto nos bancos dos donos (`datahub-query/index.ts:704,781,844,877`); confere só login, sem papel; não registra quem alterou. Conecta com variáveis `SUPABASE_ANON_KEY_*`: com a chave pública os bancos recusam a gravação, então se grava de fato é NÃO VERIFICADO. Contraria a regra "só espelha" | §6.2; V4-01 |
| Sai | Sales Machine V1 | Texto gerado pelo agente | Resposta HTTP | [PARCIAL] | §6.2 |
| Sai | Cliente por WhatsApp | Respostas automáticas | `whatsapp-outbound`, `whatsapp-router` | [PARCIAL] | §6.2 |
| Sai | Bitrix24 | Criar negócio, contato, tarefa | `bitrix24-api` | [PARCIAL] | §6.2 |
| Sai | Clientes de IA externos (MCP) | Dados do DataHub | `datahub-mcp-server` | [DEFEITO]: lê o próprio banco, onde essas tabelas não existem | §3.2, §6.2 |
| Sai | Champions, Supply, Loggi, Finance, DP, Lux, Design, Zapp | Agentes de IA | — | [A CONSTRUIR] (Parte 9, onda 5: IA de cada sistema no Fator X); hoje 0 referências no código deles | §6.2 |

**Situação real hoje:**
- Banco em implantação: em 16/08/2026, 5 de 215 tabelas com registros e 2 usuários; em 02/12/2026, 25 tabelas com registros e 26 rotinas agendadas ativas (dossiê aviso inicial; `ESTADO-ATUAL.md` §2.2, §4).
- Nenhuma funcionalidade de negócio tem execução registrada ainda (dossiê aviso inicial).
- Deploy: merge na `main` publica o site na Vercel (6 deploys `READY` em 02/12); as 88 edges (rotinas no servidor) sobem por workflow (§1).
- Único sistema que chama o Fator X: Sales Machine V1 (§0.7).
- Dos 32 agentes do plano, nenhum foi publicado ainda; o piloto Closer + Cotador não começou (§8.1).
- O repositório é público e seu histórico já teve chave de serviço (§8.1).

**Divergências entre o desenho-alvo e o código:**
- O DataHub tem **telas para editar, criar e apagar** cadastros direto nos bancos do Singu (clientes, fornecedores, transportadoras), do Gifts (produtos), de um RH antigo e de um banco antigo de WhatsApp (`datahub-query/index.ts:704,781,844,877`). Confere só se a pessoa está logada, sem checar o cargo, e não registra quem alterou. Se a gravação chega ao banco depende da chave guardada no Fator X (NÃO VERIFICADO; com a chave pública, os bancos recusam). Ação: tirar editar, criar e apagar do DataHub já (vira só consulta + botão "abrir no dono") (§0.3, §3.2; V4-01).
- Colaborador vem de um projeto de RH antigo, não do DP V3 (§0.4).
- Há um CRM próprio (`crm_companies`, `crm_contacts`, `crm_deals`, cadências) copiado do Bitrix24. Ele concorre com Singu, Champions e Sales Machine, e depende do Bitrix24, que será aposentado (§0.6, §8.2).
- O WhatsApp é próprio (Meta/Twilio e autorresposta OpenClaw), fora do Zapp Web V2. A ligação Zapp → Fator X é [DEFEITO]: o DataHub lê um banco de WhatsApp legado, não o do Zapp (§8.2; V3-C-12).
- Não há espelho de Singu, Gifts nem DP: as abas "Sync" e "Identity" dão erro 400 (§0.5).
- Fora o Sales Machine, nenhum sistema usa o Fator X: cada um chama a própria IA (ex.: Lovable AI no Brindes Sicoob e no Match) (§0.7; dossiês Brindes Sicoob §6 e Match §3.6). Contagem de 06/12 (V4-08), sem o Fator X: **126 funções** chamam a IA direto e **216** contando as que passam por um módulo comum de IA do próprio sistema (critério: pasta de função com endereço de provedor de IA, ou que importa módulo `_shared` de IA com esse endereço). Maiores: Champions 47, Singu 33, Hello 22, Finance 18, Gifts 17, Sicoob 17. **Atalho:** em Champions, Gifts, Sicoob, Supply, Design, DP e Visão a IA já passa por um módulo único; trocar esse módulo para o Fator X migra 105 funções de uma vez. Este número substitui o antigo "179".
- **Agentes fora do Fator X (a absorver):** na VPS, o **OpenClaw** tem 6 agentes por departamento (Administração, Comercial, Financeiro, Compras, Artes, Logística), com memória própria e cérebro DeepSeek, e plano de WhatsApp com número diferente da `wpp2`; o **Hermes** é agente de operação de TI pelo Slack; a stack do **Typebot** existe parada. Pelas regras do dono (plano-D22, plano-D27), todo agente nasce no Fator X e todo WhatsApp passa pelo Zapp: os agentes do OpenClaw viram agentes do Fator X, o OpenClaw fica só como gateway e o número próprio não é ligado fora do Zapp. (fonte: `OPEN CLAW - VPS/PROJETO.md:27,39,86`; `HERMES AGENT - VPS/PROJETO.md:23-24,31`; `claude-planos-00-README.md:254`; `claude-planos-16-Sistemas_na_VPS.md:187-188` — COB-C5 C5-IF-07)

**Top lacunas para cumprir o papel:**
1. Criar o meio para cada sistema usar os agentes do Fator X (hoje só o Sales Machine usa) (§0.7).
2. Tirar já do DataHub editar, criar e apagar nos bancos de Singu, Gifts, RH antigo e WhatsApp antigo (vira só consulta + "abrir no dono") (§3.2; V4-01).
3. Apontar colaborador e cargo para o DP V3, e contatos/mensagens para o banco do Zapp; hoje os dois vêm de bancos antigos (§6.1; V3-C-12).
4. Implementar o espelho por rotina (Singu, DP, Gifts) e as ações que faltam, ou remover as abas que dão erro (§8.1).
5. Desligar o CRM espelhado do Bitrix e as cadências duplicadas com o Sales Machine (§8.2).
6. Fazer o WhatsApp dos agentes passar pelo Zapp Web V2 (§8.2).
7. Pôr em produção o piloto Closer + Cotador (§8.1).
8. **Assistente do closer ("Clara") [A CONSTRUIR]:** lembra compromissos e tarefas; sugere produto pelo histórico de compra do cliente e dos concorrentes dele, por tema (Sipat, Dia das Mulheres, tempo de casa, ecológico), público, verba e categoria; filtra o catálogo por cor, preço e estoque; lembra clientes parados e recompras sazonais; prevê quem tende a fechar. Dores que resolve: orçamento rápido, achar produto e fornecedor, custo de personalização, frete em prazo curto. (fonte: `40 - SISTEMAS\Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\…\01 - Especialista - Vendas - Gestão de Clientes - Closer\` · COB-C4 X01)
9. **Fase 1:** Closer, Transporte e Logística, Compras, SDR, Artes, Financeiro, RH/DP, Inteligência Comercial. **Fase 2:** Gravação, Manuseio e Embalagem, TI, Triagem. **Fase 3:** processos/RPA, importação, tributário, direito trabalhista, recrutamento, auditoria e controladoria, marketing. (fonte: `40 - SISTEMAS\Fator X\01 - Ideias e Requisitos\…\00 - Listagem de Especialistas - Agentes de IA 2.xlsx` · COB-C4 X02)
10. **Agente do centro de custos [A CONSTRUIR]:** lê os extratos OFX de todas as contas e CNPJs, classifica pela lista fechada do Finance, aponta lançamento duplicado e pagamento em duplicidade do mesmo pedido, e gera relatórios por período, conta, centro de custo, CNPJ, fornecedor, cliente e pedido. A pessoa só baixa e sobe o extrato do dia. (fonte: `40 - SISTEMAS\Fator X\01 - Ideias e Requisitos\…\Especialista - Financeiro - Centro de Custos.docx` · COB-C4 F11)

#### Complemento v1.3 — tarefas, robôs, acessos, n8n, cartões e falhas (Fator X V2)

Fontes: `anexos/TAREFAS-KANBAN-CALENDARIO.md` (§0, §2.8, §3), `anexos/AUTOMACAO-POR-ETAPA.md` §3, `anexos/GESTAO-DE-ACESSOS.md` §3.1/§5, Parte 8-B §8B.5 (inventário n8n), `anexos/PLANO-REPLICACAO-BITRIX.md` (RB-nnn), `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` (FA-nn). Código conferido em `origin/main` de 06/12/2026.

- **Tarefas, kanban e robôs (DD-88):** sem quadro próprio no desenho de 06/12 (anexo de tarefas §2.8); avisos e tarefas pessoais pelo Zapp.
- **Acessos hoje (anexo de acessos §3.1):** Papéis: **papéis como dados** (`roles` com key, level, is_system, is_active) + `user_roles` por workspace; Função de checagem no banco: `user_has_permission(user, workspace, key)`; Confere se está ativo: não (ignora `roles.is_active`); Recorte: dono / workspace; Guarda na tela: `ProtectedRoute(permission)`, `useRBAC`; Permissões finas: `permissions('modulo.acao')` + `role_permissions`; Auditoria: particionada + gatilho; Papel no cadastro: **todo cadastro vira admin do próprio workspace**. Riscos: R6 (§5).
- **Acessos no alvo:** recebe `acesso.provisionar`/`acesso.alterado`/`acesso.revogar` do DP V3 e aplica nas três camadas (RLS por `acesso_pode`, tela, robôs) com o componente `promo-acessos` (anexo de acessos §4.2, §4.9) **[A CONSTRUIR]**.
- **Fluxos n8n que herda (8B.5):** 2 como herdeiro principal (1 ativos, 1 desligados, 0 arquivados) e 17 como herdeiro secundário ou canal. Ativos: 106 · ChatBot Joaquim com IA e Bitrix24 [PARCIAL]. Desligados/arquivados (pos): 237.
- **Cartões RB-nnn (2; 0 com DDL):** por onda Onda 7: 1, Onda 8: 1. RB-192 (M); RB-208 (P).
- **Falhas e lacunas que citam o sistema:** FA-01, FA-04, FA-06, FA-14, FA-22, FA-23, FA-32, FA-33, FA-43 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` §3).
- **Estado do código (06/12/2026), com evidência:**
  - DataHub edita cadastros do Singu/Gifts com a chave guardada (Parte 2.3) **[DEFEITO]**; CRM próprio a apagar (FA-14).


---

### promo-tarefas (componente comum de tarefas, kanban, calendário e robôs)

**Repositório:** `adm01-debug/promo-tarefas` (privado, criado em 06/12/2026 22:19 UTC; clone `~/projetos/promo-tarefas`). Versão `0.3.1` (`VERSION`, `origin/main` `6090035`).

**Papel (decisão do dono DD-88 e DEC-01, 06/12/2026):** fonte única do módulo de **tarefas, kanban, calendário e robôs por etapa** de todos os sistemas. Cada colaborador vê as tarefas no sistema que usa (Finance, Supply, Design, Fast — quadros Gravação e Manuseio —, Estoki, Loggi, Champions, DP V3) e também no **Zapp Web V2** ("Minhas tarefas", cópia editável; o sistema dono vence sempre). Avisos saem pelo Zapp. O Task Gifts só lê tarefas concluídas para dar pontos (`anexos/TAREFAS-KANBAN-CALENDARIO.md` §0).

**Como é compartilhado:** cópia versionada em `src/vendor/promo-tarefas/` de cada sistema, com arquivo de trava (versão + hash); a checagem `scripts/check-promo-tarefas.mjs` reprova edição local; o banco fica atrás de um adaptador (`src/adapter.ts`, `src/adapters/`) — `README.md` do repositório. Não é pacote npm (projetos Lovable/Vercel e Actions sem orçamento: anexo de tarefas §2.1).

**O que já está construído (06/12/2026, `origin/main` `6090035`):**
- PR #1 (mesclada 22:39 UTC): módulo Tarefas extraído do Zapp Web V2 (`Zapp_Web_V2@57724297`) sem mudar comportamento — `src/components/tasks/**`, `src/hooks/tasks/**`, adaptador de referência para `conversation_tasks`; 91 arquivos de teste no repositório (RB-001) **[CONSTRUÍDO]** (testes herdados do Zapp; execução no CI do repositório novo: NÃO VERIFICADO).
- PR #2 (mesclada): migration-modelo `sql/promo_tarefas_modelo.sql` (`tarefas`, quadros, colunas, checklist, comentários, anexos, eventos, regras, inbox + `acesso_usuario` — liga o login ao colaborador do DP V3; `tarefas_meu_colaborador_id()` devolve nulo para conta inativa ou vencida (sem acesso), decisão técnica de 06/12 (`README.md:51`, `sql/promo_tarefas_modelo.sql:46`); GRANT + RLS + policy juntos) e edges `edge/tarefas-inbox`, `edge/tarefas-api` com as 3 travas contra duplicata (RB-003) **[CONSTRUÍDO, SEM TESTE]** (testes em `edge/testes/modelo.test.ts` contra Postgres descartável; nenhum sistema adotou).
- PR #3 (mesclada 22:55 UTC): kit de eventos — `sql/promo_eventos_modelo.sql` (outbox, entregas, `evento_inbox`), `edge/eventos-despachante` (assinado, com retentativa) e `edge/eventos-inbox` (recebedor sem duplicar) (RB-004) **[CONSTRUÍDO, SEM TESTE]** (testes em `edge/testes/eventos.test.ts`; primeira adoção na PR Finance #777, aberta).
- PR #4 (mesclada 22:58 UTC): `scripts/vendor-sync.mjs --pastas` escolhe as pastas que cada sistema recebe (teste `scripts/vendor.test.mjs`).
- **[A CONSTRUIR]:** as 4 peças de outros sistemas (colunas configuráveis do Champions, prazo e alerta do Supply, checklist do DP V3, limite por coluna e raias do Fast — RB-002); motor de robôs por etapa (RB-218/RB-222); calendário com feriados do DP V3 (RB-005; PR DP #1045 aberta); sincronia com o Zapp (§2.4 do anexo); adoção em cada sistema (Onda 0 a 8 do anexo RB); desligamento das pontes (RB Onda 8: 3 cartões).

**Cartões RB-nnn do repositório (7):** RB-001, RB-002, RB-003, RB-004 (kit de eventos assinados), RB-218/RB-222 (motor de robôs) e os de corte da Onda 8 (`anexos/PLANO-REPLICACAO-BITRIX.md`, sigla PT).

**Falhas que o componente precisa evitar:** FA-18 (contrato de eventos fora do padrão) e FA-36 ("pronto" sem prova).

### promo-acessos (componente comum de acessos, a construir)

**Papel (proposta do anexo de acessos, para o dono decidir — §6, 5 decisões):** a matriz "estilo Bitrix, melhorado" (papel × sistema × tipo de cartão × funil × etapa × ação × nível) é editada numa tela única no **DP V3** ("Central de Acessos"); cada sistema recebe `acesso.provisionar`, `acesso.alterado`, `acesso.revogar` e `acesso.matriz.publicada` e aplica em três camadas: banco (função `acesso_pode`, RLS), tela (`useAcesso()`) e robôs/travas (`anexos/GESTAO-DE-ACESSOS.md` §0, §4.2, §4.5, §4.9).

**Como é compartilhado:** mesmo modelo do `promo-tarefas` — fonte única, cópia versionada em cada sistema: migration-modelo (`acesso_usuario`, `acesso_permissao`, `acesso_auditoria`, `acesso_pode(...)` com `SECURITY DEFINER` e `SET search_path`), receptor `acesso-sync` e gancho de tela. A tabela `acesso_usuario` já está na migration-modelo do `promo-tarefas` (PR #2).

**Estado:** **[A CONSTRUIR]** — não há repositório. Base a reaproveitar: matriz JSON + gerador + teste do Champions, `controle_acesso` do DP V3, prazo (`expires_at`) do Lalamove, SCIM do Supply e Finance (anexo de acessos §3.3). Hoje só 3 de 14 sistemas conferem no banco se a pessoa está ativa (anexo §3.1; FA-07).

### Cérebro

**Dossiê completo:** [sistemas/Cerebro.md](../sistemas/Cerebro.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** memória de conhecimento das IAs do dono, guardando decisões, sistemas, fornecedores, clientes e glossário. **Não é sistema de negócio** (dossiê, aviso inicial; §2). Não confundir com o "Super Cérebro", que é um módulo do Fator X V2.

**O que ele NÃO faz (fronteiras):** nada do fluxo comercial ou operacional. Na prática, a memória hoje está no Acervo-IA e no graphify (NÃO VERIFICADO se o vault é alimentado depois de 26/09/2026) (§2).

**Quem usa:** os assistentes de IA do dono (dossiê, aviso inicial).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | Worker Cloudflare MCP; URL não informada no dossiê |
| Repositório | `adm01-debug/claude-cerebro`, `claude-cerebro-mcp`, `cerebro-quartz` (último commit 26/09/2026) (§1) |
| Supabase | nenhum (§1) |
| Departamento dono | não informado no dossiê |

**Funcionalidades / gerações:** (1) Qdrant "promobrindes_brain", ~18.700 trechos: se ainda está no ar, NÃO VERIFICADO. (2) Vault Obsidian + MCP com 16 ferramentas + site Quartz: [CONSTRUÍDO]. (3) "Cérebro" como apelido do modelo do Hermes (§1).

**Entradas e saídas:** Qdrant Cloud [PARCIAL] (geração antiga); GitHub + Cloudflare Vectorize [CONSTRUÍDO]; nenhuma integração com sistemas de negócio (§3).

**Situação real hoje:** repositório ativo até 26/09/2026; endpoint MCP público com chave opcional (§1, §3).

**Divergências / lacunas:** pode servir de **fonte** para o manual (glossário de IDs, decisões) (§4). Decidir se ele continua ou se o Acervo-IA o substitui (§2).

---

## 8. Descontinuados ou fora do fluxo

### Sales Machine V1

**Dossiê completo:** [sistemas/Sales_Machine_V1.md](../sistemas/Sales_Machine_V1.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): motor de prospecção ativa com IA. Decide quando, por qual canal e com que mensagem contatar cada decisor (cadência 1:1 e envio em massa), com consentimento (LGPD) e limites diários. Pela decisão plano-D21 (26/11), o motor é levado para dentro do Promo Champions e o envio passa a ser só pelo Zapp Web V2; como app separado, está em fim de vida (§2).

**O que ele NÃO faz (fronteiras):**
- Descobrir empresas → Promo Lux V2 / Singu V2; cadastro mestre → Singu V2 (§2).
- Orçamento → Promo Gifts V4; pedido → Promo Champions V2.1 (§2).
- Enviar mensagens: pede ao Singu no código; ao Zapp Web V2 no desenho aprovado (§2).

**Quem usa:** Admin (dono da operação), Operator (SDR / gestor de prospecção), Viewer (liderança) (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | Vercel `sales-machine-v1` (`https://sales-machine-v1.vercel.app`); endereço real NÃO VERIFICADO; crons chamam a URL de preview do Lovable (§1) |
| Repositório | `adm01-debug/Sales_Machine_V1`; último commit `a46c962` em 01/12/2026 (§1) |
| Supabase | `twkajyybcwvideusutsb` (sem acesso nesta análise) (§1) |
| Departamento dono | Comercial (SDR / gestor de prospecção) (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Prospecção | Lista empresas ICP do Lux e enfileira lotes de até 200 numa campanha (§3.1) | [PARCIAL] (chamada ao Lux incompatível) |
| Campanhas 1:1 e aprovações | Cadência por preset, canais, fila de mensagens da IA para aprovar (§3.1) | [CONSTRUÍDO, SEM TESTE] código |
| Worker da cadência (`tick-cadence`) | Avança cada alvo: consentimento → IA → aprovação → envio (§3.2) | [PARCIAL] (sem cron agendado) |
| Jornadas, audiências e envio em massa | Editor de jornadas, audiências por regra, campanhas de marketing (§3.1, §3.2) | [CONSTRUÍDO, SEM TESTE] código |
| Formulários de captura | Formulário público com confirmação dupla (double opt-in) (§3.1) | [CONSTRUÍDO, SEM TESTE] código |
| Compliance e consentimento | Termos proibidos por nicho, opt-out por "pare", descadastro em 1 clique (§3.1, §3.2) | [CONSTRUÍDO, SEM TESTE] código |
| Entregabilidade e orçamento por canal | Saúde dos remetentes, limite diário, custo por canal (§3.1) | [CONSTRUÍDO, SEM TESTE] código |
| Empresas e contatos | Só mapa de ids; dados lidos no Lux/Singu (§3.1, §3.3) | [PARCIAL] |
| Rastreio e alertas | Pixel de abertura, clique, alertas operacionais (§3.2) | [CONSTRUÍDO, SEM TESTE] código (rastreio forjável) |
| Avaliação da IA (evals) | Casos de teste para a IA do Fator X (§3.1) | [CONSTRUÍDO, SEM TESTE] código |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Lux V2 | Empresas ICP, decisores, eventos | API + webhook | [DEFEITO] (cabeçalho, caminho e formato incompatíveis) | §6; `lux.server.ts:23-47`; `webhooks/lux.ts:5-8,22` |
| Sai | Singu V2 | Pedido de envio WhatsApp/SMS/e-mail | edges do Singu (`evolution-api`, `send-sms-campaign`, `sequence-processor`) | [PARCIAL] (`singu_id` nunca preenchido) | §6 |
| Entra | Singu V2 | Respostas, "pare", bounces | webhooks `singu`, `singu-bounce` | [PARCIAL] (emissor NÃO VERIFICADO) | §3.2, §6 |
| Sai/Entra | Fator X V2 | Texto gerado por agente de IA | REST + webhook `fatorx` | [PARCIAL] (produção NÃO VERIFICADA) | §6; Fator X dossiê §6 |
| Sai/Entra | Fuxico V2 | Link/pixel rastreado; abertura e clique | REST + webhook `fuxico` | [PARCIAL] (só se configurado) | §6 |
| Sai | Promo Champions V2.1 | Lead quente (handoff) | — | [A CONSTRUIR] (sem endpoint) | §6, §8 |

**Situação real hoje:**
- Exercício em produção NÃO VERIFICADO: nenhum acesso ao banco de produção (MCP com erro 401) (§ cabeçalho).
- 45 migrations, 3 delas nunca aplicadas; 36 tabelas; 4 crons declarados (§1, §3.2).
- 478 testes, 61 falhando; sem CI de lint/teste/typecheck (§1, §8).
- Nenhum código grava o estado "respondeu" nem faz handoff ao Champions (§4).

**Divergências entre o desenho-alvo e o código:**
- Envia pelo Singu, que usa a Evolution direto; o desenho manda enviar só pelo Zapp Web V2 (§8, ZA-01).
- Continua app separado, embora plano-D21 mande portar o motor para o Champions (CH-50..63). O porte **não começou**: o Champions não tem nenhuma referência ao Sales Machine. E o Champions já tem motor de cadência próprio (`auto-enroll-cadence`, `process-cadence-tasks`, `sequence-runner`, `sequence-enroll`, `sequence-record-reply`, `sequence-ab-promote`): portar é juntar dois motores (§8; V1-A-15).
- Cadência duplicada: Champions, Fator X (`crm_cadences`) e Lux (campanhas) também têm (§2; Fator X dossiê §8).

**Top lacunas para cumprir o papel:**
1. Decidir qual motor de cadência fica (o do Champions ou o do Sales Machine) e o que do Sales Machine vai para ele — consentimento LGPD, limites diários, aprovação da mensagem da IA; depois executar o porte plano-D21 e decidir quando desligar o app (§2, §8; V1-A-15).
2. Criar o handoff do lead quente para o Champions (RF-09) (§8).
3. Agendar o cron do `tick-cadence` e aplicar as 3 migrations pendentes, se o app continuar até o porte (§8).
4. Mostrar o aviso de mensagem escrita por IA na 1ª mensagem (regra 8, sem implementação) (§8).

---

### Brindes Web V1 (BrindesHub)

**Dossiê completo:** [sistemas/Brindes_Web_V1.md](../sistemas/Brindes_Web_V1.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** marketplace público de **empresas de brindes de terceiros** (modelo freeshop.com.br). Cada anunciante cadastra os próprios produtos e recebe leads no próprio painel. A receita prevista vem de planos de anunciante: Free, Pro (R$ 149/mês) e Premium (R$ 399/mês). É um **negócio à parte**, não o canal de vendas da Promo (§2).

**O que ele NÃO faz (fronteiras):**
- Não envia pedido nem orçamento a nenhum sistema da Promo (Champions, Gifts, Singu, Lux, Zapp) (§2, §6).
- Não usa o catálogo da Promo: os produtos são dos anunciantes (§2).
- Não tem checkout, pagamento nem cobrança de plano: a contratação é por `mailto:` (§2).

**Quem usa:** comprador (público, sem login), empresa anunciante (`company_owner`) e admin do portal (moderação). O cargo do admin não foi verificado (§1, §7).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://brinde-gallery.lovable.app (domínio `brindeshub.com.br`: NÃO VERIFICADO) (§1, §8) |
| Repositório | `adm01-debug/Brindes_Web_V1` (público, ligado ao Lovable) (§1) |
| Supabase | `styrwgbaiexckidrmnha` (§1) |
| Departamento dono | NÃO VERIFICADO ("a preencher") (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Vitrine pública com SEO | Busca com filtros, categorias, empresas, páginas por data, evento, público e kits; 7 sitemaps | [CONSTRUÍDO, SEM TESTE] no código; catálogo público ainda sem produto publicado (§3.1) |
| Demanda | Carrinho de orçamento com várias empresas (gera 1 lead por empresa), amostra, perguntas, avaliações | [CONSTRUÍDO] (§3.2) |
| Chat comprador × anunciante | Conversa em tempo real com anexos | [CONSTRUÍDO] (§3.2) |
| Painel do anunciante | Produtos (com moderação), leads, mensagens, perguntas, perfil | [CONSTRUÍDO] (§3.3) |
| Painel admin | Moderar empresas, produtos e avaliações; planos e destaque; observabilidade | [CONSTRUÍDO] (§3.4) |
| Busca semântica | Busca por significado (pgvector) | [PARCIAL]: falta quem gere os dados da busca e quem a chame (§6) |
| Planos pagos | Pro e Premium | [PARCIAL]: só `mailto:`, sem pagamento (§2) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Navegador | Relatórios de CSP e Web Vitals | Rotas `/api/public/hooks/*` | [CONSTRUÍDO] | §6 |
| Sai | Anunciante | Lead | Tabela `leads` + notificação interna | [CONSTRUÍDO] | §6 |
| Sai | Buscadores | URLs para indexar | IndexNow (rotina diária) | [CONSTRUÍDO] desde 02/12/2026 | §6 |
| Sai | Sistemas da Promo | Lead / pedido | — | — (não existe nem no plano: o sistema não consta da arquitetura aprovada) | §6 |

**Situação real hoje:**
- Em implantação: 12 produtos cadastrados, todos pendentes de moderação e sem imagem (02/12/2026); por isso o catálogo público ainda não mostra produto (§1).
- Em 02/12/2026 a produção dava erro 500 porque o backend apontava para um projeto Supabase inexistente. Foi corrigido pelo PR #4 (commit `9fec685`, 04/12) (§1, §8).
- Ação do dono pendente: trocar `service_role` e a senha do banco, que ficaram expostas num arquivo versionado (§8).

**Divergências entre o desenho-alvo e o código:** o sistema não consta da arquitetura aprovada. Se a Promo anunciar nele, os leads ficam presos no `/painel/leads` e não chegam ao Singu, ao Promo Lux nem ao Champions (§7, §8).

**Top lacunas para cumprir o papel:**
1. Decisão de negócio: o portal entra no ecossistema? Se sim, falta a ponte `leads` → Singu / Promo Lux (§8).
2. Trocar as credenciais expostas (§8).
3. Moderar os 12 produtos e subir as fotos (§8).
4. Cobrança dos planos e e-mail transacional ao anunciante (§8).

---

### People Hub V2 e My Place V2

**Dossiê completo:** [sistemas/People_Hub_V2.md](../sistemas/People_Hub_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): os dois foram "absorvidos" pelo Departamento Pessoal V3. O People Hub era o RH estratégico (avaliação, OKR, 1:1, PDI, sucessão, carreira, clima). O My Place era o autoatendimento do colaborador (ponto, férias, holerite, pedidos) (§1, §2). Decisão do dono (plano-D26/RN-31, 25–26/11): os dois entram no DP V3 sem perder nenhuma função e só são desligados depois de 100% de paridade conferida (V5-43).

**O que ele NÃO faz (fronteiras):**
- Nenhum dos dois faz folha, eSocial ou admissão legal (isso é do DP V3) (§2).
- Nenhum dos dois é consumido por outro sistema (grep) (§2).

**Quem usa:** papéis admin, gestor, colaborador (People Hub) e admin, gestor, user (My Place). Usuários reais: NÃO VERIFICADO (§5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://people-hub-v2.vercel.app e https://my-place-v2.vercel.app (HTTP 200 em 06/12) |
| Repositório | `adm01-debug/People_Hub_V2` e `adm01-debug/My_Place_V2` (privados, não arquivados) |
| Supabase | People Hub `smcbyapunlwwukpoixrj`; My Place oficial `twdechwttlqtmmfzwapc`, mas o `config.toml` aponta `pwxaijahjuxnusrlkgic` (divergência) |
| Departamento dono | Departamento Pessoal e RH (pasta absorvida pelo DP no servidor) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| People Hub: desempenho e metas | Avaliação, calibração, 9-box, OKR, PDI, feedback | NÃO VERIFICADO (auditoria de 16/08: 80,7% implementado, automações desligadas) |
| People Hub: carreira e talentos | 1:1, sucessão, plano de carreira, banco de talentos, reconhecimento | NÃO VERIFICADO; **não existe no DP V3** |
| People Hub: API pública | Leitura de colaboradores, vagas e departamentos com token | [PARCIAL] consumidor NÃO VERIFICADO |
| My Place: autoatendimento | Ponto, férias, holerites, vales, documentos, reembolsos, empréstimos | NÃO VERIFICADO (equivalente no `/portal` do DP) |
| My Place: serviços internos | Reserva de salas, chamados, patrimônio, banco de ideias, FAQ | NÃO VERIFICADO; **não existe no DP V3**. Reserva de salas: o Bitrix também não tem — o tipo "sala" do módulo de reservas está vazio, o local da reunião é texto livre (ex.: "SR") e os 50 recursos do Booking são só máquinas de gravação, que vão para o Fast; hoje nenhum sistema reserva sala; se o dono quiser, é função nova do DP V3 (DD-138; C9-A-18) (C9, v1.6) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Terceiros (não identificados) | Colaboradores, vagas, departamentos | `public-api` do People Hub | [PARCIAL] consumidor NÃO VERIFICADO | §2, §6 |
| Sai | Assinantes de webhook | Eventos | webhooks (People Hub e `integracoes-dispatcher` do My Place) | [PARCIAL] | §6 |
| Sai | Usuários | E-mails, resumo de notificações | `send-email`, `notificacoes-digest` (provedor não informado no dossiê) | [PARCIAL] | §6 |
| Entra/Sai | Departamento Pessoal V3 | Funções e dados a portar | — | [A CONSTRUIR] (plano-D26/RN-31); hoje nenhuma ligação entre os três bancos | §6; V5-43 |

**Situação real hoje:**
- A absorção existe só em documento: nenhum código foi portado ao DP V3 (0 commits, 0 ocorrências no grep) (§1).
- Repositórios ativos e apps no ar; Supabase ativo NÃO VERIFICADO; sem backup local dos dois bancos (§8).
- Últimos commits em 08/11/2026 (§7).
- Uma chave de serviço do My Place vazou em 24/11 e a rotação não foi confirmada (NÃO VERIFICADO) (§6).

**Divergências entre o desenho-alvo e o código:**
- "Absorvidos" pelo DP, mas continuam no ar com bancos próprios (§1).
- O My Place aponta para um projeto Supabase diferente do oficial no `config.toml` (§1).

**Top lacunas para cumprir o papel:**
1. Portar ao DP V3 os 12 itens que ele não tem (1:1, sucessão, carreira, banco de talentos, reconhecimento, patrimônio, salas, chamados, ideias, API pública, análise de sentimento, multi-idioma) antes de arquivar (§8).
2. Levantar se há dados reais nos dois bancos, para migrá-los ao DP (plano-D26/RN-31) (§1).
3. Confirmar a rotação da chave vazada do My Place (§6).
4. Só depois de 100% de paridade conferida (RN-31): arquivar repositórios e desligar os apps, seguindo a regra de não perder trabalho (§1, §8; V5-43).

---

### Promo Hub

**Dossiê completo:** [sistemas/Promo_Hub.md](../sistemas/Promo_Hub.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** nenhum papel ativo. São duas coisas com o mesmo nome (§1, §2):
- (A) Monorepo PROMO-HUB (dez/2025): tentativa de juntar 12 sistemas num app só, com gamificação. Foi **abandonado** em favor de um repositório por sistema.
- (B) Promo_Hub_V1 (set/2026): protótipo Lovable de "Central de Operações 360°", um kanban de pedidos com **dados aleatórios** e sem banco.

**O que ele NÃO faz (fronteiras):** nada em produção. Acompanhar as etapas do pedido é papel do Promo Champions V2.1 (§2).

**Quem usa:** nenhum usuário (projeto abandonado e protótipo sem banco) (§1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | nenhuma encontrada (NÃO VERIFICADO) (§1) |
| Repositório | `adm01-debug/PROMO-HUB` (privado, último código em 19/01/2026); sem clone local (§1) |
| Supabase | (A) Lovable Cloud, id não anotado; (B) nenhum (§1) |
| Departamento dono | "(a preencher)" (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| (A) 12 módulos (tasks, sales, finance, gravações, store, zapp, loggi, hr…) + 42 edges | Suite unificada | [PARCIAL] abandonado (§3) |
| (B) Kanban `/` | Pedido anda Champions → Finance → Supply/Estoki → Fast → Loggi → Concluído, com timer aleatório | [PARCIAL] mock (§3, §4) |

**Entradas e saídas:** (A) Bitrix24, Evolution API e ElevenLabs, abandonados; (B) só rótulos dos sistemas, [A CONSTRUIR] (§6).

**Situação real hoje:** pastas do servidor vazias, sem requisito escrito. Ficaram pendentes cerca de 18.349 linhas de melhorias do monorepo a migrar (principalmente para o Zapp); se isso foi feito: NÃO VERIFICADO (§1, §2, §8).

**Terceiro código financeiro parado (C7, v1.5; C7-B-07):** além do Promo Finance V2 (alvo) e do Painel Financeiro da VPS (em uso), existe o **Finance-Hub v2.0** (projeto Ti01 de jan/2026; 297 arquivos, 190 melhorias em 5 ondas, contas a pagar e a receber, clientes e fornecedores, integração Supabase + Bitrix24). É o módulo `/finance` do monorepo PROMO-HUB abandonado. Descontinuado: o financeiro é o Promo Finance V2 (fonte: `~/Acervo-IA/projetos-claude/Ti01/FINANCE HUB/PROJETO.md:17-21`; `GITHUB - PROMO BRINDES/PROJETO.md:15`).

**Divergências entre o desenho-alvo e o código:** o protótipo B conflita com o Champions (torre de controle do pedido) e omite Design/OS e a logística de entrada e triagem (§8).

**Top lacunas para cumprir o papel:**
1. Registrar como descontinuado e conferir se a migração das ~18 mil linhas para o Zapp aconteceu (§8).
2. Se a ideia da "torre de controle" for útil, levá-la para dentro do Champions (§8).

---

### Bitrix24 (a aposentar)

**Dossiê completo:** [anexos/BITRIX24-LINHA-DO-TEMPO.md](../anexos/BITRIX24-LINHA-DO-TEMPO.md)

**Papel (desenho-alvo do dono):** nenhum no fluxo futuro. Vai ser aposentado; os sistemas próprios passam a conversar direto.
Modo decidido: "arquivo só-leitura", e nada migra como dado de processo (dossiê cabeçalho; [plano de desligamento do Bitrix §1, BX-14 e §D]).

**O que ele NÃO faz mais (fronteiras):** cada funil/SPA já tem um sistema próprio de destino — todos [A CONSTRUIR] segundo o
dossiê §6 (se o substituto já funciona, quem diz é o dossiê de cada sistema).
| Bitrix (funil/SPA) | Sistema que substitui |
|---|---|
| Lead, telefonia, e-mail, Whatcrm | Singu V2 (leads) + Hello V3 (telefonia) + Zapp Web V2 (WhatsApp/e-mail) |
| Empresas, Stakeholders, Fornecedores, Transportadoras, Concorrentes | Singu V2 / Promo Lux V2 |
| Orçamento, Item Orçamento, Cotações Comercial | Promo Gifts V4 |
| Artes Criação 1114, Fechamento O.S. 1118 | Promo Design V2 |
| Negócio funil 30, Item Negócio 2054, Visão 360º, pós-venda, Follow Up | Promo Champions V2.1 |
| Análise Cadastro 2006 (crédito), Contas a Pagar/Receber, NF, Boleto, Controladoria | Promo Finance V2 |
| Compras 2.0 (2212, 2216, 2226) e Compras antiga | Promo Supply V2 |
| Logística (1452, 1218, 1222, 1230, 1234, 1226) | Loggi Flow V2 |
| Lalamove 1690 | Lalamove V2 |
| Expedição 1502/1506/1510, Recebimento 2178, Armazenagem 2186 | Estoki V2 |
| Gravação (20 SPAs), Manuseio 1518 | Fast Gravações V2 |
| DP, RH, Produtividade, Limpeza | Departamento Pessoal V3 |
| Bot Lia | Fator X V2 |
| Tecnologia/Processos (8 SPAs) | nenhum ("fora do escopo": **desativar e arquivar**, nada é apagado). Onde um plano de 26/11 diz "apagar" ou "excluir" (SPAs vazias, processos de teste "ZZ Sonda", backups antigos do n8n, credenciais sem uso), leia-se desativar, revogar e arquivar, salvo autorização do dono por escrito (`claude-planos-execucao-E13.md:694,767`; `E12.md:574,735` · COB-C5 C5-E3-10) |

**Quem usa:** na prática de 2024–2026, quase todos os cargos de Rio Verde (ORGANOGRAMA.md §0 item 7).

**Endereço:** portal `promobrindes.bitrix24.com.br`. Pasta do servidor marcada "Bitrix24 (sera aposentado)" em 01/12/2026
(dossiê §1).

**O que existe lá (retrato 25–27/11/2026, dossiê §1):** 124 SPAs em 19 seções, 452 funis (211 nunca configurados), 3.263
etapas, 2.566 campos, 170 BizProc, 20 robôs de etapa em 14 funis, 0 gatilhos, 7.172 itens em SPA (76% cadastro).
Dos 170 BizProc, 156 foram reescritos por IA em novembro/2026 (nome termina em "(Claude)"); 5 modelos "ZZ Sonda" no Orçamento
(4844, 4846, 4848, 4850, 4854) são só de teste (V6-B-02). As regras são do dono; a camada de automação foi reescrita por IA.

**Situação real hoje:**
- Os cartões dos kanbans de processo **eram teste**; a operação real corria em grupo de WhatsApp e planilhas (dossiê §1).
- Dado real e volumoso = só cadastro: 51.916 empresas, 7.868 contatos, 591 fornecedores; e **leads vivos**: telefonia (5 linhas) e
  e-mail criam ~17 leads por dia útil; 19.102 parados em "Não designado" (dossiê §1 e §2.1).
- Última movimentação de processo em SPA: 10/05/2026 (dossiê §1).
- O Bitrix é a **especificação do processo** que o dono desenhou (etapas, regras, responsáveis), mais do que retrato do que a
  empresa executava (dossiê §1).

**Divergências entre o desenho-alvo e o código:**
- 12 sistemas ainda têm alguma ligação com o Bitrix24: 10 com funções próprias (Champions, Gifts, Singu, Lux, Zapp, Finance,
  Fast, Loggi, Lalamove, DP V3), o Fuxico (escreve no Bitrix ao criar lead) e o Design (via n8n). O Hello só lê contatos.
  Quais ainda gravam dados no dia a dia: NÃO VERIFICADO; pela leitura do código, Champions, Gifts e Fuxico gravam. Lista na
  Parte 7, §4 (dossiê §6; V3-C-03, E-05).
- Divergência histórica (2024–25): o dono descrevia o Bitrix24 como plataforma central (CRM, tarefas, chat, telefonia, ponto, metas, marketing e base de clientes, produtos e pedidos com NF pelo Bling). Substituído pela arquitetura de 25/11/2026: um sistema dono por função (Parte 2). Os arquivos "Papel de cada ferramenta" das outras 24 ferramentas nunca foram preenchidos (`40 - SISTEMAS\Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\Bitrix24.docx` · COB-C2 C2-26).
- O plano de desligamento registrava "um script cria negócios a cada 2 s" ([plano de desligamento do Bitrix, BX-04/BX-05], dossiê §6);
  na conferência ao vivo de 06/12 isso não aparece — só 75 negócios alterados em lote em 06/11, nenhum criado (V3-S-05).

**O que ainda não tem substituto (dossiê §7):**
1. Tecnologia/Processos (acessos, auditoria, backup, compras de TI): sem sistema.
2. Assinatura eletrônica de documentos e listas com aprovação (despesas, viagem): sem destino — NÃO VERIFICADO.
3. Tarefas que o Bitrix cria por robô **não vão para um sistema de tarefas**: aprovação de pagamento e validação de PIX viram etapas do Finance; confirmação de recebimento da Lalamove vira etapa do Lalamove V2; as 17 tarefas abertas são encerradas. O dono decide só se o Task Gifts continua para tarefas internas que não pertencem a nenhum processo (`claude-planos-execucao-E16.md:1000`; `E13.md:855` · COB-C5 C5-E3-13).
4. Telefonia: depende da operadora/tronco do Hello V3 (decisão plano-D29 pendente).
5. Passagem física Expedição Entradas → Triagem → Gravação → Manuseio → Saídas: nunca teve robô; destino Estoki + Fast.
6. Regras que nunca existiram e precisam ser construídas: O.S. antes da compra para fabricado, parcelamento na análise de
   crédito, motivo de perda do orçamento, régua de cobrança, formalização do pedido com o cliente (removida em 2025).

---


**Complemento v1.3 (chamadas ao n8n e corte):** o Bitrix chama o n8n **139 vezes** — 21 dentro de 20 BizProc e 118 dentro dos robôs de etapa, **17 delas no endereço de teste** do n8n, que só funciona com o editor aberto; nenhuma leva credencial (Parte 8-B §8B.6; `fontes/bx2/ROBOS/ROBOS-RESUMO.md` §2). Os 54 BizProc que os robôs mandam iniciar estão apagados; gatilhos = 0 nos 457 funis (ROBOS-RESUMO §2 itens 1 e 4). Pela orientação do dono (06/12/2026), nada disso é consertado: cada defeito é requisito do herdeiro (`anexos/PLANO-REPLICACAO-BITRIX.md`, 228 cartões; corte por área no §3).

### Ideias de Novos Sistemas (pasta do servidor)

**Dossiê completo:** [sistemas/Ideias_de_Novos_Sistemas.md](../sistemas/Ideias_de_Novos_Sistemas.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** não é sistema. É uma planilha (`Sistemas 2027\Sistemas - 2027.xlsx`, 03/08/2026) com 2 ferramentas de TI para agentes de IA (§1, §2).

**O que ela NÃO faz (fronteiras):** não registra nenhuma ideia de sistema de negócio (vendas, compras, produção, logística). Essas ideias estão espalhadas no Acervo-IA e nas pastas `01 - Ideias e Requisitos` de cada sistema (§4).

**Quem usa / endereço / banco:** sem repositório, sem Supabase, sem usuário. Departamento dono: não informado no dossiê (§1).

**Conteúdo:**
| Item | Função | Status |
|---|---|---|
| Graphify | Memória de contexto dos repositórios | [CONSTRUÍDO] em uso (`graphify-out/` em vários repos, rotina noturna) (§3) |
| OmniRoute | Roteador de LLMs para economizar tokens | Descartado: removido dos `config.yaml` em 08/10/2026 (§3) |

**Lacuna:** se o dono quiser uma lista de ideias de negócio, ela ainda não existe nesta pasta (§4).

---

### hermes-promo

**Dossiê completo:** [sistemas/hermes-promo.md](../sistemas/hermes-promo.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** infraestrutura do **agente Hermes**, um bot no Slack que roda na VPS AtomicaBR (Docker Swarm, modelo DeepSeek v4-flash) e opera a infraestrutura via MCPs: Portainer, Supabase, GitHub, Cloudflare. **Não é sistema de negócio** e não participa do fluxo orçamento → entrega (`README.md:1-30`).

**O que ele NÃO faz (fronteiras):** nada do fluxo comercial ou operacional.

**Quem usa:** não informado no dossiê.

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | Container na VPS AtomicaBR (URL não informada no dossiê) |
| Repositório | `adm01-debug/hermes-promo` (privado), `main` `3ef4be8` de 18/08/2026 |
| Supabase | não informado no dossiê |
| Departamento dono | não informado no dossiê |

**Situação real hoje:** o dossiê só identifica o sistema, por **ordem do dono de não trabalhar nele**. Funcionalidades, integrações e uso: não levantados.

**Lacunas:** nenhuma ação proposta (ordem do dono).

---

### Ferramentas antigas e de escritório (quem herda cada uma)

- **Google Workspace:** login único de todos os apps (plano-D36) [CONSTRUÍDO]; Gmail (lido pelo Fuxico para o Champions e o Supply, DD-03; e-mail 1-a-1 do vendedor: decisão pendente — ver Parte 10.2); Drive para arquivos de trabalho por pessoa e departamento, **sem dado mestre** (cliente, produto e pedido ficam no sistema dono); Agenda; Documentos e Planilhas. O Google Vault guarda e-mail e Drive de todos os usuários por 5 anos (plano-D59); se já está ligado: NÃO VERIFICADO (`40 - SISTEMAS\Bitrix24\Vision360\Papel de Cada Ferramenta - Vision360\` · COB-C2 C2-07).
- **Quem herda as ferramentas antigas** (rotinas 2023–24): Polichat, Whaticket, ZapWeb → Zapp Web V2 · Sonax e Microsip (VoIP) → Hello V3 (voz, DD-03); ligação de WhatsApp → Zapp, registrada no Singu (DD-45) · Leads2B e LinkedIn Sales Navigator → Promo Lux (que alimenta o Singu, DD-46) e Champions (`/sdr`) · Mailtrack → Fuxico · Asana e listas em Excel por pessoa → Task Gifts · planilhas de vendas, boletos, vales e fretes → Champions, Finance, DP V3, Loggi (`40 - SISTEMAS\Bitrix24\Projeto Bitrix 2026\44 - Material a Processar\Tarefas e Metas\` · COB-C2 C2-28).

## 9. Sistemas e repositórios sem ficha completa

Cinco sistemas ou repositórios existem e não tinham ficha (V3-L-01, L-02); a v1.3 acrescentou os painéis de Compras/Cotações da VPS e o Apps Script "CRM Vendas", que as conversas com IA mostraram em uso (K2-06, K4-05). Ficha curta: o que se sabe, com fonte.

### Singu V1

- **Papel:** versão antiga do Singu ("SINGU CRM — Sistema de Inteligência Relacional"), criada em 10/05/2026 no Lovable Cloud, com os mesmos módulos comportamentais do V2. Foi substituída pelo Singu V2, que é o dono do cadastro de empresas e contatos. Banco próprio `rqodmqosrotmtrjnnjul`, diferente do V2 (`pgxfvjmuubtbowutlide`).
- **Situação de construção:** [CONSTRUÍDO, SEM TESTE] — o código está completo no repositório `adm01-debug/Singu_V1` (último commit `488d5154`, 01/12/2026, correção de dependência). Se ainda roda algo nele (app no ar, banco, rotinas agendadas): NÃO VERIFICADO. O plano de 26/11 registra que um agente trabalhou nele por engano em 22–23/11.
- **Destino:** arquivar, depois de conferir que nada roda nele (app, banco e rotinas).
- **Fonte:** `~/projetos/Singu_V1` (`README.md`, `AGENTS.md:26`, `supabase/config.toml:1`, `git log`); dossiê Singu V2 §10.1; V3-L-01.

### promo-site-porto

- **Papel:** NÃO VERIFICADO. Pelo nome e pelas pastas, é um site WordPress com o tema Porto. O LEIA-ME do servidor ainda aponta o site Promo Brindes para essa versão WordPress/Porto (ficha Promo Brindes V1, seção 6).
- **Situação de construção:** — (sem código). Não é repositório git. A pasta `~/projetos/promo-site-porto`, criada em 01/12/2026, só tem pastas vazias (`php/uploads.ini`, `wp-content/mu-plugins/promo-sync.php`, `wp-content/themes/porto-child`), sem nenhum arquivo.
- **Destino:** decisão do dono. O site público do desenho-alvo é o Promo Brindes V1.
- **Fonte:** `ls -la ~/projetos/promo-site-porto` (06/12); ficha Promo Brindes V1 (dossiê §8); V3-L-01.

### Zapp Web V3

- **Papel:** linha paralela "self-hosted" do Zapp: plataforma de atendimento com WhatsApp, IA e CRM. Nasceu em 20/05/2026. Roda na VPS AtomicaBR: produção `https://zapp.atomicabr.com.br`; banco Supabase próprio na VPS (schema `zapp`, 312 tabelas; dados de WhatsApp no schema `evo`); WhatsApp pela Evolution `wpp2` do Evolution API Stack. Banco e número de WhatsApp são diferentes dos do Zapp Web V2.
- **Situação de construção:** [CONSTRUÍDO] — no ar e com operação registrada no `ESTADO.md` (até 15/10/2026). Último commit `bf7c175dd` em 01/12/2026. Se tem usuários ativos e se atende o mesmo número do V2: NÃO VERIFICADO.
- **Destino:** o dossiê do Zapp registra o V2 como a versão definitiva (decisão do dono). A relação formal V2 × V3 (desligar, fundir ou manter) está pendente com o dono. Proposta (V3-L-08): manter o V2 como dono da comunicação até o V3 ter ficha e plano aprovados — vai para a Parte 10.
- **Complemento (v1.2, C5-LG-15, C5-IF-03):** Ao aposentar o V3, desligar **só o aplicativo**: o banco self-hosted também guarda o Painel Financeiro em uso (`financeiro`, `vendas`), as chaves PIX de fornecedores e o cofre de cookies do Lux. Além de `zapp` e `evo`, tem `bpm` (41 tabelas, todas vazias), `email_app` (5 contas, 0 mensagens) e `ai` (31): nada a portar. Qual número de WhatsApp passa ao V2 (até ago/2026 o número comercial de produção estava na `wpp2` do V3): decisão pendente — ver Parte 10.2. (fonte: `REFATORAR - ZAPP WEB V3 - SONET 4.6/PROJETO.md:15,89`; `RESOLVER PR CONFLITO - ZAPP WEB V3/PROJETO.md:20,102`; `MCP - SUPABASE - SELF HOSTED/docs/HANDOFF_prompt_proximo_chat.md:376`; `claude-planos-16-Sistemas_na_VPS.md:211-212`; `ZAPP WEB - V2 - REFATORAR/PROJETO.md:18` — COB-C5 C5-LG-15, C5-IF-03)
- **Fonte:** `~/projetos/Zapp_Web_V3` (`README.md`, `ESTADO.md`, `supabase/config.toml`, `git log`); dossiê Zapp Web V2 §10; V3-L-01, L-08.

### Evolution API Stack

- **Papel:** infraestrutura da Evolution API (o servidor de WhatsApp) na VPS AtomicaBR: instância `wpp2`, fila RabbitMQ, consumidor que grava as mensagens no banco (schema `evo`), vigias, backup e painéis de monitoramento. Atende o Zapp Web V3 e 4 automações n8n de alerta que mandam WhatsApp direto pela `wpp2` (V4-09). O Zapp Web V2 usa **outra** Evolution: a Evolution GO na VPS Hostinger, instância `PRINCIPAL`. Vários sistemas mandam WhatsApp direto por "Evolution" (DP, Visão, Sentinela, Singu, Loggi e outros); qual das duas cada um usa: NÃO VERIFICADO.
- **Situação de construção:** [CONSTRUÍDO] — infraestrutura em operação. Repositório `adm01-debug/Evolution_Api_Stack`, último commit `0127c55` em 30/11/2026.
- **Destino:** continua como servidor de WhatsApp. No desenho-alvo, **só o Zapp fala com ele**; os demais sistemas pedem o envio ao Zapp. Há ordem do dono de **não trabalhar nesse repositório** (só ler e reportar).
- **Complemento (v1.2, C5-LG-15):** A instância `wpp2` era, até ago/2026, o número comercial de produção da Promo; o Zapp V2 usa outra conexão (Evolution GO na Hostinger). Migrar o número sem o histórico deixa o atendimento sem passado: qual número fica no V2 é decisão pendente — ver Parte 10.2. (fonte: `ZAPP WEB - V2 - REFATORAR/PROJETO.md:18`; `ZAPP WEB V2 - INSTALAÇÃO/PROJETO.md:22` — COB-C5 C5-LG-15)
- **Fonte:** `~/projetos/Evolution_Api_Stack` (`README.md`, `git log`); dossiê Zapp Web V2 §11; V3-L-01; V4-09.

### Painéis de Compras e de Cotações da VPS (operação real de compras e frete)

- **Papel:** onde compras, gravação externa e frete acontecem hoje, fora dos sistemas novos: `TIPROMO/Painel-Compras` e `TIPROMO/painel-cotacoes` (outra organização do GitHub, sem clone em `~/projetos`), banco "BrasilMarcas" da VPS (schemas `vendas`, `logistica`). Em 25/11/2026: ~3.350 itens em `vendas.ordens_compra` (777 aguardando compra), contra 34 pedidos no Supply e 0 coletas no Loggi. Têm o que os sistemas novos não têm: 7 abas e 3 funis (Lisos, Fabricados, Amostra), esteira de gravação externa em 9 etapas com pagamento limitado a um teto aprovado pelo Financeiro, cotação ligada a vários pedidos com saldo por item, rateio do frete, "entrega parada" e "risco de atraso" 2 dias antes, NF de simples remessa pela Brasil Marcas (K4-05; FA-26).
- **Situação de construção:** [CONSTRUÍDO] — em uso com dado real; continuou ganhando regras depois do congelamento de 26/11 (plano-D23). Sem backup externo do banco (FA-34).
- **Destino:** cada regra vira requisito do herdeiro (Supply, Loggi, Finance) — não se mexe no painel (orientação do dono de 06/12). Decisão do dono pedida no K4-05: clonar os dois repositórios em `~/projetos` e exportar funções e gatilhos SQL para arquivos versionados.
- **Fonte:** `fontes/conversas/ANALISE-K4.md` K4-05 (evidências: `conversas/claude/Ti02/2026-11/2026-11-25_layout-kanban-modulo-compras_c5fa3a3e.md:1513-1602` e outras); `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md` FA-26.
- **Complemento (C7, v1.5; C7-B-05):** a condição de troca declarada pelo dono é "substituir a planilha de pagamentos pelo Painel Compras **só quando ele estiver totalmente funcional**" — é o gatilho para desligar a sincronização por planilha. Foi construída ali uma automação de **competição de vendas** (n8n + mensagem no Bitrix24) para um evento de um dia, apontada como reaproveitável em campanhas futuras. (fonte: `~/Acervo-IA/projetos-claude/Ti01/Painel Financeiro e Compras/PROJETO.md:15,19,23`)

### Apps Script "CRM Vendas – Promo Brindes v2.2 / Painel de Vendas 2.0"

- **Papel:** **terceiro sistema de orçamento e pedido em uso** (além do Bitrix e do Gifts/Champions), em Google Apps Script da conta Ti02: o vendedor anexa a captura de tela da aprovação do cliente; o Financeiro aprova ou recusa; desde 23/11/2026 exige CNPJ e Cidade/UF e mostra **aviso de margem abaixo de 2× o custo**; planilhas de Ordem de Compras, Logística e Pagamentos são copiadas por gatilho para o banco da VPS. Regra do dono registrada ali (10/07/2025): "fornecedor escrito pelo vendedor é sugestão, o comprador troca" (K2-06; FA-28).
- **Situação de construção:** [CONSTRUÍDO] — em uso. Dados, usuários e código: NÃO VERIFICADO (fora dos repositórios).
- **Destino:** as regras (margem 2×, aprovação e recusa pelo Financeiro, fornecedor-sugestão) vão para Gifts/Champions/Finance antes do corte; o pedido passa a ser do Champions (Parte 2.2). É a origem das planilhas que os fluxos n8n `Aprovação de Pedidos - Sync Automático`, `Inserir Vendas no Banco + Update` e `Sync Contas a Pagar` leem (Parte 8-B §8B.5).
- **Fonte:** `fontes/conversas/ANALISE-K2.md` K2-06 (sessões de 23/11 e 03–11/09/2026 na conta Ti02).

### Painel Financeiro da VPS

- **Papel:** o sistema financeiro que a empresa usa hoje, fora dos repositórios. É onde a NF (n8n "Nota Fiscal | Painel Financeiro" + Bling, 3 contas) e os pagamentos reais acontecem. Endereço `financeiro.atomicabr.com.br`, banco Supabase na própria VPS (schemas `financeiro` e `vendas`). Guarda vendas, parcelas, notas, pagamentos diários, vales e empréstimos (contexto: ~5.256 parcelas, ~3.281 vendas, ~1.278 NFs, ~2.960 pagamentos diários, 212 vales, 44 empréstimos).
- **Situação de construção:** [CONSTRUÍDO] — em operação com dado real (leitura ao vivo de 26/11, V5-08). Telas, regras completas e dono: NÃO VERIFICADO.
- **Destino:** substituído pelo Promo Finance V2 na onda 4 da Parte 9. Antes, o Finance absorve as regras dele (plano-D30): aprovação de pedido pelo Financeiro, alteração de valor, liquidação e prorrogação de parcela, unificação de pedidos irmãos, NF ligada a vários pedidos, NF de simples remessa ao aprovar o frete (plano 16 §11.2). Na troca, migram só os títulos em aberto (plano-D31) e o banco antigo fica como arquivo de leitura (plano-D23).
- **Complemento (v1.2, C6-D-10):** Mais quatro regras a levar ao Finance: o saldo "a faturar" (NF de venda) e o saldo "a remeter" (NF de simples remessa) são independentes; kits são controlados por tipo de nota; NF de remessa rejeitada é reemitida no mesmo registro; NF com número do Bling = automática, sem número = manual. (fonte: `~/Acervo-IA/memorias-claude/Adm01/projects/Emissao de Nota Simples Remessa Via painel cotacao e financeiro/schema-and-query-gotchas.md` — COB-C6 C6-D-10)
- **Complemento (v1.2, C5-LG-15, C5-IF-03):** O banco do Painel é o **mesmo** banco self-hosted do Zapp V3 ("BrasilMarcas", schemas `financeiro`, `vendas`, `artes`, `zapp`, `evo` e outros). A tabela `supplier_pix_keys` (chaves PIX de fornecedores) estava sem RLS em mai/2026; hoje: NÃO VERIFICADO. Depois do corte, o banco vira base só de relatórios do Metabase (plano-D23). (fonte: `DEPLOY OFICIAL - ZAPP WEB/docs/2026-05-12-auditoria-bd-self-hosted.md:36,274,413`; `REFATORAR - ZAPP WEB V3 - SONET 4.6/PROJETO.md:15,89`; `claude-planos-00-README.md:250` — COB-C5 C5-LG-15, C5-IF-03)
- **Complemento (v1.2, C5-CL-06):** Existe ainda o banco antigo `financeiro_promo` (`xyykivpcdbfukaongpbw`, 92 tabelas, hibernado desde mar/2026), fora dos repositórios; entra no zero perda antes de qualquer desligamento (Parte 2.6). (fonte: `DOC_LOVABLE_BANCOS_DADOS_PROMO.md:1190-1206` — COB-C5 C5-CL-06)
- **Complemento (C7, v1.5; C7-B-05):** a **exclusão de NF ainda não tem trilha de auditoria** (planejada a tabela `financeiro.log_exclusao_nf`); o Finance herda essa regra. Também falta a guarda que bloqueia o envio de pagamento enquanto houver pedido de alteração de valor pendente (já prevista na ficha do Promo Finance V2). (fonte: `~/Acervo-IA/projetos-claude/Ti01/Painel Financeiro e Compras/PROJETO.md:23`)
- **Fonte:** V5-08; V3-L-02; dossiê Promo Finance V2 §1 e §3.2 (FI-35, FI-43..53).

---
