# COB-C3 — Cobertura do servidor: planejamento de Fast Gravações, Promo Gifts, Promo Supply, Loggi Flow e Lalamove

Leitura de 06/12/2026, somente leitura. Fonte: `\\192.168.1.200\Gestão\40 - SISTEMAS\` — pastas `01 - Ideias e Requisitos`, `02 - Planos e Análises`, `03 - APIs e Integrações` e pastas de processo (incluindo `Fast Gravações\…\Produção` e `Loggi Flow\…\Logística`) de Fast Gravações, Promo Gifts, Promo Supply, Loggi Flow e Lalamove. Fora do escopo, por ordem do brief: `90 - Código - Versões Antigas`, `Promo Supply\Compras` operacional e `Promo Gifts\Produtos` (catálogo).
Comparação com `~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` (Partes 3, 4, 6, 7 e 10), dossiês `sistemas/*.md`, anexos de ficha técnica e `validacao/V6-SERVIDOR-BITRIX.md`. Regras de 25–26/11 e DD da Parte 10 vencem documentos antigos (marcado como DIVERGÊNCIA HISTÓRICA). Nenhum sistema está em produção: falta de uso não é falha.
Cópias e textos convertidos: `~/projetos/_tmp/claude/manual/validacao/srv/C3/` (`raw/`, `txt/`, `mapa.tsv`). A leitura foi dividida em 4 partes: F (leitura direta: Fast 001–079, Loggi 094–127, Supply 275–308), C (APIs de fornecedores 309–414), D (Lalamove e transportadoras 080–093 e 128–216) e E (Promo Gifts 217–274).

## 1. Resumo

**Arquivos da fatia: 426** (documentos de planejamento ainda não citados no ECOSSISTEMA, mais as pastas 01/02/03 do Promo Supply, que entraram inteiras; 20 deles já eram citados e foram relidos atrás do que faltou).

| Situação | Qtde |
|---|---|
| Lidos integralmente | 167 |
| Lidos por estrutura/cabeçalho/varredura (manuais de software ou equipamento, auditorias de código, análises técnicas de API geradas por IA, planilhas grandes de catálogo) | 100 |
| Duplicatas exatas ou versão PDF de um .md já lido (conferidas por hash ou por comparação) | 117 |
| Vazios ou sem texto extraível (PDF imagem; os 3 BPMN de Compras foram lidos visualmente pela V6 A-17) | 14 |
| Excluídos com motivo | 28 |

Os 28 excluídos são:
- 12 instaladores de software crackeado (`Fast Gravações\…\Programas - Instaladores - Cracker`), que não são documento;
- 11 arquivos de credenciais, não abertos;
- 4 arquivos temporários do Office (`~$`);
- 1 arquivo que não existe no caminho listado (095, `Sistemas - Modelagem - Departamento - Expedição - Recebimento.xlsx`).

**Segredos:** mais de 30 documentos comuns (não os de credencial) trazem chave, token ou senha em texto aberto. São de Asia Import, SPOT, XBZ, Só Marcas, Braspress, Rodonaves, MapBox, Melhor Envio/Cloudflare e Total Express. Os caminhos estão nas tabelas da seção 3 e nas seções "Segredos" das partes C e D. Nenhum valor foi copiado. Recomenda-se rotacionar essas credenciais e tirá-las desses documentos.

**Os 5 achados mais importantes:**
1. **C3-F01 (CONTRADIÇÃO):** a gravadora LTP exige mais peças do que a regra de compra do manual (+2%, ou +3% em vidro e porcelana). Ela pede 15% a mais em sublimação, hot stamping e transfer, e 20% em decalque. O documento da LTP também traz:
   - Pantone Solid Coated obrigatório, com variação de cor de até 20%;
   - taxas de urgência: 48 h custa +50%, 24 h +100% e no mesmo dia +150%;
   - reclamação só até 30 dias da retirada.

   Falta o dono decidir se a RN-13 vale para gravadora externa.
2. **C3-C01/C02/C03 e C3-C05/C06/C07 (LACUNA):** o manual não traz as regras que cada fornecedor impõe:
   - **SPOT:** reclamação só por e-mail com fotos, em até 7 dias úteis; falta só conta acima de 1%; avaria precisa estar anotada na guia da transportadora; horários de corte às 16h e às 15h.
   - **XBZ:** a separação só começa depois do pagamento; o cancelamento só vale antes da produção; desde 23/11/2026, a retirada exige motorista cadastrado antes no portal.
   - **Limites de consulta:** 96 por dia para estoque e 22 para o resto na SPOT; 36 por CNPJ na XBZ, com bloqueio do cadastro de quem passar disso. O fluxo n8n de preços da SPOT faz 24 chamadas por dia, acima do teto.
3. **C3-D01/D02/D03 (LACUNA):**
   - **Prazos de sinistro da Total Express:** 15 dias para contestar a entrega e 90 dias para reclamar extravio, sem abater o valor da fatura do frete.
   - **Seguro:** cobre só o valor da nota que viaja com a carga, com teto de R$ 10 mil por nota. Isso reforça a DD-30.
   - **Restrições das transportadoras:** a Total Express não aceita porcelana, louça, cristal e líquido, e limita o volume a 30 kg. O P35 não confere essas restrições.
4. **C3-E-01/E-05/E-06:**
   - **Cobrança da gravação (LACUNA):** o manual não traz os multiplicadores por cor (×1,80, ×2,55, ×3,20), o mínimo de R$ 1,50 por peça nem o fotolito a +R$ 50 por cor.
   - **Margem (CONTRADIÇÃO):** o markup de 50% da Só Marcas fica abaixo da margem mínima de 2×.
   - **Módulo esquecido (LACUNA):** o módulo de histórico de estoque e preço do fornecedor existe nas migrations do Gifts e não aparece no manual. Ele cobre ruptura, curva ABC e a lista de negociação de Compras.
5. **C3-F11/F12/F15/F16 (LACUNA):**
   - **Ônibus e BlaBlaCar:** faltam os protocolos de segurança. No BlaBlaCar: videochamada, CNH e antecedentes do motorista, e pagamento 50/50 contra foto da entrega.
   - **Coleta atrasada:** quando a transportadora não coleta no prazo, a Promo leva a carga até ela.
   - **RD Bonés:** é paga por fatura mensal, exceção ao sinal e saldo do fabricado.
   - **Reposição da XBZ:** é feita por ticket, e o ressarcimento vem em crédito para compra futura.

Decisões do dono que surgem desta leitura:
- se a RN-13 vale para gravadora externa (C3-F01);
- se fornecedor pode mandar o material direto para a gravadora externa, pulando a triagem (C3-C12);
- se a Só Marcas é exceção à margem mínima (C3-E-05);
- se a Fast vai atender outras empresas de brindes (C3-F06);
- valores e limites para BlaBlaCar e ônibus (C3-F11).

## 2. Achados

Cada achado traz: ID · tipo · onde entra no manual · o que o documento diz · caminho no servidor · texto pronto para colar.

### Achados da leitura direta (Fast Gravações 001–079, Loggi Flow 094–127, Promo Supply 275–308)

Caminhos começam em `\\192.168.1.200\Gestão\40 - SISTEMAS\`. Comparação feita com `MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` (06/12/2026), dossiês e `validacao/V6-SERVIDOR-BITRIX.md`.

#### C3-F01 — CONTRADIÇÃO + LACUNA — Condições da gravadora LTP (peças a mais, cor, urgência, retirada)
- **Onde entra:** P22 (quantidade a comprar), P32b (gravação externa), RN-13; Parte 4.5/4.6 (matriz de gravadoras, l. 898); ficha Supply (cadastro da gravadora).
- **O que o documento diz:** o manual da LTP ao cliente pede **peças a mais por técnica**: 2% (silk, adesivo, DTF UV, acrílico, DTF, tampo, digital UV, laser), **15%** (sublimação, hot stamping, transfer cilíndrico/DTF/toque zero) e **20%** (decalque), mínimo de 10 peças. Reclamação só até **30 dias** da retirada. Cor: acerto de Pantone em torno de 80% (até 20% de variação aceita); sem Pantone Solid Coated, a própria LTP escolhe a cor e não aceita devolução. Urgência: 72 h normal, 48 h +50%, 24 h +100%, mesmo dia +150%. Foto para aprovação: R$ 65 (até 30 min) ou R$ 130 (até 1 h). Retirada só com status "finalizado", nome do motorista informado e pagamento antes; o material que chega precisa vir com cliente, CNPJ, descrição, quantidade e vendedor; a LTP não responde por transporte nem atraso.
- **Conflito:** o manual manda comprar +2% (+3% em vidro e porcelana) para todas as gravações. Em sublimação, hot stamping, transfer e decalque na LTP isso fica abaixo do que a gravadora exige; a perda acima de 2% (RN-13) seria cobrada de quem, se a própria gravadora avisa que perde até 15–20%?
- **Fonte:** `Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\…\Manual para o cliente - LTP.pdf`
- **Texto pronto para colar (P22/P32b):** "**Peças a mais na gravação externa:** a regra de +2% (+3% vidro/porcelana) vale para a gravação interna. Na gravação externa, vale o que a gravadora exige, se for maior — na LTP: 2% na maioria das técnicas, 15% em sublimação, hot stamping e transfer, 20% em decalque, mínimo de 10 peças. O cadastro da gravadora no Supply guarda: % de peças a mais por técnica, prazo de reclamação (LTP: 30 dias da retirada), tolerância de cor (LTP: Pantone Solid Coated obrigatório, variação de até 20%), taxas de urgência (LTP: 48 h +50%, 24 h +100%, mesmo dia +150%), custo da foto de aprovação e regras de retirada (pagamento antes, motorista informado). O Supply usa esses dados ao calcular a quantidade a comprar e o prazo. **Decisão do dono:** confirmar se a RN-13 (perda acima de 2% é do gravador) vale para gravadora externa que declara perda maior."

#### C3-F02 — LACUNA — Padrão de conformidade da gravação e "parar quando sair do padrão"
- **Onde entra:** P32 (Gravar interna); Parte 4 Gravação (Coordenador de Gravação, Líderes de setor); FICHA-TECNICA-DESIGN-FAST.
- **O que o documento diz:** a peça gravada está conforme quando **local, tamanho, cor, cobertura e profundidade do laser** são idênticos ao layout da O.S.; qualquer trabalho fora do padrão é **pausado** e o coordenador é chamado; postura "DQP" (Duvidar, Questionar, Perguntar). O coordenador acompanha a qualidade de cada estúdio para evitar erro e perda (061).
- **Fonte:** `Fast Gravações\01 - Ideias e Requisitos\…\Assuntos a serem tratados com Leandro.docx`; `…\Rotinas e Tarefas - Coordenador de Gravação.xlsx`
- **Texto pronto para colar (P32):** "**Critério de peça conforme:** local, tamanho, cor, cobertura e (no laser) profundidade iguais ao layout da O.S. Saiu do padrão → o técnico **pausa a O.S. no Fast** (motivo obrigatório) e chama o líder; só volta com a liberação registrada. Regra de postura do setor: na dúvida, perguntar antes de gravar (DQP — Duvidar, Questionar, Perguntar)."

#### C3-F03 — LACUNA — Repescagem no manuseio e "mandar faltando"
- **Onde entra:** P33/P34; Parte 4.11 Manuseio; decisão de pedido incompleto (V5-16).
- **O que o documento diz:** árvore de decisão do manuseio: a quantidade boa é suficiente? → se não, repescagem → dá para refazer no prazo? → se não, **o pedido segue com falta**. Peças não conformes vão para uma caixa separada; a peça piloto física fica separada do lote.
- **Fonte:** `Fast Gravações\…\Pipeline - Manuseio e Embalagem - Individual.xlsx` (parte já em V6 A-09).
- **Texto pronto para colar (P33):** "Se, depois da repescagem, a quantidade boa não fecha o pedido e não há como refazer no prazo, o Fast abre a pendência 'quantidade insuficiente' e o caso vai à Gestão Administrativa pela regra de pedido incompleto (P34: mandar parcial com 'faturar parcial' ou esperar). Peças reprovadas ficam em caixa identificada (contam como perda, RN-13); a peça piloto física, quando existe, fica guardada à parte."

#### C3-F04 — MELHORIA — Endereçamento do estoque de SP
- **Onde entra:** P30; Parte 4.9 Estoque e Triagem; ficha Estoki.
- **O que o documento diz:** plano de 2025 para SP: endereço = **Rua (1–2) · Módulo (1–30) · Andar (A–D)**, em 2 porta-pallets.
- **Fonte:** `Fast Gravações\…\00 - Estoque e Armazenamento - São Paulo - 2025.xlsx`
- **Texto pronto para colar (P30):** "Formato do endereço em SP (plano de 2025): Rua 1–2 · Módulo 1–30 · Andar A–D (ex.: R1-M12-C). O Estoki cadastra as posições nesse formato e a etiqueta do volume mostra o endereço."

#### C3-F05 — MELHORIA — Melhorias de embalagem previstas para 2025
- **Onde entra:** P33; Parte 4.11 Manuseio; ficha Fast (manuseio) e Estoki (insumos).
- **O que o documento diz:** balança de precisão para **contar itens pequenos por peso**; envelopes personalizados (pelo menos 5 tamanhos, plástico translúcido, com adesivo para fechar, comprados em quantidade); sacos PP adesivos; "cartão Pessoas Especiais" no kit.
- **Fonte:** `Fast Gravações\…\Melhorias - Processos - Embalar - 2025.xlsx`; `…\Envelopes Personalizados.xlsx`; `…\Tamanhos de Sacos Compros 19-09-2022.xlsx`
- **Texto pronto para colar (P33):** "Contagem de itens pequenos por peso (balança de precisão ligada ao Fast/Estoki: peso unitário do item × peso do lote). Insumos padrão do manuseio: envelopes translúcidos adesivos em 5 tamanhos e sacos PP adesivos, controlados como insumo no checklist da tarefa."

#### C3-F06 — LACUNA (decisão do dono) — Fast SP como gravadora para outras empresas
- **Onde entra:** Parte 6, ficha Fast Gravações V2; Parte 10 (nova DD).
- **O que o documento diz:** plano para a Fast atender **outras empresas de brindes** do país: meta de 20–25 clientes × R$ 5 mil = R$ 100–125 mil/mês; despesas até R$ 60 mil sobre R$ 120 mil de receita; 25% do lucro mensal dividido (5% coordenador, 20% equipe); comissão por serviço (5% aos técnicos); cliente paga na retirada; site com login para o cliente acompanhar o status.
- **Fonte:** `Fast Gravações\…\Tarefas - Fast Gravações SP.xlsx`; `…\Fast Gravações - Aquisições e Melhorias(Recuperado Automaticamente).xlsx`
- **Texto pronto para colar (ficha Fast):** "**Plano antigo, não confirmado:** a Fast pode atender outras empresas de brindes (meta de 20–25 clientes, R$ 100–125 mil/mês), com pagamento na retirada e portal para o cliente ver o status. Se o dono mantiver o plano, o Fast precisa de cadastro de cliente externo (no Singu), preço de serviço, faturamento pelo Finance e prioridade entre pedido Promo × cliente externo. A participação nos lucros (25%: 5% coordenador, 20% equipe) e a comissão por serviço (5% técnicos) vão para o DP V3 só se o dono aprovar. Situação hoje: NÃO VERIFICADO."

#### C3-F07 — LACUNA — Turnos, contagem de volumes e quadro previsto da operação SP
- **Onde entra:** Parte 4 (Gravação, Manuseio, Triagem); Parte 5 (cargos).
- **O que o documento diz:** dois turnos, **05:30–14:00 e 14:00–22:30**; contar volumes na entrada e na saída; quadro previsto: Coordenador, Silk têxtil, Laser, Tampo, Digital UV, DTF ×2, Manuseio ×2, Triagem ×1.
- **Fonte:** `Fast Gravações\…\Tarefas - Fast Gravações SP.xlsx`; `…\Fast Gravações - Aquisições e Melhorias….xlsx`
- **Texto pronto para colar (Parte 4 Gravação):** "Jornada prevista para SP (plano da mudança): 2 turnos, 05:30–14:00 e 14:00–22:30. A passagem de turno é registrada no Fast (o módulo de turnos já existe). Quadro mínimo previsto: 1 coordenador, 1 por técnica (silk têxtil, laser, tampografia, digital UV), 2 em DTF, 2 no manuseio, 1 na triagem. Se ainda vale: NÃO VERIFICADO."

#### C3-F08 — MELHORIA — Uma lista única de códigos de estúdio e máquina
- **Onde entra:** P31; ficha Fast (cadastro de máquinas).
- **O que o documento diz:** o plano de SP nomeia estúdios e máquinas como Digital 01–02, DTF T01–02/UV01, Laser F01–F05, Silk C01–C05, PA01–04, P01–03, T01–T05, Prensa Auto 01–06, Sublima, Tampo 01–04, Transfer G01–02, Mesa iluminada 01–04. Os SPAs de Gravação do Bitrix usam outros códigos.
- **Fonte:** `Fast Gravações\…\Tarefas - Fast Gravações SP.xlsx`
- **Texto pronto para colar (P31):** "O Fast é o dono do cadastro de estúdios e máquinas, com um código único por máquina; a fila por técnica/estúdio/máquina usa esse código. Antes de migrar do Bitrix, fazer a tabela de equivalência entre os códigos do plano de SP e os dos SPAs de Gravação."

#### C3-F09 — (sem achado; registro) Nomes de líderes em documentos antigos
- Os documentos 009 e 052 trazem líderes de setor diferentes do Bitrix ao vivo da Parte 5. Vale o Bitrix ao vivo (Parte 5). Não entra no manual.

#### C3-F10 — MELHORIA / DIVERGÊNCIA HISTÓRICA — Condições comerciais das gravadoras (2021) e gravadora fora da matriz
- **Onde entra:** Parte 4.6 (matriz de gravadoras, l. 898); P32b; cadastro da gravadora no Supply/Singu.
- **O que o documento diz:** tabelas de 2021: **JP Gravações** — cor extra ou frente e verso +100%, layout R$ 10; **Marques Gravações** — fotolito e clichê sem custo, cliente leva caixa e fita, NF por e-mail; **Oficina Criação** — faturamento mínimo de R$ 110–200 por serviço, fotolito/tela R$ 27 por cor, clichê R$ 20. A Oficina Criação não está na matriz do manual.
- **Fonte:** `Fast Gravações\…\tabela 2021 atualizada.pdf`, `…\tabela 2021.pdf`, `…\Tabela Oficina Criação 2021 - Janeiro.pdf`
- **Texto pronto para colar (4.6):** "O cadastro de cada gravadora guarda as condições comerciais que mudam o custo: faturamento mínimo por serviço, custo de fotolito/tela/clichê por cor, acréscimo por cor extra ou frente e verso, custo de layout, quem fornece caixa e fita. Valores de 2021 (JP, Marques, Oficina Criação) são só referência; a Oficina Criação aparece nos arquivos de 2021 e não está na matriz atual — confirmar se ainda é usada."

#### C3-F11 — LACUNA — Protocolos de segurança para BlaBlaCar e ônibus
- **Onde entra:** P35/P38; Parte 4.10 Logística (modais do desenho do dono); ficha Loggi.
- **O que o documento diz:** **BlaBlaCar:** videochamada com o motorista, conferência da CNH, consulta de antecedentes criminais e situação financeira; pagamento **50% na entrega da carga ao motorista e 50% depois da foto de entrega**. **Ônibus:** gratificação a quem carrega, acompanha e descarrega o bagageiro; foto em cada etapa; táxi ou motoboy local na ponta final; depois, pós-venda.
- **Fonte:** `Loggi Flow\01 - Ideias e Requisitos\…\Pipeline - Logística  - Cliente - BlablaCar.xlsx`; `…\Pipeline - Logística - Cliente - Ônibus.xlsx`
- **Texto pronto para colar (P35):** "**Envio por BlaBlaCar:** só com motorista validado (videochamada, CNH, antecedentes criminais e situação financeira, registrados no Loggi); paga-se 50% ao entregar a carga e 50% depois da foto da entrega. **Envio por ônibus:** foto em cada etapa (embarque, chegada, retirada); a pessoa que carrega e descarrega o bagageiro pode receber gratificação; a ponta final é feita por táxi ou motoboy local; ao final, pós-venda normal (P42). Valor da gratificação e limite de valor de carga nesses modais: decisão do dono (pendente)."

#### C3-F12 — LACUNA — Prazo de coleta da transportadora, auditoria de frete e avisos por etapa
- **Onde entra:** P35/P37/P41; Parte 4.10 Logística.
- **O que o documento diz:** cada coleta tem tarefa com **alerta de prazo máximo de coleta**; se a transportadora não coletar, **a Promo leva a carga até a transportadora**. Para auditar o frete, registrar nº da cotação, quem cotou, valor e prazo. Avisos por Bitrix/e-mail/SMS/WhatsApp ao vendedor, ao cliente (futuro) e ao diretor em cada etapa. Card de logística com até 3 trechos, cada um com NF, registro de ocorrências, "status analítico" e "status geral".
- **Fonte:** `Loggi Flow\01 - Ideias e Requisitos\…\01 - Pipeline - Log - Cliente - Transport - 01.xlsx`, `…\02 - … - Transport - 02.xlsx`, `…\00 - Card - Logística - Cliente.xlsx`
- **Texto pronto para colar (P37):** "Coleta agendada com a transportadora tem prazo máximo; passou do prazo sem coleta → alerta no Loggi ao Coordenador de Logística, que cobra a transportadora ou decide levar a carga até a filial dela (Lalamove). Toda cotação escolhida guarda nº da cotação, quem cotou, valor e prazo — é a base da conferência da fatura (P41)."

#### C3-F13 — (sem achado) Pipelines de Expedição Recebimento/Saída e pendências de transporte
- Pendências (extravio, ônibus não descarregou, filial errada, local errado, SEFAZ, atraso, parado em filial) e recebimento (avaria de transporte, volumes não batem, foto ao mandar à triagem) já estão no P28/P38. NF de transporte com valor 1/4 já está na DD-30.

#### C3-F14 — MELHORIA — Cuidados na corrida interna de Compras (Lalamove) e na coleta externa
- **Onde entra:** P25/P27; Parte 4.10; ficha Lalamove.
- **O que o documento diz:** antes da coleta, **informar ao remetente os dados do motorista** (foto, nome) e o que será coletado; registrar **quem liberou** o material; **foto da CNH** do motorista na entrega do material; **monitorar** o motorista de aplicativo (se não priorizar a corrida, perde-se prazo); conferir número de corridas e nota do motorista; ao fim, confirmar volumes com o destinatário (protocolo LOG03). Na coleta por transportadora, **confirmar com o fornecedor que a transportadora realmente coletou**. Pendências padrão: volumes não batem, destinatário diz que não recebeu, motorista não entregou.
- **Fonte:** `Promo Supply\01 - Ideias e Requisitos\…\Pipeline - Logística Interna - Lalamove.xlsx`; `Promo Supply\02 - Planos e Análises\WorkFlow - Compras.xlsx`
- **Texto pronto para colar (P27):** "Na corrida Lalamove: o Lalamove V2 envia ao remetente o nome e a foto do motorista e a lista de volumes; quem entrega o material registra seu nome e a foto da CNH do motorista; se o motorista não sai para a coleta no tempo esperado, alerta para trocar. Na coleta por transportadora, o comprador confirma com o fornecedor que a coleta aconteceu antes de marcar 'em transporte'."

#### C3-F15 — LACUNA — Exceção RD Bonés no pagamento de fabricado
- **Onde entra:** RN-21 / P23–P24 (pagamento do fabricado); Parte 10 (CONFLITO do saldo já registrado).
- **O que o documento diz:** fabricado paga 50% no fechamento e 50% no fim da fabricação, com aprovação do Gestor Administrativo; **exceção: RD Bonés, fabricante padrão de bonés, é paga por planilha mensal**. Importado: pagamento integral antes, comprovante por e-mail e no grupo de comprovantes.
- **Fonte:** `Promo Supply\01 - Ideias e Requisitos\Processo - Compras\processos_compras.pdf` (2024) e `DOCUMENTACAO_PROCESSOS_COMPRAS.md` (2025). O dossiê Supply cita a exceção; o manual não.
- **Texto pronto para colar (RN-21):** "Exceção: fornecedor com acordo de faturamento mensal (hoje, RD Bonés) não segue sinal/saldo por pedido; o Supply marca o fornecedor como 'faturamento mensal' e o Finance paga pela fatura do mês, conferida contra os pedidos e a triagem."

#### C3-F16 — LACUNA — Reposição e retrabalho com fornecedor e gravadora (XBZ: ticket e crédito)
- **Onde entra:** P29/P43; Parte 4.6 Compras; ficha Supply.
- **O que o documento diz:** **sem gravação** (falta ou defeito): pedir reposição; na **XBZ**, por e-mail → ticket automático → etiqueta com empresa, material, quantidade a trocar, nº do pedido e nº do ticket → logística leva da Expedição ao fornecedor; **o ressarcimento da XBZ é crédito para compras futuras**. **Já gravado:** a gravadora refaz (retrabalho) sem ressarcimento financeiro; Compras aprova o retrabalho; Expedição separa a quantidade.
- **Fonte:** `Promo Supply\01 - Ideias e Requisitos\Processo - Compras\DOCUMENTACAO_PROCESSOS_COMPRAS.md` (processos 3 e 4); `processos_compras.pdf`
- **Texto pronto para colar (P43):** "Reposição de fornecedor: a OCF (RN-34) leva o nº do ticket do fornecedor quando ele existir (XBZ: ticket automático por e-mail; a etiqueta do volume devolvido leva empresa, material, quantidade, nº do pedido e nº do ticket). **Crédito do fornecedor** (XBZ ressarce em crédito para compra futura) vira um saldo a usar no Supply e no Finance, nunca dinheiro esquecido. Defeito de gravação: retrabalho pela gravadora, ida e volta com romaneio (P32b)."

#### C3-F17 — MELHORIA — Conteúdo do cronograma diário do manuseio
- **Onde entra:** P33 (o "cronograma do dia vem de Compras", V5-26); ficha Supply/Fast.
- **O que o documento diz:** feito por Compras **no fim do expediente, para o dia seguinte**; evento = **URGENTE**; os demais por necessidade do cliente, data e destino da entrega, quantidade e problemas do pedido. Três listas: **a despachar**, **a revisar** e **prontos aguardando despacho** (com previsão de entrega); campos: data, prioridade, cliente, material, quantidade vendida e comprada. Era impresso em 5 cópias (Compras, Logística, Financeiro, Gestão Goiás e Gestão do Manuseio SP).
- **Fonte:** `Promo Supply\01 - Ideias e Requisitos\Processo - Compras\DOCUMENTACAO_PROCESSOS_COMPRAS.md` (processo 5); `Promo Supply\02 - Planos e Análises\Portal_Promo_Doc_BPMN.pdf` (2023, §5)
- **Texto pronto para colar (P33):** "O cronograma do dia seguinte fecha no fim do expediente: Compras ordena (evento primeiro; depois data, destino, quantidade e problemas) e o Fast mostra em três listas — a despachar, a revisar, prontos aguardando despacho com previsão. Vendedor, Logística, Financeiro e a gestão de Goiás e de SP veem o mesmo cronograma no sistema (a cópia impressa de 2024 sai de uso)."

#### C3-F18 — MELHORIA — Importadoras principais e secundárias e canal de pedido
- **Onde entra:** Parte 4.6 Compras; P21–P22; Singu (papel fornecedor).
- **O que o documento diz:** principais: XBZ e Asia Import (pedido por e-mail), SPOT (pelo site); secundárias (WhatsApp/ligação): ASA Comércio, Estrela América do Sul, Esonic, JudyBazar, MM Promocional, Nossos Brindes, Samanta Import. Indisponível → vendedor negocia troca com o cliente; sem troca, a compra termina.
- **Fonte:** `Promo Supply\01 - Ideias e Requisitos\Processo - Compras\processos_compras.pdf`
- **Texto pronto para colar (4.6):** "Cada fornecedor no Singu tem prioridade (principal/secundário) e canal de pedido (API, site, e-mail, WhatsApp). Produto indisponível no principal → o Supply sugere o secundário; indisponível em todos → aviso ao vendedor para negociar a troca com o cliente (alteração do pedido no Champions)."

#### C3-F19 — MELHORIA — Conferência do gravado e especificação de manuseio por material (BPMN 2023)
- **Onde entra:** P32b (volta da gravação), P33; FICHAS-POR-TECNICA.
- **O que o documento diz:** na volta da gravação, contagem **menor que a quantidade vendida** ou **maior que a comprada** → tarefa pendente para investigar. Cada material tem especificação de manuseio (ex.: "50 canetas por embalagem").
- **Fonte:** `Promo Supply\02 - Planos e Análises\Portal_Promo_Doc_BPMN.pdf` (25/10/2023, §8.4 e §9.6)
- **Texto pronto para colar (P32b):** "Contagem na volta da gravação: abaixo da quantidade vendida ou acima da comprada → ocorrência automática para investigar. A O.S. leva a instrução de manuseio do item (ex.: unidades por embalagem), que o Fast mostra na tarefa de embalagem."

#### C3-F20 — DIVERGÊNCIA HISTÓRICA — Regras genéricas do monorepo abandonado: não usar
- **Onde entra:** Parte 10 (aviso); nenhuma parte operacional.
- **O que o documento diz:** as auditorias do "unified-business-suite" listam regras que nenhum dono definiu: frete grátis acima de R$ 500, entrega expressa +R$ 50, aprovação do CEO acima de R$ 100 mil, mínimo de 3 cotações, devolução até 7 dias, desconto máximo 30/15/5% por perfil, pedido mínimo R$ 100, comissão só com recebimento.
- **Fonte:** `Promo Supply\02 - Planos e Análises\FUNCIONALIDADES_COMPLETAS_UNIFIED_BUSINESS_SUITE.md` (seção de validações)
- **Texto pronto para colar (Parte 10):** "Os documentos do monorepo abandonado 'unified-business-suite' trazem regras de exemplo (frete grátis > R$ 500, CEO > R$ 100 mil, 3 cotações, devolução 7 dias, descontos 30/15/5%). **Não são regras da Promo** e não devem ser copiadas para nenhum sistema; valem RN, DD e plano-D."

#### C3-F21 — DIVERGÊNCIA (fora do foco) — Documentos do Zapp arquivados na pasta do Loggi
- **Onde entra:** ficha Zapp (para quem cobre o Zapp); organização do servidor.
- **O que o documento diz:** 7 dos 9 documentos de `Loggi Flow\01 - Ideias e Requisitos\Funcionalidades` são do Zapp (API, componentes, CRUD, banco, BPMN, integrações, especificação V2), com metas de atendimento: 1ª resposta em 5 min (2 min urgente), resolução em 2 h (30 min urgente), 24 h → aguardando cliente, fechamento automático em 7 dias.
- **Fonte:** `Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\FLUXOS-PROCESSO-BPMN.md`, `ZAPP-ESPECIFICACAO-TECNICA-COMPLETA-V2.md` e demais
- **Texto pronto para colar (ficha Zapp, se confirmado):** "Metas de atendimento propostas em documento antigo (1ª resposta 5 min; resolução 2 h; fechamento automático em 7 dias) não são regra do dono; conferir com o modelo de atendimento rápido antes de usar."

#### C3-F22 — CONTRADIÇÃO (código NÃO VERIFICADO) — Pesos da escolha de transportadora
- **Onde entra:** P35; Parte 4.10 (homologação V5-24); ficha Loggi.
- **O que o documento diz:** auditoria do código do Loggi (15/03/2026): a escolha automática de transportadora pontua **preço 40%, prazo 30%, desempenho 20%, cobertura 10%**. O manual usa para homologação pontualidade 30%, conservação 25%, preço 20%, cobertura 15%, rastreio 10%.
- **Fonte:** `Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\AUDITORIA-PROFUNDA-LOGGI-FLOW.md`
- **Texto pronto para colar (P35):** "São duas notas diferentes: a **homologação** da transportadora (V5-24) e a **escolha por envio** (preço/prazo/desempenho/cobertura). O dono confirma os pesos da escolha por envio; o desempenho dela deve vir da nota de homologação. Pesos no código atual: NÃO VERIFICADO."

### Parte C — APIs e condições dos fornecedores (Promo Supply `03 - APIs e Integrações`)


Fatia: 106 arquivos de `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\03 - APIs e Integrações` (Asia Import, Spot/Stricker, Só Marcas, XBZ, União/Pontual, Direct Data, Produtos-Bitrix24) mais o `LEIA-ME.txt` do Promo Supply.
Abaixo, `…\03` = `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\03 - APIs e Integrações`.
Comparação feita por busca no manual (`MANUAL-ECOSSISTEMA-PROMO-BRINDES.md`, P20–P29, P43, §3.9, §3.10, §4.6, ficha do Promo Supply V2, Parte 7) e nos dossiês `sistemas/Promo_Supply_V2.md` e `sistemas/Promo_Gifts_V4.md`.
Resultado geral: o manual descreve **o que a Promo faz** em Compras, mas não traz **as regras que cada fornecedor impõe** (prazo, corte, frete, pagamento, reclamação, status, limite de chamadas). Os três PDFs da SPOT e os guias oficiais da SPOT e da XBZ preenchem essa lacuna.

#### C3-C01 · LACUNA · Reclamação e devolução na SPOT: 7 dias úteis, por escrito, com fotos
- **Onde entra:** P28 (recebimento), P29 (triagem), P43 (ocorrências); §4.6 Compras e §4.8 Estoque/Triagem; RN-34 (OCF) e RN-13.
- **O que o documento diz** (`…\03\00 - API - Fornecedores\API - Spot\spot_condicoes_condicoesgeraisvenda2024_25_21365379666e95b1e146d7.pdf`, item D):
  - A SPOT só aceita reclamação por escrito, por e-mail ao comercial, com fotos da caixa e do produto.
  - Só vale para pedido incompleto (diferença acima de 1% da quantidade faturada), errado ou com defeito, e dentro de **7 dias úteis do recebimento**. Depois disso, o pedido fica aceito.
  - A devolução precisa ser validada pelo SAC no mesmo prazo, na embalagem original.
  - Avaria no transporte só é aceita se estiver **anotada na guia de entrega da transportadora** no ato do recebimento.
  - A SPOT não aceita reclamação de produto já manipulado ou personalizado por outra empresa. O cliente tem de inspecionar a mercadoria antes de personalizar.
  - A falta é reposta pelo mesmo tipo de transporte (sem expresso). A devolução parcial reprecifica o pedido pela quantidade final.
  - Devolução por erro do cliente: paga frete de ida e volta mais R$ 10 por caixa, limitado a R$ 150.
- **Texto pronto para colar (P28/P29/P43):** "Fornecedores têm prazo para aceitar reclamação. Na SPOT, a reclamação (falta acima de 1%, item errado ou defeito) precisa ir por e-mail, com fotos da caixa e do produto, em até 7 dias úteis do recebimento; depois disso, o pedido conta como aceito. Avaria de transporte só vale se a Expedição de entrada anotar na guia da transportadora na hora de receber. Por isso a triagem do material SPOT precisa terminar antes desse prazo, e sempre antes da gravação (a SPOT não aceita reclamação de peça personalizada por terceiros)."

#### C3-C02 · LACUNA · Prazos da SPOT: corte das 16h, gravação 48h com corte das 15h e tabela por técnica × quantidade
- **Onde entra:** §3.10 (linha do tempo), P07 (prazo prometido ao cliente), P22 e P24; ficha do Promo Supply V2.
- **O que o documento diz** (`…\API - Spot\spot_condicoes_comerciais2025_26_62715373968c97c5156215.pdf` e `…\API - Spot\spot_prazos_personalizacoes2025_26_107033821468c97de0191b6.pdf`; `…\spot_condicoes_condicoesgeraisvenda2024_25_….pdf` item F.5):
  - **Produto sem gravação**, depois que o financeiro da SPOT valida o pedido: entrega no dia útil seguinte na Grande SP, para pedidos feitos no site **até as 16h**. Para outras regiões, consultar o comercial.
  - **Gravação expressa de 48h:** precisa ser pedida no ato da compra, com pedido no site **até as 15h**.
  - **Contagem do prazo de gravação:** começa no 1º dia útil depois do pedido, se não houver pendência de arquivo ou informação, e **depois da aprovação da arte**. Não inclui o transporte.
  - **Tabela por técnica e quantidade.** Tampografia, serigrafia, serigrafia têxtil, transfer, laser, sublimação, UV digital, silk circular, adesivo, hot stamping e sublimação localizada vão de 48h (até 500 peças) até 10 dias; acima de ~10 mil peças, sob consulta. Laser circular, UV circular, sublimação (squeeze, copo, vidro, camiseta total) e transfer para bola têm faixas próprias, de 48h a 10 dias. Peças delicadas têm tabela à parte, de 3 a 11 dias.
  - As Condições Gerais dizem que o prazo de 3 a 5 dias úteis depois da aprovação do layout é **estimado e não vinculativo**.
- **Texto pronto para colar (§3.10):** "O prazo do fornecedor depende do horário do pedido. Na SPOT, o produto liso pedido no site até 16h e liberado pelo financeiro dela sai no dia útil seguinte (Grande SP). A gravação feita pela SPOT conta a partir da aprovação da arte: 48h só se pedida na compra e até 15h; nas demais quantidades vai de 3 a 10 dias por técnica, mais o transporte. O Supply deve guardar a tabela de prazos de cada fornecedor e a hora de corte, para o vendedor não prometer prazo que o fornecedor não cumpre."

#### C3-C03 · LACUNA · Condições comerciais da SPOT: sem pedido mínimo, frete, link de pagamento e "paga quem pediu"
- **Onde entra:** P22, P23 (pagamento), P25/P26 (coleta × entrega pelo fornecedor); DD-17 (3 empresas do grupo); §4.6 e §4.10 Contas a Pagar.
- **O que o documento diz** (`…\API - Spot\spot_condicoes_comerciais2025_26_….pdf`, "Comercialização", "Frete", "Pagamentos"; `…\spot_condicoes_condicoesgeraisvenda2024_25_….pdf`, itens A e E):
  - **Pedido mínimo:** não há. O revendedor tem 45% de desconto sobre a tabela de preço sugerido, sem gravação.
  - **Frete na Grande SP:** grátis acima de R$ 500; até R$ 500, custa R$ 70, destacado na nota.
  - **Frete nas demais regiões:** grátis acima de R$ 1.000, conforme o comercial. Na Grande SP, a SPOT também entrega na transportadora escolhida pelo cliente.
  - **Pagamento:** por link da plataforma **VINDI**, em PIX ou cartão (acima de R$ 50). O cliente indica a modalidade nas observações do pedido. Acima de R$ 1.500, cartão em até 3x sem juros.
  - **Quem paga:** **o pagamento tem de sair da conta corrente da empresa que fez o pedido**, nunca de outra empresa nem de pessoa física.
  - **Pagamento antecipado:** a SPOT pode exigi-lo em pedido personalizado. Linha de crédito só com análise financeira da SPOT.
  - **Reserva de estoque:** não há. O estoque só fica bloqueado com o pedido cadastrado e faturado.
  - **Cadastro:** a SPOT exige contrato social, certidão simplificada da junta, cartão CNPJ e ficha cadastral.
  - **Uso dos produtos:** só para fins promocionais, nunca para venda ao consumidor.
- **Texto pronto para colar (P23):** "Alguns fornecedores só aceitam pagamento da mesma empresa que fez o pedido (SPOT: PIX ou cartão por link VINDI, saindo da conta da empresa compradora). Como a Promo tem 3 empresas no grupo (DD-17), o Supply registra em qual empresa o pedido foi feito e o Finance paga com a conta dessa mesma empresa. Na SPOT, pedido acima de R$ 500 (Grande SP) ou de R$ 1.000 (outras regiões) tem frete grátis; abaixo disso, comparar o frete dela com a coleta pelo Lalamove."

#### C3-C04 · LACUNA (com CONTRADIÇÃO entre documentos) · Como ler o status do pedido na SPOT
- **Onde entra:** P24 (acompanhar no fornecedor); §4.6 kanban 2226, "Status no fornecedor"; ficha do Promo Supply V2 (o campo `spot_pedidos.status` é texto livre, com exemplo 'Submetida').
- **O que os documentos dizem:**
  - **Manual oficial do webservice** (`…\API - Spot\2026\webservice_spot.pdf`, pp. 39–45 e glossário) — 8 status: `WAITING_ART_WORK` (aguarda a arte), `PENDING_MOCKUP_APPROVAL` (maquete à espera de aprovação), `PROCESSING`, `WAITING_STOCK` (aguarda reposição), `PROCESSED`, `INVOICED`, `SHIPPED` (com link de rastreio) e `CANCELED`.
    - Pedido com linha de impressão **reserva o estoque por até 15 dias** à espera da arte.
    - Com "arte depois" (`WaitArtwork`), a arte segue depois por outro canal.
    - O pedido pode ser cancelado pela API (`CancelOrderV1`, com motivo).
  - **Portal da SPOT** (`…\Spot - Api\Turbo Master - 02\SPOT_addendum_v6.md`, §5) — 10 status em português: Submetida, Em processamento, Processada, Aguardando Pagamento, Pago, Pendência Layout, Em Separação, Em Produção, Expedida, Anulada.
  - **API v2.1 verificada em 03/03/2026** (`…\Spot - Api\API_SPOT_STRICKER_v2_1.md`) — confirma os 8 status e diz que a arte deve ser enviada em até 15 dias úteis; acrescenta aprovar/reprovar maquete pela API.
  - **CONTRADIÇÃO:** `…\API - Spot\API - CLAUDE - SPOT\API_REFERENCE.md` e `API_STRICKER_DOCUMENTACAO_COMPLETA.md` listam outros status (VALIDATING, ARC, WORK, STOPPED, CANCEL, RFD), que não existem no manual oficial brasileiro. Provavelmente vieram da API europeia da Stricker. Não usar.
- **Texto pronto para colar (P24):** "O Supply traduz o status do fornecedor para o kanban de Compras. Na SPOT, pela API: aguardando arte → maquete para aprovar → em produção / aguardando estoque → processado → faturado → expedido (com rastreio) ou cancelado; no portal, os nomes são Submetida, Em processamento, Processada, Aguardando Pagamento, Pago, Pendência Layout, Em Separação, Em Produção, Expedida e Anulada. Pedido com gravação segura o estoque por até 15 dias esperando a arte; passou disso, o estoque volta a ficar livre."

#### C3-C05 · LACUNA · Status e regras da XBZ: a separação só começa depois do pagamento; o cancelamento só antes da produção
- **Onde entra:** P22–P25; §3.10 (o pagamento à XBZ fica no caminho crítico do prazo); §4.6; ficha do Promo Supply V2 (espelho dos 217 pedidos).
- **O que o documento diz** (`…\API - XBZ\XBZ_API__GuiaIntegracao__V001 (1).pdf`, guia oficial de 01/08/2025; detalhado em `…\Xbz - Api\Minha Xbz - Ruiz - Api - Turbo\ANALISE_DEFINITIVA_API_XBZ_v5.md`):
  - **14 status logísticos.** Destaques:
    - "Aguardando aprovação do setor de vendas";
    - "Aguardando pagamento para iniciar a separação";
    - "Em processo de separação";
    - "Pronto e aguardando pagamento para liberar retirada";
    - "Pronto e disponível para retirada" (balcão ou showroom);
    - "Preparando pedidos para gravação [empresa]";
    - "Aguardando pagamento para preparar saída";
    - "Pronto e aguardando outro pedido da coleta";
    - "Aguardando transportadora";
    - "Retirado/enviado/finalizado";
    - "Pedido cancelado".
  - O pedido indica se **a separação só começa com o pagamento** (`iniciaSeparacaoMediantePagamento`; na amostra de 21/11/2026, `impedirSeparacaoPedidoSemPagamento` estava ligado).
  - **Cancelamento remoto** só enquanto o pedido não entrou em produção.
  - **Formas de entrega:** retirada no balcão (Cambuci, 99,6% dos pedidos), showroom, transportadora indicada pelo cliente ou **envio direto a uma empresa de gravação**.
  - **Formas de pagamento:** dinheiro, PIX/transferência/depósito, cartão de crédito e de débito. Crédito em boleto só com limite aprovado (hoje R$ 0).
  - **Quantidade:** cada produto tem venda mínima (10 peças em 55% do catálogo) e múltiplo de venda.
- **Texto pronto para colar (P23/P24):** "Na XBZ, a separação só começa depois do pagamento. Cada hora de atraso no pagamento soma no prazo do cliente, então o pedido de pagamento da XBZ entra como urgente no Finance. O Supply lê o status da XBZ e o traduz para o kanban: aguardando pagamento, em separação, pronto para retirada, aguardando transportadora, finalizado ou cancelado. O pedido só pode ser cancelado enquanto a XBZ não começou a separar."

#### C3-C06 · LACUNA · XBZ: retirada por terceiros exige motorista cadastrado antes (desde 23/11/2026)
- **Onde entra:** P25 (liberar para coleta), P26/P27 (Loggi/Lalamove), ficha do Lalamove V2; §3.10 ("XBZ Cambuci via Lalamove no mesmo dia").
- **O que o documento diz** (`…\Xbz - Api\XBZ_API_NOVIDADES_E_MELHORIAS_2026-11.md`, §3.6; histórico em `…\ANALISE_DEFINITIVA_API_XBZ_v5.md`, §5.4):
  - De 23/04/2026 até 23/11/2026, a retirada por motorista de aplicativo, motoboy ou transportadora exigia um token de 5 dígitos, válido por 10 minutos.
  - **A partir de 23/11/2026**, o cliente cadastra o portador no portal da XBZ **antes** da retirada (nome, RG, CPF e placa).
  - Só existe **1 portador ativo por cliente**: cadastrar um novo revoga o anterior.
  - Sem portador cadastrado, a retirada não acontece. O documento lembra que CPF e RG são dado pessoal e não devem ser guardados fora da XBZ sem cifra.
- **Texto pronto para colar (P25):** "Para retirar na XBZ (Cambuci) com Lalamove, motoboy ou transportadora, o motorista precisa estar cadastrado como portador no portal da XBZ antes da chegada (nome, RG, CPF e placa), e só vale um portador por vez. Ao chamar a corrida, o Loggi/Lalamove devolve os dados do motorista e o Supply faz o cadastro na XBZ; sem isso a coleta volta vazia. Esses dados pessoais não ficam guardados fora da XBZ."

#### C3-C07 · LACUNA (com possível causa de falha) · Limites diários de chamadas aos fornecedores
- **Onde entra:** Parte 7 (integrações externas, linhas da SPOT e da XBZ); Parte 13, retrato do n8n (manual linhas 4570–4572: "preços SPOT de hora em hora" e `SPOT - ATUALIZAÇÃO PREÇOS` com 2 erros em 06/12); fichas do Gifts e do Supply.
- **O que os documentos dizem:**
  - **SPOT** (`…\API - Spot\2026\webservice_spot.pdf`, p. 18 e p. 38; confirmado em `…\Spot - Api\API_SPOT_STRICKER_v2_1.md`, "Limites diários"):
    - autenticação e pedidos: sem limite;
    - estoque: **96 consultas por dia**;
    - demais métodos (produtos, preços, personalização, cores): **22 por dia**;
    - a sessão vale até 24h;
    - o erro 14 significa "máximo de solicitações por dia atingido".
  - **XBZ** (`…\API - XBZ\ANALISE_EXAUSTIVA_API_XBZ_v3.md`; `…\ANALISE_DEFINITIVA_API_XBZ_v5.md`; `…\XBZ_API_NOVIDADES_E_MELHORIAS_2026-11.md`):
    - **36 consultas por dia por CNPJ** na API de clientes;
    - quem passa disso tem o cadastro **bloqueado temporariamente** ("seu cadastro está temporariamente bloqueado por excesso de requisições");
    - houve um bloqueio em março de 2026.
  - **Asia Import:** não há limite documentado; a análise recomenda 1 consulta por segundo.
  - **Possível falha:** um fluxo de preços da SPOT que roda de hora em hora faz 24 chamadas por dia, acima do teto de 22. Se essa é a causa dos erros de 06/12 está **NÃO VERIFICADO**.
- **Texto pronto para colar (Parte 7):** "Fornecedores limitam as consultas automáticas por dia: SPOT, 96 de estoque e 22 dos demais dados (pedidos sem limite); XBZ, 36 por CNPJ, e quem passa disso tem o cadastro bloqueado temporariamente (o que impede comprar pela API). O catálogo é atualizado no máximo uma vez por dia e o estoque em intervalos que caibam no teto; pedidos e status têm prioridade sobre o catálogo."

#### C3-C08 · LACUNA / MELHORIA · Como cada fornecedor recebe o pedido (API × portal × vendedor)
- **Onde entra:** P22 (o texto atual diz "pedido automático por API (XBZ, SPOT) ou semiautomático por e-mail/WhatsApp"); Parte 7, linha "Promo Supply V2 | Asia Import, Só Marcas | Compras | [A CONSTRUIR]"; dossiê Supply ("XBZ e Asia por e-mail, SPOT pelo site").
- **O que os documentos dizem:**
  - **SPOT:** pedido pelo site (Condições Gerais, B.2: "todos os pedidos devem ser feitos diretamente pelo site") ou pelo webservice: `OrderV1` cria o pedido, `ServiceOrderV1` manda a arte e `CancelOrderV1` cancela (`…\webservice_spot.pdf`, cap. 6–11).
  - **XBZ:** pelo portal ou pela API (`PedidoEnviar`, que exige tipo de entrega e forma de pagamento; `PedidoCancelar`) (`…\XBZ_API__GuiaIntegracao__V001 (1).pdf`).
  - **Asia Import:** **a API é só catálogo e não cria pedido.** O Compras entra no site e faz o pedido à mão (`…\API - Asia Import\…\PLANO_INTEGRACAO_ASIA_IMPORT.md`, "Como compramos hoje"; `…\ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA.docx`, §5.1). Isso diverge do dossiê, que diz "por e-mail".
  - **Só Marcas:** a API é só leitura (`…\Só Marcas - Api\…\INTEGRACAO_API_SO_MARCAS_ESPECIFICACAO_TECNICA.md`). O pedido sai pelo vendedor ou pelo portal de revenda.
  - **Acesso automático aos portais:** a SPOT bloqueia a conta com acesso simultâneo de países diferentes (`…\Turbo Master - 02\spotgifts_analise_cirurgica.md`). Por isso foram criadas extensões que copiam a sessão do navegador de quem já está logado, em vez de login-robô: `…\Spot - Api\Spot - MCP - V3\spot-extension\…\COMO-INSTALAR.md`, `…\Só Marcas - Api\sm-session-sync-v2\COMO-INSTALAR.md` e `…\Asia Import - Api\asia-import-extension\…\COMO-INSTALAR.md`.
- **Texto pronto para colar (P22):** "Canal de pedido por fornecedor: XBZ e SPOT aceitam pedido e cancelamento pela API (ou pelo portal); Asia Import e Só Marcas não recebem pedido pela API (a API delas é só catálogo), e o Comprador faz o pedido no portal ou com o vendedor do fornecedor, registrando no Supply o número do pedido. O acesso automático aos portais usa a sessão de quem já está logado, nunca login-robô, porque a SPOT bloqueia a conta por acesso de lugares diferentes."

#### C3-C09 · MELHORIA · Quando a SPOT grava: tolerância de 3%, Pantone sem garantia e prova física paga
- **Onde entra:** P20 (O.S.), P21 (quantidade a comprar +2%/+3%), P24 (peça piloto, RN-12), §3.9 "Gravação perdeu peças" (RN-13).
- **O que o documento diz** (`…\API - Spot\spot_condicoes_condicoesgeraisvenda2024_25_….pdf`, item F):
  - A quantidade personalizada pode variar **3%** em relação ao pedido.
  - A cor Pantone não é garantida, sobretudo em superfície que não seja branca.
  - A prova física é cobrada: o preço da personalização mais o do produto.
  - O logo deve ir em vetor editável (PDF); se não for, a SPOT cobra a preparação.
  - O layout vai junto com o pedido pelo site.
- **Texto pronto para colar (P21/P24):** "Quando a gravação é feita pelo próprio fornecedor, valem as regras dele: na SPOT a entrega pode vir até 3% menor que o pedido, a cor Pantone não é garantida e a peça piloto (prova física) é cobrada (produto + gravação). Nesses casos o Compras compra com folga de 3% (não 2%) e avisa o vendedor antes de prometer cor exata ou peça piloto sem custo."

#### C3-C10 · LACUNA · Só Marcas: o preço da API só vale depois do orçamento formal
- **Onde entra:** P07 (orçamento no Gifts com catálogo multi-fornecedor) e P21 (cotação de Compras).
- **O que o documento diz** (`…\00 - API - Fornecedores\API - Só Marcas\Especificação de API atualizada 2024.pdf`, v1.0.2 de 03/09/2024; `…\Só Marcas - Api\…\BACKUP_CONVERSA_API_SO_MARCAS_2025-11-30.md`):
  - **Os preços da API são informativos e só valem depois de um orçamento formal com os vendedores da Só Marcas.**
  - Cada produto vem com a gravação indicada (ex.: "Uma gravação em Silk-Screen", "Uma gravação a Laser").
  - Há 4 preços: com e sem gravação, com e sem impostos, calculados pela UF da revenda.
  - Os dados são atualizados **duas vezes ao dia**.
  - Há uma quantidade mínima sugerida, de 3 a 100 peças.
- **Texto pronto para colar (P07/P21):** "Preço de fornecedor lido do catálogo nem sempre é preço firme: na Só Marcas ele é só referência (atualizado 2 vezes ao dia) e só vale depois do orçamento formal com o vendedor dela. Item Só Marcas no orçamento leva o aviso 'preço a confirmar', e o Compras confirma o valor antes da formalização."

#### C3-C11 · LACUNA · Asia Import: previsão de reposição e faturamento por SP ou SC
- **Onde entra:** P07 (prazo quando falta estoque), P25/P26 (onde coletar), P36/fiscal (ICMS da entrada).
- **O que o documento diz** (`…\API - Asia Import\…\DOC - ORIGINAL - ASIA IMPORT\Manual de Integração com a API da Asia Import.pdf`, versão 2025-05-21; `…\ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA.docx`, §4.2):
  - Cada variação traz `previsao_entrega` (datas previstas de reposição) e a quantidade em estoque.
  - Cada produto traz a origem de faturamento: **SP (filial, 56%) ou SC (matriz, 44%)**. A NF sai dessa unidade, e isso muda ICMS, frete e prazo.
- **Texto pronto para colar (P07/P25):** "Na Asia Import, cada cor mostra o estoque e a data prevista de reposição, e cada produto diz se é faturado pela filial de SP ou pela matriz em SC. Produto faturado em SC não é coleta urbana: o Loggi cota transportadora e o prazo prometido ao cliente soma esse trajeto."

#### C3-C12 · LACUNA (decisão do dono) · Fornecedor mandando direto para a gravadora externa pula a triagem
- **Onde entra:** §4.8 Estoque/Triagem ("triagem antes da gravação"), RN-34, P24 (gravação externa), P29.
- **O que os documentos dizem:**
  - A XBZ tem a forma de entrega "Empresa de Gravação", que manda o pedido direto à gravadora, e o status "Preparando pedidos para gravação [empresa]" (`…\API - XBZ\XBZ_API__GuiaIntegracao__V001 (1).pdf`, Enviar Pedido e Listar Pedidos).
  - O pedido SPOT tem "No shipping", para entrega fora do circuito padrão (`…\webservice_spot.pdf`, p. 39).
  - A SPOT não aceita reclamação de peça personalizada por terceiro (C3-C01). A regra do manual é triar antes de gravar.
  - O manual não diz se o envio direto do fornecedor à gravadora é permitido.
- **Texto pronto para colar (§3.9, nova linha "Fornecedor entrega direto na gravadora"):** "Os fornecedores permitem mandar o produto direto para a gravadora externa, sem passar pela Promo. Isso pula a triagem e faz a Promo perder o direito de reclamar com o fornecedor (a peça já foi personalizada por terceiro). Pendente decisão do dono: proibir, ou permitir só com conferência e fotos feitas pela gravadora antes de gravar."

#### C3-C13 · MELHORIA · Amostra SPOT: uma vez por ano, com desconto
- **Onde entra:** §3.9 linha "Amostra" (hoje: "SPOT, 1 por referência/cor — V5-35").
- **O que o documento diz** (`…\API - Spot\spot_condicoes_comerciais2025_26_….pdf`, "Amostra"): a SPOT dá desconto na compra de amostras para mostruário ou showroom, com limite de 1 peça por referência e cor, e **essa compra só pode ser feita uma vez por ano**.
- **Texto pronto para colar (§3.9):** "Alguns fornecedores limitam amostra: a SPOT vende amostra com desconto para mostruário, 1 peça por referência e cor, numa única compra por ano (regra do fornecedor, não da Promo; V5-35)."

#### C3-C14 · MELHORIA · Margem mínima de 100%: a própria SPOT exige
- **Onde entra:** P07 (margem mínima de 2× o custo, "confirmar com o dono; V5-13").
- **O que o documento diz** (`…\Spot - Api\Turbo Master - 02\spotgifts_analise_tecnica_v4.md`, §6): na ficha de produto com preço que a SPOT gera para o revendedor mandar ao cliente final, a margem mínima permitida é 100%. Ou seja, o preço ao cliente fica em no mínimo o dobro do preço SPOT.
- **Texto pronto para colar (P07):** "A regra de margem mínima de 2× o custo (V5-13, a confirmar com o dono) coincide com a política da SPOT, cujo gerador de ficha para o cliente final não aceita margem abaixo de 100%."

#### C3-C15 · LACUNA (baixa prioridade) · Fornecedor União/Pontual Brindes fora do manual
- **Onde entra:** P07 (catálogo multi-fornecedor) e Parte 7 (fornecedores).
- **O que o documento diz** (`…\00 - API - Fornecedores\Automação - União - Pontual - Brindes\Automação - União - Poontual - Brindes.docx`):
  - Automação prevista: baixar a planilha do site da União Brindes de hora em hora.
  - Preço = valor do código "CV lado A" × 2,65, arredondado para cima (ex.: 1,10 × 2,65 = R$ 2,92).
  - Preço e estoque atualizados no banco e no Bitrix.
  - Usar as fotos da XBZ quando o produto for o mesmo.
  - A planilha `produtos-pontual.xls` veio sem dados na conversão.
  - O manual cita só XBZ, SPOT, Asia e Só Marcas.
- **Texto pronto para colar (Parte 7):** "União/Pontual Brindes: fornecedor previsto para entrar no catálogo por planilha baixada do site (sem API). O preço é calculado a partir do código da planilha (× 2,65). [A CONSTRUIR]; NÃO VERIFICADO se ainda é fornecedor ativo."

#### Observações sem achado próprio
- **Validade e data da tabela SPOT:** a tabela de preços "2025-26" diz "válida até 15 de julho de 2025". É documento antigo; antes de usar, conferir a versão vigente no site da SPOT.
- **Direct Data** (`…\Direct Data\Cardapio_Direct_Data.pdf`): catálogo comercial de APIs de cadastro, crédito e compliance. Poderia apoiar a homologação de fornecedor (Receita, situação financeira etc., §4.6), mas não há decisão nem uso registrado. Não entra no manual.
- **Produtos-Bitrix24 (374–380):** dicionário do catálogo antigo do Bitrix: 15.081 produtos, 591 fornecedores, campos como "data prevista de reposição" e "fornecedor principal/secundários". Só serve de referência de migração para o Gifts; sem regra de processo nova.
- **Segredos:** 27 arquivos lidos desta fatia (mais as duplicatas deles) têm chave, token, login ou senha de fornecedor em texto aberto, além dos 7 arquivos de credenciais excluídos: Asia Import (API e portal), SPOT (chave do webservice e senha de portal), XBZ (token e senhas) e Só Marcas (senha). Os caminhos estão marcados na tabela abaixo. Os valores não foram copiados. Recomenda-se rotacionar essas credenciais e tirá-las desses documentos, como já pede o manual para o Acervo-IA (Parte 12, linha 4777).

---


### Parte D — Lalamove e transportadoras


Leitura de 06/12/2026, somente leitura, a partir do texto convertido em `~/projetos/_tmp/claude/manual/validacao/srv/C3/txt/`.
103 arquivos na lista: 74 lidos (integralmente ou por estrutura), 23 duplicatas/versões PDF, 6 excluídos (4 temporários do Office, 2 credenciais) — ver a tabela no fim.
Cada achado foi conferido contra o manual (`~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md`: P26–P27, P35–P41, 4.7, 4.8, 4.12, fichas Loggi Flow V2 e Lalamove V2, Parte 7, Parte 10).
Os contratos e propostas da Total Express estão **em branco** (sem razão social nem assinatura): se a Promo assinou contrato com ela está NÃO VERIFICADO.


#### C3-D01 — LACUNA — prazos para reclamar sinistro (extravio, avaria, roubo)
- **Onde entra:** P38 (ocorrências), P43, P41; 4.7 Logística; ficha Loggi Flow V2 (Ocorrências).
- **O que diz:** `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\Manual de Sinistros Total Express 2025.pdf`:
  - O extravio só existe se o embarcador abrir uma **reclamação formal por chamado** no portal Total Conecta. A Total Express responde em 3 dias úteis.
  - **Tempo parado antes de poder reclamar:** 2 dias úteis em rota local, 3 no interior 1 e 5 no interior 2. Coleta sem processamento: 2 dias úteis.
  - **Até quando reclamar:** extravio até **90 dias corridos** da última movimentação. Contestação de entrega (acareação) até **15 dias corridos** depois de "entrega realizada"; quem discorda do resultado tem 5 dias. Contestação de devolução até 30 dias.
  - **Bloquear uma entrega:** só antes do status "em rota".
  - **Problema de entrega pendente com o embarcador:** se ele não agir em 10 dias, a encomenda volta.
  - **Encomenda achada em até 20 dias:** o sinistro é desfeito.
  - **Ressarcimento:** a Total Express manda a medição até o dia 15. O embarcador aceita ou contesta em 7 dias; abaixo de R$ 10.000 o pagamento segue sozinho. O dinheiro cai até o dia 20, por transferência, e só para quem está em dia com os pagamentos.
  - **Abater sinistro da fatura do frete é proibido:** é tratado como inadimplência.
  - **Roubo:** a própria transportadora registra e ressarce, sem pedido do embarcador.
- **Texto pronto para colar:** "**Sinistro com transportadora (P38/P43):** toda ocorrência de extravio, avaria ou roubo vira uma reclamação formal no canal da transportadora, aberta pela Logística dentro do prazo dela. Na Total Express: até 15 dias corridos da entrega para contestar a entrega e até 90 dias da última movimentação para reclamar extravio; a transportadora responde em 3 dias úteis. O Loggi guarda a data-limite de reclamação de cada envio e avisa antes de vencer. O ressarcimento é um crédito a receber no Finance e **não se abate da fatura do frete** (a Total Express trata o abatimento como inadimplência)."

#### C3-D02 — LACUNA (reforça a DD-30) — o seguro só cobre o valor da nota que viaja com a carga
- **Onde entra:** P36/P37 (documento fiscal de saída), P35; Parte 10, DD-30 ("NF de transporte com valor 1/4").
- **O que diz:**
  - Manual de Sinistros (mesmo caminho do C3-D01), §6:
    - O ressarcimento usa o valor declarado no XML, que deve ser **igual ao da NF ou da declaração de conteúdo**; se divergir, nada é pago.
    - "Notas fiscais de **brindes** em que o valor não é apresentado ou consta como zerado" exigem a NF de compra para provar o valor.
    - Frete, despesas acessórias, embalagem e impostos ficam fora.
    - Com vários volumes, paga-se o valor da NF dividido pelo número de volumes, multiplicado pelos volumes perdidos.
  - `...\API - Total Express\Proposta Comercial Total Express (1).pdf`, item 3: valor máximo declarado de **R$ 10.000 por nota**; acima disso a Total Express não se responsabiliza. A responsabilidade dela fica limitada a 100 vezes o frete.
  - `...\API - Total Express\CPS - Transporte de Mercadorias - Embarcadores 14.07 (22)_Padrão Regional (1).docx`, cláusulas 7.4 e 10.1: os mesmos R$ 10.000 por mercadoria/nota; mercadoria **sem valor declarado** é ressarcida até **R$ 100**.
- **Texto pronto para colar:** "**Valor da nota e seguro do frete (P36/P37):** a transportadora só indeniza até o valor da nota que acompanha a carga, e algumas têm teto por nota (Total Express: R$ 10.000). A nota que viaja com a mercadoria precisa trazer o valor real: nota de brinde com valor zerado ou reduzido perde a indenização ou a reduz na mesma proporção — mais um motivo para não usar a 'NF de transporte com valor 1/4' (DD-30). Pedido acima do teto da transportadora vai por outra transportadora, ou é dividido em mais notas (sem partir itens); quem decide é a Logística na cotação (P35)."

#### C3-D03 — LACUNA — o que cada transportadora aceita (itens proibidos, peso, medidas, regiões)
- **Onde entra:** P35 (seleção do frete), P26; 4.7 (homologação de transportadora, V5-24); ficha Loggi Flow V2 (cadastro de API da transportadora).
- **O que diz:**
  - **Contrato-modelo da Total Express** (CPS, cláusula 8.2): é **vedado** transportar "cristais, **porcelanas, louças**", joias, líquidos, inflamáveis e materiais refrigerados. A proposta (item 12) repete líquidos e inflamáveis.
  - **Proposta da Total Express, item 8:**
    - Standard: até 1,20 × 0,80 × 0,60 m e 30 kg.
    - Expresso: até 0,80 × 0,60 × 0,60 m e 10 kg.
    - Médio Rodo: até 1,40 × 1,00 × 1,00 m e 35 kg.
    - A cubagem usa o fator 167.
    - CEPs de "redespacho" seguem por SEDEX; zona de risco pode ser devolvida.
    - Embalagem fora do manual da transportadora pode não ser coletada.
  - **Melhor Envio:** `...\Loggi Flow\03 - APIs e Integrações\Melhor Envio - Api\MELHOR_ENVIO_REFERENCIA_TECNICA_DEFINITIVA.md` §2 traz o limite de cada serviço. Exemplos:
    - PAC e SEDEX: 30 kg e soma das medidas até 200 cm.
    - Jadlog: até 120 kg.
    - Buslog não atende AM, PA, RR, AP, AC, RO, TO, DF, MT, MS e GO.
    - O seguro máximo varia por serviço (Loggi R$ 3.000, Total Express R$ 15.000).
  - **Parceiros da Rodonaves:** `...\Rodonaves - Api\Levantamento - Terceirizados\files1\RELATORIO_EXECUTIVO_v2.md` (29/04/2026):
    - 222 das 328 unidades são franquias de redespacho (193 empresas).
    - 4 dessas empresas estão baixadas, suspensas ou inaptas na Receita.
    - 24 não aparecem no RNTRC da ANTT.
    - Ou seja: a entrega final da Rodonaves muitas vezes é feita por um parceiro.
- **Texto pronto para colar:** "**Restrições de cada transportadora (P35):** antes de selecionar o frete, o Loggi confere o que a transportadora aceita: peso e medidas por volume, valor máximo por nota, regiões atendidas e itens proibidos. Exemplo: a Total Express não transporta porcelana, louça, cristal nem líquidos e limita o volume Standard a 30 kg — canecas de porcelana e vidro não vão por ela. Essas restrições ficam nos dados de API da transportadora no Loggi. Na homologação (V5-24), conferir também a situação na Receita e o RNTRC ativo; quando a transportadora redespacha por franquias, a entrega final pode ser de um parceiro."

#### C3-D04 — LACUNA — condições comerciais da Total Express (proposta e contrato-modelo, não assinados)
- **Onde entra:** P35, P39 (reentrega, RN-14), P41 (fatura de frete); Parte 7 (Total Express).
- **O que diz:**
  - **Proposta Comercial:**
    - Preço = tabela + GRIS (0,20% da nota em risco normal, 1% em risco alto, 2% em risco altíssimo, conforme o CEP) + seguro de 0,40% da nota + ICMS/ISS.
    - 3 tentativas de entrega sem custo; a 4ª custa 50% do frete; devolução custa 100% do frete, com agendamento.
    - Faturamento quinzenal (do dia 1 ao 15 e do 16 ao fim do mês), com 15 dias para pagar.
    - Validade da proposta: 30 dias.
  - **Contrato-modelo (CPS):**
    - Cláusula 10.1: só **2 tentativas** sem custo; a 3ª depende de chamado do embarcador; depois da 3ª, ou de 10 dias sem resposta ao chamado, a encomenda volta com cobrança.
    - Cláusula 4: boleto em 15 dias da emissão; multa de 2% + juros de 1% ao mês; atraso de mais de 7 dias → 2 dias para regularizar, sob pena de suspensão e negativação.
    - Contrato de 12 meses, renovação automática, aviso prévio de 30 dias, reajuste em março pelo IGP-M.
    - O prazo de entrega conta da coleta comprovada, em dias úteis.
  - **Abrangência STANDARD (set/2025):** a tabela `...\Abrangência STANDARD - Setembro 2025 (SP-CAPITAL (B))  57 Colunas.xlsx` dá prazo e risco por faixa de CEP ("Padrão"/"Alto"; "Atendido"/"Repostagem").
  - **Contradição interna:** proposta (3 tentativas) × contrato (2).
- **Texto pronto para colar:** "**Total Express (condições da proposta e do contrato-modelo; assinatura NÃO VERIFICADA):** frete = tabela + GRIS de 0,20% a 2% da nota (pelo risco do CEP) + seguro de 0,40% da nota + ICMS; devolução cobra 100% do frete; faturamento quinzenal com boleto em 15 dias; atraso acima de 7 dias pode suspender o serviço. Tentativas de entrega sem custo: a proposta diz 3 e o contrato diz 2 — acertar antes de assinar. Reentrega cobrada segue a RN-14 (paga quem errou)."

#### C3-D05 — LACUNA — regras operacionais da corrida Lalamove que o manual não tem
- **Onde entra:** ficha Lalamove V2 (Parte 6), 4.7 (funil 1690), P26–P27, P39. O dossiê `sistemas/Lalamove_V2.md` já cita os 15 min da troca; o manual não.
- **O que diz:** `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove - Ajustes - Hernanne - Final.xlsx` (abas Ajustes, Status Geral, #ERRO, Troca de Motorista) e `...\API - Lalamove\v3_Tutorial.pdf`:
  - **Paradas:** uma corrida tem **1 coleta e no máximo 15 entregas**; o pedido do dono é ter pelo menos 2 paradas de entrega.
  - **Recusa e expiração:** corrida recusada por 2 motoristas seguidos = **REJEITADA**; corrida que ninguém aceita = **EXPIRADA**. Cancelada, rejeitada e expirada vão para o mesmo quadro "Pedidos declinados", separadas pelo motivo no cartão.
  - **Troca de motorista:** só depois de **15 min** da designação; motivos fixos: atrasado/parado/fora da rota, motorista pediu para cancelar, não responde, falta de educação. Fora do tempo, a Lalamove recusa ("troca/cancelamento não autorizado — tempo excedido").
  - **Comprovante de entrega (foto):** só existe se a corrida for **criada já com o comprovante ligado**.
  - **Pedidos do dono:**
    - Não perder os dados do motorista depois da corrida ("no aplicativo o celular some").
    - Definir como a automação reage quando o **motorista cancela**.
    - Marcar pendências: risco de atraso, motorista parado, mudou a rota.
- **Texto pronto para colar:** "**Regras da corrida Lalamove:** cada corrida tem 1 coleta e até 15 entregas. Corrida recusada por 2 motoristas seguidos fica 'rejeitada'; corrida que ninguém aceita fica 'expirada'. Canceladas, rejeitadas e expiradas vão para um único quadro 'Pedidos declinados', com o motivo no cartão. A troca de motorista só é possível 15 min depois de ele ser designado e exige um dos motivos padrão (atrasado/parado, pediu para cancelar, não responde, falta de educação). Toda corrida é criada com comprovante de entrega por foto ligado, e os dados do motorista (nome, placa, telefone, foto) ficam guardados na corrida depois de encerrada."

#### C3-D06 — LACUNA — custo real da corrida Lalamove e a corrida que é "clonada"
- **Onde entra:** P41 (conciliação), ficha Lalamove V2 (divergência "não dá para ratear custo"), 4.7.
- **O que diz:**
  - `...\API - Lalamove\v3_Webhook_v1.4.pdf` ("Cancel-and-Clone"): quando há ajuste depois do aceite (ex.: **taxa de espera**), a Lalamove **cancela a corrida e cria outra clonada, com novo número**, e avisa por um evento de substituição.
  - `...\API - Lalamove\Order-Report_en_783514191_2025-09-27_2025-09-27.xlsx`: o relatório inclui "corridas canceladas **com taxa de cancelamento**" e reembolsos.
  - `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar 2025\order_receipt_3328678049603551953.pdf` (26/09/2025): taxa de entrega R$ 54,64 + **taxa de prioridade** R$ 3,87; o preço "não inclui pedágio, estacionamento ou quaisquer outras cobranças acordadas com o motorista".
  - A planilha de ajustes (080) lista taxa de tempo de espera, ajuda do motorista na carga/descarga e "bônus extra por fora".
- **Texto pronto para colar:** "**Custo real de uma corrida Lalamove (P41):** cotação + taxa de urgência + tempo de espera + ajuda na carga/descarga + taxa de cancelamento (quando cancelada depois do aceite) + pedágio e estacionamento pagos ao motorista. Quando há ajuste depois do aceite, a Lalamove cancela a corrida e cria outra com novo número; o Lalamove V2 liga as duas pelo evento de substituição, para não contar duas corridas nem perder o custo. Qualquer valor pago ao motorista fora do aplicativo é registrado na corrida, com o pedido e o centro de custo."

#### C3-D07 — CONTRADIÇÃO (a conferir) — "cancelar só até 5 min" × "cotação válida 5 min"
- **Onde entra:** P26 e 4.7 (regra V5-46 "cancelar só até 5 min"); ficha Lalamove V2, lacuna 7.
- **O que diz:** nos arquivos de `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\` (080, 081, 083) o prazo de 5 minutos é sempre a **validade da cotação** ("ID COTAÇÃO - VALIDADE 5 MINUTOS"; `validUntil` = 5 min depois da criação). Para o cancelamento, os documentos só falam em "cancelamento não autorizado — tempo excedido" e em taxa de cancelamento (085); nenhuma janela de 5 min. A fonte V5-46 não foi relida aqui.
- **Texto pronto para colar:** "Conferir a regra V5-46: nos documentos de API da Lalamove do servidor, os 5 minutos são a validade da cotação; o cancelamento tem janela própria da Lalamove e pode gerar taxa de cancelamento depois que o motorista aceita. Se a regra do dono for 'cancelar só até 5 min do pedido', manter; se veio da validade da cotação, corrigir o texto."

#### C3-D08 — LACUNA — o aviso de status da Lalamove é desligado sozinho se falhar
- **Onde entra:** ficha Lalamove V2 ("Situação real hoje": 1 evento válido, 214 sem assinatura, 223 com assinatura inválida); Parte 7 (Lalamove API).
- **O que diz:** `...\API - Lalamove\v3_Webhook_v1.4.pdf` ("Receiving the webhooks"):
  - A Lalamove tenta entregar cada atualização **10 vezes em 24 h**; depois disso **desativa o endereço** e o cliente precisa recadastrá-lo no Partner Portal.
  - Os avisos **podem chegar fora de ordem** e devem ser ordenados pela hora.
  - O sistema deve responder "200" antes de qualquer processamento e conferir a assinatura.
  - Também há o aviso de "pedido editado" (`ORDER_EDITED`), por exemplo para mudança de endereço feita pelo atendimento da Lalamove.
- **Texto pronto para colar:** "**Avisos de status da Lalamove:** se o Lalamove V2 não responder, a Lalamove desliga o endereço de aviso depois de 10 tentativas em 24 h, e nenhum status chega até alguém recadastrar o endereço no Partner Portal. O Lalamove V2 precisa de alarme para corrida ativa sem status há mais de X minutos, ordenar os avisos pela hora (podem chegar fora de ordem) e tratar o aviso de 'pedido editado' (endereço mudado pelo atendimento da Lalamove)."

#### C3-D09 — LACUNA — carteiras pré-pagas (Lalamove e Melhor Envio) no pagamento de frete
- **Onde entra:** P41 (hoje só descreve fatura conferida e Rodonaves quinzenal); Contas a Pagar (5.13); fichas Lalamove V2 e Loggi Flow V2.
- **O que diz:**
  - **Lalamove:** a planilha de ajustes (080, aba #ERRO) traz o erro "402 — você não tem crédito suficiente, recarregue sua carteira" (falta crédito → a corrida não é criada); há o aviso "saldo da carteira mudou" (089).
  - **Melhor Envio** (163, §5–§8): o frete é comprado com **saldo pré-pago** (alerta de saldo baixo em R$ 200; recarga por boleto ou PIX); cancelar a etiqueta devolve o valor ao saldo; o carrinho expira em 14 dias; o link da etiqueta expira em 30 min.
- **Texto pronto para colar:** "**Carteiras pré-pagas (P41):** Lalamove e Melhor Envio não mandam fatura: descontam de um saldo pré-pago. Sem saldo, a corrida ou a etiqueta não é criada. A Logística pede a recarga ao Finance como pedido de pagamento (mesma alçada); o Finance concilia o extrato da carteira contra as corridas e etiquetas do Loggi/Lalamove; estorno de cancelamento volta como crédito na carteira, não em dinheiro."

#### C3-D10 — DIVERGÊNCIA HISTÓRICA — Melhor Envio era canal principal; Rodonaves com volume baixo
- **Onde entra:** P26/P35 (plano-D14: "Melhor Envio só como reserva"); Parte 7.
- **O que diz:**
  - **Melhor Envio:** a referência técnica (163, §6, retrato de 10/04/2026) mostra **960 envios** de jul/2021 a abr/2026: 849 entregues, 69 cancelados e 7 não entregues.
  - **Rodonaves:** `...\Rodonaves - Api\Rodonaves - MCP - Versão 02\RODONAVES_MCP_DOCUMENTACAO_COMPLETA.md` §11 conta 10 fretes de 01 a 08/04/2026 (cerca de 1,4 por dia útil): 80% para cooperativas de crédito, 100% no prazo, cerca de 4 dias úteis de média, sempre emitidos pela filial 207 (SP).
- **Texto pronto para colar:** "Até abril de 2026 o Melhor Envio era canal real de envio (960 envios desde 2021, 849 entregues). Pela plano-D14 ele vira reserva das integrações diretas; a mudança mantém o histórico de envios e o saldo da carteira no Loggi."

#### C3-D11 — MELHORIA — critérios de "parado" e "atrasado" e o que cada transportadora deixa automatizar
- **Onde entra:** P38 ("reproduzir os critérios de entrega em risco e atrasada", V5-08); P37/P39; Parte 7.
- **O que diz:**
  - **Critérios** (`RODONAVES_MCP_DOCUMENTACAO_COMPLETA.md` §10.5):
    - **Atrasado:** dias úteis desde a emissão do CT-e maiores que o prazo da cotação, sem evento de entrega.
    - **Parado:** mais de **48 h sem novo evento**, salvo entregue ou já desembarcado no destino.
  - **Extravio escondido na Rodonaves:** a consulta "como portal do cliente" esconde a ocorrência 80, **Extravio Total** (§10.4).
  - **Coleta Rodonaves:** a API permite cancelar e reagendar a coleta, recurso fora da documentação oficial (`...\Rodonaves - MCP - Versão 01\RODONAVES_API_ANALISE_UNIFICADA.md` §10.2).
  - **Braspress:** pedido de coleta e comprovante de entrega **só pelo portal ou pelo SAC**, sem API; o rastreio cobre 90 dias (`...\Braspress - Api\Braspress - Api - V1\braspress-mcp-server\ANALISE_EXAUSTIVA_API_BRASPRESS.md` §3.2, §8.2).
  - **Total Express:** previsão de entrega atualizada e ocorrências por consulta em lote (130); o rastreio é liberado em lotes de no mínimo 1 h (137).
- **Texto pronto para colar:** "**Critério de rastreio (P38):** 'atrasado' = dias úteis desde a emissão do CT-e acima do prazo cotado, sem entrega; 'parado' = mais de 48 h sem novo evento (exceto entregue ou já no destino). Na Rodonaves, consultar com a visão completa, porque a visão de portal do cliente esconde o extravio total (código 80). Braspress: coleta e comprovante de entrega são pedidos pelo portal/SAC (passo manual registrado no Loggi)."

#### C3-D12 — LACUNA — validade da cotação e horário de corte por transportadora
- **Onde entra:** P26, P35 ("Recotação com peso/volumes reais"); 4.7 (regra "cotação de frete antes da NF").
- **O que diz:**
  - **Validade da cotação:**
    - Lalamove: 5 min (já está no manual).
    - **Braspress:** "TODAS as cotações são válidas até as 23h59m59s do dia em que foi realizada" (148, §1.4).
    - **Rodonaves:** a cotação traz a própria data de validade (`ExpirationDay`) (195).
    - **Total Express:** a proposta vale 30 dias (138); a remessa transmitida fica 10 dias à espera do volume físico, depois precisa ser reenviada (137).
    - **Melhor Envio:** o carrinho vale 14 dias (163).
  - **Horário de corte:** a Total Express tem os status "**perda de embarque por horário de corte**" (74) e "espera superior a 20 minutos" (20) (137, Anexo 1). O horário de corte em si não aparece em nenhum documento.
- **Texto pronto para colar:** "**Validade da cotação e horário de corte (P35):** cada cotação de frete guarda sua validade (Lalamove 5 min; Braspress até 23h59 do dia; Rodonaves pela data que vem na cotação); cotação vencida é refeita antes do despacho. O Loggi guarda o horário de corte de coleta de cada transportadora — volume entregue depois do corte perde o embarque do dia (a Total Express registra isso como ocorrência). Horários de corte: NÃO VERIFICADO — pedir a cada transportadora."

#### C3-D13 — LACUNA (a confirmar com o contador) — Mini DANFE em venda B2B e simples remessa
- **Onde entra:** P37 e 4.12 ("Mini DANFE em porta-nota", V6 A-10); glossário ("DANFE / Mini DANFE").
- **O que diz:**
  - `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Mini Danfe\NT2020.004 - DANFE_SIMPLIFICADO v1.00.pdf` (ago/2020): o DANFE Simplificado–Etiqueta vale para "operações de **venda a varejo para consumidor final** em comércio eletrônico, venda por telemarketing ou processos semelhantes".
  - **Mínimo obrigatório na etiqueta:**
    - chave de acesso com código de barras e protocolo de autorização;
    - emitente (razão social, UF, CNPJ, IE);
    - tipo de operação, série/número e data da nota;
    - destinatário;
    - valor total da nota.
  - **Formato:** papel de pelo menos 55 mm; letra de pelo menos 6 pontos.
  - `...\Mini Danfe\fab - manual de usuário - danfe simplificada.pdf` (sistema de armazém de terceiros): a etiqueta só sai se a nota já estiver faturada antes de gerar o volume e substitui a etiqueta comum do volume.
  - A Promo vende para empresas e usa NF de simples remessa. Se norma posterior ampliou o uso: NÃO VERIFICADO.
- **Texto pronto para colar:** "**Mini DANFE (P37):** a norma do servidor (NT 2020.004, ago/2020) prevê o DANFE simplificado para venda a varejo ao consumidor final. Para vendas a empresas e para a NF de simples remessa, o Finance confirma com o contador se ele pode substituir o DANFE completo (DD-30 manda homologar a regra fiscal com o contador). Até a resposta, a carga viaja com o DANFE completo e a Mini DANFE é só etiqueta adicional."

#### C3-D14 — MELHORIA — embalagem e romaneio de coleta como prova para a transportadora
- **Onde entra:** 4.12 Expedição – Saída (processos do dono), P37; P28 (recebimento).
- **O que diz:** Manual de Sinistros Total Express (mesmo caminho do C3-D01):
  - **Embalagem:** caixa de papelão rígido de parede dupla de 6–7 mm; cada produto embalado um a um com proteção interna; pictograma de frágil. Para vidro e cerâmica, recomenda **homologar a embalagem** com a transportadora.
  - **Avaria com caixa intacta:** produto avariado em embalagem sem sinal de dano **não é indenizado**.
  - **Prova de coleta:** romaneio eletrônico bipado ou romaneio físico sem rasura, com nome, RG/CPF e assinatura de quem coletou e a placa do veículo.
  - **Arquivo da remessa:** precisa chegar em até **10 dias** da coleta, senão a reclamação de extravio é improcedente.
  - **No recebimento:** o recebedor confere e recusa se houver avaria; assinatura com nome completo, não rubrica.
- **Texto pronto para colar:** "**Prova para a transportadora (P37):** a Expedição fotografa a caixa fechada e etiquetada; usa caixa de papelão de parede dupla com proteção interna e pictograma de frágil (vidro e porcelana com embalagem homologada pela transportadora, quando ela oferece). O romaneio de coleta é assinado pelo motorista com nome, documento e placa e anexado ao pedido. No recebimento (P28), volume avariado é recusado ou recebido com ressalva no comprovante, com foto — sem isso a transportadora não indeniza."

#### C3-D15 — LACUNA — variações de entrada: aéreo com retirada no terminal e importação marítima
- **Onde entra:** 3.9 Variações da jornada; P27 (coleta e transporte até SP); 4.15 (Importação, "sem sistema dedicado").
- **O que diz:**
  - **Entrada aérea:** `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar Joaquim\embarque gru 13.05.24 fábio.pdf` e `embarque renan 24.04.24 001.pdf`: CT-e **aéreo** Natal → Guarulhos de fornecedores de confecção do RN/PB. Destinatário é a Promo, com "**Retira: SIM**" no terminal de cargas de Guarulhos e frete a pagar.
  - **Importação marítima:** `...\Resíduos a Processar 2024\19-09-2024\Pré Aviso de Valores - S00249296.pdf` (out/2024) é uma importação direta **LCL Qingdao → Santos**, consignada a uma empresa do grupo. A liberação do conhecimento leva cerca de 24 h úteis depois do pagamento das taxas, em horários fixos, com risco de cobrança de demurrage.
- **Texto pronto para colar:** "**Entrada por aéreo com retirada:** quando o fornecedor despacha por avião com 'retira', a carga fica no terminal do aeroporto; a Logística agenda a retirada (Lalamove ou motorista) levando a minuta, e o frete 'a pagar' entra no P41. **Importação direta (marítima):** existe na prática (2024), mas não tem passo nem sistema no desenho; fica como variação a desenhar com o setor de Importação (4.15)."

#### Segredos vistos na parte D (valores não copiados)
- Token de exemplo no cabeçalho de autorização em `...\API - Total Express\API Previsão de entrega e ocorrência - Final.pdf` (130/141).
- Credencial de produção da Braspress em `...\Braspress - Api\Braspress - Api - V1\BRASPRESS_MCP_GUIA_RAPIDO.md` e `...\braspress-mcp-server\ANALISE_EXAUSTIVA_API_BRASPRESS.md` (147/148 e cópias 150/151).
- Token público da conta MapBox em `...\MapBox - Api\MAPBOX_DOCUMENTO_DEFINITIVO.md` e `MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md` (155/157 e PDFs).
- Token da Cloudflare em `...\Melhor Envio - Api\MELHOR_ENVIO_REFERENCIA_TECNICA_DEFINITIVA.md` (163).
- Token de acesso em `...\Rodonaves - MCP - Versão 01\Analise_Exaustiva_API_Rodonaves_Transportes.docx` (194).
- Senhas da Rodonaves e token em `...\Rodonaves - MCP - Versão 01\RODONAVES_API_ANALISE_UNIFICADA.md` (195/196) e `...\Rodonaves - MCP - Versão 02\RODONAVES_MCP_DOCUMENTACAO_COMPLETA.md` (197).
- Arquivos de credencial isolados, não abertos: `...\MapBox - Api\MapBox - Credenciais - Api.txt` (161) e `...\Melhor Envio - Api\Melhor Envio - Credenciais - Api.txt` (164).
- Dados pessoais de terceiros (CPF e celular de gestores de unidades da Rodonaves; CPF no acordo de dados preenchido por outra empresa; dados bancários de terceiros nos resíduos) não foram copiados.


### Parte E — Promo Gifts (planejamento)


Base do servidor: `\\192.168.1.200\Gestão\40 - SISTEMAS\` (abaixo, `…\` = esse prefixo).
Comparado com: `~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` (P07 l.603, P20/P21 l.632–633, 3.10 l.730, Parte 6 Gifts l.1395), `sistemas/Promo_Gifts_V4.md` §3.4 (l.142–180), `anexos/FICHA-TECNICA-DESIGN-FAST.md`, `anexos/FICHAS-POR-TECNICA.md` e as decisões de dezembro (`~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/01-REGRAS-DE-NEGOCIO.md` R8–R10 e `02-MODELOS-DE-GRAVACAO.md`).
Critério: nenhum sistema está em produção; documentos de fev–abr/2026 que divergem de decisão do dono de nov–dez/2026 são DIVERGÊNCIA HISTÓRICA.


#### C3-E-01 — LACUNA — Regras de cobrança da gravação que o manual não traz
- **Onde entra:** Parte 3, P07 (Closer, Comercial) e dossiê Gifts §3.4; regra de preço ao lado de V5-28.
- **O que os documentos dizem:**
  - Cobrança por cor com multiplicador acumulado: 1ª cor ×1,00, 2ª +0,80 (total ×1,80), 3ª +0,75 (×2,55), 4ª (×3,20). O multiplicador vale também para o faturamento mínimo/setup ("Se cobra/cor: × num_cores").
  - Preço unitário mínimo de R$ 1,50.
  - Setup é custo e também leva o markup (ex.: FIBER-PL-01 R$ 70 → R$ 150,50).
  - Silk 360° = preço do lado ×1,5, só 1 cor.
  - Fotolito A3: +R$ 50 por cor.
  - Tampografia de caneta: 2ª cor −10%, 3ª −15%. É o mesmo padrão que o dono aprovou para o decalque em 04/12/2026 (R10).
- **Fontes:**
  - `…\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\DOC_REFERENCIA_TECNICAS_SQUEEZE_METAL_COMPLETA.md` (10/02/2026, responsável Pink)
  - `…\Sacochilas\CONSOLIDADO_GRAVACAO_SACOCHILA.md` (20/04/2026)
  - `…\Squeeze - Garrafas - Metal\PRECOS_GRAVACAO_METAL (1).xlsx`
  - `…\Caneta - Plástica\RAIOX_CANETA_PLASTICA_BD_20260325.xlsx`
- **O que já está no manual e no dossiê:**
  - O P07 tem só "custo × 2,15, nunca abaixo do faturamento mínimo; setup é piso, não soma".
  - O dossiê §3.4 lista os campos (desconto 2ª/3ª/4ª cor, `preco_minimo_unitario`), mas não a regra.
- **Texto pronto para colar (P07):** "Preço da gravação por cor: a 2ª cor custa 80% da 1ª e a 3ª, 75% (total ×1,80 e ×2,55; 4 cores ×3,20, ou o desconto próprio da tabela, como tampografia −10%/−15%). O setup e o faturamento mínimo também se multiplicam pelo nº de cores, quando a técnica cobra por cor. Nenhuma gravação sai abaixo de R$ 1,50 por peça. O setup é custo e leva o mesmo ×2,15."

#### C3-E-02 — LACUNA — Como se combinam técnicas e locais no mesmo produto
- **Onde entra:** P07 (Closer) e Parte 4.4/4.5 (Artes); dossiê Gifts §3.4.
- **O que os documentos dizem:**
  - Cada **local físico** recebe **exatamente 1 técnica**. O produto pode ter vários locais, e o preço total é a **soma** dos locais.
  - Cada técnica tem seu próprio faturamento mínimo, independente. A soma é "pura", sem desconto por combinação.
  - **Sublimação é exclusiva:** não combina com outra técnica, por causa do processo térmico. Só vai em tecido sublimático; silk e DTF vão em algodão, nylon e TNT.
- **Fontes:** `…\Squeeze - Garrafas - Metal\BRIEFING_LOVABLE_AGRUPAMENTO_AREAS.md.pdf`; `…\Sacochilas\CONSOLIDADO_GRAVACAO_SACOCHILA.md` (seção de combinação e matriz técnica × material).
- **Texto pronto para colar (P07 / Parte 4.4):** "Em cada local de gravação vai uma única técnica. Um produto pode ter vários locais (ex.: frente em silk e lateral em laser), e o preço é a soma dos locais, cada técnica com seu próprio faturamento mínimo, sem desconto por combinar. Sublimação não se combina com outra técnica na mesma peça e só serve para tecido sublimático."

#### C3-E-03 — LACUNA / CONTRADIÇÃO — Prazo de gravação depende da quantidade, e os documentos não batem
- **Onde entra:** 3.10, linha do tempo l.730 ("laser 24 h"); P07 (prazo informado ao cliente); P31–P33 (Fast); Supervisor de Gravação.
- **O que os documentos dizem:**
  - As tabelas de preço trazem **prazo por faixa de quantidade**:
    - laser plano: 2/3/5/7/10/12/15 dias;
    - silk-UV cilíndrico: 2/2/2/3/3/5/5 dias.
  - Para a mesma técnica, o documento de referência de 10/02 diz silk **5/5/7/7/10/12/15** dias e UV **7–15** dias.
  - A planilha antiga diz laser cilíndrico com "prazo fixo 5 dias".
  - A sacochila fica em 2–7 dias.
  - O cadastro de personalização pede **"Prazo automático = quantidade × cores × tipo × agenda da Fast"**.
- **Fontes:**
  - `…\Squeeze - Garrafas - Metal\SERIUV_CIL_01_TABELA_PRECOS.xlsx`
  - `…\TABELA_FIBER_PL_01_LASER_PLANO.xlsx`
  - `…\DOC_REFERENCIA_TECNICAS_SQUEEZE_METAL_COMPLETA.md`
  - `…\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Personalização - Produtos.xlsx`
- **Texto pronto para colar (3.10):** "O prazo de gravação prometido no orçamento vem da tabela da técnica no Gifts e cresce com a quantidade (ex.: laser de 2 dias até 15 dias nas maiores faixas). As 24 h do laser são a meta de fila da Fast por lote, não o prazo ao cliente. Quando houver agenda da Fast integrada, o prazo passa a considerar quantidade, nº de cores, técnica e a carga da Fast."

#### C3-E-04 — DIVERGÊNCIA HISTÓRICA — Versões de preço e medida do Squeeze Metal que se contradizem (09/02 a 22/02/2026)
- **Onde entra:** dossiê Gifts §3.4 / R9–R10; aviso de fonte da verdade.
- **O que os documentos dizem:**

  | Item | Documento A | Documento B |
  |---|---|---|
  | FIBER-PL, faixa 100–249 | R$ 0,99 (referência de 10/02) | R$ 1,23 (tabela de 11/02) |
  | UVDIG-PL, faixa 1–24 | R$ 2,40 | R$ 2,64 |
  | Largura FIBER-CIL | 3–8 cm (planilha) | até 20 cm (referência) |
  | Altura do UV cilíndrico | 20×8 cm | 20×12 cm |
  | Altura máxima do Squeeze Metal | 8 cm (nota do FIBER-PL) | 12 cm (nota do UVDIG-PL), no mesmo conjunto |
  | Altura do silk 360° | "limitação técnica 10 cm" (10/02) | 14 cm (raio-x de 22/02) |
  | Setups | 09/02: FIBER-PL R$ 60/54, SERIUV R$ 120, UVDIG R$ 70 | 10/02: R$ 70 / R$ 200 / R$ 100 |

  - O raio-x de 22/02 ainda mostra colunas de setup com markup (75/155/150) que não batem com as tabelas.
- **Fontes:** `…\Squeeze - Garrafas - Metal\PRECOS_GRAVACAO_METAL (1).xlsx`, `TABELA_FIBER_PL_01_LASER_PLANO.xlsx`, `UVDIG_PL_01_TABELA_PRECOS.xlsx`, `TABELA_UVDIG_CIL_UV_ROTATIVA_360.xlsx`, `RAIOX_SQUEEZE_METAL_BD_20260222.xlsx`, `DOC_REFERENCIA_TECNICAS_SQUEEZE_METAL_COMPLETA.md`.
- **O que prevalece:** a decisão de 04/12/2026 (R9: modelo por categoria; squeeze é modelo único; o material escolhe a técnica; cada produto usa a medida do fornecedor).
- **Texto pronto para colar (dossiê Gifts §3.4):** "As planilhas de preço e medida de gravação do Squeeze Metal no servidor (09/02 a 22/02/2026) têm versões que se contradizem. São histórico. A fonte da verdade é a tabela de preço oficial do Gifts ('nossa tabela é a verdade absoluta'), e medidas e técnicas seguem o modelo da categoria decidido em dezembro/2026 (R9)."

#### C3-E-05 — CONTRADIÇÃO — Markup de 50% na Só Marcas fura a margem mínima de 2× do P07
- **Onde entra:** P07 (regra V5-13, margem mínima 2×); P16 (Financeiro pode recusar); Diretor Comercial.
- **O que o documento diz:** o markup por fornecedor no banco era Stricker/XBZ/Asia **115%** e **Só Marcas 50%**. Venda a 1,5× o custo fica abaixo do piso de 2×, e todo item Só Marcas cairia em aprovação do diretor.
- **Fonte:** `…\Promo Gifts\02 - Planos e Análises\ANALISE_EXAUSTIVA_CATEGORIAS_BD_2026-02-08.md` (08/02/2026).
- **Texto pronto para colar (P07, junto da V5-13):** "Atenção: o banco do Gifts já teve markup de 50% para a Só Marcas (115% nos demais), o que vende a 1,5× o custo e fica abaixo da margem mínima de 2×. Antes de valer a V5-13, o dono decide se a Só Marcas é exceção ou se o markup dela sobe para o padrão."

#### C3-E-06 — LACUNA — Módulo de acompanhamento de estoque e preço do fornecedor (afeta Compras) existe e não está no manual
- **Onde entra:**
  - Parte 3, P21–P22 (Compras);
  - P07 (Closer, estoque);
  - dossiê Gifts (rotinas) e dossiê Supply;
  - Comprador e Coordenador de Compras.
- **O que o documento diz:** "IMPLEMENTADO E TESTADO" em 27/03/2026.
  - Captura de estoque a cada 15 min, das 07h às 19h; retrato guardado 14 dias; resumo diário permanente.
  - Velocidade de venda 7/30/90 dias, dias até a ruptura, curva ABC.
  - Sinais:
    - "hot": tendência > 1,5 e ruptura < 15 dias;
    - "risco de ruptura": < 7 dias;
    - "parado": < 5 em 30 dias com estoque > 100;
    - "oportunidade de negociação": < 5 em 30 dias com estoque > 500;
    - "reposição frequente".
  - Alertas propostos:
    - diário dos "hot";
    - urgente abaixo de 3 dias;
    - ABC semanal;
    - lista mensal de negociação para Compras.
- **Evidência no repositório:** `~/projetos/Promo_Gifts_V4/supabase/migrations/20260327193336_create_stock_snapshots_and_daily_summary.sql` … `20260329171833_create_fn_product_market_intelligence.sql`, `20260622111500_supplier_reliability_pipeline_v1.sql` (`mv_supplier_reliability`, `mv_stock_rupture_alert`, `product_price_history`).
- **O que falta no manual:** grep "stock_snapshots / ruptura / negociação" = 0 no manual, no dossiê Gifts e no dossiê Supply.
- **Fontes:** `…\Promo Gifts\02 - Planos e Análises\Módulo - Acompanhamento Estoque e Preço - Fornecedor\modulo_historico_estoque.md` (+ `.docx` equivalente).
- **Texto pronto para colar (P21):** "O Gifts guarda o histórico de estoque e preço de cada produto nos fornecedores (leitura a cada 15 min, das 7h às 19h) e calcula velocidade de saída, dias até a ruptura e curva ABC. Compras usa isso para comprar antes da ruptura (alerta abaixo de 7 dias, urgente abaixo de 3) e para negociar com o fornecedor os itens parados com muito estoque (lista mensal 'oportunidade de negociação'). O closer vê o mesmo risco de ruptura ao orçar."

#### C3-E-07 — LACUNA / CONTRADIÇÃO — Técnica × material e setup por material
- **Onde entra:** `anexos/FICHAS-POR-TECNICA.md` L01 (l.133) e S/T (silk/tampo); FTPT; P07.
- **O que os documentos dizem:**
  - Os raio-x do banco dizem "Laser NÃO aplicável – plástico não aceita laser" (caneta plástica, copo plástico sem laser).
  - A ficha L01 lista "alguns plásticos laseráveis (ABS, PC)", mas cita a regra do dono "Laser Fiber só marca metal".
  - O setup de silk/tampo muda com o material: copo inox R$ 200, copo plástico R$ 160, caneta R$ 170 por cor.
  - O UV digital é cotado como custo do fornecedor +25% ("margem de segurança"), e o Lado B do squeeze não tem UV porque o "fornecedor não oferece". Isso confirma o "externa comprovada" das fichas D01/D02.
- **Fontes:** `…\Caneta - Plástica\RAIOX_CANETA_PLASTICA_BD_20260325.xlsx`, `…\Copos - Metal\RAIOX_COPOS_METAL_BD_20260222.xlsx`, `…\Copos - Plástico\RAIOX_COPOS_PLASTICO_BD_20260222.xlsx`, `…\Squeeze - Garrafas - Metal\TABELA_UVDIG_CIL_UV_ROTATIVA_360.xlsx`.
- **Texto pronto para colar (L01):** "No cadastro do Gifts, plástico não recebe Laser Fiber (canetas e copos plásticos estão sem laser). 'Plástico laserável' só entra com FTPT validada em teste. O setup de silk e tampografia depende do material: metal R$ 200, plástico R$ 160, caneta R$ 170 por cor (custo, antes do ×2,15)."

#### C3-E-08 — MELHORIA — Regra "quantidade maior nunca custa menos no total" (anti-paradoxo)
- **Onde entra:** dossiê Gifts §3.4 (R10, preço aberto); conferência das tabelas.
- **O que os documentos dizem:**
  - A sacochila define a regra MAX_ENTRE_FAIXAS: o total de uma quantidade maior nunca fica abaixo do total da faixa anterior.
  - O raio-x da caneta plástica mostra a tabela UVDIG-CN-01 com a faixa 2 (R$ 0,40) mais cara que a faixa 1 (R$ 0,33), uma inversão que a regra pegaria.
- **Fontes:** `…\Sacochilas\CONSOLIDADO_GRAVACAO_SACOCHILA.md`; `…\Caneta - Plástica\RAIOX_CANETA_PLASTICA_BD_20260325.xlsx`.
- **Texto pronto para colar (§3.4):** "Toda tabela de gravação obedece à regra de não-inversão: o preço total de uma quantidade maior nunca é menor que o da quantidade menor, e o preço unitário não sobe quando a faixa sobe. Tabela que viole isso entra em conferência antes de valer (caso conhecido: UVDIG-CN-01)."

#### C3-E-09 — LACUNA — Automações de produto por fornecedor: o que cada fornecedor preenche e com que frequência
- **Onde entra:**
  - P18 (grupo de produção);
  - P21 (regras de compra do fornecedor);
  - dossiê Gifts (rotinas `process-pending-products`, novidades);
  - papel de cada sistema (Gifts = dono do produto).
- **O que os documentos dizem:**
  - **XBZ:**
    - o produto entra com Categoria "REVENDA", Grupo de produção "PRONTA ENTREGA – LISO" e Origem "IMPORTADO";
    - é preciso guardar quantidade mínima de venda, **regra de venda do fornecedor** (ex.: "múltiplos de 10", "mínimo 50 unidades"), prazo de fabricação/liberação, data e quantidade prevista de reposição **por cor**;
    - Asia Import tem preço diferente por cor.
  - **Spot:** preço de compra por faixa (5 faixas: 1/25/50/100/250).
  - **Frequências:**
    - Spot e Asia: catálogo 1×/dia à noite, estoque 1×/hora, status de pedido a cada 30 min;
    - o módulo de estoque (C3-E-06) diz 15 min. Divergem.
  - **Gatilho por categoria (fev/2026):** produto novo na categoria recebe as áreas de gravação sozinho.
    - O gatilho criava só 3 das 9 áreas.
    - Ele foi removido; hoje `fn_apply_print_profiles` copia do produto mais comum.
    - A R9.1 (04/12/2026) manda voltar à herança por categoria.
- **Fontes:**
  - `…\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\API - Xbz\API - XBZ - Luis - Automação.xlsx`
  - `…\API - Spot\API - Spot - Luis - Automação.xlsx`
  - `…\API - Asia Import\API - Asia Import - Luis - Automação.xlsx`
  - `…\000 - Tarefas - Luis\Campos - Produtos - Luis.xlsx`
  - `…\Campos - Variações - Produtos - Luis.xlsx`
  - `…\Squeeze - Garrafas - Metal\ANALISE_TRIGGER_AUTO_LINK_SQUEEZE_METAL.md`
  - `…\ARQUITETURA_TECNICAS_GRAVACAO_CATEGORIAS.docx`
- **Texto pronto para colar (P21):** "Cada produto guarda a regra de compra do fornecedor (mínimo por pedido, múltiplos, prazo de fabricação/liberação e reposição prevista por cor). Compras arredonda a quantidade comprada para cumprir essa regra antes de somar a sobra de +2%/+3%. Produto de revenda da XBZ entra como 'Pronta entrega – liso', o que define o grupo de produção no P18."

#### C3-E-10 — LACUNA — Regras do cadastro de produto que mexem no processo comercial
- **Onde entra:** Parte 6, Promo Gifts V4 (l.1395); P07; P21 (Comprador).
- **O que os documentos dizem:**
  - **Pedido mínimo de venda** lançado à mão, considerando o mínimo fabricado pelo fornecedor e o mínimo viável para faturar e gravar.
  - Campo **"Estado – faturamento – compra: por qual CNPJ vamos comprar o produto"**.
  - Fichas técnicas de gravação e de manuseio ligadas ao produto (antecessoras da FTPT).
  - "Lançamento" expira sozinho em 30 dias; "Promoção" exige data de fim (no banco, a restrição `chk_on_sale_requires_expires`).
  - Produto inativo exige motivo (descontinuou, em falta na importadora).
  - Até 5 fornecedores por produto (principal + 4).
  - Datas comemorativas ligadas por **cor** (ex.: squeeze rosa → Dia das Mulheres; verde → Sicoob), com campanha começando 30 dias antes.
- **Fontes:**
  - `…\000 - Tarefas - Luis\Cadastro - Produtos - Geral.xlsx`
  - `…\Campos - Produtos - Luis.xlsx`
  - `…\Promo Gifts\01 - Ideias e Requisitos\Badges - Etiquetas - Produtos\badge-system-docs.md`
  - `…\Promo Gifts\01 - Ideias e Requisitos\Funcionalidades\LEVANTAMENTO_EXAUSTIVO_DATAS_COMEMORATIVAS_COMPLETO.md`
- **Texto pronto para colar (Parte 6, Gifts):** "Regras de cadastro que afetam a venda: todo produto tem pedido mínimo de venda (o maior entre o mínimo do fornecedor e o mínimo viável para gravar e faturar), e o orçamento não aceita quantidade menor. Produto inativo precisa de motivo. Selo de lançamento vale 30 dias, e promoção sempre tem data de fim. O cadastro indica por qual CNPJ (polo GO ou SP) a compra é feita (confirmar com o dono)."

#### C3-E-11 — LACUNA — Preço do fornecedor "vencido" trava o orçamento até alguém confirmar
- **Onde entra:** P07 (Closer); P21 (Comprador confirma preço); dossiê Gifts §3.6.
- **O que os documentos dizem:**
  - Cada produto marca quando o preço foi **verificado** (não só alterado) no fornecedor.
  - Passado o limite (padrão de **60 dias**, ajustável em `/admin/validade-precos`), o card mostra o selo de preço defasado.
  - Estoque baixo é ≤ 10 unidades (Asia ≤ 50).
- **Evidência no repositório:** o orçamento bloqueia item defasado sem confirmação ("Use o botão 'Confirmar com fornecedor'…") em `~/projetos/Promo_Gifts_V4/src/hooks/quotes/stale-price-guard.ts:20-43`.
- **O que falta no manual:** não há regra no manual (grep "defasad" = 0).
- **Fonte:** `…\Promo Gifts\01 - Ideias e Requisitos\Badges - Etiquetas - Produtos\badge-system-docs.md`.
- **Texto pronto para colar (P07):** "Se o preço de um item não é conferido com o fornecedor há mais de 60 dias (prazo ajustável pelo admin), o Gifts não deixa fechar o orçamento até o vendedor clicar 'Confirmar com fornecedor' no item. Estoque baixo aparece com 10 unidades ou menos (50 na Asia Import)."

#### C3-E-12 — MELHORIA — Segredos guardados em arquivos comuns do servidor do Gifts
- **Onde entra:** Parte de segurança/TI (Analista de TI); regra "segredo nunca em documento".
- **O que os documentos dizem:**
  - segredo em `…\Promo Gifts\01 - Ideias e Requisitos\PROMPTS - CLAUDE - 03.docx` (chave de API de serviço de consulta de CNPJ, colada num prompt);
  - os arquivos `…\Promo Gifts\03 - APIs e Integrações\API - SUPABASE\CREDENCIAIS_ACESSO_COMPLETO.md` e `.md.pdf` são, pelo nome, um cofre de credenciais em pasta compartilhada (não abertos);
  - o plano de 08/08/2026 registra chave de API de gravação embutida no código público do site (`…\Promo Gifts\02 - Planos e Análises\PLANO_CORRECAO_100_ETAPAS_promo-gifts-v4.md`, achado 10).
- **Texto pronto para colar (segurança):** "Senha, token ou chave de API não ficam em documentos da rede (prompts, planilhas, 'credenciais completo'): ficam só no cofre de segredos do serviço. Chave que já esteve num arquivo compartilhado é trocada (rotacionada). Os arquivos do Gifts com credenciais na pasta '03 - APIs e Integrações' entram na lista de troca."


## 3. Cobertura arquivo a arquivo

Caminhos completos a partir de `\\192.168.1.200\Gestão\40 - SISTEMAS\`. Números = ordem da cópia em `srv/C3/mapa.tsv`.

### 3.1 Leitura direta (Fast Gravações 001–079, Loggi Flow 094–127, Promo Supply 275–308, instaladores excluídos)

| Nº | Caminho no servidor | Situação |
|---|---|---|
| 001 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\00 - Mudança - São Paulo - Fast Gravações\Aquisição - Fast Gravações - Urgente.xlsx` | lido integralmente; lista de compras/infraestrutura da mudança para SP, sem regra de processo |
| 002 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\00 - Mudança - São Paulo - Fast Gravações\Bancadas - Expedição\Bancada - Expedição.txt` | lido integralmente; lista de compras/infraestrutura da mudança para SP, sem regra de processo |
| 003 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\00 - Mudança - São Paulo - Fast Gravações\Bancadas - Expedição\Trilhos - Flowpack.txt` | lido integralmente; lista de compras/infraestrutura da mudança para SP, sem regra de processo |
| 004 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\00 - Mudança - São Paulo - Fast Gravações\Bancadas - Manuseio\Bancada - Manuseio.txt` | lido integralmente; lista de compras/infraestrutura da mudança para SP, sem regra de processo |
| 005 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\00 - Mudança - São Paulo - Fast Gravações\Equipamentos a serem enviados á SP.xlsx` | lido integralmente; lista de compras/infraestrutura da mudança para SP, sem regra de processo |
| 006 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\00 - Mudança - São Paulo - Fast Gravações\Instalação Elétrica - São Paulo.xlsx` | lido integralmente; lista de compras/infraestrutura da mudança para SP, sem regra de processo |
| 007 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\00 - Mudança - São Paulo - Fast Gravações\Lista Material Elétrico - Fast.xlsx` | lido integralmente; lista de compras/infraestrutura da mudança para SP, sem regra de processo |
| 008 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\00 - Mudança - São Paulo - Fast Gravações\Pintor - Pedreiro - Eletricista - Faxineira.xlsx` | lido integralmente; lista de compras/infraestrutura da mudança para SP, sem regra de processo |
| 009 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\00 - Mudança - São Paulo - Fast Gravações\Tarefas - Fast Gravações SP.xlsx` | lido integralmente; achados C3-F06, C3-F07, C3-F08 |
| 010 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\00 - Mudança - São Paulo - Fast Gravações\Tarefas diárias - Abner.xlsx` | lido integralmente; tarefas pessoais diárias, sem regra de processo |
| 011 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Assuntos a serem tratados com Leandro.docx` | lido integralmente; achado C3-F02 |
| 012 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Cursos e Treinamentos\Fiber Laser\Agenda de Treinamentos.xlsx` | lido integralmente; agenda de treinamento de máquina (1 linha), sem regra |
| 013 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Cursos e Treinamentos\Fiber Laser\Ezcad\EZCAD_2.10_software_Manual_pt (1).pdf` | lido: estrutura/cabeçalho — manual de software Ezcad (laser), sem regra da Promo |
| 014 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Cursos e Treinamentos\Fiber Laser\Ezcad\EZCAD_2.10_software_Manual_pt.pdf` | duplicata de 013 (mesmo conteúdo) — estrutura |
| 015 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Cursos e Treinamentos\Fiber Laser\Ezcad\FX2AL5IJDF2CX4L.pdf` | lido: estrutura/cabeçalho — manual de software Ezcad (laser), sem regra da Promo |
| 016 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Cursos e Treinamentos\Fiber Laser\Ezcad\Manual Sistema Ezcad.pdf` | lido: estrutura/cabeçalho — manual de software Ezcad (laser), sem regra da Promo |
| 017 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Cursos e Treinamentos\Fiber Laser\Ezcad\Manual-Ezcad2-8UNI-esp.pdf` | sem texto extraível (PDF imagem) — manual de software, estrutura pelo nome |
| 018 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Cursos e Treinamentos\Fiber Laser\Ezcad\Manual_EZCAD2.pdf` | lido: estrutura/cabeçalho — manual de software Ezcad (laser), sem regra da Promo |
| 019 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Fornecedores Peças de Reposição - Masterink SK-20.xlsx` | lido integralmente; lista de fornecedores de peças de reposição de máquina, sem regra |
| 020 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Modelagem\Manual para o cliente - LTP.pdf` | lido integralmente; achado C3-F01 |
| 021 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Fiber Laser.xlsx` | lido integralmente; lista de programas da Fiber Laser, sem regra |
| 022 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Sistemas - Modelagem - Gravação\Sistemas - Modelagem - Gravação.xlsx` | lido integralmente; lista de links de sistemas, sem regra |
| 023 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Fiber - Laser - Geral.xlsx` | lido integralmente; pipeline vazio (só cabeçalho) |
| 024 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Fiber - Laser - Studio.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 025 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Hot Stamping - Geral.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 026 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Hot Stamping - Studio.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 027 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Laser - CO2 - Geral.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 028 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Laser - CO2 - Studio.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 029 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Laser - UV - Geral.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 030 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Laser - UV - Studio.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 031 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Silk - Têxtil - Plano - Geral.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 032 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Silk - Têxtil - Plano - Studio.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 033 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Silk - Vinílico - Plano - Geral - Studio.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 034 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Silk - Vinílico - Plano - Geral.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 035 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Silk - Vinílico - Rotativo - Geral.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 036 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Silk - Vinílico - Rotativo - Studio.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 037 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Tampografia - Geral.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 038 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\Pipeline - Tampografia - Studio.xlsx` | lido integralmente; duplicata de 023 (pipeline vazio, só cabeçalho) |
| 039 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Manuseio e Embalagem\01 - Pipelines - Departamento - Manuseio e Embalagem\Pipeline - Manuseio e Embalagem - Individual.xlsx` | lido integralmente; achado C3-F03 (parte já em V6 A-09) |
| 040 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Manuseio e Embalagem\03 - Sistemas - Modelagem - Departamento - Manuseio e Embalagem\Sistemas - Modelagem - Manuseio e Embalagem.xlsx` | lido integralmente; lista de links de sistemas (= 098), sem regra |
| 041 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Funcionalidades\AUDITORIA_COMPLETA_FAST_GRAVA_ES.md` | lido por varredura; auditoria de código do Fast (15/03/2026), superada pelo dossiê Fast; sem regra do dono |
| 042 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Funcionalidades\AUDITORIA_COMPLETA_FAST_GRAVA_ES.md.pdf` | versão PDF/derivada de 041/043 — varredura |
| 043 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Funcionalidades\AUDITORIA_EXAUSTIVA_V2_FAST_GRAVA_ES.md` | lido por varredura; auditoria de código do Fast (15/03/2026), superada pelo dossiê Fast; sem regra do dono |
| 044 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Funcionalidades\AUDITORIA_EXAUSTIVA_V2_FAST_GRAVA_ES.md.pdf` | versão PDF/derivada de 041/043 — varredura |
| 045 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Funcionalidades\DOCUMENTACAO_TECNICA.md.pdf` | versão PDF/derivada de 041/043 — varredura |
| 046 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Avulsos 2025\MDFs - Tamanhos - Bancadas.xlsx` | lido integralmente; medidas de bancadas, sem regra |
| 047 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Bancada com Rodinha\Medidas.txt` | lido integralmente; medidas de bancadas, sem regra |
| 048 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Diversos 2025\Aquisições - Máquinas de Embalar.xlsx` | lido integralmente; orçamentos de máquinas de embalar, sem regra |
| 049 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Diversos 2025\Aquisições - Máquinas de Embalar2.xlsx` | lido integralmente; orçamentos de máquinas de embalar, sem regra |
| 050 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Diversos 2025\Botinhas - São Paulo.xlsx` | lido integralmente; lista de EPI por pessoa (dado pessoal: não reproduzido), sem regra |
| 051 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Diversos 2025\Envelopes Personalizados.xlsx` | lido integralmente; achado C3-F05 |
| 052 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Diversos 2025\Fast Gravações - Aquisições e Melhorias(Recuperado Automaticamente).xlsx` | lido integralmente; achados C3-F06, C3-F07 |
| 053 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Diversos 2025\Melhorias - Processos - Embalar - 2025.xlsx` | lido integralmente; achado C3-F05 |
| 054 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Diversos 2025\Pontos São Paulo - Locação.xlsx` | lido integralmente; pontos de locação em SP, sem regra |
| 055 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Embalagens\Sacos Plásticos\Tamanhos de Sacos Compros 19-09-2022.xlsx` | lido integralmente; tamanhos de sacos (2022), insumo para C3-F05 |
| 056 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Gestão da Produção SP 2025\00 - Estoque e Armazenamento - São Paulo - 2025.xlsx` | lido integralmente; achado C3-F04 |
| 057 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Gestão da Produção SP 2025\Listagem de Compras - Material Elétrico - 2025.xlsx` | lido integralmente; listas de compra de material elétrico/pneumático, sem regra |
| 058 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Gestão da Produção SP 2025\Listagem de Compras - Material Pneumático - 2025.xlsx` | lido integralmente; listas de compra de material elétrico/pneumático, sem regra |
| 059 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Gestão da Produção SP 2025\Rotina Diária - Cargos\Departamento - Gravação\00 - Coordenador - Gravação\Rotina Otimizada do Gerente de Produção em Fábrica de Brindes Personalizados 2.pdf` | lido por varredura; rotina genérica de "gerente de produção" escrita por IA, sem regra do dono |
| 060 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Gestão da Produção SP 2025\Rotina Diária - Cargos\Departamento - Gravação\00 - Coordenador - Gravação\Rotina Otimizada do Gerente de Produção em Fábrica de Brindes Personalizados.pdf` | lido por varredura; rotina genérica de "gerente de produção" escrita por IA, sem regra do dono |
| 061 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Gestão da Produção SP 2025\Rotina Diária - Cargos\Departamento - Gravação\00 - Coordenador - Gravação\Rotinas e Tarefas - Coordenador de Gravação.xlsx` | lido integralmente; 1 tarefa ("acompanhar a qualidade de cada studio"), coberta por C3-F02 |
| 062 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Gestão da Produção SP 2025\Rotina Diária - Cargos\Departamento - Gravação\00 - Coordenador - Gravação\gerente-producao-brindes-melhorado.md` | lido por varredura; rotina genérica de "gerente de produção" escrita por IA, sem regra do dono |
| 063 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Gestão da Produção SP 2025\Tarefas - 24-04-2025 - São Paulo.xlsx` | lido integralmente; lista de tarefas da mudança (24/04/2025), sem regra |
| 064 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Gravação 2022\JP Gravações\tabela 2021 atualizada.pdf` | lido integralmente; tabela de preços JP Gravações 2021 — achado C3-F10 |
| 065 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Gravação 2022\Marques Gravações\tabela 2021.pdf` | lido integralmente; tabela de preços Marques Gravações 2021 — achado C3-F10 |
| 066 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Gravação 2022\Oficina Criação\Tabela Oficina Criação 2021 - Janeiro.pdf` | lido integralmente; tabela Oficina Criação 2021 — achado C3-F10 |
| 067 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Projetos Serigrafia\gabarito-mesa-corrida.pdf` | sem texto extraível (PDF imagem) — gabarito de mesa, estrutura pelo nome |
| 068 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Projetos de Máquinas\#09 - Mesa de impressao corrida.pdf` | lido integralmente; projetos de mesas de serigrafia/LED UV, sem regra |
| 069 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Projetos de Máquinas\Projeto Mesa - Led UV.pdf` | lido integralmente; projetos de mesas de serigrafia/LED UV, sem regra |
| 070 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Projetos de Máquinas\Projeto Mesa Corrida de 6 Berços para Serigrafia.pdf-1.pdf` | lido integralmente; projetos de mesas de serigrafia/LED UV, sem regra |
| 071 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Projetos de Máquinas\Projeto de Mesa Led UV\Projeto_Mesa_-_Led_UV.pdf` | lido integralmente; projetos de mesas de serigrafia/LED UV, sem regra |
| 072 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Projetos de Máquinas\Projeto-Mesa-Linear-de-Parede-Para-Serigrafia.pdf` | lido integralmente; projetos de mesas de serigrafia/LED UV, sem regra |
| 073 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Resíduos a Processar 2024\19-09-2024\Manual Sistema Ezcad.pdf` | duplicata de 016 (manual Ezcad) |
| 074 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Resíduos a Processar 2024\AGROTAMA.docx` | lido integralmente; orçamento de equipamento, sem regra |
| 075 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Resíduos a Processar 2024\Lavador de Quadros 80×100.pdf` | sem texto extraível (PDF imagem) — projeto de lavador de quadros |
| 076 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Resíduos a Processar 2024\Teste ordem de serviço.pdf` | lido integralmente; modelo de etiqueta de O.S. (técnica + caixa + ticket), sem regra nova |
| 077 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Resíduos a Processar 2025\RESÍDUOS A PROCESSAR\PRECOS_GRAVACAO_METAL.xlsx` | lido integralmente; tabela de preços de gravação em metal — tratado no grupo E (C3-E-01) |
| 078 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Resíduos a Processar Joaquim\Manual de Instruções.pdf` | lido: estrutura/cabeçalho — manual de equipamento |
| 079 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\Produção\Resíduos a Processar Joaquim\Nova 6090 (3).pdf` | lido: estrutura/cabeçalho — manual de equipamento |
| 094 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Expedição\Departamento - Expedição - Recebimento (Entrada)\01 - Pipelines - Expedição - Recebimento\Pipeline - Expedição - Recebimento.xlsx` | lido integralmente; pipelines de Expedição/Logística ao cliente (V6 A-10/A-11 já resumiram) — achados C3-F11, C3-F12 |
| 095 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Expedição\Departamento - Expedição - Recebimento (Entrada)\03 - Sistemas - Modelagem - Expedição - Recebimento\Sistemas - Modelagem - Departamento - Expedição - Recebimento.xlsx` | NÃO ENCONTRADO no servidor (caminho inexistente/longo na cópia); dossiê Loggi registra a mesma falha |
| 096 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Expedição\Departamento - Expedição - Saída\01 - Pipelines - Departamento - Expedição - Saída\Pipeline - Expedição - Geral.xlsx` | lido integralmente; pipeline geral de Expedição, coberto pelo manual (4.8/4.12) |
| 097 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Expedição\Departamento - Expedição - Saída\01 - Pipelines - Departamento - Expedição - Saída\Pipeline - Expedição - Saída.xlsx` | lido integralmente; pipelines de Expedição/Logística ao cliente (V6 A-10/A-11 já resumiram) — achados C3-F11, C3-F12 |
| 098 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Expedição\Departamento - Expedição - Saída\03 - Sistemas - Modelagem - Departamento - Expedição - Saída\Sistemas - Modelagem - Departamento - Expedição - Saída.xlsx` | lido integralmente; lista de links (= 040), sem regra |
| 099 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Logística\01 - Pipelines - Logística\00 - Pipeline - Log - Cliente - Planejamento.xlsx` | lido integralmente; pipelines de Expedição/Logística ao cliente (V6 A-10/A-11 já resumiram) — achados C3-F11, C3-F12 |
| 100 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Logística\01 - Pipelines - Logística\00 - Pipeline - Log - Cliente - Tipo.xlsx` | lido integralmente; pipelines de Expedição/Logística ao cliente (V6 A-10/A-11 já resumiram) — achados C3-F11, C3-F12 |
| 101 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Logística\01 - Pipelines - Logística\01 - Pipeline - Log - Cliente - Transport - 01.xlsx` | lido integralmente; pipelines de Expedição/Logística ao cliente (V6 A-10/A-11 já resumiram) — achados C3-F11, C3-F12 |
| 102 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Logística\01 - Pipelines - Logística\02 - Pipeline - Log - Cliente - Transport - 02.xlsx` | lido integralmente; pipelines de Expedição/Logística ao cliente (V6 A-10/A-11 já resumiram) — achados C3-F11, C3-F12 |
| 103 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Logística\01 - Pipelines - Logística\Pipeline - Logística  - Cliente - BlablaCar.xlsx` | lido integralmente; pipelines de Expedição/Logística ao cliente (V6 A-10/A-11 já resumiram) — achados C3-F11, C3-F12 |
| 104 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Logística\01 - Pipelines - Logística\Pipeline - Logística - Cliente - Lalamove.xlsx` | lido integralmente; pipelines de Expedição/Logística ao cliente (V6 A-10/A-11 já resumiram) — achados C3-F11, C3-F12 |
| 105 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Logística\01 - Pipelines - Logística\Pipeline - Logística - Cliente - Pendências.xlsx` | lido integralmente; pipelines de Expedição/Logística ao cliente (V6 A-10/A-11 já resumiram) — achados C3-F11, C3-F12 |
| 106 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Logística\01 - Pipelines - Logística\Pipeline - Logística - Cliente - Ônibus.xlsx` | lido integralmente; pipelines de Expedição/Logística ao cliente (V6 A-10/A-11 já resumiram) — achados C3-F11, C3-F12 |
| 107 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Logística\02 - Card - Logística\00 - Card - Logística - Cliente.xlsx` | lido integralmente; campos do card de Logística (até 3 trechos, NF, ocorrências, status analítico/geral) — C3-F12 |
| 108 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Departamento - Logística\03 - Sistemas - Modelagem - Departamento - Logística\00 - Sistemas - Modelagem - Logística.xlsx` | lido integralmente; lista de opções de TMS, sem regra |
| 109 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\API-REFERENCE-COMPLETA.md` | lido por varredura; documento do ZAPP arquivado na pasta do Loggi — achado C3-F21 |
| 110 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\API-REFERENCE-COMPLETA.md.pdf` | versão PDF do .md anterior — varredura |
| 111 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\AUDITORIA-COMPLETA-LOGGI-FLOW.md` | lido por varredura; auditoria de código do Loggi (15/03/2026) — achado C3-F22 |
| 112 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\AUDITORIA-COMPLETA-LOGGI-FLOW.md.pdf` | versão PDF do .md anterior — varredura |
| 113 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\AUDITORIA-PROFUNDA-LOGGI-FLOW.md` | lido por varredura; auditoria de código do Loggi (15/03/2026) — achado C3-F22 |
| 114 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\AUDITORIA-PROFUNDA-LOGGI-FLOW.md.pdf` | versão PDF do .md anterior — varredura |
| 115 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\COMPONENTES-REACT-CATALOG.md` | lido por varredura; documento do ZAPP arquivado na pasta do Loggi — achado C3-F21 |
| 116 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\COMPONENTES-REACT-CATALOG.md.pdf` | versão PDF do .md anterior — varredura |
| 117 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\CRUD-18-MELHORIAS-PROFUNDO.md` | lido por varredura; documento do ZAPP arquivado na pasta do Loggi — achado C3-F21 |
| 118 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\CRUD-18-MELHORIAS-PROFUNDO.md.pdf` | versão PDF do .md anterior — varredura |
| 119 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\DATABASE-SCHEMA-COMPLETO.md` | lido por varredura; documento do ZAPP arquivado na pasta do Loggi — achado C3-F21 |
| 120 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\DATABASE-SCHEMA-COMPLETO.md.pdf` | versão PDF do .md anterior — varredura |
| 121 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\FLUXOS-PROCESSO-BPMN.md` | lido por varredura; documento do ZAPP arquivado na pasta do Loggi — achado C3-F21 |
| 122 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\FLUXOS-PROCESSO-BPMN.md.pdf` | versão PDF do .md anterior — varredura |
| 123 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\INTEGRACOES-COMPLETAS.md` | lido por varredura; documento do ZAPP arquivado na pasta do Loggi — achado C3-F21 |
| 124 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\INTEGRACOES-COMPLETAS.md.pdf` | versão PDF do .md anterior — varredura |
| 125 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\ZAPP-ESPECIFICACAO-TECNICA-COMPLETA-V2.md` | lido por varredura; documento do ZAPP arquivado na pasta do Loggi — achado C3-F21 |
| 126 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\01 - Ideias e Requisitos\Funcionalidades\ZAPP-ESPECIFICACAO-TECNICA-COMPLETA-V2.md.pdf` | versão PDF do .md anterior — varredura |
| 127 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\02 - Planos e Análises\WorkFlow - Logística.xlsx` | lido integralmente; cartões de coordenador (Compras/Logística) — sem regra nova além de C3-F14 |
| 275 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Compras\Compra-dos-produtos-do-pedido\Anotações.txt` | arquivo vazio |
| 276 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Compras\Compra-dos-produtos-do-pedido\BPMN\Compras - Compra dos itens do pedido.pdf` | sem texto extraível (PDF imagem do BPMN de Compras) — lido visualmente pela V6 (A-17) |
| 277 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Compras\Gravacao-cotacao-aprovacao\BPMN\Compras - Gravação da cotação à aprovação.pdf` | sem texto extraível (PDF imagem do BPMN de Compras) — lido visualmente pela V6 (A-17) |
| 278 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Compras\Organizacao-tarefas-manuseio\BPMN\Compras - Organização de tarefas para manuseio.pdf` | sem texto extraível (PDF imagem do BPMN de Compras) — lido visualmente pela V6 (A-17) |
| 279 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Compras\Organizacao-tarefas-manuseio\Observações.txt` | lido integralmente; ideia de Compras juntar itens de kit já no manuseio, sem regra nova |
| 280 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\00 - Departamento - Compras - Coordenação\Pipeline - Compras - Coordenador.xlsx` | lido integralmente; coberto pelo dossiê Supply e manual 4.6 (já citado) |
| 281 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\00 - Departamento - Compras - Coordenação\Pipeline - Compras - Pendências.xlsx` | lido integralmente; coberto por P43 |
| 282 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\01 - Departamento - Compras - Analista 01\Pipeline - Compras - Analista 01.xlsx` | lido integralmente; coberto (P22–P24) |
| 283 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\02 - Departamento - Compras - Logística e Insumos\Pipeline - Compras - Insumos.xlsx` | lido integralmente; pipeline vazio |
| 284 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\02 - Departamento - Compras - Logística e Insumos\Pipeline - Compras - Logística.xlsx` | lido integralmente; coberto (V6 A-19, P25–P27) |
| 285 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\02 - Departamento - Compras - Logística e Insumos\Pipeline - Logística - Compras.xlsx` | lido integralmente; coberto (V6 A-19, P25–P27) |
| 286 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\02 - Departamento - Compras - Logística e Insumos\Pipeline - Logística Externa - Compras.xlsx` | lido integralmente; coberto (V6 A-19, P25–P27) |
| 287 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\02 - Departamento - Compras - Logística e Insumos\Pipeline - Logística Interna - Compras.xlsx` | lido integralmente; coberto (V6 A-19, P25–P27) |
| 288 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\02 - Departamento - Compras - Logística e Insumos\Pipeline - Logística Interna - Lalamove.xlsx` | lido integralmente; achado C3-F14 (pipeline já em V6 A-18) |
| 289 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\03 - Sistemas - Modelagem - Compras\00 - Sistemas - Modelagem - Compras - Logística.xlsx` | lido integralmente; lista de links de sistemas/vídeos, sem regra |
| 290 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\Material - Diversos - Compras\Aquisicao-Materiais-Servicos.pdf` | lido integralmente; modelo genérico do HEFLO (não é processo da Promo), sem regra |
| 291 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\Material - Diversos - Compras\Cópia de Curso Processo de Compras - Fluxograma.pdf` | lido integralmente; fluxograma de curso genérico (não é processo da Promo), sem regra |
| 292 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Departamento - Compras\Sistemas - Vídeos - Compras.xlsx` | lido integralmente; lista de links de sistemas/vídeos, sem regra |
| 293 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Processo - Compras\DOCUMENTACAO_PROCESSOS_COMPRAS.md` | lido integralmente (já citado no dossiê Supply); achados C3-F15, C3-F16, C3-F17, C3-F18 |
| 294 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Processo - Compras\GUIA_RAPIDO_IMPORTACAO_HEFLO.md` | lido integralmente; guia de importação no HEFLO (ferramenta), sem regra |
| 295 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Processo - Compras\RESUMO_EXECUTIVO.md` | lido integralmente; resumo de 293, sem regra nova |
| 296 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\01 - Ideias e Requisitos\Processo - Compras\processos_compras.pdf` | lido integralmente (versão 2024 de 293, já citada); achados C3-F15, C3-F16, C3-F18 |
| 297 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\02 - Planos e Análises\AUDITORIA_COMPLETA_VIA_GITHUB_API.md` | lido por varredura; auditorias/funcionalidades do monorepo abandonado "unified-business-suite" — achado C3-F20 |
| 298 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\02 - Planos e Análises\AUDITORIA_COMPLETA_VIA_GITHUB_API.md.pdf` | versão PDF do .md anterior — varredura |
| 299 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\02 - Planos e Análises\AUDITORIA_NIVEL_CIRURGICO_UNIFIED_BUSINESS_SUITE.md` | lido por varredura; auditorias/funcionalidades do monorepo abandonado "unified-business-suite" — achado C3-F20 |
| 300 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\02 - Planos e Análises\AUDITORIA_NIVEL_CIRURGICO_UNIFIED_BUSINESS_SUITE.md.pdf` | versão PDF do .md anterior — varredura |
| 301 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\02 - Planos e Análises\FUNCIONALIDADES_COMPLETAS_UNIFIED_BUSINESS_SUITE.md` | lido por varredura; auditorias/funcionalidades do monorepo abandonado "unified-business-suite" — achado C3-F20 |
| 302 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\02 - Planos e Análises\FUNCIONALIDADES_COMPLETAS_UNIFIED_BUSINESS_SUITE.md.pdf` | versão PDF do .md anterior — varredura |
| 303 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\02 - Planos e Análises\Portal_Promo_Doc_BPMN.pdf` | lido integralmente (BPMN de 2023, já citado); achado C3-F19 |
| 304 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\02 - Planos e Análises\SISTEMA_COMPRAS_DOCUMENTACAO.md` | lido por varredura (já citado); documentação técnica do sistema de compras, sem regra nova |
| 305 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\02 - Planos e Análises\SUMARIO_EXECUTIVO_FUNCIONALIDADES.md` | lido por varredura; auditorias/funcionalidades do monorepo abandonado "unified-business-suite" — achado C3-F20 |
| 306 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\02 - Planos e Análises\SUMARIO_EXECUTIVO_FUNCIONALIDADES.md.pdf` | versão PDF do .md anterior — varredura |
| 307 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\02 - Planos e Análises\Tarefas - Léo - Pedidos.xlsx` | lido integralmente; pedidos de automação (cadastro atualizado, numeração, vendedor no card) já cobertos por Singu/Champions |
| 308 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply\02 - Planos e Análises\WorkFlow - Compras.xlsx` | lido integralmente (já citado); achado C3-F14 |
| — | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Instaladores - Cracker\Fiber Laser\EZCAD2_V2.14.11\EZCAD2 V2.14.11\plug\MultiPartMarkPART.txt` | EXCLUÍDO sem copiar: instalador de software crackeado, não é documento de planejamento |
| — | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Instaladores - Cracker\Fiber Laser\EZCAD2_V2.14.11\EZCAD2 V2.14.11\res\license.txt` | EXCLUÍDO sem copiar: instalador de software crackeado, não é documento de planejamento |
| — | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Instaladores - Cracker\Fiber Laser\EZCAD2_V2.14.11\EZCAD2 V2.14.11\res\license_en.txt` | EXCLUÍDO sem copiar: instalador de software crackeado, não é documento de planejamento |
| — | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Instaladores - Cracker\Fiber Laser\EZCAD_LITE_2.14.16_20210402\EZCAD_LITE_2.14.16(20210402)\RotateMark.txt` | EXCLUÍDO sem copiar: instalador de software crackeado, não é documento de planejamento |
| — | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Instaladores - Cracker\Fiber Laser\EZCAD_LITE_2.14.16_20210402\EZCAD_LITE_2.14.16(20210402)\cfglog.txt` | EXCLUÍDO sem copiar: instalador de software crackeado, não é documento de planejamento |
| — | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Instaladores - Cracker\Fiber Laser\EZCAD_LITE_2.14.16_20210402\EZCAD_LITE_2.14.16(20210402)\plug\MultiPartMarkPART.txt` | EXCLUÍDO sem copiar: instalador de software crackeado, não é documento de planejamento |
| — | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Instaladores - Cracker\Fiber Laser\EZCAD_LITE_2.14.16_20210402\EZCAD_LITE_2.14.16(20210402)\res\license.txt` | EXCLUÍDO sem copiar: instalador de software crackeado, não é documento de planejamento |
| — | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Instaladores - Cracker\Fiber Laser\EZCAD_LITE_2.14.16_20210402\EZCAD_LITE_2.14.16(20210402)\res\license_en.txt` | EXCLUÍDO sem copiar: instalador de software crackeado, não é documento de planejamento |
| — | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Instaladores - Cracker\Fiber Laser\ezcad_2.14.10_portugues\ezcad_2.14.10_portugues\Ezcad2.14.10(20180103)\RotateMark.txt` | EXCLUÍDO sem copiar: instalador de software crackeado, não é documento de planejamento |
| — | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Instaladores - Cracker\Fiber Laser\ezcad_2.14.10_portugues\ezcad_2.14.10_portugues\Ezcad2.14.10(20180103)\res\license.txt` | EXCLUÍDO sem copiar: instalador de software crackeado, não é documento de planejamento |
| — | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Instaladores - Cracker\Fiber Laser\ezcad_2.14.10_portugues\ezcad_2.14.10_portugues\Ezcad2.14.10(20180103)\res\license_en.txt` | EXCLUÍDO sem copiar: instalador de software crackeado, não é documento de planejamento |
| — | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Programas - Instaladores - Cracker\Light Burn\CrackeadoCompleto.com_LightBurn 1.6.01\Loader\Read.txt` | EXCLUÍDO sem copiar: instalador de software crackeado, não é documento de planejamento |

### 3.2 Parte C (309–414)


Prefixo dos caminhos: `\\192.168.1.200\Gestão\40 - SISTEMAS\`. Texto convertido em `~/projetos/_tmp/claude/manual/validacao/srv/C3/txt/NNN_*.txt`.
"Lido por estrutura + busca de termos de processo": o arquivo foi aberto, a estrutura (seções) foi lida e os trechos sobre pedido, prazo, status, cancelamento, limite, pagamento, frete, devolução, amostra e gravação foram lidos por inteiro; o resto é técnico (campos, código, exemplos de resposta).

| Nº | Caminho no servidor | Situação |
|---|---|---|
| 309 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA.docx` | lido por estrutura + busca de termos de processo (análise técnica da API gerada por IA, jan/2026); contém segredo — segredo neste caminho (não copiado) |
| 310 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\ASIA.txt` | excluído: arquivo de credenciais (não aberto) |
| 311 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\Chave de API.docx` | excluído: arquivo de credenciais (não aberto) |
| 312 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT-20260608T150547Z-3-001\DOC - ATUAL - CLAUDE - ASIA IMPORT\API_ASIA_IMPORT_DOCUMENTACAO_COMPLETA.xlsx` | lido por estrutura: abas e resumo (planilha de dados do catálogo Asia, 1.900 linhas); contém segredo — segredo neste caminho (não copiado) |
| 313 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT-20260608T150547Z-3-001\DOC - ATUAL - CLAUDE - ASIA IMPORT\BACKUP_SESSAO_ASIA_IMPORT_2025-11-30.md` | lido por estrutura + busca de termos de processo (backup de sessão de IA); contém segredo (login do portal) — segredo neste caminho |
| 314 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT-20260608T150547Z-3-001\DOC - ATUAL - CLAUDE - ASIA IMPORT\DOCUMENTACAO_COMPLETA_API_ASIA_IMPORT.md` | lido por estrutura + busca de termos de processo (documentação técnica da API); contém segredo — segredo neste caminho |
| 315 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT-20260608T150547Z-3-001\DOC - ATUAL - CLAUDE - ASIA IMPORT\DOCUMENTACAO_TECNICA_API_ASIA.md` | lido por estrutura + busca de termos de processo (documentação técnica da API); contém segredo — segredo neste caminho |
| 316 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT-20260608T150547Z-3-001\DOC - ATUAL - CLAUDE - ASIA IMPORT\INTEGRACAO_ASIA_IMPORT_PROMO_BRINDES.md` | lido por estrutura + busca de termos de processo; contém segredo — segredo neste caminho |
| 317 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT-20260608T150547Z-3-001\DOC - ATUAL - CLAUDE - ASIA IMPORT\PLANO_INTEGRACAO_ASIA_IMPORT.md` | lido integralmente nos trechos de processo ("Como compramos hoje", problemas, plano); demais trechos técnicos por estrutura |
| 318 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT-20260608T150547Z-3-001\DOC - ATUAL - CLAUDE - ASIA IMPORT\RESUMO_EXECUTIVO_ASIA_IMPORT.md` | lido por estrutura (resumo executivo em diagramas); contém segredo (login e senha do portal) — segredo neste caminho |
| 319 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT\API_ASIA_IMPORT_DOCUMENTACAO_COMPLETA.xlsx` | duplicata de 312 |
| 320 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT\BACKUP_SESSAO_ASIA_IMPORT_2025-11-30.md` | duplicata de 313 |
| 321 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT\DOCUMENTACAO_COMPLETA_API_ASIA_IMPORT.md` | duplicata de 314 |
| 322 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT\DOCUMENTACAO_TECNICA_API_ASIA.md` | duplicata de 315 |
| 323 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT\INTEGRACAO_ASIA_IMPORT_PROMO_BRINDES.md` | duplicata de 316 |
| 324 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT\PLANO_INTEGRACAO_ASIA_IMPORT.md` | duplicata de 317 |
| 325 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ATUAL - CLAUDE - ASIA IMPORT\RESUMO_EXECUTIVO_ASIA_IMPORT.md` | duplicata de 318 |
| 326 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ORIGINAL - ASIA IMPORT-20260608T150437Z-3-001\DOC - ORIGINAL - ASIA IMPORT\ASIA.txt` | excluído: arquivo de credenciais (não aberto) (duplicata de 310) |
| 327 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ORIGINAL - ASIA IMPORT-20260608T150437Z-3-001\DOC - ORIGINAL - ASIA IMPORT\Manual de Integração com a API da Asia Import.pdf` | lido integralmente (manual oficial da API Asia Import, Hangar Digital, 21/05/2025) |
| 328 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ORIGINAL - ASIA IMPORT\ASIA.txt` | excluído: arquivo de credenciais (não aberto) (duplicata de 310) |
| 329 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\DOC - ORIGINAL - ASIA IMPORT\Manual de Integração com a API da Asia Import.pdf` | duplicata de 327 |
| 330 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Asia Import\Manual de Integração com a API da Asia Import.pdf` | duplicata de 327 |
| 331 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\2026\webservice_spot.pdf` | lido integralmente (manual oficial do webservice Stricker Brasil v1.0, 2025) — listas de URL lidas por estrutura (só mudam o formato) |
| 332 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\ANALISE_COMPLETA_API_STRICKER.md` | lido por estrutura + busca de termos de processo (análise técnica de campos); contém segredo — segredo neste caminho |
| 333 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\ANALISE_COMPLETA_API_STRICKER.xlsx` | lido por estrutura: abas (planilha de campos/tabelas de personalização, 2.250 linhas) |
| 334 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\API_REFERENCE.md` | lido por estrutura + busca de termos de processo; lista de status divergente da oficial (ver C3-C04) |
| 335 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\API_STRICKER_DOCUMENTACAO_COMPLETA.md` | lido por estrutura + busca de termos de processo; lista de status divergente da oficial (ver C3-C04); contém segredo — segredo neste caminho |
| 336 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\BACKUP_CONVERSA_API_STRICKER_20251130.md` | lido por estrutura + busca de termos de processo (backup de conversa de IA); contém segredo — segredo neste caminho |
| 337 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\MAPEAMENTO_API_STRICKER.xlsx` | lido por estrutura: abas (mapeamento de campos); aba CREDENCIAIS_INFO contém segredo — segredo neste caminho |
| 338 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\MAPEAMENTO_API_STRICKER2.xlsx` | duplicata de 337 |
| 339 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\MAPEAMENTO_CAMPOS_API_STRICKER.md` | lido por estrutura + busca de termos de processo (mapeamento de campos) |
| 340 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\PLANO_IMPLEMENTACAO.md` | lido por estrutura + busca de termos de processo (plano de implementação) |
| 341 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\README.md` | lido integralmente (README do projeto Spot: fluxo atual manual e futuro) |
| 342 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\files (2)\ANALISE_COMPLETA_API_STRICKER.md` | duplicata de 332 |
| 343 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\files (2)\ANALISE_COMPLETA_API_STRICKER.xlsx` | duplicata de 333 |
| 344 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\files (2)\API_REFERENCE.md` | duplicata de 334 |
| 345 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\files (2)\API_STRICKER_DOCUMENTACAO_COMPLETA.md` | duplicata de 335 |
| 346 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\files (2)\BACKUP_CONVERSA_API_STRICKER_20251130.md` | duplicata de 336 |
| 347 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\files (2)\MAPEAMENTO_API_STRICKER.xlsx` | duplicata de 337 |
| 348 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\files (2)\MAPEAMENTO_CAMPOS_API_STRICKER.md` | duplicata de 339 |
| 349 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\files (2)\PLANO_IMPLEMENTACAO.md` | duplicata de 340 |
| 350 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\files (2)\README.md` | duplicata de 341 |
| 351 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\files (2)\stricker-api-ponto-acesso.docx` | lido integralmente (nota de ponto de acesso da API Stricker) |
| 352 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\files (2)\stricker-api-referencia-rapida.md` | lido integralmente (referência rápida Stricker) |
| 353 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\stricker-api-ponto-acesso.docx` | duplicata de 351 |
| 354 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\API - CLAUDE - SPOT\stricker-api-referencia-rapida.md` | duplicata de 352 |
| 355 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\Requisitos - API - Bitrix + Spot.xlsx` | lido integralmente (requisitos Bitrix + Spot, 8 linhas) |
| 356 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\spot_condicoes_comerciais2025_26_62715373968c97c5156215.pdf` | lido integralmente (Condições Comerciais SPOT 2025-26) |
| 357 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\spot_condicoes_condicoesgeraisvenda2024_25_21365379666e95b1e146d7.pdf` | lido integralmente (Condições Gerais de Venda SPOT 2024-25) |
| 358 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Spot\spot_prazos_personalizacoes2025_26_107033821468c97de0191b6.pdf` | lido integralmente (Prazos de personalização SPOT 2025-26 — mesmo conteúdo do trecho "Serviço de gravação" de 356, com a tabela repetida) |
| 359 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Só Marcas\ANALISE_EXAUSTIVA_API_SO_MARCAS_BD.md` | lido por estrutura + busca de termos de processo (análise técnica longa, 1.850 linhas, com SQL); contém segredo — segredo neste caminho |
| 360 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Só Marcas\ANALISE_EXAUSTIVA_API_SO_MARCAS_BD.md.pdf` | versão PDF de 359 |
| 361 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - Só Marcas\Especificação de API atualizada 2024.pdf` | lido integralmente (especificação oficial da API Só Marcas v1.0.2, 03/09/2024) |
| 362 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - XBZ\ANALISE_EXAUSTIVA_API_XBZ_v3.md` | lido por estrutura + busca de termos de processo (análise da API XBZ v3); contém segredo (token) — segredo neste caminho |
| 363 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - XBZ\ANALISE_EXAUSTIVA_API_XBZ_v3.md.pdf` | versão PDF de 362 (contém o mesmo segredo) |
| 364 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - XBZ\INTEGRACAO_API_XBZ_COMPLETA.md` | lido por estrutura + busca de termos de processo (documentação de integração XBZ × Bitrix, 2.500 linhas de código); contém segredo — segredo neste caminho |
| 365 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - XBZ\INTEGRACAO_API_XBZ_COMPLETA.md.pdf` | versão PDF de 364 (contém o mesmo segredo) |
| 366 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - XBZ\Requisitos - API - Bitrix + XBZ.xlsx` | lido integralmente (requisitos Bitrix + XBZ, 8 linhas) |
| 367 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - XBZ\XBZ.txt` | excluído: arquivo de credenciais (não aberto) |
| 368 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - XBZ\XBZ_API__GuiaIntegracao__V001 (1).pdf` | lido integralmente (guia oficial da API XBZ v001, Ruiztech, 01/08/2025) |
| 369 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\API - XBZ\XBZ_API__GuiaIntegracao__V001.pdf` | duplicata de 368 |
| 370 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Automação - União - Pontual - Brindes\Automação - União - Poontual - Brindes.docx` | lido integralmente (automação União/Pontual; campos de login e senha em branco) |
| 371 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Automação - União - Pontual - Brindes\TESTE 001.docx` | vazio (0 bytes; o dups.txt o casa com 075 só por ambos estarem vazios) |
| 372 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Automação - União - Pontual - Brindes\produtos-pontual.xls` | lido por estrutura: só a moldura HTML do Excel (os dados ficam em arquivo auxiliar "produtos-pontual_ficheiros" que não veio na conversão) |
| 373 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Direct Data\Cardapio_Direct_Data.pdf` | lido por estrutura: cardápio comercial de APIs de terceiro (Direct Data, dados cadastrais/crédito/compliance), sem processo da Promo |
| 374 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Produtos - Bitrix24\Analise_Variacoes_Produtos_COMPLETO.xlsx` | lido por estrutura (análise de variações do catálogo Bitrix, 55 linhas) |
| 375 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Produtos - Bitrix24\CAMPOS_CATALOGOS_25_27_COMPLETO.md` | lido por estrutura (dicionário de campos dos catálogos 25/27 do Bitrix) |
| 376 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Produtos - Bitrix24\CATALOGO_SECOES_CATEGORIAS_COMPLETO.md` | lido por estrutura (lista de seções/categorias do catálogo Bitrix) |
| 377 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Produtos - Bitrix24\CATALOGO_SECOES_CATEGORIAS_COMPLETO.xlsx` | lido por estrutura (planilha das seções/categorias do catálogo Bitrix) |
| 378 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Produtos - Bitrix24\Campos_Catalogos_25_27_COMPLETO.xlsx` | lido por estrutura (planilha de campos dos catálogos 25/27) |
| 379 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Produtos - Bitrix24\Catalogo_Produtos_Inventario_COMPLETO.xlsx` | lido por estrutura (resumo do catálogo/inventário Bitrix: 15.081 produtos, 591 fornecedores) |
| 380 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Produtos - Bitrix24\LEVANTAMENTO_CATALOGO_PRODUTOS_VARIACOES_INVENTARIO.md` | lido por estrutura + busca de termos de processo (levantamento do catálogo, SPAs de estoque e fornecedores do Bitrix) |
| 381 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Produtos - Bitrix24\files (2)\Analise_Variacoes_Produtos_COMPLETO.xlsx` | duplicata de 374 |
| 382 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Produtos - Bitrix24\files (2)\Catalogo_Produtos_Inventario_COMPLETO.xlsx` | duplicata de 379 |
| 383 | `Promo Supply\03 - APIs e Integrações\00 - API - Fornecedores\Produtos - Bitrix24\files (2)\LEVANTAMENTO_CATALOGO_PRODUTOS_VARIACOES_INVENTARIO.md` | duplicata de 380 |
| 384 | `Promo Supply\03 - APIs e Integrações\Asia Import - Api\ANALISE_EXAUSTIVA_API_ASIA_IMPORT_COMPLETA.docx` | duplicata de 309 |
| 385 | `Promo Supply\03 - APIs e Integrações\Asia Import - Api\asia-import-extension\asia-import-extension\COMO-INSTALAR.md` | lido integralmente (instalação da extensão de sessão do portal Asia Import) |
| 386 | `Promo Supply\03 - APIs e Integrações\Spot - Api\API_SPOT_STRICKER_v2_1.md` | lido por estrutura + busca de termos de processo (API SPOT v2.1, verificada em 03/03/2026: limites, status, maquetes); contém segredo — segredo neste caminho |
| 387 | `Promo Supply\03 - APIs e Integrações\Spot - Api\API_SPOT_STRICKER_v2_1.md.pdf` | versão PDF de 386 (contém o mesmo segredo) |
| 388 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Credencial - Api - Spot.txt` | excluído: arquivo de credenciais (não aberto) |
| 389 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Spot - MCP - V3\spot-extension\spot-extension\COMO-INSTALAR.md` | lido integralmente (instalação da extensão de sessão do portal SPOT) |
| 390 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Turbo Master - 02\SPOT_addendum_v6.md` | lido por estrutura + busca de termos de processo (adendo v6 do portal SPOT: 10 status de pedido) |
| 391 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Turbo Master - 02\SPOT_addendum_v6.md.pdf` | versão PDF de 390 |
| 392 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Turbo Master - 02\SPOT_analise_definitiva_v5.md` | lido por estrutura + busca de termos de processo (análise do portal SPOT v5) |
| 393 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Turbo Master - 02\SPOT_analise_definitiva_v5.md.pdf` | versão PDF de 392 |
| 394 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Turbo Master - 02\spotgifts_analise_cirurgica.md` | lido por estrutura + busca de termos de processo (análise do portal SPOT: amostra física, carrinho, bloqueio de conta) |
| 395 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Turbo Master - 02\spotgifts_analise_cirurgica.md.pdf` | versão PDF de 394 |
| 396 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Turbo Master - 02\spotgifts_analise_exaustiva.md` | lido por estrutura + busca de termos de processo (análise exaustiva do portal SPOT); contém senha de conta de portal — segredo neste caminho |
| 397 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Turbo Master - 02\spotgifts_analise_exaustiva.md.pdf` | versão PDF de 396 (mesmo conteúdo) |
| 398 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Turbo Master - 02\spotgifts_analise_real_v3.md` | lido por estrutura + busca de termos de processo (análise do portal SPOT v3) |
| 399 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Turbo Master - 02\spotgifts_analise_real_v3.md.pdf` | versão PDF de 398 |
| 400 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Turbo Master - 02\spotgifts_analise_tecnica_v4.md` | lido por estrutura + busca de termos de processo (análise técnica do portal SPOT v4: margem mínima 100%) |
| 401 | `Promo Supply\03 - APIs e Integrações\Spot - Api\Turbo Master - 02\spotgifts_analise_tecnica_v4.md.pdf` | versão PDF de 400 |
| 402 | `Promo Supply\03 - APIs e Integrações\Só Marcas - Api\DOC - ATUAL - CLAUDE - SÓ MARCAS-20260607T144153Z-3-001\DOC - ATUAL - CLAUDE - SÓ MARCAS\API_SO_MARCAS_CAMPOS_COMPLETOS_AUTOMACAO.md` | lido por estrutura + busca de termos de processo (campos da API Só Marcas); contém segredo — segredo neste caminho |
| 403 | `Promo Supply\03 - APIs e Integrações\Só Marcas - Api\DOC - ATUAL - CLAUDE - SÓ MARCAS-20260607T144153Z-3-001\DOC - ATUAL - CLAUDE - SÓ MARCAS\API_SO_MARCAS_ESPECIFICACAO_COMPLETA.xlsx` | lido por estrutura (planilha da especificação Só Marcas); contém segredo — segredo neste caminho |
| 404 | `Promo Supply\03 - APIs e Integrações\Só Marcas - Api\DOC - ATUAL - CLAUDE - SÓ MARCAS-20260607T144153Z-3-001\DOC - ATUAL - CLAUDE - SÓ MARCAS\BACKUP_CONVERSA_API_SO_MARCAS_2025-11-30.md` | lido por estrutura + busca de termos de processo (backup de conversa de IA); contém segredo — segredo neste caminho |
| 405 | `Promo Supply\03 - APIs e Integrações\Só Marcas - Api\DOC - ATUAL - CLAUDE - SÓ MARCAS-20260607T144153Z-3-001\DOC - ATUAL - CLAUDE - SÓ MARCAS\INTEGRACAO_API_SO_MARCAS_ESPECIFICACAO_TECNICA.md` | lido por estrutura + busca de termos de processo (especificação técnica Só Marcas × Bitrix); contém segredo — segredo neste caminho |
| 406 | `Promo Supply\03 - APIs e Integrações\Só Marcas - Api\DOC - ATUAL - CLAUDE - SÓ MARCAS-20260607T144153Z-3-001\DOC - ATUAL - CLAUDE - SÓ MARCAS\SO_MARCAS_PONTO_ACESSO_INTEGRACAO.md` | lido por estrutura + busca de termos de processo (questionário de descoberta, não preenchido) |
| 407 | `Promo Supply\03 - APIs e Integrações\Só Marcas - Api\sm-session-sync-v2\COMO-INSTALAR.md` | lido integralmente (instalação da extensão de sessão do portal Só Marcas) |
| 408 | `Promo Supply\03 - APIs e Integrações\Xbz - Api\Minha Xbz - Ruiz - Api - Turbo\ANALISE_DEFINITIVA_API_XBZ_v5.md` | lido por estrutura + busca de termos de processo (análise definitiva XBZ v5, 08/03/2026: pagamento, retirada, limites, venda mínima); contém segredo — segredo neste caminho |
| 409 | `Promo Supply\03 - APIs e Integrações\Xbz - Api\Minha Xbz - Ruiz - Api - Turbo\ANALISE_DEFINITIVA_API_XBZ_v5.md.pdf` | versão PDF de 408 (contém o mesmo segredo) |
| 410 | `Promo Supply\03 - APIs e Integrações\Xbz - Api\Minha Xbz - Ruiz - Api - Turbo\ANALISE_EXAUSTIVA_API_XBZ_v4.md` | lido por estrutura + busca de termos de processo (análise XBZ v4); contém segredo — segredo neste caminho |
| 411 | `Promo Supply\03 - APIs e Integrações\Xbz - Api\Minha Xbz - Ruiz - Api - Turbo\ANALISE_EXAUSTIVA_API_XBZ_v4.md.pdf` | versão PDF de 410 (contém o mesmo segredo) |
| 412 | `Promo Supply\03 - APIs e Integrações\Xbz - Api\Minha Xbz - Ruiz - Api - Turbo\Site - Minha Xbz - Credenciais.txt` | excluído: arquivo de credenciais (não aberto) |
| 413 | `Promo Supply\03 - APIs e Integrações\Xbz - Api\XBZ_API_NOVIDADES_E_MELHORIAS_2026-11.md` | lido integralmente nos trechos de processo (§1 resumo e §3 mudanças da XBZ em nov/2026); trechos de código por estrutura |
| 414 | `Promo Supply\LEIA-ME.txt` | lido integralmente (LEIA-ME da pasta Promo Supply) |

### 3.3 Parte D (080–093, 128–216)


| Nº | Caminho no servidor | Situação |
|---|---|---|
| 080 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove - Ajustes - Hernanne - Final.xlsx` | lido integralmente (aba Ajustes, status geral/detalhado, erros, troca de motorista) |
| 081 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove - Ajustes - Hernanne.xlsx` | lido integralmente (versão anterior de 080, só aba Ajustes) |
| 082 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove\API - Lalamove - Ajustes - Hernanne.xlsx` | lido integralmente (quase igual a 081; difere em 3 linhas de campo da API) |
| 083 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove\API - Lalamove - Campos.xlsx` | lido integralmente |
| 084 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove\API - Lalamove - Fontes.xlsx` | lido integralmente (lista de links de documentação) |
| 085 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove\Order-Report_en_783514191_2025-09-27_2025-09-27.xlsx` | lido integralmente (cabeçalho do relatório de pedidos, sem linhas; nota sobre taxa de cancelamento) |
| 086 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove\tutorial.pdf` | lido integralmente (tutorial Postman 2021, API v2) |
| 087 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove\v3_Tutorial.pdf` | lido integralmente (tutorial Postman 2022, API v3) |
| 088 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove\v3_Webhook_v1.3.pdf` | lido integralmente (webhook v1.3; a v1.4 só acrescenta ORDER_EDITED) |
| 089 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove\v3_Webhook_v1.4 (1).pdf` | lido integralmente (webhook v1.4) |
| 090 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove\v3_Webhook_v1.4.pdf` | duplicata de 089 |
| 091 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove\~$API - Lalamove - Ajustes - Hernanne.xlsx` | excluído: arquivo temporário do Office |
| 092 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove\~$API - Lalamove - Campos.xlsx` | excluído: arquivo temporário do Office |
| 093 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Lalamove\03 - APIs e Integrações\API - Lalamove\~$Order-Report_en_783514191_2025-09-27_2025-09-27.xlsx` | excluído: arquivo temporário do Office |
| 128 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Integração - Transportadoras.xlsx` | lido integralmente (lista de transportadoras e links de API) |
| 129 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - JadLog\api_integracao.pdf` | lido integralmente (manual técnico da API JadLog; sem regra operacional nova) |
| 130 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\API Previsão de entrega e ocorrência - Final.pdf` | lido integralmente; traz um token de exemplo no cabeçalho de autorização (segredo, não copiado) |
| 131 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\Abrangência STANDARD - Setembro 2025 (SP-CAPITAL (B))  57 Colunas.xlsx` | lido por estrutura: tabela de cobertura por faixa de CEP (53.645 linhas; colunas CEP, município, base, risco, prazo, tipo de atendimento) |
| 132 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\Anexo A.docx` | lido integralmente (modelo em branco de acordo de dados pessoais/LGPD da Total Express) |
| 133 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\CPS - Transporte de Mercadorias - Embarcadores 14.07 (22)_Padrão Regional (1).docx` | lido integralmente (contrato-modelo de transporte da Total Express, em branco) |
| 134 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\CPS - Transporte de Mercadorias - Embarcadores 14.07 (22)_Padrão Regional.docx` | duplicata de 133 |
| 135 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\Manual de Sinistros Total Express 2025.pdf` | lido integralmente |
| 136 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\Manual_CalculoFrete_ICS_Webservice_V2.pdf` | lido integralmente (manual técnico de cálculo de frete) |
| 137 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\Manual_EDI_ICS_Webservice_V24.pdf` | lido integralmente (manual técnico de envio de remessas e rastreio; anexo com 100+ status) |
| 138 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\Proposta Comercial Total Express (1).pdf` | lido integralmente (proposta comercial em branco, sem razão social) |
| 139 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\Proposta Comercial Total Express.pdf` | duplicata de 138 |
| 140 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API - Total Express\Total Express (1).docx` | lido integralmente: acordo de dados preenchido por OUTRA empresa (operador logístico de terceiros), não é da Promo; contém CPF de pessoas (não copiado) |
| 141 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\API Previsão de entrega e ocorrência - Final.pdf` | duplicata de 130 |
| 142 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\Manual_CalculoFrete_ICS_Webservice_V2.pdf` | duplicata de 136 |
| 143 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\Manual_EDI_ICS_Webservice_V24.pdf` | duplicata de 137 |
| 144 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\Sistema - Cotação - Fretes.xlsx` | lido integralmente (5 links de agregadores de frete) |
| 145 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\api_integracao.pdf` | duplicata de 129 |
| 146 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\00 - API - Transportadoras\~$API - Integração - Transportadoras.xlsx` | excluído: arquivo temporário do Office |
| 147 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Braspress - Api\Braspress - Api - V1\BRASPRESS_MCP_GUIA_RAPIDO.md` | lido integralmente; contém credencial de produção da Braspress (segredo, não copiado) |
| 148 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Braspress - Api\Braspress - Api - V1\braspress-mcp-server\ANALISE_EXAUSTIVA_API_BRASPRESS.md` | lido integralmente; contém credencial de produção da Braspress (segredo, não copiado) |
| 149 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Braspress - Api\Braspress - Api - V1\braspress-mcp-server\INSTALL.md` | lido integralmente (instruções de instalação) |
| 150 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Braspress - Api\Braspress - Api - V1\files\BRASPRESS_MCP_GUIA_RAPIDO.md` | duplicata de 147 |
| 151 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Braspress - Api\Braspress - Api - V1\files\braspress-mcp-server\braspress-mcp-server\ANALISE_EXAUSTIVA_API_BRASPRESS.md` | duplicata de 148 |
| 152 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Braspress - Api\Braspress - Api - V1\files\braspress-mcp-server\braspress-mcp-server\INSTALL.md` | duplicata de 149 |
| 153 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\MapBox - Api\MAPBOX_ANALISE_TECNICA_EXAUSTIVA.md` | lido por estrutura: manual técnico longo da plataforma MapBox (sem processo); contém token de exemplo |
| 154 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\MapBox - Api\MAPBOX_ANALISE_TECNICA_EXAUSTIVA.md.pdf` | versão PDF de 153 |
| 155 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\MapBox - Api\MAPBOX_DOCUMENTO_DEFINITIVO.md` | lido por estrutura: documento técnico MapBox (Parte I) + análise da conta igual a 157 (Parte II); contém token público da conta (segredo, não copiado) |
| 156 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\MapBox - Api\MAPBOX_DOCUMENTO_DEFINITIVO.md.pdf` | versão PDF de 155 |
| 157 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md` | lido integralmente (conta MapBox no plano gratuito; recomendações de segurança); contém token público (segredo, não copiado) |
| 158 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md.pdf` | versão PDF de 157 |
| 159 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA.md2.pdf` | duplicata de 158 (versão PDF de 157) |
| 160 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\MapBox - Api\MAPBOX_PROMOBRINDES_ANALISE_INTERNA2.md.pdf` | duplicata de 158 (versão PDF de 157) |
| 161 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\MapBox - Api\MapBox - Credenciais - Api.txt` | excluído: arquivo de credenciais (não aberto) |
| 162 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\MapBox - Api\mapbox_analise_tecnica.docx` | lido por estrutura: análise técnica MapBox (docx, 603 linhas; sem processo) |
| 163 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Melhor Envio - Api\MELHOR_ENVIO_REFERENCIA_TECNICA_DEFINITIVA.md` | lido integralmente; contém token da Cloudflare (segredo, não copiado) |
| 164 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Melhor Envio - Api\Melhor Envio - Credenciais - Api.txt` | excluído: arquivo de credenciais (não aberto) |
| 165 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\RELATORIO_PARCEIROS_RODONAVES.md` | lido integralmente (relatório de parceiros Rodonaves); traz contatos de gestores (não copiados) |
| 166 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\RELATORIO_TERCEIROS_RODONAVES.md` | lido por estrutura + conclusões (lista de 206 empresas terceirizadas) |
| 167 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\Terceirizados_Rodonaves.xlsx` | lido por estrutura: planilha-lista de parceiros (624 linhas) |
| 168 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\entregaveis\RELATORIO_PARCEIROS_RODONAVES.md` | duplicata de 165 |
| 169 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\entregaveis\parceiros_rodonaves_completo.csv` | lido por estrutura: CSV de 328 unidades; contém CPF e telefone de gestores (não copiados) |
| 170 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\entregaveis\terceirizados_rodonaves.csv` | lido por estrutura: CSV de 222 unidades terceirizadas; contém CPF de gestores (não copiados) |
| 171 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files (1)\RELATORIO_TERCEIROS_RODONAVES.md` | duplicata de 166 |
| 172 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files (1)\Terceirizados_Rodonaves.xlsx` | duplicata de 167 |
| 173 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files (1)\rte_terceiros.csv` | lido por estrutura: CSV de 206 empresas (CNPJ, unidades, UF) |
| 174 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files11\RELATORIO_TERCEIROS_RODONAVES.md` | duplicata de 166 |
| 175 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files11\Terceirizados_Rodonaves.xlsx` | duplicata de 167 |
| 176 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files11\rte_terceiros.csv` | duplicata de 173 |
| 177 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files1\PARCEIROS_RODONAVES_ULTIMATE.csv` | lido por estrutura: CSV enriquecido com situação na Receita e RNTRC |
| 178 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files1\RELATORIO_EXECUTIVO_v2.md` | lido integralmente (relatório executivo 2.0 com alertas de conformidade) |
| 179 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files\RELATORIO_PARCEIROS_RODONAVES.md` | duplicata de 165 |
| 180 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files\parceiros_rodonaves\entregaveis\RELATORIO_PARCEIROS_RODONAVES.md` | duplicata de 165 |
| 181 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files\parceiros_rodonaves\entregaveis\parceiros_rodonaves_completo.csv` | duplicata de 169 |
| 182 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files\parceiros_rodonaves\entregaveis\terceirizados_rodonaves.csv` | duplicata de 170 |
| 183 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files\parceiros_rodonaves_completo.csv` | duplicata de 169 |
| 184 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\files\terceirizados_rodonaves.csv` | duplicata de 170 |
| 185 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\parceiros_rodonaves_completo.csv` | duplicata de 169 |
| 186 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\rte_terceiros.csv` | duplicata de 173 |
| 187 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Levantamento - Terceirizados\terceirizados_rodonaves.csv` | duplicata de 170 |
| 188 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Rodonaves - MCP - Versão 01\ANALISE_DEFINITIVA_API_RODONAVES.md` | lido por estrutura: análise longa da API Rodonaves (conteúdo consolidado em 195) |
| 189 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Rodonaves - MCP - Versão 01\ANALISE_DEFINITIVA_API_RODONAVES.md.pdf` | versão PDF de 188 |
| 190 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Rodonaves - MCP - Versão 01\ANALISE_PROFUNDA_API_RODONAVES.md` | lido por estrutura: análise longa da API Rodonaves (conteúdo consolidado em 195) |
| 191 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Rodonaves - MCP - Versão 01\ANALISE_PROFUNDA_API_RODONAVES.md.pdf` | versão PDF de 190 |
| 192 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Rodonaves - MCP - Versão 01\ANALISE_TECNICA_COMPLETA_API_RODONAVES.md` | lido por estrutura: análise longa da API Rodonaves (conteúdo consolidado em 195) |
| 193 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Rodonaves - MCP - Versão 01\ANALISE_TECNICA_COMPLETA_API_RODONAVES.md.pdf` | versão PDF de 192 |
| 194 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Rodonaves - MCP - Versão 01\Analise_Exaustiva_API_Rodonaves_Transportes.docx` | lido por estrutura: análise da API Rodonaves (docx); contém token de acesso (segredo, não copiado) |
| 195 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Rodonaves - MCP - Versão 01\RODONAVES_API_ANALISE_UNIFICADA.md` | lido por estrutura + seções de processo (fluxo cotação→coleta→rastreio→comprovante, 113 ocorrências, EDI, cancelar/reagendar coleta); contém senha (segredo, não copiado) |
| 196 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Rodonaves - MCP - Versão 01\RODONAVES_API_ANALISE_UNIFICADA.md.pdf` | versão PDF de 195 |
| 197 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Rodonaves - MCP - Versão 02\RODONAVES_MCP_DOCUMENTACAO_COMPLETA.md` | lido integralmente nas seções de processo (10 a 13: códigos, regras de parado/atrasado, uso real, processos) e por estrutura no resto; contém senhas e token (segredo, não copiado) |
| 198 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Rodonaves - MCP - Versão 04\RODONAVES_MCP_v6.9.0_DOC_COMPLETA.md` | lido por estrutura: documentação das ferramentas do MCP Rodonaves v6.9.0 |
| 199 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\03 - APIs e Integrações\Rodonaves - Api\Rodonaves - MCP - Versão 04\files\RODONAVES_MCP_v6.9.0_DOC_COMPLETA.md` | duplicata de 198 |
| 200 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Abrangencia-Buslog-Novembro21-1.xlsx` | lido por estrutura: tabela de cobertura Buslog (nov/2021; origem/destino, prazo em dias úteis, coleta/entrega/balcão) |
| 201 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Mini Danfe\NT2020.004 - DANFE_SIMPLIFICADO v1.00.pdf` | lido integralmente |
| 202 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Mini Danfe\fab - manual de usuário - danfe simplificada.pdf` | lido integralmente (manual de software de armazém de terceiros sobre DANFE simplificado) |
| 203 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar 2024\19-09-2024\ARMAZENAGEM (1) (1).pdf` | vazio ou só imagem (texto extraído ilegível: fonte codificada) |
| 204 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar 2024\19-09-2024\ARMAZENAGEM (1).pdf` | duplicata de 203 |
| 205 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar 2024\19-09-2024\ARMAZENAGEM (2).pdf` | duplicata de 203 |
| 206 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar 2024\19-09-2024\Pré Aviso de Valores - S00249296.pdf` | lido integralmente (pré-aviso de chegada de importação; contém dados bancários de terceiro, não copiados) |
| 207 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar 2025\Expedição - 14-07-2025.xlsx` | lido integralmente (planilha diária de Expedição, 14/07/2025) |
| 208 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar 2025\Logísitica - 14-07-2025.xlsx` | lido integralmente (planilha diária de Logística, 14/07/2025) |
| 209 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar 2025\Pendências - 14-07-2025.xlsx` | lido integralmente (planilha diária de Pendências, 14/07/2025) |
| 210 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar 2025\order_receipt_3328678049603551953.pdf` | lido integralmente (recibo de corrida Lalamove, 26/09/2025) |
| 211 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar Joaquim\CTC-Mapa Geral_Atualizado_23-02-24.pdf` | vazio ou só imagem (nenhum texto extraído; o dups.txt o iguala a 075 só porque os dois estão vazios) |
| 212 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar Joaquim\Dados Cadastrais Imperio Cargas novo  (4).pdf` | lido integralmente (ficha cadastral de transportadora; contém dados bancários, não copiados) |
| 213 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar Joaquim\dacte182937PTE[1]182937.pdf` | lido integralmente (DACTE rodoviário, abr/2024) |
| 214 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar Joaquim\embarque gru 13.05.24 fábio.pdf` | lido integralmente (CT-e aéreo Natal→Guarulhos com retirada, mai/2024) |
| 215 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\Resíduos a Processar Joaquim\embarque renan 24.04.24 001.pdf` | lido integralmente (CT-e aéreo Natal→Guarulhos com retirada, abr/2024) |
| 216 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Loggi Flow\Logística\filiais_eucatur_cargas.pdf` | vazio ou só imagem |

### 3.4 Parte E (217–274)


| Nº | Caminho do servidor | Situação |
|---|---|---|
| 217 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Caneta - Plástica\RAIOX_CANETA_PLASTICA_BD_20260325.xlsx` | lido (raio-x: estrutura e conclusões) → C3-E-01, 07, 08 |
| 218 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Copos - Metal\RAIOX_COPOS_METAL_BD_20260222.xlsx` | lido (raio-x) → C3-E-07 |
| 219 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Copos - Plástico\RAIOX_COPOS_PLASTICO_BD_20260222.xlsx` | lido (raio-x) → C3-E-07 |
| 220 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Sacochilas\CONSOLIDADO_GRAVACAO_SACOCHILA.md` | lido integral → C3-E-01, 02, 08 |
| 221 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Sacochilas\CONSOLIDADO_GRAVACAO_SACOCHILA.xlsx` | planilha equivalente a 220 (mesmo conteúdo) |
| 222 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\ANALISE_TRIGGER_AUTO_LINK_SQUEEZE_METAL.md` | lido → C3-E-09 |
| 223 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\ANALISE_TRIGGER_AUTO_LINK_SQUEEZE_METAL.md.pdf` | versão PDF de 222 |
| 224 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\ARQUITETURA_TECNICAS_GRAVACAO_CATEGORIAS.docx` | lido → C3-E-09 (técnica por categoria; R9 de dez/2026 prevalece) |
| 225 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\BRIEFING_LOVABLE_AGRUPAMENTO_AREAS.md.pdf` | lido → C3-E-02 |
| 226 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\DOC_REFERENCIA_TECNICAS_SQUEEZE_METAL_COMPLETA.md` | lido integral → C3-E-01, 03, 04, 07 |
| 227 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\DOC_REFERENCIA_TECNICAS_SQUEEZE_METAL_COMPLETA.md.pdf` | versão PDF de 226 |
| 228 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\PRECOS_GRAVACAO_METAL (1).xlsx` | lido → C3-E-01, 03, 04 |
| 229 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\PRECOS_GRAVACAO_METAL.xlsx` | duplicata de 077 |
| 230 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\RAIOX_SQUEEZE_METAL_BD_20260222.xlsx` | lido (raio-x) → C3-E-04 |
| 231 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\SERIUV_CIL_01_TABELA_PRECOS.xlsx` | lido → C3-E-03, 04 |
| 232 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\TABELA_FIBER_PL_01_LASER_PLANO.xlsx` | lido → C3-E-03, 04 |
| 233 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\TABELA_UVDIG_CIL_UV_ROTATIVA_360.xlsx` | lido → C3-E-04, 07 |
| 234 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Metal\UVDIG_PL_01_TABELA_PRECOS.xlsx` | lido → C3-E-04 |
| 235 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Plásticos\PRECOS_PLASTICO_SERIUV_CIL.xlsx` | lido (plástico: custos menores; UV igual ao metal) → C3-E-07 |
| 236 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Plásticos\PRECOS_PLASTICO_UVDIG_CIL.xlsx` | lido (UV plástico = metal) — sem achado próprio |
| 237 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Plásticos\PRECOS_PLASTICO_UVDIG_PL.xlsx` | lido (UV plano plástico = metal) — sem achado próprio |
| 238 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\00 - Gravação - Produtos - Categoria\Squeeze - Garrafas - Plásticos\RAIOX_SQUEEZE_PLASTICO_BD_20260222.xlsx` | lido (raio-x, parcial suficiente: 22 produtos, 9 áreas) — sem achado próprio |
| 239 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\Badges - Etiquetas - Produtos\badge-system-docs.md` | lido → C3-E-10, 11 |
| 240 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\Funcionalidades\LEVANTAMENTO_EXAUSTIVO_DATAS_COMEMORATIVAS_COMPLETO.md` | lido (estrutura) → C3-E-10 |
| 241 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\Funcionalidades\LEVANTAMENTO_EXAUSTIVO_DATAS_COMEMORATIVAS_COMPLETO.md.pdf` | versão PDF de 240 |
| 242 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\PROMPTS - CLAUDE - 03.docx` | lido; segredo em \\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\01 - Ideias e Requisitos\PROMPTS - CLAUDE - 03.docx (não copiado) → C3-E-12; resto são prompts sem regra de processo |
| 243 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\API - Asia Import\API - Asia Import - Luis - Automação.xlsx` | lido → C3-E-09 |
| 244 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\API - Spot\API - Spot - Luis - Automação.xlsx` | lido → C3-E-09 |
| 245 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\API - Spot\Catlogo_Spot_2025-26.pdf` | catálogo: só estrutura (índice por família, legenda de técnicas, "sem quantidade mínima" em linha específica) — sem achado |
| 246 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\API - Spot\Coletar Informações do Catálogo da Spot.docx` | lido (lista de dados a coletar do catálogo Spot) — sem achado próprio |
| 247 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\API - Só Marcas - Luis - Automações.xlsx` | lido (contém abas da XBZ: status de pedido e ajustes) → C3-E-09 |
| 248 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\API - Só Marcas\Catálogo Institucional SMRevenda500.pdf` | vazio / só imagem (28 bytes de texto) |
| 249 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\API - Xbz\API - XBZ - Luis - Automação.xlsx` | lido → C3-E-09 |
| 250 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Automação - Produtos - Luis.xlsx` | lido (perguntas em aberto: cores, tamanhos, fotos, mesmo produto em vários fornecedores, kits) → C3-E-09 |
| 251 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Banco de Dados - Produtos - Supabase - DropBox.xlsx` | duplicata de 247 |
| 252 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Componentes - Produtos.xlsx` | planilha vazia |
| 253 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Cores - Produtos.xlsx` | lido (grupo/variação/nuance e grupo comercial de cor por cliente; coberto pela R6 de dez/2026) — sem achado próprio |
| 254 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Datas Comemorativas - Produtos.xlsx` | lido (lista de datas) → C3-E-10 |
| 255 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Embalagens - Produtos.xlsx` | lido (lista de embalagens) — sem achado próprio |
| 256 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Gênero - Produtos.xlsx` | lido (lista de gêneros) — sem achado próprio |
| 257 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Material e Substratos - Produtos.xlsx` | lido (grupos de material) — sem achado próprio |
| 258 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Personalização - Produtos.xlsx` | lido → C3-E-03 |
| 259 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Peso - Produtos.xlsx` | planilha vazia |
| 260 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Produto - Campos - Criados .xlsx` | lido (campos manuais; categoria REVENDA automática) → C3-E-09 |
| 261 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Produtos - Geral.xlsx` | lido → C3-E-10 |
| 262 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Público Alvo - Produtos.xlsx` | lido (lista de público-alvo) — sem achado próprio |
| 263 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Tags (Etiquetas) - Produtos.xlsx` | lido (lista de tags) — sem achado próprio |
| 264 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Cadastro - Tamanhos - Produtos.xlsx` | lido (lista de tamanhos) — sem achado próprio |
| 265 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Campos - Produtos - Luis.xlsx` | lido → C3-E-09, 10 |
| 266 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\000 - Tarefas - Luis\Campos - Variações - Produtos - Luis.xlsx` | lido → C3-E-09 |
| 267 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\ANALISE_EXAUSTIVA_CATEGORIAS_BD_2026-02-08.md` | lido → C3-E-05 |
| 268 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\ANALISE_EXAUSTIVA_CATEGORIAS_BD_2026-02-08.md.pdf` | versão PDF de 267 |
| 269 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\Módulo - Acompanhamento Estoque e Preço - Fornecedor\modulo_historico_estoque.md` | lido integral → C3-E-06 |
| 270 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\Módulo - Acompanhamento Estoque e Preço - Fornecedor\modulo_historico_estoque_preco_fornecedor.docx` | docx equivalente a 269 |
| 271 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\02 - Planos e Análises\PLANO_CORRECAO_100_ETAPAS_promo-gifts-v4.md` | lido (auditoria técnica de 08/08/2026: deploy, cron, CI; sem regra de processo) → C3-E-12 (chave no bundle) |
| 272 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\03 - APIs e Integrações\API - SUPABASE\AUTOMACAO_PROCESSAMENTO_PRODUTOS.md.pdf` | lido integral (técnico; só marcadores de credencial, sem segredo real) — sem achado |
| 273 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\03 - APIs e Integrações\API - SUPABASE\CREDENCIAIS_ACESSO_COMPLETO.md` | excluído: arquivo de credenciais (não aberto) |
| 274 | `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\03 - APIs e Integrações\API - SUPABASE\CREDENCIAIS_ACESSO_COMPLETO.md.pdf` | excluído: arquivo de credenciais (não aberto) |
