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
