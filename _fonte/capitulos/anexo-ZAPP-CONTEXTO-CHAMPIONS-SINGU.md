# ANEXO — O QUE O ZAPP WEB V2 RECEBE DO SINGU E DO PROMO CHAMPIONS (E O QUE DEVOLVE)

> Levantamento somente leitura em 06/12/2026. Código lido na `main` de cada repositório: Zapp_Web_V2 `5c03edc4292`,
> Singu_V2 `d1a028337`, Promo_Champions_V2.1 `358f1da28b`, Hello_V3 `d7106bf9`, Fuxico_V2 `d58d4d7b`.
> Bancos: só consultas de leitura (SELECT) no Singu (`pgxfvjmuubtbowutlide`, conferido pela presença das funções
> `sync_interaction_from_zapp`/`registrar_pedido_erp`) e no Zapp (`tnnnlkbymytvtqngbbqh`, conferido pela fila
> `crm_sync_outbox` e pela função `lgpd_purge_por_prazo`). Nenhum dado pessoal foi copiado: só contagens.
>
> **Critério do dono:** nenhum sistema está em produção; tabela vazia não é falha. Aqui se avalia **o que está construído**,
> não o uso. Contagens aparecem só quando mostram um defeito de construção.
>
> **Marcas:** **[CONSTRUÍDO]** existe e tem teste · **[CONSTRUÍDO, SEM TESTE]** existe, sem teste automático ·
> **[PARCIAL]** existe uma parte ou está ligado à fonte errada · **[A CONSTRUIR]** não existe no código ·
> **[DEFEITO]** existe e não funciona como deveria.
>
> Caminhos: `Zapp/` = `~/projetos/Zapp_Web_V2/`, `Singu/` = `~/projetos/Singu_V2/`, `Champions/` =
> `~/projetos/Promo_Champions_V2.1/`, `mig/` = `supabase/migrations/`, `fn/` = `supabase/functions/`.

---

## 1. Por que isso importa para o atendimento

1. Quem abre uma conversa no Zapp precisa saber na hora **quem é a pessoa, de qual empresa, de qual vendedor ela é e em que pé
   está o negócio** (orçamento aberto, pedido em produção, boleto vencido) — sem abrir outros quatro sistemas.
2. A conversa precisa **cair no vendedor certo** (o dono da carteira no Singu), no **horário permitido** e respeitando quem
   pediu para não receber mensagem.
3. Tudo o que foi falado precisa **voltar** para o cadastro do cliente (Singu) e para o negócio (Champions), para que a
   próxima pessoa — ou o agente de IA do vendedor — continue do ponto certo.

---

## 2. O que o Zapp mostra e usa (vindo do Singu e do Champions)

Como funciona hoje: o Zapp lê o Singu por uma ponte própria (`Zapp/fn/crm-integration`), que busca o contato **pelo número de
telefone** a cada abertura da ficha. Do Champions o Zapp **não lê nada** (0 referências entre os dois repositórios).

| # | Informação | Origem (dono · tabela/função real) | Para quê no Zapp | Quem vê (RN-30) | Atualização | Estado no código | Evidência |
|---|---|---|---|---|---|---|---|
| Z-01 | **Identificação**: nome, como gosta de ser chamado, apelido, cargo, departamento, empresa e logo | **Singu** · `contacts`, `companies` · RPC `get_contact_sidebar_by_phone` e `get_contact_360_by_phone` | Saudação e identificação; cabeçalho e painel lateral do contato | Todos os perfis que atendem o contato (hoje: qualquer atendente que vê a conversa) | Consulta ao abrir a ficha | **[CONSTRUÍDO]** — a RPC do Singu quebrava para todo contato encontrado até o conserto de 19/10 | `Zapp/fn/crm-integration/index.ts:811-825`; `Singu/mig/20261019144500_fix_sidebar_rpc_empresa_influencers.sql:1-10,89-118`; testes `Zapp/src/components/inbox/contact-details/sidebar/__tests__/` |
| Z-02 | **Vínculo estável** contato do Zapp ↔ contato do Singu | Zapp `crm_contact_links` | Não depender só do telefone (troca de número, número compartilhado) | — | Gravado quando a interação sincroniza | **[PARCIAL]** — a estrutura existe, mas só é preenchida pela volta (V-02), que está parada: **0 vínculos** em 06/12 | `Zapp/mig/20260908180000_crm_contact_links_and_sync_outbox.sql`; `Zapp/fn/crm-integration/index.ts:630` |
| Z-03 | **Perfil comportamental** (DISC, estilo de comunicação, rapport, objeções com roteiro) | **Singu** · `contact_behavior`, `contact_personality`, `contact_rapport_strategy`, `contact_objection_scripts` (mesma RPC) | Painel lateral e copiloto: como falar com aquela pessoa | **Deveria** ser só o vendedor da carteira e o gestor; **hoje** qualquer atendente que vê a conversa | Consulta | **[CONSTRUÍDO]** (leitura); filtro por carteira **[A CONSTRUIR]** | `Singu/mig/20261019144500_…sql:151-380`; `Zapp/src/components/inbox/contact-details/sidebar/SinguProfileSection.tsx` (+ teste) |
| Z-04 | **Vendedor dono da carteira e SDR** — exibição | **Singu** · `customers.vendedor_id`, `vendedor_nome`, `sdr_id`, `data_entrada_carteira` (motor de rodízio, RN-03) | Mostrar de quem é o cliente | Comercial; gestor | Consulta | **[CONSTRUÍDO]** | `Singu/mig/20260401160405_create_rpc_contact_360_by_phone.sql` (bloco `customers`); `Zapp/src/components/inbox/contact-details/Contact360Helpers.tsx:160` |
| Z-05 | **Vendedor dono da carteira** — **roteamento da conversa** e linha do vendedor (plano-D7) | **Singu** (carteira) + Zapp (mapa vendedor ↔ número, ZA-03) | Conversa nova de cliente da carteira cai direto no vendedor dono, no número dele | Comercial | Consulta no nascimento da conversa + evento de troca de carteira | **[A CONSTRUIR]** — o Zapp distribui por regra própria (`client_wallet_rules` "número/conexão → atendente", **0 regras**) e por fila; **não lê a carteira do Singu**; não existe mapa vendedor do Singu ↔ usuário do Zapp ↔ colaborador do DP | `Zapp/mig/20261015213324_client_wallet_apply.sql:6-31`; achado B-06 de `validacao/V1-COMERCIAL.md` |
| Z-06 | **Status do cliente** (ativo/inativo/ICP) e **histórico de compras** (1ª e última compra, nº de pedidos, ticket médio, total) | **Singu** · `customers` (+ `customer_purchases`, alimentada por `registrar_pedido_erp`) | Painel: "cliente ativo, comprou há 40 dias, ticket R$ X" | Comercial; Financeiro | Consulta; Singu atualizado por evento de pedido do Champions | **[PARCIAL]** — a exibição existe; mas o Champions **não chama** `registrar_pedido_erp`, então os números não refletem os pedidos novos (é a decisão D42 pendente) | `Zapp/src/components/inbox/contact-details/Contact360Helpers.tsx:161-180`; `Singu/mig/20260924153509_rodizio_bloco1_erp_contract.sql:2` |
| Z-07 | **Segmento RFM** (recência, frequência, valor) | **Singu** · `company_rfm_scores` | Painel: prioridade do atendimento | Comercial | Consulta | **[CONSTRUÍDO, SEM TESTE]** | `Zapp/src/components/inbox/contact-details/ExternalContact360Panel.tsx:67` |
| Z-08 | **Aniversário e datas** | **Singu** · `contacts.data_nascimento` (datas da empresa: `companies.data_fundacao`; eventos de vida: `life_events`) | Destaque "aniversário este mês"; gancho de relacionamento | Comercial | Consulta | Aniversário **[CONSTRUÍDO]**; fundação e eventos de vida **[A CONSTRUIR]** (vêm na RPC, mas não são exibidos/lidos) | `Singu/mig/20261019144500_…sql:136`; `Zapp/src/components/inbox/contact-details/sidebar/PersonalSection.tsx:46-83` (+ teste) |
| Z-09 | **Telefones, e-mails e endereços** do contato e da empresa; **e-mail corporativo** | **Singu** · `contact_phones`, `contact_emails`, `company_*` | Painel; e-mail corporativo é o destino da formalização (RN-24) | Todos os perfis | Consulta | **[CONSTRUÍDO]** | `Singu/mig/20261019144500_…sql:89-118` (`email_corporativo`) |
| Z-10 | **Marca do cliente** (logo, cores, Pantone, manual — DD-38) | **Singu** · `companies.logo_url`, `logo_color_url`, `logo_mono_url`, `cores_marca`, `brand_colors` | Painel; cartão de produto/mockup enviado ao cliente com a marca certa | Comercial; Artes | Consulta | **[PARCIAL]** — logo aparece; `cores_marca` chega ao Zapp mas **nenhuma tela mostra**; **Pantone (C/U) e manual de marca não existem como campo** no Singu (colunas conferidas no banco em 06/12) | `Singu/mig/20260401160405_…sql:209-210`; `Zapp/src/types/contact360.ts:92` |
| Z-11 | **Opt-in / opt-out / LGPD** | **Singu** deveria ser o mestre do consentimento | Não mandar marketing a quem pediu; bloqueio total a quem pediu "não me mande nada" | Todos | Evento | **[PARCIAL]** — há **três listas separadas**: Zapp (supressão do Talk X/Multiplix, só campanhas), Champions (supressão de e-mail) e Singu (`sms_opt_outs`, por usuário); o contato do Singu **não tem campo de consentimento**; nenhuma lista conversa com a outra | `Zapp/mig/20261108100000_talkx_suppression_reasons.sql:420`; `Zapp/fn/multiplix-send/index.ts:437-443`; `Singu/fn/send-sms-campaign/index.ts:83`; rota `/admin/supressao-emails` do Champions |
| Z-12 | **Bloqueios** (cliente inadimplente — RN-09; "não me mande nada"; empresa inativa) | Finance (via Champions) e Singu | Aviso no painel; impedir venda a prazo; impedir marketing | Comercial; Financeiro | Evento | **[A CONSTRUIR]** — o Zapp só tem o bloqueio do próprio WhatsApp (bloquear o número no aparelho), que é local | `Zapp/fn/evolution-api/index.ts:1710`; teste `ContactActionButtons.bloqueio.test.tsx` |
| Z-13 | **Horário permitido** (RN-17: transacional 7h–21h todos os dias; marketing seg–sex 8h–18h — D11; feriados) | Regra do dono + calendário útil do **Champions** | Segurar mensagem fora do horário; classe transacional × marketing | Todos | Configuração + consulta do calendário | **[PARCIAL]** — janela de horário só nas campanhas do Multiplix; envio 1-a-1 **não tem classe de mensagem** (`message_class` = 0 ocorrências no código) e não lê feriados | `Zapp/fn/multiplix-send/index.ts:573,889-911` |
| Z-14 | **Orçamento enviado e status** (enviado, aprovado, recusado, vencido — RN-05: 7 dias) | **Champions** · `quotes.status`, `quotes.valid_until`, `pdf_url` | Aba de vendas da conversa: "orçamento ORC-… enviado há 3 dias, vence sexta" | Comercial | Evento + consulta | **[DEFEITO]** — a aba "SalesView → Propostas em aberto" lê a tabela **local** `sales_deals` do Zapp (0 linhas), não o Champions; o Champions não expõe cotação ao Zapp | `Zapp/src/components/inbox/tabs/SalesViewTab.tsx:18-40`; `Zapp/src/hooks/crm/useContactCrm360.ts:136` |
| Z-15 | **Pedido e etapa atual com prazo** (linha do tempo P1, prazo Normal/Risco/Atrasado P3) | **Champions** · `orders.status`, `order_status_events` | Responder "onde está meu pedido?" sem perguntar a ninguém | Comercial; Logística; Financeiro | Evento | **[A CONSTRUIR]** nos dois lados — o Zapp não lê pedido; no Champions as etapas `preparing/shipped/delivered` não têm quem grave e as etapas reais (triagem, gravação, expedição) não existem | dossiê Champions §4.4 (`Champions/mig/20260422151947_…sql:6`) |
| Z-16 | **Cadência e follow-up** (se o contato está numa cadência, próximo toque, pausa quando ele responde) | **Champions** · `sequence_*`, `cadences`; pausa por `auto_pause_enrollment` | Vendedor vê o próximo passo; resposta no WhatsApp pausa a cadência | Comercial | Evento | **[A CONSTRUIR]** no Zapp. No Champions a pausa existe **[CONSTRUÍDO, SEM TESTE]**, mas escuta a Evolution direto, não o Zapp. O Singu tem um terceiro motor de sequência (`sequence_pause_on_interaction_reply`) | `Champions/fn/whatsapp-inbound-webhook/index.ts:484-485` |
| Z-17 | **Crédito e cobrança** (crédito da 1ª venda; boletos em aberto/vencidos — leitura do Finance via Champions) | **Finance** (dono) → **Champions** (`orders.credit_status`) | Painel: "aguardando crédito", "boleto vencido há 12 dias"; mandar 2ª via | Financeiro; Comercial (só leitura) | Evento | `credit_status` **[CONSTRUÍDO, SEM TESTE]** no Champions; boleto/título **[A CONSTRUIR]** (o Champions não guarda boleto). Conflito: a régua de cobrança do Finance manda WhatsApp **sem o Zapp** | `Champions/mig/20261128130000_analise_credito_primeira_venda.sql:25-35`; `~/projetos/Promo_Finance_V2/fn/executar-regua-cobranca/index.ts:253-259` |
| Z-18 | **Pós-venda / NPS** | **Champions** · `nps_surveys`, `support_tickets` | Mostrar última nota e chamado aberto antes de responder | Comercial; CS | Evento | **[PARCIAL]** — o Zapp tem CSAT/NPS **próprio** no encerramento da conversa (duplica o do Champions) e não lê o do Champions | dossiê Zapp §3.2 (Chat → encerramento); dossiê Champions §3.3 |
| Z-19 | **Lead novo / contato sem dono** (RN-06: gestor distribui na mão) | **Singu** (fila de distribuição) | Mensagem de número desconhecido → `lead.criado` → fila do gestor | Gestor comercial | Evento | **[A CONSTRUIR]** no Zapp (ZA-21); Singu tem tela de distribuição manual **[PARCIAL]**; o Champions tem roteamento **automático** de leads, que contradiz a RN-06 (achado D-05) | `Singu/src/components/lead-routing/QuickDistributeWidget.tsx` |
| Z-20 | **Perfil por departamento** (RN-30: Comercial, Compras, Logística, Financeiro…; cargo vem do DP V3) | **DP V3** (`acesso.provisionar`) | Cada time abre o Zapp com a sua lista de contatos, linhas, painel e modelos | — | Evento do DP | **[A CONSTRUIR]** — o Zapp só tem papéis admin/supervisor/atendente; cargo é texto livre (`profiles.job_title`) | dossiê Zapp §5 |

**Duas observações de segurança que mudam decisão**

- A ponte lê o Singu com a **chave de serviço do Singu guardada no Zapp** e não filtra por carteira: quem vê a conversa vê
  tudo do cliente, inclusive o perfil comportamental (Z-03). As consultas genéricas (`select`, `rpc`) e a edição (`mutate`)
  ficam restritas a administrador/supervisor (`Zapp/fn/crm-integration/index.ts:884-886,895-905,969-975`).
- O Zapp **edita o cadastro mestre do Singu** (nome, cargo, CPF, data de nascimento, CNPJ, ramo…) quando o usuário é
  administrador/supervisor (`Zapp/fn/_shared/crm-integration-contract.ts:23-37`; `crm-integration/index.ts:969-980`).
  Isso vai contra a regra "o Zapp lê do Singu" (seção 4) — ver decisão Z-D3.

---

## 3. O caminho de volta: o que o Zapp devolve ao Singu e ao Champions

| # | O que volta | Para quem | Como (hoje ou desenhado) | Estado no código | Evidência |
|---|---|---|---|---|---|
| V-01 | **Envio de mensagem pelos outros sistemas** (pré-requisito de toda volta: o Champions manda proposta, cadência e aviso de pedido **pelo Zapp**) | Champions, Finance, Supply, Loggi… | Função assinada de envio com linha do vendedor, classe da mensagem e id de idempotência (ZA-01) | **[A CONSTRUIR]** — a API pública do Zapp responde 410 "desligada"; o envio interno exige usuário logado | `Zapp/fn/public-api/index.ts:7`; `Zapp/supabase/config.toml:49-50` |
| V-02 | **Interação registrada e último contato** | Singu (`interactions`; o gatilho do Singu atualiza o último contato) | Encerramento da conversa → fila `crm_sync_outbox` → robô a cada 2 min → RPC `sync_interaction_from_zapp` (canal, direção, assunto, resumo, sentimento, nº de mensagens, atendente, id da conversa) | **[DEFEITO]** — faltam os 2 segredos da fila; **474 itens parados** (26/09–05/10), 6 com falha, 1 descartado; só nasce item quando alguém **encerra** a conversa na tela; no Singu há só **4 interações vindas do Zapp**, a última de 02/04/2026 | `Zapp/mig/20260908180000_crm_contact_links_and_sync_outbox.sql:60-90`; `Zapp/mig/20261204170000_crm_sync_health_motor.sql:22,69`; `Zapp/fn/crm-integration/index.ts:55-85,600-650` |
| V-03 | **Conversa ligada ao cliente** | Singu | Vínculo estável contato ↔ contato (Z-02) | **[PARCIAL]** — depende da V-02 | `Zapp/fn/crm-integration/index.ts:630` |
| V-04 | **Conversa ligada ao orçamento/pedido** | Champions e Singu | Id do orçamento/pedido junto da interação | **[A CONSTRUIR]** — a RPC do Singu não tem campo de pedido/orçamento (11 parâmetros, nenhum de negócio) | assinatura `sync_interaction_from_zapp(p_phone, p_channel, p_direction, p_assunto, p_resumo, p_conteudo, p_sentiment, p_message_count, p_duration_seconds, p_agent_name, p_zapp_conversation_id)` — consultada no banco do Singu em 06/12 |
| V-05 | **Mensagens de proposta e aceite** ("pode fechar") | Champions | Repasse da mensagem recebida ao app dono do negócio (ZA-02); "pode fechar" vira **intenção de aceite**, não aceite | **[A CONSTRUIR]** — o Champions recebe respostas da **Evolution direto** (`whatsapp-inbound-webhook`), não do Zapp | `Champions/fn/whatsapp-inbound-webhook/index.ts:20-30` |
| V-06 | **E-mail de formalização** (RN-24: WhatsApp não formaliza) | Champions → e-mail corporativo do contato (lido do Singu, Z-09) | Ao receber a intenção de aceite, o Champions reenvia o e-mail de formalização e avisa o vendedor | **[A CONSTRUIR]** — "formaliz" = 0 ocorrências no código do Champions | `grep -ril formaliz Champions/supabase/functions Champions/src` = 0 |
| V-07 | **Opt-out** (pediu para sair) | Singu (mestre) e Champions | Evento de descadastro vale para toda mensagem de marketing de todos os sistemas (ZA-07) | **[A CONSTRUIR]** — a supressão do Zapp é local e só para campanhas | ver Z-11 |
| V-08 | **Lead novo** (mensagem de número sem dono) | Singu (fila do gestor) e Champions | `lead.criado` com origem WhatsApp/e-mail (ZA-21; plano-D8) | **[A CONSTRUIR]** | plano `claude-planos-10-Zapp_Web_V2.md` ZA-21 |
| V-09 | **Edição de cadastro** | Singu | Hoje o Zapp grava direto no banco do Singu (campos limitados) | **[CONSTRUÍDO]**, mas **contra a regra** da seção 4 | `Zapp/fn/_shared/crm-integration-contract.ts:23-37` |

---

## 4. Linha do tempo de interações do contato (Singu)

**Regra do dono (06/12/2026):** toda interação com o contato fica registrada no banco do contato no **Singu** — mensagens de
WhatsApp, ligações de WhatsApp, e-mails, ligações de voz e **SMS** (enviado e recebido) — e fica guardada **para sempre**.

### 4.1 De onde vem cada canal

| Canal | Sistema dono do canal (de onde deve sair) | O que existe hoje | Chega ao Singu hoje? | Estado | Evidência |
|---|---|---|---|---|---|
| **WhatsApp — mensagens** | **Zapp** | Zapp guarda cada mensagem (`messages`) | Só um **resumo por conversa encerrada**, pela fila parada (V-02) | **[DEFEITO]** | V-02 |
| **WhatsApp — caminho paralelo** | (não deveria existir) | O Singu tem **a sua própria ligação com a Evolution** e grava mensagens em `whatsapp_messages` | Sim, por fora do Zapp | **[PARCIAL]** — contraria "Zapp = toda comunicação" | `Singu/fn/evolution-webhook/messages.ts:102` |
| **Ligação de WhatsApp** | **Zapp** | Zapp registra a chamada (voz/vídeo, direção) na tabela `calls` | Não pelo Zapp. O Singu grava a chamada direto, pela sua própria Evolution | Zapp → Singu **[A CONSTRUIR]**; caminho direto do Singu **[PARCIAL]** | `Zapp/fn/_shared/evolution-webhook-handlers.ts:425-431`; `Zapp/mig/20251215025014_…sql:121`; `Singu/fn/evolution-webhook/events.ts:85-100` |
| **E-mail 1-a-1 do vendedor** | **Zapp** (Gmail do vendedor — plano-D8) | Zapp envia e lê o Gmail (`gmail-send`, `gmail-sync`, `gmail-webhook`, `gmail-cron-sync`); só **lê** a empresa do Singu para mostrar ao lado do e-mail | Não | **[A CONSTRUIR]** | `Zapp/fn/crm-integration/index.ts:661-810` (só leitura) |
| **E-mail — rastreio** (abriu, clicou, encaminhou) | **Fuxico** | Fuxico rastreia no Gmail pela extensão do Chrome | Não (0 referências a Singu/Zapp/Champions) | **[A CONSTRUIR]** | dossiê Fuxico §6 e linha 287 |
| **Ligação de voz** | **Hello V3** | Hello grava a ligação, transcrição e resumo em `contact_interactions` próprio | Não (HE-01/HE-02 só no plano) | **[A CONSTRUIR]** | `~/projetos/Hello_V3/mig/20261204250000_contact_interactions_estrutura_ausente.sql:16-25`; dossiê Hello linhas 390, 438 |
| **SMS** | **Recomendação: Zapp** (dono de toda comunicação; já há plano com o provedor SMSDev) | **Champions**: envio de SMS por Twilio dentro do envio multicanal (fora do Zapp); **Singu**: campanha de SMS por Twilio via conector do Lovable (removido de todos os projetos — plano-D40) + lista `sms_opt_outs`; **Finance**: régua de cobrança prevê SMS, mas responde "sem provedor"; **Zapp**: só o plano de 102 etapas; **Hello**: SMS aparece só como tipo de consentimento | Não | Zapp **[A CONSTRUIR]**; Champions **[CONSTRUÍDO, SEM TESTE]** (fora do desenho; sem credencial cadastrada nada sai); Singu **[PARCIAL]** (depende do conector Lovable — se ainda responde: NÃO VERIFICADO); Finance **[A CONSTRUIR]** | `Champions/fn/send-multichannel-message/index.ts:14,74-102`; `Singu/fn/send-sms-campaign/index.ts:7,83`; `~/projetos/Promo_Finance_V2/fn/executar-regua-cobranca/domain.ts:1` e `index.ts:262-264`; `Zapp/docs/integracoes/PLANO_GATEWAY_MENSAGENS_SMS_102_ETAPAS.md`; `~/projetos/Hello_V3/fn/record-consent/index.ts:32` |

### 4.2 O que o Singu guarda de cada interação

A tabela já existe: `Singu.public.interactions` (criada em `Singu/mig/20260109144945_baseline_tabelas_fundadoras.sql:159-180`,
ampliada depois — ex.: `Singu/mig/20260417004551_singu_fix_2_interactions_compat_trigger.sql:50-51`; colunas conferidas no banco
em 06/12). Há também `call_logs` (`Singu/mig/20260509170538_…sql:2-15`), segunda tabela para ligações, sem uso.

| Campo pedido pelo dono | Coluna que já existe | Estado |
|---|---|---|
| Data e hora | `data_interacao` | **[CONSTRUÍDO, SEM TESTE]** |
| Canal | `channel` (+ `type` antigo) — vocabulário não separa ligação de WhatsApp, ligação de voz e SMS | **[PARCIAL]** |
| Direção (recebida/enviada) | `direction` (+ `initiated_by` antigo) | **[CONSTRUÍDO, SEM TESTE]** |
| Quem atendeu (colaborador do DP) | `usuario_responsavel_id` (número antigo, não é o id do DP), `created_by`; o Zapp manda só o **nome** do atendente em texto | **[A CONSTRUIR]** (id do colaborador do DP V3) |
| Duração | `duracao_segundos` / `duration` | **[CONSTRUÍDO, SEM TESTE]** |
| Resumo e transcrição | `resumo`, `conteudo`, `transcription`, `sentiment` | **[CONSTRUÍDO, SEM TESTE]** |
| Gravação / anexo como **referência** (o arquivo fica no sistema dono) | `audio_url`, `anexos`, `attachments` | **[PARCIAL]** — guarda URL, falta o padrão "sistema dono + id do arquivo" |
| Pedido / orçamento ligado | — | **[A CONSTRUIR]** |
| Origem e id na origem (para não duplicar) | `source_system`, `external_id` | **[CONSTRUÍDO, SEM TESTE]** |

Leitura já pronta no Singu: `get_contact_timeline`, `get_company_timeline_v2`, `get_interaction_history` (funções existentes no
banco em 06/12) e o gatilho que atualiza o último contato (`sync_contact_last_interaction`).

### 4.3 Como chega e quem lê

- **Como chega:** cada sistema dono do canal emite **`interacao.registrada`** (um evento por interação) com: id na origem,
  sistema de origem, canal, direção, data/hora, contato (telefone/e-mail e, quando houver, id do Singu), colaborador do DP,
  duração, resumo/transcrição, referência da gravação/anexo, orçamento/pedido ligado. O Singu grava sem duplicar
  (`source_system` + `external_id`). A fila do Zapp (`crm_sync_outbox`) é o embrião disso — hoje **[DEFEITO]** (V-02).
- **Quem lê:**
  - **Zapp** — painel do contato ("Interações") **[CONSTRUÍDO]** (`Zapp/src/components/inbox/contact-details/ExternalContact360Panel.tsx:89`, lê pela RPC 360 do Singu).
  - **Champions** — linha do tempo 360º do cliente (CH-12) e pausa de cadência quando o cliente responde **[A CONSTRUIR]**.
  - **Hello V3** — ficha do cliente durante a ligação **[A CONSTRUIR]** (hoje o Hello importa contatos do Bitrix).
  - **Fator X** — memória do agente de IA de cada vendedor (RN-29) **[A CONSTRUIR]**.

### 4.4 Retenção e LGPD

- **Retenção (decisão do dono, 06/12/2026): o histórico de interações do contato no Singu — WhatsApp, ligação de WhatsApp,
  e-mail, ligação de voz e SMS — fica guardado para sempre, sem purga.** No banco do Singu não há nenhuma rotina agendada que
  apague interações (consulta em `cron.job`, 06/12: nenhuma).
- **Alinhamento com a DD-14 (Zapp: não apagar) — resolvido em 06/12/2026 (Z-D1 decidida e aplicada):** as 3 rotinas foram
  retiradas e os prazos foram para 36500 dias (Zapp #3714, mesclada 22:09 UTC; 0 jobs `lgpd-*`, ledger `20261204190000`;
  prova na Parte 9.7). **Atenção às Zapp #3709 e #3713** (abertas), que trazem
  `20261205150000_058_agendar_jobs_lgpd_purge.sql` e religariam `lgpd-purge-talkx-dados` e `lgpd-purge-voice-logs`:
  **não mesclar a 058 com esses jobs** (DD-45; voz do Zapp guardada para sempre, DD-101). Registro histórico de antes da
  #3714: o Zapp tinha **3 rotinas de expurgo ligadas**
  (`lgpd-purge-mensagens` 04:17, `lgpd-anonimiza-contatos` 04:27, `lgpd-purge-logs-90d` 04:37, horário do servidor) com prazo
  de **730 dias**. Elas falhavam por um erro de permissão, que **foi corrigido** em `Zapp/mig/20261204160000_lgpd1_guarda_aceita_cron.sql`
  (registrada como aplicada no banco). A partir da próxima execução elas **apagam o texto e a mídia** de mensagens com mais de
  730 dias e **anonimizam contatos** sem conversa nesse período (`…sql:72-90,111-160`). Em 06/12 isso atinge **1 mensagem**;
  o número cresce todo dia a partir de agosto/2027. Isso contraria a DD-14 e a decisão "para sempre" — ver decisão **Z-D1**.
- **LGPD (ponto de atenção, sem contrariar a decisão):** pedido de eliminação do titular e opt-out precisam de tratamento
  próprio — por exemplo, **bloquear o contato** para novas mensagens e **anonimizar só quando a lei exigir**, mantendo o
  registro de que a interação existiu. O opt-out de marketing não apaga histórico. **Pendência para o dono validar com o
  jurídico** (decisão Z-D2).

---

## 5. Regras desta alimentação

1. **O Zapp não guarda cópia editável de cadastro.** Nome, cargo, empresa, telefones, carteira e marca são **lidos do Singu**
   na hora. A tabela `contacts` do Zapp fica só como índice da conversa (telefone, id do Singu, estado do atendimento).
   Correção de cadastro é feita **no Singu** (hoje o Zapp edita direto — V-09, decisão Z-D3).
2. **Carteira e rodízio decidem o dono da conversa.** Cliente com dono no Singu cai no vendedor dono, no número dele
   (plano-D7). A regra própria do Zapp (`client_wallet_rules`) vira só reserva para linhas de setor. Disputa: vale o primeiro
   contato registrado (plano-D39).
3. **Carteira do desligado (RN-19):** quando o DP desliga o vendedor (`acesso.revogar`), as conversas e o número dele vão
   para o **gestor comercial** até a redistribuição em **48 h**; quando o Singu transfere a carteira, o Zapp reatribui as
   conversas abertas.
4. **Lead novo vai para o gestor (RN-06):** mensagem de número sem dono no Singu não entra em rodízio automático; vira
   `lead.criado` e cai na **fila do gestor comercial**, que distribui na mão. Sem ação do vendedor em **15 dias**, volta à fila
   (RN-20). O roteamento automático de leads do Champions não decide dono de conversa.
5. **Cada informação tem um dono** (DD-03): cadastro, carteira, marca e consentimento = Singu; orçamento, pedido, cadência,
   pós-venda = Champions; crédito/boleto = Finance (o Zapp lê pelo Champions); conversa = Zapp; voz = Hello.
6. **Quem vê o quê vem do cargo no DP V3** (RN-30), nunca de configuração manual; perfil comportamental só para o vendedor
   da carteira e o gestor.
7. **Critério de avaliação:** nada está em produção; mede-se **construção** (existe, está ligado, tem teste), não uso.

---

## 6. Eventos e consultas necessários e ordem de construção

### 6.1 Consultas (perguntas na hora, assinadas, com filtro por carteira e departamento)

| Nome | Dono → quem pergunta | O que responde | Estado |
|---|---|---|---|
| `singu.contato.consultar` | Singu → Zapp, Hello, Champions | ficha do contato e da empresa, perfil, datas, marca, consentimento | **[PARCIAL]** — existe como RPC lida com chave de serviço, sem filtro por carteira (Z-01) |
| `singu.carteira.dono` | Singu → Zapp | vendedor, SDR, linha de WhatsApp, situação (ativo/inativo/ICP/sem dono) | **[A CONSTRUIR]** |
| `singu.interacoes.listar` | Singu → Zapp, Champions, Hello, Fator X | linha do tempo de interações (4.3) | **[CONSTRUÍDO]** como RPC interna; API assinada **[A CONSTRUIR]** |
| `champions.cliente.resumo` | Champions → Zapp | orçamentos abertos com validade, pedido atual e etapa/prazo, cadência ativa, crédito e boletos (do Finance), último NPS | **[A CONSTRUIR]** |
| `zapp.conversa.historico` | Zapp → Champions, Singu (ZA-09) | mensagens de um telefone | **[A CONSTRUIR]** |

### 6.2 Eventos (avisos quando algo muda)

| Nome | De → para | Quando | Estado |
|---|---|---|---|
| `singu.contato.atualizado` / `singu.empresa.atualizada` (SI-02) | Singu → Zapp, Champions | cadastro mudou (invalida o que o Zapp tem em memória) | **[A CONSTRUIR]** — o Singu não tem fila de saída (nenhuma tabela de outbox no banco em 06/12) |
| `singu.carteira.transferida` | Singu → Zapp, Champions | rodízio, desligamento (RN-19), disputa (D39) | **[A CONSTRUIR]** |
| `singu.consentimento.alterado` | Singu → Zapp, Champions | opt-in/opt-out/bloqueio total | **[A CONSTRUIR]** |
| `champions.orcamento.status` | Champions → Zapp | enviado, aprovado, recusado, vencido | **[A CONSTRUIR]** — o Champions já tem fila de webhooks genéricos (`deal.created/updated/won/lost/stage_changed`, `client.created`) que pode ser reaproveitada (`Champions/mig/20261208530000_webhook_outbox_generico.sql:4-13,52`) |
| `champions.pedido.status` | Champions → Zapp | mudança de etapa e de prazo (P1/P3) | **[A CONSTRUIR]** |
| `champions.cadencia.passo` | Champions → Zapp | próximo toque agendado, pausa, fim | **[A CONSTRUIR]** |
| `champions.credito.status` (inclui título do Finance) | Champions → Zapp | crédito decidido, boleto emitido/vencido/pago | **[A CONSTRUIR]** |
| `champions.posvenda.nps` | Champions → Zapp, Singu | nota registrada, chamado aberto | **[A CONSTRUIR]** |
| `zapp.mensagem.recebida` / `zapp.mensagem.status` (ZA-02) | Zapp → Champions, Finance, Supply, Loggi | resposta do cliente; enviado/entregue/lido/falhou | **[A CONSTRUIR]** |
| `zapp.aceite.intencao` | Zapp → Champions | "pode fechar" recebido (RN-24) | **[A CONSTRUIR]** |
| `zapp.lead.criado` (= `lead.criado`, origem WhatsApp/e-mail) | Zapp → Singu, Champions | número sem dono escreveu | **[A CONSTRUIR]** |
| `interacao.registrada` | Zapp, Hello, Fuxico → Singu | toda mensagem, ligação, e-mail, SMS (seção 4) | **[DEFEITO]** (embrião parado — V-02) |
| `dp.acesso.provisionar` / `dp.acesso.revogar` (plano-D36) | DP V3 → Zapp | admissão, troca de cargo (perfil RN-30), desligamento (RN-19) | **[A CONSTRUIR]** |

### 6.3 Ordem de construção (cada passo destrava o seguinte)

1. ~~Parar o expurgo de 730 dias do Zapp~~ (Z-D1) — **feito em 06/12/2026** (Zapp #3714, mesclada 22:09 UTC e aplicada); falta não deixar a migration 058 das #3709/#3713 religar rotinas de apagar.
2. **Destravar a volta que já existe** (V-02): cadastrar os 2 segredos da fila e passar a registrar **cada interação**, não só
   o encerramento; ampliar `interactions` do Singu com colaborador do DP, pedido/orçamento e canais separados
   (WhatsApp, ligação de WhatsApp, e-mail, voz, SMS). Nasce o `interacao.registrada`.
3. **Mapa de identidade**: vendedor do Singu ↔ usuário do Zapp ↔ colaborador do DP ↔ número de WhatsApp (ZA-03/plano-D7).
4. **Roteamento pela carteira** (`singu.carteira.dono`) + fila do gestor para lead novo (RN-06) + regra do desligado (RN-19).
5. **Filtro por carteira e departamento** na ponte do Singu (RN-30; perfil comportamental restrito).
6. **Resumo do cliente no Champions** (`champions.cliente.resumo` + eventos de orçamento/pedido) e troca da aba "SalesView"
   do Zapp para ler o Champions (corrige o Z-14).
7. **Envio dos outros sistemas pelo Zapp** (ZA-01/ZA-02) com classe de mensagem e horário (RN-17), formalização por e-mail
   (RN-24) e intenção de aceite.
8. **Consentimento único no Singu** (opt-out de todos os canais) e bloqueios (inadimplência pelo Champions/Finance).
9. **Demais canais no Singu**: ligações de WhatsApp e e-mails do Zapp, voz do Hello (HE-02), rastreio do Fuxico, SMS saindo do Zapp.
10. **Marca do cliente completa** (Pantone C/U por cor, manual de marca — DD-38) no Singu e exibição no Zapp.
11. **Desligar (sem apagar) os caminhos paralelos**: Evolution própria do Singu, envio direto do Champions (Evolution/Twilio),
    WhatsApp da régua de cobrança do Finance, SMS do Singu — cada um só depois que o Zapp fizer o mesmo trabalho.

---

## 7. Decisões pendentes para o dono

| # | Decisão | Recomendação | Por quê |
|---|---|---|---|
| **Z-D1 ✅ decidida e aplicada (DD-45, #3714, 06/12)** | Expurgo de 730 dias ligado no Zapp | Feito: as 3 rotinas saíram e o prazo padrão foi para 36500 dias (Zapp #3714, mesclada 22:09 UTC). Vigiar as #3709/#3713 (migration 058) | Contraria a DD-14 e a decisão "para sempre"; a correção de 04/12 fez as rotinas voltarem a funcionar |
| **Z-D2** | LGPD × "guardar para sempre" | Pedido de eliminação = **bloquear o contato** e **anonimizar só o que a lei exigir**, mantendo o registro de que houve interação; opt-out de marketing não apaga nada. **Validar com o jurídico** | Mantém a decisão do dono e dá resposta ao titular |
| **Z-D3** | O Zapp pode editar o cadastro do Singu? | **Não**: o botão de editar no Zapp passa a abrir a ficha no Singu | DD-03 (um dono por dado); evita duas portas para o mesmo cadastro |
| **Z-D4** | Quem vê o perfil comportamental (DISC, objeções) no Zapp | Só o **vendedor da carteira e o gestor comercial** | Hoje qualquer atendente que vê a conversa vê tudo |
| **Z-D5** | O Singu guarda o **texto de cada mensagem** de WhatsApp ou um resumo? | **Cada mensagem** vira interação no Singu (texto + referência da mídia, que fica no Zapp), agrupada por conversa na tela; registrar como **exceção explícita à DD-03** | A regra "toda interação no Singu" pede o registro completo; a mídia por referência evita duplicar arquivos (~9 mil mensagens/semana medidas em 06/12) |
| **Z-D6** | Evolution própria do Singu (mensagens e ligações direto) | **Desligar** quando o Zapp mandar mensagens e ligações ao Singu (passo 11) | Hoje há duas entradas de WhatsApp no Singu; vai duplicar |
| **Z-D7** | E-mail: Zapp (plano-D8) × Fuxico (DD-03) | **Zapp** é a tela que envia e recebe o e-mail 1-a-1 do vendedor, que sai pela **conta Gmail corporativa do vendedor integrada ao Zapp**; **Fuxico** só rastreia (abriu/clicou) e também emite `interacao.registrada`. Confirmar com o dono (DD-124, Parte 10.3: proposta "por e-mail pelo Zapp" × DD-03/DD-74) | Resolve o conflito já anotado na Parte 2 sem perder nenhum dos dois |
| **Z-D8** | Por onde sai o SMS | **Pelo Zapp**, com o provedor do plano (SMSDev); Champions, Singu e Finance pedem ao Zapp | Zapp é o dono de toda comunicação; hoje há 3 caminhos diferentes e nenhum completo. Tem custo de provedor: precisa do seu OK |
| **Z-D9** | Formato da marca do cliente no Singu (DD-38) | Pantone **C e U por cor**, ordem de impressão, logos (colorido/mono/vetor) e manual em PDF como arquivos do Singu | Hoje só há cores livres e 3 logos; Design, Fast e Zapp precisam do mesmo formato |
| **Z-D10** | Roteamento automático de leads do Champions | **Desligar para conversas**: quem decide dono é o Singu (carteira) e o gestor (lead novo, RN-06) | Hoje são três lugares decidindo quem atende o cliente (Singu, Zapp, Champions) |

**Próximos passos**

1. Religar a volta Zapp → Singu registrando cada interação (não só o encerramento) e ampliar a tabela de interações do Singu com colaborador, pedido e canal — é a base da linha do tempo do contato que você pediu · `Zapp_Web_V2` (`crm_sync_outbox`) + `Singu_V2` (`interactions`); os 2 segredos da fila são seus.
2. Trocar a aba de vendas da conversa para ler o Champions (orçamento, validade, pedido e etapa) — hoje ela mostra uma tabela vazia do próprio Zapp · `Zapp_Web_V2` (`SalesViewTab`) + função de resumo nova no `Promo_Champions_V2.1`.
3. Tirar das Zapp #3709 e #3713 o agendamento de `lgpd-purge-talkx-dados` e `lgpd-purge-voice-logs` (migration 058) antes de qualquer merge — senão o histórico e a voz voltam a ser apagados, contra a sua decisão de guardar para sempre · `Zapp_Web_V2`, PRs #3709/#3713 (alerta já deixado nas duas).
