# COB-C6 — parte A: projetos do Claude (Adm01 não lidos, Ti02, Ti10, Joaquim995, Aquarella)

Fork A da cobertura C6. Somente leitura. Nenhum segredo copiado; nomes de pessoas só com cargo; pastas jurídicas/pessoais com nome omitido.
Comparação feita por busca em `~/projetos/_docs/ECOSSISTEMA/` (manual v1.1, `sistemas/Promo_Lux_V2.md`, `Singu_V2.md`, `Sales_Machine_V1.md`, `Zapp_Web_V2.md`, `capitulos/10-DECISOES-E-GLOSSARIO.md`) e na fonte das RN (`~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md`, linhas 300–310).

## 1. Resumo

| Item | Quantidade |
|---|---|
| Projetos na sub-fatia | 138 (Adm01 115 · Ti02 13 · Ti10 1 · Joaquim995 5 · Aquarella 4) |
| Arquivos na sub-fatia | **546** |
| Lidos integralmente (inclui índices vazios e duplicatas idênticas) | 58 |
| Lidos em trechos escolhidos (regras, decisões, conclusões) | 9 |
| PROJETO.md lidos em propósito e estado (projetos técnicos) | 68 |
| Lidos por estrutura (manual de API de terceiro, código, versões duplicadas, planos técnicos) | 351 |
| Já lidos pela V5 (não relidos) | 14 |
| Excluídos com motivo | 46 (5 arquivos de credenciais; 41 de processos trabalhistas, exame e caso criminal) |

**Contas pequenas:**
- **Ti02:** os 13 projetos continuam vazios (só metadados, 0 documentos).
- **Ti10:** 1 projeto com 8 prompts de engenharia (merge de PRs, auditoria Supabase); nenhuma regra de negócio.
- **Joaquim995:** trata da Promo, mas 2 projetos são casos jurídicos de pessoas (excluídos). PROMPTS é engenharia do Zapp; WHATICKET e CONTRATO PJ estão vazios.
- **Aquarella:** **não é outra empresa**. É uma conta auxiliar com projetos da Promo (Promo Gifts V4, Singu cooperativas, scripts de repositório, prompt de auditoria do GitHub), todos técnicos ou vazios. O anexo de cobertura do manual diz "Outra empresa / scripts; fora do escopo": corrigir.

**Os 5 achados mais importantes:**
1. **C6-A-LUX:** detalhe de fontes, campos, caminho até o Singu, operador e LGPD do Promo Lux, para a Fase 0 (P01), a ficha do Lux (Parte 6) e a Parte 2.
2. **C6-A-01:** regra do dono para higienizar cooperativas. A tabela `companies` do CRM (Singu) é a ÚNICA fonte; BCB e Receita só validam e enriquecem. Inclui o padrão de nome `nome_fantasia - número` e a validação no site oficial. Está ausente do manual.
3. **C6-A-04:** matriz "quem vê o quê" por departamento no Singu, decidida e ratificada em 24/09/2026. Inclui acesso por contexto e o portão `liberado_comercial` de fornecedor e transportadora. Está ausente da Parte 2.
4. **C6-A-07:** política de disparo em massa pelo WhatsApp (Multiplix/Talk X): quem está apto, janela de 180 dias para cliente, teto de 200 por envio e de 500 por dia por conexão, opt-out "PARE", base legal de legítimo interesse B2B. O manual não tem essa regra de marketing.
5. **C6-A-11:** retrato do funil de captação no Bitrix em 09/03/2026 (12.061 leads, 93,6% sem dono, conversão de 6,3%; 1,2% da base ativa), que serve de linha de base para os indicadores da Fase 0.

## 2. Achados

### C6-A-LUX — Promo Lux: fontes, dados, caminho até o Singu, quem opera e LGPD (achado dedicado)

- **Tipo:** LACUNA (o manual diz *que* o Lux varre fontes e cadastra no Singu, mas não diz *quais* dados, *de onde*, *com que regra* nem *com que cuidado legal*) + DIVERGÊNCIA HISTÓRICA (o caminho de março/2026 era outro).
- **Onde entra:** Fase 0, P01 (Parte 3); ficha do Promo Lux V2 (Parte 6, §1 Comercial); Parte 2.1 (linha "Clientes"); 4.1 Inteligência de Dados; cargo Analista de Inteligência de Dados/LDR e Coordenador(a) Comercial (Parte 5.2); RN-27, RN-03, DD-38.
- **Regra nova do dono (06/12/2026, autoridade máxima, recebida pelo coordenador da validação):** o Lux absorve informação de redes sociais e outras fontes públicas e **alimenta** o Singu; o **Singu é o dono do cadastro**, o Lux só alimenta.
- **O que os documentos dizem (evidência):**
  1. **Fontes usadas ou planejadas:**
     - **LinkedIn:**
       - perfis e empresas pelo PhantomBuster (IP residencial; agente "LinkedIn Search - Sicoob", 120 empresas);
       - extensão do Chrome no navegador do próprio usuário;
       - Lusha e LeadContact, que usa a sessão do LinkedIn do usuário e cruza Apollo, Hunter, Dropcontact e Snov.io com verificação SMTP.
       - Regra técnica: o LinkedIn bloqueia IP de servidor.
       - Fontes: `Adm01/LUX - SCRAPING/PROJETO.md` (Key learnings); `Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_UNIFICADO.md` §3.1; `Adm01/ANÁLISE - API - LEADCONTACT/PROJETO.md`.
     - **Instagram:** perfis de cooperativas Sicoob, Sicredi, Unicred, Uniprime, Ailos, Credisis e Cresol (347 + 248 + 186 + 110 perfis em 09/03/2026), por Bright Data. Fontes: `Adm01/ASAAS - N8N - BITRIX24/docs/CAMADA6-DADOS-INTELIGENCIA-BITRIX24.md` ("OSINT — Cooperativas"); `CAMADA4…` "Prospecção/OSINT".
     - **Google Maps / Google Meu Negócio:** raspador próprio "Gmaps | Promo" (imagem `gosom/google-maps-scraper`, 42 campos, 8 redes sociais; e-mail achado em cerca de 75% dos casos) e busca de Place ID. Fontes: `Adm01/GOOGLE - PLACE - RASPAGEM - PROJETO PROMO/PROJETO.md`; `BANCO DE DADOS  - SUPABASE - EMPRESAS/PROJETO.md`.
     - **Sites oficiais:**
       - site de cada cooperativa, que é a referência do nome;
       - localizador de agências da Cresol: 983 agências com nome, endereço, CEP, cidade/UF, coordenadas, e-mail corporativo (96%), telefone (94%) e WhatsApp quando houver; o CNPJ da filial não aparece no site.
       - Fontes: `Adm01/BANCO DE DADOS - CRESOL/docs/GUIA_RASPAGEM_CRESOL.md` §1, §8.
     - **Receita Federal / CNPJá:** `open.cnpja.com/office/{cnpj}`, e pelos sócios `…/person/{id}` para achar as empresas ligadas a eles. Para buscar CNPJ pelo nome: Casa dos Dados, Econodata e cnpj.biz. Também a base CNPJ no BigQuery (`cnpj-matching`, Base dos Dados). Fontes: `Adm01/MURILO - DEV JUNIOR/PROJETO.md` (CNPJ research path); `BANCO DE DADOS  - SUPABASE - EMPRESAS/PROJETO.md`.
     - **BCB (Olinda, postos e sedes) e portal JSON do Sicoob:** número da cooperativa, cidade, DDD e PAC (12.372 registros do BCB). Fonte: idem e CAMADA6.
     - **Sinais de compra (planejados):** vagas da Gupy (lidas pelo bloco `__NEXT_DATA__`); NF-e do Portal da Transparência em ZIP mensal (o dono confirmou que vai planejar e implantar); PNCP (licitações); CAGED/RAIS (só CNPJ + código de ocupação, sem nome) cruzado com o LinkedIn; busca no Google em escala (Serper/SerpAPI). Fonte: `Adm01/LUX - SCRAPING/PROJETO.md` ("On the horizon", "Tools").
     - **Escavador:** aparece como etapa "CONSULTA ESCAVADOR" na SPA 2212 do Bitrix (`ASAAS - N8N - BITRIX24/docs/DOCUMENTACAO-MESTRE-BITRIX24.md:4961`). Uso NÃO VERIFICADO.
  2. **Dados captados:**
     - **Empresa — "REGRA SICREDI ENRIQUECIMENTO", a lista completa por registro:**
       - nome no CRM, nome fantasia, razão social;
       - endereço normalizado (logradouro, número, bairro, cidade, UF, código IBGE);
       - telefone fixo, celular, e-mail, site, Instagram, LinkedIn;
       - coordenadas;
       - hierarquia (confederação, central, singular, PAC);
       - stakeholders de Compras, Marketing e RH;
       - grupo econômico, ramo, CNAEs, CNPJ;
       - logo, cores da marca, nicho, data de fundação;
       - Google Maps e Place ID.
       - Fonte: `Adm01/BANCO DE DADOS  - SUPABASE - EMPRESAS/PROJETO.md` (Approach & patterns).
     - **Pelo Google Maps:** nome, categoria, nota e número de avaliações, telefone, e-mails, site, endereço, CEP, cidade/UF e link (`GOOGLE - PLACE…/docs/gmaps-bitrix24-panel.jsx:232-246`).
     - **Contato/stakeholder:** nome, cargo, departamento-alvo (**Marketing/Comunicação, Compras/Suprimentos, Feiras e Eventos, RH/Gente & Gestão**), endereço do LinkedIn (chave única), e-mail (pelo padrão de e-mail da empresa + verificação SMTP) e telefone. Fonte: `LUX - SCRAPING/PROJETO.md`.
     - **Sinais:** vaga aberta (área contratando), compra pública de brindes (NF-e/PNCP) e "seguir mútuo" no LinkedIn/Instagram, que segundo o dono vale mais que curtida ou comentário (idem).
  3. **Como chegam ao Singu:**
     - **Hoje no plano do dono:** a empresa entra como "não ativada", vai para o rodízio e o vendedor só busca os stakeholders dentro do Singu (RN-27, README:304).
     - **Histórico de mar/2026** (`LUX - SCRAPING/PROJETO.md`):
       - os contatos enriquecidos eram gravados em `enriched_contacts` (sem repetir o mesmo endereço do LinkedIn), `enrichment_log`, `company_email_patterns` e `api_usage`, no banco `doufsxqlfjyuvxuezpln`, que é o **catálogo do Promo Gifts**;
       - "Bitrix24 removido do escopo";
       - o Gmaps empurrava lead ao Bitrix (`STATUS_ID NEW`, origem "Google Maps Scraper");
       - o PhantomBuster tinha fluxo planejado n8n → lead no Bitrix.
     - **Cooperativas:** enriquecidas direto na tabela `companies` do CRM `pgxfvjmuubtbowutlide` (= Singu).
     - **Regra do dono:** `companies` é a única fonte para auditoria; tabelas de carga (STG), BCB e Receita só validam e enriquecem.
     - **Antes de inserir:** checagem de duplicidade por 4 chaves (CNPJ com máscara, CNPJ só com dígitos, nome no CRM, razão social). Fonte: `MURILO - DEV JUNIOR/PROJETO.md`.
  4. **Quem opera:**
     - RN-27: coordenador comercial + inteligência comercial.
     - Na prática, em 2026: o Diretor operou pessoalmente as sessões de raspagem e enriquecimento; Murilo Diniz (admin/cadastro) cadastrava empresas; Gabriel ("Prospecção Empresas", Tecnologia) aparece no Bitrix (`CAMADA5…`).
     - Andriele Santos fez 74% das ligações de prospecção em jan–mar/2026, e Guilherme França é SDR (`CAMADA3…` linhas 63–69): operam a prospecção ativa, **não** o Lux.
  5. **LGPD (o que existe e o que falta):**
     - **O que existe:**
       - Única regra de base legal escrita, no ADR-007 do Zapp (`ZAPP WEB V2 - REDESIGN/docs/ADR-007-MULTIPLIX.md`, D3): "legítimo interesse em relação B2B"; opt-out por "PARE" vai para a lista de supressão; cliente só recebe mensagem se escreveu nos últimos 180 dias.
       - O dado CAGED público não traz nome nem CPF.
       - O Claude recusou montar uma ferramenta automática sobre a coleta por cookie do LeadContact (`LEADCONTACT/PROJETO.md`).
       - O plano de banco único prevê a visão `contacts_safe` sem CPF, data de nascimento, informações de família e notas pessoais para os departamentos não comerciais (`claude-PLANO_BANCO_UNICO_SINGU_200_ETAPAS.md` etapa 73).
     - **Riscos achados:**
       - uso de sessão/cookie de conta pessoal do LinkedIn de terceiro para o PhantomBuster (`LUX - SCRAPING/PROJETO.md`);
       - dependência de cookies (Lusha, LeadContact), já registrada no manual como SI-11.
- **Texto pronto para colar:**

  **(a) Fase 0 — acrescentar na coluna "O que acontece" do P01:**
  > **Regra do dono (06/12/2026): o Singu é o dono do cadastro; o Lux só alimenta.** O Lux busca em fontes públicas e redes sociais e entrega ao Singu, que decide se a empresa ou o contato é novo (trava por CNPJ e, para contato, pelo endereço do LinkedIn, e-mail ou telefone). **Fontes:** LinkedIn (PhantomBuster, extensão no navegador, Lusha/LeadContact), Instagram, Google Maps/Google Meu Negócio, site oficial da empresa, Receita Federal (CNPJá e base CNPJ), Banco Central (cooperativas), Gupy (vagas abertas) e compras públicas (NF-e do Portal da Transparência, PNCP). **Empresa:** CNPJ, razão social, nome fantasia, endereço completo com código IBGE, telefones, e-mail, site, redes sociais, coordenadas, CNAEs, ramo, grupo econômico, data de fundação, logo e cores da marca, Place ID do Google. **Contato:** nome, cargo, departamento (Marketing/Comunicação, Compras/Suprimentos, Feiras e Eventos, RH), LinkedIn, e-mail e telefone de trabalho. **Sinais de compra:** vaga aberta na área, compra pública de brindes, seguir mútuo nas redes. Cada dado chega ao Singu com a **origem** e a **data da coleta**. **Operam:** só o coordenador comercial e a inteligência comercial (RN-27).

  **(b) Ficha do Promo Lux V2 (Parte 6) — novo bloco "Fontes, dados e cuidados":**
  > **Fontes e dados:** os da Fase 0 (P01). **Departamentos-alvo do contato:** Marketing/Comunicação, Compras/Suprimentos, Feiras e Eventos, RH/Gente & Gestão. **Regras técnicas aprendidas:** o LinkedIn bloqueia servidores, por isso só roda pelo navegador do operador ou pelo PhantomBuster; a Gupy é lida pelo bloco de dados da página; a NF-e do Portal da Transparência vem melhor em ZIP mensal que pela API; o dado do CAGED não tem nome. **Cuidados (LGPD):** base legal = legítimo interesse B2B; coletar só dado profissional (nunca religião, time, signo, CPF, data de nascimento, família); guardar a origem de cada dado; respeitar o "não quero receber" registrado no Singu; não usar conta pessoal nem cookie de terceiro para raspar; nada é exportado do Lux para fora do ecossistema. **Histórico:** em mar/2026 o Lux gravava contatos no banco do catálogo do Gifts e enviava leads ao Bitrix; isso termina quando a ponte Lux → Singu existir.

  **(c) Parte 2.1 — linha "Clientes", coluna "O que os outros podem guardar", acrescentar:**
  > O **Promo Lux só alimenta** o Singu (regra do dono de 06/12/2026): não é dono de empresa nem de contato. A tabela `companies` do Lux é área de trabalho (busca, pontuação, validação); ao validar, a empresa e os contatos vão para o Singu com origem e data, e o Lux passa a guardar só `singu_empresa_id`/`singu_contato_id` e a nota do ICP. Para auditoria vale só o cadastro do Singu; Receita, Banco Central e raspagens servem para **validar e enriquecer**, nunca como cadastro paralelo.

### C6-A-01 — Regra do dono para cadastrar e higienizar cooperativas

- **Tipo:** LACUNA.
- **Onde entra:** Parte 2.1 (Clientes) e Parte 6, ficha Singu; P01; 4.1 Inteligência de Dados.
- **O que dizem:**
  - **Regras invioláveis do dono:**
    - nenhuma execução sem aprovação;
    - `companies` é a ÚNICA fonte para auditoria, nunca tabelas STG;
    - simular antes de executar.
  - **Padrão de cada Singular:**
    - `nome_fantasia` começa com "Sicoob", sem números, **validado no site oficial da cooperativa**;
    - `nome_crm = nome_fantasia + " - " + número`;
    - site limpo e igual ao link "website" das redes;
    - Place ID do Google;
    - checklist por Central (sem número, nome fora do padrão, confederação errada, sem site, sem Maps, site divergente).
  - **Sicredi:** quando o cadastro está duplicado, **apaga-se de vez** (hard delete), limpando antes telefones, e-mails e redes.
  - **Fontes:**
    - `~/Acervo-IA/projetos-claude/Adm01/BANCO DE DADOS  - SUPABASE - EMPRESAS/docs/PROMPT_CONTINUACAO_SICOOB_SESSAO5.md` linhas 25–132;
    - `…/BANCO DE DADOS  - SUPABASE - EMPRESAS/PROJETO.md` ("REGRA SICOOB", "REGRA SICREDI DELETE").
- **Comparação:** `Singu_V2.md:30,264` tem a hierarquia e os campos, mas não as regras; `nome_crm` aparece só como campo.
- **Texto pronto:**
  > **Cooperativas no Singu (regra do dono, mar/2026):** o cadastro do Singu é a única fonte; Banco Central, Receita e portais servem só para validar e completar. O nome de cada cooperativa é conferido no **site oficial** dela (o portal erra), e o nome de exibição segue o padrão "Nome fantasia - número da cooperativa" (ex.: "Sicoob MaxiCrédito - 3069"). Cada singular e PAC fica ligado à sua central e confederação. Duplicata confirmada é apagada de vez, depois de limpar telefones, e-mails e redes ligados a ela. Nenhuma alteração em massa sem simular antes e sem aprovação.
  >
  > **Divergência histórica:** o "apagar de vez" de 2026 contrasta com a regra atual de exclusão auditada/soft delete (etapa 72 do plano de 24/09). Vale a mais nova; registrar na Parte 10.

### C6-A-02 — Ficha mínima de "empresa completa" no Singu

- **Tipo:** MELHORIA.
- **Onde entra:** Parte 6, ficha Singu; P01 ("Validada").
- **O que diz:** a lista de campos da "REGRA SICREDI ENRIQUECIMENTO" (ver C6-A-LUX item 2), em `BANCO DE DADOS  - SUPABASE - EMPRESAS/PROJETO.md`.
- **Texto pronto:**
  > **Empresa pronta para o rodízio** = CNPJ, razão social, nome fantasia, nome no CRM, endereço com código IBGE, ao menos um telefone e um e-mail, site e redes, ramo/CNAE, grupo econômico, logo e cores da marca (DD-38) e pelo menos um stakeholder de Compras, Marketing ou RH. Empresa sem esse mínimo fica em "Enriquecida", não em "Validada".

### C6-A-03 — Procedimento de cadastro manual de empresa (fora do Lux)

- **Tipo:** LACUNA.
- **Onde entra:**
  - P01/P02 e 4.1;
  - cargo de quem cadastra (hoje Murilo Diniz, admin/cadastro);
  - P21, que trata de fornecedor novo.
- **O que diz:** passo a passo do cadastro de empresa, em `~/Acervo-IA/projetos-claude/Adm01/MURILO - DEV JUNIOR/PROJETO.md` ("Write authorization flow", "Duplicate detection", "Company registration patterns"):
  1. Recebe o site e/ou o CNPJ.
  2. Pesquisa no CNPJá. Pelos sócios, acha as outras empresas ligadas a eles. Se a empresa foi incorporada, olha o "motivo de baixa".
  3. Apresenta os dados.
  4. Checa duplicidade pelas 4 chaves.
  5. Grava só com autorização.
  6. Marca cliente/fornecedor (`is_customer`/`is_supplier`) **só com confirmação do dono**.
  7. Grava a natureza jurídica pelo código.
- **Texto pronto:**
  > **Cadastro manual de empresa no Singu:** 1) pesquisar o CNPJ na Receita (CNPJá), inclusive empresas dos mesmos sócios; 2) procurar duplicata por CNPJ (com e sem máscara), nome e razão social; 3) se já existe, não cadastrar; 4) marcar o papel (cliente, fornecedor, transportadora) — quem confirma é o coordenador da área (Comercial, Compras ou Logística); 5) gravar com a origem "cadastro manual". Matriz e filial são cadastros separados ligados pelo CNPJ-base.

### C6-A-04 — Quem vê o quê no Singu (matriz de acesso decidida em 24/09/2026)

- **Tipo:** LACUNA.
- **Onde entra:** Parte 2.4 ("Como um sistema deve ler do dono"); ficha Singu; RN-30.
- **O que diz:** `~/Acervo-IA/projetos-claude/Adm01/ZAPP WEB V2 - REDESIGN/docs/claude-PLANO_BANCO_UNICO_SINGU_200_ETAPAS.md` §4 e §5 (decisões 1, 2 e 5 "DECIDIDO 24/09"), etapas 49–92 e 187–194.
  - **Acesso soma 3 fontes:**
    1. **carteira** (vendedor/SDR);
    2. **departamento**, por matriz;
    3. **contexto**: quem tem um item de trabalho aberto com o cliente (conversa transferida, pedido, entrega, cobrança, ou liberação do supervisor com prazo e motivo) vê nome, telefone, empresa e o item, **nunca** carteira, RFM, propostas ou dados pessoais.
  - **Matriz por departamento:**
    - Comercial: vendedor só a carteira; supervisor tudo do departamento e transfere;
    - Compras: fornecedores, com poder de liberar;
    - Logística: transportadoras, com poder de liberar;
    - Financeiro: clientes só leitura, sem dados de contato;
    - DP: colaboradores;
    - Arte/Produção: só empresas de pedido aberto;
    - TI/Diretoria: tudo.
  - **Liberação comercial:** coluna `liberado_comercial` em fornecedor e transportadora, controlada por Compras/Logística. O vendedor só vê os liberados.
  - **Proteção da carteira:** transferir carteira só supervisor ou admin; o vendedor não apaga cliente, empresa nem contato; toda troca de vendedor fica em trilha de auditoria.
- **Comparação:**
  - Grep sem resultado para "liberado_comercial" e "quem vê o quê".
  - O manual (linha 1563) cita só que o "banco único" não foi executado.
  - A matriz, porém, é regra de acesso e independe do banco único.
- **Texto pronto:**
  > **Quem vê o quê no cadastro de clientes (decisão do dono, 24/09/2026):** o acesso soma três fontes — **carteira** (o vendedor e o SDR veem só os seus), **departamento** (Compras vê e libera fornecedores; Logística vê e libera transportadoras; Financeiro lê clientes sem dados de contato; DP vê colaboradores; Arte e Produção veem só empresas com pedido aberto; supervisor comercial vê e transfere todas as carteiras; TI e Diretoria veem tudo) e **contexto** (quem está com uma conversa, entrega, pedido ou cobrança aberta vê o básico do cliente enquanto o item durar, nunca carteira, preços ou dados pessoais). O vendedor só enxerga fornecedor e transportadora **liberados** por Compras/Logística. Transferir carteira é só do supervisor; ninguém do Comercial apaga cliente; toda troca de vendedor fica registrada. A regra fica numa tabela editável pelo administrador, sem precisar de programador.

### C6-A-05 — Clientes sem vendedor: "pool livre" (24/09) × rodízio (26/11)

- **Tipo:** DIVERGÊNCIA HISTÓRICA.
- **Onde entra:** P02; Parte 10 (RN-03); glossário "Carteira / rodízio".
- **O que diz:**
  - **24/09/2026:** "~13.500 clientes sem vendedor → DECIDIDO: pool livre, visível a todos do Comercial" (`claude-PLANO_BANCO_UNICO_SINGU_200_ETAPAS.md` §5 item 2 e etapa 77).
  - **26/11 (RN-03, mais nova):** ICPs e inativos são distribuídos por igual e automaticamente pelo rodízio.
- **Texto pronto:**
  > Em 24/09/2026 o dono decidiu deixar os ~13.500 clientes sem vendedor num "pool livre" visível a todo o Comercial. Em 26/11 isso foi substituído pela RN-03 (rodízio automático e igual de ICPs e inativos, 6 meses para ativar). Vale a RN-03; o pool livre não deve ser construído.

### C6-A-06 — Contato que chega pelo WhatsApp × cadastro do Singu

- **Tipo:** LACUNA.
- **Onde entra:** Parte 2.1 (Clientes e Comunicação); P03 (primeiro contato); ficha Zapp.
- **O que diz:** `claude-PLANO_BANCO_UNICO_SINGU_200_ETAPAS.md` §8 item 4 (etapa 121a) e etapas 79–80:
  - **na fusão:** o CRM vence no dado de cadastro (nome, CNPJ/CPF, empresa); o WhatsApp vence no dado de atendimento (apelido, último acesso, consentimento); as notas dos dois se somam;
  - **contato sem empresa:** quem abriu pelo WhatsApp é dono do contato até ele ser vinculado a uma empresa; ao vincular, o contato herda a carteira da empresa;
  - **conflito com carteira de outro vendedor:** decisão 3, ainda em aberto.
  - **Medido em 24/09:** ~77% dos contatos do WhatsApp não existiam no CRM.
- **Texto pronto:**
  > **Contato novo pelo WhatsApp:** fica com quem atendeu até ser ligado a uma empresa; ligado, passa à carteira da empresa. Quando o mesmo contato existe no Singu e no Zapp, o Singu vence em nome, documento e empresa; o Zapp vence em apelido, último acesso e consentimento; as anotações dos dois são mantidas. **Pendente do dono:** o que fazer quando o contato pertence à carteira de outro vendedor (bloquear e transferir, ou atender e avisar).

### C6-A-07 — Política de disparo em massa pelo WhatsApp (marketing e operação)

- **Tipo:** LACUNA. Status do ADR: "Proposto", vira Aceito com APROVADO. **Aceite NÃO VERIFICADO.**
- **Onde entra:** ficha Zapp (Talk X / Multiplix); 4.15 Marketing; P01–P03; LGPD (Parte 2.1).
- **O que diz:** `~/Acervo-IA/projetos-claude/Adm01/ZAPP WEB V2 - REDESIGN/docs/ADR-007-MULTIPLIX.md` D2–D4.
  - **Ritmo:**
    - até **500 mensagens por dia por conexão**;
    - intervalo de 5 a 15 s;
    - "digitando…" antes do envio;
    - pausa automática de toda a conexão após 3 falhas seguidas ou aviso de bloqueio.
  - **Teto:** 200 destinatários por envio sem confirmação extra.
  - **Quem está apto:**
    - **fornecedor e transportadora** (relação comercial ativa): podem receber;
    - **cliente**: só se mandou mensagem nos **últimos 180 dias**;
    - em qualquer caso, sai quem pediu "PARE".
  - **Telefone da empresa** (sem pessoa): só para fornecedor e transportadora, nunca para cliente.
  - **Base LGPD assumida:** legítimo interesse B2B, "o Joaquim confirma ou ajusta a janela".
- **Comparação:** `Zapp_Web_V2.md:132-133,184-185` descreve as telas e funções, mas não as regras.
- **Texto pronto:**
  > **Disparo em massa (Talk X / Multiplix) — regras propostas em 26/09/2026, aceite do dono NÃO VERIFICADO:** no máximo 500 mensagens por dia por número e 200 destinatários por envio sem confirmação extra; intervalo de 5 a 15 s; o envio para sozinho se o número der sinais de bloqueio. Fornecedores e transportadoras podem receber; **cliente só recebe se escreveu para a Promo nos últimos 180 dias**; quem respondeu "PARE" sai de todas as listas. Telefone geral da empresa só é usado para fornecedor e transportadora. Base legal: legítimo interesse em relação B2B.

### C6-A-08 — Canal de compras públicas e portais de fornecedor

- **Tipo:** MELHORIA. É pesquisa de IA, não decisão do dono.
- **Onde entra:** Fase 0 (nova origem de oportunidade); 4.1/4.2; ficha Lux (sinais).
- **O que diz:** mais de 200 portais. As prioridades:
  - cadastrar-se no **SICAF/Compras.gov.br, SAP Ariba, Mercado Eletrônico e Portal de Compras Públicas**;
  - depois os portais estaduais (SP/BEC, MG, RJ, GO, PR, RS, DF);
  - depois os portais de grandes compradores;
  - "Espaço do Fornecedor" do Sicoob e páginas de fornecedor das cooperativas Sicredi (§7 Cooperativas);
  - monitores de licitação (Alerta Licitação, Effecti).
  - Fonte: `~/Acervo-IA/projetos-claude/Adm01/LUX - SCRAPING/docs/Inventário Completo de Portais de Compras para Fornecedores de Brindes Corporativos no Brasil.md` (conclusão, §7–§9).
- **Comparação:** sem ocorrência de "licitação"/"SICAF"/"Ariba" no fluxo comercial do manual. O `/licitacoes` do Supply é compra, não venda.
- **Texto pronto:**
  > **Oportunidade não explorada (decisão do dono pendente):** compras públicas e portais de compras de grandes empresas como canal de captação — cadastro da Promo no SICAF/Compras.gov.br, SAP Ariba, Mercado Eletrônico e Portal de Compras Públicas, e no "Espaço do Fornecedor" das cooperativas; um monitor de licitações alimentaria o Lux com editais de brindes. Hoje não existe processo nem responsável.

### C6-A-09 — Sinais de compra como gatilho no Singu

- **Tipo:** MELHORIA (planejado pelo dono, não construído).
- **Onde entra:** ficha Lux ("Stakeholders e sinais de intenção") e rodízio do Singu.
- **O que diz:** vaga aberta na Gupy; NF-e de compra pública de brindes (o dono "confirmou que será planejado e implantado junto"); CAGED+LinkedIn; seguir mútuo vale mais que interação em post (`LUX - SCRAPING/PROJETO.md`).
- **Texto pronto:**
  > **Sinais de compra que o Lux deve registrar no Singu (plano do dono, mar/2026):** vaga aberta em Marketing, Eventos, Compras ou RH; compra pública de brindes registrada em NF-e ou no PNCP; seguir mútuo entre a empresa e a Promo nas redes. O sinal sobe a prioridade da empresa no rodízio e avisa o vendedor dono. **[A CONSTRUIR]**

### C6-A-10 — Onde o Lux gravava em mar/2026 e raspador antigo

- **Tipo:** DIVERGÊNCIA HISTÓRICA.
- **Onde entra:** ficha Lux, "Divergências".
- **O que diz:**
  - Em mar/2026 os contatos enriquecidos iam para o banco do **catálogo do Gifts** (`doufsxqlfjyuvxuezpln`), com "Bitrix removido do escopo" (`LUX - SCRAPING/PROJETO.md`).
  - O raspador do Maps era `gosom/google-maps-scraper` em `gmaps.atomicabr.com.br`, com painel dentro do Bitrix (`GOOGLE - PLACE…/PROJETO.md`).
  - Hoje o dossiê fala em provedor "Omkar" (`Promo_Lux_V2.md:105`) e banco próprio `pttzwlbidamibjssqiqb`.
- **Texto pronto:**
  > **Histórico:** em mar/2026 o enriquecimento de contatos do Lux gravava no banco do catálogo do Gifts e o raspador do Google Maps ("Gmaps | Promo") empurrava leads direto ao Bitrix. Verificar se ainda há tabelas `enriched_contacts`/`enrichment_log`/`company_email_patterns` no banco do Gifts; se houver, migrar para o Singu (contatos) e apagar do catálogo (o Gifts é dono só de produto).

### C6-A-11 — Retrato do funil de captação no Bitrix (09/03/2026) como linha de base

- **Tipo:** MELHORIA (indicadores).
- **Onde entra:** Fase 0 (indicadores); 4.1/4.2; Parte 9 (estado real).
- **O que diz:**
  - **Leads:** 12.061, sendo 11.292 "NEW" sem dono (93,6%), 759 convertidos (6,3%) e 48 fluxos alimentando leads automáticos.
  - **Base de clientes:** 51.846, só 628 ativos (1,2%); RFM com 100% "hibernando" porque a venda vive em SPAs, não em negócios.
  - **Ligações:** duração média de 32 s.
  - **Scripts com taxa de sucesso:** 1ª ligação de prospecção, 35%; follow-up pós-proposta, 45%; fechamento consultivo, 60%.
  - **Conversas de WhatsApp classificadas:** 20,3% prospects, 18,8% clientes, 15,3% fornecedores; 33,5% com erro de leitura.
  - Fontes: `~/Acervo-IA/projetos-claude/Adm01/ASAAS - N8N - BITRIX24/docs/CAMADA6-DADOS-INTELIGENCIA-BITRIX24.md` linhas 36–230; `CAMADA3-COMUNICACAO-BITRIX24.md` linhas 150–170.
- **Texto pronto:**
  > **Linha de base da captação (Bitrix, 09/03/2026):** 93,6% dos 12.061 leads estavam sem dono e só 6,3% viraram negócio; 1,2% da base de 51.846 empresas estava ativa. Metas da Fase 0 a medir no Singu/Champions: % de leads distribuídos em até 1 dia útil (RN-06), % de ICPs do rodízio ativados em 6 meses (RN-03), taxa de conversão lead→orçamento→pedido por origem (Lux, site, WhatsApp, indicação).

### C6-A-12 — SMS como canal (Comtele)

- **Tipo:** LACUNA pequena. Estudo, **[PLANEJADO]**.
- **Onde entra:** Matriz de integrações (Parte 7); ficha Zapp/Hello; marketing.
- **O que diz:**
  - Cenários desenhados: SMS disparado por gatilho do Bitrix/n8n; envio a grupo; agendamento; resposta do cliente gravada na timeline; status de entrega; alerta de saldo baixo.
  - Cuidado: na API da Comtele, duas rotas "listar" **criam** registros.
  - Fonte: `~/Acervo-IA/projetos-claude/Adm01/ANÁLISE - API - COMTELE/docs/Comtele_API_Analise_Completa.md` §9; `PROJETO.md`.
- **Comparação:** o manual só cita SMS como reserva do Lalamove (`B-MATRIZ…:353,727`).
- **Texto pronto:**
  > **SMS (Comtele) — [PLANEJADO], só estudo (mar/2026):** canal previsto para aviso e campanha curta, com envio por gatilho, agendamento e resposta registrada na ficha do cliente. Ainda sem dono no ecossistema; se for adotado, deve passar pelo Zapp (dono da comunicação) e respeitar o mesmo "PARE".

### C6-A-13 — Entregabilidade do e-mail da Promo

- **Tipo:** MELHORIA.
- **Onde entra:** 4.15 TI/Marketing; fichas Fuxico/Lux (campanhas de e-mail).
- **O que diz:**
  - Domínio fora de listas negras; DKIM de 2048 bits gerado; DMARC em `p=none` (só monitora); SPF só cobre o Google, em modo "soft".
  - O DNS é de um provedor terceirizado: a Promo não altera direto.
  - Plano: subir o DMARC para `quarantine` depois de 2 semanas de relatórios e incluir no SPF todo sistema que envia e-mail.
  - Fonte: `~/Acervo-IA/projetos-claude/Adm01/EMAIL - ANTI SPAM/PROJETO.md`.
- **Texto pronto:**
  > **E-mail da Promo (estado em 2026, NÃO VERIFICADO hoje):** autenticação incompleta — DMARC só monitorando e SPF cobrindo só o Google. Antes de qualquer campanha por e-mail (Lux, Fuxico, Champions), a TI deve incluir no SPF os sistemas que enviam, subir o DMARC para "quarentena" e confirmar o DKIM ativo; mudanças de DNS passam pelo provedor terceirizado.

### C6-A-14 — "Levai Logística" no contrato da Total Express

- **Tipo:** LACUNA pequena (NÃO VERIFICADO).
- **Onde entra:** Parte 2.1, "Empresas do grupo" (plano-D18); ficha Loggi.
- **O que diz:** contratante "LEVAI LOGISTICA" com o CNPJ da Brasil Marcas (36.835.552/0001-67) no contrato da Total Express (`~/Acervo-IA/projetos-claude/Adm01/TOTAL EXPRESS - API/PROJETO.md:17-19`). O manual lista só Brasil Marcas, João Batista e Joaquim Ataides.
- **Texto pronto:**
  > **Conferir com o dono:** a Total Express registra a contratante como "Levai Logística" com o CNPJ da Brasil Marcas. Se for nome fantasia da Brasil Marcas, anotar no cadastro de empresas do grupo (Finance).

### C6-A-15 — Unificação Singu + Promo Sales (mar/2026) e inteligência relacional

- **Tipo:** DIVERGÊNCIA HISTÓRICA (já citada em `Singu_V2.md:562`; sem lacuna nova).
- **O que diz:** em 21/03/2026, o repositório `promo-unified` juntou o Singu ("inteligência relacional": DISC, RFM, VAK, gatilhos comportamentais) com o Promo Sales/Sales Arena (gamificação, SDR/Closer, rankings) num só banco (`SALESPRO - UNIFICAÇÃO/docs/PROMPT_CONTINUACAO_PROMO_UNIFIED.md`). Hoje a gamificação está no Champions e o cadastro no Singu: coerente com o desenho atual. Nada a colar.

### Conferido e coerente (sem achado)

- **Plano "Supply só compras, catálogo no Gifts"** (21/11; decisões D-1..D-6): bate com o plano-D34. Fonte: `PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/docs/claude-PLANO_PROMO_SUPPLY_SO_COMPRAS_CATALOGO_NO_PROMO_GIFTS.md`.
- **Reforma Tributária e Receita no Finance:** coberto por `Promo_Finance_V2.md:58,117,245`.
- **Migrações Lovable → Supabase próprio** (`Auditoria de Bancos/PROJETO.md`): técnicas, refletidas nos dossiês.

## 3. Lista completa dos arquivos da sub-fatia (prova de cobertura)

546 arquivos. "Lido por estrutura" = títulos e seções lidos, com o motivo; "lido: propósito e estado" = PROJETO.md de projeto técnico lido nas seções de propósito, estado e decisões. Nomes de pessoas em pastas jurídicas ou de saúde foram omitidos.

| Arquivo (em `~/Acervo-IA/projetos-claude/`) | Bytes | Situação |
|---|---|---|
| `Adm01/ANÁLISE - API - ASAAS/PROJETO.md` | 4.255 | lido: propósito e estado — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - ASAAS/docs/ASAAS_DOC_FINAL.html` | 53.767 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - ASAAS/docs/ASAAS_DOC_FINAL.md` | 34.788 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - ASAAS/docs/ASAAS_DOC_FINAL_CONSOLIDADA (8af5df).docx` | 72.364 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - ASAAS/docs/ASAAS_DOC_FINAL_CONSOLIDADA.docx` | 72.364 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - ASAAS/docs/asaas_api_analise_completa.docx` | 52.986 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - ASAAS/docs/asaas_camadas_2_3_4 (ea06cf).docx` | 23.675 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - ASAAS/docs/asaas_camadas_2_3_4.docx` | 23.675 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - ASAAS/docs/asaas_doc_definitiva.docx` | 39.602 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - ASAAS/docs/asaas_sandbox_scan.docx` | 15.459 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - ASAAS/docs/asaas_varredura_exaustiva.docx` | 18.411 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - COMTELE/PROJETO.md` | 3.872 | lido integralmente |
| `Adm01/ANÁLISE - API - COMTELE/docs/Comtele_API_Analise_Completa (209fd7).md` | 30.143 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - COMTELE/docs/Comtele_API_Analise_Completa (481af3).html` | 75.153 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - COMTELE/docs/Comtele_API_Analise_Completa (5ac464).html` | 75.153 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - COMTELE/docs/Comtele_API_Analise_Completa (650804).md` | 30.143 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - COMTELE/docs/Comtele_API_Analise_Completa (dc357c).html` | 75.153 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - COMTELE/docs/Comtele_API_Analise_Completa (e75e05).md` | 30.143 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - COMTELE/docs/Comtele_API_Analise_Completa.html` | 75.153 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - COMTELE/docs/Comtele_API_Analise_Completa.md` | 30.143 | lido por estrutura + §9 cenários N8N/Bitrix — manual de API de terceiro |
| `Adm01/ANÁLISE - API - COMTELE/docs/comtele_analise_tecnica_completa (0c6832).md` | 35.265 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - COMTELE/docs/comtele_analise_tecnica_completa (3fbaba).md` | 35.265 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - COMTELE/docs/comtele_analise_tecnica_completa.md` | 35.265 | lido por estrutura + §12 cenários — manual de API de terceiro |
| `Adm01/ANÁLISE - API - LEADCONTACT/PROJETO.md` | 6.945 | lido integralmente |
| `Adm01/ANÁLISE - API - LEADCONTACT/docs/LeadContact_API_Analise_Definitiva.md` | 32.264 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - LEADCONTACT/docs/LeadContact_API_Analise_Definitiva_v3.md` | 39.318 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - LEADCONTACT/docs/LeadContact_Documentacao_Exaustiva.md` | 48.715 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - LEADCONTACT/docs/LeadContact_Modus_Operandi.docx` | 32.878 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - LEADCONTACT/docs/LeadContact_Modus_Operandi.html` | 48.976 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - LEADCONTACT/docs/LeadContact_Modus_Operandi.md` | 30.100 | lido por estrutura — engenharia reversa de extensão de terceiro |
| `Adm01/ANÁLISE - API - LEADCONTACT/docs/SIMULATION_REPORT.txt` | 2.071 | lido integralmente — relatório de teste técnico |
| `Adm01/ANÁLISE - API - LEADCONTACT/docs/leadcontact_pro_CHANGELOG.md` | 9.288 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - LEADCONTACT/docs/leadcontact_pro_README (9bfe0f).md` | 20.217 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - LEADCONTACT/docs/leadcontact_pro_README.md` | 5.304 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - LEADCONTACT/docs/leadcontact_pro_client.py` | 51.041 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - LEADCONTACT/docs/simulate.py` | 17.515 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - MAPBOX/PROJETO.md` | 4.168 | lido integralmente |
| `Adm01/ANÁLISE - API - MAPBOX/docs/MAPBOX_ANALISE_TECNICA_EXAUSTIVA.md` | 55.728 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - MAPBOX/docs/MAPBOX_DOCUMENTO_DEFINITIVO.html` | 269.950 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - MAPBOX/docs/MAPBOX_PROMOBRINDES_ANALISE_INTERNA (1114e3).md` | 49.337 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - MAPBOX/docs/MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md` | 49.337 | lido por estrutura — inventário técnico da conta Mapbox |
| `Adm01/ANÁLISE - API - MAPBOX/docs/mapbox_analise_tecnica.docx` | 67.973 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/PROJETO.md` | 6.947 | lido: propósito e estado — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_ANALISE_DEFINITIVA (15624e).md` | 30.880 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_ANALISE_DEFINITIVA (2dfa46).md` | 30.880 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_ANALISE_DEFINITIVA (a4146f).md` | 30.880 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_ANALISE_DEFINITIVA (bc3711).md` | 30.880 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_ANALISE_DEFINITIVA (f36a4d).md` | 30.880 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_ANALISE_DEFINITIVA.md` | 30.880 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_DADOS_REAIS_PRODUCAO.md` | 8.668 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_GAPS_E_CORRECOES_MCP (56786c).md` | 12.142 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_GAPS_E_CORRECOES_MCP (bf5789).md` | 12.142 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_GAPS_E_CORRECOES_MCP.md` | 12.142 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_MANUAL_COMPLETO_MCP.html` | 61.494 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_MAPA_COMPLETO_ENDPOINTS (6f6470).md` | 10.834 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_MAPA_COMPLETO_ENDPOINTS.md` | 10.834 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/MELHOR_ENVIO_REFERENCIA_TECNICA_DEFINITIVA.md` | 35.766 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/WORKER_README (2e6f8a).md` | 1.947 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/WORKER_README (d5bf86).md` | 1.874 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/WORKER_README.md` | 2.145 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/descobertas_bundle (aac89d).md` | 12.098 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/descobertas_bundle.md` | 12.098 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/melhor-envio-mcp-docs.html` | 27.581 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/melhor-envio-mcp-worker (4ea146).js` | 33.449 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/melhor-envio-mcp-worker (8ddc1b).js` | 29.487 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/melhor-envio-mcp-worker (9f68dd).js` | 41.300 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/melhor-envio-mcp-worker.js` | 18.315 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/melhor_envio_analise_completa.docx` | 31.383 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/melhor_envio_deep_analysis_v2 (54c6a6).docx` | 41.628 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/melhor_envio_deep_analysis_v2 (bff7df).docx` | 41.628 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - MELHOR ENVIO/docs/melhor_envio_deep_analysis_v2.docx` | 41.628 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - PHANTOMBUSTER/PROJETO.md` | 4.656 | lido integralmente |
| `Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_ANALISE_COMPLETA (231687).md` | 46.139 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro · **contém segredo (não copiado)** |
| `Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_ANALISE_COMPLETA (5c35e1).md` | 46.139 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro · **contém segredo (não copiado)** |
| `Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_ANALISE_COMPLETA (60ffbb).md` | 46.139 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro · **contém segredo (não copiado)** |
| `Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_ANALISE_COMPLETA.html` | 88.753 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro · **contém segredo (não copiado)** |
| `Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_ANALISE_COMPLETA.md` | 46.139 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro · **contém segredo (não copiado)** |
| `Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_UNIFICADO (5c284d).md` | 46.459 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro · **contém segredo (não copiado)** |
| `Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_UNIFICADO (b9b178).html` | 84.438 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro · **contém segredo (não copiado)** |
| `Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_UNIFICADO.html` | 80.430 | lido por estrutura — versão/duplicata ou código do mesmo estudo de API de terceiro · **contém segredo (não copiado)** |
| `Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_UNIFICADO.md` | 43.636 | lido por estrutura + Partes 3 e 9 integrais — engenharia reversa de API de terceiro · **contém segredo (não copiado)** |
| `Adm01/ANÁLISE - API - RODONAVES/PROJETO.md` | 15.259 | lido: propósito e estado — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/ANALISE_DEFINITIVA_API_RODONAVES.md` | 14.115 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/ANALISE_PROFUNDA_API_RODONAVES (25ce53).md` | 19.124 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/ANALISE_PROFUNDA_API_RODONAVES.md` | 19.124 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/ANALISE_TECNICA_COMPLETA_API_RODONAVES (6fcd98).md` | 56.570 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/ANALISE_TECNICA_COMPLETA_API_RODONAVES.md` | 56.570 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/Analise_Exaustiva_API_Rodonaves_Transportes (58a10e).docx` | 33.724 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/Analise_Exaustiva_API_Rodonaves_Transportes (bdda0e).docx` | 26.599 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/Analise_Exaustiva_API_Rodonaves_Transportes.docx` | 33.724 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/PHASE1_RESULTS.json` | 4.078 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/PHASE2_RESULTS.json` | 1.872 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/PLANO_D2_REFATORACAO_v6.7.0.md` | 9.745 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RELATORIO_SESSAO_2.md` | 7.164 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RETOMAR_AQUI.md` | 1.412 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_API_ANALISE_UNIFICADA (0bf73b).md` | 116.892 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_API_ANALISE_UNIFICADA (e28956).html` | 223.525 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_API_ANALISE_UNIFICADA.html` | 223.525 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_API_ANALISE_UNIFICADA.md` | 116.892 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_API_ANALISE_UNIFICADA_v2.html` | 258.813 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_DOCUMENTACAO_COMPLETA (90b429).html` | 86.702 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_DOCUMENTACAO_COMPLETA (db4882).md` | 47.690 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_DOCUMENTACAO_COMPLETA.html` | 86.702 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_DOCUMENTACAO_COMPLETA.md` | 47.690 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_v6.0.0_DOCUMENTACAO.html` | 117.783 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_v6.0.0_DOCUMENTACAO.md` | 61.527 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_v6.9.0_DOCUMENTACAO (a13dd3).md` | 72.320 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_v6.9.0_DOCUMENTACAO.html` | 119.149 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_v6.9.0_DOCUMENTACAO.md` | 72.320 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_v6.9.0_DOC_COMPLETA (5906e4).md` | 115.441 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_v6.9.0_DOC_COMPLETA (afda71).html` | 204.662 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_v6.9.0_DOC_COMPLETA (c6ce78).html` | 204.662 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_v6.9.0_DOC_COMPLETA.html` | 204.662 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/RODONAVES_MCP_v6.9.0_DOC_COMPLETA.md` | 115.441 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/audit_dashboard.jsx` | 22.545 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/customer_openapi_spec_v1.24.7 (6fee19).json` | 63.961 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/customer_openapi_spec_v1.24.7 (9b4737).json` | 63.961 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/customer_openapi_spec_v1.24.7 (ff46f8).json` | 63.961 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/customer_openapi_spec_v1.24.7.json` | 63.961 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/pickup_automatic_openapi_spec_v1.17.12.json` | 51.400 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/quotation_openapi_spec_v1.19.10 (415db1).json` | 32.653 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/quotation_openapi_spec_v1.19.10 (475809).json` | 32.653 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/quotation_openapi_spec_v1.19.10 (aaf19c).json` | 32.653 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/quotation_openapi_spec_v1.19.10 (acc1e6).json` | 32.653 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/quotation_openapi_spec_v1.19.10.json` | 32.653 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/rodonaves-mcp-v6.0.0.js` | 181.167 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/rodonaves-mcp-v6.5.0-LIVE.js` | 248.211 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/rodonaves-mcp-v6.7.0.js` | 250.573 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/rodonaves-mcp-v6.8.0 (aa0e81).js` | 276.434 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/rodonaves-mcp-v6.8.0.js` | 265.698 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/rodonaves-mcp-v6.9.0 (58549b).js` | 287.162 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/rodonaves-mcp-v6.9.0.js` | 287.162 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/rodonaves_cotacao_automatica.py` | 25.762 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/selfattendance_openapi_spec_v1.99.4.json` | 20.986 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/tracking_openapi_spec_v1.27.3 (368925).json` | 69.052 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/tracking_openapi_spec_v1.27.3 (598fbb).json` | 69.052 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/tracking_openapi_spec_v1.27.3 (5e6c81).json` | 69.052 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - RODONAVES/docs/tracking_openapi_spec_v1.27.3.json` | 69.052 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/PROJETO.md` | 5.401 | lido: propósito e estado — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/SPOT_addendum_v6 (821a37).md` | 16.816 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/SPOT_addendum_v6 (fda6d3).md` | 16.816 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/SPOT_addendum_v6.md` | 16.816 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_consolidada_v6.html` | 53.900 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v5 (1752a9).md` | 26.551 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v5 (5da4a2).md` | 26.551 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v5 (82420d).md` | 26.551 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v5 (ce6675).md` | 26.551 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v5.md` | 26.551 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v7.html` | 68.384 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/SPOT_analise_definitiva_v7.md` | 37.823 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_exaustiva (3ed6a6).html` | 75.840 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_exaustiva (a7be0d).md` | 47.128 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_exaustiva.html` | 75.840 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_exaustiva.md` | 47.128 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_real_v3 (b0d064).md` | 16.943 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_real_v3 (b295a4).html` | 17.597 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_real_v3.html` | 17.597 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_real_v3.md` | 16.943 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_tecnica_v4 (2b931f).md` | 23.591 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_tecnica_v4 (84ac81).md` | 23.591 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_tecnica_v4 (c6dd95).md` | 23.591 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_tecnica_v4 (f5067e).md` | 23.591 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ANÁLISE - API - SPOT/docs/spotgifts_analise_tecnica_v4.md` | 23.591 | lido por estrutura — manual/engenharia reversa de API de terceiro |
| `Adm01/ARQUITETURA BD - ATUALIZADA - PROMO GIFTS/PROJETO.md` | 4.182 | lido: propósito e estado — técnico |
| `Adm01/ASAAS - N8N - BITRIX24/PROJETO.md` | 5.389 | lido: propósito e estado — documentação de API/Bitrix. técnica |
| `Adm01/ASAAS - N8N - BITRIX24/docs/ASAAS_DOC_FINAL.md` | 34.788 | lido pela V5 (§4.3 e §7); não relido |
| `Adm01/ASAAS - N8N - BITRIX24/docs/ASAAS_DOC_FINAL_CONSOLIDADA.docx` | 72.364 | lido por estrutura — manual/varredura técnica do Bitrix/n8n/Evolution |
| `Adm01/ASAAS - N8N - BITRIX24/docs/Asaas -Credenciais - SandBox - Api.txt` | 222 | excluído — arquivo de credenciais |
| `Adm01/ASAAS - N8N - BITRIX24/docs/CAMADA2-AUTOMACAO-BITRIX24.md` | 12.400 | lido por estrutura — manual/varredura técnica do Bitrix/n8n/Evolution |
| `Adm01/ASAAS - N8N - BITRIX24/docs/CAMADA3-COMUNICACAO-BITRIX24.md` | 10.413 | lido: trechos de prospecção e WhatsApp (retrato de 09/03/2026) |
| `Adm01/ASAAS - N8N - BITRIX24/docs/CAMADA4-APPS-INTEGRACOES-BITRIX24.md` | 9.910 | lido por estrutura + trecho Prospecção/OSINT |
| `Adm01/ASAAS - N8N - BITRIX24/docs/CAMADA5-PERMISSOES-SEGURANCA-BITRIX24.md` | 9.279 | lido por estrutura (lista de usuários: só nome e cargo) |
| `Adm01/ASAAS - N8N - BITRIX24/docs/CAMADA6-DADOS-INTELIGENCIA-BITRIX24.md` | 12.478 | lido: volumes. funil de leads. carteira. RFM. scripts. OSINT (retrato de 09/03/2026) |
| `Adm01/ASAAS - N8N - BITRIX24/docs/Cloudflare - Credenciais.txt` | 421 | excluído — arquivo de credenciais |
| `Adm01/ASAAS - N8N - BITRIX24/docs/Credenciais - API - Cloudflare - Workers.txt` | 177 | excluído — arquivo de credenciais |
| `Adm01/ASAAS - N8N - BITRIX24/docs/Credenciais - Evolution Api.txt` | 74 | excluído — arquivo de credenciais |
| `Adm01/ASAAS - N8N - BITRIX24/docs/DOCUMENTACAO-MESTRE-BITRIX24.md` | 269.732 | lido por estrutura — manual/varredura técnica do Bitrix/n8n/Evolution |
| `Adm01/ASAAS - N8N - BITRIX24/docs/Evolution_API_Analise_Completa.md` | 38.310 | lido por estrutura — manual/varredura técnica do Bitrix/n8n/Evolution |
| `Adm01/ASAAS - N8N - BITRIX24/docs/MANUAL-API-BITRIX24-UNIVERSAL.docx` | 21.704 | lido por estrutura — manual/varredura técnica do Bitrix/n8n/Evolution |
| `Adm01/ASAAS - N8N - BITRIX24/docs/MANUAL-API-BITRIX24-UNIVERSAL.md` | 18.333 | lido por estrutura — manual/varredura técnica do Bitrix/n8n/Evolution |
| `Adm01/ASAAS - N8N - BITRIX24/docs/VARREDURA-PORTAL-BITRIX24-PROMOBRINDES.md` | 51.407 | lido por estrutura — manual/varredura técnica do Bitrix/n8n/Evolution |
| `Adm01/ASAAS - N8N - BITRIX24/docs/guia_n8n_raio_x.md` | 21.042 | lido por estrutura — manual/varredura técnica do Bitrix/n8n/Evolution |
| `Adm01/ASAAS - N8N - BITRIX24/docs/relatorio_n8n_raio_x.docx` | 25.681 | lido por estrutura — manual/varredura técnica do Bitrix/n8n/Evolution |
| `Adm01/ASAAS - N8N - BITRIX24/docs/tokens-atualizados.txt` | 507 | excluído — arquivo de credenciais |
| `Adm01/Auditoria de Bancos/PROJETO.md` | 13.310 | lido integralmente · **contém segredo (não copiado)** |
| `Adm01/BANCO DE DADOS  - SUPABASE - EMPRESAS/PROJETO.md` | 9.687 | lido integralmente |
| `Adm01/BANCO DE DADOS  - SUPABASE - EMPRESAS/docs/PROMPT_CONTINUACAO_SICOOB_SESSAO5.md` | 13.545 | lido: contexto. 7 regras. padrão de Singulares. workflow e checklist (linhas 1–132. 205–245); restante é estado/UUIDs |
| `Adm01/BANCO DE DADOS - CRESOL/PROJETO.md` | 581 | lido integralmente |
| `Adm01/BANCO DE DADOS - CRESOL/docs/CRESOL_AGENCIAS_983.html` | 470.256 | lido por estrutura — técnico |
| `Adm01/BANCO DE DADOS - CRESOL/docs/CRESOL_AGENCIAS_983.md` | 177.178 | lido por estrutura (cabeçalho e resumo por UF) — lista de 983 agências (dado de empresa) |
| `Adm01/BANCO DE DADOS - CRESOL/docs/GUIA_RASPAGEM_CRESOL.html` | 13.331 | lido por estrutura — técnico |
| `Adm01/BANCO DE DADOS - CRESOL/docs/GUIA_RASPAGEM_CRESOL.md` | 23.281 | lido: estrutura + §1 (campos captados) e §8 (cruzamento BCB); restante é script e grade de coordenadas |
| `Adm01/BANCO DE DADOS - SICOOB/PROJETO.md` | 192 | lido integralmente |
| `Adm01/BANCO DE DADOS - SUPABASE - PRODUTOS/PROJETO.md` | 4.083 | lido: propósito e estado — gateway MCP/banco. técnico |
| `Adm01/BANCO DE DADOS - SUPABASE - PRODUTOS/docs/RELATORIO_AUDITORIA_PRE_PROD.md` | 6.891 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/BRASPRESS - MCP/PROJETO.md` | 5.656 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/BRASPRESS - MCP/docs/BRASPRESS_MCP_GUIA_RAPIDO.md` | 3.574 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/CLAUDE CODE - AJUSTES LOVABLE/PROJETO.md` | 4.846 | lido: propósito e estado — engenharia/infra |
| `Adm01/CLAUDE CODE - AJUSTES LOVABLE/docs/EVOLUTION-API-ANALYSIS.md` | 6.646 | lido por estrutura — engenharia/infra |
| `Adm01/CLAUDE CODE - AJUSTES LOVABLE/docs/FATOR-X-COMPREHENSIVE-TEST-REPORT.md` | 5.169 | lido por estrutura — engenharia/infra |
| `Adm01/CLAUDE CODE - AJUSTES LOVABLE/docs/FATOR-X-DATABASE-ARCHITECTURE.md` | 18.500 | lido por estrutura — engenharia/infra |
| `Adm01/CLAUDE CODE - AJUSTES LOVABLE/docs/FATOR-X-TEST-REPORT (650a4e).md` | 4.112 | lido por estrutura — engenharia/infra |
| `Adm01/CLAUDE CODE - AJUSTES LOVABLE/docs/FATOR-X-TEST-REPORT.md` | 4.112 | lido por estrutura — engenharia/infra |
| `Adm01/CLAUDE CODE - AJUSTES LOVABLE/docs/LOVABLE-SUPABASE-ACCESS-PLAYBOOK.md` | 14.065 | lido por estrutura — engenharia/infra · **contém segredo (não copiado)** |
| `Adm01/CORREÇÃO BUGS BD - PROMO GIFTS/PROJETO.md` | 11.174 | lido: propósito e estado — técnico |
| `Adm01/DANILA/PROJETO.md` | 3.534 | lido pela V5 (V5-ACERVO §4); não relido |
| `Adm01/DEFESA - AÇÃO TRABALHISTA/PROJETO.md` | 8.553 | excluído sem abrir — processo trabalhista/exame (dado pessoal) |
| `Adm01/DEFESA - AÇÃO TRABALHISTA/docs/[nome de arquivo omitido]` | 55.857 | excluído sem abrir — processo trabalhista/exame (dado pessoal) |
| `Adm01/DEFESA - AÇÃO TRABALHISTA/docs/[nome de arquivo omitido]` | 62.513 | excluído sem abrir — processo trabalhista/exame (dado pessoal) |
| `Adm01/DEFESA - AÇÃO TRABALHISTA/docs/[nome de arquivo omitido]` | 10.997 | excluído sem abrir — processo trabalhista/exame (dado pessoal) |
| `Adm01/DEFESA - AÇÃO TRABALHISTA/docs/[nome de arquivo omitido]` | 21.997 | excluído sem abrir — processo trabalhista/exame (dado pessoal) |
| `Adm01/DEFESA - TRABALHISTA - [nome omitido]/PROJETO.md` | 199 | excluído sem abrir — processo trabalhista/exame (dado pessoal) |
| `Adm01/DEFESA [nome omitido]/PROJETO.md` | 2.728 | excluído sem abrir — processo trabalhista/exame (dado pessoal) |
| `Adm01/DEPARTAMENTO PESSOAL V3 - INTEGRAÇÃO - PONTO ATEC SOFWARE - HENRY/PROJETO.md` | 769 | lido: propósito e estado — plano técnico de integração de ponto (dossiê DP V3) |
| `Adm01/DEPARTAMENTO PESSOAL V3 - INTEGRAÇÃO - PONTO ATEC SOFWARE - HENRY/docs/PLANO_INTEGRACAO_PONTO_HENRY_ATECSOFT (210ade).md` | 39.410 | lido por estrutura — plano técnico de integração de ponto (dossiê DP V3) |
| `Adm01/DEPARTAMENTO PESSOAL V3 - INTEGRAÇÃO - PONTO ATEC SOFWARE - HENRY/docs/PLANO_INTEGRACAO_PONTO_HENRY_ATECSOFT (7f174b).md` | 30.057 | lido por estrutura — plano técnico de integração de ponto (dossiê DP V3) |
| `Adm01/DEPARTAMENTO PESSOAL V3 - INTEGRAÇÃO - PONTO ATEC SOFWARE - HENRY/docs/PLANO_INTEGRACAO_PONTO_HENRY_ATECSOFT.md` | 30.057 | lido por estrutura — plano técnico de integração de ponto (dossiê DP V3) |
| `Adm01/DEPARTAMENTO PESSOAL V3 - INTEGRAÇÃO - PONTO ATEC SOFWARE - HENRY/docs/ponto-atecsoft-estrutura.md` | 25.155 | lido por estrutura — plano técnico de integração de ponto (dossiê DP V3) |
| `Adm01/DEPARTAMENTOS E SISTEMAS - PROMO BRINDES/PROJETO.md` | 4.372 | lido pela V5 (V5-ACERVO §4); não relido |
| `Adm01/DEPARTAMENTOS E SISTEMAS - PROMO BRINDES/docs/relatorio-departamentos-promo-brindes.md` | 39.746 | lido pela V5 (V5-ACERVO §4); não relido |
| `Adm01/DEPLOY OFICIAL - PROMO FINANCE/PROJETO.md` | 2.256 | lido: propósito e estado — deploy/infra. técnico |
| `Adm01/DEPLOY OFICIAL - PROMO GIFTS/PROJETO.md` | 13.357 | lido integralmente · **contém segredo (não copiado)** |
| `Adm01/DEPLOY OFICIAL - PROMO GIFTS/docs/AUDITORIA-PROFUNDA-PROMOGIFTS-PRE-PROD.md` | 65.426 | lido por estrutura + linhas com "vendedor" — auditoria técnica de mai/2026 (superada) |
| `Adm01/DEPLOY OFICIAL - PROMO GIFTS/docs/RELATORIO-AUDITORIA-PROMOGIFTS.md` | 31.273 | lido por estrutura — documentação técnica |
| `Adm01/DEPLOY OFICIAL - PROMO GIFTS/docs/lovable-mcp-server-DOCS.html` | 65.590 | lido por estrutura — documentação técnica |
| `Adm01/DEPLOY OFICIAL - PROMO GIFTS/docs/lovable-mcp-server-DOCS.md` | 40.255 | lido por estrutura — documentação técnica |
| `Adm01/DEPLOY OFICIAL - ZAPP WEB/PROJETO.md` | 9.741 | lido: propósito e estado — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/DEPLOY OFICIAL - ZAPP WEB/docs/AUDITORIA-ZAPP-WEB-2026-05-09.md` | 29.338 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/DEPLOY OFICIAL - ZAPP WEB/docs/handoff-2026-05-07-supabase-backup-and-drift.md` | 31.182 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/DEPLOY OFICIAL - ZAPP WEB/docs/inventario-vps-atomicabr-2026-05-08 (eaa379).html` | 35.122 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/DEPLOY OFICIAL - ZAPP WEB/docs/inventario-vps-atomicabr-2026-05-08.html` | 35.122 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/DEPLOY OFICIAL - ZAPP WEB/docs/inventario-vps-atomicabr-2026-05-08.md` | 17.063 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/DESACOPLAMENTO - FASE 1/PROJETO.md` | 9.454 | lido: propósito e estado — desacoplamento técnico Zapp×Evolution |
| `Adm01/DESACOPLAMENTO EVO API - ZAPP WEB/PROJETO.md` | 10.068 | lido: propósito e estado — infraestrutura WhatsApp (Evolution). técnico |
| `Adm01/EMAIL - ANTI SPAM/PROJETO.md` | 3.246 | lido integralmente |
| `Adm01/EVO - NOVA VERSÃO/PROJETO.md` | 9.720 | lido: propósito e estado — infraestrutura WhatsApp (Evolution). técnico |
| `Adm01/EVO - NOVA VERSÃO/docs/plano-correcao-evo-api-10-etapas.md` | 23.832 | lido por estrutura — infraestrutura WhatsApp (Evolution). técnico |
| `Adm01/EVO API - MELHORIAS/PROJETO.md` | 16.359 | lido: propósito e estado — infraestrutura WhatsApp (Evolution). técnico |
| `Adm01/EVO API - MELHORIAS/docs/PLANO-100-EVO-OTIMIZACAO.md` | 20.617 | lido por estrutura — infraestrutura WhatsApp (Evolution). técnico |
| `Adm01/EVO API - MELHORIAS/docs/evolution-api-postgres-prisma-ingestao.md` | 77.435 | lido por estrutura — infraestrutura WhatsApp (Evolution). técnico |
| `Adm01/Emissao de Nota Simples Remessa Via painel cotacao e financeiro/PROJETO.md` | 5.347 | lido pela V5 (V5-ACERVO §4); não relido |
| `Adm01/Exames [nome omitido]/PROJETO.md` | 183 | excluído sem abrir — processo trabalhista/exame (dado pessoal) |
| `Adm01/FATOR X - ADM01/PROJETO.md` | 4.634 | lido: propósito e estado — auditorias técnicas do Fator X (cobertas pelo dossiê Fator_X_V2) |
| `Adm01/FATOR X - ADM01/docs/Fator X- Critical Gaps Against State-of-the-Art AI Agent Platforms 2025-2026 (2dab62).md` | 31.073 | lido por estrutura — auditorias técnicas do Fator X (cobertas pelo dossiê Fator_X_V2) |
| `Adm01/FATOR X - ADM01/docs/Fator X- Critical Gaps Against State-of-the-Art AI Agent Platforms 2025-2026.md` | 31.073 | lido por estrutura — auditorias técnicas do Fator X (cobertas pelo dossiê Fator_X_V2) |
| `Adm01/FATOR X - ADM01/docs/fator-x-analise-completa (4b0706).md` | 14.012 | lido por estrutura — auditorias técnicas do Fator X (cobertas pelo dossiê Fator_X_V2) |
| `Adm01/FATOR X - ADM01/docs/fator-x-analise-completa.md` | 14.012 | lido por estrutura — auditorias técnicas do Fator X (cobertas pelo dossiê Fator_X_V2) |
| `Adm01/FATOR X - ADM01/docs/fator-x-auditoria-14-bugs.md` | 10.015 | lido por estrutura — auditorias técnicas do Fator X (cobertas pelo dossiê Fator_X_V2) |
| `Adm01/FATOR X - ADM01/docs/fator-x-auditoria-frontend (12d004).md` | 9.949 | lido por estrutura — auditorias técnicas do Fator X (cobertas pelo dossiê Fator_X_V2) |
| `Adm01/FATOR X - ADM01/docs/fator-x-auditoria-frontend-final.md` | 4.832 | lido por estrutura — auditorias técnicas do Fator X (cobertas pelo dossiê Fator_X_V2) |
| `Adm01/FATOR X - ADM01/docs/fator-x-auditoria-frontend.md` | 9.949 | lido por estrutura — auditorias técnicas do Fator X (cobertas pelo dossiê Fator_X_V2) |
| `Adm01/FATOR X - ADM01/docs/fator-x-segunda-auditoria.md` | 6.113 | lido por estrutura — auditorias técnicas do Fator X (cobertas pelo dossiê Fator_X_V2) |
| `Adm01/GOOGLE - PLACE - RASPAGEM - PROJETO PROMO/PROJETO.md` | 3.569 | lido integralmente |
| `Adm01/GOOGLE - PLACE - RASPAGEM - PROJETO PROMO/docs/gmaps-bitrix24-panel.jsx` | 34.724 | lido por estrutura — código React; lido o mapeamento de campos para o Bitrix (linhas 232–246) |
| `Adm01/GRAPHIFY/PROJETO.md` | 4.481 | lido: propósito e estado — técnico |
| `Adm01/GRAVAÇÃO PRODUTOS/PROJETO.md` | 3.931 | lido pela V5 (V5-ACERVO §4); não relido |
| `Adm01/GUIA DESENVOLVIMENTO SISTEMAS - AGENTES DE IA/PROJETO.md` | 4.255 | lido integralmente |
| `Adm01/GUIA DESENVOLVIMENTO SISTEMAS - AGENTES DE IA/docs/guia-definitivo-promptops.md` | 87.195 | lido por estrutura — guia de engenharia para agentes (sem processo de negócio) |
| `Adm01/HERMES AGENTE/PROJETO.md` | 3.456 | lido: propósito e estado — técnico |
| `Adm01/HIGGSFIELD - MCP/PROJETO.md` | 3.747 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LALAMOVE - N8N - BITRIX24/PROJETO.md` | 5.073 | lido pela V5 (V5-ACERVO §4); não relido |
| `Adm01/LALAMOVE V2 - INTEGRAÇÃO - LALAMOVE/PROJETO.md` | 1.244 | lido: propósito e estado — planos técnicos Lalamove (dossiê Lalamove_V2) |
| `Adm01/LALAMOVE V2 - INTEGRAÇÃO - LALAMOVE/docs/claude-google-maps-x-lalamove-v2-analise-2026-11-21.md` | 10.998 | lido por estrutura — planos técnicos Lalamove (dossiê Lalamove_V2) |
| `Adm01/LALAMOVE V2 - INTEGRAÇÃO - LALAMOVE/docs/claude-google-maps-x-lalamove-v2-execucao-2026-11-21.md` | 2.696 | lido por estrutura — planos técnicos Lalamove (dossiê Lalamove_V2) |
| `Adm01/LALAMOVE V2 - INTEGRAÇÃO - LALAMOVE/docs/claude-google-maps-x-lalamove-v2-plano-100-etapas-2026-11-21.md` | 39.627 | lido por estrutura — planos técnicos Lalamove (dossiê Lalamove_V2) |
| `Adm01/LALAMOVE V2 - INTEGRAÇÃO - LALAMOVE/docs/claude-lalamove-v2-estado-e-plano-2026-11-21.md` | 3.196 | lido pela V5; não relido |
| `Adm01/LALAMOVE V2 - INTEGRAÇÃO - LALAMOVE/docs/claude-lalamove-v2-execucao-2026-11-21.md` | 8.156 | lido por estrutura — planos técnicos Lalamove (dossiê Lalamove_V2) |
| `Adm01/LALAMOVE V2 - INTEGRAÇÃO - LALAMOVE/docs/claude-mapbox-x-lalamove-v2-plano-100-etapas-2026-11-21.md` | 34.372 | lido por estrutura — planos técnicos Lalamove (dossiê Lalamove_V2) |
| `Adm01/LALAMOVE V2 - INTEGRAÇÃO - LALAMOVE/docs/lalamove-v2-execucao-2026-11-21.md` | 8.156 | lido por estrutura — planos técnicos Lalamove (dossiê Lalamove_V2) |
| `Adm01/LO/PROJETO.md` | 171 | lido pela V5 (V5-ACERVO §4); não relido |
| `Adm01/LOGGI FLOW V2 - INTEGRAÇÃO - GERAL/PROJETO.md` | 1.008 | lido: propósito e estado — planos técnicos de transportadoras (cobertos pelo dossiê Loggi_Flow_V2) |
| `Adm01/LOGGI FLOW V2 - INTEGRAÇÃO - GERAL/docs/PLANO_BRASPRESS_MULTITRANSPORTADORAS_200_ETAPAS.md` | 37.378 | lido por estrutura — planos técnicos de transportadoras (cobertos pelo dossiê Loggi_Flow_V2) |
| `Adm01/LOGGI FLOW V2 - INTEGRAÇÃO - GERAL/docs/PLANO_GOOGLE_MAPS_150_ETAPAS (1a01fe).md` | 60.882 | lido por estrutura — planos técnicos de transportadoras (cobertos pelo dossiê Loggi_Flow_V2) |
| `Adm01/LOGGI FLOW V2 - INTEGRAÇÃO - GERAL/docs/PLANO_GOOGLE_MAPS_150_ETAPAS.md` | 60.882 | lido por estrutura — planos técnicos de transportadoras (cobertos pelo dossiê Loggi_Flow_V2) |
| `Adm01/LOGGI FLOW V2 - INTEGRAÇÃO - GERAL/docs/PLANO_TRANSPORTADORAS_200_ETAPAS.md` | 71.731 | lido por estrutura — planos técnicos de transportadoras (cobertos pelo dossiê Loggi_Flow_V2) |
| `Adm01/LOGGI FLOW V2 - INTEGRAÇÃO - GERAL/docs/claude-PLANO_BRASPRESS_MULTITRANSPORTADORAS_200_ETAPAS.md` | 37.378 | lido por estrutura — planos técnicos de transportadoras (cobertos pelo dossiê Loggi_Flow_V2) |
| `Adm01/LOGGI FLOW V2 - INTEGRAÇÃO - GERAL/docs/claude-PLANO_TRANSPORTADORAS_200_ETAPAS.md` | 71.731 | lido por estrutura — planos técnicos de transportadoras (cobertos pelo dossiê Loggi_Flow_V2) |
| `Adm01/LOVABLE MCP - FATOR X/PROJETO.md` | 5.514 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - SINGU/PROJETO.md` | 7.017 | lido integralmente |
| `Adm01/LOVABLE MCP - SINGU/docs/SINGU_MIGRACAO_ESQUEMA_COMPLETA.md` | 9.824 | lido por estrutura (título/data) — relatório técnico de migração/testes do Singu. abr/2026 |
| `Adm01/LOVABLE MCP - SINGU/docs/SINGU_MIGRACAO_FINAL_V3.md` | 11.072 | lido por estrutura (título/data) — relatório técnico de migração/testes do Singu. abr/2026 |
| `Adm01/LOVABLE MCP - SINGU/docs/SINGU_MIGRACAO_RELATORIO_FINAL.md` | 3.881 | lido por estrutura (título/data) — relatório técnico de migração/testes do Singu. abr/2026 |
| `Adm01/LOVABLE MCP - SINGU/docs/SINGU_RELATORIO_TESTES_COMPLETO.md` | 8.349 | lido por estrutura (título/data) — relatório técnico de migração/testes do Singu. abr/2026 |
| `Adm01/LOVABLE MCP - ZAPP WEB/PROJETO.md` | 11.123 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/AUDITORIA_BD_SELFHOSTED_ZAPP_WEB.md` | 12.066 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/AUDITORIA_BD_ZAPP_WEB.md` | 16.907 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/AUDITORIA_STICKERS_ZAPP_WEB.md` | 12.303 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/DIAGNOSTICO_MIDIAS_ZAPP_WEB (f79877).md` | 7.582 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/DIAGNOSTICO_MIDIAS_ZAPP_WEB.md` | 7.582 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/PLANO_MIGRACAO_CLOUDFLARE_R2.md` | 18.049 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/RELATORIO_FINAL_BD_ZAPP_10_10 (4ae662).md` | 2.556 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/RELATORIO_FINAL_BD_ZAPP_10_10.md` | 2.556 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/RELATORIO_FINAL_CONSOLIDADO_10_10 (783039).md` | 3.867 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/RELATORIO_FINAL_CONSOLIDADO_10_10.md` | 3.867 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/RELATORIO_FINAL_MIDIAS_10_10.md` | 3.990 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/RELATORIO_MIDIAS_MELHORIAS_EXECUTADAS (365c91).md` | 3.023 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/RELATORIO_MIDIAS_MELHORIAS_EXECUTADAS.md` | 3.023 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/RELATORIO_MIGRACAO_R2_CONSOLIDADO (7cbbf9).md` | 2.500 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/RELATORIO_MIGRACAO_R2_CONSOLIDADO.md` | 2.500 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LOVABLE MCP - ZAPP WEB/docs/RELATORIO_MIGRACAO_R2_FINAL.md` | 5.232 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/LUX - SCRAPING/PROJETO.md` | 6.898 | lido integralmente · **contém segredo (não copiado)** |
| `Adm01/LUX - SCRAPING/docs/Inventário Completo de Portais de Compras para Fornecedores de Brindes Corporativos no Brasil.md` | 38.513 | lido: estrutura completa + §7 Cooperativas. §8–9 e conclusão (o resto é lista de URLs de portais) |
| `Adm01/MCP - CHAT GPT/PROJETO.md` | 3.479 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - CLAUDE CODE/PROJETO.md` | 3.694 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - CLAUDE CODE/docs/CLAUDE-CODE-BRIDGE-MCP.html` | 28.470 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - CLAUDE CODE/docs/CLAUDE-CODE-BRIDGE-MCP.md` | 20.768 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - LALAMOVE/PROJETO.md` | 2.882 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SSW TRANSPORTES/PROJETO.md` | 5.726 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE - LOVABLE CLOUD - BRINDES_SICOOB_V2/PROJETO.md` | 13.376 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE - LOVABLE CLOUD - FUXICO_V2/PROJETO.md` | 14.416 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE - LOVABLE CLOUD - PROMO DESIGN_V2/PROJETO.md` | 14.328 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE - LOVABLE CLOUD - PROMO_FINANCE_V2/PROJETO.md` | 14.256 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio · **contém segredo (não copiado)** |
| `Adm01/MCP - SUPABASE - LOVABLE CLOUD - SALES_MACHINE_V1/PROJETO.md` | 13.590 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE - LOVABLE CLOUD/PROJETO.md` | 5.663 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE - LOVABLE CLOUD/docs/MANUAL_extracao_service_role_lovable.md` | 11.267 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE - SELF HOSTED/PROJETO.md` | 5.880 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - BRINDES_WEB_V1/PROJETO.md` | 13.848 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - DEPARTAMENTO_PESSOAL_V3/PROJETO.md` | 14.320 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio · **contém segredo (não copiado)** |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - ESTOKI_V2/PROJETO.md` | 209 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - HELLO_V3/PROJETO.md` | 11.411 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - MATCH_V2/PROJETO.md` | 13.969 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - MULTIPLIXE_V2/PROJETO.md` | 13.695 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - MY PLACE_V2/PROJETO.md` | 13.536 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - PROMO_SUPPLY_V2/PROJETO.md` | 13.921 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - SENTINELA_V2/PROJETO.md` | 11.415 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - SINGU_V2/PROJETO.md` | 11.411 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - ZAPP_WEB_V2/PROJETO.md` | 11.414 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - ZAPP_WEB_V3 (01a0915e)/PROJETO.md` | 211 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MCP - SUPABASE-LOVABLE CLOUD - ZAPP_WEB_V3/PROJETO.md` | 11.414 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/MEDIA MTX - VISÃO/PROJETO.md` | 3.192 | lido: propósito e estado — técnico |
| `Adm01/MURILO - DEV JUNIOR/PROJETO.md` | 9.947 | lido integralmente · **contém segredo (não copiado)** |
| `Adm01/PLAYWRIGHT - MCP/PROJETO.md` | 3.522 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/PROMO FINANCE V2 - INTEGRAÇÃO - RECEITA FEDERAL GITHUB/PROJETO.md` | 879 | lido: propósito e estado — avaliações fiscais/Receita (dossiê Promo_Finance_V2) |
| `Adm01/PROMO FINANCE V2 - INTEGRAÇÃO - RECEITA FEDERAL GITHUB/docs/claude-AVALIACAO_MCP_FISCAL_BRASIL_DEHOR.md` | 4.287 | lido por estrutura — avaliações fiscais/Receita (dossiê Promo_Finance_V2) |
| `Adm01/PROMO FINANCE V2 - INTEGRAÇÃO - RECEITA FEDERAL GITHUB/docs/claude-AVALIACAO_NFE_IO_GITHUB.md` | 6.589 | lido por estrutura — avaliações fiscais/Receita (dossiê Promo_Finance_V2) |
| `Adm01/PROMO FINANCE V2 - INTEGRAÇÃO - RECEITA FEDERAL GITHUB/docs/claude-AVALIACAO_REPO_APHONSOAR_DADOS_CNPJ.md` | 3.108 | lido: veredito (não integrar) — base CNPJ da Receita |
| `Adm01/PROMO FINANCE V2 - INTEGRAÇÃO - RECEITA FEDERAL GITHUB/docs/claude-PLANO_100_ETAPAS_RT_RFB.md` | 28.302 | lido por estrutura — avaliações fiscais/Receita (dossiê Promo_Finance_V2) |
| `Adm01/PROMO FINANCE V2 - INTEGRAÇÃO - RECEITA FEDERAL GITHUB/docs/claude-PLANO_MELHORIAS_100_ETAPAS_CADASTRO_FISCAL.md` | 1.886 | lido por estrutura — avaliações fiscais/Receita (dossiê Promo_Finance_V2) |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/PROJETO.md` | 16.162 | lido: propósito e estado — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/ADR-001-image-architecture.md` | 4.898 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/SKILL.md` | 11.679 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/asia-pipeline-map (205060).md` | 8.625 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/asia-pipeline-map.md` | 8.625 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/audit-product-images-vs-cloudflare.md` | 10.001 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/badge-system-docs.html` | 91.969 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/badge-system-docs.md` | 65.323 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/data-dictionary.md` | 603.447 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/db-product-architecture-v2 (749eb1).html` | 50.055 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/db-product-architecture-v2 (cbe796).html` | 50.055 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/db-product-architecture-v2 (e0aa3e).html` | 50.055 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/db-product-architecture-v2.html` | 50.055 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/db-product-architecture-v2.md` | 27.847 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/db-refactor-handoff (90cdcd).md` | 22.597 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/db-refactor-handoff.md` | 22.597 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/gold-tables-column-survey.md` | 36.365 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/ingestao-apis-fornecedores (056157).md` | 6.496 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/ingestao-apis-fornecedores (364f65).md` | 6.496 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/ingestao-apis-fornecedores (bdb0e9).md` | 6.496 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/ingestao-apis-fornecedores.md` | 6.496 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/kit-components-architecture.md` | 52.863 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/migration_products_active_part1 (67ff7a).sql` | 10.088 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/migration_products_active_part1.sql` | 10.088 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/migration_products_active_part2 (7e6e16).sql` | 1.075 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/migration_products_active_part2.sql` | 1.075 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/migration_spot_cutover_v2.sql` | 11.962 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/product_images_schema_update_20260617.md` | 9.761 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/products-column-analysis.md` | 29.613 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/spot-pipeline-map.md` | 10.715 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/xbz-fontes-de-dados (bcfe03).md` | 12.805 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/xbz-fontes-de-dados.md` | 12.805 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/xbz-pipeline-map.md` | 8.828 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/xbz-video-pipeline-map (846bf4).md` | 7.005 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/xbz-video-pipeline-map.md` | 9.290 | lido por estrutura — gateway MCP/banco. técnico |
| `Adm01/PROMO LUX - V2 - MIGRAÇÃO SUPABASE/PROJETO.md` | 4.004 | lido integralmente |
| `Adm01/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/PROJETO.md` | 1.501 | lido: propósito e estado — planos de integração com fornecedores (dossiê Promo_Supply_V2) |
| `Adm01/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/docs/PLANO_INTEGRACAO_XBZ_PROMO_SUPPLY_V2 (6557ac).md` | 39.280 | lido por estrutura — planos de integração com fornecedores (dossiê Promo_Supply_V2) |
| `Adm01/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/docs/PLANO_INTEGRACAO_XBZ_PROMO_SUPPLY_V2.md` | 39.280 | lido por estrutura — planos de integração com fornecedores (dossiê Promo_Supply_V2) |
| `Adm01/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/docs/XBZ_API_NOVIDADES_E_MELHORIAS_2026-11.md` | 25.295 | lido por estrutura — planos de integração com fornecedores (dossiê Promo_Supply_V2) |
| `Adm01/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/docs/claude-ANALISE_DEFINITIVA_API_XBZ_v6.md` | 31.412 | lido por estrutura — planos de integração com fornecedores (dossiê Promo_Supply_V2) |
| `Adm01/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/docs/claude-PLANO_INTEGRACAO_XBZ_PROMO_SUPPLY_V2.md` | 39.280 | lido por estrutura — planos de integração com fornecedores (dossiê Promo_Supply_V2) |
| `Adm01/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/docs/claude-PLANO_PROMO_SUPPLY_SO_COMPRAS_CATALOGO_NO_PROMO_GIFTS.md` | 40.445 | lido: §0. §1.1. §3 (decisões D-1..D-6) e estrutura — coerente com plano-D34 |
| `Adm01/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/docs/claude-PLANO_PROMO_SUPPLY_SO_COMPRAS_SPOT_STRICKER.md` | 49.525 | lido por estrutura — planos de integração com fornecedores (dossiê Promo_Supply_V2) |
| `Adm01/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/docs/claude-PLANO_ZAPP_GATEWAY_MENSAGENS_SMS_102_ETAPAS.md` | 37.550 | lido por estrutura — planos de integração com fornecedores (dossiê Promo_Supply_V2) |
| `Adm01/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/docs/claude-XBZ_API_NOVIDADES_E_MELHORIAS_2026-11.md` | 25.295 | lido por estrutura — planos de integração com fornecedores (dossiê Promo_Supply_V2) |
| `Adm01/PROMPTS - CLAUDE/PROJETO.md` | 5.419 | lido integralmente |
| `Adm01/PROMPTS - CLAUDE/docs/PROMPT_AUDITORIA_UX_100_ETAPAS.md` | 24.306 | lido por estrutura — prompt de auditoria de UX |
| `Adm01/Painel de Compras/PROJETO.md` | 2.936 | lido pela V5 (V5-ACERVO §4); não relido |
| `Adm01/RASPAGEM - PRODUTOS - INTERNET/PROJETO.md` | 199 | lido integralmente |
| `Adm01/RESOLUÇÃO - ABACAXIS - [nome omitido]/PROJETO.md` | 203 | lido pela V5 (V5-ACERVO §4); não relido |
| `Adm01/SALESPRO - UNIFICAÇÃO/PROJETO.md` | 421 | lido integralmente |
| `Adm01/SALESPRO - UNIFICAÇÃO/docs/PROMPT_CONTINUACAO_PROMO_UNIFIED.md` | 14.963 | lido: linhas 1–60 e 132–160 (contexto. feito. regras. arquitetura); restante é lista de tabelas/DDL · **contém segredo (não copiado)** |
| `Adm01/SALESPRO - UNIFICAÇÃO/docs/PROMPT_LAYOUT_UNIFICADO.md` | 21.248 | lido por estrutura — prompt de layout de front-end · **contém segredo (não copiado)** |
| `Adm01/SINGU/PROJETO.md` | 297 | lido pela V5 (V5-ACERVO §4); não relido |
| `Adm01/SINGU/docs/ARQUITETURA_RODIZIO_SINGU_V2.md` | 19.596 | lido pela V5 (V5-ACERVO §4); não relido |
| `Adm01/SISTEMA - GESTÃO DE TAREFAS - ANALISE/PROJETO.md` | 3.976 | lido pela V5 (V5-ACERVO §4); não relido |
| `Adm01/SKILLS - CLAUDE CODE - GITHUB/PROJETO.md` | 3.407 | lido: propósito e estado — engenharia/infra |
| `Adm01/SUPABASE - FAST GRAVAÇÕES - V2 - SUPABASE - MCP/PROJETO.md` | 3.314 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/SUPABASE - FATOR X - V2 - SUPABASE - MCP/PROJETO.md` | 3.965 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio · **contém segredo (não copiado)** |
| `Adm01/SUPABASE - TASK GIFTS - V2 - SUPABASE - MCP/PROJETO.md` | 3.958 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio |
| `Adm01/SUPABASE - TASK GIFTS - V2 - SUPABASE - MCP/docs/MCP-ENTREGA-eidsaqymo.md` | 6.156 | lido por estrutura — servidor MCP/infra técnica. sem regra de negócio · **contém segredo (não copiado)** |
| `Adm01/SUPABASE - VISÃO - V2 - MCP/PROJETO.md` | 4.280 | lido: propósito e estado — servidor MCP/infra técnica. sem regra de negócio · **contém segredo (não copiado)** |
| `Adm01/TOTAL EXPRESS - API/PROJETO.md` | 5.566 | lido integralmente |
| `Adm01/TOTAL EXPRESS - API/docs/ANALISE_TOTAL_EXPRESS (a431a2).md` | 2.116 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/ANALISE_TOTAL_EXPRESS.md` | 2.116 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/MANUAL_TOTAL_EXPRESS_MCP (13daf5).md` | 37.878 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/MANUAL_TOTAL_EXPRESS_MCP.html` | 25.208 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/MANUAL_TOTAL_EXPRESS_MCP.md` | 23.427 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/MAPA_COMPLETO_ENDPOINTS (754812).md` | 5.484 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/MAPA_COMPLETO_ENDPOINTS.md` | 5.484 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/requirements (44439c).txt` | 41 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/requirements (8c5d41).txt` | 41 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/requirements.txt` | 41 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/server (3903ca).py` | 25.503 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/server (526d36).py` | 61.949 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/server (7e72b0).py` | 63.898 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/server (9bde3b).py` | 25.194 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/server (b7465c).py` | 50.265 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/server (b7ba3e).py` | 58.906 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/server (fb2e71).py` | 56.405 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/TOTAL EXPRESS - API/docs/server.py` | 25.194 | lido por estrutura — MCP de transportadora. técnico |
| `Adm01/VISÃO - V2 - MIGRAÇÃO SUPABASE/PROJETO.md` | 6.011 | lido: propósito e estado — técnico |
| `Adm01/VPS - PROMO GIFTS/PROJETO.md` | 4.976 | lido: propósito e estado — infraestrutura da VPS |
| `Adm01/VPS - PROMO GIFTS/docs/AUDIT_FRONTEND_DATABASE.md` | 31.108 | lido por estrutura — infraestrutura da VPS |
| `Adm01/VPS - PROMO GIFTS/docs/LOVABLE-SUPABASE-ACCESS-PLAYBOOK-v2 (78bd08).md` | 30.180 | lido por estrutura — infraestrutura da VPS · **contém segredo (não copiado)** |
| `Adm01/VPS - PROMO GIFTS/docs/LOVABLE-SUPABASE-ACCESS-PLAYBOOK-v2.md` | 30.180 | lido por estrutura — infraestrutura da VPS · **contém segredo (não copiado)** |
| `Adm01/VPS - PROTEÇÃO/PROJETO.md` | 5.507 | lido: propósito e estado — infraestrutura da VPS |
| `Adm01/VPS - VARREDURA VÍRUS/PROJETO.md` | 5.778 | lido: propósito e estado — infraestrutura da VPS |
| `Adm01/VPS - ZAPP WEB/PROJETO.md` | 8.112 | lido: propósito e estado — infraestrutura da VPS |
| `Adm01/VPS - ZAPP WEB/docs/AUDITORIA_ZAPP_WEB_FRONT_x_DB.md` | 9.224 | lido por estrutura — infraestrutura da VPS |
| `Adm01/VPS - ZAPP WEB/docs/MIGRATION_ZAPP_COMPLETA.sql` | 83.529 | lido por estrutura — infraestrutura da VPS |
| `Adm01/VPS - ZAPP WEB/docs/SCORECARD_FINAL_ABSOLUTO_ZAPP (08f294).md` | 3.231 | lido por estrutura — infraestrutura da VPS |
| `Adm01/VPS - ZAPP WEB/docs/SCORECARD_FINAL_ABSOLUTO_ZAPP.md` | 3.231 | lido por estrutura — infraestrutura da VPS |
| `Adm01/VPS - ZAPP WEB/docs/SCORECARD_FINAL_ZAPP_WEB.md` | 2.593 | lido por estrutura — infraestrutura da VPS |
| `Adm01/VPS - ZAPP WEB/docs/SCORECARD_FINAL_ZAPP_WEB_v2.md` | 3.559 | lido por estrutura — infraestrutura da VPS |
| `Adm01/VPS - ZAPP WEB/docs/SCORECARD_ZAPP_WEB_FINAL.md` | 2.376 | lido por estrutura — infraestrutura da VPS |
| `Adm01/WHATSAPP - BACK UP/PROJETO.md` | 187 | lido integralmente |
| `Adm01/ZAPP WEB - V2 - REFATORAR/PROJETO.md` | 5.892 | lido: propósito e estado — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/ZAPP WEB V2 - CORREÇÕES/PROJETO.md` | 8.140 | lido: propósito e estado — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/ZAPP WEB V2 - INSTALAÇÃO/PROJETO.md` | 11.626 | lido: propósito e estado — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/ZAPP WEB V2 - INSTALAÇÃO/docs/HANDOFF_CORRECOES_PENDENTES_2026-08-27.md` | 19.398 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/ZAPP WEB V2 - INSTALAÇÃO/docs/HANDOFF_ZAPP_WEB_V2_2026-08-28.md` | 20.915 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/ZAPP WEB V2 - INSTALAÇÃO/docs/PLANO_CHAT_EMAIL_50_ETAPAS_v2.md` | 35.739 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/ZAPP WEB V2 - INSTALAÇÃO/docs/PLANO_CORRECOES_ZAPP_WEB_V2_2026-08-28.md` | 38.158 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/ZAPP WEB V2 - INSTALAÇÃO/docs/PLANO_CORRECOES_ZAPP_WEB_V2_50_ETAPAS.md` | 45.295 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico · **contém segredo (não copiado)** |
| `Adm01/ZAPP WEB V2 - REDESIGN/PROJETO.md` | 1.571 | lido integralmente |
| `Adm01/ZAPP WEB V2 - REDESIGN/docs/ADR-007-MULTIPLIX.md` | 7.894 | lido integralmente |
| `Adm01/ZAPP WEB V2 - REDESIGN/docs/HANDOFF_TALKX_SESSAO03.md` | 20.952 | lido por estrutura + busca de decisões — plano técnico do Zapp |
| `Adm01/ZAPP WEB V2 - REDESIGN/docs/PLANO_IMPLEMENTACAO_TALKX_100.md` | 124.727 | lido por estrutura + busca de decisões — plano técnico do Zapp |
| `Adm01/ZAPP WEB V2 - REDESIGN/docs/PLANO_MULTIPLIX_200_ETAPAS.md` | 45.209 | lido por estrutura + busca de decisões — plano técnico do Zapp |
| `Adm01/ZAPP WEB V2 - REDESIGN/docs/areas-mapa-localizacao-whatsapp.md` | 5.017 | lido integralmente (decisão de 25/09 sobre localização em tempo real) |
| `Adm01/ZAPP WEB V2 - REDESIGN/docs/claude-ADR-007-MULTIPLIX.md` | 7.894 | duplicata idêntica de ADR-007-MULTIPLIX.md (mesmo tamanho) — lida por ela |
| `Adm01/ZAPP WEB V2 - REDESIGN/docs/claude-PLANO_BANCO_UNICO_SINGU_200_ETAPAS.md` | 36.150 | lido: §1–§5. §8–§9. Fase 3 (49–92). Fases 8–9 e §7 integrais; Fases 0–2 e 4–7 por título (técnicas) |
| `Adm01/ZAPP WEB V2 - REDESIGN/docs/claude-PLANO_BUSCA_SEARCHBOX_50_ETAPAS.md` | 3.694 | lido por estrutura + busca de decisões — plano técnico do Zapp |
| `Adm01/ZAPP WEB V2 - REDESIGN/docs/claude-PLANO_CHAT_PATTERN_50_ETAPAS.md` | 15.537 | lido por estrutura + busca de decisões — plano técnico do Zapp |
| `Adm01/ZAPP WEB V2 - REDESIGN/docs/claude-PLANO_DASHBOARD_50_ETAPAS.md` | 76.649 | lido por estrutura + linhas de [DECISÃO] (E03. E05. E34. E41) — painel do Zapp |
| `Adm01/ZAPP WEB V2 - REDESIGN/docs/claude-PLANO_MULTIPLIX_200_ETAPAS.md` | 45.209 | lido por estrutura + busca de decisões — plano técnico do Zapp |
| `Adm01/ZAPP WEB V2 - REDESIGN/docs/claude-PLANO_PARIDADE_TIPOGRAFICA_ZAPP_PROMO.md` | 4.568 | lido por estrutura + busca de decisões — plano técnico do Zapp |
| `Adm01/ZAPP WEB V3 - CORREÇÕES/PROJETO.md` | 14.346 | lido: propósito e estado — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/ZAPP WEB V3 - CORREÇÕES/docs/DATABASE_SCHEMA_RULES.md` | 30.645 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/ZAPP WEB V3 - CORREÇÕES/docs/PLANO-CORRECOES-ZAPP-100-ETAPAS.md` | 27.261 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/ZAPP WEB V3 - CORREÇÕES/docs/PLANO_CORRECOES_CI_CD.md` | 14.548 | lido por estrutura — engenharia do Zapp (instalação/correções/deploy). técnico |
| `Adm01/sem-nome (019fb3fa)/PROJETO.md` | 169 | lido integralmente — vazio |
| `Adm01/sem-nome (01a06706)/PROJETO.md` | 169 | lido integralmente — vazio |
| `Adm01/sem-nome (01a06775)/PROJETO.md` | 169 | lido integralmente — vazio |
| `Adm01/sem-nome (01a0678a)/PROJETO.md` | 169 | lido integralmente — vazio |
| `Adm01/sem-nome (01a067b2)/PROJETO.md` | 169 | lido integralmente — vazio |
| `Adm01/sem-nome (01a0682b)/PROJETO.md` | 169 | lido integralmente — vazio |
| `Adm01/sem-nome (01a068f2)/PROJETO.md` | 169 | lido integralmente — vazio |
| `Adm01/sem-nome (01a06cb8)/PROJETO.md` | 169 | lido integralmente — vazio |
| `Adm01/sem-nome (01a086fb)/PROJETO.md` | 169 | lido integralmente — vazio |
| `Adm01/sem-nome (01a08798)/PROJETO.md` | 169 | lido integralmente — vazio |
| `Adm01/sem-nome/PROJETO.md` | 169 | lido integralmente — vazio |
| `Aquarella/PROMO GIFTS V4 - PROJETO CLAUDE CODE/PROJETO.md` | 209 | lido integralmente — conta auxiliar com projetos da Promo (não é outra empresa) |
| `Aquarella/PROMPT/PROJETO.md` | 298 | lido integralmente — conta auxiliar com projetos da Promo (não é outra empresa) |
| `Aquarella/PROMPT/docs/prompt-auditoria-github-v2.md` | 41.697 | lido por estrutura — ferramenta de engenharia (prompt de auditoria GitHub / scripts ai-context-sync e supabase-snapshot); código |
| `Aquarella/SCRIPTS - AUTÔNOMOS - REPOSITÓRIO/PROJETO.md` | 1.053 | lido integralmente — conta auxiliar com projetos da Promo (não é outra empresa) |
| `Aquarella/SCRIPTS - AUTÔNOMOS - REPOSITÓRIO/docs/ai-context-sync-README.md` | 8.396 | lido por estrutura — ferramenta de engenharia (prompt de auditoria GitHub / scripts ai-context-sync e supabase-snapshot); código |
| `Aquarella/SCRIPTS - AUTÔNOMOS - REPOSITÓRIO/docs/ai-context-sync-ai-context-sync.yml` | 5.175 | lido por estrutura — ferramenta de engenharia (prompt de auditoria GitHub / scripts ai-context-sync e supabase-snapshot); código |
| `Aquarella/SCRIPTS - AUTÔNOMOS - REPOSITÓRIO/docs/ai-context-sync-generate.py` | 148.001 | lido por estrutura — ferramenta de engenharia (prompt de auditoria GitHub / scripts ai-context-sync e supabase-snapshot); código |
| `Aquarella/SCRIPTS - AUTÔNOMOS - REPOSITÓRIO/docs/ai-context-sync-indice.py` | 10.252 | lido por estrutura — ferramenta de engenharia (prompt de auditoria GitHub / scripts ai-context-sync e supabase-snapshot); código |
| `Aquarella/SCRIPTS - AUTÔNOMOS - REPOSITÓRIO/docs/ai-context-sync-publish.sh` | 5.766 | lido por estrutura — ferramenta de engenharia (prompt de auditoria GitHub / scripts ai-context-sync e supabase-snapshot); código |
| `Aquarella/SCRIPTS - AUTÔNOMOS - REPOSITÓRIO/docs/supabase-snapshot-README.md` | 8.876 | lido por estrutura — ferramenta de engenharia (prompt de auditoria GitHub / scripts ai-context-sync e supabase-snapshot); código |
| `Aquarella/SCRIPTS - AUTÔNOMOS - REPOSITÓRIO/docs/supabase-snapshot-snapshot.py` | 96.428 | lido por estrutura — ferramenta de engenharia (prompt de auditoria GitHub / scripts ai-context-sync e supabase-snapshot); código |
| `Aquarella/SCRIPTS - AUTÔNOMOS - REPOSITÓRIO/docs/supabase-snapshot-supabase-snapshot.yml` | 7.615 | lido por estrutura — ferramenta de engenharia (prompt de auditoria GitHub / scripts ai-context-sync e supabase-snapshot); código |
| `Aquarella/SINGU - COOPERATIVAS DE CRÉDITO - LISTAGEM/PROJETO.md` | 217 | lido integralmente — conta auxiliar com projetos da Promo (não é outra empresa) |
| `Joaquim995/ACERTO TRABALHISTA - [nome omitido]/PROJETO.md` | 1.085 | excluído — acerto trabalhista individual (dado pessoal/jurídico) |
| `Joaquim995/ACERTO TRABALHISTA - [nome omitido]/docs/[nome de arquivo omitido]` | 2.875 | excluído — acerto trabalhista individual (dado pessoal/jurídico) |
| `Joaquim995/ACERTO TRABALHISTA - [nome omitido]/docs/[nome de arquivo omitido]` | 6.533 | excluído — acerto trabalhista individual (dado pessoal/jurídico) |
| `Joaquim995/ACERTO TRABALHISTA - [nome omitido]/docs/[nome de arquivo omitido]` | 4.207 | excluído — acerto trabalhista individual (dado pessoal/jurídico) |
| `Joaquim995/ACERTO TRABALHISTA - [nome omitido]/docs/[nome de arquivo omitido]` | 1.665 | excluído — acerto trabalhista individual (dado pessoal/jurídico) |
| `Joaquim995/ACERTO TRABALHISTA - [nome omitido]/docs/[nome de arquivo omitido]` | 2.844 | excluído — acerto trabalhista individual (dado pessoal/jurídico) |
| `Joaquim995/ACERTO TRABALHISTA - [nome omitido]/docs/[nome de arquivo omitido]` | 2.141 | excluído — acerto trabalhista individual (dado pessoal/jurídico) |
| `Joaquim995/ACERTO TRABALHISTA - [nome omitido]/docs/[nome de arquivo omitido]` | 2.344 | excluído — acerto trabalhista individual (dado pessoal/jurídico) |
| `Joaquim995/CONTRATO PJ/PROJETO.md` | 185 | lido integralmente — trata da Promo (prompt de PRs do Zapp) ou vazio |
| `Joaquim995/PROMPTS/PROJETO.md` | 563 | lido integralmente — trata da Promo (prompt de PRs do Zapp) ou vazio |
| `Joaquim995/PROMPTS/docs/claude-goal-analise-prs-abertas-zapp.txt` | 3.568 | lido por estrutura — prompt de análise de PRs do Zapp (engenharia) |
| `Joaquim995/PROMPTS/docs/claude-prompt-analise-prs-abertas-zapp.md` | 18.529 | lido por estrutura — prompt de análise de PRs do Zapp (engenharia) |
| `Joaquim995/PROMPTS/docs/prompt-analise-prs-abertas-zapp.md` | 18.529 | lido por estrutura — prompt de análise de PRs do Zapp (engenharia) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/PROJETO.md` | 3.051 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 62.422 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 14.038 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 26.153 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 7.155 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 5.391 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 61.555 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 79.448 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 84.244 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 39.150 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 45.627 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 58.503 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 8.158 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 67.050 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 5.341 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 62.422 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 20.595 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 15.684 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 36.309 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 9.617 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 49.453 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 63.557 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 9.361 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 8.158 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/RESOLUÇÃO - ABACAXIS/docs/[nome de arquivo omitido]` | 20.595 | excluído — caso trabalhista/criminal com dados pessoais (a V5 já tirou só a lição de processo do registro de decisões) |
| `Joaquim995/WHATICKET/PROJETO.md` | 183 | lido integralmente — trata da Promo (prompt de PRs do Zapp) ou vazio |
| `Ti02/Auditoria de Bancos/PROJETO.md` | 187 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti02/Bitrix24/PROJETO.md` | 176 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti02/Fechamento Artes (01a06710)/PROJETO.md` | 184 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti02/Fechamento Artes/PROJETO.md` | 184 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti02/N8N AtomicaBR/PROJETO.md` | 181 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti02/Painel Compras/PROJETO.md` | 182 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti02/Painel Logistico/PROJETO.md` | 185 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti02/Painel de Cotação/PROJETO.md` | 187 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti02/Painel de Vendas 2.0/PROJETO.md` | 188 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti02/Portainer/PROJETO.md` | 177 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti02/Promo Financeiro/PROJETO.md` | 184 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti02/Prospecção Contatos/PROJETO.md` | 189 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti02/Singu Banco de Dados (Empresas e Clientes)/PROJETO.md` | 210 | lido integralmente — vazio (só metadados. 0 documentos) |
| `Ti10/PROMPT/PROJETO.md` | 1.143 | lido integralmente — índice |
| `Ti10/PROMPT/docs/instrucoes-claude-code-auditoria-supabase (c99daf).md` | 24.275 | lido por estrutura — prompt de engenharia (merge de PRs/auditoria Supabase); seções "Específico" lidas; sem regra de negócio |
| `Ti10/PROMPT/docs/instrucoes-claude-code-auditoria-supabase.md` | 22.809 | lido por estrutura — prompt de engenharia (merge de PRs/auditoria Supabase); seções "Específico" lidas; sem regra de negócio |
| `Ti10/PROMPT/docs/merge-prs.md` | 8.040 | lido por estrutura — prompt de engenharia (merge de PRs/auditoria Supabase); seções "Específico" lidas; sem regra de negócio |
| `Ti10/PROMPT/docs/prompts-merge-prs-todas-verdes.md` | 8.040 | lido por estrutura — prompt de engenharia (merge de PRs/auditoria Supabase); seções "Específico" lidas; sem regra de negócio |
| `Ti10/PROMPT/docs/prompts-promo-gifts-v4-merge-prs.md` | 10.360 | lido por estrutura — prompt de engenharia (merge de PRs/auditoria Supabase); seções "Específico" lidas; sem regra de negócio |
| `Ti10/PROMPT/docs/prompts-zapp-web-v2-auditoria-supabase.md` | 33.669 | lido por estrutura — prompt de engenharia (merge de PRs/auditoria Supabase); seções "Específico" lidas; sem regra de negócio |
| `Ti10/PROMPT/docs/prompts-zapp-web-v2-merge-prs.md` | 11.522 | lido por estrutura — prompt de engenharia (merge de PRs/auditoria Supabase); seções "Específico" lidas; sem regra de negócio |
| `Ti10/PROMPT/docs/prompts-zapp-web-v2-resgate-local-github.md` | 16.771 | lido por estrutura — prompt de engenharia (merge de PRs/auditoria Supabase); seções "Específico" lidas; sem regra de negócio |

### Segredos encontrados (não copiados)

- segredo em `~/Acervo-IA/projetos-claude/Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_ANALISE_COMPLETA (231687).md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_ANALISE_COMPLETA (5c35e1).md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_ANALISE_COMPLETA (60ffbb).md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_ANALISE_COMPLETA.html`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_ANALISE_COMPLETA.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_UNIFICADO (5c284d).md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_UNIFICADO (b9b178).html`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_UNIFICADO.html`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_UNIFICADO.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/Auditoria de Bancos/PROJETO.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/CLAUDE CODE - AJUSTES LOVABLE/docs/LOVABLE-SUPABASE-ACCESS-PLAYBOOK.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/DEPLOY OFICIAL - PROMO GIFTS/PROJETO.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/LUX - SCRAPING/PROJETO.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/MCP - SUPABASE - LOVABLE CLOUD - PROMO_FINANCE_V2/PROJETO.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/MCP - SUPABASE-LOVABLE CLOUD - DEPARTAMENTO_PESSOAL_V3/PROJETO.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/MURILO - DEV JUNIOR/PROJETO.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/SALESPRO - UNIFICAÇÃO/docs/PROMPT_CONTINUACAO_PROMO_UNIFIED.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/SALESPRO - UNIFICAÇÃO/docs/PROMPT_LAYOUT_UNIFICADO.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/SUPABASE - FATOR X - V2 - SUPABASE - MCP/PROJETO.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/SUPABASE - TASK GIFTS - V2 - SUPABASE - MCP/docs/MCP-ENTREGA-eidsaqymo.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/SUPABASE - VISÃO - V2 - MCP/PROJETO.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/VPS - PROMO GIFTS/docs/LOVABLE-SUPABASE-ACCESS-PLAYBOOK-v2 (78bd08).md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/VPS - PROMO GIFTS/docs/LOVABLE-SUPABASE-ACCESS-PLAYBOOK-v2.md`
- segredo em `~/Acervo-IA/projetos-claude/Adm01/ZAPP WEB V2 - INSTALAÇÃO/docs/PLANO_CORRECOES_ZAPP_WEB_V2_50_ETAPAS.md`
- segredos em `~/Acervo-IA/projetos-claude/Adm01/ASAAS - N8N - BITRIX24/docs/` (5 arquivos de credenciais e tokens, não abertos; já registrados pela V5)
