# COB-C1 — Cobertura de `\\192.168.1.200\Gestão\40 - SISTEMAS\Visão\Gestão`

Leitura feita em 06/12/2026, somente leitura. Comparação com o manual v1.1 (`~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md`), Partes 3, 4, 5 e 10, e com os anexos `ORGANOGRAMA.md` e `COBERTURA-DAS-FONTES.md`.

Como foi feito:
- A listagem recursiva no servidor achou **828 arquivos**. **422 são documentos** (docx, xlsx, pdf, txt, csv, doc).
- Os 422 documentos foram copiados (os vazios e os pessoais ficaram de fora) para `validacao/srv/C1/arq/` e convertidos em texto em `srv/C1/txt/` e `srv/C1/tc/`.
- Os PDFs que eram só imagem (fluxogramas e BPMN) foram lidos pela imagem.
- A leitura foi dividida em 4 grupos (A, B, C, D). Cada grupo tem um status por arquivo em `srv/C1/status-{A,B,C,D}.tsv`. Os achados dos grupos A, B e C foram conferidos por amostra contra o texto de origem (260, 265, 035, 167, 258), e conferem.

## 1. Resumo

| Situação | Arquivos |
|---|---|
| Documentos na fatia | **422** |
| Lidos integralmente | **185** |
| Lidos por estrutura | **129**: material de terceiros (e-books do curso EAG 2025 e de gestão por processos, manuais do NAS, PABX e Bitrix, catálogos de concorrentes, modelos de RH); listas de contatos (só cabeçalho); diagramas HEFLO genéricos; versões antigas comparadas por diff |
| Duplicatas idênticas (mesmo MD5) | **89**: o conteúdo foi lido uma vez, no original |
| Excluídos | **19**: 12 vazios (0 byte); 4 travas do Excel (`~$`); 1 lista de tarefas pessoais do dono; 1 catálogo de concorrente protegido por senha (Unity); 1 atalho de 42 bytes para o NAS |

Fora do escopo por tipo, mas olhados porque trazem processo:
- os mapas mentais `markmap.html` de Compras e Financeiro;
- o "NotebookLM Mind Map.png" e um BPMN em imagem (WhatsApp, jun/2025);
- as exportações "Ordens de Compra - 2025" (só cabeçalho).

Não lidos, e o motivo está no §3:
- o áudio `Avulsos 2025\Fluxos de Trabalho PromoBrindes.wav`;
- 3 vídeos;
- cerca de 340 imagens;
- zips;
- `php-8.2.11.tar.gz`.

**Os 5 achados mais importantes**
1. **C1-A-18:** o roteiro antigo de prospecção promete "frete cortesia" e apresenta a Promo como "fabricante e importadora", com meta de 1.000 ligações por dia. Isso contradiz a política de frete e o modelo de negócio. Não pode voltar aos roteiros do Champions nem ao agente de IA.
2. **C1-B-01:** a régua de prazos de tarefa desenhada pelo dono tem 14 faixas. Antes do vencimento vai de "vence este mês" até "vence hoje"; depois vai até **+10, +15 e +30 dias**, com alerta ao coordenador e à direção. O manual (§5.11) para em +3.
3. **C1-C-01 e C1-C-02:** o mapa físico de SP (setores por andar, estoque de não conformidade, estoque de amostras) e o parque de máquinas não estão no manual. **5 lasers fiber** no prédio contra **4 no Bitrix** (FB01–04).
4. **C1-A-01, A-02, A-05 e B-03:** faltam as rotinas operacionais de Compras e Logística:
   - pedido em produção **no mesmo dia**;
   - condições de cada fornecedor principal (mínimo, corte às 15h, prazo);
   - escalada da XBZ até comprar em outra importadora;
   - cotação de frete com +3 kg de embalagem, cotação reversa e pré-nota conferida.
5. **C1-A-11 e C1-B-07:** faltam os indicadores do processo de orçamento v1.4 (1º layout em 24–48 h, conversão acima de 30%, ciclo de 5–7 dias) e as rotinas periódicas do Financeiro e do DP: contas nos dias 01, 10 e 20; inadimplência semanal; comissão mensal; ponto toda segunda; impostos do contador conferidos antes de pagar.

Achados por tipo: são **70**. Por rótulo, **42** são lacunas, **19** melhorias e **10** divergências históricas; alguns achados têm dois rótulos. **12** dependem de decisão do dono e estão marcados "(decisão do dono)". Não há contradição com as regras do dono de 25–26/11: tudo o que diverge vem de documento mais antigo e está marcado como divergência histórica.

## 2. Achados

Formato de cada achado: **ID · TIPO · onde entra**, depois o que o documento diz (nº e caminho relativo a `...\Visão\Gestão\`; a tabela do §3 dá o caminho completo de cada nº), depois o texto pronto para colar.

### 2.1 Grupo A — Organograma e Processos 2026 / Rotinas e Processos

**C1-A-01 · LACUNA · §4.6 Compras, P21–P23**
- **Documento:** nº 258 `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Compras\Rotina Diária - Compras.xlsx`, aba "Principais Fornecedores".
- **Texto pronto para colar:**
  > Condições dos fornecedores principais (rotina de Compras de 2024; confirmar no Supply):
  > - Spot: pedido pelo site. Entrega grátis em SP a partir de R$ 500, em 48–72 h depois do pagamento. Pagamento até as 15h conta no mesmo dia. A Spot só grava o que ela vende, com a gravação cobrada à parte.
  > - Asia Import: pedido por e-mail, a partir de R$ 1.500, em 24–48 h, com corte às 15h.
  > - Só Marcas: pedido por WhatsApp, confirmado por e-mail. Entrega na Expedição já gravado, com a gravação no preço.
  > - Pontual Import: pedido por e-mail, prazo de imediato a 24 h.
  > - XBZ: pedido por e-mail, prazo variável.

**C1-A-02 · LACUNA · P21, §4.6**
- **Documento:** nº 259 `...\Compras\ROTINA DIÁRIA - DEPARTAMENTO DE COMPRAS.docx`.
- **Texto pronto para colar:**
  > Em algumas épocas, a XBZ leva até 5 dias úteis para liberar. O comprador cobra a vendedora da XBZ e, se não resolver, os gestores da unidade. Se não houver previsão dentro do prazo, compra em outra importadora e cancela na XBZ. Se nenhuma tiver estoque, avisa o vendedor na hora, para o cliente esperar ou trocar o item (V6 A-17).

**C1-A-03 · LACUNA · P23, §5.13**
- **Documento:** nº 257 `...\Compras\processos_compras.pdf` v1.1.
- **Texto pronto para colar:**
  > Exceção histórica ao 50% + 50% do fabricado: a RD Bonés era paga por planilha mensal, não por pedido. Decidir se essa exceção continua no Finance.

**C1-A-04 · LACUNA · P43, §4.6 (reposição)**
- **Documento:** nº 257.
- **Texto pronto para colar:**
  > Reposição de defeito na XBZ:
  > 1. Mandar e-mail e abrir um pedido novo, que gera um ticket automático.
  > 2. Colar no volume uma etiqueta com empresa, material, quantidade, nº do pedido e nº do ticket.
  > 3. Registrar no grupo "Tickets XBZ".
  > 4. O ressarcimento vira crédito.
  >
  > Com os outros fornecedores: pedir por e-mail e, depois, tratar com o gerente do fornecedor.

**C1-A-05 · LACUNA · §4.7, P35–P38**
- **Documentos:** nº 262 `...\Logística\Rotina da logística1.pdf`, nº 261 `processos_logistica.pdf` (06/03/2024), nº 264 e o diagrama 288.
- **Texto pronto para colar:**
  > Cotação de frete:
  > - Peso = peso unitário × quantidade + 3 kg de embalagem. Em kit, somar o peso de cada produto.
  > - Pedir desconto citando Rodonaves e Braspress. Fazer cotação reversa com transportadoras da cidade de destino.
  > - Conferir se a transportadora atende a cidade e não é itinerante.
  > - Transportadora nova: olhar a fachada e as avaliações no Google, e fechar só com autorização da direção.
  > - Antes do ok, conferir a pré-nota: CNPJ, CEP, nº de itens, transportadora, peso e volumes.
  > - Às 08h, ligar para as transportadoras com carga em trânsito e anotar quem atendeu.

**C1-A-06 · MELHORIA (decisão do dono) · P38**
- **Documento:** nº 262.
- **Texto pronto para colar:**
  > Imposto retido na SEFAZ de valor baixo: a Promo paga sem envolver o cliente e registra no Finance. Falta o dono definir o teto.
  > Transportadora atrasando entrega de evento: trocar de transporte na cidade "mesmo que o frete fique caro". Falta definir quem aprova o custo extra.

**C1-A-07 · DIVERGÊNCIA HISTÓRICA · P35, DD-06**
- **Documentos:** nº 261 ("Pedido para filiais/PAs: cotar cada unidade") e nº 283, §2.4.
- **Texto pronto para colar:**
  > Até 2024, a Logística cotava o frete de cada filial ou PA separadamente. A DD-06 descartou entregar em várias filiais no mesmo pedido.

**C1-A-08 · DIVERGÊNCIA HISTÓRICA · P40**
- **Documento:** nº 260 `...\Financeiro\processos_financeiro.pdf` (14/03/2024): "CASO A: Empresas: LDC, SJC e Cargill".
- **Texto pronto para colar:**
  > Em 2024, a cobrança vencia 30 dias depois da entrega, e 45 dias para LDC, SJC e Cargill. Hoje vale o boleto de 14 dias contados da entrega completa. Conferir no cadastro do Singu se esses três clientes mantêm prazo especial.

**C1-A-09 · LACUNA · P36/P40 (NF)**
- **Documentos:** nº 260 e o diagrama 285 (emissão de NF pelo Bling, a partir do CNPJ de faturamento).
- **Texto pronto para colar:**
  > Rascunho da NF: Série 1, Simples Nacional, NF-e normal, operação não presencial. Conferir o preço cadastrado do produto. NF com erro se corrige com carta de correção no Bling. O frete entra na NF de venda quando o cliente paga o frete.

**C1-A-10 · LACUNA · P44, §4.15 DP**
- **Documento:** nº 260.
- **Texto pronto para colar:**
  > Folha em 2024:
  > - espelho de ponto fechado com o dia anterior como data final;
  > - vales e empréstimos;
  > - comissão calculada pela planilha individual de vendas de cada vendedor;
  > - conferência do holerite.
  >
  > O dossiê mensal de cada venda (proposta, NF e comprovante) ficava numa pasta do Drive. No sistema novo, ele fica no Finance (DD-07: nenhuma informação sai do sistema).

**C1-A-11 · LACUNA · §4.3, §4.4, P08–P16 (indicadores)**
- **Documento:** nº 327 `Resíduos a Processar 2025\Processo_de_Orçamento_e_Criação_de_artes_e_Pedido (1).pdf`, v1.4 (07/11/2025).
- **Texto pronto para colar:**
  > Metas do processo de orçamento (v1.4):
  > - criar o orçamento em 15–30 min;
  > - 1º layout em 24–48 h;
  > - aprovação da 1ª versão acima de 60%;
  > - aprovação técnica acima de 70%;
  > - menos de 3 ciclos;
  > - conversão acima de 30%;
  > - aprovação financeira acima de 80%;
  > - ciclo total de 5–7 dias.
  >
  > Tempo de criação por complexidade: kit, 30–45 min; logo novo, 60–90 min; várias personalizações, 45–60 min.

**C1-A-12 · DIVERGÊNCIA HISTÓRICA · P09, RN-23**
- **Documento:** nº 327.
- **Texto pronto para colar:**
  > Até nov/2025, o processo limitava o layout a 3 rodadas de correção e cobrava as extras. A RN-23 trocou isso por rodadas sem limite.

**C1-A-13 · DIVERGÊNCIA HISTÓRICA (decisão do dono) · §5.11, RN-16**
- **Documento:** nº 327.
- **Texto pronto para colar:**
  > A v1.4 dava 24 h ao Financeiro para analisar o cadastro; a RN-16 baixou para 2 h úteis. Dois prazos da v1.4 não estão na régua: o Executivo responde dúvidas em 4 h úteis, e o Coordenador de Criação revisa o layout em 2 h. Decidir se entram.

**C1-A-14 · LACUNA (decisão do dono) · P07**
- **Documento:** nº 327.
- **Texto pronto para colar:**
  > A v1.4 previa cobrar taxa de urgência de pedido urgente. Hoje, prazo curto só pede autorização da direção. O dono decide se a taxa volta.

**C1-A-15 · LACUNA · P08–P09**
- **Documento:** nº 327.
- **Texto pronto para colar:**
  > Checklist técnico do layout: 300 dpi e CMYK. As versões do layout são numeradas (v1, v2, v3…). A reprovação usa um motivo de lista fixa. O resultado do orçamento é aprovado, declinado ou recusado. Depois de 3 reprovações, revisar o briefing ou treinar o designer.

**C1-A-16 · LACUNA · P10 (proposta)**
- **Documentos:** nº 358 `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Artes - Criação\processo_criacao_artes.pdf` v2.0 e nº 327.
- **Texto pronto para colar:**
  > Código da proposta = 2 dígitos do vendedor + número sequencial. O nome do arquivo é "código + empresa". O PDF da proposta traz uma página por produto, a tabela de preço por quantidade, as condições de pagamento e o prazo logo abaixo da tabela, e o contato no rodapé.

**C1-A-17 · LACUNA · P01, §4.1**
- **Documento:** nº 266 `...\Prospecção\processo_prospec_cadastro_bitrix.pdf` v1.1.
- **Texto pronto para colar:**
  > Para qualificar uma empresa, olhar: capital social, estrutura física (fotos), nº de colaboradores, posts sobre brindes e nicho (cooperativa agrícola compra mais). A busca começa pelo CNAE. Indicador diário = cadastros ÷ empresas analisadas × 100.

**C1-A-18 · DIVERGÊNCIA HISTÓRICA (risco alto) · P03–P05, §4.2**
- **Documento:** nº 265 `...\Prospecção\processos_prospec_ativa.pdf`: "te presenteamos com frete cortesia".
- **Texto pronto para colar:**
  > O roteiro antigo de prospecção prometia "frete cortesia", apresentava a Promo como "fabricantes e importadores" e tinha meta de 1.000 ligações por dia. **Não reaproveitar** em roteiro de cadência nem em agente de IA. O frete segue a política de 05/11/2026, e a Promo compra sob demanda e personaliza: não fabrica.

**C1-A-19 · MELHORIA · P20**
- **Documento:** nº 359 `...\Artes - Fechamento de Arquivos\processos_artes.pdf` v2.0.
- **Texto pronto para colar:**
  > Se falta a medida ou a área de gravação e o produto já está em SP, o arte-finalista pede à Triagem que meça, em vez de esperar o fornecedor.

**C1-A-20 · MELHORIA · P31–P32, §4.10**
- **Documento:** nº 359.
- **Texto pronto para colar:**
  > Folha de DTF com sobra: avisar Compras para juntar logos de outros pedidos na mesma folha.
  > Silk: deixar vazada a cor igual à do produto e pedir "tinta especial que não solte".
  > Boné: entretela de memória.

**C1-A-21 · LACUNA (decisão do dono) · §5.10**
- **Documento:** nº 258, aba "Virtudes/Skills". O mesmo tema está em C1-B-04 e C1-C-04.
- **Texto pronto para colar:**
  > Regras de conduta de Compras em 2024: feriado não se emenda (as horas são compensadas) e celular é proibido no expediente. O dono decide se valem para todos e se entram no DP V3.

**C1-A-22 · MELHORIA · §5.12, P14**
- **Documentos:** diagramas 272 e 282 (Pedido de venda) e nº 271 `Pedido de venda.txt`.
- **Texto pronto para colar:**
  > Ao fazer o pedido de venda, o sistema confere se há presente no estoque e já o reserva. Se o presente for para mais de um contato do cliente, o vendedor escolhe os nomes. No Champions, a reserva baixa o estoque de presentes do Estoki.

**C1-A-23 · LACUNA · §4.6 (fornecedores)**
- **Documentos:** nº 257 e nº 258.
- **Texto pronto para colar:**
  > Importadoras secundárias citadas em 2024: ASA Comércio, Estrela América do Sul, Esonic, JudyBazar, MM Promocional, Nossos Brindes e Samanta Import. Gravadoras extras: Omniteck e Digital Laser. Conferir no Supply e no Singu se continuam ativas.

**C1-A-24 · DIVERGÊNCIA HISTÓRICA · Parte 1 ou §4.15 (linha do tempo de ferramentas)**
- **Documentos:** nº 309–312 (listas do Salesforce de 09/10/2015) e nº 313 `TAREFAS A CONCLUIR.docx`.
- **Texto pronto para colar:**
  > Antes do Bitrix, a Promo usou o Salesforce (listas de 2015), a Gestão Click e a Tag Plus. Houve planos de SAP Ariba, licitações, protesto via CRA, Reclame Aqui e marketplaces B2B. É só histórico.

**C1-A-25 · MELHORIA · Gifts (P06–P10)**
- **Documentos:** nº 295 `Requisitos Portal\Req funcionais.txt` e nº 268.
- **Texto pronto para colar:**
  > Requisitos do portal de 2023 que não aparecem no Gifts:
  > - vários carrinhos por atendimento (um por pedido);
  > - filtro por prazo de produção;
  > - páginas por segmento;
  > - prazo de entrega calculado por produto;
  > - marca d'água nas imagens.

**C1-A-26 · LACUNA · integrações do Gifts e do Supply; LGPD**
- **Documento:** nº 235 `Organograma e Processos 2026\Tarefas Bitrix - Automação.xlsx`.
- **Texto pronto para colar:**
  > Pendências de automação de 2026: ligar as APIs de XBZ, Spot, Asia e Só Marcas; criar os campos de fornecedor e de transportadora. A tarefa "cadastrar contato do WhatsApp com nascimento, perfil e hobby" precisa passar pela LGPD (V5-38) antes de entrar no Singu.

**C1-A-27 · MELHORIA (baixa) · §4.15 DP/TI**
- **Documentos:** diagramas 243 e 253 (modelos HEFLO genéricos, jun/2022).
- **Texto pronto para colar:**
  > Desligamento: revoga os acessos de TI, recolhe os ativos e verifica débitos com o Financeiro.
  > Férias: suspendem os acessos e avisam 3 dias antes da volta.

**C1-A-28 · LACUNA · P29, P32b, P33**
- **Documentos:** diagrama 316 (Tratamento – chegada do material gravado em SP), nº 283 (§8.4 e §9.6) e diagrama 291.
- **Texto pronto para colar:**
  > Na volta da gravação:
  > 1. O Tratamento confere a qualidade da gravação e conta as peças.
  > 2. O sistema compara a contagem com o pedido de venda (PV) e o pedido de compra (PC). Contagem menor que o PV ou maior que o PC vira "pendente de investigação" e gera uma tarefa a Compras.
  > 3. Se tudo confere, as peças são etiquetadas e vão para uma prateleira endereçada (ex.: A-1), e o sistema cria a tarefa de manuseio. A especificação do manuseio vem na O.S. (ex.: 50 canetas por embalagem).

**C1-A-29 · LACUNA · padrões de tarefa e e-mail**
- **Documento:** nº 297 `Rotinas e Processos\RO\00 - Listagem de Tarefas _ Compromissos _ Rotinas.xlsx`.
- **Texto pronto para colar:**
  > Assunto padrão de e-mail interno: "Arte - Cliente - Pedido"; "Aprovação - Cliente - Pedido"; "Fazer Orçamento - Cliente - Produto - Quantidade - Gravação".
  > Prioridade de 01 (normal) a 04 (urgente).
  > Tarefa mensal de Compras: ler os guias de brindes para captar fornecedores.

### 2.2 Grupo B — Organograma, Departamentos, Tarefas e Metas 2024

**C1-B-01 · LACUNA · §5.11 Régua de prazos; motor de tarefas do Task Gifts**
- **Documentos:** nº 035 `Departamentos\Pipelines - Tarefas - Prazos - Departamentos.xlsx`, mais 036, 037 e 039.
- **Texto pronto para colar:**
  > | **Toda tarefa com prazo — faixas completas** | Antes de vencer: sem prazo → este mês → em 2 semanas → próxima semana → esta semana → prestes a vencer (2 dias antes) → amanhã → hoje (alerta ao coordenador). Depois de "Risco iminente" (+3 dias): **+10 dias**, **+15 dias** e **+30 dias**, sempre com alerta ao coordenador e à direção. Etiquetas: Urgente, Alta prioridade, Atrasado, Evento. O resumo por pessoa e por departamento mostra: paradas, em execução, concluídas, pendências | desenho do dono, `Departamentos\Pipelines - Tarefas - *.xlsx` |

**C1-B-02 · LACUNA · §5.1 e §4.15 Diretoria**
- **Documento:** nº 407 `Tarefas e Metas 2024\Equipe\Time de Rio Verde\00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx`: aba Rotina Diária e linhas L233–234, L252, L473 e L508.
- **Texto pronto para colar:**
  > **Rotina de gestão do Diretor (2024–2025; confirmar para 2026):**
  > - no domingo, monta a lista de tarefas da semana de cada colaborador;
  > - no sábado, faz o alinhamento com os líderes;
  > - faz 1:1 semanal com cada líder e mensal com cada colaborador, com calendário de feedback marcado com antecedência.
  >
  > Em SP, cada coordenador faz uma reunião diária curta com o seu setor, e há treinamento aos sábados, um setor por vez. Tarefas no Task Gifts; 1:1 e feedback no DP V3.

**C1-B-03 · LACUNA · P20–P21, §4.5, §4.6, §5.11**
- **Documentos:** nº 413 `...\Tarefas - Andrielle - Comercial.xlsx` (o conteúdo é a rotina de Compras), L9–L17; nº 406 `...\Tarefas - Vanessa - Compras.xlsx`; nº 420 `...\Tarefas - Matheus - Artes.xlsx`.
- **Texto pronto para colar:**
  > **Rotina diária de Compras (2024):** o pedido que chega do Comercial entra em produção **no mesmo dia**: O.S. fechada, compra feita e prazo de produção conferido. A data de entrega de cada pedido vai para o calendário. Todo dia, Compras:
  > - confere os materiais de evento;
  > - revisa os prazos com cada vendedor;
  > - avisa a Logística e o Financeiro do que sai no dia;
  > - monta a agenda da coordenação de SP;
  > - levanta o material a coletar nas gravadoras.
  >
  > Para a §5.11: | Fechamento da O.S. pela Arte-Final | no mesmo dia em que o pedido chega (regra de 2024; confirmar com o dono) |

**C1-B-04 · LACUNA (decisão do dono) · §5.10**
- **Documentos:** nº 413 (aba Virtudes-Skills), nº 407 (L43, L194, L199) e nº 421 (L53–54). O mesmo tema está em C1-A-21 e C1-C-04.
- **Texto pronto para colar:**
  > **5.10.1 Regras de conduta de 2024 (confirmar se continuam):**
  > - anotar tudo, nunca confiar na memória;
  > - pontualidade;
  > - não se emendam feriados; a folga se compensa em horas;
  > - celular pessoal proibido no expediente;
  > - WhatsApp não se usa para ligação;
  > - guardar o nome de quem atendeu do outro lado;
  > - cada colaborador mantém por escrito a sua rotina: o que faz, como, quando e por quê.

**C1-B-05 · MELHORIA + DIVERGÊNCIA HISTÓRICA · P13–P18, §4.2, §4.3, §5.2**
- **Documentos:** nº 401 `Tarefas e Metas 2024\Tarefas - Time Comercial.xlsx`; nº 415 (SDR); nº 231 `Organograma\PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx`, aba TAREFAS-COMERCIAL, L20.
- **Texto pronto para colar:**
  > O Closer só manda o pedido a Compras quando o cliente já fechou modelo, quantidade e cor; mudança depois disso vira pendência. Endereço de entrega diferente do de faturamento pede conferência dobrada. O pedido leva nome, telefone e e-mail de quem acompanha a entrega. O SDR envia a apresentação da empresa junto com o catálogo do nicho prospectado.
- **Divergência histórica:** em 2024, o prazo curto era autorizado pela "Vanessa ou Joaquim". Hoje, só o Diretor autoriza.

**C1-B-06 · LACUNA · §4.15 Tecnologia e Sistemas, §5.7**
- **Documento:** nº 410 `...\Tarefas - Abner - Tecnologia 2.xlsx`, 185 itens. Também nº 407, L338.
- **Texto pronto para colar:**
  > **Rotina de TI (desenho de 2024):**
  > - Diário: reiniciar links e servidores de RV e SP; testar internet, câmeras, telefonia e Zapp; conferir o backup do celular do WhatsApp de RV.
  > - Semanal: backup do servidor e validação dos protocolos de segurança de Bitrix, Zapp, nuvem e Gmail.
  > - A cada 3 meses: troca de senhas.
  > - Mensal: limpeza de monitores e teclados. Semestral: cabos.
  > - Manutenção preventiva de PCs, celulares e impressoras.
  > - Segurança: verificação em 2 etapas, USB bloqueado, celular pessoal fora dos sistemas, exportação proibida (DD-07), permissões do servidor revistas e termo de recebimento de senhas.
  >
  > O checklist de TI não tem sistema: **[A CONSTRUIR]**.

**C1-B-07 · LACUNA · §4.13, §4.14, §4.15 DP, §4.7; P38**
- **Documentos:** nº 421 `...\Tarefas - Náudia - Financeiro e RH.xlsx`; nº 414 `...\Tarefas - Danila - Diretora Financeiro.xlsx`; nº 418 `...\Tarefas - Gaby - Logística.xlsx`; nº 396.
- **Texto pronto para colar:**
  > **Financeiro (2024):**
  > - contas a pagar levantadas nos dias 01, 10 e 20; a cada semana, definir o que se paga na seguinte;
  > - relatório semanal de inadimplência; o boleto em aberto vai ao vendedor cobrar;
  > - relatório mensal de comissão;
  > - antes de pagar, conferir o holerite de todos e os impostos enviados pelo contador;
  > - cada pedido quitado é conferido contra o extrato; acerto mensal com as gravadoras.
  >
  > **DP:** relatório de horas toda segunda, com saldo positivo ou negativo; espelho de ponto assinado junto com o holerite; extrato de FGTS mensal mostrado ao colaborador.
  >
  > **Logística:** envio por ônibus ou redespacho tem acompanhamento nominal no embarque e no destino, com ligação perto da chegada; a corrida de aplicativo é acompanhada em tempo real; o vendedor é avisado da entrega.

**C1-B-08 · LACUNA · §4.15 Marketing ("sem pessoa identificada")**
- **Documentos:** nº 419 `...\Tarefas - Heloíza - Artes.xlsx`; nº 420; nº 416 e 417; nº 407 (L45, L239, L306).
- **Texto pronto para colar:**
  > **Marketing (rotina de 2023–2024, feita por Artes):**
  > - calendário anual de campanhas e postagens (status, redes, e-mail, SMS, WhatsApp);
  > - stories diários com produtos já personalizados;
  > - um vídeo por semana;
  > - catálogos de fornecedores com a marca Promo;
  > - pasta com o logo de cada cliente, puro e trabalhado;
  > - fotos dos principais fornecedores atualizadas a cada trimestre;
  > - pedido de avaliação no Google depois de um pós-venda positivo.
  >
  > Campanhas pelo Zapp respeitam a RN-17.

**C1-B-09 · LACUNA (decisão do dono) · Task Gifts; Parte 10 (DD nova)**
- **Documentos:** nº 050 `Departamentos\Departamento - Metas - Task Gifts\00 - Task Gifts - Ideias.xlsx`; nº 049; nº 407 (L121, L218–219, L390–391, L401, L408–410).
- **Texto pronto para colar:**
  > **Premiação no desenho do dono:**
  > - a moeda interna é a **Gift Coin**; tarefa atrasada perde pontos a cada dia de atraso;
  > - princípios: pontualidade, foco, disciplina e subordinação;
  > - mudança no regulamento é avisada com 30 dias de antecedência;
  > - no Comercial, os temas são prospecção, ativação de cliente novo e margem, com campanha mensal e troféu mensal e anual (Champions, plano-D24).
  >
  > A forma legal de pagar (PLR ou prêmio com recibo e aditivo de contrato) é **decisão pendente**, com contador e jurídico. O nº 207 (texto genérico sobre PLR/PPR) traz a comissão paritária como etapa.

**C1-B-10 · MELHORIA · Parte 5; Task Gifts; DP V3**
- **Documentos:** nº 393 `Tarefas e Metas 2024\00 - Tarefas - Padrão.xlsx` e nº 407 (L135–143, L258, L472).
- **Texto pronto para colar:**
  > **Ficha do cargo (modelo do dono):** cada cargo tem tarefas da semana (com prioridade), tarefas gerais, rotina diária e virtudes/skills. O manual da função acrescenta: vocabulário, como e por que fazer cada tarefa, desafios comuns e resultado esperado. As 16 fichas de 2024 são a carga inicial dos modelos de tarefa por cargo do Task Gifts, com o cargo vindo do DP V3.
  >
  > Checklists previstos: cotação de frete, fechamento de arquivo, boleto, NF, prospecção, reinício de TI, contratação, desligamento e documentos mensais.

**C1-B-11 · MELHORIA (decisão do dono) · §4.0, ORGANOGRAMA, Parte 10**
- **Documento:** nº 407 (L125, L196, L354–355, L388–389, L394, L439).
- **Texto pronto para colar:**
  > **Estruturas previstas pelo dono e fora da taxonomia (decidir):**
  > - cargo de Sucesso do Cliente, dono do pós-venda, dos atrasos e do material diferente do aprovado;
  > - subárea do Comercial para Feiras e Eventos;
  > - subárea de Licitações, com vendedor próprio;
  > - setor de Gestão da Qualidade e Produtividade;
  > - plano de cargos e salários.
  >
  > Uniforme por setor em SP (2024): verde (Manuseio), azul-marinho (Expedição), verde 2 (Gravação), roxo (Triagem). Ver também C1-C-18.

**C1-B-12 · MELHORIA · §5.12 Presente do comprador**
- **Documentos:** nº 231 (L11); nº 407 (L86, L268, L325); nº 410 (L105); nº 422 `...\Tarefas - Ana - Coordenação SP.xlsx`.
- **Texto pronto para colar:**
  > A lista de presentes do ano é definida no começo do ano. A escolha considera o perfil do comprador, além do valor do pedido. O estoque de presentes em SP tem entrada, saída por pedido e saldo controlados contra desvio (Estoki). O presente fica registrado no cliente e o vendedor é avisado. Junto com a nota vão dois cartões: um de agradecimento e um de aviso ao motorista, com o telefone da Promo.

**C1-B-13 · LACUNA · §4.15 Importação**
- **Documentos:** nº 044 `Departamentos\Departamento - Importação\Material - Diversos\Departamento - Importação - Etapas.pdf` (material de terceiro); nº 043 (Logcomex); nº 407 (L255, L397–398, L463).
- **Texto pronto para colar:**
  > **Importação própria (planejada):**
  > - Indicadores: custo (projetado antes da decisão × adiantamento × custo fechado); prazo total (decisão, negociação, pagamento, produção, viagem, desembaraço, entrega); qualidade (inspeção na fabricação e antes do embarque); zero discrepância de documentos.
  > - Inteligência de mercado: Logcomex.
  > - Pilotos citados: malas de bordo, chapéus, canivetes.
  >
  > Sistema: Supply com Finance — **[A CONSTRUIR]**. Criar a área depende de uma DD nova.

**C1-B-14 · DIVERGÊNCIA HISTÓRICA · Gifts (preço), P05/P07**
- **Documento:** nº 002 `A Organizar 2019\PLANILHA DE CUSTOS.xlsx`. Ver também C1-C-09.
- **Texto pronto para colar:**
  > Componentes do preço em 2019: tarifa do boleto, frete por peça, comissão (5%), imposto (5%) e BV de 10–15% (provavelmente bonificação; NÃO VERIFICADO). Conferir se o markup do Gifts cobre esses itens. O percentual de comissão atual está pendente (DD-32).

**C1-B-15 · LACUNA · P20, P22, P31–P33**
- **Documentos:** nº 407 (L79, L148, L165, L474, L480, L481). Reforço: nº 204 `Material Treinamento - EAG 2025\00 - Material Confidencial.docx` (material de "uso exclusivo da Brasil Marcas"; divulgação é crime).
- **Texto pronto para colar:**
  > **Proteção do projeto do cliente ([A CONSTRUIR]):** todo arquivo fechado leva no rodapé o aviso de que o projeto não pode ser divulgado, e a frase "Expressamente proibido colocar a logomarca do fornecedor/fabricante no nosso material". A O.S. de fabricação segue com um termo: o design é da Promo, a divulgação é proibida e multada, não pode ter etiqueta do fabricante, e ficam escritos prazo do evento, tamanhos, matéria-prima e qualidade. Na produção, quem fez cada etapa fica identificado (no Fast, pelo START do operador).

**C1-B-16 · LACUNA · §4.15 Manutenção/Limpeza; RN-32**
- **Documento:** nº 407 (L18–19, L47, L103–105, L110–111, L242, L271, L272, L327–328, L376–377, L484).
- **Texto pronto para colar:**
  > **Manutenção predial e patrimônio:**
  > - revisão bimestral das máquinas de SP e da mobília de RV;
  > - ar-condicionado limpo uma vez por ano, em junho ou julho;
  > - inventário por setor com plaqueta numerada, assinado pelo coordenador;
  > - manual de abertura e fechamento de cada polo e de ligar e desligar cada máquina;
  > - filtros de linha desligados todo dia;
  > - caixa de primeiros socorros com reposição mensal;
  > - limpeza com roteiro por dia da semana e registro assinado.
  >
  > Sistema: o resto **[A CONSTRUIR]** (patrimônio no Finance, tarefas recorrentes no Task Gifts).

### 2.3 Grupo C — Infraestrutura do prédio de SP, Reformas, Limpeza, Concorrentes e Gestão de Processos 2020

**C1-C-01 · LACUNA · Parte 4, nova seção "Mapa físico de SP" antes da 4.8**
- **Documentos:** nº 141 `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\00 - Prédio Novo - Setores.xlsx` e plantas 133–136.
- **Divergência entre as fontes:** a sala de laser fica no 2º andar no nº 141, mas no subsolo na planta 133 e na lista 194.
- **Texto pronto para colar:**
  > **Mapa físico de SP (planejamento 2024–2025; conferir no local).** O prédio tem 6 departamentos com setor físico: Gravação, Estoque e Triagem, Manuseio e Embalagem, Expedição, Manutenção de Máquinas e Equipamentos, e Copa, Limpeza e Conservação.
  > - **Subsolo:** costura, fornos de decalque, serigrafia (têxtil, vinílica plana e rotativa), tampografia, sala de telas, lavador de telas, laser, compressores, ferramentas, consertos e repintura.
  > - **Térreo:** recebimento (Studio Recebe 01–05), triagem (bancadas 01–06), estoque de revenda, almoxarifado de insumos, **estoque de não conformidade** (a quarentena da RN-34), **estoque de amostras personalizadas**, expedição (EXP 01–03, BOX 01–16), refeitório, lavanderia e despensa.
  > - **1º andar:** manuseio e embalagem; servidor de rede.
  > - **2º andar:** aplicação, hot stamping, impressão digital, prensa térmica, sublimação de canecas.
  > - **Almoxarifados:** o 01 guarda caixas de papelão; o 02 guarda tintas, solventes e telas, e fica trancado.

**C1-C-02 · LACUNA (com divergência) · §4.10; `FICHAS-POR-TECNICA.md` ("número físico de máquinas NÃO VERIFICADO"); RN-32**
- **Documentos:** nº 141 (aba MÁQUINAS GRAV.); nº 167 `...\Instalação Elétrica\Listagem de Máquina - Consumo Elétrico.xlsx` (L15–17: "Laser Fiber 30W - F01..F03"); nº 169 (pneumático); planta 133.
- **Texto pronto para colar:**
  > **Parque de máquinas de SP (planilhas 2024–2025; conferir no físico):**
  > - lasers fiber: 5 (F01–F03 de 30 W; F04–F05 de 50 W); lasers CO₂ de mesa, CO₂ de corte e UV;
  > - silk cilíndrico: SK-20 ×2 e CNC-30 ×1;
  > - silk plano automático: para caixas e para agendas;
  > - silk têxtil: carrosséis manual, semiautomático e automático, e 5 berços térmicos;
  > - tampografia: 4;
  > - hot stamping: 1 automática;
  > - prensas térmicas: PP 600 Dual ×3, mais 1 no manuseio; PTP-15 ×2; PL22A ×1; transfer cilíndrico; prensa de 4 bandejas;
  > - fornos de decalque: 4;
  > - sublimação de canecas: 3 bancadas;
  > - a comprar: plotter de recorte, UV, DTF têxtil e DTF UV.
  >
  > **Divergência:** o Bitrix tem Fiber FB01–04 (4 máquinas); as planilhas mostram 5.

**C1-C-03 · LACUNA · §4.11, §4.12 (postos e equipamentos)**
- **Documentos:** nº 141 (abas MÁQUINAS EMB, MÁQUINAS EXP, BANCADAS e ESTAÇÃO PC); nº 149; nº 167; nº 169.
- **Texto pronto para colar:**
  > - **Manuseio:** 16 bancadas (Manuseio 01–16), 6 seladoras manuais, 6 shrink manuais, 3 shrink automáticas (túnel 380 V), 3 embaladoras flow-pack, esteiras com contador.
  > - **Expedição:** 6 bancadas de contagem; 3 studios EXP, cada um com PC, 2 monitores, impressora térmica e impressora laser; 3 fechadoras automáticas de caixa (planejadas); balança; 8 pallets de envio.
  > - **Gravação:** 7 mesas iluminadas com marcação a laser.
  >
  > Esses nomes de posto servem de cadastro de estúdio e estação no Fast e no Estoki: [A CONSTRUIR].

**C1-C-04 · LACUNA (decisão do dono) · §5.10**
- **Documentos:** nº 325 `Reforma e Melhorias - Empresa\São Paulo\Tarefas - Finalizar - São Paulo.xlsx` (aba Placas); nº 318; nº 322; nº 141 (L46–66); nº 194 (L447).
- **Texto pronto para colar:**
  > **Regras do chão de fábrica (placas de SP e RV, 2023–2025; confirmar antes de virar RN):**
  > - celular pessoal e smartwatch proibidos no expediente; objetos pessoais no armário;
  > - pausa de lanche de 10 min, em horário diferente por setor;
  > - sem conversas paralelas;
  > - acesso a outro andar só com autorização;
  > - elevador de carga proibido para pessoas;
  > - porta-pallets só pelo responsável do setor;
  > - EPI obrigatório;
  > - o motorista de coleta desce o veículo de ré.

**C1-C-05 · LACUNA · §4.15 Manutenção, §4.10, §5.7**
- **Documentos:** nº 163 `...\Incêndios - Prevenção\Melhorias - Incêndio - Prevenção.xlsx` e nº 194 `...\Tarefas Finalizar Prédio\Tarefas - Finalizar Prédio - São Paulo - 2025 - Oficial.xlsx`.
- **Texto pronto para colar:**
  > **Prevenção de incêndio (SP):**
  > - extintor de CO₂ ao lado de cada máquina com risco de fogo, e treinamento de quem as opera;
  > - brigada treinada com os bombeiros;
  > - placas fotoluminescentes e luzes de emergência;
  > - sensor de fumaça na sublimação e exaustão de fumaça no laser;
  > - área do elevador de carga demarcada.
  >
  > Responsável: Manutenção (hoje sem titular).

**C1-C-06 · LACUNA · §4.15 Manutenção (o manual diz "só máquinas de gravação")**
- **Documentos:** nº 141; nº 325; nº 194; nº 322; nº 167; nº 169.
- **Texto pronto para colar:**
  > A Manutenção de Máquinas e Equipamentos de SP cobre também:
  > - seladoras, shrink, fechadoras de caixa, paleteiras e elevador de carga;
  > - compressores e rede de ar (com filtros de água);
  > - ar-condicionado e climatizadores (11 aparelhos);
  > - fornos de decalque;
  > - consertos e repintura epóxi;
  > - sala de ferramentas.
  >
  > Cada máquina tem ficha de instalação: potência, voltagem (220/380 V), disjuntor, cabo e consumo de ar.

**C1-C-07 · MELHORIA · §4.14 patrimônio (RN-32), §5.5**
- **Documento:** nº 194 (L440–441 e L541).
- **Texto pronto para colar:**
  > Cada máquina, equipamento e móvel de SP recebe departamento e número. O **coordenador do setor assina o termo e valida item a item**. Bancadas e cadeiras do manuseio levam o nome do colaborador; paleteiras e carrinhos são identificados por setor.

**C1-C-08 · MELHORIA · §4.10, §4.11 (fotos, RN-35)**
- **Documentos:** nº 194 (L254), nº 193 (L17–18) e nº 200.
- **Texto pronto para colar:**
  > Todo studio de gravação e toda bancada de manuseio tem um quadro branco de 0,60 × 0,60 m como fundo das fotos obrigatórias (peça piloto, perdas, material finalizado). O prédio prevê uma sala de fotos.

**C1-C-09 · DIVERGÊNCIA HISTÓRICA · P07, §4.3**
- **Documento:** nº 072 `Gestão de Processos 2020\Elaboração de Preços\Porcentagem de Valores de Venda.xlsx`.
- **Texto pronto para colar:**
  > Em 2020, o preço de venda usava fatores por grupo de produto: CH-CH 1,5; CH-M 1,4; CT-P 1,2; GRAV-T 1,2. As siglas não têm legenda. Vale a regra atual do P07.

**C1-C-10 · LACUNA (decisão do dono) · §4.1, §4.15 Marketing**
- **Documentos:** nº 015 `Concorrentes\Modelagem de Negócio de Brindes - PNL.xlsx`, nº 013 e nº 016.
- **Texto pronto para colar:**
  > **Inteligência competitiva (modelo do dono):**
  > - cotar o mesmo produto, na mesma tiragem, em até 100 concorrentes, medindo margem, modelo de orçamento, tempo de resposta e qualidade do vendedor;
  > - levantar as políticas de arte, amostra, garantia, frete, pagamento e prazo de cada um;
  > - acompanhar as redes dos concorrentes e prospectar os clientes que eles divulgam;
  > - o dono previa um "Departamento de Modelagem" com 2 pessoas.
  >
  > **Decisão pendente:** o documento prevê cotar com nome e e-mail fictícios.
- **Alerta de dado pessoal:** os nº 007 e 011 têm perfis pessoais de funcionários de concorrentes. Não migrar para nenhum sistema.

**C1-C-11 · LACUNA · §4.1 (ICP e segmentos); coleções do Gifts**
- **Documentos:** nº 019 a 027 `Concorrentes\00 - Modelagem - Concorrentes - Produtos - Nichos\`.
- **Texto pronto para colar:**
  > Nichos mapeados pelo dono: cooperativas de crédito (Sicoob, Sicredi); onboarding de colaboradores (plataforma online, com manuseio e logística); kits gourmet; kits premium; ecológicos; agro; aromatizadores; RH; kit de entrega de chaves para construtoras. Cada nicho tem lista de concorrentes e de sites de inspiração.

**C1-C-12 · LACUNA · §4.6; mostruário**
- **Documentos:** nº 066–071 `Gestão de Processos 2020\Aquisição de Amostras\*.xlsx` e nº 141 (setor "Estoque – Amostras Personalizadas").
- **Texto pronto para colar:**
  > **Mostruário próprio:** Compras compra amostras de cada fornecedor (XBZ, Spot Gifts, Luga Agendas, Bolsas de Fábrica, Cutelaria Bianchi), registrando código, produto, quantidade e preço. É diferente da amostra para cliente (P14). Compra pelo Supply, guarda pelo Estoki.

**C1-C-13 · LACUNA · §4.11, §4.12 (padrões de embalagem)**
- **Documentos:** nº 075 `Gestão de Processos 2020\Embalagens\Tamanhos de Sacos PP.xlsx`; nº 076 e 077 (fichas de caixa); nº 323; nº 194 (L345).
- **Texto pronto para colar:**
  > **Padrões de embalagem (2011–2020; conferir):**
  > - saco PP: canetas 20×25 cm; bonés 20×30; mochilas 40×60;
  > - caixas com código: Cx 23 (400×90×250 mm, onda E); CX 47 (510×320×100 mm, onda C);
  > - caixa personalizada só com o layout assinado pelo cliente, depois de conferidos texto, acentuação, numeração e logo;
  > - insumos: fita kraft, fita personalizada, fita de cetim, almofada de ar, laço.

**C1-C-14 · MELHORIA (decisão do dono) · §4.2, §4.15 Marketing**
- **Documento:** nº 065 `Gestão de Processos 2020\DATAS COMEMORATIVAS.xlsx` (cerca de 90 datas, 2018).
- **Texto pronto para colar:**
  > Calendário comercial de datas comemorativas, incluindo dias de profissões (Advogado 11/08, Contador 22/09, Secretária 30/09, Médico 18/10…), para campanhas por segmento. Falta definir quem cuida do calendário e com quanta antecedência sai cada campanha.

**C1-C-15 · LACUNA · §4.15 Limpeza e Conservação, §5.7**
- **Documentos:** nº 141 (aba SETOR, L56–62); nº 325 (aba Limpeza); nº 194 (L416–418); nº 202 `Limpeza e Conservação\São Paulo\Lista de Compras - Mensal\Lista de Compras Mensal - São Paulo.xlsx`.
- **Texto pronto para colar:**
  > **Copa, Limpeza e Conservação (SP):** cuida de refeitório e cozinha, lavanderia, despensa e banheiros. Rotinas:
  > - lavar as caixas d'água;
  > - dedetização e iscas permanentes;
  > - limpar e encerar o piso;
  > - lavar as caixas plásticas;
  > - lixo separado: orgânico só nas lixeiras pequenas; lixeira grande em cada bancada e pequena em cada laser.
  >
  > A lista mensal de compras de SP vai ao Supply. A periodicidade das rotinas não está definida.

**C1-C-16 · LACUNA (decisão do dono) · §4.0, ORGANOGRAMA (o manual põe Comercial, Artes e Compras só em RV)**
- **Documentos:** nº 194 (L210, L495, L536, L562); nº 193 (L8); nº 141 (L24); nº 138 (L17).
- **Texto pronto para colar:**
  > O plano do prédio de SP (2025) prevê:
  > - sala comercial para 3 vendedores;
  > - sala de prospecção;
  > - sala de compras com 6 posições;
  > - sala de treinamento com videochamada;
  > - quarto para a equipe de RV;
  > - 2 salas para Artes, Financeiro, Auditoria, RH, Desenvolvimento de Sistemas e Gestão de Processos.
  >
  > Decidir se SP terá áreas comerciais e administrativas.

**C1-C-17 · LACUNA · Parte 2 / §4.13 (empresa emissora)**
- **Documento:** nº 323 `Reforma e Melhorias - Empresa\São Paulo\Promo Brindes - SP.xlsx`, aba Contábil.
- **Texto pronto para colar:**
  > Empresa de SP: nome fantasia Promo Brindes; razão social Brasil Marcas – Importação, Indústria e Comércio de Brindes Ltda; CNAEs 1813-0 (serigrafia) e 4689-3 (atacado de brindes). Situação atual NÃO VERIFICADA.

**C1-C-18 · MELHORIA · Parte 1 (cultura); DP (uniformes)**
- **Documentos:** nº 078 `Gestão de Processos 2020\Gestão de Pessoas e Processos\IDEIAS.xlsx`; nº 320 `Reforma e Melhorias - Empresa\Rio Verde\Uniforme\Uniformes.xlsx`; nº 325.
- **Texto pronto para colar:**
  > **Missão:** "Produtos de qualidade, preços competitivos, antes do prazo combinado, encantando clientes."
  > **Frases das placas:** "Excelência em cada detalhe", "Fazer bem feito para fazer apenas 1 vez", "Foco na tarefa!".
  > **Uniformes de RV:** 4 cores, cada uma com uma frase. Em SP, a cor é por setor (C1-B-11).

**C1-C-19 · MELHORIA (decisão do dono) · Visão V2, §4.15 TI**
- **Documentos:** nº 162 `...\Câmeras - Monitoramento\Tarefas - Câmeras - Monitoramento.xlsx`; nº 194; nº 139 `...\Prédio Novo\Principais Desafios.xlsx`.
- **Texto pronto para colar:**
  > **Câmeras de SP:**
  > - câmera geral por setor e câmera por bancada ou máquina;
  > - câmeras externas e foto de todo veículo na carga e descarga;
  > - uma TV com as câmeras para cada coordenador;
  > - detecção de ausência ligada ao painel de produtividade;
  > - gravação na nuvem e alarme ligado à sirene.
  >
  > **Ponto sensível (LGPD e trabalhista):** o documento prevê câmera no acesso aos banheiros para medir o tempo de cada pessoa. Decisão do dono, com o jurídico.

**C1-C-20 · MELHORIA · P20, §4.5 (impressos gráficos)**
- **Documento:** nº 079 `Gestão de Processos 2020\Gestão de Pessoas e Processos\Manual - Fechamento Arquivo.pdf` (cartilha de uma gráfica terceira).
- **Texto pronto para colar:**
  > Arquivo para impressão gráfica (tags, cartões, caixas):
  > - fontes em curvas;
  > - tudo em CMYK, imagens com pelo menos 300 dpi;
  > - sem "preto carregado" acima de 320%; texto em K 100;
  > - máscara à parte para verniz;
  > - salvar em PDF/X-1a.

### 2.4 Grupo D — material de terceiros, listas de contatos e arquivos fora do tipo

**C1-D-01 · LACUNA de cobertura · `COBERTURA-DAS-FONTES.md` §4**
- **Documento:** `Avulsos 2025\Fluxos de Trabalho PromoBrindes.wav` (21,9 MB, 09/06/2025). Não foi lido: é áudio e não há transcritor no ambiente.
- O nome bate com o caderno NotebookLM "fluxos de trabalho" já citado na cobertura. Provavelmente é o resumo em áudio desse caderno: NÃO VERIFICADO.
- **Texto pronto para colar:**
  > `Visão\Gestão\Avulsos 2025\Fluxos de Trabalho PromoBrindes.wav` (áudio de jun/2025, provável resumo do caderno NotebookLM "fluxos de trabalho"): não transcrito. Transcrever antes de dar a fatia por encerrada.

**C1-D-02 · MELHORIA (LGPD) · §4.15 Marketing; DD-07**
- **Documentos:** nº 080–088 `Gestão de Processos 2020\Mailchimp\*`, lidos só pelo cabeçalho. São bases de e-mail marketing de 2020: um export de membros do Mailchimp com cerca de 2 mil e-mails, exports do Google e do Yahoo, e planilhas de cerca de 300 a 2.700 linhas com e-mail e empresa.
- Também nº 108–110: modelos de importação do Insightly e do Google Contatos.
- **Texto pronto para colar:**
  > Há bases antigas de e-mail marketing (Mailchimp, 2020) e de contatos (Google, Yahoo, Insightly) no servidor. Elas não entram no Singu nem no Zapp sem base legal e opt-in (LGPD, V5-38). O Insightly foi um CRM anterior ao Bitrix e entra na linha do tempo de ferramentas (C1-A-24).

**C1-D-03 · DIVERGÊNCIA HISTÓRICA · P32, RN-12**
- **Documento:** `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Compras\markmap.html` (mapa mental do processo de Compras, set/2024): "Amostra deve ser aprovada antes da produção em massa".
- **Texto pronto para colar:**
  > Em 2024, toda gravação terceirizada exigia amostra aprovada antes da produção. A RN-12 limitou a peça piloto aos casos em que o cliente pede. Na gravação externa, a conferência da 1ª peça por foto continua (V5-29).

**C1-D-04 · MELHORIA · §4.6, P31–P32b (gravação externa no Supply)**
- **Documento:** exportações `...\Compras\Ordens de Compra - 2025\*.html` (jan–jul/2025, com AuditLog), lidas só pelo cabeçalho.
  - Controle da gravação: PEDIDO, EMPRESA, PRODUTO, QTD PEDIDO, QTD COMPRA, QTD PRODUZIDA, GRAVAÇÃO, TIPO GRAVAÇÃO, DATA ENV., DATA RETIRADA.
  - Filtro de Compras: EVENTO, DATA ENTREGA, PEDIDO, EMPRESA, PRODUTO, VENDEDOR, STATUS.
- **Texto pronto para colar:**
  > Em 2025, Compras controlava a gravação externa numa planilha mensal com: quantidade do pedido, quantidade comprada, quantidade produzida pela gravadora, tipo de gravação, data de envio e data de retirada. Também tinha um filtro por evento e data de entrega. O acompanhamento da gravação externa no Supply precisa desses mesmos campos, para a conta de perdas da RN-13. As planilhas de jan–jul/2025 são fonte para migrar o histórico.

**C1-D-05 · MELHORIA (baixa; não é regra do dono) · §4.15 DP/RH (DP V3 `/recrutamento`)**
- **Documentos:** nº 057 `Departamentos\Material - Diversos\692202593-POP-Recrutamento-e-Selecao.pdf`, nº 055 e nº 058 (modelos de terceiros), e nº 056 (fluxo).
- **Texto pronto para colar:**
  > Boas práticas de mercado para o recrutamento no DP V3 (sugestão; confirmar com o dono):
  > - a vaga só abre com requisição do gestor e descrição do cargo;
  > - contrato de experiência de 45 + 45 dias, com aviso ao gestor antes da renovação e avaliação aos 90 dias;
  > - entrevista de desligamento;
  > - seleção em 3 análises: perfil, RH e gestor.

## 3. Lista completa dos arquivos da fatia (prova de cobertura)

As colunas são nº, caminho relativo a `\\192.168.1.200\Gestão\40 - SISTEMAS\Visão\Gestão\`, bytes, situação e nota. "Duplicata idêntica" significa mesmo MD5 do arquivo indicado, cujo conteúdo foi lido.

| nº | Arquivo | Bytes | Situação | Nota |
|---|---|---|---|---|
| 001 | `A Organizar 2019\fluxograma-gtd-para-produtividade.pdf` | 248167 | lido por estrutura | Fluxograma GTD genérico (imagem), material de terceiro |
| 002 | `A Organizar 2019\PLANILHA DE CUSTOS.xlsx` | 13638 | lido integralmente | Planilha de custos 2019: cálculo de preço unitário (compra, gravação, boleto, transporte, comissão 5%, imposto 5%, BV, lucro, valor sugerido) — achado C1-B-14 |
| 003 | `Avulsos 2022\Administrativo - 2022 - Sucesso.xlsx` | 8898 | lido integralmente | Administrativo 2022: 1 linha "Padronizar atalhos no Windows para todos" — sem processo novo (ideia repetida em 407 L131-132) |
| 004 | `Concorrentes\1713965169BRINDES CORPORATIVOS - CESTA PREMIUM 2023.pdf` | 3097614 | lido por estrutura | Catálogo de concorrente (cestas/kits corporativos, cases de clientes); material de terceiro, sem processo da Promo |
| 005 | `Concorrentes\Concorrentes - Captação Produtos.xlsx` | 16115 | lido por estrutura | Lista de ~45 sites de concorrentes para captação de produtos (só URLs) |
| 006 | `Concorrentes\Concorrentes - Facebook - Inspiração.xlsx` | 13396 | lido integralmente | Modelo de planilha de inspiração de concorrentes (1 URL) |
| 007 | `Concorrentes\Concorrentes - Goiás.xlsx` | 12360 | lido por estrutura | Concorrentes em Goiás + aba com perfis pessoais de funcionários de concorrente (dado pessoal de terceiros; não copiado) |
| 008 | `Concorrentes\Concorrentes - Goiânia.xlsx` | 13314 | lido integralmente | 3 concorrentes de Goiânia (URLs) |
| 009 | `Concorrentes\Concorrentes - Inspiração00.xlsx` | 13733 | lido integralmente | ~20 concorrentes de inspiração (URLs) |
| 010 | `Concorrentes\Concorrentes - Rio Verde GO.xlsx` | 13398 | lido integralmente | Concorrente de Rio Verde (URLs de redes sociais) |
| 011 | `Concorrentes\Concorrentes - Sicoob.xlsx` | 12555 | lido por estrutura | Concorrentes Sicoob + mesma aba de perfis pessoais de funcionários de concorrente (dado pessoal de terceiros) |
| 012 | `Concorrentes\MERCADO_concorrencia.pdf` | 480567 | lido integralmente | Guia Sebrae genérico sobre análise da concorrência (terceiro) |
| 013 | `Concorrentes\Modelagem - Concorrentes - Listagem 2.xlsx` | 78055 | lido integralmente | Listagem de concorrentes + roteiro do que levantar (preço, políticas de arte/amostra/garantia/frete/pagamento/prazo, tempo de resposta) |
| 014 | `Concorrentes\Modelagem - Concorrentes - Listagem.xlsx` | 12238 | lido por estrutura | Concorrentes com CNPJ e CNAE principal (~50 linhas, repetitivo) |
| 015 | `Concorrentes\Modelagem de Negócio de Brindes - PNL.xlsx` | 11216 | lido integralmente | Modelagem de negócio: cotação anônima em 100 concorrentes, gravar atendimento, criar Departamento de Modelagem (2 pessoas) |
| 016 | `Concorrentes\Sites Concorrentes - Inspiração - Copia.xlsx` | 9355 | lido integralmente | Site de concorrente eleito como referência ("copiar tudo") |
| 017 | `Concorrentes\Sites Concorrentes - Inspiração.xlsx` | 9355 | duplicata idêntica de 016 |  |
| 018 | `Concorrentes\Sites Fornecedores e Concorrentes para Análise.xlsx` | 9145 | lido integralmente | Sites de fornecedores (XBZ, Spot, Asia, Só Marcas…) e concorrentes para análise |
| 019 | `Concorrentes\00 - Modelagem - Concorrentes - Produtos - Nichos\00 - Modelagem - Concorrentes - Produtos - Nichos.xlsx` | 11480 | lido integralmente | Concorrentes por nicho (Sicoob/Sicredi, onboarding com manuseio e logística, kits gourmet/premium, ecológicos) |
| 020 | `Concorrentes\00 - Modelagem - Concorrentes - Produtos - Nichos\Modelagem - Concorrente - Kit de Entrega de Chave - Construtoras.xlsx` | 14006 | lido integralmente | Concorrentes do nicho kit entrega de chaves (construtoras) |
| 021 | `Concorrentes\00 - Modelagem - Concorrentes - Produtos - Nichos\Modelagem - Concorrente - Kit Gourmet - Alimentos.xlsx` | 15448 | lido por estrutura | Fornecedores/concorrentes de kits gourmet (pimentas, temperos, cachaça…; só URLs) |
| 022 | `Concorrentes\00 - Modelagem - Concorrentes - Produtos - Nichos\Modelagem - Concorrente - Kits.xlsx` | 15066 | lido integralmente | Concorrentes de kits/plataformas de presente corporativo (URLs) |
| 023 | `Concorrentes\00 - Modelagem - Concorrentes - Produtos - Nichos\Modelagem - Concorrentes - Agro.xlsx` | 14252 | lido integralmente | Concorrentes do nicho agro (URLs) |
| 024 | `Concorrentes\00 - Modelagem - Concorrentes - Produtos - Nichos\Modelagem - Concorrentes - Aromatizadores.xlsx` | 13993 | lido integralmente | Concorrentes de aromatizadores (2 URLs) |
| 025 | `Concorrentes\00 - Modelagem - Concorrentes - Produtos - Nichos\Modelagem - Concorrentes - Ecologia.xlsx` | 15958 | lido por estrutura | ~28 concorrentes de brindes ecológicos (URLs e telefones comerciais) |
| 026 | `Concorrentes\00 - Modelagem - Concorrentes - Produtos - Nichos\Modelagem - Concorrentes - Premium.xlsx` | 13944 | lido integralmente | Concorrente premium (1 URL) |
| 027 | `Concorrentes\00 - Modelagem - Concorrentes - Produtos - Nichos\Modelagem - Concorrentes - RH.xlsx` | 14022 | lido integralmente | Concorrentes do nicho RH (2 URLs) |
| 028 | `Concorrentes\Catálogos - Modelagem\Catálogo 2023 - 1° Semestre.pdf` | 7253473 | lido por estrutura | Catálogo de concorrente 2023 (41 p., quase sem texto); só referência visual |
| 029 | `Concorrentes\Catálogos - Modelagem\LUKKA -  Kits Corporativos 2023 (2).pdf` | 10866474 | lido por estrutura | Catálogo LUKKA Kits Corporativos 2023 (concorrente): serviços oferecidos — pesquisar fornecedor, qualidade, receber/embalar/montar, armazenar, enviar a clientes e colaboradores |
| 030 | `Concorrentes\Catálogos - Modelagem\Remind_CatalogoHigh.pdf` | 86424996 | lido por estrutura | Catálogo Remind (concorrente), 91 p.; referência de produto |
| 031 | `Concorrentes\Catálogos - Modelagem\MBA - No Brinde - Portugal\2020.pdf` | 73548493 | lido por estrutura | Catálogo No Brinde Portugal 2020, 373 p.; referência |
| 032 | `Concorrentes\Catálogos - Modelagem\Unity Brindes\Unity Brindes - 2020-2021 Catálogo WEB.pdf` | 43662992 | excluído | Catálogo Unity Brindes 2020-21: PDF protegido (criptografado), não abre sem senha; catálogo de concorrente |
| 033 | `Construção e Estrutura 2020\Listagem - Lojas de Materiais Elétricos e Hidráulicos - Rio Verde.xlsx` | 9666 | lido integralmente | Lista de lojas de material elétrico/hidráulico em Rio Verde (fornecedores de obra) |
| 034 | `Departamentos\00 - Sistemas - Modelagem - Pipeline - Gestão de Tarefas.xlsx` | 10775 | lido integralmente | Lista de links de softwares de gestão de tarefas/BPM (ClickUp, Monday, Pipefy, Heflo, Bizagi...) — só pesquisa de mercado |
| 035 | `Departamentos\Pipelines - Tarefas - Prazos - Departamentos.xlsx` | 10851 | lido integralmente | Pipeline Tarefas-Prazos: régua de vencimento com 14 faixas (até "30 dias após") e alertas Coordenador/CEO — achado C1-B-01 |
| 036 | `Departamentos\Pipelines - Tarefas - Prioridade.xlsx` | 10361 | lido integralmente | Pipeline Tarefas-Prioridade: etiquetas Urgente, Alta Prioridade, Atrasado, Evento — achado C1-B-01 |
| 037 | `Departamentos\Pipelines - Tarefas - Resumo Geral - Departamentos.xlsx` | 10416 | lido integralmente | Pipeline Resumo Geral: Tarefas Paradas, Em Execução, Concluídas, Pendências — achado C1-B-01 |
| 038 | `Departamentos\Pipelines - Tarefas - Status.xlsx` | 10361 | duplicata idêntica de 036 | Pipelines - Tarefas - Status.xlsx |
| 039 | `Departamentos\Pipelines - Tarefas - Tags - Etiquetas.xlsx` | 10538 | lido integralmente | Pipeline Tags/Etiquetas: 4 etiquetas + 9 hashtags motivacionais (#BoraBaterMeta...) — achado C1-B-01 |
| 040 | `Departamentos\Pipelines - Tarefas - Tipo.xlsx` | 10361 | duplicata idêntica de 036 | Pipelines - Tarefas - Tipo.xlsx |
| 041 | `Departamentos\Plataforma - Educação - Corporativa.xlsx` | 10540 | lido integralmente | Lista de links de plataformas de educação corporativa — só pesquisa de mercado (Multiplixe já cobre) |
| 042 | `Departamentos\Sistema - Biometria - Open Source.xlsx` | 10629 | lido integralmente | Links sobre biometria/reconhecimento facial open source (título da aba "Motivo perda negócio" é resto de modelo) — só pesquisa |
| 043 | `Departamentos\Departamento - Importação\03 - Sistemas - Modelagem - Departamento - Importação\00 - Sistemas - Modelagem - Importação.xlsx` | 9082 | lido integralmente | Modelagem Importação: só o link Logcomex (inteligência de comércio exterior) — achado C1-B-13 |
| 044 | `Departamentos\Departamento - Importação\Material - Diversos\Departamento - Importação - Etapas.pdf` | 2731378 | lido integralmente | PDF de terceiro (Grupo IB) "Gestão do Departamento de Importação": cargos, 14 frentes, KPIs custo/prazo/qualidade/discrepância — achado C1-B-13 |
| 045 | `Departamentos\Departamento - Manutenção\00 - Sistemas - Modelagem - Manutenção.xlsx` | 9046 | lido integralmente | Modelagem Manutenção: só o título "SISTEMA" (vazio) |
| 046 | `Departamentos\Departamento - Marketing\03 - Sistemas - Modelagem - Departamento - Marketing\Sistemas - Modelagem - Marketing.xlsx` | 9046 | duplicata idêntica de 045 | Sistemas - Modelagem - Marketing.xlsx (vazio) |
| 047 | `Departamentos\Departamento - Metas - Task Gifts\00 - Sistemas - Modelagem - Software - Incentivo.xlsx` | 9990 | lido integralmente | Modelagem Software de Incentivo (Task Gifts): links de plataformas de incentivo/benefícios — pesquisa de mercado |
| 048 | `Departamentos\Departamento - Metas - Task Gifts\00 - Sistemas - Modelagem - Software - Remuneração Variável.xlsx` | 9404 | lido integralmente | Modelagem Remuneração Variável: links (Mereo, Splitc, Qulture...) — pesquisa; ligado ao achado C1-B-09 |
| 049 | `Departamentos\Departamento - Metas - Task Gifts\00 - Task Gifts - Ideias - Prêmios.xlsx` | 9510 | lido integralmente | Task Gifts - Ideias de prêmios (recarga, crédito iFood/Uber/mercado, eletrônicos, viagem) — achado C1-B-09 |
| 050 | `Departamentos\Departamento - Metas - Task Gifts\00 - Task Gifts - Ideias.xlsx` | 9257 | lido integralmente | Task Gifts - Ideias: tarefa atrasada consome pontos por dia; app; moeda "Gift Coin" — achado C1-B-09 |
| 051 | `Departamentos\Departamento - Processos\Pipeline - Processo - Melhoria Continua.xlsx` | 10318 | lido integralmente | Pipeline Gestão de Acessos: só cabeçalho (vazio) |
| 052 | `Departamentos\Departamento - Tecnologia e Sistemas\Departamento - Sistemas\01 - Pipelines - Sistemas\Pipeline - Sistemas - Gestão - Acessos.xlsx` | 10318 | duplicata idêntica de 051 | Pipeline - Sistemas - Gestão - Acessos.xlsx (vazio) |
| 053 | `Departamentos\Departamento - Tecnologia e Sistemas\Departamento - Sistemas\01 - Pipelines - Sistemas\Pipeline - Sistemas - Liberação - Acessos.xlsx` | 10333 | lido integralmente | Pipeline Liberação de Acessos: só cabeçalho (vazio) |
| 054 | `Departamentos\Material - Diversos\584135441-ALTA-PERFORMACE.pdf` | 6330668 | lido por estrutura | E-book "Equipe de alta performance" (J&A Holding), material de terceiro |
| 055 | `Departamentos\Material - Diversos\615937981-Modelo-DESCRICAO-DE-CARGO.docx` | 789570 | lido por estrutura | Modelo de descrição de cargo de terceiro (COMM7, Analista de RH Jr.) |
| 056 | `Departamentos\Material - Diversos\644637549-FLUXO-RECRUTAMENTO-E-SELECAO-pdf.pdf` | 92161 | lido integralmente | Fluxo genérico de recrutamento e seleção (5 etapas; 3 análises: perfil, RH, gestor) — terceiro |
| 057 | `Departamentos\Material - Diversos\692202593-POP-Recrutamento-e-Selecao.pdf` | 332761 | lido por estrutura | POP de recrutamento e seleção de terceiro (INTS, PO.GRH.003): requisição de pessoal, experiência 45+45 dias, avaliação aos 90 dias |
| 058 | `Departamentos\Material - Diversos\95308213-Descricao-de-cargos-coordenador-de-RH (1).pdf` | 85624 | lido por estrutura | Descrição de cargo Coordenador de RH (modelo PwC), terceiro |
| 059 | `Departamentos\Material - Diversos\95308213-Descricao-de-cargos-coordenador-de-RH.pdf` | 85624 | duplicata idêntica de 058 |  |
| 060 | `Departamentos\Material - Diversos\bitrix24_rpa_no_bitrix24_como_automatizar_tarefas_rotineiras.pdf` | 4663696 | lido por estrutura | Guias do Bitrix24 (RPA e Tarefas), só imagem, 8 p. cada; material do fornecedor |
| 061 | `Departamentos\Material - Diversos\bitrix24_tarefas_no_bitrix24.pdf` | 4882018 | lido por estrutura | Guias do Bitrix24 (RPA e Tarefas), só imagem, 8 p. cada; material do fornecedor |
| 062 | `Gestão de Processos 2020\Bonés - Nome de Cada Parte.pdf` | 3881673 | lido integralmente | Catálogo de terceiro de aviamentos para boné (botão, viés, aba, regulador, filmes termocolantes); só imagem, lido pela imagem |
| 063 | `Gestão de Processos 2020\Brindes - Pvc.xlsx` | 9847 | lido integralmente | Brindes de PVC fabricados: faixas de tiragem por produto (50 a 1.000) |
| 064 | `Gestão de Processos 2020\Como montar uma fábrica de brindes.pdf` | 5153750 | lido por estrutura | Guia Sebrae "Como montar uma fábrica de brindes" (33 p., genérico de terceiro) |
| 065 | `Gestão de Processos 2020\DATAS COMEMORATIVAS.xlsx` | 12647 | lido integralmente | Calendário de datas comemorativas para vendas (2018, ~90 datas) |
| 066 | `Gestão de Processos 2020\Aquisição de Amostras\Compras Cutelaria Bianchi - Mostruários.xlsx` | 8204 | lido integralmente | Mostruário Cutelaria Bianchi: 2 códigos |
| 067 | `Gestão de Processos 2020\Aquisição de Amostras\Compras Xbz - Mostruários.xlsx` | 10634 | lido integralmente | Compra de mostruário XBZ: ~35 produtos com código |
| 068 | `Gestão de Processos 2020\Aquisição de Amostras\Listagem de Aquisição de Amostras - Xbz - Outubro 2016.xlsx` | 9824 | lido integralmente | Aquisição de amostras XBZ out/2016: ~24 produtos |
| 069 | `Gestão de Processos 2020\Aquisição de Amostras\Relação de Mostruário - Aquisição - Bolsas de Fábrica.xlsx` | 9079 | lido integralmente | Mostruário Bolsas de Fábrica: códigos, produto e preço |
| 070 | `Gestão de Processos 2020\Aquisição de Amostras\Relação de Mostruário - Aquisição - Luga Agendas.xlsx` | 9271 | lido integralmente | Mostruário Luga Agendas: agendas, calendários PVC, caixinhas |
| 071 | `Gestão de Processos 2020\Aquisição de Amostras\Relação de Mostruário - Aquisição - Spot Gifts.xlsx` | 11028 | lido por estrutura | Mostruário Spot Gifts: ~40 códigos com descrição técnica |
| 072 | `Gestão de Processos 2020\Elaboração de Preços\Porcentagem de Valores de Venda.xlsx` | 9440 | lido integralmente | Porcentagem de valores de venda: fatores 1,5 / 1,4 / 1,2 / 1,2 por sigla de grupo (2020) |
| 073 | `Gestão de Processos 2020\Elaboração de Preços\Tabela de Preços Aquarella Print - Impressões e Gravações.xlsx` | 9564 | lido integralmente | Tabela de preços de gravação de terceiro (Aquarella Print): tampografia, UV e laser em canetas por faixa |
| 074 | `Gestão de Processos 2020\Embalagens\Design de Embalagem.pdf` | 3045937 | lido por estrutura | Livro genérico "Design de Embalagem" (24 p., terceiro) |
| 075 | `Gestão de Processos 2020\Embalagens\Tamanhos de Sacos PP.xlsx` | 9484 | lido integralmente | Tamanhos de saco PP por produto (canetas, bonés, mochilas) |
| 076 | `Gestão de Processos 2020\Embalagens\Embalagens para Produtos\Caixas\Cx 23 - 400 x 90 x 250 - Onda E.pdf` | 148858 | lido integralmente | Ficha de cartonagem Cx 23 (maleta 400x90x250, onda E) com aprovação de layout do cliente |
| 077 | `Gestão de Processos 2020\Embalagens\Embalagens para Produtos\Caixas\CX 47 - 510 x 320 x 100 - Onda C.pdf` | 292350 | lido integralmente | Ficha de cartonagem CX 47 (notebook 510x320x100, onda C) com aprovação de layout do cliente |
| 078 | `Gestão de Processos 2020\Gestão de Pessoas e Processos\IDEIAS.xlsx` | 8570 | lido integralmente | IDEIAS: missão da empresa, WhatsApp como marketing |
| 079 | `Gestão de Processos 2020\Gestão de Pessoas e Processos\Manual - Fechamento Arquivo.pdf` | 1976434 | lido integralmente | Cartilha de fechamento de arquivo de gráfica terceira (CMYK, curvas, preto carregado, PDF/X-1a, acabamentos) |
| 080 | `Gestão de Processos 2020\Mailchimp\dds email.txt` | 2572 | lido por estrutura | Listas de e-mail/contatos do Mailchimp (2020): só cabeçalho lido — dado pessoal de contatos; base de e-mail marketing antiga |
| 081 | `Gestão de Processos 2020\Mailchimp\facebook email.txt` | 53132 | lido por estrutura | Listas de e-mail/contatos do Mailchimp (2020): só cabeçalho lido — dado pessoal de contatos; base de e-mail marketing antiga |
| 082 | `Gestão de Processos 2020\Mailchimp\gmail email.txt` | 2174 | lido por estrutura | Listas de e-mail/contatos do Mailchimp (2020): só cabeçalho lido — dado pessoal de contatos; base de e-mail marketing antiga |
| 083 | `Gestão de Processos 2020\Mailchimp\google.csv` | 1436662 | lido por estrutura | Listas de e-mail/contatos do Mailchimp (2020): só cabeçalho lido — dado pessoal de contatos; base de e-mail marketing antiga |
| 084 | `Gestão de Processos 2020\Mailchimp\members_export_83a80e042c.csv` | 212209 | lido por estrutura | Listas de e-mail/contatos do Mailchimp (2020): só cabeçalho lido — dado pessoal de contatos; base de e-mail marketing antiga |
| 085 | `Gestão de Processos 2020\Mailchimp\Pasta1.xlsx` | 31406 | lido por estrutura | Listas de e-mail/contatos do Mailchimp (2020): só cabeçalho lido — dado pessoal de contatos; base de e-mail marketing antiga |
| 086 | `Gestão de Processos 2020\Mailchimp\Pasta2.xlsx` | 80056 | lido por estrutura | Listas de e-mail/contatos do Mailchimp (2020): só cabeçalho lido — dado pessoal de contatos; base de e-mail marketing antiga |
| 087 | `Gestão de Processos 2020\Mailchimp\Pasta3 - alterada.xlsx` | 53882 | lido por estrutura | Listas de e-mail/contatos do Mailchimp (2020): só cabeçalho lido — dado pessoal de contatos; base de e-mail marketing antiga |
| 088 | `Gestão de Processos 2020\Mailchimp\yahoo_contacts.csv` | 148362 | lido por estrutura | Listas de e-mail/contatos do Mailchimp (2020): só cabeçalho lido — dado pessoal de contatos; base de e-mail marketing antiga |
| 089 | `Gestão de Processos 2020\Manual - Pabx - Telefone - Motorola\222235_1438714404158.pdf` | 781071 | lido por estrutura | Manual do telefone sem fio Motorola AURI3500 (fabricante) |
| 090 | `Gestão de Processos 2020\Manual - Servidor-Nas\Link - D-Link.txt` | 42 | excluído | Atalho de 42 bytes para o painel do NAS D-Link (endereço de rede); sem conteúdo de processo |
| 091 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Atualização de Firmware.pdf` | 1581404 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 092 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Backup NAS para NAS.pdf` | 1486993 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 093 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Backup NAS para USB.pdf` | 732541 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 094 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Backup USB para NAS.pdf` | 787748 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 095 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Configuração Data e Hora.pdf` | 971699 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 096 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Configuração do Dispositivo.pdf` | 818170 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 097 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Configuração FTP.pdf` | 1229624 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 098 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Configuração geral do Sistema.pdf` | 1862817 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 099 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Criação de grupos.pdf` | 1716606 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 100 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Criação de pastas.pdf` | 2652479 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 101 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Criação de usuários.pdf` | 1721905 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 102 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - DNS Dinâmico (DDNS).pdf` | 772288 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 103 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Gerenciamento de energia.pdf` | 986172 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 104 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Mapeamento no Windows 7.pdf` | 932534 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 105 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Mapeamento no Windows 8.pdf` | 980102 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 106 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Mapeamento no Windows XP.pdf` | 980661 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 107 | `Gestão de Processos 2020\Manual - Servidor-Nas\Manual - Pacote de Linguagem.pdf` | 1128780 | lido por estrutura | Manuais do servidor NAS D-Link DNS-320L (firmware, backup, usuários, pastas, FTP, DDNS, mapeamento no Windows) — fabricante |
| 108 | `Gestão de Processos 2020\Planilhas Padrão de Importação\Contatos Google - Tabela Padrão.xlsx` | 23770 | lido por estrutura | Modelos de importação de contatos (Google Contatos, Insightly contatos e organizações): só cabeçalho |
| 109 | `Gestão de Processos 2020\Planilhas Padrão de Importação\Planilha Padrão de Importação - Insightly - Contatos.xlsx` | 5933 | lido por estrutura | Modelos de importação de contatos (Google Contatos, Insightly contatos e organizações): só cabeçalho |
| 110 | `Gestão de Processos 2020\Planilhas Padrão de Importação\Planilha Padrão de Importação - Insightly - Organizações.xlsx` | 5758 | lido por estrutura | Modelos de importação de contatos (Google Contatos, Insightly contatos e organizações): só cabeçalho |
| 111 | `Gestão por Processos 2025\114917738-Analise-de-Negocios-para-Curiosos.pdf` | 1335469 | lido por estrutura | E-books/apostilas de gestão por processos, análise de negócios, KPIs e planejamento estratégico (terceiros) |
| 112 | `Gestão por Processos 2025\13349263-Apostila-de-Gestao-de-Processos.pdf` | 18450634 | lido por estrutura | E-books/apostilas de gestão por processos, análise de negócios, KPIs e planejamento estratégico (terceiros) |
| 113 | `Gestão por Processos 2025\348195899-O-Analista-de-Negocios.pdf` | 7681984 | lido por estrutura | E-books/apostilas de gestão por processos, análise de negócios, KPIs e planejamento estratégico (terceiros) |
| 114 | `Gestão por Processos 2025\383523052-Gestao-e-Mapeamento-de-Processos-Amostra-pdf (1).pdf` | 1085348 | lido por estrutura | E-books/apostilas de gestão por processos, análise de negócios, KPIs e planejamento estratégico (terceiros) |
| 115 | `Gestão por Processos 2025\383523052-Gestao-e-Mapeamento-de-Processos-Amostra-pdf.pdf` | 1085348 | duplicata idêntica de 114 |  |
| 116 | `Gestão por Processos 2025\421656173-Gestao-de-Processos.pdf` | 430961 | lido por estrutura | E-books/apostilas de gestão por processos, análise de negócios, KPIs e planejamento estratégico (terceiros) |
| 117 | `Gestão por Processos 2025\431794934-Kpis-Gestao-de-Processos.pdf` | 1831110 | lido por estrutura | E-books/apostilas de gestão por processos, análise de negócios, KPIs e planejamento estratégico (terceiros) |
| 118 | `Gestão por Processos 2025\472948303-Gestao-Por-Processos-Na-Pratica-Claudio-Pires.pdf` | 3240035 | lido por estrutura | E-books/apostilas de gestão por processos, análise de negócios, KPIs e planejamento estratégico (terceiros) |
| 119 | `Gestão por Processos 2025\707472010-Gestao-Por-Processos-Na-Pratica-Claudio-Pires.pdf` | 1112994 | lido por estrutura | E-books/apostilas de gestão por processos, análise de negócios, KPIs e planejamento estratégico (terceiros) |
| 120 | `Gestão por Processos 2025\844948266-guia-passo-a-passo-planejamento-estrategico-atualizado (1).pdf` | 7538427 | lido por estrutura | E-books/apostilas de gestão por processos, análise de negócios, KPIs e planejamento estratégico (terceiros) |
| 121 | `Infraestrutura - Prédio SP\Comprar Material\Comprar - Material - Construção.xlsx` | 8967 | lido integralmente | Lista de material de construção (só cabeçalho) |
| 122 | `Infraestrutura - Prédio SP\Comprar Material\Comprar - Material - Elétrico - 02.xlsx` | 10290 | lido integralmente | Compra de material elétrico 02 (obra SP) |
| 123 | `Infraestrutura - Prédio SP\Comprar Material\Comprar - Material - Elétrico.xlsx` | 9923 | lido integralmente | Compra de material elétrico (obra SP) |
| 124 | `Infraestrutura - Prédio SP\Comprar Material\Comprar - Material - Pintura.xlsx` | 9331 | lido integralmente | Compra de material de pintura (obra SP) |
| 125 | `Infraestrutura - Prédio SP\Comprar Material\Comprar - Material - Pneumático.xlsx` | 9142 | lido integralmente | Compra de material pneumático (tubulação de ar comprimido) |
| 126 | `Infraestrutura - Prédio SP\Comprar Material\Comprar - Material - Serralheria.xlsx` | 8967 | duplicata idêntica de 121 |  |
| 127 | `Infraestrutura - Prédio SP\Comprar Material\Instalação Elétrica - Ar Condicionado.docx` | 15803 | lido integralmente | Pontos elétricos por sala (quarto, sala de treinamento, refeitório, sala comercial, administrativa) |
| 128 | `Infraestrutura - Prédio SP\Comprar Material\Listagem Compras - Ar Condicionado - São Paulo.xlsx` | 10825 | lido integralmente | Ferramentas/insumos para instalar ar-condicionado |
| 129 | `Infraestrutura - Prédio SP\Comprar Material\Serviços - Mezanino - Valores - Pagamentos - Serralheria.xlsx` | 10594 | lido integralmente | Serviços e pagamentos de serralheria do mezanino e porta-pallet (jun/2025) |
| 130 | `Infraestrutura - Prédio SP\Flats - Container\catalogo_13.pdf` | 4263191 | lido por estrutura | Catálogo técnico Eternit de placas cimentícias (56 p., terceiro) |
| 131 | `Infraestrutura - Prédio SP\Flats - Container\Fornecedores - Container.xlsx` | 13346 | lido integralmente | Modelo vazio de fornecedores de container |
| 132 | `Infraestrutura - Prédio SP\Flats - Container\Fornecedores - Placas Cimentícias.xlsx` | 14748 | lido integralmente | Fornecedores de placas cimentícias (URLs) |
| 133 | `Infraestrutura - Prédio SP\Plantas\Planta - SubSolo.pdf` | 1176117 | lido integralmente | Planta subsolo SP (texto do PDF): sala de laser (LF-02..LF-05), DTF, sublimação, manuseio com seladoras/shrink, estoques 01/02 |
| 134 | `Infraestrutura - Prédio SP\Plantas\Planta - Térreo - Frente.pdf` | 695939 | lido integralmente | Planta térreo-frente SP: BOX 01–16, EXP 01–03, recebimento, triagem, entradas de produção, caixas de papelão |
| 135 | `Infraestrutura - Prédio SP\Plantas\Planta - Térreo.pdf` | 5538119 | lido integralmente | Planta térreo SP: Recebe 01–05, Triagem 01–06, rampa, passarelas, estoque pallet |
| 136 | `Infraestrutura - Prédio SP\Plantas\triagem.pdf` | 3416784 | lido integralmente | Planta da triagem (versão de 135) |
| 137 | `Infraestrutura - Prédio SP\Prédio Novo\Aquisições.xlsx` | 9085 | lido integralmente | Aquisições do prédio (extintores, máquina de lavar, decoração) |
| 138 | `Infraestrutura - Prédio SP\Prédio Novo\Melhorias - Prédio - São Paulo.xlsx` | 10308 | lido integralmente | Melhorias do prédio SP (lixeiras, cobertura, solar, sinalização, cores por sala) |
| 139 | `Infraestrutura - Prédio SP\Prédio Novo\Principais Desafios.xlsx` | 9396 | lido integralmente | Principais desafios de SP (internet, comunicação RV–SP, câmeras, material sumido, foco) |
| 140 | `Infraestrutura - Prédio SP\Prédio Novo\Tarefas - Internet.xlsx` | 9016 | lido integralmente | Tarefas de internet (só cabeçalho) |
| 141 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\00 - Prédio Novo - Setores.xlsx` | 23667 | lido integralmente | Prédio novo SP: departamentos, setores por andar, máquinas de gravação/embalagem/expedição, bancadas, estações de PC, regras gerais |
| 142 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Almoxarifado - Insumos.xlsx` | 9740 | lido integralmente | Almoxarifado de insumos (só cabeçalho) |
| 143 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Consertos e Repintura.xlsx` | 10014 | lido integralmente | Modelo de setor (equipamentos de manuseio) copiado para todos os setores |
| 144 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Costura.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 145 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Estoque - Dispensa - Alimentos - Limpeza - Conservação.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 146 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Estoque - Revenda.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 147 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Expedição.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 148 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Laser.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 149 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Manuseio e Embalagens.xlsx` | 13185 | lido integralmente | Setor Manuseio e Embalagens: equipamentos e redes de água/energia/ar |
| 150 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Prensa Térmica.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 151 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Refeitório e Cozinha.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 152 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Sala de Compressores.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 153 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Serigrafia - Gravação de Telas.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 154 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Serigrafia - Lavador Telas.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 155 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Serigrafia Têxtil.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 156 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Serigrafia Vinílica - Plana.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 157 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Serigrafia Vinílica - Rotativa.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 158 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Tampografia.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 159 | `Infraestrutura - Prédio SP\Prédio Novo\00 - Setores\Instalação - Triagem.xlsx` | 10014 | duplicata idêntica de 143 |  |
| 160 | `Infraestrutura - Prédio SP\Prédio Novo\Climatização - Ventilação\Melhorias - Climatização - Ventilação.xlsx` | 9469 | lido integralmente | Climatização/ventilação por andar |
| 161 | `Infraestrutura - Prédio SP\Prédio Novo\Câmeras - Monitoramento\Aquisições - Câmeras - Monitoramento.xlsx` | 9016 | duplicata idêntica de 140 |  |
| 162 | `Infraestrutura - Prédio SP\Prédio Novo\Câmeras - Monitoramento\Tarefas - Câmeras - Monitoramento.xlsx` | 10188 | lido integralmente | Câmeras: objetivos (visão geral, por bancada, externas, TVs para líderes, detecção de face/ausência) |
| 163 | `Infraestrutura - Prédio SP\Prédio Novo\Incêndios - Prevenção\Melhorias - Incêndio - Prevenção.xlsx` | 9441 | lido integralmente | Prevenção de incêndio (extintor CO2 por máquina, treinamento, brigada, placas, luz de emergência) |
| 164 | `Infraestrutura - Prédio SP\Prédio Novo\Instalação Elétrica\19022020 - Tabela do Eletricista 2023 - Leitura.pdf` | 7496049 | lido por estrutura | Tabela de queda de tensão de fabricante de cabos (terceiro) |
| 165 | `Infraestrutura - Prédio SP\Prédio Novo\Instalação Elétrica\CLIMATIZADOR GOAR FLORIPA rev. 10.pdf` | 902194 | lido por estrutura | Manual/garantia de climatizador GOAR (terceiro) |
| 166 | `Infraestrutura - Prédio SP\Prédio Novo\Instalação Elétrica\Instalação Elétrica - Projeto.xlsx` | 10491 | lido integralmente | Projeto de instalação elétrica (redes principal/secundária, aterramento, tomadas industriais) |
| 167 | `Infraestrutura - Prédio SP\Prédio Novo\Instalação Elétrica\Listagem de Máquina - Consumo Elétrico.xlsx` | 12644 | lido integralmente | Consumo elétrico por máquina (prensas, silk, lasers, tampo, hot stamping, shrink 380 V) |
| 168 | `Infraestrutura - Prédio SP\Prédio Novo\Instalação Elétrica\Prensa Térmica - PP 600 Dual.pdf` | 980715 | lido integralmente | Ficha da prensa térmica PP 600 Smart Dual (fabricante) |
| 169 | `Infraestrutura - Prédio SP\Prédio Novo\Instalação Pneumática\Listagem de Máquina - Consumo Ar Comprimido - Pneumático.xlsx` | 10990 | lido integralmente | Consumo de ar comprimido por máquina |
| 170 | `Infraestrutura - Prédio SP\Prédio Novo\Internet\Aquisições - Internet.xlsx` | 8949 | lido integralmente | Aquisições de internet (só cabeçalho) |
| 171 | `Infraestrutura - Prédio SP\Prédio Novo\Segurança\Segurança - Melhorias - Prédio - São Paulo.xlsx` | 9151 | lido integralmente | Segurança: grades, concertina, proteção dos relógios de energia |
| 172 | `Infraestrutura - Prédio SP\Resíduos a Processar 2024\dgysxg2pjb6u3nlu4wpd.pdf` | 225301 | lido por estrutura | Planta de imóvel ofertado por imobiliária (3 pisos), avaliação de imóvel |
| 173 | `Infraestrutura - Prédio SP\Resíduos a Processar 2024\Lista de Compras.xlsx` | 9627 | lido integralmente | Lista de compras de obra (serralheria, pintura de piso) |
| 174 | `Infraestrutura - Prédio SP\Resíduos a Processar 2024\planta predio armando arruda 2428.pdf` | 913402 | lido integralmente | Planta de regularização do prédio de SP (5 pavimentos + mezanino); só imagem, lido pela imagem |
| 175 | `Infraestrutura - Prédio SP\Resíduos a Processar 2024\19-09-2024\Cerca Concertina Com 20 Metros + Kit De Instalação.pdf` | 22744 | lido integralmente | DANFE de compra de concertina (documento fiscal) |
| 176 | `Infraestrutura - Prédio SP\Resíduos a Processar 2024\19-09-2024\Kit 10 Mts De Lança Cortante Para Proteção De Muro Mandíbula (1).pdf` | 7365 | lido integralmente | DANFE de compra de lança de proteção de muro |
| 177 | `Infraestrutura - Prédio SP\Resíduos a Processar 2024\19-09-2024\Kit 10 Mts De Lança Cortante Para Proteção De Muro Mandíbula.pdf` | 7370 | lido integralmente | DANFE de 2ª compra de lança de proteção de muro (outra nota, mesmo fornecedor e produto do 176) |
| 178 | `Infraestrutura - Prédio SP\Resíduos a Processar 2025\lote e recuos .pdf` | 48443 | lido integralmente | Croqui de lote 20x25 m; só imagem, lido pela imagem; fora do escopo |
| 179 | `Infraestrutura - Prédio SP\Resíduos a Processar 2025\Pedido para infra Caixa e conduletes (1).docx` | 1911554 | lido integralmente | Pedido de material de infra (conduletes, abraçadeiras) |
| 180 | `Infraestrutura - Prédio SP\Resíduos a Processar 2025\Pedido para infra Caixa e conduletes.docx` | 1911554 | duplicata idêntica de 179 |  |
| 181 | `Infraestrutura - Prédio SP\Resíduos a Processar 2025\planta.pdf` | 357063 | lido integralmente | Planta de casa residencial; só imagem, lido pela imagem; fora do escopo |
| 182 | `Infraestrutura - Prédio SP\Resíduos a Processar 2025\Relação_de_vidros_subsolo.xlsx` | 5950 | lido integralmente | Medidas de vidros do subsolo |
| 183 | `Infraestrutura - Prédio SP\Resíduos a Processar 2025\so lote.pdf` | 52317 | lido integralmente | Croqui de lote (igual ao 178); só imagem; fora do escopo |
| 184 | `Infraestrutura - Prédio SP\Resíduos a Processar 2025\TRIAGEM ULTIMA ALTERAÇÃO DEIVE 00 (1).pdf` | 127690 | lido integralmente | Planta da triagem/serigrafia (última alteração do coordenador de gravação): paletes, máquinas, porta-paletes, mezanino |
| 185 | `Infraestrutura - Prédio SP\Resíduos a Processar 2025\Vidros - Tamanhos - Ajustados (1).xlsx` | 9431 | lido integralmente | Medidas de vidros ajustadas |
| 186 | `Infraestrutura - Prédio SP\Resíduos a Processar 2025\Vidros - Tamanhos - Ajustados.xlsx` | 9431 | duplicata idêntica de 185 |  |
| 187 | `Infraestrutura - Prédio SP\Resíduos a Processar 2025\RESÍDUOS A PROCESSAR\fundacao (2)-Model.pdf` | 274930 | lido integralmente | Planta de fundação de edificação; só imagem, lido pela imagem; fora do escopo |
| 188 | `Infraestrutura - Prédio SP\Resíduos a Processar Joaquim\20240325100646.csv` | 426 | lido integralmente | Custo médio do m² de construção (IBGE) |
| 189 | `Infraestrutura - Prédio SP\Resíduos a Processar Joaquim\20240710121855736b977bcea1e20db05e2f055830748f.pdf` | 2579178 | lido por estrutura | Planta de feira agropecuária (estandes de expositores); referência de evento |
| 190 | `Infraestrutura - Prédio SP\Tarefas Finalizar Prédio\Tarefas - Finalizar Prédio - Adesivos - Elizeu - 2025.xlsx` | 9566 | lido integralmente | Tarefas de adesivos para finalizar o prédio (2025) |
| 191 | `Infraestrutura - Prédio SP\Tarefas Finalizar Prédio\Tarefas - Finalizar Prédio - Pintura - Beto - 2025.xlsx` | 9546 | lido integralmente | Tarefas de pintura para finalizar o prédio (2025) |
| 192 | `Infraestrutura - Prédio SP\Tarefas Finalizar Prédio\Tarefas - Finalizar Prédio - Serralheria - 2025.xlsx` | 10888 | lido integralmente | Tarefas de serralheria para finalizar o prédio (2025) |
| 193 | `Infraestrutura - Prédio SP\Tarefas Finalizar Prédio\Tarefas - Finalizar Prédio - São Paulo - 2025 - Etapa 01 - Deive - Oficial.xlsx` | 17655 | lido integralmente | Tarefas etapa 01 (coordenador de gravação) para finalizar o prédio |
| 194 | `Infraestrutura - Prédio SP\Tarefas Finalizar Prédio\Tarefas - Finalizar Prédio - São Paulo - 2025 - Oficial.xlsx` | 43522 | lido integralmente | Tarefas Finalizar Prédio SP 2025 Oficial (~560 tarefas: TI, segurança, sinalização, salas, câmeras, inventário) |
| 195 | `Infraestrutura - Prédio SP\Tarefas Finalizar Prédio\Tarefas - Finalizar Prédio - São Paulo - 2025 - Rodrigo.pdf` | 1685725 | lido integralmente | Croqui de câmeras/protetores/interfone (texto do PDF) |
| 196 | `Infraestrutura - Prédio SP\Tarefas Finalizar Prédio\Tarefas - Finalizar Prédio - São Paulo - 2025 - Rodrigo.xlsx` | 16655 | lido integralmente | Tarefas por responsável (eletricista) para finalizar o prédio |
| 197 | `Infraestrutura - Prédio SP\Tarefas Finalizar Prédio\Tarefas - Individuais - Finalizar Prédio - 02.xlsx` | 18116 | lido integralmente | Cronograma individual de tarefas de obra por equipe (versão 02) |
| 198 | `Infraestrutura - Prédio SP\Tarefas Finalizar Prédio\Tarefas - Individuais - Finalizar Prédio.xlsx` | 21405 | lido integralmente | Cronograma individual de tarefas de obra por equipe (inclui tarefas de TI do coordenador de gravação) |
| 199 | `Infraestrutura - Prédio SP\Tarefas Finalizar Prédio\Resíduos a Processar\Tarefas - Finalizar Prédio - São Paulo - 2025 - Copia.xlsx` | 35666 | lido por estrutura | Cópia antiga da lista 194: diferença comparada por diff; só tarefas de compra/obra já retiradas da Oficial |
| 200 | `Infraestrutura - Prédio SP\Tarefas Finalizar Prédio\Resíduos a Processar\Tarefas - Finalizar Prédio - São Paulo - 2025(Recuperado Automaticamente).xlsx` | 42358 | lido por estrutura | Versão "Recuperado" da lista 194: diff; diferença só em compras/obra (+ sala de fotos, iluminação de studios) |
| 201 | `Infraestrutura - Prédio SP\Tarefas Finalizar Prédio\Resíduos a Processar\Tarefas - Finalizar Prédio - São Paulo - 2025.xlsx` | 42557 | lido por estrutura | Versão anterior da lista 194: diff; diferença só em compras/obra (cadeiras, TVs, alarme) |
| 202 | `Limpeza e Conservação\São Paulo\Lista de Compras - Mensal\Lista de Compras Mensal - São Paulo.xlsx` | 10069 | lido integralmente | Lista de compras mensal de SP (1 item) |
| 203 | `Lixo 2019\the-business-model-canvas.pdf` | 39208 | lido por estrutura | Business Model Canvas (Strategyzer), modelo em branco |
| 204 | `Material Treinamento - EAG 2025\00 - Material Confidencial.docx` | 15687 | lido integralmente | Aviso de confidencialidade do material de treinamento: "uso exclusivo da Brasil Marcas", divulgação é crime (links jurídicos) |
| 205 | `Material Treinamento - EAG 2025\519515053-mapa-acelerador-empresarial-old.pdf` | 1528618 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 206 | `Material Treinamento - EAG 2025\534996677-Checklist-Resumo-da-Aula-01-Jornada-Empresa-sem-caos.pdf` | 5948825 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 207 | `Material Treinamento - EAG 2025\553586112-PROGRAMA-DE-PARTIPACAO-NOS-RESULTADOS.docx` | 17962 | lido integralmente | Texto genérico sobre PLR/PPR (participação nos resultados): metas, comissão paritária; sem números da Promo |
| 208 | `Material Treinamento - EAG 2025\562434937-programa-acelerador-empresarial.docx` | 62172 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 209 | `Material Treinamento - EAG 2025\602621365-Manual-do-Locaweber-2022.pdf` | 3102223 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 210 | `Material Treinamento - EAG 2025\610480162-Apostila-Advanced-Executive-Coaching-v6.pdf` | 54843677 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 211 | `Material Treinamento - EAG 2025\612634326-Como-usar-a-matriz-nine-box-de-forma-estrategica-na-gestao-de-desempenho.pdf` | 354722 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 212 | `Material Treinamento - EAG 2025\646325619-Livro-Mentalidade-Vencedora-e4e47f7d30f04402825de72e5409f6fa.pdf` | 1586827 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 213 | `Material Treinamento - EAG 2025\649362651-Ebook-Marcus-Marques-V4-old2.pdf` | 1524706 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 214 | `Material Treinamento - EAG 2025\654785037-endomarketing-1.pdf` | 170258 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 215 | `Material Treinamento - EAG 2025\664073774-As-ferramentas-para-reorganizar-a-sua-empresa-agora-mesmo-3-9.pdf` | 23189638 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 216 | `Material Treinamento - EAG 2025\666836347-A-metodologia-Falconi-para-profissionalizacao-de-empresas.pdf` | 7192850 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 217 | `Material Treinamento - EAG 2025\677855120-Alta-performance-sacadas-para-alavancar-estrate-gias.pdf` | 7502750 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 218 | `Material Treinamento - EAG 2025\692147808-Vende-c-Modulo-1.pdf` | 8465488 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 219 | `Material Treinamento - EAG 2025\703388865-A-arte-de-falar-e-fazer-Geronimo-Theml.pdf` | 2231895 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 220 | `Material Treinamento - EAG 2025\704740257-ebook-PDI-na-pratica-1.pdf` | 995729 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 221 | `Material Treinamento - EAG 2025\705209697-Um-novo-Jeito-de-Ensinar-e-Influenciar-Pessoas-Ariovaldo-Alberto-Silva-Jr.pdf` | 2182490 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 222 | `Material Treinamento - EAG 2025\705543575-Gestor-Pela-Primeira-Vez-Loren-Belker.pdf` | 2835044 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 223 | `Material Treinamento - EAG 2025\706268728-01-Apostila-Imersao-EAG.pdf` | 14262350 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 224 | `Material Treinamento - EAG 2025\707477843-Diretrizes-Grupo-Acelerador.pdf` | 54401 | lido integralmente | Missão/visão/valores do grupo acelerador EAG (terceiro), 1 p. |
| 225 | `Material Treinamento - EAG 2025\712442602-Apaixone-se-pelo-problema-nao-pela-solucao-Traduzido-Uri-Levine.pdf` | 12832561 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 226 | `Material Treinamento - EAG 2025\730058610-Unbound-Marketing.pdf` | 16833490 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 227 | `Material Treinamento - EAG 2025\812224970-Detox-de-dopamina-Thibaut-Meurisse.pdf` | 1702560 | lido por estrutura | Material do curso EAG 2025 (Empresa Autogerenciável) e e-books de gestão, vendas, coaching, marketing e liderança (terceiros) |
| 228 | `Organograma\Listagem de Colaboradores.xlsx` | 10196 | lido integralmente | Listagem de colaboradores (cidade e nome; tem coluna de sexo, não reproduzida) — só retrato de pessoas, já coberto pelo ORGANOGRAMA (ORG24) |
| 229 | `Organograma\Organograma - Promo Brindes - Rio Verde.xlsx` | 19925 | lido integralmente | Organograma RV set/2024: 11 departamentos, 23 pessoas — já usado no anexo ORGANOGRAMA; nada novo |
| 230 | `Organograma\Organograma - Promo Brindes - São Paulo.xlsx` | 14235 | lido integralmente | Organograma SP set/2024: Manuseio 17, Triagem 3, Expedição 3, Gravação 4, Limpeza 1, com coordenações — já usado; nada novo |
| 231 | `Organograma\PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx` | 287924 | lido integralmente | PROCESSOS E ESTRUTURA: polos, departamentos, tarefas Comercial/Financeiro/Logística — já usado; sobra pequena nos achados C1-B-05 e C1-B-12 |
| 232 | `Organograma\Time Promo Brindes - 2M.xlsx` | 10221 | lido integralmente | Time Promo Brindes 2M (jun/2023): vagas planejadas por cargo (12 comerciais, 4 SDR, 4 arte final...) — já usado (T23) |
| 233 | `Organograma e Processos 2026\Campos - Pedido - O.S..xlsx` | 9544 | lido integralmente | Campos do pedido/O.S. (prioridade automática pela data, vendedor pela carteira, material de evento, entrega≠faturamento) — já no dossiê Visão §11; sem achado novo |
| 234 | `Organograma e Processos 2026\Departamentos - Promo Brindes.xlsx` | 9655 | lido integralmente | 17 departamentos 2026 — já na Parte 4 (taxonomia/organograma) |
| 235 | `Organograma e Processos 2026\Tarefas Bitrix - Automação.xlsx` | 10941 | lido integralmente | 13 tarefas Bitrix-Automação (APIs XBZ/Spot/Asia/Só Marcas, contatos com nascimento/hobby) — achado C1-A-26 |
| 236 | `Organograma e Processos 2026\Rotinas e Processos\Portal_Promo_Doc_BPMN (1).pdf` | 371807 | lido integralmente | BPMN Portal 23/10/2023 (=371); versão anterior de 283, diferença só de redação 8.5–8.7 |
| 237 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Atendimento Cliente.pdf` | 177714 | lido por estrutura | HEFLO genérico jun/2022 Atendimento — modelo de exemplo, sem dado da Promo |
| 238 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Cadastro de Fornecedores.pdf` | 157436 | lido por estrutura | HEFLO genérico Cadastro de Fornecedores (lembrete 7 dias contrato) — modelo de exemplo |
| 239 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Compra de Materiais e Serviços.pdf` | 208600 | lido por estrutura | HEFLO genérico Compra de materiais/serviços — modelo de exemplo |
| 240 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Contas a Pagar.pdf` | 98960 | lido por estrutura | HEFLO genérico Contas a Pagar — modelo de exemplo |
| 241 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Contas a Receber.pdf` | 101103 | lido por estrutura | HEFLO genérico Contas a Receber (advertência 7 dias, factoring) — modelo de exemplo |
| 242 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Da Requisição ao Serviço.pdf` | 229435 | lido por estrutura | HEFLO genérico Da requisição ao serviço — modelo de exemplo |
| 243 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Desligamento de empregado.pdf` | 259847 | lido por estrutura | HEFLO genérico Desligamento (revogar acessos, ativos, débitos) — achado C1-A-27 |
| 244 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Gerenciamento de Incidentes ITIL.pdf` | 191822 | lido por estrutura | HEFLO genérico Incidentes ITIL — modelo de exemplo |
| 245 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Gerenciamento de Mudanças ITIL.pdf` | 199955 | lido por estrutura | HEFLO genérico Mudanças ITIL — modelo de exemplo |
| 246 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Melhoria em Processo.pdf` | 111568 | lido por estrutura | HEFLO genérico Melhoria em processo — modelo de exemplo |
| 247 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Não conformidade.pdf` | 100064 | lido por estrutura | HEFLO genérico Não conformidade — modelo de exemplo |
| 248 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Recrutamento e seleção.pdf` | 164208 | lido por estrutura | HEFLO genérico Recrutamento — modelo de exemplo |
| 249 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Reembolso de Despesas.pdf` | 75852 | lido por estrutura | HEFLO genérico Reembolso de despesas — modelo de exemplo |
| 250 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Registro e integração de empregado.pdf` | 404629 | lido por estrutura | HEFLO genérico Registro e integração — modelo de exemplo |
| 251 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Service Desk.pdf` | 91436 | lido por estrutura | HEFLO genérico Service Desk — modelo de exemplo |
| 252 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Serviços de Consultoria.pdf` | 143994 | lido por estrutura | HEFLO genérico Consultoria — modelo de exemplo |
| 253 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Solicitação de Férias.pdf` | 154258 | lido por estrutura | HEFLO genérico Férias (suspender acessos) — achado C1-A-27 |
| 254 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Solicitação de materiais.pdf` | 131386 | lido por estrutura | HEFLO genérico Solicitação de materiais — modelo de exemplo |
| 255 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Solicitação de Viagem.pdf` | 207317 | lido por estrutura | HEFLO genérico Viagem — modelo de exemplo |
| 256 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Vendas.pdf` | 186915 | lido por estrutura | HEFLO genérico Vendas (timers 15/45/30 dias) — modelo de exemplo |
| 257 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Compras\processos_compras.pdf` | 1275657 | lido integralmente | processos_compras v1.1 fev/2024 — achados C1-A-03, C1-A-04, C1-A-23 |
| 258 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Compras\Rotina Diária - Compras.xlsx` | 16739 | lido integralmente | Rotina Diária Compras (4 abas) — achados C1-A-01, C1-A-21, C1-A-23 |
| 259 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Compras\ROTINA DIÁRIA - DEPARTAMENTO DE COMPRAS.docx` | 13664 | lido integralmente | Rotina diária Compras docx (XBZ até 5 dias úteis, escalada) — achado C1-A-02 |
| 260 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Financeiro\processos_financeiro.pdf` | 749479 | lido integralmente | processos_financeiro mar/2024 — achados C1-A-08, C1-A-09, C1-A-10 |
| 261 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Logística\processos_logistica.pdf` | 929453 | lido integralmente | processos_logistica mar/2024 — achados C1-A-05, C1-A-07 |
| 262 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Logística\Rotina da logística1.pdf` | 450048 | lido integralmente | Rotina da logística (PDF) — achados C1-A-05, C1-A-06 |
| 263 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Logística\Rotina da logística - Catalogado - Gaby.pdf` | 450048 | duplicata idêntica de 262 | — |
| 264 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Logística\Rotinas - Logística.xlsx` | 10340 | lido integralmente | Rotinas Logística 26 itens (=367) — achado C1-A-05 |
| 265 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Prospecção\processos_prospec_ativa.pdf` | 1202777 | lido integralmente | processos_prospec_ativa — achado C1-A-18 |
| 266 | `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Prospecção\processo_prospec_cadastro_bitrix.pdf` | 652032 | lido integralmente | processo_prospec_cadastro_bitrix v1.1 — achado C1-A-17 |
| 267 | `Organograma e Processos 2026\Rotinas e Processos\Arquivos complementares\Processos mapeados.txt` | 376 | lido integralmente | Lista dos 7 processos mapeados — só índice |
| 268 | `Organograma e Processos 2026\Rotinas e Processos\Comercial\Orçamento-Cotação\Orçamento à cotação.txt` | 3138 | lido integralmente | Orçamento à cotação (txt) — igual a 269 + nota multicarrinho; achado C1-A-25 |
| 269 | `Organograma e Processos 2026\Rotinas e Processos\Comercial\Orçamento-Cotação\Processo com site - comercial.docx` | 10931 | lido integralmente | Orçamento à cotação (docx) — coberto no dossiê Visão |
| 270 | `Organograma e Processos 2026\Rotinas e Processos\Comercial\Orçamento-Cotação\BPMN\Comercial - Orçamento à cotação (2).pdf` | 341378 | lido por estrutura | Diagrama Comercial orçamento→cotação (versão antiga de 277) — sem achado além de 277 |
| 271 | `Organograma e Processos 2026\Rotinas e Processos\Comercial\Pedido de venda\Pedido de venda.txt` | 2302 | lido integralmente | Pedido de venda (txt) — coberto; achado C1-A-22 |
| 272 | `Organograma e Processos 2026\Rotinas e Processos\Comercial\Pedido de venda\BPMN\Comercial - Pedido de venda (2).pdf` | 211721 | lido por estrutura | Diagrama Pedido de venda (evento, faturamento especial, presente com reserva) — achado C1-A-22 |
| 273 | `Organograma e Processos 2026\Rotinas e Processos\Comercial 1\BPM\Processo com site - comercial .pdf` | 235952 | lido por estrutura | Diagrama Processo com site comercial (cotação, gravação cobrada por cor, cadastro) — coberto |
| 274 | `Organograma e Processos 2026\Rotinas e Processos\Comercial 1\Orçamento-Cotação\Orçamento à cotação.txt` | 3138 | duplicata idêntica de 268 | — |
| 275 | `Organograma e Processos 2026\Rotinas e Processos\Comercial 1\Orçamento-Cotação\Processo com site - comercial.docx` | 10931 | duplicata idêntica de 269 | — |
| 276 | `Organograma e Processos 2026\Rotinas e Processos\Comercial 1\Orçamento-Cotação\BPM\Comercial - Orçamento à cotação.pdf` | 236994 | lido por estrutura | Diagrama Orçamento à cotação (igual a 273) — coberto |
| 277 | `Organograma e Processos 2026\Rotinas e Processos\Comercial 1\Orçamento-Cotação\BPM\Copy #1 of Comercial - Orçamento à cotação.pdf` | 275492 | lido por estrutura | Diagrama Orçamento à cotação v. final (checa dados atualizados do cliente) — coberto |
| 278 | `Organograma e Processos 2026\Rotinas e Processos\Comercial 1\Orçamento-Cotação\BPMN\Comercial - Orçamento à cotação (2).pdf` | 341378 | duplicata idêntica de 270 | — |
| 279 | `Organograma e Processos 2026\Rotinas e Processos\Comercial 1\Orçamento-Cotação\BPMN\Comercial - Orçamento à cotação v5.pdf` | 326466 | lido por estrutura | Diagrama orçamento→cotação (variante de 270) — sem achado |
| 280 | `Organograma e Processos 2026\Rotinas e Processos\Comercial 1\Pedido de venda\Pedido de venda.txt` | 2302 | duplicata idêntica de 271 | — |
| 281 | `Organograma e Processos 2026\Rotinas e Processos\Comercial 1\Pedido de venda\BPMN\Comercial - Pedido de venda (2).pdf` | 211721 | duplicata idêntica de 272 | — |
| 282 | `Organograma e Processos 2026\Rotinas e Processos\Comercial 1\Pedido de venda\BPMN\Comercial - Pedido de venda v2.pdf` | 206653 | lido por estrutura | Diagrama Pedido de venda (variante de 272) — achado C1-A-22 |
| 283 | `Organograma e Processos 2026\Rotinas e Processos\Documentação\Portal_Promo_Doc_BPMN.pdf` | 371937 | lido integralmente | BPMN Portal 25/10/2023 (14 processos, versão mais nova) — achados C1-A-07, C1-A-28 |
| 284 | `Organograma e Processos 2026\Rotinas e Processos\Expedição\Montagem-pedido\BPMN\Expedição - Montagem do pedido para expedir.pdf` | 154371 | lido por estrutura | Diagrama Expedição montagem (pedido incompleto→Financeiro; prateleira de pendências) — já coberto (P34, V5-16) |
| 285 | `Organograma e Processos 2026\Rotinas e Processos\Financeiro\Emissao-NF\BPMN\Financeiro - Emissão de nota fiscal.pdf` | 71649 | lido por estrutura | Diagrama Financeiro emissão de NF via Bling por CNPJ — achado C1-A-09 |
| 286 | `Organograma e Processos 2026\Rotinas e Processos\Gestão da Informação\5 - Dado x Informação x Conhecimento.pdf` | 505598 | lido integralmente | Texto genérico Dado×Informação×Conhecimento 2017 — sem processo da Promo |
| 287 | `Organograma e Processos 2026\Rotinas e Processos\Gestão da Informação\Gestão da Informação.xlsx` | 8784 | lido integralmente | Só um link de blog sobre segurança da informação — sem conteúdo |
| 288 | `Organograma e Processos 2026\Rotinas e Processos\Logística\Envio-expedicao-transportadora\Logística - Envio expedição á transportadora.pdf` | 107337 | lido por estrutura | Diagrama Logística expedição→transportadora (cadastrar transportadora nova) — achado C1-A-05 |
| 289 | `Organograma e Processos 2026\Rotinas e Processos\Logística\Envio-fornecedor-gravacao\BPMN\Logística - Envio Fornecedor ao Tratamento.pdf` | 70728 | lido por estrutura | Diagrama Logística fornecedor→gravação — coberto (P32b) |
| 290 | `Organograma e Processos 2026\Rotinas e Processos\Logística\Envio-gravacao-tratamento\BPMN\Logística - Envio Gravação ao Tratamento.pdf` | 70227 | lido por estrutura | Diagrama Logística gravação→tratamento — coberto (P32b) |
| 291 | `Organograma e Processos 2026\Rotinas e Processos\Manuseio\Embalagem-de-peças\BPMN\Manuseio - Embalagem de peças.pdf` | 95985 | lido por estrutura | Diagrama Manuseio (lista de Compras, imprime OS, especificação por embalagem) — achado C1-A-28 |
| 292 | `Organograma e Processos 2026\Rotinas e Processos\Processos\Documentação\Copy #1 of Portal_Promo_Doc_BPMN.pdf` | 371805 | lido integralmente | BPMN Portal 23/10/2023 (=370) — versão anterior de 283 |
| 293 | `Organograma e Processos 2026\Rotinas e Processos\Processos\Documentação\Portal_Promo_Doc_BPMN.pdf` | 371584 | lido integralmente | BPMN Portal 23/10/2023 (=329) — versão anterior de 283 |
| 294 | `Organograma e Processos 2026\Rotinas e Processos\Requisitos Portal\Descrição requisitos.txt` | 0 | excluído | arquivo vazio (0 bytes) no servidor |
| 295 | `Organograma e Processos 2026\Rotinas e Processos\Requisitos Portal\Req funcionais.txt` | 3097 | lido integralmente | ~70 requisitos funcionais do portal — achado C1-A-25 |
| 296 | `Organograma e Processos 2026\Rotinas e Processos\Requisitos Portal\Req não funcionais.txt` | 113 | lido integralmente | Requisitos não funcionais (PDF, compartilhar e-mail/WhatsApp) — coberto (Gifts) |
| 297 | `Organograma e Processos 2026\Rotinas e Processos\RO\00 - Listagem de Tarefas _ Compromissos _ Rotinas.xlsx` | 213313 | lido integralmente | Listagem de ~60 tarefas padrão + legenda de assunto de e-mail — achado C1-A-29 |
| 298 | `Organograma e Processos 2026\Rotinas e Processos\RO\161828141-Rotinas-de-Departamento-Pessoal.pdf` | 0 | excluído | arquivo vazio (0 bytes) no servidor |
| 299 | `Organograma e Processos 2026\Rotinas e Processos\RO\608293279-POP-001-Rotina-de-Penalidades-e-Adverte-ncias.doc` | 0 | excluído | arquivo vazio (0 bytes) no servidor |
| 300 | `Organograma e Processos 2026\Rotinas e Processos\RO\635396881-Fluxograma-das-Rotinas-de-DP.docx` | 0 | excluído | arquivo vazio (0 bytes) no servidor |
| 301 | `Organograma e Processos 2026\Rotinas e Processos\RO\Copy #1 of Rotinas - Logística.xlsx` | 0 | excluído | arquivo vazio (0 bytes) no servidor |
| 302 | `Organograma e Processos 2026\Rotinas e Processos\RO\Copy #1 of ~$Listagem de Tarefas _ Compromissos _ Rotinas.xlsx` | 165 | excluído | arquivo de trava do Excel (~$, 165 bytes), sem conteúdo |
| 303 | `Organograma e Processos 2026\Rotinas e Processos\RO\Rotina da logística1.pdf` | 450048 | duplicata idêntica de 262 | — |
| 304 | `Organograma e Processos 2026\Rotinas e Processos\RO\Rotina Diária - Compras.xlsx` | 16675 | lido integralmente | Rotina Diária Compras — conteúdo igual a 258 (texto idêntico, hash diferente) |
| 305 | `Organograma e Processos 2026\Rotinas e Processos\RO\ROTINA DIÁRIA - DEPARTAMENTO DE COMPRAS.docx` | 13664 | duplicata idêntica de 259 | — |
| 306 | `Organograma e Processos 2026\Rotinas e Processos\RO\Rotinas - Logística.xlsx` | 0 | excluído | arquivo vazio (0 bytes) no servidor |
| 307 | `Organograma e Processos 2026\Rotinas e Processos\RO\~$Listagem de Tarefas _ Compromissos _ Rotinas.xlsx` | 165 | excluído | arquivo de trava do Excel (~$, 165 bytes), sem conteúdo |
| 308 | `Organograma e Processos 2026\Rotinas e Processos\Rotinas Diárias\00 - Nomenclatura de Tarefas.xlsx` | 9594 | lido integralmente | Nomenclatura de tarefas (8) — coberto no dossiê Visão |
| 309 | `Organograma e Processos 2026\Rotinas e Processos\Rotinas Diárias\Listagem de Assunto de Tarefas.pdf` | 53883 | lido integralmente | Listas Salesforce 09/10/2015 (assuntos) — achado C1-A-24 |
| 310 | `Organograma e Processos 2026\Rotinas e Processos\Rotinas Diárias\Listagem de Prioridade de Tarefas.pdf` | 50446 | lido integralmente | Listas Salesforce 2015 (prioridades) — achado C1-A-24 |
| 311 | `Organograma e Processos 2026\Rotinas e Processos\Rotinas Diárias\Listagem de Status de Tarefas.pdf` | 49882 | lido integralmente | Listas Salesforce 2015 (status) — achado C1-A-24 |
| 312 | `Organograma e Processos 2026\Rotinas e Processos\Rotinas Diárias\Listagem de Tipos de Tarefa.pdf` | 50007 | lido integralmente | Listas Salesforce 2015 (tipos) — achado C1-A-24 |
| 313 | `Organograma e Processos 2026\Rotinas e Processos\Rotinas Diárias\TAREFAS A CONCLUIR.docx` | 37543 | lido integralmente | TAREFAS A CONCLUIR (marketing/adm antigo: Gestão Click, Tag Plus, Ariba, CRA) — achado C1-A-24 |
| 314 | `Organograma e Processos 2026\Rotinas e Processos\Rotinas Diárias\Tarefas e Status - Ordem de Serviço.docx` | 12370 | lido integralmente | Tarefas e status da O.S. — coberto no dossiê Visão |
| 315 | `Organograma e Processos 2026\Rotinas e Processos\Tratamento\Chegada-material-fornecedor\BPMN\Tratamento - Chegada do material do fornecedor em SP.pdf` | 233346 | lido por estrutura | Diagrama Tratamento chegada do fornecedor em SP (defeito→tarefa a Compras) — coberto (P29) |
| 316 | `Organograma e Processos 2026\Rotinas e Processos\Tratamento\Chegada-material-gravado\BPMN\Tratamento - Chegada do material gravado em SP.pdf` | 195233 | lido por estrutura | Diagrama Tratamento chegada do material gravado (validação PV×PC → pendente) — achado C1-A-28 |
| 317 | `Reforma e Melhorias - Empresa\Rio Verde\Melhorias Estrutura Física - RV.xlsx` | 9447 | lido integralmente | Tarefas de estrutura física RV (cabos, câmeras) |
| 318 | `Reforma e Melhorias - Empresa\Rio Verde\Reformas e Melhorias - Rio Verde.xlsx` | 15493 | lido integralmente | Reformas e melhorias RV + placas (regras de convivência) + tapetes |
| 319 | `Reforma e Melhorias - Empresa\Rio Verde\Tarefas - Finalizar - Rio Verde.xlsx` | 13886 | lido integralmente | Tarefas para finalizar RV + placas |
| 320 | `Reforma e Melhorias - Empresa\Rio Verde\Uniforme\Uniformes.xlsx` | 10369 | lido integralmente | Uniformes: cores e frases, 22 de cada cor |
| 321 | `Reforma e Melhorias - Empresa\São Paulo\Melhorias Estrutura Física - SP.xlsx` | 10292 | lido integralmente | Melhorias estrutura física SP (identificar studios, sala climatizada laser/digital, compressores) |
| 322 | `Reforma e Melhorias - Empresa\São Paulo\Melhroias - SP - atualizado.xlsx` | 13165 | lido integralmente | Melhorias SP: material elétrico/pneumático, sinalização por cor de técnica, placas de regras |
| 323 | `Reforma e Melhorias - Empresa\São Paulo\Promo Brindes - SP.xlsx` | 16867 | lido integralmente | Montagem do ponto SP: o que levar de RV, aquisições, CNAEs e razão social da empresa de SP |
| 324 | `Reforma e Melhorias - Empresa\São Paulo\Reforma - Prédio - São Paulo.xlsx` | 11259 | lido integralmente | Cronograma de reforma do prédio SP (porta-pallets, sala climatizada, exaustor, ar comprimido) |
| 325 | `Reforma e Melhorias - Empresa\São Paulo\Tarefas - Finalizar - São Paulo.xlsx` | 16005 | lido integralmente | Tarefas para finalizar SP (câmeras, limpeza, manutenção de seladoras/shrink, placas de regras) |
| 326 | `Resíduos a Processar 2025\00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx` | 87508 | lido por estrutura | Versão de 2025 da lista de tarefas do dono; diff com 407: 407 = 326 + 11 linhas; nada só em 326 |
| 327 | `Resíduos a Processar 2025\Processo_de_Orýamento_e_Criação_de_artes_e_Pedido (1).pdf` | 6470794 | lido integralmente | Processo de Orçamento/Artes/Pedido v1.4 07/11/2025 — achados C1-A-11 a C1-A-16 |
| 328 | `Resíduos a Processar 2025\Processo_de_Orýamento_e_Criação_de_artes_e_Pedido.pdf` | 6470794 | duplicata idêntica de 327 | — |
| 329 | `Rotinas e Processos\Portal_Promo_Doc_BPMN.pdf` | 371584 | duplicata idêntica de 293 | — |
| 330 | `Rotinas e Processos\Arquivos complementares\Processos mapeados.txt` | 376 | duplicata idêntica de 267 | — |
| 331 | `Rotinas e Processos\Comercial\BPM\Processo com site - comercial .pdf` | 235952 | duplicata idêntica de 273 | — |
| 332 | `Rotinas e Processos\Comercial\Orçamento-Cotação\BPM\Comercial - Orçamento à cotação.pdf` | 236994 | duplicata idêntica de 276 | — |
| 333 | `Rotinas e Processos\Comercial\Orçamento-Cotação\BPM\Copy #1 of Comercial - Orçamento à cotação.pdf` | 275492 | duplicata idêntica de 277 | — |
| 334 | `Rotinas e Processos\Comercial\Orçamento-Cotação\BPMN\Comercial - Orçamento à cotação v5.pdf` | 326466 | duplicata idêntica de 279 | — |
| 335 | `Rotinas e Processos\Comercial\Pedido de venda\BPMN\Comercial - Pedido de venda v2.pdf` | 206653 | duplicata idêntica de 282 | — |
| 336 | `Rotinas e Processos\Gestão da Informação\5 - Dado x Informação x Conhecimento.pdf` | 505598 | duplicata idêntica de 286 | — |
| 337 | `Rotinas e Processos\Gestão da Informação\Gestão da Informação.xlsx` | 8784 | duplicata idêntica de 287 | — |
| 338 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Atendimento Cliente.pdf` | 177714 | duplicata idêntica de 237 | — |
| 339 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Cadastro de Fornecedores.pdf` | 157436 | duplicata idêntica de 238 | — |
| 340 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Compra de Materiais e Serviços.pdf` | 208600 | duplicata idêntica de 239 | — |
| 341 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Contas a Pagar.pdf` | 98960 | duplicata idêntica de 240 | — |
| 342 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Contas a Receber.pdf` | 101103 | duplicata idêntica de 241 | — |
| 343 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Da Requisição ao Serviço.pdf` | 229435 | duplicata idêntica de 242 | — |
| 344 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Desligamento de empregado.pdf` | 259847 | duplicata idêntica de 243 | — |
| 345 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Gerenciamento de Incidentes ITIL.pdf` | 191822 | duplicata idêntica de 244 | — |
| 346 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Gerenciamento de Mudanças ITIL.pdf` | 199955 | duplicata idêntica de 245 | — |
| 347 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Melhoria em Processo.pdf` | 111568 | duplicata idêntica de 246 | — |
| 348 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Não conformidade.pdf` | 100064 | duplicata idêntica de 247 | — |
| 349 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Recrutamento e seleção.pdf` | 164208 | duplicata idêntica de 248 | — |
| 350 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Reembolso de Despesas.pdf` | 75852 | duplicata idêntica de 249 | — |
| 351 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Registro e integração de empregado.pdf` | 404629 | duplicata idêntica de 250 | — |
| 352 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Service Desk.pdf` | 91436 | duplicata idêntica de 251 | — |
| 353 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Serviços de Consultoria.pdf` | 143994 | duplicata idêntica de 252 | — |
| 354 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Solicitação de Férias.pdf` | 154258 | duplicata idêntica de 253 | — |
| 355 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Solicitação de materiais.pdf` | 131386 | duplicata idêntica de 254 | — |
| 356 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Solicitação de Viagem.pdf` | 207317 | duplicata idêntica de 255 | — |
| 357 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\Vendas.pdf` | 186915 | duplicata idêntica de 256 | — |
| 358 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Artes - Criação\processo_criacao_artes.pdf` | 2042079 | lido integralmente | processo_criacao_artes v2.0 set/2024 — achados C1-A-16, C1-A-19 |
| 359 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Artes - Fechamento de Arquivos\processos_artes.pdf` | 32295371 | lido integralmente | processos_artes v2.0 (fechamento) — achados C1-A-19, C1-A-20 |
| 360 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Compras\processos_compras.pdf` | 1275657 | duplicata idêntica de 257 | — |
| 361 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Compras\Rotina Diária - Compras.xlsx` | 16700 | lido integralmente | Rotina Diária Compras — conteúdo igual a 258 |
| 362 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Compras\ROTINA DIÁRIA - DEPARTAMENTO DE COMPRAS.docx` | 13664 | duplicata idêntica de 259 | — |
| 363 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Financeiro\processos_financeiro.pdf` | 749479 | duplicata idêntica de 260 | — |
| 364 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Logística\processos_logistica.pdf` | 929453 | duplicata idêntica de 261 | — |
| 365 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Logística\Rotina da logística1.pdf` | 450048 | duplicata idêntica de 262 | — |
| 366 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Logística\Rotina da logística - Catalogado - Gaby.pdf` | 450048 | duplicata idêntica de 262 | — |
| 367 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Logística\Rotinas - Logística.xlsx` | 10751 | lido integralmente | Rotinas Logística — conteúdo igual a 264 |
| 368 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Prospecção\processos_prospec_ativa.pdf` | 1202777 | duplicata idêntica de 265 | — |
| 369 | `Rotinas e Processos\Mapeamento de Processos\Passo a Passo e Rotinas\Prospecção\processo_prospec_cadastro_bitrix.pdf` | 652032 | duplicata idêntica de 266 | — |
| 370 | `Rotinas e Processos\Processos\Documentação\Copy #1 of Portal_Promo_Doc_BPMN.pdf` | 371805 | duplicata idêntica de 292 | — |
| 371 | `Rotinas e Processos\Processos\Documentação\Portal_Promo_Doc_BPMN (1).pdf` | 371807 | duplicata idêntica de 236 | — |
| 372 | `Rotinas e Processos\Requisitos Portal\Descrição requisitos.txt` | 0 | excluído | arquivo vazio (0 bytes) no servidor |
| 373 | `Rotinas e Processos\Requisitos Portal\Req funcionais.txt` | 3097 | duplicata idêntica de 295 | — |
| 374 | `Rotinas e Processos\Requisitos Portal\Req não funcionais.txt` | 113 | duplicata idêntica de 296 | — |
| 375 | `Rotinas e Processos\RO\00 - Listagem de Tarefas _ Compromissos _ Rotinas.xlsx` | 213313 | duplicata idêntica de 297 | — |
| 376 | `Rotinas e Processos\RO\161828141-Rotinas-de-Departamento-Pessoal.pdf` | 0 | excluído | arquivo vazio (0 bytes) no servidor |
| 377 | `Rotinas e Processos\RO\608293279-POP-001-Rotina-de-Penalidades-e-Adverte-ncias.doc` | 0 | excluído | arquivo vazio (0 bytes) no servidor |
| 378 | `Rotinas e Processos\RO\635396881-Fluxograma-das-Rotinas-de-DP.docx` | 0 | excluído | arquivo vazio (0 bytes) no servidor |
| 379 | `Rotinas e Processos\RO\Copy #1 of Rotinas - Logística.xlsx` | 0 | excluído | arquivo vazio (0 bytes) no servidor |
| 380 | `Rotinas e Processos\RO\Copy #1 of ~$Listagem de Tarefas _ Compromissos _ Rotinas.xlsx` | 165 | excluído | arquivo de trava do Excel (~$, 165 bytes), sem conteúdo |
| 381 | `Rotinas e Processos\RO\Rotina da logística1.pdf` | 450048 | duplicata idêntica de 262 | — |
| 382 | `Rotinas e Processos\RO\Rotina Diária - Compras.xlsx` | 16675 | duplicata idêntica de 304 | — |
| 383 | `Rotinas e Processos\RO\ROTINA DIÁRIA - DEPARTAMENTO DE COMPRAS.docx` | 13664 | duplicata idêntica de 259 | — |
| 384 | `Rotinas e Processos\RO\Rotinas - Logística.xlsx` | 0 | excluído | arquivo vazio (0 bytes) no servidor |
| 385 | `Rotinas e Processos\RO\~$Listagem de Tarefas _ Compromissos _ Rotinas.xlsx` | 165 | excluído | arquivo de trava do Excel (~$, 165 bytes), sem conteúdo |
| 386 | `Rotinas e Processos\Rotinas Diárias\00 - Nomenclatura de Tarefas.xlsx` | 9594 | duplicata idêntica de 308 | — |
| 387 | `Rotinas e Processos\Rotinas Diárias\Listagem de Assunto de Tarefas.pdf` | 53883 | duplicata idêntica de 309 | — |
| 388 | `Rotinas e Processos\Rotinas Diárias\Listagem de Prioridade de Tarefas.pdf` | 50446 | duplicata idêntica de 310 | — |
| 389 | `Rotinas e Processos\Rotinas Diárias\Listagem de Status de Tarefas.pdf` | 49882 | duplicata idêntica de 311 | — |
| 390 | `Rotinas e Processos\Rotinas Diárias\Listagem de Tipos de Tarefa.pdf` | 50007 | duplicata idêntica de 312 | — |
| 391 | `Rotinas e Processos\Rotinas Diárias\TAREFAS A CONCLUIR.docx` | 37543 | duplicata idêntica de 313 | — |
| 392 | `Rotinas e Processos\Rotinas Diárias\Tarefas e Status - Ordem de Serviço.docx` | 12370 | duplicata idêntica de 314 | — |
| 393 | `Tarefas e Metas 2024\00 - Tarefas - Padrão.xlsx` | 11787 | lido integralmente | Modelo padrão de ficha de tarefas por pessoa (abas Semana, Tarefas Gerais, Rotina Diária, Virtudes-Skills), vazio — achado C1-B-10 |
| 394 | `Tarefas e Metas 2024\Listagem de Assunto de Tarefas.pdf` | 53883 | duplicata idêntica de 309 | Listagem de Assunto de Tarefas.pdf |
| 395 | `Tarefas e Metas 2024\Listagem de Compras a Chegar.xlsx` | 10746 | lido integralmente | Lista de compras a chegar (equipamentos TI/escritório RV e SP) — pontual, sem processo |
| 396 | `Tarefas e Metas 2024\Tarefas - Diversos - 2024.xlsx` | 10616 | lido integralmente | Tarefa de Logística: cadastrar transportadoras de SP por cidade (fonte Transvias, CNAE 49.30-2-02, Leads2B) — achado C1-B-07 |
| 397 | `Tarefas e Metas 2024\Tarefas - Entrega do Ponto RV.xlsx` | 9388 | lido integralmente | Tarefas de entrega do imóvel RV (obra) — pontual, excluída do manual |
| 398 | `Tarefas e Metas 2024\Tarefas - Instalação Empresa RV.xlsx` | 8982 | lido integralmente | Tarefas de instalação da empresa RV (obra); 1 item útil: política de ramais — pontual |
| 399 | `Tarefas e Metas 2024\Tarefas - Joaquim - Pessoal.xlsx` | 8770 | excluído | lista de tarefas pessoais do dono (documento pessoal) |
| 400 | `Tarefas e Metas 2024\Tarefas - Mudança Endereço RV.xlsx` | 11428 | lido integralmente | Tarefas de mudança de endereço RV (obra/compras de mobília) — pontual, excluída do manual |
| 401 | `Tarefas e Metas 2024\Tarefas - Time Comercial.xlsx` | 12720 | lido integralmente | Tarefas Time Comercial: regras de envio do pedido a Compras, rotina diária, perfil (skills) do vendedor — achado C1-B-05 |
| 402 | `Tarefas e Metas 2024\Equipe\00 - Tarefas - Padrão.xlsx` | 11787 | duplicata idêntica de 393 | Equipe\00 - Tarefas - Padrão.xlsx |
| 403 | `Tarefas e Metas 2024\Equipe\Skills - Ferramentas - Virtudes.xlsx` | 9921 | lido integralmente | Skills - Ferramentas - Virtudes: só cabeçalho (vazio) |
| 404 | `Tarefas e Metas 2024\Equipe\Tarefas - Comercial - Prospecção.xlsx` | 9901 | lido integralmente | Tarefas Comercial Prospecção: 1 tarefa "Prospectar - ligar para clientes" |
| 405 | `Tarefas e Metas 2024\Equipe\Tarefas - Time - Auxiliar de Produção SP.xlsx` | 9966 | lido integralmente | Tarefas Auxiliar de Produção SP: limpar, embalar, identificar caixas, recolher lixo, varrer — achado C1-B-10 |
| 406 | `Tarefas e Metas 2024\Equipe\Tarefas - Vanessa - Compras.xlsx` | 12234 | lido integralmente | Tarefas Vanessa (Compras): colocar pedidos em produção, agenda da coordenação SP, avisar Logística e Financeiro do que sai no dia — achado C1-B-03 |
| 407 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\00 - Tarefas - Joaquim - Visionário - Atualizado 2.xlsx` | 88092 | lido integralmente | Lista de tarefas do dono (versão mais completa, ~540 itens): rotina do dono, regras, premiação, estrutura futura — achados C1-B-02, 04, 08, 09, 11, 12, 13, 15, 16; itens pessoais/societários-fiscais não aproveitados |
| 408 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\00 - Tarefas - Joaquim - Visionário 2.xlsx` | 78655 | lido por estrutura | Versão anterior da lista do dono; diff com 407: só 1 linha reordenada (processo de limpeza RV/SP) — nada novo |
| 409 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\00 - Tarefas - Joaquim - Visionário.xlsx` | 24275 | lido por estrutura | Versão mais antiga (2023) da lista do dono; diff com 407: 13 linhas só aqui (presentes 2023, contrato de representação 2023, armários) — todas com versão 2024 em 407 |
| 410 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\Tarefas - Abner - Tecnologia 2.xlsx` | 21635 | lido integralmente | Tarefas Abner - Tecnologia (versão completa, 185 itens): rotina de TI, segurança, Bitrix, telefonia — achados C1-B-06 e C1-B-16 (sem senha no arquivo) |
| 411 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\Tarefas - Abner - Tecnologia.xlsx` | 20226 | lido por estrutura | Versão anterior de 410; diff: 411 é subconjunto de 410 (nada só em 411) |
| 412 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\Tarefas - Adriele Melo - Logística.xlsx` | 11814 | lido integralmente | Tarefas Adriele - Logística: modelo vazio |
| 413 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\Tarefas - Andrielle - Comercial.xlsx` | 15080 | lido integralmente | Tarefas Andrielle (atuando em Compras): rotina diária de Compras, regras de conduta — achados C1-B-03 e C1-B-04 |
| 414 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\Tarefas - Danila - Diretora Financeiro.xlsx` | 14622 | lido integralmente | Tarefas Danila - Diretora Financeira: conferências mensais (folha, impostos, acertos de gravação, extratos) — achado C1-B-07 (itens pessoais/patrimoniais não aproveitados) |
| 415 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\Tarefas - Dany - Prospecção Ativa.xlsx` | 14952 | lido integralmente | Tarefas Dany - Prospecção Ativa (SDR): atividades e perfil — já coberto em 4.2; detalhe no achado C1-B-05 |
| 416 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\Tarefas - Emy - Prospecção Inteligência.xlsx` | 12543 | lido integralmente | Tarefas Emy - Prospecção Inteligência: qualificação de leads, fotos de fornecedores trimestrais — achado C1-B-08 |
| 417 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\Tarefas - Gabriel - Prospecção Inteligência.xlsx` | 13444 | lido integralmente | Tarefas Gabriel - Prospecção Inteligência: igual a 416 + lançar potenciais clientes no Bitrix e alimentar site |
| 418 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\Tarefas - Gaby - Logística.xlsx` | 16878 | lido integralmente | Tarefas Gaby - Logística: rotina diária com 38 itens (fretes, ônibus, redespacho, Dacte, contagem de caixas) — achado C1-B-07 |
| 419 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\Tarefas - Heloíza - Artes.xlsx` | 10489 | lido integralmente | Tarefas Heloíza - Artes: marketing nas redes, mockups, calendário de campanhas — achado C1-B-08 |
| 420 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\Tarefas - Matheus - Artes.xlsx` | 10636 | lido integralmente | Tarefas Matheus - Artes: fechar O.S. no mesmo dia, pastas de logo por cliente, catálogos customizados — achado C1-B-03 e C1-B-08 |
| 421 | `Tarefas e Metas 2024\Equipe\Time de Rio Verde\Tarefas - Náudia - Financeiro e RH.xlsx` | 17014 | lido integralmente | Tarefas Náudia - Financeiro e RH: rotina diária/mensal de Contas a Pagar/Receber e DP — achado C1-B-07 |
| 422 | `Tarefas e Metas 2024\Equipe\Time de São Paulo\Tarefas - Ana - Coordenação SP.xlsx` | 11616 | lido integralmente | Tarefas Ana - Coordenação SP: presentes disponíveis para clientes, separar defeitos — achado C1-B-12 |

### 3.1 Arquivos fora do tipo "documento" olhados por trazerem processo

| Arquivo | Situação |
|---|---|
| `Organograma e Processos 2026\Rotinas e Processos\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Compras\markmap.html` (e a cópia em `Rotinas e Processos\Mapeamento de Processos\...`) | lido integralmente: mapa mental do processo de Compras (2024), resumo do `processos_compras.pdf`; ver C1-D-03 |
| `...\Financeiro\markmap.html` (2 cópias) | lido integralmente: mapa mental do processo Financeiro (2024), resumo do `processos_financeiro.pdf` (cobrança 30 ou 45 dias, pasta por cliente no Drive, folha, pagamento de cotações) |
| `Organograma e Processos 2026\NotebookLM Mind Map.png` (7060×25338 px) | lido por estrutura: mapa mental do NotebookLM gerado a partir do `Portal_Promo_Doc_BPMN` (mesmos processos, mesma ordem) |
| `Organograma e Processos 2026\WhatsApp Image 2025-06-19 at 14.05.31.jpeg` | lido integralmente: BPMN de referência de outra empresa (RZ Sistemas, indústria têxtil); não é processo da Promo |
| `...\Compras\Ordens de Compra - 2025\*.html` (21 arquivos, jan–jul/2025, AuditLog, modelos) | lido por estrutura (só cabeçalho de `modelo-gravacao.html` e `Filtro-Compras.html`): planilha operacional de Compras exportada; ver C1-D-04 |
| PNGs dos diagramas BPMN (`Comercial`, `Expedição`, `Financeiro`, `Logística`, `Manuseio`, `Tratamento`) | não abertos: são a mesma imagem dos PDFs BPMN lidos pelo grupo A |

### 3.2 Não lidos (fora do escopo de tipo)

- `Avulsos 2025\Fluxos de Trabalho PromoBrindes.wav`: áudio, sem transcritor (C1-D-01).
- `Infraestrutura - Prédio SP\Prédio Novo\Prédio Novo - Filmagem\*.mp4` (7 vídeos, dez/2024) e `Manual - Servidor-Nas\*.mp4`: vídeos.
- Cerca de 340 imagens (jpg/png/webp/gif/avif/svg). As maiores concentrações: `Departamentos\Departamento - Metas - Task Gifts` (74), `Reforma e Melhorias - Empresa\Rio Verde` (43), `Infraestrutura - Prédio SP\Prédio Novo` (39), `Departamentos\Material - Diversos` (35).
- Compactados: `Gestão de Processos 2020\A Organizar-20170302T215529Z-001.zip` (1,65 GB), `Atualização Firmware.zip`, `Ordens de Compra - 2025.zip`, `mailchimp email csv.zip`, `Mapeamento de Processos 2025\Claude\Processo - Orçamento\files.zip` (22 bytes, vazio). Também `php-8.2.11.tar.gz` (2 cópias, instalador do PHP), `.tmp`, `.lnk`, `Thumbs.db`, `.cdr` (modelo de porta-documentos), `.ods` (custos Aquarella Print, 5 KB), `.gsheet` (atalhos) e `Req.txt.rtf` (7 bytes).
- As pastas `Mapeamento de Processos 2025` e `Infraestrutura - Prédio Dimpe` não têm documento: só zip ou imagens.
