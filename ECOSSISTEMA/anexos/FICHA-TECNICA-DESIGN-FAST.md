# ANEXO — FICHA TÉCNICA PRODUTO × TÉCNICA E A INTEGRAÇÃO PROMO DESIGN V2 → FAST GRAVAÇÕES V2

> Pedidos do dono (06/12/2026): (1) "integração entre o Promo Design e o Fast Gravações, onde todas as peculiaridades devem ser
> registradas e informadas: qual tinta usar, cor da tinta, como fazer a coloração da tinta, quantas demãos no caso de silk; no caso de
> laser deve vir também a configuração do sistema/máquina de laser"; (2) "essa ficha técnica precisa ser **por produto × técnica de
> personalização**". Este anexo desenvolve as duas ideias. Passos da jornada: P07 (orçamento), P20 (O.S.), P29 (triagem),
> P31 (agendamento), P32/P32b (gravação), P33 (manuseio).

## 1. A ideia em três camadas

| Camada | O que é | Quantas existem | Quem mantém |
|---|---|---|---|
| **1. Ficha Técnica Produto × Técnica (FTPT)** | "Como se grava **este produto** com **esta técnica**": material, preparo, gabarito, locais e áreas, tinta indicada, tela, demãos, cura, configuração da máquina de laser, tempo por peça, perda esperada, alertas | **Uma por par produto × técnica** (com linhas por local de gravação e por cor do produto quando o resultado muda) | Dono do dado: **Promo Gifts V4** (DD-37, aprovado 06/12/2026), acessível a todos os sistemas. A parte de produção é preenchida e validada pelos líderes técnicos do Fast; tintas e configurações de máquina vêm da biblioteca do Fast |
| **2. O.S. do item** | A FTPT do produto × técnica vendidos **mais só o que é deste pedido**: arte, Pantone do cliente, fórmula da cor, local escolhido, quantidades, quem aprova a primeira peça, peculiaridades do pedido | Uma por item do pedido | **Promo Design V2** |
| **3. Registro de produção** | O que o Fast **realmente** usou, perdas, fotos e o que precisa mudar na FTPT | Um por lote gravado | **Fast Gravações V2** |

O ganho: o conhecimento de "como gravar este produto" é registrado **uma vez** e reaproveitado em todo pedido. A O.S. não precisa
repetir tinta, tela, demãos ou configuração do laser: herda da FTPT e só acrescenta o que é do cliente. Cada lote melhora a ficha.

## 2. Quem é dono de quê (sem duplicar)

| Informação | Dono | Os outros |
|---|---|---|
| Produto, locais de gravação, técnicas permitidas por local, nº máximo de cores, preço | **Promo Gifts V4** (já existe: `product_group_location_techniques`, `product_component_location_techniques`) | Design e Fast leem |
| **FTPT** (todos os detalhes de cada produto × técnica) | **Promo Gifts V4** (DD-37, aprovado 06/12); a parte de produção é preenchida e validada pelos líderes técnicos do Fast | Todos os sistemas que precisam leem (Design copia na O.S.; Fast lê na máquina; Supply usa o % a mais) |
| Biblioteca de **tintas**, **fórmulas de cor** (Pantone × tinta), **configurações das máquinas** (perfis e arquivos de configuração, ex.: laser), telas, clichês, gabaritos e onde estão | **Fast Gravações V2** (DD-37, aprovado 06/12) | A FTPT do Gifts e a O.S. apontam para itens dela |
| Máquinas (patrimônio, manutenção) | **Promo Finance V2**, módulo Patrimônio (RN-32) | Fast lê; agenda bloqueia máquina parada |
| **O.S. do item** e as **cópias das O.S. fechadas** (cada versão) | **Promo Design V2** (DD-37, aprovado 06/12) | Fast recebe por evento |
| Pantone, logos, manual de marca e demais informações do cliente | **SINGU**, no cadastro da empresa (DD-38, decidido 06/12) | Gifts, Design, Fast e Champions leem |
| **Registro de produção**: parâmetros realmente usados, perdas, fotos, receita aprovada do cliente | **Fast Gravações V2** (DD-37, aprovado 06/12) | Design, Gifts (proposta de ajuste da FTPT) e Champions recebem por evento |
| Operador habilitado em cada técnica, EPI | **DP V3** | Fast lê para liberar quem opera |
| Compra de tintas, telas e insumos | **Promo Supply V2** (solicitação interna, RN-32) | Fast pede quando o estoque de insumo baixa |

## 3. Camada 1 — a Ficha Técnica Produto × Técnica (FTPT)

### 3.1 Parte comum (toda técnica)

- **Chave:** `gifts_produto_id` × `gifts_tecnica_id`; dentro dela, uma linha por **local de gravação** do produto e, quando o resultado
  muda, por **cor/variação do produto** (ex.: laser no alumínio anodizado azul × preto; silk em produto escuro pede branco por baixo).
- **Situação da ficha:** *validada* (pode vender sem aviso) · *em teste* (pode vender com aviso de prazo maior; a primeira peça, que toda O.S. tem — DD-39 —, serve também para acertar a ficha) ·
  *não recomendada* (o Gifts não oferece essa técnica nesse produto) · versão, quem validou e quando.
- **Substrato exato:** material (PP, PE, ABS, alumínio anodizado, aço inox, inox pintado epóxi, vidro, porcelana, madeira, couro
  sintético, algodão, poliéster…), acabamento (fosco, brilho, emborrachado) e **preparo** (limpeza com álcool isopropílico, flambagem
  para PP/PE, primer).
- **Por local:** área máxima L × A em mm, posição-padrão (ponto de referência, distância das bordas, rotação), foto do local,
  **gabarito/dispositivo** (código e onde está), nº máximo de cores (já existe no Gifts).
- **Arte:** espessura mínima de traço e menor texto legível para essa técnica nesse material; nº máximo de cores; se precisa de cor
  de base.
- **Quantidade a mais** (regra do dono, 06/12/2026): +2% na maioria; **+3% em vidro e porcelana**; a FTPT guarda o percentual do produto,
  e o Supply usa esse número para calcular quanto comprar.
- **Tempo:** preparação (setup) e tempo por peça → agenda (P31) e prazo prometido ao cliente.
- **Perda esperada** nesse produto × técnica (referência para o limite de 2%, RN-13).
- **Tolerâncias:** posição ± mm, diferença de cor aceita, o que conta como defeito.
- **Alertas do produto:** lista marcável + texto + fotos (ex.: "superfície curva", "risca fácil", "tinta não pode encostar na tampa",
  "rosca atrapalha o rodo").
- **Depois da gravação:** tempo de cura antes de manusear; cuidados no manuseio e embalagem (P33).
- **Fotos de referência:** peça gravada aprovada em cada local.

### 3.2 Parte específica da técnica (obrigatória para a ficha ficar *validada*)

Os campos específicos de **cada uma das 79 técnicas de personalização** (laser de fibra, MOPA, CO₂, UV, verde, rotativo; serigrafia
plana, cilíndrica, têxtil, UV, vitrificável, epóxi; tampografia; hot stamping, relevo, sublimação, heat transfer, DTF têxtil, DTF UV;
impressão UV digital, DTG; bordado, patches; decalque, jateamento; metal, madeira, couro, papel, resinas e outras), com materiais
compatíveis, arte, equipamento e insumos, parâmetros com unidade e faixa de referência, preparo, testes, tempos, segurança e alertas,
estão em **`anexos/FICHAS-POR-TECNICA.md`**. Aquele anexo é a lista única de campos: a FTPT de cada produto × técnica usa o bloco da
técnica correspondente. As faixas lá são referência de mercado, a validar pelo líder técnico na primeira peça.

### 3.3 Como criar milhares de fichas sem travar a venda

O catálogo tem milhares de produtos; não dá para preencher todas as fichas antes de vender. Por isso:

1. **Ficha-mãe por grupo:** uma FTPT por **grupo de produto × técnica** (ex.: "squeeze de alumínio × laser de fibra"), usando os grupos
   que o Gifts já tem (`product_group_location_techniques`). Todo produto do grupo herda; o produto só guarda o que difere.
2. **Sob demanda:** primeira venda de um produto × técnica sem ficha → a ficha nasce *em teste*, o Fast faz a 1ª peça, registra os
   parâmetros e o líder técnico **valida**. Daí em diante, todo pedido usa a ficha validada.
3. **Prioridade:** os produtos × técnicas mais vendidos são preenchidos primeiro (o Gifts tem o histórico de orçamentos).

## 4. Camada 2 — o que a O.S. acrescenta à FTPT

- **Identificação:** nº da O.S., `champions_pedido_id`, item, cliente (`singu_empresa_id`), produto (`gifts_produto_id`), técnica,
  **versão da FTPT usada**.
- **Local escolhido** (entre os da FTPT) e tamanho da gravação dentro da área máxima.
- **Arte final:** arquivo vetorial (versão e data), fontes em curvas, conferida contra o traço mínimo da FTPT; mockup aprovado pelo
  cliente (quem e quando).
- **Cores do cliente:** lidas do cadastro do cliente no **Singu** (DD-38) — Pantone (C ou U) de cada cor, ordem de impressão, e a **fórmula da cor** tirada da biblioteca do Fast para a
  tinta que a FTPT indica (bases e % em peso, gramas para o lote). Cor nova → o Fast formula, registra e a fórmula fica na biblioteca.
- **Quantidades** (regra do dono, 06/12/2026): peça lisa = **vendida** + **liberada pela triagem** para personalização; peça fabricada =
  O.S. já com **+2%** para o fabricante; controle de a gravar, boas, perdas e sobra (destino registrado).
- **Quem aprova a primeira peça:** toda O.S. tem primeira peça; vendedor e coordenador de design aprovam sempre; **"o cliente também aprova"** sim/não, herdado do pedido (cliente pediu — RN-12; demais casos na DD-40) (regra do dono, 06/12/2026 — DD-39).
- **Peculiaridades deste pedido** (texto + fotos), além dos alertas que já vêm da FTPT.
- **Manuseio/embalagem**, kit, identificação da caixa.

O Design **não consegue fechar** a O.S. se: a FTPT estiver *não recomendada*; a arte violar traço mínimo, nº de cores ou área máxima;
faltar Pantone; faltar quantidade liberada pela triagem (peça lisa).

## 5. Como a informação anda (linha do tempo)

1. **Orçamento (Gifts, P07):** o vendedor só vê as técnicas com FTPT *validada* ou *em teste* para aquele produto; *em teste* mostra
   aviso de prazo maior.
2. **O.S. (Design, P20):** a Arte-Final abre a O.S. do item; o sistema **traz a FTPT** do produto × técnica e, se o cliente já comprou
   o mesmo produto × técnica, a **receita aprovada** da última vez. A Arte-Final só completa a camada 2.
3. **Aceite técnico (Fast, antes do P31):** o líder da técnica lê e **aceita** ou **devolve** ao Design com motivo (`os.devolvida`).
4. **Preparação (Fast):** pesagem e mistura da cor com registro e foto da prova de cor no próprio produto; tela/clichê; arquivo
   carregado na máquina de laser; insumo faltando → pedido interno ao Supply.
5. **Primeira peça (Fast, P32 — toda O.S.; regra do dono, 06/12/2026 — DD-39):** o técnico grava uma peça; o líder confere com o
   mockup e a FTPT e a **registra no Fast** (foto, quem aprovou, quando); o **Zapp** avisa o vendedor e o coordenador de design, que
   **aprovam sempre**; quando o pedido marca, o **cliente também aprova** pelo Champions/Zapp, com foto (RN-12; DD-40). Só depois o
   lote começa. **Reprovada** → ajuste (cor, posição, parâmetro), nova peça e motivo registrado. No fabricado (P24) e na gravação
   externa (P32b) a peça é feita pelo fornecedor ou pela gravadora e a foto entra pelo Supply no mesmo registro do Fast.
   Eventos: `gravacao.primeira_peca_pronta` (Fast → Design, Champions) · `primeira_peca.aprovada` / `primeira_peca.reprovada`.
6. **Produção:** o operador registra os parâmetros **reais**; se diferiu da FTPT, diz o quê e por quê; perdas com motivo (até 2%,
   RN-13); fotos do lote.
7. **Fechamento:** `gravacao.concluida` (boas, perdas, parâmetros reais, fotos) e **receita aprovada do cliente** (FTPT versão X +
   fórmula da cor + arte) para a recompra.
8. **Melhoria da ficha:** se o lote mostrou que a FTPT precisa mudar (ex.: 2 demãos em vez de 1), o Fast envia **proposta de ajuste**;
   o líder técnico aprova e nasce a **nova versão** da FTPT. Ficha *em teste* passa a *validada* aqui.

**Eventos:** `ftpt.validada` / `ftpt.versionada` (Gifts → Design, Fast) · `os.fechada` (Design → Fast, com FTPT + camada 2 + arquivos) ·
`os.aceita` / `os.devolvida` (Fast → Design) · `gravacao.agendada` · `gravacao.setup_aprovado` · `gravacao.iniciada` ·
`gravacao.primeira_peca_pronta` · `primeira_peca.aprovada` / `primeira_peca.reprovada` · `gravacao.concluida` · `receita.aprovada` · `ftpt.ajuste_proposto` (Fast → Gifts) · status de cada um na linha do tempo do pedido no
Champions.

## 6. Melhorias além da ideia original

1. **A venda já sabe o que a fábrica consegue fazer:** técnica sem ficha validada aparece com aviso; técnica não recomendada nem
   aparece.
2. **Custo real da gravação** por produto × técnica (tinta por peça, tempo de máquina, perda esperada) para conferir a margem do
   orçamento.
3. **Compra certa:** o Supply calcula a quantidade a comprar com o percentual da FTPT (+2% ou +3%).
4. **Biblioteca de fórmulas de cor:** Pantone × tinta, com consumo por peça; avisa Compras antes de a tinta acabar.
5. **Receita do cliente:** recompra sai idêntica, sem depender da memória do operador.
6. **Conferência automática da arte** contra traço mínimo, nº de cores e área máxima da FTPT.
7. **Estoque de telas, clichês e gabaritos** ligado à FTPT e ao cliente; descarte com prazo definido.
8. **Fotos obrigatórias** em três momentos: prova de cor, primeira peça, lote final.
9. **Sem papel:** a ficha abre num tablet na máquina pelo QR do volume (RN-33); nada é impresso (DD-07).
10. **Só opera quem é habilitado** naquela técnica (DP V3); EPI por técnica (laser, solventes).
11. **Máquina em manutenção não recebe agenda** (Patrimônio do Finance).
12. **Rastreio do lote de tinta:** defeito numa tinta mostra quais pedidos a usaram.
13. **Versões:** toda mudança de FTPT ou de O.S. gera nova versão; a anterior fica guardada e o Fast é avisado.

## 7. O que já existe no código (conferido em 06/12/2026, só leitura)

| Item | Estado | Evidência |
|---|---|---|
| Produto × local × técnica com nº máximo de cores, código composto e imagem do local | **[CONSTRUÍDO]** (base para a FTPT; sem parâmetros de produção) | `Promo_Gifts_V4/supabase/migrations/20251214204856_…sql` (`product_group_location_techniques`), `20251214202150_…sql` (`product_component_location_techniques`) |
| Cadastro de técnicas no Gifts (nome, código, descrição, multiplicador de custo) | **[CONSTRUÍDO]** | `Promo_Gifts_V4/supabase/migrations/20250103080000_complete_schema.sql` (`personalization_techniques`) |
| O.S. com técnica, área, cores da arte, arquivo, mockup, quantidade | **[CONSTRUÍDO, SEM TESTE]** de ponta a ponta com o Fast | `Promo_Design_V2/supabase/migrations/20260317181517_…sql` (`service_orders`) |
| Quantidade comprada, quantidade liberada, "aprovar primeira peça" na O.S. | **[PARCIAL]** — quantidades digitadas à mão como texto (`qtd_compra`, `qtd_liberada`), sem ligação com Supply nem triagem do Estoki; "aprovar primeira peça" é só uma caixa sim/não, desmarcada por padrão (`aprovar_primeira_peca`), que pela DD-39 precisa passar a dizer "o cliente também aprova" e vir do pedido | mesma migration (`:30-32`); tela `ServiceOrder.tsx:760-778,795` (registro MUDANCAS-E3) |
| Registro e aprovação da primeira peça (foto, quem aprovou, quando) | **[A CONSTRUIR]** no Fast — nenhuma ocorrência de "piloto" nem de "primeira peça" na `main` de 06/12/2026; base possível: inspeção de qualidade do lote com fotos e aprovado/rejeitado, que não é por O.S. | `Fast_Gravacoes_V2/supabase/migrations/20251220142015_2e9cca54-f820-43ff-b527-c074f79eebb4.sql:52` (`lot_quality_inspections`) |
| Técnica e peculiaridades na O.S. | **[PARCIAL]** — técnica em texto livre (`technique`), peculiaridade num campo de texto (`gravacao_detalhe`), sem ligação com o cadastro de técnicas do Gifts | mesma migration |
| Arte ligada à O.S. | **[PARCIAL]** — `art_asset_id` existe; o envio ao Fast vai sem o arquivo (validação V2) | migrations de `service_orders` |
| Fila de envio Design → Fast | **[CONSTRUÍDO, SEM TESTE]** — `os_webhook_queue` no Design e `webhook-handler` no Fast | `Promo_Design_V2/supabase/migrations`, `Fast_Gravacoes_V2/supabase/functions/webhook-handler` |
| Fast: técnicas, máquinas, trabalhos, perdas, paradas de máquina | **[CONSTRUÍDO]** como cadastro básico — técnica só com nome, cor e tempo de preparação; máquina só com código, nome e técnica | `Fast_Gravacoes_V2/supabase/migrations/20260508…sql` (`techniques`, `machines`, `jobs`), `production_losses`, `machine_downtime` |
| FTPT (tinta, demãos, tela, cura, configuração do laser, gabarito, tempo, perda esperada), biblioteca de fórmulas de cor, receita aprovada, aceite/devolução da O.S., versões da ficha | **[A CONSTRUIR]** — nenhum campo nem tabela no Gifts, no Design ou no Fast | busca por tinta, demão, Pantone, malha, potência, velocidade e frequência nas migrations dos três repositórios |

## 8. Ordem de construção recomendada

1. **Gifts:** a FTPT ligada às tabelas produto × local × técnica que já existem, com ficha-mãe por grupo, situação (validada / em teste /
   não recomendada), versões e o papel "Líder técnico" do Fast como único editor da parte de produção.
2. **Fast:** biblioteca de insumos e fórmulas de cor; tela do líder técnico para preencher/validar FTPT.
3. **Design:** O.S. que traz a FTPT e a receita do cliente, com só a camada 2 para preencher e as travas de fechamento; quantidades
   ligadas ao Supply (vendida / a comprar) e ao Estoki (liberada pela triagem).
4. **Eventos** `os.fechada` completo (com arquivos) e `os.aceita` / `os.devolvida`.
5. **Fast:** tela do operador com a ficha, parâmetros reais, fotos, perdas; `gravacao.concluida`, `receita.aprovada`,
   `ftpt.ajuste_proposto`.
6. **Gifts:** orçamento mostrando só técnicas com ficha validada ou em teste.
7. **Carga inicial:** fichas-mãe dos grupos e dos produtos × técnicas mais vendidos.

## 9. Decisões do dono (06/12/2026)

| # | Decisão | Situação |
|---|---|---|
| DD-37 | Ficha produto × técnica no **Gifts**, com todos os detalhes e acessível a todos; biblioteca de tintas, fórmulas e configurações das máquinas no **Fast**; registro de produção no **Fast**; cópias das O.S. fechadas no **Design** | **Aprovada** |
| DD-38 | Pantone, logos e informações de marca do cliente no **Singu**, acessíveis a todos | **Decidida** (substitui a recomendação "Design") |
| DD-39 | Toda O.S. tem aprovação da primeira peça, feita e registrada no **Fast**. Aprovam sempre o vendedor e o coordenador de design; o cliente também aprova nos casos definidos (substitui a versão "só fichas *em teste* e lotes grandes") | **Aprovada** (regra do dono, 06/12/2026) |
| DD-40 | Em quais casos o cliente também aprova a primeira peça? Recomendação: cliente pediu (RN-12), primeira compra, cor/Pantone crítico da marca, fabricado sob medida, ficha *em teste*, valor acima de um limite; o vendedor marca no pedido e o Design herda na O.S. | **Pendente** (Parte 10) |
