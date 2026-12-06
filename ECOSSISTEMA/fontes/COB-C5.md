# COB-C5 — Cobertura do Acervo-IA, conta Ti01: projetos não lidos, planos do projeto principal e memórias

Validador C5, 06/12/2026. Só leitura. Fatia: (a) os 141 projetos de `~/Acervo-IA/projetos-claude/Ti01/` cujo nome não aparece no manual
nem na V5 §4 (93 com conteúdo e 48 quase vazios); (b) no projeto principal "BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS": o PROJETO.md, os planos de execução E01–E17 com índice, os planos 21–24 e os planos não citados ou só buscados (02, 09, 10, 15, 17, 19); (c) `~/Acervo-IA/memorias-claude/Ti01/`: memória geral, perfil, tópicos, áreas e as 148 pastas `projects/*` que o manual não cita.

A leitura foi dividida em 11 partes (H0 feita pelo C5; H1–H10 por ajudantes com o mesmo brief). Os relatórios parciais, com o texto integral de cada achado, estão em `~/projetos/_tmp/claude/manual/validacao/c5-partes/H0.md … H10.md`. Este arquivo reúne tudo: o resumo e a consolidação (§1), os achados de cada parte (§2) e a lista de arquivos de cada parte (§3).

## 1. Resumo

### 1.1 Números

| Parte | Fatia | Arquivos | Lidos inteiros | Por estrutura + busca | Cópias idênticas (md5/cmp) | Excluídos | Achados |
|---|---|---|---|---|---|---|---|
| H0 | 48 projetos quase vazios + memórias gerais Ti01 | 48 + 18 | 45 + 17 | 0 | 0 | 3 + 1 | 6 (C5-M) |
| H1 | Planos E01–E04 + índice | 5 | 1 | 4 | 0 | 0 | 26 (C5-E1) |
| H2 | Planos E05–E09 | 5 | 0 | 5 | 0 | 0 | 16 (C5-E2) |
| H3 | Planos E10–E17 + índice | 9 | 1 | 8 | 0 | 0 | 19 (C5-E3) |
| H4 | PROJETO.md e planos 02, 09, 10, 15, 17, 19, 21–24 | 12 | 10 | 2 | 0 | 0 | 14 (C5-PL) |
| H5 | GIFT STORE | 138 | 12 | 115 | 10 | 1 | 15 (C5-GS) |
| H6 | 18 projetos de fornecedores, catálogo e gravação | 121 | 31 | 63 | 19 | 8 | 12 (C5-CT) |
| H7 | 18 projetos de clientes, finanças, pessoas e Bitrix | 121 | 20 | 79 | 19 | 3 | 11 (C5-CL) |
| H8 | 26 projetos de logística, Zapp, Evolution, Fuxico, Visão, n8n | 159 | 24 | 103 | 31 | 1 | 18 (C5-LG) |
| H9 | 30 projetos de infraestrutura, MCPs e Lovable | 101 | 36 | 39 | 22 | 4 | 10 (C5-IF) |
| H10 | 148 pastas de memória de projeto (Ti01) | 458 | 454 | 0 | 0 | 4 | 25 (C5-ME) |
| **Total** | | **1.195** | **651** | **418** | **101** | **25** | **172** |

"Por estrutura + busca": títulos inteiros lidos e trechos de regra, prazo, cargo, aprovação e decisão lidos de fato. Ficaram nesse grupo os planos de execução, em que cada item repete o mesmo modelo de etapas gerado por script: o cabeçalho de regra de cada item foi lido inteiro. Também ficaram os manuais de API de terceiros, códigos, dumps e mapeamentos coluna a coluna. Excluídos sem abrir: arquivos de credenciais (`CREDENCIAIS - API`, `CREDENCIAIS_*`, `Usuarios e Senhas`) e documentos pessoais (exames, processos trabalhistas, obra da residência).

### 1.2 Os 5 achados mais importantes

1. **O pagamento ao fornecedor não tem travas contra fraude no manual, e há uma contradição sobre o comprovante** (C5-E1-01..05, C5-PL-09/10):
   - a troca de chave PIX tem quarentena de 24 h, confirmação por outro canal e exige que o titular da chave seja o CNPJ do fornecedor;
   - a alçada-alvo é de R$ 3.000, somando o total do pedido e o dia, para que não se burle dividindo o pagamento; a recusa exige motivo;
   - deve haver um pedido de pagamento único com todas as parcelas;
   - o comprovante é enviado **só pelo Finance**, mas o manual (P23) diz que é o Supply.
2. **As decisões do dono de 06/12 sobre carteira e rodízio não estão no manual** (C5-CL-01, C5-E3-07, C5-E1-17/18):
   - status ativo / ex-cliente / prospect com IPC;
   - 20 empresas protegidas por 6 meses;
   - avisos em 90/60/30/15 dias;
   - teto de 100 por semana;
   - validação da IC em 7 dias.

   O rodízio do Singu está ligado com regras que o dono nunca validou e sem nenhum SDR cadastrado. Também faltam a ausência e o desligamento do vendedor e o crédito do closer anterior por 30 dias.
3. **Patrimônio (RN-32), rastreabilidade e custódia (RN-33..35) e auditoria (RN-36) estão só citados, não descritos como processo** (C5-PL-04..08, C5-E2-03/04, C5-E3-09, C5-E1-24). Faltam:
   - contagem cega diária, crachá por sessão, foto só pela câmera, etiqueta vermelha de quarentena e ocorrência interna em 24 h;
   - trilha de 5 anos, login nominal com segundo fator, fim das contas compartilhadas, termo de ciência assinado por todos e revisão mensal de acessos;
   - checklist único de desligamento (bens, vales, carteira, número do WhatsApp, acessos), com a rescisão travada até a devolução.
4. **Há novas contradições entre regras do dono, que pedem DD nova**:
   - **conserto interno:** Fast no manual × Estoki nos planos 21/E08 (C5-E2-07, C5-PL-03);
   - **manutenção de máquinas:** Fast × Finance/Patrimônio pela RN-32 (C5-PL-01);
   - **expedição parcial:** vendedor × Gestão Administrativa (C5-E2-12);
   - **distribuição de conversa nova:** automática no Zapp × RN-06 (C5-LG-10);
   - **vales e empréstimos:** Painel Financeiro × Finance × DP V3 (C5-ME-06);
   - **markup do catálogo:** ×1,5 gravado no cadastro (C5-CT-01) × 115% (×2,15) com preço sugerido ×2,50 (C5-GS-01) × piso de 2× o custo no manual;
   - **Zapp V3:** tratado como "próxima versão" nas linhas 1218/1725 × DD-25 (C5-E3-01).
5. **Faltam as regras de operação do WhatsApp** (C5-E3-02/03, C5-E1-16, C5-PL-12, C5-LG-10..15):
   - três classes de mensagem (transacional, marketing, interna); o descadastro bloqueia só marketing, nunca boleto e NF;
   - ciclo de vida do número do vendedor: aquecimento de 14 dias, banimento, perda e portar a linha antes de desligar;
   - em 2026 o WhatsApp ficou 1 mês caído sem ninguém notar, e falta o procedimento de queda;
   - a troca do telefone pelo código LID pode duplicar clientes;
   - a DD-14 precisa valer também para mídia e logs;
   - aposentar o Zapp V3 não pode desligar o banco self-hosted, que guarda dados do Financeiro e chaves PIX.

Outros grupos fortes:
- **Logística** (C5-LG-02..04, C5-ME-20, C5-E2-02):
  - pesagem e cubagem na expedição: em mar/2026, 80% dos pedidos foram faturados com peso maior que o declarado;
  - o Lalamove leva a carga até o terminal da transportadora (frete em duas pernas);
  - a conta Lalamove é pré-paga e não tem responsável pela recarga;
  - a transportadora e o motorista precisam ser validados antes da 1ª contratação.
- **Catálogo** (C5-CT-02..06, C5-GS-02/05, C5-ME-01..03):
  - 5º caminho do produto: o próprio fornecedor grava, com arte em até 15 dias úteis e maquete a aprovar;
  - a UF fiscal do fornecedor e a quantidade mínima de compra não estão no manual;
  - decisões de padronização de 22/03/2026: origem China, marca "Spot | Stricker", IPI 0% e proibido apagar;
  - a sincronia da Spot parou pela 2ª vez, e os documentos já trazem a frequência e o alarme;
  - preço da gravação: piso de R$ 1,50 e setup por cor.
- **Plataforma** (C5-IF-01..03): falta a regra D40 de onde roda cada sistema e a regra 17 da VPS. A VPS é um ponto único, em Ubuntu sem suporte e sem backup externo. Falta também o banco "BrasilMarcas" como data warehouse do Metabase.
- **Zero perda** (C5-E3-10, C5-CL-04/06, C5-IF-04):
  - os planos de 26/11 mandam "apagar" em vários pontos;
  - o banco antigo `financeiro_promo` (92 tabelas) e o `gestao_time_promo`, que ainda publica o ponto no Bitrix, estão fora do plano;
  - bancos antigos com histórico de WhatsApp estão marcados para desativação.

### 1.3 Achados repetidos entre partes (usar um texto só)

| Tema | IDs | Texto a usar |
|---|---|---|
| Comprovante ao fornecedor (Finance envia) | C5-E1-03 = C5-PL-10 | C5-E1-03 |
| Antifraude PIX e alçada | C5-E1-01/02 = C5-PL-09 | C5-E1-01 e 02 |
| Conserto interno (sistema e regras) | C5-E2-06/07 = C5-PL-03 | C5-PL-03 (traz a decisão a pedir) + C5-E2-06 (como funciona) |
| Patrimônio (RN-32) | C5-E1-24 = C5-PL-04 | C5-PL-04 |
| RN-35/RN-36 (custódia e auditoria) | C5-E2-03/04, C5-E3-09, C5-PL-06/08 | C5-PL-06 e 08 como processo; C5-E3-09 na 5.10 |
| Cancelamento e alteração depois de formalizado | C5-E2-01 = C5-PL-11; ligado a C5-E1-12/13 | C5-E2-01 |
| Regras do Zapp e número do vendedor | C5-E3-02/03, C5-E1-16, C5-PL-12 | C5-E3-02 (classes) + C5-E3-03 (número) |
| Pedido à SPOT só com aprovação humana | C5-M-01 = C5-ME-19 | C5-M-01 |
| Peso e frete | C5-LG-04 ≈ C5-ME-20 | C5-LG-04 |
| Homologação de transportadora/fornecedor | C5-E2-02, C5-E1-07, C5-ME-15 | C5-E2-02 (transportadora) + C5-E1-07 (fornecedor) |
| Padronização do catálogo / nada se apaga | C5-CT-06, C5-ME-01/02 | C5-CT-06 |
| Markup | C5-CT-01 × C5-GS-01 (fontes divergem entre si) | Juntar numa DD nova: "qual é o M da fórmula de preço" |
| Recrutamento por IA (SELENA/TALON) | C5-M-03 = C5-ME-23 | C5-M-03 |
| Nome do coordenador de TI | C5-M-05 = C5-IF-10 | manter Bitrix ao vivo |
| Metabase / data warehouse | C5-IF-03 = C5-ME-07 | C5-IF-03 |
| Saída do Lovable e onde roda cada sistema | C5-IF-01 ≈ C5-ME-25 | C5-IF-01 |
| Régua de prazos (5.11) | C5-E1-19, C5-E3-16, C5-PL-07 | juntar os três numa só tabela |
| Segredos no Acervo-IA | C5-GS-14, C5-CT-12, C5-LG-18, C5-IF-09, H7 §1, H0 §4 | uma linha na 9.6: "rotacionar o que ainda vale; lista em COB-C5" |

### 1.4 O que ainda não foi coberto (para o coordenador)

- **Projetos que só "casaram" pelo nome.** O grep de nomes marcou como citados alguns projetos da Ti01 só porque têm o mesmo nome de um sistema: SINGU, HELLO, MATCH, MULTIPLIXE, SENTINELA, LOGGI, ZAPP WEB, ESTOKI, TASK GIFTS, FAST GRAVA, MY PLACE, FINANCE HUB, Bitrix, GITHUB - PROMO BRINDES, Painel Financeiro, QDRANT, API - EVOLUTION API e os MCP de Sentinela e Match. Pela regra do brief, ficaram fora desta fatia. Os dossiês citam a página de `~/Acervo-IA/sistemas/` e não os `docs/` desses projetos. Exemplos: ZAPP WEB tem 623 KB e 20 arquivos; SINGU, 111 KB; HELLO, 113 KB. **Se foram lidos: NÃO VERIFICADO.**
- **Planos citados só por código.** Os planos 01, 03 e 04 e os itens cortados pelo gerador dos planos E01–E17 estão nessa situação. Os itens cortados são CH-89/90, FI-62..72, SU-44..50, GI-34, DE-24, LO-36, ES-27..35, FA-17..33, SI-19..23, BX-17..19 e DP-11..31. Os dossiês citam esses itens só pelo código, e o texto completo está nos planos 11, 13, 14 e 24. O H4 leu o plano 24 por estrutura e confirmou que o anexo do Bitrix o absorveu. Mesmo assim, as regras dos planos 01, 03 e 04 só entraram no manual por meio dos achados C5-E1.
- **Alerta recebido durante o trabalho, fora da fatia:** 12 workflows do GitHub quebrados na main (5 no Departamento_Pessoal_V3, 1 no Loggi_Flow_V2 e 6 no Zapp_Web_V2). Não investigado.
- **Cópia acidental de credenciais.** Ao converter os arquivos, o ajudante H7 criou `~/projetos/_tmp/claude/manual/validacao/srv/H7/BANCO DE DADOS - SUPABASE - EMPRESAS__CREDENCIAIS_ESTADO_CRM.md.txt`. Ninguém leu o arquivo e ele não foi apagado, pela regra de não excluir; quem coordena decide se sai. As pastas de trabalho `srv/H2`, `srv/H5`, `srv/H7`, `c5-partes/h3work` e `c5-partes/h10work` têm cópias convertidas de documentos que repetem os segredos das origens.

---

## 2. Achados (texto integral de cada parte)

### Parte H0 — C5-H0 — leitura feita pelo próprio C5: projetos quase vazios (< 4 KB) da Ti01 e memórias gerais da Ti01


**C5-M-01 · LACUNA · Parte 3 P22 (Ordem de compra ao fornecedor), Parte 4.6 Compras, Parte 6 Promo Supply V2**
- Fonte: `~/Acervo-IA/projetos-claude/Ti01/SPOT - STRICKER - MCP - V1/PROJETO.md` ("Key learnings": `confirmar-orcamento/` nunca pode ser repetido automaticamente; qualquer fluxo deve ter checkpoint de aprovação humana — "não negociável"; o envio do destino ficou desligado de propósito até existir o fluxo com aprovação).
- O manual (P22, linha 634) diz "pedido automático por API (XBZ, SPOT)" sem trava.
- Texto pronto para colar (P22): "**Trava do pedido automático.** Quando o Supply envia o pedido ao fornecedor por API ou robô de portal (SPOT/Stricker, XBZ), o último passo — a confirmação do pedido — só sai depois de um **aprovador humano** (Comprador) conferir item, quantidade, preço e endereço. Se der erro, o sistema **não reenvia sozinho**: avisa o Comprador, que confere no portal se o pedido foi criado antes de tentar de novo (risco de pedido em dobro)."

**C5-M-02 · MELHORIA · Parte 9.6 Riscos; Parte 6 Promo Lux V2 / Singu V2 (captação e enriquecimento)**
- Fonte: `~/Acervo-IA/projetos-claude/Ti01/Apify - API/PROJETO.md` (conta Apify bloqueada em 06/03/2026 por estourar o teto mensal nos primeiros dias; boa parte do gasto foi desperdício: execuções abortadas e buscas repetidas do mesmo alvo); `.../LUX - INFO/PROJETO.md` (Lusha + LinkedIn com cookie que expira; vigia a cada 20 min avisa quando expira).
- Texto pronto para colar (9.6): "**Custo das ferramentas pagas de captação** (Apify, Lusha, LinkedIn, PhantomBuster). Em 03/2026 a conta da Apify foi bloqueada por estourar o teto do mês em poucos dias, com gasto desperdiçado em buscas repetidas. Regra para o Lux/Singu: toda busca paga tem **teto de custo por execução**, o sistema **não repete** busca de empresa/contato já pesquisado (confere antes no Singu) e avisa a TI quando o gasto do mês passa de 80% do plano ou quando o login da ferramenta expira."

**C5-M-03 · LACUNA (ligada à DD-09) · Parte 10.2 DD-09; Parte 4.15 RH**
- Fonte: `~/Acervo-IA/projetos-claude/Ti01/AGENTE DE IA - RECRUTAMENTO - SELEÇÃO/PROJETO.md` (agente "SELENA/TALON": lê o currículo contra a vaga, dá nota com peso para requisito obrigatório × desejável e comportamento, e faz a pré-entrevista pelo WhatsApp em tom diferente por tipo de vaga — operacional, criativa, corporativa —, com sequência de cobrança para quem não responde; integração prevista com Bitrix, n8n e IA de voz).
- Texto pronto para colar (DD-09, coluna "Por quê"): "O planejamento também previa um **agente de IA de pré-entrevista pelo WhatsApp** (nota do currículo com peso para requisito obrigatório e desejável, tom por tipo de vaga, cobrança de quem não responde). Qualquer que seja a escolha, esse agente nasce no **Fator X** (RN-29) e conversa pelo **Zapp**; o resultado vai para o sistema de recrutamento escolhido."

**C5-M-04 · MELHORIA · Parte 9 (regras de trabalho da TI) / Parte 6 §7 Plataforma**
- Fonte: `~/Acervo-IA/projetos-claude/Ti01/REPOSITÓRIO - ATOMICABR - GITHUB/PROJETO.md` (o repositório `atomica-swarm-infra` é a fonte da verdade da infraestrutura; toda mudança feita no Portainer vira commit em até 10 minutos; mudança na Evolution API só pelo repositório, nunca direto no Portainer).
- Texto pronto para colar: "**Infraestrutura (VPS AtomicaBR).** O repositório de infraestrutura é a fonte da verdade: mudança feita no painel (Portainer) precisa virar registro no repositório em até 10 minutos; a Evolution API (WhatsApp) só muda pelo repositório. Sem isso, a próxima atualização desfaz a mudança sem aviso."

**C5-M-05 · CONTRADIÇÃO leve (verificar) · Parte 5.7 e anexo ORGANOGRAMA (coordenação de TI)**
- Fonte: `~/Acervo-IA/memorias-claude/Ti01/profile.md` e `MEMORIA-GERAL.md` chamam o coordenador de TI de "Abner Silva, Coordenador de Inovações/TI"; o manual (linhas 981, 994, 1083) usa "Abner Pereira, Coordenação – Tecnologia e Processos" (Bitrix ao vivo).
- Texto: manter o nome e o cargo do Bitrix ao vivo; registrar em nota "nas memórias do Claude aparece como 'Coordenador de Inovações/TI'". Sem outra ação.

**C5-M-06 · DIVERGÊNCIA HISTÓRICA · Parte 8-B (n8n)**
- Fonte: `~/Acervo-IA/projetos-claude/Ti01/n8n - Automações/PROJETO.md` (fluxo n8n que gera a **proposta comercial em PDF** a partir do orçamento do Bitrix, com imagem real do produto e figura de reserva quando falta imagem).
- Hoje a proposta é do Gifts V4 (orçamento). Registrar na tabela de herança da 8-B: "Proposta em PDF a partir do orçamento do Bitrix (n8n) → herdeiro: Promo Gifts V4; levar a regra 'sem imagem do produto → figura de reserva, nunca proposta sem imagem'."

Sem achado (já cobertos pelo manual ou só técnicos): fluxo real do pedido e papéis (`areas/ecossistema-sistemas.md` = README:94 e DD-01); Zapp V2 na Hostinger com banco novo (dossiê Zapp); repositório do Gifts público por falta de verba (dossiê Gifts §0); cadastro de empresas fora do Champions (dossiê Champions); hierarquia de cooperativas (dossiê Singu); demais memórias de MCP, deploy, Hermes, Evolution, Sentry, Jina, Vercel.


### Parte H1 — C5-H1 — Cobertura dos planos de execução E01–E04 (Champions, Finance, Supply, Gifts)


#### C5-E1-01 — LACUNA — Antifraude da chave PIX do fornecedor
- **Onde entra:** Parte 3, P23; Parte 4 §4.14 (Contas a Pagar); Parte 5 §5.13.
- **O que o documento diz:** `DOCS/claude-planos-execucao-E02.md:544` (FI-06): status da chave por fornecedor (nova / em validação / validada / bloqueada), quem validou e quando; pagamento barrado se a chave não está validada; mesma regra para favorecido e CNPJ do boleto; **chave nova ou trocada fica 24 h em quarentena**; a confirmação com o fornecedor é feita **por canal diferente** do que pediu a troca (telefone fixo do cadastro, e-mail do domínio, videochamada), nunca pelo mesmo WhatsApp; o titular da chave devolvido pela consulta do banco tem de bater com o CNPJ/razão social do fornecedor; dupla checagem (Compras confirma, Financeiro valida); histórico de chaves imutável. Furo do n8n "PIX - Validacao": validar uma chave validava todas.
- **Conferência:** MANUAL P23 (linha 635) diz só "Finance valida chave PIX/boleto"; `sistemas/Promo_Finance_V2.md:163` só cita "antifraude chave PIX [PLANEJADO]".
- **Texto pronto para colar (§4.14, "Processos do dono"):**
  > **Chave PIX do fornecedor (antifraude, plano FI-06):** o Financeiro só paga em chave **validada** para aquele fornecedor. Chave nova ou trocada fica **24 horas em quarentena**. A troca é confirmada com o fornecedor **por outro canal** (telefone fixo do cadastro, e-mail do domínio da empresa ou vídeo), nunca pelo mesmo WhatsApp que pediu a troca. O titular da chave informado pelo banco tem de ser o mesmo CNPJ do fornecedor. Compras confirma, o Financeiro valida, e o histórico de chaves não pode ser apagado. A mesma checagem vale para o favorecido e o CNPJ do boleto. **[A CONSTRUIR]**

#### C5-E1-02 — LACUNA — Alçada-alvo do pagamento a fornecedor (R$ 3.000) e regras de aprovação
- **Onde entra:** Parte 5 §5.13 (hoje diz só "acima de R$ 5.000"); Parte 4 §4.14; Parte 3 P23.
- **O que o documento diz:** `E02.md:596` (FI-07): faixa de **R$ 3.000 para fornecedor**, aprovador do Financeiro, com substituto, aviso de recusa ao solicitante e **motivo de recusa obrigatório** (risco de duplicidade, informação inconsistente, já pago + texto); vale para PIX, boleto e vale/salário; a alçada é avaliada sobre o **valor total do pedido de compra** e sobre a **soma dos pagamentos ao mesmo fornecedor no mesmo dia** — dividir em parcelas de até R$ 3.000 não dispensa aprovação. `E02.md:647` (FI-08): o status "pago" fica **bloqueado** sem a aprovação (trava no servidor, não só alerta).
- **Conferência:** MANUAL §5.13 (linha ~1172) e §4.14 "Hoje" falam de R$ 5.000 (estado do código); "motivo de recusa" e "fracionar" não aparecem em nenhum arquivo do manual.
- **Texto pronto para colar (§5.13, depois da linha da alçada):**
  > **Alçada-alvo (plano FI-07/FI-08):** pagamento a fornecedor acima de **R$ 3.000** precisa de aprovação do Financeiro (com substituto). O valor considerado é o **total do pedido de compra** e a **soma do dia para o mesmo fornecedor** — dividir em parcelas menores não dispensa a aprovação. Recusa exige motivo (risco de duplicidade, informação inconsistente, já pago, outro) e avisa quem pediu. Sem aprovação, o sistema não deixa marcar "pago". Vale para PIX, boleto, vale e salário. Os R$ 5.000 de hoje são a regra provisória do código.

#### C5-E1-03 — CONTRADIÇÃO — Quem envia o comprovante ao fornecedor
- **Onde entra:** Parte 3, P23; Parte 4 §4.6 (Kanban ALVO Supply) e §4.14.
- **O que o documento diz:** `E02.md:1005` (FI-15): "Comprovante ao favorecido: **um envio só**, pelo canal padrão do cadastro do fornecedor (WhatsApp via Zapp ou e-mail; vale → colaborador), **disparado pelo Finance**. O Supply **não** reenvia (no Bitrix os robôs 1746 e 3096 enviavam duas vezes)". `E03.md:2300-2301` (SU-28): "O Supply não envia comprovante (envio único é do Finance)". `E02.md:954` (FI-14): o evento "pago" volta ao Supply e ao Champions, uma vez.
- **Conferência:** MANUAL linha 635 (P23): "Finance … paga e devolve o comprovante; **Supply envia o comprovante ao fornecedor pelo Zapp**".
- **Texto pronto para colar (substitui a frase em P23):**
  > O Finance paga e **ele mesmo** envia o comprovante ao fornecedor, uma vez só, pelo canal do cadastro (WhatsApp pelo Zapp ou e-mail); o Supply e o Champions recebem o aviso "pago" para a linha do tempo, mas **o Supply não reenvia** o comprovante (no Bitrix ele saía duas vezes).

#### C5-E1-04 — LACUNA — Um pedido de pagamento com todas as parcelas e o gatilho de cada uma
- **Onde entra:** Parte 3, P23, P24 e P32b; Parte 4 §4.14 (Kanban ALVO).
- **O que o documento diz:** `E02.md:748-749` (FI-10) e `E03.md:2223-2224` (SU-27): pedido de pagamento por **pedido de compra + parcela** (chave única: nunca duas contas para a mesma parcela), com prioridade **Urgente / Diário**, fornecedor, favorecido, chave do cadastro, centro de custo e **empresa pagadora**. `E02.md:802` (FI-11) e `E03.md:1917` (SU-23): o Supply manda **um** pedido com todas as parcelas e o gatilho de cada uma (entrada; "no despacho"; "após triagem em SP"; item liso sem triagem = "recebimento conferido"); o Finance paga a entrada e deixa as demais "aguardando gatilho"; o Supply só pode **liberar à mão com motivo**, nunca pedir de novo. `E03.md:2146` (SU-26): gravação externa é paga **depois de liberada a coleta**. `E02.md:698` (FI-09): **banco pagador obrigatório**, com padrão por empresa pagadora. `E02.md:1159` (FI-18): centro de custo e classificação herdados do pedido de compra.
- **Conferência:** "aguardando gatilho", "banco pagador", "por parcela" não aparecem no manual. Os gatilhos "no despacho"/"após triagem" reforçam o CONFLITO já registrado (P24, V2-OP-08); a RN-21 (saldo só após triagem aprovada) é a regra vigente — divergência histórica, não erro.
- **Texto pronto para colar (§4.14, "Processos do dono"):**
  > **Um pedido de pagamento por compra (plano FI-10/FI-11, SU-23):** o Supply manda **um único** pedido com todas as parcelas e o momento de pagar cada uma (entrada; saldo depois da triagem aprovada — RN-21; item liso sem triagem: depois do recebimento conferido; gravação externa: depois de liberada a coleta). O Financeiro paga a entrada e deixa as outras parcelas "aguardando". O Supply nunca pede a mesma parcela de novo; só pode liberar uma parcela à mão, com motivo. Cada pedido traz prioridade (Urgente ou Diário), empresa pagadora, **banco pagador (obrigatório)** e centro de custo copiados da compra. **[A CONSTRUIR]**

#### C5-E1-05 — LACUNA — Comprovante obrigatório e motivos padronizados de falha no pagamento
- **Onde entra:** Parte 4 §4.13 e §4.14.
- **O que o documento diz:** `E02.md:905` (FI-13): pagamento manual exige comprovante (status "pago manualmente"). `E02.md:1718` (FI-29): baixa manual de recebimento exige comprovante; baixa automática vem da conciliação. `E02.md:853` (FI-12): motivos padronizados de falha — PIX (chave incorreta, saldo insuficiente, acima do limite, PIX fora do ar, falar com o banco); boleto (não registrado, saldo insuficiente, código de barras inválido, já pago); tela "não realizado" com motivo e reenvio; trava contra pagamento em dobro (chave+valor; código de barras+valor+vencimento).
- **Conferência:** MANUAL §4.14 tem "pendências padrão: PIX devolvido, dados bancários divergentes, pagamento já feito"; não tem a exigência de comprovante nem a lista de falhas.
- **Texto pronto para colar (§4.14):**
  > Pagamento feito à mão só fecha **com comprovante anexado**; baixa manual de recebimento também. Pagamento que falha fica em "não realizado" com motivo da lista (PIX: chave incorreta, saldo insuficiente, acima do limite, PIX fora do ar, falar com o banco; boleto: não registrado, saldo insuficiente, código de barras inválido, já pago) e pode ser reenviado. O sistema barra o mesmo PIX (chave + valor) ou o mesmo boleto (código + valor + vencimento) duas vezes (plano FI-12/13/29).

#### C5-E1-06 — LACUNA — Quando começa o prazo e o acompanhamento do fornecedor
- **Onde entra:** Parte 3, P22 e P24; Parte 4 §4.6.
- **O que o documento diz:** `E03.md:1538` (SU-18): o pedido aos demais fornecedores pede confirmação dos dados; **o prazo de produção começa no aceite do fornecedor**. `E03.md:2300` (SU-28): pagamento antecipado → o acompanhamento abre quando o Finance confirma o pagamento; faturado (boleto 30 dias) ou cartão → abre no aceite do fornecedor.
- **Conferência:** "aceite do fornecedor" não aparece no manual.
- **Texto pronto para colar (P22):**
  > O prazo de produção conta do **aceite do fornecedor** (ele confirma pedido, quantidade, valor e dados de pagamento). Se a compra é paga antes, o acompanhamento começa quando o Finance confirma o pagamento; se é faturada ou no cartão, começa no aceite (plano SU-18/SU-28).

#### C5-E1-07 — LACUNA — Trava da homologação de fornecedor
- **Onde entra:** Parte 4 §4.6 ("Regras e processos do dono"); Parte 3, P21.
- **O que o documento diz:** `E03.md:1232` (SU-14): checklist antes da 1ª compra e antes de qualquer pagamento (Receita, Escavador, consulta financeira, Street View, comentários do Google, Reclame Aqui, validação presencial) com resultado **Validado** ou **Risco de Fraude**; **fornecedor não homologado não entra em cotação nem recebe ordem, e o Finance recusa o pagamento**. `E03.md:3048` (SU-38): provisório vencidos os 15 dias → bloqueia novas ordens; Finance recusa pagamento antecipado a provisório.
- **Conferência:** MANUAL linha 892 lista as etapas do funil do Bitrix; linha 897 tem a nota 0–100 e o provisório; não tem a trava nem o resultado "Risco de Fraude".
- **Texto pronto para colar (§4.6):**
  > **Homologação trava a compra (plano SU-14/SU-38):** o checklist (Receita, processos no Escavador, consulta financeira, Street View, avaliações do Google, Reclame Aqui, visita presencial) termina em **Validado** ou **Risco de Fraude**. Fornecedor não homologado não recebe cotação nem ordem, e o Financeiro não paga. O provisório (RN-22) que passar dos 15 dias sem homologar fica bloqueado para novas ordens e nunca recebe pagamento antecipado.

#### C5-E1-08 — LACUNA — Cadastro do fornecedor, envio da cotação e escolha do vencedor
- **Onde entra:** Parte 4 §4.6; Parte 3, P21; Parte 2 (dono do dado de fornecedor).
- **O que o documento diz:** `E03.md:1309-1310` (SU-15): cadastro com **canal padrão** (WhatsApp / e-mail / ambos), **tipo** (importadora XBZ, importadora SPOT, gravadora, fabricante, distribuidor), frete padrão só **CIF ou FOB com destino sempre num endereço da Promo** (matriz, Artstilo, Polo Gravações, Barilog, depósito Cambuci) — o cadastro recusa entrega direta ao cliente (D19). `E03.md:1386` (SU-16): importadora identificada pelo tipo, não por número fixo. `E03.md:853-854` (SU-09): **cotação sem canal não sai**; resposta do fornecedor registrada na cotação; áudio transcrito pelo Fator X. `E03.md:930` (SU-10): escolha do vencedor com **critério obrigatório gravado** (mais barato, mais rápido, frete, outro + justificativa). `E03.md:1158` (SU-13): desconto negociado com o vendedor registrado com valor e motivo (antes só print).
- **Conferência:** nenhum desses pontos está no manual (§4.6 tem "menor preço no topo" e os destinos aparecem só como gravadoras).
- **Texto pronto para colar (§4.6):**
  > **Cadastro e cotação (plano SU-09/10/13/15):** todo fornecedor tem tipo (importadora, gravadora, fabricante, distribuidor), canal padrão (WhatsApp, e-mail ou os dois) e frete CIF ou FOB **sempre com destino num endereço da Promo** (matriz, Artstilo, Polo Gravações, Barilog ou depósito do Cambuci) — não existe entrega direta ao cliente. Cotação sem canal não sai. A escolha do vencedor exige critério registrado (mais barato, mais rápido, frete ou outro, com justificativa). Desconto negociado pelo vendedor fica registrado com valor e motivo.

#### C5-E1-09 — LACUNA — O que é obrigatório antes de mandar produzir no fornecedor
- **Onde entra:** Parte 3, P22 e P24; Parte 4 §4.6.
- **O que o documento diz:** `E03.md:1841` (SU-22): **arquivo final da O.S. obrigatório antes de enviar ordem de gravação ou de fabricado** (no Bitrix a compra saía sem arte). `E03.md:2069-2070` (SU-25): fabricado tem 3 aprovações antes da produção em série — **amostra de tecido, prova de gravação e peça piloto** (esta só se o cliente pediu, RN-12); reprovação volta ao fornecedor com motivo. `E03.md:1993` (SU-24): ficha técnica por tipo de produto (boné primeiro: modelo, tecidos, aba, fecho, suador, tela, entretela, acessórios, gravação frente/laterais; depois camisetas, botinas, mouse pad).
- **Conferência:** MANUAL só cita o status "[A CONSTRUIR] SU-22" (linha 3800) e "peça piloto, ficha técnica, prova de gravação" na tabela de telas (linha 2012); a regra não está na jornada.
- **Texto pronto para colar (P24):**
  > **Antes de produzir no fornecedor (plano SU-22/24/25):** ordem de gravação ou de fabricado só sai com o **arquivo final da O.S.** anexado. No fabricado, a produção em série só começa depois de aprovadas a **amostra de tecido** e a **prova de gravação** (e a peça piloto, quando o cliente pediu); reprovação volta ao fornecedor com motivo. Cada tipo de produto fabricado tem a sua ficha técnica (boné primeiro).

#### C5-E1-10 — LACUNA — Cancelar ou reenviar pedido na importadora; item que some depois da compra
- **Onde entra:** Parte 3, P22 e P24; §3.9 (Variações).
- **O que o documento diz:** `E03.md:1765` (SU-21): cancelamento na importadora só muda de status **depois da confirmação dela**; cancelar após o aceite exige motivo e avisa Finance e Champions; **depois que a importadora expediu não há cancelamento** — vira recusa de recebimento ou devolução com custo. `E03.md:1462` (SU-17): após erro de rede, **consultar o pedido na importadora antes de reenviar** (reenvio às cegas cria pedido duplicado). `E03.md:3123` (SU-39) e `E01.md:4001` (CH-78): produto indisponível depois da ordem (backorder, descontinuado) → Supply avisa com alternativas e prazo; **o vendedor decide** (trocar produto/cor, esperar, cancelar o item); a ordem fica "aguardando decisão".
- **Conferência:** MANUAL P21 e §4.6 tratam indisponível só na cotação; nada sobre cancelamento na importadora ou reenvio.
- **Texto pronto para colar (§3.9, nova linha):**
  > | **Produto em falta depois da compra** | O Supply avisa o vendedor com alternativas e prazo; o vendedor decide com o cliente (trocar produto ou cor, esperar ou cancelar o item) e a ordem fica parada até a decisão. Cancelamento na importadora só vale depois que ela confirma; se ela já expediu, vira recusa no recebimento ou devolução, com custo no pedido. Pedido que deu erro de envio é consultado na importadora antes de mandar de novo (plano SU-17/21/39, CH-78). |

#### C5-E1-11 — LACUNA — Nota do fornecedor por ocorrências e produto sinalizado no catálogo
- **Onde entra:** Parte 3, P29; Parte 4 §4.6; dossiê do Gifts.
- **O que o documento diz:** `E03.md:4164` (RT-29): nota do fornecedor pelas OCF (taxa de reprovação, tempo de resposta, reincidência por SKU, cumprimento de data) na homologação; `E04.md:3280` (GI-33): **3 OCF do mesmo SKU em 90 dias marcam o produto no catálogo** ("fornecedor com reincidência") para comprador e vendedor. `E03.md:3347` (SU-42): OCF comunicada ao fornecedor **em menos de 4 h úteis**, com modelo, fotos e conversa anexada.
- **Conferência:** MANUAL P29 tem "toda OCF alimenta a nota do fornecedor"; "reincid", "3 OCF" e "4 h" da OCF não aparecem.
- **Texto pronto para colar (P29, no fim de "Reprovou"):**
  > A OCF é comunicada ao fornecedor em até **4 h úteis** (modelo, fotos e conversa anexada). A nota do fornecedor considera taxa de reprovação, tempo de resposta, reincidência por produto e cumprimento de prazo; **3 OCF do mesmo produto em 90 dias** marcam o produto no catálogo do Gifts como "fornecedor com reincidência" (plano RT-29, GI-33, SU-42).

#### C5-E1-12 — LACUNA — Pedido de mudança depois do despacho e trava do orçamento
- **Onde entra:** Parte 3, P14/P17/P18; §3.9; Parte 4 Comercial e Compras.
- **O que o documento diz:** `E01.md:591` (CH-07) e `E04.md:1110` (GI-10): o orçamento **trava** no Gifts quando o pedido é formalizado; revisão posterior vira **pedido de mudança** com o mesmo número e versão v2 — nunca pedido novo. `E01.md:948-949` (CH-14): item despachado **não é editável**; "solicitar alteração" vai ao **Coordenador de Compras** (papel, não pessoa); mudança aprovada sai com o que mudou (quantidade, cor, prazo, endereço), a versão do pedido e o aprovador, para Design, Supply, Finance, Loggi e Estoki. `E03.md:700-701` (SU-07): no Supply vira recotação, ordem complementar ou redução com custo de cancelamento parcial.
- **Conferência:** "pedido de mudança", "trava" do orçamento e "item despachado" não aparecem no manual nem nos dossiês.
- **Texto pronto para colar (§3.9, nova linha):**
  > | **Cliente quer mudar depois da formalização** | O orçamento fica travado no Gifts. Item já enviado a Compras/Artes não se edita: o vendedor abre um **pedido de mudança**, que o **Coordenador de Compras** aprova ou recusa. Aprovado, o pedido ganha nova versão (mesmo número) e todos os sistemas recebem o que mudou; o Supply recota, faz ordem complementar ou reduz, com o custo registrado (plano CH-07/CH-14, SU-07, GI-10). |

#### C5-E1-13 — DIVERGÊNCIA HISTÓRICA — Quem autoriza cancelar depois da compra
- **Onde entra:** §3.9 (linha "Cancelamento pelo cliente (RN-11)"); Parte 10 (DD nova ou nota na DD de cancelamento).
- **O que o documento diz:** `E01.md:3512` (CH-68, texto da validação F-10, anterior às RN): vendedor cancela até a formalização; **Coordenador de Compras** depois da compra; **diretoria** depois da produção; custos incorridos cobrados do cliente. Já `E01.md:949` (adendo de CH-14, RN-11) e `E02.md:3105` (FI-57): depois de `compra.criada` o botão "cancelar" some para vendedor e cliente e o caso vira **exceção do coordenador comercial**; não há devolução automática do sinal — a exceção vira **nota de crédito**.
- **Conferência:** MANUAL §3.9 diz só "Depois que o material foi comprado: não pode cancelar"; não diz quem trata a exceção nem o que acontece com o sinal.
- **Texto pronto para colar (§3.9, completar a linha):**
  > Depois da compra o botão "cancelar" some para vendedor e cliente. Caso excepcional só com o **coordenador comercial**, e o sinal não volta automaticamente: vira nota de crédito do cliente (plano FI-57, adendo de CH-14). O plano antigo CH-68 dava essa decisão a Compras e à diretoria; vale a RN-11.

#### C5-E1-14 — LACUNA — Travas antes de formalizar e de despachar o pedido
- **Onde entra:** Parte 3, P15, P17 e P18.
- **O que o documento diz:** `E01.md:541,544` (CH-06): **pedido sem CNPJ ou endereço não formaliza**; endereço de entrega diferente é obrigatório quando marcado; dados vêm do Singu, nada é redigitado. `E01.md:4196` (CH-82) e `E04.md:2873` (GI-28): orçamento vencido **bloqueia a formalização**. `E04.md:3019` (GI-30): sem modo fiscal o orçamento não vai à formalização. `E01.md:440,492` (CH-04/CH-05): item só vai a Compras/Artes com a data da formalização preenchida e a **resposta do cliente arquivada no pedido**. `E01.md:640` (CH-08): item sem grupo de produção não é despachado e aparece como pendência.
- **Conferência:** MANUAL P15 lista os dados, P17 descreve a formalização; as travas (o que impede seguir) não estão escritas.
- **Texto pronto para colar (P17, no fim):**
  > **O pedido não formaliza** sem CNPJ, endereço de faturamento e de entrega (o de entrega diferente é obrigatório quando marcado), modo fiscal escolhido e orçamento dentro da validade. **O item não segue** para Compras e Artes sem a formalização registrada, com a resposta do cliente arquivada no pedido, e sem grupo de produção (fica como pendência) (plano CH-04/05/06/08/82, GI-28/30).

#### C5-E1-15 — LACUNA — Grupo de produção na transição e "uma solicitação por item"
- **Onde entra:** Parte 3, P18 e P21; Parte 10 (nova decisão pendente: data de corte).
- **O que o documento diz:** `E01.md:641` (CH-08), `E03.md:318` (SU-02), `E04.md:224-225` (GI-01): produto/item sem grupo entra como **"Pronta Entrega Liso" não confirmado**, com aviso ao comprador e relatório de pendentes; catálogos importados (XBZ, SPOT, Asia, Só Marcas) recebem esse padrão; o bloqueio só vale **depois de uma data de corte que o dono define**. `E03.md:242` (SU-01) e `E01.md:691` (CH-09): **um item do pedido gera uma única solicitação no Supply** (hoje Champions e Design mandam o mesmo item duas vezes); liso compra na hora, mesmo com gravação externa (a gravação é uma solicitação "filha" que espera a O.S.); fabricado espera a O.S. fechada. `E04.md:741` (GI-06): sobra de segurança arredondada para cima, **mínimo de 1 peça** quando há gravação.
- **Conferência:** "data de corte", "não confirmado" e "uma solicitação por item" não estão no manual; `sistemas/Promo_Gifts_V4.md:186` registra que todos os 7.994 produtos estão como "pronta entrega liso".
- **Texto pronto para colar (P18):**
  > Na implantação, produto sem grupo entra como "pronta-entrega liso **a confirmar**", com aviso ao comprador; o bloqueio de item sem grupo só começa numa **data de corte que o dono define** (decisão pendente). Cada item gera **uma só** solicitação no Supply: liso compra na hora (a gravação externa é uma solicitação filha que espera a O.S.); fabricado espera a O.S. fechada. A sobra de compra (+2%/+3%) arredonda para cima, com no mínimo 1 peça a mais quando há gravação (plano CH-08/09, SU-01/02, GI-01/06).

#### C5-E1-16 — LACUNA — Envio da proposta e saúde do número de WhatsApp do vendedor
- **Onde entra:** Parte 3, P05 e P11; Parte 5 §5.10.
- **O que o documento diz:** `E01.md:1001-1002` (CH-15): **orçamento sem canal marcado não sai** (volta para revisão); se o vendedor não tem número ativo, sai pela **linha do setor Vendas**; resposta do cliente cai no vendedor dono. `E01.md:2692` (CH-52): número novo fica em **aquecimento 14 dias** (configurável) — só mensagem transacional e resposta a quem escreveu; cadência de marketing só depois; número **banido ou desconectado** → as cadências do vendedor **pausam**, as conversas abertas vão para a linha do setor, vendedor e TI são avisados; volta quando o número volta. Limite diário e saúde **por número**, não por empresa.
- **Conferência:** "warmup/aquecimento", "banido" e "linha do setor" não aparecem no manual (P05 tem só "um número por vendedor" e o chip no CNPJ).
- **Texto pronto para colar (P05, nas regras do Zapp):**
  > Número novo do vendedor passa **14 dias em aquecimento** (só mensagens de serviço e respostas); cadência de marketing só depois. Se o número cair ou for bloqueado, as cadências do vendedor param, as conversas abertas passam para a **linha do setor de Vendas** e o vendedor e a TI são avisados. Proposta sem canal marcado não é enviada; vendedor sem número ativo envia pela linha do setor (plano CH-15, CH-52).

#### C5-E1-17 — LACUNA — Ausência temporária e desligamento do vendedor
- **Onde entra:** Parte 5 §5.10 (regra geral) ou Parte 4 Comercial; P02 (RN-19); DP V3.
- **O que o documento diz:** `E01.md:3902` (CH-75): **ausência temporária** (evento do DP V3) → respostas de clientes e tarefas vão ao substituto indicado; cadências novas não são inscritas; as ativas continuam (o substituto responde); na volta tudo retorna; **não há transferência de carteira**. `E01.md:3803` (CH-74) e `E01.md:1899` (CH-33): desligamento → carteira, cadências, conversas e número de WhatsApp passam **num ato só** ao substituto definido pelo gestor; login bloqueado; **comissão pendente fica para acerto pelo Finance**. `E02.md:1107` (FI-17): vale/empréstimo em aberto vai para a **rescisão**; nada é cobrado por WhatsApp depois do desligamento. `E02.md:4770` (PA-18): bens e licenças do colaborador geram lista de devolução e **travam a rescisão** até devolver ou acordar desconto.
- **Conferência:** MANUAL P02 tem só "redistribuída pelo gestor em até 48 h (RN-19)"; "ausência" aparece só como evento DP→Hello (linha 1795).
- **Texto pronto para colar (§5.10, nova linha):**
  > | **Ausência e saída de colaborador** | **Ausência temporária** (férias, licença): clientes e tarefas vão para o substituto indicado; cadências já iniciadas continuam e nenhuma nova começa; na volta, tudo retorna — a carteira não muda. **Desligamento:** carteira, cadências, conversas e o número de WhatsApp passam juntos ao substituto escolhido pelo gestor (até 48 h, RN-19); o acesso é bloqueado; comissão pendente vai para acerto no Finance; vale e empréstimo em aberto entram na rescisão (sem cobrança por WhatsApp depois); bens e licenças em nome da pessoa precisam ser devolvidos antes de fechar a rescisão | plano CH-74/75, FI-17, PA-18 |

#### C5-E1-18 — LACUNA — Apuração da comissão, crédito do closer anterior e meta
- **Onde entra:** Parte 3, P44; Parte 10 DD-21.
- **O que o documento diz:** `E01.md:3951` (CH-77): **no dia 1** o Champions consolida por vendedor as comissões que **completaram 15 dias sem cancelamento no mês anterior** (as que ainda não completaram entram no mês seguinte), aplica os estornos totais do mês, manda ao DP V3 (folha) e ao Finance; o vendedor confere na tela. `E01.md:4101` (CH-80): o Singu diz quem recebe; o **closer anterior recebe** se a compra sair **até 30 dias depois do rodízio** e o novo closer ainda não tiver feito contato; SDR recebe uma vez; closer sem orçamento aberto prospecta, sem comissão de SDR. `E01.md:3313` (CH-64): **venda cancelada antes da consolidação sai da meta do mês**.
- **Conferência:** "30 dias depois do rodízio", "retira da meta" e o calendário de apuração não estão no manual (P44 só cita o evento `comissao.apurada`).
- **Texto pronto para colar (P44, no fim):**
  > **Apuração (plano CH-77):** todo dia 1 o Champions fecha, por vendedor, as comissões que completaram 15 dias sem cancelamento no mês anterior (as que ainda não completaram ficam para o mês seguinte), desconta os estornos do mês e manda ao DP V3 e ao Finance; o vendedor confere na tela. **Quem recebe (CH-80):** o Singu informa; se a empresa trocou de closer no rodízio e comprou em até 30 dias sem contato do novo closer, o crédito é do closer anterior. Venda cancelada antes de consolidar sai da meta do mês (CH-64).

#### C5-E1-19 — MELHORIA — Prazos e regras de cadência que faltam na régua (§5.11)
- **Onde entra:** Parte 5 §5.11; Parte 3, P07, P11, P12.
- **O que o documento diz:** `E01.md:4149` (CH-81): desconto acima de 15% trava o orçamento em "aguardando coordenador comercial", com **prazo de 2 h úteis**, registro de quem liberou e motivo (também `E04.md:2947`, GI-29). `E01.md:4196` (CH-82): a cadência **avisa o vendedor no 5º dia** da validade e para no vencimento. `E01.md:2640` (CH-51): negócio ganho ou perdido sai da cadência (nenhum toque depois). `E01.md:2797` (CH-54): resposta automática de férias do cliente **pausa até a data de volta** e retoma. `E01.md:3005` (CH-58): descadastro por canal (e-mail, WhatsApp, SMS) e assunto (prospecção, orçamento, pós-venda), com motivo visível.
- **Conferência:** §5.11 não tem o prazo do desconto nem o aviso do 5º dia; as regras de cadência não aparecem no manual.
- **Texto pronto para colar (§5.11, novas linhas):**
  > | Liberação de desconto acima de 15% pelo coordenador comercial | 2 h úteis | plano CH-81 |
  > | Aviso de proposta perto de vencer | 5º dia dos 7 de validade; no vencimento a cadência para | plano CH-82 |
  >
  > E, em §5.10 ou P12: **Cadência:** para sozinha quando o negócio é ganho ou perdido; pausa com resposta automática de férias e retoma na data de volta; respeita o descadastro do cliente por canal e por assunto (plano CH-51/54/58).

#### C5-E1-20 — LACUNA — Contas a receber: parcela, acordo, pagamento a maior e crédito do cliente
- **Onde entra:** Parte 3, P40, P43; Parte 4 §4.13.
- **O que o documento diz:** `E02.md:1411` (FI-23): **uma conta a receber por parcela**, cada uma com seu boleto e status (no Bitrix era um cartão só). `E02.md:2810` (FI-51): **acordo de parcelamento suspende a inadimplência**; inadimplência não mexe em comissão. `E02.md:2960` (FI-54): pagamento em duplicidade ou a maior → **crédito na conta corrente do cliente** (padrão, abatido no próximo boleto) ou estorno com aprovação do Financeiro; aviso ao cliente e ao vendedor. `E02.md:3153` (FI-58): nota de crédito da ocorrência pós-entrega abate boleto aberto ou vira crédito. `E02.md:3008` (FI-55): devolução pela transportadora → NF de retorno, NF de venda cancelada ou reemitida conforme o modo, custo da reentrega contra quem errou, **cobrado ou absorvido por decisão do Financeiro**.
- **Conferência:** "conta corrente", "acordo … suspende", "por parcela" não aparecem no manual nem nos dossiês.
- **Texto pronto para colar (§4.13, "Regras do dono — faturamento"):**
  > Cada parcela é um título com o seu boleto. Acordo de parcelamento suspende a inadimplência enquanto for cumprido. Cliente que pagou em dobro ou a mais fica com **crédito** para o próximo boleto (padrão) ou recebe estorno aprovado pelo Financeiro; o vendedor é avisado. Nota de crédito de ocorrência abate boleto em aberto ou vira crédito. Na devolução pela transportadora, o custo da reentrega vai para quem errou (RN-14) e o Financeiro decide se cobra ou absorve (plano FI-23/51/54/55/58).

#### C5-E1-21 — MELHORIA — Aviso da janela de cancelamento da NF
- **Onde entra:** Parte 3, P36.
- **O que o documento diz:** `E02.md:2171` (FI-38): janela de 24 h com **alerta às 20 h após a emissão** ("restam 4 h para cancelar sem multa") ao Financeiro **e ao vendedor do pedido** (no Bitrix ia só a um usuário).
- **Conferência:** P36 diz só "janela de cancelamento de 24 h".
- **Texto pronto para colar (P36):** "… janela de cancelamento de 24 h: 20 h depois da emissão, o Financeiro e o vendedor do pedido recebem o aviso de que restam 4 h para cancelar sem multa (plano FI-38)."

#### C5-E1-22 — LACUNA — Crédito: as três consultas obrigatórias e o escalonamento do prazo
- **Onde entra:** Parte 3, P16; Parte 4 §4.13.
- **O que o documento diz:** `E02.md:443` (FI-04): **regra de ouro — aprovar o crédito só com as três consultas registradas**: Receita (CNPJá), **Escavador** (processos: quantidade, link e os 3 primeiros com tribunal, partes, assunto e valor — automático) e consulta financeira (Serasa, D33); no Bitrix aprovar era só arrastar o cartão. `E02.md:494` (FI-05): o sistema sugere a decisão e o motivo, o analista confirma; prazo de 2 h úteis estourado → alerta ao Financeiro e ao vendedor e **passa ao substituto**; a compra do material de cliente novo só é liberada com o **sinal pago**.
- **Conferência:** MANUAL P16 diz "Serasa + cadastro"; o Escavador só aparece no kanban do Bitrix (linha 970) e na lista de integrações.
- **Texto pronto para colar (P16):**
  > O crédito só pode ser aprovado com **três consultas registradas**: Receita, processos judiciais (Escavador, automático) e Serasa. O sistema sugere a decisão com o motivo e o analista confirma. Passou de 2 h úteis, avisa o Financeiro e o vendedor e vai para o substituto (plano FI-04/FI-05).

#### C5-E1-23 — LACUNA — Quem pode perguntar à Lia (bot financeiro)
- **Onde entra:** Parte 6 (Fator X / Finance) ou Parte 4 §4.13; Parte 7 (integração Fator X ↔ Finance).
- **O que o documento diz:** `E02.md:2761-2762` (FI-50): a Lia (Fator X) consulta o Finance por consultas só de leitura (recebimentos do dia, atrasados por cliente, status de pagamento a fornecedor, saldo a pagar do dia, por empresa); **só responde a telefone de colaborador ativo no DP V3 com papel Financeiro ou Diretoria**; outro número recebe recusa fixa; cada resposta é registrada (quem, o quê, quando).
- **Conferência:** MANUAL cita a Lia só como "Bot Lia → Fator X" (linhas 3511, 4494).
- **Texto pronto para colar:** "**Lia (bot financeiro, Fator X, plano-D13):** responde no Zapp e dentro do Finance perguntas só de leitura (recebimentos do dia, atrasados por cliente, situação de um pagamento, a pagar no dia). Só atende telefone de colaborador **ativo** no DP V3 com papel Financeiro ou Diretoria; qualquer outro recebe recusa. Toda resposta fica registrada (plano FI-50)."

#### C5-E1-24 — LACUNA — Regras do módulo Patrimônio (RN-32) que o manual não detalha
- **Onde entra:** Parte 4 §4.14 ("Controladoria, auditoria e patrimônio"); Parte 10 (D43–D48 pendentes).
- **O que o documento diz (E02, itens PA do plano 19):** `E02.md:3978` (PA-02) taxas padrão: máquinas 10%, móveis 10%, computadores 20%, veículos 20%, instalações 10%, software 20% ao ano (contador confirma, D43); `:4079` (PA-04) o bem **nasce da conta a pagar** marcada "é bem" e é ativado por quem recebe; `:4177` (PA-06) **termo de responsabilidade obrigatório** para notebook, celular, chip e ferramenta; `:4275` (PA-08) baixa com motivo e alçada; `:4620` (PA-15) máquina parada no Fast tira capacidade e recalcula prazo; `:4672` (PA-16) garantia/seguro com alerta 30 dias; `:4770` (PA-18) devolução no desligamento trava a rescisão; `:4870` (PA-20) requisição de suprimento com aprovação do gestor da área acima de um valor; `:4920` (PA-21) estoque abaixo do mínimo gera pedido automático ao Supply; `:5020` (PA-23) assinaturas com alerta 30/7 dias e liberação de licenças no desligamento.
- **Conferência:** "deprecia", "termo de responsabilidade", "assinaturas" com regra não aparecem no manual (só a frase da RN-32).
- **Texto pronto para colar (§4.14):**
  > **Patrimônio no Finance (RN-32, plano 19):** todo bem nasce da conta a pagar marcada como "bem" e é ativado por quem recebe (local e responsável); bens pessoais (notebook, celular, chip, ferramenta) só são entregues com **termo de responsabilidade** aceito; depreciação mensal pelas taxas padrão (máquinas, móveis e instalações 10% ao ano; computadores, veículos e software 20%) até o contador confirmar (D43); baixa com motivo e alçada; garantia, seguro e assinaturas avisam 30 dias antes (assinaturas também 7 dias); suprimento abaixo do mínimo pede reposição ao Supply sozinho; requisição acima do valor da área precisa do gestor; máquina parada avisa o Fast, que recalcula a fila; no desligamento, bens e licenças precisam voltar antes da rescisão. **[A CONSTRUIR]**

#### C5-E1-25 — DIVERGÊNCIA HISTÓRICA — Valores comerciais antigos guardados no n8n
- **Onde entra:** Parte 3, P07 e §3.10; Parte 8-B (n8n); Parte 10 (pergunta junto da Q24).
- **O que o documento diz:** `E04.md:2174` (GI-21): variáveis do n8n `PRAZO_PADRAO_DIAS = 15`, `VALOR_MINIMO_PEDIDO = 100`, `MARKUP_PADRAO = 2,5`, `FRETE_MINIMO_GRATIS = 299` — conferir se são regra de orçamento antes de apagar (N8-21).
- **Conferência:** o manual tem só o prazo 15 dias (Q24, linha 721). O frete grátis a partir de R$ 299 contradiz a política de frete de 05/11/2026 (grátis só a partir de R$ 10.000, P07); o markup 2,5 não bate com "margem mínima 2× o custo" e "gravação × 2,15" (P07); pedido mínimo de R$ 100 não aparece.
- **Texto pronto para colar (P07, nota):** "O n8n ainda guarda valores antigos (pedido mínimo R$ 100, markup 2,5, frete grátis acima de R$ 299, prazo 15 dias). Eles **não** valem como regra: o frete segue a política de 05/11/2026 e a margem, a regra de P07. Antes de apagar as variáveis (plano N8-21/GI-21), o dono confirma se existe pedido mínimo."

#### C5-E1-26 — MELHORIA — Alarme das integrações paradas
- **Onde entra:** Parte 7 (Matriz de integrações), introdução ou regras gerais; Parte 9.
- **O que o documento diz:** `E01.md:3654` (CH-71): painel de saúde lê a fila de integração de todos os apps (pendentes, com erro, idade); **alerta à TI pelo Zapp se houver mensagem com erro por mais de 30 min**; botão para reprocessar. `E01.md:797` (CH-11): erro de integração visível numa tela de administração.
- **Conferência:** o manual registra cópias paradas "sem alarme" (ex.: XBZ desde 04/12, §4.6), mas não diz qual é o alarme previsto.
- **Texto pronto para colar (Parte 7, regras):** "Toda integração tem fila com reenvio. O Champions mostra um painel de saúde de todas as filas; mensagem com erro por mais de **30 minutos** gera alerta à TI pelo Zapp, e a TI reprocessa pelo painel (plano CH-71)."

#### Observações sem mudança no manual
- **Textos originais superados dentro dos planos** (o manual já segue a regra nova — só registrar para ninguém reabrir): prazo do boleto "21 ou 28 dias" (`E02.md:1309`, FI-21) × 14 dias (RN-10); inadimplência "N = 30 dias" (`E02.md:2810`) × 15 dias (RN-09); prazo do crédito "4 h" (`E02.md:494`) × 2 h (RN-16); comissão "pró-rata por parcela" (`E01.md:1352`) × D10.
- **Defeito dos próprios planos E:** os itens que vêm da auditoria das SPAs do Bitrix (CH-89, CH-90, FI-62, FI-63, FI-64, FI-72, SU-44 a SU-50, GI-34) saíram **cortados** pelo gerador (o texto quebra no "\|" do nome da SPA, ex.: `E03.md:3494-3499`). O conteúdo real está no plano 24 (`claude-planos-24-Auditoria_Bitrix_SPA_a_SPA.md`), que é de outra fatia. As regras de absorção que sobraram (FI-65 a FI-71, FI-73, GI-35) não mudam o manual: SPAs vazias viram relatório/tabela no Finance ou no Gifts.
- **Estado de execução:** o índice (`claude-planos-execucao-00-INDICE.md`) marca os 17 planos como "não iniciado" em 26/11; não há registro de progresso para comparar com a Parte 9.


### Parte H2 — H2 — Cobertura dos planos de execução E05 a E09 (Design, Loggi, Lalamove, Estoki, Fast)


#### C5-E2-01 · LACUNA · Cancelamento e alteração do pedido: o que cada setor faz
- **Onde entra:** Parte 3, §3.9 Variações da jornada (duas linhas novas), perto da linha "Cancelamento pelo cliente (RN-11)"; Parte 4.5, 4.7, 4.9, 4.10.
- **O que os documentos dizem:**
  - `docs/claude-planos-execucao-E05.md:2478` (DE-21): cancela a O.S. de criação ou de fechamento conforme a fase e **guarda o trabalho feito (horas, arquivos) como custo incorrido**, devolvido ao Champions.
  - `E05.md:2593` (DE-22): se a quantidade muda, a O.S. fechada reabre em "correção" com motivo automático; se a cor ou a arte muda, abre nova rodada; se o prazo muda, o SLA é recalculado.
  - `E06.md:2728` (LO-27): cancela planejamento, cotação, coleta agendada na transportadora e corrida; o **custo de cancelamento** volta ao Champions.
  - `E06.md:2829` (LO-28): se volumes, peso ou endereço mudam, o frete é recotado e o vendedor avisado; se a data-limite muda, as faixas de prazo são recalculadas.
  - `E07.md:1226` (LA-11): a corrida só é dada como cancelada depois que a Lalamove confirma; a **taxa de cancelamento** volta ao Loggi.
  - `E08.md:1760` (ES-21): a expedição é bloqueada; o material já recebido vai para "devolver ao fornecedor" ou para estoque livre, **por decisão do comprador**.
  - `E09.md:1264` e `E09.md:1352` (FA-12, FA-13): a ordem de gravação não iniciada é cancelada; a que está em andamento para e registra o material consumido como custo incorrido. Se a quantidade muda, a tiragem é recalculada; se já gravou mais que o novo total, registra a **sobra**.
- **Atenção:** pela RN-11, o cliente não cancela depois da compra ao fornecedor. Esses casos valem quando a Promo cancela por exceção (decisão interna) ou quando a mudança vem antes da compra. O manual hoje só cita os eventos `pedido.cancelado`/`pedido.alterado` na matriz (Parte 7, linhas 3780 e 4191), sem a regra.
- **Texto pronto para colar (3.9):**
  > | **Pedido cancelado depois de formalizado** (antes da compra pelo cliente — RN-11 — ou por exceção decidida pela Promo) | Cada setor para o que estava fazendo e devolve ao Champions o **custo já gasto**. **Artes:** cancela a O.S. de criação ou de fechamento e registra as horas e os arquivos já feitos. **Logística:** cancela o planejamento, a cotação e a coleta agendada; a corrida Lalamove só conta como cancelada depois da confirmação da Lalamove; a taxa de cancelamento é lançada no pedido. **Estoque:** bloqueia a expedição; o material já recebido volta ao fornecedor ou fica em estoque livre, conforme decidir o Comprador. **Gravação:** cancela a ordem que não começou; a que está em andamento para e registra o material consumido. |
  > | **Pedido alterado depois de formalizado** | **Quantidade:** a O.S. fechada volta para "correção" com o motivo; a gravação recalcula a tiragem e registra a sobra se já gravou a mais; o frete é recotado. **Cor ou arte:** abre nova rodada no Design. **Prazo:** os prazos (SLA) e as faixas de entrega são recalculados. **Endereço, volumes ou peso:** o frete é recotado e o vendedor avisado. |

#### C5-E2-02 · LACUNA · Validar transportadora e motorista antes da 1ª contratação
- **Onde entra:** Parte 3, P26 e P35; Parte 4.7 ("Regras e processos do dono"); Parte 6, fichas do Loggi e do Lalamove; Parte 5.4 (Coordenador de Logística).
- **O que os documentos dizem:**
  - `E06.md:1767` (LO-17): a validação (homologação) da transportadora é **obrigatória antes da 1ª contratação**: Receita (CNPJá), Escavador, consulta financeira (contrato único do Finance, plano-D33), Street View, comentários do Google, Reclame Aqui e visita de motoboy → "Validada" ou "Risco de fraude". O critério de pronto é "checklist + trava na contratação".
  - `E07.md:625` (LA-05): o motorista terceirizado é validado **uma vez, antes da 1ª corrida**: documentos → videochamada → restrições jurídicas → restrições financeiras → placa → aprovado ou reprovado. O Loggi consome o resultado (LO-18).
- **No manual hoje:** 4.7 cita a "homologação de transportadora por nota" (V5-24), "motorista com menos de 70 corridas exige aprovação da Gestão" e a SPA 1810 "Validação de transportadora/motorista, nunca exigida". Não há checklist nem trava (`grep` "Reclame Aqui", "videochamada", "risco de fraude" no manual = 0 ou só no kanban de Compras).
- **Texto pronto para colar (4.7, Regras e processos do dono):**
  > **Validação antes da 1ª contratação (plano de 26/11, LO-17 e LA-05):** nenhuma transportadora é contratada e nenhum motorista terceirizado faz corrida sem validação prévia, feita uma vez. **Transportadora:** CNPJ na Receita, Escavador, consulta financeira (Serasa, contrato do Finance), Street View do endereço, comentários do Google, Reclame Aqui e visita de motoboy → "Validada" ou "Risco de fraude". **Motorista:** documentos, videochamada, restrições jurídicas e financeiras e placa → aprovado ou reprovado. O Loggi não deixa contratar quem não está validado. A nota de desempenho (pontualidade, conservação, preço, cobertura, rastreio) vem depois, com o uso. HOJE: **[A CONSTRUIR]**.

#### C5-E2-03 · LACUNA · RN-35 e rastreabilidade: regras do dono que ficaram fora
- **Onde entra:** Parte 3, bloco "Rastreabilidade e custódia" da Fase 5 (linha 652); Parte 4.9; Parte 5.10 (linha "Material bipado e com dono"); Parte 5.11 (prazo da OCI).
- **O que os documentos dizem:** a própria RN-35 (README §7.3) traz "contagem cega diária por setor" e "terminal compartilhado exige crachá por sessão". Os planos detalham:
  - `E08.md:4232` (RT-32): contagem cega diária com **10 volumes sorteados por setor**, contagem semanal por endereço e inventário mensal geral; divergência abre OCI.
  - `E08.md:4308` (RT-33): a OCI tem **prazo de 24 h**, lista de quem tocou e fotos; a baixa (alçada plano-D55) lança o custo no pedido (Finance), pede reposição (Champions) e registra no DP V3.
  - `E08.md:4156` (RT-31): o bip não termina sem foto **tirada na hora** (marca d'água e impressão digital do arquivo); o volume "em trânsito" sem aceite gera alerta em 15 min e pendência em 1 h.
  - `E08.md:4459` (RT-35): coletor compartilhado com **crachá a cada sessão**, bloqueio após 5 min parado e foto só pela câmera (sem galeria).
  - `E08.md:4007` (RT-25): a reprovação na triagem divide o volume, imprime **etiqueta vermelha** e guarda o volume no endereço de quarentena.
  - `E08.md:2948` (RT-02): reimpressão de etiqueta só com motivo; etiqueta mãe e filha.
  - `E08.md:3780` e `3855` (RT-13, RT-14): o alerta de volume parado vai ao Champions e ao WhatsApp (Zapp) do responsável do setor. Meta do painel "onde está": **qualquer pessoa acha um pedido em 10 segundos**.
- **No manual hoje:** `grep` "contagem cega", "crachá", "galeria", "etiqueta vermelha", "reimpress" = 0. A OCI aparece só no glossário e no bloco da Fase 5, sem prazo.
- **Texto pronto para colar (acrescentar ao bloco da Fase 5 e à linha de 5.10):**
  > **Mais regras da custódia (RN-35, detalhadas no plano de 26/11):** contagem cega todo dia em cada setor (10 volumes sorteados), contagem semanal por endereço e inventário geral todo mês; divergência abre ocorrência interna (OCI). A OCI tem 24 h para ser resolvida ("achado" ou baixa). A baixa por perda lança o custo no pedido (Finance), pede a reposição (Champions) e fica registrada no DP V3. No coletor compartilhado, cada pessoa entra com o **crachá** a cada sessão; o coletor trava após 5 min parado; a foto da passagem é tirada na hora, pela câmera, nunca da galeria. Volume reprovado na triagem ganha **etiqueta vermelha** e vai para o endereço de quarentena. Etiqueta só é reimpressa com motivo. Volume parado além do tempo do setor gera alerta no Champions e no WhatsApp do responsável do setor. Meta: qualquer pessoa acha onde está um pedido em 10 segundos. Fotos guardadas por 5 anos (proposta plano-D54).

#### C5-E2-04 · LACUNA · RN-36: trilha de auditoria, login nominal e termo de ciência
- **Onde entra:** Parte 5.10 (nova linha); Parte 4.15 (TI/Controladoria, linha 984, que hoje só diz "trilha de auditoria de cada mudança (RN-36)").
- **O que os documentos dizem:** todos os planos têm o item "Trilha de auditoria P14", com **portão do dono (migration)**: `E05.md:2681` (DE-23), `E06.md` LO-35, `E07.md` LA-12, `E08.md` ES-25 (inclui bips, fotos e custódia com o hash da foto), `E09.md` FA-16. As etapas comuns de cada plano (ex.: `E05.md:2993`, "Treinamento e termo") exigem **termo de ciência de monitoramento assinado por 100 % dos usuários do sistema antes de ligar a trilha de leitura**. A etapa E05-008 (fundação de login) exige login Google com MFA, **nenhuma conta compartilhada ativa** e teste de que o desligado não entra. A RN-36 (README §7.3) fala em registro sem apagar, guardado 5 anos, e identidade nominal (SSO + MFA + crachá).
- **No manual hoje:** `grep` "termo de ciência" = 0; "conta compartilhada" = 0; RN-36 só citada de passagem.
- **Texto pronto para colar (5.10):**
  > | **Tudo fica registrado, com nome** | Toda ação de pessoa, robô de IA ou integração, em qualquer sistema, gera um registro que não pode ser apagado nem alterado, guardado por 5 anos. Cada pessoa entra com a sua conta Google da empresa, com segundo fator (MFA); não existe conta compartilhada; no chão de fábrica, crachá a cada sessão. Antes de o sistema começar a registrar leituras, todos os usuários assinam o termo de ciência de monitoramento | RN-36, plano-D36, plano-D58 |

#### C5-E2-05 · LACUNA · Portões de bip na saída: nada sai sem todos os volumes bipados
- **Onde entra:** Parte 3, P31, P33, P34 e P37; Parte 4.10, 4.11 e 4.12 (Kanban ALVO).
- **O que os documentos dizem:**
  - `E08.md:3326` (RT-07): o pedido só é liberado com **todos os volumes finais** bipados.
  - `E06.md:3427` e `E06.md:3692` (LO-34, RT-19): a coleta **só fecha com todas as caixas bipadas na doca**, com peso real por caixa.
  - `E08.md:3628` (RT-11): o volume só sai do mapa quando é bipado na doca, com foto do carregamento.
  - `E09.md:1555` (FA-15): a gravação **só começa com o volume bipado na máquina certa**; peça piloto tem etiqueta própria (`PIL-`).
  - `E09.md:3193` (RT-17): o manuseio gera as caixas finais como novos volumes "PRONTO"; a soma tem de bater com o pedido.
- **No manual hoje:** `grep` "todas as caixas", "máquina certa", "PIL-" = 0.
- **Texto pronto para colar (fim do bloco da Fase 5):**
  > **Portões de bip:** a gravação só começa quando o volume é bipado na máquina certa; o manuseio fecha as caixas finais como volumes novos, e a soma tem de bater com o pedido; o pedido só é liberado para a expedição com todos os volumes finais bipados; a coleta só fecha quando todas as caixas foram bipadas na doca, com o peso real de cada uma; o volume só some do mapa do estoque depois do bip na doca e da foto do carregamento.

#### C5-E2-06 · LACUNA · Conserto interno: como funciona
- **Onde entra:** Parte 3, P29 (ramo "Reprovou"); Parte 4.9 (Kanban ALVO, ramo "Conserto").
- **O que o documento diz:** `E08.md:2130` (ES-26): o conserto interno é um destino da reprovação, com posto e fila por prioridade e tipos de conserto. Tem **no máximo 2 rodadas**, **teste funcional** e **nova triagem obrigatória** depois do conserto. O custo é lançado no pedido e cobrado do fornecedor conforme o plano-D60. O critério de pronto é "peça reprovada → consertada → re-triada → aprovada, com histórico".
- **No manual hoje:** o conserto aparece só como opção que o Coordenador de Compras escolhe (P29) e na cobrança D60 (`grep` "re-triagem", "2 rodadas", "teste funcional" = 0).
- **Texto pronto para colar (P29, depois de "conserto interno"):**
  > **Conserto interno:** a peça reprovada vai para a fila de conserto por prioridade. No máximo 2 tentativas, com teste de funcionamento. Depois do conserto, a peça **sempre passa de novo pela triagem**. O custo vai para o pedido; se o defeito é de fabricação e o fornecedor aceitou, é cobrado dele por abatimento (plano-D60).

#### C5-E2-07 · CONTRADIÇÃO · Quem herda o Conserto Interno do Bitrix (SPA 1744)
- **Onde entra:** Parte 8.2 De → para, linha 4491; anexo `anexos/BITRIX24-LINHA-DO-TEMPO.md:701`.
- **O que os documentos dizem:** `E08.md:2799` (ES-35, "SPA 1744 Conserto Interno") e `E08.md:2130` (ES-26, conserto interno no Estoki, plano doc 21 §3c) põem o conserto no **Estoki**. O dossiê `sistemas/Estoki_V2.md:921` também liga a 1744 à tela `/setor-conserto` do Estoki. O manual (8.2) e o anexo põem a 1744 no **Fast**, porque no Bitrix ela fica no departamento de Manuseio.
- **Recomendação:** seguir o plano (Estoki), que é onde a triagem e a nova triagem acontecem.
- **Texto pronto para colar (8.2):** trocar "Gravação (20 SPAs), Telas/Clichês 1702, Manuseio 1518, Conserto 1744 → Fast" por "Gravação (20 SPAs), Telas/Clichês 1702, Manuseio 1518 → **Fast Gravações V2**" e acrescentar "Conserto Interno 1744" à linha do **Estoki V2** (P29), com a nota "plano ES-26/ES-35; no Bitrix a SPA ficava em Manuseio".

#### C5-E2-08 · LACUNA · Máquina parada ou fila estourada: mandar o saldo para gravadora externa
- **Onde entra:** Parte 3, §3.9 (linha nova); Parte 4.10 (Regras do dono).
- **O que os documentos dizem:**
  - `E09.md:1440` (FA-14): com máquina parada ou capacidade estourada, o supervisor marca a quantidade que falta. O Supply abre uma compra filha de gravação externa, o Loggi coleta o material e o Champions avisa o novo prazo. A ordem interna fecha com o que já foi gravado.
  - `E09.md:429` (FA-03): as máquinas vêm do patrimônio do Finance. Máquina em manutenção sai da capacidade e volta quando é liberada.
  - `E09.md:699` (FA-06): perda acima de 2 % na gravação interna é refeita com material do estoque, com o custo no centro de custo da gravação; na terceirizada, o valor é abatido da ordem.
- **No manual hoje:** só na matriz de integrações (linhas 2111, 3736 e 3739), sem a regra de processo.
- **Texto pronto para colar (3.9):**
  > | **Máquina parada ou fila da gravação estourada** | O supervisor da gravação marca quantas peças faltam e manda esse saldo para uma gravadora externa: o Supply abre a compra do serviço, o Loggi faz a coleta e o Champions avisa o novo prazo ao vendedor. A ordem interna fecha com o que já foi gravado. Máquina em manutenção (cadastro do patrimônio no Finance) sai da agenda até voltar. Perda acima de 2 % na gravação interna é refeita com material do estoque, e o custo fica com a gravação. |

#### C5-E2-09 · LACUNA · Conferir quantidades a cada passagem e avisar
- **Onde entra:** Parte 3, P28, P34 e P39.
- **O que os documentos dizem:**
  - `E08.md:550` (ES-05): no recebimento, "recebido igual, a mais ou a menos que o comprado" vira status parcial ou total, com comentário e aviso automático ao Supply (divergência) e ao Champions ("recebido parcial" na linha do tempo).
  - `E08.md:1232` (ES-14): na expedição, "enviado igual, a mais ou a menos que o pedido" vira comentário, aviso ao vendedor e status parcial ou total.
  - `E06.md:2152` (LO-21): o aviso de entrega leva "parcial ou total", as quantidades e o comprovante. É ele que dispara o pós-venda, o vencimento do boleto e o alerta de NF de venda pendente há mais de 3 dias.
- **No manual hoje:** P28 fala de divergência ao fornecedor; P34 e P39 não falam de entrega parcial × total nem de aviso ao vendedor (`grep` "recebido parcial" = 0).
- **Texto pronto para colar (P28, P34 e P39):**
  > P28: "Recebeu menos ou mais que o comprado: o Estoki marca recebimento parcial ou total, avisa o Supply (que trata com o fornecedor) e mostra 'recebido parcial' na linha do tempo do pedido."
  > P34: "Separou menos ou mais que o pedido: o Estoki registra o motivo e avisa o vendedor no Champions."
  > P39: "A entrega é registrada como parcial ou total, com as quantidades entregues e o comprovante; o prazo do boleto segue a entrega total (plano-D17)."

#### C5-E2-10 · LACUNA · Devolução de venda e retorno da transportadora: destino e responsável
- **Onde entra:** Parte 3, P43 e a linha "Reentrega (RN-14)" de §3.9.
- **O que os documentos dizem:**
  - `E06.md:3325` (LO-33): recusa, ausência ou endereço errado viram "entrega devolvida", com motivo e **responsável** (vendedor digitou errado / cliente recusou / transportadora falhou). O Loggi agenda o retorno ou a reentrega, com nova cotação e o custo lançado contra quem errou; o Estoki recebe; o Finance trata a NF e o custo; o Champions avisa o vendedor.
  - `E08.md:1906` (ES-23): o retorno da transportadora é conferido (estado da embalagem e do produto) e recebe um destino: **reexpedir, estoque ou descarte**.
  - `E08.md:1834` (ES-22): a devolução de venda entra com motivo, controle de qualidade e destino: **reposição ao cliente, estoque ou devolução ao fornecedor**.
- **No manual hoje:** só "paga quem errou" (RN-14) e "logística reversa, triagem, conserto ou reposição" (P43).
- **Texto pronto para colar (3.9, linha Reentrega):**
  > ... Na volta, o Estoki confere o volume (embalagem e produto) e decide o destino: reexpedir, estoque ou descarte (retorno da transportadora); reposição ao cliente, estoque ou devolução ao fornecedor (devolução de venda). O Loggi registra quem errou (vendedor/cadastro, cliente ou transportadora), agenda o retorno ou a nova entrega com o custo lançado contra o responsável, e o Finance acerta a nota e o custo.

#### C5-E2-11 · LACUNA + DIVERGÊNCIA HISTÓRICA · Retirada pelo cliente (FOB)
- **Onde entra:** Parte 3, §3.9, linha "Retirada pelo cliente (FOB)".
- **O que o documento diz:** `E08.md:1686` (ES-20): a retirada registra **quem retirou (nome, documento, assinatura ou foto)** e vale como entrega: dispara a NF de venda no modo padrão, o vencimento do boleto e o pós-venda. O item diz também que dispara a **comissão**. Isso diverge da RN-02 (a comissão nasce na formalização e fica firme 15 dias depois, sem depender da entrega); vale a RN-02.
- **Texto pronto para colar (acrescentar à linha):**
  > Na retirada, o Estoki registra quem retirou (nome, documento e assinatura ou foto). A retirada vale como **entrega**: abre o pós-venda e, no modo "remessa + venda após a entrega", dispara a NF de venda e conta o prazo do boleto. A comissão não depende da retirada (RN-02).

#### C5-E2-12 · CONTRADIÇÃO · Quem autoriza a expedição parcial
- **Onde entra:** Parte 3, P34 e §3.9 ("Pedido incompleto na hora de despachar"); Parte 4.12; Parte 10.3 (se o dono precisar decidir).
- **O que os documentos dizem:** `E08.md:1156` (ES-13): pedido completo antes de liberar; **expedição parcial só com autorização vinda do Champions/vendedor**. O manual (linhas 663, 711 e 961, fonte V5-16) diz que a **Gestão Administrativa decide** entre mandar parcial ou esperar. O plano-D17 (dono, 26/11) só diz que o faturamento parcial exige a marcação "faturar parcial" no pedido, sem dizer quem marca.
- **Recomendação:** juntar os dois. O vendedor pede no Champions (marca "faturar parcial", porque fala com o cliente) e a Gestão Administrativa aprova.
- **Texto pronto para colar (3.9):**
  > | **Pedido incompleto na hora de despachar** | O vendedor combina com o cliente e pede o envio parcial no Champions (marcação "faturar parcial", plano-D17); a Gestão Administrativa aprova ou manda esperar. Enquanto espera, o material fica na prateleira de pendências. **A confirmar com o dono** (o plano ES-13 dá a autorização ao vendedor; a regra de 2024, V5-16, à Gestão Administrativa). |

#### C5-E2-13 · MELHORIA + DIVERGÊNCIA HISTÓRICA · Rodadas do layout e prazo do Design
- **Onde entra:** Parte 4.4 (Kanban ALVO e prazo); Parte 5.3 (Coordenador de Criação).
- **O que o documento diz:** `E05.md:1424` (DE-12): toda correção entra pelo Champions como nova rodada, com o pedido do cliente anexado; **cada rodada reinicia o prazo do layout**; o contador de rodadas alimenta um **relatório de retrabalho por vendedor e por cliente**. `E05.md:1514` (DE-13): o prazo de 8 h úteis da RN-16 convive no mesmo item com um prazo "decidido por padrão" por prioridade (alta 4 h, normal 24 h, baixa 48 h). Isso é **divergência histórica**: vale a RN-16 (8 h, alertas em 4 h e 8 h), que o manual já usa.
- **Texto pronto para colar (4.4, depois de "Prazo: 8 h úteis"):**
  > Cada rodada de correção reinicia o prazo de 8 h úteis. O número de rodadas não limita nada (RN-23), mas vira indicador: relatório de retrabalho por vendedor e por cliente.

#### C5-E2-14 · MELHORIA · Trabalho distribuído por cargo, nunca por nome
- **Onde entra:** Parte 5.10 (linha nova).
- **O que os documentos dizem:** `E05.md:1103` (DE-09): no Bitrix os robôs tinham Heloisa Santos e Matheus Santos fixos, e a checagem era pelo nome do departamento ("furo médio"); a distribuição passa a ser **por papel, não por pessoa**. `E06.md:509` (LO-04): o mesmo na Logística, onde Andressa Galvão estava fixa nos robôs.
- **Texto pronto para colar (5.10):**
  > | **Tarefa vai para o cargo, não para o nome** | No Bitrix, robôs mandavam o trabalho para pessoas fixas (Artes e Logística). Nos sistemas novos, a fila e os avisos seguem o cargo registrado no DP V3; quem entra ou sai do cargo passa a receber ou deixa de receber automaticamente | plano de 26/11 (DE-09, LO-04) |

#### C5-E2-15 · MELHORIA · Escolha do frete: ranking, critério registrado e valor da carga
- **Onde entra:** Parte 3, P35 (e P26 na entrada).
- **O que os documentos dizem:** `E06.md:983` (LO-09): a tela de escolha mostra o 1º, o 2º e o 3º **melhor valor** e **melhor prazo**; cotação sem preço ou sem prazo fica fora do ranking; a escolha grava o **critério, que é obrigatório**. `E06.md:420` (LO-03): o valor da carga é o valor do pedido quando sai com NF de venda e o valor de cotação na simples remessa. `E06.md:686` (LO-06): "tem API" é um campo do cadastro da transportadora, com canal padrão, destinos atendidos e prazo médio.
- **Texto pronto para colar (P35):**
  > A escolha mostra os 3 melhores por valor e os 3 melhores por prazo; cotação sem preço ou sem prazo não entra. Quem escolhe registra o motivo (preço, prazo ou desempenho). O valor da carga declarado à transportadora é o valor do pedido (quando vai com NF de venda) ou o valor de cotação (na simples remessa).

#### C5-E2-16 · MELHORIA · Como cada sistema entra em uso (critério de implantação)
- **Onde entra:** Parte 9.4 (Plano em ondas, "Princípio").
- **O que os documentos dizem:** as etapas comuns de todos os planos (ex.: `E05.md:2981`, `2993`, `3004`, `3016`) mandam o seguinte. O fluxo antigo (Bitrix, n8n ou painel) só é desligado depois que o substituto foi **verificado em produção**, com o dono avisado e a volta descrita. Cada tela nova ganha um **roteiro de 1 página** entregue ao responsável do setor. Os 7 primeiros dias têm acompanhamento de erros, alertas de prazo e uso de IA. Os indicadores do sistema são ligados com dado real.
- **Texto pronto para colar (9.4, depois do Princípio):**
  > Cada sistema só entra em uso no setor com: (1) roteiro de 1 página por tela nova, entregue ao responsável do setor; (2) termo de ciência assinado por todos os usuários (RN-36); (3) 7 dias de acompanhamento de erros, alertas de prazo e uso de IA; (4) indicadores ligados com dado real. O fluxo antigo só é desligado depois disso, com o dono avisado e a forma de voltar atrás escrita.

#### Já cobertos ou não registrados (conferidos)
- Destino da O.S. (DE-19/DE-01) × PND-10: já é a DD-11. Cadastro de transportadoras no Loggi (LO-06, LO-36) × DD-03: já é a DD-36, que avisa que o plano do Loggi está desatualizado.
- Já no manual: fila Programado/Urgente/Diário; aprovação de Compras por evento do Supply (DE-17); O.S. de criação encerrada quando o orçamento é aprovado ou perdido (DE-14); item a item do mockup (DE-15); +2 %/+3 % (DD-34); cotação Lalamove de 5 min; manuseio no Fast (plano-D32); presente do comprador; Jamef, Braspress, FedEx e Total Express (plano-D14); entrega por filial descartada (DD-06); insumos de gravação pelo Finance e Supply (RN-32).
- Detalhe técnico sem efeito no processo (nomes de função, tabela, HMAC, outbox, PITR, migrations) não foi registrado.


### Parte H3 — H3 — Cobertura dos planos de execução E10–E17 (ajudante C5-H3)


#### C5-E3-01 · CONTRADIÇÃO · Parte 1.3 (l. 285) × Parte 6 (l. 1218, 1725) × DD-25 (l. 4836)
- **Documento:** `DOCS/claude-planos-execucao-E10.md:2148` (ZA-20: "Corte: `www.zappweb.app.br` → V2 … **V3 arquivado**"), `:1711`, `:1812`,
  `:1886`, `:1988`, `:2075` (ZA-15..ZA-19: portar do V3 só o modelo de slots, inbox, segurança, IMAP/SMTP e agendamento de campanha),
  `:1624` (ZA-14: manter a Evolution GO). Base: README:247 (plano-D20).
- **Manual hoje:** l. 285 e DD-25 dizem "V2 definitivo; V3 congelado e aposentado depois do porte". Mas l. 1218 diz "Zapp Web V3 — Próxima
  versão do Zapp … relação com o V2 NÃO VERIFICADA (pendente do dono)" e l. 1725 diz "O repositório Zapp Web V3 é a próxima versão … a relação
  com o V2 está pendente do dono"; a lacuna 6 do Zapp (l. 1743) pede "Decidir o destino da V3".
- **Texto pronto para colar** (substituir nas l. 1218 e 1725 e na lacuna 6):
  > **Zapp Web V3:** não é a próxima versão. O dono decidiu em 26/11 (plano-D20, DD-25) que o **Zapp V2 é o definitivo**. Do V3 entram no V2
  > só: o modelo de linhas por vendedor e por setor, as filas/transferência/notas/SLA do atendimento, a segurança (MFA, limite de tentativas,
  > bloqueio por país) e o agendamento de campanha se o Multiplix não tiver. A gamificação de atendentes do V3 não entra (gamificação de vendas
  > é do Champions). Depois do porte, `zappweb.app.br` passa a apontar para o V2 e o V3 é arquivado, sem migrar dados (ZA-14..ZA-20).
  > Falta só a data do corte, que o dono marca.

#### C5-E3-02 · LACUNA · Parte 5.11 (l. 1134), P11, Parte 6 Zapp, Parte 7 §5
- **Documento:** `DOCS/claude-planos-execucao-E10.md:216` (ZA-01 + adendo), `:347` (ZA-02), `:611` (ZA-04), `:947` (ZA-07), `:1077` (ZA-08),
  `:2075` (ZA-19). Base: README:324 (RN-17).
- **O que diz:** toda mensagem enviada pelo Zapp leva uma **classe**: *transacional* (boleto, NF, comprovante, confirmação de pedido, rastreio,
  cotação a fornecedor, **proposta pedida pelo cliente**) sai na hora entre 7h e 21h, não conta na cota de marketing e **não é bloqueada por
  descadastro de marketing**; *marketing* (cadência, campanha e **follow-up de proposta**) respeita janela seg–sex 8–18, dia útil, cota diária e
  descadastro; *interna* (alertas ao time). Quem decide a classe é o sistema que pede o envio. Falha de entrega volta ao sistema de origem com o
  motivo (número inválido, bloqueado, sem WhatsApp) para ele tentar outro canal. O canal (WhatsApp, e-mail ou os dois) vem do **cadastro do
  destinatário**, nunca de campo do cartão; sem canal, não envia. "Não me mande nada" vira bloqueio total, registrado e decidido por uma pessoa.
  Disparo em massa continua no **Multiplix** (o Champions só manda e-mail em massa).
- **Manual hoje:** só a linha "Mensagens ao cliente: transacionais 7h–21h; marketing seg–sex 8–18" (5.11). Não diz que o follow-up é marketing,
  não diz quem escolhe a classe, nem a regra do opt-out, do canal padrão e da falha. A Parte 6 lista "Talk X" e "Multiplix" lado a lado sem
  dizer qual é a ferramenta oficial de massa.
- **Texto pronto para colar** (nova subseção depois da 5.11):
  > **5.11-A Que tipo de mensagem é (decide horário e descadastro).** Todo envio pelo Zapp é de um de três tipos, informado pelo sistema que pede:
  > 1. **Transacional** — proposta que o cliente pediu, confirmação de pedido, boleto, NF, comprovante, rastreio, cotação a fornecedor. Sai na hora,
  >    das 7h às 21h, todos os dias; não conta na cota de marketing e **chega mesmo a quem pediu para não receber marketing**.
  > 2. **Marketing** — cadência, campanha e **follow-up de proposta** (4 h, 24 h, 48 h). Só de segunda a sexta, 8h–18h, em dia útil, dentro da
  >    cota diária do número, e **nunca** para quem se descadastrou.
  > 3. **Interna** — alertas para o time.
  >
  > O canal (WhatsApp, e-mail ou ambos) vem do cadastro do contato no Singu; sem canal cadastrado a mensagem não sai. Se a entrega falhar, o
  > sistema que pediu recebe o motivo e tenta outro canal. Quem pede "não me mande nada" fica com bloqueio total, decidido e registrado por uma
  > pessoa. A lista de descadastro é uma só para todos os sistemas. Disparo em massa: Multiplix.

#### C5-E3-03 · LACUNA · P05 (l. 592), 5.7 (TI), Parte 6 Zapp, Parte 10 (plano-D28)
- **Documento:** `DOCS/claude-planos-execucao-E10.md:479` (ZA-03 + adendos), `:2553` (ZA-24 + adendo), `:2755` (ZA-26); `DOCS/claude-planos-execucao-E13.md:943`
  (BX-11 adendo). Base: README:260 (plano-D28: "2–3 semanas de warmup antes de cadência; aparelho sempre ligado").
- **O que diz:** linhas do Zapp = **uma por vendedor** (15 cadeiras comerciais) + **linhas compartilhadas por setor** (Financeiro, Compras,
  Logística, Marketing, Gravação), cada uma com prazo de 1ª resposta, limite de conversas simultâneas e horário. Ciclo do número: chip comprado
  no CNPJ → vínculo número↔vendedor → **aquecimento** de 2–3 semanas (só transacional) → ativo → se banido/desconectado, o Champions **pausa as
  cadências** e as conversas vão para a **linha do setor**; aparelho desconectado há 10 min gera alerta; **perda ou roubo do celular**: a TI
  derruba a sessão e gera QR novo. Desligamento: número e carteira passam ao substituto. Mensagem que chega no número de vendedor desligado cai na
  linha do setor e vira lead. **Antes de desligar o Whatcrm (linha 44) e as linhas antigas**, portar esses números para o Zapp, senão o cliente que
  salvou o número fala com o vazio.
- **Manual hoje:** P05 cita "um número por vendedor, celular corporativo, chip no CNPJ" e a RN-19 diz "número de WhatsApp idem". Não há
  aquecimento, linhas de setor, banimento, perda/roubo, nem a ordem "portar antes de desligar" (grep "warmup|aquecimento|banid|roubo|linha do
  setor": 0 no MANUAL).
- **Texto pronto para colar** (P05, coluna de regras, e linha nova na 5.7 TI):
  > **Linhas de WhatsApp.** Cada vendedor tem a sua linha; Financeiro, Compras, Logística, Marketing e Gravação têm linhas de setor, cada uma com
  > prazo de 1ª resposta e horário. Número novo passa 2 a 3 semanas em **aquecimento** (só mensagens transacionais) antes de entrar em cadência.
  > Se o número for banido ou cair, as cadências daquele vendedor param e as conversas vão para a linha do setor. Celular desligado por mais de
  > 10 minutos gera alerta à TI; celular perdido ou roubado: a TI desconecta a linha e reconecta com QR novo. Quando o vendedor sai, a linha vai
  > junto com a carteira para o substituto (RN-19); mensagem para o número de quem saiu cai na linha do setor e vira lead. **Nenhum número que o
  > cliente conhece (ex.: linha 44 do Whatcrm) é desligado antes de estar no Zapp.** Celular e chip são bens do Finance com termo (plano-D45).

#### C5-E3-04 · LACUNA · Parte 6 Fator X (l. 3161), 5.10, P42
- **Documento:** `DOCS/claude-planos-execucao-E15.md:312` (FX-02 adendos), `:441` (FX-03), `:699` (FX-05 adendos), `:915` (FX-07);
  `DOCS/claude-planos-execucao-E10.md:2363` (ZA-22 adendo).
- **O que diz:** (a) **Bots de sistema** do Fator X: Lia (só consulta o Finance, nunca grava), bot de vale, atendimento L1 (qualifica lead,
  **transcreve áudio**, informa **status do pedido** pela linha do tempo do Champions + rastreio do Loggi e manda **2ª via de boleto**), respostas
  automáticas da cadência. (b) Todo bot **identifica o telefone** no DP V3 e no Singu antes de responder; número desconhecido recebe recusa fixa;
  dado financeiro e vale só para colaborador **ativo**, com **segundo fator** (código no e-mail corporativo ou confirmação no Finance) na primeira
  conversa do mês. (c) **Fator X fora do ar:** o Zapp responde "estou indisponível, retorno em breve" no máximo 1 vez por hora por contato,
  guarda a mensagem e entrega ao bot quando ele voltar; nenhum outro sistema responde sozinho. (d) **Orçamento de IA estourado:** prioridade
  1º transacional (vale, Lia, resposta a cliente), 2º classificação operacional, 3º cadência/marketing, 4º relatórios; alerta à TI em 80 % do
  orçamento do sistema; o usuário é avisado em 80 % da cota e corta em 100 %.
- **Manual hoje:** a 5.10 tem a cota por pessoa (RN-28) e o agente por vendedor (RN-29); a Parte 6 do Fator X não fala de Lia, bot de vale,
  bot L1, identificação, falha ou prioridade (grep "Lia" só na tabela de-para do Bitrix, l. 3511/4494).
- **Texto pronto para colar** (Parte 6 Fator X, novo bloco "Bots de sistema"):
  > **Bots que o Fator X atende (os outros sistemas não criam bot):** Lia (dúvidas financeiras dos colaboradores; só lê o Finance), bot de vale,
  > atendimento inicial (qualifica lead novo e entrega ao vendedor; transcreve áudios; informa ao cliente o status do pedido e o rastreio; manda
  > a 2ª via do boleto) e as respostas automáticas da cadência. **Regras:** o bot sempre confere o telefone no DP V3 (colaborador) ou no Singu
  > (cliente) antes de responder; número desconhecido recebe recusa padrão; assunto financeiro e vale só para colaborador ativo, com código de
  > confirmação no e-mail corporativo na primeira conversa do mês. **Se o Fator X cair**, o Zapp avisa "estou indisponível, retorno em breve"
  > (no máximo 1 vez por hora por contato) e entrega a mensagem quando ele voltar. **Se o orçamento de IA acabar**, a ordem de prioridade é:
  > atendimento transacional → classificação operacional → cadência → relatórios; a TI é avisada com 80 % gastos.

#### C5-E3-05 · LACUNA · 5.7 (DP, l. 1081), P44
- **Documento:** `DOCS/claude-planos-execucao-E14.md:696` (DP-06 adendo: "inativo/em aviso não pede"), `:295` (DP-02), `DOCS/claude-planos-execucao-E15.md:570`
  (FX-04) e `:915` (FX-07). Base: README:322 (RN-15), README:253 (plano-D26: lembretes do dia 14 pelo n8n).
- **Manual hoje:** "vales (até 30 % do salário, 1 por mês, pedido pelo Zapp e aprovado pelo Finance — RN-15)". Falta quem **não** pode pedir,
  a confirmação de identidade e o fluxo; os lembretes do dia 14 só aparecem como fluxo n8n (l. 4596).
- **Texto pronto para colar** (5.7, linha do DP, depois de "vales"):
  > **Vale, passo a passo:** o colaborador pede no WhatsApp da linha do Financeiro, ao bot do Fator X; o bot confere no DP V3 se ele está
  > **ativo** (quem está em aviso prévio ou inativo não pede) e pede um código de confirmação na primeira conversa do mês; o Finance aprova
  > (até 30 % do salário, 1 por mês) e paga; o DP desconta na folha seguinte. Lembretes no dia 14 (8h, 13h e 17h).

#### C5-E3-06 · LACUNA · 5.10, 5.7 (DP), P02, Parte 6 Hello
- **Documento:** `DOCS/claude-planos-execucao-E14.md:798` (DP-07 adendos: ausência temporária com substituto e volta automática; desligamento
  dispara devolução dos bens e dos acessos de software no Finance e **a rescisão fica travada** até a devolução ou o desconto acordado),
  `DOCS/claude-planos-execucao-E16.md:200` (HE-01: ramal do vendedor ausente encaminha ao substituto).
- **Manual hoje:** só a RN-19 (carteira de quem saiu em 48 h) e a revogação de acessos [A CONSTRUIR] (l. 2612). Não há regra para **férias/
  licença** do vendedor (quem atende a carteira, o ramal e o WhatsApp) nem a trava da rescisão (grep "ausente|em férias|rescisão travada": 0).
- **Texto pronto para colar** (5.10, linha nova):
  > **Ausência e saída.** Férias ou licença registradas no DP V3 indicam um **substituto**: durante a ausência, carteira, ramal e WhatsApp do
  > ausente vão para ele, e voltam sozinhos no fim. No desligamento, o DP avisa todos os sistemas: acessos cortados, carteira redistribuída em 48 h
  > (RN-19) e **devolução dos bens** (celular, chip, notebook) ao Finance; a rescisão só fecha depois da devolução ou do desconto combinado.

#### C5-E3-07 · LACUNA · P02 (l. 589), 4.2 SDR, 10.2 (nova pendência)
- **Documento:** `DOCS/claude-planos-execucao-E11.md:2130` (SI-17: o que falta para o rodízio funcionar), `:589` (SI-04 adendo: regras já
  programadas no motor). Base: README:300 (RN-03).
- **O que diz:** (1) o rodízio do SDR só pega empresas "nunca compraram"; pela RN-03 o SDR também prospecta **inativos** (ajuste de 1 linha);
  (2) **não há porta de ICP**: hoje qualquer empresa sem compra entra no anel como "ICP" — falta o critério (ramo/CNAE, capital social) para
  marcar quem é ICP e deixar o resto fora; (3) **0 SDR cadastrado** no rodízio; (4) ordem para ligar: carregar o histórico de compras
  (plano-D42) → **onda inicial de distribuição aprovada pelo coordenador comercial** (a prévia já existe) → cadastrar os SDRs → ligar.
  Regras que o motor já aplica e **não estão na RN-03**: proteção de 180 dias após um pedido; empresa que passa 2 ciclos sem compra vai para
  "pool frio"; bloqueio manual até 60 dias com evidência (10 por mês automáticos); o closer anterior mantém crédito por 30 dias; no máximo 250
  empresas por closer por onda; respeita capacidade máxima e afastamento. O plano diz "dias/critério de rodízio = dono".
- **Manual hoje:** P02 traz o risco do plano-D42 e o prazo de 7 dias; não fala da porta de ICP, do SDR sem inativos, dos SDRs não cadastrados,
  da aprovação da onda inicial, nem dessas regras do motor (grep "pool frio|porta de ICP|onda inicial|closer anterior": 0). O dossiê Singu
  (§8.2) cita ainda "no máximo 20 inativas por vendedor" do regulamento de 2025.
- **Texto pronto para colar** (P02, depois do risco do plano-D42):
  > **Antes de ligar o rodízio, nesta ordem:** (1) carregar o histórico de compras (plano-D42); (2) definir o critério de **ICP** (ramo, porte,
  > capital social) — hoje o Singu trata como ICP toda empresa que nunca comprou; (3) o coordenador comercial aprova a **primeira distribuição**;
  > (4) cadastrar os SDRs no rodízio e fazer o rodízio do SDR incluir os **inativos** (RN-03). **Regras que o sistema já aplica e o dono precisa
  > confirmar:** 180 dias de proteção depois de cada pedido; 2 ciclos sem compra → "pool frio"; bloqueio manual de até 60 dias com justificativa;
  > crédito de 30 dias ao closer anterior; até 250 empresas por closer em cada rodada; o regulamento de 2025 falava em no máximo 20 inativas por
  > vendedor.
  >
  > (10.2, nova linha) **DD-nova — Parâmetros do rodízio** (critério de ICP, pool frio, bloqueio 60 d, crédito 30 d, 250 por onda × 20 inativas)
  > — Recomendação: aprovar os do motor e definir o critério de ICP com a inteligência comercial — Sem isso o rodízio distribui empresa errada.

#### C5-E3-08 · LACUNA · 5.7 (TI/LGPD), Parte 2 (Singu)
- **Documento:** `DOCS/claude-planos-execucao-E11.md:1988` (SI-16) e `DOCS/claude-planos-execucao-E10.md:947` (ZA-07).
- **O que diz:** o pedido do titular (acesso, correção, exclusão, portabilidade) **entra pelo Singu**, que coordena as respostas de Champions,
  Zapp, Finance e Loggi, **anonimiza** o cadastro mantendo CNPJ e NF pelo prazo legal e responde ao titular **em 15 dias**, com registro.
- **Manual hoje:** só o dossiê do Singu cita "SI-16 [PLANEJADO]"; o MANUAL não diz quem recebe, quem coordena nem o prazo (grep "titular":
  0 no MANUAL; Fuxico e Sentinela têm telas próprias de pedido do titular, o que cria 3 portas).
- **Texto pronto para colar** (5.7, linha de TI, ou Parte 2 como "dono do processo"):
  > **Pedido de titular de dados (LGPD).** Entra sempre pelo **Singu**, dono do cadastro. O Singu avisa Champions, Zapp, Finance e Loggi, junta as
  > respostas, apaga ou mascara os dados pessoais (mantendo CNPJ e notas fiscais pelo prazo da lei) e responde à pessoa em até **15 dias**, com
  > registro. As telas de pedido do titular do Fuxico e do Sentinela não são porta de entrada.

#### C5-E3-09 · LACUNA · 5.10 (l. 1124), 10.4 (plano-D58/D59)
- **Documento:** `DOCS/claude-planos-execucao-E14.md:900` (DP-08: relatório mensal "quem tem acesso a quê"), `:1130` (DP-10: crachá QR,
  termo de ciência no DocuSeal por 100 % dos ativos e no onboarding), `DOCS/claude-planos-execucao-E17.md:772` (AU-22: SSO Google com MFA
  obrigatório, **fim das contas compartilhadas**, crachá em terminal compartilhado), `:625` (AU-19: Google Vault 5 anos), `:311` (AU-14);
  fase final de todos os E (ex.: `DOCS/claude-planos-execucao-E10.md` etapa E10-222, l. 3240: termo assinado por 100 % dos usuários antes de ligar a
  trilha de leitura). Base: README:313 (RN-36), README:289–290 (plano-D58/D59).
- **Manual hoje:** RN-36 aparece só como "trilha de auditoria de cada mudança" (l. 984) e no glossário; a 5.10 não lista nenhuma obrigação de
  pessoa (grep "termo de ciência|crachá|contas compartilhadas|5 anos": 0 no MANUAL).
- **Texto pronto para colar** (5.10, linha nova):
  > **Tudo fica registrado em nome de alguém (RN-36).** Cada pessoa entra nos sistemas com o **próprio login Google, com segundo fator**; não
  > existe mais conta compartilhada. Em computador ou coletor de uso comum, a pessoa se identifica com o **crachá QR** a cada sessão. Toda ação de
  > pessoa, agente de IA ou integração fica gravada por **5 anos**, sem poder ser apagada. Todos assinam o **termo de ciência de monitoramento**
  > e as políticas de segurança e de registros (na admissão e uma vez para quem já está na empresa) antes de o sistema dele ligar o registro de
  > leituras. Todo mês o DP emite a lista "quem tem acesso a quê" para conferência. (Textos do termo, Google Vault e ata notarial: plano-D58 e
  > plano-D59, ainda propostas.)

#### C5-E3-10 · DIVERGÊNCIA HISTÓRICA · Parte 10 (DD-14, l. 4849), 8.4 (l. 4518), 6 (Bitrix, "apagar")
- **Documento:** `DOCS/claude-planos-execucao-E10.md:2683` (ZA-25: exportar o histórico `evo` — 1,8 milhão de mensagens — para o R2, "manter
  12 meses e **apagar** do banco"), contra `:2943` e `:3118` (ZA-28/AU-18: retenção de **5 anos** e "fecha o pendente D35");
  `DOCS/claude-planos-execucao-E13.md:694` e `:767` (BX-08/09 "Excluir"), `:1585`, `:1659`, `:1733` (BX-17/18/19 "apagar" SPAs);
  `DOCS/claude-planos-execucao-E12.md:574` (N8-05 "apagar backups antigos"), `:735` (N8-07 "Apagar"), `:1573` (N8-17 "apagar lixo"),
  `:1776` (N8-19 "apagar as não usadas"). Base: README:267 (plano-D35: "os backups definimos depois").
- **Situação:** os planos são de 26/11, antes da regra do dono de 30/11 ("proibido excluir; só mover/copiar/criar") e da linha 425 do MANUAL
  ("nada é apagado … arquivado, nunca excluído"). A DD-14 cobre só a purga de 730 dias do Zapp V2; o histórico `evo` do Zapp V3 (VPS) e a
  contradição 12 meses × 5 anos dentro do próprio plano não estão no manual. A tabela do Bitrix na Parte 6 ainda traz "fora do escopo / apagar".
- **Texto pronto para colar** (DD-14, acrescentar; e nota na 8.4 e na Parte 6 Bitrix):
  > Vale também para o **histórico de WhatsApp do Zapp V3** (schema `evo`, ~1,8 milhão de mensagens): o plano ZA-25 mandava guardar 12 meses e
  > apagar, mas o plano AU-18 pede 5 anos com prova de integridade. Até o dono decidir os backups (plano-D35), **nada é apagado**: o `evo` é
  > copiado para armazenamento frio e mantido. **Regra geral:** onde um plano de 26/11 diz "apagar" ou "excluir" (SPAs vazias do Bitrix, processos
  > de teste "ZZ Sonda", backups antigos do n8n, credenciais e variáveis sem uso), leia-se **desativar, revogar e arquivar** — exceto se o dono
  > autorizar a exclusão por escrito.

#### C5-E3-11 · LACUNA · Parte 8-B (l. 4600, "Regra para a migração"), 10.2
- **Documento:** `DOCS/claude-planos-execucao-E12.md:1573` (N8-17 + adendo).
- **O que diz:** 7 regras de negócio vivem como variáveis do n8n: `DESCONTO_MAXIMO_PERCENT=15` (= RN-04), `LIMITE_CREDITO_PADRAO=5000` (piso
  do limite, RN-08), **`FRETE_MINIMO_GRATIS=299`, `MARKUP_PADRAO=2.5`, `VALOR_MINIMO_PEDIDO=100`, `PRAZO_PADRAO_DIAS=15`,
  `PESO_MAXIMO_CORREIOS=30`**; o plano manda levá-las para a configuração do sistema dono (Gifts, Finance, Loggi).
- **Manual hoje:** as duas primeiras estão no manual; as outras cinco não (grep "FRETE_MINIMO|MARKUP_PADRAO|VALOR_MINIMO|PRAZO_PADRAO|PESO_MAXIMO": 0).
- **Texto pronto para colar** (8-B, item 6 da "Regra para a migração", e linha na 10.2):
  > 6. O n8n guarda regras de negócio em variáveis. Elas passam para a configuração do sistema dono, **depois de o dono confirmar se ainda valem**:
  > frete grátis a partir de R$ 299 e peso máximo de 30 kg nos Correios (Loggi); markup padrão 2,5 e pedido mínimo de R$ 100 (Gifts); prazo
  > padrão de 15 dias (Gifts/Champions); desconto máximo de 15 % sem aprovação (RN-04) e limite de crédito inicial de R$ 5.000 (RN-08) já
  > confirmados.

#### C5-E3-12 · MELHORIA · Parte 8-B, "Alertas de segurança" (l. 4631)
- **Documento:** `DOCS/claude-planos-execucao-E12.md:370` (N8-03), `:574` (N8-05), `:896` (N8-09), `:1192` (N8-13).
- **O que diz:** 19 credenciais do n8n estão em nome de **freelancers** (13 usadas por fluxos ligados, inclusive a do banco principal da VPS) e
  os 4 usuários freelancers seguem com login; o fluxo "Backup - Workflows" (sexta 23h) **exporta os fluxos com segredos para o Google Drive de
  uma conta de freelancer**; nenhum dos 301 fluxos tem fluxo de erro (falha silenciosa); 7 fluxos falam com ambientes **fora da empresa**
  (outros portais Bitrix e servidores de terceiros).
- **Manual hoje:** os alertas cobrem webhooks sem senha e códigos do Bitrix em texto aberto (N8-01/02); estes quatro não aparecem
  (grep "freelanc|Backup - Workflows|fluxo de erro|anonimatto": 0).
- **Texto pronto para colar** (itens 4 a 7 dos alertas):
  > 4. **Credenciais em nome de freelancers.** 19 acessos do n8n (13 em uso, incluindo o banco principal da VPS) estão em contas de prestadores,
  >    que ainda têm login. Recriar na conta da empresa e tirar o acesso deles.
  > 5. **Cópia de segurança vazando segredos.** O backup semanal do n8n grava os fluxos, com senhas, no Google Drive de uma conta de prestador —
  >    contra a regra "nenhuma informação sai do sistema" (DD-07). Mover para o Drive da empresa, com pasta restrita, depois de trocar as senhas.
  > 6. **Erro sem aviso.** Nenhum fluxo avisa quando falha. Criar um fluxo de erro único que avisa a TI pelo Zapp e por e-mail.
  > 7. **Fluxos ligados a ambientes de fora** (outros portais Bitrix e servidores de terceiros): confirmar o dono de cada um e desligar o que não
  >    é da empresa.

#### C5-E3-13 · CONTRADIÇÃO · Parte 6 Bitrix24, "O que ainda não tem substituto", item 3 (l. 3543)
- **Documento:** `DOCS/claude-planos-execucao-E16.md:1000` (TG-01) e `DOCS/claude-planos-execucao-E13.md:855` (BX-10).
- **O que diz:** as tarefas que o Bitrix cria por robô ("Aprovação de Pagamento", "Validar PIX", "confirmar recebimento Lalamove", "Bitrix -
  Criar tarefas" a cada 1 min) **não migram para um app de tarefas**: cada uma vira etapa/aprovação dentro do sistema dono (Finance FI-07/FI-06,
  Lalamove LA-01); as 17 abertas são encerradas. Fica para o dono só decidir se o Task Gifts continua para tarefas internas sem processo dono.
- **Manual hoje:** "Tarefas do Bitrix (17 abertas): substituto não nomeado (Task Gifts é candidato — NÃO VERIFICADO)".
- **Texto pronto para colar** (substituir o item 3):
  > 3. Tarefas que o Bitrix cria por robô: **não vão para um sistema de tarefas**. Aprovação de pagamento e validação de PIX viram etapas do
  >    Finance; confirmação de recebimento da Lalamove vira etapa do Lalamove V2; as 17 tarefas abertas são encerradas. O dono decide só se o
  >    Task Gifts continua para tarefas internas que não pertencem a nenhum processo.

#### C5-E3-14 · MELHORIA · 8.4 (l. 4518)
- **Documento:** `DOCS/claude-planos-execucao-E13.md:591` (BX-07 adendo) e `:1179` (BX-14 adendo).
- **O que diz:** revogar todos os webhooks do Bitrix **menos um, só de leitura**, de responsabilidade da TI e com vencimento anual — é por ele que
  o arquivo continua consultável depois que os usuários perderem a escrita; manter o **menor plano de licença** que preserve a leitura e **rever em
  12 meses** se o arquivo ainda é consultado.
- **Manual hoje:** cita "ficando só um de leitura"; não diz dono, vencimento, plano mínimo nem a revisão de 12 meses.
- **Texto pronto para colar** (fim da "Ordem segura de desligamento"):
  > 5) fica **um único acesso de leitura** ao Bitrix, em nome da TI e com validade de 1 ano (para consulta e relatórios); 6) a licença cai para o
  > menor plano que mantém a leitura; em 12 meses, pelo registro desse acesso, o dono decide se o arquivo ainda é necessário.

#### C5-E3-15 · DIVERGÊNCIA HISTÓRICA + LACUNA · DD-08 (l. 4846), Parte 9
- **Documento:** `DOCS/claude-planos-execucao-E16.md:1191` (VI-01) e `:1369` (VI-03): o plano de 26/11 propunha o **Visão V2** como painel
  executivo e como **painel de saúde das integrações**; `DOCS/claude-planos-execucao-E10.md:1496` (ZA-13) e `DOCS/claude-planos-execucao-E15.md:312`
  (FX-02) mandam a saúde da fila do Zapp e do gateway de IA ao "painel do Champions (CH-71)".
- **Situação:** a Parte 6 (l. 2620) mostra que o Visão é videomonitoramento e "não é BI da diretoria"; a DD-08 recomenda o Champions. Os itens
  VI-01/VI-03 são histórico. Mas o **painel de saúde das integrações** (filas paradas, mensagens que falharam, IA fora do ar) não tem dono no
  manual (grep "saúde das integra|CH-71|integration_health": 0).
- **Texto pronto para colar** (DD-08, coluna "Por quê", acrescentar):
  > O plano de 26/11 (VI-01, VI-03) pensava no Visão V2 para esse painel; a leitura do código mostrou que o Visão é videomonitoramento, então a
  > proposta fica no Champions. **No mesmo módulo** entra o **painel de saúde das integrações**: mensagens presas ou com falha no Zapp, eventos
  > não entregues entre sistemas e IA fora do ar, para a TI agir antes de o pedido atrasar.

#### C5-E3-16 · MELHORIA · 5.11 (l. 1138)
- **Documento:** `DOCS/claude-planos-execucao-E16.md:200` (HE-01 adendo: "Lead por telefone: **1 h útil para o primeiro retorno depois que o
  gestor atribuir** (RN-06, RN-16)").
- **Manual hoje:** "Primeiro contato com o lead que chega — 1 h útil" (não diz de quando conta; como o lead que chega é distribuído à mão,
  isso muda quem estoura o prazo).
- **Texto pronto para colar:** `| Primeiro contato com o lead que chega | 1 h útil **depois que o coordenador comercial atribui o lead ao vendedor** (a distribuição é manual, RN-06) | RN-16 |`

#### C5-E3-17 · LACUNA · 4.15 / 5.7 (DP, RH, Limpeza)
- **Documento:** `DOCS/claude-planos-execucao-E14.md:1957` (DP-20: avaliação de experiência **15/30/60/90 dias** como gatilho automático depois
  da admissão), `:1646` (DP-16: vale-transporte — regra no DP, pagamento como título do Finance **por centro de custo**), `:2325` (DP-25:
  advertência/suspensão com termo assinado), `:2769` (DP-31: limpeza vira checklist diário por dia da semana), `:2547` (DP-28: produtividade por
  pessoa sai do registro de auditoria, não de funil).
- **Manual hoje:** o ORGANOGRAMA cita período de experiência (30+60/45+45/15+75); nada sobre avaliação automática, vale-transporte, disciplina
  com termo nem checklist de limpeza (grep "vale-transporte|15/30/60/90|disciplinar|checklist de limpeza": 0).
- **Texto pronto para colar** (5.7, linha do DP):
  > Também no DP V3: avaliação de experiência automática aos 15, 30, 60 e 90 dias da admissão; vale-transporte calculado no DP e pago pelo
  > Finance por centro de custo; advertência e suspensão sempre com termo assinado; checklist diário de limpeza por dia da semana.

#### C5-E3-18 · LACUNA (pendência do dono) · 10.2
- **Documento:** `DOCS/claude-planos-execucao-E16.md:837` (BS-02: conciliação das planilhas Sicoob/Sicredi com o Singu e "Google Drive para
  Boletos" — fluxos desligados; "confirmar se ainda vale; se sim, vira tela no Finance") e `DOCS/claude-planos-execucao-E11.md:1511` (SI-12:
  relatório hierárquico e cadastro de cooperativas por CNPJ — "confirmar com o dono").
- **Manual hoje:** não há pergunta aberta sobre conciliação de cooperativas (grep "Sicredi": 0 no MANUAL).
- **Texto pronto para colar** (10.2, linha nova):
  > **DD-nova — Conciliação de cooperativas (Sicoob/Sicredi).** Os fluxos que comparavam as planilhas das cooperativas com o Singu e guardavam
  > boletos no Drive estão desligados. Ainda vale? Recomendação: se vale, vira tela do Finance (conciliação) lendo o Singu; se não, registrar o fim.

#### C5-E3-19 · MELHORIA · Parte 9.4 (l. 4719)
- **Documento:** fase final idêntica em todos os planos, ex.: `DOCS/claude-planos-execucao-E10.md:3191` (E10-218..E10-225) e fase 0
  (`:204`, E10-013); índice `DOCS/claude-planos-execucao-00-INDICE.md:30` (regra 4: PR aberta para o dono em migration, CI, segredos,
  stack, deleção de dado, arquitetura, custo).
- **O que diz:** antes de qualquer dado de produção: backup diário conferido **e um teste de restauração**; para desligar o fluxo antigo
  (Bitrix/n8n/painel): substituto verificado em produção, **dono avisado antes** e **volta atrás escrita em 3 linhas**; depois: roteiro de
  1 página por tela entregue ao responsável do setor, termo assinado, **7 dias de acompanhamento** (erros, fila de falhas, prazos estourados,
  consumo de IA), indicadores ligados e relatório ao dono.
- **Manual hoje:** a 9.4 tem o princípio "uma onda só começa quando a anterior funciona" e a 8-B tem o "modo sombra de 5 dias úteis"; não tem
  esse roteiro de entrada em uso (grep "rollback|roteiro|restauração": 0).
- **Texto pronto para colar** (9.4, depois do princípio):
  > **Roteiro de entrada em uso de cada sistema (igual para todos):** (1) cópia de segurança diária conferida e uma restauração de teste feita;
  > (2) o fluxo antigo só é desligado quando o novo foi conferido em uso real, com o dono avisado antes e o jeito de voltar atrás escrito;
  > (3) cada tela nova ganha um roteiro de 1 página para o responsável do setor; (4) usuários assinam o termo de ciência (RN-36);
  > (5) 7 dias de acompanhamento diário de erros, falhas de envio, prazos estourados e consumo de IA; (6) indicadores do sistema ligados;
  > (7) relatório ao dono com o que está em uso e o que ficou pendente.

#### Conferências sem achado novo (já no manual)
- E-mail do vendedor pelo Zapp (ZA-05, ZA-18, ZA-21) e Fuxico aposentado (FU-01): seguem o plano-D8 — **já registrado na DD-35** (aviso de que os
  planos de 26/11 precisam ser ajustados). Confirmado em `E10.md:727`, `:1988`, `:2262` e `E16.md:613`.
- Transportadoras no Loggi (SI-13 adendo, `E11.md:1627`): **já registrado na DD-36**.
- Modo fiscal (SI-15, `E11.md:1859`: o padrão do cliente só pré-preenche, o pedido exige escolha — RN-18): coerente com a recomendação da DD-27.
- Webhooks sem senha e códigos do Bitrix no n8n (N8-01/02), purga de 730 dias (DD-14), RN-30/RN-29/RN-28/RN-31 (5.10), D24 gamificação no
  Champions (N8-23), lead do site Sicoob pelo Gifts/Champions (BS-01 × DD-19), fusão do RH (DP-09 × RN-31), ocorrência interna OCI (RT-33 ×
  glossário), script que cria negócios (BX-05 × 8.4): cobertos.
- SI-09 ("lead sempre designado por regra/território", `E11.md:1187`) é DIVERGÊNCIA HISTÓRICA já superada pela RN-06 (distribuição manual), que o
  manual segue — sem texto novo.


### Parte H4 — C5-H4 — Planos do Bitrix "Modelagem de Processos — Sistemas Novos" (Ti01) × Manual


#### C5-PL-01 — CONTRADIÇÃO — Quem é dono da manutenção das máquinas
- **Onde entra no manual:** Parte 4.15 (Produção/Fast), 5.7 (cargo Especialista de Manutenção), ficha do Fast no catálogo e Parte 10.3 (nova DD).
- **O que os documentos dizem:**
  - `docs/claude-planos-19-Patrimonio_Finance_V2.md:42` (PA-RN-09) e `:48` (PA-RN-15): manutenção preventiva e corretiva de **todos** os bens no Finance (Patrimônio). O horímetro da máquina alimenta a preventiva; o Fast **lê** as máquinas e recebe o aviso de manutenção.
  - README §7, RN-32: patrimônio, incluindo manutenção, no Finance.
  - O manual põe "Manutenção → Fast (TPM)" (`MANUAL:814`, `:995`, `:1086`, `:2092`).
- **Texto pronto para colar** (Parte 10.3, nova DD):
  > **Manutenção de máquinas e bens — dono único.** A regra do dono de 26/11 (RN-32) põe o cadastro das máquinas e as ordens de manutenção (preventiva e corretiva) no **Promo Finance V2, módulo Patrimônio**, junto com o histórico de custo de cada bem. O **Fast Gravações V2** fica com a tela de chão de fábrica (TPM): o operador abre o chamado e registra a parada e o horímetro, mas a ordem é gravada no Finance. Assim, o custo da manutenção entra no "substituir ou manter" de cada máquina. Bens que não são máquinas de gravação (computadores, ar-condicionado, móveis, veículos) seguem o mesmo caminho, direto no Finance. O Especialista de Manutenção trabalha na fila de ordens do Patrimônio. **Recomendação:** confirmar a RN-32; até lá, o TPM do Fast é tela de entrada, não cadastro.

#### C5-PL-02 — CONTRADIÇÃO (interna do manual) — Insumos de limpeza e suprimentos internos
- **Onde entra no manual:** Parte 5.7 (Limpeza/Copa) e Parte 8 (de-para).
- **O que os documentos dizem:**
  - O manual diz "Insumos pelo Supply/Estoki" (`MANUAL:1087`, `:4493`).
  - O próprio manual, em `:717` e `:996`, diz outra coisa, alinhada à RN-32: o Finance controla os suprimentos internos, o Supply compra e o Estoki guarda só produto para venda.
  - Plano 19, PA-RN-12 (`docs/claude-planos-19…:45`): estoque mínimo e máximo, requisição aprovada pelo gestor da área e reposição automática pedida ao Supply.
- **Texto pronto para colar** (substituir nas linhas 1087 e 4493):
  > Insumos de limpeza, copa e escritório são **suprimentos internos**: o controle (estoque mínimo e máximo, requisição, consumo por setor) fica no **Promo Finance V2 – Patrimônio/Suprimentos**. O **Supply** só compra quando o Finance pede a reposição. O **Estoki não guarda** suprimento interno; ele é só para produto de cliente.

#### C5-PL-03 — CONTRADIÇÃO — Conserto interno de peças: em que sistema fica e quem decide
- **Onde entra no manual:** P29 (Triagem), Parte 3.9 (variações), Parte 8 (de-para) e 4.13/4.14.
- **O que os documentos dizem:**
  - `docs/claude-planos-21-Rastreabilidade_interna_material.md:74–87` (§3c):
    - "conserto não é etapa da gravação — é do Estoki (triagem)";
    - o triador classifica a peça reprovada: consertável, troca pelo fornecedor ou perda;
    - no máximo 2 rodadas de conserto, com teste funcional;
    - a peça consertada **volta para a triagem**;
    - o custo pode ser cobrado do fornecedor (plano-D60, proposta).
  - Plano 24 (`docs/claude-planos-24…:3`, `:1494–1504`): o Bitrix tinha 3 desenhos de conserto (SPA 1744, SPA 1482 funil 642 e SPA 2178 funil 1570). Todos foram para o Estoki (ES-26/ES-35, RT-36/37).
  - O manual diz "Conserto 1744 → Fast Gravações V2" (`MANUAL:4491`). Para o destino da peça reprovada, o manual cita o Coordenador de Compras (`MANUAL:1058`, `:2217`).
- **Texto pronto para colar:**
  > **Conserto interno (peça que chega com defeito).** Fica no **Estoki**, dentro da triagem (P29), não na gravação.
  > 1. O especialista de triagem classifica a peça: consertável aqui, troca pelo fornecedor ou perda.
  > 2. Se o fornecedor aceita trocar, o **Coordenador de Compras** decide entre trocar ou consertar aqui, cobrando o custo dele (plano-D60, proposta).
  > 3. O conserto tem no máximo **2 rodadas**, com teste de funcionamento.
  > 4. A peça consertada **volta para a triagem** antes de seguir.
  > 5. A peça sem conserto vira **OCF** (ocorrência com o fornecedor).
  >
  > Na Parte 8, trocar "Conserto 1744 → Fast" por "Conserto 1744 (e os funis de conserto dos SPAs 1482 e 2178) → Estoki".

#### C5-PL-04 — LACUNA — Patrimônio como processo (só a RN-32 está citada)
- **Onde entra no manual:** Parte 4.14 (Controladoria), 5.6/5.7 (cargos), 5.11 (prazos), ficha do Promo Finance V2 e Parte 10.4 (D43–D48 já listadas como propostas).
- **O que os documentos dizem:** `docs/claude-planos-19-Patrimonio_Finance_V2.md:34–53` (PA-RN-01..20), `:152` (D47, inventário inicial). No manual, "depreci", "termo de respons" e "inventário" de bens têm 0 ocorrências; a SPA 1794 "Controle | Patrimônio" também não aparece.
- **Texto pronto para colar** (nova seção "Patrimônio, suprimentos internos e assinaturas", dono: Promo Finance V2):
  > **Como nasce um bem.** Todo bem nasce de uma compra, nunca digitado solto:
  > 1. solicitação interna;
  > 2. ordem de compra no Supply;
  > 3. conta a pagar marcada "é bem";
  > 4. NF;
  > 5. "aguardando ativação";
  > 6. quem recebe o bem o **ativa**: etiqueta com QR e número de patrimônio, local e responsável.
  >
  > **Regras do ciclo de vida:**
  > - **Imobilizado ou despesa:** valor de R$ 1.200 ou mais e vida útil acima de 1 ano é imobilizado e deprecia todo mês (cálculo automático no dia 1). Abaixo disso, é bem de pequeno valor: controlado, mas sem depreciar.
  > - **Responsável:** todo bem tem um responsável, que aceita um **termo de responsabilidade**. Trocar de responsável exige novo termo.
  > - **Transferência:** entre setores, com motivo. Entre as empresas do grupo, com NF.
  > - **Baixa:** venda, sucata, perda ou roubo (com boletim de ocorrência), doação ou devolução, sempre com aprovação conforme a alçada.
  >
  > **Inventário.** Anual completo e rotativo mensal por local, feito no celular. O fechamento é assinado pelo responsável do local e pelo Financeiro.
  >
  > **Garantia, seguro e assinaturas.**
  > - Garantia e seguro: alerta 30 dias antes do vencimento.
  > - Assinaturas e licenças de software: alertas 30 e 7 dias antes da renovação. Os assentos são liberados no desligamento.
  > - Bens de terceiros (comodato, locação): contrato e data de devolução.
  >
  > **Suprimentos internos.** Ver C5-PL-02.
  >
  > **Substituir ou manter.** Painel por bem com valor contábil e custo de manutenção dos últimos 12 meses.
  >
  > **Quem faz:**
  > - **Controladoria:** administra o Patrimônio.
  > - **Gestor de cada área:** aprova requisições e responde pelos bens do setor.
  > - Os demais só consultam.
  >
  > **Início e parâmetros.**
  > - Inventário inicial em 2 semanas, começando pela TI (plano-D47, proposta).
  > - Exportação mensal ao contador.
  > - Os parâmetros (valor de corte, vidas úteis, alçadas) são as propostas plano-D43 a D48.

#### C5-PL-05 — LACUNA — Checklist único de desligamento do colaborador
- **Onde entra no manual:** P45 / processos do DP, ficha do DP V3 e Parte 5.10 (regras gerais).
- **O que os documentos dizem:**
  - Plano 19, PA-RN-05 (`:38`): devolução dos bens trava a rescisão.
  - Plano 02, FI-17(+) (`docs/claude-planos-02-Promo_Finance_V2.md:41`): vale ou empréstimo em aberto entra na rescisão e não é cobrado por WhatsApp depois.
  - Plano 17, R-08 (`docs/claude-planos-17-Revisao_exaustiva_v4.md:43`): "desligado" não disparava nada nos outros sistemas; foram criados CH-74, DP-07 e ZA-24.
  - RN-19: carteira redistribuída em 48 h.
  - O manual cita a rescisão só no catálogo do DP.
- **Texto pronto para colar:**
  > **Desligamento — o que acontece em todos os sistemas.** Quando o DP V3 registra o desligamento, cada sistema age sozinho:
  > 1. **Finance:** lista os bens sob a guarda da pessoa (a rescisão só fecha com a devolução conferida) e lista os vales e empréstimos em aberto, que são descontados na rescisão; nada é cobrado depois por WhatsApp.
  > 2. **Singu/Champions:** a carteira é redistribuída em até 48 h (RN-19).
  > 3. **Zapp:** o número do vendedor passa para a linha do setor, e as cadências dele são pausadas e realocadas.
  > 4. **Fator X:** o agente de IA da pessoa é encerrado.
  > 5. **TI:** acessos e assentos de software revogados no mesmo dia.

#### C5-PL-06 — LACUNA — Rastreabilidade e custódia do material (além do resumo de P30/RN-33..35)
- **Onde entra no manual:** P26–P33 (recebimento, triagem, estoque, gravação, manuseio), Parte 3.9, Parte 5.11 e cargos de Estoque/Expedição.
- **O que os documentos dizem** (`docs/claude-planos-21-Rastreabilidade_interna_material.md`):
  - §3b (`:55–73`): OCF em 8 passos.
  - §4 (`:88–95`): fracionamento e junção de volumes.
  - §4b (`:96–112`): `:106` contagem cega diária, `:107` OCI (volume não encontrado), `:109` terminais compartilhados.
  - §5 (`:113–120`): alertas.
  - No manual, "contagem cega" tem 0 ocorrências e "fraciona" tem 1.
- **Texto pronto para colar:**
  > **Dividir e juntar volumes.** Para tirar parte de um volume, primeiro se **fraciona** no sistema: cada parte ganha etiqueta própria, e a soma das partes é igual ao volume de origem. É proibido tirar peças sem fracionar. Perda é registrada como uma parte do volume, com foto.
  >
  > **Contagem cega diária.** Todo dia, cada setor recebe 10 volumes sorteados para bipar onde o sistema diz que estão, sem ver o endereço. Qualquer diferença abre uma ocorrência interna na hora. Também há contagem semanal por endereço e contagem geral mensal.
  >
  > **Volume não encontrado (OCI).** Abre uma ocorrência contra o último responsável, que tem **24 h** para achar o volume. Se não achar, é baixa por perda, com a alçada da plano-D55 (proposta: até R$ 500, o coordenador de logística; acima disso, o diretor). O registro no DP serve para histórico e **não é punição automática**.
  >
  > **Problema com o fornecedor (OCF).**
  > - Comunicar o fornecedor em até **4 h úteis**, com fotos.
  > - Pedir troca, reposição, crédito ou abatimento.
  > - Diferença de quantidade também é OCF.
  > - O material fica em **quarentena**, e ninguém pode liberá-lo por fora.
  > - O que o fornecedor devolve entra como **novo recebimento**.
  > - 3 OCFs do mesmo produto em 90 dias marcam o produto no Gifts.
  >
  > **Terminais compartilhados.** O coletor pede o crachá a cada sessão e trava depois de 5 min parado. A foto só vale se for tirada pela câmera do coletor.
  >
  > **Etiquetas.** A etiqueta da transportadora vai ao lado do QR, nunca por cima.
  >
  > **Equipamentos.** Celular com o app coletor e impressoras térmicas por setor (plano-D49, proposta).

#### C5-PL-07 — MELHORIA — Completar a régua de prazos (5.11)
- **Onde entra no manual:** Parte 5.11 (`MANUAL:1134–1153`).
- **O que os documentos dizem:**
  - Plano 21, `:117`, tempo máximo por setor: recebimento 4 h, triagem 8 h, laser 24 h, manuseio 8 h, expedição 24 h, estoque sem pedido 30 d (plano-D51, proposta). Mesmo trecho: volume urgente sem movimento há 2 h gera alerta.
  - OCI: 24 h (`:107`). OCF: comunicar em até 4 h úteis (§3b).
  - Plano 19: garantia com alerta em 30 dias e assinaturas em 30 e 7 dias.
  - Plano 02, FI-38 (`:72`): NF que ainda pode ser cancelada gera alerta às 20 h ao Financeiro e ao vendedor.
  - Plano 15, F-18 (`docs/claude-planos-15-Validacao_Simulacao.md:37`): resposta do crédito em até 4 h úteis, com alerta e escalonamento ao substituto.
  - Na 5.11 hoje só aparecem a resposta à OCF (24 h, D53) e o aceite de volume (15 min/1 h).
- **Texto pronto para colar** (linhas novas na tabela da 5.11):
  > | Volume parado no setor | recebimento 4 h · triagem 8 h · laser 24 h · manuseio 8 h · expedição 24 h · estoque sem pedido 30 d → alerta ao responsável do setor | proposta plano-D51 (pendente) |
  > | Volume urgente sem movimento | 2 h → alerta | plano 21 §5 |
  > | Volume não encontrado (OCI) | 24 h para localizar; depois, baixa por perda com alçada | plano 21 §4b; proposta plano-D55 |
  > | Comunicar problema ao fornecedor (OCF) | até 4 h úteis depois da triagem | plano 21 §3b |
  > | Análise de crédito | 4 h úteis → alerta ao Financeiro e ao vendedor; depois, ao substituto | plano 15 F-18 (sugestão; número do dono) |
  > | Garantia/seguro de bem | alerta 30 dias antes | plano 19 PA-RN-11 |
  > | Renovação de assinatura/licença | alertas 30 e 7 dias antes | plano 19 PA-RN-13 |
  > | NF ainda cancelável | alerta às 20 h ao Financeiro e ao vendedor | plano 02 FI-38 |

#### C5-PL-08 — LACUNA — Trilha de auditoria e cadeia de custódia (RN-36) como processo
- **Onde entra no manual:** Parte 5.10 (regra geral), Parte 7/9 (integrações), ficha do Visão/Sentinela e Parte 10.4 (D56–D59 já listadas como propostas).
- **O que os documentos dizem:**
  - `docs/claude-planos-23-Trilha_auditoria_cadeia_custodia.md`: `:28` (RN-36a..j); `:77`, `:90`, `:113` (termo de ciência antes de ligar o monitoramento); `:84` (AU-18, guarda de 5 anos); `:17`, `:47`, `:85` (Google Vault, D59).
  - O manual só cita a RN-36 (`MANUAL:984`). "carimbo", "ICP-Brasil", "termo de ciência" e "pacote de evid" têm 0 ocorrências.
- **Texto pronto para colar:**
  > **Trilha de auditoria (RN-36).**
  > - **O que se registra:** toda ação que muda dinheiro, material, cadastro ou acesso, com **quem** (pessoa identificada, nunca usuário genérico), **quando**, **de onde** e **o que mudou**.
  > - **Imutável:** o registro não pode ser apagado nem editado. A cada hora, o lote é selado com a assinatura digital da empresa (e-CNPJ) e com carimbo do tempo oficial.
  > - **Guarda:** **5 anos**, em cofre que não permite apagar, em dois provedores diferentes. A chave do cofre exige duas pessoas (diretor e TI).
  > - **Verificação:** diária. Se a trilha estiver quebrada, é incidente grave, tratado na hora.
  > - **Relatórios:** relatório mensal à diretoria. Em disputa (cliente, fornecedor, trabalhista), o sistema gera o **pacote de evidência** do caso.
  > - **"Minha trilha":** cada colaborador pode ver o próprio registro.
  > - **Monitoramento:** **nenhum monitoramento de colaborador é ligado antes de todos assinarem o termo de ciência.**
  > - **E-mail:** fica guardado no Google Vault (plano-D59, proposta).
  > - **Pendências do dono:** os detalhes técnicos e os provedores são as propostas plano-D56 a D58.

#### C5-PL-09 — LACUNA — Travas antifraude no pagamento: chave PIX e alçada
- **Onde entra no manual:** Parte 5.13 (alçadas) e P23 (pagamento ao fornecedor).
- **O que os documentos dizem:**
  - Plano 02, FI-06 (`:30`): chave PIX nova ou alterada fica 24 h em quarentena. A confirmação vem por **canal diferente** do usado no pedido. O titular da chave tem de ser o mesmo CNPJ do fornecedor, e há dupla checagem Compras + Financeiro.
  - Plano 02, FI-07 (`:31`): a alçada vale sobre o total da ordem de compra e sobre a soma do dia por fornecedor.
  - Plano 15 (`:22`, `:34`): F-03, "alçada burlável por divisão", foi achado em 15.250 cenários simulados; F-15 é o "golpe da troca de chave PIX".
  - No manual, "DICT" e "canal diferente" têm 0 ocorrências.
- **Texto pronto para colar** (5.13 e P23):
  > **Troca de chave PIX do fornecedor.** Chave nova ou alterada fica **24 h em quarentena**. A confirmação é feita por um **canal diferente** do que pediu a troca: telefone já cadastrado, e-mail corporativo ou vídeo, nunca o mesmo WhatsApp. O titular da chave, consultado no banco, tem de ser o mesmo CNPJ e razão social do fornecedor. Compras e Financeiro conferem, cada um por si.
  >
  > **Alçada não se divide.** A aprovação vale sobre o **total da ordem de compra** (todas as parcelas) **e** sobre a soma dos pagamentos ao mesmo fornecedor no mesmo dia. Dividir o pagamento não escapa da aprovação. Recusar pagamento exige motivo. O aprovador tem substituto nas ausências. A regra vale para PIX, boleto e vale. O valor da faixa é decisão do dono (no Bitrix era R$ 3.000; no Finance construído, R$ 5.000).

#### C5-PL-10 — CONTRADIÇÃO — Quem envia o comprovante de pagamento ao fornecedor
- **Onde entra no manual:** P23 (`MANUAL:635`).
- **O que os documentos dizem:**
  - Plano 02, FI-15 (`:39`): o comprovante sai **uma vez só**, pelo **Finance**, no canal padrão do cadastro do fornecedor; o Supply não reenvia.
  - O manual diz que o "Supply envia o comprovante ao fornecedor pelo Zapp".
- **Texto pronto para colar:**
  > O comprovante é enviado **uma única vez, pelo Finance** (via Zapp), no canal padrão do cadastro do fornecedor. O Supply vê o comprovante na ordem de compra, mas não reenvia, para o fornecedor não receber duas versões.

#### C5-PL-11 — MELHORIA — Efeitos de cancelamento, alteração e devolução (Parte 3.9)
- **Onde entra no manual:** Parte 3.9 (variações, `MANUAL:698–717`). Hoje o evento aparece só na tabela de integrações (`MANUAL:4191`, [A CONSTRUIR]).
- **O que os documentos dizem:**
  - Plano 02: FI-47 (`:122`), FI-57 (`:182`), FI-54 (`:172`).
  - Plano 09: FA-12 (`:47`), FA-13 (`:49`), FA-14 (`:63`).
  - Plano 15: F-10, F-11 e F-20 (`:29–30`, `:39`).
  - Plano 15, F-30 (`:49`): produto sem grupo de produção não trava o pedido.
- **Texto pronto para colar:**
  > **Pedido cancelado.** O Champions registra **em que fase** o pedido foi cancelado e os custos já gastos. Cada sistema reage:
  > - **Finance:** cancela NF e boleto, estorna a entrada e cancela pagamentos ainda não feitos; o que já foi pago vira perda registrada.
  > - **Fast:** cancela o trabalho de gravação, registra o custo já gasto e a sobra de material.
  > - **Design, Supply, Estoki e Loggi:** encerram o que estava aberto.
  >
  > **Sinal do cliente.** Devolver o sinal exige aprovação do Financeiro. Depois que a compra foi feita, a devolução só sai por exceção do gestor, como **crédito** para o próximo pedido.
  >
  > **Pedido alterado** (quantidade, cor, prazo, endereço): o orçamento trava na formalização. Qualquer mudança vira **pedido de mudança**, com o mesmo número e nova versão, e cada sistema recebe só o que mudou.
  >
  > **Gravação redirecionada.** O supervisor da gravação pode mandar o trabalho para uma gravadora terceirizada; o custo é recalculado.
  >
  > **Cliente pagou em dobro ou a mais.** O valor vira **crédito em conta** (padrão) ou estorno aprovado pelo Financeiro.
  >
  > **Produto sem grupo de produção.** O pedido não trava: o produto entra como "Pronta Entrega Liso – a confirmar", e o comprador é avisado.

#### C5-PL-12 — LACUNA — Regras do Zapp: classes de mensagem, número do vendedor e falha do Fator X
- **Onde entra no manual:** ficha do Zapp Web V2 (`MANUAL:1664+`), 5.11 (horários), P05 e Parte 5.10.
- **O que os documentos dizem:**
  - Plano 10, `docs/claude-planos-10-Zapp_Web_V2.md`:
    - ZA-01 (`:15`): classes transacional, marketing e interna. Mensagem transacional não é bloqueada pelo opt-out de marketing.
    - ZA-07 (`:21`): opt-out central. "Não me mande nada" bloqueia tudo, por decisão de uma pessoa.
    - ZA-22(+) (`:66`): Fator X fora do ar → mensagem fixa e fila para humano.
    - ZA-24 (`:82`): ciclo de vida do número do vendedor (detalhe no texto abaixo).
    - ZA-26 (`:94`): portar a linha 44 do Whatcrm antes de desligar.
  - Plano 17, R-06/R-08/R-09 (`:41–44`): a Lia e o bot de vale só respondem a colaborador ativo, identificado.
  - Plano 15, F-14 (`:33`): boleto tratado como marketing atrasava cobrança.
  - No manual, "aquecimento/warmup", "banimento", "roubo" e "canal padrão" têm 0 ocorrências. O opt-out só aparece em campanhas (`MANUAL:1698`, `:3305`).
- **Texto pronto para colar:**
  > **Três tipos de mensagem.**
  > - **Transacional:** proposta, boleto, NF, comprovante, status do pedido.
  > - **Marketing:** campanhas e cadências.
  > - **Interna:** entre colaboradores.
  >
  > O **descadastro (opt-out) só bloqueia marketing**: o cliente que pediu para não receber propaganda continua recebendo o boleto e o status do pedido. Se ele pedir "não me mande nada", o bloqueio total é decidido por uma pessoa e registrado.
  >
  > **Número do vendedor.** Cada vendedor tem um número (plano-D7). Regras do ciclo de vida:
  > - **Número novo:** passa por um período de **aquecimento** em que só envia mensagens transacionais.
  > - **Número desconectado:** alerta ao responsável e à TI após 10 min.
  > - **Número banido ou perdido:** as cadências pausam e as conversas vão para a **linha do setor**.
  > - **Perda ou roubo do aparelho:** a TI derruba a sessão na hora.
  > - **Vendedor desligado:** o número passa para a linha do setor.
  > - **Linha antiga do Whatcrm (44):** é portada para o Zapp antes de ser desligada.
  > - Pendência do dono: em nome de quem fica o chip (CNPJ ou CPF) e quando usar a API oficial (plano-D28).
  >
  > **Fator X fora do ar.** O cliente recebe uma mensagem fixa (no máximo 1 vez por hora) e a conversa vai para a fila humana. Nada se perde.
  >
  > **Bots internos (Lia, vale).** Só respondem a **colaborador ativo** no DP V3, com o papel certo (Financeiro ou Diretoria para a Lia). Cada resposta fica registrada.

#### C5-PL-13 — MELHORIA — Crédito do cliente e crédito com fornecedor
- **Onde entra no manual:** P16 (análise de crédito) e P23/P41 (pagamentos).
- **O que os documentos dizem:**
  - Plano 02, FI-04 (`:23`): crédito só é aprovado com as 3 consultas registradas (Receita, Escavador e consulta financeira).
  - Plano 17, R-26/D33 (`:60`): um contrato só de consulta restritiva, no Finance, usado pelos outros sistemas.
  - Plano 02, FI-63 (`:200`) e plano 24, SPA 1752 (`:347–357`): crédito com fornecedor, por exemplo saldo de devolução na XBZ. "Saldo credor" e "crédito do fornecedor" têm 0 ocorrências no manual.
- **Texto pronto para colar:**
  > **P16:** o crédito só é aprovado com as **3 consultas registradas no pedido** (Receita, Escavador e consulta financeira). A consulta restritiva (Serasa/SPC) é um contrato único do Finance, usado pelos outros sistemas.
  >
  > **Crédito com fornecedor:** devolução aceita pelo fornecedor vira **saldo a favor da Promo** no cadastro dele. O Finance abate esse saldo da próxima ordem de compra daquele fornecedor; no Bitrix, era o SPA 1752 "Créditos | Fornecedores".

#### C5-PL-14 — DIVERGÊNCIA HISTÓRICA — Trechos dos planos superados por decisões posteriores (não copiar para o manual)
- **Onde entra no manual:** Parte 10.3 (avisos), só como nota. Nenhum destes trechos é erro do manual.
- **O que os documentos dizem:**
  - **Prazo do boleto.** Plano 02, FI-21 (`:50`): 21/28 dias. Vale a **RN-10** (14 dias).
  - **Peça piloto.** Plano 09, FA-05 (`:18`): obrigatória em todo trabalho. Vale a **RN-12**, que define quando ela se aplica.
  - **Cadastro do fornecedor.** Plano 02, FI-42 (`:81`): mestre no Supply. Vale a **DD-03** (Singu), que supera também a plano-D34.
  - **Manuseio.** Plano 09, FA-08 (`:21`): "dono a decidir". Já decidido pela **plano-D32** (Fast).
  - **Histórico do Zapp.** Plano 10, ZA-25 (`:85`) e plano 17, R-36 (`:49`): 12 meses de mensagens, depois apagar. Conflita com o AU-18 do plano 23 (`:84`, 5 anos de trilha) e com a regra do manual de não apagar dado de atendimento (DD-14). **Recomendação:** não adotar os 12 meses sem nova decisão do dono.
  - **Migração do Bitrix.** Plano 24, §4, coluna "ação da auditoria de 25/11": 60 SPAs marcados "migrar desenho + histórico". Vale a **plano-D9/DD-02** (`MANUAL:4822`): arquivo só-leitura; migram só os cadastros (`MANUAL:1656`) e os títulos em aberto. O anexo `BITRIX24-LINHA-DO-TEMPO.md` acertou ao não copiar essa coluna.
  - **Simulação.** Os planos 15 e 17 são relatórios de simulação (45.822 e 46.000 cenários) sobre as regras **como escritas**, não sobre o código. Não provam que algo funciona; servem só como fonte das regras citadas acima.
- **Texto pronto para colar** (nota na Parte 10.3):
  > Os planos de execução de 26–27/11 (pasta Ti01, docs 02, 09, 10 e 24) ainda trazem: boleto em 21/28 dias, peça piloto sempre obrigatória, fornecedor cadastrado no Supply, manuseio sem dono, histórico do WhatsApp apagado após 12 meses e "migrar histórico" de 60 kanbans do Bitrix. **Todos foram superados** por regras posteriores do dono (RN-10, RN-12, DD-03, plano-D32, DD-14 e plano-D9/DD-02). Valem as regras do manual. A retenção de 12 meses do WhatsApp não deve ser adotada sem nova decisão do dono.


### Parte H5 — H5 — Fatia "GIFT STORE" (catálogo de produtos do Promo Gifts V4)


#### C5-GS-01 — Markup oficial do produto: 115% (×2,15) e preço sugerido ×2,50
- **Tipo:** CONTRADIÇÃO. Responde à pergunta aberta 13 da ANÁLISE ("115%, 30% ou ×1,30?", `13-O-QUE-FOI-DEFINIDO.md:221`).
- **Onde entra:** Parte 3, P07 (a fórmula "(VP + VG) × M" está no MANUAL:603, sem o valor de M); Parte 10.2, nova linha ao lado de DD-32; Comercial (Closer) e Financeiro (P16).
- **O que os documentos dizem:**
  - GS/PROJETO.md:15 e :20 dão markup 2,15× (115%) para SPOT e para a 88 Brindes.
  - GS/docs/ANALISE_EXAUSTIVA_PLANO_XBZ_vs_BD.md:182 diz: "Markup padrão 30% (sugestão) → 115% (já configurado = padrão da empresa)".
  - GS/docs/RELATORIO_VALIDACAO_METAL.md:31-32 dá `sale_price = custo × 2,15` e `suggested_price = custo × 2,50`, conferido em 58 de 58 produtos (:119).
  - GS/docs/DOC_SISTEMA_PRECOS_GRAVACAO_v5_FINAL.md registra 59 configurações de gravação a 115%.
  - O 30% e o ×1,30 da pergunta 13 vêm do plano XBZ e foram **substituídos** pelo 115% no mesmo documento (:182).
- **Texto pronto para colar (P07 / 10.2):**
  > **Markup do produto (registro histórico, a confirmar pelo dono):** desde jan/2026, o catálogo usa markup de **115%**: preço de venda = custo do fornecedor × **2,15**. É o mesmo fator da gravação. O banco também guarda um **preço sugerido** = custo × **2,50**. O "30%" que aparece em planos antigos foi trocado pelo 115% no próprio plano. A margem mínima de 2× (venda abaixo disso pede o diretor comercial) fica abaixo do markup padrão: o vendedor tem espaço de desconto entre ×2,15 e ×2,0. Decisão pendente: confirmar 115% como markup oficial, para todos os fornecedores ou por fornecedor (`suppliers.default_markup_percent`).

#### C5-GS-02 — Preço da gravação: piso de R$ 1,50, multicor por tabela e setup por cor
- **Tipo:** LACUNA. Também resolve a pergunta 14 da ANÁLISE ("20%/25% ou 10%/15%?").
- **Onde entra:** P07 (bloco "Preço da gravação", MANUAL:603); dossiê do Gifts §3.3; Parte 10.2.
- **O que os documentos dizem:**
  - GS/docs/DOC_REFERENCIA_TECNICAS_SQUEEZE_METAL_COMPLETA.md:460-530: na serigrafia em metal, a 2ª cor sai **−20%** e a 3ª **−25%**, com **piso de R$ 1,50 por unidade**. Em :270, fator de segurança 1,25 sobre o custo de referência da tabela da SPOT. Em :370, o Pink pediu "curva suave" entre faixas.
  - GS/PROJETO.md:38: UV digital em plástico tem preço igual ao do metal −20%, com multicor de **2ª cor −10% e 3ª −15%**, "criadas e aprovadas 11/02/2026".
  - GS/docs/DOC_AJUSTES_PRECIFICACAO_GRAVACAO_METAL_20260209.md:
    - :62-75: setup = faturamento mínimo, valor de custo que também recebe markup e é multiplicado pelo nº de cores na serigrafia;
    - :326: "markup aplicado apenas no momento da venda, nunca armazenado";
    - :330: o setup é definido manualmente pelo Pink.
  - Busca no MANUAL e em `anexos/` por "1,50", "multicor" e "2ª cor": nenhuma regra de preço. Só a ficha técnica de UV multicor e a gravadora externa a R$ 1,50 por nome (`anexos/FICHAS-POR-TECNICA.md:2623`).
- **Texto pronto para colar (P07):**
  > **Regras de preço da gravação que o Gifts aplica (tabelas aprovadas em fev/2026):** (1) **piso de R$ 1,50 por unidade** gravada: nenhuma faixa cobra menos; (2) **desconto por cor adicional depende da tabela**: serigrafia em metal dá 2ª cor −20% e 3ª −25%; UV digital em plástico dá 2ª −10% e 3ª −15% (o UV em plástico custa o do metal −20%); (3) na serigrafia, o **setup (faturamento mínimo) é por cor** e recebe o mesmo markup ×2,15; (4) o markup é aplicado na hora do orçamento e não é gravado no preço de custo; (5) o valor de setup de cada tabela é definido à mão por quem aprova as tabelas de gravação (hoje, o dono). Referência de custo: tabela de personalização da SPOT.

#### C5-GS-03 — Código interno do produto de fev/2026 (57360-9.1) contra a R1 (CTP-0001-AZR)
- **Tipo:** DIVERGÊNCIA HISTÓRICA. Vale a R1 de 03–04/12.
- **Onde entra:** dossiê do Gifts §2 (R1); Parte 10.1 (registro de decisão).
- **O que os documentos dizem:**
  - GS/docs/DOC_SISTEMA_SKU_INTERNO_IMPLEMENTADO.md:20-45 define o formato `REFERÊNCIA-CÓDIGO_INTERNO_COR(-TAMANHO)`, por exemplo `57360-9.1`. O código da cor é grupo.variação, com 17 grupos.
  - Em :31, `supplier_sku` preserva o código do fornecedor.
  - Em :396, "Aprovado por: Pink".
  - A R1 da ANÁLISE (`01-REGRAS-DE-NEGOCIO.md:5-14`) adota outro formato, e a R1a diz que o código nunca muda.
- **Texto pronto para colar (dossiê Gifts, nota da R1):**
  > **Histórico:** em fev/2026 foi implantado um SKU interno no formato referência do fornecedor + código de cor interno (ex.: `57360-9.1`, cor 9.1 = grupo 9, variação 1). A R1 (03–04/12/2026) substitui esse formato pelo código Promo próprio. O código de cor "grupo.variação" continua útil como código de cor interno e não deve ser apagado. Os SKUs antigos ficam como apelido de busca, e o `supplier_sku` do fornecedor nunca muda.

#### C5-GS-04 — Fornecedor escolhido automaticamente (menor preço) contra a R2b (o vendedor escolhe)
- **Tipo:** DIVERGÊNCIA HISTÓRICA. Explica a contradição "maior estoque × menor custo" que a ANÁLISE encontrou (`00-ANALISE-CONSOLIDADA.md:68`).
- **Onde entra:** P07; dossiê do Gifts R2; P21 (Compras).
- **O que os documentos dizem:**
  - GS/docs/IMPLEMENTACAO_MULTI_FORNECEDOR_CONSOLIDADO.md:634: `get_best_supplier_for_quantity` ordena por "pode atender", depois menor custo, depois menor prazo, depois prioridade.
  - Em :1062-1100, "Regras de negócio": todos atendem → escolhe o menor preço; só alguns atendem → escolhe quem atende; ninguém atende → divide entre fornecedores ou deixa pendente. Em seguida, reserva o estoque e gera o pedido de compra.
  - Em :895-950, o gatilho garante um único `is_preferred` por variante.
  - GS/docs/README.md descreve o mesmo `is_preferred`.
  - A R2b (`01-REGRAS-DE-NEGOCIO.md:35`; DOSSIÊ:183) diz que o vendedor escolhe.
- **Texto pronto para colar (dossiê Gifts, R2):**
  > **Histórico:** o desenho de fev/2026 escolhia o fornecedor sozinho (quem tem estoque, depois o menor custo, depois o menor prazo) e reservava estoque no fornecedor ao montar o carrinho. Pela R2b, isso vira **sugestão**: o Gifts mostra o fornecedor sugerido no topo, mas quem decide é o vendedor. Reserva de estoque e pedido de compra são do Supply (P21), não do Gifts. A função `get_best_supplier_for_quantity` pode continuar como ordenação da lista.

#### C5-GS-05 — Frescor da entrada de fornecedores: frequência, limites e alarme
- **Tipo:** LACUNA.
- **Onde entra:** Parte 9.6 (Riscos); 9.5 (lista de trabalho do Gifts, item GI-23); dossiê do Gifts §6.5; P07 (o estoque que o vendedor vê).
- **O que os documentos dizem:**
  - Spot: estoque a cada 4 h (GS/docs/DOC_ESTOQUE_REPOSICAO_SISTEMA.md:578).
  - XBZ: no máximo 36 chamadas de API por dia (GS/PROJETO.md:16).
  - Asia: consulta a cada 4 h, no máximo 1 requisição por segundo, sem webhook (GS/docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_MAPEAMENTO_SUPABASE.md:994-995).
  - Plano XBZ (GS/docs/PLANO_IMPLEMENTACAO_XBZ_10_FASES.md):
    - :207-208: `sync_interval_minutes` 240, horário 03:00;
    - :1385: pausar se a taxa de erro passar de 5%;
    - :1449-1450: alertas de taxa de erro acima de 5% e de sincronia não concluída em 4 h;
    - :1539-1542: sucesso ≥ 98% e erros < 2%, medidos por dia.
  - GS/docs/ANALISE_EXAUSTIVA_PLANO_ASIA_vs_BD (93704f).md:872-874: "SPOT parou de sincronizar". Última importação em 29/01/2026, última atualização em 09/02/2026.
  - No MANUAL, a Spot parada aparece só como fato (MANUAL:1459, :3894, :4048), sem frequência esperada nem alarme.
- **Texto pronto para colar (9.6 Riscos):**
  > **Entrada de fornecedores sem alarme (reincidente).** A Spot/Stricker já tinha parado em fev/2026 (última importação 29/01, última atualização 09/02) e parou de novo em 22/06/2026. Ninguém percebeu nas duas vezes, porque não existe alarme. Frequência esperada pelos planos: Spot e Asia a cada 4 h, XBZ 1 vez por dia às 03:00 (limite de 36 chamadas por dia), Asia no máximo 1 requisição por segundo. **Regra proposta:** o Gifts avisa o responsável pelo catálogo quando um fornecedor fica mais de 2 ciclos sem atualizar, quando a sincronia não termina em 4 h ou quando mais de 5% dos itens dão erro. O estoque mostrado ao vendedor traz a hora da última atualização do fornecedor.

#### C5-GS-06 — Datas comemorativas: dono único e regras de elegibilidade
- **Tipo:** LACUNA. A DD-03 manda um dono por dado, mas hoje há 3 cópias.
- **Onde entra:** Parte 2 (tabela de fontes da verdade); dossiê do Gifts; Marketing (4.15).
- **O que os documentos dizem:**
  - GS/docs/LEVANTAMENTO_EXAUSTIVO_DATAS_COMEMORATIVAS_COMPLETO.md:41-75 e :645-730 trazem 40 datas e 45 regras (RN-01..45).
  - O admin associa grupos de cor a cada data (ARQ-01, :41). Um produto é elegível pela cor da variante.
  - Exclusões manuais por produto ou por variante, com motivo obrigatório (:55-57).
  - Janela de campanha: 30 dias antes (:67, :101). O doc anterior dizia 15 (GS/docs/ANALISE_EXAUSTIVA_DATAS_COMEMORATIVAS.md:21).
  - No ecossistema há 3 implementações: Gifts (edge `commemorative-dates`, DOSSIÊ:310), Promo Brindes V1 (`src/lib/commemorativeDates.ts`) e Brindes Sicoob V2 (edge `commemorative-dates`). A Parte 2 do MANUAL não diz quem é o dono.
- **Texto pronto para colar (Parte 2):**
  > **Datas comemorativas** (calendário + quais produtos servem para cada data): dono = **Promo Gifts V4**. Regra: cada data tem suas cores; o produto entra sozinho na data pela cor da variante, e quem cuida do catálogo pode excluir um produto ou uma cor com motivo registrado. A campanha começa **30 dias antes** da data. Sites (Promo Brindes V1, Brindes Sicoob V2) e Marketing **leem** do Gifts e não mantêm lista própria.

#### C5-GS-07 — Configuração por categoria: quantidade mínima, técnica padrão e público
- **Tipo:** LACUNA. Não é a R8d, que é o mínimo por técnica.
- **Onde entra:** P07; dossiê do Gifts R5/R8/R9 (modelo de gravação por categoria).
- **O que os documentos dizem:**
  - GS/docs/SESSAO_2026-01-23_CONFIG_CATEGORIAS.md:44-51 e :62-72: cada categoria recebe quantidade mínima (Canetas Premium 50, Sacochila 50), técnica padrão, áreas, públicos-alvo e datas.
  - GS/docs/SESSAO_2026-01-24_ANALISE_ESCRITORIO.md:195: Blocos com mínimo de 100 ("correto para blocos"). No mesmo documento, o Pink rejeitou públicos e datas sugeridos para Cadernetas.
  - O MANUAL e o DOSSIÊ só têm o mínimo por técnica (DOSSIÊ:170, :605).
- **Texto pronto para colar (P07):**
  > **Quantidade mínima do produto:** além do mínimo da técnica (R8d), cada categoria tem um **mínimo de venda** (ex.: canetas premium, sacochilas e agendas/cadernetas: 50; blocos: 100). O orçamento usa o **maior** dos dois. A categoria também traz a técnica de gravação padrão, as áreas de gravação e o público sugerido. A configuração é feita por quem cuida do catálogo e aprovada pelo dono, categoria por categoria.

#### C5-GS-08 — Quem cuida do catálogo e como se trabalha nele
- **Tipo:** LACUNA. O MANUAL deixa "Produtos/Compras (catálogo e gravação); dono formal NÃO VERIFICADO" (MANUAL:1416) e cita "time de Produtos" (MANUAL:1408), mas não há departamento ou cargo na Parte 4 ou 5.
- **Onde entra:** Parte 4 (novo item "Catálogo e Produtos" em 4.15 ou 4.6); Parte 5 (cargo); Parte 10.2.
- **O que os documentos dizem:**
  - GS/PROJETO.md:57: "REGRA CRÍTICA": nenhuma mudança no banco sem aprovação explícita do Pink.
  - GS/PROJETO.md:74: fluxo analisar → documentar → propor → esperar OK → executar.
  - GS/PROJETO.md:78: relatório Excel padrão de 8 abas ao fechar cada categoria.
  - GS/PROJETO.md:20 e :48: 88 Brindes em entrada, sem API, importação manual.
  - GS/docs/IMPLEMENTACAO_ORDEM_EXECUCAO.md: um fornecedor novo é cadastrado em `suppliers` e depois tem os campos mapeados em `supplier_field_mappings`.
  - GS/docs/AUDITORIA_PRODUCT_IMAGES_REAL.md:617: "nenhum script será executado sem aprovação explícita do Pink".
  - Pergunta 23 da ANÁLISE: "quem aprova os modelos de gravação?".
  - O DOSSIÊ trata a 88 Brindes como "fora de escopo".
- **Texto pronto para colar (Parte 4):**
  > **Catálogo e Produtos** (sem departamento no Bitrix). **Dono do processo:** a definir pelo dono. Hoje quem decide é o próprio dono, com o Claude executando. **Sistema:** Promo Gifts V4. **O que faz:** configura categoria por categoria (técnica padrão, áreas, mínimo, público, datas); aprova tabelas de gravação e setup; corrige cadastro (R3b); trata "sumiu do fornecedor" (R4a); faz a entrada de fornecedor novo (cadastro em `suppliers`, mapa de campos; fornecedor sem API, como a 88 Brindes, entra por importação manual com validade de preço — R5). **Regra:** nada muda no catálogo de produção sem proposta escrita e OK do dono; cada categoria concluída gera um relatório padrão para conferência.

#### C5-GS-09 — Catálogo de produtos do Bitrix fora do de-para
- **Tipo:** DIVERGÊNCIA HISTÓRICA e LACUNA no de-para.
- **Onde entra:** Parte 8.2 (De → para); 8.4 (pontes a desligar).
- **O que os documentos dizem:**
  - GS/PROJETO.md:50: "Bitrix24 sync expansion: ~2,469 products still missing from CRM".
  - GS/PROJETO.md:67: as fotos iam para campos nativos do produto no Bitrix.
  - GS/PROJETO.md:92: fornecedores com ID de empresa no Bitrix.
  - As categorias tinham `bitrix_id` (GS/docs/MAPEAMENTO_categories.md; GS/docs/MAPEAMENTO_category_sync_log.md).
  - A tabela 8.2 do MANUAL (:4472-4499) não tem linha para produtos e catálogo.
- **Texto pronto para colar (8.2, nova linha):**
  > | Catálogo de produtos do CRM (produtos, categorias, cores, fotos; ~2.469 produtos nunca enviados) | **Promo Gifts V4** (dono do produto, DD-03). A sincronia Gifts → Bitrix planejada em jan–fev/2026 **não deve ser retomada** (DD-02) | P07 |

#### C5-GS-10 — Embalagem "não sabemos" quando falta prova
- **Tipo:** MELHORIA. Evidência para a pergunta 15 da ANÁLISE ("4.223 XBZ com caixa de presente sem prova").
- **Onde entra:** dossiê do Gifts (R5/R9); P07; P33 (Manuseio).
- **O que os documentos dizem:**
  - GS/docs/DOC_CLASSIFICACAO_UNIVERSAL_EMBALAGEM.md:276-305: `packing_classification` = commercial (vem com caixa), protective (só polybag), none, ou **NULL quando não dá para saber**.
  - Com NULL, o cadastro é preenchido à mão, o produto entra no relatório de incompletos e o vendedor confere com o fornecedor.
  - Com protective, o sistema sugere embalagem compatível e o preço muda.
  - A XBZ não tem campo de embalagem (:47-53).
- **Texto pronto para colar (dossiê Gifts / P07):**
  > **Embalagem do produto:** quando o fornecedor não informa, o Gifts marca "não informado", nunca "com caixa". Produto "não informado" aparece na lista de cadastro incompleto, e o vendedor confirma com o fornecedor antes de prometer caixa ao cliente. Produto que vem só com saquinho plástico mostra as embalagens opcionais e o preço delas.

#### C5-GS-11 — Foto principal: os documentos antigos se contradizem
- **Tipo:** CONTRADIÇÃO. Evidência para a pergunta 16 da ANÁLISE ("foto principal: `set` ou `main`?").
- **Onde entra:** dossiê do Gifts (R3/R6, cadastro); P07 (vitrine e orçamento).
- **O que os documentos dizem:**
  - GS/docs/DOC_PROCESSO_IMPORTACAO_IMAGENS.md:347-359: "Cada produto DEVE ter pelo menos 1 imagem `main`". Cada cor tem sua foto principal.
  - GS/docs/BRIEFING_LOVABLE_IMAGENS_v2.md:238-253: exatamente 1 imagem principal por produto, e em ~97% dela é a foto `set` (todas as cores juntas), "intencional — o fornecedor define o MainImage assim".
- **Texto pronto para colar (dossiê Gifts):**
  > **Foto principal (decisão pendente do dono, pergunta 16):** hoje a capa de ~97% dos produtos Spot é a foto com todas as cores juntas (`set`), herdada do fornecedor. Recomendação: capa do produto = `set` (mostra a variedade na vitrine); ao escolher a cor no orçamento e na proposta, usa a foto `main` daquela cor. Cada produto tem uma única capa.

#### C5-GS-12 — Padrão de conteúdo do produto: descrição, categoria principal e perguntas frequentes
- **Tipo:** MELHORIA. Complementa a R3b, que trata de quem vence na correção, mas não do padrão do texto.
- **Onde entra:** dossiê do Gifts (R3b); Marketing (4.15).
- **O que os documentos dizem:**
  - GS/docs/FERRAMENTAS_VENDAS_COPYWRITING.md:2-19: descrições reescritas por IA com técnicas de copywriting (FAB, AIDA e outras), pela edge `generate-ai-description` (GS/docs/index.ts, 01/02/2026).
  - GS/docs/DOC_product_category_assignments_MAPEADO_SPOT.md:215-240: cada produto tem **exatamente 1 categoria principal**, vinda do fornecedor. As secundárias são manuais.
  - GS/docs/DOC_product_faqs_MAPEADO_SPOT.md:620-645: perguntas frequentes no escopo do produto, da categoria ou geral.
  - Busca no MANUAL e no DOSSIÊ por "copywriting" e "descrição do produto": nada.
- **Texto pronto para colar (dossiê Gifts, R3):**
  > **Padrão do conteúdo do produto:** descrição comercial gerada por IA a partir da ficha do fornecedor (estrutura característica → vantagem → benefício), revisada por quem cuida do catálogo; depois de revisada, vale a da Promo (R3b). Todo produto tem **uma** categoria principal e pode ter categorias extras, postas à mão. Perguntas frequentes podem valer para um produto, para uma categoria inteira ou para todo o catálogo.

#### C5-GS-13 — Produto ligado à "categoria do cliente" pela cor (ex.: verde → Sicoob, Sicredi, Unimed)
- **Tipo:** MELHORIA. Evidência para a pergunta 12 da ANÁLISE ("paletas por cliente").
- **Onde entra:** dossiê do Gifts R6; sistema Brindes Sicoob V2; P07.
- **O que os documentos dizem:**
  - GS/docs/DOC_SISTEMA_AUTO_LINK_COR_CATEGORIA.md:1-30 (31/01/2026): o gatilho `trg_auto_link_variant_color` liga sozinho o produto com variante verde às categorias de cliente SICOOB, SICREDI e UNIMED, pela tabela `category_colors`. Antes, o vínculo era manual (5 a 10 minutos por produto).
  - Não há paleta por cliente no MANUAL nem em `sistemas/Brindes_Sicoob_V2.md`, que só tem `analyze-logo-colors`.
- **Texto pronto para colar (dossiê Gifts, R6):**
  > **Paleta por cliente:** um cliente com cor de marca (ex.: cooperativas em verde) tem uma paleta cadastrada no Gifts. Todo produto com variante numa cor da paleta aparece sozinho na vitrine daquele cliente (portal Sicoob, filtro no orçamento), sem vínculo manual. A paleta é mantida por quem cuida do catálogo.

#### C5-GS-14 — Chaves e tokens em texto nos documentos do acervo
- **Tipo:** MELHORIA (risco). Liga-se à pergunta 24 da ANÁLISE ("trocar as chaves expostas nos documentos da rede") e à DD-23.
- **Onde entra:** Parte 9.6 (Riscos).
- **O que os documentos dizem:**
  - Possível segredo (chave de API, token ou chave do Supabase; parte pode ser chave pública "anon" — conferir) em:
    - GS/PROJETO.md;
    - GS/docs/ANALISE_COMPLETA_API_SPOT_vs_TABELA.md;
    - API_SPOT_STRICKER_DOCUMENTACAO_COMPLETA.md;
    - BRIEFING_LOVABLE_FRONTEND_COMPLETO.md;
    - MAPEAMENTO_EXAUSTIVO_DEFINITIVO_SPOT_SUPABASE.md;
    - MAPEAMENTO_COMPLETO_PRODUCTS_132_COLUNAS.md;
    - PROMPT_CONTINUACAO_CLASSIFY_CATEGORIAS.md;
    - GUIA_REIMPORTACAO_SPOT_COMPLETA.md;
    - PROMPT_CONTINUACAO_XBZ_COMPLETO_v2.md;
    - MANUAL_IMPORTACAO_IMAGENS_SPOT_v3.docx;
    - SESSAO_2026-01-23_CONFIG_CATEGORIAS.md (chave de serviço do Supabase);
    - IMPLEMENTACAO_MULTI_FORNECEDOR_CONSOLIDADO.md.
  - GS/docs/CREDENCIAIS_ACESSO_COMPLETO.md é um arquivo de credenciais e não foi aberto.
  - Nenhum valor foi copiado.
- **Texto pronto para colar (9.6):**
  > **Segredos dentro do Acervo de IA.** A cópia local dos projetos do Claude (`~/Acervo-IA/projetos-claude/Ti01/GIFT STORE/`) guarda em texto chaves da SPOT, da XBZ e do Supabase (inclusive a chave de serviço) e um token do Cloudflare, em 13 arquivos. Trocar essas chaves vale também para esta cópia, não só para a pasta da rede. Depois da troca, marcar no acervo que os valores estão vencidos.

#### C5-GS-15 — Prazo de produção por técnica que o vendedor vê
- **Tipo:** MELHORIA.
- **Onde entra:** Parte 3.10 (linha do tempo); P07.
- **O que os documentos dizem:**
  - GS/docs/DOC_SISTEMA_GRAVACAO_LOVABLE.md:363-382: as 16 técnicas têm `tempo_producao_dias` (dias úteis), mostrado na tela do orçamento (:1552-1554). Os valores:
    - laser UV e CO2: 3;
    - maioria: 5;
    - decalque e emborrachado: 10;
    - heat transfer: 15.
  - A tabela também diz se a técnica cobra por cor ou por área e qual setup usa (fotolito, clichê, matriz).
  - O MANUAL 3.10 usa "Dia 6–Dia 12" genérico, e a busca por `tempo_producao` no MANUAL não acha nada.
- **Texto pronto para colar (3.10):**
  > O prazo de gravação mostrado ao vendedor no orçamento vem do cadastro de cada técnica no Gifts (`tempo_producao_dias`, dias úteis): laser UV/CO2 3 dias; a maioria das técnicas 5; decalque e emborrachado 10; heat transfer 15. Esses valores são de cadastro (2026) e **não** medição real. O Fast deve devolver o tempo real por técnica para corrigir o cadastro.


### Parte H6 — C5-H6 — Fornecedores, catálogo e gravação (18 projetos do Acervo-IA, conta Ti01)


#### C5-CT-01 — Markup padrão de 50% no catálogo × margem mínima de 2× o custo

- **Tipo:** CONTRADIÇÃO
- **Onde entra:**
  - Parte 3, P07 "Montar o orçamento" (Comercial, cargo Closer);
  - Parte 6, ficha do Promo Gifts V4 (linha "Gravação: técnicas e preço");
  - Parte 10.2 (pendente).
- **O que o documento diz:**
  - `ANALISE IMPORTAÇÃO - SÓ MARCAS/docs/AUDITORIA_IMPORTACAO_SO_MARCAS_26-02-2026.md:57-59`: "sale_price = cost_price × 1.5 (markup 50%)" e "O markup de 50% vem do campo `suppliers.default_markup_percent = 50.0`. Aplicado consistentemente." Na linha 261 a auditoria marca isso como "Conforme".
  - `HIGIENIZAÇÃO BANCO DE DADOS - PRODUTOS/docs/mapeamento_banco_dados.docx:92-98`: o preço aparece em 4 lugares sem fonte única. A recomendação é tirar o custo de `variant_supplier_sources` e calcular a venda por `markup_configurations`, que tem só 2 linhas (`IMAGENS - SPOT - FASE 02/docs/ETAPA_01_INVENTARIO_PROCESSOS (ef8684).md`, tabela de volumes).
  - O manual (linha 603) diz: "venda abaixo de 2× o custo do fornecedor precisa de aprovação do diretor comercial" (V5-13, "confirmar com o dono"). O dossiê do Gifts (`sistemas/Promo_Gifts_V4.md:105`) só cita o campo `default_markup_percent`, sem o valor.
- **Conferência:** `grep -c -i markup` no manual dá 2 ocorrências, ambas sem valor de M.
- **Texto pronto para colar** (P07, depois da frase da margem mínima):
  > **Markup padrão do catálogo × margem mínima (CONFLITO, Parte 10):** o Gifts grava hoje um preço de venda sugerido = custo × 1,5 (markup de 50% no cadastro do fornecedor, `suppliers.default_markup_percent`; auditoria Só Marcas de 26/02/2026). Isso fica abaixo da margem mínima de 2× o custo (V5-13). Com esse padrão, todo orçamento que use o preço sugerido cairia na aprovação do diretor comercial. Decisão do dono: qual é o "M" padrão por fornecedor ou por categoria, e se o preço sugerido do catálogo deve nascer já em 2×. Enquanto não houver decisão, o vendedor não usa o "preço sugerido" do catálogo como preço final.

#### C5-CT-02 — Unidade que fatura e UF fiscal do fornecedor

- **Tipo:** LACUNA
- **Onde entra:**
  - Parte 2.1, linha "Produtos" (fornecedores do produto);
  - P07 (preço);
  - P21 (cotação);
  - P26 (modal e cotação de frete);
  - departamento Compras (4.6), cargo Analista/Coordenador de Compras;
  - DD-03 (o Gifts é o dono do produto).
- **O que o documento diz:**
  - `API - ASIA IMPORT/docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA.docx:362`: `"origem_faturamento": "SP" // SP ou SC (impacta ICMS)`. Nas linhas 440-443, 56% dos produtos saem pela filial de São Paulo e 44% pela matriz em SC. A nota fiscal sai pela unidade indicada, e isso muda o prazo e o frete.
  - `API - SÓ MARCAS/docs/ANALISE_EXAUSTIVA_API_SO_MARCAS_BD.md:75,107`: "O parâmetro `estado` é obrigatório e define a tributação" (SP, RJ, MG ou GO). Nas linhas 101-103 e 125-127, a API devolve 4 preços: com ou sem gravação × com ou sem impostos. A análise recomenda usar "com gravação com impostos" como preço final.
  - `ANALISE IMPORTAÇÃO - SÓ MARCAS/docs/AUDITORIA_IMPORTACAO_SO_MARCAS_26-02-2026.md`: a UF de referência tributária (`tax_reference_state`) não é gravada no catálogo.
- **Conferência:** `grep -i -E 'origem de faturamento|Santa Catarina|UF fiscal'` no manual, em `sistemas/` e em `anexos/` não acha nada. A linha 330 do manual só diz que o NCM fica no Gifts e a regra fiscal no Finance.
- **Texto pronto para colar** (Parte 2.1, observação da linha "Produtos"; repetir em P21):
  > **Origem do faturamento do fornecedor:** o mesmo produto pode ser faturado por unidades diferentes do fornecedor (ex.: Asia Import fatura por SP ou por SC; a Só Marcas devolve preço diferente para cada UF de referência). A unidade que fatura muda ICMS, prazo e frete. O Gifts guarda, por produto e fornecedor, a unidade que fatura e a UF usada no preço. O Supply mostra isso na cotação (P21), e o Loggi usa a cidade de origem certa ao cotar a coleta (P26). A regra de imposto continua no Finance. Quando o fornecedor dá preço "com impostos", o Gifts registra para qual UF o preço vale.

#### C5-CT-03 — Quantidade mínima de compra do fornecedor e embalagem de venda

- **Tipo:** LACUNA
- **Onde entra:**
  - P07 (o Gifts confere o mínimo);
  - P21 e P22 (Compras);
  - Parte 2.1, linha "Produtos" (hoje só cita "quantidade mínima por técnica").
- **O que o documento diz:**
  - `ANALISE IMPORTAÇÃO - SÓ MARCAS/docs/AUDITORIA_IMPORTACAO_SO_MARCAS_26-02-2026.md:140-155,294`: o mínimo sugerido pelo fornecedor é de 50 em vários SKUs. Mesmo assim, "501 produtos podem receber pedidos com quantidade 1 quando o mínimo real é 50 ou mais".
  - `PONTUAL - UNIÃO BRINDES - RASPAGEM SITE/docs/uniao_import_produtos.json`: os campos `CAIXAPEQ`/`CAIXAGRANDE` mostram que o fornecedor vende em múltiplos de caixa (ex.: 1 e 200).
  - `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/FONTES_DE_INFORMACAO_PROMO_BRINDES.md` §2.1: a SPOT traz `Multiplier`, `BoxQuantity` e 5 faixas de preço por quantidade (`MinQt1..5`).
- **Conferência:**
  - No manual, "quantidade mínima" aparece 2 vezes: linha 317 (por técnica) e linha 2989 (vitrine).
  - "pedido mínimo" aparece 0 vezes no manual e nos dossiês.
  - O dossiê do Gifts, nas linhas 167-170, diz que o mínimo por técnica (R8d) "ainda não existe no banco".
- **Texto pronto para colar** (P07):
  > **Mínimo e múltiplo do fornecedor:** além do mínimo por técnica (R8d), cada produto tem o mínimo de compra do fornecedor e o múltiplo de venda (caixa). O Gifts guarda os dois por fornecedor e avisa no orçamento quando a quantidade fica abaixo do mínimo ou fora do múltiplo. O Supply arredonda a quantidade a comprar (vendida +2%/+3%) para o múltiplo do fornecedor e mostra a sobra. Hoje 501 produtos da Só Marcas estão com mínimo 1 no catálogo, contra 3 a 100 no fornecedor.

#### C5-CT-04 — Quinto caminho: o fornecedor do produto grava (e aprova maquete)

- **Tipo:** LACUNA
- **Onde entra:**
  - Parte 3, "Regra dos quatro caminhos do produto" (linhas 543-550);
  - P20 (Fechamento da O.S., cargo Arte-finalista; Compras aprova);
  - P22 e P24 (Compras);
  - departamento 4.5 Artes – Fechamento e 4.6 Compras;
  - Parte 10.2 (quem aprova a maquete do fornecedor).
- **O que o documento diz:**
  - `API - SPOT V2/docs/API_SPOT_STRICKER_v2_1.md`:
    - linhas 339-340: na linha `PRINT`, "Arte depois — estoque reservado 15 dias úteis";
    - linhas 398-399: status `WAITING_ART_WORK` ("prazo: 15 dias úteis!") e `PENDING_MOCKUP_APPROVAL` ("Aprovar/reprovar via ApproveMockup");
    - linha 374: `internalReference` "DEVE ser único";
    - linhas 652-653: metas de "Aprovação maquete < 24h; > 48h → notificar" e "Taxa reprovação maquetes < 20%".
  - `API - SPOT (019bc6ae)/docs/INVENTARIO_GRAVACAO_PRECOS_SPOT.md:464-468`: a cobrança é por cor em tampografia, silk e transfer, e o bordado é "sempre sob consulta". A linha 21 mostra 40 tabelas "sob consulta" (13,8%).
  - `API - SÓ MARCAS/docs/ANALISE_EXAUSTIVA_API_SO_MARCAS_BD.md:101-103`: preço "com gravação" fornecido pelo próprio fornecedor.
  - `XBZ - MCP - V1/docs/INTEGRACAO_API_XBZ_COMPLETA.md:329-336`: o pedido só pode ser cancelado enquanto está "emitido", "aguardando aprovação" ou "aguardando pagamento". Depois da separação, não pode mais.
- **Conferência:**
  - Os 4 caminhos do manual são: pronta-entrega liso, fabricado liso, fabricado personalizado e gravação terceirizada. Nenhum cobre "o fornecedor do item grava".
  - "maquete" aparece 56 vezes no manual, mas nenhuma vez ligada a fornecedor, SPOT ou Stricker (`grep -i maquete | grep -i -E 'fornecedor|spot|stricker'` volta vazio).
  - A peça piloto (RN-12) é outra coisa: só existe quando o cliente pede.
- **Texto pronto para colar** (nova linha na tabela dos caminhos e nota em P20 e P24):
  > | **Gravado pelo fornecedor do produto** (ex.: Stricker/SPOT linha PRINT; Só Marcas "com gravação") | caneta ou squeeze já gravados pelo fornecedor | Design fecha a O.S. e a arte **antes** do pedido ou até 15 dias úteis depois. Na Stricker o estoque fica reservado só nesse prazo; sem arte, o pedido cai sozinho. O fornecedor devolve uma **maquete**, que precisa ser aprovada ou reprovada (meta: em até 24 h). Depois da separação o pedido não pode mais ser cancelado. Segue para coleta, triagem contra a O.S. e manuseio, sem passar pela Fast. |
  >
  > **Pendente para o dono (Parte 10):** quem aprova a maquete do fornecedor: o Arte-finalista confere e o Compras aprova, ou ela vai ao cliente? O número do pedido Promo vai como referência única no pedido ao fornecedor (`internalReference`). Bordado e as tabelas "sob consulta" da Stricker não têm preço automático: o vendedor pede cotação ao Compras antes de fechar o orçamento.

#### C5-CT-05 — Prazos de produção e reposição do fornecedor nas APIs

- **Tipo:** MELHORIA
- **Onde entra:**
  - P07 (prazo no orçamento);
  - P19 (data-limite de despacho);
  - P24 (acompanhar produção);
  - P21 (produto indisponível).
- **O que o documento diz:**
  - `API - SPOT (019bc6ae)/docs/INVENTARIO_GRAVACAO_PRECOS_SPOT.md:258-268`: tabela de prazo por técnica e quantidade, de 2 dias (1 a 3 unidades) a **50 dias** (acima de 250 unidades).
  - `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/FONTES_DE_INFORMACAO_PROMO_BRINDES.md` §2.1: o feed `Stocks` traz "estoque atual + 6 janelas de reposição futura".
  - `API - ASIA IMPORT/docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA.docx:376-378`: `qtd_estoque_em_sp` e `previsao_entrega` (datas de reposição).
  - `XBZ - MCP - V1/docs/INTEGRACAO_API_XBZ_COMPLETA.md:161,2086-2091`: `ReposicaoDataPrevista`.
  - `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/PROJETO.md:84`: fila de eventos de reposição (1.653 eventos) com indicador de confiabilidade do fornecedor.
- **Conferência:**
  - O dossiê do Gifts tem a tela `/reposicao` (linha 83), mas o manual não liga essa tela a nenhum passo.
  - "prazo do fornecedor", "prazo de produção" e "lead time" aparecem 0 vezes no manual e nos dossiês.
- **Texto pronto para colar** (P07 e P21):
  > **Prazo e reposição vindos do fornecedor:** o Gifts lê das APIs dos fornecedores o prazo de produção por técnica e quantidade (Stricker: de 2 a 50 dias úteis, 50 dias acima de 250 un.) e a data prevista de reposição de cada SKU (Stricker, Asia Import, XBZ). No orçamento (P07), o prazo mostrado ao cliente parte desse prazo mais as etapas internas. Se o estoque não basta, o vendedor vê a data de reposição antes de prometer. O Finance/Loggi usa o mesmo prazo para a data-limite de despacho (P19), e o Supply compara o prometido com o realizado em P24.

#### C5-CT-06 — Decisões de padronização do catálogo (22/03/2026) que não estão no manual

- **Tipo:** LACUNA (decisão do dono a registrar; confirmar se continua valendo)
- **Onde entra:**
  - Parte 6, ficha do Promo Gifts V4 (cadastro);
  - Parte 10.1 (já decididas), se confirmadas;
  - DD-03.
- **O que o documento diz:**
  - `PADRONIZAÇÃO - BANCO DE DADOS - PRODUTOS/PROJETO.md`:
    - linha 23: "All suppliers default to origin country: China";
    - linha 24: "Brand field: unified as 'Spot | Stricker' (not sub-brands like hi!dea™, Branve…)";
    - linha 25: "SOMARCAS: `is_imported = true`";
    - linha 27: "Physical deletion is strictly prohibited ('proibido deletar')";
    - linha 71: "Origin country is a business decision, not a data-derived field";
    - linha 78: executar só após "APROVADO";
    - linha 51: 112 registros marcados como apagados sumiram do banco "por processo externo"; a causa não foi achada.
  - `HIGIENIZAÇÃO BANCO DE DADOS - PRODUTOS/PROJETO.md:56`: "For imported brindes with no NF-e data, IPI defaults to 0%; for national-origin products, IPI is 0% by rule". Nas linhas 38 e 46, XBZ e 88 Brindes ainda não têm CST/CFOP/ICMS/PIS/COFINS e esperam a NF-e do fornecedor.
  - Divergência interna: `PADRONIZAÇÃO - BANCO DE DADOS - PRODUTOS/docs/handoff_padronizacao_produtos.md:228-229` propunha "is_imported=true → China, false → Brasil — VALIDAR com usuário". A memória registra a decisão final de China para todos.
- **Conferência:**
  - "China" e "Spot | Stricker" aparecem 0 vezes no manual, nos dossiês e em `01-REGRAS-DE-NEGOCIO.md`.
  - "IPI" aparece 2 vezes no manual, só como apuração fiscal.
- **Texto pronto para colar** (ficha do Gifts, "Regras de cadastro"; e Parte 10.2 para confirmar):
  > **Padrões de cadastro decididos pelo dono em 22/03/2026 (confirmar se continuam valendo):**
  > 1. País de origem é decisão de negócio, não dado do fornecedor: padrão "China" para todos os fornecedores.
  > 2. Marca do fornecedor Stricker sempre "Spot | Stricker", sem submarcas.
  > 3. Só Marcas tratada como importada.
  > 4. IPI 0% por padrão quando não há NF-e do fornecedor, e 0% para produto nacional. Os dados fiscais completos (CST, CFOP, ICMS, PIS, COFINS) da XBZ e da 88 Brindes vêm da NF-e de compra, e o Finance continua dono da regra de imposto.
  > 5. Nada é apagado de verdade no catálogo: só desativado ou marcado como apagado.
  > 6. Toda correção em massa só é executada depois de "APROVADO".
  >
  > Pendências herdadas: 124 variantes esperam decisão de cor (nomes genéricos, "Única", bicolores); 112 registros marcados como apagados sumiram do banco por processo externo, sem causa achada.

#### C5-CT-07 — Como o produto do fornecedor entra no padrão Promo

- **Tipo:** MELHORIA
- **Onde entra:** Parte 6, ficha do Promo Gifts V4 (importação do fornecedor); Parte 2.1 (DD-03).
- **O que o documento diz:**
  - `ANALISE IMPORTAÇÃO - ASIA IMPORT/docs/RELATORIO_FINAL_COMPLETO_ASIA_IMPORT.md`:
    - linha 36: NCM sempre no formato `XXXX.XX.XX`;
    - linha 32: cor do fornecedor ligada à cor Promo (`color_equivalences`, por grau exato, próximo ou aproximado);
    - linhas 20 e 50-51: imagem sempre servida pelo CDN próprio (Cloudflare), nunca pelo site do fornecedor.
  - `ANALISE IMPORTAÇÃO - SÓ MARCAS/docs/PLANO_IMPORTACAO_SO_MARCAS_v2.md`:
    - linhas 277-279: embalagem como variante, com os sufixos `-900` (sem embalagem), `-BCO` (caixa branca) e `-EPP` (econômica);
    - linha 479: sincronia 2 vezes ao dia (08h e 14h).
  - `ANALISE IMPORTAÇÃO - SÓ MARCAS/docs/AUDITORIA_IMPORTACAO_SO_MARCAS_26-02-2026.md:88`: 44% do catálogo da Só Marcas são kits.
  - `PADRONIZAÇÃO - ÁREAS GRAVAÇÃO + TÉCNICAS - PRODUTOS - SUPABASE/PROJETO.md`:
    - linha 25: 18 SKUs são "kits disfarçados";
    - linha 38: a serigrafia é cobrada só pelo número de cores, mas a área máxima é limitada pelo tamanho físico da peça.
- **Conferência:**
  - "cor padrão", "paleta" e "color_equivalences" aparecem 0 vezes no manual e nos dossiês.
  - O manual cobre "nº de cores e tamanho da gravação" (P07), mas não o limite físico da peça.
- **Texto pronto para colar** (ficha do Gifts, "Importação do fornecedor"):
  > **Padrão Promo na entrada do fornecedor:** o NCM é gravado no formato `XXXX.XX.XX`. Cada cor do fornecedor é ligada a uma cor da paleta Promo (exata, próxima ou aproximada), e o vendedor vê a cor Promo. A categoria do fornecedor é ligada à categoria Promo. A foto é sempre copiada para o CDN da Promo e nunca apontada para o site do fornecedor. A embalagem do fornecedor vira variante (ex.: Só Marcas sem embalagem / caixa branca / econômica). Produto que é um conjunto vira kit com componentes, nunca produto simples (ex.: 18 SKUs ainda marcados errado). Na gravação, o tamanho máximo da arte nunca passa do tamanho físico da peça, mesmo quando o preço depende só do número de cores (serigrafia).

#### C5-CT-08 — Produto que some do fornecedor: planos antigos desativam sozinhos

- **Tipo:** DIVERGÊNCIA HISTÓRICA (as regras R4 de 04/12/2026 valem mais)
- **Onde entra:** ficha do Gifts (R4); Parte 8-B (n8n).
- **O que o documento diz:**
  - `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/plano_ingestao_n8n_medallion.md:150-153`: "ao fim de um pull completo bem-sucedido, marcar `is_active=false` os SKUs do fornecedor ausentes".
  - `FONTES_DE_INFORMACAO_PROMO_BRINDES.md` §2.1: o feed `CanceledProducts` da SPOT faz "Produtos descontinuados → `is_active=false`".
  - `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/PROJETO.md:117`: a desativação de produto já exige pedido com token (`product_deactivation_requests`); o banco bloqueia a desativação direta.
- **Comparação:** o dossiê do Gifts (linha 185, R4) diz "nenhum produto sai do catálogo sozinho". O `01-REGRAS-DE-NEGOCIO.md:69` (R4a) diz que o sistema "só avisa a equipe… Nada é ocultado ou desativado sozinho".
- **Texto pronto para colar** (ficha do Gifts, junto da R4):
  > **Divergência histórica:** o plano de carga dos fornecedores pelo n8n (jun/2026) e o feed "produtos cancelados" da Stricker desativavam sozinhos o SKU que sumia do fornecedor. Pela R4 (04/12/2026), isso vira só aviso à equipe ("sumiu do fornecedor X"). A desativação passa pelo pedido de desativação com autorização que o banco já exige. Quem migrar a carga do n8n para o app (GI-23) não deve copiar a desativação automática.

#### C5-CT-09 — Desenhos antigos de pedido e e-commerce

- **Tipo:** DIVERGÊNCIA HISTÓRICA
- **Onde entra:** P22 (coluna "Bitrix24 (antes)"); DD-02 (o Bitrix sai); ficha do Gifts (papel).
- **O que o documento diz:**
  - `XBZ - MCP - V1/PROJETO.md`: o pedido à XBZ nasce quando o negócio é ganho no Bitrix, e o status é consultado a cada 2 h e gravado no Bitrix.
  - `API - SPOT V2/docs/API_SPOT_STRICKER_v2_1.md` (fluxo proposto): "Arte Aprovada" no Bitrix gera o pedido, e no SHIPPED o rastreio vai ao cliente.
  - `IMAGENS - SPOT - FASE 02/docs/ETAPA_01_INVENTARIO_PROCESSOS (ef8684).md`, grupos 6 e 7: o Gifts tratado como "Gifts Store / e-commerce", com `orders` e `payments` próprios.
- **Comparação:** o manual já põe o pedido no Champions e a compra no Supply (P22; DD-02). O dossiê do Gifts (linha 57) já registra a saída de pedidos e comissão.
- **Texto pronto para colar** (nota em P22):
  > **Divergência histórica:** os desenhos de 2026-02/03 disparavam o pedido à XBZ e à Stricker a partir do negócio ganho ou da "Arte Aprovada" no Bitrix, e tratavam o Gifts como loja virtual com pedido e pagamento próprios. No desenho-alvo, o gatilho é a ordem de compra do Supply (P22), e o status de pagamento e de entrega do fornecedor volta ao Supply, não ao Bitrix.

#### C5-CT-10 — Confiabilidade do fornecedor calculada em três lugares

- **Tipo:** MELHORIA (dono do dado)
- **Onde entra:** Parte 2.1 (donos dos dados mestres); P21 (escolha do fornecedor); departamento 4.6 Compras.
- **O que o documento diz:**
  - `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/PROJETO.md:84`: "Supplier Reliability Pipeline: `supplier_replenishment_events` (1,653 events), `mv_supplier_reliability` (refresh */15 min)". É a pontualidade de reposição, medida no Gifts.
- **Conferência:**
  - `sistemas/Estoki_V2.md:146` mostra outro score de fornecedor, calculado pelos lotes da triagem.
  - `sistemas/Promo_Supply_V2.md:78` mostra a tela `/supplier-performance` (prazo cumprido).
  - O manual P21 só diz que "o menor preço sobe ao topo".
- **Texto pronto para colar** (P21):
  > **Escolha do fornecedor além do preço:** hoje há três medidas de fornecedor, cada uma num sistema: pontualidade de reposição (Gifts), prazo cumprido nas compras (Supply) e qualidade na triagem (Estoki). Proposta: cada sistema continua medindo o seu, e o Supply junta as três numa nota única mostrada ao lado do preço na cotação. Decisão do dono: o peso de cada medida e se um fornecedor com nota baixa exige aprovação do Coordenador de Compras mesmo com o menor preço.

#### C5-CT-11 — Lista de fornecedores do catálogo incompleta

- **Tipo:** LACUNA
- **Onde entra:** P07 (lista "XBZ, Stricker/SPOT, Asia, Só Marcas"); ficha do Gifts; Parte 10.2.
- **O que o documento diz:**
  - `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/FONTES_DE_INFORMACAO_PROMO_BRINDES.md` §1 e §6: 5 fornecedores; o quinto, **88 Brindes**, aparece como "Órfão (40 linhas, sem ingestão ativa)".
  - `PONTUAL - UNIÃO BRINDES - RASPAGEM SITE/docs/uniao_import_COMPLETO.json`: 245 produtos raspados do site da **União Import Brindes**, com `PRECO`, `ESTOQUE`, `IPI` e `NCM` **vazios** nos 245; existem só código, categoria, medida, peso e caixa. O `PROJETO.md` só tem cabeçalho, sem instrução do dono.
- **Conferência:**
  - "88 Brindes" aparece 0 vezes no manual; o dossiê do Gifts, linha 100, diz "fora de escopo (README)".
  - "União Brindes" só aparece em `sistemas/Promo_Supply_V2.md:453`, como pasta do servidor.
- **Texto pronto para colar** (ficha do Gifts, "Fornecedores do catálogo"):
  > **Fornecedores do catálogo e situação (dez/2026):**
  > - Stricker/SPOT, XBZ, Asia Import e Só Marcas: carga automática.
  > - 88 Brindes: cerca de 40 itens carregados à mão, sem carga ativa e fora do escopo do README.
  > - União Import Brindes: só uma raspagem do site, com 245 produtos sem preço, estoque nem dado fiscal; não entra no catálogo assim.
  >
  > Decisão do dono (Parte 10): a 88 Brindes e a União ficam como fornecedores secundários de cotação manual (P21) ou entram no catálogo com carga própria?

#### C5-CT-12 — Segredos dentro do Acervo-IA (fornecedores e catálogo)

- **Tipo:** LACUNA (complementa a linha "Segredos dentro do Acervo-IA" da Parte 9.6, linha 4777)
- **Onde entra:** Parte 9.6 (riscos).
- **O que foi encontrado** (valores não copiados):
  - Segredos confirmados na leitura:
    - `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/PROJETO.md` (segredo HMAC e token da Cloudflare);
    - `XBZ - MCP - V1/PROJETO.md` (token da API XBZ e login do portal);
    - `API - ASIA IMPORT/docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA.docx` §2.3 e suas 3 cópias;
    - `API - SÓ MARCAS/docs/ANALISE_EXAUSTIVA_API_SO_MARCAS_BD.md:42-70`;
    - `API - SPOT V2/docs/API_SPOT_STRICKER_v2_1.md:6-16`, mais o `.html` e o `.docx`;
    - `API - SPOT V2/docs/spotgifts_analise_cirurgica.*`;
    - `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/FONTES_DE_INFORMACAO_PROMO_BRINDES.md` §2.3 (login e senha do portal SPOT);
    - `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/docs/spotgifts_analise_exaustiva.md`.
  - Arquivos com seção "Credenciais" (tratar como segredo; não verificados valor a valor):
    - `IMAGENS - SPOT - FASE 02/docs/MISSAO_IMPORT_PRINT_AREA_50_ETAPAS.md` e `RESUMO_SESSAO_IMPORTACAO_PRINT_AREA_SPOT.md`;
    - `XBZ - SCRAPING - IMAGENS/docs/PROMPT_CONTINUACAO_*` (3 arquivos) e `ARQUITETURA_MIDIA_CLOUDFLARE.md`;
    - `XBZ - MCP - V1/docs/ANALISE_DEFINITIVA_API_XBZ_v5.md` §16 e `INTEGRACAO_API_XBZ_COMPLETA.md` §2;
    - `AUDITORIA - BANCO DE DADOS - PRODUTOS/docs/prompt_novo_chat_cloudflare.md` §"Credenciais Cloudflare";
    - `PADRONIZAÇÃO - BANCO DE DADOS - PRODUTOS/docs/handoff_padronizacao_produtos.md` §"Credenciais e acesso".
  - Arquivos de credenciais, excluídos sem abrir: 3 em `IMAGENS - SPOT - FASE 02/docs/` e 5 em `XBZ - SCRAPING - IMAGENS/docs/` (lista na seção 3).
  - Repositório público `Promo_Gifts_V4`, conferido na `main` em 06/12: `medallion/fornecedores/SPOT/SPOT_ANALISE_PORTAL_WEB.md:6` mostra o **usuário** do portal SPOT. A senha não aparece nesse arquivo nem em `medallion/fornecedores/FONTES_DE_INFORMACAO.md` (foi removida no repo; só a cópia do Acervo ainda tem). O histórico do git não foi varrido: NÃO VERIFICADO.
- **Texto pronto para colar** (acrescentar à célula de evidências da linha 4777):
  > `~/Acervo-IA/projetos-claude/Ti01/`: chaves e logins de fornecedores (XBZ, Stricker/SPOT, Asia Import, Só Marcas) e da Cloudflare em `XBZ - MCP - V1/PROJETO.md`, `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/PROJETO.md` e `/docs/FONTES_DE_INFORMACAO_PROMO_BRINDES.md`, `API - ASIA IMPORT/docs/*.docx`, `API - SÓ MARCAS/docs/`, `API - SPOT V2/docs/`, `IMAGENS - SPOT - FASE 02/docs/` e `XBZ - SCRAPING - IMAGENS/docs/` (8 arquivos "*Credenciais*"). A senha do portal SPOT é fraca e usada por robô; o portal bloqueia a conta em acesso de outro país (C5-H6).

---


### Parte H7 — C5-H7: cobertura do Acervo-IA, 18 projetos (Ti01)


#### C5-CL-01: CONTRADIÇÃO. Carteira, status e rodízio: o manual não tem as decisões do dono de 06/12

- **Onde entra:**
  - Parte 3: P02 (linha 589), P03 (590), P45 (694)
  - Parte 4.2 SDR (836) e 4.3 Closer
  - Parte 5.2, cargo SDR (1028)
  - Glossário: "Carteira / rodízio" (4907), "ICP" (4908), "SDR / Closer" (4909)
  - Parte 10: nova DD de carteira
- **O que dizem as fontes:**
  - Memória `~/.claude/projects/-mnt-c-Users-Joaquim-Ataides/memory/singu-cadastro-empresas-decisoes.md`, decisões 1, 1a, 1b, 1d, 2, 3, 4, 7, 8 e 9; parágrafos "Pool frio (06/12)" e "Empresa nova cadastrada pelo vendedor (06/12)".
  - Regras na main do Singu: `~/projetos/Singu_V2/docs/contexto/regras/manual/regras.md` (PR #555; PR #556 com rodízio e selos).
  - O dossiê `sistemas/Singu_V2.md:322-329` traz só 1, 1a, 1b, 1d, 2 e 3. Os itens 7, 8 e 9, o "gira para sempre", o teto de 100 por semana e a validação pela IC não aparecem em lugar nenhum do manual. O `grep` por "protegid", "ex-cliente", "90/60", "teto" e "gira" achou 0 ocorrências.
  - O manual ainda diz "ICPs e inativos são distribuídos" (589, 1028) e "SDR só prospecta inativos e ICP" (590, 836, 4909).
- **Tipo:** CONTRADIÇÃO. As decisões de 06/12 são mais novas que a RN-03 de 26/11 e valem mais.
- **Texto pronto para colar (P02, coluna "O que acontece", substitui a regra 1):**
  > **Carteira e rodízio (decisões do dono de 06/12/2026; substituem a RN-03 nos pontos abaixo):**
  > - **Status da empresa:** **ativo** (compra pelo menos 1 vez a cada 6 meses), **ex-cliente** (comprou e parou) ou **prospect** (nunca comprou). A palavra "inativo" não é mais usada: `NAO_ATIVADO` vira prospect e `INATIVO` vira ex-cliente. **IPC** é a marca do prospect que está no perfil de cliente ideal.
  > - **Visibilidade:** cada vendedor vê **só a própria carteira**; gestor e admin veem tudo. Empresa sem responsável fica com o gestor, que distribui. Fora da carteira, o vendedor só consulta por nome ou CNPJ, e a resposta é uma de quatro: "não existe (pode cadastrar)", "é de outro vendedor", "sem responsável" ou "já é sua". A singular é dona dos seus PACs, e o cliente pode pedir troca de carteira.
  > - **20 empresas protegidas por vendedor:** não saem no rodízio. O vendedor põe primeiro as que têm negociação aberta. A proteção dura 6 meses a contar da entrada na lista. Comprou: vira ativo e libera a vaga. Não comprou: entra no rodízio, e essa empresa nunca mais pode ser protegida.
  > - **Selos e avisos:** a empresa e cada contato mostram "Ex-cliente há X dias", "Última compra há X dias", "Na sua carteira há X dias" e "Sai da sua carteira em X dias". O vendedor e o gestor recebem aviso quando faltam 90, 60, 30 e 15 dias. Isso substitui o alerta único de 150 dias.
  > - **Rodízio:** gira para sempre (não existe "pool frio"). Teto de **100 empresas por closer por semana**. Aviso com **7 dias sem contato**; com **15 dias sem ação**, a empresa volta ao gestor.
  > - **Empresa nova cadastrada pelo vendedor:** fica com ele por 6 meses. Sem venda, antes de ir ao rodízio passa pela **Inteligência Comercial**, que diz em até 7 dias se é IPC. Se for reprovada, fica no banco sem acesso de vendedor e fora do rodízio, com motivo, quem reprovou e a data.
  > - **Fora da hierarquia de cooperativas:** Unimed, cooperativas agro (Coamo, Coopavel, Cargill) e bancos (Rabobank, Banco do Nordeste) são clientes comuns, só com grupo econômico. As 6 cooperativas ligadas à Uniprime ficam como Independentes, com vínculo comercial com a Uniprime.
  > - **Pendente de decisão do dono:** 1b (mostrar o nome do colega? botão "pedir ao gestor"?) e 1c (usar o "Responsável" do Bitrix como carteira inicial).
  > - **Hoje:** [PARCIAL]. As regras estão escritas na main do Singu (PR #555/#556), mas o código ainda usa os valores antigos. O rodízio não gira porque nenhuma compra chega ao Singu (`customer_purchases` = 0; `registrar_pedido_erp` sem chamador; dossiê Singu §REV-001).
- **Também trocar:** em P03, 4.2, 5.2 (1028) e no glossário (4909), "inativos e ICP" vira "ex-clientes e prospects IPC".

#### C5-CL-02: DIVERGÊNCIA HISTÓRICA. O modelo do CRM de fev/2026 foi superado e não deve ser reaproveitado

- **Onde entra:** Parte 10, nota de histórico da DD de carteira; dossiê do Singu (vocabulário do motor).
- **O que os documentos antigos dizem:**
  - `BANCO DE DADOS - SUPABASE - EMPRESAS/docs/DOC_SISTEMA_ALERTAS.md:13-25`: alerta aos **150** dias, crítico aos **165**, inativar aos **180**; status do alerta expira com 7 dias sem ação (linha 180). O mesmo está em `ALERTAS_INATIVACAO_EXECUTAR.sql` e `PROPOSTA_VIEWS_DASHBOARD.md:24-26,70-72`.
  - `FLUXOGRAMAS_PROCESSOS.md:12-24`: ciclo PROSPECT → EM_PROSPECCAO → QUALIFICADO/NAO_QUALIFICADO → ATIVO → EM_RISCO (150 dias) → CRÍTICO → INATIVO.
  - `ARQUITETURA_BD_SUPABASE.md:152-153`: motivo "RODIZIO_ANUAL". Na linha 330: "Histórico carteira: começa do zero na importação".
  - `PROJETO_ESTRUTURA_COOPERATIVAS_CRM.docx`, §3.4 e §6.1 (17/02/2026): módulo separado `coop_entidades`/`coop_territorios` com "vendedor por central/região" que desce para os filhos. O próprio `BANCO DE DADOS - SUPABASE - EMPRESAS/PROJETO.md:19` registra a decisão posterior: "`coop_entidades` foi excluída de propósito; `companies` é a tabela única". A memória de 06/12 confirma o desenho (hierarquia em `companies` com um só `parent_id`).
- **Texto pronto para colar (Parte 10, nota da DD de carteira):**
  > **Histórico (não usar):** o CRM de fev/2026 tinha alerta único aos 150/165/180 dias, ciclo com "EM_RISCO/CRÍTICO/INATIVO", rodízio anual e um módulo separado de cooperativas (`coop_entidades`/`coop_territorios`). Tudo isso foi substituído: alertas em 90/60/30/15 dias, status ativo/ex-cliente/prospect, rodízio contínuo e hierarquia dentro de `companies` com um só `parent_id`. A ideia de **atribuir o vendedor num nível da árvore e deixar descer para os filhos** continua válida e está no desenho de 06/12 ("carteira em tabela de atribuição que desce pela hierarquia").

#### C5-CL-03: MELHORIA. Fonte para a relação SDR × Closer (hoje marcada NÃO VERIFICADO)

- **Onde entra:** Parte 4.2 SDR (linha 836: "Diretriz 2026 '5 times de 2 Closers + 1 SDR': NÃO VERIFICADO (sem fonte)"); Parte 5.2.
- **O que o documento diz:**
  - O CRM antigo (banco do Singu) tem a regra no banco: a função `vincular_sdr_closer()` aceita no máximo 2 closers por SDR. Fontes: `BANCO DE DADOS - SUPABASE - EMPRESAS/docs/RELATORIO_ESTRUTURA_BANCO_CRM.md:246` e `RELATORIO_AUDITORIA_EXAUSTIVA_FINAL.md:48`.
  - O mesmo banco registra o **primeiro ativador** da empresa (`FLUXOGRAMAS_PROCESSOS.md:59-60`; `RELATORIO_ESTRUTURA_BANCO_CRM.md:128-129`, view `vw_primeiro_ativador`). Esse é o dado de que a comissão do SDR na 1ª compra precisa (RN-03).
- **Texto pronto para colar (4.2, no lugar do NÃO VERIFICADO):**
  > Diretriz "1 SDR para até 2 Closers": está gravada no banco do Singu (função `vincular_sdr_closer`, limite de 2 closers por SDR; `RELATORIO_ESTRUTURA_BANCO_CRM.md:246`, fev/2026). O número de times (5) continua **NÃO VERIFICADO**. O Singu também guarda o **primeiro ativador** de cada empresa (`vw_primeiro_ativador`), que deve ser a base da comissão única do SDR na 1ª compra.

#### C5-CL-04: LACUNA. Ponte do ponto para o Bitrix (banco antigo `gestao_time_promo`) fora da lista de desligamento

- **Onde entra:** Parte 8.4 (tabela de pontes, linhas 4518-4544); 4.15 Departamento Pessoal (linha 992); ficha do DP V3.
- **O que os documentos dizem (estado de mar/2026):**
  - `CONTROLE DE PONTO - SUPABASE + BITRIX24/PROJETO.md:13,31-32,49,71`: robô `sync_ponto.py` lê o AtecSoft (banco Firebird 1.5) na máquina da unidade "GO". O documento diz Goiânia; o manual chama o polo de RV. Roda de segunda a sábado, a cada 15 min, nas janelas 07–09, 11–14 e 17:30–19. A unidade SP não estava instalada.
  - `BANCO DE DADOS - TIME PROMO/PROJETO.md:20,27` e `docs/LOVABLE_DOC_gestao_time_promo.md:773-774`: o banco `gestao_time_promo` (`hncgwjbzdajfdztqgefe`) publica cada batida no **Bitrix Timeman** pela função `publish-ponto-bitrix`, disparada por gatilho (`pg_net`). Também existe `sync-ponto-bitrix`.
  - O manual cita esse banco só como alvo do DataHub do Fator X (linha 372). O dossiê do DP chama a ponte de "plano antigo" (`sistemas/Departamento_Pessoal_V3.md:603`). Na 8.4 ela não aparece.
- **Texto pronto para colar (nova linha na tabela da 8.4):**
  > | Banco antigo de RH `gestao_time_promo` (`hncgwjbzdajfdztqgefe`), fora dos repositórios | `publish-ponto-bitrix` (gatilho a cada batida) e `sync-ponto-bitrix`, alimentados pelo robô `sync_ponto.py` que lê o AtecSoft na unidade de RV | coletor do DP V3 (`ingest-ponto-rep`); depois desligar o robô antigo e as duas funções. Se ainda roda hoje: **NÃO VERIFICADO** (último registro, mar/2026) |
- **Observação:** isso responde em parte à pergunta aberta do dossiê do Fator X (`sistemas/Fator_X_V2.md:546`, "quem mais escreve" nesse banco): o robô do ponto.

#### C5-CL-05: LACUNA. Regras de jornada, banco de horas, férias e desligamento do RH antigo (a confirmar com o dono)

- **Onde entra:** 4.15 (linha 992), 5.7, cargo DP (1081); ficha do DP V3; candidata a nova DD.
- **O que o documento diz:** `BANCO DE DADOS - TIME PROMO/docs/LOVABLE_DOC_gestao_time_promo.md`. É o sistema antigo do dono, com estrutura e regras; nenhum dado pessoal foi copiado.
  - **Jornadas** (linha 331): CLT 44 h seg–sex, CLT 44 h seg–sáb, CLT 40 h, estágio 6 h e 4 h, 12x36. A padrão é **44 h semanais = 8h48 por dia, seg–sex** (linha 702).
  - **Tolerância:** 10 min de atraso e de saída, ignorados no cálculo (linhas 327-328 e 699).
  - **Banco de horas** (linhas 413-421): acordo individual, prazo de 6 meses (até 12), saldo máximo de 40 h, alerta com 8 h negativas, sem compensação automática.
  - **Férias** (linhas 361 e 704-707): venda de no máximo 10 dias. Fluxo: pendente → aprovada pelo **gestor** → aprovada pelo **RH** → agendada → contabilidade → gozo → concluída. **Diverge do manual (linha 992: "RH → coordenador → diretor").**
  - **Desligamento** (linhas 709-711): só 1 desligamento aberto por colaborador; iniciado → contabilidade → homologação → concluído.
  - **Proteção** (linhas 713-715): colaborador com qualquer registro trabalhista (ponto, banco de horas, férias, salário, exames, EPI, medidas disciplinares) não pode ser apagado.
  - **Indicadores** (linhas 575-576): turnover e absenteísmo mensais.
- **Texto pronto para colar (4.15, depois de "Fechamento do mês"):**
  > **Regras de jornada herdadas do sistema antigo de RH (`gestao_time_promo`; confirmar com o dono antes de configurar o DP V3):** jornada padrão de 44 h semanais (8h48 por dia, seg–sex); outras jornadas: 44 h seg–sáb, 40 h, estágio 6 h/4 h, 12x36. Tolerância de 10 min na entrada e na saída. Banco de horas por acordo individual, 6 meses (até 12), teto de 40 h, alerta com −8 h. Venda de férias até 10 dias. Desligamento: aberto → contabilidade → homologação → concluído, um por vez. **Colaborador com registro trabalhista nunca é apagado**, só desligado. Painel com turnover e absenteísmo mensais.
  > **Conflito a decidir (nova DD):** a ordem de aprovação das férias. No sistema antigo: gestor → RH → contabilidade. No manual: RH → coordenador → diretor.

#### C5-CL-06: LACUNA. Banco antigo `financeiro_promo` (92 tabelas) sem plano de zero perda

- **Onde entra:** Parte 2.6 (plano para eliminar duplicação, linhas 423-440); ficha do Promo Finance V2; ficha do Painel Financeiro da VPS (3629).
- **O que o documento diz:**
  - `CONTROLE DE PONTO - SUPABASE + BITRIX24/docs/DOC_LOVABLE_BANCOS_DADOS_PROMO.md:1190-1206`: `financeiro_promo` (`xyykivpcdbfukaongpbw`) tem 92 tabelas em 9 domínios: cadastros, contas, movimentações (NF, boletos, contratos), **tributário** (apurações, DARF, retenções), **cobrança** (régua, modelos, fila, **negativação, protesto**), integrações (**Asaas**, Bitrix), segurança, IA e **ponto legado** (4 tabelas).
  - O dossiê do Fator X diz que o banco está "hibernado desde março" (`sistemas/Fator_X_V2.md:432`). O manual não o cita fora do DataHub.
  - A 2.6 só trata cadastros paralelos dos sistemas novos.
- **Texto pronto para colar (2.6, depois da tabela de ondas):**
  > **Bancos antigos fora dos repositórios também entram no zero perda:** `financeiro_promo` (`xyykivpcdbfukaongpbw`, 92 tabelas, hibernado desde mar/2026: régua de cobrança, negativação e protesto, apuração tributária, Asaas, ponto antigo) e `gestao_time_promo` (`hncgwjbzdajfdztqgefe`: colaboradores, ponto, férias, banco de horas). Antes de desligar: inventário por tabela (com contagem), comparação com o Finance V2 e o DP V3 (o que já existe lá e o que falta), carga do que só existe no antigo e backup guardado. Quantas linhas há em cada um hoje: **NÃO VERIFICADO**.

#### C5-CL-07: CONTRADIÇÃO/MELHORIA. Cooperativas: a filiação vem do BCB, não da raiz do CNPJ

- **Onde entra:** Parte 2.6, Onda 1 (linha 431: "havendo filiais, por **CNPJ-base + endereço**"); P01 (588: "O Singu deduplica por CNPJ"); ficha do Singu; dossiê `sistemas/Singu_V2.md:452-456` (plano de preencher `matriz_id` nas 3.403 raízes de CNPJ) e 391 (enriquecimento SI-05).
- **O que os documentos dizem:**
  - `COOPERATIVAS DE CRÉDITO - CADASTRO/docs/COOP-005_PROMPT_OPERACIONAL_v2.md:31-50`: no **Sicoob**, o PAC é filial da singular (mesma raiz de CNPJ). No **Sicredi**, o PAC usa CNPJ de entidade centralizada (ex.: raiz `90400888` com 464 PACs), com raiz diferente da singular. "A ÚNICA fonte viável é a API BCB OLINDA PostosDeAtendimento". `COOP-006_PROMPT_OPERACIONAL_v2.md:40-46`: o **Cresol** segue o mesmo modelo do Sicredi; a **Ascoob** (BA) é filiada ao Cresol e fica no grupo Cresol.
  - `COOP-006_PROMPT_OPERACIONAL_v2.md:125-129,304-309`: Ailos (Viacredi, Transpocred, Credcrea), Unicred e Uniprime são sistemas próprios; o que estava misturado no grupo Cresol foi tirado.
  - `BANCO DE DADOS - SUPABASE - EMPRESAS/docs/DOC_API_BCB_OLINDA_v2.md:121,184-210`: o campo **FILIACAO** do BCB é "o campo-chave para hierarquia". Ele vem vazio nas cooperativas independentes.
  - `BANCO DE DADOS - SUPABASE - EMPRESAS/PROJETO.md:19`: "PAEs do BCB = ignorar no CRM".
  - `IMPORTAÇÃO - CNPJÁ/PROJETO.md:17`: cooperativas de crédito ficaram fora do enriquecimento por CNPJá/Receita (REGRA 2).
  - O manual não fala em Sicredi, Cresol, Ascoob nem no BCB como fonte da árvore. O `grep` deu 0 no manual; o BCB só aparece como integração [PLANEJADO] (linha 4111).
- **Texto pronto para colar (ficha do Singu, "Regras de cadastro de cooperativa"; e nota na Onda 1 da 2.6):**
  > **Cooperativas de crédito: regras de cadastro**
  > - A árvore Confederação → Central → Singular → PAC vem do **BCB** (API Olinda). A filiação da singular é o campo FILIACAO; vazio = cooperativa independente. **PAE do BCB não entra no cadastro.**
  > - **Não deduzir a singular nem a matriz pela raiz do CNPJ** no Sicredi e no Cresol: o PAC deles usa CNPJ de uma central compartilhada por centenas de PACs. Só no Sicoob o PAC é filial da singular (mesma raiz). Por isso, a regra "havendo filiais, casar por CNPJ-base + endereço" (2.6) e o preenchimento de `matriz_id` pela raiz **não valem** para PAC de cooperativa. Para eles, casar por CNPJ completo ou pelo número do posto no BCB.
  > - Grupos: a Ascoob (BA) fica dentro do Cresol. Ailos, Unicred, Uniprime e CrediSIS são sistemas próprios. As 6 ligadas à Uniprime ficam como Independentes (decisão de 06/12).
  > - O enriquecimento automático por CNPJá/Receita (SI-05) não serve para PAC de cooperativa: a fonte é o BCB.

#### C5-CL-08: MELHORIA. Regras práticas de cadastro de empresa (Singu) já usadas pelo dono

- **Onde entra:** Parte 4.1 Inteligência de Dados (linha 822); P01; ficha do Singu (cadastro).
- **O que os documentos dizem:**
  - `MURILO - DEV/PROJETO.md`, seção "Key learnings & principles":
    - conferir duplicidade antes de cada cadastro e confirmar depois;
    - **cadastrar só a matriz**, salvo pedido de filial;
    - CNPJ sempre no formato `XX.XXX.XXX/XXXX-XX`;
    - empresa **baixada** na Receita pode ser cadastrada, desde que marcada;
    - filial que a Receita marca como matriz é tratada como principal;
    - separar dado confirmado de dado deduzido;
    - endereço divergente entre fontes é sinalizado, não resolvido em silêncio.
  - `COOP-006_PROMPT_OPERACIONAL_v2.md:262-267` e `COOP-003_PROMPT_OPERACIONAL.docx` ("REGRAS DE SEGURANÇA"):
    - buscar primeiro no próprio cadastro (`companies`), nunca de memória;
    - CNPJ com exatamente 14 dígitos;
    - **nunca sobrescrever CNPJ que já existe**;
    - não mexer na raiz do CNPJ;
    - registrar tudo em log.
  - `IMPORTAÇÃO - CNPJÁ/PROJETO.md:54`: casamento automático só com **nome + cidade** ou **nome + telefone**; **só pelo nome é proibido**.
- **Texto pronto para colar (4.1, "Regras de cadastro"):**
  > **Regras de cadastro de empresa no Singu:**
  > - Antes de cadastrar, procurar no Singu por CNPJ e por nome.
  > - Cadastrar só a matriz, salvo pedido de filial.
  > - CNPJ com 14 dígitos válidos, no formato `XX.XXX.XXX/XXXX-XX`. Um CNPJ que já está gravado nunca é sobrescrito: a divergência vai para revisão.
  > - Na carga automática, uma empresa só casa com outra por **nome + cidade** ou **nome + telefone**; casar só pelo nome é proibido.
  > - Empresa baixada ou incorporada na Receita pode ser cadastrada, marcada pela **situação na Receita** (baixada/incorporada, e por quem). Essa marca é separada do status comercial (ativo / ex-cliente / prospect).
  > - Dado deduzido fica marcado como tal; conflito entre fontes é sinalizado, não resolvido em silêncio.

#### C5-CL-09: MELHORIA. Termos do dono que faltam no glossário

- **Onde entra:** Glossário (linhas 4889-4944).
- **O que os documentos dizem:**
  - O manual tem "ICP" (4908), mas o dono usa **IPC** (memória de 06/12, decisão 7; Lux, linha 1609: "IPC Score").
  - "Inativo" aparece com 3 sentidos nos documentos antigos:
    1. PAC ou empresa fechada/baixada (`COOP-005_PROMPT_OPERACIONAL_v2.md:497`; `MURILO - DEV/PROJETO.md`);
    2. cliente sem compra (`FLUXOGRAMAS_PROCESSOS.md`);
    3. "inativo" do dono = `NAO_ATIVADO` no motor (memória de 06/12).
  - Faltam também: ex-cliente, prospect, empresa protegida, Inteligência Comercial, Confederação/Central/Singular/PAC, grupo econômico e banco de horas. O `grep` no manual deu 0 para "ex-cliente", "Ascoob" e "protegid"; PAC aparece só nas fichas.
  - O `GLOSSÁRIO - VOCABULÁRIO - AUTOMAÇÕES/docs/guia-pratico-promo-brindes.md` é vocabulário técnico (HTTP, SQL, n8n, Supabase, Bitrix), não de negócio. Pode ser só referenciado.
- **Texto pronto para colar (linhas novas no glossário):**
  > | **IPC** | Marca do prospect que está no perfil de cliente ideal. O manual usava "ICP"; o nome em uso pelo dono é IPC |
  > | **Prospect / Ex-cliente / Ativo** | Status da empresa: nunca comprou / comprou e parou / compra pelo menos 1 vez a cada 6 meses. "Inativo" não se usa mais (decisão de 06/12/2026) |
  > | **Empresa protegida** | Uma das 20 empresas de cada vendedor que não saem no rodízio por 6 meses; cada empresa só pode ser protegida uma vez |
  > | **Inteligência Comercial (IC)** | Time que valida, em até 7 dias, se a empresa nova cadastrada pelo vendedor está no perfil (IPC) antes de ela ir ao rodízio |
  > | **Confederação / Central / Singular / PAC (PA)** | Níveis de uma cooperativa de crédito: a confederação reúne centrais; a central reúne singulares (a cooperativa em si); o PAC é a agência. A árvore vem do BCB |
  > | **Grupo econômico** | Empresas do mesmo dono ou marca (ex.: Unimed), ligadas sem entrar na árvore de cooperativas |
  > | **Situação na Receita** | Ativa, baixada ou incorporada no CNPJ; não confundir com o status comercial |
  > | **Banco de horas** | Saldo de horas a mais ou a menos do colaborador, compensado dentro do prazo do acordo |
- **Trocar** "ICP" por "IPC" em P01 (588), na 2 (268) e na 4.1 (826). O texto antigo fica entre parênteses.

#### C5-CL-10: LACUNA. Bling: o que só o dono pode fazer e o que o Bling emite

- **Onde entra:** P36 (678), ficha do Promo Finance V2 (2442), Parte 10 (DD-23, itens só do dono).
- **O que o documento diz:**
  - `BLING - API/PROJETO.md`, "Critical non-obvious Bling API v3 behaviors":
    - **os webhooks do Bling não são criados pela API**: só pela tela "Central de Extensões" de cada conta;
    - o código de autorização (OAuth) vale uma vez e expira em menos de 60 s, então o receptor tem de estar no ar antes do clique;
    - o Bling emite **NF-e e NFS-e**, e a consulta de NFS-e aceita no máximo ~30 dias por chamada.
  - O manual só fala de NF-e; o `grep` por "NFS-e" deu 0.
  - A memória de 06/12 diz que a fonte real de compras para ativar a carteira é a **NF de saída do Bling (3 CNPJs)** até o Champions emitir pedidos.
- **Texto pronto para colar (P36 e DD-23):**
  > **Bling (3 contas, uma por empresa emissora):** cada conta precisa que o dono (1) autorize o acesso. O código vale uma vez e por menos de 1 minuto, e o receptor do Finance tem de estar no ar antes. Também precisa (2) cadastrar os webhooks à mão na "Central de Extensões" do Bling, porque não há como fazer pela API. O Bling emite NF-e (produto) e **NFS-e (serviço)**; o Finance precisa tratar as duas. Até o Champions emitir pedidos, a **NF de saída do Bling é a única fonte real de compras** para ativar clientes no Singu (`registrar_pedido_erp`, por CNPJ).

#### C5-CL-11: MELHORIA. Promo Lux: escopo e visibilidade decididos em jul/2026

- **Onde entra:** ficha do Promo Lux V2 (linhas 1584-1660).
- **O que o documento diz:**
  - `LUSHA - API/docs/HANDOFF_ORACLE_V2_LUX.md:21,30`: em 17/07 o dono tirou o Bitrix da automação. O decisor achado fica no banco do Lux, "isolado por usuário". O envio ao Bitrix (`oracle-push-bitrix`) foi provado 19/19 no CRM real em 16/07 e ficou dormente. O manual diz "nenhum envio registrado".
  - Na linha 194, decisão em aberto: o dono pediu "apenas os usuários veem suas empresas consultadas", mas o admin da organização ficou vendo tudo.
- **Texto pronto para colar (ficha do Lux, "Situação real hoje"):**
  > O envio ao Bitrix (`oracle-push-bitrix`) foi testado de ponta a ponta no CRM real em 16/07/2026 (19/19) e está **parado por decisão do dono de 17/07**: o resultado do Oráculo fica no Lux, separado por usuário. **Decisão em aberto:** o admin da organização vê as buscas de todos ou cada usuário vê só as suas? O pedido do dono foi "apenas os usuários veem suas empresas consultadas".

#### Itens conferidos e já cobertos (não registrar)

- 11.302 leads do Bitrix não migrados: `sistemas/Singu_V2.md:480`.
- Lusha, LeadContact e cookies (SI-11): manual 1596-1654.
- Raspagem do LinkedIn e Lux: ficha do Lux.
- BigQuery CNPJ: manual 1538, 4108.
- Régua de cobrança com aviso ao vendedor: manual 974.
- Sales Pro como versão antiga do Champions: `sistemas/Promo_Champions_V2.1.md:19`.
- Hierarquia de cooperativas inconsistente e decisões 2/3: `sistemas/Singu_V2.md:443-451`.
- Prompts de auditoria (PROMPTS - MODELOS): método de trabalho, sem regra de negócio.

#### Lição de processo (DEFESA, sem nomes)

Documento de defesa feito em versões: cada ajuste só com aprovação, juntando os pedidos numa revisão única. Já é a prática do manual; nada a acrescentar.


### Parte H8 — C5-H8 — Logística (Lalamove, Braspress, Frenet, Sudoeste, Loggi), Zapp/Evolution, Fuxico, Visão e n8n


#### C5-LG-01 — CONTRADIÇÃO — "Exercitado com 50 pedidos de teste" é seed de demonstração (Lalamove), e a configuração real de frete do Loggi não migrou

- **Onde entra no manual:**
  - Parte 1, item 8 (linha 296).
  - P26/P27 "Hoje" (linha 911).
  - Parte 6, ficha Lalamove V2 (linhas 1225, 2314 e seguintes) e ficha Loggi Flow V2 (linha 2225 e seguintes).
  - Cargo: Coordenador de Logística.
  - DD-12 e DD-36.
- **O que dizem as fontes:**
  - `LALAMOVE V2 - MIGRATIONS - CORREÇÃO/docs/PARIDADE_DB.md:84-101` (D-003). O destino oficial (`iecgydonctmabiijadsf`) tem 417 linhas que a origem não tem:
    - 50 `lalamove_orders` (29/07–27/08), 20 motoristas, 30 contatos, 15 incidentes e 216 eventos de rastreio;
    - 3 usuários, todos admin.
    - Contagens redondas e datas retroativas: **seed de demonstração**.
  - O dossiê `sistemas/Lalamove_V2.md:9` já diz "50 pedidos de teste (seed)… nunca rodou de verdade". O manual escreve "exercitado em teste", o que dá a entender uso.
  - `LOGGI FLOW V2 - MIGRATIONS/docs/auditoria_migracao_loggi_flow_v2.md:77-81` (31/08/2026). O destino oficial (`jvfhclubfpxrtrrazrgr`) **não recebeu**:
    - `tabelas_frete` (53);
    - as 5 transportadoras reais (Rodonaves, Melhor Envio, Lalamove, Correios, Total Express);
    - `business_rules` (7) e `business_rules_config` (24).
  - O destino recebeu, em vez disso, um seed de 26/08: 56 transportadoras fictícias, 90 clientes fictícios, 48 coletas e 45 entregas.
  - O plano `docs/plano_100_etapas_migracao_loggi_flow_v2.md` (decisões D1–D6) previa apagar esse seed.
  - Se a configuração real foi recuperada depois: **NÃO VERIFICADO**. O dossiê Loggi, linha 218, marca `tabelas_frete` como NÃO VERIFICADO.
- **Texto pronto para colar** (nota na ficha do Lalamove V2 e na P26/P35):
  > Os 50 pedidos que aparecem no Lalamove V2 (29/07 a 27/08/2026) são dados de demonstração criados de uma vez, não corridas reais (auditoria de paridade, D-003). O Lalamove V2 está construído, mas nunca operou uma corrida de verdade. No Loggi Flow V2, a tabela de frete real (53 faixas), as 5 transportadoras com CNPJ real e as 7 regras de negócio ficaram no projeto antigo (`hgicfqjayrjurivtygqf`, hoje "só referência"). O banco oficial recebeu no lugar dados fictícios ("Rápido Sul", "Expresso Nacional" e outros). Antes de usar o Loggi para cotar, é preciso trazer a tabela de frete real e apagar os dados fictícios. Apagar só depois da autorização do dono (regra "nada se apaga sem ordem").

#### C5-LG-02 — LACUNA — Lalamove leva a carga de saída até o terminal da transportadora

- **Onde entra:**
  - P35, P37 e P39.
  - DD-12 e Q59 (Parte 6, Lalamove, linha 2378).
  - Departamento: Logística – Entrega ao Cliente.
- **O que diz a fonte:** `API - LALAMOVE/docs/lalamove_documentacao_completa.md:960-1010` (seção 7, pedidos reais de mar/2026). Todas as corridas reais saem de um endereço fixo de coleta da Promo e vão até a transportadora:
  - Rodonaves (Parque Veloso);
  - Braspress (Av. do Estado, Luz);
  - Terminal de Cargas Fernão Dias (Box 11, "Transligue").
  - Serviço "ajuda do motorista" de R$ 20 a R$ 25.
- **No manual:** o critério de uso do Lalamove fala só de corrida urbana fornecedor ↔ gravadora ↔ Promo e de entrega urbana (DD-12). O grep por "terminal|Transligue" no manual não acha nada.
- **Texto pronto para colar** (P37 e DD-12):
  > Além das corridas urbanas, o Lalamove é usado para levar a carga de saída da Promo até o terminal da transportadora quando ela não coleta na Promo (exemplos reais de mar/2026: Rodonaves no Parque Veloso, Braspress na Luz, Terminal de Cargas Fernão Dias). Nesse caso o frete do pedido tem duas pernas: Lalamove (Promo → terminal) + transportadora (terminal → cliente). O Loggi precisa somar as duas na cotação (P35) e registrar as duas no despacho (P37). Se a transportadora coleta na Promo, só existe a segunda perna. Qual é o endereço oficial de coleta da Promo cadastrado na conta Lalamove: NÃO VERIFICADO (confirmar com a Logística).

#### C5-LG-03 — LACUNA — Conta Lalamove: carteira pré-paga, comprovante obrigatório e prazos curtos da cotação

- **Onde entra:**
  - P41 (pagar frete) e Financeiro – Contas a Pagar.
  - DD-13.
  - Ficha Lalamove (Parte 6, "Top lacunas", item 7).
- **O que dizem as fontes:**
  - `API - LALAMOVE/docs/lalamove_documentacao_completa.md` (seção 7, dados da conta empresa):
    - carteira pré-paga: `enable_postpaid_wallet:false` (`:870`), saldo de R$ 2.574,80 em mar/2026 (`:835`);
    - comprovante de entrega obrigatório: `is_proof_of_delivery_required:1` (`:873`);
    - seguro básico ligado (`:887`);
    - volume declarado de 50 corridas por mês (`:916`).
  - `API - LALAMOVE/docs/lalamove_api_docs.md`:
    - a cotação vale **5 minutos** (`:76`, `:475`);
    - cancelar só com até 5 min em andamento (`:714-715`);
    - troca de motorista só depois de 15 min do aceite e antes da coleta (`:79`, `:726`);
    - no fluxo atual, a corrida só é criada **depois da aprovação no Bitrix24** (`:1287`).
- **No manual e nos dossiês:**
  - O manual (linha 2386) tem "cancelar só até 5 min".
  - O dossiê Lalamove só cita o alerta de saldo abaixo de 50 (`Lalamove_V2.md:230`).
  - Quem recarrega a carteira, com que limite e quem recebe o alerta não está em lugar nenhum.
- **Texto pronto para colar** (P41 e ficha Lalamove):
  > A conta empresarial da Lalamove é pré-paga: cada corrida é debitada de um saldo que precisa ser recarregado (em mar/2026 o saldo era de R$ 2.574,80, para cerca de 50 corridas por mês). Sem saldo, a corrida não é criada. Regra a definir pelo dono: quem pede a recarga (Logística), quem paga (Financeiro – Contas a Pagar, com a mesma alçada de fornecedor) e o saldo mínimo que dispara o aviso. A conta exige foto do comprovante de entrega em toda corrida e tem seguro básico ligado. A cotação da Lalamove vale só 5 minutos: a aprovação (DD-13) precisa acontecer dentro desse prazo, ou o sistema recota automaticamente antes de criar a corrida.

#### C5-LG-04 — LACUNA — Pesagem e cubagem na expedição; o peso faturado diverge em 80% dos pedidos

- **Onde entra:**
  - P34 (romaneio), P35 (recotar), P41 (conciliar).
  - Parte 9.6 (riscos), Q55.
  - Cargos: Conferente/Auxiliar de Expedição e Coordenador de Logística.
- **O que dizem as fontes:**
  - `FRENET/docs/MCP_LOGISTICA_CENARIOS_COMPLETOS.md:111-126`: **80% dos pedidos** têm peso faturado maior que o declarado (exemplos de +390% e +241%). Ação sugerida: contestar cobrança com mais de 20% de diferença.
  - `FRENET/docs/MCP_LOGISTICA_10_DE_10.md:40-63`, POP-LOG-001 "Pesagem e Cubagem na Expedição":
    - o responsável é o conferente de expedição;
    - peso cubado = A × L × C / 6000, cobrado o maior entre o real e o cubado;
    - divergência maior que 20% contra a cotação obriga a recotar;
    - meta de divergência ≤ 5% (`:205`).
  - `MCP - SUDOESTE TRANSPORTES/PROJETO.md:35`: a Sudoeste (sistema SSW) calcula o cubado pelo volume em m³ × 300 kg. Cada transportadora tem um fator diferente.
- **No manual:** a P34 fala em "volumes e peso reais" e a P41 em "peso cotado × cobrado". Não há procedimento de medição, fator de cubagem nem limite de divergência. O grep por "cubad|cubagem|pesagem" não acha nada.
- **Texto pronto para colar** (P34 e P41):
  > **Pesagem e cubagem (procedimento proposto, POP-LOG-001):** na montagem do romaneio, o conferente de expedição pesa e mede cada volume (altura × largura × comprimento) e registra no Estoki. O sistema calcula o peso cubado com o fator de cada transportadora e usa o maior entre o peso real e o cubado. Se o resultado ficar mais de 20% acima do que foi cotado, o Loggi recota antes de despachar (P35). Na conferência da fatura (P41), cobrança mais de 20% acima do peso medido é contestada com a transportadora. Motivo: em mar/2026, 80% dos pedidos foram faturados com peso maior que o declarado. Meta: divergência de até 5%. O limite de 20% é sugestão técnica; a diferença que a Promo absorve sem contestar é a pergunta Q55, do dono.

#### C5-LG-05 — MELHORIA — Matriz de escolha de transportadora (proposta técnica, não é decisão do dono)

- **Onde entra:** P35, DD-12 e Q59 (como proposta a submeter ao dono); dossiê Loggi (`freight_selection_rules`).
- **O que dizem as fontes:**
  - `FRENET/docs/MCP_LOGISTICA_CENARIOS_COMPLETOS.md:136-145` (regras R1–R5):
    - mais de 30 kg → cotar Rodonaves primeiro;
    - urgente, menos de 48 h → SEDEX ou Azul Expresso;
    - Região Norte → Azul Cargo;
    - interior distante → conferir cobertura Buslog;
    - NF acima de R$ 3.000 → conferir o limite do seguro.
  - `FRENET/docs/MCP_LOGISTICA_10_DE_10.md:162-179`: J&T para menos de 5 kg em capital; Buslog como padrão.
  - `N8N - MCP/docs/SISTEMA-VARIAVEIS-FINAL-v2.md:61-67`: variáveis do n8n `FRETE_MINIMO_GRATIS=299` e `PESO_MAXIMO_CORREIOS=30` (kg), sem dono nem decisão registrada. Se algum fluxo usa essas variáveis: NÃO VERIFICADO.
- **No manual:** nada sobre Azul Cargo, J&T ou Buslog. A regra "Lalamove × transportadora" está em aberto (Q59).
- **Texto pronto para colar** (P35, como recomendação):
  > **Recomendação de engenharia (precisa do dono):** depois de cotar em todas as transportadoras integradas, o Loggi ordena as opções por preço e prazo e aplica estes alertas: carga acima de 30 kg → conferir a Rodonaves primeiro; urgência abaixo de 48 h → aéreo ou SEDEX; destino na Região Norte → Azul Cargo; nota acima de R$ 3.000 → conferir se o seguro da transportadora cobre o valor. Existe no n8n uma variável "frete grátis acima de R$ 299" que nunca foi decidida pelo dono. Ela não deve ser herdada sem confirmação.

#### C5-LG-06 — MELHORIA — Metas de logística propostas e retrato real da Rodonaves (mar/2026)

- **Onde entra:** Parte 4.7 (Logística – Entrega ao Cliente) e ficha Loggi (painel).
- **O que dizem as fontes:**
  - `FRENET/docs/MCP_LOGISTICA_10_DE_10.md:200-210`, metas propostas:
    - divergência de peso ≤ 5%;
    - melhor frete aplicado em ≥ 85% dos pedidos;
    - economia ≥ R$ 5 mil/mês;
    - entregas no prazo ≥ 94%.
  - `BRASPRESS - MCP - V2/docs/braspress-mcp-v2-analise-roadmap.md:633`: entregas no prazo ≥ 95%.
  - `FRENET/docs/MCP_LOGISTICA_RELATORIO_TESTES.md:101-125`, Rodonaves em mar/2026: 124 fretes, 94,4% entregues, 1 extravio; os principais destinatários eram cooperativas de crédito.
- **No manual:** a Parte 4.7 não tem metas de logística. O dossiê Loggi diz que as metas de OTIF (entrega no prazo e completa) estão fixas no código.
- **Texto pronto para colar** (Parte 4.7):
  > **Metas da Logística (propostas, a confirmar pelo dono):** entrega no prazo de pelo menos 94–95%; divergência de peso cobrado de até 5%; frete mais barato escolhido em pelo menos 85% dos pedidos. Referência real: em mar/2026 a Rodonaves levou 124 fretes da Promo, com 94,4% entregues e 1 extravio. As metas devem ser configuráveis no Loggi, não fixas no código.

#### C5-LG-07 — MELHORIA — Avisos automáticos de frete (atraso, carga parada, diferença de fatura)

- **Onde entra:** P37, P38, P41; Parte 8-B (os fluxos "Risco de Atraso" e "Entregas Paradas" existem, mas sem limites escritos).
- **O que diz a fonte:** `BRASPRESS - MCP - V2/docs/braspress-mcp-v2-analise-roadmap.md`:
  - §9.2 (`:680-686`):
    - frete atrasado 1 dia ou mais → WhatsApp do vendedor;
    - carga parada 3 dias ou mais na filial → Logística;
    - cliente VIP com ocorrência → gerente;
    - diferença de conciliação acima de R$ 500 → Financeiro.
  - `:707`: solicitar a coleta para D+1 útil depois de "Em separação".
  - `:739-740`: o dono de negócio da integração é "a definir".
- **Texto pronto para colar** (P38):
  > **Avisos de frete (propostos):** entrega atrasada há 1 dia ou mais → aviso ao vendedor pelo Zapp; carga parada há 3 dias ou mais na filial da transportadora → aviso ao Coordenador de Logística; fatura de frete com diferença acima de R$ 500 contra o cotado → aviso ao Financeiro. Coleta pedida para o dia útil seguinte ao pedido entrar em separação. Os limites são sugestão técnica e o dono pode mudá-los.

#### C5-LG-08 — MELHORIA — Integração com transportadora: só por canal oficial

- **Onde entra:** Parte 7 (regras gerais de integração) e ficha Loggi.
- **O que diz a fonte:** `BRASPRESS - MCP - V2/docs/braspress-endpoints-inventario.md`:
  - `:4-22`: descobrir um endereço interno do portal da transportadora **não autoriza usá-lo**. O portal interno só pode ser usado com autorização escrita (risco jurídico: Lei 12.737 e LGPD).
  - §3.2 (`:151` e seguintes): sem API oficial, coleta, comprovante e fatura viram tarefa humana mais e-mail à filial.
- **Texto pronto para colar** (Parte 7):
  > **Regra de integração com transportadoras:** o Loggi só usa API oficial e documentada, ou autorização escrita da transportadora. Endereço interno do site ou do portal do cliente não é usado sem autorização por escrito (risco jurídico). Quando a transportadora não tem API para coleta, comprovante ou fatura, o Loggi abre uma tarefa para a Logística e manda e-mail à filial.

#### C5-LG-09 — LACUNA — Sudoeste Transportes (SSW) e Frenet: transportadoras e agregador quase ausentes do manual

- **Onde entra:**
  - Parte 7 (linha 3997 só cita "SSW" e "Frenet" como adaptadores [A CONSTRUIR]).
  - DD-36: o cadastro da transportadora fica no Singu; o Loggi guarda os dados de API.
  - plano-D14: Frenet como 2º agregador.
- **O que dizem as fontes:**
  - `MCP - SUDOESTE TRANSPORTES/PROJETO.md:13-38`:
    - integração SSW com 29 ferramentas, das quais 10 funcionam sem EDI;
    - EDIs pedidos à transportadora e ainda pendentes;
    - exemplos: SP → Curitiba R$ 77,39 em 1 dia; Manaus não atendida.
  - Cobertura em conflito entre as duas versões do README:
    - `docs/README.md:180` diz "só SP capital + Santos";
    - `docs/README (052316).md:180` diz "PR, SC e Grande SP".
    - Cobertura real: NÃO VERIFICADO.
  - `FRENET/docs/FRENET_MCP_V2_COMPLETO.md:66,188`: 4 transportadoras ativas na Frenet (de um catálogo de 761, segundo o PROJETO.md); ativação "por tabela" custa R$ 197 cada (Braspress, Jamef, Patrus, Rodonaves).
- **Texto pronto para colar** (Parte 7, linha do Loggi):
  > Transportadoras com integração já desenhada fora do Loggi: **Sudoeste Transportes** (sistema SSW; cotação funciona; rastreio e coleta dependem de EDI ainda não liberado pela transportadora; a cobertura declarada diverge entre os documentos — confirmar com a transportadora) e **Frenet** (agregador; só 4 transportadoras ativas; cada nova tabela custa R$ 197 para ativar — custo a aprovar pelo dono). O cadastro dessas transportadoras fica no Singu (DD-36); o Loggi guarda só a credencial e a configuração de API.

#### C5-LG-10 — CONTRADIÇÃO — Quem fica com a conversa nova: distribuição automática do Zapp × RN-06 (gestor distribui na mão)

- **Onde entra:** P02 e P05; ficha Zapp Web V2 (linha 1691, "Filas, SLA e distribuição"); RN-06; DD-33.
- **O que dizem as fontes:**
  - `ZAPP WEB V2 - MELHORIAS/docs/PLANO_ZAPP_WEB_V2_100_ETAPAS.md:302-308` (E23, 01/09/2026): 960 de 965 contatos sem dono. A regra para "contato sem dono" foi deixada para o dono, com três opções:
    - (a) fila padrão;
    - (b) supervisor vê tudo;
    - (c) atribuição automática no primeiro atendimento.
  - `docs/HANDOFF_ZAPP_WEB_V2_20260901.md:433-438`, questão 1: a mesma pergunta, ainda pendente.
  - O dossiê `Zapp_Web_V2.md` §4.2 mostra que hoje o Zapp **distribui sozinho**: gatilhos `auto_assign_contact` e `auto_assign_to_queue_agent`, rebalanceamento a cada 5 min, por rodízio, por quem está menos ocupado ou por habilidade.
  - O manual (P02, linha 589; Closer, linha 1029) diz: lead novo vai para a fila única e **o gestor comercial distribui na mão** (RN-06).
  - A divergência entre o Zapp e a RN-06 não está registrada.
- **Texto pronto para colar** (P05 e ficha Zapp):
  > **Conversa que chega ao número geral:** pela RN-06, vai para a fila única e o coordenador comercial distribui na mão. O Zapp, hoje, distribui sozinho (rodízio, menos ocupado ou por habilidade) e rebalanceia a cada 5 minutos. Para cumprir a RN-06, a fila do número geral deve ficar em modo "distribuição manual" e o rodízio automático só deve valer para filas internas (Compras, Logística, Financeiro). Conversa no número do próprio vendedor fica com ele (plano-D7). Em set/2026, 99,5% dos contatos do Zapp não tinham dono; a pergunta "quem vê o contato sem dono" é respondida pela RN-06: o coordenador comercial vê e distribui.

#### C5-LG-11 — LACUNA — Queda do WhatsApp: houve 1 mês sem atendimento sem ninguém notar; o procedimento não está no manual

- **Onde entra:**
  - Ficha Zapp Web V2 (Parte 6) e Parte 9.6 (riscos).
  - Cargo: administrador do Zapp (só ele escaneia o QR, segundo o dossiê §4.4).
  - Nova linha na Parte 10: a "fila offline" está pendente no dossiê (§4.3, item 9) e ausente no manual.
- **O que dizem as fontes:**
  - `EVO API - SUPABASE SELF HOSTED/docs/AUDITORIA_EXAUSTIVA_EVO_API_20260703.md:20-31`, linha do tempo de mai–jun/2026:
    - a instância de produção ficou desconectada de 13/05 a 12/06 "sem ninguém notar";
    - de 13/06 a 21/06 o atendimento real rodou por uma instância improvisada de teste (4.678 mensagens de 1.913 clientes);
    - em 21/06 começou um "blackout total".
  - `RELATORIO_EXECUCAO_10_10_20260703.md:20`: "falta de dead-man switch" (alarme quando para de chegar mensagem).
  - `ZAPP WEB - V2 - REFATORAR/PROJETO.md:33`: quedas recorrentes da instância.
  - `N8N - API/docs/Relatorio_n8n_Promo_Brindes_Marco2026.md:294`: todos os alertas da empresa saem pelo mesmo número de WhatsApp — ponto único de falha.
  - Esse caso foi na linha V3/Evolution Stack (DIVERGÊNCIA HISTÓRICA). A lição vale para o V2.
- **No manual:** o grep por "escaneia|caído|offline|desvinculado" não acha nada.
- **Texto pronto para colar** (ficha Zapp e 9.6):
  > **Se o WhatsApp cair:** o Zapp confere a conexão a cada 5 minutos. Queda curta: aviso amarelo na tela. Reconexão esgotada ou celular desvinculado: aviso por push e e-mail ao administrador e aos supervisores; **só o administrador** reconecta (QR). Mais de 1 hora fora: aviso de hora em hora ao administrador, e as campanhas ficam pausadas até voltar. Além disso, deve existir um alarme de "nenhuma mensagem recebida há X horas em horário comercial", porque em 2026 o número ficou um mês desconectado sem ninguém perceber. Os alertas internos não podem depender só do mesmo número de WhatsApp: precisam de um segundo canal (e-mail ou aviso no sistema). **Pendente com o dono:** com o WhatsApp fora do ar, a mensagem que o atendente tenta mandar falha na hora ou fica guardada para sair quando voltar?

#### C5-LG-12 — LACUNA — O WhatsApp está trocando o telefone por um código de identidade (LID); o cliente pode aparecer duplicado

- **Onde entra:** P05 (o Zapp reconhece o número pelo Singu); DD-03 ("Zapp e Hello leem telefones do Singu"); Parte 7 (Zapp ↔ Singu).
- **O que dizem as fontes:**
  - `EVO API - SUPABASE SELF HOSTED/docs/plano-lid-jid-evolution-50-etapas.md:1-40` (11/08/2026):
    - o WhatsApp passa a entregar um identificador "LID" no lugar do telefone, por imposição da plataforma até cerca do fim de 2026;
    - medido na época: 44.064 registros com LID gravado como se fosse telefone, de 704 números distintos;
    - princípio do plano: "LID é canônico; o telefone vira atributo resolvido".
  - `ZAPP WEB V2 - MELHORIAS/docs/PLANO_ZAPP_WEB_V2_100_ETAPAS.md:360` e seguintes (E31–E40): o mesmo cliente aparece duplicado (caso real de uma empresa cliente).
  - `ZAPP WEB V2 - MELHORIAS/PROJETO.md:23`: 595 de 1.515 contatos do V2 marcados como "LID legado".
- **No manual e no dossiê:** nem o manual nem o dossiê do Zapp citam LID.
- **Texto pronto para colar** (P05 e Parte 7, Zapp ↔ Singu):
  > O WhatsApp está substituindo, aos poucos, o número de telefone por um código interno de identidade (LID). Quando a mensagem chega só com o LID, o Zapp não consegue achar o cliente no Singu pelo telefone, e o mesmo cliente pode virar dois contatos (um com telefone e outro com LID), dividindo o histórico e a carteira. Regra: o Zapp guarda sempre o par LID + telefone. Quando só tiver o LID, procura o telefone já conhecido antes de criar contato novo. Contato que não conseguir resolver vai para uma fila de conferência, nunca vira cadastro novo no Singu. Juntar contatos duplicados altera histórico de atendimento e exige autorização do dono.

#### C5-LG-13 — MELHORIA — A DD-14 precisa dizer o que vale para mídia, logs e duplicatas, não só para mensagens

- **Onde entra:** DD-14 (Parte 10, linha 4849); Parte 9.6 (linha da purga de 730 dias).
- **O que dizem as fontes:**
  - `ZAPP WEB V2 - MELHORIAS/docs/PLANO_ZAPP_WEB_V2_100_ETAPAS.md`, planos de set/2026:
    - apagar mídia vencida, com prazo exemplo de 24 meses (E46, `:475`);
    - "direito ao esquecimento" de um contato (E49, `:496`);
    - apagar logs de auditoria com 180 dias e outros com 30 e 7 dias (E58, `:565`);
    - apagar cerca de 29 mil mensagens duplicadas por erro do webhook (E06, `:171`).
  - Os itens E06, E46 e E49 aparecem como "decisão do dono" em `:913` e seguintes; o E58 não está nessa lista.
  - `HANDOFF_ZAPP_WEB_V2_20260901.md:438`: o pedido de autorização para apagar cerca de 30–35 mil linhas segue em aberto.
  - `DEPLOY OFICIAL - ZAPP WEB/PROJETO.md:57`: "o Zapp nunca apaga contato de verdade" (marca como apagado e mantém).
  - `EVO API - SUPABASE SELF HOSTED/docs/RELATORIO_FINAL_MELHORIAS_20260505.md:103-107`: a Evolution já apaga logs técnicos (alertas com 30/90 dias, eventos com 7/30 dias). São logs técnicos, não mensagens.
  - Se o E06 ou o E58 foram executados no V2: **NÃO VERIFICADO**.
- **Texto pronto para colar** (complemento da recomendação da DD-14):
  > A regra "dados de atendimento não expiram" vale para: mensagens, mídia (fotos, áudios, documentos) e contatos — nada disso é apagado; contato excluído pelo usuário fica só marcado como excluído. **Não** vale para registros técnicos do servidor (fila de webhook, eventos de conexão, alertas), que podem ser limpos por prazo. Para o registro de auditoria (quem fez o quê), a recomendação é guardar sem prazo até o dono decidir, porque é prova. Mensagens duplicadas por erro do sistema e o pedido de "esquecimento" de um cliente (LGPD) só são apagados com autorização do dono, caso a caso.

#### C5-LG-14 — LACUNA (risco) — Mídia de cliente do WhatsApp guardada em pastas abertas por link

- **Onde entra:** Parte 9.6 (Segurança); ficha Zapp Web V2; regra "nenhuma informação sai do sistema".
- **O que dizem as fontes:**
  - `ZAPP WEB V2 - MELHORIAS/docs/PLANO_ZAPP_WEB_V2_100_ETAPAS.md:22` (D4, 01/09/2026): "todos os 7 buckets são públicos", incluindo `whatsapp-media`, `audio-messages` e `team-chat-files`. A correção (E43) estava pendente com o dono (`:454`).
  - Na linha V3: `RESOLVER PR CONFLITO - ZAPP WEB V3/docs/PLANO-50-ETAPAS-zapp-web-v3.md:83-87` — bucket público com mídia real de clientes (`PLANO-DB-50-ETAPAS…:81`: 9,56 GB).
  - Estado atual no V2: **NÃO VERIFICADO**. O manual e o dossiê não falam de bucket do Zapp.
- **Texto pronto para colar** (9.6):
  > | Fotos, áudios e documentos que clientes mandam pelo WhatsApp ficavam em pastas abertas a quem tiver o link, sem login (Zapp V2, set/2026; estado atual não conferido) | Zapp Web V2, armazenamento de mídia | Conferir e, se ainda abertas, fechar com link temporário assinado. Quebra a visualização até a tela acompanhar, então pede uma janela combinada com o dono |

#### C5-LG-15 — LACUNA — DD-25: congelar o Zapp V3 não pode desligar o banco self-hosted; e falta dizer qual número fica no V2

- **Onde entra:** DD-25 (Parte 10, linha 4836); fichas Zapp Web V3, Evolution API Stack e Painel Financeiro da VPS (Parte 6, linhas 3613–3633).
- **O que dizem as fontes:**
  - O banco do V3 (`supabase.atomicabr.com.br`) não é só do Zapp:
    - `REFATORAR - ZAPP WEB V3 - SONET 4.6/PROJETO.md:15,89`: schemas `zapp`, `evo`, `artes`, `financeiro` e `public`;
    - `RESOLVER PR CONFLITO - ZAPP WEB V3/PROJETO.md:20,102`: "`ops`, `vendas`, `financeiro` não podem ser tocados";
    - `ZAPP 3/PROJETO.md:23`: `email_app`, `vendas`, `financeiro`, `ai`, `bpm`.
  - `DEPLOY OFICIAL - ZAPP WEB/docs/2026-05-12-auditoria-bd-self-hosted.md:36,274,413`: a tabela `supplier_pix_keys` (chaves PIX de fornecedores) estava **sem RLS** em mai/2026. Estado atual: NÃO VERIFICADO.
  - O manual diz que o Painel Financeiro usa "banco Supabase na própria VPS (schemas `financeiro` e `vendas`)" (linha 3629) e que o Lux guarda cookies no cofre self-hosted (linha 4077). O manual não diz que é o **mesmo** banco do V3.
  - Número de WhatsApp:
    - `ZAPP WEB - V2 - REFATORAR/PROJETO.md:18`: a instância `wpp2` do V3 é "Promo Brindes production";
    - `ZAPP WEB V2 - INSTALAÇÃO/PROJETO.md:22`: o V2 usa outra Evolution (Evolution GO na Hostinger).
    - O manual (linha 3615) deixa "se atende o mesmo número do V2: NÃO VERIFICADO".
- **Texto pronto para colar** (DD-25, complemento):
  > Ao congelar e aposentar o Zapp V3, desligar **só o aplicativo**. O banco self-hosted onde ele roda também guarda os dados do Painel Financeiro em uso (schemas `financeiro` e `vendas`), as chaves PIX de fornecedores e o cofre de cookies do Lux, que continuam vivos até a onda do Finance (plano-D23: banco antigo fica como arquivo de leitura). Antes de aposentar, o dono precisa decidir qual número de WhatsApp passa para o Zapp V2: até ago/2026, o número comercial de produção da Promo estava na instância `wpp2` do V3/Evolution Stack, e o V2 usava outra conexão. Trocar de sistema sem migrar o número deixa o atendimento sem o histórico.

#### C5-LG-16 — LACUNA — Avisos recorrentes do n8n que a gestão recebia por WhatsApp e não aparecem na Parte 8-B

- **Onde entra:** Parte 8-B (tabela "Fluxos ativos por passo da jornada"); P23, P40, P21, P30 e P36.
- **O que diz a fonte:** `N8N - API/docs/Relatorio_n8n_Promo_Brindes_Marco2026.md` (inventário de 07/03/2026, 373 fluxos, 232 ativos):
  - avisos diários e semanais (`:222-224`, `:285-291`): parcelas vencidas (diário), recebimentos da semana, entregas da semana, material aguardando compra (diário), produto abaixo do estoque mínimo (diário), NF pendente de emissão e lembrete de lanche;
  - `Joga informações Transportadora para NF` (`:111`, `:226`): leva a transportadora para a NF;
  - `freight-quotation` (`:109`): cotação interna;
  - `Sentinela - Alerta Diretoria` (`:46`, `:639`): inativo, ou seja, a diretoria sem alerta de produtividade.
- **Na Parte 8-B (06/12):** o grep por "parcelas vencidas", "recebimentos semanais", "entregas semanais", "aguardando compra", "quantidade faltante" e "Transportadora para NF" dá 0 resultados. A 8-B só viu 80 dos 135 fluxos ativos. Se esses avisos ainda existem: **NÃO VERIFICADO**.
- **Texto pronto para colar** (linha nova na tabela da 8-B):
  > | Avisos de gestão (mar/2026; se ainda ativos: NÃO VERIFICADO) | `notificação-parcelas-vencidas` (diário), `notificação-recebimentos-semanais`, `notificação-entregas-semanais`, `notificação-material-aguardando-compra` (diário), `notificação-quantidade-faltante` (estoque mínimo, diário), `notificação-emitir-nf`, `Joga informações Transportadora para NF` | WhatsApp (Evolution), Bitrix, Bling | **Finance** (parcelas, recebimentos, NF), **Loggi** (entregas, transportadora na NF), **Supply** (aguardando compra), **Estoki** (estoque mínimo); todos os avisos pelo **Zapp**, com segundo canal (e-mail) para os críticos |

#### C5-LG-17 — MELHORIA — Visão: prazo de guarda das gravações e custo de armazenamento sem decisão

- **Onde entra:** ficha Visão V2 (Parte 6, linha 2620 e seguintes, "Gravações [PARCIAL]"); Parte 10 (nova decisão de custo).
- **O que diz a fonte:** `MEDIA  MTX - VISÃO/PROJETO.md`:
  - `:43`: 6 câmeras × 2 Mbps × 24 h ≈ **130 GB por dia**;
  - `:33`: o disco da VPS tinha 52 GB livres;
  - `:63`: destino proposto R2 ou MinIO.
  - O dossiê Visão (`Visao_V2.md:238-242`) mostra camadas quente → morna → fria (Supabase → R2 → Glacier) e uma rotina de retenção sem prazo definido no manual.
- **No manual:** não há prazo de guarda de vídeo nem estimativa de custo.
- **Texto pronto para colar** (ficha Visão, "Pendente com o dono"):
  > Gravar continuamente 6 câmeras gera cerca de 130 GB por dia (≈ 4 TB por mês), mais do que o servidor comporta. A gravação vai para armazenamento em nuvem (R2) em camadas. O dono precisa decidir por quantos dias guardar o vídeo contínuo (e se só os trechos com alerta ficam guardados por mais tempo), porque isso define o custo mensal. Até decidir, nada é apagado (regra "nada se apaga sem ordem"), o que faz o custo crescer todo mês.

#### C5-LG-18 — LACUNA — Segredos no Acervo-IA desta fatia e chave da Evolution dada como comprometida

- **Onde entra:** Parte 9.6, linha "Segredos dentro do Acervo-IA" (4777), que hoje lista 3 caminhos.
- **O que dizem as fontes:**
  - A busca automática achou padrão de credencial (valor não copiado) em 40 arquivos desta fatia (lista na seção 3). Exemplos:
    - `N8N - API/PROJETO.md` (token do Portainer e senha do banco do n8n);
    - `ZAPP WEB - DEPLOY - CORREÇÕES/PROJETO.md` (chave da Evolution);
    - `MCP - SUPABASE - LOVABLE CLOUD - FUXICO_V2/PROJETO.md` (chave de acesso do antigo `migrate-helper` do Loggi Flow V2, `:44`, `:134`);
    - `API - LALAMOVE/docs/lalamove_documentacao_completa.md` (marcado "contém credenciais de produção").
  - `REFATORAR - ZAPP WEB V3 - SONET 4.6/PROJETO.md:28-29` (jul/2026): "rotacionar a chave da Evolution (confirmada comprometida e ativa)" e "tornar o repositório privado".
  - O dossiê Loggi não cita o `migrate-helper`. Ele só aparece nos dossiês Match, Task Gifts, Sicoob, Gifts, People Hub e Multiplixe.
  - Rotação: **NÃO VERIFICADO**.
- **Texto pronto para colar** (acrescentar à linha da 9.6):
  > …; também `~/Acervo-IA/projetos-claude/Ti01/N8N - API/PROJETO.md` (Portainer e banco do n8n), `…/ZAPP WEB - DEPLOY - CORREÇÕES/PROJETO.md` (Evolution), `…/MCP - SUPABASE - LOVABLE CLOUD - FUXICO_V2/PROJETO.md` (chave do `migrate-helper` do Loggi Flow V2), `…/API - LALAMOVE/docs/lalamove_documentacao_completa.*`, `…/FRENET/` (vários handoffs) e `…/MCP - SUDOESTE TRANSPORTES/` (lista completa no relatório C5-H8) | Rotacionar e tirar do Acervo; conferir se a chave da Evolution dada como comprometida em jul/2026 já foi trocada |

**Sem achado novo (já coberto pelo manual ou só técnico):**
- O Fuxico de dez/2025 (`PROJETO FUXICO -/docs/FUXICO-Analise-Exaustiva-v3.md:124-145`) sincronizava com o Bitrix24 por `bitrix24-sync`. Isso é DIVERGÊNCIA HISTÓRICA já resolvida pela DD-03/DD-35 (o Fuxico liga o Gmail ao Champions/Supply). O papel descrito (pixel e extensão do Chrome no Gmail) bate com `Fuxico_V2.md` §2.
- A Visão e o MediaMTX (proxy autenticado, versão fixada) já estão no dossiê.
- Os fluxos n8n de Lalamove, Compras, VALE RH e Comercial de mar/2026 já estão na 8-B, com nomes atualizados.


### Parte H9 — C5-H9 — Projetos Claude Ti01: infraestrutura, MCPs, Lovable, VPS (30 projetos)


#### C5-IF-01 — LACUNA — Regra de plataforma: onde roda cada sistema (D40) e papel da VPS

- **Onde entra:** Parte 6 → "Como ler" (linha 1184), como parágrafo novo. Repetir uma linha na Parte 1.3, antes da tabela.
- **O que a fonte diz:**
  - `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md:72`: "**GitHub + Vercel + Supabase** (D40 — Lovable removido de todos os projetos em 26/11): edição entra por PR, Vercel redeploya `main`, migrations por GitHub Actions…".
  - Mesmo arquivo, `:272` (D40) e `:65` (regra 19): segredos ficam no env da Vercel e em `supabase secrets`.
  - `PORTAINER/docs/RELATORIO-FINAL-hardening-26072026.md:92-106`: a VPS tinha 65 stacks em 26/07/2026, entre elas n8n, Evolution, Supabase self-hosted, Metabase, Typebot, OpenWebUI, DocuSeal, Hermes, OpenClaw, os painéis cotações/financeiro/compras, `zapp-web-prod`, `promo-gifts-web`, `fechamento-artes` e os MCPs.
  - Os 15 `PROJETO.md` "MCP - SUPABASE - LOVABLE CLOUD - …" (ex.: `MCP - SUPABASE-LOVABLE CLOUD - PROMO SUPPLY_V2/PROJETO.md:11-16`) documentam a saída de cada banco do Lovable Cloud para conta própria (set/2026).
- **Conferência:** o grep de "D40" no manual não acha nada. O manual cita a Vercel e o banco ficha a ficha, mas não escreve a regra geral. Também não diz que `promo-gifts-web` e `zapp-web-prod` já rodaram na VPS (0 ocorrências).
- **Texto pronto para colar:**

> **Onde roda cada coisa (regra do dono, plano-D40, 26/11/2026).** Todo sistema do ecossistema segue o mesmo padrão. O código fica no GitHub (`adm01-debug`), com mudança só por PR. A tela fica na **Vercel**, onde o merge na `main` é o deploy. O banco fica num **projeto Supabase próprio** por sistema, e as migrations vão por GitHub Actions na merge. Os segredos ficam no env do projeto Vercel e em `supabase secrets`, nunca no código. **O Lovable foi removido de todos os projetos em 26/11.** Endereço `*.lovable.app` ou projeto "Lovable Cloud" é versão antiga.
> A **VPS AtomicaBR** (Docker Swarm, gerida pelo Portainer) não hospeda sistema do ALVO. Ela guarda a infraestrutura e o legado em uso: n8n, Evolution (WhatsApp wpp2), Supabase self-hosted (Zapp V3 e o banco "BrasilMarcas"), os painéis Financeiro, Compras, Cotações e Fechamento Artes, Metabase, Typebot, OpenClaw, Hermes e os servidores MCP. Em jul/2026 também rodavam lá cópias do Zapp (`zapp-web-prod`) e do Gifts (`promo-gifts-web`). A versão que vale é a da Vercel.
> Fontes: plano 00-README:65, :72, :272; Portainer `RELATORIO-FINAL-hardening-26072026.md:92-106`.

#### C5-IF-02 — LACUNA — Regra 17 do dono (VPS) e o risco físico da VPS

- **Onde entra:** Parte 9.6, tabela **Operação**: nova linha. Opcionalmente, também na regra de agentes (5.10 ou "Como ler").
- **O que a fonte diz:**
  - `claude-planos-00-README.md:63` (regra 17): "nunca `apt upgrade`, reboot ou autolock do Swarm; … SSH está desligado por decisão (desde 16/08) — toda operação na VPS é pelo `PORTAINER - MCP`".
  - `PORTAINER/docs/AUDITORIA-PORTAINER-2026-07-16.md:210-219` e `(52dceb).md:206-215`:
    - "Ubuntu 20.04.6 EOL desde mai/2025 — CRÍTICO";
    - "Swarm single-node … Reboot = 100% de downtime — CRÍTICO";
    - "Sem backup off-site automatizado — ALTO".
  - `PORTAINER/PROJETO.md:60`: o autolock do Swarm é "catastrophically risky" em nó único.
  - `AUDITORIA-PORTAINER-2026-07-16.md:221-229` ("Decisões que são suas"): volumes órfãos `minio_data` (13,9 GB) e `mysql_data`, e o Metabase em réplica 0. Nada foi apagado e a decisão ficou com o dono.
- **Conferência:** o grep no manual por "Ubuntu" (só o caminho do WSL), "single-node", "servidor único", "SSH" e "apt upgrade" não acha nada.
- **Texto pronto para colar** (linha da tabela "Operação" de 9.6):

> | A VPS AtomicaBR é **um único servidor** (Swarm de 1 nó). Roda Ubuntu 20.04, sem atualização de segurança desde mai/2025, e não tem backup externo automático. Um reboot derruba tudo de uma vez: n8n, WhatsApp wpp2, os painéis Financeiro, Compras e Cotações e o banco "BrasilMarcas". **Regra do dono (regra 17):** SSH desligado desde 16/08; toda operação na VPS é feita pelo Portainer MCP; nunca `apt upgrade`, reboot nem autolock do Swarm | `PORTAINER/docs/AUDITORIA-PORTAINER-2026-07-16.md:210-219`; plano 00-README:63 | Não mexer na VPS fora do Portainer. A saída é tirar dela o que é do pedido (ondas 4 e 5). Os volumes órfãos (MinIO 13,9 GB e MySQL) ficam guardados até decisão do dono |

#### C5-IF-03 — LACUNA — D23: o banco self-hosted "BrasilMarcas" vira data warehouse do Metabase; conteúdo do banco do Zapp V3

- **Onde entra:**
  - Parte 2.6 (plano para eliminar a duplicação): nova linha.
  - Parte 6, fichas curtas "Painel Financeiro da VPS" (linha 3627) e "Zapp Web V3" (linha 3613).
- **O que a fonte diz:**
  - `claude-planos-00-README.md:250` (D23): "Banco self-hosted 'BrasilMarcas' — **Vira data warehouse só-leitura para o Metabase** (o schema `analytics` já existe: 25 views + 3 matviews); apps são a fonte; cópia por evento/ETL; `financeiro/vendas/logistica/artes` congelados após o corte".
  - `MCP - SUPABASE - SELF HOSTED/docs/HANDOFF_prompt_proximo_chat.md:376`: "Schemas principais: zapp (321 tabelas), evo (189), bpm (41), email_app (33), ai (31)".
  - `claude-planos-16-Sistemas_na_VPS.md:211-212` (releitura de 26/11):
    - "`bpm.*` 41 tabelas **todas vazias** (modelo Pipefy…); sem cron de SLA ativo";
    - "`email_app.*` (5 contas Gmail, 0 mensagens)";
    - "`analytics` (25 views + 3 matviews = DW do Metabase já existe)".
  - `:187`: o Metabase e o Typebot existem como stack, mas nenhum serviço deles está rodando.
- **Conferência:** o manual cita a plano-D23 só para "migram só os títulos em aberto" (linhas 2465 e 3631). "data warehouse", "BrasilMarcas" e "Metabase como DW" não aparecem. "metabase" aparece 2 vezes, sem esse papel. A ficha do Zapp V3 não cita `bpm` nem `email_app`.
- **Texto pronto para colar:**
  - Parte 2.6:

    > **Banco self-hosted "BrasilMarcas" (VPS) → data warehouse só-leitura (plano-D23).** Depois do corte, os schemas `financeiro`, `vendas`, `logistica` e `artes` ficam congelados, e nenhum sistema novo grava neles. O banco passa a ser só a base de relatórios do **Metabase**: recebe cópia dos sistemas (por evento ou ETL) no schema `analytics`, que já tem 25 views e 3 matviews. Os sistemas do ALVO continuam sendo a fonte da verdade. Hoje o Metabase está parado (réplica 0). Fonte: plano 00-README:250; plano 16:187, :212.

  - Ficha "Zapp Web V3", acrescentar:

    > O banco self-hosted do V3 tem, além de `zapp` e `evo`, os schemas `bpm` (41 tabelas de fluxo/SLA no modelo Pipefy, **todas vazias**, só modelo de tabela), `email_app` (Gmail/IMAP; 5 contas, 0 mensagens) e `ai` (31). Nada disso tem dado a portar. O `bpm` serve de referência para o padrão de prazo P3/P5, e o `email_app` entra na decisão do e-mail (Fuxico × Zapp, Parte 10). Fonte: `HANDOFF_prompt_proximo_chat.md:376`; plano 16:211-212.

#### C5-IF-04 — MELHORIA (DD-14 / plano-D35) — Bancos antigos com histórico de WhatsApp: proteger contra desativação

- **Onde entra:** Parte 10, DD-14 (linha 4849), como complemento da recomendação. Também na Parte 6, ficha Zapp Web V2 ou "Conflitos".
- **O que a fonte diz:**
  - `LOVABLE - MCP/docs/HANDOFF_v3_ZAPP_WEB_MIGRATION (9284a9).md:16`: "Supabase ANTIGO (legacy) `allrjhkpuscmgbsnmjlv` (somente leitura, **pode ser desativado pós-cutover**)".
  - Mesmo arquivo, `:30`: "43.293 registros migrados" para o antigo "FATOR X" `tdprnylgyrogbbhgdoik` em 14/04/2026.
  - Mesmo arquivo, `:35` e `:136`: "Fase 7 — Decommission legacy: Drop `legacy_staging` após 30 dias".
  - `LOVABLE - MCP/docs/ZAPP_WEB_Diagnostico_Webhook.docx:48-50` (abr/2026): a instância wpp2 tinha **1.175.943 mensagens, 9.987 contatos e 8.094 chats**. Esse histórico está hoje no schema `evo` do banco da VPS. Segredo em `ZAPP_WEB_Diagnostico_Webhook.docx`.
- **Conferência:**
  - `allrjhkpuscmgbsnmjlv`: 0 ocorrências no manual, em `sistemas/` e em `anexos/`.
  - `tdprnylgyrogbbhgdoik`: só no dossiê Fator X §1, como "abandonado". O manual não diz que ele guarda histórico de clientes.
  - A DD-14 fala só da purga de 730 dias dentro do Zapp V2.
- **Texto pronto para colar** (complemento da DD-14):

> **Também ficam protegidos (não desativar, pausar ou apagar sem decisão do dono):** os bancos antigos que guardam conversas de WhatsApp com clientes. São eles: (a) `allrjhkpuscmgbsnmjlv`, banco do Zapp V1 no Lovable (o plano de migração de abr/2026 previa desativá-lo e apagar o `legacy_staging` 30 dias depois); (b) `tdprnylgyrogbbhgdoik`, o antigo "FATOR X", que recebeu 43 mil registros migrados em 14/04/2026 e o webhook do wpp2 desde 13/04; (c) o schema `evo` do banco da VPS, com o histórico do wpp2 (cerca de 1,18 milhão de mensagens e 10 mil contatos em abr/2026). Até a regra de backup (plano-D35), valem "zero perda" e "proibido excluir". Fontes: `LOVABLE - MCP/docs/HANDOFF_v3_ZAPP_WEB_MIGRATION (9284a9).md:16,30,35`; `ZAPP_WEB_Diagnostico_Webhook.docx:48-50`.

#### C5-IF-05 — MELHORIA (NÃO VERIFICADO) — Knowledge Base dos projetos Lovable: confirmar se foi guardada

- **Onde entra:** Parte 9.6, tabela **Operação**, ou `anexos/COBERTURA-DAS-FONTES.md`.
- **O que a fonte diz:**
  - `LOVABLE - MCP/docs/lovable_executive_report.md:20`: "Total de Memories (KB) 1.834" em 42 projetos, em 13/04/2026.
  - Mesmo arquivo, `:114` em diante: as categorias incluem regras de negócio.
  - `LOVABLE - API/docs/LOVABLE_API_GUIDE.md` §5 e §7: inventário de 35 projetos e 1.219 memórias, com caminhos `business-rules/…`.
  - O relatório recomenda "Manter backups de Knowledge Base".
  - O Lovable saiu de todos os projetos em 26/11 (D40).
- **Conferência:**
  - Não achei export dessas memórias em `~/Acervo-IA`: não há `sistemas/lovable`, e o `find` por memórias do Lovable não acha nada.
  - O manual e os dossiês não citam a KB do Lovable como fonte. "Knowledge" aparece 1 vez, sobre o Fator X.
  - Pode ter havido export fora do Acervo: **NÃO VERIFICADO**.
- **Texto pronto para colar:**

> | As "memórias" (Knowledge Base) dos projetos no Lovable eram cerca de 1.834 em 13/04/2026 e incluem a pasta `business-rules/` de cada sistema. Não se achou cópia delas no Acervo-IA. Com a saída do Lovable (plano-D40), elas podem se perder quando a conta for encerrada | `LOVABLE - MCP/docs/lovable_executive_report.md:20,114`; `LOVABLE - API/docs/LOVABLE_API_GUIDE.md` §5, §7 | Antes de encerrar ou reduzir a conta Lovable, exportar as memórias de cada projeto para o repositório do sistema (`docs/`) (NÃO VERIFICADO se já foi feito) |

#### C5-IF-06 — MELHORIA (processo com IA) — Bancos antigos que conectores e documentos ainda citam: lista "não usar"

- **Onde entra:** Parte 6 → "Como ler", ou junto do "Mapa rápido" (linha 1207), numa tabela nova. Repetir uma linha na Parte 9.6 (Operação).
- **O que a fonte diz:** as memórias dos conectores MCP do Claude.ai (conta Ti01, set/2026) registram estes bancos:

| Sistema | Banco antigo citado (não usar) | Evidência | Oficial no manual/dossiê |
|---|---|---|---|
| Promo Design V2 | `qmwvvvrdufjpgkcorjeb` | `MCP - SUPABASE - LOVABLE CLOUD -  PROMO_DESIGN_V2/PROJETO.md:258` | `fygxlswpkjtjpcefjfty` |
| Estoki V2 | `wrhidiguevvnqywlueps` | `MCP - … - ESTOKI_V2/PROJETO.md:273` | `ookjbflsnoefnsixrspc` |
| SINGU V2 | `hjhthvzwtvwgdrochcam` | `MCP - … - ESTOKI_V2/PROJETO.md:274` | `pgxfvjmuubtbowutlide` |
| Promo Lux V2 | `pesfxhlbsjfmlysdkzhr` | `MCP - SUPABASE-LOVABLE CLOUD - PROMO LUX - V2/PROJETO.md:261` | `pttzwlbidamibjssqiqb` |
| Departamento Pessoal V3 | `ciziytrrjjotlsjzshnm` | `MPC - … - DEPARTAMENTO_PESSOAL_V3/PROJETO.md:258` | `frjbfeamybqsejlvmqbl` |
| Multiplixe V2 | `gyqtndkjvwvtkfeaxtlv` | `MCP - … - MULTIPLIXE/PROJETO.md:257` | `ywsblgsikhiscvpmopkp` |
| Promo Supply V2 | `trwgmplubeqxrxpncdgf` (projeto do Lovable, vazio) | `MCP - SUPABASE-LOVABLE CLOUD - PROMO SUPPLY_V2/PROJETO.md:265-266` | `lmypcdfsrgfftzhxawao` (real) |

  - O Sentinela também registra que, em Lalamove V2, Promo Champions V2 e Fuxico V2, a chave "service_role" cadastrada no conector é na verdade a chave pública (anon). Isso estava pendente em set/2026: `SUPABASE – SENTINELA V2 - MCP/PROJETO.md:21-22`.
  - As URLs `*.lovable.app` de abr/2026 estão em `LOVABLE - MCP/docs/lovable_projects_inventory.md:9-21`. Exemplos: Gifts = `criar-together-now`, Zapp = `pronto-talk-suite`, Champions = `championgifts`. O "GIFT STORE" (`LOVABLE - API/PROJETO.md:17`) é o nome antigo do catálogo e orçamento, hoje Promo Gifts V4.
- **Conferência:** os 7 refs da tabela têm 0 ocorrências no manual (grep), e `trwgmp…` tem 0 também nos dossiês. Os refs antigos de Hello, Fast, Task, Visão, People Hub e Fator X **já estão** nos dossiês e não entram aqui.
- **Texto pronto para colar:**

> **Bancos antigos que ainda aparecem em conectores e documentos: não usar.** Os conectores MCP criados no Claude.ai em set/2026 e vários documentos antigos apontam para bancos do Lovable que não são os oficiais. Design `qmwvvvrdufjpgkcorjeb`, Estoki `wrhidiguevvnqywlueps`, Singu `hjhthvzwtvwgdrochcam`, Lux `pesfxhlbsjfmlysdkzhr`, DP `ciziytrrjjotlsjzshnm`, Multiplixe `gyqtndkjvwvtkfeaxtlv` e Supply `trwgmplubeqxrxpncdgf` (vazio) são versões antigas. O banco oficial é o da ficha de cada sistema. **Regra para agentes de IA:** antes de ler ou gravar, conferir qual projeto respondeu e comparar com o ref oficial do `AGENTS.md` do repositório. Conector que responde com outro ref deve ser corrigido ou removido. Endereço `*.lovable.app` também é versão antiga (D40). Fontes: memórias "MCP - SUPABASE - LOVABLE CLOUD - …" (Ti01), linhas 257-274; `SUPABASE – SENTINELA V2 - MCP/PROJETO.md:21-22`.

#### C5-IF-07 — DIVERGÊNCIA HISTÓRICA — OpenClaw com 6 agentes por departamento e Hermes no Slack, fora do Fator X; Typebot

- **Onde entra:** Parte 6 §7 "Plataforma e IA" (ficha Fator X V2 ou Cérebro): nota de destino. Se o dono ainda não decidiu, nova linha na Parte 10.
- **O que a fonte diz:**
  - `OPEN CLAW - VPS/PROJETO.md:27`: "6 specialized agents created (Admin/main, comercial, financeiro, compras, artes, logistica) — each with isolated workspaces… memory… vector indexes".
  - Mesmo arquivo, `:86`: o cérebro é DeepSeek.
  - Mesmo arquivo, `:39`: "WhatsApp channel setup using a number distinct from wpp2" (pendente).
  - `HERMES AGENT - VPS/PROJETO.md:23-24,31`: o Hermes na VPS usa cérebro DeepSeek, canal Slack, e manda briefings diários e semanais de operação.
  - Plano 16 (`claude-planos-16-Sistemas_na_VPS.md:187-188`): a stack do Typebot existe, mas não roda. O OpenClaw roda e foi classificado como "não é bot de negócio".
  - README `:254` (D27): "Todos [os bots] nascem no Fator X V2 (… atendimento/qualificação L1 que hoje é Typebot/n8n …); ZAPP V2 é só transporte; … nenhum app constrói bot próprio".
- **Conferência:**
  - O manual trata o OpenClaw só como gateway do Fator X (dossiê Fator X:361, 454).
  - Não registra os 6 agentes departamentais nem o WhatsApp com número próprio.
  - O Hermes da VPS (agente de operação) não tem destino. O manual cita só o repositório `hermes-promo`.
  - "Typebot": 0 ocorrências no manual.
- **Texto pronto para colar** (nota na ficha Fator X V2):

> **Agentes fora do Fator X (situação de 2026, a absorver).** Na VPS existem: (a) o **OpenClaw**, com 6 agentes por departamento (Administração, Comercial, Financeiro, Compras, Artes e Logística), cada um com memória própria e cérebro DeepSeek, e um plano de canal de WhatsApp com número diferente do wpp2; (b) o **Hermes**, agente de operação de TI que conversa pelo Slack e manda resumos diários e semanais; (c) a stack do **Typebot** (bots de atendimento e qualificação, parada). Pelas regras do dono, todo agente e todo bot nasce no Fator X V2 (plano-D22, plano-D27) e todo WhatsApp passa pelo Zapp V2. Os agentes de departamento do OpenClaw viram agentes do Fator X. O OpenClaw fica só como runtime ou gateway. O WhatsApp com número próprio não deve ser ligado fora do Zapp. O Hermes é ferramenta de TI, não sistema de negócio. Fontes: `OPEN CLAW - VPS/PROJETO.md:27,39,86`; `HERMES AGENT - VPS/PROJETO.md:23-24`; plano 00-README:254; plano 16:187-188.

#### C5-IF-08 — DIVERGÊNCIA HISTÓRICA — O Zapp V1 (abr/2026) tinha funil de negócios e pagamento próprio

- **Onde entra:** Parte 6, ficha Zapp Web V2 → "Conflitos", ou Parte 2.3. Uma linha.
- **O que a fonte diz:**
  - `LOVABLE - MCP/docs/ZAPP_WEB_NEW_KB.md:46,56-57,123`: as tabelas `evolution_deals` ("pipeline de vendas") e `evolution_tasks` têm os estágios "novo_cliente", "novo_pedido", "pagamento_pendente" e "pago".
  - `LOVABLE - MCP/docs/FATOR_X_CONSTRAINTS_REFERENCE.md`: deals com 9 estágios no antigo FATOR X.
- **Conferência:** o manual dá o pipeline e o pagamento ao Champions e ao Finance (Parte 1.3) e não registra esse funil antigo no banco do WhatsApp.
- **Texto pronto para colar:**

> Versões antigas do Zapp (V1 no Lovable e o banco antigo "FATOR X", abr/2026) tinham **funil de negócios e de pagamento próprio** (`evolution_deals`: novo cliente → novo pedido → pagamento pendente → pago) e tarefas por contato. No ALVO, o funil é do Champions e o pagamento é do Finance. O Zapp só transporta a conversa. Dados desses funis antigos são histórico e não fonte. Fonte: `LOVABLE - MCP/docs/ZAPP_WEB_NEW_KB.md:46-57,123`.

#### C5-IF-09 — MELHORIA (segurança) — Mais segredos em texto dentro do Acervo-IA (Ti01)

- **Onde entra:** Parte 9.6, tabela **Segurança**, linha "Segredos dentro do Acervo-IA" (hoje com 2 caminhos). Ampliar a coluna "Onde".
- **O que a fonte diz:** foram achados padrões de segredo (valor não copiado; pode haver falso positivo de padrão).
  - Segredo em todos os 15 `PROJETO.md` "MCP - SUPABASE - LOVABLE CLOUD - …" e "MPC - … DEPARTAMENTO_PESSOAL_V3": o manual de recuperação de `service_role` traz a chave de acesso da função `migrate-helper`. A memória do Estoki tem ainda os segredos dos conectores MCP.
  - Segredo em `MCP - CLAUDE/PROJETO.md` e em `MCP - CLAUDE/docs/Bitrix24_MCP_Documentacao_Tecnica_v2.1.md`.
  - Segredo em `PORTAINER/PROJETO.md`, `PORTAINER/docs/HANDOFF-portainer-mcp-server.md`, `HANDOFF-portainer-mcp-tools-empty.md`, `HANDOFF-portainer-mcp-deploy-dns.md` (e a cópia) e `AUDITORIA-PORTAINER-2026-07-16 (52dceb).md`. Entre eles estão a chave da API do Portainer e a senha do banco do GlitchTip. A própria auditoria pede rotação em `(52dceb).md:225-229`.
  - Segredo em `MCP - SUPABASE - SELF HOSTED/docs/HANDOFF_prompt_proximo_chat.md` e em `docker-compose.yml`.
  - Segredo em `VS CODE - MCP - VPS/docs/HANDOFF-CONTINUACAO.md` e `HANDOFF-SESSAO3.md`.
  - Segredo em `LOVABLE - MCP/docs/ZAPP_WEB_Diagnostico_Webhook.docx` (segredo do webhook).
  - Não aberto: `CREDENCIAIS - API/` e `MCP - SUPABASE - SELF HOSTED/docs/CREDENTIALS.txt`.
- **Conferência:** a linha 9.6 do manual cita só `LALAMOVE - N8N - BITRIX24/PROJETO.md:71` e `Solicitar Pedidos Importadoras/PROJETO.md:36`. O `migrate-helper` é citado só no Match e no Task Gifts. Os outros projetos de onde a chave pode ter saído (Design, Estoki, Fast, Hello, Multiplixe, My Place, People Hub, Singu, Lux, Supply, Visão, DP, Sicoob) não aparecem no manual. No dossiê Sicoob a função está "Desativada (410)".
- **Texto pronto para colar** (substituir a coluna "Onde" da linha):

> `~/Acervo-IA/projetos-claude/Adm01/LALAMOVE - N8N - BITRIX24/PROJETO.md:71`; `~/Acervo-IA/projetos-claude/Ti01/Solicitar Pedidos Importadoras/PROJETO.md:36`; e, na conta Ti01: os 15 projetos "MCP - SUPABASE - LOVABLE CLOUD - …" (chave da função `migrate-helper`; no Estoki, também os segredos dos conectores); `MCP - CLAUDE`; `PORTAINER` (chave da API do Portainer, senha do banco do GlitchTip); `MCP - SUPABASE - SELF HOSTED` (handoff e docker-compose); `VS CODE - MCP - VPS`; `LOVABLE - MCP/docs/ZAPP_WEB_Diagnostico_Webhook.docx`; `CREDENCIAIS - API`. **O que fazer:** rotacionar e conferir, em cada projeto Supabase listado, se a função `migrate-helper` ainda está publicada.

#### C5-IF-10 — DIVERGÊNCIA (nome) — Coordenação de TI

- **Onde entra:** Parte 4.15 (linha 994) e Parte 5.7 (linha 1083). Só uma nota para conferir.
- **O que a fonte diz:**
  - `HERMES AGENT - VPS/PROJETO.md:13`: "Abner Silva is Coordenador de Inovações/TI".
  - `MCP - SUPABASE - SELF HOSTED/PROJETO.md:13`: "Abner Silva, Coordenador de TI e Inovações".
- **Conferência:** o manual (vindo do Bitrix ao vivo em 06/12) diz "**Abner Pereira** na coordenação" de "Tecnologia e Processos".
- **Texto pronto para colar:** nenhum, porque prevalece o Bitrix ao vivo. Sugestão de nota: "Nas memórias das IAs (2026) o coordenador aparece como 'Abner Silva', com o cargo 'Coordenador de TI e Inovações'. É a mesma pessoa; conferir o sobrenome no DP V3."

**Sem achado (já coberto ou só técnico):**
- Cloudflare Tunnel do PC ADM-01 (mar/2026): histórico, coberto pelo anexo do n8n.
- Bitrix24 MCP v2.0/v2.1 (funis, SPAs, departamentos): já em `anexos/BITRIX24-LINHA-DO-TEMPO.md`.
- Chrome MCP, GitHub FOREVER, VS Code MCP, Hermes no PC, spec e código do Lovable MCP, runbooks do Supabase self-hosted: só técnicos.
- Promo Lux `pttzwlbidamibjssqiqb`: igual ao dossiê.
- VINDEX SALES: já citado como antecessor no dossiê Sales Machine §1.
- Os handoffs do VS Code repetem a ordem "execução 100% autônoma, sem pedir confirmação" (`HANDOFF-SESSAO3.md:203`). Isso já está nas regras atuais do dono e não muda o manual.

---


### Parte H10 — C5-H10: memórias de projeto da conta Ti01 (148 pastas)


#### C5-ME-01: nada se apaga no catálogo nem nos contatos
- **Tipo:** LACUNA
- **Onde entra:**
  - Parte 2: regra geral, ao lado de "Nada é apagado" (linha 425);
  - dossiê do Promo Gifts V4;
  - P07.
- **O que dizem as memórias:**
  - `GIFT STORE/rules-and-learnings.md:10`: "nunca desativar nem apagar produto". Se o fornecedor tira o produto, só se zera o estoque (`is_stockout=true`). O produto fica ativo para guardar SEO e histórico.
  - `PADRONIZAÇÃO - BANCO DE DADOS - PRODUTOS/overview.md:27`: exclusão física é proibida; só marcar como apagado.
  - `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/ways-of-working.md:24`: desativar produto exige pedido com autorização.
  - `DEPLOY OFICIAL - ZAPP WEB/overview.md:58`: o Zapp nunca apaga contato de vez; marca como "deleted".
- **Conferência:** o grep por `is_stockout|soft.?delete|exclusão física` não achou nada. A linha 425 só trata de cadastro paralelo.
- **Texto pronto para colar (Parte 2, depois da linha 425):**
  > **Nada se apaga de vez.** Produto que o fornecedor deixou de vender continua no catálogo do Gifts com estoque zero ("esgotado"), para não perder histórico de orçamentos nem a página do site. Desativar um produto exige pedido autorizado. Contato apagado no Zapp ou no Singu só é marcado como apagado; a exclusão de verdade só acontece por pedido do titular (LGPD), pelo caminho da regra 387.

#### C5-ME-02: padrões de cadastro de produto (origem, marca, IPI)
- **Tipo:** LACUNA
- **Onde entra:** dossiê do Gifts (catálogo) e Parte 3, P07.
- **O que dizem as memórias:**
  - `PADRONIZAÇÃO - BANCO DE DADOS - PRODUTOS/overview.md:23-25`:
    - país de origem padrão "China" para todos os fornecedores, por decisão de negócio;
    - marca única "Spot | Stricker";
    - todo produto da Só Marcas é importado.
  - `HIGIENIZAÇÃO BANCO DE DADOS - PRODUTOS/technical-principles.md:12`: brinde importado sem dados de NF-e fica com IPI 0% por padrão; produto nacional tem IPI 0% por regra.
- **Conferência:** o grep por "China", "IPI" e "país de origem" não achou nada no manual.
- **Texto pronto para colar (dossiê Gifts, regras de cadastro):**
  > **Padrões do cadastro de produto (decisão do dono):** país de origem "China" quando o fornecedor não informa; produtos Spot e Stricker com a marca única "Spot | Stricker"; tudo da Só Marcas é importado. IPI: 0% para produto nacional e 0% como padrão para importado sem dado da nota do fornecedor, até chegar a NF-e real. *Confirmar com o Financeiro antes de emitir nota.*

#### C5-ME-03: ruptura, similares e inteligência de estoque do fornecedor
- **Tipo:** LACUNA
- **Onde entra:**
  - P07 (montar orçamento);
  - Parte 4, Compras;
  - dossiê do Gifts.
- **O que dizem as memórias:**
  - `GIFT STORE/overview.md:10`: objetivos do Gifts são "ver também de outros fornecedores", comparação de preço, substituição em caso de ruptura, inteligência de compras e geração de proposta.
  - `GIFT STORE/overview.md:25`: 69 grupos de similares entre fornecedores, cerca de 35% do catálogo coberto.
  - `MÓDULO ESTOQUE - FORNECEDORES/overview.md:8,11,19-20`:
    - a variação do estoque do fornecedor serve de termômetro da demanda;
    - sincronização a cada 15 min, das 7h às 19h;
    - alertas de produto em alta, risco de ruptura, produto parado e oportunidade de negociação;
    - tela de inteligência de mercado no Gifts.
- **Conferência:** o grep por `ruptura|similar` no manual e em `sistemas/Promo_Gifts_V4.md` não achou nada.
- **Texto pronto para colar (P07, coluna de regras):**
  > Se o produto escolhido estiver sem estoque no fornecedor, o Gifts mostra os **similares de outros fornecedores** (mesmo grupo) com preço e estoque, para o vendedor trocar sem refazer a busca. O Gifts acompanha o estoque dos fornecedores ao longo do dia; queda rápida avisa Compras de risco de falta, e produto parado vira oportunidade de negociar preço.

#### C5-ME-04: 88 Brindes
- **Tipo:** DIVERGÊNCIA HISTÓRICA
- **Onde entra:** P07 (lista de fornecedores) e dossiê do Gifts, linha 100.
- **O que dizem as memórias:**
  - `GIFT STORE/overview.md:18,35`: fornecedor novo em cadastro, de Goiânia/GO, sem API, importação manual, markup 2,15.
  - `PADRONIZAÇÃO - BANCO DE DADOS - PRODUTOS/overview.md:18`: a mesma coisa.
  - `PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS/overview.md:33-38`: integrado, mas "sem rotina ativa".
- **Conferência:** `sistemas/Promo_Gifts_V4.md:100` diz "88 Brindes, fora de escopo (README)". O README de 25–26/11 vale mais.
- **Texto pronto para colar (dossiê Gifts, nota da linha 100):**
  > Histórico: a 88 Brindes (Goiânia/GO, sem API) chegou a ser cadastrada com importação manual e markup 2,15; pelo README de 26/11 está fora de escopo. Se voltar, entra por importação manual no Gifts.

#### C5-ME-05: regras do Painel Compras que o Supply precisa copiar
- **Tipo:** MELHORIA
- **Onde entra:** Parte 2, linha 367 (regras dos painéis da VPS, plano-D30); P22 e P23.
- **O que dizem as memórias:** `Painel Compras/painel-de-compras.md:11,27-36`:
  - tipos de pagamento da ordem de compra: Produto, Gravação, Recompra total, Recompra parcial e Complemento;
  - troca e reposição com ciclo Entrada → Quitação, e crédito com o fornecedor;
  - coleta interna e externa: a externa é só de produto, sem gravação, e o destino é sempre PROMO BRINDES;
  - painel com ranking de solicitantes, de quem negocia desconto e de fornecedores.
- **Conferência:** a linha 367 cita o Painel Compras sem essas regras.
- **Texto pronto para colar (acrescentar à linha 367):**
  > Do Painel Compras: cada pagamento ao fornecedor tem um tipo (produto, gravação, recompra total, recompra parcial, complemento); troca e reposição seguem o ciclo entrada → quitação e podem virar crédito com o fornecedor; coleta externa é só de produto sem gravação e o destino é sempre a Promo Brindes; o painel mostra quem mais pede compra, quem mais negocia desconto e os fornecedores mais usados.

#### C5-ME-06: vales e empréstimos a colaboradores sem dono definido
- **Tipo:** CONTRADIÇÃO
- **Onde entra:** Parte 2, tabela de donos do dado; DD nova na Parte 10.
- **O que dizem as fontes:**
  - `Painel Financeiro/overview.md:11,32`: o Painel Financeiro (VPS) tem o módulo "Vales e Empréstimos" a colaboradores.
  - `BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/areas/ecossistema-sistemas.md:14`: decisão de 26/11: "vale: funcionário pede pelo ZAPP V2 e o Promo Finance processa".
  - O dossiê `sistemas/Departamento_Pessoal_V3.md:273-274` mostra que o DP V3 tem `adiantamentos_salariais` e `emprestimos_consignados`.
  - `sistemas/Promo_Finance_V2.md:31` conta 212 vales no painel antigo.
- **Conferência:** o grep por `vale|adiantamento|empréstimo` no manual e em `AUDITORIA-DUPLICACAO-DADOS.md` não achou nada. É dado em dois bancos, contra a DD-03.
- **Texto pronto para colar (Parte 2, nova linha):**
  > | **Vales e empréstimos a colaboradores** | **Recomendação:** o pedido nasce pelo Zapp, o **Finance** paga e o **DP V3** desconta na folha. O dono do registro precisa ser um só, Finance ou DP (decisão de 26/11: "o Finance processa"; o DP V3 já tem tabelas próprias de adiantamento e consignado) — **decisão pendente do dono**. |

#### C5-ME-07: banco da VPS vira arquivo de relatórios (Metabase)
- **Tipo:** LACUNA
- **Onde entra:** Parte 2 e Parte 7; DD-08 (painel da diretoria).
- **O que diz a memória:** `BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/areas/ecossistema-sistemas.md:17`, decisão do dono de 26/11: o banco Supabase da VPS ("BrasilMarcas") vira um banco de relatórios só de leitura (data warehouse) para o Metabase, e os apps são a fonte.
- **Conferência:** o manual só cita o Metabase no DP (linha 3937) e no "Resumo Diário Executivo" (linha 4597). O grep por `data ?warehouse|BrasilMarcas` não achou nada.
- **Texto pronto para colar (Parte 7, relatórios):**
  > **Relatórios da diretoria (decisão do dono, 26/11/2026):** o banco antigo da VPS vira um banco **só de relatórios**, alimentado pelos sistemas, e o Metabase lê dele. Nenhum sistema grava lá dado de operação; quem manda é sempre o sistema dono (Parte 2).

#### C5-ME-08: NFS-e (nota de serviço) e estados onde a Promo vende
- **Tipo:** LACUNA (confirmar com o dono)
- **Onde entra:** P36 (documento fiscal de saída), Parte 4 Financeiro e Parte 1.
- **O que diz a memória:** `BLING - API/overview.md:12-13`:
  - a empresa emite NF-e (produtos) e **NFS-e (serviços)** para clientes grandes;
  - as vendas se concentram em MG, SP, PR, GO e MT.
- **Conferência:** o grep por `NFS` no manual não achou nada. A P36 só fala de NF-e, simples remessa e NF de venda.
- **Texto pronto para colar (P36):**
  > **Nota de serviço:** a Promo também emite NFS-e (serviço, por exemplo gravação faturada à parte) para alguns clientes grandes. *Confirmar com o Financeiro quando ela é usada e por qual empresa do grupo.*

#### C5-ME-09: perfil da empresa (números e regime)
- **Tipo:** LACUNA
- **Onde entra:** Parte 1.1 e linha 446 ("Como a Promo compra e vende").
- **O que dizem as memórias:**
  - `BITRIX24 - AUTOMAÇÕES - JOAQUIM/overview.md:11-12`: cerca de 50 funcionários, cerca de 300 pedidos por mês, cerca de 15 mil SKUs; produção em SP e administração em GO.
  - `Danila/overview.md:13`: regime Simples Nacional.
  - `Danila/overview.md:15`: 10 departamentos internos.
  - `Pagamentos Bitrix via api de bancos/overview.md:12`: entidades "Brasil Marcas, Joaquim Rosa e João Rosa". A linha 969 do manual diz "Brasil Marcas, João Batista, Joaquim Ataides" (plano-D18).
- **Conferência:** o grep por `300 pedidos|Simples Nacional|50 colaboradores` não achou nada. O manual tem só os "15 mil itens" (linha 446) e a meta de 30 pedidos por Closer (linha 857).
- **Texto pronto para colar (fim da linha 446):**
  > Ordem de grandeza (memórias de 2026): cerca de 50 colaboradores e cerca de 300 pedidos por mês. Regime tributário e razão social de cada uma das 3 empresas: conforme o cadastro `empresas` do Finance (DD-17) — *as memórias citam Simples Nacional e grafias diferentes dos nomes das empresas; não usar sem conferir no Finance.*

#### C5-ME-10: cidade da sede
- **Tipo:** DIVERGÊNCIA HISTÓRICA
- **Onde entra:** `anexos/COBERTURA-DAS-FONTES.md`, como nota de cautela. O manual não muda.
- **O que dizem as memórias:**
  - Curitiba/PR:
    - `LOGGI FLOW V2 - MIGRATIONS/overview.md:10`;
    - `MCP - SUPABASE - LOVABLE CLOUD - PROMO FINANCE V2/overview.md:8`;
    - `EVO API - SUPABASE SELF HOSTED/overview.md:10`;
    - `LALAMOVE V2 - MIGRATIONS - CORREÇÃO/overview.md:7`;
    - `MCP - SUPABASE - LOVABLE CLOUD - PROMO CHAMPIONS V2/overview.md:7`.
  - São Paulo: `MCP - SUPABASE - SELF HOSTED/overview.md:8` e `API - LALAMOVE/overview.md:8`.
  - Goiânia: `CONTROLE DE PONTO - SUPABASE + BITRIX24/overview.md:11` ("GO = Goiânia, escritório principal").
- **Conferência:** o manual usa Rio Verde (GO) e São Paulo (SP), linha 98.
- **Texto pronto para colar (COBERTURA):**
  > **Cautela com as memórias das IAs:** várias citam a sede em Curitiba/PR, São Paulo ou Goiânia. O manual usa Rio Verde (GO) para o escritório e São Paulo (SP) para a operação; a cidade das memórias não é fonte.

#### C5-ME-11: regras do ponto (jornada, sábado, faltas)
- **Tipo:** LACUNA
- **Onde entra:**
  - Parte 4, Departamento Pessoal;
  - dossiê do DP V3 (ponto);
  - Parte 5 (todos os cargos).
- **O que dizem as memórias:**
  - `CONTROLE DE PONTO - SUPABASE + BITRIX24/overview.md:20-22`: jornada padrão de 8h48, de segunda a sexta; sábado conta como hora extra, não como jornada; 18 motivos de falta da CLT; fim de semana é folga.
  - `CONTROLE DE PONTO - SUPABASE + BITRIX24/overview.md:31`: as batidas do AtecSoft são lidas de segunda a sábado, a cada 15 min, nas janelas 07–09, 11–14 e 17:30–19. A unidade SP ainda não estava instalada.
  - `BANCO DE DADOS - TIME PROMO/overview.md:14-15`: o Bitrix era a "vitrine" do ponto. É histórico, porque o Bitrix agora é só leitura.
- **Conferência:** o grep por `8h48|sábado` não achou nada. O AtecSoft e o relógio Henry já estão no manual (linhas 2536 e 2576).
- **Texto pronto para colar (Parte 4, DP):**
  > **Jornada:** 8h48 por dia, de segunda a sexta. Trabalho no sábado é sempre hora extra. Faltas seguem os 18 motivos da CLT cadastrados no DP V3. As batidas do relógio chegam ao DP várias vezes ao dia (manhã, almoço e fim do expediente).

#### C5-ME-12: hora extra sobre comissão e diaristas de fim de semana
- **Tipo:** LACUNA
- **Onde entra:** P44 (comissão), Parte 4 DP, cargos de Closer e de Manuseio.
- **O que dizem as memórias:**
  - `Danila/labor-and-billing-principles.md:10-11`: a comissão entra na base da hora extra (Súmula 340 do TST), com valor-hora = (salário fixo + comissões) ÷ 220. O vendedor interno com controle de jornada tem direito à hora extra; o externo (Art. 62, II) não tem.
  - `Danila/overview.md:16`: o manuseio usa diaristas nos fins de semana.
- **Conferência:** o grep por `Súmula|Art. 62|diarista` não achou nada.
- **Texto pronto para colar (P44, regra):**
  > **Hora extra do vendedor:** para o vendedor interno com ponto, a hora extra é calculada sobre o salário **mais** as comissões do mês (Súmula 340 do TST). O vendedor externo sem controle de jornada não recebe hora extra. O DP V3 calcula isso na folha a partir da comissão que o Champions apura.
  >
  > **(Parte 4, Manuseio):** em pico, o manuseio usa diaristas no fim de semana; o DP registra a diária.

#### C5-ME-13: Controladoria (plano de contas, nota × remessa, cobrança)
- **Tipo:** MELHORIA
- **Onde entra:** Parte 4 Financeiro (Controladoria), P36, P41 (cobrança).
- **O que dizem as memórias:**
  - `Danila/overview.md:21-23`: plano de contas em 3 níveis, com centros de custo separados CC-01 a CC-11 (entregue em Excel).
  - `Danila/overview.md:31-32`: SOPs propostos para controlar NF e para ligar a NF de simples remessa à NF de venda, para não haver remessa sem faturamento.
  - `Danila/labor-and-billing-principles.md:20`: cobrança firme, mas sem formato de notificação extrajudicial.
- **Conferência:** a linha 973 já tem "NF de venda até 3 dias após a entrega". Não há controle de "remessa sem venda", nem plano de contas ou centros de custo.
- **Texto pronto para colar (Parte 4, Controladoria):**
  > **Controles da Controladoria:** plano de contas em 3 níveis com 11 centros de custo; toda NF de simples remessa precisa ter a NF de venda correspondente — o Finance lista diariamente as remessas sem venda emitida. Cobrança é firme e educada, sem tom de notificação extrajudicial.

#### C5-ME-14: autorização informal do cliente (reforça a RN-24)
- **Tipo:** DIVERGÊNCIA HISTÓRICA
- **Onde entra:** P17 (linha 620) e regra 7 da Parte 1 (linha 108).
- **O que diz a memória:** `Danila/overview.md:17,19`: os clientes não emitiam pedido de compra formal e a autorização vinha por e-mail ou WhatsApp. Houve um caso real de disputa por pedido autorizado por um ex-colaborador do cliente.
- **Conferência:** a RN-24 (WhatsApp não formaliza) vale mais. O caso reforça a regra.
- **Texto pronto para colar (P17, nota):**
  > Por que a regra existe: já houve cobrança contestada porque o "de acordo" veio de alguém que tinha saído da empresa cliente. Só vale o e-mail corporativo de um **contato ativo cadastrado no Singu** para aquela empresa.

#### C5-ME-15: critérios de homologação de transportadora e fornecedor
- **Tipo:** LACUNA (V5-24, não aplicado)
- **Onde entra:**
  - Parte 4 Compras e Logística;
  - P21–P22 (escolha do fornecedor) e P26 (escolha da transportadora);
  - Supply e Loggi.
- **O que dizem as memórias:** `SCORE - FORNECEDOR/overview.md:22-23,29-32` e `SCORE - FORNECEDOR/engineering-notes.md:15`:
  - transportadora: pontualidade 30%, conservação da carga 25%, preço do frete 20%, cobertura 15%, rastreamento 10%. Quem homologa é Thiago (Logística, mar/2026);
  - fornecedor: preço, prazo, qualidade e histórico de entrega, com homologação por Compras;
  - nota de 0 a 100 em 5 faixas: Excelente, Bom, Regular, Insuficiente, Crítico;
  - alertas de nota baixa e de homologação perto de vencer.
- **Conferência:** o `REGISTRO-DE-MUDANCAS-1.1` lista o V5-24 como não aplicado. O grep por "pontualidade" e "homolog" não trouxe critérios. Pelo Bitrix ao vivo de 06/12 (linha 905), hoje é "Tiago (Analista)", com a coordenação de Andressa e Marcus.
- **Texto pronto para colar (Parte 4, Compras e Logística):**
  > **Homologação (nota de 0 a 100, revisada periodicamente):** transportadora — pontualidade 30%, conservação da carga 25%, preço 20%, cobertura 15%, rastreamento 10% (homologa a Logística); fornecedor — preço, prazo, qualidade e histórico de entrega (homologa Compras). Faixas: Excelente, Bom, Regular, Insuficiente, Crítico. O sistema avisa quando a nota cai ou a homologação vai vencer; abaixo de "Regular" não entra em cotação sem aprovação do coordenador.

#### C5-ME-16: um cartão de Artes por orçamento e etapa do layout visível ao vendedor
- **Tipo:** MELHORIA (possível CONTRADIÇÃO com a P08)
- **Onde entra:** P08 (linha 604) e P07–P11.
- **O que diz a memória:** `BITRIX24 - AUTOMAÇÕES - JOAQUIM/overview.md:49-50,62` (nov/2026):
  - um cartão de Artes por orçamento, com um mockup por item;
  - o vendedor vê em que etapa está o layout sem precisar perguntar;
  - o funil de Orçamentos é a fila de trabalho do vendedor;
  - orçamento só sai com layout.
- **Conferência:** a P08 diz "1 mockup por produto… cada item anda separado". O agrupamento é diferente. O manual não fala da etapa visível ao vendedor.
- **Texto pronto para colar (P08):**
  > O vendedor acompanha, no Champions, a etapa do layout de cada item (na fila, em criação, em aprovação, pronto), sem precisar perguntar a Artes. O orçamento só é enviado ao cliente quando todos os itens têm layout. *Conferir com o dono:* no Bitrix de nov/2026 era um cartão de Artes por orçamento (com um mockup por item); a P08 diz que cada item anda separado.

#### C5-ME-17: regras de cadastro de empresa e de casamento sem CNPJ
- **Tipo:** MELHORIA
- **Onde entra:** Parte 2, linha 431 (casamento), e dossiê do Singu (cadastro de empresas).
- **O que dizem as memórias:**
  - `MURILO - DEV/ways-of-working.md:17-21`:
    - cadastrar só a matriz, salvo pedido de filiais;
    - empresa baixada pode ser cadastrada como inativa;
    - filial que a Receita marca como "matriz: Sim" é tratada como principal;
    - CNPJ sempre no formato XX.XXX.XXX/XXXX-XX.
  - `IMPORTAÇÃO - CNPJÁ/learnings-and-approach.md:11`: sem CNPJ, só casa por nome + cidade ou nome + telefone. Casar só pelo nome é proibido.
  - `IMPORTAÇÃO - CNPJÁ/overview.md:22`: toda importação passa por um único caminho.
- **Conferência:** a linha 431 fala de CNPJ completo e de CNPJ-base + endereço. O grep não achou nada sobre matriz, empresa baixada ou casamento só por nome.
- **Texto pronto para colar (linha 431, acrescentar):**
  > Sem CNPJ, o casamento exige **nome + cidade** ou **nome + telefone**; casar só pelo nome é proibido. No cadastro novo, entra só a matriz (filiais apenas quando o cliente compra por elas); empresa baixada na Receita entra como inativa; CNPJ sempre com máscara completa.

#### C5-ME-18: Compras sem cotação viável e o vendedor na escolha do fornecedor
- **Tipo:** MELHORIA
- **Onde entra:** P21–P22 e Parte 4 Compras (linha 897).
- **O que diz a memória:** `Documentação Compras/overview.md:14-16,22`:
  - quando não há cotação viável, Compras faz um replanejamento de emergência com os gestores;
  - os executivos de vendas participam da escolha do fornecedor na reunião de planejamento.
- **Conferência:** a linha 897 já tem os 3 a 5 fornecedores secundários e o menor preço no topo. Faltam os dois pontos acima.
- **Texto pronto para colar (Parte 4, Compras):**
  > Sem cotação viável (falta, prazo ou preço fora do orçado), Compras chama na hora o vendedor e o gestor para replanejar: trocar produto por similar, mudar prazo ou renegociar com o cliente. Na reunião de planejamento, o vendedor participa da escolha do fornecedor.

#### C5-ME-19: pedido à SPOT/Stricker só com aprovação humana
- **Tipo:** MELHORIA
- **Onde entra:** P22 (linha 634, "pedido automático por API (XBZ, SPOT)").
- **O que dizem as memórias:**
  - `SPOT - STRICKER - MCP - V1/overview.md:30,39`: o passo "confirmar orçamento" no fornecedor só roda depois de uma aprovação humana obrigatória. O passo automático foi desligado de propósito até essa aprovação existir.
  - `API - SPOT (019bc6ae)/learnings-and-practices.md:9`: a API do SPOT só consulta catálogo.
- **Texto pronto para colar (P22):**
  > O envio automático do pedido ao fornecedor (XBZ, SPOT) só acontece depois que o Comprador confere e confirma a ordem de compra no Supply; nada é comprado no fornecedor sem essa confirmação.

#### C5-ME-20: regras práticas de frete e conferência de peso
- **Tipo:** LACUNA
- **Onde entra:** P26, P35 e Parte 4 Logística (linha 909), Loggi.
- **O que dizem as memórias:**
  - `FRENET/learnings.md:11-14`:
    - acima de cerca de 30 kg, Rodonaves é mais barata e rápida que Jadlog;
    - J&T é a mais barata abaixo de 5 kg para capitais;
    - Azul Cargo é a preferida para AC, AM e RO.
  - `FRENET/overview.md:20,26`: só 4 de 761 transportadoras estão ativas, e o peso cobrado passa do declarado em grande parte dos envios, o que gera custo não planejado.
  - `MCP - SUDOESTE TRANSPORTES/ssw-api-notes.md:10-11`: peso cubado = m³ × 300 kg/m³.
  - `BRASPRESS - MCP - V2/overview.md:34`: já existe um mapa de 23 indicadores e uma matriz RACI de logística.
- **Conferência:** o grep por `J&T|Azul Cargo|peso cobrado|cubad` não achou nada. A linha 1111 só fala em "recota com o peso real".
- **Texto pronto para colar (P35):**
  > **Regras práticas:** acima de ~30 kg, priorizar Rodonaves; até 5 kg para capitais, J&T; Norte (AC, AM, RO), Azul Cargo. **Conferência de peso:** o Loggi compara o peso e a cubagem cobrados na fatura da transportadora com o peso real do romaneio; diferença vira ocorrência para contestar.

#### C5-ME-21: decisões pendentes do dono nas memórias
- **Tipo:** LACUNA
- **Onde entra:** Parte 10 (DD novas ou lista de pendências).
- **O que dizem as memórias:**
  - `ZAPP 3/overview.md:113`: a cotação aceita CPF ou só CNPJ?
  - `ZAPP 3/overview.md:114-115`: escala do CSAT e regras de SLA (tipos de violação e base de cálculo).
  - `ZAPP WEB V2 - MELHORIAS/overview.md:27`: quem é o dono do contato no Zapp. Isso trava o aperto das permissões.
- **Conferência:** o grep por `CPF|CSAT|dono do contato` não achou nada na Parte 10. O Zapp tem CSAT [REAL] em código (`sistemas/Zapp_Web_V2.md:126`).
- **Texto pronto para colar (Parte 10, pendências):**
  > | DD-nova | **Cotação para pessoa física?** O Champions e o Gifts aceitam CPF ou só CNPJ? | pendente |
  > | DD-nova | **Dono do contato no Zapp:** recomendação — o vendedor da carteira do Singu é o dono da conversa daquele cliente | pendente |
  > | DD-nova | **CSAT e SLA do atendimento:** escala da nota (1–5 ou 0–10) e o que conta como atraso | pendente |

#### C5-ME-22: termos do glossário que as memórias usam
- **Tipo:** LACUNA
- **Onde entra:** glossário.
- **O que dizem as memórias:**
  - "Pink e Cérebro" aparece como Joaquim (`REUNIÃO DE ALINHAMENTO/overview.md:7`), como Abner (`Painel Financeiro/overview.md:10`, `MCP - SUPABASE - SELF HOSTED/overview.md:8`) e como os dois (`OPEN CLAW - VPS/overview.md:7`).
  - "AtomicaBR / Atômica Brasil" é a infraestrutura e a conta dona do n8n (`N8N - API/overview.md:18-20`).
  - "Zap Webb" é o nome antigo do Zapp (`EVO API - SUPABASE SELF HOSTED/overview.md:11`).
- **Conferência:** o grep por `Pink` não achou nada. "FATOR X" com dois sentidos já está em `sistemas/Fator_X_V2.md:48`.
- **Texto pronto para colar (glossário):**
  > **Pink e Cérebro** — nome da conta de administração usada nas IAs e no Bitrix; nas memórias aparece ora como Joaquim, ora como Abner. Não identifica uma pessoa.
  >
  > **AtomicaBR (Atômica Brasil)** — nome da infraestrutura própria (VPS, domínios `atomicabr.com.br`) e da conta dona do n8n.
  >
  > **Zap Webb** — nome antigo do Zapp Web.

#### C5-ME-23: triagem de candidatos por IA (SELENA/TALON)
- **Tipo:** MELHORIA
- **Onde entra:** DD-09 (recrutamento: Match ou DP) e dossiê do Match. Os bots nascem no Fator X (plano-D13).
- **O que diz a memória:** `AGENTE DE IA - RECRUTAMENTO - SELEÇÃO/overview.md:11-20`:
  - sistema "SELENA/TALON" de triagem;
  - currículo × requisitos da vaga, com nota de aderência;
  - pré-entrevista pelo WhatsApp em tom natural;
  - ranking de candidatos.
  - `AGENTE DE IA - RECRUTAMENTO - SELEÇÃO/approach-and-principles.md:19`: requisitos obrigatórios × desejáveis, e comportamento.
- **Conferência:** o grep por `Selena|Talon` não achou nada. A linha 2879 já tem "triagem por IA" [CONSTRUÍDO].
- **Texto pronto para colar (DD-09, contexto):**
  > Já houve desenho de um bot de triagem ("SELENA/TALON"): nota do currículo contra os requisitos obrigatórios e desejáveis da vaga e pré-entrevista pelo WhatsApp. Onde quer que o recrutamento fique (Match ou DP), o bot nasce no Fator X e conversa pelo Zapp.

#### C5-ME-24: foco comercial em cooperativas
- **Tipo:** MELHORIA
- **Onde entra:** P01–P03 (captação e prospecção) e Parte 4 Comercial (Inteligência de dados).
- **O que dizem as memórias:**
  - `COOPERATIVAS DE CRÉDITO - CADASTRO/overview.md:12`: o foco comercial principal é o grupo Sicoob, com cerca de 60% dos registros.
  - `RASPAGEM INSTAGRAM - AUTOMAÇÃO/overview.md:10-12`: a prospecção mira sete sistemas cooperativos: Sicoob, Sicredi, Cresol, Ailos, Credisis, Uniprime e Unicred.
  - `IMPORTAÇÃO - CNPJÁ/overview.md:14-16`: as cooperativas ficam fora do enriquecimento genérico por CNPJ, porque têm base própria.
- **Conferência:** o Singu tem a hierarquia das cooperativas (`sistemas/Singu_V2.md:30,80`). O manual não diz que elas são o foco comercial.
- **Texto pronto para colar (P03):**
  > **Público principal:** cooperativas de crédito (Sicoob em primeiro lugar, depois Sicredi, Cresol, Ailos, Credisis, Uniprime e Unicred). O cadastro delas vem da base própria do Singu (confederação → central → singular → PAC), não do enriquecimento genérico por CNPJ.

#### C5-ME-25: saída do Lovable Cloud e risco de perder bancos
- **Tipo:** MELHORIA
- **Onde entra:** Parte 9 (ondas, risco da Onda 0.5).
- **O que dizem as memórias:**
  - `MCP - SUPABASE - LOVABLE CLOUD - ESTOKI_V2/overview.md:8-11,23`: decisão de tirar todos os projetos do Lovable. O Supabase do Estoki V2 e do Sales Machine V1 pertence à organização do Lovable, e a posse precisa ser transferida antes de cancelar a assinatura, senão o acesso se perde.
  - `Auditoria de Bancos Lovable/overview.md:11,13`: a lista de cerca de 19 sistemas em migração.
- **Conferência:** o manual cita bancos "ainda sob a conta Lovable Cloud" (linha 2871), mas não tem a regra de ordem nem o risco.
- **Texto pronto para colar (Parte 9, riscos):**
  > **Risco — assinatura do Lovable:** alguns bancos (Estoki V2, Sales Machine V1 e outros ainda no Lovable Cloud) pertencem à conta do Lovable. A assinatura só pode ser cancelada **depois** de transferir a posse de todos para a conta própria; cancelar antes faz perder o acesso aos dados.

**Conferidos e já presentes no manual (sem achado):**
- o ritual diário das 08:20, 08:30–09:12 e 09:20 (`REUNIÃO DE ALINHAMENTO/overview.md:13-15`; manual, linha 831);
- RN-24;
- compra a mais de 2%;
- markup 2,15 e setup mínimo na gravação (P07);
- um número de WhatsApp por vendedor (plano-D7);
- 3 empresas (DD-17);
- não existem entrega direta pelo fornecedor nem material do cliente (linha 446);
- Bitrix só de leitura (DD-02);
- Lia no Fator X;
- People Hub e My Place dentro do DP;
- AtecSoft/Henry;
- nomes do Bitrix ao vivo (Andressa, Abner Pereira, Danila, Thainá como histórico de Compras);
- Lux e cliente "não ativado";
- "FATOR X" com dois sentidos;
- regras do Painel Financeiro sobre NF ligada a vários pedidos e simples remessa (linha 367).

**Regras de trabalho das IAs** (3 próximos passos, "APROVADO", simular cenários, diff mínimo, nunca apagar objeto vazio, credencial nunca no chat) aparecem em dezenas de pastas. Já estão em `~/REGRAS-DOS-AGENTES.md`. Não são matéria do manual do negócio e não viraram achado.


---

## 3. Lista completa dos arquivos da fatia (prova de cobertura)


### Lista H0 — C5-H0 — leitura feita pelo próprio C5: projetos quase vazios (< 4 KB) da Ti01 e memórias gerais da Ti01

Lidos integralmente, com conteúdo: AGENTE DE IA - RECRUTAMENTO - SELEÇÃO (C5-M-03); API - SPOT (técnico); Apify - API (C5-M-02); CODE RABBIT (técnico); DADOS DIVERSOS - IMPORTAÇÃO (técnico; casamento de telefones Polichat/Whaticket × CRM, já no dossiê Singu/Zapp); LUX - INFO (C5-M-02; segredo); LalaMove via Bitrix24 (histórico do fluxo n8n Bitrix→Lalamove; segredo); MCP - COMPUTADOTR LOCAL (técnico); MCP - JINA (técnico); MCP - SUPABASE - LOVABLE CLOUD - PROMO CHAMPIONS V2 (técnico); MCP - SUPABASE - LOVABLE CLOUD - ZAPP WEB V2 (técnico; segredo; registra o incidente em que um agente de teste apagou a tabela de contatos — reforça a regra "produção só leitura"); MCP - VERCEL (técnico); PROMO CHAMPIONS V2 - MIGRATIONS - CORREÇÃO (técnico); PROMO GIFTS - V4 - SUPABASE - CORREÇÕES (técnico); RASPAGEM INSTAGRAM - AUTOMAÇÃO (redes sociais das cooperativas; REGRA 05: casar só dentro do mesmo sistema cooperativo — já coberto pelo Singu; segredo); REPOSITÓRIO - ATOMICABR - GITHUB (C5-M-04); SENTRY - MCP (técnico); SHERLOCK - APIFY - RASPAGEM REDES SOCIAIS (técnico); SKILLS - CLAUDE CODE - VPS (técnico); SKILLS - CLAUDE CODE - VPS (019eb693) (técnico); SPOT - STRICKER - MCP - V1 (C5-M-01); SUPABASE - DEPARTAMENTO PESSOAL - MCP (técnico); SUPABASE - HELLO V3 - MCP (técnico); SUPABASE - PROMO SUPPLY V2 - MCP (técnico); SÓ MARCAS - MCP - V1 (técnico); n8n - Automações (C5-M-06).
Abertos e vazios (só título/instrução de 1 linha): Comercial - Refactor Refine; Comercial - Refatorado (0197f0ca); GIFT STORE - IMPORTAÇÃO PRODUTOS; LOVABLE - HACK; MCP - SUPABASE - LOVABLE CLOUD - ZAPP WEB V2 (não; ver acima) ; PRODUTO - VÁRIOS FORNECEDORES; PROMO CHAMPIONS V2.1 - REDESIGN; PROMO FINANCE V2 - CORREÇÕES; PROMO GIFTS V4 - MCP - SUPABASE - LOVABLE CLOUD; PROMO GIFTS V4 - REDESIGN; PROXYE - SUPABASE; n8n - Lanches; sem-nome (8 projetos: sem-nome, 01a05904, 01a05cd9, 01a05dbe, 01a063ea, 01a066e2, 01a066e4, 01a066e6).
Excluídos sem abrir: Usuarios e Senhas (senhas); Exames Anthony (saúde); DEFESA - AÇÃO TRABALHISTA - DELAINE (jurídico pessoal).

Memórias Ti01 (`~/Acervo-IA/memorias-claude/Ti01/`), lidas integralmente: MEMORIA-GERAL.md; profile.md; topics/ambiente-claude-code.md, communication.md, infrastructure-reference.md (segredo: só IDs de credencial, sem valores), recent-work.md; areas/arquitetura-multiagentes.md, bitrix24-spas.md, ecossistema-sistemas.md, evolution-api-wpp2.md, hermes-agent.md, loggi-flow-v2.md, promo-finance-v2.md, promo-gifts-v4.md, vps-atomicabr.md, zapp-web-v2.md, zapp-web-v3.md. Excluída: areas/obra-residencia.md (pessoal).

#### 4. Segredos vistos (não copiados)
segredo em `Ti01/LalaMove via Bitrix24/PROJETO.md` (chave de produção da Lalamove); `Ti01/LUX - INFO/PROJETO.md` (tokens de webhook do Bitrix); `Ti01/RASPAGEM INSTAGRAM - AUTOMAÇÃO/PROJETO.md` (token Apify e chave PhantomBuster); `Ti01/MCP - SUPABASE - LOVABLE CLOUD - ZAPP WEB V2/PROJETO.md` (chave de API Firebase). Devem ser rotacionados se ainda valerem.

### Lista H1 — C5-H1 — Cobertura dos planos de execução E01–E04 (Champions, Finance, Supply, Gifts)


| Arquivo (`DOCS/`) | Tamanho | Situação |
|---|---|---|
| `claude-planos-execucao-00-INDICE.md` | 3 KB | Lido integralmente |
| `claude-planos-execucao-E01.md` (Promo Champions V2.1; 91 itens, 294 etapas) | 311 KB, 4.931 linhas | Lido por estrutura + busca: todos os títulos; texto de negócio de todos os itens (CH-01..CH-90, RT-21, RT-30, AU-02, AU-23) lido por inteiro; Fase 0 e Fase final lidas; etapas-modelo por amostra. Itens CH-89/90 cortados pelo gerador |
| `claude-planos-execucao-E02.md` (Promo Finance V2; 108 itens, 345 etapas) | 340 KB, 5.756 linhas | Idem: FI-01..FI-73, PA-01..PA-32, RT-27, AU-03, AU-21 lidos por inteiro; FI-62/63/64/72 cortados pelo gerador |
| `claude-planos-execucao-E03.md` (Promo Supply V2; 54 itens, 291 etapas) | 271 KB, 4.404 linhas | Idem: SU-01..SU-50, RT-22, RT-26, RT-29, AU-04 lidos por inteiro; SU-44..SU-50 cortados pelo gerador |
| `claude-planos-execucao-E04.md` (Promo Gifts V4; 36 itens, 250 etapas) | 223 KB, 3.680 linhas | Idem: GI-01..GI-35, AU-05 lidos por inteiro; GI-34 cortado pelo gerador |
| Apoio (fora da fatia, só leitura): `claude-planos-00-README.md` §4, §4.1, §4.2, §7, §7.1, §7.2, §7.3 | — | Lido (referência das regras do dono) |

### Lista H2 — H2 — Cobertura dos planos de execução E05 a E09 (Design, Loggi, Lalamove, Estoki, Fast)


| Arquivo | Sistema | Situação |
|---|---|---|
| `docs/claude-planos-execucao-E05.md` (3.037 linhas, 208 etapas, 25 itens) | Promo Design V2 | **Lido por estrutura + busca.** Os 25 cabeçalhos de item foram lidos na íntegra. As etapas são texto-modelo (conferido por comparação automática). As 21 etapas comuns foram lidas. O item DE-24 vem cortado pelo gerador (texto completo no doc 24). |
| `docs/claude-planos-execucao-E06.md` (4.081 linhas, 276 etapas, 40 itens) | Loggi Flow V2 | **Lido por estrutura + busca.** Os 40 cabeçalhos foram lidos na íntegra (LO-01..36, RT-19/20/28, AU-06). As etapas são texto-modelo. O LO-36 vem cortado. |
| `docs/claude-planos-execucao-E07.md` (1.636 linhas, 113 etapas, 13 itens) | Lalamove V2 | **Lido por estrutura + busca.** Os 13 cabeçalhos foram lidos na íntegra (LA-01..12, AU-05). As etapas são texto-modelo. |
| `docs/claude-planos-execucao-E08.md` (4.702 linhas, 311 etapas, 58 itens) | Estoki V2 | **Lido por estrutura + busca.** Os 58 cabeçalhos foram lidos na íntegra (ES-01..35, RT-01..15/25/28/31..35, AU-07). As etapas são texto-modelo. Os ES-27..35 vêm cortados pelo gerador. |
| `docs/claude-planos-execucao-E09.md` (3.553 linhas, 240 etapas, 37 itens) | Fast Gravações V2 | **Lido por estrutura + busca.** Os 37 cabeçalhos foram lidos na íntegra (FA-01..33, RT-16..18, AU-08). As etapas são texto-modelo. Os FA-17..33 (SPAs de gravação) vêm cortados. |

Apoio (fora da contagem): `docs/claude-planos-execucao-00-INDICE.md` lido integralmente; `docs/claude-planos-00-README.md` §4, §4.1, §4.2, §7, §7.1, §7.2 e §7.3 lidos integralmente.
Nenhum segredo ou documento pessoal encontrado na fatia. Os nomes citados (Heloisa Santos, Matheus Santos, Andressa Galvão) aparecem só com o cargo.
Arquivos de trabalho descartáveis: `~/projetos/_tmp/claude/manual/validacao/srv/H2/` (cabeçalhos extraídos e linhas não repetidas).

### Lista H3 — H3 — Cobertura dos planos de execução E10–E17 (ajudante C5-H3)


| # | Arquivo (em DOCS) | Linhas | Situação |
|---|---|---|---|
| — | `claude-planos-00-README.md` | 360 | Contexto (fora da fatia): lidas §4, §4.1, §4.2, §7, §7.1, §7.2, §7.3 (l. 74–113, 224–338) |
| 1 | `claude-planos-execucao-00-INDICE.md` | 35 | **Lido integralmente** (tabela de estado: todos "não iniciado"; 5 regras comuns; 3.644 etapas / 646 itens) |
| 2 | `claude-planos-execucao-E10.md` (ZAPP Web V2) | 3.284 | **Lido por estrutura + busca**: modelo de etapas lido inteiro 1 vez; todos os títulos e os 30 blocos de item lidos (ZA-01..28, AU-05, AU-18) → achados 01, 02, 03, 04, 10, 15, 19 |
| 3 | `claude-planos-execucao-E11.md` (SINGU V2 + Lux) | 3.038 | **Lido por estrutura + busca**: 25 blocos de item lidos; SI-19..SI-23 **truncados pelo gerador** (texto completo no plano 11 e doc 24 §4) → achados 07, 08, 18 |
| 4 | `claude-planos-execucao-E12.md` (n8n) | 2.688 | **Lido por estrutura + busca**: 27 blocos de item lidos (N8-01..26, AU-12) → achados 10, 11, 12 |
| 5 | `claude-planos-execucao-E13.md` (Bitrix24) | 1.975 | **Lido por estrutura + busca**: 21 blocos lidos; BX-17..BX-19 truncados pelo gerador → achados 10, 13, 14 |
| 6 | `claude-planos-execucao-E14.md` (DP V3 + People Hub + My Place) | 3.302 | **Lido por estrutura + busca**: 35 blocos lidos; DP-11..DP-31 (SPAs do Bitrix) truncados pelo gerador, lido o que restou de cada → achados 05, 06, 09, 17 |
| 7 | `claude-planos-execucao-E15.md` (Fator X) | 1.440 | **Lido por estrutura + busca**: 10 blocos lidos (FX-01..09, AU-10) → achados 04, 05 |
| 8 | `claude-planos-execucao-E16.md` (Hello, Fuxico, Sicoob, Task Gifts, Visão) | 1.563 | **Lido por estrutura + busca**: 14 blocos lidos → achados 06, 13, 15, 16, 18 |
| 9 | `claude-planos-execucao-E17.md` (VPS + Promo Ledger) | 1.971 | **Lido por estrutura + busca**: 22 blocos lidos; IN-01..IN-12 só mandam "ler e confirmar ao vivo as seções do doc 16" (sem regra própria) → achado 09 |

Ferramenta de leitura (descartável): `~/projetos/_tmp/claude/manual/validacao/c5-partes/h3work/` (`extrai.py`, `itens.txt`, `deps.txt`).

### Lista H4 — C5-H4 — Planos do Bitrix "Modelagem de Processos — Sistemas Novos" (Ti01) × Manual


| # | Arquivo (em `PL/`) | Situação | Achados |
|---|---|---|---|
| 1 | `PROJETO.md` | Lido inteiro. Índice dos 43 docs; sem regra de negócio | — |
| 2 | `docs/claude-planos-00-README.md` | Contexto: lidas §4, §7, §7.1 e §7.3 (RN-01..36, D1–D60) | Base de PL-01, 04, 07, 14 |
| 3 | `docs/claude-planos-02-Promo_Finance_V2.md` | Lido inteiro (211 linhas) | PL-05, 07, 09, 10, 11, 13, 14 |
| 4 | `docs/claude-planos-09-Fast_Gravacoes_V2.md` | Lido inteiro (95 linhas) | PL-11, 14 |
| 5 | `docs/claude-planos-10-Zapp_Web_V2.md` | Lido inteiro (101 linhas) | PL-12, 14 |
| 6 | `docs/claude-planos-15-Validacao_Simulacao.md` | Lido inteiro (94 linhas) | PL-07, 09, 11, 12, 14 |
| 7 | `docs/claude-planos-17-Revisao_exaustiva_v4.md` | Lido inteiro (97 linhas) | PL-05, 12, 13, 14 |
| 8 | `docs/claude-planos-19-Patrimonio_Finance_V2.md` | Lido inteiro (181 linhas) | PL-01, 02, 04, 05, 07 |
| 9 | `docs/claude-planos-21-Rastreabilidade_interna_material.md` | Lido inteiro (232 linhas) | PL-03, 06, 07 |
| 10 | `docs/claude-planos-22-Auditoria_solicitacoes.md` | Lido inteiro (83 linhas). Meta-auditoria dos planos ("nada implementado"); sem regra nova além da D35 → AU-18 | Apoio a PL-14 (retenção) |
| 11 | `docs/claude-planos-23-Trilha_auditoria_cadeia_custodia.md` | Lido inteiro (117 linhas) | PL-08, 14 |
| 12 | `docs/claude-planos-24-Auditoria_Bitrix_SPA_a_SPA.md` | Lido pela estrutura e por busca (1.885 linhas): §0–§3, §5 e §6 inteiras; §4 pela estrutura, pela ação de migração dos 124 SPAs e pelos SPAs 1140, 1744, 1752, 1794 e 2264. Comparado com o anexo `BITRIX24-LINHA-DO-TEMPO.md`, que já traz os 124 SPAs | PL-03, 13, 14 |

### Lista H5 — H5 — Fatia "GIFT STORE" (catálogo de produtos do Promo Gifts V4)


**Legenda:**
- **L:** lido integralmente.
- **E:** lido por estrutura + trechos de regra lidos (linhas citadas acima).
- **M:** lido por estrutura (mapeamento coluna a coluna, código, dump ou árvore) + busca de regras no texto inteiro.
- **D:** duplicata exata (md5 igual) do arquivo sem sufixo; não relida.
- **X:** excluído.
- **[S]:** contém possível segredo (ver C5-GS-14).

| # | Arquivo | Situação |
|---|---|---|
| 1 | PROJETO.md | L [S] |
| 2 | docs/ANALISE_COMPLETA_API_SPOT_vs_TABELA.md | M [S] |
| 3 | docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_MAPEAMENTO_SUPABASE.md | E (C5-GS-05) |
| 4 | docs/ANALISE_EXAUSTIVA_BD_CATEGORIAS_XBZ.md | M |
| 5 | docs/ANALISE_EXAUSTIVA_DATAS_COMEMORATIVAS.md | L |
| 6 | docs/ANALISE_EXAUSTIVA_IMPLEMENTACAO_ASIA_27-01-2026.md | M |
| 7 | docs/ANALISE_EXAUSTIVA_PLANO_ASIA_vs_BD (93704f).md | E — versão maior (902 linhas) do nº 8 (C5-GS-01, 05) |
| 8 | docs/ANALISE_EXAUSTIVA_PLANO_ASIA_vs_BD.md | M (versão menor do nº 7) |
| 9 | docs/ANALISE_EXAUSTIVA_PLANO_MELHORIAS_LOVABLE.md | E (imagens; aprovação do Pink) |
| 10 | docs/ANALISE_EXAUSTIVA_PLANO_XBZ_vs_BD.md | E (C5-GS-01) |
| 11 | docs/ANALISE_EXAUSTIVA_TRIGGERS_NOME_SPOT.md | M |
| 12 | docs/ANALISE_MIDIA_XBZ_IMPLEMENTACAO.md | M |
| 13 | docs/ANALISE_TRIGGER_AUTO_LINK_SQUEEZE_METAL.md | E ("aguardando decisão do Pink", :302) |
| 14 | docs/ANALISE_VINCULO_CATEGORIA_VARIACAO.md | E (proposta de herança de variação por categoria) |
| 15 | docs/API_SPOT_STRICKER_DOCUMENTACAO_COMPLETA.md | M [S] |
| 16 | docs/ARQUITETURA_MIDIA_CLOUDFLARE (40ac9e).md | D |
| 17 | docs/ARQUITETURA_MIDIA_CLOUDFLARE.md | M |
| 18 | docs/ARQUITETURA_UNIVERSAL_IMPORTACAO_PRODUTOS (374de6).md | D |
| 19 | docs/ARQUITETURA_UNIVERSAL_IMPORTACAO_PRODUTOS.md | M (proposta "aguardando aprovação") |
| 20 | docs/AUDITORIA_EXAUSTIVA_BD_2026-01-26.md | M |
| 21 | docs/AUDITORIA_EXAUSTIVA_IMPLEMENTACAO_XBZ_27-01-2026.md | M |
| 22 | docs/AUDITORIA_PRODUCT_IMAGES_REAL.md | E (C5-GS-08) |
| 23 | docs/AUTOMACAO_PROCESSAMENTO_PRODUTOS.md | E (pg_cron × manual) |
| 24 | docs/BACKUP_FUNCAO_CLASSIFY_PEN_v1.1.sql | M (código) |
| 25 | docs/BRIEFING_LOVABLE_AGRUPAMENTO_AREAS.md | M |
| 26 | docs/BRIEFING_LOVABLE_AGRUPAMENTO_v3_FINAL.md | M |
| 27 | docs/BRIEFING_LOVABLE_FRONTEND_COMPLETO.md | M [S] |
| 28 | docs/BRIEFING_LOVABLE_IMAGENS_v2.md | E (C5-GS-11) |
| 29 | docs/CATEGORIAS_ARVORE (a00988).html | M (versão anterior, menor, do nº 30) |
| 30 | docs/CATEGORIAS_ARVORE.html | M (árvore de categorias) |
| 31 | docs/CREDENCIAIS_ACESSO_COMPLETO.md | X — arquivo de credenciais; não aberto |
| 32 | docs/DOCUMENTACAO_COMPLETA_ASIA_IMPORT.md | M |
| 33 | docs/DOCUMENTACAO_COMPLETA_IMPORTACAO_SPOT_29-01-2026.md | E (pg_cron de 100 produtos a cada 5 min; gatilhos removidos) |
| 34 | docs/DOC_11_FUNCOES_RPC_CRIADAS.md | M (11 funções: estoque, categorias, busca, curva ABC) |
| 35 | docs/DOC_AJUSTES_PRECIFICACAO_GRAVACAO_METAL_20260209.md | L (C5-GS-02) |
| 36 | docs/DOC_CLASSIFICACAO_UNIVERSAL_EMBALAGEM.md | E (C5-GS-10) |
| 37 | docs/DOC_ESTOQUE_REPOSICAO_SISTEMA.md | E (C5-GS-05) |
| 38 | docs/DOC_FUNCAO_CLASSIFY_BALDE_GELO_MAPEADO.md | M (código de classificação) |
| 39 | docs/DOC_FUNCAO_CLASSIFY_ESPELHO_MAPEADO.md | M |
| 40 | docs/DOC_FUNCAO_CLASSIFY_FONE_OUVIDO_MAPEADO.md | M |
| 41 | docs/DOC_FUNCAO_CLASSIFY_KIT_BANHO_MAPEADO.md | M |
| 42 | docs/DOC_FUNCAO_CLASSIFY_MASSAGEADOR_MAPEADO.md | M |
| 43 | docs/DOC_FUNCAO_CLASSIFY_PEN_MAPEADO.md | M |
| 44 | docs/DOC_FUNCAO_CLASSIFY_REGUA_MAPEADO.md | M |
| 45 | docs/DOC_FUNCAO_CLASSIFY_TABUA_MAPEADO.md | M |
| 46 | docs/DOC_FUNCAO_FN_PARSE_PRODUCT_DIMENSIONS_UNIVERSAL.md | M |
| 47 | docs/DOC_FUNCAO_FN_PARSE_PRODUCT_WEIGHT_UNIVERSAL (e7c2c2).md | D |
| 48 | docs/DOC_FUNCAO_FN_PARSE_PRODUCT_WEIGHT_UNIVERSAL.md | M |
| 49 | docs/DOC_IMPLEMENTACAO_ESTOQUE_MULTI_FORNECEDOR.md | L |
| 50 | docs/DOC_PROCESSO_IMPORTACAO_IMAGENS.md | E (C5-GS-11) |
| 51 | docs/DOC_REFERENCIA_TECNICAS_SQUEEZE_METAL_COMPLETA.md | E (C5-GS-02) |
| 52 | docs/DOC_SISTEMA_AUTO_LINK_COR_CATEGORIA.md | E (C5-GS-13) |
| 53 | docs/DOC_SISTEMA_AUTO_LINK_GRAVACAO_COMPLETO.md | E (áreas de gravação herdadas da categoria) |
| 54 | docs/DOC_SISTEMA_CORES_ASIA_IMPLEMENTADO.md | M |
| 55 | docs/DOC_SISTEMA_DIMENSOES_PESO.md | M |
| 56 | docs/DOC_SISTEMA_GRAVACAO_LOVABLE.md | E (C5-GS-15) |
| 57 | docs/DOC_SISTEMA_PRECOS_GRAVACAO_v4_COMPLETO.md | M (versão anterior do nº 58) |
| 58 | docs/DOC_SISTEMA_PRECOS_GRAVACAO_v5_FINAL.md | E (C5-GS-01, 02) |
| 59 | docs/DOC_SISTEMA_SKU_INTERNO_IMPLEMENTADO.md | E (C5-GS-03) |
| 60 | docs/DOC_attribute_definitions_MAPEADO_SPOT.md | M |
| 61 | docs/DOC_attribute_equivalences_MAPEADO_SPOT.md | M |
| 62 | docs/DOC_attribute_groups_MAPEADO_SPOT.md | M |
| 63 | docs/DOC_category_attributes_MAPEADO_SPOT.md | M |
| 64 | docs/DOC_category_colors_MAPEADO_SPOT.md | M |
| 65 | docs/DOC_category_relationships_MAPEADO_SPOT.md | M |
| 66 | docs/DOC_collection_products_MAPEADO_SPOT.md | M |
| 67 | docs/DOC_collections_MAPEADO_SPOT (48c48f).md | D |
| 68 | docs/DOC_collections_MAPEADO_SPOT.md | M |
| 69 | docs/DOC_color_equivalences_MAPEADO_SPOT.md | M |
| 70 | docs/DOC_color_groups_MAPEADO_SPOT.md | M |
| 71 | docs/DOC_material_equivalences_MAPEADO_SPOT.md | M |
| 72 | docs/DOC_material_groups_MAPEADO_SPOT.md | M |
| 73 | docs/DOC_material_types_MAPEADO_SPOT.md | M |
| 74 | docs/DOC_materials_complete_VIEW_MAPEADO_SPOT.md | M |
| 75 | docs/DOC_mv_product_compositions_MAPEADO_SPOT (f77bd9).md | D |
| 76 | docs/DOC_mv_product_compositions_MAPEADO_SPOT.md | M |
| 77 | docs/DOC_product_attributes_MAPEADO_SPOT (174199).md | D |
| 78 | docs/DOC_product_attributes_MAPEADO_SPOT.md | M |
| 79 | docs/DOC_product_categories_MAPEADO_SPOT (b0a923).md | D |
| 80 | docs/DOC_product_categories_MAPEADO_SPOT.md | M |
| 81 | docs/DOC_product_category_assignments_MAPEADO_SPOT.md | E (C5-GS-12) |
| 82 | docs/DOC_product_comparisons_MAPEADO_SPOT.md | M |
| 83 | docs/DOC_product_faqs_MAPEADO_SPOT.md | E (C5-GS-12) |
| 84 | docs/DOC_product_kit_components_MAPEADO_SPOT.md | M |
| 85 | docs/DOC_product_materials_MAPEADO_SPOT (c80cd2).md | M (versão maior, 954 linhas, do nº 86) |
| 86 | docs/DOC_product_materials_MAPEADO_SPOT.md | M |
| 87 | docs/DOC_product_novelties_MAPEADO_SPOT.md | M |
| 88 | docs/DOC_product_relationships_MAPEADO_SPOT.md | M |
| 89 | docs/DOC_product_tags_MAPEADO_SPOT.md | M |
| 90 | docs/DOC_products_with_materials_MAPEADO_SPOT.md | M |
| 91 | docs/DOC_stock_movements_MAPEADO_SPOT.md | M |
| 92 | docs/DOC_supplier_products_raw_MAPEADO.md | M |
| 93 | docs/DOC_variant_stocks_MAPEADO_SPOT (addc40).md | D |
| 94 | docs/DOC_variant_stocks_MAPEADO_SPOT.md | M |
| 95 | docs/DOC_variation_types_MAPEADO_SPOT (2db738).md | D |
| 96 | docs/DOC_variation_types_MAPEADO_SPOT.md | M |
| 97 | docs/DOC_vw_thermal_products_MAPEADO_SPOT.md | M |
| 98 | docs/FERRAMENTAS_VENDAS_COPYWRITING.md | L (C5-GS-12) |
| 99 | docs/GUIA_FASE2_PROCESSAMENTO_PRODUTOS.md | E (limpeza de nome; script de exclusão em massa, só histórico) |
| 100 | docs/GUIA_IMPLEMENTACAO.md | M |
| 101 | docs/GUIA_REIMPORTACAO_SPOT_COMPLETA.md | M [S] |
| 102 | docs/HANDOFF_SESSAO_XBZ_KITS_20260322.md | E (regras de kit R01–R07; cobertas pela R9.7 da ANÁLISE) |
| 103 | docs/IMPLEMENTACAO_MULTI_FORNECEDOR_CONSOLIDADO.md | E (C5-GS-04) [S] |
| 104 | docs/IMPLEMENTACAO_ORDEM_EXECUCAO.md | L (C5-GS-08) |
| 105 | docs/LEVANTAMENTO_EXAUSTIVO_DATAS_COMEMORATIVAS_COMPLETO.md | E (C5-GS-06) |
| 106 | docs/MANUAL_IMPORTACAO_IMAGENS_SPOT_v3.docx | E — na verdade texto markdown, não .docx (23.683 mídias, 06/02/2026) [S] |
| 107 | docs/MAPEAMENTO_COMPLETO_PRODUCTS_132_COLUNAS.md | M [S] |
| 108 | docs/MAPEAMENTO_EXAUSTIVO_DEFINITIVO_SPOT_SUPABASE.md | M [S] |
| 109 | docs/MAPEAMENTO_EXAUSTIVO_RELACIONAMENTOS_BD.md | M |
| 110 | docs/MAPEAMENTO_FORNECEDORES_BD_OFICIAL.md | L |
| 111 | docs/MAPEAMENTO_categories.md | M (C5-GS-09: `bitrix_id`) |
| 112 | docs/MAPEAMENTO_category_sync_log.md | M (C5-GS-09) |
| 113 | docs/MAPEAMENTO_color_nuances.md | E (R6d, confirmação) |
| 114 | docs/MAPEAMENTO_material_variations.md | M |
| 115 | docs/MAPEAMENTO_product_reviews.md | M |
| 116 | docs/MAPEAMENTO_product_views.md | M |
| 117 | docs/MAPEAMENTO_supplier_materials_v2.md | M |
| 118 | docs/MAPEAMENTO_tags.md | M |
| 119 | docs/MAPEAMENTO_variation_values (e4dcc7).md | D |
| 120 | docs/MAPEAMENTO_variation_values.md | M |
| 121 | docs/MAPEAMENTO_vw_products_with_properties.md | M |
| 122 | docs/PLANO_IMPLEMENTACAO_XBZ_10_FASES.md | E (C5-GS-05; cores R6b) |
| 123 | docs/PROMPT_CONTINUACAO_CLASSIFY_CATEGORIAS.md | E [S] |
| 124 | docs/PROMPT_CONTINUACAO_MIDIA_XBZ.md | E (decisão pendente de mídia, :145) |
| 125 | docs/PROMPT_CONTINUACAO_MIDIA_XBZ_CLOUDFLARE.md | M |
| 126 | docs/PROMPT_CONTINUACAO_XBZ_COMPLETO_v2.md | E [S] |
| 127 | docs/README.md | L (C5-GS-04) |
| 128 | docs/RELATORIO_1_CATEGORIAS_SPOT_API.txt | M (árvore de categorias da SPOT) |
| 129 | docs/RELATORIO_AUDITORIA_EXAUSTIVA.md | M |
| 130 | docs/RELATORIO_VALIDACAO_METAL.md | E (C5-GS-01) |
| 131 | docs/RESPOSTA_LOVABLE_AGRUPAMENTO_v2.md | M |
| 132 | docs/RESUMO_EXECUTIVO_ASIA.md | L |
| 133 | docs/SECAO_TRANSFORMACAO_NAME.md | L |
| 134 | docs/SESSAO_2026-01-23_CONFIG_CATEGORIAS.md | L (C5-GS-07) [S] |
| 135 | docs/SESSAO_2026-01-24_ANALISE_ESCRITORIO.md | L (C5-GS-07) |
| 136 | docs/index.ts | M (código da edge `generate-ai-description`) |
| 137 | docs/product_variants_mapeado.md | M |
| 138 | docs/products_mapeado.md | M |

**Contagem:**

| Situação | Itens |
|---|---|
| L | 12 |
| E | 32 |
| M | 83 |
| D | 10 |
| X | 1 |
| **Total** | **138** |

Fora da contagem: `srv/H5/MANUAL_IMPORTACAO_IMAGENS_SPOT_v3.txt`, arquivo vazio gerado pela conversão.

### Lista H6 — C5-H6 — Fornecedores, catálogo e gravação (18 projetos do Acervo-IA, conta Ti01)


Legenda: **INTEIRO** = lido do começo ao fim · **PARTES** = lidas todas as seções de regra ou decisão · **ESTRUTURA** = títulos, campos e busca por regras (manual de API, laudo de banco, código, dump) · **CÓPIA** = idêntico a outro arquivo (`cmp`) · **EXCLUÍDO** = credenciais, não aberto.

**ANALISE IMPORTAÇÃO - ASIA IMPORT**
- PROJETO.md — INTEIRO
- docs/DIAGNOSTICO_ASIA_IMPORT_ETAPA1.md — INTEIRO
- docs/DIAGNOSTICO_ASIA_IMPORT_ETAPA1 (08341c).md — CÓPIA de DIAGNOSTICO_ASIA_IMPORT_ETAPA1.md
- docs/PLANO_CORRECAO_50_ETAPAS_ASIA_IMPORT.md — ESTRUTURA + busca
- docs/PLANO_CORRECAO_50_ETAPAS_ASIA_IMPORT (c3c48d).md — CÓPIA do anterior
- docs/RELATORIO_A4_TAGS_ASIA_IMPORT.md — INTEIRO
- docs/RELATORIO_FINAL_COMPLETO_ASIA_IMPORT.md — INTEIRO (C5-CT-07)
- docs/RELATORIO_FINAL_CORRECAO_ASIA_IMPORT.md — PARTES (até ~linha 150 + busca)

**ANALISE IMPORTAÇÃO - SÓ MARCAS**
- PROJETO.md — INTEIRO
- docs/AUDITORIA_IMPORTACAO_SO_MARCAS_26-02-2026.md — INTEIRO (C5-CT-01, 03, 07)
- docs/PLANO_IMPORTACAO_IMAGENS_SM_100_TAREFAS.md — ESTRUTURA
- docs/PLANO_IMPORTACAO_SO_MARCAS_v2.md — PARTES (C5-CT-07)
- docs/PLANO_MERGE_VARIANTES_SO_MARCAS.md — ESTRUTURA + busca ("NUNCA deletar")
- docs/RELATORIO_PIPELINE_IMAGENS_SM.md — INTEIRO

**API - ASIA IMPORT**
- PROJETO.md — INTEIRO
- docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA.docx — ESTRUTURA + busca (texto puro); segredo em §2.3 (C5-CT-02, 05, 12)
- docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA (2a269f).docx — CÓPIA do anterior
- docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA (a05878).docx — CÓPIA do anterior
- docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA (eafb5d).docx — CÓPIA do anterior
- docs/ANALISE_EXAUSTIVA_API_ASIA_IMPORT_v2.docx — ESTRUTURA + busca (versão diferente)

**API - SPOT (019bc6ae)**
- PROJETO.md — INTEIRO
- docs/DOCUMENTACAO_TAMANHOS_PESOS_SPOT.md — ESTRUTURA
- docs/DOCUMENTACAO_TAMANHOS_PESOS_SPOT (92bdf9).md — CÓPIA do anterior
- docs/INVENTARIO_CATEGORIAS_SPOT.md — ESTRUTURA
- docs/INVENTARIO_CATEGORIAS_SPOT (fb8162).md — CÓPIA do anterior
- docs/INVENTARIO_CRUZADO_SPOT.md — ESTRUTURA
- docs/INVENTARIO_GRAVACAO_COMPLETO_SPOT.md — ESTRUTURA + busca
- docs/INVENTARIO_GRAVACAO_PRECOS_SPOT.md — ESTRUTURA + trechos de regra (C5-CT-04, 05)
- docs/INVENTARIO_IMAGENS_VIDEOS_SPOT.md — ESTRUTURA
- docs/INVENTARIO_LOCAIS_GRAVACAO_SPOT.md — ESTRUTURA
- docs/INVENTARIO_MATERIAIS_SPOT_STRICKER.md — ESTRUTURA
- docs/INVENTARIO_MATERIAIS_SPOT_STRICKER (bd987d).md — CÓPIA do anterior
- docs/INVENTARIO_MATERIAIS_SPOT_STRICKER (e5d0bc).md — CÓPIA do anterior

**API - SPOT V2**
- PROJETO.md — INTEIRO
- docs/API_SPOT_STRICKER_v2_1.md — ESTRUTURA + trechos 329-420 e 613-660; segredo nas linhas 6-16 (C5-CT-04, 12)
- docs/API_SPOT_STRICKER_v2_1.html — ESTRUTURA (mesmo texto do .md, em outro formato)
- docs/API_SPOT_STRICKER_v2_1 (d1a804).html — CÓPIA do .html
- docs/API_SPOT_STRICKER_v2_1_FINAL.docx — ESTRUTURA (mesmo texto, outro formato); contém segredo
- docs/spotgifts_analise_cirurgica.md — ESTRUTURA; contém segredo (engenharia reversa do portal)
- docs/spotgifts_analise_cirurgica.html — ESTRUTURA (outro formato)
- docs/spotgifts_analise_cirurgica (085425).html — CÓPIA do .html

**API - SÓ MARCAS**
- PROJETO.md — INTEIRO
- docs/ANALISE_EXAUSTIVA_API_SO_MARCAS_BD.md — ESTRUTURA + busca; segredo nas linhas 42-70 (C5-CT-02, 04)

**AUDITORIA - BANCO DE DADOS - PRODUTOS**
- PROJETO.md — INTEIRO
- docs/raio_x_banco_de_dados.md — INTEIRO (números do catálogo; nada que mude processo além de C5-CT-07)
- docs/raio_x_banco_de_dados.html — ESTRUTURA (versão em outro formato do .md)
- docs/raio_x_banco_de_dados.docx — ESTRUTURA (versão em outro formato do .md)
- docs/prompt_novo_chat_cloudflare.md — ESTRUTURA; contém seção de credenciais

**CORREÇÃO CÓDIGO - PROMO GIFTS - V4**
- PROJETO.md — INTEIRO
- docs/auditoria-promogifts-20260524.md — ESTRUTURA (só técnico: SEO, acessibilidade, interface)
- docs/plano-correcoes-20-etapas.md — ESTRUTURA (só técnico; a etapa 1 pedia tornar o repositório privado, mas a decisão do dono é mantê-lo público, linha 24 do dossiê)

**DEPLOY OFICIAL - PROMO GIFTS**
- PROJETO.md — INTEIRO
- docs/REDEPLOY-FASE1-EXECUTION-LOG.md — ESTRUTURA (só técnico; cita 4 segredos do Bitrix e do n8n por nome, sem valor)

**HIGIENIZAÇÃO BANCO DE DADOS - PRODUTOS**
- PROJETO.md — INTEIRO (C5-CT-06)
- docs/mapeamento_banco_dados.docx — ESTRUTURA + §3.7 lida (C5-CT-01)
- docs/relatorio_auditoria_banco.docx — ESTRUTURA (só técnico)

**IMAGENS - SPOT - FASE 02**
- PROJETO.md — INTEIRO
- docs/ANALISE_EXAUSTIVA_TRIGGERS_NOME_SPOT.md — ESTRUTURA (só técnico)
- docs/CREDENCIAIS_ACESSO_COMPLETO.md — EXCLUÍDO (credenciais)
- docs/Cloudflare - Credenciais.txt — EXCLUÍDO (credenciais)
- docs/N8N - Credenciais.txt — EXCLUÍDO (credenciais)
- docs/DOC_PROCESSO_IMPORTACAO_IMAGENS.md — ESTRUTURA (tipos de imagem)
- docs/DOC_image_types.md — ESTRUTURA
- docs/DOC_product_images.md — ESTRUTURA
- docs/ETAPA_01_INVENTARIO_PROCESSOS.md — INTEIRO (v1, inventário inferido de 32 processos; DIVERGÊNCIA HISTÓRICA, C5-CT-09)
- docs/ETAPA_01_INVENTARIO_PROCESSOS (ef8684).md — INTEIRO (v2, diferente: 47 processos com dados reais; C5-CT-09)
- docs/MISSAO_AGENTE_PROCESSOS_50_ETAPAS.md — ESTRUTURA (método genérico de processos, sem regra da Promo)
- docs/MISSAO_AGENTE_PROCESSOS_50_ETAPAS (8fb3db).md — CÓPIA do anterior
- docs/MISSAO_IMPORT_PRINT_AREA_50_ETAPAS.md — ESTRUTURA; contém seção de credenciais
- docs/RESUMO_SESSAO_IMPORTACAO_PRINT_AREA_SPOT.md — ESTRUTURA; provável segredo
- docs/SPOT_Workflow_Documentacao.md — ESTRUTURA (workflow n8n)
- docs/create_pipeline_steps.sql — ESTRUTURA (código)

**PADRONIZAÇÃO - BANCO DE DADOS - PRODUTOS**
- PROJETO.md — INTEIRO (C5-CT-06)
- docs/handoff_padronizacao_produtos.md — PARTES (regras, lacunas, 30 missões; seção de credenciais pulada) (C5-CT-06)

**PADRONIZAÇÃO - ÁREAS GRAVAÇÃO + TÉCNICAS - PRODUTOS - SUPABASE**
- PROJETO.md — INTEIRO (C5-CT-07; a regra UNIF-01 já está no manual, P07)

**PONTUAL - UNIÃO BRINDES - RASPAGEM SITE**
- PROJETO.md — INTEIRO (só cabeçalho)
- docs/uniao_import_COMPLETO.json — ESTRUTURA (campos e contagem; C5-CT-03, 11)
- docs/uniao_import_produtos.json — ESTRUTURA (mesmos 245 produtos, sem a seção de páginas especiais)

**PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS**
- PROJETO.md — INTEIRO; contém segredos (C5-CT-08, 10, 12)
- docs/FONTES_DE_INFORMACAO_PROMO_BRINDES.md — INTEIRO; segredo em §2.3 (C5-CT-03, 05, 11, 12)
- docs/PROMPT_Faxina_Arquitetural_BD_Loop.md — ESTRUTURA (regras técnicas do banco: nunca apagar tabela, mover para archive)
- docs/SPOT_catalogo_campos_produto.md — ESTRUTURA (mapa de campos)
- docs/plano_ingestao_n8n_medallion.md — PARTES (§0 a §7) (C5-CT-08)
- docs/product_images_forensic_report.md — ESTRUTURA (laudo da tabela de imagens)
- docs/product_images_forensic_report (2cfc07).md — CÓPIA do .md
- docs/product_images_forensic_report (7df6a3).md — CÓPIA do .md
- docs/product_images_forensic_report.html — ESTRUTURA (outro formato)
- docs/product_images_forensic_report (2edf0a).html — CÓPIA do .html
- docs/spotgifts_analise_exaustiva.md — ESTRUTURA + §11, §17 e §18 lidas; contém segredo. As faturas da SPOT vencem no mesmo dia (pagamento à vista), o que já está coberto pelo P23 ("importadoras… em geral à vista")

**SUPABASE - CONSERTO - PROMO GIFTS**
- PROJETO.md — INTEIRO (só técnico)
- docs/AUDIT_KILL_SWITCH_MIGRATION.md — ESTRUTURA (só técnico)
- docs/HANDOFF_CLAUDE_CODE.md — ESTRUTURA (só técnico)
- docs/HANDOFF_FASE2_CLAUDE_CODE.md — ESTRUTURA (só técnico)
- docs/HANDOFF_FASE4A_CLAUDE_CODE.md — ESTRUTURA (só técnico)
- docs/PLANO_CORRECAO_20_ETAPAS.md — ESTRUTURA (só técnico)
- docs/PLANO_CORRECAO_20_ETAPAS (6b78a2).md — CÓPIA do anterior
- docs/VALIDACAO_FINAL_F1_F2.md — ESTRUTURA (só técnico)

**XBZ - MCP - V1**
- PROJETO.md — INTEIRO; contém segredos (C5-CT-09, 12)
- docs/ANALISE_DEFINITIVA_API_XBZ_v5.md — ESTRUTURA + §1, §6.8, §7 e §11.2 lidas. O status de pagamento da XBZ já está coberto no dossiê do Supply (linha 122); §16 tem credenciais
- docs/ANALISE_DEFINITIVA_API_XBZ_v5_FINAL.html — ESTRUTURA (outro formato da v5)
- docs/ANALISE_EXAUSTIVA_API_XBZ_v3.html — ESTRUTURA (versão anterior)
- docs/ANALISE_EXAUSTIVA_API_XBZ_v4.html — ESTRUTURA (versão anterior)
- docs/INTEGRACAO_API_XBZ_COMPLETA.md — ESTRUTURA + §3.5 lida (cancelamento; C5-CT-04, 05)
- docs/INTEGRACAO_API_XBZ_COMPLETA (cdccd0).md — CÓPIA do .md
- docs/INTEGRACAO_API_XBZ_COMPLETA.html — ESTRUTURA (outro formato)
- docs/analise_api_xbz.md — ESTRUTURA
- docs/phase1_ruiz.py — ESTRUTURA (código de teste da API do portal)

**XBZ - SCRAPING - IMAGENS**
- PROJETO.md — INTEIRO
- docs/ARQUITETURA_MIDIA_CLOUDFLARE.md — ESTRUTURA; contém seção de credenciais
- docs/CREDENCIAIS_ACESSO_COMPLETO.md — EXCLUÍDO (credenciais)
- docs/Cloudflare - Credenciais.txt — EXCLUÍDO (credenciais)
- docs/N8N - Credenciais.txt — EXCLUÍDO (credenciais)
- docs/Site - Minha Xbz - Credenciais.txt — EXCLUÍDO (credenciais)
- docs/Site - Xbz Brindes - Credenciais.txt — EXCLUÍDO (credenciais)
- docs/DOC_DESCOBERTA_IMAGENS_GALLERY_XBZ_D1_D10.md — ESTRUTURA
- docs/PLANO_50_TAREFAS_SCRAPING_XBZ_D1_D10.md — ESTRUTURA
- docs/PLANO_50_TAREFAS_SCRAPING_XBZ_D1_D10 (99547f).md — CÓPIA do anterior
- docs/PROMPT_CONTINUACAO_SCRAPING_GALLERY_XBZ_D1_D10.md — ESTRUTURA; contém seção de credenciais
- docs/PROMPT_CONTINUACAO_SCRAPING_V3_20260228.md — ESTRUTURA; contém seção de credenciais
- docs/PROMPT_CONTINUACAO_SCRAPING_V3_20260228 (bd1beb).md — CÓPIA do anterior
- docs/analise_api_xbz.md — ESTRUTURA (diferente do arquivo de mesmo nome em XBZ - MCP - V1)

### Lista H7 — C5-H7: cobertura do Acervo-IA, 18 projetos (Ti01)


Legenda:
- **I**: lido integralmente
- **E**: lido por estrutura, com as seções de regra, decisão e processo lidas inteiras
- **D**: duplicata exata de outro arquivo
- **F**: mesmo conteúdo do .md, em outro formato
- **X**: excluído
- **S**: tem segredo (só registrado)

| Projeto | Arquivo | Situação |
|---|---|---|
| API - BITRIX24 | PROJETO.md | I · S |
| API - BITRIX24 | docs/MANUAL-API-BITRIX24-UNIVERSAL.md | E (manual de API de terceiro) |
| API - BITRIX24 | docs/MANUAL-API-BITRIX24-UNIVERSAL.docx | F |
| API - BITRIX24 | docs/MANUAL-API-BITRIX24-UNIVERSAL.html | F |
| API - BITRIX24 | docs/MANUAL-API-BITRIX24-UNIVERSAL (49d33a).md | D de .md |
| API - BITRIX24 | docs/MANUAL-API-BITRIX24-UNIVERSAL (810cea).docx | D de .docx |
| API - BITRIX24 | docs/MANUAL-API-BITRIX24-UNIVERSAL (8ec08a).html | D de .html |
| Auditoria de Bancos Lovable | PROJETO.md | I (método de migração; sem regra de negócio) |
| BANCO DE DADOS - SUPABASE - EMPRESAS | PROJETO.md | I · S |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/ALERTAS_INATIVACAO_EXECUTAR.sql | E (código) → C5-CL-02 |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/ANALISE_EXAUSTIVA_BITRIX_VS_SUPABASE.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/ANALISE_GAPS_RELATEIQ_VS_SINGU.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/ANALISE_GAPS_RELATEIQ_VS_SINGU (c1f54f).md | D |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/ARQUITETURA_BD_SUPABASE.md | I → C5-CL-02 |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/AUDITORIA_BD_CRM_2026-02-10.docx | E (diagnóstico histórico) |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/AUDITORIA_EXAUSTIVA_BD_CRM_2026-02-05.docx | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/AUDITORIA_EXAUSTIVA_BD_CRM_2026-02-08 (651820).docx | E (traz lista de usuários; só nome e cargo, não copiada) |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/AUDITORIA_EXAUSTIVA_BD_CRM_2026-02-08.docx | E (outro conteúdo, não duplicata) |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/AUDITORIA_EXAUSTIVA_COMPLETA_2026-02-04.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/AUDITORIA_MELHORIAS_SUPABASE_2026-02-15.docx | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/CREDENCIAIS_ESTADO_CRM.md | X · S (credenciais; não aberto) |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/DECISOES_ARQUITETURAIS_CRM.md | E · S |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/DIAGRAMA_ERD_COMPLETO.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/DICIONARIO_DADOS_CRM_2026.docx | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/DOCUMENTACAO_BANCO_CRM.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/DOCUMENTACAO_FINAL_CRM.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/DOC_API_BCB_OLINDA_v2.md | E (API de terceiro) → C5-CL-07 |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/DOC_API_BCB_OLINDA_v2 (7e60f0).md | D |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/DOC_PIPELINE_WHATSAPP_CRM.md | E · S |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/DOC_SISTEMA_ALERTAS.md | I → C5-CL-02 |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/DOC_SISTEMA_ALERTAS (2b023c).md | D |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/FLUXOGRAMAS_PROCESSOS.md | I → C5-CL-02, C5-CL-03 |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/GUIA_API_REST.md | E · S |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/GUIA_REDES_SOCIAIS_CRM.docx | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/PLANO_INTEGRACAO_CRM_100MT.md | E (regras e lacunas lidas inteiras) |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/PLANO_INTEGRACAO_CRM_100MT.html | F |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/PLANO_INTEGRACAO_EVOLUTION_API_SINGU.docx | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/PLANO_INTEGRACAO_WORKSPACE_CRM.docx | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/PLANO_MELHORIAS_BD_CRM_10_ETAPAS.docx | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/PLANO_MERGE.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/PROJETO_ESTRUTURA_COOPERATIVAS_CRM.docx | E (§1–3.4 e §6 lidos inteiros) → C5-CL-02 |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/PROPOSTA_VIEWS_DASHBOARD.md | E → C5-CL-02 |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/RAIO_X_CRM_BANCODADOSCLIENTES_020326.docx | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/RAIO_X_SINGULARES_SICOOB_2026-02-18.docx | E (lista de dados) |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/RELATORIO_ANALISE_EXAUSTIVA_BITRIX24.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/RELATORIO_ANALISE_EXAUSTIVA_SINGU.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/RELATORIO_ANALISE_GRUPO_ECONOMICO.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/RELATORIO_AUDITORIA_COMPLETO.md | E · S |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/RELATORIO_AUDITORIA_EXAUSTIVA_FINAL.md | E → C5-CL-03 |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/RELATORIO_AUDITORIA_FINAL.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/RELATORIO_ESTRUTURA_BANCO_CRM.md | E · S → C5-CL-03 |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/RELATORIO_FINAL_COMPLETO.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/RELATORIO_FUNCOES_RPC_STATUS.md | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/RELATORIO_MIGRACAO_CRM_2026-02-06.docx | E |
| BANCO DE DADOS - SUPABASE - EMPRESAS | docs/supabase_crm_schema.sql | E (código) |
| BANCO DE DADOS - TIME PROMO | PROJETO.md | I → C5-CL-04 |
| BANCO DE DADOS - TIME PROMO | docs/LOVABLE_DOC_gestao_time_promo.md | E (estrutura e regras; nenhum dado pessoal) → C5-CL-04, C5-CL-05 |
| BANCO DE DADOS - TIME PROMO | docs/LOVABLE_DOC_gestao_time_promo (8847f2).md | D |
| BLING - API | PROJETO.md | I → C5-CL-10 |
| BLING - API | docs/biblia_bling_api_v1.docx | E (API de terceiro; é HTML) · S |
| BLING - API | docs/biblia_bling_api_v2.docx | E (API de terceiro) |
| BLING - API | docs/guia_bling_api_v3.md | E (API de terceiro) |
| BLING - API | docs/guia_bling_api_v3.html | F |
| BLING - API | docs/guia_bling_api_v3 (e8c5e5).html | D (quase igual ao .html; tamanho 1% maior) |
| CONTROLE DE PONTO - SUPABASE + BITRIX24 | PROJETO.md | I → C5-CL-04 |
| CONTROLE DE PONTO - SUPABASE + BITRIX24 | docs/DOC_LOVABLE_BANCOS_DADOS_PROMO.md | E (dump de esquema, 143 KB) → C5-CL-06 |
| COOPERATIVAS DE CRÉDITO - CADASTRO | PROJETO.md | I · S |
| COOPERATIVAS DE CRÉDITO - CADASTRO | docs/COOP-003_PROMPT_OPERACIONAL.docx | E (regras lidas inteiras) · S → C5-CL-08 |
| COOPERATIVAS DE CRÉDITO - CADASTRO | docs/COOP-005_PROMPT_OPERACIONAL.md | E (v1 superada pela v2) |
| COOPERATIVAS DE CRÉDITO - CADASTRO | docs/COOP-005_PROMPT_OPERACIONAL_v2.md | E (§1 e §3 lidos inteiros) → C5-CL-07 |
| COOPERATIVAS DE CRÉDITO - CADASTRO | docs/COOP-006_PROMPT_OPERACIONAL.md | E (v1 superada pela v2) |
| COOPERATIVAS DE CRÉDITO - CADASTRO | docs/COOP-006_PROMPT_OPERACIONAL_v2.md | E (§1, §2.3 e §4 lidos inteiros) → C5-CL-07, C5-CL-08 |
| COOPERATIVAS DE CRÉDITO - CADASTRO | docs/auditoria_coops_v2.html | E (relatório de dados) |
| COOPERATIVAS DE CRÉDITO - CADASTRO | docs/coop003_workflow_map.html | E |
| COOPERATIVAS DE CRÉDITO - CADASTRO | docs/coop004_revisao_manual.html | E (dados em JavaScript; 352 caracteres de texto) |
| COOPERATIVAS DE CRÉDITO - CADASTRO | docs/phase0_task02_workflows_n8n.docx | E |
| Chat bot Bitrix24 | PROJETO.md | I (sem regra de negócio nova) |
| DEFESA - AÇÃO TRABALHISTA - VITÓRIA | PROJETO.md | X (documento pessoal/jurídico) |
| DEFESA - AÇÃO TRABALHISTA - VITÓRIA | docs/Dossie_Defesa_*.docx | X (documento pessoal/jurídico) |
| GLOSSÁRIO - VOCABULÁRIO - AUTOMAÇÕES | PROJETO.md | I |
| GLOSSÁRIO - VOCABULÁRIO - AUTOMAÇÕES | docs/guia-pratico-promo-brindes.md | E (vocabulário técnico) · S → C5-CL-09 |
| GLOSSÁRIO - VOCABULÁRIO - AUTOMAÇÕES | docs/guia-pratico-promo-brindes.html | F · S |
| IMPORTAÇÃO - CNPJÁ | PROJETO.md | I → C5-CL-07, C5-CL-08 |
| IMPORTAÇÃO - CNPJÁ | docs/MISSAO_CNPJ_50_ETAPAS.md | E (regras lidas inteiras) |
| IMPORTAÇÃO - CNPJÁ | docs/missao_cnpj_50_etapas.html | F |
| IMPORTAÇÃO - CNPJÁ | docs/plano_estrategico_fase7_13.html | E |
| IMPORTAÇÃO - CNPJÁ | docs/plano_novas_fases_matching.md | E |
| IMPORTAÇÃO - CNPJÁ | docs/prompt_continuacao_v7.md | E · S |
| LUSHA - API | PROJETO.md | I |
| LUSHA - API | docs/HANDOFF_LUX_LUSHA_INTEGRATION.md | E · S |
| LUSHA - API | docs/HANDOFF_ORACLE_FASE5.md | E · S |
| LUSHA - API | docs/HANDOFF_ORACLE_V2_LUX.md | E (missão e papéis lidos inteiros) → C5-CL-11 |
| LUSHA - API | docs/LUSHA_API_ENCICLOPEDIA_DEFINITIVA.md | E (API de terceiro) |
| LUSHA - API | docs/LUSHA_API_ENCICLOPEDIA_DEFINITIVA.html | F |
| LUSHA - API | docs/LUSHA_MAPA_COMPLETO_SISTEMA.md | E (API de terceiro) |
| LUSHA - API | docs/LUSHA_NOVAS_FUNCIONALIDADES_ANALISE.md | E |
| LUSHA - API | docs/PROMPT_CONTINUACAO_ANALISE_LUSHA.md | E · S (seção de credenciais) |
| LUSHA - API | docs/PROMPT_CONTINUACAO_ANALISE_LUSHA (074aec).md | D · S |
| LUSHA - API | docs/lusha_api_guia_definitivo.html | E (API de terceiro) |
| LUX - RASPAGEM INFO - LINKEDIN | PROJETO.md | I |
| MCP - SUPABASE - LOVABLE CLOUD - PROMO FINANCE V2 | PROJETO.md | I (migração técnica) |
| MURILO - DEV | PROJETO.md | I · S → C5-CL-08 |
| PROMPTS - MODELOS | PROJETO.md | I |
| PROMPTS - MODELOS | docs/PROMPT_AUDITORIA_MIGRACAO_DB_v1.md | E (modelo de prompt) |
| PROMPTS - MODELOS | docs/PROMPT_AUDITORIA_MIGRACAO_DB_v1 (d7ec2f).md | D |
| PROMPTS - MODELOS | docs/PROMPT_AUDITORIA_SISTEMA_v2.md | E |
| PROMPTS - MODELOS | docs/claude-GOAL_AUDITORIA_10-10.md | E |
| PROMPTS - MODELOS | docs/prompt-auditoria-100-etapas-v2.md | E |
| PROMPTS - MODELOS | docs/prompt-plano-200-etapas.md | E |
| SALES PRO (019be1d0) | PROJETO.md | I |
| SALES PRO (019be1d0) | docs/ALINHAMENTO_TAREFAS_SALESPRO.md | E |
| SALES PRO (019be1d0) | docs/AUDITORIA_FUNCIONALIDADES_SALESPRO.md | E |
| SALES PRO (019be1d0) | docs/AUDITORIA_FUNCIONALIDADES_SALESPRO_v2.md | E |
| SALES PRO (019be1d0) | docs/AUDITORIA_FUNCIONALIDADES_SALESPRO_v2 (5dcb4f).md | D |
| SALES PRO (019be1d0) | docs/RELATORIO_CORRECAO_BUILD.md | E |
| SALES PRO (019be1d0) | docs/RELATORIO_CRIACAO_AUTOMATICA_COMPLETO.md | E |
| SALES PRO (019be1d0) | docs/RELATORIO_CRIACAO_AUTOMATICA_COMPLETO (437caa).md | D |
| SALES PRO (019be1d0) | docs/RELATORIO_SEGUNDA_RODADA_MELHORIAS.md | E |
| SUPABASE - PROMO FINANCE-V2 - MCP | PROJETO.md | I · S |
| SUPABASE - PROMO FINANCE-V2 - MCP | docs/HANDOFF.md | E · S |
| SUPABASE - PROMO FINANCE-V2 - MCP | docs/exec_sql-bootstrap.sql | E (código) |

#### 4. Aviso operacional

- No passo de conversão para texto, o script criou sem querer uma cópia do arquivo de credenciais em `~/projetos/_tmp/claude/manual/validacao/srv/H7/BANCO DE DADOS - SUPABASE - EMPRESAS__CREDENCIAIS_ESTADO_CRM.md.txt`. A cópia **não foi lida**. Também não foi apagada, porque a regra do dono proíbe excluir arquivos. Quem coordena decide se ela sai.
- As outras cópias em `srv/H7/` repetem os segredos que já estão nos documentos de origem (lista na seção 1). Estão dentro da pasta de validação e não foram para nenhuma saída.

### Lista H8 — C5-H8 — Logística (Lalamove, Braspress, Frenet, Sudoeste, Loggi), Zapp/Evolution, Fuxico, Visão e n8n


"Segredo em …" marca um padrão de credencial achado por busca automática. O valor não foi copiado, e o arquivo pode ser
falso positivo (nome de variável). Variantes `.docx`/`.html` têm o mesmo texto do `.md` indicado.

| Arquivo (em `~/Acervo-IA/projetos-claude/Ti01/`) | Situação |
|---|---|
| `API - LALAMOVE/PROJETO.md` | Lido integralmente |
| `API - LALAMOVE/docs/lalamove_api_docs.docx` | Variante de `lalamove_api_docs.md`; lida por estrutura + busca; **segredo em `API - LALAMOVE/docs/lalamove_api_docs.docx`** (padrão de credencial; valor não copiado) |
| `API - LALAMOVE/docs/lalamove_api_docs.html` | Variante de `lalamove_api_docs.md`; lida por estrutura + busca |
| `API - LALAMOVE/docs/lalamove_api_docs.md` | Lido por estrutura + busca |
| `API - LALAMOVE/docs/lalamove_api_docs_v3.docx` | Variante de `lalamove_api_docs_v3.md`; lida por estrutura + busca |
| `API - LALAMOVE/docs/lalamove_api_docs_v3.html` | Variante de `lalamove_api_docs_v3.md`; lida por estrutura + busca |
| `API - LALAMOVE/docs/lalamove_api_docs_v3.md` | Lido por estrutura + busca |
| `API - LALAMOVE/docs/lalamove_deep_audit.docx` | Variante de `lalamove_deep_audit.md`; lida por estrutura + busca; **segredo em `API - LALAMOVE/docs/lalamove_deep_audit.docx`** (padrão de credencial; valor não copiado) |
| `API - LALAMOVE/docs/lalamove_deep_audit.md` | Lido por estrutura + busca; **segredo em `API - LALAMOVE/docs/lalamove_deep_audit.md`** (padrão de credencial; valor não copiado) |
| `API - LALAMOVE/docs/lalamove_documentacao_completa.docx` | Variante de `lalamove_documentacao_completa.md`; lida por estrutura + busca; **segredo em `API - LALAMOVE/docs/lalamove_documentacao_completa.docx`** (padrão de credencial; valor não copiado) |
| `API - LALAMOVE/docs/lalamove_documentacao_completa.html` | Variante de `lalamove_documentacao_completa.md`; lida por estrutura + busca; **segredo em `API - LALAMOVE/docs/lalamove_documentacao_completa.html`** (padrão de credencial; valor não copiado) |
| `API - LALAMOVE/docs/lalamove_documentacao_completa.md` | Lido por estrutura + busca; **segredo em `API - LALAMOVE/docs/lalamove_documentacao_completa.md`** (padrão de credencial; valor não copiado) |
| `API - LALAMOVE/docs/lalamove_internal_api_map.docx` | Variante de `lalamove_internal_api_map.html`; lida por estrutura + busca |
| `API - LALAMOVE/docs/lalamove_internal_api_map.html` | Lido por estrutura + busca; **segredo em `API - LALAMOVE/docs/lalamove_internal_api_map.html`** (padrão de credencial; valor não copiado) |
| `BRASPRESS - MCP - V2/PROJETO.md` | Lido integralmente; **segredo em `BRASPRESS - MCP - V2/PROJETO.md`** (padrão de credencial; valor não copiado) |
| `BRASPRESS - MCP - V2/docs/braspress-endpoints-inventario (7a6613).md` | Duplicata (md5 igual) de `braspress-endpoints-inventario.md`; não relida |
| `BRASPRESS - MCP - V2/docs/braspress-endpoints-inventario.md` | Lido por estrutura + busca |
| `BRASPRESS - MCP - V2/docs/braspress-mcp-v2-analise-roadmap.md` | Lido por estrutura + busca |
| `DEPLOY OFICIAL - ZAPP WEB/PROJETO.md` | Lido integralmente |
| `DEPLOY OFICIAL - ZAPP WEB/docs/2026-05-12-auditoria-bd-self-hosted.md` | Lido por estrutura + busca |
| `EVO API - REPOSITÓRIO GITHUB - 01/PROJETO.md` | Lido integralmente |
| `EVO API - SUPABASE SELF HOSTED/PROJETO.md` | Lido integralmente |
| `EVO API - SUPABASE SELF HOSTED/docs/AUDITORIA_EVOLUTION_API_20260505 (68e646).md` | Duplicata (md5 igual) de `AUDITORIA_EVOLUTION_API_20260505.md`; não relida |
| `EVO API - SUPABASE SELF HOSTED/docs/AUDITORIA_EVOLUTION_API_20260505.html` | Variante de `AUDITORIA_EVOLUTION_API_20260505.md`; lida por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/AUDITORIA_EVOLUTION_API_20260505.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/AUDITORIA_EXAUSTIVA_EVO_API_20260703.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/AUDITORIA_EXAUSTIVA_FATOR_X_VPS.md` | Lido integralmente |
| `EVO API - SUPABASE SELF HOSTED/docs/AUDITORIA_LOVABLE_CLOUD_VS_ZAPP_20260703 (5edd21).md` | Duplicata (md5 igual) de `AUDITORIA_LOVABLE_CLOUD_VS_ZAPP_20260703.md`; não relida |
| `EVO API - SUPABASE SELF HOSTED/docs/AUDITORIA_LOVABLE_CLOUD_VS_ZAPP_20260703.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/HANDOFF_BAILEYS_AUDIT_CONTINUACAO.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/HANDOFF_LID_S15_20260811.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/JORNADA_MENSAGEM_WHATSAPP_COMPLETA.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/PLANO_MELHORIA_ARQUITETURA_20260505.md` | Lido por estrutura + busca; **segredo em `EVO API - SUPABASE SELF HOSTED/docs/PLANO_MELHORIA_ARQUITETURA_20260505.md`** (padrão de credencial; valor não copiado) |
| `EVO API - SUPABASE SELF HOSTED/docs/RELATORIO_EXECUCAO_10_10_20260703 (c047f1).md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/RELATORIO_EXECUCAO_10_10_20260703.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/RELATORIO_EXECUCAO_MELHORIAS_20260703.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/RELATORIO_EXECUCAO_RODADA3_20260704.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/RELATORIO_FINAL_MELHORIAS_20260505.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/RELATORIO_MELHORIAS_VPS_20260503.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/RUNBOOK_METABASE_LIQUIBASE_REPAIR.md` | Lido por estrutura + busca; **segredo em `EVO API - SUPABASE SELF HOSTED/docs/RUNBOOK_METABASE_LIQUIBASE_REPAIR.md`** (padrão de credencial; valor não copiado) |
| `EVO API - SUPABASE SELF HOSTED/docs/VALIDACAO_GAPS_PLANO_MELHORIA_20260505.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/plano-lid-jid-evolution-50-etapas (ad6106).md` | Duplicata (md5 igual) de `plano-lid-jid-evolution-50-etapas.md`; não relida |
| `EVO API - SUPABASE SELF HOSTED/docs/plano-lid-jid-evolution-50-etapas.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/postgresql-na-evolution-api.html` | Variante de `postgresql-na-evolution-api.md`; lida por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/postgresql-na-evolution-api.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/simulacao-sessao2-10-agentes (9c35ce).md` | Duplicata (md5 igual) de `simulacao-sessao2-10-agentes.md`; não relida |
| `EVO API - SUPABASE SELF HOSTED/docs/simulacao-sessao2-10-agentes.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/simulacao-sessao3-10-agentes.md` | Lido por estrutura + busca |
| `EVO API - SUPABASE SELF HOSTED/docs/simulacao-sessao4-10-agentes.md` | Lido por estrutura + busca |
| `FRENET/PROJETO.md` | Lido integralmente; **segredo em `FRENET/PROJETO.md`** (padrão de credencial; valor não copiado) |
| `FRENET/docs/FRENET_API_DOCUMENTACAO_COMPLETA.md` | Lido por estrutura + busca; **segredo em `FRENET/docs/FRENET_API_DOCUMENTACAO_COMPLETA.md`** (padrão de credencial; valor não copiado) |
| `FRENET/docs/FRENET_API_HANDOFF_TECNICO.md` | Lido por estrutura + busca; **segredo em `FRENET/docs/FRENET_API_HANDOFF_TECNICO.md`** (padrão de credencial; valor não copiado) |
| `FRENET/docs/FRENET_HANDOFF_MCP_SERVER.md` | Lido por estrutura + busca; **segredo em `FRENET/docs/FRENET_HANDOFF_MCP_SERVER.md`** (padrão de credencial; valor não copiado) |
| `FRENET/docs/FRENET_MCP_COBERTURA_HANDOFF.md` | Lido por estrutura + busca; **segredo em `FRENET/docs/FRENET_MCP_COBERTURA_HANDOFF.md`** (padrão de credencial; valor não copiado) |
| `FRENET/docs/FRENET_MCP_DEPLOY_HANDOFF.md` | Lido por estrutura + busca |
| `FRENET/docs/FRENET_MCP_FINAL (11c6b6).md` | Duplicata (md5 igual) de `FRENET_MCP_FINAL.md`; não relida |
| `FRENET/docs/FRENET_MCP_FINAL (95b17f).md` | Duplicata (md5 igual) de `FRENET_MCP_FINAL.md`; não relida |
| `FRENET/docs/FRENET_MCP_FINAL.md` | Lido por estrutura + busca |
| `FRENET/docs/FRENET_MCP_V2_COMPLETO (533ff0).md` | Duplicata (md5 igual) de `FRENET_MCP_V2_COMPLETO.md`; não relida |
| `FRENET/docs/FRENET_MCP_V2_COMPLETO.md` | Lido por estrutura + busca |
| `FRENET/docs/FRENET_MCP_V2_RELATORIO_TESTES (3782b1).md` | Duplicata (md5 igual) de `FRENET_MCP_V2_RELATORIO_TESTES.md`; não relida |
| `FRENET/docs/FRENET_MCP_V2_RELATORIO_TESTES.md` | Lido por estrutura + busca |
| `FRENET/docs/FRENET_TRANSPORTADORAS_HANDOFF.md` | Lido por estrutura + busca; **segredo em `FRENET/docs/FRENET_TRANSPORTADORAS_HANDOFF.md`** (padrão de credencial; valor não copiado) |
| `FRENET/docs/MCP_LOGISTICA_10_DE_10 (9eea9e).md` | Duplicata (md5 igual) de `MCP_LOGISTICA_10_DE_10.md`; não relida |
| `FRENET/docs/MCP_LOGISTICA_10_DE_10.md` | Lido integralmente |
| `FRENET/docs/MCP_LOGISTICA_CENARIOS_COMPLETOS (5abecf).md` | Duplicata (md5 igual) de `MCP_LOGISTICA_CENARIOS_COMPLETOS.md`; não relida |
| `FRENET/docs/MCP_LOGISTICA_CENARIOS_COMPLETOS (5c8e37).md` | Duplicata (md5 igual) de `MCP_LOGISTICA_CENARIOS_COMPLETOS.md`; não relida |
| `FRENET/docs/MCP_LOGISTICA_CENARIOS_COMPLETOS.md` | Lido integralmente |
| `FRENET/docs/MCP_LOGISTICA_RELATORIO_TESTES (1f4339).md` | Duplicata (md5 igual) de `MCP_LOGISTICA_RELATORIO_TESTES.md`; não relida |
| `FRENET/docs/MCP_LOGISTICA_RELATORIO_TESTES (8cfc73).md` | Duplicata (md5 igual) de `MCP_LOGISTICA_RELATORIO_TESTES.md`; não relida |
| `FRENET/docs/MCP_LOGISTICA_RELATORIO_TESTES.md` | Lido por estrutura + busca |
| `FRENET/docs/PROJETO_LOGISTICA_FINAL.md` | Lido integralmente |
| `FRENET/docs/frenet-mcp-server.js` | Lido por estrutura + busca |
| `FRENET/docs/frenet_transportadoras (ca05e9).json` | Duplicata (md5 igual) de `frenet_transportadoras.json`; não relida |
| `FRENET/docs/frenet_transportadoras (eb80ea).json` | Duplicata (md5 igual) de `frenet_transportadoras.json`; não relida |
| `FRENET/docs/frenet_transportadoras.json` | Lido por estrutura + busca |
| `LALAMOVE V2 - MIGRATIONS - CORREÇÃO/PROJETO.md` | Lido integralmente; **segredo em `LALAMOVE V2 - MIGRATIONS - CORREÇÃO/PROJETO.md`** (padrão de credencial; valor não copiado) |
| `LALAMOVE V2 - MIGRATIONS - CORREÇÃO/docs/PARIDADE_DB.md` | Lido por estrutura + busca |
| `LOGGI FLOW V2 - MIGRATIONS/PROJETO.md` | Lido integralmente; **segredo em `LOGGI FLOW V2 - MIGRATIONS/PROJETO.md`** (padrão de credencial; valor não copiado) |
| `LOGGI FLOW V2 - MIGRATIONS/docs/auditoria_migracao_loggi_flow_v2.md` | Lido por estrutura + busca |
| `LOGGI FLOW V2 - MIGRATIONS/docs/plano_100_etapas_migracao_loggi_flow_v2.md` | Lido por estrutura + busca |
| `LOGGI FLOW V2 - MIGRATIONS/docs/remediacao_destino_loggi_flow_v2.sql` | Lido por estrutura + busca |
| `MCP - SUDOESTE TRANSPORTES/PROJETO.md` | Lido integralmente; **segredo em `MCP - SUDOESTE TRANSPORTES/PROJETO.md`** (padrão de credencial; valor não copiado) |
| `MCP - SUDOESTE TRANSPORTES/docs/README (052316).md` | Variante de `README.md (versão mais nova; muda a cobertura declarada)`; lida por estrutura + busca; **segredo em `MCP - SUDOESTE TRANSPORTES/docs/README (052316).md`** (padrão de credencial; valor não copiado) |
| `MCP - SUDOESTE TRANSPORTES/docs/README.md` | Lido por estrutura + busca; **segredo em `MCP - SUDOESTE TRANSPORTES/docs/README.md`** (padrão de credencial; valor não copiado) |
| `MCP - SUDOESTE TRANSPORTES/docs/ssw_client.py` | Lido por estrutura + busca; **segredo em `MCP - SUDOESTE TRANSPORTES/docs/ssw_client.py`** (padrão de credencial; valor não copiado) |
| `MCP - SUDOESTE TRANSPORTES/docs/webhook_receiver.py` | Lido por estrutura + busca |
| `MCP - SUPABASE - LOVABLE CLOUD - FUXICO_V2/PROJETO.md` | Lido por estrutura + busca; **segredo em `MCP - SUPABASE - LOVABLE CLOUD - FUXICO_V2/PROJETO.md`** (padrão de credencial; valor não copiado) |
| `MEDIA  MTX - VISÃO/PROJETO.md` | Lido integralmente |
| `N8N - API/PROJETO.md` | Lido integralmente; **segredo em `N8N - API/PROJETO.md`** (padrão de credencial; valor não copiado) |
| `N8N - API/docs/Relatorio_n8n_Promo_Brindes_Marco2026 (44519f).md` | Duplicata (md5 igual) de `Relatorio_n8n_Promo_Brindes_Marco2026.md`; não relida |
| `N8N - API/docs/Relatorio_n8n_Promo_Brindes_Marco2026 (560b34).html` | Duplicata (md5 igual) de `Relatorio_n8n_Promo_Brindes_Marco2026.html`; não relida |
| `N8N - API/docs/Relatorio_n8n_Promo_Brindes_Marco2026 (a067ae).docx` | Duplicata (md5 igual) de `Relatorio_n8n_Promo_Brindes_Marco2026.docx`; não relida |
| `N8N - API/docs/Relatorio_n8n_Promo_Brindes_Marco2026.docx` | Variante de `Relatorio_n8n_Promo_Brindes_Marco2026.md`; lida por estrutura + busca |
| `N8N - API/docs/Relatorio_n8n_Promo_Brindes_Marco2026.html` | Variante de `Relatorio_n8n_Promo_Brindes_Marco2026.md`; lida por estrutura + busca |
| `N8N - API/docs/Relatorio_n8n_Promo_Brindes_Marco2026.md` | Lido por estrutura + busca |
| `N8N - API/docs/guia_n8n_raio_x.html` | Variante de `guia_n8n_raio_x.md`; lida por estrutura + busca |
| `N8N - API/docs/guia_n8n_raio_x.md` | Lido por estrutura + busca |
| `N8N - API/docs/relatorio_n8n_raio_x (3f201c).docx` | Duplicata (md5 igual) de `relatorio_n8n_raio_x.docx`; não relida |
| `N8N - API/docs/relatorio_n8n_raio_x.docx` | Lido por estrutura + busca |
| `N8N - API/docs/sessao_n8n_2026-03-07.md` | Lido por estrutura + busca; **segredo em `N8N - API/docs/sessao_n8n_2026-03-07.md`** (padrão de credencial; valor não copiado) |
| `N8N - MCP/PROJETO.md` | Lido integralmente |
| `N8N - MCP/docs/AUDITORIA-MCP-N8N-v4.2.0 (3b672c).md` | Duplicata (md5 igual) de `AUDITORIA-MCP-N8N-v4.2.0.md`; não relida |
| `N8N - MCP/docs/AUDITORIA-MCP-N8N-v4.2.0 (65c35b).md` | Duplicata (md5 igual) de `AUDITORIA-MCP-N8N-v4.2.0.md`; não relida |
| `N8N - MCP/docs/AUDITORIA-MCP-N8N-v4.2.0.md` | Lido por estrutura + busca |
| `N8N - MCP/docs/AUDITORIA-PRODUCAO-FINAL (c13541).md` | Duplicata (md5 igual) de `AUDITORIA-PRODUCAO-FINAL.md`; não relida |
| `N8N - MCP/docs/AUDITORIA-PRODUCAO-FINAL.md` | Lido por estrutura + busca |
| `N8N - MCP/docs/HANDOFF-N8N-MCP-APERFEICOAMENTO.md` | Lido por estrutura + busca; **segredo em `N8N - MCP/docs/HANDOFF-N8N-MCP-APERFEICOAMENTO.md`** (padrão de credencial; valor não copiado) |
| `N8N - MCP/docs/HANDOFF-N8N-MCP-SERVER.md` | Lido por estrutura + busca |
| `N8N - MCP/docs/HANDOFF-N8N-MCP-V5-EVOLUCAO-COMPLETO.md` | Lido por estrutura + busca; **segredo em `N8N - MCP/docs/HANDOFF-N8N-MCP-V5-EVOLUCAO-COMPLETO.md`** (padrão de credencial; valor não copiado) |
| `N8N - MCP/docs/HANDOFF-N8N-MCP-v3.0.md` | Lido por estrutura + busca |
| `N8N - MCP/docs/INFRAESTRUTURA-COMPLETA-v2 (78cb12).md` | Duplicata (md5 igual) de `INFRAESTRUTURA-COMPLETA-v2.md`; não relida; **segredo em `N8N - MCP/docs/INFRAESTRUTURA-COMPLETA-v2 (78cb12).md`** (padrão de credencial; valor não copiado) |
| `N8N - MCP/docs/INFRAESTRUTURA-COMPLETA-v2.md` | Lido por estrutura + busca; **segredo em `N8N - MCP/docs/INFRAESTRUTURA-COMPLETA-v2.md`** (padrão de credencial; valor não copiado) |
| `N8N - MCP/docs/SISTEMA-VARIAVEIS-FINAL-v2 (5aa558).md` | Duplicata (md5 igual) de `SISTEMA-VARIAVEIS-FINAL-v2.md`; não relida; **segredo em `N8N - MCP/docs/SISTEMA-VARIAVEIS-FINAL-v2 (5aa558).md`** (padrão de credencial; valor não copiado) |
| `N8N - MCP/docs/SISTEMA-VARIAVEIS-FINAL-v2 (7ae6e4).md` | Duplicata (md5 igual) de `SISTEMA-VARIAVEIS-FINAL-v2.md`; não relida; **segredo em `N8N - MCP/docs/SISTEMA-VARIAVEIS-FINAL-v2 (7ae6e4).md`** (padrão de credencial; valor não copiado) |
| `N8N - MCP/docs/SISTEMA-VARIAVEIS-FINAL-v2 (85449f).md` | Duplicata (md5 igual) de `SISTEMA-VARIAVEIS-FINAL-v2.md`; não relida; **segredo em `N8N - MCP/docs/SISTEMA-VARIAVEIS-FINAL-v2 (85449f).md`** (padrão de credencial; valor não copiado) |
| `N8N - MCP/docs/SISTEMA-VARIAVEIS-FINAL-v2.md` | Lido por estrutura + busca; **segredo em `N8N - MCP/docs/SISTEMA-VARIAVEIS-FINAL-v2.md`** (padrão de credencial; valor não copiado) |
| `N8N - MCP/docs/SISTEMA-VARIAVEIS-N8N-SUPABASE.md` | Lido por estrutura + busca; **segredo em `N8N - MCP/docs/SISTEMA-VARIAVEIS-N8N-SUPABASE.md`** (padrão de credencial; valor não copiado) |
| `PROJETO FUXICO -/PROJETO.md` | Lido integralmente |
| `PROJETO FUXICO -/docs/FUXICO-Analise-Completa-v2.docx` | Lido por estrutura + busca |
| `PROJETO FUXICO -/docs/FUXICO-Analise-Exaustiva-v3.md` | Lido por estrutura + busca |
| `REDESIGN - ZAPP WEB V3/PROJETO.md` | Lido integralmente |
| `REFATORAR - ZAPP WEB V3 - SONET 4.6/PROJETO.md` | Lido integralmente |
| `REFATORAR - ZAPP WEB V3 - SONET 4.6/docs/AUDITORIA_SCHEMA_ZAPP_2026-07-16.md` | Lido por estrutura + busca; **segredo em `REFATORAR - ZAPP WEB V3 - SONET 4.6/docs/AUDITORIA_SCHEMA_ZAPP_2026-07-16.md`** (padrão de credencial; valor não copiado) |
| `REFATORAR - ZAPP WEB V3 - SONET 4.6/docs/RUNBOOK_ROTACAO_SEGREDOS_ZAPP.md` | Excluído: runbook de rotação de segredos (regra do brief: não abrir arquivo de credenciais); só o título foi visto |
| `RESOLVER PR CONFLITO - ZAPP WEB V3/PROJETO.md` | Lido por estrutura + busca; **segredo em `RESOLVER PR CONFLITO - ZAPP WEB V3/PROJETO.md`** (padrão de credencial; valor não copiado) |
| `RESOLVER PR CONFLITO - ZAPP WEB V3/docs/PLANO-50-ETAPAS-zapp-web-v3.md` | Lido por estrutura + busca |
| `RESOLVER PR CONFLITO - ZAPP WEB V3/docs/PLANO-DB-50-ETAPAS-organizacao-e-documentacao.md` | Lido por estrutura + busca |
| `VPS - ZAPP WEB/PROJETO.md` | Lido por estrutura + busca; **segredo em `VPS - ZAPP WEB/PROJETO.md`** (padrão de credencial; valor não copiado) |
| `VPS - ZAPP WEB/docs/zapp-bateria3-11-de-10-final.html` | Lido por estrutura + busca |
| `VPS - ZAPP WEB/docs/zapp-migration-master.html` | Lido por estrutura + busca |
| `VPS - ZAPP WEB/docs/zapp-perfeicao-10-de-10-dashboard (425748).html` | Duplicata (md5 igual) de `zapp-perfeicao-10-de-10-dashboard.html`; não relida |
| `VPS - ZAPP WEB/docs/zapp-perfeicao-10-de-10-dashboard.html` | Lido por estrutura + busca |
| `VPS - ZAPP WEB/docs/zapp-supabase-deep-analysis (042e0e).html` | Duplicata (md5 igual) de `zapp-supabase-deep-analysis.html`; não relida |
| `VPS - ZAPP WEB/docs/zapp-supabase-deep-analysis (9746de).html` | Duplicata (md5 igual) de `zapp-supabase-deep-analysis.html`; não relida |
| `VPS - ZAPP WEB/docs/zapp-supabase-deep-analysis.html` | Lido por estrutura + busca |
| `ZAPP 3/PROJETO.md` | Lido integralmente; **segredo em `ZAPP 3/PROJETO.md`** (padrão de credencial; valor não copiado) |
| `ZAPP WEB - DEPLOY - CORREÇÕES/PROJETO.md` | Lido por estrutura + busca; **segredo em `ZAPP WEB - DEPLOY - CORREÇÕES/PROJETO.md`** (padrão de credencial; valor não copiado) |
| `ZAPP WEB - DEPLOY - CORREÇÕES/docs/AUDITORIA_POS_MELHORIAS_20260505.html` | Lido por estrutura + busca |
| `ZAPP WEB - DEPLOY - CORREÇÕES/docs/BATERIA_COMPLETA_TODOS_TIPOS_20260505.html` | Lido por estrutura + busca |
| `ZAPP WEB - DEPLOY - CORREÇÕES/docs/BATERIA_TESTES_MELHORIAS_20260505.html` | Lido por estrutura + busca |
| `ZAPP WEB - DEPLOY - CORREÇÕES/docs/BATERIA_TESTES_v2_20260505.html` | Lido por estrutura + busca |
| `ZAPP WEB - DEPLOY - CORREÇÕES/docs/FLUXOGRAMA_AUDIO_WHATSAPP.mermaid` | Lido por estrutura + busca |
| `ZAPP WEB - DEPLOY - CORREÇÕES/docs/JORNADA_AUDIO_WHATSAPP_COMPLETA.html` | Variante de `JORNADA_AUDIO_WHATSAPP_COMPLETA.md`; lida por estrutura + busca |
| `ZAPP WEB - DEPLOY - CORREÇÕES/docs/JORNADA_AUDIO_WHATSAPP_COMPLETA.md` | Lido por estrutura + busca |
| `ZAPP WEB - DEPLOY - CORREÇÕES/docs/JORNADA_MENSAGEM_WHATSAPP_COMPLETA.md` | Variante de `EVO API - SUPABASE SELF HOSTED/docs/JORNADA_MENSAGEM_WHATSAPP_COMPLETA.md (só troca o nome Fator X por Zap Webb)`; lida por estrutura + busca |
| `ZAPP WEB - V2 - REFATORAR/PROJETO.md` | Lido por estrutura + busca |
| `ZAPP WEB - V2 - REFATORAR/docs/04_playbook_cutover.md` | Lido por estrutura + busca |
| `ZAPP WEB V2 - INSTALAÇÃO/PROJETO.md` | Lido por estrutura + busca |
| `ZAPP WEB V2 - INSTALAÇÃO/docs/HANDOFF-zapp-web-v2-migration-2026-08-26.md` | Lido por estrutura + busca |
| `ZAPP WEB V2 - MELHORIAS/PROJETO.md` | Lido integralmente; **segredo em `ZAPP WEB V2 - MELHORIAS/PROJETO.md`** (padrão de credencial; valor não copiado) |
| `ZAPP WEB V2 - MELHORIAS/docs/HANDOFF_ZAPP_WEB_V2_20260901.md` | Lido por estrutura + busca |
| `ZAPP WEB V2 - MELHORIAS/docs/PLANO_ZAPP_WEB_V2_100_ETAPAS (184a5b).md` | Duplicata (md5 igual) de `PLANO_ZAPP_WEB_V2_100_ETAPAS.md`; não relida |
| `ZAPP WEB V2 - MELHORIAS/docs/PLANO_ZAPP_WEB_V2_100_ETAPAS.md` | Lido por estrutura + busca |
| `ZAPP WEB V2 - RAIO X/PROJETO.md` | Lido integralmente |
| `ZAPP WEB V2 - RAIO X/docs/PROMPT_Documentacao_Tecnica_Projeto.md` | Lido por estrutura + busca |
| `ZAPP WEB V2 - REDESIGN/PROJETO.md` | Lido integralmente |
| `ZAPP WEB V2 - REDESIGN/docs/PLANO_REDESIGN_CONTATOS_NAVY_100_ETAPAS.md` | Lido por estrutura + busca |
| `ZAPP WEB V3 - CORREÇÕES 06-08-2026/PROJETO.md` | Lido integralmente |

Totais: 159 arquivos; lidos integralmente 24; por estrutura + busca 103; duplicatas não relidas 31; excluídos 1.

### Lista H9 — C5-H9 — Projetos Claude Ti01: infraestrutura, MCPs, Lovable, VPS (30 projetos)


Legenda:
- **I** = lido integralmente.
- **E** = lido por estrutura (títulos + busca por regra, dono, decisão, negócio, sistema).
- **D** = duplicata exata (md5 e tamanho iguais) ou versão HTML do mesmo `.md`; conferida por busca.
- **X** = excluído sem abrir.

Caminhos relativos a `~/Acervo-IA/projetos-claude/Ti01/`.

| # | Arquivo | Sit. | Observação |
|---|---|---|---|
| 1 | CLOUDFLARE - API/PROJETO.md | I | Túnel de mar/2026 (n8n, wpp2); identificador de conta no texto |
| 2 | CLOUDFLARE - API/docs/DOC-cloudflare-tunnel.md | E | Técnico, histórico |
| 3 | CLOUDFLARE - API/docs/DOC-cloudflare-tunnel.html | D | HTML do nº 2 |
| 4–6 | CREDENCIAIS - API/* (3 arquivos) | X | Segredos; não aberto por ordem da tarefa |
| 7 | HERMES AGENT - VPS/PROJETO.md | I | C5-IF-07, C5-IF-10 |
| 8 | HERMES AGENTE - PC LOCAL/PROJETO.md | I | Técnico (Hermes no Windows para o Zapp V3) |
| 9 | LOVABLE + SUPABASE/PROJETO.md | I | 47 projetos Lovable; refs antigos (C5-IF-06) |
| 10 | LOVABLE - API/PROJETO.md | I | GIFT STORE (C5-IF-06) |
| 11 | LOVABLE - API/docs/LOVABLE_API_GUIDE.md | E | §5 e §7 lidos (C5-IF-05) |
| 12 | LOVABLE - API/docs/LOVABLE_KB_v2.md | E | Documentação do produto Lovable (terceiro) |
| 13 | LOVABLE - API/docs/LOVABLE_KB_v2 (cf8e52).md | D | = nº 12 |
| 14 | LOVABLE - API/docs/LOVABLE_KB_v2.html | D | HTML do nº 12 |
| 15 | LOVABLE - MCP/PROJETO.md | I | Migração ZAPP WEB → FATOR X; preferências do dono |
| 16 | LOVABLE - MCP/docs/FATOR_X_CONSTRAINTS_REFERENCE.md | E | C5-IF-08 |
| 17 | LOVABLE - MCP/docs/HANDOFF_ZAPP_WEB_MIGRATION.md | E | §1–3, §6, §7, §9–12 lidos |
| 18 | LOVABLE - MCP/docs/HANDOFF_v2_ZAPP_WEB_MIGRATION.md | E | Fases 1–6 (versão anterior do v3) |
| 19 | LOVABLE - MCP/docs/HANDOFF_v2_ZAPP_WEB_MIGRATION (d9290c).md | D | = nº 18 |
| 20 | LOVABLE - MCP/docs/HANDOFF_v3_ZAPP_WEB_MIGRATION (9284a9).md | I | C5-IF-04 |
| 21 | LOVABLE - MCP/docs/HANDOFF_v3_ZAPP_WEB_MIGRATION.md | D | = nº 20 (cmp) |
| 22 | LOVABLE - MCP/docs/LOVABLE_API_ENDPOINT_MAP_2026-08-30.md | E | Técnico |
| 23 | LOVABLE - MCP/docs/LOVABLE_API_FINAL_SPEC.md | E | Técnico |
| 24 | LOVABLE - MCP/docs/LOVABLE_API_SPEC_v2.md | E | Técnico |
| 25 | LOVABLE - MCP/docs/LOVABLE_MCP_MASTER_HANDOFF.md | E | Técnico + busca de regras |
| 26 | LOVABLE - MCP/docs/LOVABLE_MCP_MASTER_HANDOFF (b176b2).md | D | = nº 25 |
| 27 | LOVABLE - MCP/docs/LOVABLE_MCP_MASTER_HANDOFF.html | D | HTML do nº 25 |
| 28 | LOVABLE - MCP/docs/README.md | E | Técnico |
| 29 | LOVABLE - MCP/docs/RELATORIO_EXECUTIVO_LOVABLE_MCP.md | I | Inventário do MCP |
| 30 | LOVABLE - MCP/docs/RELATORIO_EXECUTIVO_LOVABLE_MCP (66b750).md | D | = nº 29 |
| 31 | LOVABLE - MCP/docs/ZAPP_WEB_Diagnostico_Webhook.docx | I | Texto, não docx; C5-IF-04; segredo em ZAPP_WEB_Diagnostico_Webhook.docx |
| 32 | LOVABLE - MCP/docs/ZAPP_WEB_NEW_KB.md | I | C5-IF-08 |
| 33 | LOVABLE - MCP/docs/ZAPP_WEB_NEW_KB (11256b).md | D | = nº 32 |
| 34 | LOVABLE - MCP/docs/ZAPP_WEB_NEW_KB (36dfb8).md | D | = nº 32 |
| 35 | LOVABLE - MCP/docs/index.ts | E | Código (837 linhas) |
| 36 | LOVABLE - MCP/docs/lovable-mcp-server.ts | E | Código |
| 37 | LOVABLE - MCP/docs/lovable_executive_report.md | I | C5-IF-05 |
| 38 | LOVABLE - MCP/docs/lovable_mcp_server_readme.md | E | Técnico |
| 39 | LOVABLE - MCP/docs/lovable_mcp_server_readme (3b145c).md | D | = nº 38 |
| 40 | LOVABLE - MCP/docs/lovable_projects_data.json | E | Dados do inventário |
| 41 | LOVABLE - MCP/docs/lovable_projects_data (0f8ae6).json | D | = nº 40 |
| 42 | LOVABLE - MCP/docs/lovable_projects_inventory.md | I | C5-IF-06 (URLs antigas) |
| 43 | LOVABLE - MCP/docs/lovable_projects_inventory (d87111).md | D | = nº 42 |
| 44 | LOVABLE - MCP/docs/mcp_servers_inventory.md | I | 31 MCPs |
| 45 | LOVABLE - MCP/docs/mcp_servers_inventory (c9d50d).md | D | = nº 44 |
| 46 | LOVABLE - MCP/docs/package.json | E | Configuração |
| 47 | LOVABLE - MCP/docs/worker.ts | E | Código (704 linhas) |
| 48 | LOVABLE - MCP/docs/worker (0dbc0a).ts | D | = nº 47 |
| 49 | LOVABLE - MCP/docs/wrangler.toml | E | Configuração |
| 50 | MCP - CLAUDE/PROJETO.md | I | Segredo em MCP - CLAUDE/PROJETO.md |
| 51 | MCP - CLAUDE/docs/Bitrix24_MCP_Documentacao_Tecnica_v2.1.md | E | Já coberto pelo anexo Bitrix; padrão de segredo |
| 52 | MCP - CLAUDE/docs/Bitrix24_MCP_Documentacao_Tecnica_v2.1.html | D | HTML do nº 51 |
| 53 | MCP - CLAUDE/docs/Bitrix24_MCP_Documentacao_Tecnica_v2.0.docx | E | Texto; versão anterior do nº 51 |
| 54 | MCP - CLAUDE/docs/Chrome_Browser_MCP_Documentacao_Tecnica_v2_1.md | E | Técnico |
| 55 | MCP - CLAUDE/docs/Chrome_Browser_MCP_Documentacao_Tecnica_v2_1.html | D | HTML do nº 54 |
| 56 | MCP - GITHUBE - FOREVER/PROJETO.md | I | Técnico |
| 57 | MCP - SUPABASE - LOVABLE CLOUD -  PROMO_DESIGN_V2/PROJETO.md | I | C5-IF-06; segredo (manual migrate-helper) |
| 58 | MCP - SUPABASE - LOVABLE CLOUD - BRINDES_SICOOB_V2/PROJETO.md | I | Só o manual; segredo |
| 59 | MCP - SUPABASE - LOVABLE CLOUD - ESTOKI_V2/PROJETO.md | I | C5-IF-06; segredo (tabela de segredos dos conectores) |
| 60 | MCP - SUPABASE - LOVABLE CLOUD - FAST_GRAVAÇÕES_V2/PROJETO.md | I | Ref antigo já no dossiê; segredo |
| 61 | MCP - SUPABASE - LOVABLE CLOUD - FATOR_X_V2/PROJETO.md | I | Ref antigo já no dossiê; segredo |
| 62 | MCP - SUPABASE - LOVABLE CLOUD - HELLO_V3/PROJETO.md | I | Ref antigo já no dossiê; segredo |
| 63 | MCP - SUPABASE - LOVABLE CLOUD - MULTIPLIXE/PROJETO.md | I | C5-IF-06; segredo |
| 64 | MCP - SUPABASE - LOVABLE CLOUD - MY_PLACE_V2/PROJETO.md | I | Ref já no dossiê People Hub; segredo |
| 65 | MCP - SUPABASE - LOVABLE CLOUD - PEOPLE_HUB_V2/PROJETO.md | I | Ref já no dossiê; segredo |
| 66 | MCP - SUPABASE - LOVABLE CLOUD - SINGU_V2/PROJETO.md | I | Só o manual; segredo |
| 67 | MCP - SUPABASE - LOVABLE CLOUD - TASK_GIFTS_V2/PROJETO.md | I | Ref antigo já no dossiê; segredo |
| 68 | MCP - SUPABASE - SELF HOSTED/PROJETO.md | I | C5-IF-03, C5-IF-10 |
| 69 | MCP - SUPABASE - SELF HOSTED/docs/CREDENTIALS.txt | X | Credenciais; não aberto |
| 70 | MCP - SUPABASE - SELF HOSTED/docs/HANDOFF_prompt_proximo_chat.md | E | C5-IF-03 (linha 376); segredo em HANDOFF_prompt_proximo_chat.md |
| 71 | MCP - SUPABASE - SELF HOSTED/docs/PLANO_paridade_studio_selfhosted.md | E | Técnico (50 etapas) |
| 72 | MCP - SUPABASE - SELF HOSTED/docs/RUNBOOK_supabase-mcp.md | E | Técnico |
| 73 | MCP - SUPABASE - SELF HOSTED/docs/docker-compose.yml | E | 1 serviço (`supabase-db-mcp`); segredo em docker-compose.yml |
| 74 | MCP - SUPABASE-LOVABLE CLOUD - PROMO LUX - V2/PROJETO.md | I | C5-IF-06; segredo |
| 75 | MCP - SUPABASE-LOVABLE CLOUD - PROMO SUPPLY_V2/PROJETO.md | I | C5-IF-06; segredo |
| 76 | MCP - SUPABASE-LOVABLE CLOUD - VISÃO_V2/PROJETO.md | I | Ref antigo já no dossiê; segredo |
| 77 | MPC - SUPABASE - LOVABLE CLOUD - DEPARTAMENTO_PESSOAL_V3/PROJETO.md | I | C5-IF-06; segredo |
| 78 | OPEN CLAW - VPS/PROJETO.md | I | C5-IF-07 |
| 79 | PORTAINER/PROJETO.md | I | C5-IF-02; segredo em PORTAINER/PROJETO.md |
| 80 | PORTAINER/docs/AUDITORIA-PORTAINER-2026-07-16.md | E | C5-IF-02 (§6.2, §6.3) |
| 81 | PORTAINER/docs/AUDITORIA-PORTAINER-2026-07-16 (52dceb).md | E | Outra versão (2ª sessão, tamanho diferente); C5-IF-02, C5-IF-09; segredo |
| 82 | PORTAINER/docs/BASELINE-PORTAINER-HARDENING-26072026.md | E | Técnico |
| 83 | PORTAINER/docs/HANDOFF-portainer-mcp-deploy-dns.md | E | Técnico; segredo |
| 84 | PORTAINER/docs/HANDOFF-portainer-mcp-deploy-dns (8aa930).md | D | = nº 83 |
| 85 | PORTAINER/docs/HANDOFF-portainer-mcp-server.md | E | Código do MCP; segredo |
| 86 | PORTAINER/docs/HANDOFF-portainer-mcp-tools-empty.md | E | Técnico; segredo |
| 87 | PORTAINER/docs/PORTAINER-ANALYSIS-REPORT.md | E | 13 stacks (abr/2026) |
| 88 | PORTAINER/docs/PORTAINER-ANALYSIS-REPORT (8ab416).md | D | = nº 87 |
| 89 | PORTAINER/docs/PORTAINER-ANALYSIS-REPORT (945521).md | D | = nº 87 |
| 90 | PORTAINER/docs/PORTAINER-MCP-TEST-REPORT.md | E | Técnico |
| 91 | PORTAINER/docs/RECOVERY-agent-secret-26072026.md | E | Técnico; segredo de agente no texto |
| 92 | PORTAINER/docs/RELATORIO-FINAL-hardening-26072026.md | E | C5-IF-01 (stacks, l. 92-106) |
| 93 | PORTAINER/docs/ROLLBACK-postgres-2026-07-17.sql | E | Só o cabeçalho (técnico) |
| 94 | PORTAINER/docs/portainer-environment-diagram.html | E | Diagrama técnico (busca) |
| 95 | PORTAINER/docs/portainer-environment-diagram (926f2b).html | D | = nº 94 |
| 96 | PORTAINER/docs/portainer-environment-diagram (d577f6).html | D | = nº 94 |
| 97 | SUPABASE - PROMO LUX - MCP/PROJETO.md | I | Ref igual ao dossiê |
| 98 | SUPABASE – SENTINELA V2 - MCP/PROJETO.md | I | C5-IF-06 (service_role = anon) |
| 99 | VS CODE - MCP - VPS/PROJETO.md | I | Técnico (Zapp V3 no schema `zapp`) |
| 100 | VS CODE - MCP - VPS/docs/HANDOFF-CONTINUACAO.md | E | Técnico; segredo |
| 101 | VS CODE - MCP - VPS/docs/HANDOFF-SESSAO3.md | E | Técnico; segredo |

Totais: I = 36 · E = 39 · D = 22 · X = 4 (3 + 1) · **101**.

### Lista H10 — C5-H10: memórias de projeto da conta Ti01 (148 pastas)


Legenda:
- **com achado:** gerou ou reforçou um C5-ME;
- **sem achado novo:** lida, e o conteúdo de negócio já está no manual ou é histórico do Bitrix sem regra nova;
- **só técnica:** lida, sem afirmação de negócio.

#### 3.1 Pastas de negócio (56; lidas por mim, 166 arquivos)

| # | Pasta | Arq. | Situação |
|---|---|---|---|
| 1 | AGENTE COMERCIAL - CLOSER | 2 | lida — sem achado novo |
| 2 | AGENTE DE IA - RECRUTAMENTO - SELEÇÃO | 3 | lida — com achado (ME-23) |
| 3 | ANALISE IMPORTAÇÃO - ASIA IMPORT | 3 | lida — só técnica |
| 4 | ANALISE IMPORTAÇÃO - SÓ MARCAS | 2 | lida — só técnica |
| 5 | AUDITORIA - BANCO DE DADOS - PRODUTOS | 3 | lida — só técnica |
| 6 | BANCO DE DADOS - SUPABASE - EMPRESAS | 4 | lida — sem achado novo; segredo em overview.md:22 |
| 7 | BANCO DE DADOS - TIME PROMO | 2 | lida — com achado (ME-11, histórico) |
| 8 | BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS | 2 | lida — com achado (ME-06, ME-07); o resto já está no manual |
| 9 | BITRIX24 - AUTOMAÇÕES - JOAQUIM | 4 | lida — com achado (ME-09, ME-16); segredos em bitrix24-api-patterns.md:12, ways-of-working.md:26, overview.md:31 |
| 10 | Bitrix | 3 | lida — sem achado novo (automação antiga Bitrix+Banco Inter) |
| 11 | Bitrix24 | 1 | lida — sem achado novo (carteira no Bitrix: histórico; P02 e Lux já cobrem) |
| 12 | COMPRAS - PROMO SUPPLY | 3 | lida — só técnica |
| 13 | COMPRAS | 2 | lida — só técnica |
| 14 | CONTROLE DE PONTO - SUPABASE + BITRIX24 | 3 | lida — com achado (ME-11, ME-10) |
| 15 | COOPERATIVAS DE CRÉDITO - CADASTRO | 3 | lida — com achado (ME-24) |
| 16 | CREDENCIAIS - API | 3 | lida — só técnica; tem identificadores de credenciais do n8n e voice_id, que não foram copiados |
| 17 | Chat bot Bitrix24 | 3 | lida — só técnica |
| 18 | DADOS DIVERSOS - IMPORTAÇÃO | 2 | lida — só técnica |
| 19 | DEFESA - AÇÃO TRABALHISTA - VITÓRIA | 2 | **excluída sem ler** — pessoal/jurídico |
| 20 | DEPARTAMENTO - ESTOQUE E TRIAGEM | 3 | lida — sem achado novo (modelo sob demanda e eventos já na linha 446; 3 processos propostos: lotes, trocas e devoluções, terceiros, cobertos pelas RN-33..36) |
| 21 | DEPARTAMENTO - FINANCEIRO | 3 | lida — sem achado novo (benchmark genérico) |
| 22 | DEPARTAMENTO - RH | 3 | lida — sem achado novo (benchmark genérico) |
| 23 | DEPARTAMENTO PESSOAL - SISTEMA | 3 | lida — só técnica |
| 24 | Danila | 4 | lida — com achado (ME-09, ME-12, ME-13, ME-14); tem nomes de funcionários e clientes em termos de rescisão, só tirei a lição de processo |
| 25 | Documentação Compras | 3 | lida — com achado (ME-18) |
| 26 | ESPECIALISTA - BITRIX24 | 4 | lida — só técnica; segredo em ways-of-working.md:15 |
| 27 | ESTOKI | 3 | lida — só técnica |
| 28 | Exames Anthony | 2 | **excluída sem ler** — pessoal/saúde |
| 29 | FAST GRAVA | 3 | lida — só técnica |
| 30 | FINANCE HUB | 3 | lida — só técnica |
| 31 | GIFT STORE | 4 | lida — com achado (ME-01, ME-03, ME-04); segredos em overview.md:14-15 e ways-of-working.md:19-20,22 |
| 32 | GLOSSÁRIO - VOCABULÁRIO - AUTOMAÇÕES | 3 | lida — sem achado novo (divisão Supabase/n8n/Bitrix histórica); segredo em systems-reference.md:16 |
| 33 | HIGIENIZAÇÃO BANCO DE DADOS - PRODUTOS | 4 | lida — com achado (ME-02) |
| 34 | LUX - INFO | 3 | lida — só técnica; segredo em overview.md:18-19 |
| 35 | LUX - RASPAGEM INFO - LINKEDIN | 3 | lida — só técnica |
| 36 | LalaMove via Bitrix24 | 3 | lida — só técnica |
| 37 | MEDIA  MTX - VISÃO | 3 | lida — só técnica |
| 38 | MULTIPLIXE | 3 | lida — só técnica |
| 39 | MURILO - DEV | 3 | lida — com achado (ME-17) |
| 40 | MY PLACE | 3 | lida — só técnica |
| 41 | MÓDULO ESTOQUE - FORNECEDORES | 3 | lida — com achado (ME-03) |
| 42 | PADRONIZAÇÃO - BANCO DE DADOS - PRODUTOS | 3 | lida — com achado (ME-01, ME-02, ME-04) |
| 43 | PADRONIZAÇÃO - ÁREAS GRAVAÇÃO + TÉCNICAS - PRODUTOS - SUPABASE | 3 | lida — só técnica |
| 44 | PROJETO FUXICO - | 3 | lida — só técnica |
| 45 | PROMPTS - MODELOS | 3 | lida — só técnica |
| 46 | Pagamentos Bitrix via api de bancos | 4 | lida — com achado (ME-09: nomes das entidades); os bancos já estão no manual |
| 47 | Painel Compras | 3 | lida — com achado (ME-05) |
| 48 | Painel Financeiro | 4 | lida — com achado (ME-06); NF ligada a vários pedidos e simples remessa já estão na linha 367 |
| 49 | Painel de Cotação | 3 | lida — só técnica |
| 50 | REUNIÃO DE ALINHAMENTO | 3 | lida — sem achado novo (ritual já na linha 831); dá a composição exata das reuniões, que pode ir para o V5-25 |
| 51 | Regulamentação Carteira de Clientes - Time Comercial | 2 | lida — sem achado novo (só o objetivo do documento, sem regras) |
| 52 | SALES PRO (019be1d0) | 2 | lida — só técnica |
| 53 | SCORE - FORNECEDOR | 3 | lida — com achado (ME-15) |
| 54 | Solicitar Pedidos Importadoras | 4 | lida — sem achado novo (status de pedido XBZ/SPOT); segredo em api-learnings.md:16 |
| 55 | TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES | 4 | lida — sem achado novo (markup e setup já na P07; tabelas das gravadoras já em FICHAS-POR-TECNICA [GR]) |
| 56 | n8n - Automações | 3 | lida — só técnica |


#### 3.2 Lote técnico A (46; lido por subagente, 154 arquivos)

| # | Pasta | Arq. | Situação |
|---|---|---|---|
| 1 | API - ASIA IMPORT | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 2 | API - LALAMOVE | 3 | lida — com achado (ME-10) |
| 3 | API - SPOT V2 | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 4 | API - SÓ MARCAS | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 5 | Auditoria de Bancos Lovable | 4 | lida — com achado (ME-25); segredo (parcial) em overview.md:40 |
| 6 | BRASPRESS - MCP - V2 | 3 | lida — com achado (ME-20) |
| 7 | CODE RABBIT | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 8 | DEPLOY OFICIAL - PROMO GIFTS | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 9 | EVO API - REPOSITÓRIO GITHUB - 01 | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 10 | FRENET | 4 | lida — com achado (ME-20); segredo em overview.md:24 |
| 11 | HERMES AGENTE - PC LOCAL | 2 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 12 | IMPORTAÇÃO - CNPJÁ | 3 | lida — com achado (ME-17, ME-24) |
| 13 | LOGGI FLOW V2 - MIGRATIONS | 4 | lida — com achado (ME-10); segredo em tooling-and-gotchas.md:14 |
| 14 | LOVABLE + SUPABASE | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 15 | LOVABLE - MCP | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 16 | MCP - CLAUDE | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA); segredo em overview.md:26 |
| 17 | MCP - GITHUBE - FOREVER | 4 | lida — só técnica |
| 18 | MCP - RODONAVES | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 19 | MCP - SUPABASE - LOVABLE CLOUD -  PROMO_DESIGN_V2 | 3 | lida — só técnica (a decisão de sair do Lovable se repete aqui; está registrada na pasta 5) |
| 20 | MCP - SUPABASE - LOVABLE CLOUD - FAST_GRAVAÇÕES_V2 | 3 | lida — só técnica |
| 21 | MCP - SUPABASE - LOVABLE CLOUD - HELLO_V3 | 2 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 22 | MCP - SUPABASE - LOVABLE CLOUD - PEOPLE_HUB_V2 | 3 | lida — só técnica |
| 23 | MCP - SUPABASE - LOVABLE CLOUD - PROMO FINANCE V2 | 3 | lida — com achado (ME-10) |
| 24 | MCP - SUPABASE - LOVABLE CLOUD - ZAPP WEB V2 | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 25 | MCP - SUPABASE - SELF HOSTED | 4 | lida — com achado (ME-10, ME-22); segredo em overview.md:37 |
| 26 | MCP - SUPABASE-LOVABLE CLOUD - PROMO SUPPLY_V2 | 2 | lida — só técnica |
| 27 | MCP - VERCEL | 3 | lida — só técnica |
| 28 | N8N - API | 3 | lida — com achado (ME-22); segredo em operating-notes.md:27 |
| 29 | OPEN CLAW - VPS | 3 | lida — com achado (ME-22) |
| 30 | PROMO CHAMPIONS V2 - MIGRATIONS - CORREÇÃO | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 31 | PROMO GIFTS - V4 - SUPABASE - CORREÇÕES | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 32 | RASPAGEM INSTAGRAM - AUTOMAÇÃO | 3 | lida — com achado (ME-24) |
| 33 | REFATORAR - ZAPP WEB V3 - SONET 4.6 | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA); segredo em overview.md:41 (parcial) e ways-of-working.md:34 |
| 34 | RESOLVER PR CONFLITO - ZAPP WEB V3 | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 35 | SHERLOCK - APIFY - RASPAGEM REDES SOCIAIS | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 36 | SKILLS - CLAUDE CODE - VPS | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 37 | SUPABASE - CONSERTO - PROMO GIFTS | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 38 | SUPABASE - HELLO V3 - MCP | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 39 | SUPABASE - PROMO LUX - MCP | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 40 | SUPABASE – SENTINELA V2 - MCP | 4 | lida — só técnica |
| 41 | VPS - ZAPP WEB | 5 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 42 | XBZ - MCP - V1 | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA); segredo em overview.md:18-19 |
| 43 | ZAPP 3 | 4 | lida — com achado (ME-21) |
| 44 | ZAPP WEB - V2 - REFATORAR | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 45 | ZAPP WEB V2 - MELHORIAS | 3 | lida — com achado (ME-21) |
| 46 | ZAPP WEB V3 - CORREÇÕES 06-08-2026 | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |

#### 3.3 Lote técnico B (46; lido por subagente, 138 arquivos)

| # | Pasta | Arq. | Situação |
|---|---|---|---|
| 1 | API - BITRIX24 | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA); segredo em tools-and-access.md:8 |
| 2 | API - SPOT (019bc6ae) | 3 | lida — com achado (ME-19) |
| 3 | API - SPOT | 2 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 4 | Apify - API | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 5 | BLING - API | 3 | lida — com achado (ME-08) |
| 6 | CLOUDFLARE - API | 2 | lida — só técnica |
| 7 | CORREÇÃO CÓDIGO - PROMO GIFTS - V4 | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 8 | DEPLOY OFICIAL - ZAPP WEB | 3 | lida — com achado (ME-01) |
| 9 | EVO API - SUPABASE SELF HOSTED | 4 | lida — com achado (ME-10, ME-22) |
| 10 | HERMES AGENT - VPS | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 11 | IMAGENS - SPOT - FASE 02 | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 12 | LALAMOVE V2 - MIGRATIONS - CORREÇÃO | 4 | lida — com achado (ME-10); segredo em overview.md:14 |
| 13 | LOGGI | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 14 | LOVABLE - API | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 15 | LUSHA - API | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 16 | MCP - COMPUTADOTR LOCAL | 3 | lida — só técnica |
| 17 | MCP - JINA | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 18 | MCP - SUDOESTE TRANSPORTES | 3 | lida — com achado (ME-20) |
| 19 | MCP - SUPABASE - LOVABLE CLOUD - ESTOKI_V2 | 3 | lida — com achado (ME-25) |
| 20 | MCP - SUPABASE - LOVABLE CLOUD - FUXICO_V2 | 2 | lida — só técnica |
| 21 | MCP - SUPABASE - LOVABLE CLOUD - MULTIPLIXE | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 22 | MCP - SUPABASE - LOVABLE CLOUD - PROMO CHAMPIONS V2 | 4 | lida — com achado (ME-10) |
| 23 | MCP - SUPABASE - LOVABLE CLOUD - TASK_GIFTS_V2 | 3 | lida — só técnica |
| 24 | MCP - SUPABASE - LOVABLE CLOUD | 3 | lida — só técnica; segredo em overview.md:24 |
| 25 | MCP - SUPABASE-LOVABLE CLOUD - PROMO LUX - V2 | 2 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 26 | MCP - SUPABASE-LOVABLE CLOUD - VISÃO_V2 | 3 | lida — só técnica |
| 27 | MPC - SUPABASE - LOVABLE CLOUD - DEPARTAMENTO_PESSOAL_V3 | 2 | lida — só técnica |
| 28 | N8N - MCP | 3 | lida — só técnica |
| 29 | PORTAINER | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 30 | PROMO GIFTS - CORREÇÃO SUPABASE - PRODUTOS | 3 | lida — com achado (ME-01, ME-04) |
| 31 | PROMO GIFTS V4 - REDESIGN | 2 | lida — só técnica |
| 32 | REDESIGN - ZAPP WEB V3 | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 33 | REPOSITÓRIO - ATOMICABR - GITHUB | 2 | lida — só técnica |
| 34 | SENTRY - MCP | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 35 | SKILLS - CLAUDE CODE - VPS (019eb693) | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 36 | SPOT - STRICKER - MCP - V1 | 2 | lida — com achado (ME-19) |
| 37 | SUPABASE - DEPARTAMENTO PESSOAL - MCP | 3 | lida — só técnica; segredo em overview.md:17 (e prefixo de token em overview.md:20) |
| 38 | SUPABASE - PROMO FINANCE-V2 - MCP | 4 | lida — só técnica; segredo em overview.md:19 |
| 39 | SUPABASE - PROMO SUPPLY V2 - MCP | 3 | lida — só técnica |
| 40 | SÓ MARCAS - MCP - V1 | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 41 | VS CODE - MCP - VPS | 2 | lida — só técnica |
| 42 | XBZ - SCRAPING - IMAGENS | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 43 | ZAPP WEB - DEPLOY - CORREÇÕES | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 44 | ZAPP WEB V2 - INSTALAÇÃO | 3 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 45 | ZAPP WEB V2 - REDESIGN | 2 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |
| 46 | ZAPP WEB | 4 | lida — sem achado novo (afirmações já no manual, históricas ou só de trabalho com IA) |

Detalhe por pasta dos lotes técnicos, com arquivo:linha: `h10work/tecA.md` e `h10work/tecB.md`.
