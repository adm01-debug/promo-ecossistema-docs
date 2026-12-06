# V3-CONSISTENCIA — Validação de consistência do Manual do Ecossistema

- **Arquivo validado:** `~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` (4.177 linhas, versão 1.0 de 06/12/2026). Lido inteiro, da linha 1 à 4177.
- **Validador:** V3-CONSISTENCIA. Trabalho só de leitura: nenhum arquivo do manual foi alterado, no Bitrix só houve `department.get`/`user.get`, e banco e n8n não foram tocados.
- **Data:** 06/12/2026.
- **Números de linha:** "L123" é a linha do manual.

---

## 1. Resumo

**55 achados:** 14 CONTRADIÇÃO, 13 IMPRECISO, 9 LACUNA, 7 ERRO (referência quebrada), 5 SEM PROVA e 7 MELHORIA. Por severidade: 10 ALTA, 27 MÉDIA e 18 BAIXA.

**Os 5 mais graves:**
1. **C-01 (ALTA).** O manual dá quatro respostas diferentes para "quantas integrações funcionam hoje": "4 de ponta a ponta" (L138), "a única completa é o crédito" (L173), "só uma funciona nas duas pontas" (L3112) e "4 existem nas duas pontas, todas incompletas" (L4020). O dono não sabe em qual acreditar.
2. **C-04 (ALTA).** Na Parte 10, a decisão D-03 (06/12) diz que o **Singu** é dono das transportadoras e que o **Fuxico** fica. As fichas da Parte 6 citam decisões antigas em sentido contrário: D34 diz que o **Loggi** é dono das transportadoras e D8 manda aposentar o Fuxico. A Parte 10 não registra o conflito nem diz que D-03 substitui D34 e D8.
3. **E-01 (ALTA).** O código "D" tem **três sentidos** no mesmo texto: decisões D-01 a D-24 da Parte 10, decisões D1 a D36 dos planos antigos e "D1–D21" como dias do prazo (L465-471). Exemplos: D-13 é o limite do Lalamove, D13 é o plano de desligamento do Bitrix e D13 também é um dia. D-08 é o painel da diretoria e D8 é o Fuxico. A L4001 manda ver "decisão D11", mas o assunto está na D-24.
4. **C-05 (ALTA).** Departamentos: a Parte 4 fala em 23 oficiais, a ficha do DP manda cadastrar 11 e o Bitrix ao vivo tem 27. Não há tabela que ligue os três. Os vendedores citados são de 2024: no Bitrix de hoje há 9 vendedores ativos, dois deles fora do manual, e **nenhum SDR ativo**, embora o manual descreva um time de SDR.
5. **C-02 (ALTA).** O passo P20 e o mapa da Parte 1 mostram "Design → Supply (O.S.)" funcionando. As Partes 6 e 7 dizem que esse envio está **desligado desde 03/12**.

---

## 2. Tabela de achados

Tipos: CONTRADIÇÃO, ERRO, IMPRECISO, SEM PROVA, LACUNA, MELHORIA. Severidade: ALTA, MÉDIA, BAIXA.

### 2.1 Contradições entre partes

| ID | Tipo | Sev. | Onde | O que diz | O que é verdade | Evidência | Correção pronta |
|---|---|---|---|---|---|---|---|
| C-01 | CONTRADIÇÃO | ALTA | L138, L173, L777, L3112, L4020 | L138: "das ~35 setas do alvo, só 4 funcionam hoje de ponta a ponta". L173: "a única integração completa é o crédito". L3112: "só uma integração funciona nas duas pontas". L4020: "só quatro passagens… existem nas duas pontas, e todas incompletas". | Pelas fichas, só o crédito Champions ⇄ Finance vai e volta. Champions → Supply só vai (284 itens presos; D12 manda pausar). Design → Fast cria a ordem sem o arquivo. Gifts/Zapp leem o Singu, mas isso é leitura, não passagem de pedido. | L858, L1579, L3227 (Supply sem volta); L1481, L3122 (Design) | Trocar L138, L3112 e L4020 pela mesma frase: "**Hoje só uma integração vai e volta completa: o crédito entre Champions e Finance (~120 análises). Outras três existem só pela metade: o item do pedido vai do Champions ao Supply, mas não volta e está parado; a O.S. pronta do Design cria ordem no Fast, mas sem o arquivo; Gifts e Zapp leem clientes do Singu. Todo o resto é plano ou está quebrado.**" |
| C-02 | CONTRADIÇÃO | ALTA | P20 (L385); mapa da Parte 1 (seta `DESIGN -->|O.S. fechada| SUP`) × L855-857, L1481, L3122, L3241 | P20: "Supply recebe O.S. do Design por receive-os-sync", como se funcionasse. | O envio Design → Supply está desligado desde 03/12 (Partes 6 e 7). A seta do mapa é ALVO e não traz aviso. | Partes 6 e 7 nas linhas citadas | Na célula de situação do P20, trocar por: "**[PARCIAL]** O.S. pronta cria ordem no Fast (sem arquivo). O envio ao Supply (`receive-os-sync`) existe no código, mas **está desligado desde 03/12/2026**." |
| C-03 | CONTRADIÇÃO | ALTA | L179 × L3042, L3123, L3650 × 8.4 (L3925-3939) | L179: "Onze repositórios ainda escrevem no Bitrix24". L3650: "10 repositórios têm pontes", só 4 escrevem de verdade (Champions, Gifts, Hello, Fuxico), e Supply, Estoki, Design, Task Gifts e Visão "não têm ponte". 8.4: "10 repositórios", mas a tabela tem 11 linhas. | A tabela 8.4 tem 11 sistemas e **não tem Fuxico** (que a Parte 7 diz escrever de verdade) nem **Design** (n8n e `_shared/bitrix.ts`). A própria Parte 7 lista Design, Estoki e Supply, contradizendo "não têm ponte". O Hello só lê (`useBitrixSync.ts`), não escreve. | Tabela 8.4 L3929-3939; Parte 7 L3388, L3472 | Uma frase única para L179, L3650 e 8.4: "**12 sistemas ainda têm alguma ligação com o Bitrix24: 10 com funções próprias (Champions, Gifts, Singu, Lux, Zapp, Finance, Fast, Loggi, Lalamove, DP), o Fuxico (escreve no Bitrix ao criar lead) e o Design (via n8n). O Hello só lê contatos. Quais delas ainda gravam dados no dia a dia: NÃO VERIFICADO; pela leitura do código, Champions, Gifts e Fuxico gravam.**" Incluir as linhas Fuxico e Design na tabela 8.4. |
| C-04 | CONTRADIÇÃO | ALTA | D-03 (L4115) × L201 × L852-853, L1140, L1820, L1842 (D34) × L850, L1370, L3190 (D8/FU-01) | D-03: Singu é dono das transportadoras; o Fuxico liga o Gmail ao Champions/Supply (mantido). As fichas: "D34 diz: Loggi é o mestre de transportadoras"; "D8/FU-01 manda aposentar o Fuxico". O Lux manda "transportadora → Loggi" (L1140). | D-03 (06/12) é mais nova que D34 e D8 (planos antigos), mas o manual não diz qual vale. D-15 recomenda o Fuxico e com isso confirma que ele fica. O dossiê do Loggi registra o mesmo conflito (`sistemas/Loggi_Flow_V2.md:58`). | dossiês Loggi:58, Lalamove:56, Fuxico:26/50 | (a) Em 10.1, depois da D-03: "**D-03 substitui as decisões antigas D34 (Loggi mestre de transportadoras) e D8/FU-01 (aposentar o Fuxico). O Loggi guarda só os dados de API da transportadora (cotação, rastreio), ligados ao cadastro do Singu.**" (b) Na L850 e na ficha do Lux (L1140), trocar o texto por "transportadora → Singu (D-03); o Loggi só usa". (c) Se o dono ainda não decidiu, mover isso para 10.2 como **D-25**: "Dono das transportadoras: Singu (D-03) ou Loggi (D34)? Recomendação: Singu." |
| C-05 | CONTRADIÇÃO | ALTA | L481, L662 (23) × L2112, L2128 (11) × L3952 (27) | Parte 4: "23 departamentos oficiais de 2026". DP: "cadastrar 11 departamentos em 2 polos". 8.5: "27 departamentos" no Bitrix. | **27** departamentos ao vivo hoje (lista na seção 3). Os 23 da Parte 4 são uma taxonomia-alvo: tem Marketing, Importação e Diretoria, que não existem no Bitrix, e não tem Serigrafia, Laser, Tampografia, DTF, Auditoria/Patrimônio, Terceirizados e Ex-Colaboradores. Os 11 do DP são dados de demonstração. | `department.get` ao vivo (27 itens), salvo em `validacao/bx/dept.json` | Logo abaixo do mapa da Parte 4, inserir a tabela "Bitrix hoje (27) × taxonomia 2026 (23)" da seção 4.3 deste relatório. Na ficha do DP (L2128): "carregar no DP os **23 departamentos da taxonomia 2026** (Parte 4) e marcar quais 27 do Bitrix viram cada um; os 11 atuais são de demonstração." |
| C-06 | CONTRADIÇÃO | MÉDIA | L174, L230, L1273, C3 (L4041), L3124, L3326, L3729 | "pelo menos sete sistemas" (L174); "Oito" com Visão e site (L230); 7 com Lalamove e sem Visão (L1273); "8 sistemas" (C3); "30 sistemas/fluxos, 89 envios" (L3124/L3729); cerca de 10 com Match (L3326). | São contagens com bases diferentes (só Evolution, ou todos os canais e fluxos n8n), sem dizer qual é qual. | linhas citadas | Usar um número só e dizer a base: "**Pelo menos 10 sistemas mandam WhatsApp direto pela Evolution, sem passar pelo Zapp: Singu, Champions, Fator X, DP, Sentinela, Visão, Loggi, Lalamove, Match e o site Promo Brindes. Somando os fluxos do n8n e outros canais, são 30 origens e 89 pontos de envio (Parte 7 §5).**" Aplicar em L174, L230, L1273 e C3. |
| C-07 | CONTRADIÇÃO | MÉDIA | Tabela 1.3 (L142) × fichas da Parte 6 | Cabeçalho "Papel definido pelo dono (ALVO)" vale para todos os sistemas. | Na Parte 6, 12 sistemas (Supply, Fast, Estoki, Loggi, Lalamove, Finance, Tributus, Match, Multiplixe, Sales Machine, People Hub e Promo Hub) dizem "papel segundo o dossiê (não citado na decisão de 06/12)". | Parte 6 | Mudar o cabeçalho para "Papel (ALVO)". Abaixo da tabela: "**Marcados com \*: papel tirado do dossiê; o dono ainda não confirmou.**" Pôr \* nos 12. |
| C-08 | CONTRADIÇÃO | MÉDIA | L162 × L2185, L2203 | L162: o Visão usa as pessoas do DP. | A ficha do Visão diz que **não há ligação** com o DP hoje. D-03 diz que o Visão "interage com o DP" (ALVO). | linhas citadas | L162: "Visão V2 → deve ler colaboradores do DP (ALVO; **hoje não lê**)." |
| C-09 | CONTRADIÇÃO | MÉDIA | L3021 (Parte 6 Bitrix) e 8.2 (L3901) × L510, L666 | "Limpeza → DP V3" | A Parte 4 diz que Limpeza não tem sistema (fora do escopo; insumos pelo Supply/Estoki). | linhas citadas | Na 8.2, tirar "Limpeza" da linha do DP e criar a linha "Limpeza (funil por dia da semana, nunca configurado) → **nenhum** (fora do escopo)". |
| C-10 | CONTRADIÇÃO | MÉDIA | L159 × L1690 | Departamento dono do Estoki: "Expedição / Estoque e Triagem" (L159) × "Estoque e Triagem" (L1690). | Pelo mapa da Parte 4, o Estoki serve três departamentos: Estoque e Triagem (P29-P31), Expedição-Recebimento (P28) e Expedição-Saída (P34, P37). | mapa da Parte 4, linhas 8-10 | Nos dois lugares: "**Estoque e Triagem; Expedição – Entrada; Expedição – Saída (SP)**". |
| C-11 | CONTRADIÇÃO | MÉDIA | L175 × L228 | L175 diz que o Fuxico tem cadastro próprio de pessoas. | A lista de cadastros duplicados da L228 não inclui o Fuxico. | linhas citadas | Incluir "Fuxico (contatos do Gmail)" na lista da L228, ou tirar o Fuxico da L175, conforme o dossiê. |
| C-12 | CONTRADIÇÃO | MÉDIA | L1883 × outras citações de Lalamove→Zapp; L3306 × dossiê Zapp | Lalamove→Zapp aparece como [QUEBRADA] (L1883) e como [PARCIAL] em outros pontos. Zapp→Fator X: o manual diz [QUEBRADA] (L3306) e o dossiê diz [PARCIAL]. | A mesma conexão não pode ter dois status. | linhas citadas | Usar o status do dossiê: Lalamove→Zapp **[QUEBRADA]** (o Zapp não recebe: API pública desligada) e Zapp→Fator X **[PARCIAL]**. Corrigir as outras ocorrências. |
| C-13 | CONTRADIÇÃO | BAIXA | L41 ("Importante sobre HOJE") × 8.5 e 8-B | "os números de uso real… não de consulta direta aos bancos de produção" | As Partes 8.5 e 8-B foram **consultadas ao vivo** em 06/12 (Bitrix e n8n). | L3947, L3966 | Acrescentar no fim da L41: "**Exceções: Bitrix24 (Parte 8.5) e n8n (Parte 8-B) foram consultados ao vivo, só leitura, em 06/12/2026.**" |

### 2.2 Referências quebradas e códigos confusos

| ID | Tipo | Sev. | Onde | O que diz | O que é verdade | Evidência | Correção pronta |
|---|---|---|---|---|---|---|---|
| E-01 | ERRO | ALTA | Parte 10 (D-01…D-24) × fichas (D1…D36) × L465-471 (D1…D21 como dias) | O código "D" tem três sentidos. D-08 é o painel e D8 é o Fuxico. D-12 é Lalamove × transportadora e D12 é pausar o envio ao Supply. D-13 é o limite do Lalamove, D13 é o plano de desligamento do Bitrix (L3004, L3044, L3653, L3943, D-02) e D13 também é um dia. D-21 é a comissão e D21 é o Sales Machine. D-24 é o n8n e D24 é o Task Gifts. | Quem não programa não consegue distinguir. | `grep` em `D-[0-9]` e `D[0-9]`: as decisões D-xx só existem nas L4113-4141; os planos usam Dxx em ~90 linhas. | (1) Renomear as decisões da Parte 10 para **DD-01…DD-24** ("Decisão do Dono"). (2) Escrever toda decisão de plano antigo como "**plano-D8**", "**plano-D34**" etc. (3) Na L465-471, trocar "D1", "D2"… por "**Dia 1**", "**Dia 2**"… (4) Trocar "[D13 …]" (L3004, L3044, L3653-3654, L3943, D-02) por "**[Plano de desligamento do Bitrix, BX-xx]**". |
| E-02 | ERRO | MÉDIA | L4001 | "alinhado com o plano de desligamento (Parte 10, decisão D11)" | A D-11 da Parte 10 trata do destino da O.S. O assunto (fluxos n8n ainda alterados para o Bitrix) é a **D-24**. | L4128 × L4141 | Trocar "decisão D11" por "**decisão D-24**". |
| E-03 | ERRO | MÉDIA | L806 | `sistemas/ORGANOGRAMA.md` | O arquivo está em `anexos/ORGANOGRAMA.md`. | `ls sistemas/` não tem o arquivo; `anexos/ORGANOGRAMA.md` existe | Trocar por `anexos/ORGANOGRAMA.md`. |
| E-04 | ERRO | MÉDIA | L3001, L3854 | `sistemas/BITRIX24-LINHA-DO-TEMPO.md` | O arquivo está em `anexos/`. | verificação de links: "QUEBRADO: sistemas/BITRIX24-LINHA-DO-TEMPO.md" | Trocar por `anexos/BITRIX24-LINHA-DO-TEMPO.md`. |
| E-05 | ERRO | BAIXA | L3043 | "lista no Capítulo B §4" | O manual não tem "Capítulo B"; a lista está na **Parte 7 §4** (L3646). Sobra da montagem por capítulos. | `grep "Capítulo B"` | Trocar por "**Parte 7, §4**". |
| E-06 | ERRO | BAIXA | L3388, L3472 | "Ver seção B", "ver B" | Mesma sobra de capítulo. | `grep "seção B"` | Trocar por "**ver Parte 7 §4 e Parte 8.4**". |
| E-07 | ERRO | BAIXA | "Como ler" (L13-25) | A tabela vai até a Parte 10. | Faltam a **Parte 8-B (n8n)** e o **Glossário**. O título da Parte 8 também difere do título real (L3859). | `grep -n "^# "` | Acrescentar as linhas "Ver as automações do n8n que ainda sustentam o processo → Parte 8-B" e "Entender uma palavra técnica → Glossário (fim do manual)". |

### 2.3 Números e afirmações imprecisas

| ID | Tipo | Sev. | Onde | O que diz | O que é verdade | Evidência | Correção pronta |
|---|---|---|---|---|---|---|---|
| I-01 | IMPRECISO | MÉDIA | 3.0, L4020 ("45 etapas"), placar 9.2 | "8 fases e 45 passos"; "Das 45 etapas" | Existe também o **P32b** (aparece no placar e no mapa de Compras). São 46. | `grep P32b` | "**8 fases e 46 passos (P01 a P45, mais o P32b)**". |
| I-02 | IMPRECISO | MÉDIA | Produtos: Estoki 20.877 × Gifts ~8,5 mil produtos / 26,7 mil variações × Singu 7.974 | Três números sem explicar a diferença. | Medem coisas diferentes (produto, variação, cópia em outro sistema). Para o dono, parece divergência. | fichas Estoki, Gifts, Singu | Na Parte 2, depois da linha "produtos = Gifts": "**Números de produto não batem porque contam coisas diferentes: o Gifts (dono) tem ~8,5 mil produtos em ~26,7 mil variações (cor/tamanho); o Estoki tem 20.877 registros próprios e o Singu 7.974 — são cópias antigas que deixam de existir quando passarem a ler do Gifts.**" |
| I-03 | IMPRECISO | BAIXA | L306 | "Regra dos três caminhos" | A tabela logo abaixo tem 4 linhas (os 4 grupos de produção do Glossário). | L306 + Glossário L4152 | "**Regra dos quatro caminhos (grupos de produção)**". |
| I-04 | IMPRECISO | MÉDIA | Mapa da Parte 4, linha 2 (SDR → P02–P03) | Atribui o P02 ao SDR. | O próprio P02 (L346) diz "Coordenador comercial". O Bitrix não tem SDR ativo hoje. | L346; `user.get` ao vivo | Linha 2: "P03 (prospecção)". Linha 3 (Closer): acrescentar "P02 (coordenador distribui a carteira)". |
| I-05 | IMPRECISO | BAIXA | L8 | "33 dossiês" | `sistemas/` tem 32 arquivos e `anexos/` tem 3, total **35** (incluindo Ideias_de_Novos_Sistemas e hermes-promo). | `ls sistemas anexos` | "**35 dossiês (32 de sistemas em `sistemas/` e 3 anexos em `anexos/`: Bitrix24, organograma e auditoria de dados)**". |
| I-06 | IMPRECISO | BAIXA | L138 | "~35 setas do alvo" | O mapa tem **38** setas. A malha de eventos da Parte 7 tem 39. | contagem de `-->` em L90-136: 38 | "**38 setas**". |
| I-07 | IMPRECISO | MÉDIA | L167 | Cita "Zapp Web V3, Evolution_Api_Stack" e remete à "Parte 6". | A Parte 6 não tem ficha desses dois. | `grep "### "` na Parte 6 | Ver L-01: criar as fichas, ou trocar "ver Parte 6" por "sem ficha neste manual (ver Lacunas)". |
| I-08 | IMPRECISO | BAIXA | Parte 4 (4.9, L603), mapa linha 8, L159 | "Estoque e Triagem" | No Bitrix o departamento se chama "**Estoque e Tiragem**" (nome digitado errado no portal). A coordenação se chama "Coordenação - Triagem". | `department.get` ao vivo (ID do departamento: 84) | Manter "Estoque e Triagem" e acrescentar na 8.5: "(no Bitrix está escrito 'Estoque e **Tiragem**', erro de digitação no cadastro)". |
| I-09 | IMPRECISO | MÉDIA | 9.2, P14 e P16 "[REAL] ponta a ponta" × C-01 | O placar marca o crédito como [REAL] ponta a ponta. | O mesmo manual (L4020) chama essa passagem de "incompleta". Precisa de uma regra para decidir. | L4020, L4027-4028 | Ver C-01. Se ficar "única completa", o placar está certo e a L4020 muda. Se ficar "incompleta", P14/P16 viram [PARCIAL]. Recomendação: manter [REAL] e corrigir a L4020. |
| I-10 | IMPRECISO | BAIXA | Parte 5, nomes | "Heloisa Santos" / "Heloísa" / "Heloíza"; Danila como "diretora", "controladoria" e "chefe CP" | No Bitrix ao vivo: **Heloisa Santos — Coordenação - Arte - Criação**; **Danila Silva — Diretora - Financeiro** (chefe de Faturamento/CR, Contas a Pagar e Auditoria/Produtividade/Patrimônio, e membro de RH e DP). | `user.get` ao vivo | Padronizar "Heloisa Santos" e "Danila Silva (Diretora Financeira)" em todo o manual. |
| I-11 | IMPRECISO | MÉDIA | L4041 (C3) × L174 | "hoje 8 sistemas mandam WhatsApp direto" | Igual a C-06. | — | Usar a frase única de C-06. |

### 2.4 Lacunas: sistemas, departamentos e cargos que faltam

| ID | Tipo | Sev. | Onde | O que diz | O que é verdade | Evidência | Correção pronta |
|---|---|---|---|---|---|---|---|
| L-01 | LACUNA | ALTA | Parte 6 | Sem ficha de **Zapp_Web_V3**, **Evolution_Api_Stack**, **Singu_V1** e **promo-site-porto**. | Os quatro estão em `~/projetos`. Zapp_Web_V3 tem último commit em 01/12 e aparece só de passagem (L1269, L3849). A Evolution é o canal real de WhatsApp de todos e aparece 1 vez. **Singu_V1** e **promo-site-porto** (site WordPress, sem git) não aparecem nenhuma vez. | `ls ~/projetos`; `grep -c` no manual: Singu_V1 = 0, promo-site-porto = 0, Evolution_Api_Stack = 1, Zapp_Web_V3 = 0 | Acrescentar no fim da Parte 6 a seção "**6.x Repositórios sem ficha**", com uma linha cada: "Zapp Web V3 — próxima versão do Zapp; papel em relação ao V2: NÃO VERIFICADO. Evolution API Stack — servidor de WhatsApp que todos usam hoje; no ALVO, só o Zapp fala com ele. Singu V1 — versão antiga do Singu; deve ser arquivada depois de conferir que nada roda nela. promo-site-porto — site WordPress (sem controle de versão); papel: NÃO VERIFICADO." |
| L-02 | LACUNA | ALTA | Parte 6 / Parte 9 | O **Painel Financeiro da VPS** (onde a NF e o pagamento reais acontecem hoje) não tem ficha. Na 9.1 ele é o caminho real do pedido. | Aparece 12 vezes no manual, sem ficha nem dono. É o sistema de dinheiro que funciona hoje. | `grep -c "Painel Financeiro"` = 12; Parte 8-B L3984, L3988 | Criar a ficha "**Painel Financeiro (VPS) — sistema em uso hoje, fora dos repositórios**: emite NF (n8n + Bling), registra pagamentos; deve ser substituído pelo Finance V2 na onda 4 (Parte 9.4). Telas, banco e dono: NÃO VERIFICADO." |
| L-03 | LACUNA | MÉDIA | Parte 4 / Parte 5 × Bitrix ao vivo | O manual usa retratos de 2024. Vendedores: "Sirlei, Henrique, Letícia, Andrielle, Gabryelle, Danyelle, Vanessa (2024)". | Bitrix ao vivo (06/12), **9 vendedores com o cargo "Executivo de Vendas"**: Sirlei Mariana, Henrique Silva, Theo Melo, Andriele Santos, Danyelle Paiva, Gabryelly Eduarda, Guilherme França, Vanessa Nunes, mais o Diretor (Joaquim). Leandro (Consultor de Vendas) está em Ex-Colaboradores. **Letícia não está ativa. Theo Melo e Guilherme França não aparecem no manual.** | `user.get` ao vivo, 58 usuários ativos | Na 4.3 e na Parte 5: "Retrato ao vivo do Bitrix em 06/12/2026: Sirlei Mariana, Henrique Silva, Theo Melo, Andriele Santos, Danyelle Paiva, Gabryelly Eduarda, Guilherme França e Vanessa Nunes (Executivos de Vendas)." |
| L-04 | LACUNA | MÉDIA | 4.1, 4.2 e "Diretriz 2026" (L528) | Descreve o SDR e a Inteligência de Dados como departamentos ativos, com "5 times de 2 Closers + 1 SDR". | **Nenhum usuário ativo** está em "Comercial - SDR" nem em "Comercial - Inteligência de Dados". A prospecção hoje é feita por "Gabriel - Tecnologia e Gestão" (cargo "Prospecção de Empresas"). | `user.get` ao vivo | No início da 4.1 e da 4.2: "**HOJE: departamento sem ninguém ativo no Bitrix (06/12/2026); a prospecção é feita por Gabriel (Tecnologia e Gestão). O desenho abaixo é ALVO.**" |
| L-05 | LACUNA | MÉDIA | Parte 5 (cargos) | Faltam cargos que existem hoje. | Bitrix ao vivo: **Coordenação - Triagem** (Thais Oliveira), **Auxiliar - Estoque** (Sandra Costa), **Coordenação - Logística** (Marcus Vinicius, além de Andressa Galvão), **Analista de Logística** (Tiago), **Assistente Administrativo** (Clarkson Gabriel, Financeiro), **Coordenação - Tecnologia e Processos** (Abner Pereira), **Coordenação - Compras** (Amanda Lima), **Analista de Compras** (Engel Oliveira), técnicos e ajudantes de Laser, Serigrafia e DTF, 10 embaladores. Os 4 primeiros nomes não aparecem no manual (`grep` = 0). | `user.get` ao vivo | Acrescentar na Parte 5 a tabela da seção 4.4 deste relatório ("Cargos ativos no Bitrix em 06/12/2026"). |
| L-06 | LACUNA | MÉDIA | Parte 4 | Departamentos do Bitrix sem casa no manual. | "**Auditoria, Gestão de Produtividade e Patrimônio**" (chefe Danila Silva) não aparece com esse nome; o mais próximo é "Financeiro – Controladoria" (#11). Também faltam "Terceirizados - Free Lance" (1 pessoa), "Ex-Colaboradores" e o departamento de teste "[API TEST] Depto Help Desk" (pode ser apagado do Bitrix, com decisão do dono). | `department.get` ao vivo | Na tabela da seção 4.3 deste relatório, ligar "Auditoria, Gestão de Produtividade e Patrimônio → Financeiro – Controladoria (#11)" e marcar Terceirizados e Ex-Colaboradores como "situação do colaborador, não departamento" (vira campo no DP). |
| L-07 | LACUNA | BAIXA | Parte 6 / Parte 8.2 | Usuários-robô do Bitrix sem destino. | Ativos no Bitrix: "Alê" (Chatbot), "LogPromo" (Boot Logística), "Claude Robô" (Automação MCP, 2 contas, uma marcada "descartar"), "Compras01", "Financeiro - Pagamentos", "Suporte Fale Fácil". O manual só cita o bot "Lia". | `user.get` ao vivo | Na 8.2, nova linha: "Usuários-robô do Bitrix (Alê, LogPromo, Claude Robô, contas genéricas Compras01 e Financeiro-Pagamentos) → **Fator X** (robôs de IA) ou desativar no desligamento." |
| L-08 | LACUNA | MÉDIA | Parte 10.2 | Conflitos ainda abertos que não aparecem como pendência. | C-04 (transportadoras), sobreposição Visão × Sentinela, Zapp V2 × Zapp V3 (qual é o produto), destino do Singu V1. | C-04, L-01 | Acrescentar **D-25** (transportadoras; ver C-04) e **D-26**: "Zapp V3 substitui o V2? Recomendação: manter o V2 como dono da comunicação até o V3 ter ficha e plano aprovados." |
| L-09 | LACUNA | BAIXA | Glossário | Faltam termos usados no texto. | Ausentes: Lead, LDR, Webhook, Evolution, n8n, Bling, DANFE, RFM, CBO, AQL, TPM, CIF/FOB, RLS, função (edge function), Dossiê, Ponte, ALVO/HOJE. | Glossário L4145-4173 | Acrescentar, em linguagem simples: "**Lead** — contato interessado que ainda não comprou. **Webhook** — aviso automático que um sistema manda a outro pela internet. **Evolution** — servidor que conecta os números de WhatsApp. **n8n** — ferramenta de automações (robôs) da VPS. **Bling** — sistema que emite a nota fiscal. **DANFE** — versão impressa da NF-e. **RFM** — nota do cliente por recência, frequência e valor de compra. **CBO** — código oficial do cargo. **AQL** — regra de amostragem da inspeção de qualidade. **TPM** — manutenção preventiva das máquinas. **CIF/FOB** — frete pago pelo vendedor / pelo comprador. **RLS** — regra do banco que define quem vê cada linha. **Ponte** — função que copia dados de um sistema para outro (ex.: para o Bitrix). **Dossiê** — relatório técnico de cada sistema na pasta `sistemas/`." |

### 2.5 Marcas de status inconsistentes

| ID | Tipo | Sev. | Onde | O que diz | O que é verdade | Evidência | Correção pronta |
|---|---|---|---|---|---|---|---|
| M-01 | CONTRADIÇÃO | MÉDIA | Legenda (L32) × Parte 6 (L793) × ficha do Fator X × Glossário (L4171) | [REAL] tem 4 definições: "ligado de ponta a ponta" (L32), "existe e está ligado" (L793), "código ligado" (Fator X) e "funciona com evidência" (Glossário). | Precisa de uma definição só. | linhas citadas | Usar a da L32 em todos os lugares. Na L793 e no Glossário: "**[REAL] — existe no código e funciona de ponta a ponta (tela + dados + integração), com prova.**" |
| M-02 | IMPRECISO | MÉDIA | Partes 6 e 7 | Variações fora da legenda: "[REAL] em código", "[REAL] manual", "[REAL] técnico", "[REAL, parado]", "[PARCIAL, contra D1]", "[PLANEJADO]/desligado", "falso", "Inexistente", "Não existe", "nenhuma", "Descartado", "Abandonado"; e na malha de eventos "sim/parcial/não". | Para quem não programa, "[REAL, parado]" contradiz a própria legenda. | busca por `\[REAL[^]]` nas Partes 6 e 7 | Acrescentar à legenda: "**[DESLIGADO]** — existe e funcionava, mas foi desligado de propósito" e "**[DESCARTADO]** — o dono decidiu não fazer". Trocar "[REAL, parado]" por [DESLIGADO]; "Inexistente/Não existe/nenhuma" por [PLANEJADO] ou "—"; "[REAL] em código/técnico" por [PARCIAL]. Na malha de eventos: sim → [REAL], parcial → [PARCIAL], não → [PLANEJADO]. |
| M-03 | IMPRECISO | BAIXA | P13 (L364), P20 | A mesma célula mistura [PARCIAL] e [REAL]. | Um passo deve ter um status (o pior entre as partes). | `grep` em P13/P20 | Status do passo = o pior entre as partes; detalhes entre parênteses. P13 e P20: **[PARCIAL]**. |

### 2.6 Sem prova

| ID | Tipo | Sev. | Onde | O que diz | O que é verdade | Evidência | Correção pronta |
|---|---|---|---|---|---|---|---|
| S-01 | SEM PROVA | BAIXA | L50 | "124 SPAs, 452 funis, 3.263 etapas" | Os números batem com a Parte 8.5 (124 conferidas ao vivo), mas a fonte só aparece na Parte 6/8. | L3951 | Acrescentar na L50: "(auditoria de 27/11/2026, conferida ao vivo em 06/12 — Parte 8.5)". |
| S-02 | SEM PROVA | MÉDIA | L528 | "Diretriz 2026: 5 times de 2 Closers + 1 SDR" | Sem fonte. O Bitrix ao vivo tem 9 vendedores e 0 SDR (L-04). | `user.get` | "Diretriz 2026 (fonte: NÃO VERIFICADO — confirmar com o dono): 5 times de 2 Closers + 1 SDR. Hoje: 8 Executivos de Vendas e nenhum SDR no Bitrix." |
| S-03 | SEM PROVA | BAIXA | L180 | "decisão do dono" sem data nem documento | Toda decisão citada deve apontar para a Parte 10. | — | Trocar por "(decisão do dono, D-02 na Parte 10)". |
| S-04 | SEM PROVA | BAIXA | L1265 | "0 logins" no Zapp | Número de uso real sem dizer a data nem a fonte. | — | Acrescentar "(auditoria do repositório, data X; não consultado no banco)" ou marcar NÃO VERIFICADO. |
| S-05 | SEM PROVA | BAIXA | L3941 | "um script cria negócios a cada 2 s" | A 8.5 ao vivo mostra outra coisa: 75 negócios **alterados** em lote em 06/11, entre 02:42 e 02:45, e nenhum criado. | L3955 | "O plano de desligamento registrava um script criando negócios a cada 2 s; **na conferência ao vivo de 06/12 isso não aparece** (só 75 negócios alterados em lote em 06/11)." |

### 2.7 Legibilidade e estrutura

| ID | Tipo | Sev. | Onde | O que diz | O que é verdade | Evidência | Correção pronta |
|---|---|---|---|---|---|---|---|
| G-01 | MELHORIA | ALTA | Início | Não há sumário com links. | Com 4.177 linhas, o dono não acha nada. | — | Pôr o sumário da seção 4.1 logo depois da L9. |
| G-02 | MELHORIA | ALTA | Parte 3 | A jornada P01-P45 é uma lista em texto e tabelas de 7 colunas. | Não há diagrama da jornada inteira nem índice de passos. | L281-475 | Inserir o diagrama da seção 4.2 no início da Parte 3 e o índice de passos (seção 4.5). |
| G-03 | MELHORIA | MÉDIA | Parte 4 | Não há página-resumo por departamento (sistemas + passos + chefe + gente hoje). | As informações estão espalhadas entre as Partes 3, 4, 5 e 8.5. | — | Usar o modelo da seção 4.6 (um quadro por departamento). |
| G-04 | MELHORIA | MÉDIA | Parte 7 (~750 linhas) | Tabelas de 6 colunas com caminhos de código. | É material técnico; o dono só precisa da malha resumida. | L3104-3858 | Deixar na Parte 7 só a malha de 39 eventos (sim/parcial/não) e mover o restante para `anexos/MATRIZ-DE-INTEGRACOES.md`, com o link "Detalhe técnico: anexo". |
| G-05 | MELHORIA | MÉDIA | Partes 1-5 | Jargão usado antes do Glossário: SPA, funil, RLS, outbox, edge, HMAC, CBO, AQL, TPM, SSOT, ICP, LDR, SDR, CIF/FOB, VP+VG×M. | O Glossário está no fim e incompleto (L-09). | — | Mover o Glossário para logo depois da Legenda (L40) e completá-lo (L-09). |
| G-06 | MELHORIA | BAIXA | Partes 6 e 7 | Cabeçalhos repetidos ("retrato 06/12", "Fonte única: os dossiês") em cada parte. | Mostram que as partes vieram de capítulos colados (como as sobras "Capítulo B" e "seção B"). | E-05, E-06 | Deixar um único aviso de fonte e data no topo e apagar as repetições. |
| G-07 | MELHORIA | BAIXA | Mapa da Parte 1 | 38 setas num só diagrama. | Ilegível para leitura rápida. | L90-136 | Separar em dois mapas: "Cadastros (quem é dono de quê)" e "Caminho do pedido" (o diagrama da seção 4.2). |

---

## 3. O que foi conferido e está correto

- **Bitrix ao vivo (06/12, `department.get`):** **27 departamentos**, igual à 8.5 (L3952). A hierarquia confere: SDR e Inteligência de Dados sob Comercial-Closer; DP sob RH; Contas a Pagar sob Faturamento; Serigrafia, Laser, Tampografia e DTF sob Gravação; existem Ex-Colaboradores, Terceirizados e "[API TEST] Help Desk".
- **Chefes cadastrados (L3953):** batem com o Bitrix ao vivo: Heloisa Santos, Matheus Santos, Danila Silva (Faturamento/CR, Contas a Pagar e Auditoria), Deive Silva, Ana Maria, Gabriel Souza, Wesley e Andressa Galvão. Também confere a lista dos "sem chefe": Comercial, Compras, Estoque, RH, DP, Tecnologia e Manutenção.
- **Números iguais em todas as partes:** 124 SPAs / 452 funis / 3.263 etapas (Partes 1, 6 e 8); ~120 análises de crédito (P16, Parte 6, 9.1); 50 pedidos de teste no Lalamove; Sentinela 483/504; Zapp com 10.089 mensagens e 474 itens parados (Parte 6, 9.6, D-23); Supply com 284 itens presos e XBZ parado desde 04/12 (Parte 6, 8-B, 9.1); Gifts apontando para o banco antigo `rapjswienfhkobhlamxb` (Parte 6, C1); DP com 16 colaboradores; 17 status do item coerentes com o kanban ALVO da 4.3; malha de 39 eventos = 2 + 15 + 22 (Parte 7 e 9.1).
- **CI vermelha (9.6, L4100):** "DP V3 (5), Zapp (6), Loggi (1)" bate com o alerta automático de 06/12 (5 issues [falha-main] no DP, 6 no Zapp, 1 no Loggi).
- **Passos citados:** todos os P citados estão entre P01 e P45 ou são o P32b; nenhum passo inexistente.
- **Partes citadas:** todas as "Parte N" citadas existem (1 a 10, 2.6, 9.4); a exceção é "Capítulo B / seção B" (E-05, E-06).
- **Placar 9.2 × Parte 3:** P07, P14 e P16 [REAL]; P10 [QUEBRADA]; P02 e P36 [PARCIAL]; P15 [PLANEJADO]. Os status da Parte 3 batem com o placar (salvo a mistura de P20 e P13, M-03).
- **Decisões da Parte 10:** D-05 (Sales Machine → Champions) bate com o plano D21 (`sistemas/Sales_Machine_V1.md:41`); D-06 bate com o plano D6 (L452); D-08 (painel) e D-14 (purga de 730 dias) são as decisões que as L3993 e L4096 citam.
- **Alertas de segurança:** a 8.5 e a 9.6 descrevem os segredos sem copiar valores (correto).

---

## 4. Estrutura proposta e blocos prontos para colar

### 4.1 Sumário (inserir depois da L9)

```markdown
## Sumário

1. [Como ler e legenda](#como-ler-este-manual)
2. [Glossário](#glossário) — palavras técnicas explicadas
3. [Parte 1 — O ecossistema em uma página](#parte-1--o-ecossistema-em-uma-página)
4. [Parte 2 — Fontes da verdade](#parte-2--fontes-da-verdade-de-onde-vem-cada-informação-sem-duplicar)
5. [Parte 3 — Jornada do pedido (46 passos)](#parte-3--a-jornada-do-pedido-linha-do-tempo-mestre) · [Índice de passos](#índice-de-passos)
6. [Parte 4 — Departamentos (uma página cada)](#parte-4--linha-do-tempo-por-departamento)
7. [Parte 5 — Cargos e colaboradores](#parte-5--linha-do-tempo-por-colaborador-cargo)
8. [Parte 6 — Ficha de cada sistema](#parte-6--catálogo-de-sistemas)
9. [Parte 7 — Conexões entre sistemas (resumo)](#parte-7--matriz-de-integrações)
10. [Parte 8 — Saída do Bitrix24](#parte-8--bitrix24-o-que-o-dono-desenhou-e-quem-herda-cada-peça) · [8-B — Automações do n8n](#parte-8-b--as-automações-do-n8n-que-ainda-sustentam-o-processo)
11. [Parte 9 — Estado real e plano em ondas](#parte-9--estado-real-hoje-o-que-falta-conectar-e-o-plano-em-ondas)
12. [Parte 10 — Decisões do dono](#parte-10--decisões-que-só-o-dono-pode-tomar)
```

### 4.2 Diagrama da jornada completa (inserir no início da Parte 3)

```mermaid
flowchart LR
  subgraph F0["0 Captação (RV)"]
    P01["P01 Achar empresa<br/>Lux→Singu"] --> P02["P02 Carteira<br/>Singu"] --> P03["P03-P05 Contato/lead<br/>Singu·Hello·Zapp"]
  end
  subgraph F1["1 Orçamento (RV)"]
    P06["P06 Oportunidade<br/>Champions"] --> P07["P07 Montar<br/>Gifts"] --> P08["P08-P09 Layout<br/>Design"] --> P10["P10-P11 Proposta<br/>Gifts→Champions→Zapp"] --> P12["P12-P13 Follow-up/aprovação<br/>Champions"]
  end
  subgraph F2["2 Pedido (RV)"]
    P14["P14 Converter<br/>Champions"] --> P16["P16 Crédito<br/>Finance"] --> P17["P17 Formalizar<br/>Champions"] --> P18["P18 Itens<br/>Champions"] --> P19["P19 Sinal<br/>Finance"]
  end
  subgraph F3["3 O.S. e compra (RV)"]
    P20["P20 O.S.<br/>Design"] --> P21["P21-P22 Comprar<br/>Supply"] --> P23["P23 Pagar fornecedor<br/>Finance"] --> P24["P24-P25 Acompanhar<br/>Supply"]
  end
  subgraph F4["4 Frete de entrada"]
    P26["P26-P27 Coleta<br/>Loggi·Lalamove"]
  end
  subgraph F5["5 Operação (SP)"]
    P28["P28 Receber<br/>Estoki"] --> P29["P29-P30 Triar<br/>Estoki"] --> P31["P31-P32b Gravar<br/>Fast"] --> P33["P33 Manusear<br/>Fast"] --> P34["P34 Romaneio<br/>Estoki"]
  end
  subgraph F6["6 Faturar e expedir"]
    P35["P35 Frete<br/>Loggi"] --> P36["P36 NF/boleto<br/>Finance"] --> P37["P37 Despachar<br/>Estoki"] --> P38["P38-P39 Entregar<br/>Loggi"]
  end
  subgraph F7["7 Depois da entrega"]
    P40["P40 Receber<br/>Finance"] --> P42["P42-P44 Pós-venda<br/>Champions"] --> P45["P45 Recompra/rodízio<br/>Singu"]
  end
  F0 --> F1 --> F2 --> F3 --> F4 --> F5 --> F6 --> F7
```

### 4.3 Tabela "Bitrix hoje (27) × taxonomia 2026 (23)" (inserir na Parte 4, depois do mapa)

| Departamento no Bitrix (ao vivo, 06/12/2026) | Subordinado a | Chefe no Bitrix | Pessoas ativas | Corresponde na taxonomia 2026 (mapa da Parte 4) |
|---|---|---|---|---|
| Promo Brindes | — | — | 4 (diretor, prospecção, bots) | (raiz) / Diretoria |
| Comercial - Closer | Promo Brindes | — | 10 | #3 Comercial – Closer |
| Comercial - SDR (Prospecção) | Comercial - Closer | — | **0** | #2 Comercial – SDR |
| Comercial - Inteligência de Dados | Comercial - Closer | — | **0** | #1 Comercial – Inteligência de Dados |
| Arte - Criação (Design) | Promo Brindes | Heloisa Santos | 2 | #4 Artes – Criação |
| Arte - Final (Fechamento de O.S) | Promo Brindes | Matheus Santos | 1 | #5 Artes – Fechamento de O.S. |
| Compras | Promo Brindes | — | 3 | #6 Compras |
| Logística | Promo Brindes | Andressa Galvão | 3 | #7 Compras – Logística **e** #15 Logística – Entrega |
| Estoque e Tiragem (sic) | Promo Brindes | — | 2 | #8 Estoque e Triagem |
| Expedição - Entrada | Promo Brindes | Gabriel Souza | 3 | #9 Expedição – Recebimento |
| Expedição - Saída | Promo Brindes | Wesley | 3 | #10 Expedição – Saída |
| Auditoria, Gestão de Produtividade e Patrimônio | Promo Brindes | Danila Silva | 1 | #11 Financeiro – Controladoria |
| Financeiro - Contas a Pagar | Fin. - Faturamento e CR | Danila Silva | 2 | #12 Financeiro – Contas a Pagar |
| Financeiro - Faturamento e Contas a Receber | Promo Brindes | Danila Silva | 4 | #13 Financeiro – Faturamento e CR |
| Gravação | Promo Brindes | Deive Silva | 2 | #14 Gravação |
| Serigrafia / Laser / Tampografia / Dtf | Gravação | — | 2 / 3 / 0 / 1 | #14 Gravação (técnicas) |
| Manuseio e Embalagem | Promo Brindes | Ana Maria | 11 | #16 Manuseio e Embalagem |
| Departamento Pessoal | RH | — | 1 | #18 Departamento Pessoal |
| Recursos Humanos (Gestão de Talentos) | Promo Brindes | — | 1 | #19 RH – Gestão de Talentos |
| Tecnologia e Processos | Promo Brindes | — | 7 (inclui robôs) | #20 Tecnologia e Sistemas |
| Manutenção, Conservação e Limpeza | Promo Brindes | — | 0 | #21 Manutenção **e** #22 Limpeza |
| Terceirizados - Free Lance | Promo Brindes | — | 1 | situação do colaborador (campo no DP) |
| Ex-Colaboradores | Promo Brindes | — | 2 | situação do colaborador (campo no DP) |
| [API TEST] Depto Help Desk | Promo Brindes | — | 0 | teste — sem correspondência |
| — (não existe no Bitrix) | | | | #17 Marketing, #23 Importação, Diretoria |

Nota: uma pessoa pode estar em mais de um departamento no Bitrix (por exemplo, Danila Silva está em 5 e Gabriel Souza/Wesley estão em Entrada e Saída). Por isso, a soma das pessoas por departamento é maior que os 58 usuários ativos.

### 4.4 Cargos ativos no Bitrix em 06/12/2026 (inserir na Parte 5; só nome e cargo)

| Departamento | Cargo (como está no Bitrix) | Pessoas |
|---|---|---|
| Comercial - Closer | Executivo de Vendas | Sirlei Mariana, Henrique Silva, Theo Melo, Andriele Santos, Danyelle Paiva, Gabryelly Eduarda, Guilherme França, Vanessa Nunes |
| Comercial / raiz | Diretor | Joaquim |
| Arte - Criação | Coordenação - Arte - Criação; Designer | Heloisa Santos; Camile Araújo |
| Arte - Final | Coordenação - Arte - Final | Matheus Santos |
| Compras | Coordenação - Compras; Analista de Compras | Amanda Lima; Engel Oliveira |
| Logística | Coordenação - Logística (2); Analista de Logística | Andressa Galvão, Marcus Vinicius; Tiago |
| Estoque e Triagem | Coordenação - Triagem; Auxiliar - Estoque | Thais Oliveira; Sandra Costa |
| Expedição | Coordenação - Expedição - Entrada; Coordenação - Expedição; Ajudante - Carga e Descarga | Gabriel Souza; Wesley; Joabe Soares |
| Financeiro | Diretora - Financeiro; Analista Financeiro; Assistente Administrativo | Danila Silva; Larissa Silva; Clarkson Gabriel |
| Gravação | Coordenação - Gravação; Técnico Serigrafia / Técnico - Serigrafia / Gravação | Deive Silva; Wellington Matoso de Moura, Camila, Roberto Fernando de Jesus |
| Laser / DTF | Técnico - Laser; Ajudante - Laser; Ajudante - Dtf | Lucas Nascimento; Giselia Guerrazzi, Brian Lopes; Kethelly Santos |
| Manuseio e Embalagem | Coordenação - Manuseio e Embalagem; Embalador a Mão (10) | Ana Maria; Karina Gonçalves, Luciana Souza, Maria Tania Ferreira, Gisely Lourenço, Eliana Portilio, Fabiana Rodrigues, Cassia Ferreira, Lais Rodrigues, Ana Paula Moraes, Paula Santos |
| Tecnologia e Processos | Coordenação - Tecnologia e Processos; Prospecção de Empresas; (sem cargo) | Abner Pereira; Gabriel (Tecnologia e Gestão); Murilo |
| Terceirizados | (sem cargo) | Gabriel Mattozo |
| Contas-robô / genéricas | Chatbot; Boot Logística; Automação (MCP); sem cargo | Alê; LogPromo; Claude Robô (2); Compras01, Financeiro - Pagamentos, Suporte Fale Fácil, Departamento - Tecnologia |

### 4.5 Índice de passos (inserir no início da Parte 3)

| Passo | O quê | Departamento | Sistema (ALVO) | Situação hoje |
|---|---|---|---|---|
| P01 | Achar e cadastrar a empresa | Comercial – Inteligência | Lux → Singu | [PLANEJADO] |
| P02 | Distribuir carteira | Coordenação comercial | Singu | [PARCIAL] |
| P03–P05 | Prospectar, lead, primeiro contato | SDR / Closer | Singu · Hello · Zapp | [PARCIAL] |
| P06 | Oportunidade | Closer | Champions | [PARCIAL] |
| P07 | Montar orçamento | Closer | Gifts | [REAL] |
| P08–P09 | Layout / mockup | Artes – Criação | Design | [PLANEJADO] |
| P10 | Proposta pronta | Closer | Gifts → Champions | [QUEBRADA] |
| P11–P13 | Enviar, follow-up, aprovação | Closer | Champions + Zapp | [PARCIAL] |
| P14 | Converter em pedido | Closer | Champions | [REAL] |
| P15 | Validar cadastro | Closer | Champions lendo Singu | [PLANEJADO] |
| P16 | Crédito | Fin. – Contas a Receber | Finance | [REAL] |
| P17 | Formalizar com o cliente | Closer | Champions | [PLANEJADO] |
| P18 | Separar itens | Closer | Champions | [PARCIAL] |
| P19 | Sinal / 1ª cobrança | Fin. – Faturamento | Finance | [PLANEJADO] |
| P20 | Fechar O.S. | Artes – Fechamento | Design | [PARCIAL] |
| P21–P22 | Cotar e comprar | Compras | Supply | [PARCIAL] |
| P23 | Pagar fornecedor | Fin. – Contas a Pagar | Finance | [PLANEJADO] |
| P24–P25 | Acompanhar fornecedor | Compras | Supply | [PARCIAL] / [PLANEJADO] |
| P26–P27 | Coleta / frete de entrada | Logística | Loggi · Lalamove | [PARCIAL] |
| P28 | Receber em SP | Expedição – Entrada | Estoki | [PARCIAL] |
| P29–P30 | Triagem / qualidade | Estoque e Triagem | Estoki | [PARCIAL] |
| P31–P32 | Gravar | Gravação | Fast | [PARCIAL] |
| P32b | Gravação externa | Compras | Supply | [PLANEJADO] |
| P33 | Manusear e embalar | Manuseio | Fast | [PARCIAL] |
| P34 | Romaneio | Expedição – Saída | Estoki | [PARCIAL] |
| P35 | Frete de saída | Logística | Loggi | [PARCIAL] |
| P36 | NF e boleto | Fin. – Faturamento | Finance (hoje: Painel da VPS + Bling) | [PARCIAL] |
| P37 | Despachar | Expedição – Saída | Estoki | [PARCIAL] |
| P38–P39 | Transporte e entrega | Logística | Loggi | [PARCIAL] |
| P40 | Receber do cliente | Fin. – Contas a Receber | Finance | [PARCIAL] |
| P41 | Auditoria / fechamento | Fin. – Controladoria | Finance | [PLANEJADO] |
| P42–P44 | Pós-venda | Closer | Champions | [PARCIAL] |
| P45 | Recompra / rodízio | Coordenação comercial | Singu | [PLANEJADO] |

(Situação copiada do placar 9.2. Se algum status mudar, mudar aqui e lá.)

### 4.6 Modelo de página-resumo por departamento (repetir para cada um na Parte 4)

```markdown
### Logística (RV)
| | |
|---|---|
| **Chefe (Bitrix, 06/12/2026)** | Andressa Galvão — Coordenação - Logística |
| **Equipe hoje** | Marcus Vinicius (Coordenação), Tiago (Analista de Logística) |
| **Sistema principal (ALVO)** | Loggi Flow V2 — chama o Lalamove para corridas na Grande SP |
| **Passos que faz** | P26–P27 (coleta no fornecedor), P35 (frete de saída), P38–P39 (entrega) |
| **Recebe de** | Supply (coleta autorizada), Estoki (romaneio pronto), Finance (NF) |
| **Entrega para** | Estoki (material a caminho), Champions (status), Zapp (aviso ao cliente) |
| **Situação hoje** | [PARCIAL] — cotação e rastreio rodam no n8n e no Bitrix; Loggi e Lalamove não se falam |
| **Decisões pendentes** | D-12 (Lalamove × transportadora), D-13 (limite sem aprovação) |
```

### 4.7 Ordem proposta das partes

1. Capa → **Sumário** (4.1) → Como ler + **Legenda única** (M-01/M-02) → **Glossário** completo (L-09).
2. Parte 1 em uma página, com **um número só de integrações** (C-01) e o mapa dividido em dois (G-07).
3. Parte 2 (fontes da verdade), com a nota sobre os números de produto (I-02).
4. Parte 3: **diagrama** (4.2) + **índice de passos** (4.5) + tabela detalhada.
5. Parte 4: **tabela Bitrix × taxonomia** (4.3) + **uma página por departamento** (4.6).
6. Parte 5: **cargos ao vivo** (4.4) + retrato histórico.
7. Parte 6: fichas + "Repositórios sem ficha" (L-01) + ficha do Painel Financeiro da VPS (L-02).
8. Parte 7 reduzida à malha de eventos; o detalhe técnico vai para um anexo (G-04).
9. Partes 8 / 8-B / 9 sem mudança de estrutura (só as correções acima).
10. Parte 10 com códigos **DD-xx** (E-01) e as novas pendências D-25/D-26 (L-08).

---

## 5. Fontes lidas

- `~/projetos/_tmp/claude/manual/validacao/BRIEF-VALIDACAO.md`.
- `~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md`, L1-4177 (inteiro).
- Lista das pastas `~/projetos/_docs/ECOSSISTEMA/sistemas/` (32 arquivos) e `anexos/` (3 arquivos). Verificação automática de links `sistemas/…` e `anexos/…` e das referências P, Parte e D/D- (com `grep`).
- Trechos de dossiês para conferir decisões: `anexos/BITRIX24-LINHA-DO-TEMPO.md:5,21` (D13 = plano de desligamento), `sistemas/Loggi_Flow_V2.md:58,425` (conflito D34), `sistemas/Lalamove_V2.md:56,575`, `sistemas/Promo_Supply_V2.md:302` (D12), `sistemas/Fuxico_V2.md:26,50` (D8), `sistemas/Sales_Machine_V1.md:41` (D21), `sistemas/Task_Gifts_V2.md:50,58` (D24).
- `ls ~/projetos` e `git remote`/`git log -1` de Singu_V1, Zapp_Web_V3 e Evolution_Api_Stack. promo-site-porto e mcphub não têm git.
- **Bitrix24 ao vivo (06/12/2026, só leitura)** via `validacao/bx-leitura.sh`: `tools/list`, `b24_call department.get` (27 departamentos) e `b24_call user.get {ACTIVE:true}` (58 usuários ativos; só nome, cargo e departamento foram usados). Respostas brutas em `~/projetos/_tmp/claude/manual/validacao/bx/` (`dept.json`, `users_*.json`).
- Alerta automático de CI desta sessão (issues [falha-main] de DP V3, Zapp e Loggi), usado só para conferir a 9.6.
- **Não usado:** banco de produção, n8n e servidor `\\192.168.1.200` (não foram necessários para a consistência). Nenhum segredo foi copiado.
