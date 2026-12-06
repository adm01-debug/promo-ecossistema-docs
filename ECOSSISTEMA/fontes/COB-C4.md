# COB-C4: cobertura dos documentos de planejamento ainda não lidos

**Fatia C4.** Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS`, pastas de planejamento (`01 - Ideias e Requisitos`, `02 - Planos e Análises`, `03 - APIs e Integrações` e `Material 2026`). Sistemas: Promo Finance, Promo Champions, Promo Design, Singu, Zapp Web, Task Gifts, Brindes Sicoob, Promo Lux, Site Promo Brindes (Porto), Multiplixe e Fator X. Também entram os documentos de processo e regra de `Promo Champions\Comercial` e `Promo Finance\Financeiro`.

**Comparação.** Cada arquivo foi comparado com o manual atual: `~/projetos/_docs/ECOSSISTEMA` (manual principal, `sistemas/*.md`, `anexos/`, `capitulos/`).
- A comparação foi feita pelo nome do arquivo e, depois da leitura, pelo **conteúdo** (busca dos termos-chave).
- Data: 06/12/2026. Leitura somente; nada foi alterado no servidor nem nos repositórios.

**Material de trabalho** (cópias, textos convertidos, índice): `~/projetos/_tmp/claude/manual/validacao/srv/C4/`.
- `indice.tsv`: número da cópia → caminho.
- `txt/`: texto extraído de cada cópia.
- `notas.md`: rascunho dos achados.
- `quarentena-segredos/`: arquivos de credencial copiados por engano. Foram movidos para cá **sem abrir**. A limpeza fica a critério do coordenador: a regra do dono proíbe apagar.

---

## 1. Resumo

### 1.1 Contagem (500 arquivos na fatia + volume excluído)

| Situação | Qtde | Observação |
|---|---|---|
| **Lido na íntegra** | **122** | Inclui 3 PDFs lidos visualmente (BPMN e fluxogramas) |
| **Lido por estrutura** (sumário, cabeçalho e as seções relevantes) | **133** | Documentação técnica de API (Asaas, Bling, Lusha, LeadContact, PhantomBuster, Mapbox, Chrome MCP), material de terceiros (e-books, cursos, modelos Meetime/PipeRun/G4/HEFLO, Br Supply), versões PDF/HTML do mesmo texto, planilhas com dados de clientes ou financeiros (só cabeçalho) |
| **PDF só imagem** (desenho BPMN sem texto) | **13** | Porto, `Processos\...\BPMN\*.pdf`. O conteúdo está consolidado em `Portal_Promo_Doc_BPMN.pdf`, que o manual já cita. 1 de amostra lido visualmente (Emissão de NF) |
| **Duplicata** (mesmo conteúdo de outro arquivo já lido) | **110** | 77 são cópias dos 2 modelos do Fator X (planilhas "Especialista - …" vazias) |
| **Já citado no manual** (cobertura anterior, não relido) | **109** | — |
| **Excluído: segredo** (não aberto) | **6** | Ver 1.3 |
| **Vazio / sem texto** | **5** | — |
| **Não copiado** (PDF grande de terceiros, classificado pelo nome) | **3** | Gamificação e kit de mídia Bitrix |
| **Excluído em bloco** (fora da regra "só processo e regra") | **≈2.452** | Detalhe na seção 3.2 |

### 1.2 Os 5 achados principais

1. **O regulamento de carteira de 2025, escrito pelo dono, não está no manual** (C11).
   - Ele traz regras para: férias (substituto com margem ≥ 2,2×: os dois recebem; abaixo disso: meio a meio), falta e atestado (50/50), cliente que pede troca de vendedor, comprador que muda de empresa (quem perde recebe 3 empresas), lead de rede social fora do CRM e troca de clientes entre vendedores.
   - Ele **choca de nome** com a decisão do dono de 06/12. O corpo do manual (4.2, 4.3, P02, P03) ainda usa "carteira inativa" e "inativos", mas o dono aposentou "inativo" em favor de **ativo / ex-cliente / prospect (+IPC)** e trocou o limite de "20 inativas" pelas **20 protegidas** (S01).
2. **Promo Lux: nos documentos do servidor, todo o destino planejado é o Bitrix24, nunca o Singu** (L01). Isso inclui Lusha → Lead, lookalikes, sinais de contratação e PhantomBuster → n8n → Bitrix.
   - **No código, o envio Lux → Singu continua inexistente** (L05).
   - O que surgiu hoje é o sentido **contrário**: espelho somente leitura Singu → Lux de fornecedores e transportadoras (PR #459, 06/12 17:49).
   - O diagnóstico Apify de mar/2026 mostra **coleta real** de perfis completos de LinkedIn de funcionários do Sicoob e uma busca OSINT de nomes de usuário de pessoas (Sherlock). Isso contradiz a ficha do Lux ("Apify não configurado") e pede uma regra LGPD explícita em P01 (L02).
3. **A captação "de dentro de casa" não aparece no manual** (F01, C10, C09).
   - Fontes: conversas de WhatsApp (com áudio transcrito), agendas do celular, Gmail e Contatos (15 contas), Bling (3 contas), Polichat, Whaticket, guias FreeShop e Brindes Mais, XML das NFs recebidas.
   - Também faltam a ficha de cadastro de empresa com ~40 campos e as regras de campo do CNPJá: manter o "Nome" e o "Sobre" próprios, IE sem zeros, transportadora principal e secundárias com prazo, cores do logo, histórico de transporte e de carteira.
   - Essas fontes alimentam P01 e o Singu (Parte 2).
4. **Comercial: a fonte que falta para o "NÃO VERIFICADO" da 4.2 existe** (C01).
   - Diretriz 2026: "5 times de 2 closers + 1 SDR; 1 designer atende 2 times".
   - Também estão fora do manual: prêmios por venda acima de R$ 100 mil no dia e por ativação de **Cliente Gold** (C02), treinamento mensal no sábado de manhã (C04), glossário BDR/Gatekeeper (C05) e os critérios de ICP da Inteligência Comercial (C13).
   - A política de vendas tem 2 regras sem lugar no manual (C12): prazo menor que o padrão só com autorização; pedido só com estoque no fornecedor, e sem estoque o pedido é cancelado e comunicado.
5. **Financeiro: rotinas desenhadas pelo dono que faltam em P23, P40, P44 e 4.13/4.14.**
   - Vale do dia 15 com assistente "Maria" (F04).
   - Só Compras e Logística pedem pagamento, com 6 dados obrigatórios e "mini auditoria" (F05).
   - Holerite e comprovante enviados ao WhatsApp do colaborador (F06).
   - Na cobrança, confirmar com o cliente antes de cobrar (F08).
   - A conciliação 2024 dá a taxonomia real de custos para o plano de contas (F10).
   - O modelo de proposta de nov/2025 diz "válido 15 dias" e "pagamento após a entrega", contra RN-05 (7 dias) e RN-07 (50% de sinal): **divergência histórica** (C08).

### 1.3 Segredos (não copiar, não abrir)

**Arquivos inteiros de credencial**, movidos para `srv/C4/quarentena-segredos/` sem abrir:
- `segredo em Promo Finance\03 - APIs e Integrações\...\Asaas -Credenciais - SandBox - Api.txt`
- `segredo em Zapp Web\03 - APIs e Integrações\Evolution - Api\Credenciais - Evolution Api.txt`
- `segredo em Zapp Web\03 - APIs e Integrações\Login - Google Auth\client_secret_….json`
- `segredo em Zapp Web\03 - APIs e Integrações\MapBox - Api\MapBox - Credenciais - Api.txt`
- `segredo em Promo Lux\03 - APIs e Integrações\MapBox - Api\MapBox - Credenciais - Api.txt`
- `segredo em Promo Lux\03 - APIs e Integrações\Cloudflare - Api\Credenciais - API - Cloudflare - Workers.txt`

**Segredos dentro de documentos de estudo** (valores não reproduzidos):
- `segredo em Promo Lux\03 - APIs e Integrações\Lusha - Api\Turbo - 2026\MCP - Lusha - Oficial\LUSHA_MCP_SERVER_DESCOBERTA.md`, com chave de API e segredo de webhook. **A chave apareceu na saída de um comando durante a varredura: recomenda-se trocar a chave da Lusha.**
- O mesmo vale para `segredo em …\Lusha - Api\Turbo - 2026\LUSHA_API_ENCICLOPEDIA_DEFINITIVA.md` e para as versões `.html`/`.pdf` desses dois documentos.
- `segredo em Promo Lux\03 - APIs e Integrações\Chrome - MCP\Chrome_Browser_MCP_Documentacao_Tecnica_v2_1.md` (e `.html`/`.pdf`): 2 tokens Cloudflare.
- `segredo em …\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md` e `MAPBOX_DOCUMENTO_DEFINITIVO.md` (e versões), nas pastas do Zapp Web e do Promo Lux: token Mapbox.

---

## 2. Achados

Legenda de tipo: **LACUNA** (falta no manual) · **CONTRADIÇÃO** (o manual diz outra coisa) · **DIVERGÊNCIA HISTÓRICA** (documento antigo diverge de regra do dono ou DD mais nova; não é erro) · **MELHORIA**.

### 2.1 Promo Lux: pedido do coordenador (regra do dono de 06/12, "o Lux absorve redes sociais e fontes públicas e alimenta o Singu")

**Pastas no servidor.**
- Não existe `Promo Lux\01`. Existem `02 - Planos e Análises` (3 planilhas) e `03 - APIs e Integrações` (41 arquivos, em 9 subpastas).
- `grep -i singu` em todos os textos convertidos das pastas do Lux: **0 ocorrências**.

**Quais fontes** (servidor + código):

| Fonte | O que traz | Onde está | Situação |
|---|---|---|---|
| Receita / CNPJá | Razão social, fantasia, CNPJ, IE, CNAE, capital social, data de abertura, QSA, endereço | código `cnpj-enrich`, `cnpj-enrich-worker` | [CONSTRUÍDO] |
| Google Maps | Empresa, endereço, telefone, site, nota | `gmaps-proxy/index.ts:422`; `gmaps-places-search` (flag `use_places_api_new`) | [CONSTRUÍDO] |
| Sites das empresas | Texto do site → dados extraídos por IA; tecnologias do site (ex.: Pixel do Facebook) | `web-scrape-worker/index.ts:363`; `web-scrape-extract`; `technographics-detect` | [CONSTRUÍDO] |
| Instagram | Perfil, posts, hashtag; **e-mail e telefone públicos do perfil ou da bio** | `_shared/hiker-client.ts:124,157,170,403-405`; grava em `instagram-worker/index.ts:100` | [PARCIAL] (fila vazia) |
| LinkedIn (via Lusha, Apollo, LeadContact) | Decisor: nome, cargo, departamento, senioridade, URL do LinkedIn; e-mail e telefone revelados | `oracle-search-decisors/index.ts:83`, `oracle-enrich-contact` | [PARCIAL] (12 contatos) |
| Apify (LinkedIn, Instagram, OSINT) | Perfis completos de funcionários, seguidos de perfis de cooperativas, presença de pessoas em 300+ redes | servidor `Apify - Api\diagnostico_apify_06032026.md` | Uso real em mar/2026, **conta bloqueada por gasto** (L02) |
| PhantomBuster | LinkedIn Search Export, Instagram Follower Collector (1 agente ativo "LinkedIn Search - Sicoob") | servidor `Phantombuster - Api\PHANTOMBUSTER_UNIFICADO.md` §3.1, §4 | Estudo + conta free |
| Facebook | **Fornecedores**: amigos e páginas curtidas → "Cadastrar Empresas – Bitrix24 – Fornecedores" | servidor `02\01 - Automação - Raspagem - Fornecedores - Facebook.xlsx` | [PLANEJADO] (L03) |
| Sites de fornecedores | **Produtos**: fotos, códigos, nomes, categorias | servidor `02\20 - Automação - Raspagem - Produtos - Site - Fornecedores.xlsx` | [PLANEJADO] (L03) |

**Como chegam ao Singu hoje.** Não chegam.
- A única saída do Lux é `oracle-push-bitrix/index.ts:80` (status `sent_to_bitrix` / `bitrix_duplicate`), mais `hubspot-sync`.
- O "Lux" do Singu (`Singu_V2/supabase/functions/lux-trigger/index.ts:124`, `lux-webhook/index.ts:75,91,119-130`) é um fluxo n8n homônimo. Ele grava `lux_intelligence` e até 50 contatos de stakeholders, e o manual já registra isso.
- **Novo em 06/12 (PR #459, `58281c1b0`):** o Lux passou a **ler** um espelho somente leitura de fornecedores e transportadoras **do Singu** (`src/hooks/useEspelhoEntidades.ts:10`, `src/components/lux/EspelhoView.tsx:122`). É Singu → Lux. Se a rotina de sincronização já roda: **NÃO VERIFICADO** (a tela diz "Quando a rotina de sincronização rodar…", `EspelhoView.tsx:254`).

**5 marcas no código** (repo `~/projetos/Promo_Lux_V2`, `origin/main` = `58281c1b0`):
1. Rede social: `supabase/functions/_shared/hiker-client.ts:403-405`. Tira o e-mail e o telefone públicos do perfil do Instagram, ou os extrai da bio.
2. Gravação da coleta: `supabase/functions/instagram-worker/index.ts:100`, `insert` em `instagram_scrape_results`.
3. Empresa no Lux: `supabase/functions/_shared/companies-upsert.ts:53,71-72`, upsert em `companies` (tabela do Lux, não do Singu).
4. Decisores do LinkedIn: `supabase/functions/oracle-search-decisors/index.ts:83` (Lusha + Apollo; dedupe por `linkedin_public_id`).
5. Saída: `supabase/functions/oracle-push-bitrix/index.ts:80`, o único envio para fora. `grep -ril singu supabase src` só acha o espelho de leitura (#459), "singular" em `orgErrorHandler.ts` e um teste.

| ID | Tipo | Onde vai no manual | O que o documento diz (caminho) | Texto pronto |
|---|---|---|---|---|
| **L01** | DIVERGÊNCIA HISTÓRICA | Parte 6, ficha Lux §6.1 "Saída"; Parte 10 (novo DD) | `Promo Lux\03 - APIs e Integrações\Lusha - Api\Turbo - 2026\LUSHA_API_ENCICLOPEDIA_DEFINITIVA.md` §"Mapeamento Campos Lusha → Bitrix24" e fluxos 1–6: Prospecting → **Lead no Bitrix24**; Lookalikes ("top clientes como seeds") → lista de prospects no Bitrix; Signals (`surgeInHiring`) → oportunidade no Bitrix; créditos monitorados por cron n8n. `Phantombuster - Api\PHANTOMBUSTER_UNIFICADO.md` §9.1 "Fluxo N8N ↔ PhantomBuster ↔ Bitrix24". `02\01 - …Facebook.xlsx`: "Cadastrar Empresas – Bitrix24 – Entidade – Fornecedores" | "**Divergência histórica (mar/2026).** Os estudos de APIs do Lux no servidor (Lusha, PhantomBuster, raspagem de fornecedores) mandavam tudo para o Bitrix24. Pela regra do dono de 06/12/2026, **o Lux absorve redes sociais e fontes públicas e alimenta o Singu**. Onde o estudo diz 'Bitrix24', leia 'Singu' (empresa e contatos) e 'Gifts' (produto de fornecedor). Três ideias do estudo entram como funções do Lux que alimentam o Singu, **[PLANEJADO]**: (1) **empresas parecidas** com os melhores clientes (lookalikes); (2) **sinais de compra**, como uma empresa contratando muito; (3) **monitor de créditos** das APIs pagas." |
| **L02** | CONTRADIÇÃO + LACUNA (LGPD) | P01 (texto LGPD); ficha Lux §6.1 linha Instagram/Apify | `Promo Lux\03 - APIs e Integrações\Apify - Api\diagnostico_apify_06032026.md`. Conta **usada**: 179 execuções em 3 dias, US$ 30,96 contra limite de US$ 29, bloqueada em 06/03/2026. Alvos: (a) funcionários do Sicoob no LinkedIn por departamento, modo "Full" (nome, cargo, localização, experiências, **formação, habilidades, recomendações, foto**), dataset com 13.738 perfis potenciais; (b) **Sherlock OSINT**: presença de 39 nomes de usuário **de pessoas** em 300+ plataformas; (c) seguidos de @sicoob e unidades e de concorrentes (Sicredi, Uniprime, Credisis, Ailos, Cresol, Unicred) | Ficha Lux, linha Apify: trocar "Apify não configurado" por: "**Apify: conta usada em mar/2026 fora do Lux** (179 execuções; bloqueada por limite de gasto em 06/03/2026). No código do Lux, o Apify segue sem chave." P01, acrescentar à regra LGPD: "**O Lux só guarda dado profissional público do contato:** nome, cargo, departamento, empresa, URL do LinkedIn, e-mail e telefone **corporativos**. **Não guardar** foto, formação, habilidades, recomendações, contas pessoais nem resultado de busca de pessoa em outras redes (OSINT). A coleta em massa de funcionários de um cliente só com finalidade definida (vender ao cliente) e com descarte do que não for usado." |
| **L03** | LACUNA | Ficha Lux §2 (fronteiras); Parte 2 (fornecedor = Singu, produto = Gifts) | `Promo Lux\02 - Planos e Análises\01 - Automação - Raspagem - Fornecedores - Facebook.xlsx` (amigos, páginas curtidas, "amigos de terceiros, criar processo de análise e filtro"); `04 - … Google Maps.xlsx` (cópia idêntica do 01); `20 - Automação - Raspagem - Produtos - Site - Fornecedores.xlsx` (fotos, códigos, nomes, categorias) | Ficha Lux, fronteiras: "O plano antigo do servidor também previa o Lux **achando fornecedores** (Facebook, Google Maps) e **raspando produtos** nos sites deles. Pela Parte 2: fornecedor encontrado vai ao **Singu** como empresa com papel 'fornecedor' (subtipo a definir), e produto vai ao **Gifts**, que é o dono do catálogo. O Lux só descobre; não guarda cadastro. **[PLANEJADO]**, sem código." |
| **L04** | MELHORIA | P01 "O que acontece"; Parte 2.1 (linha Empresa/Contato, coluna "quem alimenta") | Soma de L01–L03 + `Promo Champions\Comercial\Departamento de Inteligência Comercial.docx` ("Instagram das Empresas, LinkedIn das Empresas, sistemas de captação de leads como Meetz") + `Comercial\Feiras e Eventos - Captação de Clientes.xlsx` + `Comercial\MEIOS DE PROSPECÇÃO.docx` (receitaws, empresasdobrasil) | P01, substituir a lista de fontes por: "O Lux varre **fontes públicas**: Receita (CNPJá); Google Maps; sites das empresas (texto e tecnologias usadas); **Instagram** (perfil, e-mail e telefone públicos); **LinkedIn** (decisores via Lusha, Apollo e LeadContact); listas de feiras e eventos. Para cada empresa leva ao Singu: razão social, fantasia, CNPJ, IE, CNAE, capital social, data de abertura, sócios (QSA), endereço, telefone, e-mail, site, LinkedIn, Instagram, Facebook e nota IPC. Para cada contato: nome, cargo, departamento, LinkedIn, e-mail e telefone corporativos." Parte 2.1, linha Empresa: "**Quem alimenta:** Lux (fontes públicas) e captação interna (P01-b, ver F01) → Singu (dono)." |
| **L05** | (confirmação) | P01 coluna HOJE; ficha Lux §6.1 "SAÍDA → SINGU" | Código, 5 marcas acima | Acrescentar à coluna HOJE de P01: "Em 06/12/2026 o Lux ganhou um espelho somente leitura de fornecedores e transportadoras **vindo do Singu** (`Promo_Lux_V2/src/hooks/useEspelhoEntidades.ts:10`, PR #459). É o sentido Singu → Lux. O envio **Lux → Singu** de empresa e contatos continua **[A CONSTRUIR]**." |
| **L06** | MELHORIA (risco) | Ficha Lux §8 (riscos); SI-11 | `LeadContact - Api\LeadContact_Modus_Operandi.md` cap. 3 ("A Voyager API: o segredo principal"); `PHANTOMBUSTER_UNIFICADO.md` §8.3 ("LinkedIn Voyager API interceptada"); `Renovar Cookies - Sistemas\MANUAL_SESSION_COOKIES.md` (renovação de cookie de sessão por navegador sem tela) | "LeadContact e PhantomBuster leem o LinkedIn pela **API interna do site**, com o cookie de uma conta logada. Risco: bloqueio da conta do LinkedIn e quebra sem aviso. Reforça SI-11: trocar por fonte com contrato (Lusha API, Apollo) antes de escalar." |

### 2.2 Comercial (Promo Champions + pasta `Comercial`)

| ID | Tipo | Onde vai no manual | O que o documento diz (caminho) | Texto pronto |
|---|---|---|---|---|
| **C01** | LACUNA (fecha um NÃO VERIFICADO) | 4.2 SDR (frase "Diretriz 2026 '5 times…' NÃO VERIFICADO") e 4.3 | `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Comercial - Closer\00 - Rotina - Comercial - Closer - 2026.xlsx`, L31–32: "CRIAR 05 TIMES DE 02 CLOSER E 01 SDR / 01 Design vai atender 02 Times ou seja 04 Vendedores" | "**Diretriz 2026 do dono:** 5 times, cada um com 2 closers e 1 SDR; cada designer atende 2 times (4 vendedores). Fonte: rotina do Closer 2026 no servidor." (tirar o NÃO VERIFICADO) |
| **C02** | LACUNA | 4.3 Metas; P44 (premiação) | `…\Comercial - Closer\00 - Metas - Time - Comercial - Closer.xlsx` | "**Prêmios extras (desenho do dono):** venda acima de R$ 100 mil num dia; 1º vendedor do mês; 1º vendedor do ano; **ativar um 'Cliente Gold'**, de uma lista de empresas-alvo de alto valor (ex.: indústria farmacêutica de grande porte). Meta de vocabulário: 2 palavras novas por dia. Cada tarefa vale pontos (ligação com o Task Gifts). Valores: **[A DEFINIR]** pelo dono." |
| **C03** | LACUNA | P02 (lead novo) e P05 | `…\00 - Pipeline - Comercial - Qualificação.xlsx` | "**Triagem do lead novo:** entra por FreeShop, Google, WhatsApp ou telefone. Antes de distribuir, conferir: (1) a empresa já está na carteira de alguém? (2) veio indicada por um cliente ativo? Se sim, vai para o vendedor desse cliente. Depois o closer se apresenta por telefone com o roteiro padrão de encantamento e levanta necessidade e prazo antes do orçamento." |
| **C04** | LACUNA | 4.2 Rotina SDR | `…\Comercial - SDR\Rotina - Comercial - SDR - 2026.xlsx` | "**Sequência do SDR** após achar o contato do comprador: e-mail com promoção → ligação → WhatsApp. Das 08:20 em diante, ligações com o CRM preenchido na hora. **1:1 semanal com o dono; treinamento mensal no sábado de manhã**; vídeo motivacional, mantra e gratidão diários." |
| **C05** | LACUNA | Glossário | `…\00 - Glossário - Vocabulário - Comercial.xlsx` | Glossário: "**BDR**: prospecta contas novas fora da base (outbound). **LDR**: levanta e qualifica listas (Inteligência de Dados). **Gatekeeper**: a pessoa que filtra o acesso ao decisor (recepção, secretária). **ICP** (no manual, 'IPC'): ticket médio alto, cultura de presentear, baixo risco de calote, compra recorrente." |
| **C06** | MELHORIA | P17 (formalização) | `…\02 - Pipeline - Comercial - Closer - Emissão Pedidos.xlsx` | "Ao emitir o pedido, enviar **cópia do pedido + arte aprovada** (2 arquivos) por e-mail e WhatsApp e **esperar a confirmação escrita** do cliente (segurança jurídica)." |
| **C08** | DIVERGÊNCIA HISTÓRICA | P11 (validade) e P16/RN-07 (sinal) | `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\…\proposta_layout_exato (1).html` (modelo de nov/2025) | "O modelo de proposta de nov/2025 dizia 'válido por **15 dias**' e 'pagamento **após a entrega** (à vista/boleto/Pix)'. Vale o decidido depois: **7 dias** (RN-05) e **50% de sinal para cliente novo** (RN-07/DD-28). O modelo novo já trazia 'valores para produtos já personalizados', 'todos passam por controle de qualidade', desconto por unidade e desconto global, e frete em linha própria: manter esses textos." |
| **C09** | LACUNA | Ficha Singu (campos); P01 | `Promo Champions\02 - …\Criar - Automação - Agrupar - Ítens - Pedido.xlsx` (e 3 cópias com outros nomes) | "**Regras dos campos que vêm do CNPJá:** o 'Nome da empresa' e o 'Sobre' são nossos e **a API não sobrescreve**; a IE perde os zeros à esquerda; criar campo Capital Social; CNAE com código + descrição; sócios (QSA) com nome + cargo." |
| **C10** | LACUNA | Ficha Singu (cadastro de empresa); Parte 2.1 | `Promo Champions\Comercial\Cadastro de Empresas (Clientes).xlsx` (40 campos com origem) | "**Ficha de empresa desenhada pelo dono (40 campos).** Dados da Receita/CNPJá e IBGE por automação. Nicho, segmento, tipo (cooperativa) e grupo econômico, ligando matriz, filiais e grupo. SDR responsável, com rodízio semestral. **Transportadora principal e secundárias, com prazo de transporte.** **Cor predominante e secundária do logo**, para sugerir produto. Contatos ligados à empresa, vários por cargo. **Históricos automáticos:** transporte (transportadora + prazo real), responsável da carteira (vendedor + período), prospecção e última prospecção (via telefonia), compras. 'Última atualização' com **quem** alterou. Situação no Singu: em parte **[CONSTRUÍDO]**; cores do logo, transportadoras com prazo e histórico de transporte **[A CONSTRUIR]** (ver Singu §8.1)." |
| **C11** | LACUNA + CONTRADIÇÃO de vocabulário | P02; 4.3; Parte 10 (novo DD); Glossário | `Promo Champions\Comercial\00 - Política Comercial - Gestão de Clientes\Regulamentação Carteira de Clientes - Time Comercial - 2025.docx`; `Regulamentação - Liberação de Clientes - Ativos e Inativos - Comercial.docx`; `Regras de Prospecção - Time Comercial.docx` | "**Regulamento de carteira (dono, 2025). Vale até nova decisão, ajustado ao vocabulário de 06/12.** (a) **Férias do titular:** o gestor escolhe o substituto, de preferência um vendedor novo. Venda com margem **≥ 2,2×** conta para os dois (comissão e meta; a empresa paga em dobro). Abaixo de 2,2×, a venda é dividida **meio a meio**. O cliente continua do titular. (b) **Falta ou atestado:** venda feita por outro vendedor é dividida 50/50 (comissão e meta). (c) **Cliente pede outro vendedor:** pedido formal por e-mail ao gestor; a troca é imediata, mesmo com cliente ativo. (d) **Comprador muda de empresa:** se a empresa nova já é cliente ativo de outro vendedor, não muda. Se não é, muda de vendedor, e quem perdeu recebe **3 empresas equivalentes** de quem ganhou. (e) **Lead de rede social:** conferir se é de outro vendedor e, se não for, cadastrar já. Negociação fora do CRM não protege: fica com quem fechou. (f) **Atender cliente de outro sem consentimento:** o cliente e a venda vão para o gestor de contas. (g) **Troca voluntária** de clientes entre vendedores ('figurinhas'). (h) **Prazos de prospecção:** lista Sicoob 12 meses; empresa ativada pelo vendedor 12 meses; captação interna 6 meses. (i) **Ativo** = comprou no ano; a partir de **jan/2027, 1 compra por semestre**. O regulamento lista temas ainda **sem regra**: fusão de empresas, grupo econômico, centrais/singulares/PAs, quem atende o telefone fica com o lead, reclamação e abandono." **DD novo (DD-40):** "Juntar o regulamento de 2025 com as decisões de 06/12. '**Inativo**' sai do vocabulário (ativo / ex-cliente / prospect + IPC). As '**20 inativas por vendedor**' viram as **20 protegidas**. A divisão 50/50 em férias e falta convive com plano-D39 ('a comissão não se divide' vale para disputa, não para cobertura de ausência): o dono confirma." Substituir "carteira inativa" e "inativos" em 4.2, 4.3, P02 e P03 por "ex-clientes e prospects (IPC)". |
| **C12** | LACUNA | P07/P17; 4.3 | `Promo Champions\Comercial\…\Regulamento Vendedores - Política de Vendas - .docx` | "**Política de vendas:** prazo menor que o padrão só com autorização dos coordenadores de Compras e Logística ou do diretor. Pedido só entra com **estoque no fornecedor**; pedido sem estoque é cancelado e o vendedor e o cliente são avisados." |
| **C13** | LACUNA | 4.1 Inteligência de Dados | `Promo Champions\Comercial\Departamento de Inteligência Comercial.docx` | 4.1, Missão: "**Critérios do cliente ideal (dono):** só B2B; capital social; tempo de fundação; nº de colaboradores; ramo; chance de compra recorrente; chance de ticket médio alto. **Fontes:** Instagram e LinkedIn das empresas e sistemas de captação (ex.: Meetz). Feiras e eventos por segmento (agro, tecnologia) são fonte de lista." |
| **C14** | LACUNA | 4.3 / Multiplixe (onboarding) | `Promo Champions\Comercial\Integração - Aulas.xlsx` | "**Integração do vendedor novo** (aula → responsável): Bitrix/CRM e agenda, Gmail, telefonia, ramais, rede e acessos (TI); Polichat e atendimento telefônico (atendimento); quem somos, o que fazemos, público-alvo, principais fornecedores, nicho a prospectar, conhecer cada colaborador (dono). Ao sair do Bitrix, as aulas vão para o Multiplixe (onboarding)." |
| **C15** | MELHORIA | 4.2 / P03 | `Promo Champions\Comercial\Tarefas - Joaquim - Prospecção.xlsx`; `Headlines - Títulos - Assunto.xlsx` | "Ordem de prospecção definida pelo dono: **1º Sicoob, 2º Sicredi…**, com roteiro, e-mail e assunto por grupo de cliente (ex.: '#BoraEncantar', 'Entendemos de Sicoob'). Ouvir as ligações para corrigir e treinar; playbook, matriz de objeções e vocabulário do time." |
| **C17** | MELHORIA | P13 (decisão do cliente) | `Promo Champions\Comercial\…\processo_comercial_orçamentos (1).pdf` (v1.0, 22/08/2025); `Promo Design\02\POPs_PROMO_BRINDES_Orcamentos_Artes (1).docx` (POP 001, etapa 13) | "**Três finais de orçamento:** aprovado; **declinado** (cliente confirmou que não segue, com motivo obrigatório: preço, prazo, atendimento, outro); **recusado** (sem resposta). Antes de emitir o pedido, validar o cadastro do cliente e atualizá-lo se estiver velho. Filosofia do POP: 'mande o máximo de opções'." |

Já cobertos e conferidos (sem achado novo):
- C07 (Visão 360°).
- CRM_ORCAMENTOS_BPMN_VISUAL (14 etapas).
- POPs de Artes (citados na ficha do Design).
- `00 - Pipeline - Artes - Criação` (V6 A-08).

### 2.3 Financeiro (Promo Finance + pasta `Financeiro`)

| ID | Tipo | Onde vai no manual | O que o documento diz (caminho) | Texto pronto |
|---|---|---|---|---|
| **F01** | LACUNA | P01 (nova linha "P01-b Captação interna"); Parte 2.1; ficha Singu | `Promo Finance\02 - Planos e Análises\000 - Tarefas - Washington\Automação - Banco de Dados\000 - Automação - Whatsapp - Raspagem - Washington.xlsx` | "**P01-b Captação interna (desenho do dono):** juntar empresas e contatos que a Promo já tem. Fontes: conversas de WhatsApp (áudio transcrito por IA); nomes salvos no celular e no WhatsApp; Gmail e Contatos (15 contas); Bling (3 contas: clientes, fornecedores, transportadoras); Polichat; Whaticket; guias FreeShop e Brindes Mais; XML das NFs recebidas. Deduplicar por empresa e apontar 'empresa já cadastrada', 'contato sem empresa' e 'mais de um nome no contato'. Destino: **Singu** (dono). **[PLANEJADO]**. LGPD: só dados profissionais (ver L02)." |
| **F02** | MELHORIA | Ficha Singu (CNPJá); P01 | `…\000 - Automação - Cnpjá - Caio.xlsx` | "Fluxo do CNPJá: filtro → consulta → deduplicar por nome, telefone e endereço → preencher fantasia, razão, CNPJ, IE, telefones, endereço de faturamento, UF, município, CEP, CNAE principal e secundários, capital social, data de abertura, QSA." |
| **F03** | LACUNA (segurança) | 4.14; Parte 8 alertas; ficha Finance | `…\000 - Automação - Bancos - Washington.xlsx` | "**Bancos por empresa:** Sicoob, Inter e Asaas nas 3 empresas; Transfeera só na Brasil Marcas. **Regras de segurança do dono para integração bancária:** VPS separada e segura; dados criptografados; contratar revisão de segurança; **só uma pessoa (Abner, TI) tem acesso ao modo de produção real e às senhas**." |
| **F04** | LACUNA | P44/DP (vale); 4.14 | `…\Automação - Automação - Solicitação de Vale - Hernanne.xlsx` + textos `Texto.docx`, `🌞 Bom dia.docx`, `😎 Oi.docx` | "**Vale (adiantamento) do dia 15:** no dia 14, às 08:00, a assistente virtual de RH '**Maria**' pergunta a todos os colaboradores ativos se querem vale. Resposta sim/não obrigatória e, se sim, o valor; há lembretes para quem não respondeu. No dia 15, às 08:00, cria o card em 'Contas a Pagar Diário' (layout PIX colaboradores) e o depósito sai no dia seguinte. Quem valida: Coordenador(a)/Diretora Financeira. Fora da data, só **vale emergencial**. Limite: RN-15 (até 30%, 1 por mês)." |
| **F05** | LACUNA | P23 e 5.13 (Compras pede, Financeiro paga) | `…\Pipeline - Contas - Pagar - Diário.xlsx` | 5.13: "**Só Compras e Logística pedem pagamento.** Todo pedido traz: quem pediu, valor, favorecido, 'referente a', ticket interno e nº do pedido no fornecedor. Pedido urgente gera alerta na tela. Antes de pagar, passa por uma **mini auditoria** (já no manual: bloqueio de pagamento em duplicidade, V6 A-06)." |
| **F06** | LACUNA | P44/DP (folha) | `…\Pipeline - Contas - Pagar - Folha de Pagamento.xlsx`, `…Vales.xlsx` | "Holerite e comprovante de pagamento vão **automaticamente ao WhatsApp pessoal do colaborador** (via Zapp) e ficam anexados ao registro da folha." |
| **F07** | MELHORIA | P16 (análise de crédito); 4.13 | `…\API - Consulta - Restrições - Cartório - Judicial.xlsx`, `00 - Automação - API - Consulta - Caio.xlsx`, `Listagem - Apis - Infosimples - RH - Recrutamento.xlsx` | P16: "Além de Serasa e score interno, a análise pode consultar **protestos** (IEPTB), cartórios e **processos judiciais e trabalhistas** (DataJud, Escavador, DirectD, Infosimples). A mesma análise vale para fornecedores, transportadoras e motoristas (a ficha do Finance já lista as fontes)." LGPD: "Consulta de antecedentes criminais no recrutamento é **dado sensível**: só com base legal, para cargo que justifique e com aviso ao candidato." |
| **F08** | LACUNA | P40 (cobrança) | `…\Pipeline - Contas a Receber - Transferência.xlsx` | "Antes de cobrar, **confirmar com o cliente se o pagamento está mesmo em aberto** e reagendar se preciso. No faturamento: escolher qual CNPJ emite e conferir se o cliente tem ordem de compra. Enviar NF + data de pagamento + pedido por e-mail e WhatsApp." |
| **F10** | MELHORIA | Ficha Finance (plano de contas e centro de custo) | `Promo Finance\Financeiro\…\Cópia de Conciliação Bancária - Saída - 2024.xlsx` (só a coluna de classificação foi agregada; nada copiado) | "Semente real do plano de contas (conciliação 2024, 3 níveis **Custo/Despesa > Grupo > Categoria**): Produção–aquisição de produtos e serviços; Transporte–frete motorista e frete transportadora; Embalagens–sacos; DP–salário, vale, vale-transporte, freelancer, premiação, rescisão, exame admissional, encargos; Financeiro–tarifa de boleto, manutenção de conta, juros e IOF; Investimento–máquinas e equipamentos; Operacional–aluguel, energia, água, telefonia/internet, software, contador; Expediente–lanche, papelaria; Marketing–anúncios Google; Tributário–pró-labore; Retirada de sócio. Há grafias duplicadas ('SALÁRIO' × 'SALARIO REF OUTUBRO'): o Finance deve usar lista fechada." |
| **F11** | MELHORIA | Ficha Fator X / Finance (agente) | `Fator X\01\…\Especialista - Financeiro - Centro de Custos\Especialista - Financeiro - Centro de Custos.docx` | "**Agente de IA do centro de custos (planejado):** lê os extratos OFX de todas as contas de todos os CNPJs, classifica pela lista criada por uma pessoa, aponta lançamento duplicado no extrato e **pagamento em duplicidade do mesmo pedido**, e gera relatórios por período, conta, centro de custo, CNPJ, fornecedor, cliente, ticket e pedido. Trabalho humano: só baixar e subir o extrato diário. **[PLANEJADO]**." |
| **F12** | MELHORIA | P40 (baixa) | `Site Promo Brindes (Porto)\01\…\Ideias_Anotações\Financeiro\Contas_a_receber.txt` | "Relatório de contas a receber: data, forma e valor do pagamento; **pagamento parcial abate do total**; anexar comprovante." |

Referência apenas (sem achado):
- F09, listas de sistemas do mercado.
- Modelos de plano de contas e centro de custos de terceiros.
- Manuais CNAB e documentação de API Asaas e Bling.
- Planilhas antigas de 2015–2022: contas a receber, cheques, saques, fretes 2017. Lidas só no cabeçalho, por conterem dados financeiros e pessoais.

### 2.4 Singu, Zapp, Fator X, Multiplixe, Porto, Task Gifts, Sicoob

| ID | Tipo | Onde vai no manual | O que o documento diz (caminho) | Texto pronto |
|---|---|---|---|---|
| **S01** | CONTRADIÇÃO (corpo × decisão de 06/12) | 4.2, 4.3, P02, P03, Glossário | `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\02_DECISOES_DO_DONO_NO_ACERVO.md`, `01_O_QUE_JA_FOI_DEFINIDO.md`, `E4_regras_migrations_skills.md` §8. A ficha do Singu já tem as decisões (`sistemas/Singu_V2.md` §8). O corpo do manual não: 0 ocorrências de "ex-cliente", "protegid", "estatutár", "praça", "Unimed" | Glossário: "**Ativo**: comprou nos últimos 6 meses. **Ex-cliente**: comprou e parou. **Prospect**: nunca comprou. **IPC**: prospect que se encaixa no perfil ideal. O termo '**inativo**' **não se usa mais** (decisão de 06/12/2026): no Singu de hoje, `INATIVO` = ex-cliente e `NAO_ATIVADO` = prospect." P02: "Cada vendedor tem **20 empresas protegidas**, que não saem no rodízio (as em negociação entram primeiro). Isso substitui o bloqueio de 60 dias e o teto de 10 por mês. Sem responsável → gestor. O vendedor vê só a sua carteira, mais uma busca de existência. Pendentes de decisão: pool frio, 100 por onda, aviso com 7 dias, volta ao gestor com 15." |
| **S02** | MELHORIA | Ficha Singu §8.1; skills | `…\E4_regras_migrations_skills.md` §9; `02_DECISOES…` | "Corrigir a skill `sicoob-sicredi-cooperativas`: ela manda **apagar de vez** (hard delete), contra a regra do dono 'proibido excluir', e usa `type='singular'` em vez de `tipo_cooperativa='SINGULAR'`. A skill `sales-playbook` define ICP como '50+ funcionários', sem cooperativas: alinhar com C13." (A ficha já cita o hard delete; falta a correção da skill entrar como tarefa.) |
| **Z01** | DIVERGÊNCIA HISTÓRICA | Ficha Zapp §1 (histórico) | `Zapp Web\01 - Ideias e Requisitos\Execução Contrato\Contrato Zappweb assinado.pdf`, `Anexo I/II`, `Documentos a Organizar.docx`, `Execução - Inspiração\TJ-SP_AC_….pdf` | "**Histórico:** em 05/10/2023 a Brasil Marcas contratou uma software house externa para novas funções e correções do ZappWeb: 2 módulos, 83 requisitos, 29 dias úteis, código de propriedade da Promo. A entrega não foi cumprida e o dono juntou provas e modelos para uma ação de rescisão com indenização. Lição que vale para o ecossistema: **o código fica no GitHub da Promo**, com a regra de PR." |
| **Z02** | MELHORIA | Ficha Zapp (termos de uso) | `Zapp Web\01\Modelagem - ZappWeb\Termos de Uso (D9FE7EA0).docx` (termos do Whaticket, terceiro) | "Modelo de **Termos de Uso** de referência (Whaticket) guardado no servidor. O Zapp não tem termo próprio: **[A CONSTRUIR]** se for oferecido a terceiros." |
| **Z03** | (confirmação) | Ficha Zapp | `Zapp Web\03\Evolution - Api\Evolution_API_Diagnostico_LIVE.html` | Retrato de mar/2026: instância principal ligada (Baileys v2.3.7), ~369 mil mensagens desde set/2025, ~7,7 mil contatos, 3,4 mil conversas, 217 grupos; webhook parcial (2 eventos) e nenhum chatbot ativo. Vale como linha do tempo; não muda regra. |
| **X01** | LACUNA | Ficha Fator X §2 (Atendimento e orçamento); 5.2 Comercial | `Fator X\01\00 - Agente de IA - Assistente Pessoal - Colaboradores\…\01 - Especialista - Vendas - Gestão de Clientes - Closer\` (6 versões .docx + `Desafios e Dores - Vendedor…docx`) | "**Assistente do closer ('Clara', secretária executiva de cada vendedor):** lembra compromissos e tarefas; sugere produto pelo histórico de compra do cliente e dos concorrentes dele, por tema (Sipat, Dia das Mulheres, tempo de casa, ecológico), público, verba (ex.: 1.000 un. até R$ 15) e categoria; filtra o catálogo por cor, preço e estoque; **lembra clientes parados e compras feitas no mesmo período em anos anteriores (recompra sazonal)**; prevê quem tende a fechar; manda motivação e dicas. **Dores que ela resolve:** orçamento rápido, achar produto e fornecedor, custo e opções de personalização, frete em prazo curto. **[PLANEJADO]**." |
| **X02** | MELHORIA | Ficha Fator X (lista de agentes) | `Fator X\01\…\Especialistas - Agentes de IA\Especialista em Vendas - Closer - IA.xlsx`; `00 - Listagem de Especialistas - Agentes de IA 2.xlsx` | "Ordem de criação dos agentes (dono). **Fase 1:** Closer, Transporte e Logística, Compras, SDR, Artes (criação e arte final), Financeiro (pagar e receber), RH/DP, Inteligência Comercial. **Fase 2:** Gravação, Manuseio e Embalagem, TI, Triagem. **Fase 3:** processos, IA e RPA, importação, tributário, direito trabalhista, recrutamento, auditoria e controladoria, marketing (Google, redes, WhatsApp)." |
| **M01** | CONTRADIÇÃO | Ficha Multiplixe §1 e §8 | `Multiplixe\01 - Ideias e Requisitos\Funcionalidades\ESPECIFICACAO_V2_PARTE1_ARQUITETURA.md` (02/01/2026) e `PARTE2_EDGE_FUNCTIONS.md` | "A pasta do Multiplixe no servidor guarda a especificação de um **Sistema de Notificações Unificado**: 16 sistemas, 5 canais (no app, e-mail, push, SMS, WhatsApp), integração com o Bitrix24. Isso **não** é o que o Multiplixe V2 é hoje (plataforma de treinamento). É o 3º conceito para o mesmo nome (o 1º: app de gestão de pessoas com prêmios). Pela Parte 2, comunicação interna é do Zapp: decidir se o hub de notificações vira função do Zapp ou é descartado (**dono**)." |
| **P01p** | MELHORIA | P31/P33 (manuseio) | `Site Promo Brindes (Porto)\01\…\Processos\Compras\Organizacao-tarefas-manuseio\Observações.txt` | "Compras pode **juntar itens do pedido já na etapa de manuseio** (ex.: kits)." |
| **P02p** | (confirmação) | P36 | `…\Processos\Financeiro\Emissao-NF\BPMN\Financeiro - Emissão de nota fiscal.pdf` (lido visualmente) | Fluxo: escolher o CNPJ de faturamento → gerar NF pelo Bling → validar → confirmar → emitir NF e etiquetas → anexar. Bate com P36; sem achado. |
| **T01** | (referência) | Task Gifts / Multiplixe | `Task Gifts\01\Gamificação - Treinamento - Colaboradores\` (7 e-books, inclusive "100 perguntas one-on-one") | Material de terceiros. Serve de apoio ao 1:1 semanal (C04). Sem achado de regra. |

---

## 3. Prova de cobertura: todos os arquivos da fatia

### 3.1 Arquivo por arquivo (500)

Coluna "Nº" = número da cópia em `srv/C4/docs/` e `srv/C4/txt/` (ver `indice.tsv`). "—" = não copiado: já citado no manual, ou não copiado pelo motivo indicado.

| Arquivo (caminho a partir de `40 - SISTEMAS\`) | Nº | Situação |
|---|---|---|
| `Promo Finance\LEIA-ME.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Finance\01 - Ideias e Requisitos\00 - Financeiro\Financeiro - Bitrix24.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Controladoria\03 - Sistemas - Modelagem - Departamento - Contabilidade\Sistemas - Modelagem - Contabilidade.xlsx` | 001 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Pipeline - Contas a Pagar - Auditoria - Folha de Pagamento.xlsx` | 002 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Pipeline - Contas a Receber - Boleto.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Pipeline - Contas a Receber - Transferência.xlsx` | 003 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - Conciliação Bancária\03 - Sistemas - Modelagem - Conciliação Bancária\00 - Sistemas - Modelagem - Conciliação Bancária.xlsx` | 004 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CP\01 - Pipelines - Financeiro - Contas a Pagar\Pipeline - Contas - Pagar - Diário.xlsx` | 005 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CP\01 - Pipelines - Financeiro - Contas a Pagar\Pipeline - Contas - Pagar - Folha de Pagamento.xlsx` | 006 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CP\01 - Pipelines - Financeiro - Contas a Pagar\Pipeline - Contas a Pagar - Agendamentos.xlsx` | 007 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CP\01 - Pipelines - Financeiro - Contas a Pagar\Pipeline - Contas a Pagar - Vales.xlsx` | 008 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CP\03 - Sistemas - Modelagem - Financeiro - Contas a Pagar\00 - Sistemas - Modelagem - Contas a Pagar.xlsx` | 009 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CP\03 - Sistemas - Modelagem - Financeiro - Contas a Pagar\arq01_ADCUR1662009.xls` | 010 | LIDO POR ESTRUTURA (modelo de terceiros: planilha de licitação, plano de contas, centro de custos ContaAzul) |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CP\03 - Sistemas - Modelagem - Financeiro - Contas a Pagar\modelo-plano-de-contas-detalhado.xlsx` | 011 | LIDO POR ESTRUTURA (modelo de terceiros: planilha de licitação, plano de contas, centro de custos ContaAzul) |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CP\03 - Sistemas - Modelagem - Financeiro - Contas a Pagar\modelo-plano-de-contas-simplificado.pdf` | 012 | LIDO POR ESTRUTURA (modelo de terceiros: planilha de licitação, plano de contas, centro de custos ContaAzul) |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CP\03 - Sistemas - Modelagem - Financeiro - Contas a Pagar\planilha-centro-de-custos-contaazul.xls` | 013 | LIDO POR ESTRUTURA (modelo de terceiros: planilha de licitação, plano de contas, centro de custos ContaAzul) |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CR\01 - Pipelines - Financeiro - Contas a Receber\Pipeline - Financeiro - Contas a Receber - Cobrança.xlsx` | 014 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CR\01 - Pipelines - Financeiro - Contas a Receber\Pipeline - Financeiro - Contas a Receber.xlsx` | 015 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CR\01 - Pipelines - Financeiro - Contas a Receber\Pipeline - Financeiro - Liberação de Crédito.xlsx` | 016 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - CR\03 - Sistemas - Modelagem - Contas a Receber\00 - Sistemas - Modelagem - Contas a Receber.xlsx` | 017 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Departamento - Financeiro - Faturamento\03 - Sistemas - Modelagem - Faturamento\Sistemas - Modelagem - Faturamento.xlsx` | 018 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Financeiro - Auditoria\01 - Pipelines - Financeiro - Auditoria\Pipeline - Contas a Pagar - Auditoria - Folha de Pagamento.xlsx` | 019 | DUPLICATA de #002 (conteúdo lido no original) |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Financeiro - Auditoria\01 - Pipelines - Financeiro - Auditoria\Pipeline - Contas a Pagar - Auditoria - Fretes.xlsx` | 020 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Financeiro - Auditoria\01 - Pipelines - Financeiro - Auditoria\Pipeline - Contas a Pagar - Auditoria - Gravações.xlsx` | 021 | LIDO INTEGRAL |
| `Promo Finance\01 - Ideias e Requisitos\Departamento - Financeiro\Financeiro - Auditoria\03 - Sistemas - Modelagem - Financeiro - Auditoria\Sistemas - Modelagem - Financeiro - Auditoria.xlsx` | 022 | DUPLICATA de #004 (conteúdo lido no original) |
| `Promo Finance\01 - Ideias e Requisitos\Funcionalidades\INVENTARIO_FUNCIONALIDADES.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Finance\02 - Planos e Análises\Automação - Conciliação - Bancária.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Finance\02 - Planos e Análises\Portal_Promo_Doc_BPMN.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Finance\02 - Planos e Análises\000 - Tarefas - Caio\00 - Automação - API - Bitrix24 - Caio.xlsx` | 023 | LIDO INTEGRAL |
| `Promo Finance\02 - Planos e Análises\000 - Tarefas - Caio\00 - Automação - API - Consulta - Caio.xlsx` | 024 | LIDO INTEGRAL |
| `Promo Finance\02 - Planos e Análises\000 - Tarefas - Caio\000 - Automação - Cnpjá - Caio.xlsx` | 025 | LIDO INTEGRAL |
| `Promo Finance\02 - Planos e Análises\000 - Tarefas - Caio\Listagem - Apis - Infosimples - RH - Recrutamento.xlsx` | 026 | LIDO INTEGRAL |
| `Promo Finance\02 - Planos e Análises\000 - Tarefas - Washington\Automação - Banco de Dados\000 - Automação - Whatsapp - Raspagem - Washington.xlsx` | 027 | LIDO INTEGRAL |
| `Promo Finance\02 - Planos e Análises\000 - Tarefas - Washington\Automação - Bancos - Financeiro\000 - Automação - Bancos - Washington.xlsx` | 028 | LIDO INTEGRAL |
| `Promo Finance\02 - Planos e Análises\Automação - Solicitação - Vale\Automação - Automação - Solicitação de Vale - Hernanne.xlsx` | 029 | LIDO INTEGRAL |
| `Promo Finance\02 - Planos e Análises\Automação - Solicitação - Vale\Texto.docx` | 030 | LIDO INTEGRAL |
| `Promo Finance\02 - Planos e Análises\Automação - Solicitação - Vale\🌞 Bom dia.docx` | 031 | LIDO INTEGRAL |
| `Promo Finance\02 - Planos e Análises\Automação - Solicitação - Vale\😎 Oi.docx` | 032 | LIDO INTEGRAL |
| `Promo Finance\03 - APIs e Integrações\00 - API - Bancos\API - Banco Inter\01 - API - Banco Inter.xlsx` | 033 | LIDO INTEGRAL |
| `Promo Finance\03 - APIs e Integrações\00 - API - Bancos\API - Banco Inter\02 - Requisitos - API - Bitrix + Banco Inter.xlsx` | 034 | LIDO INTEGRAL |
| `Promo Finance\03 - APIs e Integrações\00 - API - Bancos\API - Banco Inter\03 - Campos - API - Banco Inter.xlsx` | 035 | LIDO INTEGRAL |
| `Promo Finance\03 - APIs e Integrações\00 - API - Bancos\API - Cresol\Manuais CNAB\manual_cobrança_integrada_cooperado_240.pdf` | 036 | LIDO POR ESTRUTURA (manual técnico CNAB de banco) |
| `Promo Finance\03 - APIs e Integrações\00 - API - Bancos\API - Cresol\Manuais CNAB\manual_cobrança_integrada_cooperado_400.pdf` | 037 | LIDO POR ESTRUTURA (manual técnico CNAB de banco) |
| `Promo Finance\03 - APIs e Integrações\00 - API - Bancos\API - Cresol\Manuais-CNAB\Manuais CNAB\manual_cobran‡a_integrada_cooperado_240.pdf` | 038 | DUPLICATA de #036 (conteúdo lido no original) |
| `Promo Finance\03 - APIs e Integrações\00 - API - Bancos\API - Cresol\Manuais-CNAB\Manuais CNAB\manual_cobran‡a_integrada_cooperado_400.pdf` | 039 | DUPLICATA de #037 (conteúdo lido no original) |
| `Promo Finance\03 - APIs e Integrações\00 - API - Bancos\API - Sicoob\API - Integração - Banco - Sicoob.xlsx` | 040 | LIDO INTEGRAL |
| `Promo Finance\03 - APIs e Integrações\API - Bling\API - Bling.xlsx` | 041 | LIDO INTEGRAL |
| `Promo Finance\03 - APIs e Integrações\API - Bling\Requisitos - API - Bitrix + Bling.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Finance\03 - APIs e Integrações\API - Consulta - Judicial - Processos\API - Consulta - Judicial - Processos.xlsx` | 042 | LIDO INTEGRAL |
| `Promo Finance\03 - APIs e Integrações\API - Consulta - Restrições - Cartório - Judicial\API - Consulta - Restrições - Cartório - Judicial.xlsx` | 043 | LIDO INTEGRAL |
| `Promo Finance\03 - APIs e Integrações\Asaas - Api\Asaas -Credenciais - SandBox - Api.txt` | 044 | EXCLUÍDO: segredo (não aberto; em quarentena) |
| `Promo Finance\03 - APIs e Integrações\Asaas - Api\asaas_api_analise_completa.docx` | 045 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Asaas - Api\asaas_camadas_2_3_4.docx` | 046 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Asaas - Api\asaas_doc_definitiva.docx` | 047 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Asaas - Api\ASAAS_DOC_FINAL.html` | 048 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Asaas - Api\ASAAS_DOC_FINAL.md` | 049 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Asaas - Api\ASAAS_DOC_FINAL.md.pdf` | 050 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Asaas - Api\ASAAS_DOC_FINAL_CONSOLIDADA.docx` | 051 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Asaas - Api\asaas_sandbox_scan.docx` | 052 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Asaas - Api\asaas_varredura_exaustiva.docx` | 053 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Bling - Api\biblia_bling_api_v2.docx` | 054 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Bling - Api\biblia_bling_api_v3.docx` | 055 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Bling - Api\guia_bling_api_v3.html` | 056 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Bling - Api\guia_bling_api_v3.md` | 057 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Finance\03 - APIs e Integrações\Bling - Api\guia_bling_api_v3.md.pdf` | 058 | LIDO POR ESTRUTURA (documentação técnica de API Asaas/Bling) |
| `Promo Champions\LEIA-ME.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\00 - Glossário - Vocabulário - Comercial.xlsx` | 059 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\00 - Metas - Time - Comercial - BDR.xlsx` | 060 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\00 - Metas - Time - Comercial - Closer.xlsx` | 061 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\00 - Metas - Time - Comercial - SDR.xlsx` | 062 | DUPLICATA de #060 (conteúdo lido no original) |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Comercial - Closer\00 - Rotina - Comercial - Closer - 2026.xlsx` | 063 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Comercial - Closer\01 - Pipelines - Comercial - Closer\00 - Pipeline - Comercial - Closer - Orçamentos - Fornecedores.xlsx` | 064 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Comercial - Closer\01 - Pipelines - Comercial - Closer\00 - Pipeline - Comercial - Closer - Pós Venda.xlsx` | 065 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Comercial - Closer\01 - Pipelines - Comercial - Closer\00 - Pipeline - Comercial - Closer - Visão 360º - Pedidos.xlsx` | 066 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Comercial - Closer\01 - Pipelines - Comercial - Closer\01 - Pipeline - Comercial - Closer - Orçamentos.xlsx` | 067 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Comercial - Closer\01 - Pipelines - Comercial - Closer\02 - Pipeline - Comercial - Closer - Emissão Pedidos.xlsx` | 068 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Comercial - Closer\03 - Sistemas - Modelagem - Comercial - Closer\00 - Sistemas - Modelagem - Comercial - Closer.xlsx` | 069 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Departamento - Comercial - LDR\Função - LDR.pdf` | 070 | LIDO POR ESTRUTURA (material de terceiros: e-book/biblioteca de processos/curso) |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Departamento - Comercial - LDR\01 - Pipelines - Comercial - LDR\00 - Pipeline - Comercial - LDR.xlsx` | 071 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Departamento - Comercial - LDR\03 - Sistemas - Modelagem - Comercial - LDR\Sistemas - Modelagem - Comercial - LDR (Inteligência de Dados).xlsx` | 072 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Departamento - Comercial - SDR\Rotina - Comercial - SDR - 2026.xlsx` | 073 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Departamento - Comercial - SDR\01 - Pipelines - Comercial - SDR\00 - Pipeline - Comercial - Qualificação.xlsx` | 074 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Departamento - Comercial - SDR\01 - Pipelines - Comercial - SDR\00 - Pipeline - Comercial - SDR - Fluxo de Cadência.xlsx` | 075 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Departamento - Comercial - SDR\01 - Pipelines - Comercial - SDR\00 - Pipeline - Comercial - SDR.xlsx` | 076 | DUPLICATA de #075 (conteúdo lido no original) |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Departamento - Comercial - SDR\03 - Sistemas - Modelagem - Comercial - SDR\Sistemas - Modelagem - Comercial - SDR.xlsx` | 077 | LIDO INTEGRAL |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Material - Diversos\Atendimento-Cliente.pdf` | 078 | LIDO POR ESTRUTURA (material de terceiros: e-book/biblioteca de processos/curso) |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Material - Diversos\Papel de Cada Cargo Comercial.pdf` | 079 | LIDO POR ESTRUTURA (material de terceiros: e-book/biblioteca de processos/curso) |
| `Promo Champions\01 - Ideias e Requisitos\Departamento - Comercial\Material - Diversos\Vendas.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\01 - Ideias e Requisitos\Documentação Sistema\AUDITORIA_FUNCIONALIDADES_SALESPRO.md` | 080 | LIDO POR ESTRUTURA (documentação técnica do SalesPro antigo, mar/2026; superada pelo código atual) |
| `Promo Champions\01 - Ideias e Requisitos\Documentação Sistema\AUDITORIA_FUNCIONALIDADES_SALESPRO.md.pdf` | 081 | LIDO POR ESTRUTURA (documentação técnica do SalesPro antigo, mar/2026; superada pelo código atual) |
| `Promo Champions\01 - Ideias e Requisitos\Documentação Sistema\AUDITORIA_FUNCIONALIDADES_SALESPRO_v2.md` | 082 | LIDO POR ESTRUTURA (documentação técnica do SalesPro antigo, mar/2026; superada pelo código atual) |
| `Promo Champions\01 - Ideias e Requisitos\Documentação Sistema\AUDITORIA_FUNCIONALIDADES_SALESPRO_v2.md.pdf` | 083 | LIDO POR ESTRUTURA (documentação técnica do SalesPro antigo, mar/2026; superada pelo código atual) |
| `Promo Champions\01 - Ideias e Requisitos\Documentação Sistema\DOCUMENTACAO_SISTEMA (1).md` | 084 | LIDO POR ESTRUTURA (documentação técnica do SalesPro antigo, mar/2026; superada pelo código atual) |
| `Promo Champions\01 - Ideias e Requisitos\Funcionalidades - Sistema - Sales Pro\ARCHITECTURE.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\01 - Ideias e Requisitos\Funcionalidades - Sistema - Sales Pro\DESIGN_SYSTEM.md` | 085 | LIDO POR ESTRUTURA (documentação técnica do SalesPro antigo, mar/2026; superada pelo código atual) |
| `Promo Champions\01 - Ideias e Requisitos\Funcionalidades - Sistema - Sales Pro\DOCUMENTACAO_SISTEMA.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\01 - Ideias e Requisitos\Funcionalidades - Sistema - Sales Pro\FUNCIONALIDADES_SISTEMA.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\02 - Planos e Análises\Criar - Automação - Agrupar - Ítens - Pedido.xlsx` | 086 | LIDO INTEGRAL |
| `Promo Champions\02 - Planos e Análises\Criar - Automação - Desagrupar - Ítens - Pedido.xlsx` | 087 | DUPLICATA de #086 (conteúdo lido no original) |
| `Promo Champions\02 - Planos e Análises\Criar - Automação - Produto - Gravação.xlsx` | 088 | DUPLICATA de #086 (conteúdo lido no original) |
| `Promo Champions\02 - Planos e Análises\CRM_ORCAMENTOS_BPMN_VISUAL (1).html` | 089 | LIDO INTEGRAL |
| `Promo Champions\02 - Planos e Análises\CRM_ORCAMENTOS_BPMN_VISUAL.html` | 090 | DUPLICATA de #089 (conteúdo lido no original) |
| `Promo Champions\02 - Planos e Análises\CRM_ORCAMENTOS_HEFLO.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\02 - Planos e Análises\HEFLO_TEMPLATE_PROMO_BRINDES.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\02 - Planos e Análises\INVENTARIO_COMPLETO_SISTEMA.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\02 - Planos e Análises\MAPEAMENTO_COMPLETO_ORCAMENTOS_ARTES.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\02 - Planos e Análises\Portal_Promo_Doc_BPMN.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\00 - Arte - Proposta.pdf` | 091 | LIDO POR ESTRUTURA (PDF de arte quase sem texto) |
| `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\01 - Arte - Produto.pdf` | 092 | LIDO POR ESTRUTURA (PDF de arte quase sem texto) |
| `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\02 - Arte - Produto.pdf` | 093 | DUPLICATA de #092 (conteúdo lido no original) |
| `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\04 - Arte - Produto.pdf` | 094 | DUPLICATA de #092 (conteúdo lido no original) |
| `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\05 - Arte - Produto.pdf` | 095 | DUPLICATA de #092 (conteúdo lido no original) |
| `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\Código - Claude IA - Proposta N8N\comparacao_visual.html` | 096 | LIDO INTEGRAL |
| `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\Código - Claude IA - Proposta N8N\index.html` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\Código - Claude IA - Proposta N8N\proposta_layout_exato (1).html` | 097 | LIDO INTEGRAL |
| `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\Código - Claude IA - Proposta N8N\proposta_layout_exato.html` | 098 | DUPLICATA de #097 (conteúdo lido no original) |
| `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\Código - Claude IA - Proposta N8N\files (1)\comparacao_visual.html` | 099 | DUPLICATA de #096 (conteúdo lido no original) |
| `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\Código - Claude IA - Proposta N8N\files (1)\index.html` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte - Léo\Código - Claude IA - Proposta N8N\files (1)\proposta_layout_exato.html` | 100 | DUPLICATA de #097 (conteúdo lido no original) |
| `Promo Champions\03 - APIs e Integrações\Criar - Webhook - Entidade Fornecedor.xlsx` | 101 | DUPLICATA de #086 (conteúdo lido no original) |
| `Promo Design\LEIA-ME.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\01 - Ideias e Requisitos\Artes\Fechamento-arquivos\BPMN\Artes - Fechamento de arquivos.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\01 - Ideias e Requisitos\Artes - Criação\processo_criacao_artes.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\01 - Ideias e Requisitos\Artes - Fechamento de Arquivos\processos_artes.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\01 - Ideias e Requisitos\Curso - Organizando na Prática\Cópia de Curso Processos 2.4 Modelo Fluxograma do Processo Vendas e Contas a Receber.pdf` | 102 | LIDO POR ESTRUTURA (material de terceiros: e-book/biblioteca de processos/curso) |
| `Promo Design\01 - Ideias e Requisitos\Departamento - Artes\Departamento - Artes - Criação (Design)\01 - Pipelines - Artes - Criação\00 - Pipeline - Artes - Criação - Coordenação.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\01 - Ideias e Requisitos\Departamento - Artes\Departamento - Artes - Criação (Design)\01 - Pipelines - Artes - Criação\00 - Pipeline - Artes - Criação - Design.xlsx` | 103 | LIDO INTEGRAL |
| `Promo Design\01 - Ideias e Requisitos\Departamento - Artes\Departamento - Artes - Criação (Design)\03 - Sistemas - Modelagem - Artes - Criação\00 - Sistemas - Modelagem - Artes - Criação.xlsx` | 104 | DUPLICATA de #004 (conteúdo lido no original) |
| `Promo Design\01 - Ideias e Requisitos\Departamento - Artes\Departamento - Artes - Fechamento - Ordem Serviço\01 - Pipelines - Artes - Fechamento - Ordem Serviço\Pipeline - Artes - Fechamento de Arquivos.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\01 - Ideias e Requisitos\Departamento - Artes\Departamento - Artes - Fechamento - Ordem Serviço\03 - Sistemas - Modelagem - Artes - Fechamento - Ordem Serviço\00 - Sistemas - Modelagem - Artes - Fechamento.xlsx` | 105 | DUPLICATA de #004 (conteúdo lido no original) |
| `Promo Design\01 - Ideias e Requisitos\Processo - Criação - Arte\files\00_LEIA_PRIMEIRO.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\01 - Ideias e Requisitos\Processo - Criação - Arte\files\documentacao_processos_artes_completa.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\01 - Ideias e Requisitos\Processo - Criação - Arte\files\guia_implementacao_heflo.md` | 106 | LIDO INTEGRAL |
| `Promo Design\02 - Planos e Análises\Automação - Orçamento - Artes - Hernanne.xlsx` | 107 | LIDO INTEGRAL |
| `Promo Design\02 - Planos e Análises\Automação - Orçamento - Artes 2 - Hernanne.xlsx` | 108 | LIDO INTEGRAL |
| `Promo Design\02 - Planos e Análises\MAPEAMENTO_COMPLETO_ORCAMENTOS_ARTES.md.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\02 - Planos e Análises\POPs_PROMO_BRINDES_Orcamentos_Artes (1).docx` | 109 | LIDO INTEGRAL |
| `Promo Design\02 - Planos e Análises\POPs_PROMO_BRINDES_Orcamentos_Artes.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\02 - Planos e Análises\POPs_PROMO_BRINDES_Orcamentos_Artes.docx.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\02 - Planos e Análises\Portal_Promo_Doc_BPMN.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\02 - Planos e Análises\processo_criacao_artes.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Design\02 - Planos e Análises\WorkFlow - Artes - Fechamento - Ordem de Serviço.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\LEIA-ME.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\01 - Ideias e Requisitos\Funcionalidades - Sistema - Singu\FUNCIONALIDADES_SISTEMA.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\01 - Ideias e Requisitos\Funcionalidades - Sistema - Singu\PRODUCT_DESIGN_STRATEGY_ANALYSIS_V6.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\AUDITORIA_EXAUSTIVA_BD_CRM_2026-02-08 (1).docx` | 110 | LIDO POR ESTRUTURA (cópia "(1)" de documento já citado no manual) |
| `Singu\02 - Planos e Análises\AUDITORIA_EXAUSTIVA_BD_CRM_2026-02-08.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\AUDITORIA_MELHORIAS_SUPABASE_2026-02-15.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\DECISOES_ARQUITETURAIS_CRM.md.pdf` | 111 | LIDO POR ESTRUTURA (cópia "(1)" de documento já citado no manual) |
| `Singu\02 - Planos e Análises\DOC_PIPELINE_WHATSAPP_CRM.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\DOC_PIPELINE_WHATSAPP_CRM.md.pdf` | 112 | LIDO POR ESTRUTURA (cópia "(1)" de documento já citado no manual) |
| `Singu\02 - Planos e Análises\GAP_ANALYSIS_CRM_ENTERPRISE (1).md` | 113 | LIDO POR ESTRUTURA (cópia "(1)" de documento já citado no manual) |
| `Singu\02 - Planos e Análises\GAP_ANALYSIS_CRM_ENTERPRISE.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\GUIA_REDES_SOCIAIS_CRM.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\PLANO_IMPORTACAO_REDES_SOCIAIS.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\PLANO_INTEGRACAO_EVOLUTION_API_SINGU.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\PLANO_INTEGRACAO_WORKSPACE_CRM.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\Portal_Promo_Doc_BPMN.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\RAIO_X_SINGULARES_SICOOB_2026-02-18.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\RELATORIO_MIGRACAO_CRM_2026-02-06.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\singu-gap-analysis-crm-enterprise.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\00_RELATORIO_CONSOLIDADO.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\01_O_QUE_JA_FOI_DEFINIDO.md` | 114 | LIDO INTEGRAL |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\02_DECISOES_DO_DONO_NO_ACERVO.md` | 115 | LIDO INTEGRAL |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\A_documentos.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\B_cooperativas.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\C_fontes.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\D_banco_vivo.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\E1_lovable_raiz.md` | 116 | LIDO POR ESTRUTURA (sumário + seções de conflitos e vocabulário lidas) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\E2_docs_adr.md` | 117 | LIDO POR ESTRUTURA (sumário + seções de conflitos e vocabulário lidas) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\E3_auditorias_lacunas.md` | 118 | LIDO POR ESTRUTURA (sumário + seções de conflitos e vocabulário lidas) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\E4_regras_migrations_skills.md` | 119 | LIDO POR ESTRUTURA (sumário + seções de conflitos e vocabulário lidas) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\F1_acervo_projetos.md` | 120 | LIDO POR ESTRUTURA (sumário + seções de conflitos e vocabulário lidas) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\F2_acervo_conversas_ate_abr26.md` | 121 | LIDO POR ESTRUTURA (sumário + seções de conflitos e vocabulário lidas) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\F3_acervo_conversas_mai_dez26.md` | 122 | LIDO POR ESTRUTURA (sumário + seções de conflitos e vocabulário lidas) |
| `Singu\02 - Planos e Análises\Análise Cadastro Empresas e Cooperativas - 2026-12-06\F4_acervo_outras_ias.md` | 123 | LIDO POR ESTRUTURA (sumário + seções de conflitos e vocabulário lidas) |
| `Singu\03 - APIs e Integrações\000 - API - Google Maps - Hernnane.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\03 - APIs e Integrações\workflow_importacao_completa.json` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Singu\03 - APIs e Integrações\API - Consulta - Inscrição Estadual\API - Consulta - Inscrição Estadual.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Zapp Web\LEIA-ME.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Etiquetas - Polichat.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Projeto Integração Whatsapp 2023 - Promo Brindes.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Provedor Oficial Whatsapp BSB.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Zapp Web - 1.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Zapp Web - Melhorias.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Execução Contrato\Anexo I assinado (1).pdf` | 124 | LIDO POR ESTRUTURA (anexos do contrato: lista de requisitos) |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Execução Contrato\Anexo II assinado (1).pdf` | 125 | LIDO POR ESTRUTURA (anexos do contrato: lista de requisitos) |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Execução Contrato\Contrato Zappweb assinado.pdf` | 126 | LIDO INTEGRAL |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Execução Contrato\Documentos a Organizar.docx` | 127 | LIDO INTEGRAL |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Execução Contrato\Requisitos Faltantes Guilherme.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Execução Contrato\Execução - Inspiração\TJ-SP_AC_10202474620148260405_0caa1.pdf` | 128 | LIDO POR ESTRUTURA (terceiros: jurisprudência; termos de uso do Whaticket) |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Modelagem - ZappWeb\Modelagem - ZappWeb.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Zapp Web\01 - Ideias e Requisitos\Zapp Web - material 2024\Modelagem - ZappWeb\Termos de Uso (D9FE7EA0).docx` | 129 | LIDO POR ESTRUTURA (terceiros: jurisprudência; termos de uso do Whaticket) |
| `Zapp Web\03 - APIs e Integrações\Evolution - Api\Credenciais - Evolution Api.txt` | 130 | EXCLUÍDO: segredo (não aberto; em quarentena) |
| `Zapp Web\03 - APIs e Integrações\Evolution - Api\Evolution_API_Analise_Completa.html` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Zapp Web\03 - APIs e Integrações\Evolution - Api\Evolution_API_Analise_Completa.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Zapp Web\03 - APIs e Integrações\Evolution - Api\Evolution_API_Analise_Completa.md.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Zapp Web\03 - APIs e Integrações\Evolution - Api\Evolution_API_Diagnostico_LIVE.html` | 131 | LIDO INTEGRAL |
| `Zapp Web\03 - APIs e Integrações\Login - Google Auth\client_secret_312909836268-7hvfq1a43ad9ga9f1hsu6m4ffni9bljf.apps.googleusercontent.com.json` | 132 | EXCLUÍDO: segredo (não aberto; em quarentena) |
| `Zapp Web\03 - APIs e Integrações\MapBox - Api\MapBox - Credenciais - Api.txt` | 133 | EXCLUÍDO: segredo (não aberto; em quarentena) |
| `Zapp Web\03 - APIs e Integrações\MapBox - Api\mapbox_analise_tecnica.docx` | 134 | LIDO POR ESTRUTURA (doc técnica Mapbox; contém token -> segredo em arquivo) |
| `Zapp Web\03 - APIs e Integrações\MapBox - Api\MAPBOX_ANALISE_TECNICA_EXAUSTIVA.md` | 135 | LIDO POR ESTRUTURA (doc técnica Mapbox; contém token -> segredo em arquivo) |
| `Zapp Web\03 - APIs e Integrações\MapBox - Api\MAPBOX_ANALISE_TECNICA_EXAUSTIVA.md.pdf` | 136 | LIDO POR ESTRUTURA (doc técnica Mapbox; contém token -> segredo em arquivo) |
| `Zapp Web\03 - APIs e Integrações\MapBox - Api\MAPBOX_DOCUMENTO_DEFINITIVO.html` | 137 | LIDO POR ESTRUTURA (doc técnica Mapbox; contém token -> segredo em arquivo) |
| `Zapp Web\03 - APIs e Integrações\MapBox - Api\MAPBOX_DOCUMENTO_DEFINITIVO.md` | 138 | LIDO POR ESTRUTURA (doc técnica Mapbox; contém token -> segredo em arquivo) |
| `Zapp Web\03 - APIs e Integrações\MapBox - Api\MAPBOX_DOCUMENTO_DEFINITIVO.md.pdf` | 139 | LIDO POR ESTRUTURA (doc técnica Mapbox; contém token -> segredo em arquivo) |
| `Zapp Web\03 - APIs e Integrações\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md` | 140 | LIDO POR ESTRUTURA (doc técnica Mapbox; contém token -> segredo em arquivo) |
| `Zapp Web\03 - APIs e Integrações\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md.pdf` | 141 | LIDO POR ESTRUTURA (doc técnica Mapbox; contém token -> segredo em arquivo) |
| `Zapp Web\03 - APIs e Integrações\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md2.pdf` | 142 | DUPLICATA de #141 (conteúdo lido no original) |
| `Zapp Web\03 - APIs e Integrações\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA2.md.pdf` | 143 | DUPLICATA de #141 (conteúdo lido no original) |
| `Task Gifts\LEIA-ME.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Task Gifts\01 - Ideias e Requisitos\Funcionalidades\INVENTARIO_FUNCIONALIDADES.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Task Gifts\01 - Ideias e Requisitos\Gamificação - Treinamento - Colaboradores\190560934-Livro-Gamification-Inc-MJV.pdf` | 144 | LIDO POR ESTRUTURA (e-books de gamificação de terceiros) |
| `Task Gifts\01 - Ideias e Requisitos\Gamificação - Treinamento - Colaboradores\226827218-Cards-de-Gamificacao-pdf.pdf` | 145 | LIDO POR ESTRUTURA (e-books de gamificação de terceiros) |
| `Task Gifts\01 - Ideias e Requisitos\Gamificação - Treinamento - Colaboradores\463595440-Gameficacao.pdf` | — | NÃO COPIADO: PDF grande de terceiros, classificado pelo nome |
| `Task Gifts\01 - Ideias e Requisitos\Gamificação - Treinamento - Colaboradores\519685077-Gamificacao-como-estrategia-educativa.pdf` | 146 | LIDO POR ESTRUTURA (e-books de gamificação de terceiros) |
| `Task Gifts\01 - Ideias e Requisitos\Gamificação - Treinamento - Colaboradores\563699437-Gamificacao-o-que-e-e-quais-os-beneficios-na-aprendizagem-Ludos-Pro.pdf` | 147 | LIDO POR ESTRUTURA (e-books de gamificação de terceiros) |
| `Task Gifts\01 - Ideias e Requisitos\Gamificação - Treinamento - Colaboradores\728470736-ebook-gamificacao-no-trabalho-peoplefy.pdf` | 148 | LIDO POR ESTRUTURA (e-books de gamificação de terceiros) |
| `Task Gifts\01 - Ideias e Requisitos\Gamificação - Treinamento - Colaboradores\732147868-Educao-Gamificada-Ivanio-Dickmann.pdf` | 149 | LIDO POR ESTRUTURA (e-books de gamificação de terceiros) |
| `Task Gifts\01 - Ideias e Requisitos\Gamificação - Treinamento - Colaboradores\756392445-100-perguntas-one-on-one.pdf` | 150 | LIDO POR ESTRUTURA (e-books de gamificação de terceiros) |
| `Task Gifts\01 - Ideias e Requisitos\Gamificação - Treinamento - Colaboradores\Aplicativo - Gamificação - Colaboradores - Modelagem.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Task Gifts\Material 2026 (Projeto Bitrix)\task-gifts-main\components.json` | 151 | LIDO POR ESTRUTURA (configuração e relatórios de código antigo do Task Gifts) |
| `Task Gifts\Material 2026 (Projeto Bitrix)\task-gifts-main\DESIGN_SYSTEM_REPORT.md` | 152 | LIDO POR ESTRUTURA (configuração e relatórios de código antigo do Task Gifts) |
| `Task Gifts\Material 2026 (Projeto Bitrix)\task-gifts-main\index.html` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Task Gifts\Material 2026 (Projeto Bitrix)\task-gifts-main\package-lock.json` | 153 | LIDO POR ESTRUTURA (configuração e relatórios de código antigo do Task Gifts) |
| `Task Gifts\Material 2026 (Projeto Bitrix)\task-gifts-main\package.json` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Task Gifts\Material 2026 (Projeto Bitrix)\task-gifts-main\PADROES_LAYOUT_UX.md` | 154 | LIDO POR ESTRUTURA (configuração e relatórios de código antigo do Task Gifts) |
| `Task Gifts\Material 2026 (Projeto Bitrix)\task-gifts-main\README.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Task Gifts\Material 2026 (Projeto Bitrix)\task-gifts-main\tsconfig.app.json` | 155 | LIDO POR ESTRUTURA (configuração e relatórios de código antigo do Task Gifts) |
| `Task Gifts\Material 2026 (Projeto Bitrix)\task-gifts-main\tsconfig.json` | 156 | LIDO POR ESTRUTURA (configuração e relatórios de código antigo do Task Gifts) |
| `Task Gifts\Material 2026 (Projeto Bitrix)\task-gifts-main\tsconfig.node.json` | 157 | LIDO POR ESTRUTURA (configuração e relatórios de código antigo do Task Gifts) |
| `Task Gifts\Material 2026 (Projeto Bitrix)\task-gifts-main\public\robots.txt` | 158 | LIDO POR ESTRUTURA (configuração e relatórios de código antigo do Task Gifts) |
| `Brindes Sicoob\LEIA-ME.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Opcoes_Brindes_Campanha_SICOOB_Dia_da_Secretaria.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Portal de Compras - Sicoob.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Br Supply\ARKnA15FLk5gh10.pdf` | 159 | LIDO POR ESTRUTURA (material de terceiros: Br Supply, cooperativas) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Br Supply\Cartilha-do-Cooperado-janeiro.pdf` | 160 | LIDO POR ESTRUTURA (material de terceiros: Br Supply, cooperativas) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Br Supply\Exercício findo em 31 de dezembro de 2007.pdf` | 161 | LIDO POR ESTRUTURA (material de terceiros: Br Supply, cooperativas) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Br Supply\MANUAL DO-COOPERADO_ALIANÇA_WEB_REV00.pdf` | 162 | LIDO POR ESTRUTURA (material de terceiros: Br Supply, cooperativas) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Br Supply\manual-avn-brs-v1-2.pdf` | 163 | LIDO POR ESTRUTURA (material de terceiros: Br Supply, cooperativas) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Br Supply\Manual-do-Fornecedor-SICOOB-Centro-1.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Br Supply\manual_IFRO.pdf` | 164 | LIDO POR ESTRUTURA (material de terceiros: Br Supply, cooperativas) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Br Supply\manual_ifsuldeminas.pdf` | 165 | LIDO POR ESTRUTURA (material de terceiros: Br Supply, cooperativas) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Br Supply\output.pdf` | 166 | LIDO POR ESTRUTURA (material de terceiros: Br Supply, cooperativas) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Br Supply\Portal de Compras SAPORE.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\Br Supply\Presentes Final de Ano - Br Supply.pdf` | 167 | LIDO POR ESTRUTURA (material de terceiros: Br Supply, cooperativas) |
| `Promo Lux\LEIA-ME.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Lux\02 - Planos e Análises\01 - Automação - Raspagem - Fornecedores - Facebook.xlsx` | 168 | LIDO INTEGRAL |
| `Promo Lux\02 - Planos e Análises\04 - Automação - Raspagem - Fornecedores - Google Maps.xlsx` | 169 | DUPLICATA de #168 (conteúdo lido no original) |
| `Promo Lux\02 - Planos e Análises\20 - Automação - Raspagem - Produtos - Site - Fornecedores.xlsx` | 170 | LIDO INTEGRAL |
| `Promo Lux\03 - APIs e Integrações\Apify - Api\diagnostico_apify_06032026.md` | 171 | LIDO INTEGRAL |
| `Promo Lux\03 - APIs e Integrações\Apify - Api\diagnostico_apify_06032026.md.pdf` | 172 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\Chrome - MCP\Chrome_Browser_MCP_Documentacao_Tecnica_v2_1.html` | 173 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\Chrome - MCP\Chrome_Browser_MCP_Documentacao_Tecnica_v2_1.md` | 174 | LIDO POR ESTRUTURA (doc técnica de API/ferramenta; sumário e seção de fluxo/integração lidos) |
| `Promo Lux\03 - APIs e Integrações\Chrome - MCP\Chrome_Browser_MCP_Documentacao_Tecnica_v2_1.md.pdf` | 175 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\Cloudflare - Api\Credenciais - API - Cloudflare - Workers.txt` | 176 | EXCLUÍDO: segredo (não aberto; em quarentena) |
| `Promo Lux\03 - APIs e Integrações\LeadContact - Api\LeadContact_API_Analise_Definitiva.md` | 177 | LIDO POR ESTRUTURA (doc técnica de API/ferramenta; sumário e seção de fluxo/integração lidos) |
| `Promo Lux\03 - APIs e Integrações\LeadContact - Api\LeadContact_API_Analise_Definitiva.md.pdf` | 178 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\LeadContact - Api\LeadContact_API_Analise_Definitiva_v3.md` | 179 | LIDO POR ESTRUTURA (doc técnica de API/ferramenta; sumário e seção de fluxo/integração lidos) |
| `Promo Lux\03 - APIs e Integrações\LeadContact - Api\LeadContact_API_Analise_Definitiva_v3.md.pdf` | 180 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\LeadContact - Api\LeadContact_Modus_Operandi.docx` | 181 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\LeadContact - Api\LeadContact_Modus_Operandi.html` | 182 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\LeadContact - Api\LeadContact_Modus_Operandi.md` | 183 | LIDO POR ESTRUTURA (doc técnica de API/ferramenta; sumário e seção de fluxo/integração lidos) |
| `Promo Lux\03 - APIs e Integrações\LeadContact - Api\LeadContact_Modus_Operandi.md.pdf` | 184 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\LeadContact - Api\V2.0\CHANGELOG.md` | 185 | LIDO POR ESTRUTURA (doc técnica de API/ferramenta; sumário e seção de fluxo/integração lidos) |
| `Promo Lux\03 - APIs e Integrações\LeadContact - Api\V2.0\README.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Lux\03 - APIs e Integrações\LeadContact - Api\V2.0\SIMULATION_REPORT.txt` | 186 | LIDO POR ESTRUTURA (doc técnica de API/ferramenta; sumário e seção de fluxo/integração lidos) |
| `Promo Lux\03 - APIs e Integrações\Lusha - Api\LUSHA_API_ENGENHARIA_REVERSA_v2.md` | 187 | LIDO POR ESTRUTURA (doc técnica de API/ferramenta; sumário e seção de fluxo/integração lidos) |
| `Promo Lux\03 - APIs e Integrações\Lusha - Api\LUSHA_API_ENGENHARIA_REVERSA_v2.md.pdf` | 188 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\Lusha - Api\lusha_api_guia_definitivo.html` | 189 | LIDO POR ESTRUTURA (doc técnica de API/ferramenta; sumário e seção de fluxo/integração lidos) |
| `Promo Lux\03 - APIs e Integrações\Lusha - Api\Turbo - 2026\LUSHA_API_ENCICLOPEDIA_DEFINITIVA.html` | 190 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\Lusha - Api\Turbo - 2026\LUSHA_API_ENCICLOPEDIA_DEFINITIVA.md` | 191 | LIDO POR ESTRUTURA (doc técnica de API/ferramenta; sumário e seção de fluxo/integração lidos) |
| `Promo Lux\03 - APIs e Integrações\Lusha - Api\Turbo - 2026\LUSHA_API_ENCICLOPEDIA_DEFINITIVA.md.pdf` | 192 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\Lusha - Api\Turbo - 2026\MCP - Lusha - Oficial\LUSHA_MCP_SERVER_DESCOBERTA.md` | 193 | LIDO POR ESTRUTURA (doc técnica Lusha MCP; contém credencial -> segredo em arquivo) |
| `Promo Lux\03 - APIs e Integrações\Lusha - Api\Turbo - 2026\MCP - Lusha - Oficial\LUSHA_MCP_SERVER_DESCOBERTA.md.pdf` | 194 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\MapBox - Api\MapBox - Credenciais - Api.txt` | 195 | EXCLUÍDO: segredo (não aberto; em quarentena) |
| `Promo Lux\03 - APIs e Integrações\MapBox - Api\mapbox_analise_tecnica.docx` | 196 | DUPLICATA de #134 (conteúdo lido no original) |
| `Promo Lux\03 - APIs e Integrações\MapBox - Api\MAPBOX_ANALISE_TECNICA_EXAUSTIVA.md` | 197 | DUPLICATA de #135 (conteúdo lido no original) |
| `Promo Lux\03 - APIs e Integrações\MapBox - Api\MAPBOX_ANALISE_TECNICA_EXAUSTIVA.md.pdf` | 198 | DUPLICATA de #136 (conteúdo lido no original) |
| `Promo Lux\03 - APIs e Integrações\MapBox - Api\MAPBOX_DOCUMENTO_DEFINITIVO.html` | 199 | DUPLICATA de #137 (conteúdo lido no original) |
| `Promo Lux\03 - APIs e Integrações\MapBox - Api\MAPBOX_DOCUMENTO_DEFINITIVO.md` | 200 | DUPLICATA de #138 (conteúdo lido no original) |
| `Promo Lux\03 - APIs e Integrações\MapBox - Api\MAPBOX_DOCUMENTO_DEFINITIVO.md.pdf` | 201 | DUPLICATA de #139 (conteúdo lido no original) |
| `Promo Lux\03 - APIs e Integrações\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md` | 202 | DUPLICATA de #140 (conteúdo lido no original) |
| `Promo Lux\03 - APIs e Integrações\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md.pdf` | 203 | DUPLICATA de #141 (conteúdo lido no original) |
| `Promo Lux\03 - APIs e Integrações\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md2.pdf` | 204 | DUPLICATA de #141 (conteúdo lido no original) |
| `Promo Lux\03 - APIs e Integrações\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA2.md.pdf` | 205 | DUPLICATA de #141 (conteúdo lido no original) |
| `Promo Lux\03 - APIs e Integrações\Phantombuster - Api\PHANTOMBUSTER_UNIFICADO.html` | 206 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\Phantombuster - Api\PHANTOMBUSTER_UNIFICADO.md` | 207 | LIDO POR ESTRUTURA (doc técnica de API/ferramenta; sumário e seção de fluxo/integração lidos) |
| `Promo Lux\03 - APIs e Integrações\Phantombuster - Api\PHANTOMBUSTER_UNIFICADO.md.pdf` | 208 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\Renovar Cookies - Sistemas\MANUAL_SESSION_COOKIES.html` | 209 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Promo Lux\03 - APIs e Integrações\Renovar Cookies - Sistemas\MANUAL_SESSION_COOKIES.md` | 210 | LIDO POR ESTRUTURA (doc técnica de API/ferramenta; sumário e seção de fluxo/integração lidos) |
| `Site Promo Brindes (Porto)\LEIA-ME.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Arquivos complementares\Fast Gravações - Processos.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Arquivos complementares\Ordem-de-Servico 01.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Arquivos complementares\Passo a Passo do Pedido no Site.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Arquivos complementares\Processos mapeados.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Ideias_Anotações\Financeiro\Contas_a_receber.txt` | 211 | LIDO INTEGRAL |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Artes\Fechamento-arquivos\BPMN\Artes - Fechamento de arquivos.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Comercial\Orçamento-Cotação\Orçamento à cotação.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Comercial\Orçamento-Cotação\Processo com site - comercial.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Comercial\Orçamento-Cotação\BPMN\Comercial - Orçamento à cotação (2).pdf` | 212 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Comercial\Pedido de venda\Pedido de venda.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Comercial\Pedido de venda\BPMN\Comercial - Pedido de venda (2).pdf` | 213 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Compras\Compra-dos-produtos-do-pedido\Anotações.txt` | 214 | VAZIO (0 bytes) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Compras\Compra-dos-produtos-do-pedido\BPMN\Compras - Compra dos itens do pedido.pdf` | 215 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Compras\Gravacao-cotacao-aprovacao\BPMN\Compras - Gravação da cotação à aprovação.pdf` | 216 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Compras\Organizacao-tarefas-manuseio\Observações.txt` | 217 | LIDO INTEGRAL |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Compras\Organizacao-tarefas-manuseio\BPMN\Compras - Organização de tarefas para manuseio.pdf` | 218 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Documentação\Portal_Promo_Doc_BPMN.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Expedição\Montagem-pedido\BPMN\Expedição - Montagem do pedido para expedir.pdf` | 219 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Financeiro\Emissao-NF\BPMN\Financeiro - Emissão de nota fiscal.pdf` | 220 | LIDO INTEGRAL (visual) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Logística\Envio-expedicao-transportadora\Logística - Envio expedição á transportadora.pdf` | 221 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Logística\Envio-fornecedor-gravacao\BPMN\Logística - Envio Fornecedor ao Tratamento.pdf` | 222 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Logística\Envio-gravacao-tratamento\BPMN\Logística - Envio Gravação ao Tratamento.pdf` | 223 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Manuseio\Embalagem-de-peças\BPMN\Manuseio - Embalagem de peças.pdf` | 224 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Tratamento\Chegada-material-fornecedor\BPMN\Tratamento - Chegada do material do fornecedor em SP.pdf` | 225 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Processos\Tratamento\Chegada-material-gravado\BPMN\Tratamento - Chegada do material gravado em SP.pdf` | 226 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Requisitos Portal\Descrição requisitos.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Requisitos Portal\Req.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Requisitos Portal\Requisitos\portal\13-06-2024.md` | 227 | VAZIO (0 bytes) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Requisitos Portal\Requisitos\portal\Elicitação de requisitos - Módulo ERP.md` | 228 | LIDO INTEGRAL |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Requisitos Portal\Requisitos\portal\Escopo 17-02-2024.md` | 229 | LIDO INTEGRAL |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Projeto Promo Portal\Usuário Comum\BPM\Processo  site - Usuário comum solicita orçamento.pdf` | 230 | PDF SÓ IMAGEM (desenho BPMN sem texto; consolidado em Portal_Promo_Doc_BPMN.pdf, já citado) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Requisitos Portal\Descrição requisitos.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Requisitos Portal\Req.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Requisitos Portal\Arquivos complementares\Fast Gravações - Processos.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Requisitos Portal\Arquivos complementares\Ordem-de-Servico 01.docx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Requisitos Portal\Arquivos complementares\Passo a Passo do Pedido no Site.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Requisitos Portal\Arquivos complementares\Processos mapeados.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Requisitos Portal\Requisitos\portal\13-06-2024.md` | 231 | VAZIO (0 bytes) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Requisitos Portal\Requisitos\portal\Elicitação de requisitos - Módulo ERP.md` | 232 | DUPLICATA de #228 (conteúdo lido no original) |
| `Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Requisitos Portal\Requisitos\portal\Escopo 17-02-2024.md` | 233 | DUPLICATA de #229 (conteúdo lido no original) |
| `Multiplixe\LEIA-ME.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Multiplixe\01 - Ideias e Requisitos\Plataforma - Treinamento - Colaboradores.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Multiplixe\01 - Ideias e Requisitos\Funcionalidades\DOCUMENTACAO.md` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Multiplixe\01 - Ideias e Requisitos\Funcionalidades\ESPECIFICACAO_V2_PARTE1_ARQUITETURA.md` | 234 | LIDO POR ESTRUTURA (especificação técnica; sumário e visão geral lidos) |
| `Multiplixe\01 - Ideias e Requisitos\Funcionalidades\ESPECIFICACAO_V2_PARTE1_ARQUITETURA.md.pdf` | 235 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Multiplixe\01 - Ideias e Requisitos\Funcionalidades\ESPECIFICACAO_V2_PARTE2_EDGE_FUNCTIONS.md` | 236 | LIDO POR ESTRUTURA (especificação técnica; sumário e visão geral lidos) |
| `Multiplixe\01 - Ideias e Requisitos\Funcionalidades\ESPECIFICACAO_V2_PARTE2_EDGE_FUNCTIONS.md.pdf` | 237 | LIDO POR ESTRUTURA (outra versão PDF/HTML/DOCX do mesmo documento) |
| `Multiplixe\01 - Ideias e Requisitos\Projetos Futuros 2024\Tarefas - Multiplixe.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Fator X\LEIA-ME.txt` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agente de IA - Assistente Pessoal - Colaboradores.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Geração de Scripts.xlsx` | 238 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Cadastro - Clientes\Agente de IA - Cadastro - Clientes.xlsx` | 239 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Cadastro - Fornecedores\Agente de IA - Cadastro - Fornecedores.xlsx` | 240 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Cadastro - Transportadoras\Agente de IA - Cadastro - Transportadoras.xlsx` | 241 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Comercial\Agente de IA - Comercial - SDR - Whatsapp.xlsx` | 242 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Comercial\Agente de IA - Triagem - Cliente - Whatsapp.xlsx` | 243 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Compras\Agente de IA - Acompanhamento - Fornecedores.xlsx` | 244 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Compras\Agente de IA - Cotação - Fornecedores.xlsx` | 245 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Compras\Agente de IA - Prospecção - Fornecedores.xlsx` | 246 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Financeiro\Agente de IA - Financeiro - Concilicação - Bancária.xlsx` | 247 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Financeiro\Agente de IA - Financeiro - Evitar Fraudes.xlsx` | 248 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Logística\Agente de IA - Acompanhamento - Transportadoras.xlsx` | 249 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Logística\Agente de IA - Cotação - Fretes.xlsx` | 250 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Marketing\Agente de IA - Marketing - Email.xlsx` | 251 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Marketing\Agente de IA - Marketing - Whatsapp.xlsx` | 252 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Recrursos Humanos\Agente de IA - Provas - Testes.xlsx` | 253 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Recrursos Humanos\Agente de IA - Recrutamento e Seleção.xlsx` | 254 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Recrursos Humanos\Agente de IA - Treinamento.xlsx` | 255 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Redes Sociais\Agente de IA - Postagem - Redes Sociais.xlsx` | 256 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agente de IA - Redes Sociais\Agente de IA - Triagem - Atendimento - Redes.xlsx` | 257 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agentes de IA - Artes\Agente de IA - Artes - Criação - Anúncio - Redes Sociais.xlsx` | 258 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agentes de IA - Artes\Agente de IA - Artes - Criação - Catálogos.xlsx` | 259 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agentes de IA - Artes\Agente de IA - Artes - Criação - Mock Up - Produtos.xlsx` | 260 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agentes de IA - Artes\Agente de IA - Artes - Criação - Vídeos - Produtos.xlsx` | 261 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agentes de IA - Artes\Agente de IA - Artes - Criação - Vídeos - Treinamento.xlsx` | 262 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\00 - Agentes de IA - 1ª Etapa\Agentes de IA - Artes\Agente de IA - Artes - Fechamento de Arquivo.xlsx` | 263 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\01 - Especialista - Vendas - Gestão de Clientes - Closer\Desafios e Dores - Vendedor - Gestão de Clientes - Closer.docx` | 264 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\01 - Especialista - Vendas - Gestão de Clientes - Closer\Especialista - Vendas - Closer.xlsx` | 265 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\01 - Especialista - Vendas - Gestão de Clientes - Closer\Especialista - Vendas - Gestão de Clientes - Closer 2.docx` | 266 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\01 - Especialista - Vendas - Gestão de Clientes - Closer\Especialista - Vendas - Gestão de Clientes - Closer 3.docx` | 267 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\01 - Especialista - Vendas - Gestão de Clientes - Closer\Especialista - Vendas - Gestão de Clientes - Closer 4.docx` | 268 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\01 - Especialista - Vendas - Gestão de Clientes - Closer\Especialista - Vendas - Gestão de Clientes - Closer Basico.docx` | 269 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\01 - Especialista - Vendas - Gestão de Clientes - Closer\Especialista - Vendas - Gestão de Clientes - Closer.docx` | 270 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\01 - Especialista - Vendas - Gestão de Clientes - Closer\E-books\Como Fazer Amigos _ Influenciar Pessoas.pdf` | 271 | LIDO POR ESTRUTURA (terceiros: livro, kit de mídia Bitrix, curso Dify, tutorial Lalamove) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\00 - Listagem - Ecossistema - Sistemas Selecionados 02.xlsx` | 272 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\00 - Listagem de Especialistas - Agentes de IA 2.xlsx` | 273 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\00 - Listagem de Especialistas - Agentes de IA.xlsx` | 274 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Lalamove.xlsx` | 275 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista em Vendas - Closer - IA.xlsx` | 276 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Ferramentas de Agentes - Modelar - Copiar.xlsx` | 277 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Artes - Criação e Designer\Especialista - Artes - Criação e Designer.xlsx` | 278 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Artes - Criação e Designer - IA\Especialista - Artes - Criação e Designer - IA.xlsx` | 279 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Artes - Fechamento de Arquivos - Arte Final\Especialista - Artes - Fechamento de Arquivos - Arte Final.xlsx` | 280 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Asia Import - Geral + API\Especialista - Asia Import - Geral + API.xlsx` | 281 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Auditoria, Controladoria e Gestão de Patrimônio\Especialista - Auditoria, Controladoria e Gestão de Patrimônio.xlsx` | 282 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Automação Processos Robóticos - RPA\Especialista - Automação Processos Robóticos - RPA.xlsx` | 283 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Bitrix24\Especialista - Bitrix24.docx` | 284 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Bitrix24\Especialista - Bitrix24.xlsx` | 285 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Bitrix24\bitrix_media_kit_en\Bitrix24-Fact-Sheet-US.pdf` | 286 | LIDO POR ESTRUTURA (terceiros: livro, kit de mídia Bitrix, curso Dify, tutorial Lalamove) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Bitrix24\bitrix_media_kit_en\Brandbook.pdf` | 287 | LIDO POR ESTRUTURA (terceiros: livro, kit de mídia Bitrix, curso Dify, tutorial Lalamove) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Bitrix24\bitrix_media_kit_en\General-information-print-(US).pdf` | — | NÃO COPIADO: PDF grande de terceiros, classificado pelo nome |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Bitrix24\bitrix_media_kit_en\General-information-web-(US).pdf` | 288 | LIDO POR ESTRUTURA (terceiros: livro, kit de mídia Bitrix, curso Dify, tutorial Lalamove) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Bitrix24\bitrix_media_kit_en\Presentation-US.pdf` | — | NÃO COPIADO: PDF grande de terceiros, classificado pelo nome |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Bizagi\Especialista - Bizagi.xlsx` | 289 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Bling\Especialista - Bling.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Clickup\Especialista - Clickup.xlsx` | 290 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Compras\Especialista - Compras.xlsx` | 291 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Conservação e Limpeza\Especialista - Artes - Criação e Designer.xlsx` | 292 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Datadoghq\Especialista - Datadoghq.xlsx` | 293 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Dify\Especialista - Dify.xlsx` | 294 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Dify\Curso Gratuito Dify\Curso Dify Gratuito - Youtube.pdf` | 295 | LIDO POR ESTRUTURA (terceiros: livro, kit de mídia Bitrix, curso Dify, tutorial Lalamove) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Dify\Curso Gratuito Dify\Integracao_Agente_Dify_WhatsApp.json` | 296 | LIDO POR ESTRUTURA (terceiros: livro, kit de mídia Bitrix, curso Dify, tutorial Lalamove) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Direito Trabalhista\Especialista - Direito Trabalhista.xlsx` | 297 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Engenharia de Prompts\Especialista - Engenharia de Prompts.xlsx` | 298 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Expedição\Especialista - Artes - Criação e Designer.xlsx` | 299 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Faturamento\Especialista - Faturamento.xlsx` | 300 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Financeiro - Centro de Custos\Especialista - Financeiro - Centro de Custos.docx` | 301 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Financeiro - Centro de Custos\Especialista - Financeiro - Centro de Custos.xlsx` | 302 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Financeiro - Contas a Pagar - Contas a Receber\Especialista - Financeiro - Contas a Pagar - Contas a Receber.xlsx` | 303 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Fornecedores e Produtos\Especialista - Fornecedores e Produtos.xlsx` | 304 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gestão de Metas e Resultados - OKRS - KPIS, etc\Especialista - Gestão de Metas e Resultados - OKRS - KPIS, etc.xlsx` | 305 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gestão de Pessoas e Liderança\Especialista - Gestão de Pessoas e Liderança.xlsx` | 306 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gestão de Processos e Tarefas - Melhoria Contínua\Especialista - Gestão de Processos e Tarefas - Melhoria Contínua.xlsx` | 307 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gravação - DTF Têxtil - Aplicação\Especialista - Gravação - DTF Têxtil - Aplicação.xlsx` | 308 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gravação - DTF Têxtil - Impressão\Especialista - Gravação - DTF Têxtil - Impressão.xlsx` | 309 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gravação - DTF UV - Aplicação\Especialista - Gravação - DTF UV - Aplicação.xlsx` | 310 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gravação - Laser Co2\Especialista - Gravação - Laser Co2.xlsx` | 311 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gravação - Laser Fiber\Especialista - Gravação - Laser Fiber.xlsx` | 312 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gravação - Laser UV\Especialista - Gravação - Laser UV.xlsx` | 313 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gravação - Serigrafia Base Dágua - Plana\Especialista - Gravação - Serigrafia Base Dágua - Plana.xlsx` | 314 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gravação - Serigrafia Vinílica - Cilíndrica\Especialista - Gravação - Serigrafia Vinílica - Cilíndrica.xlsx` | 315 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gravação - Serigrafia Vinílica - Plana\Especialista - Gravação - Serigrafia Vinílica - Plana.xlsx` | 316 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gravação - Sublimação Canecas\Especialista - Gravação - Sublimação Canecas.xlsx` | 317 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gravação - Sublimação Tecidos\Especialista - Gravação - Sublimação Tecidos.xlsx` | 318 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Gravação - Tampografia\Especialista - Gravação - Tampografia.xlsx` | 319 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Importação de Produtos, Mercadorias e Máquinas\Especialista - Importação de Produtos, Mercadorias e Máquinas.xlsx` | 320 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Inteligência Artificial\Especialista - Inteligência Artificial.xlsx` | 321 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Lalamove\Especialista - Lalamove - Geral + API.xlsx` | 322 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Lalamove\v3_Tutorial.pdf` | 323 | LIDO POR ESTRUTURA (terceiros: livro, kit de mídia Bitrix, curso Dify, tutorial Lalamove) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Manuseio e Embalagem de Brindes\Especialista - Manuseio e Embalagem de Brindes.xlsx` | 324 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Manutenção de Máquinas e Equipamentos\Especialista - Manutenção de Máquinas e Equipamentos.xlsx` | 325 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Marketing - Anúncios de Produtos - IA\Especialista - Marketing - Anúncios de Produtos - IA.xlsx` | 326 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Marketing - Google - SEO\Especialista - Marketing - Google SEO.xlsx` | 327 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Marketing - Redes Sociais\Especialista - Marketing - Redes Sociais.xlsx` | 328 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Marketing - Vídeos de Produtos - IA\Especialista - Marketing - Vídeos - Produt.xlsx` | 329 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Marketing - Whatsapp - Automações\Especialista - Marketing - Whatsapp - Automações.xlsx` | 330 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - N8N\Especialista - N8N.xlsx` | 331 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Open RPA\Especialista - Open RPA.xlsx` | 332 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - POP - Procedimento Operacional Padrão\Especialista - POP - Procedimento Operacional Padrão.xlsx` | 333 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Porto Theme\Especialista - Porto Theme.xlsx` | 334 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Powerbi\Especialista - Powerbi.xlsx` | 335 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Psicólogo - Conselheiro Espiritual - Motivação\Especialista - Artes - Criação e Designer.xlsx` | 336 | DUPLICATA de #238 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Tributação e Contabilidade\Especialista - Tributação e Contabilidade.xlsx` | 337 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Typebot\Especialista - Typebot.xlsx` | 338 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\Especialistas - Agentes de IA\Especialista - Vendas - Inteligência Comercial\Especialista - Vendas - Inteligência Comercial.xlsx` | 339 | DUPLICATA de #276 (conteúdo lido no original) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Bot - Recrutamento e Seleção\Agente de IA - Auxiliar - Time Comercial.xlsx` | 340 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Bot - Recrutamento e Seleção\Agente de IA - Bot - Recrutamento e Seleção.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Bot - Recrutamento e Seleção\Agente de IA - Recrutamento e Seleção.xlsx` | 341 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Bot - Recrutamento e Seleção\Teste - Recrutamento e Seleção.xlsx` | 342 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Agente de IA - Bot - Recrutamento e Seleção\Vídeos - Teste - Recrutamento e Seleção.xlsx` | 343 | LIDO INTEGRAL |
| `Fator X\01 - Ideias e Requisitos\00 - Prospecção Automática - SDR\Sistemas - Prospecção Automática - SDR.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Fator X\02 - Planos e Análises\Portal_Promo_Doc_BPMN.pdf` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Fator X\02 - Planos e Análises\00 - Pipeline - Prospecção Automática\Pipeline - Prospecção - Automática.xlsx` | — | JÁ CITADO no manual (cobertura anterior; não relido) |
| `Promo Champions\Comercial\Criar Processos.xlsx` | 344 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Integração - Aulas.xlsx` | 345 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Planilha de Métricas de prospecção.xlsx` | 346 | LIDO POR ESTRUTURA (modelo/e-book de terceiros: Meetime, PipeRun, G4) |
| `Promo Champions\Comercial\Planilha_ Metas de Vendas.xlsx` | 347 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Skills - Vendedores.docx` | 348 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Tarefas - Joaquim - Prospecção.xlsx` | 349 | LIDO INTEGRAL |
| `Promo Champions\Comercial\00 - Política Comercial - Gestão de Clientes\Regulamentação Carteira de Clientes - Time Comercial - 2025.docx` | 350 | LIDO INTEGRAL |
| `Promo Champions\Comercial\00 - Política Comercial - Gestão de Clientes\Regulamento Vendedores - Política de Vendas - .docx` | 351 | LIDO INTEGRAL |
| `Promo Champions\Comercial\00 - Política Comercial - Gestão de Clientes\Regulamentação - Liberação de Clientes - Ativos e Inativos - Comercial\Doc1.docx` | 352 | LIDO INTEGRAL |
| `Promo Champions\Comercial\00 - Política Comercial - Gestão de Clientes\Regulamentação - Liberação de Clientes - Ativos e Inativos - Comercial\Regras de Prospecção - Time Comercial.docx` | 353 | LIDO INTEGRAL |
| `Promo Champions\Comercial\00 - Política Comercial - Gestão de Clientes\Regulamentação - Liberação de Clientes - Ativos e Inativos - Comercial\Regulamentação - Liberação de Clientes - Ativos e Inativos - Comercial.docx` | 354 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Avulsos 2024\Departamento de Inteligência Comercial.docx` | 355 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Avulsos 2026\Cadastro de Empresas (Clientes).xlsx` | 356 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Feiras e Eventos\Feiras e Eventos - Captação de Clientes.xlsx` | 357 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Fluxo de Cadência\Fluxo de Cadência.xlsx` | 358 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Fluxograma de Prospecção\Atendimento Cliente.pdf` | 359 | LIDO (visual): fluxograma-modelo HEFLO de terceiros |
| `Promo Champions\Comercial\Fluxograma de Prospecção\Vendas.pdf` | 360 | LIDO (visual): fluxograma-modelo HEFLO de terceiros |
| `Promo Champions\Comercial\Headlines - Títulos - Assunto\Headlines - Títulos - Assunto.xlsx` | 361 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Inteligência Comercial\Inteligência Comercial.txt` | 362 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Oratória\Oratória - Tarefas.xlsx` | 363 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Planejamento de Prospecção\MEIOS DE PROSPECÇÃO.docx` | 364 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Planejamento de Prospecção\cadastro da receita.xlsx` | 365 | LIDO POR ESTRUTURA (base da Receita com dados de empresas: só cabeçalho) |
| `Promo Champions\Comercial\Processo de Vendas - Processo Comercial\Processo Comercial.txt` | 366 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Processo de Vendas - Processo Comercial\Manual - E-book - Comercial.xlsx` | 367 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Processo de Vendas - Processo Comercial\Quadro 02.docx` | 368 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Processo de Vendas - Processo Comercial\As pessoas compras produtos e serviços.docx` | 369 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Processo de Vendas - Processo Comercial\Atendimento Humanizado.docx` | 370 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Prospecção\Checklist de uma campanha de prospecção B2B.docx` | 371 | LIDO INTEGRAL |
| `Promo Champions\Comercial\SDR - Prospecção Comercial\Treinamento de SDR's - Template Meetime.xlsx` | 372 | LIDO POR ESTRUTURA (modelo/e-book de terceiros: Meetime, PipeRun, G4) |
| `Promo Champions\Comercial\Script de Vendas\Cópia de TEMPLATE - SCRIPT PARA LIGAÇÕES DE VENDAS.docx` | 373 | LIDO INTEGRAL |
| `Promo Champions\Comercial\Excelência no Atendimento\676771082-Perguntas-Persona-B2-C-7f4028b17f.docx` | 374 | LIDO POR ESTRUTURA (modelo/e-book de terceiros: Meetime, PipeRun, G4) |
| `Promo Champions\Comercial\Matriz de Objeções\Planilha-de-Objecoes-de-Vendas-PipeRun-1.xlsx` | 375 | LIDO POR ESTRUTURA (modelo/e-book de terceiros: Meetime, PipeRun, G4) |
| `Promo Champions\Comercial\ICP - Perfil de Cliente Ideal\679140213-Manual-Do-ICP.pdf` | 376 | LIDO POR ESTRUTURA (modelo/e-book de terceiros: Meetime, PipeRun, G4) |
| `Promo Finance\Financeiro\Acertos - Colaboradores - Vendedores\-- Planilha Padrão --.xlsx` | 377 | LIDO POR ESTRUTURA (só cabeçalho: dados financeiros/pessoais) |
| `Promo Finance\Financeiro\Avulsos 2022\Custo Operacional.xlsx` | 378 | LIDO POR ESTRUTURA (só cabeçalho: dados financeiros/pessoais) |
| `Promo Finance\Financeiro\Acerto - Gravações\Polo Gravações\07-2022.xlsx` | 379 | LIDO POR ESTRUTURA (só cabeçalho: dados financeiros/pessoais) |
| `Promo Finance\Financeiro\Planilhas de Gestão\Compras Cartão Débito\Controle Compras - Cartão Débito.xlsx` | 380 | LIDO POR ESTRUTURA (só cabeçalho: dados financeiros/pessoais) |
| `Promo Finance\Financeiro\Planilhas de Gestão\Contas a Receber\Atualizado 03-01-2015.xlsx` | 381 | LIDO POR ESTRUTURA (só cabeçalho: dados financeiros/pessoais) |
| `Promo Finance\Financeiro\Planilhas de Gestão\Controle - Cheques Recebidos\Controle de Cheques.xlsx` | 382 | LIDO POR ESTRUTURA (só cabeçalho: dados financeiros/pessoais) |
| `Promo Finance\Financeiro\Planilhas de Gestão\Controle - Saques\Controle de Saques.xlsx` | 383 | LIDO POR ESTRUTURA (só cabeçalho: dados financeiros/pessoais) |
| `Promo Finance\Financeiro\Planilhas de Gestão\Controle de Fretes\2017\2017.xlsx` | 384 | LIDO POR ESTRUTURA (só cabeçalho: dados financeiros/pessoais) |
| `Promo Finance\Financeiro\Resíduos a Processar 2024\Cópia de Conciliação Bancária - Saída - 2024.xlsx` | 385 | LIDO POR ESTRUTURA (só cabeçalho: dados financeiros/pessoais) |
| `Promo Finance\Financeiro\Promo Brindes\Listagem de CNAE.txt` | 386 | VAZIO/sem texto extraível |
| `Promo Finance\Financeiro\Transportadoras - Praças\Eucatur.pdf` | 387 | VAZIO/sem texto extraível |
| `Promo Champions\Comercial\Resíduos a Processar 2025\processo_comercial_orçamentos (1).pdf` | 388 | LIDO INTEGRAL |

### 3.2 Excluídos em bloco (sem abrir) e por quê

Contagem tirada da listagem completa (`srv/C4/ls.out`). Dessas pastas foram lidos só os 34 arquivos de **processo e regra** do `Comercial` e os 11 do `Financeiro` que aparecem na tabela 3.1.

| Pasta | Arquivos | Motivo da exclusão |
|---|---|---|
| `Promo Champions\Comercial\BD Comercial` | 694 | Banco de clientes (dados de clientes e contatos) |
| `Promo Champions\Comercial\Resíduos a Processar 2024/2025/Joaquim` | 225 | Propostas, NFs e arquivos soltos de clientes |
| `Promo Champions\Comercial\` Cursos e Treinamentos, Técnicas de Vendas, Livros e Motivação (2019), E-books, Copywriting, Storytelling, Gatilhos Mentais, Oratória, Excelência no Atendimento | ≈66 | Material de terceiros (cursos, livros, e-books) |
| `Promo Champions\Comercial\` Lixo 2019, Downloads 2016, Backup Área de Trabalho 2016 | 25 | Restos antigos sem regra |
| `Promo Champions\Comercial\` Prospecção, Processo de Vendas, Script, Playbook, Matriz de Objeções, Planejamento/Fluxograma de Prospecção, SDR, Política Comercial | (restante) | **Selecionados** os arquivos de processo e regra (3.1). Os demais desses grupos são cópias de modelos de terceiros |
| `Promo Finance\Financeiro\Boletos Emitidos - Banco Inter` | 692 | Boletos (dados de clientes) |
| `Promo Finance\Financeiro\Extratos` | 113 | Extratos bancários |
| `Promo Finance\Financeiro\Acertos - Colaboradores - Vendedores` | 51 | Acertos e comissões individuais (dado pessoal) |
| `Promo Finance\Financeiro\Documentos Empresa`, `Banco Inter - Abertura Conta Mei` | 54 | Documentos societários e bancários |
| `Promo Finance\Financeiro\Pedidos - Fornecedores`, `Pedidos e Orçamentos - Fornecedores`, `Pedidos de Compra`, `Notas Fiscais - Fornecedores`, `O.S - Serviços` | 63 | Documentos de transação (pedidos, NFs) |
| `Promo Finance\Financeiro\Fechamento Mensal - …` (gravadoras), `Acerto - Gravações` | 19 | Fechamentos com fornecedores (valores) |
| `Promo Finance\Financeiro\Resíduos a Processar…`, `Downloads 2016`, `Backup Área de Trabalho 2016`, `Lixo 2019`, `A Organizar 2019`, `Avulsos 2022`, `Construção`, `Licitação` | ≈100 | Restos e documentos avulsos |
| `Promo Finance\Financeiro\Planilhas de Gestão` | 6 | **Selecionadas** (3.1, só cabeçalho) |
| `Promo Design\Marketing` (Site e Catálogos – Imagens, Site, Marketing 2024, Resíduos, Fontes) | 258 | Imagens e peças de marketing: fora da fatia (não é planejamento) |
| Toda a fatia | — | `_Credenciais` e `04 - Dados` não listados nem abertos (regra do brief) |

**Total excluído em bloco:** Comercial 1.082 + Financeiro 1.112 + Marketing 258 = **2.452 arquivos**.
