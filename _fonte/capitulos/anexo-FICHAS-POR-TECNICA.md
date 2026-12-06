# ANEXO — FICHAS POR TÉCNICA DE PERSONALIZAÇÃO (parte específica da FTPT)

> Pedido do dono (06/12/2026): ter a Ficha Técnica Produto × Técnica (FTPT) para **todas** as técnicas de personalização que
> existem — "seja exaustivo e minucioso". Este anexo **substitui a tabela curta do §3.2** de
> `anexo-FICHA-TECNICA-DESIGN-FAST.md`. A parte comum a toda ficha (produto, local, área, gabarito, quantidade a mais, tempo,
> perda, tolerâncias, alertas, fotos) continua no §3.1 daquele anexo.

## Como ler este anexo

- **Uma ficha por técnica**, no mesmo molde de 12 blocos: o que é · onde a Promo faz · materiais · arte · equipamento e insumos ·
  **parâmetros da FTPT** · preparo · testes de qualidade · tempos e perda · segurança · alertas · fontes.
- O bloco 6 (**parâmetros da FTPT**) diz **quais campos** a ficha daquela técnica deve ter, com unidade e uma **faixa típica de
  referência**. Essas faixas são **REFERÊNCIA DE MERCADO**, tiradas de fichas de fabricantes e guias técnicos (com o link ao
  lado). **Não são ordem de produção.** O líder técnico do Fast valida o número certo **na primeira peça** e grava esse número na
  FTPT do produto; a partir daí vale o que ele gravou. Quando a ficha da tinta, fita, filme ou máquina realmente usada disser outra
  coisa, **vale a ficha do fabricante**.
- "A medir no Fast" = não achamos fonte confiável; o número nasce da primeira peça e do registro de produção (camada 3).
- **"Primeira peça"** neste anexo é a de **toda O.S.** (regra do dono, 06/12/2026 — DD-39): feita antes do lote e registrada no Fast com
  foto; aprovam sempre o vendedor e o coordenador de design, e o cliente nos casos marcados no pedido (RN-12; DD-40). Nenhuma ficha
  dispensa a primeira peça; "lote piloto" e "amostra aprovada" citados em fichas são testes a mais, não a substituem.
- **Onde a Promo faz** usa só evidência interna (Bitrix, Fast, Design, Gifts, cadastros Vision360, tabelas de gravadoras, manual de
  Artes). Funil por máquina no Bitrix é indício forte de produção interna, mas **o número físico de máquinas é NÃO VERIFICADO**.
- Técnicas que a Promo **não faz por dentro** (bordado, pins de metal, adesivo resinado, peças moldadas…) também têm ficha: nelas a
  FTPT vira a **ficha de especificação para a gravadora ou o fabricante** — o que pedir e o que conferir no recebimento (P32b).
- Códigos entre parênteses (`LASER`, `SVP`, `FB01`…) são os nomes que a técnica já tem no Gifts, no Fast, no Bitrix ou no
  cadastro Vision360, para a FTPT ligar ao que já existe.

## 1. Índice das técnicas

Legenda — **Dentro** = feita no Fast (gráfica interna) · **Fora** = gravadora ou fabricante · **Dentro + Fora** = as duas coisas
acontecem · **NÃO VERIFICADO** = sem prova de onde é feita. Fontes: [BX] Bitrix24 (`_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`
linhas 150-151 e 461-471) · [FG] dicionário de técnicas do Fast (migrations `20251212212803_…`, `20261124111000_…`) · [DS] lista de
técnicas da O.S. no Design (`src/features/service-orders/types.ts:76-94`) · [GF] catálogo de técnicas do Gifts (`C_personalizacao.md`
§2.2; migration `20261205160000_…`) · [MG] regras do dono por categoria (`02-MODELOS-DE-GRAVACAO.md`) · [GE] lista de serviços do Fast
ditada pelo dono (Acervo, 04/01/2026) · [GR] tabelas de gravadoras externas (Acervo, mar/2026) · [V360] cadastro Vision360 ·
[VG] vaga de operador de tampografia (Acervo, 17/06/2026) · [DQ] POP de queima de decalque (rascunho, 06/12/2026).
Caminhos completos no fim do anexo (§14).

| ID | Técnica | Família | Dentro / Fora | Materiais principais | Usa na Promo hoje? (fonte) |
|---|---|---|---|---|---|
| L01 | Laser de fibra (Q-switch) | Laser | Dentro + Fora | Inox, alumínio anodizado, latão, metal pintado | **Sim** — Fiber FB01–04 [BX]; `fiber-laser` [FG]; O.S. [DS]; `LASER` ativa [GF]; gravadoras [GR] |
| L02 | Laser de fibra MOPA | Laser | NÃO VERIFICADO | Inox (cor), alumínio (preto), plásticos | NÃO VERIFICADO — nenhuma fonte diz se a fibra é MOPA |
| L03 | Laser CO₂ | Laser | Dentro + Fora | Madeira, bambu, couro, cortiça, acrílico, papel | **Sim** — LC01–02 [BX]; `laser-co2` [FG]; [DS]; `LASER_CO2` [GF]; 4 gravadoras [GR] |
| L04 | Laser UV (355 nm) | Laser | Dentro + Fora | Vidro, plásticos, silicone | **Sim** — LUV01 [BX]; `laser-uv` [FG]; [DS]; no Gifts desligada, só vidro [GF][MG] |
| L05 | Laser verde (532 nm) | Laser | — | Vidro, plásticos, metais refletivos | Não (sem evidência) |
| L06 | Laser rotativo 360° (acessório) | Laser | Dentro + Fora | Copos, garrafas, canetas | **Sim** — variantes cilíndricas no Gifts [GF]; "laser rotativo" nas Artes e nas gravadoras [GR] |
| L07 | Laser profundo e em relevo (3D) em metal | Laser | — | Aço, latão, alumínio | Não (sem evidência) |
| L08 | Laser sub-superfície em cristal (3D interno) | Laser | — | Cristal óptico K9 | Não (sem evidência) |
| L09 | Corte a laser | Laser | NÃO VERIFICADO | Acrílico, MDF, couro, papel, feltro | NÃO VERIFICADO — "corte" no Fast é corte de mídia (plotter) [FG][BX] |
| S01 | Serigrafia plana em rígidos (vinílica/solvente) | Serigrafia | Dentro + Fora | Plásticos, metal, papel, adesivo | **Sim** — SVP01–05 [BX]; `silk-vinyl-flat` [FG]; [DS]; gravadoras [GR] |
| S02 | Serigrafia cilíndrica/rotativa | Serigrafia | Dentro + Fora | Garrafas, copos, canetas | **Sim** — SVR01–05 [BX]; `silk-vinyl-rotative` [FG]; [DS]; `SERIUV-CIL` [GF] |
| S03 | Serigrafia com tinta de cura UV | Serigrafia | NÃO VERIFICADO | Vidro, plásticos, metal | NÃO VERIFICADO — Gifts e Bitrix dizem "Vinílica/UV" sem dizer qual tinta [GF][BX] |
| S04 | Serigrafia epóxi bicomponente | Serigrafia | NÃO VERIFICADO (provável Dentro) | Vidro, porcelana, metal | Aprovada pelo dono 04/12/2026, sem preço [MG]; tinta Seriepóxi no cadastro [V360] |
| S05 | Serigrafia têxtil plastisol | Serigrafia | Dentro | Algodão, poliéster, misto | **Sim** — ST01–09 [BX]; `silk-textile` [FG]; [DS]; tintas plastisol [V360] |
| S06 | Serigrafia têxtil base d'água e corrosão | Serigrafia | Dentro | Algodão, TNT, lona | **Sim** — mesma estrutura de S05; tintas Sericryl e Corrosão [V360] |
| S07 | Serigrafia têxtil de efeitos | Serigrafia | Dentro | Algodão, poliéster | **Sim** — variante "Têxtil Alto Relevo" [GF]; tintas puff, gel, relevo [V360] |
| S08 | Serigrafia em papel e papelão | Serigrafia | NÃO VERIFICADO | Papel, kraft, papelão | Previsto em caderno ("serigrafia plana") [MG]; tinta Sintética e Grafcryl [V360] |
| S09 | Serigrafia em silicone | Serigrafia | Fora | Silicone | Gravadora oferece [GR]; garrafa de silicone "tinta especial a confirmar" [MG] |
| T01 | Tampografia (tinteiro fechado, 1 a 6 cores) | Tampografia | Dentro + Fora | Plásticos, metal pintado, canetas | **Sim** — TP01–04 [BX]; `tampo` [FG]; [DS]; vaga de operador [VG]; tempo-padrão [V360] |
| T02 | Tampografia em curvas e rotativa | Tampografia | Dentro (curvas) / NÃO VERIFICADO (rotativa) | Bolas, canetas, peças curvas | **Sim** em peça curva (mesma estrutura de T01); rotativa NÃO VERIFICADO |
| C01 | Hot stamping com fita | Calor e pressão | Dentro + Fora | Papel, couro sintético, plástico | **Sim** — HS01 [BX]; `hot-stamp` [FG]; com fita [GF]; gravadora [GR] |
| C02 | Baixo relevo a quente sem fita | Calor e pressão | Dentro + Fora | Couro, couro sintético, PU, papel | **Sim** — "Hot Stamping (Baixo Relevo)" [DS]; sem fita [GF] |
| C03 | Relevo seco a frio (embossing/debossing) | Calor e pressão | NÃO VERIFICADO | Papel, cartão, couro | Chega na O.S. como "Embossing" [FG]; quem faz NÃO VERIFICADO |
| C04 | Foil digital e foil a frio | Calor e pressão | — | Papel, cartão | Não (sem evidência) |
| C05 | Sublimação têxtil | Calor e pressão | Dentro (aplicação) | Poliéster claro | **Sim** — prensas PRT-01–11 [BX]; [GE]; [DS]; impressão do papel NÃO VERIFICADO |
| C06 | Sublimação em rígidos (caneca e peças revestidas) | Calor e pressão | Dentro + Fora | Caneca e metal com revestimento | **Sim** — SC01–02 [BX]; `sublimation-mug` [FG]; gravadoras [GR] |
| C07 | Sublimação 3D a vácuo | Calor e pressão | — | Capas, canecas, pratos revestidos | Não (sem evidência) |
| C08 | Vinil termocolante recortado (filme de recorte) | Calor e pressão | Dentro (provável) | Algodão, poliéster, nylon | Provável — Corte Mídia CM01–03 + prensas [BX]; [DS]; `FILME_RECORTE` sem uso [GF] |
| C09 | Transfer serigráfico (plastisol) | Calor e pressão | NÃO VERIFICADO | Algodão, poliéster | NÃO VERIFICADO — tinta Serisol p/ transfer no cadastro [V360] |
| C10 | Transfer digital imprimível (print & cut) | Calor e pressão | NÃO VERIFICADO | Algodão, poliéster | NÃO VERIFICADO |
| C11 | DTF têxtil | Calor e pressão | Dentro (provável) + Fora | Algodão, poliéster, nylon, misto | **Sim** — SPA DTF Têxtil [BX]; `dtf-textile` [FG]; [GE]; [DS]; gravadoras [GR] |
| C12 | Heat transfer de rótulo (flexo) | Calor e pressão | NÃO VERIFICADO | Garrafas e copos de plástico, metal | Desligada; mínimo 5.000 un. [GF][MG]; "Heat Transfer Impressão/Aplicação" [GE] |
| C13 | Emborrachado termocolante e silicone 3D | Calor e pressão | NÃO VERIFICADO | Tecidos, bonés, mochilas | `EMBORRACHADO` sem uso [GF] |
| D01 | UV digital mesa plana | Impressão digital | Fora (Dentro NÃO VERIFICADO) | Plásticos, metal, madeira, couro sintético, papel | **Sim** — `UV_DIGITAL` ativa e muito usada [GF]; [GE]; [DS]; gravadoras [GR]; **sem estúdio no Bitrix** [BX] |
| D02 | UV digital cilíndrica 360° | Impressão digital | Fora (Dentro NÃO VERIFICADO) | Garrafas, copos, canetas | **Sim** — `UVDIG-CIL-03/04` [GF]; gravadora "Digital 360°" (+5 % de peças) [GR] |
| D03 | DTF UV (adesivo cristal) | Impressão digital | Dentro (provável) + Fora | Vidro, metal, plástico, madeira | **Sim** — SPA DTF UV + Aplicação AP01–03 [BX]; `dtf-uv` [FG]; [GE]; [DS] |
| D04 | DTG (direto no tecido) | Impressão digital | — | Algodão | Não (sem evidência) |
| D05 | Eco-solvente/solvente/látex + recorte | Impressão digital | NÃO VERIFICADO | Vinil, lona, papel | NÃO VERIFICADO (Corte Mídia CM01–03 existe [BX]) |
| X01 | Bordado computadorizado direto | Têxtil | Fora | Bonés, camisas, mochilas, toalhas | **Sim** — `BORDADO` [GF]; O.S. [DS]; sem estúdio no Bitrix [BX] |
| X02 | Patch bordado e patch HD | Têxtil | Fora | Bonés, mochilas, jaquetas | **Sim** — Patch termocolante e Patch HD [GF][V360] |
| X03 | Aplique bordado | Têxtil | — | Camisas, toalhas, bonés | Não (sem evidência) |
| X04 | Patch de PVC/borracha injetado | Têxtil | — | Bonés, mochilas, chaveiros | Não (sem evidência) |
| X05 | Patch e etiqueta de silicone | Têxtil | — | Roupas, bolsas | Não (sem evidência) |
| X06 | Patch/etiqueta de couro e couro sintético | Têxtil | — | Bonés, jeans, bolsas | Não (sem evidência) |
| X07 | Etiqueta tecida e etiqueta estampada | Têxtil | — | Roupas, bolsas | Não (sem evidência) |
| X08 | Flocagem | Têxtil | — | Algodão, poliéster | Não (filme "flocado" existe em C08 [V360]) |
| X09 | Logo tecido na peça (jacquard, cordão tecido) | Têxtil | Fora (fabricado) | Toalhas, cordões, fitas | Não (sem evidência) |
| V01 | Decalque vitrificável em porcelana | Vidro, cerâmica e porcelana | Dentro + Fora | Porcelana, cerâmica esmaltada | **Sim** — Silk Decalque SD01 + Fornos FN01–04 [BX]; [FG]; [GE]; Gifts desligada sem preço [GF] |
| V02 | Decalque vitrificável em vidro | Vidro, cerâmica e porcelana | Dentro + Fora | Vidro comum; borossilicato parede simples | **Sim** — mesma estrutura; forno Jung; POP em rascunho [DQ] |
| V03 | Serigrafia direta vitrificável (com queima) | Vidro, cerâmica e porcelana | NÃO VERIFICADO | Vidro, porcelana | NÃO VERIFICADO |
| V04 | Decalque à água sem queima | Vidro, cerâmica e porcelana | — | Vidro, cerâmica, metal | Não (sem evidência) |
| V05 | Jato de areia (abrasivo sem sílica — areia é proibida, NR-15) | Vidro, cerâmica e porcelana | NÃO VERIFICADO | Vidro, inox, pedra | Aprovada 04/12/2026, desligada (`JATO_AREIA`) [GF][MG] |
| V06 | Gravação química (ácida) em vidro | Vidro, cerâmica e porcelana | — | Vidro | Não (sem evidência) |
| M01 | Estampagem/cunhagem | Metal | Fora (fabricado) | Latão, ferro, cobre, alumínio | Não (sem evidência) |
| M02 | Fundição sob pressão (zamac) | Metal | Fora (fabricado) | Liga de zinco | Não (sem evidência) |
| M03 | Esmalte duro | Metal | Fora (fabricado) | Latão, cobre, ferro | Não (sem evidência) |
| M04 | Esmalte mole + resina | Metal | Fora (fabricado) | Ferro, latão, zamac | Não (sem evidência) |
| M05 | Pin impresso + resina | Metal | Fora (fabricado) | Aço, latão | Não (sem evidência) |
| M06 | Fotocorrosão química | Metal | Fora (fabricado) | Inox, latão, alumínio | Não (sem evidência) |
| M07 | Gravação mecânica (fresa, pantógrafo, diamante) | Metal | — | Metais, acrílico, placas | Não (sem evidência) |
| M08 | Micropercussão e punção | Metal | — | Aço, alumínio, ferramentas | Não (sem evidência) |
| M09 | Marcação eletroquímica | Metal | — | Inox, aço, alumínio | Não (sem evidência) |
| P01 | Pirografia | Madeira, couro e papel | — | Madeira, bambu, couro, cortiça | Não (sem evidência) |
| P02 | Gravação em couro legítimo | Madeira, couro e papel | — | Couro de curtimento vegetal | Não (sem evidência) |
| P03 | Impressão offset | Madeira, couro e papel | Fora | Papel, cartão, embalagens | Não como gravação (gráfica externa — NÃO VERIFICADO) |
| P04 | Impressão digital em papel | Madeira, couro e papel | Fora | Papel, cartão | Não como gravação (NÃO VERIFICADO) |
| P05 | Verniz localizado UV e acabamentos gráficos | Madeira, couro e papel | Fora | Papel e cartão laminados | Não (sem evidência) |
| R01 | Adesivo resinado (doming) | Resinas e adesivos | Fora | Adesivo sobre metal, plástico | **Sim** — O.S. "Adesivo Resinado" [DS]; gravadora oferece [GR]; `ADESIVO` sem uso [GF] |
| R02 | Adesivo de vinil impresso/recortado | Resinas e adesivos | NÃO VERIFICADO | Superfícies lisas | NÃO VERIFICADO (Corte Mídia CM01–03 [BX]) |
| R03 | Etiqueta/rótulo adesivo | Resinas e adesivos | — | Embalagens, garrafas | `ETIQUETA` sem uso [GF] |
| O01 | Impressão em alimentos | Outras | — | Chocolate, biscoito, açúcar | Não (sem evidência) |
| O02 | Decoração no molde (injeção, IML/IMD) | Outras | Fora (fabricado) | Plásticos injetados | Não (sem evidência) |
| O03 | Logo moldado no fabricado | Outras | Fora (fabricado) | Silicone, PVC, borracha | Não (sem evidência) |
| O04 | Offset seco (dry offset) | Outras | Fora (fabricado) | Copos e tubos plásticos | Não (sem evidência) |
| O05 | Hidrografia (water transfer) | Outras | — | Plástico, metal | Não (sem evidência) |
| O06 | Impressão lenticular | Outras | — | Cartões, réguas, ímãs | Não (sem evidência) |
| O07 | Impressão 3D com logo | Outras | — | PLA, PETG, resina | Não (sem evidência) |
| O08 | Tintas de efeito | Outras (transversal) | — | Depende da técnica (silk, tampo) | Tintas perolizada, puff, cristal, glitter no cadastro [V360]; uso real NÃO VERIFICADO |
| O09 | Dados variáveis / personalização nominal | Outras (transversal) | Fora (Dentro NÃO VERIFICADO) | Laser, UV, DTF, sublimação | Gravadora cobra "dados variáveis" no laser e no UV [GR] |

**Contagem:** 79 técnicas. **Usadas hoje com evidência:** 24 (L01, L03, L04, L06, S01, S02, S05, S06, S07, T01, T02, C01,
C02, C05, C06, C11, D01, D02, D03, X01, X02, V01, V02, R01); mais C08 provável, C03 (chega na O.S. como "Embossing") e S04/V05
aprovadas pelo dono, ainda sem preço. **Com estúdio interno
no Bitrix (Dentro):** laser de fibra, CO₂ e UV; silk têxtil, vinílico plano e rotativo; tampografia; hot stamping; prensa térmica
(sublimação têxtil, DTF têxtil, filme de recorte); sublimação de caneca; decalque (impressão por silk e queima em forno); aplicação de
mídia (DTF UV); corte de mídia. **Só fora (gravadora/fabricante):** UV digital plano e 360° (até prova contrária), bordado e patches,
adesivo resinado, serigrafia em silicone e todas as técnicas de metal, molde e offset.

## 2. Laser

### L01 — Laser de fibra (Q-switch)
*Família:* Laser · *Código no Gifts/Fast/Bitrix:* Gifts `LASER` (Fiber plana/cilíndrica); Fast `fiber-laser`; Bitrix SPA 1284 funis FB01–04; O.S. "Laser Fiber"; Vision360 LF/LFR · *Também chamada:* fiber laser, laser fibra, galvo de fibra, "laser claro"/"laser escuro" (nomes de gravadora), LAS (SPOT/Stricker)

1. **O que é.** Fonte pulsada de 1060–1085 nm com pulso fixo (Q-switch, ~80–150 ns) e espelhos galvo que varrem o campo da lente. Marca metal por recozimento (escurece sem tirar material), gravação/ablação (tira material) ou polimento (clareia); também remove pintura de cima do metal.
2. **Onde a Promo faz.** Interna (Fast) + Externa — Bitrix FB01–04 (SPA 1284) [BX]; Fast `fiber-laser` [FG]; O.S. "Laser Fiber" [DS]; Gifts LASER ativa, 42 modelos de categoria [GF]; gravadoras com "Laser Claro / Escuro / Rotativo" e "Laser Fibra" [GR]. Nº físico de máquinas e se a fonte é Q-switch ou MOPA: NÃO VERIFICADO (ver L02).
3. **Materiais.** Compatíveis: inox, aço, alumínio anodizado, alumínio nu (só cinza), latão, titânio, metal pintado/eletrostático (remove a tinta), metal cromado/niquelado, alguns plásticos "laseráveis" (ABS, PC variam). · Incompatíveis: vidro, madeira, acrílico transparente, papel, couro, cortiça (regra do dono: "Laser Fiber só marca metal" [MG]); PP/PE marcam mal sem aditivo. · Cor muda o resultado: sim — no anodizado o laser branqueia o corante (marca clara; contraste maior em preto/azul/vermelho escuros); no inox o mesmo arquivo dá preto (recozimento) ou branco (polimento) conforme parâmetro.
4. **Arte.** Vetor (preenchimento por hatch) ou bitmap 600 DPI · 1 cor (o tom sai do material, não de tinta) · degradê só por retícula/pontilhado · traço e texto mínimos: a medir no Fast · sem branco por baixo. **"Laser claro" × "laser escuro"** [AR]: *claro* = marca clara em produto escuro (tira a pintura/epóxi e mostra o metal, ou branqueia o anodizado); *escuro* = marca escura em produto claro (recozimento do inox/aço: o calor cria camada de óxido preta sem remover material).
5. **Equipamento e insumos.** Fonte de fibra Q-switch 20–50 W + cabeça galvo + lente F-theta + software tipo EZCAD · sem tinta (consumível = energia; opcional limpador cítrico pós-remoção de pintura) · sem tela/clichê · gabarito de posicionamento na mesa; rotativo para cilindros (L06).
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Comprimento de onda | nm | 1060–1085 | [1] |
| Potência nominal da fonte | W | 10 / 20 / 30 / 50 | [1] |
| Largura de pulso (fixa, não ajustável) | ns | 80–95 @20 kHz (10 W); 120–150 (20–50 W) | [1] |
| Frequência permitida pela fonte | kHz | 20–60 (10 W); 30–60 (20/30 W); 50–100 (50 W); nunca < 20 kHz; não mudar durante a marcação | [1] |
| Potência ajustável | % | 10–100 | [1] |
| Inox — recozimento preto ("escuro") | % vel. / % pot. / % freq. (escala Epilog) / foco | vel. 5–10 % (20 W), 7–12 % (30 W), 10–15 % (50 W); pot. 100 %; freq. 1 %; foco +2,0 a +2,8 mm (desfocado); 600 DPI | [2] |
| Inox — preto em EZCAD (máquina 20 W) | hatch mm / modo / mm/s / % / kHz | 0,01 mm, unidirecional, 100–200 mm/s, 40 %, 80 kHz (conferir se a fonte aceita 80 kHz) | [3] |
| Inox — gravação (ablação) | escala Epilog / foco | vel. 20–50 %, pot. 100 %, freq. 1–5 %, foco ±0,25 mm | [2] |
| Inox — branco/polimento | escala Epilog | vel. 50–80 %, pot. 35–40 %, freq. 50–60 %, foco 0; limpar com álcool antes | [2] |
| Inox — branco em EZCAD (20 W) | hatch mm / modo / mm/s / % / kHz | 0,05 mm, cruzado, 1000 mm/s, 65 %, 35 kHz | [3] |
| Alumínio anodizado ("claro") | escala Epilog / foco | vel. 30–60 %, pot. 100 %, freq. 1 %, foco +1,5 a +1,8 mm (desfoco deixa o branco mais brilhante) | [2] |
| Alumínio anodizado em EZCAD (10 W) | hatch / mm/s / % / kHz | 0,01–0,03 mm; claro ≥1000 mm/s 20–40 %; médio 500–800 mm/s 40–60 %; escuro 300–500 mm/s 60–80 %; 20 kHz | [3] |
| Alumínio sem anodizar | escala Epilog | vel. 20–50 %, pot. 100 %, freq. 50–60 %; resultado só cinza, nunca preto | [2] |
| Latão | escala Epilog / EZCAD | Epilog: vel. 20–50 %, pot. 100 %, freq. 5–20 %, foco 0 · EZCAD 20 W branco: 0,05 mm cruzado, 1000 mm/s, 80 %, 40 kHz | [2][3] |
| Metal com pintura eletrostática ("claro", remove tinta) | escala Epilog / passadas | vel. 30–60 %, pot. 100 %, freq. 100 %, foco +1,3 a +1,8 mm; 2–3 passadas (1ª remove, 2ª/3ª pule o metal) ou 1 passada + escova com limpador cítrico | [2] |
| Tinta removida em EZCAD (20 W) | hatch / modo / mm/s / % / kHz | 0,04 mm, cruzado, 1000 mm/s, 65 %, 35 kHz | [3] |
| Plástico laserável | escala Epilog / EZCAD | Epilog: vel. 40–70 %, pot. 60–70 %, freq. 50 % · EZCAD 20 W plástico preto→branco: 0,05 mm, 1500–2000 mm/s, 60–75 %, 25–45 kHz | [2][3] |
| Modo de preenchimento | — | unidirecional tende a preto; cruzado (2 hatches a 90°) tende a branco | [3] |
| Ângulo do hatch / incremento automático | graus | definido no EZCAD (ângulo com o eixo X; "auto rotate"); valor a medir no Fast | [4] |
| Nº de passadas | un. | 1 na marcação comum; recozimento pode ganhar 2ª passada para escurecer | [2] |
| Lente / campo | mm | F160 ≈ 110×110; F254 ≈ 175×175; F330 ≈ 220×220 (genéricas) — Trotec: 120 / 190 / 240 | [5][6] |
| Foco / desfoco | mm | 0 em gravação; +1,5 a +3,0 mm (ou −1,5 a −2,3 mm) para recozimento | [2] |
| Resultado esperado por cor | — | registrar por variação de cor do produto (ex.: anodizado azul × preto); a medir no Fast | — |

7. **Preparo do produto.** Limpar óleo/digital com álcool (afeta polimento) [2]; tirar filme protetor; travar a peça no gabarito; conferir altura de foco com o calibre da máquina a cada troca de produto.
8. **Testes de qualidade e defeitos.** Legibilidade e contraste na 1ª peça contra amostra aprovada (critério: a medir no Fast) · Remoção de pintura: passar pano/escova e ver se ficou resíduo [2] · Lava-louças: método EN 12875-1 (multi-ciclos em lava-louças doméstica com detergente alcalino; nº de ciclos vem da parte 2) — critério a medir no Fast [7] · Corrosão em inox recozido: névoa salina ASTM B117 como método [8]; estudos mostram que mais calor = menos resistência à corrosão e que o aço sob a marca perde cromo [9][10]. Defeitos: marca "fantasma" (fora de foco), halo queimado na pintura, borda serrilhada (hatch largo), cor diferente entre peças (lote de anodizado diferente), ferrugem na marca do inox.
9. **Tempos e perda.** Setup e tempo por peça: a medir no Fast. Perda típica: a medir no Fast. A escala de velocidade da Epilog não é linear (100 % não é 2× 50 %) [2] — não converter % entre marcas.
10. **Segurança e ambiente.** Fonte é Classe 4 (IEC 60825-1), luz invisível [1][11]; só é Classe 1 se a máquina for totalmente fechada com intertravamento [12]. Máquina aberta: óculos certificados EN 207/ISO 19818 para 1064 nm, com OD pelo cálculo do fornecedor [13][14]. Remoção de pintura e plástico geram fumo: exaustão com pré-filtro + HEPA + carvão ativado [15].
11. **Alertas.** Q-switch não faz preto em anodizado (isso é MOPA, ver L02) [16] · Inox: recozimento lento e desfocado aquece demais e deixa a marca sensível à ferrugem [17]; peça que vai para lava-louças ou maresia → testar (item 8) · Garrafa "inox" pintada: confirmar se é pintura eletrostática, epóxi ou verniz — cada uma pede ajuste; não assumir [2] · Cilindro > 3 cm de diâmetro vai para o rotativo [AR] (L06); fora do plano o foco cai e a marca some nas bordas · Frequência fora da faixa da fonte danifica a fonte [1] · PP/PE: não prometer contraste sem teste [18].
12. **Fontes.** [1] https://cdn.shopify.com/s/files/1/0651/8158/1563/files/RFL-P10Q_20QE_30Q_50QB.pdf — Raycus RFL-P10Q/20QE/30Q/50QB, manual (especificações e classe IV) · [2] https://www.epiloglaser.com/assets/downloads/fibermark-material-settings.pdf — Epilog FiberMark, ajustes sugeridos 20/30/50 W · [3] https://www.gwklaser.com/fiber-laser-marking-parameters-guide.html — guia de parâmetros de fibra (EZCAD, hatch, kHz) · [4] https://docs.lightburnsoftware.com/2.1/Explainers/EZCADHatchQuickTranslation/ e https://cdn.shopify.com/s/files/1/0514/1099/3312/files/Manual_EZCAD2.pdf — termos de hatch do EZCAD2 · [5] https://ckdlaser.en.made-in-china.com/product/gFjTZiHzyOps/China-Efficient-Lens-Design-for-Optimized-Laser-Beam-Focusing-Accuracy.html — tabela de lentes F-theta 1064 nm (fornecedor) · [6] https://troteclaser.com/en-nz/laser-machines/laser-accessories/working-areas-speedmarker — campos por lente (Trotec) · [7] https://www.boutique.afnor.org/en-gb/standard/nf-en-128751/mechanical-dishwashing-resistance-of-utensils-part-1-reference-test-method-/fa137178/25896 — EN 12875-1 · [8] https://www.astm.org/b0117-19.html — ASTM B117 névoa salina · [9] https://doi.org/10.1364/AO.55.000D35 — Applied Optics: calor degrada corrosão do inox marcado · [10] https://www.osti.gov/biblio/1238672 — óxidos a laser em 304L, névoa salina, perda de cromo · [11] https://www.keyence.com/products/marker/laser-marker/resources/laser-marking-resources/understanding-laser-classes-laser-safety.jsp — classes de laser · [12] https://www.bag.admin.ch/dam/en/sd-web/PdQu50QLo1Xz/2025_Faktenblatt-Materialbearbeitung%20mit%20Laser_EN.pdf — Classe 1 só com máquina fechada · [13] https://en.wikipedia.org/wiki/EN_207 — EN 207 substituída pela ISO 19818:2021 · [14] https://www.uibk.ac.at/en/exphys/research/quantumoptics/laser-goggle-calculator/tutorial.html — OD e LB de óculos · [15] https://www.snapmaker.com/blog/ensure-laser-fume-safety-with-exhaust-system/ — filtro pré + HEPA + carvão · [16] https://troteclaser.com/en-us/learn-support/helpcenter/black-marking-anodized-aluminum — preto em anodizado exige pulso curto (MOPA) · [17] https://www.troteclaser.com/en-au/helpcenter/materials/application-techniques/laser-marking-steel-through-annealing-process — recozimento e corrosão · [18] https://www.keyence.com/products/marker/laser-marker/materials/plastic-marking.jsp — PE/PP pedem UV ou aditivo · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`; [DS] `~/projetos/Promo_Design_V2/src/features/service-orders/types.ts:76-94`; [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`; [AR] `~/Acervo-IA/projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-artes-pdf_3a7ae245.md`; [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/analise_consolidada_gravacoes.md`; [V360] `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Cadastro de Personalização - Vision360/`

### L02 — Laser de fibra MOPA
*Família:* Laser · *Código no Gifts/Fast/Bitrix:* — (sem código próprio; cairia em `LASER` / `fiber-laser` / FB01–04 se a fonte do Fast for MOPA) · *Também chamada:* MOPA, fibra de pulso ajustável, "laser colorido", laser para preto no anodizado

1. **O que é.** Fibra 1064 nm com oscilador + amplificador (Master Oscillator Power Amplifier) que deixa ajustar a largura do pulso (2–500 ns) além de potência e frequência. Pulso curto = menos calor: preto no anodizado, cores no inox, plástico com menos espuma.
2. **Onde a Promo faz.** NÃO VERIFICADO — nenhuma fonte interna diz se a fibra do Fast (FB01–04 [BX], `fiber-laser` [FG]) é MOPA ou Q-switch. Conferir na etiqueta da fonte (ex.: modelo terminado em "M"/"MX") ou no menu do EZCAD (campo de largura de pulso).
3. **Materiais.** Compatíveis: os mesmos do L01 + preto em alumínio anodizado, cores de óxido em inox e titânio, plástico com contraste melhor. · Incompatíveis: madeira e orgânicos [1]; vidro; acrílico transparente. · Cor muda o resultado: sim — anodizado colorido marca melhor que natural (natural quase não aparece no preto) [2]; cor no inox depende de espessura do óxido, sensível a qualquer variação.
4. **Arte.** Igual ao L01. Para preto/cinza no anodizado, o tom vem do espaçamento de linha (mais junto = mais preto) [2] · cor no inox: uma camada por cor, cada uma com seu parâmetro · traço/texto mínimo: a medir no Fast.
5. **Equipamento e insumos.** Fonte MOPA 20–100 W + galvo + lente F-theta + EZCAD com campo "pulse width" · sem tinta · gabarito e rotativo como no L01.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Comprimento de onda | nm | 1064 (faixa da fibra 1060–1085) | [1][3] |
| Largura de pulso ajustável | ns | 2–500 | [1] |
| Anodizado — preto (20 W MOPA, lente F-254) | % / mm/s / kHz / ns | 50 %, 1500 mm/s, 200 kHz, 8 ns, em foco, 1 passada | [2] |
| Anodizado — espaçamento de linha | mm / modo | 0,001 bidirecional = preto denso; 0,002–0,005 bidirecional = cinzas | [2] |
| Anodizado — branco (remove a camada) | — | parâmetros não publicados pela fonte; usar L01 e medir | [2] |
| Anodizado — preto em EZCAD (20 W) | hatch / modo / mm/s / % / kHz | 0,01 mm, unidirecional, 300 mm/s, 50 %, 250 kHz | [4] |
| Inox — cores (óxido) | lente / foco | exemplo publicado com lente F163 e desfoco −0,6 mm; ns e kHz de cada cor: a medir no Fast | [4] |
| Inox — gravação funda (ver L07) | ns | 200 ns, alta potência, baixa frequência | [5] |
| Plástico | — | menos espuma e mais contraste que Q-switch; valores a medir no Fast | [1] |
| Lente / campo / foco | mm | como L01 | — |

7. **Preparo do produto.** Igual L01. Para cor no inox: superfície uniforme (escovado × polido muda a cor) e peça sempre na mesma altura.
8. **Testes de qualidade e defeitos.** Comparar com amostra de cor aprovada sob a mesma luz; corrosão e lava-louças como L01 [6][7]. Defeitos: preto vira cinza (espaçamento largo ou lote de anodizado diferente), cor muda no meio da peça (altura/foco variou), faixa entre passadas.
9. **Tempos e perda.** A medir no Fast. Preto denso com linha 0,001 mm é lento por área — medir por logo.
10. **Segurança e ambiente.** Igual L01: Classe 4 aberta, Classe 1 fechada [8][9]; óculos para 1064 nm [10]; exaustão com HEPA + carvão [11].
11. **Alertas.** Cor no inox não é repetível entre lotes de material sem nova amostra [4] · O pulso curto reduz o calor e melhora a corrosão no recozimento [1], mas o teste do item 8 continua obrigatório · Anodizado natural (sem cor) quase não mostra o preto [2] · Antes de vender "preto no alumínio", confirmar se a fibra do Fast é MOPA (item 2).
12. **Fontes.** [1] https://troteclaser.com/en/laser-machines/laser-accessories/mopa-laser — Trotec MOPA, pulso 2–500 ns, aplicações · [2] https://troteclaser.com/en-us/learn-support/helpcenter/black-marking-anodized-aluminum — parâmetros de preto no anodizado · [3] https://cdn.shopify.com/s/files/1/0651/8158/1563/files/RFL-P10Q_20QE_30Q_50QB.pdf — faixa de onda da fibra Raycus · [4] https://www.gwklaser.com/fiber-laser-marking-parameters-guide.html — EZCAD, preto no anodizado, cor no inox · [5] https://troteclaser.com/en-au/helpcenter/materials/material-usage-hints/deep-engraving-metal — gravação funda com MOPA · [6] https://doi.org/10.1364/AO.55.000D35 — corrosão × calor · [7] https://www.boutique.afnor.org/en-gb/standard/nf-en-128751/mechanical-dishwashing-resistance-of-utensils-part-1-reference-test-method-/fa137178/25896 — EN 12875-1 · [8] https://www.keyence.com/products/marker/laser-marker/resources/laser-marking-resources/understanding-laser-classes-laser-safety.jsp · [9] https://www.bag.admin.ch/dam/en/sd-web/PdQu50QLo1Xz/2025_Faktenblatt-Materialbearbeitung%20mit%20Laser_EN.pdf · [10] https://en.wikipedia.org/wiki/EN_207 · [11] https://www.snapmaker.com/blog/ensure-laser-fume-safety-with-exhaust-system/ · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`

### L03 — Laser CO₂
*Família:* Laser · *Código no Gifts/Fast/Bitrix:* Gifts `LASER_CO2` (plano/rotativo; `CO2-PL-01` desligada); Fast `laser-co2`; Bitrix SPA 1288 funis LC01–02; O.S. "Laser Co2"; Vision360 LC/LCR · *Também chamada:* laser CO2, laser de tubo, laser de mesa (gantry), CO2 galvo, "laser rotacionado" (gravadora)

1. **O que é.** Laser de gás de 10,6 µm, absorvido por orgânicos, plásticos, vidro e pintura. Grava queimando/vaporizando a superfície (madeira escurece, vidro fica fosco, pintura sai e mostra o fundo); também corta não-metais (ver L09). Não grava metal nu.
2. **Onde a Promo faz.** Interna (Fast) + Externa — Bitrix LC01–02 (SPA 1288) [BX]; Fast `laser-co2` [FG]; O.S. "Laser Co2" [DS]; Gifts LASER_CO2 em 19 modelos, `CO2-PL-01` desligada [GF]; 4 gravadoras + "Laser CO2 rotacionado" [GR]. Regras do dono: bambu, caderno, couro sintético, garrafa de silicone e pedra com Laser CO2 [MG].
3. **Materiais.** Compatíveis: madeira, bambu, MDF, cortiça, couro legítimo, papel/papelão/kraft, acrílico, vidro (fosco), pedra/mármore, borracha de carimbo, alumínio anodizado (branco), latão pintado, metal com pintura (remove), inox só com pasta de marcação (tipo Cermark) [1]. Silicone: Vision360 e dono citam [V360][MG] — parâmetros a medir no Fast. · Incompatíveis/proibidos: PVC, vinil, couro sintético de PVC ("courino"), policarbonato, ABS, isopor, fibra de vidro, metal nu [2][3]. · Cor muda: sim — madeira clara dá marrom escuro ("escuro"); pintura escura sobre metal dá claro ("claro"); acrílico colorido muda de ajuste por cor [1].
4. **Arte.** Raster (gravação por linhas) ou vetor (corte/contorno) · 1 tom; foto só com retícula · vidro e tecido: arte a 80 % de cinza + pontilhado Jarvis [1] · resolução 300–500 DPI (anodizado: texto 500, foto 400) [1] · traço/texto mínimo: a medir no Fast · sem branco por baixo.
5. **Equipamento e insumos.** Tubo CO₂ 50–120 W em mesa com eixos (gantry) ou cabeça galvo · Air Assist (compressor) · exaustor com filtro · rotativo de rolo ou mandril (L06) · fita de máscara/papel úmido para vidro e madeira · pasta de marcação para inox.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção). Valores Epilog: "s" = % velocidade, "p" = % potência, colunas 50 / 60 / 80 / 120 W:

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Comprimento de onda | µm | 10,6 | [4] |
| Potência nominal do tubo | W | 50 / 60 / 80 / 120 (tabela de referência) | [1] |
| Madeira/bambu — texto | DPI / s / p | 300 DPI: 40/50/60/90 s, 100 p · 500 DPI: 45/55/65/85 s, 100 p | [1] |
| Madeira — foto | DPI / s / p | 500 DPI: 50/60/70/100 s, 100 p | [1] |
| Madeira — gravação funda | DPI / s / p | 500 DPI: 20/25/30/60 s, 100 p | [1] |
| Acrílico — texto | DPI / s / p | 300 DPI: 100 s, 70/65/60/55 p · 500 DPI: 100 s, 65/60/55/50 p | [1] |
| Acrílico — foto | DPI / s / p | 300 DPI: 100 s, 50/45/40/30 p (acrílico pintado: mesma velocidade, ~+10 % de potência) | [1][5] |
| Couro legítimo | DPI / s / p | foto 300 DPI: 100 s, 30/25/20/15 p · texto 500 DPI: 100 s, 35/30/25/20 p | [1] |
| Cortiça | DPI / s / p | 300 DPI: 100 s, 40/35/30/25 p | [1] |
| Vidro (fosco) | DPI / s / p | 300 DPI: 25/30/35/40 s, 100 p | [1] |
| Mármore/pedra | DPI / s / p | foto 300 DPI: 100 s, 45/40/35/25 p · texto 500 DPI: 100 s, 55/50/45/35 p; cada pedra muda: começar baixo | [1] |
| Plásticos em geral | DPI / s / p | 300 DPI: 100 s, 30/25/20/15 p | [1] |
| Plástico 2 camadas (laserável) | DPI / s / p | 300 DPI: 100 s, 70/65/40/35 p · 500 DPI: 100 s, 50/35/25/20 p | [1] |
| Alumínio anodizado (claro) | DPI / s / p | texto 500 DPI: 100 s, 50/45/40/35 p · foto 400 DPI: 100 s, 45/40/35/30 p | [1] |
| Latão pintado (claro) | DPI / s / p | 300 DPI: 100 s, 35/30/25/15 p | [1] |
| Inox com pasta de marcação | DPI / s / p | 500 DPI: 30/35/45/55 s, 100 p | [1] |
| Tecido (fleece) | DPI / s / p | 200 DPI: 100 s, 25/20/15/10 p | [1] |
| Air Assist — gravação | bar | 0,2–1 | [6] |
| Foco / altura | mm | no foco da lente (calibre da máquina); desfoco só por decisão de teste | [1] |
| Lente | pol. / mm | a registrar por máquina (2,0" é comum; sem fonte) — a medir no Fast | — |
| Resultado esperado por material e cor | — | madeira: marrom/escuro; acrílico fundido: branco fosco; vidro: branco fosco por microtrincas; anodizado: branco; metal pintado: cor do metal | [1][5][7] |

7. **Preparo do produto.** Madeira: fita de máscara contra fuligem. Vidro: cobrir com papel úmido ou fina película de detergente para espalhar o calor [1]. Acrílico: manter o filme de proteção do verso. Limpar resíduo depois com pano úmido.
8. **Testes de qualidade e defeitos.** Contraste e nitidez contra amostra (critério a medir no Fast) · Vidro: passar a unha e pano; não pode lascar · Pintura removida: fricção com pano seco; sem tinta queimada na borda. Defeitos: halo marrom (Air Assist fraco ou potência alta), lascas no vidro, borda derretida no acrílico, fogo em papel/feltro, faixas (correia/foco).
9. **Tempos e perda.** Setup e tempo por peça: a medir no Fast. Perda: a medir no Fast (vidro e pedra têm quebra própria).
10. **Segurança e ambiente.** Laser de processamento é Classe 4; Classe 1 só com máquina fechada e intertravada [8][9]. Óculos certificados para 10,6 µm quando houver abertura [10]. **PVC/vinil/courino: proibido** — libera cloro/ácido clorídrico, ataca óptica e mecânica mesmo com exaustão [2][3]. ABS solta cianeto (HCN); isopor solta benzeno e é a maior causa de incêndio [2]. Exaustão com pré-filtro + HEPA + carvão [11]; nunca deixar cortando sozinho.
11. **Alertas.** Couro sintético: exigir do fornecedor a composição (PU pode ser testado; PVC não entra na máquina) — regra do dono prevê CO₂ em couro sintético [MG] · Garrafa de silicone: só após teste de fumo e resultado [MG] · Acrílico fundido grava fosco branco; extrudado grava mal e corta melhor [5] · Cada cor de plástico tem ajuste próprio [5] · Cilindro > 3 cm vai para o rotativo [AR] · Porcelana: dono não liberou laser [MG].
12. **Fontes.** [1] https://epiloglaser.com/assets/downloads/fusionpro-material-settings.pdf — Epilog Fusion Pro, ajustes CO₂ 50–120 W · [2] https://cloud.wikis.utexas.edu/wiki/spaces/SOAdigitech/pages/75236331 — materiais proibidos e gases (UT Austin) · [3] https://www.thunderlaserusa.com/knowledge/can-i-cut-vinyl-pvc-in-a-laser — PVC: ácido clorídrico danifica a máquina · [4] https://en.wikipedia.org/wiki/Carbon-dioxide_laser — CO₂ 10,6 µm · [5] https://www.epiloglaser.com/company/blog/settings-for-success-laser-engraving-techniques/ — acrílico pintado +10 %, cada cor muda · [6] https://www.stylecnc.com/blog/laser-air-assist-guide.html — pressão do Air Assist · [7] https://www.keyence.com/products/marker/laser-marker/materials/glass-marking.jsp — CO₂ dá branco no vidro por microtrincas · [8] https://www.keyence.com/products/marker/laser-marker/resources/laser-marking-resources/understanding-laser-classes-laser-safety.jsp · [9] https://www.bag.admin.ch/dam/en/sd-web/PdQu50QLo1Xz/2025_Faktenblatt-Materialbearbeitung%20mit%20Laser_EN.pdf · [10] https://en.wikipedia.org/wiki/EN_207 · [11] https://www.snapmaker.com/blog/ensure-laser-fume-safety-with-exhaust-system/ · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`; [DS] `~/projetos/Promo_Design_V2/src/features/service-orders/types.ts:76-94`; [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`; [V360] `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Cadastro de Personalização - Vision360/Cadastro - Técnicas - Tipos - Personalização.xlsx.txt`; [AR] `~/Acervo-IA/projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-artes-pdf_3a7ae245.md`; [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/analise_consolidada_gravacoes.md`

### L04 — Laser UV (355 nm)
*Família:* Laser · *Código no Gifts/Fast/Bitrix:* Gifts `LASER_UV` (`LUV-PL-01` / `LUV-ROT-01`, desligadas, só vidro); Fast `laser-uv`; Bitrix SPA 1292 funil LUV01; O.S. "Laser UV"; Vision360 LU/LUR · *Também chamada:* laser ultravioleta, UV laser, "marcação a frio"

1. **O que é.** Fonte de 355 nm (terceiro harmônico de um laser 1064 nm) com galvo. Quebra as ligações da superfície quase sem calor ("marcação a frio"): marca vidro, plástico e silicone sem queimar nem rachar.
2. **Onde a Promo faz.** Interna (Fast) + Externa — Bitrix LUV01 (SPA 1292) [BX]; Fast `laser-uv` [FG]; O.S. "Laser UV" [DS]; no Gifts desligada e só para vidro, 1 modelo [GF][MG]; 1 gravadora oferece [GR]. Regra do dono: vidro só com Laser UV, decalque, epóxi ou jateamento; porcelana não recebe Laser UV [MG].
3. **Materiais.** Compatíveis: vidro, cerâmica técnica, plásticos (inclusive PET, PE e PP para código/lote), silicone (Vision360 cita [V360]) [1][2]. · Incompatíveis/ruins: metal marca, mas devagar — usar fibra [1]; porcelana por regra do dono [MG]. · Cor muda: sim no plástico (contraste depende do pigmento) — a medir no Fast; no vidro a marca é branca/fosca ou transparente conforme ajuste [2].
4. **Arte.** Vetor ou bitmap fino (traço muito fino possível) · 1 tom · degradê por retícula · traço/texto mínimo: a medir no Fast · sem branco por baixo.
5. **Equipamento e insumos.** Fonte UV 5–20 W (5 W refrigerada a ar; 10–20 W com chiller) + galvo + lente F-theta 355 nm [1] · sem tinta · gabarito; rotativo para copos (L06).
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Comprimento de onda | nm | 355 | [1][2] |
| Potência nominal da fonte | W | 5 / 10 / 15 / 20 | [1] |
| Qualidade do feixe | M² | < 1,2 | [1] |
| Potência %, velocidade mm/s, frequência kHz | — | sem tabela de fabricante encontrada — a medir no Fast por material | — |
| Hatch / modo / passadas | mm / — / un. | a medir no Fast | — |
| Lente / campo | mm | a registrar por máquina (lente própria para 355 nm) | — |
| Vidro — marca branca × transparente | — | branca: microtrincas superficiais; transparente: marcação lenta com potência alta (fonte não dá números) | [2] |
| PE/PP | — | exigem parâmetros UV específicos; testar amostra antes da produção | [3] |
| Zona afetada pelo calor | — | praticamente zero (sem trinca nem queima) | [1] |

7. **Preparo do produto.** Vidro limpo e seco (sem digital nem óleo); peça travada; altura de foco conferida a cada produto.
8. **Testes de qualidade e defeitos.** Contraste contra amostra (critério a medir no Fast) · Vidro: lava-louças pelo método EN 12875-1 se o produto for de uso diário [4] — critério a medir no Fast. Defeitos: marca fraca em plástico (pigmento não absorve), trinca no vidro (potência alta), foco perdido em copo cônico.
9. **Tempos e perda.** A medir no Fast.
10. **Segurança e ambiente.** Classe 4 aberta; Classe 1 só fechada e intertravada [5][6]. UV invisível: óculos certificados para 355 nm [7]. Plástico marcado solta fumo: exaustão com HEPA + carvão [8].
11. **Alertas.** No Gifts está desligado: liberar só após amostra aprovada [GF] · Copo cônico: usar o maior diâmetro e ajuste de cone no rotativo (L06) · Não usar em porcelana [MG] · Metal no UV é lento: mandar para a fibra [1].
12. **Fontes.** [1] https://jpt-laser.com/uv-laser-marking-machine/ — JPT, máquinas UV 355 nm 5–20 W, materiais · [2] https://www.keyence.com/products/marker/laser-marker/materials/glass-marking.jsp — vidro: UV e CO₂, marca branca × transparente · [3] https://www.keyence.com/products/marker/laser-marker/materials/plastic-marking.jsp — PE/PP pedem parâmetros UV · [4] https://www.boutique.afnor.org/en-gb/standard/nf-en-128751/mechanical-dishwashing-resistance-of-utensils-part-1-reference-test-method-/fa137178/25896 — EN 12875-1 · [5] https://www.keyence.com/products/marker/laser-marker/resources/laser-marking-resources/understanding-laser-classes-laser-safety.jsp · [6] https://www.bag.admin.ch/dam/en/sd-web/PdQu50QLo1Xz/2025_Faktenblatt-Materialbearbeitung%20mit%20Laser_EN.pdf · [7] https://en.wikipedia.org/wiki/EN_207 · [8] https://www.snapmaker.com/blog/ensure-laser-fume-safety-with-exhaust-system/ · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`; [DS] `~/projetos/Promo_Design_V2/src/features/service-orders/types.ts:76-94`; [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`; [V360] `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Cadastro de Personalização - Vision360/Cadastro - Técnicas - Tipos - Personalização.xlsx.txt`; [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/analise_consolidada_gravacoes.md`

### L05 — Laser verde (532 nm)
*Família:* Laser · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* green laser, laser 532, "cool touch"

1. **O que é.** Fonte de 532 nm (segundo harmônico do 1064 nm). Fica entre a fibra e o UV: metais preciosos e alguns plásticos absorvem melhor nessa onda, com menos calor que a fibra.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna).
3. **Materiais.** Compatíveis (segundo fabricantes): ouro, prata, cobre, latão, inox; plásticos técnicos que não reagem ao 1064 nm (UHMWPE, HDPE, PMMA sem aditivo); vidro e superfícies brilhantes [1][2][3]. · Incompatíveis: a medir (fontes são de fabricante). · Cor muda: a medir no Fast.
4. **Arte.** Igual ao L01/L04 (galvo, 1 tom) · traço/texto mínimo: a medir.
5. **Equipamento e insumos.** Marcador galvo com fonte 532 nm · sem tinta · gabarito.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Comprimento de onda | nm | 532 | [1][2] |
| Potência, velocidade, frequência, hatch | — | sem tabela de fabricante encontrada — a medir se a técnica for adotada | — |
| Absorção | — | metais preciosos absorvem bem em 355 e 532 nm; ferrosos em 1064 nm | [3] |

7. **Preparo do produto.** Limpeza com álcool; peça travada.
8. **Testes de qualidade e defeitos.** Contraste contra amostra; corrosão (ASTM B117 como método) se for metal de uso externo [4]. Critérios: a medir.
9. **Tempos e perda.** Sem fonte — a medir se adotar.
10. **Segurança e ambiente.** Classe 4 aberta [5]; 532 nm é luz visível e muito perigosa ao olho — óculos certificados para 532 nm [6]; exaustão com filtro.
11. **Alertas.** Fontes disponíveis são de quem vende a máquina; para ouro/prata/cobre, a Keyence afirma que o UV também resolve [7] — comparar antes de investir.
12. **Fontes.** [1] https://www.gravotech.us/products/integrable-laser-markers/green-laser — Gravotech, laser verde (plásticos com aditivo, ouro, prata, cobre) · [2] https://amtil.com.au/?p=24406 — FOBA green: UHMWPE, HDPE, PMMA sem aditivo; vidro · [3] https://www.laserfocusworld.com/lasers-sources/article/16562901/laser-marking-how-to-choose-the-best-laser-for-your-marking-application — absorção por comprimento de onda · [4] https://www.astm.org/b0117-19.html — ASTM B117 · [5] https://www.keyence.com/products/marker/laser-marker/resources/laser-marking-resources/understanding-laser-classes-laser-safety.jsp · [6] https://www.uibk.ac.at/en/exphys/research/quantumoptics/laser-goggle-calculator/tutorial.html · [7] https://www.keyence.com/products/marker/laser-marker/resources/laser-marking-resources/difference-between-uv-laser-and-fiber-laser-engraving-machines.jsp — UV em cobre, prata, ouro · internas: —

### L06 — Laser rotativo 360° (acessório)
*Família:* Laser · *Código no Gifts/Fast/Bitrix:* variantes "cilíndrica/rotativa" de `LASER`, `LASER_CO2` e `LASER_UV` (`LUV-ROT-01`) no Gifts; Vision360 LFR/LCR/LUR (prováveis variantes rotativas — NÃO VERIFICADO) · *Também chamada:* rotativo, rotary, mandril (chuck), rolo (roller), "laser rotacionado", "laser rotativo" (gravadoras)

1. **O que é.** Eixo que gira a peça cilíndrica sob o laser. No galvo, a arte é fatiada em faixas; cada faixa é marcada no plano e o eixo gira até a próxima. Permite volta inteira (360°) em garrafa, copo, caneta.
2. **Onde a Promo faz.** Interna como acessório + Externa — Gifts tem variantes cilíndrica/rotativa de fibra, CO₂ e UV [GF]; manual de artes: laser normal até 3 cm, rotativo acima de 3 cm em cilíndricos [AR]; gravadoras vendem "Laser Rotativo/Rotacionado" [GR]. Quantos rotativos o Fast tem e em quais máquinas: NÃO VERIFICADO.
3. **Materiais.** Os da fonte usada (L01 fibra, L03 CO₂, L04 UV) em forma cilíndrica ou levemente cônica. · Incompatíveis: peça muito cônica, oval ou com alça que bate no rolo (a medir por produto). · Cor: como na técnica-mãe.
4. **Arte.** Largura da arte = perímetro (π × diâmetro) quando é 360°; marcar o ponto zero (costura) longe do logo · demais regras da técnica-mãe.
5. **Equipamento e insumos.** Rotativo de mandril (prende pela boca/fundo) ou de rolos (peça apoiada) · paquímetro para medir diâmetro · calços para nivelar peça cônica.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Tipo de rotativo | — | mandril (diâmetro do objeto) ou rolo (diâmetro do rolo; diâmetro do objeto não entra) | [1] |
| Passos por volta | passos | dado do fabricante; valores comuns 9.600 / 12.800 / 25.600; teste = 1 volta exata de 360° | [1] |
| Diâmetro do objeto | mm | medir com paquímetro a cada produto; peça cônica = maior diâmetro + correção de cone | [1] |
| Largura da fatia (split) | mm | mínimo = perímetro ÷ passos por volta; fatia menor ajuda peça cônica/torta; fatia maior é mais rápida mas mostra emenda | [1] |
| Sobreposição (overlap) | mm | pequena ao remover pintura/anodizado; zero no recozimento ou marcação direta (senão aparece faixa) | [1] |
| Limite para usar rotativo | cm de diâmetro | > 3 cm usa rotativo; até 3 cm grava no plano | [AR] |
| Velocidade do motor | — | padrão do fabricante; se escorregar no rolo, baixar velocidade máxima e aumentar aceleração | [1] |

7. **Preparo do produto.** Tirar tampa/alça se possível; nivelar a geratriz de cima (linha de foco) com calço; limpar a peça; medir diâmetro real (não o do catálogo).
8. **Testes de qualidade e defeitos.** Volta de teste em fita crepe para conferir emenda e escala [1]; contraste igual em toda a volta. Defeitos: emenda visível (overlap errado), arte esticada/encolhida (passos ou diâmetro errados), faixa fraca nas bordas da fatia (foco cai na curva), peça escorregando no rolo.
9. **Tempos e perda.** A medir no Fast (gravadora cobra o rotativo à parte [GR]).
10. **Segurança e ambiente.** As da técnica-mãe (L01/L03/L04); peça girando — mãos fora durante o ciclo.
11. **Alertas.** Fatia grande demais = laser sai de foco nas bordas e a marca enfraquece [1] · Copo cônico (comum em copo de vidro e garrafa) precisa de correção de cone [1] · Recozimento em inox com overlap cria faixa escura [1].
12. **Fontes.** [1] https://docs.lightburnsoftware.com/2.1/Reference/RotaryMode/RotaryModeGalvo/ — LightBurn, rotativo em laser galvo (passos, fatia, overlap, cone) · internas: [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [AR] `~/Acervo-IA/projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-artes-pdf_3a7ae245.md`; [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/analise_consolidada_gravacoes.md`; [V360] `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Cadastro de Personalização - Vision360/Cadastro - Técnicas - Tipos - Personalização.xlsx.txt`

### L07 — Gravação a laser profunda e em relevo (3D) em metal
*Família:* Laser · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* deep engraving, gravação funda, baixo-relevo a laser, relevo 3D, "efeito moeda"

1. **O que é.** Fibra (de preferência MOPA) em muitas passadas para tirar metal em profundidade (décimos de mm). No relevo 3D, uma imagem em tons de cinza vira mapa de altura: claro = alto, escuro = fundo (ou o inverso).
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna).
3. **Materiais.** Compatíveis: inox, aço, latão, alumínio, titânio [1][2]. · Incompatíveis: chapa fina que empena; peça pintada (a pintura queima nas bordas). · Cor: o fundo sai oxidado/marrom e pede passada de limpeza [1]; alumínio pode receber epóxi preto no fundo [2].
4. **Arte.** Profunda: vetor com preenchimento · Relevo: bitmap em tons de cinza de 300–600 DPI usado como mapa de altura [3] · traço mínimo: a medir no Fast.
5. **Equipamento e insumos.** Fibra MOPA 20 W ou mais + lente curta (F-160) + software com modo 3D/camadas (EZCAD 3D ou similar) [1][3] · opcional epóxi colorido para preencher o fundo [2].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Fonte / lente | W / mm | 20 W MOPA, F-160 (ponto ≈ 45 µm) | [1] |
| Inox — rápido | % / mm/s / kHz / ns | 100 %, 250 mm/s, 60 kHz, 200 ns, em foco | [1] |
| Inox — rápido: hatch e passadas | mm / un. | 0,03 bidirecional; 32 passadas → 200–240 µm; empena até 100 µm | [1] |
| Inox — rápido: tempo | s | 112 s num quadrado de 5×5 mm | [1] |
| Inox — qualidade | % / mm/s / kHz / ns / passadas | 100 %, 900 mm/s, 180 kHz, 200 ns, 0,03 bidirecional, 450 passadas → 200–220 µm sem empenar; 375 s em 5×5 mm | [1] |
| Regra geral inox | — | potência alta, frequência baixa, 250–900 mm/s; limpar o marrom com passada de polimento | [1] |
| Ângulo entre passadas | graus | não publicado; a medir no Fast | — |
| Relevo 3D — resolução da imagem | DPI | 300–600 | [3] |

7. **Preparo do produto.** Peça presa firme (centenas de passadas); limpar com álcool; medir profundidade com relógio comparador ou paquímetro de profundidade.
8. **Testes de qualidade e defeitos.** Profundidade medida × pedida; planicidade (empeno). Defeitos: empeno por calor, fundo marrom/queimado, degrau entre camadas no relevo, rebarba na borda.
9. **Tempos e perda.** Ver tabela: minutos por cm² mesmo em área pequena [1]; perda: a medir.
10. **Segurança e ambiente.** Classe 4 aberta [4]; muito fumo e pó metálico: exaustão com HEPA [5]; peça quente após o ciclo.
11. **Alertas.** É lento — só vender com tempo medido · Escolher entre "rápido" (empena) e "qualidade" (3× mais lento) conforme a peça [1].
12. **Fontes.** [1] https://troteclaser.com/en-au/helpcenter/materials/material-usage-hints/deep-engraving-metal — Trotec, gravação funda em inox · [2] https://epiloglaser.com/assets/downloads/fusionpro-material-settings.pdf — Epilog: alumínio fundo com várias passadas + epóxi · [3] https://www.1laser.com/blogs/topic/3d-laser-carving — mapa de altura em cinza, 300–600 DPI · [4] https://www.keyence.com/products/marker/laser-marker/resources/laser-marking-resources/understanding-laser-classes-laser-safety.jsp · [5] https://www.snapmaker.com/blog/ensure-laser-fume-safety-with-exhaust-system/ · internas: —

### L08 — Gravação a laser sub-superfície em cristal (3D interno)
*Família:* Laser · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* SSLE, gravação interna, cristal 3D, "laser dentro do cristal", 3D crystal

1. **O que é.** Laser verde pulsado (ou UV em máquinas de mesa) focado dentro do bloco de cristal. Cada pulso cria um micro ponto de trinca; milhares de pontos formam a imagem 3D sem tocar a superfície.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna).
3. **Materiais.** Compatíveis: cristal óptico (K9 é o mais comum) e vidro óptico sem bolha [1][2]. · Incompatíveis: vidro comum com bolha, cor ou turvação; acrílico. · Cor: só funciona em material transparente incolor.
4. **Arte.** Nuvem de pontos 3D (modelo 3D ou foto convertida) · 1 tom (branco-gelo) · tamanho máximo = bloco da máquina.
5. **Equipamento e insumos.** Máquina SSLE 532 nm (Nd:YAG bombeado a diodo) com mesa XYZ · blocos de cristal · luvas sem pó.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Comprimento de onda | nm | 532 (UV 355 em máquinas de mesa) | [1][2] |
| Frequência do pulso | Hz | 3.000–4.000 | [1] |
| Largura de pulso | ns | ≤ 6–7 | [1] |
| Diâmetro do ponto | µm | 10–20 (alta), 20–40 (média), 40–80 (entrada) | [1] |
| Velocidade | pontos/s | até 3.500 (dado de fabricante) | [1] |
| Área máxima | mm | 120×120×100 a 400×600×120 conforme modelo | [1] |
| Ajuste por bloco | — | densidade muda entre lotes: rodar padrão de teste em bloco sobra | [2] |

7. **Preparo do produto.** Bloco limpo, sem digital, sem riscos; conferir bolhas e cor contra a luz antes de gravar.
8. **Testes de qualidade e defeitos.** Inspeção contra fundo escuro e luz de LED. Defeitos: trinca que chega à superfície, pontos "queimados" agrupados, camadas desalinhadas, imagem cortada no limite do bloco.
9. **Tempos e perda.** Calcular pelo nº de pontos ÷ 3.500 pontos/s [1]; perda: a medir.
10. **Segurança e ambiente.** Laser Classe 4 dentro de gabinete [3]; 532 nm visível — óculos para 532 nm se abrir [4].
11. **Alertas.** Qualidade do cristal decide o resultado: bolha ou cor = refugo [2] · Dados de velocidade são de quem vende a máquina — confirmar em demonstração.
12. **Fontes.** [1] https://www.mimowork.com/galvo-laser-marking-machine/3d-laser-series-for-subsurface-laser-engraving.html — especificações de máquina SSLE 532 nm · [2] https://www.xtool.com/blogs/how-to/crystal-laser-engraving — cristal K9, teste por densidade, UV como alternativa · [3] https://www.keyence.com/products/marker/laser-marker/resources/laser-marking-resources/understanding-laser-classes-laser-safety.jsp · [4] https://www.uibk.ac.at/en/exphys/research/quantumoptics/laser-goggle-calculator/tutorial.html · internas: —

### L09 — Corte a laser
*Família:* Laser · *Código no Gifts/Fast/Bitrix:* — (Fast tem "corte"/`cut-media` e Bitrix tem Corte Mídia CM01–03, mas é corte de mídia em plotter, não laser) · *Também chamada:* laser cut, recorte a laser, corte CO₂, "vetor" (no software)

1. **O que é.** O CO₂ em modo vetor segue o contorno com potência alta e velocidade baixa até atravessar o material. Usado para recortar acrílico, MDF, couro, feltro, papel e fazer peças sob medida (chaveiro, display, tag).
2. **Onde a Promo faz.** NÃO VERIFICADO — o Fast tem técnica "corte"/`cut-media` [FG] e o Bitrix tem Corte Mídia CM01–03 [BX], mas é corte de mídia (plotter). O CO₂ do Fast (LC01–02) pode cortar, mas não há evidência de uso para corte.
3. **Materiais.** Compatíveis (CO₂): acrílico, madeira/MDF, compensado (cola pode pegar fogo — consultar), couro legítimo, papel/papelão, feltro, tecido [1][2]. · Proibidos: PVC/vinil/courino, policarbonato, ABS, isopor, fibra de vidro [2]. · Metal: o CO₂ de mesa não corta metal [2]. · Cor: não muda o corte; acrílico de cores diferentes pode pedir ajuste.
4. **Arte.** Vetor fechado em linha fina (espessura "hairline" conforme o software) · cor de linha separa corte de gravação · compensar a largura do corte (kerf) em encaixes — valor a medir no Fast.
5. **Equipamento e insumos.** CO₂ de mesa 50–120 W, mesa colmeia ou de lâminas, Air Assist forte, exaustor com filtro, extintor ao lado.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção). Valores Epilog, colunas 50 / 60 / 80 / 120 W, "f" = frequência na escala do painel Epilog:

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Acrílico 3 mm | s / p / f | 6/8/12/20 s, 100 p, f 100 | [1] |
| Acrílico 6 mm | s / p / f | 3/4/6/10 s, 100 p, f 100; foco ~2 mm mais perto da lente melhora a borda | [1] |
| Acrílico 9,5 mm | s / p / f | 2/2/3/5 s, 100 p, f 100 (2 passadas em material grosso) | [1] |
| Madeira 3 mm | s / p / f | 6/8/12/20 s, 100 p, f 10 | [1] |
| Madeira 6 mm | s / p / f | 3/4/6/10 s, 100 p, f 10; várias passadas baixando o foco | [1] |
| Lâmina fina de madeira | s / p / f | 40/40/50/50 s, 100/90/80/60 p, f 10 | [1] |
| Couro 3 mm | s / p / f | 40/50/60/75 s, 100 p, f 50 | [1] |
| Papelão cinza (mat board) | s / p / f | 25/25/30/30 s, 40/30/40/30 p, f 50 | [1] |
| Air Assist — corte | bar | 1–3 | [3] |
| Largura do corte (kerf) | mm | varia com espessura e tipo; velocidade baixa alarga o corte — a medir no Fast | [4] |
| Acabamento da borda | — | acrílico extrudado dá borda polida a chama; fundido grava melhor | [1] |

7. **Preparo do produto.** Material plano (empeno tira de foco); manter filme protetor do acrílico; prender chapa leve; limpar a mesa de restos (risco de fogo).
8. **Testes de qualidade e defeitos.** Cortar um quadrado/círculo de teste na sobra [1]; medir peça com paquímetro contra o desenho. Defeitos: não atravessou, borda queimada/amarelada, chama, peça solta caindo e pegando fogo, cota fora por kerf não compensado.
9. **Tempos e perda.** A medir no Fast.
10. **Segurança e ambiente.** Classe 4 aberta, Classe 1 só fechada e intertravada [5]; **nunca deixar cortando sozinho** — isopor é a maior causa de incêndio em laser [2]; PVC solta cloro/ácido e destrói a máquina [2][6]; exaustão com pré-filtro + HEPA + carvão; MDF entope filtro rápido [7].
11. **Alertas.** Composição desconhecida = não corta [2] · Couro sintético quase sempre é PVC ou PU: pedir ficha do fornecedor antes · Compensado e MDF variam de cola entre lotes — testar · Não confundir com o "corte" de mídia (plotter) do Fast [FG][BX].
12. **Fontes.** [1] https://epiloglaser.com/assets/downloads/fusionpro-material-settings.pdf — Epilog Fusion Pro, corte CO₂ 50–120 W · [2] https://cloud.wikis.utexas.edu/wiki/spaces/SOAdigitech/pages/75236331 — materiais proibidos e gases (UT Austin) · [3] https://www.stylecnc.com/blog/laser-air-assist-guide.html — pressão do Air Assist no corte · [4] https://research.yale.edu/laser-cutting — kerf varia com espessura e composição · [5] https://www.keyence.com/products/marker/laser-marker/resources/laser-marking-resources/understanding-laser-classes-laser-safety.jsp · [6] https://www.thunderlaserusa.com/knowledge/can-i-cut-vinyl-pvc-in-a-laser · [7] https://www.snapmaker.com/blog/ensure-laser-fume-safety-with-exhaust-system/ · internas: [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql` e `20261124111000_add_techniques_personalizacao.sql`; [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`

## 3. Serigrafia

### S01 — Serigrafia plana em rígidos (vinílica/solvente)
*Família:* Serigrafia · *Código no Gifts/Fast/Bitrix:* Bitrix SVP01–05 (SPA 1300) · Fast `silk-vinyl-flat` · Gifts SERIGRAFIA "Vinílica UV Plana" (SERIUV-*) · Vision360 `SVP` · *Também chamada:* silk plano, silk vinílico, silkscreen, screen printing, "Silk plano" e "Serigrafia" nas gravadoras

1. **O que é.** A tinta passa pela tela (malha esticada no quadro) só onde a emulsão foi aberta, empurrada pelo rodo, sobre peça rígida e plana. Tinta à base de solvente que seca por evaporação (1 componente) ou com catalisador (2 componentes).
2. **Onde a Promo faz.** Interna (Fast) + externa — Bitrix SVP01–05 [BX]; Fast `silk-vinyl-flat` [FG]; O.S. "Serigrafia Vinílica Plana" [DS]; gravadoras com "Silk plano" [GR]. Nº físico de máquinas NÃO VERIFICADO.
3. **Materiais.** Compatíveis: PVC rígido, PS, ABS/SAN, PC, acrílico (PMMA), PETG, papel/cartão, madeira [2]; PE e PP só tratados (chama ou corona) [1]; metal, poliamida e superfícies envernizadas pedem catalisador [1]. No cadastro interno: Vinílica → adesivo; Seribrill → polietileno tratado; Seriplast → couro; Seriepóxi → acrílico [V360]. Incompatíveis: PP/PE sem tratamento; silicone (ver S09); vidro e porcelana com exigência de lava-louças (ver S04). Cor do produto muda o resultado: sim — em peça escura a tinta de opacidade média some; usar branco de base (2 passadas, com registro).
4. **Arte.** Vetor · 1 tela por cor (nº de cores = nº de telas; limite prático a medir no Fast) · degradê só por retícula (malha fina 150-27 a 180-27 para quadricromia) [3] · traço mínimo e texto mínimo: a medir no Fast · cor de base: branco por baixo em peça escura · cor pela escala Pantone Solid Coated [TG].
5. **Equipamento e insumos.** Mesa/berço plano manual ou semiautomático · tinta vinílica/sintética Gênesis [V360] ou linha equivalente (Marabu Pol PY para PP/PE, Libra LIP/LIG para PVC/PS/papel) [1][2] · tela de poliéster resistente a solvente; emulsão ou filme capilar resistente a solvente [1][3] · gabarito (berço) que trave a peça na mesma posição.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Malha da tela (cadastro interno, vinílica/sintética/Seribrill/Seriepóxi) | fios/cm (lido como fios/cm; ×2,54 = fios/pol) | 120 (≈305 fios/pol); Seriplast 100 | [V360] |
| Malha (fabricante, PP/PE externo duradouro) | fios/cm-µm do fio | 77-55 a 90-40 | [1] |
| Malha de referência (PVC/papel, brilho) | fios/cm-µm | 120-34 | [2] |
| Demãos | nº | 1 (todas as tintas a solvente do cadastro) | [V360] |
| Diluição | fração da tinta | 0,1 (lido como 10 %) | [V360] |
| Diluente (fabricante) | % | 10–20 (Marabu UKV 1/UKV 2) | [1] |
| Catalisador (quando 2 comp.) | % | 10 (H 1, H 2 ou HT 1) | [1] |
| Pré-reação após catalisar | min | 15 | [1] |
| Vida útil da mistura (pot life) a 20 °C | h | 12–14 (H 1) · 8–10 (H 2) · HT 1 só reage a 150 °C/30 min | [1] |
| Tratamento de PP/PE (tensão superficial) | mN/m (= dyn/cm) | 42–48 | [1] |
| Perfil do rodo (cadastro) | — | "90º canto vivo ou reto" | [V360] |
| Dureza do rodo (substrato rígido liso) | Shore A | 80–90 | [6] |
| Ângulo do rodo | graus | 60 (padrão) · 75 (detalhe fino) | [6] |
| Fora de contato (off-contact) | mm | 1,6–3,2 | [6] |
| Tensão da tela | N/cm | 20–30 (básico) · 30–45 (detalhe/embalagem) | [4] |
| Emulsão sobre a malha (EOM) | % da espessura da tela | 10–20 | [5] |
| Filtrar tinta diluída | µm | 25 | [1][2] |
| Secagem ao ar 20 °C (até sobreimprimir) | min | 20–30 (PY) · 15–20 (LIG) | [1][2] |
| Secagem em túnel 50 °C (até empilhar) | s | 30–60 (PY) · 30–40 (LIG) | [1][2] |
| Temperatura mínima com catalisador | °C | ≥ 15 (abaixo disso dano irreversível) | [1] |
| Rendimento | m²/kg | 64–69 (vinílica, sintética, Seriplast, Seribrill); 47,2 (Seriepóxi) | [V360] |

7. **Preparo do produto.** Limpar gordura e dedo (álcool isopropílico ou o limpador indicado na FISPQ). PP e PE: flambar ou corona logo antes de imprimir e medir com caneta de dyna (meta 42–48 mN/m); alternativa no PP é o primer incolor P 2 [1]. Em multicor, não flambar entre uma cor e outra (perde aderência entre camadas) [1].
8. **Testes de qualidade e defeitos.** Aderência por quadriculado ISO 2409 → 6 cortes por direção, espaçamento 1 mm em plástico/metal com camada até 60 µm, 2 mm de 61–120 µm; classificação 0 a 5 [7]; critério de aprovação a definir no Fast (mercado costuma aceitar 0–1 — NÃO VERIFICADO). Fita: a da norma (3M 610 / Tesa 4104 são as usuais — NÃO VERIFICADO). Fricção com álcool: a medir no Fast. Defeitos típicos: falta de aderência em PP/PE não tratado; tinta secando na tela (falta retardador); borrão por fora de contato baixo; serrilhado por EOM fino; bolha por tinta não filtrada [1][6].
9. **Tempos e perda.** Setup, tempo por peça e perda: a medir no Fast.
10. **Segurança e ambiente.** Tinta e diluente a solvente (COV): exaustão no posto e na secagem; FISPQ de cada tinta e auxiliar (Marabu publica conforme Reg. CE 1907/2006) [1]. Limpadores inflamáveis: ponto de fulgor 42 °C (UR 3), 52 °C (UR 4), 72 °C (UR 5) — preferir o de fulgor mais alto [3]. Luvas e óculos. Estopa e resto de tinta = resíduo perigoso (descarte conforme FISPQ).
11. **Alertas.** O Gifts e o Bitrix chamam de "Vinílica/UV" — confirmar na FTPT se a tinta é solvente (esta ficha) ou UV (S03), porque cura, teste e prazo mudam. Catalisador vence: passou do pot life, a tinta parece boa mas perde aderência [1]. Catalisador é sensível à umidade: lata sempre fechada [1]. Caneta de metal: 5 × 1,2 cm é a área de serigrafia definida [MG].
12. **Fontes.** [1] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Marabu_Pol_PY_Tech_Data_Sheet.pdf — Marabu Mara Pol PY, ficha técnica v8, 2017 · [2] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Marabu_Gloss_LIG_Tech_Data_Sheet.pdf — Marabu Libra Gloss LIG, v7, 2017 · [3] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Marabu_Ultra_Glass_UVGL_Tech_Data_Sheet.pdf — Marabu Ultra Glass UVGL, v21, 2020 (malha de quadricromia, limpadores) · [4] https://lawsonsp.com/blogs/education-and-training/mesh-versus-fabric-high-tension-meshes-in-modern-screen-printing — tensão de tela, 2025 · [5] https://screenprinting.com/blogs/news/understanding-emulsion-over-mesh-eom-deep-dive-with-colin — EOM, 2024 · [6] https://www.printablepress.com/screen-printing-squeegee-guide/ — rodo: dureza, ângulo, fora de contato, 2026 · [7] https://cdn.standards.iteh.ai/samples/76041/7576c7ae546c437dafe5ede5f518aa7c/ISO-2409-2020.pdf — ISO 2409:2020 (amostra) · internas: [V360] `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Cadastro de Personalização - Vision360/Cadastro - Tintas.xlsx.txt`; [TG] `.../Banco de Dados - Tabelas/Tintas/GUIA_COMPLETO_TINTAS_PANTONE.md.txt`; [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`; [DS] `~/projetos/Promo_Design_V2/src/features/service-orders/types.ts:76-94`; [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/`; [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`

### S02 — Serigrafia cilíndrica/rotativa
*Família:* Serigrafia · *Código no Gifts/Fast/Bitrix:* Bitrix SVR01–05 (SPA 1304) · Fast `silk-vinyl-rotative` · Gifts SERIGRAFIA "Vinílica UV Cilíndrica" · Vision360 `SVR` · *Também chamada:* silk rotativo, silk cilíndrico, silk giratório, screen cilíndrico, "Silk Cilíndrico/Giratório" nas gravadoras

1. **O que é.** Serigrafia em peça cilíndrica (garrafa, copo, caneta, squeeze): a peça gira apoiada em rolos ou mandril enquanto a tela anda na horizontal sob o rodo parado. Dá volta parcial ou 360° na peça.
2. **Onde a Promo faz.** Interna (Fast) + externa — Bitrix SVR01–05 [BX]; Fast `silk-vinyl-rotative` [FG]; O.S. "Serigrafia Vinílica Rotativa" [DS]; gravadoras com "Silk Cilíndrico/Giratório" [GR].
3. **Materiais.** Compatíveis: corpo cilíndrico de PP/PE tratado, PET, PVC, metal e vidro com a tinta certa para cada um (mesmas tintas de S01/S03/S04) [1][2]. Regra interna: em plástico, serigrafia cilíndrica só no corpo cilíndrico [MG]. Incompatíveis: peça cônica ou oval sem dispositivo próprio; área com ressalto, rosca ou alça no caminho do rodo. Cor do produto muda o resultado: sim — peça escura pede branco de base (2 passadas e registro entre elas).
4. **Arte.** Vetor · 1 tela por cor, com registro pela marca da peça · degradê só por retícula · traço e texto mínimo: a medir no Fast · arte planificada no comprimento real da volta (diâmetro × 3,14) e na altura útil · em caneta, área de serigrafia 5 × 1,2 cm [MG].
5. **Equipamento e insumos.** Máquina de silk cilíndrico com engrenagem/correia que casa a velocidade da tela com a rotação da peça [3] · tinta conforme o material (S01 solvente, S03 UV, S04 epóxi) · tela igual à da S01 · mandril/rolos e pino de registro; em frasco mole, mandril de apoio ou ar para a parede não ceder [3].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Diâmetro de impressão (medir com a peça sob pressão de trabalho) | mm | medir peça a peça; variação entre cavidades de molde 0,13–0,38 mm | [3] |
| Engrenagem de passo (máquina métrica, módulo 1,0) | nº de dentes | = diâmetro em mm (40 mm → 40 dentes) | [3] |
| Engrenagem (máquina em polegada, passo 20) | nº de dentes | = diâmetro em pol × 20 (arredondar para baixo) | [3] |
| Malha (tinta solvente no cadastro) | fios/cm | 120 | [V360] |
| Malha (tinta UV para frasco PE/PP) | fios/cm-µm | 150-31 (referência de cura) | [2] |
| Tratamento PE/PP | mN/m | 42–48 (chama obrigatória em UV de frasco) | [1][2] |
| Demãos | nº | 1 (solvente, cadastro) | [V360] |
| Diluição | fração | 0,1 (lido como 10 %) | [V360] |
| Dureza / ângulo do rodo | Shore A / graus | a medir no Fast (geral: 80–90 em rígido liso; 60–75°) | [4] |
| Fora de contato | mm | a medir no Fast (geral 1,6–3,2) | [4] |
| Cura UV de frasco PE/PP (se tinta UV) | mJ/cm² | ≈100 | [2] |
| Velocidade de máquina automática (referência) | ciclos/min | até 100 | [2] |

7. **Preparo do produto.** Limpar. PP/PE: flambar logo antes de imprimir, sem flambar entre cores [1][2]. Conferir ovalização e rebarba do molde: a variação de diâmetro entre cavidades desloca o registro [3].
8. **Testes de qualidade e defeitos.** Quadriculado ISO 2409 (ver S01) [5]; tinta UV em PE/PP só testar minutos depois — aderência pode levar até 24 h [2]. Defeitos típicos: registro errado porque a peça não encostou no pino na volta de impressão [3]; emenda sobreposta ou aberta no 360° (diâmetro ou engrenagem errados) [3]; borrão por fora de contato; falha de aderência por chama fraca.
9. **Tempos e perda.** Setup, tempo por peça e perda: a medir no Fast.
10. **Segurança e ambiente.** Igual à S01 (solvente) ou S03 (UV). Chama de flambagem: extintor, sem solvente aberto perto do maçarico. Partes giratórias: proteção de mão.
11. **Alertas.** Multicor UV em frasco: a janela para sobreimprimir é curta; imprimir todas as cores em linha na mesma passada [2]. Peça cônica (copo) exige dispositivo cônico — não usar o cilíndrico. Rotativo ≠ tampografia: área curva pequena ou com relevo vai para T02.
12. **Fontes.** [1] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Marabu_Pol_PY_Tech_Data_Sheet.pdf — Marabu Mara Pol PY v8, 2017 · [2] https://www.coates.de/images/AOestreich/PDS_SD_80UV.pdf — Coates 80UV, tinta UV para frascos PE/PP · [3] https://plasticsdecorating.com/articles/2000/tooling-for-screen-printing-plastic-containers/ — Plastics Decorating, "Tooling for Screen Printing Plastic Containers", 2000 · [4] https://www.printablepress.com/screen-printing-squeegee-guide/ — guia de rodo, 2026 · [5] https://cdn.standards.iteh.ai/samples/76041/7576c7ae546c437dafe5ede5f518aa7c/ISO-2409-2020.pdf — ISO 2409:2020 (amostra) · internas: [BX], [FG], [DS], [GR], [MG], [V360] (caminhos na S01)

### S03 — Serigrafia com tinta de cura UV
*Família:* Serigrafia · *Código no Gifts/Fast/Bitrix:* mesmos de S01/S02 (Gifts "Vinílica UV Plana/Cilíndrica", SERIUV-*; Bitrix "Silk Vinílico/UV" SVP/SVR) · *Também chamada:* silk UV, serigrafia UV, UV screen printing

1. **O que é.** Serigrafia com tinta sem solvente que só endurece sob luz UV (lâmpada de mercúrio ou LED). Cura em segundos na esteira, brilho alto e boa resistência química.
2. **Onde a Promo faz.** NÃO VERIFICADO — o Gifts chama a variante de "Vinílica UV" e o Bitrix de "Silk Vinílico/UV", mas nenhuma fonte diz se a tinta usada é UV ou vinílica a solvente [GF][BX]. O cadastro interno de tintas (51 tintas Gênesis) não tem nenhuma tinta UV [V360].
3. **Materiais.** Compatíveis: PE/PP tratados (frascos) [1]; vidro de embalagem e de mesa pré-tratado, cerâmica vidrada, metal, alumínio anodizado, superfícies envernizadas (linha para vidro) [2]. Incompatíveis: peça que não passa no túnel UV (sombra, cavidade); PE/PP sem chama. Cor do produto muda o resultado: sim — branco e cores opacas curam mais devagar (12 × 20 m/min na mesma lâmpada) e a cor do vidro altera a cura [2].
4. **Arte.** Vetor · 1 tela por cor · degradê por retícula com malha 150-27 a 180-27 [2] · traço/texto mínimo: a medir no Fast · branco de base em peça escura (cura mais lenta) [2].
5. **Equipamento e insumos.** Túnel/esteira UV com lâmpada de mercúrio de média pressão (120–240 W/cm) e refletor focado [1][2] · tinta UV 1 componente (frasco PE/PP) ou 2 componentes com promotor de aderência (vidro) [1][2] · tela de malha fina e filme capilar fino [2] · radiômetro/integrador UV para medir a dose (mJ/cm²) [1].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Potência da lâmpada (Hg média pressão) | W/cm | 120–200 (frasco PE/PP) · 180–240 (vidro) | [1][2] |
| Dose UV (malha 150-31, fundo branco) | mJ/cm² | ≈100 (medida com integrador Kühnast 250–410 nm) | [1] |
| Velocidade de esteira, cores padrão / opacas | m/min | 20 / 12 (1 lâmpada 180–240 W/cm) | [2] |
| Malha (vidro) | fios/cm-µm | 120-34 a 165-27; recomendada 140-31 | [2] |
| Tensão da tela | N/cm | > 16 (alta e uniforme) | [2] |
| Filme capilar | µm | 15–20 | [2] |
| Promotor de aderência (vidro, UV-HV 8) | % | 2 (cores) · 4 (branco/opacas) · 5 (metálicas) | [2] |
| Pot life com promotor | h | ≈8 a 18–25 °C | [2] |
| Pré-reação | min | 15 | [2] |
| Diluente UV (monômero reativo) | % | 1–10 (vidro) · máx. 10 (frasco) | [1][2] |
| Endurecedor opcional (frasco, UV/H) | tinta:endurecedor | 20:1 em peso | [1] |
| Tensão superficial mínima (vidro) | mN/m | > 44 | [2] |
| Tratamento PE/PP | — | chama obrigatória | [1] |
| Pós-cura até aderência final | h | 24 (ou 30 min a 140 °C, vidro) | [1][2] |
| Dureza do rodo (tinta UV) | Shore A | 80–90 | [3] |

7. **Preparo do produto.** PE/PP: flambar antes, com potência ajustada à cadência da máquina [1]. Vidro: limpo, sem grafite, silicone, pó, gordura ou dedo; flambar logo antes; em vidro com revestimento de fábrica (cold-end) a chama é decisiva; o melhor resultado é com pré-tratamento Pyrosil/Uvitro [2]. Promotor de aderência: trabalhar acima de 15 °C e evitar umidade alta nas horas seguintes [2].
8. **Testes de qualidade e defeitos.** Aderência só minutos depois da cura e repetir em 24 h [1][2]. Lava-louças (linha vidro, após 24 h): ≥ 500 ciclos domésticos a 65 °C/130 min com detergente tipo B; metálico prata ≈ 150 ciclos [2]. Fricção: 500 vaivéns com etanol e 100 com acetona/MEK, 350 g [2]. EN 12875: norma não consultada nesta pesquisa. Quadriculado ISO 2409 (ver S01). Defeitos típicos: superfície pegajosa (dose baixa, lâmpada velha, excesso de diluente) [2]; descola em PE/PP (chama fraca); cor seguinte não adere (sobreimpressão fora da janela) [1].
9. **Tempos e perda.** Setup, tempo por peça e perda: a medir no Fast (o Fast não tem túnel UV registrado nas fontes internas).
10. **Segurança e ambiente.** Tinta UV irrita a pele: luvas nitrílicas, lavar com água e sabão na hora [2]. Lâmpada UV: blindagem do túnel e óculos com proteção UV; ozônio da lâmpada de mercúrio: exaustão. Peça refugada sem cura completa vira resíduo perigoso igual à tinta líquida [2]. Mesmo curada pode restar monômero residual — avaliar em peça de contato com alimento [2].
11. **Alertas.** Medidores de dose UV não são padronizados entre marcas: o número só vale com o mesmo aparelho [1]. Mais diluente = cura mais lenta e superfície mais mole [2]. Vidro: regra interna limita vidro a Laser UV, Decalque, Serigrafia epóxi e Jato de areia [MG] — tinta UV em vidro seria variante nova, pedir decisão do dono.
12. **Fontes.** [1] https://www.coates.de/images/AOestreich/PDS_SD_80UV.pdf — Coates 80UV, tinta UV para PE/PP · [2] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Marabu_Ultra_Glass_UVGL_Tech_Data_Sheet.pdf — Marabu Ultra Glass UVGL, v21, 14/07/2020 · [3] https://www.printablepress.com/screen-printing-squeegee-guide/ — guia de rodo, 2026 · internas: [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md` §2.2; [BX]; [V360] (`Cadastro - Tintas.xlsx.txt`); [MG]

### S04 — Serigrafia epóxi bicomponente (vidro e metal)
*Família:* Serigrafia · *Código no Gifts/Fast/Bitrix:* Gifts variante SERIGRAFIA_EPOXI_VIDRO (aprovada 04/12/2026, sem preço) · tinta Gênesis Seriepóxi E.4 no cadastro · *Também chamada:* silk epóxi, serigrafia 2K, tinta de duas partes, "glass ink"

1. **O que é.** Serigrafia com tinta epóxi + endurecedor (catalisador) que endurece por reação química, não só por secagem. Feita para vidro, cerâmica e metal; com estufa fica resistente a lava-louças sem precisar de forno de queima.
2. **Onde a Promo faz.** NÃO VERIFICADO — variante aprovada no Gifts em 04/12/2026, sem preço; tinta Seriepóxi E.4 no cadastro [V360][MG][GF]; produção real não comprovada.
3. **Materiais.** Compatíveis: vidro, cerâmica, metais (inclusive alumínio anodizado fino), cromado, superfícies envernizadas, termofixos [1]. Regra interna: vidro aceita Serigrafia epóxi; porcelana/cerâmica também [MG]. O cadastro Gênesis indica Seriepóxi para acrílico [V360]. Incompatíveis: uso externo ou sol direto (a resina epóxi calcina e muda a cor) [1]. Cor do produto muda o resultado: sim — branco forte escurece se a peça vive acima de 40 °C [1]; vidro colorido muda a leitura da cor.
4. **Arte.** Vetor · 1 tela por cor · degradê só por retícula (malha fina) · traço/texto mínimo: a medir no Fast · branco de base em vidro transparente quando a cor precisa "fechar" · imitação de jateado (fosco leitoso/acetinado) existe na linha [1].
5. **Equipamento e insumos.** Mesa plana (S01) ou cilíndrica (S02) · tinta epóxi 2 componentes (Seriepóxi Gênesis [V360] ou equivalente Marabu GL) + endurecedor + diluente [1] · tela resistente a solvente · estufa que segure 140 °C por 30 min [1]. O forno de decalque é Jung com regulagem de temperatura [DQ] — se ele controla bem 140 °C é NÃO VERIFICADO.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Endurecedor (proporção em peso) | % | 5 (20:1) ou 10 (10:1); branco ou mistura com > 50 % de branco: só 5 | [1] |
| Catalisador (guia interno, faixa geral 2 comp.) | % | 10–30 | [TG] |
| Diluente | % | 5–10 (GLV) | [1] |
| Pot life a 20 °C | h | 12 (5 %) · 6 (10 %) | [1] |
| Pot life a 30 °C | h | 8 (5 %) · 4 (10 %) | [1] |
| Ambiente de impressão | °C / % UR | 20–25 / 45–60 | [1] |
| Tensão superficial mínima | mN/m | ≥ 38 | [1] |
| Malha (cadastro Seriepóxi) | fios/cm | 120 | [V360] |
| Malha (fabricante) | fios/cm-µm | 68-64 a 90-48 (cobertura) · 100-40 a 120-34 (detalhe) | [1] |
| Demãos / diluição (cadastro) | nº / fração | 1 / 0,1 | [V360] |
| Rendimento (cadastro) | m²/kg | 47,2 | [V360] |
| Camada seca (serigrafia) | µm | 5–12 | [1] |
| Seco ao toque / sobreimprimir a 20 °C | min | ≈30 / ≈50 | [1] |
| Dureza final ao ar (20 °C) | dias | 4–6 | [1] |
| Estufa para lava-louças | °C × min | 140 × 30 (com 10 % de endurecedor) | [1] |
| Ar quente entre cores (rápido) | °C × s | ≈200 × 2–3 | [1] |
| Temperatura mínima nas primeiras 12 h | °C | ≥ 15 | [1] |

7. **Preparo do produto.** Vidro limpo e totalmente sem grafite, silicone, pó e gordura (marca de dedo derruba aderência); flambar logo antes de imprimir [1]. Misturar endurecedor, mexer, ajustar com diluente e mexer de novo [1]. Multicor: só secar a superfície de cada cor e levar tudo junto à estufa no fim [1].
8. **Testes de qualidade e defeitos.** Lava-louças: com 10 % e estufa 140 °C/30 min, 300 ciclos domésticos a 65 °C com detergente tipo B [1]; sem estufa, a resistência à água cai [1]. Fricção: 50 vaivéns com MEK e com álcool, 450 g, após estufa [1]. Aderência e risco finais só 24 h após a estufa [1]. EN 12875: não consultada. Defeitos típicos: aderência fraca por pot life vencido (a tinta parece boa) [1]; manchas/perda de ligação por umidade > 60 % ou água antes de curar [1]; bolha (tinta não filtrada em 25 µm) [1]; amarelado do amarelo-laranja GL 022 na estufa (limite 80 °C) [1].
9. **Tempos e perda.** Setup, tempo por peça e perda: a medir no Fast. Atenção ao prazo: cura completa ao ar leva 4–6 dias [1].
10. **Segurança e ambiente.** Solvente (COV) + endurecedor: exaustão, luvas nitrílicas, óculos; FISPQ de tinta, endurecedor e diluente (Reg. CE 1907/2006) [1]. Endurecedor sensível à umidade: lata sempre fechada [1]. Sobra catalisada não volta para a lata: descartar como resíduo perigoso. Estufa: luva térmica.
11. **Alertas.** Não misturar com outras tintas ou auxiliares de outra linha [1]. Ímã atrapalhando o preto GL 073: usar GL 273 [1]. Não é vitrificável: em porcelana de uso pesado o decalque com queima (V01) resiste mais — confirmar com o dono qual técnica vender. Borossilicato: regra interna só parede simples e lote piloto [DQ].
12. **Fontes.** [1] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Glass_Ink_GL_Technical_Data_Sheet.pdf — Marabu Glass Ink GL, v09, 17/12/2013 · internas: [V360] `Cadastro - Tintas.xlsx.txt` (Seriepóxi E.4); [TG] `GUIA_COMPLETO_TINTAS_PANTONE.md.txt`; [GF] `C_personalizacao.md` §2.2; [MG] `02-MODELOS-DE-GRAVACAO.md`; [DQ] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/14-POP-QUEIMA-DECALQUE-RASCUNHO.md` e `13-O-QUE-FOI-DEFINIDO.md` §10

### S05 — Serigrafia têxtil plastisol
*Família:* Serigrafia têxtil · *Código no Gifts/Fast/Bitrix:* Bitrix ST01–09 (SPA 1296) · Fast `silk-textile` · Gifts SERIGRAFIA "Têxtil" · Vision360 `ST` · *Também chamada:* silk têxtil, silk em camiseta, plastisol, estampa silk

1. **O que é.** Serigrafia em tecido com plastisol: tinta de PVC que não seca ao ar e só "cura" (funde) no calor. Fica por cima do tecido, cobre bem em malha escura e dura muitas lavagens se curada certo.
2. **Onde a Promo faz.** Interna (Fast) — Bitrix ST01–09 [BX]; Fast `silk-textile` [FG]; Gifts "Têxtil" [GF]; tintas Gênesis plastisol no cadastro [V360].
3. **Materiais.** Compatíveis: algodão, mistura algodão/poliéster, poliéster (com tinta de baixa cura/anti-migração), sacolas de tecido [1]. Incompatíveis: tecido que não aguenta ~160 °C; nylon e impermeáveis sem tinta própria (testar — a medir no Fast). Cor do produto muda o resultado: sim — malha escura pede branco de base + flash; poliéster tingido (e sublimado) migra corante para a tinta acima de ~127–143 °C [1].
4. **Arte.** Vetor · 1 tela por cor (+ base branca em escuro) · degradê por retícula (malha alta) · traço/texto mínimo: a medir no Fast · cor de base: branco por baixo em tecido escuro.
5. **Equipamento e insumos.** Carrossel manual/automático · flash (cura rápida entre cores) · estufa de esteira · plastisol Gênesis (Stamp Soft, Super Opaco) [V360] · tela de poliéster; emulsão sem ftalato [3] · berço/palete com cola de palete sem ftalato [3] · termômetro de sonda (termoprobe) ou fita térmica [1][3].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Malha — Stamp Soft / Super Opaco (cadastro) | fios/cm (≈ fios/pol) | 120 (≈305) / 90 (≈230) | [V360] |
| Demãos | nº | 2 | [V360] |
| Diluição | fração | 0,05 (lido como 5 %) | [V360] |
| Rendimento Stamp Soft / Super Opaco | m²/kg | 15,5 / 14,8 | [V360] |
| Cura (temperatura no filme inteiro de tinta) | °C | 160 | [3][1] |
| Tempo na estufa | s | ≈60 (menos de 30 não recomendado) | [1] |
| Tempo mínimo da tinta na temperatura de cura | s | 3–5 (camada grossa: mais) | [1] |
| Flash entre cores (temperatura da tinta) | °C × s | 93–107 × 2–5, só até perder a pegajosidade | [1] |
| Faixa de baixa cura (poliéster, anti-migração) | °C | 127–143 | [1] |
| Dureza do rodo (plastisol, malha 110–160 fios/pol) | Shore A | 70–75 | [4] |
| Ângulo do rodo | graus | 60 | [4] |
| Fora de contato | mm | 1,6–3,2 | [4] |
| Tensão da tela | N/cm | 20–30 (geral) · 18–35 (boletim de tinta têxtil) | [5][2] |
| EOM | % | 10–20 (malha baixa ≈20) | [6] |
| Ftalatos (produto infantil, EUA/CPSIA) | % em massa | ≤ 0,1 de cada um dos 8 ftalatos restritos | [7] |

7. **Preparo do produto.** Peça seca e sem goma solta; pré-prensar se estiver úmida (umidade é dissipador de calor na cura) [1]. Fixar no palete com cola de palete compatível [3]. Em poliéster, usar base bloqueadora (cinza/preta) contra migração [1].
8. **Testes de qualidade e defeitos.** Esticamento: depois de esfriar, esticar 5 cm de estampa até trincar e comparar com a elasticidade do tecido [1]. Fricção (AATCC 8, escala de cinza ISO 105-A03): seco ≥ 4,0 e úmido ≥ 3,0 é o exigido pela maioria das marcas [1]. Lavagem: 5 ciclos lavar/secar a 40 °C (poliéster/efeitos) ou 60 °C (algodão) [1]. ISO 6330 / ISO 105-C06 / ISO 105-X12: textos não consultados. Defeitos típicos: subcura (racha no esticamento, sai na lavagem) [1][3]; flash demais (tinta fica pegajosa e a camada de cima não adere) [1]; migração de corante (branco vira rosa em poliéster vermelho) [1]; queima/encolhimento do tecido por estufa quente demais [1].
9. **Tempos e perda.** Setup, tempo por peça e perda: a medir no Fast. Referência de capacidade de estufa (fabricante): 600–800 camisetas/h em produção rápida [1].
10. **Segurança e ambiente.** Plastisol sem solvente, mas a estufa solta fumos: exaustão. Ftalatos: exigir tinta, emulsão e cola de palete "non-phthalate" e não misturar com plastisol comum (contaminação viola a lei de consumo) [3][7]; REACH (UE): não consultado. Limpeza da tela com removedor de plastisol; estopa = resíduo perigoso. Luva térmica no flash e na estufa.
11. **Alertas.** Cura se mede na tinta (sonda no filme), não no mostrador da estufa [1][3]. Não lavar a seco, não alvejar e não passar ferro em cima da estampa [3]. Camiseta de poliéster: perguntar antes se é tingida/sublimada (risco de migração) [1].
12. **Fontes.** [1] https://www.avient.com/sites/default/files/2020-09/wilflex-ink-curing-tips-2020.pdf — Wilflex/Avient, "Ink Curing Tips", 2020 · [2] https://cdn.shopify.com/s/files/1/0135/5287/7625/files/Zodiac-AQUARIUS-Bright-Discharge-Range-PIB-V4.pdf — Avient Aquarius (boletim de tinta têxtil: tensão) · [3] https://cdn.shopify.com/s/files/1/0513/2635/3588/files/10150PFXFNS_Epic_Finesse.pdf — Wilflex Epic Finesse PIB, 2013 (cura 160 °C, não ftalato) · [4] https://www.printablepress.com/screen-printing-squeegee-guide/ — guia de rodo, 2026 · [5] https://lawsonsp.com/blogs/education-and-training/mesh-versus-fabric-high-tension-meshes-in-modern-screen-printing — tensão, 2025 · [6] https://screenprinting.com/blogs/news/understanding-emulsion-over-mesh-eom-deep-dive-with-colin — EOM, 2024 · [7] https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Phthalates-Information — CPSC, ftalatos 0,1 % · internas: [V360] `Cadastro - Tintas.xlsx.txt`; [BX]; [FG]; [GF]

### S06 — Serigrafia têxtil base d'água e corrosão (descarga)
*Família:* Serigrafia têxtil · *Código no Gifts/Fast/Bitrix:* mesmos da S05 (Bitrix ST01–09, Fast `silk-textile`, Gifts "Têxtil", Vision360 `ST`) · *Também chamada:* silk à base d'água, Sericryl, toque zero, corrosão, discharge, devorê

1. **O que é.** Tinta à base de água que penetra na fibra e fica macia ("toque zero"). Na corrosão, um ativador tira o corante do tecido e põe a cor nova no lugar, sem camada por cima.
2. **Onde a Promo faz.** Interna (Fast) — Bitrix ST01–09 [BX]; Fast `silk-textile` [FG]; tintas Gênesis base água, Corrosão, Corrosão jeans e Devorê no cadastro [V360]. Se a corrosão é de fato usada: NÃO VERIFICADO.
3. **Materiais.** Compatíveis: algodão e malha (½ malha), poliamida (linha Hidroplus) [V360]; corrosão só em algodão 100 % tingido com corante que descarrega [1]. Incompatíveis: corrosão em poliéster ou em algodão com corante que não descarrega — testar sempre [1]. Cor do produto muda o resultado: muito — em tecido escuro, base água comum some; a corrosão depende do corante de cada lote de tecido [1].
4. **Arte.** Vetor · 1 tela por cor · degradê por retícula · traço/texto mínimo: a medir no Fast · corrosão: imprimir do escuro para o claro, úmido-sobre-úmido, branco de corrosão por último [1].
5. **Equipamento e insumos.** Carrossel + estufa · Sericryl, Hidroplus, Sericryl Corrosão, Corrosão p/ jeans, Devorê (Gênesis) [V360] · ativador de corrosão [1] · emulsão resistente à água [1] · termômetro de sonda.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Malha — Sericryl Branco Super / demais cores | fios/cm | 54 / 77 | [V360] |
| Malha — Corrosão / Corrosão jeans / Devorê | fios/cm | 54 / 55 / 55 | [V360] |
| Malha — Hidroplus (poliamida) | fios/cm | 32 | [V360] |
| Demãos | nº | 2 | [V360] |
| Diluição — Branco Super | fração | 0,1 (lido como 10 %) | [V360] |
| Rodo (cadastro) | — | "90º redondo" | [V360] |
| Rendimento Sericryl Branco / cores / Corrosão | m²/kg | 8,5 / 10,7 / 9,5 | [V360] |
| Ativador de corrosão | % | 6 (descansar 10 min e remexer) | [1] |
| Vida da tinta ativada | h | 8 | [1] |
| Pigmento máx. na base de corrosão | % | 6 | [1] |
| Malha (corrosão, fabricante) | fios/cm | 34–90 (86–230 fios/pol) | [1] |
| Tensão | N/cm | 18–35 | [1] |
| Rodo (corrosão) | Shore A | 60-90-60, perfil vivo, 1 passada, ângulo "10–15" (como está no boletim) | [1] |
| Fora de contato | mm | 2 | [1] |
| Cura corrosão (na superfície da tinta) | °C × s | 165 × 90 | [1] |
| Cura base água (túnel) | °C × min | 160 × 3 (alternativa 140 × 5–6) | [2] |

7. **Preparo do produto.** Corrosão: imprimir uma peça-teste de cada lote de tecido antes [1]. Evitar flash entre cores na corrosão [1]. Base água: a água precisa sair toda antes — enquanto houver umidade, a estampa não passa de 100 °C e não cura [2].
8. **Testes de qualidade e defeitos.** Lavagem e fricção (ver S05) antes de liberar o lote [1][2]. Defeitos típicos: tinta secando e entupindo a tela (limpar a área da arte a cada parada) [1]; corrosão apagada (água evaporou rápido demais ou ativador vencido) [1]; cor que muda com o tempo (passou das 8 h ativada) [1]; supercura também piora a lavagem e pode rachar [2].
9. **Tempos e perda.** Setup, tempo por peça e perda: a medir no Fast.
10. **Segurança e ambiente.** Base água tem pouco COV, mas o ativador de corrosão é químico: luvas, máscara ao pesar o pó, exaustão na estufa; seguir a FISPQ do ativador. Água de lavagem de tela com tinta: não jogar no esgoto sem tratamento (descarte de emulsão e tinta a definir com o ambiental). Base Aquarius declarada sem PVC e sem ftalato [1].
11. **Alertas.** Ativar só a quantidade do turno [1]. Corrosão não funciona em todo tecido: nunca prometer cor exata sem teste no lote. Fazer cura de base água em prensa térmica ou flash dá resultado muito variável — só com teste de lavagem [2].
12. **Fontes.** [1] https://cdn.shopify.com/s/files/1/0135/5287/7625/files/Zodiac-AQUARIUS-Bright-Discharge-Range-PIB-V4.pdf — Avient Aquarius Bright Discharge ZF, boletim de produto · [2] https://cdn.shopify.com/s/files/1/0518/5013/files/2005_PERMASET_Heat_Curing_Tech_Data_May_2020_USA.pdf — Permaset, cura de tinta base água, 2020 · internas: [V360] `Cadastro - Tintas.xlsx.txt`; [BX]; [FG]

### S07 — Serigrafia têxtil de efeitos (alto relevo, puff, gel, cristal, glitter, metalizado, foil, cola de flocagem)
*Família:* Serigrafia têxtil · *Código no Gifts/Fast/Bitrix:* Gifts SERIGRAFIA "Têxtil Alto Relevo" · Vision360 `STA` · Bitrix ST01–09 · *Também chamada:* silk relevo, puff, high density (HD), gel, cristal, craquelê, foil têxtil, flocado

1. **O que é.** Serigrafia têxtil com tintas de efeito: relevo (camada grossa por tela grossa e filme espesso), puff (estufa no calor), gel/cristal (brilho transparente), glitter/metálico, e cola sobre a qual se prensa foil ou flocos.
2. **Onde a Promo faz.** Interna (Fast) — Bitrix ST01–09 [BX]; Gifts "Têxtil Alto Relevo" [GF]; tintas de efeito Gênesis no cadastro (Gel, Puff, Relevo Base, Cristal, Craquelê, Perolizado, Stone, Camurçado, p/ esfera de vidro, Cola p/ Flocagem, Termocolante p/ Flocagem) [V360]. Uso real de cada efeito: NÃO VERIFICADO.
3. **Materiais.** Compatíveis: algodão e misturas; poliamida em algumas tintas (Relevo Base, Craquelê) [V360]; foil em algodão e algumas misturas [3]. Incompatíveis: tecido fino que deforma com camada grossa; foil em peça que vai ser passada a ferro [5]. Cor do produto muda o resultado: sim — gel/cristal são transparentes e mostram a cor do tecido; foil serve em claro e escuro [3].
4. **Arte.** Vetor · relevo/puff pedem traço mais grosso (traço mínimo a medir no Fast) · sem degradê fino em relevo · foil: a arte é só a cola; cor = cor da folha de foil.
5. **Equipamento e insumos.** Carrossel + flash + estufa · prensa térmica para foil [3] · plastisol de efeito ou aditivo puff · filme capilar espesso para relevo [4] · folha de foil · flocos/tecido flocado.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Malha — Gel, Gel Fosca, Puff (cadastro) | fios/cm (≈ fios/pol) | 32 (≈81) | [V360] |
| Malha — Relevo Base, Relevo Plus, Craquelê | fios/cm | 44 | [V360] |
| Malha — Cristal / Perolizado / Camurçado | fios/cm | 55 | [V360] |
| Malha — Sericryl p/ esfera de vidro | fios/cm | 36 | [V360] |
| Malha — Cola p/ flocagem / Termocolante p/ flocagem | fios/cm | 44 / 32 | [V360] |
| Demãos / diluição (plastisol de efeito) | nº / fração | 2 / 0,05 | [V360] |
| Rendimento Gel / Puff / Relevo Base | m²/kg | 5,3 / 5,5 / 5,0 | [V360] |
| Aditivo puff no plastisol | % em peso | máx. 10–15 | [1] |
| Emulsão para tinta com aditivo | µm | 35–70 | [1] |
| Rodo (com aditivo puff) | Shore A | 60–70 | [1] |
| Relevo HD: malha / filme capilar / rodo / cura | fios/cm / µm / Shore A / °C × min | 24–43 / 200–400 / 70–80 / 163 × 1 | [4] |
| Gel transparente HD: malha / rodo | fios/pol / Shore A | 86–110 / 60, filme espesso | [6] |
| Cola de foil: malha | fios/cm | 34–43 (camiseta) · 30–34 (moletom) | [3] |
| Cola de foil: filme capilar / rodo | µm / Shore A | 50–80 / 60–75 | [3] |
| Cola de foil: cura direta | °C | 163 (filme inteiro) | [3] |
| Aplicação do foil (prensa) | °C × s | 149–163 × 10–15, pressão média; esfriar 20–30 s antes de puxar | [3] |
| Foil fosco texturizado (reprensar sem a folha) | s | 3–4 | [3] |
| Cura geral plastisol de efeito | °C | 160 (ver S05) | [2] |

7. **Preparo do produto.** Igual à S05. Relevo: flash entre camadas só até tirar a pegajosidade [2]. Foil: cola curada (ou seca ao toque se o fabricante pedir) antes de prensar; foil com o lado colorido para cima [3].
8. **Testes de qualidade e defeitos.** Lavagem e fricção como S05 (5 ciclos) [2]. Esticamento: relevo e foil esticam menos — testar no tecido real [2]. Defeitos típicos: puff que não cresce (estufa fria) ou que murcha (passou do ponto) — faixa exata a medir no Fast; relevo com borda torta (filme fino ou rodo mole demais) [4]; foil com falha (cola fria ou pressão baixa) ou rugas (esfregar logo após prensar) [3]; foil fosco por reprensar sem querer [3].
9. **Tempos e perda.** Setup, tempo por peça e perda: a medir no Fast. Relevo e foil têm etapas extras (várias camadas, prensa).
10. **Segurança e ambiente.** Igual à S05 (ftalatos, exaustão da estufa). Prensa térmica: luva e atenção à mão. Glitter/flocos: pó no ar — máscara e limpeza.
11. **Alertas.** Aditivo puff além do máximo derruba a cobertura e a durabilidade [1]. Não lavar a seco nem passar ferro em cima de foil e relevo [5]. O cadastro Gênesis tem coluna "RODO" com "Sim/Não" no plastisol — significado a confirmar com o Fast [V360].
12. **Fontes.** [1] https://cdn.shopify.com/s/files/1/0816/9869/files/220_Puff_Plastisol_Additive.pdf — International Coatings, aditivos (220 Puff) · [2] https://www.avient.com/sites/default/files/2020-09/wilflex-ink-curing-tips-2020.pdf — Wilflex "Ink Curing Tips", 2020 · [3] https://cdn.shopify.com/s/files/1/0513/2635/3588/files/3801_Foil_Adhesive_598a17d6-b1d2-46d3-8cd0-243456443a76.pdf — International Coatings 3801 Foil Adhesive, rev. 1700002 · [4] https://iccwebstorage.blob.core.windows.net/products/HD%20Dimensional%20Plastisol%20Inks%20Product%20Bulletin%20Rev.%202400001.pdf — International Coatings HD Dimensional (números lidos no resumo da busca; PDF bloqueado 403) · [5] https://cdn.shopify.com/s/files/1/0513/2635/3588/files/10150PFXFNS_Epic_Finesse.pdf — Wilflex Epic Finesse PIB · [6] https://cdn.shopify.com/s/files/1/0135/5287/7625/files/ES0138.pdf — NPT HD Clear (números lidos no resumo da busca; PDF não aberto) · internas: [V360] `Cadastro - Tintas.xlsx.txt`; [GF]; [BX]

### S08 — Serigrafia em papel e papelão
*Família:* Serigrafia · *Código no Gifts/Fast/Bitrix:* — (Gifts usa "Serigrafia plana" em caderno de papel/kraft) · *Também chamada:* silk em papel, silk em caderno, silk em sacola de papel, serigrafia gráfica

1. **O que é.** Serigrafia plana em papel, papel-cartão, kraft e papelão (capa de caderno, pasta, sacola, caixa). Tinta sintética a solvente ou acrílica base água; seca ao ar ou em túnel.
2. **Onde a Promo faz.** NÃO VERIFICADO — Gifts permite "Serigrafia plana" em caderno [MG]; tintas Sintética e Grafcryl (papel) no cadastro [V360]; produção real não comprovada.
3. **Materiais.** Compatíveis: papel, papel-cartão, papelão, kraft, madeira (linha LIG) [1]. Incompatíveis: capa com laminação/verniz sem teste de aderência; papel muito fino com tinta base água (ondula) — a medir no Fast. Cor do produto muda o resultado: sim — kraft e papel escuro absorvem e escurecem a cor; usar branco de base.
4. **Arte.** Vetor · 1 tela por cor · degradê por retícula · traço/texto mínimo: a medir no Fast · capa de caderno: respeitar a área útil longe da espiral e da dobra.
5. **Equipamento e insumos.** Mesa plana com vácuo (segura a folha) · Sintética Fosca/Brilhante (solvente) ou Grafcryl (base água) Gênesis [V360] · tela malha fina · gabarito de esquadro · varal ou túnel de secagem.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Malha — Sintética (solvente) | fios/cm | 120 | [V360] |
| Malha — Grafcryl (base água) | fios/cm | 90 | [V360] |
| Demãos — Sintética / Grafcryl | nº | 1 / 2 | [V360] |
| Diluição — Sintética | fração | 0,1 (lido como 10 %) | [V360] |
| Rodo (cadastro) — Sintética / Grafcryl | — | "90º canto vivo ou reto" / "90º redondo" | [V360] |
| Rendimento — Sintética / Grafcryl | m²/kg | 64,0–65,5 / 14,2 | [V360] |
| Malha de referência (fabricante, brilho) | fios/cm-µm | 120-34 | [1] |
| Secagem ao ar 20 °C (sobreimprimir) | min | 15–20 | [1] |
| Secagem túnel 50 °C (empilhar) | s | 30–40 (pode baixar a 40 °C para deformar menos) | [1] |
| Perda de velocidade de secagem ao sobreimprimir | % | ≈20 | [1] |
| Filtrar tinta diluída | µm | 25 | [1] |

7. **Preparo do produto.** Papel sem pó e plano; climatizado (papel úmido empena) — a medir no Fast. Testar aderência em capa laminada/envernizada antes do lote. Caderno montado: calço por dentro da capa para apoio plano.
8. **Testes de qualidade e defeitos.** Fita (arrancamento) na capa após secar; fricção a seco (para mais resistência, verniz por cima) [1]. Defeitos típicos: blocagem (folhas grudando por secagem curta) [1]; papel ondulado (base água/calor); registro torto (folha mexendo sem vácuo); falha em kraft (absorção).
9. **Tempos e perda.** Setup, tempo por peça e perda: a medir no Fast.
10. **Segurança e ambiente.** Sintética = solvente (COV): exaustão, FISPQ, luvas [1]. Papel + solvente + túnel: risco de incêndio — sem chama perto. Aparas com tinta: resíduo de classe a definir com o ambiental.
11. **Alertas.** Em caderno a regra interna também aceita Hot stamping, UV digital e Laser CO₂ [MG] — serigrafia compensa em volume e cor Pantone chapada. Não usar plastificante (WM 1) sem necessidade: atrasa a secagem [1].
12. **Fontes.** [1] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Marabu_Gloss_LIG_Tech_Data_Sheet.pdf — Marabu Libra Gloss LIG (papel, cartão, PVC), v7, 20/06/2017 · internas: [V360] `Cadastro - Tintas.xlsx.txt`; [MG] `02-MODELOS-DE-GRAVACAO.md`

### S09 — Serigrafia em silicone
*Família:* Serigrafia · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* silk em silicone, serigrafia em pulseira de silicone, silicone ink, "Serigrafia em Silicone" na gravadora

1. **O que é.** Serigrafia (ou tampografia) com tinta de silicone catalisada sobre peça de borracha de silicone (pulseira, garrafa dobrável, touca, capa). Tinta comum não adere: só tinta de silicone cura junto e acompanha a flexão.
2. **Onde a Promo faz.** Externa — gravadora com "Serigrafia em Silicone" [GR]; para garrafa de silicone a regra interna diz "tinta especial (a confirmar)" ou Laser CO₂ [MG].
3. **Materiais.** Compatíveis: borracha de silicone e substratos revestidos de silicone (pulseira, touca, tubo) [1]. Incompatíveis: qualquer tinta que não seja de silicone; contato com estanho, enxofre, aminas e PVC/plastisol, que inibem a cura [2]. Cor do produto muda o resultado: sim — silicone colorido pede branco de base; pigmento escuro do silicone pode atrapalhar a cura (testar) [2].
4. **Arte.** Vetor · poucas cores · traço/texto mínimo: a medir no Fast · peça curva ou pequena (pulseira) costuma ir para tampografia (T02).
5. **Equipamento e insumos.** Mesa plana ou berço · tinta de silicone + catalisador + solvente próprio [1] · tela/clichê exclusivos (sem resíduo de plastisol) [2] · estufa.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Catalisador (tinta p/ peça de silicone) | % do peso da tinta | 10 | [1] |
| Solvente | % | 0–10 | [1] |
| Pot life (tinta p/ peça de silicone) | h | 12–24 | [1] |
| Cura em estufa | °C × min | depende do silicone da peça; referência 121 × 6–10 (trecho da ficha via busca) | [1] |
| Catalisador (tinta de silicone têxtil, referência de família) | % | 3–5 | [2] |
| Malha (tinta de silicone têxtil) | fios/pol | 86–230 | [2] |
| Rodo (tinta de silicone têxtil) | Shore A | 70 ou 60/90/60 | [2] |
| Cura mínima no filme (tinta de silicone têxtil) | °C | 132, ≈1 min na estufa | [2] |
| Uso da tinta catalisada | h | até 72 (não deixar catalisada na tela) | [2] |

7. **Preparo do produto.** Limpar a peça (desmoldante e oleosidade derrubam aderência) — produto de limpeza e eventual primer: seguir a ficha da tinta escolhida; a medir no Fast. Tela, rodo e palete sem nenhum resíduo de plastisol/PVC [2].
8. **Testes de qualidade e defeitos.** Esticar e dobrar a peça várias vezes (sem rachar nem soltar); fricção com álcool; fita. Critérios: a medir no Fast. Defeitos típicos: tinta que não cura e fica pegajosa (contaminação por estanho, enxofre, amina ou PVC) [2]; descola ao esticar (catalisador errado ou peça suja).
9. **Tempos e perda.** a medir no Fast (hoje externo).
10. **Segurança e ambiente.** Solventes da tinta são perigosos: ler a FISPQ antes do uso [1]; exaustão e luvas. Sobra catalisada = resíduo.
11. **Alertas.** Separar ferramentas: uma gota de plastisol na tela ou no palete pode impedir a cura do silicone [2]. A tinta de referência [2] é para tecido; para peça de borracha usar tinta feita para substrato de silicone [1]. Laser CO₂ é a alternativa já prevista para garrafa de silicone [MG].
12. **Fontes.** [1] https://www.bostonindustrialsolutions.com/wp-content/uploads/2018/08/Natron-SE%E2%84%A2-Silicone-Inks-Technical-Data-Sheet-TDS.pdf — Boston Industrial Natron SE, tinta para borracha de silicone, rev. A, 16/08/2018 · [2] https://www.avient.com/sites/default/files/2020-12/zodiac-libra-ink-silicone-printing-guide.pdf — Avient Zodiac Libra, guia de tinta de silicone · internas: [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/`; [MG] `02-MODELOS-DE-GRAVACAO.md`

## 4. Tampografia

### T01 — Tampografia (tinteiro fechado, 1 a 6 cores)
*Família:* Tampografia · *Código no Gifts/Fast/Bitrix:* Bitrix TP01–04 (SPA 1308) · Fast `tampo` (semente TAMP-01/02) · Gifts TAMPOGRAFIA (até 4–6 cores) · Vision360 `TP` · SPOT/Stricker `TAMPO` · *Também chamada:* tampo, pad printing, tampoprint

1. **O que é.** A arte é gravada em baixo relevo num clichê; a tinta enche o baixo relevo, um tampão de silicone pega a tinta e "carimba" na peça. Imprime em área pequena, plana ou levemente curva (caneta, chaveiro, tampa).
2. **Onde a Promo faz.** Interna (Fast) + externa — Bitrix TP01–04 [BX]; Fast `tampo` [FG]; vaga "operador de tampografia" para "máquinas de tampografia manuais" [VG]; tempo padrão no Vision360 [V360]; gravadoras com Tampografia [GR].
3. **Materiais.** Compatíveis: PS, ABS/SAN, PC, PMMA, PVC rígido, madeira, papel (1 componente) [1]; com catalisador: superfícies envernizadas, alumínio anodizado fino, POM, poliamida [1]; PE/PP só tratados (42–48 mN/m) [2]; vidro, cerâmica, metal e cromado com tinta epóxi 2 componentes [3]. Regra interna: plástico e caneta de metal aceitam tampografia (caneta: 5 × 0,7 cm) [MG]. Incompatíveis: PP/PE sem tratamento; silicone (tinta própria, ver S09). Cor do produto muda o resultado: sim — a camada é fina; em peça escura precisa de branco opaco antes (2 passadas) [1].
4. **Arte.** Vetor · até 4–6 cores [GF], 1 clichê por cor · degradê só com clichê reticulado (mais fundo) [4] · traço/texto mínimo: a medir no Fast · cor Pantone Solid Coated [TG]; tinta de tampografia tem granulometria < 4 µm e camada mais fina que a serigrafia [TG].
5. **Equipamento e insumos.** Tampográfica manual ou automática com tinteiro fechado (copo com anel raspador) ou tinteiro aberto [1] · clichê de aço fino, aço espesso (10 mm), fotopolímero ou cerâmico [1] · tampão de silicone (formato e dureza conforme a peça) [4] · tinta mono ou bicomponente + diluente (+ catalisador) [1][2] · berço/gabarito para a peça.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Profundidade do clichê (tinteiro fechado, tinta Marabu) | µm | 18–21 | [1][3] |
| Profundidade do clichê (traço aberto / reticulado, referência geral) | µm | 25–28 / 30–32 | [4] |
| Profundidade p/ pó metálico (clichê reticulado) | µm | ≥ 25–30 | [1][2] |
| Dureza do tampão | Shore | 15–70 (maioria 40–55) | [4] |
| Variação de dureza que já aparece na impressão | Shore | 4 | [4] |
| Catalisador (tinta plástico, H 1/H 2) | partes | 10 tinta : 1 catalisador (10 %) | [1][2] |
| Catalisador (tinta vidro/metal, MGLH) | % | 5 | [3] |
| Catalisador (guia interno, faixa geral) | % | 10–30 | [TG] |
| Pré-reação | min | 15 | [1][2][3] |
| Pot life a 20 °C | h | 12–14 (H 1) · 8–10 (H 2) · 6–7 (vidro) | [1][2][3] |
| Catalisador térmico HT 1 | °C × min | 150 × 30 (sem pot life) | [1][2] |
| Diluente | % | 10–20 (TPR) · 15–25 (TPY e vidro) | [1][2][3] |
| Diluente (guia interno) | % | 10–20 | [TG] |
| Seco ao toque, tinta p/ plástico rígido (TPR) | s | 60 a 20 °C · 15 a 30 °C | [1] |
| Seco ao toque, tinta p/ PP/PE (TPY) | s | ≈120 a 20 °C · 30–40 a 30 °C | [2] |
| Sobreimprimir, tinta vidro (TPGL) | s | 1–2 a 20 °C | [3] |
| Cura completa ao ar (mono × bi, guia interno) | h | 48 × 72 | [TG] |
| Estufa p/ lava-louças (vidro/metal) | °C × min | 140 × 30 | [3] |
| Tensão superficial mínima | mN/m | 42–48 (PP/PE) · ≥ 38 (vidro/metal) | [2][3] |
| Temperatura mínima com catalisador | °C | ≥ 15 | [1][2][3] |
| Camada de tinta (vidro) | µm | 4–12 | [3] |

7. **Preparo do produto.** Limpar gordura e dedo. PP/PE: flambar ou corona antes (ou primer P 2 no PP); não flambar entre cores [2]. Vidro/metal: flambar logo antes; ar quente ≈200 °C por 2–3 s entre cores se a sequência for rápida [3]. Catalisador: pesar, mexer, esperar 15 min [1].
8. **Testes de qualidade e defeitos.** Quadriculado ISO 2409 (1 mm em plástico/metal até 60 µm) [5]; fita e fricção com álcool (a tinta TPY resiste a álcool, óleo, graxa, ácidos e álcalis diluídos depois de seca) [2]. Vidro com estufa: ≥ 500 ciclos de lava-louças doméstico (65 °C) e 50 vaivéns com acetona/MEK [3]. Defeitos típicos: falha/imagem fraca (clichê raso ou gasto, tinta seca no tampão) [4]; borrão/"halo" (tinta mole demais, tampão muito mole); bolha de ar no tampão (formato errado para a peça); cor de cima não adere (catalisador vencido, peça flambada entre cores) [1][2]; profundidade irregular dentro do mesmo clichê (medido de 16 a 30 µm num só) [4].
9. **Tempos e perda.** Referência interna: caneta plástica, 1 cor, 0,7 × 3,5 cm no corpo — 500 un = 40 min e 1.000 un = 70 min [V360]; pela diferença, ≈3,6 s por peça e ≈10 min de setup (cálculo sobre [V360], a confirmar no Fast). Perda: a medir no Fast.
10. **Segurança e ambiente.** Tinta e diluente a solvente (COV): exaustão no posto, luvas nitrílicas, óculos; FISPQ conforme Reg. CE 1907/2006 [1]. Limpadores com ponto de fulgor 42/52/72 °C (UR 3/4/5) [1]. Catalisador sensível à umidade: lata fechada [1]. Tinteiro fechado reduz a evaporação de solvente em relação ao aberto. Sobra catalisada e estopa = resíduo perigoso. Clichê de fotopolímero e químicos de gravação: descarte conforme a ficha do fabricante.
11. **Alertas.** A profundidade do clichê depende da tinta: 18–21 µm é o que a Marabu pede para suas tintas; tabela geral fala em 25–28 µm — gravar clichê com a profundidade da ficha da tinta usada [1][4]. Tampão envelhece e muda de dureza: guardar a 18–24 °C [4]. Ouro e cobre metálicos não aceitam catalisador (pot life ≈30 min) [2]. Não misturar tintas de linhas diferentes [1].
12. **Fontes.** [1] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/TPR_Tampastar_Technical_Data_Sheet.pdf — Marabu Tampa Star TPR, v12, 13/04/2015 · [2] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Tampa_Pol_TPY_Ink_Technical_Data_Sheet.pdf — Marabu Tampa Pol TPY (PP/PE), v10, 24/04/2015 · [3] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Marabu_Tampa_Glass_TPGL_Pad_Printing_Ink_Technical_Data_Sheet.pdf — Marabu Tampa Glass TPGL, v10, 16/02/2021 · [4] https://screenprintingmag.com/?p=222 — Screen Printing, "Etch-Depth Consistency on Pad-Printing Plates", 2002 · [5] https://cdn.standards.iteh.ai/samples/76041/7576c7ae546c437dafe5ede5f518aa7c/ISO-2409-2020.pdf — ISO 2409:2020 (amostra) · internas: [BX]; [FG]; [VG] `~/Acervo-IA/conversas/claude/Adm01/2026-06/2026-06-17_melhorar-descricao-de-vaga-para-auxiliar-de-manuseio_e814cf89.md`; [V360] `Cadastro - Tempo - Personalização.xlsx.txt`; [TG] `GUIA_COMPLETO_TINTAS_PANTONE.md.txt`; [GF]; [MG]; [GR]; [FN] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/D_fornecedores.md`

### T02 — Tampografia em superfícies curvas e rotativa
*Família:* Tampografia · *Código no Gifts/Fast/Bitrix:* mesmos da T01 (Bitrix TP01–04, Fast `tampo`, Gifts TAMPOGRAFIA) — não há código separado para curva/rotativa · *Também chamada:* tampo em curva, tampo rotativo, tampografia 360°, rotary pad printing

1. **O que é.** Tampografia em peça curva, côncava ou com relevo, onde o tampão de silicone se deforma e "abraça" a superfície. Na rotativa, um dispositivo gira a peça entre batidas para imprimir em volta (várias imagens ou volta completa por partes).
2. **Onde a Promo faz.** Interna (Fast) + externa — mesma evidência da T01 [BX][FG][VG][GR]; não existe funil ou código separado para curva/rotativa, então a capacidade de girar a peça é NÃO VERIFICADO.
3. **Materiais.** Compatíveis: os mesmos da T01 (tinta conforme o material) [1]. Incompatíveis: curva muito fechada ou área maior que o tampão consegue cobrir sem distorcer (limites a medir no Fast). Cor do produto muda o resultado: sim — como na T01.
4. **Arte.** Vetor · pré-distorcer a arte quando a curva estica a imagem (a medir no Fast com peça real) · em volta completa, dividir em batidas com emenda planejada · traço/texto mínimo: a medir no Fast.
5. **Equipamento e insumos.** Tampográfica da T01 · tampão de formato adequado à curva (redondo, alongado, "pão") e dureza escolhida pela forma [2] · berço/dispositivo que gire e trave a peça (rotativo) · clichê e tinta da T01.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Dureza do tampão — envolver curva grande | Shore | lado macio da faixa 15–70 | [2] |
| Dureza do tampão — área funda/côncava com detalhe | Shore | lado duro da faixa 15–70 | [2] |
| Profundidade do clichê | µm | igual à T01 (18–21 tinta Marabu em tinteiro fechado) | [1] |
| Ângulo/graus de giro por batida | graus | a medir no Fast | — |
| Nº de batidas para volta completa | nº | a medir no Fast | — |
| Seco ao toque entre batidas (tinta TPR) | s | 60 a 20 °C · 15 a 30 °C | [1] |
| Pot life, catalisador, diluente, cura | — | iguais à T01 | [1] |

7. **Preparo do produto.** Igual à T01. Peça cilíndrica precisa de apoio que não deixe girar sozinha na batida; em rotativo, marca de registro na peça.
8. **Testes de qualidade e defeitos.** Mesmos da T01 (quadriculado, fita, álcool). Defeitos típicos: imagem esticada nas bordas da curva; bolha de ar (tampão com formato errado ou ponta achatada); emenda sobreposta ou com vão no 360°; borrão por tinta ainda úmida quando o tampão volta na área vizinha [1].
9. **Tempos e perda.** Setup, tempo por peça e perda: a medir no Fast (cada batida extra soma tempo de ciclo).
10. **Segurança e ambiente.** Igual à T01. Dispositivo rotativo: proteção de mão na área de batida.
11. **Alertas.** Tampão macio cobre mais curva mas perde definição; tampão duro dá detalhe mas não alcança a curva — escolher pela forma da peça [2]. Para volta inteira em cilindro liso, comparar com serigrafia cilíndrica (S02) ou UV digital 360° (D02) antes de vender tampografia rotativa.
12. **Fontes.** [1] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/TPR_Tampastar_Technical_Data_Sheet.pdf — Marabu Tampa Star TPR, v12, 2015 · [2] https://screenprintingmag.com/?p=222 — Screen Printing, "Etch-Depth Consistency on Pad-Printing Plates", 2002 (dureza e uso do tampão) · internas: [BX]; [FG]; [VG]; [GR] (caminhos na T01)

## 5. Calor e pressão

### C01 — Hot stamping com fita
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* Gifts HOT_STAMPING (variante "com fita"); Fast `hot-stamp`/`hotstamp`; Bitrix Hot Stamping HS01 (SPA 1312); Vision360 HS; SPOT/Stricker HTS · *Também chamada:* hot stamping, hot foil, estampagem a quente, "dourado/prateado a quente", foil stamping, blocking (inglês)

1. **O que é.** Um clichê aquecido prensa uma fita (filme de PET com camada metalizada ou pigmentada) contra a peça. Calor e pressão soltam a camada do filme e colam na peça só onde o clichê encosta [4][6].
2. **Onde a Promo faz.** Interna (Fast) + externa — Bitrix HS01 [BX]; Fast `hot-stamp`/`hotstamp` [FG]; Gifts HOT_STAMPING com fita, usado em 18 modelos de categoria [GF]; gravadora externa cobra clichê de R$ 187,50 a R$ 895 [GR]. Regra do dono: caderno papel/kraft e couro sintético recebem hot stamping [MG]. Cores de fita citadas no cadastro: marrom, preta, café, prata, verde, dourado [V360].
3. **Materiais.** Compatíveis: plástico rígido (ABS, PS, acrílico), papel e cartão lisos, couro sintético, couro legítimo, madeira — cada um com fita própria [3][1] · Incompatíveis: superfície oleosa, cerosa ou com verniz escorregadio (a fita não pega) [7]; PP/PE sem fita específica e sem pré-tratamento (NÃO VERIFICADO na fonte lida) · Cor do produto muda o resultado: pouco com fita metalizada (cobre tudo); fita pigmentada clara em peça escura pode ficar transparente — testar.
4. **Arte.** Vetor · 1 cor por batida (uma fita por vez) · degradê: não · traço mínimo e texto mínimo: a medir no Fast (dependem do material e do clichê) · cor de base: não se aplica. Área sólida grande prende ar e falha — preferir contorno ou dividir a área [3].
5. **Equipamento e insumos.** Máquina sobe-desce (pneumática) com mesa e gabarito; clichê de metal (magnésio, cobre, latão) para superfície plana e clichê de silicone sobre base de alumínio para plástico e superfície irregular [3][1]; fita no rolo para o substrato certo; gabarito que não deixe a peça mexer [3].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Temperatura do clichê — ABS, clichê de silicone | °C | 170–210 (130 fraco; 250 espalha na maioria das fitas) | [1] |
| Tempo de contato (dwell) — ABS | s | 0,3–2,3 testado; subir a temperatura pede tempo menor | [1] |
| Pressão do cilindro pneumático (máquina sobe-desce) | bar | 2,75 (≈ 2,8 kgf/cm²) no estudo de ABS | [1] |
| Pressão na área do clichê — silicone + fita | psi (kgf/cm²) | ≈ 350 (≈ 24,6) por cm² de área do clichê | [2] |
| Pressão na área do clichê — metal + fita | psi (kgf/cm²) | ≈ 1.000 (≈ 70) por cm² de área do clichê | [2] |
| Dureza do silicone do clichê | Shore A | 40–95 | [3] |
| Altura do relevo do clichê de silicone | mm | 1,0–2,5 (0,040–0,100 pol.) | [3] |
| Temperatura — papel e cartão | °C | 115–150 em prensa de platina; 135–170 em cilindro; 170–220 em rotativa | [4] |
| Temperatura — prensa vertical pequena, clichê de metal | °C | 93–135 (200–275 °F) | [5] |
| Temperatura — faixa geral em artes gráficas | °C | 80–220 (depende da fita, da impressão e da máquina) | [6] |
| Temperatura / tempo — couro (ponto de partida) | °C / s | 100–120 / 2–3 (fonte fraca, blog de fornecedor) | [7] |
| Temperatura — couro sintético PU | °C | a medir no Fast (PU amolece com calor) | — |
| Espessura do filme carreador (PET) da fita | µm | 12 comum; 16 para peça com raio; 25 para rolo (roll-on) | [1] |
| Vida do clichê | impressões | magnésio 1.000–5.000; cobre 50.000–100.000; latão > 1.000.000 | [8] |
| Armazenagem da fita | °C / validade | até 35 °C, longe de umidade e sol; usar em até 1 ano | [4] |
| Cor/tipo da fita | lista | metalizada, pigmentada, holográfica — código do fabricante na ficha | [9] |
| Força total da máquina | kgf | pressão da linha acima × área do clichê (cm²) — conferir se a máquina tem força | [2] |

7. **Preparo do produto.** Peça limpa, seca e sem pó ou desmoldante; papel liso e sem pó antidecalque [9]. Couro: tirar óleo/cera da superfície e testar numa sobra do mesmo lote [7]. Aquecer a máquina até estabilizar antes da 1ª peça.
8. **Testes de qualidade e defeitos.** Teste de fita adesiva e de risco na peça aprovada [1] → nada sai. Papel/cartão: fricção Sutherland (ASTM D5264) [10] → carga e ciclos a combinar com o cliente. Escala prática do estudo [1]: 1 não marcou · 2 fraco · 3 bom · 4 muito bom · 5 passou do ponto (letra espalha) · 6 espalhou muito. Defeitos: espalha/borra a letra (temperatura ou tempo alto) [1][7]; falha/não pega (temperatura ou tempo baixo, fita errada, superfície oleosa) [1][7]; miolo vazio em área cheia (ar preso, pressão desigual) [3][7]; peça desalinhada (gabarito folgado) [3].
9. **Tempos e perda.** Setup e tempo por peça: a medir no Fast. Perda típica: a medir no Fast.
10. **Segurança e ambiente.** Clichê e mesa quentes: luva térmica para trocar clichê. Prensa: proteções e dispositivos de parada conforme NR-12 [11] — mão nunca debaixo do clichê. Fita usada (filme PET com sobra de metal/pigmento) vai para descarte de resíduo; não queimar. Silicone superaquecido resseca e solta da base [3].
11. **Alertas.** Temperatura e tempo andam juntos: se espalha, baixe os dois; se falha, suba os dois [1]. Cada substrato tem a sua fita — fita de papel não serve em plástico [3]. Couro envernizado/"patente" é imprevisível [7]. Clichê de magnésio quebra com 1 batida errada; tiragem longa pede cobre ou latão [8].
12. **Fontes.** [1] https://openaccess.marmara.edu.tr/bitstreams/b75d447d-8e61-4dfe-a6f1-ef763f8ff6db/download — Agca & Taşdemir, ICAMS 2016, parâmetros de hot stamping em ABS (Crown Roll Leaf e Katani) · [2] https://plasticsdecorating.com/?p=591 — B. Denny (United Silicone), pressão por área de clichê de silicone e metal · [3] https://plasticsdecorating.com/articles/2004/hot-stamping-basics/ — Hot stamping basics (dureza do silicone, tipos de clichê, ar preso) · [4] https://www.ballanddoggett.com.au/content/uploads/2018/06/technical_specs_df_metallic_hot_foil.pdf — ficha técnica fita metalizada DF · [5] https://crownrollleaf.com/wp-content/uploads/2026/03/Prod_Rec_Chart_2.pdf — Crown Roll Leaf, tabela de recomendação (trecho lido pela busca; o PDF bloqueou acesso direto) · [6] https://veredelungslexikon.htwk-leipzig.de/micrositeen/mainnavigation/finishing-by-joining/film-transfer/hot-foil-stamping — HTWK Leipzig, léxico de acabamento · [7] https://ciofficial.com/blogs/studio-notes-1/hot-foil-stamping-on-leather-temperature-pressure-foil-and-the-problems-no-one-warns-you-about — hot foil em couro (blog de fornecedor; fonte fraca) · [8] https://www.kluge.biz/tips/press-tip-ordering-dies/ — Kluge, escolha de clichê · [9] https://www.iggesund.com/globalassets/iggesund/services/knowledge/iam/graphics-handbook/gh-pdf----en/hot_foil_stamping_in_practice.pdf — Iggesund, hot foil na prática · [10] https://www.astm.org/d5264-98r19.html — ASTM D5264 (Sutherland rub) · [11] https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/norma-regulamentadora-no-12-nr-12 — NR-12 · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql` e `20261124111000_add_techniques_personalizacao.sql`; [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`; [V360] `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Cadastro de Personalização - Vision360/Cadastro - Técnicas - Tipos - Personalização.xlsx.txt`; [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/`

### C02 — Baixo relevo a quente sem fita
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* Gifts HOT_STAMPING (variante "sem fita (baixo relevo)"); O.S. Design "Hot Stamping (Baixo Relevo)"; Bitrix HS01 (mesma máquina do C01) · *Também chamada:* hot stamping sem fita, baixo relevo a quente, gravação cega a quente, blind stamp, debossing a quente

1. **O que é.** O mesmo clichê aquecido do hot stamping prensa a peça sem fita. O desenho afunda no material e muda de tom ou de brilho pelo calor e pela compressão; não entra cor nenhuma.
2. **Onde a Promo faz.** Interna (Fast) — mesma evidência do C01: Gifts "Sem fita (baixo relevo)" [GF]; O.S. "Hot Stamping (Baixo Relevo)" [DS]; Bitrix HS01 [BX]. Regra do dono: caderno papel/kraft e couro sintético aceitam hot stamping com e sem fita [MG].
3. **Materiais.** Compatíveis: couro sintético PU/PVC, couro legítimo, papelão/kraft, capa de caderno revestida [MG] · Incompatíveis: plástico rígido fino (deforma o verso — NÃO VERIFICADO), metal, vidro · Cor do produto muda o resultado: sim — o contraste vem só do material; peça escura dá baixo relevo pouco visível. Validar o contraste na amostra de cada cor.
4. **Arte.** Vetor · sem cor · degradê: não · traço e texto mínimos: a medir no Fast (o material precisa "segurar" o fundo da letra) · cor de base: não se aplica. Letra muito fina some em material com textura (granulado, saffiano) [1].
5. **Equipamento e insumos.** Máquina de hot stamping (HS01) sem o rolo de fita; clichê de metal (magnésio para tiragem curta, cobre ou latão para longa [2]); base firme e gabarito.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Temperatura do clichê — couro (ponto de partida) | °C | 100–120 (fonte fraca; mesmo ponto de partida do hot foil em couro) | [1] |
| Tempo de contato — couro | s | 2–3 | [1] |
| Temperatura e tempo — couro sintético PU/PVC | °C / s | a medir no Fast | — |
| Temperatura e tempo — papel/kraft | °C / s | a medir no Fast | — |
| Pressão | kgf/cm² na área do clichê | a medir no Fast (metal: ver C01, ≈ 70 kgf/cm² com fita) | [3] |
| Profundidade de relevo em cartão (relevo seco, referência) | mm | 0,15–2,5 | [4] |
| Material do clichê | lista | magnésio · cobre · latão | [2] |
| Vida do clichê | impressões | magnésio 1.000–5.000; cobre 50.000–100.000; latão > 1.000.000 | [2] |

7. **Preparo do produto.** Peça limpa e plana sobre base rígida. Fazer prova numa sobra do mesmo lote e da mesma cor [1].
8. **Testes de qualidade e defeitos.** Inspeção visual sob luz rasante → contorno nítido e profundidade igual em toda a letra. Teste de dobra na capa (abrir e fechar 10×, a medir no Fast) → relevo não racha. Defeitos: brilho/queima em volta da letra (calor alto); relevo raso de um lado (clichê fora de nível ou pressão desigual) [1]; PU derretido ou "colado" no clichê (calor alto); relevo some depois de dias (pressão/tempo baixos).
9. **Tempos e perda.** Setup e tempo por peça: a medir no Fast. Perda: a medir no Fast.
10. **Segurança e ambiente.** Igual ao C01: clichê quente (luva térmica), prensa conforme NR-12 [5]. PU e PVC aquecidos soltam fumaça se passar do ponto — exaustão no posto e não insistir com temperatura alta.
11. **Alertas.** É a opção mais barata (sem fita), mas o contraste é baixo: mostrar foto da amostra ao cliente antes. Em material texturizado, fazer o baixo relevo antes do foil quando combinar os dois [1]. Não usar como "plano B" de cor: se o cliente quer cor, é C01.
12. **Fontes.** [1] https://ciofficial.com/blogs/studio-notes-1/hot-foil-stamping-on-leather-temperature-pressure-foil-and-the-problems-no-one-warns-you-about — gravação cega e foil em couro (blog de fornecedor; fonte fraca) · [2] https://www.kluge.biz/tips/press-tip-ordering-dies/ — Kluge, escolha de clichê · [3] https://plasticsdecorating.com/?p=591 — pressão por área de clichê · [4] https://www.iggesund.com/globalassets/iggesund/services/knowledge/iam/graphics-handbook/gh-pdf----en/embossing_and_debossing_in_practice.pdf — Iggesund, relevo na prática · [5] NR-12 (URL no C01 [11]) · internas: [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [DS] `~/projetos/Promo_Design_V2/src/features/service-orders/types.ts:76-94`; [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`

### C03 — Relevo seco a frio (embossing/debossing)
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* Fast "embossing" (`20261124111000_add_techniques_personalizacao.sql`) · *Também chamada:* relevo seco, alto relevo (emboss), baixo relevo (deboss), gofragem, relevo americano, blind embossing; com fita junto: foil embossing / relevo com hot stamping

1. **O que é.** Um par de matrizes — macho e fêmea (contramolde) — prensa o papel ou o couro e deixa o desenho alto (emboss) ou fundo (deboss) de forma permanente, sem tinta [1]. Pode ser sem calor ou com clichê morno; junto com fita vira "foil embossing" [1].
2. **Onde a Promo faz.** NÃO VERIFICADO — Fast e Design recebem "Embossing" como técnica na O.S. [FG]; onde é feito não aparece nas evidências.
3. **Materiais.** Compatíveis: cartão e papel de fibra longa, com revestimento elástico; couro de curtimento vegetal (relevo a frio com couro umedecido) [1][2] · Incompatíveis: papel quebradiço ou de fibra curta (racha), plástico rígido · Cor do produto muda o resultado: sim — o relevo aparece por luz e sombra; papel escuro ou muito texturizado esconde o efeito.
4. **Arte.** Vetor · sem cor · degradê: só com clichê esculpido em vários níveis (latão gravado) [1] · traço e texto mínimos: a medir com o fornecedor do clichê · cor de base: não se aplica. Arte em camadas (um nível por camada) quando houver vários níveis.
5. **Equipamento e insumos.** Prensa de platina (ou máquina de hot stamping sem fita) com força alta; matriz macho + contramolde fêmea feitos pelo fornecedor para o papel e a gramatura exatos [1]; gabarito de registro quando o relevo casa com impressão.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Altura/profundidade do relevo | mm | 0,15–2,5 | [1] |
| Profundidade com fita junto (foil embossing) | mm | 0,25–0,60 | [1] |
| Material da matriz × uso | lista | latão gravado: multi-nível, maior durabilidade · cobre gravado quimicamente: quase só 1 nível · magnésio: 1 nível ou multi-nível limitado | [1] |
| Vida da matriz | impressões | magnésio 1.000–5.000; cobre 50.000–100.000; latão > 1.000.000 | [3] |
| Forma do relevo | lista | 1 nível, 2 níveis, vários níveis, arredondado, esculpido | [1] |
| Contramolde | tipo | comprar do fornecedor da matriz (contramolde caseiro só aguenta tiragem curta e perde precisão) | [1] |
| Gramatura mínima do papel | g/m² | a medir no Fast / com o fornecedor | — |
| Pressão e temperatura | kgf, °C | a medir no Fast | — |

7. **Preparo do produto.** Relevo é a última etapa: depois da impressão, do verniz e da laminação [1]. Mandar ao fornecedor da matriz uma amostra do papel real [1]. Couro vegetal: umedecer com esponja e esperar penetrar antes de prensar [2].
8. **Testes de qualidade e defeitos.** Visual sob luz rasante → contorno limpo, sem rachar o revestimento. Registro com a impressão: tolerância a medir no Fast. Defeitos: rachadura no topo do relevo (papel pouco elástico ou relevo fundo demais) [1]; relevo "lavado" (contramolde mal ajustado, papel muito compressível) [1]; marca do contramolde no verso; relevo arredondado demais com magnésio [3].
9. **Tempos e perda.** A matriz é feita sob medida (prazo do fornecedor). Setup e tempo por peça: a medir no Fast. Perda: a medir no Fast.
10. **Segurança e ambiente.** Prensa de força alta: proteções e dispositivos de parada conforme NR-12 [4]; nunca ajustar matriz com a máquina ligada. Sem tinta e sem solvente.
11. **Alertas.** Matriz é feita para um papel e uma gramatura — trocar o papel pede outra matriz ou novo acerto [1]. Relevo raso roda mais rápido e empilha melhor [1]. Cartão tipo FBB é mais compressível que SBB e pede contramolde ajustado [1]. Couro de cromo não aceita relevo a frio como o vegetal; no cromo se usa relevo a quente (ver P02) [2].
12. **Fontes.** [1] https://www.iggesund.com/globalassets/iggesund/services/knowledge/iam/graphics-handbook/gh-pdf----en/embossing_and_debossing_in_practice.pdf — Iggesund, relevo e baixo relevo na prática (inclui foil embossing) · [2] https://cdn.shopify.com/s/files/1/0577/8253/4343/files/Identity_Guides_Stamping_Embossing_Leather.pdf — guia de estampagem/relevo em couro vegetal × cromo · [3] https://www.kluge.biz/tips/press-tip-ordering-dies/ — Kluge, escolha de clichê · [4] NR-12 (URL no C01 [11]) · internas: [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20261124111000_add_techniques_personalizacao.sql`

### C04 — Foil digital e foil a frio
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* foil digital, toner foil, foil por laminadora (sleeking), foil sobre verniz UV digital (MGI iFoil, Scodix Foil), cold foil, foil a frio, hot foil digital

1. **O que é.** Foil sem clichê. Três caminhos: (a) a fita cola no toner de uma impressão a laser ao passar numa laminadora quente [1]; (b) uma máquina digital aplica um polímero/verniz UV só no desenho e a fita cola nele [2][3][4]; (c) foil a frio: um adesivo UV é impresso (flexo/offset) e a fita cola nele antes da cura [5][6].
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna).
3. **Materiais.** Compatíveis: (a) papel liso sem revestimento com impressão de toner seco [1]; (b) papel e cartão impressos (offset, toner, HP Indigo, jato), laminados ou não, plástico e PVC [2][3]; (c) papel couché brilhante e liso, PE, PP, vinil, cartão [5][6] · Incompatíveis: (a) jato de tinta, papel couché (C1S/C2S) e papel texturizado [1]; (c) papel áspero [6] · Cor do produto muda o resultado: fita metalizada cobre tudo; fita holográfica/transparente deixa ver a cor de baixo [1].
4. **Arte.** Vetor ou bitmap de alta resolução · 1 fita por passada · degradê e retícula: sim no foil a frio e no digital [5][6] · texto mínimo no foil a frio: a partir de ~5 pt [6]; nos outros: a medir no Fast · (a) imprimir o desenho do foil em preto sólido; tirar o amarelo do preto composto para não marcar os pontinhos de rastreio da impressora [1].
5. **Equipamento e insumos.** (a) impressora a laser (toner seco) + laminadora de foil + fita "toner reactive" [1]; (b) MGI JETvarnish 3D com iFoil ou Scodix com módulo Foil + polímero/verniz UV + fita da lista do fabricante [2][3][4]; (c) impressora flexo/offset com unidade de adesivo UV, módulo de cold foil e lâmpada UV [5][6]. Sem clichê em nenhum dos três.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| (a) Temperatura da laminadora | °C | ≥ 149 (300 °F) como mínimo; mais calor para papel grosso e fita holográfica | [1] |
| (a) Velocidade da laminadora | — | a medir no Fast (baixar a velocidade se a fita não pega) | [1] |
| (b) Espessura do polímero — Scodix Ultra 2000 | µm | 5–250 | [3] |
| (b) Espessura do verniz — MGI JETvarnish 3D 52L | µm | 7 (plano) até 232 (relevo 3D) | [2] |
| (b) Papel aceito — MGI 52L | g/m² | 135–600 (mín. 150 µm de espessura) | [2] |
| (b) Papel aceito — Scodix Ultra 2000 | g/m² | 135–675 (até 0,7 mm) | [3] |
| (b) Tensão superficial do papel para foil — Scodix | dyn/cm | 36–44 | [3] |
| (b) Registro imagem a imagem — Scodix | µm | ± 100 | [3] |
| (b) Produção com foil — MGI 52L | folhas B2/h | até 1.750 | [2] |
| (c) Gramatura aceita no foil a frio | g/m² | 80–500 | [6] |
| (c) Texto mínimo legível | pt | ~5 | [6] |
| (c) Volume de adesivo (anilox) | cm³/m² | a medir no Fast / ficha do adesivo | — |

7. **Preparo do produto.** (a) toner bem fundido, papel liso e sem revestimento [1]. (b) conferir se o papel está na lista de papéis recomendados do fabricante (tensão superficial) [3]; pode ser antes ou depois da laminação [4]. (c) superfície lisa; o adesivo é impresso como uma tinta [6].
8. **Testes de qualidade e defeitos.** Fita adesiva sobre o foil → nada sai. Fricção Sutherland (ASTM D5264) em embalagem [7] → carga e ciclos a combinar. Defeitos: (a) foil não pega (pouco calor, papel couché, jato de tinta) [1]; pontinhos de foil no fundo (calor alto, velocidade baixa) [1]; (b)(c) falha em área cheia (adesivo/polímero insuficiente); foil sobra na borda.
9. **Tempos e perda.** (b) setup de poucos minutos, a partir de 1 peça [4]. Tempo por peça e perda: a medir no Fast.
10. **Segurança e ambiente.** Laminadora quente: luva e cuidado com mão no rolo. Verniz/adesivo UV: luva nitrílica e óculos; lâmpada UV protegida; seguir a FISPQ do produto. Sobra de fita (PET) como resíduo.
11. **Alertas.** Toner foil não funciona em jato de tinta nem em tinta à base de cera [1]. Fita aquecida mais de uma vez para de pegar — usar pedaço novo [1]. Foil a frio exige papel liso; em papel áspero o brilho some [6]. É técnica de papel e embalagem — não serve para brinde rígido (plástico injetado, metal): para isso, C01. Para foil em tecido (fita + cola serigráfica), ver S07 [8].
12. **Fontes.** [1] https://www.mybinding.com/blog/post/foil-troubleshooting — toner foil: temperatura, papel, defeitos (blog de fornecedor) · [2] https://www.konicaminolta.co.uk/en-gb/professional-printing/spot-varnishing-foiling-devices/mgi-jetvarnish-3d-52l — MGI JETvarnish 3D 52L, especificações · [3] https://scodix.com/wp-content/uploads/2022/01/Scodix-Ultra-2000-V4.pdf — Scodix Ultra 2000, ficha técnica · [4] https://scodix.com/scodix-foil-breakdown/ — Scodix Foil, como funciona · [5] https://www.flintgrp.com/media/klkhyy2m/foilbondtc_ver5.pdf — Flint Group Foilbond TC, adesivo UV para cold foil · [6] https://en.wikipedia.org/wiki/Cold_foil_printing — cold foil (gramatura, texto mínimo) · [7] https://www.astm.org/d5264-98r19.html — ASTM D5264 · [8] https://cdn.shopify.com/s/files/1/0817/4069/3789/files/DaeHa_TDS_STAMPING_FOIL.pdf — Dae Ha, foil para têxtil (160 °C, 4 s, cola hotmelt serigráfica) · internas: —

### C05 — Sublimação têxtil (inclui total/corte-e-costura)
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* Gifts `SUBLIMACAO` (têxtil); Fast `thermal-press` (aplicação; o dicionário do Fast não tem técnica própria de sublimação têxtil); Bitrix Prensa Térmica PRT-01–11 (SPA 1970); Vision360 `ST`; O.S. "Sublimação Têxtil" · *Também chamada:* sublimação em tecido, sublimação localizada, sublimação total (full print), corte e costura sublimado, dye-sub, "SUB" no catálogo SPOT/Stricker

1. **O que é.** A tinta (corante disperso) é impressa espelhada em papel de transferência; sob calor e pressão vira gás e entra na fibra de poliéster. Não forma camada: o toque fica igual ao do tecido.
2. **Onde a Promo faz.** Interna provável (aplicação) — prensas PRT-01–11 [BX]; lista do dono "Sublimação Tecido Impressão + Aplicação" e "Sublimação Tecido Impressão" [GE]; O.S. "Sublimação Têxtil" [DS]; Vision360 "Cálculo por Metro Quadrado + Aplicação" e Tinta Sublimática (serigrafia, 120 fios, papel sulfite) [V360]. Quem imprime o papel: NÃO VERIFICADO. Externa: gravadora com "Sublimação" [GR].
3. **Materiais.** Compatíveis: 100 % poliéster (recomendado pela Epson), poliamida/elastano com teste, peças de poliéster branco ou claro · Incompatíveis: algodão 100 % (Epson não garante cor nem qualidade em algodão ou misto) [2]; tecido escuro · Cor do produto muda o resultado: sim — a tinta é transparente, não há branco; o fundo do tecido aparece por trás e escurece tudo [5].
4. **Arte.** Bitmap ou vetor, CMYK fotográfico, degradê sim, cores ilimitadas · sempre ESPELHADA [4] · traço e texto mínimos: a medir no Fast · sem branco (área branca = cor do tecido) · usar o perfil ICC do conjunto tinta+papel+substrato [4].
5. **Equipamento e insumos.** Impressora com tinta de sublimação (Sawgrass/Epson) ou tela de silk com tinta sublimática · papel de sublimação · prensa plana (PRT) ou calandra para peça total · fita térmica ou spray de fixação · papel de proteção ("blow-out") [1].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Temperatura (tecido de poliéster) | °C | 204 (400 °F) | [1] |
| Tempo (tecido de poliéster) | s | 35–40 | [1] |
| Pressão | psi / bar | média — 40 psi (≈2,8 bar) | [1] |
| Pré-prensagem (tirar umidade) | s | 3–5 | [1] |
| Fixação do papel | — | spray de fixação + papel de proteção (evita ghosting) | [1] |
| % mínimo de poliéster | % | 100 % recomendado; misto sem garantia de cor. Mínimo aceito pela Promo: a medir no Fast | [2] |
| Espelhamento | sim/não | sim | [4] |
| Perfil ICC | — | perfil do conjunto tinta+papel+substrato, só um gerenciador de cor ativo | [4] |
| Calandra (sublimação total, corte-e-costura): temperatura/velocidade | °C · m/min | a medir no Fast (sem fonte) | — |
| Lavagem antes do 1º uso | h | a medir no Fast (sem fonte) | — |

7. **Preparo do produto.** Pré-prensar 3–5 s para tirar umidade [1]; tirar fiapos com rolo adesivo; fixar o papel com spray ou fita térmica; papel de proteção por cima e por baixo [1].
8. **Testes de qualidade e defeitos.** Solidez à lavagem ISO 105-C06 [6] e lavagem doméstica ISO 6330 [7] → nº de ciclos e temperatura: definir com o cliente (fabricantes consultados não dão número); fricção seca e úmida ISO 105-X12 [8]. Defeitos: ghosting (imagem dupla por papel que mexeu), marca da prensa (quadrado brilhante), cor lavada em tecido misto, cor errada por perfil ICC trocado, migração de corante em tecido colorido [3].
9. **Tempos e perda.** Por peça: 35–40 s de prensa + pré-prensa [1]; setup e perda: a medir no Fast. Referência externa: uma gravadora exige +15 % de peças extras (mín. 10) na sublimação [GR].
10. **Segurança e ambiente.** Prensa a ~200 °C: luva térmica e área demarcada. Poliéster tingido libera corante em gás no calor (migração) [3]. Descarte do papel usado como resíduo comum (sem fonte específica — NÃO VERIFICADO).
11. **Alertas.** Algodão não sublima [2]; poliéster escuro sublimado não funciona (não há branco) [5]; poliéster colorido pode soltar corante e manchar áreas claras — testar com a prova do SanMar (prensa 160 °C/320 °F, 20 s) [3]; ghosting: prender bem o papel [1]; marca da prensa: usar almofada/papel de proteção (a medir no Fast).
12. **Fontes.** [1] https://www.sawgrassink.com/wp-content/uploads/2023/07/Sublimation-HeatPress-Settings.pdf — Sawgrass, guia rápido de prensa · [2] https://epson.com/faq/SPT_SCF7200PE~faq-286452 — Epson, sublimação em algodão/misto · [3] https://www.education.sanmar.com/wp-content/uploads/2019/08/White-Paper-Screen-Printing-Dye-Migration.pdf — SanMar, migração de corante · [4] https://www.printablepress.com/icc-color-profiles-sublimation/ — perfis ICC e espelhamento (guia de mercado) · [5] https://printify.com/blog/best-shirts-for-sublimation — cores escuras não sublimam (guia de mercado) · [6] https://www.iso.org/standard/51276.html — ISO 105-C06 · [7] https://www.iso.org/standard/75934.html — ISO 6330:2021 · [8] https://www.iso.org/standard/65207.html — ISO 105-X12:2016 · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [GE] `~/Acervo-IA/conversas/gemini/Ti02/2026-01/2026-01-04_separar-por-silk-textil-fiber-laser-decalque-aplicacao-e-queima-decalq_ec18f41ed64b.md`; [DS] `~/projetos/Promo_Design_V2/src/features/service-orders/types.ts:76-94`; [V360] `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Cadastro de Personalização - Vision360/`; [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/`

### C06 — Sublimação em rígidos (caneca e peças com revestimento)
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* Gifts `SUBLIMACAO` (caneca 1 lado / 2 lados / 360°); Fast `sublimation-mug` (máquina-exemplo SUBL-01 é semente); Bitrix Sublimação Caneca SC01–02 (SPA 1978); Vision360 `SC`; O.S. "Sublimação - Caneca" · *Também chamada:* sublimação de caneca, sublimação em azulejo/placa/metal, "caneca sublimática", "SUB" (SPOT/Stricker)

1. **O que é.** Igual à C05, mas o corante entra numa camada de polímero (verniz de poliéster) aplicada de fábrica sobre cerâmica, metal, vidro ou MDF. Sem esse revestimento a peça não sublima.
2. **Onde a Promo faz.** Interna — Bitrix SC01–02 [BX]; Fast sublimation-mug [FG] — e externa (3 gravadoras; uma exige +15 % de peças, mín. 10 [GR]). Regra do dono: porcelana/cerâmica só sublima se a peça for "preparada" [MG]; manual de artes: "arte espelhada, superfície tratada" [AR].
3. **Materiais.** Compatíveis: caneca e azulejo de cerâmica com revestimento para sublimação, metal com revestimento (ex.: Unisub), plástico com revestimento [1][4] · Incompatíveis: porcelana/cerâmica/vidro/inox sem revestimento ("peça não preparada") [MG] · Cor do produto muda o resultado: sim — só fundo branco ou claro; não há branco na tinta.
4. **Arte.** Bitmap CMYK, degradê sim, cores ilimitadas · espelhada [AR] · área da caneca e sangria: a medir por modelo de caneca · sem branco.
5. **Equipamento e insumos.** Impressora de sublimação + papel · prensa de caneca (resistência envolvente) ou prensa plana para placas · fita térmica · almofada de silicone para placas · balde de água morna ou placa de resfriamento [1].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Caneca cerâmica — temperatura (prensa de caneca) | °C | 177–204 (350–400 °F) | [1] |
| Caneca cerâmica — tempo | s | 150–210 (varia com a prensa) | [1] |
| Caneca — pressão | psi | média (40 psi) | [1] |
| Caneca em forno de sublimação (s, °C) | — | a medir no Fast (sem fonte) | — |
| Metal Unisub | °C · s | 204 · 60 (tirar o plástico protetor) | [1] |
| Metal outras marcas | °C · s | 191–204 · 60 (consultar o fabricante) | [1] |
| Plástico antichama revestido | °C · s | 204 · 40–75 | [1] |
| Azulejo/vidro plano | °C · s | 204 · 300–720 (prensar pelo verso, sobre almofada) | [1] |
| Polímero exigido | — | revestimento de polímero receptivo (poliéster) aplicado de fábrica | [4], [MG], [AR] |
| Resfriamento da caneca | — | balde de água morna ou placa de resfriamento, logo após tirar o papel | [1] |
| Espelhamento | sim/não | sim | [AR] |
| Perfil ICC | — | perfil do conjunto tinta+papel+revestimento | [5] |

7. **Preparo do produto.** Conferir que a caneca é "sublimática" (revestida) [MG]; limpar pó e gordura; fixar o papel com fita térmica bem esticado; em metal Unisub, tirar o filme protetor antes [1].
8. **Testes de qualidade e defeitos.** Lava-louças: EN 12875-1 é o método de referência (lava-louças doméstica, ciclos múltiplos) e não fixa o nº de ciclos; o mínimo fica na EN 12875-2 [2][3]. Número de ciclos alegado por fornecedor de caneca (ex.: 3.000 ciclos, relatório SGS contratado pelo próprio fornecedor) é propaganda até ter laudo [6]. Aderência/riscagem: a medir no Fast. Defeitos: cor fraca (tempo curto), borrado/fantasma (papel solto), faixa sem cor perto da alça, amarelado (calor demais), cor errada por ICC.
9. **Tempos e perda.** Prensa 150–210 s por caneca (1 cabeça) [1]; setup e perda: a medir no Fast. Referência externa: +15 % de peças, mín. 10 [GR].
10. **Segurança e ambiente.** Caneca sai a ~200 °C: luva térmica; choque térmico ao resfriar em água deve seguir a instrução do fabricante da caneca (a medir no Fast). Resistência de caneca exposta: risco de queimadura.
11. **Alertas.** Caneca comum (sem revestimento) não sublima — confirmar "pronta para sublimação" na compra [MG]; porcelana do cliente sem preparo: recusar e oferecer decalque (V01) ou serigrafia epóxi (S04) [MG]; caneca escura: só com área branca de sublimação; não prometer "pode ir à lava-louças" sem laudo EN 12875 [2][6].
12. **Fontes.** [1] https://www.sawgrassink.com/wp-content/uploads/2023/07/Sublimation-HeatPress-Settings.pdf — Sawgrass, guia de prensa · [2] https://www.boutique.afnor.org/en-gb/standard/nf-en-128751/mechanical-dishwashing-resistance-of-utensils-part-1-reference-test-method-/fa137178/25896 — EN 12875-1 · [3] https://knowledge.bsigroup.com/products/mechanical-dishwashing-resistance-of-utensils-rapid-test-for-ceramic-catering-articles — EN 12875-5 (cerâmica de serviço) · [4] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11701912 — patente "revestimento pronto para sublimação em plástico" · [5] https://www.printablepress.com/icc-color-profiles-sublimation/ — ICC (guia de mercado) · [6] https://printify.com/app/products/535/orca-coatings/11oz-white-mug — alegação de 3.000 ciclos (fornecedor) · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`; [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`; [AR] `~/Acervo-IA/projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-artes-pdf_3a7ae245.md`; [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/`

### C07 — Sublimação 3D a vácuo
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* sublimação 3D, prensa a vácuo 3D, "3D vacuum sublimation", sublimação de capinha de celular (borda a borda)

1. **O que é.** Uma membrana ou filme de sublimação é sugado por vácuo e se molda à peça curva (capinha, prato, caneca); o calor sublima a tinta até a borda. Serve para peças que a prensa plana não alcança.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna).
3. **Materiais.** Compatíveis: capinhas e peças "3D blanks" com revestimento de sublimação, cerâmica e MDF revestidos [1] · Incompatíveis: peça sem revestimento; algodão · Cor do produto muda o resultado: sim — só fundo branco/claro.
4. **Arte.** Bitmap CMYK, degradê sim · impresso espelhado no lado fosco do filme [1] · prever deformação nas bordas: a medir no Fast · sem branco.
5. **Equipamento e insumos.** Prensa/forno 3D a vácuo (ex.: ST-3042, H17) · filme de sublimação A4 que passe da vedação [1] · gabaritos (jigs) por modelo de capinha — a capinha vazia quebra com o vácuo [1] · placa de alumínio para peças planas [1].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Temperatura (máquina H17, plástico/cerâmica/MDF) | °C | 141 (285 °F) | [1] |
| Tempo de sublimação (H17) | s | 330 | [1] |
| Amolecimento do filme antes de cobrir a câmara | min | 5 (sobre a máquina) | [1] |
| Vácuo máximo (ST-3042, anúncio de vendedor) | mmHg | −640 (dado de anúncio, conferir no manual) | [2] |
| Forno de sublimação 3D com filme termorretrátil (°C × min) | — | a medir no Fast (sem fonte de fabricante) | — |
| Espelhamento | sim/não | sim | [1] |
| Gabarito por modelo de peça | — | obrigatório em capinha de plástico | [1] |

7. **Preparo do produto.** Encaixar a peça no gabarito certo; alisar o filme com a mão depois de ligar o vácuo para não ficar bolha ou dobra [3]; peça sem poeira.
8. **Testes de qualidade e defeitos.** Mesmo critério da C06 (aderência a medir; lava-louças EN 12875 só se a peça for de cozinha). Defeitos: transferência fraca por vácuo mal vedado [3], dobra do filme marcada na imagem, capinha deformada sem gabarito [1], cor desbotada na borda.
9. **Tempos e perda.** ~330 s + 5 min de filme por ciclo na H17 [1]; setup, peças por ciclo e perda: a medir no Fast.
10. **Segurança e ambiente.** Câmara quente e peça quente: luva térmica. Sem fonte específica de emissões.
11. **Alertas.** Técnica nova para a Promo: lote piloto antes de vender; ajustes são por máquina (não copiar tempo de outra máquina); sem gabarito a capinha quebra [1].
12. **Fontes.** [1] https://the-gadgeteer.com/2025/08/05/htvront-h17-vacuum-sublimation-machine-review-taking-sublimation-to-the-next-level/ — teste da HTVRONT H17 · [2] https://www.ceramicraft.com.au/sublimation-freesub-st-3042-3d-vacuum-press — Freesub ST-3042 (e anúncio de vendedor citado na busca) · [3] https://www.dyesubforum.co.uk/viewtopic.php?p=89078 — fórum técnico, vedação do vácuo · internas: nenhuma

### C08 — Vinil termocolante recortado (filme de recorte)
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* Gifts `FILME_RECORTE` (normal, glitter, holográfico, metalizado, neon, perfurado, flocado, alto relevo, 3D espuma, 3D puff; sem uso); Fast `cut-media` + `thermal-press`; Bitrix Corte Mídia CM01–03 (SPA 1974) + Prensa Térmica PRT-01–11 (SPA 1970); Vision360 `FR`, `FRH` (holográfico), `FRG` (glitter), `FRM` (metalizado), `FRP` (perfurado), `FRA` (alto relevo), `FRAE` (alto relevo 3D espuma), `FRAP` (3D puff), `FRAF` (alto relevo flocado); O.S. "Filme de Recorte" · *Também chamada:* HTV, flex, termocolante, vinil têxtil, transfer de recorte, EasyWeed, Poli-Flex, Hotmark, ThermoFlex, Stripflock

1. **O que é.** Filme de PU (ou PVC) com cola termoativável, recortado em plotter de recorte com a arte espelhada, descascado (depilado) e prensado na peça. Cada cor é uma camada.
2. **Onde a Promo faz.** Interna provável — Corte Mídia CM01–03 + prensas [BX]; O.S. "Filme de Recorte" [DS]; Gifts FILME_RECORTE sem uso [GF]; 9 tipos no Vision360 com links de fornecedores [V360].
3. **Materiais.** Compatíveis: algodão, poliéster/algodão, poliéster, couro (EasyWeed, Glitter, Holographic, Stripflock Pro), nylon (EasyWeed Extra/Stretch) [1]; algodão, PES/CO e PES/acrílico (Poli-Flex Premium) [3] · Incompatíveis: nylon e tecido com impermeabilização hidrofóbica no Poli-Flex Premium (usar a versão Nylon) [3]; elastano só com filme "stretch" [1] · Cor do produto muda o resultado: holográfico muda de aparência conforme a cor da peça [1]; poliéster tingido pode manchar o filme (usar filme "blockout") [3].
4. **Arte.** Vetor obrigatório (o plotter corta contorno) · 1 cor por camada; degradê não (só com filme imprimível, ver C10) · traço e texto mínimos: a medir no Fast (depende do filme e da faca) · espelhar no corte [1] · sem branco por baixo; algumas linhas aceitam sobrepor camadas, metálico/neon não [3].
5. **Equipamento e insumos.** Plotter de recorte com faca 45° [3] · filme termocolante · pinça/estilete de depilar · prensa plana · papel manteiga ou folha de proteção [1].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| EasyWeed / EasyWeed Electric — temperatura · tempo | °C · s | 150 · 10–15 | [1] |
| EasyWeed — pressão | — | média (Stahls/Hotronix: 45 psi ≈3,1 bar) | [1][2] |
| EasyWeed — destaque | — | quente ou frio | [1] |
| Glitter | °C · s · destaque | 160 · 10–15 · morno, pressão média | [1] |
| Holographic | °C · s · destaque | 160 · 15–20 · frio, pressão média/firme | [1] |
| Brick 600 (alto relevo) | °C · s · destaque | 155 · 20 · frio, pressão média | [1] |
| StripFlock Pro (flocado) | °C · s · destaque | 155 · 10–15 · morno, pressão média | [1] |
| Metal (metalizado) | °C · s · destaque | 150 · 10–15 · frio, pressão média | [1] |
| EasyWeed Stretch | °C · s · destaque | 160 · 20 · quente ou frio, pressão firme | [1] |
| Poli-Flex Premium | °C · bar · s · destaque | 160 · 2,5–3,0 (média) · 15 · morno (neon: amornado) | [3] |
| Chemica Hotmark (opção baixa temperatura, prospecto do distribuidor) | °C · s | 120 · 20; destaque quente ou frio | [4] |
| Pré-prensagem | s | 2–3 | [1] |
| Pós-prensagem | s | 5–10 se levantar (Siser); +2 s com mesmo parâmetro (Poli-Flex) | [1][3] |
| Lavagem antes do 1º uso | h | 24 | [1] |
| Lavagem — temperatura informada | °C | Siser: morna ou fria; Poli-Flex Premium: até 80 °C, aceita secadora e lavagem a seco | [1][3] |

7. **Preparo do produto.** Pré-prensar 2–3 s [1]; prensar sobre superfície firme (ferro de passar só sobre mesa dura, não em tábua) [1]; peça sem goma/impermeabilizante; em poliéster tingido, teste de migração antes (C05 [3] da SanMar).
8. **Testes de qualidade e defeitos.** Lavagem doméstica ISO 6330 [6] com a temperatura do fabricante (ex.: 80 °C no Poli-Flex Premium [3]); aderência: puxar a borda com a unha depois de frio e esticar o tecido — não pode levantar nem trincar [5]. Defeitos: borda levantando (pouca pressão/temperatura), filme brilhando ou derretido (calor demais), descolando após lavar (lavou antes de 24 h), mancha de corante no filme claro [3], marca da prensa.
9. **Tempos e perda.** Prensa 10–20 s por camada [1]; recorte, depilação, setup e perda de filme: a medir no Fast.
10. **Segurança e ambiente.** Prensa ~150–160 °C: luva e área demarcada. Poli-Flex Premium declara não liberar substância perigosa em uso normal e não ter PVC [3]. Vinil de PVC nunca no laser (libera cloro/HCl, ataca pessoa e máquina) [7][8]; EasyWeed é marcado "laser friendly" pela Siser [1].
11. **Alertas.** Esquecer de espelhar = perda do filme; nylon e capa impermeável pedem filme próprio [3]; Brick 600/puff: aplicar por último, segunda prensa achata o relevo (puff) [1]; sobrepor camadas só onde o fabricante permite [3]; não lavar antes de 24 h [1].
12. **Fontes.** [1] https://uscutter.com/content/PDFs/Siser-heat-transfer-vinyl-instructions-2024.pdf — Siser, instruções HTV 01/2024 · [2] https://www.stahls.com/heat-transfer-vinyl-easyweed — Stahls, EasyWeed (PU, 45 psi) · [3] https://cdn.integart.com.pl/file/uploads/pdf/POLI-FLEX_PREMIUM_en.pdf — Poli-Tape, Poli-Flex Premium · [4] https://www.gamart.com.au/amfile/Chemica+Hotmark+Revolution+PDS-5154.pdf — Chemica Hotmark, prospecto do distribuidor (lido só por trecho de busca) · [5] https://connect.grimco.com/hubfs/Knowledge%20Base/Grimco%20DTF%20Technical%20Guide.pdf — Grimco, teste de estica e borda · [6] https://www.iso.org/standard/75934.html — ISO 6330:2021 · [7] https://www.epiloglaser.com/how-it-works/faq/laser-machine-unsafe-materials — Epilog, materiais proibidos · [8] https://www.troteclaser.com/en-gb/resources/faqs/unsuitable-materials-for-laser-processing — Trotec, materiais impróprios · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [DS] `~/projetos/Promo_Design_V2/src/features/service-orders/types.ts:76-94`; [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [V360] `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Cadastro de Personalização - Vision360/Cadastro - Técnicas - Tipos - Personalização.xlsx.txt`

### C09 — Transfer serigráfico (plastisol)
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* — (tinta Serisol p/ transfer no Vision360) · *Também chamada:* transfer de silk, transfer plastisol, hot split, hot peel, cold peel, "transfer serigráfico", "TXP/TRS" (SPOT/Stricker)

1. **O que é.** A arte é serigrafada espelhada em papel antiaderente com plastisol e só pré-gelificada (seca ao toque); depois a prensa termina a cura e cola a tinta na peça. Permite estocar transfers e aplicar sob demanda.
2. **Onde a Promo faz.** NÃO VERIFICADO — tinta Serisol (transfer) 90 fios, papel soft no cadastro [V360]; uso real não comprovado.
3. **Materiais.** Compatíveis: algodão e mistos; sintéticos melhoram com camada de adesivo (pó ou adesivo serigrafado) [1] · Incompatíveis: peça que não aguenta 185–190 °C (com adesivo cai para 160–170 °C) [1] · Cor do produto muda o resultado: em peça escura precisa de camada branca de fundo ("back-up") [1].
4. **Arte.** Vetor/separação de cores, espelhada [1] · nº de cores: 1 tela por cor · cold peel aceita cores sobrepostas; hot peel só encostadas (sobreposição mistura) [1] · degradê só por retícula · branco de fundo por último ("back-up") [1].
5. **Equipamento e insumos.** Mesa de silk com vácuo (impressão em papel) [1] · tela 34–62T (cold peel) ou 21–62T (hot peel) [1] · plastisol próprio para transfer · papel cold peel ou hot peel · estufa/túnel IR · pó adesivo opcional · prensa plana.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Malha da tela — cold peel / hot peel | fios/cm (T) | 34–62 / 21–62 | [1] |
| Camada de tinta (hot peel) | µm | ~50 | [1] |
| Pré-gel no papel — cold peel | °C × s | 110–120 × 30 | [1] |
| Pré-gel no papel — hot peel | °C × s | 120 × 15 | [1] |
| Cura completa do plastisol (referência) | °C | 140–160 | [1] |
| Aplicação — cold peel | °C · s · destaque | 185–190 · 10–15 · frio | [1] |
| Aplicação — hot peel | °C · s · destaque | 185–190 · 15–20 · quente, em até 5 s | [1] |
| Aplicação com camada adesiva | °C | 160–170 | [1] |
| Hot split (prensa Hotronix) | °C · s · pressão | 182–188 (360–370 °F) · 8–10 · média/firme 60–80 psi (≈4,1–5,5 bar) | [2] |
| Pré-prensagem | s | 3–5 | [2] |
| Lavagem antes do 1º uso | h | a medir no Fast (sem fonte) | — |

7. **Preparo do produto.** Pré-prensar 3–5 s [2]; pré-encolher o papel passando pela estufa para não perder registro [1]; peça sem umidade.
8. **Testes de qualidade e defeitos.** ISO 105-C06 [3] e ISO 6330 [4] com nº de ciclos combinado; estica e borda com unha (Grimco, ver C08 [5]). Defeitos: tinta pegajosa no papel (pré-gel baixo), registro ruim (papel encolheu), transfer frágil (camada fina), pouca adesão (pouca pressão/temperatura/camada), papel não solta no hot peel (demorou mais de 5 s) [1]; plastisol não aceita ferro de passar [1].
9. **Tempos e perda.** Prensa 8–20 s por peça [1][2]; impressão em papel e perda: a medir no Fast.
10. **Segurança e ambiente.** Prensa ~190 °C: luva térmica. Plastisol e limpeza de tela: seguir a FISPQ da tinta (sem fonte específica aqui). Em sintético colorido, a camada adesiva reduz sangramento de corante [1].
11. **Alertas.** A tela de 90 fios do cadastro (Serisol) está acima da faixa de malha citada pela Sericol para transfer — confirmar com a ficha da Gênesis [V360][1]; hot peel tem que destacar rápido; poliéster tingido: usar adesivo/bloqueador e baixa temperatura [1].
12. **Fontes.** [1] https://asset.fujifilm.com/www/at/files/2021-01/20d8824f3fa2e63ac3e037d19f0239bf/EU1058_H_T_Plastisol_Transfers.pdf — Sericol/Fujifilm, como imprimir transfers de plastisol · [2] https://www.transferexpress.com/heat-applied-transfers/hot-split-screen-printed-transfers — Transfer Express/Stahls, hot split · [3] https://www.iso.org/standard/51276.html — ISO 105-C06 · [4] https://www.iso.org/standard/75934.html — ISO 6330:2021 · [5] https://connect.grimco.com/hubfs/Knowledge%20Base/Grimco%20DTF%20Technical%20Guide.pdf — Grimco · internas: [V360] `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Cadastro de Personalização - Vision360/Cadastro - Tintas.xlsx.txt`

### C10 — Transfer digital imprimível (print & cut)
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* — (Corte Mídia CM01–03 existe no Bitrix) · *Também chamada:* print and cut, imprime e recorta, flex imprimível, papel transfer laser (Forever Laser-Dark/Light No-Cut), EasyColor DTV, ColorPrint, Poli-Flex Printable

1. **O que é.** Filme ou papel de transfer impresso (eco-solvente, jato de tinta ou toner laser) e recortado no contorno por plotter com marca de registro, ou sem recorte (sistema "no-cut" de papel A+B). Permite degradê e foto em poucas peças.
2. **Onde a Promo faz.** NÃO VERIFICADO — existe Corte Mídia CM01–03 [BX], mas nenhuma fonte diz que se imprime transfer para recortar.
3. **Materiais.** Compatíveis (Forever Laser-Dark No-Cut): algodão, poliéster, polipropileno, mistos, papel/cartão, capa de livro [1] · Incompatíveis: tecido muito elástico (elastano/lycra trinca) [1] · Cor do produto muda o resultado: papel "Dark" leva branco (toner branco) para peça escura; "Light" só para peça clara [1].
4. **Arte.** Bitmap CMYK, degradê sim · espelhamento depende do sistema: Siser DTV imprime sem espelhar [2]; papel laser segue a instrução do fabricante · traço mínimo: a medir no Fast · contorno de corte com marcas de registro.
5. **Equipamento e insumos.** Impressora eco-solvente + plotter (filme imprimível) ou impressora laser com toner branco (OKI WT) para Forever [1] · papel A (filme) e B (adesivo) · prensa plana com controle de pressão · fita térmica [1].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Forever Laser-Dark No-Cut — união A com B (toner branco) | °C · s · bar | 150–160 · 90–120 · 2–3 | [1] |
| Forever — união A com B (CMYK) | °C · s · bar | 150–160 · 120 · 2–3 | [1] |
| Forever — aplicação em algodão | °C · s · bar | 150–160 · 30 · 2–3 | [1] |
| Forever — aplicação em poliéster/misto | °C · s · bar | 120–130 · 30 · 2–3 | [1] |
| Forever — aplicação em polipropileno | °C · s · bar | 105 · 30 · 2–3 | [1] |
| Forever — papel/cartão | °C · s · bar | 100 · 15 · 1–2 | [1] |
| Destaque do filme A | — | frio total (morno dá falha) | [1] |
| Filme imprimível eco-solvente (desgaseificação antes de recortar/prensar) | h | a medir no Fast (sem fonte) | — |
| Lavagem — temperatura informada | °C | até 40, avesso, sem secadora (Forever) | [1] |
| Lavagem antes do 1º uso | h | a medir no Fast (Forever não informa) | [1] |

7. **Preparo do produto.** Prender o filme A nos 4 cantos com fita térmica antes de prensar [1]; peça seca e sem fiapos; escolher tecido pouco elástico [1].
8. **Testes de qualidade e defeitos.** ISO 6330 [3] a 40 °C (limite do fabricante) [1]; estica e borda com unha. Defeitos: transferência incompleta (destacou morno) [1], trinca em tecido elástico [1], cor diferente da tela (perfil), borda branca sobrando (recorte deslocado).
9. **Tempos e perda.** Forever: 90–120 s de união + 30 s de aplicação por folha/peça [1]; setup e perda: a medir no Fast.
10. **Segurança e ambiente.** Prensa 150–160 °C: luva. Eco-solvente: impressão gera COV — exaustão conforme FISPQ da tinta (sem fonte específica aqui).
11. **Alertas.** Destaque do filme só frio [1]; não usar em peça com elastano [1]; não confundir com DTF (C11): aqui o filme/papel é recortado ou casado A+B, sem pó.
12. **Fontes.** [1] https://help.amayauk.com/forever-laser-dark-no-cut-instructions — Forever Laser-Dark No-Cut (distribuidor oficial) · [2] https://www.siserna.com/a-guide-to-easycolor-dtv/ — Siser, guia EasyColor DTV (lido só por trecho de busca) · [3] https://www.iso.org/standard/75934.html — ISO 6330:2021 · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`

### C11 — DTF têxtil
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* Gifts `TRANSFER_DIGITAL` (DTF Têxtil); Fast `dtf-textile`; Bitrix SPA DTF Têxtil (1698, [NÃO CONFIG.]) + Prensa Térmica PRT-01–11; Vision360 `TDT`; O.S. "(DTF) Transfer Digital Têxtil" · *Também chamada:* direct to film, transfer digital têxtil, DTF textil, "transfer DTF"

1. **O que é.** Impressora imprime CMYK + branco num filme PET; sobre a tinta úmida joga-se pó termocolante (TPU ou poliamida), que é derretido no forno; depois a prensa cola o desenho na peça.
2. **Onde a Promo faz.** Interna provável — SPA DTF Têxtil [BX]; Fast dtf-textile [FG]; lista do dono "DTF Têxtil Impressão + Aplicação" e "DTF Têxtil Impressão" [GE]; manual de artes: pó de poliamida, cura térmica, folha com margem 1 cm e 1 cm entre logos [AR] — e externa (3 gravadoras, mínimo 100 peças [GR]).
3. **Materiais.** Compatíveis: algodão e poliéster (parâmetros próprios para cada) [2] · Incompatíveis: a medir no Fast (sem fonte específica) · Cor do produto muda o resultado: não muito — o branco do DTF cobre peça escura; poliéster tingido pode migrar corante (ver C05 [3]).
4. **Arte.** Bitmap ou vetor, CMYK + branco, degradê sim, cores ilimitadas · espelhado conforme o RIP (a medir no Fast) · margem 1 cm na folha e 1 cm entre logos [AR] · traço/texto mínimo: a medir no Fast · branco por baixo: sim (camada branca do DTF).
5. **Equipamento e insumos.** Impressora DTF (CMYK + branco) · filme PET DTF (destaque quente ou frio conforme o filme) [1] · pó TPU 80–200 µm (Hexis) [1] ou poliamida [AR] · polvilhadeira/forno de cura · prensa plana · papel manteiga para pós-prensagem [2].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Cura do pó TPU (manual) | °C × min | 130–140 × 3 | [1] |
| Ponto de fusão do pó TPU | °C | 130–140 | [1] |
| Transferência (Hexis) | °C · s | 150 · 12 | [1] |
| Transferência em algodão (Grimco) | °C · s · pressão | 149 (300 °F) · 10 · máxima, 60 psi (≈4,1 bar) | [2] |
| Transferência em poliéster (Grimco) | °C · s · pressão | 141 (285 °F) · 8 · máxima, 60 psi | [2] |
| Destaque do filme | — | quente (Grimco); seguir a ficha do filme usado (Hexis) | [1][2] |
| Pós-prensagem | s | 5, com papel manteiga, depois de destacar | [2] |
| Pré-prensagem | s | 3–5 | [2] |
| Resistência à lavagem informada (pó TPU) | °C | 60; aceita secadora em modo sintético | [1] |
| Lavagem antes do 1º uso | h | a medir no Fast (sem fonte) | — |
| Armazenagem do pó | — | abaixo de 30 °C, protegido de umidade, validade 1 ano | [1] |
| Pedido mínimo na gravadora externa | peças | 100 | [GR] |

7. **Preparo do produto.** Pré-prensar 3–5 s [2]; aferir a prensa com termômetro infravermelho (centro e 4 cantos; variação acima de 1–2 °C indica falha) e testar pressão com tiras de papel [2]; aplicar o pó com a tinta ainda úmida [1].
8. **Testes de qualidade e defeitos.** ISO 6330 [4] a 60 °C (limite do pó) [1]; ISO 105-C06 [5]; estica e borda com unha — se levantar, subir 5 °F (~3 °C) ou pressão e repetir [2]. Defeitos: pó mal derretido (granulado), pó amarelado (forno quente demais), borda levantando (pressão baixa), branco aparecendo na borda (registro), rachadura ao esticar, migração de corante em poliéster.
9. **Tempos e perda.** Cura 3 min por folha (manual) [1]; prensa 8–12 s + 5 s de pós [1][2]; impressão, setup e perda: a medir no Fast.
10. **Segurança e ambiente.** Pó fino: máscara PFF2 e evitar nuvem de pó; cura gera fumos — exaustão local no forno e na prensa (recomendação de mercado; não há estudo medido de emissão de DTF) [6]. Prensa ~150 °C: luva.
11. **Alertas.** O manual de artes fala em pó de poliamida e a ficha de referência é TPU — confirmar qual pó o Fast usa, porque muda a cura [AR][1]; teflon/almofada atrapalha em transfers comuns, mas o guia aceita teflon em DTF e silicone [2]; não lavar quente acima do limite do pó [1].
12. **Fontes.** [1] https://hexis-graphics.com/documents/fichestechnique/document_usa/FTP_TPU_POWDER_EN.pdf — Hexis, ficha do pó TPU · [2] https://connect.grimco.com/hubfs/Knowledge%20Base/Grimco%20DTF%20Technical%20Guide.pdf — Grimco, guia técnico de aplicação · [3] https://www.education.sanmar.com/wp-content/uploads/2019/08/White-Paper-Screen-Printing-Dye-Migration.pdf — SanMar, migração · [4] https://www.iso.org/standard/75934.html — ISO 6330:2021 · [5] https://www.iso.org/standard/51276.html — ISO 105-C06 · [6] https://www.fumeclear.com/blogs/health-safety/dtf-printing-health-risks — blog de fabricante de exaustor (sem dado medido) · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`; [GE] `~/Acervo-IA/conversas/gemini/Ti02/2026-01/2026-01-04_separar-por-silk-textil-fiber-laser-decalque-aplicacao-e-queima-decalq_ec18f41ed64b.md`; [AR] `~/Acervo-IA/projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-artes-pdf_3a7ae245.md`; [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/`

### C12 — Heat transfer de rótulo (flexo/rotogravura) em plástico e metal
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* Gifts `HEAT_TRANSFER` ("Flexografia", plano/cilíndrico; desligado); Vision360 `HT` · *Também chamada:* heat transfer, rótulo por transferência a quente, heat transfer label, "flexografia" (nome usado no Gifts), decalque térmico de copo/balde

1. **O que é.** Um filme PET com a arte impressa em rolo (flexo ou rotogravura, várias cores, com verniz e cola) é transferido para a peça por um rolo de silicone aquecido enquanto a peça gira. Só a tinta fica na peça, sem etiqueta.
2. **Onde a Promo faz.** NÃO VERIFICADO — Gifts HEAT_TRANSFER desligado, mínimo 5.000 un. decidido pelo dono 04/12/2026 [GF][MG]; lista do dono tem "Heat Transfer Impressão / Impressão + Aplicação / Aplicação" [GE]; quem imprime o filme NÃO VERIFICADO.
3. **Materiais.** Compatíveis: recipientes de PE, PP e PET (garrafas, baldes) [1]; plásticos rígidos, PVC e PET na máquina de referência [2] · Incompatíveis: poliolefina (PE/PP) sem tratamento de superfície — baixa energia, a cola não pega [3] · Metal: requisito de primer/verniz e parâmetros NÃO VERIFICADO (sem fonte) · Cor do produto muda o resultado: a medir (o filme pode levar branco de fundo na impressão).
4. **Arte.** Bitmap ou vetor, policromia e degradê sim (impressão em rolo) · espelhamento, traço e texto mínimos: definidos pelo fabricante do filme (a medir) · área máxima limitada pela largura do rolo da máquina (ex.: 190 mm) [2].
5. **Equipamento e insumos.** Filme heat transfer impresso sob encomenda (flexo/rotogravura) · máquina rotativa de heat transfer plana, reta ou cônica com rolo de silicone [2][4] · flambador antes (e depois, para brilho/aderência) [4] · compressor de ar [2].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Temperatura de estampagem (máquina semiautomática) | °C | 180–250 (dado do fabricante da máquina) | [2] |
| Pressão de estampagem | MPa | 0,6–0,8 (pneumática) | [2] |
| Velocidade | peças/h | 500–1.000 (copo ~500/h; balde 20 L ~200/h) | [2] |
| Largura máx. / diâmetro máx. | mm | 190 / 550 | [2] |
| Flambagem prévia da poliolefina | — | obrigatória para subir a energia de superfície | [3][4] |
| Temperatura da superfície após flambar | °C | ~52 | [3] |
| Temperatura máx. da superfície do recipiente (não deformar) | °C | 93 (exemplo de patente, PE soprado) | [3] |
| Pós-flambagem | — | prevista nas máquinas de linha | [4] |
| Lote mínimo comercial (decisão do dono) | un. | 5.000 | [MG] |
| Parâmetros em metal (°C, s, primer) | — | a medir no Fast / NÃO VERIFICADO | — |

7. **Preparo do produto.** Limpar; flambar PE/PP antes de transferir [3][4]; peça seca e na temperatura certa (a patente reaquece a superfície com infravermelho depois da chama) [3].
8. **Testes de qualidade e defeitos.** Aderência por fita (método e critério: a medir no Fast — sem fonte de norma aqui); lava-louças EN 12875-1 se for copo de uso em cozinha [5]. Defeitos: falha de transferência (sem flambagem), bolha/ruga no filme, desalinhamento na emenda, peça deformada por calor (acima de ~93 °C na superfície em PE) [3].
9. **Tempos e perda.** 500–1.000 peças/h na máquina de referência [2]; setup, sobra de filme e perda: a medir no Fast; filme impresso exige lote grande (base do mínimo de 5.000 un. [MG]).
10. **Segurança e ambiente.** Chama de flambagem: risco de incêndio, exaustão e EPI; rolo a 180–250 °C: queimadura [2]. Descarte do PET de liner usado: a medir.
11. **Alertas.** Não confundir com "heat transfer" de vinil (C08) nem com DTF: aqui o filme é industrial, impresso em gráfica de rolo; só vale para lote grande [MG]; sem flambagem em PE/PP não gruda [3]; máquina cônica para copo cônico, reta para cilindro [2].
12. **Fontes.** [1] https://www.xeikon.com/en/applications/heat-transfer — Xeikon, heat transfer em PE/PP/PET · [2] https://decaiprinting.en.made-in-china.com/product/DTIYqFvKCacR/China-2024-Automatic-Heat-Transfer-Machine-Used-for-Plastic-Printing-Machine.html — ficha de máquina de heat transfer (fabricante) · [3] https://patents.google.com/patent/US6616786B2/en — patente US 6.616.786, rótulo só de tinta em polímero (flambagem e temperaturas) · [4] https://plasticsdecorating.com/?p=534 — Plastics Decorating, máquina United Silicone com flambagem antes/depois · [5] https://www.boutique.afnor.org/en-gb/standard/nf-en-128751/mechanical-dishwashing-resistance-of-utensils-part-1-reference-test-method-/fa137178/25896 — EN 12875-1 · internas: [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`; [GE] `~/Acervo-IA/conversas/gemini/Ti02/2026-01/2026-01-04_separar-por-silk-textil-fiber-laser-decalque-aplicacao-e-queima-decalq_ec18f41ed64b.md`

### C13 — Emborrachado termocolante e transfer de silicone 3D
*Família:* Calor e pressão · *Código no Gifts/Fast/Bitrix:* Gifts `EMBORRACHADO` (termocolante; sem uso); Vision360 `ET` · *Também chamada:* emborrachado, transfer emborrachado, etiqueta de silicone termocolante, transfer de silicone 3D/HD (alta densidade), PVC heat transfer label, filme alto relevo (Brick 600), puff

1. **O que é.** Peça pronta de silicone ou PVC em relevo (ou filme espesso tipo Brick 600/puff) com cola termoativável, aplicada por prensa. Dá logo com volume e toque de borracha em roupa, boné e bolsa.
2. **Onde a Promo faz.** NÃO VERIFICADO — Gifts EMBORRACHADO sem uso [GF]; Vision360 "Emborrachado Termocolante | ET" sem regra de preço ("???") [V360].
3. **Materiais.** Compatíveis: painel de tecido liso e limpo, antes de costurar a peça [1]; algodão, PES/CO e poliéster (Brick 600, puff) [2] · Incompatíveis: tecido com elastano (o silicone/PVC não estica) [1]; superfície texturizada [1] · Cor do produto muda o resultado: não (a cor vem da peça pronta).
4. **Arte.** Vetor; nº de cores e relevo definidos pelo fabricante do transfer (a medir) · degradê só em transfer HD impresso (a medir) · traço e texto mínimos: a medir no Fast · Brick 600/puff: 1 cor por camada, recortado em plotter [2].
5. **Equipamento e insumos.** Transfer de silicone/PVC pronto (fabricado sob encomenda) ou filme alto relevo/puff + plotter · prensa plana com base acolchoada [1] · folha de teflon aceita em silicone [3].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Transfer silicone/PVC — temperatura | °C | 150–160 (acima derrete o suporte e deforma) | [1] |
| Fixação de posição (sem papel adesivo) | s | ~5 | [1] |
| Prensagem pelo avesso do tecido | s | ~8 (menos em tecido fino) | [1] |
| Pressão | — | média a alta (ferro: média a pesada) | [1] |
| Destaque | — | frio total, puxar rápido a partir de um canto | [1] |
| Brick 600 (alto relevo) | °C · s · destaque | 155 · 20 · frio, pressão média | [2] |
| Easy Puff | °C · s · destaque | 138 · 8–10 · quente, pressão média; só 1 prensagem | [2] |
| Lavagem antes do 1º uso | h | 24 (Brick 600 e Puff) | [2] |
| Armazenagem do transfer | — | solto em caixa, local fresco e escuro, sem empilhar | [1] |

7. **Preparo do produto.** Aplicar antes de costurar, em painel sem costura nem enfeite [1]; base acolchoada; teste em amostra do tecido real antes de comprar o lote [1].
8. **Testes de qualidade e defeitos.** ISO 6330 [4] com nº de ciclos combinado; aderência: borda com unha depois de frio (Grimco, ver C08). Defeitos: relevo deformado/derretido (calor acima do alvo) [1], deslizamento com ferro doméstico [1], descolamento (pouco tempo/pressão), transfers grudados no estoque (empilhados) [1], puff achatado por segunda prensa [2].
9. **Tempos e perda.** ~5 s + ~8 s por peça [1]; Brick 600 20 s [2]; setup e perda: a medir no Fast.
10. **Segurança e ambiente.** Prensa 150–160 °C: luva. Transfer de PVC: nunca cortar/gravar no laser (cloro/HCl) [5]; fumos de PVC na prensa: sem fonte específica (NÃO VERIFICADO) — manter ventilação.
11. **Alertas.** Não usar em elastano nem em tecido texturizado [1]; não passar do alvo de temperatura [1]; puff sempre por último e uma vez só [2]; teflon permitido no silicone, mas não em transfer comum [3].
12. **Fontes.** [1] https://cdn.shopify.com/s/files/1/1373/9767/files/PVC_SILICONE_HEAT_TRANSFER_LABEL_APPLICATION_GUIDE.pdf — guia de aplicação de etiqueta de PVC/silicone (fabricante de etiquetas) · [2] https://uscutter.com/content/PDFs/Siser-heat-transfer-vinyl-instructions-2024.pdf — Siser, Brick 600 e Easy Puff · [3] https://connect.grimco.com/hubfs/Knowledge%20Base/Grimco%20DTF%20Technical%20Guide.pdf — Grimco, regra do teflon · [4] https://www.iso.org/standard/75934.html — ISO 6330:2021 · [5] https://www.epiloglaser.com/how-it-works/faq/laser-machine-unsafe-materials — Epilog, PVC proibido no laser · internas: [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [V360] `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Cadastro de Personalização - Vision360/Cadastro - Técnicas - Tipos - Personalização.xlsx.txt`

## 6. Impressão digital

### D01 — UV digital mesa plana
*Família:* Impressão digital · *Código no Gifts/Fast/Bitrix:* Gifts `UV_DIGITAL` plano (`UVDIG-PL-02`, `UVDIG-MCN-01`); lista do dono "Digital UV Plano"; O.S. "Digital UV"; Vision360 `DU` (correspondência provável, NÃO VERIFICADO); sem SPA no Bitrix · *Também chamada:* UV LED, impressão UV direta, "Digital UV" (gravadoras), flatbed UV

1. **O que é.** Jato de tinta que imprime direto na peça deitada na mesa; a tinta é curada na hora por lâmpada UV (hoje quase sempre LED). Dá foto, degradê e branco por baixo em uma passada de máquina, sem tela nem clichê.
2. **Onde a Promo faz.** NÃO VERIFICADO interno / **Externa comprovada** — Gifts ativo e muito usado (UV_DIGITAL em 43 modelos) [GF]; lista do dono "Digital UV Plano" [GE]; **não há SPA/estúdio de UV digital no Bitrix** [BX]; externa em Central, Marques, Techy, LTP [GR]. Fontes: `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md` §2.2; `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/analise_consolidada_gravacoes.md`.
3. **Materiais.** Compatíveis: PET tratado, PC, PVC, acrílico, vidro, metal, couro sintético, madeira/bambu, papel (vidro, acrílico, PET não tratado e metais pedem primer) [2][5]. Incompatíveis: **PP e PE** (falham mesmo com primer no teste Mimaki), silicone, cobre/latão com primer Roland [2][5]; porcelana não recebe UV digital (regra do dono) [MG]. Cor do produto muda o resultado: sim — em peça escura ou transparente precisa branco por baixo.
4. **Arte.** Bitmap ou vetor; cores ilimitadas (CMYK); degradê sim; converter RGB→CMYK [AR]; traço e texto mínimos: a medir no Fast; branco por baixo em peça escura/transparente; verniz (Cl) opcional para brilho ou relevo.
5. **Equipamento e insumos.** Impressora UV de mesa (ex.: Mimaki UJF, Roland VersaUV LEF) · tinta UV rígida (Mimaki LH-100) ou flexível (LUS-120/150) + branco + verniz + primer (Mimaki PR-100/PR-200, Roland primer) [1][3] · sem tela/clichê · gabarito (jig) de MDF/acrílico cortado para posicionar várias peças.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Resolução | dpi | 600 / 900 / 1200 / 1800 (Mimaki UJF-7151 plusII) | [1] |
| Modo / passadas da cor | passadas | a medir no Fast; tinta não cura se a velocidade passar do modo "draft" | [1] |
| Passadas da camada de primer | passadas | ≥ 24 (UJF-3042FX) / ≥ 8 (série JFX) | [2] |
| Camadas disponíveis | — | C, M, Y, K, Lc, Lm, W (branco), Cl (verniz), primer | [1] |
| Ordem das camadas | — | primer → branco → cor (exemplo Mimaki); em transparente impresso pelo verso usar branco como base; sanduíche C-W-C: a medir no Fast | [2][5] |
| Densidade do primer | % | 30 % (UJF-3042) / 40 % (JFX); abaixo perde adesão, acima trinca | [2] |
| Intensidade UV na camada de primer | % | 120 % (UJF-3042FX) / 100 % (JFX) | [2] |
| Intensidade UV na cor | % | a medir no Fast | — |
| Altura máxima da peça | mm | 153 (UJF-7151 plusII); 100 (Roland LEF2-200) | [1][4] |
| Desnível máximo dentro da área impressa | mm | ≤ 2 (acima disso a qualidade cai na parte baixa) | [4] |
| Distância cabeçote–peça (gap) | mm | a medir no Fast (o menor que não raspe) | — |
| Temperatura da mesa | °C | não se aplica (mesa a vácuo, sem aquecimento) — confirmar no manual da máquina | — |
| Elasticidade da tinta após cura | % | LUS-120: 170 %; LUS-150: 150 %; LUS-200: 200 %; LH-100: rígida (resistente a risco e química) | [3] |
| Perfil ICC / perfil de mídia | — | um perfil por material; usar o perfil da mídia certa | [8] |
| Área de impressão | mm | 710 × 510 (UJF-7151 plusII) | [1] |
| Assentamento antes de embalar/acabar | h | ≥ 12 (cura total da tinta UV antes de acabamento) | [8] |
| Texto mínimo | pt | a medir no Fast | — |

7. **Preparo do produto.** Desengordurar com álcool isopropílico e secar [6]; não tocar a área com a mão (gordura e suor tiram adesão) [5]; primer na máquina (camada própria) ou manual em vidro, metal, acrílico [2][5].
8. **Testes de qualidade e defeitos.** Quadriculado ISO 2409 com fita: espaçamento 1 mm (camada ≤ 60 µm em rígido), 2 mm (61–120 µm), 3 mm (121–250 µm); método não vale acima de 250 µm (verniz em relevo) [7] → aprovado quando a tinta sai só no risco do corte [6]. Fricção com álcool isopropílico, lava-louças e abrasão: nº de ciclos a medir no Fast. Defeitos: falha de bico (risca), "banding", névoa de tinta em peça alta/desnivelada, tinta descascando (sem primer), trinca (primer em excesso ou tinta rígida dobrada), cor fora do perfil.
9. **Tempos e perda.** Setup e tempo por peça: a medir no Fast. Perda: a medir no Fast.
10. **Segurança e ambiente.** Tinta/primer UV não curados: sensibilizante de pele categoria 1A (H317), irritam pele/olhos/vias aéreas (H315, H319, H335), suspeito para fertilidade (H361) e dano a órgãos por exposição repetida (H372) → luvas nitrílicas, óculos com protetor facial, exaustão local [9]. Lâmpada de mercúrio gera ozônio (exaustão); LED não gera ozônio mas o UV-A ainda queima olho e pele — não olhar a luz [10]. Estopa e tinta não curada: curar ao sol/UV antes do descarte; muito tóxico para vida aquática (H410) [9].
11. **Alertas.** PP/PE/silicone: não vender UV sem teste de adesão aprovado [2]. Superfície espelhada com primer reflete UV e entope bicos [5]. Peça curva/abaulada com mais de 2 mm de desnível borra [4]. Tinta rígida trinca em dobra/corte; peça flexível pede tinta flexível [3][8]. Amarelamento do verniz e desbotamento externo: a medir (envelhecimento xenônio ISO 4892-2/ASTM G155, sem dado de fabricante coletado). Dados variáveis: gravadora cobra +50 % [GR].
12. **Fontes.** [1] https://mimaki.com/product/inkjet/i-flat/ujf-7151plusii/specification.html — Mimaki UJF-7151 plusII, especificações · [2] https://brasil.mimaki.com/archives/034/Note_IJ_Primer_D202302_V1.0.pdf — Mimaki, notas de uso do primer PR-100 · [3] https://indonesia.mimaki.com/archives/002/201901/DB20273-10_JFX500-2131_EN_1.pdf — Mimaki JFX500, tintas LH-100/LUS · [4] https://downloadcenter.rolanddg.com/contents/manuals/LEF2-200_USE_EN.pdf — manual Roland VersaUV LEF2-200 · [5] https://downloadcenter.rolanddg.com/contents/manuals/UV-Guide_USE_EN/vua1657178372212.html — Roland, impressão com primer · [6] https://www.rolanddga.com/blog/how-to-test-uv-ink-adhesion — Roland DGA, teste de adesão UV · [7] https://cdn.standards.iteh.ai/samples/76041/7576c7ae546c437dafe5ede5f518aa7c/ISO-2409-2020.pdf — ISO 2409:2020 (amostra) · [8] https://graphics.averydennison.com/content/dam/averydennison/graphics/ap/en/Instructional-Bulletins/ib-4.14-introduction-to-digitally-printed-graphics-ap-en.pdf — Avery Dennison IB 4.14 · [9] https://mimaki.com/archives/013/037-O050453_PR-100_US.Ver.6.1.pdf — FISPQ (SDS) Mimaki PR-100 · [10] https://printweek.com/content/features/today-s-speedy-curing-tech-demands-careful-operation e https://www.hse.gov.uk/PUBNS/guidance/p7.pdf — riscos de cura UV, ozônio (lidos via resumo de busca) · internas: [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`; [GE] `~/Acervo-IA/conversas/gemini/Ti02/2026-01/2026-01-04_separar-por-silk-textil-fiber-laser-decalque-aplicacao-e-queima-decalq_ec18f41ed64b.md`; [AR] `~/Acervo-IA/projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-artes-pdf_3a7ae245.md`; [BX]; [GR]

### D02 — UV digital cilíndrica/rotativa 360°
*Família:* Impressão digital · *Código no Gifts/Fast/Bitrix:* Gifts `UV_DIGITAL` rotativo 360° (`UVDIG-CIL-03` / `UVDIG-CIL-04`, com e sem verniz); lista do dono "Digital UV Rotativo"; Vision360 `DUR` (correspondência provável, NÃO VERIFICADO); sem SPA no Bitrix · *Também chamada:* UV 360°, UV cilíndrico, rotativo, "Digital 360°" (gravadoras), Kebab (acessório Mimaki)

1. **O que é.** A mesma impressão UV da D01, mas a peça cilíndrica gira num acessório (rolos ou eixo) embaixo do cabeçote. Imprime a volta inteira sem emenda visível quando bem ajustada.
2. **Onde a Promo faz.** NÃO VERIFICADO interno / **Externa comprovada** — Gifts ativo (variantes `UVDIG-CIL-03/04`) [GF]; lista do dono "Digital UV Rotativo" [GE]; sem SPA de UV no Bitrix [BX]; gravadoras com "Digital UV 360°", com verniz, uma exige +5 % de peças (mín. 10) [GR]. Fontes: `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md` §2.2; `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/analise_ltp_personalizacao.md`.
3. **Materiais.** Compatíveis: garrafa/squeeze de metal, vidro, copo acrílico/PET, caneta e tubo plástico rígido (vidro e metal com primer) [3]. Incompatíveis: PP/PE sem teste aprovado, silicone [3]; porcelana (regra do dono) [MG]; peça com alça ou relevo que impeça o giro [1]. Cor do produto muda o resultado: sim — branco por baixo em peça escura/inox/vidro.
4. **Arte.** Bitmap ou vetor; CMYK + branco + verniz; degradê sim; largura da arte = perímetro (π × diâmetro) — o software Mimaki calcula a partir do diâmetro [1]; prever sobreposição/fuga na emenda: a medir no Fast; traço e texto mínimos: a medir no Fast.
5. **Equipamento e insumos.** Impressora UV de mesa + acessório rotativo (Mimaki Kebab MkII por rolos; Kebab HS por eixo, aceita cônico) [1][2] · tintas como D01 (flexível ajuda em squeeze) · adaptadores/cones para cada diâmetro.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Diâmetro aceito (rolos, Kebab MkII) | mm | 10 – 110 | [1] |
| Comprimento aceito (rolos) | mm | 30 – 300 (MkII) / 30 – 600 (MkII L) | [1] |
| Ovalização máxima da peça | mm | < 0,5 (precisão não garantida) | [1] |
| Peso máximo da peça (rolos) | kg | < 1,5 (diâmetro pequeno) / < 2 (diâmetro grande) | [1] |
| Diâmetro aceito (eixo, Kebab HS) | mm | 50 – 100 | [2] |
| Conicidade máxima (eixo) | ° | 7,5 (reduz quando o diâmetro maior ≥ 86 mm) | [2] |
| Comprimento / peso (eixo) | mm / kg | 30 – 280 / ≤ 3 | [2] |
| Largura imprimível na direção da cabeça | mm | < 300 (MkII) / < 600 (MkII L) | [1] |
| Rotação | ° | acima de ±360 | [1][2] |
| Velocidade de rotação | — | não informada pelo fabricante; a medir no Fast | — |
| Resolução / passadas | dpi / passadas | como D01 (máquina-base) | ver D01 |
| Camadas | — | CMYK + W + verniz; com/sem verniz são variantes no Gifts | [GF] |
| Primer (vidro, metal) | % / passadas | como D01 | ver D01 |
| Sobreposição na emenda | mm | a medir no Fast | — |
| Assentamento antes de embalar | h | ≥ 12 | [4] |

7. **Preparo do produto.** Desengordurar com álcool isopropílico; peça à temperatura ambiente e seca (condensação em garrafa gelada tira adesão); primer em vidro e metal; conferir ovalização e rebarba de molde [1][3].
8. **Testes de qualidade e defeitos.** Quadriculado ISO 2409 com fita (ver D01); fricção com álcool isopropílico e lava-louças: nº de ciclos a medir no Fast. Defeitos: emenda aberta ou sobreposta, arte esticada (diâmetro errado no software), escorregamento no rolo (faixa borrada), desfoque nas pontas de peça cônica, descascamento em inox/vidro sem primer.
9. **Tempos e perda.** Setup e tempo por peça: a medir no Fast. Perda: uma gravadora exige +5 % de peças, mínimo 10 [GR] — perda interna a medir no Fast.
10. **Segurança e ambiente.** Igual D01: tinta UV não curada é sensibilizante de pele (luvas nitrílicas, óculos, exaustão) [3]; UV-A do LED queima olho/pele.
11. **Alertas.** Peça cônica no rolo = emenda torta: usar eixo (cônico até 7,5°) [2]. Alça, tampa ou anel de silicone impedem o giro [1]. Squeeze que amassa pede tinta flexível. Verniz pode amarelar com o tempo: a medir. Dados variáveis: +50 % na gravadora [GR].
12. **Fontes.** [1] https://mimaki.com/product/inkjet/i-option/kebab-mkII-series/specification.html — Mimaki Kebab MkII, especificações (e folheto https://mimaki.com/archives/002/202206/DB20292-04_KebabMkII_EN.pdf) · [2] https://mimaki.com/product/inkjet/i-option/kebab-hs/specification.html — Mimaki Kebab HS · [3] https://brasil.mimaki.com/archives/034/Note_IJ_Primer_D202302_V1.0.pdf — Mimaki, primer PR-100; https://mimaki.com/archives/013/037-O050453_PR-100_US.Ver.6.1.pdf — FISPQ PR-100 · [4] https://graphics.averydennison.com/content/dam/averydennison/graphics/ap/en/Instructional-Bulletins/ib-4.14-introduction-to-digitally-printed-graphics-ap-en.pdf — Avery IB 4.14 · internas: [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/`; [MG]; [GE]; [BX]

### D03 — DTF UV (adesivo cristal)
*Família:* Impressão digital · *Código no Gifts/Fast/Bitrix:* Gifts `TRANSFER_DIGITAL` (DTF UV); Fast `dtf-uv` e `dtf-uv-application`; Bitrix SPA DTF UV (1778, não configurada) + Aplicação AP01–03 (1992); O.S. "(DTF) Transfer Digital UV"; Vision360 `TDU` (provável) · *Também chamada:* UV DTF, adesivo cristal, sticker UV, transfer UV, filme A/B

1. **O que é.** Impressora UV imprime branco, cor e verniz-cola num filme A; o filme A é laminado com o filme B (transferência). Corta, tira o A, aplica na peça por pressão a frio e puxa o B: fica só o desenho, sem fundo.
2. **Onde a Promo faz.** **Interna provável** + externa — SPA DTF UV e Aplicação AP01–03 [BX]; Fast `dtf-uv`/`dtf-uv-application` [FG]; lista do dono "DTF UV Impressão + Aplicação" e "DTF UV Impressão" [GE]; manual de artes (filmes A e B, sem pó) [AR]; 1 gravadora externa [GR]; Gifts TRANSFER_DIGITAL em 47 modelos [GF]. Fontes: `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`; `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`.
3. **Materiais.** Compatíveis: superfícies lisas e duras — vidro, metal, plástico rígido, capinha, caneca, garrafa [1][2]. Incompatíveis: superfície porosa, texturizada, com silicone/óleo, tecido; área de contato com bebida/alimento (fabricante do filme desaconselha) [2]. Cor do produto muda o resultado: pouco, porque leva branco por baixo; em vidro transparente o branco define a opacidade.
4. **Arte.** Bitmap ou vetor; CMYK + branco + verniz; degradê sim; contorno fechado (o que não tem tinta não transfere); margem 1 cm na folha e 1 cm entre logos [AR]; verniz com recuo (choke) pequeno [1]; texto e traço mínimos: a medir no Fast.
5. **Equipamento e insumos.** Impressora UV com branco e verniz (rolo ou mesa) · filme A (com adesivo) e filme B (transferência, PET) — base 100 % PET, larguras 30/60 cm, rolo 100 m [2] · laminadora (quente ou fria) [1][3] · espátula de feltro.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Ordem das camadas | — | branco → cor → verniz (verniz por cima vira cola) | [1] |
| Resolução branco e cor | dpi | 1440 × 720, unidirecional | [1] |
| Verniz | dpi / % | 1440 × 720, bidirecional, densidade 70 %, recuo pequeno | [1] |
| Temperatura de laminação A+B | °C | 88 (190 °F) no guia ColDesi; laminação a frio também usada — seguir a ficha do filme | [1][3] |
| Ajuste do rolo da laminadora | — | marca "0" para filme (xTool) | [3] |
| Temperatura da peça na aplicação | °C | ≥ 18 | [2] |
| Ângulo para tirar filme A e B | ° | 180, puxada lisa | [1] |
| Assentamento antes de lavar/testar adesão | h | 24 | [1] |
| Margem na folha / entre logos | cm | 1 / 1 | [AR] |
| Pressão de aplicação | — | espátula do centro para fora até não ter bolha; valor numérico a medir no Fast | [1] |
| Texto mínimo | pt | a medir no Fast | — |

7. **Preparo do produto.** Limpar com lenço de álcool isopropílico e deixar secar [2]; peça em temperatura ambiente, sem condensação [2]; superfície lisa e sem silicone.
8. **Testes de qualidade e defeitos.** Após 24 h [1]: quadriculado ISO 2409 com fita (ver D01) e unha/raspagem → aprovado sem descolar borda; lava-louças: fabricante não garante — lavar à mão ou ciclo frio, testar várias vezes antes de prometer [2]. Defeitos: bolha de ar, borda levantando, partes finas que não soltam do A, verniz fora da arte (borda "vidro"), adesivo amarelando, desenho rasgando ao tirar o B.
9. **Tempos e perda.** Setup e tempo por peça (impressão e aplicação): a medir no Fast. Perda: a medir no Fast.
10. **Segurança e ambiente.** Tinta UV não curada é sensibilizante de pele — luvas nitrílicas, óculos, exaustão (ver D01); laminadora quente: risco de queimadura; descarte de liner e filme B como resíduo plástico.
11. **Alertas.** Não é gravação: é adesivo — resistência a risco e lava-louças menor que UV direto ou laser. Não aplicar onde a boca encosta nem em área de bebida/alimento [2]. Peça curva demais ou com textura faz bolha. Gravadora externa e o Fast: conferir qual filme A/B (marcas diferentes não combinam entre si — a medir). Não confundir com DTF têxtil (C11), que usa pó e calor.
12. **Fontes.** [1] https://shop.coldesi.com/blogs/news/uv-dtf-help — ColDesi, instruções filme A e B · [2] https://cdn.druck.at/sites/default/files/2025-10/UV-DTF%20Film_1.pdf — InkTec, ficha do filme UV DTF · [3] https://support.xtool.com/article/3372 — xTool, guia filme A/B e laminadora · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`; [GE]; [AR] `~/Acervo-IA/projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-artes-pdf_3a7ae245.md`; [GR]; [GF]

### D04 — DTG (direto no tecido)
*Família:* Impressão digital · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* DTG, direct-to-garment, impressão digital direta em camiseta

1. **O que é.** Impressora jato de tinta têxtil (tinta pigmentada base água) imprime direto na peça de roupa presa num berço. Em tecido escuro leva pré-tratamento e branco por baixo; depois cura na prensa ou túnel.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna).
3. **Materiais.** Compatíveis: algodão 100 % (melhor), misto com algodão; poliéster só com pré-tratamento e firmware próprios [3]. Incompatíveis: poliéster hidrorrepelente (tinta é base água) [3]; nylon, tecido impermeabilizado: a medir. Cor do produto muda o resultado: sim — escuro exige pré-tratamento + branco.
4. **Arte.** Bitmap (foto) ou vetor; cores ilimitadas; degradê sim; arte em PNG com fundo transparente; traço e texto mínimos: a medir no Fast; branco por baixo em tecido escuro (ajuste de máscara/realce) [3].
5. **Equipamento e insumos.** Impressora DTG (Brother GTX, Epson SureColor F-série, Kornit) · tinta pigmentada base água CMYK + branco · pré-tratamento (líquido) e pulverizador/máquina de pré-tratamento · prensa térmica e/ou túnel de cura · berços (platens) por tamanho.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Fixação do pré-tratamento (prensa, Brother) | °C / s | 180 / 35; tecido fino: 27–30 s, sem baixar a temperatura | [1] |
| Fixação do pré-tratamento (prensa, Epson) | °C / s / N/cm² | 170 / 45 / 4,2 (até A4); acima de A4: 45–90 s | [2] |
| Quantidade de pré-tratamento (poliéster escuro, Brother) | g / área | 22 g em 35,6 × 40,6 cm (14 × 16 pol, ≈ 0,015 g/cm²), diluído 1:1 em água destilada, 2 demãos | [3] |
| Secagem do pré-trat. em poliéster | °C / bar / s | 110 / 3,2 (47 psi) / 35 | [3] |
| Cura da tinta — prensa (algodão) | °C / s | 180 / 35, com papel-manteiga | [1] |
| Cura da tinta — túnel | °C / min | 160 / 3–4 (camiseta adulto G: 3 min 30 s) | [1] |
| Cura da tinta — forno fechado | min | 5 | [1] |
| Cura da tinta — poliéster | °C / bar / s | 110 / 3,2 / 60 | [3] |
| Repassar peça úmida antes de imprimir | s | 10–25 na prensa | [2] |
| Lavagem doméstica (ISO 6330) | ciclos | a medir no Fast | — |
| Perfil ICC | — | a medir no Fast | — |

7. **Preparo do produto.** Tirar fiapos (rolo/prensa); pré-tratar só a área da arte; fixar na prensa; peça guardada em local úmido: prensar 10–25 s antes de imprimir [2].
8. **Testes de qualidade e defeitos.** Lavagem ISO 6330 (lavagem doméstica) → aprovado sem desbotar nem rachar no nº de ciclos definido pelo cliente (a medir); fricção seca/úmida: a medir. Defeitos: mancha/aro de pré-tratamento, branco sem cobertura, tinta saindo na lavagem (cura curta), amarelado/queimado (calor alto em tecido fino), fibrilação (pelinhos brancos) em algodão escuro.
9. **Tempos e perda.** Setup e tempo por peça: a medir no Fast (técnica não usada hoje). Perda: a medir.
10. **Segurança e ambiente.** Pré-tratamento e tinta: ler a FISPQ do fabricante (luvas, óculos, névoa do pulverizador com exaustão); prensa e túnel: queimadura. Valores de exposição: não coletados.
11. **Alertas.** Peça escura sem pré-tratamento = branco fraco e lava fácil. Poliéster pede pré-tratamento, firmware e temperatura próprios [3]; tecido hidrorrepelente não [3]. Migração de corante em poliéster colorido: a medir. Pedido pequeno com foto é o ponto forte; pedido grande de 1–2 cores costuma ir para serigrafia (S05).
12. **Fontes.** [1] https://www.brother-usa.com/VirData/Content/en-US/GarmentPrinters/GT3_Cookbook/03_cureit.html — Brother, cookbook de cura GT3/GTX · [2] https://files.support.epson.com/docid/cpd5/cpd54917/source/pro_graphics/source/printing_computer/reference/fixing_pretreat_solution.html — Epson, fixação do pré-tratamento · [3] https://www.printwearandpromotion.co.uk/printing-on-dark-polyester-with-the-brother-gtx-series-printers/ — Brother GTX em poliéster escuro · norma citada sem dado numérico: ISO 6330 (lavagem doméstica de têxteis) · internas: nenhuma

### D05 — Impressão digital eco-solvente/solvente/látex + recorte
*Família:* Impressão digital · *Código no Gifts/Fast/Bitrix:* Fast `cut-media`; Bitrix Corte Mídia CM01–03 (SPA 1974) e Aplicação AP01–03 (1992) · *Também chamada:* plotagem, impressão de mídia, print & cut, impressora-recortadora, adesivo impresso, banner, lona

1. **O que é.** Impressora de rolo (eco-solvente, solvente, látex ou UV) imprime em vinil, lona, papel ou filme; a plotter de recorte corta o contorno pelas marcas de registro. Gera adesivos, etiquetas e peças planas para aplicar no produto.
2. **Onde a Promo faz.** NÃO VERIFICADO — existe Corte Mídia CM01–03 no Bitrix [BX] e técnica `cut-media` no Fast [FG], mas nenhuma fonte diz se há impressora de rolo. Fontes: `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`.
3. **Materiais.** Compatíveis: vinil calandrado e fundido (cast), lona, papel, filme transparente, filme termocolante imprimível (C10). Incompatíveis: mídia não feita para a tinta (eco-solvente precisa de mídia vinílica; látex usa perfil certificado) [1]. Cor do produto muda o resultado: a mídia é branca/transparente; em transparente sem branco a cor fica translúcida.
4. **Arte.** Bitmap ou vetor; CMYK; degradê sim; linha de corte vetorial em camada própria (cor de recorte); sangria (bleed) e texto mínimo: a medir no Fast; deixar borda sem tinta onde a tinta for rígida (UV) para não trincar no corte [1].
5. **Equipamento e insumos.** Impressora de rolo (eco-solvente/solvente, HP Latex, UV) · plotter de recorte com leitor de marcas (ex.: Roland GS2-24) ou impressora-recortadora · vinil, laminado de proteção (overlaminate), fita de transferência (ex.: ORATAPE HT55 papel / MT95 transparente) [2] · laminadora a frio.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Degasagem do solvente antes de laminar/cortar/aplicar | h | ≥ 24 (aplicação plana); ≥ 72 (veículo/conformar); 96 normal em cores escuras e pretos chapados | [1] |
| Ambiente de secagem | °C / % UR | 22 / 50 | [1] |
| Cura da tinta UV antes de acabamento | h | ≥ 12 | [1] |
| Temperatura de cura do látex (PVC) | °C | 106 – 116 (velocidade padrão) | [1] |
| Limite de tinta (látex, filme cast) | % | 90 – 120; 90 – 100 se for conformar | [1] |
| Perfil ICC / perfil de mídia | — | perfil certificado da mídia; não mexer no limite de tinta do perfil | [1] |
| Força de corte | gf | faixa da máquina 30 – 500 (passo 10); padrão 50; exemplo 250 gf a 20 cm/s | [3] |
| Offset da lâmina | mm | 0,25 (exemplo) | [3] |
| Extensão da lâmina | mm | espessura do vinil + metade do liner (0 – 2,5) | [3] |
| Sangria (bleed) além da linha de corte | mm | a medir no Fast | — |
| Texto mínimo recortável | mm | a medir no Fast | — |

7. **Preparo do produto.** Mídia aclimatada; depois de imprimir, abrir o rolo e deixar degasar [1]; laminar só quando não houver cheiro de solvente nem filme mole/pegajoso [1]; produto que recebe o adesivo: limpo, seco, tinta curada [2].
8. **Testes de qualidade e defeitos.** Fricção com álcool isopropílico e unha: a medir; quadriculado não se aplica ao vinil (testar descolamento/peel). Defeitos: laminado com bolha ou "prateado" (solvente preso), borda enrolando (cortou com tinta úmida) [1], látex que "remolha" (cura baixa) [1], corte fora do registro, corte passando o liner (força alta), letra pequena arrancando no descarte (weeding).
9. **Tempos e perda.** Setup e tempo por peça: a medir no Fast. Perda: a medir no Fast.
10. **Segurança e ambiente.** Eco-solvente e solvente liberam COV na impressão e na degasagem: ventilação/exaustão, sem chama; ler a FISPQ da tinta (valores não coletados). Látex: calor no secador. Lâmina de corte: luva anticorte na troca. Sobras de vinil/liner: resíduo plástico.
11. **Alertas.** Laminar antes de degasar é o erro nº 1 [1]. Vinil calandrado não é para superfície curva; usar fundido (cast) [2]. Tinta UV rígida trinca no corte [1]. Fronteira com R02 (produto adesivo) e C10 (print & cut termocolante).
12. **Fontes.** [1] https://graphics.averydennison.com/content/dam/averydennison/graphics/ap/en/Instructional-Bulletins/ib-4.14-introduction-to-digitally-printed-graphics-ap-en.pdf — Avery Dennison IB 4.14, impressão digital (solvente, UV, látex) · [2] https://www.orafol.com/products/americas/en/technical-data-sheet/oracal-651-intermediate-cal-id3542-technical-data-sheet-americas-en.pdf — ORACAL 651, ficha técnica · [3] https://downloadcenter.rolanddg.com/contents/manuals/GS2-24_USE_EN.pdf — manual Roland GS2-24 · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`

## 7. Têxtil e aviamentos

### X01 — Bordado computadorizado direto (inclui 3D/puff)
*Família:* Têxtil e aviamentos · *Código no Gifts/Fast/Bitrix:* Gifts `BORDADO` variante Direto (`BORDADO_DIRETO`); Vision360 `BR`; O.S. do Design "Bordado"; SPOT `EDB1/2` → Bordado; Fast e Bitrix: — · *Também chamada:* bordado eletrônico, bordado na peça, bordado 3D, bordado alto-relevo, puff embroidery

1. **O que é.** A máquina costura o logo direto na peça com linha de bordar, ponto a ponto, seguindo um arquivo de pontos (a "matriz", ex. .DST). O 3D/puff bordado por cima de uma espuma que fica presa sob o cetim e dá relevo.
2. **Onde a Promo faz.** Externa — Gifts BORDADO com variantes Direto, Patch termocolante e Patch HD, usado em 18 modelos de categoria [GF]; O.S. "Bordado" [DS]; não há SPA/estúdio de bordado no Bitrix [BX]; anexo FTPT: "em geral fabricado/externo". O Gifts cobra por "área + pontos" e tem "faixas de pontos do bordado (4)" (`C_personalizacao.md` linhas 57 e 183).
3. **Materiais.** Compatíveis: algodão, poliéster, brim, sarja, piquê, moletom, boné, toalha, mochila e bolsa de tecido, feltro · Incompatíveis: tecido muito fino e transparente sem entretela adequada, peça rígida que não entra no bastidor, couro fino sem teste · Cor do produto muda o resultado: sim — linha clara sobre tecido escuro pode precisar de underlay mais denso; puff tem de usar espuma da mesma cor da linha.
4. **Arte.** Vetor ou bitmap limpo; a matriz é feita por digitalizador (não sai direto do vetor) · nº de cores = nº de cones de linha, limitado pelo nº de agulhas da máquina (9/12/15 [9]) · degradê: não (só simulado com mistura de pontos) · traço mínimo: coluna de cetim ≥ 0,8 mm [7] · texto mínimo: 5 mm com minúsculas, 3,8 mm só maiúsculas [7]; outra fonte pede minúscula ≥ 6,35 mm [8] · cor de base: não usa branco por baixo; usa underlay (ponto de base).
5. **Equipamento e insumos.** máquina de bordar multiagulha, de 1 ou várias cabeças (ex.: Tajima TMAR-KC, 2/4/6/8 cabeças, 9/12/15 agulhas [9]) · linha de bordar nº 40 (rayon ou poliéster) e linha de bobina · matriz digitalizada (Wilcom, Pulse, Hatch) · bastidor plano, bastidor de boné (cap frame) e entretela; espuma para puff [1].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Linha (tipo e espessura) | nº | nº 40 rayon ou poliéster (padrão) | [1][2] |
| Agulha para linha nº 40 | nº (NM/Singer) | 75/11 usual; 65/9 a 75/11 | [1][2] |
| Densidade média (linha nº 40) | escala do software | 4,0 (Classic Rayon 40) | [2] |
| Espaçamento do enchimento (tatami) | mm entre carreiras | 0,38 | [4] |
| Comprimento do ponto de enchimento | mm | 4 | [4] |
| Largura máx. de coluna de cetim | mm | ~10 recomendado; 12 às vezes; até 15 com risco de enganchar | [4] |
| Largura mín. de coluna de cetim | mm | 0,8 | [7] |
| Texto mínimo (caixa alta e baixa) | mm de altura | 5 (outra fonte: 6,35) | [7][8] |
| Texto mínimo (só maiúsculas) | mm de altura | 3,8 | [7] |
| Compensação de puxada (pull comp) | mm | 0,2 padrão; 0,4 comum em cetim/objeto grande; maior em malha | [5][6] |
| Malha (meia malha, piquê, lycra) | ajuste | + compensação, + underlay em zigue-zague, densidade um pouco menor | [6] |
| Contagem de pontos (área sólida) | pontos/cm² | ~310 (2.000 por pol², conversão nossa); logo real fica abaixo por ter áreas abertas | [11] |
| Consumo de linha | m por 1.000 pontos | ~5 m de linha de cima; ~3 m de bobina | [3] |
| Tensão (conferência no avesso) | proporção | ~1/3 da largura da coluna mostrando linha de bobina | [3] |
| Velocidade máx. de máquina (plano) | ppm (pontos/min) | 1.100 (Tajima multicabeças); linha Madeira roda até 1.200 | [10][1] |
| Velocidade em boné | ppm | 600–700 boné mole; 500–600 boné estruturado | [15] |
| Campo de bordado por cabeça | mm | ex.: 439 × 279 (modelo 4 cabeças; varia por modelo) | [10] |
| Altura do logo na frente do boné | mm | ~53–57 (2,10–2,25 pol) | [14] |
| Entretela tear-away (arrancar) | g/m² | 55–60 | [12] |
| Entretela cut-away (cortar) leve | g/m² | 50 | [12] |
| Camadas de entretela | nº | máx. 3; acima disso trocar por mais pesada | [1] |
| Espessura da espuma (puff) | mm | 2 (texto pequeno) / 3 (médio, padrão em boné) / 6 (peças grandes) | [18] |
| Largura de coluna no puff | mm | 5–12,5 | [17] |
| Espaço mínimo entre elementos no puff | mm | 1,27 | [17] |
| Tempo de máquina por peça | min | ≈ nº de pontos ÷ ppm efetivo + trocas de cor e cortes; ppm efetivo a medir no Fast | — |

7. **Preparo do produto.** Escolher a entretela pelo tecido: cut-away em malha e tecido que estica; tear-away em tecido plano estável [13]; hidrossolúvel (wash-away) por cima em toalha e felpudo [1]. Bastidor firme sem esticar a malha. Marcar o centro do logo. Boné: abrir o boné no bastidor de boné e bordar de baixo para cima e do centro para fora [14].
8. **Testes de qualidade e defeitos.** Lavagem doméstica ISO 6330:2021 [21] → sem desfiar, sem franzir, sem soltar ponto (nº de ciclos a combinar com o cliente — a medir no Fast); solidez à fricção ISO 105-X12:2016 [22] e à lavagem ISO 105-C06 (norma paga) → nota da escala de cinza a definir; resistência a cloro: Isacord declara firmeza a cloro [19]; Polyneon aceita até 20 g/l de cloro ativo [20]. Defeitos: franzido, folga entre contorno e enchimento (falta de compensação), linha de bobina aparecendo em cima, ponto solto, quebra de linha/agulha, tecido furado por densidade alta, espuma aparecendo no puff, logo torto no boné.
9. **Tempos e perda.** Setup (digitalização da matriz, troca de linhas, bastidor) e tempo por peça: a medir no Fast. Perda típica: a medir no Fast (sem fonte).
10. **Segurança e ambiente.** Agulha e barra de agulha em alta velocidade: não colocar a mão no campo com a máquina armada; usar as proteções da máquina. Ruído de máquina multicabeças: a medir no Fast (dB). Tesoura e corte de linha. Sobra de entretela e espuma: resíduo sólido comum.
11. **Alertas.** Nº de cores ≠ nº de linhas: o mesmo tom pode exigir 2 cones (ex.: cor em cima de cor) e a máquina tem limite de agulhas. Tecido fino franze: pede cut-away e densidade menor. Malha estica: não esticar no bastidor e aumentar compensação [6]. Boné tem campo curvo (270° teóricos, útil menor [16]) e área pequena; logo largo de peito não cabe sem refazer a matriz. Área máxima é a do bastidor/campo da máquina [10]. Matriz não é escalável livremente: aumentar ou reduzir mais que pouco pede nova digitalização.
12. **Fontes.** [1] https://www.madeira.co.uk/new-to-embroidery/ — Madeira UK, guia de iniciante (agulha 75, 1.200 ppm, 3 camadas, espuma 3D, Polyneon até 95 °C) · [2] https://madeirausa.com/classicrayoninfo.aspx — Madeira USA Classic Rayon 40 (lido via resumo de busca) · [3] https://www.madeirausa.com/education/digitizing-density-guide.aspx — Madeira USA, guia de densidade (consumo de linha, tensão) · [4] https://wilcom.com/resources/blog/embroidery-stitch-techniques — Wilcom, técnicas de ponto · [5] https://softwarehelp.bernina.com/en/MainHelp/PART_Digitizing/quality/quality-8.htm — Bernina/Wilcom, compensação (via resumo de busca) · [6] https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Digitizing/properties/properties-9.htm — Wilcom Auto Fabrics (via resumo de busca) · [7] http://www.piworld.com/embroidery-digitizing-tips-on-creating-designs-with-letters/ — letras em bordado · [8] https://help.fourthwall.com/create-and-sell-products/best-practices/embroidery-best-practices — boas práticas (via resumo de busca) · [9] https://www.tajima.com/product/tmar-vc/ — Tajima TMAR-KC (via resumo de busca) · [10] https://issuu.com/ajssalesteam/docs/ajs_multi_head_machines_product_guide — guia de distribuidor Tajima (via resumo de busca) · [11] https://www.blankstyle.com/embroidery-stitch-estimator.pdf — estimador de pontos (via resumo de busca) · [12] https://www.echidnasewing.com.au/page/online-education/stabilizer-guide/ — guia de entretelas (via resumo de busca) · [13] https://support.oesd.com/article/30-machine-embroidery-stabilizer-basics — OESD, entretelas (via resumo de busca) · [14] https://www.bernina.com/bernina/media/Media-Library-BERNINA-International/Kreativwelt/Stickprojekte/JEI-E-16-Cap-Embroidery.pdf — Bernina, bordado em boné (via resumo de busca) · [15] https://support.ricoma.com/hc/en-us/articles/12609351251603-Why-Do-My-Needles-Keep-Breaking-When-I-Embroider-on-Caps — Ricoma, velocidade em boné (via resumo de busca) · [16] https://melco.com/cap-embroidery-with-melco-embroidery-machines/ — Melco, campo de boné (via resumo de busca) · [17] https://www.printful.com/glossary/3d-puff-embroidery — puff (via resumo de busca) · [18] https://www.magnetichoop.com/blogs/news/master-puffy-letter-embroidery-foam-techniques-digitizing-secrets-professional-results — espessura de espuma (blog, via resumo de busca) · [19] https://support.oesd.com/article/51-facts-about-isacord-embroidery-thread — Isacord (via resumo de busca) · [20] https://shop.madeira.co.uk/polyneon-60-1500m-blue_924-1829-060-150.htm — Polyneon, cloro (via resumo de busca) · [21] https://www.iso.org/standard/75934.html — ISO 6330:2021 · [22] https://www.iso.org/standard/65207.html — ISO 105-X12:2016 · internas: [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md` §2.2 e linhas 57, 183, 205, 433; [DS] `~/projetos/Promo_Design_V2/src/features/service-orders/types.ts:76-94`; [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; anexo FTPT `~/projetos/_tmp/claude/manual/capitulos/anexo-FICHA-TECNICA-DESIGN-FAST.md` linha 70

### X02 — Patch bordado e patch HD
*Família:* Têxtil e aviamentos · *Código no Gifts/Fast/Bitrix:* Gifts `BORDADO` variantes Patch (Termocolante) (`BORDADO_TERMOCOLANTE`) e Patch HD; Vision360 `BRT` (Bordado Termocolante – Patch) e `BRTA` (Bordado Termocolante Alta Definição – Patch) · *Também chamada:* emblema bordado, bordado termocolante, patch de sarja (twill), patch sublimado, patch impresso, patch HD

1. **O que é.** O logo é bordado à parte sobre sarja (twill) ou feltro, recortado e acabado na borda; depois é costurado, termocolado ou preso com velcro na peça. "HD" no mercado costuma ser patch sublimado/impresso (detalhe de foto) ou bordado com linha fina; o que o Gifts chama de "Patch HD" é NÃO VERIFICADO.
2. **Onde a Promo faz.** Externa — Gifts BORDADO variantes Patch termocolante e Patch HD [GF]; Vision360 `BRT`/`BRTA` com regra de cálculo "???" [V360][GF]; sem SPA de bordado no Bitrix [BX]; anexo FTPT "em geral fabricado/externo". A aplicação termocolante poderia usar as prensas PRT-01–11, mas isso é NÃO VERIFICADO.
3. **Materiais.** Compatíveis (para aplicar o patch): algodão, poliéster, brim, boné, mochila, jaqueta · Incompatíveis: tecido que não aguenta a temperatura da prensa (nylon fino, náilon de guarda-chuva, tecido com acabamento impermeável) — termocolagem não pega bem; usar costura · Cor do produto muda o resultado: não no patch; a cor da sarja e da borda escolhe-se no pedido.
4. **Arte.** Igual ao X01 para patch bordado (texto mín. 5 mm, coluna ≥ 0,8 mm) · nº de cores = nº de linhas · degradê: só no patch sublimado/HD · borda: overlock (merrow) só em forma simples (quadrado, retângulo, círculo); forma livre usa borda em cetim ou corte a laser [2] · cobertura do bordado sobre a sarja: 50 %, 75 % ou 100 % [1].
5. **Equipamento e insumos.** bordadeira (X01) · sarja/twill ou feltro · máquina de borda overlock (merrow) ou corte a laser/faca quente · filme termocolante no verso (heat seal) ou velcro · prensa térmica plana ou de boné para aplicar.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Cobertura de bordado | % da área | 50 / 75 (mais comum) / 100 | [1] |
| Tipo de borda | — | overlock (merrow) para cobertura < 100 %; cetim para 100 %; corte a laser | [2] |
| Prazo extra da borda overlock | dias | +1 a 2 | [2] |
| Aplicação termocolante — peça | °C / s | 163 °C (325 °F) por 20 s | [3] |
| Aplicação termocolante — pressão | psi | alta; 40–80 psi conforme tipo de patch | [3] |
| Aplicação em boné, prensa só com calor em cima | °C / s | 171 °C (340 °F) por 45 s, pressão forte | [3] |
| Limite de calor do filme termocolante | °C / s | evitar > 160 °C por > 30 s (risco de danificar materiais) | [4] |
| Resfriamento antes de mexer | s | ~30 | [3] |
| Tamanho mínimo e máximo do patch | mm | a confirmar com o fabricante; a medir no Fast | — |
| Demais parâmetros do bordado | — | ver X01 | X01 |

7. **Preparo do produto.** Pré-prensar a peça vazia alguns segundos para tirar umidade e rugas [3]; prender o patch com fita térmica; cobrir com folha protetora; prensar com o patch virado para a placa aquecida quando a orientação do fornecedor pedir [3]; esperar esfriar antes de puxar.
8. **Testes de qualidade e defeitos.** Lavagem ISO 6330:2021 [5] → borda não descola nem levanta (nº de ciclos a medir no Fast); tração/descolamento do patch: método e valor a medir no Fast (sem fonte); fricção ISO 105-X12 [6] para patch sublimado. Defeitos: borda levantando, cola vazando na peça (marca brilhante), sarja desfiando no corte a laser [2], patch torto, brilho de prensa na peça, cor do patch sublimado desbotando [7].
9. **Tempos e perda.** Aplicação ~20–45 s de prensa por peça + manuseio [3]; setup e perda: a medir no Fast.
10. **Segurança e ambiente.** Prensa térmica: queimadura (luva na manipulação, nunca segurar a peça sob a placa); bordado: ver X01. Corte a laser de sarja de poliéster gera fumaça: exaustão.
11. **Alertas.** Termocolagem em boné estruturado e em tecido impermeável é ponto fraco: preferir costura. Patch sublimado tem mais detalhe mas resiste menos ao desgaste que o bordado [7][8]. Velcro e costura costumam custar mais (combinar no orçamento). Não confundir "patch HD" (impresso) com "bordado em alta definição" — confirmar com o fornecedor antes de prometer ao cliente.
12. **Fontes.** [1] https://montereycompany.com/custom-patches/embroidered — cobertura 50/75/100 % (via resumo de busca) · [2] https://thestudio.com/blog/choosing-border-your-embroidered-patch — tipos de borda · [3] https://ninjapatches.com/pages/heatpress-instructions-for-garments — aplicação de patch termocolante · [4] https://www.madeira.com/fileadmin/user_upload/Downloads/HowTo/EN_Heat_Seal.pdf — Madeira Heat Seal (limite 160 °C/30 s, via resumo de busca) · [5] https://www.iso.org/standard/75934.html — ISO 6330:2021 · [6] https://www.iso.org/standard/65207.html — ISO 105-X12:2016 · [7] https://montereycompany.com/blog/sublimated-patch-vs-embroidered-patch-which-should-you-choose — sublimado × bordado (via resumo de busca) · [8] https://www.worldemblem.com/blog/fast-patch-match-embroidery-vs-sublimation-vs-leather-which-patch-type-works-best-for-your-project/ — bordado × sublimado × couro (via resumo de busca) · internas: [GF] `C_personalizacao.md` §2.2 e linha 205; [V360] `Cadastro - Técnicas - Tipos - Personalização.xlsx.txt` linhas 6–7; [BX]

### X03 — Aplique bordado
*Família:* Têxtil e aviamentos · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* aplicação de tecido bordada, appliqué, bordado com aplique, letra aplicada (camisa de time)

1. **O que é.** Um pedaço de tecido (feltro, sarja, cetim) é preso na peça pela bordadeira e a borda é coberta com cetim. Cobre área grande com poucos pontos e dá textura de tecido.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Se aparecer, seria bordado externo como X01.
3. **Materiais.** Compatíveis: moletom, camiseta, toalha, bolsa de tecido, jaqueta · Incompatíveis: peça rígida; tecido do aplique que desfia muito sem tratamento · Cor do produto muda o resultado: não; a cor vem do tecido aplicado e da linha da borda.
4. **Arte.** Vetor com formas grandes e fechadas; detalhe fino vai bordado por cima · nº de cores = tecidos + linhas · degradê: não · borda de cetim ≥ 3,0 mm (ideal 3,5–4,0 mm) [3]; ≥ 4,0 mm em tecido felpudo [4] · texto pequeno: bordar direto (X01), não aplicar.
5. **Equipamento e insumos.** bordadeira (X01) · tecido do aplique, às vezes com entretela termocolante no verso · tesoura de aplique ou tecido pré-cortado a laser · matriz com 3 etapas: linha de posição, ponto de fixação e cobertura [1].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Sequência da matriz | etapas | linha de posição → ponto de fixação → corte → cobertura | [1][3] |
| Largura do cetim de cobertura | mm | 3,5–4,0 (mín. 3,0) | [3] |
| Cobertura em tecido felpudo (fleece) | mm | ≥ 4,0 | [4] |
| Ponto de fixação (tack-down) | mm | zigue-zague ~2,0 (ponto reto simples segura mal) | [3] |
| Relação fixação × cobertura | regra | fixação nunca mais larga que a cobertura | [2] |
| Espaçamento do cetim de cobertura | mm | não mais fechado que 0,40 | [3] |
| Folga de corte do tecido rente à fixação | mm | a medir no Fast | — |
| Demais parâmetros do bordado | — | ver X01 | X01 |

7. **Preparo do produto.** Entretela como no X01. Tecido do aplique passado e sem goma; se desfiar, colar entretela termocolante no verso antes de cortar.
8. **Testes de qualidade e defeitos.** Lavagem ISO 6330:2021 [5] → borda não desfia nem solta; fricção ISO 105-X12 [6] no tecido aplicado. Defeitos: fio do tecido aparecendo para fora do cetim (corte largo ou cobertura estreita), tecido enrugado, aplique deslocado da linha de posição, cetim falhando na curva.
9. **Tempos e perda.** Exige parada da máquina para colocar e cortar o tecido (ou tecido pré-cortado); setup, tempo por peça e perda: a medir no Fast.
10. **Segurança e ambiente.** Tesoura de aplique junto do bastidor: parar a máquina antes de cortar. Corte a laser de tecido sintético: fumaça, exaustão. Bordadeira: ver X01.
11. **Alertas.** Aplique economiza pontos em logo grande, mas cada parada para cortar custa tempo; em quantidade alta, usar tecido pré-cortado. Cetim estreito demais deixa o tecido escapar. Não usar em logo pequeno com muitos recortes internos.
12. **Fontes.** [1] https://docs.wilcom.com/embroiderystudio/28/en/OnlineHelp/Mixed/applique/applique-4.htm — Wilcom, digitalizar aplique (via resumo de busca) · [2] https://softwarehelp.bernina.com/en/MainHelp/PART_Special/applique/applique-8.htm — Bernina, aplique (via resumo de busca) · [3] https://embroideryhooping.com/id/blogs/articles/hatch-embroidery-2-applique-digitizing-from-vector-shapes-to-clean-placement-tackdown-and-satin-cover — guia de aplique no Hatch (blog, via resumo de busca) · [4] https://embroideryhooping.com/blogs/articles/embird-studio-applique-circles-that-don-t-fray-the-3-layer-stitch-order-plus-the-4-5-mm-satin-insurance — aplique em felpudo (blog, via resumo de busca) · [5] https://www.iso.org/standard/75934.html — ISO 6330:2021 · [6] https://www.iso.org/standard/65207.html — ISO 105-X12:2016 · internas: nenhuma

### X04 — Patch de PVC/borracha injetado
*Família:* Têxtil e aviamentos · *Código no Gifts/Fast/Bitrix:* — (o `EMBORRACHADO` do Gifts e o `ET` do Vision360 são "termocolante" — ver C13) · *Também chamada:* patch emborrachado, patch de borracha, PVC macio, soft PVC, emblema de PVC 2D/3D

1. **O que é.** PVC líquido colorido é dosado, cor por cor, dentro de um molde de metal gravado e curado no calor; sai uma peça flexível com relevo. 2D tem camadas planas; 3D tem topo arredondado e esculpido.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). O mais próximo é o `EMBORRACHADO` (termocolante) do Gifts, sem uso [GF], e o `ET` "Emborrachado Termocolante" do Vision360 com cálculo "???" [V360] — que é outra técnica (C13).
3. **Materiais.** Compatíveis (para aplicar): boné, mochila, jaqueta, bolsa, uniforme (costura, velcro, cola ou termocolante) · Incompatíveis: aplicação termocolante em tecido que não aguenta a prensa · Cor do produto muda o resultado: não; cores são do próprio PVC (Pantone sólido).
4. **Arte.** Vetor, cores chapadas · nº de cores: até 4 no prazo padrão; 5–8 atrasam [1] · degradê: não; sem metálico e neon no fornecedor consultado [1] · traço/elemento mínimo: 0,6 mm (±0,2) [1] · texto mínimo: mesmo limite de elemento; a medir no Fast · cor de base: a cor de fundo é uma camada de PVC.
5. **Equipamento e insumos.** molde de metal usinado/gravado por arquivo (um molde por arte) [2] · PVC pigmentado · estufa de cura · verso: termocolante, adesivo, velcro ou canal de costura [1].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Elemento/traço mínimo | mm | 0,6 (±0,2) | [1] |
| Nº de cores | cores | até 4 (padrão); 5–8 com atraso | [1] |
| Espessura — versão fina | mm | 1,8–2,4 | [1] |
| Espessura — versão grossa | mm | 2,9–3,7 | [1] |
| Tamanho mínimo | mm | ~13 × 13 (0,5 × 0,5 pol) | [1] |
| Tamanho máximo | mm | ~100 × 100 (4 × 4 pol) no fornecedor consultado | [1] |
| Canal de costura | mm | contorno de 1 ou 2 mm + borda de 2 mm | [1] |
| Ftalatos no PVC (UE, REACH anexo XVII entrada 51) | % em massa do material plastificado | < 0,1 % de DEHP, DBP, BBP e DIBP, isolados ou somados | [3][4] |
| Ftalatos (EUA, CPSIA §108 / 16 CFR 1307) | % | ≤ 0,1 % por ftalato listado em brinquedo e artigo infantil | [5] |
| Aplicação termocolante | °C / s | 163 °C (325 °F), 20 s, pressão alta (orientação de fornecedor para PVC) | [6] |

7. **Preparo do produto.** O patch chega pronto. Para aplicar: pré-prensar a peça, fixar com fita térmica, prensar e esperar esfriar [6]; costura com agulha de couro/lâmina em PVC grosso — a medir no Fast.
8. **Testes de qualidade e defeitos.** Lavagem ISO 6330:2021 [7] → não descola nem racha (ciclos a medir no Fast); laudo de ftalatos do fabricante (REACH/CPSIA) quando o item for para criança ou contato prolongado com a pele [3][5]; tração/descolamento: método a medir no Fast. Defeitos: cor vazando para a cavidade vizinha, bolha, rebarba, traço fino falhando, cheiro forte de plastificante, cola soltando.
9. **Tempos e perda.** Molde e amostra são do fabricante; prazo, mínimo e perda: a medir (sem fonte).
10. **Segurança e ambiente.** Não gravar nem cortar PVC a laser: libera gás clorídrico, tóxico ao operador e corrosivo para a máquina [8]. Exigir declaração de ftalatos (REACH/CPSIA) [3][5]. Prensa: queimadura.
11. **Alertas.** Molde é custo fixo por arte: compensa em quantidade. Detalhe fino abaixo de 0,6 mm não preenche. Brinde infantil exige laudo de ftalatos. "Emborrachado" no Gifts/Vision360 é termocolante (C13), não patch injetado — não trocar um pelo outro no orçamento.
12. **Fontes.** [1] https://www.worldemblem.com/patches/pvcpatches/pvc-flatetch/ — World Emblem, especificação de PVC · [2] https://www.montereycompany.com/blog/3d-vs-2d-pvc-patches/ — 2D × 3D, molde de metal · [3] https://www.legislation.gov.uk/eur/2018/2005/annex — Regulamento (UE) 2018/2005, REACH anexo XVII entrada 51 (via resumo de busca) · [4] https://www.tuvsud.com/en-gb/e-ssentials-newsletter/consumer-products-and-retail-essentials/e-ssentials-23-2018/eu-reach-annex-xvii-amendment-of-phthalate-restriction-published — TÜV SÜD, resumo da restrição (via resumo de busca) · [5] https://www.law.cornell.edu/cfr/text/16/1307.3 — 16 CFR 1307.3 (via resumo de busca) · [6] https://ninjapatches.com/pages/heatpress-instructions-for-garments — aplicação de patch · [7] https://www.iso.org/standard/75934.html — ISO 6330:2021 · [8] https://www.epiloglaser.com/how-it-works/applications/laser-engraving-leather/ — Epilog, PVC e laser · internas: [GF] `C_personalizacao.md` §2.2; [V360] `Cadastro - Técnicas - Tipos - Personalização.xlsx.txt` linha 12

### X05 — Patch e etiqueta de silicone
*Família:* Têxtil e aviamentos · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* etiqueta de silicone, transfer de silicone, silicone 3D, label emborrachado de silicone, silicone moldado

1. **O que é.** Logo em silicone aplicado na peça: moldado em relevo (peça 3D curada em molde) ou serigrafado em camadas sobre papel de transferência; os dois são termocolados. Fica macio, elástico ao toque e com acabamento fosco ou brilho.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Transfer de silicone 3D serigrafado também aparece em C13 (Gifts `EMBORRACHADO`, sem uso [GF]).
3. **Materiais.** Compatíveis: algodão, poliéster e mistos (temperatura conforme fibra) [1] · Incompatíveis: tecido com elastano para etiqueta de PVC/silicone que não estica [2]; tecido que não aguenta 150 °C · Cor do produto muda o resultado: pouco; silicone é opaco. Em poliéster tingido, usar produto com bloqueio de migração de corante ("dye-block") [1].
4. **Arte.** Vetor, cores chapadas · nº de cores: a confirmar com o fabricante · degradê: não · traço mínimo: a medir no Fast (sem fonte de fabricante de etiqueta) · texto mínimo: a medir no Fast · relevo 3D: altura a confirmar com o fabricante.
5. **Equipamento e insumos.** Moldado: molde de metal e prensa de vulcanização (fabricante). Serigrafado: tela, tinta de silicone, estufa. Aplicação: prensa térmica, folha protetora.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Aplicação — fibra natural e mista | °C / s | 150 °C, 10–15 s, pressão média, destaque frio | [1] |
| Aplicação — fibra sintética | °C / s | 143 °C, 10–15 s, pressão média, destaque frio | [1] |
| Aplicação — etiqueta PVC/silicone | °C / s | 150–160 °C, ~8 s | [2] |
| Aplicação em 2 tempos (silicone flex) | s | 5 s + 10–15 s a 150–160 °C | [3] |
| Espessura do filme de silicone (transfer) | mm | 0,20 | [1] |
| Espessura de etiqueta moldada | mm | a confirmar com o fabricante | — |
| Lavagem recomendada | — | do avesso, sabão neutro, sem alvejante, sem lavagem a seco | [1] |

7. **Preparo do produto.** Pré-prensar para tirar umidade; em mistura com muito algodão, testar com calor só em cima primeiro [1]; não passar da temperatura — etiqueta derrete e deforma [2].
8. **Testes de qualidade e defeitos.** Lavagem ISO 6330:2021 [4] → não descola, não racha (ciclos a medir no Fast); teste de dobra/estica na peça; descolamento: método a medir no Fast. Defeitos: borda levantando, silicone derretido/deformado, migração de corante deixando o silicone tingido, marca de prensa na peça.
9. **Tempos e perda.** Aplicação ~10–15 s de prensa por peça [1]; setup e perda: a medir no Fast.
10. **Segurança e ambiente.** Prensa térmica: queimadura. Etiqueta pronta é inerte; serigrafia de silicone segue as regras de S09 (tinta e catalisador).
11. **Alertas.** Etiqueta rígida em tecido elástico racha ou descola [2]. Poliéster tingido escuro pode manchar silicone claro: pedir versão bloqueadora [1]. Não confundir com PVC (X04) — silicone não tem o problema de ftalatos do PVC plastificado.
12. **Fontes.** [1] https://www.stahls.com/heat-transfer-vinyl-silicone-dye-block — Stahls Silicone Dye-Block · [2] https://cdn.shopify.com/s/files/1/1373/9767/files/PVC_SILICONE_HEAT_TRANSFER_LABEL_APPLICATION_GUIDE.pdf — guia de aplicação de etiqueta PVC/silicone (via resumo de busca) · [3] https://cdn.shopify.com/s/files/1/0817/4069/3789/files/DaeHa_TDS_SILICONE_FLEX_MS_KOREA.pdf — ficha técnica DaeHa Silicone Flex (via resumo de busca) · [4] https://www.iso.org/standard/75934.html — ISO 6330:2021 · internas: [GF] `C_personalizacao.md` §2.2

### X06 — Patch/etiqueta de couro e couro sintético
*Família:* Têxtil e aviamentos · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* patch de couro, etiqueta de couro, couro ecológico, PU, leatherette, patch de couro gravado a laser, patch em baixo relevo (deboss)

1. **O que é.** Plaqueta de couro ou couro sintético (PU) com o logo gravado a laser, em baixo relevo a quente (com ou sem fita) ou impresso; depois é costurada, colada ou termocolada no boné, bolsa, jaqueta ou caderno.
2. **Onde a Promo faz.** Não usa hoje como patch (sem evidência interna). O que existe é gravação em produto de couro sintético: hot stamping, Laser CO2 e UV digital [MG] — ver C01, L03, D01.
3. **Materiais.** Compatíveis: couro legítimo; couro sintético 100 % PU [1] · Incompatíveis: sintético com PVC/vinil no laser (gás tóxico) [1] · Cor do produto muda o resultado: sim — laser escurece o couro (contraste depende da cor); em PU a camada de cima é removida e mostra a cor de baixo.
4. **Arte.** Vetor · nº de cores: 1 (tom do laser ou da fita); impresso: ver D01 · degradê: não (laser em escala de cinza só com teste) · traço e texto mínimo: a medir no Fast · cor de base: —.
5. **Equipamento e insumos.** laser CO2 (padrão para couro [1]) · prensa de hot stamping com clichê de latão e fita, ou prensa a quente sem fita · faca/laser para recorte · cola, termocolante ou costura.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Tipo de laser | — | CO2 (padrão para couro) | [1] |
| Potência para couro de patch 3–4 oz (~1,2–1,6 mm) | W | 40 W é suficiente | [1] |
| Parâmetros de laser (velocidade/potência/frequência) | % / mm/s / Hz | dependem do couro; testar em sobra | [1][2] |
| Baixo relevo a quente em couro curtido ao vegetal | °C | 110–120 (base); 130 °C borrou no teste citado | [3] |
| Baixo relevo em PU | °C | 120 °C não fixou a fita; 170 °C começou a derreter (relato de usuário) | [3] |
| Tempo de prensa (hot stamping em couro) | s | ~2 (base do teste); 2–5 em relatos | [3] |
| Aplicação termocolante de patch de couro | °C / s | 163 °C (325 °F), 20 s, pressão alta | [4] |
| Cobertura na prensa (couro sintético) | — | espuma ou silicone; teflon não recomendado | [5] |

7. **Preparo do produto.** Confirmar com o fornecedor que o sintético é 100 % PU antes do laser [1]. Couro limpo e seco; umidade pode deixar mancha (marca d'água) no relevo a quente [3]. Testar em sobra do mesmo lote [2].
8. **Testes de qualidade e defeitos.** Fricção ISO 105-X12 [6] em patch impresso ou com fita; lavagem ISO 6330 [7] só se a peça for lavável e o couro aceitar (couro legítimo costuma não aceitar — a medir no Fast); descolamento: método a medir no Fast. Defeitos: queimado/borda chamuscada, fuligem em volta do laser, relevo raso ou cortando a flor do couro, fita falhando, PU derretido, cola aparecendo.
9. **Tempos e perda.** Setup e tempo por peça: a medir no Fast. Perda: a medir no Fast (couro natural varia de peça para peça).
10. **Segurança e ambiente.** Laser CO2: exaustão e filtro (fumaça e odor de couro queimado); nunca PVC no laser — gás clorídrico [1]. Prensa: queimadura. Classe do laser: ver L03.
11. **Alertas.** "Couro sintético" sem ficha pode ter PVC: exigir laudo do fornecedor antes de laser. Couro legítimo não é uniforme: aprovar amostra do lote. Patch de couro em peça que vai à máquina de lavar tende a encolher e endurecer — combinar com o cliente.
12. **Fontes.** [1] https://www.epiloglaser.com/how-it-works/applications/laser-engraving-leather/ — Epilog, laser em couro · [2] https://www.troteclaser.com/en-us/resources/laser-projects/laser-engraved-leather-patches — Trotec, patch de couro a laser (via resumo de busca) · [3] https://leatherworker.net/forum/blogs/entry/521-hot-foil-stamping-techniques-mastering-temperature-pressure-time — hot stamping em couro (blog de usuário/fornecedor de máquina) · [4] https://ninjapatches.com/pages/heatpress-instructions-for-garments — aplicação de patch · [5] https://ninjapatches.com/pages/pressing-instructions-faux-leather — patch de couro sintético (via resumo de busca) · [6] https://www.iso.org/standard/65207.html — ISO 105-X12:2016 · [7] https://www.iso.org/standard/75934.html — ISO 6330:2021 · internas: [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`

### X07 — Etiqueta tecida e etiqueta estampada
*Família:* Têxtil e aviamentos · *Código no Gifts/Fast/Bitrix:* — (o `ETIQUETA` do Gifts é etiqueta adesiva branca/transparente — ver R03) · *Também chamada:* etiqueta bordada (nome popular errado), etiqueta de tear, damasco, tafetá, etiqueta de cetim, etiqueta de nylon estampada, etiqueta de composição

1. **O que é.** Tecida: o logo é feito no tear jacquard de fitas, com os fios formando o desenho (damasco, tafetá ou cetim). Estampada: o logo é impresso (serigrafia, transferência térmica ou digital) em fita de cetim, nylon ou algodão. As duas são costuradas ou termocoladas.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). O `ETIQUETA` do Gifts (branca/transparente, sem uso) é adesivo, não etiqueta têxtil [GF].
3. **Materiais.** Compatíveis: qualquer peça têxtil, bolsa, boné, nécessaire (costura); termocolante em tecido que aguenta a prensa · Incompatíveis: termocolagem em tecido sensível a calor · Cor do produto muda o resultado: não; cores são dos fios/tinta da etiqueta.
4. **Arte.** Vetor · nº de cores: limitado pelo tear (fios de trama) — a confirmar com o fabricante · degradê: não na tecida · texto mínimo: ~2 mm de altura [2] · detalhe fino: damasco tem mais fios por cm e mais definição que tafetá [1].
5. **Equipamento e insumos.** tear jacquard de etiquetas (fabricante) · fio de poliéster · corte e dobra (ultrassom/faca quente) · estampada: fita de cetim/nylon + serigrafia ou impressora de transferência térmica.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Tipo de tecido | — | damasco (mais fino e definido) / tafetá (médio) / cetim (macio, menos fios) | [1][2] |
| Densidade de trama — tafetá | tramas/cm | 29–32 | [1] |
| Densidade de trama — damasco | tramas/cm | 48–54 | [1] |
| Texto mínimo | mm de altura | 2 | [2] |
| Tamanhos comuns de etiqueta tecida | mm | 60 × 15 e 60 × 20 | [2] |
| Material comum | — | tecida: damasco 100 % poliéster; estampada: cetim 100 % poliéster | [2] |
| Dobra / tipo de corte | — | reta, dobrada ao meio, dobra nas pontas — a definir no pedido | — |
| Aplicação termocolante (se houver) | °C / s | conforme fornecedor da etiqueta; a medir no Fast | — |

7. **Preparo do produto.** Etiqueta chega pronta. Costura: definir local (gola, barra, lateral) e se a etiqueta é dobrada (perde parte da altura na costura). Termocolante: pré-prensar a peça.
8. **Testes de qualidade e defeitos.** Lavagem ISO 6330:2021 [3] → texto legível, sem desfiar e sem encolher (ciclos a medir no Fast); solidez à lavagem ISO 105-C06 (norma paga) e à fricção ISO 105-X12 [4] na estampada. Defeitos: texto pequeno "comido" na tecida, borda áspera que pinica (corte a quente mal feito), etiqueta estampada desbotando, encolhimento.
9. **Tempos e perda.** Prazo e mínimo são do fabricante (tear); costura e perda: a medir no Fast.
10. **Segurança e ambiente.** Sem risco relevante no uso; corte a quente/ultrassom é na fábrica. Costura: agulha (ver X01).
11. **Alertas.** Letra miúda abaixo de ~2 mm não fecha no tear [2]; preferir damasco para logo com detalhe [1]. Etiqueta de cetim estampada é mais barata, mas a tinta gasta mais rápido. Etiqueta de composição/cuidados tem regra legal própria (fora deste escopo).
12. **Fontes.** [1] https://patents.google.com/patent/EP1791995A2/de — patente EP1791995A2, densidade de trama de tafetá e damasco (via resumo de busca) · [2] https://wunderlabel.com/frequently-asked-questions/ — Wunderlabel, perguntas frequentes (texto mín. 0,2 cm, materiais, tamanhos) · [3] https://www.iso.org/standard/75934.html — ISO 6330:2021 · [4] https://www.iso.org/standard/65207.html — ISO 105-X12:2016 · internas: [GF] `C_personalizacao.md` §2.2

### X08 — Flocagem (transfer flocado e eletrostática)
*Família:* Têxtil e aviamentos · *Código no Gifts/Fast/Bitrix:* Gifts `FILME_RECORTE_FLOCADO` (sem uso); Vision360 `FRAF` "Filme de Recorte – Termo Transferência Alto Relevo Flocado" · *Também chamada:* flock, flocado, aveludado, transfer flocado, filme flocado, flocagem eletrostática

1. **O que é.** Fibras curtas (náilon ou viscose) ficam em pé sobre uma cola e dão toque de veludo. Transfer flocado: filme já flocado recortado na plotter e aplicado na prensa. Eletrostática: um campo de alta tensão faz as fibras voarem e se cravarem em pé na cola aplicada no produto; depois a cola é curada.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna de produção). Indícios de cadastro: Gifts `FILME_RECORTE_FLOCADO` sem uso [GF]; Vision360 `FRAF` [V360]; tintas "Sericryl Termocolante p/ Flocagem" (tela 32 fios) e "Sericryl Cola p/ Flocagem" (tela 44 fios) no cadastro de tintas [V360]. Cadastro não prova que a técnica roda.
3. **Materiais.** Compatíveis: transfer — algodão, poliéster e mistos; eletrostática — tecido, papelão, plástico, madeira com a cola certa · Incompatíveis: tecido que não aguenta ~155 °C (transfer); superfície onde a cola não ancora · Cor do produto muda o resultado: não; flock é opaco.
4. **Arte.** Vetor · nº de cores: 1 por camada de filme (transfer); várias cores só com camadas ou telas por cor · degradê: não · traço e texto mínimo: a medir no Fast (depende do recorte da plotter) · cor de base: não precisa.
5. **Equipamento e insumos.** Transfer: filme flocado (ex.: Siser StripFlock Pro), plotter de recorte, prensa térmica. Eletrostática: tela/cola de flocagem, gerador de alta tensão, caixa/cabine de flocagem, fibra de flock, estufa de cura, aspiração para recolher o excesso.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Transfer flocado — aplicação | °C / s | 155 °C, 15 s, pressão média, destaque morno (algodão) | [1] |
| Transfer flocado — pré-prensa | s | 2–3 | [2] |
| Eletrostática — tensão | kV | 20–100 (faixa de patente); máquinas comerciais 0–100 kV ajustável | [3][4] |
| Eletrostática — campo elétrico | kV/cm | 4–6 | [5] |
| Comprimento da fibra | mm | ~0,2–10 conforme máquina; náilon de 0,75–1 mm em exemplos de patente | [6][7] |
| Fibra | — | náilon resiste mais à abrasão que raiom/viscose; comprimento é o fator que mais muda o resultado | [8] |
| Tela da cola de flocagem (serigrafia) | fios | 44 (cola) / 32 (termocolante p/ flocagem) — cadastro interno Gênesis | [V360] |
| Cura da cola | °C / min | conforme ficha do adesivo; a medir no Fast | — |
| Energia mínima de ignição do pó de flock | mJ | > 80 | [9] |

7. **Preparo do produto.** Transfer: pré-prensar a peça [2]. Eletrostática: peça limpa e seca, cola aplicada em camada uniforme (serigrafia ou rolo), flocar logo em seguida, curar, depois escovar/aspirar o excesso.
8. **Testes de qualidade e defeitos.** Lavagem ISO 6330:2021 [10] → sem calvície nem descolamento (ciclos a medir no Fast); fricção/abrasão ISO 105-X12 [11] → perda de fibra e manchamento (nota a definir). Defeitos: falhas sem fibra ("careca"), fibra deitada, cola aparecendo na borda, contaminação de fibra fora do desenho, toque áspero por cura errada.
9. **Tempos e perda.** Transfer: ~15 s de prensa por aplicação [1] + recorte e depelação. Eletrostática: setup, tempo e perda a medir no Fast.
10. **Segurança e ambiente.** Alta tensão: equipamento com aterramento e intertravamento; a norma de cabine de flocagem eletrostática é a EN 50223 (área classificada zona 22 de pó) [12]. Pó de náilon de flock é combustível; arcos de equipamento de alta tensão já causaram explosão com morte [13][9]. Aspiração e limpeza do pó, sem chama e sem acúmulo. Máscara contra pó. Cola: ver ficha de segurança do adesivo.
11. **Alertas.** Eletrostática sem cabine certificada e aterramento é risco de choque e de explosão de pó [12][13] — não improvisar. Fibra solta contamina o setor inteiro. Transfer flocado e filme de recorte (C08) usam a mesma plotter e prensa: muitas vezes "flocado" no orçamento é só o filme.
12. **Fontes.** [1] https://www.echidnasewing.com.au/article/cutting-crafts/htv-application-pressing-times-guide/ — tabela de prensa (Siser StripFlock Pro) · [2] https://heatpressnation.com/products/siser-stripflock-pro-heat-transfer-material-15-by-the-yard — StripFlock Pro (via resumo de busca) · [3] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4899411 — patente US 4.899.411, flocagem em tênis (via resumo de busca) · [4] https://colo2016.en.made-in-china.com/product/uZeQrRIOHAhP/China-Electrostatic-Flock-Printing-Machine-for-Textile.html — máquina COLO-F-668, 0–100 kV, fibra ≤ 3 mm (anúncio, via resumo de busca) · [5] https://patents.google.com/patent/US3543721A/en — patente US 3.543.721, campo 4–6 kV/cm (via resumo de busca) · [6] https://m.indiamart.com/proddetail/electrostatic-flocking-machine-6690071255.html — máquina de flocagem, fibra 0,2–10 mm (anúncio, via resumo de busca) · [7] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6306498 — patente US 6.306.498, flock de náilon 1 mm (via resumo de busca) · [8] https://yadda.icm.edu.pl/baztech/element/bwmeta1.element.baztech-f6b9b89c-7f2d-4284-9bce-c8cfc6c88458/c/09_Camliyurt_Optimisation_Fibres_2021_3.pdf — artigo 2021, variáveis da flocagem (via resumo de busca) · [9] https://www.dguv.de/ifa/forschung/projektverzeichnis/ffff_0145-2.jsp — IFA/DGUV, ignição de pó de flock (via resumo de busca) · [10] https://www.iso.org/standard/75934.html — ISO 6330:2021 · [11] https://www.iso.org/standard/65207.html — ISO 105-X12:2016 · [12] https://din.de/en/wdc-beuth:din21:229907882 — DIN EN 50223 (via resumo de busca) · [13] https://webarchive.library.unt.edu/eot2008/20081104022411/http://www.osha.gov/dts/hib/hib_data/hib19981006.html — OSHA, boletim de explosão em fábrica de flocagem (via resumo de busca) · internas: [GF] `C_personalizacao.md` §2.2 e linha 193; [V360] `Cadastro - Técnicas - Tipos - Personalização.xlsx.txt` linha 21 e `Cadastro - Tintas.xlsx.txt`

### X09 — Logo tecido na peça (jacquard, cordão tecido)
*Família:* Têxtil e aviamentos · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* jacquard, logo tricotado, malha jacquard, cachecol/gorro jacquard, manta tecida, cordão/tirante tecido (lanyard jacquard), fita tecida

1. **O que é.** O logo nasce junto com o tecido ou a malha: a máquina de tricô ou o tear jacquard troca a cor do fio ponto a ponto. Vale para gorro, cachecol, manta, meia, toalha e cordão de crachá tecido. Não é gravação em peça pronta: é peça fabricada.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Peças fabricadas sob encomenda (ex.: boné) têm ficha técnica e aprovação de tecido, gravação e 1ª peça no Bitrix — fabricado externo [BX] linha 383.
3. **Materiais.** Compatíveis: acrílico, algodão, lã, poliéster (malha e tecido plano); poliéster em cordão tecido · Incompatíveis: aplicar em peça pronta (não existe) · Cor do produto muda o resultado: a cor de fundo é um dos fios do desenho.
4. **Arte.** Vetor simplificado: engrossar linhas, tirar microdetalhe e textura [1] · nº de cores: limitado pelos fios da máquina — a confirmar com o fabricante · degradê: não · texto mínimo em gorro: minúscula ~6,35 mm (0,25 pol), maiúscula ~7,6 mm (0,3 pol) — referência de gorro bordado; em malha jacquard, confirmar com o fabricante [2] · cordão: logo dentro da área útil (ex.: 16 mm num cordão de 20 mm) [3].
5. **Equipamento e insumos.** máquina retilínea de tricô eletrônica (malha) ou tear jacquard de fita (cordão) — no fabricante · fios · arquivo de padrão em grade de pontos.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Área do logo em gorro | mm | até ~127 × 44–51 (5 × 1,75–2 pol); usar menor porque estica na cabeça (referência de bordado) | [2] |
| Texto mínimo em gorro (referência de bordado; jacquard a confirmar) | mm de altura | minúscula ~6,35; maiúscula ~7,6 | [2] |
| Larguras comuns de cordão tecido | mm | 15 e 20 | [3] |
| Área útil do logo em cordão de 20 mm | mm | 16 de largura | [3] |
| Comprimento de cordão | mm | 900 (exemplo de ficha de fabricante) | [3] |
| Finura da máquina (gauge) | agulhas/polegada | a confirmar com o fabricante; quanto mais grossa, menos detalhe | — |
| Nº de cores | cores | a confirmar com o fabricante | — |

7. **Preparo do produto.** Não há preparo na Promo: aprovar a amostra física do fabricante (cor dos fios, legibilidade e tamanho) antes da produção.
8. **Testes de qualidade e defeitos.** Lavagem ISO 6330:2021 [4] → sem encolher nem deformar o logo; solidez à lavagem ISO 105-C06 (norma paga) e à fricção ISO 105-X12 [5] → nota a definir; encolhimento: medir antes e depois da lavagem (a medir no Fast). Defeitos: logo distorcido na malha esticada, fio flutuante no avesso enroscando (malha jacquard tem fios soltos atrás), letra pequena ilegível, cor diferente do Pantone.
9. **Tempos e perda.** Prazo, mínimo e perda são do fabricante: a medir (sem fonte).
10. **Segurança e ambiente.** Sem risco na Promo; cordão de crachá: avaliar trava de segurança (quebra) quando o uso pedir.
11. **Alertas.** Malha estica: o logo aparece maior e torto na cabeça; dimensionar com folga [2]. Detalhe fino e degradê não existem em tricô/tear: simplificar a arte antes de mandar [1]. É produto fabricado: não cabe em pedido pequeno nem em prazo curto.
12. **Fontes.** [1] https://help.fourthwall.com/create-and-sell-products/best-practices/knitwear-best-practices — boas práticas de malha (via resumo de busca) · [2] https://www.printful.com/blog/hat-logo-size-and-placement-guide — tamanho de logo em boné e gorro (guia de bordado; usado como referência na falta de ficha de jacquard) · [3] https://img.allbuyone.com/public/media/9e/a8/c2/1715868902/Factsheet_Lanyard_gewebt_20x900mm_EN.pdf — ficha de cordão tecido 20 × 900 mm (via resumo de busca) · [4] https://www.iso.org/standard/75934.html — ISO 6330:2021 · [5] https://www.iso.org/standard/65207.html — ISO 105-X12:2016 · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md` linha 383

## 8. Vidro, cerâmica e porcelana

### V01 — Decalque vitrificável em porcelana/cerâmica (com queima)
*Família:* Vidro, cerâmica e porcelana · *Código no Gifts/Fast/Bitrix:* Gifts `DECALQUE` / variante `DECAL-PORC-01`; Fast `silk-decal`, `decal-oven`, `decalque` (DCL); Bitrix Silk Decalque SD01 + Decalque Forno FN01–04; Vision360 `DP` (Decalque - Porcelana, dividido em Impressão e Queima) · *Também chamada:* decalque cerâmico, decal, decalque de forno, decalque sobre esmalte (on-glaze), decalque no esmalte (in-glaze), water-slide decal, slide-off

1. **O que é.** A arte é impressa em silk com tinta cerâmica (pigmento + fundente vidrado) sobre papel de decalque e coberta por um verniz de transporte (cover coat). O decalque é molhado, deslizado sobre a peça e queimado. No forno, o verniz e os orgânicos queimam e a tinta funde no vidrado da peça.
2. **Onde a Promo faz.** Interna (indício forte) — Bitrix tem funis Silk Decalque SD01 e Decalque Forno FN01–04 [BX]; Fast tem `silk-decal` e `decal-oven` [FG]; lista do dono: "Decalque Impressão / Silk / Aplicação e Queima" [GE]; forno Jung com regulagem de temperatura [DQ]. No Gifts está desligada, aguardando preço (`DECAL-PORC-01`) [GF]. Também externa: 1 gravadora, perda de 10 % e faturamento mínimo [GR]. Nº físico de fornos/máquinas: NÃO VERIFICADO.
3. **Materiais.** Compatíveis: porcelana, bone china, faiança e cerâmica vidradas (caneca, prato, xícara) [MG]. Incompatíveis: cerâmica sem vidrado, peça com vidrado de baixa fusão sem teste, plástico, metal pintado, peça com parte que não aguenta o forno. Cor do produto muda o resultado: sim — tinta on-glaze é aplicada sobre o vidrado, fundo escuro apaga cores claras (a medir no Fast).
4. **Arte.** Vetor (cada cor vira um fotolito e uma tela) · nº máx. de cores: a medir no Fast · degradê: só com retícula, a medir · traço e texto mínimo: a medir no Fast · cor de base: porcelana branca dispensa branco por baixo; metal precioso (ouro/platina) é impresso primeiro e não pode encostar em cor com cádmio [2].
5. **Equipamento e insumos.** Mesa de silk plana para papel de decalque · tintas cerâmicas on-glaze ou in-glaze, pastas de metal precioso, cover coat · papel de decalque (water-slide) · telas de poliéster · rodo afiado · bacia de água morna, rodinho de borracha, esponja · forno elétrico com controle (Jung [DQ]) · suportes para a peça não encostar em outra.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Tipo de decalque | — | on-glaze (sobre o vidrado) · in-glaze (afunda no vidrado, pede forno de alta) · under-glaze (sob o vidrado, só na fábrica da peça) | [1][3] |
| Pico on-glaze em porcelana | °C | 780–880 (pasta de ouro Heraeus); 780–830 queima normal e 850–900 rápida (cores Vibrantz); 800–950 (linha sem chumbo Carnival100) | [1][3] |
| Pico on-glaze em bone china | °C | 750–880 | [1] |
| Pico in-glaze em porcelana | °C | 1.180–1.230 (ouro alta temperatura); 1.180–1.220 (cores in-glaze Vibrantz) | [2][3] |
| Faixas gerais (artigo técnico) | °C | on-glaze 700–800 · in-glaze 1.000–1.200 · under-glaze 1.200–1.400 | [4] |
| Malha da tinta/pasta | fios/cm | 77-34 a 100-34 (pasta de ouro para decalque); 73–120 (cores para serigrafia direta e indireta) | [2][5] |
| Malha do cover coat | fios/cm | 32 HD poliéster | [2] |
| Dureza do rodo | Shore A | 60–75, bem afiado | [2] |
| Ambiente de impressão | °C / UR | 20–25 °C · 60–70 % UR | [2] |
| Consumo de pasta de metal precioso | g/100 cm² | 0,15–0,30 (brilhante) · 0,2–0,4 (alta temperatura) | [1][2] |
| Camada de ouro após queima (in-glaze) | µm | 0,5–1,0 | [2] |
| Temperatura da água do molho | °C | 20–30 (fria não solta; quente amolece o decalque) | [2] |
| Tempo de molho do decalque | s | a medir no Fast (ficha do fabricante só dá a temperatura da água) | — |
| Secagem da peça decalcada antes do forno | h | 16–24 h a 20–22 °C | [2] |
| Curva — fase crítica | °C | subir devagar e com ventilação até ~400 °C (orgânicos queimam); 200–400 °C é a fase que causa fosco se subir rápido | [1][2] |
| Curva — exemplo de mercado (cone 018–016) | °C/h | ~44 °C/h até 121 °C (20 min) → ~139 °C/h até 371 °C (15 min) → ~556 °C/h até ~799 °C (15 min no pico) — convertido de °F | [6] |
| Tempo no pico | min | 15 (exemplo Milestone); validar pela ficha da tinta | [6] |
| Resfriamento | — | não cortar de forma brusca; esfriar rápido trinca a peça; taxa a medir no Fast | [1] |
| Ventilação | — | respiro aberto até ~400 °C; oxigênio suficiente | [1] |
| Carga do forno | peças/fornada | a medir no Fast; forno cheio demais deixa o decalque fosco ou escorrido | [1][7] |
| Lava-louças (porcelana) | ciclos | ≥500 = "durável"; ≥1.000 = "resistente" (critério Heraeus, máquina contínua) | [1][2] |
| Migração de Pb/Cd — caneca/xícara (referência Canadá, ISO 6486-1) | mg/L | Pb ≤ 0,5 · Cd ≤ 0,5 | [8] |
| Migração de Pb/Cd — prato (plano) / oco pequeno / oco grande | mg/L | plano Pb 3,0 Cd 0,50 · oco pequeno Pb 2,0 Cd 0,50 · oco grande Pb 1,0 Cd 0,25 | [8] |
| Limite brasileiro de Pb/Cd | — | Resolução/Portaria 27/1996 (louça cerâmica); números a conferir no texto legal — NÃO VERIFICADO | [9][10] |

7. **Preparo do produto.** Peça limpa, seca e sem gordura de dedo. Deixar a peça chegar à temperatura da sala antes de decalcar: peça fria condensa água invisível e dá furinhos na queima [1]. Tirar toda a água e bolha com rodinho e limpar a cola (dextrina) com esponja úmida [2].
8. **Testes de qualidade e defeitos.** Cor e brilho iguais ao padrão aprovado; teste de fita após a queima (nada sai) [DQ]; lava-louças pelo método de referência EN 12875-1 (doméstica) [11]; laudo de migração de Pb/Cd por ISO 6486-1 quando a tinta não for sem chumbo [8]. Defeitos: fosco (subida rápida em 200–400 °C, pouca ventilação, forno cheio); trinca (água sob o decalque, camada grossa, decalque esticado, água ou peça fria); furinhos (cola/dextrina, condensação); manchas (pó, dedo); metal precioso que recua da cor vizinha (cor com cádmio encostada) [1][2].
9. **Tempos e perda.** Ciclo: a curva de exemplo [6] dá ~5–6 h só de subida, mais o resfriamento (cálculo sobre a fonte; a medir no forno Jung). Perda: referência interna, a gravadora externa trabalha com 10 % de perda não reembolsável [GR]; perda do Fast a medir.
10. **Segurança e ambiente.** Forno: luva térmica, área isolada, exaustão da fumaça dos orgânicos até ~400 °C. Pastas com solvente: sala ventilada [1]. Tinta com chumbo/cádmio: FISPQ, luva, não comer na área; preferir linha sem chumbo (Vibrantz Carnival100 declara teto de 100 ppm Pb e 600 ppm Cd) [3].
11. **Alertas.** Decoração na borda de caneca/xícara (área de boca) só com tinta sem chumbo e laudo [8]. In-glaze exige forno acima de 1.100 °C: capacidade do forno Jung NÃO VERIFICADO. Ouro e platina sempre impressos primeiro e longe de cor com cádmio [1]. Cada fornecedor de decalque tem a sua curva: a ficha da tinta realmente usada vence esta tabela [DQ].
12. **Fontes.** [1] https://pim.heraeus.com/datasheets/HPM/PC/Heraeus-HPM-PC_GGP_5001_D-10_H_Datasheet-EN.pdf — Heraeus GGP 5001 D-10% (porcelana 780–880 °C, fase crítica, lava-louças) · [2] https://pim.heraeus.com/datasheets/HPM/PC/Heraeus-HPM-PC_SGP_41_UV_H_Datasheet-EN.pdf — Heraeus SGP 41/UV (in-glaze 1.180–1.230 °C, malha, cover coat 32HD, água 20–30 °C, secagem 16–24 h) · [3] https://vibrantz.com/ps_cat/ceramic-decoration-colors/page/4 — Vibrantz cores on-glaze/in-glaze · [4] https://www.ceramicindustry.com/articles/92383-decals-101 — Ceramic Industry, Decals 101 · [5] https://vibrantz.com/wp-content/uploads/2025/04/Gold-Free-Purple-Colors-Tech-Info-ENG-6.pdf — Vibrantz, malha 73–120 fios/cm · [6] https://theceramicshop.com/Decal_Info/Ceramic_Firing_Instructions_MDA.pdf — Milestone, curva de cerâmica · [7] https://pim.heraeus.com/datasheets/HPM/PC/Heraeus-HPM-PC_GPP_1260_H_Datasheet-EN.pdf — Heraeus GPP 1260 (defeitos e carga) · [8] https://laws-lois.justice.gc.ca/eng/Regulations/SOR-2016-175/FullText.html — Canadá SOR/2016-175 (limites e ISO 6486-1) · [9] https://www.cnpm.embrapa.br/projetos/ciic2016/resumo2014/RE14243.pdf — Embrapa, Resolução 27/96 · [10] https://www.gov.br/inmetro/pt-br/assuntos/regulamentacao/analise-de-impacto-regulatorio/realizadas/2011/indice-maximo-de-substancias-que-migram-de-loucas-para-alimentos/relatorio — Inmetro, migração em louças · [11] https://www.din.de/en/wdc-proj:din21:366470128 — DIN, projeto EN 12875-1 · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql` e `20261124111000_add_techniques_personalizacao.sql`; [GE] `~/Acervo-IA/conversas/gemini/Ti02/2026-01/2026-01-04_separar-por-silk-textil-fiber-laser-decalque-aplicacao-e-queima-decalq_ec18f41ed64b.md`; [DQ] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/14-POP-QUEIMA-DECALQUE-RASCUNHO.md`; [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/`; [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`; Vision360 `Cadastro - Técnicas - Tipos - Personalização.xlsx.txt`

### V02 — Decalque vitrificável em vidro (com queima, inclui borossilicato)
*Família:* Vidro, cerâmica e porcelana · *Código no Gifts/Fast/Bitrix:* Gifts `DECALQUE` / variante `DECAL-VIDR-01`; Fast `silk-decal`, `decal-oven`, `decalque` (DCL); Bitrix SD01 + FN01–04; Vision360 `DV` (Decalque - Vidro, Impressão e Queima) · *Também chamada:* decalque de vidro, decal para copos/taças, glass decal, esmalte vitrificável em decalque

1. **O que é.** O mesmo decalque de V01, feito com tinta de vidro (funde a 520–650 °C). Depois da queima a tinta vira parte da superfície do copo, garrafa ou taça. É o caminho para peça de forma difícil, onde a serigrafia direta não alcança [1].
2. **Onde a Promo faz.** Interna (indício forte) — mesmos funis SD01 e FN01–04 [BX], Fast `silk-decal`/`decal-oven` [FG], lista do dono [GE], forno Jung [DQ]. No Gifts desligada, aguardando preço (`DECAL-VIDR-01`) [GF]; também externa (1 gravadora, perda 10 %) [GR]. Vidro só aceita Laser UV, Decalque vidro, Serigrafia epóxi e Jato de areia [MG]. Borossilicato: ainda sem teste, POP em rascunho [DQ].
3. **Materiais.** Compatíveis: vidro sodo-cálcico comum (copo, taça, garrafa, caneca de vidro); borossilicato de **parede simples** só com tinta cuja ficha cite borossilicato e lote piloto aprovado (regra do dono, 06/12/2026) [DQ]. Incompatíveis (bloqueado): borossilicato de parede dupla, borossilicato com tinta/curva de vidro comum, vidro de tipo desconhecido [DQ]; vidro com pintura orgânica ou plástico. Cor do produto muda o resultado: sim — vidro colorido ou fosco muda a cor; em vidro transparente cor clara precisa de branco por baixo (a medir no Fast).
4. **Arte.** Vetor, uma tela por cor · nº máx. de cores: a medir no Fast · degradê: só com retícula, a medir · traço e texto mínimo: a medir no Fast · branco por baixo: sim em vidro transparente quando a cor precisa cobrir (a medir) · metal precioso impresso primeiro [1].
5. **Equipamento e insumos.** Igual a V01 (mesa de silk, papel de decalque, cover coat, bacia, rodinho, forno Jung) · tinta de vidro: comum para vidro sodo-cálcico; para borossilicato, linha própria (Vibrantz VPS, sem chumbo; Milestone paleta com aditivo) [2][3] · ficha de queima por fornada [DQ].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Tipo de vidro (campo obrigatório) | lista | comum · borossilicato parede simples · borossilicato parede dupla (bloqueado) · desconhecido (bloqueado) | [DQ] |
| Pico — vidro sodo-cálcico | °C | 520–620 (Heraeus); 520–580 em copos e taças (Art Decal) | [1][4] |
| Pico — borossilicato | °C | 580–620 (Heraeus); 649 com paleta com aditivo (Milestone); nunca abaixo de 580 | [1][5][DQ] |
| Malha da pasta de metal precioso | fios/cm | 120-34 a 140-34 poliéster (camada mais grossa = mais resistência) | [1] |
| Malha das cores de vidro | fios/cm | 73–120 | [6] |
| Malha do cover coat | fios/cm | 32 HD poliéster | [7] |
| Ambiente de impressão | °C / UR | 20–25 °C · 60–70 % UR | [1] |
| Água do molho | °C | 20–30; trocar a água com frequência | [1] |
| Tempo de molho | s | a medir no Fast | — |
| Secagem antes do forno | h | 16–24 h a 20–22 °C | [1] |
| Subida até ~400 °C | — | lenta, com respiro aberto; 200–400 °C é a fase crítica | [1] |
| Ventilação | °C | até ~400 (Heraeus); até ~535 (Milestone) | [1][5] |
| Tempo no pico | min | 10–20 (Art Decal); 10 (Milestone) | [4][5] |
| Resfriamento — vidro comum | — | forno fechado; não cortar de forma brusca (trinca); abrir só abaixo de valor a medir (POP sugere ~100 °C, sem fonte) | [1][DQ] |
| Resfriamento — borossilicato | °C | devagar e fechado do pico até abaixo de ~500 (recozimento ~560; strain point 510–518) | [8][9] |
| Ciclo total | h | 6–8 | [4] |
| Carga do forno | peças | a medir no Fast; peças sem encostar umas nas outras nem na resistência | [DQ][1] |
| Lava-louças (vidro) | ciclos | ≥200 em lava-copos Winterhalter = "durável" (critério Heraeus); decalque de platina GPP 1260 pode não chegar a 200 | [1] |
| Lote piloto borossilicato | peças | 10 peças, curva B, lupa + fita + lava-louças (nº de ciclos a definir) | [DQ] |
| Zona de boca (lip and rim) | mm | 20 mm abaixo da borda | [10][11] |
| Pb/Cd extraível na zona de boca (Canadá, ASTM C927) | mg/L | Pb ≤ 4 · Cd ≤ 0,4 | [10] |

7. **Preparo do produto.** Identificar o tipo de vidro antes de tudo (comum / boro simples / boro dupla / desconhecido) [DQ]. Vidro limpo, seco, sem dedo e na temperatura da sala [1]. Tirar água e bolha do decalque com rodinho: água presa estoura na queima [1]. Peça sem encostar em outra no forno [DQ].
8. **Testes de qualidade e defeitos.** Lupa: sem fissura fina (teia = tinta errada para o vidro); teste de fita; cor e brilho do padrão; peça sem trinca nem deformação [DQ]. Lava-louças pelo método EN 12875-1 [12]; resistência a detergente em decoração de vidro: ASTM C676 [13]; Pb/Cd na zona de boca: ASTM C927 [10][14]. Defeitos: fosco (subida rápida, pouca ventilação, forno cheio); trinca do metal (água sob decalque, camada grossa); trinca da decoração (decalque esticado, água ou peça fria); verso avermelhado do ouro (química do vidro, atmosfera do forno) [1][15].
9. **Tempos e perda.** Fornada de 6–8 h [4]; tempo de aplicação por peça e setup: a medir no Fast. Perda: referência interna de 10 % na gravadora externa [GR]; perda do Fast a medir.
10. **Segurança e ambiente.** Forno: calor, luva térmica, exaustão da fumaça até ~400 °C. Peça de parede dupla nunca entra no forno: o ar preso pode estufar ou estourar a peça [DQ]. Tinta com chumbo: FISPQ e laudo; preferir sem chumbo (Vibrantz VPS, VN) [2].
11. **Alertas.** Borossilicato aguenta mais calor que o vidro comum (amolece ~820 °C contra ~720 °C); o problema é a dilatação, ~3× menor: tinta de vidro comum faz fissura ou descasca [8][9][DQ]. Decalque não chega à resistência de lava-louças da serigrafia direta, principalmente da termoplástica [1] — ver V03. Sem forno ou com vidro bloqueado: oferecer serigrafia UV (Marabu UVGL, ≥500 ciclos) [16], serigrafia de cura a 140–180 °C (Marabu MGO, ≥200 ciclos), UV digital com primer, laser ou jato de areia [DQ]. Evitar decoração nos 20 mm da boca, ou exigir tinta sem chumbo com laudo [10][11].
12. **Fontes.** [1] https://pim.heraeus.com/datasheets/HPM/PC/Heraeus-HPM-PC_GPP_1260_H_Datasheet-EN.pdf — Heraeus GPP 1260 (520–620 / 580–620 °C, molho, secagem, defeitos, 200 ciclos) · [2] https://vibrantz.com/ps_cat/glass-colors-and-materials/ — Vibrantz, linha VPS para borossilicato · [3] https://www.milestonedecalart.com/pages/glass-custom-decals — Milestone, decalque para vidro · [4] https://artdecalenterprises.com/application-firing/ — Art Decal (520–580 °C, 10–20 min, 6–8 h) · [5] https://cdn.shopify.com/s/files/1/0508/7671/1066/files/Glass_Firing_Instructions_MDA_2025.pdf — Milestone, curva de vidro e borossilicato · [6] https://vibrantz.com/wp-content/uploads/2025/04/Gold-Free-Purple-Colors-Tech-Info-ENG-6.pdf — Vibrantz, malha 73–120 · [7] https://pim.heraeus.com/datasheets/HPM/PC/Heraeus-HPM-PC_SGP_41_UV_H_Datasheet-EN.pdf — Heraeus, cover coat 32HD · [8] https://www.schott.com/en-us/products/borofloat/technical-details — Schott Borofloat · [9] https://www.corning.com/content/dam/corning/media/worldwide/csm/documents/Soda_Borosilicate_7740.pdf — Corning 7740 · [10] https://laws-lois.justice.gc.ca/eng/Regulations/SOR-2016-175/FullText.html — Canadá SOR/2016-175 (20 mm, 4 / 0,4 mg/L) · [11] https://www.consumerreports.org/product-safety/how-safe-is-that-painted-drinking-glass — zona de 20 mm, Prop 65 e padrão voluntário FDA · [12] https://www.din.de/en/wdc-proj:din21:366470128 — DIN, EN 12875-1 · [13] https://store.astm.org/c0676-04r19.html — ASTM C676 · [14] https://store.astm.org/c0927-25a.html — ASTM C927 · [15] https://pim.heraeus.com/datasheets/HPM/PC/Heraeus-HPM-PC_GGP_1233_D_TH_H_Datasheet-EN.pdf — Heraeus GGP 1233 (verso avermelhado) · [16] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Marabu_Ultra_Glass_UVGL_Tech_Data_Sheet.pdf — Marabu UVGL · internas: [BX], [FG], [GE], [GR], [GF] (caminhos em V01); [DQ] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/14-POP-QUEIMA-DECALQUE-RASCUNHO.md` e `13-O-QUE-FOI-DEFINIDO.md` §10; [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`

### V03 — Serigrafia direta vitrificável (com queima)
*Família:* Vidro, cerâmica e porcelana · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* silk vitrificável, esmalte cerâmico direto, ACL (applied ceramic label) em garrafa, serigrafia termoplástica (hot-melt), serigrafia a quente

1. **O que é.** A tinta vitrificável (pó de vidro + pigmento em meio de impressão) é impressa direto na peça, em silk plano ou cilíndrico, e depois queimada. Na versão termoplástica a tinta é sólida e derrete numa tela de aço aquecida; seca na hora ao tocar o vidro frio, o que permite várias cores seguidas [1].
2. **Onde a Promo faz.** NÃO VERIFICADO — nenhuma fonte interna mostra serigrafia direta com queima. O funil Silk Decalque SD01 [BX] imprime papel de decalque, não a peça. A variante `SERIGRAFIA_EPOXI_VIDRO` do Gifts é epóxi sem queima (ver S04) [GF].
3. **Materiais.** Compatíveis: vidro sodo-cálcico (copos, garrafas) [1][2]; porcelana e cerâmica vidradas com cor on-glaze [3]. Incompatíveis: peça cônica forte, com alça no caminho da tela ou relevo (usar V01/V02); borossilicato só com tinta própria [DQ]; parede dupla não vai ao forno [DQ]. Cor do produto muda o resultado: sim, igual a V02.
4. **Arte.** Vetor, uma tela e uma passada por cor · nº máx. de cores: a medir no Fast · degradê: retícula com malha fina, a medir · traço e texto mínimo: a medir no Fast · branco por baixo em vidro transparente quando a cor precisa cobrir (a medir).
5. **Equipamento e insumos.** Máquina de silk plana ou cilíndrica (para termoplástica: tela de aço inox aquecida e controle de temperatura) · esmaltes vitrificáveis em pasta ou termoplásticos · forno de queima (Jung [DQ]) · gabarito de giro para copo/garrafa.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Tipo de tinta | — | pasta a frio (com meio/óleo) · termoplástica (hot-melt) | [1][4] |
| Malha — pasta a frio | fios/cm | 73–120 poliéster | [4] |
| Malha — termoplástica | mesh aço inox | 400–500 (425–500 para mais resistência) | [1] |
| Temperatura da tela termoplástica | °C | 65–75; pré-fundir a pasta a no máx. 80 °C | [1] |
| Dureza do rodo | Shore A | 60–75, afiado | [1] |
| Pico — vidro sodo-cálcico | °C | 560–620 (pasta Heraeus); 580–650 (tintas sem chumbo para copos, Fraunhofer); 580–600 (série VS Vibrantz) | [1][2][5] |
| Pico — garrafa de vidro | °C | 600–640 | [1] |
| Pico — porcelana (on-glaze) | °C | 780–880 (mesma faixa de V01) | [3] |
| Subida e ventilação | — | lenta e ventilada até ~400 °C (fase crítica 200–400 °C) | [1] |
| Resfriamento | — | não cortar de forma brusca; borossilicato devagar até abaixo de ~500 °C | [1][DQ] |
| Consumo de pasta de metal precioso | g/100 cm² | 0,15–0,30 | [1] |
| Secagem entre cores (pasta a frio) | min | a medir no Fast | — |
| Lava-louças (vidro) | ciclos | ≥200 = durável (critério Heraeus); impressão direta resiste mais que decalque | [1][6] |
| Carga do forno | peças | a medir no Fast; forno cheio deixa contorno borrado | [1] |

7. **Preparo do produto.** Peça limpa, seca e na temperatura da sala (condensação dá furinhos) [1]. Garrafa com revestimento de fábrica (cold-end coating) pode exigir pré-queima para não escurecer o verso do ouro [1].
8. **Testes de qualidade e defeitos.** Fita adesiva após a queima; teste de geladeira (peça no freezer de um dia para o outro, volta à sala, fita: nada sai) [1]; lava-louças EN 12875-1 [7]; Pb/Cd na zona de boca ASTM C927 [8]. Defeitos: riscas (rodo riscado), impressão amassada (rodo cego), manchado/fosco (malha grossa, camada grossa), descasca no forno (camada grossa), tela entupida (tinta mal fundida, tela esfriou), contorno borrado (forno cheio) [1].
9. **Tempos e perda.** a medir no Fast (sem fonte de fabricante para tempo por peça).
10. **Segurança e ambiente.** Tela aquecida e tinta fundida: luva térmica. Forno: exaustão até ~400 °C. Esmalte com chumbo/cádmio: FISPQ; preferir linha sem chumbo [5].
11. **Alertas.** Existe hot-melt **orgânico** (não vitrificável) que usa tinteiro a 70–80 °C e tela a 80–90 °C (Vibrantz HGS01): não confundir com esmalte de queima [9]. Para vidro sem forno, a alternativa é a serigrafia UV (S03/S04) [6][DQ]. Mesmas regras de borossilicato e parede dupla de V02 [DQ].
12. **Fontes.** [1] https://pim.heraeus.com/datasheets/HPM/PC/Heraeus-HPM-PC_GGP_1233_D_TH_H_Datasheet-EN.pdf — Heraeus GGP 1233 D/TH (termoplástica, tela 65–75 °C, 560–620 °C, defeitos) · [2] https://www.isc.fraunhofer.de/content/dam/isc/de/documents/Publikationen/LeadfreeEnamels.pdf — Fraunhofer ISC, tintas sem chumbo 580–650 °C · [3] https://pim.heraeus.com/datasheets/HPM/PC/Heraeus-HPM-PC_GGP_5001_D-10_H_Datasheet-EN.pdf — Heraeus, porcelana 780–880 °C · [4] https://vibrantz.com/wp-content/uploads/2025/04/Gold-Free-Purple-Colors-Tech-Info-ENG-6.pdf — Vibrantz, 73–120 fios/cm em serigrafia direta e indireta · [5] https://vibrantz.com/ps_cat/glass-colors-and-materials/ — Vibrantz, séries VS/VN/VPS · [6] https://pim.heraeus.com/datasheets/HPM/PC/Heraeus-HPM-PC_GPP_1260_H_Datasheet-EN.pdf — Heraeus GPP 1260 (direta > decalque) · [7] https://www.din.de/en/wdc-proj:din21:366470128 — EN 12875-1 · [8] https://store.astm.org/c0927-25a.html — ASTM C927 · [9] https://vibrantz.com/wp-content/uploads/2023/02/Vibrantz_PC_Organic-Inks_HGS01_TDS_012023.pdf — Vibrantz HGS01, hot-melt orgânico · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [DQ] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/14-POP-QUEIMA-DECALQUE-RASCUNHO.md`

### V04 — Decalque à água sem queima (decalque frio)
*Família:* Vidro, cerâmica e porcelana · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* decalque frio, decalque orgânico, water-slide sem forno, decalque para impressora (laser/jato de tinta)

1. **O que é.** Decalque de papel water-slide impresso com tinta orgânica (silk solvente/UV, toner ou jato de tinta) e aplicado com água, sem forno. A tinta não funde na peça: a aderência e a durabilidade são menores que no decalque queimado [1].
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna).
3. **Materiais.** Compatíveis: vidro, cerâmica, metal pintado, plástico rígido liso, para peça decorativa ou de pouco uso (a validar). Incompatíveis: peça que vai a lava-louças ou contato com boca sem teste; superfície texturizada ou flexível. Cor do produto muda o resultado: sim — filme transparente some em fundo escuro sem branco por baixo (a medir).
4. **Arte.** Vetor ou bitmap (impressão digital no papel) · nº de cores: livre na digital, uma tela por cor no silk · degradê: sim na digital · traço e texto mínimo: a medir no Fast · branco por baixo: necessário em peça escura ou transparente quando a arte é clara (a medir).
5. **Equipamento e insumos.** Papel water-slide próprio para a impressora usada · verniz de proteção (cover coat ou verniz em spray, conforme o papel) · bacia de água morna, rodinho, esponja.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Tipo de papel/impressão | — | silk com tinta orgânica · laser/toner · jato de tinta (papel específico de cada um) | [1] |
| Temperatura da água | °C | 20–30 (referência do decalque cerâmico; mesmo princípio de soltura) | [2] |
| Tempo de molho | s | a medir no Fast (depende do papel) | — |
| Secagem / cura após aplicar | h | a medir no Fast (sem ficha de fabricante encontrada) | — |
| Cura térmica opcional | °C / min | a medir no Fast (sem ficha de fabricante encontrada) | — |
| Lava-louças | ciclos | sem dado de fabricante; tratar como "não vai à lava-louças" até teste | [1] |

7. **Preparo do produto.** Peça limpa, seca e sem gordura; tirar água e bolha com rodinho e limpar a cola com esponja, como em V01 [2].
8. **Testes de qualidade e defeitos.** Fita adesiva e risco com unha após a cura; lavagem à mão (nº de ciclos a definir). Defeitos esperados: bolha, borda que levanta, verniz amarelado, descolamento com água quente.
9. **Tempos e perda.** a medir no Fast.
10. **Segurança e ambiente.** Verniz em spray ou tinta solvente: ambiente ventilado e máscara para vapor orgânico conforme a FISPQ.
11. **Alertas.** Não vender como "decalque de porcelana": sem queima a decoração não é permanente [1]. Para durabilidade sem forno em vidro, a serigrafia UV (Marabu UVGL, ≥500 ciclos de lava-louças doméstica) é a alternativa com ficha técnica [3].
12. **Fontes.** [1] https://www.ceramicindustry.com/articles/92383-decals-101 — Ceramic Industry, decalque orgânico sem queima e menos durável · [2] https://pim.heraeus.com/datasheets/HPM/PC/Heraeus-HPM-PC_GPP_1260_H_Datasheet-EN.pdf — Heraeus, água 20–30 °C e aplicação · [3] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Marabu_Ultra_Glass_UVGL_Tech_Data_Sheet.pdf — Marabu UVGL · internas: —

### V05 — Jato de areia (jateamento)
*Família:* Vidro, cerâmica e porcelana · *Código no Gifts/Fast/Bitrix:* Gifts `JATO_AREIA` (17ª técnica-mãe, plana e 360°, desligada) · *Também chamada:* jateamento, jateado, sandblast, sandcarving, gravação por abrasivo, fosqueamento

1. **O que é.** Um jato de ar com abrasivo fino bate na peça e tira uma camada da superfície onde a máscara deixa aberto. Fica um fosco branco permanente no vidro; com mais tempo e máscara grossa dá para cavar em níveis (relevo) [1].
2. **Onde a Promo faz.** NÃO VERIFICADO — Gifts tem `JATO_AREIA` aprovada em 04/12/2026, desligada, plana e 360°, para vidro [GF]; regras do dono: vidro aceita jato de areia, porcelana não recebe jato de areia [MG]. Não há funil no Bitrix nem técnica no Fast [BX][FG].
3. **Materiais.** Compatíveis: vidro (copo, taça, garrafa, troféu, placa) [MG][1]. Incompatíveis: porcelana (regra do dono) [MG]; peça com pintura ou revestimento que não deve ser removido. Cor do produto muda o resultado: sim — o fosco aparece bem em vidro transparente ou colorido; em vidro já fosco quase não aparece.
4. **Arte.** Vetor, 1 cor (fosco) ou níveis de profundidade em relevo [1] · degradê: não (só retícula grossa, a medir) · traço e texto mínimo: dependem da espessura do filme, a medir no Fast · sem cor de base.
5. **Equipamento e insumos.** Cabine de jateamento com exaustão e coletor de pó · compressor com regulador e filtro de ar · pistola por sucção ou vaso de pressão · abrasivo (carbeto de silício, óxido de alumínio, microesfera ou mistura vidro + óxido) · máscara: filme fotossensível (photoresist, revelado com água) ou vinil adesivo recortado · gabarito giratório para 360°.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Abrasivo | — | carbeto de silício (melhor para vidro); óxido de alumínio também serve; mistura vidro + óxido é mais suave. **Nunca areia** (proibida no Brasil) | [3][4][5] |
| Granulometria | mesh | 180 SiC (uso geral em vidro); 120 ou mais fino com filme Rayzist; 150 SiC para cavar em níveis; mistura vidro/óxido 120–230 | [3][6][7][4] |
| Pressão — fosco com filme | psi (bar) | 25–35 (1,7–2,4) | [3] |
| Pressão — vaso de pressão | psi (bar) | 30–40 (2,1–2,8) | [6] |
| Pressão — cavar em níveis | psi (bar) | até 60 (4,1) com SiC 150 | [7] |
| Pressão — mistura vidro/óxido | psi (bar) | 20–70 (1,4–4,8) | [4] |
| Distância bico–peça | mm | 100–150 (4–6 pol) | [3][7] |
| Profundidade máxima | — | no máx. metade da espessura do vidro | [7] |
| Máscara | — | filme fotossensível (precisão fina) ou vinil adesivo | [1][6] |
| Tempo por peça | s | a medir no Fast | — |
| Exposição/revelação do filme | s | pela ficha do filme usado; a medir no Fast | — |

7. **Preparo do produto.** Vidro limpo e seco para a máscara colar sem bolha; bordas da máscara bem assentadas (o jato entra por baixo da borda solta). Fechar com fita as áreas que não devem ficar foscas.
8. **Testes de qualidade e defeitos.** Fosco uniforme, contorno nítido, sem jato "vazado" fora da arte; peça sem lasca nem trinca. Defeitos: borda serrilhada (máscara solta ou pressão alta), fosco manchado (distância ou tempo irregular), máscara rasgada (pressão alta para o filme), vidro furado/trincado (profundidade acima da metade) [7].
9. **Tempos e perda.** a medir no Fast.
10. **Segurança e ambiente.** No Brasil é proibido jatear com areia seca ou úmida (NR-15, Anexo 12, item 7, incluído pela Portaria 99/2004), por causa da silicose [5]. Mesmo com outro abrasivo: cabine fechada, exaustão com filtro, respirador para pó, óculos, protetor auricular; conferir na FISPQ do abrasivo o teor de sílica cristalina. Pó de vidro e abrasivo usado vão para resíduo sólido.
11. **Alertas.** O nome comercial "jato de areia" fica, mas o abrasivo nunca é areia [5]. Porcelana fora (regra do dono) [MG]. Parede dupla e vidro fino: profundidade baixa, só fosco. Para 360° precisa de gabarito giratório e máscara inteira em volta da peça.
12. **Fontes.** [1] https://www.sandcarver.org/introduction.htm — introdução ao sandcarving (filme fotossensível, níveis de profundidade) · [3] https://graphics-pro.com/?p=457043 — IKONICS: SiC 180, 25–35 psi, 4–6 pol · [4] https://www.mcmaster.com/sandblast-media — McMaster-Carr, mistura vidro/óxido 120–230 mesh, 20–70 psi · [5] https://www.guiatrabalhista.com.br/legislacao/portaria99.htm — Portaria 99/2004, NR-15 Anexo 12 item 7 · [6] https://cdn.shopify.com/s/files/1/0567/9946/1544/files/SR3000_and_SR2000_Product_Guide.pdf — Rayzist SR3000: 30–40 psi, grão 120 ou mais fino · [7] https://graphics-pro.com/?p=82960 — gravação em níveis: SiC 150, 60 psi, 4–6 pol, no máx. metade da espessura · internas: [GF] `~/projetos/Promo_Gifts_V4/supabase/migrations/20261205160000_tecnica_jato_areia_e_uvdig_papel.sql` e `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`; [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [FG] `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`

### V06 — Gravação química (ácida) em vidro
*Família:* Vidro, cerâmica e porcelana · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* gravação ácida, fosqueamento químico, creme de gravar vidro, etching cream, acidato

1. **O que é.** Um creme ou banho à base de bifluoreto de amônio (sal de flúor) ataca o vidro onde o estêncil deixa aberto e deixa um fosco fino e permanente. Não dá relevo: só fosco raso [1][2].
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna).
3. **Materiais.** Compatíveis: vidro sodo-cálcico liso (copo, taça, espelho, placa) [1]. Incompatíveis: plástico e acrílico, vidro com revestimento, porcelana. Cor do produto muda o resultado: sim — aparece em vidro transparente ou colorido; some em vidro já fosco.
4. **Arte.** Vetor, 1 cor (fosco) · degradê: não · traço e texto mínimo: dependem do estêncil, a medir no Fast · sem cor de base.
5. **Equipamento e insumos.** Creme de gravar (bifluoreto de amônio + bifluoreto de sódio) [2] · estêncil de vinil adesivo recortado ou estêncil próprio do fabricante · espátula plástica · pia com água corrente · EPI químico e gel de gluconato de cálcio à mão [3].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Produto | — | creme de bifluoreto de amônio/sódio (classe corrosiva, H314/H318) | [2] |
| Camada de creme | — | grossa, a ponto de não se ver o desenho do estêncil | [4] |
| Tempo de contato | min | 1 (instrução do fabricante do creme); não passar de 1 min | [1][4] |
| Enxágue | — | água corrente, primeiro morna | [4] |
| Estêncil | — | vinil adesivo ou estêncil do fabricante, bem assentado | [1] |
| Tempo por peça e perda | — | a medir no Fast | — |

7. **Preparo do produto.** Vidro limpo e desengordurado; estêncil bem colado, bordas assentadas para o creme não correr por baixo [1].
8. **Testes de qualidade e defeitos.** Fosco uniforme e contorno nítido após secar. Defeitos: fosco manchado (camada fina ou irregular), borda vazada (estêncil solto), área clara (bolha de ar no creme).
9. **Tempos e perda.** a medir no Fast.
10. **Segurança e ambiente.** Corrosivo à pele, dano grave aos olhos, tóxico se ingerido (H302, H314, H318) [2]; o bifluoreto libera ácido fluorídrico, que queima a pele [5]. Luva nitrílica longa, óculos de ampola, avental, ventilação; em contato com a pele, lavar e usar gel de gluconato de cálcio e procurar atendimento [3]. Descarte conforme a FISPQ do produto.
11. **Alertas.** Técnica artesanal, sem padrão industrial de tempo por peça; para escala, jato de areia (V05) ou laser UV são mais controláveis. Existe verniz UV "imitação de ácido" (Marabu UVGL 913/914) para efeito fosco sem flúor [6]. Ácido fluorídrico puro não entra no Fast.
12. **Fontes.** [1] https://www.orderrag.com/files/public/Armour-Stencil-Instructions.pdf — instrução do estêncil Armour (1 min de contato) · [2] https://cdn.shopify.com/s/files/1/0271/1574/9479/files/2020_Armour_Etch_MSDS.pdf — FISPQ Armour Etch 2020 · [3] https://www.solvay.com/sites/g/files/srpend221/files/2021-01/PSS-Ammonium-Bifluoride.pdf — Solvay, bifluoreto de amônio e gluconato de cálcio · [4] https://www.jacksonsart.com/media/pdf/armouretch.pdf — guia de uso Armour Etch (camada grossa, até 1 min, enxágue) · [5] https://cameochemicals.noaa.gov/chemical/8125 — NOAA CAMEO, bifluoreto de amônio · [6] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Marabu_Ultra_Glass_UVGL_Tech_Data_Sheet.pdf — Marabu UVGL, imitação de ácido · internas: —

## 9. Metal

### M01 — Estampagem/cunhagem
*Família:* Metal · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* die struck, pin estampado, cunhagem, medalha cunhada, chaveiro estampado, "minted medal", baixo/alto relevo em metal

1. **O que é.** Uma chapa de metal é prensada entre matrizes de aço gravadas com o desenho e depois recortada no contorno. O desenho fica em relevo no próprio metal; cor só entra se somar esmalte (M03/M04) ou impressão (M05).
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Quando aparece (pin, medalha, chaveiro de metal), é produto fabricado externo — brief `~/projetos/_tmp/claude/manual/validacao/tecnicas/00-BRIEF-E-EVIDENCIAS.md`, resumo M01–M09. **Esta FTPT é ficha de especificação para o fabricante: o que pedir no pedido e o que conferir no recebimento.**
3. **Materiais.** Compatíveis: latão, cobre, ferro (aço baixo carbono), alpaca, prata [1][2][5] · Incompatíveis: zamac (é fundido, ver M02), plástico · Cor do produto muda o resultado: sim — a cor final é a do banho (ouro, prata, níquel, cobre, envelhecido), não a do metal base.
4. **Arte.** Vetor (.ai/.eps/.pdf) [3] · cores: nenhuma (só metal; relevo em 2 níveis) · degradê: não [3] · traço mínimo de metal 0,2 mm [3] · texto mínimo 5 pt [3] · furo vazado mín. 2,5 mm (ideal 3 mm) [4] · cor de base: não se aplica.
5. **Equipamento e insumos.** No fabricante: matriz de aço cortada em CNC e temperada [2]; prensa (5 t citada para pin [2]; medalha ~300 t como exemplo [5]); faca de corte do contorno; forno de recozimento entre batidas [5]; polimento; galvanoplastia. Gabarito na Promo: nenhum — só conferência.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Metal base | lista | latão, cobre, ferro, alpaca, prata | [1][5] |
| Espessura da peça | mm | 1,5 (padrão; outras sob pedido) | [6] |
| Tamanho | mm | definir no pedido (maior lado) | — |
| Relevo | 2D/3D | 2D (2 níveis) na estampagem; cunhagem de medalha pode ter vários níveis | [5] |
| Nº de batidas | un. | 1 em baixo relevo; 2 ou mais em alto relevo/proof, com recozimento entre batidas | [5] |
| Força da prensa (referência) | t | pin ~5 · medalha ~300 (exemplo) | [2][5] |
| Banho/acabamento | lista | ouro, prata, níquel, níquel preto, cobre; envelhecido (oxidação química); polido; jateado | [1][5] |
| Traço mínimo de metal | mm | 0,2 | [3] |
| Texto mínimo | pt | 5 | [3] |
| Furo/vazado mínimo | mm | 2,5 (3 recomendado) | [4] |
| Fixação (pin) | lista | borboleta de metal, borboleta de borracha, ímã, alfinete — definir no pedido | [7] |
| Matriz/molde: dono e guarda | texto | definir em contrato (quem paga, quem guarda, por quanto tempo) | a negociar |
| Pedido mínimo | un. | a confirmar no orçamento | a medir no Fast |
| Prazo de produção (fábrica) | dias úteis | 10–12 (sem frete) | [1] |
| Níquel liberado (peça com contato prolongado com a pele) | µg/cm²/semana | ≤ 0,5 | [8][9] |

7. **Preparo do produto.** Nada na Promo. No recebimento: abrir amostra de cada lote, conferir banho sem manchas e fixação firme.
8. **Testes de qualidade e defeitos.** Aprovação de amostra física antes do lote · dimensional (paquímetro) contra o pedido · relevo nítido, sem "lavado" · névoa salina ASTM B117 (5 % NaCl) só se o cliente exigir — horas são combinadas, a norma não fixa critério [10] · níquel EN 1811:2023 se a peça encosta na pele por muito tempo [8][9] · item infantil vendido nos EUA: chumbo ≤ 100 ppm no metal e ≤ 90 ppm no revestimento (CPSIA) [11][12]; exigência brasileira para infantil NÃO VERIFICADA. Defeitos: rebarba no contorno, relevo raso, banho manchado ou descascando, oxidação, fixação solta, empeno.
9. **Tempos e perda.** Setup = fazer a matriz (embutido no prazo de 10–12 dias úteis [1]); por peça e perda: a medir no Fast (conferência de recebimento).
10. **Segurança e ambiente.** Prensa e galvanoplastia são do fabricante (esmagamento, efluente de banho). Na Promo: só manuseio; cuidado com ponta de alfinete na embalagem.
11. **Alertas.** Traço fino demais quebra na estampagem [3] · degradê não existe em metal puro: usar M05 · combinar com o cliente quem fica com a matriz antes de pagar · peça de ferro depende 100 % do banho para não enferrujar [1].
12. **Fontes.** [1] https://www.gs-jj.com/blogs/the-differences-between-soft-vs-hard-enamel-pins — metais, banhos, prazos · [2] https://wizardpins.com/blogs/blog/how-are-enamel-pins-made-knowing-the-truth-will-help-your-pin-design — molde de aço temperado, 5 t · [3] https://wizardpins.helpscoutdocs.com/article/61-are-there-general-guidelines-for-creating-artwork-for-enamel-pins — 0,2 mm, 5 pt, vetor · [4] https://alchemymerch.com/pages/file-prep-pins — furo 2,5–3 mm · [5] https://sites.google.com/a/medalit.com/index/support/guidelines-archive/aboutmintingmedals — cunhagem de medalha, 300 t, batidas, recozimento, acabamentos · [6] https://justawardmedals.com/article-a/484.htm — espessura padrão 1,5 mm · [7] https://lapelpinsplus.com/offsetprinted — tipos de fixação · [8] https://echa.europa.eu/documents/10162/13641/nickel_restriction_prolonged_contact_skin_en.pdf/b6f35357-da40-4a04-8085-fe42f6f543ab — REACH anexo XVII item 27 · [9] https://www.tuvsud.com/en/knowledge-hub/technical-updates/consumer-products-and-retail-essentials/eu-ec-adopted-en-1811-2023-for-nickel-release-reach-annex-xvii-restriction — EN 1811:2023 · [10] https://en.wikipedia.org/wiki/Salt_spray_test — névoa salina, limites · [11] https://www.cpsc.gov/FAQ/Total-Lead-Content — 100 ppm · [12] https://www.cpsc.gov/FAQ/Lead-in-Paint — 90 ppm · internas: brief (resumo M01–M09).

### M02 — Fundição sob pressão (zamac)
*Família:* Metal · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* die cast, zamac, zamak, liga de zinco, fundição em câmara quente, pin 3D, chaveiro 3D; (spin cast = fundição em molde de borracha, mais barata e menos detalhada)

1. **O que é.** Liga de zinco com ~4 % de alumínio é derretida e injetada sob pressão num molde de aço. Permite relevo 3D, vazados e formas que a estampagem (M01) não faz.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Quando aparece (chaveiro, pin, medalha, abridor de metal), é produto fabricado externo — brief, resumo M01–M09. **Esta FTPT é ficha de especificação para o fabricante: o que pedir e o que conferir no recebimento.**
3. **Materiais.** Compatíveis: Zamak 3 (padrão) e Zamak 5 (mais resistente, com cobre) [1][2] · Incompatíveis: latão/ferro em chapa (isso é M01) · Cor do produto muda o resultado: sim — cor final = banho (ouro, prata, bronze, envelhecido, preto) [3].
4. **Arte.** Vetor + referência 3D (desenho ou escultura digital para relevo graduado) [3] · cores: só se somar esmalte (M03/M04) · degradê: não (só via M05) · traço mínimo 0,2 mm [4] · texto mínimo 5 pt [4] · cor de base: não se aplica.
5. **Equipamento e insumos.** No fabricante: injetora de câmara quente (padrão para ligas de zinco) [5]; molde de aço (não de borracha) [3]; rebarbação, tamboreamento, galvanoplastia. Na Promo: nenhum.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Liga | código | Zamak 3 (ASTM B86 / EN 12844) ou Zamak 5 | [1][2] |
| Alumínio na liga | % | 3,5–4,3 | [1] |
| Faixa de solidificação | °C | Zamak 3: 381–387 · Zamak 5: 380–386 | [1] |
| Densidade (para estimar peso) | g/cm³ | 6,7 (Zamak 3) | [1] |
| Chumbo / cádmio na liga (limite da norma) | % máx. | Pb 0,005 · Cd 0,004 (ASTM B86-09b) | [2] |
| Espessura | mm | 1,5 padrão (outras sob pedido) | [3] |
| Relevo | 2D/3D | 2D (2+ níveis planos) ou 3D (graduado, molde mais caro) | [3] |
| Molde | tipo | aço (detalhe fino) × borracha/spin cast (barato, menos detalhe) | [3] |
| Banho/acabamento | lista | ouro, prata, bronze; brilhante ou envelhecido (envelhecido costuma ser mais barato) | [3] |
| Fixação/argola | lista | definir no pedido (argola, mosquetão, borboleta, ímã) | [7] |
| Molde: dono e guarda | texto | definir em contrato | a negociar |
| Pedido mínimo | un. | ≥ 300 do mesmo molde (exemplo de fabricante) | [3] |
| Prazo de produção | — | 12–15 dias úteis [6] a 5–8 semanas [3] (varia por fábrica) | [3][6] |
| Névoa salina | h | combinar com o cliente; zamac com cromo decorativo costuma ir para névoa acética (ASS/ASTM G85 A1) ou CASS | [8] |

7. **Preparo do produto.** Nada na Promo. No recebimento: peso por amostra (densidade 6,7 g/cm³ ajuda a detectar peça oca ou liga errada [1]).
8. **Testes de qualidade e defeitos.** Amostra física aprovada · dimensional e peso · banho sem bolha (bolha em zamac costuma indicar porosidade da fundição — sem fonte numérica) · névoa salina só com horas combinadas [8] · níquel EN 1811 se contato prolongado com a pele (≤ 0,5 µg/cm²/semana) [9] · infantil nos EUA: CPSIA 100/90 ppm de chumbo [10]. Defeitos: porosidade, bolha no banho, rebarba na linha de partição, falha de preenchimento em detalhe fino, quebra de argola, oxidação branca.
9. **Tempos e perda.** Setup = molde (dentro do prazo de 12–15 dias úteis a 5–8 semanas [3][6]); por peça e perda: a medir no Fast (recebimento).
10. **Segurança e ambiente.** Metal fundido e galvanoplastia ficam no fabricante. Na Promo: nenhum risco além de manuseio.
11. **Alertas.** Zamac é mais frágil que latão: argola e haste finas quebram — pedir amostra e teste de tração manual · relevo 3D encarece o molde [3] · área grande em baixo relevo fica "pelada" e muda o peso [3] · peça barata "spin cast" não tem o mesmo detalhe [3].
12. **Fontes.** [1] https://en.wikipedia.org/wiki/Zamak — composição, faixa de fusão, densidade, normas · [2] https://store.astm.org/b0086-11.html — ASTM B86 (limites Pb/Cd do B86-09b) · [3] https://justawardmedals.com/article-a/484.htm — molde de aço × borracha, 2D/3D, 1,5 mm, MOQ 300, 5–8 semanas · [4] https://wizardpins.helpscoutdocs.com/article/61-are-there-general-guidelines-for-creating-artwork-for-enamel-pins — 0,2 mm, 5 pt · [5] https://dynacast.com/hot-chamber-die-casting — câmara quente para zinco · [6] https://www.gs-jj.com/blogs/the-differences-between-soft-vs-hard-enamel-pins — die cast 12–15 dias úteis · [7] https://lapelpinsplus.com/offsetprinted — fixações · [8] https://en.wikipedia.org/wiki/Salt_spray_test — B117, ASS/CASS para zinco fundido com cromo · [9] https://echa.europa.eu/documents/10162/13641/nickel_restriction_prolonged_contact_skin_en.pdf/b6f35357-da40-4a04-8085-fe42f6f543ab — níquel · [10] https://www.cpsc.gov/FAQ/Total-Lead-Content — chumbo · internas: brief (resumo M01–M09).

### M03 — Esmalte duro
*Família:* Metal · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* hard enamel, esmalte polido, "cloisonné" (nome comercial; confirmar com o fabricante se é esmalte vítreo de verdade ou imitação)

1. **O que é.** A peça estampada (M01) ou fundida (M02) tem os rebaixos preenchidos com esmalte até o topo, cozido cor a cor, depois lixado e polido rente ao metal. Superfície lisa e plana, aspecto de joia.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Quando aparece (pin, medalha, chaveiro esmaltado), é produto fabricado externo — brief, resumo M01–M09. **Esta FTPT é ficha de especificação para o fabricante: o que pedir e o que conferir no recebimento.**
3. **Materiais.** Compatíveis: latão (padrão para esmalte duro) [1]; ferro e liga de zinco [2] · Incompatíveis: peça sem rebaixo (precisa de linha de metal separando as cores) · Cor do produto muda o resultado: a cor das linhas de metal é a do banho; o banho entra **depois** do polimento [2].
4. **Arte.** Vetor [3] · cores: Pantone sólidos coated, cada cor cercada por linha de metal [3]; sem metálicos (870s) e sem neon real [4] · degradê: não [3] · linha de metal mín. 0,15 mm [4] a 0,2 mm [3] · área de cor mín. 0,3 mm [3][4] · texto mín. 5 pt [3] · cor de base: não se aplica.
5. **Equipamento e insumos.** No fabricante: peça base (M01/M02), esmalte aplicado por seringa/máquina ou à mão [2], forno (uma queima por cor [5]), lixa/polimento, galvanoplastia. Na Promo: nenhum.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Metal base | lista | latão (padrão); ferro ou zinco se o cliente aceitar | [1][2] |
| Espessura | mm | 1,5 padrão | [6] |
| Nº de cores | un. | definir no pedido; cada cor = 1 queima | [5] |
| Cores (referência) | Pantone | Solid Coated (sem 870s metálicos e sem neon 800s) | [3][4] |
| Tolerância de cor | ΔE | sem fonte — aprovar por amostra física | a medir no Fast |
| Banho das linhas | lista | ouro, prata, níquel; preto só como níquel preto | [1][5] |
| Linha de metal mínima | mm | 0,15–0,2 | [3][4] |
| Área de cor mínima | mm | 0,3 | [3][4] |
| Acabamento | — | esmalte rente ao metal, polido | [2][5] |
| Fixação | lista | borboleta metal/borracha, ímã, alfinete | [7] |
| Molde: dono e guarda | texto | definir em contrato | a negociar |
| Prazo de produção | dias úteis | 10–12 (urgente 7–9) | [1] |
| Custo relativo | % | ~20–30 % mais caro que esmalte mole | [1] |
| Temperatura de cura do esmalte | °C | sem fonte | a medir no Fast |

7. **Preparo do produto.** Nada na Promo.
8. **Testes de qualidade e defeitos.** Amostra física aprovada (cor contra Pantone, à luz do dia) · superfície passando a unha sem degrau · olhar contra a luz: sem furo/bolha no esmalte · lascamento: queda de ~1 m sobre piso, sem norma (a medir no Fast) · níquel EN 1811 se contato prolongado [8] · infantil EUA: CPSIA 100/90 ppm [9]. Defeitos: bolha/furo no esmalte, cor invadindo a vizinha, esmalte abaixo do nível (polimento demais), risco de lixa no metal, banho manchado.
9. **Tempos e perda.** Prazo 10–12 dias úteis de fábrica [1]; perda: a medir no Fast.
10. **Segurança e ambiente.** No fabricante (forno, pó de lixamento, banho). Na Promo: nenhum.
11. **Alertas.** Cor sem linha de metal em volta não existe nesse processo [3] · preto nas linhas só com níquel preto [5] · detalhe fino demais → trocar por M05 ou "esmalte duro + impressão" [2] · prometer cor exata só depois da amostra.
12. **Fontes.** [1] https://www.gs-jj.com/blogs/the-differences-between-soft-vs-hard-enamel-pins — latão, prazos, custo · [2] https://wizardpins.com/blogs/blog/how-are-enamel-pins-made-knowing-the-truth-will-help-your-pin-design — ordem de banho e polimento · [3] https://wizardpins.helpscoutdocs.com/article/61-are-there-general-guidelines-for-creating-artwork-for-enamel-pins — 0,2/0,3 mm, Pantone, 5 pt · [4] https://alchemymerch.com/pages/file-prep-pins — 0,15 mm hard, sem metálico/neon · [5] https://vivipins.com/hard-enamel-vs-soft-enamel-pin/ — queima por cor, preto só níquel preto · [6] https://justawardmedals.com/article-a/484.htm — 1,5 mm · [7] https://lapelpinsplus.com/offsetprinted — fixações · [8] https://echa.europa.eu/documents/10162/13641/nickel_restriction_prolonged_contact_skin_en.pdf/b6f35357-da40-4a04-8085-fe42f6f543ab — níquel · [9] https://www.cpsc.gov/FAQ/Total-Lead-Content — chumbo · internas: brief (resumo M01–M09).

### M04 — Esmalte mole + resina
*Família:* Metal · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* soft enamel, esmalte sintético, esmalte com degrau; com resina por cima = "soft enamel + epoxy", "resinado"

1. **O que é.** A peça é banhada primeiro e depois recebe tinta nos rebaixos, abaixo da linha de metal (fica um degrau ao passar o dedo). Opcional: camada de resina epóxi transparente por cima, que alisa e protege.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Quando aparece (pin, chaveiro, medalha colorida), é produto fabricado externo — brief, resumo M01–M09. **Esta FTPT é ficha de especificação para o fabricante: o que pedir e o que conferir no recebimento.**
3. **Materiais.** Compatíveis: ferro ou liga de zinco [1]; aço [2] · Incompatíveis: peça sem rebaixo · Cor do produto muda o resultado: sim — o banho entra **antes** do esmalte e define a cor das linhas; dá para tingir o metal em cor Pantone [1].
4. **Arte.** Vetor [3] · cores: Pantone sólidos coated, separadas por metal [3] · degradê: não (só com impressão, M05) [1] · linha de metal mín. 0,1 mm [4] a 0,2 mm [3] · área de cor mín. 0,3 mm [3][4] · texto mín. 5 pt [3] · cor de base: não se aplica.
5. **Equipamento e insumos.** No fabricante: peça base (M01/M02), banho, esmalte por seringa/máquina, uma só cura no fim [2], resina epóxi gotejada e curada (opcional) [2][5]. Na Promo: nenhum.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Metal base | lista | ferro, liga de zinco | [1] |
| Espessura | mm | 1,5 padrão | [6] |
| Banho/acabamento | lista | ouro, prata, cobre, níquel, envelhecido; ou metal tingido em Pantone | [1][2] |
| Nº de cores | un. | definir no pedido | — |
| Cores (referência) | Pantone | Solid Coated | [3] |
| Tolerância de cor | ΔE | sem fonte — aprovar por amostra | a medir no Fast |
| Linha de metal mínima | mm | 0,1–0,2 | [3][4] |
| Área de cor mínima | mm | 0,3 | [3][4] |
| Resina epóxi por cima | sim/não | opcional; alisa o degrau e protege | [2][5] |
| Espessura da resina | mm | sem fonte | a medir no Fast |
| Fixação | lista | borboleta metal/borracha, ímã, alfinete | [7] |
| Molde: dono e guarda | texto | definir em contrato | a negociar |
| Prazo de produção | dias úteis | 7–10 (urgente 2) | [5] |

7. **Preparo do produto.** Nada na Promo.
8. **Testes de qualidade e defeitos.** Amostra física aprovada · degrau uniforme (sem esmalte transbordando na linha) · com resina: sem bolha, sem pó preso, sem resina escorrida na borda · amarelamento da resina: deixar 1 amostra ao sol e comparar (a medir no Fast) · aderência da tinta em área de teste: ASTM D3359 (fita; 5B = nada sai) quando houver área plana suficiente [8] · níquel EN 1811 se contato prolongado [9]. Defeitos: transbordo de cor, falha de preenchimento, bolha/pó na resina, resina amarelada, banho escuro por baixo de esmalte claro.
9. **Tempos e perda.** Prazo 7–10 dias úteis de fábrica [5]; perda: a medir no Fast.
10. **Segurança e ambiente.** No fabricante (solvente da tinta, resina epóxi bicomponente). Na Promo: nenhum.
11. **Alertas.** É a opção mais barata e mais rápida de pin colorido [5] · a resina esconde o degrau, mas o cliente que pediu "esmalte duro" vai notar a diferença — deixar escrito no pedido qual é · resina sobre peça com vazado pequeno escorre · ver R01 para resina sobre adesivo (outra técnica).
12. **Fontes.** [1] https://wizardpins.com/blogs/blog/how-are-enamel-pins-made-knowing-the-truth-will-help-your-pin-design — ferro/zinco, banho antes, metal tingido, degradê só impresso · [2] https://vivipins.com/hard-enamel-vs-soft-enamel-pin/ — ordem do processo, uma cura, epóxi opcional · [3] https://wizardpins.helpscoutdocs.com/article/61-are-there-general-guidelines-for-creating-artwork-for-enamel-pins — 0,2/0,3 mm, Pantone, 5 pt · [4] https://alchemymerch.com/pages/file-prep-pins — 0,1 mm soft · [5] https://www.gs-jj.com/blogs/the-differences-between-soft-vs-hard-enamel-pins — prazos, epóxi · [6] https://justawardmedals.com/article-a/484.htm — 1,5 mm · [7] https://lapelpinsplus.com/offsetprinted — fixações · [8] https://store.astm.org/d3359-23.html — ASTM D3359 · [9] https://echa.europa.eu/documents/10162/13641/nickel_restriction_prolonged_contact_skin_en.pdf/b6f35357-da40-4a04-8085-fe42f6f543ab — níquel · internas: brief (resumo M01–M09).

### M05 — Pin impresso (offset/digital + resina)
*Família:* Metal · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* offset printed pin, pin impresso, "photo dome", pin com impressão + epóxi, pin em aço inox impresso

1. **O que é.** A arte em 4 cores (CMYK) é impressa sobre a chapa de metal já recortada (offset, serigrafia ou UV digital) e coberta com resina epóxi ou verniz. É o caminho para degradê, foto e detalhe que o esmalte não faz.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Quando aparece (pin, chaveiro impresso), é produto fabricado externo — brief, resumo M01–M09. **Esta FTPT é ficha de especificação para o fabricante: o que pedir e o que conferir no recebimento.**
3. **Materiais.** Compatíveis: ferro ou latão estampado [1]; aço inox fino [2] · Incompatíveis: peça com relevo forte (impressão precisa de área plana) · Cor do produto muda o resultado: sim — a impressão vai sobre o metal banhado; área sem tinta mostra o banho [1].
4. **Arte.** Bitmap aceito (300 dpi no tamanho final) ou vetor [3] · cores: CMYK (cor aproximada; Pantone exato só por serigrafia) [2] · degradê: sim [2] · traço mínimo e texto mínimo: a medir no Fast (sem fonte) · cor de base: o metal ou banho; branco por baixo — sem fonte, perguntar ao fabricante.
5. **Equipamento e insumos.** No fabricante: estampagem do contorno, impressão offset CMYK [1] ou UV [2], resina epóxi gotejada ou verniz [1][2]. Na Promo: nenhum.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Metal base | lista | ferro ou latão estampado; aço inox | [1][2] |
| Processo de impressão | lista | offset CMYK · serigrafia (Pantone exato) · UV digital | [1][2] |
| Resolução da arte | dpi | 300 no tamanho final | [3] |
| Tolerância de cor | — | CMYK pode variar levemente; aprovar por prova | [2] |
| Proteção | lista | resina epóxi (domo) ou verniz | [1][2] |
| Espessura da peça | mm | sem fonte para pin impresso | a medir no Fast |
| Fixação | lista | borboleta metal/borracha, ímã, alfinete, abotoadura | [1] |
| Pedido mínimo | un. | 100 (exemplo de fabricante) | [1] |
| Prazo de produção | dias úteis | 7–10 | [1] |

7. **Preparo do produto.** Nada na Promo.
8. **Testes de qualidade e defeitos.** Prova de cor aprovada · registro da impressão com o contorno · resina sem bolha, sem pó, sem amarelar (amostra ao sol — a medir no Fast) · risco: unha sobre a resina não marca · níquel EN 1811 se contato prolongado [4]. Defeitos: impressão deslocada do recorte, cor fora (CMYK), bolha na resina, borda branca do metal aparecendo, resina riscada (UV sem domo risca mais [2]).
9. **Tempos e perda.** 7–10 dias úteis de fábrica [1]; perda: a medir no Fast.
10. **Segurança e ambiente.** No fabricante. Na Promo: nenhum.
11. **Alertas.** Use quando a arte tem degradê, foto ou mais cores do que o esmalte aguenta · cor de marca crítica: pedir serigrafia ou esmalte com Pantone [2] · impressão UV sem domo risca mais que a com epóxi [2].
12. **Fontes.** [1] https://lapelpinsplus.com/offsetprinted — base ferro/latão, CMYK offset, epóxi, MOQ 100, 7–10 dias, fixações · [2] https://www.gs-jj.com/blogs/the-differences-between-soft-vs-hard-enamel-pins — inox, CMYK × Pantone, epóxi, UV · [3] https://alchemymerch.com/pages/file-prep-pins — 300 dpi · [4] https://echa.europa.eu/documents/10162/13641/nickel_restriction_prolonged_contact_skin_en.pdf/b6f35357-da40-4a04-8085-fe42f6f543ab — níquel · internas: brief (resumo M01–M09).

### M06 — Fotocorrosão química
*Família:* Metal · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* fotogravação em metal, gravação química em metal, etching, photo etching, chemical etching, usinagem fotoquímica, placa/plaqueta gravada com pintura

1. **O que é.** Uma película fotossensível (resist) protege o metal; a arte é exposta à luz UV por um fotolito, revelada, e o ácido (em geral cloreto férrico) corrói só a área descoberta. Serve para baixo-relevo pintado (placas, plaquetas, marcador de página) ou para recortar peças finas.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Quando aparece (placa, plaqueta, chaveiro de inox gravado), é produto fabricado externo — brief, resumo M01–M09. **Esta FTPT é ficha de especificação para o fabricante: o que pedir e o que conferir no recebimento.** Não confundir com V06 (gravação ácida em vidro).
3. **Materiais.** Compatíveis: latão, cobre, alpaca, aço inox, aço, alumínio, níquel, bronze fosforoso [1][2] · Incompatíveis: metal grosso (> ~2 mm) [1]; plástico · Cor do produto muda o resultado: sim — o fundo é o metal (escovado, polido); o rebaixo recebe tinta [3].
4. **Arte.** Vetor (vira fotolito) [1] · cores de pintura: Pantone, uma cura por cor [3] · degradê: só em retícula (meio-tom) [4] · traço e texto mínimos: dependem da espessura da chapa — sem número de fonte, pedir ao fabricante · cor de base: o metal.
5. **Equipamento e insumos.** No fabricante: fotolito, laminação de resist UV, insoladora a vácuo, revelação, linha de spray com cloreto férrico aquecido, neutralização e enxágue, remoção do resist [1]; pintura epóxi no rebaixo e raspagem do excesso [3].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Metal | lista | latão, inox, cobre, alpaca, aço, alumínio | [1][2] |
| Espessura da chapa (processo) | mm | 0,013–2,03 | [1] |
| Espessura usual de plaqueta | mm | 0,5–1,6 (3,2 não é raro) | [3] |
| Profundidade do rebaixo (plaqueta pintada) | mm | 0,025–0,13 | [3] |
| Velocidade de corrosão | mm/min por lado | 0,013–0,025 | [1] |
| Agente de corrosão | — | cloreto férrico (inox e ligas de cobre) | [1][2] |
| Tolerância dimensional (peça recortada) | — | ~±20 % da espessura | [2] |
| Pintura do rebaixo | tipo | tinta epóxi, cor Pantone | [3] |
| Acabamento do fundo | lista | escovado (#4 em inox), polido | [3] |
| Fotolito (custo/prazo de referência) | US$ / dias | < 350 / ≤ 2 | [1] |
| Pedido mínimo e prazo | un. / dias | sem fonte | a medir no Fast |

7. **Preparo do produto.** Nada na Promo.
8. **Testes de qualidade e defeitos.** Profundidade do rebaixo (relógio comparador ou paquímetro de profundidade) contra o pedido · tinta só no rebaixo, sem borrão no fundo · aderência da tinta: ASTM D3359 (5B a 0B) [5] · nitidez de letra pequena com lupa. Defeitos: subcorte (rebaixo mais largo que a arte) [3], borda serrilhada, fundo manchado pelo ácido, tinta escorrida, rebaixo raso demais para segurar tinta (comum em inox) [6].
9. **Tempos e perda.** Corrosão de 0,1 mm leva ~4–8 min por lado pela taxa de [1] (cálculo); setup, por peça e perda: a medir no Fast.
10. **Segurança e ambiente.** Cloreto férrico: corrosivo para metais e tecidos, lesão grave nos olhos, cheiro de ácido clorídrico; lavar pele/olho 30 min em água corrente; não jogar no esgoto [7]. Luvas nitrílicas, óculos de proteção, avental, exaustão. Tudo no fabricante; a Promo não manipula.
11. **Alertas.** Inox corrói raso com cloreto férrico comum e a tinta não "pega" se o rebaixo for raso [6] · traço fino some por subcorte: engrossar a arte · para 1 a 10 peças, o laser de fibra interno (L01) costuma ser mais simples — avaliar antes de mandar para fora.
12. **Fontes.** [1] https://en.wikipedia.org/wiki/Photochemical_machining — espessura, taxa, cloreto férrico, etapas, custo do fotolito · [2] https://fotofab.com/services/etching/precision-chemical-etching/ — ±20 % da espessura, materiais, cloreto férrico · [3] https://www.cubbison.com/blog/the-manufacturing-process-behind-etched-metal-nameplates — chapas 0,020–0,063", rebaixo 0,001–0,005", pintura epóxi, subcorte · [4] https://hub.geminimade.com/knowledge/etched-plaques-product-specifications — foto em meio-tom · [5] https://store.astm.org/d3359-23.html — ASTM D3359 · [6] https://finishing.com/19/53.shtml — inox raso com cloreto férrico (fórum) · [7] https://cameochemicals.noaa.gov/chemical/3467 — perigos do cloreto férrico · internas: brief (resumo M01–M09).

### M07 — Gravação mecânica (fresa CNC, pantógrafo, ponta de diamante)
*Família:* Metal · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* gravação rotativa, fresagem, pantógrafo, gravação com ponta de diamante (diamond drag), riscador, "engraving" mecânico

1. **O que é.** Uma ferramenta tira material do produto: fresa girando (CNC ou pantógrafo) faz sulco com profundidade; ponta de diamante sem girar risca a superfície e deixa traço brilhante. Não usa tinta (pode pintar o sulco depois).
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Quando aparece (placa, troféu, plaqueta gravada), é serviço/produto externo — brief, resumo M01–M09. **Esta FTPT é ficha de especificação para a gravadora: o que pedir e o que conferir no recebimento.**
3. **Materiais.** Compatíveis: latão, alumínio, aço inox, prata, plástico de gravação bicamada/acrílico (fresa) [1][2] · Incompatíveis: vidro e cerâmica com fresa comum (usar V05/L04); peça curva sem dispositivo · Cor do produto muda o resultado: sim — sulco em metal escovado contrasta pouco; em plástico bicamada aparece a cor de baixo.
4. **Arte.** Vetor (caminho de ferramenta) · cores: 1 (o próprio metal) ou pintura no sulco · degradê: não · traço mínimo = diâmetro da ponta da ferramenta (sem número de fonte) · ponta de diamante usa fonte de traço simples · cor de base: não se aplica.
5. **Equipamento e insumos.** Gravadora CNC de bancada (ex.: linha Roland EGX) ou pantógrafo; fresas de metal duro de 1 ou 2 cortes; ponta de diamante (scraper) [2]; fita dupla face ou morsa/gabarito para travar a peça.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Ferramenta | tipo | fresa rotativa · ponta de diamante (sem rotação) | [2] |
| Rotação do eixo (fresa) | rpm | 5.000–10.000 (EGX-30A) · até 20.000 (EGX-350) · 8.000–30.000 (EGX-600) | [1][3][4] |
| Rotação com ponta de diamante | rpm | 0 (rotação desligada) | [2][5] |
| Profundidade padrão | mm | 0,1 (padrão do EGX-20) | [6] |
| Profundidade maior | mm | em várias passadas, menos material por passada | [2] |
| Ajuste se o acabamento sair áspero / plástico derreter | — | reduzir velocidade de avanço / reduzir rotação | [2] |
| Pintura do sulco | sim/não | opcional — definir no pedido | — |
| Velocidade de avanço | mm/s | sem fonte por material | a medir no Fast |
| Pedido mínimo e prazo | — | sem fonte | a medir no Fast |

7. **Preparo do produto.** Peça limpa e travada sem folga; nível conferido (a profundidade varia se a peça estiver torta). No recebimento: nada.
8. **Testes de qualidade e defeitos.** Profundidade com paquímetro de profundidade · traço contínuo, sem falha · letra legível a olho nu a ~30 cm (critério a medir no Fast). Defeitos: profundidade desigual (peça desnivelada), rebarba no sulco, ferramenta quebrada no meio, traço de diamante falhando em superfície ondulada, risco fora da arte por peça solta.
9. **Tempos e perda.** a medir no Fast.
10. **Segurança e ambiente.** Cavaco quente e afiado: óculos de proteção, não limpar com a mão; ruído do eixo; proteção da máquina fechada; pó de plástico/metal com aspiração. Sem COV se não houver pintura.
11. **Alertas.** Para marcar metal em brinde, o laser de fibra interno (L01) faz o mesmo sem ferramenta e sem gabarito — usar M07 só quando o cliente quer sulco físico (troféu, placa clássica) · fonte comum (contorno) com ponta de diamante sai "oca": usar fonte de traço simples · peça banhada: o sulco atravessa o banho e expõe o metal de baixo (pode oxidar).
12. **Fontes.** [1] https://uscutter.com/content/PDFs/Roland-EGX-30A_Datasheet.pdf — EGX-30A 5.000–10.000 rpm · [2] https://www.manualslib.com/manual/75327/Roland-Egx-600.html?page=138 — exemplos de parâmetros, diamante sem rotação, várias passadas, ajuste de velocidade · [3] https://www.manualslib.com/manual/876288/Roland-Egx-350.html?page=24 — EGX-350 até 20.000 rpm · [4] https://pdf.directindustry.com/pdf/roland/egx-600-400/17942-595352.html — EGX-600/400 8.000–30.000 rpm · [5] https://www.manualslib.com/manual/603359/Roland-Egx-30a.html?page=37 — REVOLUTION OFF para gravar sem rotação · [6] https://www.manualslib.com/manual/645890/Roland-Egx-20.html?page=45 — profundidade padrão 0,1 mm · internas: brief (resumo M01–M09).

### M08 — Micropercussão (dot peen) e punção
*Família:* Metal · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* dot peen, marcação por micropercussão, puncionadora pneumática/eletromagnética, riscador (scribing); punção = letra-punção, tipo de aço, marcação a martelo/prensa

1. **O que é.** Uma agulha de metal duro bate milhares de vezes por segundo e forma letras, números e códigos por pontos afundados no metal. Punção é o mesmo princípio com um tipo inteiro (letra) batido de uma vez a martelo ou prensa.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Quando aparece (numeração de série, ferramenta, chaveiro de aço), é feito pelo fabricante — brief, resumo M01–M09. **Esta FTPT é ficha de especificação para o fabricante: o que pedir e o que conferir no recebimento.**
3. **Materiais.** Compatíveis: de plástico rígido a aço temperado até ~60 HRC [1][2] · Incompatíveis: chapa fina que deforma, peça com banho decorativo que não pode trincar, vidro e cerâmica · Cor do produto muda o resultado: sim — a marca é só sombra/relevo, sem cor; contraste baixo em metal fosco.
4. **Arte.** Texto, números, logotipo simples e código Data Matrix em fonte de pontos (ex.: 5×7) [1] · cores: nenhuma · degradê: não · traço mínimo = diâmetro do ponto · texto mínimo: ~3×2 mm na fonte 5×7 de referência [1] · cor de base: não se aplica.
5. **Equipamento e insumos.** Marcadora de bancada ou portátil (ex.: Telesis BenchMark, SIC e-mark, Gravotech XF510p), agulha de metal duro intercambiável [1][2], controlador, gabarito para travar a peça. Punção: jogo de letras-punção de aço e martelo/prensa.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Profundidade da marca | mm | 0,03–0,34 (BenchMark 200) · até 0,3 (SIC e-mark) | [1][2] |
| Dureza máxima do material | HRC | ~60 | [1][2] |
| Nível de força | níveis | 9 níveis ajustáveis (SIC e-mark) | [2] |
| Velocidade de marcação | caracteres/s | 3 (BenchMark 200, fonte 5×7) a 12 (Gravotech XF510p) | [1][3] |
| Altura de caractere de referência | mm | 3 × 2 (fonte 5×7) | [1] |
| Agulha | material | metal duro (carboneto de tungstênio) | [4] |
| Distância agulha-peça e nº de pontos por mm | mm / pontos | sem fonte | a medir no Fast |
| Ruído | dB(A) | sem fonte | a medir no Fast |
| Punção manual: profundidade e força | mm / t | sem fonte | a medir no Fast |

7. **Preparo do produto.** Peça travada (vibração desloca a marca); superfície sem óleo grosso. No recebimento: nada.
8. **Testes de qualidade e defeitos.** Profundidade (relógio comparador) · legibilidade a olho nu e, em Data Matrix, leitura por leitor de código (critério a medir no Fast) · peça fina: conferir se não empenou. Defeitos: pontos desalinhados (peça solta), marca rasa (força baixa ou agulha gasta), deformação/empeno no verso, trinca de banho em volta da marca.
9. **Tempos e perda.** 3–12 caracteres/s pela máquina [1][3]; setup e perda: a medir no Fast.
10. **Segurança e ambiente.** Ruído e vibração: protetor auricular (nível a medir no Fast); proteção ocular; risco de prensar dedo. Sem tinta, sem COV.
11. **Alertas.** É marcação industrial (rastreio, série), não decoração de logo · em brinde com banho, o impacto pode trincar o banho · para marcar metal com logo, o laser de fibra interno (L01) dá acabamento melhor.
12. **Fontes.** [1] https://online.flippingbook.com/view/576354806/54 — catálogo Telesis, BenchMark 200: 3 car/s, 0,03–0,34 mm, até RC60 · [2] https://machexhibition.com/wp-content/uploads/2024/03/SIC-MARKING-E-MARK.pdf — SIC e-mark: 9 níveis de força, até 0,3 mm, 60 HRC (página fora do ar em 06/12/2026; dado lido no resumo da busca) · [3] https://www.gravotech.us/products/dot-peen-scribing-machines/xf510p — 12 car/s (página recusou acesso automático; dado lido no resumo da busca) · [4] https://machexhibition.com/wp-content/uploads/2024/03/SIC-MARKING-E-MARK-XL.pdf — agulha de carboneto de tungstênio · internas: brief (resumo M01–M09).

### M09 — Marcação eletroquímica
*Família:* Metal · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* gravação eletrolítica, eletroerosão química de marcação, electro-etching, electrochemical marking/etching, marcação com estêncil

1. **O que é.** Um estêncil com a arte é posto sobre o metal; uma almofada com eletrólito passa corrente de baixa tensão pelas aberturas. Em corrente alternada (AC) forma óxido escuro na superfície; em corrente contínua (DC) remove metal e deixa marca clara gravada [1].
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Quando aparece (ferramenta, faca, peça de inox marcada), é feito pelo fabricante — brief, resumo M01–M09. **Esta FTPT é ficha de especificação para o fabricante: o que pedir e o que conferir no recebimento.**
3. **Materiais.** Compatíveis: metais condutores, em especial aço inox [1][2] · Incompatíveis: plástico, vidro, cerâmica, metal pintado ou com verniz (não conduz) · Cor do produto muda o resultado: sim — AC dá marca escura; DC dá marca clara com brilho metálico [1].
4. **Arte.** Vetor ou foto convertida em estêncil (estêncil fotográfico ou estêncil de fibra de nylon/teflon) [1] · cores: 1 (preto ou claro) · degradê: não · traço e texto mínimos: dependem do estêncil — sem fonte · cor de base: não se aplica.
5. **Equipamento e insumos.** Fonte de marcação AC/DC, eletrodo/almofada, estêncil, eletrólito (marcação) e neutralizador (limpeza pós-marcação) [3][4].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Tensão | V | 15–20 (inox, DC) · exemplos de 20–40 em patente antiga | [1][5] |
| Corrente | A | 0,1–0,2 (DC) | [1] |
| Tipo de corrente | AC/DC | AC = marca preta (óxido) · DC = marca gravada clara | [1][2] |
| Tempo de contato | s | ~1 (até ~2 em exemplo de patente) | [1][5] |
| Pressão da almofada | kg/cm² | 0,18–0,25 | [1] |
| Profundidade (DC) | µm | 5–20 (inox SUS304) | [1] |
| Relação tempo × profundidade | — | quanto mais tempo, mais fundo, mas a borda borra | [3][5] |
| Eletrólito | tipo | levemente ácido; específico por metal (há eletrólito próprio para marca preta em inox em AC) | [1][2] |
| Pós-marcação | — | lavar com neutralizador, água ou água levemente alcalina | [1][3] |
| Vida do estêncil | marcas | até ~100.000 em sistema com estêncil poroso (exemplo de patente) | [6] |
| Pedido mínimo e prazo | — | sem fonte | a medir no Fast |

7. **Preparo do produto.** Superfície limpa, sem óleo e sem verniz (precisa conduzir); peça ligada ao polo da fonte. Depois: neutralizar e secar [1][3].
8. **Testes de qualidade e defeitos.** Contraste e nitidez a olho nu · em inox: ferrugem em volta da marca após 24 h indica neutralização falha (a medir no Fast) · névoa salina ASTM B117 se o cliente exigir, horas combinadas [7]. Defeitos: borda borrada (tempo demais) [5], marca fraca (eletrólito errado ou pouca corrente), mancha de eletrólito em volta, ferrugem pós-marcação, estêncil entupido ou rasgado.
9. **Tempos e perda.** ~1 s por marca de contato [1]; setup (estêncil) e perda: a medir no Fast.
10. **Segurança e ambiente.** Eletrólito ácido e neutralizador: luvas, óculos, lavar pele; baixa tensão, mas manter cabos e almofada secos; descarte do eletrólito usado conforme ficha de segurança do fornecedor.
11. **Alertas.** Exige metal nu e condutor: não funciona sobre peça pintada ou envernizada · sem neutralizar, inox enferruja em volta da marca [3] · AC e DC dão resultados opostos — escrever no pedido "marca preta" ou "marca gravada" · para logo em brinde de metal, o laser de fibra interno (L01) faz o mesmo sem eletrólito.
12. **Fontes.** [1] https://patents.google.com/patent/US5322613A/en — 15–20 V, 0,1–0,2 A, ~1 s, 5–20 µm, AC preto × DC claro, estêncil, lavagem · [2] https://datasheets.globalspec.com/ds/walter-surface-technologies/surfox-m/31aa19cd-7e8a-4fa7-932a-8739cb5d2fca — eletrólito para marca preta em inox (AC) · [3] https://www.mcmaster.com/products/electrochemical-etchers/ — neutralizador; mais tempo = mais fundo · [4] https://directindustry.com/prod/cougartron/product-165623-2371096.html — eletrólito × neutralizador · [5] https://patents.google.com/patent/US3748239A/en — 20–40 V, ~2 s, tempo maior borra a borda · [6] https://patents.google.com/patent/US4067790A/en — estêncil ~100.000 marcas · [7] https://en.wikipedia.org/wiki/Salt_spray_test — névoa salina · internas: brief (resumo M01–M09).

## 10. Madeira, couro e papel

### P01 — Pirografia
*Família:* Madeira, couro e papel · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* pirogravura, marca a fogo em madeira, ferro de marcar, branding iron, wood burning, pokerwork

1. **O que é.** Uma peça de metal quente — ponta de caneta ou cabeça de latão com o logo — queima a superfície da madeira e deixa a marca escura [1][2]. No brinde, o uso é o ferro elétrico com o logo, prensado com tempo controlado.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Hoje a madeira e o bambu da Promo recebem Laser CO₂ e UV digital [MG].
3. **Materiais.** Compatíveis: madeira maciça, bambu, couro de curtimento vegetal, alguns plásticos (com calor baixo) [2] · Incompatíveis: superfície pintada ou envernizada (queima o acabamento, fumaça tóxica); MDF e compensado com cola/resina (NÃO VERIFICADO — avaliar fumaça com o SESMT) · Cor do produto muda o resultado: sim — madeira clara dá bom contraste; madeira escura quase não mostra a marca. Madeira dura pede mais calor ou mais tempo que madeira mole [3].
4. **Arte.** Vetor · 1 "cor" (o tom da queima) · degradê: não no ferro (só à mão, com caneta) · traço e texto mínimos: a medir no Fast com o fornecedor do ferro · cor de base: não se aplica. O fornecedor grava a cabeça de latão com ~2,4 mm de fundo para a marca sair nítida [4].
5. **Equipamento e insumos.** Ferro elétrico com cabeça de latão gravada + controlador de temperatura (TCU) [2]; furadeira de bancada ou prensa sem impacto para descer o ferro reto [2]; ou caneta de pirografia de ponta sólida (temperatura fixa) ou de fio (temperatura regulável) [1]; suporte horizontal para o ferro; gabarito para a peça.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Aquecimento do ferro até estabilizar | min | 20–40 (madeira ~20) | [2] |
| Ajuste do controlador — madeira | % do TCU | ~70 (menos para madeira mole, mais para dura) | [2] |
| Tempo de contato — madeira (ferro elétrico) | s | 5–10 (faixa geral 3–15) | [2] |
| Ajuste / tempo — couro | % do TCU / s | 40–60 / 3–5 | [2] |
| Ajuste / tempo — plástico | % do TCU / s | 20–30 / ~1 | [2] |
| Temperatura máxima que a cabeça de latão aguenta | °C | 630 | [4] |
| Profundidade da gravação na cabeça de latão | mm | ~2,4 (3/32 pol.) | [4] |
| Temperatura real da cabeça (°C) | °C | a medir no Fast (termômetro infravermelho ou de contato) | — |
| Umidade da madeira | % | a medir no Fast | — |

7. **Preparo do produto.** Madeira crua, lixada, limpa e seca. Fazer a prova numa sobra da mesma madeira [2][3]. Umedecer de leve em volta da marca reduz a "sombra" (ghosting) no veio [3].
8. **Testes de qualidade e defeitos.** Visual → marca escura por igual, contorno legível, sem queimar em volta. Defeitos: marca escura demais/carvão (calor ou tempo alto — dá para lixar de leve) [3]; sombra em volta (ghosting) [3]; marca falhada em superfície irregular [3]; marca fraca (ferro ainda não estabilizou).
9. **Tempos e perda.** Aquecimento 20–40 min antes da 1ª peça [2]. Tempo por peça: o tempo de contato acima + manuseio (a medir no Fast). Perda: a medir no Fast.
10. **Segurança e ambiente.** Fumaça de madeira: exaustão no posto [2]; algumas madeiras causam alergia de pele, asma e irritação nos olhos [5]. Luva térmica; ferro sempre deitado no suporte; nunca resfriar o ferro em água; extintor perto [2]. Prensa/furadeira conforme NR-12 [6].
11. **Alertas.** Cada espécie de madeira pede o seu tempo — trocar o fornecedor da peça pede nova prova [3]. Cabeça superaquecida estraga o latão [2]. Couro com tinta ou acabamento solta fumaça tóxica — ver P02. Pirografia é alternativa barata ao Laser CO₂, mas com menos detalhe.
12. **Fontes.** [1] https://en.wikipedia.org/wiki/Pyrography — tipos de equipamento (ponta sólida × fio) · [2] https://brandingirons.com/pages/instructions-and-care — fabricante de ferros: aquecimento, ajuste e tempo por material, segurança · [3] https://brandingirons.com/blogs/make-your-mark/making-your-mark-a-reference-guide-for-electric-branding-irons — teste em madeira mole × dura, defeitos · [4] https://brandingirons.com/blogs/custom-branding-irons/leather — latão até 630 °C, gravação de 3/32 pol. · [5] https://doh.wa.gov/community-and-environment/contaminants/art-hazards/woodworking — Washington State Dept. of Health, riscos da madeira · [6] NR-12 (URL no C01 [11]) · internas: [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`

### P02 — Gravação em couro legítimo (marca a fogo, debossing hidráulico)
*Família:* Madeira, couro e papel · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* marca a fogo em couro, ferro de marcar, debossing, baixo relevo hidráulico, relevo a quente em couro, gravação cega em couro; com fita: hot stamping em couro (C01)

1. **O que é.** O logo entra no couro por pressão — a frio (couro vegetal umedecido), a quente (clichê aquecido, "marca a fogo") ou com prensa hidráulica. O couro afunda e escurece, sem tinta [1][2].
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Couro sintético hoje recebe hot stamping, Laser CO₂ e UV digital [MG]; patch de couro fica no X06.
3. **Materiais.** Compatíveis: couro de curtimento vegetal (aceita a frio umedecido e a quente; escurece bem) [1]; couro de cromo (só a quente, em prensa) [1] · Incompatíveis: couro com acabamento oleoso, encerado ou envernizado (patente) para marca escura [3]; camurça para traço fino (NÃO VERIFICADO) · Cor do produto muda o resultado: sim — couro claro mostra o escurecido; couro escuro mostra só o relevo.
4. **Arte.** Vetor · sem cor · degradê: não · traço e texto mínimos: a medir no Fast · cor de base: não se aplica. Couro mole e camurça pedem menos calor que couro grosso e firme [2].
5. **Equipamento e insumos.** Prensa sem impacto (de alavanca, balancim ou hidráulica) — nunca martelar clichê de magnésio [4]; clichê de latão ou magnésio; ferro elétrico com controlador para marca a fogo [4]; esponja/borrifador para umedecer o couro vegetal [1]; base de pedra ou mármore no trabalho manual [1].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Temperatura em que o couro encolhe (Ts) — curtimento vegetal | °C | 70–85 | [5] |
| Temperatura em que o couro encolhe (Ts) — curtimento ao cromo | °C | > 100 | [5] |
| Ferro elétrico — ajuste / tempo de contato | % do TCU / s | 40–60 (menos para couro fino) / 3–5 | [4] |
| Aquecimento do ferro | min | 15–20 | [4] |
| Clichê aquecido em couro (ponto de partida, gravação cega) | °C / s | 100–120 / 2–3 (fonte fraca) | [3] |
| Pressão da prensa hidráulica | kgf/cm² ou t | a medir no Fast | — |
| Umidade do couro vegetal a frio | — | umedecer e esperar penetrar alguns minutos | [1] |
| Espessura do couro | mm | anotar na ficha (couro fino pede menos pressão e calor) | [2][4] |

7. **Preparo do produto.** Identificar o curtimento (vegetal ou cromo) com o fornecedor. Vegetal a frio: umedecer com esponja e esperar alguns minutos [1]. A quente: couro seco e limpo; prova em sobra do mesmo lote [3].
8. **Testes de qualidade e defeitos.** Visual → relevo nítido e por igual. Marca deve continuar depois de 24 h (prova em sobra) [1]. Fricção em couro (ISO 11640) e suor (ISO 11641) só se o cliente pedir — critério a combinar. Defeitos: borda queimada ou endurecida (calor alto); relevo some (cromo prensado a frio) [1]; couro encolhido em volta da marca (calor acima do Ts com o couro úmido) [5]; marca torta (peça mexeu).
9. **Tempos e perda.** Setup e tempo por peça: a medir no Fast. Perda: a medir no Fast (couro é caro — prever sobras para prova).
10. **Segurança e ambiente.** Fumaça de couro queimado (couro com tinta ou acabamento pode soltar fumaça tóxica) — exaustão no posto. Luva térmica; ferro deitado no suporte [4]. Prensa hidráulica conforme NR-12 [6] — mão fora da área de prensagem.
11. **Alertas.** Couro de cromo não segura relevo a frio [1]; vegetal molhado encolhe com pouco calor (Ts baixo) [5]. Couro envernizado dá resultado imprevisível [3]. Se o cliente quer cor, é C01 (hot stamping com fita) ou X06 (patch).
12. **Fontes.** [1] https://cdn.shopify.com/s/files/1/0577/8253/4343/files/Identity_Guides_Stamping_Embossing_Leather.pdf — relevo em couro vegetal × cromo · [2] https://brandingirons.com/blogs/custom-branding-irons/leather — marca a fogo em couro · [3] https://ciofficial.com/blogs/studio-notes-1/hot-foil-stamping-on-leather-temperature-pressure-foil-and-the-problems-no-one-warns-you-about — gravação cega e foil em couro (blog de fornecedor; fonte fraca) · [4] https://brandingirons.com/pages/instructions-and-care — ajuste, tempo e tipo de prensa · [5] https://link.springer.com/doi/10.1186/s40494-019-0269-7 — Heritage Science 2019, temperatura de encolhimento do couro vegetal × cromo · [6] NR-12 (URL no C01 [11]) · ISO 11640 e ISO 11641 citadas pelo nome (página da norma não consultada) · internas: [MG] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md`

### P03 — Impressão offset
*Família:* Madeira, couro e papel · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* offset plano (folha), offset rotativo, litografia offset, impressão gráfica em quadricromia (CMYK)

1. **O que é.** A tinta passa da chapa para uma blanqueta de borracha e dela para o papel. É o processo de gráfica para tiragem média e grande em papel (caderno, bloco, embalagem, cartão), em CMYK e/ou cores especiais (Pantone).
2. **Onde a Promo faz.** Não usa hoje como técnica de gravação — impressão gráfica é serviço externo (NÃO VERIFICADO). **Esta ficha serve para especificar o pedido à gráfica e conferir o recebimento.**
3. **Materiais.** Compatíveis: papéis e cartões das categorias da ISO 12647-2 — couché (PC1, 80–250 g/m²), não revestido (PC5, 70–250 g/m²) e outros [1] · Incompatíveis: brinde rígido (plástico injetado, metal, vidro) — usar outra técnica · Cor do produto muda o resultado: sim — papel não revestido deixa as cores mais apagadas que o couché; declarar a categoria do papel no pedido [1].
4. **Arte.** PDF em CMYK + cores especiais declaradas · degradê: sim · traço e texto mínimos: a confirmar com a gráfica · cor de base: não (o branco é o papel). Perfil de cor do papel: couché premium = condição FOGRA51 (ISO 12647-2:2013) [2].
5. **Equipamento e insumos.** Na gráfica: impressora offset, gravação de chapa (CTP), tinta offset, solução de molha, blanqueta. Na Promo: só a prova de cor aprovada e o padrão de conferência.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Norma de processo | — | ISO 12647-2 (offset) | [1] |
| Categoria do papel | código | PC1 couché premium 80–250 g/m² · PC5 não revestido 70–250 g/m² · demais (PC2–PC8, rotativa) | [1] |
| Condição de impressão — couché premium | código | FOGRA51 (PS 1 premium coated, 115 g/m², ISO 12647-2:2013, curvas de ganho de ponto A para CMY e K) | [2] |
| Lineatura (lpi) | lpi | a confirmar com a gráfica | — |
| Ganho de ponto em 50 % | % | conforme a curva da norma para o papel — valor a pedir na prova da gráfica | [2] |
| Diferença de cor entre prova e impressão (ΔE) | ΔE | a combinar com o cliente / gráfica | — |
| Secagem antes de manusear / acabar | h | a confirmar com a gráfica | — |

7. **Preparo do produto.** Na Promo: arte fechada no perfil certo, prova de cor assinada e cores especiais com código Pantone [TG]. Acabamentos (verniz, laminação, relevo, foil) entram depois da impressão (P05, C01, C03).
8. **Testes de qualidade e defeitos.** Conferir com a prova aprovada sob a mesma luz. Fricção da impressão (ASTM D5264, Sutherland) [3] em embalagem → carga e ciclos a combinar. Defeitos: cor fora da prova, registro (cores desencontradas), decalque no verso (secagem), mancha de água, sujeira.
9. **Tempos e perda.** Prazo e perda: definidos pela gráfica (a medir na primeira compra).
10. **Segurança e ambiente.** Na gráfica, não na Promo: solventes de limpeza da blanqueta e aditivos da molha (COV) — FISPQ, luva e ventilação. Na Promo: nenhum.
11. **Alertas.** Offset compensa em tiragem grande; para pouca quantidade, usar P04 (digital). Não confundir o "offset seco" de copos (O04) com este offset. Pedir sempre a prova de cor e a categoria do papel por escrito.
12. **Fontes.** [1] https://de.wikipedia.org/wiki/ISO_12647 — ISO 12647: partes e as 8 categorias de papel da ISO 12647-2 com gramaturas · [2] https://registry.color.org/cmyk-registry/fogra51 — ICC, condição de impressão FOGRA51 · [3] https://www.astm.org/d5264-98r19.html — ASTM D5264 · internas: [TG] `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Banco de Dados - Tabelas/Tintas/GUIA_COMPLETO_TINTAS_PANTONE.md.txt`

### P04 — Impressão digital em papel (toner e jato de tinta)
*Família:* Madeira, couro e papel · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* impressão digital, impressão a laser (toner), eletrofotografia, HP Indigo (tinta líquida), jato de tinta (inkjet), impressão sob demanda

1. **O que é.** Impressão sem chapa, direto do arquivo: toner em pó fundido no papel (laser), tinta líquida eletrofotográfica ou jato de tinta. Serve para tiragem curta e para dados variáveis (nome por peça, ver O09).
2. **Onde a Promo faz.** Não usa hoje como técnica de gravação — impressão gráfica é serviço externo (NÃO VERIFICADO). A variante "UV digital em papel" do Gifts (nome da migration `20261205160000_tecnica_jato_areia_e_uvdig_papel.sql`) é UV digital (D01), não esta técnica.
3. **Materiais.** Compatíveis: papéis e cartões aceitos pela impressora (lista do fabricante) · Incompatíveis: brinde rígido (usar D01) · Cor do produto muda o resultado: sim — papel colorido muda a cor impressa; não há branco por baixo na impressão comum.
4. **Arte.** PDF em CMYK · degradê: sim · traço e texto mínimos: a confirmar com a gráfica · cor de base: não. Se vai receber toner foil (C04), a área do foil deve ser impressa em toner preto sólido [1].
5. **Equipamento e insumos.** Na gráfica: impressora digital de toner, de tinta líquida ou de jato. Na Promo: só a prova aprovada.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Tecnologia | lista | toner seco · tinta líquida eletrofotográfica · jato de tinta | — |
| Gramatura aceita | g/m² | conforme a ficha da impressora usada pela gráfica | — |
| Resolução | dpi | a confirmar com a gráfica | — |
| Compatibilidade com foil digital | sim/não | toner foil só pega em toner seco [1]; foil sobre verniz UV digital aceita offset, HP Indigo, jato e toner [2] | [1][2] |
| Diferença de cor entre prova e impressão (ΔE) | ΔE | a combinar com o cliente / gráfica | — |

7. **Preparo do produto.** Arte fechada, prova aprovada, dados variáveis conferidos (planilha × prova) antes de imprimir.
8. **Testes de qualidade e defeitos.** Comparar com a prova aprovada. Fricção (ASTM D5264) [3] quando for embalagem. Toner: dobrar a folha no vinco → toner não pode descascar (critério a medir). Defeitos: toner trincando na dobra, cor variando entre folhas, faixas (jato), nome errado em dado variável.
9. **Tempos e perda.** Definidos pela gráfica (a medir na primeira compra).
10. **Segurança e ambiente.** Na gráfica. Na Promo: nenhum.
11. **Alertas.** Jato de tinta não aceita toner foil (C04 caminho a) [1]. Para acabamento de luxo em tiragem curta, combinar com C04 (b) ou P05 digital. Tiragem grande sai mais barata em P03.
12. **Fontes.** [1] https://www.mybinding.com/blog/post/foil-troubleshooting — toner foil só em toner seco · [2] https://scodix.com/wp-content/uploads/2022/01/Scodix-Ultra-2000-V4.pdf — Scodix: aceita offset, HP Indigo, jato e toner · [3] https://www.astm.org/d5264-98r19.html — ASTM D5264 · internas: [GF] `~/projetos/Promo_Gifts_V4/supabase/migrations/20261205160000_tecnica_jato_areia_e_uvdig_papel.sql` (só o nome do arquivo, citado no brief)

### P05 — Verniz localizado UV e acabamentos gráficos
*Família:* Madeira, couro e papel · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* verniz localizado, verniz UV com reserva, spot UV, verniz 3D/alto relevo, laminação BOPP (brilho, fosca, soft touch), plastificação, corte e vinco, hot stamping gráfico

1. **O que é.** Acabamentos depois da impressão em papel: verniz UV só em parte do desenho (plano ou em relevo 3D), laminação com filme, relevo, foil e corte e vinco (faca que corta e marca a dobra). Dão brilho, toque e proteção.
2. **Onde a Promo faz.** Não usa hoje como técnica de gravação — impressão gráfica é serviço externo (NÃO VERIFICADO).
3. **Materiais.** Compatíveis: papel e cartão impressos, laminados ou não (verniz digital: maioria dos laminados fosco/brilho e prints digitais) [1] · Incompatíveis: brinde rígido (para "verniz" em rígido, ver D01 com verniz) · Cor do produto muda o resultado: o verniz brilhante aparece mais sobre laminação fosca ou cor escura.
4. **Arte.** Vetor · arquivo separado só com a área do verniz (camada "verniz", 100 % de uma cor especial) · degradê: não no verniz plano; relevo 3D por camada · traço e texto mínimos: a confirmar com a gráfica · cor de base: não se aplica.
5. **Equipamento e insumos.** Na gráfica: verniz UV por serigrafia, offset ou digital (MGI/Scodix) [1][2]; laminadora com filme BOPP; faca de corte e vinco; relevo e foil (C01, C03, C04).
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Espessura do verniz UV digital — plano | µm | 7 (MGI JETvarnish 3D 52L) | [1] |
| Espessura do verniz UV digital — relevo 3D | µm | até 232 (MGI 52L) | [1] |
| Espessura do polímero — Scodix Ultra 2000 | µm | 5–250 | [2] |
| Papel aceito pelo verniz digital | g/m² | 135–600 (MGI 52L, mín. 150 µm) · 135–675 (Scodix Ultra 2000) | [1][2] |
| Espessura do verniz UV por serigrafia/offset | µm | a confirmar com a gráfica | — |
| Laminação (BOPP brilho, fosca, soft touch) | µm | a confirmar com a gráfica | — |
| Ordem dos acabamentos | — | impressão → verniz/laminação → foil → relevo por último | [3] |
| Corte e vinco: tolerância de registro | mm | a combinar com a gráfica | — |

7. **Preparo do produto.** Impressão seca antes do verniz e da laminação. Relevo sempre por último [3]. Verniz/foil digital: papel na lista de papéis recomendados do fabricante [2].
8. **Testes de qualidade e defeitos.** Fricção (ASTM D5264) [4] em embalagem. Dobra no vinco → laminação e verniz não podem trincar nem descolar (critério a medir). Registro do verniz sobre a impressão: tolerância a combinar. Defeitos: verniz deslocado, verniz trincado na dobra, laminação com bolha ou descolando no vinco, foil não pegando sobre laminação (filme errado).
9. **Tempos e perda.** Definidos pela gráfica (a medir na primeira compra).
10. **Segurança e ambiente.** Na gráfica: verniz UV não curado irrita a pele — luva nitrílica, óculos e lâmpada UV protegida; seguir a FISPQ. Na Promo: nenhum.
11. **Alertas.** Verniz e foil sobre laminação dependem do filme — pedir teste antes [1][2]. Relevo depois da laminação pode trincar o filme — por isso entra por último e com papel elástico [3]. Soft touch marca com dedo e risca — não usar em peça de muito manuseio sem teste.
12. **Fontes.** [1] https://www.konicaminolta.co.uk/en-gb/professional-printing/spot-varnishing-foiling-devices/mgi-jetvarnish-3d-52l — MGI JETvarnish 3D 52L, especificações · [2] https://scodix.com/wp-content/uploads/2022/01/Scodix-Ultra-2000-V4.pdf — Scodix Ultra 2000, ficha técnica · [3] https://www.iggesund.com/globalassets/iggesund/services/knowledge/iam/graphics-handbook/gh-pdf----en/embossing_and_debossing_in_practice.pdf — Iggesund, ordem dos acabamentos · [4] https://www.astm.org/d5264-98r19.html — ASTM D5264 · internas: —

## 11. Resinas e adesivos

### R01 — Adesivo resinado (doming)
*Família:* Resinas e adesivos · *Código no Gifts/Fast/Bitrix:* Gifts `ADESIVO` (resinado/doming, sem uso); O.S. "Adesivo Resinado"; SPOT `DOM`; Vision360 `AR` (correspondência provável, NÃO VERIFICADO) · *Também chamada:* doming, adesivo resinado, adesivo 3D, gota de resina, "resinado epóxi" (nome popular; a resina mais usada é poliuretano)

1. **O que é.** Adesivo impresso e recortado recebe uma gota de resina transparente que se espalha até a borda e cura formando uma lente abaulada. Dá relevo, brilho e protege a impressão.
2. **Onde a Promo faz.** **Externa** — gravadora com "Adesivo Resinado" [GR]; O.S. "Adesivo Resinado" [DS]; Gifts ADESIVO sem uso [GF]; fornecedor SPOT manda técnica DOM [FN]. Fontes: `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/`; `~/projetos/Promo_Design_V2/src/features/service-orders/types.ts:76-94`.
3. **Materiais.** Compatíveis (base): vinil impresso não poroso (R02/D05), metal, plástico liso [1]. Incompatíveis: base porosa/úmida, papel sem selagem, impressão com tinta higroscópica (com glicerina) [1]. Cor do produto muda o resultado: não (a cor é a do adesivo-base); aplicado sobre peça curva demais, a cúpula escorre.
4. **Arte.** Bitmap ou vetor; cores ilimitadas; degradê sim; formato com cantos arredondados (canto vivo e recorte interno fazem a resina escorrer — prática, a medir); traço e texto mínimos: a medir no Fast; peça pequena demais não segura a gota.
5. **Equipamento e insumos.** Adesivo-base impresso e recortado (D05) · resina PU bicomponente para doming (ex.: DC-2606, mistura 1:1) [1] · dosadora/bisnaga com misturador estático · mesa nivelada · sala desumidificada [1].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Proporção A:B | volume | 1:1 (DC-2606) — cada resina tem a sua; seguir a ficha | [1] |
| Viscosidade A/B a 25 °C | cP | 600 / 350 | [1] |
| Tempo de gel (100 g, 25 °C) | min | 7 – 10 | [1] |
| Cura a 25 °C | h | 24 – 36 | [1] |
| Dureza após cura | Shore D | 80 | [1] |
| Transmissão de luz (curada) | % | > 95 (360–1660 nm) | [1] |
| Intemperismo acelerado | h | QUV (ASTM G53) > 1.000 h sem trinca, bolha ou descasque; vida externa esperada 3–5 anos | [1] |
| Espessura da cúpula | mm | a medir no Fast | — |
| Dose de resina por cm² | g/cm² | a medir no Fast | — |
| Umidade da sala | % UR | "ambiente desumidificado" (sem número na ficha); a medir no Fast | [1] |
| Base impressa a solvente: degasagem antes do doming | h | ≥ 24 (regra de laminação do vinil; aplicar por analogia) | [2] |

7. **Preparo do produto.** Base seca, não porosa e sem umidade; vinil a solvente degasado [1][2]; mesa nivelada; não usar palito de madeira (umidade) [1]; ferramentas e frascos fechados (resina absorve umidade) [1].
8. **Testes de qualidade e defeitos.** Inspeção visual sob luz: sem bolha, sem escorrido; dureza ao toque após cura; envelhecimento UV (xenônio ISO 4892-2 / ASTM G155): a medir — ficha cita QUV ASTM G53 [1]. Defeitos: microbolhas (umidade) [1], resina escorrendo pela borda, cúpula baixa/achatada (dose ou desnível), cura incompleta/pegajosa (proporção errada), amarelamento, pó preso na superfície.
9. **Tempos e perda.** Cura 24–36 h a 25 °C antes de embalar [1]; setup e tempo por peça: a medir. Perda: a medir no Fast (externa hoje).
10. **Segurança e ambiente.** Parte B de PU costuma conter isocianato (sensibilizante) — confirmar na FISPQ da resina (não coletada); usar luvas nitrílicas, óculos e ventilação. Resina não curada não vai para o lixo comum: curar antes do descarte.
11. **Alertas.** Umidade é o inimigo nº 1 (bolha) [1]. Pedir ao fornecedor se a resina é PU ou epóxi e o dado de amarelamento (a ficha DC-2606 diz que resiste ao amarelamento) [1]. Resinado não aceita dobra se a resina for rígida (80D) [1]. Prazo maior por causa da cura de 24–36 h.
12. **Fontes.** [1] https://products.meridianadhesives.com/storage/downloads/ucyq5x3bw7d8egprsz9jd3evt0jelsnh/dc-2606-rev0623.pdf — DC-2606, resina de doming PU cristal · [2] https://graphics.averydennison.com/content/dam/averydennison/graphics/ap/en/Instructional-Bulletins/ib-4.14-introduction-to-digitally-printed-graphics-ap-en.pdf — Avery IB 4.14 · internas: [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/`; [DS] `~/projetos/Promo_Design_V2/src/features/service-orders/types.ts:76-94`; [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`; [FN] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/D_fornecedores.md`

### R02 — Adesivo de vinil impresso e/ou recortado
*Família:* Resinas e adesivos · *Código no Gifts/Fast/Bitrix:* Gifts `ADESIVO` (vinil recorte, sem uso); Bitrix Corte Mídia CM01–03 · *Também chamada:* adesivo vinil, vinil recortado, plotter de recorte, adesivo impresso, adesivo de parede/carro

1. **O que é.** Adesivo de PVC (vinil) colado no produto: recortado em vinil de cor sólida (só contorno, com fita de transferência) ou impresso e recortado (D05). É acabamento aplicado, não gravação.
2. **Onde a Promo faz.** NÃO VERIFICADO — Corte Mídia CM01–03 no Bitrix [BX]; Gifts ADESIVO vinil sem uso [GF]. Fontes: `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`.
3. **Materiais.** Compatíveis: superfícies lisas e planas — vidro, metal, plástico rígido, pintura curada [1]. Incompatíveis: superfície curva composta com vinil calandrado (usar fundido/cast) [1]; pintura fresca [1]; PP/PE/silicone de baixa energia: adesão a medir. Cor do produto muda o resultado: vinil sólido não; vinil transparente impresso sim.
4. **Arte.** Recortado: vetor, 1 cor por vinil (várias cores = camadas sobrepostas), sem degradê. Impresso: como D05. Texto e traço mínimos recortáveis: a medir no Fast.
5. **Equipamento e insumos.** Plotter de recorte (D05) · vinil calandrado (ex.: ORACAL 651, adesivo solvente permanente transparente) ou fundido (ORACAL 751/951) [1] · fita de transferência (ORATAPE HT55 papel / MT95 transparente) [1] · espátula.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Espessura do vinil calandrado (sem liner e adesivo) | µm | ≈ 63 (2,5 mil, ORACAL 651) | [1] |
| Tipo de adesivo | — | solvente, permanente, transparente (651); removível: escolher outra linha | [1] |
| Vida útil externa vertical (Zona 1) | anos | 6 cores/transparente; 4 metálico; 3 azul brilhante (651) | [1] |
| Resistência à temperatura (aplicado em alumínio) | °C | −40 a +80 | [1] |
| Temperatura mínima de aplicação | °C | ≈ 8 (46 °F) | [1] |
| Adesão (FINAT TM-1, após 24 h, em inox) | N/25 mm | ≈ 18 (4,1 lb/in) | [1] |
| Alongamento na ruptura | % | ≥ 130 (longitudinal) / ≥ 150 (transversal) | [1] |
| Validade do rolo (20 °C, 50 % UR) | anos | 2 | [1] |
| Força de corte / extensão da lâmina | gf / mm | ver D05 | [2] |
| Impresso: degasagem antes de laminar/cortar | h | ≥ 24 | [3] |

7. **Preparo do produto.** Limpar e secar a superfície; pintura/verniz da peça totalmente curados [1]; aplicar acima da temperatura mínima [1]; peça impressa degasada e laminada (D05) [3].
8. **Testes de qualidade e defeitos.** Adesão por descolamento (FINAT TM-1 como referência) [1]; fricção com álcool e lava-louças: a medir. Defeitos: bolha, borda levantando, letra pequena saindo no descarte, vinil encolhendo (calandrado em curva), fita de transferência que não solta.
9. **Tempos e perda.** Setup e tempo por peça: a medir no Fast. Perda: a medir no Fast.
10. **Segurança e ambiente.** Estilete e lâmina: luva anticorte; sobras de vinil e liner: resíduo plástico (PVC); impresso a solvente: ver D05 (COV).
11. **Alertas.** Calandrado é para plano e médio prazo; para curva ou longa duração, fundido [1]. Adesivo "permanente" pode deixar resíduo ao remover. Brinde que vai ao lava-louças ou é manuseado muito: preferir UV direto, laser ou tampografia.
12. **Fontes.** [1] https://www.orafol.com/products/americas/en/technical-data-sheet/oracal-651-intermediate-cal-id3542-technical-data-sheet-americas-en.pdf — ORACAL 651, ficha técnica (05/2026) · [2] https://downloadcenter.rolanddg.com/contents/manuals/GS2-24_USE_EN.pdf — manual Roland GS2-24 · [3] https://graphics.averydennison.com/content/dam/averydennison/graphics/ap/en/Instructional-Bulletins/ib-4.14-introduction-to-digitally-printed-graphics-ap-en.pdf — Avery IB 4.14 · internas: [BX] `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md`; [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`

### R03 — Etiqueta/rótulo adesivo
*Família:* Resinas e adesivos · *Código no Gifts/Fast/Bitrix:* Gifts `ETIQUETA` (branca, transparente; sem uso); Vision360 `ET` (correspondência provável, NÃO VERIFICADO) · *Também chamada:* rótulo, etiqueta adesiva, etiqueta BOPP, etiqueta couché, etiqueta em bobina

1. **O que é.** Etiqueta impressa em papel couché ou filme (BOPP branco ou transparente) com adesivo, em folha ou bobina, colada no produto ou na embalagem. Impressão por flexo, digital (toner, jato de tinta, UV) ou térmica.
2. **Onde a Promo faz.** Não usa hoje — Gifts ETIQUETA (branca, transparente) sem uso [GF]. Fonte: `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md` §2.2.
3. **Materiais.** Face: papel couché (barato, não resiste à água), BOPP/PE/PET (resiste à água e óleo). Adesivo: acrílico (água ou solvente, permanente ou removível) ou hot melt (pega rápido, pior em calor). Superfície: vidro, plástico, papelão, metal. Cor do produto muda o resultado: só na etiqueta transparente (sem branco por baixo, a cor fica translúcida). Faixas numéricas de cada combinação: pedir a ficha técnica do fornecedor do papel/filme.
4. **Arte.** Vetor ou bitmap; cores ilimitadas no digital; degradê sim; faca (contorno) em camada separada; sangria e texto mínimo: a medir no Fast / conforme gráfica; em transparente, prever branco.
5. **Equipamento e insumos.** Impressora (digital de etiquetas, UV, eco-solvente + recorte — ver D05) ou gráfica externa (flexo) · papel/filme autoadesivo com liner · faca ou plotter de recorte · aplicador manual ou automático.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Face (papel couché / BOPP / PE / PET) | — | escolha por uso; espessura µm: pedir ficha do fornecedor | — |
| Adesivo (acrílico / hot melt; permanente / removível) | — | pedir ficha do fornecedor | — |
| Temperatura mínima de aplicação | °C | pedir ficha do fornecedor (vinil de referência: ≈ 8 °C) | [1] |
| Faixa de temperatura de serviço | °C | pedir ficha do fornecedor | — |
| Adesão (método FINAT TM-1) | N/25 mm | pedir ficha do fornecedor; FINAT TM-1 é o método de referência | [1] |
| Cura da tinta antes de rebobinar/aplicar | h | UV ≥ 12; solvente ≥ 24 | [2] |
| Sangria / distância da faca | mm | a medir no Fast | — |
| Diâmetro do tubete / sentido de bobinagem | mm / — | conforme aplicador; a medir | — |
| Texto mínimo | pt | a medir no Fast | — |

7. **Preparo do produto.** Superfície limpa, seca, sem óleo e acima da temperatura mínima do adesivo; frasco gelado ou com condensação não recebe etiqueta.
8. **Testes de qualidade e defeitos.** Descolamento após 24 h (FINAT TM-1 como referência) [1]; teste com água/geladeira para BOPP: a medir; fricção da impressão: a medir. Defeitos: etiqueta enrugando (adesivo fraco em superfície curva), "bandeira" (ponta levantando), borda soltando no frio, tinta borrando na água (couché), etiqueta torta.
9. **Tempos e perda.** Setup e tempo por peça: a medir no Fast. Perda: a medir no Fast.
10. **Segurança e ambiente.** Sem risco relevante na aplicação; impressão segue a técnica usada (D01/D05). Liner siliconado: resíduo difícil de reciclar.
11. **Alertas.** Couché não aguenta água nem geladeira — usar BOPP/PE. Hot melt perde força no calor. Contato direto com alimento exige material próprio para alimento: pedir laudo ao fornecedor. Etiqueta é a opção mais barata, mas não tem cara de "gravado".
12. **Fontes.** [1] https://www.orafol.com/products/americas/en/technical-data-sheet/oracal-651-intermediate-cal-id3542-technical-data-sheet-americas-en.pdf — ORACAL 651 (referência de método FINAT TM-1 e temperatura mínima de vinil) · [2] https://graphics.averydennison.com/content/dam/averydennison/graphics/ap/en/Instructional-Bulletins/ib-4.14-introduction-to-digitally-printed-graphics-ap-en.pdf — Avery IB 4.14 · internas: [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`

## 12. Outras

### O01 — Impressão em alimentos (chocolate, tinta comestível)
*Família:* Outras · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* chocolate personalizado, transfer de manteiga de cacau (transfer sheet), folha de açúcar / papel de arroz / wafer impresso, impressora de alimentos (edible ink printer), laser em alimento (laser labeling)

1. **O que é.** Logo aplicado no próprio alimento. Três caminhos: (a) folha de acetato impressa com manteiga de cacau colorida que passa a imagem para o chocolate temperado; (b) tinta comestível em jato de tinta, direto no biscoito/chocolate branco ou em folha de açúcar/wafer; (c) laser marcando casca firme (fruta) ou embalagem.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Se vier a usar, é **fabricante de alimento (externo)**: a FTPT funciona como **ficha de especificação para o fabricante** (o que pedir e o que conferir no recebimento).
3. **Materiais.** Compatíveis: chocolate verdadeiro (com manteiga de cacau) para transfer [1][3]; biscoito, macaron, chocolate branco e pastas claras para tinta comestível direta [10]; casca grossa/firme (cítricos, abacate, manga) para laser [12]. · Incompatíveis: chocolate fracionado/cobertura com gordura vegetal no transfer (não é temperado e a imagem pode não soltar — a validar com o fabricante) [3]; casca fina no laser (perde água e murcha) [12]. · Cor do produto muda o resultado: sim — tinta comestível é transparente (CMYK sem branco), só fica fiel em fundo claro [8][10]; no transfer a cor vem da manteiga de cacau e aparece bem no chocolate escuro e no branco.
4. **Arte.** Transfer: vetor ou bitmap, cores especiais do fornecedor do transfer, degradê depende do processo dele (a medir). Tinta comestível: bitmap CMYK, degradê sim, sem branco. Laser: vetor 1 cor. · Traço e texto mínimos: a medir no fabricante (pedir prova). · Cor de base: não há branco por baixo na tinta comestível — fundo do alimento precisa ser claro.
5. **Equipamento e insumos.** Transfer: folha de acetato impressa com manteiga de cacau colorida + moldes ou placa; temperadeira [3]. Tinta comestível: impressora jato de tinta dedicada a alimento (ex.: 1200×1200 dpi nativa, até 1200×4800 dpi; bandeja para peças de 76–89 mm) [9]; cartuchos com água, glicerina, conservante e corantes alimentícios [8]; folha de açúcar (com suporte plástico) ou wafer [7][8]. Laser: CO₂ [13]. · Gabarito: bandeja/carrossel por formato de peça [9].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Tipo de chocolate (verdadeiro/fracionado) | — | verdadeiro, com manteiga de cacau, para transfer | [1][3] |
| Fusão do chocolate amargo | °C | 50 | [1] |
| Temperatura de trabalho — amargo | °C | 30–32 (pré-resfriamento 29–30; trabalho 31–32) | [1][2] |
| Fusão do chocolate ao leite/branco | °C | 40 | [1] |
| Temperatura de trabalho — ao leite/branco | °C | 28,9–30 | [1] |
| Tempo de cristalização antes de tirar o acetato | min | a medir no fabricante ("até firmar por completo") | [3] |
| Armazenamento da folha de transfer | — | plana, fresca, seca, longe de sol e calor | [3] |
| Resolução da impressora comestível | dpi | 1200×1200 nativa; até 1200×4800 | [9] |
| Tamanho da peça na bandeja (ex. Eddie) | mm | 76–89 de diâmetro | [9] |
| Produtividade de referência (ex. Eddie) | peças/min | ~6 (12 biscoitos de 89 mm em ~2 min) | [10] |
| Espessura da folha de wafer | mm | 0,30–0,60 | [8] |
| Corante/aditivo permitido | — | só os da IN 211/2023 (Anexos III e IV) para a categoria do alimento, nos limites dela | [4] |
| Dióxido de titânio (INS 171, branco) | — | em reavaliação pela ANVISA; sem novas autorizações desde 2021 — evitar/pedir posição do fabricante | [5] |
| Potência/velocidade do laser em alimento | W, mm/s | a medir no fabricante | — |

7. **Preparo do produto.** Chocolate bem temperado e sala sem umidade/condensação; luvas para não marcar [3]. Peça de biscoito seca e plana para a impressora. No laser em fruta, a pesquisa cobre a marca com cera depois [13][14].
8. **Testes de qualidade e defeitos.** Recebimento: (a) laudo/declaração do fabricante de que corantes e tintas estão na lista da ANVISA para a categoria [4]; (b) brilho e "snap" do chocolate (têmpera); (c) nitidez do logo contra a prova aprovada; (d) embalagem primária de plástico com declaração de conformidade para contato com alimento (lista positiva RDC 56/2012; RDC 326/2019) [15][16]. Defeitos: imagem não solta do acetato (têmpera ruim) [3]; logo opaco por umidade [3]; impressão desbotada em fundo escuro; manchas de dedo [3]; murcha da casca no laser [12].
9. **Tempos e perda.** a medir no fabricante (pedir prazo, lote mínimo e perda no orçamento).
10. **Segurança e ambiente.** Alimento só em empresa com licença sanitária e Boas Práticas de Fabricação; regulamento sanitário de chocolate, bombom e balas: RDC 818/2023 [6]. Rotulagem com validade, lote, alergênicos (leite, soja, glúten): exigir do fabricante (norma de rotulagem não conferida nesta pesquisa). Laser: seguir a classe do equipamento do fabricante e exaustão de fumaça.
11. **Alertas.** "Aprovado pela FDA" em tinta comestível costuma se referir aos ingredientes, não ao produto final — pedir ficha e laudo brasileiro [11]. Nunca usar tinta, glitter ou pó "decorativo/não tóxico" que não seja alimentício. Chocolate derrete em transporte: combinar embalagem e frete refrigerado. Brinde comestível tem validade curta: nada de estoque longo.
12. **Fontes.** [1] https://www.kingarthurbaking.com/how-to-temper-chocolate — temperaturas de têmpera · [2] https://www.webstaurantstore.com/documents/pdf/cqc_chocolate_handling_instructions.pdf — manuseio de chocolate (amargo 88–90 °F / pré 84–86 °F) · [3] https://www.bakedeco.com/blog/elementor-16568/ — guia de transfer sheets · [4] https://www.lex.com.br/resolucao-anvisa-no-778-de-1o-de-marco-de-2023/ — RDC 778/2023, art. 9º (aditivos só da IN 211/2023) · [5] https://www.gov.br/anvisa/pt-br/assuntos/noticias-anvisa/2023/nota-avaliacao-do-aditivo-alimentar-dioxido-de-titanio/SEI_ANVISA1526798NotaTecnica.pdf — nota técnica dióxido de titânio · [6] https://antigo.anvisa.gov.br/documents/10181/6661634/RDC_818_2023_.pdf/0b734a91-e7ff-43d6-b29f-98528d2b0a7d — RDC 818/2023 (chocolate, bombom, bala) · [7] https://en.wikipedia.org/wiki/Edible_ink_printing — folhas comestíveis · [8] https://paper2eat.com/pages/faq — composição da tinta, wafer 0,30–0,60 mm · [9] https://www.ers-online.co.uk/files/newspdf/ers_eddie_edible_colour_printer.pdf — ficha da impressora Eddie · [10] https://www.bakeryandsnacks.com/Article/2024/01/04/Primera-Technology-s-Edible-Ink-Printer-takes-cookie-decoration-to-the-next-level — usos e produtividade · [11] https://www.thecakedecoratingcompany.co.uk/blog/faq-are-edible-ink-cartridges-truly-edible/ — o que significa "FDA approved" · [12] https://www.mri.bund.de/en/institutes/safety-and-quality-of-fruit-and-vegetables/research-projects/laser-labeling/ — laser em frutas (MRI) · [13] https://doaj.org/article/3879d1a07dfc4c4ebb82c013f22f3ede — J. Food Protection 2024, laser CO₂ em hortifrúti · [14] https://www.ars.usda.gov/is/pr/2009/090831.htm — USDA 2009, laser + cera · [15] https://antigo.anvisa.gov.br/documents/10181/4048184/%281%29RDC_56_2012_COMP.pdf/402e564e-eb25-4c2c-bd31-4a5049dba115 — RDC 56/2012 lista positiva · [16] https://antigo.anvisa.gov.br/documents/10181/3427171/%285%29RDC_326_2019_COMP.pdf/d295d80b-980e-4192-8ecc-cc827164b1b0 — RDC 326/2019 · internas: nenhuma (técnica sem evidência no brief).

### O02 — Decoração no molde (injeção com logo, IML/IMD)
*Família:* Outras · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* logo no molde, logo injetado, gravação no molde (texturização/eletroerosão), IML (in-mould labelling, rótulo no molde), IMD (in-mould decoration, filme decorado no molde), "rótulo IML" em potes e copos

1. **O que é.** A marca nasce junto com a peça injetada. Logo no molde: o desenho é usinado/erodido no aço e sai em relevo ou baixo relevo, na cor do plástico. IML: rótulo impresso de PP é posto no molde (robô, vácuo ou carga estática) e o plástico injetado o funde à parede [1]. IMD: filme impresso passa pelo molde em fita e a tinta fica na peça, coberta por verniz duro [5][6].
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Sempre **fabricante (externo)**: a FTPT funciona como **ficha de especificação para o fabricante** — o que pedir no pedido (molde, rótulo, cores, tolerância) e o que conferir no recebimento.
3. **Materiais.** Compatíveis: IML em PP e PE injetado (rótulo de PP orientado) [2][3]; PS também usado [1]; logo no molde em qualquer termoplástico injetável. · Incompatíveis: IML com rótulo de resina diferente da peça perde a vantagem de reciclar sem tirar rótulo (rótulo poliolefínico em peça poliolefínica é o indicado) [1]. · Cor do produto muda o resultado: logo no molde não tem cor própria (só relevo/textura, ou peça bicolor); no IML a cor vem do rótulo (branco cavitado ou transparente) [2][3].
4. **Arte.** Logo no molde: vetor 1 cor, traço e relevo mínimos definidos pelo ferramenteiro (a medir). IML/IMD: impressão gráfica (offset/flexo/digital) do fornecedor do rótulo — quadricromia e degradê sim [1]. · Cor de base: no IML transparente, pedir branco de fundo na própria impressão se quiser cor opaca.
5. **Equipamento e insumos.** Injetora + molde (cavidade com logo, ou com área para rótulo); robô de IML com sistema de carga estática/vácuo e câmera de verificação [1]; rótulo IML (filme BOPP branco cavitado/sólido ou transparente) [2][3][4]; no IMD, alimentador de fita de filme no molde [6].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Tipo de decoração | — | logo no molde / IML / IMD | [1][6] |
| Material do rótulo IML | — | PP (BOPP) branco cavitado, branco sólido ou transparente | [2][3] |
| Espessura do rótulo IML (injeção) | µm | 40–70 (branco cavitado); 50–56 (branco sólido); até 80 (especial) | [2][3][4] |
| Espessura geral citada para IML | µm | 15–40 (literatura geral); camada protetora laminada 30–40 | [1] |
| Rendimento do filme (custo) | m²/kg | ~36 (50 µm) · ~30 (60 µm) · ~21 (EWR 50) | [2][4] |
| Fixação do rótulo no molde | — | carga estática ou vácuo; verificação por câmera | [1] |
| Resina da peça × resina do rótulo | — | mesma família (PP/PE) para reciclagem | [1] |
| Dureza do verniz IMD (lápis, ASTM D3363) | — | pedir ao fabricante (a medir) | — |
| Tolerância dimensional da peça | mm | pedir pela ISO 20457 (grau combinado no pedido) | [7] |
| Profundidade/altura do logo no molde | mm | a medir com o ferramenteiro | — |
| Contato com alimento (pote, copo) | — | resina e tintas da lista positiva; declaração de conformidade | [8][9] |

7. **Preparo do produto.** Não há preparo depois: IML dispensa flambagem para aderir [1]. O preparo é no pedido: arte aprovada no tamanho real do rótulo, prova de cor e aprovação da peça-amostra (T1) do molde.
8. **Testes de qualidade e defeitos.** Recebimento: posição do rótulo contra gabarito; aderência (tentar levantar a borda com a unha — não pode soltar); risco/abrasão (decoração do IML fica selada entre filme e plástico e não sai com o uso [1]); medidas pela ISO 20457 [7]; cor contra prova. Defeitos: rótulo torto ou deslocado, bolha/ruga, rótulo dobrado na borda, rebarba sobre o rótulo, logo do molde raso ou com rechupe.
9. **Tempos e perda.** Molde novo tem prazo e custo próprios; a decoração no molde pode aumentar o tempo de ciclo [1]. Lote mínimo, prazo e perda: a pedir no orçamento do fabricante.
10. **Segurança e ambiente.** Responsabilidade do fabricante (injetora, robô). Para a Promo: pedir declaração de contato com alimento quando a peça for pote, copo ou tampa [8][9].
11. **Alertas.** Logo no molde vale para todos os pedidos daquele molde: só faz sentido com molde exclusivo do cliente. Mudança de arte no IML é barata (troca o rótulo); no molde é cara (retrabalho de aço). Não confundir IML com rótulo adesivo (R03) ou heat transfer (C12).
12. **Fontes.** [1] https://en.wikipedia.org/wiki/In-mould_labelling — IML: material, espessura, aplicação · [2] https://www.jindalfilms.com/wp-content/uploads/2025/08/IML-Brochure-20250718.pdf — filmes Treofan IML (EUP 40–70 µm) · [3] https://innoviafilms.com/files/datasheets/Labels%20Product%20Range.pdf — RayoForm EUP 50/60/70 µm, ERH 80 µm · [4] https://www.jindalfilms.com/wp-content/uploads/2023/05/Factsheet_EWR.pdf — Treofan EWR 50/56 µm · [5] https://nissha.com/english/products/allproducts/imd/iml.html — IMD/IML com verniz duro UV · [6] https://www.kraussmaffei.com/en/our-processes/inmold-decoration-technology-imd — IMD com filme em fita · [7] https://www.iso.org/standard/68097.html — ISO 20457, tolerâncias de peças plásticas moldadas · [8] https://antigo.anvisa.gov.br/documents/10181/4048184/%281%29RDC_56_2012_COMP.pdf/402e564e-eb25-4c2c-bd31-4a5049dba115 — RDC 56/2012 · [9] https://www.gov.br/anvisa/pt-br/centraisdeconteudo/publicacoes/alimentos/perguntas-e-respostas-arquivos/embalagens-materiais-em-contato-com-alimentos.pdf — ANVISA, perguntas sobre materiais em contato com alimentos · internas: nenhuma.

### O03 — Logo moldado no fabricado (silicone, PVC, borracha)
*Família:* Outras · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* pulseira de silicone em baixo relevo (debossed), alto relevo (embossed), baixo relevo com preenchimento de cor (ink-filled / color-filled), "silk + relevo", chaveiro/emborrachado de PVC injetado, logo vulcanizado em borracha

1. **O que é.** O logo vem do molde do próprio produto de silicone, PVC ou borracha: baixo relevo (rebaixado), alto relevo (saliente) ou baixo relevo preenchido com tinta colorida [2][3]. Típico de pulseiras, chaveiros, porta-copos e capas. Parente das fichas X04 (patch de PVC) e X05 (silicone).
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Sempre **fabricante (externo)**: a FTPT funciona como **ficha de especificação para o fabricante** (o que pedir e o que conferir no recebimento).
3. **Materiais.** Compatíveis: silicone (moldagem por compressão), PVC flexível e borrachas/elastômeros termoplásticos (injeção) [4]. · Incompatíveis: preenchimento de cor em alto relevo — a tinta fica por cima e gasta; preenchimento só vai em baixo relevo [3]. · Cor do produto muda o resultado: sim — relevo sem cor depende de sombra; em pulseira escura, pedir preenchimento em cor clara para leitura.
4. **Arte.** Vetor 1 cor por elemento de relevo; preenchimento: 1 cor por área rebaixada (Pantone). Degradê não (só se combinar com impressão serigráfica/UV por cima — aí vale a ficha daquela técnica). · Traço, texto e profundidade mínimos: a medir com o fabricante (sem fonte pública). · Cor de base: a cor da massa do produto (Pantone da massa).
5. **Equipamento e insumos.** Molde metálico gravado (CNC/eletroerosão) por arte; prensa de compressão (silicone) ou injetora (PVC/TPE); tinta de silicone para preenchimento [2]. Gabarito: o próprio molde.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Tipo de relevo | — | baixo / alto / baixo com preenchimento | [2][3] |
| Largura da pulseira | mm | 12 (padrão) · 25 (larga) | [1] |
| Comprimento da pulseira | mm | 200 (adulto) · 180 (infantil) | [1] |
| Pedido mínimo de referência | un. | 100 | [1] |
| Prazo de referência | semanas | 2–3 | [1] |
| Profundidade/altura do relevo | mm | a medir no fabricante | — |
| Cor da massa e do preenchimento | Pantone | informar no pedido | — |
| Tolerância de medida | mm | pedir pela ISO 20457 (cobre elastômero termoplástico e compressão) | [4] |
| Contato com alimento (forma, tampa, garrafa) | — | declaração de conformidade do fabricante | [5] |

7. **Preparo do produto.** Nada na Promo. No pedido: arte vetorial, Pantone da massa e do preenchimento, medida, e aprovação de amostra física antes do lote.
8. **Testes de qualidade e defeitos.** Recebimento: comparar com amostra aprovada (cor da massa, nitidez do relevo); preenchimento — esfregar com polegar e com álcool isopropílico (não pode manchar nem sair: a medir); medida pela ISO 20457 [4]; contar quantidade. Defeitos: relevo raso/borrado, rebarba na linha do molde, bolha, preenchimento transbordando ou falhando, cor da massa fora do Pantone.
9. **Tempos e perda.** Prazo de referência 2–3 semanas e mínimo de 100 un. em fornecedor de pulseiras [1]; perda e sobra: a pedir no orçamento.
10. **Segurança e ambiente.** Responsabilidade do fabricante (calor de prensa, cura). Para item infantil ou de boca, pedir laudos do fabricante (não conferido nesta pesquisa).
11. **Alertas.** Arte nova = molde novo (custo fixo): repetir pedido com a mesma arte barateia. Texto fino em baixo relevo entope com o preenchimento. Não confundir com serigrafia em silicone (S09) nem laser CO₂ em silicone (L03): aqui o logo é do molde.
12. **Fontes.** [1] https://www.idcband.com/silicone-debossed/ — pulseira de silicone debossed: medidas, mínimo, prazo · [2] https://www.rushordertees.com/catalog/24-hour-wristbands/ink-injected-wristband/ — preenchimento de tinta no baixo relevo · [3] https://www.handband.com.au/au/blog/whats-the-difference-between-embossed-and-debossed-wristbands/ — alto × baixo relevo; preenchimento só no baixo · [4] https://www.iso.org/standard/68097.html — ISO 20457 (escopo inclui elastômeros termoplásticos e moldagem por compressão) · [5] https://www.gov.br/anvisa/pt-br/centraisdeconteudo/publicacoes/alimentos/perguntas-e-respostas-arquivos/embalagens-materiais-em-contato-com-alimentos.pdf — ANVISA, materiais em contato com alimentos · internas: nenhuma.

### O04 — Offset seco (dry offset) em copos e tubos
*Família:* Outras · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* dry offset, offset a seco, "impressão de copo descartável/copo de festa" em máquina tipo Polytype / Van Dam, offset em bisnaga

1. **O que é.** Clichês em relevo (tipo letterpress) recebem uma cor cada; todas as cores se juntam numa única blanqueta, que passa a imagem inteira para o copo/tubo girando num mandril, com cura UV na sequência [2][4][5]. Processo de alto volume para copos plásticos, potes e bisnagas.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Sempre **fabricante (externo)** do copo/tubo: a FTPT funciona como **ficha de especificação para o fabricante** (o que pedir e o que conferir no recebimento).
3. **Materiais.** Compatíveis: PP, PE, PS (inclusive espuma) e PET em peça cilíndrica/cônica [6][7]. · Incompatíveis: peça não cilíndrica, superfície sem tratamento de energia (tinta não ancora) [7]. · Cor do produto muda o resultado: sim — tinta é transparente/semi-opaca; copo transparente ou colorido muda a cor; branco opaco é uma das estações (a confirmar com o fabricante).
4. **Arte.** Vetor; cores especiais chapadas, até 6–8 estações [2][3]. **Cores não podem se sobrepor** na blanqueta — sem trapping/sobreposição; degradê só com retícula especial de pontos lado a lado [4][5]. · Traço e texto mínimos: a medir no fabricante. · Branco por baixo: não dá para sobrepor; usar copo branco ou área branca separada.
5. **Equipamento e insumos.** Impressora de copos dry offset (ex.: 8 cores, até ~600 copos/min, copos de 60–130 mm de diâmetro — dado de anúncio de máquina usada) [3]; 8 cores e copos até ~178 mm em máquina dedicada [2]; clichês de relevo, blanqueta, mandris; tinta UV para offset seco em copos (baixa migração, sem ITX) [6][8]; flambador ou corona antes da impressão [7].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Nº de cores (estações) | cores | até 6 (comum) · 8 (máquinas maiores) | [2][3] |
| Sobreposição de cores | — | não permitida (cores lado a lado) | [4][5] |
| Diâmetro do copo aceito (ex. 8 cores) | mm | 60–130 | [3] |
| Velocidade de referência | copos/min | até ~600 (8 cores) · ~450 (6 cores) | [3] |
| Tratamento de superfície | — | chama ou corona antes de imprimir | [7] |
| Energia de superfície — PP (offset UV) | dyn/cm | 40–54 | [1] |
| Energia de superfície — PE (offset UV) | dyn/cm | 42–54 | [1] |
| Energia de superfície — PS (offset UV) | dyn/cm | 42–58 | [1] |
| Energia de superfície — PET (offset UV) | dyn/cm | 46–60 | [1] |
| Tinta | — | UV/UV LED para offset seco, baixa migração (< 10 ppb), sem ITX | [6][8] |
| Dose de cura UV | mJ/cm² | pedir na ficha técnica da tinta (sem fonte pública para offset seco) | — |
| Contato com alimento | — | resina da lista positiva + tinta de baixa migração; declaração de conformidade | [6][9] |

7. **Preparo do produto.** Flambagem ou corona em linha, logo antes da impressão; medir dyn com caneta de teste [1][7].
8. **Testes de qualidade e defeitos.** Recebimento: fita adesiva na impressão (tipo ASTM D3359, critério a combinar) e fricção com dedo/pano úmido; cor contra prova; registro entre cores (sem fresta e sem sobreposição); cheiro de tinta mal curada (sinal de cura ruim). Defeitos: ganho de ponto, fantasma (ghosting), cobertura falhada, tinta secando na máquina [7]; descolamento por tratamento fraco [7].
9. **Tempos e perda.** Processo para grandes tiragens; lote mínimo, prazo e perda: a pedir no orçamento do fabricante.
10. **Segurança e ambiente.** Responsabilidade do fabricante (UV, ozônio da corona, chama). Já existem tintas laváveis na reciclagem do copo [8].
11. **Alertas.** Arte com cores encostando precisa de fresta ou contorno — mandar arte já adaptada pelo fabricante para aprovar. Fotografia e degradê fino ficam ruins: se for essencial, pedir UV digital 360° (D02) ou heat transfer (C12). Não confundir com tampografia (T02) nem serigrafia cilíndrica (S02).
12. **Fontes.** [1] https://www.accudynetest.com/table_rec_treat_levels.html — tabela de dyn por substrato e tinta · [2] https://www.packworld.com/leaders-new/machinery/feeding-inserting-unscrambling/article/13326282/dry-offset-printing-reaches-eight-colors — offset seco de 8 cores (Van Dam), copos até 7 pol. · [3] https://www.machineseeker.com/polytype-bdm+611/i-12565583 — Polytype BDM 611, 8 cores, 600 copos/min (anúncio de usada) · [4] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8400681 — patente de retícula para offset seco · [5] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10996592 — patente de impressão em objeto 3D (cores na blanqueta sem sobrepor) · [6] https://datasheets.globalspec.com/ds/ruco-usa/080-uv-3095/b4d895b8-ff01-47cb-abea-e3f400fadd94 — Ruco 080 UV para offset seco em copos PE/PP/PS · [7] https://plasticsdecorating.com/articles/2025/best-practices-for-printing-rigidand-foam-based-packagingwith-dry-offset-printing/ — boas práticas e defeitos · [8] https://www.sunchemical.com/newsrelease-suncureecoplast/ — SunCure EcoPlast, tinta UV para copos lavável na reciclagem · [9] https://antigo.anvisa.gov.br/documents/10181/4048184/%281%29RDC_56_2012_COMP.pdf/402e564e-eb25-4c2c-bd31-4a5049dba115 — RDC 56/2012 · internas: nenhuma.

### O05 — Hidrografia (water transfer)
*Família:* Outras · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* hydro dipping, water transfer printing (WTP), impressão por imersão, "película d'água" (fibra de carbono, madeira, camuflado)

1. **O que é.** Filme de PVA impresso boia na água; um ativador (solvente) amolece a tinta; a peça, já com tinta de base, é mergulhada e a estampa envolve todas as faces; depois enxágua e recebe verniz [3][4]. Serve para cobrir a peça inteira com padrão, não para logo de precisão.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Se usar, é **fabricante ou aplicador externo**: a FTPT funciona como **ficha de especificação para o fabricante** (o que pedir e o que conferir no recebimento).
3. **Materiais.** Compatíveis: plástico, metal, madeira, peças impressas em 3D — qualquer peça que aceite primer, base e verniz [3][4]. · Incompatíveis: peça que não pode molhar; tecido. · Cor do produto muda o resultado: sim, e muito — o filme é semitransparente; a cor da **tinta de base** é parte do desenho (ex.: base dourada sob madeira) [4].
4. **Arte.** Padrão contínuo de catálogo do filme (o comum). Filme impresso sob encomenda: bitmap, quadricromia, degradê sim. · Logo exato em posição fixa: **não recomendado** — o filme estica e distorce nas curvas. · Base: tinta de base (cor escolhida) obrigatória.
5. **Equipamento e insumos.** Tanque com água aquecida e controle de temperatura; filme de PVA impresso; ativador (spray); primer + tinta de base; verniz final (de preferência PU 2K) [1][4]; gabarito/haste para mergulhar a peça em ângulo.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Temperatura da água | °C | 32 (faixa 29–35) | [1][2] |
| Tempo do filme na água antes do ativador | s | 60–75 (começar em 60, ajustar ±10) | [1][2] |
| Espera extra depois do ativador | s | 5–20 (conforme ativador) | [1] |
| Ângulo de mergulho | ° | 30–45 | [4] |
| Água de enxágue | °C | máx. 49 | [1] |
| Tinta de base comum (não específica de hidrografia) | h | mergulhar até 24 h depois de aplicada | [1] |
| Cura da base (guia de aplicador) | h | ≥ 24 | [4] |
| Verniz final | demãos | 2–3 demãos molhadas, PU 2K | [4] |
| Armazenamento do filme | °C / %UR | 18–24 °C · 35–55 % | [1] |
| Espessura de camada e dureza do verniz | µm / lápis | a medir no fabricante | — |

7. **Preparo do produto.** Limpar e desengordurar; lixar/primer conforme o material; tinta de base em demãos finas; deixar curar [4]. Em PP/PE, pedir ao fabricante como garante aderência do primer (flambagem ou primer de poliolefina — a medir).
8. **Testes de qualidade e defeitos.** Aderência por quadriculado (ASTM D3359 / ISO 2409, critério a combinar) e fricção com álcool no verniz curado. Defeitos: filme não ativa (água fria, filme velho ou úmido) [2]; estampa esticada/rasgada em cantos; bolhas e falhas sem estampa; "casca de laranja" na base vira textura sob o verniz [4]; resto de PVA por enxágue curto.
9. **Tempos e perda.** Processo manual, peça a peça, com várias secagens. Tempos e perda: a medir no fabricante.
10. **Segurança e ambiente.** Ativador e verniz 2K são solventes/isocianatos: cabine com exaustão, respirador e luvas (ver FISPQ do produto). Água do tanque leva PVA e tinta — descarte como efluente industrial.
11. **Alertas.** Não é técnica de logo: para marca nítida, aplicar logo depois por UV digital (D01) ou tampografia (T01) sobre o verniz, se o fabricante garantir aderência. Cada peça sai diferente da outra (o padrão "cai" em outro ponto). Sem verniz a estampa sai com a unha.
12. **Fontes.** [1] https://hydrokon.com/user-guide/ — guia do fabricante de filme: água 32 °C, 60–75 s, ativador, enxágue, armazenamento · [2] https://hydrokon.com/blog/why-is-my-hydrographic-film-not-activating/ — faixa 29–35 °C, ajuste de tempo · [3] https://en.wikipedia.org/wiki/Water_transfer_printing — descrição do processo · [4] https://engineerfix.com/how-to-hydro-dip-at-home-a-step-by-step-guide/ — base, ativação, ângulo, verniz (guia de aplicador, não fabricante) · internas: nenhuma.

### O06 — Impressão lenticular
*Família:* Outras · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* lenticular, efeito 3D, flip (troca de imagem), animação, morph, zoom, "holográfico" (nome errado usado no mercado)

1. **O que é.** Várias imagens são fatiadas em tiras finas e intercaladas num único arquivo (interlaçamento); impresso atrás ou colado sob uma lâmina de lentes cilíndricas, mostra imagens diferentes conforme o ângulo de visão: troca, animação ou profundidade [1].
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Se usar, é **gráfica/fabricante externo** (cartão, marcador, ímã, capa de caderno, régua, adesivo): a FTPT funciona como **ficha de especificação para o fabricante** (o que pedir e o que conferir no recebimento).
3. **Materiais.** Compatíveis: lâmina lenticular plástica (PET/PETG/PP lenticular — tipo conforme o fornecedor), impressa direto no verso (offset UV) ou papel fotográfico laminado sob a lente [1][2][3]. · Incompatíveis: papel comum por trás (a tinta espalha e as tiras borram) [1]. · Cor do produto muda o resultado: não se aplica (a imagem é toda impressa); fundo branco atrás da imagem dá o contraste.
4. **Arte.** Bitmap em quadros separados, todos no mesmo tamanho, com um ponto fixo de referência em todos [1]. Troca: 2 imagens; animação: 4–20 quadros; 3D: 12 ou mais ângulos [1]. · Cores limpas, poucas cores; texto pequeno deve ficar no plano que não se move (tamanho mínimo: a medir). · Interlaçamento feito pelo fornecedor com o LPI exato da lente [1].
5. **Equipamento e insumos.** Software de interlaçamento; impressora offset UV (direto na lente) ou jato de tinta com papel fotográfico + laminação; lâmina lenticular do LPI escolhido [1][4]; laminadora/alinhamento.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| LPI — cartaz/sinalização (visto de longe) | lpi | 40–75 | [1] |
| LPI — cartão, postal, adesivo, brinde de mão | lpi | 75–100 | [1] |
| Distância de visão — 40 lpi | m | 0,3–4,5 | [2] |
| Distância de visão — 60 lpi | m | 0,3–3,0 | [2] |
| Distância de visão — 75 lpi | m | 0,15–0,9 | [2] |
| Distância de visão — 100 lpi | cm | 15–25 | [2] |
| Espessura da lâmina 75 lpi (offset) | mm | 0,43–0,48 | [3] |
| Relação LPI × espessura | — | LPI menor = lente mais grossa e mais cara | [5] |
| LPI em jato de tinta | — | divisor da resolução da impressora (Epson: 60, 40, 30, 20…) | [4] |
| Nº de quadros | quadros | troca 2 · animação 4–20 · 3D ≥ 12 | [1] |
| Registro lente × tiras | mm | "fração de milímetro" (valor exato: a medir no fornecedor) | [1] |
| Resolução do arquivo | dpi | resolução nativa da impressora do fornecedor (a pedir) | [1] |

7. **Preparo do produto.** Nada na Promo. No pedido: quadros separados em alta resolução e sem compressão com perdas [1]; definir efeito, LPI e distância de visão; aprovar prova física (prova de tela não mostra o efeito).
8. **Testes de qualidade e defeitos.** Recebimento: girar a peça nos dois sentidos e ver o efeito completo; conferir contra a prova aprovada; ver lente sem risco e sem descolar. Defeitos: fantasma (duas imagens misturadas — lente desalinhada ou LPI errado), faixas (banding), zona morta onde o efeito para, tinta espalhada [1].
9. **Tempos e perda.** a medir no fornecedor (prova física costuma ser etapa obrigatória).
10. **Segurança e ambiente.** Responsabilidade do fabricante (tinta UV, laminação). Sem cuidado especial no uso.
11. **Alertas.** O efeito tem direção: lentes na vertical para efeito ao mexer a cabeça de lado (3D), na horizontal para troca ao inclinar a peça — definir no pedido. Muitas imagens = cada uma mais "lavada". Quem vê de muito perto uma lente de LPI baixo enxerga as listras.
12. **Fontes.** [1] https://www.4over4.com/guide/how-to-make-lenticular-prints — LPI por uso, interlaçamento, quadros, defeitos · [2] https://vicgi.com/lenticular-faqs.html — distância de visão por LPI · [3] https://www.packagingnetwork.com/doc/lenticular-sheets-0001 — lâmina 75 lpi 0,017–0,019 pol. · [4] https://vicgi.com/DIY-lenticular-print.html — escolha de LPI para jato de tinta · [5] https://www.fespa.com/news/features/lenticular-printing-explained.html — lente de LPI baixo é mais grossa e cara · internas: nenhuma.

### O07 — Impressão 3D com logo
*Família:* Outras · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* manufatura aditiva, FDM/FFF (filamento), SLA/resina, SLS/MJF (pó de náilon), logo em relevo impresso, troca de cor por camada, multicolor (AMS/MMU)

1. **O que é.** A peça é construída camada por camada a partir de arquivo 3D, com o logo já em relevo, em baixo relevo ou em outra cor (troca de filamento numa camada) [2]. FDM usa filamento derretido; SLA, resina curada por luz; MJF/SLS, pó de náilon fundido.
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Se usar, normalmente é **fornecedor externo** de impressão 3D: a FTPT funciona como **ficha de especificação para o fabricante** (o que pedir e o que conferir no recebimento).
3. **Materiais.** Compatíveis: PLA, PETG, ABS (FDM); resinas (SLA); PA12 (MJF/SLS). · Incompatíveis: gravar logo numa peça pronta de outro material (isso é outra técnica: laser, UV). · Cor do produto muda o resultado: sim — logo em relevo da mesma cor só aparece por sombra; para contraste, troca de cor na camada [2] ou pintura/UV depois.
4. **Arte.** Vetor convertido em sólido 3D (STL/3MF), altura do relevo definida no modelo. Cores: 1 por camada na troca manual; várias com sistema multicolor. Degradê não. · Texto e relevo mínimos: ver tabela (dependem do processo). · Sem branco de base: a cor é a do material.
5. **Equipamento e insumos.** Impressora FDM (bico 0,4 mm comum), SLA ou MJF; filamento/resina/pó; fatiador (slicer) com troca de cor por camada (comando M600) [2]; para SLA, lavagem e pós-cura; para MJF, jateamento.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Processo | — | FDM / SLA / MJF | — |
| Altura de camada FDM — máximo | mm | ≤ 80 % do bico (≈ 0,32 com bico 0,4) | [1] |
| Primeira camada FDM (perfil Prusa) | mm | 0,20 | [1] |
| Parede mínima FDM | — | ≥ 4× a altura de camada | [8] |
| Relevo (texto saliente) FDM — altura | mm | 0,5–1,0 | [3][4] |
| Relevo FDM — espessura do traço | mm | ≥ 0,8 | [4] |
| Detalhe em relevo SLA | mm | ≥ 0,1 | [5] |
| Detalhe rebaixado SLA | mm | ≥ 0,15 (abaixo disso pode sumir) | [5] |
| Relevo/rebaixo MJF — altura/profundidade | mm | ≥ 1 | [6] |
| Fonte mínima MJF | pt | 6 | [6] |
| Altura de caractere MJF | mm | mín. 2,1 · recomendado 5 | [7] |
| Troca de cor | — | na camada (cor inteira da camada muda) ou sistema multicolor | [2] |
| Tolerância e acabamento | mm | a medir no fornecedor | — |

7. **Preparo do produto.** Logo virado para cima (face paralela à mesa) para relevo nítido. FDM: mesa limpa e nivelada. SLA: lavar e pós-curar. MJF: jatear o pó. Troca de cor: altura do logo múltipla da altura de camada.
8. **Testes de qualidade e defeitos.** Recebimento: logo legível a 30 cm (critério a medir); medida contra desenho; resistência — dobrar/apertar como no uso. Defeitos: letra fina que some ou quebra; fiapos (stringing); cor misturada na troca (sujeira do bico); faixa de cor em toda a altura da camada quando só o logo deveria mudar [2]; empenamento.
9. **Tempos e perda.** Tempo por peça depende do volume e da camada (horas por peça em FDM): a medir no fornecedor. Indicado para poucas peças ou protótipo, não para tiragem.
10. **Segurança e ambiente.** Responsabilidade do fornecedor: vapores do bico (ABS), resina SLA é irritante (luvas, ventilação), pó de MJF (máscara). Sobras de resina são resíduo químico.
11. **Alertas.** Peça FDM tem frestas entre camadas: não indicar para contato com alimento sem laudo do fornecedor. Logo em relevo da mesma cor quase não aparece em foto: preferir troca de cor ou rebaixo pintado. Prazo é longo para tiragem: comparar com injeção (O02) a partir de algumas centenas (ponto de virada a medir).
12. **Fontes.** [1] https://help.prusa3d.com/en/article/layers-and-perimeters_1748 — altura de camada e primeira camada · [2] https://help.prusa3d.com/en/article/color-change_1687 — troca de cor por camada (M600) · [3] https://www.amf.uzh.ch/dam/jcr:fd1ee024-1a98-488b-89ec-ffd85befa786/Design-Guideline-FDM.pdf — guia FDM (relevo mín. 1,0 mm) · [4] https://www.wevolver.com/article/fdm-3d-printing-design-tips-best-practices-and-techniques-for-stronger-prints — texto em relevo 0,5 mm alt. / 0,8 mm traço · [5] https://pocc-techpark.media.uconn.edu/wp-content/uploads/sites/2880/2020/10/formlabs-design-guide.pdf — guia Formlabs SLA · [6] https://images.marketingcontent.ext.hp.com/Web/HPMartech/%7B4ad48959-344d-47d0-8bbc-066708df7dbd%7D_1_2.pdf — manual HP MJF (relevo ≥ 1 mm, fonte ≥ 6 pt) · [7] https://xometry.pro/wp-content/uploads/2024/05/EN-EU-MJF-Design-Guide.pdf — guia MJF (altura de caractere) · [8] https://www.stratasys.com/siteassets/sdm/content---website-storage/design-guides/dg_sdm_fdm_0725a.pdf — guia FDM Stratasys (parede ≥ 4× camada) · internas: nenhuma.

### O08 — Tintas de efeito (termocrômica, fotocromática, fluorescente, fosforescente, metálica, glitter)
*Família:* Outras (tinta especial aplicada por silk, tampografia ou outra técnica-base) · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* tinta que muda de cor com calor (termossensível), tinta que muda com o sol (fotocrômica/UV), neon (fluorescente), brilha no escuro (fosforescente/glow), metalizada (prata/ouro/perolada), glitter/purpurina

1. **O que é.** Tintas com pigmento especial que dão um efeito além da cor: mudam com a temperatura ou com a luz UV, brilham no escuro, ficam neon, metálicas ou com brilho de partícula. Quase sempre vão por silk, com malha e depósito diferentes da tinta comum [1][2][3].
2. **Onde a Promo faz.** Não usa hoje (sem evidência interna). Glitter e metalizado em têxtil estão em S07; filme glitter/neon/metalizado é C08 (Gifts `FILME_RECORTE`, sem uso) [GF].
3. **Materiais.** Compatíveis: os da tinta-base (vidro e metal com UV, plástico com solvente, têxtil com plastisol/base água). Incompatíveis: os da tinta-base; termocrômica em peça que vai a lava-louças ou forno sem teste. Cor do produto muda o resultado: sim — fosforescente e fluorescente pedem fundo branco [2]; termocrômica escura sobre fundo claro mostra melhor a virada.
4. **Arte.** Vetor, normalmente 1 cor de efeito por tela · degradê: não recomendado · traço e texto mínimo: maiores que na tinta comum por causa da malha aberta (a medir no Fast) · branco por baixo: sim para fosforescente e fluorescente em fundo escuro [2].
5. **Equipamento e insumos.** Mesmo equipamento da técnica-base (silk plano/cilíndrico, tampografia) · telas de malha aberta para fosforescente e glitter · verniz protetor UV para termocrômica e fotocromática [1] · emulsão de alta viscosidade para telas de glitter [4].
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Termocrômica — temperatura de virada padrão | °C | 15, 31 e 47 | [1] |
| Termocrômica — faixa especial sob encomenda | °C | −10 a 69 | [5] |
| Termocrômica — solidez à luz | escala lã azul | 1–2 (baixa); usar verniz protetor UV | [1][5] |
| Termocrômica — malha (UV) | fios/cm | 77–150; 77 para preto | [6] |
| Termocrômica — cuidado | — | tela limpa, sem resto de solvente (solvente estraga o efeito) | [1] |
| Fotocromática — ativação | nm | luz UV ~250–400 nm (sol); luz de ambiente interno não ativa | [7][8] |
| Fotocromática — durabilidade | — | o próprio UV degrada a tinta com o tempo | [8] |
| Fluorescente (neon) — durabilidade externa | — | sem ficha de fabricante encontrada; a medir no Fast | — |
| Fosforescente — malha | fios/cm | 24–90 (plastisol); até 48–55 (Marabu GW 361); malha grossa 27-120 nas linhas de longa duração GW 760/761 | [2][9] |
| Fosforescente — depósito | — | quanto mais grossa a camada, mais tempo brilha; imprimir sobre branco; mexer sempre (pigmento pesado decanta) | [2][9] |
| Metálica — pasta no verniz | % | 10–25 (conforme a pasta) | [3] |
| Metálica — vida da mistura | h | usar em até 8 h; mistura não se guarda | [3] |
| Metálica — malha | fios/cm | 140-31 a 150-31 para pastas de partícula fina | [3] |
| Metálica — resistência | ciclos | abrasão maior, pede sobreverniz; prata Marabu UVGL 291 ≈150 ciclos de lava-louças doméstica contra ≥500 da cor comum | [3] |
| Glitter — regra de malha | — | abertura da malha ≥1,5–2× a maior partícula | [10] |
| Glitter 0,008" (≈200 µm) hexagonal | fios/pol (fios/cm) | 38–40 (≈15–16) | [4] |
| Glitter 0,004" (≈100 µm) | fios/pol (fios/cm) | 61 (≈24) | [4] |

7. **Preparo do produto.** O mesmo da técnica-base (limpeza, flambagem/primer no vidro e plástico). Para fosforescente e fluorescente em fundo escuro, imprimir branco antes [2].
8. **Testes de qualidade e defeitos.** Termocrômica: conferir a virada com água na temperatura da ficha. Fotocromática: expor ao sol e conferir a cor. Fosforescente: carregar na luz e medir o brilho no escuro contra a amostra aprovada. Metálica e glitter: fita e risco; lava-louças se a peça for de uso à mesa. Defeitos: efeito fraco (camada fina, malha fechada, fundo escuro), glitter preso na tela (malha fechada), metálico sem brilho (mistura velha), termocrômica que não volta (UV, solvente ou calor demais) [1][3][4].
9. **Tempos e perda.** a medir no Fast; setup maior pela troca de tela de malha aberta.
10. **Segurança e ambiente.** As da tinta-base (solvente: exaustão e máscara; UV: luva, pele limpa) [3]. Resto de tinta UV não curada é resíduo perigoso [3].
11. **Alertas.** Termocrômica e fotocromática duram pouco ao sol: vender como efeito, não como gravação permanente [1][8]. Fotocromática não muda dentro do escritório. Metálica em peça de lava-louças precisa de teste antes de vender [3]. Cada efeito é variante da técnica-base na FTPT, não técnica nova.
12. **Fontes.** [1] https://www.sensores-temperatura.com/images/PDF/TECNICA/TINTAS-Y-PIGMENTOS/TINTA%20SERIGRAFIA%20BASE%20DISOLVENTE%20TDS.pdf — Thermostar, tinta termocrômica solvente (15/31/47 °C, solidez 1–2, verniz UV) · [2] https://cdn.shopify.com/s/files/1/0513/2635/3588/files/108_Glow-in-the-Dark-TDS.pdf — tinta fosforescente plastisol (24–90 fios/cm, depósito) · [3] https://cdn.shopify.com/s/files/1/0068/0244/0276/files/Marabu_Ultra_Glass_UVGL_Tech_Data_Sheet.pdf — Marabu UVGL, pastas metálicas · [4] https://members.asicentral.com/news/how-to/february-2017/master-glitter-plastisol-inks/ — ASI, glitter × malha · [5] https://spotsee.io/wp-content/uploads/2021/04/PDS-017-Rev-02-FF-Powder.pdf — Hallcrest, pó termocrômico (−10 a 69 °C, lã azul 1–2) · [6] https://coates.de/images/Service-Support/Merkblaetter/Merkblaetter2021/Siebdruck2021/UV/Englisch/PDS_SD_TCX_BF.pdf — Coates, termocrômica UV (77–150 fios/cm) · [7] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9109131 — patente, ativação fotocrômica 250–400 nm · [8] https://spotsee.io/wp-content/uploads/2021/05/SM143-Rev01-Photochromic-Art-Kit-Users-Guide.pdf — Hallcrest, tinta fotocromática (ativa com sol; UV degrada) · [9] https://pdf.directindustry.com/pdf/marabu/mara-glow-gw/22878-678490.html — Marabu Mara Glow GW · [10] https://www.emdgroup.com/en/expertise/effect-pigments/solutions/printing/screen-printing.html — EMD/Merck, malha × pigmento de efeito · internas: [GF] `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md`

### O09 — Dados variáveis / personalização nominal
*Família:* Outras (transversal) · *Código no Gifts/Fast/Bitrix:* — · *Também chamada:* personalização individual, nome por peça, numeração sequencial, "dados variáveis", variable data printing (VDP), texto variável (laser), mala direta na gravação

1. **O que é.** Cada peça recebe um dado diferente (nome, número, cargo, QR) tirado de uma planilha. Não é técnica própria: roda sobre laser (L01–L04), UV digital (D01/D02), DTF (C11/D03), sublimação (C05/C06) e outras digitais; a ficha cobre o que muda — arquivo, planilha, conferência e embalagem.
2. **Onde a Promo faz.** Externa (gravadora) — gravadora cobra "dados variáveis" no laser (R$ 1,50/nome) e no UV (+50 %) [GR]. Interna no Fast: NÃO VERIFICADO (sem evidência no brief).
3. **Materiais.** Compatíveis: os da técnica-base (ver a ficha dela). · Incompatíveis: técnicas com matriz fixa por arte — serigrafia, tampografia, hot stamping com clichê, decalque, offset seco — exigiriam uma tela/clichê por nome (inviável). · Cor do produto muda o resultado: igual à técnica-base.
4. **Arte.** Arte-mestre com campos variáveis (caixas de texto ligadas às colunas da planilha). Fonte fixa e aprovada; **tamanho mínimo da fonte = o da técnica-base** (a medir no Fast por técnica). Testar o **nome mais longo e o mais curto** da lista na área real da peça [3]; regra de quebra de linha ou de redução definida antes.
5. **Equipamento e insumos.** Máquina da técnica-base com função de texto variável lendo CSV (ex.: LightBurn e Beam Studio leem CSV e avançam linha a linha) [4][5]; planilha CSV (UTF-8); folha de conferência impressa; etiquetas/sacos numerados para separar.
6. **Parâmetros da FTPT** (referência de mercado — validar na 1ª peça; não é ordem de produção):

| Campo da ficha | Unidade | Faixa típica de referência | Fonte |
|---|---|---|---|
| Formato da planilha | — | CSV UTF-8, 1 linha por peça, 1 coluna por campo; nome e sobrenome em colunas separadas | [2][4] |
| Padrão de maiúsculas/acentos | — | um único padrão definido e aplicado a toda a lista | [2] |
| Campos vazios e duplicados | linhas | 0 (auditar antes de produzir) | [2] |
| Dado de teste | — | mesmo formato da lista real | [6] |
| Maior e menor registro por campo | caracteres | medir e testar na área real (prova) | [3] |
| Fonte mínima por técnica-base | pt / mm | a medir no Fast | — |
| Ortografia aprovada pelo cliente | — | aprovação por escrito da lista final (não da arte) | — |
| Ordem de produção = ordem de embalagem | — | sequência da planilha (por setor/unidade/ordem alfabética, a combinar) | — |
| Conferência na produção | % | 100 % peça × lista (nome a nome) | — |
| Cobrança de referência (gravadora) | R$/un. ou % | laser R$ 1,50/nome · UV +50 % | [GR] |
| Guarda da planilha após entrega | dias | apagar ao fim do pedido (prazo a definir com o dono) | [1] |

7. **Preparo do produto.** Antes de gravar: (1) planilha limpa (sem vazios, duplicados, espaços sobrando) [2]; (2) prova com o nome mais longo e o mais curto [3]; (3) cliente aprova a lista final por escrito; (4) ordenar a planilha na ordem de embalagem e numerar.
8. **Testes de qualidade e defeitos.** Verificação **100 %**: cada peça é conferida contra a linha da lista (marcar na folha) e separada na ordem; contagem final = nº de linhas. Primeira peça de cada técnica-base passa pelo teste da ficha dela (fricção, aderência). Defeitos: nome trocado ou repetido, acento perdido (arquivo sem UTF-8), nome cortado ou espremido, linha pulada (campo vazio vira peça em branco [2]), peça certa no saco errado.
9. **Tempos e perda.** Setup por lista e tempo extra por peça (carregar linha, conferir, separar): a medir no Fast. Perda: peça com nome errado não reaproveita — prever sobra por nome crítico a medir.
10. **Segurança e ambiente.** **LGPD:** nome de pessoa é dado pessoal (Lei 13.709, art. 5º, I) [1]. Usar só para gravar o pedido (finalidade e necessidade, art. 6º) [1]; guardar a planilha em local com acesso restrito (art. 46) [1]; eliminar ao fim do tratamento (art. 16) [1]. Não pedir dado além do que vai na peça. Segurança de máquina: a da técnica-base.
11. **Alertas.** Erro de grafia do cliente é do cliente só se a lista foi aprovada por escrito. Nunca digitar nomes à mão a partir de PDF/imagem: pedir planilha. Não misturar duas listas no mesmo lote. Reposição de peça errada exige a mesma fonte, posição e lote de produto — guardar a arte-mestre até a entrega.
12. **Fontes.** [1] https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm — LGPD, arts. 5º, 6º, 16 e 46 · [2] https://gonextpage.com/how-to-prepare-your-data-file-for-a-flawless-vdp-campaign-a-step-by-step-guide/ — preparo de planilha para dados variáveis · [3] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11748048 — patente: testar maior e menor registro de cada campo · [4] https://docs.lightburnsoftware.com/Tools/VariableText.html — texto variável por CSV em laser · [5] https://support.flux3dp.com/hc/en-us/articles/12689396604175-3-4-Variable-Text — texto variável por CSV (início/fim do lote) · [6] https://des.wa.gov/services/print-mail/resource-center/how-prepare-and-submit-files-variable-data-printing — dado de teste no mesmo formato · internas: [GR] `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/` — `documentacao_sessao_gravacoes.md`, `analise_consolidada_gravacoes.md`, `analise_ltp_personalizacao.md` (conforme brief; arquivo exato do valor não conferido).

## 13. Lacunas, conflitos e o que decidir

### 13.1 O que a pesquisa achou e que muda decisão

1. **"Jato de areia" não pode usar areia.** No Brasil é proibido jatear com areia seca ou úmida (NR-15, Anexo 12, item 7 — sílica).
   O nome comercial `JATO_AREIA` pode ficar, mas a FTPT tem de dizer o abrasivo: óxido de alumínio, carbeto de silício ou
   microesfera de vidro (V05).
2. **Courino de PVC não vai ao laser CO₂.** A regra do dono prevê laser CO₂ em couro sintético; se o material for PVC, o laser solta
   cloro e ácido e danifica a máquina. Couro sintético de PU pode ser testado. A FTPT exige a composição do fornecedor (L03).
3. **Preto em alumínio anodizado só sai com laser MOPA.** Não há prova de que a fibra do Fast seja MOPA; conferir na etiqueta da
   fonte ou no campo de largura de pulso do software (L02).
4. **Decalque em porcelana "in-glaze" pede 1.180–1.230 °C;** o "on-glaze" (sobre o esmalte) fica em 780–880 °C. Se o forno Jung
   chega à faixa alta é NÃO VERIFICADO; até lá, só decalque sobre o esmalte (V01).
5. **Decalque em vidro dura menos na lava-louças do que a serigrafia direta vitrificável** (Heraeus) — por isso V03 aparece como
   alternativa para copos e garrafas de uso diário (V02, V03).
6. **Zona de boca:** os 20 mm abaixo da borda de copo, caneca e taça têm limite de chumbo e cádmio (ASTM C927; referência canadense
   Pb ≤ 4 mg/L, Cd ≤ 0,4 mg/L). O limite brasileiro ficou NÃO VERIFICADO. Pedir tinta sem chumbo e sem cádmio para essa área (V01–V03).
7. **Pó do DTF:** o manual de Artes fala em pó de poliamida; a ficha de referência usada é de pó TPU. A cura muda conforme o pó —
   o Fast precisa dizer qual usa (C11).
8. **Profundidade do clichê de tampografia** diverge entre fontes (Marabu 18–21 µm com tinteiro fechado × artigo técnico 25–28 µm);
   e o catalisador do guia interno (10–30 %) é mais largo que o da Marabu (5–10 %). Vale a ficha da tinta usada (T01).
9. **Cadastro de tintas Vision360 não tem nenhuma tinta UV** — o "Silk Vinílico/UV" do Bitrix provavelmente usa tinta vinílica de
   solvente; serigrafia UV (S03) segue NÃO VERIFICADA. A tinta Seriepóxi está cadastrada para acrílico, não para vidro (S04).
10. **Serigrafia epóxi em vidro** ganha resistência à lava-louças com cura a ~140 °C por 30 min; se o forno do Fast segura essa
    temperatura com precisão é NÃO VERIFICADO (S04).
11. **"Emborrachado" do Gifts e `ET` do Vision360 são transfer termocolante** (C13), não patch de PVC injetado (X04). "Patch HD" do
    Gifts: se é impresso/sublimado ou bordado com linha fina é NÃO VERIFICADO (X02).

### 13.2 O que nenhuma fonte pública deu (fica "a medir no Fast")

- **Tempo de setup, tempo por peça e perda** em quase todas as técnicas. Exceções com número: tampografia em caneta (≈ 10 min de setup
  e ≈ 3,6 s por peça, calculado do Vision360), gravação a laser profunda (tempo publicado) e as regras de peças extras das
  gravadoras (+5 % no UV 360°, +15 % na sublimação, 10 % de perda no decalque).
- **Traço mínimo e texto mínimo** por técnica e material — nenhuma fonte confiável dá número geral; nasce da 1ª peça.
- **Critério de aprovação dos testes** (nº de ciclos de lava-louças e de lavagem, classe aceita no quadriculado ISO 2409): as normas
  são pagas e as fichas dos fabricantes trazem o método, não a nota. Proposta: combinar com o cliente por linha de produto e
  registrar na FTPT.
- **Parâmetros de laser UV, verde, MOPA em cor e cristal 3D** (só há faixa de potência e comportamento por material).
- **Silicone** (serigrafia e etiqueta): primer, limpeza, traço mínimo e critério de aprovação.
- **Heat transfer de rótulo em metal** (C12): primer e parâmetros NÃO VERIFICADOS.
- **Decalque:** tempo de molho, carga do forno, taxa de resfriamento e temperatura de abertura (os ~100 °C do POP não têm fonte).

### 13.3 Pontos internos sem prova

- Número físico de máquinas por técnica (o Bitrix mostra um funil por máquina — FB01–04, LC01–02, ST01–09… — mas isso é desenho).
- Se há impressora **UV digital** própria: não há estúdio no Bitrix; a produção comprovada é em gravadora.
- Quem imprime o papel de sublimação têxtil, o filme DTF têxtil e o heat transfer (a aplicação nas prensas é interna).
- Se o "corte" do Fast é só plotter de mídia ou também corte a laser.
- Se "Embossing", que chega na O.S., é feito no Fast (prensa de hot stamping sem fita) ou fora.

### 13.4 Limites desta pesquisa (06/12/2026)

- A cota de buscas na web da sessão acabou no fim do trabalho; parte dos números veio do resumo da busca, sem abrir a página. Cada
  ficha marca isso no bloco 12 ("via resumo de busca"). Esses números têm peso menor e devem ser os primeiros a conferir na 1ª peça.
- Normas ISO, ASTM e EN com texto pago foram citadas pelo método e pelo escopo; nenhuma nota de aprovação foi tirada delas.

## 14. Fontes internas (caminhos completos, só leitura em 06/12/2026)

| Sigla | O que é | Caminho |
|---|---|---|
| [BX] | Bitrix24 — 20 SPAs de Gravação com funil por máquina; Gravação Externa; Cot. Gravação | `~/projetos/_docs/ECOSSISTEMA/anexos/BITRIX24-LINHA-DO-TEMPO.md` linhas 150-151, 339, 373, 461-471 |
| [FG] | Fast Gravações V2 — dicionário de técnicas e máquinas-semente | `~/projetos/Fast_Gravacoes_V2/supabase/migrations/20251212212803_e2782029-230e-4f88-9202-4824107dd660.sql`; `20261124111000_add_techniques_personalizacao.sql` |
| [DS] | Promo Design V2 — lista de técnicas da O.S. e mapa texto → técnica do Fast | `~/projetos/Promo_Design_V2/src/features/service-orders/types.ts:76-94`; `supabase/migrations/20261125180000_fix_fg_technique_map_ids.sql`; `20261124111500_integracao_os_so_fast_gravacoes.sql` |
| [GF] | Promo Gifts V4 — técnicas-mãe, variantes, tabelas de preço, ponte de técnicas | `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/C_personalizacao.md` §2; `~/projetos/Promo_Gifts_V4/supabase/migrations/20260623202630_create_personalization_technique_mappings.sql`; `20261205160000_tecnica_jato_areia_e_uvdig_papel.sql`; `20250103150000_seed_updated.sql` |
| [MG] | Regras do dono por categoria e peça de kit (04–06/12/2026) | `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/02-MODELOS-DE-GRAVACAO.md` |
| [DQ] | POP de queima de decalque (rascunho) e regra do borossilicato | `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/14-POP-QUEIMA-DECALQUE-RASCUNHO.md`; `13-O-QUE-FOI-DEFINIDO.md` §10 |
| [V360] | Cadastro Vision360 — técnicas, tintas Gênesis (malha, demãos, diluição, rodo, substrato, rendimento), telas, tempos | `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Cadastro de Personalização - Vision360/` |
| [TG] | Guia interno de tintas e Pantone | `~/projetos/_tmp/claude/pg_analise_rede/texto/04 - Dados/Banco de Dados - Tabelas/Tintas/GUIA_COMPLETO_TINTAS_PANTONE.md.txt` |
| [AR] | Manual de processos de Artes (fechamento por técnica) | `~/Acervo-IA/projetos-notebooklm/Adm01/copia-de-fluxos-de-trabalho-promobrindes_545d71e3/fontes/processos-artes-pdf_3a7ae245.md` |
| [GE] | Lista de serviços do Fast ditada pelo dono (04/01/2026) | `~/Acervo-IA/conversas/gemini/Ti02/2026-01/2026-01-04_separar-por-silk-textil-fiber-laser-decalque-aplicacao-e-queima-decalq_ec18f41ed64b.md` |
| [VG] | Vaga de operador de tampografia (máquinas manuais) | `~/Acervo-IA/conversas/claude/Adm01/2026-06/2026-06-17_melhorar-descricao-de-vaga-para-auxiliar-de-manuseio_e814cf89.md` |
| [GR] | Tabelas de 5 gravadoras externas (19 métodos), regras de peças extras e faturamento mínimo; mapa de gravadoras parceiras | `~/Acervo-IA/projetos-claude/Ti01/TABELA PREÇOS - GRAVAÇÃO - FORNECEDORES/docs/` (`documentacao_sessao_gravacoes.md`, `analise_consolidada_gravacoes.md`, `analise_ltp_personalizacao.md`); NotebookLM "Manual de Operações e Compras" (takeout de 29/11/2026), artefato "Mapeamento de Fornecedores e Parceiros" |
| [FN] | Técnicas informadas pelos fornecedores de produto (SPOT/Stricker, XBZ, Asia, Só Marcas) | `~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/detalhes/D_fornecedores.md` linhas 233 e 535 |
