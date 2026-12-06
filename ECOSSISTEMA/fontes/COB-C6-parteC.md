# COB-C6 — parte C: cadernos NotebookLM da Adm01 (restantes) + linha do tempo (24 meses)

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
