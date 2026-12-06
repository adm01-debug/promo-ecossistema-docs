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
