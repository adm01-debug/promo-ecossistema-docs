# MANUAL DO ECOSSISTEMA PROMO BRINDES

**O papel de cada sistema, quem é dono de cada dado e a linha do tempo de cada pedido, departamento e colaborador — do primeiro contato com o cliente à entrega, cobrança e pós-venda.**

- **Versão:** 1.1 — 06/12/2026. **O que mudou desde a 1.0:** ver [`anexos/REGISTRO-DE-MUDANCAS-1.1.md`](anexos/REGISTRO-DE-MUDANCAS-1.1.md).
- **Escrito por:** Claude (Claude Code), a pedido de Joaquim (diretor).
- **Pasta oficial:** `~/projetos/_docs/ECOSSISTEMA/` (no Windows: `\\wsl.localhost\Ubuntu-24.04\home\joaquim_ataides\projetos\_docs\ECOSSISTEMA\`).
- **Base de evidências:** 35 dossiês — 32 fichas técnicas de sistemas em `sistemas/` e 3 anexos (Bitrix24, organograma e auditoria de dados) em `anexos/` —, montados lendo o código da `main` de cada repositório em `~/projetos`, o Acervo-IA (planejamentos de todos os agentes de IA, inclusive as decisões e regras que o dono respondeu em 25–26/11/2026), o servidor `\\192.168.1.200\Gestão\40 - SISTEMAS` e a especificação dos kanbans no Bitrix24. Nenhum banco de produção foi alterado; nenhum repositório foi modificado. De onde veio cada informação: [`anexos/COBERTURA-DAS-FONTES.md`](anexos/COBERTURA-DAS-FONTES.md).

---

## Sumário

1. [Como ler, legenda e códigos](#como-ler-este-manual)
2. [Parte 1 — O ecossistema em uma página](#parte-1--o-ecossistema-em-uma-página) · [jornada completa em texto](#121-a-jornada-completa-do-pedido-em-texto)
3. [Parte 2 — Fontes da verdade (quem é dono de cada dado)](#parte-2--fontes-da-verdade-de-onde-vem-cada-informação-sem-duplicar)
4. [Parte 3 — Jornada do pedido (46 passos: P01 a P45, mais o P32b)](#parte-3--a-jornada-do-pedido-linha-do-tempo-mestre)
5. [Parte 4 — Linha do tempo por departamento](#parte-4--linha-do-tempo-por-departamento)
6. [Parte 5 — Linha do tempo por cargo e colaborador](#parte-5--linha-do-tempo-por-colaborador-cargo)
7. [Parte 6 — Catálogo de sistemas (ficha de cada um)](#parte-6--catálogo-de-sistemas)
8. [Parte 7 — Matriz de integrações (conexões entre sistemas)](#parte-7--matriz-de-integrações)
9. [Parte 8 — Bitrix24: o que o dono desenhou e quem herda cada peça](#parte-8--bitrix24-o-que-o-dono-desenhou-e-quem-herda-cada-peça)
10. [Parte 8-B — As automações do n8n que ainda sustentam o processo](#parte-8-b--as-automações-do-n8n-que-ainda-sustentam-o-processo)
11. [Parte 9 — Estado real, o que falta conectar e o plano em ondas](#parte-9--estado-real-hoje-o-que-falta-conectar-e-o-plano-em-ondas)
12. [Parte 10 — Decisões que só o dono pode tomar](#parte-10--decisões-que-só-o-dono-pode-tomar)
13. [Glossário](#glossário) — palavras técnicas explicadas
14. **Anexos:**
    - [Cobertura das fontes](anexos/COBERTURA-DAS-FONTES.md) — o que foi lido para escrever o manual
    - [Registro de mudanças da versão 1.1](anexos/REGISTRO-DE-MUDANCAS-1.1.md)
    - [Auditoria de duplicação de dados](anexos/AUDITORIA-DUPLICACAO-DADOS.md) — tabela por tabela, com evidência
    - [Bitrix24: linha do tempo](anexos/BITRIX24-LINHA-DO-TEMPO.md) — como o processo foi desenhado no Bitrix
    - [Organograma](anexos/ORGANOGRAMA.md)
    - [Ficha técnica produto × técnica e integração Design → Fast](anexos/FICHA-TECNICA-DESIGN-FAST.md) — como cada produto é gravado em cada técnica
    - [Fichas por técnica de gravação](anexos/FICHAS-POR-TECNICA.md) — todas as técnicas de personalização, campo a campo
15. **Fichas técnicas dos sistemas:** pasta [`sistemas/`](sistemas/) (um arquivo por sistema)

---

## Como ler este manual

| Se você quer… | Vá para |
|---|---|
| Entender o ecossistema em 5 minutos | Parte 1 (esta) |
| Saber de qual banco vem cada informação (sem duplicar) | Parte 2 — Fontes da verdade |
| Ver o caminho completo de um pedido, passo a passo, com quem faz e em qual sistema | Parte 3 — Jornada do pedido (a figura resumida está em 1.2.1) |
| Ver o dia a dia e o kanban de cada departamento | Parte 4 — Linha do tempo por departamento |
| Ver o que cada cargo/colaborador faz e em qual sistema | Parte 5 — Linha do tempo por colaborador |
| Ver a ficha de cada sistema (papel, telas, entradas e saídas) | Parte 6 — Catálogo de sistemas |
| Ver todas as conexões entre sistemas (existentes e a criar) | Parte 7 — Matriz de integrações |
| Saber como sair do Bitrix24 sem perder nada | Parte 8 — Bitrix24: o que o dono desenhou e quem herda cada peça |
| Ver as automações do n8n que ainda sustentam o processo | Parte 8-B — Automações do n8n |
| Saber o que falta para tudo ficar conectado, em ordem | Parte 9 — Estado real, lacunas e plano de conexão |
| Decisões que só o dono pode tomar | Parte 10 |
| Entender uma palavra técnica | Glossário (depois da Parte 10) |
| Saber de onde veio cada informação ou o que mudou na versão 1.1 | Anexos |
| Detalhe técnico completo de um sistema | `sistemas/<Sistema>.md` |

### Legenda usada em todo o manual

**Critério do dono (06/12/2026): nenhum sistema está em produção; todos estão em implantação.** Por isso o manual avalia o que está **construído**, não o uso. Tabela vazia, "0 uso", dados de teste ou kanban parado **não** são falha. Números de registros só aparecem como prova de que algo já foi exercitado (por exemplo, "exercitado em teste: 160 análises de teste").

Só existem cinco marcas de situação:

| Marca | Significa |
|---|---|
| **[CONSTRUÍDO]** | Existe no código e já foi exercitado (teste, dado de teste ou execução registrada). |
| **[CONSTRUÍDO, SEM TESTE]** | Existe no código, mas nunca foi exercitado de ponta a ponta. |
| **[PARCIAL]** | Parte está construída; o texto diz o que falta. |
| **[A CONSTRUIR]** | Só existe no plano. |
| **[DEFEITO]** | Está construído, mas o código faz a coisa errada (ex.: envia ao banco antigo); o texto diz o quê e onde (arquivo:linha). |

Outras indicações:

| Indicação | Significa |
|---|---|
| **NÃO VERIFICADO** | Não foi possível comprovar (precisa de acesso a produção, ao Bitrix logado ou de confirmação do dono). |
| **ALVO** | Como o dono definiu que deve funcionar (desenho final). |
| **HOJE** | Como está no código/operação em 06/12/2026. |
| **CONFLITO NAS DECISÕES DO DONO** | Duas decisões ou regras do próprio dono dizem coisas diferentes. O manual não escolhe: registra e manda para a Parte 10. |

**Como citar decisões e prazos:**

| Código | Significa |
|---|---|
| **DD-01…DD-nn** | Decisões do dono registradas na Parte 10 deste manual |
| **plano-Dnn** | Decisões dos planos antigos (as 60 decisões que o dono respondeu em 25–26/11/2026, no planejamento de sistemas novos) |
| **RN-nn** | Regras de negócio do dono (RN-01 a RN-36, 26/11/2026) |
| **Dia 1, Dia 2…** | Dias de prazo (nunca "D1", para não confundir com decisão) |

> **Importante sobre "HOJE":** os números de registros vêm das auditorias registradas nos próprios repositórios (21/11 a 05/12/2026) e de consultas só de leitura feitas na validação de 06/12, não de uso real em produção. **Exceções:** Bitrix24 (Parte 8.5) e n8n (Parte 8-B) foram consultados ao vivo, só leitura, em 06/12/2026.

---

# PARTE 1 — O ECOSSISTEMA EM UMA PÁGINA

## 1.1 A ideia central

A Promo Brindes vende **brindes corporativos personalizados (B2B)**. Cada pedido passa por muitas mãos: vendedor, artes, financeiro, compras, logística, expedição, triagem, gravação, manuseio, faturamento e pós-venda — em **dois polos**: **Rio Verde (GO)**, o escritório, e **São Paulo (SP)**, a operação/fábrica.

Antes dos sistemas próprios, esse caminho foi desenhado no **Bitrix24** (124 SPAs, 452 funis, 3.263 etapas — auditoria de 27/11/2026, conferida ao vivo em 06/12, Parte 8.5). O Bitrix24 **será aposentado** ao final da implantação: sai de toda integração e fica como arquivo só de leitura; nada de processo migra (plano-D9; DD-02). No lugar dele, cada departamento ganha um sistema próprio e **os sistemas conversam diretamente entre si**, com estas regras do dono:

1. **O Promo Champions V2.1 é o centro: ele é o dono do pedido** (arquitetura aprovada pelo dono em 25/11/2026; DD-01). Todo pedido nasce nele (a partir do orçamento aprovado) e todos os outros sistemas recebem o pedido — ou o item, que é a unidade que anda pela operação — dele e **devolvem o status** para ele. O vendedor acompanha tudo de lá.
2. **Cada informação tem um único dono** (um único banco). Os outros sistemas **leem** do dono; nunca recadastram (DD-03). O CNPJ é a chave que liga os cadastros entre sistemas (plano-D34). (Parte 2.)
3. **Toda comunicação por WhatsApp e chat** — com o cliente, com fornecedor, com transportadora e **interna entre colaboradores**, humana ou automática — passa pelo **Zapp Web V2**. Cada vendedor tem o seu número de WhatsApp (plano-D7) e o Zapp só transporta as mensagens: os robôs moram no Fator X (plano-D27). **Voz** (ligações) fica no **Hello V3** (plano-D8). **E-mail: CONFLITO NAS DECISÕES DO DONO** — o plano-D8 (26/11) põe o e-mail no Zapp; a DD-03 (06/12) põe o **Fuxico V2** ligando o Gmail ao Champions e ao Supply (Parte 10).
4. **Todo agente de IA** de qualquer sistema é criado, gerenciado e treinado no **Fator X V2**, que é o serviço central de IA (plano-D22; RN-29). Cada vendedor tem o seu agente, e cada usuário tem uma cota mensal de uso de IA (RN-28).
5. **Os sites** (Promo Brindes V1, Promo Brindes Premium V1, Brindes Sicoob V2) são a porta de entrada do **cliente**; não são sistemas internos (DD-04). **Atenção:** o portal Brindes Sicoob V2 já faz orçamento, pedido, aprovação, arte, cobrança e envio por conta própria, sem falar com o Champions. Se esses pedidos passam a nascer no Champions é a DD-19 (Parte 10).
6. **O Financeiro libera três vezes:** o crédito antes da formalização, o pagamento ao fornecedor antes da compra e o faturamento antes do despacho (fluxo descrito pelo dono em 26/11/2026). O Financeiro paga e o Supply só pede (plano-D1). Regras do crédito ao cliente: RN-07 a RN-10. Pagamento ao fornecedor: até 50% de sinal e o saldo só depois da triagem aprovada (RN-21).
7. **O pedido só vale com o "de acordo" do cliente por e-mail corporativo.** WhatsApp não formaliza; só dispara o reenvio do e-mail (RN-24).

## 1.2 Mapa do ecossistema

```mermaid
flowchart LR
  subgraph CLIENTE["Cliente"]
    SITES["Sites: Promo Brindes V1 · Premium V1 · Brindes Sicoob V2"]
  end
  subgraph MESTRES["Donos de dados mestres"]
    SINGU["SINGU V2\nclientes · fornecedores · transportadoras\n(empresas, contatos, telefones)"]
    GIFTS["PROMO GIFTS V4\nprodutos · personalização · orçamento"]
    DP["DEPARTAMENTO PESSOAL V3\ncolaboradores · cargos · departamentos"]
    FX["FATOR X V2\nagentes de IA de todos os sistemas"]
  end
  subgraph COMUNICACAO["Comunicação"]
    ZAPP["ZAPP WEB V2\nWhatsApp + chat interno\n(cliente, fornecedor, interno)"]
    HELLO["HELLO V3\ntelefonia"]
    FUX["FUXICO V2\nGmail → informações aos sistemas"]
  end
  subgraph CAPTACAO["Captação"]
    LUX["PROMO LUX V2\nbusca empresas ICP"]
    SM["Sales Machine V1\n(será portado ao Champions)"]
  end
  CHAMP["PROMO CHAMPIONS V2.1\nDONO DO PEDIDO\npipeline · orçamento enviado · pedido · status · pós-venda · metas · comissão"]
  subgraph OPERACAO["Operação do pedido"]
    DESIGN["PROMO DESIGN V2\nmockup · fechamento de O.S."]
    FIN["PROMO FINANCE V2\ncrédito · pagar · receber · NF · boleto · cobrança"]
    SUP["PROMO SUPPLY V2\ncotação · compra · acompanhamento no fornecedor"]
    LOGGI["LOGGI FLOW V2\nfrete · coleta · expedição · rastreio"]
    LALA["LALAMOVE V2\ncorridas urbanas SP"]
    EST["ESTOKI V2\nrecebimento · triagem · armazenagem · expedição física"]
    FAST["FAST GRAVAÇÕES V2\ngravação · manuseio · embalagem"]
  end
  subgraph PESSOAS["Pessoas e gestão"]
    TASK["TASK GIFTS V2"]
    VISAO["VISÃO V2\ncâmeras/IA"]
    SENT["SENTINELA V2\nmonitoramento"]
    MATCH["MATCH\nrecrutamento"]
    MULTI["MULTIPLIXE V2\ntreinamento"]
  end

  LUX -->|cadastra empresas/contatos ICP| SINGU
  SITES -->|lead / pedido de orçamento| CHAMP
  SITES -.->|lê catálogo| GIFTS
  SINGU -->|telefones/WhatsApp| ZAPP
  SINGU -->|telefones| HELLO
  SINGU -->|cliente| GIFTS
  SINGU -->|cliente/fornecedor/transportadora| CHAMP
  GIFTS -->|orçamento + itens + gravação| CHAMP
  GIFTS -->|briefing de layout| DESIGN
  DESIGN -->|mockup| GIFTS
  CHAMP -->|envio da proposta, follow-up, formalização| ZAPP
  FUX -->|informações do Gmail| CHAMP
  FUX -->|informações do Gmail| SUP
  CHAMP -->|crédito solicitado| FIN
  FIN -->|crédito decidido| CHAMP
  CHAMP -->|item do pedido| DESIGN
  CHAMP -->|item do pedido| SUP
  DESIGN -->|"O.S. fechada — HOJE desligado desde 03/12; destino pendente DD-11"| SUP
  DESIGN -->|O.S. gravação interna| FAST
  SUP -->|pedido de pagamento| FIN
  SUP -->|coleta autorizada| LOGGI
  LOGGI -->|corrida urbana| LALA
  LOGGI -->|coleta realizada| EST
  EST -->|triagem ok| FAST
  FAST -->|gravado/embalado| EST
  EST -->|pedido completo / romaneio| LOGGI
  LOGGI -->|frete selecionado| FIN
  FIN -->|NF autorizada| EST
  LOGGI -->|entregue + comprovante| CHAMP
  FIN -->|título pago| CHAMP
  DP -->|colaboradores/cargos| TASK
  DP -->|colaboradores| VISAO
  DP -->|colaboradores| SENT
  FX -.->|agentes de IA| CHAMP
  FX -.->|agentes de IA| ZAPP
  SUP -.->|status da compra| CHAMP
  EST -.->|status físico| CHAMP
  FAST -.->|status de produção| CHAMP
```

> O diagrama mostra o **ALVO** (38 setas). Na Parte 9 está, seta por seta, o que já existe hoje. Duas setas pedem atenção: **Design → Supply** foi construída e **desligada de propósito em 03/12/2026** (a O.S. hoje só vai ao Fast; para onde ela deve ir é a DD-11); **DP → Visão** é ALVO — hoje o Visão não lê o DP.
>
> **Integrações entre sistemas, no critério de construção:** nenhuma foi exercitada de ponta a ponta, na ida e na volta. A mais adiantada é o **crédito Champions ⇄ Finance [PARCIAL]**: a ida está construída e foi exercitada em teste (160 análises de teste, de 01 a 06/12); a volta da decisão ao Champions está construída e **nunca foi testada**. Outras três estão construídas pela metade **[PARCIAL]**: o item do pedido vai do Champions ao Supply, mas sem valor nem prazo e sem volta (nada novo chega desde 26/11; o plano-D12 manda pausar o envio até o pedido levar os ids); a O.S. pronta do Design cria ordem no Fast, mas sem o arquivo; o Gifts lê clientes do Singu, e o vínculo do Zapp com o Singu está construído, mas a fila de envio está parada à espera de 2 segredos que só o dono cadastra (DD-23). Todo o resto está **[A CONSTRUIR]** ou com **[DEFEITO]** (Parte 9).

### 1.2.1 A jornada completa do pedido (em texto)

O caminho do pedido, fase por fase, com o sistema de cada passo (ALVO). A ordem segue o fluxo descrito pelo dono em 26/11/2026. O detalhe de cada passo, com quem faz e a situação HOJE, está na Parte 3.

```text
FASE 0 — CAPTAÇÃO (Rio Verde)
  P01 Achar empresa do perfil ideal ......... Lux → Singu
  P02 Distribuir carteira ................... Singu
  P03 Prospectar · P04 Lead do site · P05 1º contato
                                              Champions · sites · Zapp · Hello
        │
FASE 1 — ORÇAMENTO (Rio Verde)
  P06 Oportunidade .......................... Champions
  P07 Montar orçamento ...................... Gifts
  P08–P09 Layout/mockup e revisão ........... Design → Gifts
  P10 Proposta pronta ....................... Gifts → Champions
  P11–P13 Enviar, follow-up, decisão ........ Champions + Zapp
        │
FASE 2 — PEDIDO (Rio Verde)
  P14 Converter em pedido ................... Champions
  P15 Validar cadastro ...................... Champions lendo Singu
  P16 Crédito (1ª liberação do Financeiro) .. Finance
  P17 Formalizar por e-mail corporativo ..... Champions (RN-24)
  P18 Separar em itens ...................... Champions
  P19 Conta a receber + planejamento de frete Finance + Loggi
        │
FASE 3 — O.S. E COMPRA (Rio Verde) — material liso: O.S. e compra ao mesmo tempo;
         fabricado: O.S. fecha antes da compra
  P20 Fechar O.S. ........................... Design
  P21–P22 Cotar e comprar ................... Supply
  P23 Pagar fornecedor (2ª liberação) ....... Finance
  P24–P25 Acompanhar e liberar coleta ....... Supply
        │
FASE 4 — FRETE DE ENTRADA (fornecedor → SP)
  P26–P27 Escolher modal, cotar, coletar .... Loggi (corrida urbana: Lalamove)
        │
FASE 5 — OPERAÇÃO EM SÃO PAULO
  P28 Receber e conferir .................... Estoki
  P29–P30 Triagem e armazenagem ............. Estoki
  P31–P32 Gravar (interna) .................. Fast
  P32b Gravação terceirizada ................ Supply + Loggi/Lalamove
  P33 Manusear e embalar .................... Fast
  P34 Pedido completo e romaneio ............ Estoki
        │
FASE 6 — FATURAR E EXPEDIR
  P35 Cotar frete final ..................... Loggi
  P36 Faturar: nota e boleto (3ª liberação) . Finance
  P37 Despachar ............................. Estoki + Loggi
  P38–P39 Rastrear e entregar ............... Loggi / Lalamove
        │
FASE 7 — DEPOIS DA ENTREGA
  P40 Cobrar e dar baixa .................... Finance (+ Zapp)
  P41 Pagar frete e conciliar ............... Loggi → Finance
  P42–P43 Pós-venda e ocorrências ........... Champions
  P44 Comissão .............................. Champions → Finance
  P45 Recompra e carteira ................... Singu + Champions

Em todos os passos, o sistema que trabalha devolve o status ao Champions.
```

## 1.3 Os sistemas e o papel de cada um (resumo)

Fonte do papel: arquitetura aprovada pelo dono em 25/11/2026 e decisões do dono (DD-03 de 06/12 e as plano-Dnn citadas). **Marcados com \*:** papel tirado do dossiê; o dono ainda não confirmou.

| Camada | Sistema | Papel (ALVO) | Departamento dono | Quem usa no dia a dia |
|---|---|---|---|---|
| **Centro** | **Promo Champions V2.1** | Dono do pedido: pipeline, envio do orçamento, follow-up, aprovação por e-mail, conversão em pedido, acompanhamento de todas as etapas, pós-venda, metas, ranking e gamificação de vendas (plano-D24), comissão, histórico de vendas | Comercial | Closers, SDR, Coordenação comercial, Diretoria |
| Dados mestres | **Promo Gifts V4** | Dono de produtos e de **como cada produto pode ser personalizado** (técnicas, locais, cores, preços de gravação); monta o orçamento | Produtos | Closers (orçamento), time de Produtos/Compras (cadastro) |
| Dados mestres | **SINGU V2** | Dono de **clientes, fornecedores e transportadoras** (empresas e contatos, telefones, WhatsApp, e-mail, carteira por vendedor, enriquecimento). Transportadoras no Singu: **CONFLITO NAS DECISÕES DO DONO** — a DD-03 (06/12) põe no Singu; o plano-D34 (26/11) punha no Loggi (Parte 10) | Comercial – Inteligência de Dados | Inteligência de Dados, SDR, Closers, Compras, Logística (consulta) |
| Dados mestres | **Departamento Pessoal V3** | Dono de **colaboradores, cargos e departamentos**; admissão, ponto, folha, férias, desligamento, recrutamento; absorve o People Hub e o My Place sem perder nada (plano-D25, plano-D26, RN-31); dá e tira o acesso a todos os sistemas (plano-D36) | DP / RH | DP, RH, gestores |
| Plataforma | **Fator X V2** | Fábrica de **agentes de IA** de todos os sistemas (criar, gerenciar, treinar) e serviço central de IA (plano-D22, plano-D27, RN-29) | TI | TI, dono |
| Comunicação | **Zapp Web V2** | **Toda** a comunicação por WhatsApp e chat com clientes, fornecedores, transportadoras e **comunicação interna**, humana ou automática; um número por vendedor (plano-D7); tela ajustada a cada departamento (RN-30). E-mail: ver conflito na regra 3 de 1.1 | Comercial / todos | Todos |
| Comunicação | **Hello V3** | Telefonia (ligações, discador, gravação), lendo telefones do Singu (plano-D8) | Comercial | SDR, Closers |
| Comunicação | **Fuxico V2** | Lê o Gmail e entrega informações aos sistemas (Champions, Supply etc.) (DD-03). **CONFLITO NAS DECISÕES DO DONO** com o plano-D8, que punha o e-mail no Zapp (Parte 10) | Comercial | Closers, Compras |
| Captação | **Promo Lux V2** | Encontra empresas e contatos que se encaixam no ICP e **cadastra no Singu**; operado só pela coordenação comercial e pela inteligência comercial — o vendedor não entra no Lux (RN-27) | Comercial – Inteligência de Dados | Inteligência de Dados, LDR |
| Captação | Sales Machine V1 | Prospecção; será **portado para dentro do Champions** (plano-D21; DD-05) | Comercial | SDR |
| Operação | **Promo Design V2** | Criação de **mockup/arte** (pré-venda) e **fechamento de O.S.** (pós-venda) | Artes | Coordenação de Criação, Designers, Arte-finalistas |
| Operação | **Promo Finance V2** | Análise de crédito, contas a pagar (autoriza e paga o fornecedor — plano-D1), contas a receber, NF, boleto, cobrança, conciliação, controladoria, tributário; patrimônio, suprimentos internos e assinaturas (RN-32) | Financeiro | Diretoria Financeira, Faturamento, Contas a Pagar/Receber, Controladoria |
| Operação | **Promo Supply V2** | Compras: cotação, seleção de fornecedor, ordem de compra, acompanhamento de produção no fornecedor, homologação, gravação terceirizada, liberação para coleta | Compras | Coordenação e Analistas de Compras |
| Operação | **Loggi Flow V2** | Logística: decide o modal, cota frete (entrada e saída), coleta no fornecedor, despacho, rastreio, comprovante de entrega; aciona o Lalamove (plano-D2) | Logística | Coordenação de Logística, Compras-Logística, Expedição |
| Operação | **Lalamove V2** | Executa as corridas urbanas em SP (coleta em fornecedor/gravadora e entregas rápidas), acionadas pelo Loggi (plano-D2) | Logística | Logística |
| Operação | **Estoki V2** | Recebimento físico, conferência, triagem/controle de qualidade, armazenagem endereçada, reserva por pedido, conferência final, romaneio e expedição física (plano-D5) | Estoque e Triagem; Expedição – Entrada; Expedição – Saída (SP) | Expedição Entrada/Saída, Triagem, Estoquista |
| Operação | **Fast Gravações V2** | Gravação (fila por técnica/estúdio/máquina, peça piloto só quando o cliente pede — RN-12 —, perdas) e **manuseio/embalagem** (plano-D32) | Gravação / Manuseio (SP) | Coordenação, técnicos e auxiliares |
| Pessoas | Task Gifts V2 | Tarefas ligadas aos colaboradores do DP (DD-03); a gamificação de **vendas** fica no Champions (plano-D24) | Gestão | Todos |
| Pessoas | Visão V2 | Videomonitoramento com IA (câmeras, reconhecimento facial, EPI) usando as pessoas do DP (ALVO, DD-03; hoje não lê o DP) | TI / Direção | TI, Direção |
| Pessoas | Sentinela V2 | Monitoramento de estações e celulares de colaboradores, ligado ao DP (DD-03) | TI / Direção | TI, Direção |
| Pessoas | Match \* | Recrutamento (pendente: Match ou módulo do DP V3 — DD-09) | RH | RH |
| Pessoas | Multiplixe V2 \* | Treinamento interno (cursos, playbooks, gamificação) | RH | Todos |
| Sites do cliente | Promo Brindes V1 · Promo Brindes Premium V1 · Brindes Sicoob V2 | Vitrines e portais que o **cliente** acessa: catálogo (do Gifts), pedido de orçamento, área do cliente (DD-04). **Atenção:** o Brindes Sicoob V2 já faz orçamento, pedido, aprovação, arte, cobrança e envio por conta própria, sem falar com o Champions — é o maior pedido paralelo fora do centro (DD-19, pendente) | Marketing / Comercial | Clientes (o Sicoob também é usado pelo vendedor) |
| Em uso hoje, a substituir | Painel Financeiro, Painel Compras, Painel Cotações e Fechamento Artes (painéis da VPS) | É onde a nota fiscal, os pagamentos, as cotações e o fechamento de O.S. acontecem hoje. O dono mandou absorver as regras deles nos sistemas novos e depois desligá-los (plano-D30); só os títulos em aberto migram (plano-D31) | Financeiro, Compras, Artes | Equipes atuais |
| Fora do fluxo do pedido | Brindes Web V1 (BrindesHub), Promo Hub \*, Tributus (virou módulo do Finance), Cérebro, hermes-promo, People Hub / My Place (entram no DP — plano-D25, plano-D26) | Ver Parte 6 | — | — |
| Sem ficha neste manual | Zapp Web V3 (o V2 é o definitivo; o V3 é congelado e aposentado depois do porte das melhorias — plano-D20), Evolution_Api_Stack (servidor de WhatsApp; no ALVO só o Zapp fala com ele), Singu V1, promo-site-porto | Papel resumido aqui; demais detalhes NÃO VERIFICADO | — | — |

## 1.4 Os 10 achados que mais importam (resumo executivo)

1. **[DEFEITO] O orçamento sai do Gifts, mas não chega ao vendedor no Champions.** A ponte envia ao banco antigo do Champions (`Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16`) e, mesmo no banco certo, leva só o cabeçalho (sem itens, técnica, cores, arquivos) para uma tabela que só aparece numa tela de administrador.
2. **[A CONSTRUIR] As etapas do pedido não voltam para o Champions.** Ele mostra Criado → Confirmado → Em preparação → Enviado → Entregue, mas nenhum sistema grava além de "Confirmado" e dos eventos de crédito.
3. **Nenhuma integração foi exercitada de ponta a ponta, na ida e na volta.** A mais adiantada é o crédito Champions ⇄ Finance **[PARCIAL]**: ida construída e exercitada em teste; volta construída e nunca testada. O item vai do Champions ao Supply sem valor e sem volta, e a O.S. pronta do Design cria ordem no Fast sem o arquivo (detalhe na nota do mapa, 1.2).
4. **[A CONSTRUIR] Nenhum sistema consegue mandar mensagem pelo Zapp:** a porta de entrada para outros sistemas (API pública) está desligada e o Zapp só aceita envio de uma pessoa logada nele. Enquanto isso, **pelo menos 9 sistemas** têm código para mandar WhatsApp direto pela Evolution, sem o Zapp (Singu, Champions, Fator X, DP, Sentinela, Visão, Loggi, Lalamove como reserva e Match); o site Promo Brindes V1 tem envio pela API oficial da Meta pronto e desligado; e 4 automações de alerta do n8n também mandam direto (Parte 2.3; Parte 7 §5).
5. **Cadastros duplicados e escrita fora do dono:** Champions tem tabela própria de clientes; Zapp tem contatos próprios; Estoki digita fornecedor e cliente em texto livre; Supply tem fornecedores próprios; Task Gifts, Sentinela, Visão, Hello, Zapp e Fuxico têm cadastro próprio de pessoas; o DP V3 ainda não tem a lista oficial de departamentos e cargos carregada. Além disso, **quatro sistemas conseguem gravar ou copiar direto nos bancos dos donos** — o DataHub do Fator X, as pontes do Gifts e do portal Sicoob (no Singu) e o Sentinela (Singu, DP e Gifts, com a chave de administrador de cada um). (Parte 2.)
6. **[A CONSTRUIR] A operação física de SP (recebimento → triagem → gravação → manuseio → expedição) não tem ligação automática entre os passos**, nem no Bitrix. No Estoki, aprovar a triagem ainda não avisa ninguém; no Fast, a ordem pode entrar na fila antes de o material chegar.
7. **NF e boleto reais saem hoje do Painel Financeiro da VPS + n8n + Bling.** No Finance V2, a emissão de NF está **[PARCIAL]**: a tela existe, mas está desligada de propósito até a homologação com a SEFAZ (`Promo_Finance_V2/src/components/nfe/NovaNFeForm.tsx:219`). O boleto Asaas está **[CONSTRUÍDO, SEM TESTE]**: aponta para o Asaas de produção, atrás de um interruptor, e nunca foi configurado.
8. **[A CONSTRUIR] Loggi Flow V2 e Lalamove V2 ainda não se falam**, e nenhum dos dois tem ligação com o Estoki ou o Champions. O Loggi tem uma integração própria com a Lalamove, que duplica o Lalamove V2. O Lalamove V2 já foi exercitado em teste (50 pedidos de 29/07 a 27/08/2026). Na implantação, o frete continua no Bitrix + n8n + planilha.
9. **12 sistemas ainda têm alguma ligação com o Bitrix24:** 10 com funções próprias (Champions, Gifts, Singu, Lux, Zapp, Finance, Fast, Loggi, Lalamove, DP), o Fuxico (escreve no Bitrix ao criar lead) e o Design (via n8n). O Hello só lê contatos. O portal Sicoob parou de chamar o Bitrix na tela em 28/11, mas as funções continuam publicadas. Quais ainda gravam dados no dia a dia: NÃO VERIFICADO; pela leitura do código, Champions, Gifts e Fuxico gravam. Isso contraria a aposentadoria do Bitrix (plano-D9) e cria risco de dado duplicado.
10. **[A CONSTRUIR] Não existe painel de diretoria** em nenhum sistema (o Visão V2 é videomonitoramento, não BI). Onde ele fica é decisão do dono (DD-08, pendente).

A Parte 9 transforma isso num plano de conexão em ondas.


---

# PARTE 2 — FONTES DA VERDADE: DE ONDE VEM CADA INFORMAÇÃO (SEM DUPLICAR)

**Regra do dono (06/12/2026, DD-03): nenhuma informação pode existir em dois bancos.** Cada dado tem um único sistema dono. Os outros sistemas **leem** do dono (por API ou por espelho somente leitura atualizado por evento) e guardam apenas a **chave** do dono. Quem precisa corrigir um dado corrige **no dono**. O CNPJ é a chave que liga os cadastros entre sistemas (plano-D34).

Detalhe completo, tabela por tabela, com evidência: [`anexos/AUDITORIA-DUPLICACAO-DADOS.md`](anexos/AUDITORIA-DUPLICACAO-DADOS.md) (auditoria do código de 23 sistemas e 2 sites; números por sistema no anexo).

## 2.1 Os donos dos dados mestres

Quando o dono ainda não decidiu, a linha diz "recomendação" e vale até a decisão (Parte 10).

| Informação | Dono (único banco) | Quem lê | O que os outros podem guardar |
|---|---|---|---|
| **Produtos** (cadastro, variantes/cores, SKU, fotos, fornecedores do produto, preço de custo) e **como podem ser personalizados** (técnicas, áreas/locais, nº de cores, tamanho máximo, preço de gravação, quantidade mínima por técnica) | **Promo Gifts V4** (plano-D34) | Champions, Design, Supply, Estoki, Fast, Zapp (cartão de produto), Singu, sites | `gifts_produto_id`, `gifts_variante_id`/SKU, `gifts_tecnica_id` + "fotografia" dos valores no momento do orçamento/pedido (preço e especificação congelados são dado do documento, não cadastro) |
| **Colaboradores** da Promo Brindes, **cargos**, **departamentos**, polo, líder direto, trajetória | **Departamento Pessoal V3** (o People Hub e o My Place entram nele sem perder nada — plano-D25, plano-D26, RN-31) | Todos os sistemas (quem é a pessoa e se está ativa); Task Gifts, Visão, Sentinela de forma intensa | `dp_colaborador_id`, `dp_cargo_id`, `dp_departamento_id` |
| **Identidade e acesso** (quem é a pessoa no login, cargo para permissão, ativo/desligado) | **DP V3** diz quem existe, com que cargo e se está ativo; o login é a conta Google Workspace da empresa em todos os sistemas (plano-D36); cada sistema guarda só o **papel local** (o que a pessoa pode fazer nele), mapeado a partir do cargo | Todos | `dp_colaborador_id` + e-mail corporativo. Desligou no DP → o acesso é revogado em todos os sistemas no mesmo evento (plano-D36) |
| **Clientes** — empresas e contatos (CNPJ, IE, endereços de faturamento e entrega, telefones, WhatsApp, e-mail, carteira/vendedor) | **SINGU V2** | Champions, Gifts, Finance, Design, Estoki, Loggi, Lalamove, Zapp, Hello, sites | `singu_empresa_id`, `singu_contato_id`, `singu_endereco_id`. **Modo fiscal padrão do cliente: CONFLITO NAS DECISÕES DO DONO** — o plano-D16 manda guardar um padrão por cliente no Singu; a RN-18 diz que o vendedor escolhe no pedido, sem padrão (Parte 10) |
| **Fornecedores** — empresas e contatos | **SINGU V2** (plano-D34; DD-03) | Supply, Gifts (fornecedor do produto), Finance (pagamento), Loggi (coleta), Estoki (recebimento), Zapp | `singu_fornecedor_id` (= empresa com papel fornecedor) + dados de domínio local (condições comerciais, credenciais de API do fornecedor ficam no sistema que integra). A homologação é processo do Supply, que grava o resultado no Singu (plano-D34) |
| **Transportadoras** — empresas e contatos | **SINGU V2** (DD-03). **CONFLITO NAS DECISÕES DO DONO:** o plano-D34 (26/11) punha as transportadoras no Loggi; a DD-03 (06/12) põe no Singu (Parte 10) | Loggi, Lalamove, Estoki, Supply, Finance | `singu_transportadora_id` + dados de domínio local (rotas, tabelas de frete, credenciais de API ficam no Loggi). Motoristas das corridas urbanas: dono = Lalamove (plano-D34) |
| **Agentes de IA** (prompts, versões, base de conhecimento, modelos, treino) e cota de uso de IA por usuário | **Fator X V2** (plano-D22, plano-D27, RN-28, RN-29) | Todos os sistemas que usam IA | `fatorx_agente_id` (o sistema chama o Fator X para executar) |
| **Comunicação por WhatsApp e chat** — conversas e mensagens internas, automáticas e com clientes, fornecedores e transportadoras | **Zapp Web V2** (DD-03; plano-D7: um número por vendedor) | Todos (enviam pela API do Zapp; leem o histórico) | `zapp_conversa_id`, `zapp_mensagem_id`, `zapp_contato_id` |
| **Voz** (ligações, gravações) | **Hello V3** (plano-D8) | Singu, Champions | `hello_ligacao_id` |
| **E-mail (Gmail)** | **CONFLITO NAS DECISÕES DO DONO:** o plano-D8 (26/11) põe o e-mail no **Zapp**; a DD-03 (06/12) põe o **Fuxico** ligando o Gmail ao Champions e ao Supply (e a recomendação da DD-15 dá ao Fuxico o rastreio de e-mail) (Parte 10) | Singu, Champions, Supply | `fuxico_email_id` ou o id do Zapp, conforme a decisão |
| **Empresas do grupo** (CNPJs emissores, certificado digital, regime, natureza/CFOP por modo fiscal e estado) | **Promo Finance V2** (plano-D18: 3 empresas, tabela `empresas` no Finance; razão social conforme o cadastro oficial) | DP, Champions, Supply, Loggi | `finance_empresa_id` |
| **Contas bancárias da empresa e formas de pagamento** | **Promo Finance V2** (recomendação) | Champions (condição de venda), Supply | `finance_conta_bancaria_id`, código da forma de pagamento |
| **Centro de custo e plano de contas** | **Promo Finance V2** (recomendação; hoje há cópias no DP, Supply e Sicoob — decisão do dono) | DP (folha), Supply (compras), Sicoob | `finance_centro_custo_id`, `finance_conta_contabil_id` |
| **Regras fiscais** (NCM, classificação tributária, substituição tributária) | **Promo Finance V2**, módulo Tributário, para a regra (recomendação); o **Gifts** guarda o NCM de cada produto | Gifts, Supply, Champions | código NCM no produto (Gifts); a regra só no Finance |
| **Metas comerciais, ranking e regras de comissão** | **Promo Champions V2.1** (arquitetura aprovada em 25/11; base da comissão e momento em que conta: RN-01, RN-02, RN-25; percentuais ainda pendentes: plano-D41) | Singu, Finance (paga a comissão), Visão | `champions_meta_id`; o Finance paga pelo valor que o Champions apurou |
| **Feriados e dias úteis** (prazos de pedido, SLA, ponto) | **Promo Champions V2.1** (plano de 26/11: tabela `calendario_util`, onde o dono cadastra pontes e feriados locais; os outros sistemas recebem a atualização) | Todos que calculam prazo, inclusive o ponto do DP | nada além da cópia recebida por evento |
| **Logo, cores e manual de marca do cliente** | **SINGU**, no cadastro da empresa (Pantone oficial, logos aprovados, manual de marca), acessível a todos que precisam (DD-38, decisão do dono de 06/12/2026) | Gifts (mockup), Zapp, Champions | `design_marca_id` + `singu_empresa_id` |
| **Arquivos** (artes, mockups, NF em PDF, fotos de produção, mídia do WhatsApp) | O dono do **documento** guarda o arquivo no próprio armazenamento (recomendação) | — | o link/id do arquivo + o sistema dono; nunca uma cópia nem o arquivo dentro do banco |
| **Tabela de frete e regras de escolha de transportadora** | **Loggi Flow V2** (o Loggi decide e cota — plano-D2) | Champions, Gifts (cotação no orçamento), Lalamove | `loggi_tabela_frete_id` |
| **Patrimônio** (máquinas, equipamentos, celulares e chips, móveis), suprimentos internos e assinaturas | **Promo Finance V2** (RN-32) | Fast (lê as máquinas), DP (responsável e termo) | id do bem no Finance |

> **Números de produto não batem porque contam coisas diferentes:** o Gifts (dono) tem cerca de 8,5 mil produtos em cerca de 26,7 mil variações (cor/tamanho); o Estoki tem 20.877 registros próprios e o Singu 7.974. Os do Estoki e do Singu são cópias, que deixam de existir quando esses sistemas passarem a ler do Gifts.

## 2.2 Os donos dos documentos do pedido (dados transacionais)

| Documento | Dono | Chave universal | Onde está duplicado hoje |
|---|---|---|---|
| Orçamento | **Gifts** gera; Champions acompanha | `gifts_orcamento_id` | Champions `quotes`/`quotes_inbound` (espelho), Singu `proposals`, Sicoob `quotes`, Lux `deals` |
| **Pedido** (e itens) | **Champions** | `champions_pedido_id`, `champions_item_id` | Gifts `orders`, Estoki `orders` (pedido de venda local), Sicoob `sicoob_orders`; pipelines paralelos em Singu, Zapp, Fator X, Hello, Lux — **CRÍTICO** |
| Análise de crédito | **Finance** | `finance_analise_id` | Champions guarda só o status (correto) |
| O.S. (mockup e fechamento) | **Design** | `design_os_id` | A O.S. não guarda o pedido do Champions — **ALTO** |
| Pedido de compra | **Supply** | `supply_pedido_compra_id` | Finance `pedidos_compra`, Estoki `purchase_orders`, Champions `supplier_orders` — **ALTO** |
| Título (receber/pagar), boleto, NF | **Finance** | `finance_titulo_id`, `finance_nf_id` | Sicoob (pagamentos/notas próprios), Estoki `nfe_documents`, Supply `fiscal_documents`; título liga ao pedido pelo **número do negócio no Bitrix**, e não tem nenhuma coluna de pedido do Champions — **CRÍTICO**. O mesmo título aponta para 4 cadastros que até a versão 1.0 não tinham dono: empresa emissora, conta bancária, centro de custo e plano de contas (agora na 2.1) |
| Recebimento e triagem | **Estoki** | `estoki_recebimento_id` | Supply `receiving_checklists`, Loggi `coletas.qtd_recebida` |
| Ordem de gravação e de manuseio | **Fast** | `fast_ordem_id` | — |
| Coleta, entrega, rastreio | **Loggi** (Lalamove para corridas urbanas) | `loggi_coleta_id`, `loggi_entrega_id`, `lalamove_corrida_id` | Estoki `shipments`/`romaneios`, Fast `shipments`, Sicoob `sicoob_order_shipments` |
| Conversa / ticket | **Zapp** | `zapp_conversa_id` | Champions, Singu, Hello, Fator X, Finance têm conversas próprias |

## 2.3 Situação hoje: onde a regra é quebrada (resumo da auditoria)

| Dado | Cadastros paralelos (duplicados) encontrados no código | Gravidade |
|---|---|---|
| **Clientes** | Champions `clients` (identifica o cliente pelo **e-mail e, sem e-mail, pelo telefone**; se não acha, cria um cliente novo sem empresa; o id do Singu que chega com o orçamento fica só no registro de entrada e não vai para o cliente nem para o pedido); Finance `clientes` (crédito e cobrança sobre cadastro próprio); Loggi `clientes`; Estoki `clientes`; Design `clients`/`client_contacts`; Lux `companies`/`stakeholders` (não envia ao Singu); Hello `contacts` (vêm do **Bitrix**, não do Singu); Zapp `contacts` (nascem do número de quem escreve, quase todos marcados como cliente); Fuxico `contact_scores` (contatos por e-mail); Fator X `crm_companies`; Fast e Lalamove em texto livre. Dentro do próprio Singu sobra só a tabela morta `clients` — a `customers` **não** é duplicação: é a carteira da empresa (vendedor, SDR, ativação) | **CRÍTICA** |
| **Fornecedores** | 6 cadastros: Gifts `suppliers`, Supply `fornecedores`, Finance `fornecedores`, Champions `suppliers`, Loggi `fornecedores`, Estoki `suppliers`. O Singu (dono) já cadastra e filtra fornecedores como empresas marcadas (aba "Classificação" do cadastro de empresa), mas **não tem a ficha própria** deles (homologação, nota, prazos, dados bancários, condição de pagamento, endereço de coleta), e a lista `/parceiros` só abre para administrador. Essa ficha precisa existir antes de receber os cadastros dos outros sistemas | **ALTA** |
| **Transportadoras** | Loggi `transportadoras` (cadastro completo), Fast `shipping_providers`, Estoki/Supply/Sicoob em texto. O Singu já marca transportadoras como empresas, mas **não tem a ficha própria** (cobertura de estados, homologação, nota). Quem é o dono ainda tem conflito nas decisões do dono (2.1) | **ALTA** |
| **Produtos e personalização** | Champions `products` (supõe id igual ao do Gifts), Design `catalog_products`, Supply `produtos`, Estoki `produtos` (espelho por SKU, mas editável), Fast `techniques` próprias; o Zapp tem a tabela `products` sem cadastro (só é lida); no Gifts há **duas** tabelas de técnica e nenhum código de técnica utilizável pelos outros | **ALTA** |
| **Colaboradores/cargos** | Task Gifts (`profiles`, `departments`, `positions`), Sentinela (`employees`, `departments`), People Hub (RH completo paralelo), Visão (perfil local), Hello (departamentos do Bitrix), Zapp, Champions (`salespeople`), Finance (`vendedores`), Singu (`users`). Nenhum sistema guarda `dp_colaborador_id` no perfil de login. **Exceção (06/12):** o Sentinela criou espelhos só de leitura de Singu, DP e Gifts, mas com a chave de administrador de cada dono e por cópia total agendada (ver "Escrita e cópia fora do dono", abaixo). O DP V3 ainda não tem a lista oficial de departamentos e cargos carregada (hoje, dados de demonstração) e é alimentado pelo Bitrix | **CRÍTICA** |
| **Agentes de IA** | Fora o Sales Machine, nenhum sistema usa o Fator X. **126 funções** chamam a IA direto e **216** contando as que passam por um módulo comum de IA do próprio sistema (contagem de 06/12, critério no anexo). Maiores: Champions 47, Singu 33, Hello 22, Finance 18, Gifts 17, Sicoob 17. **Atalho:** em Champions, Gifts, Sicoob, Supply, Design, DP e Visão a IA já passa por um único módulo; trocar esse módulo pelo Fator X migra 105 funções de uma vez | **ALTA** |
| **Comunicação** | **Pelo menos 9 sistemas têm código para mandar WhatsApp sem o Zapp:** Singu, Champions, Fator X, DP, Sentinela, Visão, Loggi e Match, mais o Lalamove como reserva. O site Promo Brindes V1 tem envio pela API oficial da Meta pronto no código, porém desligado. **4 automações do n8n** de alerta (QR, QA de imagens, saúde do Zapp e da infraestrutura) mandam WhatsApp direto pela Evolution. Os comunicados internos do DP saem fora do Zapp. O Finance recebe WhatsApp por entrada própria. O canal do Lalamove para o Zapp está pronto no código, mas não funciona porque o Zapp ainda não tem a porta de entrada para outros sistemas | **ALTA** |
| **Dados mestres que não tinham dono (até a versão 1.0)** | Centro de custo em 4 cópias (DP, Finance, Supply, Sicoob); plano de contas em 2 (DP, Finance); empresas do grupo em 2 (DP, Finance); NCM e regras fiscais em 3 (Gifts, Finance, Supply); metas comerciais em 6 ou mais (Champions, Gifts, Singu, Lux, Sicoob, Finance); comissão em 2 (Champions, Singu); feriados em 4 (DP, Hello, People Hub, Gifts); logo e cores do cliente em 2 (Singu, Design); artes em 4 lugares (o Design guarda a arte **dentro do banco**, em `art_file_data_url`); tabela de frete em 2 (Loggi, Gifts). O dono de cada um está agora na 2.1 | **ALTA** |
| **Regras de negócio dos painéis da VPS** | Os painéis em uso hoje (Painel Financeiro, Painel Compras, Painel Cotações/Logístico e Fechamento Artes) guardam regras que Supply, Finance, Loggi e Design precisam reproduzir antes de substituí-los (plano-D30): aprovação de pedido pelo Financeiro, alteração de valor, liquidação e prorrogação de parcela, NF ligada a vários pedidos, NF de simples remessa ao aprovar o frete, critérios de entrega em risco, fechamento de O.S. por ordem de compra. Na troca, só os títulos em aberto migram (plano-D31) | **ALTA** |
| **Chave de ligação** | Hoje a chave universal **de fato** é o **ID do Bitrix24** (`bitrix_company_id`, `bitrix_deal_id`, `bitrix_user_id`…) em 10 sistemas. Quando o Bitrix sair, essas ligações somem | **CRÍTICA** |

**Escrita e cópia fora do dono (exceções graves à regra) — [DEFEITO], contra a regra do dono:**

1. O **DataHub do Fator X** tem telas para **editar, criar e apagar** cadastros nos bancos do Singu (clientes, fornecedores e transportadoras), do Gifts (produtos), de um RH antigo e de um banco antigo de WhatsApp (`Fator_X_V2/supabase/functions/datahub-query/index.ts:704,781,844,877`). Confere só se a pessoa está logada no Fator X, sem checar o cargo, e não registra quem alterou. Se a gravação chega de fato ao banco depende da chave guardada no Fator X: NÃO VERIFICADO (com a chave pública, os bancos recusam).
2. O **Gifts** guarda a **chave de administrador do Singu** e tem uma ponte (`crm-db-bridge`) que permite gravar, alterar e apagar empresas, contatos, endereços, fornecedores e transportadoras do Singu (`Promo_Gifts_V4/supabase/functions/crm-db-bridge/index.ts:715,748,769`). É protegida por cargo e por segunda verificação de login (MFA). Nenhuma tela do Gifts usa essa escrita hoje, mas a porta está aberta.
3. O **portal Brindes Sicoob V2** também pode gravar, alterar e apagar empresas, contatos, fornecedores e transportadoras direto no banco do Singu, para usuários com papel admin ou dev (`Brindes_Sicoob_V2/supabase/functions/crm-db-bridge/index.ts:267-270,1280`; `_shared/portal-access-policy.ts:6,148-153`).
4. O **Sentinela** (desde 06/12) copia Singu, DP e Gifts usando a **chave de administrador de cada um** (`Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41`), copiando a tabela inteira por agendamento, não por evento. A cópia do Singu pede colunas que não existem em `companies` e não pagina (cada consulta devolve no máximo 1.000 linhas); pelo código, ela falha (não executado).

**Ação imediata (Onda 0):** o DataHub e as pontes do Gifts e do Sicoob passam a só ler (DataHub vira consulta + botão "abrir no dono"); cada sistema troca a chave de administrador do outro por uma credencial só de leitura.

**Já seguem o desenho certo no código (servem de modelo):** o site Promo Brindes V1 lendo o catálogo do Gifts por views; o espelho de produtos do Estoki por SKU (falta torná-lo só leitura); o mapa `entity_map.singu_id` do Sales Machine; o vínculo `crm_contact_links` do Zapp com o Singu **[CONSTRUÍDO, SEM TESTE]** — a tabela está vazia e o envio ao Singu depende dos 2 segredos da DD-23; o `pim_product_id` (id do Gifts) nas solicitações do Supply; o canal `channels/zapp.ts` do Lalamove **[CONSTRUÍDO, SEM TESTE]** — pronto, mas o Zapp ainda não tem a porta de entrada para sistemas; as filas de eventos com assinatura do Champions, do Design, do Gifts e do Supply; o contrato versionado do Finance (`_shared/versioned-contract.ts`).

## 2.4 Como um sistema deve ler do dono (padrão único)

1. **Chave lógica, não cópia.** Guardar só o id do dono (`singu_empresa_id`, `gifts_produto_id`, `dp_colaborador_id`…), com índice. Não existe ligação física entre bancos (são projetos Supabase diferentes); a validação é pela API do dono.
2. **Leitura pela API do dono.** Cada dono publica uma função de leitura (busca por CNPJ, telefone, e-mail, SKU…) para as telas "Selecionar do Singu", "Selecionar produto do Gifts", "Selecionar colaborador do DP". O consumidor se identifica com **credencial própria e só de leitura** (uma por sistema, trocável). **Nenhum sistema guarda a chave de administrador de outro.** Hoje isso é violado por Gifts → Singu, Sicoob → Singu, Sentinela → Singu/DP/Gifts e Fator X (2.3).
3. **Espelho somente leitura**, quando a leitura precisa ser rápida ou continuar com o dono fora do ar. O espelho é alimentado **só por evento do dono** (fila de eventos → aviso assinado, no formato do contrato de integração aprovado em 26/11), já usado no Champions, Design, Gifts e Supply. **Pré-requisito: Singu e DP ainda não têm fila de eventos nem API de leitura, e o Gifts não publica evento de produto. Isso é trabalho da Onda 0.** Regras do espelho:
   - cada evento tem número único e versão (data de alteração); o espelho ignora evento repetido ou mais velho;
   - fusão e exclusão também são eventos ("empresa X virou Y", "contato apagado ou anonimizado pela LGPD"); o pedido do titular dos dados entra pelo Singu, que avisa os outros (plano de 26/11);
   - toda noite, uma conferência compara contagem e amostra com o dono e corrige a diferença;
   - o espelho só guarda os campos de que o sistema precisa (nada de CPF ou telefone se não usa);
   - mudança de campo no dono só com aviso de versão do contrato (padrão `versioned-contract` do Finance).
4. **Dono fora do ar:** quem tem espelho segue lendo dele, com aviso "dados de HH:MM". Quem não tem mostra o id e o texto congelado do documento e bloqueia **cadastro novo**, mas não bloqueia a operação do pedido. Usar um disjuntor (como o da ponte do Gifts) para não derrubar o sistema que consulta.
5. **Fotografia do documento:** orçamento, pedido, O.S. e NF guardam os valores **do momento** (preço, especificação, endereço). Isso não é duplicação de cadastro; é o registro histórico do documento.
6. **Totais e indicadores** (total comprado, última compra, ticket médio) não são cadastro: o dono do documento (Champions) publica o evento e o Singu só recalcula. Ninguém digita esses campos (hoje o Singu os guarda na carteira, `customers`, alimentados por outro caminho).
7. **Correção sempre no dono:** botão "abrir no Singu/Gifts/DP" em vez de formulário local.
8. **Arquivos** ficam no armazenamento do dono do documento. Os outros guardam o link. Nunca arquivo dentro de coluna do banco (hoje o Design guarda arte em `art_file_data_url`).
9. **O ID do Bitrix** é usado só como ponte de reconciliação na migração e depois congelado.

## 2.5 Identificadores universais

| Identificador | Dono | Deve aparecer em |
|---|---|---|
| `singu_empresa_id` / `singu_contato_id` | Singu | Champions, Gifts, Finance, Design, Estoki, Fast, Loggi, Lalamove, Zapp, Hello, Lux, Fator X, Sicoob, sites |
| `singu_endereco_id` (endereço de entrega e de faturamento) | Singu | Champions, Loggi, Lalamove, Estoki, Finance (NF) |
| `singu_fornecedor_id` / `singu_transportadora_id` | Singu (empresa com papel) | Gifts, Supply, Finance, Loggi, Estoki, Fast, Champions |
| `gifts_produto_id` / `gifts_variante_id` / `gifts_tecnica_id` / `gifts_orcamento_id` | Gifts | Champions, Design, Supply, Estoki, Fast, Zapp, Singu, Finance (fiscal por produto) |
| `gifts_area_id` (local de gravação no produto) | Gifts | Design, Fast, Champions |
| `champions_pedido_id` / `champions_item_id` | Champions | Design, Supply, Finance, Estoki, Fast, Loggi, Lalamove, Singu, Sicoob, Gifts |
| `design_os_id` | Design | Supply, Fast, Estoki, Champions |
| `supply_pedido_compra_id` | Supply | Finance, Estoki, Loggi |
| `finance_titulo_id` / `finance_nf_id` | Finance | Champions, Loggi, Estoki |
| `finance_empresa_id` (empresa emissora) | Finance (plano-D18) | Champions, Supply, DP, Loggi |
| `finance_centro_custo_id` / `finance_conta_contabil_id` | Finance | Supply, DP, Sicoob |
| `loggi_coleta_id` / `loggi_entrega_id` | Loggi | Champions, Estoki, Fast |
| `fast_ordem_id` | Fast | Design, Estoki, Champions |
| `dp_colaborador_id` / `dp_cargo_id` / `dp_departamento_id` | DP V3 | Perfil de login de **todos** os sistemas; Singu `customers` (vendedor e SDR da carteira, no lugar dos campos de nome e id próprios) |
| `fatorx_agente_id` | Fator X | Toda função que usa IA |
| `zapp_conversa_id` / `zapp_mensagem_id` | Zapp | Champions, Finance, Supply, DP, Loggi, Lalamove, Singu |
| `zapp_contato_id` | Zapp | Singu (vínculo do contato) |
| `hello_ligacao_id` / `fuxico_email_id` | Hello / Fuxico (e-mail: ver conflito em 2.1) | Singu, Champions |

> No contrato de eventos aprovado em 26/11, os mesmos ids aparecem com nomes curtos (`order_id`, `order_item_id`, `quote_number` = ORC-…, `cliente_id` + `cnpj`). A regra do contrato vale para todos: **um evento sobre um item leva sempre o pedido e o item**, mais o id do próprio documento.

## 2.6 Plano para eliminar a duplicação sem perder nada (resumo)

Nada é apagado: o cadastro paralelo é casado com o dono, migrado, lido do dono, bloqueado para escrita e só então **arquivado** (renomeado com data), nunca excluído.

| Onda | O que acontece | Exemplo |
|---|---|---|
| **0 — Decisões e contratos** | Decisões do dono (Parte 10). O Singu arquiva a tabela morta `clients` e **mantém** `customers` (carteira), `suppliers` e `carriers` como papéis da empresa (`abm_accounts` e `workspace_accounts`: conferir o uso antes de decidir). O Singu ganha a **ficha** de fornecedor e de transportadora. Singu e DP ganham **API de leitura e fila de eventos**; o Gifts passa a publicar eventos de produto e de técnica e elege uma tabela de técnica. O **DataHub do Fator X e as pontes do Gifts e do Sicoob passam a só ler**. Contratos de API de leitura de cada dono | API `singu/empresa`, `gifts/produto`, `dp/colaborador`, `zapp/enviar`, `fatorx/executar` |
| **0.5 — Credenciais** | Nenhum sistema guarda chave de administrador de outro; cada consumidor recebe credencial só de leitura (ou chama a API do dono) | Gifts, Sicoob, Sentinela e Fator X trocam a chave |
| **1 — Guardar a chave do dono** | Colunas novas (vazias) com a chave do dono em todas as tabelas paralelas. Casamento por **CNPJ completo**; havendo filiais, por **CNPJ-base + endereço**; depois ID Bitrix → e-mail → telefone → SKU. Empresas fundidas no Singu seguem o id que sobreviveu. O que não casar vai para revisão humana | Finance `clientes.singu_empresa_id` |
| **2 — Migrar para o dono** | Registros que só existem no paralelo são criados no dono pela API; o id volta | Fornecedores do Supply/Finance/Loggi criados no Singu |
| **3 — Trocar a leitura** | Telas passam a ler do dono; formulários viram "selecionar do dono" | Champions lê cliente do Singu e produto do Gifts |
| **4 — Bloquear escrita** | Tabela paralela vira espelho somente leitura; monitor de divergência por 30 dias | RLS só para o papel de sincronização (só funciona depois da Onda 0.5: a chave de administrador passa por cima dessa regra) |
| **5 — Arquivar** | Depois de conferir o conteúdo: antes de renomear, tirar do código toda leitura e escrita da tabela (conferido por busca) ou deixar uma view de compatibilidade; então renomear `_arquivo_<data>_…`, com backup | — |

Prioridade por risco ao dinheiro: **Finance** (clientes, fornecedores, título ligado ao Bitrix) → **Champions** (clientes por e-mail, produtos, vendedores) → **Supply** (fornecedores) → **Loggi** (clientes, fornecedores, transportadoras).


---

# PARTE 3 — A JORNADA DO PEDIDO (LINHA DO TEMPO MESTRE)

Esta é a linha do tempo completa de um pedido de brinde personalizado, do primeiro contato até a recompra. Cada passo diz: **quem faz** (departamento e cargo, polo), **em qual sistema**, **o que entra e o que sai** (evento entre sistemas), **o que o vendedor vê no Champions**, **que mensagem sai pelo Zapp**, **como era no Bitrix24** e **como está a construção hoje**.

**Como a Promo compra e vende.** A Promo não vende de estoque: compra sob demanda **depois** que o cliente aprova, e personaliza 100% do que vende (mais de 15 mil itens no catálogo, quase nenhum estoque próprio, muitos pedidos para eventos com prazo curto). Todo material passa pela Promo em SP: **não existe entrega direta do fornecedor ao cliente nem material fornecido pelo cliente** (plano-D19, 26/11/2026). Fonte: `Acervo-IA/conversas/claude/Ti01/2025-12/2025-12-02_automacoes-e-processos-para-bitrix24-na-promo-brindes_4ac7e703.md` linhas 15–17 e README do plano linha 253 (V5-09).

**Regras do dono que valem para toda a jornada.** As regras de negócio RN-01..RN-36 e as decisões plano-D1..plano-D60 que o dono respondeu em 25–26/11/2026 estão em `Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md` (§4, §4.1, §4.2, §5.3, §7, §7.1, §7.3). Quando esta Parte cita "(RN-xx)" ou "(plano-Dxx)", a regra vem de lá. Decisões desta versão do manual são **DD-xx** (Parte 10). Quando duas regras do dono se contradizem, o texto não escolhe: marca **"CONFLITO — ver Parte 10"**.

**Como ler a coluna "HOJE" (critério do dono, 06/12/2026).** Nenhum sistema está em produção; todos estão em implantação. Por isso a coluna HOJE avalia **construção**, não uso. Tabela vazia, "0 uso" ou dado de teste não são falha. Marcas: **[CONSTRUÍDO]** existe no código e já foi exercitado (teste, dado de teste ou execução registrada) · **[CONSTRUÍDO, SEM TESTE]** existe no código e nunca rodou de ponta a ponta · **[PARCIAL]** parte construída (diz o que falta) · **[A CONSTRUIR]** só no plano · **[DEFEITO]** construído, mas faz a coisa errada (diz o quê e onde). A marca no início da célula é a do passo; marcas dentro da célula são de partes dele. Contagens só aparecem como prova de exercício.

Fontes: arquitetura aprovada pelo dono (`Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`) e README do plano acima; decisões de 06/12/2026; dossiês `sistemas/*.md` (seção 7 de cada um); `anexos/BITRIX24-LINHA-DO-TEMPO.md` §3–§4; `anexos/ORGANOGRAMA.md` §4 e §7; processos do servidor (`Visão\Gestão`, `Promo Supply\01 - Ideias e Requisitos\Processo - Compras`, `Promo Design\02 - Planos e Análises\POPs_PROMO_BRINDES_Orcamentos_Artes.docx`, `Loggi Flow\02 - Planos e Análises\processos_logistica.pdf`, pipelines do Champions, Finance, Loggi e Fast em `\\192.168.1.200\Gestão\40 - SISTEMAS\`); validações V1 (comercial), V2 (operação), V5 (Acervo) e V6 (servidor, Bitrix e n8n ao vivo) de 06/12/2026 em `~/projetos/_tmp/claude/manual/validacao/`.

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
| **Fabricado personalizado** (já vem personalizado do fabricante) | boné bordado, camiseta estampada | **Design fecha a O.S. ANTES da compra** → compra com sinal de até 50% (RN-21) → **Compras acompanha a produção** (peça piloto só se o cliente pediu, RN-12) → coleta → triagem (confere contra a O.S.) → **saldo ao fornecedor só depois da triagem aprovada** (RN-21) → manuseio |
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
| 7 | Em produção no fornecedor / **Em separação no fornecedor** / Peça piloto em aprovação (só quando o cliente pediu, RN-12) / Atrasado | Supply (`compra.producao`, `compra.peca_piloto`, `compra.atraso`) |
| 8 | Liberado para coleta / Em transporte para a Promo | Supply / Loggi (`compra.coleta_autorizada`, `coleta.em_transito`) |
| 9 | Recebido / Em triagem / Triagem aprovada / Divergência | Estoki (`recebimento.conferido`, `triagem.ok`, `triagem.divergencia`) |
| 10 | **Armazenado aguardando gravação/manuseio** / **Transporte interno** | Estoki (`estoque.armazenado`, movimento de volume) |
| 11 | Aguardando gravação / Acerto aprovado / Em gravação / Gravado | Fast (`gravacao.agendada`, `gravacao.setup_aprovado`, `gravacao.iniciada`, `gravacao.concluida`) |
| 12 | **Gravação terceirizada** (enviado à gravadora / retornou) | Supply / Loggi (`gravacao_externa.enviada`, `coleta.realizada`) |
| 13 | Em manuseio / Embalado | Fast (`manuseio.iniciado`, `manuseio.concluido`) |
| 14 | Pedido completo — aguardando faturamento | Estoki (`pedido.completo`) |
| 15 | Faturado (documento fiscal de saída emitido) | Finance (`nf.autorizada`) |
| 16 | Despachado / Em trânsito / Risco de atraso / Atrasado | Loggi (`pedido.despachado`, `entrega.status`) |
| 17 | Entregue (com comprovante) | Loggi / Lalamove (`pedido.entregue`) |
| 18 | NF de venda e boleto enviados / Pago / Em atraso / Inadimplente | Finance (`nf.autorizada`, `boleto.emitido`, `titulo.pago`, `titulo.vencido`) |
| 19 | Pós-venda realizado / **Pendência ou troca** / Ocorrência aberta | Champions / Estoki (`posvenda.realizado`, `ocorrencia.aberta`) |

Os status em negrito já existiam no desenho do funil 1722 do Bitrix e faltavam na 1.0 (V6 B-06, `validacao/bx/stages*.txt`). **Atenção ao copiar o funil 42:** no Bitrix, "Em Transporte | Cliente" está marcada como fracasso e vem depois de "Pedido | Entregue"; no sistema novo a ordem certa é Em transporte → Entregue (V6 B-07).

Nomes de evento: esta Parte usa os nomes da malha da Parte 7. O catálogo do plano de 26/11 (§5.3) usa alguns nomes diferentes para o mesmo evento (ex.: `pedido.item.despachado` em vez de `pedido.item.criado`, `compra.criada`, `pagamento.pago`, `boleto.pago`, `recebimento.concluido`, `triagem.aprovada`); padronizar pelos nomes do §5.3 na implementação.

> HOJE: **[A CONSTRUIR]** o retorno de status ao Champions. O pedido tem só `pending → confirmed → preparing → shipped → delivered` (+ `cancelled`) e `credit_status`, e nenhum código grava `preparing`, `shipped` nem `delivered` (`Promo_Champions_V2.1/src/hooks/orders/useOrderTracking.ts:80,104`, `useOrder.ts:57` só leem). O Champions já tem filas de saída construídas (crédito, Supply e a fila genérica `webhook_outbox`, `supabase/migrations/20261208530000_webhook_outbox_generico.sql:1-30`); o retorno de status pode seguir o mesmo padrão (V1-D14).

---

## FASE 0 — CAPTAÇÃO (antes de existir o pedido)

| Passo | Quem (cargo · depto · polo) | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P01 Selecionar empresas do perfil ideal (ICP)** | Inteligência de Dados / LDR · Comercial · RV. O Lux é operado só pelo coordenador comercial e pela inteligência comercial; o vendedor **não** entra no Lux (RN-27) | **Promo Lux V2** → **SINGU V2** | O Lux varre fontes (CNPJá, LinkedIn, Instagram, Google Maps, sites), pontua pelo ICP e **cadastra no Singu** empresa (`NAO_ATIVADO`) e contatos com telefone/WhatsApp/e-mail. O Singu deduplica por CNPJ. **Não coletar religião nem outro dado sensível (LGPD, art. 5º, II)** — o cadastro de 2024 tinha esse campo; revisar antes de migrar contatos (V5-38). | → `empresa.icp_encontrada` (Lux) → Singu cria empresa/contatos | SPAs 1316 Empresas, 1328 Stakeholders (funis CNPJá, raspagem, Agente IA → validação → duplicidade → cadastrado) | **[PARCIAL]** busca e pontuação do Lux **[CONSTRUÍDO]**. Envio Lux → Singu **[A CONSTRUIR]**: nenhum código (`grep -ril singu Promo_Lux_V2/supabase Promo_Lux_V2/src` vazio); a única saída do Lux é o Bitrix (`oracle-push-bitrix`, chamada em `src/hooks/useOracleV2.ts:238`). Trava de CNPJ repetido no Singu **[A CONSTRUIR]** (SI-07): não há índice único nem validação no formulário (`Singu_V2/src/pages/cadastro/EmpresaForm.tsx:17`); hoje há 221 CNPJs cadastrados mais de uma vez (445 empresas) — a trava precisa vir antes de o Lux começar a cadastrar (V1 A-06). |
| **P02 Distribuir carteira** | Coordenador comercial · Comercial · RV | **SINGU V2** | **Duas regras diferentes.** (1) **Carteira e rodízio (RN-03):** ativo = comprou nos últimos 6 meses e fica com o closer enquanto ele vender pelo menos 1 vez a cada 6 meses; ICPs e inativos são distribuídos por igual e automaticamente pelo Singu, e cada vendedor tem 6 meses para ativar — não ativou, a empresa roda para o próximo; o SDR recebe só na primeira compra. (2) **Lead novo que chega** (site, WhatsApp principal, telefone): fila única, **o gestor comercial distribui na mão** (RN-06); parado 15 dias volta ao gestor, com alerta no 10º dia (RN-20). Também: carteira de vendedor desligado é redistribuída pelo gestor em até 48 h (RN-19); em disputa, vence o primeiro contato registrado, o gestor decide exceção em 24 h e a comissão não se divide (plano-D39); ninguém vê a carteira do outro. | ← Singu → `carteira.atribuida` (Champions e Zapp leem) | Campo "Responsável atual / Histórico carteira comercial" na Empresa | **[PARCIAL]** rodízio **[CONSTRUÍDO]** e ligado em modo real (`RODIZIO_CLOSER_ATIVO=true`): o de closer roda toda segunda às 03:00 e já rodou 10 vezes (exercitado), sem achar cliente para girar, porque os 33.284 clientes da carteira estão como "não ativado" e sem data de rotação — o Singu não recebe as compras (ver P45). **Risco:** com o motor ligado, preencher as datas antes de as compras chegarem tira clientes ativos dos vendedores; o plano-D42 manda carregar antes o histórico de compras (V1 A-05). Prazo de 15 dias do lead (RN-20) **[A CONSTRUIR]**; hoje só existe o prazo de 7 dias para o primeiro contato após o rodízio (`RODIZIO_SLA_PRIMEIRO_CONTATO_DIAS=7`; V1 A-14). **Três lugares podem decidir o vendedor:** a carteira do Singu, a tabela `client_wallet_rules` do Zapp (só estrutura, sem regras) e o roteamento automático de leads do Champions (`/lead-routing`, `src/routes/AppRoutes.tsx:556`, ligado em 02/12, PR #878, sem regras cadastradas). O dono precisa escolher uma regra só; sugestão: o Singu manda e os outros só leem (V1-D05, B-06). |
| **P03 Prospecção ativa** | SDR (Assistente de Vendas) · Comercial · RV. O SDR só prospecta inativos e ICP; o closer prospecta quando não está orçando (RN-03) | **Promo Champions** (cadências, `/sdr`, coluna "Ativação (SDR)") + **Hello V3** (ligação/discador) + **Zapp V2** (WhatsApp/e-mail) — telefones vêm do **Singu** | SDR liga/escreve, registra atividade, qualifica e passa ao Closer. Regras de 2024: não prospectar empresa com orçamento em andamento nem da carteira de outro vendedor; o portfólio sai do e-mail do dono da carteira; registrar os contatos no mesmo dia (V5-39). | Singu (contato) → Champions (oportunidade `lead → qualified`) | Lead (telefonia/e-mail/Whatcrm) + SPA 2010 Comercial SDR | **[PARCIAL]** pipeline e motor de cadência do Champions **[CONSTRUÍDO, SEM TESTE]** (nenhuma cadência cadastrada na auditoria de 29/11; não reconferido no banco). Hello → Singu/Champions **[A CONSTRUIR]** (o Hello só importa contatos do Bitrix, `useBitrixSync.ts:27-44`). Envio pelo Zapp a pedido de outro sistema **[A CONSTRUIR]**: a porta de sistemas do Zapp está desligada (`Zapp_Web_V2/supabase/functions/public-api/index.ts:7` responde 410). O porte do Sales Machine (plano-D21) não começou; o Champions já tem motor de cadência próprio, então a decisão é qual motor fica (V1 A-15). |
| **P04 Lead pelo site** | Cliente (sozinho) | **Sites** Promo Brindes V1 / Premium V1 / Brindes Sicoob V2 | Cliente navega no catálogo (lido do Gifts) e pede orçamento ou compra (Sicoob). | Site → `lead.criado` → Singu (empresa/contato) + Champions (oportunidade, para o vendedor da carteira) | n8n Gifts Store → Bitrix (cria cartão na SPA 2272 e apaga os anteriores; em modo teste tudo cai no usuário 1 — V6 C-06) | **[PARCIAL]** site V1 **[CONSTRUÍDO]**: grava no próprio banco e manda e-mail (Resend) para adm01@ porque falta o destino do alerta comercial (`api/_lib/commercialTeamAlerts.ts:23,31,38`); envio ao Singu/Champions **[A CONSTRUIR]**. Portal Sicoob **[CONSTRUÍDO]** como sistema comercial próprio (exercitado: 14 pedidos de teste, o último em 16/10/2026); saída ao Bitrix desligada na tela em 28/11; entrega ao Champions **[A CONSTRUIR]** (DD-19). Premium: envio do briefing **[CONSTRUÍDO, SEM TESTE]**, sem destino configurado (`src/app/api/briefings/route.ts:430` responde `DESTINATION_UNAVAILABLE`). |
| **P05 Atendimento (1º contato e conversa)** | Closer / atendente · Comercial · RV | **Zapp Web V2** (WhatsApp/e-mail), ficha 360° do **Singu** ao lado; **Fuxico** lê o Gmail e informa o Champions | Conversa nasce na fila. **Antes de distribuir**, o sistema confere se o lead já foi cliente de algum vendedor (carteira inativa) ou veio por indicação de cliente ativo; nesses casos vai para esse vendedor (pipeline do dono, V6 A-04). Prazo para atender lead: **1 h útil** (RN-16). Regras de atendimento que o Zapp precisa cumprir (planejamento de out/2026, plano-D7, plano-D28, RN-30): um número por vendedor, em celular corporativo com chip no CNPJ; ninguém vê a conversa do outro; o gestor vê todas; assunto de nota vai para o Financeiro; conversa parada há mais de 3 dias entra na ronda do gestor; mensagem transacional das 7h às 21h, marketing de segunda a sexta, 8h–18h (RN-17). Ao encerrar, a interação vai para o histórico do cliente (Singu) e vira oportunidade no Champions. | Zapp → `atendimento.encerrado` → Singu (histórico) e Champions (oportunidade) | Canal Aberto / Whatcrm → Lead | **[PARCIAL]** recepção de WhatsApp no Zapp **[CONSTRUÍDO]** (exercitado: ~9 mil mensagens recebidas por semana). Fila Zapp → Singu **[PARCIAL]**: o enfileiramento rodou (474 conversas de 26/09 a 05/10), o envio nunca rodou porque faltam 2 segredos no cofre do Zapp (só o dono cadastra), e a fila só ganha item quando o atendente encerra a conversa na tela do Zapp (V1 B-01). Fuxico → Champions **[A CONSTRUIR]**: o Fuxico não tem ligação com Champions, Supply ou Singu; a única saída é o Bitrix e o Slack (V1 B-11). Conferência "já foi cliente / indicação" **[A CONSTRUIR]**. |

---

## FASE 1 — ORÇAMENTO

Prazos desta fase decididos pelo dono: layout em **8 h úteis** (RN-16); **retorno do orçamento ao cliente pela prioridade em 4 h, 24 h ou 48 h**, com aviso quando estoura (desenho do Bitrix, BizProc 4852 "Fila | Prazo e Cobrança", `validacao/bx/quote-templates.json`; V6 B-03); follow-up depois do envio em **4 h, 24 h e 48 h** (plano-D3); **validade da proposta de 7 dias** (RN-05); lead ou orçamento **parado 15 dias** volta à fila do gestor, com alerta no 10º dia (RN-20). O Champions precisa herdar essas réguas.

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P06 Abrir a oportunidade** | Closer · Comercial · RV | **Champions** (`/pipeline`) | Oportunidade em "Qualificado" ligada à empresa/contato do Singu (por `singu_empresa_id`). | Singu → Champions | Negócio / Orçamento "⚠ Solicitações" | **[PARCIAL]** pipeline **[CONSTRUÍDO]**; leitura do Singu **[A CONSTRUIR]**: o Champions usa a tabela própria `clients` e casa cliente por e-mail e depois por telefone, descartando o id do Singu que vem do Gifts (`supabase/migrations/20261001190000_dedupe_unique_constraints.sql:140-165`; V1-D09). |
| **P07 Montar o orçamento** | Closer · Comercial · RV | **Promo Gifts V4** | Busca produto (catálogo multi-fornecedor: XBZ, Stricker/SPOT, Asia, Só Marcas), confere estoque, escolhe cor, **técnica, local, nº de cores e tamanho da gravação** (regras de personalização do Gifts), simula preço (VP + VG) × M e frete CIF/FOB. **Desconto:** até 15% o vendedor dá sozinho; acima, o gestor comercial aprova (RN-04; o teto do gestor, 25%, é a pergunta Q11, pendente). **Preço da gravação:** custo × 2,15, nunca abaixo do faturamento mínimo da técnica; o setup é piso, não soma — cobra-se o maior entre setup e quantidade × preço (projetos de tabela de gravação no Acervo; V5-28). **Margem mínima:** venda abaixo de 2× o custo do fornecedor precisa de aprovação do diretor comercial, senão o Financeiro pode recusar em P16 (regra da equipe de 23/11/2026 — confirmar com o dono; V5-13). **Frete:** política de 05/11/2026 da Diretoria Financeira, para entrega única — até R$ 2.999,99 FOB (cliente paga); R$ 3.000–4.999,99 a Promo paga até R$ 150; R$ 5.000–9.999,99 até R$ 250; a partir de R$ 10.000 grátis; o Gifts calcula e o Loggi respeita o teto (confirmar com o dono que vira decisão; V5-11). **Técnica oferecida:** o vendedor só vê a técnica que tem **Ficha Técnica Produto × Técnica (FTPT)** *validada* ou *em teste* para aquele produto; *em teste* avisa prazo maior e 1ª peça obrigatória (regra do dono, 06/12/2026; ver `anexos/FICHA-TECNICA-DESIGN-FAST.md`). Cliente escolhido vem do **Singu**. | Singu (cliente) → Gifts → orçamento `draft` | Orçamento (QUOTE) etapas 1–2; SPA 2018 Cotações Comercial | **[PARCIAL]** catálogo e montagem **[CONSTRUÍDO]** (exercitado: 4 orçamentos de teste; catálogo com ~8,5 mil produtos e ~28 mil preços de gravação, retrato de 06/12 do branch `contexto`). Aprovação de desconto **[DEFEITO]**: só os papéis supervisor, gerente e admin aprovam; o papel `coordenador` não consegue (`can_manage_quotes` = `role IN ('supervisor','admin','manager')`; `Promo_Gifts_V4/supabase/functions/crm-db-bridge/query-policy.ts:524-526`) — o Coordenador de Vendas precisa receber o papel supervisor (V1-D06). Regras de produto aprovadas em 04–05/12 (código Promo, multi-fornecedor, gravação por categoria), teto de desconto de 15%, margem mínima e política de frete **[A CONSTRUIR]**. Filtro de técnica pela FTPT **[PARCIAL]**: o Gifts já guarda produto × local × técnica com nº máximo de cores (`Promo_Gifts_V4/supabase/migrations/20251214204856_…sql`), sem parâmetros de produção nem situação da ficha. |
| **P08 Pedir layout/mockup** | Closer pede; **Coordenador de Criação** distribui e aprova; **Designer** cria · Artes · RV | **Promo Design V2** (O.S. de criação), aberto pelo **Gifts** | Briefing + logo + produtos → fila da coordenação → designer → 1 mockup por produto → aprovação técnica da coordenação (ou correção com motivo) → mockup volta ao orçamento. **Prioridade = mockup de pedido já fechado com o cliente**; "Em correção" é para ajuste rápido de proposta já enviada; cada item anda separado (pipeline do dono, V6 A-08). SLA: 8 h úteis (RN-16; alertas 4 h/8 h). Construir fila, aprovação, correção e SLA no Design (plano-D4). | Gifts → `layout.solicitado` → Design → `layout.aprovado_coordenacao` → Gifts/Champions | Orçamento "✨ Solicitação \| Layout" → robô 522 / BizProc 4776 (abre **um cartão de mockup por item** na SPA 2284 e avisa o vendedor) → SPA 1114 Artes \| Criação (funis 52 Coordenação e 56 Designer) → robô 1786 devolve | **[PARCIAL]** editor de mockup do Design (`/mockup/editor`) **[CONSTRUÍDO]**, sem vínculo com orçamento. Entrada Gifts → Design, fila, aprovação da coordenação e SLA **[A CONSTRUIR]**. A criação segue no Bitrix + app `fechamento-artes` da VPS. IA do Design sem chave do OpenRouter (NÃO VERIFICADO: segredos não foram lidos). |
| **P09 Revisão do vendedor** | Closer | **Gifts** | Vendedor revisa o mockup; se precisar, devolve com motivo (volta ao mesmo designer). **Rodadas sem limite**; o vendedor é a ponte entre cliente e Artes; contador de rodadas só informativo (RN-23). | Gifts → `layout.correcao` → Design | Orçamento "⚡ Revisão \| Layout" / "⚠ Correção \| Layout" (robôs 1716 → 756) | **[A CONSTRUIR]** |
| **P10 Proposta pronta** | Closer | **Gifts** (PDF da proposta com mockups) → **Champions** | Gifts gera PDF e envia o orçamento **completo** (cabeçalho + itens + gravação + grupo de produção + mockups) ao Champions. | Gifts → `orcamento.enviado` → Champions (`quotes` visível ao vendedor) | n8n "Proposta Comercial PDF" (Gotenberg; o texto fixo ainda diz "válido por 15 dias", contra os 7 dias da RN-05); "⚡ Revisão PDF" | **[DEFEITO]** o botão "Sincronizar com Promo Champions" manda para o banco **antigo** do Champions (`Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16`, `rapjswienfhkobhlamxb`; o Champions atual é `usyxfpqlsspldubptrdl`) e leva só o cabeçalho (`Body`, linhas 18–27). No Champions o pacote cai na tabela-espelho `quotes_inbound`, que só aparece numa tela de administrador (o banco deixa o vendedor ler, mas não há tela para ele; V1-D08). O Gifts ainda grava no Bitrix (`sync-quote-bitrix`). |
| **P11 Enviar ao cliente** | Closer | **Champions** → **Zapp V2** | Champions manda a proposta por WhatsApp e/ou e-mail **pelo Zapp**, com link de aprovação. A proposta **vale 7 dias**; vencida, o vendedor reemite com o preço recalculado (RN-05). | Champions → `mensagem.enviar` → Zapp; status `sent`, pipeline `proposal` | Robô 1714 (Whatcrm linha 44 / e-mail) | **[PARCIAL]** e-mail pelo Resend **[CONSTRUÍDO]**, com link do **PDF** válido por 30 dias (não é link de aprovação). WhatsApp **[CONSTRUÍDO, SEM TESTE]**: sai direto pelo provedor que o vendedor cadastrar (Evolution, Meta, Twilio ou Z-API), sem passar pelo Zapp, e ninguém tem credencial cadastrada (`Promo_Champions_V2.1/supabase/functions/send-quote-to-client/index.ts:143-168,205-248`; `send-multichannel-message/index.ts:140-171`; V1-D11). Envio pelo Zapp e validade de 7 dias **[A CONSTRUIR]**. |
| **P12 Negociação e follow-up** | Closer | **Champions** (cadência `quote_followup`, `/follow-up`) + **Zapp** | Follow-up em 4 h, 24 h e 48 h (plano-D3); aviso de vencimento; expiração automática; conversas registradas. Desenho do dono no Bitrix (SPA 1954 Follow Up): antes de insistir, o vendedor analisa o comprador (redes sociais, perfil, objeções, dores do cargo e do ramo) e segue a cadência 1-2-3 (V6 B-11). **Fuxico** avisa abertura de e-mail. | Champions ⇄ Zapp | "✳ Negociação" e "⏱ Acompanhar \| Follow Up" (sem prazo; SPA 1954 só desenho) | **[PARCIAL]** expiração automática por cron **[CONSTRUÍDO]**; motor de cadência **[CONSTRUÍDO, SEM TESTE]**; régua 4/24/48 h e validade de 7 dias **[A CONSTRUIR]**. Fuxico **[DEFEITO]**: sequências e teste A/B contam como "enviado" sem enviar nada (o login Google é só leitura, `gmail.readonly`; `Fuxico_V2/supabase/functions/process-sequences/index.ts:217-223`, `ab-test-dispatch/index.ts:115-118`; V1 B-10); e o Fuxico não avisa o Champions de nada (V1 B-11). |
| **P13 Decisão do cliente** | Cliente aprova pelo link/e-mail; Closer registra | **Champions** | **Aprovado** (registro da aprovação do cliente: link assinado ou e-mail corporativo, ver P17) ou **Perdido** (motivo de perda obrigatório; lista que o dono já tinha: Valor, Prazo, Atendimento, Desistiu da compra — pipeline de Orçamentos do Closer no servidor, V6 A-03). Gifts recebe o status de volta. | Champions → `orcamento.aprovado` / `orcamento.perdido` → Gifts | "✅ Orçamento Aprovado" (robô 490 cria Negócio funil 30) / "⚠ Perdemos" (sem motivo) | **[PARCIAL]** botão "Aprovar" **[CONSTRUÍDO]** (é o vendedor que clica). Motivo de perda **[PARCIAL]**: existe no `/pipeline` desde 02/12 (PR #889; `src/components/pipeline/MotivoDePerdaDialog.tsx:29-45`), mas é opcional; o "Rejeitar" do orçamento não pede motivo (V1-D02). Aprovação do cliente por link **[A CONSTRUIR]** no Champions, com dois pontos de partida prontos: o portal Sicoob tem aprovação por link com assinatura **[CONSTRUÍDO]** (`Brindes_Sicoob_V2/supabase/functions/quote-approval/index.ts:34-79`) e o Gifts tem a base de banco (tokens e resposta do cliente, sem página pública) (V1 C-02, V1-D03). Volta Champions → Gifts **[DEFEITO]**: o Gifts só aceita "aprovado" quando o orçamento está em rascunho, então recusa orçamento já enviado (`fn_apply_crm_callback`, linhas 25–31 do retrato em `origin/contexto:docs/contexto/supabase/functions/public/`). |

---

## FASE 2 — PEDIDO

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P14 Converter em pedido** | Closer | **Champions** | "Converter em venda": venda `won`, pedido `confirmed` com itens copiados do orçamento; orçamento `converted`. Todo pedido tem um **tipo** (padrão, evento, urgente, amostra, reposição) e um **número** C<nº do vendedor>-<sequência>-<item> (ex.: C1-597-1; no Bitrix era PEDIDO-2638-1), mostrado em todos os sistemas. Evento abaixo do prazo mínimo: o vendedor confirma com Compras antes de prometer (V5-33). | → `pedido.criado` (para Finance, Design, Supply, Loggi, Singu) | Negócio funil 30 "⚡ Validar Dados" | **[PARCIAL]** conversão **[CONSTRUÍDO]** (`fn_convert_quote_to_sale`; exercitada com as vendas de teste). O pedido leva de cada item só nome, quantidade e preço; técnica, local, cores e cor do produto se perdem (`supabase/migrations/20261208450000_quote_to_sale_audit_failure_visivel.sql:118-139`; V1-D10). Tipo de pedido e número C<vendedor> **[A CONSTRUIR]**. |
| **P15 Validar dados cadastrais e de faturamento** | Closer | **Champions** lendo **Singu** | CNPJ, razão social, IE, endereço de faturamento e de entrega (alternativo), pedido de compra do cliente (cooperativas e bancos não emitem), empresa emissora (nossa), **modo fiscal**. Dados corrigidos **no Singu**, nunca no Champions. **Modo fiscal — CONFLITO — ver Parte 10:** o plano-D16 manda ter um padrão por cliente (vazio = "remessa + venda após a entrega") copiado para o pedido; a RN-18 diz que "o vendedor é obrigado a escolher no pedido; não há padrão". Nas duas, depois da formalização só o Financeiro muda. | Singu → Champions | BizProc 4536 → n8n "Adicionar Dados da Empresa" (só se alguém disparar) | **[A CONSTRUIR]** o Champions não lê o Singu. Os dados do Singu estão incompletos: só 47% dos clientes têm Inscrição Estadual, 13% estão sem CNPJ e os tipos de endereço estão despadronizados ("faturamento", "Comercial \| Faturamento", "entrega"); o Champions vai precisar de regra para achar o endereço de faturamento (V1 A-11). |
| **P16 Análise de crédito** | **Financeiro – Contas a Receber** (analista de crédito); decisão final **Diretora Financeira** · RV | **Promo Finance V2** | **Regra de crédito decidida pelo dono em 26/11/2026 (RN-07..RN-10, plano §4.2):** ① **cliente novo ou inativo reativado:** o Finance analisa (Serasa + cadastro) e define o limite; o cliente paga **50% de sinal + 50% na entrega**, e a produção só começa com o sinal confirmado. ② **Ativo, sem atraso, dentro do limite, com consulta de até 90 dias:** liberação automática; boleto **14 dias à vista**, **até 3x só acima de R$ 5.000**. ③ **Ativo acima do limite ou consulta com mais de 90 dias:** o Finance reconsulta (Serasa + score interno) e redefine. ④ **Boleto vencido há 15 dias ou mais, ou restrição:** só pagamento antecipado até regularizar. Prazo fora disso só com aprovação registrada da coordenadora do Financeiro ou do coordenador comercial. Piso inicial sugerido de limite: R$ 5.000. Bureau: Serasa Experian (plano-D33). Prazo para o Finance aprovar: **2 h úteis** (RN-16). **CONFLITO — ver Parte 10:** o pipeline "Financeiro – Liberação de Crédito" do servidor (consulta a cartório; com restrição, o gestor libera sem entrada ou com **30% de entrada**; V6 A-02) e a regra de 2024 (30%) dão outra entrada; a RN-07 diz 50%. Na prática, desde out/2026 o Financeiro aprova todo pedido no Painel Financeiro (V5-06). | Champions → `credito.solicitado` → Finance → `credito.decidido` → Champions | Funil 30 "⚠ Análise Cadastral 1ª Venda" → SPA 2006 (Receita → Escavador → Consulta financeira → Aprovado/Reprovado) — **opcional e sem campo de parcelas** | **[PARCIAL]** ida Champions → Finance **[CONSTRUÍDO]** (outbox com reenvio; exercitada em teste: 160 pedidos de análise de teste entre 01 e 06/12, `Promo_Finance_V2` tabela `analises_credito`). Decisão e volta ao Champions **[CONSTRUÍDO, SEM TESTE]**: nenhuma das 160 foi decidida, então a volta (`credito-analise/index.ts:32-33` → `receive-credit-decision`) nunca rodou (V1-D01, V2-OP-01). Escavador e consulta financeira são digitados à mão. Serasa, validade de 90 dias, score interno, sinal de 50%, regra das 3 parcelas e bloqueio por boleto vencido **[A CONSTRUIR]**. |
| **P17 Formalizar o pedido com o cliente (por e-mail)** | Closer | **Champions** → **Zapp** (e-mail) | **Regra RN-24:** vale a aprovação pelo **e-mail corporativo** da empresa compradora (link do e-mail, resposta do domínio ou e-mail anexado), vinda de um **contato cadastrado no Singu**; **WhatsApp não formaliza** — só dispara o reenvio do e-mail; e-mail pessoal só com liberação do gestor comercial. Modelo já usado desde set–out/2026 (V5-07): e-mail com prazo, arte, quantidade, CNPJ, endereço, forma de pagamento e o aviso de que mudar depois tem custo → cliente responde "APROVADO" → aprovação do Financeiro registrada no pedido → se negado, nova autorização do cliente. Só então o pedido segue para Compras e Artes. A comissão nasce provisionada aqui (RN-02) e meta e ranking contam nesta data (RN-25). | Champions → `pedido.formalizado` | Existia em 2025 (funil 30: Gerar PDF → Enviar → Aguardar aprovação); **removido** na versão de 2026 | **[A CONSTRUIR]** no Champions. A operação faz por fora: o vendedor encaminha a conversa a financeiro@, um fluxo n8n grava em `financeiro.aprovacao_pedidos` e o Financeiro aprova no Painel Financeiro da VPS (V5-07). A cláusula "Termos e Condições de Aceite" da proposta (desde fev/2026) ainda diz que o WhatsApp vale, contra a RN-24 — ajustar. |
| **P18 Desagrupar o pedido em itens** | Closer (classifica); regra automática | **Champions** | Cada item ganha o **grupo de produção** (pronta-entrega liso / fabricado liso / fabricado personalizado / gravação externa), a especificação de gravação (vinda do Gifts), a marcação **"cliente quer peça piloto"** (RN-12), a marcação **"faturar parcial"** quando for o caso (plano-D17) e a **data-limite de despacho** (P19). Cada item vira um evento para Design e Supply. | → `pedido.item.criado` (Design, Supply) | Robô 736 → SPA 2054 Item \| Negócio (+ NF 1474 e Planejamento Log 1452); n8n "Classificar Grupo Produto" (nenhum robô dispara) | **[PARCIAL]** envio de cada item liberado ao Supply **[CONSTRUÍDO]** (exercitado: 285 itens chegaram de 24 a 26/11). **[DEFEITO]** o pacote sai **sem valor e sem prazo**, por isso 284 ficaram presos na triagem do Supply (`Promo_Champions_V2.1/supabase/migrations/20261128130000_analise_credito_primeira_venda.sql:196-206`; o Supply já aceita valor, `receive-os-sync/mapping.ts:16-23`), e o e-mail do vendedor não casa com usuários do Supply (V2-OP-11). O plano-D12 manda pausar esse envio até o pedido levar os ids na O.S. Envio ao Design, grupo de produção, peça piloto e "faturar parcial" **[A CONSTRUIR]**. |
| **P19 Nasce a conta a receber + data-limite de despacho** | Automático (Finance); **Logística** define a data | **Finance** (títulos conforme a regra de crédito) + **Loggi** (data-limite e pré-cotação de frete) | Finance cria os títulos a receber conforme P16: **boleto em 14 dias**, contados da **entrega completa** (modo "remessa + venda após a entrega") ou da **saída** (modo "venda na saída"); até 3x só acima de R$ 5.000; cliente novo: 50% de sinal antes da produção + 50% na entrega (RN-07, RN-10, plano-D17). Ao mandar o pedido para produção, três times trabalham **ao mesmo tempo** (Compras, Artes e Logística): a **Logística vê o pedido inteiro, pesquisa prazos e define a DATA-LIMITE DE DESPACHO**, e todos os times trabalham contra essa data (desenho do dono, `Bitrix24\Projeto Bitrix 2026\…HEFLO_TEMPLATE_PROMO_BRINDES (2).docx` §10; V6 A-12). O Loggi pré-seleciona transportadora pela rota e peso estimado. | Champions → `pedido.formalizado` → Finance, Loggi | SPA 1674 Contas a Receber (nada a preenchia); SPA 1452 Planejamentos Log (cotação automática em URL de teste) | **[A CONSTRUIR]** na `main` (FI-21; LO-01). Em andamento: PRs abertas em 06/12 — Champions #1079 (fila `sales_outbox`, venda aprovada → Finance) e Finance #770 (função `receber-venda` → `contas_receber`); dependem de migration no Finance (a coluna `origem` ainda não existe em `contas_receber`) (V1-D04, V2-OP-16). Data-limite de despacho e pré-cotação **[A CONSTRUIR]**. |

---

## FASE 3 — ORDEM DE SERVIÇO E COMPRA

> **P20 e P21–P23 correm em paralelo** no pronta-entrega liso (o caso mais comum; robô 1810 do Bitrix cria O.S. e compra ao mesmo tempo). Só no material fabricado a O.S. (P20) termina antes da compra (P21) (plano §4.1; V2-OP-18). Quem define a ordem das filas de Artes, Triagem e Manuseio é o **Coordenador de Compras**, no fim do dia anterior (evento primeiro, depois prazo, destino e quantidade); as coordenações executam a ordem. No sistema novo essa ordem vem do Supply e substitui a planilha impressa em 5 cópias (V5-26).

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P20 Fechamento da O.S.** | **Coordenador de Fechamento de Arquivos / Arte-finalista** · Artes · RV; **Compras aprova** a ficha | **Promo Design V2** | Recebe o item (com `pedido_id`, `item_id`, nº do orçamento); fila Programado/Urgente/Diário na ordem definida por Compras; monta a ficha técnica (técnica, local, tamanho, cores/Pantone, nuance, peça piloto só se o cliente pediu) validada pelas regras de personalização do **Gifts**; Compras aprova; arquivo final (URL assinada + hash) vai ao destino: **fornecedor/gravadora externa (via Supply)** ou **Fast (gravação interna)** — o plano do dono (§5.3, 26/11) manda a O.S. fechada ao Champions, ao Supply e ao Fast, com o campo "destino" (ver DD-11). **Quantidades na O.S. (regra do dono, 06/12/2026):** peça **lisa** (personalizada na Promo) — a O.S. traz a **quantidade vendida** e a **quantidade liberada pela triagem do Estoki para personalização**; peça **fabricada** — a O.S. já sai com **+2%** sobre a quantidade vendida para o fabricante terceirizado fabricar. **Fabricado personalizado: fecha ANTES da compra.** **Checagens antes de liberar a O.S. (regras de Artes de 2024, V5-27):** em pedido repetido, reaproveitar o arquivo conferindo se a logo mudou; logo sem vetor vai para redesenho; logo diferente da do cliente → avisar o Comercial; a técnica da proposta só muda com Compras; arquivo "parcialmente fechado" passa por Compras; toda O.S. leva logo em tamanho real, mockup, quantidade e observações. Regras técnicas: laser normal até 3 cm e rotativo acima; silk cobrado por cor; DTF com margem de 1 cm; 360º com o gabarito do fornecedor; sublimação espelhada; UV e DTF em CMYK. Boné: tecido, aba, costura, tela, entretela, fecho e apliques. | Champions → `pedido.item.criado` → Design → `os.fechada` → Supply e/ou Fast; status → Champions | Robô 1810 → SPA 1118 Fechamento O.S. (funil 54: Solicitações → Programado/Urgente/Diário → Realizando → Correção → Aprovação Compras → Aprovado → Finalizado); robô 1458 manda o arquivo à Ordem de Compra | **[PARCIAL]** O.S. digitada à mão, sem nº do pedido. Ao ficar "Pronta", vira ordem no Fast **[CONSTRUÍDO]**, mas o pacote não leva arte, cores, Pantone nem pedido (`integration_os_payload`); a arte já fica guardada junto da O.S. no Design (coluna `art_asset_id`) e falta só mandá-la (V2-OP-12). **[DEFEITO]** a prioridade enviada ao Fast é sempre "alta", seja qual for a fila (`Promo_Design_V2/supabase/functions/integration-dispatcher/adapters/fast_gravacoes.ts:61`). **[DEFEITO]** o envio ao Supply foi **desligado de propósito em 03/12** (`Promo_Design_V2/supabase/migrations/20261203160000_os_integracao_so_fast_gravacoes.sql:14-50`), seguindo a pendência PND-10 do repositório ("O.S. só para o Fast"), contra o plano §5.3 do dono; enquanto não mudar, a O.S. de fabricado personalizado e de gravação terceirizada não chega a quem produz (V2-OP-02, V2-OP-03; ver DD-11). Quantidades da O.S. **[PARCIAL]**: a O.S. tem os campos "Quantidade (peças)", "Qtd. Compra" e "Qtd. Liberada para Personalização" (`Promo_Design_V2/supabase/migrations/20260317181517_9712c083-b95c-4691-918d-642b758df950.sql:25,31-32`; tela `src/features/service-orders/pages/ServiceOrder.tsx:760,772`), mas os dois últimos são digitados à mão (padrão "igual à quantidade"), sem o +2% do fabricado e sem ligação com a triagem do Estoki; e só a quantidade sai no envio (`20261125120000_integration_multi_destino.sql:215`). Ficha técnica de gravação — ver `anexos/FICHA-TECNICA-DESIGN-FAST.md`: a O.S. **herda a FTPT** do produto × técnica (guardada no Gifts, editada pelos líderes técnicos do Fast) e só acrescenta o que é do pedido (arte, Pantone e fórmula da cor, local, quantidades, peça piloto, peculiaridades); o Fast aceita ou devolve (`os.aceita` / `os.devolvida`) — **[PARCIAL]** (técnica e detalhe da gravação são texto livre; FTPT, fórmula, demãos, tela, cura e parâmetros de máquina **[A CONSTRUIR]**). A operação de fechamento continua no Bitrix + app `fechamento-artes` da VPS (373 fechamentos no painel legado; regras a absorver pelo plano-D30). |
| **P21 Solicitação de compra e cotação** | **Analista / Coordenador de Compras** · Compras · RV | **Promo Supply V2** | Solicitação nasce do item. **O Supply mostra ao Compras a quantidade vendida e a quantidade a comprar: +2% na maioria dos casos (perdas de gravação etc.) e +3% em vidros e porcelanas** (regra do dono, 06/12/2026). Alçada (baixo valor aprova sozinho; acima → workflow); cotação com o fornecedor principal por API e **3 a 5 fornecedores secundários escolhidos à mão pelo coordenador** (não todos, para preservar o relacionamento); o menor preço sobe ao topo (desenho de Compras de nov/2025; V5-23). Lista de fornecedores do produto vem do **Gifts**; contatos do fornecedor vêm do **Singu**; envio da cotação pelo **Zapp**. Prazo de cotação: **8 h úteis** (RN-16). **Produto indisponível:** procurar nos secundários; se não houver, o vendedor decide com o cliente trocar o produto, senão encerra (BPMN de Compras, V6 A-17). **Fornecedor novo:** pode ser usado uma vez, até R$ 5.000, com aval do diretor e pagamento na entrega, e tem 15 dias para ser homologado (RN-22, plano-D37). Para gravação externa, cota gravadoras (matriz: Artstilo, Polo, Makestamp, JP, LK…). | Champions/Design → Supply; Supply → Zapp (fornecedor) | SPA 2212 Solicitação Revenda (funil 1580 PE Liso automatizado; 1590/1592 Fabricado e 1594 Gravação só desenho) | **[PARCIAL]** recepção de solicitações **[CONSTRUÍDO]** (`receive-os-sync`, com assinatura por origem; exercitada: 284 itens do Champions presos sem valor — ver P18; cotação exercitada até 06/08). Alçada **[PARCIAL]**: desde 06/12 há **uma regra provisória** — qualquer valor precisa da aprovação da conta "TI 02" em 24 h — que abriu 294 aprovações pendentes, quase todas dos itens sem valor; falta a alçada real (valores, aprovadores de Compras e Financeiro, escalonamento) (`Promo_Supply_V2/supabase/migrations/20261205140000_backfill_alcada_aprovacao.sql`; V2-OP-04). Cotação com 3–5 secundários, SLA de 8 h, troca de produto e homologação provisória **[A CONSTRUIR]**. Quantidade vendida × a comprar (+2% / +3%) **[A CONSTRUIR]**: a solicitação tem um único campo de quantidade (`Promo_Supply_V2/supabase/functions/receive-os-sync/mapping.ts`) e não há cálculo de acréscimo no Supply. |
| **P22 Ordem de compra ao fornecedor** | Comprador | **Supply** | Ordem de compra com a **quantidade a comprar** (vendida +2%, ou +3% em vidros e porcelanas; regra do dono, 06/12/2026); pedido automático por API (XBZ, SPOT) ou semiautomático por e-mail/WhatsApp (Zapp); confirmação do fornecedor. **Custo maior que o previsto:** o Comprador não lança custo acima do cotado pelo vendedor; abre uma "solicitação de alteração de valor" (antes, depois, motivo); o Financeiro aprova ou recusa e fica registrado quem aprovou; enquanto pendente, o pagamento não sai (V5-12). A partir da compra o cliente não pode mais cancelar (RN-11). | Supply → `compra.emitida` → Champions, Finance (previsão), Loggi (previsão de coleta) | SPA 2216 Ordem Compra (robô 3062 → n8n API XBZ/SPOT) | **[PARCIAL]** espelho dos pedidos da XBZ **[CONSTRUÍDO]** (exercitado: 217 pedidos de 05/10 a 04/12, copiados do portal da XBZ — o comprador compra lá e o Supply espelha). A cópia parou em 04/12 às 12:57 e o agendamento continua marcando "sucesso", sem alarme (causa NÃO VERIFICADA; V2-OP-14). Eventos de saída do Supply **[A CONSTRUIR]** (nenhum exercitado; `integration_outbox` vazio). Solicitação de alteração de valor **[A CONSTRUIR]** (existe no Painel Compras legado). |
| **P23 Pagamento ao fornecedor (sinal)** | Comprador solicita; **Contas a Pagar** executa; **Diretora Financeira / Gestão** aprova acima da alçada · Financeiro · RV | **Supply** → **Finance** | Supply pede o pagamento (valor, vencimento, PIX/boleto). **Regra RN-21:** sinal de **no máximo 50%**; o **saldo só é pago depois da triagem aprovada no Estoki** (P29); importadoras seguem a condição delas (em geral à vista, antes); fornecedor provisório (RN-22) só na entrega. **RN-34:** com ocorrência aberta com o fornecedor (OCF), o pagamento fica retido. Finance valida chave PIX/boleto, aplica a alçada (sem autoaprovação), paga e devolve o comprovante; Supply envia o comprovante ao fornecedor pelo Zapp. **Compras nunca paga sozinho** (plano-D1). **Controle contra fraude:** Compras só pede e acompanha; o Financeiro trabalha numa visão própria que Compras não vê; fornecedor, valor e cliente vêm copiados e não podem ser alterados no caminho (desenho HEFLO §8.3, SPAs 1436 e 1424; V6 A-15). | Supply → `pagamento.solicitado` → Finance → `pagamento.efetuado` → Supply → Zapp | Robô 3066 → SPA 1136 Contas a Pagar (alçada > R$ 3.000, validação PIX que aprova tudo, pagamento PIX via n8n em URL de teste); robô 1280 devolve; robô 3096 envia comprovante. **Boleto sem alçada.** | **[PARCIAL]** alçada do Finance **[CONSTRUÍDO]** (exercitada: 10 pedidos de aprovação, todos em contas lançadas no próprio Finance): acima de R$ 5.000, 1 aprovação de pessoa diferente de quem lançou (V2-OP-07). Pedido de pagamento Supply → Finance **[A CONSTRUIR]** (FI-10..14). **[DEFEITO]** o Supply cria pagamento próprio quando o pedido vira "entregue", contra o plano-D1 (`Promo_Supply_V2/supabase/migrations/20261113122251_fix_gatilhos_solicitacao_pagamento_orcamento.sql:228,260`, gatilho `trg_auto_create_pagamento_on_delivery`); o Finance tem `pedidos_compra` próprio (fere "só o Supply compra"). Retenção por OCF e saldo após triagem **[A CONSTRUIR]**. |
| **P24 Acompanhar produção no fornecedor** | Coordenador de Compras (acompanhamento) | **Supply** (+ **Champions/Zapp** para o cliente aprovar a peça piloto, quando pedida) | Prazo normal / risco de atraso / atrasado; avisos ao vendedor. **Peça piloto só existe quando o cliente pede** (marcada no pedido, RN-12); quando pedida, o lote só começa depois da aprovação, **sempre com foto** — sem foto, o cartão volta (prática de jan/2026, V5-03). Saldo ao fornecedor: **só depois da triagem aprovada** (RN-21; ver P23). **CONFLITO — ver Parte 10:** outros desenhos do dono põem o saldo do fabricado **antes da coleta** (Bitrix 2.0, funis 1608/1610: "Solicitação Pag Restante" antes de "Liberado Coleta") ou **quando a produção termina** (BPMN de Compras no HEFLO; V6 A-17) (V2-OP-08). Gravação externa: O.S. enviada à gravadora e confirmada. Fabricado: o fabricante produz a quantidade da O.S., que já sai com +2% (regra do dono, 06/12/2026). | Supply → `compra.producao`, `compra.peca_piloto` → Champions (vendedor pede aprovação ao cliente) | SPA 2226 Acompanhamento Pedidos (1606 PE Liso automatizado; 1608/1610 Fabricado e 1612/1614 Gravação só desenho) | **[PARCIAL]** situação de produção **[CONSTRUÍDO]** só com `pendente → primeira_peca → em_producao → personalizando → concluido` (enum `status_producao_enum`). Peça piloto opcional por pedido, O.S. enviada/confirmada, liberação e % de perda **[A CONSTRUIR]**. A aprovação de peça piloto hoje passa por um fluxo n8n ativo que manda a foto a um grupo do Bitrix ("Aprovação Peça Piloto Grupo Bitrix"; V6 C-05). |
| **P25 Liberar para coleta** | Comprador | **Supply** → **Loggi** | Fornecedor libera a coleta → levantar NF do remetente, valor, volumes e peso → tipo de coleta (interna SP / externa) → pedir a cotação (pipeline "Logística Externa – Compras"; V6 A-19). | Supply → `compra.coleta_autorizada` → Loggi | Robô 2454: interno → Lalamove 1690; SPOT entregando → Acompanhamento 1230; outros → Cotações 1218 | **[A CONSTRUIR]** (SU-29). |

---

## FASE 4 — LOGÍSTICA DE ENTRADA (fornecedor → Promo SP)

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P26 Escolher o modal e cotar** | **Compras-Logística / Coordenador de Logística** · RV | **Loggi Flow V2** | O Loggi decide e cota; o Lalamove executa a corrida (plano-D2): corrida urbana em SP (fornecedor → gravadora → Promo) → **Lalamove V2**; transportadora → cotação multi-transportadora (Rodonaves, Melhor Envio por API; Jamef, Braspress, FedEx e Total Express a integrar direto, Melhor Envio só como reserva — plano-D14); motorista terceirizado validado (menos de 70 corridas exige aprovação da Gestão). Regras do Lalamove (V5-46): cancelar só até 5 min; trocar motorista só com motivo; cotação vencida volta o cartão à preparação. Regra Lalamove × transportadora e limite de corrida sem aprovação: pendentes (DD-12 e DD-13; sugestão: Grande SP até R$ 150). | Supply → Loggi → `frete.entrada.selecionado`; Loggi → `corrida.solicitar` → Lalamove | SPA 1218 Cotações Log; 1690 Lalamove (funis 730 automático, 876 agendamento, 1406 manual) | **[PARCIAL]** cotação avulsa **[CONSTRUÍDO]**, sem vínculo com pedido; Rodonaves com cotação quebrada (NÃO VERIFICADO: não houve chamada externa). Lalamove V2 **[CONSTRUÍDO]** (exercitado: 50 pedidos de 29/07 a 27/08/2026). Ligação Loggi → Lalamove **[A CONSTRUIR]**; o Loggi tem integração Lalamove própria (`lalamove-api`, `lalamove-tracking`, `lalamove-webhook`) que duplica o Lalamove V2. A operação roda no Bitrix + fluxos n8n. |
| **P27 Coleta e transporte até SP** | Logística acompanha | **Loggi** / **Lalamove** | Solicitada → em trânsito (posição do motorista) → chegou à expedição; comprovante de coleta; ocorrências (avaria, falta). Toda corrida termina com a confirmação do destinatário: quantidade de volumes e nome de quem recebeu (pipeline "Logística Interna – Lalamove"; V6 A-18). | → `coleta.realizada` → **Estoki** (cria recebimento esperado) e Champions (status) | SPA 1222 Coletas (robô 1018 "Material Recebido" cria Expedição Entradas 1502); Lalamove `DT1690_730:UC_5XQMX0 → DT1502_474:UC_91T2ZK` | **[PARCIAL]** estados de coleta **[CONSTRUÍDO, SEM TESTE]** no Loggi (`aguardando_liberacao → solicitada → em_transito → chegou_expedicao → conferencia_ok/divergencia → finalizada`). Aviso Loggi → Estoki e → Champions **[A CONSTRUIR]** (nenhuma referência um ao outro no código). |

---

## FASE 5 — OPERAÇÃO EM SÃO PAULO

**Rastreabilidade e custódia (regras do dono, RN-33 e RN-35):** material não anda sem bipar; a unidade rastreável é o volume com etiqueta QR própria (`VOL-`); toda entrada e saída de setor, guarda em endereço, fracionamento e expedição é um bip de pessoa e estação identificadas; o setor seguinte recusa volume que não passou pelo anterior (exceção só por supervisor, com motivo). Todo volume tem um responsável (pessoa ou endereço), e toda transferência tem entrega + aceite + foto; sem aceite em 15 min → alerta; volume não encontrado abre ocorrência interna (OCI) contra o último responsável; baixa por perda: coordenador de logística até R$ 500, diretor acima (plano-D55). O Estoki é o dono do mapa físico; Fast e Loggi bipam pela API dele. Reetiquetar sempre, guardando o código do fornecedor (plano-D50). Tempos máximos por setor (proposta com recomendação, plano-D51): recebimento 4 h, triagem 8 h, laser 24 h, manuseio 8 h, expedição 24 h. HOJE: **[A CONSTRUIR]** bip por setor, aceite com foto e alertas de tempo; o Estoki tem etiquetas de lote **[CONSTRUÍDO]**.

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P28 Receber e conferir** | **Coordenador de Expedição (Entrada)**, Auxiliares de Expedição · SP | **Estoki V2** | Recebimento esperado já aberto pela coleta; importar XML da NF do fornecedor; **a Expedição de entrada confere o número de volumes, peso e avaria por volume (com foto), sem abrir** — quem abre e confere peças e qualidade é a Triagem (prática atual, V5-30); cada passagem é bipada (RN-33); divergência → ocorrência ao fornecedor (Supply negocia). | Loggi → Estoki → `recebimento.conferido` / `recebimento.divergencia` → Supply, Champions | SPA 1502 Expedição Entradas (funil 474: Material em trânsito → Remessa recebida/Conferência → Conferida/Liberada → Enviado/Entregue Estoque-Triagem) — **sem robô de etapa** | **[PARCIAL]** importar NF cria lote `recebido` **[CONSTRUÍDO]**; conferência por volume/balança/scan **[CONSTRUÍDO]**. Avaria por volume, fornecedor e pedido de compra como campos ligados (hoje texto livre) e e-mail automático ao fornecedor **[A CONSTRUIR]**. |
| **P29 Triagem / controle de qualidade** | **Coordenador de Estoque e Triagem**, Especialistas de Triagem · SP | **Estoki** | Abrir e comparar o físico com a **O.S.** (quantidade, tamanho, cor, qualidade), amostragem AQL, fotos obrigatórias, até 4 repescagens; prioridade: 1º eventos, 2º prazo curto, 3º restante (a ordem vem de Compras, V5-26). A triagem é feita **antes** da gravação porque a importadora não troca depois de personalizado; devolução só sem personalização e **na embalagem original** (não jogar o saco fora antes da triagem OK). **Reprovou (RN-34, V5-10):** abre ocorrência numerada com o fornecedor (OCF) com fotos, motivo padronizado e contagem por peça; o volume fica em quarentena (não grava, não separa, não expede); o pagamento do saldo fica retido; o fornecedor responde em 24 h úteis — sem resposta, coordenador de Compras; em 48 h, diretor (plano-D53). **O Coordenador de Compras decide** (com Estoque e Gravação/Manuseio) entre troca, devolução do lote inteiro (quando a importadora não tem mais peças) ou conserto interno — cobrado do fornecedor por abatimento quando o defeito é de fabricação e ele aceitou (plano-D60). Na XBZ o ressarcimento vira **crédito para compras futuras**. Meta: divergência até 2% ao mês. Toda OCF alimenta a nota do fornecedor. **Aprovou:** registra a **quantidade liberada para personalização**, que vai para a O.S. do Design (peça lisa; regra do dono, 06/12/2026), e libera a gravação e o saldo ao fornecedor (RN-21). | Estoki → `triagem.ok` → Fast, Champions, Finance (saldo); `triagem.reprovada` → Supply (OCF/reposição) | SPA 2178 Recebimento Estoque (funis 1516 Recebimento, 1568 Triagem, 1570 Conserto, 1566 Trocas, 1572 Devolução); BizProc 4762 CQ | **[PARCIAL]** formulário de triagem com AQL e fotos **[CONSTRUÍDO]**, mas aprovar a triagem não muda status nem cria armazenagem (a tabela `eventos_triagem` só tem gatilhos de pontuação e de data de atualização); triagem criada sem lote. OCF, quarentena, retenção do pagamento e crédito XBZ **[A CONSTRUIR]**. Envio da quantidade liberada ao Design **[A CONSTRUIR]** (no Design o campo é digitado à mão; ver P20). |
| **P30 Armazenar e reservar** | Estoquista (só ele guarda/retira nos porta-pallets) · SP | **Estoki** | Etiqueta por volume (QR `VOL-AAMM-NNNNNN`, "volume 1/3…"), endereço (porta-pallet/seção/andar), foto do armazenado, **reserva para o pedido**. O material aprovado fica numa caixa identificada até a vez da gravação. | Estoki → `estoque.armazenado` | SPA 2186 Armazenagem (sem robô); 2194 Inventário | **[PARCIAL]** etiquetas de lote **[CONSTRUÍDO]**; endereçamento manual. Reserva por pedido **[A CONSTRUIR]**: a migration `20240118_stock_reservations.sql` existe no repositório, mas a tabela não existe no banco (dossiê Estoki §3.5); a "reserva" hoje é só o status da posição. |
| **P31 Agendar a gravação** | Coordenador de Gravação · SP | **Fast Gravações V2** | Item triado entra na fila da técnica/estúdio/máquina (Programada / Urgente / Diária, na ordem definida por Compras) com a O.S. completa (arte, posição, cores, quantidade vendida e quantidade liberada pela triagem para personalização — regra do dono, 06/12/2026) vinda do Design. **Só entra se o material estiver liberado pela triagem.** Estoki separa e entrega na gravação (já desembalado e contado), com bip e aceite (RN-33/RN-35). | Estoki → `triagem.ok` + Design `os.fechada` → Fast → `gravacao.agendada` | 20 SPAs de Gravação. Funil Planejamento das técnicas principais: Criar agendamento → Material agendado → Urgente → Diária → **Em gravação → Aprovação da peça piloto → Material finalizado → Material coletado** → Pendências (ordem conferida ao vivo em 06/12; V6 B-08). Técnicas de apoio (telas/clichês, corte, sublimação, decalque, aplicação) usam funil curto: Fila → Agendado → Produção → Finalizado. Funis Studio por máquina FB01–04, LC01–02, ST01–09, TP01–04… — **sem robô de entrada** | **[PARCIAL]** fila/Kanban **[CONSTRUÍDO]** (exercitado: ~650 ordens). A ordem nasce da O.S. do Design e **não sabe se o material chegou** — ligação com a triagem **[A CONSTRUIR]**; fila só por técnica — estúdio, máquina e capacidade **[A CONSTRUIR]**. Ficha técnica de gravação — ver `anexos/FICHA-TECNICA-DESIGN-FAST.md`: o Fast lê a FTPT + a parte do pedido na máquina e aceita ou devolve a O.S. (`os.aceita` / `os.devolvida`); FTPT nova ou mudada chega por `ftpt.validada` / `ftpt.versionada` **[A CONSTRUIR]**. |
| **P32 Gravar (interna)** | Líder de setor e Técnicos (serigrafia, tampografia, laser, UV, DTF, sublimação, hot stamping, prensa térmica…) · Gravação · SP | **Fast** | START da O.S. (hora de início), **peça piloto aprovada e guardada só quando o cliente pediu** (RN-12; sem pedido, a produção segue direto), produção, finalização com quantidade produzida e **perdas** (categoria, foto). **Perdas (RN-13):** até 2% é aceito; acima, **o gravador responsável (interno ou terceiro) repõe ou abate**; aviso a Compras e ao vendedor. A sobra para perdas vem da compra: +2% na maioria dos casos e +3% em vidros e porcelanas (regra do dono, 06/12/2026; substitui a pergunta Q23 sobre tiragem). Material coletado no estúdio pela Triagem/Estoque. | Fast → `gravacao.concluida` (+ `gravacao.perda`) → Estoki, Champions, Supply | Funil Studio "Aprovação \| Peça Piloto"; BizProc "Aviso de Perdas" | **[PARCIAL]** Em Produção/Finalizado com operador e perdas **[CONSTRUÍDO]**. Peça piloto **[A CONSTRUIR]** no Fast (nenhuma ocorrência de "piloto" no código); hoje a aprovação passa pelo fluxo n8n que manda a foto ao grupo do Bitrix (V6 C-05). Aviso de perda a Compras e ao vendedor **[A CONSTRUIR]** (o único aviso automático de perda é o da manutenção, `notify_loss_risk`). Ficha técnica de gravação — ver `anexos/FICHA-TECNICA-DESIGN-FAST.md`: acerto de máquina aprovado (`gravacao.setup_aprovado`), parâmetros reais registrados receita aprovada devolvida ao Design (`receita.aprovada`) e proposta de ajuste da FTPT ao Gifts (`ftpt.ajuste_proposto`) **[A CONSTRUIR]** (o Fast tem só o cadastro básico de técnicas e máquinas). |
| **P32b Gravação externa (terceirizada)** | Compras (gravadora) + Logística + Estoque | **Supply** (O.S./ordem à gravadora) + **Loggi/Lalamove** (ida e volta) + **Estoki** (saída e novo recebimento) + **Finance** (pagamento) | **Duas rotas (V2-OP-10):** (a) estoque Promo → gravadora (sai do Estoki); (b) fornecedor → gravadora direto — o liso não passa pela triagem antes; a conferência acontece na volta, contra a O.S. Em ambas: o Supply emite a **ordem de serviço/compra à gravadora**; **saída e retorno com romaneio e contagem de peças nos dois sentidos**, e diferença vira ocorrência contra quem estava com o material (V5-29); na 1ª peça, Compras compara a foto com o layout aprovado e só então libera o resto; peça gravada com defeito → a gravadora refaz e Compras aprova. O Supply pede o **pagamento ao Finance** (`pagamento.solicitado`) com a mesma alçada do fornecedor; antes de pagar, o Financeiro audita: o serviço foi feito, não foi pago antes, o valor é o combinado (pipeline de Auditoria do Contas a Pagar; V6 A-07). Volta como nova coleta → recebimento → triagem contra a O.S. | Supply → `gravacao_externa.enviada`; Loggi → `coleta.realizada`; Supply → `pagamento.solicitado` → Finance | SPA 2226 funil 1612 Gravação Externa (desenho, com etapa "Pagamento", só na externa); a cotação de gravação (1594) não cria ordem de compra | **[A CONSTRUIR]** Ficha técnica de gravação — ver `anexos/FICHA-TECNICA-DESIGN-FAST.md` (a gravadora externa recebe a mesma ficha pelo Supply) **[A CONSTRUIR]**. |
| **P33 Manuseio e embalagem** | **Coordenador de Manuseio**, Operadores de Seladora/Shrink, Embaladores · SP | **Fast** (dono do manuseio, "braço da gravação" — plano-D32) | Kit, montagem, selar, shrink, contagem, repescagem, peça piloto do kit (só se o cliente pediu), registro de perdas; agenda por pessoa e bancada; **START/STOP com hora** em cada tarefa; dúvida → chama o coordenador; checklist de insumos; pendências padrão: material não liberado pela triagem e falta de insumo (pipeline de Manuseio no servidor; V6 A-09). O cronograma do dia vem de Compras (V5-26). Liberado para coleta pela expedição. | Fast → `manuseio.concluido` → Estoki, Champions | SPA 1518 Manuseio (funil 492 Planejamento Times; Manu 01–10: Fila → Em Manuseio → Peça Piloto → Finalizado → Registro de Perdas → Liberado Coleta) — sem robô | **[PARCIAL]** tarefa de embalagem que nasce sozinha com checklist e SLA **[CONSTRUÍDO, SEM TESTE]** (no banco; nunca exercitada). START/STOP por tarefa e cronograma vindo do Supply **[A CONSTRUIR]**. O manuseio é guiado pela planilha diária (`Manuseio - dd-mm-aaaa.xlsx`). |
| **P34 Pedido completo e romaneio** | Coordenador de Expedição (Saída) · SP | **Estoki** | Quando **todos os itens** do pedido estão gravados/embalados: separação, agrupar itens do pedido, contagem, volumes e peso reais → romaneio; **presente do comprador**: o vendedor escolhe no pedido, com a gestão, conforme o valor e sem repetir; sai do estoque de presentes com etiqueta nominal, lacrado, por cima na caixa, com etiqueta verde "PRESENTE" e foto (V5-32; pipeline "Expedição – Saída", V6 A-10); BOX de saída (16 boxes). **Pedido incompleto na hora de despachar:** a Gestão Administrativa decide entre mandar parcial (exige a marcação "faturar parcial", plano-D17) ou esperar completar; enquanto espera, o material fica na prateleira de pendências (V5-16). | Estoki → `pedido.completo` + `romaneio.pronto` → Loggi (frete final), Finance (faturar), Champions | SPA 1506 Expedição Saídas (funil 476: Material liberado → Contagem → Agrupar itens → Reagrupado → Seleção de presente do comprador → Relatório final → Impressão NF/Etiquetas → Conferência final → Box → Coletado); BizProc 4618 Conferência, 4622 Somar volumes | **[PARCIAL]** picking e romaneio **[CONSTRUÍDO]** no Estoki, sem vínculo com o pedido do Champions (pedidos e clientes digitados à mão no Estoki). Presente do comprador e decisão de parcial **[A CONSTRUIR]**. |

---

## FASE 6 — FATURAR E EXPEDIR

**Como o faturamento se encaixa no modo fiscal (regra do dono, plano §4.1 e plano-D16; pipelines do servidor, V6 A-01).** O Finance libera o faturamento **antes de despachar**, mas o documento que acompanha a carga depende do modo fiscal do pedido:
- **"Remessa + venda após a entrega"** (padrão herdado do Bitrix): a carga sai com **NF de simples remessa** (P36). **Depois da entrega**, o Closer faz o pós-venda, **confirma com o cliente a data e o meio de pagamento** e só então pede ao Financeiro a **NF de venda e o boleto** (P42 → P40). A NF de venda sai até 3 dias após a entrega; o boleto conta da entrega completa.
- **"Venda na saída"**: a **NF de venda e o boleto** saem já na expedição (P36); o boleto conta da saída.
- O PDF da proposta no n8n já diz "Pagamento após a entrega" (V6 §3). Loggi e Estoki pedem "documento fiscal de saída" conforme o modo, nunca "a NF".
- **CONFLITO — ver Parte 10:** quem define o modo (padrão por cliente, plano-D16 × escolha obrigatória do vendedor sem padrão, RN-18). **CONFLITO — ver Parte 10:** a **venda à ordem** em uso com o Sicoob desde 2026 (a Brasil Marcas emite a simples remessa, CFOP 5.923/6.949, e outra empresa do grupo emite a NF de venda, 5.120/6.102) contradiz o plano-D19 ("não existe modo triangular"); se continuar, o Finance precisa de um 3º modo fiscal (V5-14).

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P35 Cotar o frete final** | Coordenador de Logística · RV | **Loggi** | Recotação com peso/volumes reais do romaneio; seleção por preço/prazo/performance. **Toda cotação de frete de saída precisa de aprovação da Gestão Administrativa** até o dono definir um valor de alçada (regra de 2024; DD-13). Teto do frete pago pela Promo conforme a política de 05/11/2026 (ver P07). Urgente ou evento com poucos volumes: cotar também **aéreo** (Melhor Envio, com minuta) e **ônibus** (V5-36). Modais previstos no desenho do dono: transportadora, Lalamove, ônibus, BlaBlaCar e aéreo, com até 3 trechos por envio e **nota de 1 a 10 do frete dada pelo coordenador** (pipelines de Logística no servidor; V6 A-11). Uma cotação pode juntar vários pedidos do mesmo cliente, com o frete rateado pelo valor de cada item (V5-16). Lalamove para entrega urbana; retirada FOB pelo cliente. | Estoki `romaneio.pronto` → Loggi → `frete.selecionado` → Finance (documento fiscal), Estoki | SPA 1218 Cotações (robô 1110 "Transporte Selecionado" → cria Acompanhamento 1230 + NF 1470/1474 + Lalamove). O painel legado de Cotações cria a NF de simples remessa pendente ao aprovar o frete (V5-08). n8n "Cotação Automatica LOG" cota este passo. | **[PARCIAL]** Cotação Multi-Canal do Loggi **[CONSTRUÍDO]**, sem vínculo com pedido; a seleção não grava nem chama ninguém. A cotação com **Jamef (em homologação), Braspress, Total Express, FedEx, Rodonaves e Melhor Envio já existe no n8n** (fluxo "Cotação Automatica LOG", `lLI5ZgwntfyjVy8w`; V6 C-04/C-07); falta o Loggi herdar. Aprovação da cotação, ônibus/BlaBlaCar/aéreo e nota do frete **[A CONSTRUIR]**. |
| **P36 Documento fiscal de saída (e NF de venda + boleto no modo "venda na saída")** | **Financeiro – Faturamento e Contas a Receber** · RV | **Promo Finance V2** (NF via Bling por empresa emissora; boleto por banco/Asaas) | Valida dados de faturamento (pedido de compra do cliente), escolhe o CNPJ emissor (3 empresas do grupo, tabela `empresas` do Finance, plano-D18) e aplica o **modo fiscal do pedido** (quadro acima): simples remessa, ou NF de venda + boletos conforme as parcelas aprovadas no crédito. Se o cliente exige valor máximo por nota, o pedido é dividido em várias notas, sem partir itens; o cliente valida o espelho da nota antes da emissão; uma nota pode juntar vários pedidos do mesmo cliente (V5-16). Envia os documentos ao cliente **pelo Zapp** (e-mail e WhatsApp); janela de cancelamento de 24 h. | Loggi `frete.selecionado` + Estoki `pedido.completo` → Finance → `nf.autorizada` → Estoki (libera despacho), Loggi, Champions | SPAs 1474 NF Faturamento / 1470 Simples Remessa (robôs → n8n `nfe-bling`); 1238 Boleto (emissão manual) | **[PARCIAL]** a NF real sai do **Painel Financeiro da VPS** (n8n + Bling), sistema legado cujas regras o Finance precisa absorver (plano-D30). No Finance V2, emissão de NF **[A CONSTRUIR]**: a tela está **desligada de propósito** e avisa "Emissão indisponível: a integração SEFAZ ainda precisa ser homologada" (`Promo_Finance_V2/src/components/nfe/NovaNFeForm.tsx:219,477`); o simulador antigo ficou no código sem tela que o chame (V2-OP-05). Boleto/PIX Asaas **[CONSTRUÍDO, SEM TESTE]**: o código aponta para a **API de produção** do Asaas (`supabase/functions/asaas-proxy/index.ts:44,166-171`), atrás de um interruptor, e nunca foi configurado; ligar exige a chave do dono e um teste com 1 boleto (V2-OP-06). Modo fiscal no pedido e divisão de nota **[A CONSTRUIR]**. |
| **P37 Despachar** | Coordenador e Auxiliares de Expedição (Saída) · SP | **Estoki** (conferência final, etiqueta, BOX, coleta) + **Loggi** (registro do despacho) | Conferência final, etiquetas, documento fiscal anexado, coleta pela transportadora/Lalamove ou retirada. NF de transporte em 2 vias (uma assinada pelo motorista), Mini DANFE em porta-nota, foto da coleta e dos documentos do motorista anexadas ao pedido (pipeline "Expedição – Saída"; V6 A-10). Coletas separadas em futura / diária / atrasada (funil 1476 do Bitrix). | Finance `nf.autorizada` → Estoki → `pedido.despachado` → Loggi, Champions | SPA 1506 (entrada pela NF emitida) + Box 1510 | **[PARCIAL]** registro de despacho no Loggi **[CONSTRUÍDO]**, mas exige a NF digitada à mão (ligação Finance → Loggi/Estoki **[A CONSTRUIR]**). Foto da coleta e via assinada **[A CONSTRUIR]**. |
| **P38 Rastrear** | Logística · RV | **Loggi** | Em trânsito / risco de atraso / atrasado (faixas que se movem por data); ocorrências (extravio, avaria, SEFAZ, atraso, local errado, ônibus não descarregou); mercadoria retida na SEFAZ: a Logística resolve com a SEFAZ da cidade e avisa o Financeiro (V5-36); aviso ao vendedor e ao cliente **pelo Zapp**; página pública `/rastrear`. Os critérios de "entrega em risco" e "atrasada" do Painel Logístico legado devem ser reproduzidos (V5-08). | Loggi → `entrega.status` → Champions; → Zapp (cliente) | SPA 1230 Acompanhamentos (só Rodonaves a cada 2 h; faixas não se movem por prazo) | **[PARCIAL]** Rodonaves (sincronizar/webhook) e Melhor Envio por consulta **[CONSTRUÍDO]**; demais manual. Aviso ao cliente pelo Zapp **[A CONSTRUIR]**: o WhatsApp sai direto da Evolution. |
| **P39 Entregar e comprovar** | Logística | **Loggi** / **Lalamove** | Comprovante de entrega (foto/assinatura), data de entrega; confirmação de volumes e de quem recebeu. **Reentrega (RN-14):** paga quem errou — cliente (endereço ou recusa), Promo (cadastro), transportadora (falha). | → `pedido.entregue` → Champions (abre o pós-venda, P42), Finance (gatilho do vencimento conforme o modo fiscal), Singu (ativa cliente) | SPA 1230 "Material Entregue" → robô 4436 manda comprovante ao vendedor (URL de teste) → 1234 Entregas | **[PARCIAL]** upload de comprovante **[CONSTRUÍDO]**; evento `pedido.entregue` para Champions/Finance/Singu **[A CONSTRUIR]**. |

---

## FASE 7 — DEPOIS DA ENTREGA

| Passo | Quem | Sistema ALVO | O que acontece | Entra → Sai | Bitrix24 (antes) | HOJE |
|---|---|---|---|---|---|---|
| **P42 Pós-venda, confirmação do pagamento e NPS** *(vem antes de P40 no modo "remessa + venda após a entrega")* | Closer / CS · Comercial · RV | **Champions** + **Zapp** | A entrega registrada no Loggi **abre a tarefa de pós-venda** no Champions para o closer (em 2024 a Logística confirmava a entrega e mandava o pós-venda ao vendedor; V5-40). Pipeline do dono "Comercial – Closer – Pós-Venda" (V6 A-01): **Material entregue** → 1) pós-venda com checklist → 2) **validar com o cliente a data e o meio de pagamento** → 3) **pedir ao Financeiro a emissão da NF de venda e do boleto** (no modo "remessa + venda após a entrega"). Depois: pesquisa NPS, registro de satisfação, oportunidade de recompra. **Defeito depois da entrega (RN-26):** caso a caso pelo gestor comercial, sempre com fotos, e a decisão (repor, abater, recusar, quem paga) vira alteração do pedido ou nota de crédito. | Loggi `pedido.entregue` → Champions → Zapp (pesquisa); Champions → pedido de NF de venda + boleto → Finance | Negócio funil 0 Pós-venda (nada cria cartão); os pipelines de Contas a Receber (Boleto, Cobrança, Transferência) do servidor começam com o gatilho "COMERCIAL – CLOSER – PÓS VENDA" | **[PARCIAL]** telas de NPS, CS 360° e renovações **[CONSTRUÍDO]** (exercitadas com dados de teste). Abertura automática do pós-venda pela entrega, confirmação de data/meio de pagamento e pedido de NF de venda + boleto ao Finance **[A CONSTRUIR]**. |
| **P40 Emitir NF de venda e boleto, cobrar e dar baixa** | Financeiro – Contas a Receber · RV | **Finance** + **Zapp** | No modo "remessa + venda após a entrega", emite a NF de venda (até 3 dias após a entrega) e o boleto (14 dias, contados da entrega completa; até 3x só acima de R$ 5.000) a pedido do Closer (P42), envia por e-mail e WhatsApp e acompanha (aguardando / atrasado / reagendar). Régua (lembrete → vence hoje → vencido 1/3/7 dias → negociação → jurídico/protesto) enviada pelo Zapp. **Antes da primeira mensagem de cobrança, o vendedor da carteira é avisado no Champions** e pode pedir para falar antes com o cliente; a coordenadora financeira recebe os alertas de erro de pagamento e de vencidos; negativar só com decisão do dono (regra de 2024; V5-15). Boleto vencido há 15 dias ou mais bloqueia nova venda a prazo (RN-09). Baixa por conciliação (extrato OFX/Open Finance, webhook do banco/Asaas). | Finance → `titulo.pago` / `titulo.vencido` → Champions (vendedor vê), Singu (risco do cliente) | SPA 1238 funil 1452 Status Pagamento (nenhum robô move por data); conciliação 1432 sem robô; operação nas planilhas ReceberBD | **[PARCIAL]** régua de cobrança e conciliação **[CONSTRUÍDO, SEM TESTE]** (nenhuma execução registrada). Aviso ao vendedor antes de cobrar, NF de venda a pedido do pós-venda e bloqueio por vencido **[A CONSTRUIR]**. |
| **P41 Pagar frete e conciliar transportadora** | Logística + Contas a Pagar | **Loggi** → **Finance** | Fatura da transportadora conferida (peso cotado × cobrado, por nº de cotação); a Rodonaves fatura de 15 em 15 dias (V5-36); pedido de pagamento ao Finance (mesma alçada do fornecedor). Diferença de frete absorvida até 10% é a pergunta Q55 (pendente). | Loggi → `pagamento.solicitado` → Finance | SPA 1226 Pagamentos Log — **fora da alçada do Contas a Pagar** | **[A CONSTRUIR]** (LO-24/25). |
| **P43 Ocorrências, trocas e devoluções** | Closer abre; Estoque/Triagem trata; Compras aciona fornecedor | **Champions** (ocorrência) → **Estoki** (`/trocas`) → **Supply** (fornecedor) → **Loggi** (reversa) | Defeito/falta/troca: logística reversa, triagem, conserto ou reposição. Troca e devolução ao fornecedor só antes da gravação; depois é problema interno (RN-34, RN-13, RN-14). Listas padrão de pendência (falta no fornecedor, defeito da importadora, do fabricante e da gravação, com sub-motivos) e de motivo de transporte interno (8 tipos) estão no servidor (`Bitrix24\Projeto Bitrix 2026\00 - Tipos de Pendências - Tarefas.xlsx`, `Motivos de Transporte - Interno.xlsx`; V6 A-14). | Champions → `ocorrencia.aberta` → Estoki/Supply/Loggi | SPA 2178 funis 1566 Trocas / 1572 Devolução | **[PARCIAL]** `/trocas` **[CONSTRUÍDO]** no Estoki; ocorrência no Champions e ligação com Estoki/Supply **[A CONSTRUIR]**. |
| **P44 Comissão** | Champions apura; DP V3 leva à folha; Finance paga; Coordenador aprova | **Champions** → **DP V3** / **Finance** | **Regra RN-02 / plano-D10:** a comissão nasce **provisionada na formalização** (P17) e **consolida 15 dias depois do pedido**. Cliente cancelou antes dos 15 dias → a provisão é cancelada. Cancelou depois → **estorno total** no mês corrente. É o único estorno: atraso de pagamento do cliente, pagamento parcial e redução de quantidade não mexem na comissão. **Base:** % sobre a venda **sem frete** (RN-01). Meta e ranking contam na data da formalização (RN-25). O SDR recebe uma vez, na primeira compra (RN-03). Os percentuais do closer e do SDR estão pendentes (plano-D41). A comissão firme vai para a folha pelo DP V3 (evento `comissao.apurada` → DP V3, Finance — plano §5.3). Nota: a lição do caso de vendas forjadas de out/2026 foi "comissão só depois do título pago"; o plano-D10 de 26/11 é posterior e é a regra vigente — registrado na Parte 10 (V5-02). | Champions → `comissao.apurada` → DP V3, Finance → `comissao.paga` | Campos de comissão no Negócio | **[DEFEITO]** o Champions gera a comissão quando a venda vira `won`/`completed` (`Promo_Champions_V2.1/supabase/migrations/20261013130000_comissao_regras_e_split_sdr.sql:32-36`), e não na formalização com consolidação em 15 dias (RN-02); venda aprovada pelo botão "Aprovar" (`closed`) não gera comissão. Aprovação da comissão no Champions **[CONSTRUÍDO]**. Envio ao DP/Finance **[A CONSTRUIR]** (o Finance não tem tabela de comissão). |
| **P45 Recompra e carteira** | Closer / Coordenador | **Singu** + **Champions** | A compra volta ao Singu (`registrar_pedido_erp`): ativa o cliente, zera o relógio de inativação, alimenta RFM e histórico; sem compra há 6 meses o cliente volta ao rodízio (RN-03). Antes de ligar, carregar o histórico de compras por CNPJ a partir do Champions (não do Bitrix), senão o rodízio tira cliente ativo do closer (plano-D42, carga em produção que o dono aprova). | Champions → `pedido.entregue`/`pedido.faturado` → Singu | Campo "Cliente ativado?" | **[PARCIAL]** a porta de entrada no Singu (`registrar_pedido_erp`) **[CONSTRUÍDO, SEM TESTE]**: existe no código e no banco, só para chamada entre sistemas (`Singu_V2/supabase/migrations/20260924153509_rodizio_bloco1_erp_contract.sql:1-77`), e nenhum sistema a chama. Chamada pelo Champions a cada pedido **[A CONSTRUIR]** (nenhuma referência no Champions; V1 A-01). |

---

## 3.9 Variações da jornada

| Situação | O que muda |
|---|---|
| **Cliente recorrente (2ª venda em diante)** | P16 é automático se o cliente está ativo, sem atraso, dentro do limite e com consulta de até 90 dias; acima do limite ou consulta vencida, o Finance reconsulta (RN-08). HOJE o Champions só pede crédito na 1ª venda. |
| **Cliente novo ou reativado** | 50% de sinal + 50% na entrega; a produção só começa com o sinal confirmado (RN-07). **CONFLITO — ver Parte 10** (30% de entrada no pipeline de crédito do servidor e na regra de 2024). |
| **Crédito reprovado / cliente inadimplente** | Boleto vencido há 15 dias ou mais, ou restrição: só pagamento antecipado até regularizar (RN-09); o pedido não segue para P17 até a condição estar resolvida. |
| **Cancelamento pelo cliente (RN-11)** | Antes da compra ao fornecedor (`compra.criada`): cancela sem custo e o sinal é devolvido. Depois que o material foi comprado: não pode cancelar. Cancelamento antes dos 15 dias da comissão cancela a provisão; depois, estorno total (RN-02). |
| **Tipo de pedido** | Padrão, evento, urgente, amostra ou reposição (V5-33). **Prazo curto / urgente:** precisa de autorização da direção (regra 2024); entra nas filas "Urgente" do Design, Estoki e Fast. **Evento** tem data própria; abaixo do prazo mínimo, o vendedor consulta Compras antes de prometer. |
| **Amostra** | Só com aprovação do Diretor. Alguns fornecedores limitam (ex.: SPOT, 1 por referência/cor — regra do fornecedor, não da Promo; V5-35). Segue Compras → Logística → Expedição sem gravação (ou com). Sistema dono: Champions (pedido de amostra) — **[A CONSTRUIR]** (Estoki não tem amostras comerciais). |
| **Pedido pelo portal Sicoob** | Cooperativa compra no site Brindes Sicoob V2; o pedido deve entrar no Champions como pedido do vendedor da carteira e seguir a mesma jornada a partir de P14 (DD-19). Hoje o portal faz orçamento, aprovação, arte, parcelas e NF por conta própria e não entrega a nenhum sistema. **Venda à ordem** (duas notas de duas empresas do grupo para o mesmo pedido): **CONFLITO — ver Parte 10** (plano-D19 diz que não existe modo triangular). |
| **Entrega em várias filiais** | Regra antiga plano-D6 (Negócio Distribuído) — **o dono mandou descartar**. |
| **Retirada pelo cliente (FOB)** | P35–P38 viram "agendar retirada" no Estoki/Loggi; documento fiscal e liberação do BOX continuam. Retirada em transportadora exige carta de autorização. |
| **Pedido incompleto na hora de despachar** | A Gestão Administrativa decide entre mandar parcial (exige a marcação "faturar parcial" no pedido, plano-D17) ou esperar completar; o material espera na prateleira de pendências. O boleto conta da entrega total, salvo faturamento parcial marcado (V5-16). |
| **Cliente exige valor máximo por nota** | O Faturamento divide em várias notas, com itens inteiros; o cliente valida o espelho antes (V5-16). |
| **Material pronta-entrega sem gravação (só manuseio ou nem isso)** | Pula P31–P32; vai da triagem direto ao manuseio ou à expedição. |
| **Gravação perdeu peças acima da sobra comprada (+2% ou +3%)** | Até 2% é aceito; acima, **o gravador responsável (interno ou terceiro) repõe as peças ou abate do valor** (RN-13). A compra extra pelo Supply só acontece com esse custo cobrado de quem errou; volta para P26. |
| **Reentrega (RN-14)** | Paga quem errou: cliente (endereço ou recusa), Promo (cadastro), transportadora (falha). |
| **Defeito depois da entrega (RN-26)** | Caso a caso pelo gestor comercial, sempre com fotos; vira alteração do pedido ou nota de crédito. |
| **Insumos internos (não revenda)** | Suprimentos internos e patrimônio são controlados no **Finance** (RN-32); compra e reposição passam pelo **Supply** como solicitação interna; o Estoki é só produto para venda. Sem par no Compras 2.0 do Bitrix (SPA 1370 Suprimentos). **[A CONSTRUIR]** |

## 3.10 Linha do tempo em dias (referência)

Prazo padrão de entrega combinado com o cliente: **21 a 30 dias** (regra comercial de 2024; o n8n usa 15 dias — pergunta Q24, pendente). Distribuição de referência para um item pronta-entrega liso gravado na Fast (prazos internos citados nos planos; **NÃO VERIFICADO** como medição real):

| Dia | Passos |
|---|---|
| Dia 0 | P13 aprovação → P14 pedido → P15 dados |
| Dia 0–Dia 1 | P16 crédito (aprovação do Finance em até 2 h úteis, RN-16) → P17 formalização → P18 itens → P19 data-limite de despacho definida pela Logística |
| Dia 1–Dia 2 | P20 fechamento da O.S. (fila Programado/Urgente/Diário; o SLA de 8 h é do layout, P08) ∥ P21–P23 cotação (até 8 h úteis, RN-16), compra, sinal |
| Dia 2–Dia 5 | P24–P27 separação no fornecedor, coleta (XBZ Cambuci via Lalamove no mesmo dia; transportadora 2–5 dias) |
| Dia 5–Dia 6 | P28 recebimento (chegada < 30 min, conferência < 1 h, divergência < 4 h — plano Estoki; permanência máxima no recebimento 4 h, plano-D51) → P29 triagem (8 h) → P30 armazenagem; saldo ao fornecedor liberado após triagem aprovada (RN-21) |
| Dia 6–Dia 12 | P31–P33 gravação e manuseio (fila por técnica; laser 24 h, manuseio 8 h, plano-D51) |
| Dia 12–Dia 13 | P34 romaneio → P35 frete → P36 documento fiscal de saída → P37 despacho (expedição 24 h, plano-D51) |
| Dia 13–Dia 21 | P38–P39 transporte e entrega |
| Entrega + até 3 dias | P42 pós-venda → NF de venda e boleto (modo "remessa + venda após a entrega", plano-D16) |
| Entrega completa + 14 dias | P40 vencimento do boleto à vista (RN-10); até 3x só acima de R$ 5.000; cliente novo paga 50% antes da produção e 50% na entrega (RN-07) |

**Prazos máximos decididos pelo dono (RN-16, horas úteis):** lead 1 h · cotação de Compras 8 h · layout do Design 8 h · aprovação do Finance 2 h. Estourou → alerta ao gestor da área e "Atrasado" na linha do tempo do pedido.

**Régua de prazo de toda tarefa** (desenho do dono, `Bitrix24\Projeto Bitrix 2026\00 - Prazos de Tarefas.xlsx`; V6 A-13): **prestes a vencer** (2 dias antes) → **hoje** → **vencido** (+1 dia, avisa o coordenador) → **atrasado** (+2, coordenador e diretor) → **risco iminente** (+3, coordenador e diretor). Vale para os cartões de todos os sistemas. HOJE: **[A CONSTRUIR]**.


---

# PARTE 4 — LINHA DO TEMPO POR DEPARTAMENTO

Para cada departamento: **missão**, **sistema principal**, **o kanban** (etapas em ordem) — como foi desenhado no Bitrix24 e como deve ficar no sistema próprio —, **o que entra e o que sai** (de qual departamento/sistema), **rotina**, **regras e processos do dono** e **situação da construção hoje**.

Fontes: `anexos/BITRIX24-LINHA-DO-TEMPO.md` §3 (kanbans, robôs, responsáveis de nov/2026 e mar/2026), `anexos/ORGANOGRAMA.md` (taxonomia de departamentos de 2026, cargos, polos), dossiês `sistemas/*.md` §4 e §7, processos do servidor (`PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx`, pipelines de Compras, Logística, Financeiro, Manuseio e Expedição em `\\192.168.1.200\Gestão\40 - SISTEMAS\`, POPs de Artes, `processos_logistica.pdf`); regras do dono RN-01..RN-36 e decisões plano-D1..plano-D60 (`Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md`); **departamentos e usuários do Bitrix ao vivo, lidos em 06/12/2026** (`~/projetos/_tmp/claude/manual/validacao/bx/dept.json` e `users_*.json`); validações V1, V2, V3, V5 e V6 de 06/12/2026 (`~/projetos/_tmp/claude/manual/validacao/`).

**Como ler "Hoje":** nenhum sistema está em produção; todos estão em implantação. "Hoje" avalia a **construção**, com 5 marcas: **[CONSTRUÍDO]** (existe e já foi exercitado), **[CONSTRUÍDO, SEM TESTE]**, **[PARCIAL]** (diz o que falta), **[A CONSTRUIR]**, **[DEFEITO]** (diz o quê e onde). Tabela vazia e dado de teste não são falha. O detalhe com prova (arquivo:linha) de cada passo está na Parte 3.

> **Sobre os nomes de pessoas:** chefes e equipes abaixo vêm do **Bitrix ao vivo em 06/12/2026** (27 departamentos, 58 usuários ativos; uma pessoa pode estar em mais de um departamento). Nomes de anos anteriores aparecem só como histórico. A lista definitiva de pessoas deve vir do DP V3 quando ele for carregado com a estrutura real (RN-31).

## 4.0 Os departamentos: Bitrix ao vivo (27) × taxonomia 2026

A taxonomia de 2026 tem **23 departamentos de operação** (tabela do mapa abaixo); a planilha oficial "00 - Departamentos" (v3, 15/08/2026) conta **24 grupos**, porque inclui **Contabilidade (futuro — Lucro Real)** (V5-41). O Bitrix ao vivo tem **27 departamentos**, com outra divisão (V3 C-05). Correspondência:

| ID Bitrix | Departamento no Bitrix (06/12/2026) | Subordinado a | Chefe no Bitrix | Ativos | Taxonomia 2026 (# do mapa) |
|---|---|---|---|---|---|
| 1 | Promo Brindes | — | — | 4 | Diretoria (raiz da empresa) |
| 48 | Comercial - Closer | Promo Brindes | — | 10 | #3 Closer |
| 146 | Comercial - SDR (Prospecção) | Comercial - Closer | — | 0 | #2 SDR |
| 154 | Comercial - Inteligência de Dados | Comercial - Closer | — | 0 | #1 Inteligência de Dados |
| 12 | Arte - Criação (Design) | Promo Brindes | Heloisa Santos | 2 | #4 Artes – Criação |
| 166 | Arte - Final (Fechamento de O.S) | Promo Brindes | Matheus Santos | 1 | #5 Artes – Fechamento de O.S. |
| 144 | Compras | Promo Brindes | — | 3 | #6 Compras |
| 156 | Logística | Promo Brindes | Andressa Galvão | 3 | #7 Compras – Logística **e** #15 Logística – Entrega |
| 84 | Estoque e Tiragem (assim no Bitrix; é Triagem) | Promo Brindes | — | 2 | #8 Estoque e Triagem |
| 642 | Expedição - Entrada | Promo Brindes | Gabriel Souza | 3 | #9 Expedição – Recebimento |
| 88 | Expedição - Saída | Promo Brindes | Wesley | 3 | #10 Expedição – Saída |
| 162 | Auditoria, Gestão de Produtividade e Patrimônio | Promo Brindes | Danila Silva | 1 | #11 Financeiro – Controladoria |
| 160 | Financeiro - Contas a Pagar | Fin. Faturamento e CR | Danila Silva | 2 | #12 Contas a Pagar |
| 158 | Financeiro - Faturamento e Contas a Receber | Promo Brindes | Danila Silva | 4 | #13 Faturamento e Contas a Receber |
| 82 | Gravação | Promo Brindes | Deive Silva | 2 | #14 Gravação |
| 142 | Serigrafia | Gravação | — | 2 | #14 (técnica) |
| 150 | Laser | Gravação | — | 3 | #14 (técnica) |
| 152 | Tampografia | Gravação | — | 0 | #14 (técnica) |
| 190 | Dtf | Gravação | — | 1 | #14 (técnica) |
| 140 | Manuseio e Embalagem | Promo Brindes | Ana Maria | 11 | #16 Manuseio e Embalagem |
| 168 | Departamento Pessoal | Recursos Humanos | — | 1 | #18 Departamento Pessoal |
| 148 | Recursos Humanos (Gestão de Talentos) | Promo Brindes | — | 1 | #19 RH – Gestão de Talentos |
| 68 | Tecnologia e Processos | Promo Brindes | — | 7 | #20 Tecnologia e Sistemas |
| 164 | Manutenção, Conservação e Limpeza | Promo Brindes | — | 0 | #21 Manutenção **e** #22 Limpeza |
| 574 | Terceirizados - Free Lance | Promo Brindes | — | 1 | não é departamento: situação do colaborador (campo no DP V3) |
| 138 | Ex-Colaboradores | Promo Brindes | — | 2 | não é departamento: situação do colaborador (campo no DP V3) |
| 646 | [API TEST] Depto Help Desk | Promo Brindes | — | 0 | teste técnico; sem correspondência |
| — | (não existe no Bitrix) | — | — | — | #17 Marketing, #23 Importação, Contabilidade (futuro) |

**Pontos para o dono decidir (registrados na Parte 10):** (1) o DP V3 vai usar a taxonomia (23/24) ou a divisão do Bitrix (27)? (2) Logística e "Manutenção, Conservação e Limpeza" são um departamento cada no Bitrix e dois na taxonomia. (3) **Nenhum SDR nem pessoa de Inteligência de Dados está ativo**; hoje quem prospecta é Gabriel, lotado em Tecnologia como "Prospecção de Empresas" (V3 C-05, L-04).

## Mapa: departamento → sistema principal → fase da jornada

| # | Departamento (taxonomia 2026) | Polo | Sistema principal | Sistemas de apoio | Passos da jornada (Parte 3) |
|---|---|---|---|---|---|
| 1 | Comercial – Inteligência de Dados | RV | Promo Lux V2 → SINGU V2 | Sales Machine | P01 |
| 2 | Comercial – SDR | RV | Promo Champions V2.1 | Hello V3, Zapp V2, Singu | P03 |
| 3 | Comercial – Closer (Gestor de Carteira) | RV | Promo Champions V2.1 | Promo Gifts V4, Zapp V2, Design, Fuxico, Singu | P02 (coordenação), P05–P18, P42–P45 |
| 4 | Artes – Criação (Design) | RV | Promo Design V2 | Gifts (catálogo e mockup) | P08–P09 |
| 5 | Artes – Fechamento de O.S. | RV | Promo Design V2 | Gifts (regras de gravação), Supply (aprovação), Estoki (quantidade liberada) | P20 |
| 6 | Compras | RV | Promo Supply V2 | Singu (fornecedores), Gifts (produto), Zapp, Finance | P21–P25, P32b, P43 |
| 7 | Compras – Logística (frete de entrada) | RV | Loggi Flow V2 | Lalamove V2, Supply | P25–P27 |
| 8 | Estoque e Triagem | SP | Estoki V2 | Fast, Design | P29–P31 |
| 9 | Expedição – Recebimento | SP | Estoki V2 | Loggi | P28 |
| 10 | Expedição – Saída | SP | Estoki V2 | Loggi, Finance | P34, P37 |
| 11 | Financeiro – Controladoria | RV | Promo Finance V2 | — | auditoria transversal; patrimônio (RN-32) |
| 12 | Financeiro – Contas a Pagar | RV | Promo Finance V2 | Supply, Loggi, DP V3 | P23, P32b, P41 |
| 13 | Financeiro – Faturamento e Contas a Receber | RV | Promo Finance V2 | Champions, Zapp, Bling | P16, P19, P36, P40 |
| 14 | Gravação (Personalização) | SP | Fast Gravações V2 | Design (O.S.), Estoki | P31–P32 |
| 15 | Logística – Entrega ao Cliente | RV | Loggi Flow V2 | Lalamove, Estoki, Zapp | P19 (data-limite), P35, P38–P39 |
| 16 | Manuseio e Embalagem | SP | Fast Gravações V2 | Estoki, Supply (cronograma) | P33 |
| 17 | Marketing | RV | Promo Design V2 (peças) + sites | — | fora do pedido |
| 18 | Departamento Pessoal | RV | Departamento Pessoal V3 | Zapp (comunicados), Sentinela | P44 (comissão na folha) |
| 19 | RH – Gestão de Talentos | RV | DP V3 / Match (DD-09) | Multiplixe (treino), Task Gifts | — |
| 20 | Tecnologia e Sistemas | RV | Fator X V2 + infraestrutura | Sentinela, Visão | — |
| 21 | Manutenção | SP | Fast Gravações V2 (TPM das máquinas) | — | — |
| 22 | Limpeza e Conservação | RV/SP | nenhum (insumos via Supply; controle no Finance, RN-32) | — | — |
| 23 | Importação | RV | Supply (sourcing) + Gifts (catálogo Asia) | — | — |
| — | Contabilidade (futuro — Lucro Real) | — | a definir | — | — |
| — | Diretoria | RV | **sem painel** (DD-08) | Champions (BI vendas), Finance (BI financeiro) | todas |

---

## 4.1 Comercial – Inteligência de Dados (seleção e cadastro do cliente ideal)

- **Missão:** analisar bases de empresas, selecionar as que se encaixam no ICP e cadastrá-las (com contatos) para o SDR prospectar.
- **Cargos:** Analista de Inteligência de Dados, LDR. **Bitrix ao vivo (06/12):** departamento sem ninguém ativo; quem prospecta hoje é Gabriel (Tecnologia, "Prospecção de Empresas"). Histórico: Emy (2023, "Prospecção – Inteligência").
- **Sistema:** **Promo Lux V2** (busca e qualificação) → cadastra no **SINGU V2** (dono). O Lux é operado só pelo coordenador comercial e pela inteligência comercial; o vendedor não usa o Lux (RN-27). Sales Machine V1 a ser portado ao Champions (plano-D21).
- **Kanban Bitrix (SPAs 1316 Empresas, 1320 Fornecedores, 1324 Transportadoras, 1328 Stakeholders):** Filtro/Seleção → Automação (CNPJá / raspagem Instagram / LinkedIn / Google Maps / Agente IA) → Validação → Verificar Duplicidade → Cadastrando → Cadastrado / Já Cadastrado.
- **Kanban ALVO (Lux):** Fonte → Encontrada → Enriquecida (CNPJá, site, redes) → Pontuada no ICP → Validada (humano) → Enviada ao Singu (`NAO_ATIVADO`) → Distribuída.
- **Entra:** listas e fontes públicas. **Sai:** empresa + contatos no Singu → carteira (RN-03).
- **Regra LGPD:** não coletar religião nem outro dado sensível; o cadastro de contatos de 2024 tinha religião, time, signo e perfil — revisar antes de migrar (V5-38).
- **Rotina de toda a empresa (abr–mai/2026, calendário do Bitrix):** todo dia útil, 08:20 reunião da diretoria; das 08:30 às 09:12, conversas de 5 min entre cada vendedor e cada coordenador da operação (Compras, Gravação, Manuseio, Triagem, Logística, Artes/Fechamento, Expedição), em rodízio; 09:20 Compras × Gravação. A agenda do mês é criada no último dia útil do mês anterior. Falta o sistema que gera essa agenda fora do Bitrix (V5-25) — **[A CONSTRUIR]**.
- **Hoje:** **[PARCIAL]** raspagem e pontuação do Lux **[CONSTRUÍDO]**; envio ao Singu **[A CONSTRUIR]** (a única saída do Lux é o Bitrix); trava de CNPJ repetido no Singu **[A CONSTRUIR]** (221 CNPJs repetidos hoje). Ver P01.

## 4.2 Comercial – SDR (prospecção ativa)

- **Missão:** prospectar empresas inativas e do ICP e passar oportunidades qualificadas ao Closer. O SDR só prospecta e recebe comissão uma vez, na primeira compra (RN-03). Diretriz 2026 "5 times de 2 Closers + 1 SDR": **NÃO VERIFICADO** (sem fonte; confirmar com o dono; V3 S-02).
- **Cargos:** Assistente de Vendas – SDR (CBO 3541-25; Jr/Pl/Sr). **Bitrix ao vivo (06/12):** nenhum SDR ativo. Histórico 2024: Róger, Guilherme. Os 2 melhores SDRs do ano viram Closer (pipeline do dono, V6 A-05).
- **Sistema:** **Promo Champions** (`/sdr`, coluna "Ativação (SDR)", cadências, discador), **Hello V3** (ligações), **Zapp V2** (WhatsApp/e-mail); telefones do **Singu**.
- **Kanban Bitrix:** Lead (telefonia, e-mail, Canal Aberto, Whatcrm) com robôs de aviso (na hora, 24 h, ao chefe após 3 dias) → Convertido. SPA 2010 Comercial SDR [não configurada].
- **Kanban ALVO (Champions):** Ativação (SDR) 10% → Qualificado 25% → (passa ao Closer).
- **Regras de prospecção (2024, V5-39):** o gestor define segmento e vendedor; não prospectar empresa com orçamento em andamento nem da carteira de outro vendedor; o portfólio sai do e-mail do dono da carteira; se a empresa exige cadastro de fornecedor, cadastrar a Promo; registro no CRM às 8h e às 17h. Lead parado 15 dias volta ao gestor, com alerta no 10º dia (RN-20).
- **Rotina:** cadência diária de ligações e mensagens; registro de atividade; agendamento para o Closer.
- **Hoje:** **[PARCIAL]** pipeline e motor de cadência do Champions **[CONSTRUÍDO, SEM TESTE]**; Hello → Champions/Singu **[A CONSTRUIR]** (o Hello só conversa com o Bitrix); prazo de 15 dias (RN-20) **[A CONSTRUIR]**. Ver P03.

## 4.3 Comercial – Closer (Executivo de Vendas / Gestor de Carteira)

- **Missão:** atender, orçar, negociar, fechar, formalizar o pedido, acompanhar até a entrega e fazer pós-venda e recompra na sua carteira.
- **Cargos:** Executivo de Vendas – Closer (CBO 5211-05; Jr/Pl/Sr), Coordenador de Vendas (CBO 1423-20). **Bitrix ao vivo (06/12):** Executivos de Vendas Sirlei Mariana, Henrique Silva, Theo Melo, Andriele Santos, Danyelle Paiva, Gabryelly Eduarda, Guilherme França e Vanessa Nunes; Diretor: Joaquim. Histórico 2024 citava também Letícia (não está ativa). Autorização de prazo curto: Vanessa ou Joaquim.
- **Sistema principal:** **Promo Champions V2.1**. Apoio: **Promo Gifts V4** (montar o orçamento), **Zapp V2** (falar com o cliente), **Design** (pedir layout), **Fuxico** (Gmail), **Singu** (dados do cliente).
- **Kanban Bitrix — Orçamento (11 etapas):** ⚠ Solicitações → ⚡ Fazendo → ✨ Solicitação de Layout → ⚡ Revisão de Layout → ⚠ Correção de Layout → ⚡ Revisão do PDF → ✅ Enviar (orçamento + arte ao cliente) → ✳ Negociação (valores/prazos) → ⏱ Acompanhar/Follow Up → ✅ Aprovado → ⚠ Perdido. Prazo de retorno do orçamento pela prioridade em **4 h, 24 h ou 48 h**, com aviso quando estoura (BizProc 4852; V6 B-03).
- **Kanban Bitrix — Negócio funil 30 "Emissão do Pedido" (2026, 5 etapas):** ⚡ Validar Dados → ⚠ Análise Cadastral 1ª Venda → ✅ Aprovado Financeiro / ⛔ Reprovado → ⚠ Desagrupar Itens. **Versão 2025 (12 etapas)** tinha ainda: Gerar PDF do negócio → Revisar → Enviar ao cliente → Aguardando aprovação do cliente → Negócio aprovado → Desagrupado → Enviar pedido a Compras.
- **Pipeline do dono "Comercial – Closer – Pós-Venda" (servidor, V6 A-01):** Material entregue → pós-venda com checklist → **validar com o cliente data e meio de pagamento** → **pedir ao Financeiro a NF de venda e o boleto** (modo "remessa + venda após a entrega"; Parte 3, Fase 6).
- **Técnica no orçamento:** o vendedor só vê técnica com FTPT *validada* ou *em teste* para o produto (regra do dono, 06/12/2026; ver `anexos/FICHA-TECNICA-DESIGN-FAST.md`) — **[PARCIAL]** (ver P07).
- **Kanban ALVO no Champions:** Pipeline: Ativação → Qualificado → Proposta (orçamento enviado) → Negociação → Venda concluída / Perdido (motivo obrigatório: Valor, Prazo, Atendimento, Desistiu da compra — V6 A-03). Pedido: Criado → Aguardando crédito → Crédito aprovado → **Formalizado com o cliente por e-mail** → Em produção (status por item vindos dos outros sistemas — Parte 3, tabela de status) → Faturado → Despachado → Entregue → Pós-venda (data e meio de pagamento confirmados) → NF de venda e boleto → Pago.
- **RACI oficial (nov/2025):** o Closer **executa e aprova** solicitação de orçamento, inserção de dados, pedido de layout, aprovação comercial, negociação, validação cadastral e emissão do pedido; **o cliente aprova o layout final**; o Financeiro executa a análise de cadastro.
- **Regras do dono:** carteira e rodízio — ativo = comprou nos últimos 6 meses; o closer mantém a carteira se vender ao menos 1 vez a cada 6 meses (RN-03); lead novo distribuído à mão pelo gestor em fila única (RN-06); desconto até 15% pelo vendedor, acima o gestor comercial aprova (RN-04; teto do gestor é a Q11, pendente); orçamento vale 7 dias (RN-05); formalização só pelo e-mail corporativo do comprador, nunca WhatsApp (RN-24); cancelamento só antes da compra ao fornecedor (RN-11); comissão provisionada na formalização e consolidada em 15 dias, % sobre a venda sem frete (RN-01, RN-02); meta e ranking contam na formalização (RN-25); defeito após a entrega decidido pelo gestor comercial (RN-26); carteira de quem saiu redistribuída em 48 h (RN-19); em disputa, vence o primeiro contato (plano-D39). Prazo padrão de entrega 21–30 dias (o n8n usa 15 dias — Q24, pendente); prazo curto só com autorização da direção; amostra só com aprovação do Diretor (o limite "1 por referência/cor" é da SPOT, não da Promo; V5-35); presente do comprador escolhido no pedido com a gestão (V5-32); margem abaixo de 2× o custo precisa do diretor comercial (confirmar com o dono; V5-13); política de frete de 05/11/2026 (confirmar com o dono; V5-11).
- **Metas e rotina (pipeline do dono no servidor, V6 A-05):** meta de **R$ 400 mil/mês e 30 pedidos/mês**; prospecção diária na carteira inativa; rotina 07:45 vídeo; 08:30 alinhamento com Compras, Logística e Gravação; 1h30 por dia de prospecção; 17:00 atualizar o CRM; 1:1 semanal. **Remuneração e prêmios (fev/2026, vindos da equipe — confirmar com o dono; V5-34):** fixo, comissão de 2,5%, prêmio mensal por faixa, prêmios do dia, da semana e de empresa ativada/resgatada; os prêmios entram na gamificação do Champions (plano-D24) e são pagos pelo DP/Finance. A meta mensal aparece como R$ 300 mil (fev/2026) e R$ 400 mil (pipeline do servidor) — confirmar com o dono.
- **Follow-up (SPA 1954, desenho do dono, V6 B-11):** antes de insistir, analisar o comprador (redes, perfil, objeções, dores do cargo e do ramo) e seguir a cadência 1-2-3; régua de 4 h, 24 h e 48 h (plano-D3).
- **Hoje:** **[PARCIAL]** pipeline, conversão em pedido, ida do crédito, metas e ranking **[CONSTRUÍDO]**; motivo de perda **[PARCIAL]** (existe no `/pipeline` desde 02/12, opcional); roteamento automático de leads **[CONSTRUÍDO, SEM TESTE]** (`/lead-routing`, sem regras); envio por WhatsApp **[CONSTRUÍDO, SEM TESTE]**; aprovação do cliente por link **[A CONSTRUIR]** (o portal Sicoob já tem uma pronta para reaproveitar); formalização por e-mail **[A CONSTRUIR]**; orçamento do Gifts **[DEFEITO]** (vai para o banco antigo do Champions); desconto **[DEFEITO]** (o papel coordenador não aprova); comissão **[DEFEITO]** (nasce na venda concluída, não na formalização). Detalhe e prova em P06–P18 e P42–P45.

## 4.4 Artes – Criação (Design)

- **Missão:** criar layouts/mockups para os orçamentos.
- **Cargos:** Coordenador(a) de Criação (aprovação técnica; define tempo de criação, padrão 15 min, e motivo de reprovação), Designers. 1 Designer atende 2 times comerciais. **Bitrix ao vivo (06/12):** Heloisa Santos (Coordenação de Criação, chefe do departamento) e Camile Araújo (Designer). Histórico 2024: Heloísa, Emy, Camile.
- **Sistema:** **Promo Design V2** (criação).
- **Kanban Bitrix (SPA 1114):** funil **Coordenação** (10): ⏱ Aguardando Fila → ▶ Fila Criação Layouts → ⚠ Prioridades → ⚡ Em Criação → ⚠ Correção → ⚡ Aprovação Coordenador → ✅ Aprovado Coordenador → ✳ Layout Enviado ao Vendedor → ✨ Layout Aprovado pelo Cliente → ⛔ Pendências. Funil **Designer** (8): ▶ Fila → ⚠ Prioridades → ⚡ Em Criação → ⚠ Correção → ⚡ Aprovação → ✅ Aprovado → ✨ Aprovado Cliente → ⛔ Pendências. Item do orçamento (SPA 2284): Mockup pendente → Em criação → Aguardando aprovação → Aprovado / Reprovado.
- **Prioridade (pipeline do dono, V6 A-08):** primeiro o mockup de **pedido já fechado** com o cliente; "Em correção" é para ajuste rápido de proposta já enviada; cada item anda separado.
- **Kanban ALVO (Design):** O.S. de criação aberta pelo Gifts → Fila (pedido fechado primeiro, depois normal) → Em criação (designer) → Aprovação da coordenação → Enviado ao vendedor → (Correção com motivo, rodadas sem limite — RN-23) → Aprovado pelo cliente → Encerrada quando o orçamento é aprovado ou perdido. Prazo: 8 h úteis (RN-16; alertas 4 h e 8 h).
- **Entra:** briefing + logo + produtos do orçamento (Gifts). **Sai:** mockups ao Gifts/Champions.
- **Hoje:** **[PARCIAL]** editor de mockup **[CONSTRUÍDO]**, sem vínculo com orçamento; entrada Gifts → Design, fila, aprovação da coordenação e prazo de 8 h **[A CONSTRUIR]**; a criação real segue no Bitrix + chat em grupo vendedor/coordenador. IA do Design sem chave do OpenRouter: NÃO VERIFICADO (segredos não foram lidos). Ver P08–P09.

## 4.5 Artes – Fechamento de O.S. (Arte Final)

- **Missão:** transformar o item vendido numa O.S. detalhada (produto + personalização + quantidades) que o fornecedor, a gravadora ou a Fast executem sem dúvida.
- **Cargos:** Coordenador(a) de Fechamento de Arquivos, Arte-finalistas. **Bitrix ao vivo (06/12):** Matheus Santos (Arte Final, chefe do departamento). Histórico: Heloíza (2023).
- **Sistema:** **Promo Design V2** (fechamento).
- **Kanban Bitrix (SPA 1118, funil 54, 10 etapas):** ▶ Solicitações → ⏱ Programado → ⚠ Urgente → ⚡ Diário → ✨ Realizando → ⚠ Correção → ⚡ Aprovação de Compras → ✳ Aprovado → ✅ Finalizado (robô grava o arquivo final na Ordem de Compra) → ⛔ Pendências.
- **Quantidades da O.S. (regra do dono, 06/12/2026 — substitui a "tiragem adicional automática de +2%" do Bitrix):** peça **lisa** (personalizada na Promo) — a O.S. traz a **quantidade vendida** e a **quantidade liberada pela triagem do Estoki para personalização**; peça **fabricada** — a O.S. já sai com **+2%** para o fabricante terceirizado fabricar.
- **Kanban ALVO (Design):** Recebida do Champions (com pedido e item) → Programada / Urgente / Diária (ordem definida por Compras, V5-26) → Em fechamento → Especificação validada pela ficha técnica do Gifts → Aprovação de Compras (evento do Supply) → Finalizada → Arquivo enviado (fornecedor/gravadora via Supply; Fast se gravação interna; DD-11) → Recebimento confirmado. Status de volta ao Champions a cada passo.
- **Campos da O.S. (13 no modelo da fábrica):** técnica, local e tamanho de cada gravação, cores/Pantone, nuance, grupo cor/item, aprovação de peça piloto (só se o cliente pediu, RN-12), quantidades (acima), kit, caixa, 1ª peça, arte final, data de entrega.
- **Regras de Artes (2024, V5-27):** Compras define a ordem; pedido repetido reaproveita o arquivo conferindo se a logo mudou; logo sem vetor vai para redesenho; logo diferente da do cliente → avisar o Comercial; a técnica da proposta só muda com Compras; arquivo "parcialmente fechado" passa por Compras; toda O.S. leva logo em tamanho real, mockup, quantidade e observações. Regras técnicas: laser normal até 3 cm e rotativo acima; silk cobrado por cor; DTF com margem de 1 cm; 360º com o gabarito do fornecedor; sublimação espelhada; UV e DTF em CMYK; boné com tecido, aba, costura, tela, entretela, fecho e apliques.
- **Ficha técnica de gravação — ver `anexos/FICHA-TECNICA-DESIGN-FAST.md`** (regra do dono, 06/12/2026): a O.S. **herda a Ficha Técnica Produto × Técnica (FTPT)** — guardada no Gifts, editada pelos líderes técnicos do Fast — e a Arte-Final só acrescenta o que é do pedido (arte, Pantone e fórmula da cor, local, quantidades, peça piloto, peculiaridades); o Fast aceita ou devolve (`os.aceita` / `os.devolvida`) e devolve a receita aprovada (`receita.aprovada`). HOJE **[PARCIAL]**: técnica e detalhe são texto livre; FTPT e campos técnicos **[A CONSTRUIR]**.
- **Regra do fabricado:** O.S. fecha **antes** da compra (plano §4.1). Nunca foi automatizada no Bitrix (o robô 1810 sempre cria O.S. e compra em paralelo).
- **Hoje:** **[PARCIAL]** O.S. digitada à mão, sem número de pedido; "Pronta" cria ordem no Fast **[CONSTRUÍDO]** sem arquivo, cores e pedido; prioridade enviada ao Fast sempre "alta" **[DEFEITO]**; envio ao Supply desligado em 03/12 **[DEFEITO]** frente ao plano do dono (DD-11). Quantidades **[PARCIAL]**: a O.S. já tem "Quantidade (peças)", "Qtd. Compra" e "Qtd. Liberada para Personalização" (`Promo_Design_V2/supabase/migrations/20260317181517_9712c083-b95c-4691-918d-642b758df950.sql:25,31-32`; `src/features/service-orders/pages/ServiceOrder.tsx:760,772`), mas digitadas à mão, sem o +2% do fabricado e sem vir da triagem; só a quantidade sai no envio. App `fechamento-artes` na VPS em paralelo. Ver P20.

## 4.6 Compras

- **Missão:** comprar produtos/serviços de revenda e insumos; cotar, negociar, emitir pedido, pedir pagamento ao Financeiro, acompanhar produção no fornecedor e liberar a coleta. Compras **pede**; quem paga é o Financeiro (plano-D1).
- **Cargos:** Coordenador(a) de Compras (CBO 3542-10), Analista de Compras/Comprador (CBO 3542-05), Assistente e Auxiliar Administrativo de Compras. **Bitrix ao vivo (06/12):** Amanda Lima (Coordenação) e Engel Oliveira (Analista). Histórico: conta "Compras01" (nov/2026); Vanessa (gestora) e Thaina (coordenação) em mar/2026; Ana Júlia (2024). Danila Silva (Diretora Financeira) observa todos os cartões.
- **Sistema:** **Promo Supply V2**.
- **Kanban Bitrix — Compras 2.0:**
  - **Solicitação | Revenda (2212):** ▶ Solicitações → ✨ Reunião de alinhamento com o Comercial → ⚡ Levantamento de fornecedores → ✳ Lista de transmissão → ⚡ Cotação automática → ⚡ Cotação semiautomática → Ranking + barato → Ranking + rápido → ✅ Fornecedor selecionado → ⚠ Pendências. Funis por grupo: Pronta-entrega liso (automatizado), Fabricado personalizado, Fabricado liso, Gravação, Homologação de fornecedor (Receita → Escavador → Financeira → Street View → Google → Reclame Aqui → motoboy presencial).
  - **Ordem | Compra (2216):** ✅ Ordem → ⚡ Pedido automático (API XBZ/SPOT) / semiautomático (WhatsApp/e-mail) → ⏱ Pedido realizado, aguardando pagamento (cria Contas a Pagar) → ✅ Pagamento realizado → ⚡ Enviar comprovante ao fornecedor → ✨ Pagamento validado → ⛔ Cancelamento. Fabricado: sinal pago antes de enviar o pedido.
  - **Acompanhamento | Pedidos (2226):** ⚡ Status no fornecedor → ⚠ Em separação → ⚠ Em transporte → ✅ Liberado para coleta → ⏱ Em rota → ✅ Solicitação de transporte (interno → Lalamove; externo → Logística) → ⛔ Pendências. Fabricado: Pedido enviado → Produção (prazo normal / risco / atrasada) → Aprovação da peça piloto → Finalizado parcial/total → Pagamento do restante → Liberado → Transporte. Gravação interna/externa: O.S. enviada → Produção → Peça piloto → Finalizado → Liberado → (Pagamento) → Transporte.
- **Pipelines da coordenação (servidor):** 1 Solicitações → 2 Pedidos validados → 3 Ajuste (itens a mais, % de perda) → 4–7 Em negociação (PE liso / Fabricado liso / Gravação / Fabricado personalizado) → 4.1 Fechamento de arquivo (Artes) → 8/9 Fornecedor selecionado → 6.1 Compra realizada → 6.2 Pagamento realizado → 6.3 Comprovante enviado → 6.4 Fornecedor confirmou → 10.x Acompanhar → 6.5–6.9 Coleta/frete/transportadora/agendada/em transporte → 6.10 Material recebido → 11 Pendências.
- **Quantidade a comprar (regra do dono, 06/12/2026):** o Supply mostra ao Compras a **quantidade vendida** e a **quantidade a comprar** — **+2% na maioria dos casos** (perdas de gravação etc.) e **+3% em vidros e porcelanas**. Substitui o "% de perda" digitado na etapa 3 do pipeline da coordenação.
- **Regras e processos do dono:** cotação com o fornecedor principal por API e **3 a 5 fornecedores secundários escolhidos à mão** (não todos), menor preço no topo (V5-23); produto indisponível → o vendedor decide a troca com o cliente, senão encerra (V6 A-17); sinal de até 50%, **saldo só depois da triagem aprovada**, importadoras na condição delas (RN-21) — **CONFLITO — ver Parte 10** com os desenhos que põem o saldo do fabricado antes da coleta ou no fim da produção (V2-OP-08); ocorrência com fornecedor (OCF) com quarentena e pagamento retido (RN-34); o Coordenador de Compras decide troca, devolução ou conserto interno cobrado do fornecedor (plano-D60); fornecedor responde em 24 h úteis, depois coordenador, em 48 h diretor (plano-D53); fornecedor novo provisório até R$ 5.000, 1 compra, aval do diretor, 15 dias para homologar (RN-22, plano-D37); homologação por nota de 0 a 100 em 5 faixas (preço, prazo, qualidade, entregas), já calculada no banco de clientes desde 03/2026 (V5-24); custo acima do cotado só com "solicitação de alteração de valor" aprovada pelo Financeiro (V5-12); cotação em até 8 h úteis (RN-16). **Compras define a ordem do dia** de Artes, Triagem e Manuseio no fim do dia anterior (evento primeiro, depois prazo, destino e quantidade); hoje é uma planilha impressa em 5 cópias (V5-26).
- **Matriz de gravadoras externas:** Artstilo, Polo, Makestamp, JP, LK; secundárias 25 Gravações, LTP, Marques, Personalize. Saída e volta com romaneio e contagem; na 1ª peça, Compras compara a foto com o layout antes de liberar o resto (V5-29).
- **Kanban ALVO (Supply):** Solicitação (do item do Champions / O.S. do Design) com quantidade vendida × a comprar → Alçada → Em cotação → Fornecedor selecionado → Ordem emitida → Pedido enviado/confirmado → Aguardando pagamento (Finance) → Pago → Em produção / Em separação / Peça piloto em aprovação (só se o cliente pediu) / Risco / Atrasado → Liberado para coleta → Em transporte (Loggi) → Recebido (Estoki) → Triagem aprovada → Saldo pago → Encerrado / Pendência / Devolução.
- **Hoje:** **[PARCIAL]** recepção de solicitações **[CONSTRUÍDO]** (284 itens de teste do Champions presos sem valor — o defeito é do envio, P18); alçada **[PARCIAL]** (1 regra provisória desde 06/12, aprovador "TI 02" em 24 h); espelho da XBZ **[CONSTRUÍDO]**, cópia parada desde 04/12 sem alarme; eventos de saída do Supply **[A CONSTRUIR]**; pagamento automático próprio na entrega **[DEFEITO]** frente ao plano-D1; quantidade vendida × a comprar (+2%/+3%) **[A CONSTRUIR]** (a solicitação tem um único campo de quantidade, sem cálculo de acréscimo). Compras opera por WhatsApp ("Ordens de Serviço"), planilha e Bitrix. Ver P21–P25.

## 4.7 Compras – Logística e Logística – Entrega ao Cliente

- **Missão:** cotar frete e acompanhar o transporte — de entrada (fornecedor/gravadora → SP) e de saída (SP → cliente). **Definir a data-limite de despacho de cada pedido**, contra a qual Compras, Artes e Logística trabalham (desenho HEFLO §10; V6 A-12).
- **Cargos:** Coordenador(a) de Logística, Assistente de Compras-Logística. **Bitrix ao vivo (06/12):** Andressa Galvão (Coordenação, chefe do departamento), Marcus Vinicius (Coordenação) e Tiago (Analista). Histórico: Adrielly (2023); Danyelle (Logística/Compras).
- **Sistemas:** **Loggi Flow V2** (decide e cota), **Lalamove V2** (executa corridas em SP) (plano-D2, plano-D5).
- **Kanban Bitrix:** Planejamentos Log (1452) → Cotações Log (1218: Material liberado → Levantamento → Transmissão → Cotação automática/semiautomática → Ranking → Transporte selecionado) → Coletas (1222: Agendamento → Solicitação → Agendada → Aguardando → Realizada → Pagamento → Material recebido) → Acompanhamentos (1230: Recebido/Coletado → Trânsito → Normal → Risco → Atrasado → Entregue → Finalizada) → Entregas (1234: Chegou filial → Reanálise → Transportadora / Motorista terceirizado / Lalamove). Pagamentos Log (1226); **1810 é ao mesmo tempo uma SPA (Validação de transportadora/motorista, nunca exigida) e o número do robô que cria O.S. e compra** (V6 B-09). Coletas separadas em futura / diária / atrasada (funil 1476) e Programar Coletas (funil 202) (V6 B-10).
- **Lalamove (1690, funil Automático, 18 etapas):** Solicitações → Agrupar pedidos → Pedido Lalamove → Cotação (válida 5 min) → Fazer pedido → Encontrando motorista → (Taxa de urgência) → Motorista a caminho da coleta → (Trocar motorista / Cancelar) → Pendências → Coletado → A caminho da entrega → Entregue → Solicitação de pagamento. Também: Agendamentos e Manual. Regras (V5-46): cancelar só até 5 min; trocar motorista só com motivo; cotação vencida volta à preparação; toda corrida termina com a confirmação de volumes e nome de quem recebeu (V6 A-18).
- **Regras e processos do dono:** antes de cotar a coleta, levantar NF do remetente, valor, volumes e peso (V6 A-19); toda cotação de saída aprovada pela Gestão Administrativa até o dono definir uma alçada (regra de 2024; DD-13); urgente ou evento com poucos volumes: cotar também aéreo (Melhor Envio, com minuta) e ônibus (V5-36); modais do desenho do dono: transportadora, Lalamove, ônibus, BlaBlaCar e aéreo, até 3 trechos por envio, **nota de 1 a 10 por frete dada pelo coordenador** (V6 A-11); Rodonaves fatura de 15 em 15 dias e a fatura é conferida contra a cotação; mercadoria retida na SEFAZ: a Logística resolve e avisa o Financeiro; reentrega paga por quem errou (RN-14); homologação de transportadora por nota (pontualidade 30%, conservação 25%, preço 20%, cobertura 15%, rastreio 10%; V5-24); motorista com menos de 70 corridas exige aprovação da Gestão; retirada em transportadora exige carta de autorização; cotação de frete **antes** da NF. Transportadoras ficam no Loggi (plano-D34) × Singu é a fonte da verdade das transportadoras (DD-03) — **CONFLITO — ver Parte 10**.
- **Kanban ALVO (Loggi):** Coleta: Aguardando liberação → Solicitada → Em trânsito → Chegou à expedição → Conferência OK / Divergência → Finalizada. Entrega: Data-limite de despacho definida → Aguardando produção → Pronto para despacho → Cotação de frete (aprovação) → Documento fiscal de saída emitido → Despachado → Saiu para entrega → Entregue (comprovante) → Nota do frete → Finalizado (+ Ocorrência).
- **Hoje:** **[PARCIAL]** cotação avulsa do Loggi **[CONSTRUÍDO]**, sem vínculo com pedido; estados de coleta **[CONSTRUÍDO, SEM TESTE]**; Lalamove V2 **[CONSTRUÍDO]** (exercitado com 50 pedidos de teste); ligação Loggi → Lalamove V2 **[A CONSTRUIR]** (o Loggi tem integração Lalamove própria, duplicada); a cotação de **Jamef (em homologação), Braspress, Total Express, FedEx, Rodonaves e Melhor Envio já roda no n8n** (fluxo "Cotação Automatica LOG"; V6 C-04) e falta o Loggi herdar; data-limite de despacho e nota do frete **[A CONSTRUIR]**. A operação roda no Bitrix + fluxos n8n + planilha "Cotação de Fretes". Ver P25–P27, P35, P38–P39, P41.

## 4.8 Expedição – Recebimento (SP)

- **Missão:** receber volumes de fornecedores e gravadoras e conferir **sem abrir**: número de volumes, peso e avaria por volume, com foto. Quem abre e confere peças e qualidade é a Triagem (prática atual, V5-30).
- **Cargos:** Coordenador(a) de Expedição (Entrada), Auxiliares de Expedição, Ajudante de carga e descarga. **Bitrix ao vivo (06/12):** Gabriel Souza (Entrada, chefe do departamento) e mais 2 pessoas. Histórico 2024: Roberto, Lucas.
- **Sistema:** **Estoki V2**.
- **Kanban Bitrix (SPA 1502, funil 474):** ▶ Material em trânsito → ⚡ Em trânsito (diário) → ⚠ Remessa recebida / Conferência → ✅ Conferida e liberada → ⚡ Enviado ao Estoque/Triagem → ✅ Entregue ao Estoque/Triagem → ⛔ Pendências. Entrada automática pela coleta (robô 1018) e pela Lalamove.
- **Rastreabilidade (RN-33, RN-35):** todo volume ganha etiqueta própria (`VOL-`) e é bipado na entrada; cada transferência tem entrega, aceite e foto; sem aceite em 15 min, alerta; permanência máxima no recebimento: 4 h (plano-D51); reetiquetar sempre, guardando o código do fornecedor (plano-D50).
- **Kanban ALVO (Estoki):** Aguardando (aberto pela coleta) → Chegou (< 30 min) → Em conferência de volumes (< 1 h) → Divergência (coordenador, < 4 h; vira ocorrência ao fornecedor pelo Supply) → Conferido OK → Bipado e entregue à triagem (com aceite).
- **Hoje:** **[PARCIAL]** importar NF e conferir volumes **[CONSTRUÍDO]**; avaria por volume, fornecedor e pedido de compra como campos ligados **[A CONSTRUIR]** (hoje texto livre); bip por setor com aceite e foto **[A CONSTRUIR]**. Ver P28.

## 4.9 Estoque e Triagem (SP)

- **Missão:** abrir e avaliar o material (triagem/CQ) contra a O.S., **informar a quantidade liberada para personalização**, armazenar e fazer a logística interna (levar à gravação, ao manuseio, à expedição).
- **Cargos:** Coordenador(a) de Estoque e Triagem, Especialistas de Triagem (3), Analista de CQ, Estoquista (só ele guarda/retira dos porta-pallets). **Bitrix ao vivo (06/12):** Thais Oliveira (Coordenação – Triagem) e Sandra Costa (Auxiliar – Estoque); o departamento está escrito "Estoque e Tiragem" no Bitrix. Histórico 2024: Thaís (coordenação), Sandra, Laysla.
- **Sistema:** **Estoki V2**.
- **Kanban Bitrix (SPA 2178):** Recebimento (1516): Remessa entrada → Separação por pedidos → Desagrupados → Conferência do pedido → Divergência → Enviado à triagem → Parcial → Armazenagem → Pendência. **Triagem (1568):** Programada → Urgente → Diária → Em triagem → Repescagem → Relatório final → Desagrupar itens → Conserto interno → Peças aprovadas / Peças reprovadas (CQ com até 4 repescagens). **Conserto (1570)**, **Trocas (1566)**, **Devolução (1572)**. Armazenagem (2186): local → disponível/reservado/ocupado → armazenado; saída programada/urgente/diária. Inventário (2194): 1ª/2ª/3ª contagem → divergência → ajustado.
- **Regras do dono:** triagem **antes** da gravação, porque a importadora não troca peça personalizada; devolução só sem personalização e na embalagem original; reprovação abre ocorrência com o fornecedor (OCF) com fotos e motivo, volume em quarentena e saldo retido (RN-34); aprovação libera o saldo ao fornecedor (RN-21); na XBZ o ressarcimento vira crédito; meta de divergência até 2% ao mês; prioridade na ordem definida por Compras (eventos, prazo curto, restante — V5-26); tempo máximo na triagem: 8 h (plano-D51); volume não encontrado abre ocorrência interna contra o último responsável; baixa por perda até R$ 500 com o coordenador de logística, acima com o diretor (plano-D55). **Peça lisa:** a quantidade aprovada na triagem é a "quantidade liberada para personalização" que vai na O.S. do Design (regra do dono, 06/12/2026).
- **Kanban ALVO (Estoki):** Triagem programada / urgente / diária → Em triagem (contra a O.S., AQL, fotos) → Repescagem (até 4) → Aprovada (quantidade liberada enviada ao Design; saldo liberado ao Finance) → Etiquetada e endereçada (foto do armazenado) → Reservada para o pedido → Entregue à gravação/manuseio (bip e aceite) → Retorno gravado → Pedido completo. Reprovada → OCF / quarentena → Conserto / Troca / Devolução (XBZ: ticket + crédito).
- **Hoje:** **[PARCIAL]** formulário de triagem com AQL e fotos **[CONSTRUÍDO]**, mas aprovar não move nada; reserva por pedido **[A CONSTRUIR]** (a migration existe no repositório, a tabela não existe no banco); saída/retorno de gravação e manuseio, OCF e quarentena **[A CONSTRUIR]**; envio da quantidade liberada ao Design **[A CONSTRUIR]**; amostras **[A CONSTRUIR]**. Ver P29–P31.

## 4.10 Gravação (Fast Gravações, SP)

- **Missão:** personalizar os produtos (serigrafia, tampografia, laser fiber/CO2/UV, hot stamping, DTF, sublimação, prensa térmica, decalque, impressão UV…); cada técnica tem um ou mais estúdios/máquinas.
- **Cargos:** Coordenador(a) de Gravação, Líderes de setor (serigrafia, tampografia, laser, aplicação, impressão), Técnicos por técnica, Ajudantes, Auxiliares, Transporte interno. **Bitrix ao vivo (06/12):** Deive Silva (Coordenação, chefe do departamento); subdepartamentos Serigrafia (2 pessoas), Laser (3), Tampografia (0) e Dtf (1). Histórico: Leandro (coordenação, 2024); Priscila, Elizeu, Isaque.
- **Sistema:** **Fast Gravações V2**.
- **Kanban Bitrix (20 SPAs, uma por técnica):** funil **Planejamento** das técnicas principais, na ordem conferida ao vivo em 06/12/2026 (V6 B-08): ▶ Criar agendamento → ⏱ Material agendado → ⚡ Urgente → ✳ Diária → ✅ **Em gravação** → ⚠ **Aprovação da peça piloto** → ✨ **Material finalizado** → ✅ **Material coletado** → ⛔ Pendências. As **técnicas de apoio** (telas/clichês, corte, sublimação, decalque, aplicação) usam funil curto: Fila → Agendado → Produção → Finalizado. Funil **Studio por máquina** (8): Agendado → Urgente → Diária → Em gravação → Peça piloto → Finalizado → Coletado → Pendências. Máquinas: Fiber FB01–04, Laser CO2 LC01–02, Laser UV LUV01, Silk têxtil ST01–09, Silk vinílico SVP01–05/SVR01–05, Tampografia TP01–04, Hot stamping HS01, Prensa PRT-01–11, Corte CM01–03, Sublimação SC01–02, Forno FN01–04, Aplicação AP01–03. BizProc "Aviso de Perdas".
- **Processo desenhado pela fábrica:** dar START na O.S. (hora de início) → tirar dúvidas → preparar máquina → **peça piloto aprovada e guardada, só quando o cliente pediu** (RN-12; sem pedido, segue direto) → gravação → finalizado com perdas → material coletado no estúdio pela Triagem.
- **Regras do dono:** perda de até 2% aceita; acima, o gravador responsável (interno ou terceiro) repõe ou abate (RN-13); a sobra para perdas vem da compra (+2%, ou +3% em vidros e porcelanas; regra do dono, 06/12/2026); a O.S. de peça lisa traz quantidade vendida e quantidade liberada pela triagem; ordem do dia definida por Compras (V5-26); tempo máximo no laser 24 h (plano-D51).
- **Ficha técnica de gravação — ver `anexos/FICHA-TECNICA-DESIGN-FAST.md`** (regra do dono, 06/12/2026): os **líderes técnicos do Fast editam a FTPT** (produto × técnica) guardada no Gifts e aprovam as novas versões (`ftpt.validada`, `ftpt.versionada`); o Fast lê a FTPT + a parte do pedido, aceita ou devolve a O.S., aprova o acerto de máquina (`gravacao.setup_aprovado`), registra os parâmetros reais, devolve a receita aprovada ao Design (`receita.aprovada`) e propõe ajuste da ficha (`ftpt.ajuste_proposto`). HOJE **[A CONSTRUIR]**: o Fast tem só o cadastro básico de técnicas e máquinas.
- **Kanban ALVO (Fast):** Na fila (só com material liberado pela triagem e O.S. completa) → Programada / Urgente / Diária por estúdio/máquina → Em gravação → Peça piloto (se pedida) → Material finalizado (qtd. produzida, perdas com foto) → Material coletado → (perda acima de 2% → reposição ou abatimento pelo gravador; aviso a Compras e ao vendedor).
- **Hoje:** **[PARCIAL]** fila/Kanban **[CONSTRUÍDO]** (exercitado: ~650 ordens); estúdio/máquina/capacidade **[A CONSTRUIR]**; peça piloto **[A CONSTRUIR]** no Fast (hoje passa por um fluxo n8n que manda a foto a um grupo do Bitrix; V6 C-05); ligação com a triagem **[A CONSTRUIR]**; aviso de perda **[A CONSTRUIR]**. Ver P31–P32.

## 4.11 Manuseio e Embalagem (SP)

- **Missão:** embalar, montar kits, triar produtos personalizados pelo fabricante; "braço da gravação" (dono: Fast, plano-D32).
- **Cargos:** Coordenador(a) de Manuseio, Líder, Operadores de Seladora (4) e Shrink (4), Embaladores/Auxiliares (8), Transporte interno. **Bitrix ao vivo (06/12):** Ana Maria (Coordenação, chefe do departamento) + 10 embaladores. Histórico: Ana, Renata (coordenação 2024) e 14 auxiliares.
- **Sistema:** **Fast Gravações V2** (painel de embalagem).
- **Kanban Bitrix (SPA 1518):** Planejamento de times: Fila → Agendado → Urgente → Diário → Em manuseio → Bem/Mal sucedido. Times Manu 01–10: Fila → Diário → Em manuseio → Aprovação da peça piloto → Finalizado → **Registro de perdas** → Liberado para coleta → Contagem → Coletado → Pendências. Conserto interno (1744), Box de manuseio (2264).
- **Processo do dono (pipeline de Manuseio no servidor, V6 A-09):** agenda por pessoa e bancada; **START/STOP com hora** em cada tarefa; dúvida → chama o coordenador; checklist de insumos; pendências padrão: material não liberado pela triagem e falta de insumo. **O cronograma do dia vem de Compras**, montado no fim do dia anterior (V5-26). Tempo máximo no manuseio: 8 h (plano-D51).
- **Kanban ALVO (Fast):** Fila (na ordem de Compras) → Em manuseio (START; kit, selar, shrink, contagem, repescagem) → Peça piloto do kit (só se o cliente pediu) → Finalizado (STOP) → Perdas registradas → Liberado para a expedição (bip e aceite).
- **Hoje:** **[PARCIAL]** tarefa de embalagem com checklist e prazo **[CONSTRUÍDO, SEM TESTE]** (no banco, nunca exercitada); START/STOP por tarefa e cronograma vindo do Supply **[A CONSTRUIR]**; o manuseio é guiado pela planilha diária (prioridade, cliente, material, qtd. venda/compra, orientação). Ver P33.

## 4.12 Expedição – Saída (SP)

- **Missão:** contar, encaixotar, conferir e despachar.
- **Cargos:** Coordenador(a) de Expedição (Saída), Auxiliares. **Bitrix ao vivo (06/12):** Wesley (Coordenação, chefe do departamento) e Joabe Soares (Ajudante), entre 3 pessoas. Histórico: Wesley (2024).
- **Sistema:** **Estoki V2** (+ Loggi para o despacho).
- **Kanban Bitrix (SPA 1506, funil 476, 12 etapas):** Material liberado → Contagem → Agrupar itens do pedido → Pedido reagrupado → Seleção de presente do comprador → Relatório final → Impressão de NF e etiquetas → Conferência final → Armazenado no BOX → Coletado → Bem-sucedido → Pendências. Entrada disparada pela **NF emitida**. BOX 01–16. Coletas futura / diária / atrasada (funil 1476; V6 B-10).
- **Processos do dono (pipeline "Expedição – Saída" no servidor, V6 A-10; V5-32):** **presente do comprador** — o vendedor escolhe no pedido, com a gestão, conforme o valor e sem repetir; sai do estoque de presentes com etiqueta nominal, lacrado, por cima na caixa, etiqueta verde "PRESENTE" e foto; NF de transporte em 2 vias (uma assinada pelo motorista); Mini DANFE em porta-nota; foto da coleta e dos documentos do motorista anexadas ao pedido. **Pedido incompleto:** a Gestão Administrativa decide entre parcial (exige "faturar parcial", plano-D17) ou esperar; o material espera na prateleira de pendências (V5-16). Tempo máximo na expedição: 24 h (plano-D51).
- **Kanban ALVO (Estoki):** Aguardando itens → Pedido completo → Romaneio (volumes/peso) → Presente do comprador separado → Aguardando documento fiscal de saída → Etiquetado e conferido → No BOX → Coletado (transportadora/Lalamove/retirada; foto e via assinada).
- **Hoje:** **[PARCIAL]** picking e romaneio **[CONSTRUÍDO]**, sem vínculo com o pedido do Champions; presente do comprador, foto da coleta e decisão de parcial **[A CONSTRUIR]**; o Estoki tem funções de frete/etiqueta que se sobrepõem ao Loggi (plano-D5: Estoki confere e emite romaneio; Loggi contrata e rastreia). Ver P34, P37.

## 4.13 Financeiro – Faturamento e Contas a Receber

- **Missão:** análise de crédito, documento fiscal de saída (NF de simples remessa ou de venda, conforme o modo fiscal), boletos, cobrança, agendar pagamentos com clientes. É uma das três liberações do Financeiro: crédito, pagamento ao fornecedor e faturamento antes de despachar (plano §4.1).
- **Cargos:** Diretora Financeira (decisão final de crédito), Faturamento e Contas a Receber, Analista de crédito. **Bitrix ao vivo (06/12):** Danila Silva (Diretora Financeira, chefe do departamento), Larissa Silva (Analista) e Clarkson Gabriel (Assistente Administrativo). Histórico: Andriele (2024).
- **Sistema:** **Promo Finance V2** (+ Bling para NF-e por empresa emissora: Brasil Marcas, João Batista, Joaquim Ataides; plano-D18).
- **Kanbans Bitrix:** Análise de Cadastro (2006): Solicitação → Validação Receita → Consulta Escavador → Consulta financeira → Crédito aprovado / reprovado. NF Faturamento (1474): Solicitações → Validação tiragem/valores → Emissão automática / manual → Emitida → Tipo de pagamento → Enviar ao cliente → Validar recebimento → Cancelar (24 h) → Pendências. NF Simples Remessa (1470). Boleto (1238): Solicitações → Validados → Emissão automática/manual → Emitidos → Enviar → Validar recebimento; Status: Aguardando → Vence na semana → Vence hoje → Pago → Vencido 1/3/7 dias → Inadimplente. Contas a Receber (1674): Negócio emitido → Entregue parcial/total → Faturado parcial/total.
- **Pipeline do dono "Contas a Receber – Boleto":** começa com o gatilho **"COMERCIAL – CLOSER – PÓS VENDA"** (V6 A-01) → forma de pagamento → validar dados de faturamento (pedido de compra do cliente) → CNPJ emissor → emitir NF → escolher conta bancária → emitir boletos (API do banco) → enviar NF + boletos + pedido (e-mail + WhatsApp) → validar recebimento.
- **Regras do dono — crédito (RN-07..RN-10, plano §4.2):** cliente novo ou reativado: Serasa + cadastro, limite definido pelo Finance, 50% de sinal + 50% na entrega; ativo sem atraso, dentro do limite e com consulta de até 90 dias: liberação automática, boleto 14 dias à vista, até 3x só acima de R$ 5.000; acima do limite ou consulta vencida: reconsulta (Serasa + score interno); boleto vencido há 15 dias ou mais, ou restrição: só pagamento antecipado; prazo diferente só com aprovação da coordenadora do Financeiro ou do coordenador comercial; aprovação em até 2 h úteis (RN-16). **CONFLITO — ver Parte 10:** 30% de entrada no pipeline "Financeiro – Liberação de Crédito" do servidor e na regra de 2024 × 50% da RN-07 (V6 A-02).
- **Regras do dono — faturamento:** modo fiscal do pedido — "remessa + venda após a entrega" (simples remessa com a carga; NF de venda até 3 dias após a entrega, pedida pelo Closer no pós-venda) ou "venda na saída"; depois de formalizado, só o Financeiro muda o modo (plano-D16). **CONFLITO — ver Parte 10:** padrão por cliente (plano-D16) × escolha obrigatória do vendedor sem padrão (RN-18); venda à ordem com o Sicoob × plano-D19 (V5-14). Prazo conta da entrega total; parcial só com "faturar parcial" (plano-D17). Divisão de nota quando o cliente exige valor máximo; cliente valida o espelho (V5-16).
- **Régua de cobrança (2024, V5-15):** antes da primeira mensagem de cobrança, o vendedor da carteira é avisado no Champions e pode falar antes com o cliente; a coordenadora financeira recebe os alertas; negativar só com decisão do dono.
- **Rotina diária (2024):** emitir NF e boletos, baixar pagos, conferir extratos, conciliar, lançar vendas, conferir boletos de transporte (segunda), pagar contas da semana (segunda). Desde out/2026, o Financeiro aprova todo pedido no Painel Financeiro da VPS (V5-06, V5-07).
- **Hoje:** crédito **[PARCIAL]** — ida Champions → Finance **[CONSTRUÍDO]** (exercitada em teste), decisão e volta **[CONSTRUÍDO, SEM TESTE]** (nenhuma análise de teste foi decidida); Serasa, sinal de 50% e bloqueio por vencido **[A CONSTRUIR]**. Conta a receber nascendo da venda **[A CONSTRUIR]** na `main` (PRs abertas Champions #1079 e Finance #770). NF no Finance V2 **[A CONSTRUIR]**: tela desligada de propósito com o aviso "Emissão indisponível" (`Promo_Finance_V2/src/components/nfe/NovaNFeForm.tsx:219,477`); a NF real sai do Painel da VPS + n8n + Bling. Boleto Asaas **[CONSTRUÍDO, SEM TESTE]**: aponta para a API de produção do Asaas e nunca foi configurado (`supabase/functions/asaas-proxy/index.ts:44,166-171`). Régua de cobrança e conciliação **[CONSTRUÍDO, SEM TESTE]**; aviso ao vendedor antes de cobrar **[A CONSTRUIR]**. Cobrança real nas planilhas ReceberBD. Ver P16, P19, P36, P40.

## 4.14 Financeiro – Contas a Pagar e Controladoria

- **Missão:** pagar fornecedores (só com pedido de Compras/Logística e dentro da alçada — plano-D1), contas recorrentes e colaboradores; Controladoria audita 1:1 entradas e saídas.
- **Cargos:** Contas a Pagar, Controladoria; aprovador acima da alçada. **Bitrix ao vivo (06/12):** Danila Silva chefia Contas a Pagar e "Auditoria, Gestão de Produtividade e Patrimônio"; Larissa Silva (Analista). Histórico: Abner Pereira (aprovava acima de R$ 3.000 no Bitrix; hoje Coordenação de Tecnologia), Náudia (2023).
- **Kanban Bitrix (1136 Contas a Pagar PIX, 12 etapas):** Solicitação urgente / diária (acima de R$ 3.000 abre aprovação) → Validar PIX → Autorizado → Pagamento automático / manual / não realizado → Realizado (devolve à Ordem de Compra) → Enviar comprovante → Arquivar → Pendências. Boletos (912) sem alçada; Vales de colaborador (1366); Futuro (1878); Créditos XBZ (1752); Auditoria de saídas (1140); Conciliação (1432).
- **Processos do dono (pipelines de Contas a Pagar no servidor):** **bloquear pagamento em duplicidade** e marcar urgentes; pendências padrão: PIX devolvido, dados bancários divergentes, pagamento já feito (V6 A-06). **Auditorias antes de pagar** (V6 A-07): frete; gravação terceirizada (o serviço foi feito? já foi pago? o valor é o combinado?); folha (salário, ponto, vales, empréstimos, INSS, IR → contabilidade → holerite conferido → auditado → autorizado pela Diretora Financeira); despesas fixas agendadas; vales (dia 14 aviso, dia 15 lançamento, teto por colaborador). **Visões separadas contra fraude** (desenho HEFLO §8.3, V6 A-15): Compras pede e acompanha numa visão (SPA 1436); o Financeiro trabalha noutra que Compras não vê (SPA 1424); fornecedor, cliente e valor vêm copiados e não mudam no caminho. **Alteração de valor:** custo acima do cotado só com solicitação aprovada pelo Financeiro, com registro de quem aprovou (V5-12). Saldo ao fornecedor só depois da triagem aprovada (RN-21); OCF aberta retém o pagamento (RN-34).
- **Controladoria, auditoria e patrimônio:** patrimônio e suprimentos internos controlados no Finance (RN-32); trilha de auditoria de cada mudança (RN-36).
- **Kanban ALVO (Finance):** Solicitação (Supply/Loggi/DP) → Validação (PIX/boleto, favorecido, duplicidade) → Auditoria (frete, gravação, folha) → Alçada (sem autoaprovação; quórum acima do limite) → Agendado → Pago → Comprovante devolvido ao solicitante → Conciliado → Auditado.
- **Hoje:** **[PARCIAL]** alçada **[CONSTRUÍDO]** (acima de R$ 5.000, 1 aprovação de pessoa diferente de quem lançou; exercitada com 10 pedidos), só para contas lançadas no próprio Finance; pedido de pagamento do Supply **[A CONSTRUIR]**; o Supply cria pagamento próprio na entrega **[DEFEITO]** (P23); frete pago fora da alçada **[A CONSTRUIR]** (P41); bloqueio de duplicidade, auditorias e visões separadas **[A CONSTRUIR]** (NÃO VERIFICADO se já existe algo parcial no Finance). Ver P23, P32b, P41.

## 4.15 Departamento Pessoal, RH, TI, Manutenção, Limpeza, Marketing, Importação, Diretoria

| Departamento | Sistema | Kanban Bitrix de referência | ALVO / situação |
|---|---|---|---|
| **Departamento Pessoal** (Bitrix: "Departamento Pessoal", sob RH, 1 pessoa) | **DP V3** (dono de colaboradores e cargos; fusão do RH no DP V3 — RN-31) | Contratação (1556) em 5 fases (documentos/exame → contabilidade → assinatura → acessos de TI, ponto, uniformes, EPIs → estação e onboarding); Férias (RH → coordenador → diretor); Atestados; Desligamento; Empréstimos; Vales; Onboarding | **Fechamento do mês (V5-31):** o DP confere o ponto (matriz e filial batem ponto por digital; só supervisor ou coordenador muda a configuração do ponto), aplica vales (até 30% do salário, 1 por mês, aprovado pelo Finance, pedido pelo Zapp — RN-15), soma comissão (P44) e extras, colhe as assinaturas, manda ao contador e entrega a folha ao Finance para pagar. HOJE **[PARCIAL]**: DP V3 com estrutura de demonstração; **precisa ser carregado com os departamentos e cargos reais** (decidir taxonomia × Bitrix, seção 4.0; Parte 5) e passar a abastecer todos os sistemas (webhook `colaborador.criado` **[CONSTRUÍDO, SEM TESTE]**, sem assinantes). Comunicados devem sair pelo Zapp. "Terceirizados" e "Ex-Colaboradores" do Bitrix viram situação do colaborador. |
| **RH – Gestão de Talentos** (Bitrix: 1 pessoa) | DP V3 `/recrutamento` **ou** Match (DD-09) + Multiplixe (treinamento) + Task Gifts (tarefas/gamificação) | Recrutamento (1550): vaga → divulgação → inscritos → triagem → pré-selecionados → finalistas, com consultas (Escavador, OSINT); bateria de testes | **[PARCIAL]** dois sistemas de recrutamento sem entregar o contratado à admissão; decidir um (DD-09). |
| **Tecnologia e Sistemas** (Bitrix: "Tecnologia e Processos", 7 pessoas: Abner Pereira na coordenação, Gabriel na prospecção de empresas, Murilo e outros) | Fator X V2 (IA), infraestrutura; Sentinela V2 e Visão V2 (monitoramento) | Tecnologia/Processos (8 SPAs: acessos, auditoria, backup, compras de TI) — nunca configurado; destino "fora do escopo" | Gestão de acessos de um colaborador novo (Fase 4 da contratação) **[A CONSTRUIR]**: não tem sistema. O departamento hoje também faz prospecção (seção 4.1). |
| **Manutenção** (Bitrix: "Manutenção, Conservação e Limpeza", 0 pessoas) | Fast V2 (TPM das máquinas de gravação) | Seção de 4 SPAs (mar/2026), apagada | **[PARCIAL]** só máquinas de gravação cobertas. |
| **Limpeza e Conservação** (mesmo departamento do Bitrix acima) | — (insumos: Supply; controle de suprimentos internos no Finance — RN-32) | Um funil por dia da semana (não configurado) | Fora do escopo dos sistemas. |
| **Auditoria, Gestão de Produtividade e Patrimônio** (Bitrix; chefe Danila Silva, 1 pessoa) | Finance V2 (Controladoria, patrimônio — RN-32) | Auditoria de saídas (1140) | Corresponde à #11 Financeiro – Controladoria (seção 4.14). |
| **Marketing** (não existe no Bitrix) | Promo Design V2 (peças), sites | Material Publicitário (1666) apagada | Sem sistema dedicado; sem pessoa identificada. |
| **Importação** (não existe no Bitrix) | Supply (sourcing) + Gifts (catálogo Asia) | Funis Asia Import não configurados | Sem sistema dedicado. |
| **Contabilidade (futuro — Lucro Real)** | a definir | — | Grupo previsto na taxonomia v3 (V5-41); hoje a contabilidade é externa (o DP manda a folha ao contador). |
| **Diretoria** (Bitrix: "Promo Brindes", raiz, 4 pessoas) | **nenhum painel** | Gestão de Resultados e Metas/KPI (não configurado); funil 42 "Visão 360º" | Decisão do dono: onde fica o painel de diretoria (DD-08). Rotina diária 08:20 com a diretoria (seção 4.1). |


---

# PARTE 5 — LINHA DO TEMPO POR COLABORADOR (CARGO)

Para cada cargo: **em que passo da jornada entra**, **o que chega para ele** (e por onde é avisado), **o que ele faz e em qual sistema/tela**, **o que entrega e para quem**. Avisos internos chegam **pelo Zapp Web V2** (regra do dono), e cada time abre o Zapp ajustado ao seu departamento; o perfil vem do cargo cadastrado no DP V3, nunca de configuração manual (RN-30). A lista de pessoas, cargos, níveis e líder direto vem do **DP V3**.

Fontes: Bitrix24 ao vivo em 06/12/2026 (`user.get`, cópia em `validacao/bx/users_*.json`; aqui só nome e cargo); regras e decisões do dono de 25–26/11/2026 (`~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md` §4, §7, §7.1 e §7.3 — citadas como RN-nn e plano-Dnn); `anexos/ORGANOGRAMA.md` (cargos CF26/PCS26/SP25, RACI de nov/2025, mapa cargo → etapa); Parte 3 e Parte 4; dossiês `sistemas/*.md` §3 (telas) e §5 (papéis de acesso).

> **Quem** = equipe ativa no Bitrix24 em 06/12/2026, com o cargo escrito como está no Bitrix. Quando o cargo do desenho 2026 não tem ninguém ativo, a tabela diz **"cargo previsto, sem titular hoje"**. Os retratos antigos (2023, 2024 e mar/2026) ficaram só na versão 1.0 do manual.

## 5.1 Diretoria

| Cargo | Quem (Bitrix, 06/12/2026) | Entra em | Recebe | Faz (sistema · tela) | Entrega |
|---|---|---|---|---|---|
| **Diretor Geral** | Joaquim (Diretor) | Todos | Pedidos de prazo curto e de amostra; fornecedor novo para homologação provisória; tarefas "atrasadas" e em "risco iminente" (5.11); indicadores | Autoriza prazo curto e amostras (Champions — aprovação comercial); dá o aval da homologação provisória de fornecedor (até R$ 5.000, 1 compra, pagamento na entrega — RN-22); acompanha vendas (Champions `BIGestor`), dinheiro (Finance), operação (status do pedido). Painel de diretoria **[A CONSTRUIR]** (DD-08, pendente) | Decisões; aprovações |
| **Diretora Financeira** | Danila Silva (Diretora - Financeiro; chefe de Faturamento e Contas a Receber, Contas a Pagar e Auditoria no Bitrix) | P16, P23, P41 | Análises de crédito acima da alçada do analista; contas a pagar acima da alçada; pedidos de prazo fora do padrão | Finance: decisão de crédito; aprovação de contas a pagar acima de R$ 5.000 por **1 pessoa que não seja quem lançou** (hoje 3 faixas ativas, todas com 1 aprovador); como coordenação do Financeiro, aprova prazo de boleto fora do padrão (RN-10); controladoria | `credito.decidido`; `pagamento.autorizado` |

## 5.2 Comercial

> **HOJE (Bitrix, 06/12/2026):** os departamentos "Comercial - SDR (Prospecção)" e "Comercial - Inteligência de Dados" existem, mas **não têm ninguém ativo**. A prospecção de empresas é feita por Gabriel (Tecnologia e Gestão), cargo "Prospecção de Empresas". Os cargos de SDR e de Inteligência abaixo são o desenho ALVO.

| Cargo | Quem (Bitrix, 06/12/2026) | Entra em | Recebe (aviso pelo Zapp) | Faz (sistema · tela) | Entrega |
|---|---|---|---|---|---|
| **Analista de Inteligência de Dados / LDR** | **Cargo previsto, sem titular hoje** | P01 | Metas de ICP; listas | **Promo Lux**: busca, enriquecimento, pontuação, validação; envio ao **Singu** — **[A CONSTRUIR]**: hoje o Lux não envia ao Singu (a saída do Lux é o Bitrix). Só este time e o coordenador comercial operam o Lux; o vendedor não entra no Lux e usa, dentro do Singu, só a busca de nomes e contatos (RN-27) | Empresas e contatos ICP no Singu |
| **SDR (Assistente de Vendas)** | **Cargo previsto, sem titular hoje** | P03 | ICPs e inativos distribuídos por igual e automaticamente pelo rodízio do Singu (RN-03); cadências do dia (Champions) | **Só prospecta** inativos e ICP (RN-03). **Champions** `/sdr`, `/pipeline` (Ativação → Qualificado), `/atividades`, cadências; **Hello V3** (ligações); **Zapp** (WhatsApp) | Oportunidade qualificada ao Closer. Recebe comissão **uma vez só**, na primeira compra (ativação ou reativação) — RN-03; o % está pendente (DD-32) |
| **Closer (Executivo de Vendas)** | Sirlei Mariana, Henrique Silva, Theo Melo, Andriele Santos, Danyelle Paiva, Gabryelly Eduarda, Guilherme França, Vanessa Nunes | P05–P18, P42–P45 | Conversas do Zapp no número dele (plano-D7); leads distribuídos pelo gestor comercial (RN-06); oportunidades do SDR; mockup pronto (Design); crédito decidido (Finance); status de cada item (Supply, Estoki, Fast, Loggi); título vencido (Finance); entrega (Loggi) | **Zapp** (atender) → **Champions** (oportunidade) → **Gifts** (montar orçamento, pedir layout, revisar, PDF) → **Champions** (enviar pelo Zapp, follow-up, aprovar, converter em pedido, validar dados, formalizar por e-mail, classificar itens, acompanhar `/acompanhamento-pedidos`, pós-venda `/nps`, `/customer-success-360`, metas `/metas`, ranking `/ranking`, comissão `/comissoes`). Regras: prospecta quando não está orçando e mantém o cliente ativo vendendo **pelo menos 1 vez a cada 6 meses** (RN-03); dá até **15%** de desconto sozinho (RN-04); escolhe no pedido o modo fiscal (RN-18; ver conflito DD-27), a peça piloto quando o cliente pede (RN-12) e o presente do comprador (5.12); formaliza **só pelo e-mail corporativo** de um contato cadastrado — WhatsApp não formaliza (RN-24); **depois da entrega**, faz o pós-venda, confirma com o cliente a data e o meio de pagamento e pede ao Financeiro a NF de venda e o boleto (desenho do dono, pipeline "Comercial – Closer – Pós-Venda") | Orçamento enviado; pedido criado e formalizado; pós-venda; recompra. A comissão nasce provisionada na formalização e fica firme 15 dias depois do pedido (RN-02, DD-21) |
| **Coordenador(a) Comercial** (o plano do dono também chama de "gestor comercial") | **Sem titular com esse cargo no Bitrix hoje.** Quem exerce hoje: NÃO VERIFICADO (ver DD-33) | P02, P05, P07, P13, P44, P45 | Leads que chegam (fila única); descontos acima de 15%; prazos fora do padrão; disputas de carteira; defeitos depois da entrega; comissões para aprovar | **Distribui na mão os leads que chegam** (site, WhatsApp principal, telefone) — RN-06; lead ou orçamento parado 15 dias volta para ele, com alerta no 10º dia (RN-20); **redistribui em até 48 h a carteira e o número de WhatsApp de quem saiu** (RN-19, plano-D7); aprova desconto acima de 15% (RN-04) no **Gifts** — no código, só os papéis supervisor, gerente ou admin aprovam; com o papel "coordenador" ele não consegue e precisa receber o papel supervisor; aprova prazo de boleto fora do padrão, como alternativa à coordenação do Financeiro (RN-10); libera e-mail pessoal na formalização (RN-24); decide disputa de carteira em 24 h — vence o 1º contato registrado e a comissão não se divide (plano-D39); decide caso a caso o defeito depois da entrega (RN-26); define a cota mensal de IA de cada vendedor (RN-28); opera o Lux com o time de inteligência (RN-27). Sistemas: **Champions** (`BIGestor`, `/admin/comissoes`, metas); **Singu** (carteira e rodízio) | Leads distribuídos; descontos e prazos aprovados; carteiras redistribuídas; comissões aprovadas |

> **Metas e rotina do Closer no desenho do dono** (servidor, pasta `Promo Champions\…\Comercial - Closer\`, 2026): R$ 400 mil e 30 pedidos por mês; 1h30 por dia de prospecção na carteira inativa; alinhamento às 08:30 com Compras, Logística e Gravação; CRM atualizado às 17:00; 1:1 semanal. **Valores a confirmar com o dono:** outra fonte, de fev/2026, fala em meta de R$ 300 mil por mês.

## 5.3 Artes

| Cargo | Quem (Bitrix, 06/12/2026) | Entra em | Recebe | Faz | Entrega |
|---|---|---|---|---|---|
| **Coordenador(a) de Criação** | Heloisa Santos (Coordenação - Arte - Criação) | P08 | O.S. de criação vinda do Gifts (briefing, logo, produtos) | **Design**: distribui (fila normal/prioridade), define tempo, aprova tecnicamente ou devolve com motivo. Prazo do layout: 8 h úteis (RN-16). Rodadas de layout sem limite; o vendedor é a ponte com o cliente (RN-23) | Mockup aprovado ao vendedor |
| **Designer** | Camile Araújo (Designer) | P08–P09 | O.S. de criação atribuída; correções com motivo | **Design** `/mockup/editor` (catálogo do Gifts, DAM, guia de marca, IA via Fator X) | 1 mockup por produto |
| **Coordenador(a) de Fechamento de Arquivos** | Matheus Santos (Coordenação - Arte - Final) | P20 | Item do pedido (Champions) com especificação de gravação (Gifts) | **Design**: fila Programado/Urgente/Diário (a ordem dos fechamentos é definida por Compras — regra de 2024), ficha técnica com as quantidades da regra do dono de 06/12/2026 — peça lisa: quantidade vendida + quantidade liberada pela triagem (Estoki) para personalizar; peça fabricada: a O.S. já sai com +2% para o fabricante. Envia para aprovação de Compras, finaliza. No código do Design, a O.S. já tem os campos "Quantidade", "Qtd. Compra" e "Qtd. Liberada para Personalização", mas digitados à mão: **[PARCIAL]** — falta a quantidade liberada vir do Estoki e o +2% do fabricado sair calculado (`Promo_Design_V2/src/features/service-orders/pages/ServiceOrder.tsx:760-778`) | O.S. fechada → Fast (gravação interna) ou Supply (fornecedor/gravadora). O destino está em conflito: o código do Design hoje manda só ao Fast (DD-11) |
| **Arte-finalista** | **Cargo previsto, sem titular hoje** (o departamento "Arte - Final" só tem o coordenador) | P20 | O.S. atribuída | **Design** (fechamento) | Arquivo final |

## 5.4 Compras e Logística

| Cargo | Quem (Bitrix, 06/12/2026) | Entra em | Recebe | Faz | Entrega |
|---|---|---|---|---|---|
| **Coordenador(a) de Compras** | Amanda Lima (Coordenação - Compras) | P20 (aprova ficha), P21–P25, P29 (reprovação) | Solicitações (Champions/Design); fichas de O.S. para aprovar; atrasos; reprovações da triagem | **Supply**: alçada, cotação, seleção, acompanhamento de produção (peça piloto **só quando o cliente pede** — RN-12; risco, atraso), liberação para coleta; **Design**: aprovação da ficha. **Decide troca, devolução do lote ou conserto** quando a triagem reprova, junto com Estoque e Gravação/Manuseio (regra do dono, conversa de 02/12/2025); toda reprovação abre ocorrência com o fornecedor (OCF) e retém o saldo (RN-34). **Prioriza as filas** de Artes, Triagem e Manuseio no fim do dia anterior: evento primeiro, depois prazo (regra de 2024). Fornecedor sem resposta à OCF: 24 h úteis → coordenador; 48 h → diretor (proposta plano-D53, pendente) | O.S. aprovada; `compra.coleta_autorizada` |
| **Analista de Compras / Comprador** | Engel Oliveira (Analista de Compras) | P21–P24 | Solicitação atribuída | **Supply**: vê quantas peças foram vendidas e quantas comprar — **+2% na maioria dos casos, +3% em vidro e porcelana** (regra do dono, 06/12/2026; no Supply **[A CONSTRUIR]**: a busca no código não achou esses campos); cotação em até 8 h úteis (RN-16; fornecedores do Gifts + contatos do Singu, envio pelo Zapp), ordem de compra (API XBZ/SPOT ou e-mail), **pede** o pagamento ao Finance — Compras não paga (plano-D1, 5.13); sinal de no máximo 50% e saldo só depois da triagem aprovada (RN-21; ver conflito DD-29); envio do comprovante ao fornecedor | `compra.emitida`; `pagamento.solicitado` |
| **Coordenador(a) de Logística** | Andressa Galvão e Marcus Vinicius (Coordenação - Logística) | P19, P26–P27, P35, P38–P39, P41 | Pedido liberado para produção; coletas autorizadas (Supply); romaneios prontos (Estoki) | Define a **data-limite de despacho** do pedido, e todos os times trabalham contra ela (desenho do dono, HEFLO §10). **Loggi**: o Loggi decide o modal e cota; o Lalamove só executa a corrida (plano-D2). Cotação multi-transportadora, coleta, despacho, rastreio, ocorrência, comprovante, conciliação de fatura; **Lalamove**: corridas em SP (aprova motorista novo/risco) | `coleta.realizada`, `frete.selecionado`, `pedido.entregue` |
| **Analista de Logística** | Tiago (Analista de Logística) | P26–P27 | Coletas a agendar | **Loggi** (coletas) e **Lalamove** | Coleta agendada |

## 5.5 Operação São Paulo

| Cargo | Quem (Bitrix, 06/12/2026) | Entra em | Recebe | Faz | Entrega |
|---|---|---|---|---|---|
| **Coordenador(a) de Expedição – Entrada** | Gabriel Souza (Coordenação - Expedição - Entrada) | P28 | Recebimentos esperados (Loggi); chegadas | **Estoki**: recebimento — conta os volumes **sem abrir** e bipa cada um (RN-33); divergência de volumes | `recebimento.conferido` |
| **Ajudante de carga e descarga** | Joabe Soares (Ajudante - Carga e Descarga; Entrada e Saída) | P28, P37 | Volumes a conferir / despachar | **Estoki** (scan, balança, contagem, etiquetas) | Volumes conferidos |
| **Coordenador(a) de Estoque e Triagem** | Thais Oliveira (Coordenação - Triagem) | P29–P31 | Lotes conferidos | **Estoki**: fila de triagem (a ordem vem de Compras), triagem contra a O.S.; reprovou → OCF, material em quarentena (não grava, não expede) e embalagem original guardada; a decisão de troca ou conserto é do Coordenador de Compras (RN-34); agendamento com a gravação | `triagem.ok` / `triagem.reprovada` |
| **Especialista de Triagem / Analista de CQ** | **Cargo previsto, sem titular hoje** | P29 | Lotes a triar | **Estoki**: triagem contra a O.S., AQL, fotos, repescagem | Peças aprovadas/reprovadas |
| **Estoquista** | Sandra Costa (Auxiliar - Estoque) | P30 | Itens aprovados | **Estoki**: etiqueta, endereço, foto, reserva, separação para gravação/manuseio/expedição; toda entrega a outro setor tem aceite e foto (RN-35) | Material reservado e entregue à gravação |
| **Coordenador(a) de Gravação** | Deive Silva (Coordenação - Gravação) | P31–P32 | Itens liberados pela triagem + O.S. do Design | **Fast**: fila por técnica/estúdio, prioridade, perdas (até 2% aceito; acima, quem gravou repõe ou abate — RN-13), reposição | `gravacao.concluida` |
| **Técnicos e ajudantes de gravação** (serigrafia, laser, DTF; no desenho 2026 também tampografia, aplicação, prensa, hot stamping, UV, sublimação, telas e clichês, corte) | Serigrafia: Wellington Matoso de Moura (Técnico Serigrafia), Camila (Técnico - Serigrafia), Roberto Fernando de Jesus (Gravação). Laser: Lucas Nascimento (Técnico - Laser); Giselia Guerrazzi e Brian Lopes (Ajudante - Laser). DTF: Kethelly Santos (Ajudante - Dtf). Tampografia: sem ninguém ativo | P32 | Ordem na fila do seu estúdio | **Fast** (quiosque/estação): START, peça piloto **só quando o cliente pediu** (RN-12), produção, finalização com qtd. e perdas | Peças gravadas |
| **Coordenador(a) de Manuseio** | Ana Maria (Coordenação - Manuseio e Embalagem) | P33 | Itens gravados / personalizados do fabricante | **Fast** (painel de embalagem): fila por time, kits, perdas | `manuseio.concluido` |
| **Embalador** | 10 com o cargo "Embalador a Mão": Karina Gonçalves, Luciana Souza, Maria Tania Ferreira, Gisely Lourenço, Eliana Portilio, Fabiana Rodrigues, Cassia Ferreira, Lais Rodrigues, Ana Paula Moraes, Paula Santos | P33 | Tarefa de embalagem | **Fast** (checklist, contagem) | Itens embalados |
| **Coordenador(a) de Expedição – Saída** | Wesley (Coordenação - Expedição) | P34, P37 | Pedidos completos; documento fiscal de saída conforme o modo fiscal do pedido (NF de simples remessa ou NF de venda) | **Estoki**: romaneio, conferência final, presente do comprador (5.12), etiquetas (Mini DANFE), BOX, coleta com foto da coleta e dos documentos do motorista | `pedido.despachado` |

## 5.6 Financeiro

| Cargo | Quem (Bitrix, 06/12/2026) | Entra em | Recebe | Faz | Entrega |
|---|---|---|---|---|---|
| **Analista de crédito (Contas a Receber)** | Larissa Silva (Analista Financeiro) | P16 | `credito.solicitado` (Champions) | **Finance** `/credito`, em até 2 h úteis (RN-16), pela regra do dono (RN-07..RN-09): cliente novo ou reativado → define o limite, **50% de sinal + 50% na entrega**, produção só com o sinal; cliente ativo dentro do limite e com consulta de até 90 dias → liberação automática; acima do limite ou consulta vencida → reconsulta (Serasa + score interno); boleto vencido há 15 dias ou restrição → só pagamento antecipado. **[PARCIAL]**: os dois lados existem e a ida foi exercitada em teste (160 análises de teste); a decisão e a volta ao Champions ainda não foram exercitadas | `credito.decidido` |
| **Faturamento** | Clarkson Gabriel (Assistente Administrativo) e Larissa Silva, no departamento "Financeiro - Faturamento e Contas a Receber" | P19, P36 | Pedido formalizado (cobrança do sinal); pedido completo + frete selecionado; pedido de NF de venda e boleto feito pelo Closer depois da entrega | **Finance**: títulos; documento fiscal conforme o modo fiscal do pedido — NF de simples remessa com a carga e NF de venda até 3 dias depois da entrega, ou NF de venda já na saída (plano-D16); o modo é escolhido pelo vendedor (RN-18; ver conflito DD-27) e, depois de formalizado, só o Financeiro muda; NF pelo Bling com a empresa emissora; boleto em 14 dias, até 3x só acima de R$ 5.000 (RN-10); faturamento parcial só com a marcação no pedido (plano-D17); envio ao cliente pelo Zapp | `nf.autorizada`, `boleto.emitido` |
| **Contas a Receber / Cobrança** | Larissa Silva (Analista Financeiro) | P40 | Títulos vencendo/vencidos | **Finance**: régua pelo Zapp, acordos, baixa, conciliação. Boleto vencido há 15 dias bloqueia venda a prazo até regularizar (RN-09). Atraso do cliente não mexe na comissão (RN-02) | `titulo.pago` / `titulo.vencido` |
| **Contas a Pagar** | Larissa Silva (Analista Financeiro); chefe do departamento: Danila Silva | P23, P41 | Pedidos de pagamento (Supply, Loggi, DP) | **Finance**, numa visão própria que Compras não vê (5.13): valida PIX/boleto, alçada (acima de R$ 5.000, 1 aprovador que não seja quem lançou), paga, comprovante. Saldo de fornecedor só depois da triagem aprovada e sem OCF aberta (RN-21, RN-34) | `pagamento.efetuado` |
| **Controladoria** | Danila Silva (departamento "Auditoria, Gestão de Produtividade e Patrimônio") | transversal | Todas as entradas e saídas | **Finance**: auditoria 1:1, conciliação, anomalias, DRE, centro de custo; patrimônio, suprimentos internos e assinaturas (RN-32) | Relatórios |

## 5.7 Pessoas, TI e apoio

| Cargo · Quem (Bitrix, 06/12/2026) | Sistema | O que faz | Liga-se a |
|---|---|---|---|
| **Coordenador / Analista / Assistente de DP** · **cargo previsto, sem titular próprio hoje** (no departamento só está a Diretora Financeira, Danila Silva) | **DP V3** | Admissão (5 fases), ponto, folha, férias, atestados, vales (até 30% do salário, 1 por mês, pedido pelo Zapp e aprovado pelo Finance — RN-15, plano-D26), comissão firme na folha, desligamento, comunicados (pelo Zapp). O DP V3 absorve o People Hub e o My Place sem perder nada (RN-31) | Publica `colaborador.criado/alterado/desligado` para todos os sistemas (login, perfis, Task Gifts, Visão, Sentinela) |
| **Coordenador / Analista de RH – Talentos** · **cargo previsto, sem titular próprio hoje** (idem) | **DP V3** ou **Match** (DD-09) + **Multiplixe** + **Task Gifts** | Recrutamento e seleção, onboarding, treinamento, avaliação | Contratado → admissão no DP |
| **Coordenação - Tecnologia e Processos** · Abner Pereira; na equipe, Murilo (sem cargo no Bitrix) | **Fator X V2**, infraestrutura, **Sentinela**, **Visão** | Agentes de IA (todos nascem no Fator X; um por sistema e um por vendedor — RN-29), cota de IA (RN-28), acessos, monitoramento | Acessos do colaborador novo (sem sistema hoje) |
| **Prospecção de Empresas** · Gabriel (Tecnologia e Gestão) | Bitrix24 hoje | Faz hoje a prospecção que, no desenho ALVO, é do SDR e da Inteligência de Dados (5.2) | Comercial |
| **Gestão de Processos** · sem cargo com esse nome no Bitrix hoje | Bitrix24 até a aposentadoria → este manual | Desenho e melhoria de processos | Todos |
| **Especialista de Manutenção** · **cargo previsto, sem titular hoje** (departamento sem ninguém ativo) | **Fast** (TPM) | Manutenção preventiva/corretiva das máquinas | Gravação |
| **Limpeza e Conservação** · **cargo previsto, sem titular hoje** | — | Limpeza, copa | Insumos pelo Supply/Estoki |

## 5.8 Um dia de trabalho, ponta a ponta (exemplo)

> Cliente "Cooperativa X" (cliente novo, primeira compra) pede 500 canetas gravadas a laser e 200 bonés bordados, e quer aprovar uma peça piloto do boné. A mensagem chega ao WhatsApp de um Closer.

1. **Dia 1, 09:00 — Closer** recebe a mensagem no **Zapp**, no número dele (plano-D7); o Zapp reconhece o número pelo **Singu** e mostra a ficha. Cria a oportunidade no **Champions**. (Se a mensagem chegasse ao número geral, o lead iria para a fila única e o **coordenador comercial** o distribuiria — RN-06. O primeiro contato sai em até 1 h útil — RN-16.)
2. **Dia 1, 09:20 — Closer** monta o orçamento no **Gifts**: caneta (pronta-entrega liso, laser, 1 cor, 40×10 mm) e boné (fabricado personalizado, bordado frontal). Desconto até 15% ele dá sozinho; acima disso, o coordenador comercial aprova (RN-04). Pede layout.
3. **Dia 1, 09:25 — Coordenadora de Criação** recebe a O.S. de criação no **Design** (aviso pelo Zapp) e distribui para a **Designer**. Prazo do layout: 8 h úteis (RN-16).
4. **Dia 1, 11:00 — Designer** entrega os 2 mockups; a coordenadora aprova; o mockup volta ao Gifts; o Closer recebe o aviso. (Ajustes pedidos pelo cliente não têm limite de rodadas; o Closer faz a ponte — RN-23.)
5. **Dia 1, 11:30 — Closer** gera o PDF; o orçamento vai ao **Champions**, que o envia ao cliente pelo **Zapp** (WhatsApp + e-mail). A proposta vale 7 dias (RN-05); o Champions faz o follow-up em 4 h, 24 h e 48 h (plano-D3).
6. **Dia 3 — Cliente** aprova. O **Champions** converte em pedido; como é a 1ª compra, pede a análise de crédito ao **Finance**.
7. **Dia 3 — Analista de crédito** responde em até 2 h úteis (RN-16): cliente novo → o Finance define o limite, e a condição é **50% de sinal + 50% na entrega**; a produção só começa com o sinal pago (RN-07). (Parcelar em até 3 vezes só vale para cliente ativo e pedido acima de R$ 5.000 — RN-10.)
8. **Dia 3 — Closer** formaliza: manda o e-mail-modelo (prazo, arte, quantidade, CNPJ, endereço, pagamento) ao **e-mail corporativo de um contato cadastrado no Singu**, e o cliente responde "APROVADO" (RN-24; WhatsApp não formaliza). No pedido, o Closer marca o modo fiscal (RN-18 — ver conflito DD-27), a peça piloto do boné pedida pelo cliente (RN-12) e o presente do comprador (5.12). Nesse momento nasce a **provisão da comissão** do Closer, e a venda conta para meta e ranking (RN-02, RN-25). O **Faturamento** emite a cobrança do sinal de 50%.
9. **Dia 4 — Cliente** paga o sinal; o Finance confirma e o pedido é liberado para produção. A **Logística** define a data-limite de despacho, e todos os times trabalham contra ela. O **Champions** desagrupa: a caneta vai ao **Supply** (compra) e ao **Design** (O.S.) ao mesmo tempo; o boné vai primeiro ao **Design** (O.S. antes da compra).
10. **Dia 4 — Arte-final** fecha as duas O.S. (a da caneta com a quantidade vendida e, depois da triagem, a liberada para personalizar; a do boné já com +2%); **Compras** aprova as fichas. O **Comprador** cota em até 8 h úteis (RN-16), vê no Supply as quantidades a comprar (regra do dono, 06/12/2026): compra 510 canetas na XBZ (500 vendidas +2%) pela API e envia o pedido do boné à confecção com a O.S., que já sai com +2% (204 bonés). Ele **pede** os pagamentos ao Finance: a XBZ conforme a condição da importadora; a confecção com sinal de no máximo 50% (RN-21). Compras não paga (plano-D1).
11. **Dia 4 — Contas a Pagar** confere e paga, na visão do Financeiro que Compras não vê (5.13); acima de R$ 5.000, aprova uma pessoa diferente de quem lançou. O comprovante volta ao Supply e segue ao fornecedor pelo Zapp. (Daqui em diante o cliente não pode mais cancelar, porque o material foi comprado — RN-11.)
12. **Dia 5 — Logística**: o **Loggi** decide o modal e chama o **Lalamove** para buscar as canetas no depósito da XBZ (Cambuci) (plano-D2); chegam no mesmo dia em SP.
13. **Dia 5 — Expedição Entrada** conta os volumes, sem abrir, e bipa cada um no **Estoki** (RN-33); a **Triagem** abre, confere contra a O.S. e aprova; a **Auxiliar de Estoque** reserva para o pedido e entrega à gravação, com aceite e foto (RN-35).
14. **Dia 6 — Técnico de laser** dá START na **Fast** e grava as 510 peças liberadas pela triagem (500 vendidas +2%), registrando 4 perdas (0,8%, dentro dos 2% aceitos — RN-13). Sem peça piloto: o cliente não pediu para a caneta (RN-12).
15. **Dia 7 — Manuseio** embala na **Fast**; volta ao Estoki como "embalado".
16. **Dia 13 — Comprador** recebe da confecção a foto da peça piloto do boné; o **Closer** pede a aprovação ao cliente; aprovado, o lote é liberado (RN-12). O **Loggi** cota a coleta na confecção.
17. **Dia 17 — Bonés** chegam: a Entrada conta e bipa; a **Triagem** confere contra a O.S. e aprova. Só agora o Comprador pede o **saldo** da confecção e o Finance paga (RN-21; ver conflito DD-29). (Se a triagem reprovasse: ocorrência com o fornecedor — OCF — com fotos, material em quarentena e pagamento retido; o **Coordenador de Compras** decide entre troca, devolução ou conserto — RN-34.) Os bonés vão ao manuseio.
18. **Dia 18 — Comissão**: 15 dias depois do pedido (Dia 3), a provisão do Closer fica **firme** (RN-02). Daqui em diante, só um cancelamento do cliente a estorna, e por inteiro; atraso de pagamento não mexe nela.
19. **Dia 18 — Expedição Saída** fecha o romaneio no **Estoki** (pedido completo) e põe o presente do comprador na caixa (5.12); o **Loggi** recota com o peso real; o **Faturamento** emite a **NF de simples remessa**, que acompanha a carga (modo "remessa + venda após a entrega", plano-D16). Na coleta, o motorista assina uma via da NF e a foto da coleta fica no pedido. O **Loggi** rastreia e avisa cliente e Closer pelo Zapp.
20. **Dia 21 — Entrega** com comprovante; o **Champions** marca "Entregue"; o **Singu** passa o cliente a "ativo" na carteira do Closer (RN-03). O **Closer** faz o pós-venda (NPS pelo Zapp), confirma com o cliente a data e o meio de pagamento dos 50% restantes e pede ao Financeiro a NF de venda e o boleto. O **Faturamento** emite a NF de venda em até 3 dias depois da entrega (plano-D16) e cobra os 50% restantes (RN-07); o **Finance** dá baixa quando o cliente paga. A comissão firme é paga na folha pelo **DP V3**; os percentuais ainda não foram definidos (DD-32).

> **Situação da construção (06/12/2026):** crédito Champions ⇄ Finance **[PARCIAL]** — os dois lados existem e a ida foi exercitada em teste (160 análises de teste); a decisão e a volta ao Champions ainda não foram exercitadas. Envio do item do Champions ao Supply **[PARCIAL]** — construído e exercitado com itens de teste; o dono mandou pausar esse envio até a O.S. levar o número do pedido (plano-D12); se a pausa já foi feita: NÃO VERIFICADO. Os demais passos estão [PARCIAL] ou [A CONSTRUIR]; o placar por passo está na Parte 9.

## 5.9 Equipe ativa no Bitrix em 06/12/2026 (resumo)

- **58 contas ativas.** Oito são robôs ou contas genéricas: Alê (Chatbot), LogPromo (Boot Logística), Claude Robô (2 contas, Automação MCP), Compras01, Financeiro - Pagamentos, Suporte Fale Fácil e Departamento - Tecnologia.
- **Duas contas do departamento "Ex-Colaboradores" continuam ativas:** Leandro (Consultor de Vendas, também listado em Comercial - Closer) e Vitoria (Compras, sem cargo).
- **Terceirizado:** Gabriel Mattozo (Terceirizados - Free Lance, sem cargo).
- **Departamentos sem ninguém ativo:** Comercial - SDR, Comercial - Inteligência de Dados, Tampografia, Manutenção/Conservação/Limpeza.
- Uma pessoa pode estar em mais de um departamento (Danila Silva está em 5; Gabriel Souza, Wesley e Joabe Soares estão em Entrada e Saída).

## 5.10 Regras que valem para todos os cargos (decididas pelo dono em 26/11/2026)

| Regra | O que muda para o colaborador | Fonte |
|---|---|---|
| **Cota de IA por pessoa** | Todo usuário tem uma cota mensal de IA, medida e mostrada no sistema do seu cargo: vendedor no Champions ("Minha IA"), Compras no Supply, Logística no Loggi, Financeiro no Finance, Artes no Design, Estoque no Estoki, Gravação no Fast. Para o vendedor, o coordenador comercial define a cota, que cresce conforme ele vende e cumpre as tarefas; nos outros times, o coordenador da área define. Acabou a cota: o sistema segue sem IA, avisa, e o coordenador pode liberar mais | RN-28 |
| **Um agente de IA por vendedor** | Todo agente de IA nasce no Fator X. Cada vendedor tem o seu, com a carteira, o número de WhatsApp, a cota e as permissões dele. O agente nasce e termina junto com o acesso dado ou retirado pelo DP V3 | RN-29, plano-D36 |
| **Zapp por departamento** | Cada time abre o Zapp com o que precisa: Compras (fornecedores, cotações, ordens), Logística (transportadoras, motoristas, coletas), Financeiro (cobrança, boletos, comprovantes, vale), Comercial (carteira, cadência). O perfil vem do cargo no DP V3 | RN-30 |
| **RH num sistema só** | DP V3, People Hub e My Place viram um sistema só, dentro do DP V3, sem perder nenhuma tela, regra ou dado. Os outros dois só são desligados depois de uma conferência de paridade de 100% e de um período de uso lado a lado | RN-31, plano-D25, plano-D26 |
| **Material bipado e com dono** | Material não anda sem bipar. Todo volume tem um responsável (custodiante), e toda passagem entre setores tem entrega, aceite e foto | RN-33, RN-35 |

## 5.11 Régua de prazos

| O quê | Prazo | Fonte |
|---|---|---|
| Primeiro contato com o lead que chega | 1 h útil | RN-16 |
| Cotação de Compras | 8 h úteis | RN-16 |
| Layout do Design | 8 h úteis | RN-16 |
| Aprovação do Financeiro | 2 h úteis | RN-16 |
| Estourou um dos quatro acima | Alerta ao gestor da área; o item aparece como "Atrasado" na linha do tempo do pedido | RN-16 |
| Follow-up do orçamento | 4 h, 24 h e 48 h (no Bitrix, o BizProc 4852 já dá esse prazo de retorno conforme a prioridade) | plano-D3; Bitrix ao vivo |
| Validade da proposta | 7 dias; vencida, o vendedor reemite com o preço atualizado | RN-05 |
| Lead ou orçamento parado | 15 dias → volta ao coordenador comercial; alerta no 10º dia | RN-20 |
| Carteira de quem saiu | Redistribuída em até 48 h | RN-19 |
| Disputa de carteira | Coordenador comercial decide em 24 h | plano-D39 |
| Resposta do fornecedor a uma OCF | 24 h úteis → coordenador de Compras; 48 h → diretor | proposta plano-D53 (pendente) |
| Aceite de volume entregue a outro setor | 15 min → alerta; 1 h → pendência | RN-35 |
| **Toda tarefa com prazo** (cartão) | **Prestes a vencer** (2 dias antes) → **Hoje** → **Vencido** (+1 dia, alerta ao coordenador) → **Atrasado** (+2 dias, alerta ao coordenador e à direção) → **Risco iminente** (+3 dias, coordenador e direção) | desenho do dono, planilha `00 - Prazos de Tarefas.xlsx` (servidor) |
| Mensagens ao cliente | Transacionais (proposta, status, boleto): 7h–21h, todos os dias. Marketing: segunda a sexta, 8h–18h | RN-17, plano-D11 |

Horas úteis seguem o mesmo calendário de feriados em todos os sistemas.

## 5.12 Presente do comprador

- **Quem escolhe:** o Closer, com a gestão, escolhe no pedido um presente para quem comprou, conforme o valor do pedido e sem repetir presente para a mesma pessoa (caderno de processos de Logística de 2024, §8.1).
- **Procedimento na Expedição Saída** (desenho do dono, planilha `Pipeline - Expedição - Saída` do servidor):
  1. retirar o presente do estoque de presentes;
  2. imprimir a etiqueta com o nome do presenteado;
  3. pôr o presente no saco de presente e lacrar;
  4. colocar na caixa do pedido, **por cima**, para ser achado fácil;
  5. tirar foto e colar na caixa a etiqueta verde **"PRESENTE"**.
- A Logística registra data, cliente, pessoa e presente.
- **Situação: [A CONSTRUIR].** A validação não encontrou essa função em nenhum sistema novo. Sugestão: o Champions guarda a escolha e o histórico; o Estoki separa.

## 5.13 Compras pede, Financeiro paga (controle contra fraude)

- **Decisão do dono (plano-D1, 25/11/2026):** o Finance paga e o Supply só pede. A conferência do Supply (pedido × nota × recebimento) vira uma checagem antes do pedido de pagamento.
- **Duas visões separadas** (desenho do dono, HEFLO §8.3): Compras pede e acompanha (no Bitrix, SPA 1436 "Pagamentos Compras"); o Financeiro trabalha numa visão própria que **Compras não vê** (SPA 1424 "Compras – Financeiro CP"). Fornecedor, cliente e valor chegam copiados e não podem ser alterados no caminho.
- **Alçada no Finance V2:** conta a pagar acima de R$ 5.000 precisa da aprovação de 1 pessoa que não seja quem lançou.
- **Custo maior que o cotado:** o Comprador não lança custo acima do previsto no orçamento. Ele abre uma solicitação de alteração de valor (antes, depois, motivo), e o Financeiro aprova ou recusa. O bloqueio do pagamento enquanto a solicitação estiver pendente está planejado.
- **Aceite do cliente:** só vale o e-mail corporativo de um contato cadastrado (RN-24). Essa é a lição do caso de vendas forjadas de out/2026 (ver DD-31).


---

# PARTE 6 — CATÁLOGO DE SISTEMAS

> Manual do Ecossistema Promo Brindes · retrato de **06/12/2026** (versão 1.1).
> Fontes: os dossiês de cada sistema (pasta `sistemas/`) e a validação de 06/12 (relatórios V1 a V6), que conferiu parte
> dos números no código e nos bancos, só leitura. O que ninguém conseguiu provar continua **NÃO VERIFICADO**.

## Como ler

- **Papel (desenho-alvo do dono)** = a decisão do dono de 06/12/2026. Quando o sistema não aparece nessa decisão, a ficha
  usa o papel descrito no dossiê e avisa: "papel segundo o dossiê". No Mapa rápido esses sistemas levam **\***.
- **Critério do dono (06/12/2026):** nenhum sistema está em produção; todos estão em implantação. Cada função ou
  integração é avaliada pelo que está **construído**, com só 5 marcas:
  - **[CONSTRUÍDO]** = existe no código e já foi exercitado (teste, dado de teste ou execução registrada).
  - **[CONSTRUÍDO, SEM TESTE]** = existe no código, nunca exercitado de ponta a ponta.
  - **[PARCIAL]** = parte construída; a ficha diz o que falta.
  - **[A CONSTRUIR]** = só no plano.
  - **[DEFEITO]** = construído, mas o código faz a coisa errada; a ficha diz o quê e onde (arquivo:linha).
  - **NÃO VERIFICADO** = ninguém conseguiu provar.
- Tabela vazia, "0 registros" ou "dados de teste" não são falha: contagens aparecem só como prova de exercício.
- **Fonte**: `(§6.2)` = seção do dossiê do próprio sistema. `arquivo:linha` = arquivo do repositório citado pelo dossiê.
  "Dossiê X §N" = seção de outro dossiê.
- Termos que aparecem muito:
  - **Edge function** = rotina que roda no servidor (Supabase).
  - **Webhook** = aviso automático de um sistema para outro.
  - **Outbox** = fila de saída de eventos.
  - **Cron** = rotina agendada.
  - **RLS** = regra de permissão do banco.
- Quem é quem na empresa (cargos, polos, departamentos): ver `anexos/ORGANOGRAMA.md`.

## Mapa rápido (uma linha por sistema)

| Camada | Sistema | Papel em uma linha | Situação hoje (em implantação; o que está construído) |
|---|---|---|---|
| Comercial e Clientes | [Promo Champions V2.1](#promo-champions-v21) | Centro e dono do pedido | Construído e exercitado com dados de teste (957 vendas de teste em 02/12). Crédito: ida exercitada em teste, volta sem teste. Ainda não recebe o orçamento completo do Gifts nem chama o Singu |
| Comercial e Clientes | [Promo Gifts V4](#promo-gifts-v4) | Produtos, gravações e orçamento | Catálogo e gravação construídos (~8,5 mil produtos, ~28,4 mil preços de gravação). Orçamento exercitado (~4 orçamentos, 5 pedidos). Envio ao Champions **[DEFEITO]**: aponta para o banco antigo |
| Comercial e Clientes | [Singu V2](#singu-v2) | Clientes, fornecedores e transportadoras | Cadastro carregado (56.979 empresas ativas; 35.122 clientes com vendedor). A tela de empresas ainda não mostra ao vendedor a própria carteira. Rodízio ligado, à espera das compras do Champions |
| Comercial e Clientes | [Promo Lux V2](#promo-lux-v2) | Acha empresas do perfil ideal (ICP) e cadastra no Singu | Nota ICP, raspagem e enriquecimento construídos; banco em implantação (5 empresas, `docs/estado` 04/12). Raspagem ainda não guarda o resultado; envio ao Singu [A CONSTRUIR] |
| Comunicação | [Zapp Web V2](#zapp-web-v2) | Canal único de conversa (WhatsApp/e-mail) | Construído. Em implantação: a equipe ainda responde pelo celular (06/12: 626 respostas no celular em 7 dias, nenhuma pela tela). Transferir funciona; encerrar existe, sem uso na tela desde 27/09 |
| Comunicação | [Hello V3](#hello-v3) | Central telefônica | Construído; uso NÃO VERIFICADO; as 5 linhas da empresa seguem no Bitrix24 até a portabilidade |
| Comunicação | [Fuxico V2](#fuxico-v2) | Rastreio de e-mail do Gmail → Champions/Supply | Rastreio construído; hoje só entrega ao Bitrix/Slack. Fica no ecossistema: DD-03 (06/12) substitui o plano-D8/FU-01 |
| Comunicação | [Zapp Web V3](#zapp-web-v3) | Próxima versão do Zapp | Sem ficha completa; relação com o V2 NÃO VERIFICADA (pendente do dono); último commit 01/12 |
| Comunicação | [Evolution API Stack](#evolution-api-stack) | Servidor de WhatsApp | Em uso hoje por vários sistemas, cada um direto; no alvo só o Zapp fala com ele |
| Operação do Pedido | [Promo Design V2](#promo-design-v2) | Mockup/arte e fechamento de O.S. | O.S. → Fast exercitada (24/11), sem o arquivo. Envio ao Supply desligado de propósito desde 03/12 (PND-10). Artes ainda no Bitrix24 e num app da VPS |
| Operação do Pedido | [Promo Supply V2](#promo-supply-v2)\* | Compras | 284 itens do Champions (24–26/11) parados na triagem porque chegam sem valor nem prazo. Compras ainda opera por WhatsApp e planilha |
| Operação do Pedido | [Fast Gravações V2](#fast-gravações-v2)\* | Gravação e manuseio | Fila/Kanban exercitada (~650 ordens). 93% do banco é log de erro; aviso ao Bitrix falha em silêncio |
| Operação do Pedido | [Estoki V2](#estoki-v2)\* | Recebimento, triagem, estoque, romaneio | Recebe o catálogo do Gifts (20.877 produtos); triagem e romaneio exercitados em pequena escala (37 lotes, 25 romaneios) |
| Operação do Pedido | [Loggi Flow V2](#loggi-flow-v2)\* | Frete: cotação, coleta, despacho, rastreio | Construído; banco em implantação (coletas e entregas de teste apagadas em 05/12); 5 transportadoras cadastradas |
| Operação do Pedido | [Lalamove V2](#lalamove-v2)\* | Corridas urbanas | Exercitado com 50 pedidos de teste; a operação segue no Bitrix (SPA 1690) + n8n |
| Financeiro | [Promo Finance V2](#promo-finance-v2)\* | Crédito, NF, boleto, cobrança, pagamentos | Crédito exercitado em teste (160 análises de teste, 01–06/12, nenhuma decidida). Emissão de NF desligada na tela. NF e pagamento reais seguem no Painel Financeiro da VPS |
| Financeiro | [Tributus](#tributus)\* | Planejamento tributário | Não é sistema separado: é módulo do Promo Finance V2 |
| Financeiro | [Painel Financeiro da VPS](#painel-financeiro-da-vps) | Onde NF e pagamento reais acontecem hoje | Em uso (n8n + Bling); a ser substituído pelo Promo Finance V2. Sem ficha completa |
| Pessoas e Gestão | [Departamento Pessoal V3](#departamento-pessoal-v3) | Colaboradores e cargos | Construído; 16 colaboradores cadastrados (01/12); departamentos e cargos ainda são de demonstração |
| Pessoas e Gestão | [Visão V2](#visão-v2) | Videomonitoramento com IA | 19 câmeras e 993 alertas após limpeza de dados falsos (PR #268); não lê nenhum sistema |
| Pessoas e Gestão | [Sentinela V2](#sentinela-v2) | Monitoramento dos PCs dos colaboradores | Alertas exercitados até 11/08/2026 (483 WhatsApp, 504 Slack). Cópia de Singu, DP e Gifts entrou em 06/12 (#546), com chave de administrador |
| Pessoas e Gestão | [Task Gifts V2](#task-gifts-v2) | Gamificação dos colaboradores | Construído; ainda sem usuários finais (auditoria 08/2026) |
| Pessoas e Gestão | [Match](#match-ats-de-recrutamento)\* | Recrutamento e seleção | Duplica o recrutamento do DP V3, em outro banco |
| Pessoas e Gestão | [Multiplixe V2](#multiplixe-v2)\* | Treinamento interno | Construído (320+ testes); uso não informado no dossiê |
| Sites para clientes | [Promo Brindes V1](#promo-brindes-v1) | Site público e pedido de orçamento | Pedido de orçamento chega por e-mail; não vira lead no Singu nem no Champions. WhatsApp pronto no código e desligado |
| Sites para clientes | [Brindes Sicoob V2](#brindes-sicoob-v2) | Portal das cooperativas Sicoob | Exercitado com 14 pedidos de teste; faz pedido, aprovação por link, arte, NF e envio por conta própria, sem ponte com o Champions |
| Sites para clientes | [Promo Brindes Premium V1](#promo-brindes-premium-v1) | Vitrine premium | Prévia técnica privada, 8 produtos, não coleta leads |
| Sites para clientes | [promo-site-porto](#promo-site-porto) | Site WordPress, sem git | Papel NÃO VERIFICADO. Sem ficha completa |
| Plataforma e IA | [Fator X V2](#fator-x-v2) | Fábrica dos agentes de IA | Construído; nenhuma função de negócio com execução registrada; só o Sales Machine o usa; lê bancos antigos de RH e WhatsApp |
| Plataforma e IA | [Cérebro](#cérebro)\* | Memória das IAs | Não é sistema de negócio |
| Descontinuados ou fora do fluxo | [Sales Machine V1](#sales-machine-v1)\* | Prospecção ativa (motor vai para o Champions, plano-D21) | Ligação com o Lux **[DEFEITO]**: contrato diferente nos dois lados. Porte para o Champions não começou |
| Descontinuados ou fora do fluxo | [Brindes Web V1](#brindes-web-v1-brindeshub)\* | Marketplace de brindes de terceiros | Negócio à parte; 12 produtos cadastrados, pendentes (02/12) |
| Descontinuados ou fora do fluxo | [People Hub V2 e My Place V2](#people-hub-v2-e-my-place-v2)\* | "Absorvidos" pelo DP V3 | Absorvidos só no papel: apps no ar, nenhum código portado ao DP V3 |
| Descontinuados ou fora do fluxo | [Promo Hub](#promo-hub)\* | Nenhum papel ativo | Protótipo com dados aleatórios / monorepo abandonado (dossiê) |
| Descontinuados ou fora do fluxo | [Singu V1](#singu-v1) | Versão antiga do Singu | Destino: arquivar depois de conferir que nada roda nela. Sem ficha completa |
| Descontinuados ou fora do fluxo | [Bitrix24](#bitrix24-a-aposentar) | A aposentar | Leads vivos (~17 por dia útil) e cadastros; cartões de processo eram teste |
| Descontinuados ou fora do fluxo | [Ideias de Novos Sistemas](#ideias-de-novos-sistemas-pasta-do-servidor)\* | Planilha, não é sistema | — |
| Descontinuados ou fora do fluxo | [hermes-promo](#hermes-promo)\* | Bot de infraestrutura | Só identificação (ordem do dono: não trabalhar nele) |

\* Papel tirado do dossiê; o dono ainda não confirmou.

## Conflitos entre dossiês e decisões que dependem do dono

Os dossiês discordam entre si ou contra a decisão de 06/12 nestes pontos. A ficha de cada sistema traz o detalhe.

1. **Fuxico V2 — resolvido pela DD-03:** a decisão de 06/12 o mantém (Gmail → Champions/Supply). DD-03 (06/12)
   substitui plano-D34 (Loggi mestre de transportadoras) e plano-D8/FU-01 (aposentar o Fuxico); o Loggi guarda só os
   dados de API da transportadora, ligados ao cadastro do Singu (validação V3-C-04; V5-45; dossiê Fuxico §8).
2. **Dono das transportadoras — resolvido pela DD-03:** Singu, como dizem a decisão de 06/12 e o documento do
   repositório do Loggi. O plano-D34 (Loggi) foi substituído pela DD-03 (ver item 1; dossiê Loggi §6).
3. **Recrutamento:** existem dois, o Match e o módulo `/recrutamento` do DP V3, em bancos diferentes (dossiê Match §2, §8).
4. **Destino da O.S.:** hoje toda O.S. "Pronta" vira trabalho no Fast. O plano manda gravação terceirizada e produto
   fabricado ao Supply, com aprovação de Compras. O envio Design → Supply está desligado de propósito desde 03/12
   (dossiê Design §6.2). O dossiê do Supply só diz que não se sabe se está ligado. **Choque de decisões:** o Design já
   segue, no código, a regra "O.S. só para o Fast" (PND-10, 03/12: `Promo_Design_V2/docs/pendencias/PND-10-webhooks-erp.md:12-22`),
   enquanto a recomendação da DD-11 é "ambos, conforme o destino da gravação". Se o dono aprovar a DD-11, é preciso
   religar o envio ao Supply só para gravação externa e fabricado (validação V2-OP-03).
5. **Envio Champions → Supply:** o código existe e a ida foi exercitada: 284 itens chegaram ao Supply entre 24 e 26/11
   e estão parados na triagem. A decisão plano-D12 manda pausar o envio (dossiê Supply §6). **Causa real:** o
   Champions não manda valor nem prazo (`Promo_Champions_V2.1/supabase/migrations/20261128130000_analise_credito_primeira_venda.sql:196-206`),
   embora o Supply já saiba receber valor (`receive-os-sync/mapping.ts:16-23`); os e-mails dos vendedores não batem
   com os usuários do Supply; nada novo chegou desde 26/11 (validação V2-OP-11).
6. **DP V3 → Sentinela:** o dossiê do DP diz "nenhum sistema consome o DP". O do Sentinela mostra uma leitura nova, de
   06/12 (#546), sem agendamento (dossiê Sentinela §6).
7. **Multiplixe × Multiplix:** o dossiê do Singu põe "cadência" no Multiplixe. O Multiplixe só faz treinamento; o disparo
   em massa é o módulo "Multiplix" do Zapp (dossiê Multiplixe §2; Zapp §3.3).
8. **Duas Evolution (WhatsApp):** a instância `wpp2` (VPS AtomicaBR) aparece no Champions, no Singu e no Zapp V3. O Zapp V2
   usa a instância `PRINCIPAL` (Evolution GO, Hostinger), e o Loggi usa uma instância com o mesmo nome. Se são o mesmo
   número: NÃO VERIFICADO (dossiê Zapp §6.4, §10).
9. **Segurança, a tratar com o dono:** os dossiês registram uma senha de produção no histórico público do Estoki
   (SEC-01), uma chave de serviço do My Place que vazou e não teve a troca confirmada, e chave e senha de banco expostas
   num arquivo do Brindes Web V1. Os valores não foram copiados para este manual.
10. **Saldo do fabricado (quando pagar os 50% restantes):** o manual 1.0 dava três momentos (antes da coleta, como no
    Bitrix 2.0; no despacho; depois da triagem). O dono já decidiu: **RN-21** — sinal de no máximo 50%, e o saldo só é
    pago depois que a triagem do Estoki aprova o material (RN-34: pagamento retido enquanto houver ocorrência aberta com
    o fornecedor). A ficha do Estoki e o passo P24 devem seguir a RN-21 (validação V2-OP-08 × V5-04).
11. **Modo fiscal do pedido — CONFLITO NAS DECISÕES DO DONO — vai para a Parte 10:** o plano-D16 manda ter um modo
    fiscal padrão no cadastro do cliente (Singu), copiado para o pedido; a RN-18 (mais recente) diz que o vendedor é
    obrigado a escolher no pedido, sem padrão. Este manual não escolhe (validação V5-14).
12. **Quem decide o vendedor de cada cliente:** hoje três lugares decidem — a carteira do Singu
    (`customers.vendedor_id`), a regra de distribuição do Zapp e o roteamento automático de leads do Champions
    (`/lead-routing`, desde 02/12, PR #878). O dono precisa escolher uma regra só; sugestão: a carteira do Singu manda e
    os outros só leem (validação V1-D-05).
13. **Telas de venda no Singu:** comissão, funil e metas são do Champions, mas o Singu continua ganhando telas de venda
    novas: comissões do vendedor em 02/12 (PR #453) e funil de vendas em 26/11 (PR #378). Sugestão para o dono:
    congelar essas telas no Singu e levar o trabalho ao Champions (validação V1-A-07).

---

## 1. Comercial e Clientes

### Promo Champions V2.1

**Dossiê completo:** [sistemas/Promo_Champions_V2.1.md](sistemas/Promo_Champions_V2.1.md)

**Papel (desenho-alvo do dono):** centro do ecossistema e dono do pedido. O vendedor envia o orçamento, faz follow-up, registra a aprovação (por e-mail), converte em pedido, acompanha as etapas, faz pós-venda e vê metas e comissão. Os outros sistemas recebem dele e devolvem status.

**O que ele NÃO faz (fronteiras):**
- Cadastro e enriquecimento de empresas e contatos → Singu V2 / Promo Lux V2 (dossiê §2).
- Catálogo, gravações, preço e montagem do orçamento → Promo Gifts V4 (§2).
- Arte, mockup e fechamento de OS → Promo Design V2 (§2).
- Compra → Promo Supply V2; crédito, boleto, NF, cobrança → Promo Finance V2; estoque físico → Estoki V2; frete e entrega → Loggi Flow V2 / Lalamove V2; WhatsApp → Zapp Web V2 (§2).

**Quem usa:** vendedor/closer, SDR (pré-vendas), LDR, gestor comercial, administrador. O Financeiro só indiretamente: a decisão de crédito chega por webhook (rotina que avisa outro sistema) (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://promo-champions-v2-1.vercel.app` (deploy automático no merge) (§1) |
| Repositório | `adm01-debug/Promo_Champions_V2.1` (público); último commit `358f1da28b` em 06/12/2026 (§1) |
| Supabase | `usyxfpqlsspldubptrdl`. O banco antigo `rapjswienfhkobhlamxb` não é mais deste sistema (§1) |
| Departamento dono | Comercial (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Painéis | Painel geral, SDR, Closer, por vendedor, painel montável (§3.1) | [CONSTRUÍDO] |
| Vendas e pipeline | Lista de vendas, Kanban de negócios em 7 colunas, clientes, mapa, agenda, atividades, tarefas (§3.1, §4.3) | [CONSTRUÍDO] (exercitado com dados de teste) |
| Motivo de perda | Ao mover um negócio para "Perdido" no `/pipeline`, pergunta motivo (lista fixa), concorrente e detalhe; grava em `sales.loss_reason` (PR #889, mergeada em 04/12/2026; `src/components/pipeline/MotivoDePerdaDialog.tsx:29-45`) | [PARCIAL] — falta tornar obrigatório (hoje dá para fechar sem responder); o "Rejeitar" do orçamento não pede motivo (validação V1-D-02) |
| Roteamento automático de leads | `/lead-routing`: regras por origem, valor e cargo do contato, 3 estratégias; gatilho `trg_auto_assign_lead_on_sale` em toda venda sem vendedor; ligado em 02/12 (PR #878) | [CONSTRUÍDO, SEM TESTE] — nenhuma regra cadastrada ainda (`src/routes/AppRoutes.tsx:556`; validação V1-D-05) |
| Orçamentos | Lista, "Novo CPQ" local, Enviar, Aprovar, Rejeitar, PDF, Converter em venda (§3.1, §7) | [CONSTRUÍDO] |
| Pedidos | Acompanhamento Criado → Confirmado → Em preparação → Enviado → Entregue; só "Confirmado" e o crédito são gravados (§4.4). A conversão (`fn_convert_quote_to_sale`) copia de cada item só nome, quantidade e preço: a gravação (técnica, local, cores) se perde (`supabase/migrations/20261208450000_quote_to_sale_audit_failure_visivel.sql:118-139`) | [PARCIAL] — faltam as etapas depois de "Confirmado" e a gravação no item |
| Análise de crédito (1ª venda) | Pedido nasce "aguardando crédito", vai ao Finance e volta aprovado/reprovado (§4.4, §6.2) | Ida [CONSTRUÍDO]: exercitada em teste — 160 análises de teste no Finance (01–06/12), 66 com marca E2E, nenhuma decidida. Volta [CONSTRUÍDO, SEM TESTE]: nenhuma decisão voltou ao Champions (validação V1-D-01, V2-OP-01) |
| Compras (ida ao Supply) | Cada item do pedido liberado vira pedido de compra no Supply (§6.3) | [PARCIAL] — a ida foi exercitada (284 itens, 24–26/11), mas sem valor nem prazo; não há volta (validação V2-OP-11) |
| Designs recebidos | Mostra ao admin as artes vindas do Promo Design (§6.4) | [PARCIAL] |
| Prospecção e cadências | Cadências, follow-up, sequências, e-mail em massa, discador; motor próprio (`auto-enroll-cadence`, `process-cadence-tasks`, `sequence-runner`, `sequence-enroll`, `sequence-record-reply`, `sequence-ab-promote`) (§3.1) | [CONSTRUÍDO, SEM TESTE] — nenhuma cadência cadastrada ainda (auditoria de 29/11; não reconferido no banco). O porte do Sales Machine (plano-D21) não começou (validação V1-D-13, A-15) |
| Comissão | Comissão do closer e do SDR quando a venda vira "ganha"; aprovar/pagar (§4.6) | [CONSTRUÍDO] (exercitado: 944 linhas de teste) |
| Metas, ranking e gamificação | Meta mensal, metas de atividade, ranking, "Race Arena", desafios (§3.1) | [CONSTRUÍDO] |
| BI e previsão | Cerca de 40 telas de análise, relatórios e previsão (§3.1) | [CONSTRUÍDO] (exercitado só com dados de teste) |
| Pós-venda (Customer Success) | NPS, saúde do cliente, visão 360, onboarding, alertas de churn (§3.1) | [CONSTRUÍDO] (exercitado só com dados de teste) |
| IA e voz | Assistentes, busca por linguagem natural, coaching, transcrição de ligações; 7 funções chamam a IA direto, 47 contando o módulo comum de IA (§3.2; validação V4-08) | [CONSTRUÍDO, SEM TESTE] (voz: nenhuma gravação ainda) |
| Catálogo, fornecedores e estoque locais | `/produtos` (17 itens), `/fornecedores` (6), `/estoque` (§3.1) | [PARCIAL] (sobrepõe Gifts, Supply, Estoki) |
| Administração e integrações | Conexões, filas de retorno ao Gifts, crédito, entrada de orçamentos, webhooks, auditoria (§3.1) | [CONSTRUÍDO] |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Orçamento (só cabeçalho) → espelho `quotes_inbound`, que só aparece numa tela de admin (o banco deixa o vendedor ler, mas não há tela para ele) | webhook `receive-quote-sync` (fluxo A) | [DEFEITO] — o Gifts aponta para o banco antigo `rapjswienfhkobhlamxb` (o atual é `usyxfpqlsspldubptrdl`) e manda só o cabeçalho | §6.1; `Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16`; validação V1-D-08 |
| Entra | Promo Gifts V4 | Orçamento com itens → cotação + venda | webhook `receive-quote-webhook` (fluxo C) | [PARCIAL] — a porta está pronta; falta quem envie: o Gifts manda para o fluxo A (`quote_sync_logs` vazio) | §6.1, §8.1 |
| Sai | Promo Gifts V4 | Mudança de status da cotação | fila + cron `notify-v4-quote-status` (5 min) | [PARCIAL] — a fila envia (2 falhas pendentes em 11/2026); o Gifts recusa `approved` quando o orçamento já está `sent` | §6.1; Gifts `fn_apply_crm_callback`, linhas 25-31 |
| Sai | Promo Finance V2 | `credito.solicitado` (pedido da 1ª venda) | outbox (fila de saída) + `credit-dispatch` (1 min) | [CONSTRUÍDO] — exercitado em teste: 160 análises de teste chegaram ao Finance (01–06/12), 66 com marca E2E | §6.2; validação V1-D-01, V2-OP-01 |
| Entra | Promo Finance V2 | `credito.decidido` (limite, parcelas) | webhook `receive-credit-decision` | [CONSTRUÍDO, SEM TESTE] — nenhuma das 160 análises foi decidida, então nenhuma decisão voltou | §6.2; `Promo_Finance_V2/supabase/functions/credito-analise/index.ts:32-33` |
| Sai | Promo Supply V2 | `pedido.criado` por item | outbox + `supply-dispatch` (1 min) | [PARCIAL] — ida exercitada (284 itens, 24–26/11), mas sem valor nem prazo, por isso parados na triagem do Supply; sem retorno | §6.3; `supabase/migrations/20261128130000_analise_credito_primeira_venda.sql:196-206`; validação V2-OP-11 |
| Entra | Promo Design V2 | `design.created/updated` | webhook `receive-design-sync` | [PARCIAL] | §6.4 |
| Sai | Cliente | Proposta: e-mail (Resend) com link do PDF assinado válido por 30 dias; WhatsApp pelo `send-multichannel-message`, com a credencial do vendedor (Twilio, Meta, Evolution ou Z-API), sem passar pelo Zapp | edge function (rotina no servidor) `send-quote-to-client` | [CONSTRUÍDO] e-mail / [CONSTRUÍDO, SEM TESTE] WhatsApp (nenhuma credencial cadastrada ainda) | §6.5, §6.6; `send-quote-to-client/index.ts:143-168,205-248`; validação V1-D-11 |
| Sai | Singu V2 | Pedido emitido (ativa o cliente e zera o relógio do rodízio) | RPC `registrar_pedido_erp` do Singu | [PARCIAL] — a porta está pronta no Singu ([CONSTRUÍDO, SEM TESTE]); o Champions não a chama (nenhuma referência no código) | Singu `supabase/migrations/20260924153509_rodizio_bloco1_erp_contract.sql:1-77`; validação V1-A-01 |
| Sai | Promo Finance V2 | Venda aprovada → título em contas a receber | fila `sales_outbox` + `sales-dispatch` → `receber-venda` do Finance | [A CONSTRUIR] na `main` — em andamento: PRs abertas Champions #1079 e Finance #770 (06/12; `gh pr view` em 06/12: OPEN); depende de migration no Finance (a coluna `origem` de `contas_receber` ainda não existe) | validação V1-D-04, V2-OP-16 |
| Entra/Sai | Bitrix24 | Empresas ↔ clientes; negócios ↔ vendas | cron `bitrix24-sync` de hora em hora | [CONSTRUÍDO] (ainda ligado) | §6.7 |
| Entra | Zendesk/Intercom/Freshdesk | Chamados de suporte | `helpdesk-sync` | [PARCIAL] | §6.8 |

**Situação real hoje:**
- **Em implantação, exercitado com dados de teste.** Em 02/12/2026: 957/957 vendas, 101/101 clientes, 124/124 contas e 574/575 cotações são de teste; a última atividade fora do teste é de 15/08/2026; 385 pedidos vêm do teste automático (§1; `docs/DECISOES_PENDENTES_DO_DONO.md:343-376`).
- Crédito: a ida foi exercitada em teste (160 análises de teste no Finance, 01–06/12, 66 com marca E2E); nenhuma foi decidida, então a volta ao Champions ainda não rodou (validação V1-D-01, V2-OP-01).
- Porte: 186 rotas, 179 edge functions, 767 migrations, 405 tabelas, 32 crons (§1).
- WhatsApp: nenhum vendedor cadastrou credencial ainda (`channel_credentials` vazio); sem credencial, o botão Enviar por WhatsApp avisa "sem credenciais" (§6.5).
- Bitrix24 sincroniza de hora em hora nos dois sentidos (§6.7).
- Webhooks genéricos e crons de pós-venda só ganharam produtor/agenda em 12/2026 (§8.13, §8.14).

**Divergências entre o desenho-alvo e o código:**
- O orçamento que o Gifts envia fica só num espelho que aparece numa tela de admin; não vira cotação, venda nem pedido para o vendedor (§6.1, §8.1; validação V1-D-08).
- Tem CPQ e catálogo próprios (`products`, 17 linhas), além de fornecedores e estoque locais: sobrepõe Gifts, Supply e Estoki (§2).
- Tabela `clients` própria; não lê nem escreve no Singu (§6.8; Singu dossiê §6.3). O cliente é casado pelo e-mail e, se não achar, pelo telefone; o id do Singu que vem do Gifts é descartado (`supabase/migrations/20261001190000_dedupe_unique_constraints.sql:140-165`; validação V1-D-09, V4-06).
- WhatsApp sai direto pelo provedor que o vendedor cadastrar (Meta, Evolution, Twilio ou Z-API), pelo `send-multichannel-message`, sem passar pelo Zapp Web V2 (§6.5; `send-multichannel-message/index.ts:128,151`; validação V4-09).
- Ponte com o Bitrix24 ativa, contra a decisão de aposentá-lo (§6.7).
- A OS vai direto ao Supply; o Design não recebe nada do Champions (§6.3, §6.4).
- Não existe aprovação do cliente por e-mail: aprovar é um clique do vendedor (§6.6). Pontos de partida que já existem: a base de banco no Gifts (`quote_approval_tokens`, sem página pública) e o portal Sicoob, com aprovação por link e assinatura (`Brindes_Sicoob_V2/supabase/functions/quote-approval/index.ts:34-79`) (validação V1-D-03, C-02).
- Na conversão em pedido, a gravação (técnica, local, cores) se perde: só nome, quantidade e preço vão para o item (validação V1-D-10).
- Um terceiro lugar decide o vendedor: o roteamento automático de leads (`/lead-routing`), além da carteira do Singu e da regra do Zapp (ver Conflitos, item 12).
- Três caminhos de aprovação dão três resultados: "Aprovar" deixa a venda "Arquivada" e sem comissão; só "Converter" gera comissão (§4.6, §8.7).
- Dois motores de cadência: o Champions já tem o seu; portar o Sales Machine (plano-D21) significa escolher qual fica e levar ao Champions o que falta (consentimento LGPD, limites diários, aprovação da mensagem da IA) (validação V1-A-15).

**Top lacunas para cumprir o papel:**
1. Definir a porta oficial e fazer o orçamento do Gifts chegar como cotação completa (com itens) para o vendedor (§8.1, §8.2).
2. Criar o retorno de status das etapas (Supply, Design, Fast, Estoki, Finance, Loggi/Lalamove) e as etapas reais no pedido (§8.3). A fila genérica `webhook_outbox` (deal.won, deal.lost, deal.stage_changed) pode servir de modelo (`supabase/migrations/20261208530000_webhook_outbox_generico.sql:1-30`; validação V1-D-14).
3. Mandar a OS ao Design antes da compra quando o material é fabricado (§8.4).
4. Enviar mensagens ao cliente pelo Zapp Web V2, não pela Evolution direta (§8.8).
5. Ler clientes do Singu e registrar o pedido lá: a porta `registrar_pedido_erp` já está pronta no Singu; falta o Champions chamá-la a cada pedido (§8.10; Singu dossiê §6; validação V1-A-01).
6. Formalizar o pedido e registrar a aprovação do cliente por e-mail (§8.5), partindo da base do Gifts e da aprovação por link do portal Sicoob.
7. Desligar a sincronização com o Bitrix24 (§8.9).
8. Mandar ao Supply valor, prazo e vendedor cadastrado em cada item; levar a gravação do orçamento para o item do pedido (validação V2-OP-11, V1-D-10).
9. Tornar obrigatório o motivo de perda (já existe, é opcional) (validação V1-D-02).

---

### Promo Gifts V4

**Dossiê completo:** [sistemas/Promo_Gifts_V4.md](sistemas/Promo_Gifts_V4.md)

**Papel (desenho-alvo do dono):** dono dos produtos e de como cada um pode ser personalizado (técnicas, locais e preço de gravação). É onde o vendedor monta e gera o orçamento, que depois segue para o Promo Champions.

**O que ele NÃO faz (fronteiras):**
- Enviar o orçamento ao cliente e fazer follow-up → Promo Champions V2.1 pelo Zapp Web V2 (dossiê §2; plano GI-18/19).
- Pedido, etapas, comissão, metas → Promo Champions V2.1 (§2, §3.9).
- Cadastro de empresas e contatos → Singu V2 (o Gifts só lê) (§2, §6.4).
- Layout oficial e fechamento de OS → Promo Design V2 (o mockup do Gifts é rascunho) (§2).
- Compra, gravação, logística, financeiro e NF → Supply, Fast, Estoki, Loggi/Lalamove, Finance (§2).

**Quem usa:** vendedor (carrinho e orçamento), supervisor (aprova desconto acima da alçada), time de Produtos (cadastro e gravação), admin e dev (§1, §5). Só os papéis supervisor, manager ou admin aprovam desconto; o papel 'coordenador' não pode (`can_approve_discount`; validação V1-D-06). Para o Coordenador de Vendas aprovar, ele precisa receber o papel supervisor no Gifts.

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://www.promogifts.com.br` aparece no sitemap; NÃO VERIFICADO se é o app interno ou o site (§1) |
| Repositório | `adm01-debug/Promo_Gifts_V4` (público); último commit `801aba11a` em 06/12/2026 (§1) |
| Supabase | `doufsxqlfjyuvxuezpln`; lê clientes do banco do Singu `pgxfvjmuubtbowutlide` (§1) |
| Departamento dono | Comercial (orçamento) e Produtos/Compras (catálogo e gravação); dono formal NÃO VERIFICADO (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Catálogo | Vitrine, filtros, ficha do produto, novidades, favoritos, comparar, busca por foto (§3.1) | [CONSTRUÍDO] |
| Entrada de fornecedores | XBZ, Só Marcas [CONSTRUÍDO]; Spot/Stricker com estoque parado; Asia Import parcial; via n8n + SQL + cron (§3.2) | [CONSTRUÍDO] / [PARCIAL] |
| Cadastros (admin) | Produtos, fornecedores, caixas, categorias, personalização, embalagens, validade de preço (§3.3) | [CONSTRUÍDO] |
| Gravação: técnicas e preço | 17 técnicas (1 desligada) na tabela usada no cálculo (a outra tabela, `personalization_techniques`, tem cerca de 10), ~90 tabelas de preço, faixas, cálculo (produto + gravação) × markup (§3.4; números do retrato automático de 06/12, branch `contexto`, não de consulta direta — validação V1-D-12) | [CONSTRUÍDO]; regras R8–R10 [A CONSTRUIR] |
| Ficha técnica Produto × Técnica (FTPT) | Parte de produção de cada produto × técnica (tinta, demãos, tela, cura, laser, gabarito, tempo, perda esperada), com versões; editada só pelo papel "Líder técnico" do Fast. Regra do dono, 06/12/2026 (anexo FICHA-TECNICA-DESIGN-FAST §2, §7). Base que já existe: `product_group_location_techniques` e `product_component_location_techniques` (produto × local × técnica, nº máximo de cores) [CONSTRUÍDO] | [A CONSTRUIR] — nenhum campo de produção no Gifts |
| Carrinho do vendedor | Vários carrinhos, converte em orçamento (§3.5) | [CONSTRUÍDO] |
| Orçamento e proposta | Monta itens, gravação por item, frete CIF/FOB, desconto, markup de negociação, PDF, versões, kanban (§3.6) | [CONSTRUÍDO] (exercitado: ~4 orçamentos com 10 itens, 5 pedidos) |
| Aprovação do cliente por link | Tabela `quote_approval_tokens` (guarda quando o cliente abriu o link) e funções `get_quote_token_public` e `submit_quote_response` (aprovar/recusar) | [PARCIAL] — falta a página pública; o acesso anônimo às funções foi revogado em 02/12 (`supabase/migrations/20261202160200_revoke_anon_execute_submit_quote_response.sql:1-28`; validação V1-D-03) |
| Aprovação de desconto | Alçada por vendedor (padrão 5%/10%); acima dela, aprovam só os papéis supervisor, manager ou admin — o papel 'coordenador' não pode (`can_approve_discount`) (§3.6, §4.2; validação V1-D-06) | [CONSTRUÍDO, SEM TESTE] (nenhum pedido de aprovação ainda: `discount_approval_requests` vazio no retrato de 06/12) |
| Lembrete de follow-up | Avisa o vendedor de orçamento parado há 2+ dias (§3.6) | [CONSTRUÍDO] (sobrepõe o Champions) |
| Simuladores | Preço [CONSTRUÍDO]; frete calcula caixas mas não cota transportadora [PARCIAL] (§3.7) | [CONSTRUÍDO] / [PARCIAL] |
| Mockup e Magic Up | Mockup rascunho (1 linha gerada) e imagens publicitárias com IA (§3.7) | [CONSTRUÍDO] técnico |
| Revista digital | Catálogos digitais com link público (~2,3 mil) (§3.7) | [CONSTRUÍDO] |
| Clientes | Leitura do Singu, com escopo por vendedor (§3.8) | [CONSTRUÍDO] |
| BI e IA | Painéis, inteligência comercial, assistentes de IA; 7 funções chamam a IA direto, 17 contando o módulo comum (§3.8; validação V4-08) | [CONSTRUÍDO] |
| Pedido, comissão, metas (restos) | Telas descontinuadas; `orders` com 5 linhas sem tela (§3.9) | [PARCIAL] |
| Administração e segurança | Usuários, papéis, conexões, auditoria, reprocessar retornos do Champions (§3.10) | [CONSTRUÍDO] |
| Acesso por agentes de IA (MCP) | `mcp-server` expõe orçamentos e pedidos (§3.11) | [CONSTRUÍDO] técnico |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Promo Champions V2.1 | `quote.sent` (só cabeçalho e total) | botão → edge `quote-sync-promo-champions` | [DEFEITO] — aponta para o banco antigo `rapjswienfhkobhlamxb` (o Champions atual é `usyxfpqlsspldubptrdl`) e manda só o cabeçalho | §6.1; `Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16` |
| Sai | Promo Champions V2.1 | `quote.<status>` a cada mudança | trigger do banco + `net.http_post` para URL no Vault | NÃO VERIFICADO (URL no Vault) | §6.1 |
| Entra | Promo Champions V2.1 | approved, rejected, order_created, sent_to_client, expired | edge `receive-crm-callback` | [PARCIAL] — a porta recebe, mas recusa `approved` quando o orçamento já está `sent` (só aceita a partir de `draft`) | §6.2; `docs/contexto/supabase/functions/public/fn_apply_crm_callback__871c8be4c18af68b.sql:25-31` (branch `contexto`) |
| Entra | Singu V2 | Empresas, contatos, telefones, e-mails, fornecedores, transportadoras | leitura direta do banco (`crm-db-bridge`) | [CONSTRUÍDO] leitura. **Risco:** a mesma ponte guarda a chave de administrador do Singu (`EXTERNAL_CRM_SERVICE_ROLE_KEY`) e permite gravar, alterar e apagar em 9 tabelas do Singu (admin, supervisor e gerente, com MFA); nenhuma tela do Gifts usa essa escrita hoje | §6.4; `supabase/functions/crm-db-bridge/index.ts:40,109,936`; `crm-db-bridge/query-policy.ts:1-11`; validação V1-D-07, V4-02 |
| Entra | XBZ, Spot/Stricker, Só Marcas, Asia Import | Catálogo, estoque, imagens | n8n + funções SQL + cron | [CONSTRUÍDO] / Spot [PARCIAL] | §3.2, §6.5 |
| Sai | Promo Brindes V1 | Catálogo (sem preço) | leitura direta das views públicas | [CONSTRUÍDO] | §7.2; Promo_Brindes_V1 dossiê §6 |
| Sai | Bitrix24 | Negócio + link do PDF | n8n (`sync-quote-bitrix`) | [CONSTRUÍDO] (legado) | §6.3 |
| Sai | Supply, Design, Fast | Cadastro de produto e gravação (`produto.*`, `gravacao.*`) | API assinada | [A CONSTRUIR] (plano-D34) | §7.6 |
| Sai | Promo Design V2, Fast Gravações V2 | `ftpt.validada` / `ftpt.versionada` (ficha técnica do produto × técnica) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Entra | Fast Gravações V2 | `ftpt.ajuste_proposto` (o lote mostrou que a ficha precisa mudar; o líder técnico aprova e nasce nova versão) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Sai | Cliente | Texto da proposta | link `wa.me` aberto à mão + PDF baixado | [CONSTRUÍDO] (manual) | §6.6 |

**Situação real hoje:**
- Usado sobretudo como catálogo e motor de gravação: ~8,5 mil produtos, 26,7 mil variantes, 28,4 mil preços de personalização (§2; `ctx:stats.md`).
- Orçamento exercitado em pequena escala: ~4 orçamentos com 10 itens e 5 pedidos; a gravação por item (`quote_item_personalizations`) ainda não tem linhas (§2, §3.6; retrato de 06/12, branch `contexto`).
- Banco: 441 tabelas, 149 crons, 5,5 GB. Código: 3.147 migrations, 112 edge functions, 89 workflows de CI (§1).
- Spot/Stricker sem atualização desde 22/06/2026 (§3.2, regra R4c).
- Deploy na Vercel no merge; último commit 06/12/2026 (§1).

**Divergências entre o desenho-alvo e o código:**
- O envio ao Champions vai para o banco antigo e leva só o cabeçalho: sem itens, gravação, cores nem arquivos (§6.1, §8.0–1).
- A volta do Champions é recusada pelo código: `approved` só é aceito a partir de `draft`, mas o envio já grava `sent` (§6.2; `fn_apply_crm_callback`, linhas 25-31, no retrato do código de produção).
- Dois canais de envio paralelos (botão e trigger), com segredos diferentes e risco de duplicidade (§8.3).
- Ainda escreve no Bitrix24 via n8n (§6.3).
- Guarda a chave de administrador do Singu e tem ponte que pode gravar e apagar no cadastro mestre do Singu, contra a regra do dono (só o dono grava) (validação V1-D-07, V4-02).
- Mantém lembrete de follow-up próprio e restos de pedido/metas/comissão, que são do Champions (§3.6, §3.9, §8.5).
- Supply, Design e Fast ainda não consomem o cadastro de produto e gravação do Gifts (§7.6). O Singu mantém espelho de produtos (`products`, 7.974) e o Champions tem catálogo próprio (Singu dossiê §6; Champions dossiê §2).
- Código de produto Promo próprio (R1) não existe: `sku_promo` guarda o código do fornecedor (§3.4).

**Top lacunas para cumprir o papel:**
1. Apontar o envio para o banco atual do Champions, unificar os dois canais e mandar o orçamento completo (itens, gravação, NCM, arquivos) (§8.0, §8.1, §8.3).
2. Corrigir a regra de retorno para aceitar `sent → approved → converted` (§8.2).
3. Publicar o cadastro de produto e gravação para Supply, Design e Fast (plano-D34; GI-04, GI-27) (§7.6, §8.13).
4. Implantar as regras aprovadas em 04/12: código Promo, mesmo produto em vários fornecedores, travas, modelo de gravação por categoria, preço de gravação (§8.9–11).
5. Trazer a entrada de fornecedores para dentro do app e resolver a Spot parada (GI-23) (§8.12).
6. Criar o pedido de layout ao Promo Design (GI-11..14) (§8.14).
7. Desligar as pontes com o Bitrix24 (§8.6).
8. Deixar a `crm-db-bridge` só de leitura e trocar a chave de administrador do Singu por credencial só de leitura (validação V4-02).
9. Criar a página pública de aprovação do orçamento sobre a base que já existe (`quote_approval_tokens`) (validação V1-D-03).
10. Criar a ficha técnica Produto × Técnica (FTPT) sobre as tabelas de produto × local × técnica, com versões e edição só pelos líderes técnicos do Fast (regra do dono, 06/12/2026; anexo FICHA-TECNICA-DESIGN-FAST §2, §8).

---

### Singu V2

**Dossiê completo:** [sistemas/Singu_V2.md](sistemas/Singu_V2.md)

**Papel (desenho-alvo do dono):** dono de clientes, fornecedores e transportadoras: empresas, contatos, telefones e WhatsApp. Os outros sistemas leem dele. Também guarda a carteira de cada vendedor e o rodízio dos clientes inativos (dossiê §2). A DD-03 (06/12) confirma o Singu como dono das transportadoras; o Loggi guarda só os dados de API delas.

**O que ele NÃO faz (fronteiras):**
- Produtos, gravações e orçamento: é o Promo Gifts V4 (dossiê §2; `ARCHITECTURE.md` "Módulos Proibidos: Produtos, Propostas").
- Pedido, cadência de venda, metas e comissão: é o Promo Champions V2.1. Mesmo assim, o Singu ainda tem as telas `/pipeline`, `/metas` e `/comissoes` (dossiê §2, §3.4).
- Crédito, boleto e nota fiscal: Promo Finance V2. Homologação de fornecedor: Promo Supply V2. Colaboradores: Departamento Pessoal V3 (dossiê §2).
- Conversa com o cliente por WhatsApp e e-mail: Zapp Web V2. Telefone: Hello V3 (decisão plano-D8, dossiê §2).
- Não participa de OS, compra, produção, gravação, expedição nem nota fiscal (dossiê §7).

**Quem usa:** o Comercial: gestor ou coordenador, vendedores (closer e SDR) e o time de inteligência comercial. A TI administra. Em 06/12/2026: 18 logins (23 perfis), 12 vendedores com carteira e 2 administradores (validação V1-A-10).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://singu-v2.vercel.app` (a URL antiga do Lovable era `dialogue-diamond.lovable.app`) |
| Repositório | `adm01-debug/Singu_V2` (público) |
| Supabase | `pgxfvjmuubtbowutlide` (no MCP aparece como "GESTÃO DE CLIENTES") |
| Departamento dono | o servidor diz "(a preencher)"; na prática é o Comercial (dossiê §1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Empresas (`/empresas`, detalhe, analytics) | Lista, filtra, cria e edita empresas; mostra a ficha com abas | [CONSTRUÍDO] lista e edição; [PARCIAL] logo sem bucket, importação/exportação CSV com colunas erradas e abas que dão erro (§3.1) |
| Cadastro (`/cadastro`) | Cria empresa, pessoa e vínculo entre elas | [PARCIAL] não confere duplicidade e o CNPJ não tem validação real (`EmpresaForm.tsx:17`). Não há trava de CNPJ no banco: 221 CNPJs aparecem em 445 cadastros ativos. A trava SI-07 precisa vir antes de o Lux cadastrar (validação V1-A-06) |
| Clientes 360 e hierarquia de cooperativas (`/clientes`) | Visão completa do cliente e da cadeia confederação → central → singular → PAC | [CONSTRUÍDO] só leitura |
| Grupos econômicos, fornecedores e transportadoras (`/grupos-economicos`, `/parceiros`) | Lista grupos, fornecedores e transportadoras. O cadastro de empresa já marca fornecedor e transportadora (aba Classificação: 754 fornecedores e 114 transportadoras) | [PARCIAL] — falta a ficha própria (homologação, nota, prazos, cobertura, dados bancários, condição de pagamento, endereço de coleta); `/parceiros` só abre para admin; as tabelas de homologação e nota existem vazias, sem tela; categoria e tipo de fornecedor ainda vazios (§3.1; `CompanyFormClassificationTab.tsx:20-32`; validação V1-A-04, V4-05) |
| Deduplicação e qualidade cadastral | Acha duplicatas e mescla; mede lacunas de preenchimento | [PARCIAL] só varre 2.000 registros do próprio usuário (§3.1) |
| Enriquecimento e mapa | Busca dados de sites, LinkedIn, e-mail e telefone; mostra as empresas no mapa | [PARCIAL] enriquecimento; [CONSTRUÍDO] mapa (§3.1) |
| Contatos (`/contatos`, ficha 360, network) | Cadastro de pessoas, papel de cada uma no cliente, linha do tempo | [CONSTRUÍDO] lista; [PARCIAL] ficha 360 e abas do contato dão erro (§3.2) |
| Carteira (`/carteira`) | Painel do vendedor e do gestor: quem ativou, quem inativou, quem está em risco | [PARCIAL] a tela lê a carteira; falta a entrada das compras, que deve vir do Champions por `registrar_pedido_erp` (§3.3) |
| Rodízio (`/rodizio`) | Passa os clientes inativos há 180 dias para outro vendedor, toda semana | [PARCIAL] — o motor está ligado em modo real e roda toda segunda às 03:00 (exercitado: 10 execuções, sempre com 0 elegíveis, porque nenhum cliente tem data de rotação). Falta a entrada das compras. **Motor armado:** antes de preencher as datas, as compras do Champions precisam chegar, senão ele tira clientes ativos dos vendedores (§3.3; validação V1-A-05) |
| Lead scoring | Dá nota aos leads | [PARCIAL] 100% das empresas estão como "novo" (§3.3) |
| CRM de vendas (pipeline, metas, comissões, forecast, deal rooms, playbooks, ABM, `/erp`) | Funções de venda herdadas do Lovable, e ainda ganhando telas novas: comissões do vendedor em 02/12 (PR #453) e funil de vendas em 26/11 (PR #378) | [PARCIAL] 3 negócios no banco; sobrepõe o Champions (§3.4; validação V1-A-07) |
| Interações e WhatsApp importado (`/interacoes`, `/whatsapp/importar`) | Histórico de conversas e importação em lote | [CONSTRUÍDO] interações (10.461); [PARCIAL] importação sem link no menu (§3.2, §3.4) |
| Inteligência e IA (dashboard, insights, DISC, assistente) | Perfis comportamentais e análises por IA (DeepSeek) | [PARCIAL] há números fixos e dados fictícios (§3.5) |
| Marketing (campanhas, nurturing, SMS, NPS, landing pages) | Automação de marketing | [PARCIAL] nenhuma das 59 regras de automação executa; SMS falha (§3.6) |
| Administração e segurança | Papéis, MFA para admin, auditoria, bloqueio por IP/país | [CONSTRUÍDO]. As brechas SEG-010 (usuário sem papel passava pelas guardas) e `/eventos` sem login foram corrigidas no código em 30/11 e 01/12 (PRs #393 e #397); publicação NÃO VERIFICADA (§3.7; validação V1-A-02) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Bitrix24 | Carga inicial de cerca de 49 mil empresas e 4,4 mil contatos | Export de 10/02 + edge externa `bitrix-extract-companies` | [CONSTRUÍDO] carga já feita | §6.1 |
| Entra | Bitrix24 | Fim de ligação vira contato e interação | edge `bitrix24-webhook` | [PARCIAL] sem chamador configurado | §6.1 |
| Entra | Zapp Web V2 | Interação de cada conversa encerrada | outbox do Zapp → RPC `sync_interaction_from_zapp` | [PARCIAL] — 474 conversas antigas (26/09 a 05/10) nunca enviadas porque faltam 2 segredos no Zapp; item novo só nasce quando o atendente encerra a conversa na tela do Zapp | §6.1; `Zapp_Web_V2/.../crm-integration/index.ts:626`; validação V1-B-01 |
| Entra | Promo Champions V2.1 | Pedido emitido, para ativar o cliente e zerar o relógio de inativação | RPC `registrar_pedido_erp` | [PARCIAL] — a porta está pronta no Singu ([CONSTRUÍDO, SEM TESTE]); falta o Champions chamá-la (nenhuma referência no código do Champions) | §6.1; REV-001; `supabase/migrations/20260924153509_rodizio_bloco1_erp_contract.sql:1-77`; validação V1-A-01 |
| Entra | Promo Gifts V4 | Catálogo (7.974 produtos) para sugerir oferta | edge `sync-product-catalog` | [PARCIAL] sem cron e sem chamador | §6.1 |
| Entra | n8n "Lux Intelligence" | Stakeholders (até 50 por empresa) viram contatos | `lux-trigger` → n8n → `lux-webhook` | [PARCIAL] | §6.1 |
| Entra | WhatsApp (Evolution, instância `wpp2`) | Mensagens recebidas | edge `evolution-webhook` | [PARCIAL] provado uma vez com dado sintético; instância "connecting" | §6.1 |
| Entra | Receita Federal (BigQuery) + n8n | Dados de CNPJ de cerca de 20 mil empresas | lote único | [CONSTRUÍDO] lote concluído; última carga em 28/02 | §6.1 |
| Sai | Promo Gifts V4 | Empresas, contatos, endereços e carteira do vendedor | o Gifts lê direto no banco (edge `crm-db-bridge` do Gifts) | [CONSTRUÍDO] | §6.3 |
| Sai | Zapp Web V2 | Ficha 360, empresa por telefone, público do Multiplix | o Zapp lê direto (edge `crm-integration`) | [CONSTRUÍDO] | §6.3 |
| Sai | Promo Finance V2 | Cadastro para consulta | edge `external-data` | [PARCIAL] — o Singu tem uma porta genérica `external-data` (ler, gravar, apagar, chamar função) e um servidor MCP de CRM; o Finance tem função própria de mesmo nome. Qual das duas o Finance usa: NÃO VERIFICADO | §6.3; `Singu_V2/supabase/functions/external-data/index.ts:73-75`; validação V1-A-08 |
| Sai | Fator X V2 | Clientes e contatos para o DataHub | leitura com chave anon | [PARCIAL] deve enxergar pouco (NÃO VERIFICADO) | §6.3 |
| Sai | Bitrix24 | Uma empresa ou um contato por vez | edge `bitrix-outbound`, botão manual | [PARCIAL] | §6.2 |
| Sai | Clientes (e-mail, SMS, WhatsApp, push) | Campanhas e notificações | Resend, Twilio, Evolution, Web Push | [PARCIAL] nenhum disparo registrado; SMS falha (§3.6) | §6.2 |
| Sai | Sentinela V2 | Cópia de empresas e contatos | `sync-fonte-externa` do Sentinela, com a chave de administrador do Singu | [DEFEITO] — a cópia pede colunas que não existem em `companies` (`name, phone, email, address, city, state`) e não pagina (máximo de 1.000 linhas por consulta) | `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41,143-145`; validação V4-03 |
| Entra | Promo Gifts V4 e Brindes Sicoob V2 | Gravação, alteração e exclusão de empresas, contatos, fornecedores e transportadoras | pontes `crm-db-bridge` com a chave de administrador do Singu | [CONSTRUÍDO, SEM TESTE] — risco: escrita fora do dono; nenhuma tela do Gifts usa hoje | `Promo_Gifts_V4/supabase/functions/crm-db-bridge/index.ts:40,109,936`; validação V1-D-07, C-01; V4-02 |

**Situação real hoje:**
- Cadastro carregado: 56.979 empresas ativas, mais 496 excluídas (54.919 clientes, 754 fornecedores, 114 transportadoras e 1.580 sem papel; uma empresa pode ter mais de um papel), 4.755 contatos e 11.451 cooperativas ativas (§1; validação V1-A-09).
- A carteira real está em `customers.vendedor_id` (35.122 clientes com vendedor). Mas a permissão da tela de empresas filtra por `user_id`, vazio em 94% das empresas. Resultado: o vendedor não vê a própria carteira na tela de empresas (§5).
- As compras ainda não chegam ao Singu (o Champions não chama `registrar_pedido_erp`): 2 clientes têm compra registrada e 542 estão marcados como "ativado"; o rodízio, ligado, ainda não acha cliente para girar (§3.3, §8.2; validação V1-A-05).
- `customers` não é cadastro duplicado: é o papel "cliente" da empresa (carteira, vendedor, SDR, datas), ligado a `companies`, e deve ficar, como `suppliers` e `carriers`. Só `clients` está vazia e pode ser arquivada (validação V1-A-12, V4-04).
- Dados de faturamento incompletos: entre os 54.919 clientes, 47% têm Inscrição Estadual e 87% têm CNPJ; os endereços (91.154) têm tipos despadronizados ("faturamento", "Comercial | Faturamento", "entrega") (validação V1-A-11).
- O prazo de 15 dias para o vendedor agir sobre lead de fora (RN-06/RN-20) ainda não está programado; hoje só existe o prazo de 7 dias para o primeiro contato depois do rodízio (validação V1-A-14).
- IA: 33 funções chamam a IA direto (validação V4-08).
- A auditoria de 28/11 achou 840 itens planejados: 50% feitos, 32% parciais, 10% não feitos (§1).
- Banco pesado: 1.143 migrations, 114 edges, 432 tabelas, 3,35 GB. Há 370 migrations fora do registro de produção, o check "Supabase Preview" está vermelho e os testes rodam contra produção (§1, §8.4).
- Último commit da main: 06/12/2026 (§1).

**Divergências entre o desenho-alvo e o código:**
- O Champions, dono do pedido, tem tabela `clients` própria e não lê nem escreve no Singu (§6.3; `Promo_Champions_V2.1/docs/estado/13_INTEGRACOES.md:96`).
- O Promo Lux tem `companies` próprio e não cadastra nada no Singu. O desenho LX-01 (empresa nasce `NAO_ATIVADO` no rodízio) não existe (§8.5; `Promo_Lux_V2/AGENTS.md:108`).
- O Zapp mantém 4.346 contatos próprios e ainda pode editar empresas e contatos do Singu. O "banco único no Singu" decidido em 24/09 não foi executado (§8.5).
- O Singu envia WhatsApp direto pela Evolution (`evolution-api`, `smart-notify`, `evolution-bitrix-connector`), sem passar pelo Zapp (§3.8; Zapp §6.4).
- Ainda tem pontes com o Bitrix24: `bitrix-outbound`, `bitrix24-webhook` e `evolution-bitrix-connector` (§3.8).
- Sobreposição com o Champions: pipeline, metas, comissões, forecast e cadências (§8.5). E o Singu continua ganhando telas de venda novas (comissões em 02/12, PR #453; funil em 26/11, PR #378). Sugestão para o dono: congelar essas telas no Singu e levar o trabalho ao Champions (validação V1-A-07).
- O Gifts e o portal Sicoob podem gravar e apagar direto no cadastro do Singu (pontes `crm-db-bridge` com a chave de administrador), e o Sentinela copia o Singu com a mesma chave (validação V1-D-07, C-01; V4-02, V4-03).
- O banco "mestre" hospeda 43 edges de outros sistemas (23 sem JWT) e o schema `zapp_history` do Zapp (§3.8).
- Não há API de leitura publicada nem fila de eventos (outbox): cada consumidor tem sua própria ponte e sua própria credencial (§2, §6.2; validação V4-14). A porta `external-data` e o servidor MCP de CRM podem virar a API do Singu (SI-01), se a gravação por outros sistemas for fechada (validação V1-A-08).

**Top lacunas para cumprir o papel:**
1. Fazer o Champions registrar o pedido no Singu (`registrar_pedido_erp`, porta já pronta), para a carteira e o rodízio funcionarem (REV-001, §8.2).
2. Fazer o Champions consumir o cliente do Singu em vez da tabela `clients` própria (SI-01, §8.3).
3. Corrigir a visibilidade da carteira: o vendedor deve ver só a dele, por `customers.vendedor_id` (decisão de 06/12, §5).
4. Criar uma trava única por CNPJ e checar duplicidade na criação (SI-07, §8.1): hoje há 221 CNPJs repetidos; a trava vem antes de o Lux cadastrar.
5. Publicar eventos `empresa.criada/atualizada` e `contato.*` e uma API assinada de consulta (SI-01/SI-02, §8.3), partindo da `external-data` e do servidor MCP de CRM.
6. Religar a sincronização de interações vinda do Zapp: faltam 2 segredos no Zapp, e só entra item novo quando o atendente encerra a conversa na tela (§6.1; validação V1-B-01).
7. Receber as empresas ICP do Promo Lux no anel do rodízio (LX-01, §8.5).
8. Criar a ficha própria de fornecedor e de transportadora, aberta a Compras e Logística (DD-03; validação V1-A-04, V4-05).
9. Fechar a escrita direta do Gifts e do portal Sicoob no Singu e trocar as chaves de administrador por credenciais só de leitura (validação V4-02, V1-C-01).

---

### Promo Lux V2

**Dossiê completo:** [sistemas/Promo_Lux_V2.md](sistemas/Promo_Lux_V2.md)

**Papel (desenho-alvo do dono):** busca empresas e contatos com o perfil de cliente ideal (ICP) e cadastra no Singu V2. Pelo plano, a empresa entra no Singu como "não ativada" e cai no rodízio de carteira (dossiê §2, LX-01).

**O que ele NÃO faz (fronteiras):**
- Cadastro mestre de empresa-cliente → Singu V2 (plano-D34) (§2).
- Orçamento → Promo Gifts V4; pedido e cadência de follow-up → Promo Champions V2.1 (§2).
- Conversa por WhatsApp/e-mail com cliente → Zapp Web V2 (§2).
- Crédito → Finance; fornecedor → Supply; transportadora → Singu (DD-03, que substitui o plano-D34); o Loggi só usa os dados de API dela (§2; validação V3-C-04).

**Quem usa:** coordenador comercial e analistas de inteligência comercial (papel `sdr` no app). O vendedor não acessa o Lux (RN-27) (§1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://promo-lux-v2.vercel.app` (merge = deploy) (§1) |
| Repositório | `adm01-debug/Promo_Lux_V2` (público); último commit `8713c4d9a` em 06/12/2026 (§1) |
| Supabase | `pttzwlbidamibjssqiqb` (§1) |
| Departamento dono | Comercial — coordenador comercial + inteligência comercial (RN-27) (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Perfil ideal e nota (IPC Score) | Define setores, locais, porte e pesos; nota 0–100; qualificada = nota ≥ 60 (§3.2, §4.3) | [CONSTRUÍDO] |
| Empresas | Lista, filtros, ficha, favoritos, lixeira, exportar CSV (§3.2) | [CONSTRUÍDO] (exercitado: 5 empresas) |
| Raspagem Google Maps | Cria e acompanha busca por termo + cidade (§3.2) | [PARCIAL] (resultado bruto não é guardado) |
| Enriquecimento (CNPJá, site, Instagram) | Dados da Receita, extração de site com IA, perfis do Instagram (§3.3) | [PARCIAL] — o worker do CNPJá roda, mas ainda não enriqueceu nenhuma empresa (causa NÃO VERIFICADA) |
| Oráculo (decisores) | Busca decisores na Lusha/Apollo, revela e-mail/telefone (LeadContact), envia ao Bitrix (§3.2) | [PARCIAL] (12 contatos; atrás de flag) |
| Stakeholders e sinais de intenção | Decisores por empresa e sinais de compra (§3.2) | [PARCIAL] |
| Pipeline (Deals) | Funil de vendas próprio: Lead → Ganho/Perdido (§3.2, §4.5) | [CONSTRUÍDO] (fora do papel; 6 negócios) |
| Campanhas de e-mail | Sequências, A/B, envio pelo Gmail/Outlook do usuário (§3.2) | [CONSTRUÍDO, SEM TESTE] (nenhuma caixa de e-mail conectada ainda) |
| Workflows e automações | Raspar → enriquecer → pontuar → notificar (§3.2) | [CONSTRUÍDO] (deploy do motor com erro 500) |
| Mapa de empresas | Mapa por nota, com raio (§3.2) | [CONSTRUÍDO] |
| Agente IA | Chat com contexto do banco (Gemini); 5 funções chamam a IA (§3.2; validação V4-08) | [CONSTRUÍDO, SEM TESTE] (nenhuma conversa ainda) |
| API pública, webhooks, HubSpot | Chaves de API, webhooks de saída, envio ao HubSpot (§3.3) | Webhooks [CONSTRUÍDO] (1 webhook, 63 entregas); chaves de API [CONSTRUÍDO, SEM TESTE] (nenhuma chave criada); HubSpot [PARCIAL] (sem cron) |
| Outros | Acesso por agentes de IA (MCP: `mcp`, `mcp-query`), provisionamento de usuários (`scim`), verificação de e-mail (`email-verify`), análise de conversas (`conversation-intel`), detecção de tecnologias do site (`technographics-detect`) | [CONSTRUÍDO, SEM TESTE] — código; uso NÃO VERIFICADO (validação V1-A-16) |
| Operação e segurança | Workspaces, status, monitoramento, violações entre organizações, lixeira (§3.2) | [CONSTRUÍDO] |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Singu V2 | Empresa ICP "não ativada" + busca de stakeholders com cota | API (a criar) | [A CONSTRUIR] (LX-01 não iniciado; nenhum código) | §6.2 |
| Sai | Bitrix24 (SPA 1328, funil 284) | Contato + card "Cadastrado/Duplicado" | edge `oracle-push-bitrix` | [CONSTRUÍDO, SEM TESTE] (nenhum envio registrado) | §6.2 |
| Sai | Sales Machine V1 | Lista de empresas, decisores, eventos | `public-api` + webhook | [DEFEITO] (contrato incompatível nos dois lados) | §6.2; `public-api/index.ts:272-282` |
| Sai | HubSpot | Empresas | `hubspot-sync` | [PARCIAL] (sem cron) | §6.2 |
| Sai | Qualquer sistema | `companies.insert`, `deals.update` etc. | webhooks genéricos | [CONSTRUÍDO] (exercitado: 1 webhook, 63 entregas) | §6.2 |
| Entra | Google Maps, CNPJá, Lusha, Apollo, LeadContact, Instagram | Empresas, dados da Receita, decisores | raspador, APIs e cookies | [PARCIAL] | §6.1 |
| Entra | Sistemas da empresa | — | — | — (não existe nem no plano) | §6.2 |

**Situação real hoje:**
- Banco em implantação: `companies` = 5, `scrape_jobs` = 1, `lusha_contacts` = 12; o Lux ainda não abastece os leads da empresa (§3.4). Fonte dos números: `Promo_Lux_V2/docs/estado`, 04/12/2026; banco não consultado (validação V1-A-18).
- A raspagem foi exercitada (24.919 execuções com sucesso) e ainda não guarda o resultado bruto (`scrape_results` vazio) (§6.1).
- O worker do CNPJá rodou 12.460 vezes e ainda não enriqueceu nenhuma empresa; causa NÃO VERIFICADA (§6.1).
- Nenhuma chave de API criada ainda; 1 webhook cadastrado, com 63 entregas (§3.2).
- A falha de segurança em `admin-list-companies` (mostrava empresas de todas as organizações) foi corrigida no código em 05/12 (PR #450): agora a lista filtra pelas organizações do admin. Publicação NÃO VERIFICADA (`supabase/functions/admin-list-companies/index.ts:66-70,89-97`; validação V1-A-03).
- Porte: 65 edge functions (sem contar `_shared`), 96 tabelas, ~362 arquivos de migration, 30–48 crons (§1; validação V1-A-13).

**Divergências entre o desenho-alvo e o código:**
- Nenhum código envia ao Singu; a única saída de lead é o Bitrix24, que será aposentado (§2, §6.2; validação V1-A-17).
- Tem tabela `companies` própria, paralela ao cadastro do Singu (§3.4; Singu dossiê §2 "Ressalva 3").
- Funil de vendas próprio (Pipeline Deals) sobrepõe o Champions, dono do pedido (§2).
- Campanhas de e-mail próprias sobrepõem o Sales Machine/Champions (cadência) e o Zapp (envio) (§2).
- Botões "Exportar CSV" e PDF conflitam com a regra "nenhuma informação sai do sistema" (§8).
- Homônimo: no Singu, "Lux" (`lux-trigger`/`lux-webhook`) é um fluxo n8n, não este app (§6.2).

**Top lacunas para cumprir o papel:**
1. Construir a ponte Lux → Singu: empresa ICP "não ativada" no rodízio e busca de stakeholders com cota (LX-01, E11-163..171) (§8).
2. Fazer os dados persistirem: guardar resultado da raspagem e fazer o enriquecimento CNPJá funcionar (§8).
3. Trocar a dependência de cookies (Lusha, LeadContact) por integração estável ou abandonar (SI-11) (§8).
4. Desligar `oracle-push-bitrix` depois da ponte com o Singu (§8).
5. Importar no Singu os cartões do Bitrix SPA 1316 (3.415) e SPA 1328 (1.464) (SI-19/SI-20) (§8, §9).
6. Conferir se a correção do vazamento entre organizações em `admin-list-companies` (PR #450, 05/12) já está publicada (§8; validação V1-A-03).
7. Decidir o destino do Pipeline Deals e das campanhas de e-mail próprias (§2, §8).

---

## 2. Comunicação

### Zapp Web V2

**Dossiê completo:** [sistemas/Zapp_Web_V2.md](sistemas/Zapp_Web_V2.md)

**Papel (desenho-alvo do dono):** canal único de toda comunicação da empresa, interna e com o cliente, humana ou automática. Lê telefone e WhatsApp do Singu. Os outros sistemas deveriam mandar mensagens por ele.

**O que ele NÃO faz (fronteiras):**
- Cadastro mestre de empresas e contatos: é o Singu V2. Os `contacts` do Zapp são "contatos de conversa", chaveados por telefone (dossiê §2).
- Catálogo e preços: é o Promo Gifts V4. O Zapp só lê o catálogo para mandar o cartão do produto (§2).
- Orçamento, pedido, etapas e comissão: é o Promo Champions V2.1. O Zapp não tem pedido (§2).
- Servidor do WhatsApp: a Evolution GO roda fora do repositório, numa VPS da Hostinger (§2).
- Não é multiempresa: é single-tenant por decisão do dono (§2).

**Quem usa:** papéis admin, supervisor e agent (atendente). Em 03/11 eram 4 admins, 3 supervisores e 4 atendentes. Os cargos reais (vendedor, SDR, compras) estão NÃO VERIFICADO (§1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://zapp-web-v2.vercel.app`. Atenção: `zappweb.app.br` serve a V3, não a V2 (§1) |
| Repositório | `adm01-debug/Zapp_Web_V2` (público) |
| Supabase | `tnnnlkbymytvtqngbbqh`. Também lê o Singu (`pgxfvjmuubtbowutlide`) e o Gifts (`doufsxqlfjyuvxuezpln`) |
| Departamento dono | NÃO DEFINIDO ("(a preencher)" no servidor) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Chat (caixa de entrada) | Conversas em tempo real: responder, transferir, encerrar com motivo, IA, enviar produto | Receber e enviar [CONSTRUÍDO]; transferir e encerrar [CONSTRUÍDO]: 5 transferências nos últimos 30 dias (a última em 04/12) e 17 encerramentos na vida toda (consulta de 06/12; V1-B-03) |
| Filas, SLA e distribuição | Filas com rodízio, menos ocupado ou por habilidade; prazos de 1ª resposta | [CONSTRUÍDO] o rebalanceamento foi corrigido (PR #3554, na main desde 05/12) e roda sem falha; o fechamento automático de conversas inativas roda por cron (PR #3570). As PRs #3458 e #3476 foram fechadas sem merge (V1-B-02) |
| Teams (chat interno) | Conversa entre colaboradores e departamentos | [CONSTRUÍDO] tela; em implantação: 4 mensagens até 06/12 (V1-B-08) |
| E-mail e Gmail | Caixa de e-mail ligada ao contato e cliente Gmail completo | [CONSTRUÍDO] exercitado: 3.427 e-mails, o último em 08/10 (V1-B-08) |
| Telefonia | Discador SIP e histórico de chamadas | [PARCIAL] a gravação depende do Bitrix (§3.2 A) |
| Tarefas e agendamentos | Tarefas da conversa e mensagens agendadas | [CONSTRUÍDO] (§3.2 A) |
| Contatos e CRM 360 | Contatos por tipo (cliente, fornecedor, transportadora, colaborador, prestador) + ficha 360 lida do Singu | [CONSTRUÍDO]; banco em implantação (§3.2 B; V4-10) |
| Catálogo | Busca produtos no Promo Gifts e envia o cartão ao cliente | [CONSTRUÍDO, SEM TESTE] código (§3.2 B). A tabela local `products` do Zapp não tem escrita no código (só leitura em `src/hooks/chat/useRecommendedProducts.ts:75`): é tabela sem cadastro, não catálogo paralelo (V4-10) |
| Talk X (campanhas) | Disparo em massa com público, modelo, A/B, opt-out e limite de 500 por dia por conexão | [CONSTRUÍDO, SEM TESTE] motor; em implantação: 10 campanhas criadas (9 rascunhos, 1 cancelada), nenhuma disparada ainda (V1-B-08) |
| Multiplix | Disparo em massa para empresas do Singu, filtradas por papel, ramo e UF | [PARCIAL] 11 de 200 etapas feitas; ainda sem disparo (§3.2 C) |
| Chatbot e automações | Robô de 1º atendimento e regras automáticas | [CONSTRUÍDO] chatbot; [PARCIAL] automações (§3.2 C) |
| IA (copiloto) | Resumo, sugestão de resposta, objeções, risco de perda, voz | [PARCIAL] 77% das chamadas falhavam antes da PR #3544 (§3.2 D). 8 funções com IA, todas chamando o provedor direto, sem o Fator X (V4-08) |
| Conexões e Monitor Evolution | Conectar o número por QR, saúde e reconexão automática | [CONSTRUÍDO] 1 conexão ativa (§3.2 E) |
| Omnichannel | Instagram, Telegram, Messenger, Webchat | [PARCIAL] 100% das mensagens são de WhatsApp (§3.2 E) |
| Segurança, LGPD e admin | Bloqueio de IP/país, passkeys, consentimento, auditoria | [CONSTRUÍDO]/[PARCIAL] (§3.2 E) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | WhatsApp (Evolution GO, instância `PRINCIPAL`) | Mensagens recebidas, inclusive respostas dadas pelo celular | webhook `evolution-webhook` | [CONSTRUÍDO] exercitado: 9.187 mensagens recebidas em 7 dias (reconferência de 06/12; a medição de 02/12 deu 10.089) | §6.1; V1-B-09 |
| Sai | WhatsApp (Evolution GO) | Mensagens do atendente | fila `enqueue_outbound_message` → `message-delivery` | [CONSTRUÍDO] | §6.1 |
| Entra | Singu V2 | Ficha 360, empresa por telefone, busca, público do Multiplix | leitura direta de banco (`crm-integration`, `multiplix-audience`) | [CONSTRUÍDO] | §6.2 |
| Sai | Singu V2 | Interação de cada conversa encerrada | outbox `crm_sync_outbox` → RPC `sync_interaction_from_zapp` | [PARCIAL] construído nas duas pontas; 474 conversas antigas (26/09 a 05/10) nunca foram enviadas porque faltam 2 segredos no cofre do Zapp (só o dono cadastra, DD-23). Cadastrar os segredos envia só essas antigas: item novo só nasce quando o atendente encerra a conversa na tela do Zapp | §6.2; commit `1d57bbfdf48`; V1-B-01 |
| Sai | Singu V2 | Edição de campos de empresa e contato | `crm-integration` (`MUTABLE_FIELDS`) | [CONSTRUÍDO, SEM TESTE] código | §6.2 |
| Sai | Fator X V2 | Contatos e mensagens de WhatsApp | leitura direta de banco pelo Fator X | [DEFEITO] — o Fator X lê o banco legado `rhqfnvvjdwvnulxybmrk` ("backupgiftstore") em vez do banco do Zapp `tnnnlkbymytvtqngbbqh` | `Fator_X_V2/supabase/functions/datahub-query/index.ts:1232`; `Fator_X_V2/src/services/datahubService.ts:184`; V3-C-12 |
| Entra | Promo Gifts V4 | Produtos, variações, categorias, fornecedores | leitura direta (`promogifts-catalog`) | [CONSTRUÍDO, SEM TESTE] código | §6.5 |
| Entra/Sai | Gmail | E-mails do atendente | OAuth + sincronização a cada 5 min | [CONSTRUÍDO, SEM TESTE] código | §6.5 |
| Sai | Bitrix24 | Lead a partir da conversa, contatos, chamadas | edge `bitrix-api` | [PARCIAL] falta `BITRIX_WEBHOOK_URL` | §6.5 |
| Entra | Outros sistemas (Lalamove, Supply…) | Pedido de envio de mensagem | gateway `integration-send` | [A CONSTRUIR] plano de 102 etapas em `docs/integracoes/PLANO_GATEWAY_MENSAGENS_SMS_102_ETAPAS.md`, 0 feitas; `public-api` responde 410 (`public-api/index.ts:7`). Hoje o Zapp só aceita envio de pessoa logada nele | §6.3; V1-B-12 |

**Situação real hoje:**
- Em implantação: a equipe ainda responde pelo celular. Medição de 02/12 (repositório): 10.089 mensagens de clientes em 7 dias e só 3 respostas pela tela. Reconferência de 06/12: 9.187 mensagens recebidas em 7 dias, 626 respostas dadas no celular e nenhuma pela tela; último login em 21/11 (V1-B-09, consulta de 06/12) (§1; `docs/PRONTO_PRODUCAO.md:14-24`).
- Transferir funciona: 5 transferências nos últimos 30 dias, a última em 04/12. Encerrar existe: 17 encerramentos na vida toda, o último em 27/09. As 3.098 conversas abertas são porque a equipe responde pelo celular, não por defeito (V1-B-03; `docs/PRONTO_PRODUCAO.md:29-30`).
- O histórico do cliente no Singu ainda não recebe atendimentos do Zapp. O que destrava de verdade: os 2 segredos (só o dono cadastra) + a equipe atendendo e encerrando as conversas no Zapp (§6.2; V1-B-01).
- Tamanho: 94 edges, 228 tabelas, 1.200 migrations, 35 crons. Último commit da main: 06/12/2026 (§1).
- Dois "Zapp" no ar: a V3 (`zapp.atomicabr.com.br` e `zappweb.app.br`) roda em outro banco e com outra Evolution (§10). O repositório Zapp Web V3 é a próxima versão (ficha curta em [Zapp Web V3](#zapp-web-v3)); a relação com o V2 está pendente do dono.

**Divergências entre o desenho-alvo e o código:**
- O Zapp não tem API para os outros sistemas mandarem mensagens: a `public-api` responde 410 e o gateway existe só em plano (§6.3). Hoje ele só aceita envio de uma pessoa logada nele (`message-delivery` com `verify_jwt = true`, `supabase/config.toml:49-50`); falta a "porta de sistemas", com chave própria por sistema e aviso de entregue/lido (V1-B-12).
- Oito sistemas mandam WhatsApp sem o Zapp: Singu, Champions, Fator X, DP V3, Sentinela, Visão, Loggi e o site Promo Brindes. O Lalamove usa a Evolution como reserva. E 4 fluxos n8n de alerta mandam direto pela Evolution `wpp2`: "QR Alert — wpp2", "QA Imagens → WhatsApp Alert v2", "zapp-health-guard → WhatsApp Alert" e "Infra Health Guard → WhatsApp Alert v2" (§6.4; V4-09).
- O Zapp tem cadastro próprio de contatos (nascem do número de WhatsApp de quem escreve), ainda sem ligação com o Singu. O vínculo `crm_contact_links` (contato do Zapp ↔ contato do Singu) está construído, mas vazio até a fila Zapp → Singu rodar; serve de modelo de código para os outros sistemas (§8 item 13; V1-B-04, B-05; V4-10).
- A tela e a tabela de negócios `sales_deals` existem, mas nunca foram usadas: basta esconder a tela, não há dado a migrar (V1-B-07).
- A "carteira" do Zapp (`client_wallet_rules`, atendente ↔ conexão) é só estrutura, vazia: não há carteira paralela em uso. Quando ligar, ler a carteira do Singu em vez de preencher essa tabela (§8 item 13; V1-B-06).
- Ainda tem ponte com o Bitrix24 (`bitrix-api`) (§6.5).
- A comunicação interna existe (Teams), em implantação: 4 mensagens até 06/12 (§3.2 A; V1-B-08).
- Encerrar com "Venda realizada" não gera pedido em lugar nenhum (§4.1).

**Top lacunas para cumprir o papel:**
1. Construir o gateway de mensagens (`integration-send` + webhooks de status) para os outros sistemas enviarem pelo Zapp: 0 de 102 etapas (§6.3, §8 item 1; V1-B-12).
2. Esconder a tela de negócios (`sales_deals`, ainda vazia: banco em implantação) e, quando ligar a carteira, ler a do Singu. Transferência, encerramento e filas já estão construídos (PRs #3554 e #3570 na main) (V1-B-02, B-03, B-06, B-07).
3. Cadastrar os 2 segredos da fila Zapp → Singu (só o dono, DD-23): isso envia as 474 conversas antigas; as novas dependem de a equipe encerrar as conversas no Zapp (§6.2; V1-B-01).
4. Migrar para o Zapp os envios diretos dos 8 sistemas, a reserva do Lalamove e os 4 fluxos n8n de alerta (§6.4; V4-09).
5. Levar a equipe a atender e encerrar as conversas pela tela, e não pelo celular (§8 item 4).
6. Decidir o destino da V3 e apontar `zappweb.app.br` para a V2 (§10).
7. O dono decidir sobre o expurgo LGPD de 730 dias, que contradiz a regra "dados de atendimento não expiram" (§8 item 5).

---

### Hello V3

**Dossiê completo:** [sistemas/Hello_V3.md](sistemas/Hello_V3.md)

**Papel (desenho-alvo do dono):** central telefônica da empresa (softphone no navegador, filas, gravação e IA). Deve ler telefone e WhatsApp do Singu e substituir a telefonia do Bitrix24. Ligação recebida deveria virar lead no Champions e registro no contato do Singu (decisão plano-D8, dossiê §2). Voz é do Hello: DD-18 (Hello = voz, Zapp = texto) e plano-D8, decidido pelo dono em 26/11 (Hello = telefone; Zapp = WhatsApp e e-mail) (V4-13, V5-01).

**O que ele NÃO faz (fronteiras):**
- WhatsApp e e-mail com o cliente: é o Zapp Web V2 (plano-D8). A Inbox do Hello só recebe; não há envio de WhatsApp no código do Hello (§2; V4-09).
- Dono do cliente e da empresa: Singu V2 / Promo Lux V2 (§2).
- Pedido, pós-venda, metas, ranking e comissão: Promo Champions V2.1 (§2).
- Cadastro de funcionários e ramais: planejado vir do Departamento Pessoal V3 (HE-03) (§2).
- Não participa de orçamento, OS, compras, produção, faturamento, frete nem expedição (§2).

**Quem usa:** papéis admin, supervisor, agent (atendente ou vendedor) e viewer. Uso principal: Comercial (vendedores e SDR), atendimento e gestão comercial. Não existe mapa cargo → papel (§1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://hello-v3.vercel.app` (a trilha antiga do Lovable não foi desligada) |
| Repositório | `adm01-debug/Hello_V3` (público) |
| Supabase | `cfmlmcdyjuotqobjapng` (o anterior, `dyibdjwuoibwwpidgsxu`, não deve receber escrita) |
| Departamento dono | Não definido ("(a preencher)" no servidor) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Discador e softphone (`/`, `/calls`) | Ligar e atender pelo navegador, espera, transferência, conferência | [CONSTRUÍDO] SIP de verdade; [PARCIAL] ligação por WhatsApp (Wavoip) e agente de voz são simulados (§3.2) |
| Filas, grupos de toque, ramais e estacionamento | Distribuir chamadas e ver quem está livre | [CONSTRUÍDO] (§3.2) |
| URA e roteamento (`/call-flow-designer`, `/routing-rules`) | Desenhar o fluxo da chamada recebida | [CONSTRUÍDO] na tela; execução no tronco NÃO VERIFICADA (§3.2) |
| Discador de campanha e preditivo | Ligações em lote com lista "não ligue" e horário legal | [CONSTRUÍDO] campanha; [PARCIAL] preditivo (§3.2) |
| Troncos SIP, portabilidade, 0800 | Cadastro da operadora (Nvoip, Directcall, TotalVoice, genérico, Wavoip) | [CONSTRUÍDO] troncos; [PARCIAL] portabilidade só grava o pedido (§3.2) |
| Gravação e transcrição | Grava, transcreve e analisa o sentimento | [CONSTRUÍDO], mas só grava o microfone do atendente, sem o áudio do cliente (`useCallRecording.ts:32-33`) (§3.3) |
| IA da conversa | Resumo, momentos-chave, objeções ao vivo, tradução, busca em transcrições | 22 funções com IA, todas chamando o provedor direto, sem o Fator X (V4-08). [CONSTRUÍDO] a maioria; [PARCIAL] a barra de chamada ativa nunca aparece (`ActiveCallBar.tsx:63`) (§3.3) |
| Supervisão e qualidade | Painéis, notas de qualidade, coaching, escalas, ranking | [CONSTRUÍDO]/[PARCIAL]: há números fixos e botões que criam dados fictícios em produção (§3.4) |
| Contatos | Cadastro próprio, importado do Bitrix | [CONSTRUÍDO] (§3.5). O Hello só **lê** os contatos do Bitrix (`src/components/contacts/useBitrixSync.ts`); não grava contato lá (V3-C-03) |
| CRM paralelo (`/deals`, `/accounts`, `/renewals`, `/cadences`) | Negócios, saúde da conta, renovações | [PARCIAL] sobrepõe o Champions (§3.5) |
| Inbox omnichannel (`/inbox`) | Conversas de voz, WhatsApp, e-mail e chat | [PARCIAL] a resposta não sai do sistema (`useConversations.ts:157`) (§3.5) |
| Configurações, segurança e admin | MFA, passkeys, bloqueio de IP/país, integração Bitrix | [CONSTRUÍDO]/[PARCIAL] (§3.6) |
| Páginas de venda (`/landing`, `/pricing`, `/vs/3cplus`) | Marketing do produto como SaaS | [PARCIAL] (§3.1) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Operadora SIP | Ligações recebidas e feitas | SIP no navegador + credencial pela edge `sip-config` | [CONSTRUÍDO, SEM TESTE] código; operadora ligada hoje NÃO VERIFICADA | §6 |
| Entra | Bitrix24 | Contatos, leads, negócios, usuários e departamentos | edge `bitrix-api` | [CONSTRUÍDO] | §6 |
| Sai | Bitrix24 | Registro de cada ligação atendida no card (cria lead ou contato se o número for novo) | `telephony.externalcall.register/finish` + fila `crm_sync_queue` | [CONSTRUÍDO] (sem anexar o áudio) | §6; `useMultiChannelCall.ts:205-238` |
| Sai | Singu V2 / Promo Champions V2.1 | Fim de ligação no contato; `lead.criado (origem=telefone)` | outbox HMAC | [A CONSTRUIR] 0 referências no código (HE-01/HE-02) | §6, §8 |
| Entra | Departamento Pessoal V3 | Funcionários, ramais e ausências | evento assinado | [A CONSTRUIR] (HE-03) | §6 |
| Entra | Singu V2 | Telefone e WhatsApp do contato | — | [A CONSTRUIR]: o desenho-alvo pede, mas não há código (0 referências a Singu) | §6 |
| Entra | Wavoip (WhatsApp) / e-mail / widget | Mensagens recebidas | webhooks `whatsapp-inbound`, `email-inbound`, `chat-widget-session` | [PARCIAL] sem origem configurada | §6 |
| Sai | Resend | Alertas de segurança por e-mail | API | [CONSTRUÍDO] | §6 |

**Situação real hoje:**
- As 5 linhas telefônicas da empresa continuam no Bitrix24. A portabilidade para um tronco do Hello depende de contratar operadora (decisão plano-D29 pendente). O Hello ainda não é a telefonia de produção (§1).
- Quanto já foi exercitado está NÃO VERIFICADO: o banco não foi consultado (§1).
- A única saída de dados para outro sistema é o registro de ligação no Bitrix24, e ele será desligado na onda 4 (§7).
- Tamanho: 108 rotas, 100 edges, 335 migrations, 168 tabelas. Último commit: 06/12/2026, com a CI aplicando 315/315 migrations e rodando 62/62 testes de RLS (§1).

**Divergências entre o desenho-alvo e o código:**
- Não lê telefone nem WhatsApp do Singu: tem `contacts` e `accounts` próprios, importados do Bitrix (§2, §5).
- Escreve as ligações no Bitrix24, que vai ser aposentado (§6).
- A Inbox recebe WhatsApp e e-mail, papel que é do Zapp (DD-18: Zapp = texto) (§8 item 9).
- Tem CRM paralelo (negócios, contas, renovações, cadências, ranking) que sobrepõe o Champions (§8 item 10).
- Usuários e departamentos vêm do Bitrix, não do DP V3 (§5).

**Top lacunas para cumprir o papel:**
1. Contratar a operadora e portar as 5 linhas do Bitrix (HE-01, plano-D29) (§8 item 1).
2. Mandar o fim de ligação ao Singu e o `lead.criado` ao Champions antes de desligar o Bitrix (HE-02) (§8 item 2).
3. Gravar os dois lados da ligação, não só o atendente (§8 item 6).
4. Receber funcionários e ramais do DP V3 (HE-03) (§8 item 3).
5. Tirar a Inbox e o CRM paralelos, ou ligá-los ao Zapp e ao Champions (§8 itens 9-10).
6. Remover os botões que criam dados fictícios e os números fixos dos painéis (§8 item 11).

---

### Fuxico V2

**Dossiê completo:** [sistemas/Fuxico_V2.md](sistemas/Fuxico_V2.md)

**Papel (desenho-alvo do dono):** integrado ao Gmail, deve levar informação ao Champions, ao Supply e a outros sistemas. Hoje é um rastreador dos e-mails que o vendedor manda pelo Gmail: avisa quando o cliente abre, clica ou encaminha (§1). A decisão DD-03 (06/12) substitui o plano-D8/FU-01, que mandava **aposentar** o Fuxico: o Fuxico fica e liga o Gmail ao Champions e ao Supply. A DD-15 recomenda o Fuxico como dono do rastreio de e-mail (§1, §8; V3-C-04, V5-45).

**O que ele NÃO faz (fronteiras):**
- Não envia e-mail: quem envia é o Gmail do vendedor. O login Google é só leitura (`gmail.readonly`, `gmail-auth/index.ts:25`). Sequências, massa, lote, mala direta e A/B não enviam e-mail nenhum (ver o módulo abaixo) (§3.4; V1-B-10).
- Não captura lead por e-mail hoje (§2). O plano-D8 mandava isso ao Zapp Web V2; a DD-03 (06/12) põe o Gmail no Fuxico (V5-45).
- Não é comunicação interna nem chat entre colaboradores (§1).
- Não guarda cliente (Singu) nem pedido (Champions) e não participa do fluxo pedido → entrega (§2, §7).

**Quem usa:** papéis admin e user (vendedor). Na prática é o Comercial. Quantos vendedores usam está NÃO VERIFICADO (§1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://fuxico-v2.vercel.app` + extensão Chrome "FUXICO — Email Tracker" |
| Repositório | `adm01-debug/Fuxico_V2` (visibilidade NÃO VERIFICADA) |
| Supabase | `xmyvefffgltlrobazrmg` (os refs antigos `blopallcxuotfutblkoe` e `npjfwzzapbtcguoupozd` estão mortos) |
| Departamento dono | Não definido ("(a preencher)") |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Rastreio (extensão + e-mails, links, documentos) | Pixel de abertura, links e documentos rastreados, alertas | [CONSTRUÍDO] (§3.3) |
| Analytics | Abertura e clique por período, hora, país e aparelho | [CONSTRUÍDO, SEM TESTE]; o benchmark está NÃO VERIFICADO (§3.3) |
| IA (otimizador, insights, follow-up) | Sugere assunto, horário e texto de follow-up | [PARCIAL] depende do gateway de IA do Lovable (§3.3) |
| Engajamento (lead scoring, follow-up, enquetes, descadastro) | Nota do contato, lembretes, enquete no e-mail, lista LGPD | [CONSTRUÍDO] (§3.3) |
| Sequências, campanhas em massa, lote, mala direta, A/B | Cadência e disparos | [DEFEITO] — não enviam e-mail nenhum: as sequências gravam "enviado" (`process-sequences/index.ts:217-223`) e o A/B soma envios nas métricas (`ab-test-dispatch/index.ts:115-118`); massa, lote e mala direta ficam "na fila" para sempre (`send-mass-email/index.ts:58`). Esconder as telas até existir envio (§3.4; V1-B-10) |
| Assinatura de documento (`/sign/:token`) | O cliente assina o documento enviado | [CONSTRUÍDO] (§3.1) |
| Integrações (Bitrix24, Slack, webhooks, Zapier, WhatsApp) | Avisos e sincronização | [CONSTRUÍDO] Bitrix, Slack e webhooks; [PARCIAL] WhatsApp é só um formulário (§3.3) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Gmail do vendedor (extensão) | Criação do rastreio, atividades, devoluções | 10 chamadas HTTP | [CONSTRUÍDO] | §6 |
| Entra | Cliente | Abertura, clique, voto, assinatura | pixel, link, páginas públicas | [CONSTRUÍDO] | §6 |
| Entra | Google | Login e leitura (escopo `gmail.readonly`) | OAuth | [PARCIAL] | `gmail-auth/index.ts:25` |
| Sai | Bitrix24 | Contato, negócio e atividade "e-mail aberto" | `bitrix24-sync` | [CONSTRUÍDO, SEM TESTE] pela aba; automático NÃO VERIFICADO | §6 |
| Sai | Slack / Teams / webhooks / Zapier | Alertas de abertura e clique | HTTP | [CONSTRUÍDO, SEM TESTE] (Teams NÃO VERIFICADO) | §6 |
| Sai | Resend | Relatórios agendados | API | [CONSTRUÍDO] | §6 |
| Sai | Promo Champions V2.1 / Promo Supply V2 / Singu V2 | Abertura e clique de e-mail | — | [A CONSTRUIR] (DD-03); hoje 0 referências no código: a única saída é Bitrix24 e Slack | §6; V1-B-11 |

**Situação real hoje:**
- O rastreio está construído (pixel, link, documento, extensão); quanto já foi exercitado está NÃO VERIFICADO (§1).
- Tamanho: 52 edges, todas com `verify_jwt = false`; 139 tabelas; 230 migrations. Último commit: 05/12/2026 (§1, §3.5).
- A única saída para outro sistema é o Bitrix24 (e alertas no Slack): nada chega ao Champions, ao Supply nem ao Singu (V1-B-11). Quando o Bitrix sair, o Fuxico fica isolado (§7).

**Divergências entre o desenho-alvo e o código:**
- O desenho de 06/12 pede que o Fuxico leve informação ao Champions e ao Supply, mas não existe nenhuma ligação com eles (§6).
- O plano-D8/FU-01 mandava aposentar o sistema (substituído pela DD-03 de 06/12) e dizia que o rastreio "está no Sales Machine". O código mostra que o rastreio completo está no Fuxico (§8 itens 1-2).
- Escreve atividades no Bitrix24 (§6).
- Sequências e A/B contam como "enviados" e-mails que nunca saíram; massa, lote e mala direta ficam "na fila". Os relatórios dessas telas não valem (§3.4; V1-B-10).

**Top lacunas para cumprir o papel:**
1. Seguir a DD-03: o Fuxico fica e liga o Gmail ao Champions e ao Supply (substitui o plano-D8/FU-01) (§8 item 2; V3-C-04).
2. Criar a saída de eventos (e-mail aberto ou clicado) para o Champions, no lugar do `bitrix24-sync` (§7, §8 item 3).
3. Esconder sequências, massa, lote, mala direta e A/B até existir envio de verdade (§8 item 4; V1-B-10).
4. Trocar a IA do Lovable por um provedor próprio (§8 item 7).
5. Ligar o contato rastreado ao contato do Singu (§6: 0 referências hoje).

---

## 3. Operação do Pedido

### Promo Design V2

**Dossiê completo:** [sistemas/Promo_Design_V2.md](sistemas/Promo_Design_V2.md)

**Papel (desenho-alvo do dono):** criação de mockup/arte junto do orçamento e fechamento da O.S. (Ordem de Serviço) de produção com a especificação da gravação. O mockup aprovado volta ao orçamento (Gifts/Champions); a O.S. fechada segue para quem grava. Material liso: compra e O.S. em paralelo. Fabricado personalizado: a O.S. fecha antes da compra. Fabricado liso: a ficha técnica do produto (medidas, material) fecha antes da compra; a O.S. de gravação pode fechar junto (dossiê §2; V2-OP-09).

**O que ele NÃO faz (fronteiras):**
- Mockup automático da proposta comercial → Promo Gifts V4 (`generate-mockup`, `mockup-assistant`) (dossiê §2).
- Gravar → Fast Gravações V2; comprar → Promo Supply V2; faturar → Promo Finance V2 (dossiê §2).
- Falar com cliente por WhatsApp/e-mail → Zapp Web V2; não há Evolution/Resend/SMTP no código (dossiê §2, §6.3).
- Cadastro de clientes → Singu V2 (hoje há `/clients` próprio, ver divergências) (dossiê §2, §8 item 8).

**Quem usa:** Coordenador(a) de Artes, Designers (criação), Arte-finalista (fechamento de O.S.); vendedores só recebem o link público ou veem pelo Champions (dossiê §1). Papéis no sistema: owner, admin, designer, approver, viewer (dossiê §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://promo-design-v2.vercel.app` (dossiê §1) |
| Repositório | `adm01-debug/Promo_Design_V2` (privado segundo AGENTS; o acervo o lista como público) (dossiê §1) |
| Supabase | `fygxlswpkjtjpcefjfty`; lê o catálogo do Gifts `doufsxqlfjyuvxuezpln` só para leitura (dossiê §1) |
| Departamento dono | Artes (Criação/Design e Fechamento de O.S.) (dossiê §1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Painel | Métricas do dia, widgets, custo/uso de IA | [CONSTRUÍDO] (dossiê §3.1) |
| Mockup Studio | Novo mockup em 3 passos com produto do Gifts, rascunhos, templates, comparador, editor multi-vista, exportar PDF/PNG | [CONSTRUÍDO] (dossiê §3.1) |
| Aprovação do cliente | Link público `/mockup/approve/:token` para o cliente aprovar/rejeitar | [CONSTRUÍDO], mas a decisão fica só no Design (dossiê §4.2) |
| Ordens de Serviço | Formulário, lista com próximo status, painel por status/técnica, PDF no navegador | [CONSTRUÍDO] (dossiê §3.1) |
| Quantidades da O.S. | Regra do dono, 06/12/2026: peça lisa (personalizada na Promo) — a O.S. traz a quantidade vendida e a liberada pela triagem do Estoki; peça fabricada — a O.S. já sai com +2% para o fabricante | [PARCIAL] — a O.S. tem `quantity` e os campos `qtd_compra` e `qtd_liberada`, digitados à mão em texto livre (`migrations/20260317181517_…sql:25,31-32`; `use-service-orders.ts:294`; PDF em `ServiceOrderPdf.ts:265`). Falta: a quantidade liberada vir da triagem do Estoki, separar peça lisa de fabricada e aplicar os +2% na O.S. de fabricado. O envio ao Fast leva só `quantity` (`adapters/fast_gravacoes.ts:44`) |
| O.S. herda a ficha técnica (FTPT) | Ao abrir a O.S., trazer a ficha técnica Produto × Técnica do Gifts e, na recompra, a receita aprovada da última vez; a Arte-Final só completa o que é da O.S. Hoje a técnica é texto livre (`technique`) e a peculiaridade vai em `gravacao_detalhe`, sem ligação com o cadastro de técnicas do Gifts [PARCIAL] (regra do dono, 06/12/2026; anexo FICHA-TECNICA-DESIGN-FAST §2, §5, §7) | [A CONSTRUIR] |
| Integrações | Fila `integration_queue` com "Reprocessar" e mapa de técnicas editável | [CONSTRUÍDO] (dossiê §3.1) |
| DAM (biblioteca de arquivos) | Logos, artes, fotos, versões, coleções, lixeira, busca por texto (OCR) | [CONSTRUÍDO]; OCR [PARCIAL] (dossiê §3.1) |
| Clientes e guia de marca | Cadastro local de clientes, cores/fontes por cliente, versões, link público | [CONSTRUÍDO]; IA [PARCIAL] (dossiê §3.1) |
| Catálogo local | Produtos locais, usados se o catálogo do Gifts falhar | [CONSTRUÍDO] (sobreposição) (dossiê §3.1, §3.3) |
| Magic Up e Video Studio | Geração de imagens e vídeos promocionais por IA | [PARCIAL] — sem `OPENROUTER_API_KEY` (dossiê §3.1) |
| Organização e Auditoria | Membros, papéis, MFA por papel, cota de IA, log de auditoria | [CONSTRUÍDO] (dossiê §3.1, §5) |
| Fila da coordenação, aprovação da coordenação, SLA | Distribuir layouts e aprovar antes do vendedor | [A CONSTRUIR] DE-09..13 (dossiê §8) |
| O.S. ligada ao pedido/item do Champions | Nº do pedido, item e orçamento na O.S. | [A CONSTRUIR] DE-01/02 (dossiê §8) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Produtos, variações, áreas e técnicas de gravação | leitura direta de banco (chave anônima) | [CONSTRUÍDO] | dossiê §6.1; `use-products.ts:122` |
| Entra | Cliente final | Aprovado/rejeitado no mockup | edge function (rotina no servidor) `mockup-approval` | [CONSTRUÍDO] (link enviado à mão) | dossiê §6.1 |
| Entra | Promo Champions V2.1 | Item do pedido aprovado para abrir a O.S. | — | [A CONSTRUIR] DE-02 | dossiê §6.1 |
| Entra | Gifts V4 / Champions | Pedido de layout (briefing) e correção | — | [A CONSTRUIR] DE-08/DE-12 | dossiê §6.1 |
| Entra | Promo Supply V2 | Aprovação da O.S. por Compras | — | [A CONSTRUIR] DE-17 | dossiê §6.1 |
| Sai | Fast Gravações V2 | Job de gravação ao fechar a O.S. (`os.closed`), sem arte e sem nº do pedido | fila `integration_queue` + `integration-dispatcher` → `erp-api POST /jobs` | [PARCIAL] — envio construído e exercitado (prova de 24/11); falta mandar a arte (já ligada à O.S. pela coluna `art_asset_id`), as cores e o nº do pedido; a prioridade vai sempre "high" (`adapters/fast_gravacoes.ts:61`) | dossiê §6.2; `adapters/fast_gravacoes.ts:55-75`; `migrations/20260421123743_…sql:1`; V2-OP-12 |
| Entra | Promo Gifts V4 | `ftpt.validada` / `ftpt.versionada` (ficha técnica do produto × técnica) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Entra | Fast Gravações V2 | `os.aceita` / `os.devolvida` (aceite técnico do líder da técnica, ou devolução com motivo) e `receita.aprovada` | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Sai | Fast Gravações V2 | O.S. entregue (`os.completed`) | idem | [CONSTRUÍDO] | dossiê §6.2 |
| Sai | Promo Champions V2.1 | Design criado/alterado (`design.created/updated`) | webhook HMAC → `receive-design-sync` | [CONSTRUÍDO] (1 entrega, sem vínculo com orçamento) | dossiê §6.2 |
| Sai | Promo Supply V2 | O.S. fechada para compra | `integration-dispatcher` → `receive-os-sync` | [PARCIAL] — receptor (no Supply) e adaptador existem; o gatilho foi desligado de propósito em 03/12 (decisão técnica PND-10 do repositório: "O.S. só para o Fast") e os eventos pendentes viraram `skipped` | dossiê §6.2; `migrations/20261203160000_os_integracao_so_fast_gravacoes.sql:14-50`; `docs/pendencias/PND-10-webhooks-erp.md:12-22`; V2-OP-02 |
| Sai | "ERP genérico" | Eventos de O.S. | fila legada `os_webhook_queue` | [PARCIAL] — sem URL, responde `disabled` | dossiê §6.2 |

**Situação real hoje:**
- Em implantação. Exercitado: 20 O.S. no banco em 24/11; 1 evento entregue ao Champions e 4 na fila do Fast (auditoria 28/11) (dossiê §7.2).
- O processo real de Artes continua no Bitrix24 (SPAs 1114 e 1118) e no app `fechamento-artes` da VPS (373 linhas) (dossiê §7.1, §9).
- Integração com o Fast provada ponta a ponta em 24/11 (job criado com `technique_id=sublimacao`) (dossiê §6.2).
- A IA (5 funções, todas pelo módulo comum de IA do próprio Design; nenhuma chama o provedor direto — V4-08) espera a `OPENROUTER_API_KEY` em produção (dossiê §8 item 9).
- Último commit da main em 05/12/2026 (#256); 858 arquivos, 12 edge functions, ~192 migrations (dossiê §1).

**Divergências entre o desenho-alvo e o código:**
- Não recebe nada do Champions nem do Gifts: toda O.S. é digitada, cliente é texto livre, sem nº do pedido/item/orçamento (dossiê §8 item 1).
- Cadastro de clientes próprio (`/clients`) em vez do Singu V2; catálogo local em paralelo ao Gifts V4 (dossiê §8 item 8).
- Aprovação do cliente por link copiado e enviado "por fora", não pelo Zapp Web V2; o resultado não volta ao Champions (dossiê §4.2, §8 item 2).
- Conflito Supply × Design: o código manda toda O.S. "Pronta" ao Fast, inclusive gravação terceirizada e produto fabricado, porque o repositório registrou em 03/12 a decisão técnica PND-10 ("O.S. só para o Fast; a compra nasce no Champions"). Ela choca com a DD-11 (recomendação: ambos, conforme o destino). Se o dono aprovar a DD-11, religar o envio ao Supply só para gravação externa e fabricado e incluir na O.S. o campo "destino da produção" (dossiê §8 item 4; V2-OP-03).
- A arte também pode ficar gravada dentro do banco (`service_orders.art_file_data_url`), não só como arquivo (V4-11).
- Bitrix24 ainda é o caminho real (robôs + n8n da VPS "Artes - Fechamento Concluído → Bitrix24") (dossiê §6.2, §9).
- IA própria via OpenRouter, sem passar pelo Fator X V2 (dossiê §6.3, §8 item 9).

**Top lacunas para cumprir o papel:**
1. Receber o item do pedido do Champions e gravar nº do pedido/item/orçamento na O.S. (DE-01/02) (dossiê §8).
2. Receber pedido de layout do Gifts/Champions e devolver o mockup aprovado e o status (DE-08, DE-03) (dossiê §7.3).
3. Criar fila e aprovação da coordenação de Artes, com SLA (DE-09..13) (dossiê §8 item 3).
4. O dono decidir a DD-11 (destino da O.S.: Fast × Supply), que hoje choca com a PND-10, e a aprovação de Compras antes de finalizar (DE-17/19) (dossiê §8 item 4; V2-OP-03).
5. Mandar ao Fast a arte (já ligada à O.S. por `art_asset_id`; correção pequena), as cores e o nº do pedido, com prioridade e data reais em vez de "high" fixo (DE-04, DE-06) (dossiê §8 item 5; V2-OP-12).
6. Trazer os estados do fechamento do Bitrix (Diário/Urgente, Correção, Arquivo enviado) (DE-16/20) (dossiê §8 item 6).
7. Quantidades da O.S. pela regra do dono de 06/12/2026: quantidade liberada lida da triagem do Estoki, peça lisa × fabricada, +2% na O.S. de fabricado.
8. Fazer a O.S. herdar a ficha técnica Produto × Técnica do Gifts e a receita aprovada do cliente; receber o aceite ou a devolução do Fast (regra do dono, 06/12/2026; anexo FICHA-TECNICA-DESIGN-FAST §2, §5, §7).

---

### Promo Supply V2

**Dossiê completo:** [sistemas/Promo_Supply_V2.md](sistemas/Promo_Supply_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): receber a necessidade de compra do pedido do Champions (ou da O.S. do Design, para fabricado/personalizado — hoje desligado pelo Design, ver entradas), cotar com fornecedores, gerar a ordem de compra, acompanhar a produção no fornecedor até a coleta, homologar fornecedor e pedir pagamento ao Finance (dossiê §2).

**O que ele NÃO faz (fronteiras):**
- Pagar fornecedor → Promo Finance V2 (plano-D1, decidido pelo dono em 25/11: o Finance paga, o Supply só pede) (dossiê §2; V5-01).
- Cotar frete → Loggi Flow V2 / Lalamove V2 (plano-D2) (dossiê §2).
- Conferir o material recebido → Estoki V2 (dossiê §2).
- Ser mestre de fornecedor → Singu V2; mestre de produto → Promo Gifts V4 (plano-D34) (dossiê §2).

**Quem usa:** Departamento de Compras. Papéis: admin, coordenador de compras, comprador, finance (aprova), viewer, supplier (portal do fornecedor) (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `promo-supply-v2.vercel.app` (time `juca1`); domínio `promosupply.com.br` NÃO VERIFICADO (dossiê §1) |
| Repositório | `adm01-debug/Promo_Supply_V2` (público) (dossiê §1) |
| Supabase | `lmypcdfsrgfftzhxawao` (dossiê §1) |
| Departamento dono | Compras (dossiê §1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Entrada da necessidade | `receive-os-sync` cria solicitação a partir do Champions ou do Design | [PARCIAL] — receptor construído e exercitado. 284 pedidos do Champions (24 a 26/11) estão na triagem porque o Champions não manda valor nem prazo; o Supply já aceita valor (`receive-os-sync/mapping.ts:16-23`). A entrada do Design está desligada desde 03/12 (dossiê §3.2; V2-OP-11, V2-OP-02) |
| Quantidade vendida × quantidade a comprar | Regra do dono, 06/12/2026: mostrar ao Compras as peças vendidas e as que devem ser compradas, com +2% na maioria dos casos (perdas de gravação) e +3% para vidros e porcelanas | [A CONSTRUIR] — cada item tem uma quantidade só (`receive-os-sync/mapping.ts:31,139-154`); não há acréscimo de 2%/3% nem categoria de material (vidro/porcelana). Existe `produtos.tipo_produto` (importado/fabricado/personalizado), mas o comentário chama "fabricado" de "liso" (`migrations/20260517123005_…sql:3,26`), o que não bate com os termos do dono |
| Solicitações e alçada | Kanban de solicitações, aprovação por valor | [PARCIAL] — desde 06/12, 03:16 UTC, existe 1 regra provisória: qualquer valor precisa da aprovação da conta "TI 02" em 24 h, sem escalonamento. Ela abriu 294 aprovações pendentes (284 dos pedidos do Champions sem valor), com prazos vencendo em 07/12, ~03:16 UTC. Falta a alçada real com Compras e Financeiro (`migrations/20261205140000_backfill_alcada_aprovacao.sql`; consulta de 06/12; V2-OP-04) |
| Cotação | Registrar, comparar e pontuar cotações; cobrança automática do fornecedor | [PARCIAL] — o e-mail de cobrança ao fornecedor não sai; exercitado: 61 cotações, a última em 06/08 (dossiê §3.2; V2 conferido) |
| Ordem de compra | Gerar pedido de compra a partir da cotação | [PARCIAL] (dossiê §3.2) |
| Acompanhamento | Kanban cotação → entregue, status de produção, faixa de prazo | [PARCIAL] (dossiê §3.2) |
| Pagamentos | Tela e tabela próprias; pagamento criado ao marcar "entregue" | [CONSTRUÍDO], a desligar: contra a plano-D1 (decidida pelo dono em 25/11: o Finance paga, o Supply só pede). O gatilho `trg_auto_create_pagamento_on_delivery` cria o pagamento sozinho na entrega; exercitado: 3 pagamentos (dossiê §3.2; V2 conferido; V5-01) |
| Recebimento, devolução, estoque | Conferência, devolução com crédito/reposição | [PARCIAL] — duplica o papel do Estoki (a tabela `estoque` tem 24 linhas) (dossiê §3.2) |
| Fornecedores | Cadastro, qualificação, risco por IA, desempenho, portal | [PARCIAL] (dossiê §3.2) |
| Fornecedores com API | XBZ (pedidos e pagamento), SPOT/Stricker, PunchOut | XBZ [PARCIAL] — espelho dos pedidos do portal da XBZ construído e exercitado (217 pedidos); a cópia parou em 04/12 e falta o alerta chegar a uma pessoa; SPOT [PARCIAL] (dossiê §3.2; V2-OP-14) |
| Centro de custo | Orçamento por centro de custo e trava | [PARCIAL] — trava só na tela (dossiê §3.2) |
| Fiscal e contratos | NF de fornecedor lida por IA, validação SEFAZ, contratos com assinatura | [PARCIAL] (dossiê §3.2) |
| Sourcing, licitações, negociação IA, recompra | Leilão reverso e sugestões | [PARCIAL] — várias telas com números fixos (dossiê §3.2) |
| Envio do pedido ao fornecedor | Por e-mail/WhatsApp pelo Zapp | [A CONSTRUIR] SU-09/18 (dossiê §3.2) |
| Peça piloto, ficha técnica, prova de gravação | Rito da O.S. de gravação terceirizada | [A CONSTRUIR] SU-24/25/26 (dossiê §3.2) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Champions V2.1 | Pedido aprovado, um evento por item | webhook HMAC `supply-dispatch` → `receive-os-sync` | [PARCIAL] — exercitado: 285 pedidos de 24 a 26/11, nada novo desde 26/11. Chegam sem valor nem prazo, e o e-mail do vendedor não casa com nenhum usuário do Supply | dossiê §6; `receive-os-sync/mapping.ts:16-23`; Champions `migrations/20261128130000_analise_credito_primeira_venda.sql:196-206`; V2-OP-11 |
| Entra | Promo Design V2 | O.S. fechada | webhook HMAC `integration-dispatcher` → `receive-os-sync` | [PARCIAL] — o receptor existe; o Design desligou o envio em 03/12 (decisão técnica PND-10) | dossiê §6; Design `migrations/20261203160000_os_integracao_so_fast_gravacoes.sql:14-50`; V2-OP-02 |
| Entra | Promo Gifts V4 | Catálogo (PIM) | `external-db-bridge` (leitura) | [PARCIAL] — vínculo 0% | dossiê §6 |
| Entra | Singu V2 | Fornecedor mestre | — | [A CONSTRUIR] plano-D34 | dossiê §6 |
| Entra | Estoki V2 | Recebimento conferido | — | [A CONSTRUIR] SU-30 | dossiê §6 |
| Sai | Promo Champions V2.1 | Status da compra, `compra.criada` | — | [A CONSTRUIR] SU-05/SU-40 | dossiê §6 |
| Sai | Promo Finance V2 | `pagamento.solicitado` com conferência tripla | — | [A CONSTRUIR] SU-27 | dossiê §6 |
| Sai | Loggi Flow V2 / Lalamove V2 | `compra.coleta_autorizada` | — | [A CONSTRUIR] SU-29 | dossiê §6 |
| Sai | Zapp Web V2 | Pedido de compra ao fornecedor | — | [A CONSTRUIR] SU-09/18 | dossiê §6 |
| Ida e volta | XBZ, SPOT/Stricker | Pedidos, pagamento, catálogo | API | XBZ [PARCIAL] — espelho construído e exercitado: 217 pedidos de 05/10 a 04/12 (198 pagos), copiados do portal da XBZ (o comprador compra lá; o Supply só espelha). A cópia parou em 04/12 às 12:57 (Brasília) e o agendamento segue "com sucesso". O vigia `xbz-sync-watchdog-hourly` abriu o alerta interno "Sincronização XBZ parada" em 04/12 às 15:15 (Brasília), ainda aberto em 06/12; se esse alerta chega a alguém está NÃO VERIFICADO. SPOT [PARCIAL] | dossiê §6; V2-OP-14; consulta `system_alerts` de 06/12; função `xbz_sync_watchdog` em `migrations/20261122090000_corrige_watchdog_xbz_cego.sql` |

**Situação real hoje:**
- Exercitado: 296 solicitações (284 do Champions na triagem), 61 cotações, 34 pedidos, 3 pagamentos e 10 fornecedores (consulta de 06/12; dossiê §1; V2 conferido).
- Em implantação: Compras ainda opera por WhatsApp, planilha e Bitrix; a última cotação e o último pedido no sistema são de 06/08/2026 (dossiê §1, §8.2 item 4).
- A cópia dos pedidos da XBZ (217) parou em 04/12 às 15:57 UTC (12:57 de Brasília), com 21 falhas "XBZ sem resposta". O agendamento segue "com sucesso"; o vigia abriu alerta interno em 04/12, ainda aberto em 06/12 (dossiê §3.2; V2-OP-14).
- "O Supply recebe, mas não avisa ninguém": `integration_outbox` = 0 (dossiê §6).
- 145 tabelas, 42 edge functions, 441 migrations, 28 crons; main `a4327cb7` de 06/12 (dossiê §1, cabeçalho).

**Divergências entre o desenho-alvo e o código:**
- Paga fornecedor sozinho: o gatilho `trg_auto_create_pagamento_on_delivery` cria o pagamento quando o pedido vira entregue (tela `/pagamentos`), contra a plano-D1 (decidida pelo dono em 25/11: o Finance paga, o Supply só pede; V5-01). O Finance também tem `pedidos_compra` próprio (dossiê §8.2 item 1).
- Não segue a RN-21 nem a RN-34: o saldo do fornecedor só pode sair depois que a triagem do Estoki aprova o material, e o pagamento fica retido enquanto houver ocorrência aberta com o fornecedor; hoje o pagamento nasce na entrega (V5-04).
- Recebimento e estoque próprios, duplicando o Estoki (dossiê §8.2 item 2).
- Cadastro de fornecedores próprio (~10), sem ponte com o Singu; produto próprio, ponte com o Gifts em 0% (dossiê §2, §8.2 item 3).
- Saída de WhatsApp/Bitrix/Banco Inter declarada no outbox, fora do Zapp, sem produtor (dossiê §3.3, §6).
- Mesmo item pode virar duas solicitações (Champions usa id do item, Design usa id da O.S.) (dossiê §8.2 item 6).
- Edge `xbz-api-fetch` existe só em produção, sem código no repositório (dossiê §3.3).
- IA: 7 funções, todas pelo módulo comum `_shared/ai_gateway.ts` (OpenRouter), sem o Fator X (V4-08).

**Top lacunas para cumprir o papel:**
1. Destravar a entrada do Champions: a correção é no Champions (mandar valor, prazo e vendedor cadastrado); chave única por item do pedido; decidir plano-D12 (pausar o envio) (dossiê §3.2, §6; SU-01; V2-OP-11).
2. Pedir pagamento ao Finance e desligar o pagamento próprio (SU-27, plano-D1) (dossiê §8.2 item 1).
3. Devolver status da compra ao Champions (SU-05/SU-40) (dossiê §6).
4. Pedir coleta ao Loggi/Lalamove e receber a conferência do Estoki (SU-29/SU-30) (dossiê §7).
5. Enviar o pedido ao fornecedor pelo Zapp (SU-09/18) (dossiê §3.2).
6. Trocar a regra provisória ("TI 02" aprova qualquer valor) pela alçada real, com valores, aprovadores de Compras e Financeiro e escalonamento; homologação de fornecedor (SU-14/38) (dossiê §3.2; V2-OP-04).
7. Religar a cópia da XBZ e fazer o alerta do vigia chegar a uma pessoa; ler fornecedor do Singu (DD-03; plano-D34) (dossiê §8.2 itens 3 e 7; V2-OP-14).
8. Mostrar quantidade vendida × a comprar com +2% (+3% para vidros e porcelanas) (regra do dono, 06/12/2026) e criar a solicitação de alteração de valor: se o fornecedor cobrar mais que o custo do orçamento, o Comprador pede, o Financeiro aprova e o pagamento espera (V5-12).

---

### Fast Gravações V2

**Dossiê completo:** [sistemas/Fast_Gravacoes_V2.md](sistemas/Fast_Gravacoes_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): executor da gravação interna (chão de fábrica — fila, máquina, operador, perdas) e dono do manuseio/embalagem (decisão plano-D32, emite `manuseio.concluido`) (dossiê §2.1).

**O que ele NÃO faz (fronteiras):**
- Arte, mockup, aprovação de arte e emissão da O.S. → Promo Design V2 (dossiê §2.2).
- Gravação terceirizada e sua peça piloto → Promo Supply V2 (SU-26) (dossiê §2.2).
- Recebimento, triagem e expedição física → Estoki V2 (dossiê §2.2).
- Frete → Loggi Flow V2 / Lalamove V2; preço da gravação → Promo Gifts V4 (dossiê §2.2).
- Cadastro de máquinas (planejado no Finance) e ficha técnica oficial (planejada no Gifts) — hoje ficam no próprio Fast (dossiê §2.2).

**Quem usa:** departamentos Gravação; Manuseio e Embalagem. Perfis coordenador, gerente, operador e admin; ~10 contas de login (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `fast-gravacoes-v2.vercel.app`; domínio `fastgravacoes.com.br` citado em CORS/CSP (dossiê §1) |
| Repositório | `adm01-debug/Fast_Gravacoes_V2` (público) (dossiê §1) |
| Supabase | `uoujzvpecohinketylud` (refs antigos não usar) (dossiê §1) |
| Departamento dono | Gravação; Manuseio e Embalagem (dossiê §1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Fila de produção e Kanban | Ordens por técnica, 3 "No Jeito" por técnica automáticas, arrastar muda status | [CONSTRUÍDO] — ~650 ordens (dossiê §1, §3.1) |
| Painel do operador | Iniciar/pausar/finalizar, quantidade, perdas e fotos | [CONSTRUÍDO] (dossiê §3.1, §4.1) |
| Nova ordem manual | Coordenador/gerente cria ordem de gravação | [CONSTRUÍDO] (dossiê §3.1) |
| API externa `erp-api` | Outros sistemas criam e consultam ordens (usada pelo Design) | [CONSTRUÍDO] (dossiê §6 #2) |
| Rastreio público `/track` | Cliente vê o status da ordem sem o nome do cliente | [CONSTRUÍDO] (dossiê §6 #16) |
| Embalagem/manuseio | Tarefa nasce ao finalizar a gravação; checklist, SLA, defeitos, retrabalho | [CONSTRUÍDO, SEM TESTE] — nenhuma tarefa no banco ainda (dossiê §4.2) |
| Remessas (`/logistics`) | Remessa nasce ao ficar "pronto para envio"; transportadora e rastreio à mão | [CONSTRUÍDO, SEM TESTE] — nenhuma remessa ainda; fora do papel do Fast: deixar ao Estoki/Loggi (dossiê §4.4; V2-OP-15) |
| Máquinas, operadores, turnos, gamificação | Cadastro, produtividade, passagem de turno, ranking | [CONSTRUÍDO] — 10 máquinas recebem ordens (dossiê §3.1, §9.4) |
| Indicadores | KPIs, OEE, controle estatístico, BI, custeio ABC | [CONSTRUÍDO, SEM TESTE]; exercício NÃO VERIFICADO (dossiê §3.1) |
| Manutenção (TPM) e previsão de falha | Planos, execuções, alertas; previsão por IA | [CONSTRUÍDO, SEM TESTE] — nenhum registro ainda (dossiê §1, §8.1) |
| Rastreabilidade de lotes e insumos | Lotes com assinatura eletrônica; estoque de tinta/tela | [CONSTRUÍDO, SEM TESTE] — nenhum lote ainda (dossiê §8.1 item 10) |
| Fichas técnicas e assistente de IA | Base de conhecimento e chat técnico | [PARCIAL] — IA sem chave; 2 funções com IA direta, sem o Fator X (dossiê §3.2; V4-08) |
| Biblioteca de insumos, fórmulas de cor e receitas aprovadas | Tintas, fórmulas de cor (Pantone × tinta), telas, clichês e gabaritos, com local; receita aprovada de cada cliente para a recompra; aceite ou devolução da O.S. pelo líder da técnica; proposta de ajuste da ficha técnica do Gifts. Os líderes técnicos do Fast são os únicos que editam a FTPT, que fica no Gifts. Hoje a técnica tem só nome, cor e tempo de preparação (regra do dono, 06/12/2026; anexo FICHA-TECNICA-DESIGN-FAST §2, §5, §7) | [A CONSTRUIR] |
| Peça piloto, telas/clichês, fila por estúdio | Etapas do processo real da fábrica | [A CONSTRUIR] FA-03/04/05 (dossiê §8). A peça piloto não existe no código do Fast; hoje a aprovação passa pelo fluxo n8n "Aprovação Peça Piloto Grupo Bitrix", que manda a foto ao grupo do Bitrix (V6-C-05). Regra do dono: peça piloto só quando o cliente pede (RN-12) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Design V2 | O.S. fechada vira ordem "Na Fila" (`os.closed`), sem arte/mockup/cores/tiragem | `erp-api POST /jobs` (chave `x-api-key`) | [PARCIAL] — recebe e cria a ordem (exercitado em 24/11); a ordem chega sem arte, cores e nº do pedido, e a prioridade vem sempre "high" (`adapters/fast_gravacoes.ts:61` no Design) | dossiê §6 #1; V2-OP-12 |
| Entra | Promo Design V2 | O.S. entregue (`os.completed`) | idem | [CONSTRUÍDO, SEM TESTE]; o que o Fast faz com ele NÃO VERIFICADO | dossiê §7 #14 |
| Entra | Promo Gifts V4 | `ftpt.validada` / `ftpt.versionada` (ficha técnica do produto × técnica) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Sai | Promo Design V2 | `os.aceita` / `os.devolvida`; `receita.aprovada` | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Sai | Promo Gifts V4 | `ftpt.ajuste_proposto` (proposta de nova versão da ficha) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §5 |
| Entra e sai | Bitrix24 | Negócios viram ordens `BTX-<id>`; status, quantidade e perdas voltam | `bitrix24-sync` | [PARCIAL] — sem chaves; envio falha em silêncio | dossiê §6 #3 |
| Entra | Estoki V2 | `triagem.ok` libera a ordem | — | [A CONSTRUIR] FA-01 | dossiê §6 #5 |
| Entra | Promo Gifts V4 | Ficha técnica das técnicas | — | [A CONSTRUIR] FA-09 | dossiê §6 #7 |
| Sai | Promo Champions V2.1 | Início, piloto, conclusão, perdas | — | [A CONSTRUIR] FA-06/FA-10 | dossiê §6 #4 |
| Sai | Estoki V2 | `manuseio.concluido` / material gravado | — | [A CONSTRUIR] FA-08/FA-10 | dossiê §6 #5 |
| Sai | Promo Supply V2 | Perdas acima da tiragem (reposição), redirecionar para gravadora externa | — | [A CONSTRUIR] FA-06/FA-14 | dossiê §6 #8 |
| Sai | Cliente final | Status da ordem | página pública `/track` | [CONSTRUÍDO] | dossiê §6 #16 |

**Situação real hoje:**
- Exercitado: fila/Kanban com ~650 ordens. Embalagem, remessa, manutenção e arquivo ainda sem registros (em implantação) (dossiê §1).
- Banco é 93% log de erro: `error_logs` ~2,9 milhões de linhas, 1,3 GB (dossiê §3.3).
- As 37 linhas do plano FA (240 etapas) estão "não iniciado" (dossiê §8.2).
- Bitrix deixou de ser usado para gravação desde mar/2026; processos paralelos (Apps Script, Painel Compras, planilha) com uso NÃO VERIFICADO (dossiê §8.4, §9).
- Crons de produção com execução recente `succeeded`; main `36cbbec30` de 06/12 (dossiê §3.2, cabeçalho).

**Divergências entre o desenho-alvo e o código:**
- A ordem nasce sem material e sem arquivo: nada liga a ordem à triagem do Estoki nem traz a arte do Design; a arte já fica ligada à O.S. no Design, falta mandá-la (dossiê §8.1 item 1; V2-OP-12).
- Toda mudança de status tenta avisar o Bitrix24 e falha em silêncio (dossiê §8.1 item 9).
- Remessa própria (`/logistics`, tabela `shipments`) sobrepõe Estoki/Loggi; o plano diz que o Fast não expede: deixar ao Estoki/Loggi (dossiê §8.1 item 6; V2-OP-15).
- Máquinas e fichas técnicas próprias, contra o plano (Finance e Gifts) (dossiê §2.2). A tabela de técnicas é editada no próprio Fast, só pelo coordenador (`src/components/settings/TechniqueManagement.tsx:55-58`; V4-17).
- Técnicas desencontradas: banco usa `laser`/`serigrafia`, código usa `silk-textile` (dossiê §3.5).
- Avisos de manutenção por WhatsApp/SMS (Twilio) são falsos; e-mail via Resend sem chave — nada passa pelo Zapp (dossiê §6 #13, #15).

**Top lacunas para cumprir o papel:**
1. Ordem em dois tempos: "aguardando material" até o `triagem.ok` do Estoki, com o arquivo copiado (FA-01) (dossiê §8.2).
2. Receber e confirmar o arquivo de gravação do Design (FA-02, DE-04) (dossiê §8.2).
3. Peça piloto quando o cliente pedir (FA-05, RN-12); hoje passa por um fluxo n8n + grupo do Bitrix (dossiê §8.1 item 2; V6-C-05).
4. Perdas avisam vendedor/Compras e abrem reposição acima da margem de perdas: +2% na maioria dos casos, +3% para vidros e porcelanas (regra do dono, 06/12/2026) (FA-06) (dossiê §8.1 item 4).
5. Emitir `manuseio.concluido` e conclusão ao Champions e ao Estoki (FA-08/FA-10) (dossiê §8.2).
6. Desligar o `bitrix24-sync` (FA-11) (dossiê §8.2).
7. Fila por estúdio/máquina com capacidade por dia (FA-03) (dossiê §8.1 item 3).
8. Biblioteca de insumos e fórmulas de cor, receita aprovada por cliente, aceite/devolução da O.S. e proposta de ajuste da ficha técnica ao Gifts (regra do dono, 06/12/2026; anexo FICHA-TECNICA-DESIGN-FAST §2, §5, §7).

---

### Estoki V2

**Dossiê completo:** [sistemas/Estoki_V2.md](sistemas/Estoki_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): sistema do Estoque e Triagem — recebe o material do fornecedor, confere quantidade e avaria, faz a triagem peça a peça com fotos, endereça, guarda até a gravação, faz inventário, trocas/devoluções e prepara a saída (romaneio, box) (dossiê §2).

**O que ele NÃO faz (fronteiras):**
- Pedido do cliente → Promo Champions V2.1; cliente → Singu V2 (dossiê §2, §8).
- Compra e fornecedor → Promo Supply V2 (dossiê §2).
- Catálogo → Promo Gifts V4 (o Estoki só replica o cadastro) (dossiê §2).
- Gravação e manuseio → Fast Gravações V2 (plano-D32) (dossiê §2).
- Frete → Loggi Flow V2 (plano-D5/ES-17); faturamento, NF e boleto → Promo Finance V2 (dossiê §2).
- WhatsApp/SMS → Zapp Web V2 (dossiê §8).

**Quem usa:** operador de estoque/triagem (triador), conferente, supervisor/coordenador de estoque, administrador; pelos planos também Expedição e Logística. Papéis: operador, supervisor, admin — a conferência de recebimento exige supervisor (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | NÃO VERIFICADO — CI aponta `https://estoki-v2.vercel.app`; projeto Vercel oficial `estoki-v2` (team juca1) (dossiê §1) |
| Repositório | `adm01-debug/Estoki_V2` (público) (dossiê §1) |
| Supabase | `ookjbflsnoefnsixrspc` (dossiê §1) |
| Departamento dono | Estoque e Triagem; Expedição – Entrada; Expedição – Saída (SP) (dossiê §1; V3-C-10) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Recebimento | Novo recebimento manual ou importar NF (XML), um lote por item | [CONSTRUÍDO] — 43% concluído (dossiê §1, §3.2) |
| Conferência de recebimento | Volumes, scan, voz, balança, assinatura → conferido/divergência | [CONSTRUÍDO] com lacunas (não é cega; avaria não é gravada) (dossiê §3.3) |
| Triagem / qualidade | Amostragem, fotos obrigatórias, aprovado/reprovado, setor de conserto | [PARCIAL] — 39% (dossiê §1, §3.3) |
| Estoque e armazenagem | Posições porta-palete/box, putaway, mapa, endereçamento, etiquetas | [CONSTRUÍDO]; tarefas de guarda só à mão [PARCIAL] — 65% (dossiê §3.4) |
| Custódia por zona | Transferência entre zonas com assinatura, checkpoints, ocorrências de perda | [CONSTRUÍDO], manual (dossiê §3.4) |
| Inventário e ajustes | Ciclos e contagens; ajuste solicitado e aprovado | Ciclo [PARCIAL] (não gera contagens); ajustes [CONSTRUÍDO] — 47% (dossiê §3.7) |
| Picking e ondas | Separação com baixa de estoque; ondas | Picking [CONSTRUÍDO]; ondas [PARCIAL] (dossiê §3.1) |
| Romaneio e entrega | Carga, motorista, rota; entregue/recusado | [PARCIAL] — sem comprovante (dossiê §3.6) |
| Trocas e devoluções | Registro e painel | [CONSTRUÍDO] — 71% (dossiê §1, §3.1) |
| Análises | KPIs, alertas, divergências, score de fornecedor, rastreabilidade | [CONSTRUÍDO] (dossiê §3.1) |
| Pedidos e clientes próprios | Cadastro manual de pedidos e clientes | [CONSTRUÍDO] (fora do papel) (dossiê §3.1) |
| Transportadoras, pagamentos, marketplaces | Cotação/rastreio próprio, PIX/boleto/Stripe, Mercado Livre/Amazon/SAP/TOTVS | [PARCIAL] (fora do papel) (dossiê §6.2) |
| Saída e retorno da gravação/manuseio | Material vai ao Fast e volta | [A CONSTRUIR] (só existe o valor na lista de status) (dossiê §3.6) |
| Reserva por pedido, amostras, requisição de insumos | — | [A CONSTRUIR] — não existe reserva por pedido: `stock_reservations` é migration que não está no banco, e a "reserva" é só o status da posição; amostras e requisição só no plano (dossiê §3.5, §3.8, §8; V2 conferido) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Cadastro de produto (nunca o estoque) | edge `produtos-sync` + cron 30 min | [CONSTRUÍDO] — 20.877 produtos | dossiê §6.1 |
| Entra | Fornecedor (NF-e) | XML da NF de entrada | importação manual na tela | [PARCIAL] (XML não é guardado) | dossiê §3.2, §6.2 |
| Entra | Promo Champions V2.1 | Pedido e itens | — | [A CONSTRUIR] ES-02 | dossiê §6.1 |
| Entra | Promo Supply V2 | Pedido de compra e previsão | — | [A CONSTRUIR] ES-05 | dossiê §6.1 |
| Entra | Loggi Flow V2 | `coleta.realizada` cria o recebimento | — | [A CONSTRUIR] ES-01 | dossiê §6.1 |
| Entra | Promo Finance V2 | `nf.autorizada` libera expedição | — | [A CONSTRUIR] ES-04 | dossiê §8 |
| Entra | Fast Gravações V2 | Retorno do material gravado e manuseado | — | [A CONSTRUIR] ES-03 | dossiê §6.1 |
| Sai | Fast / Finance / Supply | `triagem.ok` (libera a gravação e o saldo do fornecedor: pela regra do dono RN-21, o saldo só é pago depois que a triagem aprova; pela RN-34, o pagamento fica retido com ocorrência aberta) | — | [A CONSTRUIR] ES-08; hoje aprovar a triagem não move nada (`eventos_triagem` só tem gatilhos de XP e `updated_at`) | dossiê §6.1; V2-OP-08, V5-04; V2 conferido |
| Sai | Supply / Champions | Divergência e devolução | — | [A CONSTRUIR] ES-05 | dossiê §6.1 |
| Sai | Loggi Flow V2 | Romaneio abre a coleta | — | [A CONSTRUIR] ES-17 | dossiê §6.1 |
| Sai | Fornecedor | Alerta de divergência por e-mail | Resend (`alerta-divergencia-fornecedor`), botão manual | [CONSTRUÍDO, SEM TESTE] (chave NÃO VERIFICADO) | dossiê §3.3, §6.2 |

**Situação real hoje:**
- Em implantação. Exercitado: `lotes` 37, `eventos_triagem` 11, `orders` 5, `romaneios` 25; `comprovantes_entrega` e `receivings` ainda vazios (dossiê §1).
- Exceção: 20.877 produtos replicados do catálogo do Gifts (dossiê §6.1).
- 247 edge functions: 100 publicadas, 147 sem deploy, a tela chama 22; 43 tabelas que as edges supõem não existem (dossiê §1, §3.9).
- 6 crons ativos, 519 execuções e 0 falhas em 7 dias (medição de 02/12) (dossiê §1).
- Segurança: senha de produção no histórico do git (SEC-01) em repositório público (dossiê §5).

**Divergências entre o desenho-alvo e o código:**
- É uma ilha: nenhuma integração com Champions, Supply, Fast, Loggi, Lalamove, Finance ou Bling (dossiê §8 item 1; conferido no código, V2).
- Pedidos e clientes próprios, em vez de Champions e Singu (dossiê §8, tabela de conflitos).
- Pagamentos, PIX, boleto e Stripe próprios, em vez do Finance (dossiê §8).
- Cotação, etiqueta e rastreio de frete próprios (22 rotinas; das 23 contadas, `lot-tracking` é rastreio de lote, não de frete), em vez do Loggi Flow (plano-D5/ES-17 manda desligar) (dossiê §8; V2 conferido).
- IA: 7 funções, todas chamando o provedor direto, sem o Fator X (V4-08).
- WhatsApp/SMS próprios (stubs), em vez do Zapp Web V2 (dossiê §6.2, §8).
- Estoque também existe no Champions (CH-45, NÃO VERIFICADO) e recebimento/estoque no Supply (dossiê §8; dossiê Supply §8.2).

**Top lacunas para cumprir o papel:**
1. Receber pedido e itens do Champions (ES-02) e ligar o recebimento à compra do Supply (dossiê §8 item 2).
2. Recebimento criado pela coleta do Loggi/Lalamove (ES-01) (dossiê §3.2).
3. Triagem ligada ao lote, comparando com a O.S., e emitir `triagem.ok` (ES-08). Na reprovação, abrir ocorrência com o fornecedor (fotos, motivo, contagem), separar o material e reter o pagamento (RN-34); o Coordenador de Compras decide troca, devolução do lote ou conserto (dossiê §8 itens 3 e 4; V5-10).
4. Saída para gravação e retorno do Fast (ES-03) (dossiê §8 item 8).
5. Romaneio abrindo a coleta no Loggi, com comprovante de entrega (ES-17) (dossiê §3.6, §8 item 10).
6. Rastreabilidade por volume com bip e foto (ES-24, plano 21): material não anda sem bipar (RN-33); todo volume tem responsável, com aceite e foto a cada transferência (RN-35). A entrada só conta volumes; a Triagem abre e confere (dossiê §8 item 18; V5-30).
7. Desligar as funções fora do papel (pedidos, pagamentos, frete, marketplaces) (dossiê §8).

---

### Loggi Flow V2

**Dossiê completo:** [sistemas/Loggi_Flow_V2.md](sistemas/Loggi_Flow_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12). É o sistema da Logística: decide como o material se move e quanto custa. Cuida da coleta no fornecedor ou na gravadora até a Expedição e da saída ao cliente: cotar frete, escolher a transportadora, despachar com NF, rastrear, registrar ocorrências e comprovante, conciliar a fatura de frete (dossiê §2). Pela regra de 06/12, recebe o pedido do Promo Champions V2.1 e devolve os status a ele.

**O que ele NÃO faz (fronteiras):**
- Dono do pedido e aviso ao vendedor → Promo Champions V2.1 (dossiê §2).
- Emitir NF/DANFE, pagar frete, cobrar → Promo Finance V2 (hoje Bling) (dossiê §2, plano-D16).
- Conferir, triar, embalar, montar romaneio (lista de volumes da carga) e bipar caixas → Estoki V2 (dossiê §2, plano-D5).
- Executar a corrida Lalamove e cadastrar motorista terceirizado → Lalamove V2 (dossiê §2; plano-D2, decidido pelo dono em 25–26/11: o Loggi decide e cota, o Lalamove executa — V5-01).
- Cadastro mestre de clientes, fornecedores e transportadoras → Singu V2 (DD-03 de 06/12, que substitui o plano-D34; `docs/FONTE-DE-DADOS-CADASTROS.md:7-12`). O Loggi guarda só os dados de API da transportadora (cotação, rastreio), ligados ao cadastro do Singu (V3-C-04).
- Peso e caixa do produto → Promo Gifts V4 (dossiê §2).
- Mensagem a cliente e transportadora → Zapp Web V2 (dossiê §2, LO-08).

**Quem usa:** analista e coordenador de Logística, Expedição, Financeiro (conciliação de frete), Gestão (painéis), Admin TI. No banco só existem os papéis `admin` e `user`. Hoje: 7 contas, nenhuma com 2FA (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://loggi-flow-v2.vercel.app` (Vercel `loggi-flow-v2`; merge na main = deploy) |
| Repositório | `adm01-debug/Loggi_Flow_V2` (público), main `371dc216` de 06/12/2026 |
| Supabase | `jvfhclubfpxrtrrazrgr` (oficial); `hgicfqjayrjurivtygqf` antigo, só referência |
| Departamento dono | Logística + Expedição |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Painéis (Dashboard, Analytics, Executivo, SLA, OTIF, Calendário) | KPIs de coleta e entrega; sem dado, o dashboard mostra números inventados ("92% no prazo") | [PARCIAL] (dossiê §3.1) |
| Coletas Compras | Cadastro manual da coleta no fornecedor, conferência de quantidade/peso e comprovante | [CONSTRUÍDO, SEM TESTE] no código, entrada manual (dossiê §3.1) |
| Cotação e Despacho / Kanban de Entregas | Quadro Pronto despacho → Cotação → NF emitida → Despachado; banco bloqueia despacho sem NF | [CONSTRUÍDO] / Kanban [PARCIAL]: arrastar para "NF emitida" é recusado pelo banco (dossiê §3.1) |
| Envios Clientes | Cadastro da entrega (`ENT-<ano>-<seq>`) e botão "avisar cliente por WhatsApp" | [CONSTRUÍDO, SEM TESTE] no código (dossiê §3.1) |
| Cotação de frete (Frete, Multi-Canal "Nexus Blast", Dashboard) | Cota em tabela local + Rodonaves, Melhor Envio e Lalamove; demais por WhatsApp/e-mail | [PARCIAL]: "Selecionar" não volta para a entrega; e-mail não envia; Lalamove com coordenada 0,0 (dossiê §3.1). Jamef (em homologação), Braspress e Total Express já cotam no n8n (fluxo "Cotação Automatica LOG", frete final P35); falta o Loggi herdar (V6-C-04, C-07) |
| Rodonaves RTE | Rastreio, comprovante, cotação, coleta (criar/agendar/cancelar) | [PARCIAL]: várias rotas respondem 403; cotação quebrada (dossiê §6.1) |
| Melhor Envio | Cotação, compra de frete, etiqueta, rastreio, saldo | [CONSTRUÍDO] na rotina do servidor (dossiê §6.1) |
| Rastreio (Central, Motorista, Mapa, página pública `/rastrear`) | Acompanhamento unificado e consulta do cliente por código/NF | `/rastrear` [CONSTRUÍDO, SEM TESTE]; link "Partilha Segura" quebrado; previsão de atraso nunca roda [PARCIAL] (dossiê §3.1) |
| Ocorrências / Logística reversa | Avaria, extravio, devolução com estorno | [CONSTRUÍDO] / [PARCIAL]: qualquer usuário aprova estorno (dossiê §3.1) |
| Gestão de BOX / Fretes internos | 16 boxes de expedição; frete próprio com motorista em texto livre | [PARCIAL] / [CONSTRUÍDO] (dossiê §3.1) |
| Financeiro do frete (Custos, Inteligência, Conciliação, Alertas) | Custo por transportadora, importação de fatura de frete | [PARCIAL]: conciliação pode pagar duas vezes (dossiê §3.1) |
| Cadastros locais (Transportadoras, Fornecedores, Clientes, Rotas) | Cadastro próprio, paralelo ao Singu | [PARCIAL]: credenciais das transportadoras legíveis por qualquer logado (dossiê §3.1) |
| Exportação de Dados | Exporta entregas, cotações e transportadoras em CSV/PDF | [CONSTRUÍDO], conflita com a regra "nenhuma informação sai do sistema" (dossiê §3.1) |
| Integração Bitrix24 (admin) | Lê SPAs e cria entregas/coletas | [PARCIAL], a desligar (decisão de 28/11) (dossiê §3.1) |
| Gamificação, Admin e segurança | Ranking/XP/loja; usuários, auditoria, lixeira, webhooks de saída | [CONSTRUÍDO]/[PARCIAL]: trocar papel de usuário sempre falha (dossiê §3.1) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Champions V2.1 | `pedido.formalizado` | evento (planejado) | [A CONSTRUIR] | dossiê §6.3 (LO-01) |
| Sai | Promo Champions V2.1 | status da entrega, `pedido.entregue` + comprovante | evento (planejado) | [A CONSTRUIR] | dossiê §6.3 (LO-20/21) |
| Entra | Estoki V2 | `romaneio.pronto` | evento (planejado) | [A CONSTRUIR] | dossiê §6.3 (LO-03) |
| Sai | Estoki V2 | `coleta.realizada` | evento (planejado) | [A CONSTRUIR] | dossiê §6.3 (LO-15) |
| Entra | Promo Gifts V4 | pedido de cotação `POST /freight-quote` | rotina no servidor (edge function) | [A CONSTRUIR]: contrato escrito só no Gifts; nenhum lado chama nem recebe | dossiê §3.2, §6.3; Gifts §6 |
| Sai | Promo Finance V2 | pedido de NF; pedido de pagamento de frete | evento (planejado) | [A CONSTRUIR] | dossiê §6.3 (LO-12/24) |
| Sai | Lalamove V2 | `corrida.solicitada` | evento (planejado) | [A CONSTRUIR]; hoje o Loggi chama a API da Lalamove direto, por integração própria (`lalamove-api`, `lalamove-tracking`, `lalamove-webhook`), duplicando o Lalamove V2 | dossiê §6.3 (plano-D2, decidido pelo dono em 25–26/11 — V5-01); V2-OP-15 |
| Entra/Sai | Singu V2 | espelho de clientes/fornecedores/transportadoras por CNPJ | rotina (planejada) | [A CONSTRUIR] | dossiê §6.3 |
| Entra/Sai | Jamef (homologação), Braspress, Total Express | cotação do frete final (P35) | hoje no n8n, fluxo "Cotação Automatica LOG" | [A CONSTRUIR] no Loggi; já cota no n8n, falta o Loggi herdar | V6-C-04, C-07 |
| Entra/Sai | Rodonaves, Melhor Envio, Lalamove (API) | cotação, coleta, etiqueta, rastreio | rotinas no servidor + webhooks | [PARCIAL] / Melhor Envio [CONSTRUÍDO] | dossiê §6.1 |
| Sai | Cliente final | WhatsApp de status da entrega | Evolution direta (instância `PRINCIPAL`) | [PARCIAL] | dossiê §6.4; Zapp §6.4; `evolution-whatsapp/index.ts:70` (V4-09) |
| Sai | Clientes cadastrados | webhook de status | gatilho no banco → `webhook-status` | [CONSTRUÍDO, SEM TESTE] no código | dossiê §3.1 |
| Entra/Sai | Bitrix24 | SPAs 1186, 1234, 1050 | `bitrix24-integration` | [PARCIAL] → desligar | dossiê §6.3 |

**Situação real hoje:**
- Em implantação (retrato do banco em 05/12/2026, só como contexto): `entregas`, `coletas`, `clientes`, `fornecedores`, `cotacoes_frete` e `ocorrencias` ainda sem linhas; 77 coletas e 68 entregas já foram inseridas e apagadas (exercício) (dossiê aviso inicial, §3.3).
- Só 5 transportadoras cadastradas (Rodonaves, Lalamove, Total Express, Correios, Melhor Envio); Total Express e Correios marcadas "API homologada" sem integração (dossiê §3.3, §6.1).
- 940 etapas de plano no repo: 34 completas (3,6%), 155 bloqueadas (dossiê §8).
- Usuário comum (`user`) não consegue mudar nenhum status: só admin pode atualizar coletas e entregas (dossiê §4.1, §5).
- Em implantação: a operação ainda segue em planilhas, telefone e WhatsApp (dossiê §2).

**Divergências entre o desenho-alvo e o código:**
- Nenhuma linha de código fala com Champions, Estoki, Singu, Finance ou Lalamove V2 (`grep` = 0) (dossiê §2).
- Cadastros próprios de clientes, fornecedores e transportadoras em vez do Singu. A DD-03 (06/12) substitui o plano-D34 ("Loggi é mestre de transportadoras"): o Singu é dono das transportadoras e o Loggi guarda só os dados de API (cotação, rastreio) ligados ao cadastro do Singu (dossiê §2; V3-C-04).
- WhatsApp direto na Evolution, sem passar pelo Zapp (`evolution-whatsapp/index.ts:70`) (dossiê §6.3; V4-09).
- Integração Lalamove própria (`lalamove-api`, `lalamove-tracking`, `lalamove-webhook`) duplicando o Lalamove V2 (dossiê §2; V2-OP-15).
- IA: 3 funções chamam a IA direto, sem o Fator X (V4-08).
- Ponte Bitrix24 ainda no código (dossiê §6.3).
- Estoki V2 tem 22 rotinas de frete/etiqueta/rastreio concorrentes (das 23 contadas, `lot-tracking` é rastreio de lote) (dossiê §2; V2 conferido).
- Defeitos que aparecem no 1º dia de uso: rotina diária inventa data de entrega; webhook genérico marca "saiu para entrega" como entregue; cotação "R$ 1.500" vira R$ 1,50 (dossiê §8).

**Top lacunas para cumprir o papel:**
1. Receber o pedido do Champions e devolver status/entregue/comprovante (LO-01, LO-20/21); `entregas` e `coletas` nem têm `pedido_id` (dossiê §8).
2. Criar o lado Loggi da cotação para o Gifts (`/freight-quote`) e herdar do n8n a cotação Jamef/Braspress/Total Express (dossiê §3.2; V6-C-04).
3. Ligar eventos com Estoki (romaneio → recotação; coleta → recebimento) (dossiê §8).
4. Pedir a corrida ao Lalamove V2 em vez de chamar a Lalamove direto (plano-D2) (dossiê §8; V2-OP-15).
5. Ler cadastros do Singu e mandar mensagens pelo Zapp (dossiê §2, §6.3).
6. Corrigir permissões e os defeitos de 1º dia (operador sem poder mudar status; credenciais expostas; `rodonaves-api`/`lalamove-api` sem checar quem chama) (dossiê §8).
7. Desligar a ponte Bitrix24 (dossiê §6.3).

---

### Lalamove V2

**Dossiê completo:** [sistemas/Lalamove_V2.md](sistemas/Lalamove_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12). Executa corridas urbanas rápidas (moto, carro, Fiorino, van, caminhão) pela API da Lalamove: cota, cria o pedido, acompanha o motorista, avalia o risco do motorista, recebe fotos de coleta e entrega e trata exceções. Pela decisão plano-D2 (decidida pelo dono em 25–26/11: o Loggi decide e cota, o Lalamove executa — V5-01), só executa a corrida que o Loggi Flow V2 pedir; também é o cadastro mestre de motoristas (plano-D34) (dossiê §2).

**O que ele NÃO faz (fronteiras):**
- Escolher o meio de transporte e cotar entre transportadoras → Loggi Flow V2 (dossiê §2).
- Recebimento físico, conferência, triagem e estoque → Estoki V2 (dossiê §2).
- Decidir se a coleta é interna ou externa → Promo Supply V2 (SU-29) (dossiê §2).
- Pedido de venda e pós-venda → Promo Champions V2.1 (dossiê §2).
- WhatsApp → Zapp Web V2 (só pede envios por ele) (dossiê §2).
- Frete por transportadora (Rodonaves, Braspress…) → Loggi Flow V2 (dossiê §2).

**Quem usa:** analista/assistente de Logística (operator: cria e acompanha corridas), coordenador de Logística (manager: aprovações, integrações, regras de risco), TI (admin). A Expedição usa o resultado (motorista, placa, fotos). Cargos nominais NÃO VERIFICADO (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://lalamove-v2.vercel.app` (Vercel `lalamove-v2`) |
| Repositório | `adm01-debug/Lalamove_V2`, main `182063e1` de 06/12/2026; AGENTS diz privado, auditoria de 05/12 diz **público** |
| Supabase | `iecgydonctmabiijadsf`; lê também o banco externo `doufsxqlfjyuvxuezpln` (dono NÃO VERIFICADO) |
| Departamento dono | Logística (LEIA-ME do servidor diz "a preencher") |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Novo pedido | Cota, revalida o preço e cria a corrida (paga) com coleta e uma entrega | [CONSTRUÍDO] exercitado: 50 pedidos, 8 concluídos; só 2 paradas na tela (dossiê §3.2, §3.4; V2 conferido) |
| Pedidos | Lista, busca por ID, importa CSV, cancelar, trocar motorista, taxa de urgência, avaliar motorista | [CONSTRUÍDO, SEM TESTE] em código (dossiê §3.1) |
| Motoristas e aprovações | Score de risco, bloqueio automático, fila de aprovação do gestor | [CONSTRUÍDO, SEM TESTE] em código (dossiê §3.6) |
| Rastreio e alertas ("Guardian") | Mapa ao vivo, motorista parado, desvio, atraso, escalonamento | [CONSTRUÍDO] exercitado: 1.497 alertas gerados; o envio está desligado nas configurações de alerta (dossiê §3.7) |
| Comprovantes (POP/POD) | Fotos de coleta e entrega por webhook | [CONSTRUÍDO, SEM TESTE] — ainda sem foto recebida (`lalamove_stops` vazia) (dossiê §3.8) |
| Operações UAPI (portal corporativo) | Carteira, extrato, histórico, cupons, frota | [CONSTRUÍDO, SEM TESTE] — nenhuma sessão aberta ainda (dossiê §3.5) |
| Analytics e relatórios | Métricas, SLA, mapa de calor, relatórios | [CONSTRUÍDO, SEM TESTE] em código; relatório avançado lê colunas nunca gravadas [PARCIAL] (dossiê §3.1) |
| Mensageria | Avisos ao motorista, fornecedor e contato de entrega | [PARCIAL]: sem segredos em produção (dossiê §6.2) |
| Integrações (Bitrix24, Base CRM, configurações) | Liga deals do Bitrix; consulta fornecedores no banco externo | [PARCIAL] (dossiê §3.1) |
| Sistema e segurança | Fila de jobs, cotas, MFA em 17 rotas, bloqueio de IP/país | [CONSTRUÍDO] (dossiê §3.1) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Loggi Flow V2 | `corrida.solicitada` | evento com assinatura (planejado) | [A CONSTRUIR] (LA-01) | dossiê §6.2 |
| Sai | Loggi Flow V2 e Promo Champions V2.1 | `corrida.status` | evento (planejado) | [A CONSTRUIR] (LA-06) | dossiê §6.2 |
| Sai | Estoki V2 (via Loggi) | coleta concluída → recebimento | evento (planejado) | [A CONSTRUIR] (LA-07) | dossiê §6.2 |
| Entra | Promo Supply V2 | coleta autorizada interna | evento (planejado) | [A CONSTRUIR] (SU-29) | dossiê §6.2 |
| Sai/Entra | Zapp Web V2 | avisos e respostas do motorista | canal Zapp no código | [DEFEITO] — o canal chama `{ZAPP_API_URL}/messages/send-text` (`_shared/channels/zapp.ts:289`), rota que o Zapp não tem (a `public-api` do Zapp responde 410); sem a URL configurada, cai direto na Evolution (`zapp.ts:9-11`); `zapp-callback` recusaria chamadas | dossiê §6.2; Zapp §6.3; V1-B-04; V3-C-12 |
| Sai | Motorista/fornecedor | WhatsApp | Evolution direta (instância `lalamove`), reserva do canal Zapp | [PARCIAL]: segredos de mensageria ausentes; ainda sem envio registrado | Zapp §6.4; dossiê §3.7, §6.2 |
| Sai/Entra | API Lalamove v3 | cotação, pedido, status, webhooks | rotinas no servidor | [CONSTRUÍDO] exercitado: 50 pedidos de 29/07 a 27/08/2026, 8 concluídos (`COMPLETED`) | dossiê §6.1; V2 conferido |
| Entra | Banco externo `doufsxqlfjyuvxuezpln` | fornecedores e filiais | leitura direta de banco | [PARCIAL] | dossiê §6.2 |
| Sai | Bitrix24 | deals (não o SPA 1690) | `bitrix24-sync` | [PARCIAL], sem credenciais | dossiê §6.2 |

**Situação real hoje:**
- Exercitado: 50 pedidos de 29/07 a 27/08/2026, 8 concluídos. Se eram de teste está NÃO VERIFICADO: a tabela não tem marca de teste (dossiê resumo, §6.1; V2 conferido).
- Webhook recebeu 1 evento válido, 214 sem assinatura e 223 com assinatura inválida; causa NÃO VERIFICADA (dossiê §4.7, §8).
- 1.497 alertas gerados; o envio está desligado nas configurações de alerta (dossiê §3.1, §3.7).
- Em implantação: as corridas ainda rodam no Bitrix24 (SPA 1690) + 8 fluxos n8n de março/2026, 7 sem autenticação (dossiê resumo, §6.2).
- Credenciais vazadas no histórico do repo público; rotação NÃO VERIFICADA (dossiê §1, §8).

**Divergências entre o desenho-alvo e o código:**
- O Loggi Flow V2 tem integração Lalamove própria; as duas não se falam (dossiê §8; V2-OP-15).
- IA: 1 função chama a IA direto, sem o Fator X (V4-08).
- WhatsApp cai na Evolution direta porque o Zapp não tem a API de integração: o canal chama uma rota que o Zapp não tem (`zapp.ts:289`) (Zapp §6.3; V1-B-04).
- Ponte Bitrix24 sincroniza deals, não o SPA 1690 que a operação usa (bug B21) (dossiê §6.2).
- A corrida não guarda quem pediu, departamento nem centro de custo; não dá para ratear custo por pedido (dossiê §3.2, §8).
- Regra "quando usar Lalamove × transportadora" não existe (pergunta Q59 aberta) (dossiê §7).

**Top lacunas para cumprir o papel:**
1. Receber `corrida.solicitada` do Loggi e devolver status ao Loggi e ao Champions (LA-01, LA-06) (dossiê §8).
2. Ligar a operação de corridas no sistema: credenciais e webhook com assinatura válida (dossiê §8).
3. Enviar avisos pelo Zapp (depende da API do lado do Zapp) (dossiê §6.2).
4. Registrar solicitante, pedido e centro de custo em cada corrida (dossiê §8).
5. Desligar `bitrix24-sync` e os fluxos n8n (LA-10) depois da migração (dossiê §8).
6. Decidir a regra de uso (região, valor máximo sem aprovação — Q59) (dossiê §7).
7. Conferir e completar as regras de corrida do plano: cancelar só até 5 min; trocar motorista só com motivo; cotação vencida volta o cartão à preparação; motorista com menos de 70 corridas precisa de aprovação. O que o código já cobre: NÃO VERIFICADO (V5-46).

---

## 4. Financeiro

### Promo Finance V2

**Dossiê completo:** [sistemas/Promo_Finance_V2.md](sistemas/Promo_Finance_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12). Analisa o crédito do cliente na 1ª venda, emite boleto e NF, cobra atrasados, é o único que paga fornecedor (plano-D1, decidido pelo dono em 25/11: o Finance paga, o Supply só pede; V5-01), cuida de contas a pagar e a receber, conciliação, fluxo de caixa, DRE e centro de custo, e paga a comissão apurada pelo Champions (plano-D10) (dossiê §2). Pela regra de 06/12, recebe do Promo Champions V2.1 e devolve status a ele.

**O que ele NÃO faz (fronteiras):**
- Dono do pedido → Promo Champions V2.1 (dossiê §2).
- Cotação e ordem de compra → Promo Supply V2 (dossiê §2).
- Frete → Loggi Flow V2 / Lalamove V2 (dossiê §2).
- Estoque → Estoki V2 (dossiê §2).
- Folha → Departamento Pessoal V3 (dossiê §2).

**Quem usa:** Departamento Financeiro e Controladoria; papéis `admin`, `financeiro`, `operacional`, `visualizador`, `contador` (contador externo por token) (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://app.promo-finance.com` (Vercel `promo-finance-v2`) |
| Repositório | `adm01-debug/Promo_Finance_V2`, main `1a48b2d38` de 04/12/2026 |
| Supabase | `bwwbeyolnnzppeuhgkcd` |
| Departamento dono | Financeiro e Controladoria |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Análise de crédito 1ª venda | Recebe pedido do Champions, mostra alertas do CNPJá, decide limite e parcelas, devolve a decisão | Recebimento [CONSTRUÍDO] — exercitado em teste: 160 pedidos de análise de teste de 01 a 06/12 (66 com marca E2E, os outros sem cliente). Decisão e devolução ao Champions [CONSTRUÍDO, SEM TESTE]: nenhuma análise decidida nem devolvida até 06/12 (`credito-analise/index.ts:32-33`) (V2-OP-01) |
| Contas a receber | Cadastro, baixa (inclusive automática pelo extrato), etapa de cobrança | [PARCIAL]: falta nascer do pedido do Champions (FI-21; em andamento nas PRs #770/#1079, ver Entradas) (dossiê §3.2) |
| Boleto / PIX (Asaas) | Emissão e 30 ações via Asaas | [CONSTRUÍDO, SEM TESTE]: código aponta para a API de **produção** do Asaas (`https://api.asaas.com/v3`, `asaas-proxy/index.ts:44`), atrás do interruptor `INTEGRACOES_DESATIVADAS` e da chave `ASAAS_API_KEY` (`:166-171`); nunca configurado (0 configurações, 0 cobranças). Não é "sandbox". Ligar exige a chave do dono e um teste com 1 boleto real (V2-OP-06) |
| NF-e de saída | Telas de emissão | **Desligada** no Finance V2: a tela mostra "Emissão indisponível" (`NovaNFeForm.tsx:219,477`). O simulador antigo (`Math.random`, `src/lib/sefaz-simulator/handlers.ts:28-29`) ficou no código sem tela que o chame — remover. A NF real sai do Painel Financeiro da VPS (n8n + Bling; ficha na seção 9) (V2-OP-05) |
| NF-e de entrada (SEFAZ) | Puxa notas recebidas e manifesta | [PARCIAL]: sem certificado cadastrado (dossiê §3.2) |
| Cobrança (régua) | Régua diária por WhatsApp e e-mail, acordos, protesto | [PARCIAL]: rotina diária pronta; a auditoria de 17/11 achou escrita em colunas que não existem no banco (correção NÃO VERIFICADA) (dossiê §3.2, §3.4) |
| Contas a pagar + alçada | Cadastro, recorrentes, vencidas; aprovação obrigatória acima de R$ 5.000 | Contas a pagar [PARCIAL] (dossiê §3.2). Alçada [CONSTRUÍDO]: 3 faixas ativas (a partir de R$ 5 mil, R$ 50 mil e R$ 999.999), todas com 1 aprovador que não pode ser quem lançou; exercitada: 10 pedidos de aprovação (2 aprovados, 2 rejeitados, 6 pendentes) (V2-OP-07; migration `20261130150000_fecha_autoaprovacao_solicitacoes_aprovacao.sql:206-237`) |
| Conciliação bancária | Importa OFX, sugestões por IA, Open Finance em sandbox | [PARCIAL] (dossiê §3.2) |
| DRE, balanço, centro de custo, fluxo de caixa | Demonstrativos por competência, 8 centros de custo | [PARCIAL] (dossiê §3.2) |
| Compras (módulo próprio) | Pedidos de compra com aprovação | [PARCIAL], concorre com o Supply (dossiê §3.2, §8.2) |
| Tributário / Reforma / SPED (Tributus) | ~40 telas: simulação de regime, ICMS-ST, SPED, DARF | [PARCIAL] (dossiê §3.2; ver ficha Tributus) |
| Comissão de vendedor | — | [A CONSTRUIR] (plano-D10) (dossiê §3.2) |
| Administração (SSO, SCIM, auditoria, IA, saúde) | Acesso corporativo, copilotos, observabilidade | [PARCIAL]/[CONSTRUÍDO] por tela (dossiê §3.1, §3.3) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Champions V2.1 | `credito.solicitado` | outbox do Champions → rotina `credito-solicitacao` (assinada) | [CONSTRUÍDO] — exercitado em teste: 160 pedidos de análise de teste (01–06/12) | dossiê §6; Champions §6.2; V2-OP-01 |
| Sai | Promo Champions V2.1 | `credito.decidido` (limite, parcelas) | `credito-analise` → `receive-credit-decision` | [CONSTRUÍDO, SEM TESTE] — nenhuma decisão tomada nem devolvida até 06/12 (0 `decidido_em`, 0 `callback_em`) | dossiê §6; Champions §6.2; V2-OP-01 |
| Entra | Promo Champions V2.1 | `pedido.formalizado`, `comissao.apurada` | evento (planejado) | [A CONSTRUIR] na `main`. Em andamento: PRs abertas Champions #1079 ("venda aprovada vai para o Promo Finance") e Finance #770 ("recebe venda aprovada do Promo Champions"), conferidas em 06/12 (`gh pr view`: OPEN, sem rascunho, sem conflito): venda aprovada → `contas_receber` pela fila `sales_outbox`. O banco do Finance ainda não tem a coluna `origem` que esse código usa | dossiê §6 (FI-21, plano-D10); V2-OP-16 |
| Entra/Sai | Promo Supply V2 | `pagamento.solicitado` / `pagamento.efetuado` | evento (planejado) | [A CONSTRUIR] | dossiê §6 (FI-10/14) |
| Entra | Loggi Flow V2 | pedido de NF e de pagamento de frete | evento (planejado) | [A CONSTRUIR] (lado Loggi) | Loggi §6.3 |
| Sai/Entra | Asaas | boleto, PIX, webhook | rotina no servidor (`asaas-proxy`) | [CONSTRUÍDO, SEM TESTE] (API de produção do Asaas, nunca configurada) | dossiê §6; V2-OP-06 |
| Sai/Entra | Bling v3 | NF, pedidos, contas | rotina no servidor (`bling-proxy`, `bling-webhook`) | [CONSTRUÍDO, SEM TESTE] (nunca exercitado) | dossiê §6 |
| Entra | SEFAZ | NF-e recebidas | rotina a cada 15 min | [PARCIAL] (sem certificado) | dossiê §6 |
| Sai/Entra | Bitrix24 | anomalias, tributário, SPED, perfil | 6 rotinas | [CONSTRUÍDO, SEM TESTE] (nunca exercitado; a desligar com o Bitrix24) | dossiê §3.3, §6 |
| Sai | Cliente | cobrança por WhatsApp | Evolution direta | NÃO VERIFICADO (o envio não aparece no código; o Finance só recebe WhatsApp pelo `whatsapp-webhook`, V4-09) | dossiê §3.2, §6 |

**Situação real hoje:**
- Banco em implantação: 1 empresa, ~10 clientes, ~20 contas a pagar, ~20 a receber, 6 boletos, 5 NFs (dossiê §1). Análise de crédito: 160 pedidos de análise de teste vindos do Champions (01–06/12), nenhum decidido (V2-OP-01). A contagem antiga "~120 análises em produção" estava errada.
- O sistema financeiro que a empresa usa é outro: o Painel Financeiro da VPS (~5.256 parcelas, ~3.281 vendas, ~1.278 NFs), com n8n + Bling (dossiê §1; ficha na seção 9).
- IA: 18 funções chamam a IA direto, nenhuma pelo Fator X (contagem de 06/12, V4-08).
- 273 tabelas, 114 rotinas no servidor, 43 agendamentos ativos (dossiê §1).
- Banco desalinhado do código: 188 de 272 tabelas com colunas divergentes; 39 escritas em coluna inexistente (17/11; correção NÃO VERIFICADA) (dossiê §3.4).

**Divergências entre o desenho-alvo e o código:**
- Tabela própria de `clientes` e `fornecedores` em vez de ler do Singu (dossiê §3.1, §3.4).
- Módulo Compras próprio concorre com o Supply (dossiê §8.2).
- Alçada de pagamento em dois lugares (Finance R$ 5.000 × Supply sem regras) (dossiê §8.2). Pela decisão plano-D1 (25/11), a alçada fica no Finance, que paga; o Supply só pede (V5-01).
- WhatsApp de cobrança direto na Evolution, sem Zapp (dossiê §6).
- 6 rotinas ainda escrevendo no Bitrix24 (dossiê §3.3).
- Código do simulador de NF (tela já desligada) continua no repositório: remover (V2-OP-05, V2-OP-15).
- O título a receber liga ao pedido só pelo `bitrix_deal_id` (nenhuma coluna de pedido do Champions); empresa emissora, conta bancária, centro de custo e plano de contas do título não têm dono definido na Parte 2 (V4-07, V4-11).
- Lê o CRM antigo "Gestão de Clientes" (`pgxfvjmuubtbowutlide`) (dossiê §6).

**Top lacunas para cumprir o papel:**
1. Substituir o Painel Financeiro da VPS (onda 4 da Parte 9). Antes, absorver as regras dele (plano-D30): aprovação de pedido pelo Financeiro, alteração de valor, liquidação e prorrogação de parcela, unificação de pedidos irmãos, NF ligada a vários pedidos, NF de simples remessa ao aprovar o frete (lista no plano 16 §11.2). Na troca, migrar só os títulos em aberto (plano-D31) e manter o banco antigo como arquivo de leitura (plano-D23) (V5-08; dossiê §8.1, FI-43..53).
2. Conta a receber nascendo de `pedido.formalizado` do Champions (FI-21) — em andamento nas PRs abertas #1079 (Champions) e #770 (Finance); falta a coluna `origem` no banco (dossiê §8.1; V2-OP-16).
3. NF real (Bling, emissor único, evento `nf.autorizada`) e boleto real (Asaas/banco) (FI-33/35/37, FI-24) (dossiê §8.1).
4. Pagamento a fornecedor pedido pelo Supply, com aviso de volta (FI-10..14) (dossiê §8.1).
5. Comissão vinda do Champions (plano-D10) (dossiê §8.1).
6. Corrigir o desalinhamento do banco antes de usar cobrança e Asaas (dossiê §8.2).
7. Ler clientes do Singu e cobrar pelo Zapp (decisão de 06/12; dossiê §6).

---

### Tributus

**Dossiê completo:** [sistemas/Tributus.md](sistemas/Tributus.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12). Planejamento e apuração tributária da empresa (não do pedido): simula Simples × Presumido × Real, recomenda regime, aponta economia legal de imposto, projeta a Reforma Tributária; no Finance ganhou apuração (ICMS-ST, PIS/COFINS, IRPJ/CSLL, DARF, SPED) (dossiê §2). **Não é sistema separado:** vive dentro do Promo Finance V2, nas rotas `/tributario/*` (dossiê aviso inicial).

**O que ele NÃO faz (fronteiras):**
- Emitir NF de venda → Financeiro/Bling (dossiê §2).
- Calcular imposto item a item no orçamento → Promo Gifts V4; NÃO VERIFICADO se o Gifts consulta este motor (dossiê §2).

**Quem usa:** Financeiro/Fiscal, o dono e o contador (dossiê §1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | dentro de `https://app.promo-finance.com`, rotas `/tributario/*` (URL do Finance, dossiê Promo Finance §1) |
| Repositório | não existe próprio; código em `adm01-debug/Promo_Finance_V2` |
| Supabase | `bwwbeyolnnzppeuhgkcd` (o do Finance) |
| Departamento dono | Financeiro / Fiscal |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Simulação e recomendação de regime | Simples, Presumido, Real e recomendação | [PARCIAL]: cálculo duplicado (navegador × servidor); rotinas `simular-*` não são chamadas pela tela (dossiê §5) |
| Apuração (ICMS-ST, IPI/ISS, PIS/COFINS, IRPJ/CSLL, DARF, retenções) | Telas de cálculo e guias | [CONSTRUÍDO, SEM TESTE] no código; uso NÃO VERIFICADO (dossiê §4) |
| SPED, PER/DCOMP, fechamento mensal | Arquivos e fechamento | [CONSTRUÍDO, SEM TESTE] no código; uso NÃO VERIFICADO (dossiê §4) |
| NF-e recebidas / SEFAZ | Notas de entrada e certificados | [CONSTRUÍDO, SEM TESTE] no código; uso NÃO VERIFICADO (dossiê §4) |
| Reforma Tributária (IBS/CBS, split payment) | Projeção 2026-2033 | [CONSTRUÍDO, SEM TESTE] no código; uso NÃO VERIFICADO (dossiê §4) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Bitrix24 | dado tributário | `enviar-bitrix24-tributario` | [CONSTRUÍDO, SEM TESTE]; o que envia: NÃO VERIFICADO | dossiê §5 |
| Entra | CNPJá | dados do CNPJ | `cnpja-lookup` | [CONSTRUÍDO, SEM TESTE] no código | dossiê §4 |

**Situação real hoje:**
- Sem repositório, sem pasta no servidor; só o módulo no Finance (dossiê §1).
- O código "10/10 completo" de abril/2026 no Claude.ai não é o do Finance; não há prova de importação (dossiê §5).

**Divergências entre o desenho-alvo e o código:**
- Ainda envia dados ao Bitrix24, que será aposentado (dossiê §5).
- Nasceu planejado para o banco do Zapp; acabou no do Finance (dossiê §3).

**Top lacunas para cumprir o papel:**
1. Uma fonte única de cálculo (hoje duplicado) (dossiê §5).
2. Desligar o envio ao Bitrix24 (dossiê §5).
3. Exercitar a apuração de ponta a ponta com um mês de teste (exercício registrado: NÃO VERIFICADO) (dossiê §4).

---

## 5. Pessoas e Gestão

### Departamento Pessoal V3

**Dossiê completo:** [sistemas/Departamento_Pessoal_V3.md](sistemas/Departamento_Pessoal_V3.md)

**Papel (desenho-alvo do dono):** dono de colaboradores e cargos. É a fonte única de pessoas (colaborador, cargo, departamento, centro de custo, local, time) e de tudo o que é trabalhista: admissão, ponto, férias, folha, benefícios, SST (saúde e segurança do trabalho), eSocial e desligamento. Visão V2, Sentinela V2 e Task Gifts V2 devem conversar com ele. Absorveu, no papel, o People Hub V2 e o My Place V2 (dossiê §1): pela decisão plano-D26/RN-31, os dois entram no DP V3 sem perder função e só são desligados depois de 100% de paridade conferida (V5-43).

**O que ele NÃO faz (fronteiras):**
- Não é a contabilidade: calcula a folha, mas o fechamento oficial e as guias são do escritório contábil externo (dossiê §2).
- Não é o financeiro: o Promo Finance V2 recebe o total da folha digitado ou por CSV (dossiê §2; `Promo_Finance_V2/.../FolhaTab.tsx:47-61`).
- Não é o relógio de ponto legal: o registro oficial continua no AtecSoft/Henry; o DP só lê as batidas (dossiê §2).
- Não é login único (SSO) dos outros sistemas: cada sistema tem o próprio login (dossiê §6.2).
- Não é o catálogo comercial de brindes: `/promo-brindes` é só brinde interno (kit de onboarding e premiação) (dossiê §3.1).

**Quem usa:** papéis admin (6), rh (1), gestor (1), user/colaborador (2); supervisor e coordenador existem sem usuário (dados de 17/11, dossiê §5). Departamento que atende: Departamento Pessoal e RH.

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://departamento-pessoal-v3.vercel.app (HTTP 200 em 06/12) |
| Repositório | `adm01-debug/Departamento_Pessoal_V3` (público) |
| Supabase | `frjbfeamybqsejlvmqbl` |
| Departamento dono | Departamento Pessoal e RH (LEIA-ME do servidor, citado no dossiê People Hub §1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Painéis e indicadores | Painel do RH, painel executivo, turnover/absenteísmo/headcount | [PARCIAL] |
| Cadastro de colaboradores | Ficha com 149 campos | [PARCIAL] (16 colaboradores) |
| Estrutura da empresa | Empresas, departamentos, cargos com CBO, plano de cargos e salários, centros de custo, locais, times, organograma | [PARCIAL] (estrutura de demonstração; dossiê §3.5) |
| Recrutamento | Vagas e funil Triagem → Entrevista → Teste → Proposta → Contratado | [PARCIAL] |
| Admissão | Kanban em 10 etapas, portal público do candidato, contrato assinado por link | [PARCIAL] (8 admissões) |
| Onboarding | Trilhas de integração e kit de brindes | [PARCIAL] |
| Ponto | Registro, quiosque, importação AFDT (arquivo do relógio), espelho assinado, divergências | [PARCIAL] (1 batida, 121 registros) |
| Tempo e ausências | Banco de horas, hora extra, faltas, afastamentos, férias, escalas, feriados | [PARCIAL] (15 férias) |
| Folha e remuneração | Cálculo, fechamento, holerites, rubricas, provisões, 13º, rescisão | [PARCIAL] (4 folhas, 0 holerites; 2 motores de INSS divergentes) |
| Benefícios e despesas | VT, VA, saúde, seguro, convênios, pensões, reembolsos | [PARCIAL] |
| Governo e bancos | eSocial, FGTS Digital, DCTFWeb, guias, CNAB e PIX em lote | [PARCIAL] (simulados) |
| Desenvolvimento | Avaliação, metas/OKR, feedback 360, PDI, 9-box, treinamentos, clima | [PARCIAL] (9-box de prévia usa mock) |
| Vida funcional | Movimentações, medidas disciplinares, premiações, sindicatos | [PARCIAL] |
| Desligamento | 10 etapas, 13 status, homologação rh → financeiro → jurídico → colaborador | [PARCIAL] (2 desligamentos) |
| Documentos e compliance | Assinatura eletrônica, gerador de documentos, LGPD, canal de ética, auditoria | [PARCIAL] |
| SST | EPIs, exames, ASO, CAT, clínicas, extintores, regimento | [PARCIAL] |
| Portal do colaborador (`/portal`) | Férias, holerite, ponto, documentos, pesquisas | [PARCIAL] |
| Assistente de IA | Chat sobre RH (DeepSeek Flash) | [PARCIAL] (sem chave responde "não configurado") |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Bitrix24 | Departamentos, usuários, cargos | edge function (rotina no servidor) `sincronizar-bitrix` | [CONSTRUÍDO, SEM TESTE] (nunca executado: sem configuração nem registro de execução) | §3.5-E, §6.1 |
| Entra | Relógio Henry / AtecSoft | Batidas de ponto | coletor Windows → `ingest-ponto-rep` | [PARCIAL]: 61 de 120 etapas do plano; nenhum lote recebido ainda | §6.1, §8 |
| Entra | Arquivos AFDT/ACJEF/AEJ | Batidas | upload manual (`parse-afdt`) | [PARCIAL] | §6.1 |
| Entra | Candidato | Documentos de admissão | portal público `/contratacao` | [PARCIAL] | §6.1 |
| Entra | BrasilAPI / ViaCEP | CEP e CNPJ | HTTP | [CONSTRUÍDO] | §6.1 |
| Entra | Qualquer sistema | Evento genérico | `webhook` com HMAC (assinatura de segurança) | [PARCIAL] sem emissor conhecido | §6.1 |
| Sai | Qualquer sistema assinante | `colaborador.criado` e outros eventos | `disparo-webhooks` | [PARCIAL]: falta o gatilho que chama a função e os assinantes | §6.2 |
| Sai | Sentinela V2 | Colaborador, cargo, departamento, gestor, admissão/desligamento | leitura direta do banco (view `vw_colaboradores_completo`) feita pelo Sentinela, cópia total para `colaboradores_espelho` com a chave de administrador do DP (`DP_SERVICE_KEY`) | [PARCIAL]: código desde 06/12 (PR #546; colunas corrigidas na #547); falta o agendamento | dossiê Sentinela §6; V4-03; `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41` |
| Sai | Fator X V2 | Colaborador e cargo | rotina de espelho | [A CONSTRUIR] | §2; `Fator_X_V2/AGENTS.md:122-126` |
| Sai | Promo Finance V2 | Total da folha | — (hoje digitação/CSV) | [A CONSTRUIR] | §2 |
| Sai | Colaboradores | Mensagens e holerites por WhatsApp | Evolution API direta (`whatsapp-send`, `distribuir-holerites`; envio em `_shared/outboundDelivery.ts:143`) | [CONSTRUÍDO] 32 mensagens registradas | §3.2, §6.3; V4-09 |
| Sai | Candidatos / RH | E-mails de admissão, alertas, relatórios | Resend | [PARCIAL] | §6.3 |
| Sai | Governo (eSocial, FGTS, DCTFWeb) e bancos (CNAB, PIX) | Eventos e pagamentos | edge functions | [PARCIAL] simulados | §6.3 |
| Sai | Contabilidade externa | Mensagens; layouts Domínio/Rubi | canal `/contabilidade/canal`; exportação | [PARCIAL] canal / [A CONSTRUIR] exportação | §2, §6.3 |

**Situação real hoje:**
- Banco em implantação (01/12): 1 empresa real, 16 colaboradores, 1 batida, 121 registros de ponto, 4 folhas, 0 holerites. No ar; a operação real da empresa ainda não entrou (§1).
- Departamentos (11) e cargos (14) são de demonstração, criados em 27/07; Comercial aparece sob Marketing e nenhum cargo tem departamento (§3.5-B). A estrutura-alvo são os 23 departamentos da taxonomia 2026 (Parte 4); o Bitrix tem 27 hoje (V3-C-05).
- Placar de telas (16/08): 0 completas, 74 parciais, 31 sugeridas, 4 mortas (§3.1). Estado declarado "~80% pronto" (§1).
- 71 edge functions publicadas em 01/12; workflow de publicação vermelho depois disso (deploy NÃO VERIFICADO) (§3.2).
- `main` com 5 alertas de falha abertos (CI, segurança, migrations, inventário, edge functions) (§1).
- MFA quase não ativado: 9 usuários rh/admin, 1 com TOTP (§5).

**Divergências entre o desenho-alvo e o código:**
- O dono quer o DP como fonte única de pessoas; não há SSO, API de leitura nem webhook com assinante (§6.2). "Nenhum sistema consome o DP" deixou de ser verdade em 06/12: o Sentinela lê o DP por espelho (`colaboradores_espelho`, PR #546), mas usando a chave de administrador do DP em vez de credencial só de leitura (V4-03).
- Identidade e acesso: cada sistema tem login e papéis próprios. O DP deve ser dono de *quem é a pessoa* e *se está ativa*; desligamento no DP deve bloquear o login em todos os sistemas — [A CONSTRUIR] (V4-12).
- A IA (5 funções, 4 delas pelo módulo comum `_shared/aiProvider`) não passa pelo Fator X (contagem de 06/12, V4-08).
- Task Gifts (`departments` própria), Sentinela (`employees` própria) e Visão (`registered_persons`) mantêm cadastros paralelos de pessoas (§6.2; dossiê Visão §2).
- O Fator X lê colaboradores de um projeto de RH antigo (`hncgwjbzdajfdztqgefe`), não do DP V3 (dossiê Fator X §6.1).
- WhatsApp sai direto pela Evolution API, sem passar pelo Zapp Web V2 (`_shared/outboundDelivery.ts:143`) (§3.2; dossiê Zapp §6.4; V4-09).
- O caminho previsto para importar a estrutura real é o sync do Bitrix24, que será aposentado (§3.5-E).
- Recrutamento duplicado com o Match; premiação sobreposta a Task Gifts e Champions (§7; dossiê Match §8).
- Alertas da folha saem pelo Slack (comunicação interna fora do Zapp) (§3.2).

**Top lacunas para cumprir o papel:**
1. Carregar os 23 departamentos da taxonomia 2026 (Parte 4), marcando quais dos 27 departamentos do Bitrix viram cada um (os 11 atuais são de demonstração), os cargos do PCS 2026 e os colaboradores reais de Rio Verde e São Paulo (§3.5-A, §8; V3-C-05).
2. Criar a porta de saída para os outros sistemas: API de leitura de pessoas (o People Hub tinha uma) ou webhooks com assinantes, com credencial só de leitura no lugar da chave de administrador que o Sentinela usa (§6.2; dossiê People Hub §8; V4-03).
3. Revogar acessos nos outros sistemas ao desligar alguém: desligamento no DP → bloqueio do login em todos — [A CONSTRUIR] (§4, §8; V4-12).
4. Ligar o ponto automático do Henry/AtecSoft: 61 de 120 etapas, 0 lotes recebidos (§8).
5. Mandar o WhatsApp pelo Zapp Web V2 em vez da Evolution direta (§6.3).
6. Enviar o total da folha ao Promo Finance V2 sem digitação (§2).
7. Tirar a `main` do vermelho e trocar eSocial, FGTS, CNAB e PIX de simulado para real (§8).

---

### Visão V2

**Dossiê completo:** [sistemas/Visao_V2.md](sistemas/Visao_V2.md)

**Papel (desenho-alvo do dono):** interage com o Departamento Pessoal V3 (DD-03: deve ler os colaboradores do DP; **hoje não lê** — V3-C-08). Pelo código, é a central de videomonitoramento com IA das sedes (câmeras, rosto, placa, EPI, alarmes, gravações), com um módulo "Gestão" que mede presença, jornada e fluxo dos colaboradores pelas câmeras (dossiê §2). **Não é** painel de diretoria com indicadores de todos os sistemas: nenhuma linha de código lê outro sistema (dossiê, aviso inicial).

**O que ele NÃO faz (fronteiras):**
- Não é BI da diretoria: não lê pedidos, vendas, financeiro, compras, estoque nem entregas (§2).
- Não é cadastro de colaboradores: pessoas são digitadas à mão em `/people` (isso é do DP V3) (§2).
- Não emite ponto nem folha: mede presença por câmera, o ponto é do DP V3 (§2).
- Não participa do fluxo pedido → entrega (§7).
- "Metas & KPIs" daqui são de comportamento por câmera, não metas de venda (essas são do Champions) (§2).

**Quem usa:** papéis do app viewer, operator, manager, admin; pelo desenho, dono/diretoria e portaria/segurança. Banco em implantação: 1 perfil e 2 papéis cadastrados (16/08) (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://visao-v2-juca1.vercel.app e https://visao-v2-kappa.vercel.app |
| Repositório | `adm01-debug/Visao_V2` (público) |
| Supabase | `pmzxbffnbenkmzpnbehb` (o antigo `fsisdfdwlbfeadwfqpir` está desativado) |
| Departamento dono | "(a preencher)" no servidor; na prática Segurança/Gestão — NÃO VERIFICADO (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Câmeras e frota | Cadastro ONVIF/RTSP com assistente, status, saúde da frota, NVRs, agentes locais | [CONSTRUÍDO] cadastro; [PARCIAL] NVRs e agentes (tabelas vazias) |
| Ao vivo | Monitor por câmera, mosaicos, saúde do stream, consumo de banda | [PARCIAL] depende do servidor de vídeo MediaMTX |
| Alertas e eventos | Lista, linha do tempo, reconhecer/resolver, fora de área, noturnos, pânico | [CONSTRUÍDO] |
| Regras e alarmes | Regras gatilho → ação, esquemas de alarme, modo teste, agendamentos | [PARCIAL] |
| Gravações | Gravações, playback multicâmera, download do NVR, timelapse | [PARCIAL] 0 mídia armazenada |
| Pessoas e reconhecimento facial | Cadastro com foto, listas (funcionário, visitante...), busca e logs | [CONSTRUÍDO] 12 pessoas digitadas no Visão; [PARCIAL] facial ao vivo |
| Placas (leitura automática) | Veículos cadastrados e histórico | [CONSTRUÍDO] histórico; [PARCIAL] grava placa aleatória se a IA falha |
| EPI e comportamento | Falta de EPI por zona, comportamento suspeito | [CONSTRUÍDO] EPI com dado de demonstração; [PARCIAL] comportamento com mock |
| Gestão de colaboradores por câmera | Jornada por zona, fluxo entre zonas, produtividade, metas comportamentais | [CONSTRUÍDO] jornada e fluxo (desde 02/12); [PARCIAL] produtividade sempre vazia e metas com 8 colaboradores fictícios |
| Zonas, mapa de calor, planta baixa | Áreas na imagem, calor, câmeras na planta | [CONSTRUÍDO] zonas e planta; [PARCIAL] mapa de calor com pontos aleatórios |
| Relatórios | Relatórios, semanal, analytics | [CONSTRUÍDO] relatórios; [PARCIAL] analytics com números sorteados |
| Evidência | Prova selada (cadeia de custódia), atestado de trajetória | [CONSTRUÍDO] registro; [PARCIAL] atestado |
| Notificações | Telegram, e-mail, WhatsApp, webhook | [PARCIAL] sem credencial em produção |
| Administração e API | Usuários, operação do banco, manutenção, API pública | [CONSTRUÍDO] usuários/operação; [PARCIAL] API pública sem consumidor |
| Público | Landing, página de preços (Free/Pro/Enterprise), docs da API | [PARCIAL] sem pagamento |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Câmeras IP / NVR das sedes | Vídeo RTSP, eventos ONVIF, gravações Dahua | MediaMTX na VPS + edge functions + agente local | [PARCIAL] 0 mídia armazenada | §6 Entradas |
| Entra | Usuário | Pessoas com foto, placas, zonas | digitação nas telas | [CONSTRUÍDO] | §6 Entradas |
| Entra | Departamento Pessoal V3 | Colaboradores, cargos, departamentos | — | [A CONSTRUIR] (DD-03; Parte 9, onda 5). Hoje não lê: busca no código sem resultado | §6 Entradas; V3-C-08 |
| Entra | Champions, Gifts, Finance, Supply, Singu, Zapp, Bitrix24, n8n | Indicadores | — | — (não existe; depende da decisão do dono, lacuna 1) | §6 Entradas |
| Sai | Gestores | Alertas, relatório de jornada | Telegram | [PARCIAL] sem credencial | §6 Saídas |
| Sai | Gestores | Alertas | E-mail Resend | [PARCIAL] sem credencial | §6 Saídas |
| Sai | Gestores | Alertas | WhatsApp padrão Evolution, direto (não via Zapp) | [CONSTRUÍDO, SEM TESTE]: código pronto (`send-alert-notification/index.ts:228`), sem credencial em produção | §6 Saídas; V4-09 |
| Sai | Qualquer sistema | `alert.created` | webhook com HMAC | [CONSTRUÍDO, SEM TESTE] (`send-alert-notification/index.ts:251-308`) | §6 Saídas |
| Sai | Central de monitoramento 24h | Alarmes | protocolo SIA/Contact ID | [CONSTRUÍDO, SEM TESTE], desligado (`monitoring-center-dispatch`) | §6 Saídas |
| Sai | Terceiros | Câmeras, eventos, alertas | API pública v1 | [PARCIAL] documentação aponta para host antigo | §6 Saídas |

**Situação real hoje:**
- Maturidade medida pelo próprio repositório: 20,7% (55 de 266 itens) (§1).
- Até 02/12 um seed reinseria câmeras falsas sem parar: 87.433 câmeras e cerca de 24 mil alertas falsos, limpos na PR #268. Ficaram 19 câmeras e 993 alertas (§3, §3.3).
- 0 de 10 buckets (pastas de arquivos) com objeto: nenhuma gravação real guardada (§8).
- Credenciais de Telegram e Resend ausentes em produção; WhatsApp sem configuração (§8).
- 397 migrations no repositório × 3 registradas no banco (16/08); 31,5% dos arquivos de `src/` inalcançáveis (§8).
- Produto desenhado como SaaS multiempresa com planos pagos, não como sistema interno (§1).

**Divergências entre o desenho-alvo e o código:**
- O dono quer o Visão conversando com o DP V3; o código tem cadastro próprio de pessoas (`registered_persons`, cargo e departamento em texto livre) e nenhuma ligação com o DP, nem plano escrito no repositório (o plano está na Parte 9, onda 5) (§2, §8).
- A pasta "Gestão" do servidor (organograma, processos, metas) foi posta dentro do Visão, mas o produto não trata nada disso (§8).
- Alertas saem por Telegram, e-mail e WhatsApp direto na Evolution, fora do Zapp Web V2 (§6 Saídas).
- Presença e jornada por câmera sobrepõem o ponto do DP V3 e do Sentinela (§2, §7).
- O Visão **tem IA**: 7 funções (`analyze-image`, `analyze-license-plate`, `compare-faces`, `detect-behavior`, `detect-faces`, `generate-face-encoding`, `process-frame`) chamam a IA pelo módulo comum `_shared/visionProvider` (SiliconFlow ou gateway do Lovable), não pelo Fator X. Trocar esse módulo migra as 7 de uma vez (V4-08; dossiê §6).

**Top lacunas para cumprir o papel:**
1. Decisão do dono: o Visão ganha módulo de gestão com indicadores dos sistemas, ou a pasta Gestão aponta para outro sistema (§8).
2. Receber colaboradores, cargos e departamentos do DP V3 no lugar de `registered_persons` (§8).
3. Pôr as credenciais de produção e mandar alertas pelo Zapp Web V2 (§6, §8).
4. Guardar mídia de verdade (gravações e evidências) (§8).
5. Dar fonte de dados à Produtividade e às Metas & KPIs: a tabela `activity_logs` não existe (§8).
6. Alinhar migrations do repositório com o banco (397 × 3) (§8).

---

### Sentinela V2

**Dossiê completo:** [sistemas/Sentinela_V2.md](sistemas/Sentinela_V2.md)

**Papel (desenho-alvo do dono):** interage com o Departamento Pessoal V3. No código, é o monitoramento de produtividade e conduta dos colaboradores: um agente instalado no PC captura telas, teclas, aplicativos e tempo ocioso, bloqueia USB e gera violações com alerta ao gestor (dossiê §2).

**O que ele NÃO faz (fronteiras):**
- Não monitora os outros sistemas da empresa: as telas de "saúde" olham só para o próprio Sentinela (§2).
- Não é dono do cadastro de colaboradores (DP V3), de clientes e fornecedores (Singu V2) nem de produtos (Promo Gifts V4) (§2).
- Não entra no fluxo orçamento → pedido → entrega (§7).
- Não fala com cliente por WhatsApp (isso é do Zapp Web V2) (§2).

**Quem usa:** gestores e diretoria (admin e supervisor). Na V1, os relatórios iam para Joaquim e Abner. O colaborador monitorado só usa o agente, a página pública de políticas e a ciência/contestação de violações (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://sentinela-v2.vercel.app |
| Repositório | `adm01-debug/Sentinela_V2` (público) |
| Supabase | `jgnmwvzephsozsqmcpzb` (antigos `ybvdtjpyolbnjirjrthe` e `rmiznlzpbwqpbzaiyydw`: não escrever) |
| Departamento dono | "(a preencher)" no servidor; na prática Gestão/Diretoria + TI (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Pessoas | Funcionários (cadastro próprio), equipes, departamentos, organograma | [CONSTRUÍDO] 8 funcionários, 7 equipes; [PARCIAL] departamentos e organograma |
| Agente e coleta | Atividades, capturas de tela, gravação de sessão, visão ao vivo, cópia de arquivos | [PARCIAL] tabelas de coleta vazias; [CONSTRUÍDO] transferências (10) |
| Ponto e jornada | Ponto, presença, folhas de horas, escalas, cerca geográfica (geofence) | [CONSTRUÍDO] 42 pontos, 30 presenças, 5 cercas; [PARCIAL] demais |
| Violações e alertas | Violação → alerta ao gestor → ciência ou contestação do colaborador | [CONSTRUÍDO] 15 violações |
| Regras e dispositivos | Sites/apps/palavras bloqueados, acesso à internet, PCs e celulares pareados | [CONSTRUÍDO] 6 dispositivos; [PARCIAL] 0 regras |
| Segurança avançada | DLP (vazamento de dados), UEBA (risco por comportamento), SIEM, MITRE, forense | [PARCIAL] telas sem dado |
| Relatórios e "IA" | Relatórios, agendados, exportação, análises (regras e estatística, sem modelo de IA: 0 funções com IA, V4-08) | [PARCIAL] |
| Gamificação e projetos | Ranking, pontos, projetos e tarefas | [PARCIAL] pontos = 0 |
| Notificações | Slack, WhatsApp, e-mail, push, webhooks | [CONSTRUÍDO] Slack e WhatsApp; [PARCIAL] resto |
| Sincronização de fontes | Espelhos só de leitura de Singu, DP V3 e Promo Gifts | [PARCIAL]: código e tela prontos (PR #546 e #547, 06/12); falta o agendamento e corrigir a cópia do Singu ([DEFEITO], ver Entradas) |
| Administração e LGPD | Usuários, papéis, políticas de monitoramento, retenção, pedidos do titular, SSO/SCIM | [CONSTRUÍDO] usuários e políticas; [PARCIAL] resto |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Agente no PC do colaborador | Atividade, teclas, prints, gravações, DLP, cópia de arquivo | edge functions `agent-collector` e outras | [PARCIAL] | §6 |
| Entra | Celular do colaborador | Posição e atividade | `mobile-collector`, `check-geofence` | [PARCIAL] 0 logs mobile | §3.2, §6 |
| Entra | Departamento Pessoal V3 | Colaborador, cargo, departamento, gestor, admissão/desligamento | leitura direta de banco (`sync-fonte-externa`, view `vw_colaboradores_completo`) → `colaboradores_espelho`, com a chave de administrador do DP (`DP_SERVICE_KEY`) | [PARCIAL]: colunas corrigidas na PR #547; falta agendamento; não alimenta `employees` | §6; V4-03 |
| Entra | Singu V2 | Empresas (cliente/fornecedor/transportadora) e contatos | leitura direta de banco (`sync-fonte-externa`) → `empresas_espelho`, com a chave de administrador do Singu (`SINGU_SERVICE_KEY`) | [DEFEITO]: a cópia pede colunas que não existem em `companies` do Singu (`name, phone, email, address, city, state`; `sync-fonte-externa/index.ts:142-146` na `main` `dc0f25a79` — a PR #547 corrigiu DP e Gifts, não o Singu); pelo código, a cópia do Singu falha | §6; V4-03 |
| Entra | Promo Gifts V4 | Produtos e técnicas de personalização | leitura direta de banco (`sync-fonte-externa`) → `produtos_espelho`, com a chave de administrador do Gifts (`PROMO_GIFTS_SERVICE_KEY`) | [PARCIAL]: colunas corrigidas na PR #547; uso no Sentinela não definido | §6; V4-03 |
| Entra | Automações internas (Claude/MCP) | Consultas SQL | `mcp-query` | [CONSTRUÍDO] | §6 |
| Sai | Gestores | Alertas de violação, resumo semanal | Slack | [CONSTRUÍDO] 504 eventos até 11/08 | §6 |
| Sai | Gestores | Alertas de violação | WhatsApp por Meta Cloud API ou Evolution, direto (não via Zapp; `send-whatsapp/index.ts:36`) | [CONSTRUÍDO] 483 mensagens até 11/08 | §6; V4-09 |
| Sai | Usuários | Reset de senha, novo dispositivo | E-mail Resend | [PARCIAL] | §6 |
| Sai | Celulares | Notificações | Push Firebase | [PARCIAL] | §6 |
| Sai | SIEM / webhooks | Eventos de segurança | `siem-forwarder`, `send-webhook` | [PARCIAL] 0 cadastrados | §6 |
| Sai | Diretoria (V1) | PDF diário por colaborador | n8n + Gemini + Google Drive + bot do Bitrix24 | [CONSTRUÍDO] (rodou em fev/2026, na V1); hoje NÃO VERIFICADO | §6, §9 |

**Situação real hoje:**
- Banco em implantação: última escrita de negócio em 11/08/2026, 2 usuários, 8 funcionários, 52% das tabelas sem registro (§8).
- 79 rotas, 57 edge functions, 207 tabelas no código, 6 rotinas agendadas ativas (25/11) (§1, §3.3).
- A sincronização com DP, Singu e Gifts entrou no código em 06/12 (commit `b1e900ce4`, PR #546; ajustada na PR #547, commit `dc0f25a79`). Ela copia as tabelas inteiras e foi feita para rodar por rotina agendada, mas o agendamento ainda não existe no repositório. Não pagina: cada consulta traz no máximo 1.000 linhas. Usa a chave de administrador de cada dono (`sync-fonte-externa/index.ts:34-41`). A publicação da #546 falhou em produção e a #547 corrigiu; se a migration está aplicada hoje: NÃO VERIFICADO (§8; V4-03).
- Dashboard com números fixos no código (§3.1, §8).
- Repositório público com segredos ainda no histórico git (§8).

**Divergências entre o desenho-alvo e o código:**
- Segundo cadastro de funcionários (`employees`, cargo e departamento em texto livre) ao lado do espelho do DP, sem ligação entre os dois (§8).
- Segundo ponto/jornada (ponto, presença, escalas, geofence) que também existe no DP V3 (§2, §8).
- WhatsApp por Meta Cloud ou Evolution direto, e alertas internos por Slack, fora do Zapp Web V2 (§6).
- Na V1 a entrega aos gestores passava pelo bot do Bitrix24, que será aposentado (§9).
- Espelha produtos do Promo Gifts sem finalidade definida (§6).
- Os espelhos usam a chave de administrador de cada dono (Singu, DP, Gifts), não uma credencial só de leitura (V4-03).

**Top lacunas para cumprir o papel:**
1. Corrigir a cópia do Singu (colunas que não existem), paginar, agendar a sincronização com credencial só de leitura e ligar `employees` ao espelho do DP V3 (ou substituir) (§8; V4-03).
2. Decidir quem é dono do ponto: DP V3 ou Sentinela (§8).
3. Ao desligar no DP, desativar o agente e o funcionário automaticamente (hoje nada faz isso) (§7).
4. Mandar alertas pelo Zapp Web V2 (§6).
5. Base legal LGPD para monitorar teclas e tela: decisão do dono (§8).
6. Definir o departamento dono (§8).

---

### Task Gifts V2

**Dossiê completo:** [sistemas/Task_Gifts_V2.md](sistemas/Task_Gifts_V2.md)

**Papel (desenho-alvo do dono):** interage com o Departamento Pessoal V3. No código, é uma plataforma de gamificação e engajamento dos colaboradores: XP, moedas, jogos, loja de prêmios, trilhas de aprendizagem, metas, PDI, clima e campanhas de incentivo (dossiê §2). Apesar do nome, **não** é gerenciador de tarefas operacionais (§2).

**O que ele NÃO faz (fronteiras):**
- Não recebe tarefas de nenhum sistema: as portas de entrada foram apagadas no PR #54 (13/11) (§2).
- Não é dono de metas, ranking e comissão de vendedores: isso é do Champions (decisão plano-D24) (§2).
- Não é cadastro mestre de pessoas (é o DP V3), mas mantém cadastro próprio (§2).
- Não é ponto oficial: o "Ponto" daqui dá XP por pontualidade (§2).
- Não paga nem compra prêmios: o resgate termina em "entregue" marcado à mão (§2).
- Não fala com cliente (§2).

**Quem usa:** todo colaborador (employee), gestor de área (manager), administrador (admin). Em implantação: nenhum colaborador em operação ainda (§1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://task-gifts-v2.vercel.app |
| Repositório | `adm01-debug/Task_Gifts_V2` (público) |
| Supabase | `eidsaqymojyuhprobfpn` |
| Departamento dono | "(a preencher)" no servidor; pelo conteúdo, Gestão/RH (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Meu progresso | Painel com XP, nível, moedas, missões do dia, conquistas, estatísticas | [CONSTRUÍDO] |
| Objetivos | Metas/OKR, check-ins 1:1, PDI, mentoria | [CONSTRUÍDO] |
| Ponto gamificado | Check-in/check-out com XP por pontualidade | [CONSTRUÍDO] (não é ponto legal) |
| Aprendizado | Trilhas com módulos e certificado, quiz diário e relâmpago | [CONSTRUÍDO]; [PARCIAL] recursos de IA |
| Jogos e economia | Ligas, duelos, roleta, raspadinha, álbum, bingo, leilão, previsões, chefão, guerra de departamentos | [CONSTRUÍDO] |
| Loja de prêmios | Resgate em moedas com aprovação dupla quando o risco é alto | [CONSTRUÍDO] (1 resgate) |
| Campanhas de vendas | Meta em R$ por vendedor/equipe, resultado por planilha, ranking | [CONSTRUÍDO] manual (5 campanhas) |
| Comunicação e clima | Feed, kudos, anúncios, feedback 360, pesquisas, clima, NR-1, planos de ação | [CONSTRUÍDO]; [PARCIAL] diagnóstico (exige 5 respondentes) |
| Gestão e análise | Painel do gestor, criador de missões, relatórios, BI, painel executivo | [CONSTRUÍDO] painel e missões; [PARCIAL] relatórios/BI/executivo com métrica fictícia |
| Motor de tarefas | Cargo → modelos de tarefa → tarefa pontuada com penalidade por atraso | [PARCIAL] 0 tarefas, sem tela e sem gerador |
| Integrações | Chaves de API e webhooks de saída | [PARCIAL] chaves sem API; webhooks sem emissor |
| Administração e SRE | 22 abas de admin, permissões, auditoria, runbooks, orçamento de erro, postmortems | [CONSTRUÍDO] |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Bitrix24 | Eventos de tarefa para dar XP | `bitrix24-webhook` | — (removido no PR #54; restam 3 tabelas `bitrix24_*` órfãs) | §6.1 |
| Entra | Qualquer sistema (Champions, Gifts, Design, Finance, n8n) | Tarefas, XP, moedas | `external-api` | [PARCIAL]: a porta foi apagada no PR #54; ficaram a tela de chaves e as funções do banco, sem receptor | §6.1 |
| Entra | Planilha de vendas (export humano, provavelmente Champions/Bitrix) | Resultado por vendedor | upload manual CSV/XLSX | [CONSTRUÍDO] manual | §3.4, §6.1 |
| Entra | Departamento Pessoal V3 | Colaboradores, cargos, departamentos | — | [A CONSTRUIR] (Parte 9, onda 5; hoje cadastro próprio) | §6.1 |
| Sai | Qualquer sistema assinante | `task.completed`, `user.level_up` e outros | `webhook-dispatcher` | [PARCIAL]: falta o gatilho e os assinantes | §6.2 |
| Sai | Champions, Finance, DP, Supply | Pontos, prêmios, remuneração variável | — | — (não existe; depende da decisão TG-01) | §6.2 |
| Sai | Colaborador | Notificação no app, push, e-mail de novo aparelho | in-app, Web Push, Resend | [CONSTRUÍDO] in-app; [PARCIAL] push (0 aparelhos) e e-mail | §6.2 |
| Sai | Admin/TI | Alertas de segurança | Slack (opcional) | [PARCIAL] | §6.2 |

**Situação real hoje:**
- Banco: cerca de 8 perfis, 4 departamentos, 0 membros de equipe, 0 tarefas, 1 resgate, 5 campanhas, 0 aparelhos com push (§1).
- Em implantação: a auditoria de 08/2026 registrou que nenhum usuário final tinha entrado ainda (§1).
- IA: 6 funções chamam a IA direto, nenhuma pelo Fator X (contagem de 06/12, V4-08).
- Tamanho: 88 rotas, 22 edge functions, 240 tabelas, 35 rotinas agendadas (§1).
- Plano pós-Bitrix classificou o repositório como "template genérico de gamificação" e reduziu o TG-01 a "não usar"; continuidade é decisão aberta do dono (§2, §8).
- Incidente aberto de credencial exposta (`migrate-helper`); correção sem deploy (§8).

**Divergências entre o desenho-alvo e o código:**
- Cadastro próprio de pessoas, departamentos e cargos; não lê o DP V3 e aceita auto-cadastro aberto (§5, §6.1).
- Campanhas de vendas com meta em R$ e ranking de vendedor sobrepõem o Champions (decisão plano-D24) (§8).
- PDI, 9-box, 360, clima, eNPS, check-in e ponto competem com o DP V3 (§8).
- Trilhas e certificados sobrepõem o Multiplixe V2 (LMS) (§8).
- Restos do Bitrix no banco e no código (tabelas `bitrix24_*`, `createBitrixTaskScore`) (§8).

**Top lacunas para cumprir o papel:**
1. Decisão do dono: continuar ou aposentar o Task Gifts (TG-01) (§8).
2. Se continuar: receber colaboradores, cargos e departamentos do DP V3 e fechar o auto-cadastro (§8).
3. Dar uma fonte de tarefas e uma tela de tarefas ao colaborador (o motor existe sem tela nem gerador) (§8).
4. Tirar as campanhas de vendas daqui ou ligá-las ao Champions (§8).
5. Ligar a loja a Compras/Financeiro para o prêmio não ser comprado por fora (§8).
6. Corrigir painéis com métrica fictícia (§8).

---

### Match (ATS de recrutamento)

**Dossiê completo:** [sistemas/Match.md](sistemas/Match.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** ATS (sistema de recrutamento e seleção) do RH. Cobre vaga, candidatura, triagem por IA, funil de 12 etapas, provas, 14 avaliações comportamentais, "Deu Match" cultural, entrevistas e proposta com assinatura eletrônica. Termina quando o candidato vira `contratado` (§2).

**O que ele NÃO faz (fronteiras):** a admissão (documentos, contrato, eSocial, cadastro do colaborador) é do Departamento Pessoal V3. **Não existe integração Match → DP V3** (§2). E o DP V3 tem o **próprio** módulo de recrutamento: hoje existem dois ATS (§2, §8.1).

**Quem usa:** recrutador (`rh`), gestor da vaga (`gestor`), `admin` e candidatos externos (portal com login próprio) (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://match-v2.vercel.app (no ar hoje: NÃO VERIFICADO) (§1) |
| Repositório | `adm01-debug/Match_V2` (privado), sem clone local; estado da `main`: NÃO VERIFICADO (§1) |
| Supabase | `syinhicmyrsdeaeyayjs` (ainda sob a conta Lovable Cloud) (§1, §8.4) |
| Departamento dono | Não definido no servidor; na prática, RH (§1) |

**Funcionalidades por módulo:** (status do código copiado em set/2026; uso em produção NÃO VERIFICADO)
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Carreiras e candidatura | Vagas públicas, candidatura em um clique, portal do candidato | [CONSTRUÍDO] (§3.1, §3.2) |
| Vagas e funil | Criar e aprovar vagas; kanban de 12 etapas; ranking | [CONSTRUÍDO] (§3.4) |
| Triagem por IA | Leitura de currículo, nota de aderência, scorecard | [CONSTRUÍDO] (IA via Lovable) (§3.6) |
| Provas e avaliações | Provas técnicas, 14 testes comportamentais, "Deu Match" | [CONSTRUÍDO] (§3.4) |
| Entrevistas e comunicação | Agenda com lembretes; e-mail e WhatsApp | [CONSTRUÍDO]; Google/Outlook [PARCIAL] (§3.4) |
| Proposta | Link de aceite e assinatura | [CONSTRUÍDO, SEM TESTE] no código (§3.4) |
| Automações | Gatilhos → ações | [PARCIAL] (§3.4) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Candidato / extensão do recrutador | Candidatura, currículo, perfis caçados | `public-apply`, `hunter-sync` | [CONSTRUÍDO, SEM TESTE] no código | §6 |
| Sai | Candidato | WhatsApp | **Evolution API própria do Match** | [CONSTRUÍDO] | §6 |
| Sai | Candidato | E-mail | Resend | [CONSTRUÍDO] | §6 |
| Sai | Departamento Pessoal V3 | Candidato contratado | — | — (não existe; depende da decisão do dono, lacuna 1) | §6 |

**Situação real hoje:** PRs até 29/11/2026 (#107–#116). A saída do Lovable está incompleta: as chaves `EVOLUTION_API_KEY` e `RESEND_API_KEY` são placeholders, e a `migrate-helper` expôs uma chave (removida na PR #115; se a chave foi trocada: NÃO VERIFICADO) (§1, §8.4).

**Divergências entre o desenho-alvo e o código:** dois sistemas de recrutamento em bancos diferentes (Match e DP V3 `/recrutamento`). O WhatsApp usa uma instância própria da Evolution, fora do Zapp Web V2. A IA vem do Lovable, não do Fator X (§2, §8.1, §8.9).

**Top lacunas para cumprir o papel:**
1. Decisão do dono: Match é o ATS e o DP só recebe o contratado, ou o DP absorve o recrutamento (§8.1).
2. Se o Match ficar: passagem "contratado → nova admissão no DP V3" (§8.2).
3. WhatsApp via Zapp Web V2 (§8.9).
4. Concluir a saída do Lovable (banco, chaves, provedor de IA) (§8.4).

---

### Multiplixe V2

**Dossiê completo:** [sistemas/Multiplixe_V2.md](sistemas/Multiplixe_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): plataforma interna de treinamento (cursos, trilhas, playbooks de vendas, onboarding, avaliações, gamificação e certificados). Não é sistema de leads nem de disparo em massa (§ cabeçalho, §2).

**O que ele NÃO faz (fronteiras):**
- Prospecção, cadência e disparo → Promo Lux V2 / Champions / Zapp Web V2 (§2).
- Cadastro oficial de funcionário → Departamento Pessoal V3 (§2).
- Metas e ranking de vendas → Promo Champions V2.1 (o ranking daqui é de XP de estudo) (§2).

**Quem usa:** todos os colaboradores com e-mail `@promobrindes.com.br` (alunos), gestores e administradores (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | `https://multiplixe-v2.vercel.app` (protegido por login da Vercel) (§1) |
| Repositório | `adm01-debug/Multiplixe_V2` (público); último commit `6787e88` em 01/12/2026 (§1) |
| Supabase | `ywsblgsikhiscvpmopkp` (§1) |
| Departamento dono | RH / Gestão, com foco em vendas (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Cursos, aulas e trilhas | Catálogo, player de aula com XP, trilhas com certificado (§3) | [CONSTRUÍDO] |
| Playbooks de vendas | Playbooks com comentários e resumo por IA (§3) | [CONSTRUÍDO] |
| Onboarding de vendas | Fluxos configuráveis para novo vendedor (§3) | [CONSTRUÍDO] |
| Avaliações | Avaliações de habilidade, quizzes, flashcards; certificado com nota ≥ 90% (§3, §4) | [CONSTRUÍDO] |
| Gamificação | XP, ligas, ranking, loja de recompensas com moedas (§3) | [CONSTRUÍDO, SEM TESTE] (prêmio físico NÃO VERIFICADO) |
| Mentoria | Pedidos de mentoria (§3) | [CONSTRUÍDO, SEM TESTE] código |
| Administração e segurança | Conteúdo, usuários, MFA, bloqueio de IP, alertas (§3) | [CONSTRUÍDO] |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Webhooks genéricos / Slack | `curso.concluido`, `certificado.emitido`, `conquista.desbloqueada`, `ranking.semanal` | `webhook-dispatch` | [CONSTRUÍDO, SEM TESTE] código (destinos NÃO VERIFICADOS) | §4, §6 |
| Entra | Departamento Pessoal V3 | Lista de usuários | — | [A CONSTRUIR] (plano-D36/DP-08) | §8 |
| — | Champions, Singu, Zapp, DP V3 | — | — | — (nenhuma integração; busca sem resultado) | §6 |

**Situação real hoje:**
- Porte: 100 migrations, 13 edge functions, ~75 tabelas, 320+ testes (§1).
- Exercício (alunos, cursos concluídos): não informado no dossiê.
- IA: 2 funções chamam a IA direto, nenhuma pelo Fator X (contagem de 06/12, V4-08).
- A lista de usuários não vem do DP V3; o cadastro aceita só o domínio da empresa (§4, §7).

**Divergências entre o desenho-alvo e o código:**
- Três candidatos ao papel de treinamento: Multiplixe, People Hub V2 e DP V3 (o plano diz "DP V3 cobre") (§8; `claude-planos-14-Segunda_onda.md:171`).
- A ideia original no servidor (gestão de pessoas com prêmios e viagens por meta, vendida a outras empresas) não é o que o código faz (§8).

**Top lacunas para cumprir o papel:**
1. Decidir quem é dono de treinamento: Multiplixe, People Hub V2 ou DP V3 (§8).
2. Receber os usuários do DP V3 (plano-D36/DP-08) (§8).
3. Registro de treinamento assinado (AU-11) (§8).
4. Conferir se a chave `service_role` precisa ser trocada (antigo `migrate-helper`; NÃO VERIFICADO) (§8).

---

## 6. Sites para clientes

### Promo Brindes V1

**Dossiê completo:** [sistemas/Promo_Brindes_V1.md](sistemas/Promo_Brindes_V1.md)

**Papel (desenho-alvo do dono):** site público que os clientes acessam: vitrine B2B do catálogo (sem preço) e porta de entrada dos pedidos de orçamento. O visitante monta uma seleção, preenche um briefing e recebe um protocolo. O comercial é avisado e pode responder dentro do próprio site (dossiê §2).

**O que ele NÃO faz (fronteiras):**
- Não mostra preço, não cobra e não cria pedido. Pedido é do Promo Champions V2.1 (§2).
- Não escreve no catálogo: só lê do Promo Gifts V4 (§2).
- Não cadastra cliente no Singu V2 nem cria orçamento no Promo Gifts V4: hoje o vendedor redigita (§2, §7).
- Não envia nada ao Bitrix24, Zapp ou n8n (§2).

**Quem usa:** visitante ou comprador B2B; cliente cadastrado (Área do Cliente); operador comercial (lista única `commercial_operators`, sem distinção entre vendedor e gestor) (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://promo-brindes-v1.vercel.app (domínio comercial definitivo: NÃO VERIFICADO) (§1) |
| Repositório | `adm01-debug/Promo_Brindes_V1` (§1) |
| Supabase | `xlzmclcjdncjfdrjxclt` (do site) + `doufsxqlfjyuvxuezpln` (catálogo do Gifts, só leitura) (§1) |
| Departamento dono | Comercial (recebe os pedidos) / Marketing (vitrine); o servidor diz "a preencher" (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Vitrine (home, catálogo, coleções, produto, ideias, datas comemorativas) | Busca, filtros, comparação, ficha com quantidade mínima | [CONSTRUÍDO] (§3.1) |
| Montar kit | N kits × itens, entra na seleção como grupo | [CONSTRUÍDO] (§3.1) |
| Seleção + briefing (`/orcamento`) | Envia o pedido de orçamento com protocolo, anexos e consentimento LGPD | [CONSTRUÍDO] (§3.1) |
| Seleção compartilhada | Link revogável e com prazo | [CONSTRUÍDO] (§3.1) |
| Contato | Formulário de contato | [CONSTRUÍDO] (§3.1) |
| Área do Cliente (`/minha-conta`) | Login, meus orçamentos, proposta em PDF, pedir ajuste, direitos LGPD | [CONSTRUÍDO] (§3.1) |
| Back-office comercial (`/admin/orcamentos`, `/admin/contatos`) | Fila por estágio, publicar proposta, responder ajuste, reprocessar avisos | [CONSTRUÍDO] (§3.1) |
| Avisos | E-mail ao cliente e ao comercial; cópia por WhatsApp | E-mail [CONSTRUÍDO]; WhatsApp [CONSTRUÍDO, SEM TESTE], desligado em produção (§6; V1-C-03) |
| SEO, sitemap, retenção | Páginas com metadados; apaga dados após 24 meses | [CONSTRUÍDO] (§3.2) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Catálogo (nome, SKU, imagens, cores, mínimo); sem preço | Leitura direta de banco (views públicas, chave publishable); contrato vigiado todo dia | [CONSTRUÍDO] | §6 Entradas |
| Entra | Visitante | Orçamento, contato, anexos | Funções serverless `api/*` | [CONSTRUÍDO] | §6 Entradas |
| Sai | Time comercial | Alerta de novo orçamento, contato ou ajuste | E-mail (Resend) para `adm01@promobrindes.com.br`; webhook previsto, não configurado | [CONSTRUÍDO] por e-mail | §6 Saídas |
| Sai | Cliente | Confirmação com protocolo | E-mail (Resend) | [CONSTRUÍDO] | §6 Saídas |
| Sai | Cliente | Cópia por WhatsApp | WhatsApp Cloud API da Meta (oficial) | [CONSTRUÍDO, SEM TESTE]: envio pronto no código (`api/_lib/notificationProviders.ts:146-158`), **desligado** em produção — sem variáveis `WHATSAPP_*` (06/12) | §6 Saídas; V1-C-03 |
| Sai | Champions, Singu, Gifts, Zapp, Bitrix24 | Lead / orçamento | — | — (não existe; o ponto previsto é o webhook comercial, ainda sem destino) | §6 Saídas |

**Situação real hoje:**
- Produção com `RESEND_API_KEY` configurada e sem `COMMERCIAL_TEAM_WEBHOOK_URL`: todo alerta cai no e-mail padrão (vercel env, 06/12/2026) (§6).
- WhatsApp desligado em produção (sem variáveis `WHATSAPP_*`) (§6).
- Último commit na `main`: 06/12/2026 (§1).
- Quantidade de orçamentos recebidos ou de clientes ativos: não informado no dossiê.

**Divergências entre o desenho-alvo e o código:**
- O lead não chega ao Singu (cadastro) nem ao Champions (pedido): a passagem é manual (§2, §8).
- O back-office tem fila, estágio e proposta próprios, o que sobrepõe Champions e Gifts. O status também não volta dos sistemas internos (§8).
- WhatsApp pela API oficial da Meta, fora do Zapp Web V2 (§8).
- `closed` não distingue ganho de perdido (§8).
- O LEIA-ME do servidor ainda aponta para a versão WordPress/Porto, que está vazia (§8; ver `promo-site-porto` na seção 9).

**Top lacunas para cumprir o papel:**
1. Ponte lead → Singu (empresa e contato) e → Champions (oportunidade). O webhook comercial é o ponto previsto (§8).
2. Status do Champions voltando para a Área do Cliente (§8).
3. Proposta gerada no Promo Gifts V4 em vez de PDF publicado à mão (§7).
4. WhatsApp pelo Zapp Web V2 (§8).
5. Domínio comercial definitivo (§8).
6. Ganho ou perdido, com motivo (§8).

---

### Brindes Sicoob V2

**Dossiê completo:** [sistemas/Brindes_Sicoob_V2.md](sistemas/Brindes_Sicoob_V2.md)

**Papel (desenho-alvo do dono):** site que os clientes acessam, aqui as cooperativas do Sistema Sicoob. O gerente do PA (posto de atendimento) escolhe os brindes, o gestor de compras consolida e o pedido segue para o vendedor da Promo (dossiê §2). Hoje o código vai muito além de site: é um sistema comercial completo — orçamento, aprovação do cliente, pedido próprio (`sicoob_orders`), verba do PA, alçadas, arte, parcelas, NF anexada e envio — sem falar com o Champions. É o maior pedido paralelo fora do centro (dossiê §2, §3; V1-C-04).

**O que ele NÃO faz (fronteiras):**
- Não é dono do catálogo nem do preço: só lê do Promo Gifts V4 e é proibido por código de escrever lá (§2).
- Não é dono do cadastro de empresas e contatos: busca no Singu V2 (§2). Mas o código também grava, altera e apaga direto no banco do Singu (ver Entradas; V1-C-01).
- Pelo desenho-alvo, não deveria ser dono do pedido: quem é dono é o Promo Champions V2.1. Hoje **não entrega o pedido a nenhum outro sistema** (§2).
- Arte deveria ser do Promo Design; cobrança e NF do Promo Finance; envio da logística. Hoje o portal faz tudo isso sozinho, à mão (§7, §8).

**Quem usa:** lado Sicoob: Agente, Comprador PAC, Gerente PA, Gestor Singular (`comprador_singular`), Gestor de Compras. Lado Promo: vendedor da carteira Sicoob, supervisor comercial, dev (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://brindes-sicoob-v2.vercel.app (§1) |
| Repositório | `adm01-debug/Brindes_Sicoob_V2` (público) (§1) |
| Supabase | `cfmzkthhgliqelozlmwu`; lê também o banco do Promo Gifts `doufsxqlfjyuvxuezpln` e o do Singu `pgxfvjmuubtbowutlide` (§1) |
| Departamento dono | NÃO VERIFICADO ("a preencher"); pelo desenho, Comercial (carteira Sicoob) (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Catálogo e produto | Busca, filtros, coleções, favoritos, comparação, estoque, aviso de preço vencido (dados do Gifts) | [CONSTRUÍDO] (§3.1) |
| Ferramentas de venda herdadas do Gifts | Simulador de preço, kits, mockup por IA, Magic Up, assistente "Flow", voz | [CONSTRUÍDO] (§3.2) |
| Orçamentos do vendedor | Montar com empresa do Singu, recálculo no servidor, PDF, "Enviar ao cliente", follow-up, recompra | [CONSTRUÍDO, SEM TESTE] no código, 0 orçamentos em 30/11 (§3.3) |
| Alçada de desconto | Pedir aprovação de desconto acima do limite | [PARCIAL]: desligada para 100% dos vendedores (§3.3) |
| Aprovação pelo cliente | Cliente aprova ou recusa e assina pelo link público (nome, documento, assinatura desenhada, trilha de evidência) | [CONSTRUÍDO] (`quote-approval/index.ts:34-79`) — ponto de partida para a aprovação do cliente no Champions (§3.4; V1-C-02) |
| Pedidos Sicoob | Converter orçamento em pedido, pedir aprovação, aprovar, rejeitar, escalar à diretoria | [CONSTRUÍDO], 14 pedidos de teste (§3.5) |
| Verba do PA e alçadas | Verba mensal do PA (planejado, reservado, comprometido, consumido) e delegação | [CONSTRUÍDO], com defeito de fuso horário (§3.6) |
| Consolidação | Gestor Singular junta pedidos de vários PAs num lote para o vendedor | [CONSTRUÍDO] (§3.6) |
| Arte do pedido | Versões de arte e aprovação pelo aprovador Sicoob | [CONSTRUÍDO] (§3.5) |
| Financeiro, NF e envio do pedido | Parcelas, NF anexada e rastreio, tudo digitado à mão | [CONSTRUÍDO] manual, sem banco, Sefaz ou transportadora (§3.5) |
| Estrutura Sicoob | Centrais, cooperativas, singulares, PAs, centros de custo, convites | [CONSTRUÍDO] (§3.6) |
| Pedido "legado" (`/pedidos`) | Segunda máquina de pedido, herdada do Gifts | [PARCIAL]: rota ativa, nunca exercitada (§3.10, §8.2) |
| Avisos | E-mail (Resend) e Slack; canal WhatsApp na preferência | E-mail/Slack [CONSTRUÍDO]; WhatsApp [PARCIAL] (§6) |
| Admin, dev, QA e segurança | Usuários, papéis, conexões, RLS, telemetria | [CONSTRUÍDO] (§3.7) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | Produtos, variações, estoque, gravação, preço | Edge `external-db-bridge` (só leitura, cache de 10 min) | [CONSTRUÍDO] | §6 Entradas |
| Entra/Sai | Singu V2 | Empresas e contatos do cliente | Edge `crm-db-bridge` | Leitura [CONSTRUÍDO, SEM TESTE]. Escrita [DEFEITO]: para papéis `admin`/`dev`, o portal grava, altera e apaga direto no banco do Singu (empresas, contatos, endereços, redes sociais, e-mails, telefones, clientes, fornecedores, transportadoras: `crm-db-bridge/index.ts:267-270,1280`; `_shared/portal-access-policy.ts:6,148-153`) — viola a regra do dono (o Singu é o dono do cadastro) | §6 Entradas; V1-C-01 |
| Entra | CNPJa | Dados de CNPJ | Edge `cnpj-lookup` | [CONSTRUÍDO] | §6 Entradas |
| Entra | Cliente (navegador) | Aprovação assinada | Edge `quote-approval` | [CONSTRUÍDO] | §6 Entradas |
| Sai | Cliente e usuários | Proposta, aprovação, mudança de status do pedido | E-mail via Resend | [CONSTRUÍDO, SEM TESTE] (chave em produção: NÃO VERIFICADO) | §6 Saídas |
| Sai | Aprovadores | Avisos de aprovação | Fila → e-mail (Resend) ou Slack | [CONSTRUÍDO] | §6 Saídas |
| Sai | Usuário | Aviso por WhatsApp | Fila de notificação | [PARCIAL]: sem envio real | §6 Saídas |
| Sai | Bitrix24 (via n8n) | Orçamento como negócio | `sync-quote-bitrix` | — (desligado na tela em 28/11/2026; as funções `sync-quote-bitrix` e `bitrix-sync` continuam publicadas e devem ser removidas no desligamento do Bitrix) | §6 Saídas; V1-C-05 |
| Sai | Champions, Supply, Design, Finance, Fast, Estoki, logística | Pedido | — | — (não existe nem no plano de 100 etapas) | §6 Saídas |

**Situação real hoje:**
- Em implantação. Exercitado em teste: 14 pedidos Sicoob de teste, o último de 16/10/2026, passando por todos os status (rascunho → entregue/concluído); nenhum orçamento no portal (`quotes` = 0) nem pedido legado (`orders` = 0) (06/12; V1-C-07). `profiles` 14, cerca de 10 usuários (30/11, §1).
- 146 rotas, 110 pastas de edge, 656 migrations, 244 tabelas, todas com RLS (§1, §3.8, §5).
- A Vercel publica a `main` sem esperar o CI. Não há homologação Supabase, o E2E autenticado não roda, 64 edges foram publicadas fora da lista de deploy (02/12) e o Sentry está desligado (§1, §8.7).
- Plano de 100 etapas: "as 1.000 subetapas permanecem pendentes" (§8.6).
- Defeitos conhecidos: alçada de desconto desligada, desconto em R$ que fura a alçada, PDF com total diferente do gravado, fuso UTC na verba e na validade, SLA de 48 h sem feriados (§8.4).

**Divergências entre o desenho-alvo e o código:**
- O portal tem **pedido próprio** (`sicoob_orders`) e não fala com o Champions, que é o dono do pedido (§2, §8.1).
- O orçamento usa um motor copiado do Promo Gifts, sem sincronia: o orçamento Sicoob não aparece no Gifts nem no Champions (§8.3).
- Arte, parcelas, NF e envio estão duplicados dentro do portal, em vez de passarem por Design, Finance e logística (§7, §8.1).
- Há duas máquinas de pedido no mesmo app (`orders` e `sicoob_orders`) (§8.2).
- A IA passa pelo Lovable AI Gateway (17 funções, todas pelo módulo comum `_shared/ai-usage`), não pelo Fator X (§6 Externas; V4-08).
- O portal grava direto no banco do Singu para papéis admin/dev (ver Entradas). Deve virar chamada à API do Singu (V1-C-01).
- O admin tem telas de cadastro de fornecedor e de variação/material de produto que tentam gravar no Gifts e são barradas pela ponte só-leitura (`useSuppliersManager.ts:303,306`; `useProductVariants.ts:69,77,85`; bloqueio em `external-db-bridge/index.ts:477-478`). É trabalho não terminado: devem virar "abrir no Gifts/Singu" (o dono), não ser "consertadas" (V1-C-06).
- Restos do Bitrix: edges (`sync-quote-bitrix`, `bitrix-sync` ainda publicadas), tabelas `bitrix_*` e um mapa fixo de e-mail → ID do vendedor no Bitrix (§8.5; V1-C-05).

**Top lacunas para cumprir o papel:**
1. Ponte pedido Sicoob → Promo Champions, com o status voltando ao portal (§8.1).
2. Orçamento gerado ou espelhado no Promo Gifts V4 (§8.3).
3. Arte para o Promo Design, cobrança e NF para o Promo Finance, envio para a logística (§7).
4. Corrigir as regras com defeito: alçada, PDF e fuso (§8.4).
5. Terminar o desligamento do Bitrix (passos 2–11 dependem do dono) (§8.5).
6. Homologação, E2E e Sentry antes do piloto com compras reais (§8.6, §8.7).
7. Aviso por WhatsApp via Zapp Web V2 (§8.8).
8. Fechar a escrita direta no banco do Singu e trocar as telas de fornecedor/variação por "abrir no dono" (V1-C-01, C-06).

---

### Promo Brindes Premium V1

**Dossiê completo:** [sistemas/Promo_Brindes_Premium_V1.md](sistemas/Promo_Brindes_Premium_V1.md)

**Papel (desenho-alvo do dono):** um dos sites que os clientes acessam: vitrine curada de presentes corporativos de alto padrão, com 8 produtos. Hoje é uma **prévia técnica** privada (sem indexação em buscadores) e não coleta leads (§1, §2).

**O que ele NÃO faz (fronteiras):**
- Não mostra preço ou estoque, não cria pedido, não tem conta de cliente e não envia e-mail nem WhatsApp (§2).
- Não escreve no Promo Gifts V4: só lê (§2).

**Quem usa:** ainda nenhum cliente (prévia técnica, lançamento adiado). Dono previsto: "Coordenação Comercial Premium", sem nomes definidos. O console `/operacoes` usa um token compartilhado (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://promo-brindes-premium-v1.vercel.app (prévia protegida) (§1) |
| Repositório | `adm01-debug/Promo_Brindes_Premium_V1` (§1) |
| Supabase | `whwloseshzraipljisqo` + `doufsxqlfjyuvxuezpln` (Gifts, só leitura) (§1) |
| Departamento dono | Coordenação Comercial Premium (prevista) (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Vitrine, coleções e produto | Home editorial, 6 coleções, busca e filtros, ficha do produto | [CONSTRUÍDO] (§3) |
| Briefing | Seleção + briefing; o arquivo só é baixado no navegador | [PARCIAL] (§3) |
| Console `/operacoes` | Catálogo, publicação, leads, limites | [CONSTRUÍDO] atrás de flag (§3) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Gifts V4 | 9 campos de `v_products_public` | Script de sincronização (leitura) | [CONSTRUÍDO] | §6 |
| Sai | "Receptor comercial" (CRM não escolhido) | Briefing | Webhook HTTPS assinado | [A CONSTRUIR]: URL e segredo ausentes em produção | §6 |
| Sai | Promo Gifts V4 | Oportunidade → proposta | — | [A CONSTRUIR] | §6 |

**Situação real hoje:** lançamento comercial adiado (decisão de 23/09/2026). Plano de 200 etapas: 116 comprovadas, 41 parciais, 43 sem entrega. Último commit em 30/11/2026 (§1, §2, §8).

**Divergências entre o desenho-alvo e o código:** é um segundo site para o mesmo papel do Promo Brindes V1. Se for ligado, cria outra caixa de entrada de leads, também sem Champions e sem Singu. O repo tem 32 recomendações de aproveitar o V1 (§8).

**Top lacunas para cumprir o papel:**
1. Decisão do dono: fundir com o V1, encerrar ou manter como linha premium (NÃO VERIFICADO no acervo) (§8).
2. Receptor do briefing ligado ao Singu e ao Champions (§6).
3. Pendências bloqueadas: controlador LGPD, licença das imagens, aprovação dos 8 produtos, piloto (§8).

---

## 7. Plataforma e IA

### Fator X V2

**Dossiê completo:** [sistemas/Fator_X_V2.md](sistemas/Fator_X_V2.md)

**Papel (desenho-alvo do dono):** é onde o agente de IA de cada sistema é criado, gerenciado e treinado. No código chama-se "Nexus Agents Studio": uma fábrica de agentes (montar, testar, publicar, medir custo e qualidade) (dossiê §0.1, §2). A única área de que ele é dono: agentes, prompts, memória e custos de IA (dossiê §8.3).

**O que ele NÃO faz (fronteiras):**
- Não é dono de cliente, fornecedor nem transportadora. Quem faz é o Singu V2 (dossiê §2, `regras-dominio.md`).
- Não é dono de colaborador nem de cargo. Quem faz é o Departamento Pessoal V3 (dossiê §2).
- Não é dono de produto nem de gravação. Quem faz é o Promo Gifts V4 (dossiê §2).
- Não é dono de orçamento, pedido nem comissão (Promo Champions V2.1), da conversa com o cliente (Zapp Web V2) nem de mockup e OS (Promo Design) (dossiê §2).
- Pelas regras do próprio repo, ele nunca cria tabela de cadastro: só espelha (dossiê §2, "Nunca").

**Quem usa:** hoje o dono e agentes de engenharia (2 usuários medidos em 08/2026). Previsto: todos os departamentos. Papéis: `workspace_admin`, `agent_editor`, `operator`, `auditor`, `agent_viewer`. O RBAC (controle de acesso por papel) só vale na tela (dossiê §1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://fator-x-v2.vercel.app (`nexus.promobrindes.com.br` aparece no código; se está no ar: NÃO VERIFICADO) (dossiê §1) |
| Repositório | `adm01-debug/Fator_X_V2`, **público** (dossiê §1) |
| Supabase | `qdlnzopxrlsoljcrcmzv` (dossiê §1) |
| Departamento dono | Não definido ("a preencher"); na prática TI/Diretoria (dossiê §1) |

**Funcionalidades por módulo:** (nenhuma tem execução de negócio registrada; as marcas seguem o dossiê, que classificou por "código ligado" — se cada módulo já foi exercitado de ponta a ponta: NÃO VERIFICADO; dossiê, aviso inicial)
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Agentes (`/agents`, `/builder/:id`, versões, traces, `/chat`) | Criar, configurar em 15 abas, versionar, testar e conversar com o agente | [CONSTRUÍDO] (`/agents/new` e detalhe [PARCIAL]) (§3.4) |
| Ciclo de publicação | Agente passa de rascunho → teste → homologação → produção → aposentado | [CONSTRUÍDO] (§4) |
| Workflows e orquestração (`/workflows`, `/automation`, `/orchestration`, `/routing`) | Encadear agentes, automações e escolher qual agente atende cada canal | [PARCIAL] (§3.4) |
| Super Cérebro, memória e RAG (`/brain`, `/memory`, `/knowledge*`) | Memória da empresa (fatos, entidades, busca em documentos) para os agentes | [CONSTRUÍDO] / [PARCIAL] (§3.4) |
| Oráculo (`/oracle`) | Várias IAs deliberam sobre uma pergunta | [CONSTRUÍDO] (§3.4) |
| Avaliação e testes (`/agent-evals`, `/arena`, experimentos) | Medir a qualidade dos agentes | [CONSTRUÍDO]; `/prompts/experiments` grava dado inventado [PARCIAL] (§3.4, §8.1) |
| Custos de IA (`/billing`, `/budgets`, `/llm-cost-by-caller`) | Gasto por agente e por quem chama | [CONSTRUÍDO] (§3.4) |
| DataHub (`/datahub`, 10 abas) | Visor ao vivo de 4 bancos de outros sistemas (Singu, Gifts, RH antigo, WhatsApp antigo); também tem telas para editar, criar e apagar registros neles | [PARCIAL]: 5 abas chamam ações que não existem (erro 400) (§3.2); a edição é [DEFEITO] (ver Saídas; V4-01) |
| CRM próprio (`/crm`) | Negócios, contatos, empresas, ICP e cadências espelhados do Bitrix24 | [PARCIAL]: alimentação quebrada (§3.3) |
| Canais (WhatsApp Meta/Twilio, OpenClaw, Slack, widget de site) | Agente recebe e responde mensagens | [PARCIAL] (§6.1, §6.2) |
| Mockup de produto (edge `product-mockup`) | Aplica logo em foto de produto | [PARCIAL]: sem tela (§3.5) |
| Voz, visão, navegador, computer use | Agentes de voz e automação de tela | misto: `/voice-agents` [CONSTRUÍDO], `/voice` e `/vision` [A CONSTRUIR] (§3.4) |
| Observabilidade, segurança, LGPD, administração | Monitorar, auditar, controlar acesso | [CONSTRUÍDO] / [PARCIAL] (§3.4) |
| 32 modelos de agente por squad | Closer, Cotador, Compras, Logística, Financeiro, RH etc. | [A CONSTRUIR]: carregados por migration em 01/12; se a migration foi aplicada: NÃO VERIFICADO (§0.9, §8.1) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Singu V2 | Empresas (clientes, fornecedores, transportadoras), contatos | Leitura direta de banco (edge `datahub-query`, chave anon) | [PARCIAL] (variáveis em produção: NÃO VERIFICADO) | §6.1 |
| Entra | Promo Gifts V4 | Produtos, variantes, gravação, preço de gravação | Leitura direta de banco | [PARCIAL] | §6.1 |
| Entra | RH antigo `hncgwjbzdajfdztqgefe` (não é o DP V3) | Colaboradores, cargos, ponto | Leitura direta de banco | [DEFEITO]: aponta para banco errado (`datahub-query/index.ts:54,1233`) | §0.4, §6.1 |
| Entra | Departamento Pessoal V3 | Colaborador e cargo | Nenhum | [A CONSTRUIR] | §6.1 |
| Entra | Zapp Web V2 (no código: WhatsApp antigo `rhqfnvvjdwvnulxybmrk`) | Contatos e mensagens | Leitura direta de banco legado | [DEFEITO]: lê o banco legado "backupgiftstore", não o do Zapp (`datahub-query/index.ts:55,1232`) | §6.1; V3-C-12 |
| Entra | Bitrix24 | Negócios, contatos, empresas, leads | Webhook + REST + OAuth | [DEFEITO] (dossiê: OAuth com 4 falhas) | §6.1 |
| Entra | Sales Machine V1 | Pedido para rodar agente, teste rápido, consulta ao Cérebro | Chamada REST às edges | [PARCIAL] (config. em produção: NÃO VERIFICADO) | §6.1 |
| Sai | Singu V2, Promo Gifts V4, RH antigo `hncgwjbzdajfdztqgefe` e WhatsApp antigo `rhqfnvvjdwvnulxybmrk` | Edição, criação e exclusão de registros (editar em lote até 100) | Edge `datahub-query` | [DEFEITO]: telas para editar, criar e apagar cadastros direto nos bancos dos donos (`datahub-query/index.ts:704,781,844,877`); confere só login, sem papel; não registra quem alterou. Conecta com variáveis `SUPABASE_ANON_KEY_*`: com a chave pública os bancos recusam a gravação, então se grava de fato é NÃO VERIFICADO. Contraria a regra "só espelha" | §6.2; V4-01 |
| Sai | Sales Machine V1 | Texto gerado pelo agente | Resposta HTTP | [PARCIAL] | §6.2 |
| Sai | Cliente por WhatsApp | Respostas automáticas | `whatsapp-outbound`, `whatsapp-router` | [PARCIAL] | §6.2 |
| Sai | Bitrix24 | Criar negócio, contato, tarefa | `bitrix24-api` | [PARCIAL] | §6.2 |
| Sai | Clientes de IA externos (MCP) | Dados do DataHub | `datahub-mcp-server` | [DEFEITO]: lê o próprio banco, onde essas tabelas não existem | §3.2, §6.2 |
| Sai | Champions, Supply, Loggi, Finance, DP, Lux, Design, Zapp | Agentes de IA | — | [A CONSTRUIR] (Parte 9, onda 5: IA de cada sistema no Fator X); hoje 0 referências no código deles | §6.2 |

**Situação real hoje:**
- Banco em implantação: em 16/08/2026, 5 de 215 tabelas com registros e 2 usuários; em 02/12/2026, 25 tabelas com registros e 26 rotinas agendadas ativas (dossiê aviso inicial; `ESTADO-ATUAL.md` §2.2, §4).
- Nenhuma funcionalidade de negócio tem execução registrada ainda (dossiê aviso inicial).
- Deploy: merge na `main` publica o site na Vercel (6 deploys `READY` em 02/12); as 88 edges (rotinas no servidor) sobem por workflow (§1).
- Único sistema que chama o Fator X: Sales Machine V1 (§0.7).
- Dos 32 agentes do plano, nenhum foi publicado ainda; o piloto Closer + Cotador não começou (§8.1).
- O repositório é público e seu histórico já teve chave de serviço (§8.1).

**Divergências entre o desenho-alvo e o código:**
- O DataHub tem **telas para editar, criar e apagar** cadastros direto nos bancos do Singu (clientes, fornecedores, transportadoras), do Gifts (produtos), de um RH antigo e de um banco antigo de WhatsApp (`datahub-query/index.ts:704,781,844,877`). Confere só se a pessoa está logada, sem checar o cargo, e não registra quem alterou. Se a gravação chega ao banco depende da chave guardada no Fator X (NÃO VERIFICADO; com a chave pública, os bancos recusam). Ação: tirar editar, criar e apagar do DataHub já (vira só consulta + botão "abrir no dono") (§0.3, §3.2; V4-01).
- Colaborador vem de um projeto de RH antigo, não do DP V3 (§0.4).
- Há um CRM próprio (`crm_companies`, `crm_contacts`, `crm_deals`, cadências) copiado do Bitrix24. Ele concorre com Singu, Champions e Sales Machine, e depende do Bitrix24, que será aposentado (§0.6, §8.2).
- O WhatsApp é próprio (Meta/Twilio e autorresposta OpenClaw), fora do Zapp Web V2. A ligação Zapp → Fator X é [DEFEITO]: o DataHub lê um banco de WhatsApp legado, não o do Zapp (§8.2; V3-C-12).
- Não há espelho de Singu, Gifts nem DP: as abas "Sync" e "Identity" dão erro 400 (§0.5).
- Fora o Sales Machine, nenhum sistema usa o Fator X: cada um chama a própria IA (ex.: Lovable AI no Brindes Sicoob e no Match) (§0.7; dossiês Brindes Sicoob §6 e Match §3.6). Contagem de 06/12 (V4-08), sem o Fator X: **126 funções** chamam a IA direto e **216** contando as que passam por um módulo comum de IA do próprio sistema (critério: pasta de função com endereço de provedor de IA, ou que importa módulo `_shared` de IA com esse endereço). Maiores: Champions 47, Singu 33, Hello 22, Finance 18, Gifts 17, Sicoob 17. **Atalho:** em Champions, Gifts, Sicoob, Supply, Design, DP e Visão a IA já passa por um módulo único; trocar esse módulo para o Fator X migra 105 funções de uma vez. Este número substitui o antigo "179".

**Top lacunas para cumprir o papel:**
1. Criar o meio para cada sistema usar os agentes do Fator X (hoje só o Sales Machine usa) (§0.7).
2. Tirar já do DataHub editar, criar e apagar nos bancos de Singu, Gifts, RH antigo e WhatsApp antigo (vira só consulta + "abrir no dono") (§3.2; V4-01).
3. Apontar colaborador e cargo para o DP V3, e contatos/mensagens para o banco do Zapp; hoje os dois vêm de bancos antigos (§6.1; V3-C-12).
4. Implementar o espelho por rotina (Singu, DP, Gifts) e as ações que faltam, ou remover as abas que dão erro (§8.1).
5. Desligar o CRM espelhado do Bitrix e as cadências duplicadas com o Sales Machine (§8.2).
6. Fazer o WhatsApp dos agentes passar pelo Zapp Web V2 (§8.2).
7. Pôr em produção o piloto Closer + Cotador (§8.1).

---

### Cérebro

**Dossiê completo:** [sistemas/Cerebro.md](sistemas/Cerebro.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** memória de conhecimento das IAs do dono, guardando decisões, sistemas, fornecedores, clientes e glossário. **Não é sistema de negócio** (dossiê, aviso inicial; §2). Não confundir com o "Super Cérebro", que é um módulo do Fator X V2.

**O que ele NÃO faz (fronteiras):** nada do fluxo comercial ou operacional. Na prática, a memória hoje está no Acervo-IA e no graphify (NÃO VERIFICADO se o vault é alimentado depois de 26/09/2026) (§2).

**Quem usa:** os assistentes de IA do dono (dossiê, aviso inicial).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | Worker Cloudflare MCP; URL não informada no dossiê |
| Repositório | `adm01-debug/claude-cerebro`, `claude-cerebro-mcp`, `cerebro-quartz` (último commit 26/09/2026) (§1) |
| Supabase | nenhum (§1) |
| Departamento dono | não informado no dossiê |

**Funcionalidades / gerações:** (1) Qdrant "promobrindes_brain", ~18.700 trechos: se ainda está no ar, NÃO VERIFICADO. (2) Vault Obsidian + MCP com 16 ferramentas + site Quartz: [CONSTRUÍDO]. (3) "Cérebro" como apelido do modelo do Hermes (§1).

**Entradas e saídas:** Qdrant Cloud [PARCIAL] (geração antiga); GitHub + Cloudflare Vectorize [CONSTRUÍDO]; nenhuma integração com sistemas de negócio (§3).

**Situação real hoje:** repositório ativo até 26/09/2026; endpoint MCP público com chave opcional (§1, §3).

**Divergências / lacunas:** pode servir de **fonte** para o manual (glossário de IDs, decisões) (§4). Decidir se ele continua ou se o Acervo-IA o substitui (§2).

---

## 8. Descontinuados ou fora do fluxo

### Sales Machine V1

**Dossiê completo:** [sistemas/Sales_Machine_V1.md](sistemas/Sales_Machine_V1.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): motor de prospecção ativa com IA. Decide quando, por qual canal e com que mensagem contatar cada decisor (cadência 1:1 e envio em massa), com consentimento (LGPD) e limites diários. Pela decisão plano-D21 (26/11), o motor é levado para dentro do Promo Champions e o envio passa a ser só pelo Zapp Web V2; como app separado, está em fim de vida (§2).

**O que ele NÃO faz (fronteiras):**
- Descobrir empresas → Promo Lux V2 / Singu V2; cadastro mestre → Singu V2 (§2).
- Orçamento → Promo Gifts V4; pedido → Promo Champions V2.1 (§2).
- Enviar mensagens: pede ao Singu no código; ao Zapp Web V2 no desenho aprovado (§2).

**Quem usa:** Admin (dono da operação), Operator (SDR / gestor de prospecção), Viewer (liderança) (§1, §5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | Vercel `sales-machine-v1` (`https://sales-machine-v1.vercel.app`); endereço real NÃO VERIFICADO; crons chamam a URL de preview do Lovable (§1) |
| Repositório | `adm01-debug/Sales_Machine_V1`; último commit `a46c962` em 01/12/2026 (§1) |
| Supabase | `twkajyybcwvideusutsb` (sem acesso nesta análise) (§1) |
| Departamento dono | Comercial (SDR / gestor de prospecção) (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Prospecção | Lista empresas ICP do Lux e enfileira lotes de até 200 numa campanha (§3.1) | [PARCIAL] (chamada ao Lux incompatível) |
| Campanhas 1:1 e aprovações | Cadência por preset, canais, fila de mensagens da IA para aprovar (§3.1) | [CONSTRUÍDO, SEM TESTE] código |
| Worker da cadência (`tick-cadence`) | Avança cada alvo: consentimento → IA → aprovação → envio (§3.2) | [PARCIAL] (sem cron agendado) |
| Jornadas, audiências e envio em massa | Editor de jornadas, audiências por regra, campanhas de marketing (§3.1, §3.2) | [CONSTRUÍDO, SEM TESTE] código |
| Formulários de captura | Formulário público com confirmação dupla (double opt-in) (§3.1) | [CONSTRUÍDO, SEM TESTE] código |
| Compliance e consentimento | Termos proibidos por nicho, opt-out por "pare", descadastro em 1 clique (§3.1, §3.2) | [CONSTRUÍDO, SEM TESTE] código |
| Entregabilidade e orçamento por canal | Saúde dos remetentes, limite diário, custo por canal (§3.1) | [CONSTRUÍDO, SEM TESTE] código |
| Empresas e contatos | Só mapa de ids; dados lidos no Lux/Singu (§3.1, §3.3) | [PARCIAL] |
| Rastreio e alertas | Pixel de abertura, clique, alertas operacionais (§3.2) | [CONSTRUÍDO, SEM TESTE] código (rastreio forjável) |
| Avaliação da IA (evals) | Casos de teste para a IA do Fator X (§3.1) | [CONSTRUÍDO, SEM TESTE] código |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Promo Lux V2 | Empresas ICP, decisores, eventos | API + webhook | [DEFEITO] (cabeçalho, caminho e formato incompatíveis) | §6; `lux.server.ts:23-47`; `webhooks/lux.ts:5-8,22` |
| Sai | Singu V2 | Pedido de envio WhatsApp/SMS/e-mail | edges do Singu (`evolution-api`, `send-sms-campaign`, `sequence-processor`) | [PARCIAL] (`singu_id` nunca preenchido) | §6 |
| Entra | Singu V2 | Respostas, "pare", bounces | webhooks `singu`, `singu-bounce` | [PARCIAL] (emissor NÃO VERIFICADO) | §3.2, §6 |
| Sai/Entra | Fator X V2 | Texto gerado por agente de IA | REST + webhook `fatorx` | [PARCIAL] (produção NÃO VERIFICADA) | §6; Fator X dossiê §6 |
| Sai/Entra | Fuxico V2 | Link/pixel rastreado; abertura e clique | REST + webhook `fuxico` | [PARCIAL] (só se configurado) | §6 |
| Sai | Promo Champions V2.1 | Lead quente (handoff) | — | [A CONSTRUIR] (sem endpoint) | §6, §8 |

**Situação real hoje:**
- Exercício em produção NÃO VERIFICADO: nenhum acesso ao banco de produção (MCP com erro 401) (§ cabeçalho).
- 45 migrations, 3 delas nunca aplicadas; 36 tabelas; 4 crons declarados (§1, §3.2).
- 478 testes, 61 falhando; sem CI de lint/teste/typecheck (§1, §8).
- Nenhum código grava o estado "respondeu" nem faz handoff ao Champions (§4).

**Divergências entre o desenho-alvo e o código:**
- Envia pelo Singu, que usa a Evolution direto; o desenho manda enviar só pelo Zapp Web V2 (§8, ZA-01).
- Continua app separado, embora plano-D21 mande portar o motor para o Champions (CH-50..63). O porte **não começou**: o Champions não tem nenhuma referência ao Sales Machine. E o Champions já tem motor de cadência próprio (`auto-enroll-cadence`, `process-cadence-tasks`, `sequence-runner`, `sequence-enroll`, `sequence-record-reply`, `sequence-ab-promote`): portar é juntar dois motores (§8; V1-A-15).
- Cadência duplicada: Champions, Fator X (`crm_cadences`) e Lux (campanhas) também têm (§2; Fator X dossiê §8).

**Top lacunas para cumprir o papel:**
1. Decidir qual motor de cadência fica (o do Champions ou o do Sales Machine) e o que do Sales Machine vai para ele — consentimento LGPD, limites diários, aprovação da mensagem da IA; depois executar o porte plano-D21 e decidir quando desligar o app (§2, §8; V1-A-15).
2. Criar o handoff do lead quente para o Champions (RF-09) (§8).
3. Agendar o cron do `tick-cadence` e aplicar as 3 migrations pendentes, se o app continuar até o porte (§8).
4. Mostrar o aviso de mensagem escrita por IA na 1ª mensagem (regra 8, sem implementação) (§8).

---

### Brindes Web V1 (BrindesHub)

**Dossiê completo:** [sistemas/Brindes_Web_V1.md](sistemas/Brindes_Web_V1.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** marketplace público de **empresas de brindes de terceiros** (modelo freeshop.com.br). Cada anunciante cadastra os próprios produtos e recebe leads no próprio painel. A receita prevista vem de planos de anunciante: Free, Pro (R$ 149/mês) e Premium (R$ 399/mês). É um **negócio à parte**, não o canal de vendas da Promo (§2).

**O que ele NÃO faz (fronteiras):**
- Não envia pedido nem orçamento a nenhum sistema da Promo (Champions, Gifts, Singu, Lux, Zapp) (§2, §6).
- Não usa o catálogo da Promo: os produtos são dos anunciantes (§2).
- Não tem checkout, pagamento nem cobrança de plano: a contratação é por `mailto:` (§2).

**Quem usa:** comprador (público, sem login), empresa anunciante (`company_owner`) e admin do portal (moderação). O cargo do admin não foi verificado (§1, §7).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://brinde-gallery.lovable.app (domínio `brindeshub.com.br`: NÃO VERIFICADO) (§1, §8) |
| Repositório | `adm01-debug/Brindes_Web_V1` (público, ligado ao Lovable) (§1) |
| Supabase | `styrwgbaiexckidrmnha` (§1) |
| Departamento dono | NÃO VERIFICADO ("a preencher") (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| Vitrine pública com SEO | Busca com filtros, categorias, empresas, páginas por data, evento, público e kits; 7 sitemaps | [CONSTRUÍDO, SEM TESTE] no código; catálogo público ainda sem produto publicado (§3.1) |
| Demanda | Carrinho de orçamento com várias empresas (gera 1 lead por empresa), amostra, perguntas, avaliações | [CONSTRUÍDO] (§3.2) |
| Chat comprador × anunciante | Conversa em tempo real com anexos | [CONSTRUÍDO] (§3.2) |
| Painel do anunciante | Produtos (com moderação), leads, mensagens, perguntas, perfil | [CONSTRUÍDO] (§3.3) |
| Painel admin | Moderar empresas, produtos e avaliações; planos e destaque; observabilidade | [CONSTRUÍDO] (§3.4) |
| Busca semântica | Busca por significado (pgvector) | [PARCIAL]: falta quem gere os dados da busca e quem a chame (§6) |
| Planos pagos | Pro e Premium | [PARCIAL]: só `mailto:`, sem pagamento (§2) |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Entra | Navegador | Relatórios de CSP e Web Vitals | Rotas `/api/public/hooks/*` | [CONSTRUÍDO] | §6 |
| Sai | Anunciante | Lead | Tabela `leads` + notificação interna | [CONSTRUÍDO] | §6 |
| Sai | Buscadores | URLs para indexar | IndexNow (rotina diária) | [CONSTRUÍDO] desde 02/12/2026 | §6 |
| Sai | Sistemas da Promo | Lead / pedido | — | — (não existe nem no plano: o sistema não consta da arquitetura aprovada) | §6 |

**Situação real hoje:**
- Em implantação: 12 produtos cadastrados, todos pendentes de moderação e sem imagem (02/12/2026); por isso o catálogo público ainda não mostra produto (§1).
- Em 02/12/2026 a produção dava erro 500 porque o backend apontava para um projeto Supabase inexistente. Foi corrigido pelo PR #4 (commit `9fec685`, 04/12) (§1, §8).
- Ação do dono pendente: trocar `service_role` e a senha do banco, que ficaram expostas num arquivo versionado (§8).

**Divergências entre o desenho-alvo e o código:** o sistema não consta da arquitetura aprovada. Se a Promo anunciar nele, os leads ficam presos no `/painel/leads` e não chegam ao Singu, ao Promo Lux nem ao Champions (§7, §8).

**Top lacunas para cumprir o papel:**
1. Decisão de negócio: o portal entra no ecossistema? Se sim, falta a ponte `leads` → Singu / Promo Lux (§8).
2. Trocar as credenciais expostas (§8).
3. Moderar os 12 produtos e subir as fotos (§8).
4. Cobrança dos planos e e-mail transacional ao anunciante (§8).

---

### People Hub V2 e My Place V2

**Dossiê completo:** [sistemas/People_Hub_V2.md](sistemas/People_Hub_V2.md)

**Papel (desenho-alvo do dono):** papel segundo o dossiê (não citado na decisão de 06/12): os dois foram "absorvidos" pelo Departamento Pessoal V3. O People Hub era o RH estratégico (avaliação, OKR, 1:1, PDI, sucessão, carreira, clima). O My Place era o autoatendimento do colaborador (ponto, férias, holerite, pedidos) (§1, §2). Decisão do dono (plano-D26/RN-31, 25–26/11): os dois entram no DP V3 sem perder nenhuma função e só são desligados depois de 100% de paridade conferida (V5-43).

**O que ele NÃO faz (fronteiras):**
- Nenhum dos dois faz folha, eSocial ou admissão legal (isso é do DP V3) (§2).
- Nenhum dos dois é consumido por outro sistema (grep) (§2).

**Quem usa:** papéis admin, gestor, colaborador (People Hub) e admin, gestor, user (My Place). Usuários reais: NÃO VERIFICADO (§5).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | https://people-hub-v2.vercel.app e https://my-place-v2.vercel.app (HTTP 200 em 06/12) |
| Repositório | `adm01-debug/People_Hub_V2` e `adm01-debug/My_Place_V2` (privados, não arquivados) |
| Supabase | People Hub `smcbyapunlwwukpoixrj`; My Place oficial `twdechwttlqtmmfzwapc`, mas o `config.toml` aponta `pwxaijahjuxnusrlkgic` (divergência) |
| Departamento dono | Departamento Pessoal e RH (pasta absorvida pelo DP no servidor) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| People Hub: desempenho e metas | Avaliação, calibração, 9-box, OKR, PDI, feedback | NÃO VERIFICADO (auditoria de 16/08: 80,7% implementado, automações desligadas) |
| People Hub: carreira e talentos | 1:1, sucessão, plano de carreira, banco de talentos, reconhecimento | NÃO VERIFICADO; **não existe no DP V3** |
| People Hub: API pública | Leitura de colaboradores, vagas e departamentos com token | [PARCIAL] consumidor NÃO VERIFICADO |
| My Place: autoatendimento | Ponto, férias, holerites, vales, documentos, reembolsos, empréstimos | NÃO VERIFICADO (equivalente no `/portal` do DP) |
| My Place: serviços internos | Reserva de salas, chamados, patrimônio, banco de ideias, FAQ | NÃO VERIFICADO; **não existe no DP V3** |

**Entradas e saídas:**
| Sentido | De / Para | Dado | Meio | Status | Fonte |
|---|---|---|---|---|---|
| Sai | Terceiros (não identificados) | Colaboradores, vagas, departamentos | `public-api` do People Hub | [PARCIAL] consumidor NÃO VERIFICADO | §2, §6 |
| Sai | Assinantes de webhook | Eventos | webhooks (People Hub e `integracoes-dispatcher` do My Place) | [PARCIAL] | §6 |
| Sai | Usuários | E-mails, resumo de notificações | `send-email`, `notificacoes-digest` (provedor não informado no dossiê) | [PARCIAL] | §6 |
| Entra/Sai | Departamento Pessoal V3 | Funções e dados a portar | — | [A CONSTRUIR] (plano-D26/RN-31); hoje nenhuma ligação entre os três bancos | §6; V5-43 |

**Situação real hoje:**
- A absorção existe só em documento: nenhum código foi portado ao DP V3 (0 commits, 0 ocorrências no grep) (§1).
- Repositórios ativos e apps no ar; Supabase ativo NÃO VERIFICADO; sem backup local dos dois bancos (§8).
- Últimos commits em 08/11/2026 (§7).
- Uma chave de serviço do My Place vazou em 24/11 e a rotação não foi confirmada (NÃO VERIFICADO) (§6).

**Divergências entre o desenho-alvo e o código:**
- "Absorvidos" pelo DP, mas continuam no ar com bancos próprios (§1).
- O My Place aponta para um projeto Supabase diferente do oficial no `config.toml` (§1).

**Top lacunas para cumprir o papel:**
1. Portar ao DP V3 os 12 itens que ele não tem (1:1, sucessão, carreira, banco de talentos, reconhecimento, patrimônio, salas, chamados, ideias, API pública, análise de sentimento, multi-idioma) antes de arquivar (§8).
2. Levantar se há dados reais nos dois bancos, para migrá-los ao DP (plano-D26/RN-31) (§1).
3. Confirmar a rotação da chave vazada do My Place (§6).
4. Só depois de 100% de paridade conferida (RN-31): arquivar repositórios e desligar os apps, seguindo a regra de não perder trabalho (§1, §8; V5-43).

---

### Promo Hub

**Dossiê completo:** [sistemas/Promo_Hub.md](sistemas/Promo_Hub.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** nenhum papel ativo. São duas coisas com o mesmo nome (§1, §2):
- (A) Monorepo PROMO-HUB (dez/2025): tentativa de juntar 12 sistemas num app só, com gamificação. Foi **abandonado** em favor de um repositório por sistema.
- (B) Promo_Hub_V1 (set/2026): protótipo Lovable de "Central de Operações 360°", um kanban de pedidos com **dados aleatórios** e sem banco.

**O que ele NÃO faz (fronteiras):** nada em produção. Acompanhar as etapas do pedido é papel do Promo Champions V2.1 (§2).

**Quem usa:** nenhum usuário (projeto abandonado e protótipo sem banco) (§1).

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | nenhuma encontrada (NÃO VERIFICADO) (§1) |
| Repositório | `adm01-debug/PROMO-HUB` (privado, último código em 19/01/2026); sem clone local (§1) |
| Supabase | (A) Lovable Cloud, id não anotado; (B) nenhum (§1) |
| Departamento dono | "(a preencher)" (§1) |

**Funcionalidades por módulo:**
| Módulo | O que faz (1 linha) | Status |
|---|---|---|
| (A) 12 módulos (tasks, sales, finance, gravações, store, zapp, loggi, hr…) + 42 edges | Suite unificada | [PARCIAL] abandonado (§3) |
| (B) Kanban `/` | Pedido anda Champions → Finance → Supply/Estoki → Fast → Loggi → Concluído, com timer aleatório | [PARCIAL] mock (§3, §4) |

**Entradas e saídas:** (A) Bitrix24, Evolution API e ElevenLabs, abandonados; (B) só rótulos dos sistemas, [A CONSTRUIR] (§6).

**Situação real hoje:** pastas do servidor vazias, sem requisito escrito. Ficaram pendentes cerca de 18.349 linhas de melhorias do monorepo a migrar (principalmente para o Zapp); se isso foi feito: NÃO VERIFICADO (§1, §2, §8).

**Divergências entre o desenho-alvo e o código:** o protótipo B conflita com o Champions (torre de controle do pedido) e omite Design/OS e a logística de entrada e triagem (§8).

**Top lacunas para cumprir o papel:**
1. Registrar como descontinuado e conferir se a migração das ~18 mil linhas para o Zapp aconteceu (§8).
2. Se a ideia da "torre de controle" for útil, levá-la para dentro do Champions (§8).

---

### Bitrix24 (a aposentar)

**Dossiê completo:** [anexos/BITRIX24-LINHA-DO-TEMPO.md](anexos/BITRIX24-LINHA-DO-TEMPO.md)

**Papel (desenho-alvo do dono):** nenhum no fluxo futuro. Vai ser aposentado; os sistemas próprios passam a conversar direto.
Modo decidido: "arquivo só-leitura", e nada migra como dado de processo (dossiê cabeçalho; [plano de desligamento do Bitrix §1, BX-14 e §D]).

**O que ele NÃO faz mais (fronteiras):** cada funil/SPA já tem um sistema próprio de destino — todos [A CONSTRUIR] segundo o
dossiê §6 (se o substituto já funciona, quem diz é o dossiê de cada sistema).
| Bitrix (funil/SPA) | Sistema que substitui |
|---|---|
| Lead, telefonia, e-mail, Whatcrm | Singu V2 (leads) + Hello V3 (telefonia) + Zapp Web V2 (WhatsApp/e-mail) |
| Empresas, Stakeholders, Fornecedores, Transportadoras, Concorrentes | Singu V2 / Promo Lux V2 |
| Orçamento, Item Orçamento, Cotações Comercial | Promo Gifts V4 |
| Artes Criação 1114, Fechamento O.S. 1118 | Promo Design V2 |
| Negócio funil 30, Item Negócio 2054, Visão 360º, pós-venda, Follow Up | Promo Champions V2.1 |
| Análise Cadastro 2006 (crédito), Contas a Pagar/Receber, NF, Boleto, Controladoria | Promo Finance V2 |
| Compras 2.0 (2212, 2216, 2226) e Compras antiga | Promo Supply V2 |
| Logística (1452, 1218, 1222, 1230, 1234, 1226) | Loggi Flow V2 |
| Lalamove 1690 | Lalamove V2 |
| Expedição 1502/1506/1510, Recebimento 2178, Armazenagem 2186 | Estoki V2 |
| Gravação (20 SPAs), Manuseio 1518 | Fast Gravações V2 |
| DP, RH, Produtividade, Limpeza | Departamento Pessoal V3 |
| Bot Lia | Fator X V2 |
| Tecnologia/Processos (8 SPAs) | nenhum ("fora do escopo / apagar") |

**Quem usa:** na prática de 2024–2026, quase todos os cargos de Rio Verde (ORGANOGRAMA.md §0 item 7).

**Endereço:** portal `promobrindes.bitrix24.com.br`. Pasta do servidor marcada "Bitrix24 (sera aposentado)" em 01/12/2026
(dossiê §1).

**O que existe lá (retrato 25–27/11/2026, dossiê §1):** 124 SPAs em 19 seções, 452 funis (211 nunca configurados), 3.263
etapas, 2.566 campos, 170 BizProc, 20 robôs de etapa em 14 funis, 0 gatilhos, 7.172 itens em SPA (76% cadastro).
Dos 170 BizProc, 156 foram reescritos por IA em novembro/2026 (nome termina em "(Claude)"); 5 modelos "ZZ Sonda" no Orçamento
(4844, 4846, 4848, 4850, 4854) são só de teste (V6-B-02). As regras são do dono; a camada de automação foi reescrita por IA.

**Situação real hoje:**
- Os cartões dos kanbans de processo **eram teste**; a operação real corria em grupo de WhatsApp e planilhas (dossiê §1).
- Dado real e volumoso = só cadastro: 51.916 empresas, 7.868 contatos, 591 fornecedores; e **leads vivos**: telefonia (5 linhas) e
  e-mail criam ~17 leads por dia útil; 19.102 parados em "Não designado" (dossiê §1 e §2.1).
- Última movimentação de processo em SPA: 10/05/2026 (dossiê §1).
- O Bitrix é a **especificação do processo** que o dono desenhou (etapas, regras, responsáveis), mais do que retrato do que a
  empresa executava (dossiê §1).

**Divergências entre o desenho-alvo e o código:**
- 12 sistemas ainda têm alguma ligação com o Bitrix24: 10 com funções próprias (Champions, Gifts, Singu, Lux, Zapp, Finance,
  Fast, Loggi, Lalamove, DP V3), o Fuxico (escreve no Bitrix ao criar lead) e o Design (via n8n). O Hello só lê contatos.
  Quais ainda gravam dados no dia a dia: NÃO VERIFICADO; pela leitura do código, Champions, Gifts e Fuxico gravam. Lista na
  Parte 7, §4 (dossiê §6; V3-C-03, E-05).
- O plano de desligamento registrava "um script cria negócios a cada 2 s" ([plano de desligamento do Bitrix, BX-04/BX-05], dossiê §6);
  na conferência ao vivo de 06/12 isso não aparece — só 75 negócios alterados em lote em 06/11, nenhum criado (V3-S-05).

**O que ainda não tem substituto (dossiê §7):**
1. Tecnologia/Processos (acessos, auditoria, backup, compras de TI): sem sistema.
2. Assinatura eletrônica de documentos e listas com aprovação (despesas, viagem): sem destino — NÃO VERIFICADO.
3. Tarefas do Bitrix (17 abertas): substituto não nomeado (Task Gifts é candidato — NÃO VERIFICADO).
4. Telefonia: depende da operadora/tronco do Hello V3 (decisão plano-D29 pendente).
5. Passagem física Expedição Entradas → Triagem → Gravação → Manuseio → Saídas: nunca teve robô; destino Estoki + Fast.
6. Regras que nunca existiram e precisam ser construídas: O.S. antes da compra para fabricado, parcelamento na análise de
   crédito, motivo de perda do orçamento, régua de cobrança, formalização do pedido com o cliente (removida em 2025).

---

### Ideias de Novos Sistemas (pasta do servidor)

**Dossiê completo:** [sistemas/Ideias_de_Novos_Sistemas.md](sistemas/Ideias_de_Novos_Sistemas.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** não é sistema. É uma planilha (`Sistemas 2027\Sistemas - 2027.xlsx`, 03/08/2026) com 2 ferramentas de TI para agentes de IA (§1, §2).

**O que ela NÃO faz (fronteiras):** não registra nenhuma ideia de sistema de negócio (vendas, compras, produção, logística). Essas ideias estão espalhadas no Acervo-IA e nas pastas `01 - Ideias e Requisitos` de cada sistema (§4).

**Quem usa / endereço / banco:** sem repositório, sem Supabase, sem usuário. Departamento dono: não informado no dossiê (§1).

**Conteúdo:**
| Item | Função | Status |
|---|---|---|
| Graphify | Memória de contexto dos repositórios | [CONSTRUÍDO] em uso (`graphify-out/` em vários repos, rotina noturna) (§3) |
| OmniRoute | Roteador de LLMs para economizar tokens | Descartado: removido dos `config.yaml` em 08/10/2026 (§3) |

**Lacuna:** se o dono quiser uma lista de ideias de negócio, ela ainda não existe nesta pasta (§4).

---

### hermes-promo

**Dossiê completo:** [sistemas/hermes-promo.md](sistemas/hermes-promo.md)

**Papel (papel segundo o dossiê, não citado na decisão de 06/12):** infraestrutura do **agente Hermes**, um bot no Slack que roda na VPS AtomicaBR (Docker Swarm, modelo DeepSeek v4-flash) e opera a infraestrutura via MCPs: Portainer, Supabase, GitHub, Cloudflare. **Não é sistema de negócio** e não participa do fluxo orçamento → entrega (`README.md:1-30`).

**O que ele NÃO faz (fronteiras):** nada do fluxo comercial ou operacional.

**Quem usa:** não informado no dossiê.

**Endereço, repositório e banco:**
| Item | Valor |
|---|---|
| Produção | Container na VPS AtomicaBR (URL não informada no dossiê) |
| Repositório | `adm01-debug/hermes-promo` (privado), `main` `3ef4be8` de 18/08/2026 |
| Supabase | não informado no dossiê |
| Departamento dono | não informado no dossiê |

**Situação real hoje:** o dossiê só identifica o sistema, por **ordem do dono de não trabalhar nele**. Funcionalidades, integrações e uso: não levantados.

**Lacunas:** nenhuma ação proposta (ordem do dono).

---

## 9. Sistemas e repositórios sem ficha completa

Cinco sistemas ou repositórios existem e não tinham ficha (V3-L-01, L-02). Ficha curta: o que se sabe, com fonte.

### Singu V1

- **Papel:** versão antiga do Singu ("SINGU CRM — Sistema de Inteligência Relacional"), criada em 10/05/2026 no Lovable Cloud, com os mesmos módulos comportamentais do V2. Foi substituída pelo Singu V2, que é o dono do cadastro de empresas e contatos. Banco próprio `rqodmqosrotmtrjnnjul`, diferente do V2 (`pgxfvjmuubtbowutlide`).
- **Situação de construção:** [CONSTRUÍDO, SEM TESTE] — o código está completo no repositório `adm01-debug/Singu_V1` (último commit `488d5154`, 01/12/2026, correção de dependência). Se ainda roda algo nele (app no ar, banco, rotinas agendadas): NÃO VERIFICADO. O plano de 26/11 registra que um agente trabalhou nele por engano em 22–23/11.
- **Destino:** arquivar, depois de conferir que nada roda nele (app, banco e rotinas).
- **Fonte:** `~/projetos/Singu_V1` (`README.md`, `AGENTS.md:26`, `supabase/config.toml:1`, `git log`); dossiê Singu V2 §10.1; V3-L-01.

### promo-site-porto

- **Papel:** NÃO VERIFICADO. Pelo nome e pelas pastas, é um site WordPress com o tema Porto. O LEIA-ME do servidor ainda aponta o site Promo Brindes para essa versão WordPress/Porto (ficha Promo Brindes V1, seção 6).
- **Situação de construção:** — (sem código). Não é repositório git. A pasta `~/projetos/promo-site-porto`, criada em 01/12/2026, só tem pastas vazias (`php/uploads.ini`, `wp-content/mu-plugins/promo-sync.php`, `wp-content/themes/porto-child`), sem nenhum arquivo.
- **Destino:** decisão do dono. O site público do desenho-alvo é o Promo Brindes V1.
- **Fonte:** `ls -la ~/projetos/promo-site-porto` (06/12); ficha Promo Brindes V1 (dossiê §8); V3-L-01.

### Zapp Web V3

- **Papel:** linha paralela "self-hosted" do Zapp: plataforma de atendimento com WhatsApp, IA e CRM. Nasceu em 20/05/2026. Roda na VPS AtomicaBR: produção `https://zapp.atomicabr.com.br`; banco Supabase próprio na VPS (schema `zapp`, 312 tabelas; dados de WhatsApp no schema `evo`); WhatsApp pela Evolution `wpp2` do Evolution API Stack. Banco e número de WhatsApp são diferentes dos do Zapp Web V2.
- **Situação de construção:** [CONSTRUÍDO] — no ar e com operação registrada no `ESTADO.md` (até 15/10/2026). Último commit `bf7c175dd` em 01/12/2026. Se tem usuários ativos e se atende o mesmo número do V2: NÃO VERIFICADO.
- **Destino:** o dossiê do Zapp registra o V2 como a versão definitiva (decisão do dono). A relação formal V2 × V3 (desligar, fundir ou manter) está pendente com o dono. Proposta (V3-L-08): manter o V2 como dono da comunicação até o V3 ter ficha e plano aprovados — vai para a Parte 10.
- **Fonte:** `~/projetos/Zapp_Web_V3` (`README.md`, `ESTADO.md`, `supabase/config.toml`, `git log`); dossiê Zapp Web V2 §10; V3-L-01, L-08.

### Evolution API Stack

- **Papel:** infraestrutura da Evolution API (o servidor de WhatsApp) na VPS AtomicaBR: instância `wpp2`, fila RabbitMQ, consumidor que grava as mensagens no banco (schema `evo`), vigias, backup e painéis de monitoramento. Atende o Zapp Web V3 e 4 automações n8n de alerta que mandam WhatsApp direto pela `wpp2` (V4-09). O Zapp Web V2 usa **outra** Evolution: a Evolution GO na VPS Hostinger, instância `PRINCIPAL`. Vários sistemas mandam WhatsApp direto por "Evolution" (DP, Visão, Sentinela, Singu, Loggi e outros); qual das duas cada um usa: NÃO VERIFICADO.
- **Situação de construção:** [CONSTRUÍDO] — infraestrutura em operação. Repositório `adm01-debug/Evolution_Api_Stack`, último commit `0127c55` em 30/11/2026.
- **Destino:** continua como servidor de WhatsApp. No desenho-alvo, **só o Zapp fala com ele**; os demais sistemas pedem o envio ao Zapp. Há ordem do dono de **não trabalhar nesse repositório** (só ler e reportar).
- **Fonte:** `~/projetos/Evolution_Api_Stack` (`README.md`, `git log`); dossiê Zapp Web V2 §11; V3-L-01; V4-09.

### Painel Financeiro da VPS

- **Papel:** o sistema financeiro que a empresa usa hoje, fora dos repositórios. É onde a NF (n8n "Nota Fiscal | Painel Financeiro" + Bling, 3 contas) e os pagamentos reais acontecem. Endereço `financeiro.atomicabr.com.br`, banco Supabase na própria VPS (schemas `financeiro` e `vendas`). Guarda vendas, parcelas, notas, pagamentos diários, vales e empréstimos (contexto: ~5.256 parcelas, ~3.281 vendas, ~1.278 NFs, ~2.960 pagamentos diários, 212 vales, 44 empréstimos).
- **Situação de construção:** [CONSTRUÍDO] — em operação com dado real (leitura ao vivo de 26/11, V5-08). Telas, regras completas e dono: NÃO VERIFICADO.
- **Destino:** substituído pelo Promo Finance V2 na onda 4 da Parte 9. Antes, o Finance absorve as regras dele (plano-D30): aprovação de pedido pelo Financeiro, alteração de valor, liquidação e prorrogação de parcela, unificação de pedidos irmãos, NF ligada a vários pedidos, NF de simples remessa ao aprovar o frete (plano 16 §11.2). Na troca, migram só os títulos em aberto (plano-D31) e o banco antigo fica como arquivo de leitura (plano-D23).
- **Fonte:** V5-08; V3-L-02; dossiê Promo Finance V2 §1 e §3.2 (FI-35, FI-43..53).

---


---

# PARTE 7 — MATRIZ DE INTEGRAÇÕES

> Manual do Ecossistema Promo Brindes · retrato de **06/12/2026**.
> Fonte: os dossiês de cada sistema (pasta `sistemas/`). Na versão 1.1, as setas foram conferidas contra as validações V1 a V6
> de 06/12 (leitura de código, de banco e do servidor, sempre só leitura) e contra as PRs abertas (`gh pr view`).
> O que segue sem prova continua **NÃO VERIFICADO**. Nenhum sistema está em produção: todos estão em implantação, e tabela
> vazia não é falha.

## Resumo em 9 linhas

1. Nenhuma integração foi exercitada de ponta a ponta, na ida e na volta. A mais adiantada é o crédito Champions ⇄ Finance
   [PARCIAL]: a ida está construída e foi exercitada em teste (160 análises de teste, de 01 a 06/12); a volta da decisão ao
   Champions está construída e nunca foi testada. Outras três estão construídas pela metade [PARCIAL]: o item do pedido vai do
   Champions ao Supply, mas sem valor nem prazo e sem volta; a O.S. pronta do Design cria ordem no Fast, mas sem o arquivo; o
   Gifts lê clientes do Singu, e o vínculo do Zapp com o Singu está construído, mas parado à espera de 2 segredos (DD-23). O
   envio Design → Supply foi construído e desligado de propósito em 03/12. (V1-D-01; V2-OP-01; V3-C-01)
2. A entrada do pedido tem **[DEFEITO]**: o Gifts envia o orçamento ao banco **antigo** do Champions e só com o cabeçalho
   (`Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16`). Hoje nenhum orçamento vira pedido sozinho
   (dossiê Gifts §6.1; Champions §6.1, §8.1). **Em andamento:** a venda aprovada indo do Champions para o contas a receber do
   Finance está em duas PRs abertas (Champions #1079 e Finance #770, 06/12).
3. **Nenhuma etapa volta ao Champions** (compra, O.S., triagem, gravação, NF, frete, entrega). O Champions não consegue
   cumprir "acompanhar a etapa do pedido" (dossiê Champions §8.3).
4. O que mais funciona entre sistemas é **leitura direta do banco de outro sistema**, não evento: Gifts e Zapp leem o
   Singu; Brindes V1, Sicoob, Estoki, Design e Premium leem o catálogo do Gifts.
5. O ramo O.S. existe pela metade. O Design manda a O.S. fechada ao Fast [PARCIAL]: foi exercitado (prova em 24/11), mas
   vai sem arte e sem número do pedido. O envio ao Supply foi desligado de propósito em 03/12 (dossiê Design §6.2; V2-OP-02).
6. **12 sistemas** ainda têm alguma ligação com o Bitrix24 (§4). Pela leitura do código, Champions, Gifts, Fuxico e Hello têm
   código que grava nele; quais gravam no dia a dia: NÃO VERIFICADO (V3-C-03).
7. Pelo menos 9 sistemas têm código para mandar WhatsApp sem o Zapp: Singu, Champions, Fator X, DP, Sentinela, Visão, Loggi e
   Match, mais o Lalamove como reserva; o site Promo Brindes V1 tem envio pela API oficial da Meta pronto e desligado; 4
   automações n8n de alerta mandam direto pela Evolution. Somando e-mail, SMS, voz e avisos: 89 envios em 30 sistemas ou
   fluxos (§5).
8. Dos 39 eventos da malha-alvo pedido→entrega: 1 [CONSTRUÍDO], 1 [CONSTRUÍDO, SEM TESTE], 14 [PARCIAL], 1 [DEFEITO] e 22
   [A CONSTRUIR] (§3).
9. **Chaves de administrador entre sistemas:** o Gifts guarda a chave de administrador do Singu; o Sentinela passou, em 06/12,
   a copiar Singu, DP e Gifts com as chaves de administrador deles (a cópia do Singu tem [DEFEITO]); o portal Sicoob grava no
   Singu. Ver Parte 9 (alertas) (V4-02, V4-03, V1-C-01).

## Como ler

- **Status (5 marcas):** **[CONSTRUÍDO]** existe no código e já foi exercitado (teste, dado de teste ou execução registrada) ·
  **[CONSTRUÍDO, SEM TESTE]** existe no código, nunca exercitado de ponta a ponta · **[PARCIAL]** parte construída, o texto diz o
  que falta · **[A CONSTRUIR]** só no plano · **[DEFEITO]** construído, mas o código faz a coisa errada (o texto diz o quê e
  onde) · **NÃO VERIFICADO** = sem prova. "— não existe (nem no plano)" = ninguém pediu essa ligação.
- **Numeração:** DD-nn = decisão da Parte 10; plano-Dnn = decisão de plano antigo; RN-nn = regra do dono.
- **Meio** (como o dado viaja):
  - **edge function** = rotina no servidor;
  - **webhook** = aviso automático por HTTP;
  - **outbox** = fila de saída com reenvio;
  - **cron** = rotina agendada;
  - **leitura direta de banco** = um sistema consulta o banco do outro;
  - **n8n** = automação externa na VPS.
- **Evidência:** `Sistema §N` = seção N do dossiê daquele sistema (em `sistemas/`). `arquivo:linha` = arquivo do
  repositório citado pelo dossiê. "linha N do dossiê" = linha do próprio arquivo do dossiê.
  Abreviações: DP = Departamento Pessoal V3.

---

## 1. Integrações entre sistemas próprios

**Em uma frase:** é a lista de quem passa o quê para quem entre os sistemas da casa; quase toda seta ainda está pela metade, e a maior parte do que já anda é um sistema lendo o banco do outro.

Todas as ligações citadas nos dossiês, inclusive as só planejadas e as quebradas. É uma linha por sentido, em ordem de
origem. Quando as duas pontas descrevem a mesma ligação, ficou uma linha só, com as duas fontes.

| Origem | Destino | Dado ou evento | Meio | Status | Evidência |
|---|---|---|---|---|---|
| (emissor desconhecido) | Promo Champions V2.1 | Orçamento "V4 legado" → `quotes` (sem itens) | webhook `receive-quote-sync` sem `x-webhook-event` (segredo `QUOTE_SYNC_WEBHOOK_SECRET`) | [PARCIAL] — emissor atual NÃO VERIFICADO | Champions §6.1 (porta B) |
| (origem não informada no dossiê) | Promo Design V2 | `acesso.provisionar` (provisionar acesso; login Google Workspace) | — | [A CONSTRUIR] S-13/plano-D36 | Design §8 item 11 |
| (sem emissor) | Promo Champions V2.1 | Orçamento completo com itens e PDF → cliente + cotação + venda | webhook `receive-quote-webhook` (`QUOTE_SYNC_API_KEY`) | [PARCIAL] — nenhum arquivo do Gifts chama; `quote_sync_logs` = 0 | Champions §6.1 (porta C), §8.1 |
| Brindes Sicoob V2 | Promo Champions V2.1 | Pedido Sicoob (aprovado/consolidado) | — | — não existe, nem no plano de 100 etapas do portal; o desenho-alvo exige | Brindes_Sicoob_V2 §2, §6 Saídas, §8.1 |
| Brindes Sicoob V2 | Promo Design V2 / Promo Finance V2 / Promo Supply V2 / Fast Gravações V2 / Estoki V2 / Loggi Flow V2 / Lalamove V2 | Arte, pagamento/NF, compra, gravação, estoque, envio | — | — não existe (nem no plano): o portal registra tudo à mão, por conta própria | Brindes_Sicoob_V2 §6 Saídas, §7 |
| Brindes Sicoob V2 | Promo Gifts V4 | Orçamento | — | — não existe (nem no plano): o orçamento usa motor copiado do Gifts, sem sincronia | Brindes_Sicoob_V2 §8.3 |
| Brindes Sicoob V2 | Singu V2 | Insert/update de empresa/contato | `crm-db-bridge` aceita escrita | [DEFEITO] — a ponte do portal grava, altera e apaga empresas, contatos, endereços, fornecedores e transportadoras direto no banco do Singu, para os papéis admin e dev. Contraria a regra do dono (só o Singu grava o cadastro de empresas). Se alguém já usou: NÃO VERIFICADO | V1-C-01; `Brindes_Sicoob_V2/supabase/functions/crm-db-bridge/index.ts:267-270,1280`; `_shared/portal-access-policy.ts:6,148-153` |
| Brindes Sicoob V2 | Zapp Web V2 | Aviso por WhatsApp | Canal `whatsapp` na fila de notificação | [PARCIAL]: canal existe, envio real não encontrado | Brindes_Sicoob_V2 §6; `dispatch-notification-queue/notification-channels.ts:6,26` |
| Brindes Web V1 | Promo Champions V2.1 / Promo Gifts V4 / Singu V2 / Promo Lux V2 / Zapp Web V2 | Lead/pedido | — | — não existe (nem no plano) | Brindes_Web_V1 §2, §6 |
| Cérebro | qualquer sistema de negócio | — | — | — nenhuma ligação prevista | Cerebro §3 |
| Departamento Pessoal V3 | Fator X V2 | Colaborador e cargo | rotina de espelho | [A CONSTRUIR] regra escrita, rotina não existe | DP V3 §2, §6.2; `Fator_X_V2/AGENTS.md:122-126` |
| Departamento Pessoal V3 | Hello V3 | Funcionários, ramais e ausências (`funcionario.atualizado`, `funcionario.ausencia`) | Evento assinado (HE-03, DP-07) | [A CONSTRUIR] zero código | Hello §6, §8 item 3; DP V3 §6 (linha 54 do dossiê DP: "nenhum consome") |
| Departamento Pessoal V3 | Multiplixe V2 | Lista de usuários (provisionamento) | — | [A CONSTRUIR] (plano-D36/DP-08) | Multiplixe §8 |
| Departamento Pessoal V3 | Promo Champions V2.1, Zapp Web V2, Fuxico V2 | Colaboradores, cargos, departamentos | — | [A CONSTRUIR] (fronteira esperada); nenhum consome | DP V3 §2 (tabela de fronteiras), §6.2 |
| Departamento Pessoal V3 | Promo Finance V2 | Total da folha | — (hoje digitação ou CSV) | [A CONSTRUIR] | DP V3 §2; `Promo_Finance_V2/src/components/tributario/historico/FolhaTab.tsx:47-61` |
| Departamento Pessoal V3 | Qualquer sistema assinante | `colaborador.criado` e outros | webhook de saída `disparo-webhooks` (HMAC) | [PARCIAL] — o envio assinado existe; falta um evento do DP chamá-lo e falta sistema assinante | DP V3 §6.2; `supabase/functions/disparo-webhooks/index.ts:2-41` |
| Departamento Pessoal V3 | Sentinela V2 | Colaborador, cargo, departamento, gestor, admissão/desligamento (CPF mascarado) | leitura direta de banco: Sentinela `sync-fonte-externa` lê a view `vw_colaboradores_completo` do DP e grava `colaboradores_espelho` | [PARCIAL] — cópia criada em 06/12 (PR #546; colunas corrigidas na PR #547), usando a chave de administrador do DP (`DP_SERVICE_KEY`); falta o agendamento (não existe no repositório); não alimenta `employees`. Com isso, "nenhum sistema lê o DP" deixou de ser verdade | V4-03; `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41,232`; `20261207020000_sincronizacao_fontes_externas.sql:9-139` |
| Departamento Pessoal V3 | Task Gifts V2 | Colaboradores, cargos, departamentos | — | [A CONSTRUIR] (DP-05 "mestre de funcionários"); hoje cadastro próprio | Task Gifts §2, §6.1; DP V3 §2 |
| Departamento Pessoal V3 | Todos os sistemas | Revogação de acessos no desligamento | — | [A CONSTRUIR] (etapa "revogação de acessos" existe só dentro do DP) | DP V3 §4.6, §8 |
| Departamento Pessoal V3 | Visão V2 | Colaboradores, cargos, departamentos | — | [A CONSTRUIR] só no desenho do dono (06/12); dossiê: "não existe e não está planejado em nenhum doc" | Visão §6 Entradas, §8 |
| Estoki V2 | Fast Gravações V2 | `triagem.ok` — material liberado para gravar | — | [A CONSTRUIR] ES-08 / FA-01 | Estoki §6.1; Fast §6 #5 |
| Estoki V2 | Loggi Flow V2 | Romaneio pronto abre a coleta (`romaneio.pronto`) | — | [A CONSTRUIR] ES-17 | Estoki §6.1; Loggi_Flow_V2.md (linha 336) |
| Estoki V2 | Promo Champions V2.1 | Status / pedido completo | — | [A CONSTRUIR] ES-13 | Estoki §6.1, §8 |
| Estoki V2 | Promo Finance V2 | `triagem.ok` libera a 2ª parcela ao fornecedor | — | [A CONSTRUIR] ES-08. Regra do dono RN-21: o saldo do fornecedor só é pago depois que a triagem aprova o material | Estoki §6.1; V5-04 |
| Estoki V2 | Promo Supply V2 | Recebimento conferido | — | [A CONSTRUIR] SU-30 | Supply §6 |
| Estoki V2 | Promo Supply V2 / Promo Champions V2.1 | Divergência e devolução | — (hoje só e-mail manual ao fornecedor) | [A CONSTRUIR] ES-05 | Estoki §3.3, §6.1 |
| Fast Gravações V2 | Estoki V2 | Retorno gravado; `manuseio.concluido` | — | [A CONSTRUIR] ES-03 / FA-08 / FA-10 | Estoki §6.1; Fast §6 #5 |
| Fast Gravações V2 | Promo Design V2 | `os.aceita` / `os.devolvida` (aceite técnico do líder da técnica, ou devolução com motivo) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §2, §5 (regra do dono, 06/12/2026) |
| Fast Gravações V2 | Promo Design V2, Promo Champions V2.1 | `receita.aprovada` (ficha técnica versão X + fórmula da cor + arte, para a recompra) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §2, §5 (regra do dono, 06/12/2026) |
| Fast Gravações V2 | Promo Gifts V4 | `ftpt.ajuste_proposto` (o lote mostrou que a ficha técnica precisa mudar; o líder técnico aprova e nasce nova versão) | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §2, §5 (regra do dono, 06/12/2026) |
| Fast Gravações V2 | Loggi Flow V2 | coleta fornecedor→gravadora e gravadora→Expedição (`gravacao.redirecionada`) | evento | [A CONSTRUIR] (LO-11) | Loggi §6.3 |
| Fast Gravações V2 | Promo Champions V2.1 | Início, peça piloto, conclusão, problema e perdas | — | [A CONSTRUIR] FA-06 / FA-10 | Fast §6 #4 |
| Fast Gravações V2 | Promo Finance V2 | Requisição de insumos de gravação | — | [A CONSTRUIR] FA-07 | Fast §8.2 |
| Fast Gravações V2 | Promo Supply V2 | Perdas acima da tiragem abrem reposição; saldo redirecionado a gravadora externa | — | [A CONSTRUIR] FA-06 / FA-14 | Fast §6 #8 |
| Fast Gravações V2 / Promo Supply V2 | Promo Design V2 | Confirmação "arquivo recebido" / pedido de correção | — | [A CONSTRUIR] DE-05, FA-02 | Design §6.1; Fast §8.2 |
| Fast Gravações V2, Estoki V2, Loggi Flow V2, Lalamove V2, Promo Finance V2 | Promo Champions V2.1 | Etapas do pedido (gravação, triagem, faturamento, despacho, entrega) | — | [A CONSTRUIR] — `preparing/shipped/delivered` sem produtor | Champions §4.4, §6.8, §8.3 |
| Fator X V2 | Departamento Pessoal V3 / Singu V2 / Promo Gifts V4 | Espelho por rotina com `external_ref` | — | [A CONSTRUIR]: sem tabela, cron nem edge | Fator_X_V2 §8.1 item 1 |
| Fator X V2 | Promo Champions V2.1, Promo Supply V2, Loggi Flow V2, Promo Finance V2, Departamento Pessoal V3, Promo Lux V2, Promo Design V2, Estoki V2, Task Gifts V2, Zapp Web V2 | — | — | — nenhuma ligação no código (0 referências na `main` de cada um) | Fator_X_V2 §0.7, §6.2 |
| Fator X V2 | Promo Gifts V4 | Edição, criação e exclusão de `products` | Escrita direta (`datahub-query`) | [DEFEITO] — o DataHub tem telas para editar, criar e apagar produtos do Gifts, conferindo só se a pessoa está logada. Usa a chave pública do destino, que o Gifts recusa para gravar; se grava de fato: NÃO VERIFICADO. Contraria a regra "o Gifts é a fonte única de produto" | Fator_X_V2 §8.2; `datahub-query/index.ts:810-885`; V4-01 |
| Fator X V2 | Sales Machine V1 | Texto/análise gerada pelo agente | Resposta HTTP das edges | [PARCIAL] | Fator_X_V2 §6.2 |
| Fator X V2 | Sales Machine V1 | Eventos `agent.reply`, `agent.tool_call`, `agent.handoff` | Webhook `webhooks/fatorx` (receptor existe no Sales Machine) | NÃO VERIFICADO: o dossiê do Fator X não mostra emissor desse webhook | Sales_Machine_V1 §3 (rota `webhooks/fatorx`) |
| Fator X V2 | Singu V2 | Edição, criação e exclusão de empresas e satélites | Escrita direta pela edge `datahub-query` (`update_field`, `batch_update`, `create_record`, `delete_record`), sem checar papel | [DEFEITO] — mesmas telas do DataHub, também sobre um RH antigo e um banco antigo de WhatsApp; sem checar papel e sem registrar quem alterou. Com a chave pública do Singu a gravação é recusada; se grava de fato: NÃO VERIFICADO. Contraria a regra "só o dono grava" | Fator_X_V2 §0.3, §3.2, §6.2; `datahub-query/index.ts:262-280,665-885`; V4-01 (`datahub-query/index.ts:704,781,844,877`) |
| Fuxico V2 | Promo Champions V2.1 / Promo Supply V2 | E-mail aberto, clicado, encaminhado | — | [A CONSTRUIR] — só no desenho-alvo de 06/12; 0 referências no código. A DD-03 (06/12) substitui o plano-D8/FU-01, que mandava aposentar o Fuxico: o Fuxico fica e liga o Gmail ao Champions e ao Supply | Fuxico §6, §8 itens 1-2; V3-C-04; V5-45 |
| Fuxico V2 | Sales Machine V1 | Eventos de abertura e clique | Webhook genérico do Fuxico (`webhook-dispatch`) → `webhooks/fuxico` no Sales Machine | [PARCIAL] código existe nas duas pontas; configuração NÃO VERIFICADA | Sales Machine §3 (linha 85); Fuxico §6 (`webhook-dispatch`) |
| Fuxico V2 | Singu V2 | Engajamento do contato | — | [A CONSTRUIR] — 0 referências no código | Fuxico §6 |
| Hello V3 | Promo Champions V2.1 | `lead.criado (origem=telefone)` quando há ligação recebida ou perdida | Outbox HMAC (HE-01/HE-02, plano-D8) | [A CONSTRUIR] 0 referências | Hello §6, §7 |
| Hello V3 | Singu V2 | Fim de ligação vira registro no contato, com resumo e classificação por IA | Outbox HMAC (HE-02) | [A CONSTRUIR] 0 referências a Singu no código | Hello §6, §8 item 2 |
| Hello V3 / Singu V2 | Singu V2 | Fim de ligação e classificação de conversa vindos do Zapp e do Hello (não mais do Bitrix/Evolution) | Eventos (SI-10) | [A CONSTRUIR] | Singu §8.3 |
| Lalamove V2 | Estoki V2 | coleta concluída → recebimento (sempre via Loggi) | evento | [A CONSTRUIR] (LA-07) | Lalamove §6.2 |
| Lalamove V2 | Loggi Flow V2 | `corrida.status` | evento | [A CONSTRUIR] (LA-06) | Lalamove §6.2 |
| Lalamove V2 | Promo Champions V2.1 | status da entrega para pós-venda | evento | [A CONSTRUIR] (LA-06) | Lalamove §6.2 (Champions só tem comentário de CSS) |
| Lalamove V2 | Zapp Web V2 | Avisos a motorista, fornecedor e contato de entrega | Canal `_shared/channels/zapp.ts` → `${ZAPP_API_URL}/messages/send-text` e `/send-media` | [DEFEITO] esses endpoints não existem no Zapp; sem `ZAPP_API_URL` o Lalamove cai na Evolution direta | Zapp §6.3; `Lalamove_V2/supabase/functions/_shared/channels/zapp.ts:1-12` |
| Lalamove V2 | banco externo `doufsxqlfjyuvxuezpln` | fornecedores e filiais para endereço de coleta | leitura direta de banco (`external-companies`) | [PARCIAL]; a qual sistema pertence NÃO VERIFICADO | Lalamove §1, §6.2 |
| Loggi Flow V2 | Estoki V2 | `coleta.realizada` cria o recebimento (Lalamove sempre via Loggi, LA-07) | — | [A CONSTRUIR] ES-01 | Estoki §6.1; Lalamove_V2.md (linha 473) |
| Loggi Flow V2 | Lalamove V2 | `corrida.solicitada` | evento assinado | [A CONSTRUIR] (LA-01). Decidido pelo dono em 25–26/11 (plano-D2): o Loggi decide e cota, o Lalamove executa. Hoje o Loggi chama a API da Lalamove direto (integração duplicada) | Loggi §6.3; Lalamove §6.2; V5-01 |
| Loggi Flow V2 | Promo Champions V2.1 | status da entrega (em rota, risco, atraso), `pedido.entregue` + comprovante | evento | [A CONSTRUIR] (LO-20/21/22) | Loggi §6.3, §8 |
| Loggi Flow V2 | Promo Finance V2 | pedido de NF conforme `modo_fiscal`; consumo de `nf.autorizada` | evento | [A CONSTRUIR] (LO-12/13, FI-37) | Loggi §6.3; Finance §8.1 |
| Loggi Flow V2 | Promo Finance V2 | pedido de pagamento de frete | evento | [A CONSTRUIR] (LO-24) | Loggi §7.4 |
| Loggi Flow V2 | Zapp Web V2 | Cotação e status por mensagem ("via ZAPP, nunca Evolution direto", LO-08) | — | [A CONSTRUIR] hoje o Loggi usa a Evolution direto | Zapp §6.4; Loggi §6 (linha 352 do dossiê Loggi) |
| Loggi Flow V2 | outro projeto Supabase | ponte admin | `external-db-bridge` | [PARCIAL]; destino NÃO VERIFICADO | Loggi §3.2 |
| Match | Departamento Pessoal V3 | Candidato contratado → admissão | — | — não existe (o botão `iniciar_onboarding` é só rótulo). O DP V3 tem recrutamento próprio | Match §2, §6, §8.2; Departamento_Pessoal_V3 §(Recrutamento) |
| Multiplixe V2 | Champions, Singu, Zapp, DP V3 | — | — | — nenhuma ligação no código | Multiplixe §6 |
| People Hub V2 | Terceiros não identificados | Colaboradores, vagas, departamentos | `public-api` (token Bearer, escopo `read:employees`) | [PARCIAL] consumidor NÃO VERIFICADO | People Hub §2, §6; `supabase/functions/public-api/index.ts:2-49` |
| People Hub V2 e My Place V2 | Departamento Pessoal V3 | Módulos absorvidos (porte de código) | porte manual | [A CONSTRUIR] recomendação de 24/11; 0 código portado | People Hub §1, §8 |
| Promo Brindes Premium V1 | "Receptor comercial" (CRM não escolhido) | Briefing | Webhook HTTPS assinado (HMAC) | [A CONSTRUIR]/desligado: produção sem `BRIEFING_WEBHOOK_URL`/segredo/allowlist | Promo_Brindes_Premium_V1 §6 |
| Promo Brindes Premium V1 | Promo Gifts V4 | Oportunidade → proposta | — | [A CONSTRUIR] ("integração futura") | Promo_Brindes_Premium_V1 §6; `docs/ARQUITETURA_E_INTEGRACAO.md:9-25` |
| Promo Brindes V1 | Promo Champions V2.1 / Promo Gifts V4 | Oportunidade / orçamento | — | — não existe: o vendedor redigita o pedido do site | Promo_Brindes_V1 §2, §6, §7 |
| Promo Brindes V1 | Singu V2 | Lead (empresa/contato) | Previsto como `lead.criado` no Singu; no site, o ponto previsto é o webhook `COMMERCIAL_TEAM_WEBHOOK_URL` (não configurado) | [A CONSTRUIR] | Promo_Brindes_V1 §8; Singu_V2 §(entrada de leads, linha 411) |
| Promo Champions V2.1 | Brindes Sicoob V2 | Status do pedido | — | — não existe (nem no plano) | Brindes_Sicoob_V2 §7 |
| Promo Champions V2.1 | Estoki V2 | Pedido e itens | — | [A CONSTRUIR] ES-02 | Estoki §6.1 |
| Promo Champions V2.1 | Fast Gravações V2 | `calendario.atualizado`; pedido cancelado/alterado | — | [A CONSTRUIR] FA-12/13 | Fast §8.2 |
| Promo Champions V2.1 | Loggi Flow V2 | `pedido.formalizado` (planejamento de frete) | evento | [A CONSTRUIR] (LO-01) | Loggi §6.3 (`grep champions` = 0) |
| Promo Champions V2.1 | Promo Brindes V1 | Status do pedido para a Área do Cliente | — | — não existe (nem no plano) | Promo_Brindes_V1 §8 |
| Promo Champions V2.1 | Promo Design V2 | Item do pedido aprovado (`pedido.item.criado`) para abrir a O.S. de fechamento | — (`receive-order-item`/`integration-inbound` não existem) | [A CONSTRUIR] DE-02 | Design §6.1, §8 |
| Promo Champions V2.1 | Promo Design V2 | `pedido.cancelado` / `pedido.alterado` | — | [A CONSTRUIR] DE-21/DE-22 | Design §6.1 |
| Promo Champions V2.1 | Promo Finance V2 | `credito.solicitado` (pedido da 1ª venda, cliente, CNPJ, vendedor) | outbox `credit_outbox` + cron `credit-dispatch` (1 min) → `credito-solicitacao` (HMAC) | [CONSTRUÍDO] — ida exercitada em teste: 160 pedidos de análise de teste chegaram ao Finance entre 01 e 06/12 (66 com marca "E2E", os outros sem cliente nem CNPJ, valores de R$ 10 a R$ 999). Nenhum veio de pedido real | Champions §6.2, `credit-dispatch/index.ts:30-31`; Promo_Finance_V2 §6 (linha 390); V1-D-01; V2-OP-01 (consulta só leitura no banco do Finance, 06/12) |
| Promo Champions V2.1 | Promo Finance V2 | `pedido.formalizado` (nasce conta a receber) | evento | [A CONSTRUIR] na `main` (FI-21). **Em andamento:** PRs abertas Champions #1079 ("venda aprovada vai para o Promo Finance", fila `sales_outbox` + `sales-dispatch`) e Finance #770 ("recebe venda aprovada do Promo Champions", `receber-venda` → `contas_receber`), ambas OPEN e sem conflito em 06/12. Dependem de migration no Finance: o banco ainda não tem a coluna `origem` usada pelo código | Finance §6, §8.1; V1-D-04; V2-OP-16; `gh pr view 1079` e `gh pr view 770` (06/12, só leitura) |
| Promo Champions V2.1 | Promo Finance V2 | `comissao.apurada` | evento | [A CONSTRUIR] (plano-D10) | Finance §6 |
| Promo Champions V2.1 | Promo Gifts V4 | `quote_status_changed` (approved/rejected/expired/sent) | trigger `trg_enqueue_v4_callback` + cron `notify-v4-quote-status` (5 min) → `V4_CALLBACK_URL` → `receive-crm-callback` (`x-api-key`) | [PARCIAL] — Gifts só aceita `approved` a partir de `draft`, mas o envio já gravou `sent` (provável recusa); `converted` não gera callback, então `order_created` não tem produtor; 2 dead letters em 11/2026 | Champions §6.1; Gifts §6.2, §8.2 |
| Promo Champions V2.1 | Promo Supply V2 | `pedido.criado` por item (represado enquanto aguarda crédito) | outbox `supply_outbox` + cron `supply-dispatch` (1 min) → `receive-os-sync` (HMAC) | [PARCIAL] — envio construído e exercitado: 285 itens chegaram ao Supply de 24 a 26/11 (nada depois). Falta o Champions mandar **valor, prazo e um vendedor cadastrado no Supply**: por isso 284 ficaram na triagem (o Supply já aceita valor). Em 06/12 a alçada provisória do Supply abriu aprovação para eles (prazo 07/12). O plano-D12 manda pausar o envio. Não há volta ao Champions | Champions §6.3; V2-OP-11 (`Promo_Champions_V2.1/supabase/migrations/20261128130000_analise_credito_primeira_venda.sql:196-206`; `Promo_Supply_V2/supabase/functions/receive-os-sync/mapping.ts:16-23`); V2-OP-04 |
| Promo Champions V2.1 | Singu V2 | Pedido emitido → `customer_purchases`; ativa o cliente, alimenta o RFM e zera o relógio de 180 dias | RPC `registrar_pedido_erp` (só service_role) | [PARCIAL] — a porta de entrada no Singu (`registrar_pedido_erp`, só `service_role`) está construída e pronta, sem teste; falta o Champions chamá-la a cada pedido (0 chamadas, por isso `customer_purchases` está vazia) | Singu §6.1, §8.2 (REV-001); migration `20260924153509`; grep vazio em `~/projetos/Promo_Champions_V2.1`; V1-A-01 |
| Promo Champions V2.1 | Zapp Web V2 | Envio de proposta e mensagens ao cliente | — | [A CONSTRUIR] — hoje o WhatsApp sai pelo `send-multichannel-message`, com a credencial que o vendedor cadastrar (Evolution, Meta, Twilio ou Z-API), sem passar pelo Zapp; 0 referências ao Zapp no código | Champions §6.5, §8.8; V1-D-11 |
| Promo Champions V2.1 | banco Supabase externo (qual: NÃO VERIFICADO) | Leitura de `clients`, `sales`, `quotes`, `products` etc. | `external-db-bridge` (allowlist) | NÃO VERIFICADO — "sem consumidor comprovado" | Champions §3.2, §6.8; Singu_V2 (linha 370) |
| Promo Champions V2.1 (export humano) | Task Gifts V2 | Resultado de vendas por vendedor para campanhas | upload manual CSV/XLSX | [CONSTRUÍDO, SEM TESTE] manual; origem exata NÃO VERIFICADO ("provavelmente export do Champions/Bitrix") | Task Gifts §3.4, §6.1; `CampaignImportDialog.tsx:244` |
| Promo Champions V2.1 / Promo Gifts V4 | Promo Design V2 | Correção pedida pelo vendedor | — | [A CONSTRUIR] DE-12 | Design §6.1 |
| Promo Champions V2.1, Promo Gifts V4, Promo Design V2, Promo Finance V2 | Task Gifts V2 | Tarefas, XP, moedas | `external-api` + `external-webhook` | [PARCIAL] — as portas de entrada foram apagadas no PR #54 (13/11); ficaram a tela de chaves e as funções `process_external_task`, sem receptor. Falta decidir: religar ou remover | Task Gifts §6.1; `git show e1b0f36^:supabase/functions/external-api/index.ts:74-221` |
| Promo Design V2 | Fast Gravações V2 | `os.closed` — job de gravação (nº da O.S., cliente texto, produto, qtd, técnica mapeada, `priority=high` fixo, data, `external_ref`). Sem arte, mockup, cores, tiragem nem nº do pedido | `integration_queue` + `integration-dispatcher` (cron 1 min) → `erp-api POST /jobs` (`x-api-key`) | [PARCIAL] — envio construído e exercitado (prova de ponta a ponta em 24/11). Falta mandar a arte (ela já fica ligada à O.S. no Design, coluna `art_asset_id`), cores, tiragem e nº do pedido; a prioridade vai sempre "high", seja qual for a urgência | Design §6.2 (`adapters/fast_gravacoes.ts:55-75`); Fast §6 #1 (`erp-api/index.ts:87-96,232-269`); V2-OP-12 |
| Promo Design V2 | Fast Gravações V2 | `os.completed` (O.S. entregue) | idem (idempotente por `external_ref`) | [CONSTRUÍDO, SEM TESTE] no envio; tratamento no Fast NÃO VERIFICADO | Design §6.2 (migration `20261203160000:30-32`); Fast §7 #14 |
| Promo Design V2 | Fator X V2 | Sugestões de IA passam pelo Fator X | — | [A CONSTRUIR] plano-D22 (plano 05 §10) | Design §6.3 |
| Promo Design V2 | Ledger (trilha P14) | Lote de auditoria | — | [A CONSTRUIR] DE-23 | Design §8 item 12 |
| Promo Design V2 | Promo Champions V2.1 | `design.created/updated` (nome, produto, SKU, miniatura, e-mail) | `integration-dispatcher` (adapter `champions`) → `receive-design-sync` → `designs_inbound` | [PARCIAL] — 1 entrega comprovada em 03/12; sem vínculo com orçamento/pedido | Champions §6.4; Promo_Design_V2 §6 (linha 222) |
| Promo Design V2 | Promo Champions V2.1 | Status a cada passo da arte/O.S.; mockup aprovado volta ao orçamento | — | [A CONSTRUIR] DE-03 | Design §7.3 |
| Promo Design V2 | Promo Champions V2.1 | Decisão do cliente sobre o mockup (link público) | — | [PARCIAL] — o link público grava a decisão em `approval_tokens`; falta avisar o Champions | Design §4.2 (`decide_approval`, `20261121110000:140-161`) |
| Promo Design V2 | Promo Supply V2 | O.S. fechada para compra | `integration-dispatcher` → `receive-os-sync` (HMAC `PROMO_DESIGN_WEBHOOK_SECRET`) | [PARCIAL] — receptor (`receive-os-sync`) e adaptador existem; o gatilho foi **desligado de propósito em 03/12** pela decisão técnica PND-10 do Design ("a O.S. tem um destino só, o Fast"); os pendentes viraram `skipped`. Hoje nenhuma O.S. do Design chega ao Supply. Religar depende da DD-11 (Parte 10) | Design §6.2; V2-OP-02, V2-OP-03 (`Promo_Design_V2/supabase/migrations/20261203160000_os_integracao_so_fast_gravacoes.sql:14-50`; `docs/pendencias/PND-10-webhooks-erp.md:12-22`) |
| Promo Design V2 | Promo Supply V2 | Arquivo final da O.S. | — | [A CONSTRUIR] SU-22 | Supply §6 |
| Promo Finance V2 | CRM "Gestão de Clientes" `pgxfvjmuubtbowutlide` | clientes (só leitura) | `external-data` | [PARCIAL]; uso NÃO VERIFICADO | Finance §6 |
| Promo Finance V2 | Estoki V2 | `nf.autorizada` libera a expedição | — | [A CONSTRUIR] ES-04 | Estoki §7, §8 |
| Promo Finance V2 | Fast Gravações V2 | Máquinas (patrimônio), `patrimonio.manutencao` | — | [A CONSTRUIR] RN-32 | Fast §6 #9, §8.2 |
| Promo Finance V2 | Promo Champions V2.1 | `credito.decidido` (aprovado/reprovado, limite, parcelas) | webhook `receive-credit-decision` → `aplicar_decisao_credito` | [CONSTRUÍDO, SEM TESTE] — a volta nunca foi exercitada: 0 das 160 análises de teste foi decidida, 0 devolvida ao Champions (`decidido_em` e `callback_em` vazios) | Champions §6.2; Promo_Finance_V2 §6 (linha 391), `credito-analise/index.ts:107-138`; V1-D-01; V2-OP-01 |
| Promo Finance V2 | Promo Supply V2 | `pagamento.efetuado` | — | [A CONSTRUIR] FI-14 | Supply §6 |
| Promo Finance V2 | Zapp Web V2 | cobrança por WhatsApp | — | [A CONSTRUIR] implícito na regra de 06/12; hoje Evolution direta | Finance §6; Zapp §6.4 (grep = 0) |
| Promo Gifts V4 | Brindes Sicoob V2 | Produtos, variações, estoque, técnicas de personalização, preço, validade do preço | Edge `external-db-bridge` do próprio portal (só leitura imposta em código, cache 10 min) + cron keepalive de 4 min | [CONSTRUÍDO] | Brindes_Sicoob_V2 §6 Entradas; `_shared/external-read-only.ts:19-21` |
| Promo Gifts V4 | Estoki V2 | Cadastro de produto (nunca o estoque) | edge `produtos-sync` + cron 30 min (até 5.000 SKUs/execução) | [CONSTRUÍDO] — 20.877 produtos | Estoki §6.1 (`produtos-sync/index.ts:1-19`; migration `20261126130000`) |
| Promo Gifts V4 | Fast Gravações V2 | Ficha técnica das técnicas (área, cores, tempo) | — | [A CONSTRUIR] FA-09 / GI-04 | Fast §6 #7 |
| Promo Gifts V4 | Promo Design V2, Fast Gravações V2 | `ftpt.validada` / `ftpt.versionada`: ficha técnica Produto × Técnica (FTPT), dona = Gifts, editada só pelos líderes técnicos do Fast; o Design herda a ficha na O.S. Base existente: `product_group_location_techniques` e `product_component_location_techniques` | evento | [A CONSTRUIR] | anexo FICHA-TECNICA-DESIGN-FAST §2, §5 (regra do dono, 06/12/2026) |
| Promo Gifts V4 | Fator X V2 | Produtos, variantes, custo do fornecedor, técnicas e preço de gravação | Leitura direta de banco (`SUPABASE_URL_FUCHSIAKITE`) | [PARCIAL] | Fator_X_V2 §3.1, §6.1 |
| Promo Gifts V4 | Loggi Flow V2 | cotação de frete `POST /freight-quote` | rotina no servidor (edge function) | [A CONSTRUIR]: contrato só em documento do Gifts; Loggi não tem a rotina e o Gifts não chama | Loggi §3.2, §6.3; Gifts §6 (`docs/frete/contrato-cotacao-loggi.md`) |
| Promo Gifts V4 | Promo Brindes Premium V1 | 9 campos de `v_products_public` por ID | Script `sync-site-catalog.mjs` (leitura, sob demanda) | [CONSTRUÍDO] | Promo_Brindes_Premium_V1 §3, §6 |
| Promo Gifts V4 | Promo Brindes V1 | Catálogo público (nome, SKU, imagens, cores, mínimo, categorias; sem preço) | Leitura direta de banco: views `v_site_products_public` / `v_products_public`, chave publishable; contrato vigiado diariamente (`catalog-contract.yml`) | [CONSTRUÍDO]. O Gifts cita o site como leitor (plano GI-17) | Promo_Brindes_V1 §1, §6; `docs/agentes/banco.md:7-30`; Promo_Gifts_V4 §(gatilho de entrada, linha 567) |
| Promo Gifts V4 | Promo Champions V2.1 | `quote.sent` (só cabeçalho: nº, status, cliente, total, e-mail do vendedor) | botão → edge `quote-sync-promo-champions` → webhook `receive-quote-sync` (fluxo A, HMAC) | [DEFEITO] — emissor aponta para o banco antigo `rapjswienfhkobhlamxb`; o banco atual é `usyxfpqlsspldubptrdl`. Mesmo no banco certo, só vira espelho `quotes_inbound` (admin) | Gifts §6.1, `quote-sync-promo-champions/index.ts:16`; Champions §6.1, §8.1–2 |
| Promo Gifts V4 | Promo Champions V2.1 | `quote.<status>` a cada mudança de status | trigger `fn_notify_champions_on_quote_status` + `net.http_post` para URL no Vault `CHAMPIONS_RECEIVE_QUOTE_SYNC_URL` (segredo `WEBHOOK_DISPATCHER_SECRET`) | NÃO VERIFICADO — URL do Vault não conferida; log marca `delivered` sem ver a resposta HTTP | Gifts §6.1, §4.4; Champions §6.1 |
| Promo Gifts V4 | Promo Design V2 | Pedido de layout, status de mockup por item, correção | — | [A CONSTRUIR] (GI-11..14) | Gifts §6.6, §8.14 |
| Promo Gifts V4 | Promo Design V2 | Catálogo: produtos, variações, categorias, áreas e técnicas de gravação | leitura direta de banco (REST, chave anônima; cai para catálogo local se falhar) | [CONSTRUÍDO] | Design §6.1; `src/features/mockup/hooks/use-products.ts:122-497` |
| Promo Gifts V4 | Promo Supply V2 | Catálogo (mestre de produto, plano-D34) | `external-db-bridge` do Supply (leitura) | [PARCIAL] — vínculo `pim_product_id` 0%. O GI diz "não existe" porque o Gifts não chama nada | Promo_Supply_V2 (linha 311); Gifts §6.6 |
| Promo Gifts V4 | Promo Supply V2, Promo Design V2, Fast Gravações V2 | `produto.*`, `gravacao.*`, ficha técnica das técnicas | API assinada (a criar) | [A CONSTRUIR] (plano-D34; GI-03/04/27; FA-09) | Gifts §7.6, §8.13; Fast_Gravacoes_V2 (linha 334) |
| Promo Gifts V4 | Sentinela V2 | Produtos e técnicas de personalização | leitura direta de banco (`products`, `product_personalization_options`) | [PARCIAL] — cópia criada em 06/12 (PR #546; colunas corrigidas na PR #547) com a chave de administrador do Gifts (`PROMO_GIFTS_SERVICE_KEY`); falta o agendamento; uso no Sentinela não definido | Sentinela §6; `sync-fonte-externa/index.ts:277-310`; V4-03 |
| Promo Gifts V4 | Singu V2 | Catálogo (7.974 produtos, chave `sku`) para sugerir ofertas | Edge `sync-product-catalog` (lê `ERP_SUPABASE_URL`) | [PARCIAL] sem cron e sem chamador | Singu §3.8, §6.1 (MKT-040) |
| Promo Gifts V4 | Tributus | imposto no orçamento | — | NÃO VERIFICADO se há consulta | Tributus §2 |
| Promo Gifts V4 | Zapp Web V2 | Produtos, variações, categorias e fornecedores para o cartão de produto | Leitura direta de banco pela edge `promogifts-catalog` | [CONSTRUÍDO, SEM TESTE] código; uso NÃO VERIFICADO | Zapp §6.5; `promogifts-catalog/index.ts:379-383` |
| Promo Gifts V4 / Promo Champions V2.1 | Promo Design V2 | Pedido de layout / briefing do orçamento (O.S. de criação) | — | [A CONSTRUIR] DE-08 (GI-11 no Gifts) | Design §6.1 |
| Promo Hub (protótipo B) | Promo Champions V2.1 → Promo Finance V2 → Promo Supply V2/Estoki V2 → Fast Gravações V2 → Loggi Flow V2 | Pedido passando pelas etapas | Só rótulos em lista fixa, dados aleatórios | [A CONSTRUIR] (mock) | Promo_Hub §2, §6; `OrderKanban.tsx:70-104` |
| Promo Lux V2 | Promo Champions V2.1 | Nada direto; empresa chegaria via Singu | — | [A CONSTRUIR] (SI-03) | Lux §6.2; Champions §6.8 ("0 referências") |
| Promo Lux V2 | Sales Machine V1 | Empresas ICP (`public-api/companies`), decisores (`oracle-search-decisors`), enriquecimento (`oracle-enrich-contact`) | API REST | [DEFEITO] — SM manda `Authorization: Bearer` e `?resource=`; Lux exige `X-API-Key` e `/public-api/companies`; decisores: SM manda `company_id`, Lux exige `company_name` + `departments`; `api_keys` = 0 | Lux §6.2; Sales Machine §6, `lux.server.ts:23-47`; `public-api/index.ts:272-282`; `oracle-search-decisors/index.ts:66-68` |
| Promo Lux V2 | Sales Machine V1 | Eventos do Lux | webhook | [DEFEITO] — Lux assina `X-Webhook-Signature` com `{event,data}`; SM exige `x-signature` com `{event_type,payload}` | Lux §6.2; Sales Machine §6, `webhooks/lux.ts:5-8,22` |
| Promo Lux V2 | Singu V2 | Empresa ICP como `NAO_ATIVADO` no rodízio + API de stakeholders com cota | — | [A CONSTRUIR] — LX-01 / E11-163..171 "não iniciado"; nenhum código | Lux §6.2, §8; Singu_V2 (linha 411) |
| Promo Supply V2 | Estoki V2 | Pedido de compra e previsão de chegada | — (`lotes.pedido_compra` é texto livre) | [A CONSTRUIR] ES-05 | Estoki §3.2, §6.1 |
| Promo Supply V2 | Loggi Flow V2 / Lalamove V2 | `compra.coleta_autorizada` (interna → Lalamove, externa → Loggi) | — | [A CONSTRUIR] SU-29 | Supply §6; Lalamove_V2.md (linha 474) |
| Promo Supply V2 | Promo Champions V2.1 | Status da compra; `compra.criada` | — | [A CONSTRUIR] SU-05/SU-40 | Supply §6; Champions §6.3 ("sem volta") |
| Promo Supply V2 | Promo Design V2 | Aprovação da O.S. por Compras (`os.aprovada_compras`) | — | [A CONSTRUIR] DE-17 | Design §6.1 |
| Promo Supply V2 | Promo Finance V2 | `pagamento.solicitado` (pagar fornecedor) | evento | [A CONSTRUIR] (FI-10); o Supply não tem produtor. Decidido pelo dono em 25/11 (plano-D1): o Finance paga, o Supply só pede. Hoje o gatilho `trg_auto_create_pagamento_on_delivery` faz o Supply registrar o pagamento sozinho | Finance §6; Supply §6 (outbox sem alvo Finance); V5-01; V2 (conferido) |
| Promo Supply V2 | Zapp Web V2 | Mensagens a fornecedores e motoristas (primeiro cliente previsto do gateway) | `POST /functions/v1/integration-send` + webhook de status HMAC | [A CONSTRUIR] 102 etapas, 0 feitas | Zapp §6.3; `docs/integracoes/PLANO_GATEWAY_MENSAGENS_SMS_102_ETAPAS.md:1-80`; Supply §6 (SU-09/18) |
| Promo Supply V2 | Zapp Web V2 | Pedido de compra enviado ao fornecedor | — | [A CONSTRUIR] SU-09/18 | Supply §6 |
| RH antigo `hncgwjbzdajfdztqgefe` (fora da lista) | Fator X V2 | Colaboradores, cargos, departamentos, ponto | leitura direta de banco (`SUPABASE_URL_GESTAO`) | [DEFEITO] aponta para banco de RH antigo em vez do DP V3 | dossiê Fator X §6.1 (linhas 33-35, 356, 451) |
| Sales Machine V1 | Fator X V2 | Pedido de mensagem por agente de IA, teste, consulta ao Cérebro | REST (`agent-workflow-runner`, `quick-agent-test`, `cerebro-query`) | [PARCIAL] — configuração em produção NÃO VERIFICADA; único consumidor do Fator X em código | Sales Machine §6; Fator_X_V2 §6 (linha 363) |
| Sales Machine V1 | Fuxico V2 | Criar link/pixel rastreado | REST (`email-tracking.server.ts:38-42`) | [PARCIAL] — só se configurado; o dossiê do Fuxico não cita o SM | Sales Machine §6 |
| Sales Machine V1 | Promo Champions V2.1 | Lead quente (handoff) | — | [A CONSTRUIR] — sem endpoint (RF-09); plano-D21 manda portar o motor para o Champions | Sales Machine §6, §8; Champions (plano-D21 citado em Sales Machine §2) |
| Sales Machine V1 | Singu V2 | Pedido de envio WhatsApp (`evolution-api`), SMS (`send-sms-campaign`), e-mail (`sequence-processor`), próxima melhor ação, playbook | REST nas edges do Singu | [PARCIAL] — `entity_map.singu_id` nunca é preenchido, então ninguém recebe | Sales Machine §6, `singu.server.ts` |
| Sales Machine V1 | Zapp Web V2 | Envio de mensagens | — | [A CONSTRUIR] (plano-D21 + ZA-01) | Sales Machine §2, §8 |
| Singu V2 | Brindes Sicoob V2 | Empresas, contatos, endereços, e-mails, telefones, customers/suppliers/carriers | Edge `crm-db-bridge` do portal | [CONSTRUÍDO] leitura. **Atenção:** o portal também grava no Singu (ver a linha Brindes Sicoob V2 → Singu V2). O dossiê do Singu não lista o Sicoob entre os consumidores | Brindes_Sicoob_V2 §2, §6; `crm-db-bridge/index.ts:267-270`; Singu_V2 §6 |
| Singu V2 | Fator X V2 | Empresas (clientes, fornecedores, transportadoras), contatos, satélites, usuários | Leitura direta de banco pela edge `datahub-query`, com chave anon do Singu (`SUPABASE_URL_BANCODADOSCLIENTES`) | [PARCIAL]: código pronto; variáveis em produção NÃO VERIFICADO. O Singu confirma o consumo e avisa que, sob a RLS dele, a chave anon "deve enxergar pouco" | Fator_X_V2 §6.1; `datahub-query/index.ts:45-55`; Singu_V2 §6 (linha da tabela "Fator X V2") |
| Singu V2 | Hello V3 | Telefone e WhatsApp do contato (desenho do dono de 06/12) | — | [A CONSTRUIR] sem código; o Hello tem `contacts` próprio importado do Bitrix | Hello §2, §5 |
| Singu V2 | Loggi Flow V2 | clientes, fornecedores, transportadoras por CNPJ | rotina de espelho | [A CONSTRUIR]: regra escrita, rotina não existe | Loggi §6.3 (`docs/FONTE-DE-DADOS-CADASTROS.md:13-74`) |
| Singu V2 | Promo Champions V2.1 | Cliente e contato por id e CNPJ, com dedupe | API assinada (SI-01) | [A CONSTRUIR] (SI-01) — hoje o Champions usa a própria tabela `clients` e casa o cliente por e-mail e, se não achar, por telefone, descartando o id do Singu. Base possível para a API: a porta `external-data` e o servidor MCP de CRM que o Singu já tem | Singu §6.3, §8.3; `Promo_Champions_V2.1/docs/estado/13_INTEGRACOES.md:96`; V1-A-08 e V1-D-09; V4-06 (`Promo_Champions_V2.1/supabase/migrations/20261001190000_dedupe_unique_constraints.sql:140-165`) |
| Singu V2 | Promo Champions V2.1 | Perfil do comprador (antigo SPA 1954 do Bitrix) | — (SI-08) | [A CONSTRUIR] | Singu §8.3 |
| Singu V2 | Promo Finance V2 | Empresas, clientes, fornecedores e contatos para consulta | Leitura direta de banco pela edge `external-data` do Finance (chave de serviço do Singu) | [PARCIAL] uso NÃO VERIFICADO. O Finance tem uma função com o mesmo nome do Singu (`external-data`); qual das duas é usada: NÃO VERIFICADO | Singu §6.3; `Promo_Finance_V2/.env.example:96-99`; Finance §6; V1-A-08 |
| Singu V2 | Promo Gifts V4 | Empresas, contatos, endereços, telefones, e-mails, fornecedores, transportadoras | leitura direta do banco do Singu pela edge `crm-db-bridge` (escopo por vendedor) | [CONSTRUÍDO] leitura. **Atenção:** a mesma ponte guarda a chave de administrador do Singu e permite gravar, alterar e apagar em 9 tabelas dele (com cargo + MFA). Nenhuma tela do Gifts usa a escrita hoje | Gifts §6.4; Singu_V2 §6 (linha 366); V4-02; V1-D-07 (`Promo_Gifts_V4/supabase/functions/crm-db-bridge/index.ts:40,109,715,748,769,936`) |
| Singu V2 | Promo Supply V2 | Fornecedores (plano-D34: o Singu é mestre de fornecedor) | Segredo `SINGU_SUPABASE_SECRET_KEY` citado só em docs | [A CONSTRUIR] integração por código não encontrada | Singu §6.3; `Promo_Supply_V2/AGENTS.md:95`; Supply §6 |
| Singu V2 | Sales Machine V1 | Respostas, opt-out ("pare") e bounces | Webhooks `webhooks/singu` e `webhooks/singu-bounce` no Sales Machine | [CONSTRUÍDO, SEM TESTE] código do lado do Sales Machine; envio pelo Singu NÃO VERIFICADO | Sales Machine §3 (linhas 82-83 do dossiê) |
| Singu V2 | Sentinela V2 | Empresas (papel cliente/fornecedor/transportadora) e contatos | leitura direta de banco (`sync-fonte-externa` lê `companies`, `contacts`, `suppliers`, `carriers`) | [DEFEITO] — cópia criada em 06/12 (PR #546) com a chave de administrador do Singu, mas pede colunas que não existem em `companies` (`name, phone, email, address, city, state`) e não pagina (a API devolve no máximo 1.000 linhas). A PR #547 (06/12) corrigiu DP e Gifts, mas não o Singu. Pelo código, a cópia do Singu falha (não executada) | V4-03; `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41,141-190` (colunas em `:142-146` no commit `dc0f25a79`) |
| Singu V2 | Todos os consumidores | Eventos `empresa.criada/atualizada`, `contato.*`, `responsavel.alterado` | Outbox (SI-02) | [A CONSTRUIR] — o Singu ainda não tem fila de eventos (outbox) nem API de leitura publicada; o DP também não | Singu §8.3; V4-14 |
| Singu V2 | Visão V2 | "Leitura externa" | — | NÃO VERIFICADO: o Singu cita só um doc do Visão; o dossiê do Visão diz zero chamadas a `singu` | Singu §6.3 (`Visao_V2/docs/agentes/banco.md:12`); Visão §6 |
| Singu V2 | Zapp Web V2 | Ficha 360, inteligência e painel lateral do contato por telefone, empresas por lote de telefones, busca avançada, nomes de empresa e cargo | Leitura direta de banco pela edge `crm-integration` (allowlist de 40 tabelas + RPCs `get_contact_360_by_phone`, `get_contact_sidebar_by_phone`…) | [CONSTRUÍDO] | Zapp §6.2; `Zapp_Web_V2/supabase/functions/_shared/crm-integration-contract.ts:9-19`; Singu §6.3 |
| Singu V2 | Zapp Web V2 | Público do Multiplix (empresas por papel, ramo, UF) | Edge `multiplix-audience` + RPCs `multiplix_*` que não estão versionadas em nenhum repo | [PARCIAL] | Zapp §3.3, §8 item 8 |
| Task Gifts V2 | Departamento Pessoal V3 | Pontuação do colaborador no portal `/portal` | — | [A CONSTRUIR] | DP V3 §8 (`04_Portal do Colaborador - Bitrix24.xlsx`) |
| Task Gifts V2 | Departamento Pessoal V3 | Remuneração variável | — | [A CONSTRUIR] (planilha e campo Bitrix "REMUNERAÇÃO VARIÁVEL - TASK GIFTS R$") | Task Gifts §7.7, §9 |
| Task Gifts V2 | Promo Supply V2 / Promo Finance V2 | Prêmio resgatado (compra/pagamento) | — | — não existe (nem no plano) | Task Gifts §6.2, §8.6 |
| Task Gifts V2 | Qualquer sistema assinante | `task.completed`, `task.overdue`, `user.level_up`, `user.achievement_unlocked`, `attendance.check_in`, `quest.completed`, `kudos.given` | webhook de saída `webhook-dispatcher` (HMAC, contrato v2) | [PARCIAL] nenhum evento de negócio chama o dispatcher; 0 assinantes | Task Gifts §6.2; `src/pages/WebhookSubscriptionNew.tsx:18-26` |
| Tributus (módulo do Promo Finance V2) | Promo Finance V2 | — | mesmo código e banco | [CONSTRUÍDO, SEM TESTE] no código (não é integração: é módulo interno) | Tributus §1, §4 |
| Visão V2 | Demais sistemas próprios | — | — | — nenhuma ligação no código (busca em `src/` e `supabase/functions/`) | Visão §2, §6 |
| Zapp Web V2 | Fator X V2 | Contatos e mensagens de WhatsApp | Leitura direta do banco legado `rhqfnvvjdwvnulxybmrk` ("backupgiftstore"), não do banco do Zapp | [DEFEITO] — o Fator X lê o banco antigo `rhqfnvvjdwvnulxybmrk` ("backupgiftstore") em vez do banco do Zapp, onde as conversas são gravadas hoje | Fator_X_V2 §3.1, §6.1; V3-C-12; V4-01 (`datahub-query/index.ts:45-55`) |
| Zapp Web V2 | Lalamove V2 | Entregue, lido, resposta do motorista | `zapp-callback` no Lalamove (HMAC) | [DEFEITO] o Zapp não emite esses eventos; no Lalamove a edge está com `verify_jwt=true` e recusaria a chamada | Zapp §6.3; Lalamove §3 (linha 315 do dossiê Lalamove) |
| Zapp Web V2 | Promo Champions V2.1 | E-mail ou conversa que vira lead (ZA-21, plano-D8); "Venda realizada" no encerramento | — | [A CONSTRUIR] — encerrar a conversa como "Venda realizada" ainda não gera pedido | Zapp §4.1, §6.5; Fuxico §1 (ZA-21) |
| Zapp Web V2 | Singu V2 | Interação de cada conversa encerrada (canal, resumo, sentimento, atendente) | Outbox `crm_sync_outbox` → cron `crm-sync-outbox` (2 min) → RPC `sync_interaction_from_zapp` | [PARCIAL] — fila e envio construídos. 474 conversas antigas (26/09 a 05/10) aguardam porque faltam 2 segredos no cofre do Zapp (`crm_sync_outbox_url`, `crm_sync_outbox_cron_secret`; só o dono cadastra). **O que destrava de verdade:** cadastrar os segredos envia só essas antigas; item novo só nasce quando o atendente encerra a conversa na tela do Zapp. Em implantação, a equipe ainda responde pelo celular (17 encerramentos pela tela até 27/09). O vínculo `crm_contact_links` (contato do Zapp ↔ do Singu) está construído e vazio até a fila rodar | Zapp §6.2, §4.7; `crm-integration/index.ts:55-85,626`; commit `1d57bbfdf48` (#3708); Singu §6.1; V1-B-01, B-03, B-04 |
| Zapp Web V2 | Singu V2 | Edição de campos de `companies` e `contacts` (admin/supervisor) | Edge `crm-integration` (`MUTABLE_FIELDS`) | [CONSTRUÍDO, SEM TESTE] código; uso NÃO VERIFICADO | Zapp §6.2; `crm-integration-contract.ts:23-34` |
| Zapp Web V2 (dados) | Singu V2 (projeto Supabase) | Schema `zapp_history` + 20 edges de IA hospedados no banco do Singu | Mesmo projeto Supabase | [PARCIAL] crons `zapp-*` inativos; quem chama as edges está NÃO VERIFICADO | Singu §3.8, §3.9, §8.5 |

**Observações do lote de Operação:**
- O Design tem `external-db-bridge` (ações `sync_order`, `fetch_inventory`, `update_status`) que nenhum sistema da casa chama [PARCIAL] (Design §3.2, `contract.ts:9-10`). O Fast tem `external-db-bridge` órfã (Fast §3.2); no Estoki está marcada "removido" (Estoki §3.9).
- Processos paralelos fora de sistema próprio, ainda possivelmente vivos (uso NÃO VERIFICADO): Painel Compras (`TIPROMO/painel-compras`) trata "FAST GRAVAÇÃO" como fornecedor de gravação; planilha Apps Script "Fast Gravações" (fev/2026); planilha de manuseio do dia (Fast §6 #10-11, §8.4).
- Risco de duplicidade: o mesmo item pode entrar duas vezes no Supply (Champions usa id do item, Design usa id da O.S.) (Supply §3.2, `mapping.ts:15`). Hoje o risco está contido porque o envio do Design ao Supply foi desligado em 03/12.
- Atalho já existente para a aprovação do cliente por link: o Gifts tem a base de banco (`quote_approval_tokens`, `submit_quote_response`, sem página pública) e o portal Sicoob tem aprovação com assinatura funcionando em código (`quote-approval/index.ts:34-79`) (V1-D-03, C-02).
- Terceiro lugar decidindo o vendedor: o Champions tem roteamento automático de leads (`/lead-routing`, PR #878, 02/12), além da carteira do Singu e das regras do Zapp. O dono precisa escolher uma regra só (V1-D-05).

---

## 2. Integrações externas

**Em uma frase:** são os serviços de fora (WhatsApp, banco, nota fiscal, fornecedores, transportadoras, IA); vários sistemas ligam no mesmo serviço cada um por conta própria, e boa parte da automação viva está no n8n, fora dos repositórios.

### 2.1 Visão por serviço (os pedidos do dono)

| Serviço externo | Quem usa e status | Observação |
|---|---|---|
| **Evolution API** (WhatsApp) | Zapp Web V2 [CONSTRUÍDO] (Evolution GO, instância `PRINCIPAL`) · DP V3 [CONSTRUÍDO] (32 mensagens em 01/12) · Sentinela V2 [CONSTRUÍDO] (483 mensagens até 11/08) · Match [CONSTRUÍDO] (instância própria) · Loggi Flow V2 [PARCIAL] (instância `PRINCIPAL`) · Promo Champions V2.1 [PARCIAL] (`wpp2`, 0 credenciais) · Singu V2 [PARCIAL] (`wpp2`, falta chave) · Lalamove V2 [PARCIAL] (nada sai) · Promo Finance V2 NÃO VERIFICADO · Visão V2 [A CONSTRUIR] · Fator X V2 NÃO VERIFICADO | Pelo desenho, só o Zapp deveria falar com a Evolution (ver §5). Fora dos repositórios, 4 automações n8n de alerta também mandam direto pela Evolution: "QR Alert — wpp2", "QA Imagens → WhatsApp Alert v2", "zapp-health-guard → WhatsApp Alert" e "Infra Health Guard → WhatsApp Alert v2" (V4-09) |
| **Bling** | Promo Finance V2 [CONSTRUÍDO, SEM TESTE]: a tela de emissão de NF está desligada de propósito (`NovaNFeForm.tsx:219,477`); tabela vazia (banco em implantação) · **Painel Financeiro da VPS** (fora do V2) [CONSTRUÍDO] com n8n e 3 contas · Estoki, Sicoob e Fator X: — não existe | A NF real sai do Painel da VPS, não do Finance V2 (dossiê Finance §1) |
| **Asaas** | Promo Finance V2 [CONSTRUÍDO, SEM TESTE]: o código aponta para a API de produção do Asaas atrás da chave geral `INTEGRACOES_DESATIVADAS`; a conta nunca foi configurada (V2) · Zapp Web V2 [A CONSTRUIR] (requisito de 2024) | — |
| **Bancos** | Promo Finance V2: Open Finance BB/Itaú/Bradesco [PARCIAL] (sandbox, 0 consentimentos); Inter, Sicoob, Cresol, Transfeera, Celcoin [A CONSTRUIR] · Promo Supply V2: Banco Inter [PARCIAL] · DP V3: CNAB e PIX em lote [PARCIAL] (simulados) | Nenhum banco ligado de verdade nos sistemas V2 |
| **XBZ** | Promo Gifts V4 [CONSTRUÍDO] (catálogo, estoque, imagens) · Promo Supply V2 [PARCIAL] (pedidos e pagamento): exercitado — 217 pedidos espelhados de 05/10 a 04/12 (198 pagos); a sincronia parou em 04/12 15:57 UTC; a rotina segue registrando "sucesso", mas o vigia `xbz_sync_watchdog` abriu o alerta "Sincronização XBZ parada" em 04/12 18:15 UTC (se o alerta chega a alguém: NÃO VERIFICADO) | — |
| **Stricker / SPOT** | Promo Gifts V4 [PARCIAL] (sem atualização desde 22/06/2026) · Promo Supply V2 [PARCIAL] (0 pedidos) | — |
| **Asia Import** | Promo Gifts V4 [PARCIAL] (`asia-ingestion`) · Promo Supply V2 [A CONSTRUIR] | — |
| **Só Marcas** | Promo Gifts V4 [CONSTRUÍDO] (site lido via Jina) · Promo Supply V2 [A CONSTRUIR] | — |
| **Rodonaves** | Loggi Flow V2 [PARCIAL] (várias rotas 403, cotação quebrada) | Só a Rodonaves tinha rastreio no Bitrix (dossiê Bitrix §7). Fora dos repositórios, o fluxo n8n "Cotação Automatica LOG" já cota Jamef, Braspress e Total Express (V6-C-04) |
| **Melhor Envio** | Loggi Flow V2 [CONSTRUÍDO] na rotina, [PARCIAL] na tela (caixa fixa 20×20×20) | — |
| **Lalamove API** | Lalamove V2 [CONSTRUÍDO] — exercitado: 50 pedidos de 29/07 a 27/08/2026, 8 concluídos (V2, consulta só leitura); a operação de hoje roda pelos fluxos n8n · Loggi Flow V2 [PARCIAL] (segunda integração, duplicada; o plano-D2 manda o Loggi decidir e o Lalamove executar) | As duas não se falam (dossiê Loggi §6.3; Lalamove §6.2) |
| **Resend** (e-mail) | [CONSTRUÍDO]: Gifts, Promo Brindes V1, Brindes Sicoob V2, Loggi, Estoki, Hello, Fuxico, Match, Multiplixe · [CONSTRUÍDO, SEM TESTE]: Champions (só em código) · [PARCIAL], falta a chave ou o envio ainda não foi exercitado: Supply, Fast, Lalamove, Visão, DP V3, Sentinela, Task Gifts, Singu | Cada sistema manda o próprio e-mail |
| **Gmail** | Zapp Web V2 [CONSTRUÍDO, SEM TESTE] em código (OAuth do atendente) · Fuxico V2 [CONSTRUÍDO] extensão, [PARCIAL] leitura OAuth · Promo Lux V2 [PARCIAL] (0 caixas) | — |
| **IA** (OpenRouter, DeepSeek, Lovable AI, OpenAI…) | OpenRouter: Hello [CONSTRUÍDO], Champions [CONSTRUÍDO, SEM TESTE] em código, Supply/Design/Task Gifts [PARCIAL] · DeepSeek: Singu [CONSTRUÍDO], Fator X [CONSTRUÍDO], Gifts [CONSTRUÍDO], DP [PARCIAL] · Lovable AI Gateway: Estoki, Lalamove, Sicoob [CONSTRUÍDO]; Lux, Fast, Sentinela, Visão [PARCIAL]; Fator X [DEFEITO] (a chave nunca existiu) | O desenho põe os agentes no Fator X; hoje só o Sales Machine usa o Fator X. Contagem de 06/12 (critério na V4-08): 126 funções chamam a IA direto e 216 contando as que passam por um módulo comum do próprio sistema. Maiores: Champions 47, Singu 33, Hello 22, Finance 18, Gifts 17, Sicoob 17; Supply e Visão têm 7 cada. **Atalho:** em Champions, Gifts, Sicoob, Supply, Design, DP e Visão a IA já passa por um único módulo; trocar esse módulo para o Fator X migra 105 funções de uma vez |
| **n8n** | Gifts [CONSTRUÍDO] fora do repo (importa fornecedores, envia ao Bitrix) · Lalamove: 8 fluxos "Lalamove LOG" exercitados fora do repo, 7 sem autenticação · Painel Financeiro da VPS [CONSTRUÍDO] · Design: fluxos "Artes" na VPS (uso atual NÃO VERIFICADO) · Singu [PARCIAL] · Sentinela V1 [CONSTRUÍDO] em fev/2026; hoje NÃO VERIFICADO · Loggi [A CONSTRUIR] · Finance NÃO VERIFICADO · 4 fluxos de alerta por WhatsApp (ver Evolution) · **Segurança (V6-C-01/C-02):** o endereço do webhook do Bitrix está em texto aberto nos 8 fluxos lidos (4 códigos diferentes), há senhas de transportadoras e da XBZ dentro de fluxos, e os webhooks públicos do n8n não pedem autenticação. Ver Parte 9 | Grande parte da automação viva está **fora dos repositórios** |
| **Bitrix24** | Ver §4 | — |

### 2.2 Lista completa por sistema

| Sistema | Serviço externo | Para quê | Status | Evidência |
|---|---|---|---|---|
| Brindes Sicoob V2 | Lovable AI Gateway (Gemini/GPT) | 17 funções de IA (mockup, busca semântica/visual, recomendações, Flow, BI, kits) | [CONSTRUÍDO] | Brindes_Sicoob_V2 §6 Externas |
| Brindes Sicoob V2 | ElevenLabs | Voz (agente de voz, TTS, transcrição) | [CONSTRUÍDO] | Brindes_Sicoob_V2 §3.9, §6 |
| Brindes Sicoob V2 | Resend | E-mails transacionais e avisos de aprovação | [CONSTRUÍDO, SEM TESTE] no código (`RESEND_API_KEY` em produção NÃO VERIFICADO) | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Slack | Avisos de aprovação (alternativa ao e-mail) | [CONSTRUÍDO] | Brindes_Sicoob_V2 §6 Saídas |
| Brindes Sicoob V2 | CNPJa | Consulta de CNPJ | [CONSTRUÍDO] | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | VirusTotal + scanner Sicoob | Antivírus de upload | [CONSTRUÍDO] / [PARCIAL] (scanner depende de terceiro) | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Dropbox | Navegar arquivos curados | [CONSTRUÍDO] | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Cloudflare (DNS/WAF, Stream), Sentry | Infraestrutura | Sentry "desligado no build" | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Bitrix24 + n8n / SalesPro | CRM antigo | Em desligamento (desligado 28/11/2026) | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | Bling, Sefaz/NF-e, bancos/boleto/PIX, fornecedores, transportadoras, Evolution | — | Não há integração | Brindes_Sicoob_V2 §6 Externas |
| Brindes Web V1 | IndexNow | Indexação de URLs em buscadores (job diário via `pg_net`) | [CONSTRUÍDO] desde 02/12/2026 | Brindes_Web_V1 §6 |
| Brindes Web V1 | Lovable (hospedagem `*.lovable.app`) | Produção | [CONSTRUÍDO] | Brindes_Web_V1 §1 |
| Brindes Web V1 | Gateway de pagamento (Stripe etc.) | Cobrança de planos | Não existe | Brindes_Web_V1 §6 |
| Cérebro | Qdrant Cloud | Base vetorial (~18.700 trechos) | [PARCIAL]/legado | Cerebro §1, §3 |
| Cérebro | GitHub + Cloudflare Worker/Vectorize | Vault + MCP com 16 ferramentas | [CONSTRUÍDO] | Cerebro §1, §3 |
| Departamento Pessoal V3 | Evolution API | WhatsApp para colaboradores, distribuição de holerites | [CONSTRUÍDO] 32 logs de mensagem em 01/12 | DP V3 §3.2, §6.3; `whatsapp-send/index.ts:9-12,106` (dossiê Zapp §6.4) |
| Departamento Pessoal V3 | Resend | E-mail de admissão, alertas do DP, relatórios | [PARCIAL] | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | BrasilAPI / ViaCEP | CEP e CNPJ | [CONSTRUÍDO] | DP V3 §6.1 |
| Departamento Pessoal V3 | gov.br | Login por SSO | [PARCIAL] uso NÃO VERIFICADO | DP V3 §6.1 |
| Departamento Pessoal V3 | Cloudflare Turnstile | Antirrobô no login | [PARCIAL] | DP V3 §3.2 (`auth-login`) |
| Departamento Pessoal V3 | eSocial, FGTS Digital, DCTFWeb | Obrigações trabalhistas | [PARCIAL] simulados (`ESOCIAL_SIMULATE`), 0 eventos | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Bancos (CNAB, PIX em lote) | Pagamento da folha | [PARCIAL] simulados, sem chamador | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Relógio Henry / AtecSoft (Firebird) | Batidas de ponto | [PARCIAL] 0 lotes; escrita de volta [A CONSTRUIR] | DP V3 §6.1, §6.3 |
| Departamento Pessoal V3 | Bitrix24 | Puxar departamentos, usuários, cargos | [PARCIAL] nunca rodou | DP V3 §3.5-E |
| Departamento Pessoal V3 | DeepSeek (Flash) | Assistente de IA de RH | [PARCIAL] sem chave responde "não configurado" | DP V3 §3.1; `supabase/functions/_shared/aiProvider.ts:4-17` |
| Departamento Pessoal V3 | OpenAI / AI Gateway | Alertas preditivos de turnover e absenteísmo; imagens de treinamento | [PARCIAL] | DP V3 §3.2 |
| Departamento Pessoal V3 | Slack | Alerta de folha (`folha-metrics`) | [PARCIAL] | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Metabase, Sentry, Prometheus | BI embutido, erros, métricas | [PARCIAL] | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Contabilidade (Domínio/Rubi/AFD) | Exportação da folha e do ponto | [A CONSTRUIR] | DP V3 §6.3 |
| Estoki V2 | NF-e (XML de entrada) | Leitura local do XML → lotes | [PARCIAL] — sem consulta à SEFAZ; XML não guardado | Estoki §6.2 (`ImportarNFDialog.tsx:64-149`) |
| Estoki V2 | Correios | Rastreio (tela) e cotação (sem chamador) | [PARCIAL] | Estoki §6.2 (`IntegracaoTransportadoras.tsx:104`) |
| Estoki V2 | Jadlog; cotação genérica (inclui "loggi 0,85" fixo) | Cotação de frete | [PARCIAL] — não é cotação real | Estoki §6.2 (`carrier-quote/index.ts:25-37`) |
| Estoki V2 | ViaCEP | `integration-correios` | [PARCIAL] — não publicada | Estoki §3.9 |
| Estoki V2 | Resend (e-mail) | Alerta de divergência ao fornecedor, relatórios agendados | [CONSTRUÍDO, SEM TESTE] — chave NÃO VERIFICADO | Estoki §6.2 (`useDivergencias.ts:165-177`) |
| Estoki V2 | Gateway de IA do Lovable | Previsão de demanda, OCR do scanner, assistente | [CONSTRUÍDO] | Estoki §6.2 |
| Estoki V2 | OpenAI | Edges pequenas de IA | [PARCIAL] — não chamadas | Estoki §6.2 |
| Estoki V2 | Mercado Livre, Amazon, iFood, Rappi, SAP, TOTVS | Herança do WMS genérico | [PARCIAL] — fora do negócio | Estoki §6.2 |
| Estoki V2 | Stripe, PIX/boleto (`api.qrserver.com`) | Pagamentos | [PARCIAL] — 0 linhas, fora do papel | Estoki §6.2 |
| Estoki V2 | Slack, WhatsApp, SMS, push | Notificações | [PARCIAL] — stubs, publicação NÃO VERIFICADO | Estoki §6.2 |
| Estoki V2 | AGV (robôs) | `agv-dispatch` | [PARCIAL] — não publicada | Estoki §6.2 |
| Estoki V2 | Bling | — | — não existe (nem no plano) | Estoki §6.1 |
| Fast Gravações V2 | Bitrix24 | Ver Parte 7 §4 e Parte 8.4 | ver Parte 7 §4 | Fast §6 #3 |
| Fast Gravações V2 | Resend (e-mail) | Alertas de rotina, relatórios, manutenção | [PARCIAL] — `RESEND_API_KEY` ausente | Fast §6 #13 |
| Fast Gravações V2 | Gateway de IA do Lovable (gemini-2.5-flash) | Assistente técnico | [PARCIAL] — `LOVABLE_API_KEY` ausente | Fast §6 #14 |
| Fast Gravações V2 | Twilio (WhatsApp/SMS) | Avisos de manutenção | [CONSTRUÍDO, SEM TESTE] — só a variável de ambiente; o canal é simulado (F-011 "parcial") | Fast §6 #15 |
| Fast Gravações V2 | Web Push (VAPID) | Notificações no navegador | [CONSTRUÍDO, SEM TESTE] em código (F-008 "resolvida"; segredos `VAPID_*` presentes); uso NÃO VERIFICADO | Fast §3.2, §6 |
| Fast Gravações V2 | SPOT / Stricker / XBZ | — | — não existe (nem no plano) | Fast §6 #12 |
| Fator X V2 | DeepSeek | LLM padrão das edges (`llm-gateway`) | [CONSTRUÍDO] por variável | Fator_X_V2 §1, §6.3 |
| Fator X V2 | HuggingFace | Embeddings, modelos abertos, pergunta em português → consulta no DataHub | [CONSTRUÍDO] por variável | Fator_X_V2 §6.3; `datahub-query/index.ts:550` |
| Fator X V2 | OpenAI / Anthropic / Google / OpenRouter (chave por workspace) | Modelos escolhidos por workspace | [PARCIAL]: coluna `key_value` recriada em texto claro | Fator_X_V2 §6.3 |
| Fator X V2 | Lovable AI Gateway | Lido por `crm-enrich`, `kb-translate-article`, `agent-conversational-builder` | [DEFEITO]: a chave `LOVABLE_API_KEY` nunca existiu no projeto | Fator_X_V2 §6.3 |
| Fator X V2 | Sentry | Erros | [CONSTRUÍDO] por variável | Fator_X_V2 §6.3 |
| Fator X V2 | Bitrix24 | Espelho CRM (webhook, REST, OAuth) e criação de negócio/contato/tarefa | [DEFEITO] (OAuth com 4 falhas, sem refresh; "morto na prática") | Fator_X_V2 §6.1, §8.1 item 4 |
| Fator X V2 | WhatsApp Meta Cloud API / Twilio | Inbound (`whatsapp-webhook`) e envio (`whatsapp-outbound`) | [PARCIAL] | Fator_X_V2 §3.5, §6.1-6.2 |
| Fator X V2 | Z-API / Evolution API | Provedores extras do serviço de saída de WhatsApp | NÃO VERIFICADO pelo dossiê do Fator X (o dossiê do Fator X afirma "nenhuma" Evolution); citado só pelo dossiê do Zapp | Zapp_Web_V2 §(tabela de envios, "Fator X V2"; `Fator_X_V2/src/services/whatsappOutboundService.ts:2-22`); Fator_X_V2 §6.3 |
| Fator X V2 | OpenClaw (gateway self-hosted na VPS) | WhatsApp inbound + autorresposta por agente | [PARCIAL]: trigger posta no projeto errado e engole o erro | Fator_X_V2 §6.1 |
| Fator X V2 | Slack | Eventos, alertas, notificação de agente, DLQ | [PARCIAL] (sem cron) | Fator_X_V2 §6.1-6.2, §8.1 item 5 |
| Fator X V2 | MCPs externos (Bitrix24, n8n, Chrome em `*.workers.dev`) | Ferramentas de agente | [A CONSTRUIR] ("não trate como infraestrutura do produto") | Fator_X_V2 §6.3 |
| Fator X V2 | Evolution, Bling, Sefaz, bancos, XBZ/Stricker/SPOT/Asia/Só Marcas, transportadoras, Gmail/Resend | — | Nenhuma no repo | Fator_X_V2 §6.3 |
| Fuxico V2 | Gmail (extensão Chrome + OAuth `gmail.readonly`) | Rastrear e-mails enviados pelo vendedor | [CONSTRUÍDO] extensão; [PARCIAL] leitura OAuth | Fuxico §6; `gmail-auth/index.ts:25` |
| Fuxico V2 | Bitrix24 | Contato, negócio e atividade "e-mail aberto" | [CONSTRUÍDO] pela aba | Fuxico §6 |
| Fuxico V2 | Slack / Microsoft Teams | Alerta de abertura e clique | [CONSTRUÍDO, SEM TESTE] Slack; Teams NÃO VERIFICADO | Fuxico §6 |
| Fuxico V2 | Zapier / webhooks genéricos | Eventos de rastreio | [CONSTRUÍDO] | Fuxico §6 |
| Fuxico V2 | Resend | Relatórios agendados (o único envio real de e-mail do sistema) | [CONSTRUÍDO] | Fuxico §3.3, §6 |
| Fuxico V2 | Lovable AI | Sugestão de assunto e follow-up | [PARCIAL] após a saída do Lovable NÃO VERIFICADO | Fuxico §3.3, §8 item 7 |
| Fuxico V2 | HubSpot, Salesforce, Pipedrive, RD Station | Anunciados no README | [A CONSTRUIR] 0 no código | Fuxico §6 |
| Hello V3 | Operadora SIP (Nvoip, Directcall, TotalVoice, genérico, Wavoip) | Tronco de telefonia | [CONSTRUÍDO, SEM TESTE] código; operadora ligada hoje NÃO VERIFICADA | Hello §6; `VoipTrunkFormDrawer.tsx:80-82` |
| Hello V3 | Bitrix24 | Registrar ligação no CRM, importar contatos, usuários e departamentos | [CONSTRUÍDO] | Hello §6; `bitrix-api/index.ts:14,131-162` |
| Hello V3 | OpenRouter | IA de 25 edges (resumo, sentimento, coaching, OCR, tradução, chatbot) | [CONSTRUÍDO, SEM TESTE]; uso e custo NÃO VERIFICADO | Hello §6 |
| Hello V3 | ElevenLabs | Transcrição real; agente de voz é stub | [CONSTRUÍDO]/[PARCIAL] | Hello §6; `elevenlabs-stub.ts:12-13` |
| Hello V3 | Wavoip | Ligação por WhatsApp | [PARCIAL] fachada | Hello §3.2; `wavoip-call/index.ts` |
| Hello V3 | Microsoft Teams (Graph) | Importar gravações de reunião | [PARCIAL] | Hello §6 |
| Hello V3 | Resend | Alertas de segurança por e-mail | [CONSTRUÍDO] | Hello §6 |
| Hello V3 | TURN, ip-api/ipapi.co, HIBP, LDAP | NAT, geobloqueio, senha vazada, diretório | [PARCIAL]/[CONSTRUÍDO] | Hello §6 |
| Hello V3 | Sonax | Telefonia pesquisada para o Bitrix | — não existe no código (só planilha) | Hello §6, §8 item 13 |
| Ideias de Novos Sistemas | Graphify | Memória de contexto dos repos | [CONSTRUÍDO] em uso | Ideias_de_Novos_Sistemas §3 |
| Ideias de Novos Sistemas | OmniRoute | Roteador de LLMs | — descartado (removido em 08/10/2026) | Ideias_de_Novos_Sistemas §3 |
| Lalamove V2 | API Lalamove v3 | cotação, pedido, cancelar, trocar motorista, taxa de urgência, webhooks | [CONSTRUÍDO] — exercitado: 50 pedidos de 29/07 a 27/08/2026, 8 concluídos (V2); a operação de hoje roda pelos fluxos n8n "Lalamove LOG" | Lalamove §6.1 |
| Lalamove V2 | UAPI (portal Lalamove) | carteira, extrato, histórico, cupons, frota | [PARCIAL] (0 sessões) | Lalamove §3.5 |
| Lalamove V2 | Mapbox / Google Maps | mapas e geocodificação | [CONSTRUÍDO] (62 chamadas Google em 21-22/11) | Lalamove §6.1 |
| Lalamove V2 | Lovable AI | chat de rotas (`route-analyzer`) | [CONSTRUÍDO], custo por token | Lalamove §6.1 |
| Lalamove V2 | Resend; SMS (Comtele/Zenvia/Twilio); Slack | avisos e alertas | [PARCIAL]: sem segredos em produção | Lalamove §6.1 |
| Lalamove V2 | Evolution API | WhatsApp a motorista/fornecedor (reserva do canal Zapp) | [PARCIAL]: nada sai (shadow_mode) | Lalamove §6.2; Zapp §6.4 |
| Lalamove V2 | n8n | 8 fluxos de produção (cotação, pedido, status, cancelar, agrupar) ligados ao Bitrix SPA 1690 | em uso real **fora do repo** (conteúdo atual NÃO VERIFICADO); 7 sem autenticação | Lalamove §6.2 |
| Loggi Flow V2 | Rodonaves (RTE) | rastreio, comprovante, cotação, prazo, coleta (criar/reagendar/cancelar), webhook de status | [PARCIAL]: várias rotas 403; cotação quebrada; webhook sem RTE configurada | Loggi §6.1 (`rodonaves-api/index.ts:856-865,1635`; `capabilities.ts:65-200`) |
| Loggi Flow V2 | Melhor Envio | cotação, compra de frete, etiqueta, rastreio, saldo | [CONSTRUÍDO] na rotina; [PARCIAL] na tela (caixa fixa 20×20×20) | Loggi §6.1 (`melhor-envio-api/index.ts:115-354`) |
| Loggi Flow V2 | API Lalamove | cotação, pedido, rastreio, webhook | [PARCIAL]: coordenada 0,0; criar pedido sem tela | Loggi §6.1 |
| Loggi Flow V2 | Total Express, Correios, Braspress, Jadlog, Jamef, Frenet, SSW | adaptadores de transportadora | [A CONSTRUIR] no Loggi (Worker `braspress-mcp` fora do repo, com token de produção e sem senha). Fora dos repositórios, o fluxo n8n "Cotação Automatica LOG" já cota Jamef, Braspress e Total Express; falta o Loggi herdar | Loggi §6.1; V6-C-04 |
| Loggi Flow V2 | Evolution API | cotação por WhatsApp a transportadora; aviso de status ao cliente | [PARCIAL] (flag; 401 provável no gatilho) | Loggi §6.4 |
| Loggi Flow V2 | Resend | relatórios, alertas de segurança | [CONSTRUÍDO] | Loggi §6.4 |
| Loggi Flow V2 | OpenAI | ler resposta de cotação em texto | [PARCIAL] ("R$ 1.500" vira R$ 1,50) | Loggi §3.2, §6.4 |
| Loggi Flow V2 | Google Gemini | assistente de IA e previsão de atraso | [PARCIAL] (previsão nunca roda: 401) | Loggi §6.4 |
| Loggi Flow V2 | OpenWeather; Nominatim/Photon/ViaCEP/BrasilAPI; Upstash Redis | clima/risco; endereço→coordenada; cache de cotação | [PARCIAL]; [CONSTRUÍDO]; [CONSTRUÍDO, SEM TESTE] no código | Loggi §6.4 |
| Loggi Flow V2 | n8n | 27 fluxos de logística herdados do Bitrix | [A CONSTRUIR]; cartão na tela sem função | Loggi §6.4 |
| Loggi Flow V2 | HIBP | checar senha vazada | [CONSTRUÍDO, SEM TESTE] no código | Loggi §3.2 |
| Match | Evolution API v2 (instância própria) | WhatsApp a candidatos | [CONSTRUÍDO] (mar/2026 "funcional"); `EVOLUTION_API_KEY` como placeholder após saída do Lovable | Match §3.6, §6, §8.4 |
| Match | Resend | E-mail a candidatos + webhook de entrega | [CONSTRUÍDO] | Match §3.6, §6 |
| Match | Lovable AI Gateway (Gemini) | Triagem, currículo, aderência, cultura, scorecard (6 edges) | [CONSTRUÍDO, SEM TESTE] no código; após saída do Lovable NÃO VERIFICADO | Match §3.6, §6 |
| Match | LinkedIn, Catho, Indeed, InfoJobs, Vagas.com | Divulgação/importação de vagas | [PARCIAL]/[A CONSTRUIR] (só front) | Match §6 |
| Match | Google Calendar / Outlook / Slack / Teams | Agenda e avisos | [PARCIAL] (sem edge) | Match §6 |
| Match | GitHub API | Proxy (`github-api`) | NÃO VERIFICADO (o dossiê só traz o cabeçalho) | Match §3.6 |
| Multiplixe V2 | Lovable AI Gateway | Resumo de playbook, geração de quiz | [CONSTRUÍDO, SEM TESTE] código | Multiplixe §6 |
| Multiplixe V2 | Resend | Alertas de segurança e resumo semanal aos admins | [CONSTRUÍDO, SEM TESTE] código | Multiplixe §6 |
| Multiplixe V2 | Slack / webhooks genéricos | Eventos de aprendizagem | [CONSTRUÍDO, SEM TESTE] código (destinos NÃO VERIFICADOS) | Multiplixe §6 |
| My Place V2 | Webhooks / BI | `integracoes-dispatcher`, `bi-export` | [PARCIAL] | People Hub §3.5, §6 |
| Painel Financeiro da VPS (fora do V2; ficha curta na Parte 6, §9) | n8n + Bling (3 contas) | emissão real de NF (workflow `kfNhnBZZ50ITnlqk`) | [CONSTRUÍDO], fora do repo | Finance §1, §6 (FI-35) |
| People Hub V2 | Provedor de e-mail e de IA (não informado no dossiê) | `send-email`, `analyze-sentiment` | [PARCIAL] — provedor NÃO VERIFICADO | People Hub §3.2, §6 |
| Promo Brindes Premium V1 | Webhook de receptor comercial (não escolhido) | Entrega de briefing | [A CONSTRUIR]/desligado | Promo_Brindes_Premium_V1 §6 |
| Promo Brindes V1 | Resend | E-mail ao cliente e alerta ao comercial; webhook de entrega (Svix) | [CONSTRUÍDO] (`RESEND_API_KEY` presente em produção) | Promo_Brindes_V1 §3.2, §6 |
| Promo Brindes V1 | WhatsApp Cloud API (Meta) | Cópia do orçamento ao cliente (template `confirmacao_orcamento_promo_brindes`) | [PARCIAL]: `WHATSAPP_*` ausentes em produção | Promo_Brindes_V1 §6 |
| Promo Brindes V1 | Vercel Analytics / Speed Insights | Funil do site | [CONSTRUÍDO] | Promo_Brindes_V1 §6 |
| Promo Champions V2.1 | Evolution API (instância `wpp2` na VPS) | WhatsApp de proposta e mensagens; respostas por `whatsapp-inbound-webhook` | [PARCIAL] — 0 credenciais, 0 mensagens | Champions §6.5, `send-multichannel-message/index.ts:143-171,309-377` |
| Promo Champions V2.1 | Twilio | Discador, click-to-call, WhatsApp/SMS por credencial do vendedor | [PARCIAL] — 0 gravações | Champions §3.2, §6.8 |
| Promo Champions V2.1 | Meta Cloud API, Z-API | Provedores alternativos de WhatsApp | [PARCIAL] — sem credencial | Champions §3.2, §6.5 |
| Promo Champions V2.1 | Resend | E-mail de proposta, alertas, churn, relatórios, e-mail em massa | [CONSTRUÍDO, SEM TESTE] código | Champions §6.6, `send-transactional-email/index.ts:234-273` |
| Promo Champions V2.1 | ElevenLabs | Voz (TTS/STT) | [PARCIAL] | Champions §3.2, §6.8 |
| Promo Champions V2.1 | Lovable AI Gateway / OpenRouter | IA (previsão, perguntas em linguagem natural, coaching) | [CONSTRUÍDO, SEM TESTE] código | Champions §6.8 |
| Promo Champions V2.1 | Zendesk / Intercom / Freshdesk | Importar chamados de suporte | [PARCIAL] (146 de teste) | Champions §6.8, `helpdesk-sync/index.ts:184-195` |
| Promo Champions V2.1 | Slack | Aviso de orçamento convertido em venda | [PARCIAL] — só se `SLACK_WEBHOOK_URL` existir | Champions §6.8, `notify-quote-conversion/index.ts:265-266` |
| Promo Champions V2.1 | Bitrix24 | Sync de empresas e negócios | [CONSTRUÍDO] (ainda ligado) | Champions §6.7 |
| Promo Champions V2.1 | n8n | Só aparece como tipo de conexão no painel | [PARCIAL] | Champions §6.8, `AdminConexoesPage.tsx:104` |
| Promo Champions V2.1 | Provedor de assinatura digital | Tela `/assinatura-digital` | NÃO VERIFICADO (provedor não identificado) | Champions §3.1 |
| Promo Design V2 | OpenRouter (IA) | Remover fundo, sugerir posição, OCR, inferir guia de marca, imagens e vídeos | [PARCIAL] — `OPENROUTER_API_KEY` ausente em produção | Design §6.3 (`_shared/ai.ts:17-19`) |
| Promo Design V2 | Sentry | Erros do front | [PARCIAL] — só com `VITE_SENTRY_DSN` (NÃO VERIFICADO na Vercel) | Design §6.3 (`main.tsx:9-14`) |
| Promo Design V2 | Gotenberg (VPS) | PDF da O.S. (hoje jsPDF no navegador) | [A CONSTRUIR] | Design §6.3 |
| Promo Design V2 | Bitrix24 (via n8n da VPS) | Ver Parte 7 §4 e Parte 8.4 | ver Parte 7 §4 | Design §6.2, §9 |
| Promo Design V2 | Evolution, Gmail/Resend, Bling, bancos, transportadoras, fornecedores | — | nenhuma no código | Design §6.3 |
| Promo Finance V2 | Asaas | boleto, PIX, antecipação, webhook | [CONSTRUÍDO, SEM TESTE]: aponta para a API de produção atrás da chave `INTEGRACOES_DESATIVADAS`; conta nunca configurada | Finance §6 (`asaas-proxy/index.ts:44`) |
| Promo Finance V2 | Bling v3 | NF-e, pedidos, contas | [PARCIAL]: 0 linhas | Finance §6 (`bling-proxy/index.ts:23`) |
| Promo Finance V2 | SEFAZ | NF-e recebidas (DF-e) e manifestação; a emissão própria está desligada de propósito (`NovaNFeForm.tsx:219,477`) | [PARCIAL] (sem certificado) | Finance §6 |
| Promo Finance V2 | CNPJá | dados do CNPJ na análise de crédito | [CONSTRUÍDO] | Finance §6 |
| Promo Finance V2 | Open Finance (BB/Itaú/Bradesco) | extrato | [PARCIAL] (sandbox, 0 consentimentos) | Finance §6 |
| Promo Finance V2 | Banco Inter, Sicoob, Cresol, Transfeera, Celcoin | boleto/PIX/extrato por API | [A CONSTRUIR] | Finance §6 |
| Promo Finance V2 | Escavador / Serasa | consulta de crédito automática | [A CONSTRUIR] (plano-D33/FI-04) | Finance §6 |
| Promo Finance V2 | Evolution API | WhatsApp de cobrança e IA proativa | NÃO VERIFICADO em produção | Finance §6 |
| Promo Finance V2 | n8n | `n8n-dispatch` / `n8n-callback` | NÃO VERIFICADO se há workflow ligado | Finance §6 |
| Promo Finance V2 | VINDI | — | não existe no código | Finance §6 |
| Promo Gifts V4 | XBZ | Catálogo, estoque, imagens (API + site) | [CONSTRUÍDO] | Gifts §3.2 |
| Promo Gifts V4 | Spot / Stricker | Catálogo e estoque (webservice XML) | [PARCIAL] — sem atualização desde 22/06/2026 | Gifts §3.2 (R4c) |
| Promo Gifts V4 | Só Marcas | Catálogo e estoque (site com login, via Jina) | [CONSTRUÍDO] | Gifts §3.2 |
| Promo Gifts V4 | Asia Import | Catálogo (edge `asia-ingestion`) | [PARCIAL] | Gifts §3.2 |
| Promo Gifts V4 | n8n (`n8n.atomicabr.com.br`) | Importação dos fornecedores e envio ao Bitrix | [CONSTRUÍDO, SEM TESTE] (fora do repo; "XBZ - GESTÃO DE PRODUTOS" falhando em 11/2026, NÃO VERIFICADO hoje) | Gifts §3.2, §6.5 |
| Promo Gifts V4 | Bitrix24 (via n8n) | Negócio do orçamento | [CONSTRUÍDO] (legado) | Gifts §6.3 |
| Promo Gifts V4 | SalesPro (`SALESPRO_WEBHOOK_URL`) | Envio de orçamento | [PARCIAL] — dormente | Gifts §6.3 |
| Promo Gifts V4 | CNPJá | Consulta de CNPJ | [CONSTRUÍDO] | Gifts §6.7 |
| Promo Gifts V4 | Resend | E-mails do sistema (login, relatórios) | [CONSTRUÍDO] | Gifts §6.7 |
| Promo Gifts V4 | Cloudflare (Turnstile, Images) | Proteção de login e imagens | [CONSTRUÍDO] | Gifts §6.7 |
| Promo Gifts V4 | VirusTotal | Verificar arquivos enviados | [CONSTRUÍDO] | Gifts §6.7 |
| Promo Gifts V4 | ElevenLabs | Agente de voz | [CONSTRUÍDO] | Gifts §6.7 |
| Promo Gifts V4 | DeepSeek (Flash) e outros provedores de IA | Assistente de mockup e demais IAs | [CONSTRUÍDO, SEM TESTE]; provedor por edge NÃO VERIFICADO | Gifts §6.7 |
| Promo Gifts V4 | Jina | Leitura do site da Só Marcas | [CONSTRUÍDO] | Gifts §6.7 |
| Promo Gifts V4 | Sentry | Alertas de falha | [PARCIAL] | Gifts §6.7 |
| Promo Gifts V4 | Dropbox | Listar arquivos | [PARCIAL] | Gifts §6.7 |
| Promo Gifts V4 | MCP (agentes de IA) | Expor orçamentos e pedidos | [CONSTRUÍDO] técnico | Gifts §6.7 |
| Promo Hub (monorepo A) | Bitrix24, Evolution API, ElevenLabs | OAuth/sync, WhatsApp, voz | [PARCIAL] abandonado | Promo_Hub §6 |
| Promo Lux V2 | Raspador Google Maps próprio (Omkar, `gmaps.atomicabr.com.br`) | Captar empresas | [PARCIAL] — 24.919 execuções, `scrape_results` = 0 | Lux §6.1 |
| Promo Lux V2 | Google Places API (New) | Alternativa oficial | [PARCIAL] — desligada por flag | Lux §6.1 |
| Promo Lux V2 | CNPJá | Dados da Receita | [PARCIAL] — nunca enriqueceu | Lux §6.1 |
| Promo Lux V2 | Lusha (API + cookie) | Decisores | [PARCIAL] — 12 contatos | Lux §6.1 |
| Promo Lux V2 | LeadContact (cookie) | E-mail e telefone do decisor | [PARCIAL] | Lux §6.1 |
| Promo Lux V2 | Apollo.io | Decisores (complemento) | [PARCIAL] | Lux §6.1 |
| Promo Lux V2 | HikerAPI / Apify / BrightData | Instagram | [PARCIAL] — fila vazia; Apify não configurado | Lux §6.1 |
| Promo Lux V2 | Lovable AI Gateway (Gemini 2.5 Flash) | Agente IA, extração, notas | [PARCIAL] | Lux §6.1 |
| Promo Lux V2 | Gmail / Outlook (OAuth) | Enviar campanhas e ler respostas | [PARCIAL] — 0 caixas | Lux §6.1 |
| Promo Lux V2 | HubSpot | Enviar empresas | [PARCIAL] | Lux §6.2 |
| Promo Lux V2 | Bitrix24 | Contatos do Oráculo | [PARCIAL] | Lux §6.2 |
| Promo Lux V2 | Mapbox / Leaflet | Mapa | [CONSTRUÍDO] | Lux §6.1 |
| Promo Lux V2 | Cofre self-hosted (`supabase.atomicabr.com.br`) | Guardar cookies | [CONSTRUÍDO, SEM TESTE] código (`vault-cookie-health`) | Lux §3.3 |
| Promo Lux V2 | PhantomBuster | Raspagem LinkedIn | [A CONSTRUIR] (só estudo) | Lux §6.1 |
| Promo Supply V2 | XBZ (`api.minhaxbz.com.br:5001`) | Sincronizar pedidos e detectar pagamento (cron 30 min) | [PARCIAL] — exercitado (217 pedidos de 05/10 a 04/12, 198 pagos); parou em 04/12 15:57 UTC com 21 falhas; a rotina segue registrando "sucesso", mas o vigia abriu alerta em `system_alerts` (04/12 18:15 UTC); `xbz-api-fetch` publicada à mão | Supply §3.2, §6 |
| Promo Supply V2 | SPOT / Stricker (`ws.spotgifts.com.br` + portal) | Pedidos via API e login-robô no portal | [PARCIAL] — `spot_pedidos` 0; risco de bloqueio do robô | Supply §3.2, §6 |
| Promo Supply V2 | Asia Import, Só Marcas | Compras | [A CONSTRUIR] — só documentação no servidor | Supply §6 |
| Promo Supply V2 | OpenRouter (Gemini) | IA: leitura de NF, negociação, risco de fornecedor, compra guiada | [PARCIAL] — IA real | Supply §3.2, §6 |
| Promo Supply V2 | Resend (e-mail) | Cobrança de cotação ao fornecedor | [PARCIAL] — sem `RESEND_API_KEY`, e-mail não sai | Supply §3.2, §6 |
| Promo Supply V2 | Slack | Avisos | [PARCIAL] | Supply §6 |
| Promo Supply V2 | Banco Inter | Alvo `inter` no outbox | [PARCIAL] — sem produtor | Supply §6 |
| Promo Supply V2 | SEFAZ | Validação de NF de fornecedor com retry | [PARCIAL] | Supply §6 |
| Promo Supply V2 | ERP genérico, PunchOut (cXML), SCIM 2.0 | Sincronização, catálogo do fornecedor, provisionamento | [PARCIAL] — nenhum ERP configurado; PunchOut sem handshake real | Supply §3.2, §6 |
| Promo Supply V2 | Web Push | Notificações no navegador | NÃO VERIFICADO (não informado no dossiê) | Supply §3.3 |
| Sales Machine V1 | Unipile / PhantomBuster | LinkedIn / Instagram | [PARCIAL] — stub sem chaves | Sales Machine §6 |
| Sales Machine V1 | Lovable OAuth | Login social | [CONSTRUÍDO] | Sales Machine §6 |
| Sales Machine V1 | Webhook externo de alertas | Alertas operacionais assinados | [CONSTRUÍDO, SEM TESTE] código | Sales Machine §6, `alert-sweep.ts:167-174` |
| Sentinela V2 | Slack | Alertas de violação, resumo semanal, MTTR | [CONSTRUÍDO] 504 eventos até 11/08/2026 | Sentinela §6 |
| Sentinela V2 | Meta Cloud API ou Evolution API | WhatsApp de alerta aos gestores | [CONSTRUÍDO] 483 mensagens até 11/08/2026 | Sentinela §3.3, §6 |
| Sentinela V2 | Resend | Reset de senha, novo dispositivo | [PARCIAL] | Sentinela §6 |
| Sentinela V2 | Firebase FCM | Push no celular | [PARCIAL] | Sentinela §6 |
| Sentinela V2 | Lovable AI Gateway | OCR de capturas de tela (DLP) | [PARCIAL] | Sentinela §3.3, §6 |
| Sentinela V2 | Mapbox, TURN (WebRTC) | Mapa, visão ao vivo | [PARCIAL] | Sentinela §6 |
| Sentinela V2 | SIEM (Splunk/Sentinel/CEF) | Eventos de segurança | [PARCIAL] sem gatilho | Sentinela §3.3, §6 |
| Sentinela V2 | n8n + Gemini + Google Drive + Bitrix24 (V1) | PDF diário por colaborador para a diretoria | [CONSTRUÍDO] em fev/2026; hoje NÃO VERIFICADO | Sentinela §2, §6 |
| Singu V2 | DeepSeek | IA de cerca de 33 edges (antes era a Lovable AI) | [CONSTRUÍDO, SEM TESTE]; segredo em produção NÃO VERIFICADO | Singu §3.5, §6.4 |
| Singu V2 | ElevenLabs | Voz (TTS e transcrição) | [CONSTRUÍDO, SEM TESTE]; segredo NÃO VERIFICADO | Singu §6.4 |
| Singu V2 | Firecrawl / EnrichLayer (LinkedIn) | Raspagem de site e perfil do LinkedIn | [PARCIAL] | Singu §6.4 |
| Singu V2 | Evolution API (instância `wpp2`) | Entrada (`evolution-webhook`) e saída (`evolution-api`, `smart-notify`) de WhatsApp | [PARCIAL] instância "connecting"; faltam `EVOLUTION_API_KEY` e `EVOLUTION_INSTANCE_NAME` | Singu §6.1, §6.4; `_docs/EVIDENCIA-WHATSAPP-INGESTAO-25-11-2026.md` |
| Singu V2 | Twilio | SMS | [PARCIAL] o insert falha (MKT-002) | Singu §3.6, §6.4 |
| Singu V2 | Resend | E-mail transacional | [PARCIAL] | Singu §6.4 |
| Singu V2 | Bitrix24 | Carga inicial, webhook de ligação, envio manual de empresa/contato | [PARCIAL] | Singu §6.1, §6.2 |
| Singu V2 | n8n | Lux Intelligence; histórico de importação de CNPJ e de redes sociais | [PARCIAL] | Singu §6.1, §6.4 |
| Singu V2 | Receita Federal via BigQuery (`basedosdados.br_me_cnpj`) | Enriquecimento de CNPJ de cerca de 20 mil empresas | [CONSTRUÍDO] histórico, parado desde 28/02 | Singu §6.1, §6.5 |
| Singu V2 | Nominatim / ipapi / Leaflet | Mapa e geolocalização, chamados direto do navegador | [CONSTRUÍDO] sem proxy | Singu §6.4 |
| Singu V2 | Lusha, LeadContact, PhantomBuster, BigQuery, Bling, Mapbox, XBZ, SPOT, Rodonaves, Lalamove, Comtele | Edges **externas** hospedadas no projeto do Singu (23 sem JWT); sem código no repo | Uso NÃO VERIFICADO | Singu §3.8, §6.4; `docs/agentes/edges-externas.md` |
| Singu V2 | Apollo, BrasilAPI, ReceitaWS, CNPJá, BCB Olinda | Enriquecimento automático de CNPJ (SI-05) | [A CONSTRUIR] 0 ocorrências no código | Singu §6.4 |
| Singu V2 | Proxycurl, Stripe, GitHub, Slack, PagerDuty | Prometidos em docs | [A CONSTRUIR] | Singu §6.4 |
| Task Gifts V2 | OpenRouter | Coach de IA, curso por IA, quiz, churn, recomendação, risco de resgate | [PARCIAL] depende da lista liberada no front (NÃO VERIFICADO) | Task Gifts §3.5, §6.3 |
| Task Gifts V2 | Web Push (VAPID) | Push de campanha e segurança | [PARCIAL] 0 inscrições | Task Gifts §6.3 |
| Task Gifts V2 | Resend | E-mail de novo aparelho | [PARCIAL] secret NÃO VERIFICADO | Task Gifts §6.3 |
| Task Gifts V2 | Slack | Alertas críticos e digest | [PARCIAL] opcional | Task Gifts §6.3 |
| Task Gifts V2 | Upstash Redis, Sentry, Google OAuth (Lovable) | Rate limit, erros, login | NÃO VERIFICADO | Task Gifts §6.3 |
| Tributus | CNPJá | onboarding da empresa | [CONSTRUÍDO, SEM TESTE] no código | Tributus §4 |
| Visão V2 | SiliconFlow / Lovable AI Gateway (Gemini 1.5 Flash) | IA de visão (rosto, placa, EPI, comportamento) | [PARCIAL] | Visão §3.2, §6; `_shared/visionProvider.ts:34-86` |
| Visão V2 | Replicate (InsightFace) | Trilha alternativa de reconhecimento facial | [A CONSTRUIR] sem credencial | Visão §3.2, §6 |
| Visão V2 | MediaMTX (VPS) | Vídeo ao vivo (RTSP → HLS/WebRTC) | [PARCIAL] | Visão §1, §6 |
| Visão V2 | Telegram | Alertas e relatório de jornada | [PARCIAL] sem credencial em produção | Visão §6 Saídas |
| Visão V2 | Resend | Alertas por e-mail | [PARCIAL] sem credencial em produção | Visão §6 Saídas; `send-alert-notification/index.ts:94,122-137` |
| Visão V2 | Evolution API (padrão) | Alertas por WhatsApp | [CONSTRUÍDO, SEM TESTE] — falta a credencial | Visão §6 Saídas; `send-alert-notification/index.ts:226-243` |
| Visão V2 | Cloudflare R2 / AWS S3 Glacier | Arquivo de mídia em camadas | [A CONSTRUIR] sem objetos | Visão §3.2, §6 |
| Visão V2 | Mapbox | Mapa de câmeras | [PARCIAL] | Visão §6 |
| Visão V2 | Prometheus/Grafana/Alertmanager | Observabilidade | [PARCIAL] | Visão §6 Saídas |
| Visão V2 | Central de monitoramento 24h (SIA DC-09/Contact ID) | Despacho de alarmes | [A CONSTRUIR] dormente | Visão §6 Saídas |
| Visão V2 | Google/Apple OAuth (via Lovable) | Login | [CONSTRUÍDO] (tela `/auth`) | Visão §3.1, §5 |
| Zapp Web V2 | Evolution GO (Hostinger, instância `PRINCIPAL`) | Receber e enviar WhatsApp | [CONSTRUÍDO] | Zapp §6.1; `docs/agentes/evolution-go.md:5-12` |
| Zapp Web V2 | Gmail (Google OAuth) | E-mail do atendente: sincronização, envio, webhook | [CONSTRUÍDO, SEM TESTE] código; número de contas NÃO VERIFICADO | Zapp §6.5 |
| Zapp Web V2 | Resend | `send-email` (edge órfã) | [PARCIAL] | Zapp §3.3 |
| Zapp Web V2 | Bitrix24 | Lead a partir da conversa, sincronizar contatos, gravação de chamadas | [PARCIAL] falta `BITRIX_WEBHOOK_URL` | Zapp §6.5; `bitrix-api/index.ts:6-14` |
| Zapp Web V2 | Meta Cloud API (WhatsApp oficial) | Webhook `whatsapp-webhook` | [PARCIAL] NÃO VERIFICADO se há conexão | Zapp §6.5 |
| Zapp Web V2 | Meta CAPI | Conversões de anúncio | [PARCIAL] menu "Em Desenvolvimento" | Zapp §6.5 |
| Zapp Web V2 | ElevenLabs | TTS, STT, troca de voz, efeitos | [CONSTRUÍDO, SEM TESTE] código | Zapp §6.5 |
| Zapp Web V2 | Provedores de IA (Gemini, GPT etc.) | Copiloto, resumos, classificação | [CONSTRUÍDO] com falhas de orçamento (77% de falhas antes da PR #3544) | Zapp §3.2 D, §6.5 |
| Zapp Web V2 | Mapbox | Mapa de contatos | [CONSTRUÍDO] | Zapp §6.5 |
| Zapp Web V2 | SMS (SMSDev) | Reserva quando o WhatsApp falha | [A CONSTRUIR] | Zapp §6.5 |
| Zapp Web V2 | Asaas | Requisito de 2024 | [A CONSTRUIR]/não feito | Zapp §8 item 11 |
| hermes-promo | Slack, DeepSeek, MCPs Portainer/Supabase/GitHub/Cloudflare | Bot de infraestrutura | NÃO VERIFICADO (o dossiê só traz a identificação) | hermes-promo (`README.md:1-30`) |

---

## 3. Malha-alvo: eventos que precisam existir do pedido à entrega

**Em uma frase:** são os 39 avisos que os sistemas precisam trocar para o Champions mostrar em que etapa está cada pedido sem o Bitrix; hoje quase todos estão por construir ou pela metade.

Pelo desenho de 06/12, o **Champions é o dono do pedido**. Os outros sistemas **recebem dele e devolvem status**, e toda
mensagem sai pelo **Zapp Web V2**. A tabela lista, na ordem do fluxo, os eventos necessários para isso funcionar sem
Bitrix.

**Existe hoje?** Usa as 5 marcas (ver "Como ler"). [PARCIAL] = existe só dentro de um sistema ou só de um lado; o texto diz o que falta.

Os nomes seguem os dos planos e do código quando existem.

| # | Evento | Produtor (dono) | Consumidores | Existe hoje? | O que falta | Fonte |
|---|---|---|---|---|---|---|
| 1 | `lead.criado` (site, telefone, e-mail, WhatsApp) | Singu V2 (recebe de Promo Brindes V1, Hello V3, Zapp Web V2) | Promo Champions V2.1 | [A CONSTRUIR] | Site: webhook comercial não configurado, pedido de orçamento só vai por e-mail. Hello: lead ainda vai ao Bitrix (`CRM_CREATE=1`). Zapp: ZA-21 planejado | Promo Brindes V1 §6, §8; Hello §6; Zapp §6.5 |
| 2 | `empresa.icp_captada` | Promo Lux V2 | Singu V2 (rodízio "não ativado") | [A CONSTRUIR] | LX-01 não iniciado; o Lux guarda `companies` próprio | Lux §6.2, §8; Singu §8.5 |
| 3 | `empresa.criada` / `cliente.atualizado` / `contato.*` / `responsavel.alterado` | Singu V2 | Champions, Gifts, Zapp, Hello, Finance, Loggi, Fator X, Sentinela | [A CONSTRUIR] (como evento) | Outbox SI-02. Hoje Gifts e Zapp leem o banco do Singu direto [CONSTRUÍDO]; Champions, Hello, Loggi e Finance usam cadastro próprio | Singu §6.3, §8.3 |
| 4 | `orcamento.criado` / `quote.sent` | Promo Gifts V4 | Promo Champions V2.1 | [DEFEITO] | O Gifts aponta para o banco antigo do Champions e manda só o cabeçalho (`quote-sync-promo-champions/index.ts:16`). Falta: apontar para o banco atual; mandar o orçamento com itens; escolher a porta oficial (A, B ou C) | Gifts §6.1; Champions §6.1, §8.1-2 |
| 5 | `layout.solicitado` (O.S. de criação) | Gifts V4 / Champions V2.1 | Promo Design V2 | [A CONSTRUIR] | DE-08 / GI-11 | Design §6.1 |
| 6 | `mockup.aprovado` (pelo cliente) | Promo Design V2 | Champions, Gifts | [PARCIAL] | O link público grava `approval_tokens`, mas não avisa ninguém | Design §4.2 |
| 7 | `orcamento.enviado` (ao cliente) | Promo Champions V2.1 → Zapp Web V2 | Cliente; Fuxico (rastreio) | [PARCIAL] | O e-mail sai pelo Resend [CONSTRUÍDO]. O WhatsApp sai direto pela Evolution `wpp2`, sem credencial. Nada passa pelo Zapp | Champions §6.5-6.6; Zapp §6.4 |
| 8 | `orcamento.aprovado` (pelo cliente, por e-mail) | Promo Champions V2.1 | Gifts (status), Finance, Supply | [PARCIAL] | Hoje a aprovação é um clique do vendedor; não há aprovação por e-mail. O retorno ao Gifts (`quote_status_changed`) é provavelmente recusado | Champions §6.6, §8.5; Gifts §6.2 |
| 9 | `pedido.criado` / `pedido.formalizado` | Promo Champions V2.1 | Finance (conta a receber), Supply, Design, Estoki, Loggi (planejar frete), Singu (`registrar_pedido_erp`), Gifts (`order_created`) | [PARCIAL] | Só o Supply recebe, um evento por item, sem valor nem prazo: 284 itens de 24 a 26/11 ficaram na triagem, e o plano-D12 manda pausar. O Gifts não recebe `order_created`. O Singu tem a porta `registrar_pedido_erp` pronta e sem chamador. **Em andamento:** venda aprovada → contas a receber do Finance nas PRs abertas Champions #1079 e Finance #770 (06/12) | Champions §6.3; Supply §6; Singu §6.1; Finance FI-21; Loggi LO-01 |
| 10 | `credito.solicitado` | Promo Champions V2.1 | Promo Finance V2 | [CONSTRUÍDO] | Exercitado em teste: 160 análises de teste chegaram ao Finance (01 a 06/12), nenhuma de pedido real. Só cobre a 1ª venda; cliente recorrente com restrição não passa | Champions §6.2; Finance §6 |
| 11 | `credito.decidido` | Promo Finance V2 | Promo Champions V2.1 | [CONSTRUÍDO, SEM TESTE] | Nunca exercitado: nenhuma das 160 análises de teste foi decidida nem devolvida. Reprovado não tem fluxo: o vendedor decide fora do sistema | Champions §6.2, §8.6; Finance §4.1 |
| 12 | `os.aberta` (`pedido.item.criado`) | Promo Champions V2.1 | Promo Design V2 | [A CONSTRUIR] | DE-02; as rotinas de entrada no Design não existem | Design §6.1, §8 |
| 13 | `os.fechada` (`os.closed`) | Promo Design V2 | Fast Gravações V2, Supply, Champions | [PARCIAL] | Ao Fast [PARCIAL]: exercitado (prova em 24/11), mas sem arte, mockup, cores e nº do pedido. Ao Supply: desligado de propósito em 03/12 (PND-10). Ao Champions: não | Design §6.2; Fast §6 |
| 14 | `os.aprovada_compras` | Promo Supply V2 | Promo Design V2 | [A CONSTRUIR] | DE-17 (regra: material fabricado precisa da O.S. antes da compra) | Design §6.1 |
| 15 | `compra.emitida` / `compra.criada` | Promo Supply V2 | Champions, Estoki (previsão de chegada) | [A CONSTRUIR] | SU-05/SU-40; a outbox do Supply está vazia | Supply §6; Estoki §6.1 |
| 16 | `pagamento.solicitado` | Promo Supply V2 | Promo Finance V2 | [A CONSTRUIR] | SU-27 / FI-10. Hoje um gatilho interno cria o pagamento no próprio Supply | Supply §4.3; Finance §6 |
| 17 | `pagamento.efetuado` | Promo Finance V2 | Promo Supply V2 | [A CONSTRUIR] | FI-14 | Supply §4.4; Finance §6 |
| 18 | `compra.coleta_autorizada` | Promo Supply V2 | Loggi Flow V2 (coleta externa), Lalamove V2 (interna) | [A CONSTRUIR] | SU-29 | Supply §6; Loggi §7.1; Lalamove §6.2 |
| 19 | `corrida.solicitada` / `corrida.status` | Loggi Flow V2 ↔ Lalamove V2 | Lalamove, Loggi, Champions | [A CONSTRUIR] | LA-01 / LA-06. Hoje as duas integrações com a Lalamove são separadas | Loggi §6.3; Lalamove §6.2 |
| 20 | `coleta.realizada` | Loggi Flow V2 (Lalamove sempre via Loggi) | Estoki V2 (cria o recebimento) | [A CONSTRUIR] | LO-15 / ES-01. Hoje só muda um status interno do Loggi | Loggi §7.1; Estoki §6.1 |
| 21 | `recebimento.conferido` (com divergência/devolução) | Estoki V2 | Supply, Champions | [PARCIAL] | O estado existe só dentro do Estoki. SU-30 / ES-05 não feitos; divergência vai por e-mail manual ao fornecedor | Estoki §3.3, §4.1, §6.1 |
| 22 | `triagem.ok` | Estoki V2 | Fast (liberar gravação), Finance (2ª parcela ao fornecedor), Supply, Champions | [A CONSTRUIR] | ES-08. Aprovar na triagem não muda o lote nem avisa ninguém | Estoki §3.3, §6.1 |
| 23 | `gravacao.iniciada` / `gravacao.piloto` / `gravacao.perdas` | Fast Gravações V2 | Champions (vendedor), Supply (reposição) | [A CONSTRUIR] | FA-05 / FA-06 / FA-14. A peça piloto não existe como estado | Fast §8.2 |
| 24 | `gravacao.concluida` | Fast Gravações V2 | Champions, Estoki | [PARCIAL] | Só interno: cria a tarefa de embalagem. Nada sai do Fast | Fast §4.2 |
| 25 | `manuseio.concluido` | Fast Gravações V2 | Estoki V2 (expedição), Champions | [PARCIAL] | Só interno: cria a remessa; 0 tarefas | Fast §4.2, §4.4; Estoki §6.1 |
| 26 | `nf.autorizada` | Promo Finance V2 | Estoki (libera a expedição), Loggi (despacho), Champions | [A CONSTRUIR] | FI-37 / ES-04. No V2 a emissão de NF está desligada de propósito (`NovaNFeForm.tsx:219,477`); a NF real sai do Painel da VPS (n8n + Bling) | Finance §1, §8.1; Estoki §7 |
| 27 | `frete.cotado` / `frete.selecionado` | Loggi Flow V2 | Finance (NF), Champions, Gifts (no orçamento), Lalamove | [PARCIAL] | A cotação existe dentro do Loggi, mas a escolha não grava na entrega nem avisa ninguém. Gifts → Loggi (`/freight-quote`) só existe em documento | Loggi §4.3, §7.2; Gifts §3.7 |
| 28 | `romaneio.pronto` | Estoki V2 | Loggi Flow V2 (coleta com peso real) | [A CONSTRUIR] | ES-17 / LO-03 | Estoki §6.1; Loggi §6.3 |
| 29 | `pedido.despachado` | Loggi Flow V2 | Champions, cliente via Zapp | [PARCIAL] | O status existe e tenta avisar o cliente pela Evolution direta, não pelo Zapp ([PARCIAL]). Não chega ao Champions | Loggi §6.3; Zapp §6.4 |
| 30 | `pedido.entregue` (com comprovante) | Loggi Flow V2 / Lalamove V2 / Estoki V2 | Champions (pós-venda), Finance (prazo de cobrança) | [PARCIAL] | Existe só dentro de cada um (`entregue`, `COMPLETED` + foto, romaneio `entregue`). Nada sai | Loggi LO-21; Lalamove LA-06; Estoki §4.11 |
| 31 | `titulo.emitido` / `titulo.pago` | Promo Finance V2 | Promo Champions V2.1 | [A CONSTRUIR] | A baixa em `contas_receber` é só interna | Finance §3.2 |
| 32 | `comissao.apurada` | Promo Champions V2.1 | Promo Finance V2 (pagar), DP V3 (premiações) | [A CONSTRUIR] | O Champions calcula a comissão internamente, só na venda "ganha". O Finance não tem tabela de comissão (plano-D10) | Champions §4.6; Finance §6; DP §7 |
| 33 | `pedido.cancelado` / `pedido.alterado` | Promo Champions V2.1 | Design, Supply, Fast, Estoki, Loggi, Lalamove | [A CONSTRUIR] | DE-21/22, SU-21, FA-12/13, ES-21, LO-27/28, LA-11 | Design §6.1; Fast §8.2; Lalamove §6.2 |
| 34 | `mensagem.status` (entregue, lido, resposta) | Zapp Web V2 (gateway) | Sistema que pediu o envio (Supply, Lalamove, Loggi…) | [A CONSTRUIR] | Gateway de mensagens: 102 etapas planejadas, 0 feitas; a `public-api` responde 410 | Zapp §6.3 |
| 35 | `conversa.encerrada` (interação no contato) | Zapp Web V2 | Singu V2 | [PARCIAL] | Fila construída; 474 conversas antigas aguardam 2 segredos (só o dono cadastra, DD-23). Os segredos liberam só essas antigas; item novo nasce quando o atendente encerra a conversa na tela do Zapp (em implantação, a equipe ainda responde pelo celular) | Zapp §4.7, §6.2 |
| 36 | `ligacao.finalizada` | Hello V3 | Singu V2 (registro no contato), Champions | [A CONSTRUIR] | HE-02 / SI-10. Hoje só vai ao Bitrix | Hello §4, §6 |
| 37 | `email.aberto` / `email.clicado` | Fuxico V2 | Champions, Supply | [PARCIAL] | Sai só para o Bitrix, o Slack e webhooks genéricos (há receptor no Sales Machine) | Fuxico §6; Sales Machine §3 |
| 38 | `pedido_portal.criado` (pedido consolidado da cooperativa) | Brindes Sicoob V2 | Promo Champions V2.1 | [A CONSTRUIR] | Não está nem no plano de 100 etapas do Sicoob. Hoje o portal faz arte, pagamento, NF e envio à mão | Brindes Sicoob §2, §8.1 |
| 39 | `colaborador.criado` / `colaborador.atualizado` / `colaborador.desligado` | Departamento Pessoal V3 | Todos (Fator X, Hello, Visão, Sentinela, Task Gifts, Multiplixe, Zapp, Champions) | [PARCIAL] | `disparo-webhooks` existe sem assinante. Desde 06/12 o Sentinela copia colaboradores do DP com a chave de administrador do DP, sem agendamento (V4-03). O Fator X lê um banco de RH antigo. O desligamento não revoga acessos em outros sistemas. O DP ainda não tem fila de eventos (V4-14) | DP §4.6, §6.2; Sentinela §6; Fator X §6.1 |

**Contagem:** dos 39 eventos, **1 [CONSTRUÍDO]** (10, só a ida do crédito, exercitada em teste), **1 [CONSTRUÍDO, SEM TESTE]**
(11, a volta do crédito), **14 [PARCIAL]** (6, 7, 8, 9, 13, 21, 24, 25, 27, 29, 30, 35, 37, 39), **1 [DEFEITO]** (4) e
**22 [A CONSTRUIR]**.

**Leitura para o dono:** o caminho crítico é a espinha **4 → 9 → 12/13 → 15 → 20/22 → 24/25 → 26 → 29/30**. Enquanto ele
não existir, o Champions não mostra em que etapa o pedido está, e o Bitrix24 (ou a planilha) continua sendo o lugar
onde a operação acontece.
Para a espinha nascer, o **Singu e o DP precisam primeiro de uma fila de eventos (outbox) ou de uma API de leitura**: hoje
nenhum dos dois tem (V4-14). Sem isso, os outros sistemas continuam lendo o banco deles direto.

---

## 4. Pontes que ainda falam com o Bitrix24 e precisam ser desligadas

**Em uma frase:** antes de desligar o Bitrix, cada sistema que ainda lê ou grava nele precisa parar; aqui estão essas pontes, na ordem sugerida.

**Contexto (dossiê Bitrix24 §6):**
- O dono decidiu aposentar o Bitrix em modo "arquivo só-leitura". Nada migra como dado de processo.
- **12 sistemas ainda têm alguma ligação com o Bitrix24:** 10 com funções próprias (Champions, Gifts, Singu, Lux, Zapp,
  Finance, Fast, Loggi, Lalamove, DP), o Fuxico (escreve no Bitrix ao criar lead) e o Design (via n8n). O Hello tem código
  que lê contatos e também grava lead e registro de ligação (`Hello_V3/supabase/functions/bitrix-api/index.ts:139,149`).
  Quais delas ainda gravam dados no dia a dia: NÃO VERIFICADO (V3-C-03). A tabela abaixo também lista restos em Supply,
  Estoki, Task Gifts e Fator X.
- O plano de desligamento registrava um script criando negócios a cada 2 s ([plano de desligamento do Bitrix,
  BX-04/BX-05]); **na conferência ao vivo de 06/12 isso não aparece** (só 75 negócios alterados em lote em 06/11) (V3-S-05).
- O Bitrix tem **21 webhooks de saída para o n8n** ([plano de desligamento do Bitrix]).

**Ordem sugerida pelos próprios dossiês:**
1. **Primeiro, as que escrevem de verdade:**
   - Champions: `bitrix24-sync`, de hora em hora, nos dois sentidos.
   - Gifts: `sync-quote-bitrix` → n8n.
   - Hello: registro de ligação e lead.
   - Fuxico: atividade "e-mail aberto".
   - Fast: tenta escrever a cada mudança de status e falha.
2. **Antes de desligar, pôr o substituto no lugar:**
   - **Hello:** o Bitrix é a única saída dele. Sem o HE-02 (Hello → Singu/Champions), ele fica isolado (Hello §6).
   - **Lalamove:** a operação real de corridas roda no SPA 1690 do Bitrix com 8 fluxos n8n fora do repositório
     (Lalamove §6.2, §7).
   - **Leads:** telefonia e e-mail ainda criam cerca de 17 leads por dia útil no Bitrix (Bitrix §1).
3. **Por último, as que estão sem chamador ou sem chave:** só apagar o código e as tabelas `bitrix_*` vazias. Decisão do dono
   nos passos de remoção do Sicoob (Brindes Sicoob §8.5).

| Sistema | Ponte (função ou fluxo) | Sentido | O que mexe no Bitrix | Status hoje | Evidência |
|---|---|---|---|---|---|
| Promo Champions V2.1 | `bitrix24-sync` (cron `17 * * * *`) + `bitrix24-oauth` | lê e escreve | Empresas ↔ `clients`/`icp_data`; negócios ↔ `sales` | [CONSTRUÍDO] (ligado, tokens OAuth no banco) | Champions §6.7, `bitrix24-sync/index.ts:333-923,1102-1114` |
| Promo Gifts V4 | `sync-quote-bitrix` → n8n (`N8N_QUOTE_WEBHOOK_URL`) | escreve | Cria negócio com link do PDF (válido 7 dias) | [CONSTRUÍDO] (legado a desligar) | Gifts §6.3, `sync-quote-bitrix/index.ts:82` |
| Promo Gifts V4 | Botão "Sincronizar tudo" | escreve | Bitrix e Champions em paralelo | [CONSTRUÍDO] | Gifts §6.1, `useQuoteViewData.ts:318-355` |
| Promo Gifts V4 | `quote-sync` → n8n (+ SalesPro dormente) | escreve | Orçamento | [PARCIAL] | Gifts §6.3, `quote-sync/index.ts:132` |
| Promo Gifts V4 | `bitrix-sync` | — | — | [PARCIAL] (sem chamador) | Gifts §3.11 |
| Promo Gifts V4 | n8n "GIFTS-STORE → Bitrix24 \| Orçamento + Gravação" (webhook sem autenticação) | escreve | Cria o cartão na SPA 2272 e **apaga os cartões anteriores**; frete CIF/FOB; enquanto estiver em modo teste, tudo vai para o usuário 1 | [CONSTRUÍDO] fora do repo, em modo teste; plano manda desligar | Gifts §9; V6-C-06 |
| Promo Lux V2 | `oracle-push-bitrix` | escreve | Contato + card no SPA 1328 Stakeholders, funil 284 (VERIFICANDO_DUPLICADOS → CADASTRADO/DUPLICADO) | [CONSTRUÍDO, SEM TESTE] (nenhum envio registrado) | Lux §6.2, `_shared/bitrix-client.ts:8-16` |
| Singu V2 | `bitrix-outbound` (MKT-045) | escreve | Cria ou atualiza uma empresa ou um contato por chamada (idempotente por `bitrix_*_id`); deals ficam de fora | [PARCIAL] botão manual | Singu §3.8, §6.2 |
| Singu V2 | `bitrix24-webhook` | lê (recebe) | Fim de ligação → contato e interação no Singu | [PARCIAL] sem chamador configurado; busca contato de qualquer usuário (MKT-015) | Singu §3.8, §6.1; `bitrix24-webhook/index.ts:110-114` |
| Singu V2 | `evolution-bitrix-connector` (v7) | lê e escreve | Ponte WhatsApp ↔ Bitrix (`/inbound`, `/outbound`, `/open-chat`) | [PARCIAL] sem chamador no repo; plano manda desligar após SI-09/SI-10 | Singu §3.8, §8.3 |
| Singu V2 | `bitrix-extract-companies` (edge externa, sem código no repo) | lê | Extração de empresas (carga inicial) | [CONSTRUÍDO, SEM TESTE] histórico; uso atual NÃO VERIFICADO | Singu §3.8, §6.1 |
| Singu V2 | `bitrix24-proxy` (edge externa, sem JWT) | NÃO VERIFICADO | NÃO VERIFICADO | uso NÃO VERIFICADO | Singu §3.8 |
| Zapp Web V2 | `bitrix-api` | lê e escreve | Lista, cria e atualiza lead, contato, deal, atividade, chamada; `sync_contacts`, `push_contact`, `create_lead_from_conversation`; gravação de chamadas | [PARCIAL] falta `BITRIX_WEBHOOK_URL` | Zapp §3.3, §6.5; `bitrix-api/index.ts:6-14,120` |
| Hello V3 | `bitrix-api` + fila `crm_sync_queue` (cron `sync-crm-queue`, 5 min) | escreve | `telephony.externalcall.register/finish` (cria lead/contato se o número for novo); `crm.lead.add/update` | [CONSTRUÍDO] — é a única saída de dados do Hello; remoção prevista na onda 4 (HE-04) | Hello §6, §8 item 4; `useMultiChannelCall.ts:205-238,299` |
| Hello V3 | `bitrix-api` (`useBitrixSync`, `useBitrix`) | lê | Importa contatos, usuários e departamentos (`bitrix_users`, `bitrix_departments`) | [CONSTRUÍDO] | Hello §5, §6; `useBitrix.ts:150-215` |
| Fuxico V2 | `bitrix24-sync` | lê e escreve | `crm.contact.list/add`, `crm.deal.add`, `crm.activity.add` ("e-mail aberto" na linha do tempo do contato) | [CONSTRUÍDO, SEM TESTE] pela aba Bitrix; disparo automático NÃO VERIFICADO; remoção prevista (FU-02) | Fuxico §6, §8 item 3 |
| Promo Design V2 | `_shared/bitrix.ts` (cliente com circuit breaker) | escreve | — (só o dispatcher legado usa) | [PARCIAL] — só o dispatcher legado usa, e ele está desligado | Design §3.2, §6.2 |
| Promo Design V2 (fora do repo, VPS) | n8n "Artes - Fechamento Concluído → Bitrix24", "Artes - Notificar Bitrix24 Novo Pedido" (`/artes-novo-pedido`, **sem auth**), "Sincronizar Data Limite de Despacho", "Adicionar Tiragem" + app `fechamento-artes` (`artes.fechamentos`, 373 linhas) | escreve | SPA 1118 Fechamento O.S. e demais SPAs com data de despacho | dossiê diz "ainda em uso" (§9), mas também "NÃO VERIFICADO se o `fechamento-artes` segue ativo hoje" (§10) | Design §6.2, §7.1, §9, §10 |
| Promo Supply V2 | `process-outbox` alvo `bitrix` | escreve | — | [A CONSTRUIR] — alvo declarado, sem implementação | Supply §3.3, §6 |
| Promo Supply V2 (processo humano) | comprovante de pagamento postado "no grupo Bitrix" | escreve (manual) | chat do grupo | — processo manual, fora do sistema | Supply §9 |
| Fast Gravações V2 | `bitrix24-sync` — pull (`crm.deal.list` → ordens `BTX-<id>`) | lê | negócios do CRM | [PARCIAL] — sem chaves `BITRIX24_*`, token OAuth vazio; ~500 registros antigos | Fast §6 #3 (`bitrix24-sync/index.ts:410-466,601-613`) |
| Fast Gravações V2 | `bitrix24-sync` — push a cada mudança de status (`crm.deal.update`: etapa, qtd produzida, perdas, data) | escreve | negócios do CRM | [DEFEITO] — tenta em toda mudança e falha em silêncio (sem chaves) | Fast §4.1, §6 #3 (`jobsService.ts:283-296`) |
| Estoki V2 | `src/config/bitrix24-client.ts` (`listMotoristas`, `marcarACaminho`, `listRecebimentos`) | lê (e `marcarACaminho`) | SPA 1690 Lalamove e SPA 1502 Expedição | [PARCIAL] — sem consumidor no código; variáveis `VITE_BITRIX24` removidas | Estoki §6.1 (`src/config/index.ts:47`; `environment.ts:25-26`) |
| Loggi Flow V2 | `bitrix24-integration` (`sync_deals`, webhook de etapa, atividade de alerta) + tela `/bitrix24` | lê e escreve | SPAs 1186 "Gestão Compras" (vira coletas), 1234 "Entregas Log" (vira entregas), 1050 (ocorrências); cria atividade de alerta | [PARCIAL] → descomissionar (decisão 28/11); o webhook exige login, então o Bitrix não consegue chamar | Loggi §6.3 (`bitrix24-integration/index.ts:55,101-118,444-528,753-776`) |
| Lalamove V2 | `bitrix24-sync` (`crm.deal.update` + `crm.activity.add`), `bitrix24-process-queue`, `bitrix24-oauth-callback`, `rotate-tokens` | escreve (e OAuth) | **deals** (não o SPA 1690 que a operação usa — bug B21) | [PARCIAL]: sem credenciais; fila sem cron | Lalamove §6.2 (`bitrix24-sync/index.ts:288-330`) |
| Lalamove V2 (n8n no repo, f00–f04) | fluxos F01–F04 | lê e escreve | SPA 1690 (`crm.item.update`, campos `ufCrm276_*`) | [PARCIAL] no repo (nomes de evento inventados) | Lalamove §6.2 |
| Operação real (n8n fora do repo) | 8 fluxos "Lalamove LOG" | lê e escreve | SPA 1690; robô `DT1690_730:UC_5XQMX0` cria item no SPA 1502 "Expedição \| Entradas" | [CONSTRUÍDO] fora do repo; conteúdo atual NÃO VERIFICADO | Lalamove §6.2, §7, §9 |
| Promo Finance V2 | `bitrix24-sync`, `bitrix24-webhook` | lê e escreve | SPA de destino NÃO VERIFICADO | [PARCIAL]: tabelas `bitrix_*` vazias (banco em implantação) | Finance §3.3, §6 |
| Promo Finance V2 | `sincronizar-anomalia-bitrix24`, `log-sped-bitrix24`, `sync-profile-to-bitrix` | escreve | anomalias, registro de SPED, perfil de usuário | [PARCIAL] | Finance §3.3 |
| Tributus (no Finance) | `enviar-bitrix24-tributario` | escreve | dado tributário — NÃO VERIFICADO o quê | NÃO VERIFICADO | Tributus §5; Finance §3.3 |
| Departamento Pessoal V3 | `sincronizar-bitrix` (`department.get`, `user.get`, `WORK_POSITION`) | lê | departamentos, usuários, cargo em texto | [CONSTRUÍDO, SEM TESTE] — código publicado; tabelas de configuração e de log vazias | DP V3 §3.5-E; `supabase/functions/sincronizar-bitrix/index.ts:12,126,158,190,233` |
| Departamento Pessoal V3 | Campos `colaboradores.bitrix_id`, `bitrix_sync_status`, `timeman_*` | — | resquício de plano n8n → Bitrix Timeman | [PARCIAL] — campos sem leitor (resto de um plano n8n → Bitrix Timeman) | DP V3 §3.3, §9 |
| Sentinela V2 | V1: workflow n8n com bot do Bitrix24 | escreve | mensagem com link do PDF diário para os gestores | [CONSTRUÍDO] em fev/2026; hoje NÃO VERIFICADO | Sentinela §6, §9 |
| Task Gifts V2 | `bitrix24-webhook`, `bitrix24-oauth`, `bitrix24-api` | — | — | — removidas no PR #54; nenhuma ponte ativa. Restam tabelas `bitrix24_*` vazias, `createBitrixTaskScore` e `VITE_BITRIX_WEBHOOK_URL` no `.env.example` sem leitor | Task Gifts §3.5, §6.1, §8.9 |
| Fator X V2 | `bitrix24-webhook` | lê (recebe eventos) | Negócios, contatos, leads → `crm_*` e roteamento a agente | [DEFEITO] — recebe, mas não chega a processar (ver `bitrix24-webhook/index.ts:319-323`) | Fator_X_V2 §3.5, §6.1; `bitrix24-webhook/index.ts:319-323` |
| Fator X V2 | `crm-bitrix-sync` | lê (REST) | Carga inicial e hidratação de registros "casca" | [DEFEITO] (OAuth com 4 falhas, sem refresh) | Fator_X_V2 §3.1; `crm-bitrix-sync/index.ts:1-16` |
| Fator X V2 | `bitrix24-oauth` | — | Conectar conta | [DEFEITO] | Fator_X_V2 §3.5, §8.1 |
| Fator X V2 | `bitrix24-api` (preset `connectorPresets.ts:4`) | escreve | Criar negócio, contato, tarefa | [PARCIAL] (conector pronto) | Fator_X_V2 §6.2 |
| Brindes Sicoob V2 | `sync-quote-bitrix` (via n8n `N8N_QUOTE_WEBHOOK_URL`) | escreve | Negócio (deal) com produtos do orçamento; vendedor por mapa e-mail → ID | [PARCIAL] — sem chamador desde 28/11/2026; código ainda existe | Brindes_Sicoob_V2 §6, §8.5; `sync-quote-bitrix/index.ts:10-19` |
| Brindes Sicoob V2 | `bitrix-sync` | lê | Empresas/deals | [PARCIAL] — sem chamador; remoção prevista (§8.5 do dossiê) | Brindes_Sicoob_V2 §3.9, §6 |
| Brindes Sicoob V2 | `quote-sync` | escreve | CRM externo/n8n/SalesPro | — desativada de propósito (responde 410) | Brindes_Sicoob_V2 §3.9; `quote-sync/index.ts:12-16` |
| Brindes Sicoob V2 | Tabelas `bitrix_clients`, `bitrix_deals`, `bitrix_sync_logs` e colunas `bitrix_*` em `quotes` | — | — | — tabelas vazias; remoção depende do dono (passos 2–11) | Brindes_Sicoob_V2 §3.10, §8.5 |
| Promo Hub (monorepo A) | `bitrix24-integration`, `bitrix24-oauth`, `bitrix24-sync` | lê/escreve | OAuth/sync | — fora de uso (sem repositório ativo) | Promo_Hub §3, §6 |

**Sem ponte com o Bitrix (segundo os dossiês):** Brindes Web V1, Cérebro / Ideias / hermes-promo, Match, Multiplixe V2, People Hub V2 e My Place V2, Promo Brindes Premium V1, Promo Brindes V1, Sales Machine V1, Sentinela V2, Visão V2. Também sem ponte: Promo Supply V2 (só um alvo `bitrix` declarado, sem implementação), Estoki V2 (cliente no código, sem consumidor) e Task Gifts V2 (pontes removidas no PR #54).

---

## 5. Envios de WhatsApp, e-mail, SMS, voz e avisos que saem por fora do Zapp Web V2

**Em uma frase:** a regra do dono é que toda mensagem saia pelo Zapp, mas hoje cada sistema tem o próprio caminho para mandar WhatsApp, e-mail ou SMS, porque o Zapp ainda não recebe pedidos de envio de outros sistemas.

**Regra do dono (06/12):** toda comunicação, interna ou com cliente, humana ou automática, passa pelo Zapp Web V2.

**Hoje o Zapp não tem como receber pedidos de envio de outros sistemas:**
- O gateway de mensagens está [A CONSTRUIR] (plano de 102 etapas). Hoje o Zapp só aceita pedidos de uma pessoa logada.
- A `public-api` responde 410 (dossiê Zapp §6.3).

Por isso **cada sistema manda por conta própria**. Pelo menos 9 sistemas têm código para mandar WhatsApp sem o Zapp: Singu,
Champions, Fator X, DP, Sentinela, Visão, Loggi e Match, mais o Lalamove como reserva; o site Promo Brindes V1 tem envio pela API
oficial da Meta pronto e desligado; 4 automações n8n de alerta mandam direto pela Evolution. Somando e-mail, SMS, voz e avisos,
a tabela tem 89 envios em 30 sistemas ou fluxos, mais as 4 automações n8n de alerta (última linha) (V4-09; V1-C-03).

**O que sai de verdade hoje (status [CONSTRUÍDO] nos dossiês), por destinatário:**

| Para quem | Envio que já sai fora do Zapp | Evidência |
|---|---|---|
| Cliente | Loggi: botão "Avisar cliente por WhatsApp" pela Evolution direta ([CONSTRUÍDO, SEM TESTE] em código). O aviso automático a cada mudança de status também está pronto, mas é [PARCIAL] (chave desligada; nenhuma entrega registrada ainda) | Loggi §3.1, §3.2, §6.4 |
| Cliente | Champions: proposta por e-mail (Resend, em código) | Champions §6.6 |
| Cliente | Promo Brindes V1: confirmação de orçamento por e-mail (Resend) | Promo Brindes V1 §6 |
| Cliente | Brindes Sicoob: proposta, aprovação e status por e-mail (Resend) | Brindes Sicoob §3.9 |
| Cliente | Fuxico: e-mail pelo Gmail do vendedor | Fuxico §2 |
| Cliente | Gifts e Design: link `wa.me` e link de aprovação mandados à mão | Gifts §6.6; Design §6.1 |
| Fornecedor | Estoki: e-mail de divergência (Resend) | Estoki §3.3 |
| Fornecedor | Compras: pedido ao fornecedor por grupos de WhatsApp, fora de qualquer sistema | Supply §3.2, §7 |
| Colaborador ou candidato | DP V3: WhatsApp e holerites pela Evolution direta (32 mensagens em 01/12) | DP §3.2, §6.3 |
| Colaborador ou candidato | Match: WhatsApp por uma Evolution própria, mais e-mail (Resend) | Match §3.6, §6 |
| Gestores | Sentinela: 483 WhatsApp e 504 Slack até 11/08/2026 | Sentinela §3.3, §6 |
| Gestores | Brindes Sicoob: 42.985 avisos de aprovação (e-mail/Slack) | Brindes Sicoob §6 |

**Instâncias da Evolution fora do Zapp:**
- `wpp2` (VPS AtomicaBR): Champions, Singu, Zapp V3 legado.
- `PRINCIPAL`: Loggi.
- `lalamove`: Lalamove.
- Instância própria: Match.
- URL por empresa: DP V3.
- Padrão Evolution: Visão, Finance.

Se alguma é o mesmo número do Zapp V2: NÃO VERIFICADO (dossiê Zapp §6.4, §10).

**Lista completa:**

| Sistema | Canal | Por onde sai | Para quem / para quê | Status | Evidência |
|---|---|---|---|---|---|
| Brindes Sicoob V2 | E-mail | Resend (`send-transactional-email`) | Cliente: proposta `quote_sent`, aprovação/recusa, pedido criado, mudança de status | [CONSTRUÍDO, SEM TESTE] no código | Brindes_Sicoob_V2 §3.9, §6 |
| Brindes Sicoob V2 | E-mail / Slack | `sicoob-approval-notifications` (fila, cron 1 min) | Aprovadores Sicoob | [CONSTRUÍDO] (42.985 despachos) | Brindes_Sicoob_V2 §6 |
| Brindes Sicoob V2 | WhatsApp | Canal `whatsapp` na fila `dispatch-notification-queue` | Usuários | [PARCIAL]: envio real não encontrado | Brindes_Sicoob_V2 §6, §8.8 |
| Brindes Sicoob V2 | Voz | ElevenLabs (`voice-agent`, `elevenlabs-tts`) | Usuário do portal (agente de voz) | [CONSTRUÍDO] | Brindes_Sicoob_V2 §3.9 |
| Brindes Web V1 | E-mail | `mailto:contato@brindeshub.com.br` no navegador | Contato comercial / contratar plano | [PARCIAL] (não grava nada) | Brindes_Web_V1 §6 |
| Brindes Web V1 | WhatsApp (link) | Link de WhatsApp da própria empresa anunciante | Comprador → anunciante | [CONSTRUÍDO] (só link) | Brindes_Web_V1 §3.1 |
| Departamento Pessoal V3 | WhatsApp | Evolution API direta, URL/chave por empresa (`whatsapp-send`, `distribuir-holerites`) | colaboradores: mensagens e holerites | [CONSTRUÍDO] 32 logs em 01/12 | DP V3 §3.2, §6.3; dossiê Zapp §6.4 (`whatsapp-send/index.ts:9-12,106`) |
| Departamento Pessoal V3 | E-mail | Resend (`enviar-email-admissao`, `alertas-dp`, `enviar-relatorio`) | candidatos e RH: admissão, alertas, relatórios | [PARCIAL] | DP V3 §3.2, §6.3 |
| Departamento Pessoal V3 | Slack | `folha-metrics` | RH/TI: alerta da folha | [PARCIAL] | DP V3 §3.2 |
| Estoki V2 | e-mail | Resend (`alerta-divergencia-fornecedor` → `send-email-alert`; `notification-email`; `relatorios-agendados-enviar`) | fornecedor (divergência, botão manual); relatórios agendados | [CONSTRUÍDO, SEM TESTE] — chave NÃO VERIFICADO | Estoki §3.3, §6.2 |
| Estoki V2 | WhatsApp / SMS | edges `send-whatsapp`, `notification-whatsapp`, `send-sms`, `notification-sms` (stubs; não usam Evolution/Zapp) | — | [PARCIAL] — não publicadas / stubs | Estoki §3.9, §6.2 |
| Estoki V2 | Slack | `notify-slack` (webhook) | avisos internos | [PARCIAL] — não publicada | Estoki §3.9 |
| Fast Gravações V2 | e-mail | Resend (`cron-alert-email`, `send-email-report`, `send-tpm-email`, `send-loss-risk-alert`) | alertas de rotina, relatórios, manutenção, risco de perda | [PARCIAL] — sem `RESEND_API_KEY` | Fast §3.2, §6 #13 |
| Fast Gravações V2 | WhatsApp / SMS | Twilio (só variável de ambiente) | avisos de manutenção | [CONSTRUÍDO, SEM TESTE] — só a variável de ambiente; canal simulado | Fast §6 #15 |
| Fator X V2 | WhatsApp | `whatsapp-outbound` / `whatsapp-router` (Meta Cloud API / Twilio; autorresposta OpenClaw) | Cliente: respostas automáticas de agente | [PARCIAL] | Fator_X_V2 §3.5, §6.2, §8.2 |
| Fator X V2 | WhatsApp | `whatsappOutboundService` com 4 provedores (Twilio/Meta/Z-API/Evolution) | Agentes de IA | NÃO VERIFICADO no dossiê do Fator X (citado pelo do Zapp) | Zapp_Web_V2 §(tabela de envios, "Fator X V2") |
| Fator X V2 | E-mail / WhatsApp / Slack | `crm-cadence-runner` (passos de cadência) | Contatos do CRM próprio (prospecção) | [PARCIAL] | Fator_X_V2 §3.3, §3.5 |
| Fator X V2 | E-mail | `sendEmail()` — "retorna sucesso sem entregar" | — | [A CONSTRUIR] | Fator_X_V2 §6.2 |
| Fator X V2 | Slack | `slack-alert-dispatcher`, `slack-agent-notify` | Alertas internos | [PARCIAL] (sem chamador) | Fator_X_V2 §6.2 |
| Fator X V2 | Voz | `voice-synthesize`, `text-to-speech`, `voice-session` | Agentes de voz | não informado no dossiê (destinatário) | Fator_X_V2 §3.5 |
| Fuxico V2 | E-mail | Gmail do próprio vendedor (a extensão só insere pixel e links) | Propostas e follow-ups ao cliente | [CONSTRUÍDO] | Fuxico §2, §3.4 |
| Fuxico V2 | E-mail | Resend (`process-scheduled-reports`) | Relatórios agendados aos usuários | [CONSTRUÍDO] | Fuxico §3.3 |
| Fuxico V2 | Slack / Teams / push | webhook, Web Push | Alertas de abertura ao vendedor | [CONSTRUÍDO, SEM TESTE] (Teams NÃO VERIFICADO) | Fuxico §6 |
| Hello V3 | Voz | Tronco SIP direto do navegador (`jssip`) | Ligações com clientes | [CONSTRUÍDO, SEM TESTE] código; operadora atual NÃO VERIFICADA | Hello §6 |
| Hello V3 | E-mail | Resend (`notify-blocked-ip`, `notify-new-device`) | Alertas de segurança aos usuários | [CONSTRUÍDO] | Hello §6 |
| Hello V3 | WhatsApp (ligação) | Wavoip | Ligação por WhatsApp | [PARCIAL] fachada, não envia nada de verdade | Hello §3.2 |
| Lalamove V2 | WhatsApp | Evolution direta, instância padrão `lalamove` (reserva quando o canal Zapp está ausente) | motorista, fornecedor, contato de coleta/entrega: confirmação, aproximação, chegada | [PARCIAL]: nada sai em produção (sem segredos, `shadow_mode=true`) | Lalamove §3.7, §6.2; Zapp §6.4 (`send-notification/index.ts:1270-1337`) |
| Lalamove V2 | E-mail | Resend (`send-notification`, `new-device-alert`) | equipe: alertas, novo dispositivo | [PARCIAL]: sem segredo | Lalamove §6.1 |
| Lalamove V2 | SMS | Comtele/Zenvia/Twilio | reserva do WhatsApp | [PARCIAL]: `sms_provider='none'` | Lalamove §6.1 |
| Lalamove V2 | Slack | `send-notification` | equipe: alertas | [PARCIAL]: sem segredo | Lalamove §6.1 |
| Lalamove V2 (n8n) | Bitrix/n8n | `send-notification` canais Bitrix24 e n8n | NÃO VERIFICADO (não informado no dossiê) | [PARCIAL] | Lalamove §3.9 |
| Loggi Flow V2 | WhatsApp | Evolution direta, instância padrão `PRINCIPAL` (`notify-client-status` → `whatsapp-notification` → `evolution-whatsapp`) | cliente: aviso automático a cada mudança de status da entrega; `send_custom` permite texto livre a qualquer número | [PARCIAL] (flag `whatsapp_notifications_enabled`; 401 provável no gatilho; 0 entregas) | Loggi §3.2, §6.4; Zapp §6.4 (`evolution-whatsapp/index.ts:21-25,70-71`) |
| Loggi Flow V2 | WhatsApp | Evolution direta (`evolution-whatsapp`) | transportadoras: pedido de cotação ("Nexus Blast") e leitura da resposta por IA | [PARCIAL] | Loggi §3.1, §6.1 |
| Loggi Flow V2 | WhatsApp | Evolution direta | cliente: botão "Avisar cliente por WhatsApp" em Envios | [CONSTRUÍDO, SEM TESTE] no código | Loggi §3.1 (`AvisarClienteWhatsApp.tsx`) |
| Loggi Flow V2 | E-mail | Resend (`resend-email`, `scheduled-reports`) | equipe: relatórios agendados, alertas de segurança, digest | [CONSTRUÍDO] | Loggi §3.2, §6.4 |
| Loggi Flow V2 | E-mail | — | transportadora: "Email Automático Enviado" na cotação | [PARCIAL]: nada é enviado | Loggi §3.1 (`CotacaoMultiCanal.tsx:432-437`) |
| Loggi Flow V2 | Web push | VAPID (`push-send`) | usuários | [PARCIAL] | Loggi §3.2 |
| Match | WhatsApp | `send-whatsapp` → **Evolution API própria do Match** | Candidatos: convites, lembretes, comunicações | [CONSTRUÍDO] | Match §3.6, §6, §8.9 |
| Match | E-mail | `send-email` → Resend | Candidatos | [CONSTRUÍDO] | Match §6 |
| Match | E-mail/WhatsApp (canal não detalhado) | `interview-reminders` | Candidato e entrevistador: lembrete de entrevista | [CONSTRUÍDO, SEM TESTE] no código | Match §3.6 |
| Match | Slack / Teams | Serviço no front, sem edge | Avisos | [PARCIAL] | Match §6 |
| Multiplixe V2 | E-mail | Resend | Interno: alertas de segurança e resumo semanal aos admins | [CONSTRUÍDO, SEM TESTE] código | Multiplixe §3, §6 |
| Multiplixe V2 | Push / Slack | `send-push` (Web Push); `webhook-dispatch` (formato Slack) | Interno: notificações e eventos de aprendizagem | [CONSTRUÍDO, SEM TESTE] código | Multiplixe §3, §6 |
| My Place V2 | Notificação/digest | `notificacoes-digest` (canal não informado no dossiê) | colaboradores | [PARCIAL] | People Hub §3.5, §6 |
| People Hub V2 | E-mail | `send-email` (provedor não informado no dossiê) | usuários | [PARCIAL] | People Hub §3.2, §6 |
| Promo Brindes V1 | E-mail | Resend | Cliente: confirmação com protocolo | [CONSTRUÍDO] | Promo_Brindes_V1 §6 |
| Promo Brindes V1 | E-mail | Resend para `adm01@promobrindes.com.br` (padrão; webhook não configurado) | Time comercial: alerta de orçamento/contato/ajuste | [CONSTRUÍDO] | Promo_Brindes_V1 §6; `api/_lib/commercialTeamAlerts.ts:22-32` |
| Promo Brindes V1 | WhatsApp | WhatsApp Cloud API oficial da Meta (template `confirmacao_orcamento_promo_brindes`) | Cliente: cópia do orçamento | [PARCIAL]: desligado (sem credencial) | Promo_Brindes_V1 §6, §8 |
| Promo Brindes V1 | WhatsApp (link) | `wa.me` com número comercial | Cliente inicia conversa | [CONSTRUÍDO] (só link) | Promo_Brindes_V1 §6; `Layout.tsx:194,288` |
| Promo Champions V2.1 | WhatsApp / SMS | Evolution instância `wpp2` (VPS), Twilio, Meta Cloud ou Z-API, pela credencial do vendedor (`send-multichannel-message`) | Cliente: proposta e mensagens de cadência | [PARCIAL] — 0 credenciais, botão responde "sem credenciais" | Champions §6.5 |
| Promo Champions V2.1 | E-mail | Resend (`send-transactional-email`, `email-bulk-send`) | Cliente: proposta com link do PDF; e-mail em massa; alertas e relatórios internos | [CONSTRUÍDO, SEM TESTE] código | Champions §6.6 |
| Promo Champions V2.1 | Voz | Twilio (click-to-call) + ElevenLabs | Ligações do vendedor ao cliente | [PARCIAL] — 0 gravações | Champions §3.2 |
| Promo Champions V2.1 | SMS (código MFA) | `mfa-sms-code` (provedor não informado no dossiê) | Usuário interno: segundo fator de login | NÃO VERIFICADO | Champions §3.2 |
| Promo Champions V2.1 | Slack | `SLACK_WEBHOOK_URL` | Interno: aviso de venda convertida | [PARCIAL] | Champions §6.8 |
| Promo Design V2 | WhatsApp (manual) | link `wa.me` de compartilhamento no Magic Up | usuário compartilha imagem | [CONSTRUÍDO] (manual) | Design §2 (`DownloadMenu.tsx:85`) |
| Promo Design V2 | qualquer (manual) | designer copia o link de aprovação e envia "por fora" | cliente aprova o mockup | [CONSTRUÍDO] (manual) | Design §6.1 (`MockupEditor.tsx:1068-1110`) |
| Promo Design V2 (processo real via Bitrix/n8n) | WhatsApp / e-mail | n8n a partir do Bitrix (fora do repo) | vendedor envia proposta + mockups ao cliente | processo atual, fora dos repositórios; instância/canal exato NÃO VERIFICADO | Design §7.1 passo 6 |
| Promo Finance V2 | WhatsApp | Evolution direta (`whatsapp-ia-proativo`, régua de cobrança, `whatsapp-webhook` de entrada) | cliente: cobrança e relacionamento por IA | [CONSTRUÍDO, SEM TESTE] — régua de cobrança ainda não exercitada (banco em implantação) | Finance §3.2, §6 |
| Promo Finance V2 | E-mail | não informado no dossiê qual provedor (`enviar-alerta-email`, `enviar-digest-conformidade`, régua) | cliente (cobrança) e equipe (alertas, digest) | [PARCIAL] | Finance §3.2, §3.3 |
| Promo Finance V2 | Web push | `send-push-notification` | usuários | NÃO VERIFICADO (não informado no dossiê) | Finance §3.3 |
| Promo Gifts V4 | WhatsApp | Link `wa.me` aberto pelo vendedor (manual), PDF anexado à mão | Cliente: texto da proposta | [CONSTRUÍDO] (manual) | Gifts §6.6, `useQuoteViewData.ts:255-274` |
| Promo Gifts V4 | E-mail | Resend (`send-transactional-email`) | Interno: login, relatórios, digest; proposta ao cliente NÃO VERIFICADO | [CONSTRUÍDO] | Gifts §6.6, §6.7 |
| Promo Hub (monorepo A) | WhatsApp | `evolution-api`, `evolution-webhook` | — | Abandonado | Promo_Hub §3, §6 |
| Promo Lux V2 | E-mail | Gmail / Outlook do usuário por OAuth (`campaign-dispatch`) | Prospects: campanhas outbound | [PARCIAL] — falta conectar as caixas de e-mail (nenhuma conectada ainda) | Lux §3.2, §6.1 |
| Promo Lux V2 | E-mail | `send-scheduled-reports` (provedor não informado no dossiê) | Interno: relatórios agendados | [CONSTRUÍDO] (não informado o uso) | Lux §3.2 |
| Promo Supply V2 | e-mail | Resend | cobrança de cotação ao fornecedor | [PARCIAL] — sem `RESEND_API_KEY`, não sai | Supply §3.2 |
| Promo Supply V2 | WhatsApp | `process-outbox` alvo `whatsapp` (meio não informado no dossiê) | — | [PARCIAL] — outbox vazia, sem produtor | Supply §3.3 |
| Promo Supply V2 | Slack | NÃO VERIFICADO (meio não informado no dossiê) | avisos | [PARCIAL] | Supply §6 |
| Promo Supply V2 (processo humano) | e-mail / WhatsApp / telefone | fora do sistema | pedido ao fornecedor; grupos de WhatsApp de Compras recebem o pedido | — processo manual, fora do sistema | Supply §3.2, §7 |
| Sales Machine V1 | WhatsApp / SMS / e-mail | Singu (`evolution-api` = Evolution direto; `send-sms-campaign`; `sequence-processor`) | Prospects: cadência e broadcast | [PARCIAL] — falta preencher o `singu_id` dos prospects | Sales Machine §6, §8 (ZA-01) |
| Sentinela V2 | WhatsApp | Meta Cloud API ou Evolution API (`send-whatsapp`, env `WHATSAPP_PROVIDER`) | gestores: alerta de violação | [CONSTRUÍDO] 483 mensagens até 11/08/2026 | Sentinela §3.3, §6 |
| Sentinela V2 | Slack | `slack-notify` e afins | gestores: violações, resumo semanal | [CONSTRUÍDO] 504 eventos até 11/08/2026 | Sentinela §6 |
| Sentinela V2 | E-mail | Resend | usuários: reset de senha, novo dispositivo | [PARCIAL] | Sentinela §6 |
| Sentinela V2 | Push | Firebase FCM | celulares: contestação, avisos | [PARCIAL] | Sentinela §6 |
| Singu V2 | WhatsApp | Evolution direta (`evolution-api`, 44 ações; `smart-notify`) — instância `wpp2` | Notificações e envios a contatos; também usado pelo Sales Machine para cadência | [PARCIAL] falta `EVOLUTION_API_KEY` | Singu §3.8, §6.4; Zapp §6.4; Sales Machine §6 |
| Singu V2 | WhatsApp | `evolution-bitrix-connector` (Evolution ↔ Bitrix) | Conversas espelhadas no Bitrix | [PARCIAL] sem chamador | Singu §3.8 |
| Singu V2 | SMS | Twilio (`send-sms-campaign`) | Campanhas de SMS | [PARCIAL] o insert falha | Singu §3.6, §6.4 |
| Singu V2 | E-mail | Resend (`send-transactional-email`, `sequence-processor`, `send-survey`) | E-mail transacional, sequências, NPS | [PARCIAL] sem disparo de campanha | Singu §3.6, §6.2 |
| Singu V2 | Voz | ElevenLabs (`elevenlabs-tts`, `voice-agent`) | Voz/TTS | [CONSTRUÍDO, SEM TESTE] código; segredo NÃO VERIFICADO | Singu §3.8, §6.4 |
| Singu V2 | Push | Web Push (`send-push-notification`) | Usuários | [PARCIAL] VAPID ausente | Singu §3.8 |
| Task Gifts V2 | E-mail | Resend (`detect-new-device`) | colaborador: aviso de novo aparelho | [PARCIAL] | Task Gifts §3.5, §6.2 |
| Task Gifts V2 | Push | Web Push (VAPID) | colaboradores: campanhas, segurança | [CONSTRUÍDO, SEM TESTE] — nenhum aparelho inscrito ainda | Task Gifts §6.2 |
| Task Gifts V2 | Slack | `dispatch-critical-alert`, `security-weekly-digest` | admin/TI: alertas | [PARCIAL] opcional | Task Gifts §6.2 |
| Tributus (no Finance) | E-mail | `enviar-relatorios-tributarios-agendados` (provedor não informado no dossiê) | relatórios tributários agendados | NÃO VERIFICADO | Tributus §4 |
| Visão V2 | WhatsApp | POST `{WHATSAPP_API_URL}/message/sendText/{instance}` (padrão Evolution, direto) | gestores: alertas | [A CONSTRUIR] sem credencial | Visão §6 Saídas; `send-alert-notification/index.ts:226-243` |
| Visão V2 | E-mail | Resend | gestores: alertas e manutenção | [PARCIAL] sem credencial | Visão §6 Saídas |
| Visão V2 | Telegram | Bot API (`send-telegram`, `telegram-bot`) | gestores: alertas, relatório de jornada | [PARCIAL] sem credencial | Visão §3.2, §6 Saídas |
| Zapp Web V3 (legado) | WhatsApp | Evolution v2/Baileys + RabbitMQ (AtomicaBR, instância `wpp2`) | Clientes (outra linha do Zapp, ainda no ar) | NÃO VERIFICADO se atende o mesmo número e se tem usuários (ficha curta na Parte 6, §9) | Zapp §10, §11 |
| hermes-promo | Slack | Bot Hermes | Interno (infraestrutura) | NÃO VERIFICADO (não informado no dossiê) | hermes-promo (`README.md:1-30`) |
| n8n da VPS (4 automações de alerta, fora dos repositórios) | WhatsApp | Evolution direta: "QR Alert — wpp2", "QA Imagens → WhatsApp Alert v2", "zapp-health-guard → WhatsApp Alert", "Infra Health Guard → WhatsApp Alert v2" | Interno: alertas de conexão, imagens e saúde do Zapp e da infraestrutura | [CONSTRUÍDO] fora do repo | V4-09 (leitura do n8n, 06/12) |

---

*Fontes: dossiês em `sistemas/` (um por sistema), `anexos/BITRIX24-LINHA-DO-TEMPO.md` e as validações V1 a V6 de 06/12 (`validacao/V1-COMERCIAL.md` a `V6-SERVIDOR-BITRIX.md`). Cada linha cita a seção, o arquivo ou o achado de origem.*


---

# PARTE 8 — BITRIX24: O QUE O DONO DESENHOU E QUEM HERDA CADA PEÇA

O Bitrix24 (`promobrindes.bitrix24.com.br`) foi a primeira versão da linha do tempo da empresa: um kanban por departamento, do orçamento à entrega. **Ele vai ser aposentado.** Os kanbans de processo serviram como **especificação**: os cartões eram de teste (decisão do dono). Os dados reais no Bitrix são os **cadastros** (51.916 empresas, 7.868 contatos, 591 fornecedores) e os **leads** que entram todos os dias (~17 por dia útil).

Detalhe completo: `anexos/BITRIX24-LINHA-DO-TEMPO.md` — inventário de 124 SPAs em 19 seções (§2), cada kanban com etapas, responsáveis e robôs (§3), o encadeamento (§4), os campos (§5), o de→para (§6), as lacunas (§7) e os departamentos sem kanban (§8).

> Fonte: auditoria SPA a SPA de 27/11/2026 e documentos de regras de 26/11/2026, lidos de cópias locais. Os pontos principais foram **conferidos ao vivo em 06/12/2026** (seção 8.5). Os BizProc 2406, 3106, 3162, 4340 e 2942, citados nos documentos antigos, **não existem mais no portal**: nenhum dos 170 modelos tem esses números (vão de 19 a 5558); foram trocados por versões novas (ex.: o 4530 "Arte Atualiza Orçamento" no lugar do 2406) e não há nada a verificar com eles (`bizproc.workflow.template.list`, 06/12; V6 B-01). **Continuam SEM PROVA:** os robôs de etapa do Orçamento e os robôs de tarefas/listas. A API do Bitrix não os mostra (`bizproc.robot.list` e `crm.automation.trigger.list` devolvem lista vazia); só a tela de automação do portal mostra (V6 B-05).

## 8.1 Como o pedido andava no Bitrix (cadeia de robôs)

```
Lead ─(converter)→ Orçamento (11 etapas) ─"Solicitação de Layout"→ robô 522 → Artes 1114 (Coordenação → Designer)
      → Item | Orçamento 2284 ─(robô 1786 devolve)→ Orçamento "Revisão de Layout" → "Enviar" (robô 1714: Whatcrm/e-mail)
      → "Aprovado" ─robô 490→ Negócio funil 30 "Validar Dados" → "Análise Cadastral 1ª venda" → SPA 2006 Crédito
      → "Aprovado Financeiro" → "Desagrupar Itens" ─robô 736→ Item | Negócio 2054 (+ NF 1474 + Planejamento Log 1452)
      → Item ─robô 1810→ Fechamento O.S. 1118  ∥  Solicitação Revenda 2212 → Ordem de Compra 2216 ─robô 3066→ Contas a Pagar 1136
      → Acompanhamento 2226 ─robô 2454→ Lalamove 1690 / Acompanhamento Log 1230 / Cotações Log 1218 → Coletas 1222
      ─robô 1018→ Expedição Entradas 1502 → Recebimento/Triagem 2178 → Gravação (20 SPAs) → Manuseio 1518
      → NF 1474 → Expedição Saídas 1506 → Box 1510 → Acompanhamento Log 1230 → Entregas 1234
      Boleto 1238 (manual) · Pós-venda funil 0 (nada cria cartão) · Visão 360º funil 42 / 1722 (linha do tempo completa, desenho)
```

Totais: 20 robôs de etapa em 14 funis, 170 BizProc, **0 gatilhos**; de Expedição Entradas em diante **nenhum robô move o cartão**. Dos 170 BizProc, **156 foram reescritos por IA em novembro/2026** (o nome termina em "(Claude)", alterados entre 04 e 06/11). As regras são do dono; a camada de automação é que foi refeita. Os 5 modelos "ZZ Sonda" do Orçamento (4844, 4846, 4848, 4850, 4854) são só de teste e não fazem parte do processo; o plano de desligamento manda excluí-los (item BX-08) (`bx/templates.json`; V6 B-02).

**Mais robôs do Orçamento (BizProc lidos ao vivo em 06/12; V6 B-04):**
- **4776:** ao criar ou alterar o orçamento, na etapa "Solicitação Layout", abre **um cartão de mockup por item** na SPA 2284 (responsável fixo) e avisa o vendedor.
- **4840:** copia o número do orçamento para o negócio (usa o modelo 4838).
- **4526 e 4528:** dão ao cartão o nome padrão "ORÇ-0{nº}/26 | ORÇAMENTO | …".
- **4504:** liga o contato à empresa.
- **4852 "Fila | Prazo e Cobrança":** dá a cada orçamento um **prazo de retorno ao cliente pela prioridade: 4 h, 24 h ou 48 h**, e avisa quando estoura (V6 B-03). É a mesma régua 4h/24h/48h que o dono mandou o Champions herdar na cadência de follow-up (decisão plano-D3 de 25/11).

**Funil "Planejamento da Gravação" (ordem conferida ao vivo em 06/12; V6 B-08).** Há dois modelos de funil nas 20 SPAs de Gravação:
- **Técnicas principais (9 etapas):** Criar agendamento → Material agendado → Urgente → Diária → **Em gravação → Aprovação da peça piloto → Material finalizado → Material coletado** (sucesso) → Pendências. É a ordem de 10 das 11 SPAs de 9 etapas (ex.: 1288, 1292, 1296, 1300, 1304, 1308, 1312, 1970, 2050).
- **Técnicas de apoio (7 etapas):** Telas/Clichês 1702, Corte 1974, Sublimação 1978, Decalque 1988 e Aplicação 1992 seguem um funil curto: Fila → Agendado → Produção → Finalizado.

**Atenção ao migrar a Visão 360º (V6 B-07):** no funil 42 "Visão 360º | Pedidos", a etapa "Em Transporte | Cliente" está marcada como **fracasso** e fica **depois** de "Pedido | Entregue". É defeito de desenho do Bitrix e não deve ser copiado. No sistema novo, a ordem certa é Em transporte → Entregue.

## 8.2 De → para

| No Bitrix24 | Passa a ser | Passo (Parte 3) |
|---|---|---|
| Lead, telefonia, e-mail, Canal Aberto, Whatcrm | **SINGU** (lead/empresa/contato) + **Hello V3** (telefonia) + **Zapp V2** (WhatsApp/e-mail) | P03–P05 |
| Empresas 1316, Stakeholders 1328, Fornecedores 1320, Transportadoras 1324, Prospecção | **SINGU** (dono de clientes, fornecedores e transportadoras); captação no **Promo Lux** | P01–P02 |
| Orçamento (QUOTE), Item \| Orçamento 2284, Cotações Comercial 2018 | **Promo Gifts V4** (montagem, número, PDF) → **Champions** (acompanhamento) | P07–P13 |
| Robô 1714 (envio da proposta) | **Zapp V2** chamado pelo Champions | P11 |
| Artes \| Criação 1114, Fechamento O.S. 1118, Ficha Técnica 2042 | **Promo Design V2** | P08, P20 |
| Negócio funil 30, Item \| Negócio 2054, Visão 360º (funil 42 / 1722), Pós-venda funil 0, Follow Up 1954, SDR 2010 | **Promo Champions V2.1** | P06, P12–P18, P42 |
| Prêmios e ranking de vendas automáticos (feitos por n8n + Bitrix: prata e ouro no dia, semana, empresa ativada) | **Promo Champions V2.1** (gamificação, decisão plano-D24 de 26/11; valores a confirmar pelo dono) | P44 |
| Análise \| Cadastro 2006 | **Promo Finance V2** (crédito) | P16 |
| Contas a Pagar 1136 e afins, Auditoria de Saídas 1140 | **Promo Finance V2** | P23, P41 |
| Separação anti-fraude do pagamento: "Pagamentos Compras" (SPA 1436, visão de Compras) e "Compras – Financeiro CP" (SPA 1424, visão só do Financeiro), com fornecedor, cliente e valor espelhados. Desenho do dono no HEFLO (§8.3); essas duas SPAs **não estão** entre as 124 de hoje (a 1436 foi trocada pelo funil PIX da 1136 + Ordem de Compra 2216 — anexo §2.3) | **Promo Supply V2** (Compras pede e acompanha) + **Promo Finance V2** (paga, em visão que Compras não vê) | P23 |
| NF 1474/1470, Boleto 1238, PIX 1242, Contas a Receber 1674, Conciliação 1432, Controladoria | **Promo Finance V2** | P19, P36, P40 |
| Compras 2.0 (2212, 2216, 2226), funil Homologação (1632) da SPA 2212, Suprimentos 1370 | **Promo Supply V2** | P21–P25 |
| Logística (1452, 1218, 1222, 1230, 1234, 1226, SPA 1810 Validação \| Transporte) | **Loggi Flow V2** | P26–P27, P35, P38–P39 |
| Lalamove 1690 | **Lalamove V2** | P26–P27 |
| Expedição Entradas 1502, Saídas 1506, Box 1510, Recebimento/Triagem 2178, Armazenagem 2186, Inventário 2194 | **Estoki V2** | P28–P30, P34, P37 |
| Gravação (20 SPAs), Telas/Clichês 1702, Manuseio 1518, Conserto 1744 | **Fast Gravações V2** | P31–P33 |
| DP, RH, Produtividade, Metas (≈25 SPAs) | **Departamento Pessoal V3** (+ Task Gifts para tarefas/indicadores) | — |
| Limpeza (funil por dia da semana, nunca configurado) | **nenhum** (fora do escopo; insumos pelo Supply/Estoki — Parte 4) | — |
| Bot Lia (chat) | **Fator X** (decisões plano-D13 e plano-D27 de 26/11: todo bot nasce no Fator X; o Zapp só transporta) | — |
| Usuários-robô do Bitrix: "Alê" (chatbot), "LogPromo" (robô da Logística), "Claude Robô" (2 contas), contas genéricas "Compras01", "Financeiro - Pagamentos" e "Suporte Fale Fácil" | **Fator X** (robôs de IA) ou desativar no desligamento | — |
| Tarefas do Bitrix | **Task Gifts V2** (provável; NÃO VERIFICADO) | — |
| Tecnologia \| Processos (8 SPAs) | **nenhum** (fora do escopo) | — |

> Fontes das linhas novas (06/12/2026): separação anti-fraude — servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Bitrix24\Projeto Bitrix 2026\HEFLO_TEMPLATE_PROMO_BRINDES (2).docx` §8.3 e `crm.type.list` ao vivo (V6 A-15); usuários-robô — `user.get` ao vivo (V3 L-07); Limpeza — V3 C-09; 1632 é funil da SPA 2212, e 1810 é ao mesmo tempo uma SPA (Validação | Transporte) e o robô 1810 da 8.1 (V6 B-09); prêmios — V5-34. A regra de fundo vale para as duas linhas de pagamento: **Compras só paga fornecedor com autorização do Financeiro** (arquitetura aprovada pelo dono, README dos planos §4.1).

## 8.3 O que o Bitrix tinha e ainda não tem casa (resumo do anexo §7)

1. Pedido de acesso de TI para colaborador novo (Fase 4 da contratação).
2. Assinatura eletrônica de documentos e listas com aprovação (despesas, viagens).
3. Tarefas do Bitrix (substituto não nomeado).
4. Telefonia (depende da operadora do Hello V3; decisão plano-D29 de 26/11: portar as 5 linhas do Bitrix para o tronco do Hello — pendente de operadora e custo).
5. Homologação de fornecedor/transportadora/motorista — **nunca foi exigida**; é regra nova.
6. Régua de cobrança e cadência de follow-up — só desenho. **Exceção:** o prazo de retorno do orçamento ao cliente (4 h, 24 h ou 48 h pela prioridade, com aviso ao estourar) existe e está construído no Bitrix (BizProc 4852; V6 B-03).
7. Motivo de perda do orçamento — não foi construído no Bitrix, mas o dono já tinha a lista no planejamento: **Valor, Prazo, Atendimento, Desistiu da compra** (servidor, `Promo Champions\…\Comercial - Closer\…Pipeline…Orçamentos.xlsx`; V6 A-03).
8. Parcelas permitidas na análise de crédito — não existia campo.
9. Formalização do pedido com o cliente — saiu do funil do Bitrix em 2026, mas **é feita fora dele desde set–out/2026**: o vendedor manda o e-mail-modelo, o cliente responde "APROVADO", a conversa vai para o financeiro@, um fluxo do n8n grava em `financeiro.aprovacao_pedidos` e o Financeiro aprova no Painel Financeiro. Regra do dono (RN-24): vale a resposta do e-mail corporativo da empresa compradora; WhatsApp não formaliza; e-mail pessoal só com liberação do gestor comercial (V5-07).
10. O.S. antes da compra no fabricado — nunca automatizada.
11. Passagem física Entradas → Triagem → Gravação → Manuseio → Saídas — sem robô.
12. Pagamento de frete fora da alçada; boleto de fornecedor sem aprovação.
13. Rastreio só da Rodonaves.
14. Marketing e Importação — sem SPA ativa e sem sistema.

## 8.4 Desligar as pontes que ainda escrevem no Bitrix

**12 sistemas ainda têm alguma ligação com o Bitrix24:** 10 com funções próprias (Champions, Gifts, Singu, Lux, Zapp, Finance, Fast, Loggi, Lalamove, DP), o Fuxico (função que cria contato e negócio no Bitrix) e o Design (via n8n). O Hello só lê contatos. Quais delas ainda gravam dados no dia a dia: NÃO VERIFICADO; pela leitura do código, Champions, Gifts e Fuxico gravam (listagem de `supabase/functions` em 06/12/2026; V3 C-03):

| Sistema | Funções | Trocar por |
|---|---|---|
| Promo Champions V2.1 | `bitrix24-oauth`, `bitrix24-sync` (sincronia de hora em hora) | nada — Champions é o dono do pedido |
| Promo Gifts V4 | `bitrix-sync`, `sync-quote-bitrix` | envio do orçamento ao Champions (P10) |
| SINGU V2 | `bitrix-outbound`, `bitrix24-webhook`, `evolution-bitrix-connector` | carga histórica única; depois desligar |
| Promo Lux V2 | `oracle-push-bitrix` | envio ao Singu (P01) |
| Zapp Web V2 | `bitrix-api` | integração com Singu/Champions |
| Promo Finance V2 | `bitrix24-sync`, `bitrix24-webhook`, `enviar-bitrix24-tributario`, `log-sped-bitrix24`, `sincronizar-anomalia-bitrix24`, `sync-profile-to-bitrix` | eventos do Champions (crédito, pedido) |
| Fast Gravações V2 | `bitrix24-sync` (sem chaves configuradas: cada mudança de status tenta avisar o Bitrix e não consegue, sem registrar erro — `sistemas/Fast_Gravacoes_V2.md:387`) | eventos para Estoki/Champions |
| Loggi Flow V2 | `bitrix24-integration` | eventos do Supply/Estoki |
| Lalamove V2 | `bitrix24-oauth-callback`, `bitrix24-process-queue`, `bitrix24-sync` | chamadas do Loggi |
| Departamento Pessoal V3 | `sincronizar-bitrix` (é de onde vêm os colaboradores) | cadastro direto no DP |
| Hello V3 | contatos vêm do Bitrix (`useBitrixSync.ts`; só leitura) | telefones do Singu |
| Fuxico V2 | `bitrix24-sync` (lista e cria contato, cria negócio, registra atividade — `sistemas/Fuxico_V2.md:143`) | aposentar; o e-mail que vira lead entra pelo Zapp (decisão plano-D8 de 26/11) |
| Promo Design V2 | `_shared/bitrix.ts` (o código não o chama diretamente); quem escreve no Bitrix são os fluxos n8n `Artes - Fechamento Concluído → Bitrix24` e `Artes - Notificar Bitrix24 Novo Pedido` (`sistemas/Promo_Design_V2.md:225`) | eventos do Design ao Champions, Supply e Fast |

Também: o plano de desligamento registrava um script criando negócios a cada 2 s (origem a descobrir entre Zapp, Champions e Gifts); **na conferência ao vivo de 06/12 isso não aparece** — só 75 negócios alterados em lote em 06/11 e nenhum criado (8.5; V3 S-05).

**Ordem segura de desligamento (plano de desligamento do Bitrix, doc 13, item BX-14; decisão plano-D9 de 26/11 e DD-02: modo "arquivo só-leitura"):** 1) cadastros migrados e conferidos no Singu; 2) leads entrando no Singu/Hello/Zapp; 3) cada ponte desligada quando o passo equivalente da Parte 3 estiver funcionando no sistema próprio; 4) portal fica só para consulta.

**Segurança, pode começar já:** os itens BX-07 a BX-10 do plano (revogar os webhooks de entrada sem vencimento, ficando só um de leitura; excluir os 5 "ZZ Sonda"; excluir o processo que chama o endereço falso "seu n8n"; encerrar o processo travado do Lalamove) não dependem de nenhuma outra onda (README dos planos §8; `claude-planos-13-Bitrix24.md` linhas 22–25). Cada um é alteração no Bitrix e precisa do OK do dono.

## 8.5 Conferência ao vivo no portal (06/12/2026, só leitura)

Feita pelo servidor `bitrix24-full-mcp-server` indicado pelo dono, com consultas de leitura (`department.get`, `user.get`, `crm.type.list`, `crm.item.list`, `crm.deal.list`, `crm.lead.list`; na validação V6 também `crm.category.list` e `crm.status.list` de cerca de 40 SPAs, `bizproc.workflow.template.list`, `bizproc.robot.list`, `crm.automation.trigger.list` e `bizproc.workflow.instance.list`, por um script com trava contra métodos de escrita). Nada foi alterado. Saídas em `~/projetos/_tmp/claude/manual/validacao/bx/`.

| Pergunta | Resultado ao vivo | Confirma a auditoria de 27/11? |
|---|---|---|
| Quantos kanbans (SPAs) existem? | **124 SPAs**, nenhuma alterada depois de 27/11 | Sim |
| Estrutura de departamentos | **27 departamentos** (com subdepartamentos: SDR e Inteligência de Dados sob Comercial-Closer; DP sob RH; Contas a Pagar sob Faturamento; Serigrafia, Laser, Tampografia e DTF sob Gravação; mais Ex-Colaboradores, Terceirizados e um "[API TEST] Help Desk"). No Bitrix o departamento está escrito "Estoque e **Tiragem**" (erro de digitação no cadastro; o certo é Triagem — V3 I-08) | Sim (27, como em mar/2026) |
| Chefes cadastrados | Heloisa Santos (Arte-Criação), Matheus Santos (Arte-Final/O.S.), Danila Silva (Financeiro: Faturamento/CR, Contas a Pagar e Auditoria/Produtividade/Patrimônio), Deive Silva (Gravação), Ana Maria (Manuseio e Embalagem), Gabriel Souza (Expedição-Entrada), Wesley (Expedição-Saída), Andressa Galvão (Logística). **Sem chefe:** Comercial (Closer, SDR, Inteligência), Compras, Estoque e Triagem, RH, DP, Tecnologia, Manutenção/Limpeza | Sim, e completa a lista |
| Movimento nos kanbans de processo desde 01/11 | **Zero** itens alterados em Artes (1114/1118), Item do Negócio (2054), Crédito (2006), Compras 2.0 (2212/2216/2226), Contas a Pagar (1136), Logística (1218/1222/1230), Lalamove (1690), Expedição (1502/1506), Recebimento (2178), Manuseio (1518), NF (1474), Boleto (1238) | Sim — os kanbans de processo são **especificação congelada**; pelo critério do dono (06/12: nenhum sistema está em produção) isso não é falha |
| O que ainda se mexe | **Leads**: 474 alterados desde 01/11 e 223 criados desde 23/11 (~17 por dia útil). **Negócios**: 75 alterados, todos em 06/11 entre 02:42 e 02:45 (alteração em lote por script, sobre negócios criados em mar–abr/2026). **Orçamentos**: 7 | Sim — só leads entram de verdade |
| Processos de negócio (BizProc) | **170 modelos** (números de 19 a 5558); 156 com "(Claude)" no nome; 5 "ZZ Sonda" de teste; os números 2406, 3106, 3162, 4340 e 2942 **não existem**; 4852 dá o prazo de retorno de 4/24/48 h | Corrige a 1.0 (os 5 BizProc "nunca abertos" não existem) |
| Robôs de etapa e gatilhos | `crm.automation.trigger.list` = 0 gatilhos; `bizproc.robot.list` = lista vazia (só mostra robôs de aplicativo). Os robôs de etapa do Orçamento **só podem ser conferidos na tela do portal** | Gatilhos: sim. Robôs do Orçamento: SEM PROVA |
| Funil Planejamento da Gravação | Em gravação → Aprovação da peça piloto → Material finalizado → Material coletado (ver 8.1) | Corrige a ordem que a 1.0 dava em P31 e na 4.10 |

Conclusão: **os kanbans desenhados no Bitrix são a especificação do processo e estão congelados**; o único fluxo vivo de dados é a entrada de leads (telefonia/e-mail), que precisa ir para Singu/Hello/Zapp antes do desligamento.

**Alerta de segurança:** o servidor `bitrix24-full-mcp-server` respondeu a `initialize` e `tools/list` **sem pedir credencial**, e ele expõe "acesso total ao REST do Bitrix24" — inclusive ferramentas de criar, alterar e apagar registros, enviar mensagens e mexer no ponto dos colaboradores. Qualquer pessoa com o endereço pode usar. Ação recomendada: exigir autenticação (padrão `MCP_SECRET` dos Workers da Promo) ou desligar o servidor.


---

# PARTE 8-B — AS AUTOMAÇÕES DO N8N QUE AINDA SUSTENTAM O PROCESSO

Lido em 06/12/2026, só leitura, pelo conector do n8n (`n8n.atomicabr.com.br`): **253 fluxos** cadastrados, **135 ativos**. Nenhum fluxo foi aberto para edição nem executado. Desses, **11 foram lidos nó a nó** (3 na versão 1.0 e 8 na validação V6); os demais foram avaliados só pelo nome, pela data de edição e pelo estado ativo/inativo (lista completa do conector).

**Retrato das execuções:** o n8n só guarda as execuções desde 04/12 às 17h (horário de Brasília; 20h em UTC). E o conector só enxerga os fluxos liberados para ele: **80 dos 135 ativos**. Lalamove, NF, Aprovação de Pedidos e VALE RH ficam de fora, então o retrato **não é completo** (V6 C-03). Nesse intervalo (sexta à noite e fim de semana), entre os fluxos visíveis, rodaram os de **catálogo** (preços SPOT de hora em hora, Só Marcas, XBZ, Asia, imagens) e a renovação do token do Bling. Se os fluxos do processo do pedido rodam em dias úteis fica **NÃO VERIFICADO**: a maioria deles nem aparece para o conector. Pelo critério do dono (nenhum sistema em produção), não ter execução não é falha.

Falhas vistas no intervalo: `XBZ - GESTÃO DE PRODUTOS` (erro em 05/12 e 06/12, coerente com o erro na sincronia da XBZ desde 04/12 registrado no dossiê Supply/Gifts), `Extrair - Transportadoras` (erro diário), `🛡️ SENTINELA` (erro em 04/12), `SPOT - ATUALIZAÇÃO PREÇOS` (2 erros na manhã de 06/12, depois voltou).

## Fluxos ativos por passo da jornada (Parte 3) e quem deve herdar

| Passo | Fluxos ativos no n8n | Fala com | Deve passar a ser feito por |
|---|---|---|---|
| Catálogo (base de P07) | XBZ/SPOT/Só Marcas/Asia — gestão de produtos, preços, estoque, personalização, imagens → Cloudflare | banco do catálogo (Atomica) | **Promo Gifts V4** (dono do produto); o n8n pode continuar como "motor de carga", gravando só no Gifts |
| P01 Captação/ICP | `Automatização CNPJá` (Empresas, Fornecedores, Transportadora), `Busca dados cadastrais`, `Captação de lead - Linkedin`, `Processa dados - Linkedin`, `Prospecção B2B - Sub-Workflow Perfis`, `Fluxo - CNPJ - Escavador` | Bitrix / Singu | **Promo Lux → SINGU** |
| P02 Carteira | `Rodizio de Cliente` | Bitrix | **SINGU** (motor de rodízio) |
| P07–P10 Orçamento | `GIFTS-STORE → Bitrix24 \| Orçamento + Gravação` (cria o cartão na SPA 2272 e **apaga os cartões anteriores**; frete CIF/FOB; enquanto a carteira está desligada, em "modo TESTE", tudo cai no usuário 1 — V6 C-06), `Orçamento Comercial`, `Criar SPA Orçamento Comercial`, `Criar SPA COT COMERCIAL GRAVAÇÃO`, `Proposta Comercial PDF` | Bitrix | **Gifts** (PDF) → **Champions** |
| P13–P15 Aprovação e dados | `Aprovação de Pedidos - Sync Automático` (editado 01/12), `Sync Aprovação → Atualizar Planilhas`, `Adicionar Dados da Empresa no Negocio`, `Buscar Empresa Endereço Entrega Diferente` | Bitrix + planilhas | **Champions** lendo **Singu** |
| P18 Itens | `Classificar Grupo Produto - SPA ITEM NEGOCIO`, `Sincronizar Data Limite de Despacho entre SPA` | Bitrix | **Champions** |
| P20 O.S. | `Artes - Notificar Bitrix24 Novo Pedido`, `Artes - Fechamento Concluído → Bitrix24` | Bitrix | **Design** (+ avisos pelo **Zapp**) |
| P21–P22 Compra | `Buscar Fornecedores Compras/COT Gravação`, `Criar SPA COT COMPRAS GRAVAÇÃO`, `Enviar Mensagem COT Fornecedor Compras/Gravação`, `Enviar Mensagem Ordem de Compras Fornecedor`, `Solicitar Pedido XBZ via Bitrix24`, `Solicitar Pedido SPOT`, `Cancelar Pedido XBZ via Bitrix24` (só cancela na XBZ — V6 C-08), `Atualizar Status Pedidos SPOT`, `Adiciona Fornecedores por Produto`, `Criar SPAs por Fornecedor`, `Integração Bitrix24 com API de 2 Fornecedores` | Bitrix, APIs XBZ/SPOT, WhatsApp | **Supply** (mensagens pelo **Zapp**) |
| P24/P32 Peça piloto | `Aprovação Peça Piloto Grupo Bitrix` (manda a foto da peça piloto a um grupo do Bitrix) | Bitrix | **Supply** (peça do fornecedor) e **Fast** (peça gravada); hoje a aprovação existe, mas por este fluxo n8n, não no Fast (V6 C-05) |
| P23 Pagamento | `[1] Financeiro - recebe ordem`, `[3] Financeiro - Gerador de comprovante`, `PIX - Validacao`, `Baixa Pagamento - Comprovante`, `Enviar Comprovante de Pagamento Fornecedor/Ordem Compras`, `Sync Contas a Pagar -> pagamentos_diarios` | Bitrix + Painel Financeiro | **Finance** |
| P26–P27 Frete de entrada | `Buscar Transportadoras \| COTAÇÃO TRANSPORTE` e `\| Planejamento LOG`, `Transportadora Pre Selecionada`, `Ranking de Transportadoras`, `Enviar Mensagem Cotação/Planejamento LOG`, `Envia Filial para Planejamento LOG`, `Criar SPAs por Transportadoras` | Bitrix, WhatsApp | **Loggi** |
| P35 Frete final | `Cotação Automatica LOG` (51 nós): **já cota em 6 transportadoras** — Rodonaves, Jamef (ainda em ambiente de homologação), Braspress, FedEx, Total Express e Melhor Envio — e grava no Bitrix; não usa WhatsApp (V6 C-04, C-07) | Bitrix, APIs das transportadoras | **Loggi**. O que falta é o Loggi herdar essa cotação; o dono decidiu integrar direto Jamef, Braspress, FedEx e Total Express, com Melhor Envio só como reserva (decisão plano-D14 de 26/11) |
| Lalamove | `Cria Cotação LOG - Lalamove` (02/12), `Cria Order dentro do Lalamove LOG - Lalamove` (03/12), `Cotação Lalamove ==> Painel de Compras` (04/12), `enc-motorista-lalamove`, `Agrupar Pedidos Lalamove - Bitrix24`, `Lalamove LOG - Atualização Status Entregas`, `Cancelar Corrida Lalamove`, `Trocar Motorista`, `Taxa de Urgencia` | Bitrix, Painel de Compras, API Lalamove | **Lalamove V2** chamado pelo **Loggi** |
| P34 Expedição | `Agrupar Pedidos Expedição Saida`, `Distribuição Produtos por Filial`, `Editar Quantidade Filial - Devolução para Matriz` | Bitrix | **Estoki** |
| P36 NF | `Nota Fiscal \| Painel Financeiro` (05/12), `NFe Bling`, `Nfe Bling - Endereço Diferente`, `NFe Financeiro - Reemissão`, `📄 Emissão NF Simples Remessa → Bitrix24` (04/12), `Refresh Token Bling`, `Bling OAuth — Reautorizar Conta`, `Descobrir NCM via Gemini` | Bling, Painel Financeiro, Bitrix | **Finance** (a NF real hoje sai daqui) |
| P38–P39 Rastreio/entrega | `Acompanhar-Entrega-Rodonaves`, `Atualiza Tracking Painel`, `Tracking Painel - 30 Minutos`, `⚠️ Risco de Atraso → Bitrix24` (30/11), `🚨 Alertas - Entregas Paradas → Bitrix24` (22/11), `✅ Entrega Confirmada → Bitrix24` (04/12), `Enviar Dados de Entrega - Pos Vendas` | Rodonaves, Painel, Bitrix | **Loggi** (+ avisos pelo **Zapp**, status no **Champions**) |
| P40 Recebimento | `calcular_parcelas_receberbd`, `Conciliação Bancária`, `webhook - asaas`, `Inserir Vendas no Banco + Update`, `CALC - Vendas Mensais / Ano Consolidado` | planilhas ReceberBD, Asaas | **Finance** |
| Comunicação/atendimento | `Fluxo buscador` [1.1]/[2]/[3], `Worker - classifica conversa`, `worker - formata mensagem`, `Semiworker - Cadastra empresas da nfe`, `Bot Financeiro - Lia`, `ChatBot Joaquim com IA e Bitrix24` | WhatsApp, Bitrix | **Zapp** (conversa) + **Fator X** (agentes de IA; decisões plano-D13 e plano-D27) + **Singu** (cadastro) |
| Pessoas | `📢 VALE RH - Disparo Dia 14`, `⏰ VALE RH - Lembretes 13h/17h`, `Fluxo RH - Escavador` | WhatsApp | **DP V3** (comunicados pelo **Zapp**). Vale: o colaborador pede pelo Zapp (bot do Fator X) e o **Finance** processa (decisão plano-D26 de 26/11) |
| Gestão | `Resumo Diario Executivo` (7 KPIs do Metabase às 08h, por WhatsApp) | Metabase, Evolution | candidato ao **painel de diretoria** (DD-08, Parte 10) |
| Infra/monitoria | `Infra Health Guard`, `zapp-health-guard`, `QR Alert — wpp2`, `Bootstrap Alert`, `Backup - Workflows`, `Graph Sync — Heartbeat`, `cerebro-*`, `PG14-PGSS` | VPS | ficam no n8n (não são processo de negócio) |

## Regra para a migração

1. O n8n pode continuar como **motor** (carga de catálogo, chamadas a APIs de fornecedor e transportadora), mas **sempre gravando no sistema dono** (Parte 2), nunca no Bitrix nem em planilha.
2. Todo fluxo que manda WhatsApp ao cliente, ao fornecedor ou ao colaborador passa a chamar a API de envio do **Zapp**.
3. Os fluxos marcados "→ Bitrix24" são desligados na mesma onda em que o passo correspondente entra no sistema próprio (Parte 9.4).
4. Há fluxos alterados entre 30/11 e 05/12 (Lalamove, NF, entrega confirmada, aprovação de pedidos): **alguém ainda investe no caminho via Bitrix**. Isso precisa ser alinhado com o plano de desligamento (Parte 10, decisão DD-24: congelar mudanças de processo no Bitrix).
5. Regra do dono para trocar um fluxo que roda de verdade (NF, rastreio, catálogo): o sistema novo roda **ao lado** do n8n, primeiro só registrando ("modo sombra"); um relatório compara os dois por **5 dias úteis**; só então o fluxo do n8n é desligado (README dos planos §3, regra 16).

## O que os fluxos lidos nó a nó fazem de verdade (11 fluxos, 06/12/2026)

Três foram lidos na versão 1.0 (tabela abaixo) e oito na validação V6 (tabela seguinte). Os outros 242 fluxos só foram vistos pela lista (nome, data, ativo/inativo).

| Fluxo | Tamanho | O que faz | Consequência para o desenho-alvo |
|---|---|---|---|
| `[1] Financeiro - recebe ordem` | 102 nós | Recebe a ordem de pagamento vinda do card do Bitrix, chama o serviço de pagamento da Atomica (`requisicao.atomicabrasil.com.br`: emissão e pagamento), trata os retornos do banco (código de barras inválido, saldo insuficiente, boleto não registrado, boleto já pago), sobe o comprovante no Drive do Bitrix, anexa ao card e muda o status ("pagamento realizado/não realizado"). | É o **motor real de pagamento a fornecedor** (P23). A lógica (validações e tratamento de retorno bancário) deve ser preservada e passar a ser chamada pelo **Finance**, devolvendo o comprovante ao **Supply** — não ao Bitrix. |
| `NFe Bling` | 51 nós | Lê os produtos do card no Bitrix (com variações e NCM), busca/cria o cliente no Bling pelo CNPJ, escolhe a natureza de operação, cria a NF-e como rascunho, emite, baixa o DANFE, gera etiqueta (Gotenberg), sobe DANFE e etiqueta no Drive do Bitrix e atualiza o card (ou move para "Pendência" se faltar produto). | É o **motor real de emissão de NF** (P36). O cliente e a transportadora vêm do Bitrix: no alvo, vêm do **Singu**; os itens vêm do **pedido do Champions**; o resultado volta ao **Finance** e libera o despacho no **Estoki**. |
| `Rodizio de Cliente` | 9 nós | Recebe por webhook a empresa e o novo responsável e troca o responsável de todos os contatos da empresa no Bitrix; em erro, comenta na linha do tempo da empresa. | O rodízio no Bitrix só **troca o dono dos contatos**; a regra (15 dias, 180 dias sem compra, anel) não está aqui. No alvo, o **Singu** é o dono da carteira e do rodízio (P02/P45). |

**Os 8 fluxos lidos na validação V6** (`get_workflow_details`, 06/12/2026; notas em `~/projetos/_tmp/claude/manual/validacao/n8n/`):

| Fluxo | O que faz | Consequência para o desenho-alvo |
|---|---|---|
| `Proposta Comercial PDF` (13 nós) | Recebe o orçamento por webhook, busca dados e produtos no Bitrix, gera o PDF (Gotenberg), sobe no Drive do Bitrix e anexa ao orçamento. O texto é fixo: "válido por 15 dias" e "Pagamento após a entrega" | O PDF passa a ser do **Gifts** (P10); os textos fixos viram regra de negócio a confirmar com o dono |
| `Orçamento Comercial` | Trabalha sobre o orçamento no Bitrix (6 nós de Bitrix), extrai fornecedores e usa os grupos 1354/1356/1358, que no Bitrix são funis de planejamento de gravação (Decalque/Forno, Silk/Decalque, Telas). Detalhe de cada passo: NÃO VERIFICADO | **Gifts** → **Champions** (P07–P10) |
| `GIFTS-STORE → Bitrix24 \| Orçamento + Gravação` | Cria o cartão na SPA 2272 e apaga os anteriores; frete CIF/FOB; em "modo TESTE" tudo vai para o usuário 1 | Desligar quando o Gifts enviar ao Champions (P10) |
| `Cotação Automatica LOG` (51 nós) | Cota frete em 6 transportadoras (Rodonaves, Jamef em homologação, Braspress, FedEx, Total Express, Melhor Envio) e grava no Bitrix | Motor real da cotação de frete final (P35); o **Loggi** herda (decisão plano-D14) |
| `Agrupar Pedidos Expedição Saida` | Agrupa os pedidos para a expedição de saída; a soma **não tem trava contra repetição** | O **Estoki** precisa da trava ao herdar (P34) |
| `Aprovação Peça Piloto Grupo Bitrix` | Manda a foto da peça piloto a um grupo do Bitrix para aprovação | Passos P24/P32: **Supply** e **Fast** |
| `Classificar Grupo Produto - SPA ITEM NEGOCIO` | Lê a informação do produto e atualiza o item do negócio (SPA 2054) em 3 nós; pelo nome, classifica o grupo do produto. Regra exata: NÃO VERIFICADO | **Champions** (P18) |
| `Cancelar Pedido XBZ via Bitrix24` | Cancela o pedido na XBZ e atualiza o cartão do Bitrix | **Supply** (P21–P22); a SPOT não é cancelada por ele |

## Alertas de segurança encontrados na leitura

Nenhum valor foi copiado para este manual: abaixo só aparecem nomes de fluxos e de nós.

1. **Código do webhook do Bitrix em texto aberto.** Está escrito dentro do fluxo, sem usar credencial do n8n, em **todos os 8 fluxos lidos na validação** (são **4 códigos diferentes**), além do `Rodizio de Cliente` já apontado na versão 1.0. Nos fluxos `[1] Financeiro - recebe ordem` e `NFe Bling` isso não foi registrado (NÃO VERIFICADO). A auditoria do dono de 26/11 já contava **19 códigos de webhook do Bitrix em 159 fluxos** (plano do n8n, item N8-02). Onde estão, nos 8 fluxos lidos (V6 C-01):
   - `Proposta Comercial PDF`: Anexar PDF, Upload Drive, Buscar Dados, Buscar Produtos.
   - `Orçamento Comercial`: 6 nós de Bitrix e Extrair Fornecedores.
   - `GIFTS-STORE → Bitrix24`: nós 03, 05a, 05b, 07, 10c, 11a, 11d, 14.
   - `Agrupar Pedidos Expedição Saida`: nós 1, 2, 4, 6b, 7a.
   - `Aprovação Peça Piloto Grupo Bitrix`: Buscar SPA Origem, Adicionar Bot, Enviar Mensagem, Enviar Imagem.
   - `Classificar Grupo Produto`: Info Produto e 3 nós de atualização.
   - `Cancelar Pedido XBZ via Bitrix24`: Atualizar Card, Postar Feed.
   - `Cotação Automatica LOG`: Criar Card Melhor Envio e 9 nós de Bitrix.
2. **Senhas e tokens de transportadoras e da XBZ no próprio fluxo.** `Cotação Automatica LOG` guarda os acessos das transportadoras nos nós `rodonaves_variables`, `jamef_variables`, `braspress_variables`, `totalexpress_variables` e `melhorenvio_variables`; `Cancelar Pedido XBZ via Bitrix24` guarda o token da XBZ no nó `Cancelar Pedido XBZ` (V6 C-01).
3. **Webhooks públicos sem autenticação.** Os 8 fluxos começam por um endereço público em `webhook.atomicabr.com.br` **sem nenhuma checagem de quem chama**: qualquer um que saiba o endereço consegue disparar (V6 C-02). A auditoria do dono de 26/11 já registrava **89 de 89 webhooks ligados sem autenticação**, 27 deles financeiros ou de pedido (plano do n8n, item N8-01).

**Ação:** trocar todos esses códigos e senhas; passar todos para credenciais do n8n; exigir um segredo no cabeçalho de cada webhook antes de qualquer sistema herdar o fluxo. Os itens de segurança do plano (N8-01 a N8-05) não dependem de nenhuma outra onda e podem começar já (README dos planos §8), mas cada um é alteração no n8n e precisa do OK do dono.


---

# PARTE 9 — ESTADO REAL HOJE, O QUE FALTA CONECTAR E O PLANO EM ONDAS

> Critério do dono (06/12/2026): **nenhum sistema está em produção; todos estão em implantação.** Tabela vazia ou "nenhum uso
> ainda" não é falha. Esta Parte mede **o que está construído**, com as 5 marcas da Parte 6: **[CONSTRUÍDO]** (existe e já foi
> exercitado, mesmo em teste) · **[CONSTRUÍDO, SEM TESTE]** · **[PARCIAL]** (o texto diz o que falta) · **[A CONSTRUIR]** (só no
> plano) · **[DEFEITO]** (o código faz a coisa errada; o texto diz o quê e onde).

## 9.1 O retrato em uma frase

**Os sistemas existem e têm muitas telas, mas quase nenhum entrega ao seguinte.** O pedido de hoje anda pelo Bitrix24 (como
especificação), por WhatsApp no celular, por planilhas e pelo Painel Financeiro da VPS.

Nenhuma integração foi exercitada de ponta a ponta, na ida e na volta. A mais adiantada é o crédito Champions ⇄ Finance
[PARCIAL]: a ida está construída e foi exercitada em teste (160 análises de teste, de 01 a 06/12); a volta da decisão ao
Champions está construída e nunca foi testada. Outras três estão construídas pela metade [PARCIAL]: o item do pedido vai do
Champions ao Supply, mas sem valor nem prazo e sem volta; a O.S. pronta do Design cria ordem no Fast, mas sem o arquivo; o Gifts
lê clientes do Singu, e o vínculo do Zapp com o Singu está construído, mas parado à espera de 2 segredos (DD-23). O envio
Design → Supply foi construído e desligado de propósito em 03/12.

Em números (contagens de 06/12):
- **Jornada (Parte 3), 46 passos** (P01 a P45, mais o P32b): 37 [PARCIAL], 7 [A CONSTRUIR], 2 [DEFEITO], nenhum [CONSTRUÍDO]
  de ponta a ponta (status do passo = o pior entre as partes dele).
- **Mapa-alvo (Parte 1): 38 setas** entre sistemas.
- **Malha de eventos (Parte 7 §3), 39 eventos:** 1 [CONSTRUÍDO], 1 [CONSTRUÍDO, SEM TESTE], 14 [PARCIAL], 1 [DEFEITO],
  22 [A CONSTRUIR].
- **Em andamento:** venda aprovada do Champions → contas a receber do Finance, nas PRs abertas Champions #1079 e Finance #770
  (conferidas em 06/12 com `gh pr view`: abertas e sem conflito; dependem de migration no Finance).

(Fontes: V3-C-01, I-01, I-06, M-03; V1-D-01, D-04; V2-OP-01; Parte 3 tabela-resumo; Parte 7 §3.)

## 9.2 Placar da jornada (HOJE)

| Fase | Passos | [CONSTRUÍDO] | [CONSTRUÍDO, SEM TESTE] | [PARCIAL] | [A CONSTRUIR] | [DEFEITO] |
|---|---|---|---|---|---|---|
| 0 Captação | P01–P05 | — | — | P01, P02, P03, P04, P05 | — | — |
| 1 Orçamento | P06–P13 | — | — | P06, P07, P08, P11, P12, P13 | P09 | **P10** (o Gifts manda o orçamento ao banco antigo do Champions, só o cabeçalho: `quote-sync-promo-champions/index.ts:16`) |
| 2 Pedido | P14–P19 | — | — | P14, P16, P18 | P15, P17, P19 (em andamento nas PRs #1079/#770) | — |
| 3 O.S. e compra | P20–P25 | — | — | P20, P21, P22, P23, P24 | P25 | — |
| 4 Logística de entrada | P26–P27 | — | — | P26, P27 | — | — |
| 5 Operação SP | P28–P34 | — | — | P28, P29, P30, P31, P32, P33, P34 | P32b | — |
| 6 Faturar e expedir | P35–P39 | — | — | P35–P39 (NF real fora do Finance V2; a tela de NF do Finance está desligada de propósito) | — | — |
| 7 Depois da entrega | P40–P45 | — | — | P40, P42, P43, P45 | P41 | **P44** (a comissão nasce na venda `won`/`completed`, não na formalização: `20261013130000_comissao_regras_e_split_sdr.sql:32-36`) |
| **Total (46)** | | **0** | **0** | **37** | **7** | **2** |

Leitura para o dono: quase tudo está pela metade, e não por falta de tela. Falta a passagem de um sistema para o seguinte.
Os detalhes de cada passo estão na Parte 3.

**Placar das 12 conexões da 9.3:** 0 [CONSTRUÍDO] · 0 [CONSTRUÍDO, SEM TESTE] · 6 [PARCIAL] (C2, C3, C5, C9, C11, C12) ·
4 [A CONSTRUIR] (C4, C6, C7, C8) · 1 [DEFEITO] (C1) · 1 [A CONSTRUIR] com modelo pronto para copiar (C10).

## 9.3 As 12 conexões que faltam, em ordem de impacto

| # | Conexão | Estado hoje | Por que trava a empresa | Evidência |
|---|---|---|---|---|
| C1 | **Gifts → Champions: orçamento completo** (cabeçalho + itens + gravação + grupo de produção + mockups), apontando para o banco certo | [DEFEITO]: aponta para o banco antigo do Champions e manda só o cabeçalho | Sem isso o vendedor não vê o orçamento no Champions e nada da jornada começa | `Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:16` aponta para o banco antigo `rapjswienfhkobhlamxb` (o atual é `usyxfpqlsspldubptrdl`) |
| C2 | **Champions lê cliente do Singu** (`singu_empresa_id`) em vez de casar por e-mail e telefone | [PARCIAL]: o Champions casa por e-mail e, se não achar, por telefone; se não achar, cria cliente novo; o id do Singu chega e é descartado | Cadastro duplicado e dados de faturamento errados | `Promo_Champions_V2.1/supabase/migrations/20261001190000_dedupe_unique_constraints.sql:140-165`; `receive-quote-webhook/index.ts:28,218-220` (V4-06) |
| C3 | **Champions → Zapp: envio** (proposta, formalização, avisos) pela API do Zapp | [PARCIAL]: o Zapp só aceita pedido de uma pessoa logada; o gateway para outros sistemas está [A CONSTRUIR] (plano de 102 etapas) | Regra "toda comunicação pelo Zapp". Pelo menos 9 sistemas têm código para mandar WhatsApp sem o Zapp: Singu, Champions, Fator X, DP, Sentinela, Visão, Loggi e Match, mais o Lalamove como reserva; o site Promo Brindes V1 tem envio pela API oficial da Meta pronto e desligado; 4 automações n8n de alerta mandam direto pela Evolution | `public-api` do Zapp responde 410; Champions `send-multichannel-message:128,151` (V4-09; V1-D-11, C-03) |
| C4 | **Champions → Design: item do pedido vira O.S.** (com pedido, item, especificação) | [A CONSTRUIR] | A O.S. é digitada à mão, sem número de pedido | `Promo_Design_V2` `integration_os_payload` sem pedido/item (V2-OP-19) |
| C5 | **Design → Fast e Design → Supply com o arquivo, a especificação e as quantidades** | [PARCIAL]: Design → Fast exercitado (24/11), mas sem arte (que já fica na O.S., `art_asset_id`), cores e pedido; prioridade sempre "high". Design → Supply desligado de propósito em 03/12 (PND-10), religar depende da DD-11 | O Fast recebe ordem sem arquivo. **Regra do dono, 06/12/2026:** a O.S. de peça lisa traz a qtd vendida e a qtd liberada pela triagem (Estoki); a de peça fabricada já sai com +2% para o fabricante. Hoje a O.S. tem `qtd_compra` e `qtd_liberada` em texto livre, digitados à mão, e o envio ao Fast leva só `quantity` [PARCIAL] | `Promo_Design_V2/supabase/migrations/20261203160000_os_integracao_so_fast_gravacoes.sql:14-50`; `adapters/fast_gravacoes.ts:44`; `20260317181517_9712c083-…sql:25,31-32` (V2-OP-02, V2-OP-12) |
| C6 | **Supply → Finance: pedido de pagamento** e volta do comprovante | [A CONSTRUIR]. Hoje o Supply registra o pagamento sozinho (gatilho `trg_auto_create_pagamento_on_delivery` quando o pedido vira entregue), contra o plano-D1 (o Finance paga, o Supply só pede; decidido pelo dono em 25/11) | Regra "Compras só paga com autorização do Financeiro"; Supply e Finance têm pagamentos próprios duplicados | Supply `pedidos` → `trg_auto_create_pagamento_on_delivery`; Finance `pedidos_compra` (V2-OP-19; V2 §Supply; V5-01) |
| C7 | **Supply → Loggi: coleta autorizada** e **Loggi → Estoki: recebimento esperado** | [A CONSTRUIR] | A coleta não avisa ninguém; o Estoki recebe "no escuro" | Loggi e Estoki sem nenhuma referência um ao outro (`grep`, V2-OP-19) |
| C8 | **Estoki → Fast: triagem aprovada libera a gravação** (e a qtd liberada na O.S.); Fast → Estoki: gravado/embalado | [A CONSTRUIR] | O Fast não sabe se o material chegou; aprovar a triagem não move nada. Regra do dono RN-21: o saldo do fornecedor só é pago depois da triagem | Estoki `eventos_triagem` só com gatilhos de XP e `updated_at` (migrations 20251220111527, 20260516141406) (V2-OP-19; V5-04) |
| C9 | **Estoki → Finance + Loggi: pedido completo** → NF (Finance) → despacho (Loggi) | [PARCIAL]: a NF real sai do Painel Financeiro da VPS (n8n + Bling); no Finance V2 a tela de NF está desligada de propósito | O despacho exige NF digitada | `Promo_Finance_V2` `NovaNFeForm.tsx:219,477` (V2-OP-05, V2-OP-19) |
| C10 | **Todos → Champions: status por item** (tabela de 17 status da Parte 3) | [A CONSTRUIR]; nenhuma tela nem função grava além de `confirmed`. **Modelo pronto:** o Champions já tem filas de saída que funcionam (crédito, Supply, webhooks genéricos); o retorno pode usar o mesmo padrão | O vendedor não tem como informar o cliente | `useOrderTracking.ts:80,104`; fila `20261208530000_webhook_outbox_generico.sql:1-30` (V1-D-14) |
| C11 | **Champions → Singu: compra registrada** (ativa cliente, carteira, RFM) | [PARCIAL]: a porta no Singu (`registrar_pedido_erp`) está pronta [CONSTRUÍDO, SEM TESTE]; o Champions não a chama. O rodízio de carteira depende dela | Carteira e rodízio sem base real | `Singu_V2/supabase/migrations/20260924153509_rodizio_bloco1_erp_contract.sql:1-77` (V1-A-01, A-05) |
| C12 | **DP V3 → todos: colaborador, cargo, departamento** | [PARCIAL]: desde 06/12 o Sentinela copia colaboradores do DP (PR #546) com a chave de administrador do DP, sem agendamento; o DP não tem fila de eventos nem API de leitura | Cada sistema tem seu cadastro de pessoas | `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41,232` (V4-03, V4-14) |

## 9.4 Plano de conexão em ondas

Princípio: **uma onda só começa quando a anterior estiver funcionando com pedido real** (e conferida por consulta no banco), e
cada ponte com o Bitrix é desligada quando o passo correspondente estiver no sistema próprio. As ondas de dados (Parte 2.6)
correm em paralelo: a chave do dono entra antes da conexão que precisa dela.

**Espinha de eventos:** o padrão "cada dono publica seus eventos numa fila (outbox) e os outros assinam" já existe no
Champions, Design, Gifts, Supply e Zapp. **Singu e DP ainda não têm fila nem API de leitura** (V4-14). Por isso o primeiro
trabalho no Singu (Onda 1) e no DP (Onda 5) é criar essa saída; até lá, os outros sistemas leem o banco deles direto.

| Onda | Objetivo de negócio | Conexões | Pré-requisitos de dados | Pode desligar no Bitrix |
|---|---|---|---|---|
| **0 — Arrumar a casa dos dados** | Cada cadastro tem um dono antes de ligar os sistemas | — | No Singu, arquivar só a tabela `clients` (vazia). **Não retirar `customers`:** é o papel "cliente" da empresa, com carteira (V4-04). Tirar do DataHub do Fator X a edição direta de Singu e Gifts (V4-01) | — |
| **0.5 — Credenciais** | Nenhum sistema guarda chave de administrador de outro | Trocar as chaves de administrador do Singu no Gifts (`crm-db-bridge`), do Singu/DP/Gifts no Sentinela e a escrita do portal Sicoob no Singu por credencial só de leitura ou pela API do dono; rotacionar os segredos da 9.6 | Casamento por CNPJ completo; com filiais, CNPJ-base + endereço; empresa fundida no Singu segue o id que sobreviveu (V4-18) | — |
| **1 — O vendedor vende no sistema próprio** | O orçamento do Gifts chega ao Champions, sai pelo Zapp, volta aprovado e vira pedido com crédito | C1, C2, C3 (envio da proposta e formalização) + P13 motivo de perda (**já existe**, opcional: falta tornar obrigatório) + aprovação do cliente por link (**reaproveitar** a base `quote_approval_tokens` do Gifts ou a aprovação assinada do portal Sicoob) + P17 formalização + **uma regra só** para decidir o vendedor (hoje: carteira do Singu, regras do Zapp e roteamento de leads do Champions) + saída de eventos do Singu | `singu_empresa_id`, `gifts_produto_id`, `gifts_orcamento_id`; os 2 segredos do Zapp↔Singu (só o dono cadastra; liberam as 474 conversas antigas) | Orçamento, robô 1714, Negócio funil 30, SPA 2006 |
| **2 — O pedido vira O.S. e compra** | Cada item vai ao Design e ao Supply com o pedido; o Supply paga pelo Finance | C4, C5, C6 + **alçada real no Supply** (hoje há uma regra provisória de 06/12: qualquer valor com aprovação da conta "TI 02" em 24 h, 294 pendentes vencendo em 07/12; V2-OP-04) + o Champions passa a mandar **valor, prazo e vendedor** ao Supply (o Supply já aceita valor) + **quantidades pela regra do dono de 06/12/2026** (Supply mostra vendidas × a comprar, +2% padrão e +3% para vidro e porcelana, hoje [A CONSTRUIR]) + decidir PND-10 × DD-11 (religar Design → Supply) | `champions_pedido_id` no Design/Supply/Finance; `gifts_tecnica_id` único; fornecedores no Singu | Artes 1114/1118, Compras 2.0, Contas a Pagar 1136 |
| **3 — O material anda até SP e é produzido** | Coleta → recebimento → triagem → gravação → manuseio, com status no Champions | C7, C8, C10 (parte operacional) + saldo do fornecedor só depois da triagem (RN-21) + ficha técnica Produto × Técnica (FTPT) no Gifts, editada só pelos líderes técnicos do Fast e herdada pela O.S. do Design; aceite/devolução da O.S., receita aprovada e proposta de ajuste da ficha no Fast, todos [A CONSTRUIR] (regra do dono, 06/12/2026; anexo FICHA-TECNICA-DESIGN-FAST §2, §5, §8) | `supply_pedido_compra_id`, `design_os_id`, `loggi_coleta_id`; transportadoras no Singu | Logística, Lalamove 1690, Expedição Entradas, Recebimento 2178, Gravação, Manuseio |
| **4 — Faturar, entregar e receber** | NF e boleto no Finance V2 (fim do Painel da VPS), despacho e rastreio no Loggi, cobrança pelo Zapp | C9, C10 (final), C11 + venda aprovada → contas a receber (PRs #1079/#770) + configurar a conta do Asaas (o código já aponta para a API de produção, atrás da chave geral: [CONSTRUÍDO, SEM TESTE]) + levar as regras do Painel Financeiro da VPS (plano-D23, plano-D30, plano-D31) antes de desligá-lo (V5-08) | `finance_titulo_id` ligado ao `champions_pedido_id` (fim do `bitrix_deal_id`) | NF, Boleto, Saídas, Entregas, Contas a Receber |
| **5 — Pessoas, IA e gestão** | O DP abastece todos; a IA de cada sistema passa pelo Fator X; painel de diretoria | C12 (com saída de eventos do DP); migração da IA para o Fator X (**atalho:** em Champions, Gifts, Sicoob, Supply, Design, DP e Visão a IA já passa por um único módulo; trocar esse módulo migra 105 funções de uma vez; V4-08); Visão/Sentinela/Task lendo o DP | `dp_colaborador_id` em todos os logins; `fatorx_agente_id`. **Antes de renomear tabelas antigas, remover do código quem as lê, ou deixar uma view de compatibilidade** (V4-18) | DP, RH, Produtividade, Metas; aposentadoria final |

## 9.5 O que cada sistema precisa fazer (lista de trabalho por sistema)

| Sistema | Precisa **receber** | Precisa **enviar** | Precisa **deixar de fazer** (duplicação) |
|---|---|---|---|
| Promo Gifts V4 | status do orçamento (Champions); mockup (Design) | orçamento completo ao Champions, no banco certo; layout ao Design; catálogo/técnicas por API | `sync-quote-bitrix`; `suppliers` próprio (passa a ler Singu); duas tabelas de técnica; guardar a chave de administrador do Singu (`crm-db-bridge`) |
| Promo Champions V2.1 | orçamento (Gifts); crédito (Finance); status de todos | pedido/itens a Finance (PRs #1079/#770), Design, Supply (com valor e prazo), Loggi, Singu (`registrar_pedido_erp`); mensagens ao Zapp | `clients`, `products`, `suppliers` próprios; WhatsApp direto; sincronia Bitrix; roteamento de leads paralelo à carteira do Singu |
| SINGU V2 | empresas do Lux; leads dos sites; compras do Champions | empresa/contato/fornecedor/transportadora por API e fila de eventos (hoje não tem nenhuma das duas) | tabela `clients` interna (vazia; `customers` fica, é o papel cliente); WhatsApp próprio; webhook do Bitrix |
| Zapp Web V2 | pedidos de envio de todos os sistemas | conversa encerrada ao Singu/Champions | `contacts` próprio como cadastro (vira vínculo ao Singu); `products` próprio |
| Promo Finance V2 | pedido, pedido de pagamento, pedido completo | crédito (a volta ainda nunca foi testada), pagamento efetuado, NF, título pago | `clientes`, `fornecedores`, `pedidos_compra` próprios; código do simulador de NF (a tela já está desligada); pontes Bitrix |
| Promo Design V2 | item do pedido; layout do Gifts; aprovação de Compras; qtd liberada pela triagem (Estoki) | O.S. fechada (Fast com arte e pedido; Supply quando a DD-11 decidir); mockup (Gifts); O.S. de fabricado com +2% | `clients`, `catalog_products` próprios; quantidades digitadas à mão em texto livre |
| Promo Supply V2 | itens (Champions), O.S. (Design), pagamento (Finance), recebimento (Estoki) | compra emitida, pagamento solicitado, coleta autorizada, status; vendidas × a comprar (+2%/+3%) | `pagamentos` próprio (o gatilho que paga sozinho), `/recebimento`, `/estoque` próprios; `fornecedores` próprio; aprovação provisória pela conta "TI 02" |
| Loggi Flow V2 | coleta autorizada, romaneio pronto, NF | coleta realizada, frete selecionado, despachado, entregue | `clientes`, `fornecedores`, `transportadoras` próprios (dados de API ficam); WhatsApp direto; integração Lalamove própria (`lalamove-api`, `lalamove-tracking`, `lalamove-webhook`) — passa a pedir ao Lalamove V2 (plano-D2) |
| Lalamove V2 | corrida pedida pelo Loggi | status da corrida ao Loggi | envio direto de reserva pela Evolution; ponte Bitrix; chamar no Zapp uma rota que não existe (`_shared/channels/zapp.ts:9-11`, [DEFEITO]) |
| Estoki V2 | recebimento esperado, O.S., NF autorizada | conferido, triado (libera a gravação e o saldo do fornecedor), completo, despachado | `orders` (venda), `purchase_orders`, `clientes`, `suppliers` próprios; 22 funções de frete |
| Fast Gravações V2 | O.S. + material liberado | gravado, perdas, embalado | `techniques` próprias; ponte Bitrix; remessas próprias `/logistics` (tabela `shipments`) |
| DP V3 | — | colaborador/cargo/departamento a todos (precisa de fila de eventos ou API de leitura); comunicados pelo Zapp | sincronia com Bitrix; WhatsApp direto |
| Fator X V2 | pedidos de execução de agentes; conversas do banco atual do Zapp (hoje lê o banco antigo, [DEFEITO]) | respostas | escrita direta no Singu/Gifts (DataHub) |
| Promo Lux V2 | — | empresa ICP ao Singu | `oracle-push-bitrix` |
| Hello V3 | telefones do Singu | ligações ao Champions/Singu | contatos vindos do Bitrix; gravação de lead e ligação no Bitrix |
| Visão, Sentinela, Task Gifts | colaboradores do DP | alertas pelo Zapp; indicadores | cadastros próprios de pessoas; WhatsApp direto; no Sentinela, a cópia com chave de administrador de Singu, DP e Gifts (a do Singu tem [DEFEITO]: `sync-fonte-externa/index.ts:142-146`) |
| Brindes Sicoob V2 (portal) | catálogo do Gifts; empresas do Singu (leitura) | lead/pedido ao Singu + Champions | gravar direto no banco do Singu (admin/dev, `crm-db-bridge/index.ts:267-270,1280`) |
| Sites (Promo Brindes V1, Premium) | catálogo do Gifts | lead/pedido ao Singu + Champions | e-mail para o adm01 como "entrega"; WhatsApp direto (no V1, pronto e desligado) |
| Painel Financeiro da VPS, Zapp Web V3, Singu V1, Evolution API Stack, promo-site-porto | — | — | Ver o papel e o destino de cada um nas fichas curtas da Parte 6, §9 |

## 9.6 Riscos e alertas encontrados durante a auditoria

**Segurança.** Aqui só aparecem caminho e nome. Nenhum valor de segredo foi copiado.

| Alerta | Onde | O que fazer |
|---|---|---|
| Código do webhook do Bitrix escrito em texto aberto nos **8 de 8** fluxos n8n lidos (4 códigos diferentes); vários fluxos também guardam senhas e tokens de transportadoras e da XBZ (por exemplo, "Cotação Automatica LOG" e "Cancelar Pedido XBZ") | n8n da VPS (V6-C-01) | Trocar todos os códigos e senhas; passar para credenciais do n8n |
| Os fluxos n8n recebem chamadas por endereço público, sem checar quem chama | webhooks em `webhook.atomicabr.com.br` (V6-C-02) | Exigir um segredo no cabeçalho antes de herdar os fluxos |
| Servidor MCP do Bitrix "full" aberto sem credencial (acesso total ao REST, inclusive gravar e apagar) | `bitrix24-full-mcp-server.adm01.workers.dev` | Exigir `MCP_SECRET` ou desligar |
| O Gifts guarda a chave de administrador do Singu e pode gravar, alterar e apagar em 9 tabelas dele (com cargo + MFA; nenhuma tela usa a escrita hoje) | `Promo_Gifts_V4/supabase/functions/crm-db-bridge/index.ts:40,109,936` (V4-02, V1-D-07) | Onda 0.5: credencial só de leitura ou API do Singu |
| O portal Sicoob grava, altera e apaga direto no banco do Singu (papéis admin e dev) | `Brindes_Sicoob_V2/supabase/functions/crm-db-bridge/index.ts:267-270,1280` (V1-C-01) | Onda 0.5 |
| O Sentinela copia Singu, DP e Gifts com as chaves de administrador deles (PR #546, 06/12) | `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:34-41` (V4-03) | Onda 0.5 |
| O DataHub do Fator X tem telas para editar, criar e apagar em Singu e Gifts (e em bancos antigos), conferindo só o login, sem papel e sem registro de quem alterou; a rota `/datahub` não é protegida como a `/admin`. Se a gravação passa de fato com a chave pública do destino: NÃO VERIFICADO | `datahub-query/index.ts:254-280,704,781,844,877`; `App.tsx:673` × `:684` (V4-01) | Onda 0: tirar a edição direta; usar a API do dono |
| Segredo (token do GitHub) dentro de conversa arquivada | `~/Acervo-IA` conversa `2025-12-26_sicoob-premium_2834102b.md` | Rotacionar o token |
| Segredos dentro do Acervo-IA | `~/Acervo-IA/projetos-claude/Adm01/LALAMOVE - N8N - BITRIX24/PROJETO.md:71`; `~/Acervo-IA/projetos-claude/Ti01/Solicitar Pedidos Importadoras/PROJETO.md:36` (chaves do fornecedor SPOT); `~/Acervo-IA/projetos-claude/Adm01/ASAAS - N8N - BITRIX24/docs/` (arquivos de credenciais) (V5) | Rotacionar e tirar do Acervo |
| Credencial em arquivo do servidor | `\\192.168.1.200\Gestão\40 - SISTEMAS\…\PROMPT_CONTINUACAO_SENTINELA.md:11` | Rotacionar e mover para o cofre |
| Histórico do repositório público do Sentinela com segredo | dossiê Sentinela | Rotacionar |
| Credenciais expostas do Lalamove | dossiê Lalamove | Rotacionar |
| Incidentes de segredo no Task Gifts e no `migrate-helper` do Match | dossiês Task Gifts / Match | Conferir rotação |
| Requisitos de segurança já pedidos pelo dono para o Bitrix, que os sistemas novos precisam herdar: login com 2 fatores, login restrito por IP, sem download, carteira restrita ao dono | `Bitrix24\Projeto Bitrix 2026\000 - Etapas - Segurança - Bitrix24 - Abner.xlsx` (V6-A-16) | Conferir em cada sistema antes de desligar o Bitrix |

**Operação.**

| Alerta | Onde | O que fazer |
|---|---|---|
| Alçada provisória no Supply: desde 06/12 03:16 UTC, qualquer valor precisa da aprovação da conta "TI 02" em 24 h; 294 aprovações pendentes vencem em 07/12 | Supply, `approval_rules` / `approval_workflows` (V2-OP-04) | Definir a alçada real (valores, aprovadores de Compras e Financeiro, escalonamento) |
| A sincronia de pedidos da XBZ no Supply parou em 04/12 15:57 UTC; a rotina segue registrando "sucesso", mas o vigia `xbz_sync_watchdog` abriu o alerta "Sincronização XBZ parada" em 04/12 18:15 UTC, ainda aberto em 06/12. Antes disso foi exercitada com 217 pedidos (05/10 a 04/12, 198 pagos) | Supply, cron da XBZ e `system_alerts` (V2; reconferido em 06/12, só leitura) | Corrigir a sincronia; conferir se o alerta chega a alguém (NÃO VERIFICADO) |
| A Lalamove chama no Zapp uma rota que não existe [DEFEITO] | `Lalamove_V2/supabase/functions/_shared/channels/zapp.ts:9-11` | Corrigir junto com o gateway de mensagens do Zapp |
| A cópia do Singu no Sentinela pede colunas que não existem e não pagina [DEFEITO]; a PR #547 (06/12) corrigiu só DP e Gifts | `Sentinela_V2/supabase/functions/sync-fonte-externa/index.ts:142-146` no commit `dc0f25a79` (V4-03) | Corrigir antes de agendar |
| Purga de 730 dias no Zapp contradiz "mensagens não expiram" | migration do Zapp (#3702) | Decisão do dono (Parte 10, DD-14) |
| 474 conversas antigas Zapp → Singu aguardam 2 segredos | cofre do Zapp (V1-B-01, B-03) | Só o dono cadastra (DD-23). Os segredos liberam só essas antigas; item novo nasce quando a conversa é encerrada na tela do Zapp |
| CI vermelha na `main` | DP V3 (5 issues), Zapp (6), Loggi (1) em 06/12 | Investigar antes da onda que usar o sistema |

**Governança (só registro; nada foi mexido).** Em 06/12, às 16:59, um `git status` só de leitura mostrou trabalho fora do
lugar em clones que deveriam ser espelho da `main`:
- `~/projetos/Promo_Champions_V2.1` (na `main`): arquivos não versionados `supabase/functions/sales-dispatch/`,
  `supabase/migrations/20261207120000_sales_outbox_para_finance.sql` e uma pasta `_worktrees/` dentro do próprio clone.
- `~/projetos/Promo_Finance_V2` (na `main`): arquivos não versionados `supabase/functions/_shared/venda/`,
  `supabase/functions/receber-venda/` e `supabase/migrations/20261207100000_sales_outbox_recebimento.sql`.
- `~/projetos/Fast_Gravacoes_V2`: HEAD destacado (fora de qualquer branch) no commit da PR #420 (05/12), com a pasta não
  versionada `copilot-recupera-261203-1300-webhook/`.

Esses arquivos parecem ser rascunhos das PRs #1079 e #770. Se isso é verdade: NÃO VERIFICADO. Quem cuida dos clones deve
conferir com o dono antes de qualquer limpeza.


---

# PARTE 10 — DECISÕES QUE SÓ O DONO PODE TOMAR

Cada decisão pendente traz uma **recomendação** (o que a engenharia faria) para o dono apenas aprovar ou trocar. Até decidir, o manual segue a recomendação marcada.

**Como ler os códigos.** **DD-nn** = decisão registrada neste manual. **plano-Dnn** = decisão do planejamento de 25–26/11/2026. **RN-nn** = regra de negócio do dono, do mesmo planejamento. Fonte de plano-Dnn e RN-nn: `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md` (citado abaixo como "README:linha"); plano-D1 a plano-D6 são de 25/11, as demais e todas as RN são de 26/11. Quando duas decisões do dono se contradizem, o manual não escolhe: o caso vai para a **10.3**.

## 10.1 Já decididas (registradas)

| # | Decisão | Fonte e data |
|---|---|---|
| DD-01 | **Promo Champions V2.1 é o centro e dono do pedido**; os outros sistemas recebem e devolvem status | Arquitetura-alvo aprovada em 25/11/2026 (README:74–90); Acervo-IA `ecossistema-sistemas.md` |
| DD-02 | **Bitrix24 sai** ao fim da implantação; modo "arquivo só-leitura"; nada de processo migra (cartões eram teste). **Exceção:** os títulos em aberto (a receber, a pagar, vales, empréstimos) migram no dia da troca; o histórico pago fica só para leitura | plano-D9 (26/11, README:236); plano de desligamento do Bitrix (`claude-planos-13-Bitrix24.md`); plano-D31 (26/11, README:263) |
| DD-03 | **Fontes da verdade**: produtos e personalização = Gifts; colaboradores e cargos = DP V3; clientes, fornecedores e transportadoras = Singu; agentes de IA = Fator X; toda comunicação interna e automática = Zapp; Lux cadastra no Singu; Zapp e Hello leem telefones do Singu; Visão, Sentinela e Task Gifts interagem com o DP; Fuxico liga o Gmail ao Champions/Supply. **A DD-03 é posterior e substitui** o plano-D34 (Loggi como dono das transportadoras) e o plano-D8/FU-01 na parte do e-mail (e-mail no Zapp e Fuxico aposentado). O Loggi guarda só os dados de API da transportadora (cotação, rastreio), ligados ao cadastro do Singu. Conflitos registrados na 10.3 (DD-35, DD-36) | 06/12/2026 (substitui plano-D34, README:266, e plano-D8, README:235, ambos de 26/11) |
| DD-04 | Promo Brindes V1, Brindes Sicoob V2 e Promo Brindes Premium V1 são **sites dos clientes** | 06/12/2026 |
| DD-05 | Sales Machine é **portado para o Champions** | plano-D21 (26/11, README:248) |
| DD-06 | Entrega em várias filiais (Negócio Distribuído) **descartada** até haver filial operando | plano-D6 (25/11, README:233) |
| DD-07 | Nenhuma informação sai do sistema (sem exportar/baixar/copiar/imprimir dados novos) | regra do dono (07/10/2026) |
| DD-10 | **Supply só pede; Finance só paga.** A conferência do Supply (pedido × nota × recebimento) vira checagem antes do pedido de pagamento; o Supply perde a tela de pagamento e o Finance perde a de pedido de compra. Compras e Financeiro trabalham em visões separadas, contra fraude (Parte 5, 5.13) | plano-D1 (25/11, README:228) |
| DD-12 | **O Loggi decide o modal e cota; o Lalamove só executa a corrida**; os dois trocam o evento "corrida solicitada". O critério que o manual usa — corrida urbana na Grande SP (fornecedor ↔ gravadora ↔ Promo e entrega urbana) → Lalamove; o resto → transportadora — é recomendação da engenharia, não texto do dono. O limite de valor sem aprovação continua pendente (DD-13) | plano-D2 (25/11, README:229) |
| DD-16 | **People Hub e My Place entram no DP V3** como módulos, sem perder nenhuma tela, regra, tabela, automação ou dado; os dados migram; os dois só são congelados depois de uma conferência de paridade de 100% e de um período de uso lado a lado | plano-D25 e plano-D26 (README:252–253) e RN-31 (README:308), 26/11 |
| DD-17 | **3 empresas do grupo**; o cadastro (CNPJ e papéis de cada CNPJ) fica na tabela `empresas` do **Finance**; DP e demais só leem. Razão social conforme o cadastro oficial do Finance (os documentos trazem grafias diferentes dos nomes — NÃO VERIFICADO qual está certa) | plano-D18 (26/11, README:245) |
| DD-18 | **Hello V3 = telefonia** (ligação vira lead); **Zapp V2 = WhatsApp** (mensagem vira lead); os dois mandam o lead ao Champions, que tira duplicados com o Singu. E-mail: o plano-D8 o punha no Zapp, mas a DD-03 (06/12, posterior) liga o Gmail pelo Fuxico — vale a DD-03 (ver DD-35) | plano-D8 (26/11, README:235) + DD-03 |
| DD-20 | **A formalização por e-mail volta, no Champions.** Só vale o "de acordo" do e-mail corporativo da empresa compradora (link do e-mail, resposta do domínio ou e-mail anexado). **WhatsApp não formaliza**: só dispara o reenvio do e-mail. E-mail pessoal só com liberação do coordenador comercial. O Champions reproduz o modelo em uso desde out/2026: e-mail com prazo, arte, quantidade, CNPJ, endereço e pagamento → cliente responde "APROVADO" → Financeiro aprova. Pendência ligada: a cláusula "Termos e Condições de Aceite" da proposta ainda diz que o WhatsApp vale e precisa ser ajustada | RN-24 (26/11, README:331); fluxo real do pedido (README:94) |
| DD-21 | **Comissão** (RN-02 = plano-D10): nasce **provisionada na formalização** e fica **firme 15 dias depois do pedido**. Cancelou antes → a provisão some; cancelou depois → estorno total no mês. É o **único** estorno: atraso ou falta de pagamento do cliente, pagamento parcial e redução de quantidade **não** mexem na comissão. Base = % sobre a venda sem frete (RN-01); meta e ranking contam na formalização (RN-25); percentuais do Closer e do SDR pendentes (DD-32). **A recomendação da versão 1.0 ("liberar quando o título é pago") estava errada frente à RN-02.** **Alerta ao dono:** a lição registrada no caso das vendas forjadas de out/2026 aponta o contrário — a brecha explorada foi pagar comissão sobre "pedido aprovado", sem faturamento nem pagamento. Ver DD-31 na 10.3 | plano-D10 (README:237), RN-01, RN-02 e RN-25 (README:298–299, 332), 26/11; conversa `~/Acervo-IA/conversas/claude/Joaquim995/2026-10/2026-10-26_vendedora-com-vendas-forjadas_8c9694d7.md:1589` |
| DD-22 | **Crédito do cliente ativo: reconsulta a cada 90 dias.** Dentro do limite e da validade, a liberação é automática; acima do limite ou com consulta vencida, o Finance reconsulta (Serasa + score interno) e redefine o limite | RN-08 (26/11, README:315); tabela de crédito (README:104–113) |
| DD-25 | **Zapp V2 é o definitivo.** As melhorias do Zapp V3 são portadas para o V2; o V3 é congelado e aposentado depois do porte, sem migrar dados | plano-D20 (26/11, README:247) |
| DD-34 | **Quantidades de compra e da O.S.** O Supply mostra ao Compras quantas peças foram vendidas e quantas comprar: **+2% na maioria dos casos** (perdas de gravação etc.) e **+3% em vidro e porcelana**. **Peça lisa** (personalizada na Promo): a O.S. do Design traz a quantidade vendida e a quantidade liberada pela triagem (Estoki) para personalizar. **Peça fabricada:** a O.S. já sai com +2% para o fabricante. Substitui o "tiragem +2%" genérico. No código: Supply **[A CONSTRUIR]** (busca sem achado); Design **[PARCIAL]** — a O.S. tem "Qtd. Compra" e "Qtd. Liberada para Personalização", digitados à mão (`Promo_Design_V2/src/features/service-orders/pages/ServiceOrder.tsx:760-778`) | regra do dono, 06/12/2026 |
| DD-37 | **Ficha técnica, registro de produção e O.S.** (06/12/2026): (a) a **Ficha Técnica Produto × Técnica** fica no **Promo Gifts V4**, com todos os detalhes possíveis, acessível a todos os sistemas que precisam; (b) a **biblioteca de tintas, fórmulas de cor e configurações das máquinas** fica no **Fast Gravações V2** (a ficha do Gifts aponta para ela); (c) o **registro de produção** (parâmetros usados, perdas, fotos) fica no **Fast**; (d) as **cópias das O.S. fechadas** ficam no **Promo Design V2** | Aprovado pelo dono em 06/12/2026; `anexos/FICHA-TECNICA-DESIGN-FAST.md` |
| DD-38 | **Pantone, logos e demais informações de marca do cliente** ficam no **SINGU**, junto ao cadastro da empresa, acessíveis a todos os sistemas que precisam (Gifts no mockup, Design na arte e na O.S., Fast na produção, Champions). Substitui a recomendação anterior (Design) | Decidido pelo dono em 06/12/2026 |
| DD-39 | **Primeira peça de acerto interna obrigatória** nas fichas *em teste* e nos lotes grandes, feita e **registrada no Fast Gravações V2** (foto e aprovação do líder da técnica no registro de produção); não é a peça piloto do cliente (RN-12). **Falta o dono definir** a partir de quantas peças um lote é "grande" | Aprovado pelo dono em 06/12/2026 |

## 10.2 Pendentes

| # | Pergunta | Recomendação | Por quê |
|---|---|---|---|
| **DD-08** | Onde fica o **painel da diretoria** (vendas, operação, dinheiro em uma tela)? | **No Champions** (módulo "Diretoria"), lendo os status que todos devolvem ao pedido + títulos do Finance. O fluxo n8n `Resumo Diario Executivo` vira a versão diária por WhatsApp (pelo Zapp) | O Champions já recebe tudo do pedido; evita mais um sistema. O painel está **[A CONSTRUIR]** em todos os sistemas |
| **DD-09** | Recrutamento: **Match** ou o módulo `/recrutamento` do **DP V3**? | **DP V3** (dono das pessoas; a RN-31 já junta o RH no DP); Match vira fonte de candidatos ou é aposentado | Hoje há dois sistemas e nenhum entrega o contratado à admissão |
| **DD-13** | Limite de corrida Lalamove **sem aprovação** | Até R$ 150 na Grande SP sem aprovação; acima, Coordenação de Logística aprova | Valor sugerido no plano; precisa do dono |
| **DD-14** | **Purga de 730 dias** no Zapp contra a regra "mensagens não expiram" | **Não apagar**; arquivar mensagens antigas em armazenamento frio. O dono já disse "os backups definimos depois" e, até lá, nada é apagado (plano-D35, README:267) | Regras "zero perda" e "proibido excluir" |
| **DD-15** | **Rastreio de e-mail**: Fuxico ou Sales Machine/Champions? | **Fuxico** lê o Gmail e entrega ao Champions (DD-03); o rastreio de abertura dos e-mails da cadência fica no motor do Sales Machine portado ao Champions (plano-D21) | Evita dois rastreadores do mesmo e-mail |
| **DD-19** | **Pedidos do portal Sicoob e dos sites** entram no Champions? | **Sim**: todo pedido vira pedido do Champions, no vendedor da carteira, e segue a mesma jornada | Sem isso, operação, NF e cobrança ficam paralelas |
| **DD-23** | **Segredos** que só o dono pode cadastrar (Zapp ↔ Singu: 474 itens parados) e **login do conector Bitrix24** | Dono cadastra os 2 segredos; acesso ao Bitrix fica pelo servidor "full" **depois de protegido** | Dependências físicas do dono |
| **DD-24** | Fluxos n8n do processo ainda sendo alterados para o **Bitrix** (Lalamove, NF, entrega confirmada, aprovação, 30/11 a 05/12) | **Congelar já as mudanças de processo no Bitrix**; novas automações só gravando no sistema dono. O desligamento de robôs, webhooks e escrita já está decidido (plano-D9); falta a data | Evita retrabalho no desligamento |
| **DD-32** | **Percentuais de comissão**: % do Closer sobre a venda sem frete (RN-01) e % do SDR na primeira compra (RN-03) | Até o dono definir, o Champions calcula com percentuais por papel numa tabela de configuração (plano-D41, README:273) | Sem o %, a provisão da DD-21 não tem valor |
| **DD-33** | **"Gestor comercial" e "coordenador comercial"** (os dois nomes aparecem nas RN) são o mesmo cargo? E quem ocupa? No Bitrix de 06/12/2026 ninguém tem esse cargo | Mesmo cargo, "Coordenador(a) Comercial"; nomear o titular. Até lá, o Diretor exerce | Esse cargo distribui leads, redistribui carteira, aprova desconto e prazo (RN-04, RN-06, RN-10, RN-19, RN-24, RN-26); sem titular, essas regras param |

## 10.3 Conflitos nas decisões do dono

Em cada linha, duas regras do dono (ou do desenho dele) dizem coisas diferentes. A engenharia recomenda um lado, mas **só o dono decide**.

| # | Assunto | Lado A | Lado B | Recomendação |
|---|---|---|---|---|
| **DD-11** | **Destino da O.S. fechada** | Arquitetura de 25/11: o Supply é dono da gravação terceirizada e do acompanhamento do fornecedor (README:84) → O.S. de gravação externa e de fabricado vai ao Supply; interna vai ao Fast | Repositório do Design, PND-10 (23/11, "decisão de negócio da dona do processo"), em vigor no código desde 03/12: a O.S. tem um destino só, o Fast; o Supply não recebe nada do Design (`Promo_Design_V2/docs/pendencias/PND-10-webhooks-erp.md`) | **Lado A — ambos, conforme o destino da gravação.** Religar o envio ao Supply só para gravação externa e fabricado, com o campo "destino da produção" na O.S. Sem isso, a O.S. de fabricado e de gravação terceirizada não chega a quem produz |
| **DD-26** | **Venda à ordem (Sicoob)** | Fluxo real de 26/11: só dois modos fiscais; "não existe modo triangular" (README:102, plano-D19) | Em uso em 2026 com o Sicoob: a Brasil Marcas emite a NF de simples remessa ao destinatário e outra empresa do grupo emite a NF de venda — duas notas, dois CNPJs, um pedido | Se a venda à ordem continua: criar no Finance um 3º modo fiscal, "venda à ordem", só para os clientes que exigem, depois de validado pelo contador. Se não continua: registrar o fim e avisar o Sicoob |
| **DD-27** | **Modo fiscal do pedido** | plano-D16 e fluxo real (README:102, 243): cada cliente tem um modo fiscal padrão no Singu, copiado para o pedido; sem padrão = remessa + venda após a entrega | RN-18 (README:325): o vendedor é obrigado a escolher no pedido; não há padrão | **Lado B (RN-18)**: campo obrigatório no pedido, sem valor pré-marcado; o Singu guarda só o último modo usado pelo cliente, como informação. Os dois lados concordam que, depois de formalizado, só o Financeiro muda o modo |
| **DD-28** | **Sinal do cliente novo** | RN-07 (README:314): 50% de sinal + 50% na entrega; produção só com o sinal | Pipeline "Financeiro – Liberação de Crédito" do servidor (desenho do dono, sem data): com restrição, o gestor libera sem entrada ou com 30% de entrada; regra de 2024: sinal de 30% | **Lado A (50%)**: é a regra mais recente e expressa. Os 30% ficam como histórico. Cliente com restrição já cai na RN-09 (só pagamento antecipado) |
| **DD-29** | **Saldo do fornecedor no fabricado** | RN-21 (README:328): sinal de até 50%; saldo só depois da triagem aprovada no Estoki; retido enquanto houver OCF (RN-34) | Bitrix 2.0 (funis 1608/1610): pedido do saldo antes de "Liberado Coleta"; regra de 2024: fabricado nacional pago em 2 vezes; desenho antigo: "no despacho ou após a triagem" | **Lado A (RN-21)**: protege a empresa contra defeito. Quando o fabricante só libera a coleta com o saldo pago, o Coordenador de Compras registra a exceção e a diretoria aprova |
| **DD-30** | **"NF de transporte com valor 1/4"** | Regra fiscal da Promo: natureza e CFOP por modo × empresa × UF ficam na tabela `empresas` do Finance, homologada com o contador (README:102) | Planilha de Logística do servidor (`Logística - Cliente / Transporte 01 / 02.xlsx`) registra "NF de transporte com valor 1/4", sem decisão do dono nem parecer do contador | **Não construir nem usar** até o contador validar por escrito. Validar junto com a tabela de natureza/CFOP por empresa |
| **DD-35** | **Dono do e-mail (Gmail)** — **resolvido a favor da DD-03** | plano-D8 (26/11, README:235): Zapp V2 = WhatsApp **e e-mail**; o plano do Fuxico (FU-01) mandava aposentá-lo | DD-03 (06/12/2026, posterior): o Fuxico liga o Gmail ao Champions/Supply | **Vale a DD-03**, por ser a decisão mais recente do dono. **Aviso:** os planos de execução de 26/11 (Zapp e Fuxico) ainda seguem o plano-D8 e precisam ser ajustados; se o dono não quis mudar o plano-D8 em 06/12, ele deve dizer agora |
| **DD-36** | **Dono do cadastro de transportadoras** — **resolvido a favor da DD-03** | plano-D34 (26/11, README:266): Loggi = transportadoras | DD-03 (06/12/2026, posterior): Singu = clientes, fornecedores e transportadoras | **Vale a DD-03**: o cadastro fica no Singu; o Loggi guarda só os dados de API da transportadora (cotação, rastreio), ligados ao cadastro do Singu. **Aviso:** a ficha e o plano do Loggi ainda dizem o contrário (`sistemas/Loggi_Flow_V2.md:58`); se o dono não quis mudar o plano-D34, ele deve dizer agora |
| **DD-31** | **Comissão × lição da fraude de out/2026** | RN-02 (26/11): provisão na formalização, firme em 15 dias, sem depender do pagamento do cliente (DD-21) | Caso das vendas forjadas (conversa de 26/10/2026, linha 1589): a brecha foi pagar comissão sobre "pedido aprovado", sem faturamento nem pagamento; a lição registrada foi "comissão só depois do título pago" | **Manter a RN-02** (decisão expressa e mais recente), com 3 travas que fecham a brecha sem mudar a regra: (1) só fica firme se a formalização veio do e-mail corporativo de um contato que já estava no Singu antes do pedido (RN-24); (2) só fica firme se o Financeiro aprovou o pedido; (3) pedido sem compra de material nem NF até o 15º dia gera alerta ao Financeiro antes de firmar. Alternativa do dono: voltar a "comissão só depois do pagamento" |

## 10.4 Propostas herdadas do planejamento de 26/11

O planejamento de 26/11 deixou **19 propostas com recomendação**, ainda sem resposta do dono (README §7.1, linhas 274–292):
- carga do histórico de compras no rodízio do Singu (plano-D42);
- parâmetros do patrimônio (plano-D43 a plano-D48);
- rastreabilidade e custódia do material (plano-D49 a plano-D54), por exemplo:
  - tempo máximo por setor (plano-D51);
  - resposta do fornecedor a uma OCF em 24 h úteis (plano-D53);
- perda interna até R$ 500 aprovada pelo coordenador de logística (plano-D55);
- auditoria (plano-D56 a plano-D59);
- cobrança do conserto ao fornecedor (plano-D60).

**Recomendação:** aprovar em bloco as recomendações escritas no plano. A plano-D42 precisa de aprovação à parte, porque é carga de dados em produção. As perguntas abertas Q1–Q82 estão em `claude-planos-20-Perguntas_abertas.md`.

---

# GLOSSÁRIO

| Termo | Significado |
|---|---|
| **Orçamento** | Proposta com produtos, personalização, preço e prazo, montada no Gifts |
| **Pedido** | Orçamento aprovado e convertido no Champions; tem itens |
| **Item** | Cada produto do pedido; anda sozinho pela operação (O.S., compra, gravação) |
| **Grupo de produção** | Pronta-entrega liso, fabricado liso, fabricado personalizado, gravação externa — define a ordem O.S./compra |
| **O.S.** | Ordem de Serviço: especificação técnica da personalização (técnica, local, tamanho, cores, quantidades, arte final), feita no Design |
| **Mockup / layout** | Imagem do produto com a marca do cliente, para o orçamento |
| **Tiragem** | Quantidade comprada a mais para cobrir perdas: **+2% na maioria dos casos, +3% em vidro e porcelana**. Na peça lisa, a O.S. traz a quantidade vendida e a liberada pela triagem; na peça fabricada, a O.S. já sai com +2% (regra do dono, 06/12/2026 — DD-34) |
| **Peça piloto / 1ª peça** | Primeira peça produzida, aprovada antes do lote. **Só existe quando o cliente pede** (marcado no pedido); aí a produção do lote espera a aprovação, sempre com foto (RN-12) |
| **Triagem / CQ** | Conferência de qualidade do material recebido contra a O.S. (AQL, fotos, repescagem) |
| **Manuseio** | Embalagem, kits, selagem, shrink, contagem |
| **Romaneio** | Lista dos volumes e pesos do pedido para despacho |
| **Modo fiscal** | Qual nota sai e quando, marcado em cada pedido: "remessa + venda após a entrega" (NF de simples remessa com a carga, NF de venda até 3 dias depois da entrega) ou "venda na saída" (NF de venda já na expedição). O prazo do boleto conta conforme o modo (plano-D16; quem escolhe: ver DD-27) |
| **NF de simples remessa** | Nota que acompanha a carga sem ser a venda (não cobra o cliente). A venda vem depois, na **NF de venda**, que gera o boleto |
| **Alçada** | Valor acima do qual um pagamento ou desconto precisa de aprovação |
| **Carteira / rodízio** | Duas regras. **Carteira:** o cliente é do Closer enquanto ele vender pelo menos 1 vez a cada 6 meses. **Rodízio:** ICPs e inativos são distribuídos por igual e automaticamente pelo Singu; cada vendedor tem 6 meses para ativar, senão a empresa roda para o próximo (RN-03). Lead que **chega** não entra no rodízio: o coordenador comercial distribui na mão (RN-06) |
| **ICP** | Perfil de cliente ideal usado pelo Lux para escolher empresas |
| **SDR / Closer** | SDR: só prospecta inativos e ICP; recebe comissão uma vez, na 1ª compra. Closer: orça, fecha, cuida da carteira e prospecta quando não está orçando (RN-03) |
| **Lead / LDR** | Lead: contato interessado que ainda não comprou. LDR: quem qualifica leads (Inteligência de Dados) |
| **Provisão de comissão** | Comissão registrada na formalização, mas ainda não firme. Fica firme 15 dias depois do pedido; se o cliente cancelar antes, some (RN-02) |
| **Homologação provisória** | Uso de fornecedor ainda não homologado: até R$ 5.000, 1 compra, com aval do diretor e pagamento na entrega; ele tem 15 dias para ser homologado (RN-22) |
| **OCF** | Ocorrência com o fornecedor: aberta em toda reprovação na triagem, com fotos e motivo; o material fica em quarentena e o saldo do fornecedor fica retido até ela fechar (RN-34) |
| **OCI** | Ocorrência interna: aberta quando um volume some, contra o último responsável por ele (RN-35) |
| **VOL-** | Código da etiqueta QR própria de cada volume; todo movimento do volume é um bip (RN-33) |
| **Custodiante** | Pessoa ou estação responsável por um volume naquele momento; toda transferência tem entrega, aceite e foto (RN-35) |
| **Fonte da verdade (dono do dado)** | Único sistema onde a informação é criada e corrigida |
| **Espelho somente leitura** | Cópia local alimentada só por evento do dono, sem edição |
| **Evento** | Aviso que um sistema manda ao outro quando algo acontece (ex.: `pedido.criado`) |
| **Outbox** | Fila de eventos com reenvio automático, usada entre Champions e Finance/Supply |
| **Webhook** | Aviso automático que um sistema manda a outro pela internet |
| **Ponte** | Função que copia dados de um sistema para outro (ex.: para o Bitrix) |
| **SPA** | "Smart Process" do Bitrix24: um kanban customizado |
| **Robô / BizProc** | Automação do Bitrix ao entrar numa etapa / processo de negócio |
| **n8n** | Ferramenta de automações (robôs) do servidor (VPS) |
| **Evolution** | Servidor que conecta os números de WhatsApp |
| **Bling** | Sistema que emite a nota fiscal |
| **DANFE / Mini DANFE** | Versão impressa da NF-e / etiqueta com o resumo da nota, colada na caixa |
| **CIF / FOB** | Frete pago pelo vendedor / pelo comprador |
| **AQL** | Regra de amostragem da inspeção de qualidade |
| **TPM** | Manutenção preventiva das máquinas |
| **RFM** | Nota do cliente por recência, frequência e valor de compra |
| **CBO** | Código oficial do cargo |
| **RLS** | Regra do banco que define quem vê cada linha |
| **Dossiê** | Relatório técnico de cada sistema na pasta `sistemas/` |
| **Marcas de situação** | **[CONSTRUÍDO]** — existe no código e já foi exercitado (teste, dado de teste ou execução registrada). **[CONSTRUÍDO, SEM TESTE]** — existe no código, nunca exercitado de ponta a ponta. **[PARCIAL]** — parte construída; o texto diz o que falta. **[A CONSTRUIR]** — só no plano. **[DEFEITO]** — construído, mas faz a coisa errada; o texto diz o quê e onde. Nenhum sistema está em produção (06/12/2026): tabela vazia ou falta de uso não é falha |
| **DD-nn / plano-Dnn / RN-nn** | Decisão registrada neste manual (Parte 10) / decisão do planejamento de 25–26/11/2026 / regra de negócio do dono do mesmo planejamento |
| **Dia 1, Dia 2…** | Dias corridos de um prazo, contados a partir do primeiro dia do exemplo ou do pedido |
| **NÃO VERIFICADO** | Não foi possível provar com código, banco ou documento |
| **RV / SP** | Polo Rio Verde (escritório) / polo São Paulo (operação) |


---

