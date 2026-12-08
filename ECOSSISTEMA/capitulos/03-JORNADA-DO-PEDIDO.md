# PARTE 3 — A JORNADA DO PEDIDO (LINHA DO TEMPO MESTRE)

Esta é a linha do tempo completa de um pedido de brinde personalizado, do primeiro contato até a recompra. Cada passo diz: **quem faz** (departamento e cargo, polo), **em qual sistema**, **o que entra e o que sai** (evento entre sistemas), **o que o vendedor vê no Champions**, **que mensagem sai pelo Zapp**, **como era no Bitrix24** e **como está a construção hoje**.

**Como a Promo compra e vende.** A Promo não vende de estoque: compra sob demanda **depois** que o cliente aprova, e personaliza 100% do que vende (mais de 15 mil itens no catálogo, quase nenhum estoque próprio, muitos pedidos para eventos com prazo curto). Todo material passa pela Promo em SP: **não existe entrega direta do fornecedor ao cliente nem material fornecido pelo cliente** (plano-D19, 26/11/2026). Fonte: `Acervo-IA/conversas/claude/Ti01/2025-12/2025-12-02_automacoes-e-processos-para-bitrix24-na-promo-brindes_4ac7e703.md` linhas 15–17 e README do plano linha 253 (V5-09).

**Regras do dono que valem para toda a jornada.** As regras de negócio RN-01..RN-36 e as decisões plano-D1..plano-D60 que o dono respondeu em 25–26/11/2026 estão em `Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md` (§4, §4.1, §4.2, §5.3, §7, §7.1, §7.3). Quando esta Parte cita "(RN-xx)" ou "(plano-Dxx)", a regra vem de lá. Decisões desta versão do manual são **DD-xx** (Parte 10). Quando duas regras do dono se contradizem, o texto não escolhe: marca **"CONFLITO — ver Parte 10"**.

**Como ler a coluna "HOJE" (critério do dono, 06/12/2026).** Nenhum sistema está em produção; todos estão em implantação. Por isso a coluna HOJE avalia **construção**, não uso. Tabela vazia, "0 uso" ou dado de teste não são falha. Marcas: **[CONSTRUÍDO]** existe no código e já foi exercitado (teste, dado de teste ou execução registrada) · **[CONSTRUÍDO, SEM TESTE]** existe no código e nunca rodou de ponta a ponta · **[PARCIAL]** parte construída (diz o que falta) · **[A CONSTRUIR]** só no plano · **[DEFEITO]** construído, mas faz a coisa errada (diz o quê e onde). A marca no início da célula é a do passo; marcas dentro da célula são de partes dele. Contagens só aparecem como prova de exercício.

Fontes: arquitetura aprovada pelo dono (`Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`) e README do plano acima; decisões de 06/12/2026; dossiês `sistemas/*.md` (seção 7 de cada um); `anexos/BITRIX24-LINHA-DO-TEMPO.md` §3–§4; `anexos/ORGANOGRAMA.md` §4 e §7; processos do servidor (`Visão\Gestão`, `Promo Supply\01 - Ideias e Requisitos\Processo - Compras`, `Promo Design\02 - Planos e Análises\POPs_PROMO_BRINDES_Orcamentos_Artes.docx`, `Loggi Flow\02 - Planos e Análises\processos_logistica.pdf`, pipelines do Champions, Finance, Loggi e Fast em `\\192.168.1.200\Gestão\40 - SISTEMAS\`); validações V1 (comercial), V2 (operação), V5 (Acervo) e V6 (servidor, Bitrix e n8n ao vivo) de 06/12/2026 em `~/projetos/_tmp/claude/manual/validacao/`.

**Novo na v1.3 (06/12/2026):** a seção **3.11** dá, para cada passo, os fluxos n8n e os robôs do Bitrix que o executam hoje (com defeito e herdeiro), os robôs, travas e tarefas do alvo (DD-88), os cartões RB-nnn do plano de replicação e as falhas FA-nn que o ameaçam; a seção **3.12** dá as regras escondidas do Bitrix que cada passo herda.

## 3.0 Visão rápida — as 8 fases e 46 passos (P01 a P45, mais o P32b)

```
FASE 0  CAPTAÇÃO ............ P01 ICP → P02 carteira → P03 prospecção → P04 lead pelo site → P05 atendimento
FASE 1  ORÇAMENTO ........... P06 oportunidade → P07 montar orçamento → P08 layout/mockup → P09 revisão
                              → P10 proposta pronta → P11 envio ao cliente → P12 negociação/follow-up → P13 decisão
FASE 2  PEDIDO .............. P14 conversão em pedido → P15 dados cadastrais → P16 análise de crédito
                              → P17 formalização por e-mail → P18 desagrupar itens → P19 contas a receber + data-limite de despacho
FASE 3  O.S. E COMPRA ....... P20 fechamento da O.S. ∥ P21 solicitação/cotação → P22 ordem de compra
                              → P23 pagamento ao fornecedor (sinal) → P24 produção no fornecedor → P25 liberação p/ coleta
FASE 4  LOGÍSTICA DE ENTRADA  P26 escolha do modal → P27 coleta e transporte
FASE 5  OPERAÇÃO SP ......... P28 recebimento/conferência → P29 triagem/CQ → P30 armazenagem/reserva
                              → P31 agendamento da gravação → P32 gravação (interna) / P32b gravação externa
                              → P33 manuseio/embalagem → P34 pedido completo/romaneio
FASE 6  FATURAR E EXPEDIR ... P35 frete final → P36 documento fiscal de saída → P37 despacho → P38 rastreio → P39 entrega/comprovante
FASE 7  DEPOIS DA ENTREGA ... P40 cobrança/baixa → P41 pagamento de frete/conciliação → P42 pós-venda (+ pedido da NF de venda e do boleto)
                              → P43 ocorrências/trocas → P44 comissão → P45 recompra/carteira
```

```mermaid
flowchart LR
  subgraph F0["0 Captação (RV)"]
    P01["P01 Achar empresa<br/>Lux→Singu"] --> P02["P02 Carteira<br/>Singu"] --> P03["P03-P05 Contato/lead<br/>Singu·Hello·Zapp"]
  end
  subgraph F1["1 Orçamento (RV)"]
    P06["P06 Oportunidade<br/>Champions"] --> P07["P07 Montar<br/>Gifts"] --> P08["P08-P09 Layout<br/>Design"] --> P10["P10-P11 Proposta<br/>Gifts→Champions→Zapp"] --> P12["P12-P13 Follow-up/aprovação<br/>Champions"]
  end
  subgraph F2["2 Pedido (RV)"]
    P14["P14 Converter<br/>Champions"] --> P16["P16 Crédito<br/>Finance"] --> P17["P17 Formalizar<br/>Champions"] --> P18["P18 Itens<br/>Champions"] --> P19["P19 Títulos e data-limite<br/>Finance·Loggi"]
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
    P35["P35 Frete<br/>Loggi"] --> P36["P36 Doc. fiscal de saída<br/>Finance"] --> P37["P37 Despachar<br/>Estoki"] --> P38["P38-P39 Entregar<br/>Loggi"]
  end
  subgraph F7["7 Depois da entrega"]
    P42["P42 Pós-venda<br/>Champions"] --> P40["P40 NF de venda, boleto, cobrança<br/>Finance"] --> P44["P43-P44 Ocorrência/comissão<br/>Champions"] --> P45["P45 Recompra/rodízio<br/>Singu"]
  end
  F0 --> F1 --> F2 --> F3 --> F4 --> F5 --> F6 --> F7
```

**Índice de passos (situação da construção hoje):**

| Passo | O quê | Departamento | Sistema (ALVO) | HOJE |
|---|---|---|---|---|
| P01 | Achar e cadastrar a empresa | Comercial – Inteligência | Lux → Singu | [PARCIAL] |
| P02 | Distribuir carteira | Coordenação comercial | Singu | [PARCIAL] |
| P03–P05 | Prospectar, lead, primeiro contato | SDR / Closer | Singu · Hello · Zapp | [PARCIAL] |
| P06 | Oportunidade | Closer | Champions | [PARCIAL] |
| P07 | Montar orçamento | Closer | Gifts | [PARCIAL] |
| P08–P09 | Layout / mockup | Artes – Criação | Design | [PARCIAL] / [A CONSTRUIR] |
| P10 | Proposta pronta | Closer | Gifts → Champions | [DEFEITO] |
| P11–P13 | Enviar, follow-up, aprovação | Closer | Champions + Zapp | [PARCIAL] |
| P14 | Converter em pedido | Closer | Champions | [PARCIAL] |
| P15 | Validar cadastro | Closer | Champions lendo Singu | [A CONSTRUIR] |
| P16 | Crédito | Fin. – Contas a Receber | Finance | [PARCIAL] |
| P17 | Formalizar com o cliente | Closer | Champions | [A CONSTRUIR] |
| P18 | Separar itens | Closer | Champions | [PARCIAL] |
| P19 | Títulos a receber e data-limite de despacho | Fin. – Faturamento; Logística | Finance · Loggi | [A CONSTRUIR] |
| P20 | Fechar O.S. | Artes – Fechamento | Design | [PARCIAL] |
| P21–P22 | Cotar e comprar | Compras | Supply | [PARCIAL] |
| P23 | Pagar fornecedor | Fin. – Contas a Pagar | Finance | [PARCIAL] |
| P24 | Acompanhar fornecedor | Compras | Supply | [PARCIAL] |
| P25 | Liberar coleta | Compras | Supply → Loggi | [A CONSTRUIR] |
| P26–P27 | Coleta / frete de entrada | Logística | Loggi · Lalamove | [PARCIAL] |
| P28 | Receber em SP | Expedição – Entrada | Estoki | [PARCIAL] |
| P29–P30 | Triagem / armazenagem | Estoque e Triagem | Estoki | [PARCIAL] |
| P31–P32 | Gravar | Gravação | Fast | [PARCIAL] |
| P32b | Gravação externa | Compras | Supply | [A CONSTRUIR] |
| P33 | Manusear e embalar | Manuseio | Fast | [PARCIAL] |
| P34 | Romaneio | Expedição – Saída | Estoki | [PARCIAL] |
| P35 | Frete de saída | Logística | Loggi | [PARCIAL] |
| P36 | Documento fiscal de saída | Fin. – Faturamento | Finance (hoje: Painel da VPS + Bling) | [PARCIAL] |
| P37 | Despachar | Expedição – Saída | Estoki | [PARCIAL] |
| P38–P39 | Transporte e entrega | Logística | Loggi | [PARCIAL] |
| P40 | NF de venda, boleto e cobrança | Fin. – Contas a Receber | Finance | [PARCIAL] |
| P41 | Pagar e conferir frete | Logística + Contas a Pagar | Loggi → Finance | [A CONSTRUIR] |
| P42 | Pós-venda | Closer | Champions | [PARCIAL] |
| P43 | Ocorrências | Closer / Estoque / Compras | Champions → Estoki → Supply | [PARCIAL] |
| P44 | Comissão | Champions → DP/Finance | Champions | [DEFEITO] |
| P45 | Recompra / rodízio | Coordenação comercial | Singu | [PARCIAL] |

**Regra dos quatro caminhos do produto** (três grupos de produção do Bitrix + gravação terceirizada; define a ordem da Fase 3; regra do dono em plano §4.1 + campo `GRUPO | PRODUÇÃO` do Bitrix):

| Grupo de produção | Exemplo | Ordem |
|---|---|---|
| **Pronta-entrega liso** (personalizado na Promo) | caneta, garrafa, mochila em estoque no fornecedor | Compra **e** fechamento da O.S. **ao mesmo tempo** → coleta → triagem → **gravação na Fast** → manuseio |
| **Fabricado liso** (fabricado sob encomenda, gravado na Promo) | produto feito sob medida sem marca | A ficha técnica do produto (medidas, material) fecha **antes** da compra — regra do dono para material fabricado (plano §4.1); a parte de gravação na Fast pode fechar junto. Se o dono quiser outra ordem para o fabricado liso, registrar na Parte 10 (V2-OP-09). → produção no fornecedor → coleta → triagem → gravação na Fast |
| **Fabricado personalizado** (já vem personalizado do fabricante) | boné bordado, camiseta estampada | **Design fecha a O.S. ANTES da compra** → compra com sinal de até 50% (RN-21) → **Compras acompanha a produção** (primeira peça do fornecedor aprovada antes do lote, em toda O.S. — DD-39) → coleta → triagem (confere contra a O.S.) → **saldo ao fornecedor só depois da triagem aprovada** (RN-21) → manuseio |
| **Gravação terceirizada** | técnica que a Fast não faz | Material liso vai do estoque da Promo **ou direto do fornecedor** para a gravadora externa → volta → triagem contra a O.S. → manuseio (ver P32b) |

**Status do pedido que o vendedor deve ver no Champions (ALVO)** — proposta que junta o funil "Visão 360º | Pedidos" (funil 42) e o "Visão 360º | Item" (funil 1722, SPA 2054) que o dono desenhou no Bitrix, com o sistema que produz cada status:

| # | Status no Champions (por item e consolidado no pedido) | Quem grava (evento) |
|---|---|---|
| 1 | Pedido criado | Champions (`pedido.criado`) |
| 2 | Aguardando crédito / Crédito aprovado / Crédito reprovado | Finance (`credito.decidido`) |
| 3 | Pedido formalizado com o cliente | Champions (`pedido.formalizado`) |
| 4 | Em fechamento de O.S. / O.S. fechada / O.S. aceita ou devolvida pelo Fast | Design (`os.em_fechamento`, `os.fechada`); Fast (`os.aceita`, `os.devolvida`) |
| 5 | Em cotação / Comprado | Supply (`compra.em_cotacao`, `compra.emitida`) |
| 6 | Aguardando pagamento ao fornecedor / Fornecedor pago | Finance (`pagamento.efetuado`) |
| 7 | Em produção no fornecedor / **Em separação no fornecedor** / **Primeira peça em aprovação / aprovada / reprovada — nova peça** (toda O.S.; o cliente aprova junto quando marcado — DD-39, DD-40) / Atrasado | Supply (`compra.producao`, `compra.primeira_peca_pronta`, `compra.atraso`); Fast (`primeira_peca.aprovada`, `primeira_peca.reprovada`) |
| 8 | Liberado para coleta / Em transporte para a Promo | Supply / Loggi (`compra.coleta_autorizada`, `coleta.em_transito`) |
| 9 | Recebido / Em triagem / Triagem aprovada / Divergência | Estoki (`recebimento.conferido`, `triagem.ok`, `triagem.divergencia`) |
| 10 | **Armazenado aguardando gravação/manuseio** / **Transporte interno** | Estoki (`estoque.armazenado`, movimento de volume) |
| 11 | Aguardando gravação / Acerto aprovado / **Primeira peça em aprovação / aprovada / reprovada — nova peça** / Em gravação / Gravado | Fast (`gravacao.agendada`, `gravacao.setup_aprovado`, `gravacao.primeira_peca_pronta`, `primeira_peca.aprovada`, `primeira_peca.reprovada`, `gravacao.iniciada`, `gravacao.concluida`) |
| 12 | **Gravação terceirizada** (enviado à gravadora / retornou) | Supply / Loggi (`gravacao_externa.enviada`, `coleta.realizada`) |
| 13 | Em manuseio / Embalado | Fast (`manuseio.iniciado`, `manuseio.concluido`) |
| 14 | Pedido completo — aguardando faturamento | Estoki (`pedido.completo`) |
| 15 | Faturado (documento fiscal de saída emitido) | Finance (`nf.autorizada`) |
| 16 | Despachado / Em trânsito / Risco de atraso / Atrasado | Loggi (`pedido.despachado`, `entrega.status`) |
| 17 | Entregue (com comprovante) | Loggi / Lalamove (`pedido.entregue`) |
| 18 | NF de venda e boleto enviados / Pago / Em atraso / Inadimplente | Finance (`nf.autorizada`, `boleto.emitido`, `titulo.pago`, `titulo.vencido`) |
| 19 | Pós-venda realizado / **Pendência ou troca** / Ocorrência aberta | Champions / Estoki (`posvenda.realizado`, `ocorrencia.aberta`) |

Os status em negrito já existiam no desenho do funil 1722 do Bitrix e faltavam na 1.0 (V6 B-06; `stages*.txt`, dado cru não publicado — na pasta de trabalho `~/projetos/_tmp/claude/manual/validacao/bx/`). **Atenção ao copiar o funil 42:** no Bitrix, "Em Transporte | Cliente" está marcada como fracasso e vem depois de "Pedido | Entregue"; no sistema novo a ordem certa é Em transporte → Entregue (V6 B-07).

Nomes de evento: esta Parte usa os nomes da malha da Parte 7. O catálogo do plano de 26/11 (§5.3) usa alguns nomes diferentes para o mesmo evento (ex.: `pedido.item.despachado` em vez de `pedido.item.criado`, `compra.criada`, `pagamento.pago`, `boleto.pago`, `recebimento.concluido`, `triagem.aprovada`); padronizar pelos nomes do §5.3 na implementação.

> HOJE: **[A CONSTRUIR]** o retorno de status ao Champions. O pedido tem só `pending → confirmed → preparing → shipped → delivered` (+ `cancelled`) e `credit_status`, e nenhum código grava `preparing`, `shipped` nem `delivered` (`Promo_Champions_V2.1/src/hooks/orders/useOrderTracking.ts:80,104`, `useOrder.ts:57` só leem). O Champions já tem filas de saída construídas (crédito, Supply e a fila genérica `webhook_outbox`, `supabase/migrations/20261208530000_webhook_outbox_generico.sql:1-30`); o retorno de status pode seguir o mesmo padrão (V1-D14).

---

## FASE 0 — CAPTAÇÃO (antes de existir o pedido)

| Passo | Quem (cargo · depto · polo) | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P01 Selecionar empresas do perfil ideal (ICP)** | Inteligência de Dados / LDR · Comercial · RV. O Lux é operado só pelo coordenador comercial e pela inteligência comercial; o vendedor **não** entra no Lux (RN-27) | **Promo Lux V2** → **SINGU V2** | **Regra do dono (DD-46, 06/12/2026): o Lux absorve redes sociais e fontes públicas e alimenta o Singu. O Singu é o dono do cadastro; o Lux só alimenta.**<br>**Quem procurar (perfil ideal, ICP — a confirmar pelo dono; decisão pendente — ver Parte 10.2):** empresas de médio e grande porte que dão brindes a clientes e colaboradores, filtradas por CNAE e capital social mínimo. Público principal: cooperativas de crédito (1º Sicoob, depois Sicredi, Cresol, Ailos, CrediSIS, Uniprime e Unicred), órgãos públicos federais e expositores de feiras do setor. Para qualificar: capital social, estrutura física, número de colaboradores, posts sobre brindes e nicho (C6-B-06, C6-C-16, C5-ME-24, C1-A-17).<br>**Fontes, grátis primeiro e pagas por último:** Receita/CNPJá (razão social, CNAE, capital, porte, situação, sócios, endereço) e Registro.br (CNPJ do site); site oficial da empresa (vale em caso de conflito); Banco Central (hierarquia das cooperativas, só para conferir); Google Maps pelo raspador próprio (telefone, WhatsApp, site, e-mail, até 8 redes sociais); redes sociais **da empresa** (LinkedIn, Instagram, Facebook); sinais públicos de compra (vagas na Gupy, compras federais no Portal da Transparência e no PNCP, contratações no CAGED); listas de expositores de feiras (ex.: ABUP Show), abordados meses antes da feira; por último, os serviços pagos de decisores (Lusha, Apollo, LeadContact, PhantomBuster), com teto de gasto por busca e sem repetir busca já feita (C6-LUX, COB-C4 L04, C6-D-LUX, C6-B-05).<br>**O que o Lux entrega ao Singu:** a empresa com a nota ICP; **2 a 3 decisores** de Marketing/Comunicação, Compras/Suprimentos, Feiras e Eventos e RH (nome, cargo, departamento, LinkedIn, e-mail e telefone **de trabalho**); os sinais de compra (vaga aberta, compra pública de brindes, kit de fim de ano, feira, setembro–outubro = escolha do fornecedor do Natal); e a **fonte e a data de cada dado** (Lux-Google Maps, Lux-CNPJá, Lux-LinkedIn, feira, Freeshop, site, indicação).<br>**Captação interna (desenho do dono, [A CONSTRUIR]):** juntar no Singu as empresas e contatos que a Promo já tem (WhatsApp, Gmail e Contatos, Bling, Polichat, Whaticket, guias FreeShop e Brindes Mais, XML das NFs recebidas), com a mesma checagem de duplicidade (COB-C4 F01).<br>**Como o Singu grava:** antes de gravar, procura ao mesmo tempo pelo CNPJ com e sem pontuação, pelo nome no CRM e pela razão social parecidos. Achou → só **completa**, sem trocar o vendedor dono. Não achou → a empresa entra como prospect não ativado e vai ao rodízio (P02). CNPJ com 14 dígitos, no formato `00.000.000/0000-00`, confirmado por nome + cidade ou nome + telefone (só o nome não basta); CNPJ já gravado nunca é sobrescrito (a divergência vai para revisão); cadastra-se a matriz (filial só a pedido); empresa baixada na Receita entra marcada pela situação na Receita, separada do status comercial; o papel (cliente, fornecedor, transportadora) é confirmado por quem cadastra; dado deduzido fica marcado e conflito entre fontes é apontado, nunca resolvido em silêncio. O nome e o "Sobre" da empresa são nossos: a consulta ao CNPJá não os sobrescreve (C6-D-02, C6-B-07, C5-CL-08, COB-C4 C09, F02). **Cooperativas:** 4 níveis (Confederação → Central → Singular → PAC), com a árvore vinda do Banco Central; nome no padrão "Sicoob/Sicredi <nome> - <número da cooperativa>", conferido no site oficial; no Sicredi e no Cresol o PAC não é achado pela raiz do CNPJ (C6-A-01, C6-D-03, C5-CL-07). **Empresa pronta para o rodízio:** CNPJ, razão social, fantasia, nome no CRM, endereço com código IBGE, um telefone e um e-mail, site e redes, ramo/CNAE, grupo econômico, logo e cores da marca (DD-38) e ao menos um decisor de Compras, Marketing ou RH (C6-A-02).<br>**LGPD — só dado profissional público:** nome, cargo, departamento, empresa, LinkedIn, e-mail e telefone corporativos, sempre com a fonte. **Proibido:** dado sensível (LGPD, art. 5º, II: religião — o cadastro de 2024 tinha esse campo; revisar antes de migrar contatos, V5-38 —, saúde, CPF, nascimento, família); foto, formação, habilidades e recomendações; perfil pessoal; investigar pessoa (OSINT); usar conta ou cookie pessoal de alguém no LinkedIn ou no Instagram; furar CAPTCHA ou bloqueio de site; tirar lista de contatos em planilha (regra "nenhuma informação sai do sistema"). Quem pede para sair é marcado no Singu e ninguém mais o contata (COB-C4 L02, C6-B-08, C6-LUX).<br>**Canal ainda sem processo (decisão pendente — ver Parte 10.2):** compras públicas e portais de compras de grandes empresas (SICAF/Compras.gov.br, SAP Ariba, Mercado Eletrônico, "Espaço do Fornecedor" das cooperativas), com monitor de licitações alimentando o Lux (C6-A-08). | → `empresa.icp_encontrada` (Lux, com fonte e data de cada dado) → Singu confere duplicidade e cria ou completa empresa/contatos | SPAs 1316 Empresas, 1328 Stakeholders (funis CNPJá, raspagem, Agente IA → validação → duplicidade → cadastrado) | **[PARCIAL]** busca e pontuação do Lux **[CONSTRUÍDO]**. Envio Lux → Singu **[A CONSTRUIR]**: nenhum código (`grep -ril singu Promo_Lux_V2/supabase Promo_Lux_V2/src` vazio); a única saída do Lux é o Bitrix (`oracle-push-bitrix`, chamada em `src/hooks/useOracleV2.ts:238`). Trava de CNPJ repetido no Singu **[A CONSTRUIR]** (SI-07): não há índice único nem validação no formulário (`Singu_V2/src/pages/cadastro/EmpresaForm.tsx:17`); hoje há 221 CNPJs cadastrados mais de uma vez (445 empresas) — a trava precisa vir antes de o Lux começar a cadastrar (V1 A-06); o critério da checagem em 4 formas (C6-D-02) também **[A CONSTRUIR]**. **Hoje a captação corre por 4 caminhos, nenhum pela ponte Lux → Singu:** (a) Lux → Bitrix; (b) uma base própria de prospecção (`prospeccao.empresas`, `prospeccao.contatos`) no Supabase da AtomicaBR desde 15/09/2026, alimentada por fluxo n8n com Lusha e LeadContact e entregue ao Bitrix; (c) planilhas do CNPJá repartidas aos vendedores; (d) gravação direta no banco do Singu. São cópias fora do dono: migrar tudo para o Singu, sem perder empresa, contato nem situação de contato, e aposentar (C6-B-01, C6-LUX). Em 06/12/2026 o Lux ganhou um espelho só de leitura de fornecedores e transportadoras **vindo do Singu** (`Promo_Lux_V2/src/hooks/useEspelhoEntidades.ts:10`, PR #459): é o sentido Singu → Lux; o envio Lux → Singu de empresa e contatos continua **[A CONSTRUIR]** (COB-C4 L05). Sinais públicos de compra (Gupy, Portal da Transparência, PNCP, CAGED) e captação interna: **[A CONSTRUIR]** (só estudo de mar/2026). Divergência histórica: o desenho de mar/2026 mandava tudo ao Bitrix ou ao banco do catálogo do Gifts; vale a DD-46 (COB-C4 L01, C6-D-LUX). |
| **P02 Distribuir carteira** | Coordenador comercial · Comercial · RV | **SINGU V2** | **Duas regras diferentes.** (1) **Carteira e rodízio (RN-03 + DD-41):** o status do cliente é **ativo** (comprou nos últimos 6 meses), **ex-cliente** (comprou e parou) ou **prospect** (nunca comprou; IPC = prospect que se encaixa no perfil ideal, o ICP do P01). "Carteira inativa" e "inativos" não se usam mais (DD-41). O ativo fica com o closer enquanto ele vender pelo menos 1 vez a cada 6 meses. Ex-clientes e prospects são distribuídos por igual e automaticamente pelo Singu, com **teto de 100 empresas por semana** (DD-41; o dono aprovou "100 por semana" e a Singu #561 faz o teto por closer — recomendação: 100 por semana **por closer**; confirmar com o dono, Parte 10.3); cada vendedor tem 6 meses para ativar — não ativou, a empresa roda para o próximo closer do anel e **só volta ao primeiro depois de passar por todos**; a diretoria não entra no anel (dono, 24/09/2026). **Cada vendedor protege 20 empresas por 6 meses**, que não saem no rodízio (as que estão em negociação entram primeiro); isso substitui as "20 inativas" do regulamento de 2025 e o bloqueio manual de 60 dias. O vendedor recebe **avisos a 90, 60, 30 e 15 dias** antes de perder a empresa (DD-41). O SDR recebe só na primeira compra e troca a cada 6 meses se não ativar; se o cliente comprar logo depois de uma troca, o closer anterior só fica com o crédito se o novo ainda não tiver feito contato registrado (dono, 24/09/2026; C6-C-03, COB-C4 S01). (2) **Lead novo que chega** (site, WhatsApp principal, telefone, anúncio no guia Freeshop e no Google — C6-C-06): fila única, **o gestor comercial distribui na mão** (RN-06); parado 15 dias volta ao gestor, com alerta no 10º dia (RN-20). Também: carteira de vendedor desligado é redistribuída pelo gestor em até 48 h (RN-19); em disputa, vence o primeiro contato registrado, o gestor decide exceção em 24 h e a comissão não se divide (plano-D39); ninguém vê a carteira do outro. **Quem vê o quê:** o vendedor vê só as empresas e contatos da própria carteira; fornecedores e transportadoras ficam visíveis a quem trabalha com eles; o Departamento Pessoal vê colaboradores, Compras vê fornecedores e Logística vê transportadoras (C6-D-08). **Consulta de disponibilidade:** antes do primeiro contato com empresa nova (feira, indicação, lista), o SDR ou o closer informa o CNPJ (ou sobe a lista) e o Singu responde só **livre / com dono / em orçamento**, sem mostrar quem é o dono; livre → a empresa fica reservada para quem consultou (primeiro contato, plano-D39). Decisão pendente — ver Parte 10.2 (C6-C-02, C6-B-04). **Regulamento de carteira de 2025 (dono), no que não contradiz a DD-41:** férias do titular — o gestor escolhe o substituto; venda com margem ≥ 2,2× conta para os dois, abaixo disso é dividida meio a meio, e o cliente segue do titular; falta ou atestado — a venda feita por outro é dividida 50/50; cliente que pede outro vendedor (por e-mail ao gestor) troca na hora; comprador que muda para uma empresa que não é ativa de outro vendedor leva o cliente, e quem perdeu recebe 3 empresas equivalentes; lead de rede social é conferido e cadastrado na hora (negociação fora do sistema não protege); atender cliente de outro sem consentimento → cliente e venda vão ao gestor; troca voluntária de clientes entre vendedores é permitida. A divisão 50/50 em férias e falta × "a comissão não se divide" (plano-D39, que trata de disputa): decisão pendente — ver Parte 10.2 (COB-C4 C11). **Ausência e saída:** em férias ou licença registradas no DP, clientes, tarefas, ramal e WhatsApp vão ao substituto e voltam sozinhos — a carteira não muda; no desligamento (RN-19), carteira, cadências, conversas e número de WhatsApp passam juntos ao substituto, e a comissão pendente vai para acerto no Finance (C5-E1-17, C5-E3-06). Divergências históricas: o regulamento de 2025 chamava de ativo quem comprou no ano e dava 12 meses de prospecção à listagem Sicoob e às empresas ativadas pelo vendedor — vale a RN-03, 6 meses para todos (C6-C-01); o "pool livre" de 24/09/2026 para clientes sem vendedor foi trocado pelo rodízio da RN-03 e não deve ser construído (C6-A-05). | ← Singu → `carteira.atribuida` (Champions e Zapp leem) | Campo "Responsável atual / Histórico carteira comercial" na Empresa | **[PARCIAL]** rodízio **[CONSTRUÍDO]** e ligado em modo real (`RODIZIO_CLOSER_ATIVO=true`): o de closer roda toda segunda às 03:00 e já rodou 10 vezes (exercitado), sem achar cliente para girar, porque os 33.284 clientes da carteira estão como "não ativado" e sem data de rotação — o Singu não recebe as compras (ver P45). **Risco:** com o motor ligado, preencher as datas antes de as compras chegarem tira clientes ativos dos vendedores; o plano-D42 manda carregar antes o histórico de compras (V1 A-05). **O motor ligado não segue a DD-41 — a ajustar:** aplica 180 dias de proteção depois de cada pedido, bloqueio manual de até 60 dias (10 por mês), até 250 empresas por closer em cada rodada, "pool frio" depois de 2 ciclos sem compra e 30 dias de crédito ao closer anterior; **atualização 06/12: a Singu #557 (mesclada 22:25 UTC) incluiu a trava "sem compras não gira", o teto de 100, as 20 protegidas e a validação do IPC — aplicação em produção NÃO VERIFICADA; os avisos de 90/60/30/15 dias seguem a construir (conferir #561/#562)**; **nenhum SDR está cadastrado**; o rodízio do SDR só pega quem nunca comprou (falta o ex-cliente); e não há critério de IPC (toda empresa sem compra conta como IPC). Ordem para ajustar: carregar o histórico de compras (plano-D42) → definir o critério de IPC → o coordenador comercial aprova a primeira distribuição → cadastrar os SDRs (C5-E3-07). No Singu de hoje, `INATIVO` = ex-cliente e `NAO_ATIVADO` = prospect (COB-C4 S01). Consulta de disponibilidade **[A CONSTRUIR]**. **Fora do Singu, hoje:** no Bitrix (18/11/2026) as empresas não ativadas passaram a um responsável único, com o time Closer como observador, e as empresas novas são cadastradas por um usuário de Tecnologia e Processos e depois repassadas (C6-B-03); listas do CNPJá são repartidas à mão em lotes de 50 por vendedor (maior capital social repartido por igual, matriz e filiais no mesmo lote, sem repetir empresa) — regra provisória até o rodízio do Singu distribuir sozinho (C6-B-02). Prazo de 15 dias do lead (RN-20) **[A CONSTRUIR]**; hoje só existe o prazo de 7 dias para o primeiro contato após o rodízio (`RODIZIO_SLA_PRIMEIRO_CONTATO_DIAS=7`; V1 A-14). **Três lugares podem decidir o vendedor:** a carteira do Singu, a tabela `client_wallet_rules` do Zapp (só estrutura, sem regras) e o roteamento automático de leads do Champions (`/lead-routing`, `src/routes/AppRoutes.tsx:556`, ligado em 02/12, PR #878, sem regras cadastradas). O dono precisa escolher uma regra só; sugestão: o Singu manda e os outros só leem (V1-D05, B-06). |
| **P03 Prospecção ativa** | SDR (Assistente de Vendas) · Comercial · RV. O SDR só prospecta ex-clientes e prospects (IPC) — DD-41; o closer prospecta quando não está orçando (RN-03) | **Promo Champions** (cadências, `/sdr`, coluna "Ativação (SDR)") + **Hello V3** (ligação/discador) + **Zapp V2** (WhatsApp/e-mail) — telefones vêm do **Singu** | SDR liga/escreve, registra atividade, qualifica e passa ao Closer. **Passos do SDR:** recebe o lead já qualificado pela Inteligência; consulta se a empresa está livre (P02); liga; descobre o decisor da compra de brindes (Marketing, Compras ou RH); envia a apresentação e o catálogo do nicho; registra os dados do comprador no Singu; entrega ao closer só o lead aquecido (C2-29). **Ordem de prospecção do dono:** 1º Sicoob, 2º Sicredi, depois os outros sistemas cooperativos, com roteiro, e-mail e assunto por grupo de cliente; as ligações são ouvidas para corrigir e treinar (COB-C4 C15, C5-ME-24). **Toda ligação, mensagem, e-mail e SMS com o contato fica registrado no Singu, para sempre** (DD-45). Regras de 2024: não prospectar empresa com orçamento em andamento nem da carteira de outro vendedor; o portfólio sai do e-mail do dono da carteira; registrar os contatos no mesmo dia (V5-39). **Disparo em massa** (Talk X / Multiplix; regras propostas em 26/09/2026, aceite do dono NÃO VERIFICADO): até 500 mensagens por dia por número e 200 destinatários por envio sem confirmação extra; ~~cliente só recebe se escreveu à Promo nos últimos 180 dias~~ — **recusado pelo dono**: vale "todos aptos" por padrão (ADR-007 de 26/09, reconfirmado em 03/11; FA-46); consentimento "revogado" nunca recebe (DD-93 c); quem pediu "PARE" sai de todas as listas; telefone geral da empresa só para fornecedor e transportadora (C6-A-07). **Divergência histórica:** o roteiro de prospecção de 2024 prometia "frete cortesia", apresentava a Promo como "fabricante e importadora" e tinha meta de 1.000 ligações por dia — não reaproveitar em cadência nem em agente de IA; vale a política de frete de 05/11/2026, e a Promo compra sob demanda e personaliza, não fabrica (C1-A-18, C6-C-05). | Singu (contato) → Champions (oportunidade `lead → qualified`) | Lead (telefonia/e-mail/Whatcrm) + SPA 2010 Comercial SDR | **[PARCIAL]** pipeline e motor de cadência do Champions **[CONSTRUÍDO, SEM TESTE]** (nenhuma cadência cadastrada na auditoria de 29/11; não reconferido no banco). Hello → Singu/Champions **[A CONSTRUIR]** (o Hello só importa contatos do Bitrix, `useBitrixSync.ts:27-44`). Registro de cada ligação, e-mail e SMS na linha do tempo do contato no Singu (DD-45) **[A CONSTRUIR]**; a tabela de interações do Singu já existe **[CONSTRUÍDO, SEM TESTE]** (anexo ZAPP-CONTEXTO-CHAMPIONS-SINGU §4.2). Envio pelo Zapp a pedido de outro sistema **[A CONSTRUIR]**: a porta de sistemas do Zapp está desligada (`Zapp_Web_V2/supabase/functions/public-api/index.ts:7` responde 410). O porte do Sales Machine (plano-D21) não começou; o Champions já tem motor de cadência próprio, então a decisão é qual motor fica (V1 A-15). |
| **P04 Lead pelo site** | Cliente (sozinho) | **Sites** Promo Brindes V1 / Premium V1 / Brindes Sicoob V2 | Cliente navega no catálogo (lido do Gifts) e pede orçamento ou compra (Sicoob). | Site → `lead.criado` → Singu (empresa/contato) + Champions (oportunidade, para o vendedor da carteira) | n8n Gifts Store → Bitrix (cria cartão na SPA 2272 e apaga os anteriores; em modo teste tudo cai no usuário 1 — V6 C-06) | **[PARCIAL]** site V1 **[CONSTRUÍDO]**: grava no próprio banco e manda e-mail (Resend) para adm01@ porque falta o destino do alerta comercial (`api/_lib/commercialTeamAlerts.ts:23,31,38`); envio ao Singu/Champions **[A CONSTRUIR]**. Portal Sicoob **[CONSTRUÍDO]** como sistema comercial próprio (exercitado: 14 pedidos de teste, o último em 16/10/2026); saída ao Bitrix desligada na tela em 28/11; entrega ao Champions **[A CONSTRUIR]** (DD-19). Premium: envio do briefing **[CONSTRUÍDO, SEM TESTE]**, sem destino configurado (`src/app/api/briefings/route.ts:430` responde `DESTINATION_UNAVAILABLE`). |
| **P05 Atendimento (1º contato e conversa)** | Closer / atendente · Comercial · RV | **Zapp Web V2** (WhatsApp/e-mail), ficha 360° do **Singu** ao lado; **Fuxico** lê o Gmail e informa o Champions | Conversa nasce na fila. **Antes de distribuir**, o sistema confere se o lead já foi cliente de algum vendedor (ex-cliente — DD-41) ou veio por indicação de cliente ativo; nesses casos vai para esse vendedor (pipeline do dono, V6 A-04). Depois, o closer se apresenta por telefone com o roteiro padrão e levanta necessidade e prazo antes do orçamento (COB-C4 C03). Conversa que chega ao número geral vai para a fila única e o gestor comercial distribui (RN-06); conversa no número do próprio vendedor fica com ele (plano-D7); cliente da carteira deve cair direto no vendedor dono, lido do Singu (DD-47; C5-LG-10). **Contato novo pelo WhatsApp** fica com quem atendeu até ser ligado a uma empresa; ligado, passa à carteira da empresa; quando o contato existe nos dois, o Singu vence em nome, documento e empresa e o Zapp vence em apelido, último acesso e consentimento (C6-A-06). Contato que já é da carteira de outro vendedor: decisão pendente — ver Parte 10.2. Prazo para atender lead: **1 h útil** (RN-16). Regras de atendimento que o Zapp precisa cumprir (planejamento de out/2026, plano-D7, plano-D28, RN-30): um número por vendedor, em celular corporativo com chip no CNPJ; ninguém vê a conversa do outro; o gestor vê todas; assunto de nota vai para o Financeiro; conversa parada há mais de 3 dias entra na ronda do gestor; mensagem transacional das 7h às 21h, marketing de segunda a sexta, 8h–18h (RN-17). **Linhas de WhatsApp (plano-D28, planos CH-15/CH-52 e ZA-03/24/26):** além da linha de cada vendedor, Financeiro, Compras, Logística, Marketing e Gravação têm linhas de setor; número novo passa 2 a 3 semanas em aquecimento, só com mensagens de serviço e respostas (o plano CH-52 fala em 14 dias, ajustável); número banido ou caído → as cadências do vendedor param e as conversas vão à linha do setor, com aviso ao vendedor e à TI; celular desconectado há 10 minutos → alerta; perdido ou roubado → a TI derruba a sessão; vendedor desligado → a linha vai com a carteira ao substituto (RN-19) e mensagem ao número dele cai na linha do setor; proposta sem canal marcado não sai; nenhum número que o cliente conhece (ex.: a linha 44 do Whatcrm) é desligado antes de estar no Zapp (C5-E1-16, C5-E3-03, C5-PL-12). **Tipos de mensagem:** transacional (proposta, boleto, NF, status), marketing e interna; o descadastro só bloqueia marketing; "não me mande nada" é decidido por uma pessoa e registrado; Fator X fora do ar → mensagem fixa (no máximo 1 por hora) e fila humana (C5-PL-12). **Código de identidade do WhatsApp (LID):** o Zapp guarda o par LID + telefone; se chegar só o LID, procura o telefone já conhecido antes de criar contato; o que não resolver vai para conferência e nunca vira cadastro novo no Singu (C5-LG-12). **Golpe:** pedido ou pagamento vindo de domínio de e-mail diferente do cadastrado no Singu é conferido por telefone antes de seguir (RN-24; C6-B-15). **Contexto ao lado da conversa (DD-47):** o Zapp mostra, lido do Singu e do Champions, o vendedor dono e o SDR, o perfil do contato, os orçamentos e pedidos com a etapa, a cobrança e o pós-venda (anexo ZAPP-CONTEXTO-CHAMPIONS-SINGU). **Toda interação fica no Singu, para sempre (DD-45):** cada mensagem e ligação de WhatsApp e cada SMS (enviado e recebido) pelo Zapp, cada e-mail (Gmail/Fuxico) e cada ligação de voz (Hello) viram um registro na linha do tempo do contato no Singu. A limpeza de 730 dias do Zapp foi desligada por decisão do dono (Zapp #3714 mesclada em 06/12/2026 22:09 UTC e aplicada: 0 rotinas `lgpd-*`, prazos 36.500 dias). Pedido de eliminação ou descadastro pela LGPD: decisão pendente DD-51. Ao encerrar, a conversa vira oportunidade no Champions. | Zapp → `interacao.registrada` (cada mensagem, ligação e SMS) → Singu (linha do tempo do contato); Zapp → `atendimento.encerrado` → Champions (oportunidade); Singu + Champions → Zapp (contexto da conversa, DD-47) | Canal Aberto / Whatcrm → Lead | **[PARCIAL]** recepção de WhatsApp no Zapp **[CONSTRUÍDO]** (exercitado: ~9 mil mensagens recebidas por semana). Fila Zapp → Singu **[PARCIAL]**: o enfileiramento rodou (474 conversas de 26/09 a 05/10), o envio nunca rodou porque faltam 2 segredos no cofre do Zapp (só o dono cadastra), e a fila só ganha item quando o atendente encerra a conversa na tela do Zapp (V1 B-01); além disso manda só um resumo por conversa, e a DD-45 pede cada interação (anexo ZAPP-CONTEXTO-CHAMPIONS-SINGU §4, V-02). Ligação de WhatsApp, e-mail, voz e SMS → Singu **[A CONSTRUIR]**. Distribuição: o Zapp hoje **distribui sozinho** (rodízio, menos ocupado ou habilidade, rebalanceando a cada 5 minutos), contra a RN-06; a fila do número geral precisa ficar em distribuição manual, e o roteamento pela carteira do Singu é **[A CONSTRUIR]** (C5-LG-10; anexo Z-05). Contexto na conversa (DD-47): ficha 360° do Singu **[CONSTRUÍDO]** (leitura, ainda sem filtro por carteira); orçamento e pedido do Champions **[A CONSTRUIR]**. Expurgo de 730 dias do Zapp: desligado por decisão do dono e aplicado (Zapp #3714, mesclada em 06/12/2026 22:09 UTC; 0 rotinas `lgpd-*`, prazos 36.500 dias). Linhas de setor, aquecimento e tratamento do LID: NÃO VERIFICADO no código. Fuxico → Champions **[A CONSTRUIR]**: o Fuxico não tem ligação com Champions, Supply ou Singu; a única saída é o Bitrix e o Slack (V1 B-11). Conferência "já foi cliente / indicação" **[A CONSTRUIR]**. |

**Linha de base da captação (Bitrix, 09/03/2026), para medir a Fase 0:** 93,6% dos 12.061 leads estavam sem dono e só 6,3% viraram negócio; 1,2% da base de 51.846 empresas estava ativa. Metas a medir no Singu/Champions: % de leads distribuídos em até 1 dia útil (RN-06), % de prospects do rodízio ativados em 6 meses (RN-03), conversão lead → orçamento → pedido por origem (Lux, site, WhatsApp, indicação, feira, Freeshop) (C6-A-11).

---

## FASE 1 — ORÇAMENTO

Prazos desta fase decididos pelo dono: layout em **8 h úteis** (RN-16); **prazo para o orçamento sair da fila (ser montado) pela prioridade em 4 h, 24 h ou 48 h** (sem prioridade = Média), com aviso ao responsável e à diretoria quando estoura — desenho do Bitrix no BizProc 4852 "Fila | Prazo e Cobrança" (`quote-templates.json`, dado cru não publicado — na pasta de trabalho `~/projetos/_tmp/claude/manual/validacao/bx/`; V6 B-03). **Correção v1.3:** o 4852 é de **montar** o orçamento, não de retorno ao cliente nem de follow-up; é manual e **nenhum robô de etapa o chama** (leitura de tela de 06/12/2026, `fontes/bx2/ROBOS/ROBOS-RESUMO.md` §2 item 2; `fontes/BX-B2.md` D-07). Se existe prazo para montar o orçamento é pergunta ao dono (decisão pendente — ver Parte 10.2; recomendação: sim, 4/24/48 h) (RB2-06, RB1-A01, DIV-A13 do `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md`); follow-up depois do envio em **4 h, 24 h e 48 h** (plano-D3); **validade da proposta de 7 dias** (RN-05); lead ou orçamento **parado 15 dias** volta à fila do gestor, com alerta no 10º dia (RN-20). Desconto acima de 15% trava o orçamento em "aguardando coordenador comercial" por até **2 h úteis**, com registro de quem liberou e do motivo; a cadência **avisa o vendedor no 5º dia** dos 7 de validade e para no vencimento (plano CH-81, CH-82, GI-29). O Champions precisa herdar essas réguas. **Metas do processo de orçamento (v1.4, 07/11/2025; referência para os painéis, não regra):** orçamento montado em 15–30 min; 1º layout em 24–48 h; aprovação da 1ª versão acima de 60% e aprovação técnica acima de 70%; menos de 3 ciclos; conversão acima de 30%; aprovação financeira acima de 80%; ciclo total de 5–7 dias. Tempo de criação de arte: kit 30–45 min, logo novo 60–90 min, várias personalizações 45–60 min (C1-A-11).

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P06 Abrir a oportunidade** | Closer · Comercial · RV | **Champions** (`/pipeline`) | Oportunidade em "Qualificado" ligada à empresa/contato do Singu (por `singu_empresa_id`). | Singu → Champions | Negócio / Orçamento "⚠ Solicitações" | **[PARCIAL]** pipeline **[CONSTRUÍDO]**; leitura do Singu **[A CONSTRUIR]**: o Champions usa a tabela própria `clients` e casa cliente por e-mail e depois por telefone, descartando o id do Singu que vem do Gifts (`supabase/migrations/20261001190000_dedupe_unique_constraints.sql:140-165`; V1-D09). |
| **P07 Montar o orçamento** | Closer · Comercial · RV | **Promo Gifts V4** | Busca produto (catálogo multi-fornecedor: XBZ, Stricker/SPOT, Asia, Só Marcas), confere estoque, escolhe cor, **técnica, local, nº de cores e tamanho da gravação** (regras de personalização do Gifts), simula preço (VP + VG) × M e frete CIF/FOB (regras de preço, mínimo, prazo e catálogo detalhadas logo abaixo da tabela, "Complementos do P07"). **Desconto:** até 15% o vendedor dá sozinho; acima, o gestor comercial aprova (RN-04; o teto do gestor, 25%, é a pergunta Q11, pendente), em até 2 h úteis (plano CH-81). **Preço da gravação:** custo × 2,15, nunca abaixo do faturamento mínimo da técnica; o setup é piso, não soma — cobra-se o maior entre setup e quantidade × preço (projetos de tabela de gravação no Acervo; V5-28). **Margem mínima:** venda abaixo de 2× o custo do fornecedor precisa de aprovação do diretor comercial, senão o Financeiro pode recusar em P16 (regra da equipe de 23/11/2026 — confirmar com o dono; V5-13). **Frete:** política de 05/11/2026 da Diretoria Financeira, para entrega única — até R$ 2.999,99 FOB (cliente paga); R$ 3.000–4.999,99 a Promo paga até R$ 150; R$ 5.000–9.999,99 até R$ 250; a partir de R$ 10.000 grátis; o Gifts calcula e o Loggi respeita o teto (confirmar com o dono que vira decisão; V5-11). **Técnica oferecida:** o vendedor só vê a técnica que tem **Ficha Técnica Produto × Técnica (FTPT)** *validada* ou *em teste* para aquele produto; *em teste* avisa prazo maior e 1ª peça obrigatória (regra do dono, 06/12/2026; ver `anexos/FICHA-TECNICA-DESIGN-FAST.md`). Cliente escolhido vem do **Singu**. | Singu (cliente) → Gifts → orçamento `draft` | Orçamento (QUOTE) etapas 1–2; SPA 2018 Cotações Comercial | **[PARCIAL]** catálogo e montagem **[CONSTRUÍDO]** (exercitado: 4 orçamentos de teste; catálogo com ~8,5 mil produtos e ~28 mil preços de gravação, retrato de 06/12 do branch `contexto`). Aprovação de desconto **[DEFEITO]**: só os papéis supervisor, gerente e admin aprovam; o papel `coordenador` não consegue (`can_manage_quotes` = `role IN ('supervisor','admin','manager')`: `Promo_Gifts_V4/supabase/migrations/20260426102150_2aa24487-e179-4249-b5f8-9900dfec6601.sql:16-25`; a ponte também barra o `coordenador` na escrita: `supabase/functions/crm-db-bridge/query-policy.ts:524-526`) — o Coordenador de Vendas precisa receber o papel supervisor (V1-D06). Regras de produto aprovadas em 04–05/12 (código Promo, multi-fornecedor, gravação por categoria), teto de desconto de 15%, margem mínima e política de frete **[A CONSTRUIR]**. Filtro de técnica pela FTPT **[PARCIAL]**: o Gifts já guarda produto × local × técnica com nº máximo de cores (`Promo_Gifts_V4/supabase/migrations/20251214204856_…sql`), sem parâmetros de produção nem situação da ficha. Trava de preço defasado **[CONSTRUÍDO, SEM TESTE]**: o orçamento não fecha com item de preço vencido sem "Confirmar com fornecedor" (`Promo_Gifts_V4/src/hooks/quotes/stale-price-guard.ts:20-43`, chamado em `useQuoteBuilderState.ts:768`; sem teste automatizado; C3-E-11). |
| **P08 Pedir layout/mockup** | Closer pede; **Coordenador de Criação** distribui e aprova; **Designer** cria · Artes · RV | **Promo Design V2** (O.S. de criação), aberto pelo **Gifts** | Briefing + logo + produtos → fila da coordenação → designer → 1 mockup por produto → aprovação técnica da coordenação (ou correção com motivo) → mockup volta ao orçamento. **Prioridade = mockup de pedido já fechado com o cliente**; "Em correção" é para ajuste rápido de proposta já enviada; cada item anda separado (pipeline do dono, V6 A-08). SLA: 8 h úteis (RN-16; alertas 4 h/8 h). Construir fila, aprovação, correção e SLA no Design (plano-D4). **Checklist técnico do layout:** 300 dpi e CMYK; versões numeradas (v1, v2, v3…); reprovação com motivo de lista fixa (C1-A-15). **Redesenho de logo** em 3 casos: baixa resolução, sem vetor (.ai/.eps/.svg) ou cor que não serve à técnica; o pedido de arquivo ao cliente sai pelo vendedor (C6-C-07). O vendedor acompanha no Champions a etapa do layout de cada item (na fila, em criação, em aprovação, pronto) sem perguntar a Artes, e o orçamento só vai ao cliente quando todos os itens têm layout (C5-ME-16). **Prova virtual de gravação** (modelo do Fast, 02/07/2024; C10-3-02): data, produto, cor, código, dimensões, área de gravação, frente e verso, tamanho do logo, técnica e Pantone, com a marca "imagem meramente ilustrativa". Regras fixas no rodapé: o Pantone vem do vendedor (hoje, do cadastro da marca no Singu — DD-38); sem Pantone a cor é aproximada a olho, sem garantia; a revisão final é do cliente, e erro de texto ou de arte aprovado não é da gravação; cor exata só em produto branco — em produto colorido fica 2 a 3 tons mais escura; letra muito pequena ou fina não grava legível. O Design e o Gifts devem mostrar esses avisos na aprovação do mockup **[A CONSTRUIR]** (C10, v1.7). No Bitrix de nov/2026 era **um cartão de Artes por orçamento** (com um mockup por item); este passo diz que cada item anda separado — decisão pendente — ver Parte 10.2. | Gifts → `layout.solicitado` → Design → `layout.aprovado_coordenacao` → Gifts/Champions | Orçamento "✨ Solicitação \| Layout" → robô 522 / BizProc 4776 (abre **um cartão de mockup por item** na SPA 2284 e avisa o vendedor) → SPA 1114 Artes \| Criação (funis 52 Coordenação e 56 Designer) → robô 1786 devolve | **[PARCIAL]** editor de mockup do Design (`/mockup/editor`) **[CONSTRUÍDO]**, sem vínculo com orçamento. Entrada Gifts → Design, fila, aprovação da coordenação e SLA **[A CONSTRUIR]**. A criação segue no Bitrix + app `fechamento-artes` da VPS. IA do Design sem chave do OpenRouter (NÃO VERIFICADO: segredos não foram lidos). |
| **P09 Revisão do vendedor** | Closer | **Gifts** | Vendedor revisa o mockup; se precisar, devolve com motivo (volta ao mesmo designer). **Rodadas sem limite**; o vendedor é a ponte entre cliente e Artes; contador de rodadas só informativo (RN-23); depois de 3 reprovações, a coordenação revê o briefing ou orienta o designer (C1-A-15). Divergência histórica: até nov/2025 o processo limitava a 3 rodadas e cobrava as extras; a RN-23 acabou com o limite (C1-A-12). | Gifts → `layout.correcao` → Design | Orçamento "⚡ Revisão \| Layout" / "⚠ Correção \| Layout" (robôs 1716 → 756) | **[A CONSTRUIR]** |
| **P10 Proposta pronta** | Closer | **Gifts** (PDF da proposta com mockups) → **Champions** | Gifts gera PDF e envia o orçamento **completo** (cabeçalho + itens + gravação + grupo de produção + mockups) ao Champions. **O PDF traz:** uma página por produto, tabela de preço por quantidade, condições de pagamento e prazo logo abaixo da tabela, contato no rodapé (C1-A-16). **Empresa na proposta (C9-B-16):** o modelo do n8n de nov/2025 trazia fixos no rodapé o CNPJ e a razão social da Brasil Marcas; com 3 empresas emissoras (plano-D18), a proposta deve mostrar a empresa que vai faturar, escolhida já no orçamento, ou sair sem CNPJ até a escolha no P15 — decidido em 08/12/2026 (DD-133) (C9, v1.6); mantém os textos do modelo de nov/2025 "valores para produtos já personalizados", "todos passam por controle de qualidade", desconto por unidade e global e frete em linha própria (C4-C08). **Imagem de cada produto no PDF (C8, v1.5; C8-5-02):** o vendedor escolhe, produto a produto, entre o mockup aprovado (P08) e a foto do produto no catálogo do Gifts; item sem imagem personalizada sai com a foto do catálogo (BPMN "Orçamento à cotação" v5, 2023, servidor `Visão\Gestão\Organograma e Processos 2026\Rotinas e Processos\Comercial 1\Orçamento-Cotação\BPMN\`). Divergências históricas: o código antigo da proposta era 2 dígitos do vendedor + sequência, com o arquivo aprovado salvo como "código + empresa" numa pasta do servidor por ano/mês/dia (serve para achar arquivos antigos; hoje o número vem do orçamento do Gifts) (C1-A-16, C6-C-07); o modelo de nov/2025 dizia "válido por 15 dias" e "pagamento após a entrega" — valem 7 dias (RN-05) e 50% de sinal para cliente novo (RN-07) (C4-C08). | Gifts → `orcamento.enviado` → Champions (`quotes` visível ao vendedor) | n8n "Proposta Comercial PDF" (Gotenberg; o texto fixo ainda diz "válido por 15 dias", contra os 7 dias da RN-05); "⚡ Revisão PDF" | **[DEFEITO]** o botão "Sincronizar com Promo Champions" manda para o banco **antigo** do Champions (`Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16`, `rapjswienfhkobhlamxb`; o Champions atual é `usyxfpqlsspldubptrdl`) e leva só o cabeçalho (`Body`, linhas 18–27). No Champions o pacote cai na tabela-espelho `quotes_inbound`, que só aparece numa tela de administrador (o banco deixa o vendedor ler, mas não há tela para ele; V1-D08). O Gifts ainda grava no Bitrix (`sync-quote-bitrix`). |
| **P11 Enviar ao cliente** | Closer | **Champions** → **Zapp V2** | Champions manda a proposta por WhatsApp e/ou e-mail **pelo Zapp**, com link de aprovação. **Pendência (Parte 10.3):** o exemplo do dono de 06/12 põe a proposta "enviada pelo Zapp Web V2, por e-mail ou WhatsApp", e a DD-03/DD-74 põem o e-mail no Gmail/Fuxico (o Zapp não vira cliente de e-mail); recomendação: o Zapp é a tela que envia, e o e-mail sai pela conta Gmail corporativa do vendedor integrada ao Zapp (o Fuxico rastreia) — confirmar com o dono. A proposta **vale 7 dias**; vencida, o vendedor reemite com o preço recalculado (RN-05). **Canal:** vem do cadastro do contato no Singu; proposta sem canal não sai (volta para revisão); vendedor sem número ativo envia pela **linha do setor de Vendas** e a resposta cai no vendedor dono. Proposta pedida pelo cliente é mensagem **transacional** (sai das 7h às 21h, mesmo para quem pediu para não receber marketing); o follow-up é **marketing** (P12) (plano CH-15, ZA-01; C5-E1-16, C5-E3-02). **Contexto no Zapp (DD-47):** quem atende a conversa vê, vindo do Singu e do Champions, quem é o contato, de qual empresa e de qual vendedor da carteira, e em que pé está o orçamento (enviado, vence quando) — ver anexo Zapp contexto (Z-01..Z-20). **Registro (DD-45):** o envio e a resposta ficam na linha do tempo do contato no Singu, para sempre (ver P12). | Champions → `mensagem.enviar` → Zapp; status `sent`, pipeline `proposal` | Robô 1714 (Whatcrm linha 44 / e-mail) | **[PARCIAL]** e-mail pelo Resend **[CONSTRUÍDO]**, com link do **PDF** válido por 30 dias (não é link de aprovação). WhatsApp **[CONSTRUÍDO, SEM TESTE]**: sai direto pelo provedor que o vendedor cadastrar (Evolution, Meta, Twilio ou Z-API), sem passar pelo Zapp, e ninguém tem credencial cadastrada (`Promo_Champions_V2.1/supabase/functions/send-quote-to-client/index.ts:143-168,205-248`; `send-multichannel-message/index.ts:140-171`; V1-D11). Envio pelo Zapp e validade de 7 dias **[A CONSTRUIR]**; a API do Zapp para outros sistemas responde 410 "desligada" (`Zapp_Web_V2/supabase/functions/public-api/index.ts:7`; anexo Zapp contexto V-01). Status do orçamento no Zapp **[DEFEITO]**: a aba "Propostas em aberto" lê uma tabela própria do Zapp, não o Champions (`Zapp_Web_V2/src/components/inbox/tabs/SalesViewTab.tsx:18-40`; anexo Zapp contexto Z-14). |
| **P12 Negociação e follow-up** | Closer | **Champions** (cadência `quote_followup`, `/follow-up`) + **Zapp** | Follow-up em 4 h, 24 h e 48 h (plano-D3); *divergência histórica (C9-A-19):* até nov/2025 (POP 001 do vendedor e mapeamento HEFLO) o vendedor negociava preço e prazo com autonomia, sem aprovação; vale a alçada de desconto por vendedor (padrão 5%/10%) e, acima dela, o orçamento trava e pede aprovação (regra 7, 2 h úteis); não voltar a dar autonomia total em roteiro, treinamento ou agente de IA (C9, v1.6); aviso de vencimento; expiração automática; conversas registradas. Desenho do dono no Bitrix (SPA 1954 Follow Up): antes de insistir, o vendedor analisa o comprador (redes sociais, perfil, objeções, dores do cargo e do ramo) e segue a cadência 1-2-3 (V6 B-11). **Fuxico** avisa abertura de e-mail. **Regras da cadência:** o follow-up é mensagem de **marketing** — só de segunda a sexta, 8h–18h, em dia útil, dentro da cota diária do número, nunca para quem se descadastrou; para sozinha quando o negócio é ganho ou perdido; pausa com resposta automática de férias do cliente e retoma na data de volta; respeita o descadastro por canal (e-mail, WhatsApp, SMS) e por assunto (prospecção, orçamento, pós-venda); resposta do cliente no WhatsApp pausa a cadência (plano CH-51/54/58, ZA-01; C5-E1-19, C5-E3-02; anexo Zapp contexto Z-16). **Toda interação fica no Singu, para sempre (DD-45):** WhatsApp, e-mail, ligação de voz, ligação de WhatsApp e SMS, enviados e recebidos, entram na linha do tempo do contato. Fontes: Zapp (WhatsApp, ligação de WhatsApp, SMS), Gmail/Fuxico (e-mail), Hello (voz). A limpeza de 730 dias do Zapp foi **desligada por decisão do dono** (Zapp #3714 mesclada em 06/12/2026 22:09 UTC e aplicada: 0 rotinas `lgpd-*`, prazos 36.500 dias). Pedido de eliminação de dados (LGPD) × guarda para sempre: DD-51, pendente (jurídico). | Champions ⇄ Zapp | "✳ Negociação" e "⏱ Acompanhar \| Follow Up" (sem prazo; SPA 1954 só desenho) | **[PARCIAL]** expiração automática por cron **[CONSTRUÍDO]**; motor de cadência **[CONSTRUÍDO, SEM TESTE]**; régua 4/24/48 h e validade de 7 dias **[A CONSTRUIR]**. Fuxico **[DEFEITO]**: sequências e teste A/B contam como "enviado" sem enviar nada (o login Google é só leitura, `gmail.readonly`; `Fuxico_V2/supabase/functions/process-sequences/index.ts:217-223`, `ab-test-dispatch/index.ts:115-118`; V1 B-10); e o Fuxico não avisa o Champions de nada (V1 B-11). Registro no Singu **[PARCIAL]**: a volta Zapp → Singu só nasce quando alguém encerra a conversa na tela e está parada (474 itens à espera de 2 segredos; `Zapp_Web_V2/supabase/migrations/20260908180000_crm_contact_links_and_sync_outbox.sql:60-90`; anexo Zapp contexto V-02); linha do tempo com os 5 canais **[A CONSTRUIR]** (anexo Zapp contexto §4). Cadência visível no Zapp **[A CONSTRUIR]**; a pausa por resposta existe no Champions **[CONSTRUÍDO, SEM TESTE]**, mas escuta a Evolution direto, não o Zapp (`Promo_Champions_V2.1/supabase/functions/whatsapp-inbound-webhook/index.ts:484-485`). |
| **P13 Decisão do cliente** | Cliente aprova pelo link/e-mail; Closer registra | **Champions** | **Aprovado** (registro da aprovação do cliente: link assinado ou e-mail corporativo, ver P17) ou **Perdido** (motivo de perda obrigatório; lista que o dono já tinha: Valor, Prazo, Atendimento, Desistiu da compra — pipeline de Orçamentos do Closer no servidor, V6 A-03). **Três finais do orçamento:** aprovado; **declinado** (o cliente disse que não segue — motivo obrigatório); **recusado** (sem resposta até o fim da validade) (POP 001 de Artes e processo comercial de 22/08/2025; C4-C17, C1-A-15). Gifts recebe o status de volta. **Contexto no Zapp (DD-47):** o status do orçamento (enviado, aprovado, recusado, vencido) aparece para quem atende a conversa (anexo Zapp contexto Z-14). Divergência histórica: a regra antiga do Gifts "não existe orçamento aprovado; orçamento vira só PDF" foi superada — a aprovação do cliente é registrada no Champions (DD-20; C6-D-16). | Champions → `orcamento.aprovado` / `orcamento.perdido` → Gifts | "✅ Orçamento Aprovado" (robô 490 cria Negócio funil 30) / "⚠ Perdemos" (sem motivo) | **[PARCIAL]** botão "Aprovar" **[CONSTRUÍDO]** (é o vendedor que clica). Motivo de perda **[PARCIAL]**: existe no `/pipeline` desde 02/12 (PR #889; `src/components/pipeline/MotivoDePerdaDialog.tsx:29-45`), mas é opcional; o "Rejeitar" do orçamento não pede motivo (V1-D02). Aprovação do cliente por link **[A CONSTRUIR]** no Champions, com dois pontos de partida prontos: o portal Sicoob tem aprovação por link com assinatura **[CONSTRUÍDO]** (`Brindes_Sicoob_V2/supabase/functions/quote-approval/index.ts:34-79`) e o Gifts tem a base de banco (tokens e resposta do cliente, sem página pública) (V1 C-02, V1-D03). Volta Champions → Gifts **[DEFEITO]**: o Gifts só aceita "aprovado" quando o orçamento está em rascunho, então recusa orçamento já enviado (`fn_apply_crm_callback`, linhas 25–31 do retrato em `origin/contexto:docs/contexto/supabase/functions/public/`). |

**Complementos do P07 (regras de preço, mínimo, prazo e catálogo — v1.2).** Estado de construção na coluna HOJE do P07.
- **Markup do produto:** desde jan/2026 o catálogo usa **115%** (preço = custo do fornecedor × 2,15, o mesmo fator da gravação) e guarda um preço sugerido de custo × 2,50; o "30%" de planos antigos foi trocado pelo 115% no próprio plano. Entre ×2,15 e a margem mínima de ×2,0 fica o espaço de desconto do vendedor. Confirmar 115% como markup oficial, para todos ou por fornecedor: decisão pendente — ver Parte 10.2 (C5-GS-01).
- **Margem mínima de 2× e a Só Marcas:** a política da SPOT também não aceita margem abaixo de 100% no preço ao cliente final (C3-C14). O banco do Gifts já teve markup de **50% para a Só Marcas** (1,5× o custo, abaixo do piso de 2×): a Só Marcas é exceção ou sobe para o padrão? Decisão pendente — ver Parte 10.2 (C3-E-05).
- **Preço da gravação:** (1) nenhuma gravação sai abaixo de **R$ 1,50 por peça**; (2) cor adicional com desconto conforme a tabela da técnica — serigrafia em metal: 2ª cor −20%, 3ª −25% (total ×1,80 e ×2,55; 4 cores ×3,20); UV digital em plástico e tampografia de caneta: 2ª −10%, 3ª −15%; (3) quando a técnica cobra por cor, o setup (faturamento mínimo) também se multiplica pelo nº de cores; (4) o setup é custo e recebe o mesmo ×2,15, aplicado na hora do orçamento, nunca gravado no custo; (5) silk 360° = preço do lado ×1,5, só 1 cor; fotolito A3 +R$ 50 por cor; (6) o setup de cada tabela é definido por quem aprova as tabelas de gravação (C3-E-01, C5-GS-02).
- **Técnicas e locais:** cada local de gravação recebe uma única técnica; o produto pode ter vários locais e o preço é a soma, cada técnica com seu próprio faturamento mínimo, sem desconto por combinar. Sublimação não se combina com outra técnica e só serve para tecido sublimático (C3-E-02).
- **Quantidade mínima:** o orçamento usa o **maior** entre o mínimo da técnica, o mínimo da categoria (ex.: canetas premium, sacochilas e cadernetas 50; blocos 100) e o pedido mínimo de venda do produto (C5-GS-07, C3-E-10). Pedido só entra com **estoque no fornecedor**; sem estoque, o vendedor e o cliente são avisados (regulamento de vendedores 2025; C4-C12).
- **Preço firme × preço de referência:** preço não conferido com o fornecedor há mais de 60 dias (prazo ajustável pelo administrador) trava o fechamento até o vendedor clicar "Confirmar com fornecedor"; estoque baixo = 10 unidades ou menos (50 na Asia Import) (C3-E-11). Na **Só Marcas** o preço do catálogo é só referência (atualizado 2 vezes ao dia) e só vale depois do orçamento formal com o vendedor dela: o item leva "preço a confirmar" e o Compras confirma antes da formalização (C3-C10).
- **Custo SPOT/Stricker (C9-A-01):** na API da SPOT, o "Price" (faixas 1–5) é o preço de tabela (50% do catálogo impresso, sem condição comercial) e o "YourPrice" é o preço com a condição comercial da Promo. O custo do item no Gifts deve ser o YourPrice quando vier preenchido; hoje o Gifts usa o Price1 e mostra o YourPrice como "preço de venda" na tela de fornecedores do produto — corrigir o rótulo e a regra (em 08/12/2026 os dois coincidiam em 396 de 399 SKUs). Produto sem condição comercial vem com os dois iguais. (C9, v1.6)
- **Estoque do fornecedor que não é firme (C9-A-02):** (1) SPOT: item do catálogo "Stockout" não tem reposição — o vendedor só promete o que está em estoque agora e não oferece recompra do mesmo item; para os demais itens a API informa as próximas entradas, e o Gifts mostra essa data quando o estoque atual não cobre o pedido. (2) XBZ: quando o status de confiabilidade diz que o estoque não é confiável, o item mostra "estoque a confirmar" e o vendedor confirma antes de prometer; a XBZ manda dois números de estoque, que o Gifts guarda e não soma sem conferir. (3) Produto "ponta de estoque" (XBZ) ou "Stockout" (SPOT) leva selo de última unidade, sem data de reposição. Não confundir com o `is_stockout` do Gifts (produto que o fornecedor deixou de vender). (C9, v1.6)
- **Preço promocional do fornecedor (C9-A-03):** XBZ ("ponta de estoque") e Asia Import (51 de 393 produtos em promoção em 30/11/2025, com etiquetas como "Black November", "-15% a -51% OFF" e "baixou o preço") marcam preços temporários, e a API não informa até quando valem. Decidido em 08/12/2026 (DD-131; proposta com item promocional vale 7 dias corridos): o item entra no orçamento com o aviso "preço promocional do fornecedor", a validade da proposta não passa de poucos dias e o Compras confirma o preço antes da formalização; se a promoção acabou, vale o preço cheio. (C9, v1.6)
- **Só Marcas — quantidade de referência do preço (C9-A-04):** o preço da lista é calculado para uma quantidade de referência informada em cada produto (de 25 a 500 peças) e há um mínimo sugerido (de 3 a 100). O Gifts guarda essa quantidade junto do preço; quando o orçamento pede outra quantidade, o item leva "preço a confirmar" e o Compras pede à Só Marcas o preço daquela tiragem antes da formalização. Como lançar no custo o desconto progressivo por tiragem da Só Marcas e da SPOT é dúvida do dono (nov/2025) ainda sem resposta (DD-134). (C9, v1.6)
- **IPI do fornecedor (C9-A-05):** o padrão "IPI 0%" do cadastro só vale quando o fornecedor não informa o imposto. A Só Marcas informa o IPI de cada produto na API (de 0% a 20%), e o preço "com impostos" dela é o preço mais esse IPI; aplicar 0% a ela deixa o custo até 20% abaixo do real. O custo de um item Só Marcas no Gifts usa o IPI informado por ela; o Finance confere com a NF de compra. (C9, v1.6)
- **Variações além da cor (C9-A-09):** tamanho (roupas P/M/G…, calçados, agendas e cadernos), gênero (ex.: camiseta masculina e feminina) e pauta (caderno com ou sem pauta). Cada combinação de cor e tamanho é um item próprio, com estoque e código do fornecedor próprios; na SPOT, o código do pedido junta referência + cor + tamanho. O Gifts já guarda o tamanho no item do orçamento (`size_code`); se o cadastro do produto guarda a grade de tamanhos e o gênero: NÃO VERIFICADO. (C9, v1.6)
- **Prazo prometido ao cliente:** o prazo de gravação mostrado no orçamento vem do cadastro da técnica no Gifts (`tempo_producao_dias`, dias úteis: laser UV/CO2 3; a maioria 5; decalque e emborrachado 10; heat transfer 15 — valores de cadastro, não medição) e cresce com a quantidade (C5-GS-15, C3-E-03). O prazo do fornecedor depende da hora do pedido: na SPOT, liso pedido no site até 16h sai no dia útil seguinte (Grande SP), e a gravação dela conta da aprovação da arte (48 h só se pedida na compra até 15h; senão 3 a 10 dias por técnica, mais o transporte) (C3-C02). Na Asia Import cada cor mostra estoque e data prevista de reposição, e o produto faturado pela matriz em SC soma o trajeto de transportadora ao prazo (C3-C11). O Supply guarda a tabela de prazos e a hora de corte de cada fornecedor.
- **Embalagem:** quando o fornecedor não informa, o Gifts marca "não informado", nunca "com caixa"; o vendedor confirma com o fornecedor antes de prometer caixa (C5-GS-10).
- **Fornecedor do item:** o Gifts pode sugerir o fornecedor (quem tem estoque, depois menor custo, depois menor prazo), mas **quem decide é o vendedor** (R2b). Divergência histórica: o desenho de fev/2026 escolhia sozinho e reservava estoque; reserva e pedido de compra são do Supply (P21) (C5-GS-04).
- **Fornecedores do catálogo:** XBZ, Stricker/SPOT, Asia Import e Só Marcas têm carga automática. **88 Brindes** (cerca de 40 itens carregados à mão, sem carga ativa) e **União/Pontual Brindes** (só uma raspagem do site, sem preço, estoque nem dado fiscal; preço previsto = código da planilha × 2,65) ficam fora: cotação manual no P21 ou carga própria? Decisão pendente — ver Parte 10.2 (C5-CT-11, C5-ME-04, C3-C15).
- **Pedido urgente:** a v1.4 do processo previa **taxa de urgência**; hoje prazo curto só pede autorização. O dono decide se a taxa volta: decisão pendente — ver Parte 10.2 (C1-A-14). O regulamento de vendedores de 2025 dava a autorização de prazo menor aos coordenadores de Compras e Logística ou ao diretor; em 2024 eram dois nomes da direção; o texto atual (§3.9) diz só a direção — decisão pendente — ver Parte 10.2 (C4-C12, C1-B-05).
- **Divergências históricas (não valem como regra):** o n8n ainda guarda pedido mínimo R$ 100, markup 2,5, frete grátis acima de R$ 299 e prazo de 15 dias — vale a política de frete de 05/11/2026 e a margem deste passo; antes de apagar as variáveis (plano N8-21/GI-21), o dono confirma se existe pedido mínimo (C5-E1-25). Em 2019 o preço somava tarifa do boleto, frete por peça, comissão 5%, imposto 5% e BV de 10–15% (NÃO VERIFICADO o que era o BV); em 2020 usava fatores por grupo de produto (1,2 a 1,5, siglas sem legenda). Vale a regra atual; conferir se o markup do Gifts cobre esses custos (C1-B-14, C1-C-09).

---

## FASE 2 — PEDIDO

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P14 Converter em pedido** | Closer | **Champions** | "Converter em venda": venda `won`, pedido `confirmed` com itens copiados do orçamento; orçamento `converted`. Todo pedido tem um **tipo** (padrão, evento, urgente, amostra, reposição) e um **número** C<nº do vendedor>-<sequência>-<item> (ex.: C1-597-1; no Bitrix era PEDIDO-2638-1; o prefixo C<n> é da **carteira** e passa ao novo titular quando a carteira troca de vendedor; a sequência é por carteira, contínua desde abr/2024, começou em 001 e não zera na virada do ano; na migração do histórico, o código antigo é guardado como está — C9-B-08 (C9, v1.6)), mostrado em todos os sistemas. Evento abaixo do prazo mínimo: o vendedor confirma com Compras antes de prometer (V5-33). **O Closer só converte quando o cliente já fechou modelo, quantidade e cor**; mudança depois disso é pedido de mudança (P18). O pedido leva nome, telefone e e-mail de quem acompanha a entrega; endereço de entrega diferente do de faturamento pede conferência dobrada (C1-B-05, C2-10). Se a venda tem presente para contatos do cliente (§5.12), o pedido reserva o presente no estoque e o vendedor escolhe os nomes (C1-A-22) **[A CONSTRUIR]**. | → `pedido.criado` (para Finance, Design, Supply, Loggi, Singu) | Negócio funil 30 "⚡ Validar Dados" | **[PARCIAL]** conversão **[CONSTRUÍDO]** (`fn_convert_quote_to_sale`; exercitada com as vendas de teste). O pedido leva de cada item só nome, quantidade e preço; técnica, local, cores e cor do produto se perdem (`supabase/migrations/20261208450000_quote_to_sale_audit_failure_visivel.sql:118-139`; V1-D10). Tipo de pedido e número C<vendedor> **[A CONSTRUIR]**. |
| **P15 Validar dados cadastrais e de faturamento** | Closer | **Champions** lendo **Singu** | CNPJ, razão social, IE, endereço de faturamento e de entrega (alternativo), pedido de compra do cliente (cooperativas e bancos não emitem), empresa emissora (nossa), **modo fiscal**. Dados corrigidos **no Singu**, nunca no Champions. **Modo fiscal — CONFLITO — ver Parte 10:** o plano-D16 manda ter um padrão por cliente (vazio = "remessa + venda após a entrega") copiado para o pedido; a RN-18 diz que "o vendedor é obrigado a escolher no pedido; não há padrão". Nas duas, depois da formalização só o Financeiro muda. **Travas (plano CH-06, GI-30; C5-E1-14):** sem CNPJ, endereço de faturamento, endereço de entrega (quando diferente) e modo fiscal escolhido, o pedido não vai à formalização (P17). Cadastro velho é atualizado no Singu antes de emitir o pedido (C4-C17). | Singu → Champions | BizProc 4536 → n8n "Adicionar Dados da Empresa" (só se alguém disparar) | **[A CONSTRUIR]** o Champions não lê o Singu. Os dados do Singu estão incompletos: só 47% dos clientes têm Inscrição Estadual, 13% estão sem CNPJ e os tipos de endereço estão despadronizados ("faturamento", "Comercial \| Faturamento", "entrega"); o Champions vai precisar de regra para achar o endereço de faturamento (V1 A-11). |
| **P16 Análise de crédito** | **Financeiro – Contas a Receber** (analista de crédito); decisão final **coordenadora financeira** (Danila Silva; no Bitrix o cargo cadastrado é "Diretora - Financeiro") · RV | **Promo Finance V2** | **Regra de crédito decidida pelo dono em 26/11/2026 (RN-07..RN-10, plano §4.2):** ① **cliente novo ou ex-cliente que volta a comprar** (o antigo "inativo reativado"; status do cliente = ativo / ex-cliente / prospect, DD-41): o Finance analisa (Serasa + cadastro) e define o limite; o cliente paga **50% de sinal + 50% na entrega**, e a produção só começa com o sinal confirmado. ② **Ativo, sem atraso, dentro do limite, com consulta de até 90 dias:** liberação automática; boleto **14 dias à vista**, **até 3x só acima de R$ 5.000**. ③ **Ativo acima do limite ou consulta com mais de 90 dias:** o Finance reconsulta (Serasa + score interno) e redefine. ④ **Boleto vencido há 15 dias ou mais, ou restrição:** só pagamento antecipado até regularizar. Prazo fora disso só com aprovação registrada da coordenadora do Financeiro ou do coordenador comercial. Piso inicial sugerido de limite: R$ 5.000. Bureau: Serasa Experian (plano-D33). Prazo para o Finance aprovar: **2 h úteis** (RN-16); estourou, avisa o Financeiro e o vendedor e passa ao substituto. **Três consultas registradas no pedido**, sem as quais o crédito não é aprovado: Receita, processos judiciais (Escavador, automático) e consulta financeira (Serasa); o sistema sugere a decisão com o motivo e o analista confirma. A consulta restritiva (Serasa/SPC) é um contrato único do Finance, usado pelos outros sistemas. A análise pode somar protestos, cartórios e processos trabalhistas (IEPTB, DataJud, DirectD, Infosimples). A compra do material de cliente novo só é liberada com o **sinal pago** (plano FI-04/FI-05, D33; C5-E1-22, C5-PL-13, C4-F07). **CONFLITO — ver Parte 10:** o pipeline "Financeiro – Liberação de Crédito" do servidor (consulta a cartório; com restrição, o gestor libera sem entrada ou com **30% de entrada**; V6 A-02) e a regra de 2024 (30%) dão outra entrada; a RN-07 diz 50%. Na prática, desde out/2026 o Financeiro aprova todo pedido no Painel Financeiro (V5-06). | Champions → `credito.solicitado` → Finance → `credito.decidido` → Champions | Funil 30 "⚠ Análise Cadastral 1ª Venda" → SPA 2006 (Receita → Escavador → Consulta financeira → Aprovado/Reprovado) — **opcional e sem campo de parcelas** | **[PARCIAL]** ida Champions → Finance **[CONSTRUÍDO]** (outbox com reenvio; exercitada em teste: 160 pedidos de análise de teste entre 01 e 06/12, `Promo_Finance_V2` tabela `analises_credito`). Decisão e volta ao Champions **[CONSTRUÍDO, SEM TESTE]**: nenhuma das 160 foi decidida, então a volta (`credito-analise/index.ts:32-33` → `receive-credit-decision`) nunca rodou (V1-D01, V2-OP-01). Escavador e consulta financeira são digitados à mão. Serasa, validade de 90 dias, score interno, sinal de 50%, regra das 3 parcelas e bloqueio por boleto vencido **[A CONSTRUIR]**. |
| **P17 Formalizar o pedido com o cliente (por e-mail)** | Closer | **Champions** → **Zapp** (e-mail) | **Regra RN-24:** vale a aprovação pelo **e-mail corporativo** da empresa compradora (link do e-mail, resposta do domínio ou e-mail anexado), vinda de um **contato cadastrado no Singu**; **WhatsApp não formaliza** — só dispara o reenvio do e-mail; e-mail pessoal só com liberação do gestor comercial. Modelo já usado desde set–out/2026 (V5-07): e-mail com prazo, arte, quantidade, CNPJ, endereço, forma de pagamento e o aviso de que mudar depois tem custo → cliente responde "APROVADO" → aprovação do Financeiro registrada no pedido → se negado, nova autorização do cliente. Ao encaminhar ao Financeiro, vai **a conversa de e-mail inteira** (todas as mensagens), não só o "APROVADO" (C6-B-12). O e-mail de formalização leva cópia do pedido e a arte aprovada (C4-C06); a cópia pode ir também pelo WhatsApp, mas só a resposta por e-mail formaliza. **O que o cliente confere na arte (C8, v1.5; C8-4-01):** a arte enviada para aprovação lista o que o cliente confere antes de aprovar — telefone, endereço, texto e imagem impressos na peça — e a resposta guarda quem aprovou e quando. Vem do modelo antigo de "Sugestão de arte" em papel (marca antiga Elite Brindes), com assinatura do cliente e a declaração "conferi e aprovo o layout; os dados e o texto estão corretos para a confecção" (servidor `Promo Supply\Compras\Companhia do Brinde\AAA SELEÇÃO\PROCESSOS\aprovacao\`). Não muda a RN-24: a aprovação vale pelo e-mail corporativo. "Pode fechar" no WhatsApp vira **intenção de aceite**: o Champions reenvia o e-mail de formalização e avisa o vendedor (DD-47; anexo Zapp contexto V-05, V-06). Por que a regra existe: já houve cobrança contestada porque o "de acordo" veio de alguém que tinha saído da empresa cliente — só vale o e-mail corporativo de um **contato ativo cadastrado no Singu** (C5-ME-14). **O pedido não formaliza** sem CNPJ, endereços, modo fiscal e com o orçamento vencido; **o item não segue** para Compras e Artes sem a formalização registrada, com a resposta do cliente arquivada no pedido (plano CH-04/05/06/82, GI-28/30; C5-E1-14). Só então o pedido segue para Compras e Artes. A comissão nasce provisionada aqui (RN-02) e meta e ranking contam nesta data (RN-25). | Champions → `pedido.formalizado` | Existia em 2025 (funil 30: Gerar PDF → Enviar → Aguardar aprovação); **removido** na versão de 2026 | **[A CONSTRUIR]** no Champions. A operação faz por fora: o vendedor encaminha a conversa a financeiro@, um fluxo n8n grava em `financeiro.aprovacao_pedidos` e o Financeiro aprova no Painel Financeiro da VPS (V5-07). A cláusula "Termos e Condições de Aceite" da proposta (desde fev/2026) ainda diz que o WhatsApp vale, contra a RN-24 — ajustar. |
| **P18 Desagrupar o pedido em itens** | Closer (classifica); regra automática | **Champions** | Cada item ganha o **grupo de produção** (pronta-entrega liso / fabricado liso / fabricado personalizado / gravação externa), a especificação de gravação (vinda do Gifts), a marcação **"cliente também aprova a primeira peça"** (RN-12 e demais casos da DD-40; o Design herda a marca na O.S.), a marcação **"faturar parcial"** quando for o caso (plano-D17) e a **data-limite de despacho** (P19). Cada item vira um evento para Design e Supply, e **cada item gera uma só solicitação no Supply**: liso compra na hora (a gravação externa é uma solicitação "filha" que espera a O.S.); fabricado espera a O.S. fechada. A sobra de compra (+2%; vidro e porcelana +3% — regra do dono, 06/12/2026) arredonda para cima, com no mínimo 1 peça a mais quando há gravação. Item sem grupo não segue e aparece como pendência; na implantação, produto sem grupo entra como "pronta-entrega liso **a confirmar**", com aviso ao comprador, e o bloqueio só começa numa data de corte — decisão pendente — ver Parte 10.2 (plano CH-08/09, SU-01/02, GI-01/06; C5-E1-15). **Mudança depois da formalização:** o orçamento fica travado no Gifts; item já enviado a Compras/Artes não se edita — o vendedor abre um **pedido de mudança**, que o Coordenador de Compras aprova ou recusa; aprovado, o pedido ganha nova versão (mesmo número) e todos os sistemas recebem o que mudou (plano CH-07/CH-14, SU-07, GI-10; C5-E1-12) **[A CONSTRUIR]**. | → `pedido.item.criado` (Design, Supply) | Robô 736 → SPA 2054 Item \| Negócio (+ NF 1474 e Planejamento Log 1452); n8n "Classificar Grupo Produto" (nenhum robô dispara) | **[PARCIAL]** envio de cada item liberado ao Supply **[CONSTRUÍDO]** (exercitado: 285 itens chegaram de 24 a 26/11). **[DEFEITO]** o pacote sai **sem valor e sem prazo**, por isso 284 ficaram presos na triagem do Supply (`Promo_Champions_V2.1/supabase/migrations/20261128130000_analise_credito_primeira_venda.sql:196-206`; o Supply já aceita valor, `receive-os-sync/mapping.ts:16-23`), e o e-mail do vendedor não casa com usuários do Supply (V2-OP-11). O plano-D12 manda pausar esse envio até o pedido levar os ids na O.S. Envio ao Design, grupo de produção, marca "cliente aprova a primeira peça" e "faturar parcial" **[A CONSTRUIR]**. Hoje Champions e Design mandam o mesmo item ao Supply duas vezes (plano SU-01). |
| **P19 Nasce a conta a receber + data-limite de despacho** | Automático (Finance); **Logística** define a data | **Finance** (títulos conforme a regra de crédito) + **Loggi** (data-limite e pré-cotação de frete) | Finance cria os títulos a receber conforme P16: **boleto em 14 dias**, contados da **entrega completa** (modo "remessa + venda após a entrega") ou da **saída** (modo "venda na saída"); até 3x só acima de R$ 5.000; cliente novo: 50% de sinal antes da produção + 50% na entrega (RN-07, RN-10, plano-D17). Ao mandar o pedido para produção, três times trabalham **ao mesmo tempo** (Compras, Artes e Logística): a **Logística vê o pedido inteiro, pesquisa prazos e define a DATA-LIMITE DE DESPACHO**, e todos os times trabalham contra essa data (desenho do dono, `Bitrix24\Projeto Bitrix 2026\…HEFLO_TEMPLATE_PROMO_BRINDES (2).docx` §10; V6 A-12). O Loggi pré-seleciona transportadora pela rota e peso estimado. **Avisos de boleto (DD-42):** o Finance gera e o Zapp entrega ao cliente e ao vendedor da carteira — 1 dia antes do vencimento, no dia e em atraso (ver P40). **Ritmo desenhado pelo dono em 2023–24:** pedido liberado → O.S. fechada e compra feita **no mesmo dia útil**; pedido de evento conferido todo dia por Compras até a entrega — confirmar se vira regra: decisão pendente — ver Parte 10.2 (C2-10). | Champions → `pedido.formalizado` → Finance, Loggi | SPA 1674 Contas a Receber (nada a preenchia); SPA 1452 Planejamentos Log (cotação automática em URL de teste) | **[A CONSTRUIR]** na `main` (FI-21; LO-01). Em andamento: Champions #1079 (aberta; fila `sales_outbox`, venda aprovada → Finance) e, no Finance, a `receber-venda-aprovada` da #750 (aberta) e a `receber-venda` da #776 (aberta) — a #770 foi **fechada sem merge** em 06/12 20:10 UTC; a #750 e a #776 criam duas funções diferentes para o mesmo evento: escolher uma antes de mesclar; dependem de migration no Finance (a coluna `origem` ainda não existe em `contas_receber`) (V1-D04, V2-OP-16). Data-limite de despacho e pré-cotação **[A CONSTRUIR]**. Avisos de boleto pelo Zapp **[A CONSTRUIR]**: a régua de cobrança do Finance manda WhatsApp sem passar pelo Zapp (`Promo_Finance_V2/supabase/functions/executar-regua-cobranca/index.ts:253-259`; anexo Zapp contexto Z-17). |

---

## FASE 3 — ORDEM DE SERVIÇO E COMPRA

> **P20 e P21–P23 correm em paralelo** no pronta-entrega liso (o caso mais comum; robô 1810 do Bitrix cria O.S. e compra ao mesmo tempo). Só no material fabricado a O.S. (P20) termina antes da compra (P21) (plano §4.1; V2-OP-18). Quem define a ordem das filas de Artes, Triagem e Manuseio é o **Coordenador de Compras**, no fim do dia anterior (evento primeiro, depois prazo, destino e quantidade); as coordenações executam a ordem. No sistema novo essa ordem vem do Supply e substitui a planilha impressa em 5 cópias (V5-26). **Ritmo de 2024 (decisão pendente — ver Parte 10.2):** o pedido liberado vai para O.S. e compra **no mesmo dia útil** (O.S. fechada, compra feita, prazo de produção conferido), e só segue para O.S. e compra quando modelo, tiragem e cor estão fechados com o cliente; pedido de evento é conferido todo dia por Compras até a entrega (planilhas de rotina de Compras e Artes do servidor; C1-B-03, C2-10). **Mensagens-modelo:** o Zapp terá, por departamento, os modelos que Compras e Logística já usavam no Bitrix (comprovante por fornecedor, O.S. para gravadora e para fabricante, cotação de produto/gravação/DTF/frete, consulta de estoque, troca e devolução na XBZ, acompanhamento de O.S.); quem manda é o sistema do passo, sempre por dentro do Zapp — **[A CONSTRUIR]** (C2-01).

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P20 Fechamento da O.S.** | **Coordenador de Fechamento de Arquivos / Arte-finalista** · Artes · RV; **Compras aprova** a ficha | **Promo Design V2** | Recebe o item (com `pedido_id`, `item_id`, nº do orçamento); fila Programado/Urgente/Diário na ordem definida por Compras; monta a ficha técnica (técnica, local, tamanho, cores/Pantone, nuance, quem aprova a primeira peça — vendedor e coordenador de design sempre, o cliente quando o pedido marca, DD-39/DD-40) validada pelas regras de personalização do **Gifts**; Compras aprova; arquivo final (URL assinada + hash) vai ao destino: **fornecedor/gravadora externa (via Supply)** ou **Fast (gravação interna)** — o plano do dono (§5.3, 26/11) manda a O.S. fechada ao Champions, ao Supply e ao Fast, com o campo "destino" (ver DD-11). **Quantidades na O.S. (regra do dono, 06/12/2026):** peça **lisa** (personalizada na Promo) — a O.S. traz a **quantidade vendida** e a **quantidade liberada pela triagem do Estoki para personalização**; peça **fabricada** — a O.S. já sai com **+2%** sobre a quantidade vendida para o fabricante terceirizado fabricar. **Fabricado personalizado: fecha ANTES da compra.** **Checagens antes de liberar a O.S. (regras de Artes de 2024, V5-27):** em pedido repetido, reaproveitar o arquivo conferindo se a logo mudou; logo sem vetor vai para redesenho; logo diferente da do cliente → avisar o Comercial; a técnica da proposta só muda com Compras; arquivo "parcialmente fechado" passa por Compras; toda O.S. leva logo em tamanho real, mockup, quantidade e observações; faltou medida ou área de gravação e o produto já está em SP → o arte-finalista pede à Triagem que meça, sem esperar o fornecedor (C1-A-19). **Proteção do projeto do cliente [A CONSTRUIR]:** todo arquivo fechado leva no rodapé que o projeto não pode ser divulgado e "expressamente proibido colocar a logomarca do fornecedor/fabricante no nosso material"; a O.S. de fabricação segue com um termo (design da Promo, divulgação proibida e multada, sem etiqueta do fabricante, prazo do evento, tamanhos, matéria-prima e qualidade) (C1-B-15, C2-22). Regras técnicas: laser normal até 3 cm e rotativo acima; silk cobrado por cor; DTF com margem de 1 cm; 360º com o gabarito do fornecedor; sublimação espelhada; UV e DTF em CMYK; impresso gráfico (tag, cartão, caixa): fontes em curvas, CMYK, imagens com 300 dpi ou mais, sem preto carregado acima de 320% (texto em K 100), máscara de verniz à parte, PDF/X-1a (C1-C-20). Boné: tecido, aba, costura, tela, entretela, fecho e apliques. | Champions → `pedido.item.criado` → Design → `os.fechada` → Supply e/ou Fast; status → Champions | Robô 1810 → SPA 1118 Fechamento O.S. (funil 54: Solicitações → Programado/Urgente/Diário → Realizando → Correção → Aprovação Compras → Aprovado → Finalizado); robô 1458 manda o arquivo à Ordem de Compra | **[PARCIAL]** O.S. digitada à mão, sem nº do pedido. Ao ficar "Pronta", vira ordem no Fast **[CONSTRUÍDO]**, mas o pacote não leva arte, cores, Pantone nem pedido (`integration_os_payload`); a arte já fica guardada junto da O.S. no Design (coluna `art_asset_id`) e falta só mandá-la (V2-OP-12). **[DEFEITO]** a prioridade enviada ao Fast é sempre "alta", seja qual for a fila (`Promo_Design_V2/supabase/functions/integration-dispatcher/adapters/fast_gravacoes.ts:61`). **[DEFEITO]** o envio ao Supply foi **desligado de propósito em 03/12** (`Promo_Design_V2/supabase/migrations/20261203160000_os_integracao_so_fast_gravacoes.sql:14-50`), seguindo a pendência PND-10 do repositório ("O.S. só para o Fast"), contra o plano §5.3 do dono; enquanto não mudar, a O.S. de fabricado personalizado e de gravação terceirizada não chega a quem produz (V2-OP-02, V2-OP-03; ver DD-11). Quantidades da O.S. **[PARCIAL]**: a O.S. tem os campos "Quantidade (peças)", "Qtd. Compra" e "Qtd. Liberada para Personalização" (`Promo_Design_V2/supabase/migrations/20260317181517_9712c083-b95c-4691-918d-642b758df950.sql:25,31-32`; tela `src/features/service-orders/pages/ServiceOrder.tsx:760,772`), mas os dois últimos são digitados à mão (padrão "igual à quantidade"), sem o +2% do fabricado e sem ligação com a triagem do Estoki; e só a quantidade sai no envio (`20261125120000_integration_multi_destino.sql:215`). Ficha técnica de gravação — ver `anexos/FICHA-TECNICA-DESIGN-FAST.md`: a O.S. **herda a FTPT** do produto × técnica (guardada no Gifts, editada pelos líderes técnicos do Fast) e só acrescenta o que é do pedido (arte, Pantone e fórmula da cor, local, quantidades, quem aprova a primeira peça, peculiaridades); o Fast aceita ou devolve (`os.aceita` / `os.devolvida`) — **[PARCIAL]** (técnica e detalhe da gravação são texto livre; FTPT, fórmula, demãos, tela, cura e parâmetros de máquina **[A CONSTRUIR]**). Primeira peça na O.S. **[PARCIAL]**: existe a caixa "aprovar primeira peça" (sim/não, desmarcada por padrão — `Promo_Design_V2/supabase/migrations/20260317181517_9712c083-b95c-4691-918d-642b758df950.sql:30`; tela `src/features/service-orders/pages/ServiceOrder.tsx:795`); pela DD-39 a primeira peça é de toda O.S., então a caixa precisa passar a dizer "o cliente também aprova" e vir marcada do pedido. A operação de fechamento continua no Bitrix + app `fechamento-artes` da VPS (373 fechamentos no painel legado; regras a absorver pelo plano-D30). |
| **P21 Solicitação de compra e cotação** | **Analista / Coordenador de Compras** · Compras · RV | **Promo Supply V2** | Solicitação nasce do item — **uma só solicitação por item** (hoje Champions e Design mandam o mesmo item duas vezes; liso compra na hora, e a gravação externa é uma solicitação "filha" que espera a O.S.; fabricado espera a O.S. fechada — plano SU-01/CH-09; C5-E1-15). **O Supply mostra ao Compras a quantidade vendida e a quantidade a comprar: +2% na maioria dos casos (perdas de gravação etc.) e +3% em vidros e porcelanas** (regra do dono, 06/12/2026), arredondado para cima, com no mínimo 1 peça a mais quando há gravação (plano GI-06; C5-E1-15). Alçada (baixo valor aprova sozinho; acima → workflow); cotação com o fornecedor principal por API e **3 a 5 fornecedores secundários escolhidos à mão pelo coordenador** (não todos, para preservar o relacionamento); o menor preço sobe ao topo (desenho de Compras de nov/2025; V5-23). **Cotação de pronta-entrega liso (desenho do Bitrix, fim de 2025; C8, v1.5; C8-4-02):** cada fornecedor consultado ganha um cartão de cotação; o coordenador escolhe a quem pedir orçamento e lança os valores recebidos; o ranking junta a cotação por API e a manual; o **gestor** escolhe o vencedor por preço e prazo ("FORNECEDOR - SELECIONADO") e o Supply grava o critério. **Quem escolhe é o Coordenador de Compras** (decidido pelo dono em 08/12/2026, DD-128) (servidor `Promo Supply\Compras\Resíduos a Processar 2025\processo_cotacao_pronta_entrega Diagrama (1).png`). Cotação sem canal não sai; a escolha do vencedor grava o critério (mais barato, mais rápido, frete ou outro, com justificativa); desconto negociado pelo vendedor fica registrado com valor e motivo (plano SU-09/10/13; C5-E1-08). Na reunião de planejamento o vendedor participa da escolha do fornecedor (C5-ME-18). Hoje há três medidas de fornecedor, cada uma num sistema (pontualidade de reposição no Gifts, prazo cumprido no Supply, qualidade na triagem do Estoki); proposta: o Supply junta as três numa nota ao lado do preço — peso de cada uma e se nota baixa exige aprovação do Coordenador de Compras: decisão pendente — ver Parte 10.2 (C5-CT-10). Preço de catálogo nem sempre é firme (Só Marcas: só vale depois do orçamento formal com o vendedor dela) — Compras confirma o valor antes da formalização (C3-C10). **Cadastro do fornecedor (dono: Singu):** tipo (importadora, gravadora, fabricante, distribuidor), prioridade (principal ou secundário), canal de pedido (API, site, e-mail, WhatsApp) e frete CIF ou FOB **sempre com destino num endereço da Promo** — não há entrega direta ao cliente (plano SU-15; C3-F18). O Supply guarda as condições de cada fornecedor (mínimo, horário de corte, prazo) e as usa na cotação e na data prevista; exemplos de 2024–26: SPOT sem pedido mínimo, liso pedido até 16h sai no dia útil seguinte na Grande SP; Asia Import a partir de R$ 1.500, corte às 15h (C1-A-01, C2-23, C3-C02; lista completa na Parte 4.6). Lista de fornecedores do produto vem do **Gifts**; contatos do fornecedor vêm do **Singu**; envio da cotação pelo **Zapp**. Prazo de cotação: **8 h úteis** (RN-16). **Produto indisponível:** procurar nos secundários; se não houver, o vendedor decide com o cliente trocar o produto, senão encerra (BPMN de Compras, V6 A-17). Na XBZ, que em algumas épocas leva até 5 dias úteis para liberar: o comprador cobra a vendedora da XBZ e depois os gestores; sem previsão dentro do prazo, compra em outra importadora e cancela na XBZ (C1-A-02). Sem cotação viável (falta, prazo ou preço fora do orçado), Compras chama na hora o vendedor e o gestor para replanejar: similar, novo prazo ou renegociar com o cliente (C5-ME-18). **Fornecedor novo:** é homologado pelo **coordenador de compras ou pelo diretor comercial** (um dos dois aprova; DD-43). O checklist (Receita, Escavador, consulta financeira, Street View, avaliações do Google, Reclame Aqui, visita presencial) termina em "Validado" ou "Risco de Fraude"; **fornecedor não homologado não recebe cotação nem ordem, e o Finance não paga** (plano SU-14; C5-E1-07). Provisório: pode ser usado uma vez, até R$ 5.000, com aval do diretor e pagamento na entrega, e tem 15 dias para ser homologado (RN-22, plano-D37); passou dos 15 dias, fica bloqueado para novas ordens e nunca recebe antecipado (plano SU-38). Para gravação externa, cota gravadoras (matriz: Artstilo, Polo, Makestamp, JP, LK…). | Champions/Design → Supply; Supply → Zapp (fornecedor) | SPA 2212 Solicitação Revenda (funil 1580 PE Liso automatizado; 1590/1592 Fabricado e 1594 Gravação só desenho) | **[PARCIAL]** recepção de solicitações **[CONSTRUÍDO]** (`receive-os-sync`, com assinatura por origem; exercitada: 284 itens do Champions presos sem valor — ver P18; cotação exercitada até 06/08). Alçada **[PARCIAL]**: desde 06/12 há **uma regra provisória** — qualquer valor precisa da aprovação da conta "TI 02" em 24 h — que abriu 294 aprovações pendentes, quase todas dos itens sem valor; falta a alçada real (valores, aprovadores de Compras e Financeiro, escalonamento) (`Promo_Supply_V2/supabase/migrations/20261205140000_backfill_alcada_aprovacao.sql`; V2-OP-04). Cotação com 3–5 secundários, SLA de 8 h, troca de produto, homologação (com a trava de cotação, ordem e pagamento) e homologação provisória **[A CONSTRUIR]**. Quantidade vendida × a comprar (+2% / +3%) **[A CONSTRUIR]**: a solicitação tem um único campo de quantidade (`Promo_Supply_V2/supabase/functions/receive-os-sync/mapping.ts`) e não há cálculo de acréscimo no Supply. |
| **P22 Ordem de compra ao fornecedor** | Comprador | **Supply** | Ordem de compra com a **quantidade a comprar** (vendida +2%, ou +3% em vidros e porcelanas; regra do dono, 06/12/2026; **de onde vem "vidro ou porcelana" (C9-B-15):** o Gifts guarda em cada produto o **grupo de material** — madeira, metais, tecidos, plástico flexível, plástico rígido, vidro, porcelana, a mesma lista do campo "Grupo – Material – Composição" do catálogo do Bitrix — e o manda no item do pedido; o Supply lê o grupo para a sobra de +3% e o Loggi para barrar transportadora que não leva vidro ou porcelana e pedir embalagem de frágil; produto sem grupo de material fica "a conferir" pelo Comprador antes da ordem; o catálogo do Bitrix misturava revenda com insumos e matéria-prima, e no ecossistema o Gifts guarda só produto de venda (insumos no Finance, RN-32); **[A CONSTRUIR]**; se o Gifts já manda o material no item: NÃO VERIFICADO (C9, v1.6)), **também quando a gravação é externa** (DD-44). *Divergência histórica:* o manual da gravadora LTP pede 15–20% a mais em algumas técnicas (sublimação, hot stamping, transfer, decalque); o pedido foi recusado pelo dono em 06/12/2026 (C3-F01). **Canal de pedido por fornecedor:** XBZ e SPOT aceitam pedido e cancelamento pela API ou pelo portal; Asia Import e Só Marcas não recebem pedido pela API (a API delas é só catálogo) — o Comprador faz o pedido no portal ou com o vendedor do fornecedor e registra o número no Supply; o acesso automático aos portais usa a sessão de quem já está logado, nunca login-robô (a SPOT bloqueia a conta por acesso de lugares diferentes) (C3-C08); demais pedidos por e-mail/WhatsApp (Zapp). **Trava do pedido automático:** a confirmação no fornecedor só sai depois que o Comprador confere item, quantidade, preço e endereço; se der erro, o sistema não reenvia sozinho — o Comprador confere no portal se o pedido já foi criado (risco de pedido em dobro) (C5-M-01, C5-ME-19; plano SU-17). Toda ordem a fabricante ou gravadora leva as condições padrão: proibido pôr a marca do fornecedor, proibido divulgar o projeto ou a marca do cliente, especificação, quantidade, prazo e o que acontece em defeito ou atraso (contrato anexo para fabricado sob encomenda) (C2-22). **Confirmação do fornecedor:** o prazo de produção conta do **aceite do fornecedor** (confirma pedido, quantidade, valor e dados de pagamento); compra paga antes → o acompanhamento começa quando o Finance confirma o pagamento; faturada ou no cartão → começa no aceite (plano SU-18/SU-28; C5-E1-06). Cancelamento na importadora só vale depois que ela confirma; depois que ela começou a separar (XBZ) ou expediu, vira recusa no recebimento ou devolução, com custo (plano SU-21; C3-C05, C5-E1-10). **Custo maior que o previsto:** o Comprador não lança custo acima do cotado pelo vendedor; abre uma "solicitação de alteração de valor" (antes, depois, motivo); o Financeiro aprova ou recusa e fica registrado quem aprovou; enquanto pendente, o pagamento não sai (V5-12). A partir da compra o cliente não pode mais cancelar (RN-11). | Supply → `compra.emitida` → Champions, Finance (previsão), Loggi (previsão de coleta) | SPA 2216 Ordem Compra (robô 3062 → n8n API XBZ/SPOT). *Divergência histórica:* desenhos de fev–mar/2026 disparavam o pedido à XBZ e à Stricker a partir do negócio ganho ou da "Arte Aprovada" no Bitrix; no alvo o gatilho é a ordem de compra do Supply e o status do fornecedor volta ao Supply (C5-CT-09) | **[PARCIAL]** espelho dos pedidos da XBZ **[CONSTRUÍDO]** (exercitado: 217 pedidos de 05/10 a 04/12, copiados do portal da XBZ — o comprador compra lá e o Supply espelha). A cópia parou em 04/12 às 12:57 e o agendamento continua marcando "sucesso", sem alarme (causa NÃO VERIFICADA; V2-OP-14). Eventos de saída do Supply **[A CONSTRUIR]** (nenhum exercitado; `integration_outbox` vazio). Solicitação de alteração de valor **[A CONSTRUIR]** (existe no Painel Compras legado). Aprovação humana antes do pedido automático, aceite do fornecedor, condições padrão na ordem e quantidade +2%/+3% também com gravação externa **[A CONSTRUIR]**. |
| **P23 Pagamento ao fornecedor (sinal)** | Comprador solicita (só Compras e Logística pedem pagamento); **Analista financeiro (Clarkson Gabriel; no Bitrix o cargo cadastrado é "Assistente Administrativo")** autoriza até R$ 5.000; acima de R$ 5.000, só a **Coordenadora financeira (Danila)** (DD-43); **Contas a Pagar** executa · Financeiro · RV | **Supply** → **Finance** | **Supply pede, Finance paga (DD-43; plano-D1). Compras nunca paga sozinho.** *Divergência histórica (C8, v1.5; C8-3-01):* no BPMN de Compras de 2023 (HEFLO) o próprio Comprador efetivava o pagamento, enviava o comprovante e, no fabricado, pagava a parcela inicial e a segunda; em 2025 Compras já "acionava a Gestão para pagamento". Vale a DD-43: Compras só pede; quem paga é o Finance. O Supply manda **um único pedido de pagamento por compra**, com todas as parcelas e o momento de pagar cada uma (entrada; saldo depois da triagem aprovada; liso sem triagem: recebimento conferido; gravação externa: liberada a coleta). Cada pedido traz quem pediu, valor, vencimento, favorecido, "referente a", nº do pedido no fornecedor, tipo (produto, gravação, recompra total, recompra parcial, complemento), prioridade (Urgente ou Diário), empresa pagadora, **banco pagador (obrigatório)** e centro de custo copiados da compra. O Finance paga a entrada e deixa as outras parcelas "aguardando"; o Supply nunca pede a mesma parcela de novo, só libera uma parcela à mão, com motivo (plano FI-09/10/11/18, SU-23; C5-E1-04, C4-F05, C5-ME-05). **Quando pagar:** **fabricado 50/50** — sinal de **até 50%**; o **saldo só depois da triagem aprovada no Estoki** (P29) (RN-21; o 2º 50% do fabricado é pago **depois da triagem aprovada no Estoki** — DD-48, **decidida pelo dono em 06/12/2026**; o "fim da fabricação" e o "antes da coleta" são divergência histórica); **importadoras seguem a condição delas** (XBZ e SPOT: integral, antes; na XBZ a separação só começa depois do pagamento, por isso o pagamento da XBZ entra como Urgente — C3-C05); fornecedor provisório (RN-22) só na entrega, nunca antecipado. A RD Bonés, paga por fatura mensal e não por pedido, é a **DD-49, pendente** (recomendação: manter como exceção, com o fornecedor marcado "faturamento mensal" e a fatura conferida contra pedidos e triagem) (C1-A-03, C3-F15). Fornecedor que só aceita pagamento da mesma empresa que comprou (SPOT: PIX ou cartão por link, da conta da empresa compradora): o Supply registra a empresa compradora e o Finance paga por ela (C3-C03). **RN-34:** com ocorrência aberta com o fornecedor (OCF), o saldo fica retido. **Sem teto de valor** por pedido, fornecedor ou dia (DD-43; o teto de R$ 3.000 do plano FI-07 está revogado). **Quem autoriza (DD-43):** até R$ 5.000, o analista financeiro (Clarkson); acima de R$ 5.000, só a coordenadora financeira (Danila); sem autoaprovação; a faixa vale sobre o total da ordem de compra e sobre a soma do dia para o mesmo fornecedor (dividir o pagamento não escapa); recusa exige motivo e avisa quem pediu; sem aprovação o sistema não deixa marcar "pago" (plano FI-07/FI-08, sem o teto; C5-E1-02, C5-PL-09). **Chave PIX (DD-43):** só se paga na chave **cadastrada e validada** do fornecedor, com **titular = CNPJ do fornecedor**; troca de chave → **24 h de espera + videochamada gravada** com o fornecedor (Google Meet ou vídeo do WhatsApp); sem a gravação guardada a chave não é liberada; a gravação fica **para sempre na ficha do fornecedor no Singu**, ligada ao pagamento no Finance; a mesma checagem vale para o favorecido e o CNPJ do boleto (C5-E1-01, C5-PL-09; plano FI-06). Fornecedor não homologado não recebe (P21). O Finance paga, **anexa o comprovante e avisa "pago"** ao Supply e ao Champions, uma vez; **o Compras (Supply) envia o comprovante ao fornecedor pelo Zapp, uma vez só**, no canal do cadastro — é o Compras que mantém o contato com o fornecedor (correção do dono, 06/12/2026). Pagamento manual só fecha com comprovante; falha fica "não realizado" com motivo; trava contra PIX ou boleto em dobro (plano FI-12/13/29). **Crédito com fornecedor:** devolução aceita vira saldo a favor da Promo, abatido na próxima ordem daquele fornecedor (plano FI-63; no Bitrix, SPA 1752; C5-PL-13). **Aviso semanal (DD-42):** toda segunda às 07h o Finance gera e o Zapp entrega a lista de contas a pagar da semana. **Controle contra fraude:** Compras só pede e acompanha; o Financeiro trabalha numa visão própria que Compras não vê; fornecedor, valor e cliente vêm copiados e não podem ser alterados no caminho (desenho HEFLO §8.3, SPAs 1436 e 1424; V6 A-15). | Supply → `pagamento.solicitado` → Finance → `pagamento.efetuado` (com comprovante) → Supply e Champions; Supply → Zapp (comprovante ao fornecedor) | Robô 3066 → SPA 1136 Contas a Pagar (alçada > R$ 3.000, validação PIX que aprova tudo, pagamento PIX via n8n em URL de teste); robô 1280 devolve; robô 3096 envia comprovante. **Boleto sem alçada.** | **[PARCIAL]** alçada do Finance **[CONSTRUÍDO]** (exercitada: 10 pedidos de aprovação, todos em contas lançadas no próprio Finance): acima de R$ 5.000, 1 aprovação de pessoa diferente de quem lançou (V2-OP-07). Pedido de pagamento Supply → Finance **[A CONSTRUIR]** (FI-10..14). **[DEFEITO]** o Supply cria pagamento próprio quando o pedido vira "entregue", contra o plano-D1 (`Promo_Supply_V2/supabase/migrations/20261113122251_fix_gatilhos_solicitacao_pagamento_orcamento.sql:228,260`, gatilho `trg_auto_create_pagamento_on_delivery`); o Finance tem `pedidos_compra` próprio (fere "só o Supply compra"). Retenção por OCF e saldo após triagem **[A CONSTRUIR]**. Trava da chave PIX **[A CONSTRUIR]**: o PIX do Finance aceita a chave digitada na requisição, sem comparar com o cadastro do fornecedor, sem conferir titular/CNPJ, sem as 24 h e sem alçada — só tem trava de duplicidade (`Promo_Finance_V2/supabase/functions/asaas-proxy/index.ts:732-800`, ação `transferir_pix`); o Singu não tem cadastro de chave PIX nem histórico de troca (busca em migrations e functions sem resultado). Alçada por pessoa da DD-43 (Clarkson até R$ 5.000, Danila acima) e soma do dia **[A CONSTRUIR]**: hoje é "acima de R$ 5.000, pessoa diferente de quem lançou". A Matriz de Alçada do Supply (`approval_rules`, `Promo_Supply_V2/supabase/migrations/20261128200000_alcada_auto_aprovacao_configuravel.sql`) é de **solicitação de compra**, não de pagamento **[PARCIAL]**. Pedido único com parcelas e gatilhos, aviso de segunda 07h e crédito com fornecedor **[A CONSTRUIR]**. |
| **P24 Acompanhar produção no fornecedor** | Coordenador de Compras (acompanhamento); **primeira peça:** o fornecedor faz; aprovam o vendedor e o coordenador de design (+ o cliente, quando marcado) | **Supply** (+ **Fast** para o registro da primeira peça; **Zapp** para os avisos; **Champions/Zapp** para o cliente aprovar, quando marcado) | Prazo normal / risco de atraso / atrasado (o prazo conta do aceite do fornecedor, P22); avisos ao vendedor. O Supply traduz o status do fornecedor para o kanban: **SPOT** (API: aguardando arte → maquete para aprovar → em produção / aguardando estoque → processado → faturado → expedido com rastreio, ou cancelado; pedido com gravação segura o estoque por até 15 dias esperando a arte) (C3-C04); **XBZ** (aguardando pagamento, em separação, pronto para retirada, aguardando transportadora, finalizado, cancelado) (C3-C05). Prazos e horários de corte do fornecedor entram na data prevista (SPOT: gravação dela conta da aprovação da arte; 48 h só se pedida na compra e até 15h; demais de 3 a 10 dias por técnica) (C2-23, C3-C02). **Antes de produzir:** ordem de gravação ou de fabricado só sai com o **arquivo final da O.S.** anexado; no fabricado, a série só começa depois de aprovadas a **amostra de tecido**, a **prova de gravação** e a **primeira peça**; cada tipo de fabricado tem sua ficha técnica (boné primeiro) (plano SU-22/24/25; C5-E1-09). Quando o próprio fornecedor grava (SPOT), a entrega pode vir até 3% menor, a cor Pantone não é garantida e a prova física é cobrada (produto + gravação); o Compras avisa o vendedor antes de prometer cor exata ou primeira peça sem custo — a quantidade a comprar segue a DD-44 (C3-C09). **Primeira peça em toda O.S. (regra do dono, 06/12/2026 — DD-39):** o fornecedor faz a primeira peça e manda a foto; o Compras a sobe no Supply, que a leva ao **registro no Fast** (foto, quem aprovou, quando); o **Zapp** avisa o vendedor e o coordenador de design, que aprovam; quando o pedido marca o cliente (RN-12; demais casos na DD-40), o vendedor pede a aprovação ao cliente pelo **Champions/Zapp, sempre com foto** — sem foto, o cartão volta (prática de jan/2026, V5-03). **O lote só começa depois de todas as aprovações.** **Reprovada:** volta ao fornecedor para ajuste, ele faz nova peça e o motivo fica registrado. Status no Champions: "Primeira peça em aprovação" → "aprovada" ou "reprovada — nova peça". Saldo ao fornecedor: **só depois da triagem aprovada** (RN-21; ver P23), retido enquanto houver OCF aberta (RN-34). O 2º 50% do fabricado é pago **depois da triagem aprovada no Estoki** (DD-48, **decidida pelo dono em 06/12/2026**). *Divergência histórica:* outros desenhos do dono põem o saldo **antes da coleta** (Bitrix 2.0, funis 1608/1610: "Solicitação Pag Restante" antes de "Liberado Coleta") ou **quando a produção termina** (BPMN de Compras no HEFLO; processos de Compras 2024/2025; V6 A-17) (V2-OP-08). Gravação externa: O.S. enviada à gravadora e confirmada. Fornecedor mandando direto à gravadora externa (XBZ "Empresa de Gravação", SPOT "No shipping") pula a triagem e a Promo perde o direito de reclamar do produto ao fornecedor: **proibido por padrão**; exceção só com aval do Coordenador de Compras e conferência com fotos da gravadora antes de gravar (DD-62: o manual segue essa recomendação até o dono decidir; trecho alinhado na C8, v1.5) (C3-C12). Fabricado: o fabricante produz a quantidade da O.S., que já sai com +2% (regra do dono, 06/12/2026). | Supply → `compra.producao`, `compra.primeira_peca_pronta` → Fast (registro), Champions, Design; Fast → `primeira_peca.aprovada` / `primeira_peca.reprovada` → Supply, Champions, Design (o vendedor pede a aprovação do cliente quando marcado) | SPA 2226 Acompanhamento Pedidos (1606 PE Liso automatizado; 1608/1610 Fabricado e 1612/1614 Gravação só desenho) | **[PARCIAL]** situação de produção **[CONSTRUÍDO]** só com `pendente → primeira_peca → em_producao → personalizando → concluido` (enum `status_producao_enum`). Primeira peça **[PARCIAL]**: o Supply já tem a situação "primeira peça" e a tela "AGUARDANDO APROVAÇÃO 1ª PEÇA" (`Promo_Supply_V2/supabase/migrations/20260517123005_23dd31d1-6cda-4234-9f92-7307db517b26.sql:16`; `src/pages/pedidos/PedidoDetailsDialog.tsx:431,476`), mas sem foto, sem quem aprovou, sem ligação com o registro do Fast e sem a aprovação do cliente. O.S. enviada/confirmada, liberação, % de perda, tradução de status SPOT/XBZ, arquivo final obrigatório e amostra de tecido / prova de gravação **[A CONSTRUIR]** (o campo de status do pedido SPOT é texto livre; C3-C04). A aprovação da primeira peça hoje passa por um fluxo n8n ativo que manda a foto a um grupo do Bitrix ("Aprovação Peça Piloto Grupo Bitrix"; V6 C-05). |
| **P25 Liberar para coleta** | Comprador | **Supply** → **Loggi** | Fornecedor libera a coleta → levantar NF do remetente, valor, volumes e peso → tipo de coleta (interna SP / externa) → pedir a cotação (pipeline "Logística Externa – Compras"; V6 A-19). Coleta externa é só de produto sem gravação, e o destino é sempre a Promo Brindes (Painel Compras; C5-ME-05). Comparar o frete do fornecedor com a coleta: na SPOT, acima de R$ 500 (Grande SP) ou R$ 1.000 (outras regiões) o frete é grátis (C3-C03); produto da Asia Import faturado pela matriz em SC não é coleta urbana — o Loggi cota transportadora e o prazo soma esse trajeto (C3-C11). **Asia Import — onde está o estoque (C9-A-06):** a matriz fica em Joinville (SC) e a filial em São Paulo; cada produto informa por qual das duas é faturado (30/11/2025: 228 por SP e 165 por SC; 393 produtos e 1.077 SKUs). A Asia informa, por cor, o estoque em SP separado do outro estoque, e isso não segue a unidade que fatura: muitos itens faturados por SP não têm estoque em SP. A coleta urbana em SP só vale quando o estoque em SP cobre a quantidade comprada; senão o Loggi cota transportadora (ou o Comprador pergunta à Asia o prazo de transferência) e o prazo ao cliente soma esse trajeto. Se os dois números são depósitos separados: NÃO VERIFICADO com a Asia. O Gifts guarda os dois estoques e converte as etiquetas de promoção da Asia para o selo de promoção dele (C9, v1.6). **Retirada na XBZ (Cambuci) por Lalamove, motoboy ou transportadora:** desde 23/11/2026 o motorista precisa estar cadastrado como portador no portal da XBZ antes da chegada (nome, RG, CPF e placa), um portador por vez; o Loggi/Lalamove devolve os dados do motorista e o Supply faz o cadastro na XBZ; sem isso a coleta volta vazia; esses dados pessoais não ficam guardados fora da XBZ (C3-C06). | Supply → `compra.coleta_autorizada` → Loggi | Robô 2454: interno → Lalamove 1690; SPOT entregando → Acompanhamento 1230; outros → Cotações 1218 | **[A CONSTRUIR]** (SU-29); cadastro do portador na XBZ também **[A CONSTRUIR]**. |

---

## FASE 4 — LOGÍSTICA DE ENTRADA (fornecedor → Promo SP)

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P26 Escolher o modal e cotar** | **Compras-Logística / Coordenador de Logística** · RV | **Loggi Flow V2** | O Loggi decide e cota; o Lalamove executa a corrida (plano-D2): corrida urbana em SP (fornecedor → gravadora → Promo) → **Lalamove V2**; transportadora → cotação multi-transportadora (Rodonaves, Melhor Envio por API; Jamef, Braspress, FedEx e Total Express a integrar direto, Melhor Envio só como reserva — plano-D14; *divergência histórica:* até abr/2026 o Melhor Envio era canal real, com 960 envios desde 2021 — o histórico e o saldo da carteira ficam no Loggi, C3-D10); motorista terceirizado validado (menos de 70 corridas exige aprovação da Gestão; dado para a DEC-11: nenhum motorista chegou a 100 corridas com a Promo e 54% das corridas foram a primeira do motorista com ela, então o mínimo só funciona contado nas corridas do motorista **na plataforma Lalamove** — C9-B-14 (C9, v1.6)). **Validação antes da 1ª contratação (plano LO-17, LA-05):** transportadora — CNPJ na Receita, Escavador, consulta financeira (contrato único do Finance), Street View, avaliações do Google, Reclame Aqui e visita de motoboy → "Validada" ou "Risco de fraude"; motorista terceirizado, uma vez — documentos, videochamada, restrições jurídicas e financeiras, placa → aprovado ou reprovado; o Loggi não deixa contratar quem não está validado (C5-E2-02). Antes de escolher, o Loggi confere o que a transportadora aceita (peso e medidas por volume, valor por nota, regiões, itens proibidos — ex.: a Total Express não leva porcelana, louça, cristal nem líquido) (C3-D03) e a validade de cada cotação (Lalamove 5 min; Braspress até 23h59 do dia; Rodonaves pela data da própria cotação); cotação vencida é refeita (C3-D12). A escolha mostra os 3 melhores por valor e por prazo e grava o critério (plano LO-09; C5-E2-15). Regras do Lalamove (V5-46): cancelar só até 5 min (a conferir: nos documentos de API da Lalamove, 5 min é a **validade da cotação**, e o cancelamento tem janela e taxa próprias — C3-D07); trocar motorista só **15 min depois da designação** e com motivo padrão (atrasado/parado, pediu para cancelar, não responde, falta de educação); cotação vencida volta o cartão à preparação. Cada corrida tem 1 coleta e até 15 entregas; recusada por 2 motoristas seguidos = "rejeitada", ninguém aceitou = "expirada" — canceladas, rejeitadas e expiradas vão a um quadro "Pedidos declinados" com o motivo; toda corrida é criada com comprovante de entrega por foto, e os dados do motorista ficam guardados depois de encerrada (C3-D05). Regra Lalamove × transportadora e limite de corrida sem aprovação: pendentes (DD-12 e DD-13; sugestão: Grande SP até R$ 150). | Supply → Loggi → `frete.entrada.selecionado`; Loggi → `corrida.solicitar` → Lalamove | SPA 1218 Cotações Log; 1690 Lalamove (funis 730 automático, 876 agendamento, 1406 manual) | **[PARCIAL]** cotação avulsa **[CONSTRUÍDO]**, sem vínculo com pedido; Rodonaves com cotação quebrada (NÃO VERIFICADO: não houve chamada externa). Lalamove V2 **[CONSTRUÍDO]** (exercitado: 50 pedidos de 29/07 a 27/08/2026). Ligação Loggi → Lalamove **[A CONSTRUIR]**; o Loggi tem integração Lalamove própria (`lalamove-api`, `lalamove-tracking`, `lalamove-webhook`) que duplica o Lalamove V2. A operação real é feita **direto no portal/app da Lalamove**, pela conta corporativa: de 23/09/2025 a 06/03/2026, no máximo ~11% das 2.471 corridas passaram pela SPA 1690 do Bitrix e seus fluxos n8n (C9-B-13). Uso real de set/2024 a mar/2026: 7.740 corridas, ~400 por mês, R$ 536 mil nas concluídas (C9-B-12; dossiê do Lalamove §7) (C9, v1.6). Validação de transportadora e motorista antes da 1ª contratação, restrições por transportadora, validade de cotação e ranking com critério **[A CONSTRUIR]**. |
| **P27 Coleta e transporte até SP** | Logística acompanha | **Loggi** / **Lalamove** | Solicitada → em trânsito (posição do motorista) → chegou à expedição; comprovante de coleta; ocorrências (avaria, falta). Toda corrida termina com a confirmação do destinatário: quantidade de volumes e nome de quem recebeu (pipeline "Logística Interna – Lalamove"; V6 A-18). **Na corrida Lalamove:** o Lalamove V2 manda ao remetente o nome e a foto do motorista e a lista de volumes; quem entrega o material registra seu nome e a foto da CNH do motorista; se o motorista não sai para a coleta no tempo esperado, alerta para trocar (C3-F14); o responsável pela coleta é avisado pelo Zapp quando o motorista está chegando (decisão do dono de 21/11; C6-D-18). **Coleta por transportadora:** o comprador confirma com o fornecedor que a coleta aconteceu antes de marcar "em transporte" (C3-F14). **Cadeia de custódia (rotina de Logística 2024):** contagem de volumes na saída e na chegada; carga por ônibus ou com redespacho tem um responsável nomeado na origem e outro no destino; mercadoria violada vira ocorrência na hora (C2-11). **Entrada por avião com "retira":** a carga fica no terminal de cargas; a Logística agenda a retirada levando a minuta, e o frete "a pagar" entra no P41 (C3-D15). Recarga de créditos do Lalamove e do Melhor Envio e pagamento a motorista de aplicativo (inclusive bônus) são pedidos de pagamento da Logística ao Finance, com alçada e comprovante (C2-14). | → `coleta.realizada` → **Estoki** (cria recebimento esperado) e Champions (status) | SPA 1222 Coletas (robô 1018 "Material Recebido" cria Expedição Entradas 1502); Lalamove «Pedido Coletado» `DT1690_730:UC_ZD81JM → DT1502_474:UC_91T2ZK` (C9, v1.6) | **[PARCIAL]** estados de coleta **[CONSTRUÍDO, SEM TESTE]** no Loggi (`aguardando_liberacao → solicitada → em_transito → chegou_expedicao → conferencia_ok/divergencia → finalizada`). Aviso Loggi → Estoki e → Champions **[A CONSTRUIR]** (nenhuma referência um ao outro no código). Aviso de motorista chegando, foto da CNH e contagem de volumes na saída e na chegada **[A CONSTRUIR]** (aviso de proximidade: NÃO VERIFICADO no código). |

---

## FASE 5 — OPERAÇÃO EM SÃO PAULO

**Rastreabilidade e custódia (regras do dono, RN-33 e RN-35):** material não anda sem bipar; a unidade rastreável é o volume com etiqueta QR própria (`VOL-`); toda entrada e saída de setor, guarda em endereço, fracionamento e expedição é um bip de pessoa e estação identificadas; o setor seguinte recusa volume que não passou pelo anterior (exceção só por supervisor, com motivo). Todo volume tem um responsável (pessoa ou endereço), e toda transferência tem entrega + aceite + foto; sem aceite em 15 min → alerta; volume não encontrado abre ocorrência interna (OCI) contra o último responsável; baixa por perda: coordenador de logística até R$ 500, diretor acima (plano-D55). O Estoki é o dono do mapa físico; Fast e Loggi bipam pela API dele. Reetiquetar sempre, guardando o código do fornecedor (plano-D50). Tempos máximos por setor (proposta com recomendação, plano-D51): recebimento 4 h, triagem 8 h, laser 24 h, manuseio 8 h, expedição 24 h. HOJE: **[A CONSTRUIR]** bip por setor, aceite com foto e alertas de tempo; o Estoki tem etiquetas de lote **[CONSTRUÍDO]**.

**Mais regras da custódia** (RN-35, detalhadas nos planos de 26/11):
- **Dividir e juntar volumes:** para tirar parte de um volume, primeiro se fraciona no sistema; cada parte ganha etiqueta própria e a soma das partes é igual ao volume de origem. Perda é registrada como uma parte do volume, com foto. Etiqueta só é reimpressa com motivo; a etiqueta da transportadora vai ao lado do QR, nunca por cima.
- **Contagem cega:** todo dia cada setor bipa 10 volumes sorteados, sem ver o endereço; há contagem semanal por endereço e inventário geral todo mês. Diferença abre ocorrência interna (OCI).
- **OCI:** o último responsável tem **24 h** para achar o volume. Se não achar, é baixa por perda (alçada plano-D55): o custo vai para o pedido (Finance), a reposição é pedida (Champions) e o caso fica registrado no DP V3, como histórico, não como punição automática.
- **Coletor compartilhado:** cada pessoa entra com o crachá a cada sessão; o coletor trava após 5 min parado; a foto da passagem é tirada na hora, pela câmera do coletor, nunca da galeria. Volume reprovado na triagem ganha **etiqueta vermelha** e vai para o endereço de quarentena.
- **Portões de bip:** a gravação só começa com o volume bipado na máquina certa; o manuseio fecha as caixas finais como volumes novos, e a soma tem de bater com o pedido; o pedido só vai para a expedição com todos os volumes finais bipados; a coleta só fecha com todas as caixas bipadas na doca, com o peso real de cada uma; o volume só sai do mapa do estoque depois do bip na doca e da foto do carregamento.
- **Alertas:** volume parado além do tempo do setor aparece no Champions e chega ao responsável do setor pelo Zapp (DD-47). Meta: qualquer pessoa acha onde está um pedido em 10 segundos. Fotos guardadas por 5 anos (proposta plano-D54).

HOJE: o Estoki já tem o tipo de endereço "quarentena" (`Estoki_V2/src/lib/schemas/locationSchema.ts:12`). Fracionamento com soma conferida, contagem cega, OCI com prazo, crachá por sessão no coletor, etiqueta vermelha, portões de bip e alertas **[A CONSTRUIR]** (busca por "contagem cega" e "PIL-" no código do Estoki, `main` de 06/12/2026: nada).

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P28 Receber e conferir** | **Coordenador de Expedição (Entrada)**, Auxiliares de Expedição · SP | **Estoki V2** | Recebimento esperado já aberto pela coleta; importar XML da NF do fornecedor; **a Expedição de entrada confere o número de volumes, peso e avaria por volume (com foto), sem abrir** — quem abre e confere peças e qualidade é a Triagem (prática atual, V5-30); cada passagem é bipada (RN-33); divergência → ocorrência ao fornecedor (Supply negocia). **Recebeu menos ou mais que o comprado:** o Estoki marca recebimento parcial ou total, avisa o Supply e mostra "recebido parcial" na linha do tempo do pedido no Champions. **Volume avariado:** é recusado ou recebido com ressalva anotada na guia/comprovante da transportadora, com foto — sem isso nem a transportadora indeniza nem o fornecedor aceita a reclamação. **Prazo de reclamação do fornecedor:** cada fornecedor tem o seu (SPOT: por e-mail, com fotos da caixa e do produto, em até 7 dias úteis do recebimento; depois disso o pedido conta como aceito); o prazo fica no cadastro do fornecedor e a triagem (P29) precisa terminar antes dele. | Loggi → Estoki → `recebimento.conferido` / `recebimento.divergencia` → Supply, Champions | SPA 1502 Expedição Entradas (funil 474: Material em trânsito → Remessa recebida/Conferência → Conferida/Liberada → Enviado/Entregue Estoque-Triagem) — **sem robô de etapa** | **[PARCIAL]** importar NF cria lote `recebido` **[CONSTRUÍDO]**; conferência por volume/balança/scan **[CONSTRUÍDO]**. Avaria por volume, fornecedor e pedido de compra como campos ligados (hoje texto livre) e e-mail automático ao fornecedor **[A CONSTRUIR]**. Recebimento parcial/total com aviso ao Supply e ao Champions, ressalva de avaria e prazo de reclamação por fornecedor **[A CONSTRUIR]**. |
| **P29 Triagem / controle de qualidade** | **Coordenador de Estoque e Triagem**, Especialistas de Triagem · SP | **Estoki** | Abrir e comparar o físico com a **O.S.** (quantidade, tamanho, cor, qualidade), amostragem AQL, fotos obrigatórias, até 4 repescagens; prioridade: 1º eventos, 2º prazo curto, 3º restante (a ordem vem de Compras, V5-26). A triagem é feita **antes** da gravação porque a importadora não troca depois de personalizado; devolução só sem personalização e **na embalagem original** (não jogar o saco fora antes da triagem OK). **Reprovou (RN-34, V5-10):** abre ocorrência numerada com o fornecedor (OCF) com fotos, motivo padronizado e contagem por peça; o volume fica em quarentena (não grava, não separa, não expede); o pagamento do saldo fica retido; o fornecedor responde em 24 h úteis — sem resposta, coordenador de Compras; em 48 h, diretor (plano-D53). **Parte boa de um lote com defeito (C8, v1.5; C8-5-01):** no desenho de 2023 (BPMN do Tratamento), as peças aptas esperavam na seção de pendências até Compras fechar as tarefas do defeito, e só então iam à gravação. Hoje a triagem emite `triagem.ok` com a quantidade liberada (RB-101), e, com a OCF aberta, a parte boa **é liberada já quando a quantidade boa fecha o pedido ou o prazo aperta; nos demais casos o lote espera Compras fechar a OCF** (decidido pelo dono em 08/12/2026, DD-129). **O Coordenador de Compras decide** (com Estoque e Gravação/Manuseio) entre troca, devolução do lote inteiro (quando a importadora não tem mais peças) ou conserto interno — cobrado do fornecedor por abatimento quando o defeito é de fabricação e ele aceitou (plano-D60). Na XBZ o ressarcimento vira **crédito para compras futuras**. Meta: divergência até 2% ao mês. A OCF é comunicada ao fornecedor em até **4 h úteis** (modelo, fotos e conversa anexada) e leva o nº do ticket do fornecedor quando existir (XBZ: ticket automático por e-mail; a etiqueta do volume devolvido leva empresa, material, quantidade, nº do pedido e nº do ticket); o que o fornecedor devolve entra como **novo recebimento**. O crédito do fornecedor (ex.: XBZ) vira saldo a favor da Promo no Supply e no Finance, abatido na próxima compra daquele fornecedor. Toda OCF alimenta a nota do fornecedor (taxa de reprovação, tempo de resposta, reincidência por produto, cumprimento de prazo); **3 OCF do mesmo produto em 90 dias** marcam o produto no catálogo do Gifts como "fornecedor com reincidência" (planos RT-29, GI-33, SU-42). **Conserto interno** fica no **Estoki**, dentro da triagem (não na gravação): o especialista classifica a peça (consertável, troca pelo fornecedor ou perda); no máximo **2 rodadas**, com teste de funcionamento; a peça consertada **sempre volta à triagem**; o custo vai para o pedido e, se o defeito é de fabricação e o fornecedor aceitou, é cobrado dele por abatimento (plano-D60); peça sem conserto vira OCF. Material SPOT: a triagem termina antes do prazo de reclamação do fornecedor (P28). **Aprovou:** registra a **quantidade liberada para personalização**, que vai para a O.S. do Design (peça lisa; regra do dono, 06/12/2026), e libera a gravação e o saldo ao fornecedor (RN-21; DD-43): a triagem aprovada é o gatilho da parcela do saldo que o Supply já deixou pedida "aguardando" no Finance; o Finance paga pelas regras da DD-43 (ver P23) e só se não houver OCF aberta daquele fornecedor (RN-34). O 2º 50% do fabricado é pago **depois da triagem aprovada no Estoki** (DD-48, **decidida pelo dono em 06/12/2026**); o "fim da fabricação" dos documentos de Compras 2024/2025 e o "antes da coleta" são divergência histórica. | Estoki → `triagem.ok` → Fast, Champions, Finance (saldo); `triagem.reprovada` → Supply (OCF/reposição) | SPA 2178 Recebimento Estoque (funis 1516 Recebimento, 1568 Triagem, 1570 Conserto, 1566 Trocas, 1572 Devolução); BizProc 4762 CQ | **[PARCIAL]** formulário de triagem com AQL e fotos **[CONSTRUÍDO]**, mas aprovar a triagem não muda status nem cria armazenagem (a tabela `eventos_triagem` só tem gatilhos de pontuação e de data de atualização); triagem criada sem lote. OCF, quarentena, retenção do pagamento e crédito XBZ **[A CONSTRUIR]**; nota do fornecedor e marca de reincidência no Gifts **[A CONSTRUIR]**; triagem aprovada como gatilho do saldo no Finance **[A CONSTRUIR]** (o Finance não tem alçada nem trava de chave PIX: `Promo_Finance_V2/supabase/functions/asaas-proxy/index.ts:732-800`). Conserto **[PARCIAL]**: o setor de conserto grava quantidade recuperada e perdida, com trava de soma (`Estoki_V2/supabase/migrations/20261130130000_UI_setor_conserto.sql:1-40`; teste `src/features/quality/services/__tests__/consertoService.test.ts`); limite de 2 rodadas, teste de funcionamento e volta obrigatória à triagem **[A CONSTRUIR]**. Envio da quantidade liberada ao Design **[A CONSTRUIR]** (no Design o campo é digitado à mão; ver P20). |
| **P30 Armazenar e reservar** | Estoquista (só ele guarda/retira nos porta-pallets) · SP | **Estoki** | Etiqueta por volume (QR `VOL-AAMM-NNNNNN`, "volume 1/3…"), endereço (porta-pallet/seção/andar), foto do armazenado, **reserva para o pedido**. O material aprovado fica numa caixa identificada até a vez da gravação. Formato do endereço em SP (plano de 2025): Rua 1–2 · Módulo 1–30 · Andar A–D (ex.: R1-M12-C); a etiqueta do volume mostra o endereço. | Estoki → `estoque.armazenado` | SPA 2186 Armazenagem (sem robô); 2194 Inventário | **[PARCIAL]** etiquetas de lote **[CONSTRUÍDO]**; endereçamento manual. Reserva por pedido **[A CONSTRUIR]**: a migration `20240118_stock_reservations.sql` existe no repositório, mas a tabela não existe no banco (dossiê Estoki §3.5); a "reserva" hoje é só o status da posição. |
| **P31 Agendar a gravação** | Coordenador de Gravação · SP | **Fast Gravações V2** | Item triado entra na fila da técnica/estúdio/máquina (Programada / Urgente / Diária, na ordem definida por Compras) com a O.S. completa (arte, posição, cores, quantidade vendida e quantidade liberada pela triagem para personalização — regra do dono, 06/12/2026) vinda do Design. **Só entra se o material estiver liberado pela triagem.** Lote com defeito e OCF aberta: a parte boa entra na fila só quando fecha o pedido ou o prazo aperta (DD-129, decidido em 08/12/2026; C8-5-01). Estoki separa e entrega na gravação (já desembalado e contado), com bip e aceite (RN-33/RN-35). O Fast é o dono do cadastro de estúdios e máquinas, com **um código único por máquina** (antes de migrar, fazer a tabela de equivalência entre os códigos do plano de SP — Laser F01–F05, Silk C01–C05, Tampo 01–04… — e os dos SPAs de Gravação). **Reserva de estúdio (desenho do dono, out/2025; C10-V-02):** o Coordenador de Gravação reserva, de dentro da ordem, o estúdio/máquina, o dia e a faixa de horário (blocos de 30 min; a reserva pode juntar vários blocos) e indica o técnico ou os técnicos que executam; a reserva bloqueia o horário daquele estúdio na agenda, e cada estúdio tem a sua agenda para ver a ocupação. O cliente não recebe aviso da reserva (C10, v1.7). Folha de DTF com sobra: o Fast avisa Compras para juntar logos de outros pedidos na mesma folha. O prazo de gravação prometido ao cliente vem da tabela da técnica no Gifts e cresce com a quantidade (ex.: laser de 2 a 15 dias); as metas de fila (laser 24 h) são por lote, não prazo ao cliente. | Estoki → `triagem.ok` + Design `os.fechada` → Fast → `gravacao.agendada` | 20 SPAs de Gravação. Funil Planejamento das técnicas principais: Criar agendamento → Material agendado → Urgente → Diária → **Em gravação → Aprovação da peça piloto → Material finalizado → Material coletado** → Pendências (ordem conferida ao vivo em 06/12; V6 B-08). Técnicas de apoio (telas/clichês, corte, sublimação, decalque, aplicação) usam funil curto: Fila → Agendado → Produção → Finalizado. Funis Studio por máquina FB01–04, LC01–02, ST01–09, TP01–04… — **sem robô de entrada** | **[PARCIAL]** fila/Kanban **[CONSTRUÍDO]** (exercitado: ~650 ordens). A ordem nasce da O.S. do Design e **não sabe se o material chegou** — ligação com a triagem **[A CONSTRUIR]**; ordem com máquina e calendário com uma linha por máquina **[CONSTRUÍDO]** (com teste: `Fast_Gravacoes_V2/src/components/calendar/CalendarTimeline.tsx:263`; `src/features/jobs/hooks/useSchedulingData.test.tsx`; conferido em `origin/main` 06/12/2026 — **correção v1.3**, DIV-B08: a 1.2 dizia "fila só por técnica"); cadastro dos 50 postos reais em 15 tipos (agenda de máquinas do Bitrix, RB3-10/RB1-B08), reserva por horário e capacidade **[A CONSTRUIR]**. Ficha técnica de gravação — ver `anexos/FICHA-TECNICA-DESIGN-FAST.md`: o Fast lê a FTPT + a parte do pedido na máquina e aceita ou devolve a O.S. (`os.aceita` / `os.devolvida`); FTPT nova ou mudada chega por `ftpt.validada` / `ftpt.versionada` **[A CONSTRUIR]**. |
| **P32 Gravar (interna)** | Líder de setor e Técnicos (serigrafia, tampografia, laser, UV, DTF, sublimação, hot stamping, prensa térmica…) · Gravação · SP; **primeira peça:** o Fast faz; aprovam o vendedor e o coordenador de design (+ o cliente, quando marcado) | **Fast** (+ **Zapp** para os avisos; **Champions/Zapp** para o cliente, quando marcado) | START da O.S. (hora de início), **primeira peça em toda O.S. (regra do dono, 06/12/2026 — DD-39):** o técnico grava uma peça, o líder confere com a O.S. e o mockup e a **registra no Fast** (foto, quem aprovou, quando); o **Zapp** avisa o vendedor e o coordenador de design, que aprovam; quando o pedido marca o cliente (RN-12; demais casos na DD-40), o cliente aprova pelo **Champions/Zapp, com foto**; a peça aprovada fica guardada e **só então o lote começa**; **reprovada** → ajuste, nova peça e motivo registrado; status no Champions "Primeira peça em aprovação" → "aprovada" ou "reprovada — nova peça"; produção, finalização com quantidade produzida e **perdas** (categoria, foto). **Perdas (RN-13):** até 2% é aceito; acima, **o gravador responsável (interno ou terceiro) repõe ou abate**; aviso a Compras e ao vendedor. A sobra para perdas vem da compra: +2% na maioria dos casos e +3% em vidros e porcelanas (regra do dono, 06/12/2026; substitui a pergunta Q23 sobre tiragem). Material coletado no estúdio pela Triagem/Estoque. **Peça conforme:** local, tamanho, cor, cobertura e (no laser) profundidade iguais ao layout da O.S.; saiu do padrão → o técnico **pausa a O.S. no Fast** (motivo obrigatório) e chama o líder; só volta com a liberação registrada. Postura do setor: na dúvida, perguntar antes de gravar (DQP — Duvidar, Questionar, Perguntar). | Fast → `gravacao.primeira_peca_pronta` → Design, Champions; Fast → `primeira_peca.aprovada` / `primeira_peca.reprovada` → Design, Champions; Fast → `gravacao.concluida` (+ `gravacao.perda`) → Estoki, Champions, Supply | Funil Studio "Aprovação \| Peça Piloto"; BizProc "Aviso de Perdas" | **[PARCIAL]** Em Produção/Finalizado com operador e perdas **[CONSTRUÍDO]**. A situação "pausada" existe (`Fast_Gravacoes_V2/supabase/migrations/20260723125433_314d8f93-3261-4e54-88c8-c5111249a8dd.sql:21`); motivo obrigatório e liberação pelo líder: NÃO VERIFICADO. Primeira peça **[A CONSTRUIR]** no Fast (nenhuma ocorrência de "piloto" nem de "primeira peça" no código da `main` em 06/12/2026; o que existe é a inspeção de qualidade do lote, com fotos e resultado aprovado/rejeitado — `Fast_Gravacoes_V2/supabase/migrations/20251220142015_2e9cca54-f820-43ff-b527-c074f79eebb4.sql:52` —, que não é por O.S. nem tem as aprovações do vendedor e do design); hoje a aprovação passa pelo fluxo n8n que manda a foto ao grupo do Bitrix (V6 C-05). Aviso de perda a Compras e ao vendedor **[A CONSTRUIR]** (o único aviso automático de perda é o da manutenção, `notify_loss_risk`). Ficha técnica de gravação — ver `anexos/FICHA-TECNICA-DESIGN-FAST.md`: acerto de máquina aprovado (`gravacao.setup_aprovado`), parâmetros reais registrados receita aprovada devolvida ao Design (`receita.aprovada`) e proposta de ajuste da FTPT ao Gifts (`ftpt.ajuste_proposto`) **[A CONSTRUIR]**. **Correção v1.3 (DIV-B11):** o Fast não tem "só o cadastro básico": tem a tabela `technical_sheets` (passos, materiais, dicas e versões) **[CONSTRUÍDO]**, com testes (`Fast_Gravacoes_V2/src/hooks/technical-sheets/useTechnicalSheetVersions.test.tsx`, `src/components/knowledge/TechnicalSheetVersionsTab.test.tsx`; migration `supabase/migrations/20251213164630_61ce46c4-….sql`; conferido em `origin/main` 06/12/2026); os parâmetros estruturados (tinta, demãos, tela, cura) continuam **[A CONSTRUIR]**. |
| **P32b Gravação externa (terceirizada)** | Compras (gravadora) + Logística + Estoque | **Supply** (O.S./ordem à gravadora) + **Loggi/Lalamove** (ida e volta) + **Estoki** (saída e novo recebimento) + **Finance** (pagamento) | **Duas rotas (V2-OP-10):** (a) estoque Promo → gravadora (sai do Estoki); (b) fornecedor → gravadora direto — o liso não passa pela triagem antes; a conferência acontece na volta, contra a O.S. Em ambas: o Supply emite a **ordem de serviço/compra à gravadora**; **saída e retorno com romaneio e contagem de peças nos dois sentidos**, e diferença vira ocorrência contra quem estava com o material (V5-29); **primeira peça (DD-39):** a gravadora faz a primeira peça e manda a foto; Compras compara com o layout aprovado e a sobe no Supply, que a leva ao registro no Fast; aprovam o vendedor e o coordenador de design (+ o cliente pelo Champions/Zapp, quando marcado); só então libera o resto; reprovada → a gravadora ajusta, faz nova peça e o motivo fica registrado; peça gravada com defeito → a gravadora refaz (retrabalho, sem ressarcimento em dinheiro) e Compras aprova. **Quantidade (DD-44):** a compra leva +2% (vidro e porcelana +3%) também quando a gravação é externa; o pedido da gravadora LTP de 15–20% a mais em algumas técnicas foi recusado pelo dono. Se a perda acima de 2% é cobrada também da gravadora externa (RN-13) é a **DD-50 (pendente)** — recomendação: sim. **Cadastro da gravadora no Supply:** prazo de reclamação (LTP: 30 dias da retirada), tolerância de cor (LTP: Pantone Solid Coated, até 20% de variação), taxas de urgência, custo da foto de aprovação, regras de retirada (pagamento antes, motorista informado) e condições comerciais (faturamento mínimo, fotolito/tela/clichê por cor, cor extra). **Toda ordem à gravadora** leva as condições padrão: proibido pôr a marca do fornecedor no produto e divulgar o projeto ou a marca do cliente; e Compras confere a mercadoria antes de mandar personalizar. **Acompanhamento** com os campos que Compras usava na planilha de 2025: quantidade do pedido, comprada e produzida pela gravadora, tipo de gravação, data de envio e de retirada (base da conta de perdas da RN-13; as planilhas de jan–jul/2025 são fonte para o histórico). **Volta da gravação:** conta-se e confere-se a qualidade; contagem abaixo da vendida ou acima da comprada abre ocorrência para Compras investigar; se confere, as peças são etiquetadas, vão a um endereço e o Fast recebe a tarefa de manuseio, com a instrução de manuseio da O.S. (ex.: unidades por embalagem). **Fornecedor que entrega direto na gravadora** (XBZ "Empresa de Gravação", SPOT "No shipping") pula a triagem e faz a Promo perder o direito de reclamar com o fornecedor (peça já personalizada por terceiro): **proibido por padrão**; exceção só com aval do Coordenador de Compras e conferência com fotos pela gravadora antes de gravar, registrada no Estoki como triagem (DD-62: o manual segue essa recomendação até o dono decidir; trecho alinhado na C8, v1.5). *Divergência histórica (C8, v1.5; C8-3-02):* no BPMN de Compras de 2023 a entrega direta da importadora na gravadora era rota normal, escolhida pelo Comprador ("Importadora faz o transporte até a gravação? → solicitar transporte pela importadora"). O Supply pede o **pagamento ao Finance** (`pagamento.solicitado`), na mesma solicitação única de compra com as parcelas e o gatilho de cada uma (a gravação externa é paga depois de liberada a coleta; plano FI-11/SU-26), pelas regras da DD-43 (ver P23: alçada do Finance, chave PIX validada; o Compras envia o comprovante à gravadora); antes de pagar, o Financeiro audita: o serviço foi feito, não foi pago antes, o valor é o combinado (pipeline de Auditoria do Contas a Pagar; V6 A-07). Volta como nova coleta → recebimento → triagem contra a O.S. Divergência histórica: em 2024 toda gravação terceirizada exigia amostra aprovada antes da produção; hoje vale a primeira peça de toda O.S. (DD-39). Divergência histórica: o manual da LTP ao cliente pede 15% (sublimação, hot stamping, transfer) e 20% (decalque) de peças a mais; vale a DD-44 (+2%/+3%). | Supply → `gravacao_externa.enviada`; Supply → `compra.primeira_peca_pronta` → Fast (registro), Champions, Design; Fast → `primeira_peca.aprovada` / `primeira_peca.reprovada`; Loggi → `coleta.realizada`; Supply → `pagamento.solicitado` → Finance | SPA 2226 funil 1612 Gravação Externa (desenho, com etapa "Pagamento", só na externa); a cotação de gravação (1594) não cria ordem de compra | **[A CONSTRUIR]** Ficha técnica de gravação — ver `anexos/FICHA-TECNICA-DESIGN-FAST.md` (a gravadora externa recebe a mesma ficha pelo Supply) **[A CONSTRUIR]**. Cadastro da gravadora com % de peças a mais, prazos e condições, e acompanhamento por quantidade **[A CONSTRUIR]** (busca por "gravadora" nas migrations do `Promo_Supply_V2`, `main` `15b38c60`, 06/12/2026: nada). |
| **P33 Manuseio e embalagem** | **Coordenador de Manuseio**, Operadores de Seladora/Shrink, Embaladores · SP | **Fast** (dono do manuseio, "braço da gravação" — plano-D32) | Kit, montagem, selar, shrink, contagem, repescagem, primeiro kit montado aprovado antes do lote (kit e caixa são campos da O.S., então vale a DD-39: vendedor e coordenador de design, + cliente quando marcado), registro de perdas; agenda por pessoa e bancada; **START/STOP com hora** em cada tarefa; dúvida → chama o coordenador; checklist de insumos; pendências padrão: material não liberado pela triagem e falta de insumo (pipeline de Manuseio no servidor; V6 A-09). O cronograma do dia vem de Compras (V5-26): fecha no fim do expediente, para o dia seguinte; Compras ordena (evento primeiro; depois data, destino, quantidade e problemas do pedido) e o Fast mostra três listas — a despachar, a revisar e prontos aguardando despacho, com previsão; vendedor, Logística, Financeiro e a gestão de SP veem o mesmo cronograma no sistema (a cópia impressa sai de uso). Compras pode juntar itens do pedido já no manuseio (ex.: kits). Contagem de itens pequenos por peso (peso unitário × peso do lote); insumos padrão (envelopes translúcidos adesivos em 5 tamanhos, sacos PP adesivos) no checklist da tarefa. **Quantidade insuficiente:** se depois da repescagem a quantidade boa não fecha o pedido e não dá para refazer no prazo, o Fast abre a pendência "quantidade insuficiente" e o caso segue a regra de pedido incompleto (P34); peças reprovadas ficam em caixa identificada e contam como perda (RN-13). Liberado para coleta pela expedição. | Fast → `manuseio.concluido` → Estoki, Champions | SPA 1518 Manuseio (funil 492 Planejamento Times; Manu 01–10: Fila → Em Manuseio → Peça Piloto → Finalizado → Registro de Perdas → Liberado Coleta) — sem robô | **[PARCIAL]** tarefa de embalagem que nasce sozinha com checklist e SLA **[CONSTRUÍDO]** — **correção v1.3 (DIV-B09):** há testes do manuseio no Fast (`Fast_Gravacoes_V2/src/features/packaging/services/packagingService.test.ts`, `src/features/packaging/types/packaging.schema.test.ts`, `src/pages/PackagingKioskPage.error.test.tsx`, `tests/e2e/packaging.spec.ts`; conferidos em `origin/main` 06/12/2026). START/STOP por tarefa e cronograma vindo do Supply **[A CONSTRUIR]**. O manuseio é guiado pela planilha diária (`Manuseio - dd-mm-aaaa.xlsx`). Cronograma em três listas, contagem por peso e pendência "quantidade insuficiente" **[A CONSTRUIR]**. Pergunta ao dono: a "Gestão de Goiás" que recebia o cronograma em 2024 ainda existe? — ver Parte 10.2. |
| **P34 Pedido completo e romaneio** | Coordenador de Expedição (Saída) · SP | **Estoki** | Quando **todos os itens** do pedido estão gravados/embalados: separação, agrupar itens do pedido, contagem, volumes e peso reais → romaneio; **presente do comprador**: o vendedor escolhe no pedido, com a gestão, conforme o valor e sem repetir; sai do estoque de presentes com etiqueta nominal, lacrado, por cima na caixa, com etiqueta verde "PRESENTE" e foto (V5-32; pipeline "Expedição – Saída", V6 A-10); BOX de saída (16 boxes). **Pedido incompleto na hora de despachar:** a Gestão Administrativa decide entre mandar parcial (exige a marcação "faturar parcial", plano-D17) ou esperar completar; enquanto espera, o material fica na prateleira de pendências (V5-16). Quem pede o parcial: o plano ES-13 dá a autorização ao vendedor no Champions (que fala com o cliente); a regra de 2024 (V5-16) dá a decisão à Gestão Administrativa; recomendação: o vendedor pede e a Gestão Administrativa aprova — decisão pendente — ver Parte 10.2. **Separou menos ou mais que o pedido:** o Estoki registra o motivo e avisa o vendedor no Champions. | Estoki → `pedido.completo` + `romaneio.pronto` → Loggi (frete final), Finance (faturar), Champions | SPA 1506 Expedição Saídas (funil 476: Material liberado → Contagem → Agrupar itens → Reagrupado → Seleção de presente do comprador → Relatório final → Impressão NF/Etiquetas → Conferência final → Box → Coletado); BizProc 4618 Conferência, 4622 Somar volumes | **[PARCIAL]** picking e romaneio **[CONSTRUÍDO]** no Estoki, sem vínculo com o pedido do Champions (pedidos e clientes digitados à mão no Estoki). Presente do comprador, decisão de parcial e aviso de separação diferente do pedido **[A CONSTRUIR]**. |

---

## FASE 6 — FATURAR E EXPEDIR

**Como o faturamento se encaixa no modo fiscal (regra do dono, plano §4.1 e plano-D16; pipelines do servidor, V6 A-01).** O Finance libera o faturamento **antes de despachar**, mas o documento que acompanha a carga depende do modo fiscal do pedido:
- **"Remessa + venda após a entrega"** (padrão herdado do Bitrix): a carga sai com **NF de simples remessa** (P36). **Depois da entrega**, o Closer faz o pós-venda, **confirma com o cliente a data e o meio de pagamento** e só então pede ao Financeiro a **NF de venda e o boleto** (P42 → P40). A NF de venda sai até 3 dias após a entrega; o boleto conta da entrega completa.
- **"Venda na saída"**: a **NF de venda e o boleto** saem já na expedição (P36); o boleto conta da saída.
- O PDF da proposta no n8n já diz "Pagamento após a entrega" (V6 §3). Loggi e Estoki pedem "documento fiscal de saída" conforme o modo, nunca "a NF".
- **CONFLITO — ver Parte 10:** quem define o modo (padrão por cliente, plano-D16 × escolha obrigatória do vendedor sem padrão, RN-18). **CONFLITO — ver Parte 10:** a **venda à ordem** em uso com o Sicoob desde 2026 (a Brasil Marcas emite a simples remessa, CFOP 5.923/6.949, e outra empresa do grupo emite a NF de venda, 5.120/6.102) contradiz o plano-D19 ("não existe modo triangular"); se continuar, o Finance precisa de um 3º modo fiscal (V5-14).

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P35 Cotar o frete final** | Coordenador de Logística · RV | **Loggi** | Recotação com peso/volumes reais do romaneio; seleção por preço/prazo/performance. **Toda cotação de frete de saída precisa de aprovação da Gestão Administrativa** até o dono definir um valor de alçada (regra de 2024; DD-13). Teto do frete pago pela Promo conforme a política de 05/11/2026 (ver P07). Urgente ou evento com poucos volumes: cotar também **aéreo** (Melhor Envio, com minuta) e **ônibus** (V5-36). Modais previstos no desenho do dono: transportadora, Lalamove, ônibus, BlaBlaCar e aéreo, com até 3 trechos por envio e **nota de 1 a 10 do frete dada pelo coordenador** (pipelines de Logística no servidor; V6 A-11). Uma cotação pode juntar vários pedidos do mesmo cliente, com o frete rateado pelo valor de cada item (V5-16). Lalamove para entrega urbana; retirada FOB pelo cliente. Regras de cotação, validação da transportadora, escolha, restrições, seguro e conferência de peso: bloco **Regras da Fase 6** abaixo. | Estoki `romaneio.pronto` → Loggi → `frete.selecionado` → Finance (documento fiscal), Estoki | SPA 1218 Cotações (robô 1110 "Transporte Selecionado" → cria Acompanhamento 1230 + NF 1470/1474 + Lalamove). O painel legado de Cotações cria a NF de simples remessa pendente ao aprovar o frete (V5-08). n8n "Cotação Automatica LOG" cota este passo. | **[PARCIAL]** Cotação Multi-Canal do Loggi **[CONSTRUÍDO]**, sem vínculo com pedido; a seleção não grava nem chama ninguém. A cotação com **Jamef (em homologação), Braspress, Total Express, FedEx, Rodonaves e Melhor Envio já existe no n8n** (fluxo "Cotação Automatica LOG", `lLI5ZgwntfyjVy8w`; V6 C-04/C-07); falta o Loggi herdar. Aprovação da cotação, ônibus/BlaBlaCar/aéreo e nota do frete **[A CONSTRUIR]**. Validação da transportadora e do motorista antes da 1ª contratação, ranking com motivo obrigatório, restrições por transportadora, validade da cotação e conferência de peso **[A CONSTRUIR]**. |
| **P36 Documento fiscal de saída (e NF de venda + boleto no modo "venda na saída")** | **Financeiro – Faturamento e Contas a Receber** · RV | **Promo Finance V2** (NF via Bling por empresa emissora; boleto por banco/Asaas) | Valida dados de faturamento (pedido de compra do cliente), escolhe o CNPJ emissor (3 empresas do grupo, tabela `empresas` do Finance, plano-D18) e aplica o **modo fiscal do pedido** (quadro acima): simples remessa, ou NF de venda + boletos conforme as parcelas aprovadas no crédito. Se o cliente exige valor máximo por nota, o pedido é dividido em várias notas, sem partir itens; o cliente valida o espelho da nota antes da emissão; uma nota pode juntar vários pedidos do mesmo cliente (V5-16). Envia os documentos ao cliente **pelo Zapp** (e-mail e WhatsApp); janela de cancelamento de 24 h: 20 h depois da emissão, o Financeiro e o vendedor do pedido recebem o aviso de que restam 4 h para cancelar sem multa (plano FI-38). Dois saldos por pedido (a remeter × a faturar), NFS-e e relatório semanal **"entregue sem faturamento"** (DD-42): bloco abaixo. | Loggi `frete.selecionado` + Estoki `pedido.completo` → Finance → `nf.autorizada` → Estoki (libera despacho), Loggi, Champions | SPAs 1474 NF Faturamento / 1470 Simples Remessa (robôs → n8n `nfe-bling`); 1238 Boleto (emissão manual) | **[PARCIAL]** a NF real sai do **Painel Financeiro da VPS** (n8n + Bling), sistema legado cujas regras o Finance precisa absorver (plano-D30). No Finance V2, emissão de NF **[A CONSTRUIR]**: a tela está **desligada de propósito** e avisa "Emissão indisponível: a integração SEFAZ ainda precisa ser homologada" (`Promo_Finance_V2/src/components/nfe/NovaNFeForm.tsx:219,477`); o simulador antigo ficou no código sem tela que o chame (V2-OP-05). Boleto/PIX Asaas **[CONSTRUÍDO, SEM TESTE]**: o código aponta para a **API de produção** do Asaas (`supabase/functions/asaas-proxy/index.ts:44,166-171`), atrás de um interruptor, e nunca foi configurado; ligar exige a chave do dono e um teste com 1 boleto (V2-OP-06). Modo fiscal no pedido e divisão de nota **[A CONSTRUIR]**. Aviso das 20 h, dois saldos e relatório semanal "entregue sem faturamento" pelo Zapp (DD-42) **[A CONSTRUIR]**. |
| **P37 Despachar** | Coordenador e Auxiliares de Expedição (Saída) · SP | **Estoki** (conferência final, etiqueta, BOX, coleta) + **Loggi** (registro do despacho) | Conferência final, etiquetas, documento fiscal anexado, coleta pela transportadora/Lalamove ou retirada. NF de transporte em 2 vias (uma assinada pelo motorista), Mini DANFE em porta-nota, foto da coleta e dos documentos do motorista anexadas ao pedido (pipeline "Expedição – Saída"; V6 A-10). Coletas separadas em futura / diária / atrasada (funil 1476 do Bitrix). Prazo máximo de coleta, bip de todas as caixas na doca, prova para a transportadora, Mini DANFE e cartão de alerta ao motorista: bloco abaixo. | Finance `nf.autorizada` → Estoki → `pedido.despachado` → Loggi, Champions | SPA 1506 (entrada pela NF emitida) + Box 1510 | **[PARCIAL]** registro de despacho no Loggi **[CONSTRUÍDO]**, mas exige a NF digitada à mão (ligação Finance → Loggi/Estoki **[A CONSTRUIR]**). Foto da coleta e via assinada **[A CONSTRUIR]**. Bip de todas as caixas na doca com peso real, alerta de prazo de coleta e romaneio assinado com documento e placa **[A CONSTRUIR]**. |
| **P38 Rastrear** | Logística · RV | **Loggi** | Em trânsito / risco de atraso / atrasado (faixas que se movem por data); ocorrências (extravio, avaria, SEFAZ, atraso, local errado, ônibus não descarregou); mercadoria retida na SEFAZ: a Logística resolve com a SEFAZ da cidade e avisa o Financeiro (V5-36); aviso ao vendedor e ao cliente **pelo Zapp**; página pública `/rastrear`. Os critérios de "entrega em risco" e "atrasada" do Painel Logístico legado devem ser reproduzidos (V5-08); critérios de "atrasado" e "parado", sinistro e avisos de frete: bloco abaixo. O vendedor vê a etapa e o prazo também no contexto da conversa do Zapp (DD-47; anexo ZAPP-CONTEXTO, Z-15 e `champions.pedido.status`), e todo aviso enviado ao cliente fica na linha do tempo do contato no Singu (DD-45). | Loggi → `entrega.status` → Champions; → Zapp (cliente) | SPA 1230 Acompanhamentos (só Rodonaves a cada 2 h; faixas não se movem por prazo) | **[PARCIAL]** Rodonaves (sincronizar/webhook) e Melhor Envio por consulta **[CONSTRUÍDO]**; demais manual. Aviso ao cliente pelo Zapp **[A CONSTRUIR]**: o WhatsApp sai direto da Evolution. Data-limite de reclamação de sinistro por envio, critérios automáticos de atrasado/parado e etapa do pedido no contexto do Zapp (DD-47) **[A CONSTRUIR]**. |
| **P39 Entregar e comprovar** | Logística | **Loggi** / **Lalamove** | Comprovante de entrega (foto/assinatura), data de entrega; confirmação de volumes e de quem recebeu. **Reentrega (RN-14):** paga quem errou — cliente (endereço ou recusa), Promo (cadastro), transportadora (falha). A entrega é registrada como **parcial ou total**, com as quantidades entregues, a data e o nome de quem recebeu; o prazo do boleto segue a entrega total, salvo "faturar parcial" marcado (plano-D17; plano LO-21). O aviso de entrega vai na hora ao vendedor pelo Zapp e abre o pós-venda (P42); remessa entregue sem NF de venda entra no relatório semanal "entregue sem faturamento" (DD-42). | → `pedido.entregue` → Champions (abre o pós-venda, P42), Finance (gatilho do vencimento conforme o modo fiscal), Singu (ativa cliente) | SPA 1230 "Material Entregue" → robô 4436 manda comprovante ao vendedor (URL de teste) → 1234 Entregas | **[PARCIAL]** upload de comprovante **[CONSTRUÍDO]**; evento `pedido.entregue` para Champions/Finance/Singu **[A CONSTRUIR]**. Registro parcial × total, nome de quem recebeu e aviso imediato ao vendedor **[A CONSTRUIR]**. |

**Regras da Fase 6** (cobertura dos documentos de 06/12/2026; regra antiga ou proposta técnica vem marcada como tal; a regra do dono vale sobre documento antigo).

*P35 — cotar e escolher o frete*
- **Como cotar** (rotina de Logística de 2024; C1-A-05): peso = peso unitário × quantidade + 3 kg de embalagem (em kit, somar cada produto); pedir desconto citando Rodonaves e Braspress; fazer cotação reversa com transportadoras da cidade de destino; conferir se a transportadora atende a cidade e não é itinerante; antes do ok, conferir a pré-nota (CNPJ, CEP, nº de itens, transportadora, peso e volumes).
- **Validação antes da 1ª contratação** (plano de 26/11, LO-17 e LA-05; C5-E2-02): transportadora — CNPJ na Receita, Escavador, consulta financeira, Street View do endereço, comentários do Google, Reclame Aqui e visita de motoboy → "Validada" ou "Risco de fraude"; motorista terceirizado — documentos, videochamada, restrições jurídicas e financeiras e placa → aprovado ou reprovado. Feita uma vez; o Loggi não deixa contratar quem não está validado. **[A CONSTRUIR]**
- **Escolha** (plano LO-09 e LO-03; C5-E2-15, C3-F12): a tela mostra as 3 melhores opções por valor e as 3 por prazo; cotação sem preço ou sem prazo fica fora. Quem escolhe registra o motivo (obrigatório), e a cotação escolhida guarda nº, quem cotou, valor e prazo — é a base da conferência da fatura (P41). Valor da carga declarado à transportadora = valor do pedido (com NF de venda) ou valor de cotação (na simples remessa). **[A CONSTRUIR]**
- **Duas notas diferentes** (C3-F22): a **homologação** da transportadora (V5-24) e a **escolha por envio** (preço, prazo, desempenho, cobertura). Uma auditoria do Loggi de 15/03/2026 cita pesos 40/30/20/10; os pesos no código atual: NÃO VERIFICADO. Pesos da escolha por envio: decisão pendente — ver Parte 10.2.
- **Restrições de cada transportadora** (C3-D03, C6-D-15): antes de selecionar, o Loggi confere peso e medidas por volume, valor máximo por nota, regiões atendidas e itens proibidos. Exemplo: o contrato-modelo da Total Express proíbe porcelana, louça, cristal e líquidos (canecas de porcelana e vidro não vão por ela); o contrato em uso cobre só o serviço Expresso, até 10 kg por envio — contratar o Standard: decisão pendente — ver Parte 10.2. Peso cobrado = o maior entre o real e o cubado. Na homologação, conferir também a situação na Receita e o RNTRC; a Rodonaves entrega muitas vezes por franquias parceiras.
- **Quem está com a carga na Rodonaves (P38; C9-B-10):** cerca de 2 em cada 3 unidades da Rodonaves são franquias de redespacho (abr/2026: 218 de 328), e parte dos centros de transferência (inclusive o de São Paulo) é operada por outra transportadora, a Carvalima, que também é a franquia da Rodonaves em MT e RO (e em parte de MS e PA). Em cada evento do rastreio o Loggi mostra a unidade (sigla e cidade) e se ela é filial própria ou franquia, pela consulta oficial de dados da unidade da Rodonaves — nunca por varredura do site. Numa ocorrência (atraso, avaria, extravio) a Logística registra a unidade do último evento; a reclamação continua sendo feita à Rodonaves, que emitiu o CT-e. Ao comparar cotações, lembrar que em MT e RO a entrega da Rodonaves é feita pela Carvalima. (C9, v1.6)
- **Levantamento de franquias da Rodonaves (abr/2026) — não herdar como está (C9-B-11):** a tabela de parceiros enriquecidos, a ferramenta de validar parceiro e a varredura mensal propostas por agentes não são decisão do dono e dependem de varredura não oficial do site da Rodonaves (FA-08) e de dados pessoais de gestores. Vale: a Promo confere Receita e RNTRC da transportadora que contrata (homologação); se o dono quiser evitar uma franquia irregular, a regra é por cidade — o Loggi tira a Rodonaves das opções para aquele destino —, porque quem contrata a Rodonaves não escolhe a franquia que entrega. (C9, v1.6)
- **Seguro = valor da nota** (C3-D02, reforça a DD-30): a transportadora só indeniza até o valor da nota que viaja com a carga, e algumas têm teto por nota (Total Express: R$ 10.000). Nota de brinde com valor zerado ou reduzido perde ou reduz a indenização. Pedido acima do teto vai por outra transportadora ou em mais notas (sem partir itens); quem decide é a Logística, na cotação.
- **Validade e horário de corte** (C3-D12): cada cotação guarda sua validade (Lalamove 5 min; Braspress até 23h59 do dia; Rodonaves pela data que vem na cotação); cotação vencida é refeita antes do despacho. Horário de corte de coleta de cada transportadora: NÃO VERIFICADO — pedir a cada uma.
- **Peso conferido** (C5-ME-20, C6-D-15): o romaneio leva peso e medidas conferidos na balança antes da cotação final; a fatura do frete é conferida contra ele (no Melhor Envio, cerca de 80% dos envios tiveram peso divergente e cobrança a mais). **Regras práticas — proposta da engenharia, o dono confirma** (C5-LG-05, C5-ME-20): acima de ~30 kg, cotar Rodonaves primeiro; até 5 kg para capitais, J&T; Norte (AC, AM, RO), Azul Cargo; urgência abaixo de 48 h, aéreo ou SEDEX. A variável do n8n "frete grátis acima de R$ 299" nunca foi decidida pelo dono e não é herdada.
- **Onde a Rodonaves atende (P35; C9-B-09):** a Rodonaves tem unidades só no Sul, Sudeste, Centro-Oeste e DF, e poucas em TO, PA e RO (abr/2026: 328 unidades em 14 UFs); não tem nenhuma no Nordeste nem em AC, AM, AP e RR. Por isso "acima de ~30 kg, cotar Rodonaves primeiro" vale só quando o CEP de destino está na malha da Rodonaves. O Loggi já tem a consulta oficial (`check-coverage`, malha por CEP), mas ela ainda não roda sozinha antes da cotação: ligar a consulta à cotação e, se a malha não responder, cotar mesmo assim e avisar a Logística. Destino fora da malha tira a Rodonaves da lista. (C9, v1.6)
- **BlaBlaCar e ônibus** (pipelines de Logística no servidor; C3-F11): BlaBlaCar só com motorista validado (videochamada, CNH, antecedentes criminais e situação financeira, registrados no Loggi), pagando 50% ao entregar a carga ao motorista e 50% depois da foto da entrega. Ônibus: foto em cada etapa (embarque, chegada, retirada), ponta final por táxi ou motoboy local, depois pós-venda normal (P42). Valor da gratificação a quem carrega o bagageiro e limite de valor de carga nesses modais: decisão pendente — ver Parte 10.2. **[A CONSTRUIR]**
- **Cobertura e preferência** (C2-12): o cadastro da transportadora (dono: Singu) traz cidades e UFs atendidas, tipo (rodoviária, ônibus, aérea, aplicativo), rotas e horários; o Loggi filtra por cidade de destino. Cada cliente pode ter transportadoras preferidas, guardadas no Singu e sugeridas pelo Loggi. **[A CONSTRUIR]**
- **Divergências históricas:** até 2024 a Logística cotava o frete de cada filial ou PA separado; a entrega em várias filiais foi descartada pelo dono (3.9) (C1-A-07). Um perfil antigo da empresa no servidor fala em "frete grátis para todo o Brasil"; vale a política de frete de 05/11/2026 (P07) (C2-08). Até abril de 2026 o Melhor Envio era canal real de envio (960 envios desde 2021); pela plano-D14 vira reserva, mantendo histórico e saldo no Loggi (C3-D10).

*P36 — documento fiscal de saída*
- **Rascunho da NF** (processo de 2024; C1-A-09): Série 1, Simples Nacional, NF-e normal, operação não presencial; conferir o preço cadastrado do produto; erro se corrige com carta de correção no Bling; o frete entra na NF de venda quando o cliente paga o frete.
- **Bling** (C5-CL-10, C5-ME-08): 3 contas, uma por empresa emissora. Em cada uma, só o dono autoriza o acesso (o código vale uma vez, por menos de 1 minuto, e o receptor do Finance tem de estar no ar antes) e cadastra os webhooks à mão na "Central de Extensões" (não há como fazer pela API). O Bling emite NF-e (produto) e **NFS-e (serviço)**; a Promo emite NFS-e para alguns clientes grandes — quando e por qual empresa: NÃO VERIFICADO, confirmar com o Financeiro.
- **Dois saldos por pedido** (regra do Painel Financeiro que o Finance herda; C6-D-10): "a remeter" conta só as NF de simples remessa; "a faturar" conta só as NF de venda (ex.: de 100 peças, 50 saem com remessa e faltam 50 a remeter; faturadas as 50 entregues, faltam 50 a faturar). Kits aparecem nos dois tipos de nota e são controlados separadamente por tipo. Remessa rejeitada é reemitida sobre o mesmo registro. **[A CONSTRUIR]**
- **Entregue sem faturamento** (DD-42; C5-ME-13): o Finance gera toda semana o relatório "entregue sem faturamento" (simples remessa entregue sem a NF de venda correspondente), entregue pelo Zapp. A Controladoria já tinha proposto ligar cada simples remessa à sua NF de venda. **[A CONSTRUIR]**
- **Avisos antigos do n8n** (inventário de mar/2026; C5-LG-16): "NF pendente de emissão" e "transportadora levada para a NF" existiam; se ainda estão ativos: NÃO VERIFICADO. Finance e Loggi herdam esses avisos, com envio pelo Zapp.

*P37 — despachar*
- **Coleta com prazo** (C3-F12): coleta agendada tem prazo máximo; passou sem coleta → alerta no Loggi ao Coordenador de Logística, que cobra a transportadora ou leva a carga até a filial dela (Lalamove). Proposta técnica: pedir a coleta para o dia útil seguinte à entrada do pedido em separação (C5-LG-07). Braspress: coleta e comprovante só pelo portal ou SAC (o portal bloqueia automação) — passo manual registrado no Loggi (C3-D11, C6-D-15).
- **Portões de bip** (plano RT-07, LO-34, RT-11; C5-E2-05): o pedido só é liberado com todos os volumes finais bipados; a coleta só fecha com todas as caixas bipadas na doca, com o peso real de cada uma; o volume só sai do mapa do estoque depois do bip na doca e da foto do carregamento. **[A CONSTRUIR]**
- **Prova para a transportadora** (manual de sinistros da Total Express; C3-D14, C2-11): foto da caixa fechada e etiquetada; papelão de parede dupla com proteção interna e pictograma de frágil (vidro e porcelana com embalagem homologada pela transportadora, quando ela oferece); contagem de volumes na saída; romaneio de coleta assinado pelo motorista com nome, documento e placa, anexado ao pedido. Sem isso a transportadora não indeniza avaria.
- **Mini DANFE** (C3-D13): a norma do servidor (NT 2020.004) prevê o DANFE simplificado para venda a varejo ao consumidor final. Para venda a empresas e simples remessa, o Finance confirma com o contador (DD-30); até a resposta, a carga viaja com o DANFE completo e a Mini DANFE é só etiqueta adicional. Se norma posterior ampliou o uso: NÃO VERIFICADO.
- **Cartão de alerta ao motorista** (desenho do dono; C2-09): grampeado na nota, "teve dificuldade na entrega? ligue para nós", com o número da Logística. **[A CONSTRUIR]** na etiqueta da Expedição no Estoki. (O cartão de agradecimento dentro da caixa é do Manuseio, P33.)

*P38 — rastrear*
- **Critérios** (C3-D11): "atrasado" = dias úteis desde a emissão do CT-e acima do prazo cotado, sem entrega; "parado" = mais de 48 h sem novo evento (exceto entregue ou já no destino). Na Rodonaves, consultar com a visão completa: a visão de portal do cliente esconde o extravio total (código 80).
- **Avisos de frete — proposta técnica, o dono pode mudar os limites** (C5-LG-07): atraso de 1 dia ou mais → vendedor, pelo Zapp; carga parada 3 dias ou mais na filial → Coordenador de Logística; fatura com diferença acima de R$ 500 contra o cotado → Financeiro (P41).
- **Cadeia de custódia** (rotina de Logística de 2024; C1-B-07, C2-11, C1-A-05): ônibus e redespacho com responsável nomeado na origem e no destino e ligação perto da chegada; corrida de aplicativo acompanhada em tempo real; mercadoria violada vira ocorrência na hora; às 08h, ligar para as transportadoras com carga em trânsito e anotar quem atendeu.
- **Sinistro** (manual de sinistros da Total Express; C3-D01): extravio, avaria ou roubo vira reclamação formal no canal da transportadora, aberta pela Logística dentro do prazo dela. Total Express: até 15 dias corridos da entrega para contestar a entrega e até 90 dias da última movimentação para reclamar extravio; resposta em 3 dias úteis. O Loggi guarda a data-limite de reclamação de cada envio e avisa antes de vencer. O ressarcimento é crédito a receber no Finance e **nunca se abate da fatura do frete** (a Total Express trata o abatimento como inadimplência). **[A CONSTRUIR]**
- **Imprevistos** (rotina de 2024; C1-A-06): imposto de valor baixo retido na SEFAZ — a Promo paga sem envolver o cliente e registra no Finance; transportadora atrasando entrega de evento — trocar de transporte na cidade, mesmo com frete mais caro. Teto desse imposto e quem aprova o custo extra: decisão pendente — ver Parte 10.2.

*P39 — entregar e comprovar*
- **Comprovante na Lalamove** (C3-D05): o comprovante por foto só existe se a corrida for criada já com ele ligado; os dados do motorista (nome, placa, telefone) ficam guardados na corrida depois de encerrada. As demais regras da corrida ficam na ficha do Lalamove (Parte 6) e em P26–P27.
- **Tentativas de entrega** (Total Express; C3-D04): a proposta diz 3 tentativas sem custo e o contrato-modelo diz 2 — acertar antes de assinar (assinatura: NÃO VERIFICADO); reentrega cobrada segue a RN-14. As demais condições comerciais ficam na ficha do Loggi.
- **Ativar o cliente no Singu** (C5-CL-10): até o Champions emitir pedidos, a fonte real de compras para ativar o cliente é a NF de saída do Bling (3 CNPJs), pela porta `registrar_pedido_erp` do Singu, por CNPJ.

---

## FASE 7 — DEPOIS DA ENTREGA

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P42 Pós-venda, confirmação do pagamento e NPS** *(vem antes de P40 no modo "remessa + venda após a entrega")* | Closer / CS · Comercial · RV | **Champions** + **Zapp** | A entrega registrada no Loggi **abre a tarefa de pós-venda** no Champions para o closer (em 2024 a Logística confirmava a entrega e mandava o pós-venda ao vendedor; V5-40). Pipeline do dono "Comercial – Closer – Pós-Venda" (V6 A-01): **Material entregue** → 1) pós-venda com checklist → 2) **validar com o cliente a data e o meio de pagamento** → 3) **pedir ao Financeiro a emissão da NF de venda e do boleto** (no modo "remessa + venda após a entrega"). Depois: pesquisa NPS, registro de satisfação, oportunidade de recompra. **Defeito depois da entrega (RN-26):** caso a caso pelo gestor comercial, sempre com fotos, e a decisão (repor, abater, recusar, quem paga) vira alteração do pedido ou nota de crédito. **Toda interação do pós-venda (mensagem, ligação de voz ou de WhatsApp, e-mail, SMS, resposta da pesquisa) fica registrada na linha do tempo do contato no Singu, para sempre** (DD-45; anexo ZAPP-CONTEXTO-CHAMPIONS-SINGU §4). Ao abrir a conversa, o Zapp mostra o que o Champions sabe do cliente: pedido, etapa, última nota NPS e chamado aberto (DD-47; anexo §2, Z-18). **Relatório semanal "entregue sem faturamento"** (DD-42): o Finance gera e o Zapp entrega ao Faturamento e ao vendedor a lista de pedidos entregues que ainda não têm NF de venda; a mesma conferência liga cada NF de simples remessa à sua NF de venda (COB-C5 ME-13). | Loggi `pedido.entregue` → Champions → Zapp (pesquisa); Champions → pedido de NF de venda + boleto → Finance; Zapp / Hello / Fuxico → `interacao.registrada` → Singu | Negócio funil 0 Pós-venda (nada cria cartão); os pipelines de Contas a Receber (Boleto, Cobrança, Transferência) do servidor começam com o gatilho "COMERCIAL – CLOSER – PÓS VENDA" | **[PARCIAL]** telas de NPS, CS 360° e renovações **[CONSTRUÍDO]** (exercitadas com dados de teste). Abertura automática do pós-venda pela entrega, confirmação de data/meio de pagamento e pedido de NF de venda + boleto ao Finance **[A CONSTRUIR]**. Linha do tempo de interações no Singu: tabela e leitura existem **[CONSTRUÍDO, SEM TESTE]** (`interactions`, anexo §4.2); o Zapp manda só um resumo por conversa encerrada, por uma fila parada à espera de 2 segredos **[PARCIAL]** (anexo §4.1); voz (Hello), e-mail e SMS ao Singu **[A CONSTRUIR]**. Contexto do Champions na conversa do Zapp e relatório "entregue sem faturamento" **[A CONSTRUIR]**. O Zapp tem NPS próprio no fim da conversa, que duplica o do Champions (anexo Z-18). |
| **P40 Emitir NF de venda e boleto, cobrar e dar baixa** | Financeiro – Contas a Receber · RV | **Finance** + **Zapp** | No modo "remessa + venda após a entrega", emite a NF de venda (até 3 dias após a entrega) e o boleto (14 dias, contados da entrega completa; até 3x só acima de R$ 5.000) a pedido do Closer (P42), envia por e-mail e WhatsApp e acompanha (aguardando / atrasado / reagendar). Régua (lembrete → vence hoje → vencido 1/3/7 dias → negociação → jurídico/protesto) enviada pelo Zapp. **Antes da primeira mensagem de cobrança, o vendedor da carteira é avisado no Champions** e pode pedir para falar antes com o cliente; a coordenadora financeira recebe os alertas de erro de pagamento e de vencidos; negativar só com decisão do dono (regra de 2024; V5-15). Boleto vencido há 15 dias ou mais bloqueia nova venda a prazo (RN-09). Baixa por conciliação (extrato OFX/Open Finance, webhook do banco/Asaas). **Avisos automáticos (DD-42 — o Finance gera, o Zapp entrega):** boleto avisado **1 dia antes, no dia do vencimento e em atraso**, ao cliente e ao vendedor da carteira; **toda segunda às 07h**, a lista das contas a receber e a pagar da semana. Antes de cobrar, confirmar com o cliente se o pagamento está mesmo em aberto e reagendar se preciso (COB-C4 F08). Cada parcela é um título com o seu boleto; acordo de parcelamento suspende a inadimplência enquanto for cumprido; pagamento parcial abate do total, com o comprovante anexado; pagamento em dobro ou a mais vira **crédito do cliente** para o próximo boleto (padrão) ou estorno aprovado pelo Financeiro, com aviso ao vendedor; nota de crédito de ocorrência abate boleto aberto (plano FI-23/51/54/58; COB-C4 F12). Na conversa de cobrança o Zapp mostra crédito e boletos em aberto, lidos do Finance pelo Champions (DD-47, anexo Z-17), e cada mensagem fica no Singu (DD-45). Cobrança firme e educada: o e-mail de cobrança é administrativo, não notificação extrajudicial; a autorização de compra dada por funcionário do cliente (e-mail ou WhatsApp) serve de prova para cobrar, sem mudar a RN-24 (COB-C6 B-13). *Divergência histórica:* em 2024 a cobrança era 30 dias após a entrega (45 para três clientes grandes); vale a RN-10 (14 dias); prazo maior só como exceção cadastrada no cliente, no Singu — quem aprova: decisão pendente — ver Parte 10.2 (C1-A-08, C6-C-09). | Finance → `titulo.pago` / `titulo.vencido` → Champions (vendedor vê), Singu (risco do cliente) | SPA 1238 funil 1452 Status Pagamento (nenhum robô move por data); conciliação 1432 sem robô; operação nas planilhas ReceberBD | **[PARCIAL]** régua de cobrança e conciliação **[CONSTRUÍDO, SEM TESTE]** (nenhuma execução registrada). Aviso ao vendedor antes de cobrar, NF de venda a pedido do pós-venda e bloqueio por vencido **[A CONSTRUIR]**. A régua já aceita etapas antes e depois do vencimento (`Promo_Finance_V2/supabase/migrations/20251224131124_ba505513-65a5-41ab-a825-33ced2883024.sql:2-8`), mas o WhatsApp sai como link `wa.me` montado pelo próprio Finance, não pelo Zapp (`supabase/functions/whatsapp-ia-proativo/index.ts:678`, chamado por `executar-regua-cobranca/index.ts:253-259`), e não avisa o vendedor da carteira: avisos da DD-42 pelo Zapp, lista de segunda às 07h e crédito do cliente **[A CONSTRUIR]**. |
| **P41 Pagar frete e conciliar transportadora** | Logística + Contas a Pagar | **Loggi** → **Finance** | Fatura da transportadora conferida (peso cotado × cobrado, por nº de cotação); a Rodonaves fatura de 15 em 15 dias (V5-36); pedido de pagamento ao Finance (mesma alçada do fornecedor: até R$ 5.000 o analista financeiro, acima só a coordenadora financeira, sem teto de valor — DD-43). Diferença de frete absorvida até 10% é a pergunta Q55 (pendente). **Conferência em três:** cotação escolhida (nº da cotação, quem cotou, valor e prazo) × DACTE × boleto; diferença acima de R$ 500 avisa o Financeiro (limite proposto, o dono pode mudar) (COB-C2 C2-11, COB-C3 F12, COB-C5 LG-07). **Carteiras pré-pagas:** Lalamove e Melhor Envio não mandam fatura, descontam de um saldo; sem saldo a corrida ou a etiqueta não é criada. A recarga e o pagamento direto a motorista de aplicativo (inclusive bônus) são pedidos de pagamento da Logística ao Finance, com comprovante; o Finance concilia o extrato da carteira contra corridas e etiquetas; estorno de cancelamento volta como crédito na carteira (COB-C2 C2-14, COB-C3 D09; limite da DD-13). **Custo real da corrida Lalamove:** cotação + urgência + tempo de espera + ajuda na carga + taxa de cancelamento + pedágio e estacionamento; ajuste depois do aceite gera outra corrida com novo número, que o Lalamove V2 liga à primeira para não contar duas (COB-C3 D06). **Total Express** (proposta e contrato-modelo; assinatura NÃO VERIFICADA): faturamento quinzenal, boleto em 15 dias; ressarcimento de sinistro é crédito a receber e **nunca se abate da fatura** (COB-C3 D01, D04). A lista das contas a pagar da semana sai toda segunda às 07h pelo Zapp (DD-42). | Loggi → `pagamento.solicitado` → Finance | SPA 1226 Pagamentos Log — **fora da alçada do Contas a Pagar** | **[A CONSTRUIR]** (LO-24/25). |
| **P43 Ocorrências, trocas e devoluções** | Closer abre; Estoque/Triagem trata; Compras aciona fornecedor | **Champions** (ocorrência) → **Estoki** (`/trocas`) → **Supply** (fornecedor) → **Loggi** (reversa) | Defeito/falta/troca: logística reversa, triagem, conserto ou reposição. Troca e devolução ao fornecedor só antes da gravação; depois é problema interno (RN-34, RN-13, RN-14). **Prazo para reclamar com o fornecedor:** na SPOT, por e-mail com fotos da caixa e do produto, em até 7 dias úteis do recebimento (falta acima de 1%, item errado ou defeito), e nunca de peça já personalizada; avaria de transporte só vale se anotada na guia da transportadora na hora de receber (COB-C3 C01). **Reposição:** a OCF leva o nº do ticket do fornecedor (XBZ: e-mail → ticket automático → etiqueta no volume com empresa, material, quantidade, nº do pedido e do ticket); com outros fornecedores, e-mail e depois o gerente do fornecedor; o ressarcimento em crédito vira **saldo a favor da Promo** no cadastro do fornecedor, abatido pelo Finance na próxima ordem (plano FI-63; Bitrix SPA 1752); defeito de gravação = retrabalho pela gravadora (C1-A-04, COB-C3 F16, COB-C5 PL-13). **Sinistro com transportadora** (extravio, avaria, roubo): reclamação formal no canal dela dentro do prazo (Total Express: 15 dias corridos para contestar a entrega, 90 dias para extravio); o Loggi guarda a data-limite e avisa antes de vencer (COB-C3 D01). As mensagens com cliente e fornecedor sobre a ocorrência ficam no Singu (DD-45), e o Zapp mostra o chamado aberto ao atender o cliente (DD-47). Listas padrão de pendência (falta no fornecedor, defeito da importadora, do fabricante e da gravação, com sub-motivos) e de motivo de transporte interno (8 tipos) estão no servidor (`Bitrix24\Projeto Bitrix 2026\00 - Tipos de Pendências - Tarefas.xlsx`, `Motivos de Transporte - Interno.xlsx`; V6 A-14). | Champions → `ocorrencia.aberta` → Estoki/Supply/Loggi | SPA 2178 funis 1566 Trocas / 1572 Devolução | **[PARCIAL]** `/trocas` **[CONSTRUÍDO]** no Estoki; ocorrência no Champions e ligação com Estoki/Supply **[A CONSTRUIR]**. |
| **P44 Comissão** | Champions apura; DP V3 leva à folha; Finance paga; Coordenador aprova | **Champions** → **DP V3** / **Finance** | **Regra RN-02 / plano-D10:** a comissão nasce **provisionada na formalização** (P17) e **consolida 15 dias depois do pedido**. Cliente cancelou antes dos 15 dias → a provisão é cancelada. Cancelou depois → **estorno total** no mês corrente. É o único estorno: atraso de pagamento do cliente, pagamento parcial e redução de quantidade não mexem na comissão. **Lacuna (C7, v1.5; C7-A-07):** devolução total depois da entrega e nota de crédito por defeito (RN-26) não têm regra de comissão — pergunta ao dono na DD-127. **Base:** % sobre a venda **sem frete** (RN-01). Meta e ranking contam na data da formalização (RN-25). O SDR recebe uma vez, na primeira compra (RN-03). Os percentuais do closer e do SDR estão pendentes (plano-D41). A comissão firme vai para a folha pelo DP V3 (evento `comissao.apurada` → DP V3, Finance — plano §5.3). Nota: a lição do caso de vendas forjadas de out/2026 foi "comissão só depois do título pago"; o plano-D10 de 26/11 é posterior e é a regra vigente — registrado na Parte 10 (V5-02). **Apuração (plano CH-77):** todo dia 1 o Champions fecha, por vendedor, as comissões que completaram 15 dias sem cancelamento no mês anterior, desconta os estornos do mês e manda ao DP V3 e ao Finance; o vendedor confere na tela. **Quem recebe (CH-80):** o Singu informa; se a empresa trocou de closer no rodízio e comprou em até 30 dias sem contato do novo closer, o crédito é do closer anterior. Venda cancelada antes de consolidar sai da meta do mês (CH-64) (COB-C5 E1-18). **Hora extra:** para o vendedor interno com ponto, a hora extra é calculada sobre salário **mais** comissões (Súmula 340 do TST); o vendedor externo sem controle de jornada não tem hora extra; o DP V3 calcula a partir da comissão apurada (COB-C5 ME-12, COB-C6 B-13). **Premiações de incentivo** (fora da comissão; prática de jul–set/2026): campanhas da diretoria — diária, semanal, bolão, "campeonato 100 + 100" e bônus por venda a cliente novo ou ex-cliente; prêmios extras desenhados pelo dono (venda acima de R$ 100 mil num dia, 1º do mês e do ano, ativar um "Cliente Gold"), valores a definir pelo dono. Hoje rodam num fluxo n8n fora dos sistemas novos; alvo: o Champions apura (desafios/temporadas) e manda ao DP V3 com a comissão **[A CONSTRUIR]** (COB-C6 C-04, COB-C4 C02). O % de 2,5% citado num painel de fev/2026: NÃO VERIFICADO. **Vínculo dos vendedores** (CLT → PJ/representante, intenção do dono de 25/10/2026): decisão pendente — ver Parte 10.2; se mudar, a comissão deixa de ir à folha e vira pagamento a PJ no Finance (COB-C6 C-15). | Champions → `comissao.apurada` → DP V3, Finance → `comissao.paga` | Campos de comissão no Negócio | **[DEFEITO]** o Champions gera a comissão quando a venda vira `won`/`completed` (`Promo_Champions_V2.1/supabase/migrations/20261013130000_comissao_regras_e_split_sdr.sql:32-36`), e não na formalização com consolidação em 15 dias (RN-02); venda aprovada pelo botão "Aprovar" (`closed`) não gera comissão. Aprovação da comissão no Champions **[CONSTRUÍDO]**. Envio ao DP/Finance **[A CONSTRUIR]** (o Finance não tem tabela de comissão). |
| **P45 Recompra e carteira** | Closer / Coordenador | **Singu** + **Champions** | A compra volta ao Singu (`registrar_pedido_erp`): ativa o cliente, zera o relógio da carteira, alimenta RFM e histórico; sem compra há 6 meses o cliente volta ao rodízio (RN-03). **Carteira (DD-41):** o cliente é **ativo**, **ex-cliente** ou **prospect** (o termo "inativo" não se usa mais). Cada vendedor protege **20 empresas por 6 meses**; o Singu avisa o vendedor **90, 60, 30 e 15 dias** antes de a proteção vencer; teto de **100 por semana** no rodízio (detalhe em P02). Ao girar, a empresa passa por todos os closers antes de voltar ao primeiro, e a diretoria fica fora do anel; se comprar logo após a troca, o closer anterior só fica com o crédito se o novo ainda não tiver feito contato registrado (dono, 24/09/2026; COB-C6 C-03). O regulamento de carteira de 2025 (férias, falta, troca pedida pelo cliente, comprador que muda de empresa) complementa onde não contradiz — Parte 4.2 (COB-C4 C11). *Divergência histórica:* o regulamento de 2025 dava 12 meses para a lista Sicoob e para empresas ativadas pelo vendedor; vale a DD-41 e a RN-03 (6 meses) (COB-C6 C-01). Vendedor desligado: a carteira é redistribuída em até 48 h (RN-19; COB-C5 PL-05). Presentes a clientes (prática de 2025, planilha com baixa de estoque): decisão pendente — ver Parte 10.2; se continuar, o registro vai ao Singu (contato) e ao Estoki (baixa) (COB-C6 B-14). Antes de ligar, carregar o histórico de compras por CNPJ a partir do Champions (não do Bitrix), senão o rodízio tira cliente ativo do closer (plano-D42, carga em produção que o dono aprova). | Champions → `pedido.entregue`/`pedido.faturado` → Singu | Campo "Cliente ativado?" | **[PARCIAL]** a porta de entrada no Singu (`registrar_pedido_erp`) **[CONSTRUÍDO, SEM TESTE]**: existe no código e no banco, só para chamada entre sistemas (`Singu_V2/supabase/migrations/20260924153509_rodizio_bloco1_erp_contract.sql:1-77`), e nenhum sistema a chama. Chamada pelo Champions a cada pedido **[A CONSTRUIR]** (nenhuma referência no Champions; V1 A-01). O rodízio já está agendado no Singu (segmentação diária, closer e SDR toda segunda, fim de bloqueios diário: `Singu_V2/supabase/migrations/20260924213115_t213_rodizio_pg_cron_jobs.sql:39-42`), mas não segue a DD-41 (sem as 20 protegidas por 6 meses, sem os avisos de 90/60/30/15 dias e sem o teto de 100 por semana; `git grep` de "protegid" nas migrations do Singu não acha regra de carteira) e não há SDR cadastrado → a ajustar. |

---

## 3.9 Variações da jornada

| Situação | O que muda |
|---|---|
| **Cliente recorrente (2ª venda em diante)** | P16 é automático se o cliente está ativo, sem atraso, dentro do limite e com consulta de até 90 dias; acima do limite ou consulta vencida, o Finance reconsulta (RN-08). HOJE o Champions só pede crédito na 1ª venda. |
| **Cliente novo ou reativado** | 50% de sinal + 50% na entrega; a produção só começa com o sinal confirmado (RN-07). **CONFLITO — ver Parte 10** (30% de entrada no pipeline de crédito do servidor e na regra de 2024). |
| **Crédito reprovado / cliente inadimplente** | Boleto vencido há 15 dias ou mais, ou restrição: só pagamento antecipado até regularizar (RN-09); o pedido não segue para P17 até a condição estar resolvida. |
| **Cancelamento pelo cliente (RN-11)** | Antes da compra ao fornecedor (`compra.criada`): cancela sem custo e o sinal é devolvido. Depois que o material foi comprado: não pode cancelar — o botão "cancelar" some para vendedor e cliente; caso excepcional só com o **coordenador comercial**, e o sinal não volta automaticamente: vira **nota de crédito** do cliente (plano FI-57, adendo de CH-14). Devolver sinal sempre exige aprovação do Financeiro. *Divergência histórica:* o plano antigo CH-68 dava essa decisão a Compras e à diretoria; vale a RN-11 (COB-C5 E1-13, PL-11). Cancelamento antes dos 15 dias da comissão cancela a provisão; depois, estorno total (RN-02). |
| **Pedido cancelado depois de formalizado** (antes da compra — RN-11 — ou por exceção decidida pela Promo) | O Champions registra **em que fase** cancelou e cada setor para o que fazia e devolve ao Champions o **custo já gasto**. **Artes:** cancela a O.S. de criação ou de fechamento e registra horas e arquivos já feitos. **Supply:** cancelamento na importadora só vale depois que ela confirma; se ela já expediu, vira recusa no recebimento ou devolução, com custo no pedido. **Logística:** cancela planejamento, cotação e coleta agendada; a corrida Lalamove só conta como cancelada depois da confirmação dela, e a taxa vai ao pedido. **Estoque:** bloqueia a expedição; o material já recebido volta ao fornecedor ou fica em estoque livre, conforme decidir o comprador. **Gravação:** cancela a ordem que não começou; a que está em andamento para e registra o material consumido e a sobra. **Finance:** cancela NF e boleto, estorna a entrada e cancela pagamentos ainda não feitos; o que já foi pago vira perda registrada (plano DE-21, LO-27, LA-11, ES-21, FA-12, FI-47, SU-21; COB-C5 E2-01, PL-11, E1-10). **[A CONSTRUIR]** (hoje só os eventos `pedido.cancelado`/`pedido.alterado` na Parte 7). |
| **Cliente quer mudar depois da formalização** (quantidade, cor, prazo, endereço) | O orçamento fica **travado** no Gifts. Item já enviado a Compras ou Artes não se edita: o vendedor abre um **pedido de mudança**, que o **Coordenador de Compras** aprova ou recusa. Aprovado, o pedido ganha nova versão (mesmo número) e cada sistema recebe só o que mudou: **quantidade** → a O.S. fechada volta para "correção" com o motivo, a gravação recalcula a tiragem e registra a sobra, o Supply recota, faz ordem complementar ou reduz (com custo de cancelamento parcial) e o frete é recotado; **cor ou arte** → nova rodada no Design; **prazo** → prazos e faixas de entrega recalculados; **endereço, volumes ou peso** → frete recotado e vendedor avisado (plano CH-07/CH-14, GI-10, SU-07, DE-22, LO-28, FA-13; COB-C5 E1-12, E2-01, PL-11). **[A CONSTRUIR]** |
| **Produto em falta depois da compra** (sem estoque na importadora, descontinuado) | O Supply avisa o vendedor com alternativas e prazo; o vendedor decide com o cliente (trocar produto ou cor, esperar ou cancelar o item) e a ordem fica "aguardando decisão". Pedido que deu erro de envio é consultado na importadora antes de mandar de novo, para não duplicar (plano SU-17/SU-39, CH-78; COB-C5 E1-10). **[A CONSTRUIR]** |
| **Produto sem grupo de produção** | O pedido não trava: o produto entra como "Pronta-entrega liso – a confirmar" e o comprador é avisado (plano F-30; COB-C5 PL-11). |
| **Tipo de pedido** | Padrão, evento, urgente, amostra ou reposição (V5-33). **Prazo curto / urgente:** precisa de autorização da direção (regra 2024); entra nas filas "Urgente" do Design, Estoki e Fast. **Evento** tem data própria; abaixo do prazo mínimo, o vendedor consulta Compras antes de prometer. |
| **Amostra** | Só com aprovação do Diretor. Alguns fornecedores limitam (ex.: SPOT vende amostra com desconto para mostruário, 1 peça por referência e cor, numa única compra por ano — regra do fornecedor, não da Promo; V5-35, COB-C3 C13). Segue Compras → Logística → Expedição sem gravação (ou com). Sistema dono: Champions (pedido de amostra) — **[A CONSTRUIR]** (Estoki não tem amostras comerciais). |
| **Pedido pelo portal Sicoob** | Cooperativa compra no site Brindes Sicoob V2; o pedido deve entrar no Champions como pedido do vendedor da carteira e seguir a mesma jornada a partir de P14 (DD-19). Hoje o portal faz orçamento, aprovação, arte, parcelas e NF por conta própria e não entrega a nenhum sistema. **Venda à ordem** (duas notas de duas empresas do grupo para o mesmo pedido): **CONFLITO — ver Parte 10** (plano-D19 diz que não existe modo triangular). |
| **Entrega em várias filiais** | Regra antiga plano-D6 (Negócio Distribuído) — **o dono mandou descartar**. |
| **Retirada pelo cliente (FOB)** | P35–P38 viram "agendar retirada" no Estoki/Loggi; documento fiscal e liberação do BOX continuam. Retirada em transportadora exige carta de autorização. O Estoki registra quem retirou (nome, documento e assinatura ou foto); a retirada vale como **entrega**: abre o pós-venda e, no modo "remessa + venda após a entrega", dispara a NF de venda e conta o prazo do boleto. A comissão não depende da retirada (RN-02; o plano ES-20 dizia o contrário — divergência histórica) (COB-C5 E2-11). |
| **Pedido incompleto na hora de despachar** | A Gestão Administrativa, junto com o Financeiro (áudio `Fluxos de Trabalho PromoBrindes.wav`, 04:53; C7-C, v1.5), decide entre mandar parcial (exige a marcação "faturar parcial" no pedido, plano-D17) ou esperar completar; o material espera na prateleira de pendências. O boleto conta da entrega total, salvo faturamento parcial marcado (V5-16). **Quem autoriza o envio parcial:** o plano ES-13 dá ao vendedor (pede no Champions, porque fala com o cliente); a regra de 2024 (V5-16) dá à Gestão Administrativa. Recomendação: o vendedor pede e a Gestão Administrativa aprova — decisão pendente — ver Parte 10.2 (COB-C5 E2-12). |
| **Cliente exige valor máximo por nota** | O Faturamento divide em várias notas, com itens inteiros; o cliente valida o espelho antes (V5-16). |
| **Material pronta-entrega sem gravação (só manuseio ou nem isso)** | Pula P31–P32; vai da triagem direto ao manuseio ou à expedição. |
| **Gravação perdeu peças acima da sobra comprada (+2% ou +3%)** | Até 2% é aceito; acima, **o gravador responsável (interno ou terceiro) repõe as peças ou abate do valor** (RN-13). A compra extra pelo Supply só acontece com esse custo cobrado de quem errou; volta para P26. Na gravação interna, a perda acima de 2% é refeita com material do estoque e o custo fica com a gravação; na terceirizada, o valor é abatido da ordem (plano FA-06). **A sobra de +2% (+3% em vidro e porcelana) vale também quando a gravação é externa (DD-44)**; o pedido da gravadora LTP de 15–20% a mais foi recusado. Se a RN-13 (perda acima de 2%) vale para a gravadora externa: DD-50, pendente (recomendação: sim). Quando o próprio fornecedor grava, valem também as regras dele (ex.: a SPOT avisa que a quantidade gravada pode variar até 3%) — a compra segue a DD-44 (COB-C3 C09). |
| **Máquina parada ou fila da gravação estourada** | O supervisor da gravação marca quantas peças faltam e manda esse saldo para uma gravadora externa: o Supply abre a compra do serviço (com a sobra da DD-44), o Loggi coleta e o Champions avisa o novo prazo ao vendedor. A ordem interna fecha com o que já foi gravado. Máquina em manutenção (patrimônio no Finance) sai da agenda até voltar (plano FA-03, FA-14; COB-C5 E2-08). **[A CONSTRUIR]** |
| **Reentrega (RN-14)** | Paga quem errou: cliente (endereço ou recusa), Promo (cadastro), transportadora (falha). O Loggi registra o motivo e o responsável e agenda o retorno ou a nova entrega com o custo lançado contra ele; na volta, o Estoki confere embalagem e produto e decide o destino — reexpedir, estoque ou descarte (retorno da transportadora); reposição ao cliente, estoque ou devolução ao fornecedor (devolução de venda); o Finance acerta a nota e o custo (plano LO-33, ES-22, ES-23, FI-55; COB-C5 E2-10). |
| **Peça chega do fornecedor com defeito (conserto interno)** | Fica no **Estoki**, dentro da triagem (P29), não na gravação: consertável aqui, troca pelo fornecedor ou perda; no máximo 2 rodadas de conserto, com teste; a peça consertada volta para a triagem; sem conserto vira OCF (plano 21 §3c; COB-C5 PL-03; detalhe em P29). |
| **Entrada por aéreo ou importação direta** | **Aéreo com "retira":** a carga fica no terminal do aeroporto; a Logística agenda a retirada levando a minuta, e o frete "a pagar" entra no P41. **Importação direta (marítima):** existiu em 2024, mas não tem passo nem sistema no desenho; variação a desenhar com o setor de Importação (Parte 4.15) (COB-C3 D15). **[A CONSTRUIR]** |
| **Fornecedor com condição de pagamento própria** | Regra geral (DD-43): o Finance paga, o Supply pede; fabricado 50/50 — sinal de até 50% e saldo só depois da triagem aprovada (RN-21); saldo retido com OCF aberta. **Importadoras seguem a condição delas** (XBZ e SPOT: pagamento integral antes; a XBZ só separa depois do pagamento). Sem teto de valor; autoriza até R$ 5.000 o analista financeiro e, acima, só a coordenadora financeira. Fornecedor que exige pagamento da mesma empresa que comprou (ex.: SPOT): o Finance paga por ela. **RD Bonés** por fatura mensal: DD-49, pendente (recomendação: manter como exceção). 2º pagamento (50%) do fabricado: **depois da triagem aprovada no Estoki** (DD-48, decidida pelo dono em 06/12/2026). O comprovante vai ao fornecedor pelo **Compras (Supply)**, uma vez só, pelo Zapp (fontes/REGRAS-PAGAMENTO-FORNECEDOR.md A3–A9, B6). |
| **Defeito depois da entrega (RN-26)** | Caso a caso pelo gestor comercial, sempre com fotos; vira alteração do pedido ou nota de crédito. Efeito na comissão: pendente (DD-127; C7, v1.5). |
| **Insumos internos (não revenda)** | Suprimentos internos e patrimônio são controlados no **Finance** (RN-32); compra e reposição passam pelo **Supply** como solicitação interna; o Estoki é só produto para venda. Sem par no Compras 2.0 do Bitrix (SPA 1370 Suprimentos). **[A CONSTRUIR]** |

## 3.10 Linha do tempo em dias (referência)

Prazo padrão de entrega combinado com o cliente: **21 a 30 dias** (regra comercial de 2024; o n8n usa 15 dias — pergunta Q24, pendente; os demais valores antigos guardados no n8n — pedido mínimo, markup, frete grátis — não valem como regra, COB-C5 E1-25). Distribuição de referência para um item pronta-entrega liso gravado na Fast (prazos internos citados nos planos; **NÃO VERIFICADO** como medição real):

**Prazo praticado (planilha de OC, jul/2024 e mar–jun/2025; C9-B-06):** da venda à entrega marcada na OC, mediana de 15–16 dias corridos (11–12 úteis); só 30% dos itens tinham 21 dias ou mais. Gravadora externa: mediana de 3 dias úteis do envio à retirada; 90% em até 10. A data é a entrega **marcada** na OC, não a confirmada. A prática fica mais perto dos 15 dias do n8n que dos 21–30 da regra de 2024: é dado para o dono decidir a Q24, não muda a regra sozinho. (C9, v1.6)

| Dia | Passos |
|---|---|
| Dia 0 | P13 aprovação → P14 pedido → P15 dados |
| Dia 0–Dia 1 | P16 crédito (aprovação do Finance em até 2 h úteis, RN-16) → P17 formalização → P18 itens → P19 data-limite de despacho definida pela Logística |
| Dia 1–Dia 2 | P20 fechamento da O.S. (fila Programado/Urgente/Diário; o SLA de 8 h é do layout, P08) ∥ P21–P23 cotação (até 8 h úteis, RN-16), compra e pagamento ao fornecedor (importadora: integral antes, pela condição dela; fabricado: sinal de até 50% — DD-43). Na XBZ a separação só começa depois do pagamento, então esse pedido de pagamento é urgente no Finance (COB-C3 C05) |
| Dia 2–Dia 5 | P24–P27 separação no fornecedor, coleta (XBZ Cambuci via Lalamove no mesmo dia, se o motorista já estiver cadastrado como portador no portal da XBZ — regra da XBZ desde 23/11/2026, COB-C3 C06; transportadora 2–5 dias). Na SPOT, o liso pedido no site até 16h e liberado pelo financeiro dela sai no dia útil seguinte (Grande SP); a gravação feita pela SPOT conta da aprovação da arte (48 h só se pedida na compra até 15h; demais, 3 a 10 dias por técnica e quantidade) (COB-C3 C02) |
| Dia 5–Dia 6 | P28 recebimento (chegada < 30 min, conferência < 1 h, divergência < 4 h — plano Estoki; permanência máxima no recebimento 4 h, plano-D51) → P29 triagem (8 h) → P30 armazenagem; no **fabricado**, o saldo de 50% ao fornecedor só é pago depois da triagem aprovada (RN-21, DD-43; DD-48, decidida pelo dono em 06/12/2026) |
| Dia 6–Dia 12 | P31–P33 gravação e manuseio (fila por técnica; laser 24 h, manuseio 8 h, plano-D51). As 24 h do laser são a meta de fila da Fast por lote, **não** o prazo ao cliente: o prazo de gravação mostrado no orçamento vem do cadastro da técnica no Gifts (`tempo_producao_dias`, dias úteis: laser UV/CO2 3; a maioria 5; decalque e emborrachado 10; heat transfer 15) e cresce com a quantidade nas tabelas de preço (ex.: laser plano de 2 a 15 dias); os documentos não batem entre si e são cadastro, não medição — o Fast deve devolver o tempo real por técnica (COB-C5 GS-15, COB-C3 E-03) |
| Dia 12–Dia 13 | P34 romaneio → P35 frete → P36 documento fiscal de saída → P37 despacho (expedição 24 h, plano-D51) |
| Dia 13–Dia 21 | P38–P39 transporte e entrega |
| Entrega + até 3 dias | P42 pós-venda → NF de venda e boleto (modo "remessa + venda após a entrega", plano-D16) |
| Entrega completa + 13 dias | Aviso do boleto ao cliente e ao vendedor da carteira, pelo Zapp (DD-42) |
| Entrega completa + 14 dias | P40 vencimento do boleto à vista (RN-10); aviso no dia do vencimento e, se não pago, em atraso (DD-42); até 3x só acima de R$ 5.000; cliente novo paga 50% antes da produção e 50% na entrega (RN-07) |

**Prazos máximos decididos pelo dono (RN-16, horas úteis):** lead 1 h · cotação de Compras 8 h · layout do Design 8 h · aprovação do Finance 2 h. Estourou → alerta ao gestor da área e "Atrasado" na linha do tempo do pedido.

**Avisos fixos da semana (DD-42 — o Finance gera, o Zapp entrega):** toda **segunda às 07h**, a lista das contas a receber e a pagar da semana; uma vez por semana, o relatório **"entregue sem faturamento"** (pedidos entregues ainda sem NF de venda). HOJE: **[A CONSTRUIR]**.

**Régua de prazo de toda tarefa** (desenho do dono, `Bitrix24\Projeto Bitrix 2026\00 - Prazos de Tarefas.xlsx`; V6 A-13): **prestes a vencer** (2 dias antes) → **hoje** → **vencido** (+1 dia, avisa o coordenador) → **atrasado** (+2, coordenador e diretor) → **risco iminente** (+3, coordenador e diretor). Vale para os cartões de todos os sistemas. HOJE: **[A CONSTRUIR]**.

---

## 3.11 Mapa por passo (v1.3): o que o legado faz hoje, o que o alvo faz, os cartões e os riscos

**Para que serve.** Esta seção junta, passo a passo (P01 a P45, mais o P32b), tudo o que foi descoberto em 06/12/2026 sobre **quem executa o passo hoje fora dos sistemas novos** (robôs do Bitrix24 e fluxos do n8n), **o que o sistema novo vai automatizar** (robô por coluna de kanban, travas, tarefa criada e aviso pelo Zapp — DD-88), **qual cartão do plano de replicação constrói isso** (RB-nnn, ondas 0–8) e **que falha de arquitetura ameaça o passo** (FA-nn). A seção 3.12 traz as regras escondidas do Bitrix que cada passo herda (texto pronto do E11).

**Como ler (cabeçalhos fixos em todos os passos, nesta ordem):** (1) *Fluxos n8n que executam o passo hoje* — tabela com fluxo e id, se está ativo, o que faz, o defeito com evidência, o herdeiro e o cartão RB; (2) *Bitrix24 — robôs de etapa lidos na tela em 06/12/2026* — uma linha por etapa (às vezes um grupo de etapas iguais), com o modelo de etapa e, entre colchetes, BizProc apagado, chamada ao n8n (endereço mascarado), item desligado ou correção do que se dizia antes; (3) *Alvo — robôs por coluna e travas*; (4) *Alvo — tarefa criada, quem recebe, sistema e Zapp*; (5) *Cartões do plano de replicação*; (6) *Riscos da arquitetura*. Textos longos foram encurtados com "…"; o texto inteiro, linha a linha e com a fonte original, está no arquivo citado em "fonte completa" (pasta `fontes/e13/`, publicada em `fontes/`).

**Fontes (todas de 06/12/2026, só leitura):** fluxos n8n — `fontes/n8n/N8N-N1.md` a `N8N-N5.md` (305 fluxos lidos nó a nó), extraídos por passo em `fontes/e13/n8n-A.md` (N1+N2) e `fontes/e13/n8n-B.md` (N3+N4+N5); robôs do Bitrix — `fontes/bx2/ROBOS/*.md` e `fontes/bx2/VALIDACAO-TELAS.md`, extraídos em `fontes/e13/bitrix-robos.md`; alvo — `anexos/AUTOMACAO-POR-ETAPA.md` e `anexos/TAREFAS-KANBAN-CALENDARIO.md`, extraídos em `fontes/e13/automacao-tarefas.md`; cartões — `anexos/PLANO-REPLICACAO-BITRIX.md`, extraídos em `fontes/e13/plano-rb.md`; falhas — `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md`, extraídas em `fontes/e13/falhas-fa.md`. O script que monta esta seção a partir dessas extrações é `gera_311.py` (script; não publicado — na pasta de trabalho `~/projetos/_tmp/claude/manual/validacao/e13/`).

**Cuidados de leitura.**
- **Ligação ao passo deduzida:** o anexo de falhas não cita passos — toda ligação FA → passo é deduzida pelo assunto; nos cartões, 194 das 243 ligações RB → passo também são deduzidas (o cartão não cita o passo), marcadas "(deduzido)" na fonte completa.
- **Contagens:** 190 linhas de fluxo n8n ligadas a passos (103 do N1/N2, 87 do N3–N5; alguns fluxos foram lidos em mais de um relatório, `N8N-N5.md:451`); fora da jornada, 67 no N1/N2 e 73 no N3–N5, listados nas fontes; 151 linhas de robô do Bitrix (241 modelos de etapa e robôs simples na jornada; 1 modelo e 8 robôs simples fora dela); 269 linhas de robô-alvo por coluna (122 robôs no catálogo do anexo; um robô de faixa aparece em vários passos); 57 linhas de tarefa; 150 dos 224 cartões RB da v1.2 caem em algum passo (os RB-225..RB-228 da v1.3, total 228, não foram recontados por passo; os outros 74 são fundação, pessoas, TI, cadastros, corte e prova — Parte 9); 36 dos 56 FA caem em algum passo (20 são só transversais — Parte 9).
- **Marca de cada linha:** as marcas [CONSTRUÍDO] … [DEFEITO] dentro das linhas são as dos anexos de origem. **Nada desta seção muda a marca do passo** no índice da 3.0 (o placar está na Parte 9.2).
- **Nenhum segredo copiado:** endereços de webhook e chaves aparecem como `<mascarado>`; o que existe é só "segredo escrito no nó X".

### 3.11.0 Achados que valem para a jornada inteira (06/12/2026)

**Bitrix24 — leitura das telas de automação** (`fontes/bx2/ROBOS/ROBOS-RESUMO.md`; `fontes/bx2/VALIDACAO-TELAS.md`; consolidado em `fontes/e13/bitrix-robos.md` "Correções gerais"):

| # | O que se dizia antes | O que a tela mostra | Fonte |
|---|---|---|---|
| B-01 | "Os robôs de etapa não saem pela API"; só 4 confirmados ao vivo | Todos lidos pela tela: 458 funis, 457 lidos, 3.227 etapas, **246 etapas com automação** (230 modelos editados no Criador + 16 etapas com robô simples) em 107 funis; 350 funis sem nada | `ROBOS-RESUMO.md` §1 |
| B-02 | "0 gatilhos" | Confirmado: o bloco de gatilhos está vazio nos 457 funis | `ROBOS-RESUMO.md` §2 item 4 |
| B-03 | Cadeias "robô cria cartão → BizProc preenche" ligadas | **54 BizProc chamados por robô estão apagados** (181 chamadas em 61 modelos). O cartão seguinte nasce, mas sem produtos, campos e vínculos — a cadeia do pedido está quebrada já no 2º passo | `ROBOS-RESUMO.md` §2 item 1 e §4 |
| B-04 | 4852 "Prazo e Cobrança" seria o follow-up de 4/24/48 h | É o prazo de **montar** o orçamento; manual; **nenhum robô o chama** (corrigido no texto da Fase 1) | `ROBOS-RESUMO.md` §2 item 2 |
| B-05 | 21 chamadas ao n8n em 20 BizProc | Mais **118 chamadas dentro dos robôs** (80 n8n de produção, 21 no 2º endereço de webhook, 17 no endereço de **teste**); das 17 de teste, 5 já desligadas e **12 ativas em 9 modelos**, entre elas a emissão da NF de venda (modelo 1202) | `ROBOS-RESUMO.md` §2 item 3; `fontes/e13/bitrix-robos.md` Correções nº 8 |
| B-06 | Robôs de aplicativo de Inteligência e RH ligados | 6 robôs usam aplicativo **removido** (1316, 1320 ×2, 1324, 1550, 1806): não rodam | `ROBOS-RESUMO.md` §2 item 5 |
| B-07 | "Robôs de Artes criam a tarefa Revisão de Layout" | **Só 1 robô cria tarefa** (1478 Triagem: "Executar Triagem"); as outras pendências são aprovações (1270/1272) e revisão (1534) | `ROBOS-RESUMO.md` §2 item 6 |
| B-08 | Pagamento acima de R$ 3.000 aprovado pelo Coord. de Tecnologia e Processos | O robô existe (1270/1272), mas **está revogado pela DD-43**: até R$ 5.000 aprova o analista financeiro, acima só a coordenadora financeira, sem teto | `fontes/e13/bitrix-robos.md` Correções nº 11 |
| B-09 | Os quatro caminhos do produto têm robô de compra | Na compra 2.0 **só o pronta-entrega liso** tem robô (SPAs 2212, 2216, 2226); fabricado liso, fabricado personalizado e gravação externa/interna não têm robô depois da solicitação; a etapa «Aprovação \| Peça Piloto» dos fabricados também não (a DD-39 não tem automação no Bitrix) | `ROBOS-2212.md:88-99`; `ROBOS-2216.md:121-132` |
| B-10 | O ganho do negócio cria NF, Itens, Planejamento e Negócio Distribuído | No modelo 736 a criação de Itens 2054, Planejamento 1452 e Negócio Distribuído 2274 fica dentro do bloco «TIPO DE ENTREGA», **marcado como desligado** (o 4362 tem o mesmo); se o Bitrix pula o bloco, hoje o ganho só cria a NF 1474 — NÃO VERIFICADO em execução | `fontes/e13/bitrix-robos.md` Correções nº 18 |
| B-11 | +2% só nos BizProc 4518/4548/4604/4630 | O robô 1844 da SPA de compra antiga 1998 também calcula +2% com arredondamento para cima | `ROBOS-1998.md:15-22` |
| B-12 | — | Defeitos: o 4074 (Hot Stamping) move o cartão da Tampografia (1308); o robô de teste 1846 ainda cria cartões de cotação de teste; o 2208 (desmembrar pedidos) lê a compra antiga 1186; o 2016 manda texto de Artes na cotação; o 1206 diz "24 horas" e espera 4 h | `ROBOS-1312.md:62-67`; `ROBOS-1998.md:26-51`; `ROBOS-1478.md:54-58` |
| B-13 | — | A data-limite de despacho (P19) só aparece no modelo 2284 («Pré-Selecionada» da SPA 1452) | `fontes/e13/bitrix-robos.md` §P19 |
| B-14 | Automação habilitada em todas as SPAs | SPA 2280 "Automações \| Execuções": automação desligada | `ROBOS-RESUMO.md` §2 item 7 e §5 |
| B-15 | — | 17 itens desligados dentro dos modelos (13 ações + blocos), entre eles «Mensagem de Whatsapp» (1102), webhooks de saída (2208, 3300, 3614, 3706, 4086, 4088) e «TIPO DE NOTA?» (1242) | `ROBOS-RESUMO.md` §2 item 8 |

Regra para o sistema novo (vale o dono): o Bitrix é **especificação**, não sistema a consertar ("não consertar legado — replicar melhorado"); os cartões do Bitrix são de teste; as SPAs antiga e 2.0 da mesma área somam numa herança só (`anexos/PLANO-REPLICACAO-BITRIX.md` §2.1).

**n8n — padrões de defeito dos 305 fluxos** (305 = 137 ativos, 117 desligados, 51 arquivados; `fontes/n8n/N8N-N5.md:141`; consolidado em `fontes/e13/n8n-A.md` e `n8n-B.md`, seções "Números e achados gerais"):

| # | Padrão | Exemplos (passo) | Fonte |
|---|---|---|---|
| N-01 | Webhook sem assinatura nem senha (qualquer um que saiba o endereço dispara) | todos os 40 gatilhos de webhook do N1; os 51 fluxos com webhook do N2 (37 ativos); 16 da faixa 238–305; `Cancelar Corrida Lalamove`, `Cancelar Pedido SPOT/XBZ` (P22, P27) | `N8N-N1.md:246`; `N8N-N2.md:218`; `N8N-N4.md:183`; `N8N-N5.md:39-42` |
| N-02 | "Aprova" qualquer chamada | `webhook - asaas` (P40) e `teste sicoob`, ativos, respondem "APPROVED" e descartam o aviso | `N8N-N3.md:18`; `N8N-N4.md:18` |
| N-03 | Falso sucesso | `Cancelar Corrida Lalamove` (P27) trata 409/401/500 como cancelado; `Cancelar Pedido XBZ` (P22) aceita 200 sem status "CANCELADO" | `N8N-N5.md:14-15` |
| N-04 | Atualização sem filtro | `PIX - Validacao` (P23, ativo): validar uma chave PIX valida **todas**, inclusive as bloqueadas | `N8N-N3.md:10`, `:74` |
| N-05 | Apagar em vez de marcar | `Nfe Cancelamento` (P36, arquivado) apaga a NF do banco | `N8N-N3.md:55` |
| N-06 | Segredo escrito no nó (só o tipo citado) | 70 dos 85 do N1, ~70 do N2, 44 dos 67 da faixa 171–237; chave de acesso total do Supabase da VPS no N1-40; credenciais das 3 contas Bling (N1-60); senha da Rodonaves; a mesma chave de **produção** da Lalamove em 9 fluxos (6 ativos) | `N8N-N1.md:18`, `:218`, `:231`; `N8N-N3.md:9`, `:219` |
| N-07 | Endereço de teste/homologação em produção | cotação Lalamove no sandbox (N2-96); Jamef em homologação (N2-94, `Painel Cotação Sync`) | `N8N-N2.md:33-35`; `N8N-N3.md:71` |
| N-08 | Dinheiro sem trava | N1-3 paga na chave digitada e nunca consulta a marca de pagamento; N1-49 marca PAGO por endereço aberto; N2-125/126 mandam o mesmo comprovante por dois caminhos; N2-131 "confirma" a chave PIX pelo WhatsApp | `N8N-N1.md:28`, `:172-174`; `N8N-N2.md:147-148` |
| N-09 | Mês/ano fixos no código (param na virada) | `Sync Contas a Pagar` (P23) já não lê dezembro; N1-22; N2-150 | `N8N-N3.md:15`; `N8N-N1.md:47`; `N8N-N2.md:89` |
| N-10 | Gravação no lugar errado | N1-76 apaga o campo na SPA 2018 em vez da 2212; N2-137 grava na SPA 206 em vez da 2006; N2-128 grava o erro no cartão 0 | `N8N-N1.md:101`; `N8N-N2.md:67`, `:76` |
| N-11 | IA chamada fora do Fator X (contra RN-28/RN-29, plano-D27) | prospecção, workers de conversa, importação de contatos (P01, P03, P05) | `N8N-N1.md:178`; `N8N-N2.md:156`; `N8N-N3.md:125` |
| N-12 | Aviso pelo chat do Bitrix com destinatário fixo no código (contra DD-42) | NF, atraso de entrega, premiação | `N8N-N1.md:180`; `N8N-N2.md:154` |
| N-13 | Contra decisão do dono, ainda ativos | Negócio Distribuído (DD-06); rodízio anual por lista (DD-41); atraso em dias corridos; proposta 15 × 7 dias (RN-05); premiação diária | `N8N-N2.md:17`, `:152-153`; `N8N-N3.md:117-134`; `N8N-N4.md:133-142` |
| N-14 | Mexidos depois do congelamento de 30/11 (DD-24) | N1-22 (01/12), N2-164 (05/12), N2-96/100/118 (02–04/12) | `N8N-N1.md:176`; `N8N-N2.md:35-103` |
| N-15 | Versão em execução diferente do rascunho salvo | 10 ativos no anexo do N3; 7 na faixa do N4; `SPOT - ATUALIZAÇÃO PREÇOS` roda 24×/dia, acima do teto de 22 da SPOT | `N8N-N3.md:239`, `:262`; `N8N-N4.md:9` |
| N-16 | Informação saindo do sistema (contra a regra "nada sai") | o alerta do Sentinela torna o PDF público "a quem tiver o link" | `N8N-N3.md:126`, `:252` |
| N-17 | Numeração: o N1 conta os 305 e o N2 só os não arquivados; as posições 71–85 da lista de não arquivados não estão no N1 nem no N2 — foram lidas no N5 | `Cancelar Corrida Lalamove`, `Cancelar Pedido SPOT`, `Cancelar Pedido XBZ`, `Captação de lead - Linkedin` | `N8N-N2.md:3-5`; `N8N-N5.md:39-42` |
| N-18 | Erro no plano: a faixa "NF (N2-114, 160–164)" do §9 inclui o N2-163, que é o Normalizador do Singu | — | `anexos/PLANO-REPLICACAO-BITRIX.md` §9 |
| N-19 | Fluxos sem cartão no plano | 18 do N1/N2 e 25 do N3–N5 (15 da premiação de vendas, P44; `Cancelar Pedido SPOT/XBZ`; protótipo do Banco Inter; importação de contatos, P03; 4 de contas a receber, P40) — NÃO VERIFICADO se outro cartão cobre | `fontes/e13/n8n-A.md`; `fontes/e13/n8n-B.md` |

**Alvo — motor de robôs e tarefas** (`anexos/AUTOMACAO-POR-ETAPA.md` §1–§4; `anexos/TAREFAS-KANBAN-CALENDARIO.md` §0–§3; consolidado em `fontes/e13/automacao-tarefas.md` "Regras e travas transversais"): um motor de robôs por etapa dentro do repositório `promo-tarefas` (DEC-01), com gatilhos, ações, regra editável por admin, fila com reprocessamento, idempotência e registro (RN-36); **travas que nunca são puladas** em dinheiro, NF, cancelamento e dados de cliente; **122 robôs** no catálogo e **31 regras gatilho → tarefa**; tarefa aparece no sistema do time e em "Minhas tarefas" do Zapp (aprovações ficam travadas no Zapp com "Abrir no sistema"); toques manuais por pedido estimados de ~158 para ~37 (−77%, estimativa do anexo). Divergências achadas na extração (para a Parte 10): (a) o evento Lux → Singu tem dois nomes (`empresa.icp_captada` no anexo de automação × `empresa.icp_encontrada` no P01); (b) a regra 30 está marcada P39→P42 no anexo de tarefas, mas o robô que envia a NF de venda e o boleto está em P40; (c) a alçada aparece como "analista **ou** coordenadora até R$ 5.000" em `anexos/AUTOMACAO-POR-ETAPA.md:198` e como "analista; acima só a coordenadora" na regra 1 — a DD-43 diz "até R$ 5.000 o analista financeiro, acima só a coordenadora financeira"; (d) a comissão (P44) não tem robô nem regra numerada (só a fila 32–41); (e) o P32b não tem regra de tarefa.


### 3.11.01 P01 — Achar e cadastrar a empresa (ICP)

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P01 (linha 7); `fontes/e13/n8n-B.md` §P01 (linha 12)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-2 · [1.1] Fluxo buscador - processa conversa (`z5G4DSjxjlul4tXU`) | ativo | Lê a conversa inteira do WhatsApp no banco da Evolution e a IA devolve nome do cliente e da empresa (captação pela conversa, "P01-b"). | Dois nós soltos de teste; um deles («busca contato2») tem token de webhook do Bitrix escrito no nó. | Zapp (conversa) + Fator X (IA) + Singu (cadastro) | RB-031 (cita N1-2) | `fontes/n8n/N8N-N1.md:27` |
| N1-4 · [1] Fluxo Buscador - identifica nomes (`YGCOrB4cOEZH1iSc`) | inativo | Laço a cada 2 h: um contato não lido por vez; chama a busca por nome e o fluxo N1-2; se a IA achou nome/empresa chama o N1-9 (cadastra no Bitrix) e marca como lido. | Um nó grava um id de contato fixo no código. | Zapp + Fator X → Singu | RB-031 (função; o cartão cita N1-2, 6, 7, 9, não este) | `fontes/n8n/N8N-N1.md:29` |
| N1-5 · [1] Fluxo Buscador - identifica nomes copy (`m22Y5xYFtfVw3RWM`) | inativo | Versão maior do N1-4: procura também a conversa na tabela Chat da Evolution, corrige o telefone pelo 9º dígito e trata 4 casos antes de cadastrar. | Duplicado do N1-4 (lista de duplicados, `fontes/n8n/N8N-N1.md:253`). | Zapp + Fator X → Singu | RB-031 (função; o plano não cita este fluxo) | `fontes/n8n/N8N-N1.md:30` |
| N1-6 · [2] Fluxo Buscador - registra (`BZ4Vty0a6podtFnG`) | ativo | Busca/cria contato e empresa no Bitrix (contato sem nome entra como "nome não identificado") e anota em planilha. | QUEBRADO: o gatilho não está ligado a nenhum nó e os nós usam dados de nós "busca conversa" e "IA" que não existem neste fluxo; token Bitrix em 10 nós. | Singu (desligar no n8n) | RB-031 (cita N1-6) | `fontes/n8n/N8N-N1.md:31` |
| N1-7 · [3.1] Worker - Acha empresa com mesmo nome (`RVR1OprHeJ6pEZfx`) | ativo | IA (OpenAI) tira os 2 nomes principais e escolhe a empresa parecida num espelho de teste; devolve o id do Bitrix ou "não encontrado". | Duplicidade decidida por IA pelo nome, sem CNPJ; nó solto que apaga empresas duplicadas na tabela; IA chamada fora do Fator X (C7). | Singu (motor de duplicados) + Fator X | RB-031 (cita N1-7) | `fontes/n8n/N8N-N1.md:32` |
| N1-9 · [3] Fluxo Buscador - Cadastra cliente e empresa (`eL8YlBVX6Ws8dTMe`) | ativo | Procura a empresa no Bitrix pelo nome; se não acha, pergunta ao N1-7; se ainda não acha, cria a empresa (tipo cliente) e o contato (telefone buscado em 5 formatos). | Cria empresa só com o nome dito na conversa, sem CNPJ (C6); token Bitrix em 8 nós. | Singu | RB-031 (cita N1-9) | `fontes/n8n/N8N-N1.md:34` |
| N1-34 · 🔄 Atualizar Dados Empresas CNPJJá — Singu (`zfnFMxHadmaVbTyU`) | inativo | A cada 2 h pega empresas pendentes no Singu, valida o CNPJ, consulta o CNPJá e grava dados da Receita, endereço, telefones, e-mails e CNAEs; marca "normalizada". | Apaga endereço duplicado; chaves do Supabase do Singu, do CNPJá e do Sintegra escritas no nó «⚙️ Credenciais»; está desligado e o Singu não chama o CNPJá sozinho. | n8n motor → Singu | RB-051 (função; o cartão cita N1-44..46, 68, 36) | `fontes/n8n/N8N-N1.md:59` |
| N1-36 · Atualiza registro Bitrix com imagem (`AVbpizeRsocL6q8I`) | ativo | Se veio CNPJ chama o fluxo de CNPJá; baixa o logo achado fora, sobe no Drive do Bitrix e grava como logo da empresa. | Nenhum defeito de lógica apontado; token Bitrix em 2 nós. | Singu (logo da empresa, DD-38) | RB-051 (cita N1-36) | `fontes/n8n/N8N-N1.md:61` |
| N1-43 · Automação bitrix/planilhas - fornecedores (`0ZBzxclsifUm69hD`) | ativo | Para cada site de uma planilha, raspa (Apify) Instagram/Facebook/LinkedIn/site, a IA (Gemini) extrai CNPJ, telefones, redes e logo; sem nome parecido, cria a empresa como fornecedor no Bitrix. | Token do Apify escrito na URL de 7 nós; IA chamada fora do Fator X (C7); cria empresa no Bitrix, não no Singu (C6). | Lux (descobre) → Singu | RB-153 (cita N1-43) | `fontes/n8n/N8N-N1.md:68` |
| N1-44 · Automatização CNPJá - EMPRESAS(CLIENTES) (`dDJ3DFOIjE0ClNkz`) | ativo | Busca no CNPJá até 1.000 empresas por filtros (CNAE, porte, situação, natureza, capital) e cria no Bitrix como cliente as que não têm igual (nome, telefone ou endereço); 1 por minuto. | Chave do CNPJá escrita no nó «Tratamento dos Dados Webhook»; webhook sem autenticação; cria no Bitrix (C6); editado em 04/11. | Lux → Singu | RB-051 (cita N1-44) | `fontes/n8n/N8N-N1.md:69` |
| N1-45 · Automatização CNPJá - FORNECEDORES (`xCQes9xfiBZLImJ3`) | ativo | Mesmo motor do N1-44 para fornecedores (categoria de fornecedores do Bitrix, lista SPA 1320). | Chave do CNPJá no nó «Tratamento dos Dados Webhook»; nós de teste soltos (um cria contato de exemplo); webhook sem autenticação. | Lux → Singu; homologação no Supply | RB-051 (cita N1-45) | `fontes/n8n/N8N-N1.md:70` |
| N1-46 · Automatização CNPJá - TRANSPORTADORA (`B0aOeyf5oiHgensh`) | ativo | Mesmo motor para transportadoras (lista SPA 1324). | Cadastra a transportadora na categoria dos fornecedores, sem papel próprio (C11, contra DD-03); chave do CNPJá no nó; webhook sem autenticação. | Lux → Singu (rotas no Loggi) | RB-051 (cita N1-46); RB-155 (papel transportadora) | `fontes/n8n/N8N-N1.md:71` |
| N1-47 · Automatização de CNPJ (`3jlQlyxocmFmWBi1`) | inativo | Primeira versão do N1-44 (lotes de 10–20, procura só pelo nome). | Nós de teste com telefone e endereço fixos; chave do CNPJá no nó; substituído pelo N1-44. | Desligar (função no Singu) | RB-051 (função; o plano não cita este fluxo) | `fontes/n8n/N8N-N1.md:72` |
| N1-82 · 🏢 Cadastrar Empresas via CNPJ Já (`6tTxNL74jnA6pxZD`) | inativo | Formulário: lista de CNPJs ou um CNAE (até 1.000); valida, confere se já existe no Singu, consulta o CNPJá, filtra capital social mínimo e grava no Singu. | Chaves do Supabase do Singu e do CNPJá escritas no nó «⚙️ Credenciais». | n8n motor → Singu (busca por CNAE no Lux) | RB-051 (função; o plano não cita este fluxo) | `fontes/n8n/N8N-N1.md:107` |
| N2-90 · Comparação Planilha Sicoob com Banco Singu (`4GjuJTwl10M1oT9W`) | inativo | Casa os PACs Sicoob do Singu com a planilha oficial (CNPJ → nº coop + PAC + UF → nome) e corrige empresa, endereço, telefones e e-mails. | Apaga o endereço e regrava o da planilha; chave do Supabase do Singu V2 escrita no nó «⚙️ Credenciais». | Singu (DD-68) | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N2.md:29` |
| N2-91 · Comparação Planilha Sicredi com Banco Singu (`P6gdryULwG6tOzVS`) | inativo | Mesmo da N2-90 para o Sicredi, atualizando só o que mudou. | Chave do Supabase do Singu V2 escrita no nó «⚙️ Credenciais». | Singu (DD-68) | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N2.md:30` |
| N2-110 · [DESATIVADO] Busca conversas (`OdDPE7XVvdPlgKYG`) | inativo | A cada 20 s pegava uma conversa não lida, lia o WhatsApp no banco da Evolution, a IA achava nome e empresa e criava empresa e contato no Bitrix. | Cria empresa com o nome achado pela IA; chave da API da Evolution em 4 nós; antecessor do "Fluxo buscador". | Zapp registra a conversa, Singu cadastra (DD-45, DD-72) | RB-031 (função; o cartão cita N1-2, 6, 7, 9) | `fontes/n8n/N8N-N2.md:49` |
| N2-122 · Enriquecer Empresas - Site e Redes Sociais (Firecrawl) (`TXIGuW7DTNVaP0MA`) | inativo | Para empresas do Singu acha o site (busca no Google), raspa (Firecrawl) e grava as redes sociais. | Chaves do Supabase do Singu, Firecrawl e Serper escritas no nó «Configuracoes». | Lux → Singu (DD-46) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-153/RB-157) | `fontes/n8n/N8N-N2.md:61` |
| N2-134 · Extrair fornecedores - instagram (`085vARBUIhnJn9nn`) | inativo | Raspava perfis do Instagram num servidor de terceiro com a sessão logada de uma conta; a IA (Gemini) achava contato e ramo; criava empresa no Bitrix. | Cookie de sessão do Instagram e chave do Gemini escritos nos nós; servidor de terceiro (<mascarado>); IA fora do Fator X. | Lux → Singu (DD-46) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-157) | `fontes/n8n/N8N-N2.md:73` |
| N2-135 · Extrair - Transportadoras (`1RARiRWU7jgi7tcp`) | ativo | Todo dia enche uma fila com páginas de transportadoras pedidas a um servidor de terceiro e processa por sub-fluxo, gravando num Postgres próprio. | Erro todo dia (05/12 e 06/12); servidor de terceiro (<mascarado>) chamado por http sem TLS e sem autenticação. | Singu (dono das transportadoras) com busca no Lux | RB-155 (cita N2-135) | `fontes/n8n/N8N-N2.md:74` |
| N2-157 · Lusha Company Lookalikes - Prospecção Automática (`ToXinkm39hBH816c`) | inativo | Toda segunda usa os melhores clientes como semente na Lusha, acha 25 empresas parecidas com decisores e cria negócio no Bitrix. | Chave da API Lusha nos nós; cria negócio direto no CRM (contra DD-46). | Lux → Singu → Champions | RB-153 (função: Lusha pela API oficial; o plano não cita este fluxo) | `fontes/n8n/N8N-N2.md:96` |
| N2-163 · Normalizador - Endereço, Telefone e E-mail (`a4a4eXQ7A8Tpq9Zs`) | inativo | No Singu formata o CNPJ, normaliza endereços, telefones e e-mails e migra dados dos campos antigos para tabelas próprias (manutenção do cadastro). | Chave do Supabase do Singu V2 escrita no nó «⚙️ Credenciais». | Singu (rotina interna) | sem cartão — NÃO VERIFICADO (o plano agrupa "N2-160–164" em NF, faixa que inclui este fluxo por engano) | `fontes/n8n/N8N-N2.md:102` |
| Lusha Company Lookalikes - Prospecção Automática (`ToXinkm39hBH816c`) | Não | Toda segunda 08h: usa até 30 clientes com site como semente, pede ao Lusha (API oficial) empresas parecidas e decisores, deduplica pelo site e cria negócio "[LOOKALIKE]" no Bitrix | Chave da API Lusha e token do Bitrix escritos no fluxo (N3:178) | Lux (ICP/lookalike) → Singu | RB-153 (pelo papel) | `fontes/n8n/N8N-N3.md:43` |
| My workflow 16 (`1r5dJ15brCNYz5mn`) | Arquivado | Rascunho da "Automatização CNPJá": busca empresas por filtros da Receita no CNPJá, guarda no Redis e cria itens na SPA de empresas do Bitrix | Chave do CNPJá e token do Bitrix escritos, legíveis mesmo arquivado (N3:181; N5:65) | Lux → Singu | RB-051 (pelo papel: o cartão cita a "Automatização CNPJá", da qual este é o rascunho) | `fontes/n8n/N8N-N3.md:46`; `fontes/n8n/N8N-N5.md:65` |
| Processa dados - Linkedin (`FmKbqDhnWGWNusrQ`) | Sim (sub-fluxo) | Para cada perfil achado: pede e-mail e telefone ao LeadContact (cookie de sessão), procura o contato no Bitrix pelo e-mail e cria contato + card na SPA de decisores, ou marca "duplicado" | Depende de cookie de sessão humano guardado em tabela lida com chave pública; deduplicação só por e-mail; chave do banco e token do Bitrix no código (N3:77, :151) | Lux (enriquecer decisor) → Singu (cadastro e dedupe) | RB-153 | `fontes/n8n/N8N-N3.md:77` |
| Prospecção B2B - Principal (`DebKpc40cZZawYJT`) | Não | Pega até 5 empresas pendentes, acha cada uma no painel da Lusha (cookie) e busca pessoas por departamento (padrão Compras, Marketing, RH); chama o sub-fluxo de perfis | Chaves do banco da VPS, Serper, Gemini e LeadContact escritas no nó de configuração; IA chamada direto, fora do Fator X (N3:80, :125, :195) | Lux → Singu; IA pelo Fator X | RB-153 (pelo papel) | `fontes/n8n/N8N-N3.md:80` |
| Prospecção B2B - Sub-Workflow Perfis (`rfpRcrI7ttaikSxb`) | Sim, mas só roda chamado pelo Principal, que está desligado | Por pessoa: e-mail e telefone (LeadContact), busca Google, resumo por IA (Gemini), perfil do LinkedIn por API interna com cookie; deduplica por e-mail, telefone ou nome+empresa e grava na tabela de prospecção | A versão em execução é anterior ao rascunho: sem as 3 tentativas do telefone e com a condição "telefone pronto" invertida (N3:81, :306); IA direto (N3:125) | Lux → Singu; IA pelo Fator X | RB-153 (pelo papel) | `fontes/n8n/N8N-N3.md:81` |
| Refesh Cookie Lusha (`tRym4qWqUTRcFuA1`) | Sim | A cada 20 min (7h–19h, seg–sex) testa o cookie da Lusha guardado no banco; se venceu, avisa no chat do Bitrix para alguém trocar à mão | A prospecção depende de cookie de sessão humano, não da API contratada (N3:89; N5:106) | Lux (Lusha pela API oficial, com chave da empresa) | RB-153 | `fontes/n8n/N8N-N3.md:89` |
| Captação de lead - Linkedin (`ZRnakqmCSpGub7Wu`) | Sim (versão em execução ≠ salva) | Chamado pela SPA de decisores do Bitrix: acha a empresa no painel da Lusha (cookie), traduz cada departamento pedido (mapa de 137 nomes), busca até 20 pessoas por departamento e chama `Processa dados - Linkedin`; departamento vazio vira card de aviso | Cookie vencido → card volta para erro e o vendedor só recebe "Aviso de Instabilidade", sem o motivo; departamento fora do mapa é ignorado em silêncio; webhook sem autenticação; na versão salva o nó do cookie está solto (N5:42, :98) | Lux → Singu | RB-153 (pelo papel: o cartão cita o sub-fluxo `Processa dados - Linkedin`) | `fontes/n8n/N8N-N5.md:42` |

Também tocam o passo (linha completa no passo indicado): N1-68 · Busca dados cadastrais (`h6k3t9tcXuiOoV9B`) → P15.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (2 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P01 (linha 13)):

- Empresas (Clientes) (1316) · 278 Cadastro \| Empresas \| CNPJá · «Filtro \| Seleção» → Robô simples de aplicativo "Request to API (Webhook)": mandaria a empresa para cadastro automático [webhook 2 `<mascarado>`; **não roda**: o aplicativo foi removido; desligado: O robô inteiro está órfão (não roda); correção: Antes: "Inteligência 1316 → n8n". Agora: aplicativo removido, robô não executa] (ROBOS-1316.md:19; VAL:50; RES:33)
- Stakeholders (Empresas) (1328) · 284 Stakeholders \| LinkedIn · «✨ Abra Cadabra» → Modelo 2290 «BUSCAR INFORMAÇÕES»: envia empresa, cargo e departamento para busca de decisores [webhook 2 prod `<mascarado>`; sem BizProc; correção: É o único robô de inteligência comercial que **não** é do aplicativo removido] (ROBOS-1328.md:17-18)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 7; fonte completa: `fontes/e13/automacao-tarefas.md` §P01 (linha 33)):

- Singu V2 · Cadastro e homologação · Entrada: Recebe do Lux (`empresa.icp_captada` #2), do site e manual. Quem: AUTO · Bitrix: funis "Filtro \| Seleção" · Robô: **[A CONSTRUIR]**. **Divergência de nome de evento:** a jornada chama este evento de `empresa.icp_encontrada` (`capitulos/03-JORNADA-DO-PEDIDO.md:147`) · trava: trava-K1 (linha abaixo) (`anexos/AUTOMACAO-POR-ETAPA.md:511`)
- Singu V2 · Cadastro e homologação · Consulta CNPJ: `consultar_cnpj` (Receita/CNPJá/Sintegra); o nome e o "Sobre" nossos não são sobrescritos. Quem: AUTO · Bitrix: 4482/4484/4486, "Automação \| CNPJá" · Robô: **[A CONSTRUIR]** · trava: trava-K1 (`anexos/AUTOMACAO-POR-ETAPA.md:512`)
- Singu V2 · Cadastro e homologação · Verificar duplicidade: Procura pelo CNPJ com e sem pontuação, nome no CRM e razão social; achou → só completa. Quem: AUTO · Bitrix: "Verificar \| Duplicidade" · Robô: **[A CONSTRUIR]** (sem índice único; 221 CNPJs repetidos) · trava: trava-K1 (`anexos/AUTOMACAO-POR-ETAPA.md:513`)
- Singu V2 · Cadastro e homologação · Cadastrado / Já existia / Pendência: Contato novo herda o dono da empresa; emite `empresa.criada`/`cliente.atualizado` (#3). Quem: AUTO · Bitrix: 4738, 4490 · Robô: **[A CONSTRUIR]** (Singu sem outbox, V4-14). Faixa P01–P02 · trava: trava-K1 (`anexos/AUTOMACAO-POR-ETAPA.md:516`)
- (função) `consultar_cnpj` · Singu: Nenhuma função chama CNPJá/BrasilAPI (BX-B3 §3) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:80`)
- (trava) trava-K1 · dados de cliente: Cadastro é do Singu: robô de outro sistema não grava cliente/fornecedor, pede por evento; CNPJ gravado nunca é sobrescrito (divergência vai para revisão). Fonte: DD-03, P01 · trava: **[A CONSTRUIR]**: sem índice único de CNPJ no Singu (`src/pages/cadastro/EmpresaForm.tsx:17`; 221 CNPJs repetidos) (`anexos/AUTOMACAO-POR-ETAPA.md:259`…)
- (trava) trava-K4 · dados de cliente: Só dado profissional; nenhum robô exporta, baixa ou manda lista de contatos (LGPD; regra "nenhuma informação sai do sistema"). Ligação inferida (P01 capta contatos) · trava: estado NÃO VERIFICADO (fora da §2.4) (`anexos/AUTOMACAO-POR-ETAPA.md:262`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (5; fonte completa: `fontes/e13/plano-rb.md` §P01 (linha 11)):

- RB-014 (onda 1 · SI · migration): Fila de saída do Singu (`empresa.*`, `contato.*`, `responsavel.alterado`) + leitura assinada filtrada, sem chave de…
- RB-051 (onda 2 · SI · migration): Consulta automática de CNPJ no cadastro do Singu (Receita/CNPJá/Sintegra) + trava de CNPJ único
- RB-153 (onda 6 · LX · sem migration): Saída do Lux para o Singu: empresas, decisores e fornecedores captados (só dado profissional público), com dedupe…
- RB-154 (onda 6 · SI · migration): Singu recebe `empresa.icp_captada`: estados 'contato já cadastrado'/'departamento não encontrado' e lista-alvo de…
- RB-157 (onda 6 · LX · sem migration): Coletores que faltam no Lux (Facebook, transportadoras, colaboradores de concorrentes e fornecedores), só dado…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 4; fonte completa: `fontes/e13/falhas-fa.md` §P01 (linha 14)):

- FA-05 (alta): a base de empresas pode ser lida por quem abrir o site.
- FA-13 (alta): empresa cadastrada sem id universal; CNPJ alfanumérico apagado ao formatar.
- FA-15 (média): empresa e contato criados/alterados fora do Singu, sem rastro.
- FA-24 (média): Lux (achar empresa) chama a API V2 da Lusha, desligada em 18/11.


### 3.11.02 P02 — Distribuir carteira

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P02 (linha 37); `fontes/e13/n8n-B.md` (sem seção P02)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

Também tocam o passo (linha completa no passo indicado): N2-159 · Mensagem Rodizio de Clientes Anual (`NQm8irYvlblI8jgS`) → P45.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P02 (linha 22)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 5; fonte completa: `fontes/e13/automacao-tarefas.md` §P02 (linha 49)):

- Singu V2 · Cadastro e homologação · Cadastrado / Já existia / Pendência: Contato novo herda o dono da empresa; `empresa.criada`/`cliente.atualizado` (#3). Quem: AUTO · Bitrix: 4738, 4490 · Robô: **[A CONSTRUIR]**. Faixa P01–P02 · trava: trava-K2 (`anexos/AUTOMACAO-POR-ETAPA.md:516`)
- Singu V2 · Carteira · Prospect → Em rodízio → Na carteira, protegida → Proteção vencendo…: Em rodízio: `rotacionar_carteira` **[CONSTRUÍDO, SEM TESTE]**. Proteção vencendo: avisos a 90, 60, 30 e 15 dias pelo Zapp; teto de 100 por semana — **[A CONSTRUIR]** (malha #40). Ex-cliente / volta ao rodízio: AUTO no vencimento; GENTE só em disputa (plano-D39). Histórico da… · trava: trava-K2 (`anexos/AUTOMACAO-POR-ETAPA.md:518`)
- (função) `rotacionar_carteira` · Singu: `Singu_V2/supabase/migrations/20260924181919_rodizio_bloco2_motor.sql:213` · trava: **[CONSTRUÍDO, SEM TESTE]** (`anexos/AUTOMACAO-POR-ETAPA.md:81`)
- (trava) trava-K2 · dados de cliente: Dono da carteira só muda pelo rodízio e pelas regras da carteira; robô não troca vendedor. Fonte: DD-41, RN-19 · trava: estado NÃO VERIFICADO (fora da §2.4) (`anexos/AUTOMACAO-POR-ETAPA.md:260`)
- (ligação) DP V3 · Desligamento · Solicitado: `colaborador.desligado` → transferir carteira (RN-19); listado em "Itens sem passo" · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:527`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (3; fonte completa: `fontes/e13/plano-rb.md` §P02 (linha 23)):

- RB-014 (onda 1 · SI · migration): Fila de saída do Singu (`empresa.*`, `contato.*`, `responsavel.alterado`) + leitura assinada filtrada, sem chave de…
- RB-050 (onda 2 · SI · migration): Contato novo herda o responsável da empresa no Singu (deduzido)
- RB-224 (onda 2 · SI · migration): Adoção do promo-tarefas no Singu: quadro 'Carteira' com avisos de proteção a 90/60/30/15 dias pelo Zapp e devolução à…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 5; fonte completa: `fontes/e13/falhas-fa.md` §P02 (linha 23)):

- FA-05 (alta): um vendedor altera a carteira do colega (USING true).
- FA-07 (alta): vendedor identificado pelo id do Bitrix, com 3 mapeamentos paralelos.
- FA-16 (alta): o responsável (carteira) não veio na carga; carteira inicial com 3 fontes não conciliadas.
- FA-29 (alta): “cliente exclusivo do vendedor com exceções” só existe no legado.
- FA-49 (alta): anel de closers fixo, rodízio ligado por SQL direto, teto por closer trocado.


### 3.11.03 P03 — Prospecção ativa

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P03); `fontes/e13/n8n-B.md` §P03 (linha 24)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| SemiWoker - contatos_history (`klEJedpXaQsBqVil`) | Sim (sub-fluxo que se chama em laço; gatilho manual desligado) | Baixa planilhas do Drive listadas no banco da VPS, usa IA (OpenAI) para achar as colunas nome/celular/e-mail, normaliza o número (55 + DDD + 9) e grava a lista de contatos para disparo | Importação em massa fora do Singu e IA direto, contra regra do dono (N3:125, :127); nenhuma execução desde 04/12 (N4:56) | Singu (único lugar de importação em massa); IA pelo Fator X | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N3.md:248`; `fontes/n8n/N8N-N4.md:56` |
| SemiWoker - extracao de contatos (`dfULpkfrHccnAcIr`) | Não | Versão maior do anterior: também lê XML de NF-e de terceiros e manda cadastrar emitente e destinatário como empresas | Importação em massa e NF-e de terceiros como base de prospecção, contra regra do dono (N3:127) | Singu (importação com origem); desligar a versão n8n | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N3.md:249`; `fontes/n8n/N8N-N4.md:57` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P03 (linha 26)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 0; fonte completa: `fontes/e13/automacao-tarefas.md` §P03 (linha 63)):

- Nenhum robô de coluna nos anexos para este passo.

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (3; fonte completa: `fontes/e13/plano-rb.md` §P03 (linha 33)):

- RB-052 (onda 2 · SI · migration): Origem do cliente em lista fechada (14 origens) no Singu, lida pelo Champions
- RB-153 (onda 6 · LX · sem migration): Saída do Lux para o Singu: empresas, decisores e fornecedores captados (só dado profissional público), com dedupe…
- RB-157 (onda 6 · LX · sem migration): Coletores que faltam no Lux (Facebook, transportadoras, colaboradores de concorrentes e fornecedores), só dado…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 4; fonte completa: `fontes/e13/falhas-fa.md` §P03 (linha 33)):

- FA-08 (alta): perfil DISC de 5.372 contatos e dados de 211 gestores de franquia enviados a site público.
- FA-16 (alta): leads 11.302 → 0 na carga do Bitrix.
- FA-24 (média): enriquecimento de prospecção pela Lusha desligada.
- FA-46 (alta): regra de aptidão do disparo errada no manual.


### 3.11.04 P04 — Lead pelo site

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P04 (linha 45); `fontes/e13/n8n-B.md` (sem seção P04)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

Também tocam o passo (linha completa no passo indicado): N2-142 · GIFTS-STORE → Bitrix24 \| Orçamento + Gravação (`6CSdzNkvBzbej7xd`) → P07.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (1 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P04 (linha 30)):

- Lead (1) · funil único · «Não designado» → 3 robôs simples: aviso imediato ao responsável; 2º aviso 1 dia depois; aviso de controle ao chefe do responsável após 3 dias parado. Texto padrão do Bitrix em inglês [correção: CONFIRMADA ("7 robôs de aviso"); o modelo desta etapa tem ID 1 (o "modelo 1" dos 27 processos)] (ROBOS-1.md:15-21; VAL:27-28)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 1; fonte completa: `fontes/e13/automacao-tarefas.md` §P04 (linha 73)):

- Champions V2.1 · Leads · Novo (fila do gestor): Ao receber `lead.criado` (#1, só ligação **de entrada** de número que o Singu não conhece): cria o cartão e a tarefa "Distribuir lead" ao coordenador comercial, prazo 1 h útil (regra 3). Quem: GENTE (distribui, RN-06) · Bitrix: 590; robôs de aviso do Lead · Robô… (`anexos/AUTOMACAO-POR-ETAPA.md:307`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 3** (P04/P05): Site, Hello ou Zapp → `lead.criado` (Singu deduplica) → **"Distribuir lead"**. Prazo: proposta 1 h útil. Estado: **[A CONSTRUIR]** (`lead.criado` não aparece em lugar nenhum: BX-B3 §3) → **Coordenador comercial (fila única, RN-06)** · Promo Champions V2.1 (quadro Comercial) · Zapp: Sim (cópia); aviso pela régua (`anexos/TAREFAS-KANBAN-CALENDARIO.md:324`…)

**Cartões do plano de replicação** (7; fonte completa: `fontes/e13/plano-rb.md` §P04 (linha 43)):

- RB-027 (onda 2 · SI · migration): `lead.criado` com dedupe no Singu, fila única do coordenador comercial e triagem (fornecedor, cliente, sem perfil)…
- RB-028 (onda 2 · CH · migration): Oportunidade com as tarefas 'Distribuir lead' (R-03) e 'Primeiro contato' em 1 h útil (R-04); SLA de lead 8 h → 1 h…
- RB-029 (onda 2 · HE · migration): Ligação de entrada de número desconhecido vira `lead.criado`; toda ligação vira interação do contato no Singu (não vai…
- RB-031 (onda 2 · ZA · migration): Conversa nova de número desconhecido no Zapp vira `lead.criado`, com nome e empresa só como sugestão para a triagem…
- RB-032 (onda 2 · SITE · sem migration): Pedido de orçamento do site vira `lead.criado` assinado no Singu, com itens e vendedor da carteira (deduzido)
- RB-049 (onda 2 · CH · migration): Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite…
- RB-052 (onda 2 · SI · migration): Origem do cliente em lista fechada (14 origens) no Singu, lida pelo Champions

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 1; fonte completa: `fontes/e13/falhas-fa.md` §P04 (linha 42)):

- FA-16 (alta): os leads do Bitrix não foram migrados (11.302 → 0).


### 3.11.05 P05 — Atendimento (1º contato)

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P05); `fontes/e13/n8n-B.md` §P05 (linha 31)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Worker - Busca maior pelo nome cloente (`u3VhHMslQJZkk8pX`) | Sim (sub-fluxo) | Procura o telefone do WhatsApp nas cópias locais de contatos/empresas e no histórico; se não acha, pede à IA (OpenAI) para adivinhar nome do cliente e da empresa pelos nomes salvos | SQL montado com o telefone colado no texto (risco de injeção) (N3:290); nós de criação no Bitrix com dados de teste fixos (N4:98); nenhuma execução desde 04/12 | Singu (dono do contato) + Zapp (ficha ao lado da conversa); IA pelo Fator X | RB-031 | `fontes/n8n/N8N-N3.md:290`; `fontes/n8n/N8N-N4.md:98` |
| Worker - classifica conversa (`4PXSguIhzBIQ1REo`) | Sim (sub-fluxo) | Converte o "@lid" do WhatsApp em telefone, junta o histórico da conversa e pede à IA (OpenAI) o nome do cliente e da empresa que ele representa | 2º agente de teste com telefone de pessoa fixo como chave de memória (N3:291, :219); IA direto (N3:125); nenhuma execução desde 04/12 (N4:99) | Zapp + Singu; IA pelo Fator X | RB-031 | `fontes/n8n/N8N-N3.md:291`; `fontes/n8n/N8N-N4.md:99` |
| worker - formata mensagem (`1B5BXzMg9dDYtBu2`) | Sim (sub-fluxo) | Classifica cada mensagem (texto, áudio, imagem, PDF…), baixa a mídia, transcreve/descreve/lê por IA e grava como histórico da conversa | Nó solto chamado "insert ai message" que, se ligado, **apaga** o histórico do número da empresa (N4:100); IA direto (N3:125) | Zapp (mensagens, mídia, transcrição) + Fator X | RB-031 | `fontes/n8n/N8N-N3.md:292`; `fontes/n8n/N8N-N4.md:100` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (2 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P05 (linha 38)):

- Lead (1) · «Clientes \| Catalogar» → 2 robôs simples: aviso imediato ao responsável + aviso ao chefe após 3 dias (ROBOS-1.md:23-28)
- Lead (1) · «Processada» → 2 robôs simples: aviso imediato + aviso ao chefe após 3 dias (ROBOS-1.md:30-35)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 4; fonte completa: `fontes/e13/automacao-tarefas.md` §P05 (linha 83)):

- Champions V2.1 · Leads · Novo (fila do gestor): Igual a P04 (faixa P04–P05). Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:311`)
- Champions V2.1 · Leads · Atribuído: Ao entrar: tarefa "Primeiro contato" ao closer, 1 h útil; vencido → coordenador; 10º dia → alerta; 15º dia → volta à fila. Quem: AUTO · Bitrix: robôs de aviso (1 dia / chefe em 3 dias; vale a RN-16/RN-20, divergência 2 do BX-B2) · Robô: **[PARCIAL]**… (`anexos/AUTOMACAO-POR-ETAPA.md:312`)
- Champions V2.1 · Leads · Em contato: Ao mudar o campo "qualificado": move para Convertido ou Descartado. Quem: GENTE · Robô: **[A CONSTRUIR]**. Faixa P05–P06 (`anexos/AUTOMACAO-POR-ETAPA.md:313`)
- Champions V2.1 · Leads · Descartado: Motivo obrigatório; ligação de saída para fornecedor/transportadora nunca vira lead. Quem: AUTO · Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:315`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 2):

- **Regra 3** (P04/P05): "Distribuir lead" — ver linha completa em P04. **[A CONSTRUIR]** → **Coordenador comercial (RN-06)** · Champions · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:324`)
- **Regra 4** (P05): Champions → `lead.atribuido` → **"Primeiro contato com {empresa}"**. Prazo **1 h útil** (RN-16). Estado: **[PARCIAL]**: monitor de prazo com padrão de 24 h (`Promo_Champions_V2.1/src/components/analytics/LeadSLAMonitor.tsx:40`), não 1 h… → **Closer atribuído** · Champions (Comercial) · Zapp: Sim (cópia); vencido → coordenador pela régua (`anexos/TAREFAS-KANBAN-CALENDARIO.md:325`)

**Cartões do plano de replicação** (8; fonte completa: `fontes/e13/plano-rb.md` §P05 (linha 57)):

- RB-027 (onda 2 · SI · migration): `lead.criado` com dedupe no Singu, fila única do coordenador comercial e triagem (fornecedor, cliente, sem perfil)…
- RB-028 (onda 2 · CH · migration): Oportunidade com as tarefas 'Distribuir lead' (R-03) e 'Primeiro contato' em 1 h útil (R-04); SLA de lead 8 h → 1 h…
- RB-029 (onda 2 · HE · migration): Ligação de entrada de número desconhecido vira `lead.criado`; toda ligação vira interação do contato no Singu (não vai…
- RB-030 (onda 2 · HE · sem migration): As 5 linhas da operadora no Hello configuradas por segredo, com verificação de saúde do tronco (deduzido)
- RB-031 (onda 2 · ZA · migration): Conversa nova de número desconhecido no Zapp vira `lead.criado`, com nome e empresa só como sugestão para a triagem…
- RB-049 (onda 2 · CH · migration): Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite…
- RB-052 (onda 2 · SI · migration): Origem do cliente em lista fechada (14 origens) no Singu, lida pelo Champions
- RB-150 (onda 5 · ZA · migration): Cada mensagem do Zapp vira `interacao.registrada` no histórico do contato no Singu (deduzido)

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 9; fonte completa: `fontes/e13/falhas-fa.md` §P05 (linha 48)):

- FA-03 (alta): as 5 linhas de telefone da empresa (Fale Fácil) expostas pelo MCP Bitrix “full”.
- FA-15 (média): receptor de WhatsApp do Singu cria contato “WhatsApp <número>” sem empresa; Zapp escreve com chave de administrador.
- FA-20 (alta): a conversa não vira interação no Singu.
- FA-22 (média): WhatsApp mandado por fora do Zapp por 5 sistemas; telefonia duplicada.
- FA-31 (média): Whaticket no mesmo número; históricos antigos fora.
- FA-35 (alta): revisor apontou “recarga automática apaga mensagens não enviadas” (Zapp PR-01841).
- FA-45 (crítica — **RESOLVIDO em 06/12/2026 22:09 UTC**: Zapp #3714 mesclada e aplicada, limpeza desligada; vigiar as Zapp #3709/#3713, que trazem a 058 — registro histórico: o prazo era 07/12 04:17 UTC): a limpeza de 730 dias apagaria o histórico do atendimento.
- FA-47 (alta): decisões do dono sobre o Zapp contrariadas no código.
- FA-53 (**crítica** (agora)): WhatsApp num fio só, 0 mensagens em 06/12.


### 3.11.06 P06 — Oportunidade

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P06 (linha 53); `fontes/e13/n8n-B.md` (sem seção P06)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

Também tocam o passo (linha completa no passo indicado): N2-157 · Lusha Company Lookalikes - Prospecção Automática (`ToXinkm39hBH816c`) → P01.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P06 (linha 45)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 5; fonte completa: `fontes/e13/automacao-tarefas.md` §P06 (linha 97)):

- Champions V2.1 · Leads · Em contato: Ao mudar "qualificado": move para Convertido ou Descartado. Quem: GENTE · Robô: **[A CONSTRUIR]**. Faixa P05–P06 (`anexos/AUTOMACAO-POR-ETAPA.md:313`)
- Champions V2.1 · Leads · Convertido: Ao entrar: cria a oportunidade no Funil; registra interação no Singu (DD-45). Quem: AUTO · Bitrix: conversão do Lead · Robô: **[A CONSTRUIR]** (#35/#36 sem saída ao Singu) (`anexos/AUTOMACAO-POR-ETAPA.md:314`)
- Champions V2.1 · Funil de vendas · Oportunidade: Ao criar: dados da empresa e dono da carteira vindos do Singu. Quem: AUTO · Bitrix: 4534, 4536 · Robô: **[A CONSTRUIR]** (endereço/razão/IE no pedido: 0 ocorrências) · trava: trava-K1, trava-K2 (ligação inferida: o robô lê cliente e dono da carteira do Singu) (`anexos/AUTOMACAO-POR-ETAPA.md:317`…)
- (trava) trava-K1 · dados de cliente: Robô de outro sistema não grava cliente, pede por evento. Ligação inferida · trava: **[A CONSTRUIR]** (`EmpresaForm.tsx:17`) (`anexos/AUTOMACAO-POR-ETAPA.md:259`…)
- (trava) trava-K2 · dados de cliente: Robô não troca vendedor. Ligação inferida · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:260`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (1; fonte completa: `fontes/e13/plano-rb.md` §P06 (linha 72)):

- RB-028 (onda 2 · CH · migration): Oportunidade com as tarefas 'Distribuir lead' (R-03) e 'Primeiro contato' em 1 h útil (R-04); SLA de lead 8 h → 1 h…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 1; fonte completa: `fontes/e13/falhas-fa.md` §P06 (linha 62)):

- FA-18 (alta): a oportunidade nasce no Champions, que não tem o contrato único de eventos.


### 3.11.07 P07 — Montar orçamento

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P07 (linha 61); `fontes/e13/n8n-B.md` (sem seção P07)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-101 · Criar SPA COT COMERCIAL GRAVAÇÃO (`zyJspvR9Spjt77Wx`) | ativo | Do orçamento comercial (SPA 2018) cria uma cotação de gravação por gravadora marcada, com produto, quantidade, valor e arquivos de arte. | Nenhum defeito de lógica apontado (sem gravadora para com aviso); token Bitrix em 4 nós. | Supply (cotação de gravação) + Gifts (preço de gravação) | RB-040 (cita N2-101) | `fontes/n8n/N8N-N2.md:40` |
| N2-103 · Criar SPA Orçamento Comercial (`asqVTdQraBBryDwB`) | ativo | Cria uma cotação de produto por fornecedor (principal e secundários) marcado no orçamento. | Nenhum defeito apontado; token Bitrix em 4 nós. | Gifts (preço/fornecedor) ou Supply (fornecedor fora do catálogo, DD-60) | RB-040 (cita N2-103) | `fontes/n8n/N8N-N2.md:42` |
| N2-142 · GIFTS-STORE → Bitrix24 \| Orçamento + Gravação (`6CSdzNkvBzbej7xd`) | ativo | Recebe o orçamento da loja Gifts Store, cria/atualiza o orçamento no Bitrix com a gravação somada ao preço unitário, anexa o PDF e cria um card de gravação por produto. | Responsável por lista fixa de 7 vendedores (senão o usuário 1); apaga os cards de gravação antigos ao atualizar; desconto no preço e como taxa (desconto duplo: NÃO VERIFICADO). | Gifts → Champions (DD-01) | RB-032 (cita N2-142) | `fontes/n8n/N8N-N2.md:81` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (11 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P07 (linha 49)):

- Orçamento (7) · único · «⚠ Solicitações \| Orçamento» → 486: lê a empresa e põe o título "ORÇAMENTO – empresa – ID" (ROBOS-7.md:17-19; VAL:29)
- Cotações \| Comercial (2018) · 1306 Cot \| Pronta Entrega \| Liso · «▶ Realizar Cotação» → 3194: guarda o ID do cartão original [**3192 apagado**] (ROBOS-2018.md:17-19)
- 2018 · 1306 · «⚡ Levantamento \| Fornecedores» → 3196: manda o produto ao n8n para criar um cartão por fornecedor [n8n prod `<mascarado>`] (ROBOS-2018.md:23-28)
- 2018 · 1306 · «✳ Lista \| Transmissão \| Fornecedores» → 3198: título "COT \| fornecedor \| original", contato do fornecedor, adiciona o produto (ROBOS-2018.md:33-38)
- 2018 · 1306 · «⚡ Cotação \| Semi-Automática» → 3202: envia a cotação ao fornecedor por WhatsApp, e-mail ou ambos; sem escolha, volta para «Lista» [**3092 (WhatsApp) e 3214 (e-mail) apagados** — o envio não acontece] (ROBOS-2018.md:43-62)
- 2018 · 1306 · «✅ Fornecedor \| Selecionado» → 3210: move o original e as cópias dos outros fornecedores para o funil Histórico 1726 (ROBOS-2018.md:66-76)
- 2018 · 1322 ▶ Cot \| Gravação · «▶ Realizar Cotação» → 3216: busca fornecedores de gravação pela técnica e por SKU, título "COT \| GRAVA \| COMERCIAL" [**3234 apagado**; 2 chamadas n8n prod `<mascarado>`] (ROBOS-2018.md:115-122)
- 2018 · 1322 · «⚡ Levantamento \| Fornecedores» → 3218: cria um cartão por fornecedor via n8n [n8n prod `<mascarado>`] (ROBOS-2018.md:127-132)
- 2018 · 1322 · «✳ Lista \| Transmissão» → 3220: produto, título e contato do fornecedor (ROBOS-2018.md:137-142)
- 2018 · 1322 · «⚡ Cotação \| Semi-Automática» → 3224: envia pedido de preço de personalização por WhatsApp/e-mail [**3106 (WhatsApp) e 3214 (e-mail) apagados**] (ROBOS-2018.md:147-166)
- 2018 · 1322 · «✅ Fornecedor \| Selecionado» → 3230: move original e cópias para o Histórico 1728 (ROBOS-2018.md:170-180)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 3; fonte completa: `fontes/e13/automacao-tarefas.md` §P07 (linha 111)):

- Champions V2.1 · Funil de vendas · Orçamento em montagem (Gifts): Prazo de montagem por prioridade (ALTA 4 h, MÉDIA 24 h, BAIXA 48 h); vencido → responsável + direção. Quem: GENTE (monta) · Bitrix: 4852 (escrito e desligado) · Robô: **[A CONSTRUIR]**; o prazo depende de decisão do dono (divergência 7 do BX-B2: 4/24/48 h é do follow-up, não da… (`anexos/AUTOMACAO-POR-ETAPA.md:322`)
- Gifts V4 · Orçamentos · Solicitações: Ao criar: número `ORC-AAAAMMDD-NNNN`; contato vinculado; prazo de montagem (R-06). Quem: AUTO · Bitrix: 4526/4528, 4504, 4852 · Robô: **[CONSTRUÍDO]** número (`supabase/migrations/20251214194907_…sql:123`) e contato (um por orçamento); prazo **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:343`…)
- Gifts V4 · Orçamentos · Fazendo: Desconto acima da alçada → bloqueia o envio e cria "Aprovar desconto" ao coordenador comercial, 2 h (regra 7). Quem: GENTE · Robô: **[PARCIAL]**: tabela `discount_approval_requests` e status em `QuoteBuilderSummaryColumn.tsx:56`; evento e tarefa não existem · trava: — (alçada de desconto é do coordenador comercial; não está no catálogo de travas) (`anexos/AUTOMACAO-POR-ETAPA.md:348`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 7** (P07): Gifts → `orcamento.pendente_aprovacao` (desconto acima da alçada) → **"Aprovar desconto — orçamento {n}"** (`conclusao = no_dono`). Prazo 2 h úteis (plano CH-81). Estado: **[PARCIAL]**: status existe no Gifts… → **Coordenador comercial** · Champions ou Gifts (o anexo dá os dois como "onde se faz") · Zapp: Sim, mas a **aprovação fica travada** no Zapp ("Abrir no sistema") (`anexos/TAREFAS-KANBAN-CALENDARIO.md:328`…)

**Cartões do plano de replicação** (9; fonte completa: `fontes/e13/plano-rb.md` §P07 (linha 80)):

- RB-034 (onda 2 · GI · migration): Validade do orçamento em 7 dias (sem cair para 30) e desconto padrão de 15% (deduzido)
- RB-035 (onda 2 · GI · migration): Fila 'Solicitações' de orçamento com prioridade Alta/Média/Baixa e prazo 4/24/48 h para sair da fila, com alerta…
- RB-036 (onda 2 · GI · migration): Estados que faltam no orçamento, estado do mockup por item e bloqueio de proposta com item sem imagem (deduzido)
- RB-037 (onda 2 · GI · migration): Listas fechadas de condição de pagamento e prazo de entrega contado da aprovação do pedido e do layout (deduzido)
- RB-038 (onda 2 · GI · migration): Grupo de produção (4 grupos) como atributo do produto, levado ao item do orçamento (deduzido)
- RB-040 (onda 2 · SU · migration): Cotação pré-venda no Supply (comercial e de gravação) com ranking mais barato e mais rápido e histórico
- RB-041 (onda 2 · GI · sem migration): Botão 'pedir cotação' no orçamento do Gifts e resultado mostrado no item
- RB-049 (onda 2 · CH · migration): Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite…
- RB-223 (onda 2 · GI · migration): Adoção do promo-tarefas no Gifts: quadro 'Orçamentos' com robôs (fila com prazo pela prioridade, layout, revisão…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 7; fonte completa: `fontes/e13/falhas-fa.md` §P07 (linha 68)):

- FA-12 (alta): margem ≥ 2× o custo só existe no Painel e no Apps Script.
- FA-19 (alta): o orçamento montado no Gifts não chega ao Champions certo.
- FA-25 (alta): orçamento com preço e estoque velhos.
- FA-26 (**crítica**): margem e kits só no painel da VPS.
- FA-27 (alta): markup 2,5 e pedido mínimo guardados em variáveis do n8n.
- FA-28 (alta): aviso de margem < 2× só no Apps Script.
- FA-50 (média): categorias até 4 níveis (477 com 5–6 no banco) e tabela de técnica única fora do manual.


### 3.11.08 P08 — Layout / mockup

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P08); `fontes/e13/n8n-B.md` (sem seção P08)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (3 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P08 (linha 67)):

- Orçamento (7) · «✨ Solicitação \| Layout» → 522 (só na 1ª vez): avisa Heloisa Santos (Coord. Arte-Criação) pelo chat, cria o cartão em Artes \| Criação (1114) funil 52 «⏱ Aguardando \| Fila \| Criação», cria grupo… [**2026 apagado** (por produto)] (ROBOS-7.md:23-35; VAL:29)
- Artes \| Criação (1114) · 52 Coordenação · «▶ Fila \| Criação \| Layouts» → 754: se o "Design Responsável" é do departamento Arte-Criação, cria o cartão do designer no funil 56 (prioridade ALTA → «⚠ Prioridades»; senão → «▶ Fila»); se não é do… [**2026 apagado**; correção: CONFIRMADA com nuance: só devolve por falta de designer de Artes; briefing não é checado] (ROBOS-1114.md:17-40; VAL:30)
- 1114 · 52 · «⚠ Prioridades \| Criação \| Layout» → 764: mesma lógica do 754 [**2026 apagado**] (ROBOS-1114.md:44-67)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 5; fonte completa: `fontes/e13/automacao-tarefas.md` §P08 (linha 123)):

- Gifts V4 · Orçamentos · Solicitação de layout: `layout.solicitado` (#5): Design cria **um cartão de mockup por item**, responsável Coord. de Criação. Quem: AUTO · Bitrix: 4776, robô 522 · Robô: **[A CONSTRUIR]** (BX-B2 #25) (`anexos/AUTOMACAO-POR-ETAPA.md:349`)
- Design V2 · Criação · Aguardando fila: Sem briefing → devolve ao vendedor com tarefa; 4 h sem designer → alerta à coordenação; prazo 8 h úteis (RN-16). Quem: AUTO · Bitrix: 4810 (4 h/24 h corridas → vale 8 h úteis, divergência 1 do BX-B2), robôs 754/764, 1734, 756 · Robô: **[A CONSTRUIR]**: Design sem quadro e sem… (`anexos/AUTOMACAO-POR-ETAPA.md:357`…)
- Design V2 · Criação · Fila / prioridades: Distribui por rodízio entre designers livres ou a coordenação escolhe. Quem: GENTE (coordenação) · Bitrix: 754/764 · Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:362`)
- Design V2 · Criação · Em criação: Prazo do cartão; 2 h antes do fim → designer; vencido → coordenação. Quem: AUTO · Bitrix: 4810 · Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:363`)
- Design V2 · Criação · Aprovação coordenador: Tarefa "Revisão de layout" à Coord. de Criação. Quem: GENTE · Bitrix: robô da 1114 (19 tarefas abertas) · Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:364`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 2):

- **Regra 5** (P08): Gifts ou Champions → `layout.solicitado` → **"Criar layout/mockup — orçamento {n}"** (um por produto, BX 4776). Prazo **8 h úteis** (RN-16). Estado: **[A CONSTRUIR]** (malha #5; prazo de layout sem resultado no Design: BX-B2 #26; o Design… → **Heloisa Santos (Coord. de Criação) distribui → Designer** · Promo Design V2 (quadro Criação) · Zapp: Sim (cópia); 4 h sem designer → alerta à coordenação (`anexos/TAREFAS-KANBAN-CALENDARIO.md:326`…)
- Fila 32–41: "Revisão de Layout" (robô da SPA 1114) — sem número de regra, sem evento definido → **NÃO VERIFICADO (o robô de `anexos/AUTOMACAO-POR-ETAPA.md:364` dá a…** · Design (inferido) · Zapp: NÃO VERIFICADO (`anexos/TAREFAS-KANBAN-CALENDARIO.md:365`)

**Cartões do plano de replicação** (4; fonte completa: `fontes/e13/plano-rb.md` §P08 (linha 96)):

- RB-064 (onda 3 · DS · migration): Fila de arte por item (coordenação → designer), briefing, motivo de correção, marcos de data; mockup ligado ao…
- RB-065 (onda 3 · DS · migration): Adoção do promo-tarefas no Design: quadros Criação e Fechamento de O.S.; R-05 (mockup em 8 h úteis), R-15 (fechar O.S.…
- RB-066 (onda 3 · GI · migration): Gifts emite `layout.solicitado` ao Design, um por produto do orçamento (deduzido)
- RB-223 (onda 2 · GI · migration): Adoção do promo-tarefas no Gifts: quadro 'Orçamentos' com robôs (fila com prazo pela prioridade, layout, revisão…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P08 (linha 80)):

- FA-29 (alta): SLA de arte 4 h/24 h só no legado.
- FA-50 (média): “orçamento só sai com mockup aprovado de todos os itens” (04/11) fora do manual; o anexo cita “P08 ‘um cartão por orçamento’ (05/11)”


### 3.11.09 P09 — Revisão do layout

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P09); `fontes/e13/n8n-B.md` (sem seção P09)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (5 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P09 (linha 75)):

- Artes \| Criação (1114) · 56 Designer · «⚡ Aprovação \| Coordenador» → 1734: grava data/hora do envio, atualiza o cartão da coordenação para «Aprovação \| Coordenador» e copia o mockup (ROBOS-1114.md:96-104)
- 1114 · 52 Coordenação · «⚠ Correção \| Layout» → 756: manda o motivo da correção ao cartão do designer (1ª vez); depois só comenta (ROBOS-1114.md:71-78)
- 1114 · 52 · «✅ Aprovado \| Coordenador» → 1786: atualiza o cartão do designer e move a coordenação para «✳ Layout \| Enviado \| Vendedor» [**2406 apagado** (devolveria o layout ao Orçamento); correção: CONFIRMADA; o retorno ao orçamento depende do 2406, que não existe] (ROBOS-1114.md:82-85; VAL:30)
- Orçamento (7) · «⚡ Revisão \| Layout» → 498: avisa o vendedor que Artes enviou o layout (ROBOS-7.md:39-41)
- Orçamento (7) · «⚠ Correção \| Layout» → 1716: devolve o cartão de Artes para «Correção \| Layout» com o motivo [desligado: **Sim**: «Notificação 16» (aviso ao vendedor)] (ROBOS-7.md:45-51; RES:36)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 4; fonte completa: `fontes/e13/automacao-tarefas.md` §P09 (linha 138)):

- Gifts V4 · Orçamentos · Revisão de layout: Volta sozinho quando **todos** os mockups do orçamento estão aprovados internamente; copia o mockup. Quem: AUTO · Bitrix: 4530, 4508, 4558 · Robô: **[PARCIAL]** (BX-B2 #20) (`anexos/AUTOMACAO-POR-ETAPA.md:350`)
- Gifts V4 · Orçamentos · Correção de layout: Motivo obrigatório → cartão do item volta ao Design. Quem: GENTE · Bitrix: 4530 (limpa motivo) · Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:351`)
- Design V2 · Criação · Enviado ao vendedor: `layout.entregue` → Gifts volta o orçamento; tarefa ao closer (regra 6). Quem: AUTO · Bitrix: 1786, 4530 · Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:365`)
- Design V2 · Criação · Aprovado pelo cliente: Link público grava a aprovação e emite `mockup.aprovado` (#6). Quem: AUTO · Robô: **[PARCIAL]**: `src/features/mockup/pages/ClientApprovalPage.tsx:6` grava e não avisa ninguém (`anexos/AUTOMACAO-POR-ETAPA.md:366`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 6** (P09): Design → `layout.entregue` → **"Revisar layout e enviar ao cliente"**. Prazo: revisão da coordenação 2 h / dúvida do executivo 4 h (DD-84, pendente). Estado: **[A CONSTRUIR]**: evento inexistente; `mockup.aprovado` **[PARCIAL]**, grava o… → **Closer do orçamento** · Champions (Comercial) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:327`)

**Cartões do plano de replicação** (5; fonte completa: `fontes/e13/plano-rb.md` §P09 (linha 107)):

- RB-036 (onda 2 · GI · migration): Estados que faltam no orçamento, estado do mockup por item e bloqueio de proposta com item sem imagem (deduzido)
- RB-049 (onda 2 · CH · migration): Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite…
- RB-064 (onda 3 · DS · migration): Fila de arte por item (coordenação → designer), briefing, motivo de correção, marcos de data; mockup ligado ao…
- RB-065 (onda 3 · DS · migration): Adoção do promo-tarefas no Design: quadros Criação e Fechamento de O.S.; R-05 (mockup em 8 h úteis), R-15 (fechar O.S.…
- RB-067 (onda 3 · DS · migration): Design emite `mockup.aprovado` e `layout.entregue` a Gifts e Champions, que espelham o status (cria 'Revisar layout e…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P09 (linha 87)):

- FA-34 (alta): 373 artes finais só no disco de um container.
- FA-50 (média): mockup com motivo de correção (04/11) fora do manual.


### 3.11.10 P10 — Proposta pronta

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P10 (linha 71); `fontes/e13/n8n-B.md` §P10 (linha 39)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Proposta Comercial PDF (`2suix2f2syy14l5K`) | Sim | Robô do orçamento do Bitrix: lê orçamento, itens e mockup, monta a proposta A4, converte em PDF, sobe no Drive do Bitrix e anexa ao orçamento | Texto fixo "válido por 15 dias" (o dono manda 7) (N3:121); "pagamento após a entrega" fixo; token do Bitrix em 4 nós (N3:153); nenhuma execução desde 04/12 | Gifts (PDF da proposta) → Champions (envio) | RB-034 | `fontes/n8n/N8N-N3.md:79` |

Também tocam o passo (linha completa no passo indicado): N2-142 · GIFTS-STORE → Bitrix24 \| Orçamento + Gravação (`6CSdzNkvBzbej7xd`) → P07.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (1 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P10 (linha 87)):

- Orçamento (7) · «⚡ Revisão PDF \| Orçamento» → 1506: lembra o vendedor de revisar o orçamento antes de mandar (ROBOS-7.md:55-56)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 3; fonte completa: `fontes/e13/automacao-tarefas.md` §P10 (linha 151)):

- Gifts V4 · Orçamentos · Revisão PDF: Gera o PDF da proposta (ação A13 "gerar documento"). Quem: GENTE (confere) · Bitrix: modelo de documento · Robô: **[DEFEITO]** proposta pronta (P10, Parte 3) (`anexos/AUTOMACAO-POR-ETAPA.md:352`…)
- Gifts V4 · Orçamentos · Enviar: `orcamento.criado`/`orcamento.enviado` ao Champions com itens; envio ao cliente pelo Zapp. Quem: AUTO · Bitrix: robô 1714 · Robô: **[DEFEITO]**: `quote-sync-promo-champions/index.ts:16` aponta para o banco antigo (malha #4). Faixa P10–P11 · trava: trava-K3 (ligação inferida: mensagem ao cliente) (`anexos/AUTOMACAO-POR-ETAPA.md:353`)
- (trava) trava-K3 · mensagens: Mensagem a cliente só pelo Zapp, com modelo aprovado, na janela de horário, respeitando opt-out (RN-17, malha #41). Ligação inferida · trava: **[A CONSTRUIR]**: gateway de mensagens do Zapp 0 de 102 etapas (malha #34) (`anexos/AUTOMACAO-POR-ETAPA.md:261`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (3; fonte completa: `fontes/e13/plano-rb.md` §P10 (linha 119)):

- RB-033 (onda 2 · GI · sem migration): Confere e completa a ponte Gifts → Champions com itens, grupo e mockups (em andamento na PR Gifts #4529) (deduzido)
- RB-036 (onda 2 · GI · migration): Estados que faltam no orçamento, estado do mockup por item e bloqueio de proposta com item sem imagem (deduzido)
- RB-067 (onda 3 · DS · migration): Design emite `mockup.aprovado` e `layout.entregue` a Gifts e Champions, que espelham o status (cria 'Revisar layout e…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P10 (linha 94)):

- FA-19 (alta): a proposta não chega ao Champions certo (passo [DEFEITO]).
- FA-50 (média): validade do orçamento 30 dias no Gifts × 7 dias na regra.


### 3.11.11 P11 — Envio ao cliente

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P11); `fontes/e13/n8n-B.md` (sem seção P11)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (1 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P11 (linha 93)):

- Orçamento (7) · «✅ Enviar \| Orçamento \| Arte \| Cliente» → 1714: conforme o campo "Enviar Proposta", manda proposta + layout por WhatsApp (aplicativo Whatcrm, linha 44, aplicativo instalado), e-mail ou ambos, comenta e move para… (ROBOS-7.md:60-84; VAL:29; RES:33)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 3; fonte completa: `fontes/e13/automacao-tarefas.md` §P11 (linha 163)):

- Gifts V4 · Orçamentos · Enviar: Igual a P10 (faixa P10–P11). Robô: **[DEFEITO]** (malha #4) · trava: trava-K3 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:353`)
- Champions V2.1 · Funil de vendas · Proposta enviada: Ao receber `orcamento.enviado` (#7): inicia a cadência de follow-up 4 h / 24 h / 48 h; aviso no 5º dia; para no 7º (RN-05). Quem: AUTO · Bitrix: 4852, robô 1714 · Robô: **[PARCIAL]**: `src/components/cadences/quote/EnrollQuoteCadenceDialog.tsx:30`. Faixa P11–P12 (`anexos/AUTOMACAO-POR-ETAPA.md:323`)
- (trava) trava-K3 · mensagens: Ver P10. Ligação inferida · trava: **[A CONSTRUIR]** (malha #34) (`anexos/AUTOMACAO-POR-ETAPA.md:261`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (3; fonte completa: `fontes/e13/plano-rb.md` §P11 (linha 129)):

- RB-047 (onda 2 · CH · sem migration): Envio da proposta e da formalização pelo Zapp (WhatsApp, WhatsApp + e-mail ou e-mail) com status de volta (deduzido)
- RB-048 (onda 2 · ZA · sem migration): Primeira fatia do gateway de envio do Zapp para outros sistemas: API assinada, janela de horário RN-17, linha certa…
- RB-223 (onda 2 · GI · migration): Adoção do promo-tarefas no Gifts: quadro 'Orçamentos' com robôs (fila com prazo pela prioridade, layout, revisão…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P11 (linha 101)):

- FA-22 (média): envio por canais fora do Zapp sem histórico central.
- FA-53 (**crítica** (agora)): único número de WhatsApp.


### 3.11.12 P12 — Negociação / follow-up

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P12); `fontes/e13/n8n-B.md` (sem seção P12)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P12 (linha 99)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 2; fonte completa: `fontes/e13/automacao-tarefas.md` §P12 (linha 175)):

- Champions V2.1 · Funil de vendas · Proposta enviada: Cadência 4 h / 24 h / 48 h; aviso no 5º dia; para no 7º (RN-05). Robô: **[PARCIAL]** (`EnrollQuoteCadenceDialog.tsx:30`). Faixa P11–P12 · trava: trava-K3 (inferida, se a cadência mandar mensagem ao cliente) (`anexos/AUTOMACAO-POR-ETAPA.md:323`)
- Champions V2.1 · Funil de vendas · Negociação: Parado 3 dias úteis → tarefa ao closer (regra de inatividade). Quem: GENTE · Robô: **[CONSTRUÍDO]** para o gatilho (`stage_inactivity_rules` + `useInactiveDeals.test.tsx`) (`anexos/AUTOMACAO-POR-ETAPA.md:324`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 8** (P12): Champions → `orcamento.enviado` → **"Follow-up do orçamento {n}"**, recorrente: 4 h, 24 h e 48 h conforme a prioridade; aviso no 5º dia; para no 7º (RN-05). Prazo 4 h / 24 h / 48 h (plano-D3). Estado: **[PARCIAL]**: cadência… → **Closer** · Champions (Comercial) · Zapp: Sim (cópia); aviso no 5º dia (`anexos/TAREFAS-KANBAN-CALENDARIO.md:329`)

**Cartões do plano de replicação** (3; fonte completa: `fontes/e13/plano-rb.md` §P12 (linha 139)):

- RB-043 (onda 2 · CH · migration): Cadência de follow-up em horas (4/24/48 h pela prioridade), aviso no 5º dia, para no 7º; campos de risco, temperatura e…
- RB-044 (onda 2 · GI · migration): Desliga o lembrete diário de follow-up do Gifts sem apagar (cadência só no Champions) (deduzido)
- RB-049 (onda 2 · CH · migration): Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 5; fonte completa: `fontes/e13/falhas-fa.md` §P12 (linha 108)):

- FA-20 (alta): o follow-up não vira interação no Singu.
- FA-22 (média): canais duplicados.
- FA-46 (alta): campanha com regra de aptidão e janela erradas.
- FA-50 (média): cadência D+1/D+3/D+5 decidida em 04/11 fora do manual.
- FA-53 (**crítica** (agora)): campanha no mesmo número do atendimento pode banir o número.


### 3.11.13 P13 — Decisão do cliente

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P13 (linha 79); `fontes/e13/n8n-B.md` (sem seção P13)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

Também tocam o passo (linha completa no passo indicado): N1-22 · Aprovação de Pedidos - Sync Automático (`QH9uX8w6tLtvh3EJ`) → P16.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P13 (linha 103)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 3; fonte completa: `fontes/e13/automacao-tarefas.md` §P13 (linha 186)):

- Champions V2.1 · Funil de vendas · Aprovado pelo cliente: Ao receber `orcamento.aprovado` (#8): cria o pedido no quadro Pedido, número `NEG`, nº do orçamento. Quem: AUTO · Bitrix: robô 490, 4836–4842 · Robô: **[PARCIAL]**: numeração **[CONSTRUÍDO]** (`supabase/migrations/20260706160203_…sql:225`); #8 só por clique do vendedor. Faixa… (`anexos/AUTOMACAO-POR-ETAPA.md:325`)
- Champions V2.1 · Funil de vendas · Perdido: Motivo obrigatório; empresa volta à carteira do Singu. Quem: GENTE · Bitrix: etapa [F] · Robô: **[PARCIAL]** (motivo de perda no funil, `PipelineBoard.tsx`) · trava: trava-K2 (ligação inferida: volta à carteira) (`anexos/AUTOMACAO-POR-ETAPA.md:326`)
- (trava) trava-K2 · dados de cliente: Robô não troca vendedor; carteira só muda pelo rodízio. Ligação inferida · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:260`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (2; fonte completa: `fontes/e13/plano-rb.md` §P13 (linha 149)):

- RB-042 (onda 2 · CH · migration): Motivo de perda em lista fechada (Valor, Prazo, Atendimento, Desistiu) e obrigatório no funil e no 'Rejeitar'
- RB-156 (onda 6 · SI · migration): Concorrente como empresa enriquecida (CNPJ, redes) ligado ao win/loss

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P13 (linha 118)):

- FA-19 (alta): o aviso de status do orçamento usa o endereço antigo do Champions.
- FA-28 (alta): aprovação do cliente por captura de tela no Apps Script.


### 3.11.14 P14 — Converter em pedido

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P14 (linha 87); `fontes/e13/n8n-B.md` §P14 (linha 45)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-99 · Criar Abas Mensais - Planilhas Comerciais (`INntZCn7dGpm9UR4`) | ativo | Em 12 planilhas (Comercial 01–09, Pagamento Diário, Ordens de Compra, Controle de Vendas) clona a aba-modelo do mês onde o pedido é registrado. | A agenda mensal não está ligada a nada (só roda pelo botão); planilha como fonte de dado mestre (DD-07). | Champions, Finance, Supply (as planilhas somem) | RB-151 (cita N2-99) | `fontes/n8n/N8N-N2.md:38` |
| N2-150 · Inserir Vendas no Banco + Update (`PDEyzpAkA617YF2c`) | ativo | A cada 5 min (dias úteis) lê a planilha de vendas e grava pedidos novos e ordens de compra alteradas no banco dos painéis da VPS. Roda de verdade. | Abas do mês ("Novembro"/"Dezembro" de 2026) escritas no código: para em janeiro; planilha como fonte do pedido. | Champions (pedido) e Supply (OC) | RB-151 (cita N2-150); RB-141 | `fontes/n8n/N8N-N2.md:89` |
| Inserir Vendas no Banco + Update (`PDEyzpAkA617YF2c`) | Sim | A cada 5 min (7h–19h, seg–sex) lê a planilha de vendas, grava as linhas novas e atualiza os pedidos já existentes (vendas e ordens de compra) no banco da VPS | Meses (Novembro/Dezembro) e ano 2026 fixos no código: para em janeiro se ninguém mexer (N3:15, :33; plano:496); a planilha é a fonte | Champions (dono do pedido) + Supply (OC); a planilha some | RB-151; RB-141 | `fontes/n8n/N8N-N3.md:33` |

Também tocam o passo (linha completa no passo indicado): N1-22 · Aprovação de Pedidos - Sync Automático (`QH9uX8w6tLtvh3EJ`) → P16.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (1 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P14 (linha 107)):

- Orçamento (7) · «✅ Orçamento Aprovado \| Sucesso!!!» → 490: comemora com o vendedor no chat e **cria o Negócio no funil 30, etapa «⚡ Validar Dados \| Emitir Pedido»** com frete, prazo, proposta e repetição [**2496, 2510 e 2720 apagados** (copiariam os produtos para o Negócio); correção: CONFIRMADA quanto à criação; os produtos não são copiados pelo robô] (ROBOS-7.md:88-97; VAL:29)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 1; fonte completa: `fontes/e13/automacao-tarefas.md` §P14 (linha 198)):

- Champions V2.1 · Funil de vendas · Aprovado pelo cliente: Cria o pedido no quadro Pedido (número `NEG`). Robô: **[PARCIAL]** (numeração **[CONSTRUÍDO]** em `20260706160203_…sql:225`; #8 só por clique). Faixa P13–P14 (`anexos/AUTOMACAO-POR-ETAPA.md:325`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (1; fonte completa: `fontes/e13/plano-rb.md` §P14 (linha 158)):

- RB-151 (onda 5 · CH · sem migration): Vendas e metas mensais por vendedor lidas do pedido do Champions, sem planilha e sem mês fixo

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 4; fonte completa: `fontes/e13/falhas-fa.md` §P14 (linha 125)):

- FA-18 (alta): pedido no centro sem contrato único de eventos.
- FA-28 (alta): pedido criado no Apps Script, fora dos sistemas novos.
- FA-29 (alta): numeração `C<vendedor>-<seq>` e agrupamento do mesmo cliente em 2 h só no legado.
- FA-50 (média): numeração do pedido pelo vendedor não registrada.


### 3.11.15 P15 — Validar cadastro

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P15 (linha 97); `fontes/e13/n8n-B.md` §P15 (linha 51)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-12 · Adicionar Dados da Empresa no Negocio (`7RmmgYzS3Fe9aEkp`) | ativo | Lê CNPJ, razão social, IE e endereço da empresa no Bitrix, copia para o negócio e comenta na linha do tempo. | Copia o cadastro para o pedido (o alvo guarda só `singu_empresa_id`); token Bitrix em 3 nós. | Champions lendo o Singu | RB-045 (cita N1-12) | `fontes/n8n/N8N-N1.md:37` |
| N1-68 · Busca dados cadastrais (`h6k3t9tcXuiOoV9B`) | ativo | Botão da empresa no Bitrix: valida o CNPJ, consulta o CNPJá e grava os dados da Receita (campos de cliente ou de fornecedor/transportadora); CNPJ inválido vira comentário. | Chaves do Sintegra, do CNPJá e código do webhook Bitrix escritos nos nós «Variávies-Api-Token»/«Variávies-Api-Token1»; webhooks sem autenticação; mesmos caminhos dos N1-69 e N1-70. | Singu | RB-051 (cita N1-68) | `fontes/n8n/N8N-N1.md:93` |
| N1-69 · Busca dados cadastrais (`ifHhkfq7r2h6kfEE`) | inativo | Versão anterior do N1-68 (outro mapa de campos para fornecedor/transportadora). | Duplicado do N1-68 com o mesmo caminho de webhook; mesmas chaves escritas nos nós. | Desligar (função no Singu) | RB-051 (função; o plano não cita este fluxo) | `fontes/n8n/N8N-N1.md:94` |
| N1-70 · Busca dados cadastrais (`khB3rHpYOWL8ghud`) | inativo, arquivado | Terceira cópia do N1-68. | Duplicado, mesmo caminho de webhook; mesmas chaves escritas nos nós. | Desligar (função no Singu) | RB-051 (função; o plano não cita este fluxo) | `fontes/n8n/N8N-N1.md:95` |
| N1-74 · Buscar Empresa Endereço Entrega Diferente (`lLzyYXFO73fcRcS4`) | ativo | Quando a entrega vai para outro CNPJ: valida, consulta o CNPJá e grava no negócio razão social, IE, endereço e CEP do local de entrega; CNPJ inválido desmarca a opção e pede correção. | Chaves do Sintegra e do CNPJá escritas no nó «Variávies-Api-Token»; editado em 04/11 (C5). | Champions lendo o Singu; NF pelo Finance | RB-045 (cita N1-74) | `fontes/n8n/N8N-N1.md:99` |
| Semiworker - Cadastra empresas da nfe (`rzxZQEJAd4jza9vo`) | Sim (sub-fluxo; quem o chama está desligado) | Recebe CNPJ, razão social e telefone tirados de NF-e, acha o nome do cliente pela conversa (IA) e chama o "[3] Fluxo Buscador", que cadastra cliente e empresa no Bitrix (também P01) | Cadastro a partir de NF-e/WhatsApp fora do Singu (N3:127); nenhuma execução desde 04/12 (N4:58) | Singu (cadastro do cliente) + Zapp (conversa) | RB-031 (pelo papel: o cartão cita o "Cadastra cliente e empresa") | `fontes/n8n/N8N-N3.md:250`; `fontes/n8n/N8N-N4.md:58` |

Também tocam o passo (linha completa no passo indicado): N1-34 · 🔄 Atualizar Dados Empresas CNPJJá — Singu (`zfnFMxHadmaVbTyU`) → P01; N1-36 · Atualiza registro Bitrix com imagem (`AVbpizeRsocL6q8I`) → P01.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (1 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P15 (linha 113)):

- Negócio (2) · 30 ✅ Emissão \| Pedido · «⚠ Análise Cadastral \| 1ª Venda» → 1688 (só 1ª vez): cria cartão em Análise \| Cadastro (2006) funil 1270 «⚠ Solicitação», responsável Larissa Silva (Analista Financeiro), com vendedor e data/hora [**3186 apagado** (por produto)] (ROBOS-2.md:57-67; VAL:32)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 5; fonte completa: `fontes/e13/automacao-tarefas.md` §P15 (linha 208)):

- Champions V2.1 · Pedido · Validar dados: Cadastro incompleto → tarefa "Completar dados (Singu)" 4 h (regra 12); completo → avança. Quem: AUTO · Bitrix: 4536, 4538 · Robô: **[A CONSTRUIR]** · trava: trava-K1 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:328`…)
- Singu V2 · Cadastro e homologação · Consulta CNPJ: `consultar_cnpj` (Receita/CNPJá/Sintegra). Robô: **[A CONSTRUIR]**. Anexo marca P01 e P15 · trava: trava-K1 (`anexos/AUTOMACAO-POR-ETAPA.md:512`)
- (função) `consultar_cnpj` · Singu: Nenhuma função chama CNPJá/BrasilAPI · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:80`)
- (trava) trava-K1 · dados de cliente: Dado corrigido só no Singu; robô de outro sistema pede por evento. Ligação inferida para P15 · trava: **[A CONSTRUIR]** (`EmpresaForm.tsx:17`) (`anexos/AUTOMACAO-POR-ETAPA.md:259`…)
- (trava) trava-F6 · fiscal: Cadastro do cliente completo vindo do Singu; entrega em outro CNPJ usa o endereço desse CNPJ (R-15). Ligação inferida (a trava age na emissão, P36) · trava: **[A CONSTRUIR]** (F1–F10) (`anexos/AUTOMACAO-POR-ETAPA.md:238`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 12** (P15): Champions → `pedido.criado` com cadastro incompleto → **"Completar dados de faturamento e entrega (Singu)"**. Prazo: proposta 4 h úteis. Estado: **[A CONSTRUIR]**: o pedido não tem endereço de entrega (BX-B2 #28) → **Closer** · Champions (Comercial) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:333`)

**Cartões do plano de replicação** (3; fonte completa: `fontes/e13/plano-rb.md` §P15 (linha 166)):

- RB-045 (onda 2 · CH · migration): Champions lê o cliente do Singu pelo id e valida CNPJ, razão social, IE e endereços; cadastro incompleto gera…
- RB-049 (onda 2 · CH · migration): Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite…
- RB-051 (onda 2 · SI · migration): Consulta automática de CNPJ no cadastro do Singu (Receita/CNPJá/Sintegra) + trava de CNPJ único

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 3; fonte completa: `fontes/e13/falhas-fa.md` §P15 (linha 134)):

- FA-05 (alta): cadastro sem controle de quem altera.
- FA-13 (alta): Champions identifica o cliente por e-mail/telefone e descarta o id do Singu.
- FA-28 (alta): CNPJ e Cidade/UF obrigatórios só no Apps Script.


### 3.11.16 P16 — Crédito

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P16 (linha 111); `fontes/e13/n8n-B.md` §P16 (linha 57)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-22 · Aprovação de Pedidos - Sync Automático (`QH9uX8w6tLtvh3EJ`) | ativo | A cada 3 min (dias úteis, 7h–19h) lê 9 planilhas dos vendedores e grava na fila de aprovação do Financeiro (Supabase da VPS) os pedidos aprovados pelo cliente; recusado pode ser reenviado. | Meses válidos ("Novembro", "Dezembro") fixos no código: em janeiro para de pegar pedidos; comando ao banco montado colando texto (quebra com aspas); editado em 01/12 (DD-24). | Champions (P13–P14) → Finance (P16) | RB-023 (cita N1-22); RB-009 (planilhas com meses fixos) | `fontes/n8n/N8N-N1.md:47` |
| N2-137 · Fluxo - CNPJ  - Escavador (`8BNE86U9aEWVZRYK`) | ativo | Do card de Crédito (SPA 2006) consulta no Escavador os processos judiciais do CNPJ e grava quantidade, links e os 3 primeiros. | O ramo "só 1 processo" grava na SPA 206 em vez da 2006; token do Escavador no nó «Tratamentos dos Dados do Candidato». | Finance (análise de crédito) | RB-022 (cita N2-137) | `fontes/n8n/N8N-N2.md:76` |
| N2-138 · Fluxo - DIrectdata (`i9dS4K0KFd9MWj2g`) | inativo | Consultava protestos do CNPJ na DirectData. | Incompleto: não grava o resultado; token DirectData na URL. | Finance (crédito) ou Supply (homologação) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-022) | `fontes/n8n/N8N-N2.md:77` |
| Sync Aprovação → Atualizar Planilhas (`XlB5aPi5yjy7nfV1`) | Sim | Quando o Painel Financeiro aprova ou recusa o pedido, escreve APROVADO/RECUSADO (com quem aprovou e o motivo) na linha do pedido da planilha de cada vendedor (o N3 põe em P13–P16) | Lista de vendedores e meses ativos (Novembro/Dezembro) fixos no código (N3:268); webhook sem senha (N4:183); nenhuma execução desde 04/12 (N4:76) | Champions (status e aprovação do pedido); a planilha some | RB-046 | `fontes/n8n/N8N-N3.md:268`; `fontes/n8n/N8N-N4.md:76` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (2 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P16 (linha 119)):

- Análise \| Cadastro (2006) · 1270 Clientes · «✅ Crédito Aprovado» → 2204: grava data/hora do resultado e mandaria o resultado ao Negócio [**3188 apagado** — o Negócio não recebe o resultado; correção: CONFIRMADA (3188 não existe)] (ROBOS-2006.md:17-19; VAL:33)
- 2006 · 1270 · «⛔ Crédito Reprovado» → 2206: idem para reprovação [**3190 apagado**] (ROBOS-2006.md:23-25; VAL:33)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 4; fonte completa: `fontes/e13/automacao-tarefas.md` §P16 (linha 222)):

- Champions V2.1 · Pedido · Crédito: 1ª venda ou restrição → `credito.solicitado` (#10); ao receber `credito.decidido` (#11) move sozinho. Quem: AUTO (decisão no Finance) · Bitrix: robô 1688, 4596/4598 · Robô: **[CONSTRUÍDO]** ida / **[CONSTRUÍDO, SEM TESTE]** volta… (`anexos/AUTOMACAO-POR-ETAPA.md:333`)
- Champions V2.1 · Pedido · Reprovado financeiro: Tarefa "negociar pagamento antecipado" (regra 10). Quem: GENTE · Bitrix: 4598 · Robô: **[A CONSTRUIR]** (reprovado sem fluxo) (`anexos/AUTOMACAO-POR-ETAPA.md:334`)
- Finance V2 · Contas a Receber · Análise de crédito: `credito.solicitado` → tarefa 2 h úteis à analista de crédito; decisão → `credito.decidido`. Quem: GENTE · Bitrix: robô 1688, 4596/4598 · Robô: **[PARCIAL]** (fila **Clientes › Análise de crédito** existe — rota `/clientes/analise-credito`, `Promo_Finance_V2/src/routes/financeiroRoutes.tsx:175`; tarefa com prazo não) (`anexos/AUTOMACAO-POR-ETAPA.md:484`…)
- (ligação) Finance V2 · Contas a Receber · Inadimplente: Robô marcado P40: tarefa de cobrança e **bloqueia novo crédito** · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:491`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 2):

- **Regra 9** (P16): Champions → `credito.solicitado` → **"Analisar crédito — {cliente}"** (`conclusao = no_dono`). Prazo **2 h úteis** (RN-16). Estado: **[PARCIAL]**: evento **[CONSTRUÍDO]** e fila **Clientes › Análise de crédito** existe (rota `/clientes/analise-credito`, `Promo_Finance_V2/src/routes/financeiroRoutes.tsx:175`; decisão e aviso ao Champions em `src/hooks/useAnalisesCredito.ts:146-175`)… → **Larissa Silva (Analista de crédito)** · Promo Finance V2 (quadro Contas a Receber) · Zapp: Sim, mas **aprovar/reprovar crédito e mudar limite ficam travados** (RN-07..RN-10; só no… (`anexos/TAREFAS-KANBAN-CALENDARIO.md:330`…)
- **Regra 10** (P16): Finance → `credito.decidido` (reprovado) → **"Crédito reprovado: negociar pagamento antecipado"**. Prazo: proposta 4 h úteis. Estado: **[CONSTRUÍDO, SEM TESTE]** para o evento (malha #11); o caso "reprovado" não tem fluxo → **Closer** · Champions (Comercial) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:331`)

**Cartões do plano de replicação** (4; fonte completa: `fontes/e13/plano-rb.md` §P16 (linha 176)):

- RB-022 (onda 1 · FI · migration): Regras de crédito RN-07..10 no Finance (sinal 50% cliente novo, análise 90 dias, bloqueio, boleto 14 dias, 3 parcelas)…
- RB-023 (onda 1 · CH · migration): Crédito também para cliente recorrente com restrição ou análise vencida (não só na 1ª venda) (deduzido)
- RB-024 (onda 1 · FI · migration): Adoção do promo-tarefas no Finance: quadros Contas a Pagar/Receber/Faturamento; R-01, R-24, fila de crédito (R-09)…
- RB-049 (onda 2 · CH · migration): Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 7; fonte completa: `fontes/e13/falhas-fa.md` §P16 (linha 142)):

- FA-06 (alta): no Finance papel revogado continua valendo e não há MFA.
- FA-12 (alta): crédito olha só o Champions; sem reconsulta de 90 dias.
- FA-13 (alta): sem id universal o histórico do cliente não é achado.
- FA-18 (alta): crédito usa fila própria (`credit-dispatch`) fora do contrato.
- FA-27 (alta): crédito de R$ 5.000 guardado em variável do n8n.
- FA-28 (alta): Financeiro aprova/recusa no Apps Script.
- FA-29 (alta): “45 dias para 3 clientes grandes” só no legado.


### 3.11.17 P17 — Formalizar com o cliente

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P17); `fontes/e13/n8n-B.md` (sem seção P17)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P17 (linha 128)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 3; fonte completa: `fontes/e13/automacao-tarefas.md` §P17 (linha 236)):

- Champions V2.1 · Pedido · Aguardando formalização: Tarefa "formalizar por e-mail corporativo" (regra 11); "pode fechar" no WhatsApp gera só a tarefa (trava-K7). Quem: GENTE (confirma com o e-mail) · Robô: **[A CONSTRUIR]** · trava: trava-K7 (`anexos/AUTOMACAO-POR-ETAPA.md:335`)
- Zapp Web V2 · (peça) "Pode fechar" no WhatsApp: `zapp.aceite.intencao` → tarefa ao closer pedir o e-mail de formalização (trava-K7). Quem: AUTO · Robô: **[A CONSTRUIR]**. A tabela do Zapp não tem coluna de passo; ligado a P17 pela trava-K7 e por `anexos/AUTOMACAO-POR-ETAPA.md:335` · trava: trava-K7 (`anexos/AUTOMACAO-POR-ETAPA.md:534`…)
- (trava) trava-K7 · dados de cliente e mensagens: Robô não formaliza pelo cliente: "pode fechar" no WhatsApp não é formalização (RN-24) · trava: estado NÃO VERIFICADO (fora da §2.4) (`anexos/AUTOMACAO-POR-ETAPA.md:265`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 11** (P17): Finance → `credito.decidido` (aprovado) → **"Formalizar pedido por e-mail corporativo do contato"** (RN-24). Prazo: proposta mesmo dia útil. Estado: **[A CONSTRUIR]** (P17) → **Closer** · Champions (Comercial) · Zapp: Sim (cópia); o robô do Zapp (`anexos/AUTOMACAO-POR-ETAPA.md:541`) também cria a… (`anexos/TAREFAS-KANBAN-CALENDARIO.md:332`)

**Cartões do plano de replicação** (3; fonte completa: `fontes/e13/plano-rb.md` §P17 (linha 187)):

- RB-046 (onda 2 · CH · migration): Formalização: PDF do pedido → aprovação do cliente por link assinado ou e-mail corporativo → `pedido.formalizado`
- RB-047 (onda 2 · CH · sem migration): Envio da proposta e da formalização pelo Zapp (WhatsApp, WhatsApp + e-mail ou e-mail) com status de volta (deduzido)
- RB-049 (onda 2 · CH · migration): Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P17 (linha 154)):

- FA-14 (alta): assinatura eletrônica em 3 ou mais sistemas, sem dono único.
- FA-18 (alta): formalização depende do contrato único que não existe.


### 3.11.18 P18 — Separar itens

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P18 (linha 121); `fontes/e13/n8n-B.md` §P18 (linha 63)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-89 · Classificar Grupo Produto - SPA ITEM NEGOCIO (`YYJq1ecyXYZ7UCXa`) | ativo | Lê o grupo de produção do produto no catálogo do Bitrix e grava no item do negócio (SPA 2054): pronta-entrega liso, fabricado liso ou fabricado personalizado. | Item sem grupo só registra "grupo não encontrado" e passa em silêncio (contra DD-61); token Bitrix nos nós. | Champions (item herda o grupo do Gifts) → Supply | RB-038 (cita N2-89); RB-053 | `fontes/n8n/N8N-N2.md:28` |
| N2-112 · Distribuição Produtos por Filial (`k8C4mVxmd2M9R0UP`) | ativo | Abate do pedido principal (matriz) as quantidades pedidas por uma filial na SPA 2274 (Negócio Distribuído), tudo ou nada. | Segue ativo contra a DD-06 (entrega em filiais descartada). | Desligar enquanto valer a DD-06; depois Champions | não construir (plano §8, DD-06) | `fontes/n8n/N8N-N2.md:51` |
| N2-113 · Editar Quantidade Filial - Devolução para Matriz (`lHZJ8yXpJRn7c50f`) | ativo | Inverso da N2-112: devolve à matriz as quantidades da filial. | Ativo contra a DD-06. | Desligar (DD-06) | não construir (plano §8, DD-06) | `fontes/n8n/N8N-N2.md:52` |
| N2-124 · Envia Filial para Planejamento LOG (`8fwUZdsHk8iH86fs`) | ativo | Tira a filial da lista pendente da matriz (SPA 2274) e fecha a matriz quando todas foram ao planejamento. | Ativo contra a DD-06. | Desligar (DD-06) | não construir (plano §8, DD-06) | `fontes/n8n/N8N-N2.md:63` |
| Orçamento Comercial (`4yICyTR01oWCAc9Y`) | Sim | Robô do Bitrix: pelo grupo do produto grava no item o grupo de produção (fabricado personalizado, fabricado liso, pronta-entrega liso), o fornecedor principal, os secundários e as fotos do SKU | Token do Bitrix em 7 nós, inclusive dentro do código (N3:148); nenhuma execução desde 04/12 | Champions (grupo do item) lendo o Gifts (fornecedores e fotos) | RB-038 | `fontes/n8n/N8N-N3.md:70` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (4 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P18 (linha 132)):

- Negócio (2) · 30 · «⚠ Desagrupar \| Ítens» (ganho) → 736: cria NF \| Faturamento (1474) funil 452 (responsável Clarkson Gabriel, analista financeiro — no Bitrix: Assistente Administrativo; emissor Bling "JOAO BATISTA"). Dentro do bloco «TIPO DE ENTREGA»… [**4388, 4352, 1814, 2936 e 2266 apagados**; desligado: **Sim**: o bloco «TIPO DE ENTREGA» inteiro (que contém a…; correção: V-06 dizia "736 cria NF 1474, 2274, 2054 e 1452". **Achado desta extração**: a criação de 2274/2054/1452 está dentro de um bloco marcado…] (ROBOS-2.md:69-101; VAL:32; RES:36)
- Negócio Distribuído (2274) · 1744 Separação \| Filial · «Separar \| Filial \| PA» → 4356 (só matriz): cria um cartão por filial no funil 1744 «Filial \| PA» [**4352 apagado**] (ROBOS-2274.md:17-35)
- 2274 · 1744 · «Filial \| PA» → 4358: título "NEGOCIO \| filial \| negócio-Fn" (ROBOS-2274.md:39-40)
- 2274 · 1744 · «Pedido \| Separado \| Filial \| PA» → 4362: cria Cotações \| Log (1218) «Material Liberado» (responsável Gabryelly Eduarda, Executivo de Vendas; frete CIF). Dentro do bloco «TIPO DE EMPRESA»: matriz → cria… [**3104, 1814, 2936, 2266 apagados**; n8n prod `<mascarado>` (pedidos separados por filial); desligado: **Sim**: o bloco «TIPO DE EMPRESA» inteiro; correção: V-50 diz "3 etapas com robô na 2274" — confirmado; a parte de itens/planejamento está no bloco desligado (mesma ressalva do 736)] (ROBOS-2274.md:44-70; VAL:86; RES:36)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 2; fonte completa: `fontes/e13/automacao-tarefas.md` §P18 (linha 248)):

- Champions V2.1 · Pedido · Formalizado: `pedido.formalizado` (#9) → Finance cobra o sinal (regra 13), Loggi data-limite (14), Design O.S. por item (15), Supply compra por item (16); o grupo do item define o caminho (FABRICADO-PERSONALIZADO / FABRICADO-LISO / PRONTA ENTREGA-LISO); tiragem +2 % (+3 % vidro/porcelana).… · trava: trava-F5 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:336`)
- (trava) trava-F5 · fiscal: Quantidade e valor da NF = os do pedido formalizado; a tiragem +2 % é compra, não faturamento (DD-34, proposta de leitura). Ligação inferida (o robô do passo aplica a tiragem) · trava: **[A CONSTRUIR]** (F1–F10) (`anexos/AUTOMACAO-POR-ETAPA.md:237`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (5; fonte completa: `fontes/e13/plano-rb.md` §P18 (linha 197)):

- RB-038 (onda 2 · GI · migration): Grupo de produção (4 grupos) como atributo do produto, levado ao item do orçamento (deduzido)
- RB-053 (onda 3 · CH · migration): Item do pedido completo no Champions (valores negociados, prazos, data-limite, técnica, grupo, cor, 1ª peça, repetição)…
- RB-054 (onda 3 · CH · migration): Status por item (17 etapas) e por departamento, alimentado só por eventos; linha do tempo do pedido preenchida…
- RB-055 (onda 3 · CH · migration): Champions emite `os.aberta` por item ao Design e `pedido.cancelado`/`pedido.alterado` aos sistemas da operação…
- RB-069 (onda 3 · SU · migration): Grupo de produção real no banco do Supply (4 grupos, com gravação externa)

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P18 (linha 161)):

- FA-18 (alta): “item com grupo” é o último elo da ordem do contrato.
- FA-51 (alta): “material do cliente” como item foi tirado do manual.


### 3.11.19 P19 — Títulos a receber e data-limite de despacho

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P19); `fontes/e13/n8n-B.md` §P19 (linha 69)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Sincronizar Data Limite de Despacho entre SPA (`u1MoxDqbIimUgxzN`) | Sim | Quando a data-limite de despacho é definida no negócio, copia a data para 5 cartões ligados (item, revenda, ordem de compra, acompanhamento, fechamento de O.S.) | Copia a data de cartão em cartão em vez de ter um dono só (N3:253; plano RB-086); webhook sem senha (N4:183); nenhuma execução desde 04/12 | Champions/Finance/Loggi (a data nasce no pedido; os outros leem) | RB-086 | `fontes/n8n/N8N-N3.md:253`; `fontes/n8n/N8N-N4.md:61` |
| Enviar Fatura SPA (`mBMNnJwiHW5s3ANS`) | Arquivado | Robô do negócio: criava "Contas Receber" na SPA de contas a receber com o valor do negócio e a descrição dos produtos | Etapa de outra SPA (erro de cópia); token do Bitrix em 5 nós (N5:57) | Finance (títulos a receber) | RB-141 (pelo papel: o cartão cobre a SPA de contas a receber) | `fontes/n8n/N8N-N5.md:57` |
| Enviar Fatura SPA (`RH2ITiOOVv00CU14`) | Arquivado | Versão anterior do de cima (com 3 nós de consulta soltos) | Mesmo erro de etapa; token do Bitrix em 8 nós (N5:58) | Finance (títulos a receber) | RB-141 (pelo papel) | `fontes/n8n/N8N-N5.md:58` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (7 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P19 (linha 143)):

- Planejamentos \| Log (1452) · 424 Planejamento \| Transporte · «Solicitações \| Planejamento» → 2268: busca transportadoras para remetente/destinatário e marca o cartão como "PRINCIPAL" [**4380 apagado**; n8n prod `<mascarado>`] (ROBOS-1452.md:17-22; VAL:40)
- 1452 · 424 · «Levantamento \| Transportadoras» → 4376: cria um cartão por transportadora [**2266 apagado**] (ROBOS-1452.md:26-43)
- 1452 · 424 · «Lista \| Transmissão \| Transportadoras» → 2270: título "PPLOG \| negócio \| transportadora" e contato [correção: V-14 diz "2270 sem ação": tem 2 ações internas (título e contato), nenhuma externa] (ROBOS-1452.md:47-52; VAL:40)
- 1452 · 424 · «Cotação \| Automática» → 2272: pede cotação automática de frete [n8n **URL de teste** `<mascarado>`; correção: CONFIRMADA (só URL de teste)] (ROBOS-1452.md:56-59; VAL:40)
- 1452 · 424 · «Cotação \| Semi-Automática» → 2274: manda pedido de cotação à transportadora por WhatsApp [n8n prod `<mascarado>`] (ROBOS-1452.md:63-72)
- 1452 · 424 · «Pré-Selecionada» (sucesso) → 2284: **sincroniza a data-limite de despacho do negócio**; move cópias e original para o Histórico 1746 [webhook 2 prod `<mascarado>`; correção: Único robô que trata a data-limite de despacho] (ROBOS-1452.md:76-88)
- Contas a Receber (1674) · 718 Realizar Programação · «Preparar» → 1256: envia título, valor, empresa, contato, produtos e negócio ao n8n conforme a empresa emissora (Brasil Marcas ou Promo Brindes) e move para «Aprovação» [2 chamadas n8n **URL de teste** `<mascarado>`; correção: Estava na lista das 17 URLs de teste] (ROBOS-1674.md:17-25; VAL:51)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 7; fonte completa: `fontes/e13/automacao-tarefas.md` §P19 (linha 259)):

- Champions V2.1 · Pedido · Formalizado: Dispara regras 13 (sinal) e 14 (data-limite). Robô: **[PARCIAL]** (malha #9). Faixa P18–P21 (`anexos/AUTOMACAO-POR-ETAPA.md:336`)
- Champions V2.1 · Pedido · Em produção: Espelho automático pelos eventos #15, #20–#25 (compra, coleta, triagem, gravação, manuseio) com prazo Normal / Risco / Atrasado; "onde está meu pedido" no Zapp (#42). **Trava do robô:** produção só com o sinal pago (RN-07..09). Quem: AUTO · Bitrix: 10 "Atualizar Etapas" (4628…)… (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Finance V2 · Contas a Receber · Emitir cobrança: `pedido.formalizado` → `gerar_cobranca` do sinal no Asaas e envio ao cliente pelo Zapp. Quem: AUTO · Bitrix: Boleto 1238 (49 de 82 emissões já eram automáticas) · Robô: **[A CONSTRUIR]** (PRs abertas Champions #1079 e Finance #750/#776 — a #770 foi fechada em 06/12; regra 13) · trava: trava-K3 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:489`)
- Finance V2 · Contas a Receber · Pago: `titulo.pago` (#31): baixa, conciliação; sinal pago libera a produção. Quem: AUTO · Bitrix: "Boletos Pagos" · Robô: **[A CONSTRUIR]**. Anexo marca P19 e P40 (`anexos/AUTOMACAO-POR-ETAPA.md:492`)
- Loggi Flow V2 · Logística · Solicitações: Recebe `compra.coleta_autorizada` (entrada), `pedido.formalizado` (data-limite, regra 14) e `manuseio.concluido` (saída, regra 27). Quem: AUTO · Bitrix: robôs 2268, 2274 · Robô: **[A CONSTRUIR]**. Anexo marca P19, P25, P35 (`anexos/AUTOMACAO-POR-ETAPA.md:451`…)
- (função) `gerar_cobranca` · Finance: Régua agendada `Promo_Finance_V2/supabase/migrations/20260822115000_agendar_regua_cobranca.sql` · trava: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:74`)
- (trava) trava-K3 · mensagens: Cobrança ao cliente só pelo Zapp, modelo aprovado, janela e opt-out. Ligação inferida · trava: **[A CONSTRUIR]** (malha #34) (`anexos/AUTOMACAO-POR-ETAPA.md:261`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 3):

- **Regra 13** (P19): Champions → `pedido.formalizado` (com `credito.decidido` aprovado) → **"Emitir boleto e cobrar o sinal (50% para cliente novo, RN-07..09) e lançar títulos a receber"**. Produção só com o sinal. Prazo: proposta 1 dia útil. Estado… → **Financeiro – Contas a Receber** · Promo Finance V2 (quadro Contas a Receber) · Zapp: Sim (cópia; valor só para o Financeiro… (`anexos/TAREFAS-KANBAN-CALENDARIO.md:334`…)
- **Regra 14** (P19): Champions → `pedido.formalizado` → **"Definir data-limite de despacho"**. Prazo: proposta 1 dia útil. Estado: **[A CONSTRUIR]** (P19) → **Logística** · Loggi Flow V2 (quadro Logística) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:335`…)
- (calendário) Data-limite de entrega (Champions) e de despacho (Loggi) aparecem como eventos na agenda do vendedor e da logística (BX-B3 regra 11) → **—** · Champions, Loggi · Zapp: — (`anexos/TAREFAS-KANBAN-CALENDARIO.md:280`)

**Cartões do plano de replicação** (4; fonte completa: `fontes/e13/plano-rb.md` §P19 (linha 209)):

- RB-049 (onda 2 · CH · migration): Adoção do promo-tarefas no Comercial (Champions): regras R-03, R-04, R-06, R-07, R-08, R-10, R-11, R-12 e data-limite…
- RB-086 (onda 4 · LO · migration): Data-limite de despacho nasce do pedido formalizado (R-14) e aparece nos calendários de logística e vendedor
- RB-122 (onda 4 · LO · migration): Adoção do promo-tarefas no Loggi: quadro Logística; R-14, R-20, R-27, R-29 (deduzido)
- RB-141 (onda 5 · FI · migration): Contas a receber nascem do pedido: títulos por item, entregue/faturado parcial e total, `titulo.emitido`/`titulo.pago`…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P19 (linha 168)):

- FA-26 (**crítica**): “risco de atraso 2 dias antes” só no painel da VPS.
- FA-30 (alta): entrega no Loggi sem data prometida.


### 3.11.20 P20 — Fechar O.S.

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P20 (linha 132); `fontes/e13/n8n-B.md` §P20 (linha 77)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-25 · Artes - Fechamento Concluído → Bitrix24 (`hqlpRaj8pIa19jjA`) | ativo | Chamado pelo sistema de Artes: lê o fechamento da O.S., manda mensagem ao vendedor pelo Bitrix e marca "enviado" (não reenvia). | Nenhum defeito de lógica apontado; webhook sem autenticação; token Bitrix no nó «Enviar Bitrix24». | Design (`os.fechada`) + aviso pelo Zapp + status no Champions | RB-068 (cita N1-25) | `fontes/n8n/N8N-N1.md:50` |
| N1-26 · Artes - Notificar Bitrix24 Novo Pedido (`SQM4YFnQijR9e8W4`) | ativo | Lê o pedido novo no Supabase da VPS e avisa, pelo bot do Bitrix, todos os usuários de Artes com papel de fechamento. | Recebe sem autenticação; token Bitrix e CLIENT_ID do bot no nó «Enviar Bitrix24». | Design (fila de O.S. ao receber o pedido) + Zapp | RB-056 (cita N1-26) | `fontes/n8n/N8N-N1.md:51` |
| Criação de tarefas p/ fechamento (`3DdG6GyWNxDsZljU`) | Arquivado | A cada 3 min lia a planilha de fechamentos de arte e criava no Bitrix uma tarefa por pedido (responsável fixo), marcando "SINCRONIZADO" | Responsável fixo; planilha de teste como fonte; token do Bitrix escrito (N5:54) | Design (fechamento de O.S.) | RB-065 (pelo papel: quadro Fechamento de O.S.) | `fontes/n8n/N8N-N5.md:54` |

Também tocam o passo (linha completa no passo indicado): N1-57 · Bitrix - Criar tarefas (`t0Dt1VySFA20yUeE`) → P21.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (3 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P20 (linha 157)):

- Item \| Negócio (2054) · 1372 · «Enviar Pedido \| Compras» (sucesso) → 1810 (só 1ª vez), em paralelo: cria a O.S. em Fechamento \| O.S (1118) funil 54 (responsável Matheus Santos, Coord. Arte-Final) **e** os cartões de compra em Solicitação… [**2244, 2242, 2938, 2940, 3158, 3260 apagados**; correção: CONFIRMADA com nuance: até 4 cartões na 2212 (um por grupo). Fabricado liso/personalizado também abre O.S. e compra **ao mesmo tempo** (o…] (ROBOS-2054.md:17-54; VAL:34)
- Fechamento \| O.S (1118) · 54 · «▶ Solicitações \| Fechamento» → 3078: avisa o coordenador de fechamento que o pedido avançou (ROBOS-1118.md:15-18; VAL:35)
- 1118 · 54 · «✅ Fechamento \| Finalizado» → 1458: copia o layout (JPG) para a Ordem de Compra (2216) do item (ROBOS-1118.md:20-23; VAL:35)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 7; fonte completa: `fontes/e13/automacao-tarefas.md` §P20 (linha 277)):

- Champions V2.1 · Pedido · Formalizado: Dispara a O.S. por item no Design (regra 15). Robô: **[PARCIAL]**. Faixa P18–P21 (`anexos/AUTOMACAO-POR-ETAPA.md:336`)
- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Design V2 · Fechamento de O.S. · Solicitações: `os.aberta` (#12): cria o cartão por item; quantidade ajustada = vendida × 1,02 arredondada para cima. Quem: AUTO · Bitrix: 4518, robô 1810 · Robô: **[A CONSTRUIR]** (malha #12; `1.02` sem resultado) (`anexos/AUTOMACAO-POR-ETAPA.md:368`…)
- Design V2 · Fechamento de O.S. · Programado / Urgente / Diário: Ordena pela data-limite do pedido; prazo no mesmo dia útil (C2-10, a confirmar). Quem: AUTO · Bitrix: etapas da 1118 · Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:373`)
- (ligação) Design V2 · Fechamento de O.S. · Realizando: **Coluna sem robô** (a única do catálogo): GENTE (arte-final) (`anexos/AUTOMACAO-POR-ETAPA.md:374`…)
- Design V2 · Fechamento de O.S. · Aprovação compras: Fabricado: `os.aprovada_compras` (#14) do Supply antes da compra. Quem: GENTE (Compras) · Bitrix: etapa "Aprovação Compras" · Robô: **[A CONSTRUIR]**. Faixa P20–P21 (`anexos/AUTOMACAO-POR-ETAPA.md:375`)
- Design V2 · Fechamento de O.S. · Finalizado: `os.fechada` (#13): Fast "Aceitar O.S." (regra 18), Supply "Liberar compra do fabricado" (regra 17), com arte, mockup, cores e nº do pedido. Quem: AUTO · Bitrix: 3078, 1458 · Robô: **[PARCIAL]**: ao Fast sem arte nem nº do pedido; ao Supply desligado em 03/12 (PND-10). Anexo… (`anexos/AUTOMACAO-POR-ETAPA.md:376`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 3):

- **Regra 15** (P20): Champions → `os.aberta` (`pedido.item.criado`) → **"Fechar O.S. do item {item}"** (fabricado personalizado: antes da compra). Prazo: mesmo dia útil (C2-10, a confirmar). Estado: **[A CONSTRUIR]** (malha #12) → **Coord. de Arte-Final** · Promo Design V2 (quadro Fechamento de O.S.) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:336`…)
- **Regra 17** (P20→P21): Design → `os.fechada` → **"Liberar compra do fabricado — O.S. {n}"**. Prazo: mesmo dia útil (C2-10, a confirmar). Estado: **[PARCIAL]**: o envio do Design ao Supply foi desligado de propósito em 03/12 (malha #13, PND-10) → **Analista de Compras** · Promo Supply V2 (quadro Compras) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:338`)
- **Regra 18** (P20→P31): Design → `os.fechada` → **"Aceitar ou devolver O.S. {n}"** (`conclusao = no_dono`). Prazo: proposta 4 h úteis. Estado: **[PARCIAL]**: exercitado em 24/11 sem arte, mockup nem nº do pedido (malha #13) → **Coord. de Gravação** · Fast Gravações V2 (quadro Gravação) · Zapp: Sim, mas **aceitar ou devolver O.S. fica travado** (DD-39/40; só no Fast/Design) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:339`…)

**Cartões do plano de replicação** (12; fonte completa: `fontes/e13/plano-rb.md` §P20 (linha 220)):

- RB-055 (onda 3 · CH · migration): Champions emite `os.aberta` por item ao Design e `pedido.cancelado`/`pedido.alterado` aos sistemas da operação…
- RB-056 (onda 3 · DS · migration): Design recebe `os.aberta`: a O.S. ganha pedido/item, vendedor, coordenadores, grupo, data-limite, Pantone e alertas…
- RB-057 (onda 3 · DS · migration): Estados do fechamento de O.S. (Programado/Urgente/Diário, Realizando, Correção, Aprovação de Compras, Pendências)
- RB-058 (onda 3 · DS · migration): Quantidades na O.S.: liso = vendida e liberada pela triagem; fabricado +2% (+3% vidro e porcelana) (deduzido)
- RB-059 (onda 3 · DS · migration): Mapa de técnicas 1:1 com os ids do Fast (26 técnicas, sem fundir nem apagar nenhuma) (deduzido)
- RB-060 (onda 3 · DS · sem migration): Envio completo da O.S. ao Fast (prioridade real, local, tamanho, cores, Pantone, alertas, arquivos, 1ª peça, arte…
- RB-062 (onda 3 · DS · migration): Primeira peça em toda O.S.; a marca só define se o cliente também aprova (deduzido)
- RB-063 (onda 3 · DS · migration): Marca 'arte igual ao pedido anterior/repetição' com vínculo ao pedido anterior (arquivo, tela/clichê, configuração)…
- RB-065 (onda 3 · DS · migration): Adoção do promo-tarefas no Design: quadros Criação e Fechamento de O.S.; R-05 (mockup em 8 h úteis), R-15 (fechar O.S.…
- RB-068 (onda 3 · DS · sem migration): Religa `os.fechada` do Design ao Supply conforme o destino da O.S. fechada (DD-11, pendente; a DEC-05 só decidiu que a cópia fica guardada no Design); libera a compra do fabricado…
- RB-079 (onda 3 · GI · migration): Ficha técnica Produto × Técnica versionada no Gifts, editada só pelos líderes técnicos do Fast, com aceite do Fast…
- RB-080 (onda 3 · DS · sem migration): A O.S. do Design herda a ficha técnica do Gifts (deduzido)

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 3; fonte completa: `fontes/e13/falhas-fa.md` §P20 (linha 175)):

- FA-18 (alta): O.S. não leva o número do pedido; Supply recebe o item do Champions e do Design.
- FA-30 (alta): O.S. sem primeira peça, kit, identificação da caixa, quantidade, kit nominal.
- FA-34 (alta): artes finais sem cópia.


### 3.11.21 P21 — Solicitação / cotação de compra

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P21 (linha 142); `fontes/e13/n8n-B.md` (sem seção P21)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-11 · Adiciona Fornecedores por Produto (`DqwSNx1R622y1FZ0`) | ativo | Lê o produto no catálogo do Bitrix e grava a lista de fornecedores dele no card de compras (SPA 2212). | Nenhum defeito de lógica apontado; token Bitrix em 2 nós. | Gifts (fornecedores do produto) lido pelo Supply | RB-072 (cita N1-11) | `fontes/n8n/N8N-N1.md:36` |
| N1-57 · Bitrix - Criar tarefas (`t0Dt1VySFA20yUeE`) | inativo | A cada minuto cruzava a planilha de Ordens de Compra com a de Fechamento; pedido nas duas virava tarefa no Bitrix para um responsável fixo. | Responsável fixo no código; planilhas como fonte. | Supply (fila de compra) / Design | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-078, regras R-16/R-17) | `fontes/n8n/N8N-N1.md:82` |
| N2-104 · Criar SPAs por Fornecedor (`cOJb7XtgZkSVG4Jx`) | ativo | Do card de cotação de compras (SPA 2212) cria uma cotação por fornecedor com ~20 campos, anexos e foto da variante. | Token Bitrix também dentro do código (nó «Preparar Dados» monta a URL da foto com o token). | Supply (mensagem pelo Zapp) | RB-072 (cita N2-104) | `fontes/n8n/N8N-N2.md:43` |
| N2-129 · Enviar Mensagem COT Fornecedor Compras (`huIFDMj81oH0FcoS4ctyV`) | ativo | Pede ao fornecedor, pelo WhatsApp comercial, estoque/preço com 1 de 8 textos-modelo e as imagens do card (SPA 2212). | Nenhum defeito de lógica apontado; envio pelo número comercial fora do Zapp. | Supply + Zapp | RB-073 (cita N2-129) | `fontes/n8n/N8N-N2.md:68` |
| N2-139 · Fluxo - Escavador - Fornecedor (`vP4nTiJtvS7yCrPG`) | ativo | Cópia da N2-137 para homologação de fornecedor (SPA 1806): processos judiciais do fornecedor antes de cotar/comprar. | Token do Escavador no nó (aqui o ramo de 1 processo está certo). | Supply (homologação) com resultado no Singu | RB-020 (cita N2-139) | `fontes/n8n/N8N-N2.md:78` |

Também tocam o passo (linha completa no passo indicado): N1-76 · Buscar Fornecedores Compras Gravação (`ERfhZM2TwUTqSMus`) → P32b; N1-77 · Buscar Fornecedores COT Gravação (`MqfcMjdHhMfkabOE`) → P32b; N2-103 · Criar SPA Orçamento Comercial (`asqVTdQraBBryDwB`) → P07; N2-168 · notificação-material-aguardando-compra (`nB1lu9RhLzCUJIwz`) → P22.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (8 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P21 (linha 167)):

- Solicitação \| Revenda (2212) · 1580 Cot \| Pronta Entrega \| Liso · «▶ Solicitações \| Compras» → 2458: chama o comprador no chat com os dados do pedido (ROBOS-2212.md:15-19; VAL:36)
- 2212 · 1580 · «⚡ Levantamento \| Fornecedores» → 3010: manda produtos ao webhook para criar cartões por fornecedor [webhook 2 prod `<mascarado>`] (ROBOS-2212.md:21-28)
- 2212 · 1580 · «✳ Lista \| Transmissão» → 3012: adiciona o produto e marca a cotação como "DESMEMBRADA" [**2942 apagado**] (ROBOS-2212.md:31-38)
- 2212 · 1580 · «⚡ Cotação \| Semi-automática» → 2462: envia a cotação ao fornecedor (WhatsApp pelo n8n; e-mail pelo BizProc); sem escolha, volta para «Lista» [**3214 apagado** (e-mail); n8n prod no ramo só-WhatsApp; **URL de teste** no ramo WhatsApp+e-mail; correção: CONFIRMADA ("prod e teste")] (ROBOS-2212.md:41-60; VAL:36)
- Cotações \| Fornecedores (2074) · 1432 · «Levantamento \| Fornecedores \| Secundários» → 2034: manda negócio e produto ao webhook [webhook 2 prod `<mascarado>`; desligado: **Sim**: «Log de produtos»] (ROBOS-2074.md:15-20; RES:36)
- Cotação \| Compras (1998) · 1254 Planejamento \| Compras · «Compras \| Tiragem \| Adicionada» → 1844: **calcula a tiragem +2% arredondada para cima** e grava em "Quantidade Ajustada (+)"; avisa o webhook [webhook 2 prod `<mascarado>`; correção: **Achado**: existe um robô de etapa com a regra +2% (na SPA de compras antiga 1998); V-40 só citava os BizProc 4518/4548/4604/4630] (ROBOS-1998.md:15-24; VAL:71)
- 1998 · 1254 · «Automação \| Separação \| Tipo \| Produto» → 1846: separa por grupo de produção e cria cartões **"Teste Leo – Cotação"** com responsável Leonardo (TI, terceirizado) [correção: **Achado**: robô de teste ainda ligado, cria cartões de teste] (ROBOS-1998.md:26-38)
- 1998 · 1256 Cotação \| Pronta Entrega \| Liso · «Fluxo \| Cotação \| Fornecedores» → 2016: notifica Abner Pereira (Coord. Tecnologia e Processos) com texto copiado de Artes ("Vamos arrasar nesses layouts!") (ROBOS-1998.md:47-51)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 10; fonte completa: `fontes/e13/automacao-tarefas.md` §P21 (linha 295)):

- Champions V2.1 · Pedido · Formalizado: Dispara a compra por item no Supply (regra 16). Robô: **[PARCIAL]** (só o Supply recebe, 1 evento por item, sem valor). Faixa P18–P21 (`anexos/AUTOMACAO-POR-ETAPA.md:336`)
- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Design V2 · Fechamento de O.S. · Aprovação compras: Fabricado: `os.aprovada_compras` (#14) antes da compra. Quem: GENTE (Compras) · Robô: **[A CONSTRUIR]**. Faixa P20–P21 (`anexos/AUTOMACAO-POR-ETAPA.md:375`)
- Supply V2 · Compras · Solicitações: Ao receber o item (#9): tiragem +2 % (+3 %), fornecedores principal e secundários do produto, prazo de cotação 8 h úteis; **fornecedor não homologado fica fora**. Quem: AUTO · Bitrix: 4546, 4548, 4550, 4582, robô 1810 · Robô: **[PARCIAL]** (malha #9: 284 itens parados na triagem) · trava: trava-D2 (`anexos/AUTOMACAO-POR-ETAPA.md:380`…)
- Supply V2 · Compras · Cotação: `cotar_fornecedor`: com API (XBZ, SPOT/Stricker, Asia) pede preço e estoque; os demais recebem pedido de cotação pelo Zapp (lista de transmissão); gravadora pela técnica; ranking mais barato / mais rápido. Quem: AUTO · Bitrix: 4600, 4604, 4608, 4612, etapas "Cotação… · trava: trava-K6 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:385`)
- Supply V2 · Compras · Fornecedor selecionado: Escolha automática só onde o coordenador de compras deixou (ex.: pronta entrega liso a preço de tabela); fabricado sempre por pessoa. Gera a OC; `compra.emitida` (#15). Quem: GENTE (fabricado) / AUTO (regra) · Bitrix: robô 2468, 4730 · Robô: **[PARCIAL]** (geração da OC existe… (`anexos/AUTOMACAO-POR-ETAPA.md:386`)
- Singu V2 · Cadastro e homologação · Homologação (fornecedor): Prepara o dossiê sozinho (Receita, Escavador, financeira, Street View, Reclame Aqui); decide o coord. de compras **ou** o diretor comercial; provisória vence em 15 dias → bloqueia. Quem: GENTE (decide) / AUTO (dossiê) · Bitrix: 1806 (10 etapas de validação) · Robô: **[PARCIAL]**… · trava: trava-D2 (`anexos/AUTOMACAO-POR-ETAPA.md:514`)
- (função) `cotar_fornecedor` / `emitir_oc` · Supply: Valor total ↔ unitário `Promo_Supply_V2/src/features/cotacoes/hooks/useCotacoes.ts:108`; geração da ordem `src/pages/gerar-ordem/GerarOrdem.tsx:241`; sem cotação automática por API nem lista de transmissão · trava: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:76`)
- (trava) trava-D2 · dinheiro: Beneficiário cadastrado no Singu e **homologado** (coord. de compras ou diretor comercial); provisório só na entrega, até R$ 5.000, 1 compra, 15 dias, nunca antecipado (RPF A6, A7) · trava: **[PARCIAL]**: `Singu_V2/supabase/migrations/20260110000002_baseline_compat_idempotente.sql:1367` (`suppliers.homologado`, `data_homologacao`); provisória e… (`anexos/AUTOMACAO-POR-ETAPA.md:215`…)
- (trava) trava-K6 · mensagens: Mensagem ao fornecedor só pelo canal do cadastro (RPF B2). Ligação inferida (pedido de cotação pelo Zapp) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:264`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 2):

- **Regra 16** (P21): Champions → `pedido.criado` (item liberado) → **"Cotar e comprar {item} (+2%, ou +3% em vidro e porcelana)"**. Prazo **8 h úteis** para a cotação (RN-16). Estado: **[PARCIAL]**: chega ao Supply, um por item, sem valor nem prazo; 284 itens… → **Analista de Compras** · Promo Supply V2 (quadro Compras) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:337`…)
- **Regra 17** (P20→P21): "Liberar compra do fabricado — O.S. {n}" — ver linha completa em P20. **[PARCIAL]** (PND-10) → **Analista de Compras** · Supply · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:338`)

**Cartões do plano de replicação** (8; fonte completa: `fontes/e13/plano-rb.md` §P21 (linha 239)):

- RB-020 (onda 1 · SU · migration): Homologação de fornecedor como tarefa com checklist obrigatório (Receita, Escavador, financeira, Street View, visita…)…
- RB-068 (onda 3 · DS · sem migration): Religa `os.fechada` do Design ao Supply conforme o destino da O.S. fechada (DD-11, pendente; a DEC-05 só decidiu que a cópia fica guardada no Design); libera a compra do fabricado…
- RB-070 (onda 3 · SU · migration): Compra +2% (+3% vidro/porcelana) calculada no servidor, também para gravação externa; mostra vendidas × a comprar…
- RB-071 (onda 3 · SU · migration): Supply recebe valor, prazo e vendedor do Champions; técnica, local e cores estruturados; uma solicitação por item
- RB-072 (onda 3 · SU · migration): Cotação com separação por tipo de produto, cotação de gravação, fornecedor principal/secundário/sugerido e vínculos…
- RB-073 (onda 3 · SU · sem migration): Cotação e ordem de compra ao fornecedor pelo Zapp (lista de transmissão, 6 textos-modelo, filtros, ranking mais rápido)
- RB-078 (onda 3 · SU · migration): Regras de tarefa do Compras: R-16 (cotar e comprar em 8 h úteis), R-17 (liberar compra do fabricado), R-22 (comunicar…
- RB-082 (onda 3 · SU · migration): Insumo de produção separado da revenda; 'compras validadas'; aguardando liberação de coleta

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 8; fonte completa: `fontes/e13/falhas-fa.md` §P21 (linha 183)):

- FA-14 (alta): fornecedor em 4 lugares; nota e homologação já existem no Singu.
- FA-16 (alta): fornecedores 591 → 237 na carga.
- FA-24 (média): Supply fala com a XBZ por engenharia reversa.
- FA-25 (alta): cotação com preço velho.
- FA-26 (**crítica**): cotação ligada a vários pedidos só no painel.
- FA-28 (alta): “fornecedor que o vendedor escreve é sugestão” só no Apps Script.
- FA-33 (alta): 19 cotações apagadas na VPS sem cópia.
- FA-46 (alta): piloto de Compras (84 fornecedores, só transacional) aguarda liberação do dono.


### 3.11.22 P22 — Ordem de compra

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P22 (linha 158); `fontes/e13/n8n-B.md` §P22 (linha 83)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-131 · Enviar Mensagem Ordem de Compras Fornecedor (`TmqT0yI0Tn04_siQgkFQ_`) | ativo | Manda ao fornecedor pelo WhatsApp comercial o fechamento do pedido ("frete por nossa conta, iremos coletar") e, 3 s depois, pede para confirmar a chave PIX. | "Confirma" a chave PIX perguntando ao fornecedor pelo WhatsApp (contra REGRAS-PAGAMENTO A10). | Supply (OC pelo Zapp); chave validada no Singu; pagamento no Finance | RB-073 (cita N2-131); RB-015 (cita N2-131) | `fontes/n8n/N8N-N2.md:70` |
| N2-151 · Integração Bitrix24 com API de 2 Fornecedores (`WKC0KViNvm9RCwc2`) | ativo | Recebe do Bitrix a chamada de "novos pedidos a fornecedores" e não faz nada. | Só o gatilho, sem nenhum passo (ativo e vazio). | Supply (pedido às APIs XBZ/SPOT) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-215) | `fontes/n8n/N8N-N2.md:90` |
| N2-168 · notificação-material-aguardando-compra (`nB1lu9RhLzCUJIwz`) | inativo | Avisava no chat do Bitrix "Materiais aguardando compra há mais de 24 horas". | Lia a planilha de Ordens de Compra; aviso pelo Bitrix. | Supply + Zapp (DD-65) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-078, regra R-16) | `fontes/n8n/N8N-N2.md:107` |
| Integração Bitrix24 com API de 2 Fornecedores (`WKC0KViNvm9RCwc2`) | Sim | Só tem o nó de entrada: recebe a chamada do Bitrix (novos pedidos a fornecedores) e não faz nada | Ativo e vazio: sem resposta e sem gravação (N3:14, :35) | Supply (pedido ao fornecedor) — desligar | RB-215 (pelo papel) | `fontes/n8n/N8N-N3.md:35` |
| notificação-material-aguardando-compra (`nB1lu9RhLzCUJIwz`) | Não | Recebe pedidos vindos de planilha e posta no chat do Bitrix "materiais aguardando compra há mais de 24 horas", por mês | Fonte é planilha; token do Bitrix escrito (N3:186) | Supply (fila de compra com prazo) + aviso pelo Zapp | RB-078 (pelo papel: prazo de cotar e comprar) | `fontes/n8n/N8N-N3.md:62` |
| Solicitar Pedido SPOT (`bpe6eGB5Yu0XvlDs`) | Sim (versão em execução ≠ rascunho) | Robô da ordem de compra: lê o SKU SPOT, autentica e cria o pedido na SPOT (item simples, sem amostra, PIX); grava o nº do pedido e o status no card | Chave SPOT na URL e token do Bitrix (N3:160; N4:160); a versão em execução não monta a mensagem de sucesso (N4:64); webhook sem senha (N4:183); nenhuma execução desde 04/12 | Supply (OC ao fornecedor, integração SPOT) | RB-215 | `fontes/n8n/N8N-N3.md:256`; `fontes/n8n/N8N-N4.md:64` |
| Solicitar Pedido XBZ via Bitrix24 (`wvjTscMEAeP0pHdZ`) | Sim | Robô da ordem de compra: acha o código XBZ (cache no produto ou busca na API) e envia o pedido à XBZ (mesmo tipo de pagamento e de entrega sempre); grava nº e status no card | Defeito provável: sem código em cache, o caminho passa pelo nó «Extrair CodigoXbz», que está desativado — o pedido não sai e o card fica sem explicação (N4:65); token XBZ e token do Bitrix escritos (N3:161) | Supply (integração XBZ) + Gifts (códigos XBZ) | RB-215 | `fontes/n8n/N8N-N3.md:257`; `fontes/n8n/N8N-N4.md:65` |
| Cancelar Pedido SPOT (`sZioc7vi6y9h7Sg2`) | Sim (versão em execução ≠ salva) | Robô da ordem de compra: cancela o pedido na SPOT com motivo fixo "pedido do cliente"; marca "ANULADA" e comenta, ou comenta o erro (também P24) | A versão em execução lê o parâmetro `CodigoPedido`; a salva lê `NumeroPedido` — publicar a salva sem ajustar o Bitrix para o cancelamento (N5:15, :40); chave SPOT na URL; webhook sem autenticação | Supply (cancelar pedido ao fornecedor, com confirmação humana) | sem cartão — NÃO VERIFICADO (RB-215 cobre só o pedido) | `fontes/n8n/N8N-N5.md:40` |
| Cancelar Pedido XBZ via Bitrix24 (`cOU48PCeRzLBNlEl`) | Sim | Cancela o pedido na XBZ e interpreta as respostas (conta bloqueada, em separação/finalizado, número inválido, erros); grava e comenta no card (também P24) | Dá "sucesso" com HTTP 200 + número do pedido mesmo sem o status "CANCELADO" — risco de falso sucesso (N5:15, :41); token XBZ no cabeçalho; webhook sem autenticação | Supply (cancelar pedido ao fornecedor) | sem cartão — NÃO VERIFICADO (RB-215 cobre só o pedido) | `fontes/n8n/N8N-N5.md:41` |

Também tocam o passo (linha completa no passo indicado): N2-150 · Inserir Vendas no Banco + Update (`PDEyzpAkA617YF2c`) → P14.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (5 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P22 (linha 182)):

- Solicitação \| Revenda (2212) · 1580 · «✅ Fornecedor \| Selecionado» → 2468: move cópias e original para o Histórico 1588 e **cria a Ordem de Compra (2216)** funil 1596 «✅ Ordem \| Compra» (observadora Danila Silva, coordenadora financeira — no Bitrix: Diretora - Financeiro) [**3008 apagado** (copiaria os produtos)] (ROBOS-2212.md:62-78; VAL:36)
- Ordem \| Compra (2216) · 1596 Compras \| Pronta Entrega \| Liso · «✅ Ordem \| Compra» → 3060: copia do cadastro do fornecedor tipo/chave PIX, favorecido e "PIX validado" [**3162 e 4340 apagados**; desligado: **Sim**: mensagem direta ao comprador] (ROBOS-2216.md:15-22; RES:36)
- 2216 · 1596 · «⚡ Pedido \| Automático» → 3062: faz o pedido automático na XBZ ou na SPOT pelo n8n (SPOT com endereço do cliente ou do fornecedor) e marca pagamento "100% antecipado à vista" [3 chamadas n8n prod `<mascarado>`] (ROBOS-2216.md:24-41; VAL:37)
- 2216 · 1596 · «⚡ Pedido \| Semi-automático» → 3064: manda o pedido ao fornecedor (WhatsApp pelo n8n com valor e chave PIX; e-mail pelo BizProc); sem escolha, volta [**3214 apagado** (e-mail); n8n prod `<mascarado>`] (ROBOS-2216.md:43-67)
- 2216 · 1596 · «⛔ Solicitar \| Cancelamento \| Pedido» → 3076: cancela o pedido XBZ (produção) ou SPOT (**URL de teste**) e volta para «Ordem \| Compra» [n8n prod (XBZ) e **URL de teste** (SPOT) `<mascarado>`] (ROBOS-2216.md:108-118; VAL:37)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 5; fonte completa: `fontes/e13/automacao-tarefas.md` §P22 (linha 315)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Supply V2 · Compras · Fornecedor selecionado: Gera a OC; `compra.emitida` (#15). Robô: **[PARCIAL]**. Faixa P21–P22 (`anexos/AUTOMACAO-POR-ETAPA.md:386`)
- Supply V2 · Compras · Ordem emitida: Envia o pedido ao fornecedor pelo Zapp; `pagamento.solicitado` (#16) com todas as parcelas e o gatilho de cada uma → Finance (regra 1). Quem: AUTO · Bitrix: robô 3066 → 1136; 4566 · Robô: **[DEFEITO]**: pagamento criado dentro do Supply (`…20261113122251_…sql:228`). Faixa P22–P23 · trava: trava-D1; trava-K6 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:387`)
- (trava) trava-D1 · dinheiro: Só o Finance executa pagamento; robô de outro sistema só pede (`pagamento.solicitado`) (RPF A1, plano-D1) · trava: **[DEFEITO]**: o Supply cria o pagamento dentro dele mesmo… (`anexos/AUTOMACAO-POR-ETAPA.md:214`…)
- (trava) trava-K6 · mensagens: Mensagem ao fornecedor só pelo canal do cadastro. Ligação inferida (envio do pedido pelo Zapp) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:264`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (11; fonte completa: `fontes/e13/plano-rb.md` §P22 (linha 254)):

- RB-008 (onda 1 · SU · migration): O Supply deixa de pagar: troca o botão 'pago' por pedido de pagamento (`pagamento.solicitado`) com todas as parcelas e…
- RB-017 (onda 1 · FI · sem migration): Desliga no Finance a tela de pedido de compra (Compras é no Supply), sem apagar código nem a tabela (deduzido)
- RB-019 (onda 1 · SU · migration): Pedido de compra cancelado não pode ser excluído e cancelar exige motivo (deduzido)
- RB-021 (onda 1 · SU · migration): Empresa compradora na OC (3 empresas) + integração XBZ por empresa; o pedido de pagamento leva a mesma empresa…
- RB-025 (onda 1 · SU · migration): Adoção do promo-tarefas no Supply: quadro Compras, regra R-02 (enviar comprovante) e robôs do §3.4 (deduzido)
- RB-070 (onda 3 · SU · migration): Compra +2% (+3% vidro/porcelana) calculada no servidor, também para gravação externa; mostra vendidas × a comprar…
- RB-073 (onda 3 · SU · sem migration): Cotação e ordem de compra ao fornecedor pelo Zapp (lista de transmissão, 6 textos-modelo, filtros, ranking mais rápido)
- RB-074 (onda 3 · SU · migration): Supply emite `compra.emitida`, `os.aprovada_compras` e `compra.primeira_peca_pronta` (deduzido)
- RB-075 (onda 3 · SU · migration): Material de evento marcado na compra e status do pedido por fornecedor (Asia Import, Só Marcas, secundário) respeitando…
- RB-078 (onda 3 · SU · migration): Regras de tarefa do Compras: R-16 (cotar e comprar em 8 h úteis), R-17 (liberar compra do fabricado), R-22 (comunicar…
- RB-082 (onda 3 · SU · migration): Insumo de produção separado da revenda; 'compras validadas'; aguardando liberação de coleta

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 7; fonte completa: `fontes/e13/falhas-fa.md` §P22 (linha 196)):

- FA-14 (alta): pedido de compra em 5 lugares; botão “Pedir Reposição” do Gifts chama função inexistente.
- FA-16 (alta): ordens de compra abertas sem carga no corte.
- FA-18 (alta): compra em dobro (item chega do Champions e do Design).
- FA-24 (média): formato de pedido SPOT não chegou ao Supply; carrinho XBZ não oficial.
- FA-26 (**crítica**): ~3.350 itens de compra no painel (777 aguardando) × 34 pedidos no Supply.
- FA-27 (alta): pedidos XBZ/SPOT disparados por webhook sem autenticação.
- FA-29 (alta): código do fornecedor por cor (pedido XBZ falhou com 406); planilhas 2024–2026 fora da migração.


### 3.11.23 P23 — Pagar fornecedor

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P23 (linha 169); `fontes/e13/n8n-B.md` §P23 (linha 94)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-1 · [1.1] CP - Verifica se tem todas informacoes (`AM9DfoP5IiZVWw3c`) | ativo | Sub-fluxo que confere se o pedido de pagamento PIX tem valor, chave PIX, favorecido e banco; devolve "liberado" ou o que falta; não grava nada. | Só o PIX é conferido (boleto passa sem checagem); não trava pagamento duplicado (o plano registra isso no RB-009). | Finance | RB-009 (cita N1-1) | `fontes/n8n/N8N-N1.md:26` |
| N1-3 · [1] Financeiro - recebe ordem (`VbWHMhZzVud5LfjH`) | ativo | Webhook chamado pelo card do Bitrix: paga PIX ou boleto ao fornecedor por outro n8n (Sicoob, Inter, Transfeera), anexa o comprovante, move o card para pago/falhou com o motivo; também emite boleto de cobrança. | Grava uma "marca" do pagamento no Redis mas nunca a consulta antes de pagar: sem trava contra pagar duas vezes (contradição C2); paga na chave digitada no card, sem comparar com a cadastrada (C1); webhook sem autenticação; senha de embaralhamento fixa nos nós «Code in JavaScript», «criptografa informacoes», «Code in JavaScript2». | Finance (P23 e boleto P40); aviso de "pago" pelo Supply via Zapp (DD-43) | RB-008 (cita N1-3); RB-009 a RB-016 (pagamento); boleto: RB-143 (função) | `fontes/n8n/N8N-N1.md:28` |
| N1-8 · [3] Financeiro - Gerador de comprovante (`v3VchtT92n1UZ2Kq`) | ativo | Monta o comprovante (Sicoob, Inter ou Transfeera; PIX ou boleto) em HTML, gera a imagem no Gotenberg e devolve ao n8n de pagamentos. | O comprovante é gerado pela Promo, não é o emitido pelo banco; webhook sem autenticação. | Finance | RB-011 (cita N1-8) | `fontes/n8n/N8N-N1.md:33` |
| N1-49 · Baixa Pagamento - Comprovante (`zMQv0mrlu7PfNazl`) | ativo | Recebe o comprovante do Painel Financeiro, salva no Google Drive e marca o pagamento como PAGO na tabela de pagamentos diários (Supabase da VPS). | Webhook aberto a qualquer site (CORS "*") e sem autenticação: qualquer um que saiba o endereço marca pagamento como pago (C3); chave do Supabase da VPS no nó «Supabase - Gravar PAGO». | Finance | RB-011 (cita N1-49) | `fontes/n8n/N8N-N1.md:74` |
| N2-125 · Enviar Comprovante de Pagamento Fornecedor (`x0WywTTzsjf7vxauu14Z1`) | ativo | Do card de pagamento (SPA 1136) manda ao fornecedor pelo WhatsApp comercial "PIX realizado", cada comprovante e o pedido para liberar a coleta. | Com vários comprovantes a frase de confirmação sai uma vez por comprovante; dois caminhos (N2-125 e N2-126) mandam o mesmo comprovante (contra REGRAS-PAGAMENTO B2/DD-43). | Supply envia uma vez pelo Zapp depois do "pago" do Finance | RB-013 (cita N2-125) | `fontes/n8n/N8N-N2.md:64` |
| N2-126 · Enviar Comprovante de Pagamento Ordem Compras (`aS2T2eb3Gl_GqKdUqQgAX`) | ativo | Cópia da N2-125 para o card de Ordem de Compras (SPA 2216). | Mesmo defeito da N2-125; segundo caminho para o mesmo comprovante. | Supply (DD-43) | RB-013 (cita N2-126) | `fontes/n8n/N8N-N2.md:65` |
| N2-169 · notificacao-pagamento-realizado (`ftBej5v9VhQDOrjp`) | inativo | Montava "Pagamento Solicitado" (fornecedor, valor integral / 50% entrada / 50% restante, chave PIX, favorecido) e mandava no chat do Bitrix. | Chave PIX e favorecido expostos num chat (contra A10 e DD-07). | Supply pede, Finance paga (DD-10, DD-43, RN-21) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-008) | `fontes/n8n/N8N-N2.md:108` |
| Integração Bitrix24 - Banco Inter (`Csrhobs8yljqxKBo`) | Arquivado | Protótipo: token do Inter (produção e sandbox), consulta de saldo **em produção**, PIX e boleto de teste em sandbox (também P40) | Chave privada, certificado, client id e segredo de produção do Inter escritos no nó «Banco Inter Produção» — legíveis mesmo arquivado (N3:12, :34, :173; N5:62) | Finance (pagamento e boleto pelo banco) | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N3.md:34`; `fontes/n8n/N8N-N5.md:62` |
| notificacao-pagamento-realizado (`ftBej5v9VhQDOrjp`) | Não | Formata "pagamento realizado" (fornecedor, cliente, produto, valores) e posta no chat de Compras do Bitrix | Token do Bitrix escrito (N3:187) | Finance avisa "pago" → Supply, pelo Zapp | RB-013 (pelo papel: comprovante ao Compras) | `fontes/n8n/N8N-N3.md:63` |
| notificacao-solicitar-pagamentos (`XRQW5BtX7mCDEjZN`) | Não | Formata "Pagamento Solicitado" (total ou parcial/sinal) e posta no chat do Financeiro | Token do Bitrix escrito (N3:191) | Finance (fila de pagamentos); Supply pede | RB-009 (pelo papel) | `fontes/n8n/N8N-N3.md:67` |
| PIX - Validacao (`zIIqqtHdpeU17O9q`) | Sim | Robô da SPA de pagamentos: normaliza a chave PIX, procura na tabela de chaves de fornecedor e, pelo estado (validada, em validação, bloqueada, desativada, nova), comenta, aciona Compras e move o card para "Pagamento Autorizado" | **Grave:** os 3 UPDATE (nós «Chave Valida», «Chave Validada», «Chave Bloqueada») não têm filtro — validar uma chave valida **todas**, inclusive bloqueadas; um bloqueio volta todas para "em validação" (N3:10, :74); sem espera de 24 h, videochamada nem titular = CNPJ (N3:122); nenhuma execução desde 04/12 | Finance (pagar só na chave validada) + Singu (chave na ficha do fornecedor) | RB-015; RB-016 | `fontes/n8n/N8N-N3.md:74` |
| Sync Contas a Pagar -> pagamentos_diarios (`HFYoOtPpwOtZJsNR`) | Sim | A cada 3 min (7h–19h, seg–sex) lê a planilha "Contas a Pagar" e copia para a tabela de pagamentos diários do banco da VPS | Lê só Janeiro–Novembro, com ano 2026 fixo: dezembro não chega ao Painel Financeiro (N3:15, :269; N4:19, :77) | Finance (fila de contas a pagar; a planilha some) | RB-009 | `fontes/n8n/N8N-N3.md:269`; `fontes/n8n/N8N-N4.md:77` |
| Valida Chave Pix (`HXSznVUM3oFYY766`) | Arquivado | Só o gatilho: rascunho da validação de chave PIX que ninguém terminou | Vazio (1 nó) (N4:42) | Finance (pagar fornecedor só na chave validada) | RB-015 (pelo papel) | `fontes/n8n/N8N-N4.md:42`; `fontes/n8n/N8N-N5.md:84` |
| webhook - atualizacoes (`jCkgUxGcuDPOKyEG`) | Sim | Recebe o retorno do Banco Inter (pagamento) e repassa o movimento ao serviço de pagamentos (`<mascarado>`) | A conferência de pagamento duplicado (Redis / "PAGAMENTO INICIADO") está solta, sem uso (N3:288; N4:18); webhook sem senha (N4:183); nenhuma execução desde 04/12 (N4:96) | Finance (conciliação do pagamento ao fornecedor) | RB-012 | `fontes/n8n/N8N-N3.md:288`; `fontes/n8n/N8N-N4.md:96` |

Também tocam o passo (linha completa no passo indicado): N2-131 · Enviar Mensagem Ordem de Compras Fornecedor (`TmqT0yI0Tn04_siQgkFQ_`) → P22.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (10 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P23 (linha 194)):

- Ordem \| Compra (2216) · 1596 · «⏱ Pedido Realizado \| Ag. Pagamento» → 3066 (só 1ª vez): cria a solicitação de pagamento em Contas a Pagar \| Diário (1136) funil 104 — prioridade ALTA → «⚠ Solicitação \| Pag \| Urgente», senão «⚡… (ROBOS-2216.md:69-84; VAL:37)
- Contas a Pagar \| Diário (1136) · 104 Contas \| Pagar \| PIX · «⚠ Solicitação \| Pag \| Urgente» → 1270: pagamento a fornecedor **acima de R$ 3.000** → aprovação de **Abner Pereira (Coord. Tecnologia e Processos)**, botões "Pagamento Autorizado/Recusado", aviso no… [desligado: **Sim**: laço de lembrete a cada 10 min; correção: CONFIRMADA na tela, mas **desatualizada**: o teto de R$ 3.000 foi revogado pela **DD-43**; a alçada vigente é até R$ 5.000 analista…] (ROBOS-1136.md:15-40; VAL:39, VAL:67; RES:34)
- 1136 · 104 · «⚡ Solicitação \| Pag \| Diário» → 1272: igual ao 1270 [desligado: **Sim**: laço de lembrete; correção: igual ao 1270 (DD-43)] (ROBOS-1136.md:42-67)
- 1136 · 104 · «⚠ Automação \| Validar \| PIX» → 2028: se aprovado, manda validar a chave PIX; se não, volta à etapa anterior com o comentário "Aguardando Aprovação da Diretoria" [webhook 2 prod `<mascarado>` (validar PIX); **não chama o 4764**; correção: CORRIGIDA: o anexo dizia "2028 → BizProc 4764"; o 4764/4766 é manual e nenhum robô o chama] (ROBOS-1136.md:69-80; VAL:39, VAL:68)
- 1136 · 104 · «✅ Pagamento \| Autorizados» → 1274: comenta e avisa Abner Pereira "Pagamento Liberado" (ROBOS-1136.md:82-86)
- 1136 · 104 · «⚡ Pagamento \| Automático» → 1276: mandaria pagar o PIX automaticamente [n8n **URL de teste** `<mascarado>`; correção: CONFIRMADA (URL de teste)] (ROBOS-1136.md:88-91; VAL:39)
- 1136 · 104 · «✅ Pagamento \| Realizado» → 1280: move a Ordem de Compra (2216) para «✅ Pagamento Realizado» com o comprovante e avisa o solicitante [correção: CORRIGIDA: o 1280 é da 1136, **não** da 2216] (ROBOS-1136.md:93-104; VAL:11, VAL:37)
- 1136 · 104 · «▶ Enviar \| Comprovante \| Pag» → 1746: envia o comprovante ao fornecedor (WhatsApp pelo n8n / e-mail pelo BizProc); vale de colaborador → avisa o colaborador [**3214 apagado**; n8n prod `<mascarado>` (2 chamadas); correção: CONFIRMADA: duplica o envio feito pelo 3096] (ROBOS-1136.md:106-122; VAL:52)
- 1136 · 912 Contas \| Pagar \| Boletos · «Pagamento \| Automático» → Robô simples "Webhook de saída": manda boleto (valor, código, arquivo, favorecido, CNPJ, banco, vencimento) para pagamento [webhook 2 prod `<mascarado>`] (ROBOS-1136.md:125-135; VAL:39)
- Ordem \| Compra (2216) · 1596 · «⚡ Enviar Pagamento \| Fornecedor» → 3096: envia o comprovante ao fornecedor (WhatsApp/e-mail) [**3214 apagado**; n8n prod `<mascarado>` (2 chamadas); correção: CONFIRMADA (envio duplicado com o 1746)] (ROBOS-2216.md:86-98; VAL:52)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 41; fonte completa: `fontes/e13/automacao-tarefas.md` §P23 (linha 329)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Supply V2 · Compras · Ordem emitida: `pagamento.solicitado` (#16) → Finance (regra 1). Robô: **[DEFEITO]** (`…20261113122251_…sql:228`). Faixa P22–P23 · trava: trava-D1 (`anexos/AUTOMACAO-POR-ETAPA.md:387`)
- Supply V2 · Compras · Pago pelo Finance: Ao receber `pagamento.efetuado` (#17): move e **envia o comprovante ao fornecedor pelo Zapp, uma vez**, em nome do comprador; prazo de produção conta do aceite. Quem: AUTO · Bitrix: robôs 1746/3096 (mandavam 2 vezes) · Robô: **[A CONSTRUIR]** (malha #17). Faixa P23–P24 · trava: trava-K6 (`anexos/AUTOMACAO-POR-ETAPA.md:388`)
- Estoki V2 · Triagem · Aprovadas: `triagem.ok` (#22) → Finance libera o saldo do fabricado (regra 24), Fast agenda (25), Supply e Champions. Quem: AUTO · Robô: **[A CONSTRUIR]**. Anexo marca P29→P23 e P31 · trava: trava-D7 (`anexos/AUTOMACAO-POR-ETAPA.md:435`)
- Finance V2 · Contas a Pagar · Futuras / aguardando gatilho: Parcela cujo gatilho não chegou (saldo do fabricado espera `triagem.ok`; liso espera recebimento) — o evento a move sozinha. Quem: AUTO · Bitrix: 1878 · Robô: **[A CONSTRUIR]** · trava: trava-D7 (trava-T5) (`anexos/AUTOMACAO-POR-ETAPA.md:468`…)
- Finance V2 · Contas a Pagar · Solicitação (urgente / diária): Ao receber `pagamento.solicitado` (#16): monta parcela, vencimento, empresa pagadora, abate crédito do fornecedor; checa trava-D2, trava-D7, trava-D8, trava-D9. Quem: AUTO · Bitrix: robô 3066 · Robô: **[A CONSTRUIR]** · trava: trava-D2, trava-D7, trava-D8, trava-D9, trava-D10, trava-D11 (`anexos/AUTOMACAO-POR-ETAPA.md:473`)
- Finance V2 · Contas a Pagar · Validar chave: trava-D3/trava-D4 automáticas; chave nova → Bloqueado + "Validar chave por videochamada". Quem: AUTO (trava) / GENTE (vídeo, só na troca) · Bitrix: 4764/4766, robô 2028 (saem da TI, divergência 3 do BX-B2) · Robô: **[A CONSTRUIR]**; n8n atual **[DEFEITO]** · trava: trava-D3, trava-D4 (`anexos/AUTOMACAO-POR-ETAPA.md:474`)
- Finance V2 · Contas a Pagar · Aguardando aprovação: Tarefa pela alçada: Clarkson até R$ 5.000, Danila acima (soma do dia). Quem: GENTE · Bitrix: robôs 1270/1272 (teto revogado) · Robô: **[PARCIAL]** (`RegistrarPagamentoDialog.tsx:63-70`) · trava: trava-D5, trava-D6 (`anexos/AUTOMACAO-POR-ETAPA.md:475`)
- Finance V2 · Contas a Pagar · **Pagar**: **Mover = aprovar** se quem move tem a alçada; `pagar_pix`/`pagar_boleto` com a chave `compra:parcela` (§2.2). Quem: GENTE (1 movimento) → AUTO · Bitrix: etapas "Pagamento Autorizado / Automático" · Robô: **[PARCIAL]** (`asaas-proxy/index.ts:732-800` sem travas) · trava: trava-T1 a trava-T9 (linhas abaixo) (`anexos/AUTOMACAO-POR-ETAPA.md:17`…)
- Finance V2 · Contas a Pagar · Pago: Comprovante obrigatório; `pagamento.efetuado` (#17) ao Supply. Quem: AUTO · Bitrix: "Pagamento Realizado", "Enviar Comprovante" · Robô: **[A CONSTRUIR]** · trava: trava-D13 (`anexos/AUTOMACAO-POR-ETAPA.md:477`)
- Finance V2 · Contas a Pagar · Não realizado: Motivo padronizado; tarefa ao analista; nova tentativa só depois de checar duplicidade. Quem: GENTE · Bitrix: "Pagamento Não Realizado" · Robô: **[A CONSTRUIR]** · trava: trava-D9 (`anexos/AUTOMACAO-POR-ETAPA.md:478`)
- Finance V2 · Contas a Pagar · Arquivado: Conciliação com o extrato. Quem: AUTO · Bitrix: "Arquivar Comprovante", Conciliação 1432 · Robô: **[PARCIAL]** (tabela `regras_conciliacao`; executor NÃO VERIFICADO). Anexo marca P23 e P40 (`anexos/AUTOMACAO-POR-ETAPA.md:479`)
- Singu V2 · Cadastro e homologação · (campo chave PIX): Ao mudar: `fornecedor.chave_pix.trocada` (#44), bloqueio de 24 h, tarefa de videochamada ao **Compras** (recomendação da DEC-19, pendente; o anexo de tarefas punha o Financeiro); a gravação fica na ficha do Singu e o Financeiro confere; `…validada` libera. Quem: AUTO + GENTE (vídeo) · Bitrix: 4764/4766 · Robô: **[A CONSTRUIR]** · trava: trava-D3, trava-D4 (`anexos/AUTOMACAO-POR-ETAPA.md:515`)
- (função) `pagar_pix` / `pagar_boleto` · Finance: `Promo_Finance_V2/supabase/functions/asaas-proxy/index.ts:732-800` (`transferir_pix`, idempotência reservada no banco antes do envio): paga, mas a chave PIX vem digitada e sem nenhuma trava da §2 · trava: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:73`)
- (trava) trava-T1: Chave PIX = a cadastrada e validada no Singu? Não → Bloqueado: chave + tarefa "Validar chave" (= trava-D3) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:189`…)
- (trava) trava-T2: Titular da chave = CNPJ do fornecedor? Não → Bloqueado: titular (= trava-D3) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:190`…)
- (trava) trava-T3: Chave trocada há < 24 h ou sem videochamada gravada → Bloqueado: troca de chave, até as duas condições (= trava-D4) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:191`…)
- (trava) trava-T4: Fornecedor homologado? (provisório: só na entrega, ≤ R$ 5.000, 15 dias) Não → Bloqueado: homologação (= trava-D2) · trava: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:192`…)
- (trava) trava-T5: Gatilho da parcela cumprido? (saldo do fabricado: `triagem.ok`; liso: recebimento conferido; gravação externa: coleta liberada; importadora: a condição dela) Não → volta para "Futuras" (= trava-D7) · trava: **[A CONSTRUIR]**: `triagem.ok` (#22) inexistente (`anexos/AUTOMACAO-POR-ETAPA.md:193-194`…)
- (trava) trava-T6: Há OCF aberta deste fornecedor/compra? Sim → Bloqueado: OCF, saldo retido (= trava-D8) · trava: **[A CONSTRUIR]**: nenhuma tabela de ocorrência de fornecedor (só `ocorrencias_perda` no Estoki) (`anexos/AUTOMACAO-POR-ETAPA.md:195`…)
- (trava) trava-T7: Já existe pagamento desta `compra:parcela`? Sim → Bloqueado: duplicidade (= trava-D9) · trava: **[PARCIAL]**: idempotência no Asaas (`asaas-proxy/index.ts:733-760`); chave `compra:parcela`: sem resultado (`anexos/AUTOMACAO-POR-ETAPA.md:196`…)
- (trava) trava-T8: Alçada: ≤ R$ 5.000 Clarkson ou Danila; > R$ 5.000 só Danila; soma do dia do mesmo fornecedor. Tem → confirmação na tela (valor, fornecedor, chave, parcela) = aprovação registrada; não tem → "Aguardando aprovação" + tarefa (o mover não paga) (= trava-D5) · trava: **[PARCIAL]**: `RegistrarPagamentoDialog.tsx:63-70` + teste `alcada.test.tsx:139`: um aprovador acima de um valor, sem Clarkson/Danila nem soma do dia (`anexos/AUTOMACAO-POR-ETAPA.md:197-200`…)
- (trava) trava-T9: Quem aprova não é quem pediu (Compras nunca aprova); senão → Aguardando aprovação de outra pessoa (= trava-D6) · trava: **[PARCIAL]**: `check_workflow_sod` existe só para o workflow de compra do Supply (`20260513190856_…sql:89`) (`anexos/AUTOMACAO-POR-ETAPA.md:201`…)
- (trava) fim do fluxo: Tudo ok → `pagar_pix` com chave `compra:parcela` → "Pago" → comprovante anexado → `pagamento.efetuado` ao Supply; falha no banco → "Não realizado" com motivo padronizado (nunca reenvia sozinho sem checar trava-T7). Fonte das regras: RPF A1–A10, B1–B7, C3; DD-43; DD-48 (`anexos/AUTOMACAO-POR-ETAPA.md:202-206`)
- (trava) trava-D1 · dinheiro: Só o Finance executa; outro sistema só pede (RPF A1, plano-D1) · trava: **[DEFEITO]** (`auto_create_pagamento_on_delivery`, `…20261113122251_…sql:228`) (`anexos/AUTOMACAO-POR-ETAPA.md:214`…)
- (trava) trava-D2 · dinheiro: Beneficiário homologado; provisório limitado (RPF A6, A7) · trava: **[PARCIAL]** (`Singu_V2/…20260110000002_…sql:1367`) (`anexos/AUTOMACAO-POR-ETAPA.md:215`…)
- (trava) trava-D3 · dinheiro: Chave PIX = a cadastrada e validada; titular = CNPJ; mesma checagem para favorecido e CNPJ de boleto; chave usada gravada no pagamento (RPF A10) · trava: **[A CONSTRUIR]**: Finance valida só o formato (`src/components/asaas/TransferenciaPixDialog.tsx:66`); Singu sem tabela de chave/troca; fluxo n8n "PIX … (`anexos/AUTOMACAO-POR-ETAPA.md:216`…)
- (trava) trava-D4 · dinheiro: Troca de chave: 24 h de espera **e** videochamada gravada, guardada para sempre na ficha do Singu (RPF A10, C3) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:217`…)
- (trava) trava-D5 · dinheiro: Alçada registrada antes de pagar: até R$ 5.000 Clarkson; acima, só Danila; sobre o total da OC e a soma do dia do mesmo fornecedor (RPF A9, DD-43) · trava: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:218`…)
- (trava) trava-D6 · dinheiro: Quem pediu não aprova; Compras não aprova nem vê a visão do Financeiro (plano-D1, DD-43; segregação `check_workflow_sod`) · trava: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:219`…)
- (trava) trava-D7 · dinheiro: Gatilho da parcela: sinal do fabricado até 50 %; **saldo só depois da triagem aprovada**; liso: recebimento conferido; gravação externa: coleta liberada; importadoras pela condição delas (XBZ/SPOT integral antes) (RPF A3, A5, B1, DD-48) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:220`…)
- (trava) trava-D8 · dinheiro: Sem OCF aberta: saldo retido enquanto houver ocorrência do fornecedor (RPF A4, RN-34) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:221`…)
- (trava) trava-D9 · dinheiro: Sem duplicidade: uma conta por parcela (`compra:parcela` única) e `idempotency_key` no banco; manual só fecha com comprovante (RPF B1, B3) · trava: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:222`…)
- (trava) trava-D10 · dinheiro: Valor = o da parcela da OC, já abatido o crédito com o fornecedor (RPF B7; tolerância zero: proposta) · trava: estado NÃO VERIFICADO (fora da §2.4) (`anexos/AUTOMACAO-POR-ETAPA.md:223`)
- (trava) trava-D11 · dinheiro: Empresa pagadora = a que o fornecedor exige (ex.: SPOT paga pela empresa que comprou) (RPF B6) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:224`)
- (trava) trava-D12 · dinheiro: **Sem teto de valor** (o robô não inventa teto; o de R$ 3.000 está revogado) (RPF A8) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:225`)
- (trava) trava-D13 · dinheiro: Recusa exige motivo e avisa quem pediu; sem aprovação o sistema não deixa marcar "pago" (RPF B4) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:226`)
- (trava) trava-D14 · dinheiro: Interruptor "pagamento automático" no Finance: desligado, os robôs só criam a tarefa (proposta) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:227`)
- (trava) trava-C6 · cancelamento: Pagamento enviado não se cancela: vira estorno = novo pagamento com a coordenadora financeira (trava-D5) · trava: estado NÃO VERIFICADO (fora da §2.4) (`anexos/AUTOMACAO-POR-ETAPA.md:253`)
- (trava) trava-K5 · dados: Valor e dados de fornecedor de uma tarefa do Financeiro não vão para cópia/mensagem de quem não é do Financeiro (`campos_visiveis` por papel) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:263`…)
- (trava) trava-K6 · mensagens: Mensagem ao fornecedor só pelo canal do cadastro; **comprovante uma vez só, pelo Compras** (RPF B2; o Bitrix mandava duas vezes: robôs 1746 + 3096) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:264`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 5):

- **Regra 1** (P23): Supply → `pagamento.solicitado` (compra emitida; uma solicitação por compra, com todas as parcelas) → **"Pagar fornecedor {fornecedor} — OC {n}, parcela {k}"**; fecha com `pagamento.efetuado` + comprovante (`conclusao = por_evento`). Prazo… → **Financeiro – Contas a Pagar…** · Promo Finance V2 (quadro Contas a Pagar) · Zapp: Sim, mas… (`anexos/TAREFAS-KANBAN-CALENDARIO.md:322`…)
- **Regra 2** (P23): Finance → `pagamento.efetuado` (com comprovante) → **"Enviar comprovante ao fornecedor pelo Zapp (uma vez)"**. Prazo: proposta 4 h úteis. Estado: **[A CONSTRUIR]** (malha #17) → **Compras: comprador da OC (DD-43)** · Promo Supply V2 (quadro Compras) · Zapp: Sim (cópia); o envio ao fornecedor sai pelo Zapp (`anexos/TAREFAS-KANBAN-CALENDARIO.md:323`…)
- **Regra 24** (P29→P23): Estoki → `triagem.ok` (fabricado) → **"Pagar saldo do fabricado — OC {n}"** (mesma alçada da regra 1). O 2º pagamento é feito depois da triagem aprovada no Estoki (DD-48, decidida pelo dono em 06/12/2026). Prazo: vencimento da parcela; retido se houver ocorrência aberta (RN-34) → **Clarkson Gabriel (Analista Financeiro) até R$ 5.000 / Danila Silva (Coord.…** · Finance (Contas a Pagar) · Zapp: Sim, com a aprovação travada (como a regra 1) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:345`…)
- Fila 32–41: `fornecedor.chave_pix.trocada` → **"Validar chave por videochamada"** (DD-43) → **Financeiro (quem faz a videochamada — Financeiro ou Compras — é decisão…** · Finance (Contas a Pagar: "Validar troca de chave PIX") · Zapp: Sim; escolher a chave PIX fica travado no Zapp (`anexos/TAREFAS-KANBAN-CALENDARIO.md:362`…)
- (quadro) Contas a Pagar também recebe: "Contas a pagar da semana (segunda, 07 h)" e "Boleto a pagar vencendo" — sem passo; listados em "Itens sem passo" → **—** · Finance · Zapp: — (`anexos/TAREFAS-KANBAN-CALENDARIO.md:302`)

**Cartões do plano de replicação** (14; fonte completa: `fontes/e13/plano-rb.md` §P23 (linha 272)):

- RB-008 (onda 1 · SU · migration): O Supply deixa de pagar: troca o botão 'pago' por pedido de pagamento (`pagamento.solicitado`) com todas as parcelas e…
- RB-009 (onda 1 · FI · migration): O Finance recebe `pagamento.solicitado` e cria uma conta a pagar por parcela ligada à OC, sem duplicar e com checagem…
- RB-010 (onda 1 · FI · migration): Alçada de pagamento: até R$ 5.000 o analista financeiro, acima só a coordenadora financeira (soma do dia por…
- RB-011 (onda 1 · FI · migration): Pagamento manual só fecha com comprovante; 'não realizado' com motivo padrão; fila urgente × diária; caixa de boletos…
- RB-012 (onda 1 · FI · migration): O Finance emite `pagamento.efetuado` com o comprovante oficial confirmado pelo banco/Asaas (deduzido)
- RB-013 (onda 1 · SU · migration): O Supply recebe `pagamento.efetuado` e envia o comprovante ao fornecedor uma vez só (ou cria a tarefa R-02); prazo de…
- RB-015 (onda 1 · SI · migration): Chave PIX do fornecedor no Singu: titular = CNPJ, histórico, espera de 24 h, videochamada gravada, estados e validação…
- RB-016 (onda 1 · FI · migration): PIX só para a chave validada do Singu: `transferir_pix`/`pagar_pix` confere chave, titular e as travas T1–T9 sozinho…
- RB-024 (onda 1 · FI · migration): Adoção do promo-tarefas no Finance: quadros Contas a Pagar/Receber/Faturamento; R-01, R-24, fila de crédito (R-09)…
- RB-025 (onda 1 · SU · migration): Adoção do promo-tarefas no Supply: quadro Compras, regra R-02 (enviar comprovante) e robôs do §3.4 (deduzido)
- RB-101 (onda 4 · ES · migration): Estoki emite `triagem.ok` com a quantidade liberada ao Fast, Finance (2ª parcela), Supply e Champions (deduzido)
- RB-123 (onda 4 · FI · migration): Finance retém a parcela de saldo com `ocorrencia.aberta` e a libera com `triagem.ok` (R-24) (deduzido)
- RB-144 (onda 5 · FI · migration): Avisos `aviso.financeiro.*`: contas a pagar e a receber da semana (segunda 07h), boleto, 'entregue sem faturamento'…
- RB-158 (onda 6 · SI · migration): Fornecedor marcado 'faturamento mensal' (fatura conferida contra pedidos e triagem; não gera pedido de pagamento por…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 7; fonte completa: `fontes/e13/falhas-fa.md` §P23 (linha 208)):

- FA-06 (alta): acesso ao sistema que paga sem revogação nem MFA.
- FA-09 (**crítica**): pagamento sem alçada, sem chave PIX validada, com risco de dobro.
- FA-12 (alta): 24 NF de fornecedor (R$ 162 mil) “Desconheço”; fatura SPOT vencida.
- FA-14 (alta): chave PIX em 4 lugares; crédito com fornecedor já existe no Supply.
- FA-26 (**crítica**): ~2.960 pagamentos no painel da VPS.
- FA-27 (alta): PIX e baixa por webhook sem autenticação.
- FA-29 (alta): SPA de pagamentos visível só ao Financeiro, só no legado.


### 3.11.24 P24 — Produção no fornecedor

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P24 (linha 184); `fontes/e13/n8n-B.md` §P24 (linha 106)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-37 · Atualizar Status Pedidos SPOT (`T7FXbu7BCmG227BS`) | ativo | A cada 30 min consulta na SPOT os pedidos abertos da SPA 2226, traduz o status (8 estados) e atualiza o card. | 48 autenticações/dia + 1 consulta por pedido, acima do teto de 22 chamadas/dia da SPOT (C10); chave de acesso da SPOT na URL do nó «Autenticar SPOT». | Supply | RB-075 (cita N1-37) | `fontes/n8n/N8N-N1.md:62` |
| Sincronizar Status Pedidos XBZ → Bitrix24 (`VESO9fdjWSCBmPy7`) | Não | A cada 15 min (7h–19h, seg–sex) consulta os pedidos na XBZ e atualiza o status do pedido e do pagamento no card de acompanhamento | Usuário e senha do portal XBZ na URL; token do Bitrix (N3:205; N4:159) | Supply (acompanhar pedido no fornecedor) | RB-075 (pelo papel: status do pedido por fornecedor) | `fontes/n8n/N8N-N3.md:255`; `fontes/n8n/N8N-N4.md:63` |
| SPOT - GESTÃO DE PEDIDOS (`2PvnD15sj7AhsOgB`) | Não | Manual: consulta os pedidos SPOT em produção, aguardando estoque e enviados e monta um resumo | Não grava em lugar nenhum (N3:263) | Supply (acompanhar pedido de compra) | RB-075 (pelo papel) | `fontes/n8n/N8N-N3.md:263`; `fontes/n8n/N8N-N4.md:71` |

Também tocam o passo (linha completa no passo indicado): N1-23 · Aprovação Peça Piloto Grupo Bitrix (`_iw8EQazTNKLHedNZbmtG`) → P32.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (2 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P24 (linha 211)):

- Ordem \| Compra (2216) · 1596 · «✨ Pagamento Validado \| Fornecedor» → 3074: cria Acompanhamento \| Pedidos (2226) funil 1606 «⚡ Status Pedido \| Fornecedor» (criado por Engel Oliveira, Analista de Compras; responsável Amanda Lima, Coord.… [**3098 apagado**] (ROBOS-2216.md:100-106; VAL:37)
- Acompanhamento \| Pedidos (2226) · 1606 Pronta Entrega \| Liso · «⚡ Status Pedido \| Fornecedor» → 2440: avisa o responsável "rastreio iniciado" e define o transporte: XBZ → "Interno São Paulo (Lalamove)" e entrega na Promo; SPOT com local de coleta → Lalamove, senão… [correção: CONFIRMADA; a regra SPOT → Lalamove não estava na auditoria] (ROBOS-2226.md:15-28; VAL:38)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 6; fonte completa: `fontes/e13/automacao-tarefas.md` §P24 (linha 383)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Supply V2 · Compras · Pago pelo Finance: Envia o comprovante ao fornecedor pelo Zapp, uma vez; prazo de produção conta do aceite. Robô: **[A CONSTRUIR]**. Faixa P23–P24 · trava: trava-K6 (`anexos/AUTOMACAO-POR-ETAPA.md:388`)
- Supply V2 · Compras · Em produção no fornecedor: Prazo Normal / Risco / Atrasado; risco → cobrança automática ao fornecedor pelo Zapp; atrasado → tarefa ao comprador. Quem: AUTO · Bitrix: funil 1440 · Robô: **[PARCIAL]**: alerta por data **[CONSTRUÍDO]** (`src/lib/kanbanSla.ts` + 3 testes); cobrança pelo Zapp **[A CONSTRUIR]** · trava: trava-K6 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:389`)
- Supply V2 · Compras · Primeira peça: `compra.primeira_peca_pronta` → "Aprovar primeira peça" ao closer e à Coord. de Criação (cliente quando DD-40). Quem: GENTE · Bitrix: etapa "Aprovação Peça Piloto" · Robô: **[A CONSTRUIR]** (malha #23) · trava: trava-O5 (`anexos/AUTOMACAO-POR-ETAPA.md:390`)
- (trava) trava-O5 · operação: Primeira peça aprovada antes do lote (DD-39, DD-40) · trava: estado NÃO VERIFICADO (fora da §2.4) (`anexos/AUTOMACAO-POR-ETAPA.md:275`)
- (trava) trava-K6 · mensagens: Comprovante uma vez só, pelo Compras; mensagem ao fornecedor só pelo canal do cadastro (RPF B2) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:264`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 2):

- **Regra 19** (P24): Supply → `compra.primeira_peca_pronta` → **"Aprovar primeira peça — {item}"** (uma no Champions, uma no Design; o cliente também quando marcado: DD-39/40). Prazo: proposta 4 h úteis. Estado: **[A CONSTRUIR]** (malha #23) → **Closer + Coord. de Criação** · Champions (Comercial) e Design (Criação) · Zapp: Sim, mas **aprovar primeira peça fica travado** (com foto e registro; só no Fast/Design) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:340`…)
- Tarefa de quadro sem número de regra: **"Acompanhar o fornecedor"** → **Compras** · Supply (quadro Compras) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:307`)

**Cartões do plano de replicação** (4; fonte completa: `fontes/e13/plano-rb.md` §P24 (linha 293)):

- RB-013 (onda 1 · SU · migration): O Supply recebe `pagamento.efetuado` e envia o comprovante ao fornecedor uma vez só (ou cria a tarefa R-02); prazo de…
- RB-074 (onda 3 · SU · migration): Supply emite `compra.emitida`, `os.aprovada_compras` e `compra.primeira_peca_pronta` (deduzido)
- RB-075 (onda 3 · SU · migration): Material de evento marcado na compra e status do pedido por fornecedor (Asia Import, Só Marcas, secundário) respeitando…
- RB-077 (onda 3 · SU · migration): Acompanhamento do fornecedor com etapas de pagamento, liberação, risco de atraso, parcial × total e 3 aprovações do…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P24 (linha 220)):

- FA-26 (**crítica**): 25 status de compra e funis só no painel.
- FA-30 (alta): a primeira peça não vai na O.S..


### 3.11.25 P25 — Liberar coleta

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P25); `fontes/e13/n8n-B.md` §P25 (linha 113)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

Também tocam o passo (linha completa no passo indicado): Transportadora Pre Selecionada (`AB67ZncaJjTJSw2Y`) → P26.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (2 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P25 (linha 220)):

- Acompanhamento \| Pedidos (2226) · 1606 · «✅ Liberado para Coleta» → 2448: se XBZ, pula direto para «✅ Solicitação \| Transporte» (ROBOS-2226.md:30-36)
- 2226 · 1606 · «✅ Solicitação \| Transporte» → 2454: interno → cria Lalamove (1690) funil 730 (responsável Amanda Lima) e avisa "coleta autorizada"; externo SPOT → cria Acompanhamentos \| Log (1230) funil 194… [**2126, 3144, 4346, 3104, 3102 apagados**] (ROBOS-2226.md:38-64; VAL:38)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 4; fonte completa: `fontes/e13/automacao-tarefas.md` §P25 (linha 399)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Supply V2 · Compras · Liberado para coleta: `compra.coleta_autorizada` (#18) → Loggi "Planejar coleta" (regra 20); **importadora só depois do pagamento integral**. Quem: AUTO · Bitrix: robôs 2454, 3074 · Robô: **[A CONSTRUIR]** · trava: trava-D7 (`anexos/AUTOMACAO-POR-ETAPA.md:391`)
- Loggi Flow V2 · Logística · Solicitações: Recebe `compra.coleta_autorizada` (entrada). Robô: **[A CONSTRUIR]**. Anexo marca P19, P25, P35 (`anexos/AUTOMACAO-POR-ETAPA.md:455`)
- (trava) trava-D7 · dinheiro: Importadoras pela condição delas (XBZ/SPOT integral antes); gravação externa: coleta liberada (RPF A3, A5, B1, DD-48) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:220`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 20** (P25): Supply → `compra.coleta_autorizada` → **"Planejar coleta (modal)"**. Prazo: proposta 4 h úteis. Estado: **[A CONSTRUIR]** (malha #18) → **Logística** · Loggi Flow V2 (quadro Logística) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:341`…)

**Cartões do plano de replicação** (3; fonte completa: `fontes/e13/plano-rb.md` §P25 (linha 304)):

- RB-083 (onda 4 · SU · migration): Supply emite `compra.coleta_autorizada` com o critério SPOT (abaixo de R$ 499,99 coleta pela Promo) e destino sempre o…
- RB-084 (onda 4 · LO · migration): Planejamento e cotação de coleta no Loggi ligados ao pedido/OC/item (tipo de coleta, nota, ranking preço e prazo…
- RB-122 (onda 4 · LO · migration): Adoção do promo-tarefas no Loggi: quadro Logística; R-14, R-20, R-27, R-29 (deduzido)

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 1; fonte completa: `fontes/e13/falhas-fa.md` §P25 (linha 227)):

- FA-26 (**crítica**): 0 coletas no Loggi; a liberação real está no painel da VPS.


### 3.11.26 P26 — Escolha do modal

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P26 (linha 193); `fontes/e13/n8n-B.md` §P26 (linha 119)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-17 · Agrupar Pedidos Lalamove - Bitrix24 (`q1RdAG1wkceqhPoO`) | ativo | Pedidos com o mesmo par coleta → entrega viram uma corrida: soma volumes, junta nº de pedido do fornecedor e OC e fecha o card original como "agrupado". | Nenhum defeito de lógica apontado; token Bitrix em 6 nós. | Lalamove V2 chamado pelo Loggi | RB-096 (cita N1-17) | `fontes/n8n/N8N-N1.md:42` |
| N1-80 · Buscar Transportadoras \| Planejamento LOG (`vSLYV7myz1IwBTrb`) | ativo | Igual ao N1-79, gravando na SPA 1452 (planejamento logístico). | Nenhum defeito de lógica apontado; token Bitrix em 2 nós. | Loggi | RB-084 (cita N1-80) | `fontes/n8n/N8N-N1.md:105` |
| N2-95 · Cotação Automatica Planejamento LOG (`haS2HuCPZZY23ASK`) | inativo | Cópia da N2-94 para o funil Planejamento LOG (SPA 1452). | Cópia inativa com os mesmos segredos da N2-94. | Loggi (desligar) | RB-085 (função; o plano não cita este fluxo) | `fontes/n8n/N8N-N2.md:34` |
| N2-96 · Cotação Lalamove ==> Painel de Compras (`k2ffNANXUFW2ZeD5`) | ativo | Chamado pelo Painel de Compras: geocodifica, calcula distância, assina e cota na Lalamove e grava a cotação no Supabase da Atomica. | Chama o ambiente de TESTE (sandbox) da Lalamove; chave/segredo Lalamove, chave distancematrix e chave do Supabase da Atomica escritas nos nós; criado em 02/12. | Lalamove V2 via Loggi (DD-12) | RB-090 (cita N2-96) | `fontes/n8n/N8N-N2.md:35` |
| N2-97 · Cria Cotação LOG - Lalamove (`cwJP4r31a7wbkBBn`) | ativo | Mesmo cálculo da N2-96 na Lalamove de produção, gravando valor, cotação, paradas e taxas no card da SPA 1690. | Chave e segredo Lalamove no código; chave distancematrix em 3 nós. | Lalamove V2 via Loggi | RB-090 (cita N2-97) | `fontes/n8n/N8N-N2.md:36` |
| N2-132 · Enviar Mensagem Planejamento LOG (`63wG2IY2KdYAdJdZ`) | ativo | Cópia da N2-128 para o funil Planejamento LOG (SPA 1452). | Cópia ativa da N2-128 (aqui o caminho de erro está certo). | Loggi + Zapp | RB-084 (cita N2-132) | `fontes/n8n/N8N-N2.md:71` |
| N2-156 · 🚚 LLM-F01 — Cotação Lalamove (`okL0T8PgxeyFOnUn`) | inativo | Protótipo enxuto da N2-97 (veículo padrão moto). | Protótipo duplicado; segredo HMAC Lalamove no código e chave distancematrix na URL. | Lalamove V2 (desligar) | RB-090 (função; o plano não cita este fluxo) | `fontes/n8n/N8N-N2.md:95` |
| 🚚 LLM-F01 — Cotação Lalamove (`okL0T8PgxeyFOnUn`) | Não | Lê os endereços do card Lalamove, geocodifica, escolhe o veículo, pede cotação à Lalamove e grava cotação, paradas e preço no card | Segredo de **produção** da Lalamove no código de assinatura; chave do serviço de geocodificação na URL (N3:177) | Lalamove V2 (cotação urbana) | RB-089; RB-090 (pelo papel) | `fontes/n8n/N8N-N3.md:42` |
| Ranking de Transportadoras (`iafsX9tKDHSHIFty`) | Sim | Chamado pelo Bitrix: lista as cotações de transporte, ordena por valor e por prazo e grava "Nº melhor valor" e "Nº melhor prazo" em cada uma | O parâmetro Negocio é lido mas não filtra: classifica juntas as cotações de todos os negócios, e só a 1ª página de 50 (N3:85) | Loggi (comparação de cotações) | RB-084 | `fontes/n8n/N8N-N3.md:85` |
| Transportadora Pre Selecionada (`AB67ZncaJjTJSw2Y`) | Sim | Copia transportadora, contato e valor do frete marcados "pré-selecionada" no planejamento logístico para o card de cotação, ligando os dois | Sem pré-selecionada, o fluxo para com erro sem avisar ninguém (N3:280); webhook sem senha (N4:183); nenhuma execução desde 04/12 (N4:88) | Loggi (escolha da transportadora) | RB-084 | `fontes/n8n/N8N-N3.md:280`; `fontes/n8n/N8N-N4.md:88` |
| Criar SPAs por Transportadoras\|PlanejamentoLOG (`Y62smYPd3SrEFCCD`) | Arquivado | Para cada transportadora marcada no card de cotação, criava um card-cópia com produto, quantidade, valor e anexo, ligado ao card de origem | Token do Bitrix escrito (N5:55) | Loggi (uma cotação por transportadora) | RB-084 | `fontes/n8n/N8N-N5.md:55` |
| Cria SPA Orders - Lalamove (`z02Ag4YAzW3ZvW5T`) | Arquivado | Do negócio, criava um item Lalamove por produto, com endereços, categoria, instruções e data agendada | Data agendada gravada sem converter para UTC (N5:56); token do Bitrix escrito | Lalamove V2 | RB-089 (pelo papel) | `fontes/n8n/N8N-N5.md:56` |

Também tocam o passo (linha completa no passo indicado): N1-42 · Automação Bitrix - busca transportadorasCopia (`rWMIeRqmTnhMOgXy`) → P35; N1-79 · Buscar Transportadoras \| COTAÇÃO TRANSPORTE (`054ml58YIAUo2Yx1`) → P35; N2-94 · Cotação Automatica LOG (`lLI5ZgwntfyjVy8w`) → P35; N2-105 · Criar SPAs por Transportadoras (`l2S4SQQeATcRi9Be`) → P35; N2-128 · Enviar Mensagem Cotação LOG (`o5oUpgMhgc9QOoOzkzvIt`) → P35; Painel Cotação Sync (`O9ZOSlPDiMrgPTxn`) → P35.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (6 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P26 (linha 227)):

- Cotações \| Log (1218) · 188 · «Material Liberado \| Transporte/Cotação» → 1094: só no ramo "LOG \| CLIENTES" (o ramo fornecedores está vazio): pré-seleciona transportadora, busca transportadoras para o endereço, copia frete e endereço do… [3 chamadas (n8n prod e webhook 2 prod) `<mascarado>`] (ROBOS-1218.md:15-40)
- 1218 · 188 · «Levantamento \| Transportadoras» → 1788: cria um cartão por transportadora (único ou filial) [**3104 apagado**] (ROBOS-1218.md:42-69; VAL:41)
- 1218 · 188 · «Lista / Transmissão \| Transportadoras» → 1098: título e contato da transportadora; Braspress, Rodonaves, FedEx, Total, Jamef e Melhor Envio vão direto para «Cotação \| Automática» (ROBOS-1218.md:71-104)
- 1218 · 188 · «Cotação \| Automática» → 1100: pede a cotação automática à transportadora [n8n prod `<mascarado>`] (ROBOS-1218.md:106-118)
- 1218 · 188 · «Cotação \| Semi-Automática» → 1102: mandaria a cotação por WhatsApp à transportadora [n8n prod `<mascarado>` (4 chamadas) — **não rodam**; desligado: **Sim**: o bloco «Mensagem de Whatsapp» inteiro; correção: CONFIRMADA (desligado)] (ROBOS-1218.md:120-144; VAL:41; RES:36)
- 1218 · 188 · «Transporte Selecionado» (sucesso) → 1110: move cópias para o Histórico 1652. **Cliente**: cria Acompanhamentos \| Log (1230), a NF (simples remessa → 1470 com valor ÷ 4; faturamento → 1474, responsável… [**3144, 4384, 4388, 3118 apagados**] (ROBOS-1218.md:146-188; VAL:41)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 5; fonte completa: `fontes/e13/automacao-tarefas.md` §P26 (linha 412)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Loggi Flow V2 · Logística · Cotação: `cotar_frete` em todas as transportadoras + ranking; NF de transporte = ¼ do valor; compra SPOT abaixo de R$ 499,99 → coleta (critério do Loggi, divergência 8 do BX-B2). Quem: AUTO · Bitrix: 4758, 4750, 4732; robôs 1094–1110 · Robô: **[PARCIAL]**: ranking **[CONSTRUÍDO]**; ¼ e… · trava: trava-F10 (`anexos/AUTOMACAO-POR-ETAPA.md:456`)
- Loggi Flow V2 · Logística · Transporte selecionado: Escolha pela regra (mais barato dentro do prazo); nenhuma atende → tarefa à logística; `frete.selecionado` (#27). Quem: AUTO / GENTE (exceção) · Bitrix: robô 1110 · Robô: **[PARCIAL]** (escolha não grava nem avisa). Anexo marca P26 e P35 (`anexos/AUTOMACAO-POR-ETAPA.md:457`)
- (função) `cotar_frete` / `contratar_transportadora` · Loggi: Funções `rodonaves-api`, `melhor-envio-api`, `normalize-freight-response`; ranking `Loggi_Flow_V2/src/hooks/logistics/useCarrierRankings.test.ts:7` · trava: **[PARCIAL]**: ranking **[CONSTRUÍDO]**; escolha não grava nem avisa (evento #27) (`anexos/AUTOMACAO-POR-ETAPA.md:77`)
- (trava) trava-F10 · fiscal: NF de transporte com valor = ¼ do valor (DD-30) · trava: **[A CONSTRUIR]** (F1–F10) (`anexos/AUTOMACAO-POR-ETAPA.md:242`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (10; fonte completa: `fontes/e13/plano-rb.md` §P26 (linha 314)):

- RB-084 (onda 4 · LO · migration): Planejamento e cotação de coleta no Loggi ligados ao pedido/OC/item (tipo de coleta, nota, ranking preço e prazo…
- RB-085 (onda 4 · LO · sem migration): Cotação nas 13 transportadoras que o n8n cota hoje, com as regras dele e senhas só em segredo (deduzido)
- RB-086 (onda 4 · LO · migration): Data-limite de despacho nasce do pedido formalizado (R-14) e aparece nos calendários de logística e vendedor
- RB-089 (onda 4 · LO · migration): Loggi pede a corrida ao Lalamove V2 (`corrida.solicitada`) e recebe o status (deduzido)
- RB-090 (onda 4 · LA · migration): Lalamove V2 atende `corrida.solicitada` em produção (não sandbox) e devolve o status por aviso, sem consulta repetida…
- RB-091 (onda 4 · LO · migration): Motorista terceirizado: funil de contratação, carta de autorização de retirada e validação do motorista como tarefa com…
- RB-092 (onda 4 · LO · migration): Transportadora nasce 'a validar' e passa pela tarefa de homologação com checklist; não aparece na cotação antes…
- RB-094 (onda 4 · LA · migration): Regras da corrida Lalamove: cancelar só até 5 min, acima de R$ 150 a coordenação aprova, cotação vencida volta, taxa de…
- RB-095 (onda 4 · LA · migration): Número único de corridas mínimas do motorista sem aprovação (hoje 50 no código, 100 no Bitrix, 70 no manual; DEC-11)…
- RB-096 (onda 4 · LA · migration): Campos da corrida (bônus, retorno, favoritos, 9 veículos, taxas), corrida manual com etapas e agrupamento pelo par…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 4; fonte completa: `fontes/e13/falhas-fa.md` §P26 (linha 233)):

- FA-12 (alta): nenhum sistema guarda o log da cotação de frete.
- FA-14 (alta): transportadora cadastrada em 5 lugares.
- FA-24 (média): Workers de transportadora sem clone; código Rodonaves só no Acervo.
- FA-26 (**crítica**): frete e rateio só no painel.


### 3.11.27 P27 — Coleta e transporte de entrada

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P27 (linha 212); `fontes/e13/n8n-B.md` §P27 (linha 130)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-38 · Atualiza status Lalamove (`Z9D3jFTLu1JFVGYd`) | inativo, arquivado | Recebia os eventos de status da corrida Lalamove, buscava o motorista e atualizava a SPA 1090. | Chave pública e secreta da Lalamove escritas nos 6 nós de status; substituído pelo N2-154. | Lalamove V2 | RB-090 (função; o cartão cita N2-154) | `fontes/n8n/N8N-N1.md:63` |
| N2-98 · Cria Order dentro do Lalamove LOG - Lalamove (`OQA0C5w3h1GhR20Q`) | ativo | Cria a corrida imediata na Lalamove (comprovante de entrega ligado), grava id e link no card e adiciona taxa de prioridade se vier. | Ramo de corrida agendada não ligado ao gatilho (nunca roda) e define a etapa duas vezes; taxa de prioridade sem teto nem aprovação (contra DD-13); chave/segredo Lalamove em 4 nós AUTH_*. | Lalamove V2 via Loggi | RB-090 (cita N2-98); RB-094 (teto) | `fontes/n8n/N8N-N2.md:37` |
| N2-100 · Criar Ordem no Lalamove (`1dfoAAhXzn0iYR8F`) | inativo | Versão da N2-98 para o Painel de Compras, gravando a corrida na tabela de coletas do Supabase da Atomica. | Em montagem (03–04/12), inativa; chave/segredo Lalamove e chave do Supabase da Atomica nos nós. | Lalamove V2 via Loggi | RB-090 (função; o plano não cita este fluxo) | `fontes/n8n/N8N-N2.md:39` |
| N2-118 · enc-motorista-lalamove (`mErg0l1gNizezGKq`) | ativo | Depois de criar a corrida, consulta a Lalamove até 20 vezes a cada 20 s esperando motorista e grava os dados dele e da coleta. | Espera por consulta repetida (~6,5 min) em vez do aviso da Lalamove; chave/segredo Lalamove e chave do Supabase da Atomica escritas no código. | Lalamove V2 | RB-090 (cita N2-118) | `fontes/n8n/N8N-N2.md:57` |
| N2-154 · Lalamove LOG - Atualização Status Entregas (`TmhRE2bMU3iEeVlD`) | ativo | Recebe da Lalamove a mudança de status da corrida, busca motorista ou comprovante de entrega e muda etapa/campo do card (SPA 1690). | Cancelado, rejeitado e expirado caem na mesma etapa; chave/segredo Lalamove em 7 nós de código. | Lalamove V2 → Loggi e Champions | RB-090 (cita N2-154) | `fontes/n8n/N8N-N2.md:93` |
| Taxa de Urgencia (`wllVoeYCo2VmiP3i`) | Sim | Robô da SPA Lalamove: assina e envia a taxa de prioridade da corrida (só sobe, não passa da cotação); comenta e move o card | Chave e segredo da Lalamove no código (N3:164); webhook sem senha (N4:183); nenhuma execução desde 04/12 (N4:81) | Lalamove V2 (já tem a taxa de prioridade) | RB-213; RB-094 | `fontes/n8n/N8N-N3.md:273`; `fontes/n8n/N8N-N4.md:81` |
| Taxa de Urgencia (`gVX89lBUf01o0DXF`) | Arquivado | Cópia idêntica do ativo de cima | Chave e segredo da Lalamove no código — arquivar não protege (N4:40; N5:20, :82) | Lalamove V2 — desligar (duplicado) | RB-213 (pelo papel) | `fontes/n8n/N8N-N4.md:40`; `fontes/n8n/N8N-N5.md:82` |
| Trocar Motorista (`Z1vK1kWNgEZnbhnP`) | Sim | Pede à Lalamove a troca do motorista por um dos 4 motivos aceitos; trata a recusa ("cedo demais, só cancelando") e move o card | Chave e segredo da Lalamove no código (N3:166); webhook sem senha (N4:183); nenhuma execução desde 04/12 (N4:89) | Lalamove V2 (só gerente troca) | RB-213 | `fontes/n8n/N8N-N3.md:281`; `fontes/n8n/N8N-N4.md:89` |
| Change Driver LOG (`zeVvsxdLCivhWLZx`) | Arquivado | Versão antiga do Trocar Motorista | Chave e segredo da Lalamove no código (N5:52) | Lalamove V2 — desligar | RB-213 (pelo papel) | `fontes/n8n/N8N-N5.md:52` |
| Cancelar Corrida Lalamove (`Ij0aineZTF3Yg7zQ`) | Sim | Robô da SPA Lalamove: assina e cancela a corrida na Lalamove; move o card para "cancelado" e comenta | **Defeito:** só a resposta 422 é tratada como erro; 409 ("não pode mais cancelar"), 401 e 500 caem no caminho de sucesso — o card vai para "cancelado" e o Bitrix escreve "Pedido Cancelado com Sucesso" sem a corrida ter sido cancelada (N5:14, :39); chave e segredo da Lalamove no nó Code; webhook sem autenticação | Lalamove V2 (já cancela direito) | RB-094 (pelo papel: regra de cancelamento) | `fontes/n8n/N8N-N5.md:39` |
| Cancela Order LOG (`uxC8cC4WWbJY0eHL`) | Arquivado | Cópia exata do Cancelar Corrida Lalamove | Mesmo defeito do 422; mesma chave da Lalamove (N5:50) | Lalamove V2 — desligar (duplicado) | RB-094 (pelo papel) | `fontes/n8n/N8N-N5.md:50` |

Também tocam o passo (linha completa no passo indicado): N1-17 · Agrupar Pedidos Lalamove - Bitrix24 (`q1RdAG1wkceqhPoO`) → P26.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (18 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P27 (linha 240)):

- Coletas \| Log (1222) · 190 Coleta \| Transportadoras · «Solicitação Coleta» → 3120: mandaria à transportadora o fechamento do frete com a NF [**3106 apagado** (2 chamadas) — a mensagem não sai; correção: CONFIRMADA (ampliada)] (ROBOS-1222.md:15-20; VAL:42)
- 1222 · 190 · «Material Recebido \| Transportadora / Cliente» (sucesso) → 1018: cria Acompanhamentos \| Log (1230) e Expedição \| Entradas (1502) funil 474 (responsável Gabriel Junão Souza, Coord. Expedição-Entrada) [**3144 e 3148 apagados**] (ROBOS-1222.md:22-33; VAL:42)
- Lalamove (1690) · 730 Automático · «Agrupar \| Pedidos» → 4336: agrupa pedidos da mesma coleta [n8n prod `<mascarado>`] (ROBOS-1690.md:15-18)
- 1690 · 730 · «Pedido \| Lalamove» → 1304: revisa endereço e contato de coleta e de entrega (ROBOS-1690.md:20-45)
- 1690 · 730 · «Cotação» → 1306: pede a cotação; espera 5 min; avisa que a cotação expirou e volta para «Pedido» [n8n prod `<mascarado>`; correção: "Processo travado desde 11/03" (V-19)] (ROBOS-1690.md:47-55; VAL:45)
- 1690 · 730 · «Fazer Pedido» → 1308: faz o pedido da corrida [webhook 2 prod `<mascarado>`] (ROBOS-1690.md:57-63)
- 1690 · 730 · «Acrescentar \| Taxa Urgência» → 1636: acrescenta taxa de prioridade [webhook 2 prod `<mascarado>`] (ROBOS-1690.md:65-69)
- 1690 · 730 · «Motorista a Caminho \| Coleta» → 1322: se for entrega a cliente, grava motorista, celular e placa na Expedição \| Saídas (1506) (ROBOS-1690.md:71-78)
- 1690 · 730 · «Trocar Motorista» → 1426: pede troca de motorista [webhook 2 prod `<mascarado>`] (ROBOS-1690.md:80-84)
- 1690 · 730 · «Cancelar Pedido» → 1328: cancela a corrida [webhook 2 prod `<mascarado>`] (ROBOS-1690.md:86-90)
- 1690 · 730 · «Pedido Coletado» → 1324: entrega na Promo → cria Expedição \| Entradas (1502) e avisa a expedição; coleta na Promo → cria Expedição \| Saídas (1506) [**3148 e 3150 apagados**] (ROBOS-1690.md:92-105)
- 1690 · 730 · «Pedido \| Entregue» → 1326: espera 24 h e move para «Concluídos» (ROBOS-1690.md:107-111)
- 1690 · 730 · «Pedidos \| Declinados» → 1330: espera 24 h e move para «Cancelados» (ROBOS-1690.md:113-117)
- 1690 · 876 Agendamentos · «Validação \| Dados» → 1654: valida empresas de coleta e entrega [webhook 2 prod `<mascarado>`] (ROBOS-1690.md:126-129)
- 1690 · 876 · «Cotação» → 1656: cotação com expiração de 5 min (igual ao 1306) [webhook 2 prod `<mascarado>`] (ROBOS-1690.md:131-139)
- 1690 · 876 · «Solicitar \| Agendamento da Corrida» → 1590: agenda a corrida [webhook 2 prod `<mascarado>`] (ROBOS-1690.md:141-147)
- 1690 · 876 · «Trocar \| Motorista» → 1660: troca de motorista [webhook 2 prod `<mascarado>`] (ROBOS-1690.md:149-153)
- 1690 · 876 · «Cancelar \| Pedido» → 1662: cancela [webhook 2 prod `<mascarado>`] (ROBOS-1690.md:155-159)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 6; fonte completa: `fontes/e13/automacao-tarefas.md` §P27 (linha 426)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Loggi Flow V2 · Logística · Coleta agendada: Transportadora: agenda pela API quando houver; interna: `pedir_corrida` no Lalamove. Quem: AUTO · Bitrix: Coletas 1222, robô 1018 · Robô: **[CONSTRUÍDO]** Lalamove (`lalamove-api/index.ts:364`); transportadora NÃO VERIFICADO · trava: trava-C5 (`anexos/AUTOMACAO-POR-ETAPA.md:458`)
- Loggi Flow V2 · Logística · Coletado: Conferência de volumes na coleta. Quem: FÍSICO · Robô: **[CONSTRUÍDO]** (`src/components/coletas/PickupConference.tsx:60` + teste) (`anexos/AUTOMACAO-POR-ETAPA.md:459`)
- Lalamove V2 · Corridas · Solicitações → Agrupar pedidos → Cotação e pedido → Encontrando…: Solicitações: AUTO, de `corrida.solicitada` (#19). Agrupar pedidos: AUTO, por região e janela (proposta). Cotação e pedido: AUTO, **[CONSTRUÍDO]**. Entregue: AUTO, `COMPLETED` + foto. Trocar motorista, taxa de urgência e cancelar: GENTE com motivo (**[CONSTRUÍDO]** /… · trava: trava-C5 (`anexos/AUTOMACAO-POR-ETAPA.md:464`)
- (função) `pedir_corrida` / `cancelar_corrida` / `trocar_motorista` / `taxa_urgencia` ·…: `Lalamove_V2/supabase/functions/lalamove-api/index.ts:364` (POST /v3/orders), `:1000` (cancelar), `:426`, `:439-451` · trava: **[CONSTRUÍDO]** (cancelar, com teste `supabase/functions/lalamove-api/cancel-204.test.ts`; taxa de urgência, com teste `supabase/functions/lalamove-api/priority-fee.test.ts`) e **[CONSTRUÍDO, SEM TESTE]** (trocar motorista) (`anexos/AUTOMACAO-POR-ETAPA.md:78`)
- (trava) trava-C5 · cancelamento: Corrida/coleta: cancelar só com motivo, taxa avisada · trava: **[PARCIAL]**: o motivo é obrigatório só na tela (`Lalamove_V2/src/components/orders/OrderDetailModal.tsx:433`); a função aceita cancelar sem motivo e grava `USER_REQUESTED` (`lalamove-api/index.ts:1018`); aviso da taxa de cancelamento **[A CONSTRUIR]** (teste da tela: `Lalamove_V2/src/lib/__tests__/lalamoveReasons.test.ts`) (`anexos/AUTOMACAO-POR-ETAPA.md:252`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (7; fonte completa: `fontes/e13/plano-rb.md` §P27 (linha 331)):

- RB-087 (onda 4 · LO · migration): Coletas com estados de agendamento (agendada, aguardando) e pedido de pagamento da coleta
- RB-088 (onda 4 · LO · migration): Loggi emite `coleta.realizada` ao Estoki (recebimento esperado); Lalamove sempre via Loggi (deduzido)
- RB-089 (onda 4 · LO · migration): Loggi pede a corrida ao Lalamove V2 (`corrida.solicitada`) e recebe o status (deduzido)
- RB-090 (onda 4 · LA · migration): Lalamove V2 atende `corrida.solicitada` em produção (não sandbox) e devolve o status por aviso, sem consulta repetida…
- RB-091 (onda 4 · LO · migration): Motorista terceirizado: funil de contratação, carta de autorização de retirada e validação do motorista como tarefa com…
- RB-094 (onda 4 · LA · migration): Regras da corrida Lalamove: cancelar só até 5 min, acima de R$ 150 a coordenação aprova, cotação vencida volta, taxa de…
- RB-096 (onda 4 · LA · migration): Campos da corrida (bônus, retorno, favoritos, 9 veículos, taxas), corrida manual com etapas e agrupamento pelo par…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 3; fonte completa: `fontes/e13/falhas-fa.md` §P27 (linha 242)):

- FA-03 (alta): MCP Rodonaves sem senha pede coleta e gera PIX.
- FA-24 (média): coletor da Lalamove roda num notebook Windows.
- FA-50 (média): motorista novato: o código aprova contra a regra do dono.


### 3.11.28 P28 — Receber em SP

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P28); `fontes/e13/n8n-B.md` §P28 (linha 141)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| notificação-quantidade-faltante (`LkuB8TcE2shKkaZf`) | Não | Recebe da planilha de ordens de compra os pedidos com item faltante e posta no chat "materiais faltantes para envio", por mês | Fonte é planilha; token do Bitrix escrito (N3:189) | Estoki (diferença recebida) / Supply, aviso pelo Zapp | sem cartão — NÃO VERIFICADO (mais próximo: RB-102, ocorrência de fornecedor) | `fontes/n8n/N8N-N3.md:65` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (7 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P28 (linha 265)):

- Expedição \| Entradas (1502) · 474 Recebimento · «⚠ Remessa Recebida \| Conferência» → 1530: com volumes recebidos grava data/hora; sem volumes, volta para «Material Trânsito \| Diário» [correção: CONFIRMADA (ampliada)] (ROBOS-1502.md:15-22; VAL:46)
- 1502 · 474 · «⚡ Enviado \| Estoque / Triagem» → 1534: abre a **revisão "Confirmar o Recebimento"** para o responsável do estoque, marca a confirmação, avisa pelo chat (remetente Gabriel Junão Souza) e move para sucesso (ROBOS-1502.md:24-40; VAL:46)
- 1502 · 474 · «✅ Material Entregue \| Estoque / Triagem» → 1538: cria o cartão em Recebimento \| Estoque (2178) funil 1516 «✅ Remessa \| Entrada» [correção: CONFIRMADA (ampliada)] (ROBOS-1502.md:42-45; VAL:46)
- Recebimento \| Estoque (2178) · 1516 · «❎ Separação \| Pedidos» → 3056: cria um cartão por Ordem de Compra (lida na 2216) em «⚠ Pedidos \| Desagrupados» e manda o original para o Histórico 1706 [**3178 apagado**; correção: CONFIRMADA (ampliada)] (ROBOS-2178.md:15-24; VAL:48)
- Estoque \| Entrada (1478) · 734 Entrada \| Classificação · «Recebimento \| Mercadoria» → 2132: marca "desmembrado = Não" (ROBOS-1478.md:49-52)
- 1478 · 734 · «Desmembrar \| Pedidos» → 2208: lê os pedidos na **Gestão \| Compras antiga (1186)** e cria um cartão por pedido [**2210 apagado**; desligado: **Sim**: o webhook de saída; correção: Esta parte ainda aponta para a compra antiga (1186)] (ROBOS-1478.md:54-64; RES:36)
- 1478 · 734 · «Conferência \| Produtos \| Recebidos» → 2134: marca "desmembrado = Sim" (ROBOS-1478.md:66-69)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 10; fonte completa: `fontes/e13/automacao-tarefas.md` §P28 (linha 441)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Supply V2 · Compras · Pendências / OCF: Ao receber divergência (#21): "Comunicar OCF ao fornecedor" 4 h (regra 22); OCF aberta segura o saldo (trava-D8). Quem: GENTE · Bitrix: etapa "Pendências" · Robô: **[PARCIAL]**: aviso por e-mail no Estoki; sem registro de OCF. Anexo marca P28 e P43 · trava: trava-D8 (`anexos/AUTOMACAO-POR-ETAPA.md:392`)
- Estoki V2 · Expedição – Entrada · Em trânsito: Ao receber `coleta.realizada` (#20): cria o cartão com volumes a caminho. Quem: AUTO · Bitrix: robô 1018 · Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:419`…)
- Estoki V2 · Expedição – Entrada · Remessa recebida: Bipar volumes (aceite em 15 min, RN-35); falta → motorista retido + alerta aos papéis do Estoki; sobra → não finaliza; igual → grava "100 % auditado". Quem: FÍSICO + AUTO · Bitrix: 4578, robô 1534 "Confirmar o Recebimento" · Robô: **[PARCIAL]**… · trava: trava-O1, trava-O2 (`anexos/AUTOMACAO-POR-ETAPA.md:424`)
- Estoki V2 · Expedição – Entrada · Divergência: "Comunicar OCF" ao Supply (regra 22). Quem: AUTO · Bitrix: 4578 · Robô: **[PARCIAL]** · trava: trava-D8 (`anexos/AUTOMACAO-POR-ETAPA.md:425`)
- Estoki V2 · Expedição – Entrada · Conferido: `recebimento.conferido` (#21) → Triagem (regra 23). Quem: AUTO · Bitrix: etapa "Remessa Conferida \| Liberado" · Robô: **[PARCIAL]** (estado só interno). Faixa P28–P29 (`anexos/AUTOMACAO-POR-ETAPA.md:426`)
- (trava) trava-O1 · operação: Material não anda sem bipe: robô não move cartão de estoque sem leitura (RN-33) · trava: estado NÃO VERIFICADO (fora da §2.4) (`anexos/AUTOMACAO-POR-ETAPA.md:271`)
- (trava) trava-O2 · operação: Chegou menos do que saiu → motorista retido até liberação; chegou mais → não finaliza (R-07, BizProc 4578) · trava: **[PARCIAL]**: `Estoki_V2/supabase/functions/alerta-divergencia-fornecedor/index.ts:70` (só quantidade ≠ pedida) (`anexos/AUTOMACAO-POR-ETAPA.md:272`…)
- (trava) trava-O7 · operação: Tudo passa pelo estoque; fornecedor não entrega direto na gravadora (plano-D19, RN-33, divergência 4 do BX-B2) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:277`)
- (trava) trava-D8 · dinheiro: Sem OCF aberta: saldo retido (RPF A4, RN-34) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:221`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 2):

- **Regra 21** (P28): Loggi → `coleta.realizada` → **"Receber e conferir volumes da OC {n}"** (herda o robô 1534 "Confirmar o Recebimento"). Prazo: aceite 15 min (RN-35); conferência 4 h (plano-D51, pendente). Estado: **[A CONSTRUIR]** para o evento (malha… → **Expedição – Entrada** · Estoki V2 (quadro Expedição Entrada) · Zapp: Sim, mas **confirmar recebimento e contagem ficam travados** (exigem a contagem no… (`anexos/TAREFAS-KANBAN-CALENDARIO.md:342`…)
- **Regra 22** (P28): Estoki → `recebimento.conferido` com divergência → **"Comunicar OCF ao fornecedor"**. Prazo **4 h úteis** (C5-E1-11). Estado: **[PARCIAL]**: o aviso de divergência sai por e-mail… → **Comprador da OC** · Promo Supply V2 (quadro Compras) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:343`…)

**Cartões do plano de replicação** (8; fonte completa: `fontes/e13/plano-rb.md` §P28 (linha 345)):

- RB-078 (onda 3 · SU · migration): Regras de tarefa do Compras: R-16 (cotar e comprar em 8 h úteis), R-17 (liberar compra do fabricado), R-22 (comunicar…
- RB-088 (onda 4 · LO · migration): Loggi emite `coleta.realizada` ao Estoki (recebimento esperado); Lalamove sempre via Loggi (deduzido)
- RB-097 (onda 4 · ES · migration): Recebimento esperado no Estoki a partir de `coleta.realizada` (trânsito, aceite, motorista, confirmação R-21) (deduzido)
- RB-098 (onda 4 · ES · migration): Recebimento por tipo, box de entrada, vínculo OC/coleta, divergência, pedido parcial; falta de volume segura o motorista
- RB-099 (onda 4 · ES · sem migration): Quadro de lotes com colunas de status que existem e com a quarentena
- RB-106 (onda 4 · ES · migration): Etiqueta QR `VOL-` por volume, bip em cada setor e recusa de volume que pulou setor (RN-33) (deduzido)
- RB-108 (onda 4 · ES · migration): Tempo parado por setor calculado de verdade (recebimento 4 h, triagem 8 h, expedição 24 h, estoque sem pedido 30 dias)…
- RB-121 (onda 4 · ES · migration): Adoção do promo-tarefas no Estoki: Expedição Entrada, Triagem e Expedição Saída; R-21, R-23, R-27, R-29; a tabela…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P28 (linha 250)):

- FA-30 (alta): NF importada nasce “recebida”, sem conferência a 3 pontas (caso: falta de 912 tubes, 28/08).
- FA-51 (alta): sem recebimento de origem “cliente”.


### 3.11.29 P29 — Triagem / CQ

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P29); `fontes/e13/n8n-B.md` (sem seção P29)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (3 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P29 (linha 279)):

- Recebimento \| Estoque (2178) · 1516 · «☑ Enviado \| Triagem» → 2376: cria o cartão de triagem (urgente/diária → funil 1568; agendada → funil 1566) para o responsável da triagem; sem classificação, comenta, avisa e volta para «⚡… [**3178 apagado**; correção: CONFIRMADA (ampliada)] (ROBOS-2178.md:26-48; VAL:48)
- 2178 · 1568 ⚡ Triagem \| Itens · «⚠ Desagrupar \| Ítens» → 3278: aprovadas → cria Armazenagem \| Estoque (2186) funil 1530 (responsável Thais Oliveira, Coord. Triagem); troca → funil 1566; devolução → funil 1572; conserto… [**4322 e 3178 apagados**; correção: CONFIRMADA (ampliada)] (ROBOS-2178.md:64-120; VAL:48)
- Estoque \| Entrada (1478) · 462 Entrada \| Revenda \| Liso · «Triagem» → 2154: **cria a tarefa "Executar Triagem – {título}"** para o responsável da triagem e move para «Peças \| Aprovadas» [correção: É o **único robô de todo o CRM que cria tarefa**] (ROBOS-1478.md:29-33; VAL:31, VAL:66; RES:34)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 10; fonte completa: `fontes/e13/automacao-tarefas.md` §P29 (linha 461)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Estoki V2 · Expedição – Entrada · Conferido: `recebimento.conferido` (#21) → Triagem (regra 23). Robô: **[PARCIAL]**. Faixa P28–P29 (`anexos/AUTOMACAO-POR-ETAPA.md:426`)
- Estoki V2 · Triagem · Programada / Urgente / Diária: Ordena pela data-limite do pedido; prazo 8 h (plano-D51, pendente). Quem: AUTO · Bitrix: etapas da 2178 · Robô: **[PARCIAL]** (tabela `tarefas`, tipo triagem: `src/types/tarefas.ts:2-11`) (`anexos/AUTOMACAO-POR-ETAPA.md:428`…)
- Estoki V2 · Triagem · Em triagem: Amostragem AQL. Quem: FÍSICO · Robô: **[PARCIAL]** (`src/features/quality/components/__tests__/amostragemUtils.test.ts`) · trava: trava-O1 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:433`)
- Estoki V2 · Triagem · Relatório final: Calcula defeitos, aprovados e o que falta gravar. Quem: AUTO · Bitrix: 4762 (com defeito na repescagem: não copiar) · Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:434`)
- Estoki V2 · Triagem · Aprovadas: `triagem.ok` (#22) → Finance libera o saldo do fabricado (regra 24), Fast agenda (25), Supply e Champions. Quem: AUTO · Robô: **[A CONSTRUIR]**. Anexo marca P29→P23 e P31 · trava: trava-D7 (`anexos/AUTOMACAO-POR-ETAPA.md:435`)
- Estoki V2 · Triagem · Reprovadas: Troca (OCF + Supply) ou conserto interno (quadro Conserto, herda 1744). Quem: GENTE (troca × conserto) · Bitrix: 4762 · Robô: **[A CONSTRUIR]**. Anexo marca P29 e P43 · trava: trava-D8 (`anexos/AUTOMACAO-POR-ETAPA.md:436`)
- (trava) trava-D7 · dinheiro: Saldo do fabricado só depois da triagem aprovada (RPF A3, A5, B1, DD-48) · trava: **[A CONSTRUIR]**: `triagem.ok` (#22) inexistente (`anexos/AUTOMACAO-POR-ETAPA.md:220`…)
- (trava) trava-D8 · dinheiro: Reprovado por troca abre OCF: saldo retido (RPF A4, RN-34). Ligação inferida · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:221`…)
- (trava) trava-O1 · operação: Material não anda sem bipe (RN-33). Ligação inferida · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:271`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 2):

- **Regra 23** (P29): Estoki → `recebimento.conferido` → **"Triar e fazer o CQ do lote {n}"**. Prazo 8 h (plano-D51, pendente). Estado: **[PARCIAL]**: o estado existe só dentro do Estoki (malha #21) → **Estoque e Triagem** · Estoki V2 (quadro Triagem) · Zapp: Sim, mas **triagem fica travada** (exige a contagem no sistema) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:344`…)
- **Regra 24** (P29→P23): "Pagar saldo do fabricado — OC {n}" — ver linha completa em P23. **[A CONSTRUIR]** (malha #22) → **Clarkson Gabriel (Analista Financeiro) / Danila Silva (Coord. Financeira)** · Finance (Contas a Pagar) · Zapp: Sim, aprovação travada (`anexos/TAREFAS-KANBAN-CALENDARIO.md:345`)

**Cartões do plano de replicação** (7; fonte completa: `fontes/e13/plano-rb.md` §P29 (linha 360)):

- RB-100 (onda 4 · ES · migration): Triagem com filas, repescagem até 4, quantidades aprovada/reprovada/liberada, 5 motivos novos, até 4 grupos de…
- RB-101 (onda 4 · ES · migration): Estoki emite `triagem.ok` com a quantidade liberada ao Fast, Finance (2ª parcela), Supply e Champions (deduzido)
- RB-102 (onda 4 · ES · migration): OCF numerada aberta na reprovação/divergência, prazo 24/48 h, `ocorrencia.aberta` ao Supply e ao Finance (retém saldo)…
- RB-103 (onda 4 · ES · migration): Conserto com fila, tipo em lista, responsável, agenda e cobrança do conserto ao fornecedor
- RB-105 (onda 4 · ES · migration): Ficha de triagem por produto (o que conferir, teste funcional) no lugar do checklist fixo
- RB-108 (onda 4 · ES · migration): Tempo parado por setor calculado de verdade (recebimento 4 h, triagem 8 h, expedição 24 h, estoque sem pedido 30 dias)…
- RB-121 (onda 4 · ES · migration): Adoção do promo-tarefas no Estoki: Expedição Entrada, Triagem e Expedição Saída; R-21, R-23, R-27, R-29; a tabela…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P29 (linha 257)):

- FA-29 (alta): controle de qualidade com até 4 repescagens; defeito “coberto pela sobra” só na prática.
- FA-30 (alta): triagem não grava aprovadas, reprovadas e conserto.


### 3.11.30 P30 — Armazenagem / reserva

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P30); `fontes/e13/n8n-B.md` (sem seção P30)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P30 (linha 289)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 2; fonte completa: `fontes/e13/automacao-tarefas.md` §P30 (linha 481)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (único robô do catálogo que alcança P30) (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- (trava) trava-O1 · operação: Material não anda sem bipe (RN-33). Ligação inferida · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:271`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- (inventário) A tabela `tarefas` do Estoki já tem o tipo `armazenagem` (`src/types/tarefas.ts:2-11`); não é regra gatilho → tarefa → **—** · Estoki · Zapp: — (`anexos/TAREFAS-KANBAN-CALENDARIO.md:64`)

**Cartões do plano de replicação** (5; fonte completa: `fontes/e13/plano-rb.md` §P30 (linha 374)):

- RB-106 (onda 4 · ES · migration): Etiqueta QR `VOL-` por volume, bip em cada setor e recusa de volume que pulou setor (RN-33) (deduzido)
- RB-107 (onda 4 · ES · migration): Custódia RN-35: alerta de aceite em 15 min e 1 h, contagem cega diária, testes de governança (deduzido)
- RB-108 (onda 4 · ES · migration): Tempo parado por setor calculado de verdade (recebimento 4 h, triagem 8 h, expedição 24 h, estoque sem pedido 30 dias)…
- RB-109 (onda 4 · ES · migration): Armazenagem: estado 'em movimentação', reserva por pedido, perfil do volume e classificação da mercadoria
- RB-110 (onda 4 · ES · migration): Inventário com 3ª contagem e 'Ajustado' como etapa

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 1; fonte completa: `fontes/e13/falhas-fa.md` §P30 (linha 264)):

- FA-30 (alta): sem unidade (display = 12) e com 4 fontes de saldo.


### 3.11.31 P31 — Agendar gravação

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P31 (linha 225); `fontes/e13/n8n-B.md` (sem seção P31)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-50 · Bitrix24 - Agendamento Mudança de Etapa (SILK TÊXTIL) (`LqL5DxG7UCW3OK-CwMIt6`) | inativo, arquivado | Esperava até a data/hora agendada e mudava a etapa do card de silk têxtil (SPA 1296): a gravação entrava na fila na hora marcada. | Nenhum defeito apontado (arquivado); token Bitrix no nó. | Fast (agenda da gravação) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-120, regra R-25) | `fontes/n8n/N8N-N1.md:75` |
| N2-106 · Cronograma Manuseio (`T47r3GqOByd8Q9FI`) | inativo | Lembrete seg–sex 16h no grupo do Bitrix: das 16h às 17h30 programar no app externo o que gravar/manusear amanhã; fora da janela não é feito. | Depende de app externo; token Bitrix e CLIENT_ID do bot no nó. | Fast (+ aviso pelo Zapp) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-119/RB-120) | `fontes/n8n/N8N-N2.md:45` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (10 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P31 (linha 293)):

- Silk \| Têxtil (1296) · 268 Planejamento · Agendado / Urgente → 3300 / 3302: distribui para 9 Studios (criado por Deive Silva, Coord. Gravação) [**3310 apagado** (por Studio e produto); desligado: **Sim** (3300): busca de data/hora de agendamento na…; correção: V-25 contava esta URL de teste entre as 17: está **desligada**, não roda] (ROBOS-1296.md:15-80; RES:36; VAL:51)
- Silk \| Vinílico/UV \| Plano (1300) · 270 · Agendado / Urgente → 3468 / 3470: distribui para 5 Studios [**3484 apagado**] (ROBOS-1300.md:15-55)
- Silk \| Vinílico/UV \| Rotativo (1304) · 1110 · Agendado / Urgente → 3614 / 3616: distribui para 5 Studios [**3606 apagado**; desligado: **Sim** (3614): URL de teste de agendamento; correção: URL de teste desligada] (ROBOS-1304.md:175-216; RES:36)
- Fiber \| Laser (1284) · 1112 · Agendado / Urgente → 3752 / 3756: distribui para 4 Studios [**3766 apagado**] (ROBOS-1284.md:143-177)
- Laser \| CO2 (1288) · 1344 · Agendado / Urgente → 3838 / 3840: distribui para 2 Studios [**3854 apagado**] (ROBOS-1288.md:79-101)
- Laser \| UV (1292) · 1346 · Agendado / Urgente → 3910 / 3912: 1 Studio [**3942 apagado**] (ROBOS-1292.md:47-64)
- Tampografia (1308) · 1126 · Agendado / Urgente → 3952 / 3954: distribui para 4 Studios [**3968 apagado**] (ROBOS-1308.md:143-177)
- Hot Stamping (1312) · 276 · Agendado / Urgente → 4042 / 4044: 1 Studio [**4058 apagado**] (ROBOS-1312.md:15-45)
- Prensa Térmica (1970) · 1132 · Agendado / Urgente → 4086 / 4088: distribui para 11 Studios [**4102 apagado**; desligado: **Sim** (os dois): URL de teste de agendamento; correção: URL de teste desligada] (ROBOS-1970.md:15-94; RES:36)
- Silk \| Decalque (2050) · 1356 · Agendado / Urgente → 3706 / 3708: 1 Studio [**3722 apagado**; desligado: **Sim** (3706): URL de teste de agendamento; correção: URL de teste desligada] (ROBOS-2050.md:15-33; RES:36)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 8; fonte completa: `fontes/e13/automacao-tarefas.md` §P31 (linha 493)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Design V2 · Fechamento de O.S. · Finalizado: `os.fechada` (#13): Fast "Aceitar O.S." (regra 18). Robô: **[PARCIAL]** (ao Fast sem arte nem nº do pedido). Anexo marca P20→P31 (`anexos/AUTOMACAO-POR-ETAPA.md:376`)
- Estoki V2 · Triagem · Aprovadas: `triagem.ok` (#22) → Fast agenda (regra 25). Robô: **[A CONSTRUIR]**. Anexo marca P31 (`anexos/AUTOMACAO-POR-ETAPA.md:435`)
- Fast V2 · Gravação · Na fila: `os.fechada` → "Aceitar ou devolver O.S." (regra 18). Quem: GENTE (Coord. de Gravação) · Bitrix: "Criar Agendamento" · Robô: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:397`…)
- Fast V2 · Gravação · No jeito: Ao receber `triagem.ok` (#22) do item: material disponível; quantidade ajustada +2 %. Quem: AUTO · Bitrix: 10 "Adicionar Tiragem" · Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:402`)
- Fast V2 · Gravação · Agendado: `agendar_maquina` sugere máquina e horário livres; coordenação confirma com 1 clique (ou automático pela regra). Quem: GENTE (1 clique) · Bitrix: etapas "Material Agendado / Urgente / Diária"; Booking (50 estações) · Robô: **[CONSTRUÍDO]** agenda e trava; 50 estações e horário… · trava: trava-O6 (`anexos/AUTOMACAO-POR-ETAPA.md:403`)
- (função) `agendar_maquina` · Fast: Agenda por máquina e horário com trava de conflito `Fast_Gravacoes_V2/supabase/migrations/20260511192402_…sql:1-49` (`check_job_overlap`) · trava: **[CONSTRUÍDO]** (`anexos/AUTOMACAO-POR-ETAPA.md:79`)
- (trava) trava-O6 · operação: Duas gravações não ocupam a mesma máquina no mesmo horário (`check_job_overlap`) · trava: **[CONSTRUÍDO]**: `check_job_overlap` + teste `src/components/calendar/CalendarTimeline.test.tsx` (`anexos/AUTOMACAO-POR-ETAPA.md:276`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 3):

- **Regra 18** (P20→P31): "Aceitar ou devolver O.S. {n}" — ver linha completa em P20. **[PARCIAL]** → **Coord. de Gravação** · Fast Gravações V2 (quadro Gravação) · Zapp: Sim, aceite travado (`anexos/TAREFAS-KANBAN-CALENDARIO.md:339`…)
- **Regra 25** (P31): Estoki → `triagem.ok` → **"Agendar gravação (máquina e horário)"**: abre a agenda de máquinas. Prazo: proposta 1 dia útil. Estado: **[A CONSTRUIR]** para o evento; agenda por máquina e horário **[CONSTRUÍDO]**… → **Coord. de Gravação** · Fast Gravações V2 (quadro Gravação) · Zapp: Sim (cópia); quando o job ganha máquina e horário, `fim_previsto` e `recurso_id` vão para… (`anexos/TAREFAS-KANBAN-CALENDARIO.md:346`…)
- (calendário) Agenda de recursos fica no Fast (`WeeklyCalendar.tsx`, `CalendarTimeline.tsx`, `check_job_overlap`); faltam: 50 estações do Booking do Bitrix (15 tipos) em `machines` **[A CONSTRUIR]**, horário com fuso (hoje texto `HH:mm`) e horário útil de cada… → **—** · Fast · Zapp: — (`anexos/TAREFAS-KANBAN-CALENDARIO.md:85`…)

**Cartões do plano de replicação** (12; fonte completa: `fontes/e13/plano-rb.md` §P31 (linha 386)):

- RB-059 (onda 3 · DS · migration): Mapa de técnicas 1:1 com os ids do Fast (26 técnicas, sem fundir nem apagar nenhuma) (deduzido)
- RB-060 (onda 3 · DS · sem migration): Envio completo da O.S. ao Fast (prioridade real, local, tamanho, cores, Pantone, alertas, arquivos, 1ª peça, arte…
- RB-061 (onda 3 · FG · migration): Ordem do Fast recebe os dados novos da O.S. (técnica exata, local, tamanho, cores, Pantone, arquivos, pedido/item)…
- RB-079 (onda 3 · GI · migration): Ficha técnica Produto × Técnica versionada no Gifts, editada só pelos líderes técnicos do Fast, com aceite do Fast…
- RB-081 (onda 3 · FG · migration): Ficha técnica do Fast com parâmetros estruturados (tinta, tela, rodo, demãos, cura) e ligada à ordem (deduzido)
- RB-101 (onda 4 · ES · migration): Estoki emite `triagem.ok` com a quantidade liberada ao Fast, Finance (2ª parcela), Supply e Champions (deduzido)
- RB-111 (onda 4 · ES · migration): Requisição de material por setor e estúdio (ST01–ST05) com foto e aceite de quem recebe; recebe `material.requisitado`…
- RB-112 (onda 4 · FG · migration): Fast pede material ao estoque e registra a chegada ao estúdio (data + foto)
- RB-113 (onda 4 · FG · migration): Estados de produção do Fast como fila (Urgente/Diária/Programada), aprovação de 1ª peça, material coletado, pendências…
- RB-117 (onda 4 · FG · migration): Agenda de máquinas: as 50 estações (15 tipos) do Bitrix em `machines`, com fuso e horário útil; conflito recusado
- RB-118 (onda 4 · FG · migration): Fila de produção de tela e clichê ligada à ordem
- RB-120 (onda 4 · FG · migration): Adoção do promo-tarefas no Fast: quadros Gravação e Manuseio; R-18, R-25, R-26 e 'Repor peças' (deduzido)

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 3; fonte completa: `fontes/e13/falhas-fa.md` §P31 (linha 270)):

- FA-30 (alta): O.S. chega incompleta à Fast.
- FA-42 (alta): crons do Fast com 401 por 2 meses enquanto auditorias diziam “íntegro”.
- FA-50 (média): reserva por técnica (dono disse por estúdio); telas com dados simulados.


### 3.11.32 P32 — Gravação interna

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P32 (linha 234); `fontes/e13/n8n-B.md` (sem seção P32)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-23 · Aprovação Peça Piloto Grupo Bitrix (`_iw8EQazTNKLHedNZbmtG`) | ativo | Pega as fotos da peça piloto do card e manda, pelo bot, ao grupo do Bitrix para aprovação. | A aprovação acontece no chat, sem registro de quem aprovou nem quando; token Bitrix e CLIENT_ID do bot nos nós. | Fast (registro de primeira peça, DD-39/DD-40); foto do fornecedor pelo Supply; aviso pelo Zapp | RB-114 (cita N1-23) | `fontes/n8n/N8N-N1.md:48` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (10 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P32 (linha 312)):

- Silk \| Têxtil (1296) · Studios ST01–ST09 (9 funis) → 18 modelos (agendado + peça piloto), ex. 3336/3344 [não / n8n prod `<mascarado>` (aprovação de peça piloto)] (ROBOS-1296.md:141-427)
- Silk \| Vinílico/UV \| Plano (1300) · SVP01–SVP05 → 10 modelos, ex. 3490/3500 [não / n8n prod `<mascarado>`] (ROBOS-1300.md:92-249)
- Silk \| Vinílico/UV \| Rotativo (1304) · SVR01–SVR05 → 10 modelos, ex. 3582/3588 [não / n8n prod `<mascarado>`] (ROBOS-1304.md:9-168)
- Fiber \| Laser (1284) · FB01–FB04 → 8 modelos, ex. 1664/3778 [não / n8n prod `<mascarado>`] (ROBOS-1284.md:9-136)
- Laser \| CO2 (1288) · LC01–LC02 → 4 modelos, ex. 3860/3870 [não / n8n prod `<mascarado>`] (ROBOS-1288.md:9-72)
- Laser \| UV (1292) · LUV01 → 2 modelos (3926/3934) [não / n8n prod `<mascarado>`] (ROBOS-1292.md:9-40)
- Tampografia (1308) · TP01–TP04 → 8 modelos, ex. 3974/3982 [não / n8n prod `<mascarado>`] (ROBOS-1308.md:9-136)
- Hot Stamping (1312) · HS01 · «⏱ Material \| Agendado» e «✨ Material Finalizado» → 4064 (agendado) e 4074 (peça piloto) [não / n8n prod `<mascarado>`; correção: **Achado (defeito)**: o 4074 move o cartão de **Tampografia (1308)**, não o de Hot Stamping — cópia de modelo sem ajuste] (ROBOS-1312.md:52-75)
- Prensa Térmica (1970) · PRT-01–PRT-11 → 22 modelos, ex. 4108/4116 [não / n8n prod `<mascarado>`] (ROBOS-1970.md:168-517)
- Silk \| Decalque (2050) · SD01 → 2 modelos (3730/3740) [não / n8n prod `<mascarado>`] (ROBOS-2050.md:47-76)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 8; fonte completa: `fontes/e13/automacao-tarefas.md` §P32 (linha 512)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Fast V2 · Gravação · Em produção: `gravacao.iniciada`; primeira peça com foto → aprovação (DD-39). Quem: FÍSICO + GENTE · Bitrix: "Aprovação Peça Piloto" · Robô: **[A CONSTRUIR]** (malha #23) · trava: trava-O5 (`anexos/AUTOMACAO-POR-ETAPA.md:404`)
- Fast V2 · Gravação · (campo Perdas): Ao mudar perdas: ajustada − perdas ≥ pedido → segue; senão Pausado + "Repor peças" ao Compras; acima de 2 % → gravador repõe ou abate. Quem: AUTO · Bitrix: 4706–4724 · Robô: **[PARCIAL]** (registro de perdas existe; regra não). Anexo marca P32, RN-13 · trava: trava-O4 (`anexos/AUTOMACAO-POR-ETAPA.md:405`)
- Fast V2 · Gravação · Finalizado: `gravacao.concluida` (#24) → Manuseio (regra 26) + espelho no pedido. Quem: AUTO · Bitrix: 4628… "Atualizar Etapas" · Robô: **[PARCIAL]**: só interno (`supabase/migrations/20260723125433_…sql:217` cria `packaging_tasks`). Faixa P32–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:406`)
- Fast V2 · Gravação · Atrasado: Ao vencer o fim previsto: move para Atrasado e avisa coordenação e closer. Quem: AUTO · Robô: **[PARCIAL]** (coluna de exceção existe; aviso não) (`anexos/AUTOMACAO-POR-ETAPA.md:407`)
- (trava) trava-O4 · operação: Quantidade ajustada − perdas < pedido → lote parado e reposição (R-10, 4706–4724, RN-13) · trava: **[PARCIAL]**: perdas registradas (`Fast_Gravacoes_V2/supabase/migrations/20261129210000_production_losses_contador_atomico.sql`); regra "ajustada − perdas ≥… (`anexos/AUTOMACAO-POR-ETAPA.md:274`…)
- (trava) trava-O5 · operação: Primeira peça aprovada antes do lote (DD-39, DD-40) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:275`)
- (trava) trava-O6 · operação: Uma máquina, um horário (`check_job_overlap`) · trava: **[CONSTRUÍDO]** (`anexos/AUTOMACAO-POR-ETAPA.md:276`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 2):

- Fila 32–41: `gravacao.perdas` → **"Repor peças"** → **Compras** · Supply (inferido: "Compras" no anexo) · Zapp: NÃO VERIFICADO (`anexos/TAREFAS-KANBAN-CALENDARIO.md:364`)
- Tarefa de quadro sem número de regra: **"Primeira peça"** e **"Perdas → reposição"** no quadro Gravação → **Coord. de Gravação (inferido: dono do quadro)** · Fast Gravações V2 (quadro Gravação) · Zapp: Sim, mas **aprovar primeira peça fica travado** (`anexos/TAREFAS-KANBAN-CALENDARIO.md:305`…)

**Cartões do plano de replicação** (8; fonte completa: `fontes/e13/plano-rb.md` §P32 (linha 405)):

- RB-062 (onda 3 · DS · migration): Primeira peça em toda O.S.; a marca só define se o cliente também aprova (deduzido)
- RB-081 (onda 3 · FG · migration): Ficha técnica do Fast com parâmetros estruturados (tinta, tela, rodo, demãos, cura) e ligada à ordem (deduzido)
- RB-113 (onda 4 · FG · migration): Estados de produção do Fast como fila (Urgente/Diária/Programada), aprovação de 1ª peça, material coletado, pendências…
- RB-114 (onda 4 · FG · migration): Primeira peça com foto, quem aprova, quando, motivo de reprovação e trava do lote; eventos de 1ª peça (deduzido)
- RB-115 (onda 4 · FG · migration): Perdas RN-13: % sobre a tiragem, alerta acima de 2%, reposição ou abatimento, foto; 'ajustada − perdas ≥ vendida'…
- RB-116 (onda 4 · FG · migration): Fast emite `gravacao.concluida` e `manuseio.concluido` para fora e espelha a etapa no item do pedido (deduzido)
- RB-118 (onda 4 · FG · migration): Fila de produção de tela e clichê ligada à ordem
- RB-120 (onda 4 · FG · migration): Adoção do promo-tarefas no Fast: quadros Gravação e Manuseio; R-18, R-25, R-26 e 'Repor peças' (deduzido)

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 1; fonte completa: `fontes/e13/falhas-fa.md` §P32 (linha 278)):

- FA-50 (média): perda aceita de 5% no código (dono disse 2%).


### 3.11.33 P32b — Gravação externa

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P32b (linha 242); `fontes/e13/n8n-B.md` (sem seção P32b)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-76 · Buscar Fornecedores Compras Gravação (`ERfhZM2TwUTqSMus`) | ativo | Converte a técnica (24 técnicas fixas no código) e grava na SPA 2212 as gravadoras marcadas com ela; anexa as fotos do SKU. | Quando não acha gravadora, o nó «Limpa Campo SPA» apaga o campo na SPA 2018 (cotação), não na 2212. | Supply lendo Singu (técnicas da empresa) e Gifts (técnicas e fotos) | RB-072 (cita N1-76) | `fontes/n8n/N8N-N1.md:101` |
| N1-77 · Buscar Fornecedores COT Gravação (`MqfcMjdHhMfkabOE`) | ativo | Igual ao N1-76, gravando na SPA 2018 (cotação de gravação). | Nenhum defeito próprio apontado; token Bitrix em 6 nós. | Supply | RB-072 (o plano liga N1-77 a RB-040/072/073, §9) | `fontes/n8n/N8N-N1.md:102` |
| N2-102 · Criar SPA COT COMPRAS GRAVAÇÃO (`jeVyfAyBtBECWEp5`) | ativo | Cópia da N2-101 para Compras (SPA 2212): uma cotação por gravadora marcada. | Cópia ativa da N2-101; token Bitrix em 4 nós. | Supply | RB-072 (o plano liga N2-101–104 a RB-040/072/073, §9) | `fontes/n8n/N8N-N2.md:41` |
| N2-130 · Enviar Mensagem COT Fornecedor Gravação (`p6a0wdS8vA78KvBb8lLEB`) | ativo | Cópia da N2-129 para gravadora: pede o preço da personalização com técnica, local, nº de cores e tamanho. | Cópia ativa da N2-129. | Supply + Zapp; ficha técnica do Gifts (DD-37) | RB-073 (cita N2-130) | `fontes/n8n/N8N-N2.md:69` |

Também tocam o passo (linha completa no passo indicado): N1-23 · Aprovação Peça Piloto Grupo Bitrix (`_iw8EQazTNKLHedNZbmtG`) → P32; N2-101 · Criar SPA COT COMERCIAL GRAVAÇÃO (`zyJspvR9Spjt77Wx`) → P07.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (4 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P32b (linha 331)):

- Solicitação \| Revenda (2212) · 1594 Cot \| Gravação · «Levantamento \| Fornecedores» → 3242: manda o produto ao n8n para criar cartões por gravadora [n8n prod `<mascarado>`] (ROBOS-2212.md:108-116)
- 2212 · 1594 · «Lista \| Transmissão \| Fornecedores» → 3244: produto, título "COT \| fornecedor \| item" e contato (ROBOS-2212.md:118-126)
- 2212 · 1594 · «Cotação \| Semi-automática» → 3246: envia à gravadora técnica, local, nº de cores, tamanho e quantidade (WhatsApp pelo n8n / e-mail pelo BizProc); sem escolha, volta [**3214 apagado**; n8n prod `<mascarado>` (2 chamadas)] (ROBOS-2212.md:128-147)
- 2212 · 1594 · «✅ Fornecedor \| Selecionado» → 3256: move cópias e original para o Histórico 1730. **Não cria Ordem de Compra** (o 2468 só existe no funil 1580) (ROBOS-2212.md:149-161)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 4; fonte completa: `fontes/e13/automacao-tarefas.md` §P32b (linha 530)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (P32b fica dentro da faixa pela ordem do índice, `capitulos/03-JORNADA-DO-PEDIDO.md:87-89`; o anexo não cita P32b nesta linha) (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Supply V2 · Compras · Cotação: `cotar_fornecedor`: **gravadora pela técnica**; ranking. Robô: **[PARCIAL]**; cotação por técnica **[A CONSTRUIR]**. Anexo marca P21 e P32b · trava: trava-D7, trava-O7 (`anexos/AUTOMACAO-POR-ETAPA.md:385`)
- (trava) trava-T5 / trava-D7 · dinheiro: Gatilho da parcela de **gravação externa: coleta liberada** · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:193-194`…)
- (trava) trava-O7 · operação: Tudo passa pelo estoque; **fornecedor não entrega direto na gravadora** (plano-D19, RN-33, divergência 4 do BX-B2: a SPOT podia entregar direto na gravadora) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:277`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 0):

- Nenhuma regra gatilho → tarefa nos anexos para este passo.

**Cartões do plano de replicação** (2; fonte completa: `fontes/e13/plano-rb.md` §P32b (linha 420)):

- RB-072 (onda 3 · SU · migration): Cotação com separação por tipo de produto, cotação de gravação, fornecedor principal/secundário/sugerido e vínculos…
- RB-076 (onda 3 · SU · migration): Gravação externa: O.S. à gravadora, validação do recebimento, produção (no prazo/risco/atraso), finalização…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P32b (linha 284)):

- FA-26 (**crítica**): gravação externa em 9 etapas com teto só no painel da VPS.
- FA-29 (alta): tabela de 8 gravadoras (~2.365 faixas, 47 inconsistências) só no legado.


### 3.11.34 P33 — Manuseio e embalagem

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P33 (linha 255); `fontes/e13/n8n-B.md` (sem seção P33)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

Também tocam o passo (linha completa no passo indicado): N2-106 · Cronograma Manuseio (`T47r3GqOByd8Q9FI`) → P31.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P33 (linha 342)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 5; fonte completa: `fontes/e13/automacao-tarefas.md` §P33 (linha 543)):

- Champions V2.1 · Pedido · Em produção: Espelho do pedido. Robô: **[A CONSTRUIR]**. Faixa P19–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:337`)
- Fast V2 · Gravação · Finalizado: `gravacao.concluida` (#24) → Manuseio (regra 26). Robô: **[PARCIAL]** (só interno). Faixa P32–P33 (`anexos/AUTOMACAO-POR-ETAPA.md:406`)
- Fast V2 · Manuseio · Fila: Recebe da gravação (regra 26) ou, para item liso, direto de `triagem.ok`. Quem: AUTO · Bitrix: funil Planejamento \| Times · Robô: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:409`…)
- Fast V2 · Manuseio · Em manuseio: Checklist de embalagem obrigatório; prazo 8 h (plano-D51, pendente). Quem: FÍSICO · Robô: **[PARCIAL]** (`packaging_checklist_items` existe) (`anexos/AUTOMACAO-POR-ETAPA.md:414`)
- Fast V2 · Manuseio · Finalizado: `manuseio.concluido` (#25) → Loggi "Programar expedição" + Estoki "Conferir pedido completo" (regra 27); presente/brinde → "inserir presente na caixa". Quem: AUTO · Bitrix: 4616 · Robô: **[PARCIAL]**: só interno (`20260723142509_…sql:18` cria `shipments`). Faixa P33–P34 (`anexos/AUTOMACAO-POR-ETAPA.md:415`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 26** (P33): Fast (quadro Gravação) → `gravacao.concluida` → **"Manusear, embalar e montar kit — {pedido}"**, com checklist de embalagem. Prazo: manuseio 8 h (plano-D51, pendente). Estado: **[PARCIAL]**: só interno, um gatilho cria `packaging_tasks`… → **Manuseio e Embalagem (time próprio, separado da gravação)** · Fast Gravações V2 (quadro Manuseio) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:347`…)

**Cartões do plano de replicação** (6; fonte completa: `fontes/e13/plano-rb.md` §P33 (linha 429)):

- RB-111 (onda 4 · ES · migration): Requisição de material por setor e estúdio (ST01–ST05) com foto e aceite de quem recebe; recebe `material.requisitado`…
- RB-115 (onda 4 · FG · migration): Perdas RN-13: % sobre a tiragem, alerta acima de 2%, reposição ou abatimento, foto; 'ajustada − perdas ≥ vendida'…
- RB-116 (onda 4 · FG · migration): Fast emite `gravacao.concluida` e `manuseio.concluido` para fora e espelha a etapa no item do pedido (deduzido)
- RB-119 (onda 4 · FG · migration): Manuseio por times (Manu 01–10), fila, 1º kit como primeira peça, perdas como etapa e contagem antes da coleta
- RB-120 (onda 4 · FG · migration): Adoção do promo-tarefas no Fast: quadros Gravação e Manuseio; R-18, R-25, R-26 e 'Repor peças' (deduzido)
- RB-124 (onda 4 · FG · migration): Boxes de entrada e saída do manuseio (funil 960 / SPA 2264)

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P33 (linha 291)):

- FA-30 (alta): kit nominal e identificação da caixa não vêm na O.S..
- FA-50 (média): caixas P/M/G/GG (19/11) fora do manual.


### 3.11.35 P34 — Pedido completo / romaneio

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P34 (linha 263); `fontes/e13/n8n-B.md` §P34 (linha 147)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-16 · Agrupar Pedidos Expedição Saida (`pT2gShSexJ5D4Vkl`) | ativo | Mantém um card de expedição de saída (SPA 1506) por negócio; se já existe, soma quantidades e volumes do card novo. | A soma não tem trava contra o mesmo produto chegar duas vezes. | Estoki | RB-125 (cita N1-16) | `fontes/n8n/N8N-N1.md:41` |
| N2-141 · Gerador de Etiquetas PDF - Corrigido (`i4415XhbD1yFXZpb`) | inativo | Gera etiqueta de volume 10×15 cm com código de barras da NF (HTML → PDF). | No mesmo fluxo há modelos soltos de comprovante de PIX/boleto com a aparência do Inter, Sicoob e Transfeera (contra REGRAS-PAGAMENTO B3). | Estoki ou Loggi | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-125, impressão de NF e etiquetas) | `fontes/n8n/N8N-N2.md:80` |
| My workflow 24 (`6Mhcc1306Sv0HZL4`) | Arquivado | Protótipo da etiqueta de volume 10×15 cm com código de barras, junto da DANFE, do nº da NF e do total de volumes (HTML → PDF) (também P37) | Protótipo nunca ligado (N3:51; N5:70) | Estoki (etiqueta de volume) | RB-125 (pelo papel: impressão de NF e etiquetas) | `fontes/n8n/N8N-N3.md:51`; `fontes/n8n/N8N-N5.md:70` |

Também tocam o passo (linha completa no passo indicado): N2-114 · 📄 Emissão NF Simples Remessa → Bitrix24 (`qzY4GNzfVbex68bq`) → P36.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (2 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P34 (linha 346)):

- Expedição \| Saídas (1506) · 476 Despachar \| Material · «Agrupar \| Ítens \| Pedido» → 3282: "Agrupar" ou "Envio Único" → manda o item ao n8n para consolidar o pedido; se já agrupado, bloqueia e volta [n8n prod `<mascarado>` (2 chamadas)] (ROBOS-1506.md:15-37)
- 1506 · 476 · «Pedido \| Reagrupado» → 3284: junta os produtos no cartão do negócio e avisa quais produtos ainda faltam (ROBOS-1506.md:39-58)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 7; fonte completa: `fontes/e13/automacao-tarefas.md` §P34 (linha 557)):

- Fast V2 · Manuseio · Finalizado: `manuseio.concluido` (#25) → Estoki "Conferir pedido completo" (regra 27). Robô: **[PARCIAL]**. Faixa P33–P34 (`anexos/AUTOMACAO-POR-ETAPA.md:415`)
- Estoki V2 · Expedição – Saída · Liberado para expedição: Recebe de `manuseio.concluido`. Quem: AUTO · Bitrix: 4614 · Robô: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:438`…)
- Estoki V2 · Expedição – Saída · Contagem: Contagem < pedido → "não lacre a caixa, recontagem". Quem: FÍSICO + AUTO · Bitrix: 4618 · Robô: **[A CONSTRUIR]** · trava: trava-O3 (`anexos/AUTOMACAO-POR-ETAPA.md:443`)
- Estoki V2 · Expedição – Saída · Pedido completo: Todos os itens chegaram → `pedido.completo` → Faturamento (regra 28); volumes = soma das caixas PP…GG. Quem: AUTO · Bitrix: 4616, 4622 · Robô: **[PARCIAL]**: `supabase/functions/picking-confirm/index.ts:181`; soma de caixas **[A CONSTRUIR]** · trava: trava-F1, trava-F2 (`anexos/AUTOMACAO-POR-ETAPA.md:444`)
- (trava) trava-O3 · operação: Contagem menor que o pedido → "não lacre a caixa" (R-08, 4618) · trava: **[A CONSTRUIR]** ("não lacre": sem resultado) (`anexos/AUTOMACAO-POR-ETAPA.md:273`…)
- (trava) trava-F1 · fiscal: Só o Finance (Faturamento) emite; o Estoki só pede (`pedido.completo`) (plano-D1, regra 28) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:233`…)
- (trava) trava-F2 · fiscal: Pedido completo e conferido antes de emitir: contagem ≥ pedido (R-08); todos os itens chegaram (R-09) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:234`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 27** (P34→P35): Fast (quadro Manuseio) → `manuseio.concluido` → **"Conferir pedido completo e separar volumes"** no Estoki (+ "Programar a expedição" no Loggi, em P35). Prazo: expedição 24 h (plano-D51, pendente). Estado: **[PARCIAL]**: só interno… → **Expedição – Saída** · Estoki V2 (quadro Expedição Saída) · Zapp: Sim, mas **contagem fica travada** (`anexos/TAREFAS-KANBAN-CALENDARIO.md:348`…)

**Cartões do plano de replicação** (6; fonte completa: `fontes/e13/plano-rb.md` §P34 (linha 442)):

- RB-108 (onda 4 · ES · migration): Tempo parado por setor calculado de verdade (recebimento 4 h, triagem 8 h, expedição 24 h, estoque sem pedido 30 dias)…
- RB-121 (onda 4 · ES · migration): Adoção do promo-tarefas no Estoki: Expedição Entrada, Triagem e Expedição Saída; R-21, R-23, R-27, R-29; a tabela…
- RB-125 (onda 5 · ES · migration): Expedição de saída: contagem, agrupar/reagrupar, presente do comprador, NF e etiquetas, conferência, 'não lacre'…
- RB-126 (onda 5 · ES · migration): Estoki emite `pedido.completo` (pronto para expedir) e `romaneio.pronto` com peso real (deduzido)
- RB-127 (onda 5 · ES · migration): Box de saída no Estoki com foto de saída, documento assinado e documento do motorista (deduzido)
- RB-149 (onda 5 · CH · migration): Expedição/faturamento parcial pedido pelo vendedor e aprovado pela Gestão Administrativa (deduzido)

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 1; fonte completa: `fontes/e13/falhas-fa.md` §P34 (linha 298)):

- FA-30 (alta): volumes inventados na tela do Estoki.


### 3.11.36 P35 — Frete de saída

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P35 (linha 273); `fontes/e13/n8n-B.md` §P35 (linha 153)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-42 · Automação Bitrix - busca transportadorasCopia (`rWMIeRqmTnhMOgXy`) | inativo, arquivado | Sugeria transportadoras pela rota cidade de origem → destino e gravava a lista na SPA 1218. | Cópia arquivada do motor dos N1-79/80. | Loggi | RB-084 (função; o cartão cita N1-79, 80) | `fontes/n8n/N8N-N1.md:67` |
| N1-79 · Buscar Transportadoras \| COTAÇÃO TRANSPORTE (`054ml58YIAUo2Yx1`) | ativo | Normaliza cidades de origem e destino, procura as transportadoras que fazem a rota e soma à lista do card de cotação de transporte (SPA 1218). | Nenhum defeito de lógica apontado; token Bitrix em 3 nós. | Loggi (cadastro no Singu, DD-03) | RB-084 (cita N1-79) | `fontes/n8n/N8N-N1.md:104` |
| N2-94 · Cotação Automatica LOG (`lLI5ZgwntfyjVy8w`) | ativo | Do card de cotação de transporte (SPA 1218) cota em Rodonaves, Jamef, Braspress, FedEx/TNT, Total Express ou Melhor Envio e grava valor, nº e prazo; cada opção do Melhor Envio vira um card. | Jamef chamado no ambiente de homologação (`api-qa`); usuário/senha Rodonaves e Jamef e tokens Braspress, Total Express e Melhor Envio escritos em nós *_variables. | Loggi (plano-D14) | RB-085 (cita N2-94) | `fontes/n8n/N8N-N2.md:33` |
| N2-105 · Criar SPAs por Transportadoras (`l2S4SQQeATcRi9Be`) | ativo | Cria uma cotação por transportadora marcada no card de cotação de transporte (SPA 1218). | Se o card tem anexo, o fluxo baixa o arquivo e para (o nó de download não segue). | Loggi | RB-084 (cita N2-105) | `fontes/n8n/N8N-N2.md:44` |
| N2-128 · Enviar Mensagem Cotação LOG (`o5oUpgMhgc9QOoOzkzvIt`) | ativo | Pede cotação de frete à transportadora pelo WhatsApp comercial com CNPJs, cidades, peso, caixas, volumes e valor da NF. | O caminho de erro procura um nó que não existe e grava o comentário no cartão 0. | Loggi + Zapp | RB-084 (cita N2-128) | `fontes/n8n/N8N-N2.md:67` |
| Painel Cotação Sync (`O9ZOSlPDiMrgPTxn`) | Sim (5 execuções OK em 05/12) | Chamado pelo Painel de Cotação da VPS: cota em paralelo em 13 transportadoras e devolve OK / sem atendimento / erro de rede / erro; não grava (também P26–P27) | Jamef chamada na API de **homologação**; NF padrão R$ 1.000 quando falta valor; senhas e tokens de ~13 transportadoras escritos no fluxo (N3:71, :149) | Loggi (tabela de frete e escolha) | RB-085 | `fontes/n8n/N8N-N3.md:71` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (2 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P35 (linha 355)):

- Expedição \| Saídas (1506) · 476 · «Seleção Presente \| Comprador» → 1172: se faltam produtos do negócio e não é envio parcial, avisa "mix incompleto" e volta para «Pedido \| Reagrupado»; negócio completo → cria Cotações \| Log (1218)… [**3104 apagado**] (ROBOS-1506.md:60-80)
- 1506 · 1752 Despachar \| Material \| Filial · «Seleção Presente \| Comprador» → 4410: cria Cotações \| Log (1218) para a filial [**3104 apagado**] (ROBOS-1506.md:104-116)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 5; fonte completa: `fontes/e13/automacao-tarefas.md` §P35 (linha 573)):

- Loggi Flow V2 · Logística · Solicitações: Recebe `manuseio.concluido` (saída, regra 27). Robô: **[A CONSTRUIR]**. Anexo marca P19, P25, P35 (`anexos/AUTOMACAO-POR-ETAPA.md:455`)
- Loggi Flow V2 · Logística · Cotação: `cotar_frete` + ranking; NF de transporte = ¼. Robô: **[PARCIAL]** (ranking **[CONSTRUÍDO]**). Anexo marca P26 e P35 · trava: trava-F10 (`anexos/AUTOMACAO-POR-ETAPA.md:456`)
- Loggi Flow V2 · Logística · Transporte selecionado: Mais barato dentro do prazo; exceção → tarefa à logística; `frete.selecionado` (#27). Robô: **[PARCIAL]**. Anexo marca P26 e P35 (`anexos/AUTOMACAO-POR-ETAPA.md:457`)
- (função) `cotar_frete` / `contratar_transportadora` · Loggi: Ver P26 · trava: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:77`)
- (trava) trava-F10 · fiscal: NF de transporte = ¼ do valor (DD-30) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:242`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 27** (P34→P35): Fast → `manuseio.concluido` → **"Programar a expedição (frete, coleta e romaneio)"** no Loggi. Prazo: expedição 24 h (plano-D51, pendente). Estado: **[PARCIAL]** (malha #25) → **Logística** · Loggi Flow V2 (quadro Logística) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:348`…)

**Cartões do plano de replicação** (4; fonte completa: `fontes/e13/plano-rb.md` §P35 (linha 455)):

- RB-085 (onda 4 · LO · sem migration): Cotação nas 13 transportadoras que o n8n cota hoje, com as regras dele e senhas só em segredo (deduzido)
- RB-092 (onda 4 · LO · migration): Transportadora nasce 'a validar' e passa pela tarefa de homologação com checklist; não aparece na cotação antes…
- RB-122 (onda 4 · LO · migration): Adoção do promo-tarefas no Loggi: quadro Logística; R-14, R-20, R-27, R-29 (deduzido)
- RB-134 (onda 5 · LO · migration): Programar a coleta da saída: pede a NF, analisa prazos, escolhe o modal e só despacha com `nf.autorizada` (R-29)…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 9; fonte completa: `fontes/e13/falhas-fa.md` §P35 (linha 304)):

- FA-03 (alta): MCP Melhor Envio sem senha compra frete com o saldo da conta.
- FA-12 (alta): MCP Rodonaves troca a cotação oficial pela simulação no erro “99999”.
- FA-14 (alta): transportadora em 5 lugares.
- FA-24 (média): Workers de transportadora fora de repositório.
- FA-26 (**crítica**): frete real feito no painel.
- FA-27 (alta): “frete grátis acima de R$ 299” em variável do n8n.
- FA-30 (alta): Loggi com seed de demonstração no lugar das 53 faixas e 5 transportadoras reais.
- FA-42 (alta): Frenet 401 em 122 checks sem dono.
- FA-51 (alta): entrega multidestino descartada no manual.


### 3.11.37 P36 — Documento fiscal de saída

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P36 (linha 285); `fontes/e13/n8n-B.md` §P36 (linha 159)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-60 · Bling OAuth — Reautorizar Conta (`99NltupQAXv8ni5o`) | ativo | Retorno do login do Bling: identifica qual das 3 contas voltou, troca o código por tokens e grava no Supabase da VPS. | client_id e client_secret das 3 contas Bling escritos no nó «Identifica Conta». | Finance (`bling-proxy`) | RB-018 (função: Bling por empresa emissora; o plano não cita este fluxo) | `fontes/n8n/N8N-N1.md:85` |
| N2-114 · 📄 Emissão NF Simples Remessa → Bitrix24 (`qzY4GNzfVbex68bq`) | ativo | Gatilho do banco de logística: monta o pedido de NF de simples remessa (itens, volumes, peso, valor) e manda pelo bot do Bitrix ao Financeiro. Roda de verdade (05/12). | Um único destinatário fixo do Financeiro no código; chave do Supabase da Atomica e CLIENT_ID do bot nos nós; editado em 04/12. | Finance emite (aviso pelo Zapp); pedido nasce no Estoki/Loggi | RB-133 (cita N2-114) | `fontes/n8n/N8N-N2.md:53` |
| N2-160 · NFe Bling (`TVBNj3IFZPMa8aEj`) | ativo | Do card de faturamento (SPAs 1470/1474) valida, monta a NF-e (cliente, natureza, NCM, frete, volumes) e cria no Bling. | O nó «Cria NFe Rascunho» não está ligado ao «Emitir»: a nota fica em rascunho e DANFE, etiqueta e atualização do card não acontecem; tokens e client_secret do Bling numa tabela de um Postgres de teste. | Finance | RB-130 (cita N2-160) | `fontes/n8n/N8N-N2.md:99` |
| N2-161 · Nfe Bling - Endereço Diferente (`BOvTngw6bu8QKwyG`) | ativo | Cópia da N2-160 para entrega em endereço diferente (destinatário vindo da chamada); aqui emite, baixa DANFE, gera etiqueta e atualiza o card. | Nenhum defeito próprio apontado; tokens do Bling na mesma tabela de teste. | Finance (endereço do Singu) | RB-130 (cita N2-161) | `fontes/n8n/N8N-N2.md:100` |
| N2-162 · NFe Financeiro - Reemissão (`HbmikHJB2p32AX9E`) | ativo | Chamado pelo Painel Financeiro: limpa número, chave, PDF, XML e erro da NF, volta a PROCESSANDO e chama o fluxo principal (N2-164). Roda de verdade (05/12). | Chama o N2-164 sem autenticação; apaga os dados da NF anterior (o alvo pede reemissão com motivo, sem apagar). | Finance | RB-131 (cita N2-162) | `fontes/n8n/N8N-N2.md:101` |
| N2-164 · Nota Fiscal \| Painel Financeiro (`kfNhnBZZ50ITnlqk`) | ativo | Do Painel Financeiro: confere NCM de 8 dígitos em todos os itens, valida o CNPJ na CNPJá, cria e emite a NF-e no Bling, baixa DANFE, gera etiqueta e grava a NF. | Alterado e testado à mão em 05/12 (DD-24); chave do Supabase da Atomica e chave da CNPJá escritas nos nós; webhook sem autenticação. | Finance (o Painel Financeiro sai, plano-D30) | RB-130 (cita N2-164) | `fontes/n8n/N8N-N2.md:103` |
| NFe Bling (`TVBNj3IFZPMa8aEj`) | Sim | Robô do card: lê produtos e NCM, acha/cria o cliente no Bling, cria e emite a NF-e, baixa a DANFE, gera etiquetas de volume, sobe no Drive e atualiza o card; sem produto/NCM → "Pendência" | Token do Bitrix em ~15 nós (N3:145); nenhuma execução desde 04/12; o plano registra, pelo N2, que o nó de criação não está ligado à emissão — NÃO VERIFICADO nestes relatórios (plano:495) | Finance (emissão de NF; NCM vem do Gifts) | RB-130 | `fontes/n8n/N8N-N3.md:53` |
| Nfe Bling - Endereço Diferente (`BOvTngw6bu8QKwyG`) | Sim | Mesma emissão, com o endereço de entrega diferente saindo na NF | Token do Bitrix escrito (N3:146) | Finance lendo o endereço de entrega do Singu/Champions | RB-130 | `fontes/n8n/N8N-N3.md:54` |
| Nfe Cancelamento (`u0oL20xK1jbeBmzC`) | Arquivado | Conferia a NF no Bling e apagava a NF do banco, a NF de venda do pedido e as cotações de frete ainda não coletadas | **Apaga** a NF do banco (não marca), mesmo com a NF ainda válida no Bling (N3:55, :123; N5:72) | Finance (cancelar marca, não apaga) | RB-131 | `fontes/n8n/N8N-N3.md:55`; `fontes/n8n/N8N-N5.md:72` |
| NFe Financeiro - Reemissão (`HbmikHJB2p32AX9E`) | Sim | Limpa número, chave, PDF e XML da NF e chama de novo o fluxo principal, reaproveitando o rascunho do Bling | Nenhum defeito descrito (N3:56) | Finance | RB-131 | `fontes/n8n/N8N-N3.md:56` |
| Nota Fiscal - Painel Financeiro (`kfNhnBZZ50ITnlqk`) | Sim (mexido em 05/12) | Motor atual da NF, chamado pelo Painel Financeiro da VPS: confere NCM e itens, acha/cria o cliente no Bling (com dados da Receita), cria e emite a NF, baixa a DANFE, gera a etiqueta e grava EMITIDA ou ERRO | Chave do CNPJá e chave de serviço do banco da VPS escritas no fluxo (N3:147); fluxo de processo mexido depois do congelamento do Bitrix (N3:131); só 2 execuções manuais em 05/12 | Finance (hoje a NF real sai daqui) | RB-130 | `fontes/n8n/N8N-N3.md:58` |
| notificação-emitir-nf (`Vk5Sr6xyJBE8GFkL`) | Não | Recebe a lista de pedidos pendentes de NF (de planilha) e posta no chat "aguardando emissão de NF", por mês | Fonte é planilha; token do Bitrix escrito (N3:183) | Finance (fila de NF a emitir) + aviso pelo Zapp | RB-130 (pelo papel: tarefa "Faturar e emitir NF") | `fontes/n8n/N8N-N3.md:59` |
| Refresh Token Bling (`9tGeALbbS0LxNMBk`) | Sim (OK em 06/12) | A cada 3 h renova o token das 3 contas Bling e grava na tabela | Falha só vai ao log, ninguém é avisado; client secret e tokens das 3 contas em texto numa tabela (N3:90, :219) | Finance (Bling por empresa emissora) | RB-018 | `fontes/n8n/N8N-N3.md:90` |

Também tocam o passo (linha completa no passo indicado): N1-74 · Buscar Empresa Endereço Entrega Diferente (`lLzyYXFO73fcRcS4`) → P15; N1-78 · Buscar NF Bling para Cotações (Brasil Marcas) - a cada 30min (`tk0rw7hljTkbBb8B`) → P38; N2-165 · notificação-emitir-nf (`Vk5Sr6xyJBE8GFkL`) → P40.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (7 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P36 (linha 364)):

- NF \| Faturamento (1474) · 452 · «Solicitações \| NF \| Faturamento» → 1148: sem transportadora grava frete "PRÓPRIO"; escolhe a natureza da operação (dentro/fora do estado) pelo emitente (Brasil Marcas = SP; "JOAO BATISTA" = RR) [correção: CORRIGIDA: **não cria boleto**] (ROBOS-1474.md:15-35; VAL:47)
- 1474 · 452 · «Emissão \| Automática» → 1202: emite a NF de venda no Bling (endereço igual ou diferente do faturamento) [n8n **URL de teste** `<mascarado>` nos **dois** ramos; correção: CONFIRMADA: a emissão da NF de venda depende de URL de teste] (ROBOS-1474.md:37-50; VAL:16, VAL:47)
- 1474 · 452 · «NF \| Faturamento \| Emitida» → 1206: com transporte, move a Expedição \| Saídas (1506) para «Impressão \| Nota Fiscal \| Etiquetas» com NF e etiqueta e grava a NF no Acompanhamento (1230); depois de… [correção: Rótulo "PAUSA 24 HORAS" espera 4 h] (ROBOS-1474.md:52-70; VAL:47)
- NF \| Simples Remessa (1470) · 450 · «Solicitações \| NF \| Simples Remessa» → 1238: sem transportadora grava frete "PRÓPRIO" [correção: CORRIGIDA: não cria boleto] (ROBOS-1470.md:15-21; VAL:47)
- 1470 · 450 · «Emissão \| Automática» → 1242: emite a NF de simples remessa no Bling [webhook 2 prod e n8n prod `<mascarado>` (**não** é URL de teste); desligado: **Sim**: bloco «TIPO DE NOTA?» (vazio); correção: Só a NF de venda (1202) usa URL de teste; a simples remessa usa produção] (ROBOS-1470.md:23-39; RES:36)
- 1470 · 450 · «NF \| Simples Remessa \| Emitida» → 1246: move a 1506 para «Impressão \| Nota Fiscal \| Etiquetas», grava a NF na 1230; espera 24 h e manda para o Histórico 1750 (ROBOS-1470.md:41-54)
- Coletas \| Log (1222) · 202 Programar \| Coletas · «Solicitar \| Emissão \| Nota Fiscal» → 1040: pede a emissão da NF (Brasil Marcas ou Promo Brindes) [n8n **URL de teste** `<mascarado>` (2 chamadas); correção: CONFIRMADA ("1040 NF pela URL de teste")] (ROBOS-1222.md:36-51; VAL:42)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 16; fonte completa: `fontes/e13/automacao-tarefas.md` §P36 (linha 587)):

- Estoki V2 · Expedição – Saída · Aguardando NF: **Portão trava-F9**; ao receber `nf.autorizada` (#26): etiquetas e `romaneio.pronto` (#28) ao Loggi. Quem: AUTO · Bitrix: robôs 1148/1238 · Robô: **[A CONSTRUIR]** · trava: trava-F9 (`anexos/AUTOMACAO-POR-ETAPA.md:445`)
- Finance V2 · Faturamento · Solicitações de NF: Recebe `pedido.completo` (regra 28). Quem: AUTO · Bitrix: robô 1110 (→ NF) · Robô: **[A CONSTRUIR]** · trava: trava-F1 (`anexos/AUTOMACAO-POR-ETAPA.md:494`…)
- Finance V2 · Faturamento · Validação: Travas F2–F7 automáticas; falha → tarefa ao Faturamento. Quem: AUTO (trava) · Bitrix: "Validação Tiragem Valores"; 4760 (não copiar) · Robô: **[A CONSTRUIR]** · trava: trava-F2 a trava-F7 (`anexos/AUTOMACAO-POR-ETAPA.md:499`)
- Finance V2 · Faturamento · Emissão: `emitir_nf` automática quando a validação passa **e** o conflito RN-18 × plano-D16 está decidido; até lá, 1 clique do Faturamento. Quem: GENTE (fase inicial) → AUTO · Bitrix: "Emissão Automática / Manual" · Robô: **[A CONSTRUIR]** (`NovaNFeForm.tsx:219,477`) · trava: trava-F3, trava-F7 (`anexos/AUTOMACAO-POR-ETAPA.md:500`)
- Finance V2 · Faturamento · NF emitida: `nf.autorizada` (#26) → Estoki e Loggi; 20 h: alerta se ainda cancelável. Quem: AUTO · Bitrix: robôs 1148/1238 · Robô: **[A CONSTRUIR]**. Faixa P36–P37 · trava: trava-F8 (`anexos/AUTOMACAO-POR-ETAPA.md:501`)
- (função) `emitir_nf` · Finance: `Promo_Finance_V2/src/components/nfe/NovaNFeForm.tsx:219,477` (emissão desligada de propósito; NF real sai do Painel da VPS + Bling) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:75`)
- (trava) trava-F1 · fiscal: Só o Finance (Faturamento) emite; o Estoki só pede (plano-D1, regra 28) · trava: **[A CONSTRUIR]**: emissão no V2 desligada (`NovaNFeForm.tsx:219,477`); CFOP fixo `'5102'` (`NovaNFeForm.tsx:64`) — vale para F1–F10 (`anexos/AUTOMACAO-POR-ETAPA.md:233`…)
- (trava) trava-F2 · fiscal: Pedido completo e conferido antes de emitir (R-08, R-09) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:234`…)
- (trava) trava-F3 · fiscal: Natureza da operação = modo fiscal do pedido × empresa emissora × UF, da tabela `empresas` do Finance homologada com o contador; não copiar o 4760. Enquanto o conflito **RN-18 × plano-D16** estiver aberto, a emissão **não é automática** (plano-D16, plano-D18, divergência 5 do… · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:235`…)
- (trava) trava-F4 · fiscal: Emissora e certificado/token da empresa certa (hoje o Bling tem um token para 3 empresas: **[DEFEITO]** no herdeiro) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:236`…)
- (trava) trava-F5 · fiscal: Quantidade e valor = os do pedido formalizado (a tiragem +2 % é compra, não faturamento) (DD-34, proposta de leitura) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:237`…)
- (trava) trava-F6 · fiscal: Cadastro do cliente completo vindo do Singu; entrega em outro CNPJ usa o endereço desse CNPJ (R-15) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:238`…)
- (trava) trava-F7 · fiscal: Uma NF por `pedido:remessa` (idempotência) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:239`…)
- (trava) trava-F8 · fiscal: Cancelar NF só pelo Faturamento, com motivo, dentro do prazo legal; alerta às 20 h se ainda cancelável (FI-38) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:240`…)
- (trava) trava-F9 · fiscal: **Portão:** sem `nf.autorizada`, Estoki e Loggi não despacham (regras 28–29) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:241`…)
- (trava) trava-F10 · fiscal: NF de transporte com valor = ¼ do valor (DD-30) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:242`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 28** (P36): Estoki → `pedido.completo` (pronto para expedir) → **"Faturar e emitir NF — pedido {n}"** (`conclusao = por_evento` `nf.autorizada`). **Portão:** sem NF, a tarefa de despacho do Estoki e do Loggi fica bloqueada. Prazo: proposta mesmo dia… → **Financeiro – Faturamento** · Promo Finance V2 (quadro Faturamento) · Zapp: Sim, mas **emitir NF fica travado** (ato fiscal; só no Finance) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:349`…)

**Cartões do plano de replicação** (8; fonte completa: `fontes/e13/plano-rb.md` §P36 (linha 466)):

- RB-018 (onda 1 · FI · migration): Bling por empresa emissora: token e renovação por empresa; as 3 contas convivem e emitem NF de homologação (deduzido)
- RB-039 (onda 2 · GI · sem migration): NCM do produto sugerido por IA via Fator X e revisado por pessoa antes de ir para NF (deduzido)
- RB-126 (onda 5 · ES · migration): Estoki emite `pedido.completo` (pronto para expedir) e `romaneio.pronto` com peso real (deduzido)
- RB-130 (onda 5 · FI · migration): Faturamento: NF de venda pela empresa emissora certa, NCM obrigatório, `nf.autorizada`; despacho bloqueado até a NF…
- RB-131 (onda 5 · FI · migration): Reemissão e cancelamento de NF com motivo, sem apagar a NF cancelada
- RB-132 (onda 5 · FI · migration): Natureza da operação/CFOP por empresa emissora × UF × modo fiscal; NF de venda só depois da entrega no modo remessa +…
- RB-133 (onda 5 · FI · migration): NF de simples remessa: solicitação, validação de valor/peso/volumes, natureza, frete, emissão só pela empresa definida
- RB-149 (onda 5 · CH · migration): Expedição/faturamento parcial pedido pelo vendedor e aprovado pela Gestão Administrativa (deduzido)

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 4; fonte completa: `fontes/e13/falhas-fa.md` §P36 (linha 318)):

- FA-11 (alta): NF de remessa 1/4, modelo RR/SP, “emitida” sem autorização da SEFAZ.
- FA-26 (**crítica**): NF multipedido e simples remessa só no painel.
- FA-27 (alta): NF disparada por webhook sem autenticação.
- FA-51 (alta): NF da matriz com entrega em filiais.


### 3.11.38 P37 — Despacho

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P37 (linha 301); `fontes/e13/n8n-B.md` (sem seção P37)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

Também tocam o passo (linha completa no passo indicado): N2-141 · Gerador de Etiquetas PDF - Corrigido (`i4415XhbD1yFXZpb`) → P34.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P37 (linha 378)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 7; fonte completa: `fontes/e13/automacao-tarefas.md` §P37 (linha 612)):

- Champions V2.1 · Pedido · Expedido: Ao receber `pedido.despachado` (#29): aviso ao cliente pelo Zapp com rastreio. Quem: AUTO · Bitrix: robô 1500 · Robô: **[PARCIAL]** (status no Loggi, aviso pela Evolution direta) · trava: trava-K3 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:338`)
- Estoki V2 · Expedição – Saída · Box / pronto para coleta: Endereço de box. Quem: FÍSICO · Bitrix: Box 1510 · Robô: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:446`)
- Estoki V2 · Expedição – Saída · Coletado: Bipe na coleta → `pedido.despachado`. Quem: FÍSICO + AUTO · Bitrix: "Material Coletado" · Robô: **[PARCIAL]** · trava: trava-O1 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:447`)
- Finance V2 · Faturamento · NF emitida: `nf.autorizada` (#26) → Estoki e Loggi. Robô: **[A CONSTRUIR]**. Faixa P36–P37 · trava: trava-F9 (`anexos/AUTOMACAO-POR-ETAPA.md:501`)
- (trava) trava-F9 · fiscal: Portão: sem `nf.autorizada`, Estoki e Loggi não despacham · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:241`…)
- (trava) trava-K3 · mensagens: Aviso ao cliente só pelo Zapp, modelo aprovado, janela, opt-out. Ligação inferida (hoje o aviso sai pela Evolution direta) · trava: **[A CONSTRUIR]** (malha #34) (`anexos/AUTOMACAO-POR-ETAPA.md:261`…)
- (trava) trava-O1 · operação: Material não anda sem bipe (RN-33). Ligação inferida · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:271`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 29** (P37): Finance → `nf.autorizada` → **"Despachar pedido {n}"** no Estoki + **"Contratar e acompanhar transporte"** no Loggi. Prazo: data-limite de despacho (regra 14). Estado: **[A CONSTRUIR]** (malha #26) → **Expedição – Saída / Logística** · Estoki V2 (Expedição Saída) e Loggi Flow V2 (Logística) · Zapp: Sim, mas **despachar fica travado** (ato logístico; só no Estoki/Loggi) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:350`…)

**Cartões do plano de replicação** (6; fonte completa: `fontes/e13/plano-rb.md` §P37 (linha 481)):

- RB-121 (onda 4 · ES · migration): Adoção do promo-tarefas no Estoki: Expedição Entrada, Triagem e Expedição Saída; R-21, R-23, R-27, R-29; a tabela…
- RB-122 (onda 4 · LO · migration): Adoção do promo-tarefas no Loggi: quadro Logística; R-14, R-20, R-27, R-29 (deduzido)
- RB-127 (onda 5 · ES · migration): Box de saída no Estoki com foto de saída, documento assinado e documento do motorista (deduzido)
- RB-128 (onda 5 · LO · sem migration): Loggi deixa de cuidar do box (sem apagar código) e lê o box do Estoki (deduzido)
- RB-134 (onda 5 · LO · migration): Programar a coleta da saída: pede a NF, analisa prazos, escolhe o modal e só despacha com `nf.autorizada` (R-29)…
- RB-137 (onda 5 · LO · migration): Loggi emite `pedido.despachado` e `pedido.entregue` com comprovante ao Champions e ao Finance (deduzido)

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 1; fonte completa: `fontes/e13/falhas-fa.md` §P37 (linha 327)):

- FA-11 (alta): mercadoria já retida pelo modelo “fatura em RR, despacha em SP”.


### 3.11.39 P38 — Rastreio

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P38 (linha 309); `fontes/e13/n8n-B.md` §P38 (linha 171)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-10 · Acompanhar-Entrega-Rodonaves (`aYwJSYeSQ9a9ZQgi`) | ativo | Chamado pela SPA 1230: consulta o rastreio Rodonaves por protocolo ou NF; muda a etapa (Na transportadora / Em trânsito / Risco / Atrasado), grava previsão e último evento e comenta. | Usuário e senha da Rodonaves escritos no nó «🔑 Token Rodonaves»; webhook sem autenticação. | Loggi (+ status no Champions, aviso pelo Zapp) | RB-135 (cita N1-10); RB-136 (faixas Risco/Atrasado) | `fontes/n8n/N8N-N1.md:35` |
| N1-20 · 🚨 Alertas - Entregas Paradas → Bitrix24 (`styVofru022z2trw`) | ativo | Seg–sex lê a visão de entregas paradas no Supabase da VPS e manda a lista pelo bot de logística do Bitrix. | O nome diz "8h e 13h", mas só existe o horário das 8h; chave do Supabase da VPS escrita nos cabeçalhos. | Loggi (alerta) entregue pelo Zapp (DD-42) | RB-136 (cita N1-20) | `fontes/n8n/N8N-N1.md:45` |
| N1-40 · Atualiza Tracking Painel (`jyavCTGYmtdfmKmf`) | ativo | Rastreia Rodonaves, Braspress, SSW, Total Express e Sol Cargas pela cotação de frete; calcula status, previsão e risco de atraso e grava no Supabase da VPS (239 execuções em 2 h). | Chave "service_role" (acesso total ao banco) escrita no nó «Parse»; senha da Rodonaves e tokens Total Express/Braspress/Sol Cargas nos nós; transportadora decidida por texto livre; Jamef, FedEx/TNT e Melhor Envio sem rastreio; webhook sem autenticação. | Loggi (status ao Champions por `entrega.status`) | RB-135 (cita N1-40) | `fontes/n8n/N8N-N1.md:65` |
| N1-78 · Buscar NF Bling para Cotações (Brasil Marcas) - a cada 30min (`tk0rw7hljTkbBb8B`) | inativo | Para cotações de frete sem NF, acha no Bling a NF mais recente do mesmo CNPJ destinatário, grava na cotação e dispara o rastreio (N1-40). | Nenhum defeito apontado (token do Bling lido do banco); desligado; editado em 24/11 (C5). | Finance (NF) avisa o Loggi (`nf.autorizada`) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-130 `nf.autorizada`; RB-134) | `fontes/n8n/N8N-N1.md:103` |
| Lalamove LOG - Atualização Status Entregas (`TmhRE2bMU3iEeVlD`) | Sim | Recebe os eventos da Lalamove e, pelos 7 estados da corrida, muda a etapa do card, grava os dados do motorista e o comprovante de entrega (também P27/P39 urbano) | Chave e segredo da Lalamove em 6 códigos de assinatura; token do Bitrix em ~14 nós (N3:144); nenhuma execução desde 04/12 | Lalamove V2 (já recebe o evento) | RB-090 (o cartão cita `Lalamove LOG - Atualização Status`, N2-154 = este fluxo) | `fontes/n8n/N8N-N3.md:38` |
| Lalamove Webhook - Produção (`WAFuB3584PswYNvs`) | Arquivado | Só o nó de entrada, sem ação (substituído pelo de cima) | Vazio (N3:39; N5:63) | Lalamove V2 — desligar | RB-090 (pelo papel) | `fontes/n8n/N8N-N3.md:39`; `fontes/n8n/N8N-N5.md:63` |
| ⚠️ Risco de Atraso → Bitrix24 (`PnyehmCqCdEyRuWS`) | Sim (3 execuções OK em 06/12) | Chamado pelo Painel de Logística da VPS: busca empresa, vendedor e itens da entrega e avisa o vendedor e gestores pelo bot do Bitrix | Chave de serviço do banco da VPS em texto (N4:54); webhook sem senha (N4:183); fluxo mexido depois do congelamento do Bitrix (N3:131) | Loggi (rastreio) + aviso pelo Zapp | RB-136 | `fontes/n8n/N8N-N3.md:246`; `fontes/n8n/N8N-N4.md:54` |
| Tracking Painel - 30 Minutos (`5N2O9ixURBtkViHB`) | Sim (OK em 06/12) | A cada 30 min (8h–23h) pega até 50 cotações com rastreio ainda não entregues e dispara a consulta à transportadora, uma a uma | Chave de serviço do banco da VPS escrita no nó Config (N3:165; N4:87) | Loggi (rastreio) | RB-135 | `fontes/n8n/N8N-N3.md:279`; `fontes/n8n/N8N-N4.md:87` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (3 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P38 (linha 382)):

- Acompanhamentos \| Log (1230) · 194 · «Material \| Recebido/Coletado \| Transportadora» → 1488: só Rodonaves — laço: consulta o rastreio e espera 2 h [n8n prod `<mascarado>`] (ROBOS-1230.md:15-23; VAL:43)
- 1230 · 194 · «Material Trânsito \| Transportadora» → 1490: igual ao 1488 [n8n prod `<mascarado>`] (ROBOS-1230.md:25-33)
- 1230 · 194 · «Em Trânsito \| Normal» → 1492: igual, com a NF [n8n prod `<mascarado>`] (ROBOS-1230.md:35-43)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 3; fonte completa: `fontes/e13/automacao-tarefas.md` §P38 (linha 628)):

- Loggi Flow V2 · Logística · Em trânsito (normal / risco / atrasado): Rastreio a cada 2 h; risco → aviso ao cliente e ao closer pelo Zapp; atrasado → tarefa à logística. Quem: AUTO · Bitrix: robôs 1488/1490/1492, 1500 · Robô: **[PARCIAL]** (rastreio Rodonaves existe; aviso pela Evolution direta) · trava: trava-K3 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:460`)
- (ligação) Lalamove V2 · Corridas: Corrida interna até "Entregue" (`COMPLETED` + foto); parado ou fora de rota → alerta **[A CONSTRUIR]** — linha completa em P27 (`anexos/AUTOMACAO-POR-ETAPA.md:464`)
- (trava) trava-K3 · mensagens: Aviso ao cliente só pelo Zapp. Ligação inferida · trava: **[A CONSTRUIR]** (malha #34) (`anexos/AUTOMACAO-POR-ETAPA.md:261`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- Tarefa de quadro sem número de regra: **"Rastreio"** (e a tarefa "atrasado → tarefa à logística" do robô `anexos/AUTOMACAO-POR-ETAPA.md:460`) → **Logística** · Loggi Flow V2 (quadro Logística) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:311`…)

**Cartões do plano de replicação** (3; fonte completa: `fontes/e13/plano-rb.md` §P38 (linha 494)):

- RB-129 (onda 5 · ES · sem migration): O rastreio sai do Estoki: a tela lê o rastreio do Loggi (funções continuam no repositório) (deduzido)
- RB-135 (onda 5 · LO · sem migration): Rastreio em todas as transportadoras usadas, a cada 30 min, sem chave de banco no código
- RB-136 (onda 5 · LO · migration): Faixas Normal/Risco/Atrasado pela data prevista, último trecho, saídas futura/diária/atrasada e aviso ao vendedor pelo…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 6; fonte completa: `fontes/e13/falhas-fa.md` §P38 (linha 333)):

- FA-08 (alta): raspagem e contorno de bloqueio nas transportadoras.
- FA-16 (alta): cargas em trânsito sem carga no corte.
- FA-22 (média): Lalamove avisa o cliente por WhatsApp direto.
- FA-26 (**crítica**): “risco de atraso” só no painel.
- FA-30 (alta): entrega no Loggi sem pedido nem itens.
- FA-42 (alta): gateway DNE da Rodonaves fora em 28 health checks.


### 3.11.40 P39 — Entrega / comprovante

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P39 (linha 320); `fontes/e13/n8n-B.md` §P39 (linha 180)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-123 · ✅ Entrega Confirmada → Bitrix24 (`uv2Sd90sJdhZAMed`) | ativo | Gatilho do banco quando a entrega é confirmada: avisa gestores e vendedor (pedido, transportadora, NF, no prazo/antes/atraso, quem recebeu, itens e presentes). Roda de verdade (06/12). | Atraso contado em dias corridos (a régua é em dias úteis); gestores e vendedores fixos no código; chave do Supabase da Atomica no nó. | Loggi (`pedido.entregue`) → Champions → Zapp | RB-137 (cita N2-123) | `fontes/n8n/N8N-N2.md:62` |
| N2-127 · Enviar Dados de Entrega - Pos Vendas (`EO6uwgeONdOJZ5zf`) | ativo | Manda ao grupo de pós-venda do Bitrix cliente, negócio, produtos entregues e fotos do comprovante de entrega (SPA 1230). | Se o card não tem foto, nada é enviado. | Loggi → Champions (pós-venda) → Zapp | RB-137 (cita N2-127); RB-140 | `fontes/n8n/N8N-N2.md:66` |
| N2-166 · notificação-entregas-semanais (`JGqBzpWVUTlBP3Eb`) | inativo | Filtrava as entregas da semana (segunda a sábado) e mandava a lista no chat do Bitrix. | Pede para conferir a planilha de controle de vendas (planilha como fonte); aviso pelo Bitrix. | Loggi + Zapp (DD-42) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-144) | `fontes/n8n/N8N-N2.md:105` |
| notificação-entregas-semanais (`JGqBzpWVUTlBP3Eb`) | Não | Recebe as entregas previstas da semana e posta no chat do Bitrix, por data e dia da semana (também P38) | Token do Bitrix escrito (N3:184) | Loggi (agenda de entregas) + Zapp | sem cartão — NÃO VERIFICADO (mais próximo: RB-136) | `fontes/n8n/N8N-N3.md:60` |

Também tocam o passo (linha completa no passo indicado): N1-10 · Acompanhar-Entrega-Rodonaves (`aYwJSYeSQ9a9ZQgi`) → P38; N1-20 · 🚨 Alertas - Entregas Paradas → Bitrix24 (`styVofru022z2trw`) → P38; N1-40 · Atualiza Tracking Painel (`jyavCTGYmtdfmKmf`) → P38; N2-154 · Lalamove LOG - Atualização Status Entregas (`TmhRE2bMU3iEeVlD`) → P27.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (5 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P39 (linha 392)):

- Acompanhamentos \| Log (1230) · 194 · «Material \| Entregue» → 4436: manda o comprovante de entrega (cliente, negócio, grupo) [n8n **URL de teste** `<mascarado>`; correção: CONFIRMADA (URL de teste)] (ROBOS-1230.md:45-48; VAL:43, VAL:51)
- 1230 · 194 · «Entrega \| Finalizada» → 1500: cria Entregas \| Log (1234) funil 212 «Chegou \| Filial Destino» [**3146 apagado**] (ROBOS-1230.md:50-56; VAL:43)
- Entregas \| Log (1234) · 212 Seleção \| Entrega · «Entrega \| Transportadora» → 1030: só muda o cartão para o funil 214 [correção: CORRIGIDA: **muda de funil, não copia**] (ROBOS-1234.md:15-18; VAL:44)
- 1234 · 216 Motorista Terceirizado · «Validar \| Motorista» → Robô simples: copia o cartão para o funil 218 «Validação \| Motorista» (ROBOS-1234.md:34-38; VAL:44)
- 1234 · 218 Validação \| Motorista · «Motorista \| Aprovado» → Robô simples: copia o cartão de volta para o 216 «Criar \| Autorização \| Retira» (ROBOS-1234.md:47-51)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 3; fonte completa: `fontes/e13/automacao-tarefas.md` §P39 (linha 640)):

- Champions V2.1 · Pedido · Entregue: Ao receber `pedido.entregue` (#30): tarefa pós-venda e NPS (regra 30). Quem: AUTO · Bitrix: Entregas 1234 · Robô: **[PARCIAL]** (só dentro de Loggi/Lalamove/Estoki). Anexo marca P39 e P42 (`anexos/AUTOMACAO-POR-ETAPA.md:339`)
- Loggi Flow V2 · Logística · Entregue: Comprovante → `pedido.entregue` (#30). Quem: AUTO · Bitrix: Entregas 1234 · Robô: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:461`)
- (ligação) Lalamove V2 · Corridas · Entregue: AUTO, `COMPLETED` + foto — linha completa em P27 (`anexos/AUTOMACAO-POR-ETAPA.md:464`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- **Regra 30** (P39→P42): Loggi ou Lalamove → `pedido.entregue` → **"Pós-venda: confirmar entrega e pedir NPS"** no Champions + **"Enviar NF de venda e boleto"** no quadro Faturamento do Finance. Prazo: proposta 1 dia útil. Estado: **[PARCIAL]**: "entregue"… → **Closer / Faturamento e Contas a Receber** · Champions (Comercial) e Finance (Faturamento) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:351`)

**Cartões do plano de replicação** (4; fonte completa: `fontes/e13/plano-rb.md` §P39 (linha 504)):

- RB-136 (onda 5 · LO · migration): Faixas Normal/Risco/Atrasado pela data prevista, último trecho, saídas futura/diária/atrasada e aviso ao vendedor pelo…
- RB-137 (onda 5 · LO · migration): Loggi emite `pedido.despachado` e `pedido.entregue` com comprovante ao Champions e ao Finance (deduzido)
- RB-138 (onda 5 · LA · migration): Lalamove emite a entrega e o status final da corrida ao Loggi (que repassa `pedido.entregue`) (deduzido)
- RB-139 (onda 5 · LO · migration): Reentrega RN-14: quem paga e o custo; ocorrência 'retida na SEFAZ' (deduzido)

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P39 (linha 344)):

- FA-30 (alta): entrega sem data prometida.
- FA-51 (alta): multidestino sem sistema (1.311 volumes em planilha).


### 3.11.41 P40 — NF de venda, boleto e cobrança

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P40 (linha 334); `fontes/e13/n8n-B.md` §P40 (linha 186)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N2-92 · Conciliação Bancária (`GnoTk77W9XAU6qW0`) | ativo | Recebe o extrato (Sicoob ou Asaas) de uma tela e casa cada linha com a parcela (EXATO, APROXIMADO, SEM_MATCH), com juros 2% + 0,1%/dia; não grava nada. | Tolerância de R$ 1,00 diverge da do Finance (R$ 0,50) — decisão do dono pendente; webhook sem autenticação (CORS "*"). | Finance | RB-143 (cita N2-92) | `fontes/n8n/N8N-N2.md:31` |
| N2-143 · Google Drive para Boletos Bitrix24 v2 (`MfaX5Lfgl22cKY7M`) | inativo | Baixava boletos de pastas do Google Drive, subia no Drive do Bitrix e anexava num card de boletos (SPA 1238). | Anexa sempre no mesmo card fixo do código. | Finance (DD-68) | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-143) | `fontes/n8n/N8N-N2.md:82` |
| N2-165 · notificação-emitir-nf (`Vk5Sr6xyJBE8GFkL`) | inativo | Recebia a lista de pedidos e avisava no chat do Bitrix "Emissão de NF pendente há 3 dias ou mais". | Dependia de planilha/robô externo; aviso pelo Bitrix (contra DD-42). | Finance gera, Zapp entrega | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-132 "urgente após 3 dias"; RB-144) | `fontes/n8n/N8N-N2.md:104` |
| N2-170 · notificação-parcelas-vencidas (`eG37xUlEzKsmemnN`) | inativo | Deveria avisar no chat as parcelas vencidas há mais de 1 dia. | Os nós não estão ligados entre si: o fluxo não faz nada. | Finance (régua de cobrança, DD-42) + Zapp | sem cartão que cite o fluxo — NÃO VERIFICADO (função próxima: RB-142) | `fontes/n8n/N8N-N2.md:109` |
| notificação-parcelas-vencidas (`eG37xUlEzKsmemnN`) | Não | Recebe de planilha/Apps Script as parcelas vencidas há mais de 1 dia e posta no chat do Financeiro, por data | Fonte é planilha; token do Bitrix escrito (N3:188) | Finance (cobrança) + aviso pelo Zapp | RB-142 (pelo papel: régua de cobrança) | `fontes/n8n/N8N-N3.md:64` |
| notificação-recebimentos-semanais (`0j32OPBExhsDnA5d`) | Não | Ordena e soma os recebimentos da semana e posta no chat | Token do Bitrix escrito (N3:190) | Finance (painel de contas a receber) | RB-144 (pelo papel: contas a receber da semana) | `fontes/n8n/N8N-N3.md:66` |
| Reconciliação Vendas 2025-2026 (Planilha x Banco) (`BnKuA1neyYErZoPv`) | Arquivado | Diário 06h (desligado): comparava pedidos e valores da planilha de vendas com o banco da VPS e gravava as diferenças | Nenhum defeito descrito; some com a planilha (N3:88; N5:75) | Finance/Champions | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N3.md:88`; `fontes/n8n/N8N-N5.md:75` |
| SUB - Resumo Financeiro Consolidado (`bi7cqdOxLfoWBdrg`) | Arquivado | Ferramenta da IA financeira: lia contas a receber das planilhas e calculava total, ranking de devedores, faixas de atraso 1–30/31–60/61–90/>90 e a parcela mais antiga | Nenhum defeito descrito; lê planilha (N4:39; N5:81) | Finance (inadimplência) | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N4.md:39`; `fontes/n8n/N8N-N5.md:81` |
| Sync Parcelas ReceberBD → Supabase (`ioW7QADOTqJ0yTF7`) | Não | A cada 2 h lia a planilha de contas a receber e mandava em lotes à função do banco da VPS que insere, atualiza e baixa parcelas (também P19) | Parcela com "pago em" vira PAGO mesmo com outro status escrito (N4:79) | Finance (títulos a receber) | RB-141 (pelo papel) | `fontes/n8n/N8N-N3.md:271`; `fontes/n8n/N8N-N4.md:79` |
| teste drive (`PyRGxpgAOwVRXAwN`) | Não | Protótipo: do card de faturamento criava um card de boleto com valor e produtos e anexava a DANFE | Token do Bitrix em 8 nós (N4:168) | Finance (boleto/cobrança) — desligar | RB-143 (pelo papel) | `fontes/n8n/N8N-N3.md:275`; `fontes/n8n/N8N-N4.md:83` |
| webhook - asaas (`rlO4kTg2kGcHDAud`) | Sim | Endereço configurado no Asaas: responde sempre "APPROVED" e não faz mais nada | Os avisos de cobrança/pagamento do Asaas são descartados e qualquer chamada é "aprovada" (N3:18, :287; N4:18); se o endereço está cadastrado no Asaas como validação: NÃO VERIFICADO (N4:137) | Finance (receptor do Asaas com assinatura e baixa do título) | RB-143; RB-211 | `fontes/n8n/N8N-N3.md:287`; `fontes/n8n/N8N-N4.md:95` |
| [Financeiro] Importar Planilhas → vendas_unificadas + parcelas (`6tELLoj7nJ8NqKjH`) | Arquivado | Disparo único: carregava as planilhas de controle de venda (2025 e 2026) e as parcelas no banco da VPS (também P19) | Carga inicial; o Finance não lê essa tabela (N5:59) | Finance | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N5.md:59` |

Também tocam o passo (linha completa no passo indicado): N1-3 · [1] Financeiro - recebe ordem (`VbWHMhZzVud5LfjH`) → P23; N1-49 · Baixa Pagamento - Comprovante (`zMQv0mrlu7PfNazl`) → P23.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (1 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P40 (linha 404)):

- Boleto Bancário (1238) · 236 Emissão Boleto · «Emissão \| Automática» → 1196: emite o boleto (empresa, valor, razão social, banco, nº de parcelas, prazo, 1º vencimento) [webhook 2 prod `<mascarado>`; correção: CONFIRMADA ("1196 chama o n8n"); nenhum robô de NF cria o boleto] (ROBOS-1238.md:15-18; VAL:47)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 8; fonte completa: `fontes/e13/automacao-tarefas.md` §P40 (linha 652)):

- Finance V2 · Contas a Pagar · Arquivado: Conciliação com o extrato. Robô: **[PARCIAL]** (`regras_conciliacao`; executor NÃO VERIFICADO). Anexo marca P23 e P40 (`anexos/AUTOMACAO-POR-ETAPA.md:479`)
- Finance V2 · Contas a Receber · Aguardando → vence na semana → vence hoje → vencido 1/3/7…: Movimento pela data; aviso ao cliente e ao vendedor da carteira 1 dia antes, no dia e em atraso (regra 31). Quem: AUTO · Bitrix: funil [1452] · Robô: **[PARCIAL]**: colunas por vencimento sem arrastar (`src/components/contas-receber/ContasReceberKanban.tsx`); régua agendada sem… · trava: trava-K3 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:490`)
- Finance V2 · Contas a Receber · Inadimplente: Tarefa de cobrança humana; bloqueia novo crédito. Quem: GENTE · Bitrix: "Inadimplente" · Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:491`)
- Finance V2 · Contas a Receber · Pago: `titulo.pago` (#31): baixa, conciliação. Robô: **[A CONSTRUIR]**. Anexo marca P19 e P40 (`anexos/AUTOMACAO-POR-ETAPA.md:492`)
- Finance V2 · Faturamento · Enviar ao cliente: Depois de `pedido.entregue`: NF de venda e boleto pelo Zapp/e-mail (regra 30). Quem: AUTO · Bitrix: "Enviar Cliente" · Robô: **[A CONSTRUIR]** · trava: trava-K3 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:502`)
- Finance V2 · Faturamento · (agenda): Semanal: entregues sem faturamento (#45). Quem: AUTO · Robô: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:503`)
- (função) `gerar_cobranca` · Finance: Régua agendada `Promo_Finance_V2/supabase/migrations/20260822115000_agendar_regua_cobranca.sql` · trava: **[PARCIAL]** (`anexos/AUTOMACAO-POR-ETAPA.md:74`)
- (trava) trava-K3 · mensagens: Cobrança e NF ao cliente só pelo Zapp, modelo aprovado, janela, opt-out. Ligação inferida (hoje a régua manda WhatsApp fora do Zapp) · trava: **[A CONSTRUIR]** (malha #34) (`anexos/AUTOMACAO-POR-ETAPA.md:261`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 4):

- **Regra 30** (parte Finance): **"Enviar NF de venda e boleto"** — o anexo de tarefas marca a regra P39→P42; o robô do Faturamento que a executa é marcado P40 (`anexos/AUTOMACAO-POR-ETAPA.md:502`). **[PARCIAL]** (malha #30) → **Faturamento e Contas a Receber** · Promo Finance V2 (quadro Faturamento) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:351`…)
- **Regra 31** (P40): Finance → `aviso.financeiro.boleto` (boleto do cliente 1 dia antes, no dia e em atraso) → **"Cobrar boleto {n} — {cliente}"**; fecha com `titulo.pago`. Prazo: 1 dia antes, no dia e a cada dia de atraso (DD-42). Estado: **[PARCIAL]**: a… → **Financeiro – Contas a Receber + vendedor da carteira (Singu)** · Promo Finance V2 (quadro Contas a Receber) · Zapp: Sim (cópia); **aviso ao cliente e ao vendedor da carteira pelo Zapp** (`anexos/TAREFAS-KANBAN-CALENDARIO.md:352`…)
- Tarefa de quadro sem número de regra: **"Baixa e conciliação (P40)"** → **Financeiro – Contas a Receber** · Finance (Contas a Receber) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:303`)
- Tarefa de quadro sem número de regra: **"Entregues sem faturamento (relatório semanal, DD-42)"** (o mesmo do robô de agenda `anexos/AUTOMACAO-POR-ETAPA.md:503`) → **Financeiro – Faturamento** · Finance (Faturamento) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:304`)

**Cartões do plano de replicação** (7; fonte completa: `fontes/e13/plano-rb.md` §P40 (linha 515)):

- RB-018 (onda 1 · FI · migration): Bling por empresa emissora: token e renovação por empresa; as 3 contas convivem e emitem NF de homologação (deduzido)
- RB-130 (onda 5 · FI · migration): Faturamento: NF de venda pela empresa emissora certa, NCM obrigatório, `nf.autorizada`; despacho bloqueado até a NF…
- RB-132 (onda 5 · FI · migration): Natureza da operação/CFOP por empresa emissora × UF × modo fiscal; NF de venda só depois da entrega no modo remessa +…
- RB-141 (onda 5 · FI · migration): Contas a receber nascem do pedido: títulos por item, entregue/faturado parcial e total, `titulo.emitido`/`titulo.pago`…
- RB-142 (onda 5 · FI · migration): Régua de cobrança DD-42 (1 dia antes, no dia, atraso 1/3/7/30/60) com aviso ao cliente e ao vendedor, entregue pelo…
- RB-143 (onda 5 · FI · migration): Boleto: validação, emissão automática × manual, envio pelo Zapp, faixas de vencimento, registro Sicoob, PIX, baixa com…
- RB-144 (onda 5 · FI · migration): Avisos `aviso.financeiro.*`: contas a pagar e a receber da semana (segunda 07h), boleto, 'entregue sem faturamento'…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 7; fonte completa: `fontes/e13/falhas-fa.md` §P40 (linha 351)):

- FA-06 (alta): Finance sem revogação de papel nem MFA.
- FA-11 (alta): NF de venda marcada “emitida” quando o Bling recusou.
- FA-12 (alta): venda entregue e não faturada por ~7 meses; conciliação por texto.
- FA-26 (**crítica**): ~3.281 vendas e ~1.278 NFs no painel.
- FA-27 (alta): baixa e NF por webhook sem autenticação.
- FA-29 (alta): prazo de 45 dias para 3 clientes grandes só no legado.
- FA-47 (alta): assunto financeiro vai ao Financeiro mantendo o número do vendedor (decisão fora do manual).


### 3.11.42 P41 — Pagar e conferir frete

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P41 (linha 347); `fontes/e13/n8n-B.md` (sem seção P41)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

Também tocam o passo (linha completa no passo indicado): N2-92 · Conciliação Bancária (`GnoTk77W9XAU6qW0`) → P40.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P41 (linha 412)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 3; fonte completa: `fontes/e13/automacao-tarefas.md` §P41 (linha 672)):

- Loggi Flow V2 · Logística · Frete a pagar: CT-e × cotação: igual → `pagamento.solicitado` de frete ao Finance; diferente → tarefa à logística. Quem: AUTO / GENTE (divergência) · Bitrix: Pagamentos Log 1226 · Robô: **[A CONSTRUIR]** · trava: trava-D1 a trava-D14 (`anexos/AUTOMACAO-POR-ETAPA.md:462`)
- (ligação) Finance V2 · Contas a Pagar (todas as colunas): "Também entram neste quadro, com as mesmas travas: frete (P41)…" — o pagamento do frete segue o fluxo listado em P23 · trava: trava-T1 a trava-T9 (`anexos/AUTOMACAO-POR-ETAPA.md:482`)
- (trava) trava-D1 a trava-D14 · dinheiro: Valem para **qualquer saída**, inclusive frete (estados como em P23: trava-D1 **[DEFEITO]**; trava-D2, trava-D5, trava-D6, trava-D9 **[PARCIAL]**; trava-D3, trava-D4, trava-D7, trava-D8 **[A CONSTRUIR]**; trava-D10 a trava-D14 NÃO VERIFICADO) · trava: ver estados (`anexos/AUTOMACAO-POR-ETAPA.md:210`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 2):

- Tarefa de quadro sem número de regra: **"Pagar frete (P41)"** → **Financeiro – Contas a Pagar (alçada como na regra 1: NÃO VERIFICADO para frete)** · Promo Finance V2 (quadro Contas a Pagar) · Zapp: Sim, aprovação de pagamento travada (`anexos/TAREFAS-KANBAN-CALENDARIO.md:302`…)
- Tarefa do robô (sem número de regra): divergência CT-e × cotação → **tarefa à logística** → **Logística** · Loggi · Zapp: NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:462`)

**Cartões do plano de replicação** (3; fonte completa: `fontes/e13/plano-rb.md` §P41 (linha 529)):

- RB-093 (onda 4 · LO · migration): Pedido de pagamento da Logística (frete, corrida, bônus, reembolso) ao Finance como `pagamento.solicitado` (deduzido)
- RB-145 (onda 5 · FI · migration): Auditoria de saídas por tipo (11 funis: folha, fretes, gravações, fornecedores, impostos…)
- RB-146 (onda 5 · FI · migration): Centro de custo por negócio e por item; 9 categorias do Bitrix e listas TIPO CONTA e ORIGEM CONTA

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 3; fonte completa: `fontes/e13/falhas-fa.md` §P41 (linha 363)):

- FA-09 (**crítica**): pagamento de frete sem as travas de 06/12.
- FA-12 (alta): sem “CT-e em desacordo”; carteira pré-paga Lalamove fora de sistema; rateio sem decisão.
- FA-29 (alta): Rodonaves quinzenal só no legado.


### 3.11.43 P42 — Pós-venda

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P42 (linha 355); `fontes/e13/n8n-B.md` (sem seção P42)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

Também tocam o passo (linha completa no passo indicado): N2-123 · ✅ Entrega Confirmada → Bitrix24 (`uv2Sd90sJdhZAMed`) → P39; N2-127 · Enviar Dados de Entrega - Pos Vendas (`EO6uwgeONdOJZ5zf`) → P39.

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P42 (linha 416)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 3; fonte completa: `fontes/e13/automacao-tarefas.md` §P42 (linha 685)):

- Champions V2.1 · Pedido · Entregue: `pedido.entregue` (#30): tarefa pós-venda e NPS (regra 30). Robô: **[PARCIAL]**. Anexo marca P39 e P42 (`anexos/AUTOMACAO-POR-ETAPA.md:339`)
- Champions V2.1 · Pedido · Pós-venda: NPS automático pelo Zapp; nota baixa → tarefa ao closer e ao coordenador. Quem: GENTE (conversa) · Bitrix: funil [0] Pós Venda · Robô: **[PARCIAL]** · trava: trava-K3 (inferida) (`anexos/AUTOMACAO-POR-ETAPA.md:340`)
- (trava) trava-K3 · mensagens: NPS ao cliente só pelo Zapp, modelo aprovado. Ligação inferida · trava: **[A CONSTRUIR]** (malha #34) (`anexos/AUTOMACAO-POR-ETAPA.md:261`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 2):

- **Regra 30** (P39→P42): **"Pós-venda: confirmar entrega e pedir NPS"**. Prazo: proposta 1 dia útil. Estado: **[PARCIAL]** (malha #30) → **Closer** · Champions (Comercial) · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:351`…)
- Tarefa do robô (sem número de regra): nota baixa de NPS → tarefa ao closer e ao coordenador → **Closer + coordenador comercial** · Champions · Zapp: NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:340`)

**Cartões do plano de replicação** (1; fonte completa: `fontes/e13/plano-rb.md` §P42 (linha 539)):

- RB-140 (onda 5 · CH · migration): Pós-venda e NPS abertos por `pedido.entregue` (R-30); estados 'Negócio fechado' (recompra) e 'Cliente declinou'…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 4; fonte completa: `fontes/e13/falhas-fa.md` §P42 (linha 371)):

- FA-20 (alta): pós-venda não vira interação no Singu.
- FA-31 (média): passado do cliente (Whaticket, Polichat, `wpp2`/`evo`) fora do ecossistema.
- FA-45 (crítica — **RESOLVIDO em 06/12/2026 22:09 UTC**: Zapp #3714 mesclada e aplicada, limpeza desligada; vigiar as Zapp #3709/#3713 — registro histórico): histórico do cliente seria apagado pela limpeza de 730 dias.
- FA-53 (**crítica** (agora)): canal de pós-venda num fio só.


### 3.11.44 P43 — Ocorrências / trocas

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P43); `fontes/e13/n8n-B.md` (sem seção P43)):

Nenhum fluxo n8n lido executa este passo (N8N-N1..N5).

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (2 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P43 (linha 420)):

- Recebimento \| Estoque (2178) · 1570 ♻ Conserto \| Interno · «❌ Peças \| Sem Conserto» → Robô simples: copia o cartão para o funil 1566 «Solicitações \| Troca» [correção: CONFIRMADA ("cópia 1570 → 1566")] (ROBOS-2178.md:123-133; VAL:48)
- 2178 · 1572 ❌ Devolução \| Itens · «Solicitações \| Devolução» → 4312: lê o valor unitário na Ordem de Compra e cria **Créditos \| Fornecedores (1752)** «Crédito Disponível» (responsável Larissa Silva; observadora Danila Silva) [**4310 apagado**; correção: CONFIRMADA (ampliada)] (ROBOS-2178.md:136-149; VAL:48)

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 11; fonte completa: `fontes/e13/automacao-tarefas.md` §P43 (linha 698)):

- Champions V2.1 · Pedido · Cancelamento solicitado: Só o coordenador comercial decide (trava-C1); motivo; sinal vira nota de crédito; `pedido.cancelado` (#33). Quem: GENTE · Bitrix: Pedidos Cancelados 1738 · Robô: **[A CONSTRUIR]** · trava: trava-C1 a trava-C4 (`anexos/AUTOMACAO-POR-ETAPA.md:341`)
- Supply V2 · Compras · Pendências / OCF: Divergência (#21) → "Comunicar OCF ao fornecedor" 4 h (regra 22); OCF aberta segura o saldo. Robô: **[PARCIAL]**. Anexo marca P28 e P43 · trava: trava-D8 (`anexos/AUTOMACAO-POR-ETAPA.md:392`)
- Supply V2 · Compras · Cancelamento solicitado: C1–C3; nunca excluir. Quem: GENTE · Bitrix: 1738 · Robô: **[DEFEITO]** (`exclusaoPedido.ts:9`) · trava: trava-C1 a trava-C3 (`anexos/AUTOMACAO-POR-ETAPA.md:393`)
- Estoki V2 · Triagem · Reprovadas: Troca (OCF + Supply) ou conserto interno (quadro Conserto, herda 1744). Robô: **[A CONSTRUIR]**. Anexo marca P29 e P43 · trava: trava-D8 (`anexos/AUTOMACAO-POR-ETAPA.md:436`)
- (trava) trava-C1 · cancelamento: Depois de `compra.criada` o cliente não cancela; exceção só pelo **coordenador comercial**. **Robô nunca cancela pedido sozinho** (RN-11, RPF A11) · trava: **[A CONSTRUIR]**: sem guarda de cancelamento no Champions (busca sem resultado) (`anexos/AUTOMACAO-POR-ETAPA.md:248`…)
- (trava) trava-C2 · cancelamento: Motivo obrigatório; **nada é excluído**; histórico permanente (RN-11, RN-36) · trava: **[DEFEITO]**: o Supply deixa excluir pedido cancelado (`Promo_Supply_V2/src/features/pedidos/exclusaoPedido.ts:9`) (`anexos/AUTOMACAO-POR-ETAPA.md:249`…)
- (trava) trava-C3 · cancelamento: Sinal pago vira **nota de crédito**, não estorno automático (RPF A11) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:250`…)
- (trava) trava-C4 · cancelamento: Cancelar emite `pedido.cancelado` (#33) a todos; cada sistema mostra o custo do que já foi feito (compra paga, gravação feita) (malha #33) · trava: estado NÃO VERIFICADO (fora da §2.4) (`anexos/AUTOMACAO-POR-ETAPA.md:251`)
- (trava) trava-C5 · cancelamento: Corrida/coleta: cancelar só com motivo, taxa avisada · trava: **[PARCIAL]**: o motivo é obrigatório só na tela (`Lalamove_V2/src/components/orders/OrderDetailModal.tsx:433`); a função aceita cancelar sem motivo e grava `USER_REQUESTED` (`lalamove-api/index.ts:1018`); aviso da taxa de cancelamento **[A CONSTRUIR]** (teste da tela: `Lalamove_V2/src/lib/__tests__/lalamoveReasons.test.ts`) (`anexos/AUTOMACAO-POR-ETAPA.md:252`…)
- (trava) trava-C6 · cancelamento: Pagamento enviado não se cancela: vira estorno = novo pagamento com a coordenadora financeira · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:253`)
- (trava) trava-D8 · dinheiro: OCF aberta retém o saldo (RPF A4, RN-34) · trava: **[A CONSTRUIR]** (`anexos/AUTOMACAO-POR-ETAPA.md:221`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 2):

- Fila 32–41: `ocorrencia.aberta` → tarefa a **Compras e Estoque** (P43) → **Compras; Estoque** · Supply e Estoki (inferido pelos times) · Zapp: NÃO VERIFICADO (`anexos/TAREFAS-KANBAN-CALENDARIO.md:360`)
- **Regra 22** (P28) também alimenta a OCF de P43: "Comunicar OCF ao fornecedor" — linha completa em P28. **[PARCIAL]** → **Comprador da OC** · Supply · Zapp: Sim (cópia) (`anexos/TAREFAS-KANBAN-CALENDARIO.md:343`)

**Cartões do plano de replicação** (4; fonte completa: `fontes/e13/plano-rb.md` §P43 (linha 547)):

- RB-102 (onda 4 · ES · migration): OCF numerada aberta na reprovação/divergência, prazo 24/48 h, `ocorrencia.aberta` ao Supply e ao Finance (retém saldo)…
- RB-104 (onda 4 · ES · migration): Trocas e devoluções (XBZ termina em crédito, geral em nota de devolução); reprovado na triagem abre a troca sozinho
- RB-123 (onda 4 · FI · migration): Finance retém a parcela de saldo com `ocorrencia.aberta` e a libera com `triagem.ok` (R-24) (deduzido)
- RB-139 (onda 5 · LO · migration): Reentrega RN-14: quem paga e o custo; ocorrência 'retida na SEFAZ' (deduzido)

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 2; fonte completa: `fontes/e13/falhas-fa.md` §P43 (linha 380)):

- FA-29 (alta): extravio Rodonaves (códigos 80–85) e peça com defeito só na prática.
- FA-30 (alta): Estoki sem ocorrência com o fornecedor.


### 3.11.45 P44 — Comissão

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` (sem seção P44); `fontes/e13/n8n-B.md` §P44 (linha 199)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| Parabenizar Vendedor Cliente Ativado ou Recuperado (`fmqK2n1znqhNNSSp`) | Não | De hora em hora busca empresas novas ou reativadas no dia e manda parabéns ao vendedor pelo bot do Bitrix (1 por empresa por dia) | Lista fixa de 9 vendedores no código (N3:133); chave de serviço do banco da VPS em 3 nós (N3:193) | Champions (gamificação) + Zapp; status ativo/ex-cliente vem do Singu | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N3.md:72` |
| Ranking Fechamento mês semana Mil (`obdC0ZAnzCyVTtrS`) | Não | Campanha de set/2026: ranking da semana com barra da meta (R$ 200 mil) a cada vendedor pelo bot | Agenda fixa de uma campanha; lista fixa de vendedores (N3:86, :133) | Champions (ranking e metas) | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N3.md:86` |
| Ranking   Final de Mes (`HDlNeOQoV2Es1jmq`) | Não | Igual ao de cima, com a meta da etapa de fim de mês (R$ 100 mil) | Agenda fixa; lista fixa de vendedores (N3:87) | Champions | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N3.md:87` |
| Resultado Final 18 horas (`CB7EBfEs9jOWVFtx`) | Não | Campanha de 14/08: resultado do dia e prêmio a cada vendedor pelo bot | Nó «Supabase - Empresas Final» solto do «Merge»: o prêmio por empresa nova/resgatada nunca entra na mensagem (N4:51) | Champions apura, DP V3 paga | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N3.md:243`; `fontes/n8n/N8N-N4.md:51` |
| Resultado Final Bolao (`5Zl1XVBs6DUhD7Jb`) | Não | Campanha de 14/08: lê a enquete do Bitrix e o ranking do dia e anuncia quem acertou o campeão (R$ 150) | Nenhum defeito descrito | Champions (ou desligar) | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N3.md:244`; `fontes/n8n/N8N-N4.md:52` |
| ⏰  TIC TAC (`9MTIr2Pm01ggbxpX`) | Não | Campanha de 13/07: "faltam 30 min, R$ 100 em jogo, prazo 18h" a 8 vendedores pelo bot | Nenhum defeito descrito | Champions + Zapp | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N3.md:277`; `fontes/n8n/N8N-N4.md:85` |
| 🏆 Campeonato 50k / Empresa ativadas - Resultado Final (`7BThdovpgyFQ3eUA`) | Não | 14/07 18h: fechamento do dia (meta R$ 50 mil → R$ 200; R$ 100 por empresa nova/resgatada) a 9 pessoas pelo bot | Lista fixa de destinatários; chave de serviço do banco da VPS (N5:30) | Champions (premiação fora da comissão) | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N5.md:30` |
| 📊 Campeonato Diario (`EZPxYblUFJn1NuwX`) | Não | 22/10: ranking do dia por vendedor; só o 1º ganha (R$ 200 acima de R$ 50 mil; R$ 400 acima de R$ 100 mil) | Nó «Supabase - Ranking1» solto (N5:31) | Champions | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N5.md:31` |
| 🚀 Campeonato - Diario (`6lF8qFdewBUvvrU2`) | Não | Mensagem de abertura da dinâmica do dia (diária, semanal, ativação) | Exige "aprovação do financeiro por e-mail", contra aprovação dentro do sistema (N5:103) | Champions | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N5.md:32` |
| 🚀 Campeonato - Diario Final de Mes (`bMOBmMr3ZPVSppEs`) | Não | Texto da competição de fim de mês (1º acima de R$ 100 mil → R$ 1.000) | Nenhum defeito descrito | Champions | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N5.md:33` |
| 🚀 Campeonato - Diario SerieB (`F31cUA9OOvch7jdD`) | Não | Anúncio da Série B (2 vendedores; líder acima de R$ 20 mil → R$ 400) | Nenhum defeito descrito | Champions | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N5.md:34` |
| 📊 Campeonato - Ranking Ao Vivo (`3YT3jlBrTOyO4gbz`) | Não | 19–23/10: barra de progresso da meta semanal (R$ 200 mil), sem nomes | O nome do nó diz "12h/14h/16h" e a agenda é outra (N5:35) | Champions | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N5.md:35` |
| 🏆 Campeonato - Resultado Final (`bpRAT91GP3NWJY3j`) | Não | 13/07: campeão do dia leva R$ 100, sem valor mínimo | Nome diz 17:50, agenda é 18:00 (N5:36) | Champions | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N5.md:36` |
| Campeonato - Semanal (`lLMuG710BrXi12tm`) | Não | Anúncio da premiação semanal (R$ 200 mil na semana → R$ 1.000; + R$ 1.000 ao 1º com meta) | Nenhum defeito descrito | Champions | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N5.md:37` |
| 📊 Campeonato - SerieB (`fJ84RXmAA03XaYqf`) | Não | 31/08: ranking da Série B aos 2 vendedores | Nenhum defeito descrito | Champions | sem cartão — NÃO VERIFICADO | `fontes/n8n/N8N-N5.md:38` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P44 (linha 429)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 2; fonte completa: `fontes/e13/automacao-tarefas.md` §P44 (linha 719)):

- (ligação) Finance V2 · Contas a Pagar (todas as colunas): Comissão (`comissao.apurada` #32) entra no quadro Contas a Pagar com as mesmas travas. O catálogo **não tem coluna de robô própria** para comissão (nem no Champions) · trava: trava-D1 a trava-D14; trava-T1 a trava-T9 (`anexos/AUTOMACAO-POR-ETAPA.md:482`)
- (trava) trava-D1 a trava-D14 · dinheiro: Valem para qualquer saída, **inclusive comissão** (estados como em P23) · trava: ver P23 (`anexos/AUTOMACAO-POR-ETAPA.md:210`…)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- Fila 32–41: `comissao.apurada` → **"Pagar comissão"** (P44) → **Financeiro (Contas a Pagar, inferido pelo quadro)** · Promo Finance V2 · Zapp: Sim, aprovação de pagamento travada (inferido… (`anexos/TAREFAS-KANBAN-CALENDARIO.md:358`)

**Cartões do plano de replicação** (2; fonte completa: `fontes/e13/plano-rb.md` §P44 (linha 558)):

- RB-148 (onda 5 · CH · migration): Champions emite `comissao.apurada` ao Finance (pagar) e ao DP (folha) (deduzido)
- RB-191 (onda 7 · DP · sem migration): Pontos do Task Gifts → valor em R$ na folha (remuneração variável de cargos não comerciais), se o dono quiser

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 4; fonte completa: `fontes/e13/falhas-fa.md` §P44 (linha 387)):

- FA-07 (alta): vendedor identificado pelo id do Bitrix (3 mapeamentos).
- FA-10 (alta): comissão sai pela folha do DP sem alçada do Finance.
- FA-35 (alta): revisor apontou “pontuação errada cria premiações falsas” (Champions PR-00271).
- FA-50 (média): comissão integral aos dois em venda conjunta conflita com o plano.


### 3.11.46 P45 — Recompra / carteira

**Fluxos n8n que executam o passo hoje** (fonte completa: `fontes/e13/n8n-A.md` §P45 (linha 364); `fontes/e13/n8n-B.md` §P45 (linha 221)):

| Fluxo n8n (id) | Ativo? | O que faz | Defeito (evidência) | Herdeiro | RB-nnn | Fonte |
|---|---|---|---|---|---|---|
| N1-33 · Atualização Histórico Carteira Comercial (`Ox7AHtvldzDR9qbG`) | inativo, arquivado | Gravava na empresa a data da última edição no Bitrix (base da carteira/rodízio). | Mesmo caminho de webhook do N1-81 (duplicado, `fontes/n8n/N8N-N1.md:253`); código do webhook Bitrix escrito no nó «Variávies-Api-Token». | Singu | RB-214 (função; o cartão cita N1-81) | `fontes/n8n/N8N-N1.md:58` |
| N1-81 · Buscar última Atualização (`jWQt71CghmHdgP8t`) | ativo | Grava na empresa a data da última alteração no Bitrix ("última atualização", base da carteira parada/rodízio). | "Última atualização" = última edição no Bitrix, não a última interação real; código do webhook Bitrix escrito no nó «Variávies-Api-Token»; mesmo caminho do N1-33. | Singu | RB-214 (cita N1-81) | `fontes/n8n/N8N-N1.md:106` |
| N2-159 · Mensagem Rodizio de Clientes Anual (`NQm8irYvlblI8jgS`) | inativo | Avisa os vendedores do rodízio anual: mandar a lista de clientes ativos até 30/09; os inativos são redistribuídos. | Rodízio por lista anual contra DD-41/DD-52; destinatários no código só com um teste; data fixa já passou. | Singu (carteira e rodízio) | RB-214 (função; o cartão cita o rodízio do N3) | `fontes/n8n/N8N-N2.md:98` |
| Mensagem Rodizio de Clientes Anual (`NQm8irYvlblI8jgS`) | Não | 21/09: mensagem aos vendedores sobre o rodízio anual dos clientes inativos — mandar a lista dos ativos até 30/09 (também P02) | Contradiz a regra do dono (vendedor protege 20 empresas por 6 meses, com avisos; motor no Singu) (N3:124) | Singu (carteira e rodízio) | RB-214 (pelo papel) | `fontes/n8n/N8N-N3.md:45` |
| Rodizio de Cliente (`HLPy1J1MZCaC3gDy`) | Sim | Chamado pelo BizProc de rodízio do Bitrix: troca o responsável de todos os contatos da empresa para o novo dono da carteira (também P02) | Token do Bitrix escrito num nó "Set" (N4:155); webhook sem senha (N4:183); nenhuma execução desde 04/12 | Singu (carteira e rodízio) | RB-214 | `fontes/n8n/N8N-N3.md:247`; `fontes/n8n/N8N-N4.md:55` |

**Bitrix24 — robôs de etapa lidos na tela em 06/12/2026** (0 linhas; uma linha pode agrupar vários modelos de etapa; fonte completa: `fontes/e13/bitrix-robos.md` §P45 (linha 433)):

- Sem robô na tela para este passo.

**Alvo — robôs por coluna e travas** (`anexos/AUTOMACAO-POR-ETAPA.md`; 3; fonte completa: `fontes/e13/automacao-tarefas.md` §P45 (linha 730)):

- Singu V2 · Carteira · Prospect → Em rodízio → Na carteira, protegida → Proteção vencendo…: Rodízio `rotacionar_carteira` **[CONSTRUÍDO, SEM TESTE]**; avisos 90/60/30/15 dias pelo Zapp e teto de 100 por semana **[A CONSTRUIR]** (malha #40); vencimento AUTO, disputa GENTE (plano-D39); histórico **[CONSTRUÍDO, SEM TESTE]** (`src/hooks/useCarteira.ts:140`). Bitrix: 4488… · trava: trava-K2 (`anexos/AUTOMACAO-POR-ETAPA.md:518`)
- (função) `rotacionar_carteira` · Singu: `Singu_V2/supabase/migrations/20260924181919_rodizio_bloco2_motor.sql:213` · trava: **[CONSTRUÍDO, SEM TESTE]** (`anexos/AUTOMACAO-POR-ETAPA.md:81`)
- (trava) trava-K2 · dados de cliente: Dono da carteira só muda pelo rodízio e pelas regras da carteira; robô não troca vendedor (DD-41, RN-19) · trava: estado NÃO VERIFICADO (`anexos/AUTOMACAO-POR-ETAPA.md:260`)

**Alvo — tarefa criada, quem recebe, sistema e Zapp (DD-88)** (`anexos/TAREFAS-KANBAN-CALENDARIO.md`; 1):

- Fila 32–41: `singu.carteira.transferida` e avisos de 90/60/30/15 dias → **"Proteger cliente"** (P45, DD-41) → **Closer** · Champions (inferido: tarefas do Comercial) · Zapp: Avisos pelo Zapp (o robô da Carteira manda os avisos pelo Zapp… (`anexos/TAREFAS-KANBAN-CALENDARIO.md:359`)

**Cartões do plano de replicação** (2; fonte completa: `fontes/e13/plano-rb.md` §P45 (linha 567)):

- RB-140 (onda 5 · CH · migration): Pós-venda e NPS abertos por `pedido.entregue` (R-30); estados 'Negócio fechado' (recompra) e 'Cliente declinou'…
- RB-224 (onda 2 · SI · migration): Adoção do promo-tarefas no Singu: quadro 'Carteira' com avisos de proteção a 90/60/30/15 dias pelo Zapp e devolução à…

**Riscos da arquitetura ligados ao passo** (FA, ligação deduzida pelo assunto; 8; fonte completa: `fontes/e13/falhas-fa.md` §P45 (linha 396)):

- FA-12 (alta): ex-cliente inadimplente compra de novo sem análise.
- FA-13 (alta): sem id universal não há histórico de compra unificado.
- FA-45 (crítica — **RESOLVIDO em 06/12/2026 22:09 UTC**: Zapp #3714 mesclada e aplicada, limpeza desligada; vigiar as Zapp #3709/#3713 — registro histórico): histórico seria apagado antes da recompra.
- FA-46 (alta): aptidão da campanha de reativação errada no manual.
- FA-47 (alta): campanha em horário comercial desligada no código.
- FA-49 (alta): rodízio contra a regra “gira para sempre”.
- FA-50 (média): reativação 45 dias antes fora do manual.
- FA-53 (**crítica** (agora)): campanha no único número.



## 3.12 Regras escondidas do Bitrix que cada passo herda (texto pronto do E11, 06/12/2026)

Origem: `fontes/MUDANCAS-E11.md` §5 "PARA OUTROS CAPÍTULOS — Parte 3". Os códigos entre parênteses (RB1-xx, RB2-xx, RB3-xx, DIV-xx) apontam a regra ou divergência no `anexos/BITRIX24-AUTOMACOES-E-KANBANS.md` (seções 8 e 9), onde estão o texto completo e a fonte (BizProc, SPA, arquivo:linha). **Atenção:** os códigos RB1-/RB2-/RB3- são as *regras do Bitrix* daquele anexo, **não** os cartões RB-nnn do plano de replicação. Regra do dono vence regra do Bitrix (ex.: SLA da arte 8 h úteis, RN-16, vence os avisos de 4 h e 24 h corridas do Bitrix; teto de R$ 3.000 revogado pela DD-43). As correções que o E11 pediu em P31, P32, P33 e na régua do 4852 (Fase 1) já foram aplicadas nos próprios passos nesta versão.

| Onde entra | Texto pronto | Anexo |
|---|---|---|
| P03–P05 | "Hoje o Bitrix cria um lead para cada ligação com número que ele não conhece, no nome de quem ligou (inclusive financeiro e logística): 473 dos 474 leads criados de 01/11 a 05/12. Não são clientes novos. No sistema novo, só ligação **de entrada** de número que o Singu não conhece vira `lead.criado` e vai para a fila única do gestor comercial (RN-06, plano-D8); ligação de saída fica como interação do contato no Singu (DD-45)." | seção 3; RB3-02; DIV-G01 |
| P03–P05 | "Triagem do lead antes de distribuir: fornecedor vai para catalogação de fornecedor no Singu; cliente para catalogação de cliente; sem perfil sai como 'cliente potencial sem qualidade', com registro." Lista fechada de 14 origens do cliente. | RB1-A02, RB1-A06 |
| P07 | "O pedido de orçamento entra com prioridade Alta, Média ou Baixa; o orçamento tem 4 h, 24 h ou 48 h para sair da fila (sem prioridade = Média); estourou, avisa o responsável e a diretoria. Esta régua é de **montar** o orçamento — não é o follow-up do plano-D3, que conta depois do envio." (depende da pergunta 2 ao dono) | RB2-06, RB1-A01 |
| P07 | Cotação de produto fora do catálogo pelo vendedor (lista de transmissão, ranking mais barato / mais rápido); prazo de entrega conta da aprovação do pedido **e** do layout. | RB1-A09, RB1-A04 |
| P08–P09 | "O pedido de layout gera um mockup **por produto**; o orçamento só volta ao vendedor quando todos estão aprovados." Motivos padronizados de correção (6). Prioridade e 4 marcos de horário do SLA da arte (8 h úteis, RN-16 — o Bitrix avisava em 4 h e 24 h corridas: vale o dono). | RB2-04, RB1-B01, RB1-B02, DIV-AU01 |
| P12 | Antes da cadência, estudar o comprador (redes, conexão, perfil, objeções, dores do cargo e do ramo); registrar temperatura, risco de perda, conectado, primeira negociação e data prevista. | RB1-A03 |
| P15 | Checagem do cadastro campo a campo (CNPJ, razão social, IE, endereço de entrega); endereço igual ao de faturamento copia os dados da empresa, outro local busca o CNPJ do local. | RB1-A11, RB2-15 |
| P20–P21 | "+2 % na maioria, vidros e porcelanas +3 %; O.S. de peça lisa traz quantidade vendida e liberada pela triagem; O.S. de fabricado sai com +2 % (regra do dono, 06/12/2026)." Estado: `1.02`/`quantidade_ajustada` sem resultado em Supply, Design, Fast e Estoki → [A CONSTRUIR]. Também: arte igual ao pedido anterior vai até o estúdio; alertas padrão na O.S.; data-limite de despacho. | RB2-01, RB1-A10, RB1-B03, RB1-B04, RB1-B13 |
| P21–P22 | Valor total ↔ unitário; cotação desmembrada; 3 filtros para escolher fornecedores e 6 textos-modelo; gravadora escolhida pela técnica; material de evento escrito no pedido; prioridade de pagamento. SPOT: abaixo de R$ 499,99 o Bitrix mandava coletar — a regra vai para o **Loggi** como critério e o destino é só endereço de estoque (DD-62, RN-33). | RB2-02, RB1-C02..C05, RB3-06, RB2-03, DIV-AU04, DIV-AU08 |
| P23 | "PIX só para chave já validada; chave nova ou diferente fica bloqueada até a validação, que registra quem validou e avisa o Financeiro" (quem valida é o Finance, não a TI — DD-43). Motivos padronizados de pagamento não autorizado e de erro do banco (PIX e boleto). | RB2-13, RB3-04, RB1-C01, DIV-AU03 |
| P24 | Fabricado sob medida tem três aprovações antes do lote: tecido, gravação e primeira peça. | RB1-C08 |
| P28 | Divergência de volumes no recebimento (falta segura o motorista; sobra não finaliza; bateu = "100 % auditado"); 5 tipos de recebimento com caminhos próprios; recebimento desmembrado por pedido. | RB2-07, RB1-D01, RB1-D02 |
| P29 | Controle de qualidade (defeitos, aprovados, a completar; cada reprovação = troca ou conserto); 9 motivos de reprovação (lista da OCF, RN-34); teste funcional; conserto por tipo; liberação total ou parcial para a gravação. | RB2-11, RB1-D03..D06, RB1-D08 |
| P30 | Armazenagem pelo perfil do volume (tamanho, peso, fragilidade; pesado embaixo). | RB1-D10 |
| P31 | 50 máquinas em 15 tipos (carga inicial do cadastro, conferir no chão de fábrica); o coordenador agenda e escolhe a máquina; requisição de material ao estoque com prioridade. **Corrigir** "fila só por técnica [A CONSTRUIR]": o Fast já tem ordem com máquina e calendário por máquina com teste (`FG:src/components/calendar/CalendarTimeline.tsx:263`; `FG:src/features/jobs/hooks/useSchedulingData.test.tsx:142`). | RB3-10, RB1-B07, RB1-B08, RB1-B10, DIV-B08 |
| P32–P33 | Perdas liberam ou travam a coleta (ajustada − perdas ≥ vendida); técnicas de apoio também com peça piloto e perdas; manuseio por time com contagem antes da coleta. **Corrigir** P33 "[CONSTRUÍDO, SEM TESTE]": há testes do manuseio no Fast (DIV-B09); **corrigir** P32: o Fast tem `technical_sheets` com testes (DIV-B11). | RB2-10, RB1-B06, RB1-B09 |
| P34–P35 | "Não lacre a caixa" se separado < pedido; pedido completo antes de fechar; volumes = soma das caixas PP…GG; caixas padrão para cotar frete; planejamento do frete com pré-negociado e dois rankings. | RB2-08, RB2-09, RB2-16, RB1-D12, RB1-D13 |
| P36/P40 | NF de simples remessa só pela Brasil Marcas após conferir valor, peso e volumes; depois da NF de venda, escolher boleto ou PIX e registrar recebimento; faixas de atraso do boleto 1/3/7/30/60 → inadimplente; quitação automática × baixa manual. | RB1-C11, C12, C14, C15 |
| P27, P41, P43 | Extras do Lalamove; 4 tipos de pagamento da Logística (com tipo de chave PIX); auditorias de saída por tipo (11); troca/devolução XBZ termina em crédito, outros fornecedores em nota de devolução. | RB1-D18, RB1-D17, RB1-C16, RB1-D07 |
