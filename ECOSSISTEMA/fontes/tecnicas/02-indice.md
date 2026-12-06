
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
