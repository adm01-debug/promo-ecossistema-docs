# COB-C6 — Parte D: memórias do Claude da conta Adm01 (`~/Acervo-IA/memorias-claude/Adm01/`)

Fork D da cobertura C6. Só leitura. Comparação feita com `grep` em `~/projetos/_docs/ECOSSISTEMA/` (manual 1.1, capítulos, dossiês e anexos). Nenhum segredo copiado; nenhum dado pessoal além de nome e cargo.

## 1. Resumo

- **Arquivos na fatia:** 285 (1 memória geral, 2 de perfil/preferências, 3 tópicos, 20 áreas, 259 em 83 pastas de projeto).
- **Lidos integralmente:** 150 (inclui os 4 já lidos pela V5 e os 5 já citados por dossiês, relidos para conferir).
- **Lidos por estrutura:** 125 (memórias técnicas de infraestrutura, MCP, deploy, migração de banco, Evolution, Hermes, Zapp técnico: lida a descrição de cada arquivo e feita busca por termos de negócio — decid*, regra, vendedor, cliente, comercial, compras, pedido, prospec*, Lux, Singu, carteira, colaborador, motorista, fornecedor, aprova*; o que apareceu foi aberto e lido).
- **Excluídos:** 10 (3 pastas: dois casos jurídicos trabalhistas e um de saúde de pessoa).
- **Segredos encontrados (não copiados):** segredo em `projects/Auditoria de Bancos/index.md`, `projects/Auditoria de Bancos/overview.md` (tokens de MCP e PATs do Supabase), `projects/LALAMOVE - N8N - BITRIX24/overview.md` (segredo HMAC do webhook), `projects/LUX - SCRAPING/stack-and-endpoints.md` (segredo da API do worker de enriquecimento), `projects/MURILO - DEV JUNIOR/ways-of-working.md` (URL com token e Bearer do worker), `projects/SUPABASE - VISÃO - V2 - MCP/overview.md`.

**Os 5 achados mais importantes**
1. **C6-D-LUX** — as memórias detalham como a captação deveria funcionar: alvo (cooperativas, órgãos federais, empresas), **4 departamentos-alvo dos decisores** (Marketing/Comunicação, Compras/Suprimentos, Feiras e Eventos, RH), **cascata de fontes públicas grátis antes das pagas** (Receita/CNPJ, CAGED, vagas da Gupy, NF-e do Portal da Transparência, licitações do PNCP; depois BrightData/PhantomBuster), **sinais de compra** (vagas, seguidores em comum, compras públicas) e o bloqueio do LinkedIn a servidores. Nada disso está no manual.
2. **C6-D-02/03** — regras de cadastro e higiene do Singu que o manual não tem: checagem de duplicidade em 4 formas antes de inserir, papel cliente/fornecedor confirmado pelo dono, hierarquia Confederação → Central → Singular → PAC, padrão de nome das cooperativas, "o cadastro é a fonte; BCB e Receita só validam e enriquecem", lista de 30 campos de enriquecimento (inclui stakeholders, logo e cores da marca).
3. **C6-D-08** — regra de acesso ao banco único do Singu: o vendedor vê só a própria carteira; fornecedores e transportadoras ficam liberados; cada departamento vê o seu tipo de contato (DP → colaboradores, Compras → fornecedores, Logística → transportadoras). No Gifts, o vendedor vê só os próprios orçamentos.
4. **C6-D-10** — regra do Painel Financeiro que o Finance precisa herdar: **saldo a faturar e saldo a remeter são independentes** (NF de venda × NF de simples remessa) e os kits ficam separados por tipo de nota.
5. **C6-D-11** — decisões do dono para o ponto (DP V3 × AtecSoft/Henry): o colaborador só usa o DP V3; tudo o que é lançado no DP vai ao AtecSoft; quem bate no relógio bate só no relógio; **a assinatura do espelho continua no papel**; só supervisor e coordenador mudam a configuração do ponto. A ficha do DP V3 no manual lista "espelho assinado" como função do sistema.

## 2. Achados

### C6-D-LUX — O que as memórias acrescentam sobre a captação (Lux → Singu)
- **Tipo:** LACUNA (com 1 DIVERGÊNCIA HISTÓRICA).
- **Onde entra:** Parte 3, Fase 0, P01 (e P03 para os sinais); Parte 4.1 (Inteligência de Dados); Parte 5, Analista de Inteligência de Dados / LDR; Parte 6, ficha do Promo Lux V2 ("Funcionalidades" e "Entradas e saídas"); Parte 2.1 (Singu dono do cadastro). Regra nova do dono (06/12): o Lux absorve redes sociais e fontes públicas e **alimenta** o Singu; o Singu é o dono do cadastro.
- **O que as memórias dizem (caminhos exatos, em `~/Acervo-IA/memorias-claude/Adm01/projects/`):**
  - `LUX - SCRAPING/overview.md` (mar/2026, "PB Lead Intelligence"): objetivo é achar **grandes compradores de brindes**; segmentos-alvo: **cooperativas (Sicredi, Sicoob, Cresol), órgãos federais e empresas**; **departamentos-alvo dos decisores: Marketing/Comunicação, Compras/Suprimentos, Feiras e Eventos, RH/Gente & Gestão**; teste real: 48 stakeholders da Cresol gravados; "Bitrix24 fora do escopo — tudo vai direto ao Supabase".
  - `LUX - SCRAPING/stack-and-endpoints.md`: **enriquecimento em cascata** — primeiro fontes públicas grátis (CAGED, Receita Federal/CNPJ, Gupy, Portal da Transparência, PNCP), depois pagas (BrightData, PhantomBuster); tabelas `enriched_contacts` (sem repetir pelo endereço do LinkedIn), `enrichment_log`, `company_email_patterns` (padrão de e-mail por empresa), `api_usage` (consumo). Busca na web por Serper/SerpAPI/Google.
  - `LUX - SCRAPING/learnings.md`: **o LinkedIn bloqueia qualquer IP de servidor** (Cloudflare, VPS, datacenter); o enriquecimento do LinkedIn só funciona pela extensão no navegador do usuário, por túnel do PC ou pelo PhantomBuster (IPs residenciais). Vagas da Gupy saem do bloco `__NEXT_DATA__` da página. O **CAGED não traz nome nem CPF** — dá CNPJ + ocupação (CBO) como "molde" e o LinkedIn identifica a pessoa. **Portal da Transparência:** o download mensal das NF-e federais (sem chave) mostra fornecedor, comprador e item — serve para achar órgãos que compram brindes. **Sinal:** seguir em comum (LinkedIn/Instagram) vale mais que curtida ou comentário.
  - `GOOGLE - PLACE - RASPAGEM - PROJETO PROMO/gmaps-promo.md` e `learnings-and-approach.md`: "Gmaps | Promo — Prospecção Inteligente": raspador do Google Maps na VPS (imagem `gosom/google-maps-scraper` + extensão de redes sociais), **42 campos por empresa (34 + 8 redes sociais, com WhatsApp extraído do site)**, e-mail achado em ~75% dos casos; painel React de 4 telas (Nova busca, Jobs, Resultados, Configurações) embutido no Bitrix; o lead ia ao Bitrix com origem `SOURCE_DESCRIPTION = "Gmaps | Promo"`; endereço HTTPS `gmaps.atomicabr.com.br` dependia de registro DNS (pendente na época); decisão: tudo próprio, sem Lovable.
  - `ANÁLISE - API - PHANTOMBUSTER/overview.md`: conta com 1 agente ativo **"LinkedIn Search - Sicoob" (120 empresas)**; alvo de integração n8n + Bitrix.
  - `ANÁLISE - API - LEADCONTACT/overview.md` e `findings-and-learnings.md`: login só por código enviado por e-mail (sem senha) — a sessão é **semiautomática: uma pessoa digita o código de tempos em tempos**; a extensão usa a sessão do LinkedIn do próprio usuário; o Claude **recusou** construir ferramenta automática de coleta pelo cookie do LinkedIn (análise e documentação sim; ferramenta operacional não); decisão aberta: qual banco usar.
  - `ANÁLISE - API - COMTELE/*`: API de SMS estudada para n8n + Bitrix; cuidado: dois endpoints "listar" **criam** registros.
  - `BANCO DE DADOS  - SUPABASE - EMPRESAS/*` e `LOVABLE MCP - SINGU/*`: ver C6-D-03; o Singu tinha um módulo "Lux Intelligence" (`lux_intelligence`, por `entity_id` + `entity_type`) e um "CNPJ Cache" marcados como "não usados, avaliar"; 46% dos contatos sem empresa ligada.
- **Comparação com o manual:** P01 (linha 588) e a ficha do Lux (linhas 1584–1660) citam CNPJá, LinkedIn, Instagram, Google Maps, Lusha, Apollo e LeadContact, mas **não** citam os segmentos-alvo, os departamentos-alvo, CAGED, Gupy, Portal da Transparência, PNCP, a cascata grátis→pago, o bloqueio do LinkedIn a servidor, a sessão semiautomática do LeadContact nem os sinais de compra (`grep -i "Gupy\|CAGED\|Transparência\|PNCP"` no manual: vazio). O manual chama o raspador de "Omkar" (linha 4065; dossiê Lux §216); a memória diz imagem `gosom/google-maps-scraper` — **NÃO VERIFICADO** qual roda hoje (não consultei a VPS).
- **Divergência histórica:** em mar/2026 o desenho do Lux era "Bitrix fora; tudo vai ao Supabase do Lux"; o Gmaps mandava o lead ao Bitrix. O que vale é a regra do dono de 06/12 e a DD-03: **o Lux alimenta o Singu**, que é o dono; o Bitrix será desligado.
- **Texto pronto para colar:**

  **Parte 3, P01 — acrescentar ao "O que acontece":**
  > **Fontes e ordem (regra do dono de 06/12: o Lux só alimenta; o Singu é o dono do cadastro).** O Lux busca primeiro em fontes públicas e gratuitas e só depois nas pagas: (1) Receita Federal/CNPJá — razão social, CNAE, porte, sócios, endereço; (2) Google Maps (raspador próprio na VPS) — telefone, site, WhatsApp e até 8 redes sociais por empresa (e-mail em ~3 de cada 4); (3) sites e redes sociais (Instagram, LinkedIn); (4) sinais públicos de compra: vagas abertas na Gupy, compras de órgãos federais no Portal da Transparência (NF-e) e no PNCP (licitações), e o CAGED (contratações por ocupação, sem nome); (5) só no fim, serviços pagos de decisores (Lusha, Apollo, LeadContact, PhantomBuster, BrightData), com controle de consumo. **Alvos:** cooperativas de crédito (Sicoob, Sicredi, Cresol), órgãos públicos federais e empresas do ICP. **Decisores buscados em cada empresa:** Marketing/Comunicação, Compras/Suprimentos, Feiras e Eventos e RH/Gente & Gestão. **O que chega ao Singu:** empresa (CNPJ, razão social, nome fantasia, CNAE/ramo, porte, endereço, site, redes, logo e cores da marca quando houver) com papel "cliente não ativado", nota ICP e origem da informação; contatos/stakeholders (nome, cargo, departamento, e-mail, telefone/WhatsApp, LinkedIn) ligados à empresa; sinais de compra com data e fonte. O Singu checa duplicidade antes de gravar (ver C6-D-02) e coloca a empresa no rodízio (P02).
  > **Limites técnicos conhecidos:** o LinkedIn bloqueia buscas feitas de servidores; o enriquecimento do LinkedIn só roda pela extensão no navegador de quem opera o Lux ou por serviço com IP residencial. O LeadContact exige que uma pessoa digite, de tempos em tempos, o código enviado por e-mail.
  > **LGPD e termos de uso:** guardar só dado profissional (nome, cargo, contato de trabalho) e a fonte de cada dado; não coletar dado sensível (V5-38); não automatizar coleta com a sessão (cookie) de LinkedIn de pessoa — usar a extensão do próprio operador ou serviço contratado; dados do CAGED e do Portal da Transparência são públicos e não trazem nome nem CPF.

  **Parte 4.1 e Parte 5 (Analista de Inteligência de Dados / LDR) — acrescentar:**
  > Rotina: escolher segmento e região → rodar busca no Lux (Google Maps, CNPJ, sinais públicos) → conferir nota ICP → buscar os 4 decisores-alvo (Marketing, Compras, Eventos, RH) → validar e enviar ao Singu. Quem opera: só a Inteligência Comercial e o coordenador comercial (RN-27). Meta e cota de consumo das fontes pagas por mês: **[A DEFINIR pelo dono]**.

  **Parte 6, ficha do Promo Lux V2 — tabela "Entradas e saídas", linha nova:**
  > | Entra | Fontes públicas de sinal de compra: Gupy (vagas), Portal da Transparência (NF-e federais, download mensal), PNCP (licitações), CAGED/RAIS (Base dos Dados) | Empresas que estão contratando ou comprando brindes | download/raspagem | [A CONSTRUIR] — só estudo de mar/2026 (memória `LUX - SCRAPING`) |

  **Parte 2.1, linha do Singu — acrescentar:**
  > O Lux, o raspador do Google Maps e os serviços de decisores **não guardam cadastro próprio definitivo**: o que encontram vai ao Singu, com a fonte de cada dado. A tabela `companies` própria do Lux é área de trabalho até a ponte LX-01 existir.

### C6-D-02 — Procedimento de cadastro de empresa e checagem de duplicidade
- **Tipo:** LACUNA.
- **Onde entra:** Parte 3, P01 (gravação no Singu) e ficha do Singu V2 (lacuna SI-07, trava de CNPJ repetido); Parte 5, Analista de Inteligência de Dados.
- **O que diz:** `projects/MURILO - DEV JUNIOR/ways-of-working.md` — fluxo usado no cadastro do CRM: o dono informa site e/ou CNPJ → pesquisa (CNPJá aberto por CNPJ; por nome, sites agregadores e depois CNPJá) → **checagem de duplicidade sempre antes de inserir, em 4 formas ao mesmo tempo: CNPJ com pontuação, CNPJ só com números, nome no CRM parecido e razão social parecida** (o CNPJ está gravado de jeitos diferentes) → **marcar se é cliente e/ou fornecedor só com confirmação do dono** → gravar. Empresa baixada por **incorporação**: olhar o motivo da baixa. Rede de empresas: pelos sócios no CNPJá. Natureza jurídica gravada pelo código.
- **Comparação:** o manual exige a trava de CNPJ (SI-07) mas não descreve o critério; não há "duplicidade" com essas regras no manual.
- **Texto pronto para colar (P01 / ficha do Singu, lacuna SI-07):**
  > **Critério da checagem de duplicidade (antes de gravar qualquer empresa):** procurar ao mesmo tempo pelo CNPJ com e sem pontuação, pelo nome comercial parecido e pela razão social parecida. Achou: não grava; mostra a empresa existente. CNPJ baixado por incorporação: cadastrar a empresa que incorporou e registrar a ligação. O papel (cliente, fornecedor, transportadora) é confirmado por quem cadastra, nunca deduzido. A trava no banco (índice único pelo CNPJ só com números) vem junto.

### C6-D-03 — Cooperativas: hierarquia, regras de higiene e campos de enriquecimento
- **Tipo:** LACUNA (MELHORIA para DD-38).
- **Onde entra:** Parte 2.1 (Singu dono de clientes); ficha do Singu V2; P01; DD-38 (logo, cores e manual de marca no Singu).
- **O que diz:** `projects/BANCO DE DADOS  - SUPABASE - EMPRESAS/overview.md` e `ways-of-working.md`:
  - Hierarquia **Confederação → Centrais → Singulares → PACs**; Sicoob: 14 centrais, 323 singulares, ~4.400 PACs (mar/2026); Sicredi: centrais remapeadas, ~2.570 PACs corrigidos.
  - **Regra Sicoob:** o cadastro (`companies`) é a **única** fonte; tabelas de carga (BCB, portal, site) não servem de referência; **BCB e Receita só validam e enriquecem** o que já está no cadastro.
  - Nome padrão: `nome fantasia (começa com "Sicoob") - número da cooperativa`; o nome é validado no **site oficial de cada cooperativa** (o portal erra muito).
  - **Regra Sicredi — campos de enriquecimento por registro:** nome no CRM, nome fantasia, razão social, endereço normalizado com código IBGE, telefone fixo e celular, e-mail, site, Instagram, LinkedIn, coordenadas, vínculo com confederação/central/singular, **stakeholders (Compras/Marketing/RH)**, grupo econômico, ramo de atividade, CNAEs, CNPJ, **logo, cores da marca**, nicho do cliente, data de fundação, Google Maps e Place ID. Fonte: BCB em tempo real + site oficial.
  - `topics/recent-work.md`: 650 registros Sicoob sem tipo eram clientes externos e foram apagados; logo das cooperativas a 100%.
- **Comparação:** o manual cita a cadeia "confederação → central → singular → PAC" só como tela do Singu (linha 1514) e no Brindes Sicoob; não tem as regras de fonte nem a lista de campos. `grep "Confedera"` no manual: só a linha 1514.
- **Texto pronto para colar (ficha do Singu, "Regras do cadastro"):**
  > **Cooperativas de crédito (Sicoob, Sicredi, Cresol):** cadastradas em 4 níveis — Confederação → Central → Singular → PAC (posto) —, cada nível ligado ao de cima. O cadastro do Singu é a fonte; o Banco Central (BCB) e a Receita só servem para validar e completar. O nome segue o padrão "Sicoob/Sicredi <nome> - <número da cooperativa>", conferido no site oficial da cooperativa. Campos a completar em cada unidade: razão social, nome fantasia, CNPJ, CNAE, endereço com código IBGE, telefones, e-mail, site, Instagram, LinkedIn, coordenadas e Place ID do Google, grupo econômico, ramo, nicho, data de fundação, **logo e cores da marca (DD-38)** e os stakeholders de Compras, Marketing e RH.

### C6-D-08 — Quem vê o quê no cadastro único do Singu e nos orçamentos
- **Tipo:** LACUNA.
- **Onde entra:** Parte 2.1 (Singu) e Parte 2.4 (como um sistema lê do dono); P02; ficha do Singu; ficha do Gifts.
- **O que diz:** `projects/ZAPP WEB V2 - REDESIGN/areas/banco-unico-singu.md`: "um único banco, o Singu (Gestão de Clientes)"; **"vendedores veem só empresas e contatos da própria carteira; fornecedores liberados e transportadoras liberadas"**; **"departamentos caso a caso: Departamento Pessoal acessa contatos dos colaboradores, Compras os fornecedores, Logística as transportadoras"**. `projects/DEPLOY OFICIAL - PROMO GIFTS/overview.md`: no Gifts, "o vendedor vê só os próprios orçamentos" (regra de acesso por vendedor, Onda 18).
- **Comparação:** o manual tem "ninguém vê a carteira do outro" (P02) e registra que hoje o vendedor não vê a própria carteira (linha 1550), mas **não** tem a regra de fornecedores/transportadoras liberados nem o acesso por departamento (`grep "fornecedores liberados"`: vazio). No Gifts, a regra "só os próprios orçamentos" não aparece.
- **Texto pronto para colar (Parte 2.1, depois da tabela dos donos):**
  > **Quem vê o quê no Singu (regra do dono):** o vendedor vê só as empresas e contatos da própria carteira; fornecedores e transportadoras ficam visíveis para todos os que trabalham com eles. Cada departamento vê o seu tipo de contato: Departamento Pessoal → colaboradores; Compras → fornecedores; Logística → transportadoras. No Gifts, cada vendedor vê só os próprios orçamentos; coordenação e diretoria veem todos.

### C6-D-10 — Faturamento × remessa: saldos independentes e kits separados por tipo de nota
- **Tipo:** LACUNA.
- **Onde entra:** Parte 3, P36 (documento fiscal) e quadro "Remessa + venda após a entrega" (linha 670); Parte 4, Financeiro – Faturamento; ficha do Finance (regras a absorver do Painel Financeiro, plano-D30).
- **O que diz:** `projects/Emissao de Nota Simples Remessa Via painel cotacao e financeiro/schema-and-query-gotchas.md`: "**saldo de faturamento e saldo de remessa são independentes** — faturamento conta só NF de venda, remessa conta só simples remessa (pode-se enviar 50 e ainda faltar 50 para enviar; faturar os 50 enviados e restar 50 a faturar)"; "**kits** podem existir na NF de faturamento e na de remessa e ficam separados por tipo de nota; nunca misturar". Também: NF com número do Bling = automática; sem = manual. Remessa com erro é reemitida reaproveitando a mesma NF (sem criar outra).
- **Comparação:** o manual descreve o modo "remessa + venda após a entrega" e "faturar parcial" (plano-D17), mas não diz que os dois saldos andam separados (`grep "saldo de remessa\|tipo_nota"`: vazio).
- **Texto pronto para colar (P36, depois do quadro dos modos fiscais):**
  > **Dois saldos por pedido (regra do Painel Financeiro que o Finance herda):** "a remeter" conta só as NF de simples remessa; "a faturar" conta só as NF de venda. Exemplo: de 100 peças, 50 saem com remessa (faltam 50 a remeter); depois faturam-se as 50 entregues (faltam 50 a faturar). Kits aparecem nos dois tipos de nota e são controlados separadamente por tipo. NF de remessa rejeitada é reemitida sobre o mesmo registro, sem criar outra.

### C6-D-11 — Ponto: decisões do dono para DP V3 × AtecSoft/Henry
- **Tipo:** CONTRADIÇÃO (espelho) + LACUNA (demais).
- **Onde entra:** ficha do DP V3 (Parte 6, linhas 2531–2613); Parte 4, Departamento Pessoal; Parte 5, Analista de DP.
- **O que diz:** `projects/DEPARTAMENTO PESSOAL V3 - INTEGRAÇÃO - PONTO ATEC SOFWARE - HENRY/areas/departamento-pessoal-v3.md` e `areas/departamento-pessoal-v3.md`:
  - integração de mão dupla: atestado, férias, afastamento/licença, folga/abono, admissão e desligamento lançados no DP V3 vão ao AtecSoft — **"é como se o AtecSoft não existisse; os colaboradores usam apenas o DP V3"**;
  - **quem bate no relógio Henry bate só no relógio** (não pelo app nem pelo quiosque do DP V3);
  - **a assinatura do espelho no fim do mês continua no papel; o sistema só mostra e calcula**;
  - hoje: no fim do mês uma pessoa do DP imprime, colhe as assinaturas e passa à contabilidade;
  - só **supervisor e coordenador** mudam a configuração de ponto (papéis criados para isso);
  - DP V3 e Finance devem cobrir tudo; a empresa envia à contabilidade o que for preciso;
  - o coletor nos dois PCs é instalado pelo técnico de TI;
  - mensagens aos colaboradores: pelo Zapp e por SMS.
- **Comparação:** o manual tem o registro legal no AtecSoft/Henry, a leitura das batidas e a mão dupla "[PLANEJADO]" (dossiê DP §6.3). **Contradição:** a ficha lista "espelho assinado" e o dossiê tem a tabela `ponto_espelhos_assinados`, enquanto a decisão do dono manda a assinatura ficar no papel. Não aparecem: "quem bate no relógio não bate pelo app/quiosque", "colaborador não vê o AtecSoft", a regra de quem configura o ponto e o aviso por SMS.
- **Texto pronto para colar (ficha do DP V3, "Papel"):**
  > **Decisões do dono para o ponto:** o colaborador usa só o DP V3; tudo o que é lançado nele (atestado, férias, afastamento, folga/abono, admissão, desligamento) é enviado ao AtecSoft, que continua como registro legal. Quem bate no relógio Henry bate só no relógio — o app e o quiosque do DP V3 não registram ponto dessas pessoas. **A assinatura do espelho mensal continua em papel**; o DP V3 mostra e calcula (a assinatura eletrônica do espelho fica desligada até o dono decidir outra coisa). Só supervisor e coordenador alteram a configuração do ponto. Avisos aos colaboradores saem pelo Zapp e, na falta do WhatsApp, por SMS.

### C6-D-09 — Provedor de SMS: três escolhas diferentes
- **Tipo:** CONTRADIÇÃO (decisão pendente).
- **Onde entra:** Parte 7 (integrações externas) e Parte 10 (decisões do dono).
- **O que diz:** `projects/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/areas/promo-supply-v2.md`: "provedor de SMS escolhido: **SMSDev**"; Supply usa o Zapp para fornecedores e motoristas + SMS. `projects/LALAMOVE V2 - INTEGRAÇÃO - LALAMOVE/areas/lalamove-v2.md` (22/11): Lalamove V2 usa o Zapp para motoristas e "uma API de SMS". DP V3: Zapp + "API de SMS". `projects/ANÁLISE - API - COMTELE/*`: Comtele estudada para n8n + Bitrix.
- **Comparação:** manual: Zapp → SMSDev (linha 4139); Lalamove → Comtele/Zenvia/Twilio (linhas 3991, 4365); Singu → edge Comtele (4110).
- **Texto pronto para colar (Parte 10, decisões pendentes):**
  > **SMS de reserva:** o Supply registrou o SMSDev como provedor escolhido; o Lalamove tem código para Comtele/Zenvia/Twilio; o Singu tem uma edge da Comtele. Sugestão: um provedor só, contratado no Zapp (que já tem o SMSDev previsto), e todos os sistemas pedem o SMS ao Zapp, como pedem o WhatsApp.

### C6-D-15 — Transportadoras: limites de contrato e conferência de peso
- **Tipo:** LACUNA.
- **Onde entra:** Parte 3, P35 (cotar frete final) e P39/P36 (despacho); Parte 4.7 Logística; ficha do Loggi.
- **O que diz:**
  - `projects/TOTAL EXPRESS - API/overview.md` e `api-notes.md`: contrato **em nome da Levai Logística**; só o serviço **Expresso (EXP)**, com **limite de 10 kg por envio** — carga maior precisa ser cotada por volume; o serviço Standard (vários volumes num pedido, mais barato por kg) **não está contratado**; peso cubado = A×L×P/6000 e vale o maior entre real e cubado.
  - `projects/ANÁLISE - API - MELHOR ENVIO/learnings-and-workflow.md`: **~80% dos envios com divergência de peso**, com casos de cobrança a mais.
  - `projects/BRASPRESS - MCP/*`: **solicitar, agendar e cancelar coleta não dá para automatizar** (reCAPTCHA no portal) — fica manual; o comprovante com o nome do recebedor é serviço pago; o rastreio público mostra o recebedor anonimizado.
  - `projects/MCP - SSW TRANSPORTES/overview.md`: base de 1.860 transportadoras e 13.977 filiais (SSW), mercado muito pulverizado.
- **Comparação:** o manual cita Total Express, Braspress e Melhor Envio na cotação (P35), mas não o limite de 10 kg, a falta do Standard, a empresa contratante, a regra do peso cubado nem a divergência de peso (`grep "Levai"`: vazio).
- **Texto pronto para colar (P35):**
  > **Limites conhecidos das transportadoras:** Total Express — contrato em nome da Levai Logística, só serviço Expresso, até 10 kg por envio (acima disso, cotar por volume ou contratar o Standard — decisão do dono). Peso considerado: o maior entre o real e o cubado (A×L×P/6000). Melhor Envio — cerca de 80% dos envios tiveram peso divergente e cobrança a mais: o romaneio precisa trazer peso e medidas conferidos na balança antes da cotação final, e a fatura do frete é conferida contra o romaneio. Braspress — a coleta é pedida à mão no portal (não automatizável).

### C6-D-17 — E-mail da empresa: autenticação do domínio
- **Tipo:** LACUNA (menor).
- **Onde entra:** Parte 7 (Zapp e Fuxico como saída de e-mail); Parte 9 (o que falta para ligar envios).
- **O que diz:** `projects/EMAIL - ANTI SPAM/email-authentication.md`: o DNS de promobrindes.com.br é cuidado por **fornecedor terceirizado** (o dono não tem acesso direto); DKIM gerado no Google Workspace; DMARC em `p=none` (monitorar 2 semanas → `quarantine` → `reject`); **SPF cobre só o Google** — se Bitrix, n8n ou outro serviço mandar e-mail com o domínio, precisa entrar no SPF.
- **Comparação:** o manual não fala de SPF/DKIM/DMARC (só dossiês Fuxico e Lux).
- **Texto pronto para colar (Parte 7, e-mail):**
  > **Antes de qualquer sistema mandar e-mail com o domínio promobrindes.com.br** (Zapp, Champions, Finance, Lux, Resend): incluir o serviço no SPF e assinar com DKIM, pedindo a mudança ao fornecedor que cuida do DNS. Situação registrada: DKIM do Google ativo, DMARC em monitoramento, SPF só com o Google.

### C6-D-16 — Gifts: decisões antigas "travadas" que o plano de 26/11 mudou
- **Tipo:** DIVERGÊNCIA HISTÓRICA.
- **Onde entra:** ficha do Gifts V4; P13/P17 e DD-20.
- **O que diz:** `projects/DEPLOY OFICIAL - PROMO GIFTS/architecture-and-technical-learnings.md`, "Locked architecture decisions": "o Gifts é **só orçamento** — sem pedido e sem gestão de cliente"; "os dados do cliente no orçamento são **fotografia**, não referência"; "**não existe orçamento aprovado** — orçamento vira só PDF".
- **Comparação:** os dois primeiros batem com o manual (Gifts não é dono de pedido nem de cliente; "fotografia do documento", linha 392). O terceiro foi superado: pelo plano de 26/11 e a DD-20, a aprovação do cliente é registrada (no Champions).
- **Texto pronto para colar (ficha do Gifts, "Divergências"):**
  > Divergência histórica: a regra antiga do Gifts "não existe orçamento aprovado; orçamento vira só PDF" foi superada pela DD-20 — a aprovação do cliente é registrada no Champions; o Gifts continua só orçamento, com os dados do cliente guardados como fotografia.

### C6-D-18 — Lalamove: aviso de motorista perto da coleta
- **Tipo:** LACUNA (menor).
- **Onde entra:** ficha do Lalamove V2; P26/P27.
- **O que diz:** `projects/LALAMOVE V2 - INTEGRAÇÃO - LALAMOVE/areas/lalamove-v2.md` (decisão de 21/11): o sistema terá Google Maps **e** Mapbox, com escolha do provedor ativo pelo custo; **uso prioritário: avisar o responsável pela coleta quando o motorista estiver perto**; a posição em tempo real vem da sessão do portal da Lalamove.
- **Comparação:** a ficha tem a camada de mapas com Mapbox/Google e orçamento (dossiê Lalamove linhas 137, 295, 461), mas não o aviso de proximidade (`grep "perto"` no dossiê: vazio).
- **Texto pronto para colar (ficha do Lalamove V2):**
  > Uso prioritário dos mapas (decisão do dono, 21/11): avisar pelo Zapp o responsável pela coleta quando o motorista estiver chegando ao local. **[A CONSTRUIR]** — NÃO VERIFICADO no código.

### C6-D-12 — Teletrabalho
- **Tipo:** LACUNA (menor).
- **Onde entra:** ficha do DP V3 (contratos/admissão).
- **O que diz:** `projects/DANILA/labor-law-practices.md`: em trabalho em casa, o **termo aditivo de teletrabalho** (CLT art. 75-C e 62, III) dispensa o controle de jornada; controle de horário "na prática" desfaz o acordo; conferir o CNPJ da empresa certa nos modelos.
- **Texto pronto para colar (ficha do DP V3):**
  > Colaborador em teletrabalho: admissão com termo aditivo (CLT art. 75-C e 62, III) e sem controle de jornada; o DP V3 não deve cobrar batida de ponto dessa pessoa.

### C6-D-19 — Conferido e certo (sem mudança)
- Talk X (campanhas: público, A/B, opt-out, agendamento, limite diário; 0 campanha real) e Multiplix (filtro por papel/ramo/UF) — manual linhas 1698–1699 batem com `ZAPP WEB V2 - REDESIGN/areas/talkx-campanhas-redesign.md` e `multiplix.md`. A memória acrescenta só detalhe técnico (janela de envio com pausa automática, pausa se a conexão cair, até 3 tentativas, links rastreáveis).
- Catálogo do Supply vem do Gifts para todos os fornecedores; XBZ sem n8n nem Bitrix (`PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/areas/promo-supply-v2.md`) — coerente com a Parte 2.
- Taxonomia oficial de 24 grupos da planilha "00 - Departamentos - Promo Brindes" (`DEPARTAMENTOS E SISTEMAS - PROMO BRINDES/overview.md`) — já na Parte 4.0. **Divergência histórica:** essa memória diz "Bitrix24 excluído da documentação de sistemas"; o manual tem a Parte 8 (Bitrix) porque o Bitrix ainda sustenta o processo até ser desligado — não é erro.
- Rodízio do Singu (`SINGU/areas/singu-rodizio.md`) — já usado pela V5.
- Preferências do dono (`preferences.md`, `topics/communication.md`, ways-of-working dos projetos): executar de ponta a ponta, "APROVADO" = executar, 3 próximos passos em menu, simular antes de mudar banco — já estão em `~/REGRAS-DOS-AGENTES.md`; não são conteúdo do manual.

## 3. Lista completa dos arquivos da fatia (prova de cobertura)

Caminhos relativos a `~/Acervo-IA/memorias-claude/Adm01/`.

| Arquivo | Situação |
|---|---|
| `MEMORIA-GERAL.md` | lido integralmente |
| `areas/bitrix24-platform.md` | lido integralmente |
| `areas/departamento-pessoal-v2.md` | lido integralmente |
| `areas/departamento-pessoal-v3.md` | lido integralmente (já citado por dossiê) |
| `areas/e2e-test-users.md` | lido integralmente (curto; técnico) |
| `areas/evolution-api-stack.md` | lido integralmente (curto; técnico) |
| `areas/fast-gravacoes-v2.md` | lido integralmente |
| `areas/fator-x-v2.md` | lido integralmente (já citado por dossiê) |
| `areas/hermes-agent.md` | lido integralmente (curto; técnico) |
| `areas/loggi-flow-v2.md` | lido integralmente (já lido pela V5; relido) |
| `areas/promo-brindes-v1.md` | lido integralmente (já citado por dossiê) |
| `areas/promo-finance-v2.md` | lido integralmente (já lido pela V5; relido) |
| `areas/promo-gifts-v4.md` | lido integralmente (já lido pela V5; relido) |
| `areas/schema-decoupling-evo-zapp.md` | lido integralmente (curto; técnico) |
| `areas/self-hosted-infrastructure.md` | lido integralmente (curto; técnico) |
| `areas/singu-v2.md` | lido integralmente (já citado por dossiê) |
| `areas/supabase-orgs.md` | lido integralmente (curto; técnico) |
| `areas/vercel.md` | lido integralmente (curto; técnico) |
| `areas/zapp-web-v2-hostinger-migration.md` | lido integralmente (curto; técnico) |
| `areas/zapp-web-v2.md` | lido integralmente (curto; técnico) |
| `areas/zapp-web-v3.md` | lido integralmente (curto; técnico) |
| `preferences.md` | lido integralmente |
| `profile.md` | lido integralmente |
| `projects/ANÁLISE - API - ASAAS/api-learnings.md` | lido integralmente |
| `projects/ANÁLISE - API - ASAAS/index.md` | lido integralmente |
| `projects/ANÁLISE - API - COMTELE/comtele-api-findings.md` | lido integralmente |
| `projects/ANÁLISE - API - COMTELE/index.md` | lido integralmente |
| `projects/ANÁLISE - API - COMTELE/overview.md` | lido integralmente |
| `projects/ANÁLISE - API - LEADCONTACT/findings-and-learnings.md` | lido integralmente |
| `projects/ANÁLISE - API - LEADCONTACT/index.md` | lido integralmente |
| `projects/ANÁLISE - API - LEADCONTACT/overview.md` | lido integralmente |
| `projects/ANÁLISE - API - MELHOR ENVIO/index.md` | lido integralmente |
| `projects/ANÁLISE - API - MELHOR ENVIO/learnings-and-workflow.md` | lido integralmente |
| `projects/ANÁLISE - API - MELHOR ENVIO/overview.md` | lido integralmente |
| `projects/ANÁLISE - API - PHANTOMBUSTER/index.md` | lido integralmente |
| `projects/ANÁLISE - API - PHANTOMBUSTER/overview.md` | lido integralmente |
| `projects/ANÁLISE - API - PHANTOMBUSTER/technical-findings.md` | lido integralmente |
| `projects/ANÁLISE - API - PHANTOMBUSTER/ways-of-working.md` | lido integralmente |
| `projects/ANÁLISE - API - RODONAVES/index.md` | lido integralmente |
| `projects/ANÁLISE - API - RODONAVES/operational-playbook.md` | lido integralmente |
| `projects/ANÁLISE - API - RODONAVES/ways-of-working.md` | lido integralmente |
| `projects/ANÁLISE - API - SPOT/index.md` | lido integralmente |
| `projects/ANÁLISE - API - SPOT/overview.md` | lido integralmente |
| `projects/ARQUITETURA BD - ATUALIZADA - PROMO GIFTS/index.md` | lido integralmente |
| `projects/ARQUITETURA BD - ATUALIZADA - PROMO GIFTS/overview.md` | lido integralmente |
| `projects/ARQUITETURA BD - ATUALIZADA - PROMO GIFTS/technical-reference.md` | lido integralmente |
| `projects/ARQUITETURA BD - ATUALIZADA - PROMO GIFTS/ways-of-working.md` | lido integralmente |
| `projects/ASAAS - N8N - BITRIX24/index.md` | lido integralmente |
| `projects/ASAAS - N8N - BITRIX24/overview.md` | lido integralmente |
| `projects/ASAAS - N8N - BITRIX24/technical-learnings.md` | lido integralmente |
| `projects/Auditoria de Bancos/index.md` | lido integralmente — **segredo no arquivo (não copiado)** |
| `projects/Auditoria de Bancos/learnings.md` | lido integralmente |
| `projects/Auditoria de Bancos/overview.md` | lido integralmente — **segredo no arquivo (não copiado)** |
| `projects/BANCO DE DADOS  - SUPABASE - EMPRESAS/index.md` | lido integralmente |
| `projects/BANCO DE DADOS  - SUPABASE - EMPRESAS/overview.md` | lido integralmente |
| `projects/BANCO DE DADOS  - SUPABASE - EMPRESAS/ways-of-working.md` | lido integralmente |
| `projects/BANCO DE DADOS - SUPABASE - PRODUTOS/index.md` | lido integralmente |
| `projects/BANCO DE DADOS - SUPABASE - PRODUTOS/learnings-and-practices.md` | lido integralmente |
| `projects/BANCO DE DADOS - SUPABASE - PRODUTOS/overview.md` | lido integralmente |
| `projects/BRASPRESS - MCP/api-surface-and-learnings.md` | lido integralmente |
| `projects/BRASPRESS - MCP/braspress-mcp.md` | lido integralmente |
| `projects/BRASPRESS - MCP/index.md` | lido integralmente |
| `projects/CLAUDE CODE - AJUSTES LOVABLE/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/CLAUDE CODE - AJUSTES LOVABLE/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/CLAUDE CODE - AJUSTES LOVABLE/workflow-and-tooling.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/CORREÇÃO BUGS BD - PROMO GIFTS/index.md` | lido integralmente |
| `projects/CORREÇÃO BUGS BD - PROMO GIFTS/overview.md` | lido integralmente |
| `projects/CORREÇÃO BUGS BD - PROMO GIFTS/tooling-and-gotchas.md` | lido integralmente |
| `projects/CORREÇÃO BUGS BD - PROMO GIFTS/ways-of-working.md` | lido integralmente |
| `projects/DANILA/document-production.md` | lido por estrutura: produção de documentos de RH de pessoas específicas (motivo: dado pessoal); V5 já usou só as regras de processo |
| `projects/DANILA/index.md` | lido por estrutura: produção de documentos de RH de pessoas específicas (motivo: dado pessoal); V5 já usou só as regras de processo |
| `projects/DANILA/labor-law-practices.md` | lido integralmente (regras gerais de CLT; sem dado pessoal) |
| `projects/DEFESA - AÇÃO TRABALHISTA/areas/acao-delaine.md` | excluído: caso jurídico trabalhista (pessoal/jurídico), aberto só o nome |
| `projects/DEFESA - AÇÃO TRABALHISTA/areas/brasil-marcas.md` | excluído: caso jurídico trabalhista (pessoal/jurídico), aberto só o nome |
| `projects/DEFESA - AÇÃO TRABALHISTA/areas/juiz-rezende.md` | excluído: caso jurídico trabalhista (pessoal/jurídico), aberto só o nome |
| `projects/DEFESA - AÇÃO TRABALHISTA/index.md` | excluído: caso jurídico trabalhista (pessoal/jurídico), aberto só o nome |
| `projects/DEFESA - AÇÃO TRABALHISTA/strategy-and-working-style.md` | excluído: caso jurídico trabalhista (pessoal/jurídico), aberto só o nome |
| `projects/DEFESA SAMPPEL/case-lookup-tooling.md` | excluído: caso jurídico (pessoal/jurídico), aberto só o nome |
| `projects/DEFESA SAMPPEL/index.md` | excluído: caso jurídico (pessoal/jurídico), aberto só o nome |
| `projects/DEFESA SAMPPEL/overview.md` | excluído: caso jurídico (pessoal/jurídico), aberto só o nome |
| `projects/DEPARTAMENTO PESSOAL V3 - INTEGRAÇÃO - PONTO ATEC SOFWARE - HENRY/areas/departamento-pessoal-v3.md` | lido integralmente |
| `projects/DEPARTAMENTOS E SISTEMAS - PROMO BRINDES/index.md` | lido integralmente |
| `projects/DEPARTAMENTOS E SISTEMAS - PROMO BRINDES/overview.md` | lido integralmente |
| `projects/DEPARTAMENTOS E SISTEMAS - PROMO BRINDES/workflows.md` | lido integralmente |
| `projects/DEPLOY OFICIAL - PROMO FINANCE/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DEPLOY OFICIAL - PROMO FINANCE/learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DEPLOY OFICIAL - PROMO FINANCE/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DEPLOY OFICIAL - PROMO GIFTS/architecture-and-technical-learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DEPLOY OFICIAL - PROMO GIFTS/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DEPLOY OFICIAL - PROMO GIFTS/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DEPLOY OFICIAL - PROMO GIFTS/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DEPLOY OFICIAL - ZAPP WEB/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DEPLOY OFICIAL - ZAPP WEB/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DEPLOY OFICIAL - ZAPP WEB/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DESACOPLAMENTO - FASE 1/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DESACOPLAMENTO - FASE 1/learnings-and-practices.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DESACOPLAMENTO - FASE 1/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DESACOPLAMENTO EVO API - ZAPP WEB/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DESACOPLAMENTO EVO API - ZAPP WEB/learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DESACOPLAMENTO EVO API - ZAPP WEB/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/DESACOPLAMENTO EVO API - ZAPP WEB/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/EMAIL - ANTI SPAM/email-authentication.md` | lido integralmente |
| `projects/EMAIL - ANTI SPAM/index.md` | lido integralmente |
| `projects/EMAIL - ANTI SPAM/tools-and-verification.md` | lido integralmente |
| `projects/EVO - NOVA VERSÃO/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/EVO - NOVA VERSÃO/learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/EVO - NOVA VERSÃO/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/EVO - NOVA VERSÃO/tools-and-endpoints.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/EVO - NOVA VERSÃO/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/EVO API - MELHORIAS/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/EVO API - MELHORIAS/operational-rules.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/EVO API - MELHORIAS/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/EVO API - MELHORIAS/technical-learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/EVO API - MELHORIAS/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/Emissao de Nota Simples Remessa Via painel cotacao e financeiro/index.md` | lido integralmente |
| `projects/Emissao de Nota Simples Remessa Via painel cotacao e financeiro/overview.md` | lido integralmente |
| `projects/Emissao de Nota Simples Remessa Via painel cotacao e financeiro/schema-and-query-gotchas.md` | lido integralmente |
| `projects/Exames Anthony/people/anthony.md` | excluído: saúde de pessoa (people/), não aberto |
| `projects/Exames Anthony/people/filho.md` | excluído: saúde de pessoa (people/), não aberto |
| `projects/FATOR X - ADM01/engineering-learnings.md` | lido integralmente |
| `projects/FATOR X - ADM01/index.md` | lido integralmente |
| `projects/FATOR X - ADM01/overview.md` | lido integralmente |
| `projects/FATOR X - ADM01/ways-of-working.md` | lido integralmente |
| `projects/GOOGLE - PLACE - RASPAGEM - PROJETO PROMO/gmaps-promo.md` | lido integralmente |
| `projects/GOOGLE - PLACE - RASPAGEM - PROJETO PROMO/index.md` | lido integralmente |
| `projects/GOOGLE - PLACE - RASPAGEM - PROJETO PROMO/learnings-and-approach.md` | lido integralmente |
| `projects/GRAPHIFY/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/GRAPHIFY/operational-playbook.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/GRAPHIFY/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/GRAVAÇÃO PRODUTOS/database-reference.md` | lido integralmente |
| `projects/GRAVAÇÃO PRODUTOS/index.md` | lido integralmente |
| `projects/GRAVAÇÃO PRODUTOS/overview.md` | lido integralmente |
| `projects/GUIA DESENVOLVIMENTO SISTEMAS - AGENTES DE IA/index.md` | lido integralmente |
| `projects/GUIA DESENVOLVIMENTO SISTEMAS - AGENTES DE IA/principles-and-approach.md` | lido integralmente |
| `projects/GUIA DESENVOLVIMENTO SISTEMAS - AGENTES DE IA/promptops-governance.md` | lido integralmente |
| `projects/HERMES AGENTE/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/HERMES AGENTE/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/HERMES AGENTE/tools-and-mcp-notes.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/HIGGSFIELD - MCP/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/HIGGSFIELD - MCP/learnings-and-workflow.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/HIGGSFIELD - MCP/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/LALAMOVE - N8N - BITRIX24/index.md` | lido integralmente |
| `projects/LALAMOVE - N8N - BITRIX24/learnings-and-ways-of-working.md` | lido integralmente |
| `projects/LALAMOVE - N8N - BITRIX24/overview.md` | lido integralmente — **segredo no arquivo (não copiado)** |
| `projects/LALAMOVE V2 - INTEGRAÇÃO - LALAMOVE/areas/lalamove-v2.md` | lido integralmente |
| `projects/LOGGI FLOW V2 - INTEGRAÇÃO - GERAL/areas/loggi-flow-v2.md` | lido integralmente |
| `projects/LOVABLE MCP - FATOR X/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/LOVABLE MCP - FATOR X/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/LOVABLE MCP - FATOR X/supabase-gotchas.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/LOVABLE MCP - SINGU/index.md` | lido integralmente |
| `projects/LOVABLE MCP - SINGU/overview.md` | lido integralmente |
| `projects/LOVABLE MCP - SINGU/schema-learnings.md` | lido integralmente |
| `projects/LOVABLE MCP - ZAPP WEB/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/LOVABLE MCP - ZAPP WEB/learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/LOVABLE MCP - ZAPP WEB/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/LOVABLE MCP - ZAPP WEB/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/LUX - SCRAPING/index.md` | lido integralmente |
| `projects/LUX - SCRAPING/learnings.md` | lido integralmente |
| `projects/LUX - SCRAPING/overview.md` | lido integralmente |
| `projects/LUX - SCRAPING/stack-and-endpoints.md` | lido integralmente — **segredo no arquivo (não copiado)** |
| `projects/MCP - CHAT GPT/deploy-and-supabase-playbook.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - CHAT GPT/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - CHAT GPT/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - CHAT GPT/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - CLAUDE CODE/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - CLAUDE CODE/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - CLAUDE CODE/technical-learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - LALAMOVE/index.md` | lido integralmente |
| `projects/MCP - LALAMOVE/learnings.md` | lido integralmente |
| `projects/MCP - LALAMOVE/overview.md` | lido integralmente |
| `projects/MCP - SSW TRANSPORTES/api-learnings.md` | lido integralmente |
| `projects/MCP - SSW TRANSPORTES/index.md` | lido integralmente |
| `projects/MCP - SSW TRANSPORTES/overview.md` | lido integralmente |
| `projects/MCP - SSW TRANSPORTES/ways-of-working.md` | lido integralmente |
| `projects/MCP - SUPABASE - LOVABLE CLOUD - FUXICO_V2/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE - LOVABLE CLOUD - FUXICO_V2/learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE - LOVABLE CLOUD - FUXICO_V2/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE - LOVABLE CLOUD - PROMO DESIGN_V2/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE - LOVABLE CLOUD - PROMO DESIGN_V2/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE - LOVABLE CLOUD - PROMO_FINANCE_V2/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE - LOVABLE CLOUD - PROMO_FINANCE_V2/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE - LOVABLE CLOUD - SALES_MACHINE_V1/index.md` | lido integralmente |
| `projects/MCP - SUPABASE - LOVABLE CLOUD - SALES_MACHINE_V1/overview.md` | lido integralmente |
| `projects/MCP - SUPABASE - LOVABLE CLOUD/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE - LOVABLE CLOUD/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE - SELF HOSTED/decisions.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE - SELF HOSTED/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE - SELF HOSTED/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE - SELF HOSTED/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE-LOVABLE CLOUD - MATCH_V2/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE-LOVABLE CLOUD - MATCH_V2/overview.md` | lido integralmente (já citado por dossiê) |
| `projects/MCP - SUPABASE-LOVABLE CLOUD - MULTIPLIXE_V2/credential-recovery-learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE-LOVABLE CLOUD - MULTIPLIXE_V2/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MCP - SUPABASE-LOVABLE CLOUD - MULTIPLIXE_V2/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MEDIA MTX - VISÃO/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MEDIA MTX - VISÃO/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MEDIA MTX - VISÃO/tooling-and-gotchas.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/MURILO - DEV JUNIOR/index.md` | lido integralmente |
| `projects/MURILO - DEV JUNIOR/ways-of-working.md` | lido integralmente — **segredo no arquivo (não copiado)** |
| `projects/PLAYWRIGHT - MCP/gotchas-and-workflow.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/PLAYWRIGHT - MCP/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/PLAYWRIGHT - MCP/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/PROMO FINANCE V2 - INTEGRAÇÃO - RECEITA FEDERAL GITHUB/areas/integracao-receita-federal.md` | lido integralmente |
| `projects/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/image-pipeline-and-ui.md` | lido integralmente |
| `projects/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/index.md` | lido integralmente |
| `projects/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/overview.md` | lido integralmente |
| `projects/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/security-and-schema.md` | lido integralmente |
| `projects/PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/ways-of-working.md` | lido integralmente |
| `projects/PROMO LUX - V2 - MIGRAÇÃO SUPABASE/index.md` | lido integralmente |
| `projects/PROMO LUX - V2 - MIGRAÇÃO SUPABASE/overview.md` | lido integralmente |
| `projects/PROMO LUX - V2 - MIGRAÇÃO SUPABASE/ways-of-working.md` | lido integralmente |
| `projects/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/areas/promo-gifts-v4.md` | lido integralmente |
| `projects/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/areas/promo-supply-v2.md` | lido integralmente |
| `projects/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/areas/singu-v2.md` | lido integralmente |
| `projects/PROMPTS - CLAUDE/index.md` | lido integralmente |
| `projects/PROMPTS - CLAUDE/overview.md` | lido integralmente |
| `projects/PROMPTS - CLAUDE/principles-and-learnings.md` | lido integralmente |
| `projects/PROMPTS - CLAUDE/ways-of-working.md` | lido integralmente |
| `projects/Painel de Compras/index.md` | lido integralmente |
| `projects/Painel de Compras/infrastructure.md` | lido integralmente |
| `projects/Painel de Compras/painel-compras.md` | lido integralmente |
| `projects/SINGU/areas/singu-rodizio.md` | lido integralmente (já lido pela V5; relido para conferência) |
| `projects/SISTEMA - GESTÃO DE TAREFAS - ANALISE/index.md` | lido integralmente |
| `projects/SISTEMA - GESTÃO DE TAREFAS - ANALISE/overview.md` | lido integralmente |
| `projects/SISTEMA - GESTÃO DE TAREFAS - ANALISE/ways-of-working.md` | lido integralmente |
| `projects/SKILLS - CLAUDE CODE - GITHUB/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SKILLS - CLAUDE CODE - GITHUB/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SKILLS - CLAUDE CODE - GITHUB/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - FAST GRAVAÇÕES - V2 - SUPABASE - MCP/deploy-workflow.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - FAST GRAVAÇÕES - V2 - SUPABASE - MCP/exec-sql-and-paths.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - FAST GRAVAÇÕES - V2 - SUPABASE - MCP/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - FAST GRAVAÇÕES - V2 - SUPABASE - MCP/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - FATOR X - V2 - SUPABASE - MCP/bugs-and-learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - FATOR X - V2 - SUPABASE - MCP/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - FATOR X - V2 - SUPABASE - MCP/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - FATOR X - V2 - SUPABASE - MCP/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - TASK GIFTS - V2 - SUPABASE - MCP/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - TASK GIFTS - V2 - SUPABASE - MCP/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - TASK GIFTS - V2 - SUPABASE - MCP/technical-gotchas.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - VISÃO - V2 - MCP/decisions.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - VISÃO - V2 - MCP/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/SUPABASE - VISÃO - V2 - MCP/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo — **segredo no arquivo (não copiado)** |
| `projects/TOTAL EXPRESS - API/api-notes.md` | lido integralmente |
| `projects/TOTAL EXPRESS - API/index.md` | lido integralmente |
| `projects/TOTAL EXPRESS - API/overview.md` | lido integralmente |
| `projects/VISÃO - V2 - MIGRAÇÃO SUPABASE/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VISÃO - V2 - MIGRAÇÃO SUPABASE/learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VISÃO - V2 - MIGRAÇÃO SUPABASE/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VISÃO - V2 - MIGRAÇÃO SUPABASE/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VPS - PROMO GIFTS/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VPS - PROMO GIFTS/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VPS - PROMO GIFTS/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VPS - PROTEÇÃO/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VPS - PROTEÇÃO/operating-principles.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VPS - PROTEÇÃO/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VPS - VARREDURA VÍRUS/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VPS - VARREDURA VÍRUS/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VPS - VARREDURA VÍRUS/portainer-swarm-learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VPS - VARREDURA VÍRUS/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VPS - ZAPP WEB/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/VPS - ZAPP WEB/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB - V2 - REFATORAR/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB - V2 - REFATORAR/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB - V2 - REFATORAR/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB V2 - CORREÇÕES/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB V2 - CORREÇÕES/learnings-and-tooling.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB V2 - CORREÇÕES/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB V2 - INSTALAÇÃO/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB V2 - INSTALAÇÃO/learnings.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB V2 - INSTALAÇÃO/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB V2 - INSTALAÇÃO/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB V2 - REDESIGN/areas/banco-unico-singu.md` | lido integralmente |
| `projects/ZAPP WEB V2 - REDESIGN/areas/catalogo-redesign.md` | lido integralmente |
| `projects/ZAPP WEB V2 - REDESIGN/areas/dashboard-redesign.md` | lido integralmente |
| `projects/ZAPP WEB V2 - REDESIGN/areas/multiplix.md` | lido integralmente |
| `projects/ZAPP WEB V2 - REDESIGN/areas/talkx-campanhas-redesign.md` | lido integralmente |
| `projects/ZAPP WEB V2 - REDESIGN/areas/zapp-infra.md` | lido integralmente |
| `projects/ZAPP WEB V2 - REDESIGN/index.md` | lido integralmente |
| `projects/ZAPP WEB V3 - CORREÇÕES/engineering-principles.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB V3 - CORREÇÕES/index.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB V3 - CORREÇÕES/overview.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `projects/ZAPP WEB V3 - CORREÇÕES/ways-of-working.md` | lido por estrutura (descrição + busca de termos de negócio): memória técnica de infraestrutura/MCP/deploy/banco, sem regra de processo |
| `topics/communication.md` | lido integralmente |
| `topics/recent-work.md` | lido integralmente |
| `topics/workstation.md` | lido integralmente |
