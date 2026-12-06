# MUDANCAS-E9 — Partes 2, 6 (fichas) e 7 (v1.2)

Editor: E9. Capítulos editados: `capitulos/02-FONTES-DA-VERDADE.md`, `capitulos/A-CATALOGO-DE-SISTEMAS.md`, `capitulos/B-MATRIZ-DE-INTEGRACOES.md`.
Nenhum outro capítulo foi tocado. Acesso a repositórios e bancos: só leitura.

## 1. Resumo

- Decisões DD-41..DD-47 aplicadas nas três partes, com a correção do dono de 06/12: o comprovante de pagamento ao fornecedor sai do **Compras (Supply) pelo Zapp**. O Finance paga e emite `pagamento.pago` com o comprovante ao Supply. C5-E1-03, C5-PL-10 e FI-15 ficam revogados.
- Achados COB-C1..C6 com destino Parte 2, 6 ou 7:
  - cerca de 207 inserções automáticas nas fichas;
  - mais 10 grupos de correções manuais nas fichas;
  - 21 grupos de complementos na Parte 2;
  - 22 grupos de complementos na Parte 7.
- Placar da malha de eventos recalculado: **45 eventos** = 1 [CONSTRUÍDO], 1 [CONSTRUÍDO, SEM TESTE], 14 [PARCIAL], 2 [DEFEITO] e 27 [A CONSTRUIR].
- Tabelas conferidas por script: todas as linhas têm o mesmo número de colunas do cabeçalho.
- Busca por segredos (padrões de chave e token) e pela marca [PLANEJADO]: nada encontrado.

## 2. Decisões DD-41..47 aplicadas

### Parte 2 (02-FONTES-DA-VERDADE.md)

**Tabela 2.1:**
- **Clientes:** status ativo / ex-cliente / prospect (DD-41); "Lux → Singu" (DD-46) [A CONSTRUIR].
- **Fornecedores:**
  - homologação pelo coordenador de compras ou pelo diretor comercial (DD-43);
  - chave PIX validada, histórico de trocas e gravação da videochamada no Singu, para sempre [A CONSTRUIR].
- **Comunicação:** avisos financeiros (DD-42); Zapp sem cópia editável (DD-47); SMS como decisão pendente.
- **Voz:** o registro vai ao Singu (DD-45).
- **Linha nova "Histórico de interações com o contato":**
  - dono: Singu, para sempre (DD-45);
  - `interactions` [PARCIAL];
  - fila do Zapp [DEFEITO].
- **E-mail:** recomendação Z-D7.

**Tabela 2.3:**
- **Lux:** a única saída é o Bitrix (`oracle-push-bitrix/index.ts:80`).
- **Zapp:** edita o Singu (`crm-integration-contract.ts:23-37`), contra a DD-47.
- **Finance:** a régua de cobrança não usa o Zapp; o SMS sai por 3 caminhos.
- Linha nova "Interações com o contato" (DD-45).

**2.4:**
- item 10: contexto na tela de quem atende (DD-47);
- item 11: interação não é cadastro, mas fica no Singu (DD-45).

**2.5:** identificador da interação (`source_system` + `external_id`) e da chave PIX validada.

**2.6, Onda 0:** ficha do fornecedor com chave PIX; `interactions` ampliada.

### Parte 6 (A-CATALOGO-DE-SISTEMAS.md)

**Zapp:**
- Papel (DD-47, DD-45, avisos da DD-42 e comprovante da DD-43).
- Fronteiras: `contacts` só como índice.
- Funcionalidades novas:
  - "Contexto do cliente": Singu [PARCIAL]; Champions [A CONSTRUIR]; aba `SalesViewTab.tsx:18-40` [DEFEITO];
  - "SMS" [A CONSTRUIR].
- Entradas e saídas:
  - Sai Singu [DEFEITO];
  - a edição contraria a DD-47;
  - Entra Champions;
  - Entra Finance/Supply.
- Top lacunas: 7 (expurgo desligado; DD-51), 8 e 9.

**Singu:**
- Papel (DD-41, 43, 45, 46, 47).
- Rodízio [PARCIAL] em relação à DD-41.
- Interações [PARCIAL].
- "Chave PIX" [A CONSTRUIR].
- Entradas e saídas:
  - Entra Lux;
  - Entra Hello/Fuxico;
  - Sai Finance (PIX);
  - Sai Zapp/Champions (carteira, consentimento).
- Top lacunas 10–12.

**Lux:**
- Papel reescrito (DD-46).
- Sai Singu [A CONSTRUIR], com a lista de campos (L04).
- Entra Singu, espelho #459 [CONSTRUÍDO, SEM TESTE] (L05).
- Divergência: `oracle-push-bitrix:80`.

**Hello:** Sai Singu com `interacao.registrada`, canal voz (`contact_interactions`).

**Fuxico:** Sai `interacao.registrada`, canal e-mail (Z-D7 pendente).

**Champions:**
- Sai Zapp, contexto (DD-47).
- SMS por Twilio (`send-multichannel-message/index.ts:14,74-102`).
- Lacuna 10.

**Finance:**
- Papel DD-43: paga e emite `pagamento.pago` com o comprovante ao Supply.
- Papel DD-42: gera os avisos e o Zapp entrega.
- PIX [A CONSTRUIR]: `asaas-proxy/index.ts:732-800` aceita qualquer chave.
- Alçada da DD-43 [PARCIAL]:
  - anti-autoaprovação em `20261130150000_fecha_autoaprovacao_solicitacoes_aprovacao.sql:201-278`;
  - amarração à coordenadora: NÃO VERIFICADO.
- "Avisos financeiros" [PARCIAL]: régua agendada em `20260822115000_agendar_regua_cobranca.sql`.
- **Correção de conteúdo:** "Sai Cliente, cobrança" passou a [CONSTRUÍDO, SEM TESTE]. A régua chama `whatsapp-ia-proativo` (`executar-regua-cobranca/index.ts:253-262`); a ficha antiga dizia que o envio não aparecia no código.

**Supply:**
- Papel DD-43: pede o pagamento; envia o comprovante pelo Zapp; homologação.
- Papel DD-44: +2%, vidro e porcelana +3%, também com gravação externa.
- "Comprovante de pagamento" [A CONSTRUIR].
- "Homologação" [PARCIAL].
- Entradas e saídas: Entra `pagamento.pago`; Sai Zapp, comprovante.

**Estoki:** `triagem.ok` liberando o saldo ao Finance agora cita a DD-43 e a DD-48 (pendente).

**Fast:** fronteira da gravação terceirizada com a DD-43, a DD-44 e a DD-50 (pendente).

**Gifts:** Entra Lux, produto raspado do site de fornecedor (DD-46; COB-C4 L03).

### Parte 7 (B-MATRIZ-DE-INTEGRACOES.md)

**§3, eventos alterados:**
- **2** `empresa.icp_captada` (DD-46);
- **3** `singu.contato.atualizado`/`singu.empresa.atualizada`;
- **16** `pagamento.solicitado`, com alçada e regras da DD-43;
- **17** `pagamento.pago`, com comprovante; o Supply envia pelo Zapp;
- **31**: entra o Zapp;
- **34** `zapp.mensagem.*`/`zapp.aceite.intencao`;
- **35** `interacao.registrada`: de [PARCIAL] para **[DEFEITO]**;
- **36**: Hello, canal voz;
- **37**: Fuxico, canal e-mail.

**§3, eventos novos:**
- **40** `singu.carteira.transferida` + avisos da DD-41;
- **41** `singu.consentimento.alterado`;
- **42** `champions.pedido.status`;
- **43** `champions.orcamento.status`/`cadencia.passo`/`credito.status`/`posvenda.nps`;
- **44** `fornecedor.chave_pix.trocada`/`validada`;
- **45** `aviso.financeiro.*` [PARCIAL].

**§1:**
- Finance → Supply, `pagamento.pago` com comprovante.
- Linhas novas:
  - Supply → Zapp, comprovante;
  - Singu → Finance, chave PIX;
  - Singu → Lux, espelho;
  - Champions → Zapp, contexto.
- Linhas atualizadas:
  - Finance → Zapp (DD-42);
  - Lux → Singu (DD-46);
  - Singu → Zapp: chave de serviço, sem filtro por carteira;
  - Zapp → Singu, interação [DEFEITO];
  - edição contra a DD-47.

**§5:** alvo DD-42 para o WhatsApp do Finance; DD-45 para o SMS do Singu.

**Placar:**
- atualizado em 3 lugares: Resumo item 8, "Em uma frase" de §3 e "Contagem" de §3;
- mudou em relação à v1.1: entraram os eventos 40–45, e o 35 passou a [DEFEITO].

## 3. Achados COB aplicados

### Parte 2

| ID | Onde entrou |
|---|---|
| C2-07 | 2.1, linha nova "Arquivos de trabalho" (Google Drive, sem dado mestre; Vault NÃO VERIFICADO) |
| C5-GS-06 | 2.1, linha nova "Datas comemorativas" (dono Gifts) + 2.3, linha nova (3 cópias) |
| C5-ME-06 | 2.1, linha nova "Vales e empréstimos a colaboradores" (dono: decisão pendente) |
| L04, F01 | 2.1 "Complementos": quem alimenta Clientes (Lux + captação interna P01-b) |
| C6-LUX, C6-A-LUX, C6-A-01 | 2.1 "Complementos": o Lux não é dono; o legado a levar ao Singu |
| C6-A-06 | 2.1 "Complementos": contato que chega pelo WhatsApp |
| C5-E1-08 | 2.1 "Complementos": tipo, canal e frete padrão do fornecedor |
| L03 | 2.1 "Complementos": fornecedor achado pelo Lux → Singu; produto → Gifts |
| C5-CT-10 | 2.1 "Complementos": nota do fornecedor medida em 3 lugares |
| C2-12, C10 | 2.1 "Complementos": cobertura e preferência de transportadora |
| C3-E-09, C5-CT-03 | 2.1 "Complementos": regra de compra do fornecedor no produto [PARCIAL] |
| C5-CT-02 | 2.1 "Complementos": unidade que fatura |
| C6-A-07, C6-LUX | 2.1 "Complementos": "PARE" vale para todos os sistemas |
| C1-C-17, C6-A-14 | 2.1 "Complementos": empresas do grupo (NÃO VERIFICADO) |
| C5-E3-08 | 2.3, linha nova "Pedido do titular" + 2.4 item 3 (15 dias, [A CONSTRUIR]) |
| C5-ME-05 | 2.3, complemento à linha "Regras de negócio dos painéis da VPS" |
| C6-A-04, C6-D-08 | 2.4, item 12 novo: quem vê o quê no Singu, com nota da diferença entre os dois achados |
| C5-ME-01 | 2.6, "Nada se apaga de vez" |
| C5-ME-17, C5-CL-08, C5-CL-07 | 2.6, regras de casamento da Onda 1, com a exceção de cooperativas |
| C5-CL-06 | 2.6, bancos antigos fora dos repositórios |
| C5-IF-03, C5-ME-07 | 2.6, banco "BrasilMarcas" só para relatórios |

### Parte 7

| ID | Onde entrou |
|---|---|
| C5-E1-26, C5-PL-08, C5-LG-08 | Como ler: regras gerais (fila e alarme de 30 min, trilha de auditoria, transportadora só por canal oficial) |
| C2-05 | §1: Visão → DP e Sentinela → DP (prova de advertência) [A CONSTRUIR] |
| C5-E1-23 | §1: Fator X (Lia) → Finance, consulta só leitura [A CONSTRUIR] |
| C5-LG-12 | §1: Zapp → Singu, LID [A CONSTRUIR] |
| C5-ME-07, C5-IF-03 | §1: sistemas donos → BrasilMarcas/Metabase [A CONSTRUIR] |
| L05 | §1: Singu → Lux, espelho (já aplicado com as DDs) |
| C3-C07 | §2.1, linhas XBZ, SPOT e Asia Import: limites diários |
| C3-D10 | §2.1, Melhor Envio e Rodonaves: histórico |
| C3-D08 | §2.1, Lalamove: desativação do aviso de status |
| C6-D-17 | §2.1, Resend: SPF/DKIM + nota no §5 |
| C6-D-09, C6-A-12 | §2.1, linha nova "SMS" + parágrafo de SMS (Comtele) no §5 |
| C2-25, C3-C15 | §2.1, linhas novas: Sintegra, IBGE, ERA Import / União-Pontual, Power BI, Elephant Drive |
| C5-LG-01 | §2.1 e §2.2, Lalamove: os 50 pedidos são demonstração → [CONSTRUÍDO, SEM TESTE] com corrida real |
| L02, L06 | §2.2, Lux: Apify fora do Lux; PhantomBuster e o risco do cookie |
| C3-C08 | §2.2, Supply: Asia Import e Só Marcas só catálogo; webservice SPOT |
| C5-LG-09 | §2.2, Loggi: Sudoeste (SSW) e Frenet [PARCIAL] fora do Loggi |
| C3-D04, C3-D11 | §2.2: nota "Observações sobre transportadoras" |
| C5-CL-11 | §4, `oracle-push-bitrix` → [CONSTRUÍDO], testado 19/19 e parado por decisão do dono |
| C5-CL-04 | §4, linha nova: ponto do banco antigo `gestao_time_promo` → Bitrix |
| L01 | §4, nota: pontes Lux → Bitrix a não construir (DD-46) |
| C5-E3-02 | §5, regra do dono completada (tipo da mensagem, devolução do motivo, Multiplix) |
| C2-01 | §5, mensagens-modelo por departamento (o comprovante sai do Compras) |

### Parte 6: correções e inserções feitas à mão

| ID | Onde entrou |
|---|---|
| C5-E3-01 | Mapa rápido, linha Zapp Web V3 ("linha paralela, a aposentar", DD-25); Situação real do Zapp; Top lacuna 6 substituída |
| C5-CL-11 | Lux, Entradas e saídas "Sai Bitrix24": [CONSTRUÍDO], testado 19/19 e parado por decisão do dono; destino Singu [A CONSTRUIR] |
| C5-LG-01 | Mapa rápido, linha Lalamove + Entradas e saídas do Lalamove: demonstração, não corrida real |
| L04 | Lux, "Sai Singu V2": lista de campos |
| C2-26 | Bitrix24: divergência histórica ("plataforma central" 2024–25) |
| C5-E3-13 | Bitrix24, "O que ainda não tem substituto" item 3: tarefas de robô viram etapas do Finance e do Lalamove |
| C5-E3-10 | Bitrix24, tabela de destinos: "desativar e arquivar, nada é apagado" |
| C5-IF-01, C5-M-04 | Como ler: onde roda cada coisa (GitHub/Vercel/Supabase; VPS só infraestrutura e legado; repositório `atomica-swarm-infra`) |
| C5-IF-06 | Como ler: bancos antigos que não devem ser usados |
| C2-07, C2-28 | Seção nova "Ferramentas antigas e de escritório" antes da §9: Google Workspace e quem herda cada ferramenta antiga |

### Parte 6: inserções automáticas por ficha

Feitas pelo script, a partir dos mapas. Cada linha traz "(fonte: … COB-Cx ID)".

Regras de colocação:
- **Ficha completa:** a linha entra na seção indicada pelo achado.
- **Ficha curta:** entra como "Complemento (v1.2, ID)".

| Ficha | Nº | Onde entrou (IDs) |
|---|---|---|
| Promo Gifts V4 | 34 | Top lacunas: C1-A-25, C3-E-08, C3-C07, C5-GS-05 · Funcionalidades: C1-C-11, C3-E-06, C3-E-11, C3-E-01, C3-E-02, C3-E-09, C3-E-10, C6-D-08 (só a parte do Gifts), C5-E1-11, C5-GS-02, C5-GS-07, C5-GS-06, C5-GS-10, C5-GS-12, C5-GS-13, C5-CT-06, C5-ME-02, C5-ME-01, C5-CT-07, C5-ME-03, C5-CT-11, C5-ME-04 · Divergências: C1-B-14, C3-E-09, C3-E-04, C6-D-16, C5-GS-03, C5-GS-04, C5-GS-11, C5-CT-01, C5-CT-08, C5-CT-09 |
| Singu V2 | 22 | Funcionalidades: C09 + F02, C6-A-01, C6-A-04, C3-F18, C6-C-03, C6-D-02, C6-B-07, C5-CL-07, C5-CL-08, C5-ME-17 · Top lacunas: C10, C2-12, S02, C6-LUX (item 5), C6-A-LUX (item 3), C6-A-02, C6-A-09, C6-C-02, C6-B-04, C5-M-02 · Fronteiras: C1-A-26 (parte LGPD) · Divergências: C6-A-01, C6-LUX (item 5), C6-C-01, C5-CL-02 · Situação real: C6-D-LUX (só a parte do Singu) |
| Promo Lux V2 | 22 | Divergências: L01, C6-A-10, C6-LUX (item 8) · Top lacunas: L01, L06, C6-LUX (item 7), C6-A-LUX (item 5), C6-A-08, C6-A-13, C5-M-02 · Situação real: L02, C6-LUX (item 5), C6-LUX (3), C6-A-LUX (b), C6-C-LUX (só a cronologia) · Fronteiras: L02, L03, C6-LUX (3), C6-A-LUX (c) · Funcionalidades: C6-LUX (3), C6-A-LUX (b), C6-LUX (3), C6-A-LUX (item 2), C6-A-09, C6-LUX (item 4), C6-B-06, C6-C-16, C6-D-LUX (só o painel Gmaps) · Entradas e saídas: C6-LUX (3) · Quem usa: C6-LUX (item 6) |
| Zapp Web V2 | 21 | Top lacunas: C2-01, Z02, C6-A-06, C6-A-12, C5-E3-03, C5-PL-12, C5-LG-11, C5-LG-14, C5-IF-04 · Divergências: C2-27, C3-F21, C5-E3-02, C5-E3-03, C5-PL-12, C5-LG-10, C5-IF-08 · Situação real: Z01, Z03 · Funcionalidades: C6-A-07, C6-B-11 (parte do Zapp), C5-E3-02, C5-PL-12, C5-E3-03, C5-PL-12, C5-E1-16, C5-E3-04, C5-PL-12 |
| Promo Supply V2 | 14 | Funcionalidades: C2-23, C3-F16, C3-F17, C5-M-01 · Top lacunas: C1-D-04, C3-F01, C3-C02, C3-C04, C3-C05, C3-C07, C6-C-13, C5-ME-15 · Divergências: C3-C08 · Entradas e saídas: C3-E-06 |
| Loggi Flow V2 | 16 | Top lacunas: C2-12, C6-D-15, C5-LG-05, C5-ME-20, C5-LG-06, C5-ME-15 · Funcionalidades: C3-F11, C3-D01, C3-D03, C3-D09, C5-E2-02 · Divergências: C3-F22, C6-A-14 · Situação real: C6-D-15, C5-LG-01 · Entradas e saídas: C5-E2-02 · Fronteiras: C5-LG-08 |
| Promo Finance V2 | 9 | Top lacunas: C2-24 + F10, F03, C6-D-10, C5-CL-10, C5-CL-06 · Funcionalidades: F11, C5-PL-04, C5-E1-24 · Divergências: C6-C-09 · Entradas e saídas: C5-E1-23 |
| Departamento Pessoal V3 | 16 | Funcionalidades: C2-05, C2-15, C6-D-12, C6-B-13, C6-B-11 (parte de identidade e acesso), C5-PL-05, C5-E3-06, C5-CL-05, C5-ME-11 · Top lacunas: C2-06, C2-04, C5-CL-04 · Divergências: C6-D-11 · Fronteiras: C6-D-11 · Entradas e saídas: C6-D-11, C5-PL-05, C5-E1-17, C5-E1-17, C5-E3-06 · Situação real: C6-C-15 |
| Visão V2 | 5 | Top lacunas: C1-C-19, C5-PL-08, C5-LG-17 · Entradas e saídas: C2-05 · Funcionalidades: C2-30 |
| Sentinela V2 | 2 | Entradas e saídas: C2-05 · Top lacunas: C5-PL-08 |
| Task Gifts V2 | 4 | Funcionalidades: C1-B-01, C1-B-10 · Divergências: C2-16 · Top lacunas: C1-B-09 + C2-20 |
| Multiplixe V2 | 2 | Divergências: M01 · Funcionalidades: C14 |
| Fator X V2 | 7 | Top lacunas: X01, X02, F11 · Funcionalidades: C5-E3-04, C5-E1-23, C5-PL-12, C5-E3-04 · Fronteiras: C5-E3-04, C5-E1-23, C5-PL-12 · Divergências: C5-IF-07 |
| Fuxico V2 | 1 | Top lacunas: C6-A-13 |
| Fast Gravações V2 | 7 | Top lacunas: C3-F06, C3-F05 · Funcionalidades: C3-F08, C3-F17 · Divergências: C5-PL-01 · Entradas e saídas: C5-PL-01, C5-E1-24, C5-PL-01 |
| Estoki V2 | 2 | Funcionalidades: C3-F04 · Top lacunas: C3-F05 |
| Lalamove V2 | 11 | Funcionalidades: C3-D05, C3-F14, C3-D09, C6-D-18, C5-E2-02, C5-LG-02 · Top lacunas: C3-C06, C3-D08, C3-D07, C5-LG-03 · Divergências: C3-D06 |
| Promo Champions V2.1 | 2 | Funcionalidades: C6-C-04 · Entradas e saídas: C6-C-04 |
| Promo Design V2 | 2 | Top lacunas: C6-C-08, C6-B-10 · Situação real: C6-C-07 |
| Painel Financeiro da VPS | 3 | Complemento (ficha curta): C6-D-10, C5-LG-15, C5-IF-03, C5-CL-06 |
| Hello V3 | 1 | Funcionalidades: C5-E3-06 |
| Brindes Sicoob V2 | 1 | Entradas e saídas: C5-GS-13 |
| Match | 1 | Funcionalidades: C5-ME-23 |
| outro (Zapp Web V3) | 1 | Complemento (ficha curta): C5-LG-15, C5-IF-03 |
| Evolution API Stack | 1 | Complemento (ficha curta): C5-LG-15 |

## 4. Não aplicados

**Decididos por E9:**

| ID | Motivo |
|---|---|
| C5-E1-03, C5-PL-10 (FI-15: "Finance envia o comprovante") | Revogados pela correção do dono de 06/12: o Compras envia pelo Zapp. Só divergência histórica |
| C5-E1-02, C5-PL-09 (teto ou faixa de R$ 3.000) | Contradizem a DD-43 (sem teto; alçada de R$ 5.000). Só divergência histórica |
| C3-F01 (parte "15–20% na gravação externa") | Contradiz a DD-44 (pedido da LTP recusado); RN-13 na gravadora externa = DD-50 |
| C1-C-19 (câmera no acesso aos banheiros) | Por regra do brief, vai para a Parte 10, com outro editor |
| C1-C-10 (perfis de funcionários de concorrentes) | Dado pessoal; não migrar |

**Fila dos mapas** (cada achado foi lido e classificado; o motivo vem do mapa):

| ID | Motivo |
|---|---|
| C1-A-01 a C1-A-24, C1-A-27 a C1-A-29 | Vão só para Partes 1, 3, 4 e 5 (rotinas, passos P, §4.x, §5.x) |
| C1-A-26 (parte das APIs XBZ, Spot, Asia, Só Marcas) | Já está na Parte 7 §2.1 (linhas XBZ, Stricker/SPOT, Asia Import, Só Marcas); a parte de LGPD foi para a ficha do Singu |
| C1-B-02 a C1-B-08, C1-B-11 a C1-B-13, C1-B-15, C1-B-16 | Vão só para Partes 4 e 5 (rotinas, conduta, organograma, importação, manutenção) |
| C1-C-01 a C1-C-10, C1-C-12 a C1-C-16, C1-C-18, C1-C-20 | Vão só para Partes 1, 4 e 5 (mapa físico, máquinas, postos, conduta, embalagem, marketing) |
| C1-C-19 (câmera no acesso aos banheiros) | Ignorado por regra: vai para a Parte 10 por outro editor |
| C1-C-10 (perfis de funcionários de concorrentes, nº 007 e 011) | Dado pessoal; não migrar |
| C1-D-01 | Vai só para o anexo de cobertura (áudio não transcrito) |
| C1-D-02, C1-D-03 | Vão só para §4.15/LGPD e P32 |
| C1-D-05 | Sugestão de mercado (material de terceiros), não regra do dono; vai só para §4.15 |
| C2-02 | Vai para a Parte 5.11; o desenho "Finance gera, Zapp entrega" já está na DD-42 |
| C2-03, C2-08 a C2-11, C2-13, C2-14, C2-17 a C2-19, C2-21, C2-22, C2-29, C2-31, C2-32 | Vão só para Partes 1, 3, 4, 5, 9, 10 ou glossário |
| C2-04 (parte das linhas da 5.10) | Vai para a Parte 5.10; só o "regulamento interno no DP V3" entrou na ficha |
| C2-28 (voz pelo Zapp/WaVoip) | Ajustado à DD-03/DD-45: VoIP vai ao Hello V3; só a ligação de WhatsApp fica no Zapp |
| C01–C06, C08, C12, C13, C15, C17 (COB-C4) | Vão só para Partes 3, 4, 5 e glossário |
| C11 (COB-C4) | Vai para Partes 3, 4 e 10; o vocabulário ativo / ex-cliente / prospect e as 20 protegidas já estão na DD-41; a proposta "DD-40" do achado não é a numeração vigente |
| S01 (COB-C4) | Vai para 4.2, 4.3, P02, P03 e glossário; já coberto pela DD-41 (a ficha do Singu já tem as decisões) |
| F04–F08, F12 (COB-C4) | Vão só para P16, P23, P40, P44, 4.13, 4.14 e 5.13 (F07: a ficha do Finance já lista as fontes) |
| P01p, P02p, T01 (COB-C4) | Vão para P31–P36 ou são só referência/confirmação, sem texto novo |
| L02 (texto da regra LGPD no P01) | A parte do P01 vai para a Parte 3; na ficha do Lux entrou como fronteira |
| C3-F01 (parte "na gravação externa vale o % da gravadora, 15–20%") | Contradiz DD-44 (compra +2%/+3% também com gravação externa; pedido da LTP recusado) — só divergência histórica; RN-13 na gravadora externa = DD-50 (pendente) |
| C3-F02, C3-F03, C3-F07, C3-F12, C3-F19 | Vão só para Parte 3/4/5 (P32–P34, P35–P41, turnos, FICHA-TECNICA-DESIGN-FAST/FICHAS-POR-TECNICA) |
| C3-F09, C3-F13 | Sem achado (registro) |
| C3-F10 | Vai para Parte 4.6/P32b (matriz de gravadoras); não cita ficha |
| C3-F15 | RN-21/P23 e Parte 10; exceção RD Bonés = DD-49 (pendente) |
| C3-F20 | Só Parte 10 (aviso de regras do monorepo abandonado) |
| C3-C01, C3-C03, C3-C09, C3-C10, C3-C11, C3-C13, C3-C14 | Vão só para Parte 3/4 (P07, P21–P29, P43, §3.9, §3.10) |
| C3-C12 | Decisão do dono em §3.9/Parte 3 (fornecedor direto na gravadora externa) — não cita Parte 2/6/7 |
| C3 "Observações sem achado" (validade da tabela SPOT, Direct Data, Produtos-Bitrix24, segredos) | Sem destino no manual; segredos não se copiam |
| C3-D02, C3-D12, C3-D13, C3-D14, C3-D15 | Vão só para Parte 3/4/10 (P35–P37, DD-30, 3.9, 4.12, 4.15) |
| C3-E-03 | Vai para Parte 3 (3.10, P07, P31–P33) |
| C3-E-05 | P07/V5-13 e decisão do dono (Só Marcas × margem 2×) — Parte 3/10 |
| C3-E-07 | Vai para o anexo FICHAS-POR-TECNICA (L01) |
| C3-E-12 | Segurança/TI (segredos em arquivos do servidor); não é Parte 2/6/7 |
| C6-LUX blocos (1), (2), (5) | Vão para Parte 3 (P01, P02) e Parte 4.1/5.2 |
| C6-A-03 | Vai para P01/P02, 4.1 e P21; as 4 chaves de duplicidade já entraram na linha Singu (C6-LUX) |
| C6-A-05 | P02 e Parte 10 (pool livre substituído pela RN-03) |
| C6-A-11 | Fase 0 (indicadores) e Parte 9 |
| C6-A-15 | Nada a colar (divergência histórica já no dossiê Singu) |
| Índice C6: B-01, B-02, B-03, B-04, B-05, B-06, B-07, B-09, B-10, B-11, B-12, B-13, B-14, B-15 | Texto completo no Anexo B — fora desta fatia (temas A-xx relacionados já mapeados acima) |
| Índice C6: C-01, C-02, C-03, C-04, C-05, C-06, C-07, C-08, C-09, C-10, C-11, C-12, C-13, C-14, C-15, C-16 | Texto completo no Anexo C — fora desta fatia |
| Índice C6: D-02, D-03, D-08, D-09, D-10, D-11, D-12, D-15, D-16, D-17, D-18 | Texto completo no Anexo D — fora desta fatia (D-11 ponto do DP V3 e D-09 SMS com três provedores vão para Parte 6/7 por quem cobre o Anexo D) |
| C6-B-LUX | Coberto pelo C6-LUX consolidado (fontes, dados, saída única no Singu, LGPD, texto para Parte 2.1 e ficha do Lux); nada específico de B que não esteja lá |
| C6-C-LUX (fora a cronologia) | Terceira base `prospeccao`, feiras, Freeshop, riscos (cookie, LeadContact fora da Chrome Web Store) e "fonte de captação" já no C6-LUX consolidado; o resto vai para Parte 3/9/10 |
| C6-D-LUX (fora o 46% do Singu e o painel Gmaps) | Cascata grátis→pago, departamentos-alvo, limites do LinkedIn/LeadContact, linha Gupy/PNCP/CAGED da ficha do Lux, divergência Omkar × `gosom` e "Lux Intelligence"/"CNPJ Cache": já no C6-LUX consolidado |
| C6-B-01 | Vai para P01/P02 e 4.1; a base `prospeccao` (AtomicaBR) já está no texto da Parte 2.1 do C6-LUX |
| C6-B-02 | Só P02 e 4.1 (regra provisória de divisão das listas) |
| C6-B-03 | Só P02 e 4.3 (carteira no Bitrix em 18/11/2026) |
| C6-B-05 | Só P01/P03 e 4.1; feiras já no C6-LUX |
| C6-B-08 | Teto de gasto e LGPD da captação já no C6-LUX consolidado (ficha do Lux) |
| C6-B-09 | Só Parte 4.15 (Marketing) e P04/P05 |
| C6-B-12 | Só P17 |
| C6-B-14 | P45; decisão pendente do dono (presentes a clientes), sem estado de sistema |
| C6-B-15 | Só P05 e 5.10 |
| C6-B-11 (parte 5.10 e auditoria de e-mail pelo Financeiro) | Regra de cargo (Parte 5.10), sem sistema dono |
| C6-C-01 (texto para Parte 10) | O texto vai para a Parte 10; na ficha do Singu entra só a divergência histórica de uma linha |
| C6-C-02 ("usuário estacionamento") | Regra de P02/RN-03, sem texto novo para a ficha |
| C6-C-05 | Só P03 e 4.2 (roteiro e meta do SDR de 2024) |
| C6-C-06 | Só P02, 4.2 e 4.15 (Freeshop/Google como canal); já no C6-LUX |
| C6-C-10 | Só Parte 9/10 (planos de 2023 e mai/2025) |
| C6-C-11 | P31/P33 e organograma; pergunta ao dono |
| C6-C-12 | Só Parte 8 (fluxos e RPA do Bitrix) |
| C6-C-14 | Parte 4.15; "o Fuxico não envia campanha" já está nas fronteiras da ficha do Fuxico ("Não envia e-mail") |
| C6-D-03 | Duplicado de C6-A-01/C6-A-02 (cooperativas: hierarquia, fonte única, padrão de nome, campos de enriquecimento), coberto pelo mapa do anexo A |
| C6-D-08 (parte Parte 2.1) | Duplicado de C6-A-04 (matriz de quem vê o quê, Parte 2.4). Diferença a registrar por quem aplicar o A-04: D-08 diz "fornecedores e transportadoras liberados" (para todos); A-04 diz "só os liberados por Compras/Logística" |
| C6-D-09 (texto para Parte 10) e cuidado da Comtele | A decisão vai para a Parte 10.2; o cuidado "rotas 'listar' que criam registros" é do C6-A-12 |
| C6-D-15 ("Levai Logística") | Duplicado de C6-A-14 (NÃO VERIFICADO; Parte 2.1 "Empresas do grupo" / ficha do Loggi) |
| C6-D-19 | Confirmação sem texto novo (Talk X, Multiplix, catálogo do Supply, taxonomia, rodízio, preferências do dono) |
| C5-E1-02 | Contradiz DD-43 (teto R$ 3.000 do FI-07 revogado; sem teto; alçada R$ 5.000 analista / acima coordenadora financeira). Só divergência histórica, já registrada na DD-43. |
| C5-E1-03, C5-PL-10 | Contradizem DD-43 (correção 06/12: Compras envia o comprovante pelo Zapp; Finance paga e emite `pagamento.pago` ao Supply; FI-15 revogado). Só divergência histórica. |
| C5-PL-09 | Parte PIX já está na DD-43 e na 2.1 Fornecedores; a parte da alçada ("valor da faixa a decidir, R$ 3.000 × R$ 5.000") contradiz DD-43. Destino era só 5.13/P23. |
| C5-E1-01 | Vai só para Parte 3/4/5; antifraude PIX já coberto pela DD-43 e pela 2.1 Fornecedores. |
| C5-E1-04, -05, -06, -07, -09, -10, -12, -13, -14, -15, -18, -19, -20, -21, -22 | Vão só para Parte 3/4/5/10. |
| C5-E1-16 | Parte da ficha Zapp juntada com C5-E3-03/PL-12; o resto vai para Parte 3/5. |
| C5-E1-24 | Duplicado de C5-PL-04 (aplicado junto na ficha do Finance e na entrada do Fast). |
| C5-E1-25 | Vai para Parte 3/8-B/10. |
| C5-M-03 | Vai para Parte 4.15/10.2 (DD-09). |
| C5-M-05 | Vai para Parte 5.7/organograma (nome e cargo pelo Bitrix ao vivo). |
| C5-M-06 | Vai para Parte 8-B (herança n8n → Gifts). |
| C5-E2-01 | Vai para Parte 3.9/4; os eventos `pedido.cancelado`/`pedido.alterado` já estão na Parte 7 §3 (linha 33). |
| C5-E2-03, -04, -05, -06, -08, -09, -10, -11, -12, -13, -14, -15, -16 | Vão só para Parte 3/4/5/9. |
| C5-E2-07 | Vai para Parte 8.2 (conserto 1744 → Estoki); o achado não cita a Parte 6 (afeta as fichas Fast/Estoki — decisão pendente, ver C5-PL-03). |
| C5-E3-05, -09, -16, -17, -19 | Vão só para Parte 4/5/9. |
| C5-E3-07 | Vai para P02/4.2/10.2; carteira e rodízio já definidos na DD-41 (rodízio do Singu [PARCIAL]). |
| C5-E3-11, C5-E3-12 | Vão para Parte 8-B (variáveis e credenciais do n8n). |
| C5-E3-14 | Vai para Parte 8.4. |
| C5-E3-15 | Vai para DD-08/Parte 9; o painel de saúde das integrações entrou pela C5-E1-26 na Parte 7. |
| C5-E3-18 | Vai para Parte 10.2 (nova pendência). |
| C5-PL-02 | Vai para Parte 5.7/8 (insumos internos no Finance; Estoki só produto de cliente). Patrimônio já está na 2.1. |
| C5-PL-03 | Vai para Parte 3/8 (conserto no Estoki); não cita a Parte 6. |
| C5-PL-06, C5-PL-07, C5-PL-11, C5-PL-13 | Vão só para Parte 3/5. |
| C5-PL-14 | Nota para a Parte 10.3. |
| C5-GS-01 | Vai para P07/10.2 (markup: decisão pendente). |
| C5-GS-08 | Vai para Parte 4/5/10. |
| C5-GS-09 | Vai para Parte 8.2. |
| C5-GS-14 | Vai para 9.6 (segredos; nenhum valor copiado). |
| C5-GS-15 | Vai para Parte 3.10/P07. |
| (Parte H5) | Fora da faixa pedida: H5 está nas linhas 1039-1233 do COB-C5.md; a fatia 1234-2469 começa em H6. |
| C5-CT-04 | Vai só para Parte 3 (P20/P22/P24), 4.5/4.6 e 10.2 (quinto caminho, maquete do fornecedor). |
| C5-CT-05 | Vai só para Parte 3 (P07, P19, P21, P24). |
| C5-CT-12 | Vai só para Parte 9.6 (segredos no Acervo). |
| C5-CL-01 | Vai para Parte 3/4/5/glossário/10; DD-41 já cobre (status, 20 protegidas, 90/60/30/15, teto 100, [PARCIAL]). |
| C5-CL-03 | Vai só para Parte 4.2/5.2 (SDR × Closer, primeiro ativador). |
| C5-CL-09 | Vai só para o glossário. |
| C5-LG-04 | Vai só para Parte 3 (P34/P35/P41) e 9.6. |
| C5-LG-07 | Vai só para Parte 3 (P37/P38/P41) e 8-B. |
| C5-LG-13 | Vai só para DD-14/9.6; além disso a limpeza de 730 dias já está desligada (DD-45). |
| C5-LG-16 | Vai só para Parte 8-B (n8n). |
| C5-LG-18 | Vai só para Parte 9.6 (segredos). |
| C5-IF-02 | Vai só para Parte 9.6 (risco da VPS, regra 17). |
| C5-IF-05 | Vai só para Parte 9.6 / anexo de cobertura (KB do Lovable). |
| C5-IF-09 | Vai só para Parte 9.6 (segredos). |
| C5-IF-10 | Parte 4.15/5.7; nome de pessoa; prevalece o Bitrix ao vivo. |
| C5-ME-02 | Duplicado de C5-CT-06 (juntado na ficha do Gifts). |
| C5-ME-04 | Duplicado de C5-CT-11 (juntado na ficha do Gifts). |
| C5-ME-08 | Vai para P36/Parte 4/Parte 1; NFS-e já entra pela C5-CL-10 na ficha do Finance. |
| C5-ME-09 | Vai só para Parte 1.1. |
| C5-ME-10 | Vai só para o anexo de cobertura (cautela com a cidade da sede). |
| C5-ME-12 | Vai só para P44 e Parte 4 (hora extra sobre comissão, diaristas). |
| C5-ME-13 | Vai só para Parte 4 (Controladoria), P36, P41. |
| C5-ME-14 | Vai só para P17 (reforça RN-24). |
| C5-ME-16 | Vai só para P08. |
| C5-ME-18 | Vai só para P21–P22 e Parte 4 Compras. |
| C5-ME-19 | Vai só para P22. |
| C5-ME-20 | Duplicado de C5-LG-05 (juntado na ficha do Loggi). |
| C5-ME-21 | Vai só para Parte 10 (pendências). |
| C5-ME-22 | Vai só para o glossário. |
| C5-ME-24 | Vai só para P01–P03 e Parte 4. |
| C5-ME-25 | Vai só para Parte 9 (risco da assinatura do Lovable). |


## 5. Para outros editores (não editei: fora dos meus arquivos)

1. **`capitulos/09-ESTADO-REAL-E-PLANO.md:26`** ainda diz "Malha de eventos (Parte 7 §3), 39 eventos: … 1 [DEFEITO] …". Trocar por: 45 eventos = 1 [CONSTRUÍDO], 1 [CONSTRUÍDO, SEM TESTE], 14 [PARCIAL], 2 [DEFEITO] (4 e 35) e 27 [A CONSTRUIR].
2. **Parte 10.2:** pendências novas escritas como "decisão pendente — ver Parte 10.2", que precisam de linha lá. Agora há 37 menções nos meus capítulos (6 na Parte 2, 28 na Parte 6, 3 na Parte 7).

   Parte 2 e Parte 7:
   - provedor único de SMS (C6-D-09, C6-A-12);
   - contato da carteira de outro vendedor (C6-A-06);
   - subtipo do papel "fornecedor" (L03);
   - peso de cada medida na nota do fornecedor (C5-CT-10);
   - dono do registro de vales e empréstimos, Finance × DP (C5-ME-06);
   - quem libera fornecedor e transportadora para o vendedor (C6-A-04 × C6-D-08).

   Fichas:
   - se o admin vê as buscas do Lux de todos (C5-CL-11);
   - canal de compras públicas (C6-A-08);
   - consulta "esta empresa já tem dono?" (C6-C-02, C6-B-04);
   - critérios do ICP (C6-B-06, C6-C-16);
   - os demais itens marcados nas fichas: C1-B-09, C2-06, C2-16, C2-20, C2-27, C3-F06, C3-F11, C5-CL-05, C5-CT-01, C5-CT-11, C5-E3-03, C5-GS-11, C5-LG-03, C5-LG-11, C5-LG-15, C5-LG-17, C5-ME-04, C5-ME-11, C5-PL-01, C5-PL-12, C6-C-09, C6-C-15.

   Também ficam para a Parte 10: as do anexo do Zapp (Z-D1..Z-D10, com destaque para Z-D5, guarda das interações, e Z-D7, e-mail Zapp × Fuxico) e as já numeradas DD-48 a DD-51.
3. **Parte 10 (jurídico):** câmera no acesso aos banheiros (C1-C-19), com outro editor.
4. Os achados com destino Parte 3/4/5/8/9/glossário ficaram na fila dos mapas (seção 4) para os editores dessas partes.

## 6. Como foi feito

- Backups dos três capítulos antes da edição, no scratchpad da sessão.
- Os achados COB foram distribuídos em 5 mapas por subagentes de leitura (só leitura dos COB). Mapas: `/tmp/claude-1000/s/781601068797/scratchpad/map-1.md` a `map-5.md`.
- Inserção nas fichas por script, com log em `/tmp/claude-1000/s/781601068797/scratchpad/log-auto.txt`. As substituições manuais exigiram ocorrência única (`assert count==1`).
- A lista de "Não aplicados" dos mapas é saída de subagente: os motivos não foram reconferidos um a um no COB.
- Validação final:
  - todas as tabelas dos três capítulos com o mesmo número de colunas por linha;
  - marcas fora das 5 válidas: nenhuma;
  - padrões de segredo: nenhum.
