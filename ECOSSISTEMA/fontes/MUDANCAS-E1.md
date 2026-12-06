# MUDANCAS-E1 — Parte 1 (00-CAPA-E-VISAO-GERAL.md) e Parte 2 (02-FONTES-DA-VERDADE.md), versão 1.1

Editor: E1 · 06/12/2026 · fontes: V1, V2, V3, V4, V5, V6 e o README do dono (`~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md` §4, §4.1, §4.2, §5.4, §5.5, §6, §7, §7.1, §7.3).
Conferências de código feitas por mim (só leitura): `Promo_Gifts_V4@801aba11a quote-sync-promo-champions/index.ts:16` (banco antigo); `Promo_Design_V2@945b1921` migration `20261203160000_os_integracao_so_fast_gravacoes.sql` existe; `Brindes_Sicoob_V2 crm-db-bridge/index.ts:1280` e `_shared/portal-access-policy.ts:6`; `Sentinela_V2@origin/main sync-fonte-externa/index.ts:34-41` (chaves de administrador); `Fator_X_V2 datahub-query/index.ts:704`; contagem de setas do mapa = 38.

## Premissas que os outros editores precisam saber

1. **Numeração DD:** usei DD-nn com o **mesmo número** da D-nn da 1.0 (DD-01, 02, 03, 04, 05, 08, 09, 11, 15, 19, 23). Se o editor da Parte 10 renumerar, ajustar aqui.
2. **Frase única das integrações (C-01), para copiar na Parte 9 (L3112, L4020) e no placar 9.2:** "Nenhuma integração foi exercitada de ponta a ponta, na ida e na volta. A mais adiantada é o crédito Champions ⇄ Finance [PARCIAL]: a ida está construída e foi exercitada em teste (160 análises de teste, de 01 a 06/12); a volta da decisão ao Champions está construída e nunca foi testada. Outras três estão construídas pela metade [PARCIAL]: o item do pedido vai do Champions ao Supply, mas sem valor nem prazo e sem volta; a O.S. pronta do Design cria ordem no Fast, mas sem o arquivo; o Gifts lê clientes do Singu, e o vínculo do Zapp com o Singu está construído, mas parado à espera de 2 segredos (DD-23). O envio Design → Supply foi construído e desligado de propósito em 03/12."
3. **Frase única do WhatsApp fora do Zapp (C-06/C-03/V4-09), para Parte 6, 7 e 9 (C3):** "Pelo menos 9 sistemas têm código para mandar WhatsApp sem o Zapp: Singu, Champions, Fator X, DP, Sentinela, Visão, Loggi e Match, mais o Lalamove como reserva; o site Promo Brindes V1 tem envio pela API oficial da Meta pronto e desligado; 4 automações n8n de alerta mandam direto pela Evolution." (Difere dos "10" da V3: o site não usa a Evolution e está desligado — V1 C-03; Match confirmado pela Parte 7 L339/L696.)
4. **CONFLITOS NAS DECISÕES DO DONO que mandei para a Parte 10** (não escolhi):
   - **E-mail:** plano-D8 (26/11: Zapp = WhatsApp + e-mail; README §4 também dá ao Zapp o "Gmail do vendedor") × DD-03 (06/12: Fuxico liga o Gmail ao Champions/Supply) e recomendação da DD-15 (Fuxico rastreia e-mail). Ainda: o plano antigo FU-01 mandava aposentar o Fuxico (V3 C-04).
   - **Transportadoras:** plano-D34 (26/11: Loggi) × DD-03 (06/12: Singu). Mantive Singu no texto (é o ALVO da 1.0) e marquei o conflito.
   - **Modo fiscal padrão do cliente:** plano-D16 (padrão por cliente no Singu) × RN-18 (vendedor escolhe no pedido, sem padrão).
5. **Links do sumário** usam âncoras geradas pelos títulos atuais das Partes (`# PARTE n — …`). Se algum editor mudar o título de uma Parte, a âncora muda. Os anexos `COBERTURA-DAS-FONTES.md` e `REGISTRO-DE-MUDANCAS-1.1.md` ainda não existem em `~/projetos/_docs/ECOSSISTEMA/anexos/`.
6. **Possível conflito para a Parte 3:** V6 A-01 diz que, no desenho do dono no Bitrix, o Closer pede NF e boleto depois da entrega; o README §4.1 (26/11) diz "para despachar precisa faturar". O plano-D16 concilia em parte (nota de remessa na saída, nota de venda após a entrega). Na jornada em texto da Parte 1 mantive a ordem do README §4.1.

## Parte 1 — 00-CAPA-E-VISAO-GERAL.md

| # | Trecho | Antes → depois (1 linha) | Origem |
|---|---|---|---|
| 1 | Capa, versão | "Versão 1.0" → "Versão 1.1 — 06/12/2026; o que mudou: `anexos/REGISTRO-DE-MUDANCAS-1.1.md`" | pedido do coordenador |
| 2 | Capa, base de evidências | "33 dossiês" → "35 dossiês (32 fichas em `sistemas/` + 3 anexos)"; cita decisões de 25–26/11 e link para `anexos/COBERTURA-DAS-FONTES.md` | V3 I-05 |
| 3 | Novo "Sumário" | — → sumário com links para Partes 1–10, 8-B, Glossário, os 5 anexos e `sistemas/`, na ordem 1,2,3,4,5,6,7,8,8-B,9,10 | V3 G-01, E-07; pedido do coordenador |
| 4 | "Como ler" | + linhas 8-B, Glossário, Anexos; título da Parte 8 igual ao real; Parte 3 aponta para 1.2.1 | V3 E-07 |
| 5 | Legenda | [REAL]/[PARCIAL]/[PLANEJADO]/[QUEBRADA] → 5 marcas únicas ([CONSTRUÍDO], [CONSTRUÍDO, SEM TESTE], [PARCIAL], [A CONSTRUIR], [DEFEITO]) + critério do dono "nenhum sistema em produção" + indicação "CONFLITO NAS DECISÕES DO DONO" | BRIEF regra 1; V3 M-01/M-02 |
| 6 | Novo "Como citar decisões" | — → tabela DD-nn / plano-Dnn / RN-nn / Dia n | BRIEF regra 2; V3 E-01 |
| 7 | "Importante sobre HOJE" | "números de uso real…" → números são de auditoria/consulta de leitura, não uso em produção; + exceção Bitrix (8.5) e n8n (8-B) ao vivo | V3 C-13; BRIEF regra 1 |
| 8 | 1.1 parágrafo do Bitrix | + "(auditoria de 27/11, conferida ao vivo em 06/12 — Parte 8.5)"; + "sai de toda integração, arquivo só leitura, nada migra (plano-D9; DD-02)" | V3 S-01; README D9 |
| 9 | 1.1 regra 1 | + "(arquitetura aprovada em 25/11; DD-01)" + "o item é a unidade que anda" | README §4, §5.4 |
| 10 | 1.1 regra 2 | + "(DD-03)" + "CNPJ é a chave que liga os cadastros (plano-D34)" | README D34 |
| 11 | 1.1 regra 3 | "Toda comunicação… pelo Zapp (WhatsApp e e-mail)" → WhatsApp/chat no Zapp (plano-D7, plano-D27); voz no Hello (plano-D8); e-mail = CONFLITO plano-D8 × DD-03 | V4-13; V5-45; README D7, D8, D27 |
| 12 | 1.1 regra 4 | + Fator X serviço central de IA (plano-D22, RN-29), agente por vendedor, cota de IA por usuário (RN-28) | README D22, RN-28, RN-29 |
| 13 | 1.1 regra 5 | + "(DD-04)" + aviso: Sicoob faz orçamento/pedido/cobrança/envio sozinho; entrada no Champions = DD-19 | V1 C-04 |
| 14 | 1.1 regras 6 e 7 (novas) | — → três liberações do Financeiro (README §4.1), plano-D1, RN-07..RN-10, RN-21; formalização só por e-mail corporativo (RN-24) | README §4.1, D1, RN-07..10, RN-21, RN-24; V5-07 |
| 15 | Mapa, nó Zapp | "WhatsApp + e-mail" → "WhatsApp + chat interno" (e-mail em conflito) | V4-13 |
| 16 | Mapa, seta Design → Supply | "O.S. fechada" → "O.S. fechada — HOJE desligado desde 03/12; destino pendente DD-11" | V3 C-02; V2-OP-02/03 |
| 17 | Nota após o mapa | "das ~35 setas… só 4 funcionam… Todo o resto é plano ou está quebrado" → "38 setas" + aviso Design→Supply e DP→Visão + frase única das integrações (crédito [PARCIAL]: ida exercitada em teste, volta nunca testada) | V3 C-01, I-06, C-08; V1 D-01; V2-OP-01 |
| 18 | Novo 1.2.1 | — → jornada completa P01–P45 + P32b em texto, por fase e sistema, com as 3 liberações e a regra liso × fabricado | pedido do coordenador; V3 G-02/4.2; README §4.1 |
| 19 | 1.3 cabeçalho | "Papel definido pelo dono (ALVO)" → "Papel (ALVO)" + fonte (arquitetura 25/11, DD-03) + "\* = papel do dossiê, não confirmado" (\* só em Match, Multiplixe, Promo Hub: Supply, Fast, Estoki, Loggi, Lalamove, Finance têm papel aprovado no README §4) | V3 C-07; README §4 |
| 20 | 1.3 Champions | + gamificação de vendas (plano-D24) | README D24 |
| 21 | 1.3 Singu | + conflito transportadoras DD-03 × plano-D34 | V3 C-04; V5-45 |
| 22 | 1.3 DP V3 | + absorve People Hub/My Place (plano-D25, D26, RN-31); dá e tira acesso (plano-D36) | README D25, D26, D36, RN-31 |
| 23 | 1.3 Fator X, Zapp, Hello | + plano-D22/D27/RN-29; Zapp: WhatsApp e chat, plano-D7, RN-30; Hello: plano-D8 | README |
| 24 | 1.3 Fuxico | + "(DD-03)" + conflito com plano-D8 | V3 C-04; V5-45 |
| 25 | 1.3 Lux | + só coordenação/inteligência comercial opera; vendedor não entra (RN-27) | README RN-27 |
| 26 | 1.3 Sales Machine | "decisão D21" → "plano-D21; DD-05" | V3 E-01 |
| 27 | 1.3 Finance, Supply, Loggi, Lalamove | Finance + paga fornecedor (plano-D1) + patrimônio (RN-32); Supply + homologação e gravação terceirizada (README §4); Loggi/Lalamove + plano-D2 | README §4, D1, D2, RN-32 |
| 28 | 1.3 Estoki | departamento "Expedição / Estoque e Triagem" → "Estoque e Triagem; Expedição – Entrada; Expedição – Saída (SP)"; + romaneio (plano-D5) | V3 C-10; README D5 |
| 29 | 1.3 Fast | + peça piloto só quando o cliente pede (RN-12); manuseio (plano-D32) | README RN-12, D32 |
| 30 | 1.3 Task Gifts | "Tarefas e gamificação…" → tarefas (DD-03); gamificação de vendas no Champions (plano-D24) | README D24 |
| 31 | 1.3 Visão | + "(ALVO, DD-03; hoje não lê o DP)" | V3 C-08 |
| 32 | 1.3 Match | + "(DD-09)" e \* | V3 C-07 |
| 33 | 1.3 Sites | + aviso Sicoob = pedido paralelo (DD-19) | V1 C-04 |
| 34 | 1.3 nova linha "Em uso hoje, a substituir" | — → painéis da VPS (Financeiro, Compras, Cotações, Fechamento Artes); plano-D30, plano-D31 | V3 L-02; V5-08 |
| 35 | 1.3 "Fora do fluxo" + nova "Sem ficha" | Zapp V3 e Evolution saem de "ver Parte 6" (não há ficha) → linha "Sem ficha neste manual" com Zapp V3 (plano-D20: V2 definitivo), Evolution, Singu V1, promo-site-porto | V3 I-07, L-01; README D20 |
| 36 | 1.4 achado 1 | + "[DEFEITO]" + `quote-sync-promo-champions/index.ts:16`; "tabela que só o admin vê" → "só aparece numa tela de administrador" | V1 D-08; conferido no código |
| 37 | 1.4 achado 2 | + "[A CONSTRUIR]" | BRIEF regra 1 |
| 38 | 1.4 achado 3 | "A única integração completa é o crédito" → "nenhuma exercitada de ponta a ponta; crédito [PARCIAL] (ida em teste, volta nunca testada)" | V3 C-01; V1 D-01; V2-OP-01 |
| 39 | 1.4 achado 4 | "pelo menos sete sistemas… A equipe também não usa o Zapp (atende no celular)" → por que o Zapp não recebe de sistemas (só pessoa logada) + frase única dos 9 sistemas + site desligado + 4 n8n; frase "a equipe não usa" retirada (critério do dono) | V3 C-06; V1 B-12, C-03; V4-09; BRIEF regra 1 |
| 40 | 1.4 achado 5 | + Fuxico na lista (já estava); "DP V3 tem departamentos e cargos de demonstração" → "ainda não tem a lista oficial carregada"; + 4 portas de escrita/cópia fora do dono | V4-01/02/03; V1 C-01, D-07; BRIEF regra 1 |
| 41 | 1.4 achado 6 | "nunca foi automatizada… a triagem aprovada não move nada" → "[A CONSTRUIR] não tem ligação automática…; aprovar a triagem ainda não avisa ninguém" | BRIEF regra 1; V2 §3 |
| 42 | 1.4 achado 7 | "NF ainda é simulador e o boleto Asaas está em sandbox" → NF [PARCIAL] desligada até homologar SEFAZ (`NovaNFeForm.tsx:219`); Asaas [CONSTRUÍDO, SEM TESTE] apontando para produção, nunca configurado | V2-OP-05, V2-OP-06 |
| 43 | 1.4 achado 8 | "nunca operaram em produção (0 entregas…)" → "[A CONSTRUIR] Loggi e Lalamove não se falam"; Loggi duplica integração Lalamove; Lalamove exercitado em teste (50 pedidos) | BRIEF regra 1; V2-OP-15; V2 §3 |
| 44 | 1.4 achado 9 | "Onze repositórios ainda escrevem no Bitrix24" → frase única dos 12 sistemas (Hello só lê; quais gravam: NÃO VERIFICADO) + Sicoob com funções ainda publicadas + plano-D9 | V3 C-03; V1 C-05 |
| 45 | 1.4 achado 10 | "decisão do dono" → "[A CONSTRUIR]… (DD-08, pendente)" | V3 S-03 |

## Parte 2 — 02-FONTES-DA-VERDADE.md

| # | Trecho | Antes → depois (1 linha) | Origem |
|---|---|---|---|
| 1 | Abertura | + "(DD-03)" + "CNPJ é a chave que liga os cadastros (plano-D34)" | README D34 |
| 2 | Referência ao anexo | "(4.501 tabelas de 23 sistemas + 2 sites analisadas no código)" → "(auditoria do código de 23 sistemas e 2 sites; números por sistema no anexo)"; virou link | V4-20 |
| 3 | 2.1 aviso | + "recomendação vale até a decisão (Parte 10)" | V4 §2.1 |
| 4 | 2.1 Produtos | + "(plano-D34)" | README D34 |
| 5 | 2.1 Colaboradores | + plano-D25/D26/RN-31; "Todos (login e perfil)" → "Todos (quem é a pessoa e se está ativa)" | V4-12; README |
| 6 | 2.1 nova: Identidade e acesso | — → DP diz quem existe/ativo; login Google Workspace (plano-D36); papel local por sistema; desligou → acesso revogado | V4-12; README D36, §5.5 |
| 7 | 2.1 Clientes | + `singu_endereco_id`; + CONFLITO modo fiscal padrão (plano-D16 × RN-18) | V4-15; V5-14; BRIEF (exemplo de conflito) |
| 8 | 2.1 Fornecedores | + "(plano-D34; DD-03)"; + homologação pelo Supply gravada no Singu | README D34 |
| 9 | 2.1 Transportadoras | + CONFLITO plano-D34 × DD-03; + motoristas = Lalamove (plano-D34) | V3 C-04; V5-45; README D34 |
| 10 | 2.1 Agentes de IA | + cota de IA por usuário; plano-D22, D27, RN-28, RN-29 | README |
| 11 | 2.1 Comunicação | 1 linha "Zapp = WhatsApp e e-mail, internas e externas" → 3 linhas: WhatsApp/chat = Zapp (DD-03, plano-D7); Voz = Hello (plano-D8); E-mail = CONFLITO plano-D8 × DD-03/DD-15; + `zapp_contato_id`, `hello_ligacao_id`, `fuxico_email_id` | V4-13, V4-15; V5-45 (não escolhi, ao contrário da correção pronta da V4-13) |
| 12 | 2.1 novas linhas de dados mestres sem dono | — → Empresas do grupo (Finance, **decidido** plano-D18, sem nomes — V5-42); contas bancárias/formas de pagamento (Finance, recomendação); centro de custo e plano de contas (Finance, recomendação); regras fiscais (Finance + NCM no Gifts, recomendação); metas/ranking/comissão (Champions, arquitetura 25/11, RN-01/02/25, plano-D41 pendente); feriados (Champions, `calendario_util` do plano de 26/11 — **troquei** a recomendação DP da V4 pelo plano); logo/marca do cliente (Design + Singu, recomendação); arquivos (dono do documento); tabela de frete (Loggi, plano-D2); patrimônio (Finance, RN-32 — linha nova, não estava na V4) | V4-11, V4-07; V5-01, V5-42; README §4, §6, D2, D18, D41, RN-01/02/25/32 |
| 13 | 2.1 nota de produtos | — → "Números de produto não batem porque contam coisas diferentes" (Gifts ~8,5 mil / ~26,7 mil; Estoki 20.877; Singu 7.974) | V3 I-02; V1 D-12 e §3 (Singu 7.974) |
| 14 | 2.2 Título | + "não tem coluna de pedido do Champions" + 4 cadastros sem dono (agora na 2.1) | V4-07 |
| 15 | 2.3 Clientes | "casa cliente por e-mail, descarta o id do Singu" → e-mail e, sem e-mail, telefone; cria cliente sem empresa; id do Singu só no registro de entrada; "Zapp `contacts` (4.346, inclui fornecedores e transportadoras)" → sem contagem, "nascem do número de quem escreve, quase todos cliente"; + Fuxico `contact_scores`; "convivem `companies`, `clients` e `customers`" → "sobra só a tabela morta `clients`; `customers` é a carteira" | V4-06, V4-04, V4-10; V1 D-09, A-12, B-05; V3 C-11 |
| 16 | 2.3 Fornecedores | "O Singu não tem tela de fornecedor" → já marca e filtra (aba Classificação), falta a ficha própria; `/parceiros` só admin | V4-05; V1 A-04 |
| 17 | 2.3 Transportadoras | "O Singu não tem tela de transportadora" → já marca, falta ficha; + remete ao conflito da 2.1 | V4-05; V1 A-04 |
| 18 | 2.3 Produtos | "Zapp `products`" como cadastro paralelo → "tabela sem cadastro (só é lida)" | V4-10 |
| 19 | 2.3 Colaboradores | + exceção Sentinela (espelhos com chave de administrador); "departamentos e cargos de demonstração" → "ainda não tem a lista oficial carregada (hoje, dados de demonstração)" | V4-03; BRIEF regra 1 |
| 20 | 2.3 Agentes de IA | "≥179 funções (Singu 35, Champions 30…)" → 126 diretas / 216 com módulo; maiores por sistema; atalho de 105 funções | V4-08 |
| 21 | 2.3 Comunicação | "Oito sistemas… site Promo Brindes; Lalamove já usa o Zapp" → frase única dos 9 sistemas + site desligado + 4 fluxos n8n + Finance recebe por entrada própria + canal do Lalamove pronto mas sem porta no Zapp | V4-09; V1 C-03, B-04; V3 C-06 |
| 22 | 2.3 nova linha "Dados mestres que não tinham dono" | — → lista de cópias (centro de custo 4, plano de contas 2, metas 6+, comissão 2, feriados 4, logo 2, artes 4 lugares, frete 2…) | V4-11 |
| 23 | 2.3 nova linha "Regras de negócio dos painéis da VPS" | — → regras a reproduzir antes de substituir (plano-D30) e só títulos em aberto migram (plano-D31) | V5-08 |
| 24 | 2.3 "Exceção grave à regra" | só DataHub do Fator X → 4 portas marcadas [DEFEITO]: DataHub (4 bancos; sem checar cargo; efeito NÃO VERIFICADO), `crm-db-bridge` do Gifts (chave de administrador do Singu), `crm-db-bridge` do portal Sicoob (admin/dev), Sentinela (chave de administrador de Singu/DP/Gifts; cópia do Singu com colunas inexistentes) + ação imediata na Onda 0 | V4-01, V4-02, V4-03; V1 C-01, D-07 |
| 25 | 2.3 "Já seguem o desenho certo" | lista de modelos → mesma lista, com `crm_contact_links` e `channels/zapp.ts` marcados [CONSTRUÍDO, SEM TESTE] e o motivo; + filas de eventos com assinatura e contrato versionado | V1 B-04; V4-10, V4-14 |
| 26 | 2.4 inteira | 6 itens → 9 itens: credencial própria só de leitura, proibido guardar chave de administrador de outro; espelho por evento com pré-requisito (Singu e DP sem fila nem API; Gifts não publica produto); regras de duplicidade, fusão, LGPD (pedido do titular entra pelo Singu — plano de 26/11 §5.5), conferência noturna, campos mínimos, versão do contrato; dono fora do ar; totais e indicadores; arquivos fora do banco | V4-14, V4-16; README §5.5 |
| 27 | 2.5 | + linhas `singu_endereco_id`, `gifts_area_id`, `finance_empresa_id`, `finance_centro_custo_id`/`finance_conta_contabil_id`, `zapp_contato_id`, `hello_ligacao_id`/`fuxico_email_id`; `dp_colaborador_id` + Singu `customers`; nota com os nomes curtos do contrato de 26/11 e a regra "todo evento de item leva pedido e item" | V4-15; README §5.4 |
| 28 | 2.6 abertura | "nunca excluído sem aval do dono" → "nunca excluído" (regra do dono: proibido excluir) | regra do dono (memória "proibido excluir") |
| 29 | 2.6 Onda 0 | "o Singu elege uma entidade de empresa; Singu ganha telas…" → arquiva `clients`, mantém `customers`/`suppliers`/`carriers` como papéis; ficha de fornecedor e transportadora; API e fila de eventos no Singu e DP; Gifts publica produto/técnica; DataHub e pontes do Gifts e Sicoob só leitura | V4-04, V4-18; V1 A-12 |
| 30 | 2.6 nova Onda 0.5 | — → Credenciais: nenhuma chave de administrador fora do próprio sistema | V4-18(a) |
| 31 | 2.6 Onda 1 | "casamento por CNPJ → ID Bitrix → e-mail → telefone → SKU" → CNPJ completo; filiais por CNPJ-base + endereço; fundidas seguem o id sobrevivente | V4-18(b); README D34 |
| 32 | 2.6 Onda 4 | + "só funciona depois da Onda 0.5" | V4-14(3) |
| 33 | 2.6 Onda 5 | + "antes de renomear, tirar do código toda leitura/escrita ou deixar view de compatibilidade" | V4-18(c) |

## Achados NÃO aplicados (e por quê)

| Achado | Motivo |
|---|---|
| V3 C-02 (célula do P20), M-03, I-01 (texto da Parte 3), I-03, V2-OP-17/18 | Parte 3 (só usei "46 passos" no sumário e a ordem liso × fabricado na jornada em texto) |
| V3 C-03 (incluir Fuxico e Design na tabela 8.4), C-09, I-08, S-05, L-07 | Parte 8 (a frase única do C-03 foi aplicada só no achado 9 da 1.4) |
| V3 C-04 (a), (c) e V5-45 / V5-01 (passar decisões para 10.1, DD-25/DD-26) | Parte 10. Eu não escolhi: registrei os conflitos (ver Premissa 4) |
| V3 C-05, I-04, I-10, L-03, L-04, L-05, L-06, S-02, G-03, tabelas 4.3/4.4/4.6 | Partes 4 e 5 |
| V3 C-06 nas linhas L1273, L3124/L3729, L3326 e C3; C-12; L-01 (fichas); L-02 (ficha do Painel Financeiro); I-07 (fichas); G-04; G-06 | Partes 6, 7 e 9. Na Parte 1 pus só uma linha-resumo para os sem ficha e para os painéis da VPS |
| V3 E-01 na Parte 10 e nas fichas (renomear D-xx, plano-Dxx, Dia n) | Feito só nos meus capítulos; o resto é dos outros editores |
| V3 E-02…E-06, I-09, S-04 | Partes 6, 7, 8 e 9 |
| V3 L-08, L-09 | Parte 10 e Glossário |
| V3 M-02 ([DESLIGADO], [DESCARTADO]) | O BRIEF manda usar só 5 marcas; "desligado de propósito" ficou em palavras |
| V3 G-05 (Glossário logo após a legenda) | A ordem final dada pelo coordenador põe o Glossário depois da Parte 10; o sumário tem link para ele |
| V3 G-07 (dividir o mapa em dois) | Mantive o mapa único (ALVO, 38 setas) e acrescentei a jornada em texto (1.2.1), que é a metade "caminho do pedido" |
| V3 4.2 (diagrama mermaid da jornada no início da Parte 3) | Parte 3. Na Parte 1 a jornada está em texto, como pedido |
| V3 4.5 (índice de passos) | Parte 3 |
| V1 D-02…D-06, D-10…D-13, A-01…A-03, A-05…A-11, A-13…A-15, B-01…B-03, B-06…B-11, C-02, C-05 (ficha) | Partes 3, 5, 6 e 9 (C-05 entrou só como menção no achado 9) |
| V1 B-05 (5.479 contatos) | A contagem não entra (critério do dono); só a descrição |
| V1 D-12 (17 × 10 técnicas) | Ficha do Gifts (Parte 6) |
| V2-OP-03 (PND-10 × DD-11), V2-OP-04, 07…14, 16, 19, 20 | Partes 3, 4, 6, 9 e 10. Na Parte 1 a seta Design → Supply aponta para a DD-11 |
| V2-OP-15 (Fast e Finance na 9.5) | Parte 9 (o caso do Loggi entrou no achado 8) |
| V4-08 (corrigir "—" de Supply e Visão no anexo), V4-10 (texto da matriz do anexo), V4-03 (retirar do anexo "Sentinela não lê o DP"), V4-17, V4-19 | Anexo `AUDITORIA-DUPLICACAO-DADOS.md` |
| V4-13 (dar o e-mail ao Fuxico) | Não escolhi: é conflito nas decisões do dono (plano-D8 × DD-03) |
| V4-11 (feriados no DP) | O plano de 26/11 (README §6, `calendario_util`, CH-53) põe no Champions; usei o plano |
| V5-02, V5-03…V5-07, V5-10, V5-15, V5-19, V5-21, V5-25, V5-27, V5-31, V5-36, V5-37, V5-39 | Partes 3, 4, 5 e 10 (as regras-resumo RN-07..10, RN-21, RN-24, RN-27 entraram em 1.1/1.3) |
| V5-14 (venda à ordem, 3º modo fiscal) | Parte 3/10; na Parte 2 só o conflito plano-D16 × RN-18 |
| V5-24 (score de fornecedor/transportadora) | Partes 4.6/4.7; na Parte 2 só "homologação pelo Supply, gravada no Singu (plano-D34)" |
| V5-42 (nomes das 3 empresas) | Aplicado como "razão social conforme o cadastro oficial"; a grafia certa é NÃO VERIFICADO e fica na Parte 10 |
| V6 (todos) | Nenhum achado da V6 toca as Partes 1 e 2; V6 A-01 registrado na Premissa 6 para a Parte 3 |
