# COB-C6 — Parte B: assuntos do Acervo (prospecção, marketing e demais assuntos)

Fork B da C6 · 06/12/2026 · somente leitura · caminhos relativos a `~/Acervo-IA/`, salvo indicação.
Manual comparado: `~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` (por grep; números de linha de 06/12).
Lista item a item: `~/projetos/_tmp/claude/manual/validacao/COB-C6-parteB-itens.tsv` (19.706 linhas = 11.440 itens únicos, pois um item aparece em vários assuntos).

---

## 1. Contagens

| Recorte | Itens únicos | Lidos por inteiro / abertos | Lidos pelas falas do dono + resumo | Classificados pela estrutura ou resumo | Não relidos (Adm01: forks A/D) | Excluídos (pessoal, OSINT, processos judiciais) |
|---|---|---|---|---|---|---|
| prospeccao + marketing | 347 | 10 | 195 | 84 | 54 | 4 |
| Outros 18 assuntos + `sem-classificacao.md` + `sistemas-fora-da-lista.md` | 11.093 | 9 | 0 | 10.586 | 472 | 26 |
| **Total** | **11.440** | **19** | **195** | **10.670** | **526** | **30** |

Como cada grupo foi tratado:

- **`prospeccao/LEIAME.md` e `marketing/LEIAME.md`: lidos inteiros.**
  - Conversas e sessões: li todas as falas do dono e o "Resumo do Claude". São 96 de prospecção e 106 de marketing, nas listas `c6b/prosp-conv.lst` e `c6b/mkt-conv.lst`.
  - Documentos de API (Lusha, LeadContact, PhantomBuster, CNPJá), revisões de PR do Devin e Codex e sessões do Hermes: classificados como técnicos pelo resumo.
- **Outros assuntos: LEIAME lido por inteiro, ou pela linha de resumo nos grandes.** Os grandes são `github-ci` (5.783), `supabase` (5.439), `mcp` (2.181), `agentes-prompts` (1.707), `vps-infra` (1.317), `lovable` (524), `google-planilhas` (411) e `teste-vazio` (388).
  - Filtro aplicado: palavras de processo (regra, política, aprovação, vendedor, carteira, prospecção, LGPD, marketing, cliente…).
  - Abri só o que o resumo marcava como processo ou regra da Promo.
- **`pessoal` e `juridico`: classificados só pelo resumo.**
  - Abri um único item, a memória Ti01 `Danila/labor-and-billing-principles.md`. Ela traz regras de trabalho e cobrança sem caso pessoal, e dela tirei só a lição, sem nomes.
  - A investigação OSINT de pessoa e a coleta forense foram excluídas sem copiar nenhum dado.
- **Adm01 (projetos, memórias e artefatos):** não relidos; ficam "coberto pelo fork A/D". As conversas da Adm01 que estão nos LEIAMEs de prospecção e marketing foram lidas pelas falas do dono.
- **Segredos:** 41 linhas do inventário apontam para arquivos com segredo, listados no §4. Nenhum foi copiado.

---

## 2. Achados

### C6-B-LUX — O Lux capta de fontes públicas e alimenta o Singu (achado dedicado, pedido do dono de 06/12)

**Tipo:** LACUNA, com DIVERGÊNCIA do que existe hoje.

**Onde entra no manual:**
- Parte 3, passo P01 (linha 588);
- Parte 4.1 (linhas 822–833);
- ficha do Lux na Parte 6 (linhas 1586–1652; "Entra", linha 1632);
- Parte 2.1, linha "Clientes" (linha 318).

**O que os documentos mostram**

**(1) Fontes que já foram usadas ou testadas**

| Fonte | O que entrega | Onde está no Acervo |
|---|---|---|
| CNPJá | Empresas por CNAE e UF, com filtro de "capital social mínimo"; dados da Receita; endereço real da filial (`/office/`) | `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-09/2026-09-27_sessao-deu-erro-quando-foi-inserir-os-cnaes-me-de-o-passo-a_cQyLJFL3.md`; `projetos-claude/Ti01/COOPERATIVAS DE CRÉDITO - CADASTRO/PROJETO.md` |
| Receita Federal (base pública no BigQuery) | Casamento de CNPJ: ~47 mil de 64.930 empresas (72,7%); só aceita "nome + cidade" ou "nome + telefone" | `projetos-claude/Ti01/IMPORTAÇÃO - CNPJÁ/PROJETO.md` |
| Registro.br (RDAP), BrasilAPI, OpenCNPJ | CNPJ do dono do domínio `.br`; dados cadastrais | Mesmo projeto; `memorias-claude/Ti01/projects/MURILO - DEV/ways-of-working.md` |
| Banco Central (OLINDA) + **site oficial** de Sicoob, Sicredi e Cresol | Hierarquia das cooperativas. O BCB falha com frequência; o site oficial é a fonte que vale | `COOPERATIVAS DE CRÉDITO - CADASTRO/PROJETO.md`; `conversas/claude/Aquarella/2026-10/2026-10-13_codigos-especificos-pacs-sicredi_889750e7.md` |
| Google Maps / Google Meu Negócio | Empresas por região e ramo. Raspador próprio na VPS ("Gmaps"), sem custo de API, e a API Places | `conversas/claude/Adm01/2026-03/2026-03-19_automacao-de-busca-de-empresas-no-google-places-com-supabase_bd41310a.md`; `.../2026-03-25_google-places-promo_ad7c2f8c.md` |
| LinkedIn, via Lusha | Pessoas por empresa e por departamento (Compras, Marketing, RH, Eventos), usando a API interna sem gastar créditos | `projetos-claude/Ti01/LUSHA - API/PROJETO.md`; `projetos-claude/Ti01/LUX - INFO/PROJETO.md` |
| LeadContact | E-mail e celular a partir do perfil do LinkedIn | Mesmos projetos; `conversas/claude/Ti01/2026-07/2026-07-17_dividindo-missao-global-em-30-tarefas_f1eb64c4.md` |
| PhantomBuster, Apify, Bright Data, Apollo | Exportação de buscas do LinkedIn; funcionários por empresa (Apify é o mais caro); decisores (Apollo, no Oráculo) | `projetos-claude/Ti01/Apify - API/PROJETO.md`; `referencias-terceiros/LEIAME.md` (2026-03-02, 03-23, 09-23) |
| Instagram | Perfis oficiais das cooperativas (462 vínculos); seguidores e seguidos de concorrentes; posts de "kit de fim de ano" | `projetos-claude/Ti01/RASPAGEM INSTAGRAM - AUTOMAÇÃO/PROJETO.md`; `conversas/claude/Ti01/2026-03/2026-03-02_raspar-seguidores-do-instagram_ece0e83c.md`; `conversas/gemini-web/Ti02/2026-10/2026-10-09_planilha-de-empresas-cnae-8599605_88c56913.md` |
| Sherlock (pela Apify) | Verifica o mesmo usuário no TikTok e no YouTube | `projetos-claude/Ti01/SHERLOCK - APIFY - RASPAGEM REDES SOCIAIS/PROJETO.md` |
| Gupy | Vagas de Compras, Eventos, Marketing e RH: sinal de compra e pista de quem decide | `conversas/claude/Adm01/2026-03/2026-03-24_lux-gupy_6a85e0ef.md` |
| Portais de compras | Inventário de mais de 200 portais | `conversas/claude/Adm01/2026-04/2026-04-02_lux-portais-de-compra_ed826695.md` (o documento do inventário é Adm01, coberto pelo fork A) |
| Feiras | Lista de expositores; a ABUP Show teve 292 | `conversas/claude/Ti01/2026-02/2026-02-05_levantamento-de-expositores-da-abup-show_7094cf21.md` |
| Bitrix24 (base atual) | 619 telefones e 617 e-mails levados aos PACs do Sicoob | `COOPERATIVAS DE CRÉDITO - CADASTRO/PROJETO.md` |
| Escavador | Não aparece na prospecção; o manual o cita só na análise de crédito (linha 970) | — |
| CAGED / eSocial, Serper.dev | Só ideias e pesquisas, sem uso | `ferramentas-ia/LEIAME.md` (2026-09-15) |

**(2) Dados captados**

- **Da empresa:**
  - CNPJ no formato `00.000.000/0000-00`, razão social, nome fantasia e "nome no CRM";
  - matriz ou filial;
  - situação na Receita (empresa baixada entra como inativa);
  - CNAE principal e secundários, capital social, ramo, setor, grupo econômico;
  - endereço padronizado com código do IBGE;
  - telefone fixo e celular corporativo, guardados de três formas (como veio, só dígitos e padrão internacional), e e-mail;
  - site, redes sociais e logo;
  - nos sistemas cooperativos: confederação → central → singular → PAC, com o código de 4 dígitos da singular;
  - prioridade A/B/C.
  - Fontes: `.../2026-03-20_cresol-01_68b5ec5e.md` (lista de campos) e `.../2026-07-09_campos-obrigatorios-para-cadastro-de-empresa_8f51d94e.md`.
- **Do contato (stakeholder):**
  - nome e sobrenome, cargo, departamento, senioridade;
  - endereço do perfil no LinkedIn, e-mail corporativo e telefone, cada um com a fonte anotada (LeadContact, emprego anterior ou manual);
  - situação: novo / contatado / aguardando / interessado / não interessado / convertido;
  - marca de duplicado.
  - Fonte: `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-09/2026-09-15_sessao-temos*.md`, tabela `prospeccao.contatos`.
- **Sinais de compra:**
  - vaga aberta na área compradora (Gupy);
  - post de kit de fim de ano;
  - presença como expositor em feira;
  - época do ano: em set–out se decide o fornecedor do Natal (Radar de Prospecção, mesma sessão de 15/09);
  - nota ICP "IPC Score" de 0 a 100 no Lux (dossiê `sistemas/Promo_Lux_V2.md`).

**(3) Como chega ao Singu: hoje e no desenho-alvo**

- **Hoje: quatro caminhos paralelos, nenhum passando pelo Lux.**
  - **a)** n8n → Bitrix (SPA 1328, funil 284).
  - **b)** Schema `prospeccao` no Supabase da AtomicaBR: 43 empresas do "Radar", com execuções por departamento.
  - **c)** Planilhas do CNPJá distribuídas aos vendedores (ver C6-B-02).
  - **d)** Gravação direta no banco do Singu, por webhook n8n ou à mão, nos projetos de cooperativas, de CNPJ e no cadastro de julho/2026. Em julho/2026, cada cadastro foi feito em dois bancos, com o mesmo identificador.
- **Plano de 09/03/2026:** um botão "Lux" na ficha de empresa e de contato do Singu, para enriquecer o cadastro que já existe (`conversas/claude/Ti01/2026-03/2026-03-09_modulo-lux-de-inteligencia-enriquecida_b83bea3b.md`).
- **Alvo:** o Lux envia ao Singu uma empresa "não ativada" (LX-01); o Singu deduplica pelo CNPJ.

**(4) Quem operou**

- Dono e equipe de TI: contas Ti01 e Ti02. Abner aparece como coordenador de Inovações/TI.
- Murilo cadastra as empresas novas e depois as repassa ao time (sessão de 18/11, C6-B-03).
- Guilherme fazia a prospecção para outras vendedoras (`conversas/gemini-web/Ti02/2026-08/2026-08-27_conflito-de-carteira-na-prospeccao_7c5da2ca.md`).
- Os vendedores recebiam listas prontas, sem acesso a ferramenta. Isso está de acordo com a RN-27.

**(5) Cuidados que aparecem**

- Um assistente se recusou a montar acesso ao LinkedIn com cookie de sessão pessoal (`.../2026-07-17_sem-titulo-crie-um-mcp-...c4831673.md`).
- A Lusha bloqueia automação de login.
- Raspar o Instagram viola os termos da plataforma.
- A conta da Apify foi bloqueada por estourar o limite do mês em poucos dias, com desperdício em buscas repetidas.
- Houve pedidos de "contornar CAPTCHA".
- Uma investigação OSINT de pessoa física foi feita fora da prospecção. Está excluída deste relatório.

**Texto pronto 1 — Fase 0, P01 (substitui a célula "O que acontece")**

> O Lux busca empresas e pessoas em fontes públicas: CNPJá e Receita Federal; Registro.br; site oficial da empresa; Google Maps e Meu Negócio; LinkedIn, pela Lusha e pela LeadContact; Instagram; vagas na Gupy; portais de compras; listas de expositores de feiras.
>
> Para cada empresa, ele junta:
> - CNPJ, razão social, nome fantasia, CNAE, capital social e porte;
> - matriz ou filial;
> - endereço com código do IBGE;
> - telefone, e-mail, site e redes sociais;
> - nas cooperativas, a ligação central → singular → PAC.
>
> Depois:
> - dá a nota de perfil ideal (ICP);
> - procura de 2 a 3 decisores de Compras, Marketing, RH e Eventos (nome, cargo, departamento, LinkedIn, e-mail e telefone corporativos), cada dado com a fonte e a data de coleta;
> - marca os sinais de compra: vaga aberta, kit de fim de ano, feira, época do ano.
>
> O Lux **não guarda o cadastro**. Ele **envia ao Singu**:
> - empresa nova entra como "não ativada" e vai para o rodízio (RN-03);
> - empresa que já existe só é **completada**, sem trocar o vendedor dono.
>
> O Singu confere o CNPJ antes de gravar. Só o coordenador comercial e a inteligência comercial usam o Lux (RN-27).
>
> **Proibido:**
> - dado sensível (religião, time, saúde);
> - perfil pessoal (Instagram de pessoa física);
> - investigar pessoa (OSINT);
> - usar a conta pessoal de alguém para entrar no LinkedIn.
>
> Toda ferramenta paga tem teto de gasto por busca.

**Texto pronto 2 — Ficha do Lux (Parte 6), novo bloco "Fontes, dados e saída"**

> **Fontes** (já usadas ou testadas pela Promo em 2026):
>
> | Fonte | Para quê |
> |---|---|
> | CNPJá | Busca por CNAE e UF, filtro de capital social mínimo |
> | Receita Federal | Conferência do CNPJ, só aceito com nome + cidade ou nome + telefone |
> | Registro.br | CNPJ do domínio do site |
> | Site oficial | Fonte que vale em caso de conflito, sobretudo nas cooperativas |
> | Banco Central | Hierarquia das cooperativas; instável, por isso só para conferência |
> | Google Maps / Meu Negócio | Raspador próprio, sem custo |
> | Lusha | Achar a pessoa por empresa e departamento |
> | LeadContact | E-mail e celular |
> | Apollo / PhantomBuster / Apify | Apoio; Apify com teto de custo por busca |
> | Instagram | Só perfis de empresa |
> | Gupy | Vagas como sinal de compra |
> | Portais de compras | Sinal de compra |
> | Expositores de feiras | Lista de empresas a prospectar |
>
> **Dados de empresa:** CNPJ, razão social e fantasia, situação, matriz/filial, CNAE, capital social, ramo, grupo econômico, endereço com IBGE, telefones, e-mail, site, redes, vínculo cooperativo, prioridade A/B/C, nota ICP.
>
> **Dados de contato:** nome, cargo, departamento, senioridade, LinkedIn, e-mail e telefone corporativos, com a fonte e a data de cada um.
>
> **Saída única:** Singu (empresa "não ativada" + contatos; enriquecimento de ficha que já existe). Hoje a saída é o Bitrix, e existe uma base paralela (`prospeccao` na AtomicaBR) e planilhas; tudo isso passa a ser **histórico** quando a ponte Lux → Singu existir.
>
> **Operam:** só o coordenador comercial e a inteligência comercial (RN-27).
>
> **LGPD:**
> - base legal: interesse legítimo B2B, com dados profissionais;
> - não guardar dado sensível;
> - registrar a origem de cada dado;
> - respeitar o "não quero contato", que vale para todos os sistemas pelo Singu;
> - não raspar perfil pessoal;
> - não usar conta pessoal de colaborador para entrar no LinkedIn.

**Texto pronto 3 — Parte 2.1, linha "Clientes" (acrescentar)**

> **Singu é o único dono do cadastro de empresas e contatos. O Promo Lux só alimenta**: ele capta de redes sociais e fontes públicas e entrega ao Singu, que deduplica pelo CNPJ e decide.
>
> O Lux pode guardar só a fila de trabalho e o histórico das buscas:
> - fonte;
> - data;
> - nota ICP;
> - situação: encontrada, enriquecida, validada, enviada.
>
> Depois de enviada, a empresa passa a ser lida do Singu (`singu_empresa_id`). A base `prospeccao` da AtomicaBR, as planilhas de prospecção e os cadastros feitos direto no banco em 2026 são **divergência histórica**: o conteúdo deve ser levado ao Singu, sem perder nada, e a cópia é aposentada (regra do dono de 06/12).

---

### C6-B-01 — A Fase 0 de verdade, hoje: base paralela de prospecção fora do Singu

**Tipo:** DIVERGÊNCIA (o que existe hoje × o alvo).

**Onde entra:** P01 e P02, na coluna "Hoje"; Parte 4.1, "Hoje".

**O que os documentos dizem:**

- **Base paralela (15/09/2026).** Foi criado no Supabase da AtomicaBR o schema `prospeccao`, com as tabelas `empresas`, `contatos` e `execucoes`.
  - A tabela de empresas recebeu 43 empresas do "Radar de Prospecção": 9 setores, prioridade A/B/C, departamentos-alvo Compras, Marketing e RH.
  - O fluxo n8n "Prospecção B2B – Principal" percorre empresa × departamento: a Lusha acha as pessoas, a LeadContact busca e-mail e telefone, e o resultado vai ao Bitrix.
  - Fontes: `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-09/2026-09-15_sessao-temos*.md`, `.../2026-09-21_sessao-uploaded-files-file-file-path-prospeccao-b2b-principa_BDzEQdE1.md` e `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-10/2026-10-05_sessao-acesse-via-mcp-do-supabase-atomicabr*`.
- **Radar de Prospecção.** O artefato foi publicado, mas a pasta do backup (`artefatos-claude/Ti02/artifacts/7bc6302c-…/versions/`) está vazia. O conteúdo foi lido na própria sessão.

**Texto pronto (P01, coluna "Hoje", acrescentar):**

> Fora do Lux, a prospecção de 2026 rodou numa base própria: tabelas `prospeccao.empresas` e `prospeccao.contatos` no Supabase da AtomicaBR, alimentadas por um fluxo n8n que usa Lusha e LeadContact e entrega no Bitrix.
>
> É uma **cópia fora do dono** (Singu). Precisa ser migrada para o Singu e desligada, sem perder empresas, contatos e situação de contato.

---

### C6-B-02 — Regras de divisão das listas de prospecção entre vendedores (out/2026)

**Tipo:** LACUNA. É regra operacional do dono, a usar até o rodízio do Singu rodar.

**Onde entra:** P02, como regra provisória; Parte 4.1.

**O que os documentos dizem:**

- **09/10/2026:** "baixei essa planilha do CNPJá, verifique quais empresas estão cadastradas, divida 50 em cada planilha e em uma coloque só empresa que não tem cadastro" (`claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-10/2026-10-09_sessao-uploaded-files-file-file-path-cnpja-2026-10-09-cnae-c_npiY7vDq.md`).
- **20–22/10/2026:**
  - "divida 3 planilhas… as de maiores capitais uniformes para cada planilha, mantendo matriz e filial em uma única planilha, 50 empresas em cada, uma para Guilherme, Danyelle e Vanessa";
  - "não coloque as mesmas que já gerou".
  - Fonte: `conversas/gemini-web/Ti02/2026-10/2026-10-09_planilha-de-empresas-cnae-8599605_88c56913.md`.

**Texto pronto:**

> **Lista de prospecção (enquanto o rodízio do Singu não distribui sozinho):**
> - lotes de **50 empresas por vendedor**;
> - antes, confere-se no Singu se a empresa **já tem cadastro**; as que não têm formam lote próprio;
> - as de **maior capital social são repartidas por igual** entre os vendedores;
> - **matriz e filiais ficam no mesmo lote**;
> - uma empresa nunca vai para dois lotes, nem se repete em lote seguinte.
>
> No Singu, a mesma regra vira a distribuição igual e automática de ICP e inativos (RN-03).

---

### C6-B-03 — Carteira no Bitrix em 18/11/2026: empresas não ativadas visíveis ao time Closer

**Tipo:** DIVERGÊNCIA (situação de hoje × alvo no Singu) e MELHORIA.

**Onde entra:** P02, coluna "Hoje"; Parte 4.3.

**O que o documento diz** (`claude-code-nuvem/Ti01/sessoes-ao-vivo/2026-11/2026-11-18_sessao-me-ajude-a-dividir-a-carteira-de-clientes-do-bitrix-a_6mhi22uc.md`):

- **O plano do dono:**
  - listar no Bitrix as empresas com "CLIENTE ATIVADO? = não";
  - transferi-las para um único usuário;
  - pôr o departamento **Comercial – Closer como observador**, para que todo closer veja as não ativadas.
- **O teste:** começou pelo usuário do **Murilo**. Ele não é do time comercial: cadastra empresas novas e depois as repassa ao time.
- **Observadores antes da limpeza:** Vanessa em cerca de 7,6 mil empresas, Guilherme em cerca de 5 mil.
- **Notificações:** a ideia era remover todos os observadores atuais. O teste mostrou que adicionar observador gera aviso no Bitrix, mesmo por webhook ou automação, e que não há chave de administrador que desligue isso.

**Texto pronto (P02, "Hoje", acrescentar):**

> **No Bitrix, em 18/11/2026:**
> - as empresas não ativadas passaram a ficar com um único responsável e com o departamento Comercial – Closer como observador, para todo closer poder prospectá-las;
> - as empresas novas são cadastradas por Murilo e depois repassadas ao time.
>
> No alvo, isso é o rodízio do Singu (RN-03): a empresa nasce "não ativada" e é distribuída por igual, sem observador. A regra "ninguém vê a carteira do outro" vale para os **ativos**; os não ativados são de todos até alguém ativar.

---

### C6-B-04 — "Essa empresa já tem dono?" antes do primeiro contato

**Tipo:** LACUNA, com MELHORIA proposta. V5 leu a conversa, mas o manual não tem a regra.

**Onde entra:** P03 e P02; Parte 4.2.

**O que o documento diz** (`conversas/gemini-web/Ti02/2026-08/2026-08-27_conflito-de-carteira-na-prospeccao_7c5da2ca.md` e a cópia em `conversas/gemini/Ti02/2026-08/`):

- O vendedor não vê a carteira dos outros nem pode ser observador.
- Para prospectar expositores de feira, ele precisa saber **antes** se a empresa já está cadastrada.
- A solução combinada: perguntar ao coordenador (Abner) ou ao Murilo, mandando a lista da feira de uma vez para um pente-fino.

**Texto pronto:**

> Antes do primeiro contato com uma empresa nova (feira, indicação, lista), o vendedor consulta no Singu **"esta empresa já tem dono?"**. A resposta é só **sim** ou **não**: o Singu não mostra quem é o dono nem os dados da carteira.
>
> Listas grandes (expositores de feira) vão de uma vez ao coordenador comercial, que devolve o que está livre.
>
> **Hoje** isso é feito à mão, com o coordenador. É uma MELHORIA a construir no Singu.

---

### C6-B-05 — Feiras como canal de prospecção

**Tipo:** LACUNA. O manual não tem "feira" em nenhum passo.

**Onde entra:** P01 e P03; Parte 4.1.

**O que os documentos dizem:**

- **ABUP Show:** 292 expositores levantados e enriquecidos em planilha (`conversas/claude/Ti01/2026-02/2026-02-05_levantamento-de-expositores-da-abup-show_7094cf21.md`).
- **Calendário de feiras:** pedido em 28/04 e em 16/10/2026, com abordagem de expositores (`conversas/gemini-web/Ti02/2026-04/2026-04-28_calendario-de-feiras-para-brindes-corporativos_a2bf5d27.md`; `conversas/gemini-web/Ti02/2026-10/2026-10-16_guia-de-feiras-para-brindes-corporativos_25616f5f.md`; `.../2026-10-19_prospeccao-de-expositores-em-grandes-feiras_35191c53.md`).
- Os expositores compram brindes para o estande, por isso a abordagem é meses antes da feira.

**Texto pronto:**

> **Feiras:**
> - a inteligência comercial mantém um calendário de feiras: ABUP, Hospitalar, FEICON, APAS e outras;
> - baixa a lista de expositores e a passa pelo Lux, que confere o CNPJ e acha os decisores de Marketing e Eventos;
> - entrega ao Singu, depois da checagem "já tem dono?" (C6-B-04);
> - o expositor é abordado **meses antes** da feira, quando decide os brindes do estande.

---

### C6-B-06 — Perfil de cliente ideal (ICP) nas palavras do dono

**Tipo:** LACUNA. O manual não tem CNAE, capital social nem os compradores-alvo.

**Onde entra:** P01; Parte 4.1; ficha do Lux.

**O que os documentos dizem:**

- **02/03/2026:** "empresas grandes; quem compra é compras, marketing e RH, quase nunca o dono; o LinkedIn é a rede de trabalho deles, o Instagram é pessoal" (`conversas/claude/Ti01/2026-03/2026-03-02_raspar-seguidores-do-instagram_ece0e83c.md`).
- **"Atendemos apenas empresas de médio a grande porte"** (Gemini, 10/2026; mesma lista de prospecção).
- **27/09/2026:** filtro por **capital social mínimo** e CNAE no formulário de busca (sessão `cQyLJFL3`).
- **15/09/2026:** setores que mais compram (financeiro, tecnologia, saúde/farma, varejo, energia, agro, imobiliário, telecom, RH/consultorias), e **set–out é quando se decide o fornecedor do Natal** (Radar).

**Texto pronto:**

> **Perfil de cliente ideal:**
> - empresas de **médio e grande porte**, filtradas por **CNAE** e **capital social mínimo**;
> - os decisores são **Compras, Marketing, RH e Eventos**, quase nunca o dono da empresa;
> - o canal de pesquisa é o LinkedIn (rede de trabalho), não o Instagram pessoal;
> - época quente: **setembro e outubro**, quando as empresas escolhem o fornecedor do kit de fim de ano.

---

### C6-B-07 — Regras de cadastro de empresa (2026)

**Tipo:** LACUNA, com parte em DIVERGÊNCIA HISTÓRICA.

**Onde entra:** P01; Parte 2.1, linha "Clientes"; ficha do Singu.

**O que os documentos dizem:**

- **`memorias-claude/Ti01/projects/MURILO - DEV/ways-of-working.md`:**
  - nenhuma gravação sem plano aprovado (a frase de liberação é "PODE INSERIR");
  - conferir duplicado antes e confirmar depois;
  - cadastrar só a matriz, salvo pedido de filiais;
  - empresa baixada entra como inativa;
  - CNPJ no formato `00.000.000/0000-00`;
  - separar dado confirmado de dado deduzido;
  - conflito de endereço entre fontes é apontado, nunca resolvido em silêncio.
- **Projeto de cooperativas, REGRA 05:** busca de empresa primeiro na base própria (nome no CRM, fantasia, site), nunca de memória.
- **Sicredi (Aquarella, 13/10):** o site oficial da cooperativa é a fonte que vale; conflito com o BCB vai ao dono.
- **IMPORTAÇÃO – CNPJÁ:**
  - CNPJ só é aceito com nome + cidade ou nome + telefone;
  - cooperativas de crédito ficaram fora daquele lote de casamento.
- **Divergência histórica:** em julho de 2026, cada cadastro foi gravado em **dois bancos**, com o mesmo identificador: o do Singu e o "Banco 1"/"SUPABASE TESTE MURI". Fontes: `conversas/claude/Ti01/2026-07/2026-07-13_plano-de-cadastro-de-empresa-com-validacao-de-duplicatas_9f9bcae4.md` e `.../2026-07-13_plano-de-cadastro-de-empresa-com-validacao-de-dados_ad68f103.md`.

**Texto pronto (P01, regras de cadastro):**

> - **Antes de gravar:** procurar a empresa no Singu (CNPJ, nome, fantasia, site). Se já existe, **completar** e não duplicar.
> - **CNPJ:** sempre no formato `00.000.000/0000-00` e confirmado na Receita com nome + cidade ou nome + telefone; só o nome não basta.
> - **Matriz e filiais:** cadastrar a matriz; filiais só quando o vendedor pedir. Empresa baixada entra como inativa.
> - **Conflito entre fontes:** o **site oficial** da empresa vale, sobretudo em cooperativas; o conflito é anotado para o coordenador decidir.
> - **Cada dado** guarda a sua fonte e se é confirmado ou deduzido.
> - **Gravar em dois bancos**, como em jul/2026, é histórico: o único banco é o Singu.

---

### C6-B-08 — Cuidados de custo, termos de uso e LGPD na captação

**Tipo:** LACUNA (o manual só tem "não coletar religião").

**Onde entra:** P01; Parte 4.1; ficha do Lux.

**O que os documentos dizem:**

- A conta da Apify foi **bloqueada** depois de estourar o limite mensal no começo do ciclo, com desperdício em execuções abortadas e buscas repetidas (`projetos-claude/Ti01/Apify - API/PROJETO.md`).
- A Lusha bloqueia login automático: o cookie é renovado à mão (`LUSHA - API/PROJETO.md`).
- O acesso ao LinkedIn com cookie de sessão pessoal foi recusado pelo assistente (17/07).
- A raspagem do Instagram viola os termos da plataforma.

**Texto pronto:**

> **Na captação:**
> - toda ferramenta paga tem **teto de gasto por busca** e não repete busca já feita;
> - não usar a conta pessoal de colaborador no LinkedIn ou Instagram;
> - não tentar furar CAPTCHA nem bloqueio de sites;
> - não investigar pessoa física;
> - de pessoas, guardar só dados profissionais (nome, cargo, e-mail e telefone corporativos), sempre com a fonte;
> - quem pedir para sair é marcado no Singu e ninguém mais o contata.

---

### C6-B-09 — Marketing: canais que existem e lacunas

**Tipo:** LACUNA. A Parte 4.15 diz "Marketing: sem sistema dedicado; sem pessoa identificada" (linha 998).

**Onde entra:** Parte 4.15, Marketing; P04 e P05.

**O que os documentos dizem:**

- **FreeShop.** A Promo é **anunciante no FreeShop** (marketplace de brindes) e queria provas de que recebe poucos orçamentos, para renegociar (`conversas/claude/Ti01/2026-03/2026-03-13_analise-do-site-freeshop_f71a8eb5.md`). Segredo no arquivo.
  - Cuidado: nessa sessão foram testadas falhas de segurança da plataforma de terceiro. Isso não deve virar prática.
- **Google.** O **perfil da empresa no Google foi removido em 28/07/2025**. A empresa já tinha anunciado no Google Ads e abriu reclamação e contestação (`conversas/claude/Ti01/2025-08/2025-08-05_promo-brindes-profile-deactivation-dispute_0a09b91a.md`).
- **E-mail marketing (23/06/2026)**, desenho para a base de clientes (`conversas/claude/Ti01/2026-06/2026-06-23_arquitetura-de-email-marketing-sem-cair-no-spam_8f196acb.md`):
  - subdomínio próprio de envio;
  - descadastro em 1 clique;
  - lista de bloqueio no banco;
  - aquecimento de 4 semanas;
  - primeiro envio só aos clientes mais engajados;
  - até 5 mil contatos.
- **SEO do site (21/01/2026):** preparação do banco de produtos antes da carga (`conversas/claude/Ti01/2026-01/2026-01-21_produtos-seo-rankeamento_47dc1d64.md`).
- **Datas comemorativas (23/01/2026):** só uma pesquisa, sem regra.

**Texto pronto (4.15, Marketing):**

> **Canais existentes:**
> - anúncio no marketplace FreeShop (medir quantos orçamentos chegam por ele);
> - Google Ads e perfil no Google: o perfil foi removido em 28/07/2025 e precisa ser recuperado ou recriado;
> - site com SEO.
>
> **E-mail marketing para a base:**
> - sai de um **subdomínio separado**;
> - tem descadastro em 1 clique, respeitado em todos os sistemas pelo Singu;
> - começa devagar (4 semanas de aquecimento, primeiro os clientes que mais respondem);
> - horário de segunda a sexta, 8h–18h (regra já existente, linha 1151).

---

### C6-B-10 — Artes: uso consciente do Freepik

**Tipo:** LACUNA.

**Onde entra:** Parte 4.4, Artes – Criação.

**O que os documentos dizem** (`conversas/gemini-web/Ti02/2026-09/` e `conversas/gemini/Ti02/2026-09/`, de 29–30/09/2026):

- 250 mil créditos comprados acabaram em menos de 1 mês.
- Criar um banco de imagens compartilhado, num grupo próprio, para cada designer não bagunçar a organização da outra.
- Os créditos ficam **só para kits, eventos e mockup personalizado**, não para produto comum.
- A comunicação sai da coordenação de Tecnologia e Processos.

**Texto pronto:**

> **Banco de imagens (Freepik):**
> - antes de gerar, procurar no banco compartilhado da equipe de Artes;
> - créditos só para **kits, eventos e mockup personalizado**;
> - toda imagem gerada vai para o banco compartilhado, sem mexer na pasta de outro designer.

---

### C6-B-11 — Política de acesso: WhatsApp de atendimento e e-mails corporativos

**Tipo:** LACUNA.

**Onde entra:** Parte 5.10 (regras para todos os cargos); P05; Zapp ("Zapp por departamento", RN-30); DP V3, identidade e acesso.

**O que os documentos dizem:**

- **Whaticket, 10/02/2026:** a colaboradora da Logística passou a ver **só as conversas atribuídas a ela**. É a "política de acesso para o Whaticket e demais plataformas" (`conversas/gemini-web/Ti02/2026-02/2026-02-10_mudanca-de-permissoes-whaticket_fe621a33.md`).
- **10/08/2026:** a regra foi reforçada depois de um incidente de perda de dados (`conversas/gemini-web/Ti02/2026-08/2026-08-10_acesso-ao-whaticket-nova-politica_f0a2dba4.md`).
- **E-mail, 04/11/2026** (`conversas/gemini-web/Ti02/2026-11/2026-11-04_nova-politica-de-seguranca-para-e-mails-corporativos_6eaaf362.md`):
  - senha de e-mail corporativo criada e trocada **só pelo TI**;
  - controle das senhas com a TI;
  - auditoria dos e-mails para o controle das aprovações do Financeiro.

**Texto pronto (5.10, nova linha):**

> **Acesso mínimo a conversas e e-mail:**
> - no WhatsApp de atendimento, cada colaborador vê **só as conversas atribuídas a ele**; o histórico de outro colega é pedido ao coordenador;
> - a senha de e-mail corporativo é criada e trocada **só pelo TI**;
> - os e-mails de aprovação de pedido podem ser auditados pelo Financeiro.
>
> Origem: decisões de fev, ago e nov/2026, depois de perda de dados.

---

### C6-B-12 — Aprovação do pedido por e-mail: detalhe que confirma o P17

**Tipo:** confirmação (já no manual, V5-07), com um complemento pequeno.

**Onde entra:** P17 (linha 620).

**O que o documento diz** (`conversas/gemini-web/Ti02/2026-10/2026-10-14_ajuste-de-modelo-de-aprovacao_801f45fe.md`):

- Modelo de mensagem: prazo confirmado, arte e quantidade aprovadas, CNPJ de faturamento, dados de entrega.
- Recebida a aprovação, encaminhar **a conversa de e-mail inteira, não só a última resposta**, ao Faturamento (Clarkson Gabriel), com o PDF, para análise junto com a aprovação no sistema.

**Texto pronto (P17, acrescentar):**

> Ao encaminhar ao Financeiro, vai **a conversa inteira** (todas as mensagens), não só a resposta "APROVADO".

---

### C6-B-13 — Lições trabalhistas e de cobrança que tocam o processo (sem caso pessoal)

**Tipo:** LACUNA.

**Onde entra:** P44, Comissão; Parte 4.13, Cobrança; DP V3.

**O que o documento diz** (`memorias-claude/Ti01/projects/Danila/labor-and-billing-principles.md`):

- A comissão entra na base de cálculo da hora extra do vendedor interno com controle de jornada (Súmula 340 do TST). O vendedor externo do art. 62, II, não tem hora extra.
- A autorização dada por funcionário do cliente em nome da empresa (e-mail ou WhatsApp) obriga o cliente, mesmo que ele saia depois.
- O e-mail de cobrança do Financeiro não é notificação extrajudicial.
- Na regularização de cobrança, o pedido de desculpas vale só para o atraso administrativo, nunca para a cobrança.

**Texto pronto:**

> - **P44:** a comissão do vendedor interno entra no cálculo da hora extra (Súmula 340 do TST); o DP V3 calcula com salário + comissão.
> - **Cobrança (P36):** a autorização dada por funcionário do cliente vale como prova de compra, mesmo por WhatsApp. **Isso não muda a RN-24**, que exige e-mail corporativo para formalizar: serve só para cobrar.
> - O e-mail de cobrança é administrativo e não tem forma de notificação judicial.

---

### C6-B-14 — Envio de presentes a clientes (2025)

**Tipo:** DIVERGÊNCIA HISTÓRICA / pendente de decisão do dono.

**Onde entra:** P45, recompra e relacionamento.

**O que o documento diz** (`conversas/claude/Ti01/2025-05/2025-05-30_gift-tracking-apps-script-project_6861544a.md`):

- A Promo "presenteia clientes pelos pedidos".
- Havia uma planilha de envio de presentes com baixa de estoque: data, cliente, "especialmente para" (a pessoa), presente, quantidade, e consulta por cliente e por pessoa.

**Texto pronto:**

> Em 2025 a Promo dava presentes a clientes por pedido, controlados em planilha com baixa de estoque. **Falta decidir** se isso continua. Se continuar, o registro vai para o Singu (contato que recebeu) e o Estoki (baixa).

---

### C6-B-15 — Golpe com domínio falso em nome de cooperativa cliente

**Tipo:** LACUNA (segurança comercial). É só a lição; o caso foi excluído.

**Onde entra:** P05; Parte 5.10.

**O que o documento diz** (`conversas/claude/Joaquim995/2026-10/2026-10-29_rastreamento-osint-de-pessoa_b94ff0bd.md`, apenas classificado): uso de domínio parecido com o de uma cooperativa para enganar.

**Texto pronto:**

> Pedido ou pagamento que chega de **domínio de e-mail diferente** do cadastrado no Singu para aquela empresa é conferido por telefone antes de seguir. Isso é compatível com a RN-24: só vale contato cadastrado.

---

### Itens conferidos e já cobertos, ou sem regra nova

- **Gamificação "corrida" mensal entre 10 e 20 vendedores** (`conversas/claude-design/Ti01/2026-04-18_corrida_08260ce7.md`): já coberta por meta e ranking no Champions.
- **Condições de frete por valor de venda (05/11):** V5 já leu.
- **Nome do bot de Logística "LogiPromo" (21/11)** e **logo do Sentinela:** só identidade visual.
- **Rosa Plataformas, sugestão de kit (27/11):** atendimento de um caso.
- **Joaquim995 e Aquarella:** os itens desta fatia tratam da Promo. Exceções:
  - a investigação OSINT de pessoa e o RESOLUÇÃO-ABACAXIS (jurídico), excluídos;
  - a sessão de 22 mil chats do Whaticket (`claude-code-nuvem/Joaquim995/…2026-10-27`), classificada pelo resumo, pois aponta "carteira parada" e configuração multi-número;
  - Aquarella: Sicredi, lido; Devin local, técnico.

---

## 3. Os 5 achados mais fortes

1. **C6-B-LUX:**
   - 14 fontes e todos os campos de empresa e de contato ficaram mapeados;
   - hoje nada vai do Lux ao Singu: a saída é o Bitrix, uma base paralela e planilhas;
   - há texto pronto para P01, para a ficha do Lux e para a Parte 2 (Singu dono, Lux só alimenta).
2. **C6-B-01 e C6-B-02:** a Fase 0 real roda numa base paralela (`prospeccao` na AtomicaBR) e em planilhas de 50 empresas por vendedor, com regras do dono (maior capital repartido por igual, matriz e filial juntas, sem repetir) que não estão no manual.
3. **C6-B-03:** em 18/11/2026 as empresas não ativadas do Bitrix ficaram visíveis a todo o time Closer como observador, e Murilo cadastra e repassa. Isso é a "verdade de hoje" da P02.
4. **C6-B-04 e C6-B-05:** faltam no manual a consulta "empresa já tem dono? sim/não" e as feiras como canal, com abordagem meses antes.
5. **C6-B-11:** faltam as políticas de acesso do dono: cada um vê só as próprias conversas; senha de e-mail só pelo TI; e-mails de aprovação auditáveis.

---

## 4. Segredos encontrados (não copiados)

Segredo em:
- `conversas/claude/Ti01/2026-03/2026-03-02_adicionar-credencial-no-n8n_6b45ab0a.md`
- `conversas/claude/Ti01/2026-03/2026-03-04_raspagem-instagram-cooperativas-de-credito_a5eb0443.md`
- `conversas/claude/Ti01/2026-03/2026-03-06_analise-01_5d3d6eef.md`
- `conversas/claude/Ti01/2026-03/2026-03-07_analise-api-01_a63117fc.md`
- `conversas/claude/Adm01/2026-03/2026-03-08_analise-api-01_c78457ad.md`
- `conversas/claude/Adm01/2026-03/2026-03-09_analise-api-01_cb974659.md`
- `conversas/claude/Adm01/2026-03/2026-03-20_cresol-01_68b5ec5e.md`
- `conversas/claude/Adm01/2026-03/2026-03-23_lux-01_5a2fcae1.md`
- `conversas/claude/Adm01/2026-03/2026-03-25_google-places-promo_ad7c2f8c.md`
- `conversas/claude/Ti01/2026-03/2026-03-13_analise-do-site-freeshop_f71a8eb5.md`
- `conversas/claude/Ti01/2026-07/2026-07-14_lux-lusha-lead-contact-03_3a74e402.md`
- `conversas/claude/Ti01/2026-07/2026-07-17_dividindo-missao-global-em-30-tarefas_f1eb64c4.md`
- `projetos-claude/Ti01/RASPAGEM INSTAGRAM - AUTOMAÇÃO/PROJETO.md`
- `projetos-claude/Ti01/LUX - INFO/PROJETO.md`
- `projetos-claude/Ti01/XBZ - SCRAPING - IMAGENS/docs/*Credenciais.txt`

Esses segredos estão em texto aberto no Acervo e precisam ser trocados (fora do escopo desta leitura).

---

## 5. Lista completa de itens

Arquivo: `~/projetos/_tmp/claude/manual/validacao/COB-C6-parteB-itens.tsv`. Colunas: assunto, seção do LEIAME, caminho, situação.

| Situação | Significado |
|---|---|
| `aberto e lido` | Os 18 itens abertos por inteiro |
| `lido: falas do dono + resumo` | As conversas e sessões de prospecção e marketing |
| `não relido: coberto pelo fork A/D (Adm01)` | Projetos, memórias e artefatos da Adm01 |
| `excluído: …` | Pessoal, OSINT ou jurídico com nomes; triado, sem copiar dado |
| `classificado pelo resumo: …` | Técnica, revisão de PR, sessão de agente ou pessoal/jurídico não aberto |
| `· segredo no arquivo` | Marca adicional nas 41 linhas que apontam para arquivo com segredo |

Arquivos de apoio em `~/projetos/_tmp/claude/manual/validacao/c6b/`:

| Arquivo | Conteúdo |
|---|---|
| `prospeccao.txt`, `marketing.txt` | LEIAMEs lidos |
| `x/prosp-turns.txt`, `x/mkt-turns.txt` | Falas do dono, com segredos mascarados |
| `demais1.txt` | Filtro dos demais assuntos |
| `inventario.py` | Gerador da lista |
