# C9-B — Documentos dentro dos zips do servidor (fatia B, os 65)

- **Fatia:** C9-B (ids `C9-B-NN`). 65 documentos de `~/projetos/_tmp/claude/manual/validacao/c9-zip/ext2-ler/`, tirados de zips do servidor `\\192.168.1.200\Gestão\40 - SISTEMAS` que não estão no Acervo-IA nem na C9-A (índice em `INDICE.tsv`).
- **Data:** 08/12/2026.
- **Modo:** só leitura. Nada foi alterado fora deste arquivo.
- **Como li:** 4 grupos por assunto (H1 a H4), cada um lido por um leitor com o mesmo roteiro. As 28 planilhas de Ordens de Compra (HTML de 1 a 6 MB) e os JSON grandes foram lidos **só pela estrutura**, com parser local: cabeçalhos, valores distintos de status e tipo, e contagens. Nenhum fornecedor, cliente, valor de pedido, número de pedido ou nome de pessoa foi copiado; pessoas só por cargo. Cada fato foi comparado por `grep` com o manual 1.5, `sistemas/`, `capitulos/`, `anexos/`, `fontes/`, `c5-partes/` e com a C9-A (nenhum achado da C9-A foi repetido).
- **Conclusão curta:** o que é novo aqui são **números da operação real**, que o manual ainda não tinha: volume, prazos, sobras e rede de gravadoras das Ordens de Compra de 2024–2025, e o histórico de 7.740 corridas da Lalamove. Também saíram dois fatos que mudam o manual: a operação da Lalamove acontecia quase toda fora do Bitrix (C9-B-13), e a malha da Rodonaves não cobre o Nordeste (C9-B-09). Os 10 scripts de plano e os arquivos "Claude + Bitrix24" não trouxeram nada novo.

## 1. Tabela-resumo

| Métrica | Valor |
|---|---|
| Arquivos na fatia | 65 |
| Lidos inteiros | 18 (003, 011, 088, 090, 105, 121, 017, 042 e os 10 scripts de `planos-por-repositorio`) |
| Lidos por estrutura (cabeçalhos, valores distintos, contagens) | 47 (as 28 Ordens de Compra, 9 arquivos de transportadoras terceirizadas, 089, 093, 095–099, 101, 106 e 035) |
| Duplicatas (md5 idêntico) dentro da fatia | 0. Variantes comparadas sem reler: 089 é o 090 em HTML; 088 é um recorte do 090; 093 junta 095–099 nó por nó. Sete arquivos de transportadoras (002, 003, 004, 007, 008, 011, 012) têm md5 igual a cópias do servidor já lidas pela COB-C3 |
| Excluídos | 0. Nenhum documento pessoal ou jurídico. Dados pessoais de terceiros (motoristas, solicitantes, gestores de franquia, sócios, chaves PIX, comprovantes) ficaram sem cópia |
| Achados | 16 (C9-B-01 a C9-B-16) |

Por grupo: H1 = 28 Ordens de Compra 2024 (043–056) e 2025 (057–075); H2 = levantamento de transportadoras terceirizadas e parceiras da Rodonaves (002–013); H3 = APIs "Turbo 2026" da Lalamove (088–101) e "Claude + Bitrix24" (105, 106, 121); H4 = `planos-por-repositorio` (655–675), proposta do n8n (017), estoque SPOT (035) e "Produtos - Bitrix24" (042).

## 2. Achados em uma linha

| Id | Tipo | Assunto |
|---|---|---|
| C9-B-01 | COMPLEMENTO | Como era a planilha de Ordens de Compra (aba de produto e aba de gravação por mês, 2 filtros) e o que mudou de 2024 para 2025; sem coluna de aprovador |
| C9-B-02 | COMPLEMENTO | Volume real: 250–400 itens e 130–200 pedidos por mês; itens de evento chegaram a ~2/3 em mai–jul/2025 |
| C9-B-03 | COMPLEMENTO | Os 7 (2024) e 11 (2025) status antigos da OC, com de-para para o kanban do Supply |
| C9-B-04 | DIV. HISTÓRICA + COMPLEMENTO | Em 2025 a OC virou a fila de pagamento ao fornecedor (prioridade, aguardando → pagando → pago); vale a DD-43 |
| C9-B-05 | COMPLEMENTO | Sobra comprada de verdade: ~+5% em 2024, ~+2% em 2025; confirma a regra de +2% (DD-44) |
| C9-B-06 | COMPLEMENTO | Prazos medidos: venda → entrega em ~15 dias corridos; gravadora externa em ~3 dias úteis |
| C9-B-07 | COMPLEMENTO | Rede real de gravação: 70–90 prestadores por ano; as 9 da matriz fazem ~44%; ranking de técnicas; "In Mold Label" sem ficha |
| C9-B-08 | COMPLEMENTO (baixo) | No código do pedido, o prefixo é da carteira, não do vendedor; a sequência não zera no ano |
| C9-B-09 | COMPLEMENTO | Rodonaves: 328 unidades em 14 UFs, nada no Nordeste; "Rodonaves primeiro" precisa da consulta de malha por CEP |
| C9-B-10 | COMPLEMENTO | Rodonaves: 2 de cada 3 unidades são franquias; o rastreio deve mostrar qual unidade está com a carga |
| C9-B-11 | COMPLEMENTO | Os "próximos passos" do relatório de terceiros (abr/2026) são proposta de agente, não regra |
| C9-B-12 | NOVO | Uso real da Lalamove (set/2024 a mar/2026): 7.740 corridas, ~400 por mês, R$ 536 mil |
| C9-B-13 | CONTRADIÇÃO | A operação real da Lalamove não passava pelo Bitrix: ≥ 89% das corridas foram pedidas direto no portal |
| C9-B-14 | COMPLEMENTO | Dados para a DEC-11 e a Q59: o "motorista novato" precisa ser contado na Lalamove, não nas corridas da Promo |
| C9-B-15 | COMPLEMENTO | O "grupo de material" do produto liga três regras do manual (sobra +3%, frágil, Total Express), e o manual não diz de onde vem |
| C9-B-16 | COMPLEMENTO (decisão do dono) | O rodapé da proposta do n8n tinha o CNPJ de uma empresa fixa; com 3 emissoras, o manual não diz qual aparece |

Mapa dos ids dos leitores para os ids finais: H1-01..08→01..08; H2-01..03→09..11; H3-01..03→12..14; H4-01..02→15..16.

**Recomendação de segurança (sem valor copiado):** trocar a chave e o segredo de produção da Lalamove e a chave do serviço de geocodificação (089, 090, 093, 095–099) e o webhook de entrada do Bitrix (042). Caminhos no §5.


## 3. Lista arquivo a arquivo

### H1

Leitura só por estrutura: parser `python3 -I` com `html.parser` (`/tmp/claude-1000/s/173123282705/scratchpad/bin/h1_parse.py`, `h1_hdr.py`, `h1_vals.py`, `h1_qtd.py`, `h1_dt.py`, `h1_misc.py`). Nenhum HTML foi lido inteiro. Saíram só cabeçalhos, valores distintos de colunas de status/etapa/tipo e contagens. Nenhum nome de fornecedor, cliente, pessoa, valor de pedido, número de pedido ou link foi copiado.

Os HTML são de uma linha só; por isso a "fonte" cita o arquivo, a aba e a coluna, não a linha.

COB-C1 já tinha lido "Ordens de Compra - 2025" só pelo cabeçalho de 2 abas (C1-D-04, entrou no manual na linha 5854, item 9). A versão 2024 (zip de `Promo Supply\Compras\Resíduos a Processar 2024\19-09-2024`) não tinha sido lida. Os achados abaixo vão além do cabeçalho.

| Nº | Caminho no zip | Como foi lido | Achado |
|---|---|---|---|
| 043 | Ordens de Compra - 2024.zip › Abril.html | por estrutura (parser) | C9-B-01, C9-B-02, C9-B-03, C9-B-04, C9-B-05, C9-B-08 |
| 044 | 2024 › Gravação-Abril.html | por estrutura | C9-B-01, C9-B-05, C9-B-07 |
| 045 | 2024 › Maio.html | por estrutura | C9-B-01, C9-B-02, C9-B-03, C9-B-04, C9-B-05 |
| 047 | 2024 › Junho.html | por estrutura | C9-B-02, C9-B-03, C9-B-04, C9-B-05 |
| 048 | 2024 › Gravação-Junho.html | por estrutura | C9-B-04, C9-B-05, C9-B-06, C9-B-07 |
| 049 | 2024 › Julho.html | por estrutura | C9-B-02, C9-B-03, C9-B-04, C9-B-05, C9-B-06 |
| 050 | 2024 › Gravação-Julho.html | por estrutura | C9-B-05, C9-B-06, C9-B-07 |
| 051 | 2024 › Agosto.html | por estrutura | C9-B-02, C9-B-03, C9-B-04, C9-B-05 |
| 052 | 2024 › Gravação-Agosto.html | por estrutura | C9-B-05, C9-B-07 |
| 053 | 2024 › Setembro.html | por estrutura (aba parcial: o zip é de 19/09/2024) | C9-B-02, C9-B-05 |
| 054 | 2024 › Gravação-Setembro.html | por estrutura | C9-B-04, C9-B-05, C9-B-07 |
| 055 | 2024 › Filtro-Compras.html | por estrutura | C9-B-01 |
| 056 | 2024 › Filtro-Gravação.html | por estrutura | C9-B-01, C9-B-05, C9-B-07 |
| 057 | Ordens de Compra - 2025.zip › Janeiro.html | por estrutura (só 12 itens preenchidos) | C9-B-01, C9-B-08 |
| 058 | 2025 › Gravação-Janeiro.html | por estrutura | C9-B-05, C9-B-06, C9-B-07 |
| 059 | 2025 › Fevereiro.html | por estrutura | C9-B-02, C9-B-03, C9-B-04 |
| 060 | 2025 › Gravação-Março.html | por estrutura | C9-B-04, C9-B-05, C9-B-06, C9-B-07 |
| 062 | 2025 › Março.html | por estrutura | C9-B-02, C9-B-03, C9-B-04, C9-B-06 |
| 063 | 2025 › Abril.html | por estrutura | C9-B-02, C9-B-03, C9-B-04, C9-B-08 |
| 064 | 2025 › Gravação-Abril.html | por estrutura | C9-B-04, C9-B-05, C9-B-06, C9-B-07 |
| 065 | 2025 › Maio.html | por estrutura | C9-B-02, C9-B-03, C9-B-04 |
| 066 | 2025 › Gravação-Maio.html | por estrutura | C9-B-04, C9-B-05, C9-B-07 |
| 067 | 2025 › Junho.html | por estrutura | C9-B-02, C9-B-03, C9-B-04, C9-B-05, C9-B-06, C9-B-08 |
| 068 | 2025 › Gravação-Junho.html | por estrutura | C9-B-04, C9-B-05, C9-B-06, C9-B-07 |
| 069 | 2025 › Julho.html | por estrutura | C9-B-02, C9-B-03, C9-B-04, C9-B-08 |
| 070 | 2025 › Gravação-Julho.html | por estrutura | C9-B-04, C9-B-05, C9-B-06, C9-B-07 |
| 074 | 2025 › Filtro-Compras.html | por estrutura | C9-B-01, C9-B-03 |
| 075 | 2025 › Filtro-Compras-Old.html | por estrutura (comparada com 074 por colunas e status) | C9-B-01, C9-B-03 |

Totais: 28 arquivos, 0 inteiro, 28 por estrutura, 0 duplicata (md5 conferido: nenhum repetido), 0 excluído.

### H2

Pasta: `/home/joaquim_ataides/projetos/_tmp/claude/manual/validacao/c9-zip/ext2-ler/`. Origem no servidor: `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\` (zips `files.zip`, `files (1).zip`, `files1.zip`).

**Por que o levantamento existe (resposta à pergunta do brief):** foi feito por agentes em 29/04/2026, varrendo os códigos de unidade 1–1000 de um serviço não documentado do site da Rodonaves a partir do container de produção `dlq-inspector` (011.md:5; 003.md:5-30). Objetivos escritos nos próprios relatórios: (1) saber **quem opera cada trecho de redespacho** — o código da unidade aparece no rastreio e leva ao CNPJ de quem a opera (003.md:417-418); (2) **conferir a situação dos parceiros** na Receita e no RNTRC (011.md:9-48). Não há decisão do dono pedindo o levantamento. O manual já tem: os números (222 unidades/193 empresas, 4 irregulares, 24 sem RNTRC — COB-C3 C3-D03, `MANUAL:825`), a conferência de Receita/RNTRC na homologação (`MANUAL:825`, `:6138`), a varredura e os dados de 211 gestores enviados a site público (FA-08 d, `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md:91`; K4-F1-03 `fontes/conversas/k4/PARCIAL-F1.md:29`), a raspagem/contorno de bloqueio (FA-08, `MANUAL:2866`). Não repito nada disso. A C9-A não tratou deste tema (`c9-partes/C9-A.md` §2).

Observação de números (não vira achado, o número não está no texto principal do manual): os "222 terceirizados" do relatório executivo incluem 4 unidades "EXP" que são **próprias** da Rodonaves (012.csv, coluna UnitType: FRQ 218, EXP 4). Na base bruta (010.json) há **218 unidades de franquia (203 ativas)** em 328.

- 002 (`files (1).zip` · `Terceirizados_Rodonaves.xlsx`) → por estrutura via `002.conv.txt` (abas Resumo, Terceiros, Por UF, Próprios Rodonaves, Unidades Detalhadas); md5 idêntico ao nº 167 já lido pela COB-C3 → apoio a C9-B-09/C9-B-10, sem achado próprio.
- 003 (`files (1).zip` · `RELATORIO_TERCEIROS_RODONAVES.md`) → inteiro; md5 idêntico ao nº 166 da COB-C3 → **C9-B-10** (§8.4 código da unidade → CNPJ; §7.2 operador dos centros de transferência).
- 004 (`files (1).zip` · `rte_terceiros.csv`) → por estrutura (206 empresas × 9 colunas: CNPJ, razão social, grupo, tipo de unidade, ID de transportador, nº de unidades, UF, cidades, códigos); md5 idêntico ao nº 173 da COB-C3 → nada novo.
- 005 (`files (1).zip` · `rte_terceiros_completo.json`) → por estrutura (metadados + 206 terceiros + 33 CNPJs próprios, cada um com lista de unidades) → nada novo (mesmo conteúdo do 003 em JSON).
- 007 (`files.zip` · `terceirizados_rodonaves.csv`) → por estrutura (222 linhas × 26 colunas: código, tipo, grupo, CNPJ, marca, início do contrato, endereço, IBGE, gestor com nome/função/CPF/e-mail/telefones); md5 idêntico ao nº 170 da COB-C3; contém dados pessoais (não copiados) → nada novo.
- 008 (`files.zip` · `parceiros_rodonaves_completo.csv`) → por estrutura (328 linhas × 28 colunas; inclui `IsActive`, `IsCTCRedispatch`, `PartnerUnit`); md5 idêntico ao nº 169 da COB-C3; dados pessoais (não copiados) → apoio a C9-B-09/C9-B-10.
- 009 (`files.zip` · `empresas_terceirizadas.json`) → por estrutura (193 empresas → unidades, 211 gestores com nome/CPF/e-mail/telefones/função, contatos vazios) → nada novo (é a lista dos 211 gestores da FA-08 d).
- 010 (`files.zip` · `dados_brutos_completos.json`, 964 KB) → por estrutura com `python3 -I` (328 unidades; tipos FRQ 218, FIL 52, CTC 39, PES 6, CLT 5, EXP 4, MAT 2, ETP 2; 29 inativas; coleta expressa 170 e entrega expressa 207; contagem por UF) → **C9-B-09**, **C9-B-10**.
- 011 (`files1.zip` · `RELATORIO_EXECUTIVO_v2.md`) → inteiro; md5 idêntico ao nº 178 da COB-C3 → **C9-B-11** (§5 próximos passos).
- 012 (`files1.zip` · `PARCEIROS_RODONAVES_ULTIMATE.csv`) → por estrutura (222 × 49 colunas: unidade + gestor + 17 da Receita + 9 do RNTRC + 4 alertas); md5 idêntico ao nº 177 da COB-C3; dados pessoais e quadro de sócios (não copiados) → nada novo (alertas já em C3-D03).
- 013 (`files1.zip` · `EMPRESAS_TERCEIRIZADAS_ULTIMATE.json`, 758 KB) → por estrutura (193 empresas: unidades, gestores, resposta inteira da Receita com 261 sócios, RNTRC) → nada novo (cruzamento com sócios já em K4-F1-03).

Contagem: 2 inteiros (003, 011), 9 por estrutura (002, 004, 005, 007, 008, 009, 010, 012, 013), 0 duplicatas md5 dentro do grupo (7 arquivos são idênticos por md5 a cópias do servidor já lidas pela COB-C3 nº 166/167/169/170/173/177/178 — conferido), 0 excluídos.

### H3

Leitor: ajudante H3 · 08/12/2026 · só leitura. Scripts de contagem em `/tmp/claude-1000/s/173123282705/scratchpad/bin/` (`n8n_struct.py`, `n8n_code.py`, `hist2.py`, `hist3.py`, `hist4.py`, `hist5.py`).

**"Turbo 2026" não é plano novo.** É só o nome da pasta de estudos de API de mar/2026 (`_Geral\APIs - Turbo 2026\…`). No manual atual, `grep -rni "turbo"` não acha nada fora de `versoes/` e de caminhos de fonte em `fontes/COB-C3.md` (pastas "Turbo Master - 02" da SPOT e "Minha Xbz - Ruiz - Api - Turbo"). Nenhuma decisão ou plano chamado "Turbo".

- 088 (`files (1).zip` · `lalamove_suplemento_v2.docx`) → inteiro (`088.conv.txt`, 59 linhas). É só a seção 8 (POP+POD) do 090 → nada novo.
- 089 (`files (1).zip` · `lalamove_suplemento_v2.html`) → por estrutura (texto extraído, 1.012 linhas) e comparado com o 090 por 17 termos-chave (números da análise, funis, ids de veículo, eventos, segredos): mesma contagem nos dois. É o 090 em HTML → apoio a C9-B-12; tem segredo.
- 090 (`files (1).zip` · `lalamove_suplemento_v2.md`, 09/03/2026) → inteiro (771 linhas) → **C9-B-12, C9-B-13, C9-B-14**. O resto (token de 24 h com renovação de uso único, bloqueio do WAF, `order_list_new`, fluxos F01–F04, POP/POD, funis 730/1406/876/878) já está no dossiê `sistemas/Lalamove_V2.md:232-238,273-279,591-596` e no manual `:8517`. Tem segredo.
- 093 (`files (27).zip` · `lalamove_bundle_import.json`) → por estrutura: 5 fluxos, nós idênticos aos de 095–099 (conferido nó a nó) → nada novo; tem segredo.
- 095 (`files (27).zip` · `lalamove_f00_bootstrap.json`) → por estrutura (3 nós; gatilho manual; cria e liga F01–F04 pela API do n8n, chave lida de variável) → nada novo; tem segredo (fluxos embutidos).
- 096 (`files (27).zip` · `lalamove_f01_cotacao.json`) → por estrutura + código mascarado (12 nós; webhook `lalamove-cotacao`; geocodificação; veículo padrão moto; grava cotação, paradas, preço, distância e tempo na SPA 1690) → nada novo (manual `:2170`, `:9242`, `:8517`: protótipo, mapa de veículos inválido no BR). Tem segredo.
- 097 (`files (27).zip` · `lalamove_f02_pedido.json`) → por estrutura + código mascarado (11 nós; lê a SPA, cria o pedido, grava o id e muda a etapa) → nada novo (manual `:8517`). Tem segredo.
- 098 (`files (27).zip` · `lalamove_f03_rastreamento.json`) → por estrutura + código mascarado (12 nós; responde 200 antes de validar a assinatura; eventos → etapas genéricas PREPARATION/IN_PROCESS/WON/LOSE) → nada novo (manual `:8517` já diz "nomes de evento inventados" e etapas genéricas). Tem segredo.
- 099 (`files (27).zip` · `lalamove_f04_pod.json`) → por estrutura + código mascarado (9 nós; fotos de coleta só como comentário na linha do tempo; marca "entregue" e "tem foto") → nada novo (dossiê §3.8). Tem segredo.
- 101 (`files (3).zip` · `lalamove_order_history_full.json`, 21 MB) → por estrutura + contagens agregadas (período, status, veículos, pagamento, paradas, município pelo texto do endereço, valores agregados, nº de solicitantes e de motoristas, sem nome, endereço, telefone ou valor individual) → **C9-B-12, C9-B-13, C9-B-14**. Contém dados pessoais (ver Exclusões).
- 105 (`Claude + Bitrix24\files.zip` · `bitrix_ai_agent.py`) → inteiro → nada novo. Modelo genérico gerado por IA: campos e funil inventados (`UF_CRM_CATALOGO`, `UF_CRM_STATUS_PRODUCAO`, "Pipeline de Personalização" = funil 1), prazos de 2 dias (arte) sem decisão do dono; token só como "Substituir".
- 106 (`Claude + Bitrix24\files.zip` · `n8n_bitrix_ai_workflow.json`) → por estrutura + código (14 nós: webhook `bitrix-ai-command` → modelo Claude → API do Bitrix, Slack, Google Sheets, WhatsApp; sincronização de hora em hora) → nada novo. Modelo genérico; não está entre os fluxos do n8n do manual (`grep "bitrix-ai-command"` = 0); prazos 2 dias (arte) e 7 dias (produção) inventados; credenciais por variável de ambiente, sem valor.
- 121 (`Claude + Bitrix24\Nova pasta (2)\files (2).zip` · `ENTREGA-COMPLETA-BITRIX24-MASTERY.md`, 25/11/2025) → inteiro → nada novo; apoio ao **C9-A-22** (o `.bpt` Lalamove → Expedição com gatilho "Motorista a caminho" e 7 campos; o documento diz "importado e funcional", mas o robô real está em «Pedido Coletado», como o C9-A-22 já registra).

Contagem: 13 arquivos. Inteiros: 4 (088, 090, 105, 121). Por estrutura: 9 (089, 093, 095, 096, 097, 098, 099, 101, 106). Duplicatas md5: 0 (089 = 090 em HTML; 088 = recorte do 090; 093 = 095–099 juntos — variantes conferidas por comparação, não releitura). Excluídos: 0 (o 101 foi lido só em agregados).

### H4

Leitor: ajudante H4. Só leitura. 13 arquivos de `ext2-ler/`.

- 655 (`planos-por-repositorio.zip` → `validacao/static_check.py`) → inteiro → nada novo (só confere ids, referências e decisões citadas nos planos; não tem regra de negócio).
- 658 (`validacao/patch_v4.py`, revisão R-01..R-38 de 27/11) → inteiro, em duas partes → nada novo. Conferido no manual: modo fiscal por cliente (MANUAL:3686, 7933), aquecimento e banimento de número (MANUAL:701, 4559), cota de IA com prioridade e alerta em 80% (MANUAL:7283), identidade da Lia e do bot de vale, um acesso de leitura ao Bitrix por 1 ano e menor licença (MANUAL:8812), destino do frete do fornecedor sempre a Promo (MANUAL:394), manuseio no Estoki (plano-D32), mestres por tipo (plano-D34), retenção do `evo` (COB-C5, MANUAL:5464). A regra de comissão do v4 (estorno por inadimplência e por redução) já está tratada como superada pela DD-21 e pela C7-A-07.
- 659 (`validacao/sim.py`, simulação v2 de 45.822 cenários) → inteiro → nada novo. As lacunas que ela acusa já têm regra no manual: alçada pela soma do dia (MANUAL:2008), troca de chave PIX com espera e videochamada (MANUAL:15), consulta à importadora antes de reenviar (MANUAL:884), recusa no recebimento se a importadora já expediu (MANUAL:882), retirada pelo cliente, devolução (P43), tipos de mensagem (MANUAL:4613), calendário local (CH-53), limite de funções (C7-A-06).
- 660 (`validacao/sim_dia_a_dia.py`, 60 cenários do dia a dia) → inteiro → nada novo. As 20 lacunas (GAP-S01..S20) já estão resolvidas no manual: formalização só por e-mail (RN-24), ausência com substituto (MANUAL:4612, `funcionario.ausencia`), linha 44 do Whatcrm (MANUAL:701), transcrição de áudio e status do pedido pelo bot (MANUAL:7282), homologação provisória (MANUAL:10957), produto em falta depois da compra (MANUAL:884), rodadas sem limite (RN-23), pagamento em dobro vira crédito (MANUAL:866), reentrega (RN-14), gravação redirecionada (MANUAL:895), disputa de cliente (plano-D39, MANUAL:698), pedido de titular LGPD (MANUAL:4559), `comissao.apurada` (MANUAL:869).
- 664 (`validacao/patch_v31.py`, leitura da VPS em 26/11 à noite) → inteiro (todas as linhas de tabela e lista) → nada novo. Painel Financeiro, pedidos irmãos, NF de vários pedidos, parcelas, vales e empréstimos, 85 transportadoras, fechamento de artes por ordem de compra e a lista de colaboradores do painel já estão no manual (MANUAL:431, 462, 7785–7792; `sistemas/Loggi_Flow_V2.md:368`; `sistemas/Promo_Design_V2.md:269`).
- 665 (`validacao/sim_v3.py`, 46.000 cenários sobre as decisões D7–D27) → inteiro → nada novo (os 25 códigos foram fechados no v4; ver 658).
- 666 (`validacao/sim_result.json`) → inteiro → nada novo (5.713 cenários de entrega direta e 150 de material do cliente; o manual já reabre as duas na DD-110, MANUAL:10796).
- 667 (`validacao/patch_v3.py`, decisões D1–D27 de 26/11) → inteiro (texto e tabelas) → nada novo (D1–D27 já citadas como plano-Dnn; Fator X, vale, Lia, porte do V3, DP como mestre).
- 668 (`validacao/deps.py`, grafo de dependências e ondas) → inteiro → nada novo (a ordem por ondas já está na Parte 9).
- 675 (`validacao/patch_v41j.py`, módulo de patrimônio) → inteiro → nada novo (RN-32 e plano-D43..D48 já no manual: MANUAL:314, 3720, 6362, 10902).
- 017 (`Promo Champions\02 - Planos e Análises\Automação - Orçamento - Arte\Código - Claude IA - Proposta N8N\files (1).zip` → `proposta_layout_exato.html`, modelo da proposta do n8n, 21/11/2025) → inteiro (texto extraído do HTML) → C9-B-16. O resto já está na P10 (MANUAL:717, achado C4-C08): 15 dias de validade × 7 da RN-05, "pagamento após a entrega", desconto por unidade e global, frete em linha própria.
- 035 (`Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\files (2).zip` → `stocks.json`, API SPOT) → por estrutura (contagem com parser) → nada novo. 3.718 SKUs; 408 com estoque zero; até 6 "próximas entradas" (só 4 usadas). Já coberto pela C9-A-02.
- 042 (`Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Produtos - Bitrix24\files (2).zip` → `LEVANTAMENTO_CATALOGO_PRODUTOS_VARIACOES_INVENTARIO.md`, 30/11/2025) → inteiro → C9-B-15. Variações (C9-A-09), ponta de estoque e selo de confiança (C9-A-02), SPAs de estoque e porta-pallets (anexos do Bitrix) já cobertos.

## 4. Achados

### C9-B-01 · COMPLEMENTO · Como era a planilha de Ordens de Compra e o que mudou de 2024 para 2025

- **Tipo:** COMPLEMENTO.
- **Fato:** a OC era uma planilha Google com uma linha por item do pedido. Cada mês tinha 2 abas: a de produto (compra ao fornecedor) e a "Gravação-<mês>" (personalização). Havia também 2 abas de filtro. A estrutura mudou muito de 2024 para 2025: saíram custo, preço e dados do cliente, e entraram as colunas de pagamento.
  - **Aba de produto, 2024:** data de entrega, pedido, empresa, produto, fornecedor, código e cor, quantidade pedida, faltante e a comprar, custo unitário e total, preço vendido, link do produto, layout (link do Drive), observação do vendedor, tipo de gravação, cidade/UF, vendedor, status, pagamento e "sincronizado".
    - Em abr/2024 a aba ainda tinha CNPJ e contato do cliente.
    - O tipo (evento/padrão) já era marcado em abr/2024, numa coluna sem título. A prioridade (alta/média/baixa) entrou em mai/2024 e a data da venda em jul/2024.
  - **Aba de produto, 2025:** o custo da compra já não aparece em jan/2025. O preço vendido e a cidade/UF somem ao longo do 1º trimestre.
    - Entram as colunas de pagamento: status do pagamento, comprovante, recibo enviado, favorecido, chave PIX, valor restante, solicitante e nº do pedido no fornecedor (ver C9-B-04).
  - **Aba de gravação:** pedido, empresa, produto, quantidade pedida, comprada e produzida, gravadora, tipo de gravação, preço unitário e total, pagamento, data de envio e data de retirada. Em 2025 ganhou status e comprovante.
  - **"PROPRIA" no tipo de gravação** quer dizer que o próprio fabricante personaliza; a coluna da gravadora traz o fabricante. Foram 8% das linhas de gravação em 2024 e 21% em 2025.
  - **Filtros:**
    - "Filtro-Compras": recebe data inicial e final (em 2025 também o mês) e lista os itens com entrega no período. Os exemplos são uma semana de segunda a sexta.
    - "Filtro-Gravação": lista os itens pela data de retirada na gravadora.
    - "Filtro-Compras-Old": versão anterior do mesmo filtro.
  - **"Sincronizado":** marcava 34–67% das linhas em mai–ago/2024 e sumiu em 2025. Não dá para saber com o quê sincronizava. Pista: o fluxo N1-57, que cruzava esta planilha com a de Fechamento para criar tarefa no Bitrix (NÃO VERIFICADO).
  - **Aprovador:** a planilha não tem coluna de aprovação nem de aprovador, em nenhum mês.
- **Fonte:** cabeçalhos extraídos de 043, 045, 049, 053 (2024, produto), 044, 048 (2024, gravação), 055 e 056 (filtros 2024), 057, 059, 062, 063, 065, 067, 069 (2025, produto), 058, 060, 064, 068, 070 (2025, gravação), 074 e 075 (filtros 2025). Contagem de "PROPRIA": coluna TIPO GRAVAÇÃO das abas de gravação (39 de 517 linhas em 2024; 181 de 856 em 2025).
- **Onde entra no manual:** Parte 4.6 Compras, depois de "Rotina diária (2024)" (linha 3523). Também completa o item 9 das lacunas do Supply (linha 5854, que só tem o cabeçalho de 2025).
- **Prova de que é novo:** o manual só tem o cabeçalho da aba de gravação e do filtro de 2025 (linha 5854; COB-C1 C1-D-04). `grep -n -i "PROPRIA\|Filtro-Grava\|Sincronizado"` não acha nada sobre a planilha no manual, em `capitulos/`, `anexos/` e `fontes/`. A versão 2024 não foi lida por nenhuma cobertura (`grep -rn "Ordens de Compra - 2024"` não acha nada).
- **Texto sugerido para o manual:**
  > **Planilha de Ordens de Compra (2024–2025, histórico a migrar):** uma linha por item do pedido; por mês, uma aba de compra do produto e uma aba "Gravação" (gravadora externa ou o próprio fabricante, marcado "PROPRIA": 8% das linhas de gravação em 2024 e 21% em 2025). Duas abas de filtro: compras pela data de entrega (semana de segunda a sexta) e gravação pela data de retirada na gravadora. Em 2024 a OC trazia custo, preço vendido, cidade/UF e, até abril, CNPJ e contato do cliente. Em 2025 saíram custo e preço, e a OC passou a levar o pedido de pagamento ao fornecedor. Nenhuma aba tinha campo de aprovação: não há registro de quem autorizou a compra. No Supply, a aprovação fica registrada (alçada). (C9, v1.6)

### C9-B-02 · COMPLEMENTO · Volume real de compras por mês e a parte de pedidos de evento

- **Tipo:** COMPLEMENTO.
- **Fato:** de abr/2024 a jul/2025, Compras tratou de 250 a 400 itens por mês, de 130 a 200 pedidos. Os itens de **evento** eram de 35% a 58% em 2024 e chegaram a cerca de 2/3 em mai–jul/2025.

| Mês | Itens na OC | Pedidos | % itens "evento" |
|---|---|---|---|
| abr/2024 | 315 | 196 | 58% (coluna sem título) |
| mai/2024 | 313 | 151 | 35% |
| jun/2024 | 313 | 141 | 49% |
| jul/2024 | 357 | 194 | 46% |
| ago/2024 | 341 | 183 | 50% |
| fev/2025 | 308 | 132 | 39% |
| mar/2025 | 261 | 137 | 53% |
| abr/2025 | 381 | 181 | 50% |
| mai/2025 | 268 | 144 | 65% |
| jun/2025 | 397 | 177 | 67% |
| jul/2025 | 248 | 140 | 67% |

  - Itens com gravadora preenchida na aba de gravação: 241 em jun/2024; 113 a 264 por mês em 2025.
  - Set/2024 e jan/2025 não entram: as abas estão parciais (105 e 12 itens).
- **Fonte:** colunas PEDIDO e EVENTO/PADRÃO/TIPO DE PEDIDO de 043, 045, 047, 049, 051, 059, 062, 063, 065, 067, 069. Itens = códigos de item distintos. Pedidos = código sem o sufixo do item.
- **Onde entra no manual:** Parte 4.6 Compras, ao lado de "Hoje:" (linha 3528). Também a Parte 3, P14, tipo de pedido (linha 742), e a linha "Tipo de pedido" das regras transversais (linha 886).
- **Prova de que é novo:** o manual traz só o estoque do Painel Compras da VPS (~3.350 itens em `vendas.ordens_compra`, linha 7770; V5-08), não o fluxo por mês. `grep -n -i "itens por mês\|pedidos por mês\|evento.*%"` não acha volume de compras nem a parte de evento.
- **Texto sugerido para o manual:**
  > **Volume de referência para dimensionar o Supply (planilha de OC, abr/2024–jul/2025):** de 250 a 400 itens comprados por mês, de 130 a 200 pedidos, mais 110 a 260 itens por mês na aba de gravação. Em mai–jul/2025, 2/3 dos itens eram de **evento** (35–58% em 2024). As filas de evento do Supply, do Design e do Fast precisam aguentar a maior parte do volume, não uma exceção. (C9, v1.6)

### C9-B-03 · COMPLEMENTO · Status antigos da OC e o de-para para o kanban do Supply (migração do histórico)

- **Tipo:** COMPLEMENTO.
- **Fato:** a coluna de status da OC tinha 7 valores em 2024 e 11 em 2025. Alguns não têm par no kanban ALVO do Supply e precisam de de-para para migrar o histórico de jan–jul/2025 (já previsto na linha 5854).
  - **2024:** Compro, Em gravação, Expedição, Transporte, Entregue, Concluído e Pendência.
  - **Entraram em 2025:** Manuseado, Sem estoque, Estoque, Compro – aguardando coleta, Amostra vendedor, Pendência vendedor e Aguardando pagamento.
  - **Uso em jul/2025:** 48% Manuseado, 24% Em gravação, 7% Concluído, 6% aguardando coleta, 5% Expedição, 2% Sem estoque, 2% Amostra do vendedor, 2% Pendência do vendedor.
- **Fonte:** coluna STATUS (em ago/2024 chamada "CONCLUÍDO") de 043, 045, 047, 049, 051, 055, 059, 062, 063, 065, 067, 069, 074, 075.
- **Onde entra no manual:** Parte 4.6, "Kanban ALVO (Supply)" (linha 3527).
- **Prova de que é novo:** `grep -n -i "MANUSEADO\|SEM ESTOQUE\|AMOSTRA VENDEDOR\|PENDÊNCIA VENDEDOR\|AGUARDANDO COLETA"` não acha nada no manual, nos anexos e nas fontes. O kanban ALVO (linha 3527) não tem "Sem estoque", "Pendência do vendedor" nem "Atendido do estoque".
- **Texto sugerido para o manual:**
  > **De-para dos status da planilha de OC (2024–2025) para o kanban do Supply, para migrar o histórico:**
  > - Compro → Pedido enviado/confirmado.
  > - Compro – aguardando coleta → Liberado para coleta.
  > - Sem estoque → Pendência (produto em falta; o vendedor decide a troca).
  > - Pendência vendedor → Pendência (aguardando o vendedor).
  > - Amostra vendedor → solicitação de amostra (P14), fora da compra do pedido.
  > - Estoque → atendido do estoque da Promo, sem compra (sentido a confirmar: só 3 itens).
  > - Em gravação, Manuseado, Expedição, Transporte e Entregue → etapas do Fast e do Loggi, guardadas só como histórico.
  > - Concluído → Encerrado.
  > - Aguardando pagamento → Aguardando pagamento (Finance).
  >
  > O kanban do Supply ganha a coluna "Pendência do vendedor", separada da pendência com o fornecedor. (C9, v1.6)

### C9-B-04 · DIVERGÊNCIA HISTÓRICA + COMPLEMENTO · O pedido de pagamento ao fornecedor vivia dentro da OC

- **Tipo:** DIVERGÊNCIA HISTÓRICA (prioridade em 3 níveis; DD-43 vence) + COMPLEMENTO (confirma DD-43 e a regra C2 com dado de uso).
- **Fato:** em 2024 a coluna "Pagamento" da OC dizia **como** se pagava: Total, Parcial, Importadora (condição da importadora) ou o nome de um fornecedor de bonés com fatura mensal. Na gravação aparecia "Pag. Gravação".
  - **Em 2025 a OC virou a fila de pagamento:**
    - prioridade em 3 níveis (Alta / Média / Baixa);
    - solicitante (6 pessoas diferentes em jun/2025);
    - status (Aguardando pagamento → Pagando → Pago);
    - valor restante (o saldo);
    - nº do pedido no fornecedor;
    - comprovante como link do Drive (87% dos itens de jun/2025);
    - em jul/2025, a coluna "Recibo enviado": marca que o comprovante foi mandado ao fornecedor (30% dos itens).
  - **Favorecido e chave PIX** existiam como colunas, mas ficaram vazias em todos os meses.
  - **Aprovação:** em nenhum mês houve campo de quem aprovou o pagamento.
- **Fonte:**
  - coluna PAGAMENTO(S) de 043, 045, 047, 049, 051 e de 048, 054 ("PAG. GRAVAÇÃO");
  - colunas STATUS PAGAMENTO, PAGAMENTO (prioridade), SOLICITANTE, RESTANTE, NUMERO FORNECEDOR, COMPROVANTE, RECIBO ENVIADO, FAVORECIDO e CHAVE PIX de 062, 063, 065, 067, 069;
  - colunas STATUS e COMPROVANTE das abas de gravação 060, 064, 066, 068, 070.
- **Onde entra no manual:** Parte 5.13 (linha 4682), item "Só Compras e Logística pedem pagamento". Parte 4.6, "Pagamento e comprovante" (linha 3514). Anexo `REGRAS-PAGAMENTO-FORNECEDOR.md`, regras B1 (linha 27), B2 (linha 28) e C2 (linha 40).
- **Prova de que é novo:**
  - o manual e o anexo dizem prioridade **Urgente/Diário** (linha 3514; anexo B1);
  - `grep -n -i "Alta/Média/Baixa.*pagamento\|recibo enviado"` não acha o uso histórico;
  - a regra C2 (fornecedor de bonés com fatura mensal) e a A5 (importadora na condição dela) estão no anexo, sem prova de uso;
  - a OC como fila de pagamento em 2025 não aparece: o manual cita a SPA 1436 do Bitrix e a planilha "Pagamento Diário" (linha 4685; N2-99).
- **Texto sugerido para o manual:**
  > **Como o pagamento era pedido antes (planilha de OC, 2024–2025):** em 2024 a OC marcava o modo de pagar (total, parcial, condição da importadora, fatura mensal do fornecedor de bonés — a regra C2 já valia). Em 2025 a OC virou a fila de pagamento:
  > - prioridade Alta/Média/Baixa;
  > - solicitante, status (aguardando → pagando → pago) e saldo restante;
  > - nº do pedido no fornecedor e comprovante em link do Drive;
  > - "recibo enviado" quando Compras mandava o comprovante ao fornecedor.
  >
  > Valem a prioridade Urgente/Diário e o envio único pelo Zapp (DD-43). A planilha não registrava quem aprovou o pagamento, e as colunas de favorecido e chave PIX nunca foram usadas: na migração, o histórico de pagamento entra sem aprovador, e a chave PIX vem só do cadastro (5.13). (C9, v1.6)

### C9-B-05 · COMPLEMENTO · Sobra comprada de verdade: ~+5% em 2024, ~+2% em 2025

- **Tipo:** COMPLEMENTO.
- **Fato:** na mediana, a compra levava a mais do que o vendido:
  - 2024: +5% em lotes abaixo de 100 peças, +3,3% de 100 a 499 e +2% a partir de 500;
  - 2025: +4%, +2% e +2%.
  - A sobra acima de 10% aparece quase só em lote pequeno: 203 de 256 casos em 2024 e 39 de 57 em 2025, abaixo de 100 peças.
  - Na gravadora, "quantidade produzida" = "quantidade comprada" na mediana: a gravadora devolvia o lote inteiro.
  - Em 2024, 61 itens tiveram compra menor que o vendido (14 em 2025).
- **Fonte:** QTD PEDIDO × QTD COMPRA × QTD PRODUZIDA de 044, 045, 047, 048, 049, 050, 051, 052, 053, 054, 056 (2024) e 058, 060, 064, 066, 067, 068, 070 (2025); 2.054 e 1.361 pares.
- **Onde entra no manual:** Parte 4.6, "Quantidade a comprar" (linha 3512); Parte 3, P22 (linha 759).
- **Prova de que é novo:**
  - o manual tem a regra (+2%, +3% vidro e porcelana; DD-44) e o arredondamento para cima (linha 3497; DEC-08);
  - não tem nenhuma medição da prática;
  - `grep -n -i "mediana"` só acha um caso de tarefas do Bitrix (BX-B3).
- **Texto sugerido para o manual:**
  > **A regra de +2% já era a prática de 2025:** mediana de +2% nos lotes a partir de 100 peças (2024: +3,3% de 100 a 499 peças e +5% abaixo de 100). Lote pequeno passa de +2% por causa do arredondamento para cima. O Supply mostra o percentual efetivo, e o Coordenador de Compras confere quando passar de 10%. (C9, v1.6)

### C9-B-06 · COMPLEMENTO · Prazos medidos: venda → entrega em ~15 dias corridos; gravadora em ~3 dias úteis

- **Tipo:** COMPLEMENTO (medição para a pergunta Q24 e para a tabela da Parte 3.10, hoje "NÃO VERIFICADO como medição real").
- **Fato:** prazo entre a data da venda e a data de entrega marcada na OC:
  - jul/2024: mediana de 14,5 dias corridos (10,5 úteis);
  - mar e jun/2025: 16 corridos (12 úteis);
  - 75% até 21 dias corridos; 90% até 25;
  - só 30% dos itens tinham 21 dias ou mais, abaixo da regra de 21–30 dias.
  - **Gravadora externa, do envio à retirada:** mediana de 3 dias úteis (2024 e 2025); 90% em até 7–10 dias úteis.
  - Atenção: a data de entrega é a **marcada** na OC, não a entrega confirmada.
- **Fonte:** DATA VENDA × DATA ENTREGA de 049 (352 itens), 062 e 067 (638 itens); DATA ENV. × DATA RETIRADA de 048, 050, 052, 054 (248 itens) e 058, 060, 064, 068, 070 (665 itens). Datas inválidas e acima de 120 dias excluídas.
- **Onde entra no manual:** Parte 3.10, "Linha do tempo em dias" (linha 905; Q24 pendente); Parte 3, P32b (linha 796).
- **Prova de que é novo:** a linha 905 dá "21 a 30 dias (regra de 2024; o n8n usa 15 — Q24 pendente)" e diz que a tabela não é medição real. `grep -n -i "prazo médio\|mediana"` não acha prazo de venda → entrega nem de gravadora.
- **Texto sugerido para o manual:**
  > **Prazo praticado (planilha de OC, jul/2024 e mar–jun/2025):**
  > - **da venda à entrega marcada:** mediana de 15–16 dias corridos (11–12 úteis); só 30% dos itens tinham 21 dias ou mais;
  > - **gravadora externa:** mediana de 3 dias úteis do envio à retirada; 90% em até 10.
  >
  > A prática fica mais perto dos 15 dias do n8n que dos 21–30 da regra de 2024. É um dado para o dono decidir a Q24; não muda a regra sozinho. (C9, v1.6)

### C9-B-07 · COMPLEMENTO · A rede real de gravadoras é bem maior que a matriz de 9 do manual

- **Tipo:** COMPLEMENTO.
- **Fato:** sem contar a gravação do próprio fabricante ("PROPRIA"), a aba de gravação usou cerca de 72 gravadoras diferentes em 2024 (abr–set) e 87 em 2025 (jan–jul). Nos meses com a coluna preenchida, aparecem de 25 a 46 delas por mês.
  - As 5 mais usadas fazem ~60% dos itens e as 10 mais usadas ~70–74%.
  - Cerca de 48 por ano receberam 1 ou 2 itens só.
  - As 9 gravadoras da matriz do manual atenderam só ~44% dos itens de jun/2024 a jun/2025.
  - **Técnicas**, por ordem de uso (% das linhas de gravação, sem as vazias):
    - 2024: silk 29%, laser 24%, UV digital 16%, do fabricante 8%, bordado 6%, DTF 5%, laser rotativo 4%;
    - 2025: silk 28%, do fabricante 21%, laser 18%, UV 12%, DTF 5%, bordado 4%;
    - aparecem também tampografia, decalque, baixo relevo, gravação 360º, adesivo resinado, sublimação e transfer.
  - "In Mold Label" (3 linhas nas abas de gravação e 6 nas abas de produto de 2024) não está no manual nem nas fichas por técnica.
  - Nomes contados com normalização simples (1ª palavra, sem acento): o número é aproximado ("~").
- **Fonte:** colunas GRAVAÇÃO e TIPO GRAVAÇÃO de 044, 048, 050, 052, 054, 056 (2024) e 058, 060, 064, 066, 068, 070 (2025).
- **Onde entra no manual:** Parte 4.6, "Matriz de gravadoras externas" (linha 3525) e "Cadastro de cada gravadora no Supply"; homologação de fornecedor da DD-43 (5.13, linha 4682). Ficha por técnica (`anexos/FICHAS-POR-TECNICA.md`) para "In Mold Label".
- **Prova de que é novo:**
  - a linha 3525 lista só 5 principais e 4 secundárias;
  - `grep -n -i "in mold"` dá 0 no manual e nas fichas;
  - `grep -n -i "técnicas? mais usad"` não acha ranking de técnica.
- **Texto sugerido para o manual:**
  > **Rede real de gravação (2024–2025):**
  > - cerca de 70–90 prestadores diferentes por ano; as 5 maiores fazem ~60% dos itens e as 9 da matriz, ~44%;
  > - metade dos prestadores recebeu 1 ou 2 serviços no ano;
  > - 21% da personalização de 2025 foi feita pelo próprio fabricante.
  >
  > Para o Supply:
  > - a homologação de gravadora (DD-43) precisa de um caminho rápido para prestador eventual, ou o Coordenador de Compras concentra o volume nas homologadas;
  > - o cadastro de gravadora vale também para o fabricante que personaliza;
  > - técnicas por uso: silk, laser e UV digital fazem ~60–70%; seguem bordado e DTF; "In Mold Label" ganha ficha. (C9, v1.6)

### C9-B-08 · COMPLEMENTO (baixo) · O "nº do vendedor" no código do pedido é uma carteira, e a sequência não zera no ano

- **Tipo:** COMPLEMENTO.
- **Fato:** no código C<n>-<sequência>-<item>, o prefixo é fixo por carteira, não por pessoa: uma das carteiras trocou de titular em mai/2024 e manteve o prefixo.
  - Eram 6 carteiras em 2024 (C1–C6); a C7 nasceu em jan/2025, e a planilha de jul/2025 já não tem itens dela.
  - A sequência começou em 001 em abr/2024 e não zera na virada do ano: chegou a ~530 numa carteira em jul/2025.
  - Cada prefixo teve um só vendedor por mês.
- **Fonte:** colunas PEDIDO e VENDEDOR de 043, 045, 047, 049, 051, 053, 057, 059, 062, 063, 065, 067, 069 (comparação feita por hash do nome, sem copiar nomes).
- **Onde entra no manual:** Parte 3, P14 (linha 742), que já dá o formato "C<nº do vendedor>-<sequência>-<item>".
- **Prova de que é novo:** a linha 742 diz "nº do vendedor" e não diz se o prefixo passa a outro vendedor, quando a numeração começou nem se zera no ano.
- **Texto sugerido para o manual:**
  > O prefixo C<n> é da **carteira** e passa ao novo titular quando a carteira troca de vendedor. A sequência é por carteira, contínua desde abr/2024 (começou em 001), e não zera na virada do ano. Na migração do histórico, o código antigo é guardado como está. (C9, v1.6)

### C9-B-09 — A rede da Rodonaves não cobre o Nordeste nem parte do Norte; "Rodonaves primeiro" precisa da consulta de malha por CEP

- **Tipo:** COMPLEMENTO
- **Fato:** Na base de abr/2026 (códigos 1–1000), a Rodonaves tem 328 unidades em só 14 UFs: SP 103, MG 79, PR 38, RS 32, SC 24, RJ 16, GO 14, ES 8, MS 4, PA 3, MT 2, TO 2, RO 1, DF 1. **Nenhuma unidade** (própria ou franquia) em BA, SE, AL, PE, PB, RN, CE, PI, MA, AC, AM, AP e RR. Unidades ativas com entrega expressa só em SP, MG, RS, PR, SC, GO, MS, DF e 1 no RJ (nenhuma em ES, PA, MT, TO, RO). O Loggi já tem a consulta oficial da Rodonaves "a cidade/CEP está na malha?" (ação `check-coverage`, gateway `unittocity`), mas ela só roda se alguém chamar: não está ligada à cotação automática e, se o serviço falhar, devolve "indeterminado" sem bloquear.
- **Fonte:** `010.json` (contagem por `Addresses[].UnitFederationCode`, `IsActive`, `UnitParameters.ServesExpressDelivery`; script `scratchpad/bin/h2_uf.py`); `003.md:61-79` (UFs dos terceiros); `011.md:156` (proposta de usar o `unittocity`). Código: `Loggi_Flow_V2/supabase/functions/rodonaves-api/index.ts:551-636` (`checkCoverage`, comentário "antes de disparar uma cotação"; malha indisponível → `covered: null`) e `:2325` (único ponto que chama: a ação `check-coverage`).
- **Onde entra no manual:** Parte 3, P35, "Regras práticas" (`MANUAL:828`: "acima de ~30 kg, cotar Rodonaves primeiro"); dossiê Loggi, item 10 (`MANUAL:6191`, `freight_selection_rules`); dossiê `sistemas/Loggi_Flow_V2.md:217` (campo `regioes_atendidas` da tabela `transportadoras`).
- **Prova de que é novo:** `grep -n -i "Nordeste\|check-coverage\|unittocity\|malha de atendimento\|cobertura da Rodonaves"` no manual, `sistemas/`, `capitulos/`, `anexos/` → nada. O manual só diz, genericamente, "regiões atendidas" (C3-D03, `MANUAL:825`) e manda "Rodonaves primeiro" acima de 30 kg sem condição de região (`MANUAL:828`, `:6191`).
- **Texto sugerido para o manual:** "**Onde a Rodonaves atende (P35):** a Rodonaves tem unidades só no Sul, Sudeste, Centro-Oeste, DF, e poucas em TO, PA e RO (abr/2026: 328 unidades em 14 UFs); não tem nenhuma no Nordeste nem em AC, AM, AP e RR. Por isso a regra 'acima de ~30 kg, cotar Rodonaves primeiro' vale só quando o CEP de destino está na malha da Rodonaves. O Loggi já tem essa consulta oficial (`check-coverage`, malha por CEP), mas ela ainda não roda sozinha antes da cotação: ligar a consulta à cotação e, se a malha não responder, cotar mesmo assim e avisar a Logística. Para destino fora da malha, a Rodonaves sai da lista. (C9, v1.6)"

### C9-B-10 — Na Rodonaves, 2 de cada 3 unidades são franquias: o rastreio deve mostrar qual unidade (e se é franquia) está com a carga

- **Tipo:** COMPLEMENTO
- **Fato:** Das 328 unidades da Rodonaves, 218 são franquias de redespacho (203 ativas), 52 filiais próprias e 39 centros de transferência; 52 unidades são de um segundo grupo (quase todas em MG) e parte dos centros de transferência — inclusive o de São Paulo (Parque Anhanguera) e o de Goiânia — é operada pela Carvalima, que também é a franquia da Rodonaves em MT e RO (únicas unidades nesses estados) e em parte de MS e PA. A própria Promo cota a Carvalima à parte, pelo SSW. Cada evento do rastreio traz o código/sigla da unidade, que leva a quem a opera; o Loggi já guarda a sigla da filial em cada evento e tem a consulta oficial de dados da unidade, mas não mostra se é própria ou franquia. Ex.: em Rio Verde (sede da Promo) a unidade é franquia.
- **Fonte:** `010.json` (contagem de `UnitType`, `CompanyId`, `IsActive`; CTC códigos 800/936 SP e 930 Goiânia com CNPJ raiz da Carvalima; código 580 Rio Verde = FRQ); `003.md:373-387` (rede Carvalima CTC + FRQ) e `003.md:417-418` ("Code → CNPJ … caminho oficial para identificar quem operou um trecho de redespacho"). Código: `Loggi_Flow_V2/src/lib/rodonaves/trackingTypes.ts:22,91` (campo `filial` do evento); `supabase/functions/rodonaves-api/index.ts:1588-1591` (`getUnitData`, `/webapi/unit/v1`); `src/lib/rodonaves/occurrencePhase.ts:28` (ocorrência 37 "Em trânsito para redespacho").
- **Onde entra no manual:** Parte 3, P38 Rastrear (`MANUAL:815`) e "Cadeia de custódia" (`MANUAL:850`, hoje só fala de ônibus e redespacho feitos pela Promo); frase "a Rodonaves entrega muitas vezes por franquias parceiras" (`MANUAL:825`).
- **Prova de que é novo:** `grep -n -i "franquia\|filial destino\|Carvalima"` no manual: franquia só em `MANUAL:825` (sem regra de rastreio) e FA-08; "Carvalima" só como login SSW (`MANUAL:9813`); nada sobre identificar a unidade/operador do trecho nem sobre a Carvalima operar centros da Rodonaves.
- **Texto sugerido para o manual:** "**Quem está com a carga na Rodonaves (P38):** cerca de 2 em cada 3 unidades da Rodonaves são franquias de redespacho, e parte dos centros de transferência (inclusive o de São Paulo) é operada por outra transportadora, a Carvalima. Em cada evento do rastreio, o Loggi mostra a unidade (sigla e cidade) e se ela é filial própria ou franquia, usando a consulta oficial de dados da unidade da Rodonaves — nunca varredura do site. Numa ocorrência (atraso, avaria, extravio), a Logística registra a unidade do último evento; a reclamação continua sendo feita à Rodonaves, que emitiu o CT-e. Ao comparar cotações, lembrar que em MT e RO a entrega da Rodonaves é feita pela Carvalima (e em parte de MS e PA). (C9, v1.6)"

### C9-B-11 — Próximos passos do relatório de abr/2026 são proposta de agente, não regra

- **Tipo:** COMPLEMENTO (proposta de agente não decidida pelo dono)
- **Fato:** O relatório executivo de 29/04/2026 propõe: avisar a Rodonaves das 4 franquias irregulares; "evitar despachos em CT-es" das 24 empresas sem RNTRC; criar a ferramenta `rte_validar_parceiro(cnpj)` no MCP da Rodonaves; criar a tabela `rte_parceiros_enriquecidos` (30+ colunas) no Supabase; refazer a varredura todo mês. Nada disso foi decidido pelo dono e depende de varredura não oficial (FA-08) e de dados pessoais de gestores (K4-F1-03). Além disso, quem contrata a Rodonaves não escolhe a franquia que entrega: "evitar a franquia" só é possível deixando de usar a Rodonaves para aquela cidade.
- **Fonte:** `011.md:149-156`.
- **Onde entra no manual:** dossiê Loggi, "o que não herdar" / Parte 3 P35 junto da conferência de Receita e RNTRC (`MANUAL:825`); FA-08 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md:91`).
- **Prova de que é novo:** `grep -rn -i "rte_validar_parceiro\|rte_parceiros_enriquecidos\|varredura mensal"` em `ECOSSISTEMA/` e nos repositórios → nada (só na cópia do próprio relatório lida pela COB-C3, `srv/C3/raw/178_…`). `git grep` no `Loggi_Flow_V2` por `rte_parceiros|validar_parceiro|UnitManagers|office/details` → nada.
- **Texto sugerido para o manual:** "**Levantamento de franquias da Rodonaves (abr/2026) — não herdar como está:** a tabela de parceiros enriquecidos, a ferramenta de validar parceiro e a varredura mensal propostas pelos agentes não são decisão do dono e dependem de varredura não oficial do site da Rodonaves e de dados pessoais de gestores. O que vale: a Promo confere Receita e RNTRC da transportadora que contrata (homologação); se o dono quiser evitar uma franquia irregular, a regra é por cidade — o Loggi tira a Rodonaves das opções para aquele destino —, porque quem contrata a Rodonaves não escolhe a franquia que entrega. (C9, v1.6)"

### C9-B-12 — Retrato real do uso da Lalamove (set/2024 a mar/2026): ~400 corridas por mês e R$ 536 mil
- **Tipo:** NOVO
- **Fato:** A conta corporativa da Promo teve **7.740 corridas de 10/09/2024 a 06/03/2026**: 6.675 concluídas (86%), 1.049 canceladas (13,6%), 11 recusadas por motorista. Média de ~400 por mês, com picos de 632 (abr/2025) e 612 (out/2025) e vale de ~300 (jun–ago/2025). As concluídas somaram **R$ 536.358** (média R$ 80,35, mediana R$ 71,12, máxima R$ 437,37), 99,8% pagas pela **carteira corporativa**. Veículos: carro hatch 33%, utilitário/pick-up 19%, moto LalaPro 19%, carro 11%, moto LalaGo 8%, van 6,5%, carreto 3%. Quase tudo de segunda a sexta, das 8h às 18h (sábado 1,4%), com queda no almoço. 99% das corridas têm 1 coleta e 1 entrega (71 com 2 entregas, 3 com 7). Só ~24% saem do endereço da Promo em SP e ~24% chegam a ele; **~52% não passam pela Promo** (vão de um terceiro a outro: fornecedor, gravadora, cliente — o tipo não dá para separar sem os nomes).
- **Fonte:** `090.md:233-283` (análise de 7.740 pedidos); conferido no `101.json` com `bin/hist2.py`, `hist3.py` (período, status, veículo, pagamento, paradas, meses, dias e horas, valores, sentido Promo/terceiro).
- **Onde entra no manual:** dossiê `sistemas/Lalamove_V2.md` §7 "Quando usar Lalamove × Loggi Flow" (`:528`) e §3.5 (`:235`); manual Parte 3, P26 (`MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:770`) e P27 (`:771`).
- **Prova de que é novo:** `grep -rn "7\.740\|536\.3\|80,35\|13,6\|LalaPro"` no manual, `sistemas/`, `capitulos/`, `anexos/`, `fontes/` e `c5-partes/`: só `Lalamove_V2.md:235` ("7.740 pedidos históricos extraídos", sem número nenhum) e o nome LalaPro na RN-n8n-05 (`:9467`). Volume mensal, gasto, cancelamento, mix de veículo e sentido da corrida não aparecem. FA-12 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md:101`) só diz que a carteira pré-paga "não está em sistema nenhum".
- **Texto sugerido para o manual** (novo parágrafo no dossiê §7, antes de "Quando usar"; uma linha resumida em P26):
  > **Uso real (histórico da conta corporativa, 10/09/2024 a 06/03/2026):** 7.740 corridas, ~400 por mês (picos de 632 em abr/2025 e 612 em out/2025; ~300 em jun–ago/2025). 86% concluídas, 13,6% canceladas. As concluídas custaram R$ 536 mil (média R$ 80, mediana R$ 71, máxima R$ 437), quase todas pagas pela carteira corporativa pré-paga. Veículos mais usados: carro hatch (33%), utilitário/pick-up (19%) e moto (27%, LalaPro + LalaGo). Horário: dias úteis, 8h–18h. 99% das corridas têm uma coleta e uma entrega. Só metade toca o endereço da Promo em SP (24% saem dele, 24% chegam a ele); a outra metade vai de um terceiro a outro (fornecedor, gravadora, cliente). Isso dimensiona o Lalamove V2 e o Loggi: ~20 corridas por dia útil, carteira com ~R$ 30 mil de consumo por mês para o Finance controlar (FA-12). (C9, v1.6)

### C9-B-13 — A operação real da Lalamove não passava pelo Bitrix: ≥ 89% das corridas foram pedidas direto no portal
- **Tipo:** CONTRADIÇÃO
- **Fato:** O manual diz que a operação real de corridas "roda no SPA 1690 do Bitrix com 8 fluxos n8n". Os campos da SPA 1690 foram criados em 23–26/09/2025 (data no próprio nome do campo), então antes disso ela nem existia; e de 23/09/2025 a 06/03/2026 a conta teve **2.471 corridas**, enquanto o maior id de item da SPA 1690 citado em mar/2026 é **258** (hoje ela tem 11 itens). Ou seja, no máximo ~11% das corridas desse período passaram pelo Bitrix; o resto foi pedido **direto no portal ou app da Lalamove**. A conta é uma só, mas cada corrida traz o nome de quem pediu: **11 solicitantes diferentes** (3 antes de set/2025, 9 depois). O "legado" a herdar é o próprio portal da Lalamove, e o histórico com o solicitante de cada corrida pode ser importado pela UAPI (`order_list_new`), o que cobre a lacuna "o V2 não registra solicitante".
- **Fonte:** `090.md:484` (item #258 da conta de produção), `:340-347,490-496` (campos `ufCrm276_1758…` = 23–26/09/2025); `101.json` via `bin/hist2.py` (1 conta, 11 nomes de solicitante distintos) e contagem a partir de 23/09/2025 (2.471 corridas, 2.188 concluídas).
- **Onde entra no manual:** `MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:8484` ("a operação real de corridas roda no SPA 1690 do Bitrix com 8 fluxos n8n") e `:770` (P26: "A operação roda no Bitrix + fluxos n8n"); dossiê `sistemas/Lalamove_V2.md:11-12` (resumo, item 2), `:520-526` ("Quem pede a corrida"), `:584` (SPA 1690, 11 itens).
- **Prova de que é novo:** o manual e o dossiê só dizem "operação no Bitrix + n8n" e que a SPA 1690 tem 11 itens (`:584`) e "Zero itens alterados" desde 01/11 (`capitulos/08-BITRIX24-DE-PARA.md:137`), sem ligar isso ao volume real; `grep -rn "portal da Lalamove\|direto no app\|direto no portal"` com Lalamove = 0. Quantos itens a SPA 1690 teve ao todo: **NÃO VERIFICADO** (o 258 é o id do exemplo, não a contagem do Bitrix).
- **Texto sugerido para o manual** (trocar o item 2 do resumo do dossiê e a frase de `:8484`; nota em P26):
  > **Onde a operação da Lalamove acontece de verdade:** no **portal/app da própria Lalamove**, pela conta corporativa da Promo, com ~11 pessoas pedindo corridas. A SPA 1690 do Bitrix só nasceu em 23–26/09/2025 e, de lá até 06/03/2026, recebeu no máximo ~260 das 2.471 corridas da conta (o maior id citado é 258); hoje tem 11 itens. Os fluxos n8n da Lalamove cobrem só esse pedaço. Para o corte: o Lalamove V2 precisa **importar o histórico da conta** (UAPI `order_list_new`, que traz quem pediu cada corrida) e passar a ser o único caminho para pedir corrida; senão o pedido direto no portal continua fora de sistema (FA-12). (C9, v1.6)

### C9-B-14 — Dados para decidir a DEC-11 e a Q59: o "motorista novato" precisa ser contado na Lalamove, não nas corridas da Promo
- **Tipo:** COMPLEMENTO (dados para decisão pendente do dono)
- **Fato:** Nas 6.675 corridas concluídas trabalharam **3.580 motoristas diferentes**. Só 1 motorista fez 70 ou mais corridas para a Promo, e **nenhum chegou a 100**; 54% das corridas foram a **primeira** do motorista com a Promo. Logo, se o "mínimo de corridas sem aprovação" da DEC-11 (100) for contado em corridas **para a Promo**, praticamente toda corrida iria para aprovação da Gestão; a regra só funciona contando as corridas do motorista **na plataforma Lalamove**. A regra já em código no V2 ("primeira entrega do motorista → aprovação manual") mandaria ~54% das corridas (~200 por mês) para a fila do gestor. Teto de R$ 150: 7% das corridas concluídas (467; R$ 97 mil, 18% do gasto) passaram disso, ~26 aprovações por mês. Região (Q59): 94,3% das corridas ficaram na Grande SP; 1,7% no interior/litoral de SP; 3,9% em outros estados (PR, MG, RJ, GO, SC e outros), **todas locais** (nenhuma interestadual). Uma regra "só Grande SP" bloquearia ~5,6% do uso atual (~24 por mês).
- **Fonte:** `101.json` via `bin/hist4.py` (motoristas distintos e corridas por motorista; corridas acima de R$ 100/150/200/300; município e UF pelo texto do endereço de cada parada). Regra do V2: dossiê `sistemas/Lalamove_V2.md:245-252` (`evaluate-driver`).
- **Onde entra no manual:** Parte 10.2, `MANUAL-ECOSSISTEMA-PROMO-BRINDES.md:10745` (DEC-11); P26 `:770` (frase "motorista terceirizado validado… menos de 70 corridas" e "Grande SP até R$ 150"); `:3546` e `:3566` (conflito 70 × 100 × 50); `:6284` e `:6293` (Q59); dossiê §7 `:528-533`.
- **Prova de que é novo:** DEC-11 (`:10745`) e FA-50 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md:169`) discutem 50 × 70 × 100 sem dizer **o que se conta** (corridas na Lalamove ou para a Promo) e sem número de uso; Q59 (`Lalamove_V2.md:531`) sugere "RMSP; até R$ 150" sem medir o impacto. `grep -rn "3\.580\|motoristas diferentes\|corridas na plataforma\|94,3\|acima de R\$ 150"` = 0.
- **Texto sugerido para o manual** (nota na linha da DEC-11 e no fim do §7 do dossiê):
  > **Dados para a DEC-11 e a Q59 (histórico da conta, set/2024–mar/2026):** 3.580 motoristas fizeram as 6.675 corridas concluídas; nenhum chegou a 100 corridas com a Promo e só um passou de 70. Por isso o "mínimo de corridas do motorista" tem de ser **o total do motorista na Lalamove** (perfil da plataforma), não as corridas feitas para a Promo; contado na Promo, quase toda corrida iria para aprovação. A regra atual do V2 (primeira corrida do motorista com a Promo vai para aprovação) geraria ~200 aprovações por mês. Teto de R$ 150: atinge 7% das corridas (~26 por mês). Região: 94% das corridas são na Grande SP; ~6% são corridas locais no interior de SP ou em outras capitais (Curitiba, Belo Horizonte, Rio, Goiânia); "só Grande SP" bloquearia essas ~24 por mês, que precisariam de outra regra (liberar por cidade atendida ou pedir aprovação). Decisão: continua com o dono (DD-13). (C9, v1.6)

### C9-B-15 — O "grupo de material" do produto é o dado que liga três regras do manual, e o manual não diz de onde ele vem

- **Tipo:** COMPLEMENTO (lacuna).
- **Fato:** o catálogo de produtos do Bitrix (15.081 produtos) tinha o campo "Grupo – Material – Composição" com 7 valores: Madeira, Metais, Tecidos, Plástico flexível, Plástico rígido, Vidro e Porcelana. Três regras do manual dependem de saber se o produto é vidro ou porcelana: a sobra de compra de +3% (P22), a proibição de porcelana e vidro na Total Express (P26) e a embalagem de frágil (P38). O manual não diz em qual sistema esse grupo fica nem de onde Supply e Loggi o leem. O mesmo catálogo do Bitrix também tinha "Categoria do produto" (Revenda, Suprimento/insumo, Matéria-prima) e as seções "Suprimentos – Insumos", "Matéria-prima" e "Gravações – Personalização" misturadas com os produtos de venda.
- **Fonte:** `042.md:204` (grupo de material), `:205` (categoria do produto), `:296-298` (seções de insumo, matéria-prima e gravação), `:14` (15.081 produtos).
- **Onde entra no manual:** P22 (MANUAL:759, "+3% em vidros e porcelanas"); restrições da transportadora (MANUAL:825); prova para a transportadora (MANUAL:843); dossiê do Gifts, filtros e `materials-api` (`sistemas/Promo_Gifts_V4.md:73`, `:310`); linha "Insumos internos" (MANUAL:901).
- **Prova de que é novo:** `grep -rn -i "GRUPO - MATERIAL\|grupo de material\|PROPERTY_584\|material.*composição"` no manual, `sistemas/`, `capitulos/`, `anexos/` e no anexo de campos do Bitrix: 0 resultado com esse sentido (só fichas técnicas de gravação). O Gifts tem material por produto (filtro e `materials-api`) e usa o material da parte gravada para escolher a variante (R9, `sistemas/Promo_Gifts_V4.md:171`), mas nada liga o material às regras de +3% e de transporte.
- **Texto sugerido para o manual (P22, depois de "+3% em vidros e porcelanas"):**
  > **De onde vem "vidro ou porcelana":** o Gifts guarda, em cada produto, o **grupo de material** (madeira, metais, tecidos, plástico flexível, plástico rígido, vidro, porcelana — a mesma lista do campo "Grupo – Material – Composição" do catálogo do Bitrix) e o manda no item do pedido. O Supply lê esse grupo para aplicar a sobra de +3%, e o Loggi para barrar transportadora que não leva vidro ou porcelana e pedir a embalagem de frágil. Produto sem grupo de material é tratado como "a conferir" pelo Comprador antes da ordem. O catálogo do Bitrix também misturava revenda com insumos e matéria-prima (campo "Categoria do produto"); no ecossistema o Gifts guarda só produto de venda, e insumos ficam no Finance (RN-32). **[A CONSTRUIR]**; se o Gifts já manda o material no item: NÃO VERIFICADO. (C9, v1.6)

### C9-B-16 — O rodapé da proposta trazia o CNPJ de uma empresa fixa; com 3 empresas, o manual não diz qual aparece

- **Tipo:** COMPLEMENTO (pergunta ao dono).
- **Fato:** o modelo de proposta do n8n (nov/2025) tem no rodapé, fixos, o CNPJ e a razão social da Brasil Marcas, além do nome e cargo do vendedor, telefone, site e e-mail. Hoje o grupo tem 3 empresas emissoras (plano-D18), e a empresa que fatura só é escolhida no P15 ou no P36, depois de a proposta ir ao cliente. O manual descreve o conteúdo do PDF (P10), mas não diz qual empresa a proposta mostra.
- **Fonte:** `017.html:643` (razão social) e linhas vizinhas do rodapé (CNPJ, vendedor e cargo); `017.html:588-602` (previsão de entrega, validade, informações e frete).
- **Onde entra no manual:** P10 (MANUAL:717, "O PDF traz:"); ligação com P15 (MANUAL:743, "empresa emissora (nossa)") e com a linha "Empresas do grupo" (MANUAL:371).
- **Prova de que é novo:** `grep -n -i "rodapé"` no manual: só "contato no rodapé" (MANUAL:717). `grep -i "empresa emissora"` aparece só em P15, P36, Bling e Contas a Receber, nunca na proposta. O dossiê do Gifts (§3.6, `sistemas/Promo_Gifts_V4.md:194`) não fala de CNPJ no PDF.
- **Texto sugerido para o manual (P10, no fim de "O PDF traz:"):**
  > **Empresa na proposta:** o modelo de nov/2025 trazia fixos no rodapé o CNPJ e a razão social da Brasil Marcas. Com 3 empresas emissoras (plano-D18), a proposta deve mostrar a empresa que vai faturar, escolhida já no orçamento, ou sair sem CNPJ até a escolha no P15. Qual das duas: decisão do dono (pendente). (C9, v1.6)

## 5. Segredos e exclusões (nenhum valor copiado)

### H1

- **Segredos:** nenhum. As colunas FAVORECIDO e CHAVE PIX estão vazias em todos os arquivos.
- **Dado pessoal ou financeiro sensível, não copiado:**
  - a coluna PIX tem de 1 a 8 valores por mês em 062, 063 e 065;
  - as colunas SOLICITANTE e VENDEDOR têm primeiros nomes;
  - a aba Abril/2024 (043) traz CNPJ e contato do cliente;
  - COMPROVANTE e LAYOUT trazem links do Google Drive (comprovantes de pagamento).
  - Os arquivos estão em `ext2-ler/043.html` a `075.html`.
- **Excluídos:** nenhum.

### H2

- Segredos (chave, token, senha, JWT): **nenhum** nos 11 arquivos (grep por password/senha/api_key/token/secret/bearer/JWT sem resultado).
- **Dados pessoais de terceiros (não copiados, não abertos além da contagem):** nome, e-mail e telefone de gestores de franquia em 007.csv (222 linhas), 008.csv (328), 009.json (211 gestores), 010.json (316 contatos), 012.csv e 013.json; **3 CPFs** em 007/008/009; **quadro de sócios** da Receita em 012.csv (141 empresas) e 013.json (261 sócios). Já registrados em FA-08 (d) e K4-F1-03; ficam na decisão "isolar até haver base legal". Os mesmos arquivos estão também soltos no servidor em ~20 cópias (lista em `fontes/COB-C3.md:1092-1114`).
- Excluídos: nenhum.

### H3

**Segredos (nenhum valor copiado):**
- `090.md:453-454` — chave e segredo de **produção** da API Lalamove; `090.md:466` — chave do serviço de geocodificação (distancematrix). Os mesmos três em `089.html` (versão HTML do 090).
- `093.json` (8 ocorrências do segredo Lalamove, 6 da chave, 4 da chave de geocodificação), `095.json` (4/3/2), `096.json` (1/1/2), `097.json` (1/1/0), `098.json` (segredo 1), `099.json` (1/1/0) — segredo de produção da Lalamove nos nós de assinatura e chave de geocodificação na URL. O manual já pede a troca dessas credenciais (DD-23; `:9789`, `:9841`).
- `105.py` e `106.json`: sem segredo (token como "Substituir" ou lido de variável de ambiente).

**Dados pessoais (não copiados):** `101.json` tem nome e telefone de 3.957 motoristas, nome dos 11 solicitantes da Promo, endereços e contatos de coleta e entrega. Lido só por contagens agregadas; nada individual foi transcrito.

**Excluídos:** nenhum.

### H4

- `042.md:505` — URL do webhook de entrada do Bitrix (usuário 1) com o token no caminho: segredo em `042.md`, não copiado. É o mesmo webhook que a C9-A já mandou trocar.
- `017.html` — não tem segredo; tem nome e e-mail de vendedora e nome de cliente e solicitante de exemplo. Não copiados (pessoas só por cargo).
- Nenhum arquivo excluído. Nenhum documento pessoal ou jurídico no grupo.
