# MANUAL DO ECOSSISTEMA PROMO BRINDES

**O papel de cada sistema, quem é dono de cada dado e a linha do tempo de cada pedido, departamento e colaborador — do primeiro contato com o cliente à entrega, cobrança e pós-venda.**

- **Versão:** 1.0 — 06/12/2026
- **Escrito por:** Claude (Claude Code), a pedido de Joaquim (diretor).
- **Pasta oficial:** `~/projetos/_docs/ECOSSISTEMA/` (no Windows: `\\wsl.localhost\Ubuntu-24.04\home\joaquim_ataides\projetos\_docs\ECOSSISTEMA\`).
- **Base de evidências:** 33 dossiês (um por sistema + Bitrix24 + organograma + auditoria de dados) em `sistemas/` e `anexos/`, montados lendo o código da `main` de cada repositório em `~/projetos`, o Acervo-IA (planejamentos de todos os agentes de IA), o servidor `\\192.168.1.200\Gestão\40 - SISTEMAS` e a especificação dos kanbans no Bitrix24. Nenhum banco de produção foi alterado; nenhum repositório foi modificado.

---

## Como ler este manual

| Se você quer… | Vá para |
|---|---|
| Entender o ecossistema em 5 minutos | Parte 1 (esta) |
| Saber de qual banco vem cada informação (sem duplicar) | Parte 2 — Fontes da verdade |
| Ver o caminho completo de um pedido, passo a passo, com quem faz e em qual sistema | Parte 3 — Jornada do pedido |
| Ver o dia a dia e o kanban de cada departamento | Parte 4 — Linha do tempo por departamento |
| Ver o que cada cargo/colaborador faz e em qual sistema | Parte 5 — Linha do tempo por colaborador |
| Ver a ficha de cada sistema (papel, telas, entradas e saídas) | Parte 6 — Catálogo de sistemas |
| Ver todas as conexões entre sistemas (existentes e a criar) | Parte 7 — Matriz de integrações |
| Saber como sair do Bitrix24 sem perder nada | Parte 8 — Bitrix24: do kanban antigo ao sistema próprio |
| Saber o que falta para tudo ficar conectado, em ordem | Parte 9 — Estado real, lacunas e plano de conexão |
| Decisões que só o dono pode tomar | Parte 10 |
| Detalhe técnico completo de um sistema | `sistemas/<Sistema>.md` |

### Legenda usada em todo o manual

| Marca | Significa |
|---|---|
| **[REAL]** | Existe no código e está ligado de ponta a ponta (tela + dados + integração). |
| **[PARCIAL]** | Existe, mas incompleto: falta integração, falta dado real, está com mock, ou só uma parte funciona. |
| **[PLANEJADO]** | Só existe em plano, documento ou conversa. Não há código. |
| **[QUEBRADA]** | Existe no código, mas aponta para lugar errado ou falha. |
| **NÃO VERIFICADO** | Não foi possível comprovar (precisa de acesso a produção, ao Bitrix logado ou de confirmação do dono). |
| **ALVO** | Como o dono definiu que deve funcionar (desenho final). |
| **HOJE** | Como está no código/operação em 06/12/2026. |

> **Importante sobre "HOJE":** os números de uso real (quantos pedidos, quantas mensagens) vêm das auditorias registradas nos próprios repositórios (21/11 a 05/12/2026), não de consulta direta aos bancos de produção.

---

# PARTE 1 — O ECOSSISTEMA EM UMA PÁGINA

## 1.1 A ideia central

A Promo Brindes vende **brindes corporativos personalizados (B2B)**. Cada pedido passa por muitas mãos: vendedor, artes, financeiro, compras, logística, expedição, triagem, gravação, manuseio, faturamento e pós-venda — em **dois polos**: **Rio Verde (GO)**, o escritório, e **São Paulo (SP)**, a operação/fábrica.

Antes dos sistemas próprios, esse caminho foi desenhado no **Bitrix24** (124 SPAs, 452 funis, 3.263 etapas). O Bitrix24 **será aposentado** ao final da implantação. No lugar dele, cada departamento ganha um sistema próprio e **os sistemas conversam diretamente entre si**, com estas regras do dono:

1. **O Promo Champions V2.1 é o centro: ele é o dono do pedido.** Todo pedido nasce nele (a partir do orçamento aprovado) e todos os outros sistemas recebem o pedido dele e **devolvem o status** para ele. O vendedor acompanha tudo de lá.
2. **Cada informação tem um único dono** (um único banco). Os outros sistemas **leem** do dono; nunca recadastram. (Parte 2.)
3. **Toda comunicação** — com o cliente, com fornecedor, com transportadora e **interna entre colaboradores**, humana ou automática — passa pelo **Zapp Web V2** (WhatsApp e e-mail).
4. **Todo agente de IA** de qualquer sistema é criado, gerenciado e treinado no **Fator X V2**.
5. **Os sites** (Promo Brindes V1, Promo Brindes Premium V1, Brindes Sicoob V2) são a porta de entrada do **cliente**; não são sistemas internos.

## 1.2 Mapa do ecossistema

```mermaid
flowchart LR
  subgraph CLIENTE["Cliente"]
    SITES["Sites: Promo Brindes V1 · Premium V1 · Brindes Sicoob V2"]
  end
  subgraph MESTRES["Donos de dados mestres"]
    SINGU["SINGU V2\nclientes · fornecedores · transportadoras\n(empresas, contatos, telefones)"]
    GIFTS["PROMO GIFTS V4\nprodutos · personalização · orçamento"]
    DP["DEPARTAMENTO PESSOAL V3\ncolaboradores · cargos · departamentos"]
    FX["FATOR X V2\nagentes de IA de todos os sistemas"]
  end
  subgraph COMUNICACAO["Comunicação"]
    ZAPP["ZAPP WEB V2\nWhatsApp + e-mail\n(cliente, fornecedor, interno)"]
    HELLO["HELLO V3\ntelefonia"]
    FUX["FUXICO V2\nGmail → informações aos sistemas"]
  end
  subgraph CAPTACAO["Captação"]
    LUX["PROMO LUX V2\nbusca empresas ICP"]
    SM["Sales Machine V1\n(será portado ao Champions)"]
  end
  CHAMP["PROMO CHAMPIONS V2.1\nDONO DO PEDIDO\npipeline · orçamento enviado · pedido · status · pós-venda · metas · comissão"]
  subgraph OPERACAO["Operação do pedido"]
    DESIGN["PROMO DESIGN V2\nmockup · fechamento de O.S."]
    FIN["PROMO FINANCE V2\ncrédito · pagar · receber · NF · boleto · cobrança"]
    SUP["PROMO SUPPLY V2\ncotação · compra · acompanhamento no fornecedor"]
    LOGGI["LOGGI FLOW V2\nfrete · coleta · expedição · rastreio"]
    LALA["LALAMOVE V2\ncorridas urbanas SP"]
    EST["ESTOKI V2\nrecebimento · triagem · armazenagem · expedição física"]
    FAST["FAST GRAVAÇÕES V2\ngravação · manuseio · embalagem"]
  end
  subgraph PESSOAS["Pessoas e gestão"]
    TASK["TASK GIFTS V2"]
    VISAO["VISÃO V2\ncâmeras/IA"]
    SENT["SENTINELA V2\nmonitoramento"]
    MATCH["MATCH\nrecrutamento"]
    MULTI["MULTIPLIXE V2\ntreinamento"]
  end

  LUX -->|cadastra empresas/contatos ICP| SINGU
  SITES -->|lead / pedido de orçamento| CHAMP
  SITES -.->|lê catálogo| GIFTS
  SINGU -->|telefones/WhatsApp| ZAPP
  SINGU -->|telefones| HELLO
  SINGU -->|cliente| GIFTS
  SINGU -->|cliente/fornecedor/transportadora| CHAMP
  GIFTS -->|orçamento + itens + gravação| CHAMP
  GIFTS -->|briefing de layout| DESIGN
  DESIGN -->|mockup| GIFTS
  CHAMP -->|envio da proposta, follow-up, formalização| ZAPP
  FUX -->|informações do Gmail| CHAMP
  FUX -->|informações do Gmail| SUP
  CHAMP -->|crédito solicitado| FIN
  FIN -->|crédito decidido| CHAMP
  CHAMP -->|item do pedido| DESIGN
  CHAMP -->|item do pedido| SUP
  DESIGN -->|O.S. fechada| SUP
  DESIGN -->|O.S. gravação interna| FAST
  SUP -->|pedido de pagamento| FIN
  SUP -->|coleta autorizada| LOGGI
  LOGGI -->|corrida urbana| LALA
  LOGGI -->|coleta realizada| EST
  EST -->|triagem ok| FAST
  FAST -->|gravado/embalado| EST
  EST -->|pedido completo / romaneio| LOGGI
  LOGGI -->|frete selecionado| FIN
  FIN -->|NF autorizada| EST
  LOGGI -->|entregue + comprovante| CHAMP
  FIN -->|título pago| CHAMP
  DP -->|colaboradores/cargos| TASK
  DP -->|colaboradores| VISAO
  DP -->|colaboradores| SENT
  FX -.->|agentes de IA| CHAMP
  FX -.->|agentes de IA| ZAPP
  SUP -.->|status da compra| CHAMP
  EST -.->|status físico| CHAMP
  FAST -.->|status de produção| CHAMP
```

> O diagrama mostra o **ALVO**. Na Parte 9 está, seta por seta, o que já existe hoje. Resumo honesto: **das ~35 setas do alvo, só 4 funcionam hoje de ponta a ponta** (Champions ⇄ Finance no crédito; Champions → Supply na ida do item; Design → Fast na O.S. pronta; Gifts/Zapp lendo cliente do Singu). Todo o resto é plano ou está quebrado.

## 1.3 Os sistemas e o papel de cada um (resumo)

| Camada | Sistema | Papel definido pelo dono (ALVO) | Departamento dono | Quem usa no dia a dia |
|---|---|---|---|---|
| **Centro** | **Promo Champions V2.1** | Dono do pedido: pipeline, envio do orçamento, follow-up, aprovação por e-mail, conversão em pedido, acompanhamento de todas as etapas, pós-venda, metas, ranking, comissão, histórico de vendas | Comercial | Closers, SDR, Coordenação comercial, Diretoria |
| Dados mestres | **Promo Gifts V4** | Dono de produtos e de **como cada produto pode ser personalizado** (técnicas, locais, cores, preços de gravação); monta o orçamento | Produtos | Closers (orçamento), time de Produtos/Compras (cadastro) |
| Dados mestres | **SINGU V2** | Dono de **clientes, fornecedores e transportadoras** (empresas e contatos, telefones, WhatsApp, e-mail, carteira por vendedor, enriquecimento) | Comercial – Inteligência de Dados | Inteligência de Dados, SDR, Closers, Compras, Logística (consulta) |
| Dados mestres | **Departamento Pessoal V3** | Dono de **colaboradores, cargos e departamentos**; admissão, ponto, folha, férias, desligamento, recrutamento | DP / RH | DP, RH, gestores |
| Plataforma | **Fator X V2** | Fábrica de **agentes de IA** de todos os sistemas (criar, gerenciar, treinar) | TI | TI, dono |
| Comunicação | **Zapp Web V2** | **Toda** a comunicação: WhatsApp e e-mail com clientes, fornecedores, transportadoras e **comunicação interna**, humana ou automática | Comercial / todos | Todos |
| Comunicação | **Hello V3** | Telefonia (ligações, discador, gravação), lendo telefones do Singu | Comercial | SDR, Closers |
| Comunicação | **Fuxico V2** | Lê o Gmail e entrega informações aos sistemas (Champions, Supply etc.) | Comercial | Closers, Compras |
| Captação | **Promo Lux V2** | Encontra empresas e contatos que se encaixam no ICP e **cadastra no Singu** | Comercial – Inteligência de Dados | Inteligência de Dados, LDR |
| Captação | Sales Machine V1 | Prospecção; decisão D21: será **portado para dentro do Champions** | Comercial | SDR |
| Operação | **Promo Design V2** | Criação de **mockup/arte** (pré-venda) e **fechamento de O.S.** (pós-venda) | Artes | Coordenação de Criação, Designers, Arte-finalistas |
| Operação | **Promo Finance V2** | Análise de crédito, contas a pagar (autoriza e paga fornecedor), contas a receber, NF, boleto, cobrança, conciliação, controladoria, tributário | Financeiro | Diretoria Financeira, Faturamento, Contas a Pagar/Receber, Controladoria |
| Operação | **Promo Supply V2** | Compras: cotação, seleção de fornecedor, ordem de compra, acompanhamento de produção no fornecedor, liberação para coleta | Compras | Coordenação e Analistas de Compras |
| Operação | **Loggi Flow V2** | Logística: decide o modal, cota frete (entrada e saída), coleta no fornecedor, despacho, rastreio, comprovante de entrega | Logística | Coordenação de Logística, Compras-Logística, Expedição |
| Operação | **Lalamove V2** | Corridas urbanas em SP (coleta em fornecedor/gravadora e entregas rápidas), acionadas pelo Loggi | Logística | Logística |
| Operação | **Estoki V2** | Recebimento físico, conferência, triagem/controle de qualidade, armazenagem endereçada, reserva por pedido, separação e expedição física | Expedição / Estoque e Triagem (SP) | Expedição Entrada/Saída, Triagem, Estoquista |
| Operação | **Fast Gravações V2** | Gravação (fila por técnica/estúdio/máquina, peça piloto, perdas) e **manuseio/embalagem** | Gravação / Manuseio (SP) | Coordenação, técnicos e auxiliares |
| Pessoas | Task Gifts V2 | Tarefas e gamificação ligadas aos colaboradores do DP | Gestão | Todos |
| Pessoas | Visão V2 | Videomonitoramento com IA (câmeras, reconhecimento facial, EPI) usando as pessoas do DP | TI / Direção | TI, Direção |
| Pessoas | Sentinela V2 | Monitoramento de estações e celulares de colaboradores, ligado ao DP | TI / Direção | TI, Direção |
| Pessoas | Match | Recrutamento (decisão pendente: Match ou módulo do DP V3) | RH | RH |
| Pessoas | Multiplixe V2 | Treinamento interno (cursos, playbooks, gamificação) | RH | Todos |
| Sites do cliente | Promo Brindes V1 · Promo Brindes Premium V1 · Brindes Sicoob V2 | Vitrines e portais que o **cliente** acessa: catálogo (do Gifts), pedido de orçamento, área do cliente | Marketing / Comercial | Clientes |
| Fora do fluxo do pedido | Brindes Web V1 (BrindesHub), Promo Hub, Tributus (virou módulo do Finance), Cérebro, hermes-promo, Zapp Web V3, Evolution_Api_Stack, People Hub / My Place (absorvidos pelo DP no plano) | Ver Parte 6 | — | — |

## 1.4 Os 10 achados que mais importam (resumo executivo)

1. **O orçamento sai do Gifts, mas não chega ao vendedor no Champions.** A ponte aponta para o banco antigo do Champions e, mesmo no banco certo, leva só o cabeçalho (sem itens, técnica, cores, arquivos) para uma tabela que só o admin vê.
2. **As etapas do pedido não voltam para o Champions.** Ele mostra Criado → Confirmado → Em preparação → Enviado → Entregue, mas nenhum sistema grava além de "Confirmado" e dos eventos de crédito.
3. **A única integração completa entre sistemas é o crédito** (Champions ⇄ Finance). A ida do item ao Supply existe (sem volta) e a O.S. pronta do Design cria ordem no Fast (sem arquivo).
4. **Nenhum sistema consegue mandar mensagem pelo Zapp hoje** (a API pública dele está desligada) e **pelo menos sete sistemas mandam WhatsApp direto pela Evolution**, fora do Zapp. A equipe também não usa o Zapp para responder (atende no celular).
5. **Cadastros duplicados:** Champions tem tabela própria de clientes; Zapp tem contatos próprios (inclusive fornecedores e transportadoras); Estoki digita fornecedor e cliente em texto livre; Supply tem fornecedores próprios; Task Gifts, Sentinela, Visão, Hello, Zapp e Fuxico têm cadastro próprio de pessoas; o DP V3 tem departamentos e cargos de demonstração. (Parte 2.)
6. **A operação física de SP (recebimento → triagem → gravação → manuseio → expedição) nunca foi automatizada**, nem no Bitrix. No Estoki a triagem aprovada não move nada; no Fast o material pode entrar na fila sem ter chegado.
7. **NF e boleto reais saem hoje do Painel Financeiro da VPS + n8n + Bling**, não do Finance V2 (lá a NF ainda é simulador e o boleto Asaas está em sandbox).
8. **Loggi Flow e Lalamove V2 nunca operaram em produção** (0 entregas/coletas no Loggi; 50 pedidos de teste no Lalamove). A operação de frete real ainda está no Bitrix + n8n + planilha.
9. **Onze repositórios ainda escrevem no Bitrix24**, o que contraria a aposentadoria e cria risco de dado duplicado.
10. **Não existe painel de diretoria** em nenhum sistema (o Visão V2 é videomonitoramento, não BI) — decisão do dono.

A Parte 9 transforma isso num plano de conexão em ondas.


---

# PARTE 2 — FONTES DA VERDADE: DE ONDE VEM CADA INFORMAÇÃO (SEM DUPLICAR)

**Regra do dono (06/12/2026): nenhuma informação pode existir em dois bancos.** Cada dado tem um único sistema dono. Os outros sistemas **leem** do dono (por API ou por espelho somente leitura atualizado por evento) e guardam apenas a **chave** do dono. Quem precisa corrigir um dado corrige **no dono**.

Detalhe completo, tabela por tabela, com evidência: `anexos/AUDITORIA-DUPLICACAO-DADOS.md` (4.501 tabelas de 23 sistemas + 2 sites analisadas no código).

## 2.1 Os donos dos dados mestres

| Informação | Dono (único banco) | Quem lê | O que os outros podem guardar |
|---|---|---|---|
| **Produtos** (cadastro, variantes/cores, SKU, fotos, fornecedores do produto, preço de custo) e **como podem ser personalizados** (técnicas, áreas/locais, nº de cores, tamanho máximo, preço de gravação, quantidade mínima por técnica) | **Promo Gifts V4** | Champions, Design, Supply, Estoki, Fast, Zapp (cartão de produto), Singu, sites | `gifts_produto_id`, `gifts_variante_id`/SKU, `gifts_tecnica_id` + "fotografia" dos valores no momento do orçamento/pedido (preço e especificação congelados são dado do documento, não cadastro) |
| **Colaboradores** da Promo Brindes, **cargos**, **departamentos**, polo, líder direto, trajetória | **Departamento Pessoal V3** | Todos os sistemas (login e perfil); Task Gifts, Visão, Sentinela de forma intensa | `dp_colaborador_id`, `dp_cargo_id`, `dp_departamento_id` |
| **Clientes** — empresas e contatos (CNPJ, IE, endereços de faturamento e entrega, telefones, WhatsApp, e-mail, carteira/vendedor) | **SINGU V2** | Champions, Gifts, Finance, Design, Estoki, Loggi, Lalamove, Zapp, Hello, sites | `singu_empresa_id`, `singu_contato_id` |
| **Fornecedores** — empresas e contatos | **SINGU V2** | Supply, Gifts (fornecedor do produto), Finance (pagamento), Loggi (coleta), Estoki (recebimento), Zapp | `singu_fornecedor_id` (= empresa com papel fornecedor) + dados de domínio local (condições comerciais, credenciais de API do fornecedor ficam no sistema que integra) |
| **Transportadoras** — empresas e contatos | **SINGU V2** | Loggi, Lalamove, Estoki, Supply, Finance | `singu_transportadora_id` + dados de domínio local (rotas, tabelas de frete, credenciais de API ficam no Loggi) |
| **Agentes de IA** (prompts, versões, base de conhecimento, modelos, treino) | **Fator X V2** | Todos os sistemas que usam IA | `fatorx_agente_id` (o sistema chama o Fator X para executar) |
| **Comunicação** — conversas e mensagens de WhatsApp e e-mail, internas e externas | **Zapp Web V2** | Todos (enviam pela API do Zapp; leem o histórico) | `zapp_conversa_id`, `zapp_mensagem_id` |

## 2.2 Os donos dos documentos do pedido (dados transacionais)

| Documento | Dono | Chave universal | Onde está duplicado hoje |
|---|---|---|---|
| Orçamento | **Gifts** gera; Champions acompanha | `gifts_orcamento_id` | Champions `quotes`/`quotes_inbound` (espelho), Singu `proposals`, Sicoob `quotes`, Lux `deals` |
| **Pedido** (e itens) | **Champions** | `champions_pedido_id`, `champions_item_id` | Gifts `orders`, Estoki `orders` (pedido de venda local), Sicoob `sicoob_orders`; pipelines paralelos em Singu, Zapp, Fator X, Hello, Lux — **CRÍTICO** |
| Análise de crédito | **Finance** | `finance_analise_id` | Champions guarda só o status (correto) |
| O.S. (mockup e fechamento) | **Design** | `design_os_id` | A O.S. não guarda o pedido do Champions — **ALTO** |
| Pedido de compra | **Supply** | `supply_pedido_compra_id` | Finance `pedidos_compra`, Estoki `purchase_orders`, Champions `supplier_orders` — **ALTO** |
| Título (receber/pagar), boleto, NF | **Finance** | `finance_titulo_id`, `finance_nf_id` | Sicoob (pagamentos/notas próprios), Estoki `nfe_documents`, Supply `fiscal_documents`; título liga ao pedido pelo **número do negócio no Bitrix** — **CRÍTICO** |
| Recebimento e triagem | **Estoki** | `estoki_recebimento_id` | Supply `receiving_checklists`, Loggi `coletas.qtd_recebida` |
| Ordem de gravação e de manuseio | **Fast** | `fast_ordem_id` | — |
| Coleta, entrega, rastreio | **Loggi** (Lalamove para corridas urbanas) | `loggi_coleta_id`, `loggi_entrega_id`, `lalamove_corrida_id` | Estoki `shipments`/`romaneios`, Fast `shipments`, Sicoob `sicoob_order_shipments` |
| Conversa / ticket | **Zapp** | `zapp_conversa_id` | Champions, Singu, Hello, Fator X, Finance têm conversas próprias |

## 2.3 Situação hoje: onde a regra é quebrada (resumo da auditoria)

| Dado | Cadastros paralelos (duplicados) encontrados no código | Gravidade |
|---|---|---|
| **Clientes** | Champions `clients` (casa cliente **por e-mail**, descarta o id do Singu que chega com o orçamento); Finance `clientes` (crédito e cobrança sobre cadastro próprio); Loggi `clientes`; Estoki `clientes`; Design `clients`/`client_contacts`; Lux `companies`/`stakeholders` (não envia ao Singu); Hello `contacts` (vêm do **Bitrix**, não do Singu); Zapp `contacts` (4.346, inclui fornecedores e transportadoras); Fator X `crm_companies`; Fast e Lalamove em texto livre; dentro do próprio Singu convivem `companies`, `clients` e `customers` | **CRÍTICA** |
| **Fornecedores** | 6 cadastros: Gifts `suppliers`, Supply `fornecedores`, Finance `fornecedores`, Champions `suppliers`, Loggi `fornecedores`, Estoki `suppliers`. O Singu (dono) **não tem tela** de fornecedor (`suppliers` sem escrita no código) | **ALTA** |
| **Transportadoras** | Loggi `transportadoras` (cadastro completo), Fast `shipping_providers`, Estoki/Supply/Sicoob em texto. O Singu **não tem tela** de transportadora | **ALTA** |
| **Produtos e personalização** | Champions `products` (supõe id igual ao do Gifts), Zapp `products`, Design `catalog_products`, Supply `produtos`, Estoki `produtos` (espelho por SKU, mas editável), Fast `techniques` próprias; no Gifts há **duas** tabelas de técnica e nenhum código de técnica utilizável pelos outros | **ALTA** |
| **Colaboradores/cargos** | Task Gifts (`profiles`, `departments`, `positions`), Sentinela (`employees`, `departments`), People Hub (RH completo paralelo), Visão (perfil local), Hello (departamentos do Bitrix), Zapp, Champions (`salespeople`), Finance (`vendedores`), Singu (`users`). **Nenhum sistema guarda `dp_colaborador_id`.** O DP V3 tem departamentos e cargos de **demonstração** e é alimentado pelo Bitrix | **CRÍTICA** |
| **Agentes de IA** | Só o Sales Machine usa o Fator X. Pelo menos **179 funções** chamam IA com prompt próprio (Singu 35, Champions 30, Hello 22, Finance 21…) | **ALTA** |
| **Comunicação** | Oito sistemas mandam WhatsApp sem o Zapp (Singu, Champions, Fator X, DP, Sentinela, Visão, Loggi, site Promo Brindes); comunicados internos do DP fora do Zapp; Lalamove já usa o Zapp mas com envio direto de reserva | **ALTA** |
| **Chave de ligação** | Hoje a chave universal **de fato** é o **ID do Bitrix24** (`bitrix_company_id`, `bitrix_deal_id`, `bitrix_user_id`…) em 10 sistemas. Quando o Bitrix sair, essas ligações somem | **CRÍTICA** |

**Exceção grave à regra:** o DataHub do Fator X **grava, altera e apaga direto** nos bancos do Singu e do Gifts (`Fator_X_V2/supabase/functions/datahub-query/index.ts:704,781,844,877`), conferindo só se a pessoa está logada. Isso viola "nunca editar fora do dono" e precisa virar chamada à API do dono.

**Já seguem o desenho certo (servem de modelo):** o site Promo Brindes V1 lendo o catálogo do Gifts por views; o espelho de produtos do Estoki por SKU (falta torná-lo só leitura); o mapa `entity_map.singu_id` do Sales Machine; o vínculo `crm_contact_links` do Zapp com o Singu; o `pim_product_id` (id do Gifts) nas solicitações do Supply; o canal `channels/zapp.ts` do Lalamove.

## 2.4 Como um sistema deve ler do dono (padrão único)

1. **Chave lógica, não cópia.** Guardar só o id do dono (`singu_empresa_id`, `gifts_produto_id`, `dp_colaborador_id`…), com índice. Não há chave estrangeira física entre bancos (são projetos Supabase diferentes); a validação é pela API do dono.
2. **Leitura por API do dono** (edge function assinada) para telas de busca/seleção: "Selecionar do Singu", "Selecionar produto do Gifts", "Selecionar colaborador do DP".
3. **Espelho somente leitura**, quando a leitura precisar ser rápida ou fora do ar do dono: tabela local alimentada **só por evento do dono** (outbox → webhook), com trigger/RLS que bloqueia escrita por usuário.
4. **Fotografia do documento:** orçamento, pedido, O.S. e NF guardam os valores **do momento** (preço, especificação, endereço). Isso não é duplicação de cadastro; é o registro histórico do documento.
5. **Correção sempre no dono:** botão "abrir no Singu/Gifts/DP" em vez de formulário local.
6. **O ID do Bitrix** é usado só como ponte de reconciliação na migração e depois congelado.

## 2.5 Identificadores universais

| Identificador | Dono | Deve aparecer em |
|---|---|---|
| `singu_empresa_id` / `singu_contato_id` | Singu | Champions, Gifts, Finance, Design, Estoki, Fast, Loggi, Lalamove, Zapp, Hello, Lux, Fator X, Sicoob, sites |
| `singu_fornecedor_id` / `singu_transportadora_id` | Singu (empresa com papel) | Gifts, Supply, Finance, Loggi, Estoki, Fast, Champions |
| `gifts_produto_id` / `gifts_variante_id` / `gifts_tecnica_id` / `gifts_orcamento_id` | Gifts | Champions, Design, Supply, Estoki, Fast, Zapp, Singu, Finance (fiscal por produto) |
| `champions_pedido_id` / `champions_item_id` | Champions | Design, Supply, Finance, Estoki, Fast, Loggi, Lalamove, Singu, Sicoob, Gifts |
| `design_os_id` | Design | Supply, Fast, Estoki, Champions |
| `supply_pedido_compra_id` | Supply | Finance, Estoki, Loggi |
| `finance_titulo_id` / `finance_nf_id` | Finance | Champions, Loggi, Estoki |
| `loggi_coleta_id` / `loggi_entrega_id` | Loggi | Champions, Estoki, Fast |
| `fast_ordem_id` | Fast | Design, Estoki, Champions |
| `dp_colaborador_id` / `dp_cargo_id` / `dp_departamento_id` | DP V3 | Perfil de login de **todos** os sistemas |
| `fatorx_agente_id` | Fator X | Toda função que usa IA |
| `zapp_conversa_id` / `zapp_mensagem_id` | Zapp | Champions, Finance, Supply, DP, Loggi, Lalamove, Singu |

## 2.6 Plano para eliminar a duplicação sem perder nada (resumo)

Nada é apagado: o cadastro paralelo é casado com o dono, migrado, lido do dono, bloqueado para escrita e só então **arquivado** (renomeado com data), nunca excluído sem aval do dono.

| Onda | O que acontece | Exemplo |
|---|---|---|
| **0 — Decisões e contratos** | Decisões do dono (Parte 10); o Singu ganha telas de fornecedor e transportadora; o Gifts elege uma tabela de técnica; o Singu elege uma entidade de empresa; contratos de API de leitura de cada dono | API `singu/empresa`, `gifts/produto`, `dp/colaborador`, `zapp/enviar`, `fatorx/executar` |
| **1 — Guardar a chave do dono** | Colunas novas (vazias) com a chave do dono em todas as tabelas paralelas; casamento por CNPJ → ID Bitrix → e-mail → telefone → SKU; o que não casar vai para revisão humana | Finance `clientes.singu_empresa_id` |
| **2 — Migrar para o dono** | Registros que só existem no paralelo são criados no dono pela API; o id volta | Fornecedores do Supply/Finance/Loggi criados no Singu |
| **3 — Trocar a leitura** | Telas passam a ler do dono; formulários viram "selecionar do dono" | Champions lê cliente do Singu e produto do Gifts |
| **4 — Bloquear escrita** | Tabela paralela vira espelho somente leitura; monitor de divergência por 30 dias | RLS só para o papel de sincronização |
| **5 — Arquivar** | Depois de conferir o conteúdo: renomear `_arquivo_<data>_…` com backup | — |

Prioridade por risco ao dinheiro: **Finance** (clientes, fornecedores, título ligado ao Bitrix) → **Champions** (clientes por e-mail, produtos, vendedores) → **Supply** (fornecedores) → **Loggi** (clientes, fornecedores, transportadoras).


---

# PARTE 3 — A JORNADA DO PEDIDO (LINHA DO TEMPO MESTRE)

Esta é a linha do tempo completa de um pedido de brinde personalizado, do primeiro contato até a recompra. Cada passo diz: **quem faz** (departamento e cargo, polo), **em qual sistema**, **o que entra e o que sai** (evento entre sistemas), **o que o vendedor vê no Champions**, **que mensagem sai pelo Zapp**, **como era no Bitrix24** e **como está hoje**.

Fontes: arquitetura aprovada pelo dono (`Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`), decisões de 06/12/2026, dossiês `sistemas/*.md` (seção 7 de cada um), `anexos/BITRIX24-LINHA-DO-TEMPO.md` §3–§4, `anexos/ORGANOGRAMA.md` §4 e §7, processos do servidor (`Visão\Gestão`, `Promo Supply\01 - Ideias e Requisitos\Processo - Compras`, `Promo Design\02 - Planos e Análises\POPs_PROMO_BRINDES_Orcamentos_Artes.docx`, `Loggi Flow\02 - Planos e Análises\processos_logistica.pdf`).

## 3.0 Visão rápida — as 8 fases e 45 passos

```
FASE 0  CAPTAÇÃO ............ P01 ICP → P02 carteira → P03 prospecção → P04 lead pelo site → P05 atendimento
FASE 1  ORÇAMENTO ........... P06 oportunidade → P07 montar orçamento → P08 layout/mockup → P09 revisão
                              → P10 proposta pronta → P11 envio ao cliente → P12 negociação/follow-up → P13 decisão
FASE 2  PEDIDO .............. P14 conversão em pedido → P15 dados cadastrais → P16 análise de crédito
                              → P17 formalização por e-mail → P18 desagrupar itens → P19 contas a receber + pré-frete
FASE 3  O.S. E COMPRA ....... P20 fechamento da O.S. → P21 solicitação/cotação → P22 ordem de compra
                              → P23 pagamento ao fornecedor → P24 produção no fornecedor/peça piloto → P25 liberação p/ coleta
FASE 4  LOGÍSTICA DE ENTRADA  P26 escolha do modal → P27 coleta e transporte
FASE 5  OPERAÇÃO SP ......... P28 recebimento/conferência → P29 triagem/CQ → P30 armazenagem/reserva
                              → P31 agendamento da gravação → P32 gravação (interna) / P32b gravação externa
                              → P33 manuseio/embalagem → P34 pedido completo/romaneio
FASE 6  FATURAR E EXPEDIR ... P35 frete final → P36 NF + boleto → P37 despacho → P38 rastreio → P39 entrega/comprovante
FASE 7  DEPOIS DA ENTREGA ... P40 cobrança/baixa → P41 pagamento de frete/conciliação → P42 pós-venda/NPS
                              → P43 ocorrências/trocas → P44 comissão → P45 recompra/carteira
```

**Regra dos três caminhos do produto** (define a ordem da Fase 3; regra do dono + campo `GRUPO | PRODUÇÃO` do Bitrix):

| Grupo de produção | Exemplo | Ordem |
|---|---|---|
| **Pronta-entrega liso** (personalizado na Promo) | caneta, garrafa, mochila em estoque no fornecedor | Compra **e** fechamento da O.S. **ao mesmo tempo** → coleta → triagem → **gravação na Fast** → manuseio |
| **Fabricado liso** (fabricado sob encomenda, gravado na Promo) | produto feito sob medida sem marca | O.S./ficha técnica antes ou junto da compra → produção no fornecedor → coleta → triagem → gravação na Fast |
| **Fabricado personalizado** (já vem personalizado do fabricante) | boné bordado, camiseta estampada | **Design fecha a O.S. ANTES da compra** → compra com sinal → **Compras acompanha a produção** (1ª peça/peça piloto) → saldo → coleta → triagem (confere contra a O.S.) → manuseio |
| **Gravação terceirizada** | técnica que a Fast não faz | Material liso vai do estoque (ou do fornecedor) para a gravadora externa → volta → triagem → manuseio |

**Status do pedido que o vendedor deve ver no Champions (ALVO)** — proposta que junta o funil "Visão 360º | Pedidos" (funil 42) e o "Visão 360º | Item" (funil 1722) que o dono desenhou no Bitrix, com o sistema que produz cada status:

| # | Status no Champions (por item e consolidado no pedido) | Quem grava (evento) |
|---|---|---|
| 1 | Pedido criado | Champions (`pedido.criado`) |
| 2 | Aguardando crédito / Crédito aprovado / Crédito reprovado | Finance (`credito.decidido`) |
| 3 | Pedido formalizado com o cliente | Champions (`pedido.formalizado`) |
| 4 | Em fechamento de O.S. / O.S. fechada | Design (`os.em_fechamento`, `os.fechada`) |
| 5 | Em cotação / Comprado | Supply (`compra.em_cotacao`, `compra.emitida`) |
| 6 | Aguardando pagamento ao fornecedor / Fornecedor pago | Finance (`pagamento.efetuado`) |
| 7 | Em produção no fornecedor / Peça piloto em aprovação / Atrasado | Supply (`compra.producao`, `compra.peca_piloto`, `compra.atraso`) |
| 8 | Liberado para coleta / Em transporte para a Promo | Supply / Loggi (`compra.coleta_autorizada`, `coleta.em_transito`) |
| 9 | Recebido / Em triagem / Triagem aprovada / Divergência | Estoki (`recebimento.conferido`, `triagem.ok`, `triagem.divergencia`) |
| 10 | Aguardando gravação / Em gravação / Gravado | Fast (`gravacao.agendada`, `gravacao.iniciada`, `gravacao.concluida`) |
| 11 | Em manuseio / Embalado | Fast (`manuseio.iniciado`, `manuseio.concluido`) |
| 12 | Pedido completo — aguardando faturamento | Estoki (`pedido.completo`) |
| 13 | Faturado (NF + boleto enviados) | Finance (`nf.autorizada`, `boleto.emitido`) |
| 14 | Despachado / Em trânsito / Risco de atraso / Atrasado | Loggi (`pedido.despachado`, `entrega.status`) |
| 15 | Entregue (com comprovante) | Loggi / Lalamove (`pedido.entregue`) |
| 16 | Pago / Em atraso / Inadimplente | Finance (`titulo.pago`, `titulo.vencido`) |
| 17 | Pós-venda realizado / Ocorrência aberta | Champions / Estoki (`posvenda.realizado`, `ocorrencia.aberta`) |

> HOJE o Champions só tem `pending → confirmed → preparing → shipped → delivered` (+ `cancelled`) e `credit_status`, e **ninguém grava** `preparing`, `shipped` nem `delivered` (`sistemas/Promo_Champions_V2.1.md` §4.4).

---

## FASE 0 — CAPTAÇÃO (antes de existir o pedido)

| Passo | Quem (cargo · depto · polo) | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P01 Selecionar empresas do perfil ideal (ICP)** | Inteligência de Dados / LDR · Comercial · RV | **Promo Lux V2** → **SINGU V2** | O Lux varre fontes (CNPJá, LinkedIn, Instagram, Google Maps, sites), pontua pelo ICP e **cadastra no Singu** empresa (`NAO_ATIVADO`) e contatos com telefone/WhatsApp/e-mail. O Singu deduplica por CNPJ. | → `empresa.icp_encontrada` (Lux) → Singu cria empresa/contatos | SPAs 1316 Empresas, 1328 Stakeholders (funis CNPJá, raspagem, Agente IA → validação → duplicidade → cadastrado) | **[PLANEJADO]** Lux não envia nada ao Singu; a única saída do Lux é o Bitrix (SPA 1328), sem envio comprovado. Lux tem 5 empresas e 12 contatos em produção. |
| **P02 Distribuir carteira** | Coordenador comercial · Comercial · RV | **SINGU V2** | Empresa ganha dono (`customers.vendedor_id`); vendedor tem 15 dias para agir; rodízio semanal devolve ao anel empresas sem compra há 180 dias. | ← Singu → `carteira.atribuida` (Champions e Zapp leem) | Campo "Responsável atual / Histórico carteira comercial" na Empresa | **[PARCIAL]** motor existe, 0 rotações; Zapp tem regra de carteira própria (`client_wallet_rules`) sem sincronia. |
| **P03 Prospecção ativa** | SDR (Assistente de Vendas) · Comercial · RV | **Promo Champions** (cadências, `/sdr`, coluna "Ativação (SDR)") + **Hello V3** (ligação/discador) + **Zapp V2** (WhatsApp/e-mail) — telefones vêm do **Singu** | SDR liga/escreve, registra atividade, qualifica e passa ao Closer. | Singu (contato) → Champions (oportunidade `lead → qualified`) | Lead (telefonia/e-mail/Whatcrm) + SPA 2010 Comercial SDR | **[PARCIAL]** Champions tem pipeline e cadências (0 cadências cadastradas); Hello não grava nos sistemas próprios (só no Bitrix); Zapp não envia por API. |
| **P04 Lead pelo site** | Cliente (sozinho) | **Sites** Promo Brindes V1 / Premium V1 / Brindes Sicoob V2 | Cliente navega no catálogo (lido do Gifts) e pede orçamento ou compra (Sicoob). | Site → `lead.criado` → Singu (empresa/contato) + Champions (oportunidade, para o vendedor da carteira) | n8n Gifts Store → Bitrix | **[PARCIAL]** o site V1 grava no próprio banco e manda e-mail (Resend) para adm01@; vendedor redigita. Sicoob: saída para Bitrix desligada em 28/11; 0 orçamentos reais. Premium: só prévia. |
| **P05 Atendimento (1º contato e conversa)** | Closer / atendente · Comercial · RV | **Zapp Web V2** (WhatsApp/e-mail), ficha 360° do **Singu** ao lado; **Fuxico** lê o Gmail e informa o Champions | Conversa nasce na fila, é distribuída ao vendedor da carteira; ao encerrar, a interação vai para o histórico do cliente (Singu) e vira oportunidade no Champions. | Zapp → `atendimento.encerrado` → Singu (histórico) e Champions (oportunidade) | Canal Aberto / Whatcrm → Lead | **[PARCIAL]** 10.089 mensagens recebidas em 7 dias e só 3 respostas pela tela (atendimento é no celular); fila de envio ao Singu com 474 itens parados (faltam 2 segredos). |

---

## FASE 1 — ORÇAMENTO

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P06 Abrir a oportunidade** | Closer · Comercial · RV | **Champions** (`/pipeline`) | Oportunidade em "Qualificado" ligada à empresa/contato do Singu (por `singu_empresa_id`). | Singu → Champions | Negócio / Orçamento "⚠ Solicitações" | **[PARCIAL]** Champions usa tabela própria `clients`, não lê o Singu. |
| **P07 Montar o orçamento** | Closer · Comercial · RV | **Promo Gifts V4** | Busca produto (catálogo multi-fornecedor: XBZ, Stricker/SPOT, Asia, Só Marcas), confere estoque, escolhe cor, **técnica, local, nº de cores e tamanho da gravação** (regras de personalização do Gifts), simula preço (VP + VG) × M, frete CIF/FOB, desconto; acima da alçada → `pending_approval` para o Coordenador. Cliente escolhido vem do **Singu**. | Singu (cliente) → Gifts → orçamento `draft` | Orçamento (QUOTE) etapas 1–2; SPA 2018 Cotações Comercial | **[REAL]** catálogo (~8,5 mil produtos, ~28 mil preços de gravação) e montagem; **uso real baixo** (~4 orçamentos). Regras de produto aprovadas em 04–05/12 (código Promo, multi-fornecedor, gravação por categoria) ainda não implementadas. |
| **P08 Pedir layout/mockup** | Closer pede; **Coordenador de Criação** distribui e aprova; **Designer** cria · Artes · RV | **Promo Design V2** (O.S. de criação), aberto pelo **Gifts** | Briefing + logo + produtos → fila da coordenação (normal/prioridade) → designer → 1 mockup por produto → aprovação técnica da coordenação (ou correção com motivo) → mockup volta ao orçamento. SLA alvo: 8 h úteis (alertas 4 h/8 h). | Gifts → `layout.solicitado` → Design → `layout.aprovado_coordenacao` → Gifts/Champions | Orçamento "✨ Solicitação | Layout" → robô 522 → SPA 1114 Artes | Criação (funis 52 Coordenação e 56 Designer) + 2284 Item | Orçamento; robô 1786 devolve | **[PLANEJADO]** Design não recebe nada de outro sistema; o mockup é feito à mão no `/mockup/editor` sem vínculo com orçamento; a operação real de Artes continua no Bitrix + app `fechamento-artes` da VPS. IA do Design parada (sem chave OpenRouter). |
| **P09 Revisão do vendedor** | Closer | **Gifts** | Vendedor revisa o mockup; se precisar, devolve com motivo (volta ao mesmo designer, rodadas sem limite). | Gifts → `layout.correcao` → Design | Orçamento "⚡ Revisão | Layout" / "⚠ Correção | Layout" (robôs 1716 → 756) | **[PLANEJADO]** |
| **P10 Proposta pronta** | Closer | **Gifts** (PDF da proposta com mockups) → **Champions** | Gifts gera PDF e envia o orçamento **completo** (cabeçalho + itens + gravação + grupo de produção + mockups) ao Champions. | Gifts → `orcamento.enviado` → Champions (`quotes` visível ao vendedor) | n8n "Proposta Comercial PDF" (Gotenberg); "⚡ Revisão PDF" | **[QUEBRADA]** botão "Sincronizar com Promo Champions" aponta para o banco antigo (`rapjswienfhkobhlamxb`); leva só cabeçalho; cai em `quotes_inbound` (só admin). Gifts ainda grava no Bitrix (`sync-quote-bitrix`). |
| **P11 Enviar ao cliente** | Closer | **Champions** → **Zapp V2** | Champions manda a proposta por WhatsApp e/ou e-mail **pelo Zapp**, com link assinado de aprovação (válido 30 dias). | Champions → `mensagem.enviar` → Zapp; status `sent`, pipeline `proposal` | Robô 1714 (Whatcrm linha 44 / e-mail) | **[PARCIAL]** `send-quote-to-client` envia e-mail (Resend) **[REAL]** e WhatsApp **direto pela Evolution** (sem Zapp; sem credencial). |
| **P12 Negociação e follow-up** | Closer | **Champions** (cadência `quote_followup`, `/follow-up`) + **Zapp** | Lembretes, cadência, aviso de vencimento em 3 dias, expiração automática; conversas registradas. **Fuxico** avisa abertura de e-mail. | Champions ⇄ Zapp | "✳ Negociação" e "⏱ Acompanhar | Follow Up" (sem prazo; SPA 1954 só desenho) | **[PARCIAL]** cron de expiração **[REAL]**; 0 cadências; Fuxico marca como enviado o que não envia. |
| **P13 Decisão do cliente** | Cliente aprova pelo link/e-mail; Closer registra | **Champions** | **Aprovado** (registro da aprovação do cliente: link assinado ou e-mail) ou **Perdido** (com motivo de perda obrigatório). Gifts recebe o status de volta. | Champions → `orcamento.aprovado` / `orcamento.perdido` → Gifts | "✅ Orçamento Aprovado" (robô 490 cria Negócio funil 30) / "⚠ Perdemos" (sem motivo) | **[PARCIAL]** botão "Aprovar" **[REAL]** (é o vendedor que clica; **não há aprovação do cliente por e-mail**); motivo de perda não existe; a volta Champions → Gifts provavelmente trava (Gifts só aceita "aprovado" em rascunho). |

---

## FASE 2 — PEDIDO

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P14 Converter em pedido** | Closer | **Champions** | "Converter em venda": venda `won`, pedido `confirmed` com itens copiados do orçamento; orçamento `converted`. | → `pedido.criado` (para Finance, Design, Supply, Loggi, Singu) | Negócio funil 30 "⚡ Validar Dados" | **[REAL]** (`fn_convert_quote_to_sale`); 100% das vendas atuais são dados de teste. |
| **P15 Validar dados cadastrais e de faturamento** | Closer | **Champions** lendo **Singu** | CNPJ, razão social, IE, endereço de faturamento e de entrega (alternativo), pedido de compra do cliente, empresa emissora (nossa), modo fiscal. Dados corrigidos **no Singu**, nunca no Champions. | Singu → Champions | BizProc 4536 → n8n "Adicionar Dados da Empresa" (só se alguém disparar) | **[PLANEJADO]** Singu tem os dados; Champions não lê. |
| **P16 Análise de crédito** | **Financeiro – Contas a Receber** (analista de crédito); decisão final **Diretora Financeira** · RV | **Promo Finance V2** | Obrigatória na 1ª venda (e, pelo plano, quando o pedido passar do limite). Valida Receita, processos (Escavador), consulta financeira (Serasa planejado), define **limite, nº de parcelas (até 60), sinal**; reprovado → vendedor decide com o cliente (à vista/sinal). | Champions → `credito.solicitado` → Finance → `credito.decidido` → Champions | Funil 30 "⚠ Análise Cadastral 1ª Venda" → SPA 2006 (Receita → Escavador → Consulta financeira → Aprovado/Reprovado) — **opcional e sem campo de parcelas** | **[REAL]** nos dois lados (outbox com reenvio); ~120 análises em produção; Escavador e consulta financeira digitados à mão; Serasa, validade de 90 dias e sinal de 50% só no plano. |
| **P17 Formalizar o pedido com o cliente (por e-mail)** | Closer | **Champions** → **Zapp** (e-mail) | Pedido de venda em PDF (itens, gravação, prazos, condições de pagamento aprovadas pelo crédito, endereço) enviado por e-mail; o cliente responde "de acordo" (ou aprova pelo link) — fica **documentado**. Só então o pedido segue para Compras e Artes. | Champions → `pedido.formalizado` | Existia em 2025 (funil 30: Gerar PDF → Enviar → Aguardar aprovação); **removido** na versão de 2026 | **[PLANEJADO]** não existe no Champions. |
| **P18 Desagrupar o pedido em itens** | Closer (classifica); regra automática | **Champions** | Cada item ganha o **grupo de produção** (pronta-entrega liso / fabricado liso / fabricado personalizado / gravação externa), a especificação de gravação (vinda do Gifts) e a **data-limite de despacho**. Cada item vira um evento para Design e Supply. | → `pedido.item.criado` (Design, Supply) | Robô 736 → SPA 2054 Item | Negócio (+ NF 1474 e Planejamento Log 1452); n8n "Classificar Grupo Produto" (nenhum robô dispara) | **[PARCIAL]** cada item liberado vai ao Supply (`pedido.criado`, outbox) **[REAL]**; Design não recebe; grupo de produção não chega (Gifts não manda). |
| **P19 Nasce a conta a receber + planejamento de frete** | Automático | **Finance** (títulos conforme parcelas) + **Loggi** (pré-cotação de frete de saída) | Finance cria os títulos a receber (ex.: 21/28 dias da entrega, ou 50/50); Loggi pré-seleciona transportadora pela rota/peso estimado. | Champions → `pedido.formalizado` → Finance, Loggi | SPA 1674 Contas a Receber (nada a preenchia); SPA 1452 Planejamentos Log (cotação automática em URL de teste) | **[PLANEJADO]** (FI-21; LO-01). |

---

## FASE 3 — ORDEM DE SERVIÇO E COMPRA

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P20 Fechamento da O.S.** | **Coordenador de Fechamento de Arquivos / Arte-finalista** · Artes · RV; **Compras aprova** a ficha | **Promo Design V2** | Recebe o item (com `pedido_id`, `item_id`, nº do orçamento); fila Programado/Urgente/Diário; monta a ficha técnica (técnica, local, tamanho, cores/Pantone, nuance, 1ª peça, tiragem +2%) validada pelas regras de personalização do **Gifts**; Compras aprova; arquivo final (URL assinada + hash) vai ao destino: **fornecedor/gravadora externa (via Supply)** ou **Fast (gravação interna)**. **Fabricado personalizado: fecha ANTES da compra.** | Champions → `pedido.item.criado` → Design → `os.fechada` → Supply e/ou Fast; status → Champions | Robô 1810 → SPA 1118 Fechamento O.S. (funil 54: Solicitações → Programado/Urgente/Diário → Realizando → Correção → Aprovação Compras → Aprovado → Finalizado); robô 1458 manda o arquivo à Ordem de Compra | **[PARCIAL]** O.S. digitada à mão, sem nº do pedido; ao ficar "Pronta" vira ordem no Fast **sem arquivo, cores nem pedido** **[REAL]**; Supply recebe O.S. do Design por `receive-os-sync`; operação real ainda no Bitrix + `fechamento-artes`. |
| **P21 Solicitação de compra e cotação** | **Analista / Coordenador de Compras** · Compras · RV | **Promo Supply V2** | Solicitação nasce do item; alçada (baixo valor aprova sozinho; acima → workflow); cotação com fornecedores do produto (**lista de fornecedores do produto vem do Gifts; contatos do fornecedor vêm do Singu**); envio da cotação pelo **Zapp**; ranking (mais barato / mais rápido); fornecedor selecionado. Para gravação externa, cota gravadoras (matriz: Artstilo, Polo, Makestamp, JP, LK…). | Champions/Design → Supply; Supply → Zapp (fornecedor) | SPA 2212 Solicitação Revenda (funil 1580 PE Liso automatizado; 1590/1592 Fabricado e 1594 Gravação só desenho) | **[PARCIAL]** 284 solicitações do Champions presas em triagem sem valor; 0 regras de alçada; nenhuma cotação desde 06/08. |
| **P22 Ordem de compra ao fornecedor** | Comprador | **Supply** | Ordem de compra; pedido automático por API (XBZ, SPOT) ou semiautomático por e-mail/WhatsApp (Zapp); confirmação do fornecedor. | Supply → `compra.emitida` → Champions, Finance (previsão), Loggi (previsão de coleta) | SPA 2216 Ordem Compra (robô 3062 → n8n API XBZ/SPOT) | **[PARCIAL]** sincronização XBZ (única com uso real, ~220 pedidos) parada desde 04/12; nenhum evento sai do Supply (fila de saída vazia). |
| **P23 Pagamento ao fornecedor** | Comprador solicita; **Contas a Pagar** executa; **Diretora Financeira / Gestão** aprova acima da alçada · Financeiro · RV | **Supply** → **Finance** | Supply pede o pagamento (valor, vencimento, PIX/boleto, sinal 50% no fabricado); Finance valida chave PIX/boleto, aplica a alçada (sem autoaprovação), paga e devolve o comprovante; Supply envia o comprovante ao fornecedor pelo Zapp. **Compras nunca paga sozinho.** | Supply → `pagamento.solicitado` → Finance → `pagamento.efetuado` → Supply → Zapp | Robô 3066 → SPA 1136 Contas a Pagar (alçada > R$ 3.000, validação PIX que aprova tudo, pagamento PIX via n8n em URL de teste); robô 1280 devolve; robô 3096 envia comprovante. **Boleto sem alçada.** | **[PLANEJADO]** (FI-10..14). Supply tem tabela `pagamentos` e status "PAGO" próprios (fere a regra "só o Finance paga"); Finance tem `pedidos_compra` próprio (fere "só o Supply compra"). Alçada de R$ 5.000 com quórum existe só para contas lançadas no Finance. |
| **P24 Acompanhar produção no fornecedor** | Coordenador de Compras (acompanhamento) | **Supply** (+ **Champions/Zapp** para o cliente aprovar a 1ª peça) | Prazo normal / risco de atraso / atrasado; **peça piloto (1ª peça) aprovada** pelo cliente (fabricado) ou por Compras; saldo de 50% antes da coleta; % de perda; avisos ao vendedor. Gravação externa: O.S. enviada à gravadora e confirmada. | Supply → `compra.producao`, `compra.peca_piloto` → Champions (vendedor pede aprovação ao cliente) | SPA 2226 Acompanhamento Pedidos (1606 PE Liso automatizado; 1608/1610 Fabricado e 1612/1614 Gravação só desenho) | **[PARCIAL]** só `status_producao` (pendente → primeira_peca → em_producao → personalizando → concluido); faltam 1ª peça do cliente, O.S. enviada/confirmada, liberação, % de perda. Compras opera por WhatsApp, planilha e Bitrix. |
| **P25 Liberar para coleta** | Comprador | **Supply** → **Loggi** | Material pronto no fornecedor/gravadora: endereço de coleta, volumes, peso, NF do fornecedor, tipo de coleta (interna SP / externa). | Supply → `compra.coleta_autorizada` → Loggi | Robô 2454: interno → Lalamove 1690; SPOT entregando → Acompanhamento 1230; outros → Cotações 1218 | **[PLANEJADO]** (SU-29). |

---

## FASE 4 — LOGÍSTICA DE ENTRADA (fornecedor → Promo SP)

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P26 Escolher o modal e cotar** | **Compras-Logística / Coordenador de Logística** · RV | **Loggi Flow V2** | Loggi decide: corrida urbana em SP (fornecedor → gravadora → Promo) → **Lalamove V2**; transportadora → cotação multi-transportadora (Rodonaves, Melhor Envio por API; demais por WhatsApp via Zapp); motorista terceirizado validado (menos de 70 corridas exige aprovação da Gestão). Limite de corrida sem aprovação: decisão pendente (sugestão: RMSP até R$ 150). | Supply → Loggi → `frete.entrada.selecionado`; Loggi → `corrida.solicitar` → Lalamove | SPA 1218 Cotações Log; 1690 Lalamove (funis 730 automático, 876 agendamento, 1406 manual) | **[PARCIAL]** cotação avulsa sem vínculo com pedido; Rodonaves com cotação quebrada; Lalamove V2 com 50 pedidos de teste; operação real no Bitrix + 8 fluxos n8n. |
| **P27 Coleta e transporte até SP** | Logística acompanha | **Loggi** / **Lalamove** | Solicitada → em trânsito (posição do motorista) → chegou à expedição; comprovante de coleta; ocorrências (avaria, falta). | → `coleta.realizada` → **Estoki** (cria recebimento esperado) e Champions (status) | SPA 1222 Coletas (robô 1018 "Material Recebido" cria Expedição Entradas 1502); Lalamove `DT1690_730:UC_5XQMX0 → DT1502_474:UC_91T2ZK` | **[PARCIAL]** Loggi tem estados de coleta (`aguardando_liberacao → solicitada → em_transito → chegou_expedicao → conferencia_ok/divergencia → finalizada`), 0 coletas em produção, nada sai para o Estoki. |

---

## FASE 5 — OPERAÇÃO EM SÃO PAULO

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P28 Receber e conferir** | **Coordenador de Expedição (Entrada)**, Auxiliares de Expedição · SP | **Estoki V2** | Recebimento esperado já aberto pela coleta; importar XML da NF do fornecedor; conferir volumes, quantidade, peso, avaria (por volume, com foto); divergência → ocorrência ao fornecedor (Supply negocia). | Loggi → Estoki → `recebimento.conferido` / `recebimento.divergencia` → Supply, Champions | SPA 1502 Expedição Entradas (funil 474: Material em trânsito → Remessa recebida/Conferência → Conferida/Liberada → Enviado/Entregue Estoque-Triagem) — **sem robô de etapa** | **[PARCIAL]** importar NF cria lote `recebido` **[REAL]**; conferência por volume/balança/scan **[REAL]**; avaria por volume não é gravada; fornecedor e pedido de compra em texto livre; e-mail ao fornecedor manual. |
| **P29 Triagem / controle de qualidade** | **Coordenador de Estoque e Triagem**, Especialistas de Triagem · SP | **Estoki** | Comparar o físico com a **O.S.** (tamanho, cor, qualidade), amostragem AQL, fotos obrigatórias, até 4 repescagens; prioridade: 1º eventos, 2º prazo curto, 3º restante; reprovado → conserto interno, troca ou devolução (XBZ: ticket e crédito). | Estoki → `triagem.ok` → Fast, Champions; `triagem.reprovada` → Supply (reposição) | SPA 2178 Recebimento Estoque (funis 1516 Recebimento, 1568 Triagem, 1570 Conserto, 1566 Trocas, 1572 Devolução); BizProc 4762 CQ | **[PARCIAL]** formulário de triagem com AQL e fotos existe, mas **aprovar a triagem não muda status nem cria armazenagem**; triagem criada sem lote. |
| **P30 Armazenar e reservar** | Estoquista (só ele guarda/retira nos porta-pallets) · SP | **Estoki** | Etiqueta por volume (QR `VOL-AAMM-NNNNNN`, "volume 1/3…"), endereço (porta-pallet/seção/andar), foto do armazenado, **reserva para o pedido**. | Estoki → `estoque.armazenado` | SPA 2186 Armazenagem (sem robô); 2194 Inventário | **[PARCIAL]** etiquetas de lote **[REAL]**; endereçamento manual; **não existe reserva por pedido**. |
| **P31 Agendar a gravação** | Coordenador de Gravação · SP | **Fast Gravações V2** | Item triado entra na fila da técnica/estúdio/máquina (Programada / Urgente / Diária) com a O.S. completa (arte, posição, cores, tiragem) vinda do Design. **Só entra se o material estiver liberado pela triagem.** Estoki separa e entrega na gravação (já desembalado e contado). | Estoki → `triagem.ok` + Design `os.fechada` → Fast → `gravacao.agendada` | 20 SPAs de Gravação (funil Planejamento: Criar Agendamento → Material Agendado → Urgente → Diária → Material Coletado → Em Gravação → Aprovação Peça Piloto → Finalizado; funis Studio por máquina FB01–04, LC01–02, ST01–09, TP01–04…) — **sem robô de entrada** | **[PARCIAL]** fila/Kanban com ~650 ordens **[REAL]**; ordem nasce da O.S. do Design, **não sabe se o material chegou**; fila só por técnica (sem estúdio/máquina/capacidade). |
| **P32 Gravar (interna)** | Líder de setor e Técnicos (serigrafia, tampografia, laser, UV, DTF, sublimação, hot stamping, prensa térmica…) · Gravação · SP | **Fast** | START da O.S. (hora de início), **peça piloto aprovada e guardada**, produção, finalização com quantidade produzida e **perdas** (categoria, foto). Perda acima da tiragem → aviso a Compras (reposição) e ao vendedor. Material coletado no estúdio pela Triagem/Estoque. | Fast → `gravacao.concluida` (+ `gravacao.perda`) → Estoki, Champions, Supply | Funil Studio "Aprovação | Peça Piloto"; BizProc "Aviso de Perdas" | **[PARCIAL]** Em Produção/Finalizado com operador e perdas **[REAL]**; **peça piloto não existe**; perdas não avisam ninguém. |
| **P32b Gravação externa (terceirizada)** | Compras (gravadora) + Logística + Estoque | **Supply** (O.S. à gravadora) + **Loggi/Lalamove** (ida e volta) + **Estoki** (saída e novo recebimento) | Estoki expede o material liso para a gravadora; gravadora grava (peça piloto aprovada por Compras); volta como nova coleta → recebimento → triagem contra a O.S. | Supply → `gravacao_externa.enviada`; Loggi → `coleta.realizada` | SPA 2226 funil 1612 Gravação Externa (desenho) | **[PLANEJADO]** |
| **P33 Manuseio e embalagem** | **Coordenador de Manuseio**, Operadores de Seladora/Shrink, Embaladores · SP | **Fast** (manuseio é o "braço da gravação") | Kit, montagem, selar, shrink, contagem, repescagem, peça piloto do kit, registro de perdas; liberado para coleta pela expedição. | Fast → `manuseio.concluido` → Estoki, Champions | SPA 1518 Manuseio (funil 492 Planejamento Times; Manu 01–10: Fila → Em Manuseio → Peça Piloto → Finalizado → Registro de Perdas → Liberado Coleta) — 0 itens, sem robô | **[PARCIAL]** tarefa de embalagem nasce sozinha com checklist/SLA no banco, **0 uso**; manuseio real guiado por planilha (`Manuseio - dd-mm-aaaa.xlsx`). |
| **P34 Pedido completo e romaneio** | Coordenador de Expedição (Saída) · SP | **Estoki** | Quando **todos os itens** do pedido estão gravados/embalados: separação, agrupar itens do pedido, contagem, volumes e peso reais → romaneio; BOX de saída (16 boxes). | Estoki → `pedido.completo` + `romaneio.pronto` → Loggi (frete final), Finance (faturar), Champions | SPA 1506 Expedição Saídas (funil 476: Material liberado → Contagem → Agrupar itens → Reagrupado → Relatório final → Impressão NF/Etiquetas → Conferência final → Box → Coletado); BizProc 4618 Conferência, 4622 Somar volumes | **[PARCIAL]** picking e romaneio **[REAL]** no Estoki, sem vínculo com pedido do Champions (pedidos e clientes digitados à mão no Estoki). |

---

## FASE 6 — FATURAR E EXPEDIR

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P35 Cotar o frete final** | Coordenador de Logística · RV | **Loggi** | Recotação com peso/volumes reais do romaneio; seleção (preço/prazo/performance; aprovação da Gestão Administrativa quando exigida); Lalamove para entrega urbana; retirada FOB pelo cliente. | Estoki `romaneio.pronto` → Loggi → `frete.selecionado` → Finance (NF), Estoki | SPA 1218 Cotações (robô 1110 "Transporte Selecionado" → cria Acompanhamento 1230 + NF 1470/1474 + Lalamove) | **[PARCIAL]** Cotação Multi-Canal **[REAL]** sem vínculo com pedido; seleção não grava nem chama ninguém. |
| **P36 Faturar: NF + boleto/PIX** | **Financeiro – Faturamento e Contas a Receber** · RV | **Promo Finance V2** (NF via Bling por empresa emissora; boleto por banco/Asaas) | Valida dados de faturamento (pedido de compra do cliente), escolhe CNPJ emissor e **modo fiscal** (faturamento ou simples remessa — regra herdada "NF de venda só depois da entrega"), emite NF, emite boletos conforme parcelas aprovadas no crédito, envia NF + boletos + pedido ao cliente **pelo Zapp** (e-mail e WhatsApp), janela de cancelamento de 24 h. | Loggi `frete.selecionado` + Estoki `pedido.completo` → Finance → `nf.autorizada` → Estoki (libera despacho), Loggi, Champions | SPAs 1474 NF Faturamento / 1470 Simples Remessa (robôs → n8n `nfe-bling`); 1238 Boleto (emissão manual; Asaas sandbox) | **[PARCIAL]** NF real sai do **Painel Financeiro da VPS** (n8n + Bling); no Finance V2 a NF é **simulador**; boleto Asaas em sandbox com 0 linhas. |
| **P37 Despachar** | Coordenador e Auxiliares de Expedição (Saída) · SP | **Estoki** (conferência final, etiqueta, BOX, coleta) + **Loggi** (registro do despacho) | Conferência final, etiquetas, NF anexada, coleta pela transportadora/Lalamove ou retirada. | Finance `nf.autorizada` → Estoki → `pedido.despachado` → Loggi, Champions | SPA 1506 (entrada pela NF emitida) + Box 1510 | **[PARCIAL]** despacho no Loggi exige NF digitada à mão. |
| **P38 Rastrear** | Logística · RV | **Loggi** | Em trânsito / risco de atraso / atrasado (faixas que se movem por data); ocorrências (extravio, avaria, SEFAZ, atraso); aviso ao vendedor e ao cliente **pelo Zapp**; página pública `/rastrear`. | Loggi → `entrega.status` → Champions; → Zapp (cliente) | SPA 1230 Acompanhamentos (só Rodonaves a cada 2 h; faixas não se movem por prazo) | **[PARCIAL]** Rodonaves (sincronizar/webhook) e Melhor Envio por consulta; demais manual; WhatsApp ao cliente sai **direto da Evolution**. |
| **P39 Entregar e comprovar** | Logística | **Loggi** / **Lalamove** | Comprovante de entrega (foto/assinatura), data de entrega. | → `pedido.entregue` → Champions (pós-venda), Finance (gatilho de vencimento 21/28 dias), Singu (ativa cliente) | SPA 1230 "Material Entregue" → robô 4436 manda comprovante ao vendedor (URL de teste) → 1234 Entregas | **[PARCIAL]** upload de comprovante existe; nada sai para Champions/Finance. |

---

## FASE 7 — DEPOIS DA ENTREGA

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P40 Cobrar e dar baixa** | Financeiro – Contas a Receber · RV | **Finance** + **Zapp** | Régua (lembrete → vence hoje → vencido 1/3/7 dias → negociação → jurídico/protesto) enviada pelo Zapp; baixa por conciliação (extrato OFX/Open Finance, webhook do banco/Asaas). | Finance → `titulo.pago` / `titulo.vencido` → Champions (vendedor vê), Singu (risco do cliente) | SPA 1238 funil 1452 Status Pagamento (nenhum robô move por data); conciliação 1432 sem robô; operação real nas planilhas ReceberBD | **[PARCIAL]** régua e conciliação existem com 0 uso. |
| **P41 Pagar frete e conciliar transportadora** | Logística + Contas a Pagar | **Loggi** → **Finance** | Fatura da transportadora conferida (peso cotado × cobrado), pedido de pagamento ao Finance (mesma alçada do fornecedor). | Loggi → `pagamento.solicitado` → Finance | SPA 1226 Pagamentos Log — **fora da alçada do Contas a Pagar** | **[PLANEJADO]** (LO-24/25). |
| **P42 Pós-venda e NPS** | Closer / CS · Comercial · RV | **Champions** + **Zapp** | Contato após a entrega, pesquisa NPS, registro de satisfação, oportunidade de recompra. | Loggi `pedido.entregue` → Champions → Zapp (pesquisa) | Negócio funil 0 Pós-venda (nada cria cartão) | **[PARCIAL]** telas de NPS, CS 360°, renovações **[REAL]** no código com dados de teste. |
| **P43 Ocorrências, trocas e devoluções** | Closer abre; Estoque/Triagem trata; Compras aciona fornecedor | **Champions** (ocorrência) → **Estoki** (`/trocas`) → **Supply** (fornecedor) → **Loggi** (reversa) | Defeito/falta/troca: logística reversa, triagem, conserto ou reposição. | Champions → `ocorrencia.aberta` → Estoki/Supply/Loggi | SPA 2178 funis 1566 Trocas / 1572 Devolução | **[PARCIAL]** `/trocas` **[REAL]** no Estoki, sem ligação com Champions. |
| **P44 Comissão** | Champions apura; Finance paga; Coordenador aprova | **Champions** → **Finance** | Comissão gerada quando a venda é ganha (closer + SDR); liberada para pagamento quando o título é pago (regra a confirmar); Finance paga. | Champions → `comissao.apurada` → Finance → `comissao.paga` | Campos de comissão no Negócio | **[PARCIAL]** geração e aprovação no Champions **[REAL]**; venda aprovada pelo botão "Aprovar" (`closed`) **não** gera comissão, só a conversão (`won`); Finance sem tabela de comissão. |
| **P45 Recompra e carteira** | Closer / Coordenador | **Singu** + **Champions** | Compra volta ao Singu (`registrar_pedido_erp`): ativa o cliente, zera o relógio de inativação, alimenta RFM e histórico; sem compra há 180 dias → volta ao rodízio. | Champions → `pedido.entregue`/`pedido.faturado` → Singu | Campo "Cliente ativado?" | **[PLANEJADO]** o elo pedido → carteira está quebrado (Champions não grava no Singu). |

---

## 3.9 Variações da jornada

| Situação | O que muda |
|---|---|
| **Cliente recorrente (2ª venda em diante)** | P16 (crédito) é pulado se o pedido couber no limite aprovado; o plano prevê reanálise quando passar do limite ou após 90 dias. Hoje o Champions só pede crédito na 1ª venda. |
| **Crédito reprovado** | O vendedor decide com o cliente (pagamento antecipado ou sinal); o pedido não segue para P17 até a condição estar resolvida. |
| **Prazo curto / urgente** | Precisa de autorização da direção (regra 2024); entra nas filas "Urgente" do Design, Estoki e Fast. |
| **Amostra** | Só com aprovação do Diretor; limite de 1 por referência/cor. Segue Compras → Logística → Expedição sem gravação (ou com). Sistema dono: Champions (pedido de amostra) — **[PLANEJADO]** (Estoki não tem amostras comerciais). |
| **Pedido pelo portal Sicoob** | Cooperativa compra no site Brindes Sicoob V2; o pedido deve entrar no Champions como pedido do vendedor da carteira e seguir a mesma jornada a partir de P14. Hoje o portal refaz arte, parcelas e NF por conta própria e não entrega a nenhum sistema. |
| **Entrega em várias filiais** | Regra antiga D6 (Negócio Distribuído) — **o dono mandou descartar**. |
| **Retirada pelo cliente (FOB)** | P35–P38 viram "agendar retirada" no Estoki/Loggi; NF e liberação do BOX continuam. |
| **Material pronta-entrega sem gravação (só manuseio ou nem isso)** | Pula P31–P32; vai da triagem direto ao manuseio ou à expedição. |
| **Gravação perdeu peças acima da tiragem** | Fast avisa Supply (reposição do liso) e o vendedor (prazo); Supply compra a diferença; volta para P26. |
| **Insumos internos (não revenda)** | Pedido interno → Supply (compra de suprimento) → Estoki (almoxarifado, entrega com assinatura). Sem par no Compras 2.0 do Bitrix (SPA 1370 Suprimentos). **[PLANEJADO]** |

## 3.10 Linha do tempo em dias (referência)

Prazo padrão de entrega combinado com o cliente: **21 a 30 dias** (regra comercial de 2024). Distribuição de referência para um item pronta-entrega liso gravado na Fast (prazos internos de SLA citados nos planos; **NÃO VERIFICADO** como medição real):

| Dia | Passos |
|---|---|
| D0 | P13 aprovação → P14 pedido → P15 dados |
| D0–D1 | P16 crédito (1ª venda) → P17 formalização → P18 itens |
| D1–D2 | P20 O.S. (SLA de layout 8 h úteis; fechamento Programado/Urgente/Diário) ∥ P21–P23 cotação, compra, pagamento |
| D2–D5 | P24–P27 separação no fornecedor, coleta (XBZ Cambuci via Lalamove no mesmo dia; transportadora 2–5 dias) |
| D5–D6 | P28 recebimento (chegada < 30 min, conferência < 1 h, divergência < 4 h — plano Estoki) → P29 triagem → P30 armazenagem |
| D6–D12 | P31–P33 gravação e manuseio (fila por técnica) |
| D12–D13 | P34 romaneio → P35 frete → P36 NF/boleto → P37 despacho |
| D13–D21 | P38–P39 transporte e entrega |
| Entrega + 21/28 dias | P40 vencimento do boleto (ou 50/50) |


---

# PARTE 4 — LINHA DO TEMPO POR DEPARTAMENTO

Para cada departamento: **missão**, **sistema principal**, **o kanban** (etapas em ordem) — como foi desenhado no Bitrix24 e como deve ficar no sistema próprio —, **o que entra e o que sai** (de qual departamento/sistema), **rotina** e **situação hoje**.

Fontes: `anexos/BITRIX24-LINHA-DO-TEMPO.md` §3 (kanbans, robôs, responsáveis de nov/2026 e mar/2026), `anexos/ORGANOGRAMA.md` (23 departamentos oficiais de 2026, cargos, polos), dossiês `sistemas/*.md` §4 e §7, processos do servidor (`PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx`, pipelines de Compras, POPs de Artes, `processos_logistica.pdf`).

> **Sobre os nomes de pessoas:** os responsáveis citados vêm dos robôs do Bitrix (nov/2026) e da varredura de mar/2026, e o quadro por polo vem do organograma de set/2024. Não existe organograma nominal de 2026 — **NÃO VERIFICADO para hoje**. A lista definitiva de pessoas deve vir do DP V3 quando ele for carregado com a estrutura real.

## Mapa: departamento → sistema principal → fase da jornada

| # | Departamento (taxonomia 2026) | Polo | Sistema principal | Sistemas de apoio | Passos da jornada (Parte 3) |
|---|---|---|---|---|---|
| 1 | Comercial – Inteligência de Dados | RV | Promo Lux V2 → SINGU V2 | Sales Machine | P01 |
| 2 | Comercial – SDR | RV | Promo Champions V2.1 | Hello V3, Zapp V2, Singu | P02–P03 |
| 3 | Comercial – Closer (Gestor de Carteira) | RV | Promo Champions V2.1 | Promo Gifts V4, Zapp V2, Design, Fuxico, Singu | P05–P18, P42–P45 |
| 4 | Artes – Criação (Design) | RV | Promo Design V2 | Gifts (catálogo e mockup) | P08–P09 |
| 5 | Artes – Fechamento de O.S. | RV | Promo Design V2 | Gifts (regras de gravação), Supply (aprovação) | P20 |
| 6 | Compras | RV | Promo Supply V2 | Singu (fornecedores), Gifts (produto), Zapp, Finance | P21–P25, P32b, P43 |
| 7 | Compras – Logística (frete de entrada) | RV | Loggi Flow V2 | Lalamove V2, Supply | P26–P27 |
| 8 | Estoque e Triagem | SP | Estoki V2 | Fast | P29–P31 |
| 9 | Expedição – Recebimento | SP | Estoki V2 | Loggi | P28 |
| 10 | Expedição – Saída | SP | Estoki V2 | Loggi, Finance | P34, P37 |
| 11 | Financeiro – Controladoria | RV | Promo Finance V2 | — | auditoria transversal |
| 12 | Financeiro – Contas a Pagar | RV | Promo Finance V2 | Supply, Loggi | P23, P41 |
| 13 | Financeiro – Faturamento e Contas a Receber | RV | Promo Finance V2 | Champions, Zapp, Bling | P16, P19, P36, P40 |
| 14 | Gravação (Personalização) | SP | Fast Gravações V2 | Design (O.S.), Estoki | P31–P32 |
| 15 | Logística – Entrega ao Cliente | RV | Loggi Flow V2 | Lalamove, Estoki, Zapp | P35, P38–P39 |
| 16 | Manuseio e Embalagem | SP | Fast Gravações V2 | Estoki | P33 |
| 17 | Marketing | RV | Promo Design V2 (peças) + sites | — | fora do pedido |
| 18 | Departamento Pessoal | RV | Departamento Pessoal V3 | Zapp (comunicados), Sentinela | — |
| 19 | RH – Gestão de Talentos | RV | DP V3 / Match (decisão pendente) | Multiplixe (treino), Task Gifts | — |
| 20 | Tecnologia e Sistemas | RV | Fator X V2 + infraestrutura | Sentinela, Visão | — |
| 21 | Manutenção | SP | Fast Gravações V2 (TPM das máquinas) | — | — |
| 22 | Limpeza e Conservação | RV/SP | nenhum (insumos via Supply/Estoki) | — | — |
| 23 | Importação | RV | Supply (sourcing) + Gifts (catálogo Asia) | — | — |
| — | Diretoria | RV | **sem painel** (decisão pendente) | Champions (BI vendas), Finance (BI financeiro) | todas |

---

## 4.1 Comercial – Inteligência de Dados (seleção e cadastro do cliente ideal)

- **Missão:** analisar bases de empresas, selecionar as que se encaixam no ICP e cadastrá-las (com contatos) para o SDR prospectar.
- **Cargos:** Analista de Inteligência de Dados, LDR. Retrato: Emy (2023, "Prospecção – Inteligência").
- **Sistema:** **Promo Lux V2** (busca e qualificação) → cadastra no **SINGU V2** (dono). Sales Machine V1 (a ser portado ao Champions).
- **Kanban Bitrix (SPAs 1316 Empresas, 1320 Fornecedores, 1324 Transportadoras, 1328 Stakeholders):** Filtro/Seleção → Automação (CNPJá / raspagem Instagram / LinkedIn / Google Maps / Agente IA) → Validação → Verificar Duplicidade → Cadastrando → Cadastrado / Já Cadastrado.
- **Kanban ALVO (Lux):** Fonte → Encontrada → Enriquecida (CNPJá, site, redes) → Pontuada no ICP → Validada (humano) → Enviada ao Singu (`NAO_ATIVADO`) → Distribuída.
- **Entra:** listas e fontes públicas. **Sai:** empresa + contatos no Singu → carteira do SDR.
- **Hoje:** **[PARCIAL]** Lux tem raspagem e pontuação, mas **não envia ao Singu**; 5 empresas e 12 contatos em produção. No Bitrix, o volume real era de cadastro (51.916 empresas).

## 4.2 Comercial – SDR (prospecção ativa)

- **Missão:** prospectar empresas pré-selecionadas e passar oportunidades qualificadas ao Closer. Diretriz 2026: **5 times de 2 Closers + 1 SDR**.
- **Cargos:** Assistente de Vendas – SDR (CBO 3541-25; Jr/Pl/Sr). Retrato 2024: Róger, Guilherme.
- **Sistema:** **Promo Champions** (`/sdr`, coluna "Ativação (SDR)", cadências, discador), **Hello V3** (ligações), **Zapp V2** (WhatsApp/e-mail); telefones do **Singu**.
- **Kanban Bitrix:** Lead (telefonia, e-mail, Canal Aberto, Whatcrm) com robôs de aviso (na hora, 24 h, ao chefe após 3 dias) → Convertido. SPA 2010 Comercial SDR [não configurada].
- **Kanban ALVO (Champions):** Ativação (SDR) 10% → Qualificado 25% → (passa ao Closer).
- **Rotina:** cadência diária de ligações e mensagens; registro de atividade; agendamento para o Closer.
- **Hoje:** **[PARCIAL]** pipeline e cadências existem no Champions (0 cadências cadastradas); 19.102 leads parados em "Não designado" no Bitrix; Hello grava só no Bitrix.

## 4.3 Comercial – Closer (Executivo de Vendas / Gestor de Carteira)

- **Missão:** atender, orçar, negociar, fechar, formalizar o pedido, acompanhar até a entrega e fazer pós-venda e recompra na sua carteira.
- **Cargos:** Executivo de Vendas – Closer (CBO 5211-05; Jr/Pl/Sr), Coordenador de Vendas (CBO 1423-20). Retrato 2024: Sirlei, Henrique, Letícia, Andrielle, Gabryelle, Danyelle, Vanessa. Autorização de prazo curto: Vanessa ou Joaquim.
- **Sistema principal:** **Promo Champions V2.1**. Apoio: **Promo Gifts V4** (montar o orçamento), **Zapp V2** (falar com o cliente), **Design** (pedir layout), **Fuxico** (Gmail), **Singu** (dados do cliente).
- **Kanban Bitrix — Orçamento (11 etapas):** ⚠ Solicitações → ⚡ Fazendo → ✨ Solicitação de Layout → ⚡ Revisão de Layout → ⚠ Correção de Layout → ⚡ Revisão do PDF → ✅ Enviar (orçamento + arte ao cliente) → ✳ Negociação (valores/prazos) → ⏱ Acompanhar/Follow Up → ✅ Aprovado → ⚠ Perdido.
- **Kanban Bitrix — Negócio funil 30 "Emissão do Pedido" (2026, 5 etapas):** ⚡ Validar Dados → ⚠ Análise Cadastral 1ª Venda → ✅ Aprovado Financeiro / ⛔ Reprovado → ⚠ Desagrupar Itens. **Versão 2025 (12 etapas)** tinha ainda: Gerar PDF do negócio → Revisar → Enviar ao cliente → Aguardando aprovação do cliente → Negócio aprovado → Desagrupado → Enviar pedido a Compras.
- **Kanban ALVO no Champions:** Pipeline: Ativação → Qualificado → Proposta (orçamento enviado) → Negociação → Venda concluída / Perdido (motivo obrigatório). Pedido: Criado → Aguardando crédito → Crédito aprovado → **Formalizado com o cliente** → Em produção (status por item vindos dos outros sistemas — Parte 3, tabela de 17 status) → Faturado → Despachado → Entregue → Pago → Pós-venda realizado.
- **RACI oficial (nov/2025):** o Closer **executa e aprova** solicitação de orçamento, inserção de dados, pedido de layout, aprovação comercial, negociação, validação cadastral e emissão do pedido; **o cliente aprova o layout final**; o Financeiro executa a análise de cadastro.
- **Regras:** prazo padrão 21–30 dias; prazo curto só com autorização da direção; amostra só com aprovação do Diretor (1 por referência/cor); pós-venda após a entrega; Comercial acompanha prazos com Compras e Logística.
- **Hoje:** **[PARCIAL]** Champions tem pipeline, envio por e-mail, conversão em pedido, crédito, metas, ranking e comissão **[REAL no código]**, mas o orçamento do Gifts não chega ao vendedor e as etapas do pedido não voltam; vendas atuais são de teste. A operação real ainda é Bitrix + WhatsApp no celular.

## 4.4 Artes – Criação (Design)

- **Missão:** criar layouts/mockups para os orçamentos.
- **Cargos:** Coordenador(a) de Criação (aprovação técnica; define tempo de criação, padrão 15 min, e motivo de reprovação), Designers. 1 Designer atende 2 times comerciais. Retrato: Heloisa Santos (coordenadora em nov/2026), Heloísa, Emy, Camile (2024).
- **Sistema:** **Promo Design V2** (criação).
- **Kanban Bitrix (SPA 1114):** funil **Coordenação** (10): ⏱ Aguardando Fila → ▶ Fila Criação Layouts → ⚠ Prioridades → ⚡ Em Criação → ⚠ Correção → ⚡ Aprovação Coordenador → ✅ Aprovado Coordenador → ✳ Layout Enviado ao Vendedor → ✨ Layout Aprovado pelo Cliente → ⛔ Pendências. Funil **Designer** (8): ▶ Fila → ⚠ Prioridades → ⚡ Em Criação → ⚠ Correção → ⚡ Aprovação → ✅ Aprovado → ✨ Aprovado Cliente → ⛔ Pendências. Item do orçamento (SPA 2284): Mockup pendente → Em criação → Aguardando aprovação → Aprovado / Reprovado.
- **Kanban ALVO (Design):** O.S. de criação aberta pelo Gifts → Fila (normal / prioridade) → Em criação (designer) → Aprovação da coordenação → Enviado ao vendedor → (Correção com motivo, rodadas sem limite) → Aprovado pelo cliente → Encerrada quando o orçamento é aprovado ou perdido. SLA 8 h úteis (alertas 4 h e 8 h).
- **Entra:** briefing + logo + produtos do orçamento (Gifts). **Sai:** mockups ao Gifts/Champions.
- **Hoje:** **[PLANEJADO]** — Design não recebe nada; mockup feito à mão; a criação real segue no Bitrix + chat em grupo vendedor/coordenador; IA do Design parada (sem chave do OpenRouter).

## 4.5 Artes – Fechamento de O.S. (Arte Final)

- **Missão:** transformar o item vendido numa O.S. detalhada (produto + personalização) que o fornecedor, a gravadora ou a Fast executem sem dúvida.
- **Cargos:** Coordenador(a) de Fechamento de Arquivos, Arte-finalistas. Retrato: Matheus Santos (coordenação em nov/2026), Heloíza (2023).
- **Sistema:** **Promo Design V2** (fechamento).
- **Kanban Bitrix (SPA 1118, funil 54, 10 etapas):** ▶ Solicitações → ⏱ Programado → ⚠ Urgente → ⚡ Diário → ✨ Realizando → ⚠ Correção → ⚡ Aprovação de Compras → ✳ Aprovado → ✅ Finalizado (robô grava o arquivo final na Ordem de Compra) → ⛔ Pendências. Tiragem adicional automática: +2%, arredondado para cima.
- **Kanban ALVO (Design):** Recebida do Champions (com pedido e item) → Programada / Urgente / Diária → Em fechamento → Especificação validada pela ficha técnica do Gifts → Aprovação de Compras (evento do Supply) → Finalizada → Arquivo enviado (fornecedor/gravadora via Supply; Fast se gravação interna) → Recebimento confirmado. Status de volta ao Champions a cada passo.
- **Campos da O.S. (13 no modelo da fábrica):** técnica, local e tamanho de cada gravação, cores/Pantone, nuance, grupo cor/item, aprovação de peça piloto, tiragem, kit, caixa, 1ª peça, arte final, data de entrega.
- **Regra do fabricado:** O.S. fecha **antes** da compra. Nunca foi automatizada no Bitrix (o robô 1810 sempre cria O.S. e compra em paralelo).
- **Hoje:** **[PARCIAL]** O.S. digitada à mão, sem número de pedido; "Pronta" cria ordem no Fast sem arquivo, cores e pedido. App `fechamento-artes` na VPS em paralelo.

## 4.6 Compras

- **Missão:** comprar produtos/serviços de revenda e insumos; cotar, negociar, emitir pedido, pedir pagamento ao Financeiro, acompanhar produção no fornecedor e liberar a coleta.
- **Cargos:** Coordenador(a) de Compras (CBO 3542-10), Analista de Compras/Comprador (CBO 3542-05), Assistente e Auxiliar Administrativo de Compras. Retrato: nov/2026 — Engel Oliveira, Amanda Lima (acompanhamento), conta "Compras01"; mar/2026 — Vanessa (gestora), Thaina (coordenação); 2024 — Ana Júlia. Danila Silva (Diretora Financeira) observa todos os cartões.
- **Sistema:** **Promo Supply V2**.
- **Kanban Bitrix — Compras 2.0:**
  - **Solicitação | Revenda (2212):** ▶ Solicitações → ✨ Reunião de alinhamento com o Comercial → ⚡ Levantamento de fornecedores → ✳ Lista de transmissão → ⚡ Cotação automática → ⚡ Cotação semiautomática → Ranking + barato → Ranking + rápido → ✅ Fornecedor selecionado → ⚠ Pendências. Funis por grupo: Pronta-entrega liso (automatizado), Fabricado personalizado, Fabricado liso, Gravação, Homologação de fornecedor (Receita → Escavador → Financeira → Street View → Google → Reclame Aqui → motoboy presencial).
  - **Ordem | Compra (2216):** ✅ Ordem → ⚡ Pedido automático (API XBZ/SPOT) / semiautomático (WhatsApp/e-mail) → ⏱ Pedido realizado, aguardando pagamento (cria Contas a Pagar) → ✅ Pagamento realizado → ⚡ Enviar comprovante ao fornecedor → ✨ Pagamento validado → ⛔ Cancelamento. Fabricado: sinal pago antes de enviar o pedido.
  - **Acompanhamento | Pedidos (2226):** ⚡ Status no fornecedor → ⚠ Em separação → ⚠ Em transporte → ✅ Liberado para coleta → ⏱ Em rota → ✅ Solicitação de transporte (interno → Lalamove; externo → Logística) → ⛔ Pendências. Fabricado: Pedido enviado → Produção (prazo normal / risco / atrasada) → Aprovação da peça piloto → Finalizado parcial/total → Pagamento do restante → Liberado → Transporte. Gravação interna/externa: O.S. enviada → Produção → Peça piloto → Finalizado → Liberado → (Pagamento) → Transporte.
- **Pipelines da coordenação (servidor):** 1 Solicitações → 2 Pedidos validados → 3 Ajuste (itens a mais, % de perda) → 4–7 Em negociação (PE liso / Fabricado liso / Gravação / Fabricado personalizado) → 4.1 Fechamento de arquivo (Artes) → 8/9 Fornecedor selecionado → 6.1 Compra realizada → 6.2 Pagamento realizado → 6.3 Comprovante enviado → 6.4 Fornecedor confirmou → 10.x Acompanhar → 6.5–6.9 Coleta/frete/transportadora/agendada/em transporte → 6.10 Material recebido → 11 Pendências.
- **Matriz de gravadoras externas:** Artstilo, Polo, Makestamp, JP, LK; secundárias 25 Gravações, LTP, Marques, Personalize.
- **Kanban ALVO (Supply):** Solicitação (do item do Champions / O.S. do Design) → Alçada → Em cotação → Fornecedor selecionado → Ordem emitida → Pedido enviado/confirmado → Aguardando pagamento (Finance) → Pago → Em produção / Peça piloto em aprovação / Risco / Atrasado → Liberado para coleta → Em transporte (Loggi) → Recebido (Estoki) → Encerrado / Pendência / Devolução.
- **Hoje:** **[PARCIAL]** 284 solicitações do Champions presas sem valor; 0 regras de alçada; última cotação em 06/08; XBZ parada desde 04/12; nada sai do Supply. Compras opera por WhatsApp ("Ordens de Serviço"), planilha e Bitrix.

## 4.7 Compras – Logística e Logística – Entrega ao Cliente

- **Missão:** cotar frete e acompanhar o transporte — de entrada (fornecedor/gravadora → SP) e de saída (SP → cliente).
- **Cargos:** Coordenador(a) de Logística, Assistente de Compras-Logística. Retrato: Andressa Galvão (chefe de Logística, nov/2026); Adrielly (2023); Danyelle (Logística/Compras).
- **Sistemas:** **Loggi Flow V2** (decide e cota), **Lalamove V2** (corridas em SP).
- **Kanban Bitrix:** Planejamentos Log (1452) → Cotações Log (1218: Material liberado → Levantamento → Transmissão → Cotação automática/semiautomática → Ranking → Transporte selecionado) → Coletas (1222: Agendamento → Solicitação → Agendada → Aguardando → Realizada → Pagamento → Material recebido) → Acompanhamentos (1230: Recebido/Coletado → Trânsito → Normal → Risco → Atrasado → Entregue → Finalizada) → Entregas (1234: Chegou filial → Reanálise → Transportadora / Motorista terceirizado / Lalamove). Pagamentos Log (1226) e Validação de transportadora/motorista (1810, nunca exigida).
- **Lalamove (1690, funil Automático, 18 etapas):** Solicitações → Agrupar pedidos → Pedido Lalamove → Cotação (válida 5 min) → Fazer pedido → Encontrando motorista → (Taxa de urgência) → Motorista a caminho da coleta → (Trocar motorista / Cancelar) → Pendências → Coletado → A caminho da entrega → Entregue → Solicitação de pagamento. Também: Agendamentos e Manual.
- **Regras (manual de 2024):** coletas em SP de Lalamove (fornecedor → gravadora, gravadora → Expedição, fornecedor → Expedição); motorista com menos de 70 corridas exige aprovação da Gestão; retirada em transportadora exige carta de autorização; cotação de frete **antes** da NF.
- **Kanban ALVO (Loggi):** Coleta: Aguardando liberação → Solicitada → Em trânsito → Chegou à expedição → Conferência OK / Divergência → Finalizada. Entrega: Aguardando produção → Pronto para despacho → Cotação de frete → NF emitida → Despachado → Saiu para entrega → Entregue → Finalizado (+ Ocorrência).
- **Hoje:** **[PARCIAL]** Loggi sem operação em produção (0 entregas/coletas/cotações); só Melhor Envio (real), Rodonaves (parcial, cotação quebrada) e Lalamove (parcial); Lalamove V2 com 50 pedidos de teste; operação real no Bitrix + 8 fluxos n8n + planilha "Cotação de Fretes".

## 4.8 Expedição – Recebimento (SP)

- **Missão:** receber volumes de fornecedores e gravadoras e conferir.
- **Cargos:** Coordenador(a) de Expedição (Entrada), Auxiliares de Expedição, Ajudante de carga e descarga. Retrato: Gabriel Souza (chefe de entrada, mar/2026); Roberto, Lucas (2024).
- **Sistema:** **Estoki V2**.
- **Kanban Bitrix (SPA 1502, funil 474):** ▶ Material em trânsito → ⚡ Em trânsito (diário) → ⚠ Remessa recebida / Conferência → ✅ Conferida e liberada → ⚡ Enviado ao Estoque/Triagem → ✅ Entregue ao Estoque/Triagem → ⛔ Pendências. Entrada automática pela coleta (robô 1018) e pela Lalamove.
- **Kanban ALVO (Estoki):** Aguardando (aberto pela coleta) → Chegou (< 30 min) → Em conferência (< 1 h) → Divergência (coordenador, < 4 h) → Conferido OK → Enviado à triagem.
- **Hoje:** **[PARCIAL]** importar NF e conferir **[REAL]**; avaria por volume não gravada; fornecedor/pedido em texto livre.

## 4.9 Estoque e Triagem (SP)

- **Missão:** avaliar defeitos (triagem/CQ), armazenar, fazer a logística interna (levar à gravação, ao manuseio, à expedição).
- **Cargos:** Coordenador(a) de Estoque e Triagem, Especialistas de Triagem (3), Analista de CQ, Estoquista (só ele guarda/retira dos porta-pallets). Retrato 2024: Thaís (coordenação), Sandra, Laysla.
- **Sistema:** **Estoki V2**.
- **Kanban Bitrix (SPA 2178):** Recebimento (1516): Remessa entrada → Separação por pedidos → Desagrupados → Conferência do pedido → Divergência → Enviado à triagem → Parcial → Armazenagem → Pendência. **Triagem (1568):** Programada → Urgente → Diária → Em triagem → Repescagem → Relatório final → Desagrupar itens → Conserto interno → Peças aprovadas / Peças reprovadas (CQ com até 4 repescagens). **Conserto (1570)**, **Trocas (1566)**, **Devolução (1572)**. Armazenagem (2186): local → disponível/reservado/ocupado → armazenado; saída programada/urgente/diária. Inventário (2194): 1ª/2ª/3ª contagem → divergência → ajustado.
- **Kanban ALVO (Estoki):** Triagem programada / urgente / diária (prioridade: 1º eventos, 2º prazo curto, 3º restante) → Em triagem (contra a O.S., AQL, fotos) → Repescagem (até 4) → Aprovada → Etiquetada e endereçada (foto do armazenado) → Reservada para o pedido → Entregue à gravação/manuseio → Retorno gravado → Pedido completo. Reprovada → Conserto / Troca / Devolução (XBZ: ticket + crédito).
- **Hoje:** **[PARCIAL]** formulário de triagem existe, mas aprovar não move nada; sem reserva por pedido; sem saída/retorno de gravação e manuseio; sem amostras.

## 4.10 Gravação (Fast Gravações, SP)

- **Missão:** personalizar os produtos (serigrafia, tampografia, laser fiber/CO2/UV, hot stamping, DTF, sublimação, prensa térmica, decalque, impressão UV…); cada técnica tem um ou mais estúdios/máquinas.
- **Cargos:** Coordenador(a) de Gravação, Líderes de setor (serigrafia, tampografia, laser, aplicação, impressão), Técnicos por técnica, Ajudantes, Auxiliares, Transporte interno. Retrato: Deive (chefe, mar/2026); Leandro (coordenação, 2024); Priscila, Elizeu, Isaque.
- **Sistema:** **Fast Gravações V2**.
- **Kanban Bitrix (20 SPAs, uma por técnica):** funil **Planejamento** (9): ▶ Criar agendamento → ⏱ Material agendado → ⚡ Urgente → ✳ Diária → ✅ Material coletado → ⛔ Pendências → ✅ Em gravação → ⚠ Aprovação da peça piloto → ✨ Material finalizado. Funil **Studio por máquina** (8): Agendado → Urgente → Diária → Em gravação → Peça piloto → Finalizado → Coletado → Pendências. Máquinas: Fiber FB01–04, Laser CO2 LC01–02, Laser UV LUV01, Silk têxtil ST01–09, Silk vinílico SVP01–05/SVR01–05, Tampografia TP01–04, Hot stamping HS01, Prensa PRT-01–11, Corte CM01–03, Sublimação SC01–02, Forno FN01–04, Aplicação AP01–03. BizProc "Aviso de Perdas".
- **Processo desenhado pela fábrica:** dar START na O.S. (hora de início) → tirar dúvidas → preparar máquina → **1ª peça aprovada e guardada como peça piloto** → gravação → finalizado com perdas → material coletado no estúdio pela Triagem.
- **Kanban ALVO (Fast):** Na fila (só com material liberado pela triagem e O.S. completa) → Programada / Urgente / Diária por estúdio/máquina → Em preparação → Peça piloto aprovada → Em produção → Finalizada (qtd. produzida, perdas com foto) → Coletada → (perda acima da tiragem → reposição no Supply).
- **Hoje:** **[PARCIAL]** fila/Kanban com ~650 ordens **[REAL]**; sem estúdio/capacidade; sem peça piloto; não sabe se o material chegou; perdas não avisam ninguém.

## 4.11 Manuseio e Embalagem (SP)

- **Missão:** embalar, montar kits, triar produtos personalizados pelo fabricante; "braço da gravação".
- **Cargos:** Coordenador(a) de Manuseio, Líder, Operadores de Seladora (4) e Shrink (4), Embaladores/Auxiliares (8), Transporte interno. Retrato: Ana Maria (chefe, mar/2026); Ana, Renata (coordenação 2024) e 14 auxiliares.
- **Sistema:** **Fast Gravações V2** (painel de embalagem).
- **Kanban Bitrix (SPA 1518):** Planejamento de times: Fila → Agendado → Urgente → Diário → Em manuseio → Bem/Mal sucedido. Times Manu 01–10: Fila → Diário → Em manuseio → Aprovação da peça piloto → Finalizado → **Registro de perdas** → Liberado para coleta → Contagem → Coletado → Pendências. Conserto interno (1744), Box de manuseio (2264).
- **Kanban ALVO (Fast):** Fila → Em manuseio (kit, selar, shrink, contagem, repescagem) → Peça piloto do kit → Finalizado → Perdas registradas → Liberado para a expedição.
- **Hoje:** **[PARCIAL]** automação no banco com 0 uso; manuseio real guiado pela planilha diária (prioridade, cliente, material, qtd. venda/compra, orientação).

## 4.12 Expedição – Saída (SP)

- **Missão:** contar, encaixotar, conferir e despachar.
- **Cargos:** Coordenador(a) de Expedição (Saída), Auxiliares. Retrato: Wesley (chefe, mar/2026 e 2024).
- **Sistema:** **Estoki V2** (+ Loggi para o despacho).
- **Kanban Bitrix (SPA 1506, funil 476, 12 etapas):** Material liberado → Contagem → Agrupar itens do pedido → Pedido reagrupado → Seleção de presente do comprador → Relatório final → Impressão de NF e etiquetas → Conferência final → Armazenado no BOX → Coletado → Bem-sucedido → Pendências. Entrada disparada pela **NF emitida**. BOX 01–16.
- **Kanban ALVO (Estoki):** Aguardando itens → Pedido completo → Romaneio (volumes/peso) → Aguardando NF → Etiquetado e conferido → No BOX → Coletado (transportadora/Lalamove/retirada).
- **Hoje:** **[PARCIAL]** picking e romaneio **[REAL]**; sem vínculo com o pedido do Champions; entrega sem comprovante; Estoki tem 23 funções de frete/etiqueta que conflitam com o Loggi.

## 4.13 Financeiro – Faturamento e Contas a Receber

- **Missão:** análise de crédito, NF de remessa e de faturamento, boletos, cobrança, agendar pagamentos com clientes.
- **Cargos:** Diretora Financeira (decisão final de crédito), Faturamento e Contas a Receber, Analista de crédito. Retrato: Danila (diretora/controladoria), Larissa Silva (análise de crédito e contas a pagar, nov/2026), Clarkson Gabriel (NF, nov/2026), Andriele (2024).
- **Sistema:** **Promo Finance V2** (+ Bling para NF-e por empresa emissora: Brasil Marcas, João Batista, Joaquim Ataides).
- **Kanbans Bitrix:** Análise de Cadastro (2006): Solicitação → Validação Receita → Consulta Escavador → Consulta financeira → Crédito aprovado / reprovado. NF Faturamento (1474): Solicitações → Validação tiragem/valores → Emissão automática / manual → Emitida → Tipo de pagamento → Enviar ao cliente → Validar recebimento → Cancelar (24 h) → Pendências. NF Simples Remessa (1470). Boleto (1238): Solicitações → Validados → Emissão automática/manual → Emitidos → Enviar → Validar recebimento; Status: Aguardando → Vence na semana → Vence hoje → Pago → Vencido 1/3/7 dias → Inadimplente. Contas a Receber (1674): Negócio emitido → Entregue parcial/total → Faturado parcial/total.
- **Pipeline do dono "Contas a Receber – Boleto":** forma de pagamento → validar dados de faturamento (pedido de compra do cliente) → CNPJ emissor → emitir NF → escolher conta bancária → emitir boletos (API do banco) → enviar NF + boletos + pedido (e-mail + WhatsApp) → validar recebimento.
- **Rotina diária (2024):** emitir NF e boletos, baixar pagos, conferir extratos, conciliar, lançar vendas, conferir boletos de transporte (segunda), pagar contas da semana (segunda).
- **Hoje:** crédito **[REAL]** (Champions ⇄ Finance); NF real pelo Painel da VPS + n8n + Bling; no Finance V2 a NF é simulador e o boleto Asaas está em sandbox; cobrança real nas planilhas ReceberBD.

## 4.14 Financeiro – Contas a Pagar e Controladoria

- **Missão:** pagar fornecedores (só com pedido de Compras/Logística e dentro da alçada), contas recorrentes e colaboradores; Controladoria audita 1:1 entradas e saídas.
- **Cargos:** Contas a Pagar, Controladoria; aprovador acima da alçada. Retrato: Larissa Silva (responsável CP), Danila Silva (chefe CP/controladoria), Abner Pereira (aprovava acima de R$ 3.000 no Bitrix), Náudia (2023).
- **Kanban Bitrix (1136 Contas a Pagar PIX, 12 etapas):** Solicitação urgente / diária (acima de R$ 3.000 abre aprovação) → Validar PIX → Autorizado → Pagamento automático / manual / não realizado → Realizado (devolve à Ordem de Compra) → Enviar comprovante → Arquivar → Pendências. Boletos (912) sem alçada; Vales de colaborador (1366); Futuro (1878); Créditos XBZ (1752); Auditoria de saídas (1140); Conciliação (1432).
- **Kanban ALVO (Finance):** Solicitação (Supply/Loggi/DP) → Validação (PIX/boleto, favorecido) → Alçada (sem autoaprovação; quórum acima do limite) → Agendado → Pago → Comprovante devolvido ao solicitante → Conciliado → Auditado.
- **Hoje:** **[PARCIAL]** alçada de R$ 5.000 com quórum só para contas lançadas no próprio Finance; pedido de pagamento do Supply não existe; frete pago fora da alçada.

## 4.15 Departamento Pessoal, RH, TI, Manutenção, Limpeza, Marketing, Importação, Diretoria

| Departamento | Sistema | Kanban Bitrix de referência | ALVO / situação |
|---|---|---|---|
| **Departamento Pessoal** | **DP V3** (dono de colaboradores e cargos) | Contratação (1556) em 5 fases (documentos/exame → contabilidade → assinatura → acessos de TI, ponto, uniformes, EPIs → estação e onboarding); Férias (RH → coordenador → diretor); Atestados; Desligamento; Empréstimos; Vales; Onboarding | DP V3 tem só 16 colaboradores e estrutura de demonstração; **precisa ser carregado com os 23 departamentos e os cargos reais** (Parte 5) e passar a abastecer todos os sistemas (webhook `colaborador.criado` existe sem assinantes). Comunicados devem sair pelo Zapp. |
| **RH – Gestão de Talentos** | DP V3 `/recrutamento` **ou** Match (decisão pendente) + Multiplixe (treinamento) + Task Gifts (tarefas/gamificação) | Recrutamento (1550): vaga → divulgação → inscritos → triagem → pré-selecionados → finalistas, com consultas (Escavador, OSINT); bateria de testes | Dois sistemas de recrutamento sem entregar o contratado à admissão; decidir um. |
| **Tecnologia e Sistemas** | Fator X V2 (IA), infraestrutura; Sentinela V2 e Visão V2 (monitoramento) | Tecnologia/Processos (8 SPAs: acessos, auditoria, backup, compras de TI) — nunca configurado; destino "fora do escopo" | Gestão de acessos de um colaborador novo (Fase 4 da contratação) **não tem sistema**. |
| **Manutenção** | Fast V2 (TPM das máquinas de gravação) | Seção de 4 SPAs (mar/2026), apagada | Só máquinas de gravação cobertas. |
| **Limpeza e Conservação** | — (insumos: Supply/Estoki) | Um funil por dia da semana (não configurado) | Fora do escopo dos sistemas. |
| **Marketing** | Promo Design V2 (peças), sites | Material Publicitário (1666) apagada | Sem sistema dedicado; sem pessoa identificada. |
| **Importação** | Supply (sourcing) + Gifts (catálogo Asia) | Funis Asia Import não configurados | Sem sistema dedicado. |
| **Diretoria** | **nenhum painel** | Gestão de Resultados e Metas/KPI (não configurado); funil 42 "Visão 360º" | Decisão do dono: onde fica o painel de diretoria (Parte 10). |


---

# PARTE 5 — LINHA DO TEMPO POR COLABORADOR (CARGO)

Para cada cargo: **em que passo da jornada entra**, **o que chega para ele** (e por onde é avisado), **o que ele faz e em qual sistema/tela**, **o que entrega e para quem**. Avisos internos chegam **pelo Zapp Web V2** (regra do dono); a lista de pessoas, cargos, níveis e líder direto vem do **DP V3**.

Fontes: `anexos/ORGANOGRAMA.md` (cargos CF26/PCS26/SP25, RACI de nov/2025, mapa cargo → etapa), Parte 3 e Parte 4, dossiês `sistemas/*.md` §3 (telas) e §5 (papéis de acesso).

> Pessoas citadas = retrato de nov/2026 (robôs do Bitrix), mar/2026 (chefes de departamento) e set/2024 (organograma). **NÃO VERIFICADO para hoje.**

## 5.1 Diretoria

| Cargo | Quem (retrato) | Entra em | Recebe | Faz (sistema · tela) | Entrega |
|---|---|---|---|---|---|
| **Diretor Geral** | Joaquim | Todos | Pedidos de prazo curto e de amostra; alertas de exceção; indicadores | Autoriza prazo curto e amostras (Champions — aprovação comercial); acompanha vendas (Champions `BIGestor`), dinheiro (Finance), operação (status do pedido). **Painel de diretoria não existe** | Decisões; aprovações |
| **Diretora Financeira** | Danila | P16, P23, P41 | Análises de crédito acima da alçada do analista; pagamentos acima da alçada | Finance: decisão de crédito, aprovação de pagamentos (quórum), controladoria | `credito.decidido`; `pagamento.autorizado` |

## 5.2 Comercial

| Cargo | Quem (retrato) | Entra em | Recebe (aviso pelo Zapp) | Faz (sistema · tela) | Entrega |
|---|---|---|---|---|---|
| **Analista de Inteligência de Dados / LDR** | Emy (2023) | P01 | Metas de ICP; listas | **Promo Lux**: busca, enriquecimento, pontuação, validação; envio ao **Singu** | Empresas e contatos ICP no Singu |
| **SDR (Assistente de Vendas)** | Róger, Guilherme (2024) | P03 | Empresas da carteira/rodízio (Singu); cadências do dia (Champions) | **Champions** `/sdr`, `/pipeline` (Ativação → Qualificado), `/atividades`, cadências; **Hello V3** (ligações); **Zapp** (WhatsApp/e-mail) | Oportunidade qualificada ao Closer |
| **Closer (Executivo de Vendas)** | Sirlei, Henrique, Letícia, Andrielle, Gabryelle, Danyelle, Vanessa (2024) | P05–P18, P42–P45 | Conversas do Zapp; oportunidades do SDR; lead do site; mockup pronto (Design); crédito decidido (Finance); status de cada item (Supply, Estoki, Fast, Loggi); título vencido (Finance); entrega (Loggi) | **Zapp** (atender) → **Champions** (oportunidade) → **Gifts** (montar orçamento, pedir layout, revisar, PDF) → **Champions** (enviar pelo Zapp, follow-up, aprovar, converter em pedido, validar dados, formalizar por e-mail, classificar itens, acompanhar `/acompanhamento-pedidos`, pós-venda `/nps`, `/customer-success-360`, metas `/metas`, ranking `/ranking`, comissão `/comissoes`) | Orçamento enviado; pedido criado e formalizado; pós-venda; recompra |
| **Coordenador de Vendas** | Vanessa (autoriza prazo curto, 2024) | P07, P13, P44 | Descontos acima da alçada (Gifts `pending_approval`); comissões para aprovar | **Gifts** (aprovar desconto); **Champions** (`BIGestor`, `/admin/comissoes`, metas, distribuição); **Singu** (carteira e rodízio) | Descontos aprovados; carteiras distribuídas; comissões aprovadas |

## 5.3 Artes

| Cargo | Quem | Entra em | Recebe | Faz | Entrega |
|---|---|---|---|---|---|
| **Coordenador(a) de Criação** | Heloisa Santos (nov/2026) | P08 | O.S. de criação vinda do Gifts (briefing, logo, produtos) | **Design**: distribui (fila normal/prioridade), define tempo, aprova tecnicamente ou devolve com motivo | Mockup aprovado ao vendedor |
| **Designer** | Heloísa, Emy, Camile (2024) | P08–P09 | O.S. de criação atribuída; correções com motivo | **Design** `/mockup/editor` (catálogo do Gifts, DAM, guia de marca, IA via Fator X) | 1 mockup por produto |
| **Coordenador(a) de Fechamento de Arquivos** | Matheus Santos (nov/2026) | P20 | Item do pedido (Champions) com especificação de gravação (Gifts) | **Design**: fila Programado/Urgente/Diário, ficha técnica, tiragem +2%, envia para aprovação de Compras, finaliza | O.S. fechada → Supply (fornecedor/gravadora) ou Fast (gravação interna) |
| **Arte-finalista** | Heloíza (2023) | P20 | O.S. atribuída | **Design** (fechamento) | Arquivo final |

## 5.4 Compras e Logística

| Cargo | Quem | Entra em | Recebe | Faz | Entrega |
|---|---|---|---|---|---|
| **Coordenador(a) de Compras** | Vanessa (gestora) e Thaina (coord.) em mar/2026; Amanda Lima (acompanhamento, nov/2026) | P20 (aprova ficha), P21–P25 | Solicitações (Champions/Design); fichas de O.S. para aprovar; atrasos | **Supply**: alçada, cotação, seleção, acompanhamento de produção (peça piloto, risco, atraso), liberação para coleta; **Design**: aprovação da ficha | O.S. aprovada; `compra.coleta_autorizada` |
| **Analista de Compras / Comprador** | Engel Oliveira (nov/2026); Ana Júlia (2024) | P21–P24 | Solicitação atribuída | **Supply**: cotação (fornecedores do Gifts + contatos do Singu, envio pelo Zapp), ordem de compra (API XBZ/SPOT ou e-mail), pedido de pagamento ao Finance, envio do comprovante ao fornecedor | `compra.emitida`; `pagamento.solicitado` |
| **Coordenador(a) de Logística** | Andressa Galvão (nov/2026) | P26–P27, P35, P38–P39, P41 | Coletas autorizadas (Supply); romaneios prontos (Estoki) | **Loggi**: modal, cotação multi-transportadora, coleta, despacho, rastreio, ocorrência, comprovante, conciliação de fatura; **Lalamove**: corridas em SP (aprova motorista novo/risco) | `coleta.realizada`, `frete.selecionado`, `pedido.entregue` |
| **Assistente de Compras-Logística** | Danyelle (Logística/Compras) | P26–P27 | Coletas a agendar | **Loggi** (coletas) e **Lalamove** | Coleta agendada |

## 5.5 Operação São Paulo

| Cargo | Quem | Entra em | Recebe | Faz | Entrega |
|---|---|---|---|---|---|
| **Coordenador(a) de Expedição – Entrada** | Gabriel Souza (mar/2026) | P28 | Recebimentos esperados (Loggi); chegadas | **Estoki**: recebimento, conferência, divergência | `recebimento.conferido` |
| **Auxiliar de Expedição** | Roberto, Lucas (2024) | P28, P37 | Volumes a conferir / despachar | **Estoki** (scan, balança, contagem, etiquetas) | Volumes conferidos |
| **Coordenador(a) de Estoque e Triagem** | Thaís (2024) | P29–P31 | Lotes conferidos | **Estoki**: fila de triagem, prioridades, conserto/troca/devolução, agendamento com a gravação | `triagem.ok` / `triagem.reprovada` |
| **Especialista de Triagem / Analista de CQ** | Sandra, Laysla (2024) | P29 | Lotes a triar | **Estoki**: triagem contra a O.S., AQL, fotos, repescagem | Peças aprovadas/reprovadas |
| **Estoquista** | — | P30 | Itens aprovados | **Estoki**: etiqueta, endereço, foto, reserva, separação para gravação/manuseio/expedição | Material reservado e entregue à gravação |
| **Coordenador(a) de Gravação** | Deive (mar/2026); Leandro (2024) | P31–P32 | Itens liberados pela triagem + O.S. do Design | **Fast**: fila por técnica/estúdio, prioridade, perdas, reposição | `gravacao.concluida` |
| **Líder de setor / Técnico de gravação** (serigrafia, tampografia, laser, aplicação, prensa, hot stamping, UV, DTF, sublimação, telas e clichês, corte) | Priscila, Elizeu, Isaque (auxiliares, 2024) | P32 | Ordem na fila do seu estúdio | **Fast** (quiosque/estação): START, peça piloto, produção, finalização com qtd. e perdas | Peças gravadas |
| **Coordenador(a) de Manuseio** | Ana Maria (mar/2026); Ana, Renata (2024) | P33 | Itens gravados / personalizados do fabricante | **Fast** (painel de embalagem): fila por time, kits, perdas | `manuseio.concluido` |
| **Operador de Seladora / Shrink, Embalador** | 14 auxiliares (2024) | P33 | Tarefa de embalagem | **Fast** (checklist, contagem) | Itens embalados |
| **Coordenador(a) de Expedição – Saída** | Wesley (mar/2026 e 2024) | P34, P37 | Pedidos completos; NF autorizada | **Estoki**: romaneio, conferência final, etiquetas, BOX, coleta | `pedido.despachado` |

## 5.6 Financeiro

| Cargo | Quem | Entra em | Recebe | Faz | Entrega |
|---|---|---|---|---|---|
| **Analista de crédito (Contas a Receber)** | Larissa Silva (nov/2026) | P16 | `credito.solicitado` (Champions) | **Finance** `/credito`: Receita, Escavador, consulta financeira, limite, parcelas, sinal | `credito.decidido` |
| **Faturamento** | Clarkson Gabriel (nov/2026); Andriele (2024) | P19, P36 | Pedido formalizado; pedido completo + frete selecionado | **Finance**: títulos, NF (Bling, empresa emissora, modo fiscal), boletos, envio ao cliente pelo Zapp | `nf.autorizada`, `boleto.emitido` |
| **Contas a Receber / Cobrança** | — | P40 | Títulos vencendo/vencidos | **Finance**: régua pelo Zapp, acordos, baixa, conciliação | `titulo.pago` / `titulo.vencido` |
| **Contas a Pagar** | Larissa Silva; Náudia (2023) | P23, P41 | Pedidos de pagamento (Supply, Loggi, DP) | **Finance**: valida PIX/boleto, alçada, paga, comprovante | `pagamento.efetuado` |
| **Controladoria** | Danila | transversal | Todas as entradas e saídas | **Finance**: auditoria 1:1, conciliação, anomalias, DRE, centro de custo | Relatórios |

## 5.7 Pessoas, TI e apoio

| Cargo | Sistema | O que faz | Liga-se a |
|---|---|---|---|
| **Coordenador / Analista / Assistente de DP** | **DP V3** | Admissão (5 fases), ponto, folha, férias, atestados, vales, desligamento, comunicados (pelo Zapp) | Publica `colaborador.criado/alterado/desligado` para todos os sistemas (login, perfis, Task Gifts, Visão, Sentinela) |
| **Coordenador / Analista de RH – Talentos** | **DP V3** ou **Match** (decisão) + **Multiplixe** + **Task Gifts** | Recrutamento e seleção, onboarding, treinamento, avaliação | Contratado → admissão no DP |
| **Coordenador de Suporte e TI** (Abner, 2024) | **Fator X V2**, infraestrutura, **Sentinela**, **Visão** | Agentes de IA, acessos, monitoramento | Acessos do colaborador novo (sem sistema hoje) |
| **Gestão de Processos** (Gabriel, 2024) | Bitrix24 até a aposentadoria → este manual | Desenho e melhoria de processos | Todos |
| **Especialista de Manutenção** | **Fast** (TPM) | Manutenção preventiva/corretiva das máquinas | Gravação |
| **Limpeza e Conservação** | — | Limpeza, copa | Insumos pelo Supply/Estoki |

## 5.8 Um dia de trabalho, ponta a ponta (exemplo)

> Cliente "Cooperativa X" pede 500 canetas gravadas a laser e 200 bonés bordados.

1. **09:00 — Closer** recebe a mensagem no **Zapp** (o Zapp reconhece o número pelo **Singu** e mostra a ficha). Cria a oportunidade no **Champions**.
2. **09:20 — Closer** monta o orçamento no **Gifts**: caneta (pronta-entrega liso, laser, 1 cor, 40×10 mm) e boné (fabricado personalizado, bordado frontal). Pede layout.
3. **09:25 — Coordenadora de Criação** recebe a O.S. de criação no **Design** (aviso pelo Zapp), distribui para a **Designer**.
4. **11:00 — Designer** entrega os 2 mockups; a coordenadora aprova; o mockup volta ao Gifts; o Closer recebe o aviso.
5. **11:30 — Closer** gera o PDF; o orçamento vai ao **Champions**, que o envia ao cliente pelo **Zapp** (WhatsApp + e-mail com link de aprovação).
6. **D+2 — Cliente** aprova pelo link. **Champions** converte em pedido; como é 1ª venda, pede crédito ao **Finance**.
7. **D+2 — Analista de crédito** aprova limite e 3 parcelas; o Champions recebe; o **Closer** formaliza o pedido por e-mail (Zapp) e o cliente responde "de acordo".
8. **D+2 — Champions** desagrupa: a caneta vai para **Supply** (compra) e **Design** (O.S.) em paralelo; o boné vai primeiro para o **Design** (O.S. antes da compra).
9. **D+3 — Arte-finalista** fecha as duas O.S.; **Compras** aprova as fichas. **Comprador** compra as canetas na XBZ (API) e envia o pedido do boné à confecção com a O.S.; pede ao **Finance** o pagamento e o sinal de 50%.
10. **D+3 — Contas a Pagar** paga dentro da alçada; o comprovante volta ao Supply e segue ao fornecedor pelo Zapp.
11. **D+4 — Logística** (Loggi) pede **Lalamove** para buscar as canetas no depósito da XBZ (Cambuci); chegam no mesmo dia em SP.
12. **D+4 — Expedição Entrada** confere no **Estoki**; **Triagem** aprova contra a O.S.; **Estoquista** reserva para o pedido e leva à gravação.
13. **D+5 — Técnico de laser** dá START na **Fast**, aprova a peça piloto, grava 510 peças (tiragem +2%), registra 4 perdas.
14. **D+6 — Manuseio** embala na **Fast**; volta ao Estoki como "embalado".
15. **D+12 — Comprador** recebe a foto da peça piloto do boné; o **Closer** pede aprovação ao cliente pelo Zapp; aprovado; saldo de 50% pago pelo Finance; Loggi cota transportadora para a coleta na confecção.
16. **D+16 — Bonés** chegam, são conferidos e triados contra a O.S.; vão ao manuseio.
17. **D+17 — Expedição Saída** fecha o romaneio no **Estoki** (pedido completo); **Loggi** recota com o peso real; **Faturamento** emite NF e 3 boletos no **Finance** e envia pelo Zapp.
18. **D+17 — Expedição Saída** despacha; o **Loggi** rastreia e avisa cliente e vendedor pelo Zapp.
19. **D+20 — Entrega** com comprovante; o **Champions** marca "Entregue"; o **Singu** ativa o cliente na carteira; o Closer faz o pós-venda (NPS pelo Zapp).
20. **D+41/D+48/D+55 — Finance** baixa as parcelas; quando a venda está paga, o **Champions** libera a comissão do Closer e do SDR para o **Finance** pagar.

> Hoje, deste roteiro, funcionam de ponta a ponta no sistema próprio só os passos 6–7 (crédito) e a ida do item ao Supply. Ver Parte 9.


---

# PARTE 6 — CATÁLOGO DE SISTEMAS

> Manual do Ecossistema Promo Brindes · retrato de **06/12/2026**.
> Fonte única: os dossiês de cada sistema (pasta `sistemas/`). Nada foi medido de novo para este capítulo.
> O que o dossiê marca **NÃO VERIFICADO** continua NÃO VERIFICADO aqui.

## Como ler

- **Papel (desenho-alvo do dono)** = a decisão do dono de 06/12/2026. Quando o sistema não aparece nessa decisão, a ficha
  usa o papel descrito no dossiê e avisa: "papel segundo o dossiê".
- **Status** de cada função ou integração:
  - **[REAL]** = existe e está ligado (tela + dados + rotina).
  - **[PARCIAL]** = existe, mas falta uma peça (sem dados, sem configuração, sem quem envie ou sem quem receba).
  - **[PLANEJADO]** = só existe em plano ou documento.
  - **[QUEBRADA]** = a ligação existe no código, mas aponta para lugar errado ou falha.
  - **NÃO VERIFICADO** = o dossiê não conseguiu provar.
- **Fonte**: `(§6.2)` = seção do dossiê do próprio sistema. `arquivo:linha` = arquivo do repositório citado pelo dossiê.
  "Dossiê X §N" = seção de outro dossiê.
- Termos que aparecem muito:
  - **Edge function** = rotina que roda no servidor (Supabase).
  - **Webhook** = aviso automático de um sistema para outro.
  - **Outbox** = fila de saída de eventos.
  - **Cron** = rotina agendada.
  - **RLS** = regra de permissão do banco.
- Quem é quem na empresa (cargos, polos, departamentos): ver `sistemas/ORGANOGRAMA.md`.

## Mapa rápido (uma linha por sistema)

| Camada | Sistema | Papel em uma linha | Situação real hoje (resumo do dossiê) |
|---|---|---|---|
| Comercial e Clientes | [Promo Champions V2.1](#promo-champions-v21) | Centro e dono do pedido | Sem operação real: 100% dos dados são teste; última atividade real 15/08/2026 |
| Comercial e Clientes | [Promo Gifts V4](#promo-gifts-v4) | Produtos, gravações e orçamento | Orçamento quase sem uso (~4 orçamentos com itens, 5 pedidos) |
| Comercial e Clientes | [Singu V2](#singu-v2) | Clientes, fornecedores e transportadoras | 35.122 clientes com vendedor, mas o vendedor não vê a própria carteira na tela |
| Comercial e Clientes | [Promo Lux V2](#promo-lux-v2) | Acha empresas do perfil ideal (ICP) e cadastra no Singu | Raspagem roda (24.919 execuções) e grava 0 resultados; envio ao Singu não existe |
| Comunicação | [Zapp Web V2](#zapp-web-v2) | Canal único de conversa (WhatsApp/e-mail) | Em produção; transferir e encerrar conversa estão quebrados |
| Comunicação | [Hello V3](#hello-v3) | Central telefônica | Uso NÃO VERIFICADO; as 5 linhas da empresa seguem no Bitrix24 |
| Comunicação | [Fuxico V2](#fuxico-v2) | Rastreio de e-mail do Gmail → Champions/Supply | Rastreia, mas só entrega ao Bitrix/Slack; plano D8 manda aposentar (conflito) |
| Operação do Pedido | [Promo Design V2](#promo-design-v2) | Mockup/arte e fechamento de O.S. | Processo real de Artes ainda no Bitrix24 e num app da VPS |
| Operação do Pedido | [Promo Supply V2](#promo-supply-v2) | Compras | Última cotação/pedido em 06/08/2026; Compras opera por WhatsApp e planilha |
| Operação do Pedido | [Fast Gravações V2](#fast-gravações-v2) | Gravação e manuseio | Banco é 93% log de erro; aviso ao Bitrix falha em silêncio |
| Operação do Pedido | [Estoki V2](#estoki-v2) | Recebimento, triagem, estoque, romaneio | Só recebe o catálogo do Gifts (20.877 produtos) |
| Operação do Pedido | [Loggi Flow V2](#loggi-flow-v2) | Frete: cotação, coleta, despacho, rastreio | Sem entregas nem coletas reais |
| Operação do Pedido | [Lalamove V2](#lalamove-v2) | Corridas urbanas | Só pedidos de teste; operação real segue no Bitrix (SPA 1690) + n8n |
| Financeiro | [Promo Finance V2](#promo-finance-v2) | Crédito, NF, boleto, cobrança, pagamentos | Dados de teste; o financeiro real é o Painel Financeiro da VPS (n8n + Bling) |
| Financeiro | [Tributus](#tributus) | Planejamento tributário | Não é sistema separado: é módulo do Promo Finance V2 |
| Pessoas e Gestão | [Departamento Pessoal V3](#departamento-pessoal-v3) | Colaboradores e cargos | Departamentos e cargos são de demonstração; 16 colaboradores (01/12) |
| Pessoas e Gestão | [Visão V2](#visão-v2) | Videomonitoramento com IA | 19 câmeras e 993 alertas após limpeza de dados falsos; não lê nenhum sistema |
| Pessoas e Gestão | [Sentinela V2](#sentinela-v2) | Monitoramento dos PCs dos colaboradores | Alertas reais até 11/08/2026 (483 WhatsApp, 504 Slack) |
| Pessoas e Gestão | [Task Gifts V2](#task-gifts-v2) | Gamificação dos colaboradores | "Nenhum usuário final jamais usou" (auditoria 08/2026) |
| Pessoas e Gestão | [Match](#match-ats-de-recrutamento) | Recrutamento e seleção | Duplica o recrutamento do DP V3, em outro banco |
| Pessoas e Gestão | [Multiplixe V2](#multiplixe-v2) | Treinamento interno | Uso real não informado no dossiê |
| Sites para clientes | [Promo Brindes V1](#promo-brindes-v1) | Site público e pedido de orçamento | Pedido de orçamento chega por e-mail; não vira lead no Singu nem no Champions |
| Sites para clientes | [Brindes Sicoob V2](#brindes-sicoob-v2) | Portal das cooperativas Sicoob | Só pedidos de teste; faz pedido, arte, NF e envio por conta própria, sem ponte com o Champions |
| Sites para clientes | [Promo Brindes Premium V1](#promo-brindes-premium-v1) | Vitrine premium | Prévia técnica privada, 8 produtos, não coleta leads |
| Plataforma e IA | [Fator X V2](#fator-x-v2) | Fábrica dos agentes de IA | Nenhuma função com prova de uso; lê bancos antigos de RH e WhatsApp |
| Plataforma e IA | [Cérebro](#cérebro) | Memória das IAs | Não é sistema de negócio |
| Descontinuados ou fora do fluxo | [Sales Machine V1](#sales-machine-v1) | Prospecção ativa (motor vai para o Champions, D21) | Ligações com Lux quebradas; envio depende do Singu |
| Descontinuados ou fora do fluxo | [Brindes Web V1](#brindes-web-v1-brindeshub) | Marketplace de brindes de terceiros | Negócio à parte; vitrine vazia |
| Descontinuados ou fora do fluxo | [People Hub V2 e My Place V2](#people-hub-v2-e-my-place-v2) | "Absorvidos" pelo DP V3 | Absorvidos só no papel: apps no ar, 0 código portado |
| Descontinuados ou fora do fluxo | [Promo Hub](#promo-hub) | Nenhum papel ativo | Protótipo com dados aleatórios / monorepo abandonado |
| Descontinuados ou fora do fluxo | [Bitrix24](#bitrix24-a-aposentar) | A aposentar | Leads vivos (~17 por dia útil) e cadastros; cartões de processo eram teste |
| Descontinuados ou fora do fluxo | [Ideias de Novos Sistemas](#ideias-de-novos-sistemas-pasta-do-servidor) | Planilha, não é sistema | — |
| Descontinuados ou fora do fluxo | [hermes-promo](#hermes-promo) | Bot de infraestrutura | Só identificação (ordem do dono: não trabalhar nele) |

## Conflitos entre dossiês e decisões que dependem do dono

Os dossiês discordam entre si ou contra a decisão de 06/12 nestes pontos. A ficha de cada sistema traz o detalhe.

1. **Fuxico V2:** a decisão de 06/12 o mantém (Gmail → Champions/Supply). O plano D8/FU-01 manda aposentá-lo
   (dossiê Fuxico §8).
2. **Dono das transportadoras:** a decisão de 06/12 e o documento do repositório do Loggi dizem Singu. O plano D34 diz
   Loggi (dossiê Loggi §6).
3. **Recrutamento:** existem dois, o Match e o módulo `/recrutamento` do DP V3, em bancos diferentes (dossiê Match §2, §8).
4. **Destino da O.S.:** hoje toda O.S. "Pronta" vira trabalho no Fast. O plano manda gravação terceirizada e produto
   fabricado ao Supply, com aprovação de Compras. O envio Design → Supply está desligado de propósito desde 03/12
   (dossiê Design §6.2). O dossiê do Supply só diz que não se sabe se está ligado.
5. **Envio Champions → Supply:** o dossiê do Champions marca [REAL] em código. O dossiê do Supply mostra 284 itens
   parados em triagem, sem valor, e a decisão D12 manda pausar o envio (dossiê Supply §6).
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

---

## 1. Comercial e Clientes

### Promo Champions V2.1

**Dossiê completo:** [sistemas/Promo_Champions_V2.1.md](sistemas/Promo_Champions_V2.1.md)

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
| Painéis | Painel geral, SDR, Closer, por vendedor, painel montável (§3.1) | [REAL] |
| Vendas e pipeline | Lista de vendas, Kanban de negócios em 7 colunas, clientes, mapa, agenda, atividades, tarefas (§3.1, §4.3) | [REAL] (dados de teste) |
| Orçamentos | Lista, "Novo CPQ" local, Enviar, Aprovar, Rejeitar, PDF, Converter em venda (§3.1, §7) | [REAL] |
| Pedidos | Acompanhamento Criado → Confirmado → Em preparação → Enviado → Entregue; só "Confirmado" e o crédito são gravados (§4.4) | [PARCIAL] |
| Análise de crédito (1ª venda) | Pedido nasce "aguardando crédito", vai ao Finance e volta aprovado/reprovado (§4.4, §6.2) | [REAL] em código |
| Compras (ida ao Supply) | Cada item do pedido liberado vira pedido de compra no Supply (§6.3) | [PARCIAL] (sem volta) |
| Designs recebidos | Mostra ao admin as artes vindas do Promo Design (§6.4) | [PARCIAL] |
| Prospecção e cadências | Cadências, follow-up, sequências, e-mail em massa, discador (§3.1) | [PARCIAL] (0 cadências, 0 gravações) |
| Comissão | Comissão do closer e do SDR quando a venda vira "ganha"; aprovar/pagar (§4.6) | [REAL] (944 linhas de teste) |
| Metas, ranking e gamificação | Meta mensal, metas de atividade, ranking, "Race Arena", desafios (§3.1) | [REAL] |
| BI e previsão | Cerca de 40 telas de análise, relatórios e previsão (§3.1) | [REAL] código, dados de teste |
| Pós-venda (Customer Success) | NPS, saúde do cliente, visão 360, onboarding, alertas de churn (§3.1) | [REAL] código, dados de teste |
| IA e voz | Assistentes, busca por linguagem natural, coaching, transcrição de ligações (§3.2) | [REAL] código / [PARCIAL] voz sem gravações |
| Catálogo, fornecedores e estoque locais | `/produtos` (17 itens), `/fornecedores` (6), `/estoque` (§3.1) | [PARCIAL] (sobrepõe Gifts, Supply, Estoki) |
| Administração e integrações | Conexões, filas de retorno ao Gifts, crédito, entrada de orçamentos, webhooks, auditoria (§3.1) | [REAL] |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Orçamento (só cabeçalho) → espelho `quotes_inbound`, visível só ao admin | webhook `receive-quote-sync` (fluxo A) | [QUEBRADA] (Gifts aponta para o banco antigo) | §6.1; `Promo_Gifts_V4/.../quote-sync-promo-champions/index.ts:1-16` |
| Entra | Promo Gifts V4 | Orçamento com itens → cotação + venda | webhook `receive-quote-webhook` (fluxo C) | [PARCIAL] (nunca recebeu: `quote_sync_logs` = 0) | §6.1, §8.1 |
| Sai | Promo Gifts V4 | Mudança de status da cotação | fila + cron `notify-v4-quote-status` (5 min) | [PARCIAL] (2 falhas pendentes em 11/2026) | §6.1 |
| Sai | Promo Finance V2 | `credito.solicitado` (pedido da 1ª venda) | outbox (fila de saída) + `credit-dispatch` (1 min) | [REAL] em código | §6.2 |
| Entra | Promo Finance V2 | `credito.decidido` (limite, parcelas) | webhook `receive-credit-decision` | [REAL] em código | §6.2 |
| Sai | Promo Supply V2 | `pedido.criado` por item | outbox + `supply-dispatch` (1 min) | [PARCIAL] (sem retorno) | §6.3 |
| Entra | Promo Design V2 | `design.created/updated` | webhook `receive-design-sync` | [PARCIAL] | §6.4 |
| Sai | Cliente | Proposta por e-mail (Resend) e WhatsApp (Evolution `wpp2`) | edge function (rotina no servidor) `send-quote-to-client` | [REAL] e-mail / [PARCIAL] WhatsApp (0 credenciais) | §6.5, §6.6 |
| Entra/Sai | Bitrix24 | Empresas ↔ clientes; negócios ↔ vendas | cron `bitrix24-sync` de hora em hora | [REAL] (ainda ligado) | §6.7 |
| Entra | Zendesk/Intercom/Freshdesk | Chamados de suporte | `helpdesk-sync` | [PARCIAL] | §6.8 |

**Situação real hoje:**
- **Sem operação real.** Em 02/12/2026: 957/957 vendas, 101/101 clientes, 124/124 contas e 574/575 cotações são teste; última atividade real em 15/08/2026; 385 pedidos vêm do teste automático (§1; `docs/DECISOES_PENDENTES_DO_DONO.md:343-376`).
- Porte: 186 rotas, 179 edge functions, 767 migrations, 405 tabelas, 32 crons (§1).
- WhatsApp: `channel_credentials` = 0 e `outbound_messages` = 0; o botão Enviar por WhatsApp responde "sem credenciais" (§6.5).
- Bitrix24 sincroniza de hora em hora nos dois sentidos (§6.7).
- Webhooks genéricos e crons de pós-venda só ganharam produtor/agenda em 12/2026 (§8.13, §8.14).

**Divergências entre o desenho-alvo e o código:**
- O orçamento que o Gifts envia fica só num espelho para admin; não vira cotação, venda nem pedido para o vendedor (§6.1, §8.1).
- Tem CPQ e catálogo próprios (`products`, 17 linhas), além de fornecedores e estoque locais: sobrepõe Gifts, Supply e Estoki (§2).
- Tabela `clients` própria; não lê nem escreve no Singu (§6.8; Singu dossiê §6.3).
- WhatsApp sai direto pela Evolution (instância `wpp2`), sem passar pelo Zapp Web V2 (§6.5).
- Ponte com o Bitrix24 ativa, contra a decisão de aposentá-lo (§6.7).
- A OS vai direto ao Supply; o Design não recebe nada do Champions (§6.3, §6.4).
- Não existe aprovação do cliente por e-mail: aprovar é um clique do vendedor (§6.6).
- Três caminhos de aprovação dão três resultados: "Aprovar" deixa a venda "Arquivada" e sem comissão; só "Converter" gera comissão (§4.6, §8.7).

**Top lacunas para cumprir o papel:**
1. Definir a porta oficial e fazer o orçamento do Gifts chegar como cotação completa (com itens) para o vendedor (§8.1, §8.2).
2. Criar o retorno de status das etapas (Supply, Design, Fast, Estoki, Finance, Loggi/Lalamove) e as etapas reais no pedido (§8.3).
3. Mandar a OS ao Design antes da compra quando o material é fabricado (§8.4).
4. Enviar mensagens ao cliente pelo Zapp Web V2, não pela Evolution direta (§8.8).
5. Ler clientes do Singu e registrar o pedido lá (`registrar_pedido_erp`, sem chamador) (§8.10; Singu dossiê §6).
6. Formalizar o pedido e registrar a aprovação do cliente por e-mail (§8.5).
7. Desligar a sincronização com o Bitrix24 (§8.9).

---

### Promo Gifts V4

**Dossiê completo:** [sistemas/Promo_Gifts_V4.md](sistemas/Promo_Gifts_V4.md)

**Papel (desenho-alvo do dono):** dono dos produtos e de como cada um pode ser personalizado (técnicas, locais e preço de gravação). É onde o vendedor monta e gera o orçamento, que depois segue para o Promo Champions.

**O que ele NÃO faz (fronteiras):**
- Enviar o orçamento ao cliente e fazer follow-up → Promo Champions V2.1 pelo Zapp Web V2 (dossiê §2; plano GI-18/19).
- Pedido, etapas, comissão, metas → Promo Champions V2.1 (§2, §3.9).
- Cadastro de empresas e contatos → Singu V2 (o Gifts só lê) (§2, §6.4).
- Layout oficial e fechamento de OS → Promo Design V2 (o mockup do Gifts é rascunho) (§2).
- Compra, gravação, logística, financeiro e NF → Supply, Fast, Estoki, Loggi/Lalamove, Finance (§2).

**Quem usa:** vendedor (carrinho e orçamento), supervisor e coordenador (aprovam desconto), time de Produtos (cadastro e gravação), admin e dev (§1, §5).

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
| Catálogo | Vitrine, filtros, ficha do produto, novidades, favoritos, comparar, busca por foto (§3.1) | [REAL] |
| Entrada de fornecedores | XBZ, Só Marcas [REAL]; Spot/Stricker com estoque parado; Asia Import parcial; via n8n + SQL + cron (§3.2) | [REAL] / [PARCIAL] |
| Cadastros (admin) | Produtos, fornecedores, caixas, categorias, personalização, embalagens, validade de preço (§3.3) | [REAL] |
| Gravação: técnicas e preço | 17 técnicas (1 desligada), ~90 tabelas de preço, faixas, cálculo (produto + gravação) × markup (§3.4) | [REAL]; regras R8–R10 [PLANEJADO] |
| Carrinho do vendedor | Vários carrinhos, converte em orçamento (§3.5) | [REAL] |
| Orçamento e proposta | Monta itens, gravação por item, frete CIF/FOB, desconto, markup de negociação, PDF, versões, kanban (§3.6) | [REAL] (quase sem uso) |
| Aprovação de desconto | Alçada por vendedor (padrão 5%/10%); supervisor aprova (§3.6, §4.2) | [REAL] |
| Lembrete de follow-up | Avisa o vendedor de orçamento parado há 2+ dias (§3.6) | [REAL] (sobrepõe o Champions) |
| Simuladores | Preço [REAL]; frete calcula caixas mas não cota transportadora [PARCIAL] (§3.7) | [REAL] / [PARCIAL] |
| Mockup e Magic Up | Mockup rascunho (1 linha gerada) e imagens publicitárias com IA (§3.7) | [REAL] técnico |
| Revista digital | Catálogos digitais com link público (~2,3 mil) (§3.7) | [REAL] |
| Clientes | Leitura do Singu, com escopo por vendedor (§3.8) | [REAL] |
| BI e IA | Painéis, inteligência comercial, assistentes de IA (§3.8) | [REAL] |
| Pedido, comissão, metas (restos) | Telas descontinuadas; `orders` com 5 linhas sem tela (§3.9) | [PARCIAL] |
| Administração e segurança | Usuários, papéis, conexões, auditoria, reprocessar retornos do Champions (§3.10) | [REAL] |
| Acesso por agentes de IA (MCP) | `mcp-server` expõe orçamentos e pedidos (§3.11) | [REAL] técnico |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Promo Champions V2.1 | `quote.sent` (só cabeçalho e total) | botão → edge `quote-sync-promo-champions` | [QUEBRADA] (aponta para `rapjswienfhkobhlamxb`, banco antigo) | §6.1; `quote-sync-promo-champions/index.ts:16` |
| Sai | Promo Champions V2.1 | `quote.<status>` a cada mudança | trigger do banco + `net.http_post` para URL no Vault | NÃO VERIFICADO (URL no Vault) | §6.1 |
| Entra | Promo Champions V2.1 | approved, rejected, order_created, sent_to_client, expired | edge `receive-crm-callback` | [PARCIAL] (provável recusa `sent→approved`) | §6.2 |
| Entra | Singu V2 | Empresas, contatos, telefones, e-mails, fornecedores, transportadoras | leitura direta do banco (`crm-db-bridge`) | [REAL] | §6.4 |
| Entra | XBZ, Spot/Stricker, Só Marcas, Asia Import | Catálogo, estoque, imagens | n8n + funções SQL + cron | [REAL] / Spot [PARCIAL] | §3.2, §6.5 |
| Sai | Promo Brindes V1 | Catálogo (sem preço) | leitura direta das views públicas | [REAL] | §7.2; Promo_Brindes_V1 dossiê §6 |
| Sai | Bitrix24 | Negócio + link do PDF | n8n (`sync-quote-bitrix`) | [REAL] (legado) | §6.3 |
| Sai | Supply, Design, Fast | Cadastro de produto e gravação (`produto.*`, `gravacao.*`) | API assinada | [PLANEJADO] (D34) | §7.6 |
| Sai | Cliente | Texto da proposta | link `wa.me` aberto à mão + PDF baixado | [REAL] (manual) | §6.6 |

**Situação real hoje:**
- Usado sobretudo como catálogo e motor de gravação: ~8,5 mil produtos, 26,7 mil variantes, 28,4 mil preços de personalização (§2; `ctx:stats.md`).
- Orçamento quase sem uso: ~4 orçamentos com 10 itens, 5 pedidos; `quote_item_personalizations` = 0 linhas (§2, §3.6).
- Banco: 441 tabelas, 149 crons, 5,5 GB. Código: 3.147 migrations, 112 edge functions, 89 workflows de CI (§1).
- Spot/Stricker sem atualização desde 22/06/2026 (§3.2, regra R4c).
- Deploy na Vercel no merge; último commit 06/12/2026 (§1).

**Divergências entre o desenho-alvo e o código:**
- O envio ao Champions vai para o banco antigo e leva só o cabeçalho: sem itens, gravação, cores nem arquivos (§6.1, §8.0–1).
- A volta do Champions provavelmente é recusada: `approved` só é aceito a partir de `draft`, mas o envio já grava `sent` (§6.2). NÃO VERIFICADO em produção.
- Dois canais de envio paralelos (botão e trigger), com segredos diferentes e risco de duplicidade (§8.3).
- Ainda escreve no Bitrix24 via n8n (§6.3).
- Mantém lembrete de follow-up próprio e restos de pedido/metas/comissão, que são do Champions (§3.6, §3.9, §8.5).
- Supply, Design e Fast ainda não consomem o cadastro de produto e gravação do Gifts (§7.6). O Singu mantém espelho de produtos (`products`, 7.974) e o Champions tem catálogo próprio (Singu dossiê §6; Champions dossiê §2).
- Código de produto Promo próprio (R1) não existe: `sku_promo` guarda o código do fornecedor (§3.4).

**Top lacunas para cumprir o papel:**
1. Apontar o envio para o banco atual do Champions, unificar os dois canais e mandar o orçamento completo (itens, gravação, NCM, arquivos) (§8.0, §8.1, §8.3).
2. Corrigir a regra de retorno para aceitar `sent → approved → converted` (§8.2).
3. Publicar o cadastro de produto e gravação para Supply, Design e Fast (D34; GI-04, GI-27) (§7.6, §8.13).
4. Implantar as regras aprovadas em 04/12: código Promo, mesmo produto em vários fornecedores, travas, modelo de gravação por categoria, preço de gravação (§8.9–11).
5. Trazer a entrada de fornecedores para dentro do app e resolver a Spot parada (GI-23) (§8.12).
6. Criar o pedido de layout ao Promo Design (GI-11..14) (§8.14).
7. Desligar as pontes com o Bitrix24 (§8.6).

---

### Singu V2

**Dossiê completo:** [sistemas/Singu_V2.md](sistemas/Singu_V2.md)

**Papel (desenho-alvo do dono):** dono de clientes, fornecedores e transportadoras: empresas, contatos, telefones e WhatsApp. Os outros sistemas leem dele. Também guarda a carteira de cada vendedor e o rodízio dos clientes inativos (dossiê §2).

**O que ele NÃO faz (fronteiras):**
- Produtos, gravações e orçamento: é o Promo Gifts V4 (dossiê §2; `ARCHITECTURE.md` "Módulos Proibidos: Produtos, Propostas").
- Pedido, cadência de venda, metas e comissão: é o Promo Champions V2.1. Mesmo assim, o Singu ainda tem as telas `/pipeline`, `/metas` e `/comissoes` (dossiê §2, §3.4).
- Crédito, boleto e nota fiscal: Promo Finance V2. Homologação de fornecedor: Promo Supply V2. Colaboradores: Departamento Pessoal V3 (dossiê §2).
- Conversa com o cliente por WhatsApp e e-mail: Zapp Web V2. Telefone: Hello V3 (decisão D8, dossiê §2).
- Não participa de OS, compra, produção, gravação, expedição nem nota fiscal (dossiê §7).

**Quem usa:** o Comercial: gestor ou coordenador, vendedores (closer e SDR) e o time de inteligência comercial. A TI administra. São 26 usuários e 12 vendedores, com um único admin (dossiê §1).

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
| Empresas (`/empresas`, detalhe, analytics) | Lista, filtra, cria e edita empresas; mostra a ficha com abas | [REAL] lista e edição; [PARCIAL] logo sem bucket, importação/exportação CSV com colunas erradas e abas que dão erro (§3.1) |
| Cadastro (`/cadastro`) | Cria empresa, pessoa e vínculo entre elas | [PARCIAL] não confere duplicidade e o CNPJ não tem validação real (`EmpresaForm.tsx:17`) |
| Clientes 360 e hierarquia de cooperativas (`/clientes`) | Visão completa do cliente e da cadeia confederação → central → singular → PAC | [REAL] só leitura |
| Grupos econômicos, fornecedores e transportadoras (`/grupos-economicos`, `/parceiros`) | Lista grupos, fornecedores e transportadoras | [PARCIAL] só leitura; categoria e tipo de fornecedor 100% vazios (§3.1) |
| Deduplicação e qualidade cadastral | Acha duplicatas e mescla; mede lacunas de preenchimento | [PARCIAL] só varre 2.000 registros do próprio usuário (§3.1) |
| Enriquecimento e mapa | Busca dados de sites, LinkedIn, e-mail e telefone; mostra as empresas no mapa | [PARCIAL] enriquecimento; [REAL] mapa (§3.1) |
| Contatos (`/contatos`, ficha 360, network) | Cadastro de pessoas, papel de cada uma no cliente, linha do tempo | [REAL] lista; [PARCIAL] ficha 360 e abas do contato dão erro (§3.2) |
| Carteira (`/carteira`) | Painel do vendedor e do gestor: quem ativou, quem inativou, quem está em risco | [PARCIAL] a tela lê dados, mas não há compras registradas (`customer_purchases` = 0) (§3.3) |
| Rodízio (`/rodizio`) | Passa os clientes inativos há 180 dias para outro vendedor, toda semana | [PARCIAL] o motor rodou 10 vezes, sempre com 0 rotações (§3.3) |
| Lead scoring | Dá nota aos leads | [PARCIAL] 100% das empresas estão como "novo" (§3.3) |
| CRM de vendas (pipeline, metas, comissões, forecast, deal rooms, playbooks, ABM, `/erp`) | Funções de venda herdadas do Lovable | [PARCIAL] só 3 negócios no banco; sobrepõe o Champions (§3.4) |
| Interações e WhatsApp importado (`/interacoes`, `/whatsapp/importar`) | Histórico de conversas e importação em lote | [REAL] interações (10.461); [PARCIAL] importação sem link no menu (§3.2, §3.4) |
| Inteligência e IA (dashboard, insights, DISC, assistente) | Perfis comportamentais e análises por IA (DeepSeek) | [PARCIAL] há números fixos e dados fictícios (§3.5) |
| Marketing (campanhas, nurturing, SMS, NPS, landing pages) | Automação de marketing | [PARCIAL] nenhuma das 59 regras de automação executa; SMS falha (§3.6) |
| Administração e segurança | Papéis, MFA para admin, auditoria, bloqueio por IP/país | [REAL] com brechas: usuário sem papel passa pelas guardas (SEG-010) e `/eventos` abre sem login (§3.7) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Bitrix24 | Carga inicial de cerca de 49 mil empresas e 4,4 mil contatos | Export de 10/02 + edge externa `bitrix-extract-companies` | [REAL] carga já feita | §6.1 |
| Entra | Bitrix24 | Fim de ligação vira contato e interação | edge `bitrix24-webhook` | [PARCIAL] sem chamador configurado | §6.1 |
| Entra | Zapp Web V2 | Interação de cada conversa encerrada | outbox do Zapp → RPC `sync_interaction_from_zapp` | [PARCIAL] parada: 474 itens nunca tentados | §6.1; `Zapp_Web_V2/.../crm-integration/index.ts:626` |
| Entra | Promo Champions V2.1 | Pedido emitido, para ativar o cliente e zerar o relógio de inativação | RPC `registrar_pedido_erp` | [PLANEJADO] sem chamador, 0 linhas | §6.1; REV-001 |
| Entra | Promo Gifts V4 | Catálogo (7.974 produtos) para sugerir oferta | edge `sync-product-catalog` | [PARCIAL] sem cron e sem chamador | §6.1 |
| Entra | n8n "Lux Intelligence" | Stakeholders (até 50 por empresa) viram contatos | `lux-trigger` → n8n → `lux-webhook` | [PARCIAL] | §6.1 |
| Entra | WhatsApp (Evolution, instância `wpp2`) | Mensagens recebidas | edge `evolution-webhook` | [PARCIAL] provado uma vez com dado sintético; instância "connecting" | §6.1 |
| Entra | Receita Federal (BigQuery) + n8n | Dados de CNPJ de cerca de 20 mil empresas | lote único | [REAL] histórico, parado desde 28/02 | §6.1 |
| Sai | Promo Gifts V4 | Empresas, contatos, endereços e carteira do vendedor | o Gifts lê direto no banco (edge `crm-db-bridge` do Gifts) | [REAL] | §6.3 |
| Sai | Zapp Web V2 | Ficha 360, empresa por telefone, público do Multiplix | o Zapp lê direto (edge `crm-integration`) | [REAL] | §6.3 |
| Sai | Promo Finance V2 | Cadastro para consulta | edge `external-data` do Finance | [PARCIAL] uso NÃO VERIFICADO | §6.3 |
| Sai | Fator X V2 | Clientes e contatos para o DataHub | leitura com chave anon | [PARCIAL] deve enxergar pouco (NÃO VERIFICADO) | §6.3 |
| Sai | Bitrix24 | Uma empresa ou um contato por vez | edge `bitrix-outbound`, botão manual | [PARCIAL] | §6.2 |
| Sai | Clientes (e-mail, SMS, WhatsApp, push) | Campanhas e notificações | Resend, Twilio, Evolution, Web Push | [PARCIAL] sem disparo real | §6.2 |

**Situação real hoje:**
- Cadastro grande e vivo: 57.475 empresas (54.919 clientes, 754 fornecedores, 114 transportadoras, 1.580 sem papel), 4.755 contatos e 11.451 cooperativas ativas (§1).
- A carteira real está em `customers.vendedor_id` (35.122 clientes com vendedor). Mas a permissão da tela de empresas filtra por `user_id`, vazio em 94% das empresas. Resultado: o vendedor não vê a própria carteira na tela de empresas (§5).
- Zero compras registradas: só 2 empresas estão como CLIENTE_ATIVO e o rodízio fez 0 rotações (§3.3, §8.2).
- A auditoria de 28/11 achou 840 itens planejados: 50% feitos, 32% parciais, 10% não feitos (§1).
- Banco pesado: 1.143 migrations, 114 edges, 432 tabelas, 3,35 GB. Há 370 migrations fora do registro de produção, o check "Supabase Preview" está vermelho e os testes rodam contra produção (§1, §8.4).
- Último commit da main: 06/12/2026 (§1).

**Divergências entre o desenho-alvo e o código:**
- O Champions, dono do pedido, tem tabela `clients` própria e não lê nem escreve no Singu (§6.3; `Promo_Champions_V2.1/docs/estado/13_INTEGRACOES.md:96`).
- O Promo Lux tem `companies` próprio e não cadastra nada no Singu. O desenho LX-01 (empresa nasce `NAO_ATIVADO` no rodízio) não existe (§8.5; `Promo_Lux_V2/AGENTS.md:108`).
- O Zapp mantém 4.346 contatos próprios e ainda pode editar empresas e contatos do Singu. O "banco único no Singu" decidido em 24/09 não foi executado (§8.5).
- O Singu envia WhatsApp direto pela Evolution (`evolution-api`, `smart-notify`, `evolution-bitrix-connector`), sem passar pelo Zapp (§3.8; Zapp §6.4).
- Ainda tem pontes com o Bitrix24: `bitrix-outbound`, `bitrix24-webhook` e `evolution-bitrix-connector` (§3.8).
- Sobreposição com o Champions: pipeline, metas, comissões, forecast e cadências (§8.5).
- O banco "mestre" hospeda 43 edges de outros sistemas (23 sem JWT) e o schema `zapp_history` do Zapp (§3.8).
- Não há API única nem eventos: cada consumidor tem sua própria ponte e sua própria credencial (§2, §6.2).

**Top lacunas para cumprir o papel:**
1. Fazer o Champions registrar o pedido no Singu (`registrar_pedido_erp`), para a carteira e o rodízio funcionarem (REV-001, §8.2).
2. Fazer o Champions consumir o cliente do Singu em vez da tabela `clients` própria (SI-01, §8.3).
3. Corrigir a visibilidade da carteira: o vendedor deve ver só a dele, por `customers.vendedor_id` (decisão de 06/12, §5).
4. Criar uma trava única por CNPJ e checar duplicidade na criação (SI-07, §8.1).
5. Publicar eventos `empresa.criada/atualizada` e `contato.*` e uma API assinada de consulta (SI-01/SI-02, §8.3).
6. Religar a sincronização de interações vinda do Zapp: faltam 2 segredos no Zapp (§6.1).
7. Receber as empresas ICP do Promo Lux no anel do rodízio (LX-01, §8.5).

---

### Promo Lux V2

**Dossiê completo:** [sistemas/Promo_Lux_V2.md](sistemas/Promo_Lux_V2.md)

**Papel (desenho-alvo do dono):** busca empresas e contatos com o perfil de cliente ideal (ICP) e cadastra no Singu V2. Pelo plano, a empresa entra no Singu como "não ativada" e cai no rodízio de carteira (dossiê §2, LX-01).

**O que ele NÃO faz (fronteiras):**
- Cadastro mestre de empresa-cliente → Singu V2 (D34) (§2).
- Orçamento → Promo Gifts V4; pedido e cadência de follow-up → Promo Champions V2.1 (§2).
- Conversa por WhatsApp/e-mail com cliente → Zapp Web V2 (§2).
- Crédito → Finance; fornecedor → Supply; transportadora → Loggi (§2).

**Quem usa:** coordenador comercial e analistas de inteligência comercial (papel `sdr` no app). O vendedor não acessa o Lux (RN-27) (§1).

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
| Perfil ideal e nota (IPC Score) | Define setores, locais, porte e pesos; nota 0–100; qualificada = nota ≥ 60 (§3.2, §4.3) | [REAL] |
| Empresas | Lista, filtros, ficha, favoritos, lixeira, exportar CSV (§3.2) | [REAL] (5 empresas) |
| Raspagem Google Maps | Cria e acompanha busca por termo + cidade (§3.2) | [PARCIAL] (resultado bruto não é guardado) |
| Enriquecimento (CNPJá, site, Instagram) | Dados da Receita, extração de site com IA, perfis do Instagram (§3.3) | [PARCIAL] (filas vazias) |
| Oráculo (decisores) | Busca decisores na Lusha/Apollo, revela e-mail/telefone (LeadContact), envia ao Bitrix (§3.2) | [PARCIAL] (12 contatos; atrás de flag) |
| Stakeholders e sinais de intenção | Decisores por empresa e sinais de compra (§3.2) | [PARCIAL] |
| Pipeline (Deals) | Funil de vendas próprio: Lead → Ganho/Perdido (§3.2, §4.5) | [REAL] (fora do papel; 6 negócios) |
| Campanhas de e-mail | Sequências, A/B, envio pelo Gmail/Outlook do usuário (§3.2) | [PARCIAL] (0 caixas conectadas) |
| Workflows e automações | Raspar → enriquecer → pontuar → notificar (§3.2) | [REAL] (deploy do motor com erro 500) |
| Mapa de empresas | Mapa por nota, com raio (§3.2) | [REAL] |
| Agente IA | Chat com contexto do banco (Gemini) (§3.2) | [PARCIAL] (0 conversas) |
| API pública, webhooks, HubSpot | Chaves de API, webhooks de saída, envio ao HubSpot (§3.3) | [REAL] código / [PARCIAL] uso |
| Operação e segurança | Workspaces, status, monitoramento, violações entre organizações, lixeira (§3.2) | [REAL] |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Singu V2 | Empresa ICP "não ativada" + busca de stakeholders com cota | API (a criar) | [PLANEJADO] (LX-01 não iniciado; nenhum código) | §6.2 |
| Sai | Bitrix24 (SPA 1328, funil 284) | Contato + card "Cadastrado/Duplicado" | edge `oracle-push-bitrix` | [PARCIAL] (nenhum envio comprovado) | §6.2 |
| Sai | Sales Machine V1 | Lista de empresas, decisores, eventos | `public-api` + webhook | [QUEBRADA] (contrato incompatível nos dois lados) | §6.2; `public-api/index.ts:272-282` |
| Sai | HubSpot | Empresas | `hubspot-sync` | [PARCIAL] (sem cron) | §6.2 |
| Sai | Qualquer sistema | `companies.insert`, `deals.update` etc. | webhooks genéricos | [REAL] código (1 webhook, 63 entregas) | §6.2 |
| Entra | Google Maps, CNPJá, Lusha, Apollo, LeadContact, Instagram | Empresas, dados da Receita, decisores | raspador, APIs e cookies | [PARCIAL] | §6.1 |
| Entra | Sistemas da empresa | — | — | nenhum sistema envia dados ao Lux | §6.2 |

**Situação real hoje:**
- Dado real pequeno: `companies` = 5, `scrape_jobs` = 1, `lusha_contacts` = 12; 63,8% das tabelas vazias. "O Lux ainda não é a fonte real de leads da empresa" (§3.4).
- Cron de raspagem com 24.919 execuções com sucesso, mas `scrape_results` = 0 (§6.1).
- Worker do CNPJá rodou 12.460 vezes sem enriquecer nada (§6.1).
- `api_keys` = 0; 1 webhook cadastrado com 63 entregas (§3.2).
- Falha de segurança aberta: `admin-list-companies` mostra empresas de todas as organizações (§3.1; `08-reverificacao-2026-12-05.md:31`).
- Porte: 63 edge functions, 96 tabelas, ~362 arquivos de migration, 30–48 crons (§1).

**Divergências entre o desenho-alvo e o código:**
- Nenhum código envia ao Singu; a única saída de lead é o Bitrix24, que será aposentado (§2, §6.2).
- Tem tabela `companies` própria, paralela ao cadastro do Singu (§3.4; Singu dossiê §2 "Ressalva 3").
- Funil de vendas próprio (Pipeline Deals) sobrepõe o Champions, dono do pedido (§2).
- Campanhas de e-mail próprias sobrepõem o Sales Machine/Champions (cadência) e o Zapp (envio) (§2).
- Botões "Exportar CSV" e PDF conflitam com a regra "nenhuma informação sai do sistema" (§8).
- Homônimo: no Singu, "Lux" (`lux-trigger`/`lux-webhook`) é um fluxo n8n, não este app (§6.2).

**Top lacunas para cumprir o papel:**
1. Construir a ponte Lux → Singu: empresa ICP "não ativada" no rodízio e busca de stakeholders com cota (LX-01, E11-163..171) (§8).
2. Fazer os dados persistirem: guardar resultado da raspagem e fazer o enriquecimento CNPJá funcionar (§8).
3. Trocar a dependência de cookies (Lusha, LeadContact) por integração estável ou abandonar (SI-11) (§8).
4. Desligar `oracle-push-bitrix` depois da ponte com o Singu (§8).
5. Importar no Singu os cartões do Bitrix SPA 1316 (3.415) e SPA 1328 (1.464) (SI-19/SI-20) (§8, §9).
6. Corrigir o vazamento entre organizações em `admin-list-companies` (§8).
7. Decidir o destino do Pipeline Deals e das campanhas de e-mail próprias (§2, §8).

---

## 2. Comunicação

### Zapp Web V2

**Dossiê completo:** [sistemas/Zapp_Web_V2.md](sistemas/Zapp_Web_V2.md)

**Papel (desenho-alvo do dono):** canal único de toda comunicação da empresa, interna e com o cliente, humana ou automática. Lê telefone e WhatsApp do Singu. Os outros sistemas deveriam mandar mensagens por ele.

**O que ele NÃO faz (fronteiras):**
- Cadastro mestre de empresas e contatos: é o Singu V2. Os `contacts` do Zapp são "contatos de conversa", chaveados por telefone (dossiê §2).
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
| Chat (caixa de entrada) | Conversas em tempo real: responder, transferir, encerrar com motivo, IA, enviar produto | Receber e enviar [REAL]; transferir e encerrar [PARCIAL — quebrado em produção]: 0 encerramentos registrados (§3.2 A) |
| Filas, SLA e distribuição | Filas com rodízio, menos ocupado ou por habilidade; prazos de 1ª resposta | [PARCIAL] o rebalanceamento falhava 100% (PR #3476 aguardando DDL) (§3.2 A, §4.1) |
| Teams (chat interno) | Conversa entre colaboradores e departamentos | [REAL] tela; uso NÃO VERIFICADO (§3.2 A) |
| E-mail e Gmail | Caixa de e-mail ligada ao contato e cliente Gmail completo | [REAL] código; uso NÃO VERIFICADO (§3.2 A) |
| Telefonia | Discador SIP e histórico de chamadas | [PARCIAL] a gravação depende do Bitrix (§3.2 A) |
| Tarefas e agendamentos | Tarefas da conversa e mensagens agendadas | [REAL] (§3.2 A) |
| Contatos e CRM 360 | Contatos por tipo (cliente, fornecedor, transportadora, colaborador, prestador) + ficha 360 lida do Singu | [REAL] 4.346 contatos (§3.2 B) |
| Catálogo | Busca produtos no Promo Gifts e envia o cartão ao cliente | [REAL] código; uso NÃO VERIFICADO (§3.2 B) |
| Talk X (campanhas) | Disparo em massa com público, modelo, A/B, opt-out e limite de 500 por dia por conexão | [REAL] motor; volume NÃO VERIFICADO (§3.2 C) |
| Multiplix | Disparo em massa para empresas do Singu, filtradas por papel, ramo e UF | [PARCIAL] 11 de 200 etapas feitas; 0 disparos reais (§3.2 C) |
| Chatbot e automações | Robô de 1º atendimento e regras automáticas | [REAL] chatbot; [PARCIAL] automações (§3.2 C) |
| IA (copiloto) | Resumo, sugestão de resposta, objeções, risco de perda, voz | [PARCIAL] 77% das chamadas falhavam antes da PR #3544 (§3.2 D) |
| Conexões e Monitor Evolution | Conectar o número por QR, saúde e reconexão automática | [REAL] 1 conexão ativa (§3.2 E) |
| Omnichannel | Instagram, Telegram, Messenger, Webchat | [PARCIAL] 100% das mensagens são de WhatsApp (§3.2 E) |
| Segurança, LGPD e admin | Bloqueio de IP/país, passkeys, consentimento, auditoria | [REAL]/[PARCIAL] (§3.2 E) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | WhatsApp (Evolution GO, instância `PRINCIPAL`) | Mensagens recebidas, inclusive respostas dadas pelo celular | webhook `evolution-webhook` | [REAL] 10.089 mensagens em 7 dias | §6.1 |
| Sai | WhatsApp (Evolution GO) | Mensagens do atendente | fila `enqueue_outbound_message` → `message-delivery` | [REAL] | §6.1 |
| Entra | Singu V2 | Ficha 360, empresa por telefone, busca, público do Multiplix | leitura direta de banco (`crm-integration`, `multiplix-audience`) | [REAL] | §6.2 |
| Sai | Singu V2 | Interação de cada conversa encerrada | outbox `crm_sync_outbox` → RPC `sync_interaction_from_zapp` | [QUEBRADA] 474 itens parados há ~70 dias; faltam 2 segredos | §6.2; commit `1d57bbfdf48` |
| Sai | Singu V2 | Edição de campos de empresa e contato | `crm-integration` (`MUTABLE_FIELDS`) | [REAL] código | §6.2 |
| Entra | Promo Gifts V4 | Produtos, variações, categorias, fornecedores | leitura direta (`promogifts-catalog`) | [REAL] código | §6.5 |
| Entra/Sai | Gmail | E-mails do atendente | OAuth + sincronização a cada 5 min | [REAL] código | §6.5 |
| Sai | Bitrix24 | Lead a partir da conversa, contatos, chamadas | edge `bitrix-api` | [PARCIAL] falta `BITRIX_WEBHOOK_URL` | §6.5 |
| Entra | Outros sistemas (Lalamove, Supply…) | Pedido de envio de mensagem | gateway `integration-send` | [PLANEJADO] 0 de 102 etapas; `public-api` responde 410 | §6.3 |

**Situação real hoje:**
- Em 7 dias: 10.089 mensagens de clientes, mas só 3 enviadas pela tela do Zapp. As 637 respostas vieram do celular e só foram espelhadas. Foram 0 logins e 0 atendentes online (§1; `docs/PRONTO_PRODUCAO.md:12-30`).
- Transferir e encerrar estão quebrados em produção: 0 eventos, 0 encerramentos e 3.098 conversas sem `resolved_at` (§3.2 A).
- Nenhum atendimento chega ao histórico do cliente no Singu hoje (§6.2).
- Tamanho: 94 edges, 228 tabelas, 1.200 migrations, 35 crons. Último commit da main: 06/12/2026 (§1).
- Dois "Zapp" no ar: a V3 (`zapp.atomicabr.com.br` e `zappweb.app.br`) roda em outro banco e com outra Evolution (§10).

**Divergências entre o desenho-alvo e o código:**
- O Zapp não tem API para os outros sistemas mandarem mensagens: a `public-api` responde 410 e o gateway existe só em plano (§6.3).
- Champions, Loggi, Lalamove, DP V3, Singu, Sentinela e Fator X mandam WhatsApp direto pela Evolution, sem passar pelo Zapp (§6.4).
- O Zapp tem 4.346 contatos próprios e um pipeline `sales_deals` local, em vez de ler só do Singu e do Champions (§8 item 13).
- A "carteira" do Zapp (`client_wallet_rules`, atendente ↔ conexão) não lê a carteira do Singu (§8 item 13).
- Ainda tem ponte com o Bitrix24 (`bitrix-api`) (§6.5).
- A comunicação interna existe (Teams), mas o uso não foi comprovado (§3.2 A).
- Encerrar com "Venda realizada" não gera pedido em lugar nenhum (§4.1).

**Top lacunas para cumprir o papel:**
1. Construir o gateway de mensagens (`integration-send` + webhooks de status) para os outros sistemas enviarem pelo Zapp (§6.3, §8 item 1).
2. Consertar transferência, encerramento e filas: as PRs #3458 e #3476 aguardam DDL (§8 item 2).
3. Religar a fila Zapp → Singu cadastrando os 2 segredos (§6.2).
4. Migrar os envios diretos de Champions, Loggi, Lalamove, DP, Singu, Sentinela e Fator X para o Zapp (§6.4).
5. Levar a equipe a atender pela tela, e não pelo celular (§8 item 4).
6. Decidir o destino da V3 e apontar `zappweb.app.br` para a V2 (§10).
7. O dono decidir sobre o expurgo LGPD de 730 dias, que contradiz a regra "dados de atendimento não expiram" (§8 item 5).

---

### Hello V3

**Dossiê completo:** [sistemas/Hello_V3.md](sistemas/Hello_V3.md)

**Papel (desenho-alvo do dono):** central telefônica da empresa (softphone no navegador, filas, gravação e IA). Deve ler telefone e WhatsApp do Singu e substituir a telefonia do Bitrix24. Ligação recebida deveria virar lead no Champions e registro no contato do Singu (decisão D8, dossiê §2).

**O que ele NÃO faz (fronteiras):**
- WhatsApp e e-mail com o cliente: é o Zapp Web V2 (D8). A Inbox do Hello só recebe (§2).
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
| Discador e softphone (`/`, `/calls`) | Ligar e atender pelo navegador, espera, transferência, conferência | [REAL] SIP de verdade; [PARCIAL] ligação por WhatsApp (Wavoip) e agente de voz são simulados (§3.2) |
| Filas, grupos de toque, ramais e estacionamento | Distribuir chamadas e ver quem está livre | [REAL] (§3.2) |
| URA e roteamento (`/call-flow-designer`, `/routing-rules`) | Desenhar o fluxo da chamada recebida | [REAL] na tela; execução no tronco NÃO VERIFICADA (§3.2) |
| Discador de campanha e preditivo | Ligações em lote com lista "não ligue" e horário legal | [REAL] campanha; [PARCIAL] preditivo (§3.2) |
| Troncos SIP, portabilidade, 0800 | Cadastro da operadora (Nvoip, Directcall, TotalVoice, genérico, Wavoip) | [REAL] troncos; [PARCIAL] portabilidade só grava o pedido (§3.2) |
| Gravação e transcrição | Grava, transcreve e analisa o sentimento | [REAL], mas só grava o microfone do atendente, sem o áudio do cliente (`useCallRecording.ts:32-33`) (§3.3) |
| IA da conversa | Resumo, momentos-chave, objeções ao vivo, tradução, busca em transcrições | [REAL] a maioria; [PARCIAL] a barra de chamada ativa nunca aparece (`ActiveCallBar.tsx:63`) (§3.3) |
| Supervisão e qualidade | Painéis, notas de qualidade, coaching, escalas, ranking | [REAL]/[PARCIAL]: há números fixos e botões que criam dados fictícios em produção (§3.4) |
| Contatos | Cadastro próprio, importado do Bitrix | [REAL] (§3.5) |
| CRM paralelo (`/deals`, `/accounts`, `/renewals`, `/cadences`) | Negócios, saúde da conta, renovações | [PARCIAL] sobrepõe o Champions (§3.5) |
| Inbox omnichannel (`/inbox`) | Conversas de voz, WhatsApp, e-mail e chat | [PARCIAL] a resposta não sai do sistema (`useConversations.ts:157`) (§3.5) |
| Configurações, segurança e admin | MFA, passkeys, bloqueio de IP/país, integração Bitrix | [REAL]/[PARCIAL] (§3.6) |
| Páginas de venda (`/landing`, `/pricing`, `/vs/3cplus`) | Marketing do produto como SaaS | [PARCIAL] (§3.1) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Operadora SIP | Ligações recebidas e feitas | SIP no navegador + credencial pela edge `sip-config` | [REAL] código; operadora ligada hoje NÃO VERIFICADA | §6 |
| Entra | Bitrix24 | Contatos, leads, negócios, usuários e departamentos | edge `bitrix-api` | [REAL] | §6 |
| Sai | Bitrix24 | Registro de cada ligação atendida no card (cria lead ou contato se o número for novo) | `telephony.externalcall.register/finish` + fila `crm_sync_queue` | [REAL] (sem anexar o áudio) | §6; `useMultiChannelCall.ts:205-238` |
| Sai | Singu V2 / Promo Champions V2.1 | Fim de ligação no contato; `lead.criado (origem=telefone)` | outbox HMAC | [PLANEJADO] 0 referências no código (HE-01/HE-02) | §6, §8 |
| Entra | Departamento Pessoal V3 | Funcionários, ramais e ausências | evento assinado | [PLANEJADO] (HE-03) | §6 |
| Entra | Singu V2 | Telefone e WhatsApp do contato | — | [PLANEJADO]: o desenho-alvo pede, mas não há código (0 referências a Singu) | §6 |
| Entra | Wavoip (WhatsApp) / e-mail / widget | Mensagens recebidas | webhooks `whatsapp-inbound`, `email-inbound`, `chat-widget-session` | [PARCIAL] sem origem configurada | §6 |
| Sai | Resend | Alertas de segurança por e-mail | API | [REAL] | §6 |

**Situação real hoje:**
- As 5 linhas telefônicas da empresa continuam no Bitrix24. A portabilidade para um tronco do Hello depende de contratar operadora (decisão D29 pendente). O Hello ainda não é a telefonia de produção (§1).
- O uso real está NÃO VERIFICADO: o banco não foi consultado (§1).
- A única saída de dados para outro sistema é o registro de ligação no Bitrix24, e ele será desligado na onda 4 (§7).
- Tamanho: 108 rotas, 100 edges, 335 migrations, 168 tabelas. Último commit: 06/12/2026, com a CI aplicando 315/315 migrations e rodando 62/62 testes de RLS (§1).

**Divergências entre o desenho-alvo e o código:**
- Não lê telefone nem WhatsApp do Singu: tem `contacts` e `accounts` próprios, importados do Bitrix (§2, §5).
- Escreve as ligações no Bitrix24, que vai ser aposentado (§6).
- A Inbox recebe WhatsApp e e-mail, papel que é do Zapp (§8 item 9).
- Tem CRM paralelo (negócios, contas, renovações, cadências, ranking) que sobrepõe o Champions (§8 item 10).
- Usuários e departamentos vêm do Bitrix, não do DP V3 (§5).

**Top lacunas para cumprir o papel:**
1. Contratar a operadora e portar as 5 linhas do Bitrix (HE-01, D29) (§8 item 1).
2. Mandar o fim de ligação ao Singu e o `lead.criado` ao Champions antes de desligar o Bitrix (HE-02) (§8 item 2).
3. Gravar os dois lados da ligação, não só o atendente (§8 item 6).
4. Receber funcionários e ramais do DP V3 (HE-03) (§8 item 3).
5. Tirar a Inbox e o CRM paralelos, ou ligá-los ao Zapp e ao Champions (§8 itens 9-10).
6. Remover os botões que criam dados fictícios e os números fixos dos painéis (§8 item 11).

---

### Fuxico V2

**Dossiê completo:** [sistemas/Fuxico_V2.md](sistemas/Fuxico_V2.md)

**Papel (desenho-alvo do dono):** integrado ao Gmail, deve levar informação ao Champions, ao Supply e a outros sistemas. Hoje é um rastreador dos e-mails que o vendedor manda pelo Gmail: avisa quando o cliente abre, clica ou encaminha (§1). Atenção: o plano de desligamento do Bitrix (D8, FU-01) manda **aposentar** o Fuxico, o que conflita com o desenho de 06/12 (§1, §8).

**O que ele NÃO faz (fronteiras):**
- Não envia e-mail: quem envia é o Gmail do vendedor. Envio em massa, lote, sequências e A/B marcam "enviado" sem enviar nada (§3.4).
- Não captura lead por e-mail: pelo D8, isso vai para o Zapp Web V2 (§2).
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
| Rastreio (extensão + e-mails, links, documentos) | Pixel de abertura, links e documentos rastreados, alertas | [REAL] (§3.3) |
| Analytics | Abertura e clique por período, hora, país e aparelho | [REAL]; o benchmark está NÃO VERIFICADO (§3.3) |
| IA (otimizador, insights, follow-up) | Sugere assunto, horário e texto de follow-up | [PARCIAL] depende do gateway de IA do Lovable (§3.3) |
| Engajamento (lead scoring, follow-up, enquetes, descadastro) | Nota do contato, lembretes, enquete no e-mail, lista LGPD | [REAL] (§3.3) |
| Sequências, campanhas em massa, lote, A/B | Cadência e disparos | [PARCIAL] não enviam, mas registram "enviado" (§3.4) |
| Assinatura de documento (`/sign/:token`) | O cliente assina o documento enviado | [REAL] (§3.1) |
| Integrações (Bitrix24, Slack, webhooks, Zapier, WhatsApp) | Avisos e sincronização | [REAL] Bitrix, Slack e webhooks; [PARCIAL] WhatsApp é só um formulário (§3.3) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Gmail do vendedor (extensão) | Criação do rastreio, atividades, devoluções | 10 chamadas HTTP | [REAL] | §6 |
| Entra | Cliente | Abertura, clique, voto, assinatura | pixel, link, páginas públicas | [REAL] | §6 |
| Entra | Google | Login e leitura (escopo `gmail.readonly`) | OAuth | [PARCIAL] | `gmail-auth/index.ts:25` |
| Sai | Bitrix24 | Contato, negócio e atividade "e-mail aberto" | `bitrix24-sync` | [REAL] pela aba; automático NÃO VERIFICADO | §6 |
| Sai | Slack / Teams / webhooks / Zapier | Alertas de abertura e clique | HTTP | [REAL] (Teams NÃO VERIFICADO) | §6 |
| Sai | Resend | Relatórios agendados | API | [REAL] | §6 |
| Sai | Promo Champions V2.1 / Promo Supply V2 / Singu V2 | — | — | Inexistente (0 referências no código) | §6 |

**Situação real hoje:**
- O rastreio funciona no código (pixel, link, documento, extensão), mas o uso em produção está NÃO VERIFICADO (§1).
- Tamanho: 52 edges, todas com `verify_jwt = false`; 139 tabelas; 230 migrations. Último commit: 05/12/2026 (§1, §3.5).
- A única saída para outro sistema é o Bitrix24. Quando o Bitrix sair, o Fuxico fica isolado (§7).

**Divergências entre o desenho-alvo e o código:**
- O desenho de 06/12 pede que o Fuxico leve informação ao Champions e ao Supply, mas não existe nenhuma ligação com eles (§6).
- O plano D8/FU-01 manda aposentar o sistema, e ainda diz que o rastreio "está no Sales Machine". O código mostra que o rastreio completo está no Fuxico (§8 itens 1-2).
- Escreve atividades no Bitrix24 (§6).
- Telas de envio registram e-mails "enviados" que nunca saíram: os relatórios enganam (§3.4).

**Top lacunas para cumprir o papel:**
1. O dono decidir entre o desenho de 06/12 (Fuxico → Champions/Supply) e o plano de aposentar (FU-01) (§8 item 2).
2. Se o Fuxico ficar: criar a saída de eventos (e-mail aberto ou clicado) para o Champions, no lugar do `bitrix24-sync` (§7, §8 item 3).
3. Corrigir ou esconder sequências, massa, lote e A/B, que fingem enviar (§8 item 4).
4. Trocar a IA do Lovable por um provedor próprio (§8 item 7).
5. Ligar o contato rastreado ao contato do Singu (§6: 0 referências hoje).

---

## 3. Operação do Pedido

### Promo Design V2

**Dossiê completo:** [sistemas/Promo_Design_V2.md](sistemas/Promo_Design_V2.md)

**Papel (desenho-alvo do dono):** criação de mockup/arte junto do orçamento e fechamento da O.S. (Ordem de Serviço) de produção com a especificação da gravação. O mockup aprovado volta ao orçamento (Gifts/Champions); a O.S. fechada segue para quem grava. Material liso: compra e O.S. em paralelo; material fabricado: O.S. fecha antes da compra (dossiê §2).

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
| Painel | Métricas do dia, widgets, custo/uso de IA | [REAL] (dossiê §3.1) |
| Mockup Studio | Novo mockup em 3 passos com produto do Gifts, rascunhos, templates, comparador, editor multi-vista, exportar PDF/PNG | [REAL] (dossiê §3.1) |
| Aprovação do cliente | Link público `/mockup/approve/:token` para o cliente aprovar/rejeitar | [REAL], mas a decisão fica só no Design (dossiê §4.2) |
| Ordens de Serviço | Formulário, lista com próximo status, painel por status/técnica, PDF no navegador | [REAL] (dossiê §3.1) |
| Integrações | Fila `integration_queue` com "Reprocessar" e mapa de técnicas editável | [REAL] (dossiê §3.1) |
| DAM (biblioteca de arquivos) | Logos, artes, fotos, versões, coleções, lixeira, busca por texto (OCR) | [REAL]; OCR [PARCIAL] (dossiê §3.1) |
| Clientes e guia de marca | Cadastro local de clientes, cores/fontes por cliente, versões, link público | [REAL]; IA [PARCIAL] (dossiê §3.1) |
| Catálogo local | Produtos locais, usados se o catálogo do Gifts falhar | [REAL] (sobreposição) (dossiê §3.1, §3.3) |
| Magic Up e Video Studio | Geração de imagens e vídeos promocionais por IA | [PARCIAL] — sem `OPENROUTER_API_KEY` (dossiê §3.1) |
| Organização e Auditoria | Membros, papéis, MFA por papel, cota de IA, log de auditoria | [REAL] (dossiê §3.1, §5) |
| Fila da coordenação, aprovação da coordenação, SLA | Distribuir layouts e aprovar antes do vendedor | [PLANEJADO] DE-09..13 (dossiê §8) |
| O.S. ligada ao pedido/item do Champions | Nº do pedido, item e orçamento na O.S. | [PLANEJADO] DE-01/02 (dossiê §8) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Produtos, variações, áreas e técnicas de gravação | leitura direta de banco (chave anônima) | [REAL] | dossiê §6.1; `use-products.ts:122` |
| Entra | Cliente final | Aprovado/rejeitado no mockup | edge function (rotina no servidor) `mockup-approval` | [REAL] (link enviado à mão) | dossiê §6.1 |
| Entra | Promo Champions V2.1 | Item do pedido aprovado para abrir a O.S. | — | [PLANEJADO] DE-02 | dossiê §6.1 |
| Entra | Gifts V4 / Champions | Pedido de layout (briefing) e correção | — | [PLANEJADO] DE-08/DE-12 | dossiê §6.1 |
| Entra | Promo Supply V2 | Aprovação da O.S. por Compras | — | [PLANEJADO] DE-17 | dossiê §6.1 |
| Sai | Fast Gravações V2 | Job de gravação ao fechar a O.S. (`os.closed`), sem arte e sem nº do pedido | fila `integration_queue` + `integration-dispatcher` → `erp-api POST /jobs` | [REAL] | dossiê §6.2; `adapters/fast_gravacoes.ts:55-75` |
| Sai | Fast Gravações V2 | O.S. entregue (`os.completed`) | idem | [REAL] | dossiê §6.2 |
| Sai | Promo Champions V2.1 | Design criado/alterado (`design.created/updated`) | webhook HMAC → `receive-design-sync` | [REAL] (1 entrega, sem vínculo com orçamento) | dossiê §6.2 |
| Sai | Promo Supply V2 | O.S. fechada para compra | `integration-dispatcher` → `receive-os-sync` | [PARCIAL] — desligado desde 03/12 (adapter existe, nenhum gatilho) | dossiê §6.2 |
| Sai | "ERP genérico" | Eventos de O.S. | fila legada `os_webhook_queue` | [PARCIAL] — sem URL, responde `disabled` | dossiê §6.2 |

**Situação real hoje:**
- Uso baixo: 20 O.S. no banco e `mockup_drafts` vazia em 24/11; 1 evento entregue ao Champions e 4 na fila do Fast (auditoria 28/11) (dossiê §7.2).
- O processo real de Artes continua no Bitrix24 (SPAs 1114 e 1118) e no app `fechamento-artes` da VPS (373 linhas) (dossiê §7.1, §9).
- Integração com o Fast provada ponta a ponta em 24/11 (job criado com `technique_id=sublimacao`) (dossiê §6.2).
- Toda a IA está parada sem `OPENROUTER_API_KEY` em produção (dossiê §8 item 9).
- Último commit da main em 05/12/2026 (#256); 858 arquivos, 12 edge functions, ~192 migrations (dossiê §1).

**Divergências entre o desenho-alvo e o código:**
- Não recebe nada do Champions nem do Gifts: toda O.S. é digitada, cliente é texto livre, sem nº do pedido/item/orçamento (dossiê §8 item 1).
- Cadastro de clientes próprio (`/clients`) em vez do Singu V2; catálogo local em paralelo ao Gifts V4 (dossiê §8 item 8).
- Aprovação do cliente por link copiado e enviado "por fora", não pelo Zapp Web V2; o resultado não volta ao Champions (dossiê §4.2, §8 item 2).
- Conflito Supply × Design: o código manda toda O.S. "Pronta" ao Fast, inclusive gravação terceirizada e produto fabricado; o plano manda esses casos ao Supply com aprovação de Compras. Precisa decisão do dono (dossiê §8 item 4).
- Bitrix24 ainda é o caminho real (robôs + n8n da VPS "Artes - Fechamento Concluído → Bitrix24") (dossiê §6.2, §9).
- IA própria via OpenRouter, sem passar pelo Fator X V2 (dossiê §6.3, §8 item 9).

**Top lacunas para cumprir o papel:**
1. Receber o item do pedido do Champions e gravar nº do pedido/item/orçamento na O.S. (DE-01/02) (dossiê §8).
2. Receber pedido de layout do Gifts/Champions e devolver o mockup aprovado e o status (DE-08, DE-03) (dossiê §7.3).
3. Criar fila e aprovação da coordenação de Artes, com SLA (DE-09..13) (dossiê §8 item 3).
4. Decidir o destino da O.S. (Fast × Supply) e a aprovação de Compras antes de finalizar (DE-17/19) (dossiê §8 item 4).
5. Mandar o arquivo final junto com a O.S., prioridade e data reais (DE-04, DE-06) (dossiê §8 item 5).
6. Trazer os estados do fechamento do Bitrix (Diário/Urgente, Correção, Arquivo enviado) (DE-16/20) (dossiê §8 item 6).

---

### Promo Supply V2

**Dossiê completo:** [sistemas/Promo_Supply_V2.md](sistemas/Promo_Supply_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): receber a necessidade de compra do pedido do Champions (ou da O.S. do Design, para fabricado/personalizado), cotar com fornecedores, gerar a ordem de compra, acompanhar a produção no fornecedor até a coleta, homologar fornecedor e pedir pagamento ao Finance (dossiê §2).

**O que ele NÃO faz (fronteiras):**
- Pagar fornecedor → Promo Finance V2 (decisão D1) (dossiê §2).
- Cotar frete → Loggi Flow V2 / Lalamove V2 (D2) (dossiê §2).
- Conferir o material recebido → Estoki V2 (dossiê §2).
- Ser mestre de fornecedor → Singu V2; mestre de produto → Promo Gifts V4 (D34) (dossiê §2).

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
| Entrada da necessidade | `receive-os-sync` cria solicitação a partir do Champions ou do Design | [PARCIAL] — 284 presas em triagem (dossiê §3.2) |
| Solicitações e alçada | Kanban de solicitações, aprovação por valor | [PARCIAL] — `approval_rules` = 0 (dossiê §3.2) |
| Cotação | Registrar, comparar e pontuar cotações; cobrança automática do fornecedor | [PARCIAL] — e-mail não sai; última em 06/08 (dossiê §3.2) |
| Ordem de compra | Gerar pedido de compra a partir da cotação | [PARCIAL] (dossiê §3.2) |
| Acompanhamento | Kanban cotação → entregue, status de produção, faixa de prazo | [PARCIAL] (dossiê §3.2) |
| Pagamentos | Tela e tabela próprias; pagamento criado ao marcar "entregue" | [PARCIAL, contra D1] (dossiê §3.2) |
| Recebimento, devolução, estoque | Conferência, devolução com crédito/reposição | [PARCIAL, contra papel do Estoki] (dossiê §3.2) |
| Fornecedores | Cadastro, qualificação, risco por IA, desempenho, portal | [PARCIAL] (dossiê §3.2) |
| Fornecedores com API | XBZ (pedidos e pagamento), SPOT/Stricker, PunchOut | XBZ [REAL, parado]; SPOT [PARCIAL] (dossiê §3.2) |
| Centro de custo | Orçamento por centro de custo e trava | [PARCIAL] — trava só na tela (dossiê §3.2) |
| Fiscal e contratos | NF de fornecedor lida por IA, validação SEFAZ, contratos com assinatura | [PARCIAL] (dossiê §3.2) |
| Sourcing, licitações, negociação IA, recompra | Leilão reverso e sugestões | [PARCIAL] — várias telas com números fixos (dossiê §3.2) |
| Envio do pedido ao fornecedor | Por e-mail/WhatsApp pelo Zapp | [PLANEJADO] SU-09/18 (dossiê §3.2) |
| Peça piloto, ficha técnica, prova de gravação | Rito da O.S. de gravação terceirizada | [PLANEJADO] SU-24/25/26 (dossiê §3.2) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Champions V2.1 | Pedido aprovado, um evento por item | webhook HMAC `supply-dispatch` → `receive-os-sync` | [PARCIAL] — chegam sem valor/data/solicitante | dossiê §6; `receive-os-sync/index.ts:157` |
| Entra | Promo Design V2 | O.S. fechada | webhook HMAC `integration-dispatcher` → `receive-os-sync` | [PARCIAL] — NÃO VERIFICADO se ligado (o dossiê do Design diz desligado) | dossiê §6 |
| Entra | Promo Gifts V4 | Catálogo (PIM) | `external-db-bridge` (leitura) | [PARCIAL] — vínculo 0% | dossiê §6 |
| Entra | Singu V2 | Fornecedor mestre | — | [PLANEJADO] D34 | dossiê §6 |
| Entra | Estoki V2 | Recebimento conferido | — | [PLANEJADO] SU-30 | dossiê §6 |
| Sai | Promo Champions V2.1 | Status da compra, `compra.criada` | — | [PLANEJADO] SU-05/SU-40 | dossiê §6 |
| Sai | Promo Finance V2 | `pagamento.solicitado` com conferência tripla | — | [PLANEJADO] SU-27 | dossiê §6 |
| Sai | Loggi Flow V2 / Lalamove V2 | `compra.coleta_autorizada` | — | [PLANEJADO] SU-29 | dossiê §6 |
| Sai | Zapp Web V2 | Pedido de compra ao fornecedor | — | [PLANEJADO] SU-09/18 | dossiê §6 |
| Ida e volta | XBZ, SPOT/Stricker | Pedidos, pagamento, catálogo | API | XBZ [REAL, parado desde 04/12]; SPOT [PARCIAL] | dossiê §6 |

**Situação real hoje:**
- ~300 solicitações (284 do Champions, presas em triagem), ~60 cotações, ~30 pedidos, 3 pagamentos (dossiê §1).
- Última cotação e último pedido em 06/08/2026; Compras opera por WhatsApp, planilha e Bitrix (dossiê §1, §8.2 item 4).
- Sincronização XBZ (~220 pedidos) parada desde 04/12 15:57 UTC, com 21 falhas "XBZ sem resposta" (dossiê §3.2).
- "O Supply recebe, mas não avisa ninguém": `integration_outbox` vazia (dossiê §6).
- 145 tabelas, 42 edge functions, 441 migrations, 28 crons; main `a4327cb7` de 06/12 (dossiê §1, cabeçalho).

**Divergências entre o desenho-alvo e o código:**
- Paga fornecedor (tela `/pagamentos`, gatilho na entrega), contra D1; o Finance também tem `pedidos_compra` próprio (dossiê §8.2 item 1).
- Recebimento e estoque próprios, duplicando o Estoki (dossiê §8.2 item 2).
- Cadastro de fornecedores próprio (~10), sem ponte com o Singu; produto próprio, ponte com o Gifts em 0% (dossiê §2, §8.2 item 3).
- Saída de WhatsApp/Bitrix/Banco Inter declarada no outbox, fora do Zapp, sem produtor (dossiê §3.3, §6).
- Mesmo item pode virar duas solicitações (Champions usa id do item, Design usa id da O.S.) (dossiê §8.2 item 6).
- Edge `xbz-api-fetch` existe só em produção, sem código no repositório (dossiê §3.3).

**Top lacunas para cumprir o papel:**
1. Destravar a entrada do Champions (valor, data, solicitante) e a chave única por item do pedido; decidir D12 (pausar o envio) (dossiê §3.2, §6; SU-01).
2. Pedir pagamento ao Finance e desligar o pagamento próprio (SU-27, D1) (dossiê §8.2 item 1).
3. Devolver status da compra ao Champions (SU-05/SU-40) (dossiê §6).
4. Pedir coleta ao Loggi/Lalamove e receber a conferência do Estoki (SU-29/SU-30) (dossiê §7).
5. Enviar o pedido ao fornecedor pelo Zapp (SU-09/18) (dossiê §3.2).
6. Criar regras de alçada reais e homologação de fornecedor (SU-14/38) (dossiê §3.2).
7. Religar o XBZ e ler fornecedor do Singu (D34) (dossiê §8.2 itens 3 e 7).

---

### Fast Gravações V2

**Dossiê completo:** [sistemas/Fast_Gravacoes_V2.md](sistemas/Fast_Gravacoes_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): executor da gravação interna (chão de fábrica — fila, máquina, operador, perdas) e dono do manuseio/embalagem (decisão D32, emite `manuseio.concluido`) (dossiê §2.1).

**O que ele NÃO faz (fronteiras):**
- Arte, mockup, aprovação de arte e emissão da O.S. → Promo Design V2 (dossiê §2.2).
- Gravação terceirizada e sua peça piloto → Promo Supply V2 (SU-26) (dossiê §2.2).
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
| Fila de produção e Kanban | Ordens por técnica, 3 "No Jeito" por técnica automáticas, arrastar muda status | [REAL] — ~650 ordens (dossiê §1, §3.1) |
| Painel do operador | Iniciar/pausar/finalizar, quantidade, perdas e fotos | [REAL] (dossiê §3.1, §4.1) |
| Nova ordem manual | Coordenador/gerente cria ordem de gravação | [REAL] (dossiê §3.1) |
| API externa `erp-api` | Outros sistemas criam e consultam ordens (usada pelo Design) | [REAL] (dossiê §6 #2) |
| Rastreio público `/track` | Cliente vê o status da ordem sem o nome do cliente | [REAL] (dossiê §6 #16) |
| Embalagem/manuseio | Tarefa nasce ao finalizar a gravação; checklist, SLA, defeitos, retrabalho | [PARCIAL] — 0 tarefas (dossiê §4.2) |
| Remessas (`/logistics`) | Remessa nasce ao ficar "pronto para envio"; transportadora e rastreio à mão | [PARCIAL] — 0 remessas (dossiê §4.4) |
| Máquinas, operadores, turnos, gamificação | Cadastro, produtividade, passagem de turno, ranking | NÃO VERIFICADO (uso); 10 máquinas recebem ordens (dossiê §3.1, §9.4) |
| Indicadores | KPIs, OEE, controle estatístico, BI, custeio ABC | NÃO VERIFICADO (uso) (dossiê §3.1) |
| Manutenção (TPM) e previsão de falha | Planos, execuções, alertas; previsão por IA | [PARCIAL] — 0 registros (dossiê §1, §8.1) |
| Rastreabilidade de lotes e insumos | Lotes com assinatura eletrônica; estoque de tinta/tela | [PARCIAL] — vazio (dossiê §8.1 item 10) |
| Fichas técnicas e assistente de IA | Base de conhecimento e chat técnico | [PARCIAL] — IA sem chave (dossiê §3.2) |
| Peça piloto, telas/clichês, fila por estúdio | Etapas do processo real da fábrica | [PLANEJADO] FA-03/04/05 (dossiê §8) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Design V2 | O.S. fechada vira ordem "Na Fila" (`os.closed`), sem arte/mockup/cores/tiragem | `erp-api POST /jobs` (chave `x-api-key`) | [REAL] | dossiê §6 #1 |
| Entra | Promo Design V2 | O.S. entregue (`os.completed`) | idem | [REAL]; o que o Fast faz com ele NÃO VERIFICADO | dossiê §7 #14 |
| Entra e sai | Bitrix24 | Negócios viram ordens `BTX-<id>`; status, quantidade e perdas voltam | `bitrix24-sync` | [PARCIAL] — sem chaves; envio falha em silêncio | dossiê §6 #3 |
| Entra | Estoki V2 | `triagem.ok` libera a ordem | — | [PLANEJADO] FA-01 | dossiê §6 #5 |
| Entra | Promo Gifts V4 | Ficha técnica das técnicas | — | [PLANEJADO] FA-09 | dossiê §6 #7 |
| Sai | Promo Champions V2.1 | Início, piloto, conclusão, perdas | — | [PLANEJADO] FA-06/FA-10 | dossiê §6 #4 |
| Sai | Estoki V2 | `manuseio.concluido` / material gravado | — | [PLANEJADO] FA-08/FA-10 | dossiê §6 #5 |
| Sai | Promo Supply V2 | Perdas acima da tiragem (reposição), redirecionar para gravadora externa | — | [PLANEJADO] FA-06/FA-14 | dossiê §6 #8 |
| Sai | Cliente final | Status da ordem | página pública `/track` | [REAL] | dossiê §6 #16 |

**Situação real hoje:**
- Só a fila/Kanban tem uso: ~650 ordens; embalagem, remessa, manutenção e arquivo com 0 linhas (dossiê §1).
- Banco é 93% log de erro: `error_logs` ~2,9 milhões de linhas, 1,3 GB (dossiê §3.3).
- As 37 linhas do plano FA (240 etapas) estão "não iniciado" (dossiê §8.2).
- Bitrix deixou de ser usado para gravação desde mar/2026; processos paralelos (Apps Script, Painel Compras, planilha) com uso NÃO VERIFICADO (dossiê §8.4, §9).
- Crons de produção com execução recente `succeeded`; main `36cbbec30` de 06/12 (dossiê §3.2, cabeçalho).

**Divergências entre o desenho-alvo e o código:**
- A ordem nasce sem material e sem arquivo: nada liga a ordem à triagem do Estoki nem traz a arte do Design (dossiê §8.1 item 1).
- Toda mudança de status tenta avisar o Bitrix24 e falha em silêncio (dossiê §8.1 item 9).
- Remessa própria (`/logistics`) sobrepõe Estoki/Loggi; o plano diz que o Fast não expede (dossiê §8.1 item 6).
- Máquinas e fichas técnicas próprias, contra o plano (Finance e Gifts) (dossiê §2.2).
- Técnicas desencontradas: banco usa `laser`/`serigrafia`, código usa `silk-textile` (dossiê §3.5).
- Avisos de manutenção por WhatsApp/SMS (Twilio) são falsos; e-mail via Resend sem chave — nada passa pelo Zapp (dossiê §6 #13, #15).

**Top lacunas para cumprir o papel:**
1. Ordem em dois tempos: "aguardando material" até o `triagem.ok` do Estoki, com o arquivo copiado (FA-01) (dossiê §8.2).
2. Receber e confirmar o arquivo de gravação do Design (FA-02, DE-04) (dossiê §8.2).
3. Peça piloto quando o cliente pedir (FA-05) (dossiê §8.1 item 2).
4. Perdas avisam vendedor/Compras e abrem reposição acima de 2% (FA-06) (dossiê §8.1 item 4).
5. Emitir `manuseio.concluido` e conclusão ao Champions e ao Estoki (FA-08/FA-10) (dossiê §8.2).
6. Desligar o `bitrix24-sync` (FA-11) (dossiê §8.2).
7. Fila por estúdio/máquina com capacidade por dia (FA-03) (dossiê §8.1 item 3).

---

### Estoki V2

**Dossiê completo:** [sistemas/Estoki_V2.md](sistemas/Estoki_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): sistema do Estoque e Triagem — recebe o material do fornecedor, confere quantidade e avaria, faz a triagem peça a peça com fotos, endereça, guarda até a gravação, faz inventário, trocas/devoluções e prepara a saída (romaneio, box) (dossiê §2).

**O que ele NÃO faz (fronteiras):**
- Pedido do cliente → Promo Champions V2.1; cliente → Singu V2 (dossiê §2, §8).
- Compra e fornecedor → Promo Supply V2 (dossiê §2).
- Catálogo → Promo Gifts V4 (o Estoki só replica o cadastro) (dossiê §2).
- Gravação e manuseio → Fast Gravações V2 (D32) (dossiê §2).
- Frete → Loggi Flow V2 (D5/ES-17); faturamento, NF e boleto → Promo Finance V2 (dossiê §2).
- WhatsApp/SMS → Zapp Web V2 (dossiê §8).

**Quem usa:** operador de estoque/triagem (triador), conferente, supervisor/coordenador de estoque, administrador; pelos planos também Expedição e Logística. Papéis: operador, supervisor, admin — a conferência de recebimento exige supervisor (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | NÃO VERIFICADO — CI aponta `https://estoki-v2.vercel.app`; projeto Vercel oficial `estoki-v2` (team juca1) (dossiê §1) |
| Repositório | `adm01-debug/Estoki_V2` (público) (dossiê §1) |
| Supabase | `ookjbflsnoefnsixrspc` (dossiê §1) |
| Departamento dono | Estoque e Triagem (dossiê §1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Recebimento | Novo recebimento manual ou importar NF (XML), um lote por item | [REAL] — 43% concluído (dossiê §1, §3.2) |
| Conferência de recebimento | Volumes, scan, voz, balança, assinatura → conferido/divergência | [REAL] com lacunas (não é cega; avaria não é gravada) (dossiê §3.3) |
| Triagem / qualidade | Amostragem, fotos obrigatórias, aprovado/reprovado, setor de conserto | [PARCIAL] — 39% (dossiê §1, §3.3) |
| Estoque e armazenagem | Posições porta-palete/box, putaway, mapa, endereçamento, etiquetas | [REAL]; tarefas de guarda só à mão [PARCIAL] — 65% (dossiê §3.4) |
| Custódia por zona | Transferência entre zonas com assinatura, checkpoints, ocorrências de perda | [REAL], manual (dossiê §3.4) |
| Inventário e ajustes | Ciclos e contagens; ajuste solicitado e aprovado | Ciclo [PARCIAL] (não gera contagens); ajustes [REAL] — 47% (dossiê §3.7) |
| Picking e ondas | Separação com baixa de estoque; ondas | Picking [REAL]; ondas [PARCIAL] (dossiê §3.1) |
| Romaneio e entrega | Carga, motorista, rota; entregue/recusado | [PARCIAL] — sem comprovante (dossiê §3.6) |
| Trocas e devoluções | Registro e painel | [REAL] — 71% (dossiê §1, §3.1) |
| Análises | KPIs, alertas, divergências, score de fornecedor, rastreabilidade | [REAL] (dossiê §3.1) |
| Pedidos e clientes próprios | Cadastro manual de pedidos e clientes | [REAL] (fora do papel) (dossiê §3.1) |
| Transportadoras, pagamentos, marketplaces | Cotação/rastreio próprio, PIX/boleto/Stripe, Mercado Livre/Amazon/SAP/TOTVS | [PARCIAL] (fora do papel) (dossiê §6.2) |
| Saída e retorno da gravação/manuseio | Material vai ao Fast e volta | [PLANEJADO] (só enum sem uso) (dossiê §3.6) |
| Reserva por pedido, amostras, requisição de insumos | — | Reserva [PARCIAL]; amostras e requisição inexistentes (dossiê §3.5, §3.8, §8) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Cadastro de produto (nunca o estoque) | edge `produtos-sync` + cron 30 min | [REAL] — 20.877 produtos | dossiê §6.1 |
| Entra | Fornecedor (NF-e) | XML da NF de entrada | importação manual na tela | [PARCIAL] (XML não é guardado) | dossiê §3.2, §6.2 |
| Entra | Promo Champions V2.1 | Pedido e itens | — | [PLANEJADO] ES-02 | dossiê §6.1 |
| Entra | Promo Supply V2 | Pedido de compra e previsão | — | [PLANEJADO] ES-05 | dossiê §6.1 |
| Entra | Loggi Flow V2 | `coleta.realizada` cria o recebimento | — | [PLANEJADO] ES-01 | dossiê §6.1 |
| Entra | Promo Finance V2 | `nf.autorizada` libera expedição | — | [PLANEJADO] ES-04 | dossiê §8 |
| Entra | Fast Gravações V2 | Retorno do material gravado e manuseado | — | [PLANEJADO] ES-03 | dossiê §6.1 |
| Sai | Fast / Finance / Supply | `triagem.ok` (libera gravação e 2ª parcela) | — | [PLANEJADO] ES-08 | dossiê §6.1 |
| Sai | Supply / Champions | Divergência e devolução | — | [PLANEJADO] ES-05 | dossiê §6.1 |
| Sai | Loggi Flow V2 | Romaneio abre a coleta | — | [PLANEJADO] ES-17 | dossiê §6.1 |
| Sai | Fornecedor | Alerta de divergência por e-mail | Resend (`alerta-divergencia-fornecedor`), botão manual | [REAL] (chave NÃO VERIFICADO) | dossiê §3.3, §6.2 |

**Situação real hoje:**
- Quase tudo com poucas linhas: `lotes` 37, `eventos_triagem` 11, `orders` 5, `romaneios` 25, `comprovantes_entrega` 0, `receivings` 0; dado de teste e real nunca separados; uso real NÃO VERIFICADO (dossiê §1).
- Exceção: 20.877 produtos replicados do catálogo do Gifts (dossiê §6.1).
- 247 edge functions: 100 publicadas, 147 sem deploy, a tela chama 22; 43 tabelas que as edges supõem não existem (dossiê §1, §3.9).
- 6 crons ativos, 519 execuções e 0 falhas em 7 dias (medição de 02/12) (dossiê §1).
- Segurança: senha de produção no histórico do git (SEC-01) em repositório público (dossiê §5).

**Divergências entre o desenho-alvo e o código:**
- É uma ilha: nenhuma integração com Champions, Supply, Fast, Loggi, Lalamove, Finance ou Bling (dossiê §8 item 1).
- Pedidos e clientes próprios, em vez de Champions e Singu (dossiê §8, tabela de conflitos).
- Pagamentos, PIX, boleto e Stripe próprios, em vez do Finance (dossiê §8).
- Cotação, etiqueta e rastreio de frete próprios, em vez do Loggi Flow (D5/ES-17 manda desligar) (dossiê §8).
- WhatsApp/SMS próprios (stubs), em vez do Zapp Web V2 (dossiê §6.2, §8).
- Estoque também existe no Champions (CH-45, NÃO VERIFICADO) e recebimento/estoque no Supply (dossiê §8; dossiê Supply §8.2).

**Top lacunas para cumprir o papel:**
1. Receber pedido e itens do Champions (ES-02) e ligar o recebimento à compra do Supply (dossiê §8 item 2).
2. Recebimento criado pela coleta do Loggi/Lalamove (ES-01) (dossiê §3.2).
3. Triagem ligada ao lote, comparando com a O.S., e emitir `triagem.ok` (ES-08) (dossiê §8 itens 3 e 4).
4. Saída para gravação e retorno do Fast (ES-03) (dossiê §8 item 8).
5. Romaneio abrindo a coleta no Loggi, com comprovante de entrega (ES-17) (dossiê §3.6, §8 item 10).
6. Rastreabilidade por volume com bip e foto (ES-24, plano 21) (dossiê §8 item 18).
7. Desligar as funções fora do papel (pedidos, pagamentos, frete, marketplaces) (dossiê §8).

---

### Loggi Flow V2

**Dossiê completo:** [sistemas/Loggi_Flow_V2.md](sistemas/Loggi_Flow_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12). É o sistema da Logística: decide como o material se move e quanto custa. Cuida da coleta no fornecedor ou na gravadora até a Expedição e da saída ao cliente: cotar frete, escolher a transportadora, despachar com NF, rastrear, registrar ocorrências e comprovante, conciliar a fatura de frete (dossiê §2). Pela regra de 06/12, recebe o pedido do Promo Champions V2.1 e devolve os status a ele.

**O que ele NÃO faz (fronteiras):**
- Dono do pedido e aviso ao vendedor → Promo Champions V2.1 (dossiê §2).
- Emitir NF/DANFE, pagar frete, cobrar → Promo Finance V2 (hoje Bling) (dossiê §2, D16).
- Conferir, triar, embalar, montar romaneio (lista de volumes da carga) e bipar caixas → Estoki V2 (dossiê §2, D5).
- Executar a corrida Lalamove e cadastrar motorista terceirizado → Lalamove V2 (dossiê §2, D2).
- Cadastro mestre de clientes, fornecedores e transportadoras → Singu V2 (decisão de 06/12; `docs/FONTE-DE-DADOS-CADASTROS.md:7-12`).
- Peso e caixa do produto → Promo Gifts V4 (dossiê §2).
- Mensagem a cliente e transportadora → Zapp Web V2 (dossiê §2, LO-08).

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
| Coletas Compras | Cadastro manual da coleta no fornecedor, conferência de quantidade/peso e comprovante | [REAL] no código, entrada manual (dossiê §3.1) |
| Cotação e Despacho / Kanban de Entregas | Quadro Pronto despacho → Cotação → NF emitida → Despachado; banco bloqueia despacho sem NF | [REAL] / Kanban [PARCIAL]: arrastar para "NF emitida" é recusado pelo banco (dossiê §3.1) |
| Envios Clientes | Cadastro da entrega (`ENT-<ano>-<seq>`) e botão "avisar cliente por WhatsApp" | [REAL] no código (dossiê §3.1) |
| Cotação de frete (Frete, Multi-Canal "Nexus Blast", Dashboard) | Cota em tabela local + Rodonaves, Melhor Envio e Lalamove; demais por WhatsApp/e-mail | [PARCIAL]: "Selecionar" não volta para a entrega; e-mail não envia; Lalamove com coordenada 0,0 (dossiê §3.1) |
| Rodonaves RTE | Rastreio, comprovante, cotação, coleta (criar/agendar/cancelar) | [PARCIAL]: várias rotas respondem 403; cotação quebrada (dossiê §6.1) |
| Melhor Envio | Cotação, compra de frete, etiqueta, rastreio, saldo | [REAL] na rotina do servidor (dossiê §6.1) |
| Rastreio (Central, Motorista, Mapa, página pública `/rastrear`) | Acompanhamento unificado e consulta do cliente por código/NF | `/rastrear` [REAL]; link "Partilha Segura" quebrado; previsão de atraso nunca roda [PARCIAL] (dossiê §3.1) |
| Ocorrências / Logística reversa | Avaria, extravio, devolução com estorno | [REAL] / [PARCIAL]: qualquer usuário aprova estorno (dossiê §3.1) |
| Gestão de BOX / Fretes internos | 16 boxes de expedição; frete próprio com motorista em texto livre | [PARCIAL] / [REAL] (dossiê §3.1) |
| Financeiro do frete (Custos, Inteligência, Conciliação, Alertas) | Custo por transportadora, importação de fatura de frete | [PARCIAL]: conciliação pode pagar duas vezes (dossiê §3.1) |
| Cadastros locais (Transportadoras, Fornecedores, Clientes, Rotas) | Cadastro próprio, paralelo ao Singu | [PARCIAL]: credenciais das transportadoras legíveis por qualquer logado (dossiê §3.1) |
| Exportação de Dados | Exporta entregas, cotações e transportadoras em CSV/PDF | [REAL], conflita com a regra "nenhuma informação sai do sistema" (dossiê §3.1) |
| Integração Bitrix24 (admin) | Lê SPAs e cria entregas/coletas | [PARCIAL], a desligar (decisão de 28/11) (dossiê §3.1) |
| Gamificação, Admin e segurança | Ranking/XP/loja; usuários, auditoria, lixeira, webhooks de saída | [REAL]/[PARCIAL]: trocar papel de usuário sempre falha (dossiê §3.1) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Champions V2.1 | `pedido.formalizado` | evento (planejado) | [PLANEJADO] | dossiê §6.3 (LO-01) |
| Sai | Promo Champions V2.1 | status da entrega, `pedido.entregue` + comprovante | evento (planejado) | [PLANEJADO] | dossiê §6.3 (LO-20/21) |
| Entra | Estoki V2 | `romaneio.pronto` | evento (planejado) | [PLANEJADO] | dossiê §6.3 (LO-03) |
| Sai | Estoki V2 | `coleta.realizada` | evento (planejado) | [PLANEJADO] | dossiê §6.3 (LO-15) |
| Entra | Promo Gifts V4 | pedido de cotação `POST /freight-quote` | rotina no servidor (edge function) | [PLANEJADO]: contrato escrito só no Gifts; nenhum lado chama nem recebe | dossiê §3.2, §6.3; Gifts §6 |
| Sai | Promo Finance V2 | pedido de NF; pedido de pagamento de frete | evento (planejado) | [PLANEJADO] | dossiê §6.3 (LO-12/24) |
| Sai | Lalamove V2 | `corrida.solicitada` | evento (planejado) | [PLANEJADO]; hoje o Loggi chama a Lalamove direto | dossiê §6.3 (D2) |
| Entra/Sai | Singu V2 | espelho de clientes/fornecedores/transportadoras por CNPJ | rotina (planejada) | [PLANEJADO] | dossiê §6.3 |
| Entra/Sai | Rodonaves, Melhor Envio, Lalamove (API) | cotação, coleta, etiqueta, rastreio | rotinas no servidor + webhooks | [PARCIAL] / Melhor Envio [REAL] | dossiê §6.1 |
| Sai | Cliente final | WhatsApp de status da entrega | Evolution direta (instância `PRINCIPAL`) | [PARCIAL] | dossiê §6.4; Zapp §6.4 |
| Sai | Clientes cadastrados | webhook de status | gatilho no banco → `webhook-status` | [REAL] no código | dossiê §3.1 |
| Entra/Sai | Bitrix24 | SPAs 1186, 1234, 1050 | `bitrix24-integration` | [PARCIAL] → desligar | dossiê §6.3 |

**Situação real hoje:**
- Sem operação real: `entregas`, `coletas`, `clientes`, `fornecedores`, `cotacoes_frete` e `ocorrencias` com 0 linhas em 05/12/2026 (77 coletas e 68 entregas inseridas e apagadas) (dossiê aviso inicial, §3.3).
- Só 5 transportadoras cadastradas (Rodonaves, Lalamove, Total Express, Correios, Melhor Envio); Total Express e Correios marcadas "API homologada" sem integração (dossiê §3.3, §6.1).
- 940 etapas de plano no repo: 34 completas (3,6%), 155 bloqueadas (dossiê §8).
- Usuário comum (`user`) não consegue mudar nenhum status: só admin pode atualizar coletas e entregas (dossiê §4.1, §5).
- Operação real segue em planilhas, telefone e WhatsApp (dossiê §2).

**Divergências entre o desenho-alvo e o código:**
- Nenhuma linha de código fala com Champions, Estoki, Singu, Finance ou Lalamove V2 (`grep` = 0) (dossiê §2).
- Cadastros próprios de clientes, fornecedores e transportadoras em vez do Singu; o plano D34 ainda diz "Loggi é mestre de transportadoras", contra a decisão de 06/12 (dossiê §2).
- WhatsApp direto na Evolution, sem passar pelo Zapp (dossiê §6.3).
- Integração Lalamove própria duplicando o Lalamove V2 (dossiê §2).
- Ponte Bitrix24 ainda no código (dossiê §6.3).
- Estoki V2 tem 23 rotinas de frete/etiqueta concorrentes (dossiê §2).
- Defeitos que aparecem no 1º dia de uso: rotina diária inventa data de entrega; webhook genérico marca "saiu para entrega" como entregue; cotação "R$ 1.500" vira R$ 1,50 (dossiê §8).

**Top lacunas para cumprir o papel:**
1. Receber o pedido do Champions e devolver status/entregue/comprovante (LO-01, LO-20/21); `entregas` e `coletas` nem têm `pedido_id` (dossiê §8).
2. Criar o lado Loggi da cotação para o Gifts (`/freight-quote`) (dossiê §3.2).
3. Ligar eventos com Estoki (romaneio → recotação; coleta → recebimento) (dossiê §8).
4. Pedir a corrida ao Lalamove V2 em vez de chamar a Lalamove direto (dossiê §8).
5. Ler cadastros do Singu e mandar mensagens pelo Zapp (dossiê §2, §6.3).
6. Corrigir permissões e os defeitos de 1º dia (operador sem poder mudar status; credenciais expostas; `rodonaves-api`/`lalamove-api` sem checar quem chama) (dossiê §8).
7. Desligar a ponte Bitrix24 (dossiê §6.3).

---

### Lalamove V2

**Dossiê completo:** [sistemas/Lalamove_V2.md](sistemas/Lalamove_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12). Executa corridas urbanas rápidas (moto, carro, Fiorino, van, caminhão) pela API da Lalamove: cota, cria o pedido, acompanha o motorista, avalia o risco do motorista, recebe fotos de coleta e entrega e trata exceções. Pela decisão D2, só executa a corrida que o Loggi Flow V2 pedir; também é o cadastro mestre de motoristas (D34) (dossiê §2).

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
| Novo pedido | Cota, revalida o preço e cria a corrida (paga) com coleta e uma entrega | [REAL] em código; só 2 paradas na tela (dossiê §3.2, §3.4) |
| Pedidos | Lista, busca por ID, importa CSV, cancelar, trocar motorista, taxa de urgência, avaliar motorista | [REAL] em código (dossiê §3.1) |
| Motoristas e aprovações | Score de risco, bloqueio automático, fila de aprovação do gestor | [REAL] em código (dossiê §3.6) |
| Rastreio e alertas ("Guardian") | Mapa ao vivo, motorista parado, desvio, atraso, escalonamento | [REAL] em código; nada é enviado em produção (dossiê §3.7) |
| Comprovantes (POP/POD) | Fotos de coleta e entrega por webhook | [REAL] em código, nunca exercitado: `lalamove_stops` = 0 (dossiê §3.8) |
| Operações UAPI (portal corporativo) | Carteira, extrato, histórico, cupons, frota | [PARCIAL]: 0 sessões em produção (dossiê §3.5) |
| Analytics e relatórios | Métricas, SLA, mapa de calor, relatórios | [REAL] em código; relatório avançado lê colunas nunca gravadas [PARCIAL] (dossiê §3.1) |
| Mensageria | Avisos ao motorista, fornecedor e contato de entrega | [PARCIAL]: sem segredos em produção (dossiê §6.2) |
| Integrações (Bitrix24, Base CRM, configurações) | Liga deals do Bitrix; consulta fornecedores no banco externo | [PARCIAL] (dossiê §3.1) |
| Sistema e segurança | Fila de jobs, cotas, MFA em 17 rotas, bloqueio de IP/país | [REAL] (dossiê §3.1) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Loggi Flow V2 | `corrida.solicitada` | evento com assinatura (planejado) | [PLANEJADO] (LA-01) | dossiê §6.2 |
| Sai | Loggi Flow V2 e Promo Champions V2.1 | `corrida.status` | evento (planejado) | [PLANEJADO] (LA-06) | dossiê §6.2 |
| Sai | Estoki V2 (via Loggi) | coleta concluída → recebimento | evento (planejado) | [PLANEJADO] (LA-07) | dossiê §6.2 |
| Entra | Promo Supply V2 | coleta autorizada interna | evento (planejado) | [PLANEJADO] (SU-29) | dossiê §6.2 |
| Sai/Entra | Zapp Web V2 | avisos e respostas do motorista | canal Zapp no código | [QUEBRADA]: a API do lado do Zapp não existe; `zapp-callback` recusaria chamadas | dossiê §6.2; Zapp §6.3 |
| Sai | Motorista/fornecedor | WhatsApp | Evolution direta (instância `lalamove`), reserva do canal Zapp | [PARCIAL]: nenhum envio em produção | Zapp §6.4; dossiê §3.7 |
| Sai/Entra | API Lalamove v3 | cotação, pedido, status, webhooks | rotinas no servidor | [REAL] em código; nunca operou de verdade | dossiê §6.1 |
| Entra | Banco externo `doufsxqlfjyuvxuezpln` | fornecedores e filiais | leitura direta de banco | [PARCIAL] | dossiê §6.2 |
| Sai | Bitrix24 | deals (não o SPA 1690) | `bitrix24-sync` | [PARCIAL], sem credenciais | dossiê §6.2 |

**Situação real hoje:**
- Nunca operou em produção: 50 pedidos de teste, nenhum real; último pedido em 27/08/2026 (dossiê resumo, §6.1).
- Webhook recebeu 1 evento válido, 214 sem assinatura e 223 com assinatura inválida; causa NÃO VERIFICADA (dossiê §4.7, §8).
- 1.497 alertas gerados, 0 enviados; configurações de alerta desligadas (dossiê §3.1, §3.7).
- A operação real de corridas roda no Bitrix24 (SPA 1690) + 8 fluxos n8n de março/2026, 7 sem autenticação (dossiê resumo, §6.2).
- Credenciais vazadas no histórico do repo público; rotação NÃO VERIFICADA (dossiê §1, §8).

**Divergências entre o desenho-alvo e o código:**
- O Loggi Flow V2 tem integração Lalamove própria; as duas não se falam (dossiê §8).
- WhatsApp cai na Evolution direta porque o Zapp não tem a API de integração (Zapp §6.3).
- Ponte Bitrix24 sincroniza deals, não o SPA 1690 que a operação usa (bug B21) (dossiê §6.2).
- A corrida não guarda quem pediu, departamento nem centro de custo; não dá para ratear custo por pedido (dossiê §3.2, §8).
- Regra "quando usar Lalamove × transportadora" não existe (pergunta Q59 aberta) (dossiê §7).

**Top lacunas para cumprir o papel:**
1. Receber `corrida.solicitada` do Loggi e devolver status ao Loggi e ao Champions (LA-01, LA-06) (dossiê §8).
2. Pôr a primeira corrida real em produção: credenciais, webhook com assinatura válida (dossiê §8).
3. Enviar avisos pelo Zapp (depende da API do lado do Zapp) (dossiê §6.2).
4. Registrar solicitante, pedido e centro de custo em cada corrida (dossiê §8).
5. Desligar `bitrix24-sync` e os fluxos n8n (LA-10) depois da migração (dossiê §8).
6. Decidir a regra de uso (região, valor máximo sem aprovação — Q59) (dossiê §7).

---

## 4. Financeiro

### Promo Finance V2

**Dossiê completo:** [sistemas/Promo_Finance_V2.md](sistemas/Promo_Finance_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12). Analisa o crédito do cliente na 1ª venda, emite boleto e NF, cobra atrasados, é o único que paga fornecedor (D1), cuida de contas a pagar e a receber, conciliação, fluxo de caixa, DRE e centro de custo, e paga a comissão apurada pelo Champions (D10) (dossiê §2). Pela regra de 06/12, recebe do Promo Champions V2.1 e devolve status a ele.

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
| Análise de crédito 1ª venda | Recebe pedido do Champions, mostra alertas do CNPJá, decide limite e parcelas, devolve a decisão | [REAL] (~120 análises) (dossiê §3.2) |
| Contas a receber | Cadastro, baixa (inclusive automática pelo extrato), etapa de cobrança | [PARCIAL]: ~20 linhas; não nasce do pedido (dossiê §3.2) |
| Boleto / PIX (Asaas) | Emissão e 30 ações via Asaas | [PARCIAL]: tabelas Asaas com 0 linhas, sandbox (dossiê §3.2) |
| NF-e de saída | Telas de emissão | **simulador** (`Math.random`); a NF real sai do Painel Financeiro da VPS (n8n + Bling) (dossiê §3.2) |
| NF-e de entrada (SEFAZ) | Puxa notas recebidas e manifesta | [PARCIAL]: sem certificado cadastrado (dossiê §3.2) |
| Cobrança (régua) | Régua diária por WhatsApp e e-mail, acordos, protesto | [PARCIAL]: 0 uso; grava em colunas inexistentes (dossiê §3.2) |
| Contas a pagar + alçada | Cadastro, recorrentes, vencidas; aprovação obrigatória acima de R$ 5.000 | [PARCIAL] / alçada [REAL no banco, sem uso] (dossiê §3.2) |
| Conciliação bancária | Importa OFX, sugestões por IA, Open Finance em sandbox | [PARCIAL] (dossiê §3.2) |
| DRE, balanço, centro de custo, fluxo de caixa | Demonstrativos por competência, 8 centros de custo | [PARCIAL] (dossiê §3.2) |
| Compras (módulo próprio) | Pedidos de compra com aprovação | [PARCIAL], concorre com o Supply (dossiê §3.2, §8.2) |
| Tributário / Reforma / SPED (Tributus) | ~40 telas: simulação de regime, ICMS-ST, SPED, DARF | [PARCIAL] (dossiê §3.2; ver ficha Tributus) |
| Comissão de vendedor | — | [PLANEJADO] (D10) (dossiê §3.2) |
| Administração (SSO, SCIM, auditoria, IA, saúde) | Acesso corporativo, copilotos, observabilidade | [PARCIAL]/[REAL] por tela (dossiê §3.1, §3.3) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Champions V2.1 | `credito.solicitado` | outbox do Champions → rotina `credito-solicitacao` (assinada) | [REAL] | dossiê §6; Champions §6.2 |
| Sai | Promo Champions V2.1 | `credito.decidido` (limite, parcelas) | `credito-analise` → `receive-credit-decision` | [REAL] | dossiê §6; Champions §6.2 |
| Entra | Promo Champions V2.1 | `pedido.formalizado`, `comissao.apurada` | evento (planejado) | [PLANEJADO] | dossiê §6 (FI-21, D10) |
| Entra/Sai | Promo Supply V2 | `pagamento.solicitado` / `pagamento.efetuado` | evento (planejado) | [PLANEJADO] | dossiê §6 (FI-10/14) |
| Entra | Loggi Flow V2 | pedido de NF e de pagamento de frete | evento (planejado) | [PLANEJADO] (lado Loggi) | Loggi §6.3 |
| Sai/Entra | Asaas | boleto, PIX, webhook | rotina no servidor | [PARCIAL] (sandbox, 0 linhas) | dossiê §6 |
| Sai/Entra | Bling v3 | NF, pedidos, contas | rotina no servidor | [PARCIAL] (0 linhas) | dossiê §6 |
| Entra | SEFAZ | NF-e recebidas | rotina a cada 15 min | [PARCIAL] (sem certificado) | dossiê §6 |
| Sai/Entra | Bitrix24 | anomalias, tributário, SPED, perfil | 6 rotinas | [PARCIAL] (0 linhas) | dossiê §3.3, §6 |
| Sai | Cliente | cobrança por WhatsApp | Evolution direta | NÃO VERIFICADO | dossiê §3.2, §6 |

**Situação real hoje:**
- Uso baixo: 1 empresa, ~10 clientes, ~20 contas a pagar, ~20 a receber, 6 boletos, 5 NFs; o volume real é `analises_credito` (~120) vindo do Champions (dossiê §1).
- O sistema financeiro que a empresa usa é outro: o Painel Financeiro da VPS (~5.256 parcelas, ~3.281 vendas, ~1.278 NFs), com n8n + Bling (dossiê §1).
- 273 tabelas, 114 rotinas no servidor, 43 agendamentos ativos (dossiê §1).
- Banco desalinhado do código: 188 de 272 tabelas com colunas divergentes; 39 escritas em coluna inexistente (17/11; correção NÃO VERIFICADA) (dossiê §3.4).

**Divergências entre o desenho-alvo e o código:**
- Tabela própria de `clientes` e `fornecedores` em vez de ler do Singu (dossiê §3.1, §3.4).
- Módulo Compras próprio concorre com o Supply (dossiê §8.2).
- Alçada de pagamento em dois lugares (Finance R$ 5.000 × Supply sem regras) (dossiê §8.2).
- WhatsApp de cobrança direto na Evolution, sem Zapp (dossiê §6).
- 6 rotinas ainda escrevendo no Bitrix24 (dossiê §3.3).
- NF de saída é simulador, com telas que parecem reais (risco de "emitir" sem efeito fiscal) (dossiê §8.2).
- Lê o CRM antigo "Gestão de Clientes" (`pgxfvjmuubtbowutlide`) (dossiê §6).

**Top lacunas para cumprir o papel:**
1. Substituir o Painel Financeiro da VPS: migrar parcelas, vendas e NFs (FI-43..53) (dossiê §8.1).
2. Conta a receber nascendo de `pedido.formalizado` do Champions (FI-21) (dossiê §8.1).
3. NF real (Bling, emissor único, evento `nf.autorizada`) e boleto real (Asaas/banco) (FI-33/35/37, FI-24) (dossiê §8.1).
4. Pagamento a fornecedor pedido pelo Supply, com aviso de volta (FI-10..14) (dossiê §8.1).
5. Comissão vinda do Champions (D10) (dossiê §8.1).
6. Corrigir o desalinhamento do banco antes de usar cobrança e Asaas (dossiê §8.2).
7. Ler clientes do Singu e cobrar pelo Zapp (decisão de 06/12; dossiê §6).

---

### Tributus

**Dossiê completo:** [sistemas/Tributus.md](sistemas/Tributus.md)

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
| Apuração (ICMS-ST, IPI/ISS, PIS/COFINS, IRPJ/CSLL, DARF, retenções) | Telas de cálculo e guias | [REAL] no código; uso NÃO VERIFICADO (dossiê §4) |
| SPED, PER/DCOMP, fechamento mensal | Arquivos e fechamento | [REAL] no código; uso NÃO VERIFICADO (dossiê §4) |
| NF-e recebidas / SEFAZ | Notas de entrada e certificados | [REAL] no código; uso NÃO VERIFICADO (dossiê §4) |
| Reforma Tributária (IBS/CBS, split payment) | Projeção 2026-2033 | [REAL] no código; uso NÃO VERIFICADO (dossiê §4) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Bitrix24 | dado tributário | `enviar-bitrix24-tributario` | NÃO VERIFICADO o que envia | dossiê §5 |
| Entra | CNPJá | dados do CNPJ | `cnpja-lookup` | [REAL] no código | dossiê §4 |

**Situação real hoje:**
- Sem repositório, sem pasta no servidor; só o módulo no Finance (dossiê §1).
- O código "10/10 completo" de abril/2026 no Claude.ai não é o do Finance; não há prova de importação (dossiê §5).

**Divergências entre o desenho-alvo e o código:**
- Ainda envia dados ao Bitrix24, que será aposentado (dossiê §5).
- Nasceu planejado para o banco do Zapp; acabou no do Finance (dossiê §3).

**Top lacunas para cumprir o papel:**
1. Uma fonte única de cálculo (hoje duplicado) (dossiê §5).
2. Desligar o envio ao Bitrix24 (dossiê §5).
3. Confirmar uso real em produção (dossiê §4).

---

## 5. Pessoas e Gestão

### Departamento Pessoal V3

**Dossiê completo:** [sistemas/Departamento_Pessoal_V3.md](sistemas/Departamento_Pessoal_V3.md)

**Papel (desenho-alvo do dono):** dono de colaboradores e cargos. É a fonte única de pessoas (colaborador, cargo, departamento, centro de custo, local, time) e de tudo o que é trabalhista: admissão, ponto, férias, folha, benefícios, SST (saúde e segurança do trabalho), eSocial e desligamento. Visão V2, Sentinela V2 e Task Gifts V2 devem conversar com ele. Absorveu, no papel, o People Hub V2 e o My Place V2 (dossiê §1).

**O que ele NÃO faz (fronteiras):**
- Não é a contabilidade: calcula a folha, mas o fechamento oficial e as guias são do escritório contábil externo (dossiê §2).
- Não é o financeiro: o Promo Finance V2 recebe o total da folha digitado ou por CSV (dossiê §2; `Promo_Finance_V2/.../FolhaTab.tsx:47-61`).
- Não é o relógio de ponto legal: o registro oficial continua no AtecSoft/Henry; o DP só lê as batidas (dossiê §2).
- Não é login único (SSO) dos outros sistemas: cada sistema tem o próprio login (dossiê §6.2).
- Não é o catálogo comercial de brindes: `/promo-brindes` é só brinde interno (kit de onboarding e premiação) (dossiê §3.1).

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

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Bitrix24 | Departamentos, usuários, cargos | edge function (rotina no servidor) `sincronizar-bitrix` | [PARCIAL] nunca rodou (0 linhas de config e de log) | §3.5-E, §6.1 |
| Entra | Relógio Henry / AtecSoft | Batidas de ponto | coletor Windows → `ingest-ponto-rep` | [PARCIAL] 0 lotes recebidos | §6.1 |
| Entra | Arquivos AFDT/ACJEF/AEJ | Batidas | upload manual (`parse-afdt`) | [PARCIAL] | §6.1 |
| Entra | Candidato | Documentos de admissão | portal público `/contratacao` | [PARCIAL] | §6.1 |
| Entra | BrasilAPI / ViaCEP | CEP e CNPJ | HTTP | [REAL] | §6.1 |
| Entra | Qualquer sistema | Evento genérico | `webhook` com HMAC (assinatura de segurança) | [PARCIAL] sem emissor conhecido | §6.1 |
| Sai | Qualquer sistema assinante | `colaborador.criado` e outros eventos | `disparo-webhooks` | [PARCIAL] 0 assinantes, nada chama a função | §6.2 |
| Sai | Sentinela V2 | Colaborador, cargo, departamento, gestor, admissão/desligamento | leitura direta do banco (view `vw_colaboradores_completo`) feita pelo Sentinela | [PARCIAL] sem agendamento | dossiê Sentinela §6 |
| Sai | Fator X V2 | Colaborador e cargo | rotina de espelho | [PLANEJADO] | §2; `Fator_X_V2/AGENTS.md:122-126` |
| Sai | Promo Finance V2 | Total da folha | — (hoje digitação/CSV) | [PLANEJADO] | §2 |
| Sai | Colaboradores | Mensagens e holerites por WhatsApp | Evolution API direta (`whatsapp-send`, `distribuir-holerites`) | [REAL] 32 mensagens registradas | §3.2, §6.3 |
| Sai | Candidatos / RH | E-mails de admissão, alertas, relatórios | Resend | [PARCIAL] | §6.3 |
| Sai | Governo (eSocial, FGTS, DCTFWeb) e bancos (CNAB, PIX) | Eventos e pagamentos | edge functions | [PARCIAL] simulados | §6.3 |
| Sai | Contabilidade externa | Mensagens; layouts Domínio/Rubi | canal `/contabilidade/canal`; exportação | [PARCIAL] canal / [PLANEJADO] exportação | §2, §6.3 |

**Situação real hoje:**
- Banco de produção (01/12): 1 empresa real, 16 colaboradores, 1 batida, 121 registros de ponto, 4 folhas, 0 holerites. Conclusão do dossiê: no ar, mas sem uso real pela empresa (§1).
- Departamentos (11) e cargos (14) são de demonstração, criados em 27/07; Comercial aparece sob Marketing e nenhum cargo tem departamento (§3.5-B).
- Placar de telas (16/08): 0 completas, 74 parciais, 31 sugeridas, 4 mortas (§3.1). Estado declarado "~80% pronto" (§1).
- 71 edge functions publicadas em 01/12; workflow de publicação vermelho depois disso (deploy NÃO VERIFICADO) (§3.2).
- `main` com 5 alertas de falha abertos (CI, segurança, migrations, inventário, edge functions) (§1).
- MFA quase não ativado: 9 usuários rh/admin, 1 com TOTP (§5).

**Divergências entre o desenho-alvo e o código:**
- O dono quer o DP como fonte única de pessoas, mas o próprio dossiê diz que nenhum sistema o consome; não há SSO, API de leitura nem webhook com assinante (§6.2). Exceção nova: o Sentinela passou a ler o DP em 06/12 (dossiê Sentinela §6).
- Task Gifts (`departments` própria), Sentinela (`employees` própria) e Visão (`registered_persons`) mantêm cadastros paralelos de pessoas (§6.2; dossiê Visão §2).
- O Fator X lê colaboradores de um projeto de RH antigo (`hncgwjbzdajfdztqgefe`), não do DP V3 (dossiê Fator X §6.1).
- WhatsApp sai direto pela Evolution API, sem passar pelo Zapp Web V2 (§3.2; dossiê Zapp §6.4).
- O caminho previsto para importar a estrutura real é o sync do Bitrix24, que será aposentado (§3.5-E).
- Recrutamento duplicado com o Match; premiação sobreposta a Task Gifts e Champions (§7; dossiê Match §8).
- Alertas da folha saem pelo Slack (comunicação interna fora do Zapp) (§3.2).

**Top lacunas para cumprir o papel:**
1. Cadastrar a estrutura real (11 departamentos em 2 polos, cargos do PCS 2026) e os colaboradores reais de Rio Verde e São Paulo (§3.5-A, §8).
2. Criar a porta de saída para os outros sistemas: API de leitura de pessoas (o People Hub tinha uma) ou webhooks com assinantes (§6.2; dossiê People Hub §8).
3. Revogar acessos nos outros sistemas ao desligar alguém: hoje não existe (§4, §8).
4. Ligar o ponto automático do Henry/AtecSoft: 61 de 120 etapas, 0 lotes recebidos (§8).
5. Mandar o WhatsApp pelo Zapp Web V2 em vez da Evolution direta (§6.3).
6. Enviar o total da folha ao Promo Finance V2 sem digitação (§2).
7. Tirar a `main` do vermelho e trocar eSocial, FGTS, CNAB e PIX de simulado para real (§8).

---

### Visão V2

**Dossiê completo:** [sistemas/Visao_V2.md](sistemas/Visao_V2.md)

**Papel (desenho-alvo do dono):** interage com o Departamento Pessoal V3. Pelo código, é a central de videomonitoramento com IA das sedes (câmeras, rosto, placa, EPI, alarmes, gravações), com um módulo "Gestão" que mede presença, jornada e fluxo dos colaboradores pelas câmeras (dossiê §2). **Não é** painel de diretoria com indicadores de todos os sistemas: nenhuma linha de código lê outro sistema (dossiê, aviso inicial).

**O que ele NÃO faz (fronteiras):**
- Não é BI da diretoria: não lê pedidos, vendas, financeiro, compras, estoque nem entregas (§2).
- Não é cadastro de colaboradores: pessoas são digitadas à mão em `/people` (isso é do DP V3) (§2).
- Não emite ponto nem folha: mede presença por câmera, o ponto é do DP V3 (§2).
- Não participa do fluxo pedido → entrega (§7).
- "Metas & KPIs" daqui são de comportamento por câmera, não metas de venda (essas são do Champions) (§2).

**Quem usa:** papéis do app viewer, operator, manager, admin; pelo desenho, dono/diretoria e portaria/segurança. Uso real: 1 perfil e 2 papéis cadastrados (16/08) (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://visao-v2-juca1.vercel.app e https://visao-v2-kappa.vercel.app |
| Repositório | `adm01-debug/Visao_V2` (público) |
| Supabase | `pmzxbffnbenkmzpnbehb` (o antigo `fsisdfdwlbfeadwfqpir` está morto) |
| Departamento dono | "(a preencher)" no servidor; na prática Segurança/Gestão — NÃO VERIFICADO (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Câmeras e frota | Cadastro ONVIF/RTSP com assistente, status, saúde da frota, NVRs, agentes locais | [REAL] cadastro; [PARCIAL] NVRs e agentes (tabelas vazias) |
| Ao vivo | Monitor por câmera, mosaicos, saúde do stream, consumo de banda | [PARCIAL] depende do servidor de vídeo MediaMTX |
| Alertas e eventos | Lista, linha do tempo, reconhecer/resolver, fora de área, noturnos, pânico | [REAL] |
| Regras e alarmes | Regras gatilho → ação, esquemas de alarme, modo teste, agendamentos | [PARCIAL] |
| Gravações | Gravações, playback multicâmera, download do NVR, timelapse | [PARCIAL] 0 mídia armazenada |
| Pessoas e reconhecimento facial | Cadastro com foto, listas (funcionário, visitante...), busca e logs | [REAL] 12 pessoas digitadas no Visão; [PARCIAL] facial ao vivo |
| Placas (leitura automática) | Veículos cadastrados e histórico | [REAL] histórico; [PARCIAL] grava placa aleatória se a IA falha |
| EPI e comportamento | Falta de EPI por zona, comportamento suspeito | [REAL] EPI com dado de demonstração; [PARCIAL] comportamento com mock |
| Gestão de colaboradores por câmera | Jornada por zona, fluxo entre zonas, produtividade, metas comportamentais | [REAL] jornada e fluxo (desde 02/12); [PARCIAL] produtividade sempre vazia e metas com 8 colaboradores fictícios |
| Zonas, mapa de calor, planta baixa | Áreas na imagem, calor, câmeras na planta | [REAL] zonas e planta; [PARCIAL] mapa de calor com pontos aleatórios |
| Relatórios | Relatórios, semanal, analytics | [REAL] relatórios; [PARCIAL] analytics com números sorteados |
| Evidência | Prova selada (cadeia de custódia), atestado de trajetória | [REAL] registro; [PARCIAL] atestado |
| Notificações | Telegram, e-mail, WhatsApp, webhook | [PARCIAL] sem credencial em produção |
| Administração e API | Usuários, operação do banco, manutenção, API pública | [REAL] usuários/operação; [PARCIAL] API pública sem consumidor |
| Público | Landing, página de preços (Free/Pro/Enterprise), docs da API | [PARCIAL] sem pagamento |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Câmeras IP / NVR das sedes | Vídeo RTSP, eventos ONVIF, gravações Dahua | MediaMTX na VPS + edge functions + agente local | [PARCIAL] 0 mídia armazenada | §6 Entradas |
| Entra | Usuário | Pessoas com foto, placas, zonas | digitação nas telas | [REAL] | §6 Entradas |
| Entra | Departamento Pessoal V3 | Colaboradores, cargos, departamentos | — | não existe (grep zero) | §6 Entradas |
| Entra | Champions, Gifts, Finance, Supply, Singu, Zapp, Bitrix24, n8n | Indicadores | — | não existe (grep zero) | §6 Entradas |
| Sai | Gestores | Alertas, relatório de jornada | Telegram | [PARCIAL] sem credencial | §6 Saídas |
| Sai | Gestores | Alertas | E-mail Resend | [PARCIAL] sem credencial | §6 Saídas |
| Sai | Gestores | Alertas | WhatsApp padrão Evolution, direto (não via Zapp) | [PLANEJADO] sem credencial | §6 Saídas |
| Sai | Qualquer sistema | `alert.created` | webhook com HMAC | [PLANEJADO] | §6 Saídas |
| Sai | Central de monitoramento 24h | Alarmes | protocolo SIA/Contact ID | [PLANEJADO] dormente | §6 Saídas |
| Sai | Terceiros | Câmeras, eventos, alertas | API pública v1 | [PARCIAL] documentação aponta para host antigo | §6 Saídas |

**Situação real hoje:**
- Maturidade medida pelo próprio repositório: 20,7% (55 de 266 itens) (§1).
- Até 02/12 um seed reinseria câmeras falsas sem parar: 87.433 câmeras e cerca de 24 mil alertas falsos, limpos na PR #268. Ficaram 19 câmeras e 993 alertas (§3, §3.3).
- 0 de 10 buckets (pastas de arquivos) com objeto: nenhuma gravação real guardada (§8).
- Credenciais de Telegram e Resend ausentes em produção; WhatsApp sem configuração (§8).
- 397 migrations no repositório × 3 registradas no banco (16/08); 31,5% dos arquivos de `src/` inalcançáveis (§8).
- Produto desenhado como SaaS multiempresa com planos pagos, não como sistema interno (§1).

**Divergências entre o desenho-alvo e o código:**
- O dono quer o Visão conversando com o DP V3; o código tem cadastro próprio de pessoas (`registered_persons`, cargo e departamento em texto livre) e nenhuma ligação com o DP, nem plano escrito para isso (§2, §8).
- A pasta "Gestão" do servidor (organograma, processos, metas) foi posta dentro do Visão, mas o produto não trata nada disso (§8).
- Alertas saem por Telegram, e-mail e WhatsApp direto na Evolution, fora do Zapp Web V2 (§6 Saídas).
- Presença e jornada por câmera sobrepõem o ponto do DP V3 e do Sentinela (§2, §7).

**Top lacunas para cumprir o papel:**
1. Decisão do dono: o Visão ganha módulo de gestão com indicadores dos sistemas, ou a pasta Gestão aponta para outro sistema (§8).
2. Receber colaboradores, cargos e departamentos do DP V3 no lugar de `registered_persons` (§8).
3. Pôr as credenciais de produção e mandar alertas pelo Zapp Web V2 (§6, §8).
4. Guardar mídia de verdade (gravações e evidências) (§8).
5. Dar fonte de dados à Produtividade e às Metas & KPIs: a tabela `activity_logs` não existe (§8).
6. Alinhar migrations do repositório com o banco (397 × 3) (§8).

---

### Sentinela V2

**Dossiê completo:** [sistemas/Sentinela_V2.md](sistemas/Sentinela_V2.md)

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
| Pessoas | Funcionários (cadastro próprio), equipes, departamentos, organograma | [REAL] 8 funcionários, 7 equipes; [PARCIAL] departamentos e organograma |
| Agente e coleta | Atividades, capturas de tela, gravação de sessão, visão ao vivo, cópia de arquivos | [PARCIAL] tabelas de coleta vazias; [REAL] transferências (10) |
| Ponto e jornada | Ponto, presença, folhas de horas, escalas, cerca geográfica (geofence) | [REAL] 42 pontos, 30 presenças, 5 cercas; [PARCIAL] demais |
| Violações e alertas | Violação → alerta ao gestor → ciência ou contestação do colaborador | [REAL] 15 violações |
| Regras e dispositivos | Sites/apps/palavras bloqueados, acesso à internet, PCs e celulares pareados | [REAL] 6 dispositivos; [PARCIAL] 0 regras |
| Segurança avançada | DLP (vazamento de dados), UEBA (risco por comportamento), SIEM, MITRE, forense | [PARCIAL] telas sem dado |
| Relatórios e "IA" | Relatórios, agendados, exportação, análises (regras e estatística, sem modelo de IA) | [PARCIAL] |
| Gamificação e projetos | Ranking, pontos, projetos e tarefas | [PARCIAL] pontos = 0 |
| Notificações | Slack, WhatsApp, e-mail, push, webhooks | [REAL] Slack e WhatsApp; [PARCIAL] resto |
| Sincronização de fontes | Espelhos só de leitura de Singu, DP V3 e Promo Gifts | [PARCIAL] tela pronta, sem agendamento |
| Administração e LGPD | Usuários, papéis, políticas de monitoramento, retenção, pedidos do titular, SSO/SCIM | [REAL] usuários e políticas; [PARCIAL] resto |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Agente no PC do colaborador | Atividade, teclas, prints, gravações, DLP, cópia de arquivo | edge functions `agent-collector` e outras | [PARCIAL] | §6 |
| Entra | Celular do colaborador | Posição e atividade | `mobile-collector`, `check-geofence` | [PARCIAL] 0 logs mobile | §3.2, §6 |
| Entra | Departamento Pessoal V3 | Colaborador, cargo, departamento, gestor, admissão/desligamento | leitura direta de banco (`sync-fonte-externa`, view `vw_colaboradores_completo`) | [PARCIAL] sem agendamento; não alimenta `employees` | §6 |
| Entra | Singu V2 | Empresas (cliente/fornecedor/transportadora) e contatos | leitura direta de banco (`sync-fonte-externa`) | [PARCIAL] sem agendamento; secrets NÃO VERIFICADO | §6 |
| Entra | Promo Gifts V4 | Produtos e técnicas de personalização | leitura direta de banco (`sync-fonte-externa`) | [PARCIAL] uso no Sentinela não definido | §6 |
| Entra | Automações internas (Claude/MCP) | Consultas SQL | `mcp-query` | [REAL] | §6 |
| Sai | Gestores | Alertas de violação, resumo semanal | Slack | [REAL] 504 eventos até 11/08 | §6 |
| Sai | Gestores | Alertas de violação | WhatsApp por Meta Cloud API ou Evolution, direto (não via Zapp) | [REAL] 483 mensagens até 11/08 | §6 |
| Sai | Usuários | Reset de senha, novo dispositivo | E-mail Resend | [PARCIAL] | §6 |
| Sai | Celulares | Notificações | Push Firebase | [PARCIAL] | §6 |
| Sai | SIEM / webhooks | Eventos de segurança | `siem-forwarder`, `send-webhook` | [PARCIAL] 0 cadastrados | §6 |
| Sai | Diretoria (V1) | PDF diário por colaborador | n8n + Gemini + Google Drive + bot do Bitrix24 | [REAL em fev/2026]; hoje NÃO VERIFICADO | §6, §9 |

**Situação real hoje:**
- Sistema dormente: última escrita de negócio em 11/08/2026, 2 usuários, 8 funcionários, 52% das tabelas vazias (§8). Uso atual NÃO VERIFICADO.
- 79 rotas, 57 edge functions, 207 tabelas no código, 6 rotinas agendadas ativas (25/11) (§1, §3.3).
- A sincronização com DP, Singu e Gifts entrou no código em 06/12 (#546), mas não tem agendamento; se a migration foi aplicada em produção: NÃO VERIFICADO (§8).
- Dashboard com números fixos no código (§3.1, §8).
- Repositório público com segredos ainda no histórico git (§8).

**Divergências entre o desenho-alvo e o código:**
- Segundo cadastro de funcionários (`employees`, cargo e departamento em texto livre) ao lado do espelho do DP, sem ligação entre os dois (§8).
- Segundo ponto/jornada (ponto, presença, escalas, geofence) que também existe no DP V3 (§2, §8).
- WhatsApp por Meta Cloud ou Evolution direto, e alertas internos por Slack, fora do Zapp Web V2 (§6).
- Na V1 a entrega aos gestores passava pelo bot do Bitrix24, que será aposentado (§9).
- Espelha produtos do Promo Gifts sem uso definido (§6).

**Top lacunas para cumprir o papel:**
1. Agendar a sincronização e ligar `employees` ao espelho do DP V3 (ou substituir) (§8).
2. Decidir quem é dono do ponto: DP V3 ou Sentinela (§8).
3. Ao desligar no DP, desativar o agente e o funcionário automaticamente (hoje nada faz isso) (§7).
4. Mandar alertas pelo Zapp Web V2 (§6).
5. Base legal LGPD para monitorar teclas e tela: decisão do dono (§8).
6. Definir o departamento dono (§8).

---

### Task Gifts V2

**Dossiê completo:** [sistemas/Task_Gifts_V2.md](sistemas/Task_Gifts_V2.md)

**Papel (desenho-alvo do dono):** interage com o Departamento Pessoal V3. No código, é uma plataforma de gamificação e engajamento dos colaboradores: XP, moedas, jogos, loja de prêmios, trilhas de aprendizagem, metas, PDI, clima e campanhas de incentivo (dossiê §2). Apesar do nome, **não** é gerenciador de tarefas operacionais (§2).

**O que ele NÃO faz (fronteiras):**
- Não recebe tarefas de nenhum sistema: as portas de entrada foram apagadas no PR #54 (13/11) (§2).
- Não é dono de metas, ranking e comissão de vendedores: isso é do Champions (decisão D24) (§2).
- Não é cadastro mestre de pessoas (é o DP V3), mas mantém cadastro próprio (§2).
- Não é ponto oficial: o "Ponto" daqui dá XP por pontualidade (§2).
- Não paga nem compra prêmios: o resgate termina em "entregue" marcado à mão (§2).
- Não fala com cliente (§2).

**Quem usa:** todo colaborador (employee), gestor de área (manager), administrador (admin). Uso real: ninguém em operação (§1).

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
| Meu progresso | Painel com XP, nível, moedas, missões do dia, conquistas, estatísticas | [REAL] |
| Objetivos | Metas/OKR, check-ins 1:1, PDI, mentoria | [REAL] |
| Ponto gamificado | Check-in/check-out com XP por pontualidade | [REAL] (não é ponto legal) |
| Aprendizado | Trilhas com módulos e certificado, quiz diário e relâmpago | [REAL]; [PARCIAL] recursos de IA |
| Jogos e economia | Ligas, duelos, roleta, raspadinha, álbum, bingo, leilão, previsões, chefão, guerra de departamentos | [REAL] |
| Loja de prêmios | Resgate em moedas com aprovação dupla quando o risco é alto | [REAL] (1 resgate) |
| Campanhas de vendas | Meta em R$ por vendedor/equipe, resultado por planilha, ranking | [REAL] manual (5 campanhas) |
| Comunicação e clima | Feed, kudos, anúncios, feedback 360, pesquisas, clima, NR-1, planos de ação | [REAL]; [PARCIAL] diagnóstico (exige 5 respondentes) |
| Gestão e análise | Painel do gestor, criador de missões, relatórios, BI, painel executivo | [REAL] painel e missões; [PARCIAL] relatórios/BI/executivo com métrica fictícia |
| Motor de tarefas | Cargo → modelos de tarefa → tarefa pontuada com penalidade por atraso | [PARCIAL] 0 tarefas, sem tela e sem gerador |
| Integrações | Chaves de API e webhooks de saída | [PARCIAL] chaves sem API; webhooks sem emissor |
| Administração e SRE | 22 abas de admin, permissões, auditoria, runbooks, orçamento de erro, postmortems | [REAL] |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Bitrix24 | Eventos de tarefa para dar XP | `bitrix24-webhook` | removido no PR #54 (só restam 3 tabelas vazias) | §6.1 |
| Entra | Qualquer sistema (Champions, Gifts, Design, Finance, n8n) | Tarefas, XP, moedas | `external-api` | [QUEBRADA] porta apagada; tela de chaves e funções do banco continuam sem receptor | §6.1 |
| Entra | Planilha de vendas (export humano, provavelmente Champions/Bitrix) | Resultado por vendedor | upload manual CSV/XLSX | [REAL] manual | §3.4, §6.1 |
| Entra | Departamento Pessoal V3 | Colaboradores, cargos, departamentos | — | não existe (cadastro próprio) | §6.1 |
| Sai | Qualquer sistema assinante | `task.completed`, `user.level_up` e outros | `webhook-dispatcher` | [PARCIAL] nada dispara; 0 assinantes | §6.2 |
| Sai | Champions, Finance, DP, Supply | Pontos, prêmios, remuneração variável | — | não existe | §6.2 |
| Sai | Colaborador | Notificação no app, push, e-mail de novo aparelho | in-app, Web Push, Resend | [REAL] in-app; [PARCIAL] push (0 aparelhos) e e-mail | §6.2 |
| Sai | Admin/TI | Alertas de segurança | Slack (opcional) | [PARCIAL] | §6.2 |

**Situação real hoje:**
- Banco: cerca de 8 perfis, 4 departamentos, 0 membros de equipe, 0 tarefas, 1 resgate, 5 campanhas, 0 aparelhos com push (§1).
- Auditoria de 08/2026: "nenhum usuário final jamais usou o sistema" (§1).
- Tamanho: 88 rotas, 22 edge functions, 240 tabelas, 35 rotinas agendadas (§1).
- Plano pós-Bitrix classificou o repositório como "template genérico de gamificação" e reduziu o TG-01 a "não usar"; continuidade é decisão aberta do dono (§2, §8).
- Incidente aberto de credencial exposta (`migrate-helper`); correção sem deploy (§8).

**Divergências entre o desenho-alvo e o código:**
- Cadastro próprio de pessoas, departamentos e cargos; não lê o DP V3 e aceita auto-cadastro aberto (§5, §6.1).
- Campanhas de vendas com meta em R$ e ranking de vendedor sobrepõem o Champions (decisão D24) (§8).
- PDI, 9-box, 360, clima, eNPS, check-in e ponto competem com o DP V3 (§8).
- Trilhas e certificados sobrepõem o Multiplixe V2 (LMS) (§8).
- Restos do Bitrix no banco e no código (tabelas `bitrix24_*`, `createBitrixTaskScore`) (§8).

**Top lacunas para cumprir o papel:**
1. Decisão do dono: continuar ou aposentar o Task Gifts (TG-01) (§8).
2. Se continuar: receber colaboradores, cargos e departamentos do DP V3 e fechar o auto-cadastro (§8).
3. Dar uma fonte de tarefas e uma tela de tarefas ao colaborador (hoje 0 tarefas) (§8).
4. Tirar as campanhas de vendas daqui ou ligá-las ao Champions (§8).
5. Ligar a loja a Compras/Financeiro para o prêmio não ser comprado por fora (§8).
6. Corrigir painéis com métrica fictícia (§8).

---

### Match (ATS de recrutamento)

**Dossiê completo:** [sistemas/Match.md](sistemas/Match.md)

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
| Carreiras e candidatura | Vagas públicas, candidatura em um clique, portal do candidato | [REAL] (§3.1, §3.2) |
| Vagas e funil | Criar e aprovar vagas; kanban de 12 etapas; ranking | [REAL] (§3.4) |
| Triagem por IA | Leitura de currículo, nota de aderência, scorecard | [REAL] (IA via Lovable) (§3.6) |
| Provas e avaliações | Provas técnicas, 14 testes comportamentais, "Deu Match" | [REAL] (§3.4) |
| Entrevistas e comunicação | Agenda com lembretes; e-mail e WhatsApp | [REAL]; Google/Outlook [PARCIAL] (§3.4) |
| Proposta | Link de aceite e assinatura | [REAL] no código (§3.4) |
| Automações | Gatilhos → ações | [PARCIAL] (§3.4) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Candidato / extensão do recrutador | Candidatura, currículo, perfis caçados | `public-apply`, `hunter-sync` | [REAL] no código | §6 |
| Sai | Candidato | WhatsApp | **Evolution API própria do Match** | [REAL] | §6 |
| Sai | Candidato | E-mail | Resend | [REAL] | §6 |
| Sai | Departamento Pessoal V3 | Candidato contratado | — | Não existe | §6 |

**Situação real hoje:** PRs até 29/11/2026 (#107–#116). A saída do Lovable está incompleta: as chaves `EVOLUTION_API_KEY` e `RESEND_API_KEY` são placeholders, e a `migrate-helper` expôs uma chave (removida na PR #115; se a chave foi trocada: NÃO VERIFICADO) (§1, §8.4).

**Divergências entre o desenho-alvo e o código:** dois sistemas de recrutamento em bancos diferentes (Match e DP V3 `/recrutamento`). O WhatsApp usa uma instância própria da Evolution, fora do Zapp Web V2. A IA vem do Lovable, não do Fator X (§2, §8.1, §8.9).

**Top lacunas para cumprir o papel:**
1. Decisão do dono: Match é o ATS e o DP só recebe o contratado, ou o DP absorve o recrutamento (§8.1).
2. Se o Match ficar: passagem "contratado → nova admissão no DP V3" (§8.2).
3. WhatsApp via Zapp Web V2 (§8.9).
4. Concluir a saída do Lovable (banco, chaves, provedor de IA) (§8.4).

---

### Multiplixe V2

**Dossiê completo:** [sistemas/Multiplixe_V2.md](sistemas/Multiplixe_V2.md)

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
| Cursos, aulas e trilhas | Catálogo, player de aula com XP, trilhas com certificado (§3) | [REAL] |
| Playbooks de vendas | Playbooks com comentários e resumo por IA (§3) | [REAL] |
| Onboarding de vendas | Fluxos configuráveis para novo vendedor (§3) | [REAL] |
| Avaliações | Avaliações de habilidade, quizzes, flashcards; certificado com nota ≥ 90% (§3, §4) | [REAL] |
| Gamificação | XP, ligas, ranking, loja de recompensas com moedas (§3) | [REAL] (prêmio físico NÃO VERIFICADO) |
| Mentoria | Pedidos de mentoria (§3) | [REAL] código |
| Administração e segurança | Conteúdo, usuários, MFA, bloqueio de IP, alertas (§3) | [REAL] |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Webhooks genéricos / Slack | `curso.concluido`, `certificado.emitido`, `conquista.desbloqueada`, `ranking.semanal` | `webhook-dispatch` | [REAL] código (destinos NÃO VERIFICADOS) | §4, §6 |
| Entra | Departamento Pessoal V3 | Lista de usuários | — | [PLANEJADO] (D36/DP-08) | §8 |
| — | Champions, Singu, Zapp, DP V3 | — | — | nenhuma integração (busca sem resultado) | §6 |

**Situação real hoje:**
- Porte: 100 migrations, 13 edge functions, ~75 tabelas, 320+ testes (§1).
- Uso real (alunos, cursos concluídos): não informado no dossiê.
- A lista de usuários não vem do DP V3; o cadastro aceita só o domínio da empresa (§4, §7).

**Divergências entre o desenho-alvo e o código:**
- Três candidatos ao papel de treinamento: Multiplixe, People Hub V2 e DP V3 (o plano diz "DP V3 cobre") (§8; `claude-planos-14-Segunda_onda.md:171`).
- A ideia original no servidor (gestão de pessoas com prêmios e viagens por meta, vendida a outras empresas) não é o que o código faz (§8).

**Top lacunas para cumprir o papel:**
1. Decidir quem é dono de treinamento: Multiplixe, People Hub V2 ou DP V3 (§8).
2. Receber os usuários do DP V3 (D36/DP-08) (§8).
3. Registro de treinamento assinado (AU-11) (§8).
4. Conferir se a chave `service_role` precisa ser trocada (antigo `migrate-helper`; NÃO VERIFICADO) (§8).

---

## 6. Sites para clientes

### Promo Brindes V1

**Dossiê completo:** [sistemas/Promo_Brindes_V1.md](sistemas/Promo_Brindes_V1.md)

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
| Vitrine (home, catálogo, coleções, produto, ideias, datas comemorativas) | Busca, filtros, comparação, ficha com quantidade mínima | [REAL] (§3.1) |
| Montar kit | N kits × itens, entra na seleção como grupo | [REAL] (§3.1) |
| Seleção + briefing (`/orcamento`) | Envia o pedido de orçamento com protocolo, anexos e consentimento LGPD | [REAL] (§3.1) |
| Seleção compartilhada | Link revogável e com prazo | [REAL] (§3.1) |
| Contato | Formulário de contato | [REAL] (§3.1) |
| Área do Cliente (`/minha-conta`) | Login, meus orçamentos, proposta em PDF, pedir ajuste, direitos LGPD | [REAL] (§3.1) |
| Back-office comercial (`/admin/orcamentos`, `/admin/contatos`) | Fila por estágio, publicar proposta, responder ajuste, reprocessar avisos | [REAL] (§3.1) |
| Avisos | E-mail ao cliente e ao comercial; cópia por WhatsApp | E-mail [REAL]; WhatsApp [PARCIAL], desligado (§6) |
| SEO, sitemap, retenção | Páginas com metadados; apaga dados após 24 meses | [REAL] (§3.2) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Catálogo (nome, SKU, imagens, cores, mínimo); sem preço | Leitura direta de banco (views públicas, chave publishable); contrato vigiado todo dia | [REAL] | §6 Entradas |
| Entra | Visitante | Orçamento, contato, anexos | Funções serverless `api/*` | [REAL] | §6 Entradas |
| Sai | Time comercial | Alerta de novo orçamento, contato ou ajuste | E-mail (Resend) para `adm01@promobrindes.com.br`; webhook previsto, não configurado | [REAL] por e-mail | §6 Saídas |
| Sai | Cliente | Confirmação com protocolo | E-mail (Resend) | [REAL] | §6 Saídas |
| Sai | Cliente | Cópia por WhatsApp | WhatsApp Cloud API da Meta | [PARCIAL]: sem credencial em produção | §6 Saídas |
| Sai | Champions, Singu, Gifts, Zapp, Bitrix24 | Lead / orçamento | — | Não existe | §6 Saídas |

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
- O LEIA-ME do servidor ainda aponta para a versão WordPress/Porto, que está vazia (§8).

**Top lacunas para cumprir o papel:**
1. Ponte lead → Singu (empresa e contato) e → Champions (oportunidade). O webhook comercial é o ponto previsto (§8).
2. Status do Champions voltando para a Área do Cliente (§8).
3. Proposta gerada no Promo Gifts V4 em vez de PDF publicado à mão (§7).
4. WhatsApp pelo Zapp Web V2 (§8).
5. Domínio comercial definitivo (§8).
6. Ganho ou perdido, com motivo (§8).

---

### Brindes Sicoob V2

**Dossiê completo:** [sistemas/Brindes_Sicoob_V2.md](sistemas/Brindes_Sicoob_V2.md)

**Papel (desenho-alvo do dono):** site que os clientes acessam, aqui as cooperativas do Sistema Sicoob. O gerente do PA (posto de atendimento) escolhe os brindes, o gestor de compras consolida e o pedido segue para o vendedor da Promo (dossiê §2). Hoje o código vai muito além de site: faz orçamento, pedido, aprovação, arte, financeiro, NF e envio (dossiê §2, §3).

**O que ele NÃO faz (fronteiras):**
- Não é dono do catálogo nem do preço: só lê do Promo Gifts V4 e é proibido por código de escrever lá (§2).
- Não é dono do cadastro de empresas e contatos: busca no Singu V2 (§2).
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
| Catálogo e produto | Busca, filtros, coleções, favoritos, comparação, estoque, aviso de preço vencido (dados do Gifts) | [REAL] (§3.1) |
| Ferramentas de venda herdadas do Gifts | Simulador de preço, kits, mockup por IA, Magic Up, assistente "Flow", voz | [REAL] (§3.2) |
| Orçamentos do vendedor | Montar com empresa do Singu, recálculo no servidor, PDF, "Enviar ao cliente", follow-up, recompra | [REAL] no código, 0 orçamentos em 30/11 (§3.3) |
| Alçada de desconto | Pedir aprovação de desconto acima do limite | [PARCIAL]: desligada para 100% dos vendedores (§3.3) |
| Aprovação pelo cliente | Cliente aprova ou recusa e assina pelo link público | [REAL] (§3.4) |
| Pedidos Sicoob | Converter orçamento em pedido, pedir aprovação, aprovar, rejeitar, escalar à diretoria | [REAL], 14 pedidos de teste (§3.5) |
| Verba do PA e alçadas | Verba mensal do PA (planejado, reservado, comprometido, consumido) e delegação | [REAL], com defeito de fuso horário (§3.6) |
| Consolidação | Gestor Singular junta pedidos de vários PAs num lote para o vendedor | [REAL] (§3.6) |
| Arte do pedido | Versões de arte e aprovação pelo aprovador Sicoob | [REAL] (§3.5) |
| Financeiro, NF e envio do pedido | Parcelas, NF anexada e rastreio, tudo digitado à mão | [REAL] manual, sem banco, Sefaz ou transportadora (§3.5) |
| Estrutura Sicoob | Centrais, cooperativas, singulares, PAs, centros de custo, convites | [REAL] (§3.6) |
| Pedido "legado" (`/pedidos`) | Segunda máquina de pedido, herdada do Gifts | [PARCIAL]: 0 linhas, mas a rota está ativa (§3.10, §8.2) |
| Avisos | E-mail (Resend) e Slack; canal WhatsApp na preferência | E-mail/Slack [REAL]; WhatsApp [PARCIAL] (§6) |
| Admin, dev, QA e segurança | Usuários, papéis, conexões, RLS, telemetria | [REAL] (§3.7) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Produtos, variações, estoque, gravação, preço | Edge `external-db-bridge` (só leitura, cache de 10 min) | [REAL] | §6 Entradas |
| Entra | Singu V2 | Empresas e contatos do cliente | Edge `crm-db-bridge` | [REAL] leitura; escrita NÃO VERIFICADO | §6 Entradas |
| Entra | CNPJa | Dados de CNPJ | Edge `cnpj-lookup` | [REAL] | §6 Entradas |
| Entra | Cliente (navegador) | Aprovação assinada | Edge `quote-approval` | [REAL] | §6 Entradas |
| Sai | Cliente e usuários | Proposta, aprovação, mudança de status do pedido | E-mail via Resend | [REAL] (chave em produção: NÃO VERIFICADO) | §6 Saídas |
| Sai | Aprovadores | Avisos de aprovação | Fila → e-mail (Resend) ou Slack | [REAL] | §6 Saídas |
| Sai | Usuário | Aviso por WhatsApp | Fila de notificação | [PARCIAL]: sem envio real | §6 Saídas |
| Sai | Bitrix24 (via n8n) | Orçamento como negócio | `sync-quote-bitrix` | Desligado em 28/11/2026 | §6 Saídas |
| Sai | Champions, Supply, Design, Finance, Fast, Estoki, logística | Pedido | — | **Não existe** (nem no plano de 100 etapas) | §6 Saídas |

**Situação real hoje:**
- Em construção, sem operação real. Em 30/11: `quotes` 0, `orders` 0, `sicoob_orders` 14 (teste), `profiles` 14, cerca de 10 usuários (§1).
- 146 rotas, 110 pastas de edge, 656 migrations, 244 tabelas, todas com RLS (§1, §3.8, §5).
- A Vercel publica a `main` sem esperar o CI. Não há homologação Supabase, o E2E autenticado não roda, 64 edges foram publicadas fora da lista de deploy (02/12) e o Sentry está desligado (§1, §8.7).
- Plano de 100 etapas: "as 1.000 subetapas permanecem pendentes" (§8.6).
- Defeitos conhecidos: alçada de desconto desligada, desconto em R$ que fura a alçada, PDF com total diferente do gravado, fuso UTC na verba e na validade, SLA de 48 h sem feriados (§8.4).

**Divergências entre o desenho-alvo e o código:**
- O portal tem **pedido próprio** (`sicoob_orders`) e não fala com o Champions, que é o dono do pedido (§2, §8.1).
- O orçamento usa um motor copiado do Promo Gifts, sem sincronia: o orçamento Sicoob não aparece no Gifts nem no Champions (§8.3).
- Arte, parcelas, NF e envio estão duplicados dentro do portal, em vez de passarem por Design, Finance e logística (§7, §8.1).
- Há duas máquinas de pedido no mesmo app (`orders` e `sicoob_orders`) (§8.2).
- A IA passa pelo Lovable AI Gateway (17 funções), não pelo Fator X (§6 Externas).
- Restos do Bitrix: edges, tabelas `bitrix_*` e um mapa fixo de e-mail → ID do vendedor no Bitrix (§8.5).

**Top lacunas para cumprir o papel:**
1. Ponte pedido Sicoob → Promo Champions, com o status voltando ao portal (§8.1).
2. Orçamento gerado ou espelhado no Promo Gifts V4 (§8.3).
3. Arte para o Promo Design, cobrança e NF para o Promo Finance, envio para a logística (§7).
4. Corrigir as regras com defeito: alçada, PDF e fuso (§8.4).
5. Terminar o desligamento do Bitrix (passos 2–11 dependem do dono) (§8.5).
6. Homologação, E2E e Sentry antes do piloto com compras reais (§8.6, §8.7).
7. Aviso por WhatsApp via Zapp Web V2 (§8.8).

---

### Promo Brindes Premium V1

**Dossiê completo:** [sistemas/Promo_Brindes_Premium_V1.md](sistemas/Promo_Brindes_Premium_V1.md)

**Papel (desenho-alvo do dono):** um dos sites que os clientes acessam: vitrine curada de presentes corporativos de alto padrão, com 8 produtos. Hoje é uma **prévia técnica** privada (sem indexação em buscadores) e não coleta leads (§1, §2).

**O que ele NÃO faz (fronteiras):**
- Não mostra preço ou estoque, não cria pedido, não tem conta de cliente e não envia e-mail nem WhatsApp (§2).
- Não escreve no Promo Gifts V4: só lê (§2).

**Quem usa:** ninguém em produção comercial. Dono previsto: "Coordenação Comercial Premium", sem nomes definidos. O console `/operacoes` usa um token compartilhado (§1, §5).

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
| Vitrine, coleções e produto | Home editorial, 6 coleções, busca e filtros, ficha do produto | [REAL] (§3) |
| Briefing | Seleção + briefing; o arquivo só é baixado no navegador | [PARCIAL] (§3) |
| Console `/operacoes` | Catálogo, publicação, leads, limites | [REAL] atrás de flag (§3) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | 9 campos de `v_products_public` | Script de sincronização (leitura) | [REAL] | §6 |
| Sai | "Receptor comercial" (CRM não escolhido) | Briefing | Webhook HTTPS assinado | [PLANEJADO]: URL e segredo ausentes em produção | §6 |
| Sai | Promo Gifts V4 | Oportunidade → proposta | — | [PLANEJADO] | §6 |

**Situação real hoje:** lançamento comercial adiado (decisão de 23/09/2026). Plano de 200 etapas: 116 comprovadas, 41 parciais, 43 sem entrega. Último commit em 30/11/2026 (§1, §2, §8).

**Divergências entre o desenho-alvo e o código:** é um segundo site para o mesmo papel do Promo Brindes V1. Se for ligado, cria outra caixa de entrada de leads, também sem Champions e sem Singu. O repo tem 32 recomendações de aproveitar o V1 (§8).

**Top lacunas para cumprir o papel:**
1. Decisão do dono: fundir com o V1, encerrar ou manter como linha premium (NÃO VERIFICADO no acervo) (§8).
2. Receptor do briefing ligado ao Singu e ao Champions (§6).
3. Pendências bloqueadas: controlador LGPD, licença das imagens, aprovação dos 8 produtos, piloto (§8).

---

## 7. Plataforma e IA

### Fator X V2

**Dossiê completo:** [sistemas/Fator_X_V2.md](sistemas/Fator_X_V2.md)

**Papel (desenho-alvo do dono):** é onde o agente de IA de cada sistema é criado, gerenciado e treinado. No código chama-se "Nexus Agents Studio": uma fábrica de agentes (montar, testar, publicar, medir custo e qualidade) (dossiê §0.1, §2). A única área de que ele é dono: agentes, prompts, memória e custos de IA (dossiê §8.3).

**O que ele NÃO faz (fronteiras):**
- Não é dono de cliente, fornecedor nem transportadora. Quem faz é o Singu V2 (dossiê §2, `regras-dominio.md`).
- Não é dono de colaborador nem de cargo. Quem faz é o Departamento Pessoal V3 (dossiê §2).
- Não é dono de produto nem de gravação. Quem faz é o Promo Gifts V4 (dossiê §2).
- Não é dono de orçamento, pedido nem comissão (Promo Champions V2.1), da conversa com o cliente (Zapp Web V2) nem de mockup e OS (Promo Design) (dossiê §2).
- Pelas regras do próprio repo, ele nunca cria tabela de cadastro: só espelha (dossiê §2, "Nunca").

**Quem usa:** hoje o dono e agentes de engenharia (2 usuários medidos em 08/2026). Previsto: todos os departamentos. Papéis: `workspace_admin`, `agent_editor`, `operator`, `auditor`, `agent_viewer`. O RBAC (controle de acesso por papel) só vale na tela (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://fator-x-v2.vercel.app (`nexus.promobrindes.com.br` aparece no código; se está no ar: NÃO VERIFICADO) (dossiê §1) |
| Repositório | `adm01-debug/Fator_X_V2`, **público** (dossiê §1) |
| Supabase | `qdlnzopxrlsoljcrcmzv` (dossiê §1) |
| Departamento dono | Não definido ("a preencher"); na prática TI/Diretoria (dossiê §1) |

**Funcionalidades por módulo:** (nenhuma tem prova de uso real; "[REAL]" aqui quer dizer "código ligado", dossiê, aviso inicial)
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Agentes (`/agents`, `/builder/:id`, versões, traces, `/chat`) | Criar, configurar em 15 abas, versionar, testar e conversar com o agente | [REAL] (`/agents/new` e detalhe [PARCIAL]) (§3.4) |
| Ciclo de publicação | Agente passa de rascunho → teste → homologação → produção → aposentado | [REAL] (§4) |
| Workflows e orquestração (`/workflows`, `/automation`, `/orchestration`, `/routing`) | Encadear agentes, automações e escolher qual agente atende cada canal | [PARCIAL] (§3.4) |
| Super Cérebro, memória e RAG (`/brain`, `/memory`, `/knowledge*`) | Memória da empresa (fatos, entidades, busca em documentos) para os agentes | [REAL] / [PARCIAL] (§3.4) |
| Oráculo (`/oracle`) | Várias IAs deliberam sobre uma pergunta | [REAL] (§3.4) |
| Avaliação e testes (`/agent-evals`, `/arena`, experimentos) | Medir a qualidade dos agentes | [REAL]; `/prompts/experiments` grava dado inventado [PARCIAL] (§3.4, §8.1) |
| Custos de IA (`/billing`, `/budgets`, `/llm-cost-by-caller`) | Gasto por agente e por quem chama | [REAL] (§3.4) |
| DataHub (`/datahub`, 10 abas) | Visor ao vivo de 4 bancos de outros sistemas; também edita, cria e exclui registros neles | [PARCIAL]: 5 abas chamam ações que não existem (erro 400) (§3.2) |
| CRM próprio (`/crm`) | Negócios, contatos, empresas, ICP e cadências espelhados do Bitrix24 | [PARCIAL]: alimentação quebrada (§3.3) |
| Canais (WhatsApp Meta/Twilio, OpenClaw, Slack, widget de site) | Agente recebe e responde mensagens | [PARCIAL] (§6.1, §6.2) |
| Mockup de produto (edge `product-mockup`) | Aplica logo em foto de produto | [PARCIAL]: sem tela (§3.5) |
| Voz, visão, navegador, computer use | Agentes de voz e automação de tela | misto: `/voice-agents` [REAL], `/voice` e `/vision` [PLANEJADO] (§3.4) |
| Observabilidade, segurança, LGPD, administração | Monitorar, auditar, controlar acesso | [REAL] / [PARCIAL] (§3.4) |
| 32 modelos de agente por squad | Closer, Cotador, Compras, Logística, Financeiro, RH etc. | [PLANEJADO]: carregados por migration em 01/12; se a migration foi aplicada: NÃO VERIFICADO (§0.9, §8.1) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Singu V2 | Empresas (clientes, fornecedores, transportadoras), contatos | Leitura direta de banco (edge `datahub-query`, chave anon) | [PARCIAL] (variáveis em produção: NÃO VERIFICADO) | §6.1 |
| Entra | Promo Gifts V4 | Produtos, variantes, gravação, preço de gravação | Leitura direta de banco | [PARCIAL] | §6.1 |
| Entra | RH antigo `hncgwjbzdajfdztqgefe` (não é o DP V3) | Colaboradores, cargos, ponto | Leitura direta de banco | [QUEBRADA]: aponta para banco errado | §0.4, §6.1 |
| Entra | Departamento Pessoal V3 | Colaborador e cargo | Nenhum | [PLANEJADO] | §6.1 |
| Entra | WhatsApp antigo `rhqfnvvjdwvnulxybmrk` | Contatos e mensagens | Leitura direta de banco legado | [PARCIAL] (não é o banco do Zapp) | §6.1 |
| Entra | Bitrix24 | Negócios, contatos, empresas, leads | Webhook + REST + OAuth | [QUEBRADA] (dossiê: OAuth com 4 falhas, "morto na prática") | §6.1 |
| Entra | Sales Machine V1 | Pedido para rodar agente, teste rápido, consulta ao Cérebro | Chamada REST às edges | [PARCIAL] (config. em produção: NÃO VERIFICADO) | §6.1 |
| Sai | Singu V2 e Promo Gifts V4 | Edição, criação e exclusão de registros | Edge `datahub-query` | [PARCIAL]: contraria a regra "só espelha" | §6.2 |
| Sai | Sales Machine V1 | Texto gerado pelo agente | Resposta HTTP | [PARCIAL] | §6.2 |
| Sai | Cliente por WhatsApp | Respostas automáticas | `whatsapp-outbound`, `whatsapp-router` | [PARCIAL] | §6.2 |
| Sai | Bitrix24 | Criar negócio, contato, tarefa | `bitrix24-api` | [PARCIAL] | §6.2 |
| Sai | Clientes de IA externos (MCP) | Dados do DataHub | `datahub-mcp-server` | [QUEBRADA]: lê o próprio banco, onde essas tabelas não existem | §3.2, §6.2 |
| Sai | Champions, Supply, Loggi, Finance, DP, Lux, Design, Zapp | — | — | Nenhuma integração (0 referências no código deles) | §6.2 |

**Situação real hoje:**
- Em 16/08/2026: 210 de 215 tabelas vazias e 2 usuários. Em 02/12/2026: 25 tabelas com linhas e 26 rotinas agendadas ativas (dossiê aviso inicial; `ESTADO-ATUAL.md` §2.2, §4).
- Nenhuma funcionalidade de negócio tem prova de uso em produção (dossiê aviso inicial).
- Deploy: merge na `main` publica o site na Vercel (6 deploys `READY` em 02/12); as 88 edges (rotinas no servidor) sobem por workflow (§1).
- Único sistema que chama o Fator X: Sales Machine V1 (§0.7).
- Dos 32 agentes do plano, nenhum está em produção; o piloto Closer + Cotador não começou (§8.1).
- O repositório é público e seu histórico já teve chave de serviço (§8.1).

**Divergências entre o desenho-alvo e o código:**
- O DataHub **escreve direto** nos bancos do Singu e do Promo Gifts (editar, criar, excluir) sem conferir o papel de quem edita (§0.3, §3.2).
- Colaborador vem de um projeto de RH antigo, não do DP V3 (§0.4).
- Há um CRM próprio (`crm_companies`, `crm_contacts`, `crm_deals`, cadências) copiado do Bitrix24. Ele concorre com Singu, Champions e Sales Machine, e depende do Bitrix24, que será aposentado (§0.6, §8.2).
- O WhatsApp é próprio (Meta/Twilio e autorresposta OpenClaw), fora do Zapp Web V2. O DataHub lê um banco de WhatsApp legado (§8.2).
- Não há espelho de Singu, Gifts nem DP: as abas "Sync" e "Identity" dão erro 400 (§0.5).
- Os demais sistemas não usam agentes do Fator X: cada um chama a própria IA (ex.: Lovable AI no Brindes Sicoob e no Match) (§0.7; dossiês Brindes Sicoob §6 e Match §3.6).

**Top lacunas para cumprir o papel:**
1. Criar o meio para cada sistema usar os agentes do Fator X (hoje só o Sales Machine usa) (§0.7).
2. Tirar do DataHub a escrita em Singu e Gifts, ou pelo menos exigir papel na edge (§3.2).
3. Apontar colaborador e cargo para o DP V3 (§6.1).
4. Implementar o espelho por rotina (Singu, DP, Gifts) e as ações que faltam, ou remover as abas que dão erro (§8.1).
5. Desligar o CRM espelhado do Bitrix e as cadências duplicadas com o Sales Machine (§8.2).
6. Fazer o WhatsApp dos agentes passar pelo Zapp Web V2 (§8.2).
7. Pôr em produção o piloto Closer + Cotador (§8.1).

---

### Cérebro

**Dossiê completo:** [sistemas/Cerebro.md](sistemas/Cerebro.md)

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

**Funcionalidades / gerações:** (1) Qdrant "promobrindes_brain", ~18.700 trechos: se ainda está no ar, NÃO VERIFICADO. (2) Vault Obsidian + MCP com 16 ferramentas + site Quartz: [REAL]. (3) "Cérebro" como apelido do modelo do Hermes (§1).

**Entradas e saídas:** Qdrant Cloud [PARCIAL/legado]; GitHub + Cloudflare Vectorize [REAL]; nenhuma integração com sistemas de negócio (§3).

**Situação real hoje:** repositório ativo até 26/09/2026; endpoint MCP público com chave opcional (§1, §3).

**Divergências / lacunas:** pode servir de **fonte** para o manual (glossário de IDs, decisões) (§4). Decidir se ele continua ou se o Acervo-IA o substitui (§2).

---

## 8. Descontinuados ou fora do fluxo

### Sales Machine V1

**Dossiê completo:** [sistemas/Sales_Machine_V1.md](sistemas/Sales_Machine_V1.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): motor de prospecção ativa com IA. Decide quando, por qual canal e com que mensagem contatar cada decisor (cadência 1:1 e envio em massa), com consentimento (LGPD) e limites diários. Pela decisão D21 (26/11), o motor é levado para dentro do Promo Champions e o envio passa a ser só pelo Zapp Web V2; como app separado, está em fim de vida (§2).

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
| Campanhas 1:1 e aprovações | Cadência por preset, canais, fila de mensagens da IA para aprovar (§3.1) | [REAL] código |
| Worker da cadência (`tick-cadence`) | Avança cada alvo: consentimento → IA → aprovação → envio (§3.2) | [PARCIAL] (sem cron agendado) |
| Jornadas, audiências e envio em massa | Editor de jornadas, audiências por regra, campanhas de marketing (§3.1, §3.2) | [REAL] código |
| Formulários de captura | Formulário público com confirmação dupla (double opt-in) (§3.1) | [REAL] código |
| Compliance e consentimento | Termos proibidos por nicho, opt-out por "pare", descadastro em 1 clique (§3.1, §3.2) | [REAL] código |
| Entregabilidade e orçamento por canal | Saúde dos remetentes, limite diário, custo por canal (§3.1) | [REAL] código |
| Empresas e contatos | Só mapa de ids; dados lidos no Lux/Singu (§3.1, §3.3) | [PARCIAL] |
| Rastreio e alertas | Pixel de abertura, clique, alertas operacionais (§3.2) | [REAL] código (rastreio forjável) |
| Avaliação da IA (evals) | Casos de teste para a IA do Fator X (§3.1) | [REAL] código |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Lux V2 | Empresas ICP, decisores, eventos | API + webhook | [QUEBRADA] (cabeçalho, caminho e formato incompatíveis) | §6; `lux.server.ts:23-47`; `webhooks/lux.ts:5-8,22` |
| Sai | Singu V2 | Pedido de envio WhatsApp/SMS/e-mail | edges do Singu (`evolution-api`, `send-sms-campaign`, `sequence-processor`) | [PARCIAL] (`singu_id` nunca preenchido) | §6 |
| Entra | Singu V2 | Respostas, "pare", bounces | webhooks `singu`, `singu-bounce` | [PARCIAL] (emissor NÃO VERIFICADO) | §3.2, §6 |
| Sai/Entra | Fator X V2 | Texto gerado por agente de IA | REST + webhook `fatorx` | [PARCIAL] (produção NÃO VERIFICADA) | §6; Fator X dossiê §6 |
| Sai/Entra | Fuxico V2 | Link/pixel rastreado; abertura e clique | REST + webhook `fuxico` | [PARCIAL] (só se configurado) | §6 |
| Sai | Promo Champions V2.1 | Lead quente (handoff) | — | [PLANEJADO] (sem endpoint) | §6, §8 |

**Situação real hoje:**
- Uso real NÃO VERIFICADO: nenhum acesso ao banco de produção (MCP com erro 401) (§ cabeçalho).
- 45 migrations, 3 delas nunca aplicadas; 36 tabelas; 4 crons declarados (§1, §3.2).
- 478 testes, 61 falhando; sem CI de lint/teste/typecheck (§1, §8).
- Nenhum código grava o estado "respondeu" nem faz handoff ao Champions (§4).

**Divergências entre o desenho-alvo e o código:**
- Envia pelo Singu, que usa a Evolution direto; o desenho manda enviar só pelo Zapp Web V2 (§8, ZA-01).
- Continua app separado, embora D21 mande portar o motor para o Champions (CH-50..63); execução NÃO VERIFICADA (§8).
- Cadência duplicada: Champions, Fator X (`crm_cadences`) e Lux (campanhas) também têm (§2; Fator X dossiê §8).

**Top lacunas para cumprir o papel:**
1. Executar o porte D21 para o Champions e decidir quando desligar o app (§2, §8).
2. Criar o handoff do lead quente para o Champions (RF-09) (§8).
3. Agendar o cron do `tick-cadence` e aplicar as 3 migrations pendentes, se o app continuar até o porte (§8).
4. Mostrar o aviso de mensagem escrita por IA na 1ª mensagem (regra 8, sem implementação) (§8).

---

### Brindes Web V1 (BrindesHub)

**Dossiê completo:** [sistemas/Brindes_Web_V1.md](sistemas/Brindes_Web_V1.md)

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
| Vitrine pública com SEO | Busca com filtros, categorias, empresas, páginas por data, evento, público e kits; 7 sitemaps | [REAL] no código, **vazia** em produção (§3.1) |
| Demanda | Carrinho de orçamento com várias empresas (gera 1 lead por empresa), amostra, perguntas, avaliações | [REAL] (§3.2) |
| Chat comprador × anunciante | Conversa em tempo real com anexos | [REAL] (§3.2) |
| Painel do anunciante | Produtos (com moderação), leads, mensagens, perguntas, perfil | [REAL] (§3.3) |
| Painel admin | Moderar empresas, produtos e avaliações; planos e destaque; observabilidade | [REAL] (§3.4) |
| Busca semântica | Busca por significado (pgvector) | [PARCIAL]: ninguém gera os dados nem chama a busca (§6) |
| Planos pagos | Pro e Premium | [PARCIAL]: só `mailto:`, sem pagamento (§2) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Navegador | Relatórios de CSP e Web Vitals | Rotas `/api/public/hooks/*` | [REAL] | §6 |
| Sai | Anunciante | Lead | Tabela `leads` + notificação interna | [REAL] | §6 |
| Sai | Buscadores | URLs para indexar | IndexNow (rotina diária) | [REAL] desde 02/12/2026 | §6 |
| Sai | Sistemas da Promo | Lead / pedido | — | Não existe | §6 |

**Situação real hoje:**
- 12 produtos cadastrados, todos pendentes e sem imagem (02/12/2026): catálogo público vazio (§1).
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

**Dossiê completo:** [sistemas/People_Hub_V2.md](sistemas/People_Hub_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): os dois foram "absorvidos" pelo Departamento Pessoal V3. O People Hub era o RH estratégico (avaliação, OKR, 1:1, PDI, sucessão, carreira, clima). O My Place era o autoatendimento do colaborador (ponto, férias, holerite, pedidos) (§1, §2).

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
| People Hub: desempenho e metas | Avaliação, calibração, 9-box, OKR, PDI, feedback | NÃO VERIFICADO (auditoria de 16/08: 80,7% implementado, automações paradas) |
| People Hub: carreira e talentos | 1:1, sucessão, plano de carreira, banco de talentos, reconhecimento | NÃO VERIFICADO; **não existe no DP V3** |
| People Hub: API pública | Leitura de colaboradores, vagas e departamentos com token | [PARCIAL] consumidor NÃO VERIFICADO |
| My Place: autoatendimento | Ponto, férias, holerites, vales, documentos, reembolsos, empréstimos | NÃO VERIFICADO (equivalente no `/portal` do DP) |
| My Place: serviços internos | Reserva de salas, chamados, patrimônio, banco de ideias, FAQ | NÃO VERIFICADO; **não existe no DP V3** |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Terceiros (não identificados) | Colaboradores, vagas, departamentos | `public-api` do People Hub | [PARCIAL] consumidor NÃO VERIFICADO | §2, §6 |
| Sai | Assinantes de webhook | Eventos | webhooks (People Hub e `integracoes-dispatcher` do My Place) | [PARCIAL] | §6 |
| Sai | Usuários | E-mails, resumo de notificações | `send-email`, `notificacoes-digest` (provedor não informado no dossiê) | [PARCIAL] | §6 |
| Entra/Sai | Departamento Pessoal V3 | — | nenhum | nenhuma ligação entre os três bancos | §6 |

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
2. Confirmar com o dono se alguém usa os dois com dados reais (§1).
3. Confirmar a rotação da chave vazada do My Place (§6).
4. Depois do porte: arquivar repositórios e desligar os apps, seguindo a regra de não perder trabalho (§1, §8).

---

### Promo Hub

**Dossiê completo:** [sistemas/Promo_Hub.md](sistemas/Promo_Hub.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** nenhum papel ativo. São duas coisas com o mesmo nome (§1, §2):
- (A) Monorepo PROMO-HUB (dez/2025): tentativa de juntar 12 sistemas num app só, com gamificação. Foi **abandonado** em favor de um repositório por sistema.
- (B) Promo_Hub_V1 (set/2026): protótipo Lovable de "Central de Operações 360°", um kanban de pedidos com **dados aleatórios** e sem banco.

**O que ele NÃO faz (fronteiras):** nada em produção. Acompanhar as etapas do pedido é papel do Promo Champions V2.1 (§2).

**Quem usa:** ninguém (§1).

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

**Entradas e saídas:** (A) Bitrix24, Evolution API e ElevenLabs, abandonados; (B) só rótulos dos sistemas, [PLANEJADO] (§6).

**Situação real hoje:** pastas do servidor vazias, sem requisito escrito. Ficaram pendentes cerca de 18.349 linhas de melhorias do monorepo a migrar (principalmente para o Zapp); se isso foi feito: NÃO VERIFICADO (§1, §2, §8).

**Divergências entre o desenho-alvo e o código:** o protótipo B conflita com o Champions (torre de controle do pedido) e omite Design/OS e a logística de entrada e triagem (§8).

**Top lacunas para cumprir o papel:**
1. Registrar como descontinuado e conferir se a migração das ~18 mil linhas para o Zapp aconteceu (§8).
2. Se a ideia da "torre de controle" for útil, levá-la para dentro do Champions (§8).

---

### Bitrix24 (a aposentar)

**Dossiê completo:** [sistemas/BITRIX24-LINHA-DO-TEMPO.md](sistemas/BITRIX24-LINHA-DO-TEMPO.md)

**Papel (desenho-alvo do dono):** nenhum no fluxo futuro. Vai ser aposentado; os sistemas próprios passam a conversar direto.
Modo decidido: "arquivo só-leitura", e nada migra como dado de processo (dossiê cabeçalho; [D13 §1 BX-14 e §D]).

**O que ele NÃO faz mais (fronteiras):** cada funil/SPA já tem um sistema próprio de destino — todos [PLANEJADO] segundo o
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
| Tecnologia/Processos (8 SPAs) | nenhum ("fora do escopo / apagar") |

**Quem usa:** na prática de 2024–2026, quase todos os cargos de Rio Verde (ORGANOGRAMA.md §0 item 7).

**Endereço:** portal `promobrindes.bitrix24.com.br`. Pasta do servidor marcada "Bitrix24 (sera aposentado)" em 01/12/2026
(dossiê §1).

**O que existe lá (retrato 25–27/11/2026, dossiê §1):** 124 SPAs em 19 seções, 452 funis (211 nunca configurados), 3.263
etapas, 2.566 campos, 170 BizProc, 20 robôs de etapa em 14 funis, 0 gatilhos, 7.172 itens em SPA (76% cadastro).

**Situação real hoje:**
- Os cartões dos kanbans de processo **eram teste**; a operação real corria em grupo de WhatsApp e planilhas (dossiê §1).
- Dado real e volumoso = só cadastro: 51.916 empresas, 7.868 contatos, 591 fornecedores; e **leads vivos**: telefonia (5 linhas) e
  e-mail criam ~17 leads por dia útil; 19.102 parados em "Não designado" (dossiê §1 e §2.1).
- Última movimentação de processo em SPA: 10/05/2026 (dossiê §1).
- O Bitrix é a **especificação do processo** que o dono desenhou (etapas, regras, responsáveis), mais do que retrato do que a
  empresa executava (dossiê §1).

**Divergências entre o desenho-alvo e o código:**
- 10 repositórios ainda têm funções que falam com o Bitrix (Champions, Gifts, Singu, Lux, Zapp, Finance, Fast, Loggi,
  Lalamove, DP V3) — lista no Capítulo B §4 (dossiê §6, comportamento NÃO VERIFICADO).
- "Um script cria negócios a cada 2 s" — origem a descobrir entre Zapp, Champions e Gifts ([D13 BX-04/BX-05], dossiê §6).

**O que ainda não tem substituto (dossiê §7):**
1. Tecnologia/Processos (acessos, auditoria, backup, compras de TI): sem sistema.
2. Assinatura eletrônica de documentos e listas com aprovação (despesas, viagem): sem destino — NÃO VERIFICADO.
3. Tarefas do Bitrix (17 abertas): substituto não nomeado (Task Gifts é candidato — NÃO VERIFICADO).
4. Telefonia: depende da operadora/tronco do Hello V3 (decisão D29 pendente).
5. Passagem física Expedição Entradas → Triagem → Gravação → Manuseio → Saídas: nunca teve robô; destino Estoki + Fast.
6. Regras que nunca existiram e precisam ser construídas: O.S. antes da compra para fabricado, parcelamento na análise de
   crédito, motivo de perda do orçamento, régua de cobrança, formalização do pedido com o cliente (removida em 2025).

---

### Ideias de Novos Sistemas (pasta do servidor)

**Dossiê completo:** [sistemas/Ideias_de_Novos_Sistemas.md](sistemas/Ideias_de_Novos_Sistemas.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** não é sistema. É uma planilha (`Sistemas 2027\Sistemas - 2027.xlsx`, 03/08/2026) com 2 ferramentas de TI para agentes de IA (§1, §2).

**O que ela NÃO faz (fronteiras):** não registra nenhuma ideia de sistema de negócio (vendas, compras, produção, logística). Essas ideias estão espalhadas no Acervo-IA e nas pastas `01 - Ideias e Requisitos` de cada sistema (§4).

**Quem usa / endereço / banco:** sem repositório, sem Supabase, sem usuário. Departamento dono: não informado no dossiê (§1).

**Conteúdo:**
| Item | Função | Status |
|---|---|---|
| Graphify | Memória de contexto dos repositórios | [REAL] em uso (`graphify-out/` em vários repos, rotina noturna) (§3) |
| OmniRoute | Roteador de LLMs para economizar tokens | Descartado: removido dos `config.yaml` em 08/10/2026 (§3) |

**Lacuna:** se o dono quiser uma lista de ideias de negócio, ela ainda não existe nesta pasta (§4).

---

### hermes-promo

**Dossiê completo:** [sistemas/hermes-promo.md](sistemas/hermes-promo.md)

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


---

# PARTE 7 — MATRIZ DE INTEGRAÇÕES

> Manual do Ecossistema Promo Brindes · retrato de **06/12/2026**.
> Fonte única: os dossiês de cada sistema (pasta `sistemas/`). Nenhum banco, repositório ou serviço foi consultado para
> este capítulo. O que o dossiê marca **NÃO VERIFICADO** continua NÃO VERIFICADO.

## Resumo em 8 linhas

1. Só **uma** integração de negócio funciona em código nas duas pontas: **crédito da 1ª venda** (Champions → Finance →
   Champions, eventos `credito.solicitado` e `credito.decidido`). A operação dela não foi provada: o Champions só tem
   dados de teste (dossiê Champions §6.2; Finance §6).
2. A entrada do pedido está **quebrada**. O Gifts envia o orçamento ao banco **antigo** do Champions e só com o cabeçalho.
   Hoje nenhum orçamento vira pedido sozinho (dossiê Gifts §6.1; Champions §6.1, §8.1).
3. **Nenhuma etapa volta ao Champions** (compra, O.S., triagem, gravação, NF, frete, entrega). O Champions não consegue
   cumprir "acompanhar a etapa do pedido" (dossiê Champions §8.3).
4. O que mais funciona entre sistemas é **leitura direta do banco de outro sistema**, não evento: Gifts e Zapp leem o
   Singu; Brindes V1, Sicoob, Estoki, Design e Premium leem o catálogo do Gifts.
5. O ramo O.S. existe pela metade. O Design manda a O.S. fechada ao Fast [REAL], mas sem arte e sem número do pedido.
   O envio ao Supply está desligado desde 03/12 (dossiê Design §6.2).
6. **10 repositórios** ainda têm pontes com o Bitrix24. Champions, Gifts, Hello e Fuxico escrevem nele de verdade (§4).
7. **30 sistemas ou fluxos** mandam WhatsApp, e-mail, SMS ou voz por fora do Zapp Web V2 (§5).
8. Dos 39 eventos da malha-alvo pedido→entrega, **2 existem**, 15 existem pela metade e 22 não existem (§3).

## Como ler

- **Status:** **[REAL]** existe e está ligado · **[PARCIAL]** falta uma peça (emissor, receptor, configuração ou dado) ·
  **[PLANEJADO]** só em plano · **[QUEBRADA]** existe mas aponta para o lugar errado ou falha · **NÃO VERIFICADO**.
- **Meio** (como o dado viaja):
  - **edge function** = rotina no servidor;
  - **webhook** = aviso automático por HTTP;
  - **outbox** = fila de saída com reenvio;
  - **cron** = rotina agendada;
  - **leitura direta de banco** = um sistema consulta o banco do outro;
  - **n8n** = automação externa na VPS.
- **Evidência:** `Sistema §N` = seção N do dossiê daquele sistema (em `sistemas/`). `arquivo:linha` = arquivo do
  repositório citado pelo dossiê. "linha N do dossiê" = linha do próprio arquivo do dossiê.
  Abreviações: DP = Departamento Pessoal V3.

---

## 1. Integrações entre sistemas próprios

Todas as ligações citadas nos dossiês, inclusive as só planejadas e as quebradas. É uma linha por sentido, em ordem de
origem. Quando as duas pontas descrevem a mesma ligação, ficou uma linha só, com as duas fontes.

| Origem | Destino | Dado ou evento | Meio | Status | Evidência |
|---|---|---|---|---|---|
| (emissor desconhecido) | Promo Champions V2.1 | Orçamento "V4 legado" → `quotes` (sem itens) | webhook `receive-quote-sync` sem `x-webhook-event` (segredo `QUOTE_SYNC_WEBHOOK_SECRET`) | [PARCIAL] — emissor atual NÃO VERIFICADO | Champions §6.1 (porta B) |
| (origem não informada no dossiê) | Promo Design V2 | `acesso.provisionar` (provisionar acesso; login Google Workspace) | — | [PLANEJADO] S-13/D36 | Design §8 item 11 |
| (sem emissor) | Promo Champions V2.1 | Orçamento completo com itens e PDF → cliente + cotação + venda | webhook `receive-quote-webhook` (`QUOTE_SYNC_API_KEY`) | [PARCIAL] — nenhum arquivo do Gifts chama; `quote_sync_logs` = 0 | Champions §6.1 (porta C), §8.1 |
| Brindes Sicoob V2 | Promo Champions V2.1 | Pedido Sicoob (aprovado/consolidado) | — | Não existe; nem no plano de 100 etapas. O desenho-alvo exige | Brindes_Sicoob_V2 §2, §6 Saídas, §8.1 |
| Brindes Sicoob V2 | Promo Design V2 / Promo Finance V2 / Promo Supply V2 / Fast Gravações V2 / Estoki V2 / Loggi Flow V2 / Lalamove V2 | Arte, pagamento/NF, compra, gravação, estoque, envio | — | Não existe: o portal registra tudo à mão internamente | Brindes_Sicoob_V2 §6 Saídas, §7 |
| Brindes Sicoob V2 | Promo Gifts V4 | Orçamento | — | Não existe: o orçamento usa motor copiado do Gifts, sem sincronia | Brindes_Sicoob_V2 §8.3 |
| Brindes Sicoob V2 | Singu V2 | Insert/update de empresa/contato | `crm-db-bridge` aceita escrita | NÃO VERIFICADO (uso de escrita) | Brindes_Sicoob_V2 §6; `crm-db-bridge/index.ts:468` |
| Brindes Sicoob V2 | Zapp Web V2 | Aviso por WhatsApp | Canal `whatsapp` na fila de notificação | [PARCIAL]: canal existe, envio real não encontrado | Brindes_Sicoob_V2 §6; `dispatch-notification-queue/notification-channels.ts:6,26` |
| Brindes Web V1 | Promo Champions V2.1 / Promo Gifts V4 / Singu V2 / Promo Lux V2 / Zapp Web V2 | Lead/pedido | — | Não existe | Brindes_Web_V1 §2, §6 |
| Cérebro | qualquer sistema de negócio | — | — | Nenhuma | Cerebro §3 |
| Departamento Pessoal V3 | Fator X V2 | Colaborador e cargo | rotina de espelho | [PLANEJADO] regra escrita, rotina não existe | DP V3 §2, §6.2; `Fator_X_V2/AGENTS.md:122-126` |
| Departamento Pessoal V3 | Hello V3 | Funcionários, ramais e ausências (`funcionario.atualizado`, `funcionario.ausencia`) | Evento assinado (HE-03, DP-07) | [PLANEJADO] zero código | Hello §6, §8 item 3; DP V3 §6 (linha 54 do dossiê DP: "nenhum consome") |
| Departamento Pessoal V3 | Multiplixe V2 | Lista de usuários (provisionamento) | — | [PLANEJADO] (D36/DP-08) | Multiplixe §8 |
| Departamento Pessoal V3 | Promo Champions V2.1, Zapp Web V2, Fuxico V2 | Colaboradores, cargos, departamentos | — | [PLANEJADO] (fronteira esperada); nenhum consome | DP V3 §2 (tabela de fronteiras), §6.2 |
| Departamento Pessoal V3 | Promo Finance V2 | Total da folha | — (hoje digitação ou CSV) | [PLANEJADO] | DP V3 §2; `Promo_Finance_V2/src/components/tributario/historico/FolhaTab.tsx:47-61` |
| Departamento Pessoal V3 | Qualquer sistema assinante | `colaborador.criado` e outros | webhook de saída `disparo-webhooks` (HMAC) | [PARCIAL] 0 assinantes; nada chama a função | DP V3 §6.2; `supabase/functions/disparo-webhooks/index.ts:2-41` |
| Departamento Pessoal V3 | Sentinela V2 | Colaborador, cargo, departamento, gestor, admissão/desligamento (CPF mascarado) | leitura direta de banco: Sentinela `sync-fonte-externa` lê a view `vw_colaboradores_completo` do DP e grava `colaboradores_espelho` | [PARCIAL] código de 06/12 (#546), sem agendamento; não alimenta `employees`; migration em produção NÃO VERIFICADO | Sentinela §6, §8.2; `sync-fonte-externa/index.ts:232`; `20261207020000_sincronizacao_fontes_externas.sql:9-139`. Conflito: DP V3 §6.2 diz "nenhum sistema consome o DP" (grep de 06/12) |
| Departamento Pessoal V3 | Task Gifts V2 | Colaboradores, cargos, departamentos | — | [PLANEJADO] (DP-05 "mestre de funcionários"); hoje cadastro próprio | Task Gifts §2, §6.1; DP V3 §2 |
| Departamento Pessoal V3 | Todos os sistemas | Revogação de acessos no desligamento | — | [PLANEJADO] (etapa "revogação de acessos" existe só dentro do DP) | DP V3 §4.6, §8 |
| Departamento Pessoal V3 | Visão V2 | Colaboradores, cargos, departamentos | — | [PLANEJADO] só no desenho do dono (06/12); dossiê: "não existe e não está planejado em nenhum doc" | Visão §6 Entradas, §8 |
| Estoki V2 | Fast Gravações V2 | `triagem.ok` — material liberado para gravar | — | [PLANEJADO] ES-08 / FA-01 | Estoki §6.1; Fast §6 #5 |
| Estoki V2 | Loggi Flow V2 | Romaneio pronto abre a coleta (`romaneio.pronto`) | — | [PLANEJADO] ES-17 | Estoki §6.1; Loggi_Flow_V2.md (linha 336) |
| Estoki V2 | Promo Champions V2.1 | Status / pedido completo | — | [PLANEJADO] ES-13 | Estoki §6.1, §8 |
| Estoki V2 | Promo Finance V2 | `triagem.ok` libera a 2ª parcela ao fornecedor | — | [PLANEJADO] ES-08 | Estoki §6.1 |
| Estoki V2 | Promo Supply V2 | Recebimento conferido | — | [PLANEJADO] SU-30 | Supply §6 |
| Estoki V2 | Promo Supply V2 / Promo Champions V2.1 | Divergência e devolução | — (hoje só e-mail manual ao fornecedor) | [PLANEJADO] ES-05 | Estoki §3.3, §6.1 |
| Fast Gravações V2 | Estoki V2 | Retorno gravado; `manuseio.concluido` | — | [PLANEJADO] ES-03 / FA-08 / FA-10 | Estoki §6.1; Fast §6 #5 |
| Fast Gravações V2 | Loggi Flow V2 | coleta fornecedor→gravadora e gravadora→Expedição (`gravacao.redirecionada`) | evento | [PLANEJADO] (LO-11) | Loggi §6.3 |
| Fast Gravações V2 | Promo Champions V2.1 | Início, peça piloto, conclusão, problema e perdas | — | [PLANEJADO] FA-06 / FA-10 | Fast §6 #4 |
| Fast Gravações V2 | Promo Finance V2 | Requisição de insumos de gravação | — | [PLANEJADO] FA-07 | Fast §8.2 |
| Fast Gravações V2 | Promo Supply V2 | Perdas acima da tiragem abrem reposição; saldo redirecionado a gravadora externa | — | [PLANEJADO] FA-06 / FA-14 | Fast §6 #8 |
| Fast Gravações V2 / Promo Supply V2 | Promo Design V2 | Confirmação "arquivo recebido" / pedido de correção | — | [PLANEJADO] DE-05, FA-02 | Design §6.1; Fast §8.2 |
| Fast Gravações V2, Estoki V2, Loggi Flow V2, Lalamove V2, Promo Finance V2 | Promo Champions V2.1 | Etapas do pedido (gravação, triagem, faturamento, despacho, entrega) | — | [PLANEJADO] — `preparing/shipped/delivered` sem produtor | Champions §4.4, §6.8, §8.3 |
| Fator X V2 | Departamento Pessoal V3 / Singu V2 / Promo Gifts V4 | Espelho por rotina com `external_ref` | — | [PLANEJADO]: sem tabela, cron nem edge | Fator_X_V2 §8.1 item 1 |
| Fator X V2 | Promo Champions V2.1, Promo Supply V2, Loggi Flow V2, Promo Finance V2, Departamento Pessoal V3, Promo Lux V2, Promo Design V2, Estoki V2, Task Gifts V2, Zapp Web V2 | — | — | Nenhuma integração (grep na `main` de cada um: 0 referências) | Fator_X_V2 §0.7, §6.2 |
| Fator X V2 | Promo Gifts V4 | Edição, criação e exclusão de `products` | Escrita direta (`datahub-query`) | [PARCIAL]: o Gifts se declara SSOT (fonte única da verdade) | Fator_X_V2 §8.2; `datahub-query/index.ts:810-885` |
| Fator X V2 | Sales Machine V1 | Texto/análise gerada pelo agente | Resposta HTTP das edges | [PARCIAL] | Fator_X_V2 §6.2 |
| Fator X V2 | Sales Machine V1 | Eventos `agent.reply`, `agent.tool_call`, `agent.handoff` | Webhook `webhooks/fatorx` (receptor existe no Sales Machine) | NÃO VERIFICADO: o dossiê do Fator X não mostra emissor desse webhook | Sales_Machine_V1 §3 (rota `webhooks/fatorx`) |
| Fator X V2 | Singu V2 | Edição, criação e exclusão de empresas e satélites | Escrita direta pela edge `datahub-query` (`update_field`, `batch_update`, `create_record`, `delete_record`), sem checar papel | [PARCIAL]: contraria a regra "só espelha"; efeito real depende da RLS do Singu (NÃO VERIFICADO) | Fator_X_V2 §0.3, §3.2, §6.2; `datahub-query/index.ts:262-280,665-885` |
| Fuxico V2 | Promo Champions V2.1 / Promo Supply V2 | E-mail aberto, clicado, encaminhado | — | [PLANEJADO] só no desenho-alvo de 06/12; 0 referências no código. O plano D8/FU-01 manda **aposentar** o Fuxico | Fuxico §6, §8 itens 1-2 |
| Fuxico V2 | Sales Machine V1 | Eventos de abertura e clique | Webhook genérico do Fuxico (`webhook-dispatch`) → `webhooks/fuxico` no Sales Machine | [PARCIAL] código existe nas duas pontas; configuração NÃO VERIFICADA | Sales Machine §3 (linha 85); Fuxico §6 (`webhook-dispatch`) |
| Fuxico V2 | Singu V2 | Engajamento do contato | — | Inexistente (0 referências) | Fuxico §6 |
| Hello V3 | Promo Champions V2.1 | `lead.criado (origem=telefone)` quando há ligação recebida ou perdida | Outbox HMAC (HE-01/HE-02, D8) | [PLANEJADO] 0 referências | Hello §6, §7 |
| Hello V3 | Singu V2 | Fim de ligação vira registro no contato, com resumo e classificação por IA | Outbox HMAC (HE-02) | [PLANEJADO] 0 referências a Singu no código | Hello §6, §8 item 2 |
| Hello V3 / Singu V2 | Singu V2 | Fim de ligação e classificação de conversa vindos do Zapp e do Hello (não mais do Bitrix/Evolution) | Eventos (SI-10) | [PLANEJADO] | Singu §8.3 |
| Lalamove V2 | Estoki V2 | coleta concluída → recebimento (sempre via Loggi) | evento | [PLANEJADO] (LA-07) | Lalamove §6.2 |
| Lalamove V2 | Loggi Flow V2 | `corrida.status` | evento | [PLANEJADO] (LA-06) | Lalamove §6.2 |
| Lalamove V2 | Promo Champions V2.1 | status da entrega para pós-venda | evento | [PLANEJADO] (LA-06) | Lalamove §6.2 (Champions só tem comentário de CSS) |
| Lalamove V2 | Zapp Web V2 | Avisos a motorista, fornecedor e contato de entrega | Canal `_shared/channels/zapp.ts` → `${ZAPP_API_URL}/messages/send-text` e `/send-media` | [QUEBRADA] esses endpoints não existem no Zapp; sem `ZAPP_API_URL` o Lalamove cai na Evolution direta | Zapp §6.3; `Lalamove_V2/supabase/functions/_shared/channels/zapp.ts:1-12` |
| Lalamove V2 | banco externo `doufsxqlfjyuvxuezpln` | fornecedores e filiais para endereço de coleta | leitura direta de banco (`external-companies`) | [PARCIAL]; a qual sistema pertence NÃO VERIFICADO | Lalamove §1, §6.2 |
| Loggi Flow V2 | Estoki V2 | `coleta.realizada` cria o recebimento (Lalamove sempre via Loggi, LA-07) | — | [PLANEJADO] ES-01 | Estoki §6.1; Lalamove_V2.md (linha 473) |
| Loggi Flow V2 | Lalamove V2 | `corrida.solicitada` | evento assinado | [PLANEJADO] (D2, LA-01); hoje o Loggi chama a API Lalamove direto (duplicado) | Loggi §6.3; Lalamove §6.2 |
| Loggi Flow V2 | Promo Champions V2.1 | status da entrega (em rota, risco, atraso), `pedido.entregue` + comprovante | evento | [PLANEJADO] (LO-20/21/22) | Loggi §6.3, §8 |
| Loggi Flow V2 | Promo Finance V2 | pedido de NF conforme `modo_fiscal`; consumo de `nf.autorizada` | evento | [PLANEJADO] (LO-12/13, FI-37) | Loggi §6.3; Finance §8.1 |
| Loggi Flow V2 | Promo Finance V2 | pedido de pagamento de frete | evento | [PLANEJADO] (LO-24) | Loggi §7.4 |
| Loggi Flow V2 | Zapp Web V2 | Cotação e status por mensagem ("via ZAPP, nunca Evolution direto", LO-08) | — | [PLANEJADO] hoje o Loggi usa a Evolution direto | Zapp §6.4; Loggi §6 (linha 352 do dossiê Loggi) |
| Loggi Flow V2 | outro projeto Supabase | ponte admin | `external-db-bridge` | [PARCIAL]; destino NÃO VERIFICADO | Loggi §3.2 |
| Match | Departamento Pessoal V3 | Candidato contratado → admissão | — | Não existe (a ação `iniciar_onboarding` é só rótulo). O DP V3 tem recrutamento próprio | Match §2, §6, §8.2; Departamento_Pessoal_V3 §(Recrutamento) |
| Multiplixe V2 | Champions, Singu, Zapp, DP V3 | — | — | nenhuma integração (grep sem resultado) | Multiplixe §6 |
| People Hub V2 | Terceiros não identificados | Colaboradores, vagas, departamentos | `public-api` (token Bearer, escopo `read:employees`) | [PARCIAL] consumidor NÃO VERIFICADO | People Hub §2, §6; `supabase/functions/public-api/index.ts:2-49` |
| People Hub V2 e My Place V2 | Departamento Pessoal V3 | Módulos absorvidos (porte de código) | porte manual | [PLANEJADO] recomendação de 24/11; 0 código portado | People Hub §1, §8 |
| Promo Brindes Premium V1 | "Receptor comercial" (CRM não escolhido) | Briefing | Webhook HTTPS assinado (HMAC) | [PLANEJADO]/desligado: produção sem `BRIEFING_WEBHOOK_URL`/segredo/allowlist | Promo_Brindes_Premium_V1 §6 |
| Promo Brindes Premium V1 | Promo Gifts V4 | Oportunidade → proposta | — | [PLANEJADO] ("integração futura") | Promo_Brindes_Premium_V1 §6; `docs/ARQUITETURA_E_INTEGRACAO.md:9-25` |
| Promo Brindes V1 | Promo Champions V2.1 / Promo Gifts V4 | Oportunidade / orçamento | — | Não existe: passagem manual (vendedor redigita) | Promo_Brindes_V1 §2, §6, §7 |
| Promo Brindes V1 | Singu V2 | Lead (empresa/contato) | Previsto como `lead.criado` no Singu; no site, o ponto previsto é o webhook `COMMERCIAL_TEAM_WEBHOOK_URL` (não configurado) | [PLANEJADO] | Promo_Brindes_V1 §8; Singu_V2 §(entrada de leads, linha 411) |
| Promo Champions V2.1 | Brindes Sicoob V2 | Status do pedido | — | Não existe | Brindes_Sicoob_V2 §7 |
| Promo Champions V2.1 | Estoki V2 | Pedido e itens | — | [PLANEJADO] ES-02 | Estoki §6.1 |
| Promo Champions V2.1 | Fast Gravações V2 | `calendario.atualizado`; pedido cancelado/alterado | — | [PLANEJADO] FA-12/13 | Fast §8.2 |
| Promo Champions V2.1 | Loggi Flow V2 | `pedido.formalizado` (planejamento de frete) | evento | [PLANEJADO] (LO-01) | Loggi §6.3 (`grep champions` = 0) |
| Promo Champions V2.1 | Promo Brindes V1 | Status do pedido para a Área do Cliente | — | Não existe | Promo_Brindes_V1 §8 |
| Promo Champions V2.1 | Promo Design V2 | Item do pedido aprovado (`pedido.item.criado`) para abrir a O.S. de fechamento | — (`receive-order-item`/`integration-inbound` não existem) | [PLANEJADO] DE-02 | Design §6.1, §8 |
| Promo Champions V2.1 | Promo Design V2 | `pedido.cancelado` / `pedido.alterado` | — | [PLANEJADO] DE-21/DE-22 | Design §6.1 |
| Promo Champions V2.1 | Promo Finance V2 | `credito.solicitado` (pedido da 1ª venda, cliente, CNPJ, vendedor) | outbox `credit_outbox` + cron `credit-dispatch` (1 min) → `credito-solicitacao` (HMAC) | [REAL] — código nas duas pontas; Finance registra ~120 análises (operação NÃO VERIFICADA no CH, que diz que os dados do Champions são de teste) | Champions §6.2, `credit-dispatch/index.ts:30-31`; Promo_Finance_V2 §6 (linha 390) |
| Promo Champions V2.1 | Promo Finance V2 | `pedido.formalizado` (nasce conta a receber) | evento | [PLANEJADO] (FI-21) | Finance §6, §8.1 |
| Promo Champions V2.1 | Promo Finance V2 | `comissao.apurada` | evento | [PLANEJADO] (D10) | Finance §6 |
| Promo Champions V2.1 | Promo Gifts V4 | `quote_status_changed` (approved/rejected/expired/sent) | trigger `trg_enqueue_v4_callback` + cron `notify-v4-quote-status` (5 min) → `V4_CALLBACK_URL` → `receive-crm-callback` (`x-api-key`) | [PARCIAL] — Gifts só aceita `approved` a partir de `draft`, mas o envio já gravou `sent` (provável recusa); `converted` não gera callback, então `order_created` não tem produtor; 2 dead letters em 11/2026 | Champions §6.1; Gifts §6.2, §8.2 |
| Promo Champions V2.1 | Promo Supply V2 | `pedido.criado` por item (represado enquanto aguarda crédito) | outbox `supply_outbox` + cron `supply-dispatch` (1 min) → `receive-os-sync` (HMAC) | [PARCIAL] — Supply diz que 284 chegaram sem valor/data e ficaram em triagem; decisão D12 manda pausar o envio | Champions §6.3; Promo_Supply_V2 §6 (linhas 102, 302) |
| Promo Champions V2.1 | Singu V2 | Pedido emitido → `customer_purchases`; ativa o cliente, alimenta o RFM e zera o relógio de 180 dias | RPC `registrar_pedido_erp` (só service_role) | [PLANEJADO] sem chamador; 0 linhas | Singu §6.1, §8.2 (REV-001); migration `20260924153509`; grep vazio em `~/projetos/Promo_Champions_V2.1` |
| Promo Champions V2.1 | Zapp Web V2 | Envio de proposta e mensagens ao cliente | — | [PLANEJADO] — código usa Evolution `wpp2` direto; 0 referências a Zapp | Champions §6.5, §8.8 |
| Promo Champions V2.1 | banco Supabase externo (qual: NÃO VERIFICADO) | Leitura de `clients`, `sales`, `quotes`, `products` etc. | `external-db-bridge` (allowlist) | NÃO VERIFICADO — "sem consumidor comprovado" | Champions §3.2, §6.8; Singu_V2 (linha 370) |
| Promo Champions V2.1 (export humano) | Task Gifts V2 | Resultado de vendas por vendedor para campanhas | upload manual CSV/XLSX | [REAL] manual; origem exata NÃO VERIFICADO ("provavelmente export do Champions/Bitrix") | Task Gifts §3.4, §6.1; `CampaignImportDialog.tsx:244` |
| Promo Champions V2.1 / Promo Gifts V4 | Promo Design V2 | Correção pedida pelo vendedor | — | [PLANEJADO] DE-12 | Design §6.1 |
| Promo Champions V2.1, Promo Gifts V4, Promo Design V2, Promo Finance V2 | Task Gifts V2 | Tarefas, XP, moedas | `external-api` + `external-webhook` | [QUEBRADA] portas apagadas no PR #54 (13/11); tela de chaves e funções `process_external_task` continuam sem receptor | Task Gifts §6.1; `git show e1b0f36^:supabase/functions/external-api/index.ts:74-221` |
| Promo Design V2 | Fast Gravações V2 | `os.closed` — job de gravação (nº da O.S., cliente texto, produto, qtd, técnica mapeada, `priority=high` fixo, data, `external_ref`). Sem arte, mockup, cores, tiragem nem nº do pedido | `integration_queue` + `integration-dispatcher` (cron 1 min) → `erp-api POST /jobs` (`x-api-key`) | [REAL] — prova ponta a ponta 24/11 | Design §6.2 (`adapters/fast_gravacoes.ts:55-75`); Fast §6 #1 (`erp-api/index.ts:87-96,232-269`) |
| Promo Design V2 | Fast Gravações V2 | `os.completed` (O.S. entregue) | idem (idempotente por `external_ref`) | [REAL] no envio; tratamento no Fast NÃO VERIFICADO | Design §6.2 (migration `20261203160000:30-32`); Fast §7 #14 |
| Promo Design V2 | Fator X V2 | Sugestões de IA passam pelo Fator X | — | [PLANEJADO] D22 (plano 05 §10) | Design §6.3 |
| Promo Design V2 | Ledger (trilha P14) | Lote de auditoria | — | [PLANEJADO] DE-23 | Design §8 item 12 |
| Promo Design V2 | Promo Champions V2.1 | `design.created/updated` (nome, produto, SKU, miniatura, e-mail) | `integration-dispatcher` (adapter `champions`) → `receive-design-sync` → `designs_inbound` | [PARCIAL] — 1 entrega comprovada em 03/12; sem vínculo com orçamento/pedido | Champions §6.4; Promo_Design_V2 §6 (linha 222) |
| Promo Design V2 | Promo Champions V2.1 | Status a cada passo da arte/O.S.; mockup aprovado volta ao orçamento | — | [PLANEJADO] DE-03 | Design §7.3 |
| Promo Design V2 | Promo Champions V2.1 | Decisão do cliente sobre o mockup (link público) | — | não existe: a decisão só grava em `approval_tokens` | Design §4.2 (`decide_approval`, `20261121110000:140-161`) |
| Promo Design V2 | Promo Supply V2 | O.S. fechada para compra | `integration-dispatcher` → `receive-os-sync` (HMAC `PROMO_DESIGN_WEBHOOK_SECRET`) | [PARCIAL] — desligada de propósito desde 03/12: adapter existe, nenhum gatilho enfileira `supply`; pendentes viraram `skipped`. **As pontas divergem:** Supply marca "NÃO VERIFICADO se ligado" | Design §6.2 (`20261203160000:44-50`); Supply §6 (`receive-os-sync/index.ts:156`) |
| Promo Design V2 | Promo Supply V2 | Arquivo final da O.S. | — | [PLANEJADO] SU-22 | Supply §6 |
| Promo Finance V2 | CRM "Gestão de Clientes" `pgxfvjmuubtbowutlide` | clientes (só leitura) | `external-data` | [PARCIAL]; uso NÃO VERIFICADO | Finance §6 |
| Promo Finance V2 | Estoki V2 | `nf.autorizada` libera a expedição | — | [PLANEJADO] ES-04 | Estoki §7, §8 |
| Promo Finance V2 | Fast Gravações V2 | Máquinas (patrimônio), `patrimonio.manutencao` | — | [PLANEJADO] RN-32 | Fast §6 #9, §8.2 |
| Promo Finance V2 | Promo Champions V2.1 | `credito.decidido` (aprovado/reprovado, limite, parcelas) | webhook `receive-credit-decision` → `aplicar_decisao_credito` | [REAL] | Champions §6.2; Promo_Finance_V2 §6 (linha 391), `credito-analise/index.ts:107-138` |
| Promo Finance V2 | Promo Supply V2 | `pagamento.efetuado` | — | [PLANEJADO] FI-14 | Supply §6 |
| Promo Finance V2 | Zapp Web V2 | cobrança por WhatsApp | — | [PLANEJADO] implícito na regra de 06/12; hoje Evolution direta | Finance §6; Zapp §6.4 (grep = 0) |
| Promo Gifts V4 | Brindes Sicoob V2 | Produtos, variações, estoque, técnicas de personalização, preço, validade do preço | Edge `external-db-bridge` do próprio portal (só leitura imposta em código, cache 10 min) + cron keepalive de 4 min | [REAL] | Brindes_Sicoob_V2 §6 Entradas; `_shared/external-read-only.ts:19-21` |
| Promo Gifts V4 | Estoki V2 | Cadastro de produto (nunca o estoque) | edge `produtos-sync` + cron 30 min (até 5.000 SKUs/execução) | [REAL] — 20.877 produtos | Estoki §6.1 (`produtos-sync/index.ts:1-19`; migration `20261126130000`) |
| Promo Gifts V4 | Fast Gravações V2 | Ficha técnica das técnicas (área, cores, tempo) | — | [PLANEJADO] FA-09 / GI-04 | Fast §6 #7 |
| Promo Gifts V4 | Fator X V2 | Produtos, variantes, custo do fornecedor, técnicas e preço de gravação | Leitura direta de banco (`SUPABASE_URL_FUCHSIAKITE`) | [PARCIAL] | Fator_X_V2 §3.1, §6.1 |
| Promo Gifts V4 | Loggi Flow V2 | cotação de frete `POST /freight-quote` | rotina no servidor (edge function) | [PLANEJADO]: contrato só em documento do Gifts; Loggi não tem a rotina e o Gifts não chama | Loggi §3.2, §6.3; Gifts §6 (`docs/frete/contrato-cotacao-loggi.md`) |
| Promo Gifts V4 | Promo Brindes Premium V1 | 9 campos de `v_products_public` por ID | Script `sync-site-catalog.mjs` (leitura, sob demanda) | [REAL] | Promo_Brindes_Premium_V1 §3, §6 |
| Promo Gifts V4 | Promo Brindes V1 | Catálogo público (nome, SKU, imagens, cores, mínimo, categorias; sem preço) | Leitura direta de banco: views `v_site_products_public` / `v_products_public`, chave publishable; contrato vigiado diariamente (`catalog-contract.yml`) | [REAL]. O Gifts cita o site como leitor (plano GI-17) | Promo_Brindes_V1 §1, §6; `docs/agentes/banco.md:7-30`; Promo_Gifts_V4 §(gatilho de entrada, linha 567) |
| Promo Gifts V4 | Promo Champions V2.1 | `quote.sent` (só cabeçalho: nº, status, cliente, total, e-mail do vendedor) | botão → edge `quote-sync-promo-champions` → webhook `receive-quote-sync` (fluxo A, HMAC) | [QUEBRADA] — emissor aponta para o banco antigo `rapjswienfhkobhlamxb`; o banco atual é `usyxfpqlsspldubptrdl`. Mesmo no banco certo, só vira espelho `quotes_inbound` (admin) | Gifts §6.1, `quote-sync-promo-champions/index.ts:16`; Champions §6.1, §8.1–2 |
| Promo Gifts V4 | Promo Champions V2.1 | `quote.<status>` a cada mudança de status | trigger `fn_notify_champions_on_quote_status` + `net.http_post` para URL no Vault `CHAMPIONS_RECEIVE_QUOTE_SYNC_URL` (segredo `WEBHOOK_DISPATCHER_SECRET`) | NÃO VERIFICADO — URL do Vault não conferida; log marca `delivered` sem ver a resposta HTTP | Gifts §6.1, §4.4; Champions §6.1 |
| Promo Gifts V4 | Promo Design V2 | Pedido de layout, status de mockup por item, correção | — | [PLANEJADO] (GI-11..14) | Gifts §6.6, §8.14 |
| Promo Gifts V4 | Promo Design V2 | Catálogo: produtos, variações, categorias, áreas e técnicas de gravação | leitura direta de banco (REST, chave anônima; cai para catálogo local se falhar) | [REAL] | Design §6.1; `src/features/mockup/hooks/use-products.ts:122-497` |
| Promo Gifts V4 | Promo Supply V2 | Catálogo (mestre de produto, D34) | `external-db-bridge` do Supply (leitura) | [PARCIAL] — vínculo `pim_product_id` 0%. O GI diz "não existe" porque o Gifts não chama nada | Promo_Supply_V2 (linha 311); Gifts §6.6 |
| Promo Gifts V4 | Promo Supply V2, Promo Design V2, Fast Gravações V2 | `produto.*`, `gravacao.*`, ficha técnica das técnicas | API assinada (a criar) | [PLANEJADO] (D34; GI-03/04/27; FA-09) | Gifts §7.6, §8.13; Fast_Gravacoes_V2 (linha 334) |
| Promo Gifts V4 | Sentinela V2 | Produtos e técnicas de personalização | leitura direta de banco (`products`, `product_personalization_options`) | [PARCIAL] sem agendamento; uso no Sentinela não definido | Sentinela §6; `sync-fonte-externa/index.ts:277-310` |
| Promo Gifts V4 | Singu V2 | Catálogo (7.974 produtos, chave `sku`) para sugerir ofertas | Edge `sync-product-catalog` (lê `ERP_SUPABASE_URL`) | [PARCIAL] sem cron e sem chamador | Singu §3.8, §6.1 (MKT-040) |
| Promo Gifts V4 | Tributus | imposto no orçamento | — | NÃO VERIFICADO se há consulta | Tributus §2 |
| Promo Gifts V4 | Zapp Web V2 | Produtos, variações, categorias e fornecedores para o cartão de produto | Leitura direta de banco pela edge `promogifts-catalog` | [REAL] código; uso NÃO VERIFICADO | Zapp §6.5; `promogifts-catalog/index.ts:379-383` |
| Promo Gifts V4 / Promo Champions V2.1 | Promo Design V2 | Pedido de layout / briefing do orçamento (O.S. de criação) | — | [PLANEJADO] DE-08 (GI-11 no Gifts) | Design §6.1 |
| Promo Hub (protótipo B) | Promo Champions V2.1 → Promo Finance V2 → Promo Supply V2/Estoki V2 → Fast Gravações V2 → Loggi Flow V2 | Pedido passando pelas etapas | Só rótulos em lista fixa, dados aleatórios | [PLANEJADO] (mock) | Promo_Hub §2, §6; `OrderKanban.tsx:70-104` |
| Promo Lux V2 | Promo Champions V2.1 | Nada direto; empresa chegaria via Singu | — | [PLANEJADO] (SI-03) | Lux §6.2; Champions §6.8 ("0 referências") |
| Promo Lux V2 | Sales Machine V1 | Empresas ICP (`public-api/companies`), decisores (`oracle-search-decisors`), enriquecimento (`oracle-enrich-contact`) | API REST | [QUEBRADA] — SM manda `Authorization: Bearer` e `?resource=`; Lux exige `X-API-Key` e `/public-api/companies`; decisores: SM manda `company_id`, Lux exige `company_name` + `departments`; `api_keys` = 0 | Lux §6.2; Sales Machine §6, `lux.server.ts:23-47`; `public-api/index.ts:272-282`; `oracle-search-decisors/index.ts:66-68` |
| Promo Lux V2 | Sales Machine V1 | Eventos do Lux | webhook | [QUEBRADA] — Lux assina `X-Webhook-Signature` com `{event,data}`; SM exige `x-signature` com `{event_type,payload}` | Lux §6.2; Sales Machine §6, `webhooks/lux.ts:5-8,22` |
| Promo Lux V2 | Singu V2 | Empresa ICP como `NAO_ATIVADO` no rodízio + API de stakeholders com cota | — | [PLANEJADO] — LX-01 / E11-163..171 "não iniciado"; nenhum código | Lux §6.2, §8; Singu_V2 (linha 411) |
| Promo Supply V2 | Estoki V2 | Pedido de compra e previsão de chegada | — (`lotes.pedido_compra` é texto livre) | [PLANEJADO] ES-05 | Estoki §3.2, §6.1 |
| Promo Supply V2 | Loggi Flow V2 / Lalamove V2 | `compra.coleta_autorizada` (interna → Lalamove, externa → Loggi) | — | [PLANEJADO] SU-29 | Supply §6; Lalamove_V2.md (linha 474) |
| Promo Supply V2 | Promo Champions V2.1 | Status da compra; `compra.criada` | — | [PLANEJADO] SU-05/SU-40 | Supply §6; Champions §6.3 ("sem volta") |
| Promo Supply V2 | Promo Design V2 | Aprovação da O.S. por Compras (`os.aprovada_compras`) | — | [PLANEJADO] DE-17 | Design §6.1 |
| Promo Supply V2 | Promo Finance V2 | `pagamento.solicitado` (pagar fornecedor) | evento | [PLANEJADO] (FI-10); Supply não tem produtor | Finance §6; Supply §6 (outbox sem alvo Finance) |
| Promo Supply V2 | Zapp Web V2 | Mensagens a fornecedores e motoristas (primeiro cliente previsto do gateway) | `POST /functions/v1/integration-send` + webhook de status HMAC | [PLANEJADO] 102 etapas, 0 feitas | Zapp §6.3; `docs/integracoes/PLANO_GATEWAY_MENSAGENS_SMS_102_ETAPAS.md:1-80`; Supply §6 (SU-09/18) |
| Promo Supply V2 | Zapp Web V2 | Pedido de compra enviado ao fornecedor | — | [PLANEJADO] SU-09/18 | Supply §6 |
| RH antigo `hncgwjbzdajfdztqgefe` (fora da lista) | Fator X V2 | Colaboradores, cargos, departamentos, ponto | leitura direta de banco (`SUPABASE_URL_GESTAO`) | [QUEBRADA] aponta para banco de RH antigo em vez do DP V3 | dossiê Fator X §6.1 (linhas 33-35, 356, 451) |
| Sales Machine V1 | Fator X V2 | Pedido de mensagem por agente de IA, teste, consulta ao Cérebro | REST (`agent-workflow-runner`, `quick-agent-test`, `cerebro-query`) | [PARCIAL] — configuração em produção NÃO VERIFICADA; único consumidor do Fator X em código | Sales Machine §6; Fator_X_V2 §6 (linha 363) |
| Sales Machine V1 | Fuxico V2 | Criar link/pixel rastreado | REST (`email-tracking.server.ts:38-42`) | [PARCIAL] — só se configurado; o dossiê do Fuxico não cita o SM | Sales Machine §6 |
| Sales Machine V1 | Promo Champions V2.1 | Lead quente (handoff) | — | [PLANEJADO] — sem endpoint (RF-09); D21 manda portar o motor para o Champions | Sales Machine §6, §8; Champions (D21 citado em Sales Machine §2) |
| Sales Machine V1 | Singu V2 | Pedido de envio WhatsApp (`evolution-api`), SMS (`send-sms-campaign`), e-mail (`sequence-processor`), próxima melhor ação, playbook | REST nas edges do Singu | [PARCIAL] — `entity_map.singu_id` nunca é preenchido, então ninguém recebe | Sales Machine §6, `singu.server.ts` |
| Sales Machine V1 | Zapp Web V2 | Envio de mensagens | — | [PLANEJADO] (D21 + ZA-01) | Sales Machine §2, §8 |
| Singu V2 | Brindes Sicoob V2 | Empresas, contatos, endereços, e-mails, telefones, customers/suppliers/carriers | Edge `crm-db-bridge` do portal | [REAL] leitura. **Atenção:** o dossiê do Singu não lista o Brindes Sicoob entre os consumidores (lista Gifts, Zapp, Finance e Fator X) | Brindes_Sicoob_V2 §2, §6; `crm-db-bridge/index.ts:267-270`; Singu_V2 §6 |
| Singu V2 | Fator X V2 | Empresas (clientes, fornecedores, transportadoras), contatos, satélites, usuários | Leitura direta de banco pela edge `datahub-query`, com chave anon do Singu (`SUPABASE_URL_BANCODADOSCLIENTES`) | [PARCIAL]: código pronto; variáveis em produção NÃO VERIFICADO. O Singu confirma o consumo e avisa que, sob a RLS dele, a chave anon "deve enxergar pouco" | Fator_X_V2 §6.1; `datahub-query/index.ts:45-55`; Singu_V2 §6 (linha da tabela "Fator X V2") |
| Singu V2 | Hello V3 | Telefone e WhatsApp do contato (desenho do dono de 06/12) | — | [PLANEJADO] sem código; o Hello tem `contacts` próprio importado do Bitrix | Hello §2, §5 |
| Singu V2 | Loggi Flow V2 | clientes, fornecedores, transportadoras por CNPJ | rotina de espelho | [PLANEJADO]: regra escrita, rotina não existe | Loggi §6.3 (`docs/FONTE-DE-DADOS-CADASTROS.md:13-74`) |
| Singu V2 | Promo Champions V2.1 | Cliente e contato por id e CNPJ, com dedupe | API assinada (SI-01) | [PLANEJADO] — hoje o Champions usa a própria tabela `clients`; a ponte `external-db-bridge` não tem consumidor comprovado | Singu §6.3, §8.3; `Promo_Champions_V2.1/docs/estado/13_INTEGRACOES.md:96` |
| Singu V2 | Promo Champions V2.1 | Perfil do comprador (antigo SPA 1954 do Bitrix) | — (SI-08) | [PLANEJADO] | Singu §8.3 |
| Singu V2 | Promo Finance V2 | Empresas, clientes, fornecedores e contatos para consulta | Leitura direta de banco pela edge `external-data` do Finance (chave de serviço do Singu) | [PARCIAL] uso NÃO VERIFICADO | Singu §6.3; `Promo_Finance_V2/.env.example:96-99`; Finance §6 |
| Singu V2 | Promo Gifts V4 | Empresas, contatos, endereços, telefones, e-mails, fornecedores, transportadoras | leitura direta do banco do Singu pela edge `crm-db-bridge` (escopo por vendedor) | [REAL] | Gifts §6.4; Singu_V2 §6 (linha 366) |
| Singu V2 | Promo Supply V2 | Fornecedores (D34: o Singu é mestre de fornecedor) | Segredo `SINGU_SUPABASE_SECRET_KEY` citado só em docs | [PLANEJADO] integração por código não encontrada | Singu §6.3; `Promo_Supply_V2/AGENTS.md:95`; Supply §6 |
| Singu V2 | Sales Machine V1 | Respostas, opt-out ("pare") e bounces | Webhooks `webhooks/singu` e `webhooks/singu-bounce` no Sales Machine | [REAL] código do lado do Sales Machine; envio pelo Singu NÃO VERIFICADO | Sales Machine §3 (linhas 82-83 do dossiê) |
| Singu V2 | Sentinela V2 | Empresas (papel cliente/fornecedor/transportadora) e contatos | leitura direta de banco (`sync-fonte-externa` lê `companies`, `contacts`, `suppliers`, `carriers`) | [PARCIAL] sem agendamento; secrets `SINGU_*` NÃO VERIFICADO | Sentinela §6; `sync-fonte-externa/index.ts:141-190` |
| Singu V2 | Todos os consumidores | Eventos `empresa.criada/atualizada`, `contato.*`, `responsavel.alterado` | Outbox (SI-02) | [PLANEJADO] | Singu §8.3 |
| Singu V2 | Visão V2 | "Leitura externa" | — | NÃO VERIFICADO: o Singu cita só um doc do Visão; o dossiê do Visão diz zero chamadas a `singu` | Singu §6.3 (`Visao_V2/docs/agentes/banco.md:12`); Visão §6 |
| Singu V2 | Zapp Web V2 | Ficha 360, inteligência e painel lateral do contato por telefone, empresas por lote de telefones, busca avançada, nomes de empresa e cargo | Leitura direta de banco pela edge `crm-integration` (allowlist de 40 tabelas + RPCs `get_contact_360_by_phone`, `get_contact_sidebar_by_phone`…) | [REAL] | Zapp §6.2; `Zapp_Web_V2/supabase/functions/_shared/crm-integration-contract.ts:9-19`; Singu §6.3 |
| Singu V2 | Zapp Web V2 | Público do Multiplix (empresas por papel, ramo, UF) | Edge `multiplix-audience` + RPCs `multiplix_*` que não estão versionadas em nenhum repo | [PARCIAL] | Zapp §3.3, §8 item 8 |
| Task Gifts V2 | Departamento Pessoal V3 | Pontuação do colaborador no portal `/portal` | — | [PLANEJADO] | DP V3 §8 (`04_Portal do Colaborador - Bitrix24.xlsx`) |
| Task Gifts V2 | Departamento Pessoal V3 | Remuneração variável | — | [PLANEJADO] (planilha e campo Bitrix "REMUNERAÇÃO VARIÁVEL - TASK GIFTS R$") | Task Gifts §7.7, §9 |
| Task Gifts V2 | Promo Supply V2 / Promo Finance V2 | Prêmio resgatado (compra/pagamento) | — | não existe (sem plano) | Task Gifts §6.2, §8.6 |
| Task Gifts V2 | Qualquer sistema assinante | `task.completed`, `task.overdue`, `user.level_up`, `user.achievement_unlocked`, `attendance.check_in`, `quest.completed`, `kudos.given` | webhook de saída `webhook-dispatcher` (HMAC, contrato v2) | [PARCIAL] nenhum evento de negócio chama o dispatcher; 0 assinantes | Task Gifts §6.2; `src/pages/WebhookSubscriptionNew.tsx:18-26` |
| Tributus (módulo do Promo Finance V2) | Promo Finance V2 | — | mesmo código e banco | [REAL] no código (não é integração: é módulo interno) | Tributus §1, §4 |
| Visão V2 | Demais sistemas próprios | — | — | nenhuma integração (grep zero em `src/` e `supabase/functions/`) | Visão §2, §6 |
| Zapp Web V2 | Fator X V2 | Contatos e mensagens de WhatsApp | Leitura direta do banco legado `rhqfnvvjdwvnulxybmrk` ("backupgiftstore"), não do banco do Zapp | [QUEBRADA]: o dossiê marca [PARCIAL] porque o banco é legado; o Zapp grava em outro banco | Fator_X_V2 §3.1, §6.1 |
| Zapp Web V2 | Lalamove V2 | Entregue, lido, resposta do motorista | `zapp-callback` no Lalamove (HMAC) | [QUEBRADA] o Zapp não emite esses eventos; no Lalamove a edge está com `verify_jwt=true` e recusaria a chamada | Zapp §6.3; Lalamove §3 (linha 315 do dossiê Lalamove) |
| Zapp Web V2 | Promo Champions V2.1 | E-mail ou conversa que vira lead (ZA-21, D8); "Venda realizada" no encerramento | — | [PLANEJADO] inexistente: encerrar como "Venda realizada" não gera pedido | Zapp §4.1, §6.5; Fuxico §1 (ZA-21) |
| Zapp Web V2 | Singu V2 | Interação de cada conversa encerrada (canal, resumo, sentimento, atendente) | Outbox `crm_sync_outbox` → cron `crm-sync-outbox` (2 min) → RPC `sync_interaction_from_zapp` | [QUEBRADA] 474 itens `pending` nunca tentados (o mais antigo com ~70 dias); faltam os segredos `crm_sync_outbox_url` e `crm_sync_outbox_cron_secret` no Zapp. Além disso, o encerramento pela tela está quebrado (0 `conversation_closures`) | Zapp §6.2, §4.7; `crm-integration/index.ts:55-85,626`; commit `1d57bbfdf48` (#3708); Singu §6.1 |
| Zapp Web V2 | Singu V2 | Edição de campos de `companies` e `contacts` (admin/supervisor) | Edge `crm-integration` (`MUTABLE_FIELDS`) | [REAL] código; uso NÃO VERIFICADO | Zapp §6.2; `crm-integration-contract.ts:23-34` |
| Zapp Web V2 (dados) | Singu V2 (projeto Supabase) | Schema `zapp_history` + 20 edges de IA hospedados no banco do Singu | Mesmo projeto Supabase | [PARCIAL] crons `zapp-*` inativos; quem chama as edges está NÃO VERIFICADO | Singu §3.8, §3.9, §8.5 |

**Observações do lote de Operação:**
- O Design tem `external-db-bridge` (ações `sync_order`, `fetch_inventory`, `update_status`) que nenhum sistema da casa chama [PARCIAL] (Design §3.2, `contract.ts:9-10`). O Fast tem `external-db-bridge` órfã (Fast §3.2); no Estoki está marcada "removido" (Estoki §3.9).
- Processos paralelos fora de sistema próprio, ainda possivelmente vivos (uso NÃO VERIFICADO): Painel Compras (`TIPROMO/painel-compras`) trata "FAST GRAVAÇÃO" como fornecedor de gravação; planilha Apps Script "Fast Gravações" (fev/2026); planilha de manuseio do dia (Fast §6 #10-11, §8.4).
- Risco de duplicidade: o mesmo item pode entrar duas vezes no Supply (Champions usa id do item, Design usa id da O.S.) (Supply §3.2, `mapping.ts:15`).

---

## 2. Integrações externas

### 2.1 Visão por serviço (os pedidos do dono)

| Serviço externo | Quem usa e status | Observação |
|---|---|---|
| **Evolution API** (WhatsApp) | Zapp Web V2 [REAL] (Evolution GO, instância `PRINCIPAL`) · DP V3 [REAL] (32 mensagens em 01/12) · Sentinela V2 [REAL] (483 mensagens até 11/08) · Match [REAL] (instância própria) · Loggi Flow V2 [PARCIAL] (instância `PRINCIPAL`) · Promo Champions V2.1 [PARCIAL] (`wpp2`, 0 credenciais) · Singu V2 [PARCIAL] (`wpp2`, falta chave) · Lalamove V2 [PARCIAL] (nada sai) · Promo Finance V2 NÃO VERIFICADO · Visão V2 [PLANEJADO] · Fator X V2 NÃO VERIFICADO | Pelo desenho, só o Zapp deveria falar com a Evolution (ver §5) |
| **Bling** | Promo Finance V2 [PARCIAL] (0 linhas) · **Painel Financeiro da VPS** (fora do V2) [REAL] com n8n e 3 contas · Estoki, Sicoob e Fator X: nenhuma | A NF real sai do Painel da VPS, não do Finance V2 (dossiê Finance §1) |
| **Asaas** | Promo Finance V2 [PARCIAL] (sandbox, 0 linhas) · Zapp Web V2 [PLANEJADO] (requisito de 2024) | — |
| **Bancos** | Promo Finance V2: Open Finance BB/Itaú/Bradesco [PARCIAL] (sandbox, 0 consentimentos); Inter, Sicoob, Cresol, Transfeera, Celcoin [PLANEJADO] · Promo Supply V2: Banco Inter [PARCIAL] · DP V3: CNAB e PIX em lote [PARCIAL] (simulados) | Nenhum banco ligado de verdade nos sistemas V2 |
| **XBZ** | Promo Gifts V4 [REAL] (catálogo, estoque, imagens) · Promo Supply V2 [REAL, parado desde 04/12] (pedidos e pagamento) | — |
| **Stricker / SPOT** | Promo Gifts V4 [PARCIAL] (sem atualização desde 22/06/2026) · Promo Supply V2 [PARCIAL] (0 pedidos) | — |
| **Asia Import** | Promo Gifts V4 [PARCIAL] (`asia-ingestion`) · Promo Supply V2 [PLANEJADO] | — |
| **Só Marcas** | Promo Gifts V4 [REAL] (site lido via Jina) · Promo Supply V2 [PLANEJADO] | — |
| **Rodonaves** | Loggi Flow V2 [PARCIAL] (várias rotas 403, cotação quebrada) | Só a Rodonaves tinha rastreio no Bitrix (dossiê Bitrix §7) |
| **Melhor Envio** | Loggi Flow V2 [REAL] na rotina, [PARCIAL] na tela (caixa fixa 20×20×20) | — |
| **Lalamove API** | Lalamove V2 [REAL] em código, nunca operou de verdade · Loggi Flow V2 [PARCIAL] (segunda integração, duplicada) | As duas não se falam (dossiê Loggi §6.3; Lalamove §6.2) |
| **Resend** (e-mail) | [REAL]: Champions (código), Gifts, Promo Brindes V1, Brindes Sicoob V2, Loggi, Estoki, Hello, Fuxico, Match, Multiplixe · [PARCIAL], sem chave ou sem uso: Supply, Fast, Lalamove, Visão, DP V3, Sentinela, Task Gifts, Singu | Cada sistema manda o próprio e-mail |
| **Gmail** | Zapp Web V2 [REAL] em código (OAuth do atendente) · Fuxico V2 [REAL] extensão, [PARCIAL] leitura OAuth · Promo Lux V2 [PARCIAL] (0 caixas) | — |
| **IA** (OpenRouter, DeepSeek, Lovable AI, OpenAI…) | OpenRouter: Hello [REAL], Champions [REAL] em código, Supply/Design/Task Gifts [PARCIAL] · DeepSeek: Singu [REAL], Fator X [REAL], Gifts [REAL], DP [PARCIAL] · Lovable AI Gateway: Estoki, Lalamove, Sicoob [REAL]; Lux, Fast, Sentinela, Visão [PARCIAL]; Fator X [QUEBRADA] (a chave nunca existiu) | O desenho põe os agentes no Fator X. Hoje cada sistema chama a IA direto |
| **n8n** | Gifts [REAL] fora do repo (importa fornecedores, envia ao Bitrix) · Lalamove: 8 fluxos "Lalamove LOG" em uso real fora do repo, 7 sem autenticação · Painel Financeiro da VPS [REAL] · Design: fluxos "Artes" na VPS (uso atual NÃO VERIFICADO) · Singu [PARCIAL] · Sentinela V1 [REAL em fev/2026] · Loggi [PLANEJADO] · Finance NÃO VERIFICADO | Grande parte da automação viva está **fora dos repositórios** |
| **Bitrix24** | Ver §4 | — |

### 2.2 Lista completa por sistema

| Sistema | Serviço externo | Para quê | Status | Evidência |
|---|---|---|---|---|
| Brindes Sicoob V2 | Lovable AI Gateway (Gemini/GPT) | 17 funções de IA (mockup, busca semântica/visual, recomendações, Flow, BI, kits) | [REAL] | Brindes_Sicoob_V2 §6 Externas |
| Brindes Sicoob V2 | ElevenLabs | Voz (agente de voz, TTS, transcrição) | [REAL] | Brindes_Sicoob_V2 §3.9, §6 |
| Brindes Sicoob V2 | Resend | E-mails transacionais e avisos de aprovação | [REAL] no código (`RESEND_API_KEY` em produção NÃO VERIFICADO) | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Slack | Avisos de aprovação (alternativa ao e-mail) | [REAL] | Brindes_Sicoob_V2 §6 Saídas |
| Brindes Sicoob V2 | CNPJa | Consulta de CNPJ | [REAL] | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | VirusTotal + scanner Sicoob | Antivírus de upload | [REAL] / [PARCIAL] (scanner depende de terceiro) | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Dropbox | Navegar arquivos curados | [REAL] | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Cloudflare (DNS/WAF, Stream), Sentry | Infraestrutura | Sentry "desligado no build" | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Bitrix24 + n8n / SalesPro | CRM antigo | Em desligamento (desligado 28/11/2026) | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Bling, Sefaz/NF-e, bancos/boleto/PIX, fornecedores, transportadoras, Evolution | — | Não há integração | Brindes_Sicoob_V2 §6 Externas |
| Brindes Web V1 | IndexNow | Indexação de URLs em buscadores (job diário via `pg_net`) | [REAL] desde 02/12/2026 | Brindes_Web_V1 §6 |
| Brindes Web V1 | Lovable (hospedagem `*.lovable.app`) | Produção | [REAL] | Brindes_Web_V1 §1 |
| Brindes Web V1 | Gateway de pagamento (Stripe etc.) | Cobrança de planos | Não existe | Brindes_Web_V1 §6 |
| Cérebro | Qdrant Cloud | Base vetorial (~18.700 trechos) | [PARCIAL]/legado | Cerebro §1, §3 |
| Cérebro | GitHub + Cloudflare Worker/Vectorize | Vault + MCP com 16 ferramentas | [REAL] | Cerebro §1, §3 |
| Departamento Pessoal V3 | Evolution API | WhatsApp para colaboradores, distribuição de holerites | [REAL] 32 logs de mensagem em 01/12 | DP V3 §3.2, §6.3; `whatsapp-send/index.ts:9-12,106` (dossiê Zapp §6.4) |
| Departamento Pessoal V3 | Resend | E-mail de admissão, alertas do DP, relatórios | [PARCIAL] | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | BrasilAPI / ViaCEP | CEP e CNPJ | [REAL] | DP V3 §6.1 |
| Departamento Pessoal V3 | gov.br | Login por SSO | [PARCIAL] uso NÃO VERIFICADO | DP V3 §6.1 |
| Departamento Pessoal V3 | Cloudflare Turnstile | Antirrobô no login | [PARCIAL] | DP V3 §3.2 (`auth-login`) |
| Departamento Pessoal V3 | eSocial, FGTS Digital, DCTFWeb | Obrigações trabalhistas | [PARCIAL] simulados (`ESOCIAL_SIMULATE`), 0 eventos | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Bancos (CNAB, PIX em lote) | Pagamento da folha | [PARCIAL] simulados, sem chamador | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Relógio Henry / AtecSoft (Firebird) | Batidas de ponto | [PARCIAL] 0 lotes; escrita de volta [PLANEJADO] | DP V3 §6.1, §6.3 |
| Departamento Pessoal V3 | Bitrix24 | Puxar departamentos, usuários, cargos | [PARCIAL] nunca rodou | DP V3 §3.5-E |
| Departamento Pessoal V3 | DeepSeek (Flash) | Assistente de IA de RH | [PARCIAL] sem chave responde "não configurado" | DP V3 §3.1; `supabase/functions/_shared/aiProvider.ts:4-17` |
| Departamento Pessoal V3 | OpenAI / AI Gateway | Alertas preditivos de turnover e absenteísmo; imagens de treinamento | [PARCIAL] | DP V3 §3.2 |
| Departamento Pessoal V3 | Slack | Alerta de folha (`folha-metrics`) | [PARCIAL] | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Metabase, Sentry, Prometheus | BI embutido, erros, métricas | [PARCIAL] | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Contabilidade (Domínio/Rubi/AFD) | Exportação da folha e do ponto | [PLANEJADO] | DP V3 §6.3 |
| Estoki V2 | NF-e (XML de entrada) | Leitura local do XML → lotes | [PARCIAL] — sem consulta à SEFAZ; XML não guardado | Estoki §6.2 (`ImportarNFDialog.tsx:64-149`) |
| Estoki V2 | Correios | Rastreio (tela) e cotação (sem chamador) | [PARCIAL] | Estoki §6.2 (`IntegracaoTransportadoras.tsx:104`) |
| Estoki V2 | Jadlog; cotação genérica (inclui "loggi 0,85" fixo) | Cotação de frete | [PARCIAL] — não é cotação real | Estoki §6.2 (`carrier-quote/index.ts:25-37`) |
| Estoki V2 | ViaCEP | `integration-correios` | [PARCIAL] — não publicada | Estoki §3.9 |
| Estoki V2 | Resend (e-mail) | Alerta de divergência ao fornecedor, relatórios agendados | [REAL] — chave NÃO VERIFICADO | Estoki §6.2 (`useDivergencias.ts:165-177`) |
| Estoki V2 | Gateway de IA do Lovable | Previsão de demanda, OCR do scanner, assistente | [REAL] | Estoki §6.2 |
| Estoki V2 | OpenAI | Edges pequenas de IA | [PARCIAL] — não chamadas | Estoki §6.2 |
| Estoki V2 | Mercado Livre, Amazon, iFood, Rappi, SAP, TOTVS | Herança do WMS genérico | [PARCIAL] — fora do negócio | Estoki §6.2 |
| Estoki V2 | Stripe, PIX/boleto (`api.qrserver.com`) | Pagamentos | [PARCIAL] — 0 linhas, fora do papel | Estoki §6.2 |
| Estoki V2 | Slack, WhatsApp, SMS, push | Notificações | [PARCIAL] — stubs, publicação NÃO VERIFICADO | Estoki §6.2 |
| Estoki V2 | AGV (robôs) | `agv-dispatch` | [PARCIAL] — não publicada | Estoki §6.2 |
| Estoki V2 | Bling | — | inexistente (zero ocorrências) | Estoki §6.1 |
| Fast Gravações V2 | Bitrix24 | Ver seção B | ver B | Fast §6 #3 |
| Fast Gravações V2 | Resend (e-mail) | Alertas de rotina, relatórios, manutenção | [PARCIAL] — `RESEND_API_KEY` ausente | Fast §6 #13 |
| Fast Gravações V2 | Gateway de IA do Lovable (gemini-2.5-flash) | Assistente técnico | [PARCIAL] — `LOVABLE_API_KEY` ausente | Fast §6 #14 |
| Fast Gravações V2 | Twilio (WhatsApp/SMS) | Avisos de manutenção | falso — só variável de ambiente, canal simulado (F-011 "parcial") | Fast §6 #15 |
| Fast Gravações V2 | Web Push (VAPID) | Notificações no navegador | [REAL] em código (F-008 "resolvida"; segredos `VAPID_*` presentes); uso NÃO VERIFICADO | Fast §3.2, §6 |
| Fast Gravações V2 | SPOT / Stricker / XBZ | — | inexistente (nem planejado) | Fast §6 #12 |
| Fator X V2 | DeepSeek | LLM padrão das edges (`llm-gateway`) | [REAL] por variável | Fator_X_V2 §1, §6.3 |
| Fator X V2 | HuggingFace | Embeddings, modelos abertos, pergunta em português → consulta no DataHub | [REAL] por variável | Fator_X_V2 §6.3; `datahub-query/index.ts:550` |
| Fator X V2 | OpenAI / Anthropic / Google / OpenRouter (chave por workspace) | Modelos escolhidos por workspace | [PARCIAL]: coluna `key_value` recriada em texto claro | Fator_X_V2 §6.3 |
| Fator X V2 | Lovable AI Gateway | Lido por `crm-enrich`, `kb-translate-article`, `agent-conversational-builder` | [QUEBRADA]: a chave `LOVABLE_API_KEY` nunca existiu no projeto | Fator_X_V2 §6.3 |
| Fator X V2 | Sentry | Erros | [REAL] por variável | Fator_X_V2 §6.3 |
| Fator X V2 | Bitrix24 | Espelho CRM (webhook, REST, OAuth) e criação de negócio/contato/tarefa | [QUEBRADA] (OAuth com 4 falhas, sem refresh; "morto na prática") | Fator_X_V2 §6.1, §8.1 item 4 |
| Fator X V2 | WhatsApp Meta Cloud API / Twilio | Inbound (`whatsapp-webhook`) e envio (`whatsapp-outbound`) | [PARCIAL] | Fator_X_V2 §3.5, §6.1-6.2 |
| Fator X V2 | Z-API / Evolution API | Provedores extras do serviço de saída de WhatsApp | NÃO VERIFICADO pelo dossiê do Fator X (o dossiê do Fator X afirma "nenhuma" Evolution); citado só pelo dossiê do Zapp | Zapp_Web_V2 §(tabela de envios, "Fator X V2"; `Fator_X_V2/src/services/whatsappOutboundService.ts:2-22`); Fator_X_V2 §6.3 |
| Fator X V2 | OpenClaw (gateway self-hosted na VPS) | WhatsApp inbound + autorresposta por agente | [PARCIAL]: trigger posta no projeto errado e engole o erro | Fator_X_V2 §6.1 |
| Fator X V2 | Slack | Eventos, alertas, notificação de agente, DLQ | [PARCIAL] (sem cron) | Fator_X_V2 §6.1-6.2, §8.1 item 5 |
| Fator X V2 | MCPs externos (Bitrix24, n8n, Chrome em `*.workers.dev`) | Ferramentas de agente | [PLANEJADO] ("não trate como infraestrutura do produto") | Fator_X_V2 §6.3 |
| Fator X V2 | Evolution, Bling, Sefaz, bancos, XBZ/Stricker/SPOT/Asia/Só Marcas, transportadoras, Gmail/Resend | — | Nenhuma no repo | Fator_X_V2 §6.3 |
| Fuxico V2 | Gmail (extensão Chrome + OAuth `gmail.readonly`) | Rastrear e-mails enviados pelo vendedor | [REAL] extensão; [PARCIAL] leitura OAuth | Fuxico §6; `gmail-auth/index.ts:25` |
| Fuxico V2 | Bitrix24 | Contato, negócio e atividade "e-mail aberto" | [REAL] pela aba | Fuxico §6 |
| Fuxico V2 | Slack / Microsoft Teams | Alerta de abertura e clique | [REAL] Slack; Teams NÃO VERIFICADO | Fuxico §6 |
| Fuxico V2 | Zapier / webhooks genéricos | Eventos de rastreio | [REAL] | Fuxico §6 |
| Fuxico V2 | Resend | Relatórios agendados (o único envio real de e-mail do sistema) | [REAL] | Fuxico §3.3, §6 |
| Fuxico V2 | Lovable AI | Sugestão de assunto e follow-up | [PARCIAL] após a saída do Lovable NÃO VERIFICADO | Fuxico §3.3, §8 item 7 |
| Fuxico V2 | HubSpot, Salesforce, Pipedrive, RD Station | Anunciados no README | [PLANEJADO] 0 no código | Fuxico §6 |
| Hello V3 | Operadora SIP (Nvoip, Directcall, TotalVoice, genérico, Wavoip) | Tronco de telefonia | [REAL] código; operadora ligada hoje NÃO VERIFICADA | Hello §6; `VoipTrunkFormDrawer.tsx:80-82` |
| Hello V3 | Bitrix24 | Registrar ligação no CRM, importar contatos, usuários e departamentos | [REAL] | Hello §6; `bitrix-api/index.ts:14,131-162` |
| Hello V3 | OpenRouter | IA de 25 edges (resumo, sentimento, coaching, OCR, tradução, chatbot) | [REAL]; uso e custo NÃO VERIFICADO | Hello §6 |
| Hello V3 | ElevenLabs | Transcrição real; agente de voz é stub | [REAL]/[PARCIAL] | Hello §6; `elevenlabs-stub.ts:12-13` |
| Hello V3 | Wavoip | Ligação por WhatsApp | [PARCIAL] fachada | Hello §3.2; `wavoip-call/index.ts` |
| Hello V3 | Microsoft Teams (Graph) | Importar gravações de reunião | [PARCIAL] | Hello §6 |
| Hello V3 | Resend | Alertas de segurança por e-mail | [REAL] | Hello §6 |
| Hello V3 | TURN, ip-api/ipapi.co, HIBP, LDAP | NAT, geobloqueio, senha vazada, diretório | [PARCIAL]/[REAL] | Hello §6 |
| Hello V3 | Sonax | Telefonia pesquisada para o Bitrix | Inexistente no código (só planilha) | Hello §6, §8 item 13 |
| Ideias de Novos Sistemas | Graphify | Memória de contexto dos repos | [REAL] em uso | Ideias_de_Novos_Sistemas §3 |
| Ideias de Novos Sistemas | OmniRoute | Roteador de LLMs | Descartado (removido em 08/10/2026) | Ideias_de_Novos_Sistemas §3 |
| Lalamove V2 | API Lalamove v3 | cotação, pedido, cancelar, trocar motorista, taxa de urgência, webhooks | [REAL] em código; nunca operou de verdade | Lalamove §6.1 |
| Lalamove V2 | UAPI (portal Lalamove) | carteira, extrato, histórico, cupons, frota | [PARCIAL] (0 sessões) | Lalamove §3.5 |
| Lalamove V2 | Mapbox / Google Maps | mapas e geocodificação | [REAL] (62 chamadas Google em 21-22/11) | Lalamove §6.1 |
| Lalamove V2 | Lovable AI | chat de rotas (`route-analyzer`) | [REAL], custo por token | Lalamove §6.1 |
| Lalamove V2 | Resend; SMS (Comtele/Zenvia/Twilio); Slack | avisos e alertas | [PARCIAL]: sem segredos em produção | Lalamove §6.1 |
| Lalamove V2 | Evolution API | WhatsApp a motorista/fornecedor (reserva do canal Zapp) | [PARCIAL]: nada sai (shadow_mode) | Lalamove §6.2; Zapp §6.4 |
| Lalamove V2 | n8n | 8 fluxos de produção (cotação, pedido, status, cancelar, agrupar) ligados ao Bitrix SPA 1690 | em uso real **fora do repo** (conteúdo atual NÃO VERIFICADO); 7 sem autenticação | Lalamove §6.2 |
| Loggi Flow V2 | Rodonaves (RTE) | rastreio, comprovante, cotação, prazo, coleta (criar/reagendar/cancelar), webhook de status | [PARCIAL]: várias rotas 403; cotação quebrada; webhook sem RTE configurada | Loggi §6.1 (`rodonaves-api/index.ts:856-865,1635`; `capabilities.ts:65-200`) |
| Loggi Flow V2 | Melhor Envio | cotação, compra de frete, etiqueta, rastreio, saldo | [REAL] na rotina; [PARCIAL] na tela (caixa fixa 20×20×20) | Loggi §6.1 (`melhor-envio-api/index.ts:115-354`) |
| Loggi Flow V2 | API Lalamove | cotação, pedido, rastreio, webhook | [PARCIAL]: coordenada 0,0; criar pedido sem tela | Loggi §6.1 |
| Loggi Flow V2 | Total Express, Correios, Braspress, Jadlog, Jamef, Frenet, SSW | adaptadores de transportadora | [PLANEJADO] (Worker `braspress-mcp` fora do repo com token de produção e sem senha) | Loggi §6.1 |
| Loggi Flow V2 | Evolution API | cotação por WhatsApp a transportadora; aviso de status ao cliente | [PARCIAL] (flag; 401 provável no gatilho) | Loggi §6.4 |
| Loggi Flow V2 | Resend | relatórios, alertas de segurança | [REAL] | Loggi §6.4 |
| Loggi Flow V2 | OpenAI | ler resposta de cotação em texto | [PARCIAL] ("R$ 1.500" vira R$ 1,50) | Loggi §3.2, §6.4 |
| Loggi Flow V2 | Google Gemini | assistente de IA e previsão de atraso | [PARCIAL] (previsão nunca roda: 401) | Loggi §6.4 |
| Loggi Flow V2 | OpenWeather; Nominatim/Photon/ViaCEP/BrasilAPI; Upstash Redis | clima/risco; endereço→coordenada; cache de cotação | [PARCIAL]; [REAL]; [REAL] no código | Loggi §6.4 |
| Loggi Flow V2 | n8n | 27 fluxos de logística herdados do Bitrix | [PLANEJADO]; cartão na tela sem função | Loggi §6.4 |
| Loggi Flow V2 | HIBP | checar senha vazada | [REAL] no código | Loggi §3.2 |
| Match | Evolution API v2 (instância própria) | WhatsApp a candidatos | [REAL] (mar/2026 "funcional"); `EVOLUTION_API_KEY` como placeholder após saída do Lovable | Match §3.6, §6, §8.4 |
| Match | Resend | E-mail a candidatos + webhook de entrega | [REAL] | Match §3.6, §6 |
| Match | Lovable AI Gateway (Gemini) | Triagem, currículo, aderência, cultura, scorecard (6 edges) | [REAL] no código; após saída do Lovable NÃO VERIFICADO | Match §3.6, §6 |
| Match | LinkedIn, Catho, Indeed, InfoJobs, Vagas.com | Divulgação/importação de vagas | [PARCIAL]/[PLANEJADO] (só front) | Match §6 |
| Match | Google Calendar / Outlook / Slack / Teams | Agenda e avisos | [PARCIAL] (sem edge) | Match §6 |
| Match | GitHub API | Proxy (`github-api`) | não informado no dossiê (só cabeçalho) | Match §3.6 |
| Multiplixe V2 | Lovable AI Gateway | Resumo de playbook, geração de quiz | [REAL] código | Multiplixe §6 |
| Multiplixe V2 | Resend | Alertas de segurança e resumo semanal aos admins | [REAL] código | Multiplixe §6 |
| Multiplixe V2 | Slack / webhooks genéricos | Eventos de aprendizagem | [REAL] código (destinos NÃO VERIFICADOS) | Multiplixe §6 |
| My Place V2 | Webhooks / BI | `integracoes-dispatcher`, `bi-export` | [PARCIAL] | People Hub §3.5, §6 |
| Painel Financeiro da VPS (fora do V2) | n8n + Bling (3 contas) | emissão real de NF (workflow `kfNhnBZZ50ITnlqk`) | [REAL], fora do repo | Finance §1, §6 (FI-35) |
| People Hub V2 | Provedor de e-mail e de IA (não informado no dossiê) | `send-email`, `analyze-sentiment` | [PARCIAL] | People Hub §3.2, §6 |
| Promo Brindes Premium V1 | Webhook de receptor comercial (não escolhido) | Entrega de briefing | [PLANEJADO]/desligado | Promo_Brindes_Premium_V1 §6 |
| Promo Brindes V1 | Resend | E-mail ao cliente e alerta ao comercial; webhook de entrega (Svix) | [REAL] (`RESEND_API_KEY` presente em produção) | Promo_Brindes_V1 §3.2, §6 |
| Promo Brindes V1 | WhatsApp Cloud API (Meta) | Cópia do orçamento ao cliente (template `confirmacao_orcamento_promo_brindes`) | [PARCIAL]: `WHATSAPP_*` ausentes em produção | Promo_Brindes_V1 §6 |
| Promo Brindes V1 | Vercel Analytics / Speed Insights | Funil do site | [REAL] | Promo_Brindes_V1 §6 |
| Promo Champions V2.1 | Evolution API (instância `wpp2` na VPS) | WhatsApp de proposta e mensagens; respostas por `whatsapp-inbound-webhook` | [PARCIAL] — 0 credenciais, 0 mensagens | Champions §6.5, `send-multichannel-message/index.ts:143-171,309-377` |
| Promo Champions V2.1 | Twilio | Discador, click-to-call, WhatsApp/SMS por credencial do vendedor | [PARCIAL] — 0 gravações | Champions §3.2, §6.8 |
| Promo Champions V2.1 | Meta Cloud API, Z-API | Provedores alternativos de WhatsApp | [PARCIAL] — sem credencial | Champions §3.2, §6.5 |
| Promo Champions V2.1 | Resend | E-mail de proposta, alertas, churn, relatórios, e-mail em massa | [REAL] código | Champions §6.6, `send-transactional-email/index.ts:234-273` |
| Promo Champions V2.1 | ElevenLabs | Voz (TTS/STT) | [PARCIAL] | Champions §3.2, §6.8 |
| Promo Champions V2.1 | Lovable AI Gateway / OpenRouter | IA (previsão, perguntas em linguagem natural, coaching) | [REAL] código | Champions §6.8 |
| Promo Champions V2.1 | Zendesk / Intercom / Freshdesk | Importar chamados de suporte | [PARCIAL] (146 de teste) | Champions §6.8, `helpdesk-sync/index.ts:184-195` |
| Promo Champions V2.1 | Slack | Aviso de orçamento convertido em venda | [PARCIAL] — só se `SLACK_WEBHOOK_URL` existir | Champions §6.8, `notify-quote-conversion/index.ts:265-266` |
| Promo Champions V2.1 | Bitrix24 | Sync de empresas e negócios | [REAL] (ainda ligado) | Champions §6.7 |
| Promo Champions V2.1 | n8n | Só aparece como tipo de conexão no painel | [PARCIAL] | Champions §6.8, `AdminConexoesPage.tsx:104` |
| Promo Champions V2.1 | Provedor de assinatura digital | Tela `/assinatura-digital` | NÃO VERIFICADO (provedor não identificado) | Champions §3.1 |
| Promo Design V2 | OpenRouter (IA) | Remover fundo, sugerir posição, OCR, inferir guia de marca, imagens e vídeos | [PARCIAL] — `OPENROUTER_API_KEY` ausente em produção | Design §6.3 (`_shared/ai.ts:17-19`) |
| Promo Design V2 | Sentry | Erros do front | [PARCIAL] — só com `VITE_SENTRY_DSN` (NÃO VERIFICADO na Vercel) | Design §6.3 (`main.tsx:9-14`) |
| Promo Design V2 | Gotenberg (VPS) | PDF da O.S. (hoje jsPDF no navegador) | [PLANEJADO] | Design §6.3 |
| Promo Design V2 | Bitrix24 (via n8n da VPS) | Ver seção B | ver B | Design §6.2, §9 |
| Promo Design V2 | Evolution, Gmail/Resend, Bling, bancos, transportadoras, fornecedores | — | nenhuma no código | Design §6.3 |
| Promo Finance V2 | Asaas | boleto, PIX, antecipação, webhook | [PARCIAL]: sandbox, 0 linhas | Finance §6 (`asaas-proxy/index.ts:44`) |
| Promo Finance V2 | Bling v3 | NF-e, pedidos, contas | [PARCIAL]: 0 linhas | Finance §6 (`bling-proxy/index.ts:23`) |
| Promo Finance V2 | SEFAZ | NF-e recebidas (DF-e) e manifestação; emissão própria é simulador | [PARCIAL] (sem certificado) | Finance §6 |
| Promo Finance V2 | CNPJá | dados do CNPJ na análise de crédito | [REAL] | Finance §6 |
| Promo Finance V2 | Open Finance (BB/Itaú/Bradesco) | extrato | [PARCIAL] (sandbox, 0 consentimentos) | Finance §6 |
| Promo Finance V2 | Banco Inter, Sicoob, Cresol, Transfeera, Celcoin | boleto/PIX/extrato por API | [PLANEJADO] | Finance §6 |
| Promo Finance V2 | Escavador / Serasa | consulta de crédito automática | [PLANEJADO] (D33/FI-04) | Finance §6 |
| Promo Finance V2 | Evolution API | WhatsApp de cobrança e IA proativa | NÃO VERIFICADO em produção | Finance §6 |
| Promo Finance V2 | n8n | `n8n-dispatch` / `n8n-callback` | NÃO VERIFICADO se há workflow ligado | Finance §6 |
| Promo Finance V2 | VINDI | — | não existe no código | Finance §6 |
| Promo Gifts V4 | XBZ | Catálogo, estoque, imagens (API + site) | [REAL] | Gifts §3.2 |
| Promo Gifts V4 | Spot / Stricker | Catálogo e estoque (webservice XML) | [PARCIAL] — sem atualização desde 22/06/2026 | Gifts §3.2 (R4c) |
| Promo Gifts V4 | Só Marcas | Catálogo e estoque (site com login, via Jina) | [REAL] | Gifts §3.2 |
| Promo Gifts V4 | Asia Import | Catálogo (edge `asia-ingestion`) | [PARCIAL] | Gifts §3.2 |
| Promo Gifts V4 | n8n (`n8n.atomicabr.com.br`) | Importação dos fornecedores e envio ao Bitrix | [REAL] (fora do repo; "XBZ - GESTÃO DE PRODUTOS" falhando em 11/2026, NÃO VERIFICADO hoje) | Gifts §3.2, §6.5 |
| Promo Gifts V4 | Bitrix24 (via n8n) | Negócio do orçamento | [REAL] (legado) | Gifts §6.3 |
| Promo Gifts V4 | SalesPro (`SALESPRO_WEBHOOK_URL`) | Envio de orçamento | [PARCIAL] — dormente | Gifts §6.3 |
| Promo Gifts V4 | CNPJá | Consulta de CNPJ | [REAL] | Gifts §6.7 |
| Promo Gifts V4 | Resend | E-mails do sistema (login, relatórios) | [REAL] | Gifts §6.7 |
| Promo Gifts V4 | Cloudflare (Turnstile, Images) | Proteção de login e imagens | [REAL] | Gifts §6.7 |
| Promo Gifts V4 | VirusTotal | Verificar arquivos enviados | [REAL] | Gifts §6.7 |
| Promo Gifts V4 | ElevenLabs | Agente de voz | [REAL] | Gifts §6.7 |
| Promo Gifts V4 | DeepSeek (Flash) e outros provedores de IA | Assistente de mockup e demais IAs | [REAL]; provedor por edge NÃO VERIFICADO | Gifts §6.7 |
| Promo Gifts V4 | Jina | Leitura do site da Só Marcas | [REAL] | Gifts §6.7 |
| Promo Gifts V4 | Sentry | Alertas de falha | [PARCIAL] | Gifts §6.7 |
| Promo Gifts V4 | Dropbox | Listar arquivos | [PARCIAL] | Gifts §6.7 |
| Promo Gifts V4 | MCP (agentes de IA) | Expor orçamentos e pedidos | [REAL] técnico | Gifts §6.7 |
| Promo Hub (monorepo A) | Bitrix24, Evolution API, ElevenLabs | OAuth/sync, WhatsApp, voz | [PARCIAL] abandonado | Promo_Hub §6 |
| Promo Lux V2 | Raspador Google Maps próprio (Omkar, `gmaps.atomicabr.com.br`) | Captar empresas | [PARCIAL] — 24.919 execuções, `scrape_results` = 0 | Lux §6.1 |
| Promo Lux V2 | Google Places API (New) | Alternativa oficial | [PARCIAL] — desligada por flag | Lux §6.1 |
| Promo Lux V2 | CNPJá | Dados da Receita | [PARCIAL] — nunca enriqueceu | Lux §6.1 |
| Promo Lux V2 | Lusha (API + cookie) | Decisores | [PARCIAL] — 12 contatos | Lux §6.1 |
| Promo Lux V2 | LeadContact (cookie) | E-mail e telefone do decisor | [PARCIAL] | Lux §6.1 |
| Promo Lux V2 | Apollo.io | Decisores (complemento) | [PARCIAL] | Lux §6.1 |
| Promo Lux V2 | HikerAPI / Apify / BrightData | Instagram | [PARCIAL] — fila vazia; Apify não configurado | Lux §6.1 |
| Promo Lux V2 | Lovable AI Gateway (Gemini 2.5 Flash) | Agente IA, extração, notas | [PARCIAL] | Lux §6.1 |
| Promo Lux V2 | Gmail / Outlook (OAuth) | Enviar campanhas e ler respostas | [PARCIAL] — 0 caixas | Lux §6.1 |
| Promo Lux V2 | HubSpot | Enviar empresas | [PARCIAL] | Lux §6.2 |
| Promo Lux V2 | Bitrix24 | Contatos do Oráculo | [PARCIAL] | Lux §6.2 |
| Promo Lux V2 | Mapbox / Leaflet | Mapa | [REAL] | Lux §6.1 |
| Promo Lux V2 | Cofre self-hosted (`supabase.atomicabr.com.br`) | Guardar cookies | [REAL] código (`vault-cookie-health`) | Lux §3.3 |
| Promo Lux V2 | PhantomBuster | Raspagem LinkedIn | [PLANEJADO] (só estudo) | Lux §6.1 |
| Promo Supply V2 | XBZ (`api.minhaxbz.com.br:5001`) | Sincronizar pedidos e detectar pagamento (cron 30 min) | [REAL, parado desde 04/12 15:57 UTC] — 21 falhas; `xbz-api-fetch` publicada à mão, sem código no repo | Supply §3.2, §6 |
| Promo Supply V2 | SPOT / Stricker (`ws.spotgifts.com.br` + portal) | Pedidos via API e login-robô no portal | [PARCIAL] — `spot_pedidos` 0; risco de bloqueio do robô | Supply §3.2, §6 |
| Promo Supply V2 | Asia Import, Só Marcas | Compras | [PLANEJADO] — só documentação no servidor | Supply §6 |
| Promo Supply V2 | OpenRouter (Gemini) | IA: leitura de NF, negociação, risco de fornecedor, compra guiada | [PARCIAL] — IA real | Supply §3.2, §6 |
| Promo Supply V2 | Resend (e-mail) | Cobrança de cotação ao fornecedor | [PARCIAL] — sem `RESEND_API_KEY`, e-mail não sai | Supply §3.2, §6 |
| Promo Supply V2 | Slack | Avisos | [PARCIAL] | Supply §6 |
| Promo Supply V2 | Banco Inter | Alvo `inter` no outbox | [PARCIAL] — sem produtor | Supply §6 |
| Promo Supply V2 | SEFAZ | Validação de NF de fornecedor com retry | [PARCIAL] | Supply §6 |
| Promo Supply V2 | ERP genérico, PunchOut (cXML), SCIM 2.0 | Sincronização, catálogo do fornecedor, provisionamento | [PARCIAL] — nenhum ERP configurado; PunchOut sem handshake real | Supply §3.2, §6 |
| Promo Supply V2 | Web Push | Notificações no navegador | não informado no dossiê | Supply §3.3 |
| Sales Machine V1 | Unipile / PhantomBuster | LinkedIn / Instagram | [PARCIAL] — stub sem chaves | Sales Machine §6 |
| Sales Machine V1 | Lovable OAuth | Login social | [REAL] | Sales Machine §6 |
| Sales Machine V1 | Webhook externo de alertas | Alertas operacionais assinados | [REAL] código | Sales Machine §6, `alert-sweep.ts:167-174` |
| Sentinela V2 | Slack | Alertas de violação, resumo semanal, MTTR | [REAL] 504 eventos até 11/08/2026 | Sentinela §6 |
| Sentinela V2 | Meta Cloud API ou Evolution API | WhatsApp de alerta aos gestores | [REAL] 483 mensagens até 11/08/2026 | Sentinela §3.3, §6 |
| Sentinela V2 | Resend | Reset de senha, novo dispositivo | [PARCIAL] | Sentinela §6 |
| Sentinela V2 | Firebase FCM | Push no celular | [PARCIAL] | Sentinela §6 |
| Sentinela V2 | Lovable AI Gateway | OCR de capturas de tela (DLP) | [PARCIAL] | Sentinela §3.3, §6 |
| Sentinela V2 | Mapbox, TURN (WebRTC) | Mapa, visão ao vivo | [PARCIAL] | Sentinela §6 |
| Sentinela V2 | SIEM (Splunk/Sentinel/CEF) | Eventos de segurança | [PARCIAL] sem gatilho | Sentinela §3.3, §6 |
| Sentinela V2 | n8n + Gemini + Google Drive + Bitrix24 (V1) | PDF diário por colaborador para a diretoria | [REAL em fev/2026]; hoje NÃO VERIFICADO | Sentinela §2, §6 |
| Singu V2 | DeepSeek | IA de cerca de 33 edges (antes era a Lovable AI) | [REAL]; segredo em produção NÃO VERIFICADO | Singu §3.5, §6.4 |
| Singu V2 | ElevenLabs | Voz (TTS e transcrição) | [REAL]; segredo NÃO VERIFICADO | Singu §6.4 |
| Singu V2 | Firecrawl / EnrichLayer (LinkedIn) | Raspagem de site e perfil do LinkedIn | [PARCIAL] | Singu §6.4 |
| Singu V2 | Evolution API (instância `wpp2`) | Entrada (`evolution-webhook`) e saída (`evolution-api`, `smart-notify`) de WhatsApp | [PARCIAL] instância "connecting"; faltam `EVOLUTION_API_KEY` e `EVOLUTION_INSTANCE_NAME` | Singu §6.1, §6.4; `_docs/EVIDENCIA-WHATSAPP-INGESTAO-25-11-2026.md` |
| Singu V2 | Twilio | SMS | [PARCIAL] o insert falha (MKT-002) | Singu §3.6, §6.4 |
| Singu V2 | Resend | E-mail transacional | [PARCIAL] | Singu §6.4 |
| Singu V2 | Bitrix24 | Carga inicial, webhook de ligação, envio manual de empresa/contato | [PARCIAL] | Singu §6.1, §6.2 |
| Singu V2 | n8n | Lux Intelligence; histórico de importação de CNPJ e de redes sociais | [PARCIAL] | Singu §6.1, §6.4 |
| Singu V2 | Receita Federal via BigQuery (`basedosdados.br_me_cnpj`) | Enriquecimento de CNPJ de cerca de 20 mil empresas | [REAL] histórico, parado desde 28/02 | Singu §6.1, §6.5 |
| Singu V2 | Nominatim / ipapi / Leaflet | Mapa e geolocalização, chamados direto do navegador | [REAL] sem proxy | Singu §6.4 |
| Singu V2 | Lusha, LeadContact, PhantomBuster, BigQuery, Bling, Mapbox, XBZ, SPOT, Rodonaves, Lalamove, Comtele | Edges **externas** hospedadas no projeto do Singu (23 sem JWT); sem código no repo | Uso NÃO VERIFICADO | Singu §3.8, §6.4; `docs/agentes/edges-externas.md` |
| Singu V2 | Apollo, BrasilAPI, ReceitaWS, CNPJá, BCB Olinda | Enriquecimento automático de CNPJ (SI-05) | [PLANEJADO] 0 ocorrências no código | Singu §6.4 |
| Singu V2 | Proxycurl, Stripe, GitHub, Slack, PagerDuty | Prometidos em docs | [PLANEJADO] | Singu §6.4 |
| Task Gifts V2 | OpenRouter | Coach de IA, curso por IA, quiz, churn, recomendação, risco de resgate | [PARCIAL] depende da lista liberada no front (NÃO VERIFICADO) | Task Gifts §3.5, §6.3 |
| Task Gifts V2 | Web Push (VAPID) | Push de campanha e segurança | [PARCIAL] 0 inscrições | Task Gifts §6.3 |
| Task Gifts V2 | Resend | E-mail de novo aparelho | [PARCIAL] secret NÃO VERIFICADO | Task Gifts §6.3 |
| Task Gifts V2 | Slack | Alertas críticos e digest | [PARCIAL] opcional | Task Gifts §6.3 |
| Task Gifts V2 | Upstash Redis, Sentry, Google OAuth (Lovable) | Rate limit, erros, login | NÃO VERIFICADO | Task Gifts §6.3 |
| Tributus | CNPJá | onboarding da empresa | [REAL] no código | Tributus §4 |
| Visão V2 | SiliconFlow / Lovable AI Gateway (Gemini 1.5 Flash) | IA de visão (rosto, placa, EPI, comportamento) | [PARCIAL] | Visão §3.2, §6; `_shared/visionProvider.ts:34-86` |
| Visão V2 | Replicate (InsightFace) | Trilha alternativa de reconhecimento facial | [PLANEJADO] sem credencial | Visão §3.2, §6 |
| Visão V2 | MediaMTX (VPS) | Vídeo ao vivo (RTSP → HLS/WebRTC) | [PARCIAL] | Visão §1, §6 |
| Visão V2 | Telegram | Alertas e relatório de jornada | [PARCIAL] sem credencial em produção | Visão §6 Saídas |
| Visão V2 | Resend | Alertas por e-mail | [PARCIAL] sem credencial em produção | Visão §6 Saídas; `send-alert-notification/index.ts:94,122-137` |
| Visão V2 | Evolution API (padrão) | Alertas por WhatsApp | [PLANEJADO] sem credencial | Visão §6 Saídas; `send-alert-notification/index.ts:226-243` |
| Visão V2 | Cloudflare R2 / AWS S3 Glacier | Arquivo de mídia em camadas | [PLANEJADO] sem objetos | Visão §3.2, §6 |
| Visão V2 | Mapbox | Mapa de câmeras | [PARCIAL] | Visão §6 |
| Visão V2 | Prometheus/Grafana/Alertmanager | Observabilidade | [PARCIAL] | Visão §6 Saídas |
| Visão V2 | Central de monitoramento 24h (SIA DC-09/Contact ID) | Despacho de alarmes | [PLANEJADO] dormente | Visão §6 Saídas |
| Visão V2 | Google/Apple OAuth (via Lovable) | Login | [REAL] (tela `/auth`) | Visão §3.1, §5 |
| Zapp Web V2 | Evolution GO (Hostinger, instância `PRINCIPAL`) | Receber e enviar WhatsApp | [REAL] | Zapp §6.1; `docs/agentes/evolution-go.md:5-12` |
| Zapp Web V2 | Gmail (Google OAuth) | E-mail do atendente: sincronização, envio, webhook | [REAL] código; número de contas NÃO VERIFICADO | Zapp §6.5 |
| Zapp Web V2 | Resend | `send-email` (edge órfã) | [PARCIAL] | Zapp §3.3 |
| Zapp Web V2 | Bitrix24 | Lead a partir da conversa, sincronizar contatos, gravação de chamadas | [PARCIAL] falta `BITRIX_WEBHOOK_URL` | Zapp §6.5; `bitrix-api/index.ts:6-14` |
| Zapp Web V2 | Meta Cloud API (WhatsApp oficial) | Webhook `whatsapp-webhook` | [PARCIAL] NÃO VERIFICADO se há conexão | Zapp §6.5 |
| Zapp Web V2 | Meta CAPI | Conversões de anúncio | [PARCIAL] menu "Em Desenvolvimento" | Zapp §6.5 |
| Zapp Web V2 | ElevenLabs | TTS, STT, troca de voz, efeitos | [REAL] código | Zapp §6.5 |
| Zapp Web V2 | Provedores de IA (Gemini, GPT etc.) | Copiloto, resumos, classificação | [REAL] com falhas de orçamento (77% de falhas antes da PR #3544) | Zapp §3.2 D, §6.5 |
| Zapp Web V2 | Mapbox | Mapa de contatos | [REAL] | Zapp §6.5 |
| Zapp Web V2 | SMS (SMSDev) | Reserva quando o WhatsApp falha | [PLANEJADO] | Zapp §6.5 |
| Zapp Web V2 | Asaas | Requisito de 2024 | [PLANEJADO]/não feito | Zapp §8 item 11 |
| hermes-promo | Slack, DeepSeek, MCPs Portainer/Supabase/GitHub/Cloudflare | Bot de infraestrutura | não informado no dossiê (só identificação) | hermes-promo (`README.md:1-30`) |

---

## 3. Malha-alvo: eventos que precisam existir do pedido à entrega

Pelo desenho de 06/12, o **Champions é o dono do pedido**. Os outros sistemas **recebem dele e devolvem status**, e toda
mensagem sai pelo **Zapp Web V2**. A tabela lista, na ordem do fluxo, os eventos necessários para isso funcionar sem
Bitrix.

**Existe hoje?**
- **sim** = produtor e consumidor ligados em código;
- **parcial** = existe só dentro de um sistema, só de um lado, ou quebrado;
- **não** = nenhum código.

Os nomes seguem os dos planos e do código quando existem.

| # | Evento | Produtor (dono) | Consumidores | Existe hoje? | O que falta | Fonte |
|---|---|---|---|---|---|---|
| 1 | `lead.criado` (site, telefone, e-mail, WhatsApp) | Singu V2 (recebe de Promo Brindes V1, Hello V3, Zapp Web V2) | Promo Champions V2.1 | não | Site: webhook comercial não configurado, pedido de orçamento só vai por e-mail. Hello: lead ainda vai ao Bitrix (`CRM_CREATE=1`). Zapp: ZA-21 planejado | Promo Brindes V1 §6, §8; Hello §6; Zapp §6.5 |
| 2 | `empresa.icp_captada` | Promo Lux V2 | Singu V2 (rodízio "não ativado") | não | LX-01 não iniciado; o Lux guarda `companies` próprio | Lux §6.2, §8; Singu §8.5 |
| 3 | `empresa.criada` / `cliente.atualizado` / `contato.*` / `responsavel.alterado` | Singu V2 | Champions, Gifts, Zapp, Hello, Finance, Loggi, Fator X, Sentinela | não (como evento) | Outbox SI-02. Hoje Gifts e Zapp leem o banco do Singu direto [REAL]; Champions, Hello, Loggi e Finance usam cadastro próprio | Singu §6.3, §8.3 |
| 4 | `orcamento.criado` / `quote.sent` | Promo Gifts V4 | Promo Champions V2.1 | parcial (quebrado) | Apontar para o banco atual do Champions; mandar o orçamento com itens; escolher a porta oficial (A, B ou C) | Gifts §6.1; Champions §6.1, §8.1-2 |
| 5 | `layout.solicitado` (O.S. de criação) | Gifts V4 / Champions V2.1 | Promo Design V2 | não | DE-08 / GI-11 | Design §6.1 |
| 6 | `mockup.aprovado` (pelo cliente) | Promo Design V2 | Champions, Gifts | parcial | O link público grava `approval_tokens`, mas não avisa ninguém | Design §4.2 |
| 7 | `orcamento.enviado` (ao cliente) | Promo Champions V2.1 → Zapp Web V2 | Cliente; Fuxico (rastreio) | parcial | O e-mail sai pelo Resend [REAL]. O WhatsApp sai direto pela Evolution `wpp2`, sem credencial. Nada passa pelo Zapp | Champions §6.5-6.6; Zapp §6.4 |
| 8 | `orcamento.aprovado` (pelo cliente, por e-mail) | Promo Champions V2.1 | Gifts (status), Finance, Supply | parcial | Hoje a aprovação é um clique do vendedor; não há aprovação por e-mail. O retorno ao Gifts (`quote_status_changed`) é provavelmente recusado | Champions §6.6, §8.5; Gifts §6.2 |
| 9 | `pedido.criado` / `pedido.formalizado` | Promo Champions V2.1 | Finance (conta a receber), Supply, Design, Estoki, Loggi (planejar frete), Singu (`registrar_pedido_erp`), Gifts (`order_created`) | parcial | Só o Supply recebe, um evento por item, com 284 parados em triagem e a ordem D12 de pausar. O Gifts não recebe `order_created`. O Singu tem a função pronta e sem chamador | Champions §6.3; Supply §6; Singu §6.1; Finance FI-21; Loggi LO-01 |
| 10 | `credito.solicitado` | Promo Champions V2.1 | Promo Finance V2 | **sim** | Só cobre a 1ª venda; cliente recorrente com restrição não passa | Champions §6.2; Finance §6 |
| 11 | `credito.decidido` | Promo Finance V2 | Promo Champions V2.1 | **sim** | Reprovado não tem fluxo: o vendedor decide fora do sistema | Champions §6.2, §8.6; Finance §4.1 |
| 12 | `os.aberta` (`pedido.item.criado`) | Promo Champions V2.1 | Promo Design V2 | não | DE-02; as rotinas de entrada no Design não existem | Design §6.1, §8 |
| 13 | `os.fechada` (`os.closed`) | Promo Design V2 | Fast Gravações V2, Supply, Champions | parcial | Ao Fast [REAL], mas sem arte, mockup, cores e nº do pedido. Ao Supply: desligado desde 03/12. Ao Champions: não | Design §6.2; Fast §6 |
| 14 | `os.aprovada_compras` | Promo Supply V2 | Promo Design V2 | não | DE-17 (regra: material fabricado precisa da O.S. antes da compra) | Design §6.1 |
| 15 | `compra.emitida` / `compra.criada` | Promo Supply V2 | Champions, Estoki (previsão de chegada) | não | SU-05/SU-40; a outbox do Supply está vazia | Supply §6; Estoki §6.1 |
| 16 | `pagamento.solicitado` | Promo Supply V2 | Promo Finance V2 | não | SU-27 / FI-10. Hoje um gatilho interno cria o pagamento no próprio Supply | Supply §4.3; Finance §6 |
| 17 | `pagamento.efetuado` | Promo Finance V2 | Promo Supply V2 | não | FI-14 | Supply §4.4; Finance §6 |
| 18 | `compra.coleta_autorizada` | Promo Supply V2 | Loggi Flow V2 (coleta externa), Lalamove V2 (interna) | não | SU-29 | Supply §6; Loggi §7.1; Lalamove §6.2 |
| 19 | `corrida.solicitada` / `corrida.status` | Loggi Flow V2 ↔ Lalamove V2 | Lalamove, Loggi, Champions | não | LA-01 / LA-06. Hoje as duas integrações com a Lalamove são separadas | Loggi §6.3; Lalamove §6.2 |
| 20 | `coleta.realizada` | Loggi Flow V2 (Lalamove sempre via Loggi) | Estoki V2 (cria o recebimento) | não | LO-15 / ES-01. Hoje só muda um status interno do Loggi | Loggi §7.1; Estoki §6.1 |
| 21 | `recebimento.conferido` (com divergência/devolução) | Estoki V2 | Supply, Champions | parcial | O estado existe só dentro do Estoki. SU-30 / ES-05 não feitos; divergência vai por e-mail manual ao fornecedor | Estoki §3.3, §4.1, §6.1 |
| 22 | `triagem.ok` | Estoki V2 | Fast (liberar gravação), Finance (2ª parcela ao fornecedor), Supply, Champions | não | ES-08. Aprovar na triagem não muda o lote nem avisa ninguém | Estoki §3.3, §6.1 |
| 23 | `gravacao.iniciada` / `gravacao.piloto` / `gravacao.perdas` | Fast Gravações V2 | Champions (vendedor), Supply (reposição) | não | FA-05 / FA-06 / FA-14. A peça piloto não existe como estado | Fast §8.2 |
| 24 | `gravacao.concluida` | Fast Gravações V2 | Champions, Estoki | parcial | Só interno: cria a tarefa de embalagem. Nada sai do Fast | Fast §4.2 |
| 25 | `manuseio.concluido` | Fast Gravações V2 | Estoki V2 (expedição), Champions | parcial | Só interno: cria a remessa; 0 tarefas | Fast §4.2, §4.4; Estoki §6.1 |
| 26 | `nf.autorizada` | Promo Finance V2 | Estoki (libera a expedição), Loggi (despacho), Champions | não | FI-37 / ES-04. No V2 a emissão é simulador; a NF real sai do Painel da VPS (n8n + Bling) | Finance §1, §8.1; Estoki §7 |
| 27 | `frete.cotado` / `frete.selecionado` | Loggi Flow V2 | Finance (NF), Champions, Gifts (no orçamento), Lalamove | parcial | A cotação existe dentro do Loggi, mas a escolha não grava na entrega nem avisa ninguém. Gifts → Loggi (`/freight-quote`) só existe em documento | Loggi §4.3, §7.2; Gifts §3.7 |
| 28 | `romaneio.pronto` | Estoki V2 | Loggi Flow V2 (coleta com peso real) | não | ES-17 / LO-03 | Estoki §6.1; Loggi §6.3 |
| 29 | `pedido.despachado` | Loggi Flow V2 | Champions, cliente via Zapp | parcial | O status existe e tenta avisar o cliente pela Evolution direta, não pelo Zapp ([PARCIAL]). Não chega ao Champions | Loggi §6.3; Zapp §6.4 |
| 30 | `pedido.entregue` (com comprovante) | Loggi Flow V2 / Lalamove V2 / Estoki V2 | Champions (pós-venda), Finance (prazo de cobrança) | parcial | Existe só dentro de cada um (`entregue`, `COMPLETED` + foto, romaneio `entregue`). Nada sai | Loggi LO-21; Lalamove LA-06; Estoki §4.11 |
| 31 | `titulo.emitido` / `titulo.pago` | Promo Finance V2 | Promo Champions V2.1 | não | A baixa em `contas_receber` é só interna | Finance §3.2 |
| 32 | `comissao.apurada` | Promo Champions V2.1 | Promo Finance V2 (pagar), DP V3 (premiações) | não | O Champions calcula a comissão internamente, só na venda "ganha". O Finance não tem tabela de comissão (D10) | Champions §4.6; Finance §6; DP §7 |
| 33 | `pedido.cancelado` / `pedido.alterado` | Promo Champions V2.1 | Design, Supply, Fast, Estoki, Loggi, Lalamove | não | DE-21/22, SU-21, FA-12/13, ES-21, LO-27/28, LA-11 | Design §6.1; Fast §8.2; Lalamove §6.2 |
| 34 | `mensagem.status` (entregue, lido, resposta) | Zapp Web V2 (gateway) | Sistema que pediu o envio (Supply, Lalamove, Loggi…) | não | Gateway de mensagens: 102 etapas planejadas, 0 feitas; a `public-api` responde 410 | Zapp §6.3 |
| 35 | `conversa.encerrada` (interação no contato) | Zapp Web V2 | Singu V2 | parcial (quebrado) | 474 itens parados: faltam 2 segredos. O encerramento pela tela também está quebrado | Zapp §4.7, §6.2 |
| 36 | `ligacao.finalizada` | Hello V3 | Singu V2 (registro no contato), Champions | não | HE-02 / SI-10. Hoje só vai ao Bitrix | Hello §4, §6 |
| 37 | `email.aberto` / `email.clicado` | Fuxico V2 | Champions, Supply | parcial | Sai só para o Bitrix, o Slack e webhooks genéricos (há receptor no Sales Machine) | Fuxico §6; Sales Machine §3 |
| 38 | `pedido_portal.criado` (pedido consolidado da cooperativa) | Brindes Sicoob V2 | Promo Champions V2.1 | não | Não está nem no plano de 100 etapas do Sicoob. Hoje o portal faz arte, pagamento, NF e envio à mão | Brindes Sicoob §2, §8.1 |
| 39 | `colaborador.criado` / `colaborador.atualizado` / `colaborador.desligado` | Departamento Pessoal V3 | Todos (Fator X, Hello, Visão, Sentinela, Task Gifts, Multiplixe, Zapp, Champions) | parcial | `disparo-webhooks` existe com 0 assinantes. O Sentinela lê uma view do DP sem agendamento. O Fator X lê um banco de RH antigo. O desligamento não revoga acessos em outros sistemas | DP §4.6, §6.2; Sentinela §6; Fator X §6.1 |

**Contagem:** dos 39 eventos, **2 existem** (10 e 11), **15 existem pela metade** (4, 6, 7, 8, 9, 13, 21, 24, 25, 27, 29,
30, 35, 37, 39) e **22 não existem**.

**Leitura para o dono:** o caminho crítico é a espinha **4 → 9 → 12/13 → 15 → 20/22 → 24/25 → 26 → 29/30**. Enquanto ele
não existir, o Champions não mostra em que etapa o pedido está, e o Bitrix24 (ou a planilha) continua sendo o lugar
onde a operação acontece.

---

## 4. Pontes que ainda falam com o Bitrix24 e precisam ser desligadas

**Contexto (dossiê Bitrix24 §6):**
- O dono decidiu aposentar o Bitrix em modo "arquivo só-leitura". Nada migra como dado de processo.
- Em 06/12, 10 repositórios ainda tinham funções que falam com o Bitrix: Champions, Gifts, Singu, Lux, Zapp, Finance,
  Fast, Loggi, Lalamove e DP V3. Supply, Estoki, Design, Task Gifts e Visão não têm nenhuma, segundo o dossiê Bitrix.
- O plano de desligamento registra que **"um script cria negócios a cada 2 s"**. A origem está a descobrir entre Zapp,
  Champions e Gifts ([D13 BX-04/BX-05]).
- O Bitrix tem **21 webhooks de saída para o n8n** ([D13]).

**Ordem sugerida pelos próprios dossiês:**
1. **Primeiro, as que escrevem de verdade:**
   - Champions: `bitrix24-sync`, de hora em hora, nos dois sentidos.
   - Gifts: `sync-quote-bitrix` → n8n.
   - Hello: registro de ligação e lead.
   - Fuxico: atividade "e-mail aberto".
   - Fast: tenta escrever a cada mudança de status e falha.
2. **Antes de desligar, pôr o substituto no lugar:**
   - **Hello:** o Bitrix é a única saída dele. Sem o HE-02 (Hello → Singu/Champions), ele fica isolado (Hello §6).
   - **Lalamove:** a operação real de corridas roda no SPA 1690 do Bitrix com 8 fluxos n8n fora do repositório
     (Lalamove §6.2, §7).
   - **Leads:** telefonia e e-mail ainda criam cerca de 17 leads por dia útil no Bitrix (Bitrix §1).
3. **Por último, as que estão mortas ou sem chave:** só apagar o código e as tabelas `bitrix_*` vazias. Decisão do dono
   nos passos de remoção do Sicoob (Brindes Sicoob §8.5).

| Sistema | Ponte (função ou fluxo) | Sentido | O que mexe no Bitrix | Status hoje | Evidência |
|---|---|---|---|---|---|
| Promo Champions V2.1 | `bitrix24-sync` (cron `17 * * * *`) + `bitrix24-oauth` | lê e escreve | Empresas ↔ `clients`/`icp_data`; negócios ↔ `sales` | [REAL] (ligado, tokens OAuth no banco) | Champions §6.7, `bitrix24-sync/index.ts:333-923,1102-1114` |
| Promo Gifts V4 | `sync-quote-bitrix` → n8n (`N8N_QUOTE_WEBHOOK_URL`) | escreve | Cria negócio com link do PDF (válido 7 dias) | [REAL] (legado a desligar) | Gifts §6.3, `sync-quote-bitrix/index.ts:82` |
| Promo Gifts V4 | Botão "Sincronizar tudo" | escreve | Bitrix e Champions em paralelo | [REAL] | Gifts §6.1, `useQuoteViewData.ts:318-355` |
| Promo Gifts V4 | `quote-sync` → n8n (+ SalesPro dormente) | escreve | Orçamento | [PARCIAL] | Gifts §6.3, `quote-sync/index.ts:132` |
| Promo Gifts V4 | `bitrix-sync` | — | — | [PARCIAL] (classificado como morto) | Gifts §3.11 |
| Promo Gifts V4 | n8n "GIFTS-STORE → Bitrix24 \| Orçamento + Gravação" (webhook sem autenticação) | escreve | Orçamento + gravação | NÃO VERIFICADO se ativo; plano manda desligar | Gifts §9 |
| Promo Lux V2 | `oracle-push-bitrix` | escreve | Contato + card no SPA 1328 Stakeholders, funil 284 (VERIFICANDO_DUPLICADOS → CADASTRADO/DUPLICADO) | [PARCIAL] (nenhum envio comprovado) | Lux §6.2, `_shared/bitrix-client.ts:8-16` |
| Singu V2 | `bitrix-outbound` (MKT-045) | escreve | Cria ou atualiza uma empresa ou um contato por chamada (idempotente por `bitrix_*_id`); deals ficam de fora | [PARCIAL] botão manual | Singu §3.8, §6.2 |
| Singu V2 | `bitrix24-webhook` | lê (recebe) | Fim de ligação → contato e interação no Singu | [PARCIAL] sem chamador configurado; busca contato de qualquer usuário (MKT-015) | Singu §3.8, §6.1; `bitrix24-webhook/index.ts:110-114` |
| Singu V2 | `evolution-bitrix-connector` (v7) | lê e escreve | Ponte WhatsApp ↔ Bitrix (`/inbound`, `/outbound`, `/open-chat`) | [PARCIAL] sem chamador no repo; plano manda desligar após SI-09/SI-10 | Singu §3.8, §8.3 |
| Singu V2 | `bitrix-extract-companies` (edge externa, sem código no repo) | lê | Extração de empresas (carga inicial) | [REAL] histórico; uso atual NÃO VERIFICADO | Singu §3.8, §6.1 |
| Singu V2 | `bitrix24-proxy` (edge externa, sem JWT) | NÃO VERIFICADO | NÃO VERIFICADO | uso NÃO VERIFICADO | Singu §3.8 |
| Zapp Web V2 | `bitrix-api` | lê e escreve | Lista, cria e atualiza lead, contato, deal, atividade, chamada; `sync_contacts`, `push_contact`, `create_lead_from_conversation`; gravação de chamadas | [PARCIAL] falta `BITRIX_WEBHOOK_URL` | Zapp §3.3, §6.5; `bitrix-api/index.ts:6-14,120` |
| Hello V3 | `bitrix-api` + fila `crm_sync_queue` (cron `sync-crm-queue`, 5 min) | escreve | `telephony.externalcall.register/finish` (cria lead/contato se o número for novo); `crm.lead.add/update` | [REAL] — é a única saída de dados do Hello; remoção prevista na onda 4 (HE-04) | Hello §6, §8 item 4; `useMultiChannelCall.ts:205-238,299` |
| Hello V3 | `bitrix-api` (`useBitrixSync`, `useBitrix`) | lê | Importa contatos, usuários e departamentos (`bitrix_users`, `bitrix_departments`) | [REAL] | Hello §5, §6; `useBitrix.ts:150-215` |
| Fuxico V2 | `bitrix24-sync` | lê e escreve | `crm.contact.list/add`, `crm.deal.add`, `crm.activity.add` ("e-mail aberto" na linha do tempo do contato) | [REAL] pela aba Bitrix; disparo automático NÃO VERIFICADO; remoção prevista (FU-02) | Fuxico §6, §8 item 3 |
| Promo Design V2 | `_shared/bitrix.ts` (cliente com circuit breaker) | escreve | — (só o dispatcher legado usa) | [PARCIAL] — sem uso efetivo; dispatcher legado desligado | Design §3.2, §6.2 |
| Promo Design V2 (fora do repo, VPS) | n8n "Artes - Fechamento Concluído → Bitrix24", "Artes - Notificar Bitrix24 Novo Pedido" (`/artes-novo-pedido`, **sem auth**), "Sincronizar Data Limite de Despacho", "Adicionar Tiragem" + app `fechamento-artes` (`artes.fechamentos`, 373 linhas) | escreve | SPA 1118 Fechamento O.S. e demais SPAs com data de despacho | dossiê diz "ainda em uso" (§9), mas também "NÃO VERIFICADO se o `fechamento-artes` segue ativo hoje" (§10) | Design §6.2, §7.1, §9, §10 |
| Promo Supply V2 | `process-outbox` alvo `bitrix` | escreve | — | declarado, nunca implementado (outbox vazia) | Supply §3.3, §6 |
| Promo Supply V2 (processo humano) | comprovante de pagamento postado "no grupo Bitrix" | escreve (manual) | chat do grupo | processo atual fora do sistema | Supply §9 |
| Fast Gravações V2 | `bitrix24-sync` — pull (`crm.deal.list` → ordens `BTX-<id>`) | lê | negócios do CRM | [PARCIAL] — sem chaves `BITRIX24_*`, token OAuth vazio; ~500 registros antigos | Fast §6 #3 (`bitrix24-sync/index.ts:410-466,601-613`) |
| Fast Gravações V2 | `bitrix24-sync` — push a cada mudança de status (`crm.deal.update`: etapa, qtd produzida, perdas, data) | escreve | negócios do CRM | [QUEBRADA] — tenta em toda mudança e falha em silêncio (sem chaves) | Fast §4.1, §6 #3 (`jobsService.ts:283-296`) |
| Estoki V2 | `src/config/bitrix24-client.ts` (`listMotoristas`, `marcarACaminho`, `listRecebimentos`) | lê (e `marcarACaminho`) | SPA 1690 Lalamove e SPA 1502 Expedição | [PARCIAL] — código morto: nenhum consumidor, variáveis `VITE_BITRIX24` removidas | Estoki §6.1 (`src/config/index.ts:47`; `environment.ts:25-26`) |
| Loggi Flow V2 | `bitrix24-integration` (`sync_deals`, webhook de etapa, atividade de alerta) + tela `/bitrix24` | lê e escreve | SPAs 1186 "Gestão Compras" (vira coletas), 1234 "Entregas Log" (vira entregas), 1050 (ocorrências); cria atividade de alerta | [PARCIAL] → descomissionar (decisão 28/11); o webhook exige login, então o Bitrix não consegue chamar | Loggi §6.3 (`bitrix24-integration/index.ts:55,101-118,444-528,753-776`) |
| Lalamove V2 | `bitrix24-sync` (`crm.deal.update` + `crm.activity.add`), `bitrix24-process-queue`, `bitrix24-oauth-callback`, `rotate-tokens` | escreve (e OAuth) | **deals** (não o SPA 1690 que a operação usa — bug B21) | [PARCIAL]: sem credenciais; fila sem cron | Lalamove §6.2 (`bitrix24-sync/index.ts:288-330`) |
| Lalamove V2 (n8n no repo, f00–f04) | fluxos F01–F04 | lê e escreve | SPA 1690 (`crm.item.update`, campos `ufCrm276_*`) | [PARCIAL] no repo (nomes de evento inventados) | Lalamove §6.2 |
| Operação real (n8n fora do repo) | 8 fluxos "Lalamove LOG" | lê e escreve | SPA 1690; robô `DT1690_730:UC_5XQMX0` cria item no SPA 1502 "Expedição \| Entradas" | em uso real (NÃO VERIFICADO o conteúdo atual) | Lalamove §6.2, §7, §9 |
| Promo Finance V2 | `bitrix24-sync`, `bitrix24-webhook` | lê e escreve | não informado no dossiê qual SPA | [PARCIAL]: `bitrix_*` com 0 linhas | Finance §3.3, §6 |
| Promo Finance V2 | `sincronizar-anomalia-bitrix24`, `log-sped-bitrix24`, `sync-profile-to-bitrix` | escreve | anomalias, registro de SPED, perfil de usuário | [PARCIAL] | Finance §3.3 |
| Tributus (no Finance) | `enviar-bitrix24-tributario` | escreve | dado tributário — NÃO VERIFICADO o quê | NÃO VERIFICADO | Tributus §5; Finance §3.3 |
| Departamento Pessoal V3 | `sincronizar-bitrix` (`department.get`, `user.get`, `WORK_POSITION`) | lê | departamentos, usuários, cargo em texto | [PARCIAL] código publicado, nunca rodou (`bitrix24_config` = 0, `bitrix24_sync_logs` = 0) | DP V3 §3.5-E; `supabase/functions/sincronizar-bitrix/index.ts:12,126,158,190,233` |
| Departamento Pessoal V3 | Campos `colaboradores.bitrix_id`, `bitrix_sync_status`, `timeman_*` | — | resquício de plano n8n → Bitrix Timeman | resquício sem uso | DP V3 §3.3, §9 |
| Sentinela V2 | V1: workflow n8n com bot do Bitrix24 | escreve | mensagem com link do PDF diário para os gestores | [REAL em fev/2026]; hoje NÃO VERIFICADO | Sentinela §6, §9 |
| Task Gifts V2 | `bitrix24-webhook`, `bitrix24-oauth`, `bitrix24-api` | — | — | removidas no PR #54; nenhuma ponte ativa. Restam tabelas `bitrix24_*` vazias, `createBitrixTaskScore` e `VITE_BITRIX_WEBHOOK_URL` no `.env.example` sem leitor | Task Gifts §3.5, §6.1, §8.9 |
| Fator X V2 | `bitrix24-webhook` | lê (recebe eventos) | Negócios, contatos, leads → `crm_*` e roteamento a agente | [QUEBRADA] / "morto na prática" | Fator_X_V2 §3.5, §6.1; `bitrix24-webhook/index.ts:319-323` |
| Fator X V2 | `crm-bitrix-sync` | lê (REST) | Carga inicial e hidratação de registros "casca" | [QUEBRADA] (OAuth com 4 falhas, sem refresh) | Fator_X_V2 §3.1; `crm-bitrix-sync/index.ts:1-16` |
| Fator X V2 | `bitrix24-oauth` | — | Conectar conta | [QUEBRADA] | Fator_X_V2 §3.5, §8.1 |
| Fator X V2 | `bitrix24-api` (preset `connectorPresets.ts:4`) | escreve | Criar negócio, contato, tarefa | [PARCIAL] (conector pronto) | Fator_X_V2 §6.2 |
| Brindes Sicoob V2 | `sync-quote-bitrix` (via n8n `N8N_QUOTE_WEBHOOK_URL`) | escreve | Negócio (deal) com produtos do orçamento; vendedor por mapa e-mail → ID | Sem chamador desde 28/11/2026; código ainda existe | Brindes_Sicoob_V2 §6, §8.5; `sync-quote-bitrix/index.ts:10-19` |
| Brindes Sicoob V2 | `bitrix-sync` | lê | Empresas/deals | Sem chamador (código morto aguardando remoção) | Brindes_Sicoob_V2 §3.9, §6 |
| Brindes Sicoob V2 | `quote-sync` | escreve | CRM externo/n8n/SalesPro | Desativada (410) | Brindes_Sicoob_V2 §3.9; `quote-sync/index.ts:12-16` |
| Brindes Sicoob V2 | Tabelas `bitrix_clients`, `bitrix_deals`, `bitrix_sync_logs` e colunas `bitrix_*` em `quotes` | — | — | 0 linhas; remoção depende do dono (passos 2–11) | Brindes_Sicoob_V2 §3.10, §8.5 |
| Promo Hub (monorepo A) | `bitrix24-integration`, `bitrix24-oauth`, `bitrix24-sync` | lê/escreve | OAuth/sync | Abandonado (sem repo ativo) | Promo_Hub §3, §6 |

**Sem ponte com o Bitrix (segundo os dossiês):** Brindes Web V1, Cérebro / Ideias / hermes-promo, Match, Multiplixe V2, People Hub V2 e My Place V2, Promo Brindes Premium V1, Promo Brindes V1, Sales Machine V1, Sentinela V2, Visão V2. Também sem ponte: Promo Supply V2 (só um alvo `bitrix` declarado e nunca implementado), Estoki V2 (código morto, sem consumidor) e Task Gifts V2 (pontes removidas no PR #54).

---

## 5. Envios de WhatsApp, e-mail, SMS, voz e avisos que saem por fora do Zapp Web V2

**Regra do dono (06/12):** toda comunicação, interna ou com cliente, humana ou automática, passa pelo Zapp Web V2.

**Hoje o Zapp não tem como receber pedidos de envio de outros sistemas:**
- O gateway de mensagens está só em plano (102 etapas, 0 feitas).
- A `public-api` responde 410 (dossiê Zapp §6.3).

Por isso **cada sistema manda por conta própria**. A tabela tem 89 envios em 30 sistemas ou fluxos.

**O que sai de verdade hoje (status [REAL] nos dossiês), por destinatário:**

| Para quem | Envio que já sai fora do Zapp | Evidência |
|---|---|---|
| Cliente | Loggi: botão "Avisar cliente por WhatsApp" pela Evolution direta ([REAL] em código). O aviso automático a cada mudança de status também está pronto, mas é [PARCIAL] (chave desligada, 0 entregas) | Loggi §3.1, §3.2, §6.4 |
| Cliente | Champions: proposta por e-mail (Resend, em código) | Champions §6.6 |
| Cliente | Promo Brindes V1: confirmação de orçamento por e-mail (Resend) | Promo Brindes V1 §6 |
| Cliente | Brindes Sicoob: proposta, aprovação e status por e-mail (Resend) | Brindes Sicoob §3.9 |
| Cliente | Fuxico: e-mail pelo Gmail do vendedor | Fuxico §2 |
| Cliente | Gifts e Design: link `wa.me` e link de aprovação mandados à mão | Gifts §6.6; Design §6.1 |
| Fornecedor | Estoki: e-mail de divergência (Resend) | Estoki §3.3 |
| Fornecedor | Compras: pedido ao fornecedor por grupos de WhatsApp, fora de qualquer sistema | Supply §3.2, §7 |
| Colaborador ou candidato | DP V3: WhatsApp e holerites pela Evolution direta (32 mensagens em 01/12) | DP §3.2, §6.3 |
| Colaborador ou candidato | Match: WhatsApp por uma Evolution própria, mais e-mail (Resend) | Match §3.6, §6 |
| Gestores | Sentinela: 483 WhatsApp e 504 Slack até 11/08/2026 | Sentinela §3.3, §6 |
| Gestores | Brindes Sicoob: 42.985 avisos de aprovação (e-mail/Slack) | Brindes Sicoob §6 |

**Instâncias da Evolution fora do Zapp:**
- `wpp2` (VPS AtomicaBR): Champions, Singu, Zapp V3 legado.
- `PRINCIPAL`: Loggi.
- `lalamove`: Lalamove.
- Instância própria: Match.
- URL por empresa: DP V3.
- Padrão Evolution: Visão, Finance.

Se alguma é o mesmo número do Zapp V2: NÃO VERIFICADO (dossiê Zapp §6.4, §10).

**Lista completa:**

| Sistema | Canal | Por onde sai | Para quem / para quê | Status | Evidência |
|---|---|---|---|---|---|
| Brindes Sicoob V2 | E-mail | Resend (`send-transactional-email`) | Cliente: proposta `quote_sent`, aprovação/recusa, pedido criado, mudança de status | [REAL] no código | Brindes_Sicoob_V2 §3.9, §6 |
| Brindes Sicoob V2 | E-mail / Slack | `sicoob-approval-notifications` (fila, cron 1 min) | Aprovadores Sicoob | [REAL] (42.985 despachos) | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | WhatsApp | Canal `whatsapp` na fila `dispatch-notification-queue` | Usuários | [PARCIAL]: envio real não encontrado | Brindes_Sicoob_V2 §6, §8.8 |
| Brindes Sicoob V2 | Voz | ElevenLabs (`voice-agent`, `elevenlabs-tts`) | Usuário do portal (agente de voz) | [REAL] | Brindes_Sicoob_V2 §3.9 |
| Brindes Web V1 | E-mail | `mailto:contato@brindeshub.com.br` no navegador | Contato comercial / contratar plano | [PARCIAL] (não grava nada) | Brindes_Web_V1 §6 |
| Brindes Web V1 | WhatsApp (link) | Link de WhatsApp da própria empresa anunciante | Comprador → anunciante | [REAL] (só link) | Brindes_Web_V1 §3.1 |
| Departamento Pessoal V3 | WhatsApp | Evolution API direta, URL/chave por empresa (`whatsapp-send`, `distribuir-holerites`) | colaboradores: mensagens e holerites | [REAL] 32 logs em 01/12 | DP V3 §3.2, §6.3; dossiê Zapp §6.4 (`whatsapp-send/index.ts:9-12,106`) |
| Departamento Pessoal V3 | E-mail | Resend (`enviar-email-admissao`, `alertas-dp`, `enviar-relatorio`) | candidatos e RH: admissão, alertas, relatórios | [PARCIAL] | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Slack | `folha-metrics` | RH/TI: alerta da folha | [PARCIAL] | DP V3 §3.2 |
| Estoki V2 | e-mail | Resend (`alerta-divergencia-fornecedor` → `send-email-alert`; `notification-email`; `relatorios-agendados-enviar`) | fornecedor (divergência, botão manual); relatórios agendados | [REAL] — chave NÃO VERIFICADO | Estoki §3.3, §6.2 |
| Estoki V2 | WhatsApp / SMS | edges `send-whatsapp`, `notification-whatsapp`, `send-sms`, `notification-sms` (stubs; não usam Evolution/Zapp) | — | [PARCIAL] — não publicadas / stubs | Estoki §3.9, §6.2 |
| Estoki V2 | Slack | `notify-slack` (webhook) | avisos internos | [PARCIAL] — não publicada | Estoki §3.9 |
| Fast Gravações V2 | e-mail | Resend (`cron-alert-email`, `send-email-report`, `send-tpm-email`, `send-loss-risk-alert`) | alertas de rotina, relatórios, manutenção, risco de perda | [PARCIAL] — sem `RESEND_API_KEY` | Fast §3.2, §6 #13 |
| Fast Gravações V2 | WhatsApp / SMS | Twilio (só variável de ambiente) | avisos de manutenção | falso — canal simulado | Fast §6 #15 |
| Fator X V2 | WhatsApp | `whatsapp-outbound` / `whatsapp-router` (Meta Cloud API / Twilio; autorresposta OpenClaw) | Cliente: respostas automáticas de agente | [PARCIAL] | Fator_X_V2 §3.5, §6.2, §8.2 |
| Fator X V2 | WhatsApp | `whatsappOutboundService` com 4 provedores (Twilio/Meta/Z-API/Evolution) | Agentes de IA | NÃO VERIFICADO no dossiê do Fator X (citado pelo do Zapp) | Zapp_Web_V2 §(tabela de envios, "Fator X V2") |
| Fator X V2 | E-mail / WhatsApp / Slack | `crm-cadence-runner` (passos de cadência) | Contatos do CRM próprio (prospecção) | [PARCIAL] | Fator_X_V2 §3.3, §3.5 |
| Fator X V2 | E-mail | `sendEmail()` — "retorna sucesso sem entregar" | — | [PLANEJADO] | Fator_X_V2 §6.2 |
| Fator X V2 | Slack | `slack-alert-dispatcher`, `slack-agent-notify` | Alertas internos | [PARCIAL] (sem chamador) | Fator_X_V2 §6.2 |
| Fator X V2 | Voz | `voice-synthesize`, `text-to-speech`, `voice-session` | Agentes de voz | não informado no dossiê (destinatário) | Fator_X_V2 §3.5 |
| Fuxico V2 | E-mail | Gmail do próprio vendedor (a extensão só insere pixel e links) | Propostas e follow-ups ao cliente | [REAL] | Fuxico §2, §3.4 |
| Fuxico V2 | E-mail | Resend (`process-scheduled-reports`) | Relatórios agendados aos usuários | [REAL] | Fuxico §3.3 |
| Fuxico V2 | Slack / Teams / push | webhook, Web Push | Alertas de abertura ao vendedor | [REAL] (Teams NÃO VERIFICADO) | Fuxico §6 |
| Hello V3 | Voz | Tronco SIP direto do navegador (`jssip`) | Ligações com clientes | [REAL] código; operadora atual NÃO VERIFICADA | Hello §6 |
| Hello V3 | E-mail | Resend (`notify-blocked-ip`, `notify-new-device`) | Alertas de segurança aos usuários | [REAL] | Hello §6 |
| Hello V3 | WhatsApp (ligação) | Wavoip | Ligação por WhatsApp | [PARCIAL] fachada, não envia nada de verdade | Hello §3.2 |
| Lalamove V2 | WhatsApp | Evolution direta, instância padrão `lalamove` (reserva quando o canal Zapp está ausente) | motorista, fornecedor, contato de coleta/entrega: confirmação, aproximação, chegada | [PARCIAL]: nada sai em produção (sem segredos, `shadow_mode=true`) | Lalamove §3.7, §6.2; Zapp §6.4 (`send-notification/index.ts:1270-1337`) |
| Lalamove V2 | E-mail | Resend (`send-notification`, `new-device-alert`) | equipe: alertas, novo dispositivo | [PARCIAL]: sem segredo | Lalamove §6.1 |
| Lalamove V2 | SMS | Comtele/Zenvia/Twilio | reserva do WhatsApp | [PARCIAL]: `sms_provider='none'` | Lalamove §6.1 |
| Lalamove V2 | Slack | `send-notification` | equipe: alertas | [PARCIAL]: sem segredo | Lalamove §6.1 |
| Lalamove V2 (n8n) | Bitrix/n8n | `send-notification` canais Bitrix24 e n8n | não informado no dossiê | [PARCIAL] | Lalamove §3.9 |
| Loggi Flow V2 | WhatsApp | Evolution direta, instância padrão `PRINCIPAL` (`notify-client-status` → `whatsapp-notification` → `evolution-whatsapp`) | cliente: aviso automático a cada mudança de status da entrega; `send_custom` permite texto livre a qualquer número | [PARCIAL] (flag `whatsapp_notifications_enabled`; 401 provável no gatilho; 0 entregas) | Loggi §3.2, §6.4; Zapp §6.4 (`evolution-whatsapp/index.ts:21-25,70-71`) |
| Loggi Flow V2 | WhatsApp | Evolution direta (`evolution-whatsapp`) | transportadoras: pedido de cotação ("Nexus Blast") e leitura da resposta por IA | [PARCIAL] | Loggi §3.1, §6.1 |
| Loggi Flow V2 | WhatsApp | Evolution direta | cliente: botão "Avisar cliente por WhatsApp" em Envios | [REAL] no código | Loggi §3.1 (`AvisarClienteWhatsApp.tsx`) |
| Loggi Flow V2 | E-mail | Resend (`resend-email`, `scheduled-reports`) | equipe: relatórios agendados, alertas de segurança, digest | [REAL] | Loggi §3.2, §6.4 |
| Loggi Flow V2 | E-mail | — | transportadora: "Email Automático Enviado" na cotação | [PARCIAL]: nada é enviado | Loggi §3.1 (`CotacaoMultiCanal.tsx:432-437`) |
| Loggi Flow V2 | Web push | VAPID (`push-send`) | usuários | [PARCIAL] | Loggi §3.2 |
| Match | WhatsApp | `send-whatsapp` → **Evolution API própria do Match** | Candidatos: convites, lembretes, comunicações | [REAL] | Match §3.6, §6, §8.9 |
| Match | E-mail | `send-email` → Resend | Candidatos | [REAL] | Match §6 |
| Match | E-mail/WhatsApp (canal não detalhado) | `interview-reminders` | Candidato e entrevistador: lembrete de entrevista | [REAL] no código | Match §3.6 |
| Match | Slack / Teams | Serviço no front, sem edge | Avisos | [PARCIAL] | Match §6 |
| Multiplixe V2 | E-mail | Resend | Interno: alertas de segurança e resumo semanal aos admins | [REAL] código | Multiplixe §3, §6 |
| Multiplixe V2 | Push / Slack | `send-push` (Web Push); `webhook-dispatch` (formato Slack) | Interno: notificações e eventos de aprendizagem | [REAL] código | Multiplixe §3, §6 |
| My Place V2 | Notificação/digest | `notificacoes-digest` (canal não informado no dossiê) | colaboradores | [PARCIAL] | People Hub §3.5, §6 |
| People Hub V2 | E-mail | `send-email` (provedor não informado no dossiê) | usuários | [PARCIAL] | People Hub §3.2, §6 |
| Promo Brindes V1 | E-mail | Resend | Cliente: confirmação com protocolo | [REAL] | Promo_Brindes_V1 §6 |
| Promo Brindes V1 | E-mail | Resend para `adm01@promobrindes.com.br` (padrão; webhook não configurado) | Time comercial: alerta de orçamento/contato/ajuste | [REAL] | Promo_Brindes_V1 §6; `api/_lib/commercialTeamAlerts.ts:22-32` |
| Promo Brindes V1 | WhatsApp | WhatsApp Cloud API oficial da Meta (template `confirmacao_orcamento_promo_brindes`) | Cliente: cópia do orçamento | [PARCIAL]: desligado (sem credencial) | Promo_Brindes_V1 §6, §8 |
| Promo Brindes V1 | WhatsApp (link) | `wa.me` com número comercial | Cliente inicia conversa | [REAL] (só link) | Promo_Brindes_V1 §6; `Layout.tsx:194,288` |
| Promo Champions V2.1 | WhatsApp / SMS | Evolution instância `wpp2` (VPS), Twilio, Meta Cloud ou Z-API, pela credencial do vendedor (`send-multichannel-message`) | Cliente: proposta e mensagens de cadência | [PARCIAL] — 0 credenciais, botão responde "sem credenciais" | Champions §6.5 |
| Promo Champions V2.1 | E-mail | Resend (`send-transactional-email`, `email-bulk-send`) | Cliente: proposta com link do PDF; e-mail em massa; alertas e relatórios internos | [REAL] código | Champions §6.6 |
| Promo Champions V2.1 | Voz | Twilio (click-to-call) + ElevenLabs | Ligações do vendedor ao cliente | [PARCIAL] — 0 gravações | Champions §3.2 |
| Promo Champions V2.1 | SMS (código MFA) | `mfa-sms-code` (provedor não informado no dossiê) | Usuário interno: segundo fator de login | NÃO VERIFICADO | Champions §3.2 |
| Promo Champions V2.1 | Slack | `SLACK_WEBHOOK_URL` | Interno: aviso de venda convertida | [PARCIAL] | Champions §6.8 |
| Promo Design V2 | WhatsApp (manual) | link `wa.me` de compartilhamento no Magic Up | usuário compartilha imagem | [REAL] (manual) | Design §2 (`DownloadMenu.tsx:85`) |
| Promo Design V2 | qualquer (manual) | designer copia o link de aprovação e envia "por fora" | cliente aprova o mockup | [REAL] (manual) | Design §6.1 (`MockupEditor.tsx:1068-1110`) |
| Promo Design V2 (processo real via Bitrix/n8n) | WhatsApp / e-mail | n8n a partir do Bitrix (fora do repo) | vendedor envia proposta + mockups ao cliente | processo atual; instância/canal exato não informado no dossiê | Design §7.1 passo 6 |
| Promo Finance V2 | WhatsApp | Evolution direta (`whatsapp-ia-proativo`, régua de cobrança, `whatsapp-webhook` de entrada) | cliente: cobrança e relacionamento por IA | NÃO VERIFICADO em produção; régua com 0 uso | Finance §3.2, §6 |
| Promo Finance V2 | E-mail | não informado no dossiê qual provedor (`enviar-alerta-email`, `enviar-digest-conformidade`, régua) | cliente (cobrança) e equipe (alertas, digest) | [PARCIAL] | Finance §3.2, §3.3 |
| Promo Finance V2 | Web push | `send-push-notification` | usuários | não informado no dossiê | Finance §3.3 |
| Promo Gifts V4 | WhatsApp | Link `wa.me` aberto pelo vendedor (manual), PDF anexado à mão | Cliente: texto da proposta | [REAL] (manual) | Gifts §6.6, `useQuoteViewData.ts:255-274` |
| Promo Gifts V4 | E-mail | Resend (`send-transactional-email`) | Interno: login, relatórios, digest; proposta ao cliente NÃO VERIFICADO | [REAL] | Gifts §6.6, §6.7 |
| Promo Hub (monorepo A) | WhatsApp | `evolution-api`, `evolution-webhook` | — | Abandonado | Promo_Hub §3, §6 |
| Promo Lux V2 | E-mail | Gmail / Outlook do usuário por OAuth (`campaign-dispatch`) | Prospects: campanhas outbound | [PARCIAL] — 0 caixas conectadas, nenhum envio real | Lux §3.2, §6.1 |
| Promo Lux V2 | E-mail | `send-scheduled-reports` (provedor não informado no dossiê) | Interno: relatórios agendados | [REAL] (não informado o uso) | Lux §3.2 |
| Promo Supply V2 | e-mail | Resend | cobrança de cotação ao fornecedor | [PARCIAL] — sem `RESEND_API_KEY`, não sai | Supply §3.2 |
| Promo Supply V2 | WhatsApp | `process-outbox` alvo `whatsapp` (meio não informado no dossiê) | — | [PARCIAL] — outbox vazia, sem produtor | Supply §3.3 |
| Promo Supply V2 | Slack | não informado no dossiê | avisos | [PARCIAL] | Supply §6 |
| Promo Supply V2 (processo humano) | e-mail / WhatsApp / telefone | fora do sistema | pedido ao fornecedor; grupos de WhatsApp de Compras recebem o pedido | processo atual | Supply §3.2, §7 |
| Sales Machine V1 | WhatsApp / SMS / e-mail | Singu (`evolution-api` = Evolution direto; `send-sms-campaign`; `sequence-processor`) | Prospects: cadência e broadcast | [PARCIAL] — `singu_id` nunca preenchido | Sales Machine §6, §8 (ZA-01) |
| Sentinela V2 | WhatsApp | Meta Cloud API ou Evolution API (`send-whatsapp`, env `WHATSAPP_PROVIDER`) | gestores: alerta de violação | [REAL] 483 mensagens até 11/08/2026 | Sentinela §3.3, §6 |
| Sentinela V2 | Slack | `slack-notify` e afins | gestores: violações, resumo semanal | [REAL] 504 eventos até 11/08/2026 | Sentinela §6 |
| Sentinela V2 | E-mail | Resend | usuários: reset de senha, novo dispositivo | [PARCIAL] | Sentinela §6 |
| Sentinela V2 | Push | Firebase FCM | celulares: contestação, avisos | [PARCIAL] | Sentinela §6 |
| Singu V2 | WhatsApp | Evolution direta (`evolution-api`, 44 ações; `smart-notify`) — instância `wpp2` | Notificações e envios a contatos; também usado pelo Sales Machine para cadência | [PARCIAL] falta `EVOLUTION_API_KEY` | Singu §3.8, §6.4; Zapp §6.4; Sales Machine §6 |
| Singu V2 | WhatsApp | `evolution-bitrix-connector` (Evolution ↔ Bitrix) | Conversas espelhadas no Bitrix | [PARCIAL] sem chamador | Singu §3.8 |
| Singu V2 | SMS | Twilio (`send-sms-campaign`) | Campanhas de SMS | [PARCIAL] o insert falha | Singu §3.6, §6.4 |
| Singu V2 | E-mail | Resend (`send-transactional-email`, `sequence-processor`, `send-survey`) | E-mail transacional, sequências, NPS | [PARCIAL] sem disparo de campanha | Singu §3.6, §6.2 |
| Singu V2 | Voz | ElevenLabs (`elevenlabs-tts`, `voice-agent`) | Voz/TTS | [REAL] código; segredo NÃO VERIFICADO | Singu §3.8, §6.4 |
| Singu V2 | Push | Web Push (`send-push-notification`) | Usuários | [PARCIAL] VAPID ausente | Singu §3.8 |
| Task Gifts V2 | E-mail | Resend (`detect-new-device`) | colaborador: aviso de novo aparelho | [PARCIAL] | Task Gifts §3.5, §6.2 |
| Task Gifts V2 | Push | Web Push (VAPID) | colaboradores: campanhas, segurança | [PARCIAL] 0 aparelhos inscritos | Task Gifts §6.2 |
| Task Gifts V2 | Slack | `dispatch-critical-alert`, `security-weekly-digest` | admin/TI: alertas | [PARCIAL] opcional | Task Gifts §6.2 |
| Tributus (no Finance) | E-mail | `enviar-relatorios-tributarios-agendados` (provedor não informado no dossiê) | relatórios tributários agendados | NÃO VERIFICADO | Tributus §4 |
| Visão V2 | WhatsApp | POST `{WHATSAPP_API_URL}/message/sendText/{instance}` (padrão Evolution, direto) | gestores: alertas | [PLANEJADO] sem credencial | Visão §6 Saídas; `send-alert-notification/index.ts:226-243` |
| Visão V2 | E-mail | Resend | gestores: alertas e manutenção | [PARCIAL] sem credencial | Visão §6 Saídas |
| Visão V2 | Telegram | Bot API (`send-telegram`, `telegram-bot`) | gestores: alertas, relatório de jornada | [PARCIAL] sem credencial | Visão §3.2, §6 Saídas |
| Zapp Web V3 (legado) | WhatsApp | Evolution v2/Baileys + RabbitMQ (AtomicaBR, instância `wpp2`) | Clientes (outra linha do Zapp, ainda no ar) | NÃO VERIFICADO se atende o mesmo número e se tem usuários | Zapp §10, §11 |
| hermes-promo | Slack | Bot Hermes | Interno (infraestrutura) | não informado no dossiê | hermes-promo (`README.md:1-30`) |

---

*Fontes: dossiês em `sistemas/` (um por sistema) e `sistemas/BITRIX24-LINHA-DO-TEMPO.md`. Cada linha cita a seção ou o arquivo de origem.*


---

# PARTE 8 — BITRIX24: O QUE O DONO DESENHOU E QUEM HERDA CADA PEÇA

O Bitrix24 (`promobrindes.bitrix24.com.br`) foi a primeira versão da linha do tempo da empresa: um kanban por departamento, do orçamento à entrega. **Ele vai ser aposentado.** Os kanbans de processo serviram como **especificação**: os cartões eram de teste (decisão do dono). Os dados reais no Bitrix são os **cadastros** (51.916 empresas, 7.868 contatos, 591 fornecedores) e os **leads** que entram todos os dias (~17 por dia útil).

Detalhe completo: `anexos/BITRIX24-LINHA-DO-TEMPO.md` — inventário de 124 SPAs em 19 seções (§2), cada kanban com etapas, responsáveis e robôs (§3), o encadeamento (§4), os campos (§5), o de→para (§6), as lacunas (§7) e os departamentos sem kanban (§8).

> Fonte: auditoria SPA a SPA de 27/11/2026 e documentos de regras de 26/11/2026, lidos de cópias locais. Os pontos principais foram **conferidos ao vivo em 06/12/2026** (seção 8.5). Ainda não verificados: robôs de etapa do Orçamento, robôs de tarefas/listas e 5 BizProc nunca abertos.

## 8.1 Como o pedido andava no Bitrix (cadeia de robôs)

```
Lead ─(converter)→ Orçamento (11 etapas) ─"Solicitação de Layout"→ robô 522 → Artes 1114 (Coordenação → Designer)
      → Item | Orçamento 2284 ─(robô 1786 devolve)→ Orçamento "Revisão de Layout" → "Enviar" (robô 1714: Whatcrm/e-mail)
      → "Aprovado" ─robô 490→ Negócio funil 30 "Validar Dados" → "Análise Cadastral 1ª venda" → SPA 2006 Crédito
      → "Aprovado Financeiro" → "Desagrupar Itens" ─robô 736→ Item | Negócio 2054 (+ NF 1474 + Planejamento Log 1452)
      → Item ─robô 1810→ Fechamento O.S. 1118  ∥  Solicitação Revenda 2212 → Ordem de Compra 2216 ─robô 3066→ Contas a Pagar 1136
      → Acompanhamento 2226 ─robô 2454→ Lalamove 1690 / Acompanhamento Log 1230 / Cotações Log 1218 → Coletas 1222
      ─robô 1018→ Expedição Entradas 1502 → Recebimento/Triagem 2178 → Gravação (20 SPAs) → Manuseio 1518
      → NF 1474 → Expedição Saídas 1506 → Box 1510 → Acompanhamento Log 1230 → Entregas 1234
      Boleto 1238 (manual) · Pós-venda funil 0 (nada cria cartão) · Visão 360º funil 42 / 1722 (linha do tempo completa, sem uso)
```

Totais: 20 robôs de etapa em 14 funis, 170 BizProc, **0 gatilhos**; de Expedição Entradas em diante **nenhum robô move o cartão**.

## 8.2 De → para

| No Bitrix24 | Passa a ser | Passo (Parte 3) |
|---|---|---|
| Lead, telefonia, e-mail, Canal Aberto, Whatcrm | **SINGU** (lead/empresa/contato) + **Hello V3** (telefonia) + **Zapp V2** (WhatsApp/e-mail) | P03–P05 |
| Empresas 1316, Stakeholders 1328, Fornecedores 1320, Transportadoras 1324, Prospecção | **SINGU** (dono de clientes, fornecedores e transportadoras); captação no **Promo Lux** | P01–P02 |
| Orçamento (QUOTE), Item \| Orçamento 2284, Cotações Comercial 2018 | **Promo Gifts V4** (montagem, número, PDF) → **Champions** (acompanhamento) | P07–P13 |
| Robô 1714 (envio da proposta) | **Zapp V2** chamado pelo Champions | P11 |
| Artes \| Criação 1114, Fechamento O.S. 1118, Ficha Técnica 2042 | **Promo Design V2** | P08, P20 |
| Negócio funil 30, Item \| Negócio 2054, Visão 360º (funil 42 / 1722), Pós-venda funil 0, Follow Up 1954, SDR 2010 | **Promo Champions V2.1** | P06, P12–P18, P42 |
| Análise \| Cadastro 2006 | **Promo Finance V2** (crédito) | P16 |
| Contas a Pagar 1136 e afins, Auditoria de Saídas 1140 | **Promo Finance V2** | P23, P41 |
| NF 1474/1470, Boleto 1238, PIX 1242, Contas a Receber 1674, Conciliação 1432, Controladoria | **Promo Finance V2** | P19, P36, P40 |
| Compras 2.0 (2212, 2216, 2226), Homologação 1632, Suprimentos 1370 | **Promo Supply V2** | P21–P25 |
| Logística (1452, 1218, 1222, 1230, 1234, 1226, 1810) | **Loggi Flow V2** | P26–P27, P35, P38–P39 |
| Lalamove 1690 | **Lalamove V2** | P26–P27 |
| Expedição Entradas 1502, Saídas 1506, Box 1510, Recebimento/Triagem 2178, Armazenagem 2186, Inventário 2194 | **Estoki V2** | P28–P30, P34, P37 |
| Gravação (20 SPAs), Telas/Clichês 1702, Manuseio 1518, Conserto 1744 | **Fast Gravações V2** | P31–P33 |
| DP, RH, Produtividade, Metas, Limpeza (≈25 SPAs) | **Departamento Pessoal V3** (+ Task Gifts para tarefas/indicadores) | — |
| Bot Lia (chat) | **Fator X** | — |
| Tarefas do Bitrix | **Task Gifts V2** (provável; NÃO VERIFICADO) | — |
| Tecnologia \| Processos (8 SPAs) | **nenhum** (fora do escopo) | — |

## 8.3 O que o Bitrix tinha e ainda não tem casa (resumo do anexo §7)

1. Pedido de acesso de TI para colaborador novo (Fase 4 da contratação).
2. Assinatura eletrônica de documentos e listas com aprovação (despesas, viagens).
3. Tarefas do Bitrix (substituto não nomeado).
4. Telefonia (depende da operadora do Hello V3).
5. Homologação de fornecedor/transportadora/motorista — **nunca foi exigida**; é regra nova.
6. Régua de cobrança, cadência e follow-up com prazo — só desenho.
7. Motivo de perda do orçamento — não existia.
8. Parcelas permitidas na análise de crédito — não existia campo.
9. Formalização do pedido com o cliente — existia em 2025 e foi removida.
10. O.S. antes da compra no fabricado — nunca automatizada.
11. Passagem física Entradas → Triagem → Gravação → Manuseio → Saídas — sem robô.
12. Pagamento de frete fora da alçada; boleto de fornecedor sem aprovação.
13. Rastreio só da Rodonaves.
14. Marketing e Importação — sem SPA ativa e sem sistema.

## 8.4 Desligar as pontes que ainda escrevem no Bitrix

Ainda há funções que falam com o Bitrix em 10 repositórios (listagem de `supabase/functions` em 06/12/2026; comportamento NÃO VERIFICADO):

| Sistema | Funções | Trocar por |
|---|---|---|
| Promo Champions V2.1 | `bitrix24-oauth`, `bitrix24-sync` (sincronia de hora em hora) | nada — Champions é o dono do pedido |
| Promo Gifts V4 | `bitrix-sync`, `sync-quote-bitrix` | envio do orçamento ao Champions (P10) |
| SINGU V2 | `bitrix-outbound`, `bitrix24-webhook`, `evolution-bitrix-connector` | carga histórica única; depois desligar |
| Promo Lux V2 | `oracle-push-bitrix` | envio ao Singu (P01) |
| Zapp Web V2 | `bitrix-api` | integração com Singu/Champions |
| Promo Finance V2 | `bitrix24-sync`, `bitrix24-webhook`, `enviar-bitrix24-tributario`, `log-sped-bitrix24`, `sincronizar-anomalia-bitrix24`, `sync-profile-to-bitrix` | eventos do Champions (crédito, pedido) |
| Fast Gravações V2 | `bitrix24-sync` (falha em silêncio) | eventos para Estoki/Champions |
| Loggi Flow V2 | `bitrix24-integration` | eventos do Supply/Estoki |
| Lalamove V2 | `bitrix24-oauth-callback`, `bitrix24-process-queue`, `bitrix24-sync` | chamadas do Loggi |
| Departamento Pessoal V3 | `sincronizar-bitrix` (é de onde vêm os colaboradores) | cadastro direto no DP |
| Hello V3 | contatos vêm do Bitrix (`useBitrixSync.ts`) | telefones do Singu |

Também: o plano de desligamento registra "um script cria negócios a cada 2 s" (origem a descobrir entre Zapp, Champions e Gifts).

**Ordem segura de desligamento (plano D13, modo "arquivo só-leitura"):** 1) cadastros migrados e conferidos no Singu; 2) leads entrando no Singu/Hello/Zapp; 3) cada ponte desligada quando o passo equivalente da Parte 3 estiver funcionando no sistema próprio; 4) portal fica só para consulta.

## 8.5 Conferência ao vivo no portal (06/12/2026, só leitura)

Feita pelo servidor `bitrix24-full-mcp-server` indicado pelo dono, com consultas de leitura (`department.get`, `user.get`, `crm.type.list`, `crm.item.list`, `crm.deal.list`, `crm.lead.list`). Nada foi alterado.

| Pergunta | Resultado ao vivo | Confirma a auditoria de 27/11? |
|---|---|---|
| Quantos kanbans (SPAs) existem? | **124 SPAs**, nenhuma alterada depois de 27/11 | Sim |
| Estrutura de departamentos | **27 departamentos** (com subdepartamentos: SDR e Inteligência de Dados sob Comercial-Closer; DP sob RH; Contas a Pagar sob Faturamento; Serigrafia, Laser, Tampografia e DTF sob Gravação; mais Ex-Colaboradores, Terceirizados e um "[API TEST] Help Desk") | Sim (27, como em mar/2026) |
| Chefes cadastrados | Heloisa Santos (Arte-Criação), Matheus Santos (Arte-Final/O.S.), Danila Silva (Financeiro: Faturamento/CR, Contas a Pagar e Auditoria/Produtividade/Patrimônio), Deive Silva (Gravação), Ana Maria (Manuseio e Embalagem), Gabriel Souza (Expedição-Entrada), Wesley (Expedição-Saída), Andressa Galvão (Logística). **Sem chefe:** Comercial (Closer, SDR, Inteligência), Compras, Estoque e Triagem, RH, DP, Tecnologia, Manutenção/Limpeza | Sim, e completa a lista |
| Movimento nos kanbans de processo desde 01/11 | **Zero** itens alterados em Artes (1114/1118), Item do Negócio (2054), Crédito (2006), Compras 2.0 (2212/2216/2226), Contas a Pagar (1136), Logística (1218/1222/1230), Lalamove (1690), Expedição (1502/1506), Recebimento (2178), Manuseio (1518), NF (1474), Boleto (1238) | Sim — kanbans de processo parados |
| O que ainda se mexe | **Leads**: 474 alterados desde 01/11 e 223 criados desde 23/11 (~17 por dia útil). **Negócios**: 75 alterados, todos em 06/11 entre 02:42 e 02:45 (alteração em lote por script, sobre negócios criados em mar–abr/2026). **Orçamentos**: 7 | Sim — só leads entram de verdade |

Conclusão: **os kanbans desenhados no Bitrix são a especificação do processo e estão congelados**; o único fluxo vivo de dados é a entrada de leads (telefonia/e-mail), que precisa ir para Singu/Hello/Zapp antes do desligamento.

**Alerta de segurança:** o servidor `bitrix24-full-mcp-server` respondeu a `initialize` e `tools/list` **sem pedir credencial**, e ele expõe "acesso total ao REST do Bitrix24" — inclusive ferramentas de criar, alterar e apagar registros, enviar mensagens e mexer no ponto dos colaboradores. Qualquer pessoa com o endereço pode usar. Ação recomendada: exigir autenticação (padrão `MCP_SECRET` dos Workers da Promo) ou desligar o servidor.


---

# PARTE 8-B — AS AUTOMAÇÕES DO N8N QUE AINDA SUSTENTAM O PROCESSO

Lido em 06/12/2026, só leitura, pelo conector do n8n (`n8n.atomicabr.com.br`): **253 fluxos** cadastrados. Nenhum fluxo foi aberto para edição nem executado.

**Retrato de uso:** o n8n só guarda as execuções desde 04/12 20h. Nesse intervalo (sexta à noite e fim de semana) rodaram apenas os fluxos de **catálogo** (preços SPOT de hora em hora, Só Marcas, XBZ, Asia, imagens) e a renovação do token do Bling. Os fluxos do processo do pedido (NF, Lalamove, cotação, aprovação) não rodaram nesse intervalo. Por isso, se eles rodam em dias úteis fica **NÃO VERIFICADO**.

Falhas vistas no intervalo: `XBZ - GESTÃO DE PRODUTOS` (erro em 05/12 e 06/12, coerente com a "XBZ parada desde 04/12" do dossiê Supply/Gifts), `Extrair - Transportadoras` (erro diário), `🛡️ SENTINELA` (erro em 04/12), `SPOT - ATUALIZAÇÃO PREÇOS` (2 erros na manhã de 06/12, depois voltou).

## Fluxos ativos por passo da jornada (Parte 3) e quem deve herdar

| Passo | Fluxos ativos no n8n | Fala com | Deve passar a ser feito por |
|---|---|---|---|
| Catálogo (base de P07) | XBZ/SPOT/Só Marcas/Asia — gestão de produtos, preços, estoque, personalização, imagens → Cloudflare | banco do catálogo (Atomica) | **Promo Gifts V4** (dono do produto); o n8n pode continuar como "motor de carga", gravando só no Gifts |
| P01 Captação/ICP | `Automatização CNPJá` (Empresas, Fornecedores, Transportadora), `Busca dados cadastrais`, `Captação de lead - Linkedin`, `Processa dados - Linkedin`, `Prospecção B2B - Sub-Workflow Perfis`, `Fluxo - CNPJ - Escavador` | Bitrix / Singu | **Promo Lux → SINGU** |
| P02 Carteira | `Rodizio de Cliente` | Bitrix | **SINGU** (motor de rodízio) |
| P07–P10 Orçamento | `GIFTS-STORE → Bitrix24 \| Orçamento + Gravação`, `Orçamento Comercial`, `Criar SPA Orçamento Comercial`, `Criar SPA COT COMERCIAL GRAVAÇÃO`, `Proposta Comercial PDF` | Bitrix | **Gifts** (PDF) → **Champions** |
| P13–P15 Aprovação e dados | `Aprovação de Pedidos - Sync Automático` (editado 01/12), `Sync Aprovação → Atualizar Planilhas`, `Adicionar Dados da Empresa no Negocio`, `Buscar Empresa Endereço Entrega Diferente` | Bitrix + planilhas | **Champions** lendo **Singu** |
| P18 Itens | `Classificar Grupo Produto - SPA ITEM NEGOCIO`, `Sincronizar Data Limite de Despacho entre SPA` | Bitrix | **Champions** |
| P20 O.S. | `Artes - Notificar Bitrix24 Novo Pedido`, `Artes - Fechamento Concluído → Bitrix24`, `Aprovação Peça Piloto Grupo Bitrix` | Bitrix | **Design** (+ avisos pelo **Zapp**) |
| P21–P22 Compra | `Buscar Fornecedores Compras/COT Gravação`, `Criar SPA COT COMPRAS GRAVAÇÃO`, `Enviar Mensagem COT Fornecedor Compras/Gravação`, `Enviar Mensagem Ordem de Compras Fornecedor`, `Solicitar Pedido XBZ via Bitrix24`, `Solicitar Pedido SPOT`, `Cancelar Pedido XBZ/SPOT`, `Atualizar Status Pedidos SPOT`, `Adiciona Fornecedores por Produto`, `Criar SPAs por Fornecedor`, `Integração Bitrix24 com API de 2 Fornecedores` | Bitrix, APIs XBZ/SPOT, WhatsApp | **Supply** (mensagens pelo **Zapp**) |
| P23 Pagamento | `[1] Financeiro - recebe ordem`, `[3] Financeiro - Gerador de comprovante`, `PIX - Validacao`, `Baixa Pagamento - Comprovante`, `Enviar Comprovante de Pagamento Fornecedor/Ordem Compras`, `Sync Contas a Pagar -> pagamentos_diarios` | Bitrix + Painel Financeiro | **Finance** |
| P26–P27 Frete de entrada | `Cotação Automatica LOG`, `Buscar Transportadoras \| COTAÇÃO TRANSPORTE` e `\| Planejamento LOG`, `Transportadora Pre Selecionada`, `Ranking de Transportadoras`, `Enviar Mensagem Cotação/Planejamento LOG`, `Envia Filial para Planejamento LOG`, `Criar SPAs por Transportadoras` | Bitrix, WhatsApp | **Loggi** |
| Lalamove | `Cria Cotação LOG - Lalamove` (02/12), `Cria Order dentro do Lalamove LOG - Lalamove` (03/12), `Cotação Lalamove ==> Painel de Compras` (04/12), `enc-motorista-lalamove`, `Agrupar Pedidos Lalamove - Bitrix24`, `Lalamove LOG - Atualização Status Entregas`, `Cancelar Corrida Lalamove`, `Trocar Motorista`, `Taxa de Urgencia` | Bitrix, Painel de Compras, API Lalamove | **Lalamove V2** chamado pelo **Loggi** |
| P34 Expedição | `Agrupar Pedidos Expedição Saida`, `Distribuição Produtos por Filial`, `Editar Quantidade Filial - Devolução para Matriz` | Bitrix | **Estoki** |
| P36 NF | `Nota Fiscal \| Painel Financeiro` (05/12), `NFe Bling`, `Nfe Bling - Endereço Diferente`, `NFe Financeiro - Reemissão`, `📄 Emissão NF Simples Remessa → Bitrix24` (04/12), `Refresh Token Bling`, `Bling OAuth — Reautorizar Conta`, `Descobrir NCM via Gemini` | Bling, Painel Financeiro, Bitrix | **Finance** (a NF real hoje sai daqui) |
| P38–P39 Rastreio/entrega | `Acompanhar-Entrega-Rodonaves`, `Atualiza Tracking Painel`, `Tracking Painel - 30 Minutos`, `⚠️ Risco de Atraso → Bitrix24` (30/11), `🚨 Alertas - Entregas Paradas → Bitrix24` (22/11), `✅ Entrega Confirmada → Bitrix24` (04/12), `Enviar Dados de Entrega - Pos Vendas` | Rodonaves, Painel, Bitrix | **Loggi** (+ avisos pelo **Zapp**, status no **Champions**) |
| P40 Recebimento | `calcular_parcelas_receberbd`, `Conciliação Bancária`, `webhook - asaas`, `Inserir Vendas no Banco + Update`, `CALC - Vendas Mensais / Ano Consolidado` | planilhas ReceberBD, Asaas | **Finance** |
| Comunicação/atendimento | `Fluxo buscador` [1.1]/[2]/[3], `Worker - classifica conversa`, `worker - formata mensagem`, `Semiworker - Cadastra empresas da nfe`, `Bot Financeiro - Lia`, `ChatBot Joaquim com IA e Bitrix24` | WhatsApp, Bitrix | **Zapp** (conversa) + **Fator X** (agentes de IA) + **Singu** (cadastro) |
| Pessoas | `📢 VALE RH - Disparo Dia 14`, `⏰ VALE RH - Lembretes 13h/17h`, `Fluxo RH - Escavador` | WhatsApp | **DP V3** (comunicados pelo **Zapp**) |
| Gestão | `Resumo Diario Executivo` (7 KPIs do Metabase às 08h, por WhatsApp) | Metabase, Evolution | candidato ao **painel de diretoria** (Parte 10) |
| Infra/monitoria | `Infra Health Guard`, `zapp-health-guard`, `QR Alert — wpp2`, `Bootstrap Alert`, `Backup - Workflows`, `Graph Sync — Heartbeat`, `cerebro-*`, `PG14-PGSS` | VPS | ficam no n8n (não são processo de negócio) |

## Regra para a migração

1. O n8n pode continuar como **motor** (carga de catálogo, chamadas a APIs de fornecedor e transportadora), mas **sempre gravando no sistema dono** (Parte 2), nunca no Bitrix nem em planilha.
2. Todo fluxo que manda WhatsApp ao cliente, ao fornecedor ou ao colaborador passa a chamar a API de envio do **Zapp**.
3. Os fluxos marcados "→ Bitrix24" são desligados na mesma onda em que o passo correspondente entra no sistema próprio (Parte 9.4).
4. Há fluxos alterados entre 30/11 e 05/12 (Lalamove, NF, entrega confirmada, aprovação de pedidos): **alguém ainda investe no caminho via Bitrix**. Isso precisa ser alinhado com o plano de desligamento (Parte 10, decisão D11).

## O que três fluxos-chave fazem de verdade (lidos nó a nó em 06/12/2026)

| Fluxo | Tamanho | O que faz | Consequência para o desenho-alvo |
|---|---|---|---|
| `[1] Financeiro - recebe ordem` | 102 nós | Recebe a ordem de pagamento vinda do card do Bitrix, chama o serviço de pagamento da Atomica (`requisicao.atomicabrasil.com.br`: emissão e pagamento), trata os retornos do banco (código de barras inválido, saldo insuficiente, boleto não registrado, boleto já pago), sobe o comprovante no Drive do Bitrix, anexa ao card e muda o status ("pagamento realizado/não realizado"). | É o **motor real de pagamento a fornecedor** (P23). A lógica (validações e tratamento de retorno bancário) deve ser preservada e passar a ser chamada pelo **Finance**, devolvendo o comprovante ao **Supply** — não ao Bitrix. |
| `NFe Bling` | 51 nós | Lê os produtos do card no Bitrix (com variações e NCM), busca/cria o cliente no Bling pelo CNPJ, escolhe a natureza de operação, cria a NF-e como rascunho, emite, baixa o DANFE, gera etiqueta (Gotenberg), sobe DANFE e etiqueta no Drive do Bitrix e atualiza o card (ou move para "Pendência" se faltar produto). | É o **motor real de emissão de NF** (P36). O cliente e a transportadora vêm do Bitrix: no alvo, vêm do **Singu**; os itens vêm do **pedido do Champions**; o resultado volta ao **Finance** e libera o despacho no **Estoki**. |
| `Rodizio de Cliente` | 9 nós | Recebe por webhook a empresa e o novo responsável e troca o responsável de todos os contatos da empresa no Bitrix; em erro, comenta na linha do tempo da empresa. | O rodízio no Bitrix só **troca o dono dos contatos**; a regra (15 dias, 180 dias sem compra, anel) não está aqui. No alvo, o **Singu** é o dono da carteira e do rodízio (P02/P45). |

**Alerta de segurança encontrado na leitura:** pelo menos um fluxo (`Rodizio de Cliente`) guarda o **código do webhook de entrada do Bitrix escrito no próprio fluxo**, em texto aberto, em vez de usar credencial do n8n. O valor não foi copiado para este manual. Ação: rotacionar o webhook e mover para credencial. É provável que o mesmo padrão exista em outros fluxos que chamam `promobrindes.bitrix24.com.br/rest/...` — **NÃO VERIFICADO** em todos.


---

# PARTE 9 — ESTADO REAL HOJE, O QUE FALTA CONECTAR E O PLANO EM ONDAS

## 9.1 O retrato em uma frase

**Os sistemas existem e têm muitas telas, mas quase nenhum entrega ao seguinte.** O pedido de hoje anda pelo Bitrix24 (como especificação), por WhatsApp no celular, por planilhas e pelo Painel Financeiro da VPS. Das 45 etapas da jornada (Parte 3), **só quatro passagens entre sistemas existem nas duas pontas**, e todas incompletas: crédito Champions ⇄ Finance (~120 análises em produção), item Champions → Supply (só ida, 284 presas sem valor), O.S. pronta Design → Fast (sem arquivo nem pedido) e Gifts/Zapp lendo cliente do Singu. Dos 39 eventos da malha-alvo (Parte 7), 2 existem, 15 existem pela metade e 22 não existem.

## 9.2 Placar da jornada (HOJE)

| Fase | Passos | [REAL] ponta a ponta | [PARCIAL] | [PLANEJADO] / [QUEBRADA] |
|---|---|---|---|---|
| 0 Captação | P01–P05 | — | P02, P03, P04, P05 | P01 |
| 1 Orçamento | P06–P13 | P07 (montagem no Gifts) | P06, P11, P12, P13 | P08, P09; **P10 quebrada** |
| 2 Pedido | P14–P19 | P14, P16 | P18 | P15, P17, P19 |
| 3 O.S. e compra | P20–P25 | — | P20, P21, P22, P24 | P23, P25 |
| 4 Logística de entrada | P26–P27 | — | P26, P27 | — |
| 5 Operação SP | P28–P34 | — | P28–P31, P32, P33, P34 | P32b |
| 6 Faturar e expedir | P35–P39 | — | P35–P39 (NF real fora do Finance V2) | — |
| 7 Depois da entrega | P40–P45 | — | P40, P42, P43, P44 | P41, P45 |

## 9.3 As 12 conexões que faltam, em ordem de impacto

| # | Conexão | Por que trava a empresa | Evidência |
|---|---|---|---|
| C1 | **Gifts → Champions: orçamento completo** (cabeçalho + itens + gravação + grupo de produção + mockups), apontando para o banco certo | Sem isso o vendedor não vê o orçamento no Champions e nada da jornada começa | `Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16` aponta para o banco antigo `rapjswienfhkobhlamxb` |
| C2 | **Champions lê cliente do Singu** (`singu_empresa_id`) em vez de casar por e-mail | Cadastro duplicado e dados de faturamento errados | Champions `20261001190000_dedupe_unique_constraints.sql:81` |
| C3 | **Champions → Zapp: envio** (proposta, formalização, avisos) pela API do Zapp | Regra "toda comunicação pelo Zapp"; hoje 8 sistemas mandam WhatsApp direto | `public-api` do Zapp responde 410; gateway `integration-send` só planejado |
| C4 | **Champions → Design: item do pedido vira O.S.** (com pedido, item, especificação) | O.S. é digitada à mão e sem número de pedido | dossiê Design §7 |
| C5 | **Design → Supply e Design → Fast com o arquivo e a especificação** | Fast recebe ordem sem arquivo, cores e pedido | dossiê Fast §7 |
| C6 | **Supply → Finance: pedido de pagamento** e volta do comprovante | Regra "Compras só paga com autorização do Financeiro"; Supply e Finance têm pagamentos próprios duplicados | dossiês Supply/Finance |
| C7 | **Supply → Loggi: coleta autorizada** e **Loggi → Estoki: recebimento esperado** | A coleta não avisa ninguém; Estoki recebe "no escuro" | dossiês Loggi/Estoki |
| C8 | **Estoki → Fast: triagem aprovada libera a gravação**; Fast → Estoki: gravado/embalado | Fast não sabe se o material chegou; aprovar a triagem não move nada | dossiê Estoki §7 |
| C9 | **Estoki → Finance + Loggi: pedido completo** → NF (Finance) → despacho (Loggi) | NF real sai fora do Finance V2; despacho exige NF digitada | dossiês Finance/Loggi |
| C10 | **Todos → Champions: status por item** (tabela de 17 status da Parte 3) | O vendedor não tem como informar o cliente; ninguém grava além de `confirmed` | Champions `orders.status` |
| C11 | **Champions → Singu: compra registrada** (ativa cliente, carteira, RFM) | Carteira e rodízio sem base real | `registrar_pedido_erp` quebrado |
| C12 | **DP V3 → todos: colaborador, cargo, departamento** | Cada sistema tem seu cadastro de pessoas; nenhum guarda `dp_colaborador_id` | auditoria de duplicação §2.2 |

## 9.4 Plano de conexão em ondas

Princípio: **uma onda só começa quando a anterior estiver funcionando com pedido real** (e conferida por consulta no banco), e cada ponte com o Bitrix é desligada quando o passo correspondente estiver no sistema próprio. As ondas de dados (Parte 2.6) correm em paralelo: a chave do dono entra antes da conexão que precisa dela.

| Onda | Objetivo de negócio | Conexões | Pré-requisitos de dados | Pode desligar no Bitrix |
|---|---|---|---|---|
| **1 — O vendedor vende no sistema próprio** | Orçamento do Gifts chega ao Champions, sai pelo Zapp, volta aprovado, vira pedido com crédito | C1, C2, C3 (envio da proposta e formalização) + P13 motivo de perda + P17 formalização | `singu_empresa_id`, `gifts_produto_id`, `gifts_orcamento_id`; segredos do Zapp↔Singu | Orçamento, robô 1714, Negócio funil 30, SPA 2006 |
| **2 — O pedido vira O.S. e compra** | Cada item vai ao Design e ao Supply com o pedido; Supply paga pelo Finance | C4, C5, C6 + alçada no Supply | `champions_pedido_id` no Design/Supply/Finance; `gifts_tecnica_id` único; fornecedores no Singu (tela nova) | Artes 1114/1118, Compras 2.0, Contas a Pagar 1136 |
| **3 — O material anda até SP e é produzido** | Coleta → recebimento → triagem → gravação → manuseio, com status no Champions | C7, C8, C10 (parte operacional) | `supply_pedido_compra_id`, `design_os_id`, `loggi_coleta_id`; transportadoras no Singu | Logística, Lalamove 1690, Expedição Entradas, Recebimento 2178, Gravação, Manuseio |
| **4 — Faturar, entregar e receber** | NF e boleto no Finance V2 (fim do Painel da VPS), despacho e rastreio no Loggi, cobrança pelo Zapp | C9, C10 (final), C11 | `finance_titulo_id` ligado ao `champions_pedido_id` (fim do `bitrix_deal_id`) | NF, Boleto, Saídas, Entregas, Contas a Receber |
| **5 — Pessoas, IA e gestão** | DP abastece todos; IA de cada sistema no Fator X; painel de diretoria | C12; migração das funções de IA para o Fator X; Visão/Sentinela/Task lendo o DP | `dp_colaborador_id` em todos os logins; `fatorx_agente_id` | DP, RH, Produtividade, Metas; aposentadoria final |

## 9.5 O que cada sistema precisa fazer (lista de trabalho por sistema)

| Sistema | Precisa **receber** | Precisa **enviar** | Precisa **deixar de fazer** (duplicação) |
|---|---|---|---|
| Promo Gifts V4 | status do orçamento (Champions); mockup (Design) | orçamento completo ao Champions; layout ao Design; catálogo/técnicas por API | `sync-quote-bitrix`; `suppliers` próprio (passa a ler Singu); duas tabelas de técnica |
| Promo Champions V2.1 | orçamento (Gifts); crédito (Finance); status de todos | pedido/itens a Finance, Design, Supply, Loggi, Singu; mensagens ao Zapp | `clients`, `products`, `suppliers` próprios; WhatsApp direto; sincronia Bitrix |
| SINGU V2 | empresas do Lux; leads dos sites; compras do Champions | empresa/contato/fornecedor/transportadora por API; carteira | `clients` e `customers` internos; WhatsApp próprio; webhook do Bitrix |
| Zapp Web V2 | pedidos de envio de todos os sistemas | conversa encerrada ao Singu/Champions | `contacts` próprio como cadastro (vira vínculo ao Singu); `products` próprio |
| Promo Finance V2 | pedido, pedido de pagamento, pedido completo | crédito, pagamento efetuado, NF, título pago | `clientes`, `fornecedores`, `pedidos_compra` próprios; NF simulada; pontes Bitrix |
| Promo Design V2 | item do pedido; layout do Gifts; aprovação de Compras | O.S. fechada (Supply/Fast); mockup (Gifts) | `clients`, `catalog_products` próprios |
| Promo Supply V2 | itens (Champions), O.S. (Design), pagamento (Finance), recebimento (Estoki) | compra emitida, pagamento solicitado, coleta autorizada, status | `pagamentos`, `/recebimento`, `/estoque` próprios; `fornecedores` próprio |
| Loggi Flow V2 | coleta autorizada, romaneio pronto, NF | coleta realizada, frete selecionado, despachado, entregue | `clientes`, `fornecedores`, `transportadoras` próprios (dados de API ficam); WhatsApp direto |
| Lalamove V2 | corrida pedida pelo Loggi | status da corrida ao Loggi | envio direto de reserva pela Evolution; ponte Bitrix |
| Estoki V2 | recebimento esperado, O.S., NF autorizada | conferido, triado, completo, despachado | `orders` (venda), `purchase_orders`, `clientes`, `suppliers` próprios; 23 funções de frete |
| Fast Gravações V2 | O.S. + material liberado | gravado, perdas, embalado | `techniques` próprias; ponte Bitrix |
| DP V3 | — | colaborador/cargo/departamento a todos; comunicados pelo Zapp | sincronia com Bitrix; WhatsApp direto |
| Fator X V2 | pedidos de execução de agentes | respostas | escrita direta no Singu/Gifts (DataHub) |
| Promo Lux V2 | — | empresa ICP ao Singu | `oracle-push-bitrix` |
| Hello V3 | telefones do Singu | ligações ao Champions/Singu | contatos vindos do Bitrix |
| Visão, Sentinela, Task Gifts | colaboradores do DP | alertas pelo Zapp; indicadores | cadastros próprios de pessoas; WhatsApp direto |
| Sites (Promo Brindes V1, Premium, Sicoob) | catálogo do Gifts | lead/pedido ao Singu + Champions | e-mail para o adm01 como "entrega"; WhatsApp direto |

## 9.6 Riscos e alertas encontrados durante a auditoria

| Alerta | Onde | O que fazer |
|---|---|---|
| Segredo (token do GitHub) dentro de conversa arquivada | `~/Acervo-IA` conversa `2025-12-26_sicoob-premium_2834102b.md` | Rotacionar o token |
| Credencial em arquivo do servidor | `\\192.168.1.200\Gestão\40 - SISTEMAS\…\PROMPT_CONTINUACAO_SENTINELA.md:11` | Rotacionar e mover para o cofre |
| Histórico do repositório público do Sentinela com segredo | dossiê Sentinela | Rotacionar |
| Credenciais expostas do Lalamove | dossiê Lalamove | Rotacionar |
| Incidentes de segredo no Task Gifts e no `migrate-helper` do Match | dossiês Task Gifts / Match | Conferir rotação |
| Fator X grava/apaga direto em Singu e Gifts | `datahub-query/index.ts:704,781,844,877` | Trocar por API do dono (onda 3 de dados) |
| Purga de 730 dias no Zapp contradiz "mensagens não expiram" | migration do Zapp (#3702) | Decisão do dono (Parte 10) |
| 474 itens Zapp → Singu parados por falta de 2 segredos | dossiê Zapp | Só o dono pode cadastrar os segredos |
| Servidor MCP do Bitrix "full" aberto sem credencial (acesso total ao REST, inclusive gravar e apagar) | `bitrix24-full-mcp-server.adm01.workers.dev` | Exigir `MCP_SECRET` ou desligar |
| Código de webhook do Bitrix escrito em texto aberto dentro de fluxo do n8n | fluxo `Rodizio de Cliente` (provavelmente outros) | Rotacionar e mover para credencial do n8n |
| CI vermelha na `main` | DP V3 (5 issues), Zapp (6), Loggi (1) em 06/12 | Investigar antes da onda que usar o sistema |


---

# PARTE 10 — DECISÕES QUE SÓ O DONO PODE TOMAR

Cada decisão traz uma **recomendação** (o que a engenharia faria) para o dono apenas aprovar ou trocar. Até decidir, o manual segue a recomendação marcada.

## 10.1 Já decididas (registradas)

| # | Decisão | Quando |
|---|---|---|
| D-01 | **Promo Champions V2.1 é o centro e dono do pedido**; os outros sistemas recebem e devolvem status | arquitetura aprovada (Acervo-IA, `ecossistema-sistemas.md`) |
| D-02 | **Bitrix24 sai** ao fim da implantação; modo "arquivo só-leitura"; nada de processo migra (cartões eram teste) | plano D13 |
| D-03 | **Fontes da verdade**: produtos e personalização = Gifts; colaboradores e cargos = DP V3; clientes, fornecedores e transportadoras = Singu; agentes de IA = Fator X; toda comunicação interna e automática = Zapp; Lux cadastra no Singu; Zapp e Hello leem telefones do Singu; Visão, Sentinela e Task Gifts interagem com o DP; Fuxico liga o Gmail ao Champions/Supply | 06/12/2026 |
| D-04 | Promo Brindes V1, Brindes Sicoob V2 e Promo Brindes Premium V1 são **sites dos clientes** | 06/12/2026 |
| D-05 | Sales Machine é **portado para o Champions** | D21 |
| D-06 | Entrega em várias filiais (Negócio Distribuído) **descartada** | regra D6 |
| D-07 | Nenhuma informação sai do sistema (sem exportar/baixar/copiar/imprimir dados novos) | regra do dono |

## 10.2 Pendentes

| # | Pergunta | Recomendação | Por quê |
|---|---|---|---|
| **D-08** | Onde fica o **painel da diretoria** (vendas, operação, dinheiro em uma tela)? | **No Champions** (módulo "Diretoria"), lendo os status que todos devolvem ao pedido + títulos do Finance. O fluxo n8n `Resumo Diario Executivo` vira a versão diária por WhatsApp (pelo Zapp) | O Champions já recebe tudo do pedido; evita mais um sistema. Hoje não existe painel de diretoria em nenhum sistema |
| **D-09** | Recrutamento: **Match** ou o módulo `/recrutamento` do **DP V3**? | **DP V3** (dono das pessoas); Match vira fonte de candidatos ou é aposentado | Hoje há dois sistemas e nenhum entrega o contratado à admissão |
| **D-10** | Pagamento a fornecedor: Supply tem `pagamentos` próprio e Finance tem `pedidos_compra` próprio | **Supply só pede; Finance só paga** (Supply perde a tela de pagamento; Finance perde a de pedido de compra) | Regra do negócio: Compras só paga com autorização do Financeiro |
| **D-11** | Para onde vai a **O.S. fechada**: Supply, Fast ou ambos? | **Ambos, conforme o destino da gravação**: interna → Fast; externa/fabricado → Supply (que envia ao fornecedor/gravadora) | Hoje a O.S. vai ao Fast sem arquivo e ao Supply sem pedido |
| **D-12** | Regra **Lalamove × transportadora** (Q59) | Corrida urbana dentro da Grande SP (fornecedor ↔ gravadora ↔ Promo, e entrega urbana) → **Lalamove**; resto → **transportadora via Loggi**; o **Loggi decide sempre** | Hoje não há regra escrita; Lalamove e Loggi não se falam |
| **D-13** | Limite de corrida Lalamove **sem aprovação** | Até R$ 150 na Grande SP sem aprovação; acima, Coordenação de Logística aprova | Valor sugerido no plano; precisa do dono |
| **D-14** | **Purga de 730 dias** no Zapp contra a regra "mensagens não expiram" | **Não apagar**; arquivar mensagens antigas em armazenamento frio | Regras "zero perda" e "proibido excluir" |
| **D-15** | **Rastreio de e-mail**: Fuxico ou Sales Machine/Champions? | **Fuxico** (dono do Gmail), entregando ao Champions | Evita dois rastreadores |
| **D-16** | **People Hub** (RH paralelo ao DP; último commit em 08/11) | **Absorver no DP V3** o que falta (12 funções listadas no dossiê) e arquivar | Dois RH violam a fonte da verdade |
| **D-17** | Dono do cadastro das **empresas do próprio grupo** (CNPJs emissores: Brasil Marcas, João Batista, Joaquim Ataides): DP ou Finance? | **Finance** (emite NF, boletos, contas bancárias); DP só lê | É dado fiscal |
| **D-18** | Fronteira **Hello × Zapp** | **Hello = voz** (telefonia, discador, gravação de ligação); **Zapp = texto** (WhatsApp, e-mail, chat interno). Ambos registram no Singu/Champions | Dois omnicanais duplicam conversas |
| **D-19** | **Pedidos do portal Sicoob e dos sites** entram no Champions? | **Sim**: todo pedido vira pedido do Champions, no vendedor da carteira, e segue a mesma jornada | Sem isso, operação, NF e cobrança ficam paralelas |
| **D-20** | **Formalização do pedido por e-mail** (removida do Bitrix em 2026) volta? | **Sim**, no Champions (P17), com PDF do pedido e "de acordo" do cliente registrado | Pedido do dono no texto do objetivo ("aprovado via e-mail") |
| **D-21** | **Comissão** liberada quando? | Apurada na venda ganha; **liberada para pagamento quando o título é pago** | Evita pagar comissão de venda não recebida |
| **D-22** | **Reanálise de crédito** de cliente recorrente | Reanalisar quando o pedido passar do limite ou a análise tiver mais de 90 dias | Plano do Finance; hoje só na 1ª venda |
| **D-23** | **Segredos** que só o dono pode cadastrar (Zapp ↔ Singu: 474 itens parados) e **login do conector Bitrix24** | Dono cadastra os 2 segredos; acesso ao Bitrix fica pelo servidor "full" **depois de protegido** | Dependências físicas do dono |
| **D-24** | Fluxos n8n do processo ainda sendo alterados para o **Bitrix** (Lalamove, NF, entrega confirmada, aprovação, 30/11 a 05/12) | **Congelar mudanças de processo no Bitrix**; novas automações só gravando no sistema dono | Evita retrabalho no desligamento |

---

# GLOSSÁRIO

| Termo | Significado |
|---|---|
| **Orçamento** | Proposta com produtos, personalização, preço e prazo, montada no Gifts |
| **Pedido** | Orçamento aprovado e convertido no Champions; tem itens |
| **Item** | Cada produto do pedido; anda sozinho pela operação (O.S., compra, gravação) |
| **Grupo de produção** | Pronta-entrega liso, fabricado liso, fabricado personalizado, gravação externa — define a ordem O.S./compra |
| **O.S.** | Ordem de Serviço: especificação técnica da personalização (técnica, local, tamanho, cores, tiragem, arte final), feita no Design |
| **Mockup / layout** | Imagem do produto com a marca do cliente, para o orçamento |
| **Tiragem** | Quantidade a mais para cobrir perdas (+2% padrão) |
| **Peça piloto / 1ª peça** | Primeira peça produzida, aprovada antes da produção total e guardada |
| **Triagem / CQ** | Conferência de qualidade do material recebido contra a O.S. (AQL, fotos, repescagem) |
| **Manuseio** | Embalagem, kits, selagem, shrink, contagem |
| **Romaneio** | Lista dos volumes e pesos do pedido para despacho |
| **NF de remessa / de faturamento** | Nota de transporte sem venda / nota de venda |
| **Alçada** | Valor acima do qual um pagamento ou desconto precisa de aprovação |
| **Carteira / rodízio** | Clientes atribuídos a um vendedor; empresas sem compra voltam ao "anel" para outro vendedor |
| **ICP** | Perfil de cliente ideal usado pelo Lux para escolher empresas |
| **SDR / Closer** | Prospector / vendedor que fecha e cuida da carteira |
| **Fonte da verdade (dono do dado)** | Único sistema onde a informação é criada e corrigida |
| **Espelho somente leitura** | Cópia local alimentada só por evento do dono, sem edição |
| **Evento** | Aviso que um sistema manda ao outro quando algo acontece (ex.: `pedido.criado`) |
| **Outbox** | Fila de eventos com reenvio automático, usada entre Champions e Finance/Supply |
| **SPA** | "Smart Process" do Bitrix24: um kanban customizado |
| **Robô / BizProc** | Automação do Bitrix ao entrar numa etapa / processo de negócio |
| **[REAL] / [PARCIAL] / [PLANEJADO] / [QUEBRADA]** | Funciona com evidência / existe mas incompleto ou sem uso / só no plano / existe e não funciona |
| **NÃO VERIFICADO** | Não foi possível provar com código, banco ou documento |
| **RV / SP** | Polo Rio Verde (escritório) / polo São Paulo (operação) |


---

