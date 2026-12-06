# REGISTRO DE MUDANÇAS — VERSÃO 1.1 (06/12/2026)

Versão 1.0 preservada em `versoes/MANUAL-v1.0.md`. Origem das correções: 6 revisões céticas (V1 comercial, V2 operação, V3 consistência, V4 dados, V5 Acervo, V6 servidor/Bitrix/n8n), o critério do dono de 06/12 (nenhum sistema em produção: avalia-se construção, não uso) e as regras do dono de 06/12 (quantidades +2%/+3%; ficha técnica por produto × técnica).


---

## MUDANCAS-E1 — Parte 1 (00-CAPA-E-VISAO-GERAL.md) e Parte 2 (02-FONTES-DA-VERDADE.md), versão 1.1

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

---

## MUDANÇAS-E2 — Parte 3 (Jornada do pedido) e Parte 4 (Departamentos)

Editor: E2 · Data: 06/12/2026 · Arquivos: `capitulos/03-JORNADA-DO-PEDIDO.md`, `capitulos/04-DEPARTAMENTOS.md` (original intacto em `capitulos-v1.0-original/`).
Critério: 5 marcas de construção; regras do dono (RN-xx, plano-Dxx) vencem o manual 1.0; conflitos entre regras do dono marcados "CONFLITO — ver Parte 10".

## A. Mudanças na Parte 3

| # | Trecho | Antes → Depois (1 linha) | Origem |
|---|---|---|---|
| 1 | Abertura | sem modelo de compra → "compra sob demanda depois da aprovação; tudo passa por SP; sem entrega direta nem material do cliente (plano-D19)" | V5-09 |
| 2 | Abertura | só fontes do manual → + README do dono (RN-01..36, plano-D1..D60) e validações V1/V2/V5/V6 | Brief |
| 3 | Coluna HOJE | [REAL]/[PARCIAL]/[PLANEJADO]/[QUEBRADA] → 5 marcas, com legenda | Brief, V3 M-03 |
| 4 | §3.0 | "8 fases e 45 passos" → "8 fases e 46 passos (P01–P45 + P32b)"; diagrama mermaid e índice de passos com marca por passo | V3 I-01, G-02 |
| 5 | Caminhos | "Regra dos três caminhos" → "quatro caminhos" (+ gravação terceirizada; fabricado liso com nota) | V3 I-03, V2-OP-09 |
| 6 | Caminhos | peça piloto sempre → só se o cliente pediu (RN-12); saldo do fabricado → depois da triagem (RN-21) | RN-12, RN-21 |
| 7 | Status | 17 status → 19, com Em separação no fornecedor, Armazenado aguardando, Transporte interno, Gravação terceirizada, Pendência/Troca; aviso do funil 42 | V6 B-06, B-07 |
| 8 | Status | + `os.aceita`/`os.devolvida` (linha 4) e `gravacao.setup_aprovado` (linha 11) | Coordenação (anexo ficha técnica) |
| 9 | Nota HOJE | "ninguém grava" → [A CONSTRUIR] + filas de saída já construídas (`webhook_outbox`) | V1-D14 |
| 10 | P01 | + RN-27 (vendedor não usa o Lux), LGPD religião, trava de CNPJ (221 repetidos) | RN-27, V5-38, V1 A-06 |
| 11 | P02 | regra única → carteira/rodízio (RN-03) × lead novo à mão (RN-06), RN-19, RN-20, plano-D39; risco do rodízio sem histórico (plano-D42); três motores de distribuição (Singu, Zapp, `/lead-routing` do Champions) | V5-19, V1 A-05, A-14, D05, B-06 |
| 12 | P03 | + regras de prospecção 2024; cadência [CONSTRUÍDO, SEM TESTE]; porta do Zapp desligada | V5-39, V1 A-15 |
| 13 | P04 | Sicoob → [CONSTRUÍDO] como sistema próprio; entrega ao Champions [A CONSTRUIR] (DD-19) | V1, DD-19 |
| 14 | P05 | + conferência "já foi cliente/indicação"; SLA 1 h (RN-16); regras de atendimento do Zapp; RN-17; Fuxico não avisa o Champions; fila Zapp→Singu [PARCIAL] | V6 A-04, V5-37, V1 B-01, B-11 |
| 15 | Fase 1 | + régua 4/24/48 h de retorno (BizProc 4852), follow-up plano-D3, validade 7 dias (RN-05), parado 15 dias (RN-20) | V6 B-03, RN-05, RN-20 |
| 16 | P06 | + casamento de cliente por e-mail/telefone, descarta id do Singu | V1-D09 |
| 17 | P07 | + desconto 15%/gestor (RN-04, Q11), preço de gravação ×2,15, margem 2× (confirmar), política de frete (confirmar); desconto [DEFEITO] (`query-policy.ts:524-526`) | RN-04, V5-28, V5-13, V5-11, V1-D06 |
| 18 | P08 | + prioridade = pedido fechado; SLA 8 h (RN-16); IA → NÃO VERIFICADO | V6 A-08, RN-16 |
| 19 | P09 | + rodadas sem limite (RN-23) | RN-23 |
| 20 | P10 | [QUEBRADA] → [DEFEITO] com `quote-sync-promo-champions/index.ts:16` (banco antigo) e `quotes_inbound` sem tela; PDF n8n "15 dias" × RN-05 | V1-D08, V6 |
| 21 | P11 | WhatsApp pelo Zapp → [CONSTRUÍDO, SEM TESTE] direto do provedor, link do PDF 30 dias | V1-D11 |
| 22 | P12 | + SPA 1954 (análise do comprador); Fuxico [DEFEITO] (envio falso) | V6 B-11, V1 B-10 |
| 23 | P13 | motivo de perda "a construir" → [PARCIAL] (existe desde 02/12, opcional; lista Valor/Prazo/Atendimento/Desistiu); aprovação por link → portal Sicoob [CONSTRUÍDO] reaproveitável; volta ao Gifts [DEFEITO] | V1-D02, V1-D03, C-02, V6 A-03 |
| 24 | P14 | + tipo de pedido e número C<vendedor>; conversão perde gravação [PARCIAL] | V5-33, V1-D10 |
| 25 | P15 | + modo fiscal **CONFLITO** plano-D16 × RN-18; qualidade do cadastro do Singu | RN-18, V1 A-11 |
| 26 | P16 | regra antiga → RN-07..10 completa (50% sinal, 90 dias, 14 dias, 3x > R$ 5.000, bloqueio 15 dias), Serasa (plano-D33), 2 h (RN-16); **CONFLITO** 30% × 50%; [REAL] → ida [CONSTRUÍDO] / volta [CONSTRUÍDO, SEM TESTE] | RN-07..10, V6 A-02, V1-D01, V2-OP-01 |
| 27 | P17 | formalização genérica → só e-mail corporativo (RN-24), modelo de e-mail em uso; comissão e meta nascem aqui (RN-02, RN-25) | RN-24, V5-07 |
| 28 | P18 | + peça piloto e "faturar parcial" no item; envio ao Supply [DEFEITO] (sem valor/prazo, `20261128130000_…sql:196-206`) | RN-12, plano-D17, V2-OP-11 |
| 29 | P19 | + boleto 14 dias pelo modo fiscal; **data-limite de despacho** definida pela Logística; PRs #1079/#770 | V6 A-12, V1-D04, V2-OP-16 |
| 30 | Fase 3 | + nota de paralelismo (liso: O.S. ∥ compra) e Compras define a ordem do dia | V2-OP-18, V5-26 |
| 31 | P20 | + regras de Artes; prioridade [DEFEITO] (`fast_gravacoes.ts:61`); envio ao Supply desligado [DEFEITO] (`20261203160000_…sql:14-50`); arte guardada mas não enviada | V5-27, V2-OP-02, 03, 12 |
| 32 | P20 | "tiragem +2%" → **quantidades da O.S.** (lisa: vendida + liberada pela triagem; fabricada: +2%); [PARCIAL] com `…20260317181517_…sql:25,31-32` e `ServiceOrder.tsx:760,772` | Regra do dono 06/12/2026 |
| 33 | P21 | + 3–5 secundários, troca de produto, homologação provisória (RN-22), SLA 8 h; alçada provisória "TI 02"; **quantidade vendida × a comprar (+2% / +3% vidros e porcelanas)** [A CONSTRUIR] | V5-23, V6 A-17, V2-OP-04, regra do dono 06/12 |
| 34 | P22 | + quantidade a comprar; alteração de valor; RN-11; XBZ espelho [CONSTRUÍDO] parado desde 04/12 | V5-12, V2-OP-14, regra do dono 06/12 |
| 35 | P23 | saldo "no despacho/triagem" → sinal até 50%, saldo após triagem (RN-21), OCF retém (RN-34), visões antifraude; pagamento próprio do Supply [DEFEITO] (`20261113122251_…sql:228,260`) | RN-21, RN-34, V6 A-15, plano-D1, V2-OP-07 |
| 36 | P24 | peça piloto sempre → só se pedida, com foto; **CONFLITO** do saldo do fabricado (3 momentos); fabricado com +2% | RN-12, V5-03, V2-OP-08, V6 A-17, V6 C-05, regra do dono 06/12 |
| 37 | P25 | + levantar NF, valor, volumes e peso antes de cotar | V6 A-19 |
| 38 | P26–P27 | + plano-D2, plano-D14, regras Lalamove, confirmação de quem recebeu; Lalamove [CONSTRUÍDO] | V5-46, V6 A-18 |
| 39 | Fase 5 | + bloco de rastreabilidade e custódia (RN-33/35), plano-D50/51/55 | RN-33, RN-35 |
| 40 | P28 | conferência completa → Entrada só conta volumes; Triagem abre | V5-30 |
| 41 | P29 | + OCF/quarentena (RN-34), plano-D53/D60, crédito XBZ, saldo liberado; **quantidade liberada para personalização** vai à O.S. | V5-10, RN-34, regra do dono 06/12 |
| 42 | P31 | + ordem do funil de Gravação ao vivo (B-08) e funil curto das técnicas de apoio; O.S. com quantidade vendida e liberada | V6 B-08, regra do dono 06/12 |
| 43 | P32 | peça piloto sempre → só se pedida (RN-12); perdas RN-13; Q23 tiragem → sobra vem da compra (+2%/+3%) | RN-12, RN-13, regra do dono 06/12 |
| 44 | P31, P32, P32b, P20 | + "Ficha técnica de gravação — ver `capitulos/anexo-FICHA-TECNICA-DESIGN-FAST.md`" com `os.aceita`, `os.devolvida`, `gravacao.setup_aprovado`, `receita.aprovada` | Coordenação |
| 45 | P32b | + duas rotas, romaneio ida/volta, 1ª peça, auditoria antes de pagar | V2-OP-10, V5-29, V6 A-07 |
| 46 | P33 | + START/STOP, pendências padrão, cronograma de Compras | V6 A-09, V5-26 |
| 47 | P34 | + presente do comprador, pedido incompleto | V5-32, V6 A-10, V5-16 |
| 48 | Fase 6 | + quadro "faturamento × modo fiscal": remessa + venda após a entrega (Closer confirma data e meio de pagamento e pede NF de venda e boleto) × venda na saída; **CONFLITO** plano-D16 × RN-18; **CONFLITO** venda à ordem × plano-D19 | V6 A-01, V5-14 |
| 49 | P35 | + aprovação da cotação (2024), aéreo/ônibus, modais e nota 1–10; **Jamef/Braspress/Total Express/FedEx já cotam no n8n** ("Cotação Automatica LOG") | V5-36, V6 A-11, C-04 |
| 50 | P36 | NF "simulador" → [A CONSTRUIR] "Emissão indisponível" (`NovaNFeForm.tsx:219,477`); Asaas sandbox → [CONSTRUÍDO, SEM TESTE] apontando para produção (`asaas-proxy/index.ts:44,166-171`) | V2-OP-05, V2-OP-06 |
| 51 | P37–P39 | + via assinada, foto da coleta, funil 1476; SEFAZ; reentrega (RN-14) | V6 A-10, B-10, V5-36, RN-14 |
| 52 | P42 | movido para antes de P40; pipeline Pós-Venda (A-01); defeito pós-entrega (RN-26) | V6 A-01, V5-40, RN-26 |
| 53 | P40 | + NF de venda a pedido do pós-venda, aviso ao vendedor antes de cobrar, RN-09 | V5-15, RN-09 |
| 54 | P41 | + fatura quinzenal da Rodonaves, Q55 | V5-36 |
| 55 | P43 | + listas padrão de pendência e transporte interno | V6 A-14 |
| 56 | P44 | comissão "REAL" → [DEFEITO] (nasce em `won`/`completed`, `20261013130000_…sql:32-36`) frente a RN-02; regra completa RN-01/02/03/25, plano-D41; nota da lição de out/2026 | RN-02, V5-02 |
| 57 | P45 | + `registrar_pedido_erp` [CONSTRUÍDO, SEM TESTE], ninguém chama; plano-D42 | V1 A-01 |
| 58 | §3.9 | + cliente novo (CONFLITO 30×50), inadimplente, cancelamento (RN-11), tipos de pedido, amostra (limite é da SPOT), venda à ordem (CONFLITO), pedido incompleto, valor máximo por nota, reentrega, defeito pós-entrega, perda acima de 2% (RN-13); "Regra antiga D6" → "plano-D6" | V5-20, 21, 33, 35, 16, RN-11/13/14/26 |
| 59 | §3.10 | D0, D0–D1… → Dia 0, Dia 1…; + RN-16, plano-D51, data-limite, Entrega + 3 dias (NF de venda), Entrega completa + 14 dias (boleto); **CONFLITO** 21–30 × 15 dias (Q24); régua de prazos de tarefas (2 dias antes → hoje → +1 → +2 → +3) | V6 A-13, RN-16 |
| 60 | Toda a Parte | IDs de achados do V1 escritos "V1-Dnn" (nunca "D-xx" solto) | Brief regra 2 |

## B. Mudanças na Parte 4

| # | Trecho | Antes → Depois (1 linha) | Origem |
|---|---|---|---|
| 1 | Abertura | "23 departamentos oficiais" → 27 no Bitrix ao vivo + taxonomia de 23 (24 com Contabilidade futuro) | V3 C-05, V5-41 |
| 2 | Nota de pessoas | "não existe organograma nominal de 2026" → chefes e equipes do Bitrix ao vivo em 06/12 (58 ativos); anos anteriores como histórico | V3 C-05, L-04 |
| 3 | Nova §4.0 | tabela Bitrix (27) × taxonomia, com chefe e ativos; 3 pontos para o dono | V3 C-05 |
| 4 | Mapa | SDR P02–P03 → P03; Closer + P02 (coordenação); Logística + P19; Contas a Pagar + P32b; DP + P44; linhas Contabilidade e Diretoria (DD-08); "decisão pendente" → DD-09 | V3 I-04, I-08 |
| 5 | 4.1 | + RN-27, LGPD, rotina diária 08:20/08:30/09:20 da empresa; ninguém ativo (Gabriel prospecta pela TI) | V5-25, V5-38, V3 C-05 |
| 6 | 4.2 | "Diretriz 5 times" → NÃO VERIFICADO; 0 SDR ativo; regras de prospecção; RN-20; "0 cadências / 19.102 leads" → marcas de construção | V3 S-02, V5-39, Brief |
| 7 | 4.3 | vendedores 2024 → 8 ativos de 06/12; prazos 4/24/48 h; pipeline Pós-Venda; motivo de perda; regras RN-01..06, 11, 19, 24..26; metas R$ 400 mil e 30 pedidos; prêmios (confirmar com o dono); "comissão [REAL]" → [DEFEITO] | V6 A-01, A-03, A-05, B-03, B-11, V5-34, V5-35 |
| 8 | 4.4 | + prioridade = pedido fechado; RN-16, RN-23; [PLANEJADO] → [PARCIAL] (editor existe) | V6 A-08 |
| 9 | 4.5 | "tiragem adicional automática +2%" → **quantidades da O.S. (regra do dono 06/12)**; regras de Artes; [DEFEITO] prioridade e envio ao Supply; ficha técnica (anexo) | Regra do dono 06/12, V5-27, V2-OP-02/03, coordenação |
| 10 | 4.6 | equipe ao vivo; **quantidade vendida × a comprar (+2%/+3%)** [A CONSTRUIR]; RN-21/22/34, plano-D37/53/60, 3–5 secundários, homologação por nota, alteração de valor, Compras define a ordem do dia; **CONFLITO** saldo do fabricado | Regra do dono 06/12, V5-12, 23, 24, 26, V6 A-17, V2-OP-08 |
| 11 | 4.7 | + data-limite de despacho; SPA/robô 1810; funis 1476 e 202; regras Lalamove; modais e nota 1–10; transportadoras no n8n; homologação por nota; **CONFLITO** plano-D34 × DD-03 | V6 A-11, A-12, A-18, A-19, B-09, B-10, C-04, V5-24, V5-36, V5-46 |
| 12 | 4.8 | + Entrada só conta volumes; bip/custódia (RN-33/35), plano-D50/51 | V5-30 |
| 13 | 4.9 | + "Estoque e Tiragem" no Bitrix; OCF, quarentena, saldo liberado; quantidade liberada vai à O.S.; plano-D51/55 | RN-34, regra do dono 06/12 |
| 14 | 4.10 | ordem do funil Planejamento → ordem ao vivo (B-08) + funil curto das técnicas de apoio; peça piloto só se pedida; RN-13; sobra +2%/+3%; ficha técnica (anexo) | V6 B-08, RN-12, RN-13, coordenação |
| 15 | 4.11 | + START/STOP, pendências padrão, cronograma de Compras; "0 uso" → [CONSTRUÍDO, SEM TESTE] | V6 A-09, V5-26 |
| 16 | 4.12 | + presente do comprador, via assinada, foto, pedido incompleto | V6 A-10, V5-32, V5-16 |
| 17 | 4.13 | + regras de crédito e de faturamento; gatilho do pós-venda; **CONFLITO** 30×50, plano-D16 × RN-18, venda à ordem; "crédito [REAL]" → ida construída / volta sem teste; NF "Emissão indisponível"; Asaas produção sem configuração; aviso ao vendedor antes de cobrar | RN-07..10, V6 A-01, A-02, V5-14, 15, V2-OP-05/06 |
| 18 | 4.14 | + bloqueio de duplicidade, auditorias antes de pagar, visões antifraude, alteração de valor, RN-32/36; [DEFEITO] pagamento do Supply | V6 A-06, A-07, A-15, V5-12 |
| 19 | 4.15 | + fechamento do mês do DP (RN-15); Terceirizados/Ex-Colaboradores como situação; Auditoria/Patrimônio; Contabilidade futuro; Tecnologia faz prospecção; DD-08/DD-09 | V5-31, V5-41, V3 C-05 |

## C. Regra nova do dono (06/12/2026) — quantidades: conferência no código (só leitura)

- **Design:** a O.S. tem `quantity` ("Quantidade (peças)"), `qtd_compra` ("Qtd. Compra") e `qtd_liberada` ("Qtd. Liberada para Personalização") — `Promo_Design_V2/supabase/migrations/20260317181517_9712c083-b95c-4691-918d-642b758df950.sql:25,31-32`; tela `src/features/service-orders/pages/ServiceOrder.tsx:760,772`. São texto digitado à mão (padrão "igual à quantidade"); sem +2% do fabricado; sem ligação com a triagem do Estoki; o envio leva só `quantity` (`20261125120000_integration_multi_destino.sql:215`). Marca: **[PARCIAL]**.
- **Supply:** a solicitação tem um único campo `quantidade`; nenhuma busca achou cálculo de acréscimo (+2%/+3%), campo de quantidade vendida × a comprar nem regra para vidro/porcelana. Marca: **[A CONSTRUIR]**.
- Aplicada em P20, P21, P22, P24, P29, P31, P32, §3.9 e nos departamentos Artes – Fechamento (4.5), Compras (4.6), Triagem (4.9) e Gravação (4.10). A perda aceita de 2% (RN-13) foi mantida: é outra regra (quem paga a perda).

## D. Ficha técnica Design → Fast (pedido da coordenação)

- Remissões acrescentadas em P20, P31, P32, P32b (Parte 3) e em 4.5 e 4.10 (Parte 4), com eventos `os.aceita`, `os.devolvida`, `gravacao.setup_aprovado`, `receita.aprovada` e marcas [PARCIAL]/[A CONSTRUIR] tiradas do §6 do anexo.
- **Divergências:** (1) o anexo não está em `anexos/FICHA-TECNICA-DESIGN-FAST.md`, e sim em `capitulos/anexo-FICHA-TECNICA-DESIGN-FAST.md` — citei o caminho real; se o arquivo mudar de lugar, ajustar as 6 remissões. (2) O anexo numera suas decisões como **DD-37..DD-39**, não DD-25..27 como informado — não citei número de DD nas remissões; a Parte 10 precisa alinhar.

## D2. Atualização do dono (06/12/2026): ficha por Produto × Técnica (FTPT)

- P07: "o vendedor só vê técnica com FTPT validada ou em teste" — **[PARCIAL]** (o Gifts já tem produto × local × técnica com nº máximo de cores, `20251214204856_…sql`; sem parâmetros nem situação da ficha). Também em 4.3.
- P20 e 4.5: a O.S. herda a FTPT (Gifts, editada pelos líderes técnicos do Fast) e só acrescenta o que é do pedido.
- P31, P32 e 4.10: eventos `ftpt.validada`, `ftpt.versionada`, `ftpt.ajuste_proposto` — **[A CONSTRUIR]**.
- Fonte: `capitulos/anexo-FICHA-TECNICA-DESIGN-FAST.md` §2, §3, §6 e §8 (decisão DD-37: FTPT no Gifts).

## E. Achados que NÃO apliquei (e por quê)

| Achado | Motivo |
|---|---|
| V1-D07, V1-D09 (parte de cadastro), V1 A-01..A-04, A-07..A-10, A-12, A-13, A-15..A-17 (exceto o que entrou nos passos), B-02..B-05, B-07, B-08, B-10, B-12, C-01, C-03..C-06 | Tratam do estado de sistemas, integrações e dossiês: pertencem às Partes 2, 6, 7 e 9 e aos dossiês `sistemas/*.md`; na Parte 3 entrou só o que muda a marca de um passo |
| V2-OP-15, 19, 20 | Inventário de filas, painéis legados e plano de construção: Partes 7 e 9 |
| V3 C-01, C-03, C-04, C-06..C-09, C-11..C-13, E-02..E-07, I-02, I-05..I-07, I-09, I-11, L-01, L-02, L-07..L-09, M-01, M-02, S-01, S-03..S-05, G-01, G-04..G-07 | Consistência de outras Partes (capa, fontes da verdade, colaboradores, Bitrix de-para, n8n, estado real, glossário) |
| V3 L-05 | Cadastro de colaboradores e cargos no DP: Parte 5 (citei só a necessidade em 4.15) |
| V5-01, V5-17, V5-42..V5-45 | Fontes da verdade, cobertura de fontes e glossário: Partes 2, 10 e anexo de cobertura |
| V6 B-01, B-02, B-04, B-05, C-01..C-03, C-06 (parte), C-08 | Mapa Bitrix e n8n: Partes 8 e 8b (em P04 citei só o efeito do modo teste do n8n) |
| V6 A-16 | Segurança do Bitrix: Parte 9.6 |
| V6 A-20 | Histórico do projeto Bitrix: Parte 8 |
| V6 A-11 "NF de transporte com valor 1/4" | Não publicado, por ordem do brief |
| Escolha entre regras em conflito (30%×50%; saldo do fabricado em 3 momentos; plano-D16 × RN-18; venda à ordem × plano-D19; plano-D34 × DD-03; prazo 21–30 × 15 dias) | Não escolhi: marcados "CONFLITO — ver Parte 10" |
| Valores de prêmios, margem 2× e política de frete | Entraram como "confirmar com o dono" (vieram da equipe, não do dono) |
| Pessoas além de nome e cargo | Regra 6 do brief |

---

## MUDANÇAS — Editor E3 (Parte 5 e Parte 10 + Glossário), versão 1.1

Arquivos editados:
- `~/projetos/_tmp/claude/manual/capitulos/05-COLABORADORES.md`
- `~/projetos/_tmp/claude/manual/capitulos/10-DECISOES-E-GLOSSARIO.md`

Fontes conferidas por mim (somente leitura):
- Bitrix ao vivo: `validacao/bx/users_0.json`, `users_50.json`, `users_100.json` e `dept.json`. São 58 contas ativas; li só o nome, o cargo e o departamento.
- Regras do dono: `claude-planos-00-README.md`, linhas 74–113 (§4 e §4.2) e 224–333 (§7, §7.1 e §7.3).
- Servidor: `validacao/srv/txt/002_00 - Prazos de Tarefas.xlsx.txt` e `024_Pipeline - Expedição - Saída.xlsx.txt`.
- Código:
  - `Promo_Design_V2/src/features/service-orders/pages/ServiceOrder.tsx:760-778` e `docs/pendencias/PND-10-webhooks-erp.md`;
  - grep em `Promo_Supply_V2/src` e `supabase`: nenhum campo de "vendidas × a comprar" nem de percentual.
- Acervo:
  - `conversas/claude/Joaquim995/2026-10/2026-10-26_vendedora-com-vendas-forjadas_8c9694d7.md:1589`;
  - `conversas/claude/Ti01/2025-12/2025-12-02_automacoes-e-processos-para-bitrix24-na-promo-brindes_4ac7e703.md:1910` e linha 2015.

## Parte 5 — 05-COLABORADORES.md

| # | Trecho antes → depois | Origem |
|---|---|---|
| 1 | Abertura: só "Zapp Web V2 (regra do dono)" → acrescenta que o Zapp se ajusta ao departamento e que o perfil vem do cargo no DP V3 (RN-30) | V5 (RN-30) |
| 2 | Fontes e nota "retratos nov/2026, mar/2026, set/2024, NÃO VERIFICADO" → fonte = Bitrix ao vivo de 06/12/2026 (só nome e cargo) + README do dono. A regra passa a ser "cargo previsto, sem titular hoje" | V3 L-03, L-04, L-05 |
| 3 | 5.1 Diretor: "Painel de diretoria não existe" → "[A CONSTRUIR] (DD-08)". Acrescentados o aval da homologação provisória (RN-22) e os alertas da régua | regra 1 do brief; V5-23 |
| 4 | 5.1 Diretora Financeira: "Danila / aprovação de pagamentos (quórum)" → "Danila Silva (Diretora - Financeiro)". A aprovação passa a ser feita por 1 pessoa que não seja quem lançou, nas 3 faixas; a diretora aprova o prazo fora do padrão (RN-10) | V3 I-10; V2-OP-07; V5-05 |
| 5 | 5.2: nova nota "HOJE: SDR e Inteligência sem ninguém ativo; a prospecção é feita por Gabriel (Tecnologia e Gestão)" | V3 L-04 |
| 6 | 5.2 LDR: "Emy (2023)… envio ao Singu" → "cargo previsto, sem titular hoje". O envio ao Singu fica [A CONSTRUIR] (a saída do Lux hoje é o Bitrix). Acrescentada a RN-27 | V3 L-04; V1 A-17; V5 (RN-27) |
| 7 | 5.2 SDR: "Róger, Guilherme (2024)" → "cargo previsto, sem titular hoje". O SDR só prospecta inativos e ICP e recebe comissão 1 vez, na 1ª compra | V3 L-04; V5 (RN-03) |
| 8 | 5.2 Closer: lista de 2024 (com Letícia) → os 8 Executivos de Vendas ativos. Acrescentadas as regras RN-03, RN-04, RN-12, RN-18, RN-24 e RN-02, o número próprio (plano-D7) e o pedido de NF e boleto no pós-venda | V3 L-03; V5-02, V5-07, V5-19; V6 A-01 |
| 9 | 5.2 "Coordenador de Vendas — Vanessa (2024)" → "Coordenador(a) Comercial (gestor comercial)", sem titular no Bitrix, com DD-33. A linha passa a ter as regras RN-06, RN-20, RN-19, RN-04, RN-10, RN-24, plano-D39, RN-26, RN-28 e RN-27. Desconto no Gifts: só os papéis supervisor, gerente ou admin aprovam | V5 (V5-19, V5-18, V5-21); V1 D-06 |
| 10 | 5.2: nova nota "Metas e rotina do Closer (desenho do dono)", com o aviso de que a meta diverge entre as fontes (R$ 400 mil × R$ 300 mil) | V6 A-05; V5-34 |
| 11 | 5.3: nomes padronizados — Heloisa Santos, Camile Araújo e Matheus Santos. O Arte-finalista fica "cargo previsto, sem titular hoje". Acrescentados o SLA de 8 h (RN-16) e as rodadas sem limite (RN-23) | V3 I-10, L-05; V5-22 |
| 12 | 5.3 Fechamento: "tiragem +2%" → regra do dono de 06/12/2026. Lisa: qtd vendida + qtd liberada pela triagem. Fabricada: +2% na O.S. Marca [PARCIAL] (campos digitados à mão em `ServiceOrder.tsx:760-778`). A ordem dos fechamentos é de Compras. O destino da O.S. aponta para o conflito DD-11 | regra nova do dono 06/12; V5-26; V2-OP-03 |
| 13 | 5.4 Coord. Compras: "Vanessa e Thaina (mar/2026); Amanda Lima" → "Amanda Lima (Coordenação - Compras)". A peça piloto passa a ser "só quando o cliente pede". Ela decide troca, devolução ou conserto (conversa de 02/12/2025) e prioriza as filas. Acrescentados a OCF (RN-34) e a plano-D53 (proposta) | V3 L-05; V5-03, V5-10, V5-26 |
| 14 | 5.4 Comprador: "Engel; Ana Júlia (2024)" → Engel Oliveira. O Supply mostra vendidas × a comprar (+2% e +3% em vidro e porcelana), [A CONSTRUIR]. Acrescentados cotação em 8 h, "pede, não paga" (plano-D1) e sinal ≤ 50% com saldo após a triagem (RN-21; DD-29) | regra nova do dono 06/12; V5-04, V5-22; V6 A-15 |
| 15 | 5.4 Logística: Andressa Galvão + Marcus Vinicius. Acrescentados a data-limite de despacho e "o Loggi decide, o Lalamove executa" (plano-D2) | V3 L-05; V6 A-12; V5-01 |
| 16 | 5.4 "Assistente de Compras-Logística — Danyelle" → "Analista de Logística — Tiago". Danyelle Paiva hoje é Executiva de Vendas | V3 L-05 |
| 17 | 5.5: todos os nomes trocados pelos do Bitrix ao vivo. Entrada: Gabriel Souza. Ajudante: Joabe Soares. Triagem: Thais Oliveira. Estoque: Sandra Costa. Gravação: Deive Silva e técnicos. Manuseio: Ana Maria e os 10 embaladores. Saída: Wesley. Especialista de CQ: "cargo previsto, sem titular hoje" | V3 L-05, 4.4 |
| 18 | 5.5: a Entrada conta volumes sem abrir e bipa (RN-33); a Triagem reprovada abre OCF e a decisão é de Compras; aceite e foto nas transferências (RN-35); perdas acima de 2% → o gravador repõe (RN-13); peça piloto só se o cliente pediu (RN-12) | V5-30, V5-10, V5-20, V5-03 |
| 19 | 5.5 Saída: "NF autorizada" → "documento fiscal de saída conforme o modo fiscal". Acrescentados o presente do comprador, a Mini DANFE e a foto da coleta | README:102; V6 A-10 |
| 20 | 5.6 Crédito: Larissa Silva (Analista Financeiro). Acrescentadas a regra RN-07..RN-09 e o SLA de 2 h. Situação **[PARCIAL]**: 160 análises de teste, nenhuma decisão devolvida | V5-06; V2-OP-01 |
| 21 | 5.6 Faturamento: "Clarkson Gabriel; Andriele (2024)" → "Clarkson Gabriel (Assistente Administrativo) e Larissa Silva". Acrescentados o modo fiscal (plano-D16 × RN-18, DD-27), RN-10, plano-D17 e o pedido de NF de venda feito pelo Closer depois da entrega | V3 L-05; V5-05, V5-14, V5-16; V6 A-01 |
| 22 | 5.6 Cobrança: "—" → Larissa Silva. Acrescentados RN-09 e "o atraso não mexe na comissão" (RN-02) | V5-06, V5-02 |
| 23 | 5.6 Contas a Pagar: "Larissa Silva; Náudia (2023)" → Larissa Silva, com chefe Danila Silva. Acrescentados a visão separada de Compras, a alçada com 1 aprovador diferente e o saldo só após a triagem e sem OCF | V6 A-15; V2-OP-07; V5-04 |
| 24 | 5.6 Controladoria: "Danila" → "Danila Silva". Acrescentado o patrimônio (RN-32) | V3 I-10; V5 (RN-32) |
| 25 | 5.7: DP, RH, Manutenção e Limpeza ficam "cargo previsto, sem titular hoje". TI → Abner Pereira (+ Murilo). Nova linha "Prospecção de Empresas — Gabriel". Gestão de Processos fica "sem cargo com esse nome". Acrescentados RN-15, plano-D26, RN-31, RN-29 e RN-28 | V3 L-04, L-05; V5-31, V5-43 |
| 26 | 5.8 dia-exemplo, reescrito pelas regras do dono: "D+n" → "Dia n"; lead e número próprio (RN-06, plano-D7); desconto de 15% (RN-04); SLAs (RN-16); validade de 7 dias e follow-up (RN-05, plano-D3); crédito de cliente novo com 50% + 50% e sem "3 parcelas" (RN-07, RN-10); formalização só pelo e-mail corporativo (RN-24) | V5-02, V5-04, V5-05, V5-06, V5-07, V5-18, V5-22; V3 E-01 |
| 27 | 5.8, continuação: provisão da comissão na formalização (RN-02, RN-25); sinal pago antes da produção; data-limite da Logística; quantidades pela regra de 06/12 (510 canetas e O.S. do boné com +2%); Compras pede e o Finance paga em visão separada | V5-02; V6 A-12, A-15; regra nova do dono |
| 28 | 5.8, final: peça piloto só no boné (RN-12); saldo da confecção após a triagem (RN-21, DD-29); OCF; comissão firme no Dia 18; NF de simples remessa na saída; NF de venda e boleto depois da entrega, pedidos pelo Closer (plano-D16, V6 A-01); comissão na folha do DP e percentuais pendentes (DD-32). O passo 20 antigo ("comissão liberada quando a venda está paga") foi removido | V5-02, V5-03, V5-04, V5-10; V6 A-01, A-10 |
| 29 | Nota final: "funcionam de ponta a ponta só os passos 6–7 e a ida ao Supply" → crédito [PARCIAL] (exercitado em teste) e envio ao Supply [PARCIAL] (pausa do plano-D12: NÃO VERIFICADO se já foi feita) | regra 1 do brief; V2-OP-01 |
| 30 | Nova 5.9 "Equipe ativa no Bitrix (resumo)": 58 contas, 8 robôs/genéricas, **2 contas de Ex-Colaboradores ainda ativas** (Leandro, Vitoria), terceirizado e departamentos vazios | V3 4.3/4.4, L-05 |
| 31 | Nova 5.10 "Regras que valem para todos os cargos": RN-28, RN-29, RN-30, RN-31, RN-33 e RN-35 | V5 (pedido do coordenador) |
| 32 | Nova 5.11 "Régua de prazos": RN-16, plano-D3/BizProc 4852, RN-05, RN-20, RN-19, plano-D39, plano-D53 (proposta), RN-35, a régua de tarefas "prestes a vencer → risco iminente" e RN-17 | V6 A-13, B-03; V5-22 |
| 33 | Nova 5.12 "Presente do comprador": quem escolhe e os 5 passos da Expedição; [A CONSTRUIR] | V6 A-10; V5-32 |
| 34 | Nova 5.13 "Compras pede, Financeiro paga": plano-D1, as duas visões separadas (SPA 1436 × 1424), a alçada, a solicitação de alteração de valor e o aceite só pelo e-mail corporativo | V6 A-15; V2-OP-07; V5-12; V5-07 |

## Parte 10 — 10-DECISOES-E-GLOSSARIO.md

| # | Trecho antes → depois | Origem |
|---|---|---|
| 1 | "D-01…D-24" → "DD-01…DD-24", **com o mesmo número** (pedido do coordenador). As novas começam em DD-25. Nova nota "Como ler os códigos" (DD / plano-D / RN, com as datas) | V3 E-01; brief, regra 2 |
| 2 | 10.1 ganhou a coluna "Fonte e data", com README:linha para cada decisão | V5-01 |
| 3 | DD-02: "plano D13" → plano-D9 + doc 13 + exceção plano-D31 (os títulos em aberto migram) | V3 E-01; V5-44 |
| 4 | DD-03: acrescentado que ela substitui o plano-D34 (transportadoras) e o plano-D8/FU-01 (e-mail). O Loggi fica só com os dados de API | V3 C-04; V5-45 |
| 5 | DD-05 → plano-D21; DD-06 → plano-D6 ("até haver filial operando"); DD-01 → README:74–90 | V3 E-01 |
| 6 | D-10 (pendente) → **DD-10 decidida** (plano-D1, 25/11), com remissão à 5.13 | V5-01 |
| 7 | D-12 (pendente) → **DD-12 decidida** (plano-D2): o Loggi decide e o Lalamove executa. O critério "Grande SP" é marcado como recomendação da engenharia; o limite segue pendente (DD-13) | V5-01 |
| 8 | D-16 (pendente) → **DD-16 decidida** (plano-D25, plano-D26, RN-31), incluindo o My Place | V5-01, V5-43 |
| 9 | D-17 (pendente) → **DD-17 decidida** (plano-D18): 3 empresas no Finance. Os nomes "Brasil Marcas, João Batista, Joaquim Ataides" foram trocados por "razão social conforme o cadastro do Finance (NÃO VERIFICADO)" | V5-01, V5-42 |
| 10 | D-18 (pendente) → **DD-18 decidida** (plano-D8): Hello = telefonia, Zapp = WhatsApp; no e-mail vale a DD-03 | V5-01, V5-45 |
| 11 | D-20 (pendente, "volta?") → **DD-20 decidida** (RN-24 + modelo de out/2026). Inclui a pendência da cláusula da proposta | V5-01, V5-07 |
| 12 | D-21 (pendente, "liberada quando o título é pago") → **DD-21 decidida** (RN-02 = plano-D10, RN-01, RN-25). Registrado que a recomendação da versão 1.0 estava errada, com o **alerta** da lição da fraude (conversa de 26/10, linha 1589) | V5-01, V5-02 |
| 13 | D-22 (pendente) → **DD-22 decidida** (RN-08 e a tabela §4.2) | V5-01 |
| 14 | Nova **DD-25 decidida**: o Zapp V2 é o definitivo (plano-D20). Responde à pendência "D-26" sugerida na V3 L-08 | V3 L-08 |
| 15 | Nova **DD-34 decidida**: quantidades de compra e da O.S. (regra do dono, 06/12/2026). Supply [A CONSTRUIR]; Design [PARCIAL] | regra nova do dono (brief) |
| 16 | Pendentes que ficaram: DD-08, DD-09, DD-13, DD-14 (agora cita o plano-D35: nada é apagado), DD-15 (refinada com DD-03 e plano-D21), DD-19, DD-23 e DD-24 (cita o plano-D9). Novas: **DD-32** (percentuais de comissão, plano-D41) e **DD-33** (gestor = coordenador comercial? quem ocupa?) | V5-01, V5-17 |
| 17 | D-11 (pendente) → **DD-11 na 10.3** (conflito): arquitetura de 25/11 × PND-10 do Design (só o Fast). Recomendação: ambos, conforme o destino | V2-OP-03 |
| 18 | Nova seção **10.3 Conflitos nas decisões do dono**: DD-11 (destino da O.S.), DD-26 (venda à ordem × plano-D19), DD-27 (plano-D16 × RN-18), DD-28 (50% × 30% de entrada) | V2-OP-03; V5-14; V6 A-02; V5-06 |
| 19 | 10.3, continuação: DD-29 (saldo do fabricado: RN-21 × Bitrix 2.0 × 2024), DD-30 ("NF de transporte 1/4": validar com o contador), DD-31 (comissão RN-02 × lição da fraude, com 3 travas), DD-35 (e-mail: plano-D8 × DD-03, resolvido a favor da DD-03 com aviso) e DD-36 (transportadoras: plano-D34 × DD-03, idem). Cada uma tem recomendação | V2-OP-08; V5-04; V6 A-11; V5-02; V3 C-04; coordenador |
| 20 | Nova **10.4 Propostas herdadas** (plano-D42 a plano-D60, com recomendação, e Q1–Q82) | V5-17 |
| 21 | Glossário, verbete "[REAL]/[PARCIAL]/[PLANEJADO]/[QUEBRADA]" → legenda das 5 marcas, com o critério "nenhum sistema em produção" | V3 M-01; brief, regra 1 |
| 22 | Glossário, verbetes corrigidos: Tiragem (+2%/+3%, DD-34), Peça piloto (RN-12), Carteira/rodízio (RN-03 + RN-06), SDR/Closer (RN-03) e "NF de remessa/faturamento", que virou "NF de simples remessa" (NF de venda) | regra nova do dono; V5-03, V5-19, V5-14 |
| 23 | Glossário, verbetes novos: Modo fiscal, Provisão de comissão, Homologação provisória, OCF, OCI, VOL-, Custodiante, DD/plano-D/RN e "Dia 1, Dia 2" | pedido do coordenador; V3 E-01 |
| 24 | Glossário, termos novos de V3 L-09: Lead/LDR, Webhook, Ponte, n8n, Evolution, Bling, DANFE/Mini DANFE, CIF/FOB, AQL, TPM, RFM, CBO, RLS e Dossiê | V3 L-09 |

## Mapa de numeração (para os outros editores)

- **DD-01 a DD-24:** mesmo número das D-01 a D-24 da versão 1.0.
- **Novas decisões:**

| Número | Assunto | Situação |
|---|---|---|
| DD-25 | Zapp V2 definitivo | decidida |
| DD-26 | venda à ordem | conflito |
| DD-27 | modo fiscal | conflito |
| DD-28 | sinal 50% × 30% | conflito |
| DD-29 | saldo do fabricado | conflito |
| DD-30 | NF de transporte 1/4 | conflito |
| DD-31 | comissão × fraude | conflito/alerta |
| DD-32 | % de comissão | pendente |
| DD-33 | gestor/coordenador comercial | pendente |
| DD-34 | quantidades +2%/+3% | decidida, 06/12 |
| DD-35 | e-mail Fuxico | resolvido a favor da DD-03 |
| DD-36 | transportadoras no Singu | resolvido a favor da DD-03 |

- **A V3 sugeria "D-25 transportadoras" e "D-26 Zapp V3".** Não usei essas duas sugestões: as transportadoras viraram DD-36 e o Zapp virou DD-25. Quem citar "DD-25" querendo dizer transportadoras precisa trocar para DD-36.

## Achados NÃO aplicados (e por quê)

- **Pertencem à Parte 4 (`04-DEPARTAMENTOS.md`):**
  - V3 4.3, a tabela Bitrix × taxonomia;
  - V3 L-04, na 4.1/4.2;
  - V3 S-02, a diretriz "5 times";
  - V5-25, o ritual diário de alinhamento;
  - V5-41, que fala de 24 grupos;
  - V5-24, os critérios de homologação;
  - V5-46, as regras do Lalamove;
  - V6 A-11, a logística multimodal;
  - V6 B-10, os funis de coleta.
- **Pertencem à Parte 3 (`03-JORNADA-DO-PEDIDO.md`):**
  - V5-09, o modelo de compra;
  - V5-11, a política de frete (precisa da confirmação do dono antes de virar DD);
  - V5-13, a margem mínima de 2×;
  - V5-16, o pedido incompleto;
  - V5-21, cancelamento, reentrega e defeito;
  - V5-27 e V5-28, as regras de Artes e o preço de gravação;
  - V5-29, o romaneio da gravadora;
  - V5-33, os tipos de pedido;
  - V5-35, a amostra;
  - V5-36, a aprovação de frete;
  - V5-37, as regras de atendimento do Zapp;
  - V5-38, o dado sensível (religião);
  - V5-39 e V5-40;
  - V6 A-04, a distribuição do lead.
- **V3 G-05** (levar o Glossário para logo depois da Legenda) e **V3 E-07** (o "Como ler"): é decisão de montagem do manual, para o coordenador e a Parte 0.
- **V5-08** (os painéis legados da VPS como fonte de regras): pertence às Partes 2, 4 e 6.
- **V6 A-16** (segurança do Bitrix): pertence à Parte 9 (9.6).
- **V6 A-20** (cronologia do projeto Bitrix): pertence à Parte 8.
- **V3 L-08** (Visão × Sentinela e o destino do Singu V1): não achei decisão nem fonte do dono. Não criei pendência sem prova; fica para a Parte 6 ou para o coordenador.
- **V5-17** (as Q de maior peso, uma a uma): incluí só o ponteiro para Q1–Q82 na 10.4, para não copiar 82 perguntas.
- **V5-34** (valores de remuneração e prêmios): eles vieram da equipe, não do dono. Na Parte 5 entrou só o aviso de que as metas divergem.

---

## MUDANCAS-E4 — Partes 6, 7 e 9 (manual 1.1)

Editor: E4 · data: 06/12/2026 · capítulos: `capitulos/A-CATALOGO-DE-SISTEMAS.md` (Parte 6), `capitulos/B-MATRIZ-DE-INTEGRACOES.md`
(Parte 7), `capitulos/09-ESTADO-REAL-E-PLANO.md` (Parte 9). Conferências só leitura: `gh pr view` (Champions #1079, Finance #770
e outras citadas nas fatias), `git status`/`git log` dos clones, grep em `Promo_Supply_V2`, `Promo_Design_V2`, `Hello_V3`. Nenhum
valor de segredo foi copiado.

## Premissas para os outros editores
1. Frases únicas de integrações e de WhatsApp fora do Zapp: copiadas da MUDANCAS-E1 (Premissas 2 e 3), iguais nas Partes 7 (Resumo 1
   e 7, §5) e 9 (9.1, C3).
2. Contagens unificadas: jornada com **46 passos** = 37 [PARCIAL], 7 [A CONSTRUIR], 2 [DEFEITO] (P10, P44), lidos da tabela-resumo
   da Parte 3 já editada; malha de 39 eventos = 1 [CONSTRUÍDO] / 1 [CONSTRUÍDO, SEM TESTE] / 14 [PARCIAL] / 1 [DEFEITO] / 22
   [A CONSTRUIR]; 38 setas no mapa-alvo (V3 I-06). A Parte 1 deve usar os mesmos números.
3. Sentinela: a PR #547 (06/12, `dc0f25a79`) corrigiu as cópias de DP e Gifts; a do Singu continua [DEFEITO]
   (`sync-fonte-externa/index.ts:142-146`).
4. XBZ: **há alarme**. O vigia `xbz_sync_watchdog` abriu um alerta em 04/12 18:15 UTC (reconferido pela fatia A2 no banco do
   Supply, só leitura). O "sem alarme" da V2 está errado. Se o alerta chega a alguém: NÃO VERIFICADO.
5. Hello: o código grava no Bitrix (lead e registro de ligação: `Hello_V3/supabase/functions/bitrix-api/index.ts:139,149`;
   `useMultiChannelCall.ts:208`). A frase "o Hello só lê" da V3 C-03 vale só para contatos.
6. Regras novas do dono (06/12/2026) aplicadas:
   - **Quantidades (vendidas × a comprar, +2%/+3%):**
     - Supply [A CONSTRUIR]: só uma quantidade por item (`receive-os-sync/mapping.ts:31,139-154`).
     - Design [PARCIAL]: `qtd_compra`/`qtd_liberada` em texto livre (`20260317181517_…sql:25,31-32`; `use-service-orders.ts:294`); o envio ao Fast leva só `quantity` (`fast_gravacoes.ts:44`).
     - Supply `tipo_produto` chama "fabricado" de "liso" (`20260517123005_…sql:3,26`), o que não bate com os termos do dono.
   - **FTPT:** acrescentei linhas nas fichas Gifts, Design e Fast e as setas `ftpt.*`, `os.aceita`/`os.devolvida`, `receita.aprovada` e `ftpt.ajuste_proposto` na Parte 7 §1, todas [A CONSTRUIR]. Também entrou na Onda 3 (9.4).

## Mudanças — Parte 7 (B-MATRIZ-DE-INTEGRACOES.md)

| Trecho | Antes → depois (1 linha) | Achado de origem |
|---|---|---|
| Troca mecânica | [REAL]→[CONSTRUÍDO] 113 / [CONSTRUÍDO, SEM TESTE] 48; [PLANEJADO]→[A CONSTRUIR] 114; [QUEBRADA]→[DEFEITO] 17; Dnn→plano-Dnn 19; "[D13…]"→"plano de desligamento do Bitrix" | BRIEF regras 1–2 |
| Cabeçalho | "Nenhum banco… foi consultado" → conferido contra V1–V6 e PRs; critério de implantação | BRIEF |
| Resumo 1 | "só uma funciona nas duas pontas… crédito" → frase única E1 (crédito [PARCIAL]: ida exercitada em teste 160, volta nunca testada) | V1 D-01; V2-OP-01; V3 C-01 |
| Resumo 2 | "quebrada" → [DEFEITO] com `quote-sync-promo-champions/index.ts:16` + PRs #1079/#770 em andamento | V1; `gh pr view` |
| Resumo 5 | Design→Fast [CONSTRUÍDO] → [PARCIAL] exercitado 24/11; Supply desligado de propósito | V2-OP-02, V2-OP-12 |
| Resumo 6 | "10 repositórios; Hello escreve" → 12 sistemas; gravação diária NÃO VERIFICADO | V3 C-03 |
| Resumo 7 | "30 sistemas ou fluxos" → frase única E1 (9 sistemas + site desligado + 4 n8n) + 89 envios | V4-09; V1 C-03 |
| Resumo 8 | "2 existem, 15 metade, 22 não" → contagem nas 5 marcas | BRIEF; V3 M-03 |
| Resumo 9 (novo) | chaves de administrador entre sistemas | V4-02, V4-03, V1 C-01 |
| Como ler | legenda antiga de status → 5 marcas + numeração DD/plano-D/RN | BRIEF |
| Aberturas §1–§5 | + 1 frase em linguagem de negócio no início de cada seção | pedido do coordenador |
| §1 Sicoob→Singu | "Nenhuma escrita" → [DEFEITO]: grava/altera/apaga no Singu (admin/dev) | V1 C-01 |
| §1 DP→Sentinela, Gifts→Sentinela | → [PARCIAL] cópia 06/12 com chave admin, falta agendamento | V4-03; fatia A3 |
| §1 Singu→Sentinela | → [DEFEITO] colunas inexistentes, sem paginação, `:142-146` | V4-03; fatia A3 |
| §1 Fator X→Gifts/Singu | → [DEFEITO] DataHub edita/cria/apaga sem papel; gravação real NÃO VERIFICADO | V4-01 |
| §1 Fuxico→Champions/Supply | plano-D8 aposentar → DD-03 substitui plano-D8/FU-01 | V3 C-04; V5-45 |
| §1 Loggi→Lalamove; Supply→Finance | + decidido pelo dono 25–26/11 (plano-D2, plano-D1); gatilho que paga sozinho | V5-01; V2 |
| §1 Estoki→Finance | + RN-21 saldo só após triagem | V5-04 |
| §1 crédito ida / volta | → [CONSTRUÍDO] exercitado em teste (160) / [CONSTRUÍDO, SEM TESTE] (0 decididas) | V1 D-01; V2-OP-01 |
| §1 pedido.formalizado→Finance | + PRs #1079/#770 OPEN sem conflito; falta coluna `origem` | V1 D-04; V2-OP-16 |
| §1 Champions→Supply | + causa (sem valor, prazo, vendedor); alçada provisória | V2-OP-11; V2-OP-04 |
| §1 Champions→Singu | → [PARCIAL]: `registrar_pedido_erp` pronto, sem chamador | V1 A-01 |
| §1 Champions→Zapp | + envio hoje por `send-multichannel-message` | V1 D-11 |
| §1 Design→Fast | [CONSTRUÍDO] → [PARCIAL] (arte em `art_asset_id`, prioridade fixa) | V2-OP-12 |
| §1 Design→Supply | "pontas divergem" → desligado de propósito 03/12 (PND-10), depende da DD-11 | V2-OP-02, V2-OP-03 |
| §1 Singu→Champions | + casa por e-mail e depois telefone (`…:140-165`) | V1 A-08, D-09; V4-06 |
| §1 Singu→Gifts | + a ponte guarda chave admin do Singu e permite escrita | V4-02; V1 D-07 |
| §1 Singu→todos | + Singu e DP sem outbox nem API de leitura | V4-14 |
| §1 Zapp→Fator X | + banco antigo `rhqfnvvjdwvnulxybmrk` | V3 C-12; V4-01 |
| §1 Zapp→Singu | "encerramento quebrado" → [PARCIAL]; os segredos liberam só as 474 antigas | V1 B-01, B-03, B-04 |
| §1 "Não existe/Nenhuma/Inexistente" (12 linhas) | → "— não existe (nem no plano)" ou [A CONSTRUIR] | BRIEF |
| §1 observações | + atalho de aprovação por link (Gifts/Sicoob) e 3º lugar decidindo vendedor | V1 D-03, C-02, D-05 |
| §1 FTPT (4 linhas novas) | `ftpt.*` Gifts→Design/Fast; `os.aceita`/`os.devolvida`, `receita.aprovada`, `ftpt.ajuste_proposto` [A CONSTRUIR] | regra do dono 06/12 (anexo FICHA-TECNICA) |
| §2.1 Evolution | + 4 automações n8n de alerta | V4-09 |
| §2.1 Bling | Finance [PARCIAL] → [CONSTRUÍDO, SEM TESTE], NF desligada (`NovaNFeForm.tsx:219,477`) | V2-OP-05; fatia A3 |
| §2.1/§2.2 Asaas | "sandbox" → API de produção atrás da chave, nunca configurada [CONSTRUÍDO, SEM TESTE] | V2; fatia A3 |
| §2.1/§2.2 XBZ | [REAL, parado] → [PARCIAL] exercitado (217 pedidos), sincronia parada, vigia abriu alerta | V2; fatia A2 |
| §2.1 Rodonaves; §2.2 Loggi transportadoras | + n8n "Cotação Automatica LOG" cota Jamef/Braspress/Total | V6 C-04 |
| §2.1/§2.2 Lalamove API | "nunca operou" → [CONSTRUÍDO] exercitado (50 pedidos, 8 concluídos) | V2 |
| §2.1 IA | + contagem 126/216, Supply e Visão 7 cada, atalho 105 funções | V4-08 |
| §2.1 n8n | + segurança: webhook do Bitrix aberto 8/8 (4 códigos), senhas, webhooks sem autenticação | V6 C-01, C-02 |
| §2.1 Resend | heurística errada → [CONSTRUÍDO] e Champions [CONSTRUÍDO, SEM TESTE] | correção da troca mecânica |
| §2.2 "Ver seção B / ver B" (Fast, Design) | → "Ver Parte 7 §4 e Parte 8.4" | V3 E-06 |
| §2.2 status sem marca (Estoki/Bling, Fast/Twilio, Hello/Sonax, OmniRoute, Match, Supply Web Push, hermes, People Hub, Sentinela V1, SEFAZ) | → marca ou "— não existe"/NÃO VERIFICADO; SEFAZ: "simulador" → desligada | BRIEF; V2-OP-05 |
| §2.2 Visão Evolution | [A CONSTRUIR] → [CONSTRUÍDO, SEM TESTE] falta credencial | fatia A3 |
| §2.2 Painel Financeiro | + aponta para a ficha curta da Parte 6 §9 | V3 |
| §3 legenda e coluna | sim/parcial/não → 5 marcas; evento 4 [DEFEITO], 10 [CONSTRUÍDO], 11 [CONSTRUÍDO, SEM TESTE] | BRIEF; V1 D-01 |
| §3 eventos 9, 13, 26, 35, 39 | + PRs/`registrar_pedido_erp`; Fast [PARCIAL]; NF desligada; sem "quebrado"; Sentinela copia DP | V1; V2; V4-03 |
| §3 contagem e leitura | recontada; + Singu e DP sem fila | V4-14 |
| §4 contexto | 10 repositórios → 12 sistemas; Hello grava (código) | V3 C-03; `Hello_V3/.../bitrix-api/index.ts:139,149` |
| §4 "script a cada 2 s" | → não aparece na conferência ao vivo (75 alterados em 06/11) | V3 S-05 |
| §4 GIFTS-STORE | + cria cartão na SPA 2272 e apaga os anteriores; modo teste | V6 C-06 |
| §4 status sem marca (Supply, Estoki, DP, Task, Sicoob, Promo Hub, Lux, Finance, Sentinela, Fator X) | "morto/nunca/resquício/abandonado" → marcas neutras | BRIEF |
| §5 abertura | 102 etapas "0 feitas" → [A CONSTRUIR]; frase única WhatsApp; + linha das 4 automações n8n | V4-09; E1 premissa 3 |
| §5 status (Loggi, Fast, Finance régua, Lux, Sales Machine, Task Gifts, Design, Supply, Zapp V3, hermes) | "0 entregas/0 uso/nenhum envio real/0 aparelhos/falso" → neutro; Zapp V3 → ficha | BRIEF; V3 |
| Rodapé | `sistemas/BITRIX24-LINHA-DO-TEMPO.md` → `anexos/…` + validações V1–V6 | V3 E-03 |

## Mudanças — Parte 9 (09-ESTADO-REAL-E-PLANO.md)

| Trecho | Antes → depois (1 linha) | Achado de origem |
|---|---|---|
| Topo (novo) | critério de implantação + 5 marcas | BRIEF |
| 9.1 | "45 etapas… ~120 análises em produção… 2/15/22" → frase única E1; 46 passos; 38 setas; malha em 5 marcas; PRs #1079/#770 | V3 C-01, I-01, I-06; V1 D-01 |
| 9.2 | colunas [REAL]/[PARCIAL]/[PLANEJADO] → 5 marcas por passo (alinhado à Parte 3); P14/P16 saem de "real"; P10 e P44 [DEFEITO] com arquivo:linha; total 0/0/37/7/2; + placar das 12 conexões | BRIEF; V3 M-03; Parte 3 |
| 9.3 coluna nova "Estado hoje" | C1–C12 com marca | BRIEF |
| 9.3 C2 | `:81` → `:140-165` e-mail depois telefone; id do Singu descartado | V4-06 |
| 9.3 C3 | "8 sistemas" → frase única (9 + site + 4 n8n); Zapp só aceita pessoa logada | V4-09; V1 D-11 |
| 9.3 C4–C9 | "dossiê…" → evidência exata | V2-OP-19 |
| 9.3 C5 | + Design→Supply desligado, arte em `art_asset_id`, regra de quantidades do dono | V2-OP-02, V2-OP-12; regra 06/12 |
| 9.3 C6 | + Supply paga sozinho pelo gatilho, contra o plano-D1 | V2; V5-01 |
| 9.3 C8 | + RN-21 | V5-04 |
| 9.3 C9 | + NF desligada `NovaNFeForm.tsx:219,477` | V2-OP-05 |
| 9.3 C10 | + modelo pronto `webhook_outbox` | V1 D-14 |
| 9.3 C11 | "`registrar_pedido_erp` quebrado" → pronto, sem chamador [PARCIAL] | V1 A-01, A-05 |
| 9.3 C12 | "nenhum guarda dp_colaborador_id" → Sentinela copia o DP desde 06/12; DP sem fila | V4-03, V4-14 |
| 9.4 espinha | + Singu e DP sem fila/API antes da espinha | V4-14 |
| 9.4 Onda 0 (nova) | arquivar só `clients`; **não retirar `customers`**; tirar edição do DataHub | V4-04, V4-01 |
| 9.4 Onda 0.5 (nova) | Credenciais: nenhuma chave de admin entre sistemas; casamento por CNPJ/filial | V4-18 |
| 9.4 Onda 1 | + motivo de perda já existe (tornar obrigatório), aprovação por link reaproveitada, 1 regra de vendedor, saída de eventos do Singu, segredos liberam só as 474 | V1 D-02, D-03, D-05, B-03 |
| 9.4 Onda 2 | + alçada provisória "TI 02" (294 pendentes, 07/12), Champions manda valor/prazo, quantidades pela regra do dono, PND-10 × DD-11 | V2-OP-04, V2-OP-11; regra 06/12 |
| 9.4 Onda 3 | + RN-21 e FTPT [A CONSTRUIR] | V5-04; regra 06/12 (FTPT) |
| 9.4 Onda 4 | + PRs #1079/#770, Asaas, regras do Painel VPS (plano-D23/D30/D31) | V5-08; V2 |
| 9.4 Onda 5 | + atalho IA 105 funções; view de compatibilidade antes de renomear | V4-08, V4-18 |
| 9.5 | Singu "`clients` e `customers`" → só `clients`; + Loggi lalamove-api, Fast `/logistics`, Finance simulador a remover, Supply TI 02/gatilho, Lalamove [DEFEITO] `zapp.ts:9-11`, Fator X banco antigo, Sentinela chaves, Sicoob linha própria, Estoki 22 funções, linha das fichas curtas | V2-OP-15; V4; V1 C-01; fatia A2 |
| 9.6 Segurança | + V6 C-01 (8/8, 4 códigos, senhas transportadoras/XBZ, só nomes de fluxo), V6 C-02, Gifts chave admin Singu, Sicoob grava Singu, Sentinela chaves, DataHub, segredos do Acervo (só caminhos), V6 A-16 | V6; V4-01/02/03; V1 C-01; V5 |
| 9.6 Operação | + alçada provisória, XBZ com vigia aberto, Lalamove→Zapp [DEFEITO], cópia Singu [DEFEITO]; 474 itens reescrito; DD-14/DD-23 | V2-OP-04; V2; fatia A2; V4-03 |
| 9.6 Governança (novo) | clones espelho Champions/Finance com arquivos não versionados e `_worktrees/`; Fast com HEAD destacado — só registro | `git status` só leitura 06/12 16:59 |

## Mudanças — Parte 6 (A-CATALOGO-DE-SISTEMAS.md)

Troca mecânica feita pelo E4 antes das fatias:
- [REAL]→[CONSTRUÍDO] 214 / [CONSTRUÍDO, SEM TESTE] 56;
- [PLANEJADO]→[A CONSTRUIR] 68;
- [QUEBRADA]→[DEFEITO] 11;
- Dnn→plano-Dnn 50;
- "[D13…]"→"plano de desligamento do Bitrix".

As fichas foram editadas em três fatias por ajudantes. O E4 acrescentou à mão:
- FTPT nas fichas Gifts, Design e Fast;
- a frase "`sales_deals`, nunca usada" → "ainda vazia: banco em implantação".

Os registros das fatias seguem na íntegra.


---

### Registro de mudanças — fatia A1 (Parte 6: Como ler, Mapa rápido, Conflitos, Champions, Gifts, Singu, Lux)

Data: 06/12/2026. Arquivo editado: `~/projetos/_tmp/claude/e4/A1.md`. Conferências só leitura: `gh pr view` (Champions #1079, #889, #878; Finance #770; Lux #450; Singu #393, #397, #453, #378) e leitura de código em `~/projetos/Promo_Gifts_V4` e `~/projetos/Promo_Champions_V2.1`.

#### Mudanças

| Ficha/trecho | Antes → depois (1 linha) | Achado de origem |
|---|---|---|
| Topo (cabeçalho) | "Fonte única: os dossiês… Nada foi medido de novo" → um só aviso de fonte e data (v1.1), citando dossiês + validação V1–V6 | V3 G-06 |
| Como ler | Legenda antiga de 4 marcas → 5 marcas do critério do dono + frase "Tabela vazia, '0 registros'… prova de exercício" + aviso do \* no Mapa | BRIEF-FATIA; V3 C-07 |
| Como ler | `sistemas/ORGANOGRAMA.md` → `anexos/ORGANOGRAMA.md` | V3 E-03 |
| Mapa rápido | Coluna "Situação real hoje" reescrita sistema a sistema sem tratar uso zero como falha (ex.: Zapp "Em produção; quebrados" → "em implantação; 626 respostas no celular, nenhuma pela tela; transferir funciona") | BRIEF-FATIA; V1 B-03, B-09; V2-OP-01, OP-03, OP-05, OP-11; V1 A-09; V4-03 |
| Mapa rápido | \* em 16 sistemas com papel do dossiê + nota "papel tirado do dossiê; o dono ainda não confirmou" | V3 C-07 |
| Mapa rápido | +5 linhas: Singu V1, promo-site-porto, Zapp Web V3, Evolution API Stack, Painel Financeiro da VPS (âncoras para a seção 9 da A3) | V3 L-01, L-02 |
| Mapa rápido | Sales Machine "Ligações com Lux quebradas" → "[DEFEITO]: contrato diferente nos dois lados; porte não começou" | V1 A-15; V1 §3 (Lux ↔ Sales Machine) |
| Conflitos 1 e 2 | Fuxico e transportadoras → "resolvido pela DD-03", com a frase "DD-03 (06/12) substitui plano-D34… e plano-D8/FU-01…; o Loggi guarda só os dados de API" | V3 C-04; V5-45 |
| Conflitos 4 | + choque: Design já segue "O.S. só para o Fast" (PND-10, 03/12) × recomendação da DD-11 | V2-OP-03 |
| Conflitos 5 | + causa real: Champions não manda valor nem prazo; e-mails não batem; nada novo desde 26/11 (mantido plano-D12) | V2-OP-11 |
| Conflitos 10 (novo) | Saldo do fabricado: dono decidiu RN-21 (saldo só após triagem aprovar; RN-34 retém com ocorrência); Estoki e P24 seguem RN-21 | V2-OP-08 × V5-04 |
| Conflitos 11 (novo) | Modo fiscal: plano-D16 × RN-18 → "CONFLITO NAS DECISÕES DO DONO — vai para a Parte 10" (sem escolher) | V5-14 |
| Conflitos 12 (novo) | Três lugares decidem o vendedor (Singu, Zapp, Champions `/lead-routing`); sugestão: Singu manda | V1 D-05 |
| Conflitos 13 (novo) | Singu continua ganhando telas de venda (PR #453 02/12, PR #378 26/11); sugestão congelar | V1 A-07 |
| Champions — módulos | + linha "Motivo de perda" [PARCIAL], falta obrigatório (PR #889; `gh` mostra merge em 04/12, não 02/12) | V1 D-02 |
| Champions — módulos | + linha "Roteamento automático de leads" [CONSTRUÍDO, SEM TESTE] (PR #878, 0 regras) | V1 D-05 |
| Champions — módulos | Pedidos: + conversão copia só nome/quantidade/preço, gravação se perde (`20261208450000_…sql:118-139`) | V1 D-10 |
| Champions — módulos | Crédito "[CONSTRUÍDO, SEM TESTE] em código" → ida [CONSTRUÍDO] (160 análises de teste, 66 E2E, nenhuma decidida) / volta [CONSTRUÍDO, SEM TESTE] | V1 D-01; V2-OP-01 |
| Champions — módulos | Compras: + ida exercitada (284 itens) sem valor nem prazo | V2-OP-11 |
| Champions — módulos | Cadências "[PARCIAL] 0 cadências" → [CONSTRUÍDO, SEM TESTE], motor próprio listado; 0 cadências como contexto (auditoria 29/11); porte do Sales Machine não começou | V1 D-13, A-15 |
| Champions — módulos | IA: + 7 diretas / 47 com módulo comum; voz [CONSTRUÍDO, SEM TESTE] | V4-08 |
| Champions — E/S | Fluxo A: "visível só ao admin" → "só aparece numa tela de admin (o banco deixa o vendedor ler)"; [DEFEITO] com `index.ts:16`, banco antigo × atual, só cabeçalho | V1 D-08; C1 do manual |
| Champions — E/S | Fluxo C: "[PARCIAL] nunca recebeu" → "[PARCIAL] porta pronta; falta quem envie" | BRIEF (uso zero) |
| Champions — E/S | Status → Gifts: mantido [PARCIAL] + recusa `sent→approved` (`fn_apply_crm_callback`:25-31) | V1 §3; Parte 7 |
| Champions — E/S | Crédito ida [CONSTRUÍDO] (exercitado em teste) / volta [CONSTRUÍDO, SEM TESTE] (`credito-analise/index.ts:32-33`) | V1 D-01; V2-OP-01 |
| Champions — E/S | Cliente: WhatsApp via `send-multichannel-message` com credencial do vendedor (Twilio/Meta/Evolution/Z-API), sem Zapp; e-mail Resend com PDF assinado 30 dias; WhatsApp [CONSTRUÍDO, SEM TESTE] | V1 D-11 |
| Champions — E/S | + linha Sai → Singu `registrar_pedido_erp`: [PARCIAL] (porta [CONSTRUÍDO, SEM TESTE]; Champions não chama) | V1 A-01 |
| Champions — E/S | + linha Sai → Finance venda aprovada → contas a receber: [A CONSTRUIR] na main; PRs #1079 e #770 OPEN (conferido 06/12); depende de migration no Finance | V1 D-04; V2-OP-16 |
| Champions — Situação | "Sem operação real" → "Em implantação, exercitado com dados de teste"; + bullet do crédito; WhatsApp reescrito sem tratar 0 como falha | BRIEF; V1 D-01 |
| Champions — Divergências | + casamento por e-mail → telefone, id do Singu descartado (`…dedupe_unique_constraints.sql:140-165`) | V1 D-09; V4-06 |
| Champions — Divergências | WhatsApp "direto pela Evolution `wpp2`" → "pelo provedor do vendedor, `send-multichannel-message:128,151`" | V1 D-11; V4-09 |
| Champions — Divergências | + pontos de partida da aprovação por link (Gifts `quote_approval_tokens`; Sicoob `quote-approval` com assinatura); + gravação se perde; + 3º lugar que decide o vendedor; + dois motores de cadência | V1 D-03, C-02, D-10, D-05, A-15 |
| Champions — Lacunas | 2: + `webhook_outbox` como modelo; 5: porta já pronta; 6: partir de Gifts/Sicoob; + 8 (valor/prazo ao Supply, gravação no item) e 9 (motivo de perda obrigatório) | V1 D-14, A-01, D-03, C-02; V2-OP-11; V1 D-10, D-02 |
| Gifts — Quem usa | "supervisor e coordenador (aprovam desconto)" → só supervisor/manager/admin; 'coordenador' não pode (`can_approve_discount`) | V1 D-06 |
| Gifts — módulos | Gravação: 17 técnicas na tabela do cálculo; `personalization_techniques` ~10; números do retrato de 06/12 (branch `contexto`) | V1 D-12 |
| Gifts — módulos | Orçamento "[CONSTRUÍDO, SEM TESTE] (quase sem uso)" → [CONSTRUÍDO] (exercitado: ~4 orçamentos, 10 itens, 5 pedidos) | BRIEF (heurística errou) |
| Gifts — módulos | + linha "Aprovação do cliente por link" [PARCIAL]: sem página pública; anônimo revogado em 02/12 | V1 D-03 |
| Gifts — módulos | Desconto [CONSTRUÍDO] → [CONSTRUÍDO, SEM TESTE] (0 pedidos de aprovação no retrato) + regra de papéis | V1 D-06 |
| Gifts — módulos | BI e IA: + 7 diretas / 17 com módulo comum | V4-08 |
| Gifts — E/S | `quote.sent` [DEFEITO]: banco antigo `rapjswienfhkobhlamxb` × atual `usyxfpqlsspldubptrdl`, só cabeçalho, caminho completo `…/index.ts:16` | C1 do manual; V1 §3 |
| Gifts — E/S | Callback do Champions: "provável recusa" → recusa no código (`fn_apply_crm_callback`:25-31); mantido [PARCIAL] (Parte 7) | V1 §3 |
| Gifts — E/S | Singu: + risco da chave de administrador do Singu (`EXTERNAL_CRM_SERVICE_ROLE_KEY`, index.ts:40,109,936), escrita em 9 tabelas, nenhuma tela usa; valor não copiado | V1 D-07; V4-02 |
| Gifts — Situação/Divergências | "Orçamento quase sem uso" → "exercitado em pequena escala"; volta "provavelmente recusada… NÃO VERIFICADO" → "recusada pelo código"; + divergência da chave de administrador | BRIEF; V1 §3; V4-02 |
| Gifts — Lacunas | + 8 (ponte só leitura, trocar chave) e 9 (página pública de aprovação) | V4-02; V1 D-03 |
| Singu — Papel | + DD-03: Singu dono das transportadoras; Loggi guarda só dados de API | V3 C-04; V5-45 |
| Singu — Quem usa | "26 usuários… um único admin" → 18 logins, 23 perfis, 12 vendedores com carteira, 2 admins | V1 A-10 |
| Singu — módulos | Cadastro: + sem trava de CNPJ (221 CNPJs em 445 cadastros); SI-07 antes do Lux | V1 A-06 |
| Singu — módulos | Fornecedores/transportadoras: já marca (754/114); falta ficha própria; `/parceiros` só admin; homologação vazia sem tela | V1 A-04; V4-05 |
| Singu — módulos | Carteira: "não há compras registradas" → "falta a entrada das compras, que vem do Champions" | BRIEF (uso zero) |
| Singu — módulos | Rodízio: ligado em modo real, toda segunda 03:00, 10 execuções com 0 elegíveis; motor armado | V1 A-05 |
| Singu — módulos | CRM de vendas: + telas novas (PR #453, #378) | V1 A-07 |
| Singu — módulos | Admin: "com brechas" → brechas corrigidas em 30/11 e 01/12 (PRs #393, #397); publicação NÃO VERIFICADA | V1 A-02 |
| Singu — E/S | Zapp: "parada: 474 itens nunca tentados" → 474 antigas + faltam 2 segredos + item novo só com encerramento na tela | V1 B-01 |
| Singu — E/S | `registrar_pedido_erp` "[A CONSTRUIR] sem chamador" → [PARCIAL] (porta [CONSTRUÍDO, SEM TESTE]; falta o Champions chamar) | V1 A-01 |
| Singu — E/S | Receita "parado desde 28/02" → "lote concluído; última carga em 28/02" | BRIEF (uso zero) |
| Singu — E/S | Finance `external-data`: porta genérica do Singu + MCP de CRM; função homônima no Finance; qual é usada NÃO VERIFICADO | V1 A-08 |
| Singu — E/S | + linha Sentinela [DEFEITO]: cópia pede colunas inexistentes e não pagina (`sync-fonte-externa/index.ts:34-41,143-145`) | V4-03 |
| Singu — E/S | + linha Gifts/Sicoob gravam no Singu com chave de administrador [CONSTRUÍDO, SEM TESTE], risco | V1 D-07, C-01; V4-02 |
| Singu — Situação | 57.475 → 56.979 ativas + 496 excluídas; "Zero compras" → compras ainda não chegam (2 com compra, 542 "ativado"); + `customers` é papel cliente e fica, `clients` arquivável; + faturamento incompleto (47% IE, 87% CNPJ); + prazo de 15 dias não programado (há 7 dias); + IA 33 | V1 A-09, A-05, A-12; V4-04; V1 A-11, A-14; V4-08 |
| Singu — Divergências | + telas de venda novas (sugestão congelar); + escrita direta de Gifts/Sicoob e cópia do Sentinela; "Não há API única nem eventos" → sem API de leitura publicada nem outbox; `external-data` + MCP podem virar SI-01 | V1 A-07, D-07, C-01; V4-02, V4-03, V4-14; V1 A-08 |
| Singu — Lacunas | 1, 4, 5, 6 complementados; + 8 (ficha de fornecedor/transportadora, DD-03) e 9 (fechar escrita direta) | V1 A-01, A-06, A-08, B-01, A-04; V4-02 |
| Lux — Fronteiras | "transportadora → Loggi" → "transportadora → Singu (DD-03, substitui plano-D34); Loggi só usa" | V3 C-04 |
| Lux — módulos | Agente IA e Campanhas "[PARCIAL] (0 …)" → [CONSTRUÍDO, SEM TESTE]; Empresas "exercitado: 5"; Enriquecimento: worker roda, não enriqueceu (causa NÃO VERIFICADA); IA 5 funções | BRIEF; V4-08 |
| Lux — módulos | API/webhooks/HubSpot separados: webhooks [CONSTRUÍDO] (63 entregas), chaves [CONSTRUÍDO, SEM TESTE], HubSpot [PARCIAL] | BRIEF |
| Lux — módulos | + linha "Outros": MCP, `scim`, `email-verify`, `conversation-intel`, `technographics-detect` — uso NÃO VERIFICADO | V1 A-16 |
| Lux — E/S | `oracle-push-bitrix` [PARCIAL] → [CONSTRUÍDO, SEM TESTE]; webhooks genéricos → [CONSTRUÍDO] (63 entregas); "nenhum sistema envia" → "— (não existe nem no plano)" | BRIEF |
| Lux — Situação | Números com fonte `Promo_Lux_V2/docs/estado` 04/12, banco não consultado; raspagem/CNPJá reescritos sem tratar zero como falha; falha `admin-list-companies` corrigida (PR #450, 05/12), publicação NÃO VERIFICADA; 63 → 65 funções | V1 A-18, A-03, A-13 |
| Lux — Divergências/Lacunas | Envio ao Singu não existe, saída é o Bitrix (fonte A-17); lacuna 6 → "conferir publicação" da PR #450 | V1 A-17, A-03 |
| Conversões manuais de variantes | Nenhuma variante `[REAL…]`/`[PARCIAL…]`/`[PLANEJADO]`/`[QUEBRAD…]` restava; correções manuais de marcas erradas pela heurística: Champions BI/Pós-venda/Crédito/Cadências/IA, Gifts Orçamento/Desconto, Lux 5 linhas (listadas acima) | BRIEF |

#### Não aplicados

| Achado | Motivo |
|---|---|
| V1 D-01 (frases "a única integração completa") | Estão nas Partes 1.2, 1.4, 9.1, 9.2 e no P16 (Parte 3); nesta fatia só ajustei os status das setas. |
| V1 D-02, D-06, D-10, D-11 (texto dos passos P07, P11, P13, P14) | Pertencem à Parte 3 (jornada) e à Parte 5.2; aqui só nas fichas. |
| V1 D-04 / V2-OP-16 (P19) | Texto do P19 é da Parte 3; aqui só a linha de saída do Champions. |
| V1 D-07 / V4-02 / C-01 (Parte 2.3 "exceção grave") | Pertence à Parte 2; aqui só nas fichas Gifts e Singu. |
| V1 A-04 / V4-05 (Parte 2.3 Fornecedores/Transportadoras) e V4-04 (Onda 0) | Partes 2.3 e 2.6; aqui só na ficha do Singu. |
| V1 A-05, A-06, A-14 (colunas HOJE de P01/P02) | Parte 3; aplicado na ficha do Singu. |
| V1 A-17 (Parte 5.2 LDR) | Parte 5. |
| V1 B-01..B-12 (Zapp, Fuxico) | Fichas na fatia A2; só usei B-01/B-03/B-09 no Mapa rápido e na linha Zapp → Singu da ficha do Singu. |
| V1 C-01..C-06 (sites) | Fichas na fatia A3; só citei C-01/C-02 como evidência nas fichas Champions/Singu. |
| V2-OP-08 / V5-04 (texto de P24 e da ficha do Estoki) | P24 é da Parte 3; ficha do Estoki é da fatia A2. Aqui só o item 10 dos Conflitos. |
| V5-14 (pendência na 10.2 e linha de venda à ordem na 3.9) | Partes 10 e 3; aqui só o item 11 dos Conflitos, sem escolher. |
| V3 C-04 (a) e (c) e V5-45 (texto na 10.1 / DD-25) | Parte 10. |
| V3 C-07 (cabeçalho "Papel (ALVO)" na tabela 1.3) | Parte 1. |
| V3 G-06 (repetições na Parte 7) | Parte 7 é do E4; aqui ficou um só aviso no topo da Parte 6. |
| V3 L-01 / L-02 (fichas curtas) | Fatia A3 (seção 9); aqui só as 5 linhas do Mapa rápido com as âncoras pedidas. |
| V4-09 (4 automações n8n que mandam WhatsApp) | Parte 2.3; na ficha do Champions só a evidência `send-multichannel-message:128,151`. |
| V4-14 (padrão único, Parte 2.4) | Parte 2; aqui só "Singu não tem outbox nem API publicada". |
| V2-OP-03 (texto na DD-11) | Parte 10; aqui só o item 4 dos Conflitos. |

---

### Registro de mudanças — fatia A2 (Zapp, Hello, Fuxico, Design, Supply, Fast, Estoki, Loggi, Lalamove)

Conferências feitas só em leitura em 06/12/2026: repositórios em `~/projetos/<Repo>` (`origin/main`) e banco do Supply (`lmypcdfsrgfftzhxawao`, MCP PROMO_SUPPLY, só SELECT).

#### Mudanças

| Ficha/trecho | Antes → depois (1 linha) | Achado de origem |
|---|---|---|
| Zapp / módulo Chat | "transferir e encerrar [PARCIAL — quebrado em produção]: 0 encerramentos" → "[CONSTRUÍDO]: 5 transferências em 30 dias (última 04/12), 17 encerramentos na vida toda" | V1 B-03 |
| Zapp / módulo Filas | "[PARCIAL] rebalanceamento falhava 100% (PR #3476 aguardando DDL)" → "[CONSTRUÍDO] corrigido pela PR #3554 (main desde 05/12), fechamento automático pela PR #3570; #3458/#3476 fechadas sem merge" | V1 B-02 |
| Zapp / Teams, E-mail, Talk X, Multiplix | "uso NÃO VERIFICADO" / "0 disparos reais" → contexto de implantação: Teams 4 mensagens; e-mail 3.427, último 08/10; Talk X 10 campanhas, nenhuma disparada; Multiplix "ainda sem disparo" | V1 B-08 |
| Zapp / Contatos e CRM 360 | "[CONSTRUÍDO] 4.346 contatos" → "[CONSTRUÍDO]; banco em implantação" (forma neutra, sem contagem) | V1 B-05, V4-10 |
| Zapp / Catálogo | + "`products` do Zapp não tem escrita no código (só leitura em `useRecommendedProducts.ts:75`): tabela sem cadastro" | V4-10 |
| Zapp / IA | + "8 funções com IA, todas diretas, sem o Fator X" | V4-08 |
| Zapp / Entra WhatsApp | "10.089 mensagens em 7 dias" → "exercitado: 9.187 em 7 dias (06/12); medição de 02/12 = 10.089" | V1 B-09 |
| Zapp / Sai Singu (fila) | "[DEFEITO] 474 itens parados há ~70 dias; faltam 2 segredos" → "[PARCIAL]: construído nas duas pontas; 474 antigas (26/09–05/10) sem envio por falta de 2 segredos (dono, DD-23); item novo só nasce quando o atendente encerra na tela" | V1 B-01 |
| Zapp / nova linha Sai Fator X | + "[DEFEITO] — o Fator X lê o banco legado `rhqfnvvjdwvnulxybmrk` em vez do banco do Zapp" (`Fator_X_V2/supabase/functions/datahub-query/index.ts:1232`; `src/services/datahubService.ts:184`) | V3 C-12 |
| Zapp / Entra outros sistemas (gateway) | + caminho do plano de 102 etapas, `public-api/index.ts:7` e "só aceita envio de pessoa logada" | V1 B-12 |
| Zapp / Situação 1º item | "0 logins e 0 atendentes online" → "Em implantação: equipe responde pelo celular; 02/12: 10.089/3; 06/12: 9.187 recebidas, 626 no celular, 0 pela tela; último login 21/11 (V1 B-09, consulta de 06/12)" | V1 B-09, V3 S-04 |
| Zapp / Situação 2º e 3º itens | "Transferir e encerrar quebrados" → "Transferir funciona…; abertas porque a equipe responde pelo celular"; "Nenhum atendimento chega ao Singu" → "o que destrava de verdade: segredos + equipe atendendo e encerrando no Zapp" | V1 B-01, B-03 |
| Zapp / Situação (V3) | + "repositório Zapp Web V3 = próxima versão; ficha curta em `#zapp-web-v3`; relação com o V2 pendente do dono" | pedido do E4 (V3 L-01, L-08) |
| Zapp / Divergências | `public-api` 410 + "só aceita pessoa logada (`config.toml:49-50`)"; lista de envios diretos → 8 sistemas + reserva do Lalamove + 4 fluxos n8n wpp2; 4.346 contatos → vínculo `crm_contact_links` construído e vazio, modelo; `sales_deals` nunca usada → esconder; `client_wallet_rules` só estrutura; Teams "uso não comprovado" → "4 mensagens" | V1 B-04..B-08, B-12; V4-09; V4-10 |
| Zapp / Top lacunas 1–5 | lacuna 2 "PRs #3458/#3476 aguardam DDL" → "esconder `sales_deals` e ler carteira do Singu"; lacuna 3 → segredos (DD-23) + encerrar no Zapp; lacuna 4 → 8 sistemas + 4 fluxos n8n; lacuna 5 → "atender e encerrar pela tela" | V1 B-01, B-02, B-06, B-07; V4-09 |
| Hello / Papel e fronteira | + "Voz é do Hello (DD-18; plano-D8 decidido em 26/11)"; + "não há envio de WhatsApp no código do Hello" | V4-13, V5-01, V4-09 |
| Hello / IA da conversa | + "22 funções com IA, todas diretas, sem o Fator X" | V4-08 |
| Hello / Contatos | + "o Hello só lê contatos do Bitrix (`src/components/contacts/useBitrixSync.ts`), não grava contato lá" | V3 C-03 |
| Hello / Situação | "O uso real está NÃO VERIFICADO" → "Quanto já foi exercitado está NÃO VERIFICADO" | critério 06/12 |
| Hello / Divergências | Inbox: + "(DD-18: Zapp = texto)" | V4-13 |
| Fuxico / Papel | "plano-D8/FU-01 manda aposentar, conflita com 06/12" → "DD-03 substitui plano-D8/FU-01: o Fuxico fica; DD-15 recomenda o Fuxico como dono do rastreio" | V3 C-04, V5-45 |
| Fuxico / Fronteiras | + `gmail.readonly` (`gmail-auth/index.ts:25`) e "nenhuma tela de envio envia"; captura de lead: plano-D8 → Zapp, DD-03 põe o Gmail no Fuxico | V1 B-10, V5-45 |
| Fuxico / módulo Sequências… A/B | "[PARCIAL] não enviam, mas registram enviado" → "[DEFEITO]: sequências gravam 'enviado' (`process-sequences/index.ts:217-223`), A/B soma envios (`ab-test-dispatch/index.ts:115-118`), massa/lote/mala direta ficam 'na fila' (`send-mass-email/index.ts:58`); esconder telas" | V1 B-10 |
| Fuxico / Sai Champions/Supply/Singu | "Inexistente" → "[A CONSTRUIR] (DD-03); hoje só Bitrix24 e Slack" | V1 B-11, V3 C-04 |
| Fuxico / Situação, Divergências, Lacunas 1–3 | uso "NÃO VERIFICADO" neutro; + "nada chega ao Champions/Supply/Singu"; FU-01 "substituído pela DD-03"; lacuna 1 "o dono decidir" → "seguir a DD-03"; lacuna 3 → "esconder até existir envio" | V1 B-10, B-11; V3 C-04 |
| Design / Papel | "material fabricado: O.S. fecha antes" → personalizado: O.S. antes; liso: ficha técnica antes, O.S. de gravação pode fechar junto | V2-OP-09 |
| Design / novo módulo "Quantidades da O.S." | + "[PARCIAL]: `quantity` + `qtd_compra`/`qtd_liberada` em texto livre; falta qtd liberada vir do Estoki, separar liso × fabricado, +2% no fabricado; envio ao Fast leva só `quantity` (`fast_gravacoes.ts:44`)" + lacuna 7 | regra do dono 06/12 (BRIEF-V1.1 fim) |
| Design / Sai Fast | "[CONSTRUÍDO]" → "[PARCIAL]: envio construído e exercitado (24/11); falta arte (já ligada por `art_asset_id`), cores e nº do pedido; prioridade fixa 'high' (`adapters/fast_gravacoes.ts:61`)" | V2-OP-12 |
| Design / Sai Supply | "[PARCIAL] desligado (adapter existe, nenhum gatilho)" → "[PARCIAL]: receptor e adaptador existem; gatilho desligado em 03/12 (PND-10), pendentes viraram `skipped` (`20261203160000_…sql:14-50`)" | V2-OP-02 |
| Design / Situação | "Uso baixo: 20 O.S. … `mockup_drafts` vazia" → "Em implantação. Exercitado: 20 O.S., 1 evento ao Champions, 4 na fila do Fast"; IA "parada" → "5 funções, todas pelo módulo comum, esperam a `OPENROUTER_API_KEY`" | critério 06/12; V4-08 |
| Design / Divergências | conflito Supply × Design → explica PND-10 × DD-11 e o que religar se o dono aprovar; + arte gravada dentro do banco (`service_orders.art_file_data_url`) | V2-OP-03, V4-11 |
| Design / Lacunas 4–5 | 4 → "dono decidir DD-11 (choca com PND-10)"; 5 → "mandar arte (já ligada), cores, nº do pedido, prioridade real" | V2-OP-03, V2-OP-12 |
| Supply / Papel e fronteira | + "O.S. do Design hoje desligada"; plano-D1 "decidido pelo dono em 25/11: Finance paga, Supply só pede" | V2-OP-02, V5-01 |
| Supply / Entrada da necessidade | "284 presas em triagem" → "receptor exercitado; 284 do Champions (24–26/11) na triagem porque o Champions não manda valor nem prazo (Supply aceita, `mapping.ts:16-23`); Design desligado desde 03/12" | V2-OP-11, V2-OP-02 |
| Supply / novo módulo "Quantidade vendida × a comprar" | + "[A CONSTRUIR]: uma quantidade só por item (`mapping.ts:31,139-154`); sem +2%/+3%, sem categoria vidro/porcelana; `tipo_produto` chama fabricado de 'liso' (`20260517123005_…sql:3,26`)" + lacuna 8 | regra do dono 06/12 (BRIEF-V1.1 fim) |
| Supply / Solicitações e alçada | "`approval_rules` = 0" → "1 regra provisória desde 06/12 03:16 UTC: qualquer valor, conta 'TI 02', 24 h, sem escalonamento; 294 pendentes (284 Champions); vencem 07/12 ~03:16 UTC; falta alçada real (`20261205140000_backfill_alcada_aprovacao.sql`)" — reconferido no banco em 06/12: 1 regra, 294 pendentes | V2-OP-04 |
| Supply / Cotação | "última em 06/08" → "exercitado: 61 cotações, a última em 06/08" | V2 conferido |
| Supply / Pagamentos | "[PARCIAL, contra plano-D1]" → "[CONSTRUÍDO], a desligar: gatilho `trg_auto_create_pagamento_on_delivery` paga sozinho na entrega, contra plano-D1 (decidida 25/11); 3 pagamentos" | V2 conferido, V5-01 |
| Supply / Recebimento e estoque | "[PARCIAL, contra papel do Estoki]" → "[PARCIAL] — duplica o papel do Estoki (`estoque` 24 linhas)" | conversão de variante; V2 conferido |
| Supply / XBZ (módulo e linha Ida e volta) | "XBZ [REAL, parado (desde 04/12)]" → "[PARCIAL]: espelho exercitado (217 pedidos 05/10–04/12, 198 pagos, copiados do portal); cópia parou 04/12 12:57 (Brasília); agendamento 'com sucesso'; o vigia abriu alerta interno 04/12 15:15 (Brasília), aberto em 06/12; se chega a alguém: NÃO VERIFICADO" | V2-OP-14 (corrigido com consulta `system_alerts` de 06/12) |
| Supply / Entra Champions | "sem valor/data/solicitante; `index.ts:157`" → "exercitado: 285 pedidos 24–26/11, nada desde 26/11; sem valor nem prazo; e-mail do vendedor não casa"; citação trocada por `mapping.ts:16-23` + Champions `20261128130000_…sql:196-206` | V2-OP-11 |
| Supply / Entra Design | "[PARCIAL] — NÃO VERIFICADO se ligado" → "[PARCIAL]: receptor existe; Design desligou o envio em 03/12 (PND-10)" | V2-OP-02 |
| Supply / Situação | números "~300/~60/~30" → "exercitado: 296/61/34/3/10 fornecedores"; "Compras opera por WhatsApp…" como implantação; XBZ com alerta do vigia; `integration_outbox` = 0 | V2 conferido, V2-OP-14 |
| Supply / Divergências | pagamento sozinho via gatilho, contra plano-D1 decidida; + "não segue RN-21 (saldo só após triagem) nem RN-34 (retido com ocorrência)"; + "IA: 7 funções via `_shared/ai_gateway.ts` (OpenRouter)" | V5-01, V5-04, V4-08 |
| Supply / Lacunas 1, 6, 7, 8 | 1: "correção é no Champions"; 6: trocar regra provisória 'TI 02' pela alçada real; 7: religar XBZ + alerta chegar a uma pessoa, fornecedor do Singu (DD-03); 8 (nova): vendidas × a comprar +2%/+3% e solicitação de alteração de valor | V2-OP-11, V2-OP-04, V2-OP-14, V5-12, regra do dono 06/12 |
| Fast / módulos Embalagem, Remessas, Manutenção, Rastreabilidade | "[PARCIAL] — 0 tarefas/0 remessas/0 registros/vazio" → "[CONSTRUÍDO, SEM TESTE] — nenhum registro ainda"; Remessas: + "fora do papel: deixar ao Estoki/Loggi" | critério 06/12; V2-OP-15 |
| Fast / Máquinas e Indicadores | "NÃO VERIFICADO (uso)" → "[CONSTRUÍDO] 10 máquinas recebem ordens" / "[CONSTRUÍDO, SEM TESTE]; exercício NÃO VERIFICADO" | conversão de variante |
| Fast / Fichas técnicas e IA | + "2 funções com IA direta" | V4-08 |
| Fast / Peça piloto | + "não existe no código do Fast; hoje passa pelo fluxo n8n 'Aprovação Peça Piloto Grupo Bitrix'; RN-12: só quando o cliente pede" (também na lacuna 3) | V2 conferido, V6 C-05, RN-12 |
| Fast / Entra Design (os.closed) | "[CONSTRUÍDO]" → "[PARCIAL]: recebe (exercitado 24/11); sem arte, cores, nº do pedido; prioridade fixa 'high'" | V2-OP-12 |
| Fast / Situação e Divergências | "Só a fila tem uso… 0 linhas" → "Exercitado: ~650 ordens; demais ainda sem registros"; arte já ligada no Design; `/logistics` (`shipments`) → Estoki/Loggi; técnica editada só pelo coordenador (`TechniqueManagement.tsx:55-58`) | V2-OP-12, V2-OP-15, V4-17 |
| Fast / Lacuna 4 | "reposição acima de 2%" → "+2% na maioria, +3% vidros e porcelanas (regra do dono, 06/12/2026)" | regra do dono 06/12 (BRIEF-V1.1 fim) |
| Estoki / Departamento dono | "Estoque e Triagem" → "Estoque e Triagem; Expedição – Entrada; Expedição – Saída (SP)" | V3 C-10 |
| Estoki / Reserva, amostras, requisição | "Reserva [PARCIAL]; inexistentes" → "[A CONSTRUIR]: `stock_reservations` não existe no banco; reserva = status da posição" | V2 conferido; conversão de variante |
| Estoki / Saída para gravação | "(só enum sem uso)" → "(só existe o valor na lista de status)" | critério 06/12 |
| Estoki / Sai `triagem.ok` | "libera gravação e 2ª parcela" → "libera gravação e saldo do fornecedor (RN-21: só após triagem aprovada; RN-34: retido com ocorrência); hoje aprovar a triagem não move nada (`eventos_triagem` só gatilhos de XP)" | V2-OP-08, V5-04, V2 conferido |
| Estoki / Situação | "poucas linhas; teste e real nunca separados; uso NÃO VERIFICADO" → "Em implantação. Exercitado: lotes 37, eventos 11, orders 5, romaneios 25" | critério 06/12 |
| Estoki / Divergências | frete: "22 rotinas (das 23, `lot-tracking` é rastreio de lote)"; + "IA: 7 funções diretas" | V2 conferido, V4-08 |
| Estoki / Lacunas 3 e 6 | 3: + reprovação abre ocorrência, retém pagamento, Coordenador de Compras decide (RN-34); 6: + RN-33/RN-35, entrada só conta volumes | V5-10, V5-30 |
| Loggi / Fronteiras | plano-D2 "decidido pelo dono 25–26/11"; transportadoras: "DD-03 substitui o plano-D34; Loggi guarda só dados de API ligados ao Singu" | V5-01, V3 C-04 |
| Loggi / Cotação de frete + nova linha de saída | + "Jamef (homologação), Braspress e Total Express já cotam no n8n ('Cotação Automatica LOG', P35); falta o Loggi herdar" (+ linha Entra/Sai e lacuna 2) | V6 C-04, C-07 |
| Loggi / Sai Lalamove V2 | "hoje chama a Lalamove direto" → "integração própria `lalamove-api`/`-tracking`/`-webhook` duplicando o Lalamove V2; plano-D2 decidido" | V2-OP-15, V5-01 |
| Loggi / Sai WhatsApp cliente; Divergências | + `evolution-whatsapp/index.ts:70`; plano-D34 → DD-03; + IA 3 funções; Estoki 23 → 22 rotinas | V4-09, V3 C-04, V4-08, V2 conferido |
| Loggi / Situação | "Sem operação real… 0 linhas" → "Em implantação (retrato 05/12, só contexto)…; 77 coletas e 68 entregas inseridas e apagadas (exercício)"; operação em planilhas → implantação | critério 06/12 |
| Lalamove / Papel | plano-D2 "decidida pelo dono em 25–26/11" | V5-01 |
| Lalamove / Novo pedido, API Lalamove v3, Guardian | "[CONSTRUÍDO, SEM TESTE]… nunca operou" → "[CONSTRUÍDO] exercitado: 50 pedidos (29/07–27/08/2026), 8 concluídos"; Guardian: "1.497 alertas gerados; envio desligado nas configurações" | V2 conferido |
| Lalamove / Comprovantes, UAPI | "nunca exercitado"/"[PARCIAL]: 0 sessões" → "[CONSTRUÍDO, SEM TESTE] — ainda sem foto / nenhuma sessão" | critério 06/12 |
| Lalamove / Sai Zapp | "[DEFEITO]: a API do lado do Zapp não existe" → "[DEFEITO]: chama `{ZAPP_API_URL}/messages/send-text` (`_shared/channels/zapp.ts:289`), rota que o Zapp não tem; sem a URL cai na Evolution (`zapp.ts:9-11`)" | V1 B-04, V3 C-12 |
| Lalamove / Situação | "Nunca operou: 50 pedidos de teste" → "Exercitado: 50 pedidos, 8 concluídos; 'de teste' NÃO VERIFICADO"; corridas no Bitrix → implantação | V2 conferido |
| Lalamove / Divergências e Lacunas | + IA 1 função; + `zapp.ts:289`; lacuna 2 "primeira corrida real em produção" → "ligar a operação no sistema"; lacuna 7 (nova) regras de corrida do plano (cobertura no código NÃO VERIFICADA) | V4-08, V1 B-04, V5-46 |
| Conversões manuais de variantes (resumo) | `[PARCIAL — quebrado em produção]`, `[PARCIAL, contra plano-D1]`, `[PARCIAL, contra papel do Estoki]`, `[REAL, parado]` ×2, "Inexistente"/"inexistentes" ×2, "NÃO VERIFICADO (uso)" ×2 → uma das 5 marcas | BRIEF-FATIA |

#### Não aplicados

| Achado | Motivo |
|---|---|
| V1 B-01..B-12 nos passos P02, P05, P12 e 9.6 | Pertencem às Partes 3 (Jornada) e 9; aqui só as fichas. |
| V1 B-04 (Parte 2.3 "Lalamove já usa o Zapp") e V4-09/V4-10 na Parte 2 | Pertencem à Parte 2 (Fontes da verdade). |
| V2-OP-02 (P20), V2-OP-03 (texto da DD-11), V2-OP-08 (decisão sobre o saldo do fabricado), V2-OP-09 (seção 4.5) | P20/4.5 → Partes 3 e 4; DD-11 e a pergunta do saldo → Parte 10. Na ficha Estoki já ficou alinhado à RN-21 (regra do dono). |
| V2-OP-15 (tabela 9.5) | Parte 9; nas fichas Loggi e Fast o conteúdo foi aplicado. |
| V3 C-03 (frase única "12 sistemas com ligação ao Bitrix", tabela 8.4) | Partes 1, 7 e 8. **Atenção E4:** "O Hello só lê" vale para contatos; o código do Hello **registra ligações** (`telephony.externalcall.register/finish`, `src/hooks/useMultiChannelCall.ts:208`) e **cria lead** no Bitrix (`src/hooks/useBitrix.ts:250-260`). Na ficha mantive a saída "registro de ligação" e escrevi "só lê contatos". |
| V3 C-04 (a), (c) — texto em 10.1 e eventual DD-25 | Parte 10. |
| V3 C-12 (outras ocorrências de Lalamove→Zapp e Zapp→Fator X) | Partes 1, 2 e 7; na fatia, ambos aplicados como [DEFEITO]. |
| V6 C-04 — "[A CONSTRUIR]" de Total Express, Braspress, Jamef | O "[A CONSTRUIR]" está na Parte 7 (`B-MATRIZ-DE-INTEGRACOES.md:333`), não na ficha. Na ficha acrescentei que já cotam no n8n. |
| V6 C-05 — mover o fluxo de P20 para P24/P32 | Partes 3 e 8b; na ficha Fast acrescentado. |
| V5-10/V5-30 completos (repescagem, embalagem original, metas, tempos por setor) | Partes 3/4; na ficha Estoki só o essencial nas lacunas. |
| V5-46 (pendências do dono: webhook, sandbox, fonte da verdade, mapa de veículos) | Parte 10. |
| V2-OP-14 — "o vigia não percebeu" / "sem alarme" | **Não aplicado como estava: o banco desmente.** `system_alerts` tem alerta `xbz_sync_stalled` "Sincronização XBZ parada" criado em 04/12 18:15 UTC, aberto, último `checked_at` 06/12 19:15 UTC. Logo não é [DEFEITO] do vigia; ficou [PARCIAL] com "falta o alerta chegar a uma pessoa (NÃO VERIFICADO)". |

---

### Registro de mudanças — fatia A3 (Promo Finance V2 até o fim da Parte 6 + seção 9)

Conferências só leitura feitas em 06/12: `gh pr view 770` (adm01-debug/Promo_Finance_V2) e `gh pr view 1079` (adm01-debug/Promo_Champions_V2.1);
`origin/main` de Promo_Finance_V2 `1a48b2d38`, Sentinela_V2 `dc0f25a79`, Fator_X_V2 `bc02959db`, Visao_V2 `dbef130ff`,
Departamento_Pessoal_V3 `6f4c8ba28f`, Brindes_Sicoob_V2 `91b4aa0f8`, Promo_Champions_V2.1 `358f1da28b`, Singu_V2 `d1a028337`;
`ls`/README/AGENTS de Singu_V1, Zapp_Web_V3, Evolution_Api_Stack e promo-site-porto; dossiês Promo_Finance_V2, Zapp_Web_V2 §10–11, Singu_V2 §10.1, Visao_V2 §6.

#### Mudanças

| Ficha/trecho | Antes → depois (1 linha) | Achado de origem |
|---|---|---|
| Finance / Papel | "único que paga fornecedor (plano-D1)" → acrescido "decidido pelo dono em 25/11: Finance paga, Supply só pede" | V5-01 |
| Finance / módulo Análise de crédito | "[CONSTRUÍDO] (~120 análises)" → recebimento [CONSTRUÍDO] (160 pedidos de teste 01–06/12, 66 E2E); decisão e devolução [CONSTRUÍDO, SEM TESTE] (0 decididas/devolvidas) | V2-OP-01; V1 D-01 |
| Finance / módulo Contas a receber | "[PARCIAL]: ~20 linhas; não nasce do pedido" → "[PARCIAL]: falta nascer do pedido (FI-21; PRs #770/#1079)" | V2-OP-16; critério de uso |
| Finance / módulo Asaas | "[PARCIAL]: 0 linhas, sandbox" → "[CONSTRUÍDO, SEM TESTE]: API de produção `api.asaas.com/v3`, atrás de `INTEGRACOES_DESATIVADAS`, nunca configurado; não é sandbox" | V2-OP-06 |
| Finance / módulo NF-e de saída | "simulador (`Math.random`)" → "Desligada ('Emissão indisponível', `NovaNFeForm.tsx:219,477`); simulador sem tela, remover; NF real no Painel da VPS" | V2-OP-05 |
| Finance / módulo Régua | "[PARCIAL]: 0 uso; grava em colunas inexistentes" → "[PARCIAL]: rotina pronta; auditoria 17/11 achou escrita em colunas inexistentes (correção NÃO VERIFICADA)" | critério de uso |
| Finance / módulo Alçada | "alçada [REAL no banco, sem uso]" → "[CONSTRUÍDO]: 3 faixas (5 mil, 50 mil, 999.999), 1 aprovador ≠ quem lançou; 10 pedidos (2/2/6)" | V2-OP-07 |
| Finance / Entradas `credito.solicitado` | "[CONSTRUÍDO]" → "[CONSTRUÍDO] — exercitado em teste: 160 pedidos" | V2-OP-01 |
| Finance / Saídas `credito.decidido` | "[CONSTRUÍDO]" → "[CONSTRUÍDO, SEM TESTE] — 0 decididas, 0 devolvidas" | V2-OP-01; V1 D-01 |
| Finance / Entradas `pedido.formalizado` | "[A CONSTRUIR]" → "[A CONSTRUIR] na main; em andamento PRs #1079/#770 (OPEN, sem rascunho, sem conflito em 06/12); falta coluna `origem` no banco" | V2-OP-16; V1 D-04 |
| Finance / Entradas Asaas, Bling, Bitrix24 | "[PARCIAL] (sandbox/0 linhas)" → "[CONSTRUÍDO, SEM TESTE] (nunca configurado/exercitado)" | V2-OP-06; critério de uso |
| Finance / Saída WhatsApp cobrança | NÃO VERIFICADO → acrescido "o envio não aparece no código; Finance só recebe por `whatsapp-webhook`" | V4-09 |
| Finance / Situação | "Uso baixo… ~120 análises" → "Banco em implantação…; 160 pedidos de teste, nenhum decidido; '~120 em produção' estava errado" + linha IA 18 funções | V2-OP-01; V4-08 |
| Finance / Situação | Painel da VPS → acrescido "ficha na seção 9" | V3 L-02 |
| Finance / Divergências | "NF de saída é simulador, risco de emitir sem efeito" → "código do simulador (tela já desligada) continua: remover" | V2-OP-05; V2-OP-15 |
| Finance / Divergências | Alçada em dois lugares → acrescido "plano-D1: alçada no Finance" | V5-01 |
| Finance / Divergências | Nova: título liga ao pedido só por `bitrix_deal_id`; emissora, conta bancária, centro de custo, plano de contas sem dono | V4-07; V4-11 |
| Finance / Lacuna 1 | "migrar parcelas, vendas e NFs" → absorver regras (plano-D30, lista do plano 16 §11.2), migrar só títulos em aberto (plano-D31), banco antigo só leitura (plano-D23), onda 4 | V5-08 |
| Finance / Lacuna 2 | acrescido "em andamento nas PRs #1079/#770; falta coluna `origem`" | V2-OP-16 |
| Tributus / Saída Bitrix24 | "NÃO VERIFICADO o que envia" → "[CONSTRUÍDO, SEM TESTE]; o que envia: NÃO VERIFICADO" | critério de marcas |
| Tributus / Lacuna 3 | "Confirmar uso real em produção" → "Exercitar a apuração de ponta a ponta com um mês de teste" | critério de uso |
| DP / Papel | acrescido plano-D26/RN-31 (People Hub e My Place sem perder função; desligar após 100% de paridade) | V5-43 |
| DP / Entrada Bitrix24 | "[PARCIAL] nunca rodou (0 linhas)" → "[CONSTRUÍDO, SEM TESTE] (nunca executado)" | critério de uso |
| DP / Entrada Henry | "[PARCIAL] 0 lotes" → "[PARCIAL]: 61 de 120 etapas; nenhum lote ainda" | critério de uso |
| DP / Saída webhooks | "[PARCIAL] 0 assinantes, nada chama" → "[PARCIAL]: falta o gatilho e os assinantes" | critério de uso |
| DP / Saída Sentinela | "[PARCIAL] sem agendamento" → espelho `colaboradores_espelho` com `DP_SERVICE_KEY`, PR #546/#547, falta agendamento | V4-03 |
| DP / Saída WhatsApp | acrescido `_shared/outboundDelivery.ts:143` (também em Divergências) | V4-09 |
| DP / Situação | "sem uso real pela empresa" → "a operação real ainda não entrou"; departamentos: alvo 23 (Parte 4) × 27 Bitrix | critério de uso; V3 C-05 |
| DP / Divergências | "nenhum sistema o consome… exceção nova" → deixou de ser verdade: Sentinela lê por espelho com chave de administrador | V4-03 |
| DP / Divergências | Novas: identidade e acesso [A CONSTRUIR] (DP dono de quem é/ativo; desligamento bloqueia todos); IA 5 funções fora do Fator X | V4-12; V4-08 |
| DP / Lacunas 1–3 | "11 departamentos em 2 polos" → 23 da taxonomia 2026 + mapa dos 27 do Bitrix; porta de saída com credencial só leitura; revogação de acesso [A CONSTRUIR] | V3 C-05; V4-03; V4-12 |
| Visão / Papel | acrescido "DD-03: deve ler o DP; hoje não lê" | V3 C-08 |
| Visão / Quem usa, Supabase | "Uso real: 1 perfil" → "Banco em implantação"; "está morto" → "está desativado" | critério de uso |
| Visão / Entrada DP | "não existe (grep zero)" → "[A CONSTRUIR] (DD-03; onda 5); hoje não lê" | V3 C-08 |
| Visão / Entrada indicadores | "não existe (grep zero)" → "— (não existe; depende da decisão do dono)" | critério de marcas |
| Visão / Saídas WhatsApp, webhook, central 24h | "[A CONSTRUIR]" → "[CONSTRUÍDO, SEM TESTE]" com arquivo:linha (código existe: `send-alert-notification:228, 251-308`, `monitoring-center-dispatch`) | V4-09; dossiê Visão §6 |
| Visão / Divergências | Nova: o Visão TEM IA — 7 funções via `_shared/visionProvider` (lista), fora do Fator X; "nem plano escrito" → "nem plano no repositório (está na Parte 9, onda 5)" | V4-08 |
| Sentinela / módulo Sincronização | "[PARCIAL] tela pronta, sem agendamento" → "código e tela (PR #546/#547); falta agendamento e corrigir cópia do Singu" | V4-03 |
| Sentinela / Entrada DP | acrescido `colaboradores_espelho`, `DP_SERVICE_KEY`, colunas corrigidas na #547 | V4-03 |
| Sentinela / Entrada Singu | "[PARCIAL] sem agendamento; secrets NÃO VERIFICADO" → "[DEFEITO]: pede `name, phone, email, address, city, state`, que não existem em `companies` (`index.ts:142-146` na main `dc0f25a79`; a #547 não corrigiu o Singu)" | V4-03 |
| Sentinela / Entrada Gifts | acrescido `PROMO_GIFTS_SERVICE_KEY`; colunas corrigidas na #547 | V4-03 |
| Sentinela / Saída WhatsApp | acrescido `send-whatsapp/index.ts:36` | V4-09 |
| Sentinela / Saída PDF V1 | "[REAL em fev/2026]" → "[CONSTRUÍDO] (rodou em fev/2026, na V1)" | conversão manual de variante |
| Sentinela / Situação | "Sistema dormente" → "Banco em implantação"; sync: commits `b1e900ce4`/`dc0f25a79`, cópia total, sem agendamento no repo, sem paginação (máx. 1.000 linhas), chave de administrador | critério de uso; V4-03 |
| Sentinela / módulo Relatórios | acrescido "0 funções com IA" | V4-08 |
| Sentinela / Divergências e Lacuna 1 | Nova divergência (chave de administrador dos donos); lacuna 1 inclui corrigir cópia do Singu, paginar, credencial só leitura | V4-03 |
| Task Gifts / Quem usa, Situação | "ninguém em operação", "nenhum usuário jamais usou" → "Em implantação…"; nova linha IA 6 funções | critério de uso; V4-08 |
| Task Gifts / Entradas/Saídas | Bitrix "removido… 3 tabelas vazias" → "— (removido; 3 tabelas órfãs)"; `external-api` [DEFEITO] → [PARCIAL] (sem arquivo:linha de defeito; é porta apagada); DP → [A CONSTRUIR] (onda 5); webhook → "falta gatilho e assinantes"; pontos/prêmios → "— (depende da TG-01)" | critério de marcas |
| Task Gifts / Lacuna 3 | "(hoje 0 tarefas)" → "(o motor existe sem tela nem gerador)" | critério de uso |
| Match / Saída DP | "Não existe" → "— (não existe; depende da decisão do dono)" | critério de marcas |
| Multiplixe / Entradas, Situação | status "nenhuma integração" → "—"; "Uso real" → "Exercício"; nova linha IA 2 funções | critério; V4-08 |
| Promo Brindes V1 / Avisos e Saída WhatsApp | "[PARCIAL]: sem credencial" → "[CONSTRUÍDO, SEM TESTE]: API oficial da Meta pronta (`notificationProviders.ts:146-158`), desligada (sem `WHATSAPP_*`)" | V1 C-03 |
| Promo Brindes V1 / Saída lead | "Não existe" → "— (não existe; ponto previsto é o webhook comercial)"; Porto → "ver seção 9" | critério de marcas; V3 L-01 |
| Sicoob / Papel | acrescido sistema comercial completo, maior pedido paralelo fora do centro | V1 C-04 |
| Sicoob / Fronteira e Entrada Singu | "escrita NÃO VERIFICADO" → "Escrita [DEFEITO]: grava/altera/apaga no banco do Singu para admin/dev (`crm-db-bridge/index.ts:267-270,1280`; `portal-access-policy.ts:6,148-153`)" | V1 C-01 |
| Sicoob / módulo Aprovação pelo cliente | acrescido `quote-approval/index.ts:34-79`, ponto de partida para o Champions | V1 C-02 |
| Sicoob / módulo Pedido legado | "0 linhas, mas a rota está ativa" → "rota ativa, nunca exercitada" | critério de uso |
| Sicoob / Saída Bitrix24 | "Desligado em 28/11" → "— (desligado na tela em 28/11; `sync-quote-bitrix` e `bitrix-sync` publicadas, remover)" | V1 C-05 |
| Sicoob / Saída pedido | "**Não existe** (nem no plano…)" → "— (não existe nem no plano de 100 etapas)" | critério de marcas |
| Sicoob / Situação | "Em construção, sem operação real; quotes 0…" → "Em implantação. Exercitado em teste: 14 pedidos de teste, último 16/10, todos os status; quotes 0, orders 0" | V1 C-07 |
| Sicoob / Divergências e Lacuna 8 | IA 17 funções via `_shared/ai-usage`; escrita no Singu; telas de fornecedor/variação barradas → "abrir no Gifts/Singu"; restos Bitrix publicados; lacuna 8 nova | V4-08; V1 C-01, C-05, C-06 |
| Premium / Quem usa | "ninguém em produção comercial" → "ainda nenhum cliente (prévia técnica)" | critério de uso |
| Fator X / cabeçalho de módulos | "[CONSTRUÍDO, SEM TESTE] aqui quer dizer código ligado" → "marcas seguem o dossiê ('código ligado'); exercício caso a caso NÃO VERIFICADO" | critério de marcas |
| Fator X / módulo DataHub | descrição: 4 bancos (Singu, Gifts, RH antigo, WhatsApp antigo); edição = [DEFEITO] | V4-01 |
| Fator X / Entrada RH antigo | acrescido `datahub-query/index.ts:54,1233` | V4-01 |
| Fator X / Entrada WhatsApp antigo | "[PARCIAL] (não é o banco do Zapp)" → "[DEFEITO]: lê banco legado 'backupgiftstore', não o do Zapp (`datahub-query/index.ts:55,1232`)" | V3 C-12 |
| Fator X / Entrada Bitrix | retirado "morto na prática" | critério de uso |
| Fator X / Saída escrita DataHub | "[PARCIAL]: contraria 'só espelha'" → "[DEFEITO]: editar/criar/apagar em Singu, Gifts, RH antigo, WhatsApp antigo (`:704,781,844,877`); só login; sem registro de quem alterou; chave `SUPABASE_ANON_KEY_*` → se grava: NÃO VERIFICADO" | V4-01 |
| Fator X / Saída demais sistemas | "Nenhuma integração" → "[A CONSTRUIR] (onda 5)" | critério de marcas |
| Fator X / Situação | "210 de 215 tabelas vazias", "prova de uso", "nenhum em produção" → "banco em implantação", "execução registrada", "nenhum publicado ainda" | critério de uso |
| Fator X / Divergências | DataHub reescrito com ação "tirar editar/criar/apagar já"; WhatsApp legado = [DEFEITO]; nova contagem de IA 126/216, maiores, atalho 105, substitui 179 | V4-01; V3 C-12; V4-08 |
| Fator X / Lacunas 2 e 3 | lacuna 2: tirar já a edição do DataHub; lacuna 3: também conversas para o banco do Zapp | V4-01; V3 C-12 |
| Cérebro / Entradas | "[PARCIAL/legado]" → "[PARCIAL] (geração antiga)" | conversão manual de variante |
| Sales Machine / Situação, Divergências, Lacuna 1 | "Uso real NÃO VERIFICADO" → "Exercício em produção NÃO VERIFICADO"; porte plano-D21 não começou, Champions já tem motor próprio (6 funções), decidir qual motor fica e o que vai (LGPD, limites, aprovação da IA) | V1 A-15; critério de uso |
| Brindes Web / Módulos, Saída, Situação | "vazia em produção", "ninguém gera", "Não existe", "catálogo vazio" → reescritos (sem produto publicado; falta quem gere; não existe nem no plano; em implantação) | critério de uso/marcas |
| People Hub/My Place / Papel, módulos, Entradas, Lacunas 2 e 4 | plano-D26/RN-31; "automações paradas" → "desligadas"; DP → [A CONSTRUIR]; "se alguém usa" → "levantar dados para migrar"; desligar só após 100% de paridade | V5-43; critério de uso |
| Promo Hub / Quem usa | "ninguém" → "nenhum usuário (abandonado e protótipo sem banco)" | critério de uso |
| Bitrix24 / Dossiê | link `sistemas/BITRIX24-LINHA-DO-TEMPO.md` → `anexos/BITRIX24-LINHA-DO-TEMPO.md` | V3 E-04 |
| Bitrix24 / Divergências | "10 repositórios… Capítulo B §4" → "12 sistemas (10 + Fuxico + Design via n8n; Hello só lê); quem grava NÃO VERIFICADO; código: Champions, Gifts, Fuxico… Parte 7, §4" | V3 C-03; V3 E-05 |
| Bitrix24 / Divergências | "script cria negócios a cada 2 s" → "registrado no plano; na conferência de 06/12 não aparece (75 negócios alterados em lote em 06/11)" | V3 S-05 |
| Bitrix24 / O que existe lá | acrescido: 156 de 170 BizProc reescritos por IA em nov/2026 "(Claude)"; 5 "ZZ Sonda" de teste | V6 B-02 |
| Seção nova 9 | Criada "## 9. Sistemas e repositórios sem ficha completa" com Singu V1, promo-site-porto, Zapp Web V3, Evolution API Stack, Painel Financeiro da VPS | V3 L-01; V3 L-02; V3 L-08; V5-08 |
| Conversões manuais de variantes (resumo) | [REAL no banco, sem uso] → [CONSTRUÍDO] (alçada); [REAL em fev/2026] → [CONSTRUÍDO] (rodou em fev); [PARCIAL/legado] → [PARCIAL]; "Não existe"/"nenhuma" como status → [A CONSTRUIR] (quando há plano) ou "—"; [A CONSTRUIR] do Visão com código existente → [CONSTRUÍDO, SEM TESTE]; [DEFEITO] sem arquivo:linha no Task Gifts → [PARCIAL] | BRIEF-FATIA |

#### Não aplicados

| Achado | Motivo |
|---|---|
| V2-OP-01 / V1 D-01 — trechos de P16, 1.2, 1.4, 4.13, 5.6, 9.1, 9.2 | Pertencem às Partes 1, 3, 4, 5 e 9; aqui só a ficha do Finance. Status a propagar: recebimento [CONSTRUÍDO], devolução [CONSTRUÍDO, SEM TESTE] |
| V2-OP-05/06 — P36, 4.13, 9.3 C9, 9.5 | Partes 3, 4 e 9 |
| V2-OP-07 — P23, 4.14, 5.1 ("quórum") | Partes 3, 4 e 5 |
| V2-OP-15 — linha Finance da 9.5 ("deixar de fazer") | Parte 9 (9.5). Aplicado o equivalente nas Divergências da ficha Finance |
| V2-OP-16 / V1 D-04 — P19 HOJE, 9.3 | Partes 3 e 9. Observação do V1 D-04 sobre arquivos sem commit nos clones espelho: não é texto do manual |
| V5-08 — linhas em 2.3 e em cada departamento | Partes 2 e 4 (aplicado só na ficha Finance e na ficha nova do Painel) |
| V5-01 — mover plano-D1 para 10.1 | Parte 10 |
| V4-01 — Parte 2.3 "Exceção grave", anexo K12, Onda 3 | Parte 2 e anexos (aplicado na ficha Fator X) |
| V4-03 — Parte 2.3 linha Colaboradores, anexo 2.2 | Parte 2 e anexo (aplicado nas fichas DP e Sentinela) |
| V4-07 / V4-11 — linhas novas em 2.1 | Parte 2 (só 1 linha na ficha Finance) |
| V4-08 — Parte 2.3 Agentes de IA, anexo 2.6, Onda 3 | Parte 2 e anexo (números aplicados nas fichas Fator X, Finance, DP, Visão, Sentinela, Task, Multiplixe, Sicoob) |
| V4-09 — Parte 2.3 Comunicação, 4 fluxos n8n | Parte 2 (os fluxos n8n citados só na ficha Evolution API Stack) |
| V4-12 — linha nova em 2.1 | Parte 2 (aplicado como divergência/lacuna na ficha DP) |
| V3 C-03 — L179, L3650, tabela 8.4 (incluir Fuxico e Design) | Partes 1, 7 e 8 (aplicado só na ficha Bitrix) |
| V3 C-05 — tabela "Bitrix hoje (27) × taxonomia 2026 (23)" | Parte 4 |
| V3 C-08 — L162 | Parte 1 (aplicado na ficha Visão) |
| V3 C-12 — Lalamove→Zapp | Fora da fatia (ficha Lalamove/Zapp em A2). Zapp→Fator X aplicado como [DEFEITO], por instrução do E4 (o V3 sugeria [PARCIAL]) |
| V3 L-08 — DD-25/DD-26 na Parte 10 | Parte 10 (a ficha Zapp Web V3 diz "vai para a Parte 10") |
| V3 I-07 — L167 "ver Parte 6" | Parte 1; agora há ficha na seção 9 |
| V6 B-01 — BizProc 2406, 3106, 3162, 4340, 2942 | O trecho não está na ficha Bitrix desta fatia (está no anexo/Parte 8) |
| V1 C-01 — Parte 2.3 "Exceções graves" | Parte 2 (aplicado na ficha Sicoob) |
| V1 C-02 — P13 | Parte 3 (aplicado na ficha Sicoob) |
| V1 C-03 — Partes 1.4, 2.3, 9.3 (número 7/8) | Partes 1, 2 e 9 |
| V1 C-04 — Parte 1.3 linha "Sites do cliente" | Parte 1 (aplicado no Papel da ficha Sicoob) |
| V1 C-07 — P04 | Parte 3 (aplicado na Situação da ficha Sicoob) |

---

## Achados NÃO aplicados pelo E4 (Partes 7 e 9)

| Achado | Motivo |
|---|---|
| V3 C-01, I-01, I-06 na Parte 1 (L138, L173) | Pertence à Parte 1 (E1). Os números de 9.1 e 9.2 estão na Premissa 2 para o E1 alinhar |
| V1 D-02/D-03/D-05, V2-OP-04/08/11, P13/P16/P19 por passo | Pertencem à Parte 3; usei a tabela-resumo dela como fonte do placar 9.2 |
| CONFLITO plano-D16 × RN-18; DD-11 × PND-10; saldo do fabricado (V2-OP-08 × RN-21); DD-25/DD-26; Zapp V3 × V2 | Parte 10. Não escolhi; só citei os conflitos |
| V4-04/05/06/07 (cadastros mestres) fora do que toca às setas | Parte 2 |
| V6 C-03..C-07 e A-01..A-15 (detalhe dos fluxos n8n e do Bitrix) | Partes 8 e 8-B; nas Partes 7 e 9 entraram só C-01, C-02, C-04, C-06 e A-16 |
| Eventos FTPT na malha §3 da Parte 7 | Ficaram na §1 (setas) e na Onda 3; recontar os 39 eventos mudaria o número da Parte 1. Proposta: o E1 decidir se a malha passa a ter 44 eventos |
| PR #889 (motivo de perda) mergeada em 04/12, não em 02/12 | Corrigido na Parte 6 (fatia A1); conferir na Parte 3 |

---

## MUDANCAS-E5 — Partes 8 e 8-B + anexo COBERTURA-DAS-FONTES (versão 1.1)

Editor: E5 · 06/12/2026 · arquivos: `capitulos/08-BITRIX24-DE-PARA.md`, `capitulos/08b-N8N-AUTOMACOES.md`, `capitulos/anexo-COBERTURA-DAS-FONTES.md` (novo).
Só leitura em fontes. Conferido por mim, além dos relatórios: `validacao/bx/templates.json` (170 BizProc, 156 "(Claude)"; 2406/3106/3162/4340/2942 ausentes; 4852 com 4h/24h/48h), `bx/types.json` (1436 e 1424 não estão entre as 124 SPAs), `validacao/n8n/wf_cotacao_log.json` (6 transportadoras, webhook sem autenticação), README dos planos do dono (D3, D8, D9, D13, D14, D26, D27, D29, RN-24, regra 16, §8), `claude-planos-12-n8n.md` (N8-01, N8-02) e `claude-planos-13-Bitrix24.md` (BX-07..BX-10, BX-14). Nenhum valor de segredo foi copiado.

## Parte 8 (08-BITRIX24-DE-PARA.md)

| Trecho | Antes → depois | Origem |
|---|---|---|
| Nota de fonte | "Ainda não verificados: … 5 BizProc nunca abertos" → os BizProc 2406/3106/3162/4340/2942 não existem entre os 170 (trocados, ex.: 4530 no lugar do 2406); robôs do Orçamento e de tarefas/listas continuam SEM PROVA porque a API devolve lista vazia, e só a tela do portal mostra | V6 B-01, B-05 |
| 8.1 cadeia | "Visão 360º … (linha do tempo completa, sem uso)" → "(…, desenho)" | Brief regra 1 |
| 8.1 totais | + 156 de 170 BizProc reescritos por IA em nov/2026; 5 "ZZ Sonda" de teste (plano manda excluir, BX-08) | V6 B-02 |
| 8.1 (novo) | + robôs do Orçamento 4776, 4840, 4526/4528, 4504 e **4852 (prazo de 4/24/48 h)**, ligado à decisão plano-D3 (cadência 4h/24h/48h no Champions) | V6 B-03, B-04 |
| 8.1 (novo) | + ordem real do funil Planejamento da Gravação (Em gravação → Aprovação da peça piloto → Material finalizado → Material coletado) e o funil curto das técnicas de apoio | V6 B-08, B-12 |
| 8.1 (novo) | + aviso de defeito de desenho no funil 42 ("Em Transporte \| Cliente" como fracasso, depois de Entregue) | V6 B-07 |
| 8.2 | + linha "Prêmios e ranking automáticos (n8n + Bitrix) → Champions (plano-D24)" | V5-34 |
| 8.2 | + linha "Separação anti-fraude 1436 (Compras) / 1424 (Financeiro CP) → Supply + Finance", com a ressalva de que as duas SPAs não existem mais entre as 124 (a 1436 virou o funil PIX da 1136 + OC 2216) | V6 A-15; anexo §2.3; `bx/types.json` |
| 8.2 | "Homologação 1632" → "funil Homologação (1632) da SPA 2212"; "1810" → "SPA 1810 Validação \| Transporte" | V6 B-09 |
| 8.2 | Limpeza saiu da linha do DP → nova linha "Limpeza → nenhum (fora do escopo)" | V3 C-09 |
| 8.2 | Bot Lia → Fator X com plano-D13/plano-D27; + linha dos usuários-robô do Bitrix → Fator X ou desativar | V3 L-07; README §7 |
| 8.2 | + nota de fontes das linhas novas e a regra "Compras só paga fornecedor com autorização do Financeiro" (README §4.1) | V6 A-15 |
| 8.3 item 4 | + plano-D29 (portar as 5 linhas para o Hello) | README §7.1 |
| 8.3 item 6 | "Régua … follow-up com prazo — só desenho" → só desenho, **exceto** o prazo de retorno 4/24/48 h, que existe (BizProc 4852) | V6 B-03 |
| 8.3 item 7 | "Motivo de perda — não existia" → não foi construído no Bitrix, mas o dono já tinha a lista (Valor, Prazo, Atendimento, Desistiu) | V6 A-03 |
| 8.3 item 9 | "Formalização … existia em 2025 e foi removida" → saiu do funil, mas é feita desde set–out/2026 por e-mail + n8n + Painel Financeiro (RN-24) | V5-07 |
| 8.4 abertura | "funções … em 10 repositórios" → "12 sistemas têm alguma ligação com o Bitrix" (10 com funções, Fuxico e Design via n8n; Hello só lê) | V3 C-03 |
| 8.4 tabela | Fast "(falha em silêncio)" → "sem chaves configuradas…" com `sistemas/Fast_Gravacoes_V2.md:387`; Hello "(só leitura)"; + linhas Fuxico e Design | V3 C-03 |
| 8.4 | "um script cria negócios a cada 2 s" → registrado no plano, mas não aparece na conferência ao vivo (75 alterados em lote, nenhum criado) | V3 S-05 |
| 8.4 | "plano D13" → "plano de desligamento do Bitrix (doc 13, item BX-14); decisão plano-D9 e DD-02" | V3 E-01; brief regra 2 |
| 8.4 (novo) | + "Segurança, pode começar já": BX-07 a BX-10 (com OK do dono) | README §8; plano 13 |
| 8.5 método | + métodos usados na V6 (`crm.category.list`, `crm.status.list`, `bizproc.*`, `crm.automation.trigger.list`) e onde estão as saídas | V6 §4 |
| 8.5 departamentos | + "Estoque e Tiragem" é erro de digitação no Bitrix | V3 I-08 |
| 8.5 movimento | "Sim — kanbans de processo parados" → "especificação congelada; pelo critério do dono não é falha" | Brief regra 1; V3 (critério) |
| 8.5 tabela | + 3 linhas: BizProc (170 / números inexistentes / 4852), robôs e gatilhos (só a tela do portal mostra), ordem do funil da Gravação | V6 B-01, B-05, B-08 |

## Parte 8-B (08b-N8N-AUTOMACOES.md)

| Trecho | Antes → depois | Origem |
|---|---|---|
| Abertura | + 135 ativos; **11 fluxos lidos nó a nó** (3 na 1.0 + 8 na V6); os outros só pela lista | V6 §4 |
| Retrato de uso | "desde 04/12 20h … os fluxos do processo não rodaram" → 17h de Brasília (20h UTC); conector vê só 80 dos 135 ativos (Lalamove, NF, Aprovação, VALE RH fora); não ter execução não é falha | V6 C-03; brief regra 1 |
| Falhas | "XBZ parada desde 04/12" → "erro na sincronia da XBZ desde 04/12" | Brief regra 1 |
| P07–P10 | GIFTS-STORE: cria na SPA 2272, apaga anteriores, CIF/FOB, modo teste → usuário 1 | V6 C-06 |
| P20 → nova linha P24/P32 | `Aprovação Peça Piloto Grupo Bitrix` saiu da P20 e foi para "P24/P32 Peça piloto" (Supply e Fast) | V6 C-05 |
| P21–P22 | "Cancelar Pedido XBZ/SPOT" → "Cancelar Pedido XBZ via Bitrix24 (só XBZ)" | V6 C-08 |
| P26–P27 → nova linha P35 | `Cotação Automatica LOG` saiu do frete de entrada; nova linha P35: já cota em 6 transportadoras (Rodonaves, Jamef em homologação, Braspress, FedEx, Total Express, Melhor Envio), sem WhatsApp; Loggi herda (plano-D14) | V6 C-04, C-07; `n8n/wf_cotacao_log.json` |
| Pessoas | + vale: pedido pelo Zapp/Fator X, Finance processa (plano-D26) | README §7 |
| Comunicação | + plano-D13 e plano-D27 | README §7 |
| Gestão | "painel de diretoria (Parte 10)" → "(DD-08, Parte 10)" | Brief regra 2 |
| Regra da migração 4 | "decisão D11" → "decisão DD-24 (congelar mudanças de processo no Bitrix)" | V3 E-02 |
| Regra da migração 5 (nova) | Troca de fluxo que roda de verdade: sistema novo em modo sombra por 5 dias úteis com relatório de comparação (README §3 regra 16) | README |
| Fluxos lidos | Título "três fluxos-chave" → "fluxos lidos nó a nó (11)"; + tabela com resumo dos 8 fluxos da V6 (os pontos que não pude conferir ficaram NÃO VERIFICADO) | V6 §3, C-04..C-08 |
| Alerta | "pelo menos um fluxo (Rodizio…)" → seção "Alertas de segurança": webhook do Bitrix aberto nos **8 de 8** fluxos lidos (4 códigos), lista de fluxos e nós (só nomes); senhas/tokens de transportadoras e XBZ (nomes dos nós); webhooks públicos sem autenticação; contexto da auditoria do dono (N8-01: 89/89 sem autenticação; N8-02: 19 códigos em 159 fluxos); ação e "pode começar já" com OK do dono | V6 C-01, C-02; plano 12 |

## Anexo COBERTURA-DAS-FONTES (novo)

Montado a partir de: "Fontes lidas" de V1..V6; V5 §4; V6 §4 e `validacao/srv/*`; `ls` e seções de fontes dos 35 dossiês; inventário do servidor `ps/srv-inv.txt` (957.065 arquivos) e `ps/srv-docs.txt`; cópias em `ps/copias/`; contagem das pastas de `~/Acervo-IA` e `~/Acervo-IA/LEIAME.md`; saídas do Bitrix (`validacao/bx/`) e do n8n (`validacao/n8n/`).
Números principais: **2.018 documentos de planejamento** no servidor, **518 lidos ou citados (26%)** e **1.500 não lidos**, com as maiores pastas não lidas e o motivo; 35.776 documentos em `90 - Código` e as pastas operacionais/pessoais excluídas de propósito; Acervo por pasta (sistemas 30/35, assuntos 9/29, projetos ~103/357 por conta, memórias, conversas, NotebookLM 3/22, backups crus = origem); Bitrix (124/27/170, métodos, robôs do Orçamento SEM PROVA); n8n (253, 11 nó a nó, 242 pela lista, 55 ativos invisíveis ao conector).
Método de "citado": nome do arquivo no texto do manual, dos dossiês e das validações, ignorando nomes genéricos. É indicativo, e o anexo diz isso.

## Achados que NÃO apliquei (e onde pertencem)

| Achado | Motivo |
|---|---|
| V6 A-01 (faturamento pelo Closer depois da entrega), A-02 (crédito 30%), A-04, A-08, A-12, A-17, A-19, B-06 | Parte 3 (jornada) |
| V6 A-05, A-06, A-07, A-09, A-10, A-11, A-13, A-14, A-18, B-10, B-11 | Partes 4/5 (departamentos e colaboradores) |
| V6 A-16 (segurança do Bitrix: 2 fatores, IP) | Parte 9.6 |
| V6 A-20 (histórico do projeto Bitrix 2025) | Opcional; não acrescentei para manter o diff mínimo |
| V6 C-05, segunda metade (corrigir "peça piloto não existe" em P32) | Parte 3 |
| V6 C-04, linha 3434 (Loggi "[PLANEJADO]" para Jamef/Braspress/Total Express) | Parte 7 / ficha do Loggi (catálogo A). Na 8-B já está escrito que a cotação existe no n8n |
| V3 C-13 ("Importante sobre HOJE": exceção Bitrix e n8n ao vivo) | Capítulo 00 |
| V3 E-07 (incluir a 8-B e o Glossário no "Como ler") | Capítulo 00. Sugiro incluir também este anexo novo |
| V3 L-02 (ficha do Painel Financeiro) e L-09 (glossário: n8n, webhook…) | Capítulo A / Capítulo 10 |
| V3 E-01 (renomear D-xx para DD-xx na Parte 10) | Capítulo 10; usei DD-02, DD-08 e DD-24 supondo a mesma numeração |
| V5-34 (valores de remuneração e prêmios) | Parte 4.3. Na 8.2 entrou só a linha de destino (Champions, plano-D24) |
| CONFLITO NAS DECISÕES DO DONO | Nenhum novo nas Partes 8/8-B |

## Pontos para o editor da Parte 10 / revisão final
- A Parte 10 (DD-02) ainda cita "plano D13". O doc 13 é o **plano de desligamento** do Bitrix, e a decisão do dono sobre o arquivo só-leitura é a **plano-D9** (README §7, 26/11). No README, D13 é "Lia no Fator X". Escrever "plano-D13" para o desligamento estaria errado.
- Divergência entre fontes, não resolvida: o README fala em "~200 robôs de etapa lidos na tela" e o manual 8.1 em "20 robôs de etapa em 14 funis". Registrada no anexo §6.
