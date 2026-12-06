# COB-C6 — Cobertura do Acervo-IA: projetos Adm01/Ti02/Ti10/Joaquim995/Aquarella, assuntos, NotebookLM, linha do tempo e memórias Adm01

Validador C6 · 06/12/2026 · somente leitura · caminhos relativos a `~/Acervo-IA/`, salvo indicação.
Comparação feita por busca no manual 1.1 e em `~/projetos/_docs/ECOSSISTEMA/` (capítulos, dossiês, anexos).
Precedência aplicada: **regra do dono de 06/12/2026** (o Promo Lux absorve redes sociais e fontes públicas e **alimenta** o Singu; o Singu é o dono do cadastro) > decisões de 25–26/11 (README dos planos §4, §7, §7.3) e DD da Parte 10 > documento antigo (que entra como "divergência histórica").
Nenhum segredo foi copiado (só "segredo em <arquivo>", nos anexos); nenhum dado pessoal além de nome e cargo.

O trabalho foi feito em quatro partes, anexadas inteiras ao fim deste arquivo (cada uma com seus achados completos e sua lista de arquivos):
- **Anexo A** — projetos do Claude (`projetos-claude/Adm01` não lidos, `Ti02`, `Ti10`, `Joaquim995`, `Aquarella`).
- **Anexo B** — `assuntos/` (prospecção e marketing inteiros; os demais pelo LEIAME). A lista item a item está em `~/projetos/_tmp/claude/manual/validacao/COB-C6-parteB-itens.tsv`.
- **Anexo C** — `projetos-notebooklm/Adm01/` (bitrix-2026 inteiro e os demais) e `linha-do-tempo/` (24 meses).
- **Anexo D** — `memorias-claude/Adm01/`.

---

## 1. Resumo

| Sub-fatia | Total | Lidos integralmente | Lidos por estrutura / resumo / trecho | Já lidos pela V5 (não relidos) | Excluídos (motivo) |
|---|---|---|---|---|---|
| (a) Projetos do Claude: 138 projetos (Adm01 115, Ti02 13, Ti10 1, Joaquim995 5, Aquarella 4) | **546 arquivos** | 58 | 9 em trechos de regra/decisão; 68 PROJETO.md técnicos lidos em propósito e estado; 351 por estrutura (manual de API de terceiro, código, versões duplicadas) | 14 | 46 (5 de credenciais; 41 de processos trabalhistas, exame de saúde e caso criminal) |
| (b) Assuntos: 29 páginas + 2 listas | **11.440 itens únicos** (19.706 linhas) | 19 abertos por inteiro; prospecção e marketing: LEIAME inteiros | 195 pelas falas do dono + resumo (prospecção/marketing); 10.670 pelo resumo de uma linha | 526 itens Adm01 cobertos pelas partes A/D | 30 (pessoal, OSINT de pessoa, processos judiciais com nomes) |
| (c) NotebookLM: 22 cadernos | **243 arquivos** | 18 (bitrix-2026 inteiro: 4; fontes da Promo nos fluxos: 12; SM Revenda: 2) | 1 em trecho; 148 por estrutura (material de terceiros, guias de API XBZ/Stricker); 58 duplicatas confirmadas por conteúdo | 13 | 5 cadernos "untitled" vazios (0 fontes) |
| (d) Linha do tempo | **24 arquivos mensais**, 11.862 linhas | 5 meses linha a linha (2024-10, 2024-11, 2025-01, 2025-04, 2026-12) + 63 itens linkados abertos | 19 meses por filtro de palavra e tema; as ~600 linhas de prospecção, Lux, Sales Machine, marketing, gestão, vendas, RH e e-mail lidas uma a uma | — | 1 item recusado (contrato PJ: regra do brief) |
| (e) Memórias Adm01 | **285 arquivos** | 150 | 125 por estrutura (memórias técnicas: infra, MCP, deploy, Evolution, Hermes, Zapp técnico — com busca de termos de negócio) | 4 (+5 já citados por dossiês, relidos) | 10 (dois casos trabalhistas e um de saúde) |

**Correção para o anexo `COBERTURA-DAS-FONTES.md` §5.3:** a conta **Aquarella não é outra empresa**; é conta auxiliar com projetos da Promo (Promo Gifts V4, Singu cooperativas, scripts de repositório), todos técnicos ou vazios (Anexo A, §1). Ti02 continua com 13 projetos vazios; Ti10 só tem prompts de engenharia; Joaquim995 trata da Promo, mas os 2 projetos com conteúdo são casos jurídicos de pessoas (excluídos).

**Os 5 achados mais importantes**
1. **C6-LUX (consolidado, regra do dono de 06/12):** o manual diz que o Lux "varre fontes e cadastra no Singu", mas não diz quais fontes, quais dados de empresa e de contato, como chegam ao Singu, nem com que cuidado de LGPD. Abaixo, o texto pronto para P01, ficha do Lux (Parte 6) e Parte 2.1, juntando as quatro partes (14 fontes; cascata grátis → pago; 4 departamentos-alvo; sinais de compra; 4 caminhos paralelos de hoje; LGPD).
2. **Cadastro único do Singu — regras do dono que faltam** (C6-A-01, A-03, A-04, D-02, D-03, D-08, B-07, B-11): checagem de duplicidade em 4 formas antes de gravar; "o cadastro do Singu é a única fonte; Banco Central e Receita só validam"; padrão de nome das cooperativas e hierarquia Confederação → Central → Singular → PAC; matriz "quem vê o quê" decidida em 24/09/2026 (vendedor vê só a própria carteira; cada departamento vê o seu tipo de contato).
3. **Fase 0 real hoje roda fora do Singu e sem regra de "empresa livre"** (C6-B-01, B-02, B-03, B-04, C-02, C-01): base paralela `prospeccao` no Supabase AtomicaBR com saída em planilha (contra "nenhuma informação sai do sistema"); planilhas de 50 empresas por vendedor com regras de divisão do dono; nenhuma consulta "esta empresa já tem dono?" — isso travou a prospecção de feiras em 27/08/2026; regulamento de carteira de 28/01/2026 com prazos por origem (12/12/6 meses, teto de 20 inativas) diverge da RN-03 (vale a RN-03).
4. **Marketing e canais de entrada existem na prática e o manual diz "sem pessoa e sem sistema"** (C6-B-05, B-09, C-06, C-14, A-07, A-12, D-09, A-13, D-17): Freeshop e Google como canais (fala do dono de 29/09/2025), feiras (ABUP Show, 292 expositores), e-mail marketing, política proposta de disparo em massa pelo WhatsApp (500/dia por número, 200 por envio, janela de 180 dias, "PARE"), SMS com três escolhas de provedor diferentes, autenticação do domínio de e-mail.
5. **Decisões do dono fora do manual em outras áreas:** vendedores de CLT para PJ/representante em home office (25/10/2026, C6-C-15, não verificado se feito); premiações do comercial rodando no n8n (C6-C-04); ponto — colaborador usa só o DP V3, espelho continua assinado no papel, **contradiz** a ficha do DP V3 (C6-D-11); saldo a faturar × saldo a remeter independentes (C6-D-10).

---

## 2. Achados

### C6-LUX — Promo Lux: fontes, dados captados, caminho até o Singu, quem opera e LGPD (consolidado de C6-A-LUX, C6-B-LUX, C6-C-LUX e C6-D-LUX)

- **Tipo:** LACUNA + DIVERGÊNCIA HISTÓRICA (o que existe hoje e o desenho de mar/2026 diferem do alvo).
- **Onde entra:** Parte 3, Fase 0, P01 (linha 588) e P02 (linha 589, lista de entradas); Parte 4.1 Inteligência de Dados (linhas 822–833); Parte 5.2, cargos Analista de Inteligência de Dados/LDR e Coordenador(a) Comercial (linhas 1027–1030); Parte 6, ficha do Promo Lux V2 (linhas 1584–1660) e tabela de integrações externas (linhas 4065–4071); Parte 2.1, linha "Clientes" (linha 318); RN-27, RN-03, DD-03, DD-38, V5-38, SI-11.
- **Regra que manda:** regra do dono de 06/12/2026 — o Lux absorve informação de redes sociais e outras fontes públicas e **alimenta** o Singu; o **Singu é o dono do cadastro**.

**O que os documentos dizem (evidência detalhada nos anexos A, B, C, D, na seção "-LUX" de cada um):**

1. **Fontes já usadas ou estudadas pela Promo:**

| Fonte | O que entrega | Situação | Evidência principal |
|---|---|---|---|
| Receita Federal / **CNPJá** (e base CNPJ no BigQuery, BrasilAPI, OpenCNPJ) | Empresas por CNAE e UF, filtro de capital social mínimo; razão social, situação, CNAEs, porte, sócios, endereço real da filial. Casamento de CNPJ só aceito com nome + cidade ou nome + telefone (72,7% de 64.930 casaram) | Usado | `projetos-claude/Ti01/IMPORTAÇÃO - CNPJÁ/PROJETO.md`; `projetos-claude/Adm01/MURILO - DEV JUNIOR/PROJETO.md`; `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-09/2026-09-27_*` |
| Registro.br (RDAP) | CNPJ do dono do domínio `.br` do site | Testado | `projetos-claude/Ti01/IMPORTAÇÃO - CNPJÁ/PROJETO.md` |
| **Site oficial** da empresa | Fonte que vale em conflito, sobretudo nome e hierarquia das cooperativas; localizador de agências da Cresol (983 agências: endereço, coordenadas, e-mail 96%, telefone 94%) | Usado | `projetos-claude/Adm01/BANCO DE DADOS - CRESOL/docs/GUIA_RASPAGEM_CRESOL.md` §1, §8 |
| Banco Central (OLINDA) e portal do Sicoob | Hierarquia das cooperativas (12.372 registros); instável, só para conferência | Usado | `projetos-claude/Ti01/COOPERATIVAS DE CRÉDITO - CADASTRO/PROJETO.md` |
| **Google Maps / Google Meu Negócio** | Raspador próprio na VPS ("Gmaps \| Promo"): 42 campos por empresa (34 + 8 redes sociais, WhatsApp tirado do site), e-mail em ~75% dos casos; também a API Places (desligada por flag) | Construído, `scrape_results` = 0 hoje | `memorias-claude/Adm01/projects/GOOGLE - PLACE - RASPAGEM - PROJETO PROMO/gmaps-promo.md`; manual linha 4065 |
| **LinkedIn** | Pessoas por empresa e departamento, via Lusha (painel interno por cookie), LeadContact (e-mail e celular do perfil, usa a sessão do usuário), PhantomBuster (IP residencial; agente "LinkedIn Search - Sicoob", 120 empresas), Apollo | Parcial | `memorias-claude/Adm01/projects/LUX - SCRAPING/learnings.md`; `projetos-claude/Ti01/LUSHA - API/PROJETO.md`; `projetos-claude/Adm01/ANÁLISE - API - PHANTOMBUSTER/docs/PHANTOMBUSTER_UNIFICADO.md` §3.1 |
| **Instagram** | Só perfis de empresa: perfis oficiais das cooperativas (462 vínculos; Sicoob 347, Sicredi 248…), seguidores de concorrentes, posts de "kit de fim de ano" (Apify, Bright Data, HikerAPI) | Parcial; fila vazia | `projetos-claude/Ti01/RASPAGEM INSTAGRAM - AUTOMAÇÃO/PROJETO.md` |
| **Facebook** | Busca manual do contato, com login da Promo | Só em 2024 (manual de Prospecção Ativa) | `projetos-notebooklm/Adm01/fluxos-de-trabalho-promobrindes_8926772e/fontes/processos-prospec-ativa-pdf_efc6055b.md` |
| TikTok / YouTube (Sherlock pela Apify) | Verifica o mesmo usuário em outras redes | Só estudo (OSINT) — não usar em prospecção | `projetos-claude/Ti01/SHERLOCK - APIFY - RASPAGEM REDES SOCIAIS/PROJETO.md` |
| **Gupy** | Vagas abertas em Compras, Eventos, Marketing, RH: sinal de compra e pista do decisor | Estudo mar/2026 | `conversas/claude/Adm01/2026-03/2026-03-24_lux-gupy_6a85e0ef.md` |
| **Portal da Transparência (NF-e federais, ZIP mensal) e PNCP (licitações)** | Órgãos que compram brindes (fornecedor, comprador, item) | Estudo; o dono disse que vai planejar e implantar | `projetos-claude/Adm01/LUX - SCRAPING/PROJETO.md` ("On the horizon") |
| CAGED / RAIS | Contratação por CNPJ + ocupação, sem nome nem CPF (molde para achar a pessoa no LinkedIn) | Estudo | `memorias-claude/Adm01/projects/LUX - SCRAPING/learnings.md` |
| Portais de compras de empresas | Inventário de mais de 200 portais de cadastro de fornecedor | Estudo (pesquisa de IA) | `conversas/claude/Adm01/2026-04/2026-04-02_lux-portais-de-compra_ed826695.md` |
| **Feiras do setor** | Lista de expositores (ABUP Show fev/2026: 292 empresas; calendários de feiras abr e out/2026) | Usado à mão | `conversas/claude/Ti01/2026-02/2026-02-05_levantamento-de-expositores-da-abup-show_7094cf21.md`; `conversas/gemini-web/Ti02/2026-10/2026-10-19_prospeccao-de-expositores-em-grandes-feiras_35191c53.md` |
| Freeshop (guia de brindes) e Google (anúncio) | Lead que chega por anúncio (canal de entrada, não raspagem) | Usado | `conversas/gemini-web/Adm01/2025-09/2025-09-29_estrutura-do-departamento-comercial_36838ada.md` (fala do dono) |
| Escavador | Etapa "CONSULTA ESCAVADOR" na SPA 2212 do Bitrix; não aparece na prospecção | **Uso NÃO VERIFICADO** | `projetos-claude/Adm01/ASAAS - N8N - BITRIX24/docs/DOCUMENTACAO-MESTRE-BITRIX24.md:4961` |

2. **Ordem de busca (desenho de mar/2026, memória `LUX - SCRAPING/stack-and-endpoints.md`):** primeiro as fontes públicas e grátis (Receita/CNPJ, Google Maps próprio, sites, Gupy, Portal da Transparência, PNCP, CAGED), por último as pagas (Lusha, Apollo, LeadContact, PhantomBuster, BrightData), com registro de consumo (`api_usage`). A conta da Apify foi bloqueada por estourar o limite do mês em poucos dias (buscas repetidas).
3. **Alvos:** cooperativas de crédito (Sicoob, Sicredi, Cresol, Unicred…), órgãos públicos federais e empresas de médio e grande porte do ICP (filtro por CNAE e capital social mínimo — C6-B-06). **Departamentos-alvo do decisor:** Marketing/Comunicação, Compras/Suprimentos, Feiras e Eventos, RH/Gente & Gestão (2 a 3 decisores por empresa).
4. **Dados captados:**
   - **Empresa:** CNPJ (com máscara), razão social, nome fantasia, "nome no CRM", matriz/filial, situação na Receita, CNAE principal e secundários, capital social, porte, ramo, grupo econômico, data de fundação, endereço padronizado com código IBGE e coordenadas, telefone fixo e celular corporativo (três formatos), e-mail, site, redes sociais, WhatsApp, logo e cores da marca, Place ID do Google, nota e avaliações do Google; nas cooperativas, confederação → central → singular → PAC e código de 4 dígitos; prioridade A/B/C; nota ICP 0–100. Fontes: `projetos-claude/Adm01/BANCO DE DADOS  - SUPABASE - EMPRESAS/PROJETO.md` ("REGRA SICREDI ENRIQUECIMENTO"); `conversas/claude/Adm01/2026-07/2026-07-09_campos-obrigatorios-para-cadastro-de-empresa_8f51d94e.md`.
   - **Contato/stakeholder:** nome e sobrenome, cargo, departamento, senioridade, endereço do LinkedIn (chave única), e-mail corporativo (pelo padrão de e-mail da empresa + verificação SMTP) e telefone de trabalho — cada dado com a fonte anotada; situação (novo, contatado, aguardando, interessado, não interessado, convertido); marca de duplicado. Fonte: tabela `prospeccao.contatos` (`claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-09/2026-09-15_*`); `memorias-claude/Adm01/projects/LUX - SCRAPING/overview.md`.
   - **Sinais de compra:** vaga aberta na área compradora; compra pública de brindes (NF-e, PNCP); post de kit de fim de ano; expositor em feira; época do ano (set–out se decide o fornecedor do Natal); "seguir em comum" no LinkedIn/Instagram vale mais que curtida ou comentário (fala do dono, `LUX - SCRAPING/PROJETO.md`).
5. **Como chega ao Singu:**
   - **Hoje, quatro caminhos paralelos, nenhum pela ponte Lux → Singu:** (a) n8n → Bitrix (SPA 1328; o Gmaps mandava lead com origem "Gmaps \| Promo"); (b) schema `prospeccao` no Supabase **AtomicaBR** (set–out/2026, 43 empresas do "Radar", contatos tirados em planilha); (c) planilhas do CNPJá distribuídas aos vendedores (C6-B-02); (d) gravação direta no banco do Singu, por webhook ou à mão (cooperativas, CNPJ; em jul/2026 cada cadastro foi feito em dois bancos).
   - **Desenho de mar/2026 (divergência histórica):** "Bitrix fora; tudo no Supabase"; contatos enriquecidos gravados no banco do **catálogo do Promo Gifts** (`enriched_contacts`, `enrichment_log`, `company_email_patterns`, `api_usage`). Plano de 09/03/2026: botão "Lux" na ficha do Singu para enriquecer cadastro existente. O Singu ainda tem um módulo "Lux Intelligence" (`lux_intelligence`) e "CNPJ Cache" marcados como "não usados, avaliar".
   - **Alvo (LX-01 e regra de 06/12):** empresa nova entra no Singu como "não ativada" e vai ao rodízio (RN-03); empresa que já existe só é completada, sem trocar o vendedor dono; o Singu confere duplicidade antes de gravar (CNPJ com e sem máscara, nome no CRM, razão social — C6-D-02); o vendedor busca stakeholders dentro do Singu (README dos planos, linha 304).
6. **Quem opera:** pela RN-27, só o coordenador comercial e a inteligência comercial. Na prática em 2026: o Diretor operou pessoalmente as sessões de raspagem; Murilo Diniz (cadastro) cadastra empresas novas e repassa ao time; Gabriel ("Prospecção de Empresas", Tecnologia) aparece no Bitrix; Abner (coordenação de Inovações/TI) consultado sobre dono de empresa. SDRs (Andriele Santos, Guilherme França) fazem prospecção ativa, **não** operam o Lux; vendedores recebiam listas prontas — de acordo com a RN-27.
7. **LGPD e termos de uso:**
   - **O que existe:** base legal "legítimo interesse em relação B2B", opt-out por "PARE" e janela de 180 dias para cliente (ADR-007 do Zapp, `projetos-claude/Adm01/ZAPP WEB V2 - REDESIGN/docs/ADR-007-MULTIPLIX.md`, status "Proposto" — aceite NÃO VERIFICADO); visão `contacts_safe` sem CPF, nascimento, família e notas pessoais para departamentos não comerciais (plano de banco único do Singu, etapa 73); dados do CAGED e do Portal da Transparência não trazem nome nem CPF; V5-38 (não coletar religião).
   - **Riscos achados:** sessão/cookie de LinkedIn de pessoa usada no enriquecimento e no PhantomBuster (`conversas/claude/Adm01/2026-03/2026-03-23_lux-01_5a2fcae1.md`); extensão do LeadContact retirada da Chrome Web Store em 03/04/2026 por violar política; login do LeadContact semiautomático (uma pessoa digita o código por e-mail); Lusha usada "sem gastar crédito" pelo painel interno via cookie (já SI-11); raspar Instagram viola os termos da plataforma; pedidos de "contornar CAPTCHA"; base `prospeccao` exportando contatos em planilha, contra a regra "nenhuma informação sai do sistema"; uma análise do Freeshop tentou ler pedidos de outros anunciantes (risco jurídico — não aproveitar).
8. **Divergências a registrar:**
   - Nome do raspador do Google Maps: manual linha 4065 e dossiê Lux dizem "Omkar"; a memória diz imagem `gosom/google-maps-scraper`. **NÃO VERIFICADO** qual roda hoje (VPS não consultada).
   - Cronologia completa das fontes (24/11/2024 a 06/12/2026): Anexo C, C6-C-LUX item 3.

**Texto pronto para colar**

**(1) Parte 3, Fase 0 — P01, coluna "O que acontece" (substitui o texto atual):**
> **Regra do dono (06/12/2026): o Singu é o dono do cadastro; o Lux só alimenta.**
> O Lux procura empresas do perfil ideal (médio e grande porte, por CNAE e capital social; cooperativas de crédito; órgãos públicos) **primeiro em fontes públicas e grátis, por último nas pagas**:
> - Receita Federal e CNPJá (razão social, CNAE, capital, porte, situação, endereço); Registro.br (CNPJ do site);
> - site oficial da empresa (vale em caso de conflito); Banco Central (hierarquia das cooperativas, só para conferir);
> - Google Maps / Google Meu Negócio pelo raspador próprio (telefone, WhatsApp, site, e-mail, até 8 redes sociais);
> - redes sociais **da empresa**: LinkedIn, Instagram, Facebook;
> - sinais públicos de compra: vagas na Gupy, compras de órgãos federais (Portal da Transparência, PNCP), CAGED;
> - listas de expositores de feiras do setor (ex.: ABUP Show);
> - por último, serviços pagos de decisores (Lusha, Apollo, LeadContact, PhantomBuster), com teto de gasto.
>
> Para cada empresa, o Lux dá a **nota ICP** e procura **2 a 3 decisores** em Marketing/Comunicação, Compras/Suprimentos, Feiras e Eventos e RH: nome, cargo, departamento, LinkedIn, e-mail e telefone **de trabalho**. Marca os **sinais de compra** (vaga aberta, compra pública de brindes, kit de fim de ano, feira, época do Natal em set–out, seguir em comum nas redes).
> Tudo vai ao **Singu** com a **fonte e a data de cada dado** (fonte de captação: Lux-Google Maps, Lux-CNPJá, Lux-LinkedIn, Lux-Instagram, feira <nome/ano>, listagem de cooperativa, Freeshop, site, indicação). O Singu confere duplicidade (CNPJ com e sem pontuação, nome no CRM, razão social) antes de gravar: **empresa nova** entra como "não ativada" e vai ao rodízio (P02, RN-03); **empresa que já existe** só é completada, sem trocar o vendedor dono.
> **Operam:** só o coordenador comercial e a inteligência comercial (RN-27).
> **Proibido:** dado sensível (religião, time, saúde, CPF, nascimento, família — V5-38); perfil pessoal de pessoa física; investigar pessoa (OSINT); usar conta ou cookie pessoal de alguém para entrar no LinkedIn; tirar listas de contato em planilha (regra "nenhuma informação sai do sistema").

**(2) Parte 3, P02, item (2) — lista de entradas de lead novo, acrescentar:**
> … site, WhatsApp principal, telefone **e o anúncio no guia Freeshop e no Google** (fala do dono de 29/09/2025).

**(3) Parte 6, ficha do Promo Lux V2 — novo bloco "Fontes, dados e cuidados":**
> **Fontes:** a tabela do P01 (Parte 3). **Ordem:** grátis primeiro (Receita/CNPJá, Google Maps próprio, sites, Gupy, Portal da Transparência, PNCP, CAGED), pagas por último (Lusha, Apollo, LeadContact, PhantomBuster, BrightData, Apify), com consumo registrado e teto por busca.
> **Dados de empresa:** CNPJ, razão social e fantasia, situação, matriz/filial, CNAEs, capital, porte, ramo, grupo econômico, fundação, endereço com IBGE e coordenadas, telefones, e-mail, site, redes, logo e cores da marca, Place ID, vínculo cooperativo, prioridade A/B/C, nota ICP.
> **Dados de contato:** nome, cargo, departamento (Marketing, Compras, Eventos, RH), senioridade, LinkedIn, e-mail e telefone de trabalho, com fonte e data.
> **Saída única: o Singu.** O Lux guarda só a fila de trabalho (fonte, data, nota ICP, situação: encontrada → enriquecida → validada → enviada) e, depois do envio, o `singu_empresa_id`/`singu_contato_id`.
> **Limites técnicos:** o LinkedIn bloqueia buscas feitas de servidor (só roda pela extensão no navegador do operador ou por serviço com IP residencial); o LeadContact exige que uma pessoa digite, de tempos em tempos, o código recebido por e-mail; a Gupy é lida pelo bloco de dados da página; a NF-e federal vem melhor em ZIP mensal.
> **LGPD:** base legal = legítimo interesse B2B, só dado profissional; registrar a origem de cada dado; respeitar o "não quero contato", que vale para todos os sistemas pelo Singu; nada de dado sensível, perfil pessoal, OSINT ou cookie de conta pessoal.
> **Hoje:** a saída é o Bitrix; há ainda a base `prospeccao` no Supabase AtomicaBR, planilhas do CNPJá e cadastros gravados direto no banco. Tudo isso vira **histórico** quando a ponte Lux → Singu (LX-01) existir: o conteúdo é levado ao Singu, sem perder nada, e a cópia é aposentada.
> **Linha nova na tabela "Entradas e saídas":** | Entra | Sinais públicos de compra: Gupy (vagas), Portal da Transparência (NF-e federais), PNCP (licitações), CAGED/RAIS | Empresas que estão contratando ou comprando brindes | download/raspagem | [A CONSTRUIR] — estudo de mar/2026 |

**(4) Parte 2.1, linha "Clientes" — acrescentar:**
> **O Singu é o único dono do cadastro de empresas e contatos; o Promo Lux só alimenta** (regra do dono de 06/12/2026). O Lux, o raspador do Google Maps e os serviços de decisores não guardam cadastro próprio definitivo: o que acham vai ao Singu com a fonte e a data de cada dado; o Singu deduplica e decide. Para auditoria vale só o cadastro do Singu; Receita, Banco Central e raspagens servem para **validar e completar**, nunca como cadastro paralelo. A tabela `companies` do Lux, o schema `prospeccao` do Supabase AtomicaBR, as planilhas de prospecção, os contatos gravados em 2026 no banco do catálogo do Gifts e os cadastros duplicados de jul/2026 são **divergência histórica** a migrar para o Singu.

**(5) Parte 4.1 e Parte 5 (Analista de Inteligência de Dados / LDR) — acrescentar:**
> Rotina: escolher segmento e região → rodar a busca no Lux (fontes grátis primeiro) → conferir a nota ICP → buscar os decisores de Marketing, Compras, Eventos e RH → validar → enviar ao Singu. Meta de empresas por mês e teto de gasto com fontes pagas: **[A DEFINIR pelo dono]**.

---

### Índice dos demais achados (texto completo e texto pronto para colar nos anexos)

Achados que se repetem entre as partes foram agrupados; o primeiro ID é o principal, os outros confirmam.

| Tema | IDs | Tipo | Onde entra no manual | Em uma linha |
|---|---|---|---|---|
| Cadastro e higiene de cooperativas | **A-01**, D-03 | LACUNA (+ divergência: duplicata era apagada de vez) | Parte 2.1; Singu (Parte 6); DD-38 | `companies` do Singu é a única fonte; BCB/Receita só validam; nome "nome fantasia - número" conferido no site oficial; hierarquia Confederação → Central → Singular → PAC; ~30 campos de enriquecimento |
| Cadastro de empresa e duplicidade | **D-02**, A-03, B-07, A-02 | LACUNA / MELHORIA | P01; Singu; SI-07 | Checar duplicidade em 4 formas antes de inserir; papel cliente/fornecedor só com confirmação; ficha mínima de "empresa completa"; jul/2026 gravou em dois bancos (divergência histórica) |
| Quem vê o quê no Singu | **A-04**, D-08, B-11 | LACUNA | Parte 2; Parte 5.10 | Matriz de 24/09/2026: vendedor só a própria carteira; acesso por contexto (conversa, pedido, cobrança aberta); fornecedor/transportadora só se liberados por Compras/Logística; só supervisor transfere carteira; no Gifts o vendedor vê só os próprios orçamentos; WhatsApp: cada um vê só as conversas atribuídas; senha de e-mail só pelo TI |
| Base paralela de prospecção | **B-01**, C-LUX item 4 | DIVERGÊNCIA | P01; P02; Parte 9 | Schema `prospeccao` (AtomicaBR) + n8n Lusha/LeadContact + planilhas: a Fase 0 real roda fora do Singu |
| Divisão das listas entre vendedores | **B-02** | LACUNA (regra operacional até o rodízio rodar) | P02; Coordenador comercial | Maior capital repartido por igual, matriz e filial juntas, nenhuma empresa repetida, lote só com empresas sem cadastro, 50 por vendedor |
| Carteira no Bitrix em 18/11/2026 | **B-03** | DIVERGÊNCIA / MELHORIA | P02; Parte 8 | "Cliente ativado = não" com um só responsável e o Comercial – Closer como observador; piloto de 48 empresas; observador recebe aviso |
| "Esta empresa já tem dono?" | **C-02**, B-04 | LACUNA (decisão pendente) | P02/P03 | Falta consulta no Singu por CNPJ que responda só livre / com dono / em orçamento; hoje é à mão; travou a prospecção de feiras em 27/08/2026 |
| Regulamento de carteira 2025 | **C-01** | DIVERGÊNCIA HISTÓRICA + LACUNA | P02; RN-03 | 28/01/2026: prazo por origem (12 meses listagem Sicoob e ativadas pelo vendedor, 6 meses captação interna), teto de 20 inativas por vendedor; vale a RN-03 |
| Pool livre × rodízio | **A-05**, C-03 | DIVERGÊNCIA HISTÓRICA / COMPLEMENTO | P02; RN-03 | 24/09: ~13.500 clientes sem vendedor num "pool livre"; a RN-03 de 26/11 trocou por rodízio automático |
| ICP | **B-06**, C-16 | LACUNA (confirmar com o dono) | P01; 4.1 | Médio e grande porte, CNAE, capital social mínimo, decisores em Compras, Marketing, RH, Eventos |
| Feiras como canal | **B-05**, C-LUX | LACUNA | P01; 4.2 | ABUP Show (292 expositores); abordagem meses antes da feira |
| Sinais de compra como gatilho | **A-09** | MELHORIA (planejado) | P01/P03; Singu | Vaga, compra pública, seguir em comum como gatilho de abordagem |
| Compras públicas e portais de fornecedor | **A-08** | MELHORIA (pesquisa de IA) | P01 | Canal de licitação/portais de cadastro de fornecedor |
| Funil de captação no Bitrix (09/03/2026) | **A-11** | MELHORIA (indicador) | Fase 0; Parte 9 | 12.061 leads, 93,6% sem dono, conversão 6,3%, 1,2% da base ativa: linha de base |
| Onde o Lux gravava em mar/2026 | **A-10** | DIVERGÊNCIA HISTÓRICA | Ficha do Lux | Banco do catálogo do Gifts; raspador antigo; Bitrix |
| Unificação Singu + Promo Sales | **A-15** | DIVERGÊNCIA HISTÓRICA (já em `Singu_V2.md:562`) | — | Sem lacuna nova |
| Contato do WhatsApp × Singu | **A-06** | LACUNA | P05; Zapp/Singu | Contato novo vindo do WhatsApp precisa casar com o cadastro do Singu |
| Disparo em massa pelo WhatsApp | **A-07** | LACUNA (ADR "Proposto"; aceite NÃO VERIFICADO) | Parte 4.15 Marketing; Zapp/Talk X | 500/dia por número, 200 por envio sem confirmação extra, cliente só se escreveu nos últimos 180 dias, "PARE" → supressão, legítimo interesse B2B |
| Marketing existe na prática | **C-14**, B-09, C-06 | LACUNA | Parte 4.15 (linha 998 diz "sem sistema; sem pessoa") | E-mail marketing, peças, SEO, Freeshop, Google (perfil removido em 28/07/2025) |
| SMS | **D-09**, A-12 | CONTRADIÇÃO (decisão pendente) | Parte 7 §5 | Três escolhas diferentes de provedor; Comtele estudado (dois endpoints "listar" criam registros) |
| E-mail da empresa | **D-17**, A-13 | LACUNA / MELHORIA | Parte 7; TI | Autenticação do domínio e entregabilidade |
| Freepik | **B-10**, C-08 | LACUNA (custo) | 4.4 Artes | Créditos só para kits, eventos e mockup personalizado |
| Premiações do comercial | **C-04** | LACUNA | 5.2; P44 | Diária R$ 200 (> R$ 50 mil) e R$ 400 (> R$ 100 mil); semanal R$ 1.000 por R$ 200 mil + R$ 1.000 ao 1º; bolão; campeonato 100+100 — n8n + bot do Bitrix |
| Meta de ligações e roteiro do SDR (2024) | **C-05** | LACUNA + DIVERGÊNCIA HISTÓRICA | 4.2 | Meta de ligações, roteiro e objeções de 2024 |
| Vendedores CLT → PJ/representante | **C-15**, D-12 | DECISÃO DO DONO A CONFIRMAR | Parte 5; DP; P44 | 25/10/2026: todos PJ ou representante, home office; se foi feito: NÃO VERIFICADO |
| Proposta, pasta do aprovado, pedido de arte | **C-07** | LACUNA | P10–P11; P20 | Numeração da proposta e onde guardar o arquivo aprovado |
| Cobrança 30 dias após entrega | **C-09** | DIVERGÊNCIA HISTÓRICA / EXCEÇÃO | P40 | 30 dias (45 para três clientes) × boleto de 14 dias |
| Aprovação do pedido por e-mail | **B-12** | Confirmação de P17 | P17 | Pequeno complemento |
| Lições de trabalho e cobrança | **B-13** | LACUNA | P44; DP | Comissão entra no cálculo da hora extra (Súmula 340) — sem caso pessoal |
| Presentes a clientes (2025) | **B-14** | DIVERGÊNCIA HISTÓRICA / pendente do dono | 5.12 | — |
| Golpe com domínio falso | **B-15** | LACUNA (segurança comercial) | P16/P40 | Conferir domínio de e-mail de cooperativa cliente |
| Saldo a faturar × a remeter | **D-10** | LACUNA | P36; Finance | NF de venda e de simples remessa com saldos independentes; kits por tipo de nota; remessa rejeitada reemitida no mesmo registro |
| Ponto DP V3 × AtecSoft/Henry | **D-11** | CONTRADIÇÃO + LACUNA | DP V3 (Parte 6) | Colaborador só usa o DP V3; quem bate no relógio bate só nele; só supervisor/coordenador muda configuração; **espelho assinado no papel** (a ficha diz "espelho assinado" no sistema) |
| Transportadoras: contrato e peso | **D-15**, A-14 | LACUNA (A-14 NÃO VERIFICADO) | P35; Loggi | Limites de contrato e conferência de peso; "Levai Logística" com CNPJ da Brasil Marcas no contrato da Total Express |
| Lalamove: aviso de motorista perto | **D-18** | LACUNA menor | P27/P38 | — |
| Gifts: decisões antigas travadas | **D-16** | DIVERGÊNCIA HISTÓRICA | Gifts | O plano de 26/11 mudou |
| Arquitetura mai/2025 e "Portal Promo" 2023 | **C-10** | DIVERGÊNCIA HISTÓRICA | Parte 9/10 | O que já se planejou |
| "Gestão de Goiás" recebia cronograma de manuseio | **C-11** | LACUNA, NÃO VERIFICADO | P33 | — |
| Tarefas e RPA do Bitrix | **C-12** | MELHORIA (material genérico) | Parte 8 | — |
| SM Revenda (Só Marcas) white label | **C-13** | MELHORIA / nota de fornecedor | Supply | — |

---

## 3. Lista completa dos arquivos da fatia (prova de cobertura)

- **(a) Projetos do Claude — 546 arquivos:** Anexo A, §3 (cada arquivo com a situação).
- **(b) Assuntos — 11.440 itens:** Anexo B, §5 (resumo por assunto) e `~/projetos/_tmp/claude/manual/validacao/COB-C6-parteB-itens.tsv` (uma linha por item e assunto, com situação).
- **(c) NotebookLM — 243 arquivos** e **(d) linha do tempo — 24 arquivos + 63 itens abertos:** Anexo C, §3.
- **(e) Memórias Adm01 — 285 arquivos:** Anexo D, §3.
- **Segredos (não copiados):** listados por caminho no fim de cada anexo.

---

# ANEXO A — parte A (íntegra)

### COB-C6 — parte A: projetos do Claude (Adm01 não lidos, Ti02, Ti10, Joaquim995, Aquarella)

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

# ANEXO B — parte B (íntegra)

### COB-C6 — Parte B: assuntos do Acervo (prospecção, marketing e demais assuntos)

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

# ANEXO C — parte C (íntegra)

### COB-C6 — parte C: cadernos NotebookLM da Adm01 (restantes) + linha do tempo (24 meses)

Fork C da cobertura C6. Somente leitura. A comparação foi feita por busca (`grep`) em `~/projetos/_docs/ECOSSISTEMA/`, que inclui o manual 1.1, os capítulos, os dossiês em `sistemas/` e os anexos. Também foi feita uma checagem contra `V5-ACERVO.md`, `COB-C6-parteA.md` e `COB-C6-parteD.md`, para não repetir achado. Nenhum segredo foi copiado. Nomes de pessoas só aparecem com o cargo. Holerites, contrato PJ e casos jurídicos de pessoas não foram abertos.

Regra de precedência: quando um texto antigo diverge, valem as decisões do dono de 25 e 26/11 (`claude-planos-00-README.md` §4, §7 e §7.3), as DD da Parte 10 e a regra do dono de 06/12/2026 (o Lux só alimenta; o Singu é o dono do cadastro). O texto antigo entra como "divergência histórica".

## 1. Contagens

### (c) Cadernos NotebookLM em `~/Acervo-IA/projetos-notebooklm/Adm01/`

| Item | Quantidade |
|---|---|
| Cadernos na fatia (os 22 da pasta) | 22 |
| Arquivos (NOTEBOOK.md + fontes) | **243** |
| Lidos integralmente nesta passada | 18 (bitrix-2026: 4 · fontes da Promo nos fluxos: 12 · SM Revenda: 2) |
| Lidos em trecho (início ou conclusões) | 1 (SM Revenda, `strategic-feasibility…`) |
| Já lidos pela V5 e não relidos (conferidos por hash ou tamanho) | 13 |
| Duplicatas confirmadas (conteúdo igual fora as 4 linhas de cabeçalho) | 58 (50 da cópia dos fluxos + 7 dentro dos fluxos + 1 no manual de operações) |
| Lidos por estrutura (material de terceiros genérico, guias de API, NOTEBOOK.md de 2,4 MB e 1,18 MB lidos por busca) | 148 |
| Cadernos "untitled" vazios (0 fontes, 168 bytes) | 5 |
| Segredos achados nos cadernos | nenhum |

### (d) Linha do tempo em `~/Acervo-IA/linha-do-tempo/`

| Item | Quantidade |
|---|---|
| Arquivos mensais (2024-10 a 2026-12; não há 2024-12, 2025-02 nem 2025-03) | **24** |
| Linhas de item (resumo de uma linha por conversa ou projeto) | 11.862 |
| Meses lidos linha a linha | 4 pequenos (2024-10, 2024-11, 2025-01, 2025-04) e 2026-12 |
| Meses lidos por filtro | 19. Todas as linhas passaram pelo filtro de palavras do pedido e de tema. As ~600 linhas dos temas Prospecção, Promo Lux, Sales Machine, Marketing, Gestão da empresa, Vendas, RH e E-mail foram lidas uma a uma. Os temas técnicos (Zapp Web 2.954, Promo Gifts 2.588, VPS, GitHub, Hermes etc.) não foram lidos linha a linha. |
| Itens linkados abertos (resumo, falas do dono ou íntegra curta) | 63 |
| Itens abertos e recusados | 1 (projeto "CONTRATO PJ": contrato, regra do brief; a parte A o registra como vazio) |
| Segredos achados (não copiados) | 4. Há segredo em `projetos-claude/Ti01/LUX - INFO/PROJETO.md` (tokens de webhook do Bitrix), `conversas/claude/Ti01/2026-07/2026-07-13_competicao-de-vendas-com-premio-no-n8n_98d9a004.md` (webhook e id de cliente do bot Bitrix), `conversas/gemini-web/Ti02/2026-10/2026-10-09_planilha-de-empresas-cnae-8599605_88c56913.md` (chave da API do CNPJá) e `conversas/claude/Ti01/2026-03/2026-03-13_analise-do-site-freeshop_f71a8eb5.md` (login e senha de anunciante). |

**Os 5 achados mais fortes:**
1. **C6-C-01:** o regulamento de carteira de 2025, escrito pelo dono em 28/01/2026, define ativo e inativo por vendedor, limita a 20 inativas e dá prazo de prospecção por origem (12, 12 e 6 meses). Diverge da RN-03 de 6 meses, e os prazos por origem não estão no manual.
2. **C6-C-02:** não há regra de como o vendedor sabe se uma empresa está livre para prospectar. O conflito de 27/08/2026 travou a prospecção em feiras, e a tentativa de 18/11/2026 de abrir as não ativadas aos closers ficou no piloto.
3. **C6-C-LUX:** cronologia da captação, de 2024 a dez/2026 (fontes e datas). Existe uma terceira base de prospecção (`prospeccao` no Supabase AtomicaBR) que exporta contatos em planilha, contra a regra "nenhuma informação sai". Feiras e Freeshop aparecem como fontes de captação.
4. **C6-C-04:** as dinâmicas de premiação comercial de jul–set/2026 (diária, semanal, bolão, campeonato), rodando por n8n e bot do Bitrix, não estão no manual.
5. **C6-C-15:** o dono anunciou em 25/10/2026 que vai passar todos os vendedores de CLT para PJ ou representante comercial, todos em home office. Isso afeta cargos, DP, comissão e carteira. Se foi feito ou não está NÃO VERIFICADO.

## 2. Achados

### C6-C-LUX — Captação (Lux → Singu): cronologia, fontes, quem opera, LGPD

- **Tipo:** LACUNA mais DIVERGÊNCIA HISTÓRICA. Complementa C6-A-LUX e C6-D-LUX, que já trazem a cascata de fontes, os departamentos-alvo e os limites do LinkedIn. Aqui entra o que só a linha do tempo e os cadernos mostram: **datas**, **fontes de 2024**, **feiras**, **Freeshop** e a **terceira base**.
- **Onde entra no manual:**
  - Parte 3, Fase 0, P01 e P02;
  - Parte 4.1 (Inteligência de Dados) e 4.2 (SDR);
  - Parte 5: Analista de Inteligência de Dados/LDR e Coordenador(a) Comercial;
  - ficha do Promo Lux V2 (Parte 6);
  - Parte 2.1 (Singu dono dos clientes);
  - RN-27 e RN-03; DD-03.
- **O que os documentos dizem:**
  1. **2024 (manual de Prospecção Ativa, v1.0 de 29/02/2024).** Fonte: `projetos-notebooklm/Adm01/fluxos-de-trabalho-promobrindes_8926772e/fontes/processos-prospec-ativa-pdf_efc6055b.md`.
     - A captação era manual, feita pelo setor de Prospecção Ativa: filtro no Bitrix (ramo, responsável, "Cliente ativo: NÃO"), ligação, e busca do contato no LinkedIn, Instagram, Facebook (com login da Promo) e no site da empresa.
     - O campo **"Fonte de captação" era obrigatório**, e o departamento do contato era Compras ou Marketing.
     - O cadastro tinha time, religião, signo, sexo e perfil. A regra LGPD V5-38 já trata disso.
  2. **29/09/2025 (dono, por voz).** Fonte: `conversas/gemini-web/Adm01/2025-09/2025-09-29_estrutura-do-departamento-comercial_36838ada.md`. O dono descreveu três entradas de cliente:
     - o SDR prospecta a base de empresas do perfil ideal, acha quem tem poder de compra, cria vínculo (e-mail, WhatsApp) e passa ao closer quando pedem orçamento;
     - a recompra da carteira;
     - anúncio no **Free Shop** (guia de brindes) e no Google.
  3. **Cronologia das fontes e projetos de captação** (data da primeira aparição na linha do tempo):

     | Data | O quê | Item |
     |---|---|---|
     | 24/11/2024 | Estratégia de Instagram (marketing) | ChatGPT adm01 |
     | 13/12/2025 | Estudo do Reev (cadências de vendas multicanal) | claude/Ti01 |
     | 03/02/2026 | Banco de empresas no Supabase (início do Singu) | projeto Ti01 |
     | 05/02/2026 | Cooperativas de crédito e Unimed: levantamento; **expositores da ABUP Show (292 empresas)** | claude/Ti01 |
     | 28/02/2026 | BigQuery (base CNPJ) | Gemini e claude |
     | 02 e 04/03/2026 | Seguidores do Instagram como sinal; perfis de Instagram das cooperativas (Apify) | claude/Ti01 |
     | 05–06/03/2026 | OSINT e Sherlock/Apify (TikTok, YouTube) | projetos Ti01 |
     | 07/03/2026 | Lusha (API e painel por cookie) | projeto Ti01 |
     | 08/03/2026 | LeadContact | projeto Adm01 |
     | 09/03/2026 | **Primeira ideia do "Lux"**: botão no Singu/Bitrix que raspa a presença digital (e-mail e telefone só pela Lusha/LeadContact); PhantomBuster | claude/Ti01 e projeto Adm01 |
     | 17/03/2026 | Portal Sicoob | nuvem Ti01 |
     | 19 e 26/03/2026 | Google Places e o raspador "Gmaps \| Promo" na AtomicaBR | Adm01 |
     | 20/03/2026 | Banco de dados da Cresol | projeto Adm01 |
     | 23–24/03/2026 | "PB Lead Intelligence": 48 decisores da Cresol em 4 departamentos; LUX-SCRAPING; Gupy (vagas como sinal) | Adm01 |
     | 29/03/2026 | Dados públicos para achar decisores (CAGED/RAIS, Receita) | Adm01 |
     | 02/04/2026 | Portais de compra e NF-e do Portal da Transparência | Adm01 |
     | 04/04/2026 | Repositório **PROMO LUX** | nuvem Adm01 |
     | 28/04/2026 | Calendário de feiras para prospectar expositores | Gemini Ti02 |
     | 17/06/2026 | Consulta no CNPJá | Adm01 |
     | 14–16/07/2026 | LUX + Lusha + LeadContact; o Lux passa a substituir o n8n | Ti01 |
     | 21/07/2026 | Raspagem do Google Meu Negócio; raspagem do LinkedIn | Ti01 |
     | 30/07/2026 | Lux V2 vai para o Supabase | Adm01 |
     | 15–17/09/2026 | Busca no LinkedIn e Instagram de "empresas que costumam dar brindes", para oxigenar carteiras | nuvem Ti02 |
     | 23/09/2026 a 09/10/2026 | **Schema `prospeccao` no Supabase AtomicaBR** (empresas e contatos com experiência e formação) | nuvem Ti02 |
     | 09–11/10/2026 | Listas por CNAE no CNPJá (cursos preparatórios, concessionárias); fluxo "Cadastrar Empresas via CNPJ Já" | Gemini e nuvem Ti02 |
     | 16 e 19/10/2026 | Feiras grandes, para contatar os expositores | Gemini Ti02 |
     | 29/10/2026 | Snov | Joaquim995 |
     | 08 e 28/11/2026 | Lux V2: CLAUDE.md, scripts, funcionalidades pendentes | nuvem |
     | 06/12/2026 | Regra do dono: Lux alimenta, Singu é dono | coordenação |

  4. **Terceira base de prospecção.**
     - Em set–out/2026 a conta Ti02 cadastrou empresas no schema `prospeccao` (tabelas `empresas` e `contatos`) do Supabase **AtomicaBR**, que é diferente do banco do Lux e do Singu.
     - Os dados vinham do "fluxo de captação de contatos" e eram tirados como **planilha de contatos com experiência e formação**: 20 contatos de uma empresa, e outras empresas em seguida.
     - Fontes: `claude-code-nuvem/Ti02/sessoes-ao-vivo/2026-09/2026-09-23_sessao-acesse-via-mcp-do-supabase-da-atomicabr-o-schema-pros_j1BAFtgk.md` e `.../2026-10/2026-10-05_sessao-acesse-via-mcp-do-supabase-atomicabr-no-schema-prospe_psW7sxyp.md`.
     - O manual não cita esse schema (0 ocorrências).
  5. **Feiras como fonte.**
     - ABUP Show (fev/2026, 292 expositores raspados do site da feira).
     - Calendários de feiras (abr e out/2026), com o critério escrito pela conta Ti02: "atendemos apenas grandes empresas… médio a grande porte".
     - Fonte: `conversas/gemini-web/Ti02/2026-10/2026-10-19_prospeccao-de-expositores-em-grandes-feiras_35191c53.md`.
     - O manual não tem "feira" como fonte de captação (só 1 ocorrência, sem relação).
  6. **Riscos que a linha do tempo mostra:**
     - o enriquecimento usava a sessão de LinkedIn de uma pessoa (resumo de `conversas/claude/Adm01/2026-03/2026-03-23_lux-01_5a2fcae1.md`);
     - a extensão do LeadContact foi tirada da Chrome Web Store em 03/04/2026 por violar política (`conversas/claude/Ti01/2026-09/2026-09-23_sistemas-para-extrair-contatos-do-linkedin_1f7bc30f.md`);
     - a Lusha era usada "sem gastar crédito", pelo painel interno via cookie (`projetos-claude/Ti01/LUSHA - API/PROJETO.md`);
     - a análise do Freeshop registra tentativas de ler pedidos de outros anunciantes do site de terceiro. Risco jurídico; não aproveitar no manual.
- **Comparação com o manual:**
  - P01 (linha 588) cita CNPJá, LinkedIn, Instagram, Google Maps e sites, e a regra LGPD.
  - P02 cita só site, WhatsApp e telefone como entradas de lead novo.
  - Faltam: feiras, Freeshop/Google, a listagem Sicoob como origem, o campo "fonte de captação", a base `prospeccao` da AtomicaBR e a cronologia.
- **Texto pronto para colar:**

  **Parte 3, P01, depois da frase da LGPD:**
  > **Origem obrigatória.** Toda empresa ou contato que entra no Singu pelo Lux leva a **fonte de captação** (Lux-Google Maps, Lux-CNPJá, Lux-LinkedIn, Lux-Instagram, feira <nome/ano>, listagem Sicoob/cooperativa, Freeshop, site, indicação). Isso já era campo obrigatório no cadastro de 2024 e é o que define o prazo da carteira (ver P02).
  > **Feiras.** Expositores de feiras do setor (ex.: ABUP Show, fev/2026, 292 empresas) são fonte de ICP. A lista vai em lote para o Lux, que pontua e manda ao Singu; o Singu devolve, por CNPJ, "livre" ou "já tem dono" (P02) antes de qualquer contato.
  > **Base única.** O cadastro de prospecção existe só no Singu, alimentado pelo Lux (regra do dono de 06/12/2026). Bases paralelas, como o schema `prospeccao` do Supabase AtomicaBR (set–out/2026) e as tabelas próprias do Lux, só alimentam o Singu. Nada de tirar contato em planilha: vale a regra "nenhuma informação sai do sistema".

  **Parte 3, P02, item (2), lista de entradas:**
  > (site, WhatsApp principal, telefone **e o guia Freeshop/Google, onde a Promo anuncia** — fala do dono de 29/09/2025)

  **Parte 9 ou Parte 10, "divergência histórica":**
  > Em 2024 a captação era manual (Prospecção Ativa: filtro de inativos no Bitrix, ligação, contato no LinkedIn/Instagram/Facebook com login da Promo). De mar a jul/2026 nasceu o Lux, com Lusha e LeadContact por cookie, PhantomBuster, Gmaps e Gupy. Em set–out/2026 a conta Ti02 usou uma base paralela (`prospeccao`, AtomicaBR) com saída em planilha. Tudo isso é substituído pela regra de 06/12/2026: o Lux só alimenta o Singu, que é o dono do cadastro. Riscos a resolver antes de ligar: sessão pessoal de LinkedIn, LeadContact retirado da Chrome Web Store (03/04/2026) e Lusha pelo painel via cookie (SI-11).

### C6-C-01 — Regulamento de carteira 2025 (prazos por origem) × RN-03

- **Tipo:** DIVERGÊNCIA HISTÓRICA mais LACUNA. Os prazos por origem não estão no manual.
- **Onde entra:** Parte 3, P02 e P45; Parte 4.2; RN-03; dossiê `sistemas/Singu_V2.md:495`, que cita "20 inativas, revisão semestral a partir de jan/2027" sem os prazos por origem; cargo Closer.
- **O que diz.** Fonte: `conversas/claude/Ti01/2026-01/2026-01-28_regulamento-e-legislacao-da-carteira-de-clientes_1762b2a6.md`, anexos do dono, período 01/01 a 31/12/2025.
  - **Ativo** = já fez pelo menos 1 compra com o vendedor. **Inativo** = está na carteira de prospecção do vendedor e nunca comprou.
  - Cada vendedor escolhe **20 inativas** para manter em 2025.
  - O ativo precisa de 1 venda real em 2025 para seguir na carteira em 2026. **A partir de jan/2027, 1 compra por semestre.**
  - Prazos de prospecção: **listagem Sicoob, 12 meses; ativados pelo vendedor, 12 meses; captação interna, 6 meses**.
  - O "perfil de cliente ideal" ficou em branco.
- **Comparação:** RN-03 (25 e 26/11) diz que ativo é quem comprou nos últimos 6 meses e que ICP e inativos têm 6 meses para ativar. **A RN-03 prevalece.** Os 12 meses (Sicoob e ativados) são histórico.
- **Texto pronto (Parte 10, divergências históricas):**
  > **Regulamento de carteira 2025 (dono, jan/2026):** ativo = 1 compra com o vendedor; 20 inativas por vendedor; prazo de prospecção de 12 meses para listagem Sicoob e para ativados pelo vendedor, e 6 meses para captação interna; compra semestral a partir de jan/2027. **Substituído pela RN-03 (26/11/2026): 6 meses para todos.** Se o dono quiser manter prazo diferente por origem, isso vira regra nova no Singu, usando o campo "fonte de captação" (C6-C-LUX).

### C6-C-02 — Como saber se a empresa está livre antes de prospectar (consulta de disponibilidade)

- **Tipo:** LACUNA, com decisão pendente do dono.
- **Onde entra:** Parte 3, P02 e P03; Parte 4.2; Singu (ficha, Parte 6); cargos SDR e Closer; plano-D39.
- **O que dizem:**
  1. **27/08/2026.** Fonte: `conversas/gemini-web/Ti02/2026-08/2026-08-27_conflito-de-carteira-na-prospeccao_7c5da2ca.md`.
     - Um vendedor sem carteira histórica pediu para ver no Bitrix se a empresa já tem dono antes do primeiro contato. O caso era prospectar os ~500 expositores de uma feira.
     - A resposta da coordenação de Tecnologia e Processos foi: "regra da direção desde a divisão das carteiras: ninguém consulta todos os clientes; mande o CNPJ avulso no chat, ou a lista da feira em lote, e nós validamos".
     - O vendedor respondeu: "se não posso consultar, como sei se posso prospectar?".
  2. **18/11/2026.** Fonte: `conversas/claude/Ti01/2026-11/2026-11-18_carteira-de-clientes-bitrix24_1172d984.md`.
     - Havia 44.432 empresas "CLIENTE ATIVADO? = Não" no Bitrix, 942 delas com usuários desligados.
     - Murilo (Tecnologia e Processos) "não é do time comercial; cadastra novas empresas nele e depois repassamos": eram 5.571 empresas no usuário dele.
     - A ideia era passar as não ativadas para um usuário e pôr os 9 do departamento Comercial–Closer como observadores, para todos verem.
     - Foi feito em 48 empresas (piloto). A remoção em massa de observadores ficou pendente, porque o Bitrix notifica cada mudança.
- **Comparação:** P02 diz "ninguém vê a carteira do outro" e "em disputa vence o primeiro contato registrado" (plano-D39). Não diz **como** o SDR ou o vendedor confere se a empresa está livre. As duas tentativas mostram o atrito.
- **Texto pronto (P02, no fim):**
  > **Consulta de disponibilidade.** O SDR ou closer informa o CNPJ (ou sobe uma lista, como a de uma feira) e o Singu responde só **livre / com dono / em orçamento**, sem mostrar quem é o dono nem os dados da carteira. Livre → o Singu já reserva a empresa para quem consultou (primeiro contato registrado, plano-D39). Isso substitui a validação manual pelo coordenador no chat (prática de ago/2026) e a ideia de abrir as não ativadas como observador no Bitrix (piloto de 18/11/2026, parado). **[A CONSTRUIR]** — decisão do dono: confirmar.
  > **Usuário "estacionamento".** Empresas recém-cadastradas que ainda não foram distribuídas ficam com um responsável técnico (hoje, Murilo, de Tecnologia e Processos, com ~5,5 mil empresas no Bitrix em 18/11/2026). No Singu, elas entram como `NAO_ATIVADO` sem dono e vão para o anel do rodízio (RN-03).

### C6-C-03 — Rodízio: decisões do dono de 24/09/2026 que faltam no texto

- **Tipo:** COMPLEMENTO. Não há conflito com a RN-03.
- **Onde entra:** P02, P45, RN-03, ficha do Singu.
- **O que diz.** Fonte: `conversas/claude/Adm01/2026-09/2026-09-24_rodizio-de-empresas-comercial_96007491.md`, respostas do dono às 14:37.
  - Não ativados e inativos (mais de 6 meses sem compra) giram por **todos os closers** antes de voltar ao primeiro.
  - O SDR só atua na primeira venda e troca a cada 6 meses se não ativar.
  - O relógio conta no **fechamento do pedido no ERP**.
  - **O crédito ao closer anterior vale só se o novo ainda não fez contato.**
  - O SDR "ainda vou contratar".
  - Os 542 "ativados sem compra" entram no rodízio.
  - Diretoria fora do anel: o anel tem só os closers ativos.
- **Comparação:** o manual tem os 6 meses, o SDR na 1ª compra, o pedido zerando o relógio e os 542. Faltam: "volta ao primeiro só depois de girar por todos", "diretoria fora do anel" e "crédito ao anterior se o novo não contatou". `Singu_V2.md:296` fala em "anel" sem a ordem.
- **Texto pronto (P02, item 1, depois de "roda para o próximo"):**
  > …roda para o próximo closer do anel e **só volta ao primeiro depois de passar por todos**. Diretoria não entra no anel. Se o cliente comprar logo depois da troca, o closer anterior só fica com o crédito se o novo ainda não tiver feito contato registrado (dono, 24/09/2026). O SDR troca a cada 6 meses se não ativar (dono, 24/09/2026; SDR ainda a contratar).

### C6-C-04 — Dinâmicas de premiação do comercial (jul–set/2026)

- **Tipo:** LACUNA (prática real fora do manual).
- **Onde entra:** Parte 3, P44 (Comissão); Parte 4.2 e 4.3 (Comercial); Champions (`/desafios`, `/competitive-seasons`); DP V3 (premiações); 08b n8n.
- **O que dizem:**
  - **Diária**, a partir de 16/07/2026: vendeu mais de R$ 50 mil no dia → R$ 200; mais de R$ 100 mil → R$ 400. Venda a cliente novo ou com mais de 6 meses sem comprar: até R$ 5 mil → R$ 50; acima → R$ 100, cumulativo. **Bolão:** quem acertar o campeão do dia ganha R$ 150, só se o vendedor bater prata ou ouro (17/07).
  - **Semanal** (20/07 e 10/08): vendeu R$ 200 mil na semana → R$ 1.000; bateu a meta e ficou em 1º → mais R$ 1.000.
  - **"Campeonato 100 + 100"** (28/09 a 02/10): R$ 100 mil em cada janela e 1º lugar → R$ 1.000 por janela.
  - **Dinâmica de cotação** (16/07): cotação de manhã → R$ 100; venda até 18h → mais R$ 100.
  - Roda em n8n: soma as "vendas unificadas" do dia e manda mensagem pelo bot do Bitrix.
  - Dashboard de 05/02/2026: fixo + comissão de **2,5% sobre vendas** mais tabela de premiação.
  - Fontes:
    - `conversas/gemini-web/Ti02/2026-07/2026-07-16_dinamica-de-vendas-promo-brindes_be76a0c3.md`;
    - `conversas/gemini/Ti02/2026-07/2026-07-17_crie-alertas-na-mensagem-se-o-vendedor-nao-chegar-na-meta-de-50k-ele-n_ba2acf3a681d.md`;
    - `conversas/gemini/Ti02/2026-08/2026-08-10_const-meta-semana-200000-const-premio-meta-1000-const-premio-1-lugar-1_4c8f91655739.md`;
    - `conversas/gemini/Ti02/2026-09/2026-09-28_vamos-ajustar-a-mensagem-vamos-fazer-o-campeonato-100-100-quem-vender_a29ec60b4310.md`;
    - `conversas/claude/Ti01/2026-07/2026-07-13_competicao-de-vendas-com-premio-no-n8n_98d9a004.md` (tem segredo);
    - `conversas/claude/Ti01/2026-02/2026-02-05_dashboard-de-vendas-com-meta-e-comissao_c7fd2ba6.md`.
- **Comparação:** o manual não tem "campeonato", "bolão" nem os valores. RN-01 e RN-02 tratam só de comissão. O % de comissão de 2,5% não foi conferido com a RN-01: o manual diz "% sobre a venda sem frete" sem número. **NÃO VERIFICADO** se 2,5% vale hoje.
- **Texto pronto (P44, novo parágrafo):**
  > **Premiações de incentivo (prática de jul–set/2026, fora da comissão).** Campanhas definidas pela diretoria, com prazo curto: diária (R$ 200 acima de R$ 50 mil no dia; R$ 400 acima de R$ 100 mil; bônus de R$ 50/R$ 100 por venda a cliente novo ou inativo há 6+ meses), semanal (R$ 1.000 por R$ 200 mil na semana, mais R$ 1.000 ao 1º lugar que bateu a meta) e bolão do time (R$ 150, só pago se o vendedor apostado bater a meta). Hoje rodam num fluxo n8n que soma as vendas do dia e avisa pelo bot do Bitrix **[REAL fora dos sistemas]**. Alvo: o Champions apura (desafios/temporadas) e manda a premiação ao DP V3 junto com a comissão (`comissao.apurada`). O bônus por cliente novo/inativo puxa a ativação da carteira (RN-03).

### C6-C-05 — Meta de ligações, roteiro e objeções do SDR (2024)

- **Tipo:** LACUNA mais DIVERGÊNCIA HISTÓRICA.
- **Onde entra:** P03; Parte 4.2 SDR; cargo SDR; V5-39.
- **O que diz.** Fonte: `projetos-notebooklm/Adm01/fluxos-de-trabalho-promobrindes_8926772e/fontes/processos-prospec-ativa-pdf_efc6055b.md`, v1.0 de 29/02/2024.
  - Meta de **1.000 ligações por dia** (setor).
  - Roteiro "especializados no atendimento das Cooperativas Sicoob".
  - FAQ de objeções: matriz em SP, "frete cortesia", "declarantes do Simples Nacional", quantidade mínima, portfólio sem preço.
  - Uma planilha por vendedor e segmento; o filtro no Bitrix é ramo + responsável + "Cliente ativo: NÃO".
- **Comparação:** V5-39 já tem as regras de 2024. Faltam a meta, o roteiro e as objeções. "Frete cortesia" contradiz a **política de frete de 05/11/2026** (V5-11): FOB abaixo de R$ 3 mil, CIF limitado e grátis só acima de R$ 10 mil em entrega única. A política de 2026 prevalece.
- **Texto pronto (4.2 SDR, depois das regras de 2024):**
  > **Script e objeções (2024, revisar):** roteiro de abertura voltado a cooperativas Sicoob; objeções tratadas: "a matriz é em SP", "o frete é cortesia" (**não vale mais**: seguir a política de frete de 05/11/2026), "somos do Simples Nacional", quantidade mínima, portfólio sem preço. Meta histórica de 1.000 ligações/dia do setor (2024) — **NÃO VERIFICADO** se vale; a meta atual do SDR deve ser definida pelo dono e medida no Champions/Hello.

### C6-C-06 — Canais de entrada: Freeshop e Google

- **Tipo:** LACUNA. Entrou no texto do C6-C-LUX (P02); fica registrado aqui como achado à parte, para conferência.
- **Onde entra:** P02 (2), Parte 4.2 e 4.15 Marketing.
- **O que diz:**
  - "A gente também anuncia numa plataforma de guia de brindes que se chama Free Shop, no Google; de lá também vem alguns clientes" (dono, 29/09/2025, `conversas/gemini-web/Adm01/2025-09/2025-09-29_estrutura-do-departamento-comercial_36838ada.md`).
  - Em 13/03/2026 houve uma análise do volume de orçamentos que o Freeshop manda à Promo, com o objetivo de renegociar o contrato (`conversas/claude/Ti01/2026-03/2026-03-13_analise-do-site-freeshop_f71a8eb5.md`; tem segredo e tentativa de acesso a dados de terceiros; usar só o fato do canal).
- **Comparação:** o manual cita Freeshop só como inspiração do Brindes Web V1 (`sistemas/Brindes_Web_V1.md:28`), não como canal de lead.
- **Texto pronto:** no C6-C-LUX (P02). Na 4.15 Marketing:
  > Canal pago ativo: anúncio no guia **Freeshop** (e Google). Os orçamentos que chegam por ele entram como lead novo na fila do gestor (RN-06), com fonte "Freeshop", para medir retorno e renegociar o contrato.

### C6-C-07 — Numeração da proposta, pasta do arquivo aprovado e pedido de arte

- **Tipo:** LACUNA.
- **Onde entra:** P08 e P09; Parte 4.4 Artes (Criação); Promo Design V2 e Gifts; cargo Designer.
- **O que diz.** Fonte: `projetos-notebooklm/Adm01/fluxos-de-trabalho-promobrindes_8926772e/fontes/processo-criacao-artes-pdf_f5eb1e1a.md`, v2.0 de 27/09/2024.
  - Pedido de proposta pelo grupo do Bitrix **do cliente**, com imagem, produto, código do fornecedor, quantidade, valor, personalização, link e "é repetição?".
  - A gestão avalia a complexidade e distribui pela habilidade, com uma cor por designer no Trello; as correções vão para o kanban.
  - **Código da proposta = 2 dígitos do código do vendedor + sequência.** O aprovado é salvo em `SERVIDOR-ULTRA → Artes → Enviar para Clientes - Aprovação → ano → mês → dia`, com o nome "código da proposta + nome da empresa".
  - Redesenho de logo quando há baixa resolução, falta de vetor (.ai/.eps/.svg) ou cor incompatível, pedido ao cliente pelo Bitrix.
  - Ferramentas: Photoshop, banco de imagens, IA do Freepik.
- **Comparação:** `Promo_Design_V2.md:351` cita o caminho e diz que o PDF não foi aberto. V5-27 tem "logo sem vetor vai para redesenho". O manual não tem a regra de numeração nem os 3 gatilhos.
- **Texto pronto (P08, regra):**
  > **Numeração (2024):** código da proposta = 2 dígitos do código do vendedor + sequência; o arquivo aprovado vai para `Artes\Enviar para Clientes - Aprovação\<ano>\<mês>\<dia>` com o nome "<código> <empresa>". No ecossistema, o número vem do orçamento do Gifts (ORC-…), e o Design guarda o arquivo no registro do orçamento. A regra antiga serve para achar arquivos antigos. **Redesenho de logo** em 3 casos: baixa resolução, sem vetor (.ai/.eps/.svg) ou cor que não serve à técnica; o pedido de arquivo ao cliente sai pelo vendedor.

### C6-C-08 — Uso consciente do Freepik (custo de IA de imagem)

- **Tipo:** LACUNA (regra de custo).
- **Onde entra:** Parte 4.4 Artes; RN-28 (cota de IA); ficha do Promo Design V2.
- **O que diz.** Fonte: `conversas/gemini-web/Ti02/2026-09/2026-09-29_alerta-sobre-uso-de-creditos_391df3a5.md` e a conversa gêmea `gemini/Ti02/2026-09/…uso-consiente-do-freepik…`, de 29/09/2026.
  - 250 mil créditos comprados acabaram em menos de 1 mês.
  - O plano anual foi comprado 3 vezes em 2026.
  - Orientação ao Artes: criar um **banco de imagens compartilhado** e evitar gerar imagem repetida.
- **Comparação:** "Freepik" tem 0 ocorrências no manual.
- **Texto pronto (4.4 Artes):**
  > **Imagens geradas (Freepik/Magnific):** créditos são caros (250 mil créditos gastos em menos de 1 mês em set/2026; plano anual comprado 3 vezes no ano). Regra: antes de gerar, procurar no banco de imagens compartilhado do Artes; toda imagem gerada entra nesse banco, ligada ao produto/cliente; não gerar de novo o que já existe. O consumo entra na cota de IA (RN-28).

### C6-C-09 — Cobrança: contato 30 dias após a entrega (45 para três clientes) × boleto de 14 dias

- **Tipo:** DIVERGÊNCIA HISTÓRICA / EXCEÇÃO POR CLIENTE.
- **Onde entra:** P40; Finance.
- **O que diz.** Fonte: `projetos-notebooklm/Adm01/fluxos-de-trabalho-promobrindes_8926772e/fontes/fluxos-operacionais-e-pessoal-da-promobrindes_1cf224b7.md`, resumo de 2024.
  - Contas a receber contata o cliente 30 dias após a entrega; **45 dias para LDC, SJC e Cargill**.
  - O controle de vendas ficava numa pasta do Drive por cliente.
- **Comparação:** o manual principal tem boleto em 14 dias (RN-10, P40). Os 30 e 45 dias estão só em `sistemas/Visao_V2.md:621`.
- **Texto pronto (P40, nota):**
  > Histórico (2024): o Financeiro cobrava 30 dias após a entrega, e 45 dias para LDC, SJC e Cargill. **Vale a RN-10 (14 dias).** Prazos maiores para clientes específicos só como exceção cadastrada no cliente (Singu) e aprovada pela Diretora Financeira.

### C6-C-10 — Arquitetura de mai/2025 e spec "Portal Promo" de 2023

- **Tipo:** DIVERGÊNCIA HISTÓRICA. Para a Parte 9 ou 10, "o que já se planejou".
- **O que dizem:**
  - **Plano de mai/2025.** Fontes: `.../fontes/estrategia-automacao-promo-brindes-pdf_611064a6.md` e `plano-automacao-completo-md_736f6d46.md`.
    - Ferramentas: ERPNext e Frappe RH como dados mestres, Mautic (automação de marketing), Novu, Stirling PDF, MindsDB, Typesense, Grafana, Chatwoot, Element, Dropbox, Sonax VoIP, Recraft, ElevenLabs e 7 bancos.
    - Premissas: 300 pedidos/mês, 1.500 produtos, plano de 12 semanas com equipes A–D.
    - Metas: −50% no tempo de processamento, −70% em tarefas manuais, −60% no tempo de proposta, −70% na aprovação de arte, −50% no custo de frete.
  - **Spec "Portal Promo" BPMN de 25/10/2023** (`portal-promo-doc-bpmn-pdf_0dee80aa.md`; Design e Lalamove dizem "não aberto"):
    - gravação em mais de um local (kit churrasco);
    - PDF com uma página por produto;
    - contagem validada contra o PV e o PC (pendente se menor que o PV ou maior que o PC);
    - prateleira com código (A-1);
    - especificação de manuseio (ex.: 50 canetas por embalagem);
    - pedido incompleto: o Financeiro decide parcial ou prateleira de pendências;
    - **o CNPJ de faturamento define a conta do Bling**.
- **Comparação:** os nomes ERPNext, Frappe, Mautic, MindsDB, Chatwoot, Typesense e Cora têm 0 ocorrências no manual. A spec de 2023 está quase toda coberta (Estoki P30/P34, parcial, sobra de 2%).
- **Texto pronto (Parte 10, divergências históricas):**
  > **Planos anteriores ao ecossistema atual (não valem):** (a) "Portal Promo" (out/2023): e-commerce + sistema de automação em BPMN, de onde vêm a contagem pelo PV/PC, o código de prateleira e a regra "CNPJ de faturamento escolhe a conta do Bling" (esta última segue válida: P36); (b) plano de automação de mai/2025: ERPNext/Frappe como dados mestres, Mautic para marketing, Chatwoot+IA de voz no atendimento, MindsDB/Typesense/Grafana, 300 pedidos/mês e 1.500 produtos. Substituídos pelas DD da Parte 10 (Singu, Gifts, Champions, Finance, Zapp). As metas de redução (−50% no tempo de processamento, −70% em tarefas manuais) podem servir de régua para a Parte 9.

### C6-C-11 — "Gestão de Goiás" recebia o cronograma de manuseio

- **Tipo:** LACUNA, NÃO VERIFICADO.
- **Onde entra:** P31 e P33; Parte 4 (unidades); organograma.
- **O que diz.** Fonte: `fluxos-operacionais-e-pessoal-da-promobrindes_1cf224b7.md` (2024). O cronograma de manuseio saía em 5 cópias: Compras, Logística, Financeiro, **Gestão de Goiás** e Gestão de Manuseio SP.
- **Comparação:** "Goiás" tem 0 ocorrências no manual.
- **Texto pronto:**
  > (pergunta ao dono) Em 2024 havia uma "Gestão de Goiás" que recebia o cronograma de manuseio. Ainda existe unidade ou pessoa em GO? Se existir, entra no organograma e na lista de quem é avisado em P31/P33.

### C6-C-12 — Fluxos de tarefas e RPA do Bitrix para processos fora do CRM

- **Tipo:** MELHORIA. Material genérico, sem decisão da Promo.
- **Onde entra:** Parte 8 (Bitrix de-para); processos internos (DP, Compras internas, TI).
- **O que diz.** Fonte: caderno `bitrix-2026_5ac1a6b3`, lido inteiro: NOTEBOOK.md com 147 notas e 3 fontes.
  - **Fluxos de tarefas:** fila, autodistribuição, alerta no meio do prazo, aprovação pelo criador, alerta acima de 50 pendentes e abaixo de 70% de eficiência.
  - **RPA:** etapas, 4 tipos de atribuição (aprovar/recusar, pedir informação, revisar, mover); não integra ao CRM; limite conforme o plano.
- **Comparação:** o manual não cita RPA nem fluxos de tarefas, a não ser no DP e no Loggi.
- **Texto pronto (Parte 8, nota):**
  > Enquanto um processo interno não tem sistema próprio, o Bitrix oferece "Fluxos" de tarefas (fila com autodistribuição e alertas de atraso/sobrecarga) e RPA (etapas com aprovar/recusar/pedir informação) — úteis para pedidos internos fora do CRM. Não substituem os sistemas do ecossistema.

### C6-C-13 — SM Revenda (Só Marcas) como canal de revenda white label

- **Tipo:** MELHORIA ou NOTA de fornecedor.
- **Onde entra:** ficha do Promo Supply V2 (Só Marcas [PLANEJADO]); Parte 4.6 Compras.
- **O que diz.** Fonte: caderno `solucoes-sm-revenda-para-brindes-corporativos-whit_27c73bf4` (NOTEBOOK.md, `https-revendedor-smrevenda…`, `strategic-feasibility…`).
  - Revenda white label ou dropshipping com mais de 2.000 produtos e layouts sem marca.
  - CIF em SP e região, FOB no resto; entrega em SP capital acima de R$ 1.000.
  - **CNPJs do grupo SM baixados ou inaptos** (risco contratual).
- **Texto pronto (Supply, fornecedor Só Marcas):**
  > A Só Marcas tem o programa "SM Revenda" (white label/dropshipping, frete CIF em SP e região, FOB fora). Antes de qualquer acordo, checar a situação dos CNPJs do grupo (estudo de 2025 achou CNPJs baixados/inaptos).

### C6-C-14 — Marketing existe na prática (e-mail marketing, peças, SEO), mas o manual diz "sem pessoa e sem sistema"

- **Tipo:** LACUNA.
- **Onde entra:** Parte 4.15 Marketing; `capitulos/04-DEPARTAMENTOS.md:256`; `anexos/ORGANOGRAMA.md:55`; Fuxico (não envia campanha).
- **O que dizem:**
  - **E-mail marketing (23/06/2026).** O Coordenador de Inovações/TI (Abner Pereira) desenhou a arquitetura:
    - Resend como provedor e subdomínio próprio (ex.: `news.promobrindes.com.br`);
    - n8n para orquestrar, Supabase como base de contatos e de supressão, Bitrix como CRM;
    - SPF, DKIM e DMARC no Cloudflare, com IP compartilhado (menos de 5 mil contatos).
    - Fonte: `conversas/claude/Ti01/2026-06/2026-06-23_arquitetura-de-email-marketing-sem-cair-no-spam_8f196acb.md`.
  - **Peças.** A conta Ti02 faz posts de produto com preço, logos, identidade de bots e adaptação de catálogo (out/2025 a dez/2026).
  - **SEO.** SEO de produtos com descrição por IA (jan e jun/2026, Ti01).
  - **Em 2024.** Já havia "Marketing: imagem, campanhas, redes sociais" e "Inteligência Comercial" dentro de Vendas (`conversas/chatgpt/adm01/2024-11/2024-11-03_resumo-geral-promo-brindes_6727dd77.md`, `2024-11-08_treinamento-promobrins_672e0a21.md`).
- **Texto pronto (4.15, linha Marketing):**
  > **Marketing** (não existe no Bitrix; atividade feita hoje pela Tecnologia e Processos e pela conta de apoio Ti02): anúncio no Freeshop/Google (C6-C-06), peças de produto e catálogos (Promo Design V2), SEO de produtos no site, e **e-mail marketing desenhado em jun/2026** (Resend + subdomínio próprio + n8n + base de supressão; SPF/DKIM/DMARC) **[PLANEJADO]**. Lista de envio só a partir do Singu (contatos com base legal) e com descadastro. O Fuxico não envia campanha.

### C6-C-15 — Vendedores de CLT para PJ ou representante comercial (intenção do dono, 25/10/2026)

- **Tipo:** DECISÃO DO DONO A CONFIRMAR. Afeta cargos, DP, comissão e carteira.
- **Onde entra:** Parte 5 (cargos Closer e SDR: vínculo); DP V3; P44; RN-03; Parte 10 (decisão).
- **O que diz.** Fonte: `conversas/claude/Joaquim995/2026-10/2026-10-25_mudanca-de-clt-para-pj-representante_ce5b46d1.md`, falas do dono, sem dados de pessoas.
  - "Vou mudar o regime de contratação de todos os meus vendedores, hoje CLT, para PJ ou representante comercial."
  - "Hoje trabalham dentro da empresa, vendem por telefone e WhatsApp; só 2 em home office; quando eu mudar, vou liberar todos para trabalhar de casa."
  - "De toda forma eu vou mudar."
  - Cláusulas pensadas:
    - exclusividade de ramo, com multa;
    - **1 venda a cada 6 meses por empresa da carteira, senão o cliente muda de representante**;
    - o cliente pode pedir troca de representante;
    - uso de telefone, e-mail e WhatsApp da Promo.
  - O projeto "CONTRATO PJ" não foi aberto (regra do brief).
- **Comparação:** o manual trata vendedores como colaboradores (DP V3, ponto, comissão na folha, RN-02). Não há ocorrência de "representante".
- **Texto pronto (Parte 10, decisões pendentes):**
  > **Regime dos vendedores (pendente):** em 25/10/2026 o dono disse que vai trocar o vínculo de todos os vendedores de CLT para PJ/representação comercial, todos em home office, mantendo a regra da carteira (1 venda a cada 6 meses por empresa, senão troca — igual à RN-03) e o uso dos canais corporativos (Zapp, e-mail). **NÃO VERIFICADO se já foi feito.** Se for feito: comissão deixa de ir à folha (DP V3) e vira pagamento a PJ no Finance (P44); ponto e horas extras deixam de valer para eles; o Champions e o Singu continuam iguais.

### C6-C-16 — Perfil de cliente ideal (ICP) não está escrito

- **Tipo:** LACUNA, a confirmar com o dono.
- **Onde entra:** P01; 4.1; ficha do Lux ("Perfil ideal e nota": setores, locais, porte e pesos configuráveis, sem valores).
- **O que dizem:**
  - O dono deixou o "perfil de cliente ideal" em branco no regulamento de 28/01/2026 (C6-C-01).
  - Pistas na linha do tempo:
    - "atendemos apenas grandes empresas… médio a grande porte" (conta Ti02, 19/10/2026);
    - cooperativas de crédito, Unimed, órgãos federais e expositores de feiras do setor;
    - listas por CNAE no CNPJá (cursos preparatórios 8599-6/05, concessionárias; out/2026);
    - "empresas que têm o hábito de dar brindes a clientes e colaboradores" (15/09/2026).
- **Comparação:** o manual não traz os critérios do ICP. A memória de 06/12 (Singu) diz que Unimed, agro e bancos são clientes comuns.
- **Texto pronto (P01, frase nova):**
  > **ICP (a confirmar pelo dono):** empresas de médio e grande porte que dão brindes a clientes e colaboradores — cooperativas (crédito, saúde, agro), bancos, indústrias e expositores de feiras do setor; recorte por CNAE e porte no CNPJá. Os pesos ficam na configuração do Lux (nota ≥ 60 = qualificada).

## 3. Lista completa de arquivos e situação

Siglas:

| Sigla | Situação |
|---|---|
| **LI** | lido integralmente nesta passada |
| **LT** | lido em trecho |
| **V5** | já lido pela V5, não relido |
| **DUP(x)** | duplicata de x (conteúdo igual fora o cabeçalho) |
| **EST** | lido por estrutura (terceiros genérico, guia de API ou NOTEBOOK grande lido por busca) |
| **VAZIO** | caderno sem fontes |


### (c) Cadernos NotebookLM — 243 arquivos

#### api-xbz-guia-completo-de-integracao_30913bf8

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | guia de API de fornecedor (estrutura) |
| validacao/as-tendencias-de-brindes-promocionais-para-2025-sustentabili_d530ff7a.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/br-wikipedia-a-enciclopedia-livre_60c4b401.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/brindes-personalizados-conheca-as-5-melhores-empresas-seu-bo_8d339262.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/ciberseguranca-em-2025-principais-ameacas-e-como-proteger-su_c5cead13.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/guia-completo-de-tecnicas-de-personalizacao-de-brindes_7273fc12.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/minhaxbz-login_a54cc423.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/minhaxbz-xbz-ru-z_b20a9f71.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/o-site-minhaxbz-com-br-e-confiavel_e289afc3.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/o-site-xbzbrindes-com-br-e-confiavel_18be25c7.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/owasp-top-10-2025-as-principais-vulnerabilidades-da-web-e-co_7c445087.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/owasp-top-10-2025-principais-riscos-em-aplicacoes-web-metaco_29cda1cd.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/owasp-wikipedia-a-enciclopedia-livre_7bead4f8.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/promocao-de-vendas-wikipedia-a-enciclopedia-livre_0537d85a.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/retencao-do-iss-e-do-irrf-escola-de-governo_5fed9d63.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/vulnerabilidade-em-aplicacoes-da-web-wikipedia-a-enciclopedi_1f967bd7.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/xbz-api-guiaintegracao-v001-pdf_93b7cab7.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/xbz-brindes-por-dentro-da-empresa-infojobs_3fbde4db.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/xbz-sistemas-login_17a041c5.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |

#### automacao-de-entrevistas-com-n8n_9d8a3240

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | curso genérico de n8n |
| validacao/aprenda-n8n-em-1-hora-curso-de-n8n_09047021.md (arquivo de trabalho, não publicado) | EST | curso genérico de n8n |

#### bitrix-2026_5ac1a6b3

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | LI | tutorial Bitrix (Fluxos/RPA); sem menção à Promo → C6-C-12 |
| validacao/a-incrivel-ferramenta-de-fluxos-para-tarefas-e-projetos-no-b_f76a315f.md (arquivo de trabalho, não publicado) | LI | tutorial Bitrix (Fluxos/RPA); sem menção à Promo → C6-C-12 |
| validacao/automacao-de-fluxos-no-bitrix24-tarefas-e-rpa_8b3ab096.md (arquivo de trabalho, não publicado) | LI | tutorial Bitrix (Fluxos/RPA); sem menção à Promo → C6-C-12 |
| validacao/rpa-no-bitrix24-como-automatizar-tarefas-rotineiras-pdf_2dfc53bc.md (arquivo de trabalho, não publicado) | LI | tutorial Bitrix (Fluxos/RPA); sem menção à Promo → C6-C-12 |

#### bitrix24-demonstracao-completa-de-crm-e-gerenciame_3091f9e8

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | demo genérica |
| validacao/bitrix24-full-demo-2025-the-ultimate-crm-business-management_792536fa.md (arquivo de trabalho, não publicado) | EST | demo genérica |

#### copia-de-fluxos-de-trabalho-promobrindes_545d71e3

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | 1,18 MB; mesmas fontes; lido por busca |
| validacao/10-exemplos-de-diagramas-de-processos-de-negocio-bpmn-heflo_4a25347c.md (arquivo de trabalho, não publicado) | DUP(fluxos…/10-exemplos-de-diagramas-de-processos-de-negocio-bpmn-heflo) | conteúdo igual fora o cabeçalho |
| validacao/584135441-alta-performace-pdf_763334d8.md (arquivo de trabalho, não publicado) | DUP(fluxos…/584135441-alta-performace-pdf) | conteúdo igual fora o cabeçalho |
| validacao/605441029-gestao-por-processos-na-pratica-por-onde-comecar-s_384b0bfe.md (arquivo de trabalho, não publicado) | DUP(fluxos…/605441029-gestao-por-processos-na-pratica-por-onde-comecar-s) | conteúdo igual fora o cabeçalho |
| validacao/605441029-gestao-por-processos-na-pratica-por-onde-comecar-s_859bccf2.md (arquivo de trabalho, não publicado) | DUP(fluxos…/605441029-gestao-por-processos-na-pratica-por-onde-comecar-s) | conteúdo igual fora o cabeçalho |
| validacao/automacao-de-processos-na-promobrindes-com-bitrix24-e-ia_667e1349.md (arquivo de trabalho, não publicado) | DUP(fluxos…/automacao-de-processos-na-promobrindes-com-bitrix24-e-ia) | conteúdo igual fora o cabeçalho |
| validacao/automacao-de-vendas-melhores-praticas-e-beneficios-para-sua_460f022d.md (arquivo de trabalho, não publicado) | DUP(fluxos…/automacao-de-vendas-melhores-praticas-e-beneficios-para-sua) | conteúdo igual fora o cabeçalho |
| validacao/automatizando-tarefas-no-bitrix24_0869c1bd.md (arquivo de trabalho, não publicado) | DUP(fluxos…/automatizando-tarefas-no-bitrix24) | conteúdo igual fora o cabeçalho |
| validacao/bitrix24-criando-seu-primeiro-fluxo-de-trabalho_fcb35ce6.md (arquivo de trabalho, não publicado) | DUP(fluxos…/bitrix24-criando-seu-primeiro-fluxo-de-trabalho) | conteúdo igual fora o cabeçalho |
| validacao/bitrix24-rpa-no-bitrix24-como-automatizar-tarefas-rotineiras_0a1c25bf.md (arquivo de trabalho, não publicado) | DUP(fluxos…/bitrix24-rpa-no-bitrix24-como-automatizar-tarefas-rotineiras) | conteúdo igual fora o cabeçalho; só URLs de imagem diferem |
| validacao/bitrix24-tarefas-no-bitrix24-pdf_b8d15fbf.md (arquivo de trabalho, não publicado) | DUP(fluxos…/bitrix24-tarefas-no-bitrix24-pdf) | conteúdo igual fora o cabeçalho; só URLs de imagem diferem |
| validacao/bpmn-entenda-o-que-e-a-modelagem-de-processos-de-negocios-co_d8ec51de.md (arquivo de trabalho, não publicado) | DUP(fluxos…/bpmn-entenda-o-que-e-a-modelagem-de-processos-de-negocios-co) | conteúdo igual fora o cabeçalho |
| validacao/chatbot-um-guia-de-boas-praticas-para-voce-aplicar-no-seu-ne_68560ad8.md (arquivo de trabalho, não publicado) | DUP(fluxos…/chatbot-um-guia-de-boas-praticas-para-voce-aplicar-no-seu-ne) | conteúdo igual fora o cabeçalho |
| validacao/comecar-a-trabalhar-com-os-fluxos-bitrix24_bcab5774.md (arquivo de trabalho, não publicado) | DUP(fluxos…/comecar-a-trabalhar-com-os-fluxos-bitrix24) | conteúdo igual fora o cabeçalho |
| validacao/como-fazer-um-fluxograma-5-passos-faceis-modelo-editavel-mir_ed1de686.md (arquivo de trabalho, não publicado) | DUP(fluxos…/como-fazer-um-fluxograma-5-passos-faceis-modelo-editavel-mir) | conteúdo igual fora o cabeçalho |
| validacao/comparacao-entre-softexpert-bpm-vs-bitrix24-b2b-stack_0a0f9307.md (arquivo de trabalho, não publicado) | DUP(fluxos…/comparacao-entre-softexpert-bpm-vs-bitrix24-b2b-stack) | conteúdo igual fora o cabeçalho |
| validacao/estrategia-automacao-promo-brindes-pdf_da920d13.md (arquivo de trabalho, não publicado) | DUP(fluxos…/estrategia-automacao-promo-brindes-pdf) | conteúdo igual fora o cabeçalho |
| validacao/ferramentas-de-otimizacao-de-workflow-para-impulsionar-o-cre_25d53949.md (arquivo de trabalho, não publicado) | DUP(fluxos…/ferramentas-de-otimizacao-de-workflow-para-impulsionar-o-cre) | conteúdo igual fora o cabeçalho |
| validacao/fluxo-de-pedidos-producao-embalagem-e-logistica_ad646e18.md (arquivo de trabalho, não publicado) | DUP(fluxos…/fluxo-de-pedidos-producao-embalagem-e-logistica) | conteúdo igual fora o cabeçalho |
| validacao/fluxo-de-processos-promobrindes_a4b8f774.md (arquivo de trabalho, não publicado) | DUP(fluxos…/fluxo-de-processos-promobrindes) | conteúdo igual fora o cabeçalho |
| validacao/fluxograma-bitrix-24-rpa-txt_ae9c3333.md (arquivo de trabalho, não publicado) | DUP(fluxos…/fluxograma-bitrix-24-rpa-txt) | conteúdo igual fora o cabeçalho |
| validacao/fluxograma-on-line-e-gratuito-para-mapeamento-de-processos-e_a344feb7.md (arquivo de trabalho, não publicado) | DUP(fluxos…/fluxograma-on-line-e-gratuito-para-mapeamento-de-processos-e) | conteúdo igual fora o cabeçalho |
| validacao/fluxos-operacionais-e-pessoal-da-promobrindes_945e8e1c.md (arquivo de trabalho, não publicado) | DUP(fluxos…/fluxos-operacionais-e-pessoal-da-promobrindes) | conteúdo igual fora o cabeçalho |
| validacao/fluxos-operacionais-promobrindes_208da8f8.md (arquivo de trabalho, não publicado) | DUP(fluxos…/fluxos-operacionais-promobrindes) | conteúdo igual fora o cabeçalho |
| validacao/fluxos-operacionais-promobrindes_cbbfb818.md (arquivo de trabalho, não publicado) | DUP(fluxos…/fluxos-operacionais-promobrindes) | conteúdo igual fora o cabeçalho |
| validacao/fundamentos-da-transformacao-digital-mapeamento-e-automacao_168f09d7.md (arquivo de trabalho, não publicado) | DUP(fluxos…/fundamentos-da-transformacao-digital-mapeamento-e-automacao) | conteúdo igual fora o cabeçalho |
| validacao/introducao-ao-bpm-e-modelagem-com-bpmn-2-0-esesp_58ea1d2b.md (arquivo de trabalho, não publicado) | DUP(fluxos…/introducao-ao-bpm-e-modelagem-com-bpmn-2-0-esesp) | conteúdo igual fora o cabeçalho |
| validacao/manual-webservices-br-v1-0-pdf_f43d380a.md (arquivo de trabalho, não publicado) | DUP(fluxos…/manual-webservices-br-v1-0-pdf) | conteúdo igual fora o cabeçalho |
| validacao/mapeamento-dos-processos-internos-da-promobrindes_1572c3b4.md (arquivo de trabalho, não publicado) | DUP(fluxos…/mapeamento-dos-processos-internos-da-promobrindes) | conteúdo igual fora o cabeçalho |
| validacao/negocios-recorrentes-no-bitrix24-crm_021c4a7f.md (arquivo de trabalho, não publicado) | DUP(fluxos…/negocios-recorrentes-no-bitrix24-crm) | conteúdo igual fora o cabeçalho |
| validacao/operacao-promobrindes-processos-e-funcoes_0e2c675e.md (arquivo de trabalho, não publicado) | DUP(fluxos…/operacao-promobrindes-processos-e-funcoes) | conteúdo igual fora o cabeçalho |
| validacao/operacao-promobrindes-processos-e-funcoes_1486f0e0.md (arquivo de trabalho, não publicado) | DUP(fluxos…/operacao-promobrindes-processos-e-funcoes) | conteúdo igual fora o cabeçalho |
| validacao/operacao-promobrindes-processos-e-funcoes_38b2d8c6.md (arquivo de trabalho, não publicado) | DUP(fluxos…/operacao-promobrindes-processos-e-funcoes) | conteúdo igual fora o cabeçalho |
| validacao/operacao-promobrindes-processos-e-funcoes_a54d21f3.md (arquivo de trabalho, não publicado) | DUP(fluxos…/operacao-promobrindes-processos-e-funcoes) | conteúdo igual fora o cabeçalho |
| validacao/operacao-promobrindes-processos-e-funcoes_e1bf977e.md (arquivo de trabalho, não publicado) | DUP(fluxos…/operacao-promobrindes-processos-e-funcoes) | conteúdo igual fora o cabeçalho |
| validacao/otimizacao-de-processos-promobrindes-bpm-bpmn-e-automacao_69121664.md (arquivo de trabalho, não publicado) | DUP(fluxos…/otimizacao-de-processos-promobrindes-bpm-bpmn-e-automacao) | conteúdo igual fora o cabeçalho |
| validacao/plano-automacao-completo-md_665f2a17.md (arquivo de trabalho, não publicado) | DUP(fluxos…/plano-automacao-completo-md) | conteúdo igual fora o cabeçalho |
| validacao/portal-promo-doc-bpmn-pdf_eec2b6b6.md (arquivo de trabalho, não publicado) | DUP(fluxos…/portal-promo-doc-bpmn-pdf) | conteúdo igual fora o cabeçalho |
| validacao/processo-criacao-artes-pdf_7fbd972c.md (arquivo de trabalho, não publicado) | DUP(fluxos…/processo-criacao-artes-pdf) | conteúdo igual fora o cabeçalho |
| validacao/processos-artes-pdf_3a7ae245.md (arquivo de trabalho, não publicado) | DUP(fluxos…/processos-artes-pdf) | conteúdo igual fora o cabeçalho |
| validacao/processos-compras-pdf_e00279d0.md (arquivo de trabalho, não publicado) | DUP(fluxos…/processos-compras-pdf) | conteúdo igual fora o cabeçalho |
| validacao/processos-de-negocio-da-promobrindes_dca1a5c1.md (arquivo de trabalho, não publicado) | DUP(fluxos…/processos-de-negocio-da-promobrindes) | conteúdo igual fora o cabeçalho |
| validacao/processos-financeiro-pdf_8f892d19.md (arquivo de trabalho, não publicado) | DUP(fluxos…/processos-financeiro-pdf) | conteúdo igual fora o cabeçalho |
| validacao/processos-logistica-pdf_bdefefb8.md (arquivo de trabalho, não publicado) | DUP(fluxos…/processos-logistica-pdf) | conteúdo igual fora o cabeçalho |
| validacao/processos-operacionais-da-promobrindes_152bc25b.md (arquivo de trabalho, não publicado) | DUP(fluxos…/processos-operacionais-da-promobrindes) | conteúdo igual fora o cabeçalho |
| validacao/processos-prospec-ativa-pdf_db9b91de.md (arquivo de trabalho, não publicado) | DUP(fluxos…/processos-prospec-ativa-pdf) | conteúdo igual fora o cabeçalho |
| validacao/sistema-para-gestao-de-tarefas-gratuito-para-empresas-de-qua_606507bd.md (arquivo de trabalho, não publicado) | DUP(fluxos…/sistema-para-gestao-de-tarefas-gratuito-para-empresas-de-qua) | conteúdo igual fora o cabeçalho |
| validacao/tarefas-no-bitrix24_72e7a2a8.md (arquivo de trabalho, não publicado) | DUP(fluxos…/tarefas-no-bitrix24) | conteúdo igual fora o cabeçalho |
| validacao/technicaldocumentation-pdf_f18b7a0a.md (arquivo de trabalho, não publicado) | DUP(fluxos…/technicaldocumentation-pdf) | conteúdo igual fora o cabeçalho |
| validacao/todas-as-notas-17-05-2025_9942f44e.md (arquivo de trabalho, não publicado) | DUP(fluxos…/todas-as-notas-17-05-2025) | conteúdo igual fora o cabeçalho |
| validacao/xbz-api-guiaintegracao-v001-pdf_18e95df1.md (arquivo de trabalho, não publicado) | DUP(fluxos…/xbz-api-guiaintegracao-v001-pdf) | conteúdo igual fora o cabeçalho |

#### documentacao-tecnica-do-webservice-stricker_a4facbce

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | guia de API de fornecedor (estrutura) |
| validacao/manual-webservices-br-v1-0-pdf_5cb2683f.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/spot_32252b78.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/technicaldocumentation-pdf_37e361df.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |

#### estrutura-de-notebooks-promobrindes_c29e444a

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | V5 |  |
| validacao/estrutura-de-notebooks-por-area-na-promobrindes_8628f948.md (arquivo de trabalho, não publicado) | V5 |  |

#### fluxos-de-trabalho-promobrindes_8926772e

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | 2,4 MB, 5.240 notas derivadas das fontes; lido por busca |
| validacao/10-exemplos-de-diagramas-de-processos-de-negocio-bpmn-heflo_9125634b.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/584135441-alta-performace-pdf_c0fb0dbc.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/605441029-gestao-por-processos-na-pratica-por-onde-comecar-s_773f5bf0.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/605441029-gestao-por-processos-na-pratica-por-onde-comecar-s_b3a2102b.md (arquivo de trabalho, não publicado) | DUP(…gestao-por-processos…_773f5bf0) |  |
| validacao/automacao-de-processos-na-promobrindes-com-bitrix24-e-ia_3e92e9e2.md (arquivo de trabalho, não publicado) | LI | fonte da Promo |
| validacao/automacao-de-vendas-melhores-praticas-e-beneficios-para-sua_2e8e3ecf.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/automatizando-tarefas-no-bitrix24_a0e69474.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/bitrix24-criando-seu-primeiro-fluxo-de-trabalho_a1733921.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/bitrix24-rpa-no-bitrix24-como-automatizar-tarefas-rotineiras_22883348.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/bitrix24-tarefas-no-bitrix24-pdf_0afe7e8c.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/bpmn-entenda-o-que-e-a-modelagem-de-processos-de-negocios-co_121b8e81.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/chatbot-um-guia-de-boas-praticas-para-voce-aplicar-no-seu-ne_5af7066b.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/comecar-a-trabalhar-com-os-fluxos-bitrix24_11980d7b.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/como-fazer-um-fluxograma-5-passos-faceis-modelo-editavel-mir_a79aa733.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/comparacao-entre-softexpert-bpm-vs-bitrix24-b2b-stack_3573eaee.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/estrategia-automacao-promo-brindes-pdf_611064a6.md (arquivo de trabalho, não publicado) | LI | fonte da Promo |
| validacao/ferramentas-de-otimizacao-de-workflow-para-impulsionar-o-cre_46e69c47.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/fluxo-de-pedidos-producao-embalagem-e-logistica_04757960.md (arquivo de trabalho, não publicado) | V5 |  |
| validacao/fluxo-de-processos-promobrindes_8e573dde.md (arquivo de trabalho, não publicado) | LI | fonte da Promo |
| validacao/fluxograma-bitrix-24-rpa-txt_79beb70f.md (arquivo de trabalho, não publicado) | LI | fonte da Promo |
| validacao/fluxograma-on-line-e-gratuito-para-mapeamento-de-processos-e_07b445e7.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/fluxos-operacionais-e-pessoal-da-promobrindes_1cf224b7.md (arquivo de trabalho, não publicado) | LI | fonte da Promo |
| validacao/fluxos-operacionais-promobrindes_437cd7b3.md (arquivo de trabalho, não publicado) | V5 |  |
| validacao/fluxos-operacionais-promobrindes_e20e4f3d.md (arquivo de trabalho, não publicado) | DUP(fluxos-operacionais-promobrindes_437cd7b3) |  |
| validacao/fundamentos-da-transformacao-digital-mapeamento-e-automacao_c81179f4.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/introducao-ao-bpm-e-modelagem-com-bpmn-2-0-esesp_c7c38653.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/manual-webservices-br-v1-0-pdf_3ab407da.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (guia de API) |
| validacao/mapeamento-dos-processos-internos-da-promobrindes_7ea9fcfd.md (arquivo de trabalho, não publicado) | V5 |  |
| validacao/negocios-recorrentes-no-bitrix24-crm_5e383782.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/operacao-promobrindes-processos-e-funcoes_4aef3dab.md (arquivo de trabalho, não publicado) | V5 |  |
| validacao/operacao-promobrindes-processos-e-funcoes_5d8b1c42.md (arquivo de trabalho, não publicado) | DUP(operacao…_4aef3dab) |  |
| validacao/operacao-promobrindes-processos-e-funcoes_7ac6d8f4.md (arquivo de trabalho, não publicado) | DUP(operacao…_4aef3dab) |  |
| validacao/operacao-promobrindes-processos-e-funcoes_dce0e0c3.md (arquivo de trabalho, não publicado) | DUP(operacao…_4aef3dab) |  |
| validacao/operacao-promobrindes-processos-e-funcoes_faae3c33.md (arquivo de trabalho, não publicado) | DUP(operacao…_4aef3dab) |  |
| validacao/otimizacao-de-processos-promobrindes-bpm-bpmn-e-automacao_4106c2c7.md (arquivo de trabalho, não publicado) | LI | fonte da Promo |
| validacao/plano-automacao-completo-md_736f6d46.md (arquivo de trabalho, não publicado) | LI | fonte da Promo |
| validacao/portal-promo-doc-bpmn-pdf_0dee80aa.md (arquivo de trabalho, não publicado) | LI | fonte da Promo |
| validacao/processo-criacao-artes-pdf_f5eb1e1a.md (arquivo de trabalho, não publicado) | LI | fonte da Promo |
| validacao/processos-artes-pdf_a1da14ae.md (arquivo de trabalho, não publicado) | V5 |  |
| validacao/processos-compras-pdf_0b329a19.md (arquivo de trabalho, não publicado) | DUP(manual-de-operacoes…/processos-compras-pdf_74414756 (lido pela V5)) |  |
| validacao/processos-de-negocio-da-promobrindes_c713008b.md (arquivo de trabalho, não publicado) | LI | fonte da Promo |
| validacao/processos-financeiro-pdf_d8ef8838.md (arquivo de trabalho, não publicado) | V5 |  |
| validacao/processos-logistica-pdf_3fc8b969.md (arquivo de trabalho, não publicado) | V5 |  |
| validacao/processos-operacionais-da-promobrindes_c91143e4.md (arquivo de trabalho, não publicado) | V5 |  |
| validacao/processos-prospec-ativa-pdf_efc6055b.md (arquivo de trabalho, não publicado) | LI | fonte da Promo (relida; a V5 já lera) |
| validacao/sistema-para-gestao-de-tarefas-gratuito-para-empresas-de-qua_57e5534b.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/tarefas-no-bitrix24_ae539342.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico |
| validacao/technicaldocumentation-pdf_16a8bddf.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (guia de API) |
| validacao/todas-as-notas-17-05-2025_cddf41d5.md (arquivo de trabalho, não publicado) | LI | fonte da Promo |
| validacao/xbz-api-guiaintegracao-v001-pdf_fed18e05.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (guia de API) |

#### guia-de-integracao-da-api-xbz-v-001_3f721d47

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | guia de API de fornecedor (estrutura) |
| validacao/xbz-api-guiaintegracao-v001-pdf_47847b81.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |

#### informacoes-do-website-spot-e-noticias_d95b4c93

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | catálogos SPOT; terceiros |
| validacao/cat-ournature-spot-2024-25-pdf_c82fc573.md (arquivo de trabalho, não publicado) | EST | catálogos SPOT; terceiros |
| validacao/cat-spot-2024-25-pdf_c3c2476e.md (arquivo de trabalho, não publicado) | EST | catálogos SPOT; terceiros |
| validacao/diaries-2025-spot-pdf_1b707a15.md (arquivo de trabalho, não publicado) | EST | catálogos SPOT; terceiros |
| validacao/spot_e9426273.md (arquivo de trabalho, não publicado) | EST | catálogos SPOT; terceiros |

#### manual-de-operacoes-e-compras-promo-brindes_c0e9a783

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | V5 |  |
| validacao/arquitetura-do-fluxo-de-compras-promo-brindes_6c4349eb.md (arquivo de trabalho, não publicado) | V5 |  |
| validacao/arquitetura-do-fluxo-de-compras-promo-brindes_b53bced3.md (arquivo de trabalho, não publicado) | DUP(arquitetura…_6c4349eb) |  |
| validacao/processos-compras-pdf_74414756.md (arquivo de trabalho, não publicado) | V5 |  |

#### manual-webservices-stricker-brasil-v1-0_afdbf85b

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | guia de API de fornecedor (estrutura) |
| validacao/manual-webservices-br-v1-0-pdf_3f1af664.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/technicaldocumentation-pdf_20beecd8.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |
| validacao/webservice-stricker-brasil-cronograma-e-personagens_40d9d9ec.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |

#### otimizando-fluxos-de-trabalho-no-bitrix24_294f6902

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | ajuda do Bitrix (funis, CoPilot); 0 menções à Promo |
| validacao/as-melhores-automacoes-para-impulsionar-seu-2025-com-bitrix2_214e6f89.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix (funis, CoPilot); 0 menções à Promo |
| validacao/bitrix24-automacoes-por-funil-para-melhor-organizacao_c9e86db2.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix (funis, CoPilot); 0 menções à Promo |
| validacao/bitrix24-em-foco-gestao-de-tarefas-e-projetos_e490cac4.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix (funis, CoPilot); 0 menções à Promo |
| validacao/bitrix24-helpdesk_0a95e763.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix (funis, CoPilot); 0 menções à Promo |
| validacao/bitrix24-parametros-de-modelos-para-automacoes-de-funil_0d6b231f.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix (funis, CoPilot); 0 menções à Promo |
| validacao/bitrix24-parametros-de-modelos-para-automacoes-de-funil_f67c6cbb.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix (funis, CoPilot); 0 menções à Promo |
| validacao/configuracao-de-automacoes-no-bitrix24_2e9db002.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix (funis, CoPilot); 0 menções à Promo |
| validacao/configuracao-de-automacoes-no-bitrix24_9145f9f7.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix (funis, CoPilot); 0 menções à Promo |
| validacao/gerenciamento-de-fluxos-de-trabalho-por-funil_6dac08d7.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix (funis, CoPilot); 0 menções à Promo |
| validacao/organize-seus-fluxos-de-trabalho-com-o-bitrix24-tutorial_0512b005.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix (funis, CoPilot); 0 menções à Promo |
| validacao/todas-as-notas-25-08-2025_a48b1062.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix (funis, CoPilot); 0 menções à Promo |

#### personalizar-nome-e-logo-no-bitrix24_2d132eed

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-adicionar-pixel-da-meta-ao-seu-site-pdf_85688c3c.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-adicionar-produtos-aos-cart-es-de-lead-neg-cio-or-a_73e9d64a.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-adicionar-seu-site-pesquisa-do-google-pdf_955bd98f.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-adicionar-uma-base-de-conhecimento-a-uma-se-o-do-bi_fa84a24c.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-agente-de-suporte-de-ia-em-chats-de-suporte-pdf_77ef9625.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-alterar-endere-o-ou-conectar-sua-conta-do-bitrix24_7c74b2c1.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-alterar-login-ou-senha-do-bitrix24-pdf_6e50ed80.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-alterar-nome-ou-logotipo-do-seu-bitrix24-pdf_462ff9ee.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-alterar-subdom-nio-bitrix24-para-sites-lojas-on-lin_d83b1315.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-alterar-t-tulo-nome-e-nome-da-p-gina-do-formul-rio_d045598e.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-alterar-tema-de-fundo-pdf_04ea63b3.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-alugar-um-n-mero-no-bitrix24-pdf_a1ab7074.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-an-lise-bi-pdf_a6a797e4.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-an-lise-de-conversa-e-scripts-de-vendas-com-ia-no-c_b0794e89.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-an-lise-de-leads-pdf_7d552128.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-an-lise-de-neg-cios-pdf_2c8127e1.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-analisar-custos-de-an-ncios-no-bitrix24-sales-intel_2cd0a438.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-aplicativo-do-bitrix24-para-linux-pdf_e4ee104b.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-aplicativo-m-vel-bitrix24-1-pdf_f0438309.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-aplicativo-m-vel-bitrix24-pdf_1d16b85a.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-aplicativo-m-vel-documento-de-baixa-pdf_0dfa92cb.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-aplicativo-m-vel-documento-de-transfer-ncia-pdf_25d2033a.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-apple-messages-for-business-pdf_1a85890e.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-aprova-o-de-licen-a-pdf_9e7c66ce.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-armazenamento-na-nuvem-pdf_b805f79b.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-assign-admin-permissions-pdf_5a74fde0.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-assinatura-do-produto-pdf_066132c2.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-assinatura-eletr-nica-como-o-cliente-assina-um-docu_969bf9f8.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-assinatura-eletr-nica-criar-e-enviar-um-documento-p_cdc3ec26.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-assinatura-eletr-nica-no-crm-pdf_014529a4.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-assinatura-limitada-do-bitrix24-on-premise-pdf_431fdbeb.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-ativar-e-desativar-o-gerenciamento-de-tempo-e-relat_de379d82.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-ativar-o-suporte-de-parceiros-do-bitrix24-pdf_752ef10f.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-atividades-inteligentes-no-crm-pdf_6de36725.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-atividades-universais-no-crm-pdf_27dd33e7.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-atribuir-permiss-es-de-administrador-a-usu-rio-pdf_02a1bb08.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-atualizar-o-aplicativo-bitrix24-messenger-pdf_ed4ed1fa.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-atualizar-vers-o-bitrix24-on-premise-pdf_56a9e035.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-automa-o-na-assinatura-eletr-nica-do-bitrix24-pdf_9bafa345.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-avaliar-a-carga-rest-no-bitrix24-pdf_c34b62c6.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-avaliar-a-qualidade-do-servi-o-em-canais-abertos-pd_10f433cc.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-baixar-e-instalar-o-aplicativo-bitrix24-messenger-n_a54dd371.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-base-de-conhecimento-da-empresa-pdf_906f42e4.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-base-de-conhecimento-em-grupos-de-trabalho-e-projet_5eea82a6.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-bases-de-conhecimento-pdf_b61f8264.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-bate-papo-ao-vivo-como-configur-lo-e-coloc-lo-em-se_d2c96994.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-bate-papo-com-o-copilot-pdf_1f2d4faa.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-bate-papo-geral-pdf_ffa86b6e.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-bate-papo-para-tarefas-atrasadas-pdf_5eec4467.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |
| validacao/bitrix24-bate-papos-no-bitrix24-como-escolher-o-tipo-mais-ad_0bfa68ed.md (arquivo de trabalho, não publicado) | EST | ajuda do Bitrix24; genérico |

#### solucoes-sm-revenda-para-brindes-corporativos-whit_27c73bf4

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | LI | → C6-C-13 |
| validacao/como-se-destacar-e-vender-mais-em-um-marketplace-smplaces_9ed693a6.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/conheca-os-15-melhores-produtos-para-revender-em-2025-e-faze_b6efb640.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/dropi-dropshipping-automatizado-da-empreender_c2001587.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/fornecedor-speed-meeting_bc41bfa7.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/https-revendedor-smrevenda-com-br_72771a90.md (arquivo de trabalho, não publicado) | LI | → C6-C-13 |
| validacao/manual-global-de-fornecedores-de-embalagens-da-general-mills_628f140b.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/nossa-historia-so-marcas-brindes-personalizados-e-brindes-co_3a4532d4.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/qual-a-comissao-de-uma-revendedora-que-vai-revender-suas-pec_77fd7061.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/quem-somos-so-marcas-brindes_3e785d33.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/s-m-comercio-de-brindes-ltda-epp-17803832000149-consulte-aqu_33e37f34.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/saiba-como-calcular-a-comissao-dos-vendedores_878164ab.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/sm-brindes-corporativos-ltda-me-37642257000157-consulte-aqui_0b700d68.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/sm-empreendimentos-farmaceuticos-ltda-emissions-breakdown-cl_56fafb8c.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/sm-revenda-ltda-me-54512304000167-consulte-aqui-serasa-exper_d9772672.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/sm-revenda-solucoes-para-empresas-de-brindes-corporativos_672145b0.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/sm-revenda-solucoes-para-empresas-de-brindes-corporativos_a95e4f65.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/smplaces-seu-marketplace-100-gerenciavel-e-totalmente-pronto_cb7a2233.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/so-marcas-brindes-personalizados-e-brindes-corporativos-sm-r_5026610f.md (arquivo de trabalho, não publicado) | EST | terceiros/genérico (consulta de CNPJ, dropshipping, comissão genérica) |
| validacao/strategic-feasibility-and-operational-assessment-of-the-sm-r_8275c7c7.md (arquivo de trabalho, não publicado) | LT | início e conclusões → C6-C-13 |

#### tecnicas-de-venda_da9175c7

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | Dale Carnegie/persuasão; genérico |
| validacao/como-fazer-amigos-e-influenciar-pessoas-dale-carnegie-audio_5204ad0e.md (arquivo de trabalho, não publicado) | EST | Dale Carnegie/persuasão; genérico |
| validacao/persuasao-a-tecnica-secreta-para-sucesso-em-vendas_5df2de82.md (arquivo de trabalho, não publicado) | EST | Dale Carnegie/persuasão; genérico |

#### untitled-notebook_37171765

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | VAZIO | 0 fontes, 168 bytes |

#### untitled-notebook_3e5f3c56

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | VAZIO | 0 fontes, 168 bytes |

#### untitled-notebook_bbd2deca

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | VAZIO | 0 fontes, 168 bytes |

#### untitled-notebook_df7ac3a7

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | VAZIO | 0 fontes, 168 bytes |

#### untitled-notebook_e53b2fcf

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | VAZIO | 0 fontes, 168 bytes |

#### xbz-api-guia-oficial-de-integracao-cliente_3a2cdf08

| Arquivo | Situação | Nota |
|---|---|---|
| NOTEBOOK.md | EST | guia de API de fornecedor (estrutura) |
| validacao/xbz-api-guiaintegracao-v001-pdf_9948ca79.md (arquivo de trabalho, não publicado) | EST | guia de API de fornecedor (estrutura) |

**Totais da lista (c):** DUP: 58 · EST: 148 · LI: 18 · LT: 1 · V5: 13 · VAZIO: 5 · total: 243

### (d) Linha do tempo — 24 arquivos mensais

| Arquivo | Itens | Situação |
|---|---|---|
| 2024-10.md | 5 | LI (linha a linha) |
| 2024-11.md | 19 | LI (linha a linha); itens abertos: Resumo Geral, Treinamento, Especialista Closer (busca) |
| 2025-01.md | 1 | LI; Mapa mental (busca, sem regra) |
| 2025-04.md | 4 | LI; Princípios e Valores (busca, sem regra de captação) |
| 2025-05.md | 119 | filtro de palavras e tema; nada novo de captação |
| 2025-06.md | 178 | filtro; nada novo |
| 2025-07.md | 222 | filtro; nada novo de captação (compras: V5/outros forks) |
| 2025-08.md | 264 | filtro; nada novo de captação |
| 2025-09.md | 117 | filtro; aberto: Estrutura do Departamento Comercial (29/09) → C6-C-06, C6-C-LUX |
| 2025-10.md | 85 | filtro; marketing (peças) → C6-C-14 |
| 2025-11.md | 180 | filtro; Processo cadastro Bitrix e processos antigos (temas de outros forks) |
| 2025-12.md | 351 | filtro; abertos: Reev (13/12), Remix de regras de comissão (09/12) |
| 2026-01.md | 216 | filtro; abertos: Regulamentação da Carteira (projeto + 2 conversas) → C6-C-01 |
| 2026-02.md | 190 | filtro; abertos: ABUP Show, Dashboard de meta e comissão → C6-C-LUX, C6-C-04 |
| 2026-03.md | 402 | filtro; abertos: Instagram (02 e 04/03), Módulo Lux (09/03), LUX-01, LUX-INFO (tem segredo), Gupy, Stakeholders, Freeshop (tem segredo), resumos de Sherlock/Lusha/LeadContact/PhantomBuster/LUX-SCRAPING/Google Place |
| 2026-04.md | 455 | filtro; abertos: Portais de Compra, Calendário de Feiras, Cooperativa MT (pesquisa fiscal, sem decisão) |
| 2026-05.md | 775 | filtro; aberto: Zaxapp (arquivo vazio, 230 B) |
| 2026-06.md | 744 | filtro; abertos: E-mail marketing → C6-C-14; CNPJá (17/06) |
| 2026-07.md | 677 | filtro; abertos: Competição/dinâmicas (13, 16, 17 e 20/07) → C6-C-04; Buscar empresa para cadastro; GMN; LinkedIn |
| 2026-08.md | 659 | filtro; abertos: Conflito de Carteira (27/08) → C6-C-02; META_SEMANA (10/08); Horas extras de vendedores (só o resumo) |
| 2026-09.md | 1.010 | filtro (226 KB); abertos: sessão Ti02 "empresas que dão brindes" (15/09), schema `prospeccao` (23/09), Rodízio (24/09) → C6-C-03, LinkedIn (23/09), Freepik (29/09) → C6-C-08, Campeonato 100+100 (28/09) |
| 2026-10.md | 3.652 | filtro (955 KB); abertos: schema `prospeccao` (05/10), CNAE/CNPJá (09/10, tem segredo), feiras (16 e 19/10), PJ/representante (25/10) → C6-C-15, comissão recalculada (só o resumo; holerites não abertos), Snov (29/10). CONTRATO PJ: não aberto |
| 2026-11.md | 1.478 | filtro (379 KB); abertos: política de frete (05/11, já é V5-11), Auditoria de regras de negócio (12/11, sem regra), Carteira Bitrix (18/11) → C6-C-02 |
| 2026-12.md | 11 | LI (linha a linha); nada de captação |

**Itens da linha do tempo não abertos por regra:** "CONTRATO PJ" (contrato), "Planilha de comissão recalculada" (holerites; só o resumo), "ACERTO TRABALHISTA", "RESOLUÇÃO - ABACAXIS", "Exames …", coleta forense e casos jurídicos de pessoas. Projetos e memórias Adm01 ficam com os forks A e D; aqui só entraram as datas.

# ANEXO D — parte D (íntegra)

### COB-C6 — Parte D: memórias do Claude da conta Adm01 (`~/Acervo-IA/memorias-claude/Adm01/`)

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
