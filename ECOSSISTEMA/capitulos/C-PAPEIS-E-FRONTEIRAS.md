# PARTE 6-C — CONTRATO DE PAPÉIS E FRONTEIRAS

> Manual do Ecossistema Promo Brindes · escrito em **11/12/2026**.
> Fonte: `capitulos/A-CATALOGO-DE-SISTEMAS.md` (papel e fronteiras de cada ficha), `capitulos/02-FONTES-DA-VERDADE.md`
> (§2.1 donos dos dados mestres, §2.2 donos dos documentos do pedido, §2.5 identificadores) e `capitulos/10-DECISOES-E-GLOSSARIO.md`.
> Este capítulo **não traz fato novo**: ele reúne num lugar só a resposta de "o que cada sistema é, e onde ele para".
> Nada aqui mede o que está construído — isso continua no Catálogo (Parte 6) e no Estado (Parte 9).

## Para que serve este capítulo

O ecossistema tem 2 perguntas que voltam toda semana: *"esse dado é de quem?"* e *"esse sistema pode fazer isso?"*.
Cada ficha abaixo responde às duas em 4 linhas:

- **Dono de** — o que **nasce e é corrigido** nele. Nenhum outro sistema guarda esse dado como original: guarda a chave e lê.
- **Lê de** — de onde ele busca o que não é dele.
- **Entrega** — o que ele devolve ao ecossistema (documento ou evento).
- **Nunca faz** — a fronteira. Se o código fizer isso, é defeito de arquitetura, não funcionalidade a mais.

**Marcas de autoridade** (de onde vem o papel):
- **[DONO]** = papel decidido pelo dono (decisão de 06/12/2026 ou DD/DEC numerada).
- **[DOSSIÊ]** = papel descrito no dossiê do sistema; o dono ainda não confirmou. Pode mudar.
- **[PENDENTE]** = a fronteira está em disputa; a decisão está na seção "Fronteiras ainda não delimitadas".

## As 4 regras que valem para todos

1. **Nenhuma informação existe em dois bancos** (DD-03). Quem não é dono guarda a **chave** do dono (`singu_empresa_id`,
   `gifts_produto_id`, `champions_pedido_id`…) e lê por API ou espelho somente leitura (02-FONTES §2.1, §2.4, §2.5).
2. **Quem corrige, corrige no dono.** Tela de edição de dado alheio é defeito.
3. **Fala com o cliente só pelo Zapp Web V2** (canal único). Sistema que chama a Evolution direto está fora do alvo (02-FONTES §2.3).
4. **Tarefa, kanban, calendário e robô vêm do componente `promo-tarefas`** (DD-88 / DEC-01); o quadro é do time que faz o
   trabalho, não de quem pede.

---

## 1. Comercial e clientes

### Promo Champions V2.1 — o pedido **[DONO]**
- **Papel:** centro do ecossistema e dono do pedido: orçamento enviado, follow-up, aprovação registrada, conversão em pedido, acompanhamento das etapas, pós-venda, metas e comissão.
- **Dono de:** pedido e itens (`champions_pedido_id`, `champions_item_id`); metas comerciais, ranking e regras de comissão (RN-01, RN-02, RN-25).
- **Lê de:** Singu (cliente, contato, endereço, carteira), Gifts (produto, preço, orçamento), Finance (status do crédito), Design (O.S.), Supply/Estoki/Fast/Loggi (status da etapa).
- **Entrega:** pedido confirmado ao Supply, Design, Finance, Estoki, Loggi; status ao vendedor.
- **Nunca faz:** cadastrar empresa ou contato; montar catálogo, gravação ou preço; fazer arte ou fechar O.S.; comprar; analisar crédito, emitir NF ou cobrar; guardar estoque; cotar frete; mandar WhatsApp por fora do Zapp.

### Promo Gifts V4 — o produto e o orçamento **[DONO]**
- **Papel:** dono do produto e de como ele pode ser personalizado; é onde o orçamento é montado e gerado.
- **Dono de:** produto, variante, SKU, foto, custo; técnica, área de gravação, nº de cores, tamanho, preço de gravação; NCM do produto; datas comemorativas; peso e caixa; orçamento (`gifts_orcamento_id`).
- **Lê de:** Singu (empresa e contato), Loggi (frete para a cotação), Finance (regra fiscal).
- **Entrega:** orçamento ao Champions; catálogo ao Estoki, Design, Supply, Fast e aos sites.
- **Nunca faz:** enviar o orçamento ao cliente nem fazer follow-up; virar pedido; cadastrar empresa; emitir layout oficial ou O.S.; comprar, gravar, estocar, fretar ou faturar.

### Singu V2 — as empresas **[DONO]**
- **Papel:** cadastro mestre de **toda empresa** com que a Promo se relaciona — cliente, fornecedor e transportadora — e o histórico de interações do contato.
- **Dono de:** empresa e contato (CNPJ, IE, endereços, telefone, WhatsApp, e-mail); status do cliente (ativo / ex-cliente / prospect, DD-41); carteira do vendedor e rodízio; fornecedor e transportadora (DD-03); logo, Pantone e manual de marca do cliente (DD-38); histórico de interações, guardado para sempre (DD-45); pedido do titular (LGPD).
- **Lê de:** Lux (empresa encontrada), Zapp/Hello (interação para o histórico), Finance (limite aprovado).
- **Entrega:** `singu_empresa_id`, `singu_contato_id`, `singu_endereco_id`, `singu_fornecedor_id`, `singu_transportadora_id` a praticamente todos os sistemas.
- **Nunca faz:** comissão, funil e meta de vendas (são do Champions) — **[PENDENTE]**, o Singu ganhou essas telas em 26/11 e 02/12; orçamento; pedido; conversa com cliente.

### Promo Lux V2 — a prospecção de dados **[DONO]**
- **Papel:** acha empresas do perfil ideal em fontes públicas e redes sociais e **alimenta o Singu**; só alimenta (DD-46).
- **Dono de:** nota ICP e o rastro do enriquecimento (de onde veio cada dado).
- **Lê de:** Receita/CNPJá, Google Maps, sites, Instagram, LinkedIn (Lusha/Apollo).
- **Entrega:** empresa e contato novos ao Singu.
- **Nunca faz:** ser cadastro mestre; orçar; falar com o cliente; fazer cadência de follow-up.

## 2. Comunicação

### Zapp Web V2 — o canal único **[DONO]**
- **Papel:** canal único de toda comunicação da empresa — interna e com cliente, fornecedor e transportadora, humana ou automática.
- **Dono de:** conversa e mensagem (`zapp_conversa_id`); disparo em massa (módulo "Multiplix").
- **Lê de:** Singu (telefone, WhatsApp, contato), todos os sistemas (pedido de envio), Evolution (transporte).
- **Entrega:** mensagem entregue; resumo da conversa ao histórico do Singu; "Minhas tarefas" (cópia editável) ao colaborador.
- **Nunca faz:** ser cadastro de contato próprio sem ligação com o Singu — **[PENDENTE]**, hoje tem; ser dono de quadro de negócio.

### Hello V3 — a voz **[DONO]**
- **Papel:** central telefônica da empresa (softphone, filas, gravação, IA); substitui a telefonia do Bitrix24.
- **Dono de:** ligação e gravação (`hello_ligacao_id`); a gravação fica nele.
- **Lê de:** Singu (telefone e contato).
- **Entrega:** registro da ligação ao histórico do contato no Singu (DD-45); lead ao Champions.
- **Nunca faz:** guardar cliente; ser canal de texto (é do Zapp).

### Fuxico V2 — o e-mail **[DONO]**
- **Papel:** ponte com o Gmail: rastreia o e-mail do vendedor (aberto, clicado, encaminhado) e leva a informação ao Champions e ao Supply (DD-03, que substituiu o plano de aposentá-lo).
- **Dono de:** evento de rastreio do e-mail.
- **Lê de:** Gmail.
- **Entrega:** aviso de abertura/clique ao Champions e ao Supply.
- **Nunca faz:** guardar cliente ou pedido; entrar no fluxo pedido → entrega.

### Evolution API Stack — o transporte do WhatsApp
- **Papel:** servidor de WhatsApp. No alvo, **só o Zapp fala com ele**.
- **Nunca faz:** ser chamado direto por outro sistema. Hoje 9 sistemas e 4 fluxos n8n chamam — é a quebra da regra 3.

## 3. Operação do pedido

### Promo Design V2 — a arte e a O.S. **[DONO]**
- **Papel:** mockup/arte junto do orçamento e **fechamento da O.S.** com a especificação da gravação.
- **Dono de:** O.S. (`design_os_id`) e o arquivo de arte (DEC-05: a O.S. fechada fica guardada aqui).
- **Lê de:** Gifts (produto, técnica, área), Champions (pedido), Singu (logo e manual de marca do cliente).
- **Entrega:** mockup aprovado ao orçamento; O.S. fechada a quem grava — Fast (gravação interna) e Supply (gravação externa e fabricado) — **[PENDENTE]**, o envio ao Supply está desligado desde 03/12.
- **Nunca faz:** mockup automático da proposta (é do Gifts); gravar; comprar; faturar; falar com o cliente; cadastrar cliente.

### Promo Supply V2 — a compra **[DOSSIÊ]**
- **Papel:** recebe a necessidade de compra, cota com fornecedores, emite a ordem de compra e acompanha o fornecedor; dono da gravação terceirizada e do fabricado.
- **Dono de:** pedido de compra (`supply_pedido_compra_id`); crédito a abater com o fornecedor (K4-09); decisão de coleta interna ou externa (SU-29).
- **Lê de:** Champions (necessidade), Design (O.S. de fabricado/externa), Singu (fornecedor), Gifts (produto), Finance (pagamento feito).
- **Entrega:** ordem de compra ao fornecedor; pedido de pagamento ao Finance; previsão de chegada ao Estoki e ao Champions.
- **Nunca faz:** **pagar fornecedor** (plano-D1: o Finance paga, o Supply só pede); cotar frete; conferir material recebido; ser mestre de fornecedor ou de produto.

### Fast Gravações V2 — a gravação interna e o manuseio **[DOSSIÊ]**
- **Papel:** chão de fábrica da gravação interna (fila, máquina, operador, perdas) e dono do manuseio/embalagem (plano-D32).
- **Dono de:** ordem de gravação e de manuseio (`fast_ordem_id`); evento `manuseio.concluido`; a primeira peça da gravadora externa é **registrada** aqui (DD-39).
- **Lê de:** Design (O.S.), Gifts (preço e técnica), Finance (máquinas como patrimônio).
- **Entrega:** peça gravada e manuseada ao Estoki; status ao Champions.
- **Nunca faz:** arte, aprovação de arte ou emissão de O.S.; gravação terceirizada (é do Supply); recebimento, triagem e expedição; frete; preço de gravação.

### Estoki V2 — o físico **[DOSSIÊ]**
- **Papel:** recebimento, conferência, triagem peça a peça, endereçamento, guarda, inventário, trocas e romaneio.
- **Dono de:** recebimento e triagem (`estoki_recebimento_id`); estoque físico (recomendação FA-14, decisão pendente); romaneio.
- **Lê de:** Supply (ordem de compra), Gifts (catálogo, só réplica), Champions (pedido), Loggi (coleta e despacho).
- **Entrega:** aprovação da triagem (libera o saldo de 50% do fabricado, RN-21); material liberado ao Fast; carga pronta ao Loggi.
- **Nunca faz:** ser dono de pedido, cliente, compra, fornecedor ou catálogo; gravar; cotar frete; faturar; mandar WhatsApp.

### Loggi Flow V2 — o frete **[DOSSIÊ]**
- **Papel:** decide **como o material se move e quanto custa**: cota, escolhe transportadora, agenda coleta, despacha e rastreia.
- **Dono de:** tabela de frete e regra de escolha (`loggi_tabela_frete_id`); coleta, entrega e rastreio (`loggi_coleta_id`, `loggi_entrega_id`); os **dados de API** da transportadora (a empresa é do Singu, DD-03).
- **Lê de:** Singu (transportadora, endereço), Gifts (peso e caixa), Estoki (carga pronta), Champions (pedido).
- **Entrega:** cotação ao orçamento e ao pedido; rastreio ao Champions e ao cliente (pelo Zapp).
- **Nunca faz:** ser cadastro mestre de transportadora; emitir NF, pagar frete ou cobrar; conferir, triar, embalar ou bipar; executar corrida urbana; mandar mensagem por fora do Zapp.

### Lalamove V2 — a corrida urbana **[DOSSIÊ]**
- **Papel:** **executa** a corrida urbana pela API da Lalamove (o Loggi decide e cota, o Lalamove executa — plano-D2).
- **Dono de:** corrida (`lalamove_corrida_id`), motorista e as fotos de coleta e entrega.
- **Lê de:** Loggi (decisão e cotação), Singu (endereço).
- **Entrega:** status da corrida ao Loggi e ao Champions.
- **Nunca faz:** escolher o meio de transporte ou cotar entre transportadoras; receber, triar ou estocar; decidir coleta interna/externa; frete por transportadora; WhatsApp próprio.

## 4. Financeiro

### Promo Finance V2 — o dinheiro **[DOSSIÊ para o papel; DONO para os dados mestres]**
- **Papel:** crédito na 1ª venda, NF, boleto, cobrança e **o único que paga fornecedor** (plano-D1).
- **Dono de:** análise de crédito (`finance_analise_id`); título, boleto e NF (`finance_titulo_id`, `finance_nf_id`); empresas do grupo e certificado digital; contas bancárias e formas de pagamento; centro de custo e plano de contas; regra fiscal (NCM, ST); patrimônio, suprimentos e assinaturas (RN-32).
- **Lê de:** Champions (pedido), Supply (pedido de compra e pedido de pagamento), Singu (cliente e fornecedor), Loggi (frete a pagar), DP (folha a pagar).
- **Entrega:** status do crédito ao Champions; NF e boleto ao cliente; pagamento ao fornecedor; baixa ao título.
- **Nunca faz:** ser dono do pedido; cotar ou emitir ordem de compra; cotar frete; guardar estoque; rodar folha.
- **Tributus** não é sistema: é o módulo de planejamento tributário **da empresa** dentro do Finance. Não emite NF nem calcula imposto item a item no orçamento (isso é Gifts).

### Painel Financeiro da VPS — legado em uso
- **Papel:** é onde NF e pagamento **reais** acontecem hoje (n8n + Bling). Não é sistema do alvo: deve ser substituído pelo Promo Finance V2. Enquanto existir, guarda regra de negócio que o Finance precisa reproduzir.

## 5. Pessoas e gestão

### Departamento Pessoal V3 — as pessoas **[DONO]**
- **Papel:** fonte única de pessoas e de tudo o que é trabalhista: admissão, ponto, férias, folha, benefícios, SST, eSocial, desligamento.
- **Dono de:** colaborador, cargo, departamento, polo, líder, trajetória; quem existe, com que cargo e se está ativo (o login é a conta Google Workspace); **feriados e dias úteis** de todo o ecossistema (DEC-02); a matriz de acessos ("Central de Acessos").
- **Lê de:** Finance (centro de custo, plano de contas, patrimônio sob responsabilidade).
- **Entrega:** pessoa, cargo e calendário a todos os sistemas; folha a pagar ao Finance.
- **Nunca faz:** pagar (é o Finance); ser um segundo cadastro de recrutamento — **[PENDENTE]** contra o Match.

### Visão V2 — videomonitoramento **[DONO do papel de ler o DP]**
- **Papel:** câmeras com IA nas sedes (rosto, placa, EPI, alarme, gravação). Deve **ler** os colaboradores do DP V3 (DD-03); hoje não lê.
- **Nunca faz:** ter perfil de pessoa próprio; entrar no fluxo pedido → entrega.

### Sentinela V2 — monitoramento de PC **[DONO do papel de ler o DP]**
- **Papel:** agente no PC do colaborador: telas, teclas, aplicativos, tempo ocioso, bloqueio de USB, violação com alerta ao gestor.
- **Nunca faz:** ter cadastro de colaborador próprio (lê do DP); receber pedido do titular (LGPD) — é do Singu; entrar no fluxo do pedido.

### Task Gifts V2 — gamificação **[DOSSIÊ]**
- **Papel:** XP, moedas, loja de prêmios, trilhas, PDI, clima e campanhas de incentivo. Apesar do nome, **não** é sistema de tarefas (tarefa é `promo-tarefas`).
- **Nunca faz:** cadastro de colaborador, cargo e departamento próprio (lê do DP).

### Multiplixe V2 — treinamento **[DOSSIÊ]**
- **Papel:** plataforma interna de treinamento (cursos, trilhas, playbooks, certificados).
- **Nunca faz:** prospecção, cadência ou disparo em massa; cadastro oficial de funcionário; meta e ranking de vendas (o ranking dele é de XP de estudo).

### Match — recrutamento **[PENDENTE]**
- **Papel:** ATS de recrutamento. **Duplica** o módulo `/recrutamento` do DP V3, em outro banco. Enquanto o dono não escolher um dos dois, nenhum dos lados deve ganhar função nova.

## 6. Sites para clientes

### Promo Brindes V1 — o site público **[DONO]**
- **Papel:** vitrine B2B do catálogo (sem preço) e porta de entrada do pedido de orçamento; o visitante monta a seleção, preenche o briefing e recebe protocolo.
- **Lê de:** Gifts (catálogo e datas comemorativas).
- **Entrega:** lead ao Singu e pedido de orçamento ao Champions — **[PENDENTE]**, hoje sai só por e-mail.
- **Nunca faz:** lista de datas comemorativas própria; WhatsApp próprio.

### Brindes Sicoob V2 — o portal das cooperativas **[DONO]**
- **Papel:** portal onde o gerente do PA escolhe os brindes, o gestor de compras consolida e o pedido segue ao vendedor da Promo.
- **Nunca faz:** ser um ERP paralelo. Hoje faz pedido, aprovação, arte, NF e envio por conta própria, sem ponte com o Champions — é a maior quebra de fronteira entre os sites.

### Promo Brindes Premium V1 — vitrine premium
- **Papel:** vitrine curada, prévia técnica privada, sem indexação e **sem coleta de lead**. Fronteira: enquanto for prévia, não entra em fluxo nenhum.

## 7. Plataforma e componentes comuns

### Fator X V2 — os agentes de IA **[DONO]**
- **Papel:** fábrica dos agentes de IA: montar, testar, publicar, medir custo e qualidade.
- **Dono de:** agente, prompt, versão, base de conhecimento, modelo, treino (`fatorx_agente_id`) e a cota de IA por usuário (RN-28, RN-29).
- **Lê de:** cada dono, pela API dele (cliente é Singu, pessoa é DP).
- **Nunca faz:** ter CRM próprio, RH próprio ou WhatsApp próprio — hoje tem os três; é defeito contra a DD-03.

### promo-tarefas — componente comum **[DONO, DD-88 / DEC-01]**
- **Papel:** fonte única do módulo de tarefa, kanban, calendário e robô por etapa. Não é sistema: é código vendorizado em cada sistema.
- **Fronteira:** o **quadro é do time que faz o trabalho**; o Zapp só mostra "Minhas tarefas" (cópia editável, o dono vence).

### promo-acessos — componente comum **[A CONSTRUIR]**
- **Papel:** aplicar em cada sistema a matriz de acessos editada no DP V3 (papel × sistema × cartão × funil × etapa × ação × nível). Nenhum sistema deve ter matriz de permissão própria.

## 8. Fronteiras ainda não delimitadas (decisão do dono)

| # | Fronteira em disputa | Quem reivindica | O que trava hoje |
|---|---|---|---|
| 1 | **Destino da O.S.** | Fast (tudo) × Supply (gravação externa e fabricado) | Design desligou o envio ao Supply em 03/12 (PND-10); a DD-11 segue pendente. O fabricado não tem caminho |
| 2 | **Quem decide o vendedor do cliente** | Carteira do Singu × regra do Zapp × roteamento de leads do Champions | Três lugares decidem; sugestão: a carteira do Singu manda, os outros só leem |
| 3 | **Telas de venda no Singu** | Singu (comissão, funil) × Champions (dono de meta e comissão) | O Singu ganhou telas novas em 26/11 e 02/12; sugestão: congelar e levar ao Champions |
| 4 | **Recrutamento** | DP V3 `/recrutamento` × Match | Dois bancos, dois funis |
| 5 | **Treinamento e assinatura eletrônica** | 4 sistemas (treinamento) e 3+ (assinatura) | Sem dono decidido (FA-14) |
| 6 | **Estoque** | Estoki (recomendado) × Gifts (estoque de fornecedor) × painéis da VPS | Recomendação FA-14, decisão pendente |
| 7 | **Vales e empréstimos ao colaborador** | Finance (paga) × DP V3 (desconta) | Quem guarda o registro não foi decidido |
| 8 | **E-mail** | Zapp (plano-D8) × Fuxico (DD-03) | A DD-03 é mais nova e vale; o plano-D8 ainda é citado |
| 9 | **Chave de ligação entre sistemas** | ID do Bitrix24 (de fato, em 10 sistemas) × CNPJ + chaves do dono (alvo) | Quando o Bitrix sair, as ligações somem — **CRÍTICO** |

## 9. Fora do alvo (sem papel no fluxo futuro)

| Sistema | Situação |
|---|---|
| Bitrix24 | A aposentar; nenhum papel no fluxo futuro. Hoje ainda recebe lead e é a chave de ligação de fato |
| Zapp Web V3 | Linha paralela; o V2 é o definitivo (DD-25). Depois do porte de algumas funções, arquivar sem migrar dados |
| Sales Machine V1 | O motor de prospecção vai para o Champions (plano-D21); a ligação com o Lux é defeito de contrato |
| People Hub V2 / My Place V2 | Absorvidos pelo DP V3 — só no papel: os apps estão no ar e nenhum código foi portado |
| Singu V1 | Arquivar depois de conferir que nada roda nela |
| Brindes Web V1 | Negócio à parte (marketplace de terceiros), não é do ecossistema |
| Promo Hub | Nenhum papel ativo (protótipo / monorepo abandonado) |
| Cérebro, hermes-promo | Não são sistemas de negócio (memória de IA e bot de infraestrutura) |
| promo-site-porto | WordPress sem git; papel NÃO VERIFICADO |
| Painéis da VPS (Financeiro, Compras, Cotações, Fechamento Artes) | Legado **em uso**; guardam regra que Finance, Supply, Loggi e Design precisam reproduzir antes de desligar |

## 10. Fronteiras medidas no banco (11/12/2026)

As seções 1 a 9 vêm da documentação. Esta seção vem de **consulta somente leitura nos bancos vivos**, feita em
11/12/2026. Seis dos sistemas têm conector nesta sessão; os outros **não foram medidos** e continuam valendo só pela
documentação.

**Critério único, igual para os seis** (sem ele os números não se comparam):

- Conta como **cadastro paralelo órfão** a tabela que (a) tem linhas de uma entidade de outro dono, (b) não tem coluna
  apontando para o dono e (c) não é espelho declarado (sem marca de sincronização com o id do dono).
- **Não** conta: tabela vazia (estrutura sem dado), log de entrada (webhook, mensagem) e espelho declarado.
- Linhas de log e de configuração contábil aparecem separadas das de cadastro de entidade.

| Sistema | Dado de outro dono, medido | Chave do dono | Veredito |
|---|---|---|---|
| **Lalamove V2** | **86.825** linhas em 7 espelhos `ext_*`: empresas 59.346, contatos 25.106, fornecedores 1.944, transportadoras 388, colaboradores 16, cargos 14, departamentos 11 | `ext_empresas.id` = o id do dono, mais `sincronizado_em` e `atualizado_origem` | **ESPELHO CORRETO** — o único dos seis que segue o padrão §2.4. Divergência só de nome: a coluna é `id`, não `singu_empresa_id` |
| **Zapp Web V2** | `contacts` **5.633** linhas (contato/empresa) | `crm_contact_links` tem **1** linha → **5.632 contatos órfãos**; as 3 colunas `singu_*` do banco estão em `multiplix_audience_members` e `multiplix_recipients`, não em `contacts` | **QUEBRADA** |
| **Promo Supply V2** | **271** linhas: `supplier_documents` 111, `estoque_movimentacoes` 72, `estoque` 24, `fiscal_documents` 20, `produtos` 12, `profiles` 12, `fornecedores` 10, `cost_centers` 7, `pagamentos` 3 | nenhuma com dado: as 2 colunas `finance_*` estão em tabela vazia e as 6 `pim_product_id`/`pim_variant_id` estão 0% preenchidas (0/24, 0/7, 0/296) | **QUEBRADA** |
| **Promo Finance V2** | **44** linhas: `itens_pedido_compra` 16, `clientes` 12, `pedidos_compra` 6, `fornecedores` 5, `vendedores` 5 | nenhuma com dado. As 9 tabelas `espelho_*` (empresas, contatos, produtos, colaboradores, cargos…) **existem e estão vazias**: o espelho está construído e desligado | **QUEBRADA** |
| **Departamento Pessoal V3** | **11** de cadastro (`contabilidade_contatos` 3, `clinicas_partners` 3, `empresas` 2, `promo_brindes` 2, `times_brindes` 1), mais 28 de dado do Finance (`plano_contas` 23, `lancamentos_contabeis` 5) e 32 de log de conversa (`whatsapp_mensagens_logs`) | **zero** colunas de chave do dono em todo o schema `public` | **QUEBRADA (pequena)** |
| **Fator X V2** | **0** de cadastro: as 11 tabelas `crm_*` (companies, contacts, deals, pipelines, stages, activities, cadences…) **existem vazias**. Só têm linhas `whatsapp_webhook_events` 1.352 (log de webhook) e `workspace_members` 12 | zero | **ESTRUTURA PARALELA, SEM DADO** — mais preciso do que "CRM próprio": o CRM está construído e nunca foi usado |

### O que isso muda no que a Parte 6 diz

- **Fator X:** a ficha fala em "CRM próprio" como defeito contra a DD-03. Medido: é estrutura vazia. O defeito é de
  arquitetura (existe o caminho), não de dado duplicado (ninguém cadastrou nada lá).
- **Promo Finance:** a auditoria §2.3 conta cadastros paralelos de cliente e fornecedor. Medido: 12 e 5 linhas, dados de
  implantação — e o espelho correto já está construído, só vazio. O trabalho que falta é ligar, não construir.
- **Lalamove:** nenhum documento registrava que ele já espelha 86.825 linhas do dono com marca de sincronização. É o
  modelo a copiar nos outros cinco.

### Amarra ao Bitrix24, medida

Colunas `bitrix*` encontradas: **Promo Finance 13** (em 9 tabelas, incluindo `clientes.bitrix_company_id`, 0 de 12
preenchidas, e `contas_receber.bitrix_deal_id`), **DP V3 3** (`colaboradores.bitrix_id`, `bitrix_sync_status`,
`bitrix_ultima_sync`, repetidas numa view), **Lalamove 3**, **Supply 0**, **Zapp 0**. A §2.3 trata a chave do Bitrix como
risco CRÍTICO em 10 sistemas: nos cinco medidos a amarra é pequena e, no Finance, está sem dado.

### O que esta medição NÃO cobre

Sem conector nesta sessão, **não foram medidos**: Singu V2 (empresas, contatos, carteira), Promo Gifts V4 (produto,
gravação, orçamento), Promo Champions V2.1 (pedido), Promo Design V2 (O.S.), Estoki V2 (recebimento, estoque),
Fast Gravações V2 (ordem de gravação) e Loggi Flow V2 (frete). São justamente os donos de 7 dos 9 documentos do pedido
(§2.2): **a fronteira do centro do fluxo continua NÃO VERIFICADA.**

## 11. A camada de integração que já existe (medida no código, 11/12/2026)

As seções 1 a 9 vêm da documentação; a 10, dos bancos. Esta vem do **código dos 7 sistemas donos** que a
seção 10 não pôde medir por falta de conector de banco: os repositórios são públicos, então foram clonados e
lidos (`supabase/migrations` + `supabase/functions`, 6.568 migrations e 779 edge functions).

**Correção da premissa.** A Parte 6 descreve os gatilhos entre sistemas como coisa a construir. Eles **já
estão construídos** no centro do fluxo do pedido, com assinatura, idempotência e teste. O que falta não é
construir: é unificar e ligar.

### 11.1 Quantas pontes cada dono já tem

| Sistema | Funções de integração | Quais |
|---|---|---|
| **Promo Champions V2.1** | **10** | `sales-dispatch`, `supply-dispatch`, `credit-dispatch`, `dispatch-webhook`, `winloss-webhook-dispatcher`, `receive-quote-sync`, `receive-design-sync`, `receive-credit-decision`, `receive-catalog-sync`, `receive-quote-webhook` |
| **Promo Design V2** | 2 | `integration-dispatcher`, `os-webhook-dispatcher` |
| **Estoki V2** | 2 | `agv-dispatch`, `receive-purchase-order` |
| **Promo Gifts V4** | 2 | `webhook-dispatcher`, `receive-crm-callback` (+ `quote-sync-promo-champions`) |
| **Fast Gravações V2** | 1 | `webhook-dispatch` |
| **Singu V2** | 0 edge | só a fila SQL (ver 11.4) |
| **Loggi Flow V2** | **0** | nenhuma ponte: o frete está fora da malha |

### 11.2 O dialeto de fato do ecossistema

Um único formato, igual nos dois lados de cada ponte — e o comentário do receptor do Finance diz isso com
essas palavras: *"um único formato de webhook no ecossistema"*.

- cabeçalho `x-webhook-signature: sha256=<hex do HMAC-SHA256 do corpo cru>` (aceita com e sem o prefixo);
- corpo `{ event, correlation_key, payload }`;
- **um segredo por par** de sistemas (`PROMO_FINANCE_WEBHOOK_SECRET`, `QUOTE_SYNC_WEBHOOK_SECRET`,
  `PROMOGIFTS_WEBHOOK_SECRET`, `CHAMPIONS_VENDA_WEBHOOK_SECRET`…);
- **fail-closed**: sem segredo configurado o receptor devolve 503 e não aceita nada;
- **idempotência na chave de negócio**: `contas_receber.referencia_externa = 'venda:<os_id>:<event>'`;
  reenvio devolve 200 com o mesmo título, nunca cria um segundo.

Evidência nos dois lados da mesma ponte (Champions → Finance):
`Promo_Champions_V2.1/supabase/functions/sales-dispatch/index.ts:105` assina com `signatureFor(secret, rawBody)`
e envia só `x-webhook-signature` (linha 112); `Promo_Finance_V2/supabase/functions/receber-venda-aprovada/index.ts:35`
confere com `hmacHex(secret, rawBody)`. Batem.

### 11.3 A esteira do pedido está ligada, não solta

Medido: `Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts` escreve **as chaves
canônicas do dono** — `gifts_produto_id` (linha 503) e `singu_empresa_id` (linha 548) — e tem teste
cobrindo os dois (`index.test.ts:549` e `:868`). O Champions recebe isso em `receive-quote-sync` e despacha
a venda aprovada para o Finance, que abre o título em `contas_receber`.

Ou seja, **Gifts → Champions → Finance funciona no código, com as chaves da Parte 2.5 e com idempotência.**
A seção 10 havia medido "zero chaves canônicas com dado" nos bancos; a explicação é esta: as chaves existem
e são escritas pelo caminho da integração, não como coluna de cadastro.

### 11.4 Os dois pontos realmente desligados

1. **A fila do Singu não entrega.** `Singu_V2/supabase/migrations/20261207015200_promo_eventos.sql` instala a
   outbox do kit RB-004, e o próprio arquivo avisa (linhas 10-14): o despachante assinado, o cron e os
   segredos `PROMO_EVENTOS_*` ficam para a adoção completa, e *"até lá os eventos ficam guardados na outbox
   sem entrega"*. O Singu é o dono de empresa e contato: nada que ele muda chega a ninguém.
2. **O kit novo está guardado e não usado no Finance.** `Promo_Finance_V2/supabase/functions/_shared/promo-tarefas/assinatura.ts`
   é cópia literal do kit (mesmo blob `65a88cb2` do `promo-tarefas`), mas **nenhum receptor o chama**: o
   `receber-venda-aprovada` usa HMAC próprio. O kit exige `x-timestamp` e janela de 300 s
   (`promo-tarefas/edge/_shared/promo-tarefas/assinatura.ts:30`, motivo `carimbo_invalido` quando o carimbo
   falta). Os dois dialetos convivem, e **um evento assinado pelo kit seria recusado pelos receptores de hoje**,
   e vice-versa. A convergência é conversão de dialeto, não construção.

### 11.5 Risco medido na camada que está em produção

Nenhuma ponte interna usa janela de tempo. `Promo_Champions_V2.1/supabase/functions/_shared/webhook-auth.ts:111`
tem `isFreshUnixTimestamp` com janela de 5 min, mas ela **não é chamada por nenhum despachante ou receptor
interno** (só existe nesse arquivo, para provedores de fora: Svix, Twilio, Meta, SendGrid). Sem carimbo, uma
requisição assinada capturada vale para sempre; o que limita o dano é a idempotência por chave de negócio,
não a assinatura. É exatamente o que o `x-timestamp` do kit resolve.

### Como isto foi verificado, e o que não foi

Lido o código dos dois lados de cada ponte citada, com arquivo e linha. **NÃO VERIFICADO em execução:** nenhuma
requisição real foi disparada, nenhum log de produção foi lido. "Batem no código" não é "funciona hoje" — o
segredo pode estar ausente ou divergente em qualquer um dos lados, e aí o receptor devolve 503 ou 401.

### 11.6 Verificação em execução: a esteira do pedido nunca rodou

A seção 11 fechou dizendo que a ligação Gifts → Champions → Finance "bate no código" e que isso **não é**
"funciona hoje". Verificado em execução no mesmo dia, e a resposta é: **não funciona**.

| Prova | Resultado |
|---|---|
| `POST` sem assinatura em `receber-venda-aprovada` (Finance) | **404 `NOT_FOUND`** — a função não está publicada |
| `POST` sem assinatura em `receber-venda` (o caminho que o despachante do Champions usa) | **404 `NOT_FOUND`** |
| Controle: `POST` sem assinatura em `asaas-webhook` (Finance) | **403 `Token inválido`** — publicada, recusou. O conector funciona, então o 404 acima é ausência de publicação, não falha de acesso |
| `select count(*) from vendas_recebidas` (o rastro que o receptor grava) | **0 linhas** |
| `contas_receber` com `origem = 'promo_champions'` | **0 de 20 títulos** |

O receptor existe no repositório do Finance (uma de 124 funções) e **nunca foi publicado**. Além disso, o
destino padrão no despachante do Champions é um texto de exemplo não resolvido —
`https://<FINANCE_REF>.supabase.co/functions/v1/receber-venda`
(`Promo_Champions_V2.1/supabase/functions/sales-dispatch/index.ts:24`) — e só vira endereço real se a variável
`PROMO_FINANCE_VENDA_URL` estiver configurada no Champions.

**Efeito no negócio:** nenhuma venda aprovada no Champions jamais virou título no Financeiro por este caminho.
Os 20 títulos de `contas_receber` entraram por outra porta. A esteira do ADR-0005 (Gifts → Champions →
Financeiro) está escrita, assinada, testada em teste automatizado — e desligada.

**O que ainda NÃO foi verificado:** se o despachante `sales-dispatch` está publicado no Champions (sem conector
de banco do Champions nesta sessão) e se a fila `webhook_outbox` dele tem eventos acumulados esperando entrega.
Se tiver, publicar o receptor do Finance pode entregar de uma vez todo o acumulado — a idempotência por
`referencia_externa` protege de duplicar, mas o volume merece ser medido antes.

### 11.7 Os dois dialetos não se entendem: provado rodando

A seção 11.4 afirmou, por leitura, que um evento assinado pelo kit RB-004 seria recusado pelos receptores de
hoje. Isso foi executado em 11/12/2026 com **os módulos reais dos dois lados** — o `assinatura.ts` do
`promo-tarefas` (buscado do repositório) e o `_shared/webhook-auth.ts` do Champions (commit `6927d0f`) —,
com o **mesmo segredo nas duas pontas**, para mostrar que o problema não é segredo divergente:

| Verificação | Resultado |
|---|---|
| Mesmo segredo, mesmo corpo: as duas assinaturas batem? | **Não.** `kit=06ed7acf…` vs `champions=cb540e81…` |
| Receptor estilo Champions recebendo evento do kit | **Recusa** (`hmac_mismatch`) |
| Receptor do kit recebendo evento do Champions (sem carimbo) | **Recusa** (`carimbo_invalido`) |
| Idem, com carimbo válido anexado à força | **Recusa** (`assinatura_invalida`) — a base da conta é outra |
| CONTROLE: kit aceita o que ele mesmo assina | Aceita |
| CONTROLE: Champions aceita o que ele mesmo assina | Aceita |

Os dois controles existem para que o teste não possa passar por falso-negativo (se tudo recusasse, as duas
primeiras linhas não provariam nada).

**Consequência prática:** ligar a fila do Singu (que fala kit) a qualquer receptor de hoje (que fala o dialeto
do corpo puro) devolve 401 em 100% das entregas, mesmo com o segredo correto cadastrado. A convergência tem de
ser feita antes, e é de mão dupla: ou os receptores passam a aceitar os dois formatos durante a transição, ou
ninguém liga nada.

O teste está em `anexos/teste-dialeto-eventos/` e é reproduzível: ele busca os dois módulos na origem em vez
de guardar cópia, para não envelhecer em silêncio.

### 11.8 Um par da malha já entregou evento de verdade — mas em carga única, não em operação

As seções 11.6 e 11.7 mediram o que **não** roda. Faltava a outra metade: algum par da malha interna já
entregou evento de verdade? Sim, um. Medido no banco do Promo Supply em 11/12/2026 (leitura, nada escrito):

| O que foi medido | Resultado |
| --- | --- |
| `public.webhook_events` por origem | `receive-os-sync`: **285 eventos, todos `processed`**, de 24/11 a 26/11/2026 20:29 UTC |
| Demais origens | `punchout` 2 e `punchout-setup` 1 (`failed`), `fiscal-orchestrator` 1 (`processed`) |
| A função receptora está no ar? | `receive-os-sync` → HTTP 405 no ping (existe e recusa o método) — **está publicada** |
| Barramento do kit no Supply | `evento_inbox` **0 linhas**, `integration_outbox` **0 linhas** |
| O sistema está em uso? | `xbz_pedido_status_history` com última linha em **11/12/2026 11:31 UTC**; `xbz_pedidos` 231 linhas, última em 09/12 |
| Onde o evento aterrissou | `public.solicitacoes`, 296 linhas, última em **26/11 20:29:03** — o mesmo instante do último `webhook_events` |
| Como esse tráfego se distribui | **281 linhas em 24/11, entre 10:07 e 15:12**; 4 em 26/11; 11 em 05/08. Nada depois |

Três conclusões, nesta ordem de importância:

1. **O caminho funciona de ponta a ponta onde foi publicado.** 285 entregas processadas sem falha, com as
   linhas aterrissando em `solicitacoes`: receptor no ar, autenticação passando, persistência correta. É a
   primeira evidência em execução de que o desenho não é teórico — o que falta é deploy, não arquitetura.
2. **Mas não foi operação: foi carga.** 281 das 296 linhas entraram em cinco horas de um único dia (24/11,
   10:07–15:12) e outras 4 em 26/11. Esse é o formato de uma carga em massa ou de um teste de integração, não
   de fluxo contínuo. Então o par está **exercitado, não em operação** — e a frase "calado há 15 dias" seria
   enganosa: não há série histórica que mostre tráfego diário tendo parado. Se o emissor do Design/Champions
   voltou a mandar desde então, daqui não se vê; esta sessão não tem conector para nenhum dos dois.
   **NÃO VERIFICADO**: se existe OS nova no lado emissor esperando entrega.
3. **O barramento do kit não carrega nada**: `evento_inbox` e `integration_outbox` vazios. O par que funciona
   é anterior ao kit e usa o dialeto de corpo — o mesmo que a 11.7 mostrou incompatível com o kit.

Um achado lateral, que explica por que o problema dos dialetos passou em branco: em **288 das 289** linhas de
`webhook_events` a coluna `request_headers` está vazia (`{}` ou nula), e na única preenchida só há
`content-type`. O log de recebimento não guarda assinatura nem carimbo, então não há como auditar, depois do
fato, se um evento chegou assinado — nem perceber que uma ponta mudou de dialeto. Pelo mesmo motivo, a
ausência de `x-webhook-signature` nessas linhas **não** prova que os eventos chegaram sem assinatura.
